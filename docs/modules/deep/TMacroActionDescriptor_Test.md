# TMacroActionDescriptor_Test · 宏动作描述符·测试（战略 AI 反回归）

> 状态：**needs_test** · 置信度：**推测**
>
> 结构 / 计数 / 引用 / EXPR / TOPO / EXE 类注册、字段偏移与 TestType / TargetSelection 的枚举类型 = 确定（2026-12-21 对 `data/ndf/everything.ndfbin` 与 `data/orig/WarGame3.exe.orig` 只读重算）；字段的运行时语义（TestType 是否=反回归场景号、GenerationType=3 / ProdProperties=[1,7] / TargetSelection=2 的语义、Test 宏的触发入口）= 推测。**从未启动游戏，tests 全部 `not_run`。**
>
> 机器可读版：[`TMacroActionDescriptor_Test.json`](../../../data/modules/deep/TMacroActionDescriptor_Test.json) · 上游/平行：[TSequenceGeneratorDescriptor_Wargame](TSequenceGeneratorDescriptor_Wargame.md)（GeneratorList / 策略图）、[TMacroActionDescriptor_Attack](TMacroActionDescriptor_Attack.md)、[TMacroActionDescriptor_Capture](TMacroActionDescriptor_Capture.md)、[TMacroActionDescriptor_Defense](TMacroActionDescriptor_Defense.md)、[TMacroActionDescriptor_AirStrike](TMacroActionDescriptor_AirStrike.md)、[TMacroActionDescriptor_Wait](TMacroActionDescriptor_Wait.md)、[TUnitSpawnInfos](TUnitSpawnInfos.md)（TEnumTestType 的另一个使用处）、[TIAGeneralStrategy](TIAGeneralStrategy.md)（#120254）
>
> 数据：`data/ndf/everything.ndfbin` 1,578,004 B / SHA-256 `6B829A65…9DC2C8`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR / 385,812 ObjectReference 槽）；`data/orig/WarGame3.exe.orig` 30,103,040 B / SHA-256 `FE70E785…ECDE`。

## 一句话

TMacroActionDescriptor_Test 是战略 AI 的「测试（Test）」宏动作描述符，只出现在 **AI 反回归（anti-regression）** 分支：全库 **14** 个，id **120639–120652** 连续；**14/14 non-TOPO、无 EXPR 名**，是 193 个宏对象中唯一一批非顶层对象。它们只被唯一生成器 **#120500** 的 14 项 `GeneratorList` 引用（1 个生成器 / 1 条策略 #120254）。四个字段 14/14 全填且除 TestType 外全类一致：**GenerationType=3**（全宏族只有 Test 用 3）、**ProdProperties=[1,7]**（7 只在 Test 出现）、**TargetSelection=2**、**TestType=1..14 各一次**（EXE 证实是 `TEnumTestType` 枚举）。同枚举也是 `TUnitSpawnInfos.MissionAndUnitList_OnlyForTest` 15 个 key 的类型，强推断 TestType 选一项反回归测试场景；无池、无出边，T-34 闭包 0 命中。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / 位置 | `TMacroActionDescriptor_Test`，class index **348**（375 类之一）；按实例数并列 **123/375**（122 类更多，另 1 类 `TGfxDescriptorPorteur` 同为 14 个）；10 个宏类里第 **6** 大（Capture 50 > Attack 43 > Defense 22 > AirStrike 19 > Wait 17 > **Test 14** > Deploy 13 > Supply 10 > Reco 4 > Harass 1） |
| 声明属性（全部） | **4** 个：`GenerationType`(pid **1896**, Int32)、`ProdProperties`(pid **1897**, List)、`TestType`(pid **1898**, Int32)、`TargetSelection`(pid **1899**, Int32)。属性顺序固定 1896→1899 |
| 实例 | **14**；id **120639–120652**（14 个连续 id，无缺号）；对象 offset 17945790→17946726，步长 72 B |
| 顶层 / 名字 | **0/14 TOPO 顶层**（其余 179 个宏对象全 top=True）；**0/14 有 EXPR 导出名**（全库 15,874 条 EXPR 唯一，无一条指向这 14 个、#120500 或 #120254）；无 ClassNameForDebug / _ShortDatabaseName / 任何字符串 |
| 填充 | 四个字段全部 **14/14 = 100%**（无缺省形态）；完整属性签名 **14** 种，唯一差异是 TestType |
| 值分布 | GenerationType `3×14`；ProdProperties `[1,7]×14`；TestType `1..14 各 1`；TargetSelection `2×14` |
| 出边 | **0** 条 ObjectReference；只有 4 个内联字段（3 个 Int32 枚举 + 1 个 List<Int32 enum>）；无字符串 |
| 入边 | **14** 个 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 槽位 → **1** 个生成器 **#120500** → **1** 条策略 **#120254**；全库唯一入边类型，14/14；每对象恰 1 槽 |
| 共享 | 类内**无共享**（每对象 1 槽 / 1 生成器 / 1 策略）；共享都在外层：#120500 的 14 项列表整体只被 #120254.FirstGenerator 选中 |
| 可达（Origine 门控假设） | 1 个含 Test 的生成器 #120500 在策略图、是 #120254 的 FirstGenerator → 可达；14 个 Test 对象全部可达；0 个闲置对象 |
| 上游 | `TIASkirmishList #119925.IATestAntiRegressionDescriptor` → `TIASkirmishDescriptor #119948`（EXPR `IA_Test`；NeverMiss=True、NoCrit=True）→ `TIAGeneralStrategy #120254`（StrategyName=776944135737；non-top；无 TransitionList；0 transition）→ `TSequenceGeneratorDescriptor_Wargame #120500`（non-top；只有 GeneratorList[14]；0 transition）→ 14×Test |
| T-34 | 闭包 **295** 对象 / 107 类：Test=0、任何宏=0、generator=0；`data/editor/project.json` 0 命中 |
| EXE | 类名 0x19f5018；类描述符 ctor **0x10472b0** → [0x2058d0c]；工厂 **0x10673d0** alloc **0x50**；vtable 0x19f4f48；注册 **0x1074240**：`TestType +0x48`（类型 `TEnumTestType`）、`TargetSelection +0x4c`（类型 `TTargetSelectionType`）；基类 0x10742b0 有 10 个公共槽 |
| 数据指纹 | `everything.ndfbin` 1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR / 385,812 ObjectReference 槽 |

**最容易记错的数**：**14** 个对象；**14** 个槽位；**1** 个生成器（#120500）；**1** 条策略（#120254）；**0** 个闲置对象；**0** 个出边；**4** 个声明属性、**14** 种签名；**14** 个 TestType 值各一次（1..14，缺 15）；**1** 个 non-top 宏类别（就是 Test）。不要把它和 193（全宏族对象数）、1,054（全 GeneratorList 槽数）或 152/41（生成器/策略总数）混在一起。

## 2. 它做什么（机制 + 证据链）

```text
TIASkirmishList #119925（top=True；0 ObjectReference 入边；无 EXPR）
  └─ IATestAntiRegressionDescriptor → TIASkirmishDescriptor #119948（EXPR $/GFX/Everything/IA_Test；NeverMiss=True；NoCrit=True）
       └─ GeneralStrategy → TIAGeneralStrategy #120254（StrategyName hash 776944135737；non-top；无 TransitionList；0 transition）
            └─ FirstGenerator → TSequenceGeneratorDescriptor_Wargame #120500（non-top；唯一属性 GeneratorList[14]；无 transition 入/出边）
                 └─ GeneratorList[0..13] → TMacroActionDescriptor_Test #120639..#120652（14/14 non-top；无 EXPR）
                      ├─ GenerationType = 3        （14/14；全宏族仅 Test 用 3）
                      ├─ ProdProperties = [1,7]    （14/14；7 全宏族仅 Test 用）
                      ├─ TestType = 1..14 各一次   （TEnumTestType；槽序不是数值序）
                      └─ TargetSelection = 2       （14/14；TTargetSelectionType）
```

它属于战略 AI（IAStrat）的 10 个 `TMacroActionDescriptor_*` 子类（全族 193 个对象），但只在一条 anti-regression 测试支路上：`TIASkirmishList #119925.IATestAntiRegressionDescriptor → TIASkirmishDescriptor #119948（EXPR $/GFX/Everything/IA_Test；NeverMiss=True；NoCrit=True）→ TIAGeneralStrategy #120254（StrategyName=776944135737；non-top；没有 TransitionList）→ FirstGenerator #120500（non-top；唯一属性 GeneratorList 14 项）→ 14 个 Test #120639–#120652 各占一槽`。**这是全库唯一能到达 Test 的链**：递归扫描 126,019 个对象共 385,812 个 ObjectReference 槽，14 个 Test 的入边 14/14 都来自 `#120500.GeneratorList[0..13]`，无其它类/属性；出边 0 条（4 个字段都是内联 Int32 / 枚举列表），不引 TPoolModel / TPoolElement / 单位 / 字符串。

