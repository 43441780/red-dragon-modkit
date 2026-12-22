# TMacroActionDescriptor_Defense · 宏动作描述符·防御（战略 AI）

> 状态：**needs_test** · 置信度：**推测**
>
> 结构 / 计数 / 引用 / EXPR 命名 / EXE 注册 = 确定（2026-12-21 对 data/ndf/everything.ndfbin 只读全量重算 + 对 WarGame3.exe 只读 RTTI/反汇编）；字段的运行时语义 = 推测（来自数据分布、EXPR 导出名、EXE 调试串/RTTI、同引擎 SD44 手册与 Steam 社区讨论）。从未启动游戏，所有实验只写规格（tests 全部 not_run）。
>
> 上下文深档：[TSequenceGeneratorDescriptor_Wargame.json](../../../data/modules/deep/TSequenceGeneratorDescriptor_Wargame.json)（GeneratorList / 策略图）、[TPoolModel.json](../../../data/modules/deep/TPoolModel.json)（池与元素）、[TMacroActionDescriptor_Attack.md](TMacroActionDescriptor_Attack.md)（最接近的兄弟类）、[TMacroActionDescriptor_Capture.md](TMacroActionDescriptor_Capture.md)（兄弟类）。对应 JSON：[TMacroActionDescriptor_Defense.json](../../../data/modules/deep/TMacroActionDescriptor_Defense.json)。

## 一句话

TMacroActionDescriptor_Defense 是战略 AI 的「防御」宏动作描述符：22 个对象全部 top-level、全部有唯一 EXPR 导出名（Defense_*/Premiere_Defense/…），只被 TSequenceGeneratorDescriptor_Wargame.GeneratorList 的 125 个槽位（84 个生成器、20 个不同对象、29/41 个策略）引用；12 个用 PoolModelList→TPoolModel→TPoolElement（29 条→14 池→5 种 tuple；14 池全部也在 Attack 池集合内），6 个用教程 PoolType 预设（11–13），4 个只写 GenerationType 的 Maintain 对象。它用 ProdProperties、NumberOfMacro、LaunchASAP_RatioMin、RatioMax、WithdrawalFactor、MaintainForever 约束 AI 守点的编组、集结与撤离；9 个声明属性全部与 Attack 同名（Attack 只多 TargetSelection），GenerationType=5 是整个宏族只在 Defense 出现的值。T-34 闭包 295 对象里 0 命中。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / 位置 | `TMacroActionDescriptor_Defense`，class index **339**（375 类之一）；按实例数 **109/375**，10 个宏类里 **第 3 大**：Capture 50 > Attack 43 > Defense 22 > AirStrike 19 > Wait 17 |
| 声明属性（全部） | **9** 个：`GenerationType`(1860)、`ProdProperties`(1861)、`PoolModelList`(1862)、`LaunchASAP_RatioMin`(1863)、`RatioMax`(1864)、`NumberOfMacro`(1865)、`WithdrawalFactor`(1900)、`MaintainForever`(1901)、`PoolType`(1915) |
| 实例 | **22**；id **120323–121163**；**19** 段连续、跨度内缺 **819** 个 id（中间是别类）；**22/22 TOPO 顶层** |
| 名字 | 无 `ClassNameForDebug` / `_ShortDatabaseName` / 普通字符串字段；**22/22 有唯一 EXPR 导出名** `$/GFX/Everything/<name>`（如 `Defense_defense_DEF`、`Defense_Maintain`、`Defense_conquete_big`、`Premiere_Defense`）；全库 15,874 条 EXPR 路径唯一 |
| 填充分布 | GenerationType 22/22；ProdProperties 18；PoolModelList 12；PoolType 6；NumberOfMacro 18；LaunchASAP_RatioMin 11；RatioMax 18；WithdrawalFactor 1；MaintainForever 1 |
| 形态分区 | **12** 个 PoolModelList 模式（GT1:9 + GT5:2 + GT7:1）；**6** 个 PoolType 教程模式（全 GT1）；**4** 个只写 GenerationType 的 Maintain 裸对象（GT8×3、GT4×1）。PoolModelList 与 PoolType **严格互斥** |
| 出边 | `PoolModelList` → **29** 条 ObjectReference → **14** 个 `TPoolModel`（class index 346）→ **5** 种 tuple；其余 8 个属性非引用；没有直接引用 TPoolElement/单位/字符串 |
| 入边 | **125** 个 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 槽位 → **20** 个不同 Defense 对象 / **84** 个不同生成器（152 的 55.3%）；**113** 个去重 (generator,Defense) 对、12 个重复槽；含 Defense 的策略 **29/41** |
| 可达（Origine 门控假设） | 84 个含 Defense 的生成器：**77** 在策略图、**72** 可达；**97/125** 槽可达；**19/22** 个对象有可达槽；2 个 0 入边（120983、120996）；120683 有 3 引但可达 0 |
| 池共享 | 14 个 Defense 池**全部**也是 Attack 的池（无 Defense 独占池）；最重 [120565,120566] 被 8 个 Defense 用，两池各被 11 个宏引用 |
| T-34 | 闭包 **295** 对象，**Defense = 0**、任何 `TMacroActionDescriptor_*` = 0、generator = 0；`data/editor/project.json` 0 命中 |
| EXE | `WarGame3.exe`（与 `data/orig/WarGame3.exe.orig` 同哈希）；30,103,040 B；SHA-256 `FE70…CDE`；RTTI 有 TMacroAction_Defense / TTreeGenerator_Defense；Defense 工厂 0x1067150（0x48 字节、无额外字段），Attack 工厂 0x1067030（0x4c 字节、+0x48 TargetSelection）；基类字段注册 0x10742b0 |
| 数据指纹 | `everything.ndfbin` 1,578,004 B；SHA-256 `6b829a65…dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR |

**最容易记错的数**：**22** 个对象；**20** 个被 GeneratorList 引用（**2** 个闲置）；**125** 个槽位（不是对象数）；**84** 个生成器；**113** 个 (generator,Defense) 去重对 / **12** 个重复槽；**29/41** 个策略含 Defense；**29** 条 PoolModelList 引用；**14** 个池；**5** 种池 tuple；**12/6/4** 三种形态；**9** 个声明属性；**20** 种完整属性签名；**1** 个 GT5 专属值。

## 2. 它做什么（机制 + 证据链）

```text
TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition.Origine|Destination
    └─ TSequenceGeneratorDescriptor_Wargame（152 个）· GeneratorList（1,054 项；Defense 125 项 / 84 个生成器）
         └─ TMacroActionDescriptor_Defense（22；20 被引用；29/41 策略含 Defense）
              ├─ PoolModelList（12 对象 / 29 条）→ TPoolModel（14 池）→ ModelList → TPoolElement（TypePriority/Price/Nb/Required/FixedNb/TransportTypePriority）
              │     （14 池全部也是 Attack 的池：120565/120566、120586–120590、120595/120596、120623–120626、120667）
              ├─ PoolType（6 对象；11–13）── 教程预设池；没有 PoolModelList
              └─ 裸 Maintain 占位（4 对象；GT8×3：120577/120996/121000；GT4×1：120630；只有 GenerationType）
```

它属于战略 AI（IAStrat）的 10 个 TMacroActionDescriptor_* 子类（共 193 个对象；Defense 22 个，是第 3 大：Capture 50 > Attack 43 > Defense 22 > AirStrike 19）。数据链与 Attack 相同：TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition 选定 TSequenceGeneratorDescriptor_Wargame（152 个）→ 其 GeneratorList（1,054 项）中有 125 项（11.9%）是 Defense（84 个生成器、20 个不同对象、113 个去重 (generator,Defense) 对）；29/41 个策略至少含 1 个 Defense，全部 29 个在 Origine 门控假设下可达。GeneratorList 里的一条 Defense 就是一条「守点」指令模板：12 个对象用 PoolModelList 指 TPoolModel→TPoolElement（29 条→14 池→5 tuple）来给兵种组成（TypePriority/Price/Nb/Required/FixedNb/TransportTypePriority 由池内元素决定），6 个教程对象用 PoolType 预设码（11–13），4 个只写 GenerationType 的 Maintain 对象；再用 ProdProperties、NumberOfMacro、LaunchASAP_RatioMin、RatioMax、WithdrawalFactor、MaintainForever 约束产出、集结（出发）与撤退。它不引用任何具体单位：T-34 #19914 的 295 对象闭包里 0 个 Defense/宏/生成器，改它只影响 AI 防守点的兵种、时机与撤退，不改单位属性。

语义证据：EXE RTTI 有 TMacroAction_Defense 与 TTreeGenerator_Defense（另有 TTreeGenerator_DefendPosition、TActionIA_DefendPosition、TActionIA_MultipleDefense、TActionIA_MultipleDispatchUnitListOnDefense、TCostComputerForDefense 等一圈 Defend/Defense 类）；紧邻类名 TMacroActionDescriptor_Defense 的调试串是“Pas de point de defense ou deja defendus par une autre mission”（没有防御点，或已被另一任务防御 → 任务无效）、“B_FL_IADEF”、“Invalide par le sharing”；对象名 Defense_defense_DEF/ATK、Defense_neutre、Defense_Marine、Defense_conquete_big、Defense_Maintain*、Premiere/Deuxieme/Troisieme_Defense 等也一致。据此推断：引擎在战略层为防守点生成一条 Defense mission，按 PoolModelList/PoolType 生产/集结部队、拉到该点并维持（GT4/8 的 Maintain 变体只写 GT、不产兵），并通过 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor 控制出发与撤收。以上证据只到 RTTI/字符串/字段分布层，精确的运行时算法未跟踪源码、未实测，故整体 confidence=推测。

数据里正好分三种形态：12 个 PoolModelList 模式、6 个 PoolType 模式（全是教程对象）、4 个只写 GenerationType 的 Maintain 对象（GT8×3：Defense_Maintain 120577、Defense_Maintain_Launched 120996、Defense_Maintain_DEF 121000；GT4×1：Defense_Maintain_EvenNotLaunched 120630）。GenerationType 分布 1:15、8:3、5:2、4:1、7:1；GT5 只出现在 Defense（120336 Defense_defense_DEF 8 槽/8 生成器/14 策略 与 120594 Defense_defense_ATK 18 槽/9 生成器/6 策略，后者在 3 个不可达生成器里各重复 4 次）。120577 Defense_Maintain 是重共享对象（58 槽/58 生成器/21 策略，20 个可达策略）；120663 Defense_conquete_big 是唯一同时写 WithdrawalFactor=0.1 与 MaintainForever=True 的对象，也是唯一用 PP [2,4,6,8] 的 Defense；120983 Defense_neutre_ATK 与 120996 Defense_Maintain_Launched 0 入边。

**不是单位模块**：没有 `ControllerName`/`InitStage`/`Selection`/`Default`/`_ShortDatabaseName`/字符串；`Unit_T34_85M #19914` 的 ObjectReference BFS 闭包（295 对象）里没有本类，`data/editor/project.json` 0 命中。它只能在 `GeneratorList` 里被找到。

**数据链（已核实）**：`TSequenceGeneratorDescriptor_Wargame.GeneratorList` → `TMacroActionDescriptor_Defense` → `PoolModelList` → `TPoolModel` → `ModelList` → `TPoolElement`（另 6 个对象走 `PoolType` 教程分支）。

