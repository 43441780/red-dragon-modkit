# TMacroActionDescriptor_Supply · 宏动作描述符·补给（战略 AI）

> 状态：**needs_test** · 置信度：**推测**
> 
> 结构/计数/引用/EXPR 命名/池链/EXE 类级注册 = 确定（2026-12-21 对 data/ndf/everything.ndfbin 与 data/orig/WarGame3.exe.orig 只读重算）；『Supply 让 AI 生产/维持补给单位』『GT4=维持型』『MaintainForever=一直保持』『PoolType 61=教程预设池』= 强推断（名字、TypePriority 枚举名、RTTI 的 ManageSupply 类名、专属调试串）；字段精确运行时语义未实测。从未启动游戏，tests 全部 not_run。
> 
> 机器可读版：[`TMacroActionDescriptor_Supply.json`](../../../data/modules/deep/TMacroActionDescriptor_Supply.json) · 上游/平行：[TSequenceGeneratorDescriptor_Wargame](TSequenceGeneratorDescriptor_Wargame.md)（GeneratorList/策略图）、[TMacroActionDescriptor_Attack](TMacroActionDescriptor_Attack.md)、[TMacroActionDescriptor_Capture](TMacroActionDescriptor_Capture.md)、[TMacroActionDescriptor_Defense](TMacroActionDescriptor_Defense.md)、[TMacroActionDescriptor_AirStrike](TMacroActionDescriptor_AirStrike.md)、[TMacroActionDescriptor_Wait](TMacroActionDescriptor_Wait.md)、[TMacroActionDescriptor_Test](TMacroActionDescriptor_Test.md)、[TMacroActionDescriptor_Deploy](TMacroActionDescriptor_Deploy.md)、[TPoolModel](TPoolModel.md)、[TPoolElement](TPoolElement.md)
> 
> 数据：`data/ndf/everything.ndfbin` 1,578,004 B / SHA-256 `6B829A65…9DC2C8`（126,019 对象 / 375 类 / 1,996 属性 / 30,258 TOPO / 15,874 EXPR，路径全唯一）；`data/orig/WarGame3.exe.orig` 30,103,040 B / SHA-256 `FE70E785…ECDE`。只读，未启动游戏。

## 一句话

TMacroActionDescriptor_Supply 是战略 AI 的「补给」宏动作描述符：10 个对象（全部顶层、全部有唯一 EXPR 名 Supply*、6 个声明字段）；只被 TSequenceGeneratorDescriptor_Wargame.GeneratorList 的 132 个槽（113/152 个生成器、6/10 个对象、35/41 个策略）引用。6 个常规对象用 PoolModelList→7 个补给兵种池（TypePriority=Supply/ArmSupply/NavalSupply/SupplyHeli）且 MaintainForever=True；120571 Supply_Maintain（78 槽）与 120999 Supply_Maintain_DEF（3 槽）只写 GenerationType=4；2 个 Tuto PoolType=61 对象和 Supply_defense/attaque 共 4 个 0 入边；T-34 闭包 0 命中。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / 位置 | `TMacroActionDescriptor_Supply`，class index **336**（375 类之一）；按实例数 **138/375**；10 个宏类里对象数第 8 大（Capture 50 > Attack 43 > Defense 22 > AirStrike 19 > Wait 17 > Test 14 > Deploy 13 > **Supply 10** > Reco 4 > Harass 1） |
| 声明属性（全部） | **6** 个：`GenerationType` (pid **1852**, Int32)、`ProdProperties` (1853, List)、`PoolModelList` (1854, List)、`NumberOfMacro` (1855, Int32)、`MaintainForever` (1856, Bool)、`PoolType` (1918, UInt32) |
| 实例 | **10**：120315, 120455, 120540, 120555, 120571, 120990, 120994, 120999, 121164, 121175；id 不连续（跨度 861、缺 851）；**10/10 TOPO 顶层** |
| 名字 | 无 `ClassNameForDebug` / `_ShortDatabaseName` / 任何字符串；**10/10 有唯一 EXPR 导出名** `$/GFX/Everything/Supply*`（全库 15,874 条 EXPR 唯一） |
| 填充分布 | GenerationType 10/10；ProdProperties 8/10；PoolModelList 6/10；NumberOfMacro 8/10；MaintainForever 6/10；PoolType 2/10——8 种完整属性签名 |
| 值分布 | GT `1×8, 4×2`；PP `[2,6]×8`；NM `1×8`；MF `True×6`；PoolType `61×2`；PML 6 个（长度 2×4、1×1、3×1） |
| 出边 | **12** 条 ObjectReference → **7** 个 `TPoolModel` → 7 个 `TPoolElement`（每池 1 个）；6 条 PoolModelList tuple；无其它边 |
| 入边 | **132** 个 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 槽位 → **113/152** 个生成器 → **6/10** 个 Supply 对象（114 个去重 (generator,Supply) 对）；**35/41** 个策略含 Supply |
| 共享 | **120571 Supply_Maintain**：78 槽 / 78 生成器 / 30 静态策略（29 门控可达）；**120315 Supply_neutre**：44 槽 / 29 生成器 / 28 策略；其余 4 个在用对象各 2–3 槽 |
| 可达（Origine 门控假设） | 113 个含 Supply 生成器：102 在策略图、**97** 可达、11 不在任何策略图、16 不可达（含上述 11）；116/132 槽在可达生成器；35 个策略在类级别都可达（121070 只到 120315，不到 120571） |
| T-34 | 闭包 **295** 对象 / 107 类：Supply=0、任何宏=0、generator=0、TPoolModel=0；`data/editor/project.json` 0 命中 |
| EXE | RTTI：`TMacroActionDescriptor_Supply` (12043)、`TMacroAction_Supply` (12044)、`TTreeGenerator_ManageSupply` (12045)、`TTreeGenerator_ManageSupplyUnit` (12074)、`TTreeGenerator_ManageHelicoIdleToSupply` (12069)；基类注册 `0x10742b0` 的 10 个字段；Supply **没有额外子类字段注册**；专属调试串 `La mission de supply s'est terminée (toutes les untiés mortes?)` |
| 数据指纹 | `everything.ndfbin` 1,578,004 B；SHA-256 `6b829a65…9dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR |

**最容易记错的数**：**10** 个对象；**6** 个被引用（**4** 个 0 入边）；**132** 个 GeneratorList 槽（不是对象数）；**113** 个生成器；**114** 个去重 (generator,Supply) 对；**35/41** 个策略；**102/97** 个生成器在策略图/可达；**6** 个声明属性；**8** 种完整签名；**7** 个池、**12** 条出边、**6** 种 tuple；**2** 个 GT4 裸对象、**6** 个 MF=True、**2** 个 PoolType 61；**0** 个槽在 index 0、**32** 个在末位。

## 2. 它做什么（机制 + 证据链）

```text
TIAGeneralStrategy (41).FirstGenerator / TIAGeneralStrategyTransition (260).Origine|Destination
   └─ TSequenceGeneratorDescriptor_Wargame (152).GeneratorList (1,054 项；Supply 132 项 / 12.52% / 113 个生成器)
        └─ TMacroActionDescriptor_Supply (10; 6 在用)
             ├─ GenerationType (Int32)：1×8、4×2   ← 宏族共享枚举 TMacroActionGenerationType
             ├─ ProdProperties (List<int>)：[2,6]×8        ← 6 个非 Maintain 对象全同
             ├─ PoolModelList (List<ref>): 6 对象 → 12 条 → 7 个 TPoolModel → 7 个 TPoolElement
             │      └─ TypePriority：13 ArmSupply / 57 NavalSupply / 62 Supply / 64 SupplyHeli
             ├─ NumberOfMacro (Int32)：1×8
             ├─ MaintainForever (Bool)：True×6
             └─ PoolType (UInt32, 教程预设)：61×2（2 个 0 入边 Tuto 对象）
```

TMacroActionDescriptor_Supply 属于战略 AI（IAStrat）的 10 个 TMacroActionDescriptor_* 宏动作描述符之一（全族 193 个对象，Supply 10 个），只出现在 TSequenceGeneratorDescriptor_Wargame.GeneratorList（1,054 项）中，充当「补给/维持补给单位」的宏动作条目（132 槽，占 12.52%）。数据链：TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition.Origine|Destination → TSequenceGeneratorDescriptor_Wargame（152）→ GeneratorList → 132 个 Supply 槽（113 个生成器、35/41 个策略）→ 6 个在用 Supply 对象；无任何其它类引用它。6 个常规对象经 PoolModelList 引用 7 个 TPoolModel（12 条边、6 种 tuple），池内 TPoolElement.TypePriority 全是补给兵种类别（62 Supply、13 ArmSupply、57 NavalSupply、64 SupplyHeli）并设 MaintainForever=True；另 2 个对象只写 GenerationType=4（120571 Supply_Maintain、120999 Supply_Maintain_DEF，无池无数字），2 个教程对象用 PoolType=61（121164/121175，均 0 入边）。EXE 的 RTTI 有 TMacroAction_Supply 与 TTreeGenerator_ManageSupply / TTreeGenerator_ManageSupplyUnit / TTreeGenerator_ManageHelicoIdleToSupply，且 TMacroAction_Supply 的专属调试串为「La mission de supply s'est terminée (toutes les untiés mortes?)」—— 所以最合理的读法是：AI 在 GeneratorList 中列入该宏时，会从指定的补给兵种池生产/维持补给单位（补给车、装甲补给、补给舰、补给直升机），而不是给单位回补给的模块。此为强推断，运行时精确行为未实测。

**要点（逐条证据）**

- **不是单位模块**：没有 `ControllerName` / `InitStage` / `Selection` / `Default` / `_ShortDatabaseName` / `ClassNameForDebug` / 字符串。`Unit_T34_85M #19914` 的 BFS 闭包（295 对象 / 107 类）里 Supply=0、任何 `TMacroActionDescriptor_*`=0、generator=0、TPoolModel=0；`data/editor/project.json` 也 0 命中。只能在表编辑器 / NDF 脚本的 `GeneratorList` 里找到它。
- **类型名/树名直接指向“补给单位管理”**：7 个元素的 `TypePriority` 索引解码为 `TEnumUnitTypeForPool` 的 **62 Supply、13 ArmSupply、57 NavalSupply、64 SupplyHeli**（4 个全是补给类别）；EXE RTTI 有 `TTreeGenerator_ManageSupply`、`TTreeGenerator_ManageSupplyUnit`、`TTreeGenerator_ManageHelicoIdleToSupply`；Supply 专属调试串是 `La mission de supply s'est terminée (toutes les untiés mortes?)`（“补给任务结束（所有单位都死了？）”）。
- **两类在用形态**：6 个常规对象（`Supply_neutre` / `Supply_neutre_T_BvD` / `Supply_Mixte` / `Supply_Marine` / 未用的 `Supply_defense` / `Supply_attaque`）带完整 `PoolModelList` + `MaintainForever=True`；2 个 `*Maintain*` 对象（120571、120999）只有 `GenerationType=4`。前者像是“**从池里持续买/维持一支补给队**”，后者像是“**对已有补给任务做维持**”——但两者谁负责什么未实测。
- **2 个教程预设对象**（121164 Tuto_4、121175 Tuto_5，`PoolType=61`）与所有 `PoolModelList` 对象严格互斥，且都 **0 入边**；原版教程 4 的生成器 121166 没有 Supply，教程 5 的 121182 实际用 120571 而非 121175。它们更像遗留/未接线模板。
- **EXE / RTTI 只到类级**：`TMacroAction_Supply` 的类描述符构造在 `0x1047200`（类名 VA `0x19f4ee0`、类静态指针 `0x2058d08`、工厂 `0x1067350` 分配 0x48 B、vtable `0x19f4e10`）；没找到只写 `[0x2058d08]` 的子类字段注册函数；基类 `0x10742b0` 注册 10 个字段，Supply 的 NDF 只用其中 6 个。
- **社区框架（SD44 官方 AI 手册）**：*“The AI navigates from one TSequenceGeneratorDescriptor to another depending on TIAGeneralStrategyTransition… Most MacroActions control unit groups with specific objectives (attack, defend, etc.). The required units for each action are described in TPoolModel objects which are freely modifiable.”* —— 与我们的 `GeneratorList → 宏 → TPoolModel` 数据链一致；无 Supply 字段级说明。

### 2.1 数据链（已核实）

`TIAGeneralStrategy.FirstGenerator` / `TIAGeneralStrategyTransition.Origine|Destination`（41 策略、260 transition）→ `TSequenceGeneratorDescriptor_Wargame`（152）→ `GeneratorList`（1,054 项）→ **132 项（12.52%）为 Supply**（113/152 个生成器、6/10 个 Supply 对象）→ 6 个对象共 **12 条** `PoolModelList` 边 → 7 个 `TPoolModel` → 7 个 `TPoolElement`。入边全库只有这一种；132/132 都来自 `TSequenceGeneratorDescriptor_Wargame.GeneratorList`（位置 `GeneratorList[1]`–`GeneratorList[8]`，0 个在 index 0）。

### 2.2 为什么读作“补给单位”，而不是“单位回补给模块”

| 证据 | 内容 |
|---|---|
| 池元素的 TypePriority | 13 ArmSupply、57 NavalSupply、62 Supply、64 SupplyHeli——4 个索引来自 `TEnumUnitTypeForPool` 的补给类条目；没有坦克/步兵/飞机等普通作战类别 |
| 对象/池名 | `Supply_neutre`、`Supply_Mixte`、`Supply_Marine`、`Supply_Maintain`、`Supply_neutre_T_BvD`；池 `PoolModel_NeutralSupply`、`PoolModel_Ravitaillement_Marine`（法文“海上补给”）、`PoolModel_ATKSupply`、`PoolModel_DefSupply` |
| EXE RTTI | `TMacroAction_Supply` + `TTreeGenerator_ManageSupply` + `TTreeGenerator_ManageSupplyUnit` + `TTreeGenerator_ManageHelicoIdleToSupply` |
| EXE 调试串 | `La mission de supply s'est terminée (toutes les untiés mortes?)`（专属，VA 0x19f4f00，0x106e084 push）→ Supply 是带“单位全灭？”结束分支的任务 |
| 单位级补给不是本类 | `TModuleModernWarfareSupplyDescriptor`（18 对象）的 SupplyCapacity/SupplyRange/SupplyPriority/FuelSupplyBySecond 等是给单位加补给能力；本类无任何引用边连到它。`docs/modules/05-identity-logic.md` 的 `CanAskForSupply`/`CanGoGetSupply` 等也是公司命令模块 |

