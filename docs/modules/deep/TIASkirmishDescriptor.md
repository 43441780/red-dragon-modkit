# TIASkirmishDescriptor · AI 反回归测试描述符（IA_Test / AI 遭遇战描述符）

> 机器可读版：[`TIASkirmishDescriptor.json`](../../../data/modules/deep/TIASkirmishDescriptor.json) · 上游：`TIASkirmishList`（pending，未建 md） · 下游：[TIAGeneralStrategy](TIAGeneralStrategy.md) → [TMacroActionDescriptor_Test](TMacroActionDescriptor_Test.md) · 相关：[TUnitSpawnInfos](TUnitSpawnInfos.md)、[TEugBDicoPBaseClass](TEugBDicoPBaseClass.md)、[TEugBListPBaseClass](TEugBListPBaseClass.md)
> 状态：`needs_test`（结构/计数/引用确定；运行时语义与触发入口是强推断，8 条实验 `not_run`） · confidence：推测 · 复核：2026-12-22 · 作者：deep-ia-skirmishdesc
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a…9dc2c8`，126,019 对象 / 375 类），EXE 只读 `data/orig/WarGame3.exe.orig`

## 0. 一句话

**`TIASkirmishDescriptor` 是 IAStrat 的唯一描述符实例 `#119948`（EXPR `$/GFX/Everything/IA_Test`）：把一条“14 个 Test 宏的 AI 测试策略”（`GeneralStrategy → TIAGeneralStrategy #120254 → #120500`）与三张按 `TEnumTestType` 分组的 `TUnitSpawnInfos` 名单绑在一起——`MissionAndUnitList` 15 key / 98 组 / 150 引用 / 115 不同 spawn、`MissionAndTargetList` 7 key / 54 组 / 61 / 26、`MissionAndFriendList` 1 key / 2 组 / 3 / 3——再加 `NeverMiss=True`、`NoCrit=True`。唯一入边是 `TIASkirmishList #119925.IATestAntiRegressionDescriptor`；它不是单位模块。**

## 1. 它是什么

### 1.1 身份与名称

| 项 | 值 |
|---|---|
| 类名 / class_id | `TIASkirmishDescriptor` / **329** |
| 实例 | **1 个：#119948**，top-level=True，fill 6/6 = 1.0；单实例类共 144 个（并列 232–375 / 375） |
| RTTI | `.?AVTIASkirmishDescriptor@IAStrat@IA@Eugen@@`（`re_rtti.txt:11987`） |
| EXPR 导出 | **`$/GFX/Everything/IA_Test`**（全 EXPR 15,874 条路径唯一；top-level 对象） |
| 持有者 | `TIASkirmishList #119925.IATestAntiRegressionDescriptor`（prop 1812，class 327）——`TIASkirmishList` 自带 TSingleton 形态（`re_rtti.txt:12003–12004`），其唯一实例 top、**无 EXPR**、**0 OREF 入边** |
| EXE 源文件名旁证 | 0x15f2f50 起法文消息：*「… Nombre de stratégies disponibles (cf. IASkirmishDescriptors.ndf) : …」* |
| 中文名 | deep_state 用「AI遭遇战描述符」；更准确的语义名是 **AI 反回归（anti-regression）测试描述符** |

名称链全部自洽：`TIASkirmishList.IATestAntiRegressionDescriptor` → `TIASkirmishDescriptor` 的 EXPR `IA_Test` → 字段后缀 `*_OnlyForTest` → wrapper `SKIRMISH_TEST_*` → `TMacroActionDescriptor_Test / TMacroAction_Test / TTreeGenerator_Test / TActionIA_DumpTestResult`。**“Skirmish” 在这里是 AI 测试场景，不是普通遭遇战模式配置。**

### 1.2 Schema（6 个声明属性，全部填满）

`n.properties` 中 class 329 的声明顺序 = 对象内顺序（1817→1822）：

| prop_id | 属性名 | NDF 类型 | 唯一实例的值 | 填充 |
|---:|---|---|---|---|
| 1817 | `MissionAndUnitList_OnlyForTest` | MapList (0x12) | MapList[15] → 每 key `List<List<OREF→TUnitSpawnInfos>>` | 1/1 |
| 1818 | `MissionAndFriendList_OnlyForTest` | MapList (0x12) | MapList[1]（key 14） | 1/1 |
| 1819 | `MissionAndTargetList_OnlyForTest` | MapList (0x12) | MapList[7]（keys 2,3,4,5,6,13,14） | 1/1 |
| 1820 | `NeverMiss` | Bool (0x00) | True | 1/1 |
| 1821 | `NoCrit` | Bool (0x00) | True | 1/1 |
| 1822 | `GeneralStrategy` | ObjectReference (0xBBBBBBBB) | → `TIAGeneralStrategy #120254`（class 328） | 1/1 |

- schema_reference 的 samples：`GeneralStrategy`→TIAGeneralStrategy；Friend 的 sample 印成 `'Map[1]'`，但**原始类型是 0x12 MapList[1]**（0x22 Map 是另一个类型）；Target=`MapList[7]`；Unit=`MapList[15]`；两个 Bool=`True`。它的 auto 中文直译（“任务friend列表仅判定”等）是机器标签，不是官方名。
- `MissionAnd*` 的结构是 **内联** `MapList<Int32, List<List<ObjectReference>>>`；key 直接是 4 字节 Int32 + 类型字，不是 `TEugBInteger`；value 是内联 List，**不是** `TEugBListPBaseClass` wrapper。
- RTTI 唯一的 map trait：`TFastHashMap<TEnumTestType@IAStrat@IA@Eugen, evector<evector<refptr<TUnitSpawnInfos>>>>`（`re_rtti.txt:11848–11851`、`:12082`）；`TMacroActionDescriptor_Test.TestType` 的 trait 是同一 enum（`:12102`）。NDF 里 key 只是 Int32，所以 **key=TEnumTestType 是强推断**；EXE 注册对三张表都调用同一个工厂 `0xff9d30`（见 §5.3），三表同型是硬证据。
- 别名/同类区分：`MissionAndUnitList_OnlyForTest` 这个属性名全库只在本类声明，没有别名；`TIASkirmishList` 是另一个类（327），不要把它那 3 个属性算进来。

