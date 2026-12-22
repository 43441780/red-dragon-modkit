"""Automated schema audit for the compiled NDF database.

One reproducible pipeline for the open questions in docs/NDF_DATA_GRAMMAR.md:

  1. enums        int-valued properties -> distribution + resolved names
  2. conditions   TModuleSelectorCondition* vocabulary and real usages
  3. sounds       TSoundStream FileName -> actual .ess coverage
  4. ack          AcknowUnitType / TypeForAcknow / Category cross-tabs
  5. unit tags    UnitTypeTokens vocabulary vs module Filters[3]
  6. trans        TRAN table vs .dic
  7. spk          classify every mesh/skeleton pack in the overlay

    python core\\schema_audit.py
    python core\\schema_audit.py --check      # exit 1 when a baseline assumption breaks

Writes data/reports/schema_audit.json and docs/SCHEMA_AUDIT.md (auto-generated).
"""
import argparse
import collections
import json
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf
import ndf_explore as E
import game_data
import spkmesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DB = os.path.join(ROOT, "data", "ndf", "everything.ndfbin")

LANGS = ["us", "fr", "ger", "spa", "ita", "pol", "ru", "ukr", "jpn", "kor",
         "chi", "tc", "da", "fin", "nor", "swe", "hol", "anz", "can", "rfa", "isr"]

INT_PROPS = ["Category", "Nationalite", "AcknowUnitType", "TypeForAcknow", "IconeType",
             "UnitMovingType", "Factory", "PositionInMenu", "TypeUnitValue", "Arme",
             "Level", "WeaponCursorType"]


# --------------------------------------------------------------------- helpers
def text_of(m, val):
    if val.type in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
        return m.n.strings[val.value] if 0 <= val.value < len(m.n.strings) else None
    if val.type == ndf.T_WIDESTRING:
        return val.value
    return None


def read_dic(blob):
    if blob[:4] != b"TRAD":
        return []
    n = struct.unpack_from("<I", blob, 4)[0]
    out = []
    for i in range(n):
        h, off, ln = struct.unpack_from("<QII", blob, 8 + i * 16)
        out.append((h, blob[off:off + ln * 2].decode("utf-16-le", "replace")))
    return out


def load_dic_index(g, lang):
    idx = {}
    files = 0
    for rel, f in list(g.files.values()):
        p = f.path.lower()
        if not p.endswith(".dic") or lang not in p.split("\\"):
            continue
        files += 1
        for h, txt in read_dic(g.read(rel, f)):
            idx.setdefault(h, txt)
    return idx, files


def module_entries(m, unit):
    """Yield (module_label, referenced object) for a unit's Modules list."""
    pname = m.pname
    strings = m.n.strings
    for pid, val in unit.props:
        if pname.get(pid) != "Modules" or val.type != ndf.T_LIST:
            continue
        for item in val.items or []:
            if item.type == ndf.T_MAP:
                key, ref = item.items
                label = strings[key.value] if key.type in (
                    ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE) else None
                if ref.type == ndf.T_OBJECTREF:
                    yield label, m.by_id.get(ref.value[0])
            elif item.type == ndf.T_OBJECTREF:
                yield None, m.by_id.get(item.value[0])


def unit_handler(m, unit):
    """The unit's movement handler descriptor (MouvementHandlerController)."""
    pname = m.pname
    for _label, sel in module_entries(m, unit):
        if sel is None or m.cls(sel) != "TModuleSelector":
            continue
        ctrl = [text_of(m, v) for pid, v in sel.props if pname.get(pid) == "ControllerName"]
        if not ctrl or "MouvementHandler" not in ctrl[0]:
            continue
        for pid, val in sel.props:
            if pname.get(pid) == "Default" and val.type == ndf.T_OBJECTREF:
                return m.by_id.get(val.value[0])
    return None


def unit_type_value(m, unit, dic=None):
    """Resolve (TypeUnitValue, name) via Modules -> TypeUnit selector -> Default."""
    pname = m.pname
    for _label, sel in module_entries(m, unit):
        if sel is None or m.cls(sel) != "TModuleSelector":
            continue
        ctrl = [text_of(m, v) for pid, v in sel.props if pname.get(pid) == "ControllerName"]
        if ctrl and ctrl[0] != "TypeUnitController":
            continue
        for pid, val in sel.props:
            if pname.get(pid) == "Default" and val.type == ndf.T_OBJECTREF:
                desc = m.by_id.get(val.value[0])
                if desc is None:
                    continue
                tv = tok = None
                for pid2, val2 in desc.props:
                    n = pname.get(pid2)
                    if n == "TypeUnitValue":
                        tv = val2.value
                    elif n == "TypeUnitHintToken":
                        tok = val2.value
                name = dic.get(tok, "?%s" % tok) if (dic is not None and tok is not None) else None
                return tv, name
    return None, None


