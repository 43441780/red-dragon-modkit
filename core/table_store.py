"""NDF table store: one table per object class.

A table = all objects of one class; a row = one object; a column = one declared
property.  Base data is read from the pristine everything.ndfbin; edits go to an
overlay JSON (data/editor/table_edits.json) and never touch the game files.

    python core\\table_store.py stats
    python core\\table_store.py tables
    python core\\table_store.py table TUniteAuSolDescriptor --limit 5
"""
import argparse
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf
import ndf_explore as E
import unit_model as UM
import class_gloss as CG

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EDITS_PATH = os.path.join(ROOT, "data", "editor", "table_edits.json")
OVERRIDES_PATH = os.path.join(ROOT, "data", "editor", "meaning_overrides.json")

# ---------------------------------------------------------------------------
# Table catalogue: class -> Chinese title / short description / preferred columns.
# Classes not listed here still get an automatic table (title = class name,
# columns = the 6 most used declared properties).
# ---------------------------------------------------------------------------
TABLES = [
    ("TUniteAuSolDescriptor", "单位表", "地面单位：35 个自身属性 + Modules（25 条模块引用）",
     ["ClassNameForDebug", "MotherCountry", "Factory", "ProductionYear", "ProductionPrice",
      "MaxPacks", "MaxDeployableAmount", "UnitTypeTokens", "UnitMovingType", "NameInMenuToken"]),
    ("TTypeUnitModuleDescriptor", "类型表", "TypeUnitController：国家、显示名、职能、4 轴筛选",
     ["MotherCountry", "NameInMenuToken", "TypeUnitValue", "TypeUnitHintToken", "GenerateName",
      "Filters", "UnitInfoJaugeType"]),
    ("TWeaponManagerModuleDescriptor", "武器管理器表", "TurretDescriptorList / Salves",
     ["_ShortDatabaseName", "TurretDescriptorList", "Salves", "SalvoIsMainSalvo"]),
    ("TTurretTwoAxisDescriptor", "炮塔表", "双轴炮塔：旋转速度、角度、挂载列表",
     ["Tag", "TagIndex", "VitesseRotation", "AngleRotationMax", "AngleRotationMinPitch",
      "AngleRotationMaxPitch", "MountedWeaponDescriptorList", "UnitIdleManagerDescriptor", "NbFX"]),
    ("TTurretUnitDescriptor", "炮塔表 · 单管", "TTurretUnitDescriptor", None),
    ("TTurretInfanterieDescriptor", "炮塔表 · 步兵", "TTurretInfanterieDescriptor", None),
    ("TMountedWeaponDescriptor", "武器挂载表", "Ammunition + EffectTag + 行进间射击",
     ["Ammunition", "EffectTag", "TirEnMouvement", "SalvoStockIndex",
      "SalvoStockIndex_ForInterface", "TirContinu", "AnimateOnlyOneSoldier"]),
    ("TAmmunition", "弹药表", "射程 / 射速 / 威力 / 散布 / 命中规则",
     ["TypeName", "Arme", "PhysicalDamages", "PorteeMaximale", "TempsEntreDeuxTirs",
      "TempsEntreDeuxSalves", "NbTirParSalves", "NbrProjectilesSimultanes", "TempsDeVisee",
      "AngleDispersion", "SuppressDamages", "SupplyCost", "RayonPinned", "HitRollRule"]),
    ("TMouvementHandlerLandVehicleDescriptor", "动力表 · 陆上载具", "速度 / 加速 / 转向 / 公路加成",
     ["Maxspeed", "SpeedBonusOnRoad", "TempsDemiTour", "MaxAcceleration", "MaxDeceleration",
      "UnitMovingType", "CriticalEffectModule"]),
    ("TMouvementHandlerHelicopterDescriptor", "动力表 · 直升机", None, None),
    ("TMouvementHandlerAirplaneDescriptor", "动力表 · 固定翼", None, None),
    ("TFuelModuleDescriptor", "燃料表", "FuelCapacity / FuelMoveDuration",
     ["FuelCapacity", "FuelMoveDuration"]),
    ("TScannerConfigurationDescriptor", "观瞄配置表", "视野 / 探测范围 / 光学强度",
     ["PorteeVision", "DetectionTBA", "OpticalStrength", "OpticalStrengthAltitude",
      "SpecializedOpticalStrengths", "SpecializedDetections", "UnitType"]),
    ("TModernWarfareScannerModuleDescriptor", "侦测规则表", "VisibilityRollRule", ["VisibilityRollRule"]),
    ("TVisibilityModuleDescriptor", "隐蔽表", "UnitStealthBonus", ["UnitStealthBonus"]),
    ("TModernWarfareDamageModuleDescriptor", "伤害模块表", "MaxDamages / MaxHPForHUD / CommonDamageDescriptor",
     ["MaxDamages", "MaxHPForHUD", "Experience", "AutoOrientation", "CommonDamageDescriptor"]),
    ("TModernWarfareCommonDamageDescriptor", "伤害公共参数表", "压制 / 掉血档位 / 护甲组 / 效果列表",
     ["MaxSuppressionDamages", "PaliersPhysicalDamages", "PaliersSuppressDamages",
      "StunDamagesToGetStunned", "StunDamagesRegen", "BlindageProperties",
      "PhysicalDamagesEffects", "SuppressDamagesEffects", "TestMoralRollRule"]),
    ("TBlindageProperties", "护甲组表", "前 / 侧 / 后 / 顶 四个 TArmorDescriptor 引用",
     ["ArmorDescriptorFront", "ArmorDescriptorSides", "ArmorDescriptorRear", "ArmorDescriptorTop"]),
    ("TArmorDescriptor", "护甲表", "Name + BaseBlindage", ["Name", "BaseBlindage"]),
    ("TPhysicalDamagesEffects", "掉血效果表", "TPhysicalDamagesEffects", None),
    ("TSuppressDamagesEffects", "压制效果表", "TSuppressDamagesEffects", None),
    ("TCriticalEffectModuleDescriptor", "致命伤模块表", "EffectsOnFront / Sides / Rear / FromTerrain",
     ["EffectsOnFront", "EffectsOnSides", "EffectsOnRear", "EffectsFromTerrain", "Bounds",
      "TerrainCriticalEffectTimer"]),
    ("TModernWarfareExperienceModuleDescriptor", "经验表", "经验获取参数",
     ["CanWinExperience", "ExperienceGainBySecond", "KillExperienceBonus"]),
    ("TCompanyUnitModuleDescriptor", "班组表", "CompanyUnitController", None),
    ("TApparenceModelModuleDescriptor", "外观模块表", "Depiction / 可点选 / 包围盒骨骼",
     ["ControllerName", "Depiction", "PickableObject", "GameplayBBoxBoneName",
      "DefaultMultiRenderTypeMaterialPack"]),
    ("TDepictionTemplate", "外观模板表", "LOD 备选 / Operators / Actions（开火语句）", None),
    ("TDepictionDescriptor", "外观描述表", "SelectorId + MeshDescriptor", ["SelectorId", "MeshDescriptor", "AdditionalMaterialTags"]),
    ("TTimelyReceiverFactoryCarrier", "外观载体表", "DepictionTemplate 引用", None),
    ("TResourceMultiMaterialMesh", "网格资源表", "FileName（*.Ase2NdfBin）", ["FileName", "UsefulnessMask"]),
    ("TUIResourceTexture", "图像资源表", "FileName（卡图/图标）", ["FileName", "UsefulnessMask"]),
    ("TTransportableModuleDescriptor", "可运输表", "运输类别 / 可乘载具列表", None),
    ("TTransporterModuleDescriptor", "运输表", "TTransporterModuleDescriptor", None),
    ("TModuleSelector", "模块选择器表", "ControllerName / Selection / Default", None),
    ("TModuleSelectorFilter", "选择器过滤器表", "Condition + Descriptor", None),
    ("TFlagsModuleDescriptor", "标志位表", "InitialFlagSet", None),
    ("TLinkTeamModuleDescriptor", "编队链接表", "TLinkTeamModuleDescriptor", None),
    ("THaloModuleDescriptor", "光环表", "Depiction / IsFlyer", None),
    ("TInflammableModuleDescriptor", "易燃表", "TInflammableModuleDescriptor", None),
    ("TTargetCoordinatorModuleDescriptor", "目标协调表", "TTargetCoordinatorModuleDescriptor", None),
    ("TPositionModuleDescriptor", "位置表", "TPositionModuleDescriptor", None),
    ("TGhostManagerDescriptor", "幽灵表", "TGhostManagerDescriptor", None),
    ("TModernWarfareCadavreModuleDescriptor", "残骸表", "TModernWarfareCadavreModuleDescriptor", None),
    ("TIAStratModuleDescriptor", "AI 战略表", "TIAStratModuleDescriptor", None),
    ("TStateEngineModuleDescriptor", "状态机表", "TStateEngineModuleDescriptor", None),
    ("TSelectionModuleDescriptor", "选中表", "TSelectionModuleDescriptor", None),
    ("TDebugModuleDescriptor", "调试表", "TDebugModuleDescriptor", None),
    ("TMissileCarriageModuleDescriptor", "导弹挂载表", "TMissileCarriageModuleDescriptor", None),
    ("TGroupeCombatModuleDescriptor", "战斗群组表", "TGroupeCombatModuleDescriptor", None),
    ("TFlareModuleDescriptor_MW", "干扰弹表", "TFlareModuleDescriptor_MW", None),
    ("TAttacheAeroportModuleDescriptor", "机场附着表", "TAttacheAeroportModuleDescriptor", None),
    ("THeliApparenceModuleDescriptor", "直升机外观表", "THeliApparenceModuleDescriptor", None),
    ("TCommandManagerModuleDescriptor", "指挥管理表", "TCommandManagerModuleDescriptor", None),
    ("TTurretSkeletonModuleDescriptor", "炮塔骨架表", "TTurretSkeletonModuleDescriptor", None),
    ("TModuleModernWarfareSupplyDescriptor", "补给模块表", "TModuleModernWarfareSupplyDescriptor", None),
    ("TCapturableModuleDescriptor", "可占领表", "TCapturableModuleDescriptor", None),
    ("TUniteDescriptor", "单位表 · 其他", "公司 / 建筑 / 列表等（TUniteDescriptor）", None),
    ("TModernWarfareHitRollRule", "命中规则表", "TModernWarfareHitRollRule", None),
    ("TModernWarfareVisibilityRollRule", "可见性规则表", "TModernWarfareVisibilityRollRule", None),
    ("TCompositeHappening", "复合语句表", "TCompositeHappening（动作/语句）", None),
    ("TSequencingActionHappening", "序列动作表", "TSequencingActionHappening", None),
    ("TActionCall", "动作调用表", "TActionCall（NamedParams + Action）", None),
    ("TActionDescriptorLaunchEffetOnSousMobile", "挂点开火动作表", "TActionDescriptorLaunchEffetOnSousMobile", None),
]

