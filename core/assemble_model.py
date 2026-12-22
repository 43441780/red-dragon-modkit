"""Visual-assembly model for the project (data/editor/project.json).

Reads the editable unit_model project and projects it into a graph:

    unit:Unit_T34_85M  ->  modules (controller links)  ->  referenced modules ...

Operations (all save atomically to the project file, then validate):
    clone_unit, clone_module, add_ref, add_unit_module, set_prop, check

The project file is only the editable design copy — nothing here touches the
game installation or the pristine NDF.
"""
import copy
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unit_model as UM
from nest_graph import role_of
from table_store import class_title

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_PATH = os.path.join(ROOT, "data", "editor", "project.json")
DEPS_PATH = os.path.join(ROOT, "data", "editor", "dependencies.json")
UNITS_PATH = os.path.join(ROOT, "data", "editor", "unit_catalog.json")
LOC_PATH = os.path.join(ROOT, "data", "editor", "localisation_tc.json")
LOC_EXTRA_PATH = os.path.join(ROOT, "data", "editor", "localisation_extra.json")

_schema_cache = None
_deps_cache = None
_units_cache = None
_ndf_model_cache = None

FACTORY_LABELS = {3: "后勤", 6: "步兵", 7: "空军", 8: "车辆", 9: "坦克",
                  10: "侦察", 11: "直升机", 12: "海军", 13: "支援"}
MOVING_LABELS = {1: "步兵", 2: "轮式重", 3: "轮式轻", 5: "履带", 6: "空中",
                 7: "两栖轮", 8: "两栖履带", 9: "海军"}
COUNTRY_LABELS = {
    "ANZ": "澳新", "CAN": "加拿大", "CHI": "中国", "DAN": "丹麦", "FIN": "芬兰",
    "FR": "法国", "RFA": "西德", "RDA": "东德", "HOL": "荷兰", "ISR": "以色列",
    "ITA": "意大利", "JAP": "日本", "NK": "朝鲜", "NOR": "挪威", "POL": "波兰",
    "ROK": "韩国", "SA": "南非", "SWE": "瑞典", "TCH": "捷克斯洛伐克",
    "UK": "英国", "URSS": "苏联", "US": "美国", "YUG": "南斯拉夫",
}


def dependencies():
    """UI dependency tables derived from pristine NDF (see build_ui_dependencies.py)."""
    global _deps_cache
    if _deps_cache is None:
        try:
            _deps_cache = json.load(open(DEPS_PATH, encoding="utf-8"))
        except Exception:  # noqa: BLE001
            _deps_cache = {"reference_targets": {}, "unit_modules": {}}
    return _deps_cache


def allowed_refs(cls, prop):
    """Sorted classes the original game actually uses for cls.prop ObjectReferences."""
    d = dependencies().get("reference_targets", {}).get(cls, {}).get(prop) or {}
    return sorted(d.keys())


def unit_catalog():
    global _units_cache
    if _units_cache is None:
        try:
            _units_cache = json.load(open(UNITS_PATH, encoding="utf-8")).get("units", [])
        except Exception:  # noqa: BLE001
            _units_cache = []
    return _units_cache


def ndf_source_model():
    """Lazy pristine-NFD Model for on-demand unit import (shared across calls)."""
    global _ndf_model_cache
    if _ndf_model_cache is None:
        import ndf_explore as NE
        _ndf_model_cache = NE.Model(os.path.join(ROOT, "data", "ndf", "everything.ndfbin"))
    return _ndf_model_cache


def _reuse_by_oid(project, model):
    out = {}
    for mid, mm in project.modules.items():
        m = re.search(r"_(\d+)$", mid)
        if not m:
            continue
        oid = int(m.group(1))
        if 0 <= oid < len(model.n.objects) and model.cls(model.n.objects[oid]) == mm.get("class"):
            out[oid] = mid
    return out


def localisation_payload():
    """Chinese (tc) .dic hash lookup + editor preview extras + curated hash options."""
    try:
        loc = json.load(open(LOC_PATH, encoding="utf-8"))
    except Exception:  # noqa: BLE001
        loc = {"meta": {}, "entries": {}}
    entries = dict(loc.get("entries") or {})
    extras = {}
    try:
        extras = json.load(open(LOC_EXTRA_PATH, encoding="utf-8"))
    except Exception:  # noqa: BLE001
        extras = {}
    # editor-created preview entries override/extend the read-only .dic snapshot
    entries.update({str(k): v for k, v in (extras or {}).items()})
    loc["entries"] = entries
    loc["extras"] = sorted(k for k in (extras or {}))
    loc["hash_options"] = dependencies().get("hash_options", {})
    return loc


def schema():
    global _schema_cache
    if _schema_cache is None:
        _schema_cache = UM.load_schema()[0]
    return _schema_cache


def _title(cls):
    try:
        return class_title(cls)[0]
    except Exception:  # noqa: BLE001
        return cls


def _walk_refs(v, path, out):
    """Collect (target module id, label) from project-JSON values."""
    if isinstance(v, dict):
        if isinstance(v.get("$ref"), str):
            out.append((v["$ref"], path))
            return
        if "$map" in v and isinstance(v["$map"], list):
            for k, val in v["$map"]:
                if isinstance(k, dict) and "$str" in k:
                    key = k["$str"]
                elif isinstance(k, dict) and "$hash" in k:
                    key = "hash:%s" % k["$hash"]
                else:
                    key = str(k)[:24]
                _walk_refs(val, ("%s.%s" % (path, key)) if path else str(key), out)
    elif isinstance(v, list):
        for i, item in enumerate(v):
            _walk_refs(item, "%s[%d]" % (path, i), out)


