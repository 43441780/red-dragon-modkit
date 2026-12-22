# TAirplaneModuleDescriptor · 飞机模块描述符（公司 Airplane 槽）

> 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 字段 / 引用 / 279 集合关系）
> EvacuationTime 语义来自字段名、TAirplaneConstantes 与 WARNO 同名字段旁证，**未实机**；tests 全部 `not_run`。
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）全库只读重算，2026-12-22。
> 配套 JSON：`data/modules/deep/TAirplaneModuleDescriptor.json`（完整证据、来源、6 条实验规格、12 条未决项）。
> 旧浅层：本类没有专节；`docs/UNIT_SCHEMA.md` L542 只有计数行（1 物体 / 2 字段）。

## 一句话

公司层 `Modules['Airplane']` 的唯一描述符：全库 **1 个对象 `#77121`**，只有 `ControllerName='AirplaneController'` 与 `EvacuationTime=8.0`；它被 **279 家固定翼公司的 `TUniteDescriptor` 直挂**（不经 selector），不在飞机单位上，也不是 `AttacheAeroport`。它与 279 个 `AttacheAeroport` 固定翼单位、279 个 `Label.IsPlane=True` 公司行、`StateEngine #91302`、`ModernWarfareOrderable #91303`、`UnitListCompany #77119` 完全同集合。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TAirplaneModuleDescriptor`，class_id **191** |
| 实例 | **1** 个：`#77121`（无 `ClassNameForDebug`、无 `_ShortDatabaseName`、无 `DescriptorId`、无 `InitStage`） |
| 声明属性 | **2** 个：`ControllerName`（TableString，prop 1122）、`EvacuationTime`（Float32，prop 1123） |
| 填充 | 2/2 属性都写：`ControllerName='AirplaneController'`（strings[19947]）、`EvacuationTime=8.0`（0x41000000） |
| 出边 | **0**（只有字符串 + 浮点，无子对象） |
| 入边 | **279** 条，全部来自 `TUniteDescriptor.Modules['Airplane']`；279 个不同公司、每个恰 1 条、**全部直挂 `#77121`** |
| 宿主 | 279 个 `Company_*`（`TUniteDescriptor`）；**0 个 `TUniteAuSolDescriptor` 单位** |
| 引用形态 | `Modules[3]{Airplane}` 直挂描述符；**0 个 selector** |
| 全库占比 | 279/2,227 公司 = **12.53%**；279/2,204 可玩 `TUniteAuSolDescriptor` 单位 = **12.66%** |
| 同集合（symdiff 全 0） | `AttacheAeroport` 单位 279、`Label.IsPlane=True` 公司行 279、`StateEngine #91302` 279、`ModernWarfareOrderable #91303` 279、`UnitListCompany #77119` 279 |
| T-34 | **无**：单位 `#19914`（25 槽）与公司 `#53657`（8 槽）都没有；Label `#87907` 也没写 IsPlane |
| 分布（经公司映射到单位） | Factory 7 = 264、Factory 12 = 15；UnitMovingType 全 6；23 国；ProductionYear 1952–1996（44 个值） |
| 槽 key vs 控制器 | 槽 key `'Airplane'`（strings[19187]）；`ControllerName='AirplaneController'`（strings[19947]）。别写混 |

## 2. 对象与全部字段

```text
TAirplaneModuleDescriptor #77121          （全库唯一实例；只有 2 个属性）
  ControllerName : TableString = "AirplaneController"   （prop_id 1122; strings[19947]）
  EvacuationTime : Float32 = 8.0                        （prop_id 1123; 0x41000000）
  （无 _ShortDatabaseName / ClassNameForDebug / DescriptorId / InitStage）
```

- `schema_reference.json`：`objects=1`；两个字段都 `used=1 / total=1 / fill=1.0`；sample 分别是 `"19947"` 与 `"8.0"`。**`"19947"` 是字符串表索引，不是值**；实际 `strings[19947]='AirplaneController'`。
- 类只声明 2 个属性（`docs/UNIT_SCHEMA.md` L542）；**没有** 别的可调参数（无速度、半径、间隔、容量、概率、开关）。`key_fields` 就是这两项。
- 没有 selector 包装：全库 10,918 个 `TModuleSelector` 中，没有任何一个 `ControllerName` 叫 `'AirplaneController'`；全库也只有这 1 个对象写这个名字。279/279 条的形态是公司 `Modules[3]{Airplane}` **直接**指向 `#77121`，所以 `/unit` 的 Airplane 行点进去应该直接是本描述符页（中间没有 Default）。
- `TravelDuration` 是 EXE 运行期才有的属性（+0x1C），**不在 NDF 的 PROP 表、不在 `n.strings`、没有实例写它**，见 §5；不要把它当作 NDF 字段。

### 2.1 两个字段怎么理解

| 属性 | 类型 | 原版唯一值 | 含义（证据强度） | 改法 / 注意 |
|---|---|---|---|---|
| `ControllerName` | TableString | `'AirplaneController'` | 控制器分派名（确定：串值/唯一性）；对应 EXE 的 `AirplaneControllerName` / `AirplaneModuleName` 名字表与运行期 `TAirplaneModule`。**不是槽 key**。 | 克隆时原样保留。不要改成 `'Airplane'` 或类名。改坏的后果未测（EA-T4）。因为没有 selector，没有第二处 ControllerName 要同步。 |
| `EvacuationTime` | Float32 | `8.0` | **推测**：飞机撤离/离场阶段的时长（很可能以秒计）。证据：字段名；`TAirplaneConstantesModernWarfareDescriptor #1` 的 `EvacuationAltitude=910000`、`EvacuationAngle≈25°`；WARNO Data Dictionary 的飞机字段 `EvacuationTime` / `TravelDuration`。**没有** WGRD 字段级文档，**未实机**；计哪一段（下单→离场、离场→整备、→再出击）未知。 | 改任何一家前先克隆 `#77121`，再让该公司 `Modules['Airplane']` 指向克隆。值按 Float32 写（rd_mod `.wsd`：`t05 = 8.0`；不要写整数）。原版无第二件样本；合法范围未知（先试 25.0 / 0.0 / 0.1，EA-T1/T2）。 |

