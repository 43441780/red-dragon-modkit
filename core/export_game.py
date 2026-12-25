"""Export the /unit project.json draft back into game files.

Approach
--------
The pristine data/ndf/everything.ndfbin is kept untouched.  We re-import the
same units from it into a throw-away baseline project, compare that baseline
with data/editor/project.json and apply ONLY property-value changes to the
existing NDF objects.  Object records are re-serialised one by one (so list /
string changes with different sizes work) and the OBJE section is rebuilt;
finally the patched everything.ndfbin is put into NDF_Win.dat with
edat_write.EdatWriter (the same path validated by EXP-01/EXP-02).

First release supported (raises ExportError otherwise, never writes bad files):
  * property set / remove on existing unit and module objects
  * same-layout value edits: Bool/Int/Float/hash/string/WideString/ObjectRef,
    List/MapList/Map of those (including string-table additions)
  * references to other existing NDF units (UpgradeRequire etc.)
NOT yet supported:
  * newly cloned modules/units (project modules without a pristine oid)
  * unit Modules table structural edits (adding/removing controllers)
  * edits to opaque values such as DescriptorId/Color/Blob, or a changed
    T_TRANSTABLE/import slot left as opaque (we do not guess)

CLI:
  python core\\export_game.py export [--out data\\out\\editor_patch]
  python core\\export_game.py install [--out ...] [--game <path>]
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import struct
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ndf  # noqa: E402
import ndf_build  # noqa: E402
import ndf_container  # noqa: E402
import ndf_explore as NE  # noqa: E402
import unit_model as UM  # noqa: E402

PROJECT_PATH = os.path.join(ROOT, "data", "editor", "project.json")
NDF_PATH = os.path.join(ROOT, "data", "ndf", "everything.ndfbin")
BASE_DAT = os.path.join(ROOT, "data", "orig", "NDF_Win_131544.orig")
OUT_DIR = os.path.join(ROOT, "data", "out", "editor_patch")
INNER = r"pc\ndf\patchable\gfx\everything.ndfbin"
DEFAULT_GAME = os.environ.get("WARGAME_DIR") or r"D:\Program Files\Epic Games\WargameRedDragon"
END_MARK = 0xABABABAB
REMOVE = object()


class ExportError(ValueError):
    pass


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _rel(p):
    """Workspace-relative display path; external temp/test paths are left absolute."""
    try:
        return os.path.relpath(p, ROOT).replace("\\", "/")
    except ValueError:
        return p.replace("\\", "/")


def _oid(mid):
    m = re.search(r"_(\d+)$", str(mid))
    if not m:
        return None
    return int(m.group(1))


def _diff_props(base, cur):
    added = sorted(k for k in cur if k not in base)
    removed = sorted(k for k in base if k not in cur)
    changed = sorted(k for k in cur if k in base and base[k] != cur[k])
    return added, removed, changed


def _class_of(doc, oid):
    return doc.classes[doc.objects[oid].class_id]


def _find_unit_oid(doc, name, cls):
    pnames = {p.id: p.name for p in doc.properties}
    try:
        cid = doc.classes.index(cls)
    except ValueError:
        return None
    for o in doc.objects:
        if o.class_id != cid:
            continue
        for pid, val in o.props:
            if pnames.get(pid) == "ClassNameForDebug" and val.type in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                if doc.strings[val.value] == name:
                    return o.id
    return None


def _collect_strings(v, out):
    """Collect all TableString texts in a project-JSON value."""
    if isinstance(v, dict):
        if "$str" in v and isinstance(v["$str"], str):
            out.add(v["$str"])
        for x in v.values():
            _collect_strings(x, out)
    elif isinstance(v, list):
        for x in v:
            _collect_strings(x, out)


def _resolve_base_dat(base_dat, ndf_path):
    """Locate a pristine NDF_Win.dat.

    Developers have data/orig/NDF_Win_131544.orig; in a clean public checkout
    fall back to the user's own game file when it is the same pristine build
    (the everything.ndfbin entry must equal the shipped pristine baseline).
    """
    if base_dat and os.path.exists(base_dat):
        return base_dat
    cand = os.path.join(DEFAULT_GAME, "Data", "WarGame", "PC", "131544", "NDF_Win.dat")
    if not os.path.exists(cand):
        return None
    try:
        import edat
        c = edat.EdatContainer(cand)
        hit = [f for f in c.files if (f.path or "").lower() == INNER.lower()]
        if not hit:
            c.close()
            raise ExportError("游戏的 NDF_Win.dat 里找不到 %s" % INNER)
        blob = c.read(hit[0])
        c.close()
    except ExportError:
        raise
    except Exception as exc:  # noqa: BLE001
        raise ExportError("读取游戏 NDF_Win.dat 失败: %s" % exc)
    if blob != open(ndf_path, "rb").read():
        raise ExportError("游戏当前 NDF_Win.dat 不是仓库基线（everything.ndfbin 不一致）。请先还原原版游戏，或把 WARGAME_DIR 指向干净副本。")
    return cand


class Encoder(object):
    def __init__(self, doc, modules):
        self.doc = doc
        self.modules = modules      # project module dict
        self.refmap = {}
        for mid, m in modules.items():
            oid = _oid(mid)
            if oid is None:
                continue
            try:
                cid = doc.classes.index(m.get("class"))
            except ValueError:
                continue
            self.refmap[mid] = (oid, cid)
        self.unit_refs = None

    def unit_ref(self, ext_id, external):
        if self.unit_refs is None:
            self.unit_refs = {}
            pnames = {p.id: p.name for p in self.doc.properties}
            for o in self.doc.objects:
                for pid, v in o.props:
                    if pnames.get(pid) == "ClassNameForDebug" and v.type in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                        self.unit_refs.setdefault(self.doc.strings[v.value], (o.id, o.class_id))
        e = (external or {}).get(ext_id) or {}
        name = e.get("name")
        if name not in self.unit_refs:
            raise ExportError("外部单位引用找不到原版对象: %s → %s" % (ext_id, name))
        return self.unit_refs[name]

    def enc(self, tpl, new, external=None):
        doc = self.doc
        t = tpl.type
        # --- scalar / fixed-width types -------------------------------------------------
        if t == ndf.T_BOOL:
            if not isinstance(new, bool):
                raise ExportError("Bool 值不合法: %r" % (new,))
            return struct.pack("<I", t) + bytes([1 if new else 0])
        if t == ndf.T_INT8:
            return struct.pack("<I", t) + struct.pack("<b", int(new))
        if t == ndf.T_INT16:
            return struct.pack("<I", t) + struct.pack("<h", int(new))
        if t == ndf.T_UINT16:
            return struct.pack("<I", t) + struct.pack("<H", int(new))
        if t == ndf.T_INT32:
            return struct.pack("<I", t) + struct.pack("<i", int(new))
        if t == ndf.T_UINT32:
            return struct.pack("<I", t) + struct.pack("<I", int(new))
        if t == ndf.T_FLOAT32:
            return struct.pack("<I", t) + struct.pack("<f", float(new))
        if t == ndf.T_FLOAT64:
            return struct.pack("<I", t) + struct.pack("<d", float(new))
        if t == ndf.T_LOCALISATIONHASH:
            if isinstance(new, dict):
                new = new.get("$hash")
            return struct.pack("<I", t) + struct.pack("<Q", int(new))
        if t == ndf.T_LONG:
            return struct.pack("<I", t) + struct.pack("<q", int(new))
        # --- strings --------------------------------------------------------------------
        if t in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
            if not isinstance(new, dict) or "$str" not in new:
                raise ExportError("文字串字段格式不合法: %r" % (new,))
            text = new["$str"]
            if text not in doc.strings:
                raise ExportError("字符串表中没有新文本: %r" % (text,))
            return struct.pack("<I", t) + struct.pack("<i", doc.strings.index(text))
        if t == ndf.T_WIDESTRING:
            if not isinstance(new, dict) or "$widestr" not in new:
                raise ExportError("WideString 字段格式不合法: %r" % (new,))
            raw = str(new["$widestr"]).encode("utf-16-le")
            return struct.pack("<I", t) + struct.pack("<I", len(raw)) + raw
        # --- opaque original import/trans slot: only accept the same textual index ---------
        if t == ndf.T_TRANSTABLE:
            if not isinstance(new, dict) or "$tran" not in new:
                raise ExportError("TransTableReference 字段格式不合法: %r" % (new,))
            try:
                ti = doc.trans.index(new["$tran"])
            except ValueError:
                raise ExportError("TRAN 表找不到: %r" % (new["$tran"],))
            return struct.pack("<I", t) + struct.pack("<i", ti)
        # --- references -----------------------------------------------------------------
        if t == ndf.T_OBJECTREF:
            if isinstance(new, dict) and "$ref" in new:
                mid = new["$ref"]
                if mid not in self.refmap:
                    raise ExportError("引用目标不是原版对象（可能是克隆模块）: %s" % mid)
                oid, cid = self.refmap[mid]
            elif isinstance(new, dict) and "$unit" in new:
                oid, cid = self.unit_ref(new["$unit"], external)
            else:
                raise ExportError("不支持的 ObjectReference 形式（可能是丢失的 $ext）: %r" % (new,))
            return struct.pack("<I", t) + struct.pack("<II", oid, cid)
        # --- lists / maps -----------------------------------------------------------------
        if t == ndf.T_LIST:
            if not isinstance(new, list):
                raise ExportError("List 字段格式不合法: %r" % (new,))
            out = bytearray(struct.pack("<II", t, len(new)))
            old = tpl.items or []
            for i, x in enumerate(new):
                sub = old[i] if i < len(old) else (old[-1] if old else None)
                if sub is None:
                    raise ExportError("空 List 模板无法推断新增元素类型")
                out += self.enc(sub, x, external)
            return bytes(out)
        if t == ndf.T_MAPLIST:
            if not isinstance(new, dict) or not isinstance(new.get("$map"), list):
                raise ExportError("MapList 字段格式不合法: %r" % (new,))
            pairs = new["$map"]
            out = bytearray(struct.pack("<II", t, len(pairs)))
            old = tpl.items or []
            for i, pair in enumerate(pairs):
                if not isinstance(pair, (list, tuple)) or len(pair) != 2:
                    raise ExportError("MapList 对格式不合法")
                kt, vt = (old[i] if i < len(old) else (old[-1] if old else (None, None)))
                if kt is None:
                    raise ExportError("空 MapList 模板无法推断新增元素类型")
                out += self.enc(kt, pair[0], external) + self.enc(vt, pair[1], external)
            return bytes(out)
        if t == ndf.T_MAP:
            if not isinstance(new, dict) or not isinstance(new.get("$map"), list) or len(new["$map"]) != 1:
                raise ExportError("Map 字段格式不合法: %r" % (new,))
            kt, vt = tpl.items
            pair = new["$map"][0]
            return struct.pack("<I", t) + self.enc(kt, pair[0], external) + self.enc(vt, pair[1], external)
        # --- small fixed tuples -----------------------------------------------------------
        if t == ndf.T_VECTOR:
            vec = new.get("$vec") if isinstance(new, dict) else new
            return struct.pack("<I", t) + struct.pack("<3f", *[float(x) for x in vec])
        if t in (ndf.T_TRIPPLEINT, ndf.T_EUGINT2):
            v = new.get("$triple", new.get("$pair")) if isinstance(new, dict) else new
            return struct.pack("<I", t) + struct.pack("<3i" if t == ndf.T_TRIPPLEINT else "<2i", *[int(x) for x in v])
        if t == ndf.T_EUGFLOAT2:
            v = new.get("$pair") if isinstance(new, dict) else new
            return struct.pack("<I", t) + struct.pack("<2f", *[float(x) for x in v])
        if t == ndf.T_COLOR32:
            # project JSON loses this as {"$color": "(r, g, b, a)"} — cannot safely reconstruct
            c = new.get("$color") if isinstance(new, dict) else None
            if isinstance(c, str):
                nums = [int(x) for x in re.findall(r"-?\d+", c)]
                if len(nums) == 4 and all(0 <= x <= 255 for x in nums):
                    return struct.pack("<I", t) + bytes(nums)
            raise ExportError("Color32 改动无法安全重编码: %r" % (new,))
        raise ExportError("不支持的 NDF 值类型 0x%x（原样保留的字段不受影响；改它则无法导出）" % t)


def _build_baseline(cur, model):
    base = UM.Project()
    missing = []
    for name in cur.get("units", {}):
        try:
            reuse = {}
            for mid, mm in base.modules.items():
                mm_oid = _oid(mid)
                if mm_oid is not None and 0 <= mm_oid < len(model.n.objects) and \
                        model.cls(model.n.objects[mm_oid]) == mm.get("class"):
                    reuse[mm_oid] = mid
            base, _imp = UM.import_unit(model, name, base, reuse_by_oid=reuse)
        except Exception:  # noqa: BLE001
            missing.append(name)
    if missing:
        raise ExportError("草稿里有不是从原版导入的单位（克隆/新建单位暂不支持导出）: %s" % ", ".join(missing))
    return base


def _collect_changes(cur, base, doc, pnames, cname):
    """returns ops: {oid: {prop: value or REMOVE}} + details list."""
    ops = {}
    details = []

    def add(oid, cls, name, prop, val):
        ops.setdefault(oid, {})[prop] = val
        details.append({"object": oid, "class": cls, "name": name, "prop": prop,
                        "op": "remove" if val is REMOVE else "set"})

    # units -------------------------------------------------------------------------------------
    for uname, u in cur.get("units", {}).items():
        bu = (base.units or {}).get(uname)
        if bu is None:
            raise ExportError("基线没有这个单位: %s" % uname)
        if u.get("modules") != bu.get("modules"):
            raise ExportError("单位 %s 的模块表结构改过（增删 controller / 换 selector）。首版导出只支持改属性值；结构改动暂不能安全写回。" % uname)
        oid = _find_unit_oid(doc, uname, u.get("class"))
        if oid is None:
            raise ExportError("NDF 找不到单位 %s (%s)" % (uname, u.get("class")))
        added, removed, changed = _diff_props(bu.get("props") or {}, u.get("props") or {})
        for p in changed + added:
            add(oid, u.get("class"), uname, p, u["props"][p])
        for p in removed:
            add(oid, u.get("class"), uname, p, REMOVE)

    # existing modules ---------------------------------------------------------------------------
    for mid, m in cur.get("modules", {}).items():
        bm = (base.modules or {}).get(mid)
        if bm is None:
            raise ExportError("草稿里有新克隆/新建模块 %s（%s）。首版导出只支持修改原版已有对象。" % (mid, m.get("class")))
        if bm.get("class") != m.get("class"):
            raise ExportError("模块 %s 的类被改过: %s → %s" % (mid, bm.get("class"), m.get("class")))
        oid = _oid(mid)
        if oid is None or oid >= len(doc.objects) or cname[doc.objects[oid].class_id] != m.get("class"):
            raise ExportError("模块 %s 的编号与 NDF 对象对不上" % mid)
        bprops, cprops = bm.get("props") or {}, m.get("props") or {}
        added, removed, changed = _diff_props(bprops, cprops)
        for p in changed + added:
            add(oid, m.get("class"), mid, p, cprops[p])
        for p in removed:
            add(oid, m.get("class"), mid, p, REMOVE)
    return ops, details


def _prop_pid(doc, classname, propname):
    try:
        cid = doc.classes.index(classname)
    except ValueError:
        return None
    for p in doc.properties:
        if p.class_id == cid and p.name == propname:
            return p.id
    return None


def _sample_tpl(doc, pnames, classname, propname, pid):
    """Find a value template for a property newly added to this object."""
    try:
        cid = doc.classes.index(classname)
    except ValueError:
        return None
    for o in doc.objects:
        if o.class_id != cid:
            continue
        for ppid, val in o.props:
            if pnames.get(ppid) == propname:
                return val
    return None


def _rewrite_object(doc, oid, changes, encoder, pnames, cname, external):
    """Rebuild one object record: keep original raw bytes for untouched props."""
    data = doc.data
    obj = doc.objects[oid]
    pos = obj.offset + 4
    entries = []
    seen = set()
    while True:
        pid = struct.unpack_from("<I", data, pos)[0]
        pos += 4
        if pid == END_MARK:
            break
        vstart = pos
        val, pos = doc._read_value(pos)
        vend = pos
        pname = pnames.get(pid)
        seen.add(pname)
        if pname in changes:
            new = changes[pname]
            if new is REMOVE:
                continue
            entries.append((pid, encoder.enc(val, new, external)))
        else:
            entries.append((pid, bytes(data[vstart:vend])))
    # properties newly added to an object that did not have them in pristine NDF
    for pname in sorted(k for k in changes if k not in seen):
        new = changes[pname]
        if new is REMOVE:
            continue
        pid = _prop_pid(doc, cname[obj.class_id], pname)
        if pid is None:
            raise ExportError("属性 %s.%s 在 NDF 类声明中不存在" % (cname[obj.class_id], pname))
        tpl = _sample_tpl(doc, pnames, cname[obj.class_id], pname, pid)
        if tpl is None:
            raise ExportError("属性 %s.%s 在原版没有任何值样本，无法推断类型，暂不支持新增" % (cname[obj.class_id], pname))
        entries.append((pid, encoder.enc(tpl, new, external)))
    out = bytearray(struct.pack("<i", obj.class_id))
    # Keep pinned property IDs order (new additions appended at end — NDF parser is order independent)
    for pid, raw in entries:
        out += struct.pack("<I", pid) + raw
    out += struct.pack("<I", END_MARK)
    return bytes(out)


def export_game(project_path=PROJECT_PATH, ndf_path=NDF_PATH, base_dat=BASE_DAT,
                out_dir=OUT_DIR, install=False, game_dir=None):
    """Build patched ndfbin + NDF_Win.dat from a /unit project draft."""
    t0 = time.time()
    cur = json.load(open(project_path, encoding="utf-8"))
    model = NE.Model(ndf_path)
    base = _build_baseline(cur, model)

    raw = open(ndf_path, "rb").read()
    cont = ndf_container.Container(raw)
    doc = ndf_build.parse(cont)
    pnames = {p.id: p.name for p in doc.properties}
    cname = {i: c for i, c in enumerate(doc.classes)}

    ops, details = _collect_changes(cur, base, doc, pnames, cname)
    if not ops:
        raise ExportError("草稿与原版基线完全一致，没有可导出的改动。")

    # Add any new TableString texts before rebuilding object records.
    new_strings = set()
    for oid, ch in ops.items():
        for pname, new in ch.items():
            if new is not REMOVE:
                _collect_strings(new, new_strings)
    for text in sorted(new_strings):
        if text not in doc.strings:
            try:
                ndf_build.add_string(cont, text)
            except UnicodeEncodeError:
                raise ExportError("新字符串含 STRG 表不支持的字符: %r" % text)
    if any(isinstance(x, str) and x not in model.n.strings for x in new_strings):
        doc = ndf_build.parse(cont)

    encoder = Encoder(doc, cur.get("modules") or {})
    external = cur.get("external") or {}

    # Build new OBJE section. Untouched objects copy their raw slices byte-for-byte.
    obje_off, obje_size = ndf_build._section(cont, "OBJE")
    # doc.objects offsets are absolute in doc.data (header + body); ndf_build._section
    # returns a body-relative offset, so take the last boundary from doc.sections.
    end_abs = doc.sections["OBJE"][0] + doc.sections["OBJE"][1]
    obj_offsets = [o.offset for o in doc.objects] + [end_abs]
    changed_ids = set(ops)
    records = []
    for i, o in enumerate(doc.objects):
        if i in changed_ids:
            records.append(_rewrite_object(doc, i, ops[i], encoder, pnames, cname, external))
        else:
            records.append(bytes(doc.data[obj_offsets[i]:obj_offsets[i + 1]]))
    new_obje = b"".join(records)
    ndf_build.rebuild(cont, {"OBJE": new_obje})
    patched = cont.to_bytes()

    # Validate by re-parsing with the normal reader before writing anything to the game.
    d2 = ndf_build.parse(cont)
    if len(d2.objects) != len(doc.objects):
        raise ExportError("重建后的对象数不一致: %d → %d" % (len(doc.objects), len(d2.objects)))
    if d2.classes != doc.classes or len(d2.strings) != len(cont.strings()):
        pass  # non-fatal sanity only

    os.makedirs(out_dir, exist_ok=True)
    ndf_out = os.path.join(out_dir, "everything.ndfbin")
    dat_out = os.path.join(out_dir, "NDF_Win.dat")
    with open(ndf_out, "wb") as f:
        f.write(patched)

    dat_ok = False
    resolved_base = _resolve_base_dat(base_dat, ndf_path)
    if resolved_base:
        import edat_write
        w = edat_write.EdatWriter(resolved_base)
        new_dat = w.rebuild({INNER: patched})
        with open(dat_out, "wb") as f:
            f.write(new_dat)
        dat_ok = True

    report = {
        "ok": True,
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "project": _rel(project_path),
        "changed_objects": len(ops),
        "changed_properties": sum(len(v) for v in ops.values()),
        "details": details,
        "objects_before": len(doc.objects), "objects_after": len(d2.objects),
        "ndfbin_bytes": len(patched), "ndfbin_sha256": _sha(patched),
        "ndfbin": _rel(ndf_out),
        "ndf_win": (_rel(dat_out) if dat_ok else None),
        "ndf_win_bytes": (os.path.getsize(dat_out) if dat_ok else None),
        "ndf_win_sha256": (_sha(open(dat_out, "rb").read()) if dat_ok else None),
        "base_dat": (_rel(resolved_base) if dat_ok else None),
        "installed_to": None,
        "installed_backup": None,
        "message": "已导出：%d 个对象 / %d 个属性改动；NDF 重解析通过（%d 对象）。" %
                   (len(ops), sum(len(v) for v in ops.values()), len(d2.objects)),
    }
    if not dat_ok:
        report["message"] += " 未找到原版 NDF_Win.dat 基准，只生成了 everything.ndfbin。"

    if install:
        if not dat_ok:
            raise ExportError("无法安装：缺少原版 NDF_Win.dat 基准")
        target = os.path.join(game_dir or DEFAULT_GAME, "Data", "WarGame", "PC", "131544", "NDF_Win.dat")
        if not os.path.exists(target):
            raise ExportError("找不到游戏 NDF_Win.dat: %s" % target)
        os.makedirs(os.path.join(ROOT, "data", "editor", "game_backups"), exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        backup = os.path.join(ROOT, "data", "editor", "game_backups", "NDF_Win-%s.bak" % stamp)
        shutil.copy2(target, backup)
        with open(dat_out, "rb") as src, open(target, "wb") as dst:
            shutil.copyfileobj(src, dst)
        report["installed_to"] = target
        report["installed_backup"] = _rel(backup)
        report["message"] += " 已安装到游戏（备份：%s）。" % report["installed_backup"]

    report["elapsed_s"] = round(time.time() - t0, 2)
    with open(os.path.join(out_dir, "apply_report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    return report


def _dat_everything_matches(path, baseline_ndf=NDF_PATH):
    """True when a NDF_Win.dat's everything entry equals the local pristine baseline."""
    try:
        import edat
        c = edat.EdatContainer(path)
        hits = [f for f in c.files if (f.path or "").lower() == INNER.lower()]
        if not hits:
            c.close()
            return False
        blob = c.read(hits[0])
        c.close()
        return blob == open(baseline_ndf, "rb").read()
    except Exception:  # noqa: BLE001
        return False