TITLES = {t[0]: t[1] for t in TABLES}
DESCS = {t[0]: (t[2] or "") for t in TABLES}

SCALAR = UM.SCALAR
TABLE_STRS = UM.TABLE


def value_json(m, val):
    """ndf.Value -> JSON shape (same vocabulary as the editor project format)."""
    t = val.type
    if t in SCALAR:
        return val.value
    if t in TABLE_STRS:
        s = m.n.strings[val.value] if 0 <= val.value < len(m.n.strings) else None
        return {"$str": s}
    if t == ndf.T_WIDESTRING:
        return {"$widestr": val.value}
    if t == ndf.T_LOCALISATIONHASH:
        return {"$hash": val.value}
    if t == ndf.T_TRANSTABLE:
        i = val.value
        return {"$tran": m.n.trans[i] if 0 <= i < len(m.n.trans) else None}
    if t == ndf.T_OBJECTREF:
        return {"$ref": val.value[0]}
    if t == ndf.T_LIST:
        return [value_json(m, x) for x in (val.items or [])]
    if t in (ndf.T_MAPLIST, ndf.T_MAP):
        items = [val.items] if t == ndf.T_MAP else (val.items or [])
        return {"$map": [[value_json(m, k), value_json(m, v)] for k, v in items]}
    if t == ndf.T_UNSET:
        return {"$unset": True}
    if t == ndf.T_VECTOR:
        return {"$vec": list(val.value) if isinstance(val.value, (list, tuple)) else val.value}
    if t == ndf.T_TRIPPLEINT:
        return {"$triple": list(val.value) if isinstance(val.value, (list, tuple)) else val.value}
    if t in (ndf.T_EUGINT2, ndf.T_EUGFLOAT2):
        return {"$pair": list(val.value) if isinstance(val.value, (list, tuple)) else val.value}
    if t in (ndf.T_COLOR32, ndf.T_COLOR128):
        return {"$color": str(val.value)[:40]}
    if t in (ndf.T_BLOB, ndf.T_ZIPBLOB):
        raw = val.value if isinstance(val.value, (bytes, bytearray)) else b""
        return {"$blob": len(raw)}
    if t == ndf.T_REFERENCE:
        return {"$ext": "reference:%s" % str(val.value)[:40]}
    return {"$ext": "unknown-type-%s" % t}