### 1.3 实例、EXPR 与相邻 id

- `#119948` 是 class 329 的唯一实例，top-level（TOPO 成员），EXPR 唯一路径 `IA_Test`。
- 反图入边只有 `#119925.IATestAntiRegressionDescriptor` 1 条；#119925 是孤根（0 入边、无 EXPR）。所以 **反向闭包 = {#119948, #119925}**，T-34 #19914 到不了。
- id 的邻居：119947、119949 都是 `TIAGeneralStrategy`（策略块 119926–119955），#119948 像被插在策略 id 段里（生成顺序未知）；#119925 在它前面 23 个 id，是带三属性的 `TIASkirmishList`。
- 前向闭包（只走 OREF，含自身）= **3,295 对象 / 173 类**：TUnitSpawnInfos 144、TUniteDescriptor 49、TUniteAuSolDescriptor 33、TMacroActionDescriptor_Test 14…；**不含任何 TEugB***（#125932 dico 不在其中），也不含 #19914。
- `data/editor/project.json` 对 TIASkirmishDescriptor / 119948 / TIASkirmishList / IATestAntiRegression / MissionAndUnitList / NeverMiss 均 0 命中——`/unit` 看不到它。

## 2. 原始字节布局（手工 patch 用）

全部是 **`Ndf.data` 偏移**（`Ndf.load()` 解压后的数据，**含 40 B 头**）；`NdfEditor` 的 body 偏移 = 这些值 − 40。

- 记录：`17,877,356 .. 17,882,462`（**5,106 B**）；`17,877,356` = class_id 329；`17,882,458` = END `0xABABABAB`；下一对象 #119949 从 `17,882,462` 开始。
- 记录结构：`class_id(4)` + 6 × `(prop_id(4) + value)` + END(4)。

| 属性 | prop_id@ | value_start..end（Ndf.data） | 字节 | 形态 |
|---|---:|---|---:|---|
| MissionAndUnitList | 17,877,360 | 17,877,364 .. 17,880,796 | 3,432 | `0x12` + count 15 + … |
| MissionAndFriendList | 17,880,796 | 17,880,800 .. 17,880,888 | 88 | `0x12` + count 1 + … |
| MissionAndTargetList | 17,880,888 | 17,880,892 .. 17,882,420 | 1,528 | `0x12` + count 7 + … |
| NeverMiss | 17,882,420 | 17,882,424 .. 17,882,429 | 5 | `0x00` + 1B value（**值字节 17,882,428**） |
| NoCrit | 17,882,429 | 17,882,433 .. 17,882,438 | 5 | `0x00` + 1B value（**值字节 17,882,437**） |
| GeneralStrategy | 17,882,438 | 17,882,442 .. 17,882,458 | 16 | `0x09 0xBBBBBBBB oid cid`（oid@17,882,450=120254，cid@17,882,454=328） |

- **MapList 布局**：头 `type(4)+count(4)`；每 entry = `key 8B`（type 0x02 + Int32）+ `value List`（头 8B + 每组 8B 头 + 每个 spawn 16B OREF）。整张 UnitList 的校验：`8 + 15×8 + 15×8 + 98×8 + 150×16 = 3,432` ✔；Friend `8+8+8+16+48=88` ✔；Target `8+7×8+7×8+54×8+61×16=1,528` ✔。
- **OREF 是 16 B**（`0x09` + `0xBBBBBBBB` + oid + cid），不是 8 B；cid 必须等于目标对象 class_id（spawn=332，strategy=328）。
- 例：UnitList key1 第 0 组 = `AA_LowLvl_Simple`，唯一 spawn 的 OREF 从 `17,877,396` 开始（oid@17,877,404=120110，cid@17,877,408=332）。三个 MapList 的每个 entry 起始偏移见 JSON `raw_layout.maplist_entry_offsets`。

## 3. 三张 Mission 表

### 3.1 MissionAndUnitList_OnlyForTest（15 key）

MapList[15]，**key 存储顺序 `[1,2,3,4,5,6,7,8,9,10,11,14,12,13,15]`**（不是数值序；集合 = 1..15）。

