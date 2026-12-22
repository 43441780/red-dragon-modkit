# TGfxDescriptorModifyLevelBuild · 图形描述符修改等级建造（LevelBuild 关卡建造视图修改）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-modlevelbuild` · 状态 **needs_test** · 置信度 **确定**
> （类结构、46 个实例、2 个声明属性、全量引用/共享/可达性均为本轮只读重算；运行时语义、ParamId 11 与各数值字段是推断，见 §10）
> 机器可读版：[`data/modules/deep/TGfxDescriptorModifyLevelBuild.json`](../../../data/modules/deep/TGfxDescriptorModifyLevelBuild.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 条 ObjectReference）+ `data/reports/schema_reference.json` + 只读 EXE/RTTI。未启动游戏、未改 NDF。

## 0. 一句话

**23 座 FOB（`Building_FOB_*`）在 `TApparenceModelModuleDescriptor.GfxDescriptor` 支路上的外观入口，共 46 个对象 = 23 座 × 2 条分支**：每个对象只有 1–2 个 ObjectReference——必填的 `LevelBuildGeoDatabaseModification`（46/46）给出 `<前缀>_BatimentDepot` 符号、共享的 `TUnitLevelBuildViewDescriptor #94082` 与材质包 token；23/46 另有 `LevelBuildStateGeoDatabaseModification`。它是引擎 **LevelBuild 关卡静态建筑/场景几何数据库**子系统的修改器，不是升级等级、不是 LOD、不存网格；**T-34 与普通作战单位完全不用**。

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | 只有 2 个 ObjectReference 的无名数据对象；`TApparenceModelModuleDescriptor.GfxDescriptor` 的实现类之一（另一个是 UnitBarycentre 的普通 `TGfxDescriptor`） |
| 谁引用它 | **只有** `TApparenceModelModuleDescriptor.GfxDescriptor`（46 条，46 个不同 app 模块）；无其它类/字段 |
| 它引用谁 | `LevelBuildGeoDatabaseModification` → `TGfxLevelBuildGeoDatabaseModification`（46/46）；`LevelBuildStateGeoDatabaseModification` → `TGfxLevelBuildStateGeoDatabaseModification`（23/46） |
| 46 实例怎么分 | 23 个 Default 目标（State+Geo，2 属性；id 58909–58977 步长 3）+ 23 个 P11==2 filter 目标（仅 Geo，1 属性；id 81095–81165 步长 3） |
| 共享 | 46 target / 46 Geo / 23 State / 46 app 模块 / 23 selector / 23 filter 都各 1 条入边；**共享在下一层**：`TUnitLevelBuildViewDescriptor #94082` 被 46 个 Geo 指向；`#102814/#102815` FX remapper、Condition `#47303`、`TBuildingModuleDescriptor #34307` 都是共享件 |
| 单位可达 | 仅 23 座 FOB；`Building_FOB_ANZ #20835` BFS 107 个对象，含本类 2 / Geo 2 / State 1 / `#94082` 1 |
| T-34 | **不用**：`Unit_T34_85M #19914` 的 295 个可达对象里本类、Geo、State、ViewDescriptor 全为 0 |
| 最大坑 | `#94082` 是所有 FOB 共用；`#47303` 被 2,229 个 filter 用；中文名「等级建造」是直译误读；State 只在 Default 分支、不是必填 |

## 1. 对象图里的位置（ANZ 例，两个分支）

```text
Building_FOB_ANZ #20835  (TUniteDescriptor，Modules[15] = ApparenceModel)
 └ TModuleSelector #34313  (ControllerName='MainApparenceController')
    ├ Default → TApparenceModelModuleDescriptor #47209
    │            {ControllerName='MainApparenceController', PickableObject=True, GfxDescriptor=#58909}
    │            └ TGfxDescriptorModifyLevelBuild #58909
    │                 ├ LevelBuildStateGeoDatabaseModification → TGfxLevelBuildStateGeoDatabaseModification #81096
    │                 │      {Undoable=True, LevelBuildStateGeoDatabaseProxy=TRAN[92], SymbolName="ANZ_BatimentDepot",
    │                 │       LevelBuildSymbolDatabaseProxy=TRAN[96], Mode=2048, LevelBuildHierarchyTag=1}
    │                 └ LevelBuildGeoDatabaseModification → TGfxLevelBuildGeoDatabaseModification #81097
    │                        {SymbolName="ANZ_BatimentDepot", Descriptor=→ TUnitLevelBuildViewDescriptor #94082,
    │                         DefaultMultiRenderTypeMaterialPack=TRAN[97]}
    └ Selection[0] → TModuleSelectorFilter #47208
                       {Condition=→ TModuleSelectorCondition_ParamEquals_Integer #47303 {ParamId=11, ParamValue=2},
                        Descriptor=→ TApparenceModelModuleDescriptor #58908}
                       └ {ControllerName='MainApparenceController', PickableObject=True, GfxDescriptor=#81095}
                          └ TGfxDescriptorModifyLevelBuild #81095
                               └ LevelBuildGeoDatabaseModification → TGfxLevelBuildGeoDatabaseModification #94081
                                     {SymbolName="ANZ_BatimentDepot", Descriptor=→ #94082, DefaultMultiRenderTypeMaterialPack=TRAN[97]}
```

- Default 与 filter 两条分支的 **Geo 目标内容逐字段完全相同**（同 SymbolName、同 Descriptor `#94082`、同 pack `TRAN[97]`），唯一差别是 Default 的 target 多一个 `LevelBuildStateGeoDatabaseModification` 字段。
- `#94082` 是**全库唯一**的 `TUnitLevelBuildViewDescriptor`，46 个 Geo 的 `Descriptor` 全部指向它（46 条入边）；它再指两个 `TLevelBuildFXEntryRemapper`（`#102814` 默认 / `#102815` GraphicOption），值全是 TRAN token。
- 23 座 FOB 的 `ApparenceModel` slice 都是 `TModuleSelector`（不是直挂模块）；同三个字段：`ControllerName='MainApparenceController'`、`Default`、`Selection`（1 项 filter）。23 个 filter 的 Condition **全是同一个** `#47303`（ParamId 11 == 2）；这个 condition 全库被 2,229 个 filter 直接引用（总入度 2,231，含 1 个 OR、1 个 AND 间接引用）。
- 23 座 FOB 还共享 `TBuildingModuleDescriptor #34307`（`TypeBatiment=16`、`BuildPolicy=1`、`Margin=750`、`DistanceToRoad=5000`、`BatimentPaths → #47`）与 `TTypeUnitModuleDescriptor` 等别的模块；这些不是本类的出/入引用。

## 2. 全库数据画像

### 2.1 类声明与 46 个实例

`data/reports/schema_reference.json` 的 `TGfxDescriptorModifyLevelBuild`：`objects=46`，2 个 prop（`LevelBuildGeoDatabaseModification` used 46/46 fill 1.0；`LevelBuildStateGeoDatabaseModification` used 23/46 fill 0.5）。类索引 **155**；声明属性 id **969**（State，先声明）/ **970**（Geo）；两者均 `ObjectReference`。实例 id 两段：**58909–58977**（步长 3，23 个，2 属性）与 **81095–81165**（步长 3，23 个，1 属性）。无 `ClassNameForDebug`、无 `_ShortDatabaseName`（0/46）。属性数分布：**2 属性 ×23 + 1 属性 ×23**。

| 属性 | 类型 | 填充 | 分布 / 典型值 |
|---|---|---:|---|
| `LevelBuildGeoDatabaseModification` | ObjectReference → TGfxLevelBuildGeoDatabaseModification | **46/46** | 46 个不同目标，各入度 1；每个目标：SymbolName=23 种 `<前缀>_BatimentDepot`、Descriptor→#94082、pack=TRAN[97] |
| `LevelBuildStateGeoDatabaseModification` | ObjectReference → TGfxLevelBuildStateGeoDatabaseModification | **23/46** | 仅 Default 分支的 23 个对象有；23 个不同目标，各入度 1；除 SymbolName 外字段全同（Undoable=True、Mode=2048、HierarchyTag=1、两个 TRAN 代理 92/96） |

- **不是 46 个不同建筑**：是 23 座 FOB × 两条模块选择分支；那 23 个只有 1 个属性的对象不是「坏数据」，正是 P11==2 filter 选中的 Geo-only 目标。
- 46 个实例**全部至少 1 条入边**（恰 1 条）；无孤立对象、无共享实例。46 个 Geo 与 23 个 State 也各入度 1；只有 `#94082`（入度 46）是链上的共享点。

### 2.2 23 座 FOB 的完整映射（本轮从 everything.ndfbin 重算）

列：`单位 #id` | MotherCountry | app selector | Default app→target | State / Geo | Geo.SymbolName | filter / filter app / filter target→Geo。`Units` 23 个都 `TUniteDescriptor`（`Factory=3`、`MaxPacks=2`、`Price=[75,75,75,75,75]`、`MaxDeployableAmount=[1,0,0,0,0]`、`Category=8`、`ShowInMenu` 全 True、`StickToGround=True`）。

| 单位 (#id) | MC | selector | Default app→target | State / Geo | SymbolName | filter / app / target→Geo |
|---|---|---|---|---|---|---|
| Building_FOB_ANZ #20835 | ANZ | 34313 | 47209→58909 | 81096 / 81097 | ANZ_BatimentDepot | 47208 / 58908 / 81095→94081 |
| Building_FOB_CAN #20836 | CAN | 34320 | 47216→58914 | 81103 / 81104 | CAN_BatimentDepot | 47215 / 58913 / 81102→94087 |
| Building_FOB_CHINE #20837 | CHI | 34324 | 47220→58917 | 81106 / 81107 | CHI_BatimentDepot | 47219 / 58916 / 81105→94088 |
| Building_FOB_CZ #20838 | TCH | 34328 | 47224→58920 | 81109 / 81110 | CZ_BatimentDepot | 47223 / 58919 / 81108→94089 |
| Building_FOB_DK #20839 | DAN | 34332 | 47228→58923 | 81112 / 81113 | DNK_BatimentDepot | 47227 / 58922 / 81111→94090 |
| Building_FOB_FIN #20840 | FIN | 34336 | 47232→58926 | 81115 / 81116 | FIN_BatimentDepot | 47231 / 58925 / 81114→94091 |
| Building_FOB_FR #20841 | FR | 34340 | 47236→58929 | 81118 / 81119 | FRA_BatimentDepot | 47235 / 58928 / 81117→94092 |
| Building_FOB_HOL #20842 | HOL | 34344 | 47240→58932 | 81121 / 81122 | HOL_BatimentDepot | 47239 / 58931 / 81120→94093 |
| Building_FOB_ISR #20843 | ISR | 34348 | 47244→58935 | 81124 / 81125 | ISR_BatimentDepot | 47243 / 58934 / 81123→94094 |
| Building_FOB_ITA #20844 | ITA | 34352 | 47248→58938 | 81127 / 81128 | ITA_BatimentDepot | 47247 / 58937 / 81126→94095 |
| Building_FOB_JAP #20845 | JAP | 34356 | 47252→58941 | 81130 / 81131 | JAP_BatimentDepot | 47251 / 58940 / 81129→94096 |
| Building_FOB_NK #20846 | NK | 34360 | 47256→58944 | 81133 / 81134 | NK_BatimentDepot | 47255 / 58943 / 81132→94097 |
| Building_FOB_NOR #20847 | NOR | 34364 | 47260→58947 | 81136 / 81137 | NOR_BatimentDepot | 47259 / 58946 / 81135→94098 |
| Building_FOB_OTAN #20848 | US | 34368 | 47264→58950 | 81139 / 81140 | US_BatimentDepot | 47263 / 58949 / 81138→94099 |
| Building_FOB_POL #20849 | POL | 34372 | 47268→58953 | 81142 / 81143 | POL_BatimentDepot | 47267 / 58952 / 81141→94100 |
| Building_FOB_RDA #20850 | RDA | 34376 | 47272→58956 | 81145 / 81146 | RDA_BatimentDepot | 47271 / 58955 / 81144→94101 |
| Building_FOB_RFA #20851 | RFA | 34380 | 47276→58959 | 81148 / 81149 | Ger_BatimentDepot | 47275 / 58958 / 81147→94102 |
| Building_FOB_ROK #20852 | ROK | 34384 | 47280→58962 | 81151 / 81152 | ROK_BatimentDepot | 47279 / 58961 / 81150→94103 |
| Building_FOB_SA #20853 | SA | 34388 | 47284→58965 | 81154 / 81155 | SA_BatimentDepot | 47283 / 58964 / 81153→94104 |
| Building_FOB_SWE #20854 | SWE | 34392 | 47288→58968 | 81157 / 81158 | SWE_BatimentDepot | 47287 / 58967 / 81156→94105 |
| Building_FOB_UK #20855 | UK | 34396 | 47292→58971 | 81160 / 81161 | UK_BatimentDepot | 47291 / 58970 / 81159→94106 |
| Building_FOB_Varsovie #20856 | URSS | 34400 | 47296→58974 | 81163 / 81164 | URSS_BatimentDepot | 47295 / 58973 / 81162→94107 |
| Building_FOB_YUG #20857 | YUG | 34404 | 47300→58977 | 81166 / 81167 | YUG_BatimentDepot | 47299 / 58976 / 81165→94108 |

- State = Geo − 1（23 对全部成立：81096↔81097 … 81166↔81167）。
- filter 分支的 Geo：ANZ 是 `#94081`，其余 22 个是 `#94087–#94108`；**`#94082` 恰好夹在区间里，它是共享的 TUnitLevelBuildViewDescriptor**。别按连续 ID 推断类型。
- 23 个 `TModuleSelector` 各只被 1 个 TUniteDescriptor 引用（该 FOB 的 `Modules[15]`）；23 个 filter、46 个 app 模块也各入度 1。`#47303`（Condition）是全链唯一的共享条件。

### 2.3 入边 / 可达性 / 祖先

| 事实 | 数字 |
|---|---:|
| 全库 ObjectReference 边（递归 List/MapList/Map） | 385,763 |
| **指向本类的入边** | **46 条**，全部 `TApparenceModelModuleDescriptor.GfxDescriptor`；46 个源、46 个目标（1:1） |
| 其它类/字段的入边 | **0**（全库 126,019 对象递归扫） |
| 本类出边 | 69 = Geo 46 + State 23；无其它 ObjectReference |
| 46 个 Geo 的入边 | 46 条，全部本类 `LevelBuildGeoDatabaseModification`（各 1） |
| 23 个 State 的入边 | 23 条，全部本类 `LevelBuildStateGeoDatabaseModification`（各 1） |
| `#94082` 的入边 | **46**，全部 `TGfxLevelBuildGeoDatabaseModification.Descriptor` |
| 两张 FX remapper 的入边 | 各 1，均来自 `#94082`（`DefaultFxRemapper` / `MultiRenderTypeMaterialPackToFxRemapper{TRAN[103]}`） |
| target→Geo/State→#94082→remapper 树的对象数 | 116；115 个入度 1，仅 `#94082` 入度 46 |
| 反图祖先（46 个 target 的全部入边祖先） | 527 个：TWargameNationDeck 288、TLimitationPerUnit 56、TApparenceModelModuleDescriptor 46、本类 46、TModuleSelectorFilter 23、TUniteDescriptor 23、TModuleSelector 23、TUnitSpawnInfos 5、TEugBListPBaseClass 4、TShowRoomNdfDeck 3、TShowRoomNdfDeckPack 3、TAllUnits 1 等 |
| 单位级拥者 | **仅 23 个 TUniteDescriptor**（FOB）；其余 2,618 个 TUniteDescriptor 与 2,204 个 TUniteAuSolDescriptor 都不用它 |
| FOB 可达性 | `Building_FOB_ANZ #20835` / `Building_FOB_YUG #20857` BFS 各 107 个对象：本类 2、Geo 2、State 1、`#94082` 1 |
| T-34 可达性 | `Unit_T34_85M #19914` BFS 295 个对象：本类 0、Geo 0、State 0、`#94082` 0 |
| UnitBarycentre | `#114238` BFS 7 个对象：GfxDescriptor=`TGfxDescriptor #113507`（普通类，非本类） |

- 反图祖先里的 288 个 `TWargameNationDeck`、56 个 `TLimitationPerUnit` 等是经由 FOB 单位（卡组/编成/AI/ShowRoom）的引用，不是本类的额外入边；别把它们当本类的消费者。
- `#47303` 的全库入度 2,231 = 2,229 个 `TModuleSelectorFilter.Condition` + 1 个 `TModuleSelectorCondition_OR.B` + 1 个 `TModuleSelectorCondition_AND.A`；23 个 FOB filter 是这 2,229 个中的 23 个。

## 3. 两个声明属性逐条

### 3.1 `LevelBuildGeoDatabaseModification` → `TGfxLevelBuildGeoDatabaseModification`（46/46；46 distinct）

**含义**：必填的「LevelBuild 地理数据库修改」对象，也是实际给出 FOB 关卡建筑符号与视图参数的一层。目标类只有 3 个声明属性：`SymbolName`（TableString）、`Descriptor`（ObjectReference → `TUnitLevelBuildViewDescriptor`）、`DefaultMultiRenderTypeMaterialPack`（TransTableReference）。

| 目标字段 | 类型 | 46 个里的分布 / 典型值 | 读法 |
|---|---|---|---:|---|
| `SymbolName` | TableString | 23 个 distinct，各出现 2 次（Default+filter） | `<前缀>_BatimentDepot`；只在 Geo（46）与 State（23）的 SymbolName 出现（全部 TableString 中 69 次），**没有别处定义符号本体** |
| `Descriptor` | ObjectReference → TUnitLevelBuildViewDescriptor | **全 46 = `#94082`**（全库唯一，46 条入边全来自这里） | 整套 LevelBuild 视图参数（见 §4） |
| `DefaultMultiRenderTypeMaterialPack` | TransTableReference | **全 46 = `TRAN[97]`**（`n.trans[97]='CommonTexture_MotherCountryFlag_JAP'`） | 与国籍无关、高度疑似占位/固定 token；不要当日本国旗或涂装 |

- **符号名不按字面机械拼**：`Building_FOB_DK`（MotherCountry=DAN）→ `DNK_BatimentDepot`；`CHINE`（CHI）→ `CHI_BatimentDepot`；`CZ`（TCH）→ `CZ_BatimentDepot`；`FR` → `FRA_BatimentDepot`；`OTAN`（US）→ `US_BatimentDepot`；`RFA` → `Ger_BatimentDepot`；`Varsovie`（URSS）→ `URSS_BatimentDepot`。至少 7 处与单位名或 MotherCountry 不按字面。
- **Default 与 filter 的 Geo 是重复对象而非共享**：23 对全部逐字段相同（同符号、同 `#94082`、同 `TRAN[97]`）。只改一个只影响一条分支。
- 出边：Geo → `#94082`（Descriptor）；无其它 ObjectReference。

**怎么改**：换符号 = clone Geo（连同 target），改 `SymbolName` 为同库 23 个中另一个已存在者；要改视图参数则先 clone `#94082`。不要把 Geo 指向 `TResourceMultiMaterialMesh` / `TGfxDescriptor` 等别的类；也不要把 `DefaultMultiRenderTypeMaterialPack` 的 `TRAN[97]` 当真实阵营材质。详见 §6、§9。

### 3.2 `LevelBuildStateGeoDatabaseModification` → `TGfxLevelBuildStateGeoDatabaseModification`（23/46；23 distinct）

**含义**：可选的「LevelBuild 状态地理数据库修改」，只出现在 23 个 Default 分支对象上；filter 分支的 23 个对象**完全没有该属性**（不是空引用/空 List）。目标类有 6 个声明属性，23 个对象**除 SymbolName 外逐字段相同**：

| 目标字段 | 类型 | 23 个里的值 | 说明 |
|---|---|---|---:|
| `Undoable` | Bool | 全 True | 是否可撤销？语义未测 |
| `LevelBuildStateGeoDatabaseProxy` | TransTableReference | 全 `TRAN[92]`（`n.trans[92]='CommonTexture_MotherCountryFlag_YUG'`） | 状态数据库代理；字段名/值与 #94082.StateDatabaseProxy 相同，但 n.trans 名无关 |
| `SymbolName` | TableString | 与同支 Geo 相同（23/23） | `<前缀>_BatimentDepot`；只在 Geo/State 出现 |
| `LevelBuildSymbolDatabaseProxy` | TransTableReference | 全 `TRAN[96]`（`n.trans[96]='CommonTexture_MotherCountryFlag_NOR'`） | 符号数据库代理；与 #94082.SymbolDatabaseProxy 同值 |
| `Mode` | UInt32 | 全 **2048**（0x800） | 状态模式位/枚举，语义未测 |
| `LevelBuildHierarchyTag` | UInt32 | 全 **1** | 与 #94082.LevelBuildHierarchyTag 同值；层级标签，语义未测 |

- 23 个 State 对象与同 target 的 Geo 成对（id=Geo−1）：81096/81097、81103/81104、…、81166/81167。
- 出边：**无 ObjectReference**（全为标量 + TRAN）。
- 与 `TUnitLevelBuildViewDescriptor #94082` 的同名字段对应：State 的两个 proxy（92/96）与 #94082 的 StateDatabaseProxy/SymbolDatabaseProxy **数值相同**；`LevelBuildHierarchyTag` 也同为 1。这是「State 修改与视图描述符共享同一套数据库代理」的直接数据证据。
- RTTI 有 `TLevelBuildStateGeoDatabase`、`TLevelBuildStateGeoDatabaseProxy`、`TLevelBuildStateGeoDatabaseInitializer`，所以它不是死的占位类；但「删除它到底少哪种状态表现」只能测（§9 T-MLB-02）。

## 4. 下游：`TUnitLevelBuildViewDescriptor #94082` 与 FX 重映射

`TUnitLevelBuildViewDescriptor` 全库 **1 个**（类索引 215，18 个声明属性全部有值，无 debug 名），被 46 个 Geo 的 `Descriptor` 指向。它是所有 FOB 共用的一份视图参数；改它 = 改 23 座 FOB。

| 字段 | 值 | 备注 |
|---|---|---|
| `SymbolDatabaseProxy` | `TRAN[96]` | n.trans 名 NOR（token 偏移疑云，见坑） |
| `StateDatabaseProxy` | `TRAN[92]` | 同上（YUG） |
| `ImposteurSystemProxy` | `TRAN[102]` | n.trans 名 CameraMoverManager；而名为 ImposteurSystemProxy 的 token 在 114 |
| `DefaultFxRemapper` | `→ TLevelBuildFXEntryRemapper #102814` | 15 条映射（见下） |
| `MultiRenderTypeMaterialPackToFxRemapper` | `{ TRAN[103] GraphicOption → #102815 }` | 1 对；8 条映射 |
| `JobPriority` | `500.0` | Float32 |
| `LevelBuildHierarchyTag` | `1` | 与 State 修改同值 |
| `Camera` | `TRAN[3]` DefaultWorld | 与多个 Selector/View 的 Camera 同 token |
| `World` | `TRAN[0]` `$` | 根世界 token |
| `Modes` | `[19, 20, 24]` | 3 个整数；语义未知 |
| `FxMode` | `32768` | 0x8000 |
| `Ranges` | `[15000.0, 100000.0, 5000000.0]` | 3 档距离；单位未知（cm/m?） |
| `PropertyToken` | `["NiveauDegat", "NiveauProduction", "NiveauCapture", "NiveauCaptured", "NiveauConstruction", "NiveauDestruction", "BatimentDestroyed"]` | 7 个状态属性名，见下 |
| `ZToken` | `"ZMobile"` | |
| `MaskDestroyed` | `2` | |
| `CaseInfoKey` | `TRAN[104]` ModelQuality | |
| `QuantizationRange` | `(100000.0, 100000.0, 100000.0)` | Vector |
| `KeepGeometryMask` | `4` | |

- **PropertyToken 的 7 个名字**：`NiveauDegat`（受损等级）、`NiveauProduction`（生产等级）、`NiveauCapture`（占领进度）、`NiveauCaptured`（已占领）、`NiveauConstruction`（施工等级）、`NiveauDestruction`（摧毁等级）、`BatimentDestroyed`（建筑被毁）。合起来像「建筑在施工/受损/占领/摧毁等状态下的属性名」，与「StateGeoDatabase」命名相互呼应；但哪个驱动什么外观未实测。EXE 字符串里能搜到其中 5 个（NiveauConstruction 未出现在 EXE 字符串）。
- **Modes / FxMode / MaskDestroyed / KeepGeometryMask / QuantizationRange / ZToken** 均为未公开语义的位掩码/枚举/开关；EXE 反射另有 `MaxMidSize`、`SortPrecision`、`Sliders`、`UseSliders` 四个不在 NDF 18 属性里的名字。

### 4.1 两张 FX 重映射表（`TLevelBuildFXEntryRemapper`，值全为 `TransTableReference`，不是 ObjectReference）

`#102814`（DefaultFxRemapper，15 条）：

| key | value（n.trans 名） |
|---|---|
| FX_Batiment_Base_Construction | FX_Tir_Rocket_SAMP_T200 |
| FX_Batiment_Base_Construction_SFX | FX_Tir_Rocket_Mk84 |
| FX_Batiment_Base_Construction_Palissade | FX_Tir_Rocket_British_500kg_bomb |
| FX_Dest01_Batiment_Base_00_100 | FX_Binder_Avion_Reacteur_NoSmoke |
| FX_Dest01_Batiment_Base_33_100 | FX_Tir_Rocket_ZB_500 |
| FX_Dest01_Batiment_Base_66_100 | FX_Tir_Rocket_Aerea_559G1 |
| FX_Batiment_Base_Dest_Leger | FX_Tir_Rocket_FAB500 |
| FX_Batiment_Base_Dest_Medium | FX_Tir_Rocket_French_Napalm |
| FX_Batiment_Base_Dest_Lourd | FX_Tir_Rocket_RBK_500 |
| FX_Prod_Batiment_Base_Smoke_33 | FX_Tir_Rocket_BLG_66_Belouga |
| FX_Prod_Batiment_Base_Smoke_66 | FX_Tir_Rocket_BK90_Mjolner |
| FX_Prod_Batiment_Base_Smoke_100 | FX_Binder_Avion_Reacteur_BigNoSmoke |
| FX_Prod_Batiment_Base_Gyro | FX_Batiment_Base_Construction_Call |
| FX_Capture_Batiment_Base_Gyro | FX_Batiment_Base_Construction_SFX |
| FX_Capture_Batiment_Base_Circle | FX_Batiment_Base_Construction_Palissade_Call |

`#102815`（GraphicOption 子集，8 条）：`FX_Batiment_Base_Construction`、`FX_Batiment_Base_Construction_Palissade`、`FX_Prod_Batiment_Base_Smoke_100/66/33`、`FX_Prod_Batiment_Base_Gyro`、`FX_Capture_Batiment_Base_Gyro`、`FX_Capture_Batiment_Base_Circle`（值同上）。

> 键里大量 `FX_Dest01_Batiment_*`（摧毁）与 `FX_Prod_Batiment_*Smoke*`（生产烟雾）、`FX_Capture_*`（占领）——像 FOB 的施工/摧毁/占领事件名。值里却大量 `FX_Tir_Rocket_*`（火箭弹），按本仓库 TActionCall/TFiringHappening 深档的教训**名字会被复用，不能按字面推实际效果**。这两张表是否真被 FOB 消费未测。

## 5. 共享与克隆清单

| 对象 | 共享 / 入度 | 处理 |
|---|---|---|
| 46 个 `TGfxDescriptorModifyLevelBuild` | 各 1 条入边（各自 app 模块），无共享 | 改它要先 clone；只改一个分支的 target 不影响另一分支 |
| 46 个 `TApparenceModelModuleDescriptor`（#47209 等） | 各 1 条入边（selector.Default 或 filter.Descriptor），无共享 | 要换 GfxDescriptor 指针只用 clone 的 app 模块；**不要改原 app 模块**（会改原 FOB） |
| 46 个 Geo / 23 个 State | 各 1 条入边，无共享 | 可 clone 后改；Default 与 filter 的 Geo 内容相同但对象不同 |
| 23 个 TModuleSelector、23 个 filter | 各 1 条入边，无共享 | 改 Selection/Condition 前 clone filter |
| **Condition `#47303`**（ParamEquals_Integer, 11==2） | **2,231 条入边**（2,229 filter + OR + AND） | **绝不就地改**；clone filter 时一起 clone condition |
| **`TUnitLevelBuildViewDescriptor #94082`** | **46 条入边**（46 个 Geo 的 Descriptor） | 改它 = 改全部 23 座 FOB；先 clone，再让 clone 的 Geo.Descriptor 指它 |
| **FX remapper `#102814` / `#102815`** | 各 1 条入边（来自 #94082），经它被全部 FOB 共用 | 要改 FX 映射先 clone #94082 再 clone remapper |
| `TBuildingModuleDescriptor #34307` | 23 条（23 个 FOB 的 Modules['Building']） | 不是本类，不要顺手改；它含 TypeBatiment=16/BuildPolicy=1 |
| `TRAN[92]/[96]/[97]/[103]/[104]` 等 token | 按值引用，非对象 | 不能 clone；只能在克隆对象上换值，见坑 |

## 6. 怎么用 / 怎么改

### 6.1 克隆清单（单座 FOB，默认分支 + filter 分支都自定义）

1. `TModuleSelector`（如 `#34313`）——它连同 `Selection=[filter]`、`Default=app` 一起 clone；Selection 的 filter 也要 clone（`#47208` 等）。
2. 两个 `TApparenceModelModuleDescriptor`（Default `#47209`、filter 分支 `#58908`）——它们只有 `ControllerName` / `PickableObject` / `GfxDescriptor` 三字段。
3. 两个 `TGfxDescriptorModifyLevelBuild`（`#58909` 默认、`#81095` filter）。
4. 两个 `TGfxLevelBuildGeoDatabaseModification`（`#81097`、`#94081`）+ 1 个 `TGfxLevelBuildStateGeoDatabaseModification`（`#81096`，仅默认）。
5. 若要改 Ranges/Modes/PropertyToken/FX 映射：clone `TUnitLevelBuildViewDescriptor #94082`；若要改映射再 clone `TLevelBuildFXEntryRemapper #102814` 与 `#102815`。
6. 把 clone 的 selector.Default 指向 clone 的默认 app，clone 的 filter.Descriptor 指向 clone 的 filter app；app.GfxDescriptor 指 clone 的 target；target.Geo/State 指 clone 的 Geo/State；Geo.Descriptor 指 clone 的 #94082（如需）。再把 FOB 的 `Modules[15].Default`（原 selector 的位置）换成 clone 的 selector。
7. `Condition #47303`、`TBuildingModuleDescriptor #34307` 等别动；若要改条件，clone condition 并改 clone filter 的 Condition。

### 6.2 常见改法

| 想要 | 改哪 | 备注 |
|---|---|---|
| 换一座 FOB 的建筑外观 | clone 两支的 target+Geo，改 `Geo.SymbolName` 成另一现有 `<前缀>_BatimentDepot` | 符号必须存在于 LevelBuild 符号库（不在 NDF 内）；两分支都改才一致 |
| 让默认分支变成「仅 Geo」 | 把 clone 的默认 app.GfxDescriptor 改指 clone 的 Geo-only target，或 clone target 并删 State 字段 | 与 P11==2 分支的差异正是这一个字段 |
| 反过来让 P11==2 有 State | 把 clone 的 filter app.GfxDescriptor 改指 clone 的 State+Geo target | 测试 State/P11 关系 |
| 调 LevelBuild 的 LOD/状态属性 | clone `#94082`，改 `Ranges` / `PropertyToken` / `Modes` / `FxMode` / `MaskDestroyed` / `KeepGeometryMask` / `QuantizationRange` / `ZToken` / `JobPriority` / `CaseInfoKey` / `Camera` / `World` | 全部 FOB 共享原 `#94082`；只改 clone 并让 clone 的 Geo.Descriptor 指它 |
| 换状态模式/层级 | clone State，改 `Mode` / `LevelBuildHierarchyTag` / `Undoable` / 两个 TRAN 代理 | SymbolName 要与同支 Geo 对齐；Mode=2048、HierarchyTag=1 语义未知 |
| 换 FX 重映射 | clone `#94082` → clone `#102814`/`#102815`，改对应 key 的 TRAN 值，再接回 | 值是 TRAN，不是 ObjectReference；key 名像施工/摧毁/占领事件 |

### 6.3 明确不要做

- 不要给普通单位（T-34、步兵、载具）套本类或 `GfxDescriptor`；它们无 Depiction 才用本支路。
- 不要就地改 `#94082`、`#102814/#102815`、`#47303`、`#34307`。
- 不要按字面把 `TRAN[97]` 当日本国旗/涂装、把 `TRAN[92]/[96]` 当南斯拉夫/挪威，或把 State 的 `Mode=2048` 当已验证参数。
- 不要删 `LevelBuildGeoDatabaseModification` 后还期望 FOB 正常（未知，但它是唯一指向 LevelBuild 视图的字段；见 T-MLB-03）。
- 不要把 `TGfxLevelBuildGeoDatabaseModification` 的 `SymbolName` 与单位名/`MotherCountry` 做字符串拼接（7 处不按字面）。

## 7. 坑

1. **中文名误导**：「图形描述符修改等级建造」是直译。`LevelBuild` 是关卡静态建筑/场景几何数据库系统（`TLevelBuildGeoDatabase` / `StateGeoDatabase` / `SymbolDatabase` / `HexagonDatabase`、`TDecorsHabilleur.GeoDatabases/SymbolDatabases/StateDatabases`、`MapConstanteLevelBuild.NdfBin`、`TStaticLevelBuildManager`），**不是**升级等级、建造等级或 LOD。
2. **46 = 23×2，不是 46 种建筑**：23 个 Default 对象有 Geo+State（2 属性），23 个 P11==2 filter 对象只有 Geo（1 属性）。别把 State 当必填；schema_reference 的 fill 0.5 就来自 23/46。
3. **别用于普通单位**：全库只有 47 个 app 模块有 `GfxDescriptor`（46 本类 + 1 个 UnitBarycentre 的 `TGfxDescriptor #113507`），且与 Depiction 严格互斥（2263 = 2216 + 47，0 个模块同时有）。普通单位外观一律走 Depiction 链。
4. **对象不共享、下游共享**：46 target / 46 Geo / 23 State / 46 app / 23 selector / 23 filter 各 1 条入边；但 `#94082` 被 46 个 Geo 指向，`#102814/#102815` 只被 `#94082` 引用 1 次却全 FOB 共用。改任何视图参数/FX 映射先 clone `#94082`（按需再 clone remapper）。`#94082` 的 ID 夹在 filter Geo 区间里，别按连续 ID 猜类型。
5. **`Condition #47303` 被 2,229 个 filter 直接引用（总入度 2,231）**：含本 23 个 FOB filter。不要就地改 `ParamId=11/ParamValue=2`；clone filter 时一起 clone condition。
6. **23 座 FOB 共享 `TBuildingModuleDescriptor #34307`**（TypeBatiment=16、BuildPolicy=1、Margin=750、DistanceToRoad=5000、BatimentPaths #47）等对象；改建造/布局参数不是改本类，而且这些都是共享件。
7. **Default 与 filter 的 Geo 是两个不同 id、内容逐字段相同的重复对象**（同符号、同 `#94082`、同 `TRAN[97]`）。只改一个只影响一条分支；两分支不共享 Geo/State。
8. **符号名不能机械拼**：`DK→DNK`（MotherCountry=DAN）、`CHINE→CHI`、`CZ→CZ`（TCH）、`FR→FRA`、`OTAN→US`、`RFA→Ger`、`Varsovie→URSS`。23 个名字只在 Geo/State 的 `SymbolName` 出现（46+23 次）；everything.ndfbin 里**没有符号本体**，符号库在别的场景数据（`MapConstanteLevelBuild.NdfBin` 等未在库内）。
9. **TRAN 字段别按 `n.trans` 字面读**：State 的 proxy 92/96、Geo 的 pack 97 解析成 `CommonTexture_MotherCountryFlag_YUG/NOR/JAP`；#94082 的 `StateDatabaseProxy=92`、`SymbolDatabaseProxy=96`、`ImposteurSystemProxy=102→CameraMoverManager`。很可能是**字段专属 token / 旧下标**，不能据此把 97 当日本国旗或把 92 当南斯拉夫数据库；`rd_mod` 的 WSD 把 `LevelBuildStateGeoDatabaseProxy` 写作 `$/M3D/Scene/LevelBuildStateGeoDatabaseProxy`，与编译后 raw 值不同（见 §10）。
10. **本类与 Geo/State/#94082/两个 remapper 全部无 `ClassNameForDebug`/`_ShortDatabaseName`**：不能按名字 find，只能按 id 或单位链定位。
11. **ParamId 11 语义未定**（TModuleSelector 深档已记）：不能把 P11==2 想当然当军械库或战斗。本类里 P11==2 时外观从 State+Geo 变 Geo-only；同时全库 P11==2 才有 GhostManager、TypeUnit 走瘦身件。
12. **State 的 Mode=2048 / LevelBuildHierarchyTag=1 / Undoable=True 与 #94082 的 Modes=[19,20,24] / FxMode=32768 / Ranges=[15000,100000,5000000] / MaskDestroyed=2 / KeepGeometryMask=4 / QuantizationRange=(100000×3) / ZToken='ZMobile' / JobPriority=500.0** 的语义/单位未知；别当已验证参数。
13. **EXE 反射里 `TUnitLevelBuildViewDescriptor` 另有 MaxMidSize、SortPrecision、Sliders、UseSliders** 四个不在 NDF 18 属性里的名字（运行时默认/别的结构）；别在 NDF 里硬加。
14. **FX 重映射的值是 TRAN token**（如 `FX_Tir_Rocket_SAMP_T200`），不是 ObjectReference/TActionCall；且名字多数像火箭/炸弹，按 TActionCall/TFiringHappening 的教训名字常被复用，不能按名推实际效果。两张表都没 ObjectReference 值。
15. **FOB 是 TUniteDescriptor（2641 个中的 23 个，不是 TUniteAuSolDescriptor）**：Factory=3、MaxPacks=2、ProductionPrice=[75×5]、MaxDeployableAmount=[1,0,0,0,0]、Category=8、ShowInMenu 全 True、StickToGround=True。别给它们套 T-34 的 Depiction 模板；它们 23 个 Modules 里也没有 Depiction 外观。
16. **本类只有 2 个 ObjectReference 属性、没有数值字段**；想「改外观等级/贴图/模型」的直觉都不适用，必须转到 Geo 目标、#94082 或其 FX remapper 上。

## 8. 证据（关键数字与来源）

- 只读重算 `data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 条 ObjectReference）：本类 46 个，类索引 155，2 个声明属性（id 969 State、970 Geo，均 ObjectReference）；与 schema_reference 的 46 / 2 props（used 46、23）一致。
- 实例 id：58909–58977（步长 3）×23（2 属性）与 81095–81165（步长 3）×23（1 属性）；无 debug 名。
- 入边：仅 `TApparenceModelModuleDescriptor.GfxDescriptor` 46 条（46 个 app 模块、46 个目标，各 1）。46 个 app 模块仅 3 属性（ControllerName='MainApparenceController'、GfxDescriptor、PickableObject=True）。47 个 GfxDescriptor 模块（46 本类 + 1 `TGfxDescriptor #113507`）与 2216 个 Depiction 严格互斥。
- 23 个 FOB（#20835–#20857，23 个 Modules，`Modules[15]='ApparenceModel'`，23 个不同 TModuleSelector，各入度 1）；23 个 filter（#47208…#47299，各入度 1），Condition 全为 `#47303`（11==2）；`#47303` 总入度 2231。
- Default target 58909…58977 各有 State #81096…#81166 与 Geo #81097…#81167（State=Geo−1）；filter target 81095…81165 只有 Geo（#94081 给 ANZ，其余 #94087–#94108）。
- Geo 46：46 个目标；全 Descriptor→#94082；全 pack=TRAN[97]；SymbolName 23 种各 2 次；除 SymbolName 外 46 个逐字段相同；23 对 Default/filter Geo 内容相同。State 23：除 SymbolName 外逐字段相同（Undoable=True、proxy 92/96、Mode=2048、HierarchyTag=1）。
- `TUnitLevelBuildViewDescriptor #94082`（唯一、18 属性全填）字段值见 §4；入边 46 全来自 Geo.Descriptor；`#102814` 15 条、`#102815` 8 条 FX 映射（键见 §4.1）。
- 116 个下游对象中 115 个入度 1、`#94082` 入度 46；`#102814/#102815` 各 1 条入边（来自 #94082）。
- 可达性：FOB_ANZ / FOB_YUG BFS 107 个对象（本类 2 / Geo 2 / State 1 / #94082 1）；T-34 BFS 295 个对象（四个类全 0）；UnitBarycentre BFS 7（GfxDescriptor=TGfxDescriptor #113507）。
- 反图祖先 527 个，单位级拥者仅 23 个 FOB；288 个 TWargameNationDeck 等只是 FOB 的卡组/编成祖先。
- 符号串 `<前缀>_BatimentDepot` 在全部 TableString 中出现 69 次 = Geo 46 + State 23，无第三类字段；前缀与单位/MotherCountry 至少 7 处不按字面。
- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：L5769–5771 三个类；L5875–5878 `TGfxInstanceModifyLevelBuild` / `TGfxInstanceSelectionHelper<…,TGfxDescriptorModifyLevelBuild>`；L5080–5108 `TLevelBuildGeoDatabaseModification` 池、`TLevelBuildGeoDatabase/StateGeoDatabase/SymbolDatabase/HexagonDatabase` 与三个 Proxy；L11577–11592 `TUnitLevelBuildViewDescriptor/ViewInstance/InstanceManager` 与三种 `AsynchronousTicketCalcul…Content`；L9941–9945 `TDecorsHabilleurLevelBuild`。
- EXE 字符串（`data/orig/WarGame3.exe.orig`）：@22611156–22611480 类-字段名块（State 5 字段/Geo 3 字段/Target 2 字段）；@22996588 `TUnitLevelBuildViewDescriptor` 块（另含 MaxMidSize/SortPrecision/Sliders/UseSliders）；@22903524 `TDecorsHabilleur` 的 `GeoDatabases/SymbolDatabases/StateDatabases/HexagonDatabase/LevelBuildLayer`；@22269504 `MapConstanteLevelBuild.NdfBin`；@22928504 `TLevelBuildStateGeoDatabaseInitializer`；@22584192–22585564 LevelBuild 类名块。
- 源码线索：`rd_mod` `combat_map_creation.md:213`（mapconstante 的 TLevelBuildGeoDatabase 水位值）；`DATA_MODEL.md:236`（TModuleSelector 机制）；`WEAPON_TARGET_SYSTEM.md:60–79`（ParamId11 未解释）；Toolkit `visuals.md` 仅 Materials/Texture/Models and LODs/Animation（无 LevelBuild 字段说明）；全 `archive/research` grep 无 LevelBuild 字段级记载。
- web_search 2026-12-21：`"TGfxDescriptorModifyLevelBuild"`、`"LevelBuildStateGeoDatabaseProxy"`、`"UnitLevelBuildViewDescriptor"`、`"LevelBuildGeoDatabaseModification"`、Wargame Red Dragon FOB construction preview modding、`"BatimentDepot"` → 无相关社区文档，只命中无关的 Tencent/tgfx、ndf-parse-csharp 与讲 FOB 价格卡数的中文资料。

## 9. 实验规格（全部 not_run，由 lead 的统一测试通道执行）

| id | 做什么 | 预期 / 判据 |
|---|---|---|
| **T-MLB-01** | 克隆 ANZ Default 链（selector #34313→app #47209→target #58909→Geo #81097），只把 clone Geo 的 SymbolName 改 `ANZ_BatimentDepot`→`US_BatimentDepot`，app.GfxDescriptor 指新 target；再对 filter 支 #81095 做同样 clone 改符号 | 默认场景下 ANZ FOB 应呈 US 式 BatimentDepot（若符号库按名查找且存在）；filter 支不受影响 → 证明 SymbolName 是外观符号选择子；全无/报错 → 符号须与阵营/关卡注册匹配或名字不对 |
| **T-MLB-02** | 克隆 ANZ Default app #47209 与 target #58909（连 Geo clone），只删 target.LevelBuildStateGeoDatabaseModification（或改指 #81095）；另克隆 filter app #58908 改指 State+Geo clone；默认与 P11==2 场景对比 | 若 State 只管动态状态，删后 FOB 仍在但施工/受损/占领等状态外观不更新；若 P11==2 本就 Geo-only，其表现应与删 State 后一致；无变化 → State 未被消费或 Default 不生效 |
| **T-MLB-03** | 克隆 target #58909 + Geo #81097 + State #81096，从 clone target 删 `LevelBuildGeoDatabaseModification`（只留 State） | 预期无外观/不渲染/报错 → Geo 字段是「用 LevelBuild 画」的必需入口；仍显示 → 另有 fallback |
| **T-MLB-04** | 克隆 #94082 为 v'，把 Ranges `[15000,100000,5000000]`→`[1500,10000,50000]`；clone ANZ Default target+Geo 令 Descriptor→v'；与原版同场对比 | 预期近中远 LOD/几何简化/剔除距离按比例变化 → Ranges 驱动 LevelBuild 视图；无变化 → 单位/用途不同或未走此路径 |
| **T-MLB-05** | 克隆 #94082 为 v''：① 删 PropertyToken 的 `NiveauConstruction`、`BatimentDestroyed`；② 删 `NiveauDegat`；分别接 clone ANZ Geo.Descriptor | 预期对应状态（施工/摧毁/受损）的 LevelBuild 外观变化消失或不更新；无变化 → PropertyToken 不是逐项绑定或未在此路径消费 |
| **T-MLB-06** | A：clone #94082 把 Modes `[19,20,24]`→`[19]` 或 `[19,20,24,25]`；B：FxMode 32768→0、MaskDestroyed 2→0、KeepGeometryMask 4→0；C：clone State #81096，Mode 2048→0/4096、HierarchyTag 1→2、Undoable→False | 预期部分组合让 FOB 在特定视距/场景不画或状态丢失/残留（位掩码/场景模式语义）；无变化 → 可忽略或未生效 |
| **T-MLB-07** | clone ANZ Default target+Geo，把 Geo.DefaultMultiRenderTypeMaterialPack 从 TRAN[97] 改 TRAN[90]/[98]；另把 State 两个 proxy 92/96 改 100/107（n.trans 名为 LevelBuildStateGeoDatabaseProxy / LevelBuildSymbolDatabaseProxy）并同步 #94082 的两个 proxy；每步只动一个 clone | 换包/换 TRAN 改变外观或加载 → 字段真按 TRAN 解析（现值可能是字段专属 token）；无变化/报错 → 现值为占位/旧下标 |
| **T-MLB-08** | 克隆 ANZ selector #34313 与两分支 app：A Default 改指 Geo-only clone；B filter 改指 State+Geo clone；C 两支 app 相同；在 P11=1 / P11=2 / 默认场景（军械库、战斗、部署）观察 | 反推 P11==2 与默认分支各在哪些场景用；验证「State 只在默认分支」；判定 filter 是否覆盖 Default |
| **T-MLB-09** | 测试档里不 clone 直接改 #94082.JobPriority 500→1 或 Ranges 变小，观察 23 座 FOB | 预期 23 座全变 → 实证 #94082 被 46 个 Geo 共用、必须 clone；只有某国变 → 另有 descriptor |
| **T-MLB-10** | 克隆 FOB_ANZ #20835，把 clone 的 ApparenceModel selector.Default 分支 GfxDescriptor 指向 UnitBarycentre 的 TGfxDescriptor #113507，或删除 GfxDescriptor 字段 | 预期 FOB 失去 LevelBuild 外观/回退空/报错 → 本类只负责 LevelBuild 外观，没有 Depiction 备用链 |

## 10. 未知项（open questions）

1. **LevelBuild 的运行期机制**：本类是修改关卡级 `TLevelBuildGeoDatabase` 的条目，还是只为该单位建 `TUnitLevelBuildViewInstance`（`TUnitLevelBuildInstanceManager`/`TUnitLevelBuildViewDescriptor`）？`GeoDatabaseModification` 与 `StateGeoDatabaseModification` 的职责边界（符号/几何 vs 施工/受损/占领状态）无实测。
2. **ParamId 11 的 1/2 是什么上下文**：本类里 P11==2 去掉 State 修改（同时 P11==2 才有 GhostManager、TypeUnit 走瘦身件）；不能判定 P11==2 是军械库、ShowRoom、部署预览还是战斗。
3. **SymbolName 的符号库**：23 个 `<前缀>_BatimentDepot` 条目/几何本体不在 everything.ndfbin（EXE 有 `MapConstanteLevelBuild.NdfBin`、`LevelBuildDirectory`、`TDecorsHabilleur.SymbolDatabases`）；符号是否存在、能否新增/跨阵营借用、与地图 `TLevelBuildGeoDatabase` 的关系未核。
4. **TRAN 原值的编码**：Geo.pack（97）、State 的 proxy（92/96）、#94082 的 Symbol/State/ImposteurSystemProxy（96/92/102）经 n.trans 解析成与字段名无关的旗帜/CameraMoverManager 名。是字段专属 enum token、旧版本下标还是占位？WSD 的 `LevelBuildStateGeoDatabaseProxy` 是 `$/M3D/Scene/LevelBuildStateGeoDatabaseProxy`，与当前 raw 不同。正确可写的 TRAN 值未知。
5. **#94082 的字段语义与单位**：Modes [19,20,24]、FxMode 32768、Ranges [15000,100000,5000000]、MaskDestroyed 2、KeepGeometryMask 4、QuantizationRange (100000×3)、ZToken 'ZMobile'、JobPriority 500、CaseInfoKey ModelQuality、Camera/World。Ranges 是 cm/m/引擎单位？各 Modes 位是什么？未测。
6. **PropertyToken 的 7 个状态名**分别驱动什么外观；为何要配 Mode=2048；EXE 字符串有 NiveauDegat/NiveauDestruction/BatimentDestroyed/NiveauProduction/NiveauCapture，但找不到 NiveauConstruction。
7. **State 的 Mode=2048、LevelBuildHierarchyTag=1（与 #94082 同值）、Undoable=True** 的语义；为何每个 FOB 各一份内容相同的 State 而不共享；删掉它是否就等于 filter 分支行为，未测。
8. **TUnitLevelBuildInstanceManager::Update / GraphicJobSubSet / OtherJobSubSet / AsynchronousTicketCalculSelectionContent/GeometryContent/FXContent** 说明 LevelBuild 有 Selection/Geometry/FX 三种异步计算；Selection 是否与 `TSelectionModuleDescriptor`/selector 的 Selection 相关、JobPriority 500 的优先级语义未知。
9. **EXE 反射的 MaxMidSize、SortPrecision、Sliders、UseSliders** 不在 NDF 18 属性里；它们与本类/描述符的运行期关系未知。
10. **Default 与 filter 的 Geo 内容相同却各自一份**——为什么不做成一个共享对象？是生成器为每分支各建一份，还是刻意留待以后分别编辑？
11. **符号前缀与 MotherCountry/单位名至少 7 处不一致**（DK→DNK/DAN、CHINE→CHI、CZ/TCH、FR→FRA、OTAN→US、RFA→Ger、Varsovie→URSS）：命名历史还是美术资源按国家/语言组的映射？
12. **为何 FOB 用 TUniteDescriptor 且走 GfxDescriptor 而非 Depiction**：是否因为 FOB 作为关卡静态建筑重用地图 BatimentDepot 符号并在 LevelBuild 状态库动态改状态（施工/占领/摧毁）？推测未证。
13. **TLevelBuildFXEntryRemapper 的 key/value 是否真在 FOB 上触发**；`#102815` 的 8 条子集是否 GraphicOption 画质分支？

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式）
- `data/reports/schema_reference.json` → `TGfxDescriptorModifyLevelBuild`（objects 46；2 props used 46/46 与 23/46）、`TGfxLevelBuildGeoDatabaseModification`（46/3）、`TGfxLevelBuildStateGeoDatabaseModification`（23/6）、`TUnitLevelBuildViewDescriptor`（1/18）、`TLevelBuildFXEntryRemapper`（2/1）
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py`（本轮只读重算；统计脚本在 %TEMP%）
- `docs/modules/03-visual.md` L60–63（旧浅层底稿：GfxDescriptor=47 = 46 ModifyLevelBuild + 1 TGfxDescriptor）
- `docs/UNIT_SCHEMA.md` L106、L344–345、L369、L545
- `docs/modules/deep/TApparenceModelModuleDescriptor.md` §3.6（L97–105）、§4.1（L129–143）
- `docs/modules/deep/TModuleSelector.md` §3（L83–97，P11 未钉死、FOB P11=2 切 Geo-only）
- `docs/modules/deep/TModuleSelectorFilter.md` §5.3（L172–175）
- `docs/modules/deep/TDepictionDescriptor.md`（T-34 的 Depiction/LOD 链）
- `docs/NDF_DATA_GRAMMAR.md` L33、L80
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7 / §4.5（外观链与资源线；无 LevelBuild 专条）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:236`
- `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md:60–79`
- `archive/research/rd_mod-src/development/docs/combat_map_creation.md:213`
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:316–320`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`
- `archive/shelved/bigmek_data/schema/field_docs.json`
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md` L230–235
- `archive/shelved/reverse_engineering/re_rtti.txt` L5769–5771、L5875–5878、L5080–5108、L11577–11592、L9941–9945
- `data/orig/WarGame3.exe.orig` 字符串 @22611156–22611480、@22996588、@22903524、@22269504、@22928504、@22584192–22585564
- https://github.com/dninemfive/ndf-parse-csharp （web_search 命中的通用 NDF 解析器，无本类字段说明）
- web_search 2026-12-21 关键词：`TGfxDescriptorModifyLevelBuild`、`LevelBuildStateGeoDatabaseProxy`、`UnitLevelBuildViewDescriptor`、`LevelBuildGeoDatabaseModification`、Wargame Red Dragon FOB construction preview modding、`BatimentDepot` —— 无字段级社区/官方文档命中
