"""Flatten every ground unit into one row: country, role, movement, models, weapons.

This is the "so what" of the schema work: one table that joins the enums we
resolved (TypeUnitValue / Category / UnitMovingType / AcknowUnitType) with the
reference chains (appearance -> mesh path, weapon manager -> ammo).

    python core\\export_units.py
    python core\\export_units.py --out data\\schema\\units.csv

Writes data/schema/units.csv and data/schema/units.json.
Label maps are inferred; evidence lives in docs/SCHEMA_AUDIT.md.
"""
import argparse
import csv
import difflib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf
import ndf_explore as E
import game_data
import schema_audit as A

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DB = os.path.join(ROOT, "data", "ndf", "everything.ndfbin")
TEXTURES = os.path.join(ROOT, "data", "schema", "mesh_textures.json")


def model_folder(path):
    """'GameData:/Assets/3D/Units/NK/T-34/T-34.Ase2NdfBin' -> 'assets\\3d\\units\\nk\\t-34'."""
    if not path:
        return None
    p = path.strip().replace("/", "\\").lower()
    for prefix in ("gamedata:\\", "commondata:\\", "zz:\\"):
        if p.startswith(prefix):
            p = p[len(prefix):]
            break
    if "\\" not in p:
        return None
    return p.rsplit("\\", 1)[0]


