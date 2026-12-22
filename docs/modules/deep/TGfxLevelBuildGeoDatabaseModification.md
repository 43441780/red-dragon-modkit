# TGfxLevelBuildGeoDatabaseModification · 关卡建造地理数据库修改（FOB 关卡建造外观）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-levelbuildgeo` · 状态 **needs_test** · 置信度 **推测**
> （结构 / 计数 / 对象图 / RTTI 旁证 = 确定；引擎运行时到底改什么、何时改 = 推测，未进游戏）
>
> 机器可读版：`data/modules/deep/TGfxLevelBuildGeoDatabaseModification.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读解析）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig` 字符串 + `archive/shelved/reverse_engineering/re_rtti.txt` + 从 `data/orig/_ndfL_131544.orig` 只读抽取的 `mapconstante.ndfbin`。本次未启动游戏、未改 NDF。

## 0. 一句话

**23 座国家 FOB 的 LevelBuild（关卡建造）外观支路专用对象**：每座 FOB 的 `TModuleSelector` 两条分支各挂一个本类实例（**46 = 23 × 2**），`SymbolName` 指本国的 `*_BatimentDepot` 符号、`Descriptor` 指全库唯一的 `TUnitLevelBuildViewDescriptor #94082`、`DefaultMultiRenderTypeMaterialPack` 固定为 `TRAN[97]`。它不是一个可以挂到单位上的模块，**T-34 不用**。

## 1. 在对象图里的位置

```text
Building_FOB_ANZ #20835 — TUniteDescriptor (Category=8, MotherCountry=ANZ, Factory=3, 23 个 Modules)
└─ Modules["ApparenceModel"] → TModuleSelector #34313  (ControllerName=MainApparenceController)
   ├─ Default → TApparenceModelModuleDescriptor #47209  (PickableObject=True)
   │    └─ GfxDescriptor → TGfxDescriptorModifyLevelBuild #58909
   │         ├─ LevelBuildStateGeoDatabaseModification → TGfxLevelBuildStateGeoDatabaseModification #81096
   │         └─ LevelBuildGeoDatabaseModification      → TGfxLevelBuildGeoDatabaseModification #81097 ★
   └─ Selection[0] → TModuleSelectorFilter #47208  (Condition #47303: ParamId=11 == 2)
        └─ Descriptor → TApparenceModelModuleDescriptor #58908  (PickableObject=True)
             └─ GfxDescriptor → TGfxDescriptorModifyLevelBuild #81095
                  └─ LevelBuildGeoDatabaseModification → TGfxLevelBuildGeoDatabaseModification #94081 ★

★ #81097 / #94081 的值完全相同：
   SymbolName="ANZ_BatimentDepot"
   Descriptor → TUnitLevelBuildViewDescriptor #94082（46 个本类对象全部指它）
   DefaultMultiRenderTypeMaterialPack = TRAN[97] CommonTexture_MotherCountryFlag_JAP
```

- 全库 **46 条入边**全部来自 `TGfxDescriptorModifyLevelBuild.LevelBuildGeoDatabaseModification`，46 个来源对象各不相同、每个 1 条；本类对象没有别的入边，46 个都是「一个 FOB 一条分支」私有对象（refcount=1，无共享、无孤立）。
- 46 个 `TGfxDescriptorModifyLevelBuild` 又被 46 个不同的 `TApparenceModelModuleDescriptor.GfxDescriptor` 各引 1 次；这 46 个 app 模块全是 `ControllerName=MainApparenceController`、`PickableObject=True`、只有 `ControllerName / GfxDescriptor / PickableObject` 三个属性。
- 46 个 app 模块不被 selector 直挂：它们的唯一入边分别来自 `TModuleSelector.Default`（23）或 `TModuleSelectorFilter.Descriptor`（23）。所以看到本类时，上一层一定是「FOB 的 ApparenceModel `TModuleSelector`」。
- **T-34 没有本类**：#19914 的 `Modules["ApparenceModel"]` 是 `TApparenceModelModuleDescriptor #28611`（`Depiction` 链，无 `GfxDescriptor` 字段；也不在 46 个 FOB app 模块里）。46 个 `TGfxDescriptorModifyLevelBuild` 全部属于 23 个 `Building_FOB_*`。

## 2. 全库数据画像

### 2.1 声明属性与填充

| 属性 | 类型 | 填充（/46） | 去重值数 | 取值分布 |
|---|---|---:|---:|---|
| `SymbolName` | TableString | 46 | 23 | 每次恰好 2 次：`ANZ_BatimentDepot` … `YUG_BatimentDepot`（见 §2.2） |
| `Descriptor` | ObjectReference | 46 | 1 | 46/46 → `TUnitLevelBuildViewDescriptor #94082` |
| `DefaultMultiRenderTypeMaterialPack` | TransTableReference | 46 | 1 | 46/46 = `TRAN[97] CommonTexture_MotherCountryFlag_JAP` |

- 每个实例**恰有 3 个属性、3/3 全填充**，无 `ClassNameForDebug` / `_ShortDatabaseName`，无缺省样本。
- 全库只有 46 个 `TGfxLevelBuildGeoDatabaseModification`（`classes` 索引 193），无第二类同名/相似类。
- ⚠ `schema_reference.json` 里 `SymbolName` 的 `samples` 是 `"20202" / "20203" / "20204"`：那是 **STRG 字符串表索引**（`strings[20202] = "ANZ_BatimentDepot"`，20202–20224 连续 23 条），**不是字面值**。请用 `everything.ndfbin` 解析出的真实字符串。