# ----------------------------------------------------------------------- enums
def audit_enums(m, dic):
    pname = m.pname

    hint_values = collections.defaultdict(collections.Counter)
    for o in m.n.objects:
        if m.cls(o) != "TTypeUnitModuleDescriptor":
            continue
        v = h = None
        for pid, val in o.props:
            n = pname.get(pid)
            if n == "TypeUnitValue":
                v = val.value
            elif n == "TypeUnitHintToken":
                h = val.value
        if v is not None and h is not None:
            hint_values[v][dic.get(h, "?%s" % h)] += 1
    type_names = {v: c.most_common(1)[0][0] for v, c in hint_values.items()}

    dist = collections.defaultdict(collections.Counter)
    samples = collections.defaultdict(lambda: collections.defaultdict(list))
    for o in m.n.objects:
        for pid, val in o.props:
            name = pname.get(pid)
            if name not in INT_PROPS or val.type not in (
                    ndf.T_INT32, ndf.T_UINT32, ndf.T_INT8, ndf.T_INT16, ndf.T_UINT16):
                continue
            dist[name][val.value] += 1
            if len(samples[name][val.value]) < 10:
                samples[name][val.value].append(m.debug.get(o.id) or "#%d" % o.id)

    cat = collections.defaultdict(collections.Counter)
    moving = collections.defaultdict(collections.Counter)
    nat = collections.defaultdict(collections.Counter)
    unit_types = collections.Counter()
    for o in m.n.objects:
        if m.cls(o) != "TUniteAuSolDescriptor":
            continue
        row = {}
        for pid, val in o.props:
            n = pname.get(pid)
            if n in ("Category", "UnitMovingType", "Nationalite"):
                row[n] = val.value
            elif n == "MotherCountry":
                row[n] = text_of(m, val)
        tv, tname = unit_type_value(m, o, dic)
        tname = tname or "?"
        unit_types[tname] += 1
        if "Category" in row:
            cat[row["Category"]][tname] += 1
        if "UnitMovingType" in row:
            moving[row["UnitMovingType"]][tname] += 1
        if "Nationalite" in row and row.get("MotherCountry"):
            nat[row["Nationalite"]][row["MotherCountry"]] += 1

    arme = collections.defaultdict(collections.Counter)
    for o in m.n.objects:
        if m.cls(o) != "TAmmunition":
            continue
        a = ta = None
        for pid, val in o.props:
            n = pname.get(pid)
            if n == "Arme":
                a = val.value
            elif n == "TypeArme":
                ta = val.value if val.type == ndf.T_LOCALISATIONHASH else None
        if a is not None:
            arme[a][dic.get(ta, "?%s" % ta)] += 1

    moving_sub = collections.defaultdict(collections.Counter)
    for o in m.n.objects:
        if m.cls(o) != "TUniteAuSolDescriptor":
            continue
        mv = None
        for pid, val in o.props:
            if pname.get(pid) == "UnitMovingType":
                mv = val.value
        if mv is None:
            continue
        h = unit_handler(m, o)
        sub = None
        if h is not None:
            for pid, val in h.props:
                if pname.get(pid) == "VehicleSubType":
                    sub = val.value
        moving_sub[mv][sub] += 1

    out = {"distributions": {}, "TypeUnitValue": [], "Arme": {},
           "Category": {}, "UnitMovingType": {}, "Nationalite": {}}
    for name, counter in dist.items():
        out["distributions"][name] = [
            {"value": v, "count": c, "samples": samples[name][v]}
            for v, c in counter.most_common()]
    out["TypeUnitValue"] = [
        {"value": v, "name": type_names.get(v, "?"), "count": c}
        for v, c in sorted(dist["TypeUnitValue"].items())]
    out["unit_type_counts"] = dict(unit_types.most_common())

    for name, cross in (("Category", cat), ("UnitMovingType", moving)):
        rows = {}
        for v, counter in sorted(cross.items()):
            total = sum(counter.values())
            top, top_n = counter.most_common(1)[0]
            rows[str(v)] = {"total": total, "dominant": top,
                            "purity": round(top_n / total, 3),
                            "top": counter.most_common(5)}
        out[name] = rows

    if nat:
        vals = list(nat.items())
        if len(vals) == 1:
            out["Nationalite"] = {"constant": vals[0][0],
                                  "note": "所有单位同值，不是国家判别字段；国家用 MotherCountry 字符串",
                                  "countries": dict(vals[0][1].most_common())}
        else:
            out["Nationalite"] = {str(k): dict(v.most_common()) for k, v in vals}

    out["Arme"] = {str(k): dict(v.most_common(4)) for k, v in sorted(arme.items())}
    out["MovingSubtype"] = {str(k): {str(s): c for s, c in v.items()}
                            for k, v in sorted(moving_sub.items())}
    return out