| key | 组数 | 引用 | 不同 spawn | 主题（wrapper 名去掉 `SKIRMISH_TEST_`；`UnitList` 与 dico 逐 key 展开相同） |
|---:|---:|---:|---:|---|
| 1 | 6 | 7 | 7 | AA_LowLvl_Simple、AttackHelo_LowLvl_Simple / _Company、AttackHeloAndAA_LowLvl、TransportAAInfantry_LowLvl_Company、TransportHeloRecon_LowLvl_Simple |
| 2 | 8 | 8 | 3 | Buratino_HighLvl_Simple ×2、Artillery_HighLvl_Simple ×4、Howitzer_HighLvl_Simple ×2 |
| 3 | 5 | 5 | 5 | AttackHelo_HighLvl_Simple、AA_HighLvl_Simple、Tank_HighLvl_Simple、Tank_HighLvl_Company、TransportAAInfantry_HighLvl_Simple |
| 4 | 9 | 9 | 4 | 同上 4 种高阶单位：AttackHelo×2、AA×2、Tank Simple×3、Tank Company×2 |
| 5 | 9 | 9 | 2 | Target_NoWeaponGround_Solo ×6、TransportATInfantry_HighLvl_Company ×3 |
| 6 | 18 | 18 | 15 | 坦克森林走位 18 组（Tank_MixedLvl_*NextToForestTop1、LowLvl_Simple_InForest/NextToForest/Bridge/Alpha/Bravo、HighLvl_Company_NextToForestTop1/2；3 个 LowLvl 组各重复 1 次） |
| 7 | 11 | 37 | 37 | 运输选择（SeparatedSimple/Company、PickTransportEqual/ExcessInfantry/ExcessTransport/MixCompanies、CompanyMatchMoreInfantry/Transport；组大小 1–8） |
| 8 | 8 | 16 | 16 | NoCompany 与配对：Tank_LowLvl_NoCompany、TransportAAInfantry_LowLvl_NoCompany、AttackHelo_LowLvl_NoCompany、TransportHeloRecon_LowLvl_NoCompany、SameTransportDifferentInfantry、SameInfantryDifferentTransport、MixedTransports、MixedNoCompanies |
| 9 | 5 | 8 | 8 | Tank/TransportAAInfantry/AttackHelo/TransportHeloRecon_LowLvl_Company、MixedCompanies |
| 10 | 6 | 7 | 7 | AA_LowLvl_Simple、TransportAAInfantry_LowLvl_Simple/Company、TransportHeloRecon_LowLvl_Simple/Company、Transports_Company_MixedLvl |
| 11 | 3 | 8 | 8 | Supply_Simple1、Supply_ChooseBestUnit、Supply_ChooseNearest |
| 12 | 3 | 8 | 8 | FOB_Simple1、FOB_ChooseNearest、FOB_ChooseNotEmpty |
| 13 | 4 | 4 | 4 | MoveSafely_WithoutEnemies、MoveSafely_Simple1、MoveSafely_Simple2、MoveSafely_Complexe |
| 14 | 2 | 2 | 2 | Supply_Helico、Supply_Tank |
| 15 | 1 | 4 | 4 | MixedCompanies（4 个 spawn：#120196 PZRK_Strela_3、#120197 Rangers、#120198 M1_Abrams、#120199 ZSU_23_4V1_Shilka） |
| **合计** | **98** | **150** | **115** | 66 个不同 wrapper 序列；引用次数 48×1、9×2、6×3、2×4、1×6 |

- **不是 15 个 1:1 的独立“兵种组”**：有些 key 的 spawn 被重复引用（key2 8 引用仅 3 个不同 spawn、key4 9→4、key5 9→2、key6 18→15），因为同一 wrapper 序列占多个槽（如 #125808 在 key2 出现 4 次、#125904 在 key5 出现 6 次、#125810 在 key1/7/10 各 1 次）。**改一个共享 spawn，会让这些槽全变。**
- 样本：key1 组0 = `[#120110]` → `Unit_ZSU_23_4V1_Shilka #20198`，NbUnitByLevel `[1,0,0,0,0]`；key2 组0 = `[#120117]` → `Unit_TOS1_Buratino #19991`。

### 3.2 MissionAndTargetList_OnlyForTest（7 key）与 MissionAndFriendList_OnlyForTest（1 key）

| 表 | keys（存储序） | 组数 | 引用 | 不同 spawn | 逐 key（组/引用/不同） |
|---|---|---:|---:|---:|---|
| Target | 2,3,4,5,6,13,14 | 54 | 61 | 26 | 2:8/8/3、3:5/5/2、4:9/13/4、5:9/9/6、6:18/19/7、13:4/6/6、14:1/1/1 |
| Friend | 14 | 2 | 3 | 3 | 14:2 组 [2,1] / 3 引用 / 3 不同 |

- **Target** 使用 21 个 target-only wrapper（均不被 UnitList/dico 引用）：`Target_NoWeaponGround`（#125902，出现 10 次：key2/3/4）、`_Light`（3）、`_Heavy`（4）、`Target_NoWeaponGroundAndAir`（4）、`Target_NoWeaponAir`（1）、`Target_Empty`（13，全部 key6）、`Target_MoveSafely1–3`（key13）、`Target_DispatchSupply`（key14 → #120253 Unit_2K22_Tunguska）、`ATInfantry_NoTransport_LowLvl_Simple/Double/Triple`、`Tank_LowLvl_Simple/Double/Triple`、`Target_NoWeaponGround_InForestTop1`、`Target_WeaponGround_Heavy_ForestTop2 / InBothForestTop / ForestAlpha / OutZoneForest`。组长度：key2 全 1；key4 `[1,1,1,1,2,2,2,2,1]`；key6 `[1×15,2,1,1]`；key13 `[0,1,2,3]`；key14 `[1]`。
- **Friend** 使用 2 个 friend-only wrapper：`Friends_DispatchSupply` → `[#120225,#120226]`（AH-64A Apache ×2）、`Friends_DispatchSupply_Tank` → `[#120227]`（M1_Abrams）。与 key14 的 UnitList `Supply_Helico/Supply_Tank`、Target `Target_DispatchSupply` 同主题。
- **Target key13 组0 是全三表唯一的空组 `List[]`**（该 key 的 4 个组依次有 `[0,1,2,3]` 个 spawn）。它与 `SKIRMISH_TEST_NoTarget_MoveSafely`（#125925，`TEugBListPBaseClass` props=[]，top-level EXPR，0 入边）强关联，但没有 OREF；不要擅自填。（#125925 是第 103 个 `SKIRMISH_TEST_*` 导出：102 个有值 wrapper + 它。）
- **Friend/Target 的值序列与 wrapper 完全一致**（按值匹配，不是 #119948 引用 wrapper）。缺 key 不是空列表，缺省行为未知。