class AssembleModel(object):
    def __init__(self, path=PROJECT_PATH):
        self.path = path
        self.project = UM.Project.load(path)
        self._schema = schema()

    def save(self):
        self.project.save(self.path)

    def _declared(self, cls):
        info = self._schema.get(cls) or {}
        return {p["prop"]: p for p in info.get("props", [])}

    def _module_add_options(self, unit):
        """Templates in this project whose class is a legal direct unit module.

        Allowed controller -> descriptor classes come from the pristine game
        data (build_ui_dependencies.py), NOT from 'any module in the project'.
        Child descriptors (armor, fuel, ammunition, ...) are intentionally absent.
        """
        unit_cls = unit.get("class")
        rules = dependencies().get("unit_modules", {}).get(unit_cls) or {}
        existing = {l.get("controller") for l in (unit.get("modules") or [])}
        opts = []
        for mid in sorted(self.project.modules):
            mm = self.project.modules.get(mid) or {}
            cls = mm.get("class")
            props = mm.get("props") or {}
            ctrl = (props.get("ControllerName") or {}).get("$str")
            if not ctrl or ctrl not in rules:
                continue
            if cls not in (rules[ctrl].get("classes") or {}):
                continue
            slots = rules[ctrl].get("slots") or []
            opts.append({"id": mid, "cls": cls, "title": _title(cls),
                         "controller": ctrl, "slot": slots[0] if slots else "",
                         "replaces": ctrl in existing})
        opts.sort(key=lambda x: (x["controller"], x["title"], x["id"]))
        return opts

    def _reachable_modules(self, unit):
        """Project modules reachable from this unit's module-table defaults."""
        want = []
        for link in unit.get("modules") or []:
            d = link.get("default")
            if isinstance(d, dict) and d.get("$ref"):
                want.append(d["$ref"])
        seen = set()
        while want:
            mid = want.pop()
            if mid in seen or mid not in self.project.modules:
                continue
            seen.add(mid)
            refs = []
            _walk_refs(self.project.modules[mid].get("props") or {}, "", refs)
            for tid, _lab in refs:
                if tid in self.project.modules and tid not in seen:
                    want.append(tid)
        return [self.project.modules[x] for x in self.project.modules if x in seen]

    def _unit_summary(self, unit):
        """Small armoury-style live overview recomputed from the editable project."""
        props = unit.get("props") or {}
        mods = self._reachable_modules(unit)
        bycls = {}
        for mm in mods:
            bycls.setdefault(mm.get("class"), mm)

        def txt(v):
            if isinstance(v, dict):
                for k in ("$str", "$widestr"):
                    if k in v:
                        return v[k]
                if "$hash" in v:
                    return localisation_payload().get("entries", {}).get(str(v["$hash"]))
            if isinstance(v, str):
                return v
            return None

        def ref(v):
            if isinstance(v, dict) and v.get("$ref"):
                return self.project.modules.get(v["$ref"])
            return None

        def num(v, default=None):
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                return v
            return default

        def mod_prop(mm, name, default=None):
            if not mm:
                return default
            return (mm.get("props") or {}).get(name, default)

        def pretty_num(x, digits=6):
            if x is None:
                return None
            if isinstance(x, float):
                s = format(x, ".%dg" % digits)
                return float(s) if "." in s or "e" in s.lower() else int(s)
            return x

        country = txt(props.get("MotherCountry")) or ""
        factory = num(props.get("Factory"))
        moving = num(props.get("UnitMovingType"))
        alias = txt(props.get("AliasName"))
        hash_name = txt(props.get("NameInMenuToken"))
        name = alias or hash_name or unit.get("id") or ""
        prices = props.get("ProductionPrice")
        price = sum(x for x in prices if isinstance(x, (int, float))) if isinstance(prices, list) else None

        tu = None
        for link in unit.get("modules") or []:
            if link.get("controller") == "TypeUnitController":
                tu = ref(link.get("default"))
                break
        role = txt(mod_prop(tu, "TypeUnitHintToken"))

        hp = None
        armor = None
        dm = bycls.get("TModernWarfareDamageModuleDescriptor")
        if dm:
            hp = pretty_num(num(mod_prop(dm, "MaxDamages")), 5)
            common = ref(mod_prop(dm, "CommonDamageDescriptor"))
            blind = ref(mod_prop(common, "BlindageProperties")) if common else None
            if blind:
                armor = {}
                for label, key in (("front", "ArmorDescriptorFront"), ("sides", "ArmorDescriptorSides"),
                                   ("rear", "ArmorDescriptorRear"), ("top", "ArmorDescriptorTop")):
                    am = ref(mod_prop(blind, key))
                    armor[label] = pretty_num(num(mod_prop(am, "BaseBlindage")), 5) if am else None

        speed = None
        mh = None
        for mm in mods:
            if (mm.get("class") or "").startswith("TMouvementHandler"):
                mh = mm
                break
        if mh:
            raw = num(mod_prop(mh, "Maxspeed"))
            bonus = num(mod_prop(mh, "SpeedBonusOnRoad"), 0) or 0
            mt = num(mod_prop(mh, "UnitMovingType"), moving)
            kmh = None
            if raw is not None and mt in (1, 2, 3, 5, 7, 8):
                kmh = round(raw / (78.0 if mt == 1 else 52.0), 1)
            road = round(kmh * (1 + bonus), 1) if kmh is not None else None
            speed = {"raw": pretty_num(raw, 5), "kmh": kmh, "road_kmh": road,
                     "road_bonus_pct": round(bonus * 100, 1), "moving": mt}

        weapons = []
        wm = bycls.get("TWeaponManagerModuleDescriptor")
        if wm:
            salves = mod_prop(wm, "Salves") or []
            for tindex, tref in enumerate(mod_prop(wm, "TurretDescriptorList") or []):
                tur = ref(tref)
                if not tur:
                    continue
                ttag = txt(mod_prop(tur, "Tag")) or ("turret%d" % (tindex + 1))
                for mref in mod_prop(tur, "MountedWeaponDescriptorList") or []:
                    mount = ref(mref)
                    if not mount:
                        continue
                    ammo = ref(mod_prop(mount, "Ammunition"))
                    if not ammo:
                        continue
                    ap = ammo.get("props") or {}
                    si = num(mod_prop(mount, "SalvoStockIndex"), None)
                    if si is None:
                        si = num(mod_prop(mount, "SalvoStockIndex_ForInterface"), 0)
                    si = int(si)
                    rng = num(ap.get("PorteeMaximale"))
                    arme = num(ap.get("Arme"))
                    pd = num(ap.get("PhysicalDamages"))
                    penetration = None
                    ammo_class = "OTHER"
                    ap_rule = "未识别 Arme 码"
                    if arme == 1:
                        ammo_class = "HMG"
                        ap_rule = "重机枪（无穿甲行）"
                    elif arme == 3:
                        ammo_class = "HE"
                        ap_rule = "高爆 HE（无穿甲；PhysicalDamages=爆炸伤害）"
                    elif arme == 4:
                        ammo_class = "SUPPRESS"
                        ap_rule = "仅压制（无穿甲）"
                    elif arme is not None and 5 <= arme <= 34:
                        ammo_class = "KE"
                        if pd is not None:
                            penetration = pretty_num((arme - 4) * pd, 6)
                        ap_rule = "KE 动能 (Arme−4)×PhysicalDamages"
                    elif arme is not None and 35 <= arme <= 64:
                        ammo_class = "HEAT"
                        if pd is not None:
                            penetration = pretty_num((arme - 34) * pd, 6)
                        ap_rule = "HEAT (Arme−34)×PhysicalDamages"
                    elif arme in (None, 0):
                        ammo_class = "SMALL"
                        ap_rule = "小口径/走伤害矩阵（无 AP 行）"
                    elif arme is not None:
                        ammo_class = "CODE%d" % arme
                    weapons.append({
                        "turret": ttag, "turret_index": tindex,
                        "mount": mref.get("$ref") if isinstance(mref, dict) else None,
                        "ammo_id": (mod_prop(mount, "Ammunition") or {}).get("$ref") or "",
                        "ammo_ref": (mod_prop(mount, "Ammunition") or {}).get("$ref"),
                        "name": txt(ap.get("Name")) or "",
                        "caliber": txt(ap.get("Caliber")) or "",
                        "type": txt(ap.get("TypeArme")) or "",
                        "arme": arme,
                        "ammo_class": ammo_class,
                        "ap_rule": ap_rule,
                        "penetration": penetration,
                        "noise_raw": pretty_num(num(ap.get("Puissance")), 6),
                        "damage": pretty_num(num(ap.get("PhysicalDamages")), 5),
                        "range_m": round(rng * 7.0 / 520.0, 1) if rng is not None else None,
                        "reload_s": pretty_num(num(ap.get("TempsEntreDeuxTirs")), 5),
                        "burst": num(ap.get("NbTirParSalves")),
                        "ammo_per_salvo": num(ap.get("AffichageMunitionParSalve")),
                        "salvo_stock": salves[si] if isinstance(salves, list) and 0 <= si < len(salves) else None,
                        "salvo_index": si,
                    })
        pools = {}
        for w in weapons:
            pool = pools.setdefault(w["salvo_index"], {"index": w["salvo_index"],
                                                      "stock": w["salvo_stock"], "weapons": []})
            pool["weapons"].append({"turret": w["turret"], "name": w["name"],
                                    "caliber": w["caliber"], "ammo_class": w["ammo_class"],
                                    "ammo_ref": w["ammo_ref"]})
        salvo_pools = [pools[k] for k in sorted(pools)]
        fuel = None
        fm = bycls.get("TFuelModuleDescriptor")
        if fm:
            fuel = {"capacity": pretty_num(num(mod_prop(fm, "FuelCapacity")), 6),
                    "duration_s": pretty_num(num(mod_prop(fm, "FuelMoveDuration")), 6)}
        summary = {
            "name": name, "alias": alias or "", "name_localized": hash_name or "",
            "country": country, "country_label": COUNTRY_LABELS.get(country, country),
            "factory": factory, "factory_label": FACTORY_LABELS.get(factory, ""),
            "moving": moving, "moving_label": MOVING_LABELS.get(moving, ""),
            "role": role or "", "year": num(props.get("ProductionYear")), "price": price,
            "max_packs": num(props.get("MaxPacks")), "stars": num(props.get("CoutEtoile")),
            "prototype": props.get("IsPrototype") if isinstance(props.get("IsPrototype"), bool) else None,
            "hp": hp, "armor": armor, "speed": speed, "weapons": weapons, "fuel": fuel,
            "salvo_pools": salvo_pools,
        }
        summary["consistency"] = self._unit_consistency(unit)
        return summary

    def _unit_consistency(self, unit):
        """Compare the unit-level fields with their TypeUnit-main copies.

        Pristine 1:1 semantics (TUniteAuSolDescriptor deep dossier):
        NameInMenuToken / MotherCountry are identical on unit and TypeUnit main;
        ProductionYear maps to Filters[2]; UnitTypeTokens maps to Filters[3]
        (77 units additionally carry the unused-in-unit Naval token there).
        This is display-only; the editor never auto-rewrites the copies.
        """
        props = unit.get("props") or {}
        tu = None
        for link in unit.get("modules") or []:
            if link.get("controller") == "TypeUnitController":
                tu = self.project.modules.get((link.get("default") or {}).get("$ref"))
                break
        tprops = (tu or {}).get("props") or {}

        def hv(v):
            if isinstance(v, dict) and v.get("$hash") is not None:
                return str(v.get("$hash"))
            return None

        def sv(v):
            if isinstance(v, dict) and v.get("$str") is not None:
                return v.get("$str")
            return None

        out = []
        un, tn = hv(props.get("NameInMenuToken")), hv(tprops.get("NameInMenuToken"))
        if un is not None or tn is not None:
            ok = un == tn
            out.append({"key": "name", "ok": ok,
                        "label": "单位名同步" if ok else "单位名不一致",
                        "detail": "Unit.NameInMenuToken=%s ↔ TypeUnit.NameInMenuToken=%s" % (un, tn)})
        uc, tc = sv(props.get("MotherCountry")), sv(tprops.get("MotherCountry"))
        if uc is not None or tc is not None:
            ok = uc == tc
            out.append({"key": "country", "ok": ok,
                        "label": "国家同步" if ok else "国家不一致",
                        "detail": "Unit.MotherCountry=%s ↔ TypeUnit.MotherCountry=%s" % (uc, tc)})

        fmap = {}
        fr = tprops.get("Filters")
        if isinstance(fr, dict) and isinstance(fr.get("$map"), list):
            for pair in fr["$map"]:
                try:
                    key = int(pair[0])
                except (TypeError, ValueError):
                    continue
                fmap[key] = [h for h in (hv(x) for x in (pair[1] or [])) if h]
        year = props.get("ProductionYear")
        if isinstance(year, int) and 2 in fmap:
            exp = "62505953911361" if year <= 1980 else ("62505953911366" if year <= 1985 else "62505953911425")
            ok = exp in fmap[2]
            bucket = {"62505953911361": "1980年前", "62505953911366": "1981-1985年", "62505953911425": "1986年後"}.get(exp, exp)
            out.append({"key": "year", "ok": ok,
                        "label": "年代同步" if ok else "年代不同步",
                        "detail": "ProductionYear=%d → 「%s」；Filters[2]=%s" % (year, bucket, fmap[2])})
        ut = set()
        for x in (props.get("UnitTypeTokens") or []):
            h = hv(x)
            if h:
                ut.add(h)
        if 3 in fmap:
            f3 = set(fmap[3])
            extra, missing = f3 - ut, ut - f3
            naval = "62506243794138"
            if not extra and not missing:
                ok, label = True, "特化标签同步"
            elif extra == {naval} and not missing:
                ok, label = True, "Filters[3] 仅多 Naval"
            else:
                ok, label = False, "特化标签不同步"
            detail = "UnitTypeTokens=%s；Filters[3]=%s" % (sorted(ut), sorted(f3))
            if ok and extra:
                detail += "（该 77 个单位常见差异：仅 Filters[3] 有 Naval，原版允许）"
            out.append({"key": "tokens", "ok": ok, "label": label, "detail": detail})
        return out

    def check(self):
        errors, warnings = UM.validate(self.project, UM.load_schema())
        return {"errors": errors, "warnings": warnings}

    # ------------------------------------------------------------------ state
    def state(self):
        units = []
        controllers = set()
        for uid, u in sorted(self.project.units.items()):
            units.append({"id": uid, "cls": u.get("class"), "title": _title(u.get("class")),
                          "count": len(u.get("modules") or [])})
            for l in u.get("modules") or []:
                if l.get("controller"):
                    controllers.add(l["controller"])
        mods = []
        for mid in sorted(self.project.modules):
            mm = self.project.modules[mid]
            mods.append({"id": mid, "cls": mm.get("class"), "title": _title(mm.get("class"))})
        return {"units": units,
                "modules": len(self.project.modules),
                "module_list": mods,
                "controllers": sorted(controllers),
                "path": os.path.relpath(self.path, ROOT).replace("\\", "/"),
                "schema_classes": len(self._schema),
                "external": self.project.external or {},
                "labels": {"factory": {str(k): v for k, v in FACTORY_LABELS.items()},
                           "moving": {str(k): v for k, v in MOVING_LABELS.items()},
                           "country": COUNTRY_LABELS}}

    # ------------------------------------------------------------------- graph
    def graph(self, unit_id):
        p = self.project
        if unit_id not in p.units:
            raise KeyError("unit not found: %s" % unit_id)
        u = p.units[unit_id]
        rootcls = u.get("class")

        def node(ref, cls, name, rel, role=None):
            return {"ref": ref, "cls": cls, "title": _title(cls), "name": name,
                    "rel": rel, "role": role or role_of(cls), "kids": []}

        def mod_node(mid, rel, ancestors):
            m = p.modules.get(mid)
            if m is None:
                n = node("missing:" + mid, "?", mid, rel)
                n["missing"] = True
                return n
            cls = m.get("class")
            n = node(mid, cls, mid, rel) if mid not in ancestors else node(mid, cls, mid, rel)
            if mid in ancestors:
                n["cycle"] = True
                return n
            newanc = ancestors | {mid}
            refs = []
            for prop in m.get("props") or {}:
                _walk_refs(m["props"][prop], prop, refs)
            for tid, lab in refs:
                if tid not in p.modules:
                    continue
                n["kids"].append(mod_node(tid, lab, newanc))
            return n

        root = node("unit:" + unit_id, rootcls, unit_id, "(根对象)")
        for link in u.get("modules") or []:
            d = link.get("default") or {}
            mid = d.get("$ref") if isinstance(d, dict) else None
            if not mid:
                continue
            ctrl = link.get("controller") or "?"
            root["kids"].append(mod_node(mid, "Modules · " + ctrl, frozenset(["unit:" + unit_id])))
        return {"root": root, "unit": unit_id,
                "counts": {"modules": len(p.modules), "units": len(p.units)}}

    # -------------------------------------------------------------------- info
    def info(self, ref):
        p = self.project
        if ref.startswith("unit:"):
            uid = ref[5:]
            u = p.units.get(uid)
            if u is None:
                raise KeyError("unit not found: %s" % uid)
            ucls = u.get("class")
            declared = self._declared(ucls)
            props = []
            for k, v in declared.items():
                val = (u.get("props") or {}).get(k)
                props.append({"prop": k, "type": v.get("type", "?"), "meaning": v.get("meaning", ""),
                              "text": self._val_text(val), "present": k in (u.get("props") or {}),
                              "allowed": allowed_refs(ucls, k)})
            links = []
            for i, l in enumerate(u.get("modules") or []):
                d = l.get("default") or {}
                mid = d.get("$ref") if isinstance(d, dict) else None
                links.append({"controller": l.get("controller"), "module_id": mid,
                              "cls": (p.modules.get(mid) or {}).get("class") if mid else None,
                              "title": _title((p.modules.get(mid) or {}).get("class")) if mid else None,
                              "direct": bool(l.get("direct")), "index": i})
            return {"ref": ref, "kind": "unit", "id": uid, "name": uid, "cls": ucls,
                    "title": _title(ucls), "props": props, "links": links,
                    "refprops": [], "add_options": self._module_add_options(u),
                    "summary": self._unit_summary(u)}
        m = p.modules.get(ref)
        if m is None:
            raise KeyError("module not found: %s" % ref)
        cls = m.get("class")
        declared = self._declared(cls)
        props = []
        refprops = []
        for k, v in declared.items():
            val = (m.get("props") or {}).get(k)
            props.append({"prop": k, "type": v.get("type", "?"), "meaning": v.get("meaning", ""),
                          "text": self._val_text(val), "present": k in (m.get("props") or {}),
                          "allowed": allowed_refs(cls, k)})
            ty = v.get("type", "")
            allowed = allowed_refs(cls, k)
            if allowed and ("ObjectReference" in ty or ty in ("List", "MapList")):
                count = len(val) if isinstance(val, list) else None
                refprops.append({"prop": k, "type": ty, "meaning": v.get("meaning", ""),
                                 "count": count, "allowed": allowed})
        children = []
        for k, val in (m.get("props") or {}).items():
            refs = []
            _walk_refs(val, k, refs)
            for tid, lab in refs:
                tm = p.modules.get(tid)
                if tm is None:
                    continue
                ch = {"prop": k, "label": lab, "target": tid, "cls": tm.get("class"),
                      "title": _title(tm.get("class")), "name": tid}
                if isinstance(val, list) and lab.startswith(k + "[") and lab.endswith("]"):
                    try:
                        idx = int(lab[len(k) + 1:-1])
                        if 0 <= idx < len(val) and isinstance(val[idx], dict) and val[idx].get("$ref") == tid:
                            ch["list_index"] = idx
                    except ValueError:
                        pass
                children.append(ch)
        return {"ref": ref, "kind": "module", "id": ref, "name": ref, "cls": cls,
                "title": _title(cls), "props": props, "refprops": refprops, "links": [],
                "children": children}

    @staticmethod
    def _val_text(v):
        if v is None:
            return None
        return json.dumps(v, ensure_ascii=False)

    # --------------------------------------------------------------- operations
    def op(self, payload):
        """Execute one assembly operation. Raises ValueError/KeyError on input errors."""
        op = payload.get("op")
        if op == "clone_unit":
            src = payload.get("src")
            name = (payload.get("name") or "").strip()
            if not name:
                raise ValueError("新单位名不能为空")
            if name in self.project.units:
                raise ValueError("单位已存在: %s" % name)
            if src not in self.project.units:
                raise KeyError("unit not found: %s" % src)
            self.project.copy_unit(src, name)
            self.save()
            return {"ok": True, "message": "已克隆单位 → %s（%d 条模块表项）" %
                    (name, len(self.project.units[name].get("modules") or [])),
                    "ref": "unit:" + name, "select": "unit:" + name}

        if op == "import_unit":
            name = (payload.get("name") or "").strip()
            if not name:
                raise ValueError("缺少单位名")
            if name in self.project.units:
                return {"ok": True, "message": "单位 %s 已在草稿里" % name,
                        "ref": "unit:" + name, "select": "unit:" + name, "existing": True}
            model = ndf_source_model()
            if model.find(name) is None:
                raise KeyError("原版 NDF 找不到单位: %s" % name)
            before = len(self.project.modules)
            reuse = _reuse_by_oid(self.project, model)
            UM.import_unit(model, name, self.project, reuse_by_oid=reuse)
            self.save()
            return {"ok": True, "message": "已从原版 NDF 导入 %s（新增 %d 个模块，草稿共 %d 个单位）" %
                    (name, len(self.project.modules) - before, len(self.project.units)),
                    "ref": "unit:" + name, "select": "unit:" + name,
                    "added_modules": len(self.project.modules) - before}

        if op == "clone_module":
            src = payload.get("src")
            new_id = (payload.get("new_id") or "").strip() or None
            mid = self.project.clone_module(src, new_id)
            self.save()
            return {"ok": True, "message": "已克隆模块 %s → %s（%s）" %
                    (src, mid, (self.project.modules[mid] or {}).get("class")),
                    "ref": mid, "select": mid}

        if op == "add_ref":
            target = payload.get("target") or ""
            prop = payload.get("prop")
            module_id = payload.get("module_id")
            mode = payload.get("mode") or "append"
            if target.startswith("unit:"):
                uid = target[5:]
                u = self.project.units.get(uid)
                if u is None:
                    raise KeyError("unit not found: %s" % uid)
                p = self._declared(u.get("class")).get(prop)
                if p is None:
                    raise ValueError("%s 不是 %s 声明的属性" % (prop, u.get("class")))
                ty = p.get("type", "")
                if "ObjectReference" not in ty:
                    raise ValueError("单位页只支持设置单值 ObjectReference；%s 是 %s，请用对应编辑器" %
                                     (prop, ty))
                if module_id not in self.project.modules:
                    raise KeyError("target module not found: %s" % module_id)
                allowed = allowed_refs(u.get("class"), prop)
                target_cls = self.project.modules[module_id].get("class")
                if not allowed:
                    raise ValueError("%s.%s 在原版数据里没有任何对象引用，不能接入模块" %
                                     (u.get("class"), prop))
                if target_cls not in allowed:
                    raise ValueError("类型不匹配：%s.%s 只接受 %s，不能接 %s（%s）" %
                                     (u.get("class"), prop, " / ".join(allowed),
                                      target_cls, module_id))
                u.setdefault("props", {})[prop] = {"$ref": module_id}
                self.save()
                return {"ok": True, "message": "把 %s.%s 设为 → %s" % (target, prop, module_id),
                        "select": target}
            m = self.project.modules.get(target)
            if m is None:
                raise KeyError("module not found: %s" % target)
            dm = self._declared(m.get("class"))
            p = dm.get(prop)
            if p is None:
                raise ValueError("%s 不是 %s 声明的属性" % (prop, m.get("class")))
            if module_id not in self.project.modules:
                raise KeyError("target module not found: %s" % module_id)
            ty = p.get("type", "")
            allowed = allowed_refs(m.get("class"), prop)
            target_cls = self.project.modules[module_id].get("class")
            if not allowed:
                raise ValueError("%s.%s 在原版数据里没有任何对象引用，不能接入模块" %
                                 (m.get("class"), prop))
            if target_cls not in allowed:
                raise ValueError("类型不匹配：%s.%s 只接受 %s，不能接 %s（%s）" %
                                 (m.get("class"), prop, " / ".join(allowed),
                                  target_cls, module_id))
            val = {"$ref": module_id}
            if "ObjectReference" in ty:
                m.setdefault("props", {})[prop] = val
                msg = "把 %s.%s 设为 → %s" % (target, prop, module_id)
            elif ty == "List":
                cur = m.setdefault("props", {}).get(prop)
                if mode == "set" or not isinstance(cur, list):
                    m["props"][prop] = [val]
                    msg = "把 %s.%s 设为 [→ %s]" % (target, prop, module_id)
                else:
                    cur.append(val)
                    msg = "把 → %s 追加到 %s.%s（现在 %d 项）" % (module_id, target, prop, len(cur))
            else:
                raise ValueError("%s.%s 的类型是 %s，不是引用/列表；请用嵌套表或表编辑器改" %
                                 (target, prop, ty))
            self.save()
            return {"ok": True, "message": msg, "select": target}

        if op == "add_unit_module":
            unit_id = payload.get("unit")
            template = payload.get("template")
            new_id = (payload.get("new_id") or "").strip() or None
            controller = (payload.get("controller") or "").strip()
            u = self.project.units.get(unit_id)
            if u is None:
                raise KeyError("unit not found: %s" % unit_id)
            tmpl = self.project.modules.get(template)
            if tmpl is None:
                raise KeyError("template module not found: %s" % template)
            tmpl_cls = tmpl.get("class")
            cname = ((tmpl.get("props") or {}).get("ControllerName") or {}).get("$str")
            if not cname:
                raise ValueError("模板 %s（%s）没有 ControllerName，不能作为单位模块" %
                                 (template, tmpl_cls))
            if controller and controller != cname:
                raise ValueError("controller 必须等于模板自己的 ControllerName：%s" % cname)
            controller = cname
            rules = dependencies().get("unit_modules", {}).get(u.get("class")) or {}
            if controller not in rules or tmpl_cls not in (rules[controller].get("classes") or {}):
                allowed = []
                for ctl, rec in rules.items():
                    if tmpl_cls in (rec.get("classes") or {}):
                        allowed.append(ctl)
                hint = ("；同类模块可用的 controller：%s" % "、".join(sorted(allowed))) if allowed else ""
                raise ValueError(
                    "依赖校验拒绝：%s 不能直接添加到 %s 的模块表。"
                    "只能添加原版单位 Modules 直接使用的模块类型%s" %
                    (tmpl_cls, u.get("class"), hint))
            mid = self.project.clone_module(template, new_id)
            mods = u.setdefault("modules", [])
            replaced = False
            for link in mods:
                if link.get("controller") == controller:
                    link["default"] = {"$ref": mid}
                    replaced = True
                    break
            if not replaced:
                mods.append({"controller": controller,
                             "default": {"$ref": mid}, "selection": []})
            self.save()
            if replaced:
                msg = "已把模板 %s 克隆为 %s；%s · %s 的原有表项被替换（保留 selection）" % \
                      (template, mid, unit_id, controller)
            else:
                msg = "已把模板 %s 克隆为 %s 并挂到 %s · %s" % (template, mid, unit_id, controller)
            return {"ok": True, "message": msg, "ref": mid, "select": mid,
                    "controller": controller, "replaced": replaced}

        if op == "set_prop":
            target = payload.get("target") or ""
            prop = payload.get("prop")
            text = payload.get("value")
            if target.startswith("unit:"):
                uid = target[5:]
                if uid not in self.project.units:
                    raise KeyError("unit not found: %s" % uid)
                cls = self.project.units[uid].get("class")
            else:
                m = self.project.modules.get(target)
                if m is None:
                    raise KeyError("module not found: %s" % target)
                cls = m.get("class")
            if prop not in self._declared(cls):
                raise ValueError("%s 不是 %s 声明的属性" % (prop, cls))
            import unit_editor as UE
            try:
                value = UE.parse_value(str(text))
            except SystemExit as exc:  # parse_value raises SystemExit on bad syntax
                raise ValueError(str(exc))
            self.project.set_prop(target, prop, value)
            self.save()
            return {"ok": True, "message": "已设置 %s.%s" % (target, prop), "select": target}

        if op == "remove_unit_module":
            unit_id = payload.get("unit") or payload.get("target", "")[5:]
            index = payload.get("index")
            u = self.project.units.get(unit_id)
            if u is None:
                raise KeyError("unit not found: %s" % unit_id)
            mods = u.get("modules") or []
            try:
                index = int(index)
            except (TypeError, ValueError):
                raise ValueError("index 必须是数字")
            if index < 0 or index >= len(mods):
                raise ValueError("模块表项 index 越界: %s（共 %d 项）" % (index, len(mods)))
            rem = mods.pop(index)
            mid = (rem.get("default") or {}).get("$ref")
            self.save()
            return {"ok": True, "message": "已删除模块表项 [%d] %s → %s（模块对象本体仍留在 project 里，未删）" %
                    (index, rem.get("controller"), mid), "select": "unit:" + unit_id}

        if op == "remove_ref":
            target = payload.get("target") or ""
            prop = payload.get("prop")
            index = payload.get("index")
            if target.startswith("unit:"):
                uid = target[5:]
                u = self.project.units.get(uid)
                if u is None:
                    raise KeyError("unit not found: %s" % uid)
                uprops = u.setdefault("props", {})
                if prop not in uprops:
                    raise ValueError("%s 没有属性 %s" % (target, prop))
                val = uprops[prop]
                if isinstance(val, list):
                    raise ValueError("%s.%s 是 List；单位属性不支持按 index 删引用" % (target, prop))
                del uprops[prop]
                self.save()
                return {"ok": True, "message": "已清除单位属性 %s.%s（原值 %s）" %
                        (target, prop, self._val_text(val)), "select": target}
            m = self.project.modules.get(target)
            if m is None:
                raise KeyError("module not found: %s" % target)
            props = m.get("props") or {}
            if prop not in props:
                raise ValueError("%s 没有属性 %s" % (target, prop))
            val = props[prop]
            if index is not None:
                if not isinstance(val, list):
                    raise ValueError("%s.%s 不是 List，不能按 index 删" % (target, prop))
                try:
                    i = int(index)
                except (TypeError, ValueError):
                    raise ValueError("index 必须是数字")
                if i < 0 or i >= len(val):
                    raise ValueError("index 越界: %s（%s 共 %d 项）" % (i, prop, len(val)))
                rem = val.pop(i)
                msg = "已从 %s.%s 删除第 %d 项（%s）" % (target, prop, i, self._val_text(rem))
            else:
                # Robust fallback for list refs: allow delete by module id when
                # the caller could not resolve a list index (e.g. after a page
                # refresh inserted another reference ahead of it).
                if isinstance(val, list) and payload.get("module_id"):
                    wanted = payload.get("module_id")
                    hit = None
                    for i, x in enumerate(val):
                        if isinstance(x, dict) and x.get("$ref") == wanted:
                            hit = i
                            break
                    if hit is not None:
                        val.pop(hit)
                        self.save()
                        return {"ok": True,
                                "message": "已从 %s.%s 删除引用 → %s（第 %d 项）" %
                                           (target, prop, wanted, hit),
                                "select": target}
                if isinstance(val, list):
                    raise ValueError("%s.%s 是 List，要提供 index" % (target, prop))
                del props[prop]
                msg = "已删除引用属性 %s.%s（原值 %s）" % (target, prop, self._val_text(val))
            self.save()
            return {"ok": True, "message": msg, "select": target}

        if op == "set_unit_ref":
            target = payload.get("target") or ""
            prop = payload.get("prop")
            unit_name = (payload.get("unit_name") or "").strip()
            if target.startswith("unit:"):
                uid = target[5:]
                u = self.project.units.get(uid)
                if u is None:
                    raise KeyError("unit not found: %s" % uid)
                owner_cls = u.get("class")
                obj = u
            else:
                m = self.project.modules.get(target)
                if m is None:
                    raise KeyError("module not found: %s" % target)
                owner_cls = m.get("class")
                obj = m
            decl = self._declared(owner_cls).get(prop)
            if decl is None:
                raise ValueError("%s 不是 %s 声明的属性" % (prop, owner_cls))
            allowed = allowed_refs(owner_cls, prop)
            if "TUniteAuSolDescriptor" not in allowed:
                raise ValueError("%s.%s 在原版数据里不接受 TUniteAuSolDescriptor 引用" %
                                 (owner_cls, prop))
            if not unit_name:
                raise ValueError("必须从单位表选一个单位")
            known = {x.get("id") for x in unit_catalog()}
            known |= set(self.project.units)
            if unit_name not in known:
                raise KeyError("单位表里找不到单位：%s" % unit_name)
            # Reuse an existing external unit entry if one already represents it.
            eid = None
            for k, v in (self.project.external or {}).items():
                if (v or {}).get("name") == unit_name and (v or {}).get("class") == "TUniteAuSolDescriptor":
                    eid = k
                    break
            if eid is None:
                eid = "ext_" + unit_name
                i = 2
                while eid in self.project.external:
                    eid = "ext_%s_%d" % (unit_name, i)
                    i += 1
                self.project.external[eid] = {"class": "TUniteAuSolDescriptor", "name": unit_name}
            obj.setdefault("props", {})[prop] = {"$unit": eid}
            self.save()
            return {"ok": True, "message": "已把 %s.%s 设为升级链单位 %s（外部引用 %s）" %
                    (target, prop, unit_name, eid), "select": target, "external": eid}

        if op == "add_localisation":
            text = (payload.get("text") or "").strip()
            if not text:
                raise ValueError("新词条的显示文字不能为空")
            h = int.from_bytes(hashlib.sha256(text.encode("utf-8")).digest()[:8], "little") & ((1 << 60) - 1)
            extra = {}
            try:
                extra = json.load(open(LOC_EXTRA_PATH, encoding="utf-8"))
            except Exception:  # noqa: BLE001
                extra = {}
            extra[str(h)] = text
            json.dump(extra, open(LOC_EXTRA_PATH, "w", encoding="utf-8"),
                      ensure_ascii=False, indent=1)
            return {"ok": True, "hash": str(h), "text": text,
                    "message": "已新建本地预览词条：%s → %s（hash=sha256 前 8 字节 & 2^60-1；尚未写入游戏 .dic）" %
                               (h, text), "local_only": True}

        if op == "remove_prop":
            target = payload.get("target") or ""
            prop = payload.get("prop")
            if target.startswith("unit:"):
                uid = target[5:]
                obj = self.project.units.get(uid)
                if obj is None:
                    raise KeyError("unit not found: %s" % uid)
            else:
                obj = self.project.modules.get(target)
                if obj is None:
                    raise KeyError("module not found: %s" % target)
            cls = obj.get("class")
            if prop not in self._declared(cls):
                raise ValueError("%s 不是 %s 声明的属性" % (prop, cls))
            container = obj.setdefault("props", {})
            if prop not in container:
                return {"ok": True, "message": "%s.%s 本来未设置" % (target, prop),
                        "select": target}
            old = container.pop(prop)
            self.save()
            return {"ok": True, "message": "已清除 %s.%s（原值 %s）" %
                    (target, prop, self._val_text(old)), "select": target}

        if op == "check":
            c = self.check()
            return {"ok": True, "select": payload.get("select"),
                    "message": "校验：%d errors / %d warnings" % (len(c["errors"]), len(c["warnings"])),
                    "errors": c["errors"], "warnings": c["warnings"]}

        raise ValueError("unknown op: %r" % (op,))


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("state")
    p = sub.add_parser("graph"); p.add_argument("unit")
    p = sub.add_parser("info"); p.add_argument("ref")
    a = ap.parse_args()
    am = AssembleModel()
    if a.cmd == "state":
        print(json.dumps(am.state(), ensure_ascii=False, indent=1))
    elif a.cmd == "graph":
        g = am.graph(a.unit)
        print("root", g["root"]["name"], g["root"]["cls"], "kids", len(g["root"]["kids"]))
    else:
        print(json.dumps(am.info(a.ref), ensure_ascii=False)[:2000])
