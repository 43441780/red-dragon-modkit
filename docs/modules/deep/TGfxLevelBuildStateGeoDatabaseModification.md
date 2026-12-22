# TGfxLevelBuildStateGeoDatabaseModification · FOB 关卡建造状态地理数据库修改

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-levelbuildstate` · 状态 **needs_test** · 置信度 **推测**
> 结构、23 个实例、6 个声明属性、值分布、入边/引用/共享全部为本轮只读重算；运行时语义是推断，未启动游戏、未改 NDF。
> 机器可读版：[`data/modules/deep/TGfxLevelBuildStateGeoDatabaseModification.json`](../../../data/modules/deep/TGfxLevelBuildStateGeoDatabaseModification.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 30,362 字符串 / 16,219 TRAN）、`data/reports/schema_reference.json`、只读 EXE/RTTI、原版 `mapconstante.ndfbin` 副本。编辑器验证只在 `%TEMP%` 的项目副本上做。

## 0. 一句话

**23 座 FOB（`Building_FOB_*`）在 `TGfxDescriptorModifyLevelBuild` 的 Default 分支上独有的「LevelBuild 状态地理数据库修改」叶对象**：6 个字段全是标量/TRAN（`Undoable=True`、State proxy `TRAN[92]`、`SymbolName=<国>_BatimentDepot`、Symbol proxy `TRAN[96]`、`Mode=2048`、`LevelBuildHierarchyTag=1`），**无任何 ObjectReference 出边**；只被 23 个 Default 分支描述符引用（各入度 1），与 **46 个 Geo 修改 = 23 座 FOB × 2 条分支**逐个配对，是 Default 比 P11==2 filter 多出来的那一半。

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | 一个无 debug 名、无方法体的数据叶对象；`TGfxDescriptorModifyLevelBuild.LevelBuildStateGeoDatabaseModification` 的 23 个目标之一；不是模块、不是网格、不是升级 |
| 声明 / 实例 | 6 个声明属性，23 个实例（类索引 192，属性 id 1127–1132）；6 字段全填充，无缺省 |
| 值分布 | `Undoable=True`×23；State proxy `92`×23；Symbol proxy `96`×23；`Mode=2048`×23；`LevelBuildHierarchyTag=1`×23；`SymbolName` 23 个不同值（字符串索引 20202–20224） |
| 谁引用它 | **只有** `TGfxDescriptorModifyLevelBuild.LevelBuildStateGeoDatabaseModification`（23 条、23 个不同源、每个 State 入度 1）；无其它类/字段 |
| 它引用谁 | **没有任何 ObjectReference**；只有 2 个 TRAN token 与 1 个 TableString（语义参照见 §3/§5） |
| 46 = 23×2 的关系 | 23 个 Default 描述符 = State + Geo；23 个 P11==2 filter 描述符 = 仅 Geo。State 23 个只在 Default；每个 State 的 Geo 兄弟 id 恰为 **state+1**（81096/81097 … 81166/81167） |
| 共享 | 23 个 State 各自入度 1（**不共享**）。共享在下层：`TUnitLevelBuildViewDescriptor #94082`（入度 46，全来自 Geo.Descriptor）、`TLevelBuildFXEntryRemapper #102814/#102815`（各 1）、Condition `#47303`（2,229 个 filter 使用） |
| 单位可达 | 23 座 FOB 每座可达 1 个 State（`Building_FOB_ANZ #20835` BFS 107 个对象）；其余 2,618 个 TUniteDescriptor 不用 |
| T-34 | 0 个本类（#19914 BFS 295 个对象）；但 T-34 外观链经 `TCosmeticStateDBWriterOperatorDesc #59334` 与 `TActionCall #81188` 使用了**同一个 proxy 服务**的另一面（§4.2） |
| 最大坑 | TRAN 92/96 在 `n.trans` 里是国旗名 YUG/NOR，而 `trans[100]/[107]` 才叫 `LevelBuildStateGeoDatabaseProxy/LevelBuildSymbolDatabaseProxy`（只被 TActionCall 用作 Action）；别对调、别改共享 `#94082`；别把 LevelBuild 当等级 |

## 1. 对象图里的位置（ANZ 例）

```text
Building_FOB_ANZ #20835  (TUniteDescriptor, Category=8, Factory=3, Modules['ApparenceModel'] → TModuleSelector)
 └ TModuleSelector #34313  (ControllerName='MainApparenceController')
    ├ Default → TApparenceModelModuleDescriptor #47209  (PickableObject=True, GfxDescriptor=#58909)
    │            └ TGfxDescriptorModifyLevelBuild #58909
    │                 ├ LevelBuildStateGeoDatabaseModification → TGfxLevelBuildStateGeoDatabaseModification #81096
    │                 │      {Undoable=True,
    │                 │       LevelBuildStateGeoDatabaseProxy=TRAN[92],
    │                 │       SymbolName="ANZ_BatimentDepot",
    │                 │       LevelBuildSymbolDatabaseProxy=TRAN[96],
    │                 │       Mode=2048,
    │                 │       LevelBuildHierarchyTag=1}
    │                 │      （无任何 ObjectReference；无 ClassNameForDebug）
    │                 └ LevelBuildGeoDatabaseModification → TGfxLevelBuildGeoDatabaseModification #81097
    │                        {SymbolName="ANZ_BatimentDepot", Descriptor=→ #94082, DefaultMultiRenderTypeMaterialPack=TRAN[97]}
    └ Selection[0] → TModuleSelectorFilter #47208  {Condition=→ #47303 ParamId 11 == 2, Descriptor=→ #47208 的 app #58908}
                       └ TApparenceModelModuleDescriptor #58908  (GfxDescriptor=#81095)
                            └ TGfxDescriptorModifyLevelBuild #81095
                                 └ LevelBuildGeoDatabaseModification → TGfxLevelBuildGeoDatabaseModification #94081
                                       {SymbolName="ANZ_BatimentDepot", Descriptor=→ #94082, DefaultMultiRenderTypeMaterialPack=TRAN[97]}
                                       ↑ 这条 P11==2 分支没有 LevelBuildStateGeoDatabaseModification（属性不存在）
```

- State 只在 **Default** 的 `TGfxDescriptorModifyLevelBuild` 上；filter 分支的对象只有 1 个属性（Geo）。
- 全库 46 个 `TGfxDescriptorModifyLevelBuild`：**23 个有 State+Geo（Default），23 个只有 Geo（filter）**。
- 这里的 `TModuleSelector` 是 23 座 FOB 的 `ApparenceModel` 包壳（同 `ControllerName='MainApparenceController'`），不是普通单位的裸模块；23 个 filter 的 Condition 都是**同一个** `#47303`。

## 2. 全库数据画像

### 2.1 类声明与 23 个实例