### 3.3 三表之间、与 wrapper / dico 的关系（本档新增的精确核对）

- **spawn 集合两两不相交**：Unit 115、Target 26、Friend 3，两两交集 0，**union 144**；三表共 214 条引用。
- **wrapper 归属互斥**：102 个 unit wrapper（`TEugBListPBaseClass.Value` 全是 `TUnitSpawnInfos`）中，66 只进 UnitList、21 只进 TargetList、2 只进 FriendList，**13 个不被三表任何一张用**（22 个 spawn；名字：`AA_HighLvl_Company`、`AttackHelo_HighLvl_Company`、`TransportHeloAT_HighLvl_Company`、`Tank_LowLvl_Simple_NextToForestTop1`、`TransportAAInfantry_HighLvl_Company`、`TransportAAInfantry_HighLvl_NoCompany`、`TransportMixed_HighLvl_Company`、`CommandementList01`、`Target_NoWeaponAir_CloseToSpawn`、`Target_NoWeaponGroundAndAirCloseToSpawn`、`Target_WeaponGround_VeryLight_ThreatenRoad`、`Target_WeaponGround_VeryLightWithAir_ThreatenRoad`、`Target_WeaponGround_Light_ThreatenRoad`）——都有 EXPR 名，别当垃圾删。
- **dico 镜像 = 仅 UnitList**：`TEugBDicoPBaseClass #125932` 的 `Value`（MapList[15]：TEugBInteger key→TEugBListPBaseClass outer→wrapper）逐 key 展开，15/15 与 `#119948.MissionAndUnitList` 的外层组数、每组 TUnitSpawnInfos id 序列全同（150 条 / 115 不同；98 槽 / 66 个不同 wrapper）。**共享的只有 115 个 TUnitSpawnInfos 叶子**；wrapper / 外层 list / TEugBInteger key 的共享 = 0；两个对象都没有指向对方的 OREF。dico 的 EXPR 是 `$/GFX/Everything/Test_MissionAndUnitList`、0 入边。
- **与 wrapper 的关系**：144 个被三表引用的 spawn **每个都恰有 1 个 wrapper 引用**；全部 166 个 spawn 也都被 1 个 wrapper 引用。因此 **spawn 全局入边 = 380 条**（166 wrapper + 150 Unit + 61 Target + 3 Friend）；166 个 spawn 全部有入边，另 22 个只在 13 个未用 wrapper 里。
- **spawn 在 #119948 内重复出现**：#120240 13 次（全部 Target key6）、#120228 10 次（Target key2/3/4）、#120125 6 次（Unit key5）、#120118/#120122/#120230/#120231/#120232 各 4 次；次数分布 `{1:114, 2:15, 3:7, 4:5, 6:1, 10:1, 13:1}`。

### 3.4 场景主题（仅从 wrapper 名归纳，非官方枚举名）

| key | 主题 |
|---:|---|
| 1 | 低阶防空/攻击直升机/运输混编 |
| 2 | 高阶炮兵（TOS-1 Buratino、Artillery、Howitzer） |
| 3 | 高阶攻击直升机/防空/主战坦克 |
| 4 | 高阶混编（同上，含 Company） |
| 5 | 无武器地面目标 + 反坦克步兵运输连；Target 侧是 AT 步兵/低阶坦克 |
| 6 | 坦克森林/区域走位（18 组；Target 是 Target_Empty×13 + 5 个森林威胁目标） |
| 7 | 运输选择（分离/多选/超额/混合公司） |
| 8 | Company vs NoCompany、同运输不同步兵、混合运输 |
| 9 | 连级混编（含 MixedCompanies） |
| 10 | 运输连混合等级 |
| 11 | 补给选择（Supply_Simple1/ChooseBestUnit/ChooseNearest） |
| 12 | FOB（Simple1/ChooseNearest/ChooseNotEmpty） |
| 13 | MoveSafely（无敌人/简单/复杂；Target 有空的 NoTarget 组 + MoveSafely1–3） |
| 14 | 补给直升机/坦克 + 补给派遣（Friend 是 Apache×2 + M1；Target 是 Tunguska） |
| 15 | MixedCompanies（Strela-3、Rangers、M1_Abrams、ZSU-23-4V1 Shilka） |

> **强推断，不是已证映射**：`TEnumTestType` 的成员名在 NDF/EXE 中都没有；`TestType` 只有 1..14（见 §4.2），key 有 15 个（key15 没有 Test 宏）。上表只用于理解数据。

## 4. NeverMiss / NoCrit / GeneralStrategy

### 4.1 NeverMiss（prop 1820，Bool）与 NoCrit（prop 1821，Bool）

- 唯一实例两者都 = **True**；全库只有本类声明这两个属性名、也只有这一处。
- 字面语义：`NeverMiss` = 从不未命中/必中；`NoCrit` = 无暴击。**强推断**（不是实证）：这是 AI 反回归测试的确定性开关——让命中随机性不产生 miss、禁用 critical hit，使测试结果可复现。
- EXE 注册佐证：两者用同一个工厂 `0x545460`，在对象里占 **相邻的 1 字节 slot**：NoCrit `+0x2c`、NeverMiss `+0x2d`（与 Bool 的形态一致，但**没有找到读它们的调用点**）。
- 改法（唯一有现成写入器的路径）：`NdfEditor.set_scalar(ed.doc.objects[119948], 'NeverMiss', False)` / `'NoCrit'`；NDF 值字节分别在 17,882,428 / 17,882,437（1B，1=True）。