def load_textures(path=TEXTURES):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def infantry_index(m):
    """(country -> [(normalized stem, path)]) for orphaned infantry mesh objects."""
    pname = m.pname
    idx = {}
    for o in m.n.objects:
        if m.cls(o) != "TResourceMultiMaterialMesh":
            continue
        for pid, val in o.props:
            if pname.get(pid) != "FileName" or val.type not in (
                    ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                continue
            s = m.n.strings[val.value]
            if "/infanterie/" not in s.lower():
                continue
            parts = s.split("/")
            if len(parts) < 6:
                continue
            idx.setdefault(parts[4].upper(), []).append(
                (norm(parts[-1].rsplit(".", 1)[0]), s))
            break
    return idx


COUNTRY_CODES = {"ANZ", "USMC", "USA", "URSS", "RDA", "RFA", "POL", "CHI", "NK",
                 "KOR", "JAP", "ITA", "FR", "UK", "CAN", "DAN", "NOR", "SWE",
                 "FIN", "HOL", "ISR", "YUG", "TCH", "SA", "CZ", "NZ", "GER",
                 "US", "DA", "TC", "BEL"}
ROMAN = {"ii": "2", "iii": "3", "iv": "4", "i": "1"}


def clean_name(s):
    """Lowercase, drop unit_/country/year tokens, roman->digit, ue/oe/ae->u/o/a."""
    s = " ".join(s.lower().split("_")).replace("ae", "a").replace("oe", "o").replace("ue", "u")
    out = []
    for t in re.split(r"[^a-z0-9]+", s):
        if not t or t == "unit" or t.upper() in COUNTRY_CODES:
            continue
        if t in ROMAN:
            out.append(ROMAN[t])
            continue
        if t.isdigit():
            continue
        out.append(t)
    return "".join(out)


def stem_year(stem):
    m = re.search(r"(\d{2})(?!.*\d)", stem)
    return int(m.group(1)) if m else None


def match_infantry(idx, unit_name, country, year):
    """Name-convention fallback for units whose mesh is not referenced from NDF."""
    cands = idx.get(country, [])
    if not cands:
        return None
    u = clean_name(unit_name)
    if not u:
        return None
    # 1) same cleaned name; tie-break by era suffix (Commando_75 vs Commando_90)
    exact = [(stem, path) for stem, path in cands if clean_name(stem) == u]
    if exact:
        exact.sort(key=lambda item: 0 if stem_year(item[0]) is None
                   else abs((year or 1980) - (1900 + stem_year(item[0]))))
        return exact[0][1]
    # 2) close enough, and clearly better than the runner-up
    scored = []
    for stem, path in cands:
        c = clean_name(stem)
        ratio = difflib.SequenceMatcher(None, u, c).ratio()
        bonus = 0.3 if (c.startswith(u) or u.startswith(c)) else 0
        scored.append((bonus + ratio, ratio, path))
    scored.sort(reverse=True)
    if not scored:
        return None
    best = scored[0]
    second = scored[1][0] if len(scored) > 1 else 0
    if best[1] >= 0.75 and best[0] - second >= 0.05:
        return best[2]
    return None

# ---- inferred label maps (see docs/SCHEMA_AUDIT.md) -------------------------
CATEGORY = {1: "support/recon", 2: "vehicles/air", 3: "ground combat",
            5: "air defense", 6: "logistics", 8: "building"}

# UnitTypeTokens = 特化（专精）可用性标签，来自 TShowRoomDeckRuleManager.ModifiersForUnitType
SPEC = {
    0xE36578B71765C: "armored",      # 装甲：坦克槽 +4、坦克经验 +2
    0xE3657973CD48B: "mechanized",   # 机械化：车辆槽 +4、步兵槽 +4、车辆经验 +2
    0xE36579765E: "motorized",       # 摩托化：侦察/车辆/步兵槽 +2、经验 +1
    0xE36579D7DA: "support",         # 支援：支援/后勤槽 +4、支援经验 +1
    0x38D95E60B823: "marine",        # 陆战队：空军 +2、海军 +3、步兵 +2
    0x38D95E68B70B: "airborne",      # 空降：直升机 +4、空军 +4、步兵 +4
    0x38D95E7524DA: "navy",          # 海军牌组（IsNavalDeck，无单位带此标签）
}
MOVING = {1: "foot", 2: "wheeled-heavy", 3: "wheeled-light", 5: "tracked",
          6: "air", 7: "amphibious-wheeled", 8: "amphibious-tracked", 9: "naval"}
ACK = {12: "LiInf", 15: "AirSup", 16: "Multirole", 17: "GroundAtk", 18: "SEAD",
       22: "Tank", 23: "Vehicle", 24: "Reco", 25: "Logistic", 26: "Command",
       27: "Air/Heli", 28: "Engineers", 29: "Transport", 30: "MissileAA",
       31: "CanonAA", 32: "ArtShell", 33: "LiInf", 34: "SFInf", 35: "ArtRckt",
       36: "ATInf", 37: "Logistic", 38: "Vehicle", 39: "Tank", 40: "LiInf",
       41: "Buffalo", 42: "MissileAA"}
TFA = {16: "supply", 101: "ground vehicles", 105: "aircraft", 108: "armor",
       109: "recon", 119: "artillery", 123: "anti-air", 125: "infantry"}


def find_file(m, obj, depth=0, seen=None):
    """Depth-first search for the first FileName in an object subgraph."""
    if obj is None or depth > 6:
        return None
    seen = seen if seen is not None else set()
    if obj.id in seen:
        return None
    seen.add(obj.id)
    pname = m.pname
    for pid, val in obj.props:
        n = pname.get(pid)
        if n == "FileName" and val.type in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
            return m.n.strings[val.value]
        if val.type == ndf.T_OBJECTREF:
            r = find_file(m, m.by_id.get(val.value[0]), depth + 1, seen)
            if r:
                return r
        elif val.type in (ndf.T_LIST, ndf.T_MAPLIST, ndf.T_MAP):
            items = val.items or []
            if val.type == ndf.T_MAP:
                items = [items[1]]
            for it in items:
                if getattr(it, "type", None) == ndf.T_OBJECTREF:
                    r = find_file(m, m.by_id.get(it.value[0]), depth + 1, seen)
                    if r:
                        return r
    return None


def groupe_model_paths(m, unit):
    """Infantry squads: GroupeCombat -> GfxWeaponModels -> GfxWeaponModel/Secondary."""
    pname = m.pname
    out = {}
    for _label, sel in A.module_entries(m, unit):
        if sel is None:
            continue
        desc = sel
        if m.cls(sel) == "TModuleSelector":
            for pid, val in sel.props:
                if pname.get(pid) == "Default" and val.type == ndf.T_OBJECTREF:
                    desc = m.by_id.get(val.value[0])
        if desc is None or m.cls(desc) != "TGroupeCombatModuleDescriptor":
            continue
        for pid, val in desc.props:
            if pname.get(pid) != "GfxWeaponModels" or val.type != ndf.T_OBJECTREF:
                continue
            holder = m.by_id.get(val.value[0])
            if holder is None:
                continue
            for pid2, val2 in holder.props:
                key = pname.get(pid2)
                if key not in ("GfxWeaponModel", "GfxSecondaryWeaponModel"):
                    continue
                if val2.type != ndf.T_OBJECTREF:
                    continue
                path = find_file(m, m.by_id.get(val2.value[0]))
                if path:
                    out["primary" if key == "GfxWeaponModel" else "secondary"] = path
        break
    return out


def mesh_paths(m, unit):
    """{'high': path, 'mid': ..., 'low': ...} from the appearance module."""
    pname = m.pname
    out = {}
    carrier = None
    for _label, sel in A.module_entries(m, unit):
        if sel is None:
            continue
        desc = sel
        if m.cls(sel) == "TModuleSelector":
            for pid, val in sel.props:
                if pname.get(pid) == "Default" and val.type == ndf.T_OBJECTREF:
                    desc = m.by_id.get(val.value[0])
        if desc is not None and m.cls(desc) == "TApparenceModelModuleDescriptor":
            for pid, val in desc.props:
                if pname.get(pid) == "Depiction" and val.type == ndf.T_OBJECTREF:
                    carrier = m.by_id.get(val.value[0])
            break
    if carrier is None:
        return out
    tpl = None
    for pid, val in carrier.props:
        if pname.get(pid) == "DepictionTemplate" and val.type == ndf.T_OBJECTREF:
            tpl = m.by_id.get(val.value[0])
    if tpl is None:
        return out
    for pid, val in tpl.props:
        if pname.get(pid) != "DepictionAlternatives" or val.type != ndf.T_LIST:
            continue
        for d in val.items:
            if d.type != ndf.T_OBJECTREF:
                continue
            dep = m.by_id.get(d.value[0])
            selector = mesh = None
            for p2, v2 in dep.props:
                n = pname.get(p2)
                if n == "SelectorId":
                    selector = A.text_of(m, v2)
                elif n == "MeshDescriptor" and v2.type == ndf.T_OBJECTREF:
                    mesh = m.by_id.get(v2.value[0])
            if selector and mesh is not None:
                for p3, v3 in mesh.props:
                    if pname.get(p3) == "FileName":
                        out[selector] = A.text_of(m, v3)
    return out


def weapons(m, unit):
    """[(turret_tag, ammo_name, arme, effect_tag)]"""
    pname = m.pname
    rows = []
    for _label, sel in A.module_entries(m, unit):
        if sel is None:
            continue
        desc = sel
        if m.cls(sel) == "TModuleSelector":
            for pid, val in sel.props:
                if pname.get(pid) == "Default" and val.type == ndf.T_OBJECTREF:
                    desc = m.by_id.get(val.value[0])
        if desc is None or m.cls(desc) != "TWeaponManagerModuleDescriptor":
            continue
        for pid, val in desc.props:
            if pname.get(pid) != "TurretDescriptorList" or val.type != ndf.T_LIST:
                continue
            for t in val.items:
                turret = m.by_id.get(t.value[0]) if t.type == ndf.T_OBJECTREF else None
                if turret is None:
                    continue
                tag = next((A.text_of(m, v) for p2, v in turret.props
                            if pname.get(p2) == "Tag"), None)
                for p2, v2 in turret.props:
                    if pname.get(p2) != "MountedWeaponDescriptorList" or v2.type != ndf.T_LIST:
                        continue
                    for mw in v2.items:
                        w = m.by_id.get(mw.value[0]) if mw.type == ndf.T_OBJECTREF else None
                        if w is None:
                            continue
                        ammo = effect = None
                        for p3, v3 in w.props:
                            n = pname.get(p3)
                            if n == "Ammunition" and v3.type == ndf.T_OBJECTREF:
                                ammo = m.by_id.get(v3.value[0])
                            elif n == "EffectTag":
                                effect = A.text_of(m, v3)
                        arme = name = None
                        if ammo is not None:
                            for p3, v3 in ammo.props:
                                n = pname.get(p3)
                                if n == "Arme":
                                    arme = v3.value
                                elif n == "TypeArme" and v3.type == ndf.T_LOCALISATIONHASH:
                                    name = v3.value
                        rows.append([tag, arme, name, effect])
    return rows


def module_descriptor(m, unit, cls):
    """Find the descriptor of class `cls` behind a unit's Modules selector."""
    for _label, sel in A.module_entries(m, unit):
        d = sel
        if sel is not None and m.cls(sel) == "TModuleSelector":
            for pid, val in sel.props:
                if m.pname.get(pid) == "Default" and val.type == ndf.T_OBJECTREF:
                    d = m.by_id.get(val.value[0])
        if d is not None and m.cls(d) == cls:
            return d
    return None


def transport_cats(m, unit):
    """Transportable / Transporter Categories, e.g. ['infanterie','barge'].

    'barge' = can be called from a landing ship (marines / landing cargo),
    'infanterie' = can ride APC/IFV/transport helicopter.
    """
    out = {}
    for cls, key in (("TTransportableModuleDescriptor", "transportable"),
                     ("TTransporterModuleDescriptor", "transporter")):
        cats = []
        d = module_descriptor(m, unit, cls)
        if d is not None:
            for pid, val in d.props:
                if m.pname.get(pid) == "Categories" and val.type == ndf.T_LIST:
                    cats = [m.n.strings[x.value] for x in val.items
                            if x.type in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE)]
        out[key] = cats
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=DEFAULT_DB)
    ap.add_argument("--lang", default="us")
    ap.add_argument("--out", default=os.path.join(ROOT, "data", "schema", "units.csv"))
    args = ap.parse_args()

    m = E.Model(args.db)
    g = game_data.GameData()
    dic, _n = A.load_dic_index(g, args.lang)

    rows = []
    units = [o for o in m.n.objects if m.cls(o) == "TUniteAuSolDescriptor"]
    infantry = infantry_index(m)
    textures = load_textures()
    for o in units:
        pname = m.pname
        d = {}
        for pid, val in o.props:
            n = pname.get(pid)
            if n in ("Category", "UnitMovingType", "AcknowUnitType", "TypeForAcknow",
                     "ProductionYear", "ProductionTime", "CoutEtoile", "IsPrototype",
                     "Factory"):
                d[n] = val.value
            elif n == "MotherCountry":
                d[n] = A.text_of(m, val)
            elif n == "AliasName":
                d[n] = A.text_of(m, val)
            elif n == "ProductionPrice" and val.type == ndf.T_LIST:
                d[n] = sum(x.value for x in val.items)
            elif n == "MaxDeployableAmount" and val.type == ndf.T_LIST:
                d[n] = max(x.value for x in val.items)
            elif n == "NameInMenuToken" and val.type == ndf.T_LOCALISATIONHASH:
                d["name"] = dic.get(val.value)

        tv, tname = A.unit_type_value(m, o, dic)
        paths = mesh_paths(m, o)
        source = "ndf" if paths.get("high") else ""
        secondary = None
        if not paths.get("high"):
            gpaths = groupe_model_paths(m, o)
            if gpaths.get("primary"):
                paths["high"] = gpaths["primary"]
                secondary = gpaths.get("secondary")
                source = "groupe_weapon"
            else:
                hit = match_infantry(infantry, m.debug.get(o.id, ""),
                                     d.get("MotherCountry"), d.get("ProductionYear"))
                if hit:
                    paths["high"] = hit
                    source = "convention"
        wp = weapons(m, o)
        arme_labels = sorted({dic.get(x[2], "?%s" % x[2]) for x in wp if x[2] is not None})
        tex = textures.get(model_folder(paths.get("high")) or "", [])
        tc = transport_cats(m, o)
        tokens = [x.value for pid, val in o.props
                  if m.pname.get(pid) == "UnitTypeTokens" and val.type == ndf.T_LIST
                  for x in val.items]
        rows.append({
            "unit": m.debug.get(o.id, "#%d" % o.id),
            "name_en": d.get("name"),
            "alias": d.get("AliasName"),
            "country": d.get("MotherCountry"),
            "category": d.get("Category"),
            "category_label": CATEGORY.get(d.get("Category")),
            "factory": d.get("Factory"),
            "role_value": tv,
            "role": tname,
            "moving": d.get("UnitMovingType"),
            "moving_label": MOVING.get(d.get("UnitMovingType")),
            "ack": d.get("AcknowUnitType"),
            "ack_label": ACK.get(d.get("AcknowUnitType")),
            "tfa": d.get("TypeForAcknow"),
            "tfa_label": TFA.get(d.get("TypeForAcknow")),
            "year": d.get("ProductionYear"),
            "price": d.get("ProductionPrice"),
            "max_deploy": d.get("MaxDeployableAmount"),
            "production_time": d.get("ProductionTime"),
            "star": d.get("CoutEtoile"),
            "prototype": d.get("IsPrototype"),
            "model_high": paths.get("high"),
            "model_mid": paths.get("mid"),
            "model_low": paths.get("low"),
            "model_secondary": secondary,
            "model_source": source,
            "weapon_count": len(wp),
            "weapons": "; ".join("%s/%s" % (x[0] or "", dic.get(x[2], "?")) for x in wp),
            "ammo_types": "; ".join(arme_labels),
            "texture_count": len(tex),
            "textures": "; ".join(tex),
            "transportable": "; ".join(tc["transportable"]),
            "transporter": "; ".join(tc["transporter"]),
            "unit_type_tokens": "; ".join("0x%X" % t for t in tokens),
            "specializations": "; ".join(SPEC.get(t, "0x%X" % t) for t in tokens),
        })

    rows.sort(key=lambda r: (r["country"] or "", r["category"] or 0, r["unit"]))
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    json_path = os.path.splitext(args.out)[0] + ".json"
    json.dump(rows, open(json_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    print("units:", len(rows))
    print("with model path:", sum(1 for r in rows if r["model_high"]))
    print("with weapons:", sum(1 for r in rows if r["weapon_count"]))
    print("countries:", len({r["country"] for r in rows}))
    print("wrote", args.out, "and", json_path)


if __name__ == "__main__":
    main()