- 类索引 **192**；声明属性 6 个（id 1127–1132，顺序如下）；`schema_reference.json`：`objects=23`，每项 `used=23/total=23, fill=1.0`。
- 23 个实例 id（按 id 升序）：`81096, 81103, 81106, 81109, 81112, 81115, 81118, 81121, 81124, 81127, 81130, 81133, 81136, 81139, 81142, 81145, 81148, 81151, 81154, 81157, 81160, 81163, 81166`。
- 23/23 恰有 6 个属性；没有 `ClassNameForDebug` / `_ShortDatabaseName`，没有缺字段或额外字段的实例；**没有任何 ObjectReference**（out-edge = 0）。

| 字段 | 类型 | 填充 / 取值 |
|---|---|---:|
| `Undoable` | Bool | 23/23 = `True` |
| `LevelBuildStateGeoDatabaseProxy` | TransTableReference | 23/23 = raw **92**（n.trans 名 `CommonTexture_MotherCountryFlag_YUG`） |
| `SymbolName` | TableString | 23 个 distinct 值，各 1 次；字符串索引 20202–20224 连续 |
| `LevelBuildSymbolDatabaseProxy` | TransTableReference | 23/23 = raw **96**（n.trans 名 `CommonTexture_MotherCountryFlag_NOR`） |
| `Mode` | UInt32 | 23/23 = **2048** = 0x800（仅 bit11） |
| `LevelBuildHierarchyTag` | UInt32 | 23/23 = **1** |

除 `SymbolName` 外，23 个对象逐字段完全同值（没有对照样本）。

### 2.2 23 座 FOB 的完整映射

`selector` → `Default app→gfx` → **State** → `Default Geo`；`filter Geo` 是 P11==2 分支的兄弟 Geo。23 座 FOB 均 `TUniteDescriptor`（`Category=8`、`Factory=3`），id 连续 `20835–20857`。