## 3. 引用关系与 279 集合

### 3.1 出边 / 入边（全库递归重算）

| 方向 | 来源/目标 | 条数 |
|---|---|---:|
| 出边 | ObjectReference（含 List/Map/MapList/Map） | **0** |
| 入边 | `TUniteDescriptor.Modules['Airplane'] → #77121` | **279**（279 个不同公司，各 1 条；全部直挂） |
| 入边 | `TModuleSelector.Default` / `TModuleSelectorFilter.Descriptor` / 其它类 | **0** |
| 入边 | `TUniteAuSolDescriptor`（飞机单位） | **0**（单位持有的是 `AttacheAeroport`，不是本类） |

全库 126,019 个对象 / 375 类 / 1,996 属性 / 30,362 字符串；279 条入边路径全部是 `Modules[3]{Airplane}`。`#77121` 不在 T-34 链上。

### 3.2 279 集合：逐一相等 / 不等

**相等（公司行/单位层全量重算，对称差均 0）：**

| 集合 | 计数 | 备注 |
|---|---:|---|
| 公司 `Modules['Airplane']` → `TAirplaneModuleDescriptor #77121` | 279 | 基准 |
| 固定翼单位 `Modules['AttacheAeroport']` | 279 | 经 `unit.Modules['CompanyUnit']` → selector.Default → `TCompanyUnitModuleDescriptor.CompanyDescriptor` 把 2,204 个单位映射到公司（2,204/2,204 覆盖） |
| 公司 `Label.IsPlane=True`（公司行） | 279 | 对象级只有 275 个 label（4 个各被 2 家共用），见 §3.5 |
| 公司 `StateEngine` selector.Default = `TStateEngineModuleDescriptor #91302`（CompanyInit / UpdateMode=12） | 279 | selector `#77122` 279 家共用 |
| 公司 `ModernWarfareOrderable` selector.Default = `TModernWarfareOrderableModuleDescriptor #91303`（含 8 个 CanAirplane*） | 279 | selector `#77123` 279 家共用 |
| 公司 `UnitListCompany` = `TUnitListCompanyModuleDescriptor #77119` | 279 | ToSpawn/Max=1/1 的固定翼公司模板 |

**不等（别拿这些当固定翼判据；详见 `TAttacheAeroportModuleDescriptor.md` §3.2）：**

| 集合 | 计数 | 说明 |
|---|---:|---|
| `UnitMovingType=6` | 541 | 279 固定翼 + 262 直升机；`Flags 100` 也是 541 |
| `FlareModule` | 315 | 279 固定翼 `#32312` + 36 舰/驳 `#30474` |
| `Factory=7` ∪ `Factory=12` | 329 | Factory 7 共 264（全在本集合）；Factory 12 共 65，只有 15 在本集合 |
| `TUniteAuSolDescriptor` 全量 | 2,204 | 本集合 279 |
| `TUniteDescriptor` 全量 | 2,641 | 本集合 279 个 `Company_*`；其余 1,948 个公司没有；另有 414 个非公司 `TUniteDescriptor`（23 FOB + 360 Missile + 14 Smoke + 8 Fire + 9 OTHER） |

固定翼的准确识别：`TMouvementHandlerAirplaneDescriptor` + 单位级 `Modules['AttacheAeroport']`（或公司 `Modules['Airplane']` 279 行）。`UnitMovingType=6` 会混进 262 架直升机。

### 3.3 279 家公司的模块表（全部相同 9 键顺序）

279 家公司的 `Modules` 都恰有 9 个元素，槽序**完全一致**；`Airplane` 全在 0 基索引 3。除 `IAStratModule`/`Label` 外，其它槽的目标对象 279 家共用。

| 0 基索引 | 槽 key | A-10 公司（`#56837`）的值 | 控制器 | 说明 |
|---:|---|---|---|---|
| 0 | `UnitListCompany` | 直挂 `TUnitListCompanyModuleDescriptor #77119` | `UnitListCompanyController` | 279 家共用；ToSpawn=1 / Max=1，MergeRadius=19500，Espace=8000 |
| 1 | `Label` | selector `#77120` → `TWargameLabelModuleDescriptor #91301` | `LabelController` | 每家一个（唯一 279 个公司行对应 275 个 label 对象） |
| 2 | `TargetManager` | selector `#58981` → `TTargetManagerModuleDescriptor #81172` | `TargetManagerController` | 全 2,204 家非 FOB 公司共用 |
| 3 | `Airplane` | **直挂 `TAirplaneModuleDescriptor #77121`** | `AirplaneController` | **本类**；无 selector |
| 4 | `StateEngine` | selector `#77122` → `TStateEngineModuleDescriptor #91302` | `StateEngineController` | CompanyInit / UpdateMode=12；279 家共用 |
| 5 | `ModernWarfareOrderable` | selector `#77123` → `TModernWarfareOrderableModuleDescriptor #91303` | `ModernWarfareOrderableController` | 13 True，含 8 个 CanAirplane*；279 家共用 |
| 6 | `GroupableUnit` | selector `#58984` → `TGroupableUnitModuleDescriptor #81175` | `GroupableUnitController` | 全 2,227 家公司共用 |
| 7 | `IAStratModule` | selector `#32310` → `TIAStratModuleDescriptor #45207` | `IAStratController` | 279 家中有 14 种 selector（**不是**固定共享） |
| 8 | `Selection` | selector `#20882` → `TSelectionModuleDescriptor #34432` | `SelectionController` | 全部公司共用 |

### 3.4 样本链（A-10）

