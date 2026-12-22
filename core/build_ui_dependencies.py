"""Build editor-side dependency / lookup tables for the /unit object editor.

Outputs (all under data/editor/):
  dependencies.json       allowed direct reference targets per (class, prop)
                          + allowed top-level module controller/classes per unit class
  unit_catalog.json       2,204 playable units for the UpgradeRequire chooser
  localisation_tc.json    u64 LocalisationHash -> Chinese (tc) text (from game .dic files)

The dependency tables are derived from the pristine everything.ndfbin by
observing what game data actually references. They are intentionally an
allow-list: the editor must not accept a child reference that the original
game never uses in that slot (e.g. a Tracks cosmetic operator inside
TCriticalEffectModuleDescriptor.EffectsFromTerrain, or a TArmorDescriptor as
a direct unit module).

Run:  python core/build_ui_dependencies.py
"""
import collections
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ndf  # noqa: E402
import ndf_explore as NE  # noqa: E402

OUT_DIR = os.path.join(ROOT, "data", "editor")
OUT_DEPS = os.path.join(OUT_DIR, "dependencies.json")
OUT_UNITS = os.path.join(OUT_DIR, "unit_catalog.json")
OUT_LOC = os.path.join(OUT_DIR, "localisation_tc.json")
DEFAULT_DB = os.path.join(ROOT, "data", "ndf", "everything.ndfbin")
UNIT_CLASSES = ["TUniteAuSolDescriptor", "TUniteDescriptor"]


def sval(m, val):
    """TableString/TableStringFile -> text, otherwise None."""
    if val is not None and val.type in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
        return m.n.strings[val.value]
    return None


def prop_val(o, pname, name):
    for pid, val in o.props:
        if pname.get(pid) == name:
            return val
    return None


def ref_classes(m, val, out):
    """Collect every ObjectReference target class in a value tree (no follow)."""
    if isinstance(val, tuple):
        for x in val:
            ref_classes(m, x, out)
        return
    t = val.type
    if t == ndf.T_OBJECTREF:
        tgt = m.by_id.get(val.value[0])
        if tgt is not None:
            out.add(m.cls(tgt))
    elif t == ndf.T_LIST or t == ndf.T_MAPLIST:
        for it in (val.items or []):
            if isinstance(it, tuple):     # embedded key/value pair
                ref_classes(m, it, out)
            elif it.type == ndf.T_MAP:    # list of key/value pairs as Value
                ref_classes(m, it.items[1], out)
            else:
                ref_classes(m, it, out)
    elif t == ndf.T_MAP:
        if isinstance(val.items, tuple):
            ref_classes(m, val.items, out)
        else:
            ref_classes(m, val.items[1], out)


def build_reference_targets(m, n):
    out = {}
    for o in n.objects:
        cls = m.cls(o)
        cd = out.setdefault(cls, {})
        for pid, val in o.props:
            pname = m.pname.get(pid)
            if not pname:
                continue
            targets = set()
            ref_classes(m, val, targets)
            if not targets:
                continue
            pd = cd.setdefault(pname, {})
            for tc in targets:
                pd[tc] = pd.get(tc, 0) + 1
    # deterministic order
    for cls in out:
        for pn in out[cls]:
            out[cls][pn] = dict(sorted(out[cls][pn].items(), key=lambda kv: (-kv[1], kv[0])))
    return out