### 2.2 46 个实例的分布（23 FOB × 2 分支）

`TModuleSelector` 的 `Default` 分支 23 个 geo 对象（同时有 State 对象），`Selection[0]`（`ParamId 11 == 2`）分支 23 个 geo 对象（无 State）。两分支的 geo 对同一 FOB **SymbolName 相同**。

| FOB 单位（#id） | MotherCountry | SymbolName | selector | Default geo（State） | Selection geo |
|---|---|---|---|---|---:|---|
| Building_FOB_ANZ #20835 | ANZ | `ANZ_BatimentDepot` | #34313 | #81097（#81096） | #94081 |
| Building_FOB_CAN #20836 | CAN | `CAN_BatimentDepot` | #34320 | #81104（#81103） | #94087 |
| Building_FOB_CHINE #20837 | CHI | `CHI_BatimentDepot` | #34324 | #81107（#81106） | #94088 |
| Building_FOB_CZ #20838 | TCH | `CZ_BatimentDepot` | #34328 | #81110（#81109） | #94089 |
| Building_FOB_DK #20839 | DAN | `DNK_BatimentDepot` | #34332 | #81113（#81112） | #94090 |
| Building_FOB_FIN #20840 | FIN | `FIN_BatimentDepot` | #34336 | #81116（#81115） | #94091 |
| Building_FOB_FR #20841 | FR | `FRA_BatimentDepot` | #34340 | #81119（#81118） | #94092 |
| Building_FOB_HOL #20842 | HOL | `HOL_BatimentDepot` | #34344 | #81122（#81121） | #94093 |
| Building_FOB_ISR #20843 | ISR | `ISR_BatimentDepot` | #34348 | #81125（#81124） | #94094 |
| Building_FOB_ITA #20844 | ITA | `ITA_BatimentDepot` | #34352 | #81128（#81127） | #94095 |
| Building_FOB_JAP #20845 | JAP | `JAP_BatimentDepot` | #34356 | #81131（#81130） | #94096 |
| Building_FOB_NK #20846 | NK | `NK_BatimentDepot` | #34360 | #81134（#81133） | #94097 |
| Building_FOB_NOR #20847 | NOR | `NOR_BatimentDepot` | #34364 | #81137（#81136） | #94098 |
| Building_FOB_OTAN #20848 | US | `US_BatimentDepot` | #34368 | #81140（#81139） | #94099 |
| Building_FOB_POL #20849 | POL | `POL_BatimentDepot` | #34372 | #81143（#81142） | #94100 |
| Building_FOB_RDA #20850 | RDA | `RDA_BatimentDepot` | #34376 | #81146（#81145） | #94101 |
| Building_FOB_RFA #20851 | RFA | `Ger_BatimentDepot` | #34380 | #81149（#81148） | #94102 |
| Building_FOB_ROK #20852 | ROK | `ROK_BatimentDepot` | #34384 | #81152（#81151） | #94103 |
| Building_FOB_SA #20853 | SA | `SA_BatimentDepot` | #34388 | #81155（#81154） | #94104 |
| Building_FOB_SWE #20854 | SWE | `SWE_BatimentDepot` | #34392 | #81158（#81157） | #94105 |
| Building_FOB_UK #20855 | UK | `UK_BatimentDepot` | #34396 | #81161（#81160） | #94106 |
| Building_FOB_Varsovie #20856 | URSS | `URSS_BatimentDepot` | #34400 | #81164（#81163） | #94107 |
| Building_FOB_YUG #20857 | YUG | `YUG_BatimentDepot` | #34404 | #81167（#81166） | #94108 |

- **注意 6 组 debug 名 ≠ SymbolName 代码**：`CHINE→CHI`、`DK→DNK`、`FR→FRA`、`OTAN→US`、`RFA→Ger`、`Varsovie→URSS`。不能机械拼接；上面这张表是唯一可靠对照。
- `TModuleSelector` 全部 `ControllerName=MainApparenceController`；23 个 filter 的 `Condition` 都是同一个对象 `#47303`（`ParamId=11, ParamValue=2`）。**#47303 全库被 2,229 个 `TModuleSelectorFilter` + 2 个复合条件引用（2,231 条边）**，不能就地改。
- Default 分支 gfx 的 `LevelBuildStateGeoDatabaseModification` 是兄弟类 `TGfxLevelBuildStateGeoDatabaseModification`（23 个，仅 Default 分支有）；Selection 分支的 gfx 只有本类字段。即 **P11=2 的「瘦身」分支只保留 Geo 修改**（`TModuleSelector.md` 已记）。

### 2.3 出入边与共享计数（全库递归扫描）

| 对象层 | 数量 | 入度（refcount） | 上游属性 |
|---|---:|---:|---|
| `TGfxLevelBuildGeoDatabaseModification`（本类） | 46 | 每个 1 | `TGfxDescriptorModifyLevelBuild.LevelBuildGeoDatabaseModification` |
| `TGfxDescriptorModifyLevelBuild` | 46 | 每个 1 | `TApparenceModelModuleDescriptor.GfxDescriptor` |
| FOB 的 `TApparenceModelModuleDescriptor`（两条分支） | 46 | 每个 1 | `TModuleSelector.Default` / `TModuleSelectorFilter.Descriptor` |
| `TGfxLevelBuildStateGeoDatabaseModification`（兄弟类） | 23 | 每个 1 | `TGfxDescriptorModifyLevelBuild.LevelBuildStateGeoDatabaseModification` |
| `TUnitLevelBuildViewDescriptor` `#94082` | 1 | **46** | 46 条全部来自本类 `Descriptor` |
| `TLevelBuildFXEntryRemapper` `#102814` / `#102815` | 2 | 各 1 | `#94082.DefaultFxRemapper` / `#94082.MultiRenderTypeMaterialPackToFxRemapper{GraphicOption}` |
| 23 个 `*_BatimentDepot` 字符串 | 23 | 每个被 2 个本类 + 1 个 State 引用 | `TableString`（非对象） |
| `TRAN[97] CommonTexture_MotherCountryFlag_JAP` | 1 项 | 全库仅 46 条引用，全部是本类 `DefaultMultiRenderTypeMaterialPack` | `TransTableReference` |