字段恒定且全填：`GenerationType=3`、`ProdProperties=[1,7]`、`TargetSelection=2`（14/14），唯一变化是 `TestType=1..14` 的排列。EXE 注册证据把 TestType 与 TargetSelection 分别落实为 **`TEnumTestType`**、**`TTargetSelectionType`** 枚举（不是普通 Int32），而 `TEnumTestType` 正是 `TUnitSpawnInfos.MissionAndUnitList_OnlyForTest` 的 key 类型（15 个 key=1..15；group 数 6,8,5,9,9,18,11,8,5,6,3,3,4,2,1）。**强推断**：Test 宏 =「按 TestType 跑一项 AI 反回归测试」，对应场景的兵种名单很可能在同 key 的 MissionAndUnitList 里；但 key 15（MixedCompanies）没有对应 Test，映射未证。运行侧只有 RTTI 旁证：`TMacroAction_Test`、`TTreeGenerator_Test`、`TActionIA_DumpTestResult`、`TActionIA_TargetAttack_ForTest`、`TCondition_AllUnitsInTestAreSupplied` 等测试框架类；没有源码、未实测。

- **不是单位模块**：没有 `ControllerName` / `InitStage` / `Selection` / `Default` / `_ShortDatabaseName` / `ClassNameForDebug` / 任何字符串。`Unit_T34_85M #19914` 的 BFS 闭包（295 对象 / 107 类）里 Test=0、任何 `TMacroActionDescriptor_*`=0、generator=0；`data/editor/project.json` 也 0 命中。只能在表编辑器 / NDF 脚本的 `GeneratorList` 里找到它。
- **数据链（已核实）**：`TIAGeneralStrategy.FirstGenerator` → `TSequenceGeneratorDescriptor_Wargame`（152）→ `GeneratorList`（1,054 槽）→ 14 槽/1 生成器（#120500）→ Test。反向：Test 无任何下一跳；**不引用池/单位/字符串**。全族 193 个宏对象只被 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 引用（上一级深档），Test 的入边只有 1 个 owner、1 个属性。
- **唯一的 Test 对象形态**：没有 PoolModelList / PoolType / NumberOfMacro / LaunchASAP_RatioMin / RatioMax / WithdrawalFactor / MaintainForever / MaintainDescriptor / Duration / Capture*。也不像 Attack/Capture 有 `PoolModelList → TPoolModel → TPoolElement` 的兵种池链——**测试的兵种名单不在 Test 宏里**（在 #119948 的 Mission*_OnlyForTest → TUnitSpawnInfos，见 TUnitSpawnInfos 深档）。所以 Test 对象不“造兵”“买兵”——它只选测试类型。
- **TestType 的类型硬证据**：EXE 注册 `0x1074240` 用工厂 `0xffa330` 把 `TestType` 注册到 +0x48；该 property traits 的 vtable `0x19f5eb8` → COL `0x1c12cd4` → RTTI `0x1f73188` = `TPropertyFastAndDumbReadWriteField<W4Type@TEnumTestType@IAStrat@IA@Eugen>` → 类型是 **TEnumTestType**。TargetSelection 的 +0x4c 用工厂 `0xffa630` → vtable `0x19f5e48` → COL `0x1c12c0c` → RTTI `0x1f730b0` = `TPropertyFastAndDumbReadWriteField<W4Type@TTargetSelectionType@IAStrat@IA@Eugen>` → 类型 **TTargetSelectionType**。
- **同枚举的第二个字段**：`TUnitSpawnInfos.MissionAndUnitList_OnlyForTest` 的 key 在 NDF 里是 Int32，在 RTTI 里是 `TFastHashMap<TEnumTestType, evector<evector<refptr<TUnitSpawnInfos>>>>`（`re_rtti.txt:11848–11851`）。15 个 key 的 wrapper 主题从 AA/Helo、炮兵、HighLvl、森林位置、运输匹配、Supply、FOB、MoveSafely 到 MixedCompanies（见 §5.3）——整体就是一组 AI 行为测试。Test 的 14 个 TestType=1..14 与这些 key 只差一个 15；这是「TestType=测试场景号」最强的间接证据。
- **测试框架旁证（RTTI / 字符串，不是函数级证据）**：本类族运行时类 `TMacroAction_Test`、`TTreeGenerator_Test`；测试 IAActions `TActionIA_DumpTestResult`、`TActionIA_TargetAttack_ForTest`、`TCondition_AllUnitsInTestAreSupplied`；字符串还有 `TGDActionLaunchTestIABenchmark`、`TGDActionLaunchDynamicCampaignTest`。C++ 运行时测试树/结果类存在并不等于已证实 14 个 TestType 如何 dispatch（源码未追）。

## 3. 四个声明属性

### 3.1 一览表

| 属性 | prop_id | 类型（EXE RTTI） | used/14 | fill | 值分布 |
|---|---:|---|---:|---:|---|
| `GenerationType` | 1896 | Int32（enum TMacroActionGenerationType） | 14 | 1.000 | `3×14` |
| `ProdProperties` | 1897 | List<TProdProperty（enum）> | 14 | 1.000 | `[1,7]×14` |
| `TestType` | 1898 | Int32（enum **TEnumTestType**） | 14 | 1.000 | `1..14 各 1` |
| `TargetSelection` | 1899 | Int32（enum TTargetSelectionType） | 14 | 1.000 | `2×14` |

> 四个字段 **14/14 全填**（fill 1.000），没有第 5 个属性，也没有“缺省”形态。属性存在顺序固定：1896→1897→1898→1899。`data/reports/schema_reference.json:28617–28675` 的 objects=14 / used=14 与重算一致。

### 3.2 `GenerationType` — Int32（enum TMacroActionGenerationType）

- prop_id **1896** · NDF 类型 `Int32 (0x02)` · 填充 **14/14**（fill 1.0）· 值分布 `{"3": 14}`
- **含义**：生成模式枚举（EXE RTTI 共享类型 `TMacroActionGenerationType`；基类注册 `0x10742b0` 挂在对象 `+0x0c`）。10 个宏类各自声明同名字段、prop id 不同；Test 的是 1896。Test 14/14 都写 **3**，且 **3 在全部 10 个宏类的 193 个对象里只在 Test 出现**：跨类看 1=常规主流（Attack 37/43、Capture 31/50…）、2 只在 Capture、4/8=*Maintain* 命名族、5 只在 Defense、6 只在 Attack、7=多为 Deploy/教程、9 只在 Reco。故 3 是 Test 专属的生成模式值；英文枚举成员名不在 NDF/EXE 字符串里（只有类型名 RTTI），语义为推断。
- **典型**：`3 × 14`（fill 1.0，无缺省、无其它值）。
- **改法/坑**：Test 模板保持 3；不要改成其他宏类常见值（1/7/8 等）——那等于换语义（TMT-T6）。不要把 Test 当普通宏模板，也不要把其它类的 GT 改成 3。

### 3.3 `ProdProperties` — List<TProdProperty（enum）>

- prop_id **1897** · NDF 类型 `List (0x11) of Int32 enum values` · 填充 **14/14**（fill 1.0）· 值分布 `{"[1,7]": 14}`
- **含义**：生产属性枚举数组（RTTI：`evector<W4Type@TProdProperty>`；不是 ObjectReference）。全宏族 193 个对象只观测到 **1/2/4/6/7/8** 六个值；Test 14/14 都是 **[1,7]**，而 **7 只在 Test 出现**（14 个全有）。跨类对照：Attack 主流 [2,4,6,8]（24/41）、Capture [1] 25 个与 [1,6] 22 个、AirStrike/Deploy 有值全 [1]、Supply [2,6] 8 个、Defense 以 [1,4,6,8]/[1,6] 为主；[1,7] 是唯一的组合。每个数字的成员名与作用无文档、无代码级证据。
- **典型**：`[1,7] × 14`（fill 1.0；唯一 tuple）。7 在全宏族只在 Test 出现。
- **改法/坑**：照 donor 抄 [1,7]；不要给普通宏加 7，也不要从 Attack 抄 [2,4,6,8]。它是内联 Int32 列表，不当位掩码、不产生 ObjectReference。删字段/空表/加别的值会怎样未测（TMT-T5）。

### 3.4 `TestType` — Int32（enum TEnumTestType）【唯一专属字段】