```text
Unit_A10_Thunderbolt_II #20557   (TUniteAuSolDescriptor; Factory 7; US; 1978; 27 modules)
  └ Modules['CompanyUnit'] → TModuleSelector #32298 → Default TCompanyUnitModuleDescriptor #45195
        └ CompanyDescriptor → Company_A10_Thunderbolt_II #56837  (TUniteDescriptor; 9 modules)
              ├ [0] UnitListCompany       → #77119  (直挂)
              ├ [1] Label                 → #77120 → #91301
              ├ [2] TargetManager         → #58981 → #81172
              ├ [3] Airplane              → #77121  (直挂；本类)
              ├ [4] StateEngine           → #77122 → #91302 (CompanyInit / 12)
              ├ [5] ModernWarfareOrderable→ #77123 → #91303 (CanAirplane* ×8)
              ├ [6] GroupableUnit         → #58984 → #81175
              ├ [7] IAStratModule         → #32310 → #45207
              └ [8] Selection             → #20882 → #34432
```

（`#77121` 的 279 家公司都是 `Company_*`；单位 ↔ 公司 279 对的名字只差 `Unit_` / `Company_` 前缀，如 `Unit_A10_Thunderbolt_II` ↔ `Company_A10_Thunderbolt_II`。）

### 3.5 共享 / 分布

- **本类**：全库 1 个 `#77121`，279 家共用。原地改 = 修改全部固定翼公司的 `EvacuationTime`。
- 279 家固定翼公司**全部共享**：`#77119` UnitListCompany、`#58981` TargetManager selector（另外的 1,925 家也共享它）、`#77122` StateEngine selector、`#77123` Orderable selector、`#58984` GroupableUnit selector（2,227 家）、`#20882` Selection selector（2,227 家）。
- **不共享**：`Label` selector/对象 275 个（4 对共享：#91588 `Company_CL_13B_Mk_6_Sabre_SA` + `Company_F86F_ROK`；#91868 `Company_F14_Tomcat` + `Company_F14_Tomcat_Army`；#92984 `Company_Mig21Bis_Fin` + `Company_Mig21Bis_Fishbed`；#93243 `Company_Mig29_POL` + `Company_Mig29_RDA`）。`IAStratModule` selector 在 279 家中 14 种：32463×77、32376×66、32367×56、32310×30、32359×18、32385×10、32324×7、32394×4、32750×4、32334×2、32566×2、32574×1、32590×1、33776×1。
- 固定翼公司分布（经 `CompanyUnit` 映射到单位）：Factory 7=264（陆基）/ Factory 12=15（舰载）；`UnitMovingType` 全 6；23 国（US 28、URSS 27、CHI 15、SA 15、ISR 14、UK 13、NK 13、FR 12、YUG 12、TCH 12、ITA 12、POL 12、RDA 11、ANZ 10、FIN 10、HOL 9、ROK 9、SWE 9、RFA 8、DAN 8、NOR 7、CAN 7、JAP 6）；ProductionYear 1952–1996（44 个值）。
- **T-34 无**：`Unit_T34_85M #19914` 的 25 槽无 `Airplane`；`Company_T34_85M #53657` 的 8 槽（7 基础 + TargetManager）无 `Airplane`；`Label #87907` 无 `IsPlane`。

### 3.6 名字相近但不是本类

| 对象 | 关键字段 | 与本类关系 |
|---|---|---|
| `TAttacheAeroportModuleDescriptor #45206` | `ControllerName='AttacheAeroportController'`，无参数 | 单位级、经 selector `#32309` 包装；279 固定翼单位同集合。与本类**无** NDF 互引 |
| `TModernWarfareTeamAirportModuleDescriptor #114247` | `TeamAirportController`、`SupplyDescriptor→TModernWarfareSupplyDescriptor #22` | 队伍级机场补给；宿主 `TModularUnitDescriptor #114244`；独立 1 个，无引用 |
| `TStateEngineModuleDescriptor #91302` | `StateEngineController`、`CompanyInit`、`StateEngineUpdateMode=12` | 同一批 279 家公司的 selector `#77122` 的 Default；无引用 |
| `TModernWarfareOrderableModuleDescriptor #91303` | 24+ 字段，13 个 True；8 个 `CanAirplane*` | 同一批 279 家公司的 selector `#77123` 的 Default；无引用 |
| `TAirplaneConstantesModernWarfareDescriptor #1` | `EvacuationAltitude=910000.0`、`EvacuationAngle=0.4363323152065277`（25°）、`TargetLostTimeInSeconds=-1.0`、`TempsEntreDeuxDecollagesEnSecondes=0.6`、`EvacWinchesterToutesLesArmesPrincipales=True` | 全局飞机常量单例；语义旁证，**无**引用 |
| `TMouvementHandlerAirplaneDescriptor`（279）→ `TAirplanePhysicsConfiguration`（284，279 在用） | 飞行运动 / 物理参数 | 单位级运动链；与本类无引用 |
| `TShowRoomNdfDeck` / `TShowRoomNdfDeckPack` | 展示厅牌组；DeckPack 有 5 个 Factory=7 固定翼主单位 | 只引用单位本体，不经过公司 Airplane 槽；无直接引用 |

## 4. 怎么用 / 怎么改

**读（/unit 对象页）：**
`固定翼单位 → Modules['CompanyUnit']（TModuleSelector → Default TCompanyUnitModuleDescriptor → CompanyDescriptor）→ 公司 → Modules['Airplane'] → TAirplaneModuleDescriptor #77121`。
注意：`Airplane` 这一行不像 AttacheAeroport 那样再经过一层 selector；点进去应当**直接**是 `#77121` 的属性页（2 个字段、无子模块）。

**改现有固定翼的 EvacuationTime：**
1. 不要原地改 `#77121`（279 家共享）。
2. 克隆整条要改的公司链（`Company_*` 本体、需要改的 selector/descriptor，以及新 DescriptorId/导出路径；若要做独立飞机，通常也克隆单位并重接 `CompanyUnit`）。
3. 克隆 `#77121` → 新 `TAirplaneModuleDescriptor`：`ControllerName='AirplaneController'` 不变，`EvacuationTime` 写入新 Float32 值。
4. 把克隆公司的 `Modules['Airplane']` 项（**直挂**）改为新对象；原版没有 selector，因此不需要克隆/重接 selector。
5. 回读校验：`Modules['Airplane']` 仍是单键直挂；不要把它改成 selector，也不要把 `ControllerName` 写成 `'Airplane'`。