### 2.3 不是“AI 直接发补给”

本类不引用任何 `TUniteAuSolDescriptor`、`TModernWarfareSupplyDescriptor`、`TAmmunition` 或 `TModuleModernWarfareSupplyDescriptor`；唯一出边是 `TPoolModel`。它只描述“从哪个补给兵种池、以什么生成模式、要不要永久维持”，具体补给效果来自被买出的补给单位本身。**它不等价于 `TIAStratModuleDescriptor`（单位级 AI 行为偏好）**——78 个 TIAStratModule 与本类 0 引用边；`Supply` 在 TIAStratModule 的 `TypeForPoolSelection` 同表中只表示兵种类别（就像本类 TPoolElement 的 62）。

## 3. 六个声明属性

### 3.1 一览表

| 属性 | prop_id | 类型 | used/10 | fill | 值分布 |
|---|---|---|---|---|---|
| `GenerationType` | 1852 | Int32（enum） | 10 | 1.0 | 1×8；4×2 |
| `ProdProperties` | 1853 | List<Int32 enum> | 8 | 0.8 | [2,6]×8；缺省 2 |
| `PoolModelList` | 1854 | List<ObjectReference→TPoolModel> | 6 | 0.6 | 6 种 tuple；缺省 4 |
| `NumberOfMacro` | 1855 | Int32 | 8 | 0.8 | 1×8；缺省 2 |
| `MaintainForever` | 1856 | Bool | 6 | 0.6 | True×6；缺省 4 |
| `PoolType` | 1918 | UInt32 | 2 | 0.2 | 61×2；缺省 8 |

> 6 个声明属性**没有一个独有**（全与兄弟类共享，详见 §7）；6 个都实际被使用（used>0）。所有 10 个对象的属性键都在声明集合内，无额外属性。

### 3.2 `GenerationType` — Int32（enum TMacroActionGenerationType）

- prop_id **1852** · NDF 类型 `Int32 (0x02)` · 填充 **10/10**（fill 1.0）
- 分布：`{"1": 8, "4": 2}`
- **含义**：生成模式枚举（EXE RTTI 证实类型名 TMacroActionGenerationType；10 个宏类各自声明同名字段，prop id 各不相同）。Supply 只出现 1 与 4：1 = 8 个常规对象（6 个 PoolModelList 对象 + 2 个 PoolType=61 的 Tuto 对象）；4 = 2 个 *Maintain* 裸对象 120571 Supply_Maintain、120999 Supply_Maintain_DEF。全宏族 4/8 常与 *Maintain* 变体对应（如 Attack_Maintain_EvenNotLaunched=4、Attack_Maintain=8、Defense_Maintain_EvenNotLaunched=4、Defense_Maintain=8、Capture_Maintain=4、Capture_Maintain_Launched/DEF=8、Airstrike_Maintain_EvenNotLaunched=4、Airstrike_Maintain=8、Reco_Maintain=4），但 4 与 8 的精确差别没有官方枚举成员名可证；Supply 全族只有 4，没有 8。
- **典型**：1:8、4:2（fill 10/10，是唯一必填字段）。GT4 的 120571 占 78 槽/78 生成器/30 策略，是全类最重对象；120999 占 3 槽/3 生成器/AI Defense。
- **改法/坑**：常规 Supply 保留 donor 的 1；仅当 clone 一个 *Maintain* 模板时用 4（它只写该字段，没有池/PP/NM/MF）。不要写 2/3/5/6/7/8/9（其它宏类语义或未出现）；不要照抄 Attack 的 8。改 GT 前先克隆并在统一测试通道做 SUP-T3。

### 3.3 `ProdProperties` — List<TProdProperty（enum）>

- prop_id **1853** · NDF 类型 `List (0x11) of Int32 enum values` · 填充 **8/10**（fill 0.8）
- 分布：`{"[2,6]": 8, "(absent)": 2}`
- **含义**：生产属性列表：TProdProperty 枚举值数组（EXE RTTI 证实 evector<W4Type@TProdProperty>），不是对象引用。Supply 全部 8 个非 Maintain 对象一模一样都是 [2,6]；2 个 GT4 裸对象（120571、120999）没有该字段。全宏族只观测到 1/2/4/6/7/8 六个值，成员名与每档含义没有 NDF/EXE 字符串或文档。
- **典型**：[2,6]:8；缺省 2（120571、120999）。跨类：Attack 常见 [2,4,6,8]；Capture 常见 [1,6]；Test 固定 [1,7]；AirStrike/Deploy 全 [1]；Supply 与 Harass 的唯一对象都是 [2,6]。
- **改法/坑**：照 donor 抄整数 tuple [2,6]；不要填单位 id 或枚举名，也不是 ObjectReference。改前克隆宏；缺省/空表的行为未测（SUP-T6）。

### 3.4 `PoolModelList` — List<ObjectReference→TPoolModel>

- prop_id **1854** · NDF 类型 `List (0x11) of ObjectReference (0xBBBBBBBB；target class index 346)` · 填充 **6/10**（fill 0.6）
- 分布：`{"[120567,120568]": 1, "[120602,120603]": 1, "[120567,120568,120668]": 1, "[120668]": 1, "[120976,120568]": 1, "[120978,120568]": 1, "(absent)": 4}`
- **含义**：补给兵种池列表（有序）：6/10 有，共 12 条引用→7 个不同 TPoolModel→6 种 tuple，长度 1–3（2:4、1:1、3:1）。每个池都只有 1 个 TPoolElement，元素的 TypePriority 全是补给兵种类别：62 Supply、13 ArmSupply、57 NavalSupply、64 SupplyHeli；故这块不是普通战斗兵池。与 PoolType 严格互斥（6 个 PML 对象均无 PoolType；2 个 PoolType 对象均无 PML；2 个 GT4 裸对象两者都无）。
- **典型**：120315→[120567 NeutralSupply,120568 Ravitaillement_Marine]；120540→[120567,120568,120668]（Mixte）；120555→[120668]（Marine）；120455→[120602,120603]（T_BvD）；120990→[120976,120568]；120994→[120978,120568]。池引用次数：120568=4、120567=2、120668=2，其余 1。
- **改法/坑**：换补给兵种组成：clone 宏→改列表项指向 clone/现有 TPoolModel（target class index 346）；要改池内容必须同时 clone TPoolModel 与其 TPoolElement（335 个元素 0 个顶层、每个恰 1 父）。不要填 125xxx 的 TEugBListPBaseClass wrapper，也不要把 TPoolElement id（class 350）填进来。列表顺序/空表未测（SUP-T5/T6）。

### 3.5 `NumberOfMacro` — Int32

- prop_id **1855** · NDF 类型 `Int32 (0x02)` · 填充 **8/10**（fill 0.8）
- 分布：`{"1": 8, "(absent)": 2}`
- **含义**：宏动作数量（直译）：该 Supply 宏要生成/保留的份数（推断；语义无外部文档）。8 个非 Maintain 对象全部 =1；2 个 GT4 裸对象缺省。全宏族值域 1–3（Capture 有 2/3、Attack 有 2）。
- **典型**：1:8；另有 2 个对象缺省（120571、120999）。
- **改法/坑**：常规写 1。它和 GeneratorList 里同一宏重复出现是两件事：121019 的 120315 连续 3 次、120290/120305/121108 等 2 次，它们的 NM 都=1。把 NM 改为 2/3 或把 Supply 多写几次是否叠加未测（SUP-T9/T10）。

### 3.6 `MaintainForever` — Bool

- prop_id **1856** · NDF 类型 `Bool (0x00)` · 填充 **6/10**（fill 0.6）
- 分布：`{"True": 6, "(absent)": 4}`
- **含义**：永久维持（直译）：True 推断表示该供给宏一直保持、不自动结束。6/10 写 True，恰是 6 个带 PoolModelList 的常规对象（120315、120455、120540、120555、120990、120994）；4 个无该字段：2 个 GT4 *Maintain* 裸对象 + 2 个 PoolType=61 Tuto 对象。原版 Bool 只在 True 时写出（全宏族惯例）；无显式 False。Attack(2)、Defense(1)、Reco(3) 也有同名字段；Supply 的绝对出现数最多（6 个；Reco 3/4=75% 比例更高）。
- **典型**：True:6（全部 PML 对象）；缺省 4（120571、120999、121164、121175）。
- **改法/坑**：普通补给宏照 donor 写 True。想关闭它：删字段或写 False 的默认/结果未知（SUP-T2）。注意：名字带 *Maintain* 的 120571/120999 反而没写 MaintainForever（它们用 GenerationType=4）；两者不是同一个开关。

### 3.7 `PoolType` — UInt32（教程预设池码）

- prop_id **1918** · NDF 类型 `UInt32 (0x03)` · 填充 **2/10**（fill 0.2）
- 分布：`{"61": 2, "(absent)": 8}`
- **含义**：池类型/教程预设池码：仅 121164 Supply_neutre_Tuto_4、121175 Supply_neutre_Tuto_5 = 61；两者都没有 PoolModelList，且都 0 入边（不在任何 GeneratorList）。同名字段在兄弟宏类按动作族分段：Attack/Defense 11–13、Capture 31–34、Supply 61、AirStrike 81–82、Deploy 1；与 TPoolModel.PoolType（只有 2=海上池）完全不同字段。61 指向哪张预设表在 NDF 里查无定义。
- **典型**：61:2（121164、121175）；缺省 8。
- **改法/坑**：只有复刻 Tuto 4/5 的 Supply 模板才写 61；普通遭遇战/新策略用 PoolModelList。原版 PoolType 与 PoolModelList 严格互斥；不要写 TPoolModel 的 2 或别的宏类的 11–13/31–34/81–82/1。61 的语义/是否仍有效未测（SUP-T4）。

## 4. 10 个实例

### 4.1 id / 顶层 / EXPR 导出名

10 个 id：**120315, 120455, 120540, 120555, 120571, 120990, 120994, 120999, 121164, 121175**（不连续；跨度 120315–121175 = 861 个 id、缺 851 个；不要按区间遍历，用 class index 336 过滤）。**10/10 TOPO 顶层**；**10/10** 有唯一 EXPR 名 `$/GFX/Everything/<name>`。**无任何字符串字段 / ClassNameForDebug**——名字只能从 EXPR 读。

### 4.2 三种形态（8 种属性签名）

| 形态 | 对象数 | ids | 结构 |
|---|---|---|---|
| PoolModelList 模式 | 6 | 120315, 120455, 120540, 120555, 120990, 120994 | GT1、PP[2,6]、NM1、MF=True、PML 1–3 项；无 PoolType |
| GenerationType-only（*Maintain*） | 2 | 120571, 120999 | 只有 GT4；无 PP/PML/NM/MF/PoolType |
| PoolType 教程预设模式 | 2 | 121164, 121175 | GT1、PP[2,6]、NM1、PoolType=61；无 PML、无 MF |

**8 种完整签名**（`GenerationType` 固定只在首位出现，其余字段顺序随模式）：

| # | 签名 | 数 | ids |
|---|---|---|---|
| 1 | `GenerationType=4（仅 1 个字段）` | 2 | 120571, 120999 |
| 2 | `GenerationType=1, ProdProperties=[2,6], PoolType=61, NumberOfMacro=1` | 2 | 121164, 121175 |
| 3 | `GenerationType=1, ProdProperties=[2,6], PoolModelList=[120567,120568], NumberOfMacro=1, MaintainForever=True` | 1 | 120315 |
| 4 | `GenerationType=1, ProdProperties=[2,6], PoolModelList=[120602,120603], NumberOfMacro=1, MaintainForever=True` | 1 | 120455 |
| 5 | `GenerationType=1, ProdProperties=[2,6], PoolModelList=[120567,120568,120668], NumberOfMacro=1, MaintainForever=True` | 1 | 120540 |
| 6 | `GenerationType=1, ProdProperties=[2,6], PoolModelList=[120668], NumberOfMacro=1, MaintainForever=True` | 1 | 120555 |
| 7 | `GenerationType=1, ProdProperties=[2,6], PoolModelList=[120976,120568], NumberOfMacro=1, MaintainForever=True` | 1 | 120990 |
| 8 | `GenerationType=1, ProdProperties=[2,6], PoolModelList=[120978,120568], NumberOfMacro=1, MaintainForever=True` | 1 | 120994 |

### 4.3 全表（10 行；槽/生/策 = GeneratorList 槽位 / 不同生成器 / 不同策略；可达=门控可达策略）

| id | EXPR 名（$/GFX/Everything/ 后） | 形态 | GT | PP | NM | MF | PoolType / PoolModelList | 槽/生/策 | 可达 |
|---|---|---|---|---|---|---|---|---|---|
| 120315 | `Supply_neutre` | pool-model-list | 1 | [2, 6] | 1 | True | PML [120567, 120568] | 44/29/28 | 28 |
| 120455 | `Supply_neutre_T_BvD` | pool-model-list | 1 | [2, 6] | 1 | True | PML [120602, 120603] | 3/2/2 | 2 |
| 120540 | `Supply_Mixte` | pool-model-list | 1 | [2, 6] | 1 | True | PML [120567, 120568, 120668] | 2/1/2 | 2 |
| 120555 | `Supply_Marine` | pool-model-list | 1 | [2, 6] | 1 | True | PML [120668] | 2/1/2 | 2 |
| 120571 | `Supply_Maintain` | generation-type-only | 4 | — | — | — | — | 78/78/30 | 29 |
| 120990 | `Supply_defense` | pool-model-list | 1 | [2, 6] | 1 | True | PML [120976, 120568] | 0/0/0 | 0 |
| 120994 | `Supply_attaque` | pool-model-list | 1 | [2, 6] | 1 | True | PML [120978, 120568] | 0/0/0 | 0 |
| 120999 | `Supply_Maintain_DEF` | generation-type-only | 4 | — | — | — | — | 3/3/1 | 1 |
| 121164 | `Supply_neutre_Tuto_4` | pool-type | 1 | [2, 6] | 1 | — | PoolType **61** | 0/0/0 | 0 |
| 121175 | `Supply_neutre_Tuto_5` | pool-type | 1 | [2, 6] | 1 | — | PoolType **61** | 0/0/0 | 0 |

