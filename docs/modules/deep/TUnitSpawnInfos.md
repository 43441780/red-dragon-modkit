# TUnitSpawnInfos · AI 测试场景单位生成信息

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-spawninfos` · 状态 **needs_test** · 置信度 **确定**（结构/计数/取值/引用图全量只读复算；运行语义未实机）
>
> 机器可读版：[TUnitSpawnInfos.json](../../../data/modules/deep/TUnitSpawnInfos.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65…9dc2c8`；375 类 / 126,019 对象；Build 131544），`core/ndf.py` 只读解析；未启动游戏、未改 NDF、未改其他文件。

## 0. 一句话

**它不是单位模块，而是一条「AI 反回归测试场景里的单位生成指令」：生成哪种单位、各老兵等级几个，可选生成坐标、是否编 company、配套运输、初始油/弹比例。** 166 条，全部只被 `TIASkirmishDescriptor`（EXPR 名 `IA_Test`）的三个 `Mission*_OnlyForTest` 列表，以及 102 个 `TEugBListPBaseClass`（EXPR 名 `SKIRMISH_TEST_*`）包装/镜像引用；普通单位、公司、牌组、军械库都不读它。

- **166** 个实例，**7** 个声明属性（class_id 332；prop_id 1827–1833）。
- 入边 **380** 条 = `TEugBListPBaseClass.Value` 166 + `MissionAndUnitList_OnlyForTest` 150 + `MissionAndTargetList_OnlyForTest` 61 + `MissionAndFriendList_OnlyForTest` 3；**只有 2 个源类**。
- 21 个 `Descriptor` 目标 = **20 个 TUniteAuSolDescriptor + 1 个 TUniteDescriptor FOB**（`Building_FOB_OTAN #20848`）；行数最多 M1_Abrams 43、Strela-3 35。
- `Position` 93 行 / 27 种坐标（z 恒 0）；`SpawnInCompanies` 67 行（**全部 True**，无 False）；`TransportDescriptor` 28 行 → 只 2 个运输单位（M113A2 18、UH-1D Huey 10）；`FuelRatio` 12 行；`AmmunitionRatio` 8 行。
- 在 **T-34 的对象图里不存在**：T-34 既不引用它，它也不引用 T-34；正常模组拼装与改动不会碰到它。

## 1. 在对象图里的位置

```text
TIASkirmishList #119925  (top=True；0 条 ObjectReference 入边；无 EXPR 路径；3 字段)
  ├─ IAStrategyListForSoloCampaign   22 个 TIAGeneralStrategy（与测试场景无关的常规 AI 策略）
  ├─ IAStrategyConfiguration         MapList 3 key(0/1/2) → 4 个子 key → TIAGeneralStrategy 列表
  └─ IATestAntiRegressionDescriptor ─▶ TIASkirmishDescriptor #119948   EXPR: $/GFX/Everything/IA_Test
         （唯一入边；NeverMiss=True、NoCrit=True、GeneralStrategy→#120254 TIAGeneralStrategy）
         ├─ MissionAndUnitList_OnlyForTest   MapList<TEnumTestType, List<List<TUnitSpawnInfos>>>
         │     15 个 key(1..15) → 98 个内层 group → 150 条引用 → 115 个不同 spawn
         ├─ MissionAndTargetList_OnlyForTest 7 个 key(2,3,4,5,6,13,14) → 61 条 → 26 个不同
         └─ MissionAndFriendList_OnlyForTest 1 个 key(14) → 3 条 → 3 个不同

TEugBDicoPBaseClass #125932   EXPR: $/GFX/Everything/Test_MissionAndUnitList  （0 条入边）
  └─ Value: MapList< TEugBInteger 1..15 , TEugBListPBaseClass >    15 个列表对象 → 98 个 wrapper 槽
                                                                   → 66 个不同 wrapper（与 MissionAndUnitList 15/15 key 相等）

102 个 TEugBListPBaseClass   EXPR: $/GFX/Everything/SKIRMISH_TEST_<场景名>（102 个名字全唯一）
  └─ Value: 1–8 个 TUnitSpawnInfos 引用（合计 166 条 = 166 个不同 spawn；每条 spawn 恰好 1 个 wrapper）

TUnitSpawnInfos #120110…#120253（144 个） + #125813…#125922（22 个，共 166）
  ├─ Descriptor ────▶ TUniteAuSolDescriptor ×20（161 行） / TUniteDescriptor Building_FOB_OTAN #20848（5 行）
  └─ TransportDescriptor ▶ TUniteAuSolDescriptor Unit_M113A2 #19352（18 行）/ Unit_UH1D_Huey #20526（10 行）
```

RTTI 侧证（`archive/shelved/reverse_engineering/re_rtti.txt` 行 11847–11858、12001）：类名 `TUnitSpawnInfos@IAStrat@IA@Eugen`；`MissionAndUnitList` 的 trait 类型是 `TPropertyTraits<TFastHashMap<TEnumTestType@IAStrat@IA@Eugen, evector<evector<refptr<TUnitSpawnInfos>>>>>`，即 **enum key（TEnumTestType）→ 两层 vector → spawn**，和 NDF 里的 `MapList<int, List<List<ObjectReference>>>` 完全同构。→ 本类是 **IAStrat（AI 策略）** 的东西，不是单位描述符族。

## 2. 全量账目

### 2.1 填充与取值（`schema_reference` 一致，本轮逐项重算）

| 属性 | 类型 | 填充 | 不同值 | 说明 |
|---|---|---:|---:|---|
| `Descriptor` | ObjectReference | 166/166 = 100% | 21 | 20 AuSol + 1 FOB；唯一必填的引用 |
| `NbUnitByLevel` | List\<Int32\>（5） | 166/166 = 100% | 25 种模式 | 166 个全部长度 5；和 0–80 |
| `Position` | Vector (f32×3) | 93/166 = 56.0% | 27 | z 恒 = 0.0；x 200000–1150000、y 139000–480000 |
| `SpawnInCompanies` | Bool | 67/166 = 40.4% | 1 | 只有 True；99 未写；**没有 False** |
| `TransportDescriptor` | ObjectReference | 28/166 = 16.9% | 2 | M113A2 18 行、UH-1D Huey 10 行 |
| `FuelRatio` | Float32 | 12/166 = 7.2% | 3 | 0.1×7、0.5×1、−1.0×4 |
| `AmmunitionRatio` | Float32 | 8/166 = 4.8% | 2 | 0.1×7、0.5×1；与 FuelRatio 成对同值 |