### 2.4 兄弟类 `TGfxLevelBuildStateGeoDatabaseModification`（别混）

23 个实例，**只**出现在 Default 分支的 `TGfxDescriptorModifyLevelBuild.LevelBuildStateGeoDatabaseModification`。字段全填充：

| 字段 | 类型 | 23 个实例的值 |
|---|---|---:|
| `Undoable` | Bool | 全 `True` |
| `LevelBuildStateGeoDatabaseProxy` | TransTableReference | 全 `TRAN[92] CommonTexture_MotherCountryFlag_YUG` |
| `SymbolName` | TableString | 与同 FOB 的 geo.SymbolName 完全相同（23/23） |
| `LevelBuildSymbolDatabaseProxy` | TransTableReference | 全 `TRAN[96] CommonTexture_MotherCountryFlag_NOR` |
| `Mode` | UInt32 | 全 `2048` |
| `LevelBuildHierarchyTag` | UInt32 | 全 `1` |

- State 的 `#92/#96` 两个代理 + `LevelBuildHierarchyTag=1` 与共享 `#94082` 的 `StateDatabaseProxy=TRAN[92]` / `SymbolDatabaseProxy=TRAN[96]` / `LevelBuildHierarchyTag=1` 完全一致 → 两者指向同一套数据库代理（具体绑定由引擎决定）。
- 本类（Geo）与 State 的分工只在字段名与分布上可见：State 多 `Undoable=True`、`Mode=2048`、两个 proxy、hierarchy tag；本类多 `Descriptor` 与 `MaterialPack`。**推测**：State 负责把符号挂进 level-build 状态/符号库（可撤销、mode 位），Geo 负责 geo 条目 + 视图/材质；未实测。

## 3. 三个声明属性逐条

### 3.1 `SymbolName`（TableString，46/46）

- 含义：关卡建造**符号名**，值形如 `<CODE>_BatimentDepot`（BatimentDepot = 仓库/基地建筑；即该国的 FOB 建筑符号）。字符串直接给出，不是数值哈希。
- 典型值：23 个（每个恰好出现 2 次，Default+filter）；字符串表索引 20202–20224 连续。完整列表见 §2.2。
- 与 State 的关系：Default 分支的 `TGfxLevelBuildStateGeoDatabaseModification.SymbolName` 23/23 与本类相同；filter 分支没有 State 对象。
- 改法：**三处同改**（Default geo、filter geo、Default 的 State）。必须按 §2.2 的表；不要从 `Building_FOB_*` / `MotherCountry` 拼（6 组例外）。不要写数字串（20202 等是索引）。未知符号/大小写敏感性未测；符号真正的定义位置也不在 `everything.ndfbin`（见 §8）。

### 3.2 `Descriptor`（ObjectReference，46/46 → #94082）

- 含义：指向 **`TUnitLevelBuildViewDescriptor`**（关卡建造单位视图描述符），不是网格描述符。46/46 都是全库唯一实例 `#94082`；`#94082` 的 46 条入边也全部来自本字段。
- 它承载 18 个字段（相机、视图模式、距离档、PropertyToken、quantization、两个 level-build 数据库 proxy、两个 FX 重映射器……），完整值见 §4。
- 改法：**共享单例**。要换视图，先 `clone-module` `#94082`（并同步 clone 它的两个 `TLevelBuildFXEntryRemapper` 子对象 `#102814/#102815`），再把目标 FOB 两条分支的 `Descriptor` 重接到克隆版。直接改 `#94082` = 一次改 23 座 FOB × 2 分支。

### 3.3 `DefaultMultiRenderTypeMaterialPack`（TransTableReference，46/46）

- 含义：**默认多渲染类型材质包**（TRAN 表项）。给 LevelBuild 预览/几何条目一个默认 MultiRenderType 材质包；与 `TUnitLevelBuildViewDescriptor.MultiRenderTypeMaterialPackToFxRemapper` 同名前缀，可能配套，未证实。
- 实际值：46/46 = `TRAN[97] CommonTexture_MotherCountryFlag_JAP`；全库 TRAN[97] 只被这 46 条引用。
- 对照：同名字段在 `TApparenceModelModuleDescriptor` 全 2216 个 = `TRAN[90] CommonTexture_MotherCountryFlag_CHI`，在 `TWeaponModelHolder` 全 372 个 = `TRAN[91] CommonTexture_MotherCountryFlag_FIN`。三处都是「国旗贴图名」，且按类固定、与单位/国家无关（T-34 也是 CHI，全类如此）→ **高度疑似每类固定默认/占位**。
- 改法：它是 `TransTableReference`，不是对象引用：编辑器里是 `$tran` / TRAN 名或索引，不能 `@id`、不能 clone。不要就地改（46 个共用一个表项）；只能在克隆的 geo 对象上试其它 TRAN（如 99 `MultiRenderTypeMaterialPack_CampWithDistAttenuation` / 98 `MultiRenderTypeMaterialPack_Damage_CampWithDistAttenuation`）。不要当真实国旗/涂装。