**EXE 侧（字符串/RTTI 层，不是函数级数据流）**：RTTI 紧邻 `TMacroActionDescriptor_Defense` 有 `TMacroAction_Defense` 与 `TTreeGenerator_Defense`；另有 `TTreeGenerator_DefendPosition`、`TActionIA_DefendPosition`、`TActionIA_MultipleDefense`、`TActionIA_MultipleDispatchUnitListOnDefense`、`TCostComputerForDefense`。类名块紧随其后的是 `“Pas de point de defense ou deja defendus par une autre mission”`（没有防御点 / 已被另一任务防御）、`B_FL_IADEF`、`“Invalide par le sharing”`。基类生产失败串（`Impossible de produire l'unite de commandement`、`Le deck est vide, impossible de produire assez d'unite pour faire la mission`、`Toutes les unites sont mortes et il n'y a ni production infinie, ni renfort`）说明任务会从牌组生产单位并可能因牌组/部队耗尽失败。

**社区**：SD44 官方 Modding Manual 的 AI 节把 MacroAction 描述为控制单位群组完成 attack/defend 等具体目标，`TPoolModel` 描述每个 action 所需单位；Steam「Adjusted Battle AI」讨论解释 `LaunchASAP_RatioMin` 是「集结到 % 再 launch mission」。二者都未点名 Defense 字段。

## 3. 九个声明属性

### 3.1 一览表

| 属性 | prop_id | 类型（RTTI / 枚举） | used/22 | fill | 值分布 |
|---|---:|---|---:|---:|---|
| `GenerationType` | 1860 | Int32（enum TMacroActionGenerationType） | 22 | 1.000 | 1×15、8×3、5×2、4×1、7×1 |
| `ProdProperties` | 1861 | List<TProdProperty（enum）> | 18 | 0.818 | [1,4,6,8]×5、[1,6]×5、[1,8]×3、[1,4,6]×1、[1,4,8,6]×1、[1,4,8]×1、[1]×1、[2,4,6,8]×1、(absent)×4 |
| `PoolModelList` | 1862 | List<ObjectReference→TPoolModel> | 12 | 0.545 | [120565,120566]×8、[120586,120587,120588,120589,120590,120667]×1、[120595,120596]×1、[120623,120624,120625,120626]×1、[120667]×1、(absent)×10 |
| `PoolType` | 1915 | UInt32 | 6 | 0.273 | 11×2、12×2、13×2、(absent)×16 |
| `NumberOfMacro` | 1865 | Int32 | 18 | 0.818 | 1×17、2×1、(absent)×4 |
| `LaunchASAP_RatioMin` | 1863 | Float32 | 11 | 0.500 | 0.2×4、1.0×3、0.1×1、0.3×1、0.4×1、0.5×1、(absent)×11 |
| `RatioMax` | 1864 | Float32 | 18 | 0.818 | 1.0×10、2.0×4、3.0×2、4.0×1、6.0×1、(absent)×4 |
| `WithdrawalFactor` | 1900 | Float32 | 1 | 0.045 | 0.1×1、(absent)×21 |
| `MaintainForever` | 1901 | Bool | 1 | 0.045 | True×1、(absent)×21 |

> 注：只有 `GenerationType` 是 22/22 必填；其余字段都可省略。Bool 原版只在 True 时写出（`MaintainForever` True×1 / 缺省×21，没有 False）。

### 3.2 `GenerationType` — Int32（enum TMacroActionGenerationType）

- prop_id **1860** · NDF 类型 `Int32 (0x02)` · 填充 **22/22**（fill 1.000）
- 分布：1×15、8×3、5×2、4×1、7×1
- **含义**：生成模式枚举（EXE RTTI 证实类型名 TMacroActionGenerationType；Defense 与 Attack 共用基类注册 0x10742b0，字段名块含 GenerationType）。决定这条宏按哪种方式被生成/维持。Defense 只出现 1/4/5/7/8：1=常规 15 个；8=三个裸对象 Defense_Maintain（120577，58 槽/58 生成器）、Defense_Maintain_Launched（120996，0 入边）、Defense_Maintain_DEF（121000，2 槽）；4=裸对象 Defense_Maintain_EvenNotLaunched（120630，7 槽/7 生成器）；5=Defense_defense_DEF（120336）与 Defense_defense_ATK（120594）——**5 是全宏族只在 Defense 出现的值**；7=Defense_mode_eco（120659，1 槽）。4/8 与 *_Maintain* 导名严格对应，是最强的语义旁证；5/7 的官方枚举成员名在 NDF/EXE 字符串里都不存在，只能推断。
- **典型**：1:15、8:3、5:2、4:1、7:1（fill 22/22，唯一必填字段）。非 1 的最大用户：120577 Defense_Maintain（58 槽/58 生成器/21 策略）、120336/120594（GT5）。
- **改法 / 坑**：常规新建/换参数保留 donor 的 1。不要写 Defense 从未出现的 0/2/3/6/9（2 只在 Capture、3 只在 Test、6 只在 Attack、9 只在 Reco）。4/8 对象是裸对象（仅 GenerationType），不是漏填，不要给它们补池/补数字；普通 Defense 把 1 改成 4/5/7/8 等于换语义（未测，见 TDEF-T3）。

### 3.3 `ProdProperties` — List<TProdProperty（enum）>

- prop_id **1861** · NDF 类型 `List (0x11) of Int32 enum values` · 填充 **18/22**（fill 0.818）
- 分布：[1,4,6,8]×5、[1,6]×5、[1,8]×3、[1,4,6]×1、[1,4,8,6]×1、[1,4,8]×1、[1]×1、[2,4,6,8]×1、(absent)×4
- **含义**：生产属性列表：TProdProperty 枚举值数组（RTTI 为 evector<W4Type@TProdProperty>），不是对象引用。Defense 只用 1/2/4/6/8。按集合看，[1,4,6,8] 共 6 个（120986 存成 [1,4,8,6]），其次 [1,6] 5 个、[1,8] 3 个（三个 PoolType 教程 121123–121125）；[1] 只有 120659 Defense_mode_eco，[2,4,6,8] 只有 120663 Defense_conquete_big，[1,4,6] 121160，[1,4,8] 121163；4 个裸 Maintain 对象缺省。各值档到底控制什么，无文档/代码证据；2 在 Defense 只出现在 conquete_big，与 Attack 主流的 [2,4,6,8] 不同。
- **典型**：[1,4,6,8] 5（另 120986 存成 [1,4,8,6]）、[1,6] 5、[1,8] 3、[1,4,6] 1、[1,4,8] 1、[1] 1、[2,4,6,8] 1；缺省 4。按集合看 [1,4,6,8] 共 6。
- **改法 / 坑**：照 donor 的整数 tuple 抄。Defense 的常规档是 [1,4,6,8] 或 [1,6]；不要照抄 Attack 主流的 [2,4,6,8]（Defense 只有 120663 用）。7 只在 Test，别混。改它先克隆宏；不写/空表会怎样未测（TDEF-T8）。

### 3.4 `PoolModelList` — List<ObjectReference→TPoolModel>

- prop_id **1862** · NDF 类型 `List (0x11) of ObjectReference (0xBBBBBBBB；target class index 346)` · 填充 **12/22**（fill 0.545）
- 分布：[120565,120566]×8、[120586,120587,120588,120589,120590,120667]×1、[120595,120596]×1、[120623,120624,120625,120626]×1、[120667]×1、(absent)×10
- **含义**：防御任务的兵种池列表（有序）：12/22 有，长度 1–6。8 个用 [120565 PoolModel_defense_blindee, 120566 PoolModel_Defense_Marine]，另 [120595,120596] BvD（120454）、[120586..120590,120667] ATK01–05+Marine skirmish（120676 Defense_Mixte）、[120623..120626] ATK01–04_2KW（120488 Defense_2KW）、[120667] 单 Marine skirmish（120683 Defense_Marine）。29 条引用→14 池→5 tuple；每项 target class index 346（TPoolModel）；与 PoolType 严格互斥。**14 个池全部也是 Attack 的池**（无 Defense 独占池）。
- **典型**：长度：2×9、6×1、4×1、1×1；缺省 10 = 6 个 PoolType + 4 个裸对象。Defense 内引用最多：120565/120566 各 8、120667 2，其余各 1；池侧：120565/120566 各被 11 个宏引用、120586–120590 各 15、120667 5。
- **改法 / 坑**：换兵种组成：先克隆宏→改/换 PoolModelList 项（target class index 346，别填 wrapper 125xxx）。池高度共享（120565/120566 各 11 个宏：Attack 120313/121107 + Deploy 120314 + 8 个 Defense；120586–120590 各 15 个），要改池内容必须先克隆 TPoolModel，改槽位还要克隆 TPoolElement（335 个各 1 父、非 top-level）。顺序/空表/加第 7 项未测（TDEF-T7）。

### 3.5 `PoolType` — UInt32

- prop_id **1915** · NDF 类型 `UInt32 (0x03)` · 填充 **6/22**（fill 0.273）
- 分布：11×2、12×2、13×2、(absent)×16
- **含义**：池类型/教程预设池码：6/22 有值，全部是教程对象（AI Tuto 1/2/4），全部没有 PoolModelList。值只用 11/12/13：Tuto 1 的 Premiere_Defense 121123=11、Deuxieme_Defense 121124=12、Troisieme_Defense 121125=13；Tuto 2 的 121134=11；Tuto 4 的 121160=12、121163=13。同名在别的宏类按动作族分段：Attack 也是 11–13、Capture 31–34、Supply 61、AirStrike 81–82、Deploy 1；与 TPoolModel.PoolType（只有 2，偏海军）完全无关。
- **典型**：11×2（121123、121134）、12×2（121124、121160）、13×2（121125、121163）；缺省 16。
- **改法 / 坑**：只在教程/剧本对象上出现；普通遭遇战 AI 不要写它（它不配 PoolModelList，是另一套取池方式）。不要把 TPoolModel 的 2 或 Capture 的 31–34 抄来。11–13 的映射未证（TDEF-T6 可在 AI Tuto 1 里互换）。

### 3.6 `NumberOfMacro` — Int32

- prop_id **1865** · NDF 类型 `Int32 (0x02)` · 填充 **18/22**（fill 0.818）
- 分布：1×17、2×1、(absent)×4
- **含义**：宏动作数量（直译）：该 Defense 描述符要生成/保留的宏份数（推断）。18 个有值里 17 个=1；唯一 2 是 121160 Defense_T55s_OneByPos_Tuto_4（教程 Tuto 4 的「T-55 按位置逐个」），缺省 4 = 裸对象。它和生成器里同一 Defense 重复几次是两件事：120594 在 121079/121086/121093 各写 4 遍但 NM=1；121160 只写 1 处而 NM=2。
- **典型**：1×17、2×1（121160）、缺省 4。
- **改法 / 坑**：常规写 1。不要靠改 NM 来制造多份（生成器重复可能只是固定序列）；2 的语义未证（TDEF-T9）。

### 3.7 `LaunchASAP_RatioMin` — Float32