- nprops：2 项 ×34、3 项 ×75、4 项 ×46、5 项 ×3、6 项 ×8。属性稀疏是常态（未写 ≠ 0/False）。
- 9 种属性组合：`{D,N}`×34、`{D,N,Pos}`×46、`{D,N,Pos,Co}`×35、`{D,N,Tr}`×18、`{D,N,Co}`×11、`{D,N,Co,Tr}`×10、`{D,N,Pos,Co,F,A}`×8、`{D,F,N,Pos,Co}`×3、`{D,F,N,Pos}`×1（D=Descriptor、N=NbUnitByLevel、Pos=Position、Co=SpawnInCompanies、Tr=TransportDescriptor、F=FuelRatio、A=AmmunitionRatio）。
- id 两段：**120110–120253 连续 144 个**（老数据）+ 22 个新 id：125813, 125819, 125821, 125836, 125856, 125859, 125872, 125873, 125894–125899, 125908, 125910–125912, 125917, 125919, 125920, 125922。后 22 个不在任何 `Mission*List`。
- 166 个对象全部 top=False、**没有 ClassNameForDebug / _ShortDatabaseName / DescriptorId**；只能靠 #id、Descriptor、wrapper EXPR 名定位。

### 2.2 入边 / 出边

**出边 194 条 ObjectReference**：`Descriptor` 166 + `TransportDescriptor` 28；目标 21 个不同对象（Transport 的 2 个也在这 21 个里）。此外 `Position` 只是 3 个 float，`NbUnitByLevel` 只是 5 个 int。

**入边 380 条，只有 2 个源类**：

| 源类.字段 | 边数 | 说明 |
|---|---:|---|
| `TEugBListPBaseClass.Value` | 166 | 102 个 wrapper；每条 spawn 恰 1 条 |
| `TIASkirmishDescriptor.MissionAndUnitList_OnlyForTest` | 150 | 15 key / 98 group / 115 个不同 spawn |
| `TIASkirmishDescriptor.MissionAndTargetList_OnlyForTest` | 61 | 7 key / 26 个不同 spawn |
| `TIASkirmishDescriptor.MissionAndFriendList_OnlyForTest` | 3 | 1 key / 3 个不同 spawn |

- 每 spawn 入度 1–14：1×22、2×114、3×15、4×7、5×5、7×1、11×1、14×1。
- 最高：`S120240 Target_Empty`（TargetList key 6 里出现 13 次 + wrapper = 14）、`S120228` 11、`S120125` 7。
- **没有**任何 `TUniteAuSolDescriptor`（Modules/其他字段）、公司、牌组、`TAllUnits`、`TShowRoom*`、`TLimitationPerUnit`、`TTransportableModuleDescriptor` 指向本类（126,019 对象全属性/List/MapList/Map 递归扫描）。

### 2.3 Descriptor 目标分布（21 个）

| 目标 | 类 | 行数 |
|---|---|---:|
| Unit_M1_Abrams #19393 | TUniteAuSolDescriptor | 43 |
| Unit_PZRK_Strela_3 #19643 | TUniteAuSolDescriptor | 35 |
| Unit_M113A2 #19352 | TUniteAuSolDescriptor | 17 |
| Unit_UAZ_469B #20081 | TUniteAuSolDescriptor | 12 |
| Unit_Rangers #19733 | TUniteAuSolDescriptor | 11 |
| Unit_HEMTT #19075 | TUniteAuSolDescriptor | 8 |
| Unit_ZSU_23_4V1_Shilka #20198 | TUniteAuSolDescriptor | 6 |
| Unit_MI28A_Havoc #20420 | TUniteAuSolDescriptor | 6 |
| Unit_OH58D_Kiowa #20483 | TUniteAuSolDescriptor | 6 |
| Building_FOB_OTAN #20848 | **TUniteDescriptor** | 5 |
| Unit_ATGM_Dragon #18717 | TUniteAuSolDescriptor | 3 |
| Unit_2eme_REP_FAMAS #18649 | TUniteAuSolDescriptor | 3 |
| Unit_UH1D_Huey #20526 | TUniteAuSolDescriptor | 2 |
| Unit_AH64_Apache #20315 | TUniteAuSolDescriptor | 2 |
| TOS1_Buratino #19991、AMX_AuF1 #18682、M110_Howitzer #19337、2K22_Tunguska #18636、ZSU_57_2 #20200、BRM1K #18799、T55AM1 #19922 | TUniteAuSolDescriptor | 各 1 |

- 国别：US 90、URSS 62、ANZ 6、FR 4、NOR 2、POL 2。
- 按 UnitMovingType（161 个 AuSol 行）：5:55、1:52、3:20、8:18、6:16；FOB 5 行没有该字段。按 Category：3:99、1:29、2:17、5:8、6:8、8:5。
- **21/21 都在 `TAllUnits.PlayableUnits`**；但 3 个 `ShowInMenu[0]=False`：`Unit_2eme_REP_FAMAS`、`Unit_T55AM1`（AliasName=`DEPREC`）、`Unit_ATGM_Dragon`（AliasName=`LIGHT RIFLEMEN 90`；旧笔记 `PLAN_UNIT_OVERVIEW_UI.md` 标它是「内部生成变体」）。
- 21 个里只有 8 个在 `TShowRoomNdfDeckPack.MainUnit`（13 个不在；它们在测试里被当生成单位，不是牌组卡）。

## 3. 七个声明属性

### 3.1 `Descriptor` — ObjectReference → TUniteAuSolDescriptor | TUniteDescriptor

- 166/166。21 个目标（上表）。**可指向两种类**：20 个 AuSol（161 行）+ 1 个 FOB（TUniteDescriptor `Building_FOB_OTAN #20848`，5 行；这 5 行就是 FOB_Simple1 / FOB_ChooseNearest / FOB_ChooseNotEmpty 的 FOB）。
- 含义：这条 spawn「生成哪一种单位」。它是指向共享单位描述符的引用，不是拷贝。
- 改：要换生成对象就改此引用；**别原地改目标单位**。21/21 都是可玩单位清单成员（3 个 legacy 的 ShowInMenu[0]=False）。

