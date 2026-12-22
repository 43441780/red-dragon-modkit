# TModuleSelector · 模块选择器表（深度档案）

> 状态 **needs_test**（结构确定；运行时语义待实验） · 置信度 结构=确定 / 运行时=推测  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TModuleSelector.json](../../../data/modules/deep/TModuleSelector.json) · 作者 deep-moduleselector · 2026-12-21

## 1. 一句话 & 为什么存在

**它是 `unit.Modules[槽名]` 的「统一包装器」：** 引擎真正要的是一条模块描述符；原版把大部分槽写成

```text
unit.Modules["WeaponManager"]
  → TModuleSelector #28612
       ControllerName = "WeaponManagerController"     ← 交给哪个 controller
       Selection      = [ TModuleSelectorFilter #34410 ]
       Default        → TWeaponManagerModuleDescriptor #41579   ← 真正的模块
```

三件套各管一件事：

| 部分 | 作用 |
|---|---|
| `ControllerName` | 分派键：引擎按它把 selector 交给对应 controller；必须与 Default / 覆盖描述符里的同名串一致 |
| `Selection` | 0…n 个 `TModuleSelectorFilter`：`Condition`（必填）+ 可选 `Descriptor`；按运行时参数分支 |
| `Default` | 默认模块描述符；10,912/10,918 有，**只有 6 个没有**（1 个 GhostManager + 5 个 Cadavre） |

全库 **10,918 个 selector 全部被引用**（61,797 条 Modules 槽链接：45,138 来自 `TUniteAuSolDescriptor`，16,659 来自 `TUniteDescriptor`），没有孤立件；**不应原地修改共享 selector**。  
`Modules` 的值 *不一定* 是 selector：原版另有 **16,450 条直挂模块描述符**（Flags、LinkTeam、Debug、UnitListCompany、大多数 ApparenceModel、Transportable、部分 Position/TypeUnit…）。T-34 的 25 条 = **20 selector + 5 直挂**。

```text
unit.Modules["槽名"] ──→ TModuleSelector ─┬─ ControllerName（分派键）
                                          ├─ Selection[] → TModuleSelectorFilter ─┬─ Condition（必填，引用 TModuleSelectorCondition_*）
                                          │                                        └─ Descriptor（可选，命中时覆盖 Default）
                                          └─ Default → 模块描述符（10912/10918 有）
```

## 2. 五个声明属性（全表）