> 逐实例的完整 generator_refs（每个生成器里的 index）、strategy_ids、reachable_strategy_ids 见 JSON `instances`。

### 4.4 共享（入边按对象）

| id | EXPR | 槽 | 不同生成器 | 静态策略 | 门控可达策略 |
|---|---|---|---|---|---|
| 120571 | `Supply_Maintain` | 78 | 78 | 30 | 29 |
| 120315 | `Supply_neutre` | 44 | 29 | 28 | 28 |
| 120455 | `Supply_neutre_T_BvD` | 3 | 2 | 2 | 2 |
| 120999 | `Supply_Maintain_DEF` | 3 | 3 | 1 | 1 |
| 120540 | `Supply_Mixte` | 2 | 1 | 2 | 2 |
| 120555 | `Supply_Marine` | 2 | 1 | 2 | 2 |
| 120990 | `Supply_defense` | 0 | 0 | 0 | 0 |
| 120994 | `Supply_attaque` | 0 | 0 | 0 | 0 |
| 121164 | `Supply_neutre_Tuto_4` | 0 | 0 | 0 | 0 |
| 121175 | `Supply_neutre_Tuto_5` | 0 | 0 | 0 | 0 |

**120571 Supply_Maintain** 一己之力占 78/132 槽（59.1%）、78/113 个生成器、30 个策略；**120315** 再占 44 槽（33.3%）——两者合计 122/132 槽（92.4%）。其余 4 个在用对象各 2–3 槽；其余 4 个对象 0 入边。

### 4.5 可达性（Origine 门控假设）

- 113 个含 Supply 生成器中 **102** 在策略图、**97** 在 Origine 门控假设下可达；**11** 个不在任何策略图：`121072, 121073, 121078, 121079, 121085, 121086, 121092, 121093, 121109, 121112, 121113`。
- **16** 个不可达（含上述 11 个）：`120349, 120351, 120353, 120381, 120421, 121072, 121073, 121078, 121079, 121085, 121086, 121092, 121093, 121109, 121112, 121113`。
- 132 个槽中 **121** 在策略图、**116** 在门控可达生成器；35 个策略在类级别都至少有一个可达 Supply 槽。
- **120571 静态 30 个策略，门控可达 29 个**：差的一个是 121070，它只能通过 FirstGenerator **121071**（[Capture, Attack×4, Reco, Deploy, **Supply 120315**]）到达；该列表只有 120315，没有 120571。**120315** 的 28 个策略全部可达。
- 两个 GT4 裸对象（120571、120999）与 4 个带池常规对象（120315、120455、120540、120555）都有至少一个可达策略；**120990、120994、121164、121175** 0 入边。

### 4.6 典型样本

- **120315 `Supply_neutre`** — 常规主力模板 #1（PML 工作马）：44 槽 / 29 生成器 / 28 策略；GT1、PP[2,6]、NM1、MF=True、PML [120567 NeutralSupply, 120568 Ravitaillement_Marine]（2 池），是最常见的『陆地+海上』补给模板。
- **120571 `Supply_Maintain`** — 最热—维持裸模板：78 槽 / 78 生成器 / 30 静态策略（29 门控可达）；仅 GT4；无 PP/PML/NM/MF。全库宏对象引用数第 3（前两名 120569 Capture=108、120578 AirStrike=84）；78 槽里 63 个后项是 AirStrike。
- **120999 `Supply_Maintain_DEF`** — DEF 维持裸模板：3 槽 / 3 生成器（121020/121021/121022）/ 1 策略 121036 AI Defense；仅 GT4；每槽前项都是 Capture（后项 AirStrike×2、Defense×1）。
- **120455 `Supply_neutre_T_BvD`** — T_BvD 陆地+海上变体：3 槽 / 2 生成器（120079 ×2、120093 ×1）/ 2 策略（119942、119943）；PML [120602,120603] 与 120315 的 [120567,120568] 同型（PoolType 2 海上池也同）；只是池内容副本。
- **120540 `Supply_Mixte`** — 混成（Mixte）：2 槽都在 120290（同时给策略 119952/119953），PML [120567,120568,120668]——3 池 3 元素、唯一长度 3 的 tuple；GT1/MF=True。
- **120555 `Supply_Marine`** — 海军（Marine）：2 槽都在 120305（策略 119954/119955），PML 仅 [120668 Ravitaillement_Marine_Skirmish]（TPoolModel.PoolType=2；元素 [57,62] NavalSupply+Supply，Price200/Nb1/FixedNb=True）。
- **120990 `Supply_defense`** — 未用：防御补给池：0 入边；GT1、PP[2,6]、NM1、MF=True、PML [120976 DefSupply,120568]（120976=[62,13] Price20 Nb2 Required）。只被 wrapper 125973 PoolModelList_SupplyDef 提到（wrapper 也 0 入边）。
- **120994 `Supply_attaque`** — 未用：攻击补给池（含补给直升机）：0 入边；GT1、PP[2,6]、NM1、MF=True、PML [120978 ATKSupply,120568]；120978 的 TypePriority=[64 SupplyHeli,13 ArmSupply,62 Supply]、Price150/Nb1/Required=True——唯一出现 SupplyHeli 的池。
- **121164 `Supply_neutre_Tuto_4`** — 未用：Tuto 4 预设池：0 入边；GT1、PP[2,6]、NM1、PoolType=61；无 PML、无 MaintainForever。AI Tuto 4（推认 121169；FirstGenerator 121165）的生成器 121166 没有 Supply。
- **121175 `Supply_neutre_Tuto_5`** — 未用：Tuto 5 预设池：0 入边；GT1、PP[2,6]、NM1、PoolType=61；无 PML、无 MaintainForever。AI Tuto 5（推认 121185；FirstGenerator 121181）的生成器 121182 实际用 120571 而不是它。

## 5. 池：PoolModelList → TPoolModel → TPoolElement

### 5.1 6 种 tuple

| tuple（池 id） | 池名 | 池 PoolType | 元素数 | ΣPrice×Nb | 宏对象 | 槽 | 生成器 | 策略（可达） |
|---|---|---|---|---|---|---|---|---|
| [120567, 120568] | PoolModel_NeutralSupply, PoolModel_Ravitaillement_Marine | [—, 2] | 1/1 | 40/200 | 120315 | 44 | 29 | 28 (28) |
| [120602, 120603] | PoolModel_NeutralSupply_T_BvD, PoolModel_Ravitaillement_Marine_T_BvD | [—, 2] | 1/1 | 40/200 | 120455 | 3 | 2 | 2 (2) |
| [120567, 120568, 120668] | PoolModel_NeutralSupply, PoolModel_Ravitaillement_Marine, PoolModel_Ravitaillement_Marine_Skirmish | [—, 2, 2] | 1/1/1 | 40/200/200 | 120540 | 2 | 1 | 2 (2) |
| [120668] | PoolModel_Ravitaillement_Marine_Skirmish | [2] | 1 | 200 | 120555 | 2 | 1 | 2 (2) |
| [120976, 120568] | PoolModel_DefSupply, PoolModel_Ravitaillement_Marine | [—, 2] | 1/1 | 40/200 | 120990 | 0 | 0 | 0 (0) |
| [120978, 120568] | PoolModel_ATKSupply, PoolModel_Ravitaillement_Marine | [—, 2] | 1/1 | 150/200 | 120994 | 0 | 0 | 0 (0) |

长度分布：2 项 ×4、1 项 ×1（[120668]）、3 项 ×1（[120567,120568,120668]）。6 个对象、6 种 tuple、7 个池、12 条 ObjectReference，全部 target class index **346**（TPoolModel）。无重复 id、无悬空、无 class index 不符。

### 5.2 7 个池与 7 个元素

| 池 id | export（$/GFX/Everything/ 后） | PoolType | 元素 id | TypePriority（名） | Price | Nb | Required | FixedNb | 引用它的 Supply 宏 | wrapper |
|---|---|---|---|---|---|---|---|---|---|---|
| 120567 | `PoolModel_NeutralSupply` | — | 120705 | [62, 13]（Supply, ArmSupply） | 20 | 2 | True | False | 120315, 120540 | 125972, 126018 |
| 120568 | `PoolModel_Ravitaillement_Marine` | 2 | 120706 | [57]（NavalSupply） | 200 | 1 | False | True | 120315, 120540, 120990, 120994 | 125971, 125972, 125973, 126018 |
| 120602 | `PoolModel_NeutralSupply_T_BvD` | — | 120798 | [62, 13]（Supply, ArmSupply） | 20 | 2 | True | False | 120455 | 126002 |
| 120603 | `PoolModel_Ravitaillement_Marine_T_BvD` | 2 | 120799 | [57]（NavalSupply） | 200 | 1 | False | True | 120455 | 126002 |
| 120668 | `PoolModel_Ravitaillement_Marine_Skirmish` | 2 | 120905 | [57, 62]（NavalSupply, Supply） | 200 | 1 | False | True | 120540, 120555 | 126010, 126018 |
| 120976 | `PoolModel_DefSupply` | — | 120977 | [62, 13]（Supply, ArmSupply） | 20 | 2 | True | False | 120990 | 125973 |
| 120978 | `PoolModel_ATKSupply` | — | 120979 | [64, 13, 62]（SupplyHeli, ArmSupply, Supply） | 150 | 1 | True | False | 120994 | 125971 |

**读法**：

- **120567 NeutralSupply / 120602 NeutralSupply_T_BvD / 120976 DefSupply** 的元素同为 `[62 Supply, 13 ArmSupply]`，Price 20、Nb 2、Required=True、FixedNb 缺省——陆地补给双选（普通补给车优先，装甲补给备选）。
- **120568 Ravitaillement_Marine / 120603 Ravitaillement_Marine_T_BvD**：元素 `[57 NavalSupply]`、Price 200、Nb 1、Required=False、FixedNb=True，TPoolModel.PoolType=2（海上池）——海军补给舰专用。
- **120668 Ravitaillement_Marine_Skirmish**：`[57 NavalSupply, 62 Supply]`，Price 200、Nb 1、Required=False、FixedNb=True，PoolType=2——海军优先，陆地补给备选；用于 120555 Supply_Marine 与 120540 Supply_Mixte。
- **120978 ATKSupply**：`[64 SupplyHeli, 13 ArmSupply, 62 Supply]`，Price 150、Nb 1、Required=True——唯一含 **SupplyHeli** 的池；只被未用的 120994 Supply_attaque 引用。
- 7 个元素全部 `TransportTypePriority=[]`（补给单位不需要运输类型偏好），每个池 TPoolModel 只有 1 个元素（其余 77 个池平均 3.99 个元素，这里是特例）。全部 `macro_classes` 只有 Supply。

### 5.3 未用的补给池 / wrapper

除了 7 个被引用的池，还有 2 个同样命名族的 `TPoolModel` 只被一个 **0 入边** wrapper 引用：

| 池 id | export | PoolType | 元素 | TypePriority（名） | Price/Nb/Required/FixedNb | 宏引用 | wrapper |
|---|---|---|---|---|---|---|---|
| 121251 | `PoolModel_NeutralSupply_T_2KW` | — | 121252 | [62, 13]（Supply, ArmSupply） | 20/2/True/False | 0 | 125991 |
| 121253 | `PoolModel_Ravitaillement_Marine_T_2KW` | 2 | 121254 | [57]（NavalSupply） | 200/1/False/True | 0 | 125991 |

7 个 `PoolModelList_*` wrapper 都是 **TEugBListPBaseClass**（不是 TPoolModel，也不是 TMacroActionDescriptor_Supply），全部 **0 入边**——原版只是把名字留在 EXR 名里，不能把它们当宏的 PoolModelList 目标：

| wrapper id | EXPR | contents（池 id） |
|---|---|---|
| 125971 | `PoolModelList_SupplyATK` | 120978, 120568 |
| 125972 | `PoolModelList_SupplyNeut` | 120567, 120568 |
| 125973 | `PoolModelList_SupplyDef` | 120976, 120568 |
| 126002 | `PoolModelList_SupplyNeutre_T_BvD` | 120602, 120603 |
| 126010 | `PoolModelList_Supply_Marine_Skirmish` | 120668 |
| 126018 | `PoolModelList_Supply_Mixte_Skirmish` | 120567, 120568, 120668 |
| 125991 | `PoolModelList_SupplyNeutre_T_2KW` | 121251, 121253 |

### 5.4 共享（池维度）

- **120568** 被 4 个 Supply 宏引用（120315, 120540, 120990, 120994）→ 任何改它的字段都会影响多条策略（120315 与 120540 在役）；**120567** 被 2 个（120315, 120540）；**120668** 被 2 个（120540, 120555）；120602/120603→120455；120976→120990；120978→120994。
- 池 120568 可经 120315 影响到 28 个策略——它是 Supply 最重要的共享叶。要只改某一条策略，必须 clone 宏→clone 池→clone 元素（`TPoolElement` 每个恰 1 父、**0/335 顶层**）。
- `TPoolModel.PoolType=2` 的海上池：120568、120603、120668；其余 4 个池没有 PoolType。不要与 `TMacroActionDescriptor_Supply.PoolType=61` 混。

## 6. GeneratorList 中的 Supply 放置

### 6.1 全类统计

| 项 | 值 |
|---|---|
| Supply 槽数 | 132 / 1,054（12.52%） |
| 含 Supply 的生成器 | 113 / 152（74.34%） |
| 每生成器 Supply 槽数 | 1 个:95；2 个:17；3 个:1（121019） |
| 去重 (generator,Supply) 对 | 114 |
| 含 ≥2 个不同 Supply 对象的生成器 | 120492（120571 + 120315） |
| index 分布（0 基） | 0:0、1:7、2:29、3:33、4:19、5:19、6:19、7:4、8:2 |
| 距末尾位置（0=末位） | 0:32、1:19、2:18、3:10、4:25、5:21、6:6、11:1 |
| 平均相对位置 | index/(len−1) = 0.6206；中位 0.6 |
| 连续段 | 115 段：长度 1=99、2=15、3=1；132−115=17 个 extra 槽来自重复/连续 |