| FOB (#id) | MotherCountry | selector | Default app→gfx | State | Default Geo | filter Geo | `SymbolName`（State = Default Geo） |
|---|---|---|---:|---|---:|---:|---:|---|
| Building_FOB_ANZ #20835 | ANZ | 34313 | 47209→58909 | **81096** | 81097 | 94081 | `ANZ_BatimentDepot` |
| Building_FOB_CAN #20836 | CAN | 34320 | 47216→58914 | **81103** | 81104 | 94087 | `CAN_BatimentDepot` |
| Building_FOB_CHINE #20837 | CHI | 34324 | 47220→58917 | **81106** | 81107 | 94088 | `CHI_BatimentDepot` |
| Building_FOB_CZ #20838 | TCH | 34328 | 47224→58920 | **81109** | 81110 | 94089 | `CZ_BatimentDepot` |
| Building_FOB_DK #20839 | DAN | 34332 | 47228→58923 | **81112** | 81113 | 94090 | `DNK_BatimentDepot` |
| Building_FOB_FIN #20840 | FIN | 34336 | 47232→58926 | **81115** | 81116 | 94091 | `FIN_BatimentDepot` |
| Building_FOB_FR #20841 | FR | 34340 | 47236→58929 | **81118** | 81119 | 94092 | `FRA_BatimentDepot` |
| Building_FOB_HOL #20842 | HOL | 34344 | 47240→58932 | **81121** | 81122 | 94093 | `HOL_BatimentDepot` |
| Building_FOB_ISR #20843 | ISR | 34348 | 47244→58935 | **81124** | 81125 | 94094 | `ISR_BatimentDepot` |
| Building_FOB_ITA #20844 | ITA | 34352 | 47248→58938 | **81127** | 81128 | 94095 | `ITA_BatimentDepot` |
| Building_FOB_JAP #20845 | JAP | 34356 | 47252→58941 | **81130** | 81131 | 94096 | `JAP_BatimentDepot` |
| Building_FOB_NK #20846 | NK | 34360 | 47256→58944 | **81133** | 81134 | 94097 | `NK_BatimentDepot` |
| Building_FOB_NOR #20847 | NOR | 34364 | 47260→58947 | **81136** | 81137 | 94098 | `NOR_BatimentDepot` |
| Building_FOB_OTAN #20848 | US | 34368 | 47264→58950 | **81139** | 81140 | 94099 | `US_BatimentDepot` |
| Building_FOB_POL #20849 | POL | 34372 | 47268→58953 | **81142** | 81143 | 94100 | `POL_BatimentDepot` |
| Building_FOB_RDA #20850 | RDA | 34376 | 47272→58956 | **81145** | 81146 | 94101 | `RDA_BatimentDepot` |
| Building_FOB_RFA #20851 | RFA | 34380 | 47276→58959 | **81148** | 81149 | 94102 | `Ger_BatimentDepot` |
| Building_FOB_ROK #20852 | ROK | 34384 | 47280→58962 | **81151** | 81152 | 94103 | `ROK_BatimentDepot` |
| Building_FOB_SA #20853 | SA | 34388 | 47284→58965 | **81154** | 81155 | 94104 | `SA_BatimentDepot` |
| Building_FOB_SWE #20854 | SWE | 34392 | 47288→58968 | **81157** | 81158 | 94105 | `SWE_BatimentDepot` |
| Building_FOB_UK #20855 | UK | 34396 | 47292→58971 | **81160** | 81161 | 94106 | `UK_BatimentDepot` |
| Building_FOB_Varsovie #20856 | URSS | 34400 | 47296→58974 | **81163** | 81164 | 94107 | `URSS_BatimentDepot` |
| Building_FOB_YUG #20857 | YUG | 34404 | 47300→58977 | **81166** | 81167 | 94108 | `YUG_BatimentDepot` |

- 所有 State 的 `SymbolName` 与其 Default Geo 的 `SymbolName` 23/23 相等；全库 `*_BatimentDepot` 字符串共 69 次 = State 23 + Geo 46，没有第三处。
- 符号名与单位名/国籍并非机械对应：`CHINE→CHI`、`DK(DAN)→DNK`、`FR→FRA`、`OTAN(US)→US`、`RFA→Ger`、`Varsovie(URSS)→URSS`、`CZ(TCH)→CZ`。

### 2.3 引用、共享、可达性

| 事实 | 数字 |
|---|---:|
| 全库 ObjectReference 入边 → 本类 | **23**，全部来自 `TGfxDescriptorModifyLevelBuild.LevelBuildStateGeoDatabaseModification`；23 个不同源、23 个不同目标，1:1 |
| 其它类/字段入边 | **0**（126,019 个对象递归扫 List/MapList/Map） |
| 本类 ObjectReference 出边 | **0** |
| 23 个 State 的入度 | 各 1（不共享） |
| `TGfxDescriptorModifyLevelBuild` 总数 | 46：23 个“Default，State+Geo” + 23 个“filter，仅 Geo” |
| `#94082` 入度 | **46**，全部 `TGfxLevelBuildGeoDatabaseModification.Descriptor`；全库仅 1 个 `TUnitLevelBuildViewDescriptor` |
| `#102814` / `#102815` 入度 | 各 1，均来自 `#94082`（`DefaultFxRemapper` / `MultiRenderTypeMaterialPackToFxRemapper{GraphicOption}`） |
| Condition `#47303` 入度 | 2,229 个 `TModuleSelectorFilter.Condition` 直接引用（含 FOB 的 23 个）+ 2 条复合条件 = 2,231 |
| TRAN 92 全库使用 | **27** = 本类 23 + `TCosmeticStateDBWriterOperatorDesc` 3 + `#94082.StateDatabaseProxy` 1 |
| TRAN 96 全库使用 | **24** = 本类 23 + `#94082.SymbolDatabaseProxy` 1 |
| TRAN 100 / 107 全库使用 | 各 **1**，分别是 `TActionCall #81188.Action` / `TActionCall #94194.Action`（不是字段同名项） |
| FOB_ANZ / FOB_YUG BFS | 各 107 个对象：本类 1、Geo 2、`TGfxDescriptorModifyLevelBuild` 2、`#94082` 1、remapper 2 |
| T-34 #19914 BFS | 295 个对象：本类 0、Geo 0、`TGfxDescriptorModifyLevelBuild` 0、`#94082` 0 |

### 2.4 与 `TGfxLevelBuildGeoDatabaseModification`（46 = 23×2）的关系

| | `TGfxLevelBuildStateGeoDatabaseModification`（本类） | `TGfxLevelBuildGeoDatabaseModification`（兄弟类） |
|---|---:|---:|
| 实例数 | **23** | **46** = 23 Default + 23 filter |
| 挂在哪些分支 | 仅 Default | Default 23 + filter 23 |
| 声明属性 | 6：`Undoable`、`LevelBuildStateGeoDatabaseProxy`、`SymbolName`、`LevelBuildSymbolDatabaseProxy`、`Mode`、`LevelBuildHierarchyTag` | 3：`SymbolName`、`Descriptor`、`DefaultMultiRenderTypeMaterialPack` |
| ObjectReference 出边 | **0** | 46 → `TUnitLevelBuildViewDescriptor #94082` |
| 共享的关键值 | proxy 92/96、hierarchy tag 1 与 `#94082` 的 `StateDatabaseProxy`/`SymbolDatabaseProxy`/`LevelBuildHierarchyTag` 同值 | `Descriptor`→`#94082`（46 个 Geo 共享）；`DefaultMultiRenderTypeMaterialPack`=TRAN[97] |
| 入边 | 23 条，全部 Default 描述符的 `LevelBuildStateGeoDatabaseModification` | 46 条，全部 46 个描述符的 `LevelBuildGeoDatabaseModification` |

- **配对关系**：每座 FOB 的 Default `TGfxDescriptorModifyLevelBuild` 同时有 State（state id）和 Geo（state+1）；P11==2 filter 的 `TGfxDescriptorModifyLevelBuild` 只有 Geo（如 ANZ #94081）。所以「46 = 23×2」是 **2 条分支 × 23 国**，不是 46 座不同 FOB；本类只有 23 个 = 每国 1 个（Default）。
- **不是共享的同一对象**：Default 的 Geo 与 filter 的 Geo 是两个不同对象，内容逐字段相同；State 只有 Default 有。State 与 Geo 之间没有指针，只靠**同名 SymbolName**对齐。
- **Default 比 filter 多什么**：多 State 这 6 个字段（可撤销 / StateGeoDatabaseProxy / SymbolDatabaseProxy / Mode / HierarchyTag），而 Geo 部分的 SymbolName、Descriptor #94082、pack TRAN[97] 完全相同。

## 3. 六个声明属性逐条

### 3.1 `Undoable`（Bool，23/23）

- **含义（推测）**：这条对 LevelBuild 状态地理数据库（和/或符号数据库）的修改可被撤销/回滚；全库**只有本类**有名为 `Undoable` 的属性（仅 23 个使用），没有第二处可类比。主角可能是放置撤销、关卡/地图编辑撤销或引擎内部回滚，静态数据不能定。
- **典型值**：23 个全 `True`；无 `False` 样本。
- **改法**：clone Default 的 app → GfxDescriptor → State 后改 `State.Undoable=False`，重接 `gfx.LevelBuildStateGeoDatabaseModification`；见 T-GLBSTATE-02。未测前别当作「FOB 是否可撤销部署」的官方开关。

### 3.2 `LevelBuildStateGeoDatabaseProxy`（TransTableReference，23/23）

- **含义（推测）**：LevelBuild 状态地理数据库代理的 token；引擎有 `TLevelBuildStateGeoDatabaseProxy` 类型（RTTI 5088），同名字段也出现在 `TCosmeticStateDBWriterOperatorDesc`，同值字段还有 `TUnitLevelBuildViewDescriptor.StateDatabaseProxy`。它最可能指向 mapconstante 中的 `TLevelBuildStateGeoDatabase`（稀疏空间状态库，`FileName='DatasMap:/Output/Output.sdb'`、`TestSSDBEvtName='Test::SparseSpatialStateDatabase'`）。
- **典型值**：23/23 = raw **92**。`n.trans[92]='CommonTexture_MotherCountryFlag_YUG'`（schema_reference 的 samples 也显示这个名字）。**不等于**南斯拉夫国旗/涂装；见 §5。
- **改法/坑**：别按 n.trans 字面换旗帜。`unit_editor` 的 `$tran` 当前写 `CommonTexture_MotherCountryFlag_YUG` 才等于原值；写 `LevelBuildStateGeoDatabaseProxy` 会命中 `trans[100]`（当前只被 `TActionCall #81188.Action` 使用）。token 实验见 T-GLBSTATE-06。

### 3.3 `SymbolName`（TableString，23/23）

- **含义**：LevelBuild 符号名，文本而非哈希，形如 `<CODE>_BatimentDepot`（该国的 FOB/仓库建筑符号）。State 用它在状态库/符号库里指定修改对象；同 FOB 的 Default Geo 也叫同一个名字（23/23）。全库除本类 23 次 + Geo 46 次外没有 `*_BatimentDepot` 字符串，**符号本体不在 everything.ndfbin 里**（应在 map/scene 的 LevelBuildSymbolDatabase / `.sdb` 类资产）。
- **典型值**：23 个 distinct（按字符串索引 20202–20224 连续）：`ANZ_BatimentDepot`、`CAN_BatimentDepot`、`CHI_BatimentDepot`、`CZ_BatimentDepot`、`DNK_BatimentDepot`、`FIN_BatimentDepot`、`FRA_BatimentDepot`、`HOL_BatimentDepot`、`ISR_BatimentDepot`、`ITA_BatimentDepot`、`JAP_BatimentDepot`、`NK_BatimentDepot`、`NOR_BatimentDepot`、`US_BatimentDepot`、`POL_BatimentDepot`、`RDA_BatimentDepot`、`Ger_BatimentDepot`、`ROK_BatimentDepot`、`SA_BatimentDepot`、`SWE_BatimentDepot`、`UK_BatimentDepot`、`URSS_BatimentDepot`、`YUG_BatimentDepot`。
- **改法**：三处同改（Default State、Default Geo、filter Geo，同 FOB）；不要从 `Building_FOB_*` 单位名或 `MotherCountry` 机械拼（至少 7 处例外，见 §2.2）；schema_reference 的 samples `20202/20203/20204` 是字符串表索引，不是值；先用 23 个已知符号；未知字符串/小写变体未测（T-GLBSTATE-05）。

### 3.4 `LevelBuildSymbolDatabaseProxy`（TransTableReference，23/23）

- **含义（推测）**：LevelBuild 符号数据库代理 token（引擎 `TLevelBuildSymbolDatabaseProxy`，RTTI 5089；同值字段还有 `TUnitLevelBuildViewDescriptor.SymbolDatabaseProxy`）。推测用它在符号数据库中按 `SymbolName` 定位/登记该 FOB 建筑符号。
- **典型值**：23/23 = raw **96**；`n.trans[96]='CommonTexture_MotherCountryFlag_NOR'`。全库 24 次使用 = 本类 23 + `#94082.SymbolDatabaseProxy` 1。名为 `LevelBuildSymbolDatabaseProxy` 的 `trans[107]` 条目只被 `TActionCall #94194.Action` 用（带 `parVehicleWidth/parVehicleLength` 参数、经 `TActionDescriptorLaunchEffetOnSousMobile #81249` 的 `Fx_Eau` 链），说明该名字确属符号库服务，但不是此字段的现值。
- **改法/坑**：不要把 96“修正”为 107；只 clone State 做 token 实验（T-GLBSTATE-06）；若要与视图层 `#94082.SymbolDatabaseProxy` 保持一致，还要 clone `#94082` 同改（T-GLBSTATE-08），二者没有指针绑定。

### 3.5 `Mode`（UInt32，23/23）

- **含义（推测）**：模式值；全库名为 `Mode` 的属性**仅本类**声明（1131），无第二处可类比。`2048 = 0x800`（仅 bit11 置位），推测是状态库修改的模式位/枚举，**不是**数量、不是 `#94082.Modes` 列表、不是 `FxMode`。
- **典型值**：23/23 = `2048`。
- **改法**：保持原值最安全。探语义时 clone State，依次试 `0 / 1 / 4096 / 6144`（T-GLBSTATE-03），别混淆 `#94082.Modes=[19,20,24]`（List）与 `FxMode=32768`。

### 3.6 `LevelBuildHierarchyTag`（UInt32，23/23）

- **含义（推测）**：LevelBuild 层级标签/层号。全库只有本类（23 个全 1）与 `TUnitLevelBuildViewDescriptor #94082`（也 1）有这个声明属性（1132/1286）。引擎字符串有 `LevelBuildHierarchyTag`、`LevelBuildLayer`、`LevelBuildItemsCreated`、`DoNotExportInLevelBuildHierarchy`；它应选择/标记关卡构建场景层级的某一层，不是 view 的 `Modes` 19/20/24。
- **典型值**：23/23 = `1`；`#94082.LevelBuildHierarchyTag` 也是 `1`。
- **改法**：clone State 与 `#94082` 分别做「只 State 改 2」「两者同改 2」「只 `#94082` 改 2」三组对照（T-GLBSTATE-04）；同值不等于有指针绑定。

## 4. LevelBuild 子系统的上下文证据

### 4.1 地图级 `TLevelBuildStateGeoDatabase`（原版 mapconstante）

`data/orig/_ndfL_131544.orig` 抽出的原版地图 `pc\ndf\patchable\map\_2x2_port_wonsan\mapconstante.ndfbin` 里有本类名称对应的数据库实例（只读解析）：

| 实例 | 字段 |
|---|---|
| `TLevelBuildGeoDatabase #36` | `CaseSize=10000.0`；`WorldFloor→#23`；`WaterHeight=31948.798828125`；`AreaMin=(-34050,-34050,0)`；`AreaMax=(1344770,2000130,0)`；`VisibleAreaMax=(1310720,1966080,0)`；`Proxy=TRAN[8] 'LevelBuild_Low'` |
| `TLevelBuildStateGeoDatabase #37` | `AreaMaxX=1966080.0`；`AreaMaxY=1966080.0`；`MaxResolution=100.0`；`MaxMemoryUsage=2000000`；`Proxy=TRAN[9] 'System'`；`WorldFloor→#23`；`FileName='DatasMap:/Output/Output.sdb'`；`TestSSDBEvtName='Test::SparseSpatialStateDatabase'`；`AutoCompress=True`；`AutoCompressCaseSize=81920.0` |

- 该图自己的 TRAN 表 `trans[15]='LevelBuildGeoDatabaseProxy'`、`trans[16]='LevelBuildStateGeoDatabaseProxy'`；这与 everything.ndfbin 的 raw 92/96 数值不同，**TRAN 下标按文件独立**。
- `TestSSDBEvtName='Test::SparseSpatialStateDatabase'`、`.sdb` 文件名、`AreaMax/MaxResolution/AutoCompress` 都是「稀疏空间状态数据库（按格存状态）」的硬证据，不是「等级解锁表」。
- 同组引擎类型：`TLevelBuildStateGeoDatabaseInitializer`、`TLevelBuildSymbolDatabase`、`TAbstractLevelBuildSymbolDatabase`、`TClusterInitialisationUpdateLevelBuildSymbolDatabase`、`TLevelBuildLayer`、`TStaticLevelBuildManager`、`DoNotExportInLevelBuildHierarchy`、`TDecorsHabilleurLevelBuild`、`TUnitLevelBuildInstanceManager::Update`。全指向关卡/场景静态构建（dressing）子系统。

### 4.2 同一个 proxy token 的更广使用：`TCosmeticStateDBWriterOperatorDesc`

- 全库 3 个：`#58994`（Radius=520.0）、`#59316`（Radius=390.0）、`#59334`（Radius=780.0）；三者 `Value=32`、`Mask=32`、`LevelBuildStateGeoDatabaseProxy=TRAN[92]`。
- 它们分别被 **330 / 545 / 384** 个 `TDepictionTemplate` 的 `Operators` 引用（共 1,259 条边）。`Value=32, Mask=32` 很像按位写状态（置 bit5），“写半径内某状态到状态地理数据库”——**推测**。
- T-34 `Unit_T34_85M #19914` 的 295 个可达对象里：**本类 0**，但有 1 个 `TCosmeticStateDBWriterOperatorDesc #59334`（在 T-34 的 `TDepictionTemplate #53658.Operators` 里），并有 `#53658.Actions['Fx_Cadavre_Sticker'] → TSequencingActionHappening #59005 → TActionCall #81188`，`Action=TRAN[100] 'LevelBuildStateGeoDatabaseProxy'`。
- 说明：`LevelBuildStateGeoDatabaseProxy` 这个 proxy 服务在普通单位的外观链也被广泛使用（状态写入），但**本类这 23 个 State 修改对象只属于 FOB 的 Default 分支**；不要把 T-34 的 proxy 使用误当成“T-34 有本类”。

### 4.3 TActionCall 里的同名 token（100 / 107）

| TActionCall | Action（raw → TRAN 名） | 上游 | 用途线索 |
|---|---|---|---|
| `#81188` | `100` → `LevelBuildStateGeoDatabaseProxy` | `TSequencingActionHappening #59005`（T-34 模板 `Actions['Fx_Cadavre_Sticker']`；全库 1,833 个模板引用 #59005） | 无参；像“触发一个状态地理数据库代理动作”，具体执行内容未知 |
| `#94194` | `107` → `LevelBuildSymbolDatabaseProxy` | `TActionDescriptorLaunchEffetOnSousMobile #81249.EffetToLaunch`（`SousMobile='Fx_Eau'`）→ `TSequencingActionHappening #59089`；反向可达 404 个模板 / 771 个单位 | `NamedParams={parVehicleWidth→#94191, parVehicleLength→#94192}`（TPinnableValue，`ExpectedType='float'`、InitialValue→#160 TConstantInteger）→ 符号数据库要车宽/车长参数 |

- 这直接证明引擎里存在**以 `LevelBuildStateGeoDatabaseProxy`/`LevelBuildSymbolDatabaseProxy` 命名的 Action token**（trans 100/107）。但字段里用的却是 raw 92/96（trans 名是旗帜）；这是一个无法从静态数据解开的编号疑云（§5）。
- `#94194` 的“车宽/车长”参数说明符号数据库很可能按单位外形尺寸取符号（footprint），也说明该服务被普通单位（水花相关链）使用。

### 4.4 RTTI / EXE 字段顺序

- RTTI：`TLevelBuildStateGeoDatabase`(5062)、`TAbstractLevelBuildSymbolDatabase`(5066)、`TLevelBuildGeoDatabase`(5075)、`TLevelBuildGeoDatabaseProxy`(5086)、`TLevelBuildStateGeoDatabaseProxy`(5088)、`TLevelBuildSymbolDatabaseProxy`(5089)、`TLevelBuildSymbolDatabase`(5090)、非 Gfx 的 `TLevelBuildGeoDatabaseModification` 池(5080–5081)；`TGfxLevelBuildStateGeoDatabaseModification`(5769)、`TGfxLevelBuildGeoDatabaseModification`(5770)、`TGfxDescriptorModifyLevelBuild`(5771)；`TSelectionnableObjectProxyModifyLevelBuild`(5875)、`TGfxInstanceModifyLevelBuild`(5876)、`TGfxInstanceSelectionHelper<…>`(5877)；`TUnitLevelBuildView*`(11577–11584)。
- `data/orig/WarGame3.exe.orig` 偏移 **22611152** 起的字符串顺序：`TGfxLevelBuildStateGeoDatabaseModification` → `Undoable` → `LevelBuildStateGeoDatabaseProxy` → `SymbolName` → `LevelBuildSymbolDatabaseProxy` → `LevelBuildHierarchyTag` →（下一类）`TGfxLevelBuildGeoDatabaseModification` → `Descriptor` → `DefaultMultiRenderTypeMaterialPack` → `TGfxDescriptorModifyLevelBuild` → `LevelBuildStateGeoDatabaseModification` → `LevelBuildGeoDatabaseModification`。与 NDF 属性顺序一致（`Mode` 字符串更早在别处，去重）。
- 偏移 **22584444** 起 `TLevelBuildStateGeoDatabase` 字段：`AreaMinX/AreaMinY/AreaMaxX/AreaMaxY/MaxResolution/MaxMemoryUsage/TestSSDBEvtName/AutoCompress/AutoCompressCaseSize`（实例还有 Proxy/WorldFloor/FileName）。
- 非 RTTI 的 LevelBuild 字符串还包括 `LevelBuildStateGeoDatabaseInitializer`、`TStaticLevelBuildManager`、`LevelBuildLayer`、`LevelBuildItemsCreated`、`DoNotExportInLevelBuildHierarchy`、`TClusterInitialisationUpdateLevelBuildSymbolDatabase`、`_gfx_instance.TGfxInstanceModifyLevelBuild` 等（见 §4.1）。

## 5. TRAN proxy token 的“双重名字”疑云

| raw | `n.trans[raw]` | 谁在用（全库计数） |
|---:|---|---|
| 92 | `CommonTexture_MotherCountryFlag_YUG` | `TGfxLevelBuildStateGeoDatabaseModification.LevelBuildStateGeoDatabaseProxy` ×23；`TCosmeticStateDBWriterOperatorDesc.LevelBuildStateGeoDatabaseProxy` ×3；`TUnitLevelBuildViewDescriptor.StateDatabaseProxy` ×1 |
| 96 | `CommonTexture_MotherCountryFlag_NOR` | `TGfxLevelBuildStateGeoDatabaseModification.LevelBuildSymbolDatabaseProxy` ×23；`TUnitLevelBuildViewDescriptor.SymbolDatabaseProxy` ×1 |
| 97 | `CommonTexture_MotherCountryFlag_JAP` | `TGfxLevelBuildGeoDatabaseModification.DefaultMultiRenderTypeMaterialPack` ×46 |
| 100 | `LevelBuildStateGeoDatabaseProxy` | `TActionCall #81188.Action` ×1（T-34 的 Fx_Cadavre_Sticker 链） |
| 107 | `LevelBuildSymbolDatabaseProxy` | `TActionCall #94194.Action` ×1（Fx_Eau / parVehicleWidth/parVehicleLength 链） |

- 字段同名（`…StateGeoDatabaseProxy` / `…SymbolDatabaseProxy`）的所有 26 + 23 个对象都一致地用 **92 / 96**；同名的 trans 条目 **100 / 107** 只出现在 TActionCall 的 Action 里。也就是说：**“按字段语义用”= 92/96，“按名字字面用”= 100/107**，二者都自洽且都存在。
- 可能解释（都未证）：这些字段值是“字段专属 token/旧下标”；或 `n.trans` 只是标识符表的字面，引擎的运行时名字表跟编译表的顺序不同；或这些值是“实例 id”而非名字 id。**不能凭 n.trans 把 92 当南斯拉夫国旗、把 97 当日本涂装；也不能凭字段名就把 92 改成 100。**
- 实操结论：照抄 raw（编辑器里写 `$tran:'CommonTexture_MotherCountryFlag_YUG'` / `'…NOR'`）；要验证 token 语义，跑 T-GLBSTATE-06（92→100、96→107、组合、只 clone #94082 等）。
- 另外，字段 `StateDatabaseProxy=92`、`SymbolDatabaseProxy=96`、`LevelBuildHierarchyTag=1` 与 `TUnitLevelBuildViewDescriptor #94082` 的同名字段一致；这不是指针，只是同值。`#94082` 的 `ImposteurSystemProxy=102(CameraMoverManager)` 也与名字 `ImposteurSystemProxy`（trans[114]）不对应，同样是该现象的旁证。

## 6. 怎么用 / 怎么改

1. **确认目标是 FOB**：23 座 `Building_FOB_*`（#20835–#20857，`Category=8`）的 `ApparenceModel` 是 `TModuleSelector`（`MainApparenceController`）。State 只在 `selector.Default → TApparenceModelModuleDescriptor(#47209…) → GfxDescriptor → TGfxDescriptorModifyLevelBuild(#58909…) → LevelBuildStateGeoDatabaseModification → State(#81096…)` 上；`Selection[0]`（共用 #47303，ParamId 11==2）那支只有 Geo。
2. **编辑通道（只在 %TEMP% 副本）**：`copy data/editor/project.json → core\unit_editor.py --project <tmp> import-unit Building_FOB_ANZ`。本轮实测：`imported Building_FOB_ANZ: +75 modules, units=2, external=4`，副本含 `tgfxlevelbuildstategodatabasemodification_81096`（6 props 齐全）、`tgfxlevelbuildgeodatabasemodification_81097/_94081`、`tgfxdescriptormodifylevelbuild_58909/_81095`、`tunitlevelbuildviewdescriptor_94082`、`tlevelbuildfxentryremapper_102814/_102815`。原 `data/editor/project.json` 无 FOB、无本类模块。
3. **克隆顺序**：`clone-module` 只复制对象自身 props、引用仍指原对象，所以改哪层 clone 哪层并逐层重接：clone Default app → clone GfxDescriptor → clone State → 用 `set` 把 gfx.`LevelBuildStateGeoDatabaseModification` 指向新 State → app.`GfxDescriptor` 指新 gfx → selector.`Default` 指新 app。若同时改 `SymbolName`，还要 clone Default Geo 与 filter 的 app/gfx/Geo（#58908→#81095→#94081 等），并重接 `filter.Descriptor`，把三处 `SymbolName` 对齐。
4. **各字段**：`Undoable` True→False、`Mode` 2048→其他、`LevelBuildHierarchyTag` 1→其他、两个 proxy 换 token —— 只 clone State 后代改；想同时改视图层的 proxy/tag，就 clone 唯一 `#94082` + 两个 remapper 同改，并把该 FOB 两条 Geo 的 `Descriptor` 指过去（State 与 #94082 无指针，是否必须同改未知）。
5. **不要就地改共享对象**：#94082（入度 46）、#102814/#102815（各 1）、Condition #47303（2,229 个 filter）。也不要改 TRAN 表。要“去掉 State”：在 clone 的 gfx 上删掉 `LevelBuildStateGeoDatabaseModification` 属性（Default 变 Geo-only），或把 Default.GfxDescriptor 临时指到 filter 的 #81095；后果未测。
6. **TRAN 的写法**：unit_editor 里 `$tran` 按当前字符串写：State 的 `LevelBuildStateGeoDatabaseProxy` = `CommonTexture_MotherCountryFlag_YUG`、`LevelBuildSymbolDatabaseProxy` = `CommonTexture_MotherCountryFlag_NOR`；不要写 `LevelBuildStateGeoDatabaseProxy`/`LevelBuildSymbolDatabaseProxy`（那会命中 trans 100/107，当前只给 TActionCall 用），除非做 T-GLBSTATE-06。
7. **符号选值**：从 23 个已知 `*_BatimentDepot` 中挑；别从 `Building_FOB_*` 名称或 `MotherCountry` 机械拼（§2.2 例外表）。everything.ndfbin 里没有符号定义；写未知字符串/大小写变体前先跑 T-GLBSTATE-05。

## 7. 坑

1. **不是模块、不是可挂载对象**：无 `ControllerName`、无模块槽，只能作为 `TGfxDescriptorModifyLevelBuild.LevelBuildStateGeoDatabaseModification` 的值（23/23 入边）。不要塞进 `TUniteDescriptor.Modules` / `TApparenceModelModuleDescriptor.GfxDescriptor`；“ObjectReference 类型”不等于“可挂模块”。
2. **只有 FOB 的 Default 分支有**：P11==2 filter 的 gfx **完全没有**这个字段（不是空引用/空 List）；缺字段是原版正常态。
3. **别和兄弟类混**：`TGfxLevelBuildGeoDatabaseModification` 是 46 个（Default + filter 各 23，3 字段）；本类 23 个（仅 Default，6 字段）。State 的 Default Geo 兄弟 id 恰为 state+1。
4. **“LevelBuild / 等级建造”是误译**：应是关卡/场景静态构建（level dressing）。RTTI：`TLevelBuildStateGeoDatabase`、`TLevelBuildGeoDatabase`、`TLevelBuildSymbolDatabase`、`TLevelBuildStateGeoDatabaseInitializer`；mapconstante 中有 `CaseSize=10000`、`WaterHeight=31948.8`、`AreaMin/Max`；引擎字符串有 `TStaticLevelBuildManager`、`LevelBuildLayer`、`DoNotExportInLevelBuildHierarchy`。不是单位等级、不是升级解锁。
5. **TRAN 双重命名陷阱**：字段 raw 92/96 的 `n.trans` 是 `…YUG`/`…NOR`；trans 100/107 的名字才叫 `LevelBuildStateGeoDatabaseProxy`/`LevelBuildSymbolDatabaseProxy`，却只被 TActionCall 用作 Action。别对调、别改成 100/107；编辑器里写当前 `$tran` 字符串才是原值。
6. **TRAN 下标按文件独立**：mapconstante 自己的 `trans[16]` 才是 `LevelBuildStateGeoDatabaseProxy` / `[15]` 是 `LevelBuildGeoDatabaseProxy`（且 proxy 是 `System`）；不要跨 NDF 文件比较或抄 92/96。
7. **共享点在下层**：23 个 State 各自入度 1（不共享）；`#94082`（入度 46，全来自 Geo.Descriptor）、`#102814/#102815`（各 1）、Condition `#47303`（2,229 个 filter 直接引用，总入度 2,231）才是共享件。直接改一个 State 只影响 1 座 FOB；改 #94082/#47303 会波及一片。
8. **#94082 与 State 只是同值，不是绑定**：StateDatabaseProxy=92 / SymbolDatabaseProxy=96 / HierarchyTag=1 与 #94082 的字段同名同值，但 State 没有 ObjectReference 指向 #94082。只 clone #94082 改这些会怎样未知；做实验要分组、克隆 State 和 #94082。
9. **不要就地改共享对象**：#94082 全库唯一且被 46 个 Geo 指向；#47303 被 2,229 个 filter 用；两个 remapper 各 1 入边。要测就 clone（#94082 连两个 remapper 一起 clone），再重接 `Geo.Descriptor` 和 `Condition`。
10. **没有方差**：23 个除 SymbolName 全同（Undoable=True×23、proxy92×23、proxy96×23、Mode=2048×23、tag=1×23）；没有对照、没有缺省/缺字段实例。所有数值语义只能靠实验，别把 2048/1 当已证明参数。
11. **不要按名字牵强对应**：`Undoable` ≠ FOB 是否可撤销部署；`Mode` ≠ `#94082.Modes [19,20,24]` / `FxMode 32768`；`LevelBuildHierarchyTag` ≠ `TTypeUnitTag` 等 Tag 字段。三个名字在全库只出现在本类（其中 HierarchyTag 还出现在 #94082）。
12. **schema samples 是索引**：`SymbolName` 的 samples `20202/20203/20204` 是字符串表索引，不是值；真实值必须从 everything.ndfbin 解出 `<国>_BatimentDepot`。
13. **符号名不能机械拼**：CHINE→CHI、DK→DNK、FR→FRA、OTAN→US、RFA→Ger、Varsovie→URSS、CZ(TCH)→CZ 等例外；照 §2.2 表抄。
14. **SymbolName 三处联动**：Default State、Default Geo、filter Geo 同 FOB 要同值；只改 State 而 Geo 旧名 → 可能找不到符号或两分支不一致（未测）。
15. **State 没有 Descriptor / DefaultMultiRenderTypeMaterialPack**：视图参数 #94082、pack TRAN[97] 都是 Geo 的字段；反过来 Geo 没有本类 6 个标量。别在本类上找网格/相机/材质。
16. **T-34 用了同一 proxy 服务不等于本类可用于 T-34**：T-34 模板 #53658.Operators 有 `TCosmeticStateDBWriterOperatorDesc #59334`（TRAN[92]），`Fx_Cadavre_Sticker` → #59005 → `TActionCall #81188`（TRAN[100]）；但 T-34 的本类实例是 **0**。
17. **不要把实验手段当原版关系**：把 Default.GfxDescriptor 临时指到 filter 的 #81095、或在 clone gfx 上删 `LevelBuildStateGeoDatabaseModification`，都是测试手法；原版 Default 永远 State+Geo、filter 永远 Geo-only。
18. **clone-module 不会自动深拷贝引用**：只 clone State、不 clone 父 gfx/app 并重接，会出现“改了 clone 但 FOB 还指旧对象”的假象；逐层 clone、逐层重接，最后用 `show`/`tree` 核对引用。
19. **mapconstante 的 `TLevelBuildStateGeoDatabase` 只是数据库本体**：它带 `Proxy=System`、`FileName='DatasMap:/Output/Output.sdb'`；FOB 的 State 修改是否每张图都写入它、还是只在地图/关卡编辑器或离线工具用，未测。

## 8. 实验规格（全部 `not_run`，由 lead 的统一通道执行）

| id | what | 预期 / 判读 |
|---|---|---|
| **T-GLBSTATE-01** | 克隆 Building_FOB_ANZ 的 Default 外观链（app #47209→gfx #58909→State #81096/Geo #81097）；A 删除 gfx 的 `LevelBuildStateGeoDatabaseModification`（或把 Default.GfxDescriptor 临时指向 filter 的 #81095）；B 原样。在可部署 FOB 的地图里看预览/放置、取消撤销、建成、受损、被占、被毁并抓 log | A 与 B 某阶段外观/状态标记不同 → State 在实战被消费；全无差异 → 只影响地图 LevelBuild 工具/预览或可省 |
| **T-GLBSTATE-02** | 只改 `Undoable`：clone State（与父 gfx/app），True vs False。对比 FOB 放置撤销/取消建造/拆毁重建时状态是否回滚、残留、报错 | False 后某步撤销失效或状态残留 → Undoable 是状态写入的可撤销开关；无变化 → 另一上下文生效或占位 |
| **T-GLBSTATE-03** | clone State，`Mode` 依次 0、1、4096、6144（对照 2048），逐组只改 Mode，记录 FOB 生命周期外观/状态/日志 | 0 使效果消失、其它值部分生效/异常 → Mode 是模式位；全无变化 → 当前上下文不读或需其它条件 |
| **T-GLBSTATE-04** | clone State 与 #94082（含 #102814/#102815）：A 仅 State.HierarchyTag 1→2；B State 与 #94082 都改 2；C 仅 #94082 改 2。对比放置/关卡视图的层级、遮挡、状态 | 某组改变/报错 → tag 与状态视图层级相关，并可判 State 读自己还是 #94082；全不变 → 可能无消费者 |
| **T-GLBSTATE-05** | SymbolName：A 只把 State #81096 改 CAN（Geo 仍 ANZ）；B 三处同改 CAN（State#81096 / Default Geo#81097 / filter Geo#94081）；C 三处都改不存在的 `ZZZ_BatimentDepot`（另组小写 `anz_batimentdepot` 测大小写） | B 同步才看到 CAN → 必须三处同改；A 报错/破图 → 必须与 Geo 一致；C 测未知符号/大小写敏感性 |
| **T-GLBSTATE-06** | proxy token：clone State #81096 后 A 92→100；B 96→107；C 两者都改；D 只 clone #94082 把 StateDatabaseProxy/SymbolDatabaseProxy 改 100/107（State 留 92/96）；E State 的 92→102、96→93。对比 FOB 状态行为和报错 | A/B/C 若失效 → 92/96 是有效 token，旗帜名只是字面；若 100/107 反而生效 → 需重审。E 测 token 是否必须为 92/96 |
| **T-GLBSTATE-07** | 把 State 加回 P11==2 分支：clone filter gfx #81095 → 加 `LevelBuildStateGeoDatabaseModification` 指 clone State（ANZ 同名）；filter 用新 gfx。与基线对比何时命中该分支（幽灵预览/军械库/实战） | 若 P11==2 是幽灵/预览上下文，加回 State 可能让预览也写状态或报错；可反推原版只留 Geo 的原因。另见 T-GLBGEO-07 |
| **T-GLBSTATE-08** | 双向同步：clone State + #94082（含 remapper），A 只改 #94082 的 StateDatabaseProxy=100/SymbolDatabaseProxy=107（State 留 92/96）；B 只改 State 的 proxy（#94082 留 92/96）。看哪一步开始失效 | 改 #94082 即失效 → 以 view descriptor 的 proxy 为准；反之 → 读 State 自己的 token。可判定是否必须同值 |

## 9. 不确定项（open questions）

1. **State 修改到底做什么**：是向 `TLevelBuildStateGeoDatabase` 写入/删除/标记 `SymbolName` 对应空间格子的状态，还是只把符号登记进 `LevelBuildSymbolDatabase`？与 Geo 修改（Descriptor→视图）如何协同？
2. **Undoable / Mode=2048(0x800) / LevelBuildHierarchyTag=1 的语义**、单位、枚举/位定义：全库没有 Undoable/Mode 的第二处声明可对照，HierarchyTag 只在 #94082 也为 1；无源码/反编译。
3. **为什么只有 Default 有 State、P11==2 只有 Geo**：若 P11==2 是幽灵/放置预览上下文（GhostManager 只在该分支出现、TypeUnit 此时走瘦身件），是否为了预览不写状态库？ParamId 11 的 1/2 语义本身仍未证实。
4. **raw 92/96 与 trans[100]/[107] 的矛盾**：n.trans[92]=YUG/96=NOR，而 100/107 的名字才匹配；引擎按什么解析 token、是否要改、编辑器 round-trip 是否保持？见 §5。
5. **符号本体在哪里**：everything.ndfbin 中 `*_BatimentDepot` 只在 State/Geo.SymbolName 出现 69 次，无定义；是否在 map/scene 的 LevelBuildSymbolDatabase 或 `.sdb`？新符号要改哪些资产？大小写敏感吗？
6. **State 是否依赖 #94082 的 proxy / tag 配置**：State 无指针，只有同值；只 clone #94082 改或只改 State 会怎样？
7. **SymbolName 是否必须与 Geo 一致**：只改 State 或只改 Geo 是报错、无外观、还是各用各的？
8. **删除 State（Default 变 Geo-only）是否等价于 filter 分支行为**？Undoable=False、Mode 其它值时是残留、忽略还是崩溃？
9. **同一个 TRAN[92] 的 `TCosmeticStateDBWriterOperatorDesc`**（Radius 390/520/780、Value=32、Mask=32；330/545/384 个模板、T-34 也在用）写入的是什么字节/位？与本类 FOB State 修改是同一套 state geo DB 吗？
10. **`TLevelBuildStateGeoDatabase` 的 `TestSSDBEvtName='Test::SparseSpatialStateDatabase'` / `.sdb`** 像稀疏空间状态库；但 FOB 在实战部署时是否真的写它、或只在关卡编辑器/离线构建用，未测。
11. **为什么每座 FOB 各存一份除 SymbolName 外全同的 State，而不共享一个对象**？#94082 都有全库唯一共享件，这里故意不共享的原因未知。
12. **State 的 23 个对象与 `TGfxDescriptorModifyLevelBuild` 的 23 个 Default 分支精确对应**；但 `#94082` 只有 1 个（46 个 Geo 共用）。为什么视图可共享、State 不可共享？

## 10. 证据 / 来源（速查）

- `schema_reference.json` → 本类：`objects=23`、6 props（全 used=23/total=23、fill=1.0）、类索引 192、属性 id 1127–1132；samples 的 SymbolName 是字符串索引。
- 只读重算 `everything.ndfbin`：23 个 id 见 §2.1；值分布见 §2.1；入边 23（23 个不同 Default 描述符、每个 1 条）；出边 0；23 个 State 入度 1；`*_BatimentDepot` 69 次 = State 23 + Geo 46；字符串索引 20202–20224。
- 46 个 `TGfxDescriptorModifyLevelBuild` = 23（State+Geo）+ 23（仅 Geo）；23 个 State 的 Default Geo 兄弟 id 恰 state+1；Default 与 filter Geo 同名同值；`#94082` 入度 46 全部 Geo.Descriptor；`#102814/#102815` 入度各 1。
- 23 座 FOB 映射与 `SymbolName` 见 §2.2；FOB 单位 id 20835–20857（TUniteDescriptor、Category=8）。
- TRAN 计数：92→27（State 23 + Cosmetic 3 + ViewDescriptor 1）、96→24（State 23 + 1）、97→46（Geo pack）、100→1（TActionCall #81188）、107→1（TActionCall #94194）。`n.trans` 的名称与 `$tran` 编辑器写值见 §5。
- `TCosmeticStateDBWriterOperatorDesc` 3 个（#58994 Radius 520.0 / #59316 390.0 / #59334 780.0；Value=32、Mask=32、proxy TRAN[92]），被 330/545/384 个模板的 Operators 引用；T-34 模板 #53658 含 #59334，`Actions['Fx_Cadavre_Sticker']`→#59005→`TActionCall #81188`；T-34 BFS 295 对象：本类 0。
- `TActionCall #94194`（Action=107）：`TActionDescriptorLaunchEffetOnSousMobile #81249`（EffetToLaunch，#59089；SousMobile='Fx_Eau'）→ `parVehicleWidth/parVehicleLength` TPinnableValue #94191/#94192（ExpectedType float、InitialValue→#160 TConstantInteger）；反向可达 404 模板 / 771 单位。
- mapconstante 原版：`TLevelBuildGeoDatabase #36`（CaseSize 10000、WaterHeight 31948.7988、AreaMin/Max、VisibleAreaMax、Proxy LevelBuild_Low）、`TLevelBuildStateGeoDatabase #37`（AreaMax 1966080、MaxResolution 100、MaxMemoryUsage 2000000、FileName DatasMap:/Output/Output.sdb、TestSSDBEvtName Test::SparseSpatialStateDatabase、AutoCompress True、AutoCompressCaseSize 81920）；该图 trans[15]/[16]。RTTI 5062–5091, 5769–5771, 5875–5878, 11577–11584。
- EXE 22611152 起的字段顺序、22584444 起 TLevelBuildStateGeoDatabase 字段；非 RTTI 字符串 TStaticLevelBuildManager / LevelBuildLayer / DoNotExportInLevelBuildHierarchy / LevelBuildStateGeoDatabaseInitializer / TClusterInitialisationUpdateLevelBuildSymbolDatabase。
- 编辑器（只读副本）：`unit_editor.py --project <%TEMP%> import-unit Building_FOB_ANZ` → `+75 modules, units=2, external=4`，得到 `tgfxlevelbuildstategodatabasemodification_81096`（6 props）；原 `project.json` 只有 T-34 的 `tcosmeticstatedbwriteroperatordesc_59334`（proxy 名 YUG）与 `tactioncall_81188`（Action 名 `LevelBuildStateGeoDatabaseProxy`）。
- 旧 bigmek schema：23 objects / 6 props、visual_audio、units_using 23；`zh_labels.json` 自动直译标签（不是语义证据）。
- 社区/仓库检索：archive 全仓 grep 只有旧统计/RTTI/既有深档；WGRD Mod Toolkit `visuals.md` 无字段说明；rd_mod docs 只有地图 mapconstante 与 ParamId 11 未定名的记录；web_search（类名、字段名、类名全拼）无游戏相关权威页面。因此本档 `confidence=推测` 针对运行时语义；结构计数为确定。

**机器可读的完整 evidence/sources/tests 列表在 JSON 文件中（19 条 evidence、22 条 sources、8 个 tests、12 条 open_questions）。**
