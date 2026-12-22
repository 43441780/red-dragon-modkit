# TMacroActionDescriptor_Attack · 宏动作描述符·攻击（战略 AI）

> 状态：**needs_test** · 置信度：**推测**
> 
> 结构 / 计数 / 引用 / EXPR 命名 / EXE 注册 = 确定（2026-12-21 对 data/ndf/everything.ndfbin 只读全量重算）；字段的运行时语义 = 推测（来自数据分布、EXPR 导出名、EXE 字符串、同引擎 SD44 手册与 Steam 社区讨论）。从未启动游戏，所有实验只写规格（tests 全部 not_run）。
> 
> 上游/平行深档：[TSequenceGeneratorDescriptor_Wargame](TSequenceGeneratorDescriptor_Wargame.md)（GeneratorList/策略图）、[TSequenceGeneratorDescriptor_Wargame.json](../deep/TSequenceGeneratorDescriptor_Wargame.json)、[TPoolModel](TPoolModel.md)（84 池/335 元素）、[TPoolElement](TPoolElement.md)（TypePriority/Price/Nb/…）、[TMacroActionDescriptor_Capture](TMacroActionDescriptor_Capture.md)（兄弟类）、[TIAStratModuleDescriptor](TIAStratModuleDescriptor.md)（单位级 AI 类型）。

## 一句话

TMacroActionDescriptor_Attack 是战略 AI 的「攻击」宏动作描述符：43 个对象全部 top-level、全部有唯一 EXPR 导出名（Attaque_*/Attack_*/Tuto*），只被 TSequenceGeneratorDescriptor_Wargame.GeneratorList 的 160 个槽位（92 个生成器、35 个不同对象、39/41 个策略）引用；29 个用 PoolModelList→TPoolModel→TPoolElement 选兵（107 条→26 池→14 tuple），12 个用教程 PoolType 预设（11–13），2 个只写 GenerationType 的 Maintain 标记；用 ProdProperties、NumberOfMacro、LaunchASAP_RatioMin、RatioMax、WithdrawalFactor、TargetSelection、MaintainForever 约束这场 AI 进攻的编组、集结与撤退。T-34 闭包 295 对象里 0 命中。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / 位置 | `TMacroActionDescriptor_Attack`，class index **334**（375 类之一）；按实例数 **85/375**（10 个宏类里第 2 大：Capture 50 > Attack 43 > Defense 22） |
| 声明属性（全部） | **10** 个：`GenerationType`(1840)、`ProdProperties`(1841)、`PoolModelList`(1842)、`LaunchASAP_RatioMin`(1843)、`RatioMax`(1844)、`WithdrawalFactor`(1845)、`NumberOfMacro`(1846)、`TargetSelection`(1847)、`MaintainForever`(1891)、`PoolType`(1917) |
| 实例 | **43**；id **120313–121273**；30 段连续、跨度内缺 **918** 个 id（中间是别的类）；**43/43 TOPO 顶层** |
| 名字 | 无 `ClassNameForDebug` / `_ShortDatabaseName` / 普通字符串字段；**43/43 有唯一 EXPR 导出名** `$/GFX/Everything/<name>`（如 `Attaque_Anywhere`、`Attaque_attaque_ATK`、`Attack_Maintain`）；全库 15,874 条 EXPR 路径唯一 |
| 填充分布 | GenerationType 43/43；ProdProperties 41；TargetSelection 41；NumberOfMacro 40；RatioMax 40；LaunchASAP_RatioMin 35；PoolModelList 29；WithdrawalFactor 15；PoolType 12；MaintainForever 2 |
| 形态分区 | **29** 个 PoolModelList 模式（GT 1:28 + 6:1）；**12** 个 PoolType 教程模式（GT 1:9 + 7:3）；**2** 个只写 GenerationType 的 Maintain 裸对象（120523 GT8、120570 GT4）。PoolModelList 与 PoolType **严格互斥** |
| 出边 | `PoolModelList` → **107** 条 ObjectReference → **26** 个 `TPoolModel`（class index 346）→ **14** 种 tuple；其余 9 个非引用属性；没有直接引用 TPoolElement/单位/字符串 |
| 入边 | **160** 个 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 槽位 → **35** 个不同 Attack 对象（43−8）、**92** 个不同生成器（152 个里的 60.5%）、**130** 个去重 (generator,Attack) 对；含 Attack 的策略 **39/41** |
| 可达（Origine 门控假设） | 92 个含 Attack 的生成器：83 在策略图、80 可达、9 不在任何策略图、12 不可达；35 个被引用对象全可达；8 个 0 入边 |
| T-34 | 闭包 **295** 对象 / 107 类，**Attack=0**、任何 `TMacroActionDescriptor_*`=0、generator=0；`data/editor/project.json` 0 命中 |
| EXE | `WarGame3.exe`（= `data/orig/WarGame3.exe.orig`）30,103,040 B，SHA-256 `FE70…ECDE`；RTTI 有 TMacroAction_Attack / TTreeGenerator_MoveAndAttack 等；基类注册 0x10742b0，Attack 子类注册 0x1074150（TargetSelection +0x48） |
| 数据指纹 | `everything.ndfbin` 1,578,004 B；SHA-256 `6b829a65…9dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR |

**最容易记错的数**：**43** 个对象；**35** 个被 GeneratorList 引用（**8** 个闲置）；**160** 个槽位（不是对象数）；**92** 个生成器；**130** 个 (generator,Attack) 去重对；**39/41** 个策略含 Attack；**107** 条 PoolModelList 引用；**26** 个池；**14** 种池 tuple；**29/12/2** 三种形态；**10** 个声明属性、**41** 种完整属性签名（仅 2 对完全重复）。

## 2. 它做什么（机制 + 证据链）

```text
TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition.Origine|Destination
   └─ TSequenceGeneratorDescriptor_Wargame (152 个) .GeneratorList (1,054 项；Attack 160 项 / 92 个生成器)
        └─ TMacroActionDescriptor_Attack (43; 35 被引用; 39/41 策略有)
             ├─ PoolModelList (29 对象 / 107 条) → TPoolModel (26 池) → ModelList → TPoolElement (335)
             │      TypePriority → TEnumUnitTypeForPool (70 项) ←→ TIAStratModuleDescriptor.TypeForPoolSelection
             ├─ PoolType (12 对象; 11–13) —— 教程/单机预置池，没有 PoolModelList
             └─ 裸 Maintain 标记 (2 对象; 120523 GT8, 120570 GT4; 只有 GenerationType)
```

它属于战略 AI（IAStrat）的 10 个 TMacroActionDescriptor_* 子类（共 193 个对象，Attack 是第 2 大：Capture 50 > Attack 43）。数据链是：TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition 选定 TSequenceGeneratorDescriptor_Wargame（152 个）→ 其 GeneratorList（1,054 项）中有 160 项（15.2%）是 Attack（92 个生成器、35 个不同 Attack 对象、130 个去重 (generator,Attack) 对；39/41 个策略至少含 1 个 Attack，缺的只有 120254=14×Test 反回归与 121130=AI Tuto 1）。GeneratorList 里的一条 Attack 就是一条“攻击指令模板”：29 个对象用 PoolModelList 指 TPoolModel→TPoolElement（107 条→26 池→14 tuple）来给兵种组成（TypePriority/Price/Nb/Required/FixedNb/TransportTypePriority），12 个教程对象用 PoolType 预设码（11–13），2 个 Maintain 对象只写 GenerationType；再用 ProdProperties、NumberOfMacro、LaunchASAP_RatioMin、RatioMax、WithdrawalFactor、TargetSelection、MaintainForever 约束产出、集结（出发）与撤退。它不引用任何具体单位：T-34 #19914 的 295 对象闭包里 0 个 Attack/宏/生成器，改它只影响 AI 买什么、何时出发、是否撤，不改单位属性。120523 Attack_Maintain（GT8，34 槽/34 生成器）与 120570 Attack_Maintain_EvenNotLaunched（GT4，19 槽/19 生成器）是只有 GenerationType 的裸对象，证明 GeneratorList 里的 Attack 项不全是“造兵”，也可以是“维持既有攻击”的占位指令。引擎侧证据只到字符串/RTTI 层：EXE 有 TMacroActionGenerationType/TTargetSelectionType/TProdProperty 枚举、TMacroAction_Attack 与 TTreeGenerator_MoveAndAttack/AttackSafely/AttackSafelyMarine 类名，以及攻击属性名块旁的法语调试串“Mission terminée, les unites restantes ne permettent pas d'attaquer a nouveau, et pas le droit aux renforts”（任务结束：剩余单位不能再攻击、也无增援权利）；字段的精确运行时算法未跟踪源码、未实测，故整体 confidence=推测。

- **不是单位模块**：没有 `ControllerName` / `InitStage` / `Selection` / `Default` / `_ShortDatabaseName` / 字符串；`Unit_T34_85M #19914` 的 ObjectReference BFS 闭包（295 对象 / 107 类）里没有本类，`data/editor/project.json` 也 0 命中。它只能在 `GeneratorList` 里被找到。
- **数据链（已核实）**：`TSequenceGeneratorDescriptor_Wargame.GeneratorList` → `TMacroActionDescriptor_Attack` → `PoolModelList` → `TPoolModel` → `ModelList` → `TPoolElement`（另有 12 个对象走 `PoolType` 分支）。`TSequenceGenerator` 深档引用 SD44 官方手册：`TSequenceGeneratorDescriptor` 描述该 AI active 期间的 priorities；`TPoolModel` 描述每个 action 所需的单位。
- **上游证据**：`TSequenceGeneratorDescriptor_Wargame` 的 1,054 个 GeneratorList 项里，Attack 160 项（15.2%，第三多：Capture 266 > AirStrike 246 > Attack 160）；含 Attack 的 39/41 个策略全部可达（120254=14×Test、121130=AI Tuto 1 不含）；缺 Attack 的两个都是非典型策略。
- **下游证据**：26 个池里的 TPoolElement（6 个字段）与 T-34 的 `TIAStratModuleDescriptor #34723.TypeForPoolSelection=21` 共用同一张 `TEnumUnitTypeForPool`（70 项）；Attack 自身只存整数枚举与池引用，不存任何单位 id。
- **EXE 侧（字符串/RTTI 层，不是函数级数据流）**：RTTI 里紧邻 `TMacroActionDescriptor_Attack` 有 `TMacroAction_Attack`、`TTreeGenerator_MoveAndAttack`、`TTreeGenerator_AttackSafely`、`TTreeGenerator_AttackSafelyMarine`、`TTreeGenerator_GroupAttackSafely`；Attack 类名块旁是 `B_FL_IAATK` 与法语串 “Mission terminée, les unites restantes ne permettent pas d'attaquer a nouveau, et pas le droit aux renforts”（任务结束：剩下的单位不能再进攻、也没有增援权利）；基类属性块后还有“Le deck est vide, impossible de produire assez d'unite pour faire la mission”等生产失败串。
- **社区**：Steam「Adjusted Battle AI」讨论直接解释 `LaunchASAP_RatioMin`：AI 先把该任务单位集结在出生区附近，按比例等齐后才出发（1.0=等全部到齐）——这是本类最硬的一条外部语义证据。SD44 官方 Modding Manual 的 AI 节把 `TPoolModel` 与 MacroAction 的角色说清（但没点名 Attack 字段）。

## 3. 十个声明属性

### 3.1 一览表