**解读**：Supply 从不排第 1 位（0/132），只有 32 个在末位；平均相对位置 0.62 偏后，但并非像 Wait 那样几乎只在 AirStrike 间。它既充当“收尾补给”（120315 有 25/44 在末位），也充当“中段维持”（120571 有 63/78 后面接 AirStrike）。

### 6.2 紧邻与前后的类

| 前项类 | 次数 | 后项类 | 次数 |
|---|---|---|---|
| Capture | 54 | AirStrike | 65 |
| Attack | 27 | (end) | 32 |
| Defense | 19 | Supply | 17 |
| Supply | 17 | Defense | 9 |
| Deploy | 7 | Reco | 5 |
| AirStrike | 7 | Capture | 2 |
| Reco | 1 | Attack | 1 |
|  |  | Wait | 1 |

（前项 132 个槽都有；后项 `(end)` = 末位 32。）

### 6.3 按对象的放置

| 对象 | 槽 | 末位 | index 分布 | 前项 top | 后项 top |
|---|---|---|---|---|---|
| 120315 | 44 | 25 | 1×1、2×1、3×1、4×8 | Supply×14、Defense×10、Capture×7、Deploy×6 | (end)×25、Supply×14、Reco×3、Attack×1 |
| 120455 | 3 | 2 | 5×1、6×2 | Defense×1、Supply×1、Deploy×1 | (end)×2、Supply×1 |
| 120540 | 2 | 0 | 5×1、6×1 | Attack×1、Supply×1 | Supply×1、Reco×1 |
| 120555 | 2 | 0 | 3×1、4×1 | Attack×1、Supply×1 | Supply×1、Reco×1 |
| 120571 | 78 | 5 | 1×5、2×26、3×31、4×10 | Capture×44、Attack×21、Defense×8、AirStrike×4 | AirStrike×63、Defense×7、(end)×5、Capture×2 |
| 120990 | 0 | 0 |  |  |  |
| 120994 | 0 | 0 |  |  |  |
| 120999 | 3 | 0 | 1×1、2×2 | Capture×3 | AirStrike×2、Defense×1 |
| 121164 | 0 | 0 |  |  |  |
| 121175 | 0 | 0 |  |  |  |

- **120571**：78 槽全部分散在 78 个不同生成器；index 集中在 2（26）与 3（31），前项 Capture 44 / Attack 21 / Defense 8 / AirStrike 4 / Reco 1；后项 AirStrike **63** / Defense 7 / 末位 5 / Capture 2 / Wait 1。典型是“Capture/Attack 之后、AirStrike 之前的维持条目”。
- **120315**：44 槽 / 29 个生成器；末位 25 个（多与 120571 搭配出现：14 个前项为 Supply），index 4–6 占 37/44。最常与 120571 成对出现（26 个策略的静态 pattern 是 120315+120571）。
- **120540 / 120555**：各 2 槽都在同一生成器（120290 / 120305）连续出现，前项 Attack、后项 Supply 或 Reco；它们只出现在 2 个相同策略（119952/119953、119954/119955）。
- **120999**：3 槽 / 3 生成器（121020/121021/121022），前项全是 Capture，后项 AirStrike×2 / Defense×1，只在 AI Defense 121036。

### 6.4 重复与上下文

- **121019**（AI Defense 121036）末尾 3 个连续 120315，全部 8 项：`[Deploy, Capture, Capture, Capture, Defense, Supply, Supply, Supply]`。
- **120492**（AI Attack 119946/119947）是唯一同时含 120571 和 120315 的生成器：`[AirStrike120578, Capture120569, Defense120630, Attack120570, Supply120571, AirStrike120631, AirStrike120632, Attack120633, Supply120315]`。
- **120290 / 120305** 各重复 120540 / 120555 两次；**121108** 重复 120315 两次并把 Defense 夹在中间；**119959 等 15 个生成器**各重复同一 Supply 两次。

**典型上下文（完整 macro 列表见 §附录 A 与 JSON）**：

- **119956**（len 7；origin_only）— `Capture → Attack → Attack → Attack → Attack → Deploy → Supply`；策略：119926 AI Attack、121070 #121070。AI Attack 的 FirstGenerator；120315 是末项。也列在策略 #121070（不可达，见 121071）。
- **120492**（len 9；both）— `AirStrike → Capture → Defense → Attack → Supply → AirStrike → AirStrike → Attack → Supply`；策略：119946 AI Attack、119947 AI Attack。唯一同时用两个不同 Supply 对象的生成器：idx4 120571 + idx8 120315；两策略 119946/119947 都用它。
- **121019**（len 8；origin_only）— `Deploy → Capture → Capture → Capture → Defense → Supply → Supply → Supply`；策略：121036 AI Defense。AI Defense #121036 的生成器；末尾连续 3 个 120315（整表 8 项）——原版故意重复。
- **121182**（len 14；destination_only）— `Attack → Capture → Supply → Wait → Attack → Wait → Attack → Wait → Attack → Wait → AirStrike → Wait → AirStrike → Wait`；策略：121185 #121185。AI Tuto 5（推认）的 14 项生成器；唯一 Supply 是 idx2 的 120571（不是 Tuto 专用 121175），后接 Wait。
- **120290**（len 8；origin_only）— `Capture → Capture → Capture → Deploy → Attack → Supply → Supply → Reco`；策略：119952 AI Defense Progressive、119953 AI Defense Progressive。AI Defense Progressive（119952、119953 共用）；120540 Supply_Mixte 连续 2 次，后接 Reco。
- **120305**（len 6；origin_only）— `Capture → Capture → Attack → Supply → Supply → Reco`；策略：119954 AI Defense Progressive、119955 AI Defense Progressive。AI Defense Progressive（119954、119955 共用）；120555 Supply_Marine 连续 2 次，后接 Reco。
- **120335**（len 8；destination_only）— `Defense → Capture → Supply → Defense → AirStrike → AirStrike → Wait → AirStrike`；策略：119927 AI Defense Progressive、119930 AI alamo、119931 AI Attack、119932 AI Defense Progressive、119935 AI alamo、119936 AI Attack、119937 AI Defense Progressive、119940 AI alamo、119942 AI Defense Progressive、119949 AI Attack、121036 AI Defense。被 11 个策略共用的生成器（最热）；120571 在 idx2，前项 Capture、后项 Defense。
- **120099**（len 4；origin_only）— `Capture → Supply → Supply → Reco`；策略：119945 AI Attack。AI Attack 119945；[Capture, 120315, 120315, Reco] 的 Supply 在中间（idx1/2），不在末尾。
- **121071**（len 8；first_only）— `Capture → Attack → Attack → Attack → Attack → Reco → Deploy → Supply`；策略：121070 #121070。策略 #121070 的 FirstGenerator；8 项，120315 在末位；120571 不在这个列表。

### 6.5 可达性例外（Origine 门控假设）

- 11 个含 Supply 生成器完全不在策略图：`121072, 121073, 121078, 121079, 121085, 121086, 121092, 121093, 121109, 121112, 121113`。其中 121109/121112/121113 是 Wargame 深档里的 3 个 0 入边生成器（120571 各 1 槽）。
- 16 个不可达：`120349, 120351, 120353, 120381, 120421, 121072, 121073, 121078, 121079, 121085, 121086, 121092, 121093, 121109, 121112, 121113`；其中 120349、120351、120353 属 119929 AI Rush，120381 属 119932，120421 属 119937——在策略图内但只挂在 Origine 门控走不到的边。
- **120571 30 静态/29 可达**（121070 问题见 §4.5）；**120315 28/28**；120999 1/1；120455、120540、120555 都是 2/2。

## 7. 与 Attack / Capture 等 9 个兄弟类的差异

### 7.1 10 个宏类一览（全部来自 NDF 实例/GeneratorList，非估计）

| 类（TMacroActionDescriptor_*） | 对象 | 声明属性 | GeneratorList 槽 | 在用对象 | PML 对象/引用 | PoolType | GenerationType 分布 | MaintainForever | ProdProperties |
|---|---|---|---|---|---|---|---|---|---|
| Capture | 50 | 10 | 266 | 42 | 33/55 | 31–34 (14 obj) | 1:31, 7:9, 2:7, 8:2, 4:1 | 0 | [1,6]:22, [1]:25 |
| Attack | 43 | 10 | 160 | 35 | 29/107 | 11–13 (12 obj) | 1:37, 7:3, 8:1, 4:1, 6:1 | 2 | [2,4,6,8]×24 等 7 种 |
| Defense | 22 | 9 | 125 | 20 | 12/29 | 11–13 (6 obj) | 1:15, 8:3, 5:2, 4:1, 7:1 | 1 | 8 种（[1,4,6,8]×5 等） |
| AirStrike | 19 | 6 | 246 | 19 | 14/20 | 81–82 (2 obj) | 1:15, 8:2, 7:1, 4:1 | 0 | [1]×16 |
| Wait | 17 | 2 | 70 | 13 | 0/0 | — | 7:15, 1:2 | 0 | — |
| Test | 14 | 4 | 14 | 14 | 0/0 | — | 3:14 | 0 | [1,7]×14 |
| Deploy | 13 | 5 | 33 | 10 | 10/15 | 1 (3 obj) | 7:13 | 0 | [1]×13 |
| Supply | 10 | 6 | 132 | 6 | 6/12 | 61 (2 obj) | 1:8, 4:2 | 6 | [2,6]×8 |
| Reco | 4 | 7 | 8 | 4 | 3/5 | — | 9:3, 4:1 | 3 | [1,6]×3 |
| Harass | 1 | 4 | 0 | 0 | 1/6 | — | 1:1 | 0 | [2,6]×1 |

### 7.2 共享属性矩阵

| 属性 | 出现在 |
|---|---|
| `GenerationType` | 全部 10 个宏类 |
| `ProdProperties` | 9 个类（除 Wait） |
| `PoolModelList` | 8 个类（Capture/Attack/Defense/AirStrike/Deploy/Supply/Reco/Harass） |
| `PoolType` | 6 个类（Capture/Attack/Defense/AirStrike/Deploy/Supply） |
| `NumberOfMacro` | 8 个类（Capture/Attack/Defense/AirStrike/Deploy/Supply/Reco/Harass；除 Wait/Test） |
| `MaintainForever` | Attack + Defense + Supply + Reco |

**Supply 没有独有字段**（`supply_specific_fields: []`）：6 个属性全部与兄弟共享；与 Reco 的 7 字段（MaxNumberOfReco/MaintainDescriptor）、Capture 的 10 字段（CaptureType 等 5 个独有）、Wait 的 Duration、Test 的 TestType、Attack/Defense 的比例三件套+TargetSelection 相比，Supply 的“特征”完全体现在**取值**（GT4、PP[2,6]、MF=True、PoolType=61）和**池内容**（补给兵种）。

### 7.3 要点

1. Supply 的 10 个对象在 10 个宏类中排第 8 大（Capture 50 > Attack 43 > Defense 22 > AirStrike 19 > Wait 17 > Test 14 > Deploy 13 > Supply 10 > Reco 4 > Harass 1），但 132 个槽位排第 4（Capture 266 > AirStrike 246 > Attack 160 > Supply 132 > Defense 125 > Wait 70 > Deploy 33 > Test 14 > Reco 8 > Harass 0）——因为 120571 一个对象占 78 槽。
2. Supply 的声明属性集合 = 6 个共享字段；没有独占字段。与 Wait 的 2 字段（GT+Duration）、Test 的 4 字段（GT+PP+TestType+TargetSelection）、Deploy 的 5 字段（GT+PP+PML+NM+PoolType）相比，Supply 是『常规池+额外 MaintainForever』的形状。
3. Supply 是 MaintainForever 绝对数量最多的类（6 个；Reco 3/4=75% 比例更高）：6 个全是带 PML 的对象 True；Attack 2/43、Defense 1/22。Supply 没有显式 False。
4. Supply 有 2 个纯 GT4 裸对象（120571、120999）；其他类的 Maintain 对象形态相似（Attack 120523 GT8 / 120570 GT4、Defense 120577 GT8 / 120630 GT4 / 120996 GT8 / 121000 GT8、Capture 120569 GT4 / 120997 GT8 / 121001 GT8、AirStrike 120578 GT8 / 120656 GT4 / 121002 GT8、Reco 120998 GT4）。Supply 只有 GT4，没有 GT8。
5. Supply 的 6 个在用对象中 120571 与 120315 是绝对核心（78+44=122/132 槽 = 92.4%）；其余 4 个（120455、120540、120555、120999）各 2–3 槽。Attack 的核心是 120345/120523；Capture 的是 120569；AirStrike 的是 120578；Defense 的是 120577；Wait 的是 120583。
6. Supply 的 PoolType 是 61（仅 2 个未用 Tuto 对象）；其他类按动作族分段 Attack/Defense 11–13、Capture 31–34、AirStrike 81–82、Deploy 1、Test/Wait/Reco 无 PoolType。所有宏类的 PoolType 都与 TPoolModel.PoolType（只 2=海上）无关。
7. Supply 的 ProdProperties 固定 [2,6]；Attack 主流 [2,4,6,8]、Capture 主流 [1,6]、AirStrike/Deploy 全 [1]、Test 固定 [1,7]、Defense 8 种、Reco [1,6]；Harass 唯一对象也是 [2,6]（但 0 入边）。
8. GeneratorList 放置：Supply 132 槽全在 index≥1，末位 32 槽；平均相对位置 0.621，偏后但不像 Wait 几乎总在 AirStrike 之间；120571 最常见的是前项 Capture/Attack、后项 AirStrike（63/78），120315 则常是最后一项（25/44）。
9. 6 个没有 Supply 的策略是 120254、AI Defense 121101、Tutos 1–4；35/41 个策略含 Supply（85.37%），而 Wait 23/41（56.1%）。Supply 比 Wait 更普遍。

### 7.4 同名陷阱：Supply、PoolType、Supply 模块