### 3.2 `NbUnitByLevel` — List\<Int32\>，5 项

- 166/166，全部长度 5；25 种模式。含义：**5 个老兵等级各生成多少个**；读作 `[Rookie, Trained, Hardened, Veteran, Elite]`。
- 证据：`HighLvl` 的 18 行全部只在槽 4（Elite）有数且槽 0–3 全 0；`LowLvl` 的 44 行全部只在槽 0（Rookie）有数且槽 1–4 全 0；12 行多槽非零（`MixedLvl` 类，如 [6,0,2,0,5]、[40,0,24,0,16]、[0,2,0,1,0]）；1 行全零（`Target_Empty` 的 [0,0,0,0,0]）。槽 1–3 的名字没有带旧名的直接样本，依据 = 同名 `TLimitationPerUnit.NbUnitByLevel` 的深档与 Toolkit decks.md「Rookie, Trained, Hardened, Veteran, Elite」。
- 分布：和为 0:1、1:85、2:37、3:9、4:19、5:3、6:4、10:1、12:2、13:2、20:1、80:2（合计 541，均值 3.26，最大 80）。每槽非零计数 108/16/6/4/49，每槽最大 40/2/24/6/20。
- 高频模式：[1,0,0,0,0]×60、[2,0,0,0,0]×21、[0,0,0,0,1]×14、[0,0,0,0,4]×11、[0,1,0,0,0]×11、[0,0,0,0,2]×11、[3,0,0,0,0]×6、[4,0,0,0,0]×5、[0,2,0,0,0]×4。
- 改：直接改对应等级整数；总兵数=和；0=该等级没有。**不要改长度**。不要把它和 `TUniteAuSolDescriptor.MaxDeployableAmount`（每卡可部署数）混淆。

### 3.3 `Position` — Vector（Float32 ×3）

- 93/166 有；27 个不同坐标；**z 全部 0.0**；x 200000–1150000、y 139000–480000。缺失 73（= 测试自己选点）。
- 最高频：(260000,230000,0)×9、(630000,330000,0)×9、(410000,165000,0)×8、(650000,330000,0)×8、(1110000,225000,0)×6、(1120000,150000,0)×5、(660000,330000,0)×5、(665000,330000,0)×4、(640000,330000,0)×4、(660000,345000,0)×4、(345000,220000,0)×4。其余 16 个各 1–3 次。
- 含义：给这些测试场景（Forest / Bridge / NextToForestTop* / AlphaInZone… / ThreatenRoad / MoveSafely / Supply / FOB / Target 等）指定显式生成点；没有 Position 的简单场景由测试默认点生成。
- 换算（**推断**）：按全库距离换算 raw ÷ 74.2857 → x 2.69–15.48 km、y 1.87–6.46 km，正好落在一张 ~20 km 测试图范围内；旁证：`archive/research/rd_mod-src/development/docs/combat_map_creation.md` §39 实测 57,372 internal ≈ 772 m（≈74.3 internal/m）。**生成点用的是哪个轴/原点未实测**。
- 改：x/y 按上述 raw 单位；z 不要动（全 0）；缺省不是 (0,0,0) 而是「不指定」。

### 3.4 `SpawnInCompanies` — Bool

- 67/166 写，**全部 True**；99 未写；**0 个 False**。含义：是否把这批单位按 **company（连/公司）** 生成。
- 证据：5 个名带 `NoCompany` 的 spawn 全部未写；成对样本（同单位同数量）：
  - `Tank_LowLvl_Company` S120194 [5,0,0,0,0] True ↔ `Tank_LowLvl_NoCompany` S120178 [5,0,0,0,0] 未写；
  - `AttackHelo_LowLvl_Company` S120112 [2,0,0,0,0] True ↔ `NoCompany` S120180 同值未写；
  - `TransportAAInfantry_HighLvl_Company` S125856 True ↔ `NoCompany` S125859 未写（两者都带 TransportDescriptor）；
  - `Tank_MixedLvl_*Companies` 120128/120130 True ↔ 120127/120129（NoCompanies/NotCompanies）未写。
- 与 `TransportDescriptor` 是两件事：`Separated*` 测试把运输拆成独立 spawn 行（如 120146/120147），不用 TransportDescriptor。
- 改：要「编 company」写 True；原版没有 False，要关闭就删该属性；67 行中有 46 行同时有 Position。

### 3.5 `TransportDescriptor` — ObjectReference → TUniteAuSolDescriptor

- 28/166；只有 2 个目标：`Unit_M113A2 #19352` ×18、`Unit_UH1D_Huey #20526` ×10。分布在 19 个 wrapper（TransportAAInfantry / TransportATInfantry / TransportHeloRecon / TransportHeloAT / TransportMixed / Transports_Company_MixedLvl / MixedCompanies / MixedNoCompanies / MixedTransports / Same*Transport / CommandementList01）。
- 含义（推断，命名+测试结构）：给这组单位配的**运输载具**。例：S120115 是 Strela-3 [3,0,0,0,0] True → M113A2；S120116 Rangers [1,0,0,0,0] → UH-1D Huey；S120184/120185 同一 Strela-3 分别配 M113A2 / UH-1D（`SameInfantryDifferentTransport` 测试）。
- **不是白名单**：逐对核对 0/28 的 (cargo → transport) 对在 cargo 自己的 `TTransportableModuleDescriptor.TransportListAvailableForSpawn` 里；M113A2 出现在 3 个、UH-1D 出现在 10 个**别的**单位的白名单里。测试用了不合法配对（苏军 Strela-3 ↔ 美制 M113A2 等）。
- 也不同于 `TLimitationPerUnit.Transporter`（战役编成）和 `TShowRoomNdfDeckPack.OptionalTransport`（预制牌组包）。
- 改：指 TUniteAuSolDescriptor 的运输单位；缺省 = 不配运输。要加合法运输请查 TTransportable 白名单，不要拿这里的值当依据。

### 3.6 `FuelRatio` — Float32