**新建固定翼：**
- 从整架固定翼 archetype（单位 + `Company_*` + 全部模块）克隆后改，别从 T-34 单加这一条。公司侧要保留 `Label.IsPlane=True`、`StateEngine #91302`（CompanyInit/12）、`ModernWarfareOrderable #91303`（8 个 CanAirplane*）、`UnitListCompany #77119` 与 `Airplane`；单位侧要有 `AttacheAeroport`（`#32309→#45206`）、`TMouvementHandlerAirplaneDescriptor`、`FlareModule #32312`、`Flags 2/101` 等（同 279 集合）。
- 社区可运行的手写源确有此形态：`XJU9_J20_CHI.unit.wsd` L1652–1655 与 `XJU9_KJ2000_CHI.unit.wsd` L1602–1605 的公司段都有内联 `Airplane = @object_17 TAirplaneModuleDescriptor (ControllerName='AirplaneController'; EvacuationTime=8.0)`，位于 TargetManager 后、StateEngine 前（与原版索引 3 一致）。这说明 Toolkit 手写/序列化层接受它；但不构成对 EvacuationTime 语义的实测。
- 只给 T-34 或直升机公司加 `Airplane` 槽的后果未测（EA-T5）；预计仅无效果或报错，除非把整套固定翼模块补齐。

**想调参数时先分清该找谁：** 本类只有 `EvacuationTime` 一个数。飞行物理到 `TAirplanePhysicsConfiguration`（经 `TMouvementHandlerAirplaneDescriptor.PhysicsConfiguration`）；全局撤离高度/角度/目标丢失/起飞间隔到 `TAirplaneConstantesModernWarfareDescriptor #1`；命令开关到公司 `ModernWarfareOrderable #91303`；归场控制器到单位 `TAttacheAeroportModuleDescriptor #45206`；状态机到 `TStateEngineModuleDescriptor`；补给到 team airport / Supply。它们之间大多没有 NDF ObjectReference，是否运行期协同未证。

## 5. EXE 静态证据与隐藏的 `TravelDuration`