def parse_text(text):
    """Text syntax for a cell (same idea as unit_editor.parse_value, refs are ints):
        @41576          -> {"$ref": 41576}
        hash:123        -> {"$hash": 123}
        str:RDA         -> {"$str": "RDA"}
        tran:NAME       -> {"$tran": "NAME"}
        refs:1,2        -> [{"$ref":1},{"$ref":2}]
        nums:1,2.5      -> [1,2.5]
        json:{...}      -> raw JSON
        plain JSON / bare string otherwise
    """
    s = text.strip()
    try:
        if s.startswith("@"):
            return {"$ref": int(s[1:].strip())}
        if s.startswith("hash:"):
            return {"$hash": int(s[5:].strip())}
        if s.startswith("str:"):
            return {"$str": s[4:]}
        if s.startswith("tran:"):
            return {"$tran": s[5:]}
        if s.startswith("refs:"):
            return [{"$ref": int(x.strip())} for x in s[5:].split(",") if x.strip()]
        if s.startswith("nums:"):
            return [float(x) if "." in x else int(x) for x in s[5:].split(",") if x.strip()]
        if s.startswith("json:"):
            return json.loads(s[5:])
        try:
            return json.loads(s)
        except ValueError:
            return s
    except ValueError as exc:
        raise ValueError("bad value %r: %s" % (text, exc))