- **Supply 不只有这个类**：`TModernWarfareSupplyDescriptor`、`TModuleModernWarfareSupplyDescriptor`、`TBattleGroupSupplyModuleDescriptor` 等是单位/战斗群补给模块；`TModuleModernWarfareSupplyDescriptor` 18 个对象有 ControllerName/SupplyCapacity/SupplyRange/SupplyPriority…；与本类无引用边。
- **PoolType 有两个**：`TMacroActionDescriptor_Supply.PoolType` (pid 1918, UInt32, 仅 61) vs `TPoolModel.PoolType` (pid 1893, Int32, 仅 2=海上)。同名不同类、不同值域。
- **GenerationType 同名不同类**：每个宏类都各自声明 GenerationType（prop id 不同，如 Supply 1852、Attack 1840、Wait 1894）；EXE 基类注册只在 `TMacroActionDescriptor_Wargame` 的 +0x0c 放一份，子类共享偏移但 NDF 的每个类字段 id 独立。
- **TPoolModelList 不是 TPoolModel**：wrapper 125971–126018/125991 是 `TEugBListPBaseClass`（Value: list of TPoolModel），0 入边；不能作为宏的 `PoolModelList` 的引用目标（应为 TPoolModel class 346）。

## 8. 怎么用 / 怎么改

**定位**：先选策略 → `TIAGeneralStrategy.FirstGenerator` / `TIAGeneralStrategyTransition` → `TSequenceGeneratorDescriptor_Wargame.GeneratorList`。Supply 槽不在 index 0，常在 2–6；`120571`（中段维持）和 `120315`（末段补给）是首选入口。例：AI Attack #119926 的 FirstGenerator #119956 末项 = 120315。

**从哪个模板克隆**

| 目的 | donor | 需要一起 clone 的池/元素 | 备注 |
|---|---|---|---|
| 普通陆+海补给（默认） | 120315 `Supply_neutre` | 120567+元素120705；120568+元素120706 | 44 槽/28 策略；最常用 |
| 海军图/纯海上 | 120555 `Supply_Marine` | 120668+元素120905 | 池 PoolType=2 |
| 混合（陆+海+轻补给？） | 120540 `Supply_Mixte` | 120567/120568/120668 + 元素 | 唯一 3 池 tuple |
| T_BvD 变体 | 120455 `Supply_neutre_T_BvD` | 120602+120798；120603+120799 | 与 120315 同型不同池副本 |
| 只有“维持”语义（无池） | 120571 `Supply_Maintain`；120999 `Supply_Maintain_DEF` | 无（仅 GT4） | 不要补池；78/3 槽 |
| 教程预设（未用） | 121164 Tuto_4 / 121175 Tuto_5 | 无（PoolType=61） | 0 入边；仅在复刻 Tuto 时可试 |

**改法**：

1. **先 clone 宏，再 clone 池，再 clone 元素**。共享数：120571=78 槽、120315=44 槽；池 120568=4 宏、120567/120668=2 宏；生成器 120335=11 策略。任何原地编辑都会外溢。
2. **只改补给兵种**：改 `PoolModelList` 里的池 id（class 346）或 clone 池后改 `TPoolModel.ModelList` → `TPoolElement.TypePriority`（0 基枚举索引）/ `Price` / `Nb` / `Required` / `FixedNb`。例：把 `[120567,120568]` 换成 clone 的 `[120567]` 可得到纯陆地补给；但结果未测（SUP-T1）。
3. **改数量/持续性**：保持 `NumberOfMacro=1` 与 `MaintainForever=True`（donor 默认）；要更多份，优先复制 GeneratorList 项或改 NM 做实验（SUP-T9/T10）。
4. **改生成模式**：常规留 GT1；只有输入纯 GT4 模板才保持 GT4。不要在 GT1 对象上随意写 4/8；ENUM 成员未知。
5. **PoolType=61 只配教程预设**，普通遭遇战不使用；原版 10 个对象里 PoolType 与 PoolModelList 严格互斥（不要同时写，未测）。
6. **写回**：`PoolModelList` / `TPoolModel.ModelList` 的 ObjectReference 第二值用 class index `346`（TPoolModel）/ `350`（TPoolElement）；不要写 wrapper。用 `core/table_store.py`、`core/assemble_model.py` 的 add_ref/set_prop，改完用 `core/check_model_paths.py` 或自己的引用扫描验证。
7. **校验**：跑统一测试通道的 `SUP-T1…SUP-T11`。特别是 120571 可达性、121070 例外、`120315` 与 `120571` 的 GeneratorList 邻接。

## 9. 坑（pitfalls）

1. 不是单位模块：没有 ControllerName/InitStage/Selection/_ShortDatabaseName/ClassNameForDebug/字符串；T-34 闭包 0 命中。不要把它接进 TUniteAuSolDescriptor.Modules 或 TIAStratModuleDescriptor；它只在 GeneratorList 里有意义。
2. 同名 Supply 很多：TModernWarfareSupplyDescriptor / TModuleModernWarfareSupplyDescriptor / TBattleGroupSupplyModuleDescriptor / TModernWarfareSupplyDescriptor / 单位模块的 SupplyCapacity/SupplyRange/SupplyPriority 都是单位级补给；本类是 IAStrat 宏动作，无引用关系。
3. 同名 PoolType 两个：TMacroActionDescriptor_Supply.PoolType 是 UInt32（仅 61，教程预设码）；TPoolModel.PoolType 是 Int32/UInt32（仅 2=海上池）。不要互抄；也不要写别的宏类的 PoolType（Attack/Defense 11–13、Capture 31–34、AirStrike 81–82、Deploy 1）。
4. 不要往 Supply 添加基类 EXE 的 4 个未声明字段（LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainDescriptor）：Supply 的 NDF 只有 6 个声明属性，原版 10/10 都没写它们；写进去属未测且不受本类 NDF 支持。
5. 共享极重：#120571 被 78 个生成器引用、#120315 被 44 个；池 #120568 被 4 个 Supply 宏引用、#120567/#120668 各 2 个；生成器 #120335 被 11 个策略引用；先 clone 宏、池、元素，要局部于策略还要 clone 生成器。
6. 4 个 0 入边对象（120990、120994、121164、121175）改它们不会影响原版任何策略；2 个额外池 121251/121253 与 7 个 PoolModelList_* wrapper 也 0 入边。不要把 wrapper 名当成『已接入』。
7. MaintainForever 只在 6 个对象上写 True；缺省不等于 False。写 False 是否合法/等值未知。2 个 GT4 裸对象（120571/120999）是故意只写 GenerationType，不是缺字段；不要给它们补池/补 NM/补 PP。
8. 名字带 *Maintain* 的 120571/120999 没有 MaintainForever；而 6 个 MaintainForever=True 的对象名里没有 Maintain。它们是不同的机制：GT4 与 MF 字段。不要把 120571 当『MF=True 的别名』。
9. GenerationType 4 与 8 不是同一个值：Supply 只有 4，没有 8；不要照抄 Attack_Maintain=8 / Defense_Maintain=8 / AirStrike_Maintain=8。GT4 的精确语义/枚举成员名未知。
10. PoolModelList 元素必须是 TPoolModel（class index 346）；不要填 TPoolElement（350）、TEugBListPBaseClass wrapper（125xxx）或 TPoolModel 的 export 名。元组只有 6 种；不要凭名字猜池。
11. 同一 GeneratorList 里重复 Supply 是原版常态：121019 有 3 个连续 120315，120290/120305/121108 等有 2 个；132 槽只有 6 个对象、114 个 (generator,object) 对。统计时别把槽数当对象数；也不要按『去重』修改，可能改变行为。
12. NumberOfMacro=1 与『槽位重复 2–3 次』独立：原版 121019 的 120315 重复 3 次但 NM=1；120492 用了 120571+120315 各 1 也 NM=1。不能把两者相互换算。
13. ProdProperties 是 TProdProperty 枚举整数列表（[2,6]），不是对象引用、不是单位 id；不可能写 TUniteAuSolDescriptor/TPoolModel 的 id。
14. 可达性依赖 Origine 门控假设：113 个含 Supply 的生成器里 11 个不在策略图、16 个门控不可达；132 槽中 121 在策略图、116 可达到（门控假设）。120571 静态 30 策略但门控可达 29（121070 经 121071 只能到 120315）。别把静态策略数当运行时可到达数。
15. Strategy #121101（AI Defense）没有任何 Supply 槽；AI Tuto 1/2/3/4 也没有 Supply。别以为每条 AI 策略都有补给宏；检查具体 GeneratorList。
16. PoolType=61 只出现在 2 个未用 Tuto 对象；不要用于普通遭遇战或当作『补给池类型』；它与 PoolModelList 在原版严格互斥，混写未测。
17. TPoolElement TypePriority 是 0 基 TEnumUnitTypeForPool 索引（70 项），不是直接单位类型 id；不要把 T-34 的 TypeUnitValue/Family 直接写进去。
18. 原版 TPoolElement 的 Required/FixedNb/Price 组合有明确语义：陆地补给元素 [62,13] Price20 Nb2 Required=True、FixedNb 缺省；海上 [57] Price200 Nb1 FixedNb=True、Required=False。不要默认把两个池互换后仍等价。
19. 未启动游戏：所有字段语义（GT4、MF、NM、ProdProperties、PoolType 61）都是基于 NDF/EXE 名称与分布的推断；tests 全为 not_run，由 lead 统一测试通道执行。

## 10. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

### SUP-T1-poollist-typepriority-defines-supply-units — `not_run`

- **what**：验证 PoolModelList→TPoolElement.TypePriority 是否真的决定 AI 生产的补给兵种。用单策略 AI Attack #119926 的 FirstGenerator #119956（[Capture, Attack×4, Deploy, Supply(120315)]，7 项）做克隆生成器。A=原版 120315（[120567,120568]）；B=clone 宏并把 PoolModelList 只留 clone 的 120567（[62 Supply,13 ArmSupply]，Price20,Nb2,Required）；C=只留 120568（[57 NavalSupply]，TPoolModel.PoolType=2，Price200,Nb1,FixedNb）；D=改成 clone 的 120978（[64 SupplyHeli,13,62]，Price150,Nb1）。同图、同难度、同种子 AI 对 AI 至少 3 局/档，记录 AI 新买的补给单位类型/数量/时刻（补给车/装甲补给/补给舰/补给直升机）及是否补给友军。判读：B 只出陆上补给、C 只出船、D 只出补给直升机 → 池 TypePriority 生效；完全无差 → 该池可能不用于生产或需池/地图条件。
- **result**：not_run（未启动游戏；由 lead 统一测试通道执行）

### SUP-T2-maintainforever-flag — `not_run`

- **what**：验证 MaintainForever=True 是否让补给宏永久维持。用 #119956 末尾的 120315 克隆替换：A=原版 True；B=删 MaintainForever；C=写 MaintainForever=False。同图同难度 AI 对 AI ≥3 局，20 分钟或直到战斗结束；记录补给单位被击毁/消失后 AI 是否继续买、补给任务是否结束、是否影响胜负。判读：B/C 不再补买或提前结束 → MaintainForever 是永久维持开关；若仍一样 → 该字段可能只对特定状态有效，或是别的含义。
- **result**：not_run（未启动游戏）

### SUP-T3-gt4-maintain-vs-normal-supply — `not_run`

- **what**：验证只有 GenerationType=4 的 Supply_Maintain 是否提供与带池的 GT1 Supply 不同/相同的补给。用 #119956 的末尾槽：A=原版 120315（GT1+PP+PML+MF）；B=120571（仅 GT4）；C=clone 120571 并设 GenerationType=1；D=clone 120315 并设 GenerationType=4。记录 AI 是否产出补给单位、产出时刻/数量、是否持续、是否报错。判读：B 与 A 有同类补给行为而 C/D 变 → GT4=维持型；B 无任何补给而 A 有 → 120571 必须依赖另一状态触发（例如已有补给任务）。
- **result**：not_run（未启动游戏）

### SUP-T4-pooltype-61-tutorial-preset — `not_run`

- **what**：验证 PoolType=61 是否是 Tuto 4/5 的预置补给池以及为何 121164/121175 0 入边。① AI Attack #119926 的 #119956 末尾替换为 121164 / 121175（PoolType=61，无 PML）；② AI Tuto 4（推认 121169；FirstGenerator 121165；生成器 121166 无 Supply）末尾追加一个 121164；③ AI Tuto 5（推认 121185；FirstGenerator 121181；生成器 121182 现有 120571）把 idx2 换成 121175。A=未改教程；观察各变体补给单位是否出现、类型/数量、是否崩溃。判读：只在教程上下文、只对相应编号出现补给 → 61 是教程预设池编号；普通图无补给 → 不能用于遭遇战。
- **result**：not_run（未启动游戏）

### SUP-T5-pool-element-price-nb-required — `not_run`

- **what**：验证 TPoolElement 的 Price/Nb/Required 对补给采购数量的影响。clone #120567（NeutralSupply，[62,13], Price20, Nb2, Required=True）与唯一元素 #120705，配 clone 的 120315 放入 #119956 末尾：A=原版；B=Price 20→200；C=Nb 2→1；D=Nb 2→4；E=Required True→缺省。记录 10–20 分钟内补给单位总件数/类型/是否有空窗。判读：Nb/Required 改变数量或出现强制 → 与 TPoolElement 深档一致；Price 更像价格档，变动是否影响选取需要看结果。
- **result**：not_run（未启动游戏）

### SUP-T6-missing-field-defaults — `not_run`

- **what**：找出缺字段默认值并验证能否只靠部分字段工作。以 120315 clone 为底，分别删掉 ProdProperties / NumberOfMacro / MaintainForever / PoolType（原已无）或将 GT1 改 4；再以 120571 clone 为底加回 PoolModelList+PP+NM+MF 但保留 GT4。用 #119956 末尾替换，A=原版；观察加载日志、AI 是否生产补给、游戏是否报错。判读：删除某字段仍行为相同 → 缺省等价值；不同 → 缺省不是 0/False。特别要确认纯 GT4 无池对象（120571）是否单独可工作。
- **result**：not_run（未启动游戏）

### SUP-T7-sharing-and-isolation — `not_run`

- **what**：验证共享对象的影响范围并建立安全改法。A=原版；B=不改宏、只把共享池 120568（被 120315、120540、120990、120994 引用）的元素 120706 Nb 1→2；C=只改 120567 的元素 120705 Price 20→200；D=克隆 120315 及其池/元素后改 clone，再换 #119956 的引用。比较 119926（用 120315）、119946/119947（120492 同时用 120571 与 120315）、119952/119953（120540）等策略的补给变化。判读：B/C 多策略一起变、D 只 119926 变 → 共享是对象的真实同体，必须连池克隆。
- **result**：not_run（未启动游戏）

### SUP-T8-unreferenced-objects-dead-check — `not_run`