| 属性 | prop_id | 类型（RTTI 枚举） | used/43 | fill | 值分布 |
|---|---:|---|---:|---:|---|
| `GenerationType` | 1840 | Int32（enum TMacroActionGenerationType） | 43 | 1.000 | 1×37、7×3、4×1、6×1、8×1 |
| `ProdProperties` | 1841 | List<TProdProperty（enum）> | 41 | 0.953 | [2,4,6,8]×24、[2,4,8]×7、[2,8]×3、[2,4,6]×2、[1]×2、[2]×2、[2,6,8]×1、缺省×2 |
| `TargetSelection` | 1847 | Int32（enum TTargetSelectionType） | 41 | 0.953 | 2×31、1×10、缺省×2 |
| `RatioMax` | 1844 | Float32 | 40 | 0.930 | 1.0×16、2.0×14、4.0×8、3.0×1、2.5×1、缺省×3 |
| `LaunchASAP_RatioMin` | 1843 | Float32 | 35 | 0.814 | 0.5×13、0.2×6、0.4×5、0.8×5、0.3×2、1.0×2、0.1×1、0.6×1、缺省×8 |
| `WithdrawalFactor` | 1845 | Float32 | 15 | 0.349 | 0.2×10、0.3×3、0.4×1、0.25×1、缺省×28 |
| `NumberOfMacro` | 1846 | Int32 | 40 | 0.930 | 1×39、2×1、缺省×3 |
| `MaintainForever` | 1891 | Bool | 2 | 0.047 | True×2、缺省×41 |
| `PoolModelList` | 1842 | List<ObjectReference→TPoolModel> | 29 | 0.674 | List[6]×13、List[1]×9、List[2]×4、List[4]×3、缺省×14 |
| `PoolType` | 1917 | UInt32 | 12 | 0.279 | 11×4、12×5、13×3、缺省×31 |

> 注：只有 `GenerationType` 是 43/43 必填；其余字段都可省略。Bool 原版只在 True 时写出（`MaintainForever` True×2 / 缺省×41，没有 False）。

### 3.2 `GenerationType` — Int32（enum TMacroActionGenerationType）

- prop_id **1840** · NDF 类型 `Int32 (0x02)` · 填充 **43/43**（fill 1.000）
- 分布：`1×37、7×3、4×1、6×1、8×1`
- **含义**：生成模式枚举（EXE RTTI 证实类型名 TMacroActionGenerationType；NDF 里有 10 个同名字段，每类一个 prop id）。决定这条宏按哪种方式被生成/维持。Attack 只出现 1/4/6/7/8：1=常规攻击 37 个；4=120570 Attack_Maintain_EvenNotLaunched（只写该字段的裸对象）；8=120523 Attack_Maintain（裸对象）；6=121107 Defend_Sur_toute_la_ligne（带 [120565,120566] 池）；7=121148 Attaque_T55s_SansRenforts、121162 Attaque_T62s_Tuto_4、121174 Tuto5_Premiere_Attaque_AT_Massifs 三个教程/无增援型。4/8 与全宏族 *_Maintain* 导名严格对应，是最强的语义旁证；枚举成员名在 NDF/EXE 字符串里都不存在，除 4/8 外均为推断。
- **典型**：1:37、7:3、4:1、6:1、8:1（fill 43/43，唯一必填字段）。非 1 的最大用户：120523 Attack_Maintain（34 槽/34 生成器）、120570 Attack_Maintain_EvenNotLaunched（19 槽/19 生成器）。
- **改法/坑**：常规新建/换参数就保留 donor 的 1；不要写 Attack 从未出现的 0/2/3/5/9（3 只在 Test、2 只在 Capture、5 只在 Defense、9 只在 Reco）。4/8 对象是裸对象（仅 GenerationType），不是漏填，不要给它们补池/补数字；若把普通 Attack 改成 4/8 等于换语义（未测，见 TATK-T4）。

### 3.3 `ProdProperties` — List<TProdProperty（enum）>

- prop_id **1841** · NDF 类型 `List (0x11) of Int32 enum values` · 填充 **41/43**（fill 0.953）
- 分布：`[2,4,6,8]×24、[2,4,8]×7、[2,8]×3、[2,4,6]×2、[1]×2、[2]×2、[2,6,8]×1、缺省×2`
- **含义**：生产属性列表：TProdProperty 枚举值数组（RTTI 为 evector<W4Type@TProdProperty>），不是对象引用。全宏族只观测到 1/2/4/6/7/8 六个值；Attack 只用 1/2/4/6/8。Attack 绝对主流是 [2,4,6,8]（24/41），其次 [2,4,8]（7）、[2,8]（3）；[1] 只在 121107 Defend_Sur_toute_la_ligne 和 121179 ...nonscaled_Tuto_5 出现。名字/值像“生产时可用的属性集合”，但每一档到底控制什么没有文档或代码证据。
- **典型**：[2,4,6,8]:24、[2,4,8]:7、[2,8]:3、[2,4,6]:2、[1]:2、[2]:2、[2,6,8]:1；缺省 2（120523、120570）。跨类：Capture 的 [1,6] 最常见、Test 固定 [1,7]（7 只在 Test）、AirStrike/Deploy 全 [1]。
- **改法/坑**：照 donor 的整数 tuple 抄，不要混 Class 专属组合（7 只出现在 Test）。改它同样先克隆宏。不写/空表会怎样未测（TATK-T9）。

### 3.4 `TargetSelection` — Int32（enum TTargetSelectionType）

- prop_id **1847** · NDF 类型 `Int32 (0x02)` · 填充 **41/43**（fill 0.953）
- 分布：`2×31、1×10、缺省×2`
- **含义**：目标选择类型枚举（EXE RTTI 证实 TTargetSelectionType；与 AirStrike、Test 共享同名字段）。全库只出现 1 和 2：2 是 Attack 的多数（31/41），1 有 10 个（120585 Attaque_attaque_DEF、120980 Attaque_neutre、120981 Attaque_neutre_DEF、120987 Attaque_defense、120988 Attaque_defense_DEF、120989 Attaque_defense_ATK、121133 Attaque_neutre_Tuto_2、121136 Attaque_defense_Tuto_2、121138 Attaque_attaque_Tuto_2、121149 Attaque_T62s_SansRenforts）。可能是“选什么目标/怎么选目标”的枚举（最近、最弱、目标区守军…），具体未知。
- **典型**：2:31、1:10；缺省 2（恰是 120523、120570 两个裸对象）。TS=1 的 10 个里：120980–120989 一组有 5 个（全 0 入边；另 120585 在役）、4 个教程（121133/121136/121138/121149）和 120585。
- **改法/坑**：没有官方成员名；想换目标偏好只能用 1↔2 实验（TATK-T3）。它是 Int32 枚举，不是对象引用，不要填单位/区域 id。

### 3.5 `RatioMax` — Float32

- prop_id **1844** · NDF 类型 `Float32 (0x05)` · 填充 **40/43**（fill 0.930）
- 分布：`1.0×16、2.0×14、4.0×8、3.0×1、2.5×1、缺省×3`
- **含义**：比率上限（直译）。与 LaunchASAP_RatioMin 成对出现：35 对全部满足 min ≤ max（min 0.1–1.0，max 1.0–4.0）；只与 Defense 共享。像是同一“比率”区间的上界（若 min 是集结比例，max 可能是停止生产/最大超量），但无代码或实验证据。
- **典型**：1.0:16、2.0:14、4.0:8、3.0:1（120354）、2.5:1（120993）；缺省 3（120523、120570、121107）。例：120345 主攻 RM=4.0 / LAS=0.5；120313 4.0 / 0.4。
- **改法/坑**：保持 ≥ LaunchASAP_RatioMin（原版 35/35 成立）。建议以 0.5 或 1.0 为步长试（TATK-T2）；改到 min 之下是否加载失败未知。Float32 原值 2.5 正常。

### 3.6 `LaunchASAP_RatioMin` — Float32

- prop_id **1843** · NDF 类型 `Float32 (0x05)` · 填充 **35/43**（fill 0.814）
- 分布：`0.5×13、0.2×6、0.4×5、0.8×5、0.3×2、1.0×2、0.1×1、0.6×1、缺省×8`
- **含义**：“尽快发射的最小比率”（直译）。社区证据（Steam「Adjusted Battle AI」讨论，紧邻本字段名）：AI 先用该任务相关单位在出生区集结；达到该百分比后才启动 mission（“把它们生成出来、原地等，达到 % 才 launch”）；把该值设 1.0 则要等全部到齐才前进。这是本类最硬的一条外部语义证据。Attack 值 0.1–1.0，最常见 0.5。缺省 8 个：120523、120570、120987、121107、121136、121177、121178、121179。
- **典型**：0.5:13、0.2:6、0.4:5、0.8:5、0.3:2、1.0:2、0.1:1、0.6:1；缺省 8。值与名字/角色：强攻主宏 120345 LAS 0.5；Attaque_neutre_ATK 0.3；Attaque_Anywhere 0.4；120498 Raid 0.1（最早出发）；一些 2KW 0.5–0.8。
- **改法/坑**：调高→更晚出发（先等兵）；调低→更早出发。按 0–1 的比例写（0.5=50%），不要写 50。先做 TATK-T1。与 RatioMax 保持 min ≤ max。

### 3.7 `WithdrawalFactor` — Float32

- prop_id **1845** · NDF 类型 `Float32 (0x05)` · 填充 **15/43**（fill 0.349）
- 分布：`0.2×10、0.3×3、0.4×1、0.25×1、缺省×28`
- **含义**：撤离系数（直译）。15/43 有值：0.2（10 个）、0.3（3）、0.4（120345）、0.25（120354）；仅 Attack 与 Defense 有该字段（Defense 唯一的值是 0.1）。推测是“损失/态势达到该比例时撤退（放弃攻击）”的阈值，方向/分母未证。
- **典型**：0.2:10、0.3:3、0.4:1、0.25:1；缺省 28。120345 主攻 0.4，120354 0.25，120313 0.2。
- **改法/坑**：原版 2/3 的 Attack 不写它。想调“打多惨才撤”就用 0.2→0.4→删字段做对照（TATK-T5）。缺省→默认值未知（可能 0/不撤）。

### 3.8 `NumberOfMacro` — Int32

- prop_id **1846** · NDF 类型 `Int32 (0x02)` · 填充 **40/43**（fill 0.930）
- 分布：`1×39、2×1、缺省×3`
- **含义**：宏动作数量（直译）：该 Attack 描述符要生成/保留的“攻击宏”份数（推断）。40 个有值里 39 个=1，唯一 2 是 121174 Tuto5_Premiere_Attaque_AT_Massifs（教程“首次 AT 大规模进攻”）；缺省 3（120523、120570、121107）。全宏族值域 1–3（Capture 有 2/3）。
- **典型**：1:39、2:1（121174）、缺省 3。
- **改法/坑**：常规写 1。它和 GeneratorList 里同一宏重复几次是两件事：119956 把 120313 写 4 遍（NM=1）；121174 的 NM=2 但只出现 1 次。两者是否相乘未测（TATK-T6）。

### 3.9 `MaintainForever` — Bool

- prop_id **1891** · NDF 类型 `Bool (0x00)` · 填充 **2/43**（fill 0.047）
- 分布：`True×2、缺省×41`
- **含义**：永久维持：True 表示该攻击宏一直保持、不自动结束（推断）。2/43 写 True：120522 Attaque_conquete 与 120993 Attaque_conquete_big（都叫 conquete 征服）；两者都另带 [2,4,8] 的 ProdProperties。Defense(1)、Supply(6)、Reco(3) 也有同名字段。
- **典型**：True:2（120522、120993）；41 个省略（Bool 只在 True 时写出是原版惯例，缺省推断 False）。
- **改法/坑**：只给需要“拿下后继续守/永不撤任务”的攻击宏写 True；原版没有 False 形态。无法确认 False 是否等同于省略。

### 3.10 `PoolModelList` — List<ObjectReference→TPoolModel>

- prop_id **1842** · NDF 类型 `List (0x11) of ObjectReference (0xBBBBBBBB；target class index 346)` · 填充 **29/43**（fill 0.674）
- 分布：`List[6]×13、List[1]×9、List[2]×4、List[4]×3、缺省×14`
- **含义**：攻击兵种池列表（有序）：29/43 有，长度 1–6（6:13、2:4、1:9、4:3），共 107 条引用→26 个不同 TPoolModel→14 种 tuple。最大宗是 5 个陆战池 ATK01–05 + 1 个海攻池：120345 等 12 个宏用 [120586..120591]；其他成对如 [120565 defense_blindee,120566 Defense_Marine]、[120595,120596] BvD、[120623..120626] 2KW、[120802..120805] BvD。每项都是 ObjectReference，target 必须 TPoolModel；与 PoolType 严格互斥。
- **典型**：长度 6:13、1:9、2:4、4:3；缺省 14 = 12 个 PoolType + 2 个裸 Maintain。池被 Attack 引用次数：120586–120590 各 13、120591 12、120667 3、120565/120566/120595/120596/120623–120626 各 2，其余 1。
- **改法/坑**：换兵种组成：克隆宏→改列表项到克隆/现有池（target class index 346）；必须先克隆 TPoolModel（120586–120590 各被 13 个 Attack 引用）以及要改的 TPoolElement（335 个各 1 父、非 top-level）。列表顺序/空表/加第 7 项未测（TATK-T10）；不要填 wrapper 125xxx。

