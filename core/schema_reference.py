"""Generate a parameter (property) reference for the compiled NDF schema.

For every class in everything.ndfbin this dumps its declared properties with
type, fill rate across instances, value samples, and (where known) a meaning.

    python core\\schema_reference.py                 # write docs/UNIT_SCHEMA.md + json
    python core\\schema_reference.py --class TUniteAuSolDescriptor
    python core\\schema_reference.py --class TModuleSelector --json

Meanings come from docs/SCRIPTING.md, the community "Internal Values Manual"
(ResidentMario), our own audits, and inference; unknown ones stay "-".
"""
import argparse
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf
import ndf_explore as E
import ndf_explore
import meaning_auto

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DB = os.path.join(ROOT, "data", "ndf", "everything.ndfbin")
OUT_MD = os.path.join(ROOT, "docs", "UNIT_SCHEMA.md")
OUT_JSON = os.path.join(ROOT, "data", "reports", "schema_reference.json")
OUT_CLASSES = os.path.join(ROOT, "data", "reports", "schema_classes.json")

# (class, prop) -> meaning; prop-only entries are fallbacks.
MEANINGS = {
    # ---------------------------------------------------------- unit core
    ("TUniteAuSolDescriptor", "DescriptorId"): "引擎内部唯一键（多段哈希），不要改",
    ("TUniteAuSolDescriptor", "_ShortDatabaseName"): "带 Descriptor_ 前缀的内部名",
    ("TUniteAuSolDescriptor", "_ClassNameForDebug"): "非本地化名（调试用），军械库不显示",
    ("TUniteAuSolDescriptor", "ClassNameForDebug"): "非本地化名（调试用），军械库不显示",
    ("TUniteAuSolDescriptor", "StickToGround"): "地面单位 = True",
    ("TUniteAuSolDescriptor", "ManageUnitOrientation"): "可否 Shift+拖拽定向；步兵为空",
    ("TUniteAuSolDescriptor", "HitRollSizeModifier"): "体积对命中的修正，对应卡片“大小”",
    ("TUniteAuSolDescriptor", "DeathExplosionAmmo"): "死亡爆炸引用的 TAmmunition",
    ("TUniteAuSolDescriptor", "IconeType"): "卡片图标类型：1 默认 / 2 火炮与反舰 / 3 防空",
    ("TUniteAuSolDescriptor", "PositionInMenu"): "无作用（遗留）",
    ("TUniteAuSolDescriptor", "NameInMenuToken"): "军械库显示名（.dic 哈希）",
    ("TUniteAuSolDescriptor", "AliasName"): "备用名，多数是 NameInMenuToken 副本，无作用",
    ("TUniteAuSolDescriptor", "Category"): "1–6 的遗留字段，社区手册明确“无规律、可忽略”",
    ("TUniteAuSolDescriptor", "AcknowUnitType"): "语音/兵种类型；旧分类，平衡后不再更新",
    ("TUniteAuSolDescriptor", "TypeForAcknow"): "兵种大组（按主导职能命名，见 §4.5）",
    ("TUniteAuSolDescriptor", "Nationalite"): "阵营常量：NATO 空 / PACT = 1",
    ("TUniteAuSolDescriptor", "MotherCountry"): "国家缩写（US/UK/FR/RFA/URSS/RDA/…）",
    ("TUniteAuSolDescriptor", "ProductionYear"): "卡片上的年份（只影响显示）",
    ("TUniteAuSolDescriptor", "MaxPacks"): "每张卡最多可放入的份数",
    ("TUniteAuSolDescriptor", "Factory"): "军械库页签：3 后勤/6 步兵/7 空军/8 车辆/9 坦克/10 侦察/11 直升机/12 海军/13 支援",
    ("TUniteAuSolDescriptor", "ProductionPrice"): "价格：5 元列表，第 0 项是实际价格，其余是占位 15",
    ("TUniteAuSolDescriptor", "MaxDeployableAmount"): "各经验等级可部署数（Rookie→Elite）",
    ("TUniteAuSolDescriptor", "ShowInMenu"): "True = 真单位；导弹为 False",
    ("TUniteAuSolDescriptor", "ProductionTime"): "出场时间（秒）",
    ("TUniteAuSolDescriptor", "CoutEtoile"): "“星级”遗留字段，无作用",
    ("TUniteAuSolDescriptor", "TextureForInterface"): "卡片贴图资源",
    ("TUniteAuSolDescriptor", "TextureTransportForInterface"): "运输单位在卡片背后的贴图",
    ("TUniteAuSolDescriptor", "TextureMotherCountryForInterface"): "卡片国旗贴图",
    ("TUniteAuSolDescriptor", "UnitTypeTokens"): "特化可用性标签（7 种，见 NDF_DATA_GRAMMAR §4.6）",
    ("TUniteAuSolDescriptor", "UnitMovingType"): "移动方式：1 步兵/2 轮式重/3 轮式轻/5 履带/6 空中/7 两栖轮/8 两栖履带/9 海军",
    ("TUniteAuSolDescriptor", "VitesseCombat"): "战斗中速度（意义不明）",
    ("TUniteAuSolDescriptor", "UpgradeRequired"): "升级链：本单位显示在该单位右侧",
    ("TUniteAuSolDescriptor", "UpgradeRequire"): "升级链：本单位显示在该单位右侧",
    ("TUniteAuSolDescriptor", "IsPrototype"): "原型单位，不能用全局牌组",
    ("TUniteAuSolDescriptor", "Key"): "无作用（遗留）",
    ("TUniteAuSolDescriptor", "HitRollECMModifier"): "ECM 等级，仅飞机/舰船",
    ("TUniteAuSolDescriptor", "Modules"): "模块列表：每个 TModuleSelector 指向一个功能模块",
    # ------------------------------------------------------- module selector
    ("TModuleSelector", "ControllerName"): "模块类型名（如 MainApparenceController、TypeUnitController）",
    ("TModuleSelector", "Selection"): "条件过滤器列表（决定该模块何时生效）",
    ("TModuleSelector", "Default"): "默认指向的模块对象",
    ("TModuleSelector", "Label"): "HUD 用标签",
    ("TModuleSelector", "Optional"): "是否可选模块",
    # ---------------------------------------------------- type unit module
    ("TTypeUnitModuleDescriptor", "ControllerName"): "固定 TypeUnitController",
    ("TTypeUnitModuleDescriptor", "TypeUnitValue"): "职能枚举（33 种，见 §4.4）",
    ("TTypeUnitModuleDescriptor", "TypeUnitHintToken"): "职能提示（.dic 哈希，给出职能名）",
    ("TTypeUnitModuleDescriptor", "NameInMenuToken"): "游戏内显示名（区别于军械库名）",
    ("TTypeUnitModuleDescriptor", "GenerateName"): "固定 True",
    ("TTypeUnitModuleDescriptor", "Filters"): "4 轴筛选：1 悬停名 / 2 年代 A/B/C / 3 特化 / 4 杂项标签",
    ("TTypeUnitModuleDescriptor", "MotherCountry"): "国家副本",
    ("TTypeUnitModuleDescriptor", "UnitInfoJaugeType"): "信息面板条类型",
    ("TTypeUnitModuleDescriptor", "Training"): "步兵训练等级哈希（仅步兵）",
    ("TTypeUnitModuleDescriptor", "CIWS"): "舰船 CIWS 显示等级（只影响文字）",
    ("TTypeUnitModuleDescriptor", "Sailing"): "舰船航行类型显示（深水/近海/内河）",
    # ------------------------------------------------ appearance / infantry
    ("TApparenceModelModuleDescriptor", "Depiction"): "外观载体（模型/贴图引用链）",
    ("TGroupeCombatModuleDescriptor", "GfxWeaponModels"): "步兵武器模型（TWeaponModelHolder 列表）",
    ("TGroupeCombatModuleDescriptor", "GfxPorteur"): "步兵载体名称",
    ("TWeaponModelHolder", "GfxWeaponModel"): "主武器模型（含 depiction→Ase2NdfBin）",
    ("TWeaponModelHolder", "GfxSecondaryWeaponModel"): "副武器模型（如 _bazooka）",
    # --------------------------------------------------------- transport
    ("TTransportableModuleDescriptor", "Categories"): "被运载类别：[\"infanterie\"] 或 [\"barge\"]（登陆舰）",
    ("TTransportableModuleDescriptor", "TransportListAvailableForSpawn"): "可乘载具单位列表",
    ("TTransportableModuleDescriptor", "SuppressDamageRatioIfTransporterKilled"): "运输工具被毁时的压制伤害比例",
    ("TTransporterModuleDescriptor", "Categories"): "运载方类别：infanterie / barge",
    # --------------------------------------------------------- weapons
    ("TWeaponManagerModuleDescriptor", "Turrets"): "炮塔列表",
    ("TTurretTwoAxisDescriptor", "MountedWeaponDescriptorList"): "炮塔上的武器列表",
    ("TMountedWeaponDescriptor", "Ammunition"): "弹药（TAmmunition）引用",
    ("TAmmunition", "TypeArme"): "武器类型哈希（主炮/ATGM/机枪…，见社区手册表）",
    ("TAmmunition", "Arme"): "AP 数值编码：5–34 动能、35–64 化学能、3 高爆",
    ("TAmmunition", "PhysicalDamages"): "单发 HE 伤害",
    ("TAmmunition", "RadiusSplashPhysicalDamages"): "爆炸半径（HE 溅射）",
    ("TAmmunition", "PorteeMaximale"): "对地最大射程（单位 13000≈1750 m）",
    ("TAmmunition", "PorteeMaximaleTBA"): "对直升机最大射程",
    ("TAmmunition", "PorteeMaximaleHA"): "对固定翼最大射程",
    ("TAmmunition", "TempsEntreDeuxTirs"): "点射内间隔（秒）",
    ("TAmmunition", "TempsDeVisee"): "瞄准时间（秒）",
    ("TAmmunition", "Guidance"): "制导：0/空 无、1 雷达、2 反辐射",
    ("TAmmunition", "IsFireAndForget"): "发射后不管",
    ("TAmmunition", "HitRollRule"): "命中率规则（基础/移动命中、临界）",
    # ---------------------------------------------------------- damage
    ("TModernWarfareDamageModuleDescriptor", "CommonDamageDescriptor"): "护甲/生命/压制参数",
    ("TModernWarfareCommonDamageDescriptor", "MaxDamages"): "生命值",
    ("TModernWarfareCommonDamageDescriptor", "AutoOrientation"): "自动朝向目标（正面装甲）",
    ("TModernWarfareCommonDamageDescriptor", "Transporter"): "是否运输工具（字符串标记）",
    ("TModernWarfareCommonDamageDescriptor", "IsTargetableAsBoat"): "是否可被反舰武器锁定",
    ("TVisibilityModuleDescriptor", "UnitStealthBonus"): "可见性倍率（0.1 极差 … 3 极好）",
    # ---------------------------------------------------------- deck rules
    ("TDeckRulesModifier", "ActivationCost"): "各工厂激活费修正（-1 = 少 1 点）",
    ("TDeckRulesModifier", "SlotsAvailable"): "各工厂卡位加成（装甲=坦克 +4）",
    ("TDeckRulesModifier", "ExperienceBonus"): "各工厂初始经验加成（装甲=坦克 +2）",
    ("TDeckRulesModifier", "IsNavalDeck"): "海军牌组标记",
    ("TShowRoomDeckRuleManager", "ModifiersForUnitType"): "7 个 UnitTypeToken → 特化修正器",
    ("TShowRoomDeckRuleManager", "ValidCombinations"): "672 条 国家/联盟 × 特化 × 年代 合法性组合",
    ("TShowRoomDeckRuleManager", "DefaultSlotMatrix"): "各工厂默认卡位数（9×5）",
    ("TShowRoomDeckRuleManager", "DefaultCostMatrix"): "各工厂默认激活费（9×9）",
    ("TDeckConstraints", "Country"): "国家（或 DC_ALL_NB）",
    ("TDeckConstraints", "UnitType"): "特化 token（或 all）",
    ("TDeckConstraints", "Category"): "年代类别 A/B/C（或 all）",
    # ---------------------------------------------------------- misc common
    ("TModuleSelectorFilter", "Condition"): "过滤器条件对象引用",
    ("TModuleSelectorFilter", "Value"): "条件参数值",
    ("TModuleSelectorCondition_ParamEquals_Integer", "ParamId"): "参数 ID（条件作用对象）",
    ("TModuleSelectorCondition_ParamEquals_Integer", "ParamValue"): "期望值",
    # ------------------------------------------------------- appearance / LOD
    ("TApparenceModelModuleDescriptor", "ControllerName"): "固定 ApparenceModelController",
    ("TApparenceModelModuleDescriptor", "GfxDescriptor"): "外观/模型描述符引用",
    ("TApparenceModelModuleDescriptor", "DefaultVisibility"): "默认可见性",
    ("TApparenceModelModuleDescriptor", "PickableObject"): "可点选对象",
    ("TApparenceModelModuleDescriptor", "GameplayBBoxBoneName"): "玩法包围盒骨骼名",
    ("TApparenceModelModuleDescriptor", "DefaultMultiRenderTypeMaterialPack"): "多渲染类型材质包",
    ("TDepictionDescriptor", "MeshDescriptor"): "该 LOD 的网格资源引用",
    ("TDepictionDescriptor", "SelectorId"): "选择器：high/mid/low/wrecked… 等状态",
    ("TDepictionDescriptor", "AdditionalMaterialTags"): "附加材质标签",
    ("TDepictionDescriptor", "DisabledOperators"): "禁用的动作算子",
    ("TDepictionDescriptor", "RequireOthersSkeleton"): "是否依赖其它骨架",
    ("TDepictionTemplate", "DepictionAlternatives"): "各 LOD/状态的 depiction 列表",
    ("TDepictionTemplate", "Selector"): "当前选择器",
    ("TDepictionTemplate", "Actions"): "动作列表",
    ("TDepictionTemplate", "Operators"): "动作算子列表",
    ("TDepictionTemplate", "SubDepictions"): "子 depiction",
    ("TDepictionTemplate", "SubDepictionGenerators"): "子 depiction 生成器",
    ("TDepictionTemplate", "Constants"): "常量表",
    ("TTimelyReceiverFactoryCarrier", "DepictionTemplate"): "指向 depiction 模板",
    ("TResourceMultiMaterialMesh", "FileName"): "网格文件（.spk 内路径）",
    ("TResourceMultiMaterialMesh", "UsefulnessMask"): "用途掩码（LOD/场景）",
    ("TUIResourceTexture", "FileName"): "贴图文件",
    ("TUIResourceTexture", "UsefulnessMask"): "用途掩码",
    ("TUIResourceTexture", "AsynchronousTextureSourceCarac"): "异步贴图来源参数",
    ("TEugBWideString", "Value"): "宽字符串值",
    # ------------------------------------------------------------- weapons
    ("TWeaponManagerModuleDescriptor", "_ShortDatabaseName"): "内部短名",
    ("TWeaponManagerModuleDescriptor", "ControllerName"): "固定 WeaponManagerController",
    ("TWeaponManagerModuleDescriptor", "TurretDescriptorList"): "炮塔描述符列表",
    ("TWeaponManagerModuleDescriptor", "Salves"): "各武器备弹/连发数（按 SalvoStockIndex 取）",
    ("TWeaponManagerModuleDescriptor", "SalvoIsMainSalvo"): "主武器标记",
    ("TWeaponManagerModuleDescriptor", "HasMainSalvo"): "是否有主武器",
    ("TTurretTwoAxisDescriptor", "AngleRotationMax"): "水平旋转范围（度）",
    ("TTurretTwoAxisDescriptor", "AngleRotationMaxPitch"): "最大仰角",
    ("TTurretTwoAxisDescriptor", "AngleRotationMinPitch"): "最小俯角",
    ("TTurretTwoAxisDescriptor", "AngleRotationBasePitch"): "静止俯仰角（仅双轴炮塔）",
    ("TTurretTwoAxisDescriptor", "VitesseRotation"): "炮塔转速",
    ("TTurretTwoAxisDescriptor", "NbFX"): "特效槽数量",
    ("TTurretTwoAxisDescriptor", "Tag"): "炮塔标签",
    ("TTurretTwoAxisDescriptor", "TagIndex"): "炮塔标签索引",
    ("TTurretTwoAxisDescriptor", "UnitIdleManagerDescriptor"): "待机动作管理器",
    ("TTurretTwoAxisDescriptor", "OwnerTurnHisChassisVerticallyToAttack"): "是否整车垂直对准目标",
    ("TTurretUnitDescriptor", "AngleRotationMax"): "水平旋转范围",
    ("TTurretUnitDescriptor", "AngleRotationMaxPitch"): "最大仰角",
    ("TTurretUnitDescriptor", "AngleRotationMinPitch"): "最小俯角",
    ("TTurretUnitDescriptor", "MountedWeaponDescriptorList"): "挂载武器列表",
    ("TTurretUnitDescriptor", "NbFX"): "特效槽数量",
    ("TTurretUnitDescriptor", "Tag"): "炮塔标签",
    ("TTurretUnitDescriptor", "TagIndex"): "炮塔标签索引",
    ("TTurretUnitDescriptor", "OwnerTurnHisChassisVerticallyToAttack"): "是否整车垂直对准目标",
    ("TTurretInfanterieDescriptor", "MountedWeaponDescriptorList"): "步兵武器列表（无炮塔旋转参数）",
    ("TTurretInfanterieDescriptor", "NbFX"): "特效槽数量",
    ("TTurretInfanterieDescriptor", "FlyingTimeAndHitPhysicalPropertyName"): "命中/飞行时间物理属性名",
    ("TTurretInfanterieDescriptor", "TargetPositionPhysicalPropertyName"): "目标位置物理属性名",
    ("TMountedWeaponDescriptor", "Ammunition"): "弹药描述符引用",
    ("TMountedWeaponDescriptor", "SalvoStockIndex"): "从武器管理器 Salves 的第几项取弹药",
    ("TMountedWeaponDescriptor", "SalvoStockIndex_ForInterface"): "卡片上第几格显示",
    ("TMountedWeaponDescriptor", "EffectTag"): "特效标签",
    ("TMountedWeaponDescriptor", "TirEnMouvement"): "能否行进间射击（STAT/SA/F&F 标签来源）",
    ("TMountedWeaponDescriptor", "TirContinu"): "持续射击",
    ("TMountedWeaponDescriptor", "AnimateOnlyOneSoldier"): "仅第一名士兵播放开火动画",
    # ----------------------------------------------------------- ammunition
    ("TAmmunition", "DescriptorId"): "内部唯一键",
    ("TAmmunition", "FX_vitesse_de_depart"): "出膛速度（仅视觉）",
    ("TAmmunition", "Level"): "卡片武器槽 1/2/3（null = 不显示）",
    ("TAmmunition", "Name"): "武器名（.dic 哈希）",
    ("TAmmunition", "TypeName"): "武器显示类型",
    ("TAmmunition", "NbrProjectilesSimultanes"): "同时发射弹丸数",
    ("TAmmunition", "Puissance"): "开火噪音（暴露度倍率）",
    ("TAmmunition", "TempsEntreDeuxFx"): "两次开火动画间隔（视觉）",
    ("TAmmunition", "AffichageMunitionParSalve"): "每次齐射显示的弹药消耗",
    ("TAmmunition", "NbTirParSalves"): "每轮齐射发数",
    ("TAmmunition", "TempsEntreDeuxTirs"): "点射内间隔（秒）",
    ("TAmmunition", "TempsEntreDeuxSalves"): "齐射间隔（秒）",
    ("TAmmunition", "PorteeMinimale"): "对地最小射程",
    ("TAmmunition", "PorteeMaximaleBateaux"): "对舰最大射程",
    ("TAmmunition", "PorteeMinimaleBateaux"): "对舰最小射程",
    ("TAmmunition", "PorteeMaximaleTBA"): "对直升机最大射程",
    ("TAmmunition", "PorteeMinimaleTBA"): "对直升机最小射程",
    ("TAmmunition", "PorteeMaximaleHA"): "对固定翼最大射程",
    ("TAmmunition", "PorteeMinimaleHA"): "对固定翼最小射程",
    ("TAmmunition", "PorteeMaximaleProjectile"): "反导拦截最大射程（DEF 标签）",
    ("TAmmunition", "PorteeMinimaleProjectile"): "反导拦截最小射程",
    ("TAmmunition", "AngleDispersion"): "散布角",
    ("TAmmunition", "SuppressDamages"): "单发压制伤害",
    ("TAmmunition", "RadiusSplashSuppressDamages"): "压制溅射半径",
    ("TAmmunition", "TirIndirect"): "是否间瞄射击",
    ("TAmmunition", "RayonPinned"): "压制半径（意义不明）",
    ("TAmmunition", "FireTriggeringProbability"): "引燃概率（燃烧/凝固汽油）",
    ("TAmmunition", "Caliber"): "口径显示哈希",
    ("TAmmunition", "WeaponCursorType"): "光标类型 1 炮/2 导弹/3 防空",
    ("TAmmunition", "NoiseDissumlationMalus"): "噪音消散惩罚",
    ("TAmmunition", "InterfaceWeaponTexture"): "卡片武器图标",
    ("TAmmunition", "AffichageMenu"): "菜单显示标记",
    ("TAmmunition", "SupplyCost"): "补给单价（升/发）",
    ("TAmmunition", "SmokeDescriptor"): "烟雾描述符（SMK 标签）",
    ("TAmmunition", "MissileTimeBetweenCorrections"): "导弹修正间隔（秒）",
    ("TAmmunition", "EfficaciteSelonPortee"): "AP 随距离衰减（KE 弹）",
    ("TAmmunition", "AffecteParNombre"): "受数量影响",
    ("TAmmunition", "NeedModelChange"): "是否需要切换模型",
    ("TAmmunition", "IsFireAndForget"): "发射后不管（F&F 标签）",
    ("TAmmunition", "IgnoreInflammabilityConditions"): "忽略可燃条件（NAPALM 标签）",
    ("TAmmunition", "InterdireTirReflexe"): "禁止反射射击（CIWS 相关）",
    ("TAmmunition", "TirReflexe"): "允许反射射击（CIWS 拦截）",
    ("TAmmunition", "DispersionAtMaxRange"): "最大射程散布",
    ("TAmmunition", "DispersionAtMinRange"): "最小射程散布",
    ("TAmmunition", "CorrectedShotDispersionMultiplier"): "校射散布倍率",
    ("TAmmunition", "RandomDispersion"): "随机散布",
    ("TAmmunition", "TempsAnimation"): "动画时间",
    ("TAmmunition", "IsSubAmmunition"): "集束弹药（CLUS 标签）",
    ("TAmmunition", "ProjectileType"): "弹种：5 导弹/1 间瞄/4 专用轰炸",
    ("TAmmunition", "MissileDescriptor"): "导弹外观描述符引用",
    # ---------------------------------------------------- company / behaviour
    ("TUniteDescriptor", "_ShortDatabaseName"): "内部短名",
    ("TUniteDescriptor", "ClassNameForDebug"): "调试名",
    ("TUniteDescriptor", "DescriptorId"): "内部唯一键",
    ("TUniteDescriptor", "Modules"): "模块列表",
    ("TUniteDescriptor", "UnitMovingType"): "移动方式（同单位表）",
    ("TUniteDescriptor", "NameInMenuToken"): "显示名哈希",
    ("TUniteDescriptor", "ShowInMenu"): "是否在菜单显示",
    ("TUniteDescriptor", "StickToGround"): "地面单位标记",
    ("TUniteDescriptor", "IsPrototype"): "原型单位标记",
    ("TUniteDescriptor", "MotherCountry"): "国家",
    ("TUniteDescriptor", "UnitTypeTokens"): "特化标签",
    ("TUniteDescriptor", "Category"): "遗留字段（无规律）",
    ("TUniteDescriptor", "Factory"): "军械库页签",
    ("TUniteDescriptor", "ProductionYear"): "年份",
    ("TUniteDescriptor", "ProductionPrice"): "价格",
    ("TUniteDescriptor", "MaxPacks"): "每卡份数",
    ("TUniteDescriptor", "IsPrototype"): "原型标记",
    ("TGroupeCombatModuleDescriptor", "BehaviourDescriptor"): "行为描述符",
    ("TGroupeCombatModuleDescriptor", "CadavreModule"): "尸体模型模块",
    ("TGroupeCombatModuleDescriptor", "DamageModule"): "伤害/护甲模块",
    ("TGroupeCombatModuleDescriptor", "PositionModule"): "位置/朝向模块",
    ("TGroupeCombatModuleDescriptor", "WeaponManagerModule"): "武器管理器模块",
    ("TGroupeCombatModuleDescriptor", "GfxPorteurGhost"): "幽灵载体外观",
    ("TCompanyUnitModuleDescriptor", "CompanyDescriptor"): "公司（班/排）描述符",
    ("TLimitationPerUnit", "Descriptor"): "被限制的单位引用",
    ("TLimitationPerUnit", "NbUnitByLevel"): "各经验等级数量上限",
    ("TLimitationPerUnit", "Transporter"): "运输单位标记",
    ("TLimitationPerUnit", "SuperTransporter"): "超级运输标记",
    ("TWargameNationDeck", "UnitLimitations"): "单位数量限制表",
    ("TWargameNationDeck", "BGTitleToken"): "战斗群标题哈希",
    ("TWargameNationDeck", "TitleToken"): "牌组标题哈希",
    ("TWargameNationDeck", "DescriptionToken"): "描述哈希",
    ("TWargameNationDeck", "EndOfMissionRules"): "任务结束规则",
    # ------------------------------------------------------------- sounds
    ("TAcknowUnitDescriptor", "Action"): "动作枚举：1 Move / 5 Attack / 22 Select / 23 Damage",
    ("TAcknowUnitDescriptor", "TypeSpecific"): "语音类型（26 种，见 NDF_DATA_GRAMMAR §4.5）",
    ("TAcknowUnitDescriptor", "FXName"): "音效描述符引用",
    ("TAcknowUnitDescriptor", "MotherCountry"): "国家（语音语言）",
    ("TAcknowUnitDescriptor", "Priority"): "播放优先级",
    ("TAcknowUnitDescriptor", "TimeBeforeLooping"): "循环前等待",
    ("TAcknowUnitDescriptor", "Version"): "版本",
    ("TAcknowUnitDescriptor", "Volume"): "音量",
    ("TSoundDescriptor", "TheSoundStream"): "声音流引用",
    ("TSoundDescriptor", "Settings_Identifier"): "混音设置标识",
    ("TSoundDescriptor", "SoundSettingsForLoading"): "加载期声音设置",
    ("TSoundDescriptor", "UseSpecialLoop"): "使用特殊循环",
    ("TSoundStream", "FileName"): "声音文件（.ogg/.wav → .ess）",
    # ---------------------------------------------------------- misc shared
    ("*", "FileName"): "资源文件路径",
    ("*", "Depiction"): "外观引用",
    ("*", "ControllerName"): "模块控制器名",
    ("*", "Value"): "值",
    ("*", "Priority"): "优先级",
    ("*", "Volume"): "音量",
    ("*", "Version"): "版本",
    ("*", "Tag"): "标签",
    ("*", "Tags"): "标签列表",
    ("*", "NbFX"): "特效槽数量",
    # ------------------------------------------------------- second batch
    ("TModuleSelector", "InitStage"): "初始化阶段（仅少数模块使用）",
    ("TAcknowUnitDescriptor", "Nationalite"): "阵营常量",
    ("TUniteDescriptor", "WorldIndex"): "世界对象索引",
    ("TUniteDescriptor", "HitRollSizeModifier"): "体积命中修正",
    ("TUniteDescriptor", "MaxDeployableAmount"): "各经验等级可部署数",
    ("TUniteDescriptor", "TextureForInterface"): "卡片贴图",
    ("TUniteDescriptor", "TextureMotherCountryForInterface"): "卡片国旗贴图",
    ("TUniteDescriptor", "TypeForAcknow"): "兵种大组",
    ("TUniteDescriptor", "Nationalite"): "阵营常量",
    ("TUniteDescriptor", "Key"): "遗留字段",
    ("TModuleSelectorFilter", "Descriptor"): "过滤器描述符引用",
    ("TWargameLabelModuleDescriptor", "CompanyName"): "公司名",
    ("TWargameLabelModuleDescriptor", "DisplayDescriptor"): "显示描述符",
    ("TWargameLabelModuleDescriptor", "HintToken"): "提示文本哈希",
    ("TWargameLabelModuleDescriptor", "NATOTexture"): "NATO 标签贴图",
    ("TWargameLabelModuleDescriptor", "RTSTexture"): "华约标签贴图",
    ("TWargameLabelModuleDescriptor", "NATOTextureName"): "NATO 贴图名",
    ("TWargameLabelModuleDescriptor", "RSTextureName"): "华约贴图名（拼写变体）",
    ("TWargameLabelModuleDescriptor", "UnidentifiedNATO"): "未识别 NATO 贴图",
    ("TWargameLabelModuleDescriptor", "UnidentifiedRTS"): "未识别华约贴图",
    ("TWargameLabelModuleDescriptor", "IsAltitudeDependent"): "是否随高度显示",
    ("TWargameLabelModuleDescriptor", "IsTransporter"): "是否运输单位",
    ("TWargameLabelModuleDescriptor", "IsPlane"): "是否飞机",
    ("TWargameLabelModuleDescriptor", "IsCommandementUnit"): "是否指挥单位",
    ("TAmmunition", "NoiseDissimulationMalus"): "噪音消散惩罚（拼写变体）",
    ("TAmmunition", "FX_frottement"): "空气阻力（物理）",
    ("TAmmunition", "FX_tir_tendu"): "直射物理参数",
    ("TAmmunition", "FX_tir_sans_physic"): "无物理开火参数",
    ("TAmmunition", "FireDescriptor"): "开火描述符",
    ("TTurretTwoAxisDescriptor", "FlyingTimeAndHitPhysicalPropertyName"): "命中/飞行时间物理属性名",
    ("TTurretTwoAxisDescriptor", "TargetPositionPhysicalPropertyName"): "目标位置物理属性名",
    ("TTurretTwoAxisDescriptor", "AngleRotationBase"): "静止水平角",
    ("TTurretUnitDescriptor", "FlyingTimeAndHitPhysicalPropertyName"): "命中/飞行时间物理属性名",
    ("TTurretUnitDescriptor", "TargetPositionPhysicalPropertyName"): "目标位置物理属性名",
    ("TCompositeHappening", "SubHappenings"): "子动作列表",
    ("TResourceAnimationMapHolder", "ResourceAnimations"): "动画资源映射",
    ("TMultipleResourceAnimationMapHolder", "ResourceAnimationsList"): "动画资源列表",
    ("TUnite_Gdc_AnimationFastAccessor", "ResourceAnimationHolder"): "动画资源持有者",
    ("TMissileCarriageSubDepictionMissileInfo", "MissileIndex"): "导弹索引",
    ("TMissileCarriageSubDepictionMissileInfo", "WeaponIndex"): "武器索引",
    ("TMissileCarriageWeaponInfo", "Count"): "挂载数量",
    ("TMissileCarriageWeaponInfo", "MissileType"): "导弹类型",
    ("TMissileCarriageWeaponInfo", "WeaponIndex"): "武器索引",
    ("TMissileCarriageWeaponInfo", "MountingType"): "挂载方式（2=内置）",
    ("TDeckConstraints", "Coalition"): "联盟",
    ("TMissileCarriageModuleDescriptor", "Connoisseur"): "挂载描述符",
    ("TMissileCarriageConnoisseur", "MeshDescriptor"): "导弹网格",
    ("TMissileCarriageConnoisseur", "PylonSet"): "挂架集合",
    ("TMissileCarriageConnoisseur", "WeaponInfos"): "武器挂载信息",
    ("TActionDescriptorLaunchEffetOnSousMobile", "EffetToLaunch"): "要触发的动作调用（TActionCall）",
    ("TActionDescriptorLaunchEffetOnSousMobile", "SousMobile"): "挂点/载体动画名",
    ("TActionDescriptorLaunchEffetOnSousMobile", "LocalVariables"): "局部变量（TPinnableValue）",
    ("TActionDescriptorLaunchEffetOnSousMobile", "MaxDuration"): "最大时长",
    ("TSubDepiction", "IdName"): "子描述名",
    ("TSubDepiction", "Anchor"): "锚点",
    ("TMissileCarriageSubDepictionGenerator", "MissileCarriageConnoisseur"): "挂载描述符",
    ("TMissileCarriageSubDepictionGenerator", "Pylons"): "挂架列表",
    ("TMissileCarriageSubDepictionGenerator", "Missiles"): "导弹列表",
    ("TWeaponModelHolder", "DefaultMultiRenderTypeMaterialPack"): "多渲染材质包",
    ("TWeaponModelHolder", "GroupDepiction"): "组外观",
    ("TStrategicMapEventPopupDescriptor", "ButtonListToken"): "按钮列表哈希",
    ("TStrategicMapEventPopupDescriptor", "DescriptionToken"): "描述哈希",
    ("TStrategicMapEventPopupDescriptor", "TitleToken"): "标题哈希",
    ("TStrategicMapEventPopupDescriptor", "Texture"): "弹窗贴图",
    ("TSequencingActionHappening", "ActionDescriptor"): "动作描述符引用",
    ("TPoolElement", "Nb"): "数量",
    ("TPoolElement", "Price"): "价格",
    ("TPoolElement", "TypePriority"): "类型优先级",
    ("TPoolElement", "TransportTypePriority"): "运输类型优先级",
    ("TPoolElement", "FixedNb"): "固定数量",
    ("TPoolElement", "Required"): "必需标记",
    ("TActionCall", "Action"): "特效库名（TRAN）",
    ("TActionCall", "NamedParams"): "具名参数表",
    ("TActionCall", "LocalVariables"): "局部变量",
    ("TActionCall", "MaxDuration"): "最大时长",
    ("TActionCall", "_ShortDatabaseName"): "内部短名",
    ("TGfxDescriptorAnimation", "FastAccesKey"): "快速访问键",
    ("TGfxDescriptorAnimation", "Mask"): "掩码",
    ("TGfxDescriptorAnimation", "UsefulnessMask"): "用途掩码",
    ("TGfxDescriptorAnimation", "PlayInLoop"): "循环播放",
    ("TGfxDescriptorAnimation", "ForceDuree"): "强制时长",
    # ------------------------------------------- generic fallbacks (all classes)
    ("*", "_ShortDatabaseName"): "内部短名（Descriptor_ 前缀）",
    ("*", "DescriptorId"): "内部唯一键",
    ("*", "ClassNameForDebug"): "调试名",
    ("*", "MotherCountry"): "国家",
    ("*", "Modules"): "模块列表",
    ("*", "UnitMovingType"): "移动方式（见单位表）",
    ("*", "Category"): "遗留字段（社区手册：无规律）",
    ("*", "Factory"): "军械库页签",
    ("*", "ShowInMenu"): "是否显示于菜单",
    ("*", "UnitTypeTokens"): "特化可用性标签",
    # ------------------------------------------------- movement / damage batch
    ("TMouvementHandlerLandVehicleDescriptor", "CriticalEffectModule"): "暴击效果模块",
    ("TMouvementHandlerLandVehicleDescriptor", "MaxAcceleration"): "最大加速度",
    ("TMouvementHandlerLandVehicleDescriptor", "MaxDeceleration"): "最大减速度",
    ("TMouvementHandlerLandVehicleDescriptor", "Maxspeed"): "最大速度（km/h）",
    ("TMouvementHandlerLandVehicleDescriptor", "TempsDemiTour"): "半转时间（秒）",
    ("TMouvementHandlerLandVehicleDescriptor", "SpeedBonusOnRoad"): "公路速度加成",
    ("TMouvementHandlerLandVehicleDescriptor", "VehicleSubType"): "车辆子类型：1 轮式/2 步兵/3 两栖/4 舰船",
    ("TMouvementHandlerLandVehicleDescriptor", "TerrainsToIgnoreMask"): "忽略地形掩码",
    ("TMouvementHandlerHelicopterDescriptor", "CyclicManoeuvrability"): "周期变距操纵性",
    ("TMouvementHandlerHelicopterDescriptor", "GFactorLimit"): "G 值限制",
    ("TMouvementHandlerHelicopterDescriptor", "LateralSpeed"): "侧向速度",
    ("TMouvementHandlerHelicopterDescriptor", "Mass"): "质量",
    ("TMouvementHandlerHelicopterDescriptor", "MaxInclination"): "最大倾角",
    ("TMouvementHandlerHelicopterDescriptor", "MaxAcceleration"): "最大加速度",
    ("TMouvementHandlerHelicopterDescriptor", "MaxDeceleration"): "最大减速度",
    ("TMouvementHandlerHelicopterDescriptor", "CriticalEffectModule"): "暴击效果模块",
    ("TMouvementHandlerAirplaneDescriptor", "BackLandingGearMeshNodeName"): "后起落架网格节点",
    ("TMouvementHandlerAirplaneDescriptor", "FrontLandingGearMeshNodeName"): "前起落架网格节点",
    ("TMouvementHandlerAirplaneDescriptor", "FlyingAltitude"): "飞行高度",
    ("TMouvementHandlerAirplaneDescriptor", "GunMuzzleSpeed"): "炮口速度",
    ("TMouvementHandlerAirplaneDescriptor", "LandingGearOutPhysicalPropertyName"): "起落架放下物理属性",
    ("TMouvementHandlerAirplaneDescriptor", "LandingGearSubDepictionName"): "起落架子外观",
    ("TMouvementHandlerAirplaneDescriptor", "Maxspeed"): "最大速度",
    ("TMouvementHandlerAirplaneDescriptor", "CriticalEffectModule"): "暴击效果模块",
    ("TMouvementHandler_GuidedMissileDescriptor", "AngleMaxForRandomMouvUncontrollable"): "失控随机运动最大角",
    ("TMouvementHandler_GuidedMissileDescriptor", "AutoGyr"): "自动陀螺",
    ("TMouvementHandler_GuidedMissileDescriptor", "ChaosSpeed"): "失控速度",
    ("TMouvementHandler_GuidedMissileDescriptor", "MaxAcceleration"): "最大加速度",
    ("TMouvementHandler_GuidedMissileDescriptor", "FxPropulsionOnToken"): "推进开启特效力",
    ("TMouvementHandler_GuidedMissileDescriptor", "FxPropulsionOffToken"): "推进关闭特效力",
    ("TModernWarfareDamageModuleDescriptor", "Experience"): "经验（固定字符串）",
    ("TModernWarfareDamageModuleDescriptor", "MaxDamages"): "生命值",
    ("TModernWarfareDamageModuleDescriptor", "MaxHPForHUD"): "HUD 血量格数",
    ("TModernWarfareDamageModuleDescriptor", "AutoOrientation"): "自动朝向目标（正面装甲）",
    ("TModernWarfareDamageModuleDescriptor", "Transporter"): "运输工具标记",
    ("TModernWarfareDamageModuleDescriptor", "IsTargetableAsBoat"): "可被反舰武器锁定",
    ("TModernWarfareCommonDamageDescriptor", "BlindageProperties"): "护甲属性引用",
    ("TModernWarfareCommonDamageDescriptor", "PaliersPhysicalDamages"): "物理伤害阶段阈值",
    ("TModernWarfareCommonDamageDescriptor", "PaliersSuppressDamages"): "压制伤害阶段阈值",
    ("TModernWarfareCommonDamageDescriptor", "PhysicalDamagesEffects"): "物理伤害效果表",
    ("TModernWarfareCommonDamageDescriptor", "SuppressDamagesEffects"): "压制伤害效果表",
    ("TModernWarfareCommonDamageDescriptor", "StunDamagesRegen"): "眩晕恢复速度",
    ("TModernWarfareCommonDamageDescriptor", "StunDamagesToGetStunned"): "致晕阈值",
    ("TModernWarfareCommonDamageDescriptor", "SuppressDamagesRegenRatio"): "压制恢复比率",
    ("TModernWarfareCommonDamageDescriptor", "SuppressDamagesRegenRatioOutOfRange"): "脱战压制恢复",
    ("TModernWarfareCommonDamageDescriptor", "MaxSuppressionDamages"): "压制上限",
    ("TBlindageProperties", "ArmorDescriptorFront"): "前装甲",
    ("TBlindageProperties", "ArmorDescriptorSides"): "侧装甲",
    ("TBlindageProperties", "ArmorDescriptorRear"): "后装甲",
    ("TBlindageProperties", "ArmorDescriptorTop"): "顶装甲",
    ("TCriticalEffectModuleDescriptor", "Bounds"): "触发边界",
    ("TCriticalEffectModuleDescriptor", "TerrainCriticalEffectTimer"): "地形暴击计时",
    ("TCriticalEffectModuleDescriptor", "EffectsOnFront"): "正面暴击效果",
    ("TCriticalEffectModuleDescriptor", "EffectsOnRear"): "后面暴击效果",
    ("TCriticalEffectModuleDescriptor", "EffectsOnSides"): "侧面暴击效果",
    ("TCriticalEffectModuleDescriptor", "EffectsFromTerrain"): "地形暴击效果",
    ("TModernWarfareVisibilityRollRule", "DistanceMultiplierRule"): "距离倍率规则",
    ("TModernWarfareVisibilityRollRule", "VisibilityRuleDescriptor"): "可见性规则描述符",
    ("TModernWarfareVisibilityRollRule", "TimeBetweenEachIdentifyRoll"): "识别判定间隔",
    ("TModernWarfareVisibilityRollRule", "IdentifyBaseProbability"): "识别基础概率",
    ("*", "Roll"): "触发概率/掷骰",
    ("*", "TimeOut"): "持续时间（秒）",
    ("*", "Token"): "名称哈希（.dic）",
    ("*", "Multiplier"): "倍率",
    ("*", "LossRatio"): "损失比例",
    ("*", "Damages"): "伤害量",
    ("*", "Limitation"): "限制值",
    ("*", "LimitOnMG"): "是否限制机枪",
    ("*", "IdName"): "标识名",
    ("*", "UnitStealthBonus"): "隐蔽倍率（0.1 极差 … 3 极好）",
    ("*", "InfAndCanonSpeedModifier"): "步兵/火炮速度修正",
    ("*", "InfAndCanonDispersionMultiplier"): "步兵/火炮散布倍率",
    ("*", "ArtilleryDispersionMultiplier"): "火炮散布倍率",
    ("*", "VehiculeDispersionMultiplier"): "车辆散布倍率",
    ("*", "InfDamagesMultiplier"): "步兵伤害倍率",
    ("*", "InfFiringRateMultiplier"): "步兵射速倍率",
    ("*", "VehiculeFiringRateMultiplier"): "车辆射速倍率",
    ("*", "CanonFiringRateMultiplier"): "火炮射速倍率",
    ("*", "VehiculeSpeedModifier"): "车辆速度修正",
    ("*", "VehiculeChassisRotationSpeedModifier"): "车体转向速度修正",
    ("*", "VehiculeTurretRotationSpeedModifier"): "炮塔转速修正",
    ("*", "FiringUnitRatio"): "开火单位比例",
    ("*", "Dispersion"): "散布",
    ("*", "DispersionMax"): "最大散布",
    ("*", "DeltaDistance"): "距离差",
    ("*", "DropingDistance"): "投送距离",
    ("*", "DropingSpeed"): "投送速度",
    ("*", "FallingSpeed"): "下落速度",
    ("*", "FadeInTime"): "淡入时间",
}