- prop_id **1898** · NDF 类型 `Int32 (0x02)`（底层 Byte 编码是 Int32，语义是枚举）· 填充 **14/14**（fill 1.0）· 值分布 `{"1":1,"2":1,"3":1,"4":1,"5":1,"6":1,"7":1,"8":1,"9":1,"10":1,"11":1,"12":1,"13":1,"14":1}`
- **含义（EXE 硬证据）**：EXE 注册 `0x1074240` 用工厂 `0xffa330` 把 TestType 挂 `+0x48`；该 property 的 traits vtable `0x19f5eb8` / COL `0x1c12cd4` / 类型描述符 `0x1f73188` 的 RTTI = `TPropertyFastAndDumbReadWriteField<W4Type@TEnumTestType@IAStrat@IA@Eugen>` → 类型是 **TEnumTestType**。同一枚举也是 `TUnitSpawnInfos.MissionAndUnitList_OnlyForTest` 的 key 类型（`TFastHashMap<TEnumTestType, evector<evector<refptr<TUnitSpawnInfos>>>>`；15 key=1..15；group 数 6,8,5,9,9,18,11,8,5,6,3,3,4,2,1；150 条 unit 引用 / 115 个不同 spawn）。14 个 Test 的 TestType **恰好是 1..14 各一次（无 15）**；`#120500` 槽序是 `[1,2,3,4,6,7,10,8,9,5,13,11,12,14]`，**不按数值排**。强推断：TestType 选场景/测试类型，兵种名单很可能是同 key 的 MissionAndUnitList 项；但 key 15（MixedCompanies）没有对应 Test，映射未证。
- **典型**：1..14 各 1 次（fill 1.0）。**id→TestType**：120639→1、120640→2、120641→3、120642→4、120643→6、120644→7、120645→10、120646→8、120647→9、120648→5、120649→13、120650→11、120651→12、120652→14。
- **改法/坑**：只写 1..14 的已有值；15 在 Test 中没出现（但 Mission key 有 15）；0/越界/重复未测（TMT-T2）。改 TestType 是反回归语义层面的改法，不是普通 AI 参数；要改别忘同步场景名单（TMT-T1）。**它不是布尔**：不要读成「1=通过、2=失败」。

### 3.5 `TargetSelection` — Int32（enum TTargetSelectionType）

- prop_id **1899** · NDF 类型 `Int32 (0x02)` · 填充 **14/14**（fill 1.0）· 值分布 `{"2": 14}`
- **含义**：目标选择枚举。与 Attack（1847）、AirStrike（1879）**同名但各自独立声明**、prop id 与 EXE 注册都不同；Test 的注册在 `+0x4c`，工厂 `0xffa630` → traits vtable `0x19f5e48` / COL `0x1c12c0c` / RTTI `TPropertyFastAndDumbReadWriteField<W4Type@TTargetSelectionType@IAStrat@IA@Eugen>`。全宏族只观测到 1 和 2：Attack 2:31/1:10、AirStrike 2:10/1:6、Test 全 2。可能是选目标的优先级/策略，枚举成员名无公开字符串。
- **典型**：`2 × 14`（fill 1.0；Test 全类固定 2）。
- **改法/坑**：照 donor 写 2；唯一原版替代是 1（TMT-T7）；0/3 未出现。它是 Int32 枚举不是对象引用，不能填单位/区域 id。

## 4. 14 个实例全表

### 4.1 全表

> 所有 14 个的 `GenerationType=3`、`ProdProperties=[1,7]`、`TargetSelection=2`、`top=False`、无 EXPR、无出边、入边均 = `TSequenceGeneratorDescriptor_Wargame #120500.GeneratorList[slot]`（1 槽）。`slot` 即该对象在 #120500.GeneratorList 里的 0-based 下标。

| slot | id | TestType | `{"GenerationType","ProdProperties","TestType","TargetSelection"}` |
|---:|---:|---:|---|
| 0 | 120639 | 1 | `3, [1,7], 1, 2` |
| 1 | 120640 | 2 | `3, [1,7], 2, 2` |
| 2 | 120641 | 3 | `3, [1,7], 3, 2` |
| 3 | 120642 | 4 | `3, [1,7], 4, 2` |
| 4 | 120643 | 6 | `3, [1,7], 6, 2` |
| 5 | 120644 | 7 | `3, [1,7], 7, 2` |
| 6 | 120645 | 10 | `3, [1,7], 10, 2` |
| 7 | 120646 | 8 | `3, [1,7], 8, 2` |
| 8 | 120647 | 9 | `3, [1,7], 9, 2` |
| 9 | 120648 | 5 | `3, [1,7], 5, 2` |
| 10 | 120649 | 13 | `3, [1,7], 13, 2` |
| 11 | 120650 | 11 | `3, [1,7], 11, 2` |
| 12 | 120651 | 12 | `3, [1,7], 12, 2` |
| 13 | 120652 | 14 | `3, [1,7], 14, 2` |

- **TestType→id**：1→120639、2→120640、3→120641、4→120642、5→120648、6→120643、7→120644、8→120646、9→120647、10→120645、11→120650、12→120651、13→120649、14→120652。
- **槽序 TestType**：`[1,2,3,4,6,7,10,8,9,5,13,11,12,14]` —— **不是 1..14 顺序**，不能拿「第 i 槽 = TestType i」来算。
- **签名**：14 种完整属性签名，每种 1 个对象；没有重复签名对（14 个对象的唯一差异就是 TestType）。**无共享**：没有哪个 Test 被同一 generator/策略重复引用。

### 4.2 全表数据的口径

- 14 个 Test 的全 `(props)` 来自 `data/ndf/everything.ndfbin` 的 class index 348 过滤（不是按 id 范围碰运气）；id 区间 120639–120652 连续且恰好 14 个。
- 14/14 `top=False`；14/14 无 EXPR。全库仅 15,874 条 EXPR 路径、目标 id 互异；`paths.get(120639..120652)` 全 None，`#120500`、`#120254` 也 None。
- 14 个对象的 offset 从 17945790 起每 72 B 一个（17945790, 17945862, …, 17946726），与实例排序一致；没有别类对象夹在中间（id 连续）。
- 属性值直接读 `Value`：`GenerationType=3`、`ProdProperties=[1,7]`（List item 值 1 和 7）、`TestType=1..14`、`TargetSelection=2`。

## 5. 上下游链与引用图

### 5.1 链路表（每一个节点都只被下一条边引用）

| 节点 | id | class | top | EXPR | 关键字段 |
|---|---:|---|---|---|---|
| 选择根 | 119925 | `TIASkirmishList` | True | — | `IATestAntiRegressionDescriptor`→119948；另 solo 22、IAStrategyConfiguration(MapList[3])；**0 ObjectReference 入边** |
| 测试描述符 | 119948 | `TIASkirmishDescriptor` | True | `$/GFX/Everything/IA_Test` | NeverMiss=True、NoCrit=True、GeneralStrategy→120254；3 个 `Mission*_OnlyForTest` |
| 测试策略 | 120254 | `TIAGeneralStrategy` | False | — | StrategyName=776944135737；FirstGenerator→120500；**没有 TransitionList 属性**（不是空表）、0 transition；41 个策略中唯一 non-top |
| 测试生成器 | 120500 | `TSequenceGeneratorDescriptor_Wargame` | False | — | 唯一属性 `GeneratorList` len 14；**无 FrontLineType/ForcedFrontlineRatio**；first_refs=1、origin_refs=0、dest_refs=0；152 个生成器中唯一 non-top |
| 14 个宏 | 120639–120652 | `TMacroActionDescriptor_Test` | False | — | GT3、PP [1,7]、TestType 1..14、TS2；14/14 无 EXPR |

**入边全量**：`TSequenceGeneratorDescriptor_Wargame.GeneratorList` 14 槽；无其它类/属性（0）；目标 class 全部 348、无悬空、无 mismatch；14 个 Test 全被引用（0 闲置）。14 槽 / 1,054 全 GeneratorList = **1.33%**；1/152 生成器；1/41 策略。
**出边全量**：0（全库 385,812 个 ObjectReference 槽递归扫描）；4 个内联字段（3 枚举 + 1 List）。
**可达**（Origine 门控假设）：#120254 的 FirstGenerator 就是 #120500，所以 1 个生成器 / 1 条策略 / 14 个 Test 全部可达；无不可达/不在策略图的生成器。真到游戏里能否触发这条入口未证。

### 5.2 上游节点细节