### 3.11 `PoolType` — UInt32

- prop_id **1917** · NDF 类型 `UInt32 (0x03)` · 填充 **12/43**（fill 0.279）
- 分布：`11×4、12×5、13×3、缺省×31`
- **含义**：池类型/教程预设池码：12/43 有值，全部是教程/单机剧本对象（名字含 Tuto_2/Tuto_3/Tuto_4/Tuto_5、SansRenforts、Motorstrelkis、T80_Shilkas 等），值只用 11/12/13（11:4、12:5、13:3）；这 12 个全部没有 PoolModelList。同场景 Tuto_2 的 neutre/defense/attaque 三个对象恰为 11/12/13，像“该教程场景里第几号预置池”。同名在别的宏类按动作族分段：Attack/Defense 11–13、Capture 31–34、Supply 61、AirStrike 81–82、Deploy 1；与 TPoolModel.PoolType（只有 2，偏海军）完全无关。
- **典型**：11:4（121133、121148、121162、121174）、12:5（121136、121149、121161、121178、121179）、13:3（121138、121150、121177）；缺省 31。
- **改法/坑**：只在教程/剧本对象上出现；普通遭遇战 AI 不要写它（它不配 PoolModelList，是另一套取池方式）。千万不要把 TPoolModel 的 2 或 Capture 的 31–34 抄来。11/12/13 的映射未证（TATK-T8 可在 Tuto 2 里互换）。

## 4. 43 个实例

### 4.1 id / 顶层 / EXPR 导出名

- 43 个 id：120313–121273；连续段 30 个，跨度 961 个 id，缺 918 个。**不要按 id 区间遍历**，用 class index 334 过滤。
- **43/43 TOPO 顶层**，**43/43** 有唯一 EXPR 导出名（全是 `$/GFX/Everything/<name>`）。全库 15,874 条 EXPR 路径都是唯一的；没有 ClassNameForDebug。
- 名字是认对象的最好入口：`Attaque_Anywhere`、`Attaque_attaque_ATK`、`Attaque_neutre_ATK`、`Attaque_attaque_DEF`、`Attack_Maintain`、`Attack_Maintain_EvenNotLaunched`、`Defend_Sur_toute_la_ligne`、`Attaque_T55s_SansRenforts`、`Tuto5_Premiere_Attaque_AT_Massifs`、`Attaque_Marine_legere` …（完整见 4.3）。

### 4.2 三种形态

- **PoolModelList_mode**：29 个 —— #120313, #120345, #120354, #120445, #120467, #120474, #120489, #120498, #120510, #120522, #120539, #120554, #120585, #120607, #120617, #120618, #120619, #120620, #120633, #120669, #120980, #120981, #120987, #120988, #120989, #120992, #120993, #121107, #121273。GT 1:28 + 6:1（121107）；列表 1–6 项，全无 PoolType
- **PoolType_mode**：12 个 —— #121133, #121136, #121138, #121148, #121149, #121150, #121161, #121162, #121174, #121177, #121178, #121179。GT 1:9 + 7:3；全部教程/单机；值 11:4、12:5、13:3；全无 PoolModelList
- **bare_Maintain_mode**：2 个 —— #120523, #120570。只有 GenerationType：120523 GT8 Attack_Maintain；120570 GT4 Attack_Maintain_EvenNotLaunched

### 4.3 全表（43 行；槽/生/策 = 入边槽位 / 不同生成器 / 不同策略）

| id | EXPR 名 | GT | 形态 | NM | TS | RM | LAS | WF | MF | ProdProperties | 池 | 槽/生/策 |
|---:|---|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| 120313 | `Attaque_Anywhere` | 1 | PML2 | 1 | 2 | 4.0 | 0.4000000059604645 | 0.20000000298023224 | — | 2,4,6,8 | [120565,120566] | 10/4/3 |
| 120345 | `Attaque_attaque_ATK` | 1 | PML6 | 1 | 2 | 4.0 | 0.5 | 0.4000000059604645 | — | 2,4,6,8 | [120586,120587,120588,120589,120590,120591] | 30/18/9 |
| 120354 | `Attaque_neutre_ATK` | 1 | PML6 | 1 | 2 | 3.0 | 0.30000001192092896 | 0.25 | — | 2,4,6,8 | [120586,120587,120588,120589,120590,120591] | 9/9/6 |
| 120445 | `Attaque_Anywhere_BvD` | 1 | PML2 | 1 | 2 | 4.0 | 0.4000000059604645 | 0.20000000298023224 | — | 2,4,6,8 | [120595,120596] | 4/1/1 |
| 120467 | `Attaque_Anywhere_T_BvD` | 1 | PML2 | 1 | 2 | 4.0 | 0.4000000059604645 | 0.20000000298023224 | — | 2,4,6,8 | [120595,120596] | 4/1/1 |
| 120474 | `Attaque_Anywhere_CN` | 1 | PML1 | 1 | 2 | 4.0 | 0.5 | 0.20000000298023224 | — | 2,4,6,8 | [120612] | 2/1/1 |
| 120489 | `Attaque_Anywhere_light_2KW_terrestre` | 1 | PML4 | 1 | 2 | 1.0 | 0.5 | 0.20000000298023224 | — | 2,4,6,8 | [120623,120624,120625,120626] | 1/1/1 |
| 120498 | `Raid_naval_defensecote_2KW` | 1 | PML1 | 1 | 2 | 2.0 | 0.10000000149011612 | — | — | 2,4,8 | [120638] | 1/1/1 |
| 120510 | `Attaque_attaque` | 1 | PML6 | 1 | 2 | 2.0 | 0.20000000298023224 | — | — | 2,4,6,8 | [120586,120587,120588,120589,120590,120591] | 16/11/7 |
| 120522 | `Attaque_conquete` | 1 | PML6 | 1 | 2 | 1.0 | 0.20000000298023224 | — | True | 2,4,8 | [120586,120587,120588,120589,120590,120591] | 2/2/1 |
| 120523 | `Attack_Maintain` | 8 | 裸GT8 | — | — | — | — | — | — | — | — | 34/34/16 |
| 120539 | `Attaque_Mixte` | 1 | PML6 | 1 | 2 | 2.0 | 0.20000000298023224 | — | — | 2,4,6,8 | [120586,120587,120588,120589,120590,120667] | 2/2/2 |
| 120554 | `Attaque_Marine` | 1 | PML1 | 1 | 2 | 1.0 | 0.4000000059604645 | 0.20000000298023224 | — | 2,4,6,8 | [120667] | 2/2/2 |
| 120570 | `Attack_Maintain_EvenNotLaunched` | 4 | 裸GT4 | — | — | — | — | — | — | — | — | 19/19/13 |
| 120585 | `Attaque_attaque_DEF` | 1 | PML6 | 1 | 1 | 2.0 | 0.5 | — | — | 2,4,6,8 | [120586,120587,120588,120589,120590,120591] | 4/4/4 |
| 120607 | `Attaque_attaque_T_BvD` | 1 | PML4 | 1 | 2 | 2.0 | 0.20000000298023224 | — | — | 2,4,6,8 | [120802,120803,120804,120805] | 1/1/1 |
| 120617 | `Attaque_fat_2KW` | 1 | PML1 | 1 | 2 | 2.0 | 0.5 | 0.20000000298023224 | — | 2,4,6,8 | [120827] | 1/1/1 |
| 120618 | `Attaque_Anywhere_2KW1` | 1 | PML1 | 1 | 2 | 1.0 | 0.5 | 0.20000000298023224 | — | 2,4,6,8 | [120828] | 1/1/1 |
| 120619 | `Attaque_Anywhere_2KW2` | 1 | PML1 | 1 | 2 | 1.0 | 0.5 | 0.20000000298023224 | — | 2,4,6,8 | [120829] | 1/1/1 |
| 120620 | `Attaque_Anywhere_2KW3` | 1 | PML1 | 1 | 2 | 1.0 | 0.5 | 0.20000000298023224 | — | 2,4,6,8 | [120830] | 1/1/1 |
| 120633 | `Attaque_Anywhere_2KW_terrestre` | 1 | PML4 | 1 | 2 | 2.0 | 0.6000000238418579 | 0.30000001192092896 | — | 2,4,6,8 | [120623,120624,120625,120626] | 1/1/2 |
| 120669 | `Attaque_presence_navale_Mixte` | 1 | PML1 | 1 | 2 | 1.0 | 0.20000000298023224 | — | — | 2,4,6,8 | [120906] | 1/1/2 |
| 120980 | `Attaque_neutre` | 1 | PML6 | 1 | 1 | 1.0 | 0.5 | — | — | 2,4,6,8 | [120586,120587,120588,120589,120590,120591] | 0/0/0 |
| 120981 | `Attaque_neutre_DEF` | 1 | PML6 | 1 | 1 | 4.0 | 0.800000011920929 | — | — | 2,4,6,8 | [120586,120587,120588,120589,120590,120591] | 0/0/0 |
| 120987 | `Attaque_defense` | 1 | PML6 | 1 | 1 | 2.0 | — | — | — | 2,4,6 | [120586,120587,120588,120589,120590,120591] | 0/0/0 |
| 120988 | `Attaque_defense_DEF` | 1 | PML6 | 1 | 1 | 4.0 | 0.800000011920929 | — | — | 2,4,6,8 | [120586,120587,120588,120589,120590,120591] | 0/0/0 |
| 120989 | `Attaque_defense_ATK` | 1 | PML6 | 1 | 1 | 4.0 | 0.5 | — | — | 2,4,6,8 | [120586,120587,120588,120589,120590,120591] | 0/0/0 |
| 120992 | `Attaque_prev_conquete` | 1 | PML6 | 1 | 2 | 1.0 | 0.30000001192092896 | — | — | 2,8 | [120586,120587,120588,120589,120590,120591] | 0/0/0 |
| 120993 | `Attaque_conquete_big` | 1 | PML6 | 1 | 2 | 2.5 | 0.4000000059604645 | 0.30000001192092896 | True | 2,4,8 | [120586,120587,120588,120589,120590,120591] | 0/0/0 |
| 121107 | `Defend_Sur_toute_la_ligne` | 6 | PML2 | — | 2 | — | — | — | — | 1 | [120565,120566] | 1/1/1 |
| 121133 | `Attaque_neutre_Tuto_2` | 1 | PT11 | 1 | 1 | 1.0 | 0.5 | — | — | 2,4,6,8 | PT11 | 1/1/1 |
| 121136 | `Attaque_defense_Tuto_2` | 1 | PT12 | 1 | 1 | 2.0 | — | — | — | 2,4,6 | PT12 | 1/1/1 |
| 121138 | `Attaque_attaque_Tuto_2` | 1 | PT13 | 1 | 1 | 2.0 | 0.20000000298023224 | — | — | 2,6,8 | PT13 | 1/1/1 |
| 121148 | `Attaque_T55s_SansRenforts` | 7 | PT11 | 1 | 2 | 1.0 | 0.800000011920929 | — | — | 2,4,8 | PT11 | 1/1/1 |
| 121149 | `Attaque_T62s_SansRenforts` | 1 | PT12 | 1 | 1 | 2.0 | 0.800000011920929 | — | — | 2,4,8 | PT12 | 1/1/1 |
| 121150 | `Attaque_T72s_Motorstrelkis` | 1 | PT13 | 1 | 2 | 2.0 | 0.800000011920929 | — | — | 2,4,8 | PT13 | 1/1/1 |
| 121161 | `Attaque_attaque_Tuto_4` | 1 | PT12 | 1 | 2 | 1.0 | 1.0 | — | — | 2,4,8 | PT12 | 1/1/1 |
| 121162 | `Attaque_T62s_Tuto_4` | 7 | PT11 | 1 | 2 | 1.0 | 1.0 | — | — | 2,8 | PT11 | 1/1/1 |
| 121174 | `Tuto5_Premiere_Attaque_AT_Massifs` | 7 | PT11 | 2 | 2 | 1.0 | 0.5 | — | — | 2,8 | PT11 | 1/1/1 |
| 121177 | `Attaque_T80_Shilkas_Tuto_5` | 1 | PT13 | 1 | 2 | 2.0 | — | — | — | 2 | PT13 | 1/1/1 |
| 121178 | `Attaque_T72_Helicos_Tuto_5` | 1 | PT12 | 1 | 2 | 2.0 | — | — | — | 2 | PT12 | 1/1/1 |
| 121179 | `Attaque_T72_Helicos_nonscaled_Tuto_5` | 1 | PT12 | 1 | 2 | 1.0 | — | — | — | 1 | PT12 | 1/1/1 |
| 121273 | `Attaque_Marine_legere` | 1 | PML1 | 1 | 2 | 1.0 | 0.5 | 0.30000001192092896 | — | 2,4,6,8 | [120667] | 0/0/0 |