- **what**：验证 4 个 0 入边 Supply 是否仍可被引擎执行。把 #119956 末尾 120315 依次换成 120990 Supply_defense、120994 Supply_attaque（均有完整 PML+MF=True）以及 121164/121175（PoolType=61，无 PML）。用 AI Attack #119926 做 3 组；另在 Tuto 4/5 追加 121164/121175。记录是否产补给、是否有报错、是否被忽略。判读：120990/120994 能产 → 是闲置备用模板；完全无效 → 是废弃/需场景脚本。
- **result**：not_run（未启动游戏）

### SUP-T9-repeated-supply-slots — `not_run`

- **what**：验证同一生成器里重复 Supply 槽是否是原版有意的加权。用 #119956 克隆生成器：A=原版 1 个 120315；B=末尾重复 2 个 120315；C=连续 3 个（仿 121019）；D=用 120571+120315 各 1（仿 120492）。同图同难度每档 ≥3 局，记录前 10–20 分钟补给单位数/补给窗口/是否挤占其他购买。判读：B/C 数量约倍数增长 → 重复槽是权重/多次触发；若与 A 相同 → 重复是历史遗留或只是按顺序冗余。
- **result**：not_run（未启动游戏）

### SUP-T10-numberofmacro — `not_run`

- **what**：验证 NumberOfMacro 是否控制同宏生成/保留的份数。以 120315 clone 为底：A=NM1（原版）；B=NM2；C=NM3；同时另做『NM1 但 GeneratorList 写 2 次』。用 #119956 末尾替换，记录补给单位数量与补给任务是否并行。判读：B/C 与重复槽等价或更多 → NM 控制数量；完全无差 → 可能是别的含义或被 GeneratorList 覆盖。
- **result**：not_run（未启动游戏）

### SUP-T11-remove-supply-from-one-strategy — `not_run`

- **what**：验证去掉 Supply 条目对某策略的补给行为/可持续性影响。取单策略 AI Attack #119926 的 FirstGenerator #119956：A=原版；B=删掉末尾 Supply 槽（只删这个生成器，不动共享 120335 等）；C=把末尾 Supply 换成 clone 的 Wait；D=把 120571 换成 120315 或反之。同图同难度 ≥3 局，记录 AI 是否仍购买补给、补给是否短缺、Attack 是否继续。判读：B/C 中 AI 仍购买 → 有其它 Supply 槽/默认逻辑；不再购买 → 这些槽就是补给来源，Supply 确与补给维持有关。
- **result**：not_run（未启动游戏）

## 11. 未解 / 待验证（open_questions）

1. GenerationType=4 的精确含义是什么？Supply 只有 4（两个 *Maintain* 裸对象），没有 8；跨类还有 4/8 两个 *Maintain* 值（例如 Capture_Maintain=4 与 Capture_Maintain_Launched/DEF=8；Attack_Maintain=8 与 Attack_Maintain_EvenNotLaunched=4）。没有官方枚举成员名（NDF/EXE 只有 TMacroActionGenerationType 类型名），4 与 8 的差别未证（SUP-T3）。
2. MaintainForever=True（6 个带池对象）与 GenerationType=4（2 个无池对象）各自/叠加的语义是什么？为什么 120571/120999 名字叫 *Maintain* 却只有 GT4、没有 MaintainForever；而 6 个带池 Supply 都写 MF=True、名字却不含 Maintain？需要 SUP-T2/T3/T6。
3. PoolType=61 指向哪个预置池表？为什么 121164/121175 两个 Tuto Supply 都 0 入边（Tuto 4 的 121166 没有 Supply；Tuto 5 的 121182 实际用 120571 而不是 121175）？它们是死模板、被脚本按名/ID 硬编码读，还是当时遗留（SUP-T4）？
4. TProdProperty 的枚举值 2 与 6 各代表什么？为什么 Supply 的 8 个对象全部固定 [2,6]（Harass 唯一对象也是 [2,6]）？这控制的是可生产单位类别、AI 任务阶段、还是可用补给类型？
5. NumberOfMacro 的默认值/确切含义：Supply 只在 8 个对象上写 1；GT4 裸对象不写。改 2/3 是否改变补给单位数量，还是只影响调度（SUP-T10）？
6. GeneratorList 中同一 Supply 对象重复出现（121019 ×3、120290/120305 ×2 等）是否只是权重/多次触发的原版写法？它与 NumberOfMacro 是否相关/相乘（SUP-T9/T10）？
7. TMacroAction_Supply 的运行时行为：是何时、从哪买/生成补给单位？生成后是否一直存在（直到死亡）？是否自动派去给别的部队补给？『La mission de supply s'est terminée (toutes les untiés mortes?)』的结束条件到底是什么？
8. RTTI 中的 TTreeGenerator_ManageSupply、TTreeGenerator_ManageSupplyUnit、TTreeGenerator_ManageHelicoIdleToSupply 各在 Supply 宏生命周期里做什么（哪些单位/阶段/直升机专用逻辑）？只知类名，无函数级数据流。
9. 120990 Supply_defense 与 120994 Supply_attaque 名字分别是防御/攻击，但 0 入边；对应池 120976 DefSupply / 120978 ATKSupply 也只被它们引用。它们是废弃原型、被某个未打包策略使用，还是脚本/未来内容？
10. 2 个额外补给池 121251 PoolModel_NeutralSupply_T_2KW、121253 PoolModel_Ravitaillement_Marine_T_2KW 只被 wrapper 125991 引用；7 个 TEugBListPBaseClass wrapper 全部 0 入边。这些 PoolModelList_* 是旧版/编辑器遗留列表吗？2KW 是哪张图/模式？
11. 策略 #121070 静态引用 120571（经 119956/120317/120319），但门控可达只到 FirstGenerator 121071，那里只有 120315 而没有 120571。121070 是否本来就只打算用 120315 的补给？
12. 为什么 6 个策略没有 Supply：120254 (#120254)、121101 AI Defense、121130 AI Tuto 1、121143 AI Tuto 2、121155 AI Tuto 3、121169 (#121169，推认 AI Tuto 4)？是这些策略设计上不需要补给、还是遗漏/由别的机制供给？
13. 120455 Supply_neutre_T_BvD 名称里的 T_BvD 是什么（与 Attack_Anywhere_BvD 等是同一后缀族）？它与 120315 的池只是副本 120602/120603，是否依赖不同的地图/阵营条件？
14. TPoolElement.TypePriority=13/57/62/64 在 TEnumUnitTypeForPool 的直译名分别是 ArmSupply / NavalSupply / Supply / SupplyHeli——它们实际对应哪些具体单位类别（补给卡车、装甲补给、补给舰、补给直升机）以及是否有地图限制？
15. GenerationType 全宏族的 2/3/5/6/9 在 Supply 都不出现；如果给 Supply 写这些值会怎样（忽略/报错/行为）？
16. PoolModelList 各项的先后顺序是否有优先级语义？6 个 tuple 中 [120567,120568] vs [120568,120567] 未在原版出现，换序是否有差别未测（SUP-T5）。
17. 缺失字段/显式 False 的默认值未知：ProdProperties 缺省、MaintainForever=False、NumberOfMacro 缺省、PoolType 缺省、pool list 空表各自会怎样（SUP-T6）。

## 12. 证据与来源

### 12.1 关键证据（本轮只读重算）

- 数据指纹：data/ndf/everything.ndfbin 1,578,004 B，SHA-256 6b829a65…9dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR（路径全唯一）。
- 类 index 336；10 个对象（120315, 120455, 120540, 120555, 120571, 120990, 120994, 120999, 121164, 121175）；10/10 TOPO 顶层；10/10 有唯一 EXPR（$/GFX/Everything/ 后为 Supply_neutre…Supply_neutre_Tuto_5）；0 ClassNameForDebug、0 字符串字段。
- 声明属性 6 个（1852 GenerationType、1853 ProdProperties、1854 PoolModelList、1855 NumberOfMacro、1856 MaintainForever、1918 PoolType）；fill 10/10、8/10、6/10、8/10、6/10、2/10；10/10 只含声明内字段；8 种完整签名。
- 全库递归扫 ObjectReference：入边只有 132 条 TSequenceGeneratorDescriptor_Wargame.GeneratorList 引用（113 个不同生成器、6 个 Supply 对象、114 个 (generator,Supply) 对）；无其它类/属性；0 悬空/错类。
- 132 / 1,054 槽 = 12.52%；113/152 生成器（74.34%）、35/41 策略（85.37%）含 Supply；每生成器 1/2/3 个 Supply 槽的生成器数 = 95/17/1；只有 120492 同时含 2 个不同 Supply 对象（120571 idx4 + 120315 idx8）。
- 槽位：index 0 从不出现；index 1..8 分布 7/29/33/19/19/19/4/2；末位 32/132；平均相对位置（index/(len−1)）=0.6206、中位 0.6；前项 Capture54/Attack27/Defense19/Supply17/Deploy7/AirStrike7/Reco1；后项 AirStrike65/(end)32/Supply17/Defense9/Reco5/Capture2/Attack1/Wait1。
- 120571 Supply_Maintain 78 槽 / 78 生成器 / 30 静态策略（29 门控可达）；120315 Supply_neutre 44 / 29 / 28；120455 3/2/2；120540 2/1/2；120555 2/1/2；120999 3/3/1。全库宏对象引用排行：120569 Capture 108、120578 AirStrike 84、120571 Supply 78（第 3）。
- 4 个 0 入边对象：120990 Supply_defense、120994 Supply_attaque、121164 Supply_neutre_Tuto_4、121175 Supply_neutre_Tuto_5。
- 6 个 PML 对象 → 12 条 ObjectReference（class index 346 TPoolModel）→ 7 个池 → 7 个 TPoolElement（每个池 1 个）；6 种 tuple、长度 1/2/3 = 1/4/1；无重复/无悬空。
- 7 个池的元素：120705 [62 Supply,13 ArmSupply] Price20 Nb2 Required=True；120798 同；120977 同；120706 [57 NavalSupply] Price200 Nb1 FixedNb=True；120799 同；120905 [57,62] Price200 Nb1 FixedNb=True；120979 [64 SupplyHeli,13,62] Price150 Nb1 Required=True。全部 TransportTypePriority=[]。
- 池共享：120568=4 个宏（120315/120540/120990/120994）、120567=2（120315/120540）、120668=2（120540/120555），其余 4 池各 1。TPoolModel.PoolType=2 的池：120568/120603/120668；其余 4 池无 PoolType。
- 额外未用：121251/121253 两个补给池（宏引用 0，仅 wrapper 125991 引用）；7 个 TEugBListPBaseClass wrapper（125971/125972/125973/126002/126010/126018/125991）0 入边、不是 TPoolModel。
- EXE/RTTI（只读）：RTTI 12043 TMacroActionDescriptor_Supply、12044 TMacroAction_Supply、12045 TTreeGenerator_ManageSupply、12069 TTreeGenerator_ManageHelicoIdleToSupply、12074 TTreeGenerator_ManageSupplyUnit；类 ctor 0x1047200（名称 VA 0x19f4ee0；类静态 [0x2058d08]；工厂 0x1067350 分配 0x48；vtable 0x19f4e10）；未发现写 [0x2058d08] 的字段注册函数；基类注册 0x10742b0 注册 10 个字段。
- EXE 专属调试串 VA 0x19f4f00（在 0x106e084 被 push）："La mission de supply s'est terminée (toutes les untiés mortes?)"（补给任务结束（所有单位都死了？））。基类字段串 0x19f5168 起；Supply 专属的字段注册串没有额外字段。
- T-34 闭包 295 对象 / 107 类：Supply=0、TMacroActionDescriptor_*=0、TSequenceGeneratorDescriptor_Wargame=0、TPoolModel=0；data/editor/project.json 0 命中。
- 社区资料：WGRD Mod Toolkit 的 units.md/decks.md 无 MacroAction/PoolModelList/MaintainForever；rd_mod DATA_MODEL.md 只到 IAStratModule；ResidentMario 手册只到 TIAStratModule；Steel Division 官方 Modding Manual 只有 strategy/TSequenceGeneratorDescriptor/MacroAction 概览；未找到 Supply 字段级说明。

### 12.2 来源清单

- docs/modules/DEEP_PLAN.md:27–47（§2 深度档案全部键）、:54–63（只读边界）
- data/reports/schema_reference.json › TMacroActionDescriptor_Supply（10 objects；GenerationType/NumberOfMacro/ProdProperties/MaintainForever/PoolModelList/PoolType；fill 1.0/0.8/0.8/0.6/0.6/0.2）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR；只读 core/ndf.py 解析）
- docs/UNIT_SCHEMA.md:324,335,336,408,448（TSequenceGeneratorDescriptor_Wargame 152 / 3；TPoolModel 84 / 2；TIAStratModuleDescriptor 78 / 5；TMacroActionDescriptor_Supply 10 / 6；Reco 4 / 7）
- docs/NDF_DATA_GRAMMAR.md（NDF 类型/可空性/取值与 375 类概览；只作格式参考；无 Supply 专属条目）
- docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json / .md（152 生成器 / 1,054 槽 / 85 种类序 / macro_action_anatomy；Supply 132 槽、6 在用对象；策略表、Origine 门控、120335 共享 11 策略）
- docs/modules/deep/TMacroActionDescriptor_Attack.json / .md（宏族 GenerationType 分布、EXE 基类注册 0x10742b0、无独有字段方法、PoolType 分域、GeneratorList 共享/可达）
- docs/modules/deep/TMacroActionDescriptor_Capture.json / .md（宏族对照 50/266/10 属性；PoolType 31–34；Maintain 模式）
- docs/modules/deep/TMacroActionDescriptor_Defense.json / .md（9 属性、GT 1/4/5/7/8、PoolType 11–13）
- docs/modules/deep/TMacroActionDescriptor_AirStrike.json / .md（GT 1/4/7/8、PoolType 81–82、Maintain 模式）
- docs/modules/deep/TMacroActionDescriptor_Wait.json / .md（2 属性、GT 7/1、GenerationType 跨类分析、GeneratorList 放置/可达方法）
- docs/modules/deep/TMacroActionDescriptor_Test.json / .md（GT3、PP[1,7]、非顶层、TestType）
- docs/modules/deep/TMacroActionDescriptor_Deploy.json / .md（GT7、PoolType 1、FirstGenerator）
- docs/modules/deep/TPoolModel.json / .md（84 池 / 335 元素；ModelList、PoolType=2 海上；wrapper 列表）
- docs/modules/deep/TPoolElement.json / .md（TypePriority 70 项枚举表含 13 ArmSupply、57 NavalSupply、62 Supply、64 SupplyHeli；Price/Nb/Required/FixedNb）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md（SupplyCapacity/SupplyRange/SupplyPriority/FuelSupplyBySecond… 是单位模块级补给；没有 MacroAction/PoolModelList/MaintainForever）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md（ProductionPrice / ProductionTime 等；没有 Supply 宏条目）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md（仅 `IAStratModule | TIAStratModuleDescriptor | 4,454 | AI 行为偏好`；无 MacroAction/PoolModel）
- archive/shelved/reverse_engineering/re_rtti.txt:11912–11917（TMacroActionGenerationType、TProdProperty traits）、12005–12006（TMacroActionDescriptor_Wargame、TMacroActionDescriptor）、12043–12045（Supply、TMacroAction_Supply、TTreeGenerator_ManageSupply）、12069/12074（ManageHelicoIdleToSupply、ManageSupplyUnit）
- archive/shelved/reverse_engineering/re_xrefs.pkl（只读 xref 索引：0x19f4ee0→0x1047263；0x19f4f00→0x106e084）
- archive/shelved/tools_legacy/re_pe.py（只读 PE VA↔offset）；data/orig/WarGame3.exe.orig（30,103,040 B；SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE）
- Eugen Systems, Steel Division: Normandy 44 Modding Manual — AI 节：https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf（AI 叫 strategy；AI 沿 TIAGeneralStrategyTransition 在 TSequenceGeneratorDescriptor 间移动；TSequenceGeneratorDescriptor 描述当前优先级；Most MacroActions control unit groups with specific objectives；需要 TPoolModel 对象）
- ResidentMario, Wargame_Internal_Values_Manual.tex（archive 本地副本由前任提取到 %TEMP%/wrd_deep/rm_internal.tex；%TIAStratModule% 只有一句『contains a few hard-coded numerical references used for internal AI orchestration』；无 MacroAction/Pool/GenerationType 条目）
- web_search 2026-12-21："TMacroActionDescriptor_Supply"/"Supply_Maintain"/"MaintainForever" "Wargame Red Dragon"/"TPoolModelList" Wargame AI 等 —— 未找到 Wargame 专页、枚举表或字段说明；仅检索到 SD44 官方 Modding Manual 与 WGRD 一般页，未采用为字段级证据。
- %TEMP%/wrd_deep/supply_agg.py、supply_stats.py、supply_exe1.py–supply_exe5.py、supply_wrappers.py、build_supply_json.py（本轮只读脚本；可复算）

### 12.3 方法 / 边界

- **只读**：本轮只读取 `data/ndf/everything.ndfbin`（`core/ndf.py` 全量解析）、现有深档 JSON、`archive/` 里的社区资料与 `data/orig/WarGame3.exe.orig`/安装的 WarGame3.exe（同哈希）；写出的工作区文件只有本档与 `data/modules/deep/TMacroActionDescriptor_Supply.json`，脚本写在 `%TEMP%/wrd_deep/`。未启动游戏、未改 NDF、未改其它存档。
- **计数口径**：对象数=class index 336 的对象；入边=所有对象属性递归展开 ObjectReference（含 List/Map/MapList）后 target 命中 Supply 的条数；槽=GeneratorList 里的对象引用出现次数（包括重复）；策略数为 `TSequenceGeneratorDescriptor_Wargame.json` 的 strategy_ids 并集；可达性沿用其 Origine 门控假设（从 FirstGenerator 沿本策略 TransitionList BFS）——**Origine 是否硬门控未实测**。
- **EXE 边界**：只读 pefile+capstone + xref 索引；没有运行、没有调试器、没有函数级数据流追踪；`TTreeGenerator_*` 类名/字符串/字段注册只能证明结构，不证明调用次序。
- **未知优先**：任何字段的运行语义（GT4 vs 8、MF、NM、TProdProperty 2/6、PoolType 61）都未实测，不能当作结论；按 §10 的 tests 验证。

### 12.4 复核步骤

- 1) core/ndf.py load data/ndf/everything.ndfbin（只读）；按 class index 336（n.classes.index('TMacroActionDescriptor_Supply')）过滤 10 个对象；用 n.properties 把 pid 1852/1853/1854/1855/1856/1918 映射到名字，raw props 即得到 field_distributions / property_signatures。
- 2) 入边：递归展开所有对象的 T_LIST / T_MAPLIST / T_MAP / T_OBJECTREF；对 target id ∈ 10 的引用收集 source class/property/path → 132 条 GeneratorList 边 / 113 个生成器；无其它来源。
- 3) 出边：遍历 10 个对象的 PoolModelList 项，读 ObjectReference 第一字段 target id 与第二字段 class index（346）；统计 12 条 / 7 池 / 6 tuple；池/元素详情取自 TPoolModel.json、TPoolElement.json（也直接读 both 的 ModelList + TypePriority 复核）。
- 4) EXPR：n.sections['EXPR'] 原始树，节点 u32 token、u32 oid、u32 count；子节点偏移 = 当前偏移 +12 + relative；字符串表为 n.trans；oid != 0xffffffff 即导出；10 个 Supply id 全有唯一 $/GFX/Everything/<name>。
- 5) 生成器/策略可达：读 data/modules/deep/TSequenceGeneratorDescriptor_Wargame.json 的 instances（strategy_ids / in_strategy_graph / reachable_strategy_ids）与 strategy_table（41）；把 Supply 的 generator_ids 连接上去，并重算含 Supply 槽位的策略 pattern。
- 6) EXE：只读 pefile+capstone（archive/shelved/tools_legacy/re_pe.py）与 archive/shelved/reverse_engineering/re_xrefs.pkl；读 RTTI 行、字符串、xref。反汇编 0x1047200（Supply ctor）、0x1067350（agent/工厂）、0x10742b0（base registration）、0x106e020/0x106e084（Supply 调试串）、0x10741xx–0x1074280（兄弟注册）；扫描 [0x2058d08] 的 .text 立即数，确认无子类字段注册。
- 7) 本档生成脚本：%TEMP%\wrd_deep\supply_agg.py → supply_agg.json；supply_stats.py → supply_slots.json；supply_wrappers.py；supply_exe1.py–supply_exe5.py；build_supply_json.py / build_supply_md.py。所有数字均可按上述步骤独立复算。