- prop_id **1863** · NDF 类型 `Float32 (0x05)` · 填充 **11/22**（fill 0.500）
- 分布：0.2×4、1.0×3、0.1×1、0.3×1、0.4×1、0.5×1、(absent)×11
- **含义**：「尽快发射的最小比率」（直译）。社区证据（Steam「Adjusted Battle AI」讨论，紧邻字段名）：AI 先把该任务相关单位在出生区附近集结，达到该百分比后才启动 mission；设 1.0 就等全部到齐才前进。Defense 值 0.1–1.0，最常见 0.2（120323、120336、120454、120594 四个常规 DEF/ATK 对象）；1.0 是三个教程 Premiere/Deuxieme/Troisieme_Defense（121123–121125，与 PoolType 11/12/13 配对）；缺省 11 个。
- **典型**：0.2×4、1.0×3、0.1×1（120983，未使用）、0.3×1（120659）、0.4×1（120663）、0.5×1（121163）；缺省 11。
- **改法 / 坑**：按 0–1 的比例写（0.2=20%），不要写 20；调高→更晚出发（先等兵），调低→更早。与 RatioMax 保持 min ≤ max（原版 11/11 成立）。先做 TDEF-T1。

### 3.8 `RatioMax` — Float32

- prop_id **1864** · NDF 类型 `Float32 (0x05)` · 填充 **18/22**（fill 0.818）
- 分布：1.0×10、2.0×4、3.0×2、4.0×1、6.0×1、(absent)×4
- **含义**：比率上限（直译）。与 LaunchASAP_RatioMin 成对出现；Defense 有 11 个 LAS，11 对全部 min ≤ max（min 0.1–1.0，max 1.0–6.0）。只与 Attack 共享此字段。像是同一 ratio 区间的上界（若 min 是集结比例，max 可能是停止生产/最大超量/目标规模上限），但无代码或实验证据。Defense 最大 120594=6.0；120983=4.0；120336/120663=3.0。缺省 4 个裸对象。
- **典型**：1.0×10、2.0×4（120323、120454、120986、121163）、3.0×2（120336、120663）、4.0×1（120983）、6.0×1（120594）；缺省 4。
- **改法 / 坑**：保持 ≥ LaunchASAP_RatioMin。Defense 原版常用 1.0/2.0（14/18）；想更激进可用 3–6（120336=3.0 / 120594=6.0）。反序/缺省语义未测（TDEF-T2）。

### 3.9 `WithdrawalFactor` — Float32

- prop_id **1900** · NDF 类型 `Float32 (0x05)` · 填充 **1/22**（fill 0.045）
- 分布：0.1×1、(absent)×21
- **含义**：撤离系数（直译）。22 个 Defense 只有 120663 Defense_conquete_big = 0.1 有值；Attack 15 个有值（0.2–0.4）。只与 Attack 共享。推测是「损失/态势达到该比例时撤退或放弃任务」的阈值，方向/分母未证。
- **典型**：0.1×1（120663）；缺省 21。
- **改法 / 坑**：原版绝大多数省略。要调只能从 120663 克隆（0.1→0.2/0.3/删字段做对照，TDEF-T4）；缺省默认值未知（可能 0/不撤）。

### 3.10 `MaintainForever` — Bool

- prop_id **1901** · NDF 类型 `Bool (0x00)` · 填充 **1/22**（fill 0.045）
- 分布：True×1、(absent)×21
- **含义**：永久维持：True 表示该防御宏一直保持、不自动结束（推断）。只有 120663 Defense_conquete_big 写 True（同为唯一 WithdrawalFactor）；Attack 2 个（Attaque_conquete 120522、Attaque_conquete_big 120993），Supply 6、Reco 3。
- **典型**：True×1（120663）；省略 21（Bool 只在 True 时写出是原版惯例，缺省推断 False）。
- **改法 / 坑**：只给需要「拿下后继续守/永不撤」的防御宏写 True；原版没有 False 形态（缺省是否等于 False 未证）。改它先克隆 120663（TDEF-T4）。

## 4. 22 个实例

### 4.1 id / 顶层 / EXPR 导出名

- 22 个 id：120323–121163；连续段 19 个，跨度 841 个 id，缺 819 个。**不要按 id 区间遍历**，用 class index 339 过滤。
- **22/22 TOPO 顶层**，**22/22** 有唯一 EXPR 导出名（全是 `$/GFX/Everything/<name>`）；全库 15,874 条 EXPR 路径都是唯一的；没有 ClassNameForDebug。
- 名字是认对象的最好入口：`Defense_neutre_DEF`、`Defense_defense_DEF`、`Defense_defense_ATK`、`Defense_Maintain`、`Defense_Maintain_EvenNotLaunched`、`Defense_conquete_big`、`Premiere_Defense`、`Derniere_Defense_Tuto_4` …（完整见 4.3）。

### 4.2 三种形态

- **PoolModelList_mode**：12 个 —— #120323, #120336, #120454, #120488, #120594, #120659, #120663, #120676, #120683, #120982, #120983, #120986。12 个；GT1:9 + GT5:2 + GT7:1；列表 1–6 项，全无 PoolType；14 池全部也是 Attack 池。
- **PoolType_mode**：6 个 —— #121123, #121124, #121125, #121134, #121160, #121163。6 个；全 GT1；全部教程/单机（AI Tuto 1/2/4）；值 11×2、12×2、13×2；全无 PoolModelList。
- **bare_Maintain_mode**：4 个 —— #120577, #120630, #120996, #121000。只有 GenerationType：GT8×3（120577 Defense_Maintain、120996 Defense_Maintain_Launched、121000 Defense_Maintain_DEF）；GT4×1（120630 Defense_Maintain_EvenNotLaunched）。

### 4.3 全表（22 行；槽/可达槽/生/策/可达策 = 入边槽位 / 可达槽位 / 不同生成器 / 不同策略 / 可达策略）

| id | EXPR 名 | GT | ProdProperties | 池（PML / PoolType） | NM | LAS | RM | WF | MF |
|---:|---|---:|---|---|---:|---:|---:|---:|---|
| 120323 | `Defense_neutre_DEF` | 1 | 1,4,6,8 | [120565,120566] | 1 | 0.2 | 2 | — | — |
| 120336 | `Defense_defense_DEF` | 5 | 1,4,6,8 | [120565,120566] | 1 | 0.2 | 3 | — | — |
| 120454 | `Defense_neutre_DEF_T_BvD` | 1 | 1,4,6,8 | [120595,120596] | 1 | 0.2 | 2 | — | — |
| 120488 | `Defense_2KW` | 1 | 1,6 | [120623,120624,120625,120626] | 1 | — | 1 | — | — |
| 120577 | `Defense_Maintain` | 8 | — | 裸 GT | — | — | — | — | — |
| 120594 | `Defense_defense_ATK` | 5 | 1,4,6,8 | [120565,120566] | 1 | 0.2 | 6 | — | — |
| 120630 | `Defense_Maintain_EvenNotLaunched` | 4 | — | 裸 GT | — | — | — | — | — |
| 120659 | `Defense_mode_eco` | 7 | 1 | [120565,120566] | 1 | 0.3 | 1 | — | — |
| 120663 | `Defense_conquete_big` | 1 | 2,4,6,8 | [120565,120566] | 1 | 0.4 | 3 | 0.1 | True |
| 120676 | `Defense_Mixte` | 1 | 1,6 | [120586,120587,120588,120589,120590,120667] | 1 | — | 1 | — | — |
| 120683 | `Defense_Marine` | 1 | 1,6 | [120667] | 1 | — | 1 | — | — |
| 120982 | `Defense_neutre` | 1 | 1,6 | [120565,120566] | 1 | — | 1 | — | — |
| 120983 | `Defense_neutre_ATK` | 1 | 1,4,6,8 | [120565,120566] | 1 | 0.1 | 4 | — | — |
| 120986 | `Defense_defense` | 1 | 1,4,8,6 | [120565,120566] | 1 | — | 2 | — | — |
| 120996 | `Defense_Maintain_Launched` | 8 | — | 裸 GT | — | — | — | — | — |
| 121000 | `Defense_Maintain_DEF` | 8 | — | 裸 GT | — | — | — | — | — |
| 121123 | `Premiere_Defense` | 1 | 1,8 | PoolType=11 | 1 | 1 | 1 | — | — |
| 121124 | `Deuxieme_Defense` | 1 | 1,8 | PoolType=12 | 1 | 1 | 1 | — | — |
| 121125 | `Troisieme_Defense` | 1 | 1,8 | PoolType=13 | 1 | 1 | 1 | — | — |
| 121134 | `Defense_neutre_Tuto_2` | 1 | 1,6 | PoolType=11 | 1 | — | 1 | — | — |
| 121160 | `Defense_T55s_OneByPos_Tuto_4` | 1 | 1,4,6 | PoolType=12 | 2 | — | 1 | — | — |
| 121163 | `Derniere_Defense_Tuto_4` | 1 | 1,4,8 | PoolType=13 | 1 | 0.5 | 2 | — | — |

| id | 槽 | 可达槽 | 生成器 | 策略 | 可达策略 | 角色 |
|---:|---:|---:|---:|---:|---:|---|
| 120323 | 7 | 7 | 7 | 7 | 7 | 常规 GT1 守点模板（Defense_neutre_DEF） |
| 120336 | 8 | 8 | 8 | 14 | 14 | 主 Defense 模板（GT5；8 生成器覆盖 14 策略） |
| 120454 | 1 | 1 | 1 | 1 | 1 | BvD 变体（Defense_neutre_DEF_T_BvD） |
| 120488 | 1 | 1 | 1 | 1 | 1 | 2KW（四个 ATK_*_2KW 池） |
| 120577 | 58 | 49 | 58 | 21 | 20 | Defense_Maintain（GT8 裸对象；58 槽/58 生成器/21 策略） |
| 120594 | 18 | 6 | 9 | 6 | 6 | Defense_defense_ATK（GT5；18 槽/9 生成器，3 个不可达生成器里各×4） |
| 120630 | 7 | 4 | 7 | 6 | 6 | Defense_Maintain_EvenNotLaunched（GT4 裸对象） |
| 120659 | 1 | 1 | 1 | 1 | 1 | Defense_mode_eco（GT7；PP [1]） |
| 120663 | 2 | 2 | 2 | 2 | 2 | Defense_conquete_big（唯一 WithdrawalFactor + MaintainForever；唯一 PP [2,4,6,8]） |
| 120676 | 2 | 1 | 2 | 1 | 1 | Defense_Mixte（ATK01–05 + Marine skirmish） |
| 120683 | 3 | 0 | 3 | 1 | 0 | Defense_Marine（3 个生成器引用但可达 0） |
| 120982 | 1 | 1 | 1 | 1 | 1 | Defense_neutre（Neutral AI） |
| 120983 | 0 | 0 | 0 | 0 | 0 | Defense_neutre_ATK（0 入边；LAS 0.1 / RM 4.0） |
| 120986 | 7 | 7 | 4 | 2 | 2 | Defense_defense（Turtle AI/Neutral AI；121108×2、121111×3） |
| 120996 | 0 | 0 | 0 | 0 | 0 | Defense_Maintain_Launched（0 入边） |
| 121000 | 2 | 2 | 2 | 1 | 1 | Defense_Maintain_DEF（GT8；2 槽/2 生成器） |
| 121123 | 2 | 2 | 2 | 1 | 1 | Premiere_Defense（PoolType 11；Tuto 1） |
| 121124 | 1 | 1 | 1 | 1 | 1 | Deuxieme_Defense（PoolType 12；Tuto 1） |
| 121125 | 1 | 1 | 1 | 1 | 1 | Troisieme_Defense（PoolType 13；Tuto 1） |
| 121134 | 1 | 1 | 1 | 1 | 1 | Defense_neutre_Tuto_2（PoolType 11） |
| 121160 | 1 | 1 | 1 | 1 | 1 | Defense_T55s_OneByPos_Tuto_4（PoolType 12；唯一 NumberOfMacro=2） |
| 121163 | 1 | 1 | 1 | 1 | 1 | Derniere_Defense_Tuto_4（PoolType 13） |