## 4. `Descriptor` 指向的 `TUnitLevelBuildViewDescriptor #94082`（18 字段全值）

> 不属于本类声明，但它是本类 `Descriptor` 的唯一目标、46 路共享；理解本类离不开它。全库只有这 1 个实例，18/18 字段有值。

| 字段 | 类型 | 值 |
|---|---|---|
| `SymbolDatabaseProxy` | TransTableReference | `TRAN[96] CommonTexture_MotherCountryFlag_NOR` |
| `StateDatabaseProxy` | TransTableReference | `TRAN[92] CommonTexture_MotherCountryFlag_YUG` |
| `ImposteurSystemProxy` | TransTableReference | `TRAN[102] CameraMoverManager` |
| `DefaultFxRemapper` | ObjectReference | → `TLevelBuildFXEntryRemapper #102814` |
| `MultiRenderTypeMaterialPackToFxRemapper` | MapList | `{TRAN[103] GraphicOption → TLevelBuildFXEntryRemapper #102815}` |
| `JobPriority` | Float32 | `500.0` |
| `LevelBuildHierarchyTag` | UInt32 | `1` |
| `Camera` | TransTableReference | `TRAN[3] DefaultWorld` |
| `World` | TransTableReference | `TRAN[0] $` |
| `Modes` | List | `[19, 20, 24]` |
| `FxMode` | UInt32 | `32768` |
| `Ranges` | List | `[15000.0, 100000.0, 5000000.0]` |
| `PropertyToken` | List | `[NiveauDegat, NiveauProduction, NiveauCapture, NiveauCaptured, NiveauConstruction, NiveauDestruction, BatimentDestroyed]` |
| `ZToken` | TableString | `"ZMobile"` |
| `MaskDestroyed` | UInt32 | `2` |
| `CaseInfoKey` | TransTableReference | `TRAN[104] ModelQuality` |
| `QuantizationRange` | Vector | `(100000.0, 100000.0, 100000.0)` |
| `KeepGeometryMask` | UInt32 | `4` |

- `#102814` 的 `ActionDescriptorMap` 有 **15** 项、`#102815` 有 **8** 项；键是 FX 名（`FX_Batiment_Base_Construction`、`FX_Prod_Batiment_Base_Smoke_33`、`FX_Capture_Batiment_Base_Gyro`…），值是对应的替换 TRAN。它们各只有 1 条入边、都来自 `#94082`。两表内容很「跳」（如 Construction → `FX_Tir_Rocket_SAMP_T200`），本类不解读。
- 字段名显示这是「关卡建造单位视图」配置（`NiveauConstruction` 等 7 个属性 token；`Modes [19,20,24]`、`FxMode 32768` 的含义没有第二实例对照，见 §8）。
- `DefaultUnitLevelBuildViewDescriptor` 是 TRAN[9833]，全库 **0 引用**——疑似引擎默认兜底名，但未证实。

## 5. 引擎旁证与语义解读（确定 / 推测）

### 5.1 确定的旁证

- **RTTI**（`archive/shelved/reverse_engineering/re_rtti.txt`）里有对应运行时类型：
  - `TLevelBuildGeoDatabase`（5075）、`TLevelBuildStateGeoDatabase`（5062）、`TAbstractLevelBuildSymbolDatabase`（5066）、`TLevelBuildSymbolDatabase`（5090）、`TLevelBuildGeoDatabaseProxy`（5086）、`TLevelBuildStateGeoDatabaseProxy`（5088）、`TLevelBuildSymbolDatabaseProxy`（5089）、非 Gfx 的 `TLevelBuildGeoDatabaseModification` pool（5080–5081）；
  - `TGfxLevelBuildStateGeoDatabaseModification`（5769）、`TGfxLevelBuildGeoDatabaseModification`（5770）、`TGfxDescriptorModifyLevelBuild`（5771）；
  - `TSelectionnableObjectProxyModifyLevelBuild`（5875）、`TGfxInstanceModifyLevelBuild`（5876）、`TGfxInstanceSelectionHelper<…TGfxInstanceModifyLevelBuild…TGfxInstanceWithScaleSource…TGfxDescriptorModifyLevelBuild>`（5877–5878）；
  - `TUnitLevelBuildAsynchronousTicketCalculSelectionContent / GeometryContent / FXContent`、`TUnitLevelBuildViewInstance`、`TUnitLevelBuildInstanceManager`、`TUnitLevelBuildViewDescriptor`、`TAbstractUnitLevelBuildViewDescriptor / Instance`（11577–11584）。
  - → 本类确有对应的引擎运行时「Gfx 版」类型；`TGfxDescriptorModifyLevelBuild` 会生成 `TGfxInstanceModifyLevelBuild`（可被选择的代理实例），不是普通网格外观。