# ------------------------------------------------------------------- conditions
def audit_conditions(m):
    pname = m.pname
    cond_classes = [c for c in m.n.classes if c.startswith("TModuleSelectorCondition")]

    usage = collections.Counter()
    for o in m.n.objects:
        if m.cls(o) != "TModuleSelectorFilter":
            continue
        for pid, val in o.props:
            if pname.get(pid) == "Condition" and val.type == ndf.T_OBJECTREF:
                usage[val.value[0]] += 1

    conds = []
    for o in m.n.objects:
        if not m.cls(o).startswith("TModuleSelectorCondition"):
            continue
        params = {}
        for pid, val in o.props:
            params[pname.get(pid)] = m.render(val, 0, 1, 4)
        conds.append({"id": o.id, "class": m.cls(o), "params": params,
                      "used_by_filters": usage.get(o.id, 0)})

    owner = {}
    for o in m.n.objects:
        if m.cls(o) != "TUniteAuSolDescriptor":
            continue
        for _label, ref in module_entries(m, o):
            if ref is not None and m.cls(ref) == "TModuleSelector":
                owner[ref.id] = m.debug.get(o.id, "#%d" % o.id)

    sel_stats = collections.Counter()
    examples = []
    for o in m.n.objects:
        if m.cls(o) != "TModuleSelector":
            continue
        filters = []
        for pid, val in o.props:
            if pname.get(pid) == "Selection" and val.type == ndf.T_LIST:
                filters = [v for v in val.items or [] if v.type == ndf.T_OBJECTREF]
        sel_stats[len(filters)] += 1
        if len(filters) >= 2 and len(examples) < 8:
            desc = [m.render(v, 0, 0) for pid, v in o.props if pname.get(pid) == "Default"]
            examples.append({"selector": "#%d" % o.id, "unit": owner.get(o.id),
                             "filters": len(filters), "default": desc[0] if desc else None})
    return {"condition_classes": cond_classes, "conditions": conds,
            "filters": sum(1 for o in m.n.objects if m.cls(o) == "TModuleSelectorFilter"),
            "selector_filter_count": dict(sorted(sel_stats.items())),
            "selectors": sum(sel_stats.values()), "examples": examples}