- 12/166：0.1 ×7、0.5 ×1、**−1.0 ×4**。
- 8 个 0.1/0.5 行都同时写 `AmmunitionRatio`（同值），全部是 Supply / Friends 补给相关场景。0.1 行：120204/120206/120209/120210/120227（M1_Abrams）、120225/120226（AH-64）；0.5 行：120207（M1_Abrams）。
- 4 个 −1.0 行 = `Unit_HEMTT #19075` ×3（120214、120217、120220）+ `Building_FOB_OTAN #20848` ×1（120219）——**恰好都是没有 Fuel 模块的单位**（HEMTT 与 FOB 只有 Supply：HEMTT Supply #23157，FOB Supply #34308）。→ 推测 −1.0 = 「无油/无限/不适用」哨兵值；有 Fuel 的单位（M1 Fuel #38785 = 1900 L/440 s；AH-64 Fuel #34649 = 1000 L/500 s）没有 −1 行。
- 含义：生成时的初始燃油**比例**；TFuel 深档把 FuelRatio 记作「出生油量」。0.1 = 10%、0.5 = 50%。缺省 = 默认满油（推测）。
- 改：只给有 Fuel 的单位写 0–1；不要把 −1.0 抄给有 Fuel 的单位。

### 3.7 `AmmunitionRatio` — Float32

- 8/166：0.1 ×7、0.5 ×1；无 −1。**8 行全部与同值 FuelRatio 成对**：M1_Abrams ×6（120204/206/207/209/210/227）、AH-64 ×2（120225/226）。
- 含义：生成时初始弹药**比例**；用于让 AI 补给测试有「可补空间」（Supply_Simple1 / ChooseBestUnit / ChooseNearest / Friends_DispatchSupply 等）。缺省 = 默认满弹（推测）。
- 改：按 0–1 小数改，成对改 FuelRatio；原版没有只写它不写 FuelRatio 的行。

## 4. 166 条分布在哪些场景

### 4.1 102 个 wrapper 的名字族（EXPR: `$/GFX/Everything/SKIRMISH_TEST_*`）

| 名字族 | wrapper 数 |
|---|---:|
| Tank | 23 |
| Target | 21 |
| TransportAAInfantry | 14 |
| AttackHelo / TransportHeloRecon / Supply | 各 5 |
| MoveSafely | 4 |
| AA / ATInfantry_NoTransport / FOB | 各 3 |
| Friends | 2 |
| 单件（Buratino、Artillery、Howitzer、TransportHeloAT、TransportATInfantry、TransportMixed、AttackHeloAndAA、Transports_Company_MixedLvl、MixedCompanies、MixedNoCompanies、SameTransportDifferentInfantry、SameInfantryDifferentTransport、MixedTransports、CommandementList01） | 各 1（共 14） |

合计 **102 个 wrapper**，名字全部唯一；Value 长度分布 1×70、2×16、3×10、4×3、6×1、8×2（合计 166）。名字本身就是语义说明：Base=HighLvl/LowLvl/MixedLvl（对应 NbUnitByLevel 槽位）、Company/NoCompany（对应 SpawnInCompanies）、Separated*（拆成两条独立 spawn）、Transport*（配 TransportDescriptor 或并列运输 spawn）、Forest/Bridge/NextToForest/AlphaInZone/ThreatenRoad/MoveSafely/Supply/FOB/Target/Commandement/CloseToSpawn（对应 Position 与场景目的）。

### 4.2 15 个 Mission key（`MissionAndUnitList_OnlyForTest`）

| key | 内层 group 数 | spawn 引用数 | 不同 spawn | TargetList 不同 | FriendList 不同 |
|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 7 | 7 | 0 | 0 |
| 2 | 8 | 8 | 3 | 3 | 0 |
| 3 | 5 | 5 | 5 | 2 | 0 |
| 4 | 9 | 9 | 4 | 4 | 0 |
| 5 | 9 | 9 | 2 | 6 | 0 |
| 6 | 18 | 18 | 15 | 7 | 0 |
| 7 | 11 | 37 | 37 | 0 | 0 |
| 8 | 8 | 16 | 16 | 0 | 0 |
| 9 | 5 | 8 | 8 | 0 | 0 |
| 10 | 6 | 7 | 7 | 0 | 0 |
| 11 | 3 | 8 | 8 | 0 | 0 |
| 12 | 3 | 8 | 8 | 0 | 0 |
| 13 | 4 | 4 | 4 | 6 | 0 |
| 14 | 2 | 2 | 2 | 1 | 3 |
| 15 | 1 | 4 | 4 | 0 | 0 |

- 合计：UnitList **98 group / 150 引用 / 115 个不同 spawn**（去重 66 种 group 元组）；TargetList **7 key / 61 引用 / 26 不同**；FriendList **key 14 / 3 引用 / 3 不同（120225、120226、120227）**。三表并集 **144 个**（= 老 id 段 120110–120253），**22 个新 spawn 只存在于 wrapper**。
- 注意有重复：key 2 的 8 个 group 实际只有 3 个不同 spawn（120117×2、120118×4、120119×2）；key 7 的 11 个 group 共 37 条 spawn 引用且全部不同（group 内复用 8/3/3 个 wrapper，但各 group 的 spawn 不同）；同一个 wrapper 可以出现在多个 key（18 个 wrapper 是多 key 复用，如 `AA_LowLvl_Simple` 在 1/7/10）。
- key 的 MapList 顺序是 1,2,…,11,14,12,13,15（dico 同序）；上表按 key 数值排序。`TargetList 不同` 是按 key 去重后的数量（跨 key 求和 29，因复用 union 为 26）。

### 4.3 22 条只被 wrapper 引用的「新 spawn」

`125813,125819,125821,125836,125856,125859,125872,125873,125894–125899,125908,125910–125912,125917,125919,125920,125922`，分属 **13 个 wrapper**（`AA_HighLvl_Company`、`AttackHelo_HighLvl_Company`、`TransportHeloAT_HighLvl_Company`、`Tank_LowLvl_Simple_NextToForestTop1`、`TransportAAInfantry_HighLvl_Company`、`TransportAAInfantry_HighLvl_NoCompany`、`TransportMixed_HighLvl_Company`、`CommandementList01`、`Target_NoWeaponAir_CloseToSpawn`、`Target_NoWeaponGroundAndAirCloseToSpawn`、`Target_WeaponGround_VeryLight_ThreatenRoad`、`Target_WeaponGround_VeryLightWithAir_ThreatenRoad`、`Target_WeaponGround_Light_ThreatenRoad`）。

这 13 个 wrapper **不在任何 `Mission*List`、不在 dico 的 15 个 key 列表、也没有任何 ObjectReference 入边**；它们只有 `TEugBListPBaseClass.Value`（→ spawn）和 EXPR 名。→ 是后加但没接进两套列表的孤儿，还是靠 EXPR 名在别处被读，未知。