def edit_text(j):
    """JSON value -> the text shown in the edit box (parse_text(edit_text(j)) == j)."""
    if isinstance(j, dict):
        if "$ref" in j:
            return "@%s" % j["$ref"]
        if "$hash" in j:
            return "hash:%s" % j["$hash"]
        if "$str" in j:
            return "str:%s" % j["$str"]
        if "$tran" in j:
            return "tran:%s" % j["$tran"]
    if isinstance(j, list) and all(isinstance(x, dict) and "$ref" in x for x in j) and j:
        return "refs:" + ",".join(str(x["$ref"]) for x in j)
    if isinstance(j, list) and j and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in j):
        return "nums:" + ",".join(str(x) for x in j)
    return "json:" + json.dumps(j, ensure_ascii=False, separators=(",", ":"))


def class_title(cls):
    """(title, source) for any class. source: 'hand' (curated/hand overrides) or 'auto' (直译)."""
    if cls in TITLES:
        return TITLES[cls], "hand"
    zh, missing, is_hand = CG.gloss(cls)
    return (zh or cls), ("hand" if is_hand else "auto")


def class_description(cls):
    if cls in DESCS and DESCS[cls]:
        return DESCS[cls]
    title, src = class_title(cls)
    return "类名直译（自动，未验证）" if src == "auto" else "类名手工命名"