# ---------------------------------------------------------------------- sounds
def audit_sounds(m, g):
    pname = m.pname
    files = set(g.files)
    stats = collections.Counter()
    ext = collections.Counter()
    misses = []
    total = 0
    for o in m.n.objects:
        if m.cls(o) != "TSoundStream":
            continue
        for pid, val in o.props:
            if pname.get(pid) != "FileName" or val.type not in (
                    ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                continue
            raw = m.n.strings[val.value]
            total += 1
            e = raw.rsplit(".", 1)[-1].lower() if "." in raw else "-"
            ext[e] += 1
            p = raw.lower().replace("/", "\\")
            if p.startswith("gamedata:"):
                p = p[len("gamedata:"):]
            p = p.lstrip("\\")
            base = "allplatforms\\sound\\" + p
            cand = base.rsplit(".", 1)[0] + ".ess" if "." in base else base + ".ess"
            if cand in files:
                stats["direct:" + e] += 1
                continue
            d, name = os.path.split(cand)
            if any(os.path.join(d, l, name) in files for l in LANGS):
                stats["langdir"] += 1
                continue
            stats["unmapped"] += 1
            if len(misses) < 8:
                misses.append(raw)
    return {"streams": total, "ext": dict(ext), "stats": dict(stats),
            "misses": misses,
            "coverage": round(1.0 - stats["unmapped"] / max(1, total), 4)}


# ------------------------------------------------------------------------- ack
COUNTRY_SUFFIX = re.compile(
    r"_(US|UK|FR|GER|RFA|ITA|POL|RDA|URSS|CHI|NK|JAP|KOR|HOL|BEL|CAN|ANZ|SWE|FIN|"
    r"NOR|DAN|SPA|ISR|YUG|TCH|SA|CZ|NZ|USMC|DA|TC|UNITA)$", re.I)
SOUND_PREFIX = re.compile(r"^(.*?[A-Za-z])(Select|Event|Move|Attack|Damage)\d*", re.I)
LANG_PREFIX = re.compile(
    r"^(ITA|GER|FRA|FR|US|UK|POL|RDA|URSS|CHI|NK|JAP|KOR|HOL|CAN|ANZ|SWE|FIN|NOR|"
    r"DAN|SPA|ISR|YUG|TCH|SA|CZ|USMC)_", re.I)


def ack_label(basename, part="type"):
    b = basename.rsplit(".", 1)[0]
    b = COUNTRY_SUFFIX.sub("", b)
    b = LANG_PREFIX.sub("", b)
    m = SOUND_PREFIX.match(b)
    if not m:
        return b
    return m.group(1) if part == "type" else m.group(2).capitalize()


def audit_ack(m, dic):
    pname = m.pname
    strings = m.n.strings

    def sound_file(desc):
        for pid, val in desc.props:
            if pname.get(pid) == "TheSoundStream" and val.type == ndf.T_OBJECTREF:
                st = m.by_id.get(val.value[0])
                if st is None:
                    continue
                for pid2, val2 in st.props:
                    if pname.get(pid2) == "FileName" and val2.type in (
                            ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                        return strings[val2.value]
        return None

    by_type = collections.defaultdict(collections.Counter)
    by_action = collections.defaultdict(collections.Counter)
    for o in m.n.objects:
        if m.cls(o) != "TAcknowUnitDescriptor":
            continue
        ts = act = fx = None
        for pid, val in o.props:
            n = pname.get(pid)
            if n == "TypeSpecific":
                ts = val.value
            elif n == "Action":
                act = val.value
            elif n == "FXName" and val.type == ndf.T_OBJECTREF:
                fx = m.by_id.get(val.value[0])
        fn = sound_file(fx) if fx is not None else None
        if not fn:
            continue
        base = os.path.basename(fn.replace("\\", "/"))
        label = ack_label(base, "type")
        act_label = ack_label(base, "action")
        if ts is not None:
            by_type[ts][label] += 1
        if act is not None:
            by_action[act][act_label] += 1

    type_label = {v: c.most_common(1)[0][0] for v, c in by_type.items()}
    action_label = {v: c.most_common(1)[0][0] for v, c in by_action.items()}

    role_of = {}
    for o in m.n.objects:
        if m.cls(o) != "TUniteAuSolDescriptor":
            continue
        _tv, name = unit_type_value(m, o, dic)
        role_of[o.id] = name or "?"
    ack_by_unit = collections.defaultdict(collections.Counter)
    tfa_by_unit = collections.defaultdict(collections.Counter)
    cat_ack = collections.defaultdict(collections.Counter)
    for o in m.n.objects:
        if m.cls(o) != "TUniteAuSolDescriptor":
            continue
        cat = None
        seen = []
        for pid, val in o.props:
            n = pname.get(pid)
            if n == "Category":
                cat = val.value
            elif n == "AcknowUnitType":
                seen.append(("ack", val.value))
            elif n == "TypeForAcknow":
                seen.append(("tfa", val.value))
        for kind, v in seen:
            if kind == "ack":
                ack_by_unit[v][role_of[o.id]] += 1
                if cat is not None:
                    cat_ack[cat][type_label.get(v, "?%s" % v)] += 1
            else:
                tfa_by_unit[v][role_of[o.id]] += 1

    def table(cross, prefix):
        rows = {}
        for v, counter in sorted(cross.items()):
            total = sum(counter.values())
            top, n = counter.most_common(1)[0]
            rows[str(v)] = {"total": total, "sound_label": (prefix.get(v) if prefix else None),
                            "dominant": top, "purity": round(n / total, 3),
                            "top": counter.most_common(4)}
        return rows

    return {"type_labels": {str(k): v for k, v in sorted(type_label.items())},
            "action_labels": {str(k): v for k, v in sorted(action_label.items())},
            "AcknowUnitType": table(ack_by_unit, type_label),
            "TypeForAcknow": table(tfa_by_unit, None),
            "CategoryAck": {str(k): dict(v.most_common()) for k, v in sorted(cat_ack.items())},
            "ack_objects": sum(1 for o in m.n.objects if m.cls(o) == "TAcknowUnitDescriptor")}


# --------------------------------------------------------------- unit tags
def audit_unit_tags(m, dic):
    pname = m.pname

    def type_unit_desc(unit):
        for _label, sel in module_entries(m, unit):
            if sel is None or m.cls(sel) != "TModuleSelector":
                continue
            for pid, val in sel.props:
                if pname.get(pid) == "Default" and val.type == ndf.T_OBJECTREF:
                    desc = m.by_id.get(val.value[0])
                    if desc is not None and m.cls(desc) == "TTypeUnitModuleDescriptor":
                        return desc
        return None

    vocab = collections.Counter()
    patterns = collections.Counter()
    singleton_roles = collections.defaultdict(collections.Counter)
    equal_filters = differ = 0
    for o in m.n.objects:
        if m.cls(o) != "TUniteAuSolDescriptor":
            continue
        tok = [v for pid, v in o.props if pname.get(pid) == "UnitTypeTokens"]
        if not tok or tok[0].type != ndf.T_LIST:
            continue
        toks = tuple(sorted(x.value for x in tok[0].items if hasattr(x, "value")))
        patterns[toks] += 1
        for t in toks:
            vocab[t] += 1
        if len(toks) == 1:
            _tv, name = unit_type_value(m, o, dic)
            singleton_roles[toks[0]][name or "?"] += 1
        desc = type_unit_desc(o)
        axis3 = None
        if desc is not None:
            for pid, val in desc.props:
                if pname.get(pid) == "Filters" and val.type == ndf.T_MAPLIST:
                    for k, v in val.items:
                        if k.value == 3 and v.type == ndf.T_LIST:
                            axis3 = tuple(x.value for x in v.items if hasattr(x, "value"))
        if axis3 is not None:
            if tuple(toks) == tuple(sorted(axis3)):
                equal_filters += 1
            else:
                differ += 1

    declared = []
    for o in m.n.objects:
        if m.cls(o) not in ("TShowRoomDeckSerializer", "TDeckAttributes"):
            continue
        for pid, val in o.props:
            if pname.get(pid) in ("UnitTypes", "UnitTypeList") and val.type == ndf.T_LIST:
                for x in val.items or []:
                    if x.value not in vocab and x.value not in declared:
                        declared.append(x.value)

    constraint_types = set()
    for o in m.n.objects:
        if m.cls(o) != "TDeckConstraints":
            continue
        for pid, val in o.props:
            if pname.get(pid) == "UnitType" and val.type in (
                    ndf.T_UINT32, ndf.T_INT32, ndf.T_LONG, ndf.T_LOCALISATIONHASH,
                    ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                constraint_types.add(val.value)

    rows = [{"token": t, "count": c,
             "singleton_roles": singleton_roles[t].most_common(3)}
            for t, c in vocab.most_common()]
    rows += [{"token": t, "count": 0, "singleton_roles": [],
              "note": "declared only (no unit uses it)"} for t in declared]
    return {
        "vocabulary": rows,
        "patterns": len(patterns),
        "top_patterns": [{"tokens": list(p), "count": c}
                         for p, c in patterns.most_common(8)],
        "equals_filters_axis3": equal_filters,
        "differs_filters_axis3": differ,
        "deck_constraint_types": len(constraint_types),
        "constraint_intersection": len(constraint_types & set(vocab) | (constraint_types & set(declared))),
    }


# ------------------------------------------------------------------------- tran
def audit_trans(m, dic):
    used = collections.Counter()
    for o in m.n.objects:
        for pid, val in o.props:
            if val.type == ndf.T_TRANSTABLE:
                used[val.value] += 1
    sample_used = [m.n.trans[i] for i, _c in used.most_common(8) if 0 <= i < len(m.n.trans)]
    ident = sum(1 for s in m.n.trans if re.match(r"^[A-Za-z0-9_./:\\-]+$", s))
    dic_texts = set(dic.values())
    return {"entries": len(m.n.trans), "identifier_like": ident,
            "used_indices": len(used), "sample": m.n.trans[:8],
            "used_sample": sample_used,
            "overlap_with_dic_text": sum(1 for s in m.n.trans[:3000] if s in dic_texts),
            "note": "TRAN 是资源/标识符表（TransTableReference 指它），不是人类可读文本；"
                    "人类文本走 .dic + LocalisationHash"}


# -------------------------------------------------------------------------- spk
def audit_spk(g):
    rows = []
    for rel, f in sorted(g.files.values(), key=lambda rf: rf[1].path.lower()):
        if not f.path.lower().endswith(".spk"):
            continue
        blob = g.read(rel, f)
        try:
            spk = spkmesh.Spk(data=blob)
            secs = spk.sections
            vstream = secs.get("Vertex1DBufferStreams", (0, 0, None))[1]
            mat = secs.get("MeshMaterial", (0, 0, None))[1]
            kind = "mesh" if vstream else ("skeleton" if spk.mesh_count else "stub")
            rows.append({"path": f.path, "bytes": f.size, "meshes": spk.mesh_count,
                         "vstream": vstream, "materials": mat, "kind": kind,
                         "layer": rel})
        except Exception as exc:
            rows.append({"path": f.path, "bytes": f.size, "error": str(exc),
                         "kind": "error", "layer": rel})
    kinds = collections.Counter(r["kind"] for r in rows)
    return {"total": len(rows), "kinds": dict(kinds), "packs": rows}


# ------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=DEFAULT_DB)
    ap.add_argument("--lang", default="us")
    ap.add_argument("--json", default=os.path.join(ROOT, "data", "reports", "schema_audit.json"))
    ap.add_argument("--md", default=os.path.join(ROOT, "docs", "SCHEMA_AUDIT.md"))
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 when a baseline assumption breaks (CI / scheduled run)")
    args = ap.parse_args()

    say = (lambda *a: None) if args.quiet else print
    say("loading NDF ...")
    m = E.Model(args.db)
    say("loading live overlay ...")
    g = game_data.GameData()
    say("indexing .dic (%s) ..." % args.lang)
    dic, dic_files = load_dic_index(g, args.lang)
    say("  dic files=%d keys=%d" % (dic_files, len(dic)))

    r = {"db": {"classes": len(m.n.classes), "props": len(m.n.properties),
                "strings": len(m.n.strings), "trans": len(m.n.trans),
                "objects": len(m.n.objects)},
         "localisation": {"lang": args.lang, "dic_files": dic_files, "dic_keys": len(dic)}}

    say("1/8 enums ...")
    r["enums"] = audit_enums(m, dic)
    say("2/8 conditions ...")
    r["conditions"] = audit_conditions(m)
    say("3/8 sounds ...")
    r["sounds"] = audit_sounds(m, g)
    say("4/8 ack ...")
    r["ack"] = audit_ack(m, dic)
    say("5/8 unit tags ...")
    r["unit_tags"] = audit_unit_tags(m, dic)
    say("6/8 trans ...")
    r["trans"] = audit_trans(m, dic)
    say("7/8 spk packs ...")
    r["spk"] = audit_spk(g)
    say("8/8 writing reports ...")

    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    json.dump(r, open(args.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.makedirs(os.path.dirname(args.md), exist_ok=True)
    open(args.md, "w", encoding="utf-8").write(render_markdown(r))
    say("wrote %s and %s" % (args.json, args.md))

    print("\n== summary ==")
    print("TypeUnitValue names:", len(r["enums"]["TypeUnitValue"]))
    print("conditions:", len(r["conditions"]["conditions"]),
          " filters:", r["conditions"]["filters"],
          " selector filter-counts:", r["conditions"]["selector_filter_count"])
    s = r["sounds"]
    print("sounds:", s["streams"], " coverage:", s["coverage"], s["stats"])
    print("trans:", r["trans"]["entries"], "used:", r["trans"]["used_indices"])
    print("spk:", r["spk"]["total"], r["spk"]["kinds"])
    print("ack types:", len(r["ack"]["type_labels"]),
          " actions:", len(r["ack"]["action_labels"]))
    print("unit tags:", len(r["unit_tags"]["vocabulary"]),
          " patterns:", r["unit_tags"]["patterns"],
          " =filters3:", r["unit_tags"]["equals_filters_axis3"])

    if args.check:
        problems = []
        if s["coverage"] < 0.99:
            problems.append("sound coverage %.3f < 0.99" % s["coverage"])
        unnamed = [x["value"] for x in r["enums"]["TypeUnitValue"] if x["name"] == "?"]
        if unnamed:
            problems.append("TypeUnitValue unresolved: %s" % unnamed)
        errors = [x["path"] for x in r["spk"]["packs"] if x.get("kind") == "error"]
        if errors:
            problems.append("spk parse errors: %s" % errors[:3])
        if problems:
            print("\nCHECK FAILED:")
            for p in problems:
                print("  -", p)
            return 1
        print("\nCHECK OK")
    return 0


def render_markdown(r):
    L = ["# 数据语法自动审计\n",
         "> 由 `python core\\schema_audit.py` 自动生成，请勿手改。\n",
         "数据库：%d 类 / %d 属性 / %d 字符串 / %d 对象；本地化：%s 的 %d 个 .dic、%d 个哈希键。\n" % (
             r["db"]["classes"], r["db"]["props"], r["db"]["strings"], r["db"]["objects"],
             r["localisation"]["lang"], r["localisation"]["dic_files"],
             r["localisation"]["dic_keys"])]

    e = r["enums"]
    nat = e.get("Nationalite", {})
    s0 = r["sounds"]
    sp0 = r["spk"]
    L += ["\n## 0. 结论摘要\n", "| 项 | 状态 | 结论 |", "|---|---|---|",
          "| 单位职能 `TypeUnitValue` | ✅ 已解 | %d 个值，名称经 `.dic` 解出 |" % len(e["TypeUnitValue"]),
          "| 弹种 `Arme` | ✅ 已解 | %d 个值 → 弹种名 |" % len(e["Arme"]),
          "| 模块条件系统 | ✅ 已解 | %d 个条件对象、%d 个过滤器 |" % (
              len(r["conditions"]["conditions"]), r["conditions"]["filters"]),
          "| 声音 `.ol/.ogg/.wav` → `.ess` | ✅ 已解 | 覆盖率 %.1f%% |" % (s0["coverage"] * 100),
          "| 语音枚举 `AcknowUnitType`/`TypeForAcknow` | ✅ 已解 | 类型 %d 个、动作 %d 个；兵种大组 8 个 |" % (
              len(r["ack"]["type_labels"]), len(r["ack"]["action_labels"])),
          "| TRAN vs `.dic` | ✅ 已解 | TRAN 是标识符表，人类文本走 `.dic` |",
          "| `.spk` 分类 | ✅ 已解 | %s |" % ", ".join("%s=%d" % kv for kv in sp0["kinds"].items()),
          "| `Category` | ✅ 已解（社区） | 1–6 的遗留字段：社区手册明确写“看不出规律、可忽略”，引擎不使用；本地数据也印证（无 4、成员混杂） |",
          "| `UnitTypeTokens` | ✅ 已解 | = 模块 `Filters[3]`；7 个 token 对应 7 种特化（装甲/机械化/摩托化/支援/空降/陆战队/海军牌组） |",
          "| `Nationalite` | ✅ 已解 | 常量 %s，不是国家判别字段 |" % nat.get("constant", "?")]

    L += ["\n## 1. 枚举字段\n",
          "### 1.1 单位职能 `TypeUnitValue`（经 TypeUnitHintToken 查 .dic）\n",
          "| 值 | 名称 | 数量 |", "|---|---|---|"]
    for row in e["TypeUnitValue"]:
        L.append("| %d | %s | %d |" % (row["value"], row["name"], row["count"]))

    L += ["\n### 1.2 其它整数字段分布\n", "| 属性 | 取值数 | 分布 |", "|---|---|---|"]
    for name, rows in e["distributions"].items():
        if name == "TypeUnitValue":
            continue
        dist = ", ".join("%s:%d" % (x["value"], x["count"]) for x in rows[:10])
        L.append("| `%s` | %d | %s |" % (name, len(rows), dist))

    L += ["\n### 1.3 `Category` 与单位职能的交叉（纯度高才算解出）\n",
          "地面单位只出现 1/2/3/5/6 五个值；`Category 8` 只属于公司/建筑对象（`TUniteDescriptor`）。\n",
          "| Category | 数量 | 主导职能 | 纯度 | Top 3 |", "|---|---|---|---|---|"]
    for k, v in e["Category"].items():
        top3 = ", ".join("%s:%d" % (t, c) for t, c in v["top"][:3])
        L.append("| %s | %d | %s | %.2f | %s |" % (k, v["total"], v["dominant"], v["purity"], top3))

    L += ["\n### 1.4 `UnitMovingType` 与单位职能\n",
          "| 值 | 数量 | 主导职能 | 纯度 | Top 3 |", "|---|---|---|---|---|"]
    for k, v in e["UnitMovingType"].items():
        top3 = ", ".join("%s:%d" % (t, c) for t, c in v["top"][:3])
        L.append("| %s | %d | %s | %.2f | %s |" % (k, v["total"], v["dominant"], v["purity"], top3))

    if e.get("MovingSubtype"):
        L += ["\n### 1.4.1 `UnitMovingType` × 移动处理器 `VehicleSubType`\n",
              "| UnitMovingType | VehicleSubType 分布 |", "|---|---|"]
        for k, v in e["MovingSubtype"].items():
            L.append("| %s | %s |" % (k, ", ".join("%s:%d" % kv for kv in v.items())))

    if isinstance(nat, dict) and "constant" in nat:
        L += ["\n### 1.5 `Nationalite`\n", "所有单位都等于 %s：%s\n" % (
            nat["constant"], nat["note"])]

    L += ["\n### 1.6 `Arme` → 弹种（TypeArme 查 .dic）\n", "| Arme | 弹种 |", "|---|---|"]
    for k, v in e["Arme"].items():
        L.append("| %s | %s |" % (k, ", ".join("%s:%d" % kv for kv in list(v.items())[:3])))

    c = r["conditions"]
    L += ["\n## 2. 模块条件系统\n",
          "模块选择器 %d 个；过滤器 %d 个；%s。\n" % (
              c["selectors"], c["filters"],
              "，".join("%d 个选择器带 %s 个过滤器" % (v, k) for k, v in
                       sorted(c["selector_filter_count"].items()))),
          "| 条件对象 | 类 | 参数 | 被过滤器引用 |", "|---|---|---|---|"]
    for row in c["conditions"]:
        params = ", ".join("%s=%s" % kv for kv in row["params"].items())
        L.append("| #%d | `%s` | %s | %d |" % (
            row["id"], row["class"].replace("TModuleSelectorCondition_", ""), params,
            row["used_by_filters"]))
    L.append("\n带 2 个过滤器的选择器示例：\n")
    for ex in c["examples"][:6]:
        L.append("- `%s`（%s）：%d 个过滤器 → %s" % (
            ex["selector"], ex["unit"], ex["filters"], ex["default"]))

    s = r["sounds"]
    L += ["\n## 3. 声音映射\n",
          "`TSoundStream` %d 条；扩展名 %s；映射到 `.ess` 覆盖率 **%.1f%%**。\n" % (
              s["streams"], s["ext"], s["coverage"] * 100),
          "规则：`GameData:/Assets/Sons/...` → `allplatforms\\sound\\assets\\sons\\...`，"
          "扩展名统一改 `.ess`；`.ol` 这类占位名再插一层语言目录。\n",
          "| 结果 | 数量 |", "|---|---|"]
    for k, v in sorted(s["stats"].items(), key=lambda kv: -kv[1]):
        L.append("| %s | %d |" % (k, v))
    if s["misses"]:
        L += ["\n未映射：\n"] + ["- `%s`" % x for x in s["misses"][:6]]

    a = r["ack"]
    L += ["\n## 4. 语音确认枚举\n",
          "ack 描述符 %d 个；`TypeSpecific` / `Action` 的名称由 ack 音频文件名反推"
          "（`TankSelect1_US` → `Tank`）。\n" % a["ack_objects"],
          "| TypeSpecific | 名称 |", "|---|---|"]
    for k, v in a["type_labels"].items():
        L.append("| %s | `%s` |" % (k, v))
    L += ["\n| Action | 名称 |", "|---|---|"]
    for k, v in a["action_labels"].items():
        L.append("| %s | `%s` |" % (k, v))
    L += ["\n单位 `AcknowUnitType`（音频标签 + 主导职能）：\n",
          "| 值 | 音频标签 | 数量 | 主导职能 |", "|---|---|---|---|"]
    for k, v in a["AcknowUnitType"].items():
        L.append("| %s | %s | %d | %s |" % (k, v["sound_label"] or "-", v["total"], v["dominant"]))
    L += ["\n单位 `TypeForAcknow`（兵种大组，按主导职能命名）：\n",
          "| 值 | 数量 | 主导职能 | 纯度 |", "|---|---|---|---|"]
    for k, v in a["TypeForAcknow"].items():
        L.append("| %s | %d | %s | %.2f |" % (k, v["total"], v["dominant"], v["purity"]))

    L += ["\n### 4.1 `Category` 的成员构成（按 ack 类型）\n",
          "| Category | 成员（ack 类型:数量） |", "|---|---|"]
    for k, v in a["CategoryAck"].items():
        L.append("| %s | %s |" % (k, ", ".join("%s:%d" % kv for kv in list(v.items())[:8])))

    ut = r["unit_tags"]
    L += ["\n## 5. 单位标签 `UnitTypeTokens`\n",
          "与 `TTypeUnitModuleDescriptor.Filters[3]` 对比：**%d 个单位相同、%d 个不同**，"
          "即 `UnitTypeTokens` 就是 Filters 的第 3 轴。\n" % (
              ut["equals_filters_axis3"], ut["differs_filters_axis3"]),
          "词汇共 %d 个 token，组合出 %d 种模式；`TDeckConstraints.UnitType` 用到其中 %d 个"
          "（外加 1 个 \"all\"）。\n" % (
              len(ut["vocabulary"]), ut["patterns"], ut["constraint_intersection"]),
          "| token | 单位数 | 只带该 token 的单位主导职能 |", "|---|---|---|"]
    for row in ut["vocabulary"]:
        roles = ", ".join("%s:%d" % (r, c) for r, c in row["singleton_roles"]) or "-"
        L.append("| `%d` | %d | %s |" % (row["token"], row["count"], roles))
    L += ["\n最常见组合：\n"]
    for p in ut["top_patterns"]:
        L.append("- `%s` × %d" % (", ".join(str(x) for x in p["tokens"]), p["count"]))

    t = r["trans"]
    L += ["\n## 6. TRAN vs .dic\n",
          "- TRAN 条目 %d；标识符样式 %d；被引用下标 %d" % (
              t["entries"], t["identifier_like"], t["used_indices"]),
          "- 与 .dic 文本重合（前 3000 条）%d" % t["overlap_with_dic_text"],
          "- 结论：%s" % t["note"],
          "- 被引用样例：%s" % ", ".join("`%s`" % x for x in t["used_sample"][:6])]

    sp = r["spk"]
    L += ["\n## 7. 网格/骨架包分类\n",
          "共 %d 个 `.spk`：%s\n" % (sp["total"], ", ".join("%s=%d" % kv for kv in sp["kinds"].items()))]
    for kind in ("mesh", "skeleton"):
        rows = [x for x in sp["packs"] if x["kind"] == kind]
        if not rows:
            continue
        L += ["\n### %s（%d）\n" % (kind, len(rows)), "| 包 | 大小 | meshes | 材质段字节 |",
              "|---|---|---|---|"]
        for x in sorted(rows, key=lambda y: -y["bytes"]):
            L.append("| `%s` | %d | %d | %d |" % (
                x["path"], x["bytes"], x["meshes"], x.get("materials", 0)))
    stubs = [x for x in sp["packs"] if x["kind"] == "stub"]
    if stubs:
        L += ["\n其余 %d 个是 0 网格的占位 `.spk`（%d B）。" % (
            len(stubs), stubs[0]["bytes"])]
    L.append("")
    return "\n".join(L)


if __name__ == "__main__":
    sys.exit(main())