## 5. 谁引用它 / 它引用谁（引用图）

### 5.1 `TIASkirmishDescriptor #119948`（`$/GFX/Everything/IA_Test`）

- **唯一入边**：`TIASkirmishList #119925.IATestAntiRegressionDescriptor`。`TIASkirmishList` 是 top=True 的孤根（0 入边、无 EXPR 路径）；`#119948` 有 EXPR 路径 `IA_Test`、`NeverMiss=True`、`NoCrit=True`、`GeneralStrategy→TIAGeneralStrategy #120254`（StrategyName hash 776944135737，FirstGenerator→`TSequenceGeneratorDescriptor_Wargame #120500`）。
- 三个 MapList 都是 `MapList<enum, List<List<TUnitSpawnInfos>>>`（NDF 里 key 是 Int32；RTTI 是 `TEnumTestType`）。`MissionAndUnitList` 15 key 是全量；TargetList 只有 2,3,4,5,6,13,14；FriendList 只有 key 14。
- 名字与上游字段的 “OnlyForTest / IA_Test / IATestAntiRegression” 一致 → **AI 反回归测试**配置，不是普通遭遇战 AI 配置。
- `TIASkirmishList` 另有 `IAStrategyListForSoloCampaign` 22 个 `TIAGeneralStrategy` 与 `IAStrategyConfiguration`（3 个 key 0/1/2 → 4 子 key → strategy 列表）；这些是常规 AI 策略，不引用本类。

### 5.2 TEugB 的包装与镜像

- **102 个 wrapper**（`TEugBListPBaseClass`）：EXPR 名 `SKIRMISH_TEST_*`；Value 长度 1–8；166 条引用 = 166 个不同 spawn。每个 spawn **恰好 1 个 wrapper**。
- **dico #125932**：`TEugBDicoPBaseClass.Value` 是 15 个 `TEugBInteger` key（#123122=1、#123123=2、#123130=3、#123131=4、#123132=5、#125938=6、#125940=7、#125942=8、#125944=9、#125801=10、#125947=11、#125949=14、#125951=12、#125953=13、#125955=15）→ 15 个 TEugBListPBaseClass 列表（98 槽 / **66 个不同 wrapper**）。逐 key 比较 group 元组：**15/15 相等**（对应 MissionAndUnitList 的 15 个 key）。dico 只镜像 UnitList，不镜像 TargetList/FriendList。
- dico 自身 **0 条 ObjectReference 入边**（只有 EXPR 名 `Test_MissionAndUnitList`）。**运行时读 dico 还是直接读 TIASkirmishDescriptor 未知**。
- **102 − 66 = 36 个 wrapper 不被 dico 引用**：21 个只被 TargetList 引用、2 个只被 FriendList 引用、13 个（上面 4.3 的孤儿）不在任何列表。→ 旧 TEugB 深档写的「102 个 wrapper 都被镜像共享」需要按此校正：102 是「有 Value→spawn 入边的 wrapper 数」，dico 只包了 66 个。
- 旧 TEugB 深档的「dico 与 MissionAndUnitList 15/15 相等」本轮按 **group 的 spawn 元组** 复核成立；但两边不是同一批对象边（sk 直接指 spawn，dico 经 wrapper），且覆盖率不同（见上）。

### 5.3 对比：容易混淆的其它 spawn/transport 表

| 项 | 是什么 | 为什么不是本类 |
|---|---|---|
| `TUniteAuSolDescriptor.Modules` | 单位模块 | 本类不是模块，不在 Modules；T-34 完全不涉及本类 |
| `TTransportableModuleDescriptor.TransportListAvailableForSpawn` | 可选的部署运输白名单 | 本类 `TransportDescriptor` 0/28 在白名单（不是同一事） |
| `TLimitationPerUnit`（3,881） | 战斗群编成数量 × 老兵等级 | 名字恰有同名 `NbUnitByLevel`，但它是战役限制，不是 AI 测试生成 |
| `TShowRoomNdfDeckPack.OptionalTransport` / `OptionalSuperTransport` | 预制牌组包的可选运输 | 160 个牌组包的字段，不是本类 |
| `TShowRoomNdfDeckPack.MainUnit` | 预制牌组包主单位 | 157 条；本类只有 8 个 Descriptor 目标出现在 MainUnit |
| `TEugBListPBaseClass` / `TEugBDicoPBaseClass` | 通用动态值容器 | 本类的 wrapper/dico 载体；它们是容器不是 spawn 描述 |

## 6. 典型样本全值

```text
S120110  SKIRMISH_TEST_AA_LowLvl_Simple
  Descriptor=Unit_ZSU_23_4V1_Shilka #20198  NbUnitByLevel=[1,0,0,0,0]
  Position=— SpawnInCompanies=— TransportDescriptor=— FuelRatio=— AmmunitionRatio=—
  UnitList keys 1,7,10

S120115  SKIRMISH_TEST_TransportAAInfantry_LowLvl_Company
  Descriptor=Unit_PZRK_Strela_3 #19643  NbUnitByLevel=[3,0,0,0,0]
  Position=— SpawnInCompanies=True  TransportDescriptor=Unit_M113A2 #19352  FuelRatio=— AmmunitionRatio=—
  UnitList keys 1,9,10

S120207  SKIRMISH_TEST_Supply_ChooseBestUnit
  Descriptor=Unit_M1_Abrams #19393  NbUnitByLevel=[0,1,0,0,0]
  Position=(410000,165000,0)  SpawnInCompanies=True  TransportDescriptor=—
  FuelRatio=0.5  AmmunitionRatio=0.5
  UnitList key 11

S120214  SKIRMISH_TEST_FOB_Simple1
  Descriptor=Unit_HEMTT #19075  NbUnitByLevel=[0,1,0,0,0]
  Position=(410000,165000,0)  SpawnInCompanies=True  TransportDescriptor=—
  FuelRatio=-1.0  AmmunitionRatio=—
  UnitList key 12

S120240  SKIRMISH_TEST_Target_Empty
  Descriptor=Unit_UAZ_469B #20081  NbUnitByLevel=[0,0,0,0,0]
  Position=— SpawnInCompanies=— TransportDescriptor=— FuelRatio=— AmmunitionRatio=—
  TargetList key 6（出现 13 次）+ wrapper=入度 14

S125908  SKIRMISH_TEST_Target_NoWeaponAir_CloseToSpawn（新 id；只在 wrapper）
  Descriptor=Unit_OH58D_Kiowa #20483  NbUnitByLevel=[0,0,0,0,1]
  Position=(660000,345000,0)  SpawnInCompanies=— TransportDescriptor=— FuelRatio=— AmmunitionRatio=—
```