### 4.4 池 tuple（14 种；107 条引用 / 26 个池）

| 池 id | 池导出名 | 宏数 | Attack ids | ΣPrice×Nb | 元素数 |
|---|---|---:|---|---|---|
| 120586, 120587, 120588, 120589, 120590, 120591 | `PoolModel_ATK01`<br>`PoolModel_ATK02`<br>`PoolModel_ATK03`<br>`PoolModel_ATK04`<br>`PoolModel_ATK05`<br>`PoolModel_Attaque_Marine` | 12 | 120345, 120354, 120510, 120522, 120585, 120980, 120981, 120987, 120988, 120989, 120992, 120993 | 680, 635, 800, 420, 875, 1180 | 8, 5, 7, 6, 8, 6 |
| 120565, 120566 | `PoolModel_defense_blindee`<br>`PoolModel_Defense_Marine` | 2 | 120313, 121107 | 625, 1180 | 6, 7 |
| 120595, 120596 | `PoolModel_defense_blindee_BvD`<br>`PoolModel_Attaque_Marine_BvD` | 2 | 120445, 120467 | 625, 1270 | 6, 8 |
| 120623, 120624, 120625, 120626 | `PoolModel_ATK01_2KW`<br>`PoolModel_ATK02_2KW`<br>`PoolModel_ATK03_2KW`<br>`PoolModel_ATK04_2KW` | 2 | 120489, 120633 | 1050, 720, 1095, 420 | 11, 8, 9, 6 |
| 120667 | `PoolModel_Attaque_Marine_Skirmish00` | 2 | 120554, 121273 | 1385 | 7 |
| 120586, 120587, 120588, 120589, 120590, 120667 | `PoolModel_ATK01`<br>`PoolModel_ATK02`<br>`PoolModel_ATK03`<br>`PoolModel_ATK04`<br>`PoolModel_ATK05`<br>`PoolModel_Attaque_Marine_Skirmish00` | 1 | 120539 | 680, 635, 800, 420, 875, 1385 | 8, 5, 7, 6, 8, 7 |
| 120612 | `PoolModel_attaque_marine_CN1` | 1 | 120474 | 1075 | 7 |
| 120638 | `PoolModelList_Raid_defensecote_2KW1` | 1 | 120498 | 760 | 3 |
| 120802, 120803, 120804, 120805 | `PoolModel_ATK01_BvD`<br>`PoolModel_ATK02_BvD`<br>`PoolModel_ATK03_BvD`<br>`PoolModel_ATK04_BvD` | 1 | 120607 | 680, 635, 800, 420 | 8, 5, 7, 6 |
| 120827 | `PoolModelList_attaque_Attaque_fat_2KW1` | 1 | 120617 | 500 | 1 |
| 120828 | `PoolModel_attaque_marine_medium_flag_2KW1` | 1 | 120618 | 120 | 1 |
| 120829 | `PoolModel_attaque_marine_medium_2KW1` | 1 | 120619 | 290 | 1 |
| 120830 | `PoolModel_attaque_marine_Light_2KW1` | 1 | 120620 | 120 | 1 |
| 120906 | `PoolModel_Attaque_Marine_presence_skirmish` | 1 | 120669 | 320 | 4 |

池引用次数（Attack 侧）：

| 池 | 名称 | 被 Attack 引用 | PoolType | 元素 | ΣPrice×Nb |
|---|---|---:|---:|---:|---:|
| 120586 | `PoolModel_ATK01` | 13 | — | 8 | 680 |
| 120587 | `PoolModel_ATK02` | 13 | — | 5 | 635 |
| 120588 | `PoolModel_ATK03` | 13 | — | 7 | 800 |
| 120589 | `PoolModel_ATK04` | 13 | — | 6 | 420 |
| 120590 | `PoolModel_ATK05` | 13 | — | 8 | 875 |
| 120591 | `PoolModel_Attaque_Marine` | 12 | 2 | 6 | 1180 |
| 120667 | `PoolModel_Attaque_Marine_Skirmish00` | 3 | 2 | 7 | 1385 |
| 120565 | `PoolModel_defense_blindee` | 2 | — | 6 | 625 |
| 120566 | `PoolModel_Defense_Marine` | 2 | 2 | 7 | 1180 |
| 120595 | `PoolModel_defense_blindee_BvD` | 2 | — | 6 | 625 |
| 120596 | `PoolModel_Attaque_Marine_BvD` | 2 | 2 | 8 | 1270 |
| 120623 | `PoolModel_ATK01_2KW` | 2 | — | 11 | 1050 |
| 120624 | `PoolModel_ATK02_2KW` | 2 | — | 8 | 720 |
| 120625 | `PoolModel_ATK03_2KW` | 2 | — | 9 | 1095 |
| 120626 | `PoolModel_ATK04_2KW` | 2 | — | 6 | 420 |
| 120612 | `PoolModel_attaque_marine_CN1` | 1 | 2 | 7 | 1075 |
| 120638 | `PoolModelList_Raid_defensecote_2KW1` | 1 | 2 | 3 | 760 |
| 120802 | `PoolModel_ATK01_BvD` | 1 | — | 8 | 680 |
| 120803 | `PoolModel_ATK02_BvD` | 1 | — | 5 | 635 |
| 120804 | `PoolModel_ATK03_BvD` | 1 | — | 7 | 800 |
| 120805 | `PoolModel_ATK04_BvD` | 1 | — | 6 | 420 |
| 120827 | `PoolModelList_attaque_Attaque_fat_2KW1` | 1 | 2 | 1 | 500 |
| 120828 | `PoolModel_attaque_marine_medium_flag_2KW1` | 1 | 2 | 1 | 120 |
| 120829 | `PoolModel_attaque_marine_medium_2KW1` | 1 | 2 | 1 | 290 |
| 120830 | `PoolModel_attaque_marine_Light_2KW1` | 1 | 2 | 1 | 120 |
| 120906 | `PoolModel_Attaque_Marine_presence_skirmish` | 1 | 2 | 4 | 320 |

### 4.5 共享与可达

**入边共享最高**（槽位 / 不同生成器 / 策略 / 门控可达策略）：

| id | EXPR | 槽 | 生成器 | 策略 | 可达策略 |
|---:|---|---:|---:|---:|---:|
| 120523 | `Attack_Maintain` | 34 | 34 | 16 | 16 |
| 120345 | `Attaque_attaque_ATK` | 30 | 18 | 9 | 9 |
| 120570 | `Attack_Maintain_EvenNotLaunched` | 19 | 19 | 13 | 12 |
| 120510 | `Attaque_attaque` | 16 | 11 | 7 | 7 |
| 120313 | `Attaque_Anywhere` | 10 | 4 | 3 | 3 |
| 120354 | `Attaque_neutre_ATK` | 9 | 9 | 6 | 6 |
| 120445 | `Attaque_Anywhere_BvD` | 4 | 1 | 1 | 1 |
| 120467 | `Attaque_Anywhere_T_BvD` | 4 | 1 | 1 | 1 |
| 120585 | `Attaque_attaque_DEF` | 4 | 4 | 4 | 4 |
| 120474 | `Attaque_Anywhere_CN` | 2 | 1 | 1 | 1 |
| 120522 | `Attaque_conquete` | 2 | 2 | 1 | 1 |
| 120539 | `Attaque_Mixte` | 2 | 2 | 2 | 2 |
| 120554 | `Attaque_Marine` | 2 | 2 | 2 | 2 |

- 120445/120467 的 4 槽都在同一个生成器里（119941 / 119943 各连续 4 次）；其余 4 槽以上的对象分布在多个生成器。
- 8 个 **0 入边** 对象：120980 `Attaque_neutre`、120981 `Attaque_neutre_DEF`、120987 `Attaque_defense`、120988 `Attaque_defense_DEF`、120989 `Attaque_defense_ATK`、120992 `Attaque_prev_conquete`、120993 `Attaque_conquete_big`、121273 `Attaque_Marine_legere`。
- 92 个含 Attack 的生成器里 **83** 个在策略图、**80** 个门控可达；9 个不在任何策略图：121072, 121073, 121078, 121085, 121092, 121109, 121112, 121113, 121280；12 个门控不可达：120349, 120351, 120353, 121072, 121073, 121078, 121085, 121092, 121109, 121112, 121113, 121280。
- 39/41 个策略含 Attack；缺 120254（0 transition、FirstGenerator 120500=14×Test 反回归）与 121130（AI Tuto 1）。
- 生成器内 Attack 出现次数：1×46、2×30、3×10、4×6（共 160）；每生成器的不同 Attack 个数：1×62、2×24、3×4、4×2；去重 (generator,Attack) 对 **130**。
- **同生成器重复 ≠ NumberOfMacro**：119956 把 120313 写 4 遍、120076 把 120445 写 4 遍（NM 均=1）；全类 39/40 的 NM=1，唯一 2 是 121174。

### 4.6 典型样本

| 角色 | id | EXPR | 为什么 |
|---|---:|---|---|
| 主攻模板（最重非 maintain） | 120345 | `Attaque_attaque_ATK` | 30 槽 / 18 生成器 / 9 策略；GT1、PP [2,4,6,8]、TS2、NM1、RM4.0、LAS0.5、WF0.4、PML [120586..120591]（ATK01–05 + Attaque_Marine） |
| 城镇/任意目标攻击 | 120313 | `Attaque_Anywhere` | 10 槽 / 4 生成器 / 3 策略；GT1、PP [2,4,6,8]、TS2、NM1、RM4.0、LAS0.4、WF0.2、PML [120565 defense_blindee, 120566 Defense_Marine]（陆+海） |
| Maintain 裸对象 | 120523 | `Attack_Maintain` | 34 槽 / 34 生成器 / 16 策略；只有 GenerationType=8，无池无数值，使用面最广 |
| Maintain_EvenNotLaunched 裸对象 | 120570 | `Attack_Maintain_EvenNotLaunched` | 19 槽 / 19 生成器 / 13 策略；只有 GenerationType=4 |
| GT6 整线防御式攻击 | 121107 | `Defend_Sur_toute_la_ligne` | 唯一 GT6；PP [1]、TS2、PML [120565,120566]、无 NM/RM/LAS/WF |
| 唯一 NumberOfMacro=2 的教程 | 121174 | `Tuto5_Premiere_Attaque_AT_Massifs` | GT7、PT11、PP [2,8]、TS2、NM2、RM1.0、LAS0.5；只有 1 个生成器 121181（strategy 121185）引用 |
| 教程 PoolType 11 | 121133 | `Attaque_neutre_Tuto_2` | GT1、PT11、PP [2,4,6,8]、TS1、NM1、RM1.0、LAS0.5；无 PoolModelList |
| 唯一 MaintainForever 之一 | 120522 | `Attaque_conquete` | GT1、PP [2,4,8]、TS2、NM1、RM1.0、LAS0.2、MaintainForever=True、PML 主攻 6 池 |
| 0 入边但仍是完整模板 | 120993 | `Attaque_conquete_big` | GT1、PP [2,4,8]、TS2、NM1、RM2.5、LAS0.4、WF0.3、MaintainForever=True、PML 主攻 6 池；0 次 GeneratorList 引用 |