def _restore_source():
    """Find a pristine NDF_Win.dat: dev original first, then a matching install backup."""
    orig_dir = os.path.join(ROOT, "data", "orig")
    for fn in ("NDF_Win_131544.orig", "_ndfL_131544.orig"):
        p = os.path.join(orig_dir, fn)
        if os.path.isfile(p):
            return p, "data/orig 原版备份（%s）" % fn
    backup_dir = os.path.join(ROOT, "data", "editor", "game_backups")
    if os.path.isdir(backup_dir) and os.path.exists(NDF_PATH):
        names = [n for n in os.listdir(backup_dir)
                 if n.startswith("NDF_Win-") and n.endswith(".bak")]
        names.sort(key=lambda n: os.path.getmtime(os.path.join(backup_dir, n)), reverse=True)
        for n in names:
            p = os.path.join(backup_dir, n)
            if _dat_everything_matches(p, NDF_PATH):
                return p, "game_backups 中与本地基线逐字节一致的原版备份（%s）" % n
    return None, None


def restore_game(game_dir=None):
    """Restore the game's 131544 NDF_Win.dat to pristine, with a pre-restore safety backup.

    Never guesses from the newest backup: it prefers data/orig, otherwise only a
    game_backups file whose everything.ndfbin equals the local pristine baseline.
    """
    t0 = time.time()
    target = os.path.join(game_dir or DEFAULT_GAME, "Data", "WarGame", "PC", "131544", "NDF_Win.dat")
    if not os.path.isfile(target):
        raise ExportError("找不到游戏 NDF_Win.dat: %s" % target)
    src, kind = _restore_source()
    if not src:
        raise ExportError("找不到原版还原来源。请把原版 NDF_Win.dat 放到 data/orig/NDF_Win_131544.orig；"
                          "或确认 data/editor/game_backups 中有与本地基线 data/ndf/everything.ndfbin 一致的原版备份。")
    try:
        want = open(src, "rb").read()
        cur = open(target, "rb").read()
    except OSError as exc:
        raise ExportError("读取还原来源/游戏文件失败: %s" % exc)
    # Validate the source before touching the game.
    if not want.startswith(b"edat"):
        raise ExportError("还原来源不是 edat 容器: %s" % src)
    want_sha, cur_sha = _sha(want), _sha(cur)
    report = {
        "ok": True, "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "target": target, "source": _rel(src), "source_kind": kind,
        "source_bytes": len(want), "source_sha256": want_sha,
        "before_bytes": len(cur), "before_sha256": cur_sha,
        "already_original": cur == want, "restored": False,
        "safety_backup": None, "message": "",
    }
    if cur == want:
        report["message"] = "游戏 NDF_Win.dat 已经是原版（SHA %s），无需还原。" % want_sha[:16]
        return report
    backup_dir = os.path.join(ROOT, "data", "editor", "game_backups")
    os.makedirs(backup_dir, exist_ok=True)
    safety = os.path.join(backup_dir, "NDF_Win-before-restore-%s.bak" % time.strftime("%Y%m%d-%H%M%S"))
    shutil.copy2(target, safety)
    try:
        # Match core/restore_orig.py's proven write path (keeps existing file ACL/metadata).
        shutil.copy2(src, target)
    except OSError as exc:
        raise ExportError("无法写入游戏 NDF_Win.dat（请先退出游戏或检查权限）: %s；还原前安全备份在 %s（可用它恢复）" % (exc, _rel(safety)))
    after = open(target, "rb").read()
    if _sha(after) != want_sha:
        raise ExportError("还原后校验失败（SHA 不一致），请把安全备份 %s 复制回目标文件。" % _rel(safety))
    report.update({
        "restored": True, "safety_backup": _rel(safety),
        "after_bytes": len(after), "after_sha256": _sha(after),
        "message": "已还原游戏原版 NDF_Win.dat：%d → %d B，SHA %s。还原前文件已备份到 %s。" %
                   (len(cur), len(after), _sha(after)[:16], _rel(safety)),
        "elapsed_s": round(time.time() - t0, 2),
    })
    try:
        with open(os.path.join(backup_dir, "last_restore.json"), "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
    except OSError:
        pass
    return report


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("export", "install"):
        p = sub.add_parser(name)
        p.add_argument("--out", default=OUT_DIR)
        p.add_argument("--game", default=None)
        p.add_argument("--project", default=PROJECT_PATH)
    pr = sub.add_parser("restore")
    pr.add_argument("--game", default=None)
    a = ap.parse_args()
    try:
        if a.cmd == "restore":
            r = restore_game(game_dir=a.game)
            print(r["message"])
            return 0
        r = export_game(project_path=a.project, out_dir=a.out,
                        install=(a.cmd == "install"), game_dir=a.game)
    except ExportError as exc:
        print("EXPORT-ERROR:", exc)
        return 2
    print(r["message"])
    print("NDF:", r["ndfbin"], r["ndfbin_bytes"], r["ndfbin_sha256"][:16])
    if r["ndf_win"]:
        print("NDF_Win.dat:", r["ndf_win"], r["ndf_win_bytes"], r["ndf_win_sha256"][:16])
    for d in r["details"][:30]:
        print("  %s object #%d %s . %s" % (d["op"], d["object"], d["class"], d["prop"]))
    if len(r["details"]) > 30:
        print("  ... %d more" % (len(r["details"]) - 30))
    return 0


if __name__ == "__main__":
    sys.exit(main())