## 7. 共享与复用

- **spawn 对象本身不共享给多个 wrapper**：166 条 ↔ 102 个 wrapper，166 条 Value 引用全部不同（每条 spawn 只进 1 个 wrapper）。
- **但 Mission 列表会反复复用同一条 spawn**：144 条老 spawn 被 `Mission*List` 引用 1–13 次（总入度 1–14）。例：`S120240 Target_Empty` 14 次、`S120228` 11 次、`S120125` 7 次；多 key 复用 wrapper（18 个）导致同一 spawn 在多个 mission 同时出现。**改一条会同时命中所有引用**。
- **wrapper 复用**：66 个 wrapper 在 dico 的 98 个槽里重复（如 key 2 的 8 个 group 只由 3 个不同 wrapper 组成）。13 个 wrapper 是完全孤儿。
- **目标单位共享**：`Descriptor` 的 21 个目标都是全局共享单位（M1_Abrams 被 43 行引用）；`TransportDescriptor` 的 2 个也是共享单位（18 / 10 行）。要换就换引用，别改被指对象。
- **无 `ClassNameForDebug`**：它们靠 id 区分，不能按名字找。

## 8. 怎么用 / 怎么改

**普通单位拼装 / 平衡修改**：不要用本类。它不在 T-34 的 ObjectReference 闭包，也不在 `Modules`；改它对单位属性、武器、运输白名单、牌组、`/unit` 页面没有任何作用（除非你专门做 AI 测试）。

**改测试场景（研究 / 实验用，未实机）**：

1. 用 EXPR 名定位 wrapper：`$/GFX/Everything/SKIRMISH_TEST_<名>` → `TEugBListPBaseClass`；读它的 `Value` 得 1–8 条 spawn。
2. 单条修改：改该 spawn 的 `Descriptor` / `NbUnitByLevel` / `Position` / `SpawnInCompanies` / `TransportDescriptor` / `FuelRatio` / `AmmunitionRatio`。用 /unit 式对象页（若编辑器支持）或现有 NDF 编辑/重建通道（如 `core/ndf_build.py` 一系；不在此承诺具体接口）。
3. 新增一条：克隆已有 `TUnitSpawnInfos`（不要改共享 goal 单位）→ 追加到对应 wrapper.Value；若要被 `Mission*List` 看到，还要把同一 #id 追加到 `TIASkirmishDescriptor.MissionAndUnitList_OnlyForTest[key]` 的对应内层 group；若要维持 dico 镜像，在 `TEugBDicoPBaseClass #125932` 对应 key 的 TEugBListPBaseClass 列表里加/换 wrapper。只改一边 = 两份表示不一致（运行时读哪边未知）。
4. 新增场景：新建 `TEugBListPBaseClass`（Value=新 spawn 列表）+ EXPR 名 `$/GFX/Everything/SKIRMISH_TEST_<新名>`，再接入 dico/sk 的 key；没有游戏内「取名启用」入口可查。
5. **先查 inbound**：要改的 spawn 被几个 key 引用（尤其 Target_Empty 这类），再决定 clone 还是原地改。
6. 建议实验见 §12；至少 SPAWN-T1 能先定性「改它到底影响不影响普通对局」。

## 9. 坑

- **别把它当模块**：不在 Modules、无 selector/Default；接不进单位图。
- **别被 `OnlyForTest` 骗**：三个字段名带 OnlyForTest，起点字段是 `IATestAntiRegressionDescriptor`，描述符 EXPR 名 `IA_Test`。正常 skirmish 是否忽略它未实测，但不要当常规 AI 配置。
- **两套表示**：sk 列表直接引用 spawn（150/61/3 条）；TEugB wrapper+dico 是另一套（166 条）。dico 只镜像 UnitList 的 66 个 wrapper（98 槽），不镜像 Target/Friend；13 个 wrapper 是无列表孤儿。
- **22 个新 spawn 只被 wrapper 引用**，没有 Mission*List 入边。
- **未写 ≠ 0/False**：99 行无 SpawnInCompanies、73 行无 Position、138 行无 TransportDescriptor、154 行无 FuelRatio、158 行无 AmmunitionRatio。不要「补默认值」。
- **SpawnInCompanies 只有 True**，没有 False；要关就删属性。5 个 NoCompany 全未写。
- **NbUnitByLevel 必须 5 项**，槽 0=Rookie…4=Elite（0/4 有 HighLvl/LowLvl 直证，1–3 靠同名 TLimitationPerUnit/decks.md 推断）。全零的 [0,0,0,0,0] 是原版 `Target_Empty`，不是坏数据。
- **Position 的换算**：raw ÷74.2857 得米是推断（x 2.69–15.48 km、y 1.87–6.46 km，像 ~20 km 图）；z 全 0；缺省不是原点。
- **TransportDescriptor 0/28 在白名单**：不要当合法可部署运输；两辆运输车只在别家白名单。也≠ `TLimitationPerUnit.Transporter`、≠ `TShowRoomNdfDeckPack.OptionalTransport`。
- **FuelRatio −1.0** 只出现在无 Fuel 的 HEMTT/FOB（4 行）；别抄到有 Fuel 单位。0.1/0.5 是与 AmmunitionRatio 成对同值的比例。
- **Descriptor 跨两类**：20 个 AuSol + 1 个 FOB（TUniteDescriptor `Building_FOB_OTAN #20848`，5 行）。强制类型转换会踩空。3 个目标是 ShowInMenu[0]=False 的 legacy（2eme_REP_FAMAS、T55AM1、ATGM_Dragon）。
- **共享**：`Descriptor`/`TransportDescriptor` 的目标是全库共享单位；166 条 spawn 各有一个 wrapper，但 Mission 列表入度最高 14。改前先看 inbound。
- **EXE 有 `ZoneId`** 这个名字（TUnitSpawnInfos 字符串区），但 NDF 的 CLAS 只有 7 属性、0 实例写它；不要擅自往 NDF 里补。EXE 还有 `TIASkirmishDescriptor` 的 Limits/IgnoredVersions/NationDeck 与 `TIASkirmishList` 的 IAStrategyOverrideByMap（NDF 均未声明）。
- **旧 TEugB 深档「102 个 wrapper 都被镜像/共享」需校正**：dico 实际只引用 66 个（其余 36 个：21 target-only + 2 friend-only + 13 无列表）。
- **本类不是 TUniteAuSolDescriptor**：没有 DescriptorId/Modules/_ShortDatabaseName；不要拿它克隆单位。