### 12.5 RTTI / EXE 关键证据

| 项 | 地址/行 | 说明 |
|---|---|---|
| `TMacroActionDescriptor_Supply` | RTTI 12043 | RTTI 类名 |
| `TMacroAction_Supply` | RTTI 12044 | 运行时对象类 |
| `TTreeGenerator_ManageSupply` | RTTI 12045 | 行为树生成器：管理补给 |
| `TTreeGenerator_ManageHelicoIdleToSupply` | RTTI 12069 | 直升机补给待机/补给相关 |
| `TTreeGenerator_ManageSupplyUnit` | RTTI 12074 | 单个补给单位管理 |
| Supply 类 ctor | 0x1047200–0x10472a3 | 名称 VA 0x19f4ee0；类静态 [0x2058d08]；工厂 0x1067350；运行时 0x48 B；vtable 0x19f4e10 |
| Supply 专属调试串 | 0x19f4f00；xref 0x106e084 | `La mission de supply s'est terminée (toutes les untiés mortes?)` |
| 基类字段注册 | 0x10742b0 | 10 个字段；+0x0c GT、+0x10 PP、+0x20 PML、+0x30 PoolType、+0x34/38/3c 比例、+0x40 NM、+0x44 MF、+0x45 MaintainDescriptor |
| Supply 子类注册 | 无 | 0x1073e10–0x1074480 之间无写 [0x2058d08] 的字段注册；Supply 没有额外字段 |
| 兄弟额外字段 | 0x1074120/150/180/210/240/280 | AirStrike/Attack/Capture/Reco/Test/Wait 的独有字段（见 §7.2 与 JSON rtti_exe_evidence） |
| 基类公共调试串 | 0x19f5310（xref 0x1080e24） | `Toutes les unites sont mortes et il n'y a ni production infinie, ni renfort` |

## 附录 A：113 个含 Supply 的生成器

（按 id 排序；`positions` 为 0 基 index；`ids` 为对应 Supply 对象；`in graph` = 是否在策略图；`reach` = 是否门控可达生成器；策略名为该生成器 strategy_ids 的名称集合。）