`data/orig/WarGame3.exe.orig`：30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`；PE imagebase 0x400000。只读反汇编（capstone + re_xrefs.pkl），**未运行游戏**。

| 项 | 地址（VA） | 只读结论 |
|---|---|---|
| 类名字串 `TAirplaneModuleDescriptor` | 0x19BE33C（file 0x15BD73C） | 唯一 xref 0xC2BA43（push），随后注册类；类工厂 0xC316B0 作为参数 |
| 工厂 `0xC316B0` | 0xC316B0 | 分配 **0x20** 字节；`[esi]=vtable 0x19BE2F0`；`[esi+0x18]=0`、`[esi+0x1C]=0`（对应 EvacuationTime / TravelDuration） |
| 属性注册 `0xC32F60` | 0xC32F60 | 读 `[0x204CE0C]`（该类指针），登记 `EvacuationTime`@+0x18（名串 0x19BE358）与 **`TravelDuration`@+0x1C**（名串 0x19BE368）；前一个函数 0xC32ED0 登记 TAirplaneConstantes 的 5 个字段 |
| 运行时模块构造 `0xC2B410` | 0xC2B410 | 分配 **0x34** 字节；`vtable 0x19BE1A8`；+0x10/+0x14/+0x18 置 `+inf (0x7F800000)`；+0x24=5、+0x28=1、+0x2C=4；并**拷贝 descriptor+0x18→module+0x1C、descriptor+0x1C→module+0x20** |
| RTTI | 0x1EE2064 / 0x1EE1EE8 | `.?AVTAirplaneModuleDescriptor@IA@Eugen@@`（re_rtti.txt L8331）与 `.?AVTAirplaneModule@IA@Eugen@@`（L8327） |
| 名字表 | 0x19A6230 / 0x19AD25C | `AirplaneControllerName`（xref 0xA83D07）、`AirplaneModuleName`（xref 0xB1D367）各 1 条 |

两个 vtable 的 `[-4]` 均指向 MSVC Complete Object Locator，已反查 type descriptor：`0x19BE2F0` → `.?AVTAirplaneModuleDescriptor@IA@Eugen@@`（COL 0x1BBDD2C → type descriptor 0x1EE205C），`0x19BE1A8` → `.?AVTAirplaneModule@IA@Eugen@@`（COL 0x1BBDBE0 → type descriptor 0x1EE1EE0）；不是按相邻字符串猜的归属。

要点与限制：

- 运行期确实存在 `TAirplaneModuleDescriptor` 类与 `TAirplaneModule` 类，属性表登记了 **EvacuationTime 和一个额外的 TravelDuration**；`TAirplaneModule` 构造会把两个值收进自己对象。因此 EvacuationTime 不是“纯展示字符串之后的摆设”；但具体消费点（计时/状态机）没有反汇编到函数级，不能从静态串证明它对应哪一段玩法。
- **`TravelDuration` 不在 NDF**：NDF 的 PROP 表 class 191 只有 2 个属性；`n.strings` 中没有 `TravelDuration`（只有别的 `parTravelDuration` 变量）；279 个原版实例没有写它。工厂把 +0x1C 清零（默认 0），运行时模块会拷贝它。它可能是旧版/隐藏/保留字段；**不要往 NDF 强加**，也不要在编辑器里为它造字段。
- 这是只读静态证据，不是行为验证。`EvacuationTime` 的语义、删除/改名的结果只能靠测试（EA-T1…T4）。

## 6. 文档 / 社区线索

- **rd_mod `DATA_MODEL.md` L105**：`| Airplane | TAirplaneModuleDescriptor | 279 | Company_* 航空连实体（非飞机本体） |`。这是当前唯一直接点名本类的社区研究笔记（只给归属，不给字段语义）。
- **rd_mod 手写源**：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L1652–1655、`XJU9_KJ2000_CHI.unit.wsd` L1602–1605：公司段 `Airplane = @object_17 TAirplaneModuleDescriptor (ControllerName : t07 = 'AirplaneController'; EvacuationTime : t05 = 8.0)`。可作“克隆整架固定翼 → 公司保留/复制 Airplane 直挂”的真实范例。
- **旧浅层**：`docs/modules/06-misc.md`、`00-overview.md`、`UNIT_AUTHORING_GUIDE.md`、`NDF_DATA_GRAMMAR.md` grep `TAirplaneModuleDescriptor` / `EvacuationTime` 未找到本类专节；`docs/UNIT_SCHEMA.md` L542 只有 1 物体 / 2 字段的计数行。旧浅层不做本类的行为判断。
- **旁证深档**：`TAttacheAeroportModuleDescriptor.json/.md`（279 集合、同公司 Airplane/IsPlane 统计、A-10 全链）；`TCompanyUnitModuleDescriptor`（2,227 公司、Airplane 279 直挂、ULC #77119）；`TUniteDescriptor`（公司 2,227、Airplane 279 直挂）；`TStateEngineModuleDescriptor`（#91302/#77122）；`TModernWarfareOrderableModuleDescriptor`（#91303/#77123、8 个 CanAirplane*）；`TAirplanePhysicsConfiguration`（284 个、279 在用、5 孤儿）。
- **Toolkit**：`archive/research/WGRD-Mod-Toolkit-src` 的 .md/.cs/.ts/.json 搜 `AirplaneModule|EvacuationTime|TravelDuration` **0 命中**（`parameters/units.md`、`decks.md` 无条目）。
- **web_search**：`TAirplaneModuleDescriptor` / `AirplaneController` / `EvacuationTime` / `Wargame Red Dragon EvacuationTime` 均没有 WGRD 字段级文档。仅找到：
  - **WARNO Data Dictionary**（<https://raw.githubusercontent.com/wiki/dreamfarer/WARNO-DATA/Data-Dictionary.md>）在 “Special to Planes” 下同时列 `EvacuationTime`、`TravelDuration`、`Altitude`，**无说明**——只能作为同名字段的命名旁证（WARNO 里它们挂在 UniteDescriptor 飞机单位上，WGRD 里却在公司模块里）。
  - Fandom **Time Over Target**（<https://wargame.fandom.com/wiki/Time_Over_Target>）：T.O.T. 是“飞机能在战场停留多久（秒）”，与 EvacuationTime 不是同一名；不要把它当本字段的语义。
  - Steam/指南的 EVAC / Evac Winchester / Evac Bingo 为玩法层，无 NDF 字段。

## 7. 坑

1. **共享单例**：全库唯一 `#77121`，279 家固定翼公司共用。原地改 EvacuationTime = 一次改全部公司；必须克隆后只重接克隆公司的 `Modules['Airplane']`。
2. **不是单位模块**：宿主是 `TUniteDescriptor` 的 `Company_*`，不是 2,204 个 `TUniteAuSolDescriptor` 飞机本体。`Unit_A10_Thunderbolt_II #20557` 的 27 个单位模块里没有 `'Airplane'`；别往单位 `Modules` 里塞。
3. **key ≠ ControllerName**：key `'Airplane'`（strings[19187]），controller `'AirplaneController'`（strings[19947]）。没有 selector：原版 0 个 `TModuleSelector.ControllerName='AirplaneController'`，279/279 直挂。编辑器读取路径要支持“Modules 值就是描述符”。
4. **别混淆 AttacheAeroport / TeamAirport**：`TAttacheAeroportModuleDescriptor #45206` 是单位级、selector 包装、无参数；`TModernWarfareTeamAirportModuleDescriptor #114247` 是队伍级（TeamAirportController→Supply #22）。两者都同本类无 NDF 互引。
5. **schema sample 是索引**：`"19947"` 不是值；实际 `strings[19947]='AirplaneController'`。唯一实例无 `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId`，`ndf_explore find` 搜不到，只能按类枚举或 `#77121`。
6. **隐藏字段不是 NDF 字段**：EXE 属性表有 `TravelDuration`（+0x1C），但 NDF 无 PROP/无字符串/无实例值；别往 NDF 加，也别指望编辑器能读到。
7. **别用 UnitMovingType=6 / Factory / Flare 判固定翼**：UnitMovingType=6 共 541（含 262 直升机）；Flare 315；Factory7∪12=329。用 `AttacheAeroport` + `MouvementHandlerAirplane`（或公司 Airplane 279 行）。
8. **槽按 key，不按索引**：固定翼公司虽都在索引 3，但 T-34 只有 8 槽、其它公司 7/8/9 槽；`IAStratModule` 279 家中有 14 种。
9. **Label 对象 275 ≠ 公司行 279**：4 个 label 各被 2 家共用（#91588/#91868/#92984/#93243）；不要拿 275 当反例，也不要原地改共享 Label。
10. **EvacuationTime 没实测**：8.0 是唯一原版值；Float32；语义/单位（秒？）是推测，先按克隆对照做测试（EA-T1/T2）。不要把它与 T.O.T. 或其它字段混为一谈。
11. **“只有一个控制器名”不等于空占位**：本类有 EvacuationTime，且 EXE 运行期构造会真的拷贝；删除/改名会怎样仍未知（EA-T3/T4）。
12. **集合相等不等于因果**：279 同集合的伙伴只是同一模板成组出现；哪一个是必需项只能由实验确定。给 T-34 单加本槽未测。

## 8. 实验（全部 `not_run`，子 Agent 不启动游戏）