- **引擎字段名字符串**（`data/orig/WarGame3.exe.orig` 偏移 22611152–22611478）顺序为：`TGfxLevelBuildStateGeoDatabaseModification` → Undoable / LevelBuildStateGeoDatabaseProxy / SymbolName / LevelBuildSymbolDatabaseProxy / LevelBuildHierarchyTag；`TGfxLevelBuildGeoDatabaseModification` → Descriptor / DefaultMultiRenderTypeMaterialPack（SymbolName 已在前去重）；`TGfxDescriptorModifyLevelBuild` → LevelBuildStateGeoDatabaseModification / LevelBuildGeoDatabaseModification。与 NDF schema 完全一致。
- **`LevelBuild` 是关卡/地图级概念（不是升级等级）**：
  - 原版地图数据 `data/orig/_ndfL_131544.orig` → `pc\ndf\patchable\map\_2x2_port_wonsan\mapconstante.ndfbin`（只读抽取到 `%TEMP%` 解析）里有一个 **`TLevelBuildGeoDatabase`** 实例：`CaseSize=10000.0`、`WaterHeight=31948.798828125`、`AreaMin=(-34050,-34050,0)`、`AreaMax=(1344770,2000130,0)`、`VisibleAreaMax=(1310720,1966080,0)`、`WorldFloor→#23`、`Proxy=TRAN[8] LevelBuild_Low`；同图 **`TLevelBuildStateGeoDatabase`**：`AreaMaxX=AreaMaxY=1966080.0`、`MaxResolution=100.0`、`MaxMemoryUsage=2000000`、`Proxy=TRAN[9] System`、`FileName='DatasMap:/Output/Output.sdb'`、`TestSSDBEvtName='Test::SparseSpatialStateDatabase'`、`AutoCompress=True`、`AutoCompressCaseSize=81920.0`。
  - 该图 trans 表还含名字：`LevelBuildGeoDatabase(63)`、`LevelBuildStateGeoDatabase(64)`、`LevelBuildGeoDatabaseProxy(15)`、`LevelBuildStateGeoDatabaseProxy(16)`、`Map_LevelBuildHierarchy(75)`。
  - 引擎 exe 里 `TLevelBuildGeoDatabase` 字段串：`CaseSize, WaterHeight, AreaMin, AreaMax, VisibleAreaMin, VisibleAreaMax, Proxy, InitWithoutCluster`；`TAbstractSceneryDescriptor` 字段串：`RegistrationName, KeepRegistrationName, Classement, SelectionFeedbackDrawer, UserTag, ItemTag, IsPatternLinkHandle, IsSmallVegetation`。
  - rd_mod 已确认 `TPositionModuleDescriptor.InGeoDb` 是「空间索引/目标候选」开关（`WEAPON_TARGET_SYSTEM.md` §目标方；反舰弹 32 个描述符打开它）；`combat_map_creation.md` §30 也记录了原版地图 `TLevelBuildGeoDatabase.WaterHeight=8525` 的实例。
  - 结论：这里 `LevelBuild` 指**关卡（地图）建造/场景系统**，不是单位等级/升级解锁。

### 5.2 最合理的语义解读（推测，需要实验）

把以上放在一起，本类最可能做的是：

> FOB 在「LevelBuild」系统里不是普通 `Depiction` 网格，而是一个**关卡建造符号**（`ANZ_BatimentDepot` … 23 个）。本类告诉引擎：对该符号的 `LevelBuildGeoDatabase` 条目做修改，使用共享的 `TUnitLevelBuildViewDescriptor #94082` 作为视图配置、`DefaultMultiRenderTypeMaterialPack` 作为默认材质包；State 兄弟类则做状态/符号数据库（可撤销）一侧的修改。

这个解读有命名、调用位置、RTTI 与地图数据支持，但**不能证明**：改的是几何条目、碰撞、还是纯可视缓存；在部署阶段、建造阶段还是地图加载时消费；哪条分支何时生效。全部留待测试（§9）。

## 6. 怎么用 / 怎么改

### 6.1 结论：默认不要动；它不是可挂载模块

- 本类**只能**作为 `TGfxDescriptorModifyLevelBuild.LevelBuildGeoDatabaseModification` 的值，而该描述符**只能**来自 FOB 的 `TApparenceModelModuleDescriptor.GfxDescriptor`。
- 别把它塞进 `TUniteAuSolDescriptor.Modules` / `TUniteDescriptor.Modules`，别给普通单位用（普通单位走 `Depiction`；T-34 不参与）。
- 本类 46/46 三元组完整；没有「Optional」样本，别轻易删字段。

### 6.2 在编辑器里的步骤（基于 2026-12-21 的 `data/editor/project.json`）

1. `data/editor/project.json` 原文件**没有** FOB 链（grep 不到 `Building_FOB` / `81097` / `94081` / 本类名）。在 `%TEMP%` 副本上验证过：`core\unit_editor.py --project <copy> import-unit Building_FOB_ANZ` → `imported Building_FOB_ANZ: +75 modules, units=2`；模块 id 采用「小写类名_NDF id」：
   - `tgfxlevelbuildgeodatabasemodification_81097`、`tgfxlevelbuildgeodatabasemodification_94081`
   - `tgfxlevelbuildstategodatabasemodification_81096`
   - `tgfxdescriptormodifylevelbuild_58909`、`tgfxdescriptormodifylevelbuild_81095`
   - `tunitlevelbuildviewdescriptor_94082`、`tlevelbuildfxentryremapper_102814`、`tlevelbuildfxentryremapper_102815`
   - `tmoduleselector_34313`、`tmoduleselectorfilter_47208`、`tapparencemodelmoduledescriptor_47209` / `_58908` …