### 4.7 完整属性签名

43 个对象 → **41** 种完整 (props) 签名；完全重复的只有 2 对：[120445,120467]、[120981,120988]。其余 39 个各 1 个对象（`data/modules/deep/TMacroActionDescriptor_Attack.json › property_signatures.groups` 有全 41 组）。

## 5. 与 Capture 等 9 个兄弟类的共性与差异

| 类 | 对象 | 声明属性 | GeneratorList 槽 | 被用对象 | PoolModelList | PoolType | GenerationType | 备注 |
|---|---:|---:|---:|---:|---|---|---|---|
| `Capture` | 50 | 10 | 266 | 42 | 33 obj / 55 refs | 31–34 (14 obj) | 1:31,7:9,2:7,8:2,4:1 | 最大类；独有 CaptureType/CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CommandUnitStayStill |
| `Attack` | 43 | 10 | 160 | 35 | 29 obj / 107 refs | 11–13 (12 obj) | 1:37,7:3,4:1,6:1,8:1 | 本档；与 Defense 共享 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor；TargetSelection 与 AirStrike/Test 共享；无独有声明字段 |
| `Defense` | 22 | 9 | 125 | 20 | 12 obj / 29 refs | 11–13 (6 obj) | 1:15,8:3,5:2,4:1,7:1 | 有 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever；独有值 5=Defense_defense_DEF/ATK；无 TargetSelection |
| `AirStrike` | 19 | 6 | 246 | 19 | 14 obj / 20 refs | 81–82 (2 obj) | 1:15,8:2,7:1,4:1 | 有 TargetSelection；ProdProperties 全 [1]；含 Maintain 裸对象 120578/120656 |
| `Wait` | 17 | 2 | 70 | 13 | 0 | — | 7:15,1:2 | 只有 GenerationType+Duration（10–480）；无任何池/生产字段 |
| `Test` | 14 | 4 | 14 | 14 | 0 | — | 3:14 | 全部 GT=3；ProdProperties [1,7]；TestType 1–14；TargetSelection 全 2；无 EXPR 名 |
| `Deploy` | 13 | 5 | 33 | 10 | 10 obj / 15 refs | 1 (3 obj) | 7:13 | 全部 GT=7；ProdProperties 全 [1]；无 TargetSelection/Ratio |
| `Supply` | 10 | 6 | 132 | 6 | 6 obj / 12 refs | 61 (2 obj) | 1:8,4:2 | MaintainForever 6；ProdProperties [2,6]；GT4 的 120571 是 Supply_Maintain |
| `Reco` | 4 | 7 | 8 | 4 | 3 obj / 5 refs | — | 9:3,4:1 | MaxNumberOfReco=10×3；MaintainDescriptor=True×3；MaintainForever=True×3；GT9 专属 |
| `Harass` | 1 | 4 | 0 | 0 | 1 obj / 6 refs | — | 1:1 | 唯一对象 #120995，0 次 GeneratorList 引用 |

**Attack 的 10 个声明属性分别和谁共享：**

| 属性 | 共享范围 |
|---|---|
| `GenerationType` | 全部 10 个宏类 |
| `ProdProperties` | 9 个类（除 Wait） |
| `PoolModelList` | 8 个类（Capture/Attack/Defense/AirStrike/Deploy/Supply/Reco/Harass） |
| `PoolType` | 6 个类（Capture/Attack/Defense/AirStrike/Deploy/Supply） |
| `LaunchASAP_RatioMin` | Attack + Defense |
| `RatioMax` | Attack + Defense |
| `WithdrawalFactor` | Attack + Defense |
| `NumberOfMacro` | 8 个类（Capture/Attack/Defense/AirStrike/Deploy/Supply/Reco/Harass；除 Wait/Test） |
| `TargetSelection` | Attack + AirStrike + Test |
| `MaintainForever` | Attack + Defense + Supply + Reco |

- Attack 的 10 个声明属性没有一个只属于它：LaunchASAP_RatioMin/RatioMax/WithdrawalFactor 仅与 Defense 共享；TargetSelection 与 AirStrike/Test；MaintainForever 与 Defense/Supply/Reco；其余字段更广。Capture 独有的 5 个字段（CaptureType/CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CommandUnitStayStill）在 Attack 中不存在；Duration 也不在 Attack。
- **和 Capture 的对照**：Capture 50 个（多 7 个），10 个属性里有 5 个独有（`CaptureType` / `CaptureMinPoolValue` / `ZoneCrossingFactor` / `CaptureFearValue` / `CommandUnitStayStill`），这 5 个在 Attack 上都不存在；两者共用 `GenerationType`、`ProdProperties`、`PoolModelList`、`NumberOfMacro`、`PoolType`。Capture 的 `PoolType` 是 31–34（14 个），Attack 是 11–13（12 个）——**同名字段、不同值域**。Attack 的 `RatioMax` / `LaunchASAP_RatioMin` / `WithdrawalFactor` / `TargetSelection` / `MaintainForever` 在 Capture 上都没有。
- **和 Defense 的对照**：Defense 22 个/9 属性；共享 Attack 的 `LaunchASAP_RatioMin` / `RatioMax` / `WithdrawalFactor` / `MaintainForever`，但没有 `TargetSelection`；GT 值域 {1,4,5,7,8} 里 5 是 Defense 独有（Defense_defense_DEF/ATK）。
- **和 AirStrike / Test 的对照**：`TargetSelection` 是 Attack + AirStrike + Test 三家的同名字段（各自声明、各自 prop id）；AirStrike 19 个用 246 槽（比 Attack 多），16 个 ProdProperties 有值且全 [1]；Test 14 个全部 GT=3、池=0。
- **全宏族总计**：10 个类 193 个对象；有池 8 个类 108 个对象 → 249 条 PoolModelList（TPoolModel 深档）；10 个类的声明属性是不同子集；Attack 是唯一同时带 `TargetSelection` 与 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor 这三个 Defense-like 比率字段的类。

## 6. 怎么用 / 怎么改

① 定位：按 class index 334 或类名 TMacroActionDescriptor_Attack 过滤；43 个 id 120313–121273（30 段连续、跨度内缺 918 个 id，不要按 id 邻接遍历）。没有 ClassNameForDebug/_ShortDatabaseName/普通字符串，认对象用唯一 EXPR 导出名 $/GFX/Everything/<name>（43/43，如 120313→Attaque_Anywhere、120345→Attaque_attaque_ATK、120523→Attack_Maintain）。它不是单位模块，不在 /unit 的 T-34 闭包（295 对象）里，data/editor/project.json 也 0 命中；只能在表编辑器或 NDF 脚本里改。

② 先选形态/模板：PoolModelList 模式 29 个——主攻模板 120345 Attaque_attaque_ATK（30 槽/18 生成器/9 策略）、120510 Attaque_attaque（16/11/7）、120313 Attaque_Anywhere（10/4/3，用 [120565,120566] 陆海对）、120354 Attaque_neutre_ATK（9/9）；PoolType 模式 12 个（全是教程/单机，如 121133 Attaque_neutre_Tuto_2）；Maintain 裸对象 2 个（120523、120570）。把 donor 的整份字段集抄走，不要跨形态拼。

③ 先隔离再改：宏对象与 generator 都共享很重。最重：120523（34 槽/34 生成器/16 策略）、120345（30/18/9）、120570（19/19/13，可达 12 策略）、120510（16/11/7）、120313（10/4/3）、120354（9/9/6）；120445/120467 各 4 槽（都在同一个生成器里 4 次）；120585 4/4。要改字段，先克隆宏，再把目标 generator 的 GeneratorList 那一项换成新宏；若该 generator 被多个策略共用，还要继续克隆 generator 或策略/transition（见 TSequenceGenerator 深档）。

④ 改池：PoolModelList 是内联引用列表（每项 target class index 必须 346 = TPoolModel）；换项只需改宏的 107 条引用之一。但 26 个被用池高度共享：120586–120590 各被 13 个 Attack 引用（120591 12）、120667 3、120565/120566/120595/120596/120623–120626 各 2；要改池内容先克隆 TPoolModel，要改槽位（TypePriority/Price/Nb/Required/FixedNb/TransportTypePriority）还必须克隆 TPoolElement（335 个各恰 1 父、335/335 非 top-level）。

⑤ 数值照原版档位抄：GenerationType 1/4/6/7/8；ProdProperties 主流 [2,4,6,8]（24/41）再 [2,4,8]（7）/[2,8]（3）；NumberOfMacro 39/40=1；TargetSelection 2（31）>1（10）；RatioMax 1.0/2.0/4.0（3.0、2.5 各 1）；LaunchASAP_RatioMin 0.5（13）最大宗；WithdrawalFactor 0.2（10）最常见；MaintainForever 只在 120522/120993 写 True；PoolType 11/12/13 只给教程。Float32 的 0.3 显示为 0.30000001192092896、0.4=0.4000000059604645，写 0.3/0.4 即可。

⑥ 不要混模式：PoolType（12 个）与 PoolModelList（29 个）在原版严格互斥（同名字段池的 TPoolModel.PoolType=2 更不是一回事），另有 2 个两者都无、只写 GenerationType 的 Maintain 对象。4/8 的裸对象不是漏填，不要给它补池/数字；普通 Attack 也不要随手把 GT 改成 4/8（等于换语义）。

⑦ 知可达性：92 个含 Attack 的生成器里 83 个在策略图、80 个门控可达；9 个不在任何策略图（121072、121073、121078、121085、121092、121109、121112、121113、121280）、12 个门控不可达（再加 120349、120351、120353）。8 个 Attack 对象 0 入边（120980、120981、120987、120988、120989、120992、120993、121273）——改它们看不到效果。

⑧ 验证：改完在固定地图/种子/难度下 AI 对 AI ≥3 局，看采购兵种、集结/出发时间、目标与撤退；测试规格见 tests 的 TATK-T1..T11 与 TPoolModel 深档 TPM-T7/T8。克隆出的新宏/池是否能拿到 EXPR 名、缺 EXPR 名是否影响加载都未测。

## 7. 坑（pitfalls）