- **#119925 `TIASkirmishList`**：top=True、**0 条 ObjectReference 入边**、无 EXPR 的孤根；3 字段：`IAStrategyListForSoloCampaign` 22 个策略（119926–119947）、`IATestAntiRegressionDescriptor` → #119948、`IAStrategyConfiguration` MapList[3]（18 槽）。普通 solo/config 的两套入口都不指向 #120254。
- **#119948 `TIASkirmishDescriptor`**：top=True，EXPR `$/GFX/Everything/IA_Test`；6 字段：`MissionAndUnitList_OnlyForTest`（15 key / 150 引用 / 115 不同 spawn / 98 group）、`MissionAndFriendList_OnlyForTest`（key 14 / 3 引用）、`MissionAndTargetList_OnlyForTest`（7 key / 61 引用 / 26 不同）、`NeverMiss=True`、`NoCrit=True`、`GeneralStrategy`→120254。唯一入边来自 #119925.IATestAntiRegressionDescriptor。
- **#120254 `TIAGeneralStrategy`**：top=False，2 字段 `StrategyName`(hash **776944135737**，未解析)、`FirstGenerator`→(120500,330)；**没有 `TransitionList`**（不是空 []）；0 条 transition；唯一入边 #119948.GeneralStrategy；不在 22 个 solo 列表/IAStrategyConfiguration 里。
- **#120500 `TSequenceGeneratorDescriptor_Wargame`**：top=False，唯一属性 `GeneratorList`，14 项（120639–120652 按 id 升序）；无 `FrontLineType`/`ForcedFrontlineRatio`；`first_refs=1`、`origin_refs=0`、`dest_refs=0`；唯一入边 #120254.FirstGenerator；**0 transition 入/出边**；role=first_only。

### 5.3 同枚举的 `TEnumTestType` 与 TUnitSpawnInfos Mission key（强推断，不是已证映射）

`TEnumTestType@IAStrat@IA@Eugen` 在 RTTI 中出现两处用途（`re_rtti.txt:11848–11851`, `12102`）：

1. `TMacroActionDescriptor_Test.TestType`（prop 1898，EXE +0x48）——14 个对象覆盖 **1..14**；
2. `TUnitSpawnInfos.MissionAndUnitList_OnlyForTest` 的 key（NDF MapList<int,List<List<...>>>；RTTI `TFastHashMap<TEnumTestType, evector<evector<refptr<TUnitSpawnInfos>>>>`）——**15 个 key（1..15）**。

Mission key 主题（由 `SKIRMISH_TEST_*` wrapper 名汇总，仅供理解场景，**不是**经证实的 TestType 映射）：

| key | group 数 | spawn 引用/不同 | wrapper 主题（例） |
|---:|---:|---|---|
| 1 | 6 | 7 / 7 | AA_LowLvl_Simple、AttackHelo_LowLvl(_Company)、TransportAAInfantry_LowLvl、TransportHeloRecon_LowLvl |
| 2 | 8 | 8 / 3 | Artillery/Buratino/Howitzer_HighLvl_Simple |
| 3 | 5 | 5 / 5 | AA / AttackHelo / Tank / TransportAAInfantry HighLvl |
| 4 | 9 | 9 / 4 | AA / AttackHelo / Tank HighLvl（另一组） |
| 5 | 9 | 9 / 2 | Target_NoWeaponGround_Solo + TransportATInfantry_HighLvl_Company |
| 6 | 18 | 18 / 15 | Forest / 位置测试（Alpha/Bravo/Bridge/NextToForest…） |
| 7 | 11 | 37 / 37 | 运输匹配（TransportAAInfantry / TransportHeloRecon 等） |
| 8 | 8 | 16 / 16 | NoCompany / MixedNoCompanies / MixedTransports / Same*Different* |
| 9 | 5 | 8 / 8 | LowLvl_Company 与 MixedCompanies |
| 10 | 6 | 7 / 7 | Transport / Helo / AA 混合 |
| 11 | 3 | 8 / 8 | Supply_ChooseBestUnit / ChooseNearest / Simple1 |
| 12 | 3 | 8 / 8 | FOB_ChooseNearest / ChooseNotEmpty / Simple1 |
| 13 | 4 | 4 / 4 | MoveSafely_Complexe / Simple1 / Simple2 / WithoutEnemies |
| 14 | 2 | 2 / 2 | Supply_Helico / Supply_Tank |
| **15** | **1** | **4 / 4** | **MixedCompanies** ← **无对应 TestType 15** |

MapList 的存储 key 序是 `1,2,3,4,5,6,7,8,9,10,11,14,12,13,15`（不是数值顺序）。MissionAndUnitList 与 TEugB 镜像（`Test_MissionAndUnitList` #125932 的 15 个 key）15/15 值相等；运行时读哪一份未证（TUnitSpawnInfos 深档）。TestType 1..14 与 key 1..14 的“同号”只是最强的合理推断——**要证需 TMT-T1/T2**。

### 5.4 EXE / RTTI 证据（只读；不是函数级数据流）

- **类描述符**：字符串 `TMacroActionDescriptor_Test` VA `0x19f5018`（紧跟 `TestType` VA `0x19f5034`）；类描述符 ctor 在 **0x10472b0–0x1047353**，把对象写到 `[0x2058d0c]`。
- **工厂**：**0x10673d0** alloc `0x50`；call 基类 ctor `0x1023b20`；写 vtable `[esi]=0x19f4f48`；`[esi+0x48]=0`、`[esi+0x4c]=0`。
- **注册**：**0x1074240** 对 `[0x2058d0c]`：先 push `0x48 / 0 / 0x19f5034("TestType")` → call **0xffa330** → 加到类描述符；再 push `0x4c / 0 / 0x19f45d0("TargetSelection")` → call **0xffa630** → 加到类描述符。即 **TestType +0x48、TargetSelection +0x4c**。
- **基类注册 0x10742b0**：公共 10 槽 = GenerationType +0x0c、ProdProperties +0x10、PoolModelList +0x20、PoolType +0x30、LaunchASAP_RatioMin +0x34、RatioMax +0x38、WithdrawalFactor +0x3c、NumberOfMacro +0x40、MaintainForever +0x44、MaintainDescriptor +0x45。NDF 的 Test 只声明/写 4 个字段（GenerationType、ProdProperties、TestType、TargetSelection）。
- **枚举类型**：TestType vtable `0x19f5eb8` → COL `0x1c12cd4` → TD `0x1f73188` → RTTI `TPropertyFastAndDumbReadWriteField<W4Type@TEnumTestType@IAStrat@IA@Eugen>`（re_rtti.txt:12102）。TargetSelection vtable `0x19f5e48` → COL `0x1c12c0c` → TD `0x1f730b0` → RTTI `…TTargetSelectionType…`（re_rtti.txt:12100）。
- **运行时类 RTTI**：`TMacroAction_Test`（re_rtti.txt:12047；vtable 0x19f4f7c 主 / 0x19f4fe8 次）、`TTreeGenerator_Test`（:12048；vtable 0x19f4ff0）；`TActionIA_DumpTestResult`（:11731）、`TActionIA_TargetAttack_ForTest`（:11779）、`TCondition_AllUnitsInTestAreSupplied`（:11786）；字符串 `TGDActionLaunchTestIABenchmark`、`TGDActionLaunchDynamicCampaignTest`。
- **其它 RTTI 行**：11848–11851（TEnumTestType traits + map）、11908–11917（TTargetSelectionType / TMacroActionGenerationType / TProdProperty）、12046–12048（3 个 Test 类）、12082/12100–12104（property traits）。
- **无枚举成员名**：NDF 与 EXE 字符串里都只有类型名（`TEnumTestType`、`TTargetSelectionType`、`TMacroActionGenerationType`、`TProdProperty`），没有 1..14 的英文标签；不要把 `TestType` 的 1..14 当官方名字。

### 5.5 T-34 与可达

- `Unit_T34_85M #19914` 的 ObjectReference BFS 闭包 = 295 对象 / 107 类：`TMacroActionDescriptor_Test=0`、任何 `TMacroActionDescriptor_*=0`、`TSequenceGeneratorDescriptor_Wargame=0`；data/editor/project.json 也 0 命中。
- 可达性口径沿用 TSequenceGenerator 深档的 Origine 门控假设：从每个策略 FirstGenerator 出发沿该策略 TransitionList BFS。#120254 没有 TransitionList、FirstGenerator 即 #120500 → #120500 与 14 个 Test 全部可达；无“含 Test 的生成器不在策略图/不可达”的情况（唯一的生成器就是起始点）。**入口是否被实际触发**是另一回事（§10）。

## 6. 与 9 个兄弟类的共性与差异