2. 克隆原则：`unit_editor.py clone-module` 只深拷贝对象**自己的 props**，其 ObjectReference 仍指向原对象（`core/unit_model.py` 注释明说）。要改一条 FOB 的两分支外观，至少 clone：`2 app + 2 TGfxDescriptorModifyLevelBuild + 2 本类`（若改 SymbolName 还要 `+1 State`；若改视图还要 clone `#94082` 和两个 remapper；若动 ParamId 条件还要 clone Condition）。再用 `set` 重接 `selector.Default`、`filter.Descriptor`、`app.GfxDescriptor`、`gfx.LevelBuildGeoDatabaseModification`、`gfx.LevelBuildStateGeoDatabaseModification`、`geo.Descriptor` 等引用。
3. 要改「某个国家的 FOB」：以 `Building_FOB_ANZ` 为例，只克隆 ANZ 链上 2 条分支的 6 个私有对象，不要动其他 22 座 FOB 的对象。改完核对：
   - Default geo 与 Selection geo 的 `SymbolName`、`Descriptor` 相同；
   - Default 的 State.`SymbolName` 与之相同；
   - Default State 的 `Descriptor`（共享 `#94082`）没有被就地改过；
   - `DefaultMultiRenderTypeMaterialPack` 仍指向预期 TRAN；
   - 是否误改 `#47303`（全库 2,229 filter 共用）或共享 `#94082`。
4. 如果只是「想看好玩/做实验」，最容易控制的是改 `SymbolName`（两个 geo + state 同改）或 `DefaultMultiRenderTypeMaterialPack`（两条分支克隆对象的同名字段）；别直接改共享层。

### 6.3 共享表（ANZ 样本）

| 对象（ANZ） | 入边/共享 | 处理 |
|---|---|---|
| `Building_FOB_ANZ #20835` | 4 条入边（TAllUnits 1、TShowRoomDeckSerializer 1、TLimitationPerUnit 2）；1 个 FOB | clone 整个 FOB 时，整条链都会复制（`deep_clone` 是否覆盖这些类另查） |
| `TModuleSelector #34313` | 1 | 改分支逻辑前 clone |
| `TModuleSelectorFilter #47208` | 1 | 改条件/描述符前 clone |
| Condition `#47303` | **全库 2,231 条边（2,229 filter）** | **绝不能就地改**；clone 后重接 |
| app `#47209` / `#58908` | 各 1 | clone |
| gfx `#58909` / `#81095` | 各 1 | clone |
| 本类 `#81097` / `#94081` | 各 1 | clone（改它会只影响该分支） |
| State `#81096` | 1 | 改 SymbolName 时一起 clone、改 |
| `TUnitLevelBuildViewDescriptor #94082` | **入度 46** | 要改视图 → clone（+ 两个 remapper） |
| `TLevelBuildFXEntryRemapper #102814/#102815` | 各 1（都来自 #94082） | 改前 clone |
| `TRAN[97]` 材质包表项 | 46 个本类对象共用 | 不能 clone；只在克隆 geo 上换 TRAN 值 |
| 23 个 SymbolName 字符串 | 每个被 2 个 geo + 1 State 使用 | 不可改共享字符串，改克隆对象的字段值 |

## 7. 坑（务必读）

1. **不是模块**：没有 ControllerName、没有自己的模块槽；只能放进 `TGfxDescriptorModifyLevelBuild.LevelBuildGeoDatabaseModification`。别挂到单位 Modules 上，别与普通 `Depiction` 混。
2. **46 个本类对象 ≠ 共享**：每个 refcount=1，各自属于一个 FOB 的一条分支。**共享的是 `#94082`**（46 条入边）：只 clone geo、仍指 #94082，再改 #94082 就是改 23 座 FOB 的两条分支。
3. **两条分支都要改**：Default 的本类（#81097 起）与 Selection（#94081 起）各自独立。只改一条，命中另一条时仍是旧数据。两分支的 SymbolName 必须一致。
4. **不要直接改 Condition `#47303`**：它是全库 2,229 个 `TModuleSelectorFilter` 共用的（连 2 个复合条件共 2,231 条边）；要测 ParamId 11 就 clone Condition 与 filter 再重接。
5. **SymbolName 不等于 FOB debug 名**：`CHINE→CHI`、`DK→DNK`、`FR→FRA`、`OTAN→US`、`RFA→Ger`、`Varsovie→URSS`；`Ger` 还不是全大写。必须按 §2.2 表。
6. **schema_reference 的 `SymbolName` samples 是字符串索引**（20202/20203/20204…），不是字面值。直接把 "20202" 当值写进去不会匹配符号。真实值（`ANZ_BatimentDepot`…`YUG_BatimentDepot`）来自 strings[20202..20224]。
7. **别把本类与 `TGfxLevelBuildStateGeoDatabaseModification` 混淆**：后者是另一类（23 个，仅 Default 分支）。State 多 Undoable=True、Mode=2048、hierarchy=1、两个 proxy；本类多 Descriptor 和 MaterialPack。P11=2 分支只有本类。
8. **`DefaultMultiRenderTypeMaterialPack` 是 TRAN，不是对象引用**：全 46 个都是 `TRAN[97] CommonTexture_MotherCountryFlag_JAP`；同名字段在别类分别是全 CHI / 全 FIN。几乎肯定是每类固定默认/占位，别当国旗/涂装；不能 `@id`、不能 clone；就地改会 46 个一起变。
9. **缺省样本为 0**：46 个都 3/3 全填充。删 Descriptor / SymbolName 的兜底未知（`TRAN[9833] DefaultUnitLevelBuildViewDescriptor` 全库 0 引用，可能只是名字暗示）。不要假设删了就有默认值。
10. **`LevelBuild` 不是升级等级/等级解锁**：RTTI + mapconstante 的 `TLevelBuildGeoDatabase`（CaseSize、WaterHeight、AreaMin/Max、VisibleAreaMax、WorldFloor）都指向关卡/地图级 GeoDatabase；Eugen 的 Level Build 部门是做关卡环境的。不要按「等级」理解。
11. **T-34 不用**；FOB 没有 `Depiction` 是原版正常设计，不是缺数据。别为了「补外观」把普通单位改成 GfxDescriptor 支路。
12. **改完的检查项**：两个分支的 SymbolName/Descriptor 同步、State.SymbolName 同步、共享 `#94082` 未被就地改、`#47303` 未被就地改、材质包是否误动、是否只改了一个国家。`unit_editor check` 能不能覆盖这些特殊类不确定（需看它的校验器），至少做对象图人工核对。