### 4.4 池 tuple（5 种；29 条引用 / 14 个池；全部也是 Attack 的池）

| 池 id | 池导出名 | Defense 宏数 | Defense ids | ΣPrice×Nb | 元素数 |
|---|---|---:|---|---|---|
| 120565, 120566 | `PoolModel_defense_blindee`<br>`PoolModel_Defense_Marine` | 8 | 120323, 120336, 120594, 120659, 120663, 120982, 120983, 120986 | 625, 1180 | 6, 7 |
| 120595, 120596 | `PoolModel_defense_blindee_BvD`<br>`PoolModel_Attaque_Marine_BvD` | 1 | 120454 | 625, 1270 | 6, 8 |
| 120623, 120624, 120625, 120626 | `PoolModel_ATK01_2KW`<br>`PoolModel_ATK02_2KW`<br>`PoolModel_ATK03_2KW`<br>`PoolModel_ATK04_2KW` | 1 | 120488 | 1050, 720, 1095, 420 | 11, 8, 9, 6 |
| 120586, 120587, 120588, 120589, 120590, 120667 | `PoolModel_ATK01`<br>`PoolModel_ATK02`<br>`PoolModel_ATK03`<br>`PoolModel_ATK04`<br>`PoolModel_ATK05`<br>`PoolModel_Attaque_Marine_Skirmish00` | 1 | 120676 | 680, 635, 800, 420, 875, 1385 | 8, 5, 7, 6, 8, 7 |
| 120667 | `PoolModel_Attaque_Marine_Skirmish00` | 1 | 120683 | 1385 | 7 |

Defense 的 14 个池全部也是 Attack 的池（14/14 是 Attack 26 池集合的子集），无 Defense 独占池。池名/隶属：120565 defense_blindee（6 元素/625）、120566 Defense_Marine（7/1180，PoolType=2）、120595 defense_blindee_BvD（6/625）、120596 Attaque_Marine_BvD（8/1270，PoolType=2）、120623–120626 ATK01–04_2KW（11/8/9/6；1050/720/1095/420）、120586–120590 ATK01–05（8/5/7/6/8；680/635/800/420/875）、120667 Attaque_Marine_Skirmish00（7/1385，PoolType=2）。

名为 Defense 的池 wrapper：PoolModelList_Defense #125968 → [120565,120566]；PoolModelList_Defense_BvD #126000 → [120595,120596]；PoolModelList_Defense_2KW #125989 → [121232,121239]（两个池 macro_ref_count=0、无任何宏引用——孤儿）。Defense_2KW #120488 实际用的是 [120623..120626] 四个 ATK_*_2KW 池，而不是 #125989。

### 4.5 共享与可达