| 类 | 对象 | 声明属性 | GeneratorList 槽 | 被用对象 | 池 | GenerationType 分布 | 备注 |
|---|---:|---:|---:|---:|---|---|---|
| `Capture` | 50 | 10 | 266 | 42 | PoolModelList 33 obj/55 refs；PoolType 31–34（14） | 1:31, 7:9, 2:7, 8:2, 4:1 | 最大类；5 个 Capture 专属字段；TargetSelection 无 |
| `Attack` | 43 | 10 | 160 | 35 | PML 29 / PoolType 11–13 | 1:37, 7:3, 4:1, 6:1, 8:1 | 有 Ratio*/Withdrawal/MaintainForever；TS 与 Test 共享枚举 |
| `Defense` | 22 | 9 | 125 | 20 | PML 12 / PoolType 11–13 | 1:15, 8:3, 5:2, 4:1, 7:1 | 没有 TargetSelection；有 Ratio*/MaintainForever |
| `AirStrike` | 19 | 6 | 246 | 19 | PML 14 / PoolType 81–82 | 1:15, 8:2, 7:1, 4:1 | 有 TargetSelection；ProdProperties 有值全 [1] |
| `Wait` | 17 | 2 | 70 | 13 | 无 | 7:15, 1:2 | 只有 GenerationType+Duration |
| **`Test`** | **14** | **4** | **14** | **14** | **无** | **3:14** | **本档；全 non-top、无 EXPR；TestType 唯一专属；ProdProperties 固定 [1,7]；TS 全 2** |
| `Deploy` | 13 | 5 | 33 | 10 | PML 10 / PoolType 1（3） | 7:13 | 全 GT7；PP 全 [1] |
| `Supply` | 10 | 6 | 132 | 6 | PML 6 / PoolType 61（2） | 1:8, 4:2 | MaintainForever 6；PP [2,6] |
| `Reco` | 4 | 7 | 8 | 4 | PML 3 | 9:3, 4:1 | MaxNumberOfReco 等；GT9 专属值 |
| `Harass` | 1 | 4 | 0 | 0 | PML 1 | 1:1 | 唯一对象 #120995，0 次引用 |

**Test 的差异（逐条）**

- **唯一全 non-top 的宏类**：14/14 top=False；其余 9 个宏类 179/179 全 top=True。**唯一全无 EXPR**：14/14 无；其余 179 个宏对象全有唯一 `$/GFX/Everything/<name>`。**唯一只有 1 个生成器、1 条策略的宏类**（其它都用了几十到上百槽）。
- **最小被用面**：14 对象、14 槽、1 生成器、1 策略（全在 #120500/#120254）；无闲置对象。
- **属性最少之一**：4 个声明属性，仅多于 Wait（2）；且 4 个全填；没有 NumberOfMacro（10 类中 8 类有，只有 Wait 与 Test 没有）、没有 PoolModelList/PoolType（10 类中 8/6 个有）、没有 Ratio*/WithdrawalFactor/MaintainForever/MaintainDescriptor/Duration/Capture*。
- **GenerationType=3 只此一家**；**ProdProperties 的 7 只此一家**。
- **TargetSelection 的共享**：与 Attack、AirStrike 同名同枚举（TTargetSelectionType），但各自声明、各自 prop id（Test 1899 / Attack 1847 / AirStrike 1879）；声明 3 类共 76 对象、有值 71（Attack 41 + AirStrike 16 + Test 14）。
- **同族字段覆盖**：GenerationType 10 类 193 对象；ProdProperties 9 类 176 对象（实际填 161）；TargetSelection 3 类 76 对象（实际填 71）；TestType 仅 Test 14 对象。
- **差异像是「测试专用」设计**：无池、无 EXPR、无 TOPO、全在 anti-regression 链、`TestType` 唯一专属、GT=3 唯一；与普通战斗宏（Pool/兵种/进攻参数）完全分离。这也意味着**不要拿 Test 当普通 AI 宏模板**。

## 7. 怎么用 / 怎么改

① **定位**：按 class index **348** 或类名过滤得 14 个 id **120639–120652**（连续整段）；不是单位模块，T-34 闭包 0 命中、`data/editor/project.json` 0 命中；无 `ClassNameForDebug` / `_ShortDatabaseName` / EXPR 名，只能靠 class index / id / #120500.GeneratorList 找到，别在 `/unit` 页找。

② **先确认目的**：它只属于 anti-regression 分支（#119925→#119948(IA_Test)→#120254→#120500）。152 个生成器、1,054 个 GeneratorList 槽里只有 #120500 的 14 槽（全是 Test），全在 #120254 这一条策略里；普通 AI 策略没有 Test。要调正常 AI 的攻/守/占/买兵/空袭，请改 Attack/Defense/Capture/AirStrike/Wait，不是本类。

③ **读结构**：#120500.GeneratorList 的顺序是 #120639→#120652（按 id 升序），对应 TestType 序 `[1,2,3,4,6,7,10,8,9,5,13,11,12,14]`——**不按数值排**！按 TestType 找对象用 `testtype_to_id` / instances 表，不要按位置猜。

④ **改单条测试**：克隆对应 Test 对象（4 字段照抄，TestType 必须用 1..14 已有值，见 TMT-T1/T2），再把 #120500.GeneratorList 那一项从旧 id 换成克隆。**改整张测试清单/顺序**：克隆 #120500（non-top、无 EXPR、只被 #120254 引用，还需改 #120254.FirstGenerator 或同时克隆策略）。要换/增入口再克隆 #120254 → #119948 → #119925（#119925 是 top、0 入边、无 EXPR 的 singleton）；克隆是否被引擎采用未知。

⑤ **改测试兵种/出生点是另一条链**：Test 宏没有 PoolModelList / PoolType / NumberOfMacro；兵种名单在 `TIASkirmishDescriptor #119948` 的三个 `Mission*_OnlyForTest`（key=TEnumTestType）→ `TUnitSpawnInfos`（166 个；15 个 key；150 条 unit 引用 / 115 个不同 spawn；另有两个 TEugB 镜像，见 TUnitSpawnInfos 深档）。TestType 与 Mission key 同枚举但数值映射未证（TMT-T1）；MapList 的 key 顺序是 1..11,14,12,13,15，不是数值顺序。

⑥ **参数照 donor 抄**：GenerationType=3；ProdProperties=[1,7]；TargetSelection=2；TestType 1..14 各一次。不要从 Attack 搬 [2,4,6,8] 或 TS=1；不要写 PoolModelList、PoolType、NumberOfMacro、RatioMax、LaunchASAP_RatioMin、WithdrawalFactor、MaintainForever、MaintainDescriptor、Duration、Capture* 等 Test 的 NDF schema 没声明的字段。

⑦ **验证/边界**：改完必须走 IA_Test / anti-regression 路径（入口未证；#119925 0 入边、无 EXPR；EXE 有 `TGDActionLaunchTestIABenchmark` 等测试类名）固定种子 ≥3 次；不能触发就只做加载/编辑器校验。**别用「普通 AI 对局无变化」判无效**——它很可能不读这条测试支路。实验规格 TMT-T1..T8 全部 not_run。

## 8. 坑（pitfalls）