| 属性 | 声明类型 | 填充 | 含义 / 实测 |
|---|---|---|---|
| **`ControllerName`** | TableString | 10,918 / 10,918 | 33 种控制器名。它和 `unit.Modules` 的 key 不是同一个东西：`CriticModule`↔`CriticalEffectController`、`IAStratModule`↔`IAStratController`、`TargetCoordinatorModule`↔`TargetCoordinatorController`、`MouvementHandler`（原版拼写）↔`MouvementHandlerController`、`Supply`↔`ModernWarfareSupplyController`。 |
| **`Selection`** | List\<ObjectRef → TModuleSelectorFilter\> | 10,918 / 10,918 | 1 项 8,714 个、2 项 2,204 个（**全部且仅是 TypeUnit**）；0 项 / 3+ 项 0 个。共 13,122 条链接 → 2,248 个 filter。 |
| **`Default`** | ObjectRef → 模块描述符 | 10,912 / 10,918 | 33 个目标类。TypeUnit 2,227、CompanyUnit 2,227、Label 2,195、WeaponManager 2,008、MouvementHandler 559（Land 211 / Heli 69 / Airplane 279）…… 缺 6 个见 §3。 |
| `InitStage` | UInt16 | 78 / 10,918 | **全为 IAStratController、值恒 2**；对应 `TIAStratModuleDescriptor` 的 InitStage 也是 2。TFire/TSmoke 描述符上也有 InitStage=1，但那是直挂模块字段。T-34 的 #21184 就是 78 个之一。 |
| `_ShortDatabaseName` | TableString | 5 / 10,918 | 仅 5 个 **HaloController** selector：`HaloModuleDescriptor`(#20871)、`InfantryHaloModuleDescriptor`(#20998)、`HeliHaloModuleDescriptor`(#30800)、`PlaneHaloModuleDescriptor`(#32302)、`BuildingHaloModuleDescriptor`(#34314)。纯名字，不是引用。 |

> 33 种 ControllerName 的 selector 数（按对象数，不是引用次数）：TypeUnit 2,227；CompanyUnit 2,227；Label 2,195；WeaponManager 2,008；MouvementHandler 559；MissileCarriage 489；GroupeCombat 372；Fuel 281；Damage 209；ScannerConfiguration 98；IAStrat 78；Scanner 26；Position 24；ModernWarfareOrderable 24；MainApparence 23；Visibility 20；ModernWarfareSupply 18；CriticalEffect 9；Halo 5；Cadavre 5；StateEngine 4；Transporter 3；Experience 2；CommandManager 2；TransporterCompany 2；其余 8 个各 1（TargetCoordinator、Inflammable、GhostManager、Selection、Capturable、AttacheAeroport、TargetManager、GroupableUnit）。

**ControllerName → Default 目标类**

- 除下面 3 个 controller 外，其余 30 个各对应唯一的 Default 类：`TTypeUnitModuleDescriptor` / `TCompanyUnitModuleDescriptor` / `TWargameLabelModuleDescriptor` / `TWeaponManagerModuleDescriptor` / `TMissileCarriageModuleDescriptor` / `TGroupeCombatModuleDescriptor` / `TFuelModuleDescriptor` / `TModernWarfareDamageModuleDescriptor` / `TScannerConfigurationDescriptor` / `TIAStratModuleDescriptor` / `TModernWarfareScannerModuleDescriptor` / `TPositionModuleDescriptor` / `TModernWarfareOrderableModuleDescriptor` / `TApparenceModelModuleDescriptor` / `TVisibilityModuleDescriptor` / `TModuleModernWarfareSupplyDescriptor` / `TCriticalEffectModuleDescriptor` / `THaloModuleDescriptor` / `TStateEngineModuleDescriptor` / `TTransporterModuleDescriptor` / `TModernWarfareExperienceModuleDescriptor` / `TCommandManagerModuleDescriptor` / `TTransporterCompanyModuleDescriptor` / `TTargetCoordinatorModuleDescriptor` / `TInflammableModuleDescriptor` / `TSelectionModuleDescriptor` / `TCapturableModuleDescriptor` / `TAttacheAeroportModuleDescriptor` / `TTargetManagerModuleDescriptor` / `TGroupableUnitModuleDescriptor`。
- **`MouvementHandlerController` 是唯一多目标类 controller**：211 个 → `TMouvementHandlerLandVehicleDescriptor`，69 个 → `TMouvementHandlerHelicopterDescriptor`，279 个 → `TMouvementHandlerAirplaneDescriptor`。
- **`GhostManagerController`、`CadavreController` 没有 Default**（1 + 5 个 selector）。

## 3. 条件机制：TModuleSelectorFilter 与 6 个 condition 对象

`TModuleSelectorFilter`（2,248 个）：`Condition` 必填（2,248/2,248），`Descriptor` 2,244/2,248。**没写 Descriptor 的 filter 全库只有 4 个共享对象**：

| filter | Condition | 被 Selection 引用 | 备注 |
|---|---|---:|---|
| `#34407` | `#47302` = ParamEquals_Integer(ParamId=11, ParamValue=1) | 4,927 | 主要给 TypeUnit 2,227、CompanyUnit 2,227、GroupeCombat 372 等 |
| `#34410` | `#47305` = OR(#47302, #47303) | 3,741 | WeaponManager 2,008、MouvementHandler 559、MissileCarriage 489… |
| `#81169` | `#94109` = OR(#102816, #47302) | 2,194 | 仅 LabelController；`#102816`=AND(#47303, `#108459`)，`#108459`=ParamEquals_Boolean(ParamId=23) |
| `#81171` | `#47303` = ParamEquals_Integer(ParamId=11, ParamValue=2) | 3 | TargetManager 1 + TransporterCompany 2 |

其余 2,244 个 filter 都带 Descriptor（2,257 条引用）：TypeUnit 2,204、ApparenceModel 23、Position 11、Cadavre 5、GhostManager 1。其中 2,239 个只被 1 个 selector 用；5 个 Position filter 各被 2–6 次共用（#34413 ×6、#34626 ×4、#34635 ×4、#34538 ×2、#43695 ×2，共 18 条）。  
**带 Descriptor 的目标只有 5 类**：`TTypeUnitModuleDescriptor` 2,204、`TApparenceModelModuleDescriptor` 23、`TPositionModuleDescriptor` 11、`TModernWarfareCadavreModuleDescriptor` 5、`TGhostManagerDescriptor` 1。

**条件词表（全库 6 个对象，全部列出）**

| condition id | 类 | 表达式 | 被 filter 直接引用 |
|---|---|---|---:|
| `#47302` | ParamEquals_Integer | ParamId=11, ParamValue=1 | 17 个 filter（共 4,956 条 selector 边） |
| `#47303` | ParamEquals_Integer | ParamId=11, ParamValue=2 | 2,229 个 filter（共 2,231 条边） |
| `#47305` | OR | A=#47302, B=#47303 | 1 个（#34410，3,741 条边） |
| `#94109` | OR | A=#102816, B=#47302 | 1 个（#81169，2,194 条边） |
| `#102816` | AND | A=#47303, B=#108459 | 0 个（只被 #94109 引用） |
| `#108459` | ParamEquals_Boolean | ParamId=23（类上没有 ParamValue 字段） | 0 个（只被 #102816 引用） |

这 6 个对象就是整张条件词表；**没有升级 / 等级 / UpgradeRequire 条件**（`UpgradeRequire` 是 `TUniteAuSolDescriptor` 上的另一条升级链，与 `Selection` 无关）。  
但 EXE RTTI 里还列着未在 NDF 使用的条件类（`_NOT`、`_FlagMatch`、`ParamEquals_Float/String/WString` 等，见 `archive/shelved/reverse_engineering/re_rtti.txt:7316-7326`）——引擎能力比数据词表大，但无原版样本，不能假设可新建。

### 读法（哪些是确定的、哪些不是）

1. **带 Descriptor 的 filter 命中后覆盖 Default —— 强证据、但未实机。** 2,204 个 TypeUnit 的 P11=2 描述符是「瘦身件」（无 Filters / GenerateName / UnitInfoJaugeType），它**只**被对应的 filter.Descriptor 引用（无其它入边）；Default 则是完整主件。T-34 Position 的 P11=1 覆盖 #47498 也只被 filter 引用。若 Descriptor 不覆盖 Default，这些描述符就全部是死数据。 
2. **未命中时是否仍用 Default、命中无 Descriptor 时是否落回 Default —— 静态数据不能判定。** 6 个无 Default 的 selector 证明「只在条件命中时存在」是真实形态；但同样存在 T-34 Position 这种只有一个 P11=1 filter 的 selector（若「未命中=模块消失」，T-34 另一场景就没有 Position）。需要 TS2。
3. **空 Selection 是否 = 无条件生效 —— 未实测。** 原版 10,918 个全是非空；FPV 脚本曾把克隆 selector 的 `Selection=[]`（注释称 CreateSpawnedUnit 是 ParamId 11=1 的 spawned-object 上下文），属于经验级、非受控证据。
4. **多 filter 同时命中的优先级未知。** 原版唯一 2 项都是 TypeUnit，两项条件互斥（11=1 / 11=2），没有重叠样本。

### ParamId=11 的 1/2 是什么？（重点，未钉死）

- 这是运行时整型参数，**NDF 里没有任何名字/枚举可读**。全库只有 11 这个 ParamId 的整型比较与 2 种值 1/2（另 1 个 Boolean 23）。 
- 数据里的关联是矛盾/多面的：  
  - P11=2：TypeUnit 走**瘦身件**；23 个 FOB Apparence 换另一个 `TGfxDescriptorModifyLevelBuild`（去掉 `LevelBuildStateGeoDatabaseModification`）；GhostManager **只在这时有**。  
  - P11=1：11 个 Position filter / 24 条链的覆盖**去掉** `InGeoDb=True`、`AddToHexagonMap=True`、`CameraFollower`（6 条还去 `MustUpdateZoneIndice`）；Cadavre **只在这时有**。  
- 外部线索互相不能定论：FPV `build_data.py:225-232` 注释称 `CreateSpawnedUnit` 的 spawned-object 上下文为 **1**；rd_mod 的 WEAPON_TARGET_SYSTEM.md 明说「本轮未最终解释 ParamId11 的各阶段含义」；旧笔记猜过「升级等级」但没有条件支持。  
- **结论：是「场景/上下文」开关（不是升级等级）这点有旁证，但 1 与 2 谁是军械库、谁是战场（抑或别的上下文）不能从现有数据确认。** 用 TS1/TS2 判定，勿写死。

### 无 Default 的 6 个特例（全库仅此 6 个）

| selector | ControllerName | filter → Condition → Descriptor | 覆盖单位数 |
|---|---|---|---:|
| `#20877` | GhostManagerController | `#34428` → P11=2 → `#47334` TGhostManagerDescriptor | 2,227 |
| `#20878` | CadavreController | `#34429` → P11=1 → `#47335` TModernWarfareCadavreModuleDescriptor（车，3000s，KillAsVehicule） | 1,291 |
| `#21003` | CadavreController | `#34549` → P11=1 → `#47439`（步兵，10s，KillAsInfanterie） | 372 |
| `#30806` | CadavreController | `#43706` → P11=1 → `#55624`（直升机，3000s，KillAsHelico） | 262 |
| `#32308` | CadavreController | `#45205` → P11=1 → `#56846`（固定翼，3000s，KillAsAirplane） | 279 |
| `#34315` | CadavreController | `#47211` → P11=1 → `#58911`（建筑，6s，KillAsBatiment） | 23 |

T-34 用的是 #20877（Ghost，P11=2）与 #20878（Cadavre，P11=1），所以**同一单位二者互斥**（若 1/2 为互斥上下文）。这 6 个 selector 的 Default 缺失是原版正常态；`check` 的「Unset」警告别去补 Default。

## 4. T-34 的 20 个 selector（全表）+ 5 个直挂

`Unit_T34_85M #19914`，25 条 Modules。入边数 = 有多少条模块槽引用该 selector。

| # | 槽 key | selector | ControllerName | Default → 类 | Selection（filter/条件/覆盖） | 入边 |
|---:|---|---|---|---|---|---:|
| 1 | TypeUnit | #28609 | TypeUnitController | #41576 TTypeUnitModuleDescriptor | #34407(P11=1 无 desc)；#41575(P11=2→#53656 瘦身 TTypeUnitModuleDescriptor) | 1 |
| 3 | CriticModule | #20888 | CriticalEffectController | #34437 TCriticalEffectModuleDescriptor | #34410（OR 1,2，无 desc） | 774 |
| 4 | TargetCoordinatorModule | #20861 | TargetCoordinatorController | #34412 TTargetCoordinatorModuleDescriptor | #34410 | 2,227 |
| 5 | Position | #21125 | PositionController | #34664 TPositionModuleDescriptor | #34635(P11=1→#47498 TPositionModuleDescriptor) | 228 |
| 6 | Inflammable | #20863 | InflammableController | #34415 TInflammableModuleDescriptor | #34410 | 2,227 |
| 8 | Experience | #20865 | ExperienceController | #34416 TModernWarfareExperienceModuleDescriptor | #34407 | 2,131 |
| 9 | CompanyUnit | #28610 | CompanyUnitController | #41577 TCompanyUnitModuleDescriptor | #34407 | 1 |
| 10 | Visibility | #20867 | VisibilityController | #34418 TVisibilityModuleDescriptor | #34410 | 1,631 |
| 12 | WeaponManager | #28612 | WeaponManagerController | #41579 TWeaponManagerModuleDescriptor | #34410 | 1 |
| 13 | Damage | #21116 | DamageController | #34656 TModernWarfareDamageModuleDescriptor | #34410 | 28 |
| 14 | Halo | #20871 | HaloController | #34422 THaloModuleDescriptor | #34410；`_ShortDatabaseName`=HaloModuleDescriptor | 1,291 |
| 15 | MouvementHandler | #22640 | MouvementHandlerController | #36088 TMouvementHandlerLandVehicleDescriptor | #34410 | 83 |
| 16 | Fuel | #28607 | FuelController | #41574 TFuelModuleDescriptor | #34410 | 5 |
| 17 | ScannerConfiguration | #22899 | ScannerConfigurationController | #36337 TScannerConfigurationDescriptor | #34407 | 24 |
| 18 | Scanner | #20875 | ScannerController | #34426 TModernWarfareScannerModuleDescriptor | #34410 | 232 |
| 20 | GhostManager | #20877 | GhostManagerController | **无 Default** | #34428(P11=2→#47334 TGhostManagerDescriptor) | 2,227 |
| 21 | Cadavre | #20878 | CadavreController | **无 Default** | #34429(P11=1→#47335 TModernWarfareCadavreModuleDescriptor) | 1,291 |
| 22 | IAStratModule | #21184 | IAStratController | #34723 TIAStratModuleDescriptor | #34410；**InitStage=2** | 52 |
| 23 | StateEngine | #20880 | StateEngineController | #34431 TStateEngineModuleDescriptor | #34410 | 1,948 |
| 25 | Selection | #20882 | SelectionController | #34432 TSelectionModuleDescriptor | #34407 | 4,454 |

**只有 #28609、#28610、#28612 是 T-34 私有**（入边各 1）；其余 17 个全被其他单位/公司共享。**这 3 个可改，其余 17 个改前必须克隆。**（但即使私有，若想在克隆单位中保留独立副本，最好也克隆 selector；否则原 T-34 会跟着变。）

**5 条直挂（不在 20 个 selector 里）**

| # | 槽 key | 对象 | 类 |
|---:|---|---|---|
| 2 | Flags | #20917 | TFlagsModuleDescriptor |
| 7 | LinkTeam | #20864 | TLinkTeamModuleDescriptor |
| 11 | ApparenceModel | #28611 | TApparenceModelModuleDescriptor |
| 19 | Transportable | #21209 | TTransportableModuleDescriptor |
| 24 | Debug | #20881 | TDebugModuleDescriptor |

T-34 的两个条件覆盖细节：

- **TypeUnit**：#41576（Default）有 `Filters`（4 轴）、`GenerateName=True`、`UnitInfoJaugeType=2`、`TypeUnitValue=4`、`TypeUnitHintToken=935153265904`；#53656（P11=2 的 Descriptor）只有 `ControllerName`、`TypeUnitValue`、`TypeUnitHintToken`、`NameInMenuToken`、`MotherCountry`。两个描述符的入边都各只有 1 条（selector.Default / filter.Descriptor）。
- **Position**：#34664（Default）有 `InGeoDb=True`、`AddToHexagonMap=True`、`CameraFollower→#47514`；#47498（P11=1 覆盖）缺这 3 项，但 `ClampInWorld=True`、`GfxDescriptorPorteur→#18536`、`Radius=780.0`、`PorteurMustBeVisible=True`、`RelativeScanningPosition=(0,0,520)`、`ControllerName=PositionController`。全库 24 条 P11=1 Position 覆盖链都缺 InGeoDb / AddToHexagonMap / CameraFollower。

## 5. 引用关系（全库）

**出边（selector →）**

- `Selection` → `TModuleSelectorFilter`：13,122 条 → 2,248 个不同对象（**全部被引用**）
- `Default` → 模块描述符：10,912 条 → 33 个类
- `Selection[].Descriptor`（经 filter）→ 模块描述符：2,257 条 → 5 个类（其中 TypeUnit 2,204 / Apparence 23 / Position 11 / Cadavre 5 / GhostManager 1）

**入边（→ selector）** —— 全对象引用递归扫描只有这两个来源，**没有其它属性引用 TModuleSelector**：

| 来源 | 条数 |
|---|---:|
| `TUniteAuSolDescriptor.Modules` | 45,138（2,204 个单位，每单位 19–22 个 selector，平均 20.48） |
| `TUniteDescriptor.Modules` | 16,659（2,641 个对象，含 2,227 个公司，每对象 0–18 个，平均 6.31） |
| **合计** | **61,797**（10,918 / 10,918 个 selector 至少 1 条入边；最大 4,454 = #20882；最小 1） |

**共享 Top（入边）**：#20882 Selection 4,454；#20861 TargetCoordinator 2,227；#20863 Inflammable 2,227；#20877 GhostManager 2,227；#58984 GroupableUnit 2,227；#58981 TargetManager 2,204；#20865 Experience 2,131；#20880 StateEngine 1,948；#58982 StateEngine 1,948；#20867 Visibility 1,631；#20871 Halo 1,291；#20878 Cadavre 1,291；#58983 ModernWarfareOrderable 875；#20888 CriticalEffect 774；#20896 Scanner 630；#20925 Scanner 536。

**直挂 vs selector**：全库 61,797 条 selector 链接 vs 16,450 条直挂描述符（16,450 条来自 2,204 地面 + 2,641 TUniteDescriptor 的 Modules 值）。直挂最多：TLinkTeamModuleDescriptor 2,609、TFlagsModuleDescriptor 2,592、TDebugModuleDescriptor 2,227、TUnitListCompanyModuleDescriptor 2,227、TApparenceModelModuleDescriptor 2,216、TTransportableModuleDescriptor 1,627、TPositionModuleDescriptor 411、TTypeUnitModuleDescriptor 385（26 个不同对象）……  
→ **同一种 controller 可以有时 selector、有时直挂**（例如 Position 2,204 selector + 385 直挂；ApparenceModel 23 selector（FOB）+ 2,192 直挂）。所以「直挂」是原版合法形态，不是错误；但 T-34 的 20 个封装槽沿用了 selector 形态。

## 6. 可视化拼装：换模块 / 加模块 / 条件分支

### 6.1 换模块（改已有槽的行为）

1. 先**克隆 selector**（如 `#28612`），再**克隆它的 Default 描述符**（`#41579`）——`Project.clone_module` 只浅拷 JSON，Default 还共享。
2. 若 `Selection` 中有带 Descriptor 的 filter（T-34：TypeUnit #41575→#53656、Position #34635→#47498、GhostManager #34428→#47334、Cadavre #34429→#47335），**克隆这些 filter 与目标描述符**并重指；否则旧分支会在另一上下文把旧描述符选回来。只改 Default 不够。
3. 改 selector 的 `Default` 指向新克隆（或改新描述符的字段）；核对 selector.ControllerName == 描述符.ControllerName；把 `unit.Modules["WeaponManager"]` 从旧 selector 改为克隆 selector。
4. T-34 的 #20882 Selection、#20861 TargetCoordinator、#20863 Inflammable、#20865 Experience、#20867 Visibility、#20871 Halo、#20875 Scanner、#20880 StateEngine、#20888 CriticalEffect、#21116 Damage、#21125 Position、#21184 IAStrat、#22640 MouvementHandler、#22899 ScannerConfiguration、#28607 Fuel、#20877 GhostManager、#20878 Cadavre 都是共享的（17/20）；必须克隆后再改。

### 6.2 加模块 / 「添加模块」要不要写 selector？

- **NDF 侧**：`Modules` 是 `MapList<TableString → ObjectRef>`。值可以是 `TModuleSelector`，也可以**直接**是模块描述符。原版直挂例子很多（16,450 条）。所以“必须写 selector”不是 schema。  
- **但 T-34 风格的 20 个槽都写 selector**；要新增同类槽（如加一个自定义 WeaponManager / Position / Halo / 其它）应照原版：建一个 `TModuleSelector`，`ControllerName` 与描述符一致，`Default` 指该描述符，`Selection` 填该项原版条件的克隆 filter（或空——空语义未实测）；然后 `unit.Modules["槽名"]` 指向它。至少保留 selector 这一层，避免绕过原版的条件结构（J-20 旧脚本直接塞 `TMissileCarriageModuleDescriptor` 绕过 `Selection`，见 `tank_model_creation.md:168`、`2026-12-08-model-refinement.md:65`）。
- **当前 /unit 的「添加模块」实现**（`core/assemble_model.py:275-297`）：`add_unit_module` 克隆项目模板描述符后，只追加
  `{controller, default:{$ref:mid}, selection:[]}` 的**扁平 link**；`project.json` 里 **0 个 TModuleSelector 类对象**（206 个 modules 全为描述符/filter 等）。当前 project 只是可编辑设计副本，**没有 NDF 导出路径**。  
  → 现在点「＋ 添加模块」不会替你写 selector，也不会把它包进 selector；如果未来导出 NDF，需要按原版重建 `TModuleSelector`（或按直挂惯例），并先用 TS3 验证。要加**条件分支**，得给 link 的 `selection` 接上 `TModuleSelectorFilter`（并且导出时保留它），否则只会得到无条件默认模块。
- **槽名规则**：用原版精确 key（`TypeUnit`、`WeaponManager`、`CriticModule`、`MouvementHandler`、`IAStratModule`、`Selection`……），不要从 ControllerName 反推；`ModulesToSteal`（Cadavre）也按这些原文字符串引用模块。新发明一个从未存在的槽名是否会被引擎识别，原版无样本，需实验。

### 6.3 条件分支怎么搭

- 复用只读的 6 个 condition 对象；要改条件/描述符，**克隆 `TModuleSelectorFilter`**（`#34407/#34410/#81169/#81171` 与 6 个 condition 一律不要原地改）。 
- 原版两条套路：
  - **有 Default**：`Default`→主件；某个 filter 命中且带 Descriptor→覆盖成变体（TypeUnit：P11=1 的 #34407 无 desc → 落 Default 完整件；P11=2 的 #41575→#53656 瘦身件）。 
  - **无 Default**：只靠带 Descriptor 的 filter 在特定上下文存在（GhostManager、Cadavre）。
- 想“永远生效”：常见做法是 `Selection` 引用 `#47305`（OR 1|2）的共享 filter（不需要条件时甚至可考虑空表——但空表没有原版样本，需 TS2）。 
- 克隆 selector 之后，`Selection` 里的 filter 若仍是共享对象，改它会全局改；要改就克隆 filter。 
- 把 `Selection` 与 `Default` 视作一个整体：换 TypeUnit/Position/Apparence/Ghost/Cadavre 时尤其要同时看 `Descriptor` 覆盖；否则“换了 Default 但某场景没变”。

## 7. 坑 / 共享清单（务必先看）

1. **所有 selector 都被引用**（10,918/10,918）；T-34 20 个里 17 个共享；最大共享 #20882 被 4,454 条槽引用。原处改任何字段前先克隆。
2. **Default 与 Selection 不是“二选一”**：带 Descriptor 的 filter 会覆盖 Default（2,244 个 filter）；只改 Default 可能不够。 
3. **6 个无 Default 的 selector 不要补 Default**（GhostManager #20877 + Cadavre #20878/#21003/#30806/#32308/#34315）；它们只靠条件严格存在，`check` 的 Unset 警告是原版正常。
4. **4 个公共无 Descriptor filter + 6 个 condition 只读**：#34407 (4,927)、#34410 (3,741)、#81169 (2,194)、#81171 (3)；#47302/#47303/#47305/#94109/#102816/#108459。 
5. **Selection 语义未实机**：(a) 未命中是否仍用 Default？(b) 命中无 Descriptor 是否落回 Default？(c) 空 Selection 是否无条件？(d) 多 filter 命中谁赢？都要实验（TS2），不要写成已证实。
6. **槽名 ≠ ControllerName**，精确槽名见 §4；别把 `CriticModule` 写成 `CriticalEffectModule`、`IAStratModule` 写成 `IAStrat`、`MouvementHandler` 拼成 `MovementHandler`。
7. **ControllerName / 描述符 ControllerName 要一致**；`MouvementHandlerController` 有 3 个目标类。 
8. **InitStage 只有 IAStrat selector 上=2**，且 descriptor 上也=2；TFire/TSmoke 的 InitStage=1 是直挂描述符属性。 
9. **_ShortDatabaseName** 只有 5 个 Halo selector 有；纯标识，别与描述符的 `_ShortDatabaseName` 混淆。 
10. **原版 NDF 有大量直挂**（16,450 条），别把“所有模块都必须 selector”当 schema；但封装槽用 selector 是 T-34 惯例，直挂是否等价需要 TS3。 
11. **ParamId=11 的 1/2 没钉死**：数据倾向有场景含义，但 1、2 谁是军械库/战场互相矛盾；FPV 注释说 spawned-object context=1，仅属旁证。 
12. **RTTI 中未使用的条件类**（_NOT/_FlagMatch/ParamEquals_Float/String/WString）不可假定能在 NDF 加载。

## 8. 关键计数（复核口径）

| 项 | 值 |
|---|---:|
| TModuleSelector 对象 | **10,918**（全部被引用） |
| TModuleSelectorFilter 对象 | **2,248**（全部被引用） |
| condition 对象 | **6**（2 个 ParamEquals_Integer、1 个 ParamEquals_Boolean、2 个 OR、1 个 AND） |
| Modules 入边 | **61,797**（TUniteAuSolDescriptor 45,138 + TUniteDescriptor 16,659） |
| Selection 长度 | 1 项 8,714；2 项 2,204；0 项 0 |
| Selection 边 | **13,122** → 2,248 filter |
| 有 Default | **10,912** / 10,918（缺 6） |
| 无 Descriptor 的 filter | **4** 个共享对象（10,865 条引用） |
| 带 Descriptor 的 filter | **2,244** 个 / 2,257 条引用；5 个目标类 |
| Default 目标类 / 总被引描述符类 | 33 / 35 |
| ControllerName 种数 | **33**；仅 MouvementHandler → 3 类；Ghost/Cadavre → 0 类 |
| InitStage | 78 个，全 IAStrat，值=2 |
| _ShortDatabaseName | 5 个（全 Halo） |
| T-34 selector / 直挂 | 20 / 5；私有 selector 3 个（#28609/#28610/#28612） |
| 直挂描述符条目 | **16,450** |

## 9. 实验规格（全部 status=not_run；由 lead 统一测试通道执行）

| id | 做什么 | 判定目标 |
|---|---|---|
| **TS1-param11-context-and-override** | 克隆 T-34 #28609 + #41575/#53656（+ #34407/#41576）。A：把 #41575.Descriptor 指到 #41576 的克隆（完整件，带 Filters/GenerateName/UnitInfoJaugeType）；B：克隆 #41576 并把 NameInMenuToken / TypeUnitValue 换成可区分的值。分别进军械库与战斗，看哪一场景读到被换版本。 | 1/2 谁是军械库/战场；Descriptor 是否覆盖 Default。观察项：军械库筛选四轴/显示名 vs 战斗面板/名称。 |
| **TS2-selection-gate-fallback-empty** | 在 T-34 克隆里：A 克隆 #28612 把 Selection [#34410]→[#34407]；B 克隆 #20882 把 Selection 置 []；C 克隆 #20888 把 Selection 置 []；D 克隆 #21125 并清空 Selection。分别进军械库/实战。 | 非匹配或空 Selection：是落 Default 还是不启用；顺带判 1/2。 |
| **TS3-direct-vs-selector-for-existing-slot** | 把 T-34 的 Modules["WeaponManager"] 从 selector #28612 改成直挂 #41579（其它不动）；对照另套 selector，Selection=[]。再加槽对照：给无武器槽的 Unit_AMX_PRVR_NL #18685（2,204 个地面单位中有 196 个没有 WeaponManager）新增克隆的 T-34 WeaponManager selector #28612 + 描述符 #41579（selector 版 vs 直挂版）。 | “需要写 selector”吗？直挂是否在任一场景失效/崩溃。 |
| **TS4-nodefault-selector-condition** | 克隆 #20877（Ghost，无 Default，#34428 P11=2→#47334）与 #20878（Cadavre，无 Default，#34429 P11=1→#47335）。A 给克隆 selector 补 Default=描述符克隆，Selection 保留；B 同 A 但 Selection=[]；C 保留无 Default。进两场景。 | 无 Default 的条件存在语义；补 Default 是否导致另一场景异常。 |
| **TS5-initstage** | 克隆 #21184 + #34723；A selector.InitStage=0；B 删 selector.InitStage；C 删 descriptor.InitStage。进遭遇战看 AI/加载是否变。 | InitStage=2 的作用，selector/descriptor 是否必须一致。 |
| **TS6-label-bool23** | 克隆公司 Label selector（#58980）与 filter #81169；A Condition→#47305(OR1,2)；B →#47302(11=1)；C →#47303(11=2)。对照 FOB 专用 #81100（仅 #34407）。进军械库/战斗看标签出现。 | ParamId=23 的 Boolean 参数是什么；1/2 上下文分配。 |

## 10. 未解问题（open_questions）

1. ParamId=11 的 1/2 与军械库/战场的对应（见 §3）；必须 TS1/TS2。
2. 未命中时 Default 是否生效；命中无 Descriptor 是否等价 Default；空 Selection 是否无条件。
3. 多条 filter 同时命中的优先级（原版无重叠样本）。
4. ParamId=23（Boolean，仅 2,194 个 Label 的 #81169）是什么；FOB 的 #81100 为何用普通 P11=1。
5. InitStage 的真实语义/阶段顺序（IAStrat=2，Fire/Smoke=1）。
6. 6 个无 Default 的 selector 未命中时（预期不启用）与补 Default 的后果。
7. RTTI 里未使用的条件类/新 ParamId 能否使用（无数据样本）。
8. `/unit` 的 project 扁平 link 将来如何落盘成 selector/filter / 是否直接重写原 selector 引用（目前无 NDF 导出）。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度字段标准）；`data/reports/schema_reference.json`（TModuleSelector / TModuleSelectorFilter / TModuleSelectorCondition_*）
- `docs/modules/05-identity-logic.md` §TModuleSelector（L215-232）、§TModuleSelectorFilter（L234-248）；`docs/modules/06-misc.md` §TGhostManagerDescriptor（L76-93）、§TModernWarfareCadavreModuleDescriptor（L95-116）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.2 模块表（L201-236）、§4.6 校验；`docs/NDF_DATA_GRAMMAR.md` §4.3（L275 起）；`docs/UNIT_SCHEMA.md` §TModuleSelector
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:236`（TModuleSelector + TModuleSelectorFilter 概念）；`WEAPON_TARGET_SYSTEM.md:60-79`（“本轮未最终解释ParamId11的各阶段含义”）
- `archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py:225-232`（CreateSpawnedUnit 注释 ParamId 11=1；CompanyUnit/TypeUnit/Selection 置 Selection=[]）；`tank_model_creation.md:168`；`development/README.md:44,156`；`logs/2026-12-08-model-refinement.md:65`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md` — 对该层关键词 grep 0 命中（社区 Toolkit 文档不覆盖 selector）
- `archive/shelved/reverse_engineering/re_rtti.txt:7316-7326`（RTTI 有未使用条件类）
- `core/assemble_model.py:275-297`、`core/unit_model.py:265-319`、`data/editor/project.json`（扁平 link，无 TModuleSelector）
- 社区：[TK3600's cheat sheets（Wargame Red Dragon modding wiki）](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets) — “tmoduleselector > TModernWarfareDamageModuleDescriptor > …”；“transporter … Tmoduleselector 18863”
- 社区：[百度贴吧《战争游戏mod制作基础教程》](https://jump2.bdimg.com/p/7218891474?pn=2) — 在 NDF 编辑器里 Modules → TModuleSelector → 双击 Default 才是 TWeaponManagerModuleDescriptor
- 旁证（同源引擎不同作，非本数据）：[Steel Division 2 Workshop Q&A](https://steamcommunity.com/app/919640/discussions/0/3338785229798860570/) — `TModuleSelector(Default=…, Selection=[…])` 的写法