| id | 优先级 | 做法（只动克隆件） | 判读 |
|---|---:|---|---|
| **EA-T1-evacuationtime-8-vs-25** | P0 | 克隆 `Company_A10_Thunderbolt_II #56837` 公司链并克隆 `Unit_A10_Thunderbolt_II #20557` 成新单位（新 DescriptorId / 导出路径 / `_ShortDatabaseName` / `ClassNameForDebug`）；克隆 `#77121` 成 D2，`ControllerName` 不变、`EvacuationTime 8.0→25.0`；克隆公司的 `Modules['Airplane']` 指向 D2，对照用未改克隆（共享 `#77121`）。带 Air corridor 地图购入 A-10、起飞，正常 EVAC / 打空主武器触发 Winchester；测“下单/触发 → 从战场消失”“→ Airport Panel 出现整备”“→ 卡牌再次可用”的秒数，各两轮 | 25.0 组若比 8.0 组长约 17 秒 → 支持离场时长；无差异 → 字段不用于此段或被覆盖 |
| **EA-T2-evacuationtime-edges** | P0 | 同 A-10 克隆再做 D3=0.0、D4=0.1，与 8.0 未改克隆对照；可行再测 60.0。购入、起飞、立即 EVAC | 0/0.1 若瞬间离场、卡住、报错 → 支持时长说；与 8.0 无差别 → 可能不被读 |
| **EA-T3-remove-company-airplane-slot** | P0 | 克隆 A-10 单位+公司整链，只从克隆公司 `Modules` 删整项 `Airplane`（共享对象不动，其它 8 槽保留），对照未删；购入、起飞、攻击、EVAC/Winchester 归场、再出击 | 若不能归场/整备/起飞或崩溃 → 是必需项；若完全正常 → 冗余或只影响部分数值 |
| **EA-T4-controllername-rewrite** | P2 | 克隆 A-10 公司 + 克隆 `#77121` 成 D5；三组只改 D5：A `'Airplane'`（槽 key）、B `'AirplaneControllerX'`、C `'TAirplaneModuleDescriptor'`；D 未改对照。回读 + 购买/起飞/EVAC | 改后失效/报错/崩溃 → ControllerName 是分派键；都正常 → 可能按 Modules key/类识别 |
| **EA-T5-add-airplane-to-t34-or-heli-company** | P1 | 克隆 `Company_T34_85M #53657` + `Unit_T34_85M #19914`（另一组直升机+公司）；只在克隆公司 `Modules` 追加 `Airplane → #77121`，其它模块不动。与原版 T-34 对照 | 预期无效果或报错（还缺 AttacheAeroport、IsPlane、StateEngine #91302/12、CanAirplane* 等）；若出现航空行为则公司槽可独立暴露该能力 |
| **EA-T6-clone-descriptor-same-value** | P1 | 克隆 A-10 公司，`Modules['Airplane']` 从共享 `#77121` 换成内容完全相同（两个字段=8.0）的新 `TAirplaneModuleDescriptor` 克隆；走购买→起飞→EVAC→整备→再出击，并回读 NDF | 验证无名字/GUID 的克隆描述符能否被引擎接受；预期无差异，若报错说明还有注册要求 |

完整 `what` / `result` 文本见 JSON 的 `tests`；所有 `status="not_run"`。

## 9. 未决问题（摘要，完整 12 条见 JSON）

1. `EvacuationTime` 精确语义：计哪一段？8.0 是秒吗？有无上下限/线性？（EA-T1/T2）
2. 为什么在**公司**而不是飞机单位上，且 279 家共用一个值？与 WARNO 的 UniteDescriptor 单位字段不同。
3. EXE 登记但 NDF 没有的 `TravelDuration`：默认 0 的含义、是否被读取、强塞会怎样？
4. 运行时 `TAirplaneModule` 的 0x34 字节内部状态（三 +inf、5/1/4 等）是什么；EvacuationTime 参与哪段计时/状态机？
5. 删掉公司 `Airplane` 槽会怎样？（EA-T3）
6. `ControllerName` 是否分派必需键；改槽名/自造串会怎样？（EA-T4）
7. 与 `TAirplaneConstantesModernWarfareDescriptor #1`（EvacuationAltitude/Angle/TargetLostTime/起飞间隔/EvacWinchester）如何协同？无 NDF 引用。
8. 同集合伙伴（AttacheAeroport、MouvementHandlerAirplane、Flare、Flags 2/101、IsPlane、StateEngine、Orderable、ULC）哪个是必需项？静态只证明同集合。
9. 为什么没有按机种/陆基舰载拆分，279 家都用一个默认 8.0？是否意味着真与机种无关？
10. 只给地面/直升机公司加本槽会怎样？补齐其它模块是否可变固定翼？（EA-T5）
11. 是否真的纯时间；改大只是变慢还是会被速度/距离/全局常量覆盖？
12. 历史版本是否写过 `TravelDuration` / 更早的第三字段？为何现在 279 家全一致？

## 附录 A · 279 家 `Modules['Airplane']→#77121` 公司名单（按单位 Factory 分组）

以下为全库 279 家带 `Modules['Airplane'] → TAirplaneModuleDescriptor #77121` 的 `TUniteDescriptor` 公司（只读提取自 `data/ndf/everything.ndfbin`，2026-12-22）；按映射单位的 `Factory` 分组，行内格式 `` `ClassNameForDebug` #公司id ``。合计 **279**（Factory 7 = 264，Factory 12 = 15）。

**Factory=7（264）**