def build_unit_modules(m, n):
    """For each unit class: controller -> allowed descriptor classes + slot keys.

    A module selector may carry alternatives via Selection[i].Descriptor when
    Default is unset (GhostManager / Cadavre on T-34, etc); those classes are
    allowed too. The class does NOT follow arbitrary OREF chains - only the
    immediate selector/default/filter.descriptor relation that the game uses.
    """
    res = {}
    for cname in UNIT_CLASSES:
        if cname not in n.classes:
            continue
        cid = n.classes.index(cname)
        controllers = {}
        for o in n.objects:
            if o.class_id != cid:
                continue
            mv = prop_val(o, m.pname, "Modules")
            if mv is None or mv.type != ndf.T_LIST:
                continue
            for it in (mv.items or []):
                if isinstance(it, tuple):
                    key, ref = it
                elif it.type == ndf.T_MAP:
                    key, ref = it.items
                else:
                    continue
                if ref.type != ndf.T_OBJECTREF:
                    continue
                slot = sval(m, key)
                tgt = m.by_id.get(ref.value[0])
                if tgt is None:
                    continue
                tc = m.cls(tgt)
                if tc == "TModuleSelector":
                    ctrl = sval(m, prop_val(tgt, m.pname, "ControllerName"))
                    if not ctrl:
                        continue
                    rec = controllers.setdefault(ctrl, {"classes": collections.Counter(),
                                                        "slots": collections.Counter()})
                    if slot:
                        rec["slots"][slot] += 1
                    dv = prop_val(tgt, m.pname, "Default")
                    if dv is not None and dv.type == ndf.T_OBJECTREF:
                        dt = m.by_id.get(dv.value[0])
                        if dt is not None:
                            rec["classes"][m.cls(dt)] += 1
                    sv = prop_val(tgt, m.pname, "Selection")
                    if sv is not None and sv.type == ndf.T_LIST:
                        for fit in (sv.items or []):
                            if fit.type != ndf.T_OBJECTREF:
                                continue
                            ft = m.by_id.get(fit.value[0])
                            if ft is None:
                                continue
                            dv2 = prop_val(ft, m.pname, "Descriptor")
                            if dv2 is not None and dv2.type == ndf.T_OBJECTREF:
                                dt2 = m.by_id.get(dv2.value[0])
                                if dt2 is not None:
                                    rec["classes"][m.cls(dt2)] += 1
                else:
                    ctrl = sval(m, prop_val(tgt, m.pname, "ControllerName"))
                    if not ctrl:
                        continue
                    rec = controllers.setdefault(ctrl, {"classes": collections.Counter(),
                                                        "slots": collections.Counter()})
                    if slot:
                        rec["slots"][slot] += 1
                    rec["classes"][tc] += 1
        out = {}
        for ctrl, rec in controllers.items():
            out[ctrl] = {
                "classes": dict(sorted(rec["classes"].items(), key=lambda kv: (-kv[1], kv[0]))),
                "slots": sorted(rec["slots"]),
            }
        res[cname] = out
    return res


def build_unit_catalog():
    p = os.path.join(ROOT, "data", "schema", "units.json")
    if not os.path.exists(p):
        return []
    arr = json.load(open(p, encoding="utf-8"))
    out = []
    for u in arr:
        raw_name = u.get("alias") or u.get("name_en") or u.get("unit") or ""
        display_name = re.sub(r"#(?:command|reco\d+)\b", " ", raw_name)
        display_name = re.sub(r"\s+", " ", display_name).strip()
        out.append({
            "id": u.get("unit"),
            "name": raw_name,
            "display_name": display_name or raw_name or u.get("unit"),
            "name_en": u.get("name_en") or "",
            "country": u.get("country") or "",
            "year": u.get("year"),
            "factory": u.get("factory"),
            "role": u.get("role") or "",
        })
    out.sort(key=lambda x: ((x["display_name"] or "").lower(), x["id"] or ""))
    return out


def build_localisation():
    import game_data
    import schema_audit
    g = game_data.GameData()
    # The installed game exposes no cn/chi language pack; "tc" is the only
    # Chinese (Traditional) localisation set (325 .dic files, 11,992 keys).
    idx, files = schema_audit.load_dic_index(g, "tc")
    return {
        "meta": {
            "lang": "tc",
            "dic_files": files,
            "entries": len(idx),
            "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
            "note": "u64 LocalisationHash -> Traditional Chinese text, from the installed game's pc/localisation/tc .dic files (the CN/CHI language pack is not installed). Editor preview only; does not edit the game archives.",
        },
        "entries": {str(k): v for k, v in sorted(idx.items())},
    }


def _collect_hashes(val, out):
    """Collect all LocalisationHash values in a value tree (u64 ints, exact)."""
    t = val.type
    if t == ndf.T_LOCALISATIONHASH:
        out.add(int(val.value))
    elif t in (ndf.T_LIST, ndf.T_MAPLIST):
        for it in (val.items or []):
            if isinstance(it, tuple):
                for x in it:
                    _collect_hashes(x, out)
            elif it.type == ndf.T_MAP:
                _collect_hashes(it.items[1], out)
            else:
                _collect_hashes(it, out)
    elif t == ndf.T_MAP:
        if isinstance(val.items, tuple):
            for x in val.items:
                _collect_hashes(x, out)
        else:
            _collect_hashes(val.items[1], out)