1. 不是单位模块：没有 ControllerName / InitStage / Selection / Default / _ShortDatabaseName / ClassNameForDebug / 任何字符串字段；Unit_T34_85M #19914 的 ObjectReference BFS 闭包是 295 对象/107 类，Attack=0、任何 TMacroActionDescriptor_*=0；data/editor/project.json 也 0 命中。只能在表编辑器或 NDF 脚本里改，/unit 的单位页点不到它。
2. 不是没有名字：43/43 有唯一 EXPR 导出路径 $/GFX/Everything/<name>（全库 15,874 条路径唯一）；名字是 Attaque_Anywhere、Attaque_attaque_ATK、Attack_Maintain、Attaque_T55s_SansRenforts、Tuto5_Premiere_Attaque_AT_Massifs …（43 条见 instances[*].expr）。不要按 ClassNameForDebug 找（没有）；也不要以为无调试名=无名字。
3. id 不连续：120313–121273 只有 30 段连续，跨度内缺 918 个 id（中间夹着 TPoolModel/TPoolElement/别的宏/generator）。必须按 class index 334 或类名过滤，绝不要按 id 区间列举。
4. 同名 PoolType 是两个不同类的字段：TMacroActionDescriptor_Attack.PoolType 取值 11/12/13（12 个教程对象，全部无 PoolModelList）；TPoolModel.PoolType 取值 2（28/84 个海上型池）。别把 2 填到 Attack，也别把 11–13 填到池；两者从来没有在同一 Attack 上共存（29 带池对象全部无 PoolType、12 有 PoolType 的全部无 PoolModelList、2 个两者都无）。
5. 三种形态不是漏填：29 个 PoolModelList 模式（GT1:28 + GT6:1）、12 个 PoolType 教程模式（GT1:9 + GT7:3）、2 个只有 GenerationType 的 Maintain 裸对象（120523 GT8、120570 GT4）。把裸对象“补全”成普通攻击、或给教程对象补池，都是改语义。
6. GenerationType 的跨类同值不等于同类：Attack 只用 1/4/6/7/8；2 只在 Capture（*_egalisateur）、3 只在 Test、5 只在 Defense、9 只在 Reco（Maintain 变体则常用 4）。4/8 的 *_Maintain* 命名是 Attack/AirStrike/Defense/Capture/Supply/Reco 共有的语义旁证（8=Maintain/已发射，4=Maintain_EvenNotLaunched/未发射也维持）；枚举成员名无官方字符串。
7. 缺省是常态而不是错误：只有 GenerationType 43/43；其余 fill 5%–95%（MaintainForever 2、PoolType 12、WithdrawalFactor 15、PoolModelList 29、LAS 35、NumberOfMacro 40、RatioMax 40、TargetSelection 41、ProdProperties 41）。Bool 只在 True 时写出（原版无 False）；不要为了“显式 False”去写。
8. 别把 RatioMax 与 LaunchASAP_RatioMin 的关系搞反：原版 35 对同时有值的对象全部 min ≤ max（min 0.1–1.0，max 1.0–4.0）。LaunchASAP_RatioMin 有社区证据=“兵力达到该比例才出发”，RatioMax 仅名字+分布推断；不要写 50 当 50%（范围是 0–1 的比例）。
9. 共享极重，改前先克隆宏：120523 Attack_Maintain 被 34 个槽/34 个生成器（16 策略）引用；120345 Attaque_attaque_ATK 30 槽/18 生成器（9 策略）；120570 Attack_Maintain_EvenNotLaunched 19/19（13 策略，12 可达）；120510 Attaque_attaque 16/11；120313 Attaque_Anywhere 10/4；120354 9/9；120445/120467 4 槽但只在 1 个生成器内各 4 次（119941 与 119943）；120585 4/4。直接改任何字段都会波及所有引用者。
10. 改池还会波及别的宏：120586–120590 各被 13 个 Attack 引用（120591 12）；120565、120566、120595、120596、120623–120626 各 2；120667 3；其余 1。TPoolModel 还被其他宏类共用；改元素（TypePriority/Price/Nb/...）还要克隆 TPoolElement（每个恰 1 父、335/335 非 top-level）。
11. 只看“被 generator 引用”还不够：还要看 generator 是否在策略图里及是否可达（按 Origine 门控假设）。92 个含 Attack 的生成器里：83 个在策略图、80 个门控可达；9 个不在任何策略图（121072、121073、121078、121085、121092、121109、121112、121113、121280）、12 个门控不可达（再加 120349、120351、120353）。全部 35 个被引用的 Attack 对象在门控假设下都可达；43 个策略里 39 个含 Attack（缺 120254=14×Test 反回归、121130=AI Tuto 1）。
12. 8 个 Attack 对象没有任何生成器入边：120980（Attaque_neutre）、120981（Attaque_neutre_DEF）、120987（Attaque_defense）、120988（Attaque_defense_DEF）、120989（Attaque_defense_ATK）、120992（Attaque_prev_conquete）、120993（Attaque_conquete_big）、121273（Attaque_Marine_legere）。其中 120980–120989 像一套 neutre/defense/attaque 变体（6 个中 5 个 0 入边）；120993 还带 MaintainForever=True。改它们看不到效果（除非场景脚本按名/ID 硬编码读）。
13. 不要数错：43 个对象、35 个被引用对象（8 个闲置）、160 个 GeneratorList 槽位、92 个不同生成器、130 个 (generator,Attack) 去重对、39 个策略、107 条 PoolModelList 引用、26 个池、14 种 tuple、15 个不同 ProdProperties tuple。GeneratorList 里同一宏重复不等于 NumberOfMacro（119956 里 120313×4、120076 里 120445×4，都是 NM=1；全类 39/40 是 NM=1，2 只在 121174）。
14. 教程对象不是普通遭遇战 AI 的模板：12 个 PoolType 对象只被 4 个教程类策略引用：经生成器 121140→121143（AI Tuto 2，3 个）、121152→121155（AI Tuto 3，3 个）、121166→121169（2 个）、121182→121185（4 个）；它们的 GenerationType 有 3 个 7，编号只有 11/12/13，没有 PoolModelList，且 121133–121138 全部 TS=1；不要拿它们当普通主攻模板。
15. EXE 反汇编与 NDF 的差异：基类注册函数 0x10742b0 注册了 GenerationType..MaintainDescriptor 十个字段（含 +0x45 的 MaintainDescriptor，NDF 里只有 Reco 写了 True）；Attack 的子类注册函数 0x1074150 只额外注册 TargetSelection(+0x48 enum)。NDF 的 Attack 声明属性不含 MaintainDescriptor。不要凭 RTTI 往 Attack 写 NDF 未声明的字段（写不进去/被忽略/加载失败未测）。
16. 它与单位级 TIAStratModuleDescriptor（TypeForPoolSelection/ComportementIAStrat 等）没有引用边，也不与 TCapturableModuleDescriptor 有关；它只碰整数索引与 TPoolModel。改 Attack 不会改 T-34 的任何武器/数值，只会改 AI 买什么、何时出发、是否撤退。
17. 字段缺失时的默认值未知：2 个裸对象只有 GenerationType；构造器默认值未追。NumberOfMacro 缺省时是 0 还是 1、LaunchASAP_RatioMin 缺省、RatioMax 缺省、WithdrawalFactor 缺省都未证（TATK-T1/T2/T5）。别把缺省当 0。
18. 浮点原值是 Float32：0.2 显示为 0.20000000298023224、0.3 为 0.30000001192092896、0.6 为 0.6000000238418579、0.8 为 0.800000011920929；写入 0.2/0.3/0.6/0.8 即可。值域只在 {0.1,0.2,0.3,0.4,0.5,0.6,0.8,1.0}，没有 0 或 >1 的 LAS。
19. Attack 没有任何独有声明属性：LaunchASAP_RatioMin/RatioMax/WithdrawalFactor 仅与 Defense 共享，TargetSelection 与 AirStrike/Test 共享，MaintainForever 与 Defense/Supply/Reco 共享；Capture 独有的 CaptureType/CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CommandUnitStayStill 在 Attack 上不存在；Duration 也不属于 Attack。
20. 有 9 个含 Attack 的生成器不在任何策略图、12 个门控不可达：若你只改一条策略，需要顺 generator→strategy 的共享链确认；同一生成器可以是多个策略的 FirstGenerator/Destination（见 TSequenceGenerator 深档）。本档的“可达”沿用其 Origine 门控假设，未实测。

## 8. 证据（evidence）

1. 数据 fingerprint：data/ndf/everything.ndfbin 1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR 路径。全部本轮只读重算。
2. 类身份：TMacroActionDescriptor_Attack = classes[334]，43 对象（按实例数 85/375，10 个宏类里第 2 多：Capture 50 > Attack 43 > Defense 22）；10 个声明属性 pid 1840 GenerationType、1841 ProdProperties、1842 PoolModelList、1843 LaunchASAP_RatioMin、1844 RatioMax、1845 WithdrawalFactor、1846 NumberOfMacro、1847 TargetSelection、1891 MaintainForever、1917 PoolType；对象里没有第 11 个属性、没有字符串。
3. 填充：GenerationType 43/43；ProdProperties 41；TargetSelection 41；NumberOfMacro 40；RatioMax 40；LaunchASAP_RatioMin 35；PoolModelList 29；WithdrawalFactor 15；PoolType 12；MaintainForever 2。值分布见 key_fields[*].distribution（与 schema_reference.json:27703 的 objects=43 / used 计数一致）。
4. GenerationType 分布 {1:37, 7:3, 4:1, 6:1, 8:1}；GT≠1 名单：4→120570 Attack_Maintain_EvenNotLaunched（裸），8→120523 Attack_Maintain（裸），6→121107 Defend_Sur_toute_la_ligne（PP [1]、TS2、PML [120565,120566]），7→121148 Attaque_T55s_SansRenforts、121162 Attaque_T62s_Tuto_4、121174 Tuto5_Premiere_Attaque_AT_Massifs（3 个教程）。
5. 形态分区：29 个 PoolModelList 模式（GT 1:28 + 6:1）；12 个 PoolType 模式（GT 1:9 + 7:3，全为教程/单机）；2 个裸 Maintain（120523 GT8、120570 GT4）。PoolModelList 与 PoolType 在所有 43 个 Attack 上严格互斥，从未同时出现。
6. 实例：43 个 ids 120313–121273，30 段连续、跨度内缺 918 个 id；43/43 TOPO 顶层，43/43 有唯一 EXPR 导出（全部 $/GFX/Everything/<name>，全库 15,874 条路径唯一）；0 个 ClassNameForDebug/_ShortDatabaseName，0 个字符串型属性。
7. 出边：PoolModelList → 107 条 ObjectReference，全为 TPoolModel（class index 346），26 个不同目标（26/84 池），14 种 tuple；重复 tuple 12 个 [120586..120591]（5 陆+1 海主攻）、2 个 [120565,120566]、2 个 [120595,120596]、2 个 [120623..120626]、2 个 [120667]；其余 9 个 tuple 各 1 个对象。无悬空/class index 不符；107 条之外没有别的 ObjectReference。
8. 入边：全库 ObjectReference 递归扫描后，指向 Attack 的边恰 160 条，全部来自 TSequenceGeneratorDescriptor_Wargame.GeneratorList（160/160）。35 个不同 Attack 对象被引用（8 个 0 入边，见下）；92 个不同生成器（152 个生成器里的 60.5%）；同生成器内 Attack 出现次数直方图 1:46、2:30、3:10、4:6（共 160）；按去重 (generator,Attack) 对 130 对；每生成器的不同 Attack 个数 1:62、2:24、3:4、4:2。
9. 生成器/策略可达（沿用 TSequenceGenerator 深档的 Origine 门控假设，未实测）：92 个含 Attack 的生成器里 83 个在策略图中、80 个门控可达、9 个不在任何策略图（121072、121073、121078、121085、121092、121109、121112、121113、121280）、12 个门控不可达（再加 120349、120351、120353）；35 个被引用的 Attack 对象全部可达（每个对象都至少有一个可达生成器引用）。含 Attack 的 39/41 个策略全部在可达集内；缺 Attack 的是 120254（0 transition、FirstGenerator 120500=14×Test 反回归策略）和 121130（AI Tuto 1）。
10. 共享 top：120523 34 槽/34 生成器/16 策略；120345 30/18/9；120570 19/19/13（可达 12 策略）；120510 16/11/7；120313 10/4/3；120354 9/9/6；120445 4/1/1；120467 4/1/1；120585 4/4/4；120474 2/1/1；120522 2/2/1；120539 2/2/2；120554 2/2/2。GeneratorList 内的重复（同 gen 4 次）见 119956/120076/120093/120485/121071/121182。
11. 8 个 0 入边 Attack：120980 Attaque_neutre、120981 Attaque_neutre_DEF、120987 Attaque_defense、120988 Attaque_defense_DEF、120989 Attaque_defense_ATK、120992 Attaque_prev_conquete、120993 Attaque_conquete_big、121273 Attaque_Marine_legere。其中 120980/120981/120987/120988/120989 这 5 个 TS=1；另 5 个 TS=1 是 120585 与教程 121133/121136/121138/121149；120993 是 MaintainForever 两个 True 之一。
12. 签名：43 个对象的完整属性签名 = 41 种；仅 2 对完全重复：[120445,120467] 与 [120981,120988]。其余 39 个签名各 1 个对象（见 property_signature_groups）。
13. T-34 闭包：从 Unit_T34_85M #19914 做 ObjectReference BFS = 295 对象 / 107 类；TMacroActionDescriptor_Attack=0、TMacroActionDescriptor_*=0、TSequenceGeneratorDescriptor_Wargame=0；data/editor/project.json 也 0 条。
14. EXE（只读，pefile+capstone）：安装版 WarGame3.exe 30,103,040 B，SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE（与 data/orig/WarGame3.exe.orig 相同）。RTTI：re_rtti.txt:11985 TMacroAction_Wargame、12005 TMacroActionDescriptor_Wargame、12006 TMacroActionDescriptor、12024 TTreeGenerator_MoveAndAttack、12025 TMacroActionDescriptor_Attack、12026 TMacroAction_Attack、12039 TTreeGenerator_GroupAttackSafely、12063 TTreeGenerator_AttackSafely、12064 TTreeGenerator_AttackSafelyMarine；枚举 trait：11908–11909 TTargetSelectionType、11912–11913 TMacroActionGenerationType、11914–11917 TProdProperty（evector）；12100/12103/12104 FastAndDumb 读写字段。
15. EXE 注册（capstone）：基类注册函数 VA 0x10742b0 注册 10 个公共字段——GenerationType +0x0c(enum)、ProdProperties +0x10(vector)、PoolModelList +0x20(vector)、PoolType +0x30、LaunchASAP_RatioMin +0x34、RatioMax +0x38、WithdrawalFactor +0x3c、NumberOfMacro +0x40、MaintainForever +0x44、MaintainDescriptor +0x45；Attack 的类描述符构造函数在 0x1046e20–0x1046e6d（存到 0x2058cd4），其子类注册函数 0x1074150 只多注册 TargetSelection +0x48（enum，字符串 VA 0x19f45d0）。AirStrike 的注册函数是 0x1074120（同样 TargetSelection +0x48）、Test 的是 0x1074240（TestType +0x48、TargetSelection +0x4c）、Reco 的是 0x1074210（MaxNumberOfReco +0x48）——同名 TargetSelection 是多个子类各自的字段。
16. EXE 字符串：Attack 类名 VA 0x19f46c4；紧邻有 B_FL_IAATK(0x19f46e4) 与法语调试串 0x19f46f0 “Mission terminée, les unites restantes ne permettent pas d'attaquer a nouveau, et pas le droit aux renforts”（任务结束：剩余单位不能再进攻、也没有增援权利）；基类属性名块 0x19f5168–0x19f51f8；基类公共调试串 0x19f5210 “Le mission tag n'a pas pu être déterminé. La mission ne pourra pas produire.”、0x19f5260 “Impossible d'obtenir les unites (deck vide?)”、0x19f5290 “Impossible de produire l'unite de commandement”、0x19f52c0 “Le deck est vide, impossible de produire assez d'unite pour faire la mission”、0x19f5310 “Toutes les unites sont mortes et il n'y a ni production infinie, ni renfort”。这些只证明宏会生产单位并在牌组/增援/任务标签等条件失败时报错，不是函数级数据流。
17. 兄弟类对照（数据重算）：10 个 TMacroActionDescriptor_* 共 193 对象；Attack 43 个/10 属性；193→GeneratorList 总 1,054 项，Attack 160（第 3 多，Capture 266、AirStrike 246）；含 Attack 的生成器 92。共享声明：LaunchASAP_RatioMin/RatioMax/WithdrawalFactor 仅 Attack+Defense；TargetSelection=Attack+AirStrike+Test；MaintainForever=Attack+Defense+Supply+Reco；PoolType=6 个类；ProdProperties=9 个（除 Wait）。Attack 无独有字段。
18. 跨类 GenerationType 值域：1 全部类；2 只在 Capture；3 只在 Test；4/8 多类是 *_Maintain*；5 只在 Defense（Defense_defense_DEF/ATK）；6 只在 Attack（Defend_Sur_toute_la_ligne）；7 多类（Attack 教程、Capture 分区/教程、Deploy/Wait 全部、AirStrike Strike_neutre、Defense_mode_eco）；9 只在 Reco。以上为分布+导出名的相关，非官方枚举名。
19. 社区/手册：Steel Division: Normandy 44 Modding Manual 的 AI 节（Eugen Systems）：“An artificial intelligence is called strategy. The AI navigates from one TSequenceGeneratorDescriptor to another depending on TIAGeneralStrategyTransition. A TSequenceGeneratorDescriptor describes the AI's priorities while it is active. MacroAction behavioral descriptors used in the Generators are located in GameData/Gameplay/Skirmish/SkirmishMacros folder. The required units for each action are described in TPoolModel objects which are freely modifiable.”（搜索索引摘要；URL 2026-12-21 fetch 404）。Steam「Adjusted Battle AI」讨论的 Q&A：“LaunchASAP_RatioMin can be used for AI to gather mission related units and then start moving those only after they have spawned…stay somewhere near the spawn area and wait until the % of units are there and only then will launch the mission.” / “Put LaunchASAP_RatioMin to 1.0 … you should see only tanks spawning one by one and then start moving forward only after all are there.”（搜索索引摘要；页面直接 fetch 超时）。
20. 查无：对 TMacroActionDescriptor_Attack、TMacroActionGenerationType、TProdProperty、LaunchASAP_RatioMin、RatioMax、WithdrawalFactor、MaintainForever、NumberOfMacro、TargetSelection 的 web_search 未找到 Wargame 专页或枚举成员表；archive/research/WGRD-Mod-Toolkit-src 的 parameters/units.md、decks.md、index.md 无这些字段；rd_mod-src development/docs 与 docs/modules/05-identity-logic.md、00-overview.md 只到 TIAStratModuleDescriptor 层，没有本类；ResidentMario Wargame_Internal_Values_Manual.tex 的 TIAStratModule 只一句“hard-coded numerical references”，无宏字段。