`Company_A10_Thunderbolt_II` #56837、`Company_A37B_ROK` #56849、`Company_A4K_Kahu_ANZ` #56859、`Company_A4K_Skyhawk_ANZ` #56866、`Company_A4M_Skyhawk_II` #56873、`Company_A4N_Ayit` #56881、`Company_A4_Skyhawk_II` #56888、`Company_A5I_Nanchang_NK` #56895、`Company_A6_Intruder` #56917、`Company_A7_Corsair_II` #56923、`Company_AV8B_Harrier_II` #56930、`Company_AV8C_Harrier` #56939、`Company_AV8_Harrier` #56947、`Company_AV_8B_Harrier_ITA` #56955、`Company_Alpha_Jet` #56962、`Company_Avia_28` #56970、`Company_Avia_S105` #56977、`Company_BAC_Strikemaster_ANZ` #56984、`Company_Buccaneer_S_50_SA` #56991、`Company_CF18` #56997、`Company_CF18_Hornet` #57014、`Company_CF_101B_Voodoo` #57022、`Company_CF_104_DAN` #57028、`Company_CF_104_NO` #57035、`Company_CL_13B_Mk_6_Sabre_SA` #57042、`Company_CM170` #57049、`Company_Canadair_Freedom_Fighter` #57055、`Company_Canadair_Starfighter` #57062、`Company_Canberra_BI_SA` #57070、`Company_Carver_SA` #57077、`Company_Cheetah_C_SA` #57085、`Company_Cheetah_D2_SA` #57093、`Company_Cheetah_D_SA` #57101、`Company_Cheetah_E_SA` #57109、`Company_Crusader` #57117、`Company_EA6_Prowler` #57124、`Company_EF111_Raven` #57130、`Company_EF_101B_Electric_Voodoo` #57136、`Company_Etendard` #57142、`Company_Eurofighter_Typhoon_UK` #57149、`Company_F100D_DAN` #57157、`Company_F104G_ITA` #57164、`Company_F104G_NL` #57172、`Company_F104G_Starfighter` #57179、`Company_F104J_Ryu_JAP` #57187、`Company_F104S_ASA1_ITA` #57194、`Company_F104S_ASA2_ITA` #57201、`Company_F104S_ITA` #57208、`Company_F111Cs_ANZ` #57222、`Company_F111F_Aardvark` #57228、`Company_F111_Aardvark` #57240、`Company_F117_Nighthawk` #57246、`Company_F14_Tomcat_Army` #57260、`Company_F15A_Baz` #57268、`Company_F15C_Akef` #57276、`Company_F15C_Eagle` #57284、`Company_F15E_Striker_Eagle` #57292、`Company_F15I_Raam` #57300、`Company_F15J_JAP` #57308、`Company_F15_Eagle` #57316、`Company_F16` #57324、`Company_F16AM_NO` #57332、`Company_F16A_Block10_NL` #57340、`Company_F16A_Block15_OCU_NL` #57348、`Company_F16A_Block1_NL` #57356、`Company_F16A_Block5_NL` #57363、`Company_F16A_Block_15_DAN` #57371、`Company_F16A_MLU` #57379、`Company_F16A_MLU_NL` #57387、`Company_F16A_Netz` #57395、`Company_F16C_Barak` #57403、`Company_F16C_Barak_II` #57411、`Company_F16C_Block_50_52_US` #57419、`Company_F16C_block_30B_ROK` #57427、`Company_F16C_block_30_ROK` #57434、`Company_F16E_Fighting_Falcon` #57441、`Company_F18C` #57449、`Company_F1_JAP` #57457、`Company_F35_Draken` #57465、`Company_F35_Draken_WDNS` #57473、`Company_F4Ds_ROK` #57480、`Company_F4EJ_JAP` #57486、`Company_F4EJ_Kai_JAP` #57494、`Company_F4E_Kurnass` #57502、`Company_F4E_Kurnass_2000` #57510、`Company_F4E_Phantom_II_ANZ` #57518、`Company_F4Es_ROK` #57526、`Company_F4F_Peace_Rhine` #57533、`Company_F4F_Phantom_II` #57541、`Company_F4F_RFA` #57548、`Company_F4J_Phantom_II` #57556、`Company_F4S_Phantom_II` #57563、`Company_F4_Wild_Weasel` #57570、`Company_F5A_PUFF` #57577、`Company_F5A_ROK` #57585、`Company_F5_Shenyang_NK` #57592、`Company_F6B_Shenyang_NK` #57600、`Company_F7B_Chengdu_NK` #57607、`Company_F84F_NL` #57614、`Company_F86F_Kyokko_JAP` #57621、`Company_F86F_ROK` #57628、`Company_FA18A_Hornet_ANZ` #57635、`Company_FA18C_Hornet` #57643、`Company_FA18_Hornet` #57659、`Company_G91_R1_GINA_ITA` #57667、`Company_G91_Y_GINA_ITA` #57674、`Company_Ghibli_ITA` #57681、`Company_Grippen` #57689、`Company_H5_NK` #57697、`Company_Harrier_GR1` #57703、`Company_Harrier_GR3` #57710、`Company_Harrier_GR5` #57718、`Company_Harrier_GR7_UK` #57726、`Company_Hawk_51` #57734、`Company_IL_102_URSS` #57742、`Company_Impala_Mk_II_SA` #57750、`Company_J21_Jastreb` #57757、`Company_J22B_Orao_2` #57765、`Company_J22_Orao` #57773、`Company_J2B_NK` #57780、`Company_J2_Jianjiji_CHI` #57788、`Company_J35F` #57796、`Company_J35FS` #57803、`Company_J35S` #57811、`Company_J711A_CHI` #57819、`Company_J711_CHI` #57826、`Company_J7C_CHI` #57833、`Company_J7H_CHI` #57841、`Company_JH7A_Xian_CHI` #57849、`Company_JH7_CHI` #57857、`Company_Jaguar_A` #57873、`Company_Jaguar_GR1` #57880、`Company_Jaguar_GR1A` #57887、`Company_KF5E_Jegongho_ROK` #57894、`Company_Kfir_C2` #57901、`Company_Kfir_C7` #57908、`Company_L11D_Sejbr` #57915、`Company_L12` #57920、`Company_L15M` #57927、`Company_L17K` #57935、`Company_L18` #57943、`Company_L19` #57951、`Company_L29RS_Delfin` #57959、`Company_L29_Delfin` #57965、`Company_L39ZA_Albatros_TCH` #57971、`Company_L39_Albatros` #57979、`Company_Lansen` #57985、`Company_Lavi` #57992、`Company_Lim6_POL` #58000、`Company_MB339CB_ANZ` #58008、`Company_MB_339_ITA` #58014、`Company_MiG21PFM_NK` #58021、`Company_MiG21S_POL` #58028、`Company_MiG21bis_NK` #58035、`Company_MiG23ML_NK` #58043、`Company_MiG29_NK` #58051、`Company_Mig17F_Fresco` #58059、`Company_Mig17PF_Fresco` #58067、`Company_Mig19_Farmer` #58075、`Company_Mig21Bis_Fin` #58081、`Company_Mig21Bis_Fishbed` #58089、`Company_Mig21Bis_POL` #58096、`Company_Mig21Bis_RDA` #58103、`Company_Mig21F_13` #58111、`Company_Mig21MF_RDA` #58118、`Company_Mig21M_RDA` #58126、`Company_Mig21SM_Fishbed` #58133、`Company_Mig21S_Fishbed` #58141、`Company_Mig23BN_CZ` #58147、`Company_Mig23BN_Flogger` #58155、`Company_Mig23BN_RDA` #58163、`Company_Mig23MF_RDA` #58170、`Company_Mig23M_Flogger` #58178、`Company_Mig23M_RDA` #58185、`Company_Mig23P_Flogger` #58193、`Company_Mig25P` #58200、`Company_Mig25PD` #58206、`Company_Mig25RB_RDA` #58213、`Company_Mig25_Foxbat` #58219、`Company_Mig27` #58225、`Company_Mig27K` #58232、`Company_Mig27M` #58239、`Company_Mig29S_Fulcrum` #58254、`Company_Mig29_913S` #58262、`Company_Mig29_CZ` #58269、`Company_Mig29_Fulcrum` #58277、`Company_Mig29_POL` #58285、`Company_Mig29_RDA` #58293、`Company_Mig31M_Foxhound` #58301、`Company_Mig31_Foxhound` #58307、`Company_Mirage_2000` #58314、`Company_Mirage_5` #58322、`Company_Mirage_F1` #58330、`Company_Mirage_F1AZ_SA` #58338、`Company_Mirage_F1CT` #58346、`Company_Mirage_F1CZ_SA` #58354、`Company_Mirage_F1_200` #58361、`Company_Mirage_III` #58369、`Company_Mirage_IIICJ` #58377、`Company_Mirage_IIIEZ_SA` #58384、`Company_Mirage_IIIOA_ANZ` #58392、`Company_Mirage_IIIOF_ANZ` #58400、`Company_Mirage_III_CZ_SA` #58408、`Company_N62M_SuperGaleb` #58416、`Company_N62_SuperGaleb` #58423、`Company_NF5A_NL` #58429、`Company_NF5B_NL` #58437、`Company_NJ22_Orao` #58444、`Company_Nesher_A` #58451、`Company_Northrop_Freedom_Fighter` #58458、`Company_Q5IA_Nanchang_CHI` #58465、`Company_Q5I_Nanchang_CHI` #58473、`Company_Q5_Nanchang_CHI` #58488、`Company_ROK_KF16` #58495、`Company_Rafale_FR` #58503、`Company_Saab_105` #58511、`Company_Saab_Draken` #58517、`Company_Saab_Draken_J35F` #58524、`Company_Saab_Draken_J35J` #58532、`Company_Saab_Viggen` #58540、`Company_Saab_Viggen_AJS37_SWE` #58547、`Company_Saab_Viggen_JA37` #58554、`Company_Sea_Harrier` #58562、`Company_Sea_Harrier_FA2` #58569、`Company_Shenyang_J8C_CHI` #58577、`Company_Shenyang_J8IIB_CHI` #58585、`Company_Su22M3_POL` #58592、`Company_Su22M4P_Fitter` #58600、`Company_Su22M4_CZ` #58607、`Company_Su22M4_RDA` #58614、`Company_Su22M_Fitter` #58622、`Company_Su22_Fitter` #58630、`Company_Su24MP_Fencer` #58638、`Company_Su24_Fencer` #58645、`Company_Su25Ks_NK` #58652、`Company_Su25T_Frogfoot` #58660、`Company_Su25_CZ` #58668、`Company_Su25_Frogfoot` #58676、`Company_Su27M_Flanker` #58692、`Company_Su27SK_CHI` #58700、`Company_Su27_Flanker` #58708、`Company_Su30_URSS` #58716、`Company_Su7BMK_NK` #58724、`Company_Su7B_CZ` #58731、`Company_Su7_B` #58738、`Company_Su7_BKL` #58745、`Company_Su7_Fitter_A` #58752、`Company_Super_Etendard` #58759、`Company_Tornado_A200_ITA` #58772、`Company_Tornado_ADV` #58780、`Company_Tornado_ADV_F3` #58788、`Company_Tornado_ADV_ITA` #58796、`Company_Tornado_ECR_ITA` #58804、`Company_Tornado_IDS` #58818、`Company_Vampire_FB_52_SA` #58826、`Company_Yak38M` #58833、`Company_Yak38_Forger` #58839、`Company_Yak_141_URSS` #58845、`Company_dan_Canadair_Starfighter` #58853、`Company_dan_F16` #58860、`Company_nor_F16` #58868、`Company_rfa_Tornado_ECR` #58884、`Company_rfa_Tornado_IDS` #58891、`Company_Mirage_IIIE2Z_SA` #113258