| 生成器 | len | Supply index | Supply id | n | in graph | reach | 策略（id/名称） |
|---|---|---|---|---|---|---|---|
| 119956 | 7 | 6 | 120315 | 1 | Y | Y | 119926 AI Attack、121070 #121070 |
| 119959 | 7 | 5,6 | 120315,120315 | 2 | Y | Y | 119927 AI Defense Progressive |
| 119973 | 5 | 4 | 120315 | 1 | Y | Y | 119928 AI Defense Ultime |
| 119979 | 6 | 5 | 120315 | 1 | Y | Y | 119929 AI Rush |
| 119983 | 7 | 5,6 | 120315,120315 | 2 | Y | Y | 119930 AI alamo |
| 119992 | 6 | 4,5 | 120315,120315 | 2 | Y | Y | 119931 AI Attack |
| 120001 | 7 | 5,6 | 120315,120315 | 2 | Y | Y | 119932 AI Defense Progressive |
| 120015 | 5 | 4 | 120315 | 1 | Y | Y | 119933 AI Defense Ultime |
| 120021 | 6 | 5 | 120315 | 1 | Y | Y | 119934 AI Rush |
| 120025 | 7 | 5,6 | 120315,120315 | 2 | Y | Y | 119935 AI alamo |
| 120034 | 7 | 5,6 | 120315,120315 | 2 | Y | Y | 119936 AI Attack |
| 120043 | 7 | 5,6 | 120315,120315 | 2 | Y | Y | 119937 AI Defense Progressive |
| 120057 | 5 | 4 | 120315 | 1 | Y | Y | 119938 AI Defense Ultime |
| 120063 | 6 | 5 | 120315 | 1 | Y | Y | 119939 AI Rush |
| 120067 | 7 | 5,6 | 120315,120315 | 2 | Y | Y | 119940 AI alamo |
| 120076 | 7 | 6 | 120315 | 1 | Y | Y | 119941 AI Attack |
| 120079 | 7 | 5,6 | 120455,120455 | 2 | Y | Y | 119942 AI Defense Progressive |
| 120093 | 7 | 6 | 120455 | 1 | Y | Y | 119943 AI Attack |
| 120096 | 5 | 4 | 120315 | 1 | Y | Y | 119944 AI Attack |
| 120099 | 4 | 1,2 | 120315,120315 | 2 | Y | Y | 119945 AI Attack |
| 120103 | 7 | 4,5 | 120315,120315 | 2 | Y | Y | 119946 AI Attack |
| 120108 | 5 | 3 | 120315 | 1 | Y | Y | 119947 AI Attack |
| 120255 | 6 | 4,5 | 120315,120315 | 2 | Y | Y | 119949 AI Attack |
| 120264 | 7 | 6 | 120315 | 1 | Y | Y | 119950 AI Defense Progressive |
| 120275 | 10 | 6 | 120315 | 1 | Y | Y | 119951 #119951 |
| 120290 | 8 | 5,6 | 120540,120540 | 2 | Y | Y | 119952 AI Defense Progressive、119953 AI Defense Progressive |
| 120305 | 6 | 3,4 | 120555,120555 | 2 | Y | Y | 119954 AI Defense Progressive、119955 AI Defense Progressive |
| 120317 | 4 | 3 | 120571 | 1 | Y | Y | 119926 AI Attack、121070 #121070 |
| 120319 | 5 | 2 | 120571 | 1 | Y | Y | 119926 AI Attack、121070 #121070 |
| 120325 | 5 | 2 | 120571 | 1 | Y | Y | 119927 AI Defense Progressive |
| 120327 | 7 | 3 | 120571 | 1 | Y | Y | 119927 AI Defense Progressive |
| 120329 | 6 | 3 | 120571 | 1 | Y | Y | 119927 AI Defense Progressive |
| 120333 | 6 | 2 | 120571 | 1 | Y | Y | 119927 AI Defense Progressive、119932 AI Defense Progressive、119937 AI Defense Progressive |
| 120335 | 8 | 2 | 120571 | 1 | Y | Y | 119927 AI Defense Progressive、119930 AI alamo、119931 AI Attack、119932 AI Defense Progressive、119935 AI alamo、119936 AI Attack、119937 AI Defense Progressive、119940 AI alamo、119942 AI Defense Progressive、119949 AI Attack、121036 AI Defense |
| 120338 | 8 | 3 | 120571 | 1 | Y | Y | 119928 AI Defense Ultime |
| 120340 | 7 | 1 | 120571 | 1 | Y | Y | 119928 AI Defense Ultime |
| 120342 | 8 | 2 | 120571 | 1 | Y | Y | 119928 AI Defense Ultime |
| 120348 | 9 | 4 | 120571 | 1 | Y | Y | 119929 AI Rush、121121 Turtle AI |
| 120349 | 12 | 7 | 120571 | 1 | Y | N | 119929 AI Rush |
| 120351 | 8 | 3 | 120571 | 1 | Y | N | 119929 AI Rush |
| 120353 | 8 | 3 | 120571 | 1 | Y | N | 119929 AI Rush |
| 120357 | 10 | 4 | 120571 | 1 | Y | Y | 119930 AI alamo |
| 120359 | 10 | 3 | 120571 | 1 | Y | Y | 119930 AI alamo |
| 120361 | 9 | 3 | 120571 | 1 | Y | Y | 119930 AI alamo |
| 120373 | 5 | 2 | 120571 | 1 | Y | Y | 119932 AI Defense Progressive |
| 120375 | 7 | 3 | 120571 | 1 | Y | Y | 119932 AI Defense Progressive |
| 120377 | 6 | 3 | 120571 | 1 | Y | Y | 119932 AI Defense Progressive |
| 120381 | 6 | 2 | 120571 | 1 | Y | N | 119932 AI Defense Progressive |
| 120383 | 8 | 3 | 120571 | 1 | Y | Y | 119933 AI Defense Ultime |
| 120385 | 7 | 1 | 120571 | 1 | Y | Y | 119933 AI Defense Ultime |
| 120387 | 8 | 2 | 120571 | 1 | Y | Y | 119933 AI Defense Ultime |
| 120391 | 12 | 7 | 120571 | 1 | Y | Y | 119934 AI Rush |
| 120393 | 8 | 3 | 120571 | 1 | Y | Y | 119934 AI Rush |
| 120395 | 8 | 3 | 120571 | 1 | Y | Y | 119934 AI Rush |
| 120397 | 10 | 4 | 120571 | 1 | Y | Y | 119935 AI alamo |
| 120399 | 10 | 3 | 120571 | 1 | Y | Y | 119935 AI alamo |
| 120401 | 9 | 3 | 120571 | 1 | Y | Y | 119935 AI alamo |
| 120413 | 5 | 2 | 120571 | 1 | Y | Y | 119937 AI Defense Progressive |
| 120415 | 7 | 3 | 120571 | 1 | Y | Y | 119937 AI Defense Progressive |
| 120417 | 6 | 3 | 120571 | 1 | Y | Y | 119937 AI Defense Progressive |
| 120421 | 6 | 2 | 120571 | 1 | Y | N | 119937 AI Defense Progressive |
| 120423 | 8 | 3 | 120571 | 1 | Y | Y | 119938 AI Defense Ultime |
| 120425 | 7 | 1 | 120571 | 1 | Y | Y | 119938 AI Defense Ultime |
| 120427 | 8 | 2 | 120571 | 1 | Y | Y | 119938 AI Defense Ultime |
| 120431 | 11 | 4 | 120571 | 1 | Y | Y | 119939 AI Rush |
| 120433 | 8 | 3 | 120571 | 1 | Y | Y | 119939 AI Rush |
| 120435 | 8 | 3 | 120571 | 1 | Y | Y | 119939 AI Rush |
| 120437 | 10 | 4 | 120571 | 1 | Y | Y | 119940 AI alamo |
| 120439 | 10 | 3 | 120571 | 1 | Y | Y | 119940 AI alamo |
| 120441 | 9 | 3 | 120571 | 1 | Y | Y | 119940 AI alamo |
| 120448 | 4 | 3 | 120571 | 1 | Y | Y | 119941 AI Attack |
| 120450 | 5 | 2 | 120571 | 1 | Y | Y | 119941 AI Attack |
| 120457 | 5 | 2 | 120571 | 1 | Y | Y | 119942 AI Defense Progressive |
| 120459 | 7 | 2 | 120571 | 1 | Y | Y | 119942 AI Defense Progressive |
| 120461 | 6 | 2 | 120571 | 1 | Y | Y | 119942 AI Defense Progressive |
| 120465 | 6 | 2 | 120571 | 1 | Y | Y | 119942 AI Defense Progressive |
| 120470 | 4 | 2 | 120571 | 1 | Y | Y | 119943 AI Attack |
| 120472 | 5 | 2 | 120571 | 1 | Y | Y | 119943 AI Attack |
| 120477 | 4 | 3 | 120571 | 1 | Y | Y | 119944 AI Attack |
| 120479 | 5 | 2 | 120571 | 1 | Y | Y | 119944 AI Attack |
| 120483 | 6 | 5 | 120571 | 1 | Y | Y | 119945 AI Attack |
| 120485 | 8 | 3 | 120571 | 1 | Y | Y | 119945 AI Attack |
| 120492 | 9 | 4,8 | 120571,120315 | 2 | Y | Y | 119946 AI Attack、119947 AI Attack |
| 120495 | 6 | 4 | 120571 | 1 | Y | Y | 119946 AI Attack、119947 AI Attack |
| 120526 | 6 | 2 | 120571 | 1 | Y | Y | 119951 #119951 |
| 120528 | 6 | 1 | 120571 | 1 | Y | Y | 119951 #119951 |
| 120532 | 7 | 1 | 120571 | 1 | Y | Y | 119951 #119951 |
| 121019 | 8 | 5,6,7 | 120315,120315,120315 | 3 | Y | Y | 121036 AI Defense |
| 121020 | 7 | 2 | 120999 | 1 | Y | Y | 121036 AI Defense |
| 121021 | 8 | 2 | 120999 | 1 | Y | Y | 121036 AI Defense |
| 121022 | 7 | 1 | 120999 | 1 | Y | Y | 121036 AI Defense |
| 121039 | 6 | 5 | 120315 | 1 | Y | Y | 121053 Neutral AI |
| 121040 | 9 | 3 | 120571 | 1 | Y | Y | 121053 Neutral AI |
| 121041 | 8 | 3 | 120571 | 1 | Y | Y | 121053 Neutral AI |
| 121042 | 9 | 4 | 120571 | 1 | Y | Y | 121053 Neutral AI |
| 121054 | 6 | 4,5 | 120315,120315 | 2 | Y | Y | 121068 #121068 |
| 121055 | 9 | 2 | 120571 | 1 | Y | Y | 121068 #121068 |
| 121056 | 8 | 3 | 120571 | 1 | Y | Y | 121068 #121068 |
| 121071 | 8 | 7 | 120315 | 1 | Y | Y | 121070 #121070 |
| 121072 | 5 | 4 | 120571 | 1 | N | N | — |
| 121073 | 6 | 3 | 120571 | 1 | N | N | — |
| 121078 | 8 | 2 | 120571 | 1 | N | N | — |
| 121079 | 11 | 6 | 120571 | 1 | N | N | — |
| 121085 | 8 | 2 | 120571 | 1 | N | N | — |
| 121086 | 11 | 6 | 120571 | 1 | N | N | — |
| 121092 | 8 | 2 | 120571 | 1 | N | N | — |
| 121093 | 11 | 6 | 120571 | 1 | N | N | — |
| 121108 | 9 | 6,8 | 120315,120315 | 2 | Y | Y | 121121 Turtle AI |
| 121109 | 8 | 2 | 120571 | 1 | N | N | — |
| 121111 | 11 | 4 | 120571 | 1 | Y | Y | 121121 Turtle AI |
| 121112 | 8 | 3 | 120571 | 1 | N | N | — |
| 121113 | 8 | 3 | 120571 | 1 | N | N | — |
| 121182 | 14 | 2 | 120571 | 1 | Y | Y | 121185 #121185 |

## 附录 B：35 个含 Supply 的策略

| 策略 id | 名称 | FirstGenerator | Supply 生成器 | 槽 | Supply ids（门控可达 ids） |
|---|---|---|---|---|---|
| 119926 | AI Attack | 119956 | 119956,120317,120319 | 3 | 120315+120571（120315+120571） |
| 119927 | AI Defense Progressive | 119959 | 119959,120325,120327,120329,120333,120335 | 7 | 120315+120571（120315+120571） |
| 119928 | AI Defense Ultime | 119973 | 119973,120338,120340,120342 | 4 | 120315+120571（120315+120571） |
| 119929 | AI Rush | 119979 | 119979,120348,120349,120351,120353 | 5 | 120315+120571（120315+120571） |
| 119930 | AI alamo | 119983 | 119983,120335,120357,120359,120361 | 6 | 120315+120571（120315+120571） |
| 119931 | AI Attack | 119992 | 119992,120335 | 3 | 120315+120571（120315+120571） |
| 119932 | AI Defense Progressive | 120001 | 120001,120333,120335,120373,120375,120377,120381 | 8 | 120315+120571（120315+120571） |
| 119933 | AI Defense Ultime | 120015 | 120015,120383,120385,120387 | 4 | 120315+120571（120315+120571） |
| 119934 | AI Rush | 120021 | 120021,120391,120393,120395 | 4 | 120315+120571（120315+120571） |
| 119935 | AI alamo | 120025 | 120025,120335,120397,120399,120401 | 6 | 120315+120571（120315+120571） |
| 119936 | AI Attack | 120034 | 120034,120335 | 3 | 120315+120571（120315+120571） |
| 119937 | AI Defense Progressive | 120043 | 120043,120333,120335,120413,120415,120417,120421 | 8 | 120315+120571（120315+120571） |
| 119938 | AI Defense Ultime | 120057 | 120057,120423,120425,120427 | 4 | 120315+120571（120315+120571） |
| 119939 | AI Rush | 120063 | 120063,120431,120433,120435 | 4 | 120315+120571（120315+120571） |
| 119940 | AI alamo | 120067 | 120067,120335,120437,120439,120441 | 6 | 120315+120571（120315+120571） |
| 119941 | AI Attack | 120076 | 120076,120448,120450 | 3 | 120315+120571（120315+120571） |
| 119942 | AI Defense Progressive | 120079 | 120079,120335,120457,120459,120461,120465 | 7 | 120455+120571（120455+120571） |
| 119943 | AI Attack | 120093 | 120093,120470,120472 | 3 | 120455+120571（120455+120571） |
| 119944 | AI Attack | 120096 | 120096,120477,120479 | 3 | 120315+120571（120315+120571） |
| 119945 | AI Attack | 120099 | 120099,120483,120485 | 4 | 120315+120571（120315+120571） |
| 119946 | AI Attack | 120103 | 120103,120492,120495 | 5 | 120315+120571（120315+120571） |
| 119947 | AI Attack | 120108 | 120108,120492,120495 | 4 | 120315+120571（120315+120571） |
| 119949 | AI Attack | 120255 | 120255,120335 | 3 | 120315+120571（120315+120571） |
| 119950 | AI Defense Progressive | 120264 | 120264 | 1 | 120315（120315） |
| 119951 | #119951 | 120275 | 120275,120526,120528,120532 | 4 | 120315+120571（120315+120571） |
| 119952 | AI Defense Progressive | 120290 | 120290 | 2 | 120540（120540） |
| 119953 | AI Defense Progressive | 120290 | 120290 | 2 | 120540（120540） |
| 119954 | AI Defense Progressive | 120305 | 120305 | 2 | 120555（120555） |
| 119955 | AI Defense Progressive | 120305 | 120305 | 2 | 120555（120555） |
| 121036 | AI Defense | 121019 | 120335,121019,121020,121021,121022 | 7 | 120315+120571+120999（120315+120571+120999） |
| 121053 | Neutral AI | 121039 | 121039,121040,121041,121042 | 4 | 120315+120571（120315+120571） |
| 121068 | #121068 | 121054 | 121054,121055,121056 | 4 | 120315+120571（120315+120571） |
| 121070 | #121070 | 121071 | 119956,120317,120319,121071 | 4 | 120315+120571（120315） |
| 121121 | Turtle AI | 121108 | 120348,121108,121111 | 4 | 120315+120571（120315+120571） |
| 121185 | #121185 | 121181 | 121182 | 1 | 120571（120571） |

**6 个无 Supply 的策略**：120254 #120254；121101 AI Defense；121130 AI Tuto 1；121143 AI Tuto 2；121155 AI Tuto 3；121169 #121169。

## 附录 C：对象 → 生成器 / 策略索引

| 对象 id | EXPR | 生成器（Slot index） | 策略 ids | 可达策略 ids |
|---|---|---|---|---|
| 120315 | `Supply_neutre` | 119956[6]、119959[5,6]、119973[4]、119979[5]、119983[5,6]、119992[4,5]、120001[5,6]、120015[4]、120021[5]、120025[5,6]、120034[5,6]、120043[5,6]、120057[4]、120063[5]、120067[5,6]、120076[6]、120096[4]、120099[1,2]、120103[4,5]、120108[3]、120255[4,5]、120264[6]、120275[6]、120492[8]、121019[5,6,7]、121039[5]、121054[4,5]、121071[7]、121108[6,8] | 119926,119927,119928,119929,119930,119931,119932,119933,119934,119935,119936,119937,119938,119939,119940,119941,119944,119945,119946,119947,119949,119950,119951,121036,121053,121068,121070,121121 | 119926,119927,119928,119929,119930,119931,119932,119933,119934,119935,119936,119937,119938,119939,119940,119941,119944,119945,119946,119947,119949,119950,119951,121036,121053,121068,121070,121121 |
| 120455 | `Supply_neutre_T_BvD` | 120079[5,6]、120093[6] | 119942,119943 | 119942,119943 |
| 120540 | `Supply_Mixte` | 120290[5,6] | 119952,119953 | 119952,119953 |
| 120555 | `Supply_Marine` | 120305[3,4] | 119954,119955 | 119954,119955 |
| 120571 | `Supply_Maintain` | 120317[3]、120319[2]、120325[2]、120327[3]、120329[3]、120333[2]、120335[2]、120338[3]、120340[1]、120342[2]、120348[4]、120349[7]、120351[3]、120353[3]、120357[4]、120359[3]、120361[3]、120373[2]、120375[3]、120377[3]、120381[2]、120383[3]、120385[1]、120387[2]、120391[7]、120393[3]、120395[3]、120397[4]、120399[3]、120401[3]、120413[2]、120415[3]、120417[3]、120421[2]、120423[3]、120425[1]、120427[2]、120431[4]、120433[3]、120435[3]、120437[4]、120439[3]、120441[3]、120448[3]、120450[2]、120457[2]、120459[2]、120461[2]、120465[2]、120470[2]、120472[2]、120477[3]、120479[2]、120483[5]、120485[3]、120492[4]、120495[4]、120526[2]、120528[1]、120532[1]、121040[3]、121041[3]、121042[4]、121055[2]、121056[3]、121072[4]、121073[3]、121078[2]、121079[6]、121085[2]、 … | 119926,119927,119928,119929,119930,119931,119932,119933,119934,119935,119936,119937,119938,119939,119940,119941,119942,119943,119944,119945,119946,119947,119949,119951,121036,121053,121068,121070,121121,121185 | 119926,119927,119928,119929,119930,119931,119932,119933,119934,119935,119936,119937,119938,119939,119940,119941,119942,119943,119944,119945,119946,119947,119949,119951,121036,121053,121068,121121,121185 |
| 120990 | `Supply_defense` | — | — | — |
| 120994 | `Supply_attaque` | — | — | — |
| 120999 | `Supply_Maintain_DEF` | 121020[2]、121021[2]、121022[1] | 121036 | 121036 |
| 121164 | `Supply_neutre_Tuto_4` | — | — | — |
| 121175 | `Supply_neutre_Tuto_5` | — | — | — |