## 9. 来源（sources）

- docs/modules/DEEP_PLAN.md §2（L27–48 深度档案字段）与 §3（只读边界/1–2 类）
- data/reports/schema_reference.json:27703–27924（TMacroActionDescriptor_Attack：objects 43、10 props、fill；本次重算一致）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65…dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 15,874 条 EXPR 路径；只读 core/ndf.py 全量解析）
- docs/UNIT_SCHEMA.md:346（TMacroActionDescriptor_Attack 43 / 10）；docs/NDF_DATA_GRAMMAR.md:59,79（ObjectReference/类型硬规则）；docs/UNIT_AUTHORING_GUIDE.md:229（IAStratModule 槽位）；docs/UNIT_AUTHORING_GUIDE.md §4（克隆/拼装流程）
- docs/modules/05-identity-logic.md:19,181–196（旧浅档 TIAStratModuleDescriptor；grep MacroAction/Attack/PoolModelList 0 命中）；docs/modules/00-overview.md（同 0 命中）
- docs/modules/deep/TPoolModel.json & TPoolModel.md（84 池 / 335 元素 / 249 宏引用；Attack 29 宏/107 refs/26 池/14 tuple；ATK01–05 与 Attaque_Marine 等池名）
- docs/modules/deep/TPoolElement.json & TPoolElement.md（335 元素、6 字段、ΣPrice×Nb、TypePriority 70 项表）
- docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json & .md（152 生成器 / 1,054 项 / 163 宏；Attack 43 objects/35 used/160 occurrences；152→92 生成器；strategy_table/reachable）
- docs/modules/deep/TMacroActionDescriptor_Capture.json & .md（兄弟类 50 个：33 PoolModelList + 14 PoolType + 3 Maintain；catalog 对照、同名字段与共享表）
- docs/modules/deep/TIAStratModuleDescriptor.md（TIAStratModuleDescriptor 与 TypeForPoolSelection 数据链；T-34 #34723 TypeForPoolSelection=21）
- archive/shelved/reverse_engineering/re_rtti.txt:11908–11917,11985,12005–12006,12024–12026,12039,12063–12064,12100–12105（TMacroActionGenerationType/TTargetSelectionType/TProdProperty/TMacroActionDescriptor_Attack/TMacroAction_Attack 等）
- WarGame3.exe（安装版 = data/orig/WarGame3.exe.orig；30,103,040 B；SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE）；只读 pefile+capstone：0x10742b0 基类注册、0x1074150 Attack 子类注册、0x1046e20 类描述符构造；字符串块 0x19f46c4–0x19f5310
- archive/shelved/bigmek_data/schema/class_schema_all.json（旧统计：TMacroActionDescriptor_Attack 43 objects / 10 properties）；archive/shelved/projects/editor/zh_labels.json:1639（“动作描述符攻击”，自动标签不可靠）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md、decks.md、index.md（grep 本类/字段 0 命中）；archive/research/rd_mod-src/development/docs/DATA_MODEL.md:78（IAStratModule 只到 4,454 descriptor 层）；rd_mod docs 其余 0 命中
- https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf（Eugen · Steel Division: Normandy 44 Modding Manual，AI 节；经 web_search 摘要读到；2026-12-21 直接 fetch 返回 404）
- https://steamcommunity.com/workshop/filedetails/discussion/3045754605/4343229540500480648/（Steam Workshop“Adjusted Battle AI”讨论 Q&A：LaunchASAP_RatioMin 的集结/出发解释；经 web_search 摘要读到，直接 fetch 超时）
- https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex（TIAStratModule 节只有一句，无宏字段；本轮下载后 grep）
- 2026-12-21 web_search："TMacroActionDescriptor_Attack" / "TMacroActionGenerationType" / "TProdProperty" / "LaunchASAP_RatioMin" / "WithdrawalFactor" / "NumberOfMacro" / "MaintainForever" / "RatioMax" → 无 Wargame 专页；仅上列 SD44 手册与 Steam 讨论相关
- 本轮只读脚本：%TEMP%\wrd_deep\a1..a9.py、agg.py、dis1–3.py、xr1–2.py、build_attack_json.py、build_attack_md.py（临时未入库）

## 10. 实验规格（tests；全部 not_run，未启动游戏）