1. **不是单位模块、不进 T-34**：没有 ControllerName / InitStage / Selection / Default / _ShortDatabaseName / ClassNameForDebug / 任何字符串；Unit_T34_85M #19914 的 BFS 闭包（295 对象 / 107 类）里 Test=0、任何宏=0、生成器=0；data/editor/project.json 也 0 命中。只能在表编辑器 / NDF 脚本里找。
2. **全宏族唯一一批 non-TOPO 宏对象**：14/14 top=False；其余 179 个宏对象全 top=True。它们的生成器 #120500 也是 152 个生成器里唯一 non-top，策略 #120254 也是 41 个策略里唯一 non-top。**14/14 没有 EXPR 导出名**（全库 15,874 条 EXPR 中 0 条指向它们）、没有 ClassNameForDebug。要按 class index 348 / id 120639–120652 / #120500.GeneratorList 找。
3. **TestType 不是布尔/通过标志**：它是 TEnumTestType 枚举（EXE 证实），14 个对象各拿一个值、恰好 1..14；没有 15。不要读成「1=通过、2=失败」。它和 TUnitSpawnInfos.MissionAndUnitList_OnlyForTest 的 15 个 key 是同枚举，但数值→场景映射未证；key 15（MixedCompanies）没有对应 Test。
4. **GeneratorList 顺序不是 TestType 顺序**：#120500.GeneratorList[0..13] 对应 TestType `[1,2,3,4,6,7,10,8,9,5,13,11,12,14]`（按 id 升序，不是数值序）。按索引取对象时用 `slot_order`/instances；按 TestType 反查用 `testtype_to_id`。不要假定第 i 项 = TestType i。
5. **别给 Test 补兄弟类的字段**：NDF 的 TMacroActionDescriptor_Test 只声明 GenerationType(1896)、ProdProperties(1897)、TestType(1898)、TargetSelection(1899)，14 个对象也恰好只有这 4 个（fill 100%）。没有 PoolModelList/PoolType/NumberOfMacro/LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever/MaintainDescriptor/Duration/Capture*。EXE 基类注册 0x10742b0 虽保留 10 个公共槽且对象 0x50 字节有空间，但 NDF 未声明的字段强加会怎样（忽略/加载失败/生效）未测。
6. **ProdProperties=[1,7] 的 7 只此一家**：全宏族只观测到 1/2/4/6/7/8；7 只在 Test（14/14）。不要把 7 抄给 Attack/AirStrike，也不要把 Attack 的 [2,4,6,8] 抄进来；它是内联 Int32 枚举列表，不是位掩码、不是 ObjectReference。1/7 的成员名/语义无文档。
7. **GenerationType=3 是全宏族只属于 Test 的值**：不要给其它宏写 3，也不要把 Test 的 3 改成常见 1/7/8（等于换生成语义，TMT-T6）。1 是常规、2 只在 Capture、4/8 是 *Maintain* 命名族、5 只在 Defense、6 只在 Attack、7 多为 Deploy/教程、9 只在 Reco。
8. **TargetSelection 同名但不是共享属性**：Test 的 prop id 1899（EXE +0x4c）、Attack 1847、AirStrike 1879 各自独立声明（类型同为 TTargetSelectionType）。Test 14/14 = 2；不要用 Attack 的 1 当 Test 模板。全宏族只有 1/2 两个观测值，枚举成员名未知。
9. **Test 对象本身无类内共享**（每个恰好 1 入边、1 槽、1 生成器、1 策略）；但**外层共享极重**：#119948（IA_Test）、#120254、#120500 都只有 1 个对象，改它们（Mission*_OnlyForTest、FirstGenerator 等）会波及整条反回归支路；改单个 Test 对象只影响它的那 1 个槽（但仍改变这一项测试）。要改测试清单/顺序先克隆 #120500，再考虑克隆 #120254/#119948/#119925。
10. **改 TestType 不一定换到另一套 spawn**：兵种/出生名单在 #119948 的三个 Mission*_OnlyForTest（→TUnitSpawnInfos）与两个 TEugB 镜像里；Test 宏自身没有任何池/引用。要改测试单位还要同步 TIASkirmishDescriptor 列表和（若运行时读）TEugB dico/wrapper（见 TUnitSpawnInfos 深档）。
11. **入口不在常规游戏路径**：TIASkirmishList #119925 是 top=True、0 ObjectReference 入边、无 EXPR 的孤根；#120254 不在 22 个 solo 列表 / IAStrategyConfiguration 中，只被 IATestAntiRegressionDescriptor→#119948 引用。普通遭遇战是否完全不读这条支路未知；别期待常规 AI 对局会跑这 14 个 Test。EXE 有 TGDActionLaunchTestIABenchmark、TActionIA_DumpTestResult 等测试框架类名，触发点未定位。
12. **不要和这些「Test」混淆**：TModernWarfareTestMoralRollRule / TModernWarfareCommonDamageDescriptor.TestMoralRollRule 是战斗规则；TEnumTestType 同时用于 TUnitSpawnInfos key；EXE 里还有大量 ZTest/StencilTest 等图形/无关字符串。TMacroActionDescriptor_Test / TMacroAction_Test / TTreeGenerator_Test 才是本类族。
13. **别按 id 邻接推其它宏**：只有这 14 个 Test id 连续（120639–120652）。其它宏类的 id 是跳的（例如 Attack 120313–121273 跨度缺 918 个 id）；不要以为 Test 旁边就是 Test 或宏。
14. **克隆/导出的问题**：14 个 Test 都 non-top 且没有 EXPR；克隆出来的新对象是否自动 top、是否需要 EXPR 名、编辑器/工具/引擎能否看见它，完全未测；#120500 与 #120254 也 non-top。TOPO 是导出/顶层标记还是加载集合，未证。

## 9. 实验规格（全部 `not_run`；由 lead 统一测试通道执行）

| id | 验证什么 | 关键变量 / 判读 | 状态 |
|---|---|---|---|
| **TMT-T1-testtype-mission-key-map** | TestType n ↔ `#119948.MissionAndUnitList_OnlyForTest[key=n]` 是否同义（同 TEnumTestType） | A 原版；B 克隆 #119948（并把 #119925 的指针改指克隆），仅互换 key1/key2 值；C 克隆 #120500+120639（#120254.FirstGenerator 指克隆），槽0 TestType 1→2；D=B+C。看测试加载的 spawn 名单/结果是否跟 key 走。`B/C` 变化→同 key 对应成立；只有 B 变→Test 宏不参与；都不变→读别的表或不跑 | not_run |
| **TMT-T2-testtype-domain** | TestType 合法域与重复影响 | 克隆 120639：0 / 15 / 16 / 99 / 重复（把 120640 的 2 改 1）。看加载报错/跳过/重复/崩溃；0/15 被拒→合法域 1..14；重复 1 跑两次→TestType 直接索引场景 | not_run |
| **TMT-T3-list-order-coverage** | #120500.GeneratorList 的 14 项是否全部、按序被消费 | 只留 120639 / 只留 120652 / 交换前两项 / 把 120639 重复 14 次；看测试项数、顺序是否跟着变。只跑 1 项→按列表消费；仍跑 14 项→别处硬编码 | not_run |
| **TMT-T4-test-in-normal-strategy** | Test 宏能否在普通策略里用 | 克隆 #119926(AI Attack) 的生成器 #119956（7 项；与 121070 共用）与策略，并把 #119925 的 119926 槽临时指向克隆；把一个槽换成克隆 Test，或追加。普通 AI 对局同 seed≥3；无效果→只在 IA_Test 生效；出现测试动作→宏通用 | not_run |
| **TMT-T5-prodproperties** | ProdProperties=[1,7] 的作用 | 克隆 120639：A [1,7]；B [1]；C [2,4,6,8]；D [1,4,6,8]；E []/删；F [7]。看测试加载/spawn/生产失败日志是否有差 | not_run |
| **TMT-T6-generationtype** | GenerationType=3 的语义 | 克隆 120639：GT 1/7/8/9/2/5/4。看是否加载失败/测试跳过/改走别的生成模式 | not_run |
| **TMT-T7-targetselection** | TargetSelection=2 在 Test 中是否有作用 | 克隆 120639：TS 1/0/3/删字段；看测试目标选择结果/日志/异常 | not_run |
| **TMT-T8-scope-and-entry** | 是否只在 IA_Test 分支被读、入口范围 | A 原版；B #120500 只留 120639；C #119925.IATestAntiRegressionDescriptor 换/清；D 克隆 #119925 使 solo 一槽→#120254。普通对局 vs IA_Test 对照 | not_run |

> 每行完整实验说明（含 A/B/C/D 与判读）见 JSON `tests[]`。本 Agent 未启动游戏、未改 NDF；所有实验状态 = `not_run`。**前提**：能否触达 IA_Test/anti-regression 路径本身未知（见 §10）；若不能触发，仅能做加载/编辑器校验。

## 10. 未知项 / open questions