class TableStore(object):
    def __init__(self, load=True):
        self._m = E.Model(UM.DEFAULT_DB) if load else None
        self.schema = json.load(open(UM.SCHEMA, encoding="utf-8"))
        self.edits = self._load_edits()
        self.overrides = {"schema": "wgr-meaning-overrides-v1", "props": {}, "titles": {}}
        self._overrides_mtime = None
        self._refresh_overrides(force=True)
        self._cache_cls = None
        self._cache_rows = None

    # --------------------------------------------------- translation overrides
    def _refresh_overrides(self, force=False):
        """Re-read data/editor/meaning_overrides.json whenever its mtime changes."""
        try:
            mt = os.path.getmtime(OVERRIDES_PATH)
        except OSError:
            mt = None
        if not force and mt == self._overrides_mtime:
            return
        self._overrides_mtime = mt
        self.overrides = {"schema": "wgr-meaning-overrides-v1", "props": {}, "titles": {}}
        if mt is None:
            return
        try:
            d = json.load(open(OVERRIDES_PATH, encoding="utf-8"))
            self.overrides = {"schema": d.get("schema", "wgr-meaning-overrides-v1"),
                              "props": d.get("props") or {}, "titles": d.get("titles") or {}}
        except (ValueError, OSError):
            pass

    def _save_overrides(self):
        os.makedirs(os.path.dirname(OVERRIDES_PATH), exist_ok=True)
        json.dump(self.overrides, open(OVERRIDES_PATH, "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        try:
            self._overrides_mtime = os.path.getmtime(OVERRIDES_PATH)
        except OSError:
            self._overrides_mtime = None
        self._cache_cls = None   # column headers may have changed

    def meaning_info(self, cls, prop):
        """(effective_meaning, source, default_meaning, default_source).
        source = 'override' when the user calibrated it in webpage."""
        info = self.schema.get(cls) or {}
        p = next((x for x in info.get("props", []) if x["prop"] == prop), None)
        default = (p or {}).get("meaning", "")
        dsrc = (p or {}).get("meaning_source", "")
        ov = self.overrides["props"].get(cls + "." + prop)
        if ov:
            return ov, "override", default, dsrc
        return default, dsrc, default, dsrc

    def set_meaning(self, cls, prop, text):
        self._refresh_overrides()
        info = self.schema.get(cls)
        if info is None:
            raise ValueError("class %s not in schema" % cls)
        if not any(x["prop"] == prop for x in info["props"]):
            raise ValueError("%s.%s is not a declared property" % (cls, prop))
        text = (text or "").strip()
        if not text:
            raise ValueError("译文不能为空")
        self.overrides["props"][cls + "." + prop] = text
        self._save_overrides()
        m, src, d, ds = self.meaning_info(cls, prop)
        return {"ok": True, "cls": cls, "prop": prop, "meaning": m,
                "meaning_source": src, "default_meaning": d, "default_source": ds}

    def reset_meaning(self, cls, prop):
        self._refresh_overrides()
        self.overrides["props"].pop(cls + "." + prop, None)
        self._save_overrides()
        m, src, d, ds = self.meaning_info(cls, prop)
        return {"ok": True, "cls": cls, "prop": prop, "meaning": m,
                "meaning_source": src, "default_meaning": d, "default_source": ds}

    def set_title(self, cls, text):
        self._refresh_overrides()
        text = (text or "").strip()
        if not text:
            raise ValueError("表名不能为空")
        self.overrides["titles"][cls] = text
        self._save_overrides()
        return {"ok": True, "cls": cls, "title": text}

    def reset_title(self, cls):
        self._refresh_overrides()
        self.overrides["titles"].pop(cls, None)
        self._save_overrides()
        return {"ok": True, "cls": cls, "title": self.title_info(cls)[0]}

    def title_info(self, cls):
        """(effective title, source): source is override/hand/auto."""
        self._refresh_overrides()
        ov = self.overrides["titles"].get(cls)
        if ov:
            return ov, "override"
        return class_title(cls)

    def title_override_count(self):
        return len(self.overrides.get("titles", {}))

    def meaning_override_count(self):
        return len(self.overrides.get("props", {}))

    @property
    def m(self):
        if self._m is None:
            self._m = E.Model(UM.DEFAULT_DB)
        return self._m

    # ------------------------------------------------------------ edits file
    def _load_edits(self):
        if os.path.exists(EDITS_PATH):
            try:
                d = json.load(open(EDITS_PATH, encoding="utf-8"))
                if isinstance(d.get("cells"), dict):
                    return d
            except ValueError:
                pass
        return {"schema": "wgr-table-edits-v1", "ndf": "wargame-rd-131544", "cells": {}}

    def _save_edits(self):
        os.makedirs(os.path.dirname(EDITS_PATH), exist_ok=True)
        json.dump(self.edits, open(EDITS_PATH, "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)

    def _row_edits(self, cls, oid):
        return self.edits["cells"].get(cls, {}).get(str(oid), {})

    def edited_cells_count(self):
        return sum(len(o) for c in self.edits["cells"].values() for o in c.values())

    # -------------------------------------------------------------- catalogue
    def counts(self):
        return collections.Counter(self.m.cls(o) for o in self.m.n.objects)

    def _columns(self, cls):
        info = self.schema.get(cls) or {}
        byname = {p["prop"]: p for p in info.get("props", [])}
        want = None
        for t in TABLES:
            if t[0] == cls:
                want = t[3]
                break
        if not want:
            ps = sorted(info.get("props", []), key=lambda p: -(p.get("fill") or 0))
            want = [p["prop"] for p in ps[:6]]
        out = []
        for name in want:
            p = byname.get(name)
            m, src, d, ds = self.meaning_info(cls, name)
            out.append({"prop": name, "type": (p or {}).get("type", "?"),
                        "meaning": m, "meaning_source": src,
                        "default_meaning": d, "default_source": ds,
                        "overridden": src == "override"})
        return out

    def tables(self):
        self._refresh_overrides()
        cnt = self.counts()
        curated = []
        seen = set()
        for t in TABLES:
            cls = t[0]
            if cls not in cnt:
                continue
            seen.add(cls)
            tt, tsrc = self.title_info(cls)
            curated.append({"id": cls, "title": tt, "desc": t[2] or "",
                            "count": cnt[cls], "columns": self._columns(cls),
                            "title_source": tsrc})
        others = []
        for c, n in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])):
            if c in seen:
                continue
            tt, src = self.title_info(c)
            others.append({"id": c, "count": n, "title": tt, "title_source": src})
        return {"tables": curated, "others": others,
                "stats": {"classes": len(cnt), "objects": len(self.m.n.objects),
                          "tables": len(curated) + len(others),
                          "edited_cells": self.edited_cells_count()}}

    # ------------------------------------------------------------ display text
    def label_of(self, oid):
        t = self.m.by_id.get(oid)
        if t is None:
            return "#%d (missing)" % oid
        return self.m.debug.get(oid) or ("%s_%d" % (self.m.cls(t).lower(), oid))

    def json_text(self, j, limit=56, depth=0):
        """Compact human text for a JSON cell value."""
        if j is None:
            return ""
        if isinstance(j, bool):
            s = "true" if j else "false"
        elif isinstance(j, (int, float)):
            s = ("%g" % j) if isinstance(j, float) else str(j)
        elif isinstance(j, str):
            s = j
        elif isinstance(j, list):
            if depth > 2:
                s = "[%d]" % len(j)
            else:
                parts = [self.json_text(x, limit, depth + 1) for x in j[:4]]
                s = "[" + ", ".join(parts) + ("…" if len(j) > 4 else "") + "]"
        elif isinstance(j, dict):
            if "$ref" in j:
                oid = j["$ref"]
                t = self.m.by_id.get(oid)
                s = "→ %s #%s" % ((self.m.cls(t) if t is not None else "?"), oid)
            elif "$str" in j:
                s = str(j["$str"])
            elif "$widestr" in j:
                s = str(j["$widestr"])
            elif "$hash" in j:
                s = "hash:%s" % j["$hash"]
            elif "$tran" in j:
                s = "TRAN:%s" % j["$tran"]
            elif "$map" in j:
                s = "map[%d]" % len(j["$map"])
            elif "$unset" in j:
                s = "Unset"
            elif "$vec" in j:
                s = "vec%s" % j["$vec"]
            elif "$triple" in j:
                s = "triple%s" % j["$triple"]
            elif "$pair" in j:
                s = "pair%s" % j["$pair"]
            elif "$blob" in j:
                s = "<blob %s>" % j["$blob"]
            else:
                s = json.dumps(j, ensure_ascii=False)[:limit]
        else:
            s = str(j)
        s = s.replace("\n", " ")
        if limit and len(s) > limit:
            s = s[:limit - 1] + "…"
        return s

    # --------------------------------------------------------------- table view
    def _cell_json(self, obj, prop):
        ed = self._row_edits(self.m.cls(obj), obj.id)
        if prop in ed:
            return ed[prop], True
        for pid, val in obj.props:
            if self.m.pname.get(pid) == prop:
                return value_json(self.m, val), False
        return None, False

    def _build_rows(self, cls):
        if self._cache_cls == cls and self._cache_rows is not None:
            return self._cache_rows
        cols = [c["prop"] for c in self._columns(cls)]
        rows = []
        for o in self.m.n.objects:
            if self.m.cls(o) != cls:
                continue
            cells = []
            for p in cols:
                j, _ = self._cell_json(o, p)
                cells.append(self.json_text(j, 52))
            rows.append({"id": o.id, "label": self.m.debug.get(o.id) or ("#%d" % o.id),
                         "cells": cells})
        self._cache_cls, self._cache_rows = cls, rows
        return rows

    def table_page(self, cls, q="", offset=0, limit=50):
        if cls not in self.schema and not any(self.m.cls(o) == cls for o in self.m.n.objects[:1]):
            # cheap membership test
            pass
        self._refresh_overrides()
        info = {"id": cls, "title": self.title_info(cls)[0], "desc": class_description(cls),
                "title_source": self.title_info(cls)[1],
                "columns": self._columns(cls)}
        rows = self._build_rows(cls)
        total = len(rows)
        q = (q or "").strip().lower()
        if q:
            rows = [r for r in rows if q in r["label"].lower()
                    or any(q in c.lower() for c in r["cells"])]
        filtered = len(rows)
        offset = max(0, int(offset)); limit = max(1, min(500, int(limit)))
        page = rows[offset:offset + limit]
        edited = self.edits["cells"].get(cls, {})
        for r in page:
            r["edited"] = str(r["id"]) in edited
        return {"table": info, "total": total, "filtered": filtered,
                "offset": offset, "limit": limit, "rows": page,
                "edited_cells": self.edited_cells_count()}

    # ---------------------------------------------------------------- row detail
    def row_detail(self, oid):
        self._refresh_overrides()
        obj = self.m.by_id.get(int(oid))
        if obj is None:
            raise KeyError("object %s not found" % oid)
        cls = self.m.cls(obj)
        info = self.schema.get(cls) or {}
        declared = info.get("props", [])
        known = {p["prop"] for p in declared}
        out = []
        seen = set()
        for p in declared:
            name = p["prop"]
            seen.add(name)
            j, mod = self._cell_json(obj, name)
            m, msrc, mdef, mdsrc = self.meaning_info(cls, name)
            out.append({"prop": name, "type": p.get("type", "?"),
                        "meaning": m, "meaning_source": msrc,
                        "meaning_default": mdef, "meaning_default_source": mdsrc,
                        "fill": p.get("fill", 0),
                        "present": any(self.m.pname.get(pid) == name for pid, _ in obj.props),
                        "modified": mod, "json": j,
                        "display": self.json_text(j, 90), "text": edit_text(j) if j is not None else ""})
        for pid, val in obj.props:      # undeclared extras (should be none)
            name = self.m.pname.get(pid)
            if name in seen:
                continue
            j = value_json(self.m, val)
            out.append({"prop": name, "type": "?", "meaning": "", "fill": 0, "present": True,
                        "modified": name in self._row_edits(cls, oid), "json": j,
                        "display": self.json_text(j, 90), "text": edit_text(j)})
        return {"id": obj.id, "class": cls, "label": self.label_of(obj.id),
                "props": out, "edited": len(self._row_edits(cls, oid))}

    # ------------------------------------------------------------------- editing
    def set_cell(self, oid, prop, text):
        obj = self.m.by_id.get(int(oid))
        if obj is None:
            raise KeyError("object %s not found" % oid)
        cls = self.m.cls(obj)
        info = self.schema.get(cls)
        if info is None:
            raise ValueError("class %s has no declared schema" % cls)
        p = next((x for x in info["props"] if x["prop"] == prop), None)
        if p is None:
            raise ValueError("%s.%s is not a declared property" % (cls, prop))
        j = parse_text(text)
        types = [t for t in p["type"].split("/") if t in UM.TYPE_CHECKS]
        if types and not any(UM.TYPE_CHECKS[t](j) for t in types):
            raise ValueError("type mismatch for %s.%s: expected %s, got %s" %
                             (cls, prop, p["type"], json.dumps(j, ensure_ascii=False)[:80]))
        cells = self.edits["cells"].setdefault(cls, {})
        row = cells.setdefault(str(obj.id), {})
        row[prop] = j
        self._save_edits()
        self._cache_cls = None
        return {"ok": True, "id": obj.id, "prop": prop, "display": self.json_text(j, 90),
                "text": edit_text(j)}

    def reset_cell(self, oid, prop):
        obj = self.m.by_id.get(int(oid))
        if obj is None:
            raise KeyError("object %s not found" % oid)
        cls = self.m.cls(obj)
        row = self.edits["cells"].get(cls, {}).get(str(obj.id), {})
        row.pop(prop, None)
        if not row:
            self.edits["cells"].get(cls, {}).pop(str(obj.id), None)
        if not self.edits["cells"].get(cls):
            self.edits["cells"].pop(cls, None)
        self._save_edits()
        self._cache_cls = None
        return {"ok": True}

    def reset_row(self, oid):
        obj = self.m.by_id.get(int(oid))
        if obj is None:
            raise KeyError("object %s not found" % oid)
        cls = self.m.cls(obj)
        self.edits["cells"].get(cls, {}).pop(str(obj.id), None)
        if not self.edits["cells"].get(cls):
            self.edits["cells"].pop(cls, None)
        self._save_edits()
        self._cache_cls = None
        return {"ok": True}


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats")
    sub.add_parser("tables")
    p = sub.add_parser("table"); p.add_argument("cls"); p.add_argument("--limit", type=int, default=5); p.add_argument("--q", default="")
    p = sub.add_parser("row"); p.add_argument("id")
    args = ap.parse_args()
    st = TableStore()
    if args.cmd == "stats":
        ts = st.tables()
        print(json.dumps(ts["stats"], ensure_ascii=False))
        print("curated tables:", len(ts["tables"]), " others:", len(ts["others"]))
        for t in ts["tables"][:8]:
            print(" %5d  %-28s %s" % (t["count"], t["id"], t["title"]))
    elif args.cmd == "tables":
        for t in st.tables()["tables"]:
            print("%5d  %-56s %-22s %s" % (t["count"], t["id"], t["title"], t["desc"][:40]))
    elif args.cmd == "table":
        r = st.table_page(args.cls, args.q, 0, args.limit)
        print(r["table"]["title"], r["table"]["id"], "total", r["total"])
        print(" | ".join(c["prop"] for c in r["table"]["columns"]))
        for row in r["rows"]:
            print(row["id"], row["label"], " | ".join(row["cells"]))
    elif args.cmd == "row":
        d = st.row_detail(args.id)
        print(d["label"], d["class"], "#", d["id"])
        for p in d["props"]:
            print("  %-34s %-20s %s" % (p["prop"], p["type"], p["display"][:70]))


if __name__ == "__main__":
    main()