def build_hash_options(m, n, locale_entries):
    """Observed LocalisationHash values per (class, prop) -> labelled options.

    These are the ONLY values the editor offers for a hash field (instead of
    the full 11,992-key dictionary): e.g. Training=5 values, CIWS=6,
    Sailing=3, UnitTypeTokens=6. Names (NameInMenuToken/CompanyName) are
    short-circuited to read-only display in the UI and intentionally omitted.
    """
    counter = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for o in n.objects:
        cls = m.cls(o)
        for pid, val in o.props:
            pname = m.pname.get(pid)
            if not pname or pname in ("NameInMenuToken", "CompanyName"):
                continue
            hs = set()
            _collect_hashes(val, hs)
            if not hs:
                continue
            for h in hs:
                counter[cls][pname][str(h)] += 1
    out = {}
    for cls, props in counter.items():
        for pname, counts in props.items():
            arr = [{"hash": h, "text": locale_entries.get(h, ""), "count": c}
                   for h, c in counts.items()]
            arr.sort(key=lambda x: ((x["text"] or "\uffff" + x["hash"]).lower(), len(x["hash"]), x["hash"]))
            out.setdefault(cls, {})[pname] = arr
    # UnitTypeTokens has a seventh valid token (Naval) that no unit uses in the
    # pristine data: it exists only in TypeUnit.Filters[3] / the deck rule table.
    # Add it so the selector is complete, and disambiguate the two tc "海軍"
    # labels (Marine vs Naval) with the semantic notes from the deep dossier.
    utt = out.get("TUniteAuSolDescriptor", {}).get("UnitTypeTokens")
    if utt is not None:
        if not any(x["hash"] == "62506243794138" for x in utt):
            utt.append({"hash": "62506243794138", "text": locale_entries.get("62506243794138", "海軍"), "count": 0})
        notes = {"62506242455587": "Marine 陆战队（有单位使用）",
                 "62506243794138": "Naval 海军牌组（原版 0 个单位使用）"}
        for x in utt:
            if x["hash"] in notes:
                x["note"] = notes[x["hash"]]
        utt.sort(key=lambda x: ((x["text"] or "\uffff" + x["hash"]).lower(), len(x["hash"]), x["hash"]))
    return out


def main():
    t0 = time.time()
    m = NE.Model(DEFAULT_DB)
    n = m.n
    os.makedirs(OUT_DIR, exist_ok=True)
    loc_entries = {}
    try:
        loc = build_localisation()
        json.dump(loc, open(OUT_LOC, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        loc_entries = loc["entries"]
        print("localisation_tc:", loc["meta"]["entries"], "entries from", loc["meta"]["dic_files"], "dic files")
    except Exception as exc:  # noqa: BLE001
        print("localisation_tc skipped:", type(exc).__name__, exc)
    deps = {
        "meta": {
            "source": "data/ndf/everything.ndfbin",
            "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
            "note": "Derived from pristine game data. Allowed targets are observed (class, prop) -> ObjectReference target classes; unit_modules is controller -> allowed descriptor classes incl. selector Selection[].Descriptor alternatives; hash_options are observed LocalisationHash values per (class, prop) with tc labels.",
        },
        "reference_targets": build_reference_targets(m, n),
        "unit_modules": build_unit_modules(m, n),
        "hash_options": build_hash_options(m, n, loc_entries),
    }
    json.dump(deps, open(OUT_DEPS, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("dependencies:", len(deps["reference_targets"]), "classes,",
          sum(len(v) for v in deps["reference_targets"].values()), "class-props;",
          {k: len(v) for k, v in deps["unit_modules"].items()}, "controllers")

    cat = build_unit_catalog()
    json.dump({"meta": {"generated": time.strftime("%Y-%m-%d %H:%M:%S"), "count": len(cat),
                        "note": "Playable TUniteAuSolDescriptor units from data/schema/units.json; for UpgradeRequire chooser."},
               "units": cat}, open(OUT_UNITS, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("unit_catalog:", len(cat))

    print("done in %.2fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