1. **TestType 1..14 ↔ MissionAndUnitList 15 个 key 的数值对应未证**：同枚举 `TEnumTestType`（EXE RTTI）；Mission key 有 15 个、Test 只到 14（缺 15=MixedCompanies）。设计上是否 TestType n ↔ key n？（TMT-T1/T2）
2. **Test 宏的运行时行为与触发入口**：是否真的驱动反回归测试（跑 TUnitSpawnInfos 场景、等结果、输出到 `TActionIA_DumpTestResult`）？普通 skirmish 是否完全不读？#119925 是 top、0 入边、无 EXPR 的孤根，只经 IATestAntiRegressionDescriptor→#119948(IA_Test)→#120254→#120500；QA/命令行/benchmark 入口在哪（EXE 有 `TGDActionLaunchTestIABenchmark`/`TGDActionLaunchDynamicCampaignTest`）？
3. **三个枚举的含义**：GenerationType=3 的官方成员名/语义（是否=Test 模式）、ProdProperties [1,7] 中 1 和 7 各是什么、TargetSelection=2 在 Test 中为何固定 2；成员名都不在 NDF/EXE 字符串里（只有 RTTI 类型名）。
4. **为什么全 non-top、无 EXPR**：是测试数据不导出的标记、历史遗留，还是 TOPO 不是加载集合？#120500/#120254 也分别是唯一 non-top 的生成器/策略——是否影响加载、工具可见性、克隆后的 top/EXPR 分配？
5. **GeneratorList 槽序的意义**：`[1,2,3,4,6,7,10,8,9,5,13,11,12,14]` 是执行顺序/优先级/历史追加？若重排或重复会怎样（TMT-T3）？为何 TestType 5 在 10 之后、13 在 11 前？
6. **#120254 的 StrategyName hash 776944135737** 对应文本是什么（未解析）？它只有 StrategyName+FirstGenerator、0 transition 且不在 solo/config 中，是否只用于 anti-regression？
7. **Mission 名单由谁读**：#119948 内联的 Mission*_OnlyForTest，还是 TEugBListPBaseClass/TEugBDicoPBaseClass（Test_MissionAndUnitList，15 key 镜像）？两套表示在 TUnitSpawnInfos 深档中未决（EBL-T2-class）。
8. **key 15 为什么没有对应 TestType**？它是后加数据、Bug 还是另用？哪些 TestType 对应哪些主题（key 主题由 wrapper 名推测；见 §5.3）？
9. **TMacroAction_Test / TTreeGenerator_Test 的 vtable 方法与 TestType 的 dispatch 关系**？运行侧测试类（TActionIA_DumpTestResult / TActionIA_TargetAttack_ForTest / TCondition_AllUnitsInTestAreSupplied）如何参与？没有源码。
10. **TestType 的 14 个值是否各自独立可跑、有依赖顺序**？为什么 1..4 先、10 在 5 前；是否只是 enum 数值在列表里乱序？
11. **EXE 基类公共槽 vs NDF 只有 4 字段**：强行给 Test NDF 对象写 PoolModelList/NumberOfMacro/LaunchASAP_RatioMin 等 NDF schema 未声明的字段会怎样（忽略/加载失败/起作用）？
12. **这些 Test 数据是否在当前版本实际运行**（还是内部 QA 构建专用）？是否有场景脚本按 id/EXPR 硬编码引用（EXE 字符串里 IA_Test / SKIRMISH_TEST 等 0 命中，但 RTTI 中有测试类）？
13. **克隆语义**：新 Test 对象是否自动 top / 获得 EXPR / 被引擎加载；#119925 这种 top、0 入边、无 EXPR 的 singleton 克隆是否被采用；#120500 这种 non-top 生成器被 FirstGenerator 引用时引擎能否归档？
14. **TEnumTestType 是否还用于其它字段/代码**（除 TestType 与 MissionAndUnitList key 外）？目前 RTTI/NDF 只发现这两处。TestType↔Mission key 是否受 mission 顺序/难度/地图影响（15 个 key 到底代表 15 张测试图还是 15 个测试组）？

## 11. 证据与来源

### 11.1 关键证据（本轮只读重算，全部可复现）

- **类身份**：TMacroActionDescriptor_Test = classes[348]；14 个对象；ids 120639–120652 连续（span 14，无缺号）；offset 17945790→17946726，步长 72 B；无 ClassNameForDebug、无字符串。
- **声明属性**：pid 1896 GenerationType、1897 ProdProperties、1898 TestType、1899 TargetSelection；14 个对象每个都恰好这 4 个，fill 1.0；`schema_reference.json:28617–28675` 的 objects=14 / used 14×4 与重算一致。
- **值**：GenerationType `3×14`；ProdProperties `[1,7]×14`；TestType `1..14 各 1`；TargetSelection `2×14`；14 个完整属性签名各 1 个对象（唯一差异 TestType）。
- **TestType→id**：120639→1、120640→2、120641→3、120642→4、120643→6、120644→7、120645→10、120646→8、120647→9、120648→5、120649→13、120650→11、120651→12、120652→14；GeneratorList 槽序 = id 升序 → TestType 序 `[1,2,3,4,6,7,10,8,9,5,13,11,12,14]`。
- **top / EXPR**：14/14 top=False；14/14 无 EXPR 路径（全库 15,874 条 EXPR 唯一，0 条指向 120639–120652 或 120500/120254）；14 个 Test 是 193 个宏对象中唯一非 top 的一批（其余 179/179 top）；#120500 是 152 个生成器中唯一 non-top，120254 是 41 个策略中唯一 non-top。
- **入边**：126,019 对象 / 385,812 ObjectReference 槽全量扫描 → 14 条指向 Test；全部来自 #120500.GeneratorList[0..13]，每对象恰 1 条；无其它 owner/属性；无 target class 不符、无悬空。14 槽/1,054 = 1.33%；1/152 生成器、1/41 策略；14/14 对象被引用（0 闲置）。
- **出边**：0 条 ObjectReference；只有 4 个内联字段（3 个 Int32 枚举 + 1 个 List<Int32 enum>）。
- **生成器 #120500**：TSequenceGeneratorDescriptor_Wargame，top=False，唯一属性 GeneratorList（len 14），无 FrontLineType/ForcedFrontlineRatio；first_refs=1（#120254.FirstGenerator）、origin_refs=0、dest_refs=0；in_strategy_graph=true、role=first_only；0 transition 入/出边。
- **策略 #120254**：TIAGeneralStrategy，top=False，仅 2 属性 StrategyName=776944135737、FirstGenerator→(120500,330)；没有 TransitionList 属性（不是空表）、0 transition；只被 #119948.GeneralStrategy 引用；不在 22 个 solo 列表/IAStrategyConfiguration 中。
- **上游描述符 #119948**：TIASkirmishDescriptor，top=True，EXPR `$/GFX/Everything/IA_Test`；NeverMiss=True、NoCrit=True；6 字段（3 个 Mission*_OnlyForTest MapList + NeverMiss + NoCrit + GeneralStrategy→120254）；唯一入边来自 TIASkirmishList #119925.IATestAntiRegressionDescriptor。
- **根 #119925**：TIASkirmishList，top=True，0 ObjectReference 入边，无 EXPR，3 字段（`IAStrategyListForSoloCampaign` 22 槽 / `IAStrategyConfiguration` MapList[3]→18 策略槽 / `IATestAntiRegressionDescriptor`→119948 1 槽）。三字段合计 41 条策略引用（22+18+1），但只有 IATest 这 1 槽通向 #120254 的 Test 支路。孤根，是否/如何被选未知。
- **EXE 注册**：类描述符 ctor 0x10472b0 → [0x2058d0c]；工厂 0x10673d0 alloc 0x50、vtable 0x19f4f48、+0x48/+0x4c=0；注册 0x1074240：TestType +0x48（0xffa330 → TEnumTestType），TargetSelection +0x4c（0xffa630 → TTargetSelectionType）；基类 0x10742b0 有 10 个公共槽（+0x0c..+0x45）。
- **EXE 枚举证据**：TestType vtable 0x19f5eb8→COL 0x1c12cd4→RTTI 0x1f73188 `TPropertyFastAndDumbReadWriteField<W4Type@TEnumTestType...>`；TargetSelection vtable 0x19f5e48→COL 0x1c12c0c→RTTI 0x1f730b0 `…TTargetSelectionType…`；re_rtti.txt:12102/12100。
- **枚举链接**：`TFastHashMap<TEnumTestType, evector<evector<refptr<TUnitSpawnInfos>>>>`（re_rtti.txt:11848–11851）；TUnitSpawnInfos 深档：MissionAndUnitList 15 key（1..15）、group 数 6,8,5,9,9,18,11,8,5,6,3,3,4,2,1、150 引用 / 115 不同 spawn；同序 1..11,14,12,13,15。key15=MixedCompanies 只有 1 group / 4 spawn 引用。
- **运行侧 RTTI**：TMacroAction_Test（vtable 0x19f4f7c 主 / 0x19f4fe8 次）、TTreeGenerator_Test（0x19f4ff0）；TActionIA_DumpTestResult、TActionIA_TargetAttack_ForTest、TCondition_AllUnitsInTestAreSupplied；字符串 `TGDActionLaunchTestIABenchmark`、`TGDActionLaunchDynamicCampaignTest`。
- **跨类**：10 个宏类 193 对象；Test 14 个（并列 123/375，10 宏类第 6）；GT3 只在 Test；PP 7 只在 Test；TargetSelection 声明于 3 类 76 对象、实际填 71 个（Attack 41、AirStrike 16、Test 14）；GenerationType 10 类 193 个；ProdProperties 9 类 176 个（实际填 161）。
- **T-34**：295 对象/107 类：Test=0、任何宏=0、generator=0；data/editor/project.json 0 命中。
- **数据指纹**：`everything.ndfbin` 1,578,004 B / SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR / 385,812 槽。EXE 30,103,040 B / SHA-256 fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde。

### 11.2 来源清单