## 8. 未决问题（open_questions）

1. **引擎里到底改什么**：名称 + RTTI 只能把本类与 `TLevelBuildGeoDatabase` / `TGfxInstanceModifyLevelBuild` 联系起来；没有源码/反编译，无法判定是登记/替换符号条目、改几何还是仅可视缓存。
2. **`LevelBuild` 的边界**：mapconstante 的 `TLevelBuildGeoDatabase` 是地图级空间数据库（CaseSize、WaterHeight、AreaMin/Max、VisibleAreaMax）；但 `TUnitLevelBuildViewDescriptor` 又带 `NiveauConstruction` / `PropertyToken`。它服务于「部署/建造阶段预览」还是「地图级关卡构建」，静态数据无法证明。
3. **与 State 的分工**：为何 Default 分支两者都有、ParamId 11==2 分支只剩本类；State 的 `Undoable=True`、`Mode=2048`、`LevelBuildHierarchyTag=1` 到底是什么。
4. **SymbolName 的解析表 / 大小写 / 有效性**：23 个符号在 `everything.ndfbin` 只被 46 个本类 + 23 个 State 引用；真正的 `TLevelBuildSymbolDatabase` 数据在哪里（地图/场景 NDF？）、是否按 `RegistrationName` 匹配，未知。写未知符号的后果未知。
5. **为什么 46 个共享同一个 `TUnitLevelBuildViewDescriptor #94082`**（全库仅 1 个）；`DefaultUnitLevelBuildViewDescriptor`（TRAN[9833]，全库 0 引用）是否引擎默认兜底？Descriptor 缺省 / 改坏会怎样？
6. **`DefaultMultiRenderTypeMaterialPack` 全 JAP 的原因**：同字段在 TApparence/TWeaponModelHolder 全 CHI/FIN；是否只是按类固定默认占位，改它是否影响外观，未测。
7. **`TUnitLevelBuildViewDescriptor` 的所有取值**（Modes [19,20,24]、FxMode 32768、Ranges、PropertyToken 7 项、MaskDestroyed 2、KeepGeometryMask 4、ZToken `ZMobile`、QuantizationRange、JobPriority 500、proxy TRAN[92]/[96]）只有 1 个实例、没有对照；各值含义/单位未知。
8. **同一个 `*_BatimentDepot` 符号为什么在「仅 Geo」与「State+Geo」两分支各有一份 geo 对象**（值完全一样）；两条分支运行时是否真的产出相同外观？

## 9. 实验规格（全部 `not_run`，由 lead 统一通道执行；本次未启动游戏）

| ID | 改法 | 预期 / 判断 |
|---|---|---|
| T-GLBGEO-01 | 克隆 Building_FOB_ANZ 全链；两条本类 SymbolName 与 Default State.SymbolName 同改 `ANZ_BatimentDepot`→`CAN_BatimentDepot`；在能观察到 FOB 建造/部署/关卡建造外观的上下文触发。 | 出现 CAN 的 depot/符号 → SymbolName 是符号查找键；破图/消失 → 符号必须真实存在；不变 → 上下文未消费本类。 |
| T-GLBGEO-02 | 两条本类 SymbolName 改不存在的 `ZZZ_BatimentDepot`；另组改小写 `anz_batimentdepot` 验大小写。 | 无外观/占位/报错 → 符号被查找；仍正常 → 名称未用于查找或模糊匹配。 |
| T-GLBGEO-03 | 两条本类 DefaultMultiRenderTypeMaterialPack：TRAN[97]→TRAN[99] `MultiRenderTypeMaterialPack_CampWithDistAttenuation`（另组→TRAN[98] `..._Damage_CampWithDistAttenuation`）。 | 材质/明暗变化 → 字段有效；完全没变 → 支持「固定占位」猜测。 |
| T-GLBGEO-04 | clone #94082 与 #102814/#102815；只改 clone 的 JobPriority 500→501 / Ranges / Modes / Camera 之一；把某 FOB 两条 Descriptor 指向 clone，对比。 | 变化 → 确认 Descriptor 是视图配置、#94082 是 46 路共享；不变 → 另有引用或字段未用于 FOB。 |
| T-GLBGEO-05 | 克隆某分支本类，删 Descriptor 或指向非 TUnitLevelBuildViewDescriptor（如 #102814）。 | 回退默认（验证 TRAN[9833] 是否兜底）/ 无外观 / 报错。 |
| T-GLBGEO-06 | 克隆 ANZ Default 分支 `TGfxDescriptorModifyLevelBuild`，删 State 字段（或把 Default 的 app 换成 filter 的 app），与原始 FOB 比建造/放置/撤销/捕获。 | 缺 State 是否只影响状态/撤销/层级登记；外观是否仍正常。 |
| T-GLBGEO-07 | 克隆 ANZ selector **与 Condition**（#47303 不能就地改）后 ParamValue 2→1 重接，或把 Default 临时指向 filter 的 app；记录何时走「仅 Geo」/「State+Geo」。 | 定位 ParamId 11 的 1/2 语义（rd_mod 也未定名）；解释 T-GLBGEO-06。 |