- 入边只有 `TSequenceGeneratorDescriptor_Wargame.GeneratorList`：**125** 槽 / **84** 生成器 / **20** 对象 / **113** 去重对。
- **槽位分布**：每生成器 1 槽:55、2 槽:24、3 槽:1、4 槽:1、5 槽:3。Defense 出现在 GeneratorList 首位 **48**/125、末位 **8**/125。
- **重复**：121079、121086、121093 各为 [120577, 120594, 120594, 120594, 120594]（这 3 个生成器不在任何策略图）；121108 含 120986×2、121111 含 120986×3（可达，策略 121121 Turtle AI）。
- **前驱类**：Capture 27、Defense 15、AirStrike 10、Supply 9、Attack 7、Deploy 5、Wait 4；**后继类**：Capture 38、Attack 25、Supply 19、AirStrike 15、Defense 15、Wait 5。
- **重共享对象**：120577 58 槽/58 生成器/21 策略（20 可达，49 可达槽）；120594 18 槽/9 生成器/6 策略（6 可达槽）；120336 8 槽/8 生成器/**14** 策略（8/8 生成器可达）；120323 7/7/7；120630 7/7/6（4 可达槽）；120986 7 槽/4 生成器/2 策略。
- **共享生成器**：120335 被 **11** 个策略共用（含 120577 + 120336），120333 被 3 个策略共用（含 120577）。
- **策略**：29/41 含 Defense，名称直方图：AI Defense Progressive 9、AI Attack 5、AI Defense Ultime 3、AI alamo 3、未命名 3、Turtle AI / AI Tuto 1 / AI Tuto 2 / AI Tuto 3 / AI Defense / Neutral AI 各 1。12 个不含 Defense：119926、119929、119934、119939、119941、119943、119944、119945、120254、121070、121101、121185。
- **可达**：84 个含 Defense 的生成器，77 在策略图、72 门控可达；125 槽中 97 可达；19/22 对象有可达槽。7 个不在策略图：121079、121086、121093、121280、121281、121282、121305；12 个门控不可达：120381、120421、120547、120549、120561、121079、121086、121093、121280、121281、121282、121305。
- **闲置/不可达**：120983 Defense_neutre_ATK、120996 Defense_Maintain_Launched 是 0 入边；120683 Defense_Marine 有 3 个生成器引用（120561、121281、121282）但可达 0；120676 Defense_Mixte 只有 1 个可达槽（120548；121305 不在策略图）。

### 4.6 典型样本

| 角色 | id | EXPR | 为什么 |
|---|---:|---|---|
| 主 Defense 模板（GT5，覆盖策略最多） | 120336 | `Defense_defense_DEF` | GT5、PP [1,4,6,8]、LAS 0.2、RM 3.0、PML [120565,120566]；8 槽 / 8 生成器 / 14 策略（全可达，8/8 生成器可达）。生成器 120335 被 11 个策略共用，序列里同时有 120577（GT8）和 120336。 |
| 常规 GT1 守点模板 | 120323 | `Defense_neutre_DEF` | GT1、PP [1,4,6,8]、LAS 0.2、RM 2.0、PML [120565,120566]；7 槽 / 7 生成器 / 7 策略（全可达）。 |
| GT5 的 ATK 变体（3 个不可达生成器里各重复 4 次） | 120594 | `Defense_defense_ATK` | GT5、PP [1,4,6,8]、LAS 0.2、RM 6.0（Defense 最大）；18 槽但仅 9 生成器：120361/120369/120401/120409/120441/120506 各 1，121079/121086/121093 各 4（后三者不在策略图）→ 可达 6 槽 / 6 策略。 |
| 最重共享的 Maintain 裸对象 | 120577 | `Defense_Maintain` | GT8 仅此字段（没有 PP/PML/NM/LAS/RM）；58 槽 / 58 生成器 / 21 策略（20 可达；49 个可达槽）。 |
| GT4 Maintain 裸对象 | 120630 | `Defense_Maintain_EvenNotLaunched` | GT4 仅此字段；7 槽 / 7 生成器 / 6 策略（4 个可达槽：120492/120495/120546/120560）。 |
| 唯一 WithdrawalFactor + MaintainForever | 120663 | `Defense_conquete_big` | GT1、PP [2,4,6,8]（Defense 唯一含 2）、LAS 0.4、RM 3.0、WF 0.1、MF True、PML [120565,120566]；2 槽 / 2 生成器（120532→119951、121055→121068）/ 2 策略（均可达、均未命名）。 |
| 唯一 PP [1] + GT7 生态模式 | 120659 | `Defense_mode_eco` | GT7、PP [1]、LAS 0.3、RM 1.0、NM 1、PML [120565,120566]；1 槽（生成器 120517）/ 策略 119950 AI Defense Progressive。 |
| PoolType 教程群（AI Tuto 1） | 121123 | `Premiere_Defense` | GT1、PP [1,8]、LAS 1.0、RM 1.0、NM 1、PoolType 11；2 槽 / 2 生成器（121126 [Capture, Defense]、121127 与 121124/121125 同组）/ 1 策略 121130 AI Tuto 1。121124 PT12、121125 PT13 同组。 |
| 2KW 池组合 | 120488 | `Defense_2KW` | GT1、PP [1,6]、RM 1.0、NM 1、PML [120623,120624,120625,120626]（ATK01–04_2KW）；1 槽（生成器 120103）/ 策略 119946 AI Attack。 |
| Neutral AI 的防御 | 120982 | `Defense_neutre` | GT1、PP [1,6]、RM 1.0、PML [120565,120566]；1 槽（生成器 121039）/ 策略 121053 Neutral AI。 |
| Turtle AI 的防御（重复槽） | 120986 | `Defense_defense` | GT1、PP [1,4,8,6]、RM 2.0、PML [120565,120566]；7 槽 / 4 生成器 / 2 策略（121053 Neutral AI、121121 Turtle AI）；121108 里 ×2、121111 里 ×3。 |
| 0 入边闲置对象（ATK 变体） | 120983 | `Defense_neutre_ATK` | GT1、PP [1,4,6,8]、LAS 0.1、RM 4.0、PML [120565,120566]；0 槽 / 0 策略（唯一被池记了 macro_ref 但 in_generator=false 的 Defense）。 |
| 唯一 NumberOfMacro=2 的教程对象 | 121160 | `Defense_T55s_OneByPos_Tuto_4` | GT1、PP [1,4,6]、RM 1.0、NM 2、PoolType 12；1 槽（生成器 121166）/ 策略 121169。 |
| 可达 0 的「Marine」对象 | 120683 | `Defense_Marine` | GT1、PP [1,6]、RM 1.0、PML [120667]；3 槽 / 3 生成器（120561、121281、121282）/ 仅 1 个策略编号 119954，但 3 个生成器全部门控不可达 → 可达槽 0。 |

### 4.7 完整属性签名

22 个对象 → **20** 种完整 (props) 签名；完全重复的只有 1 组 3 个：[120577, 120996, 121000]（都只有 `{"GenerationType":8}`）。其余 19 个对象各 1 种。

- [120577, 120996, 121000] ×3：`{"GenerationType": 8}`
- [120323] ×1：`{"GenerationType": 1, "LaunchASAP_RatioMin": 0.20000000298023224, "NumberOfMacro": 1, "PoolModelList": [120565, 120566], "ProdProperties": [1, 4, 6, 8], "RatioMax": 2.0}`
- [120336] ×1：`{"GenerationType": 5, "LaunchASAP_RatioMin": 0.20000000298023224, "NumberOfMacro": 1, "PoolModelList": [120565, 120566], "ProdProperties": [1, 4, 6, 8], "RatioMax": 3.0}`
- [120454] ×1：`{"GenerationType": 1, "LaunchASAP_RatioMin": 0.20000000298023224, "NumberOfMacro": 1, "PoolModelList": [120595, 120596], "ProdProperties": [1, 4, 6, 8], "RatioMax": 2.0}`
- [120488] ×1：`{"GenerationType": 1, "NumberOfMacro": 1, "PoolModelList": [120623, 120624, 120625, 120626], "ProdProperties": [1, 6], "RatioMax": 1.0}`
- [120594] ×1：`{"GenerationType": 5, "LaunchASAP_RatioMin": 0.20000000298023224, "NumberOfMacro": 1, "PoolModelList": [120565, 120566], "ProdProperties": [1, 4, 6, 8], "RatioMax": 6.0}`
- [120630] ×1：`{"GenerationType": 4}`
- [120659] ×1：`{"GenerationType": 7, "LaunchASAP_RatioMin": 0.30000001192092896, "NumberOfMacro": 1, "PoolModelList": [120565, 120566], "ProdProperties": [1], "RatioMax": 1.0}`
- [120663] ×1：`{"GenerationType": 1, "LaunchASAP_RatioMin": 0.4000000059604645, "MaintainForever": true, "NumberOfMacro": 1, "PoolModelList": [120565, 120566], "ProdProperties": [2, 4, 6, 8], "RatioMax": 3.0, "WithdrawalFactor": 0.10000000149011612}`
- [120676] ×1：`{"GenerationType": 1, "NumberOfMacro": 1, "PoolModelList": [120586, 120587, 120588, 120589, 120590, 120667], "ProdProperties": [1, 6], "RatioMax": 1.0}`
- [120683] ×1：`{"GenerationType": 1, "NumberOfMacro": 1, "PoolModelList": [120667], "ProdProperties": [1, 6], "RatioMax": 1.0}`
- [120982] ×1：`{"GenerationType": 1, "NumberOfMacro": 1, "PoolModelList": [120565, 120566], "ProdProperties": [1, 6], "RatioMax": 1.0}`
- [120983] ×1：`{"GenerationType": 1, "LaunchASAP_RatioMin": 0.10000000149011612, "NumberOfMacro": 1, "PoolModelList": [120565, 120566], "ProdProperties": [1, 4, 6, 8], "RatioMax": 4.0}`
- [120986] ×1：`{"GenerationType": 1, "NumberOfMacro": 1, "PoolModelList": [120565, 120566], "ProdProperties": [1, 4, 8, 6], "RatioMax": 2.0}`
- [121123] ×1：`{"GenerationType": 1, "LaunchASAP_RatioMin": 1.0, "NumberOfMacro": 1, "PoolType": 11, "ProdProperties": [1, 8], "RatioMax": 1.0}`
- [121124] ×1：`{"GenerationType": 1, "LaunchASAP_RatioMin": 1.0, "NumberOfMacro": 1, "PoolType": 12, "ProdProperties": [1, 8], "RatioMax": 1.0}`
- [121125] ×1：`{"GenerationType": 1, "LaunchASAP_RatioMin": 1.0, "NumberOfMacro": 1, "PoolType": 13, "ProdProperties": [1, 8], "RatioMax": 1.0}`
- [121134] ×1：`{"GenerationType": 1, "NumberOfMacro": 1, "PoolType": 11, "ProdProperties": [1, 6], "RatioMax": 1.0}`
- [121160] ×1：`{"GenerationType": 1, "NumberOfMacro": 2, "PoolType": 12, "ProdProperties": [1, 4, 6], "RatioMax": 1.0}`
- [121163] ×1：`{"GenerationType": 1, "LaunchASAP_RatioMin": 0.5, "NumberOfMacro": 1, "PoolType": 13, "ProdProperties": [1, 4, 8], "RatioMax": 2.0}`

## 5. 与 Capture / Attack / Wait 等 9 个兄弟类的共性与差异

| 类 | 对象 | 声明属性数 | 槽位 | 被用对象 | 生成器 | PoolModelList | PoolType | GenerationType | 备注 |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| TMacroActionDescriptor_Capture | 50 | 10 | 266 | 42 | 150 | 33 obj / 55 refs | 31–34（14 obj：31×5,32×4,33×4,34×1） | 1:31,7:9,2:7,8:2,4:1 | 最大类；独有 CaptureType/CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CommandUnitStayStill；与 Defense 共享 Gen/PP/PML/NM/PoolType（5 个） |
| TMacroActionDescriptor_Attack | 43 | 10 | 160 | 35 | 92 | 29 obj / 107 refs | 11–13（12 obj：11×4,12×5,13×3） | 1:37,7:3,8:1,4:1,6:1 | Defense 的超集：10 个字段里与 Defense 共享 9 个（Defense 全部字段），只多 TargetSelection(+0x48)；LAS 35、RM 40、WF 15、MF 2；GT 的 6 只在 Attack |
| TMacroActionDescriptor_Deploy | 13 | 5 | 33 | 10 | 33 | 10 obj / 15 refs | 1（3 obj） | 7:13 | 全部 GT7、PP 全 [1]；与 Defense 共享 Gen/PP/PML/NM/PoolType（5）；共用池 120565/120566/120595/120596 |
| TMacroActionDescriptor_Supply | 10 | 6 | 132 | 6 | 113 | 6 obj / 12 refs | 61（2 obj） | 1:8,4:2 | MaintainForever 6；PP [2,6]；与 Defense 共享 Gen/PP/PML/NM/PoolType/MaintainForever（6） |
| TMacroActionDescriptor_Defense | 22 | 9 | 125 | 20 | 84 | 12 obj / 29 refs | 11–13（6 obj：11×2,12×2,13×2） | 1:15,8:3,5:2,4:1,7:1 | 本档；无独有字段，唯一独占值是 GenerationType=5；LAS 11、RM 18、WF 1、MF 1；TS 无 |
| TMacroActionDescriptor_AirStrike | 19 | 6 | 246 | 19 | 112 | 14 obj / 20 refs | 81–82（2 obj） | 1:15,8:2,7:1,4:1 | 有 TargetSelection(16)、PP 全 [1](16)；与 Defense 共享 Gen/PP/PML/NM/PoolType（5）；槽位第二多（246） |
| TMacroActionDescriptor_Reco | 4 | 7 | 8 | 4 | 8 | 3 obj / 5 refs | — | 9:3,4:1 | MaintainForever 3、MaintainDescriptor 3、MaxNumberOfReco 10×3；GT9 专属；与 Defense 共享 Gen/PP/PML/NM/MaintainForever（5） |
| TMacroActionDescriptor_Wait | 17 | 2 | 70 | 13 | 50 | 0 | — | 7:15,1:2 | 只有 GenerationType + Duration；与 Defense 只共享 GenerationType（1） |
| TMacroActionDescriptor_Test | 14 | 4 | 14 | 14 | 1 | 0 | — | 3:14 | 全部 GT3；PP [1,7]；TestType 1–14；TargetSelection 全 2；无 EXPR 名；与 Defense 共享 Gen/PP（2） |
| TMacroActionDescriptor_Harass | 1 | 4 | 0 | 0 | 0 | 1 obj / 6 refs | — | 1:1 | 唯一对象 #120995，0 次 GeneratorList 引用；与 Defense 共享 Gen/PP/PML/NM（4） |

- **与 Attack 的关系**：Defense 的 9 个字段全部是 Attack 的字段（Attack 多一个 `TargetSelection`）；两者都用 `LaunchASAP_RatioMin`/`RatioMax`/`WithdrawalFactor`（全库只有这两类有），都以 PoolModelList→TPoolModel 选兵，且 Defense 的 14 个池全部是 Attack 池。
- **与 Capture/Wait 的差异**：Capture 有大套占区门槛字段（CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CaptureType/CommandUnitStayStill）而无 LAS/RM/WF/TS/MF；Wait 只有 GenerationType+Duration（17 个、70 槽），完全是另一套。Defense 没有自己的独占字段，只有独占枚举值 GT=5。
- **同名字段的共享范围**：`GenerationType` 全部 10 类（193/193）；`ProdProperties` 9 类（除 Wait，161）；`PoolModelList` 8 类（108）；`PoolType` 6 类（39）；`NumberOfMacro` 8 类（139）；`LaunchASAP_RatioMin` 46（Attack 35 + Defense 11）、`RatioMax` 58（40+18）、`WithdrawalFactor` 16（15+1）、`MaintainForever` 12（Attack 2 + Defense 1 + Supply 6 + Reco 3）、`TargetSelection` 71（Attack 41 + AirStrike 16 + Test 14，Defense 没有）。

## 6. 怎么用 / 怎么改

① 定位：按 class index 339 或类名 TMacroActionDescriptor_Defense 过滤；22 个 id 120323–121163（19 段连续、跨度内缺 819 个 id，不要按 id 邻接遍历）。没有 ClassNameForDebug/_ShortDatabaseName/普通字符串，认对象用唯一 EXPR 导出名 $/GFX/Everything/<name>（22/22，如 120336→Defense_defense_DEF、120577→Defense_Maintain、120663→Defense_conquete_big、121123→Premiere_Defense）。它不是单位模块，不在 /unit 的 T-34 闭包（295 对象）里，data/editor/project.json 也 0 命中；只能在表编辑器或 NDF 脚本里改。

② 先选形态/模板：PoolModelList 模式 12 个——常规首选 120336 Defense_defense_DEF（GT5、8 槽/8 生成器/14 策略）、120323 Defense_neutre_DEF（GT1、7/7/7）、120594 Defense_defense_ATK（GT5、18 槽/9 生成器/6 策略，其中 3 个生成器各重复 4 次）、120986 Defense_defense（7 槽/4 生成器/2 策略）、120663 Defense_conquete_big（唯一 WF+MF+PP[2,4,6,8]）、120676 Defense_Mixte、120454 BvD、120488 2KW、120683 Marine（可达 0）、120659 mode_eco、120982 neutre；PoolType 模式 6 个（全是教程：121123–121125、121134、121160、121163）；裸 Maintain 模式 4 个（GT8×3：120577/120996/121000；GT4×1：120630）。把 donor 的整份字段集抄走，不要跨形态拼。

③ 先隔离再改：宏与生成器都高度共享。最重：120577 Defense_Maintain（58 槽/58 生成器/21 策略，20 可达）、120594（18/9/6）、120336（8/8/14，且其生成器 120335 被 11 个策略共用，里同时有 120577）、120323（7/7/7）、120630（7/7/6）、120986（7/4/2）。要改字段，先克隆宏，再把目标 generator 的 GeneratorList 那一项换成新宏；若该 generator 被多个策略共用（120335 被 11 个策略、120333 被 3 个），还要继续克隆 generator 或策略/transition（见 TSequenceGenerator 深档）。

④ 改池：PoolModelList 是内联引用列表（target class index 必须 346 = TPoolModel）。Defense 29 条引用→14 个池→5 种 tuple；14 个池全部也在 Attack 的池集合里（无 Defense 独占池）。最重 [120565,120566]（8 个 Defense 对象，且两池各被 11 个宏引用：Attack 120313/121107、Deploy 120314、8 个 Defense）；120586–120590 各 15 个宏（13 个 Attack + Defense 120676 + Harass 120995）；120667 5 个（含 Defense 120676/120683）；120595/120596 各 5；120623–120626 各 3。要改池内容先克隆 TPoolModel，要改槽位（TypePriority/Price/Nb/Required/FixedNb/TransportTypePriority）还必须克隆 TPoolElement（335 个各恰 1 父、非 top-level）。

⑤ 数值照原版档位抄：GenerationType 1:15、8:3、5:2、4:1、7:1；ProdProperties 常规 [1,4,6,8]（5）或 [1,6]（5），教程 [1,8]×3；NumberOfMacro 17/18=1（唯一 2 是 121160）；LaunchASAP_RatioMin 0.2×4、1.0×3，其余 0.1–0.5 各一；RatioMax 1.0×10、2.0×4、3.0×2，120983 的 4.0 和 120594 的 6.0 各 1；WithdrawalFactor 只有 120663=0.1；MaintainForever 只有 120663=True；PoolType 11/12/13 各 2（教程）。Float32 的 0.2 显示为 0.20000000298023224，写 0.2 即可。

⑥ 不要混模式：PoolType（6 个）与 PoolModelList（12 个）在原版严格互斥；4 个裸对象不是漏填。PoolType 是另一套取池（教程预设），普通遭遇战 AI 不要写；也不要把 TPoolModel.PoolType=2 当宏 PoolType。GT 4/8 的裸对象只写 GenerationType，不要给它们补池/数字；普通 Defense 也不要随手把 GT 改成 4/8/5/7。

⑦ 知可达性：84 个含 Defense 的生成器，77 个在策略图、72 个门控可达；97/125 槽位可达。7 个不在任何策略图（121079、121086、121093、121280、121281、121282、121305）；12 个门控不可达（再加 120381、120421、120547、120549、120561）。2 个对象 0 入边（120983、120996）；120683 Defense_Marine 有 3 个生成器引用但全部不可达。120594 的 18 槽只有 6 个可达（121079/121086/121093 里各 4 次重复）。改这些看不到效果。

⑧ 不要混名字：按 class 339 认。类名带 Defense 不等于本类：121107 Defend_Sur_toute_la_ligne 是 Attack；120585 Attaque_attaque_DEF、120987 Attaque_defense、120988 Attaque_defense_DEF、120989 Attaque_defense_ATK、121136 Attaque_defense_Tuto_2 等也是 Attack。策略 121101「AI Defense」没有 Defense 描述符（只用 Capture+Attack）。本类无 TargetSelection——不要照抄 Attack 的字段集（Defense 9 字段 = Attack 10 字段去掉 TargetSelection）。

⑨ 验证：改完在固定地图/种子/难度下 AI 对 AI ≥3 局，看防御点选择、采购兵种与数量、集结/出发时间、撤离；测试规格见 tests 的 TDEF-T1..T12 与 TPoolModel 深档 TPM-T7/T8。克隆出的新 Defense 是否能拿到 EXPR 名、缺 EXPR 名是否影响加载都未测。

## 7. 坑（pitfalls）

1. 先克隆再改：Defense 对象共享极重——120577 Defense_Maintain 58 槽/58 生成器/21 策略（20 可达），120594 18 槽/9 生成器，120336 8 生成器覆盖 14 策略，120323 7/7/7，120630 7/7/6，120986 7 槽/4 生成器。直接改原对象会波及大量策略。
2. 生成器也共享：120335 同时含 120577+120336，被 11 个策略共用；120333 被 3 个策略共用。要在单个策略里做实验，得连 generator（以及被共享的策略/transition）一起克隆（见 TSequenceGeneratorDescriptor_Wargame 深档）。
3. 池共享：Defense 的 14 个池全部也在 Attack 的池集合里。120565/120566 各被 11 个宏引用（Attack 120313/121107、Deploy 120314、8 个 Defense）；120586–120590 各 15（Attack+Defense+Harass）；120595/120596 各 5；120623–120626 各 3；120667 5。改池内容先克隆 TPoolModel；改槽位还要克隆 TPoolElement（335 个，每个恰 1 父、非 top-level）。
4. PoolModelList（12 个）与 PoolType（6 个）在原版严格互斥；另有 4 个两者都无、只有 GenerationType 的裸对象（120577/120630/120996/121000）。不要跨形态拼字段；裸对象不是漏填。
5. 不要照抄 Attack 的 TargetSelection：Defense 没有这个字段（EXE：Defense 工厂 0x1067150 只分配 0x48 并调基类 ctor，无额外字段；Attack 工厂 0x1067030 分配 0x4c 并写 +0x48）。Defense 的 9 字段 = Attack 10 字段去掉 TargetSelection。
6. GenerationType=5 只属于 Defense（120336/120594），不要抄去 Attack；4/8 与 *_Maintain* 名字对应；7 在 Defense 只有 120659 Defense_mode_eco。不要写 Defense 从未出现的 0/2/3/6/9。
7. NumberOfMacro=2 只有 121160 Defense_T55s_OneByPos_Tuto_4（教程 Tuto 4）；其他 17 个有值都是 1，4 个裸对象缺省。不要靠改它制造多份。
8. WithdrawalFactor 与 MaintainForever 只有 120663 Defense_conquete_big 有（0.1 / True），且它是唯一 PP [2,4,6,8] 的 Defense；想改这些参数从它克隆。
9. 缺省默认值都未知：Float/Int/Bool 省略时的引擎默认（可能 0/False）未证；LAS/RM 的对照先做 TDEF-T1/T2。不要把「省略」当 0。
10. 教程对象别混入普通遭遇战：PoolType 11–13 的 6 个（121123–121125、121134、121160、121163）全是 AI Tuto 1/2/4；普通遭遇战 AI 用 PoolModelList。不要写 TPoolModel.PoolType=2 到宏里。
11. 「Defense 专属池」不存在：14 个 Defense 池全是 Attack 的池。名字带 defense_blindee 的 120565 也和 120566（PoolType=2 的 Marine 池）成对用；同名 wrapper #125989（PoolModelList_Defense_2KW）是指向两个 0 引用池的孤儿，别被名字骗。
12. 不可达/闲置：120983、120996 是 0 入边；120683 有 3 个生成器引用但可达 0；7 个生成器不在策略图、12 个门控不可达。改这些对象看不到效果（除非把它们放进可达生成器）。
13. 120594 的 18 个槽只有 6 个可达（另 12 个是 121079/121086/121093 里各 ×4 的重复）；120986 的 7 槽全部可达但来自 4 个生成器（121108 ×2、121111 ×3）。按 n_in 判断影响面会错。
14. 名字陷阱：按 class index 339 认，不按名字。121107 Defend_Sur_toute_la_ligne 是 Attack；120585 Attaque_attaque_DEF、120987 Attaque_defense、120988 Attaque_defense_DEF、120989 Attaque_defense_ATK、121136 Attaque_defense_Tuto_2 等也是 Attack；策略 121101「AI Defense」没有 Defense 描述符。
15. 不是单位模块：没有 ControllerName/InitStage/Selection/Default/_ShortDatabaseName/字符串；T-34 #19914 的 ObjectReference 闭包（295 对象）0 命中；data/editor/project.json 0 命中。只能从表编辑器/TIAGeneralStrategy→TSequenceGenerator 进入。
16. 对象名/定位：22/22 top-level、22/22 有唯一 EXPR 导出路径 $/GFX/Everything/<name>、0 个 ClassNameForDebug；搜索要带前缀或用 id。EXPR 名是路径，不是普通字符串字段。
17. 改完后是否还需要为克隆对象保留 EXPORT/EXPR 名、没有 EXPR 是否影响加载——未测。
18. Float32 原值 0.2/0.3/0.4/0.1 被解析成 0.20000000298023224 等；写 0.2 即可，按 0–1 写，不要写 20（百分比）。
19. 保持 LaunchASAP_RatioMin ≤ RatioMax：原版 11 个有 LAS 的对象 11/11 成立（如 120336 0.2/3.0；120594 0.2/6.0；120663 0.4/3.0）。反序会怎样未测。
20. 120577/120630/120996/121000 是只有 GenerationType 的「维持」占位：在生成器序列里与产兵型 Defense 并列（如 120335 里 120577 在前、120336 在后）。不要给它们补池；要理解它们与产兵型的分工先做 TDEF-T5。
21. 「Defense_Maintain」被 58 个生成器引用并不代表 58 个策略：去重后只有 21 个策略（20 个可达）。同理 120336 只被 8 个生成器引用却覆盖 14 个策略（生成器共享）。
22. 两个 Defense 对象引用同一防御点时可能被调试串判为无效（“Pas de point de defense ou deja defendus par une autre mission”）；这类互斥/共享判定属于运行时，静态数据无法确认。

## 8. 证据（evidence）

- 数据 fingerprint（2026-12-21 只读重算）：data/ndf/everything.ndfbin 1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR oid（路径 15,874 条且唯一）。
- 类：TMacroActionDescriptor_Defense class index 339；22 个对象；声明属性 9 个（prop ids 1860 GenerationType、1861 ProdProperties、1862 PoolModelList、1863 LaunchASAP_RatioMin、1864 RatioMax、1865 NumberOfMacro、1900 WithdrawalFactor、1901 MaintainForever、1915 PoolType）。22 个对象实际用到的属性名与声明集合完全相等（无未声明、无声明未用）。
- id：22 个从 120323 到 121163；19 段连续；跨度内缺 819 个 id（中间是别类对象）；22/22 TOPO top-level；22/22 有唯一 EXPR 导出名（全部 $/GFX/Everything/<name>）；0 个 ClassNameForDebug/_ShortDatabaseName；0 个字符串属性。
- 入边：全库 125 条 ObjectReference 指向这 22 个对象，全部来自 TSequenceGeneratorDescriptor_Wargame.GeneratorList（125/125）；84 个不同生成器 / 152（55.3%）；20 个不同 Defense 对象（22−2 个 0 入边）；113 个去重 (generator, Defense) 对、12 个重复槽；5 个生成器里同一 Defense 重复：121079/121086/121093 各 120594×4，121108 的 120986×2，121111 的 120986×3。无其它类/属性入边。
- 每生成器槽数分布：1:55、2:24、3:1、4:1、5:3（84 个生成器）；每生成器去重 Defense 数：1:56、2:27、3:1。Defense 出现在 GeneratorList 首位 48/125（38.4%）、末位 8/125；位置直方图见 generator_usage.slot_position_hist；前驱类 Capture 27、Defense 15、AirStrike 10、Supply 9、Attack 7、Deploy 5、Wait 4；后继类 Capture 38、Attack 25、Supply 19、AirStrike 15、Defense 15、Wait 5。
- 策略：41 个 TIAGeneralStrategy 里 29 个至少含 1 个 Defense（全部 29 个在 Origine 门控假设下可达）；名字分布：AI Defense Progressive 9、AI Attack 5、AI Defense Ultime 3、AI alamo 3、未命名 3、Turtle AI / AI Tuto 1 / AI Tuto 2 / AI Tuto 3 / AI Defense / Neutral AI 各 1。12 个不含 Defense 的策略：119926、119929、119934、119939、119941、119943、119944、119945、120254、121070、121101、121185；其中 121101 明明叫「AI Defense」，却只由 121102 [Capture]+121106 [Attack] 组成。
- 可达（按 TSequenceGeneratorDescriptor_Wargame 深档的门控假设）：84 个含 Defense 的生成器里 77 个在策略图、72 个门控可达；125 槽里 97 个可达；19/22 个对象有可达槽位（120683、120983、120996 没有）。7 个生成器不在策略图：121079、121086、121093、121280、121281、121282、121305；12 个门控不可达：120381、120421、120547、120549、120561、121079、121086、121093、121280、121281、121282、121305。
- 出边：PoolModelList→TPoolModel 29 条（target class index 全 346），12 个对象、14 个不同池、5 种 tuple（[120565,120566]×8、[120595,120596]×1、[120623..120626]×1、[120586..120590,120667]×1、[120667]×1）；列表长度 2×9、1×1、4×1、6×1。无其它出边；无对 TPoolElement 的直接引用。
- 池：14 个 Defense 池全部也是 Attack 的 26 池集合成员（无 Defense 独占池）。120565/120566 各被 11 个宏引用（Attack 120313/121107、Deploy 120314、8 个 Defense：120323/120336/120594/120659/120663/120982/120983/120986）；120586–120590 各 15（13 个 Attack + 120676 + Harass 120995）；120595/120596 各 5；120623–120626 各 3；120667 5（120539/120554/121273/120676/120683）。
- 池 wrapper：PoolModelList_Defense #125968 → [120565,120566]；PoolModelList_Defense_BvD #126000 → [120595,120596]；PoolModelList_Defense_2KW #125989 → [121232,121239]，后两池 macro_ref_count=0（孤儿；120488 Defense_2KW 实际用 120623–120626）。
- GenerationType 分布：1:15、8:3、5:2、4:1、7:1；22/22 有值。GT5 只在 Defense（120336 Defense_defense_DEF、120594 Defense_defense_ATK）；GT8 三个裸对象（120577/120996/121000）；GT4 120630 Defense_Maintain_EvenNotLaunched；GT7 120659 Defense_mode_eco。4/8 与 *_Maintain* 名字对应。跨类对照：GT2 只在 Capture，3 只在 Test，6 只在 Attack，9 只在 Reco。
- 形态：PoolModelList 模式 12 个（GT1:9、GT5:2、GT7:1）；PoolType 模式 6 个（全教程、全 GT1；11×2/12×2/13×2）；裸 Maintain 模式 4 个（GT8×3、GT4×1）。PoolModelList 与 PoolType 严格互斥（0 个同时有）。
- 字段分布：ProdProperties [1,4,6,8]×5（加上 120986 的 [1,4,8,6] 变体共 6）、[1,6]×5、[1,8]×3、[1,4,6]×1、[1,4,8]×1、[1]×1、[2,4,6,8]×1，缺省 4；LAS 0.2×4/1.0×3/0.1×1/0.3×1/0.4×1/0.5×1，缺省 11；RM 1.0×10/2.0×4/3.0×2/4.0×1/6.0×1，缺省 4；WithdrawalFactor 0.1×1（120663），缺省 21；NumberOfMacro 1×17/2×1（121160），缺省 4；MaintainForever True×1（120663），缺省 21；PoolType 11×2/12×2/13×2，缺省 16。
- 完整属性签名 20 种（22 个对象）：3 个 GT8 裸对象完全同签名（120577、120996、121000）；其余 19 个对象签名各不相同。
- 重共享：slots 分布 {58:1（120577）, 18:1（120594）, 8:1（120336）, 7:3（120323/120630/120986）, 3:1（120683）, 2:4（120663/120676/121000/121123）, 1:9, 0:2}。生成器 120335 被 11 个策略共用（内含 120577+120336）；120333 被 3 个策略共用。120336 只被 8 个生成器引用，却覆盖 14 个策略；120577 58 生成器仅覆盖 21 策略（去重后）。
- T-34 闭包：从 Unit_T34_85M #19914（TUniteAuSolDescriptor）沿 ObjectReference 递归 295 个对象；TMacroActionDescriptor_* = 0、TSequenceGeneratorDescriptor = 0、TIAGeneralStrategy = 0、TPoolModel = 0；只含 1 个 TIAStratModuleDescriptor #34723。data/editor/project.json（92,988 字符）grep Defense/TMacro/TSequenceGenerator = 0 命中。
- EXE（只读，未启动）：30,103,040 B；SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE。RTTI 中有 TMacroActionDescriptor_Defense（行 12032）、TMacroAction_Defense（12033）、TTreeGenerator_Defense（12034）、TTreeGenerator_DefendPosition（12067）、TActionIA_DefendPosition（11729）、TActionIA_MultipleDefense（11745）、TActionIA_MultipleDispatchUnitListOnDefense（11749）、TCostComputerForDefense（11701）。
- EXE 注册：Defense 工厂 0x1067150 分配 0x48 字节、call 0x1023b20 基类 ctor、写 vftable 0x19f497c，无额外字段；Attack 工厂 0x1067030 分配 0x4c 并写 +0x48（TargetSelection）。基类字段注册 0x10742b0 有 10 个字段（+0x0c…+0x45，含 MaintainDescriptor）；Defense 的 NDF 声明 9 个是去掉 MaintainDescriptor。
- EXE 调试串：Defense 类名在 VA 0x19f4a4c；0x19f4a6c「Pas de point de defense ou deja defendus par une autre mission」（xref 0x106c306）、0x19f4aac「B_FL_IADEF」（3 个 xref）、0x19f4ab8「Invalide par le sharing」（2 个 xref）紧邻其后；基类生产失败串 0x19f5260/0x19f52c0/0x19f5310 等说明任务从牌组生产单位且可能因牌组空/单位耗尽失败。
- 社区：SD44 官方 Modding Manual AI 节说 “Most MacroActions control unit groups with specific objectives (attack, defend, etc.)” 与 “The required units for each action are described in TPoolModel objects”；Steam「Adjusted Battle AI」解释 LaunchASAP_RatioMin 是「集结到 % 后再 launch mission」。两者均经 web_search 摘要读到（PDF 直取 404 / Steam fetch 超时）。
- Toolkit units.md/decks.md/index.md 与 rd_mod DATA_MODEL.md 无任何 TMacroActionDescriptor/Defense 字段条目（grep 0 命中）。

## 9. 来源（sources）

- docs/modules/DEEP_PLAN.md §2（深度档案字段标准）
- docs/UNIT_SCHEMA.md:370（TMacroActionDescriptor_Defense 22 对象 / 9 字段 / 字段列表）
- docs/modules/00-overview.md、docs/modules/05-identity-logic.md（浅层总览；grep TMacroActionDescriptor/Defense 无本类条目，仅 05 的 TIAStratModuleDescriptor 一行）
- data/reports/schema_reference.json → TMacroActionDescriptor_Defense（objects 22；9 props 的 used/fill/samples）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65…dc2c8；只读 core/ndf.py 全量解析）
- docs/modules/deep/TMacroActionDescriptor_Attack.json + .md（兄弟类：10 props、43 obj、共享字段/GT 对照）
- docs/modules/deep/TMacroActionDescriptor_Capture.json（兄弟类）
- docs/modules/deep/TPoolModel.json（84 池 / 335 元素 / pool→macro 共享 / wrapper）
- docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json（152 生成器 / 41 策略 / reachability / GeneratorList 解剖）
- docs/NDF_DATA_GRAMMAR.md（NDF/EXPR 结构）；docs/UNIT_AUTHORING_GUIDE.md
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md、decks.md、index.md（grep TMacroActionDescriptor_Defense/LaunchASAP/GenerationType/TPoolModel 0 命中）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md:78（仅 IAStratModule = TIAStratModuleDescriptor 4,454；无宏类条目）
- archive/shelved/reverse_engineering/re_rtti.txt:11701,11729,11745,11749,12005,12032–12034,12058,12067
- archive/shelved/reverse_engineering/re_xrefs.pkl + archive/shelved/tools_legacy/re_pe.py（只读 PE/xref；D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe）
- https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf（SD44 官方手册 AI 节；web_search 摘要；2026-12-21 fetch HTTP 404）
- https://steamcommunity.com/workshop/filedetails/discussion/3045754605/4343229540500480648（Steam「Adjusted Battle AI」讨论：LaunchASAP_RatioMin；web_search 摘要；fetch 超时）
- ResidentMario, Wargame_Internal_Values_Manual.tex（grep 仅 TIAStratModule 节；无宏类字段）
- web_search 关键词：TMacroActionDescriptor_Defense / LaunchASAP_RatioMin / WithdrawalFactor / MaintainForever / Wargame Red Dragon AI defense macro / TTreeGenerator_Defense（无 Defense 专属社区文档）

## 10. 实验规格（tests；全部 not_run，未启动游戏）

| id | 做什么 | 结果 |
|---|---|---|
| `TDEF-T1-launchasap-ratio-min` | 验证 LaunchASAP_RatioMin 在 Defense 中是否也是「按比例集结后再出发」。模板 120323 Defense_neutre_DEF（PML [120565,120566]、LAS 0.2、RM 2.0）；选只被 1 个策略引用的生成器 119959（仅策略 119927 AI Defense Progressive；120323 在其 GeneratorList 的 index 4）克隆宏→改槽。A 原版 0.2；B LAS=1.0；C LAS=0.05；D 删掉 LAS。固定地图/难度/种子各 ≥3 局，记录首批单位出生到离开出生区/抵达防御点的时间、是否等齐、防御点被占时间。判读：B 明显更晚/等齐，C 更早 → 证实与 Attack 相同语义。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T2-ratiomax-range` | 验证 RatioMax 是否与 LaunchASAP_RatioMin 构成同一 ratio 的上下界/是否控制停止生产。克隆 120323（RM 2.0/LAS 0.2）→ A 原版；B RM=1.0；C RM=0.5；D RM=0.1（<LAS）。另克隆 120336（RM 3.0/LAS 0.2）→ RM=1.0、6.0。固定种子 ≥3 局，记录采购单位总价/数量、停止生产时点、出发兵力和 RM 的关系、是否卡死或报错。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T3-generationtype-5` | 验证 GenerationType=5 的语义/是否必要。克隆 120336（GT5）→ GT1；克隆 120323（GT1）→ GT5；克隆 120594（GT5）→ GT1；分别放回原生成器（120336 在 120335；120594 在 120361；120323 在 119959）。固定地图/种子 ≥3 局，比较防御点选择、是否出兵/是否出发、是否只维持不产兵、是否出现 “Pas de point de defense ou deja defendus par une autre mission” 日志。可再用 GT8 的 120577 与 GT5 对照。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T4-withdrawal-maintain-120663` | 验证 WithdrawalFactor 与 MaintainForever（只有 120663 Defense_conquete_big 同时写）。A 原版（WF 0.1、MF True、PP [2,4,6,8]）；B WF→0.3；C WF 删除；D MF 删除。固定地图/种子 ≥3 局，记录接敌后撤离时点/是否撤退、防御点是否被放弃、任务是否常驻。120663 只有 2 个生成器：120532→策略 119951、121055→策略 121068（均未命名），先克隆宏 + 生成器。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T5-maintain-bare-vs-pool` | 验证裸 Maintain 对象与带池对象的分工。生成器 120335 的 GeneratorList 同时含 120577（GT8 裸对象）与 120336（GT5 带池）。克隆 120335 后：A 原版；B 把 120577 的槽换成 120336；C 把 120336 的槽换成 120577；D 给 120577 补 120336 的池/数值但保留 GT8。固定种子 ≥3 局，看是否少一份守点编组/是否重复产兵/是否报错。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T6-pooltype-tutorial-11-12-13` | 验证 PoolType 11–13 的教程预设池映射。AI Tuto 1（121130）的生成器 121127 顺序为 [120569(Capture), 121123(PT11), 120583(Wait), 121124(PT12), 120583, 121125(PT13), 120583]；克隆 121127 后：A 原版；B 121123 PT 11→12；C 三者 11↔13 互换。跑固定 Tuto 1 流程记录每波防御出的兵种/数量；再用 Tuto 2 的 121134（PT11）与 Tuto 4 的 121160（PT12）/121163（PT13）对照。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T7-poolmodellist-tuple` | 验证 PoolModelList 多项语义。克隆 120336 的 PML [120565,120566]：A 原版；B 只留 [120565]；C 只留 [120566]；D 两项对调；E 换成 [120565,120667]。先把 120565/120566 各自克隆（各被 11 个宏引用）再插回。固定地图/种子 ≥3 局（选含 120336 的策略如 119927 AI Defense Progressive），记录生产的陆上/海上池单位类型、是否只填一种、是否多波次。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T8-prodproperties-change` | 验证 ProdProperties 对 Defense 兵种/生产的影响。克隆 120323（PP [1,4,6,8]）：A 原版；B [1,6]；C [1]；D [2,4,6,8]。固定地图/种子 ≥3 局，记录生产单位的类别/数量、生产停止时间、是否有兵种完全不产。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T9-numberofmacro-121160` | 验证 NumberOfMacro=2 的效果。121160 Defense_T55s_OneByPos_Tuto_4（PoolType 12、NM=2，全 Defense 唯一）与 121163 Derniere_Defense_Tuto_4（PoolType 13、NM=1）同在生成器 121166（策略 121169）。克隆 121163 把 NM 改 2 / 克隆 121160 把 NM 改 1，固定 Tuto 4 流程各 ≥3 次，记录是否出现两份防御任务、是否逐单位/逐位置站位。并与生成器里重复写同一 Defense 的情形区分（120594 在 121079 等各写 4 遍但 NM=1）。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T10-shared-clone-isolation` | 验证共享克隆隔离与 EXPR。120335 被 11 个策略共用且同时含 120577+120336；克隆 120335 + 克隆 120577，仅在这个副本里把 120577 换成改过 LAS 的克隆体，跑固定种子 ≥3 局，确认只有相关策略变化、其他 47 个生成器不受影响。同时检查克隆出的 Defense 对象能否拿到唯一 EXPR 名、缺 EXPR 名是否影响加载。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T11-defense-point-invalidation` | 验证调试串语义（防御点唯一性）。构造两个 Defense 宏抢占同一防御点、或选没有防御点/防御点已被占用的地图与阶段，看任务是否被跳过、是否输出 “Pas de point de defense ou deja defendus par une autre mission”（xref 0x106c306）/ “B_FL_IADEF” / “Invalide par le sharing” 日志。需 lead 测试通道决定是否能用 debug 日志，或只做黑盒对照。 | not_run（未启动游戏；仅实验规格） |
| `TDEF-T12-unused-variants-reuse` | 验证闲置变体可复用性。把 120983 Defense_neutre_ATK（GT1、PML [565,566]、PP [1,4,6,8]、LAS 0.1、RM 4.0）或 120996 Defense_Maintain_Launched（GT8 裸对象）克隆/放入一个可达的 Defense 槽（如 119959 的 120323 槽），固定种子 ≥3 局：120983 是否表现为更激进（早出发/高 RM）的防御，120996 是否像 GT8 那样只维持；同时确认它们不触发非法状态。 | not_run（未启动游戏；仅实验规格） |

## 11. 未知项（open_questions）

1. GenerationType=5 的官方枚举名/语义是什么？只出现在 120336 Defense_defense_DEF 与 120594 Defense_defense_ATK；是「守点任务」模式、「防御姿态」模式，还是别的？与 GT1 的行为差别未测。
2. GT4/GT8 的差別：Defense_Maintain_EvenNotLaunched（120630，GT4）与 Defense_Maintain（120577，GT8）、Defense_Maintain_Launched（120996，GT8 未用）、Defense_Maintain_DEF（121000，GT8）各自语义是什么？Launched 版本为何 0 入边？
3. WithdrawalFactor 的方向/分母/默认值：Defense 唯一 0.1 的 120663 从哪来？是「损失百分比达到就撤」还是「保留比例」？缺省是否等于不撤？
4. RatioMax 与 LaunchASAP_RatioMin 是否真的构成同一 ratio 的区间？RatioMax 控制的是「最大生产/兵力上限」还是别的？缺省默认值？
5. MaintainForever=True 的具体效果：是否等于「占领/守住后永久保持、不自动结束」？为什么只有 Defense_conquete_big（120663）写，而 Attack 侧也是 conquete 系列写？
6. 社区对 LaunchASAP_RatioMin 的解释来自 Attack 侧语境；Defense 是否使用完全相同的「集结后 launch」逻辑？是否在到达防御点后仍适用？
7. PoolModelList 多项的语义：是 union（把多个池都填）？按顺序多波次/梯队？还是按地图/阵营择一？Defense 的 [120565,120566] 是否总是陆上池 + 海上池一份？
8. 为什么 Defense 用的 14 个池全部也是 Attack 的池（无 Defense 独占池）？是「池=兵种组成模板、和动作类别无关」，还是 Defense 复用了 Attack 的池集？
9. PoolType 11/12/13 的映射：是否对应 AI Tuto 1 的第 1/2/3 个防御波次？Tuto 2/4 也复用 11/12/13，是否同一套 preset 表？
10. PoolType 与 PoolModelList 在原版严格互斥，但混合（同时写）是否合法/什么效果未测。
11. 120983 Defense_neutre_ATK 与 120996 Defense_Maintain_Launched 为什么 0 入边？是遗留对象、未来内容，还是被场景/教程脚本按 EXPR 名硬编码引用（静态图外）？
12. 120683 Defense_Marine 被 3 个生成器引用但全部门控不可达（其中 120561 属于 119954 AI Defense Progressive）；是 dead code 还是我的 Origine 门控假设有误？
13. 120594 在 121079/121086/121093 各重复 4 次（这 3 个生成器不在任何策略图）；120986 在 121108 重复 2 次、121111 重复 3 次（可达）。重复的含义是什么（多波次/多梯队/复制粘贴）？与 NumberOfMacro 是否相乘？
14. 生成器 120335 同时放 120577（GT8 裸）+120336（GT5 带池）的用意：是先 maintain 再（重新）产兵？还是同一策略下的两种守点任务？
15. Defense 的 _DEF / _ATK 后缀到底指什么？120336（DEF）与 120594（ATK）都是 GT5，但 RM 3.0 vs 6.0；120323（DEF）与 120982（neutre）同 GT1/RM2.0 vs 1.0；120983（neutre_ATK）未用。
16. 为什么 Defense 没有 TargetSelection（Attack 有 +0x48）？是防御点选择由 TTreeGenerator_Defense/策略层决定，还是防御宏不需要目标选择字段？
17. 策略 121101「AI Defense」没有任何 Defense 描述符（121102 [Capture]+121106 [Attack]）；这是特例、命名历史，还是「Defense」策略本就不一定用 Defense 宏？
18. 池 wrapper PoolModelList_Defense_2KW #125989 → 121232/121239 是 0 引用孤儿；120488 Defense_2KW 实际用 [120623..120626]。是旧版本遗留/未来计划，还是我漏了另一种引用？
19. 缺省字段的引擎默认值：PP/LAS/RM/NM/WF/MF/PoolType 缺省时分别是什么？Bool 缺省是否 False？
20. 克隆出来的 Defense 对象如何获得 EXPORT/EXPR 名？缺 EXPR 名称是否影响加载/引用？改名是否会影响任何按名查找的逻辑？
21. 是否有场景脚本/教程脚本按 Defense 的 EXPR 名（如 Premiere_Defense、Defense_Maintain）直接读取或硬编码？静态 ObjectReference 图里看不到。
22. 构造 120454 名字里的 T（Defense_neutre_DEF_T_BvD）代表什么（Transport？T…）？120454 与 120323 的差别只是池换成 BvD 的一对。
23. 防御点被另一任务防御时到底发生什么（调试串说“无效”，但具体是跳过、等待、换点还是重试）？
24. 为什么 120663 Defense_conquete_big 是唯一 PP [2,4,6,8] 的 Defense？是沿用 Attack 的 conquete 语义，还是别的？

## 12. 复核步骤（reproduction）

- 1) core/ndf.py load data/ndf/everything.ndfbin（只读）；class index = n.classes.index('TMacroActionDescriptor_Defense') = 339；过滤 22 个对象；用 n.properties 把 pid 1860/1861/1862/1863/1864/1865/1900/1901/1915 映射到名字，raw props 即得到 field_distributions / instances。
- 2) 入边：递归展开所有对象的 T_LIST / T_MAPLIST / T_MAP / T_OBJECTREF（T_MAPLIST 项是 (key,value) 对），对 target id ∈ 22 的引用收集 source class/property/path；得到 125 条 GeneratorList 边、84 个生成器、0 条其它类入边。
- 3) 出边：遍历 22 个对象的 PoolModelList 项，读 ObjectReference 第一字段 target id 与第二字段 class index（346）；统计 29 条 / 14 池 / 5 tuple；再连 TPoolModel 深档的 pool_models/macro_refs/wrapper_refs。
- 4) EXPR：n.sections['EXPR'] 原始树，节点 u32 token、u32 oid、u32 count；子节点偏移 = 当前偏移 +12 + relative；字符串表为 n.trans；oid != 0xffffffff 即导出；22 个 Defense id 全有唯一 $/GFX/Everything/<name>。
- 5) 生成器/策略可达：读 data/modules/deep/TSequenceGeneratorDescriptor_Wargame.json 的 instances（macro_ids/macro_classes/strategy_ids/reachable_strategy_ids/in_strategy_graph）与 strategy_table（41）；按 macro_ids 里 Defense 的槽位统计 125 槽、每生成器槽数、位置/邻接、重复、策略覆盖。
- 6) EXE：只读 pefile+capstone（archive/shelved/tools_legacy/re_pe.py）与 archive/shelved/reverse_engineering/re_xrefs.pkl；反汇编 0x1046f40–0x1046fe3（Defense ctor/factory）、0x1067150（Defense factory）、0x1067030（Attack factory）、0x10742b0（基类字段注册）；字符串偏移经 off_to_va 转 VA（0x19f4a4c 等），再查 xrefs（0x106c306 等）。
- 7) T-34：从 #19914 沿 ObjectReference BFS → 295 个对象；TMacroActionDescriptor_* = 0；数据来自 core/ndf.py 只读。
- 8) 本档生成脚本（%TEMP%\wrd_deep）：defense_agg.py → defense_agg.json；defense_detail.py / defense_tail.py（统计/共享/可达）；defense_exe*.py（RTTI/反汇编/字符串 xref）；build_defense_json.py → defense_built_parts.json；build_defense_full.py → data/modules/deep/TMacroActionDescriptor_Defense.json；build_defense_md.py → docs/modules/deep/TMacroActionDescriptor_Defense.md。全部数字可独立复算。