def type_name(code):
    """Readable type name; 0x1A is the engine's own descriptor-id hash."""
    if code == 0x1A:
        return "DescriptorId(u64)"
    return ndf.TYPE_NAMES.get(code, "0x%X" % code)


def value_desc(m, val, dic):
    t = type_name(val.type)
    v = val.value
    if val.type == ndf.T_OBJECTREF:
        d = m.by_id.get(v[0])
        return "-> %s" % (m.cls(d) if d is not None else "#%d" % v[0])
    if val.type == ndf.T_TRANSTABLE:
        s = m.n.trans[v] if 0 <= v < len(m.n.trans) else "?"
        return "TRAN %s" % s
    if val.type == ndf.T_LOCALISATIONHASH:
        return dic.get(v, "hash %d" % v)
    if val.type in (ndf.T_LIST, ndf.T_MAPLIST):
        n = len(val.items or [])
        if val.type == ndf.T_MAPLIST:
            return "MapList[%d]" % n if n > 6 else "Map[%d]" % n
        return "List[%d]" % n
    if t == "Bool":
        return str(v)
    return str(v)[:40]


def collect(m, dic):
    name_by_id = {i: c for i, c in enumerate(m.n.classes)}
    props_by_class = collections.defaultdict(list)
    for p in m.n.properties:
        props_by_class[name_by_id.get(p.class_id, "?")].append(p)
    objs_by_class = collections.defaultdict(list)
    for o in m.n.objects:
        objs_by_class[m.cls(o)].append(o)

    out = {}
    for cls, props in props_by_class.items():
        objs = objs_by_class.get(cls, [])
        rows = []
        for p in props:
            used = 0
            samples = []
            seen = set()
            types = collections.Counter()
            for o in objs:
                for pid, val in o.props:
                    if pid != p.id:
                        continue
                    used += 1
                    types[type_name(val.type)] += 1
                    if len(samples) < 3:
                        d = value_desc(m, val, dic)
                        if d not in seen:
                            seen.add(d)
                            samples.append(d)
            curated = (MEANINGS.get((cls, p.name))
                       or MEANINGS.get((cls, "_" + p.name))
                       or MEANINGS.get(("*", p.name)))
            auto_text, auto_conf, auto_unknown = meaning_auto.gloss(p.name)
            rows.append({
                "prop": p.name,
                "type": "/".join(t for t, _ in types.most_common(2)) or "?",
                "used": used,
                "total": len(objs),
                "fill": round(used / len(objs), 3) if objs else 0.0,
                "samples": samples,
                "meaning": curated or auto_text,
                "meaning_source": "curated" if curated else "auto-" + auto_conf,
                "unknown_tokens": auto_unknown,
            })
        rows.sort(key=lambda r: (-r["fill"], r["prop"].lower()))
        out[cls] = {"objects": len(objs), "props": rows}
    return out