| id | 做什么 | 结果 |
|---|---|---|
| `TATK-T1-launchasap-ratio-min` | 验证 LaunchASAP_RatioMin = 任务单位集结比例门槛（社区说法）。以 120313 Attaque_Anywhere（PML [120565,120566]、LAS 0.4）或 120510 为模板；在只被 1 个策略引用的生成器（如 120076=4×120313 或 120405）里克隆宏后把它换成克隆体。A 原版 0.4；B LAS=1.0；C LAS=0.1；D 删掉 LAS。固定地图/难度/种子各 ≥3 局，记录首个单位出生到第一次前进指令的时间、出生点与前进起点差、是否等全部到齐。判读：B 明显等到齐才动、C 更早 → 证实社区说法；D 可读缺省。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T2-ratiomax-range` | RatioMax 是否与 LaunchASAP_RatioMin 构成同一 ratio 的上下界 / 是否控制停止生产。克隆 120313（RM4.0/LAS0.4）→ A 原版；B RM=1.0；C RM=0.5；D RM=0.1（<LAS，非法序）；另克隆 120345（RM4.0/LAS0.5）→ RM=2.0、0.5。固定种子 ≥3 局，记录生产的单位总价/数量、是否停止生产、出击时兵力与约 RM 的关系、是否卡死/报错。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T3-targetselection-1-vs-2` | TargetSelection 1 与 2 的差别。克隆 120313（TS2）→ TS1；也可克隆 0 入边的 120980/120981（TS1）→ TS2 插进生成器 119956。固定地图/种子≥3 局，记录首次进攻的目标点/路线、优先交火对象（据点守军/无装甲/指挥车等）、占领的区名与时间。判读：若 1 总去同一类目标而 2 随地图/敌情变 → 1/2 是选择策略而非强度。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T4-generationtype-maintain` | GT 4/8/6/7 的行为含义。A：把 120313 克隆体 GT 1→4 或 8 并删除其余字段（变成 Maintain 裸对象），放进 119956 的一个 Attack 槽；B：把 120523（GT8 裸）或 120570（GT4 裸）放进 119956；C：把 121107（GT6 Defend_Sur_toute_la_ligne，带 [120565,120566]）放进 119956 的 Attack 槽。固定局势≥3 局，记录：是否还有新攻击发起、既有攻击是否续命、单位是否重新编组/撤回、生成器是否推进。判读 4=未发射也维持、8=已发射才维持、6=整线防御（若命名可信）。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T5-withdrawalfactor` | WithdrawalFactor 的方向/阈值。克隆 120313（WF0.2）→ A 原版、B WF0.4、C WF0.1、D 删 WF；克隆 120345（WF0.4）→0.2。固定种子/地图≥3 局，记录停火撤退的时间、撤退时剩余单位比例/血量/弹药、任务失败或结束的时点。判读：0.2→0.4 更早撤（损失 20% vs 40%）还是更晚撤？D 显示缺省。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T6-numberofmacro` | NumberOfMacro 是否=同时生成的攻击宏份数。克隆 120313（NM1）→ NM2/NM3（可参照 121174 的 NM2）；另以 119956 含 4×120313 为对照，把其中 4 项换成一个 NM=4 的克隆体。固定种子≥3 局，记录同时发起的进攻方向/目标区数、单位是否分成几股、是否超过 NumberOfMacro 限制。判读 NM 与列表重复是否等效。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T7-maintainforever` | MaintainForever 是否让攻击宏在达成后继续存在。克隆 120313 加 MaintainForever=True（参 120522 Attaque_conquete / 120993 Attaque_conquete_big）；在能占区的地图（conquest/策略 121068 或 119951 的空间）比较：目标区夺下后是否还会停止/重新调兵、是否继续守、任务日志是否结束。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T8-pooltype-presets` | PoolType 11/12/13 是否=教程场景预置池。用 AI Tuto 2（策略 121143）三个 Attack 121133/121136/121138（PT 11/12/13）互换号码（0/11/12/13）看采购兵种改变；再把 121133 克隆体（只留 PoolType 11）放到普通生成器 119956 的 Attack 槽，看是否解析出单位/报错。Tuto 3/4/5 交叉验证 11/12/13 是否随场景变。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T9-prodproperties` | ProdProperties 各元素含义。克隆 120313（[2,4,6,8]）→ A 原版；B [1]；C [2]；D [2,8]；E 删掉/空表；另克隆 121107（[1]）→[2,4,6,8]。固定种子≥3 局，记录采购的单位类型/数量是否改变、任何“不能生产”之类日志（EXE 有 “Le deck est vide…/Toutes les unites…” 疑似对应）。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T10-poollist-mode-mutation` | PoolModelList 顺序/长度/成员语义。克隆 120313 的池列表（[120565,120566]）→ A 原版；B 换主攻 [120586..120591]；C 只留 120565；D 对调两项；E 追加第 3 项（克隆 120586 池或复用 120667）；F 空表。配 TPoolModel 深档 TPM 测试，记录采购兵种构成/数量与是否报错。 | not_run（未启动游戏；仅实验规格） |
| `TATK-T11-unused-objects-revive` | 8 个 0 入边 Attack（120980、120981、120987、120988、120989、120992、120993、121273）是废弃还是备用？把每个克隆/原对象分别放入 119956 的第 2 个 Attack 槽（每次只换 1 个），固定种子≥3 局，看是否执行、与在役同名变体（120313/120510 等）行为差异；特别看 120993（MaintainForever=True）。若可行，它们可当现成题库。 | not_run（未启动游戏；仅实验规格） |

## 11. 未知项（open_questions）

1. TMacroActionGenerationType 的成员名/官方语义：EXE 只有 RTTI 类型名与 trait；NDF 无枚举对象；字符串里无成员名。Attack 的 1/4/6/7/8 目前按导出名解释为 常规 / Maintain_EvenNotLaunched / Defend-Sur_toute_la_ligne / 教程或分区脚本 / Maintain；其中只有 4/8 的 *_Maintain* 对应很硬，6/7 更像是按数据分布的猜测。0/2/3/5/9 在 Attack 从未出现。
2. ProdProperties（TProdProperty）的 1/2/4/6/7/8 各是什么？为何 Attack 的典型是 [2,4,6,8]、Capture 是 [1,6]、AirStrike/Deploy 是 [1]、Test 是 [1,7]？它与单位的“可生产/可用性/属性标签”是什么关系？为何 121107 和 121179 是 [1]？
3. TargetSelection（TTargetSelectionType）1 与 2 的具体差别：选最近/最弱/目标区守军、按价值/威胁排序，还是“是否允许换目标”？1 的 10 个对象恰好多是“neutre/defense/attaque”组与教程，这是否说明 1 是脚本/测试选择？
4. RatioMax 的精确算法：与 LaunchASAP_RatioMin 是否同一 ratio（为何 35/35 min≤max）？是停止生产、最大超量、允许的兵力/需求比，还是与 NumberOfMacro 相乘？缺省时（3 个对象）为何无它？
5. LaunchASAP_RatioMin 虽得到社区旁证（等兵到齐百分比），但该说法是否直接对 WGRD 的这一字段、是否对所有宏类都一样、分母是什么（数量/价格/池的 ΣPrice×Nb？）没有代码级证据。0.1 的 120498 与 1.0 的教程 121161/121162 实际怎么动，需要 TATK-T1。
6. WithdrawalFactor 的方向、公式与缺省：0.2/0.25/0.3/0.4/0.1 是“损失达到这个比例就撤”还是“至少保留这个比例”还是士气/血量阈值？只 Attack/Defense 有它，是否说明它专属于“进攻-防御”类主动任务？为何 28/43 不写？
7. NumberOfMacro 的语义：一个描述符生成几支“攻击宏”？与 GeneratorList 里的重复项（119956 里 120313×4；120076 里 120445×4）是乘数还是替代？为什么 39/40 是 1、只有教程 121174 是 2？缺省（3 个）是 0 还是 1？
8. MaintainForever 的真实含义：不结束任务 / 不撤销编组 / 永远保持进攻状态？为什么只有 120522 Attaque_conquete 与 120993 Attaque_conquete_big 为 True？与 120523 Attack_Maintain（GT8）和 120570 Attack_Maintain_EvenNotLaunched（GT4）两个“维持”对象是什么关系（名字都像 Maintain）？
9. PoolType 11/12/13 到底指向什么：教程场景里（Tuto 2：neutre=11、defense=12、attaque=13）是预置兵种池编号？还是全局的 PoolType 枚举子域？为什么 Attack/Defense 用 11–13、Capture 用 31–34、Supply 61、AirStrike 81–82、Deploy 1？TPoolModel.PoolType 的 2（海）是否与它们无关？
10. PoolModelList 与 PoolType 为什么严格互斥：引擎是不是在生成时按“有列表用列表、无列表用预设码”分支？同时写两个谁会赢？两者都没有（除 Maintain 外）是否等于不生产？3 个缺 NumberOfMacro 的（120523、120570、121107）与缺 LAS 的 8 个是不是走不同的代码路径？
11. 缺省属性的构造默认值：2 个裸对象只有 GenerationType；RatioMax/LAS/WithdrawalFactor/NumberOfMacro/ProdProperties/TargetSelection 缺省时引擎按什么值算？EXE 只追到字段偏移，没有构造函数的默认值。Test 全 TS=2、Capture 的 Gen2 也没写 NumberOfMacro——这些很可能就是默认值，但未证。
12. 8 个原版 0 入边对象是遗留还是未来内容：8 个 0 入边（包括一套 Attaque_neutre/defense 变体与 120993 Attaque_conquete_big）为何没有生成器？它们都 top-level 且有 EXPR 名；是旧版本、被场景/教程脚本按名硬编码读，还是可安心复用的模板？
13. Attack_Maintain（120523）34 个槽/34 个生成器、Attack_Maintain_EvenNotLaunched（120570）19/19 的使用面怎么解释：它们是每张生成器清单里“保持现有攻击”的通用占位符吗？同时出现 34 次说明它不是“一招鲜”，而是状态机里的 keep-alive 指令——但机制无代码证据。
14. 120523/120570 是“裸对象”这件事是否意味着引擎在生成前先看 GenerationType：4/8 走 maintain 分支、忽略其它字段？如果是，给普通 Attack 把 GT 改成 4/8 会不会把它变成 maintain 而不再生产？还是引擎按类先走 Attack 分支？
15. 为什么有些生成器把同一 Attack 写 4 次（119956 的 120313×4；120076 的 120445×4…）？这是“四个波次”还是“权重”？与 NumberOfMacro=1 的关系是什么？生成器深档把 GeneratorList 解释为 priorities（SD44 手册）而非严格序列，这一点与重复项的解释未统一。
16. EXE 基类注册的 MaintainDescriptor(+0x45) 在 NDF 的 Attack 声明里不存在（只有 Reco 写了 True 3 个）。如果在 Attack 实例上强行写 MaintainDescriptor 会被忽略/报错/生效吗？它与 MaintainForever 的区别是什么？
17. 41 个策略中 120254（14×Test）与 121130（AI Tuto 1）没有 Attack；这些策略是否真的不进攻？AI Tuto 1 的生成器 121126/121127 里是什么宏，为什么没有 Attack？6 个没有 StrategyName 的策略（119951、121068、121070、121169、121185、120254）是不是脚本/教程专用？
18. 160 条含 Attack 的引用全部来自 GeneratorList；有没有 EXPR 名硬编码/场景脚本/存档可以读这些对象？静态图之外是否存在对 8 个未用对象的读取路径？克隆的新 Attack 是否需要 EXPORT 名才被 AI 接受？
19. 运行时语义的终极验证：字段由 TMacroAction_Attack 或 TTreeGenerator_MoveAndAttack/AttackSafely/AttackSafelyMarine 的哪段代码读取、何时读取（生成前/每 tick）、改后是否要重新开遭遇战/重算策略；RTTI 只给了类名，没有函数级数据流。
20. T-34 的单位级 TypeForPoolSelection=21 与 Attack 池里的 TypePriority 21（主池 120565 的 #120692 第 4 位等）是同一张 TEnumUnitTypeForPool；把 Attack 的池换成含 21 的池是否真能让 AI 多买 T-34、与 TIAStratModuleDescriptor 的 ComportementIAStrat 等约束谁优先，仍未测。
21. RatioMax 与 LaunchASAP_RatioMin 在 Defense 也出现、且 Defense 的 RM 有 6.0；Across-class 的算法是否一致？两个类共用一套代码还是按类另算？

## 12. 复核步骤（reproduction）

- 1) core/ndf.py load data/ndf/everything.ndfbin（只读）；按 class index 334（或 n.classes.index('TMacroActionDescriptor_Attack')）过滤 43 个对象；用 n.properties 把 pid 1840..1917 映射到名字，raw props 即得到本档 field_distributions。
- 2) 入边：递归展开所有对象的 T_LIST / T_MAPLIST / T_MAP / T_OBJECTREF（T_MAPLIST 项是 (key, value) 对），对 target id ∈ 43 的引用收集 source class/property/path；得到 160 条 GeneratorList 边，source 92 个。
- 3) 出边：遍历 43 个对象的 PoolModelList 项，读 ObjectReference 第一字段 target id 与第二字段 class index（346）；统计 107 条 / 26 池 / 14 tuple。
- 4) EXPR：n.sections['EXPR'] 原始树，节点 u32 token、u32 oid、u32 count；子节点偏移 = 当前偏移 +12 + relative；字符串表为 n.trans；oid != 0xffffffff 即导出；43 个 Attack id 全有唯一 $/GFX/Everything/<name>。
- 5) 生成器/策略可达：读 data/modules/deep/TSequenceGeneratorDescriptor_Wargame.json 的 instances（strategy_ids / in_strategy_graph / reachable_strategy_ids）与 strategy_table（41）；把 attack 的 generator_ids 连接上去。
- 6) EXE：只读 pefile+capstone（archive/shelved/tools_legacy/re_pe.py）与 archive/shelved/reverse_engineering/re_xrefs.pkl；反汇编 0x10742b0、0x1074150、0x1074120、0x1074210、0x1074240、0x1046e20；字符串偏移经 off_to_va 转 VA。
- 7) 本档生成脚本：%TEMP%\wrd_deep\agg.py → agg_instances.json → build_attack_json.py / build_attack_md.py。所有数字均可用上述步骤独立复算。

---

*dossier_author: `deep-macro-attack` · updated: 2026-12-21 · 只写 data/modules/deep/TMacroActionDescriptor_Attack.json + docs/modules/deep/TMacroActionDescriptor_Attack.md；未启动游戏、未改任何 NDF。*