## 10. 证据与来源

**关键计数（只读重算 `data/ndf/everything.ndfbin`）**

- 本类 46 个对象，每个 3 属性，3/3 全填充。入边 46，全来自 `TGfxDescriptorModifyLevelBuild.LevelBuildGeoDatabaseModification`；每个 refcount=1。
- `TGfxDescriptorModifyLevelBuild` 46 = 23（State+Geo）+ 23（仅 Geo）；全部被 `TApparenceModelModuleDescriptor.GfxDescriptor` 唯一引用；app 模块 46 个全部 `MainApparenceController` + `PickableObject=True`。
- 23 个 FOB（`Building_FOB_*` #20835–#20857）的 `Modules["ApparenceModel"]` 都是 `TModuleSelector`；Selection[0] 的 Condition 全是 `#47303 (ParamId=11, ParamValue=2)`。
- 本类 SymbolName 23 个唯一值 × 2 = 46；字符串索引 20202–20224；Default State 的 SymbolName 与 geo 23/23 一致。
- `Descriptor` 46/46 → `#94082`；`#94082` 的 46 条入边全部来自本类 Descriptor；`#94082` 是 `TUnitLevelBuildViewDescriptor` 唯一实例（18/18 字段有值）。
- `DefaultMultiRenderTypeMaterialPack` 46/46 = TRAN[97] `CommonTexture_MotherCountryFlag_JAP`；全库 TRAN97 仅这 46 条。对照 TApparence 2216 = TRAN90 CHI、TWeaponModelHolder 372 = TRAN91 FIN。
- State 类 23 个：Undoable=True ×23、Mode=2048 ×23、LevelBuildHierarchyTag=1 ×23、Proxy 92/96 ×23；全部在 Default 分支。
- 共享：`#94082` 入度 46；`#102814/#102815` 入度各 1；本类 / gfx / app / state 每个入度 1；Condition #47303 全库 2,231 条边（2,229 filter + 2 复合条件）。
- 对象图：T-34 不用本类；本类 46 个只属于 23 个 `Building_FOB_*` 的两条分支。
- 编辑器只读验证：`%TEMP%` 副本 `unit_editor.py import-unit Building_FOB_ANZ` → +75 modules，导入 `tgfxlevelbuildgeodatabasemodification_81097/_94081` 等（原 `project.json` 没有 FOB 链）。

**参考 / 查过的资料**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → 本类（注意 SymbolName samples 是索引）；`docs/UNIT_SCHEMA.md` 第 344–345、369 行；`docs/NDF_DATA_GRAMMAR.md` §4.4（Category 8 建筑 = 23 个 Building_FOB_*）；`docs/UNIT_AUTHORING_GUIDE.md`。
- `docs/modules/03-visual.md`（旧浅层：GfxDescriptor 47 = 46 TGfxDescriptorModifyLevelBuild + 1 TGfxDescriptor）；`docs/modules/deep/TApparenceModelModuleDescriptor.md` §4.1；`docs/modules/deep/TModuleSelector.md` §ParamId=11（P11=2 时 FOB 换瘦身件，去掉 LevelBuildStateGeoDatabaseModification；1/2 未定名）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`：用 LevelBuild / GeoDatabase / Depot / preview 检索，只有通用 preview 词，**无本类字段说明**。
- `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md` §目标方（InGeoDb = 空间索引；ParamId 11 各阶段未定名）；`.../combat_map_creation.md` §30（原版 mapconstante 的 `TLevelBuildGeoDatabase.WaterHeight=8525` 实例）。
- `archive/shelved/reverse_engineering/re_rtti.txt` 第 5062–5091、5769–5771、5875–5878、11577–11584 行（TLevelBuild* / TGfx*Modification / TGfxInstanceModifyLevelBuild / TUnitLevelBuildView*）。
- `data/orig/WarGame3.exe.orig` 字符串偏移 22584192–22585571、22611152–22611478（引擎类/属性字段名）；`data/orig/_ndfL_131544.orig` → `pc\ndf\patchable\map\_2x2_port_wonsan\mapconstante.ndfbin`（只读抽取到 %TEMP% 的 TLevelBuildGeoDatabase / TLevelBuildStateGeoDatabase 实例）。
- Web search 关键词 `"TGfxLevelBuildGeoDatabaseModification"`、`"TUnitLevelBuildViewDescriptor"`、`"TLevelBuildGeoDatabase"`、`"TGfxDescriptorModifyLevelBuild"`、`Wargame Red Dragon LevelBuild FOB`：**无游戏相关权威页面/社区记录**；WGRD mod wiki / Steam 均未找到本字段级说明。
- Eugen Systems 招聘「Senior Level Artist / LevelBuild」（WARNO / Steel Division 地图环境部门）：<https://emploi.afjv.com/emploi-jeux-video/EINF198-27243>——只作「LevelBuild 是关卡制作术语」的旁证，不是游戏机制证据。

> 完整机器可读档案（16 条 evidence、16 条 sources、12 条 pitfalls、8 条 open_questions、7 条 tests）见 `data/modules/deep/TGfxLevelBuildGeoDatabaseModification.json`；本文与之一致，数量以 JSON 为准。