def render_md(ref, m):
    total = sum(len(d["props"]) for d in ref.values())
    tiers = collections.Counter()
    for d in ref.values():
        for r in d["props"]:
            tiers[r.get("meaning_source", "auto-partial")] += 1
    curated = tiers.get("curated", 0)
    auto_full = tiers.get("auto-full", 0)
    auto_exact = tiers.get("auto-exact", 0)
    auto_part = tiers.get("auto-partial", 0)
    L = ["# 单位/模块参数表（自动生成）\n",
         "> 由 `python core\\schema_reference.py` 生成，勿手改。\n",
         "> 数据库：%d 类 / %d 属性 / %d 对象；使用率 = 带该属性的实例数 ÷ 该类实例数。\n" % (
             len(m.n.classes), len(m.n.properties), len(m.n.objects)),
         "> **含义口径**（%d 个属性全有说明）：" % total,
         "> 无标记 = 人工确认（%d 条）；" % curated,
         "> `（直译）` = 按属性名逐词直译、用途待验证（%d 条）；" % (auto_full + auto_exact),
         "> `（直译，含未确认词：…）` = 仍有词无法翻译，原词保留（%d 条）。\n" % auto_part]
    focus = ["TUniteAuSolDescriptor", "TModuleSelector", "TTypeUnitModuleDescriptor",
             "TApparenceModelModuleDescriptor", "TGroupeCombatModuleDescriptor",
             "TWeaponManagerModuleDescriptor", "TAmmunition",
             "TModernWarfareDamageModuleDescriptor", "TTransportableModuleDescriptor",
             "TTransporterModuleDescriptor", "TDeckRulesModifier",
             "TShowRoomDeckRuleManager", "TDeckConstraints"]
    L += ["\n## 重点类速查\n", "| 类 | 实例数 | 声明属性数 |", "|---|---|---|"]
    for cls in focus:
        if cls in ref:
            L.append("| `%s` | %d | %d |" % (cls, ref[cls]["objects"], len(ref[cls]["props"])))
    for cls in focus:
        if cls not in ref:
            continue
        L += ["\n## `%s`（%d 个实例，%d 个属性）\n" % (
            cls, ref[cls]["objects"], len(ref[cls]["props"])),
            "| 属性 | 类型 | 使用率 | 样例 | 含义 |", "|---|---|---|---|---|"]
        for r in ref[cls]["props"]:
            L.append("| `%s` | %s | %d/%d | %s | %s |" % (
                r["prop"], r["type"], r["used"], r["total"],
                "; ".join(r["samples"]) if r["samples"] else "-",
                r["meaning"] or "-"))
    L += ["\n## 其余类\n", "| 类 | 实例数 | 属性数 | 主要属性 |", "|---|---|---|---|"]
    others = sorted((c for c in ref if c not in focus), key=lambda c: -ref[c]["objects"])
    for cls in others:
        rows = ref[cls]["props"][:6]
        L.append("| `%s` | %d | %d | %s |" % (
            cls, ref[cls]["objects"], len(ref[cls]["props"]),
            ", ".join(r["prop"] for r in rows)))
    L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=DEFAULT_DB)
    ap.add_argument("--class", dest="cls", default=None)
    ap.add_argument("--json", default=OUT_JSON)
    ap.add_argument("--md", default=OUT_MD)
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    m = E.Model(args.db)
    dic = {}
    try:
        import game_data
        import schema_audit as A
        dic, _ = A.load_dic_index(game_data.GameData(), "us")
    except Exception:
        pass

    ref = collect(m, dic)
    if args.cls:
        if args.cls not in ref:
            raise SystemExit("class not found: %s" % args.cls)
        data = ref[args.cls]
        print("%s: %d objects, %d props" % (args.cls, data["objects"], len(data["props"])))
        print("%-42s %-14s %8s  %s" % ("property", "type", "fill", "meaning"))
        for r in data["props"]:
            print("%-42s %-14s %3d/%-3d  %s" % (
                r["prop"], r["type"], r["used"], r["total"], r["meaning"] or ""))
        return 0

    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    json.dump(ref, open(args.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(sorted(m.n.classes), open(OUT_CLASSES, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    os.makedirs(os.path.dirname(args.md), exist_ok=True)
    open(args.md, "w", encoding="utf-8").write(render_md(ref, m))
    if not args.quiet:
        print("classes: %d  props: %d  objects: %d" % (
            len(ref), m.n.properties.__len__(), len(m.n.objects)))
        print("wrote %s and %s" % (args.json, args.md))


if __name__ == "__main__":
    sys.exit(main())