### 4.2 GeneralStrategy（prop 1822，ObjectReference → class 328）

- 值 `(120254, 328)` → `TIAGeneralStrategy #120254`：41 个策略里 **唯一 non-top**、**唯一没有 `TransitionList` 属性**（不是空 List）的；`StrategyName=776944135737`（LocalisationHash，未解析）；`FirstGenerator → #120500`。
- `#120500`（TSequenceGeneratorDescriptor_Wargame，class 330，non-top）只有 `GeneratorList` List[14] = `#120639–#120652`，**14 个全是 `TMacroActionDescriptor_Test`**；TestType=1..14 各一次，槽序 `[1,2,3,4,6,7,10,8,9,5,13,11,12,14]`；GenerationType=3、ProdProperties=[1,7]、TargetSelection=2。
- 这是全库唯一能到 `TMacroActionDescriptor_Test` 的链；#120254 的唯一入边来自本字段，#120500 的唯一入边来自 #120254。详见 [TIAGeneralStrategy](TIAGeneralStrategy.md) 与 [TMacroActionDescriptor_Test](TMacroActionDescriptor_Test.md)。
- **不要**把它当普通 AI 策略：只此一处引用；普通策略有 TransitionList，它没有。

## 5. 引用图与 EXE 证据

### 5.1 出边

| 属性 | OREF 槽 | 不同目标 |
|---|---:|---:|
| MissionAndUnitList_OnlyForTest | 150 | 115 TUnitSpawnInfos |
| MissionAndTargetList_OnlyForTest | 61 | 26 TUnitSpawnInfos |
| MissionAndFriendList_OnlyForTest | 3 | 3 TUnitSpawnInfos |
| GeneralStrategy | 1 | 1 TIAGeneralStrategy（#120254） |
| **合计** | **215** | **145**（144 spawn + #120254） |

215/215 cid 与目标 class_id 相等；无 0xFFFFFFFF 空引用。**不引用任何 wrapper / 外层 list / dico。**

### 5.2 入边（全库扫描）

- 全库 126,019 对象 / **385,812 个 OREF 槽**（`List`/`MapList` key+value/`Map`，含顶层 OREF 字段）递归扫描，到 #119948 只有 **1 条**：
  `TIASkirmishList #119925.IATestAntiRegressionDescriptor (prop 1812) → #119948`。
- `#119925`：class 327、单实例、top=True、**无 EXPR**、**0 入边**；三属性：
  - `IAStrategyListForSoloCampaign` (1811) `List[22]` → 119926–119947；
  - `IATestAntiRegressionDescriptor` (1812) → **#119948**；
  - `IAStrategyConfiguration` (1813) `MapList[3]`（outer 0/1/2 → 内层 1..4）→ 18 槽、10 个不同策略。
  - 出边 41 条 → 40 条 TIAGeneralStrategy（30 个不同策略）+ 1 条本描述符。