**Factory=12（15）**

`Company_A5_Nanchang_NK` #56903、`Company_A6F_Intruder` #56911、`Company_CF18_ASW` #57006、`Company_F104_Starfighter` #57215、`Company_F111G_ANZ` #57234、`Company_F14_Tomcat` #57251、`Company_FA18E_Super_Hornet_US` #57651、`Company_JH7_Xian_CHI` #57865、`Company_Mig29K_Fulcrum` #58246、`Company_Q5_Marine_CHI` #58481、`Company_Su27K_Flanker` #58684、`Company_Super_Etendard_SEM` #58765、`Company_Tornado_GR1B` #58810、`Company_nor_F16_Block15` #58876、`Company_rfa_Tornado_Marine` #58899


## 附录 B · 复核方法

- 全库读：`core/ndf.py` 的 `ndf.load('data/ndf/everything.ndfbin')`；类/属性/对象/字符串与 `core/ndf_explore.py` 的 Model 同源。
- 引用扫描：对所有对象的所有属性值递归遍历 `T_OBJECTREF`（含 `T_LIST`、`T_MAPLIST`、`T_MAP` 内部），记录入边路径与出边；不依赖字符串/名字查找。
- 279 家公司由上述入边唯一得出；公司→单位由 `Modules['CompanyUnit']` → selector.Default → `TCompanyUnitModuleDescriptor.CompanyDescriptor` 反查；集合等式逐一算对称差。
- EXE：只读 `data/orig/WarGame3.exe.orig` + `archive/shelved/reverse_engineering/re_xrefs.pkl`；用 capstone 反汇编；未写游戏目录、未启动游戏。
- 统计与验证脚本都在 `%TEMP%`，没有写入仓库其它文件；本类只写本 MD 与配套 JSON。