- docs/modules/DEEP_PLAN.md:27–47（§2）、:54–63（子 Agent 只读边界）
- data/reports/schema_reference.json:28617–28675（TMacroActionDescriptor_Test：objects 14；4 props used 14/14 fill 1.0）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65…9dc2c8；只读 core/ndf.py 全量解析；385,812 个 ObjectReference 槽、15,874 EXPR）
- docs/UNIT_SCHEMA.md:385（Test 14 / 4 / GenerationType, ProdProperties, TargetSelection, TestType）、:611（TIASkirmishList 1 / 3）
- docs/NDF_DATA_GRAMMAR.md:43–59,79（0x02 Int32、0x11 List；ObjectReference）
- docs/UNIT_AUTHORING_GUIDE.md:229（IAStrat module 槽 22）、§4（克隆/查底稿流程）
- docs/modules/05-identity-logic.md、docs/modules/00-overview.md（grep Test/MacroAction：无本类）
- data/modules/deep/TSequenceGeneratorDescriptor_Wargame.json 与 docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.md（152 生成器 / 1,054 槽 / macro_action_anatomy；#120500 唯一 non-top：14×Test、strategy 120254、reachable 120254、first_only）
- data/modules/deep/TMacroActionDescriptor_Attack.json 与 .md（宏族 10 类 193 对象；GenerationType / TargetSelection / ProdProperties 跨类分布；EXE 基类注册 0x10742b0、Attack/Test 子类注册）
- data/modules/deep/TMacroActionDescriptor_Capture.json/.md、TMacroActionDescriptor_Defense.json/.md、TMacroActionDescriptor_AirStrike.json/.md、TMacroActionDescriptor_Wait.json/.md（同族对照：Test 14 / 4 props / 14 slots；GT3 仅 Test；PP [1,7]；TS 3 类；non-top/无 EXPR）
- data/modules/deep/TUnitSpawnInfos.json 与 docs/modules/deep/TUnitSpawnInfos.md（§4.2 15 个 Mission key、group 数、150 refs/115 spawn、key 序 1..11,14,12,13,15；TEnumTestType 的 RTTI；wrapper 主题；TEugB 镜像）
- docs/modules/deep/TIAGeneralStrategy.md:293–298,494 与 data/modules/deep/TIAGeneralStrategy.json（#120254 anti-regression：唯一 non-top、无 TransitionList、FirstGenerator 120500、StrategyName 776944135737、唯一入边 #119948.GeneralStrategy）
- docs/modules/deep/TIAGeneralStrategyTransition.md:306,420 与 data/modules/deep/TIAGeneralStrategyTransition.json（#120254 0 transition；#119925→#119948→#120254 链）
- archive/shelved/reverse_engineering/re_rtti.txt:11731,11779,11786、11848–11851、11908–11917、12046–12048、12082、12100–12104
- data/orig/WarGame3.exe.orig（30,103,040 B；SHA-256 fe70e785…ecde）；只读 pefile+capstone（archive/shelved/tools_legacy/re_pe.py）：类描述符 0x10472b0、工厂 0x10673d0、注册 0x1074240、基类注册 0x10742b0；类名串 0x19f5018 / TestType 0x19f5034 / TargetSelection 0x19f45d0；RTTI TD 0x1f73188 / 0x1f730b0；vtable 0x19f4f48 / 0x19f4f7c / 0x19f4fe8 / 0x19f4ff0
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md 与 archive/research/rd_mod-src/development/docs/DATA_MODEL.md（grep：无本类条目）
- archive/shelved/projects/editor/zh_labels.json:1646（“动作描述符测试”）、:653（“测试类型”）；archive/shelved/bigmek_data/schema/class_schema_all.json（旧自动统计 4 props/14 objects）
- Eugen Systems · Steel Division: Normandy 44 Modding Manual（https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf；2026-12-21 web_search 索引摘要；直接 fetch 404；无 TestType 说明）
- 2026-12-21 web_search："TMacroActionDescriptor" / "TestType" / "TEnumTestType" / "IATestAntiRegression" / "IA_Test" / "Wargame Red Dragon" AI modding → 无 Wargame 专用字段/枚举成员表
- 2026-12-21 本机只读重算：%TEMP%\test_analyze1.py、test_data1–5.py、test_cross.py、test_shared.py、test_finalstats.py、test_exe1–5.py、test_rtti2–3.py、test_vt*.py、test_str*.py、test_keymap.py、test_mission.py、test_upval.py、test_seqg.py；数据源仅 everything.ndfbin、WarGame3.exe.orig、re_rtti.txt、本地文档（未启动游戏、未改任何其它文件）

### 11.3 方法 / 边界

- **只读重算**：用 `core/ndf.py` 全量载入 `everything.ndfbin`（EXPR 树按 `(u32 token, u32 oid, u32 child_count, child_count×u32 relative_offset[])` 递归，token→`n.trans`）；全对象属性递归 List/MapList/Map 扫 ObjectReference 槽；EXE 用 `archive/shelved/tools_legacy/re_pe.py` + capstone 只读反汇编。**未启动游戏、未改 NDF、未改任何其它文件**（只写本档 JSON 与本 MD）。
- **口径**：引用计数 = 126,019 个对象全部属性递归的 ObjectReference 槽（385,812 个）；可达性 = 沿用 TSequenceGenerator 深档的 Origine 门控假设 BFS；“策略数”是静态（FirstGenerator + 策略自己的 TransitionList 端点），不是实测。
- **不验证**：引擎何时/什么顺序消费 GeneratorList、Test 宏实际做什么、TestType 的数值语义、触发入口（anti-regression 测试怎么启动）；这些只在 §9 的 tests 与 §10 的 open_questions。

## 附录 A：id ↔ TestType ↔ GeneratorList 槽

| 槽 | id | TestType | 槽 | id | TestType |
|---:|---:|---:|---:|---:|---:|
| 0 | 120639 | 1 | 7 | 120646 | 8 |
| 1 | 120640 | 2 | 8 | 120647 | 9 |
| 2 | 120641 | 3 | 9 | 120648 | 5 |
| 3 | 120642 | 4 | 10 | 120649 | 13 |
| 4 | 120643 | 6 | 11 | 120650 | 11 |
| 5 | 120644 | 7 | 12 | 120651 | 12 |
| 6 | 120645 | 10 | 13 | 120652 | 14 |

## 附录 B：MissionAndUnitList_OnlyForTest 15 个 key（场景语境，TUnitSpawnInfos 深档 §4.2）

| key | group 数 | spawn 引用/不同 | 主题（wrapper 名推测） |
|---:|---:|---|---|
| 1 | 6 | 7 / 7 | AA / AttackHelo / TransportAAInfantry / TransportHeloRecon LowLvl |
| 2 | 8 | 8 / 3 | Artillery / Buratino / Howitzer HighLvl |
| 3 | 5 | 5 / 5 | AA / AttackHelo / Tank / TransportAAInfantry HighLvl |
| 4 | 9 | 9 / 4 | AA / AttackHelo / Tank HighLvl（另一组） |
| 5 | 9 | 9 / 2 | Target_NoWeaponGround_Solo + TransportATInfantry_HighLvl_Company |
| 6 | 18 | 18 / 15 | Forest / 位置（Alpha/Bravo/Bridge/NextToForest） |
| 7 | 11 | 37 / 37 | 运输匹配（AA Infantry / Helo Recon 等） |
| 8 | 8 | 16 / 16 | NoCompany / MixedNoCompanies / MixedTransports / Same*Different* |
| 9 | 5 | 8 / 8 | LowLvl_Company / MixedCompanies |
| 10 | 6 | 7 / 7 | Transport / Helo / AA 混合 |
| 11 | 3 | 8 / 8 | Supply_ChooseBestUnit / ChooseNearest / Simple1 |
| 12 | 3 | 8 / 8 | FOB_ChooseNearest / ChooseNotEmpty / Simple1 |
| 13 | 4 | 4 / 4 | MoveSafely_Complexe / Simple1/2 / WithoutEnemies |
| 14 | 2 | 2 / 2 | Supply_Helico / Supply_Tank |
| 15 | 1 | 4 / 4 | MixedCompanies（无 TestType 15） |

*注意：Mission key 主题来自 TUnitSpawnInfos 的 wrapper EXPR 名 `SKIRMISH_TEST_*` 汇总，只用于理解场景；没有证据证明 TestType n 与 key n 一一对应。*

---

*dossier_author: `deep-macro-test` · updated: 2026-12-21 · 只写 `data/modules/deep/TMacroActionDescriptor_Test.json` + `docs/modules/deep/TMacroActionDescriptor_Test.md`；未启动游戏、未改任何 NDF、未改其它文件。*