- 反向闭包 = {#119948, #119925}；T-34 不可达。前向闭包 3,295 / 173（§1.3）。
- 唯一另一个“入口”是 EXPR `$/GFX/Everything/IA_Test`（旁路，不是 OREF 边）。

### 5.3 EXE 反射：9 个字段 vs NDF 6 个（新发现）

`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785…82ecde`）的 ASCII 反射名字块 `0x15f2d88–0x15f2f38` 中，**TIASkirmishDescriptor 一共注册 9 个字段**（注册函数 `0x1073e40–0x1073f29`，类描述符全局 `[0x2058cbc]`；类名 ctor xref `0x1046ad3`）：

| 字段 | EXE 偏移 | 工厂 | NDF 有？ |
|---|---:|---:|---|
| LimitationsByMission | +0x0c | 0xff9cb0 | **无** |
| GeneralStrategy | +0x14 | 0xffa130 | 有 |
| NationDeck | +0x18 | 0xffa230 | **无** |
| IgnoredVersions | +0x1c | 0xff9fb0 | **无** |
| NoCrit | +0x2c | 0x545460 | 有（1B） |
| NeverMiss | +0x2d | 0x545460 | 有（1B） |
| MissionAndUnitList_OnlyForTest | +0x30 | 0xff9d30 | 有 |
| MissionAndTargetList_OnlyForTest | +0x38 | 0xff9d30 | 有 |
| MissionAndFriendList_OnlyForTest | +0x40 | 0xff9d30 | 有 |

- 三张表用**同一个工厂 0xff9d30**（强证明三表同型）；两个 Bool 用同一个 `0x545460`。
- 额外字段 `LimitationsByMission / IgnoredVersions / NationDeck` 只在 EXE 里，NDF 类没有声明、#119948 也没写；类型/默认/语义未知。`TIASkirmishList` 同样多一个 `IAStrategyOverrideByMap`。可能是 schema 版本差/未用残留——**NDF 是严格 schema，别直接往对象加这些属性**。
- 字符串计数：`NeverMiss` 1、`NoCrit` 1、`IATestAntiRegressionDescriptor` 1、`MissionAndUnitList_OnlyForTest` 1、`MissionAndFriendList_OnlyForTest` 1、`MissionAndTargetList_OnlyForTest` 1、`TEnumTestType` 17、`GeneralStrategy` 115、`LimitationsByMission` 1、`IgnoredVersions` 1、`IAStrategyOverrideByMap` 1；**`IA_Test` 0、`SKIRMISH_TEST` 0、`Test_MissionAndUnitList` 0**（ASCII / UTF-16LE 都 0）。
- 有测试框架类名：`TGDActionLaunchTestIABenchmark`（0x199d8c0 / RTTI 0x1a9ea04）、`TAbstractIABenchmarkManager`（0x198f424 / 0x1a9fe50）、`TActionIA_DumpTestResult`（0x1b5ef38）、`TActionIA_TargetAttack_ForTest`（0x1b5fb24）、`TCondition_AllUnitsInTestAreSupplied`（0x1b600b8）、`Benchmark_IA_WAB`（0x153a87c）、`TMacroAction_Test` / `TTreeGenerator_Test`——但触发点未定位。
- 源文件旁证：0x15f2f50 的法文消息「Campagne Stratégique : L'indice de stratégie IA Strat demandé n'est pas valide. … Nombre de stratégies disponibles (**cf. IASkirmishDescriptors.ndf**) : …」。

### 5.4 RTTI 行号

- `re_rtti.txt:11848–11851` — `TPropertyTraits<TFastHashMap<TEnumTestType@IAStrat@IA@Eugen, evector<evector<refptr<TUnitSpawnInfos>>>>>` + `TTypedPropertyTraitsDico` + `TPropertyTraits<enum>` + `TAbstractTypedPropertyTraits<…,TEnumTestType>`。
- `:11870–11873` — `TPropertyTraits<refptr<TIASkirmishDescriptor>>` 家族（#119925 的字段 trait）；`:12087` 同字段的 `TPropertyFastAndDumbReadWriteField`。
- `:11987` — `TIASkirmishDescriptor@IAStrat@IA@Eugen`；`:12003–12004` — `TIASkirmishList` / `TSingleton<TIASkirmishList>`。
- `:12082` — 同 map 的 `TPropertyFastAndDumbReadWriteField`；`:12102` — `TEnumTestType` 字段 trait（TestType）。

## 6. 它到底在干什么（分级）

| 级别 | 结论 |
|---|---|
| **确定（数据）** | 单实例 #119948，class 329，6/6 属性；三张内联 MapList + 2 Bool + 1 OREF；入边只有 #119925.IATestAntiRegressionDescriptor；EXE 有同名类和 9 个反射字段；EXE 法文串引用 `IASkirmishDescriptors.ndf`。 |
| **强推断（命名+RTTI+结构）** | ① 这是 IAStrat 的 **AI 反回归测试配置**（IA_Test / anti-regression / OnlyForTest / SKIRMISH_TEST_*/Test 宏链）；② 三表的 key 是 `TEnumTestType`（1..15），UnitList=测试场景兵种，TargetList=目标/威胁，FriendList=友军；③ NeverMiss/NoCrit 是测试确定性开关；④ GeneralStrategy 指定 14 个 Test 宏的测试策略。 |
| **未证（运行时）** | 谁在何时读它；读 #119948 还是读 dico #125932；是否只 QA/开发构建；TestType n 是否对应 key n；NeverMiss/NoCrit 的精确机制；缺 key/空组的行为；EXE 的 3 个额外字段是否生效。 |

## 7. 怎么用 / 怎么改

```python
import sys; sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
o = next(x for x in n.objects if x.id == 119948)
p = dict(o.props)                       # 1817..1822
v = p[1817]                             # MapList<Int32, List<List<OREF>>>
for k, outer in v.items[:1]:
    print(k.value, len(outer.items), [[x.value for x in g.items] for g in outer.items])
    # (1, 6, [[(120110, 332)], [(120111, 332)], ...])
```

- **只读**：MapList `.items` → (key Int32, List)；List `.items` → 组；组 `.items` → OREF（`.type==0xBBBBBBBB`，`.value==(oid,cid)`）。`Value.items` 是属性不是方法（写成 `()` 会 TypeError）；`T_LIST` 的 `Value.off` 是值末尾，不是开头。
- **改 Bool**：`NdfEditor(raw)` → `ed.set_scalar(ed.doc.objects[119948], 'NeverMiss', False)`（或 `NoCrit`）→ `ed.to_bytes()`；写副本，`ndf.load` 回读；值字节 17,882,428 / 17,882,437（Ndf.data）。
- **等长换指针**：16B OREF 改 oid/cid；例 key1 组0 的 oid@17,877,404、cid@17,877,408；GeneralStrategy oid@17,882,450、cid@17,882,454。目标 class 必须匹配（spawn 332 / strategy 328）。
- **改长度 / 增删**：三张 MapList 和所有内层 List **全内联**在 5,106 B 记录里；增删 entry/group/ref 会改记录长度 → 重写 OBJE + `core.ndf_build.rebuild`（CHNK 的 count 不变；TOPO 对象数不变不动）。`set_scalar` 不支持 MapList/List，仓库没有写入器（IAS-T7）。entry 布局：`MapList 头 8B` + 每 entry `key(8B) + List(8B 头 + 每组 8B 头 + 每 spawn 16B OREF)`。
- **改测试单位**：改 `TUnitSpawnInfos` 叶子（7 字段），但会同时影响 wrapper 与 dico；要单改先 `clone_object` 一个新 spawn，再只换对应 OREF。改 dico 的 wrapper 槽不会改 #119948。详见 [TUnitSpawnInfos](TUnitSpawnInfos.md)。
- **改测试策略**：`#119948.GeneralStrategy → #120254 → #120500 → 14×Test`；顺序/类型在 #120500.GeneratorList 或各 Test 对象（[TMacroActionDescriptor_Test](TMacroActionDescriptor_Test.md)）。
- **不要把普通 AI 的改动放这里**：普通策略/单位数值走各自类；本类只在 IA_Test 反回归支路（入口未证）。

## 8. 实验规格（全部 `not_run`，交 lead 统一通道；JSON `tests[]` 有完整 A/B/C）

| id | 目的 | 核心做法 | 判读 |
|---|---|---|---|
| IAS-T1-entry-and-scope | 是否只在 IA_Test 读 | 克隆 #119948→D*，接回 #119925；改 D* key1 组0 的 spawn；另 C=删 #119925 指针；IA_Test vs 普通 AI 对 AI | B 只在 IA_Test 变 → 测试支路；C 报错 → 入口经 #119925；都不变 → 未读/未触发 |
| IAS-T2-testtype-mission-key-map | TestType n ↔ key n? | 交换 D* 的 UnitList key1/key2 值；另改 #120500 槽 TestType 1→2；组合 | key 变/TestType 变/都不变 → 定映射 |
| IAS-T3-nevermiss-nocrit | 两个 Bool 的作用 | 3 副本：NeverMiss=False / NoCrit=False / 两者 False；IA_Test 与普通对局各 ≥3 次 | 仅测试下命中/暴击变 → 确定性开关；都不变 → 未读或另有语义 |
| IAS-T4-ias-vs-dico-read | 读 #119948 还是 dico | A=只改 #119948 key1 组0（如 #120110→只被未用 wrapper 用的 #125813）；B=只改 dico #125932（EDC-T1 同款：key1 外层 #125933 槽0 的 wrapper #125810→#125808）；C=原版 | A 变→读本类；B 变→读 dico；都不变→未读 |
| IAS-T5-target-friend-role | Target/Friend 用途、缺 key | 删 D* 的 Target key2 / Friend key14 / 两个都删；跑 IA_Test | 哪个 Test 变 → 哪个表/场景负责；缺 key 崩溃/回退 → 默认语义 |
| IAS-T6-empty-target-group | 空组与 NoTarget | Target key13 组0 []→[#125813]；另试给 #125925 赋值并接 dico key13 | 空组有意义/必须为空/未读 |
| IAS-T7-maplist-writer-roundtrip | 写入器 | 写内联 MapList 序列化器，删 key15 或复制组，重写 OBJE→rebuild→回读/逐字节 round-trip | 加载可读、结构正确 |
| IAS-T8-generalstrategy-required | GeneralStrategy 必须吗 | D* 的 GeneralStrategy 换普通策略 #119926 / null；另改 #120254.FirstGenerator / #120500 | 普通策略可跑 → 仅选策略；崩溃 → 必填；都不变 → 未读 |

## 9. 坑（按严重度）

1. **不是单位模块**：没 ControllerName/模块槽；不在任何 `Modules`；不在 T-34 闭包（295 对象 / 107 类）；`project.json` 0 命中；`/unit` 无它。
2. **内联结构**：三表是 `MapList<Int32, List<List<OREF>>>`，key 是内联 Int32，不是 TEugBInteger；**#119948 不引用任何 wrapper**。“66 个 wrapper” 是 dico 的事，别把两者结构混了。
3. **三份表示只值相等**：#119948 内联表 / dico #125932（TEugBInteger key→outer→wrapper→spawn）/ 102 个 wrapper。改结构不传播；共享的只有 **115 个 TUnitSpawnInfos 叶子**（UnitList 与 dico）。
4. **目标/友军/单位三表互斥**：115/26/3，union 144；89/102 个 wrapper 被用，13 个 / 22 个 spawn 没被三表用（但都有 EXPR 名——别删）。Target 用 21 个 target-only wrapper，Friend 用 2 个 friend-only。
5. **共享 spawn**：一个 spawn 可在同一张表出现多次（#120240 13 次、#120228 10 次、#120125 6 次…）；改叶子会全局变。要单改：克隆 spawn 再换 OREF。
6. **空组**：Target key13 组0 是 `List[]`（唯一空组）；不要填。强关联 #125925（props=[] 的 `SKIRMISH_TEST_NoTarget_MoveSafely`），无 OREF。
7. **缺 key ≠ 空表**：Friend 只有 key14；Target 只有 2,3,4,5,6,13,14；默认行为未知。
8. **key 顺序**：存储 1..11,14,12,13,15，不是数值序；dico 相同；TFastHashMap 遍历有无语义未知；不要“排序”。
9. **key 数量 15 vs Test 14**：#120500 的 TestType 1..14 各一次（槽序 `[1,2,3,4,6,7,10,8,9,5,13,11,12,14]`）；key15=MixedCompanies 没 Test；枚举成员名在 NDF/EXE 里没有。**不要把 TestType n 当 key n 的已证映射。**
10. **NeverMiss / NoCrit 是字面推断**，没找到消费者；别用“普通对局无变化”判定无效。
11. **触发入口未定位**：#119925 孤根（0 入边、无 EXPR）；#119948 有 EXPR IA_Test，但 EXE 里 IA_Test / SKIRMISH_TEST / Test_MissionAndUnitList 全 0 命中；EXE 只有 benchmark/test 类名。可能仅 QA 构建。
12. **#120254 是测试策略**：唯一 non-top、无 TransitionList 属性、FirstGenerator #120500=14×Test；只被本类 GeneralStrategy 引用。改普通 AI 不要动它。
13. **EXE 9 字段 vs NDF 6**：LimitationsByMission/NationDeck/IgnoredVersions 只在 EXE；NDF 严格 schema，勿硬加；TIASkirmishList 的 IAStrategyOverrideByMap 同样。
14. **写文件限制**：`ndf_edit.set_scalar` 只标量（Bool 可用）；MapList/List 需自写序列化器 + `ndf_build.rebuild`；T_LIST 的 `Value.off` 是末尾；OREF 16B 不是 8B；cid 必须对。
15. **clone 不带名字**：`ndf_build.clone_object` 生成新对象并进 TOPO（top=True）但不写 EXPR/TRAN，也不改 #119925 指针——必须自己 patch 指针。
16. **schema 自动标签会误导**：Friend 的 sample 写 `'Map[1]'`，raw 是 0x12 MapList[1]；中文直译不是官名。
17. **别漏 #120254**：215 条出边 / 145 个目标 = 144 spawn + 1 strategy；反向闭包仅 2 个对象，但前向 3,295/173（经 spawn 的 Descriptor → 49 TUniteDescriptor + 33 TUniteAuSolDescriptor），仍不含 T-34。
18. **144 个单实例类**之一，不是唯一特征。

## 10. 开放问题（摘要；完整 17 条见 JSON）

1. NeverMiss/NoCrit 的消费者与精确机制？只有字段名 + True。
2. IA_Test 的触发入口（命令行/菜单/脚本/QA 构建）？#119925 是孤根、EXE 无 `IA_Test` 字符串；有 benchmark/test 框架类名。
3. TEnumTestType 的 15 个 key 的枚举成员名/场景？TestType 只 1..14，key15 无宏；n↔n 映射未证。
4. 三表是否都真用 TEnumTestType（只有一条 map trait；NDF key 是 Int32；EXE 同工厂强旁证）。
5. MapList 存储顺序 1..11,14,12,13,15 是否有语义（hash/插入/手排）？
6. 为什么 Target 只 [2,3,4,5,6,13,14]、Friend 只 14？缺 key 的默认？
7. Target key13 空组与 #125925 `SKIRMISH_TEST_NoTarget_MoveSafely` 的关系？
8. 为什么 13 个 wrapper / 22 个 spawn 不被三表引用（只用 EXPR 名）？其它未定义测试/废弃？
9. 三表为什么不引用 wrapper、却值相同？为什么只 UnitList 有 dico #125932 镜像？
10. 运行时读 #119948 还是 dico #125932（或两者）？
11. EXE 额外字段 LimitationsByMission / IgnoredVersions / NationDeck（以及 TIASkirmishList.IAStrategyOverrideByMap）的类型/默认/来源？
12. `IASkirmishDescriptors.ndf` 是否是原始源文件？能否从其它版本/平台反推。
13. #119948 为何插在 TIAGeneralStrategy 119926–119955 的 id 段？
14. 有没有单位/模板反向引用它？目前反图闭包只有 #119925。
15. dico 的 TEugBInteger key 与 Int32 key 类型不同：多出的 key、重复 key、按 enum 查表会怎样？
16. `MissionAnd*` 的 “Mission” 断词与更精确语义？NDF 只有名字无注释。
17. 只有 everything.ndfbin 一个库；其它 DLC/版本还有本类实例吗？

## 11. 证据与来源

- **数据指纹**：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top-level；385,812 OREF 槽；EXPR 15,874 唯一路径。
- **本类**：class 329；6 属性 1817–1822；唯一实例 #119948 top=True；Ndf.data 偏移 17,877,356（body 17,877,316），记录 5,106 B；EXPR `$/GFX/Everything/IA_Test`；fill 1.0。
- **表**：Unit 15 key（存储序 1..11,14,12,13,15）→ 98 组 / 150 引用 / 115 不同 / 66 wrapper；Target 7 key → 54/61/26；Friend 1 key → 2/3/3；三表 214 引用 / 144 不同；wrapper 66+21+2，13 未用。
- **图**：入边 1（#119925.IATestAntiRegressionDescriptor）；出边 215 → 145（144 spawn + #120254）；反闭包 2；前闭包 3,295/173；T-34 不可达。
- **EXE**：30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`；名字块 0x15f2d88–0x15f2f38；注册 0x1073e40；9 字段（3 个 NDF 无）；`IA_Test`/`SKIRMISH_TEST`/`Test_MissionAndUnitList` 0 命中；法文串引用 `IASkirmishDescriptors.ndf`。
- **源文档**：`data/reports/schema_reference.json:27251–27342`；`docs/UNIT_SCHEMA.md:611–612`；`docs/NDF_DATA_GRAMMAR.md:39–84,229–248`；`core/ndf.py:238–310`；`core/ndf_edit.py:18–89`；`core/ndf_build.py:52–136`。
- **前档交叉**：[TEugBDicoPBaseClass](TEugBDicoPBaseClass.md)（15/15 镜像、115 共享叶子、98/66/150/115）；[TEugBListPBaseClass](TEugBListPBaseClass.md):129–131,173–175,199–202（102 wrapper/166 spawn、#125925 空对象）；[TUnitSpawnInfos](TUnitSpawnInfos.md):211–222,325–328；[TMacroActionDescriptor_Test](TMacroActionDescriptor_Test.md):29–31,57–61,142–166；[TIAGeneralStrategy](TIAGeneralStrategy.md):12,30,56,127,184–195,297,494；[TIAGeneralStrategyTransition](TIAGeneralStrategyTransition.md):217–231,306；[TSequenceGeneratorDescriptor_Wargame](TSequenceGeneratorDescriptor_Wargame.md):251,309,345。
- **社区**：2026-12-22 本地 `archive/research/{WGRD-Mod-Toolkit-src,rd_mod-src,WRG-Patcher-src,WGRD-Mod-Manager-src}` 对 TIASkirmishDescriptor / IATestAntiRegressionDescriptor / TIASkirmishList / NeverMiss / NoCrit / TEnumTestType / MissionAndUnitList / IA_Test / SKIRMISH_TEST / IASkirmishDescriptors 全 0 命中；`docs/modules/05-identity-logic.md`、`00-overview.md` 0 命中；web_search 上述关键词无 WGRD 相关结果。

*本档仅做只读分析；未启动游戏、未改 NDF。8 条实验均为 `not_run` 规格。*