## 10. 证据与复核（数据 + 社区/本地资料）

- 源文件：1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类；`class_id=332` TUnitSpawnInfos，166 个实例、7 属性（prop_id 1827–1833），无 ClassNameForDebug，全部 top=False。
- 填充与 distinct 见 §2.1（与 schema_reference 逐项一致；`objects=166`）。
- 入边 380 条（2 源类），出边 194 条（Descriptor 166 + Transport 28）；详见 §2.2。全 126,019 对象递归扫描，无第三源类。
- Descriptor 目标 21 个（20 AuSol ×161 行 + FOB ×5 行）；按国别/移动类型见 §2.3。21/21 在 PlayableUnits；3 个 ShowInMenu[0]=False；8/21 在 ShowRoom MainUnit。
- NbUnitByLevel：166×5，25 模式，和 0–80、均值 3.26、总 541；槽非零 108/16/6/4/49；HighLvl 18 行槽 4-only、LowLvl 44 行槽 0-only；多槽 12 行；全零 1 行。
- Position：93 / 27 种 / z=0；x 200000–1150000、y 139000–480000；÷74.2857 → 2692–15481 m × 1871–6462 m。坐标换算旁证：`combat_map_creation.md §39`：57,372 internal ≈ 772 m（74.3 internal/m）。
- SpawnInCompanies：67 True / 99 未写 / 0 False；NoCompany 5/5 未写；成对比较见 §3.4（46/67 同时有 Position）。
- TransportDescriptor：28 / 2 目标（19352×18、20526×10）；19 个 wrapper；逐对白名单核对 0/28；两车在别家白名单出现次数 3/10。
- FuelRatio 12 / AmmunitionRatio 8，0.1/0.5 成对同值 8 行；−1.0 的 4 行单位没有 Fuel 模块（HEMTT/FOB 只有 Supply）；有 Fuel 的 M1 #38785（1900/440）、AH-64 #34649（1000/500）。
- wrappers：102 个、166 条、102 个唯一 EXPR 名；长度 70/16/10/3/1/2；家族计数见 §4.1。
- Mission：UnitList 15 key / 98 group / 150 refs / 115 distinct；Target 7 key / 61 / 26；Friend 1 key / 3 / 3；并集 144，余 22 个仅 wrapper。key 顺序与 group 数/引用数见 §4.2。
- dico：15 key（TEugBInteger 1..15）→ 15 列表 → 98 槽 / 66 distinct wrapper；与 UnitList 15/15 group 元组相等；36 个 wrapper 不在 dico（21+2+13）。
- 上游：`TIASkirmishList #119925`（top=True、0 入边、无 EXPR）→ `IATestAntiRegressionDescriptor` → `#119948`（`IA_Test`；NeverMiss=True、NoCrit=True、GeneralStrategy #120254）是唯一入边；`#119925` 另含 22 个 solo 策略 + 3-key IAStrategyConfiguration。
- RTTI：`TUnitSpawnInfos@IAStrat@IA@Eugen`；`TFastHashMap<TEnumTestType, evector<evector<refptr<TUnitSpawnInfos>>>>`（re_rtti.txt 11847–11858、12001）→ 结构、命名空间、enum key 的硬证据。
- EXE：`WarGame3.exe.orig` 偏移 23014700–23014792 的反射字符串：TUnitSpawnInfos、TransportDescriptor、SpawnInCompanies、**ZoneId**、FuelRatio、AmmunitionRatio；邻近还有 TIASkirmishDescriptor 的额外字段名。NDF 类无 ZoneId。
- 社区：无本类专文。web_search 查过 `"TUnitSpawnInfos"`、`"UnitSpawnInfos"`、`"SpawnInCompanies"`、`"MissionAndUnitList_OnlyForTest"`、`"IATestAntiRegressionDescriptor"`、`"UnitSpawnInfos" "IAStrat"` → 无相关结果；本地 archive/research 的 Toolkit / rd_mod / patcher / mod-manager 对 `TUnitSpawnInfos|SpawnInCompanies|MissionAndUnitList` 0 命中（TEugB 深档同结论）。
- 旧档校正：old bigmek schema 166 objects/7 props（仅计数）；TEugB 深档「102 wrapper 共享」→ dico 只有 66；「15/15 全等」按 group 元组成立。

## 11. 实验规格（全部 not_run，由 lead 统一测试通道执行；本 Agent 未启动游戏）

| id | 实验 | 判读 |
|---|---|---|
| SPAWN-T1-scope | 副本改 `S120110` 的 Descriptor（Shilka→M1_Abrams），另克隆改 NbUnitByLevel [1,0,0,0,0]→[0,0,0,0,3]。分别跑普通 AI vs AI skirmish 与（如能触发）IA_Test/IATestAntiRegression。 | 只有 IA_Test 变 → 仅测试；普通对局也变 → 存在常规消费者。 |
| SPAWN-T2-level-slots | 克隆 `S120194`（Tank_LowLvl_Company [5,0,0,0,0]）5 份，把 5 只分别放槽 0..4；运行 IA_Test 看生成单位的经验等级。 | 槽 0=Rookie…4=Elite（高→低）。 |
| SPAWN-T3-spawn-in-companies | 比较 `S120194`（True）vs `S120178`（未写）[5,0,0,0,0]；并克隆 178 补 True；看是否编成 company/队形/分组。 | True→company；未写→不编；补 True 复现。 |
| SPAWN-T4-position | 运行含 `S120131`（InForestTop1，1120000,150000,0）与 `S120134`（Bridge，200000,480000,0）的场景，记录地图实际落点，验 ÷74.2857 与 z=0。 | 落点=按换算坐标则坐实；若量级不同则改换算。 |
| SPAWN-T5-transport-descriptor | 比较 `S120200`（Strela-3 + M113A2 TransportDescriptor）与删掉 TransportDescriptor 的副本；看是否生成/绑定 M113A2、是否做白名单校验（该对 0/28 在白名单）。 | 触发运输→语义成立；0/28 说明测试绕过白名单。 |
| SPAWN-T6-fuel-ammo | 运行 Supply_ChooseBestUnit（S120206/207：0.1/0.1 与 0.5/0.5）、FOB_Simple1（S120214 HEMTT FuelRatio −1）、Friends_DispatchSupply（S120225 AH-64 0.1/0.1），读开局油弹条与补给需求。 | 0.1/0.5→10%/50%；−1=无 Fuel 哨兵。 |
| SPAWN-T7-dual-representation | 只改 wrapper `#125810.Value`（S120110→别的），保持 MissionAndUnitList[key=1] 里 S120110 不动；运行 IA_Test 看哪份生效。另把 13 孤儿里的 `#125812` 挂进 dico key1。 | 确认运行时读 dico/wrapper 还是直接读 sk 列表；孤儿是否被读。 |

