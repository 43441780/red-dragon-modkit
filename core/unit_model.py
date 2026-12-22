"""Editable unit/module graph mirroring the game's NDF structure.

A project is plain JSON:

    {
      "meta": {...},
      "modules": { "<id>": {"class": "TAmmunition", "props": {...}} },
      "units":   { "<id>": {"class": "TUniteAuSolDescriptor", "props": {...},
                            "modules": [{"controller": "...", "default": {"$ref": "..."}}]} },
      "external": { "<id>": {"class": "TUniteAuSolDescriptor", "name": "Unit_X"} }
    }

Values:
    scalar            -> number / bool / string
    TableString       -> {"$str": "..."}
    LocalisationHash  -> {"$hash": 12345}
    TransTableReference -> {"$tran": "VFX_Bank"}
    ObjectReference   -> {"$ref": "module_id"} / {"$unit": "Unit_X"} / {"$ext": "..."}
    List              -> [ ... ]
    MapList           -> {"$map": [[key, value], ...]}

The importer reads everything.ndfbin through ndf_explore.Model and recursively
pulls a unit's module graph into this format.  The validator checks the project
against data/reports/schema_reference.json (class/property/type/ref integrity).
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf
import ndf_explore as E

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DB = os.path.join(ROOT, "data", "ndf", "everything.ndfbin")
SCHEMA = os.path.join(ROOT, "data", "reports", "schema_reference.json")
SCHEMA_CLASSES = os.path.join(ROOT, "data", "reports", "schema_classes.json")

UNIT_CLASSES = ("TUniteAuSolDescriptor", "TUniteDescriptor", "TCompanyUnitDescriptor",
                "TBattleGroupDescriptor", "TBattleGroupInstanceDescriptor")
# module classes that are really "unit references"; keep them external
EXTERNAL_CLASSES = set(UNIT_CLASSES) | {
    "TBattleGroupDescriptorManager", "TStrategicMapInitialisationParameters",
}

SCALAR = {ndf.T_BOOL, ndf.T_INT8, ndf.T_INT16, ndf.T_UINT16,
          ndf.T_INT32, ndf.T_UINT32, ndf.T_LONG, ndf.T_FLOAT32,
          ndf.T_FLOAT64, ndf.T_TIME64, ndf.T_HASH}
TABLE = (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE)


class Project(object):
    def __init__(self, data=None):
        data = data or {}
        self.meta = data.get("meta") or {"schema": "wargame-rd-131544"}
        self.modules = data.get("modules") or {}
        self.units = data.get("units") or {}
        self.external = data.get("external") or {}

    # ---------------------------------------------------------- persistence
    def to_json(self):
        return {"meta": self.meta, "modules": self.modules,
                "units": self.units, "external": self.external}

    def save(self, path):
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.to_json(), f, ensure_ascii=False, indent=1)
        os.replace(tmp, path)       # atomic: never leaves a half-written project
        return path

    @classmethod
    def load(cls, path):
        if not os.path.exists(path):
            return cls()
        return cls(json.load(open(path, encoding="utf-8")))

    # -------------------------------------------------------------- editing
    def _unique(self, base, existing):
        if base not in existing:
            return base
        i = 2
        while "%s_%d" % (base, i) in existing:
            i += 1
        return "%s_%d" % (base, i)

    def add_module(self, cls, module_id=None, props=None):
        mid = module_id or cls.lower().replace("t", "", 1)
        mid = self._unique(mid, self.modules)
        self.modules[mid] = {"class": cls, "props": props or {}}
        return mid

    def clone_module(self, src_id, dst_id=None):
        """Deep-copy a module object (its props/reference graph is shallow-copied
        as JSON; referenced objects stay shared until cloned themselves)."""
        if src_id not in self.modules:
            raise KeyError("module not found: %s" % src_id)
        mid = self._unique(dst_id or (src_id + "_copy"), self.modules)
        self.modules[mid] = json.loads(json.dumps(self.modules[src_id]))
        return mid

    def add_unit(self, unit_id, props=None, modules=None, cls="TUniteAuSolDescriptor"):
        self.units[unit_id] = {"class": cls, "props": props or {},
                               "modules": modules or []}
        return unit_id

    def copy_unit(self, src_id, dst_id):
        if src_id not in self.units:
            raise KeyError("unit not found: %s" % src_id)
        src = json.loads(json.dumps(self.units[src_id]))
        self.units[dst_id] = src
        return dst_id

    def link(self, unit_id, controller, module_id, replace=True):
        if unit_id not in self.units:
            raise KeyError("unit not found: %s" % unit_id)
        if module_id not in self.modules:
            raise KeyError("module not found: %s" % module_id)
        mods = self.units[unit_id]["modules"]
        for m in mods:
            if m["controller"] == controller:
                if not replace:
                    mods.append({"controller": controller, "default": {"$ref": module_id}})
                else:
                    m["default"] = {"$ref": module_id}
                return
        mods.append({"controller": controller, "default": {"$ref": module_id}})

    def unlink(self, unit_id, controller):
        mods = self.units[unit_id]["modules"]
        self.units[unit_id]["modules"] = [m for m in mods if m["controller"] != controller]

    def target(self, ref):
        """'unit:NAME' or module id -> (kind, obj)."""
        if ref.startswith("unit:"):
            uid = ref[5:]
            if uid not in self.units:
                raise KeyError("unit not found: %s" % uid)
            return "unit", self.units[uid]
        if ref in self.modules:
            return "module", self.modules[ref]
        if ref in self.units:
            return "unit", self.units[ref]
        raise KeyError("target not found: %s (use unit:NAME for units)" % ref)

    def set_prop(self, target, prop, value):
        kind, obj = self.target(target)
        if kind == "unit":
            obj["props"][prop] = value
        else:
            obj["props"][prop] = value

    def rm_prop(self, target, prop):
        kind, obj = self.target(target)
        obj["props"].pop(prop, None)

    def del_module(self, module_id):
        self.modules.pop(module_id, None)
        for u in self.units.values():
            u["modules"] = [m for m in u["modules"]
                            if not (isinstance(m.get("default"), dict)
                                    and m["default"].get("$ref") == module_id)]
        for m in self.modules.values():
            m["props"] = {k: v for k, v in m["props"].items()
                          if not (isinstance(v, dict) and v.get("$ref") == module_id)}

    def refs_of(self, value, out):
        if isinstance(value, dict):
            if "$ref" in value:
                out.append(value["$ref"])
            else:
                for v in value.values():
                    self.refs_of(v, out)
        elif isinstance(value, list):
            for v in value:
                self.refs_of(v, out)
        return out


# --------------------------------------------------------------- import ndf
def value_to_json(m, val, project, importer, depth=0):
    t = val.type
    if t in SCALAR:
        return val.value
    if t in TABLE:
        s = m.n.strings[val.value] if 0 <= val.value < len(m.n.strings) else None
        return {"$str": s}
    if t == ndf.T_WIDESTRING:
        return {"$widestr": val.value}
    if t == ndf.T_LOCALISATIONHASH:
        return {"$hash": val.value}
    if t == ndf.T_TRANSTABLE:
        idx = val.value
        return {"$tran": m.n.trans[idx] if 0 <= idx < len(m.n.trans) else None}
    if t == ndf.T_OBJECTREF:
        oid = val.value[0]
        obj = m.by_id.get(oid)
        if obj is None:
            return {"$ext": "missing:%d" % oid}
        cls = m.cls(obj)
        if cls in EXTERNAL_CLASSES or depth > 12:
            name = m.debug.get(oid) or ("#%d" % oid)
            eid = project._unique("ext_" + name, project.external)
            project.external[eid] = {"class": cls, "name": name}
            return {"$unit": eid}
        return importer(obj)
    if t == ndf.T_LIST:
        return [value_to_json(m, x, project, importer, depth + 1) for x in (val.items or [])]
    if t == ndf.T_MAPLIST:
        return {"$map": [[value_to_json(m, k, project, importer, depth + 1),
                          value_to_json(m, v, project, importer, depth + 1)]
                         for k, v in (val.items or [])]}
    if t == ndf.T_MAP:
        k, v = val.items
        return {"$map": [[value_to_json(m, k, project, importer, depth + 1),
                          value_to_json(m, v, project, importer, depth + 1)]]}
    if t == ndf.T_REFERENCE:
        return {"$ext": "reference:%s" % str(val.value)[:40]}
    if t == ndf.T_UNSET:
        return {"$unset": True}
    if t == ndf.T_VECTOR:
        return {"$vec": list(val.value) if isinstance(val.value, (list, tuple))
                else val.value}
    if t in (ndf.T_TRIPPLEINT,):
        return {"$triple": list(val.value) if isinstance(val.value, (list, tuple))
                else val.value}
    if t in (ndf.T_EUGINT2, ndf.T_EUGFLOAT2):
        return {"$pair": list(val.value) if isinstance(val.value, (list, tuple))
                else val.value}
    if t in (ndf.T_COLOR32, ndf.T_COLOR128):
        return {"$color": str(val.value)[:40]}
    if t in (ndf.T_BLOB, ndf.T_ZIPBLOB):
        raw = val.value if isinstance(val.value, (bytes, bytearray)) else b""
        return {"$blob": len(raw)}
    return {"$ext": "unknown-type-%s" % t}


def import_unit(m, unit_name, project=None, reuse_by_oid=None):
    """Import one unit's module graph into a Project.

    reuse_by_oid: optional {ndf_oid: existing_project_module_id}; shared pristine
    objects are then referenced instead of duplicated (used when opening another
    unit into an already-populated project from /unit).
    """
    project = project or Project()
    unit = m.find(unit_name)
    if unit is None:
        raise KeyError("unit not found: %s" % unit_name)
    imported = {}      # ndf object id -> module id

    def import_object(obj):
        oid = obj.id
        if oid in imported:
            return {"$ref": imported[oid]}
        if reuse_by_oid and oid in reuse_by_oid:
            mid = reuse_by_oid[oid]
            imported[oid] = mid
            return {"$ref": mid}
        cls = m.cls(obj)
        base = m.debug.get(oid) or ("%s_%d" % (cls.lower(), oid))
        mid = project._unique(base, project.modules)
        imported[oid] = mid
        props = {}
        project.modules[mid] = {"class": cls, "props": props}
        for pid, val in obj.props:
            name = m.pname.get(pid)
            props[name] = value_to_json(m, val, project, import_object)
        return {"$ref": mid}

    # unit own props (Modules is handled separately)
    # Modules is a MapList: key ("TypeUnit", "ApparenceModel", ...) -> value.
    # A value is either a TModuleSelector (ControllerName/Default/Selection) or,
    # for simple modules, the module descriptor object itself (Flags, LinkTeam,
    # ApparenceModel, Transportable, Debug ...).  Keep both kinds, in order.
    props = {}
    entries = []
    for pid, val in unit.props:
        name = m.pname.get(pid)
        if name == "Modules":
            for item in (val.items or []):
                key = None
                if item.type == ndf.T_MAP:
                    _key, ref = item.items
                    if _key.type in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                        key = m.n.strings[_key.value]
                    sel = m.by_id.get(ref.value[0]) if ref.type == ndf.T_OBJECTREF else None
                elif item.type == ndf.T_OBJECTREF:
                    sel = m.by_id.get(item.value[0])
                else:
                    sel = None
                if sel is not None:
                    entries.append((key, sel))
            continue
        props[name] = value_to_json(m, val, project, import_object)

    module_links = []
    for key, sel in entries:
        if m.cls(sel) != "TModuleSelector":
            # direct module descriptor: ControllerName lives on the module itself
            ctrl = None
            for spid, sval in sel.props:
                if m.pname.get(spid) == "ControllerName" and sval.type == ndf.T_TABLESTRING:
                    ctrl = m.n.strings[sval.value]
                    break
            ref = import_object(sel)
            module_links.append({"controller": ctrl, "default": ref,
                                 "selection": [], "direct": True,
                                 **({"key": key} if key else {})})
            continue
        ctrl = None
        default = None
        selection = []
        for pid, val in sel.props:
            name = m.pname.get(pid)
            if name == "ControllerName":
                ctrl = value_to_json(m, val, project, import_object)
            elif name == "Default":
                default = value_to_json(m, val, project, import_object)
            elif name == "Selection":
                selection = [value_to_json(m, x, project, import_object)
                             for x in (val.items or [])]
        c = ctrl.get("$str") if isinstance(ctrl, dict) else ctrl
        module_links.append({"controller": c, "default": default,
                             "selection": selection})
    project.add_unit(m.debug.get(unit.id) or unit_name, props, module_links,
                     cls=m.cls(unit))
    return project, imported


# --------------------------------------------------------------- validation
def load_schema():
    if not os.path.exists(SCHEMA):
        return {}, set()
    schema = json.load(open(SCHEMA, encoding="utf-8"))
    classes = set(schema)
    if os.path.exists(SCHEMA_CLASSES):
        classes |= set(json.load(open(SCHEMA_CLASSES, encoding="utf-8")))
    return schema, classes


TYPE_CHECKS = {
    "Bool": lambda v: isinstance(v, bool),
    "Int32": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "UInt32": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "Int16": lambda v: isinstance(v, int),
    "UInt16": lambda v: isinstance(v, int),
    "Int8": lambda v: isinstance(v, int),
    "UInt8": lambda v: isinstance(v, int),
    "UInt64": lambda v: isinstance(v, int),
    "Int64": lambda v: isinstance(v, int),
    "Float32": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    "Float64": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    "TableString": lambda v: isinstance(v, dict) and "$str" in v,
    "WideString": lambda v: isinstance(v, dict) and "$widestr" in v,
    "LocalisationHash": lambda v: isinstance(v, dict) and "$hash" in v,
    "TransTableReference": lambda v: isinstance(v, dict) and "$tran" in v,
    "DescriptorId(u64)": lambda v: isinstance(v, dict) and ("$hash" in v or "$ext" in v),
    "ObjectReference": lambda v: isinstance(v, dict)
                       and any(k in v for k in ("$ref", "$unit", "$ext")),
    "List": lambda v: isinstance(v, list),
    "MapList": lambda v: isinstance(v, dict) and "$map" in v,
    "Vector": lambda v: isinstance(v, dict) and "$vec" in v,
    "TripleInt": lambda v: isinstance(v, dict) and "$triple" in v,
    "EugInt2": lambda v: isinstance(v, dict) and "$pair" in v,
    "EugFloat2": lambda v: isinstance(v, dict) and "$pair" in v,
    "Color32": lambda v: isinstance(v, dict) and "$color" in v,
    "Color128": lambda v: isinstance(v, dict) and "$color" in v,
    "Blob": lambda v: isinstance(v, dict) and "$blob" in v,
    "ZipBlob": lambda v: isinstance(v, dict) and "$blob" in v,
}


def validate(project, schema=None):
    if isinstance(schema, tuple):
        schema, classes = schema
    else:
        schema = schema if schema is not None else load_schema()[0]
        classes = set(schema) | (set(json.load(open(SCHEMA_CLASSES, encoding="utf-8")))
                                 if os.path.exists(SCHEMA_CLASSES) else set())
    errors, warnings = [], []

    def check_props(owner, kind, cls, props):
        if cls not in classes:
            warnings.append("%s %s: 类 %s 不在 schema 中" % (kind, owner, cls))
            return
        info = schema.get(cls)
        if info is None:
            return  # class exists but declares no properties
        declared = {r["prop"]: r["type"] for r in info["props"]}
        for name, val in props.items():
            if name not in declared:
                warnings.append("%s %s: %s 未声明属性 %s" % (kind, owner, cls, name))
                continue
            tynames = [t for t in declared[name].split("/") if t in TYPE_CHECKS]
            if tynames and not any(TYPE_CHECKS[t](val) for t in tynames):
                errors.append("%s %s: %s.%s 类型不符（期望 %s）" %
                              (kind, owner, cls, name, declared[name]))

    for mid, mod in project.modules.items():
        check_props(mid, "module", mod.get("class"), mod.get("props") or {})
    for uid, unit in project.units.items():
        check_props(uid, "unit", unit.get("class"), unit.get("props") or {})
        mods = unit.get("modules") or []
        if not mods:
            warnings.append("unit %s: 没有任何模块" % uid)
        ctrls = [m.get("controller") for m in mods]
        dups = {c for c in ctrls if ctrls.count(c) > 1}
        if dups:
            warnings.append("unit %s: 模块控制器重复 %s" % (uid, sorted(dups)))
        for link in mods:
            d = link.get("default")
            ctrl = link.get("controller")
            if d is None or (isinstance(d, dict) and d.get("$unset")):
                warnings.append("unit %s: 模块 %s 没有默认模块（Unset）" % (uid, ctrl))
                continue
            if not (isinstance(d, dict) and ("$ref" in d or "$ext" in d or "$unit" in d)):
                errors.append("unit %s: 模块 %s 的 default 不是引用" % (uid, ctrl))
                continue
            if "$ref" in d and d["$ref"] not in project.modules:
                errors.append("unit %s: 引用不存在的模块 %s" % (uid, d["$ref"]))
            if "$unit" in d and d["$unit"] not in project.external:
                errors.append("unit %s: 引用不存在的外部对象 %s" % (uid, d["$unit"]))

    # reference integrity in module props + cycle detection
    for mid, mod in project.modules.items():
        refs = project.refs_of(mod.get("props") or {}, [])
        for r in refs:
            if r not in project.modules:
                errors.append("module %s: 引用不存在的模块 %s" % (mid, r))
    graph = {mid: [r for r in project.refs_of(mod.get("props") or {}, [])
                   if r in project.modules]
             for mid, mod in project.modules.items()}
    state = {}

    def dfs(node, stack):
        state[node] = 1
        for nxt in graph.get(node, []):
            if state.get(nxt) == 1:
                errors.append("引用成环：%s" % " -> ".join(stack + [nxt]))
            elif state.get(nxt) is None:
                dfs(nxt, stack + [nxt])
        state[node] = 2

    for n in graph:
        if state.get(n) is None:
            dfs(n, [n])
    return errors, warnings


# ------------------------------------------------------------------- tree
def value_text(val, limit=48):
    if isinstance(val, dict):
        if "$ref" in val:
            return "@" + val["$ref"]
        if "$unit" in val:
            return "~" + val["$unit"]
        if "$str" in val:
            return "'%s'" % (val["$str"] or "")
        if "$tran" in val:
            return "TRAN:" + str(val["$tran"])
        if "$hash" in val:
            return "hash:%s" % val["$hash"]
        if "$map" in val:
            return "map[%d]" % len(val["$map"])
        return json.dumps(val, ensure_ascii=False)[:limit]
    if isinstance(val, list):
        return "[%d]" % len(val)
    return str(val)


def tree_lines(project, uid, indent=0, seen=None):
    seen = seen or set()
    unit = project.units[uid]
    pad = "  " * indent
    lines = ["%sunit %s  (%s)" % (pad, uid, unit.get("class"))]
    for link in unit.get("modules") or []:
        ctrl = link.get("controller")
        d = link.get("default") or {}
        ref = d.get("$ref") if isinstance(d, dict) else None
        if ref and ref in project.modules:
            mod = project.modules[ref]
            lines.append("%s  + %-28s -> %s (%s)" % (pad, ctrl, ref, mod.get("class")))
            if ref not in seen:
                seen.add(ref)
                lines.extend(module_tree(project, ref, indent + 2, seen))
        else:
            lines.append("%s  + %-28s -> %s" % (pad, ctrl, value_text(d)))
    return lines


def module_tree(project, mid, indent=0, seen=None):
    seen = seen or set()
    mod = project.modules.get(mid)
    if mod is None:
        return ["%s%s (missing)" % ("  " * indent, mid)]
    pad = "  " * indent
    lines = []
    for name, val in (mod.get("props") or {}).items():
        if isinstance(val, dict) and val.get("$ref") in project.modules:
            ref = val["$ref"]
            cls = project.modules[ref].get("class")
            lines.append("%s%s = %s (%s)" % (pad, name, ref, cls))
            if ref not in seen:
                seen.add(ref)
                lines.extend(module_tree(project, ref, indent + 1, seen))
        elif isinstance(val, dict) and "$map" in val:
            refs = [v for _k, v in val["$map"]
                    if isinstance(v, dict) and v.get("$ref") in project.modules]
            lines.append("%s%s = map[%d]%s" % (pad, name, len(val["$map"]),
                                               ("（含 %d 个引用）" % len(refs)) if refs else ""))
            for ref in refs:
                lines.append("%s  %s" % (pad, ref))
                if ref not in seen:
                    seen.add(ref)
                    lines.extend(module_tree(project, ref, indent + 2, seen))
        elif isinstance(val, list):
            refs = [v["$ref"] for v in val
                    if isinstance(v, dict) and v.get("$ref") in project.modules]
            lines.append("%s%s = [%d]%s" % (pad, name, len(val),
                                            ("（refs: %s）" % ", ".join(refs)) if refs else ""))
            for ref in refs:
                if ref not in seen:
                    seen.add(ref)
                    lines.extend(module_tree(project, ref, indent + 1, seen))
        else:
            lines.append("%s%s = %s" % (pad, name, value_text(val)))
    return lines


def show_target(project, ref):
    kind, obj = project.target(ref)
    lines = ["%s %s  class=%s" % (kind, ref, obj.get("class"))]
    if kind == "unit":
        lines.append("properties:")
        for k, v in (obj.get("props") or {}).items():
            lines.append("  %-30s %s" % (k, value_text(v)))
        lines.append("modules:")
        for link in obj.get("modules") or []:
            lines.append("  %-30s %s" % (link.get("controller"), value_text(link.get("default"))))
    else:
        lines.append("properties:")
        for k, v in (obj.get("props") or {}).items():
            lines.append("  %-30s %s" % (k, value_text(v)))
    return lines


if __name__ == "__main__":
    m = E.Model(DEFAULT_DB)
    project, imported = import_unit(m, sys.argv[1] if len(sys.argv) > 1 else "Unit_T34_85M")
    print("modules:", len(project.modules), " units:", len(project.units),
          " external:", len(project.external))
    print("\n".join(tree_lines(project, list(project.units)[0])[:40]))
    errs, warns = validate(project)
    print("\nerrors:", len(errs), " warnings:", len(warns))
    for e in errs[:10]:
        print("  E", e)
    for w in warns[:10]:
        print("  W", w)