## 12. 不确定项（open questions）

1. **运行时作用域**：是否真的只用于 AI 反回归测试？OnlyForTest / IA_Test / IATestAntiRegression 三名一致，但无源码、未实机；普通 skirmish 是否完全不读未知（SPAWN-T1）。
2. **Mission key 1..15（TEnumTestType）语义**：是地图/难度/测试组编号？NDF 没有把 key 联到地图或场景的字段；15 个 key 的 group 数 6,8,5,9,9,18,11,8,5,6,3,3,4,2,1。
3. **13 个孤儿 wrapper / 22 个新 spawn**：只在 wrapper.Value 与 EXPR 名，不在 Mission*List、dico 或任何入边；是后加未接线还是另取？
4. **两套表示谁被读**：sk 直接引用 vs TEugB wrapper/dico（dico 0 入边，只镜像 66 wrapper）。两边是否同步、运行时读取哪个？
5. **ZoneId**（EXE 可见的疑似第 8 属性）类型/语义；NDF CLAS 只 7 属性、0 使用。是生成区域开关吗？
6. EXE 额外名字：TIASkirmishDescriptor 的 LimitationsByMission / IgnoredVersions / NationDeck；TIASkirmishList 的 IAStrategyOverrideByMap——NDF 类未声明，残留/未来/另一版 schema？
7. **SpawnInCompanies** 确切语义（company 编组 vs AI company 分配？）；只有 True、缺反例。
8. **Position 坐标系**：x/y 是否地图世界坐标、原点在哪、÷74.2857 是否就是米、z=0 是否贴地。
9. **FuelRatio −1** 是否无限/不适用；为什么无 Fuel 的 HEMTT/FOB 要写；0.1 是 FuelCapacity 的 10% 还是别的基准；AmmunitionRatio 如何映射到各武器存量。
10. **NbUnitByLevel 槽 1–3** 名称顺序（Trained/Hardened/Veteran）只是同名字段推断；0/4 有 HighLvl/LowLvl 直证。
11. **TransportDescriptor 的 0/28 白名单失配**：测试故意绕过还是字段另有语义（例：从该运输生成）；3 组不同 cargo/transport 交叉似在测「选择运输」逻辑。
12. **5 个 FOB 行都只指 Building_FOB_OTAN #20848**，从不用 NK/Varsovie：FOB 测试只需要 OTAN 版？
13. **id 两段（120110–120253 与 125813–125922）**：后加测试的版本/来源未知。
14. **为何用 legacy/内部变体**（ATGM_Dragon、2eme_REP_FAMAS、T55AM1，ShowInMenu[0]=False）做测试单位。
15. **TIASkirmishList #119925 top=True 但无 EXPR 路径**、TIASkirmishDescriptor 有路径 `IA_Test`：真正的入口（命令行/开发菜单/隐藏场景）在哪？

## 13. 来源

- [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2（档案标准）
- `data/reports/schema_reference.json` → `TUnitSpawnInfos`（166 objects；fill 166/166/93/67/28/12/8）
- `data/ndf/everything.ndfbin`（全量只读重算；class 332；SHA-256 `6b829a65…`）
- `docs/modules/deep/TUniteAuSolDescriptor.json/.md`（TUnitSpawnInfos 161+28 入边；21 个描述符）
- `docs/modules/deep/TEugBWideString.json/.md`（TEugB wrapper/dico；MissionAndUnitList 镜像；EXPR 名）
- `docs/modules/deep/TFuelModuleDescriptor.json/.md`（FuelRatio 出生油量；Fuel 覆盖 1,730；无 Fuel 的 66 补给单位）
- `docs/modules/deep/TTransportableModuleDescriptor.json/.md`（28 条、0/28 白名单；TransportListAvailableForSpawn）
- `docs/modules/deep/TLimitationPerUnit.json/.md`（同名 NbUnitByLevel 5 槽 = Rookie…Elite 先例）
- `docs/modules/deep/TIAStratModuleDescriptor.json/.md`、`TUniteDescriptor.json/.md`
- `docs/UNIT_SCHEMA.md` L320；`docs/NDF_DATA_GRAMMAR.md` L404–407；`docs/UNIT_AUTHORING_GUIDE.md`（÷74.2857、÷52）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md`（Rookie/Trained/Hardened/Veteran/Elite）与 `values-and-ownership.md`（÷74.285714；Unset≠0）
- `archive/research/rd_mod-src/development/docs/combat_map_creation.md` L268–269（57,372 internal ≈ 772 m）
- `archive/shelved/reverse_engineering/re_rtti.txt` 行 11847–11858、12001（TUnitSpawnInfos@IAStrat；TFastHashMap<TEnumTestType, …>）
- `archive/shelved/docs/PLAN_UNIT_OVERVIEW_UI.md`（Unit_ATGM_Dragon 内部生成变体）
- `archive/shelved/bigmek_data/schema/class_schema_all.json`（旧 schema 166/7）
- `data/orig/WarGame3.exe.orig`（EXE 字符串表 23014700–23014792：… ZoneId …）
- Web：`"TUnitSpawnInfos"` 等 6 组关键词检索无相关结果；通用社区参考 <https://github.com/ResidentMario/wargame-data>（无本类专文）
