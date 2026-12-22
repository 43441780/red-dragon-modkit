# TMacroActionDescriptor_Wait · 宏动作描述符·等待（战略 AI）

> 状态：**needs_test** · 置信度：**推测**
> 
> 结构 / 计数 / 引用 / EXPR 命名 / EXE 类与字段注册 = 确定（2026-12-21 对 `data/ndf/everything.ndfbin` 与 `data/orig/WarGame3.exe.orig` 只读重算）；`Duration` 的单位「秒」= 由 17/17 导出名↔数值对应强推（很可信）；字段的精确运行时语义（是否阻塞后续宏、GenerationType 7/1 的含义等）= 推测。**从未启动游戏，所有实验只写规格（tests 全部 `not_run`）。**
> 
> 机器可读版：[`TMacroActionDescriptor_Wait.json`](../../../data/modules/deep/TMacroActionDescriptor_Wait.json) · 上游/平行：[TSequenceGeneratorDescriptor_Wargame](TSequenceGeneratorDescriptor_Wargame.md)（GeneratorList/策略图）、[TMacroActionDescriptor_Attack](TMacroActionDescriptor_Attack.md)、[TMacroActionDescriptor_Capture](TMacroActionDescriptor_Capture.md)、[TPoolModel](TPoolModel.md)、[TPoolElement](TPoolElement.md)
> 
> 数据：`data/ndf/everything.ndfbin` 1,578,004 B / SHA-256 `6B829A65…9DC2C8`（126,019 对象 / 375 类 / 1,996 属性 / 30,258 TOPO / 15,874 EXPR，路径全唯一）；`data/orig/WarGame3.exe.orig` 30,103,040 B / SHA-256 `FE70E785…ECDE`。

## 一句话

TMacroActionDescriptor_Wait 是战略 AI 的「等待」宏动作描述符：17 个对象（全部顶层、全部有唯一 EXPR 名 Wait*，只声明 GenerationType 与 Duration 两个字段）；70 个 TSequenceGeneratorDescriptor_Wargame.GeneratorList 槽位（50/152 个生成器、13/17 个对象、23/41 个策略）引用它，其中 120583 Wait10sec 独占 53 槽（47 个生成器、20 个策略）并几乎总是夹在两次空袭之间；其余 12 个被用的长等待（30 秒–7 分钟）只出现在 AI Tuto 3/4/5 的 3 个脚本生成器里；另有 4 个 0 入边对象（6/8 分钟样本只在这里）。无任何出边/池/单位引用，T-34 闭包 295 对象里 0 命中。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / 位置 | `TMacroActionDescriptor_Wait`，class index **347**（375 类之一）；按实例数 **116/375**；10 个宏类里第 5 大（Capture 50 > Attack 43 > Defense 22 > AirStrike 19 > **Wait 17**） |
| 声明属性（全部） | **2** 个：`GenerationType` (pid **1894**, Int32)、`Duration` (pid **1895**, UInt32)。属性顺序固定 1894→1895 |
| 实例 | **17**；id = **120583** + **121003–121018**（两段连续；跨度 436 个 id、缺 **419**）；**17/17 TOPO 顶层** |
| 名字 | 无 `ClassNameForDebug` / `_ShortDatabaseName` / 普通字符串；**17/17 有唯一 EXPR 导出名** `$/GFX/Everything/Wait*`（全库 15,874 条 EXPR 路径唯一） |
| 填充分布 | GenerationType 17/17（fill 1.0）；Duration 17/17（fill 1.0）——**全部必填**，完整属性签名只有 1 种 |
| 值分布 | GenerationType `7×15, 1×2`；Duration `10×1, 30×1, 60×2, 120×2, 180×3, 240×3, 300×2, 360×1, 420×1, 480×1` |
| 出边 | **0** 条 ObjectReference；没有 List/Map/字符串；只有 2 个内联标量 |
| 入边 | **70** 个 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 槽位 → **50/152** 个生成器 → **13/17** 个 Wait 对象（64 个去重 (generator,Wait) 对）；**23/41** 个策略含 Wait |
| 共享 | **120583 Wait10sec**：53 槽 / 47 生成器 / 20 策略（全类 75.7% 的槽）；其余 12 个被用对象各 1–3 槽，只在 AI Tuto 3/4/5 |
| 可达（Origine 门控假设） | 50 个含 Wait 生成器：41 在策略图、**38** 可达、12 不可达、9 不在任何策略图；13 个被引用 Wait 都有 ≥1 可达生成器；4 个 Wait 0 入边 |
| T-34 | 闭包 **295** 对象 / 107 类：Wait=0、任何宏=0、generator=0；`data/editor/project.json` 0 命中 |
| EXE | RTTI：`TMacroActionDescriptor_Wait`、`TMacroAction_Wait`；类描述符大小 **0x4c**，基类注册 `0x10742b0`（10 个字段），Wait 子类注册 `0x1074280` **只多注册 `Duration(+0x48)`**；无 Wait 专属调试串 |
| 数据指纹 | `everything.ndfbin` 1,578,004 B；SHA-256 `6b829a65…9dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR / 385,812 ObjectReference 槽 |

**最容易记错的数**：**17** 个对象；**13** 个被引用（**4** 个 0 入边）；**70** 个 GeneratorList 槽（不是对象数）；**50** 个生成器；**64** 个去重 (generator,Wait) 对；**23/41** 个策略；120583 自己 **53 槽 / 47 生成器 / 20 策略**；**2** 个声明属性、**1** 种完整属性签名；**2** 段 id。

## 2. 它做什么（机制 + 证据链）

```text
TIAGeneralStrategy (41).FirstGenerator / TIAGeneralStrategyTransition (260).Origine|Destination
   └─ TSequenceGeneratorDescriptor_Wargame (152).GeneratorList (1,054 项；Wait 70 项 / 50 个生成器)
        └─ TMacroActionDescriptor_Wait (17; 13 被用)
             ├─ GenerationType (Int32)：7×15、1×2   ← 宏族共享枚举 TMacroActionGenerationType
             └─ Duration (UInt32)：10–480 秒        ← 唯一数值参数
             无 PoolModelList / PoolType / ProdProperties / NumberOfMacro / 任何 ObjectReference
```

TMacroActionDescriptor_Wait 属于战略 AI（IAStrat）的 10 个 TMacroActionDescriptor_* 子类之一（全族 193 个对象，Wait 17 个、第 5 大）。它不整编部队、不采购、不引用任何对象，只在 TSequenceGeneratorDescriptor_Wargame.GeneratorList 里占一个“等待 N 秒”的条目。数据链：TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition.Origine|Destination → TSequenceGeneratorDescriptor_Wargame（152 个）→ GeneratorList（1,054 项）→ 70 项（6.64%）为 Wait（50/152 个生成器、13/17 个 Wait 对象）→ 23/41 个策略至少含 1 个 Wait。17 个 Wait 全是 2 字段纯标量对象：GenerationType（Int32，enum TMacroActionGenerationType）与 Duration（UInt32），0 条 ObjectReference 出边，没有 PoolModelList/ProdProperties/NumberOfMacro/TargetSelection/任何字符串。Duration 与导出名一一对应：Wait10sec=10、Wait30sec=30、Wait1minute(_b)=60、Wait2minutes(_b)=120、Wait3minutes(_b)=180、Wait4minutes(_b)=240、Wait5minutes(_b)=300、Wait6minutes=360、Wait7minutes=420、Wait8minutes=480、Wait3minutes_FixedSize=180、Wait4minutes_FixedSize=240 → 单位几乎确定是秒。放置模式强烈指向“GeneratorList 顺序动作清单中的延时/节流”：70 个槽没有一个在表首；120583 的 53 个槽有 47 个前项是 AirStrike、47 个后项是 AirStrike（46 个正好夹在两个 AirStrike 之间）；120431 把 3 个 Wait10sec 连续放在 AirStrike×2 与 AirStrike 之间；AI Tuto 3/4/5 的三个脚本生成器把 30 秒–7 分钟的 Wait 交替插在动作之间（例如 121152：[Defense, Capture, Wait30, Capture, Wait60, Attack, Wait3min, Attack, Wait3min_FixedSize, Attack, Wait4min_FixedSize]）；AI Tuto 1 用 3 个 Wait10sec 隔开 Defense。最合理的解释是“前一个宏处理完后等 Duration 秒，再处理下一个宏”，用来放慢空袭节奏和教程节奏；但 GeneratorList 是否严格按序消费、Wait 是否阻塞后面所有宏、计时是否受游戏速度/暂停影响均未实测。RTTI/EXE 只给到类级证据：TMacroActionDescriptor_Wait、TMacroAction_Wait；EXE 类描述符大小 0x4c、基类注册函数 0x10742b0 注册 10 个字段、Wait 子类注册函数 0x1074280 只额外注册 Duration(+0x48)；没有 Wait 专属调试串，也没有任何 Wait* 导出名出现在 EXE 字符串里。整体 confidence=推测。

- **不是单位模块**：没有 `ControllerName` / `InitStage` / `Selection` / `Default` / `_ShortDatabaseName` / `ClassNameForDebug` / 字符串。`Unit_T34_85M #19914` 的 BFS 闭包（295 对象/107 类）里 Wait=0、任何 `TMacroActionDescriptor_*`=0、generator=0；`data/editor/project.json` 也 0 命中。只能在表编辑器 / NDF 脚本的 `GeneratorList` 里找到它。
- **数据链（已核实）**：`TIAGeneralStrategy.FirstGenerator` / `TIAGeneralStrategyTransition.Origine|Destination`（41 策略、260 transition）→ `TSequenceGeneratorDescriptor_Wargame`（152）→ `GeneratorList`（1,054 项）→ 70 项（6.64%）为 Wait；没有下一跳。Wait **不引用任何池/单位/字符串**。
- **Duration 单位（强推）**：17/17 导出名与值严格对应——`Wait10sec=10`、`Wait30sec=30`、`Wait1minute(_b)=60`、`Wait2minutes(_b)=120`、`Wait3minutes(_b)=180`、`Wait4minutes(_b)=240`、`Wait5minutes(_b)=300`、`Wait6minutes=360`、`Wait7minutes=420`、`Wait8minutes=480`、`Wait3minutes_FixedSize=180`、`Wait4minutes_FixedSize=240`。因此「秒」几乎确定，不是毫秒、不是 0–1 比例。
- **放置模式（强推 Timer/节流，未实测）**：70 个槽没有一个在第 0 位；120583 的 53 槽里 **46 个正好夹在两个 AirStrike 之间**（47 个前项 AirStrike、47 个后项 AirStrike）；120431 把 **3 个 Wait10sec 连续**放在 AirStrike×2 与 AirStrike 之间；AI Tuto 3/4/5 的三个脚本生成器把 30 秒–7 分钟的 Wait 交替插在动作之间。最合理读法是「前一个动作完成后等 Duration 秒，再动下一个」——用来给空袭/教程节奏加冷却。
- **GenerationType 的 7/1**：Wait 绝对主流是 7（15 个，含 120583 与全部非 FixedSize 教程对象）；只有 `Wait3minutes_FixedSize` (121017) 与 `Wait4minutes_FixedSize` (121018) 写 1（都在 121152 / AI Tuto 3）。*FixedSize* 命名 ↔ 值 1 的对应是 2/2——这是最强旁证；枚举成员名在 NDF/EXE 字符串里都不存在。跨类 GT7 同样给所有 Deploy（13 个）用，所以不能简单说 7=教程（详见 §6）。
- **EXE / RTTI 层（只读，不是函数级数据流）**：RTTI 有 `TMacroActionDescriptor_Wait` (re_rtti L12049)、`TMacroAction_Wait` (L12050)、`TTreeGenerator_WaitFreeAndFlee` (L12080，唯一的 Wait 名行为树；**没有 `TTreeGenerator_Wait`**)、`TCondition_WaitTime` (L11998)、`TSequenceCondition_Wait` (L12154)。EXE 类描述符构造在 `0x10473bf–0x10473da`（类名 VA `0x19f50e8`、对象大小 `0x4c`、基类描述符 `[0x2058ce8]`、写入 `[0x2058cb0]`）；子类注册函数 `0x1074280` **只注册 `Duration(+0x48)`**（字符串 VA `0x193fb78`）；基类注册函数 `0x10742b0` 有 10 个公共字段槽。没有 Wait10sec 等导出名或 Wait 专属调试串。
- **与 TSequenceCondition_Wait 是两回事**：后者 16 个、只有 `Time:Int32`（值 1/30/60/90/100/120/180/240/360 等），被 `TIAGeneralStrategyTransition.Condition`（9）与 `TSequenceCondition_And.Condition1/2`（9+12）引用，是**状态转移条件树**里的等待；宏动作 Wait 的 `Duration` 在 `GeneratorList` 项里，两者没有共享字段/引用边。详见 §6。

## 3. 两个声明属性

### 3.1 一览表

| 属性 | prop_id | 类型 | used/17 | fill | 值分布 |
|---|---|---|---|---|---|
| `GenerationType` | 1894 | Int32 | 17 | 1.0 | 7×15；1×2 |
| `Duration` | 1895 | UInt32 | 17 | 1.0 | 10×1；30×1；60×2；120×2；180×3；240×3；300×2；360×1；420×1；480×1 |

> 两个字段 17/17 全填（fill 1.0）；没有第三个属性，也没有「缺省」形态。

### 3.2 `GenerationType` — Int32（enum TMacroActionGenerationType）

- prop_id **1894** · NDF 类型 `Int32 (0x02)` · 填充 **17/17**（fill 1.0）
- 分布：`{"7": 15, "1": 2}`
- **含义**：生成模式枚举（EXE RTTI 证明共享类型名 TMacroActionGenerationType；10 个宏类各自声明同名字段、prop id 各不相同，Wait 的为 1894；EXE 基类注册 0x10742b0 把它放在对象 +0x0c）。Wait 只出现 7 和 1：7×15，覆盖 Wait10sec、全部长等待（含 _b 与除 FixedSize 外的全部教程对象）；1×2，只有 121017 Wait3minutes_FixedSize 与 121018 Wait4minutes_FixedSize（都在 AI Tuto 3 的生成器 121152）。*FixedSize* 名字与值 1 的对应是 2/2，是最强的取值语义旁证；但跨类看 GT7 也用于全部 Deploy（13 个）和不少教程/分区对象，GT1 是 Attack(37/43)/Capture(31/50) 的常规值，所以不能简单把 7 说成‘教程专用’或 1 说成‘默认’。枚举成员名在 NDF 与 EXE 字符串里都不存在（只有类型名 RTTI）。
- **典型**：7:15、1:2；GT=1 的仅 121017、121018；其余 15 个（含 120583、121003–121016）都是 7。
- **改法/坑**：照 donor 整份字段抄：改 120583.Duration 时保留 GT7；两个 FixedSize 的 GT1 不要改成 7，普通 Wait 也不要为了‘统一’改 1（除非做 WAIT-T3）。不要写 Wait 从未出现的 0/2/3/4/5/6/8/9。EXE 只证明 +0x0c 挂着枚举，成员名/语义未公开；GT 与 Duration 是否联动未知。

### 3.3 `Duration` — UInt32

- prop_id **1895** · NDF 类型 `UInt32 (0x03)` · 填充 **17/17**（fill 1.0）
- 分布：`{"10": 1, "30": 1, "60": 2, "120": 2, "180": 3, "240": 3, "300": 2, "360": 1, "420": 1, "480": 1}`
- **含义**：等待时长（秒）。强证据=导出名与值 17/17 全匹配：Wait10sec→10、Wait30sec→30、Wait1minute/_b→60、Wait2minutes/_b→120、Wait3minutes/_b→180、Wait4minutes/_b→240、Wait5minutes/_b→300、Wait6minutes→360、Wait7minutes→420、Wait8minutes→480、Wait3minutes_FixedSize→180、Wait4minutes_FixedSize→240。NDF 原始类型是 UInt32（0x03，不是 Int32/Float32），值都是十进制整数。这是 Wait 唯一的数值参数；没有 0、没有 >480 的原版样本，没有小数。
- **典型**：17 个值：10×1、30×1、60×2、120×2、180×3、240×3、300×2、360×1、420×1、480×1（min 10、max 480、中位 180、均值 207.1）。120583 Wait10sec 占 53/70 槽；其余 17 槽为教程长等待。`_b` 变体与同名非 b 同值。
- **改法/坑**：写整数秒（不要写毫秒，不要写 0–1 比例）。常规空袭节奏只动 120583 的 10；改前必须克隆 Wait + generator（共享极重，见 WAIT-T4/T6）。若改 120431 中 3 个连续 Wait10sec，注意总延迟可能是 3×10=30 秒（WAIT-T2）；若改 *FixedSize* 保持配套 GT1。0 / 1 / 600 / 3600 / 4294967295 等边界未测；缺 Duration 字段（原版 0/17）默认值未知（WAIT-T7）。

## 4. 17 个实例

### 4.1 id / 顶层 / EXPR 导出名

- 17 个 id：**120583**（Wait10sec） + **121003–121018**（16 个连续）；两段之间缺 419 个 id。**不要按 id 区间遍历**，用 class index 347 过滤。
- **17/17 TOPO 顶层**；**17/17** 有唯一 EXPR 导出名（都是 `$/GFX/Everything/<name>`）；全库 15,874 条 EXPR 路径唯一、无多路径、无缺名。
- 名字是认对象的最好入口：Wait10sec、Wait30sec、Wait1minute、Wait1minute_b、Wait2minutes、Wait2minutes_b、Wait3minutes、Wait3minutes_b、Wait4minutes、Wait4minutes_b、Wait5minutes、Wait5minutes_b、Wait6minutes、Wait7minutes、Wait8minutes、Wait3minutes_FixedSize、Wait4minutes_FixedSize。

### 4.2 全表（17 行；槽/生/策 = 入边槽位 / 不同生成器 / 不同策略）

| id | EXPR 名（$ /GFX/Everything/ 后） | GT | Duration (s) | 槽/生/策 | 被 generator 引用 |
|---|---|---|---|---|---|
| 120583 | `Wait10sec` | 7 | 10 | 53/47/20 | 是 |
| 121003 | `Wait30sec` | 7 | 30 | 2/2/2 | 是 |
| 121004 | `Wait1minute` | 7 | 60 | 1/1/1 | 是 |
| 121005 | `Wait1minute_b` | 7 | 60 | 2/2/2 | 是 |
| 121006 | `Wait2minutes` | 7 | 120 | 1/1/1 | 是 |
| 121007 | `Wait2minutes_b` | 7 | 120 | 1/1/1 | 是 |
| 121008 | `Wait3minutes` | 7 | 180 | 3/3/3 | 是 |
| 121009 | `Wait3minutes_b` | 7 | 180 | 0/0/0 | **否（0 入边）** |
| 121010 | `Wait4minutes` | 7 | 240 | 1/1/1 | 是 |
| 121011 | `Wait4minutes_b` | 7 | 240 | 0/0/0 | **否（0 入边）** |
| 121012 | `Wait5minutes` | 7 | 300 | 2/2/2 | 是 |
| 121013 | `Wait5minutes_b` | 7 | 300 | 1/1/1 | 是 |
| 121014 | `Wait6minutes` | 7 | 360 | 0/0/0 | **否（0 入边）** |
| 121015 | `Wait7minutes` | 7 | 420 | 1/1/1 | 是 |
| 121016 | `Wait8minutes` | 7 | 480 | 0/0/0 | **否（0 入边）** |
| 121017 | `Wait3minutes_FixedSize` | 1 | 180 | 1/1/1 | 是 |
| 121018 | `Wait4minutes_FixedSize` | 1 | 240 | 1/1/1 | 是 |

**完整逐实例 JSON**（生成器列表、策略名称、位置）见 `data/modules/deep/TMacroActionDescriptor_Wait.json › instances`。

### 4.3 Duration ↔ 导出名（17/17）

| Duration（秒） | 对象 | 个数 |
|---|---|---|
| 10 | 120583 `Wait10sec` | 1 |
| 30 | 121003 `Wait30sec` | 1 |
| 60 | 121004 `Wait1minute`、121005 `Wait1minute_b` | 2 |
| 120 | 121006 `Wait2minutes`、121007 `Wait2minutes_b` | 2 |
| 180 | 121008 `Wait3minutes`、121009 `Wait3minutes_b`、121017 `Wait3minutes_FixedSize` | 3 |
| 240 | 121010 `Wait4minutes`、121011 `Wait4minutes_b`、121018 `Wait4minutes_FixedSize` | 3 |
| 300 | 121012 `Wait5minutes`、121013 `Wait5minutes_b` | 2 |
| 360 | 121014 `Wait6minutes` | 1 |
| 420 | 121015 `Wait7minutes` | 1 |
| 480 | 121016 `Wait8minutes` | 1 |

→ 导出名里的 sec/minute(s) 与数值 **17/17 全对**，所以 `Duration` 的单位是秒。`_b` 与 `FixedSize` 都是同值变体。

### 4.4 共享（入边按对象）

| id | EXPR | 槽 | 不同生成器 | 静态策略 | 门控可达策略 |
|---|---|---|---|---|---|
| 120583 | `Wait10sec` | 53 | 47 | 20 | 20 |
| 121008 | `Wait3minutes` | 3 | 3 | 3 | 3 |
| 121003 | `Wait30sec` | 2 | 2 | 2 | 2 |
| 121005 | `Wait1minute_b` | 2 | 2 | 2 | 2 |
| 121012 | `Wait5minutes` | 2 | 2 | 2 | 2 |
| 121004 | `Wait1minute` | 1 | 1 | 1 | 1 |
| 121006 | `Wait2minutes` | 1 | 1 | 1 | 1 |
| 121007 | `Wait2minutes_b` | 1 | 1 | 1 | 1 |
| 121010 | `Wait4minutes` | 1 | 1 | 1 | 1 |
| 121013 | `Wait5minutes_b` | 1 | 1 | 1 | 1 |
| 121015 | `Wait7minutes` | 1 | 1 | 1 | 1 |
| 121017 | `Wait3minutes_FixedSize` | 1 | 1 | 1 | 1 |
| 121018 | `Wait4minutes_FixedSize` | 1 | 1 | 1 | 1 |

120583 是唯一被多生成器/多策略广泛共享的 Wait 对象（53 槽 / 47 个生成器 / 20 个策略，占全类槽位 75.7%）；其余 12 个被用对象每个 1–3 槽，只出现在 AI Tuto 3/4/5 的三个生成器 121152/121166/121182（各只对应一个策略 121155/121169/121185）。生成器层面：含 Wait 的 50 个生成器里，120335 被 11 个策略使用（1 个 Wait 槽：120583），120348 被 2 个策略（119929、121121）；121166/121182 各 6 个 Wait 槽、121152 5 个、120431 与 121127 各 3 个。

- **120583 的重复槽**：120349/120391 各 2 次、120431/121127 各 3 次 → 53 槽只覆盖 47 个生成器（6 个多余槽）。
- **最热含 Wait 生成器**：120335（8 项；11 个策略共用，1 个 Wait 槽）；120348（9 项；2 个策略）；121166/121182 各 6 个 Wait 槽、121152 5 个、120431/121127 各 3 个。

### 4.5 可达性（Origine 门控假设）

- 50 个含 Wait 的生成器：**41** 在策略图、**38** 在 Origine 门控假设下可达；**12** 不可达：`120349, 120351, 120353, 121078, 121079, 121085, 121086, 121092, 121093, 121109, 121112, 121113`。
- **9** 个完全不在任何策略图：`121078, 121079, 121085, 121086, 121092, 121093, 121109, 121112, 121113`；另外 3 个（120349、120351、120353）在策略图中但只在门控不可达边上（都属 119929 AI Rush）。
- 13 个被引用 Wait 都至少有一个可达生成器（120583 有 20 个可达策略）；4 个 0 入边 Wait（121009、121011、121014、121016）不在任何策略。
- 23/41 个策略含 Wait（静态 = 可达 = 23）；18 个不含：`119926, 119941, 119943, 119944, 119945, 119946, 119947, 119950, 119951, 119952, 119953, 119954, 119955, 120254, 121068, 121070, 121101, 121143`。

### 4.6 典型样本

- **120583 `Wait10sec`** — 全类绝对核心模板：53/70 槽（75.7%）、47/50 个含 Wait 生成器、20/23 个含 Wait 策略；几乎只为 AirStrike 节奏服务。  
  值：GenerationType=7; Duration=10; 53 slots / 47 distinct generators / 20 strategies (all reachable)  
  上下文：120335（11 个策略）里的 [.., AirStrike, AirStrike, Wait10, AirStrike]；120391 的 [AirStrike, Wait10, AirStrike, ...]；120431 连续 3 次；121110（Turtle AI）[Capture, Wait10, Capture×4, Defense]；121127（AI Tuto 1）[Capture, Defense, Wait10, Defense, Wait10, Defense, Wait10]。
- **121003 `Wait30sec`** — 最短的教程长等待；2 槽/2 生成器（121152 AI Tuto 3、121166 AI Tuto 4）。  
  值：GenerationType=7; Duration=30; 2 slots / 2 generators / 2 strategies  
  上下文：121152 的 index2（Capture→Wait30→Capture）；121166 的 index6（Capture→Wait30→Defense）。
- **121008 `Wait3minutes`** — 教程长等待中被用最多：3 槽，Tuto 3/4/5 三个生成器全有。  
  值：GenerationType=7; Duration=180; 3 slots / 3 generators / 3 strategies  
  上下文：121152 index6（Attack→Wait→Attack）；121166 index8（Defense→Wait→Attack）；121182 index13（AirStrike→Wait→end）。
- **121017 `Wait3minutes_FixedSize`** — 仅有的两个 GenerationType=1 之一；名字直指 'FixedSize'。  
  值：GenerationType=1; Duration=180; 1 slot / generator 121152 / strategy 121155 (AI Tuto 3)  
  上下文：121152 的 index8：[.. Attack(121149), Wait3minutes_FixedSize, Attack(121150), Wait4minutes_FixedSize]。
- **121018 `Wait4minutes_FixedSize`** — 另一个 GenerationType=1；121152 的最后一项。  
  值：GenerationType=1; Duration=240; 1 slot / generator 121152 / strategy 121155 (AI Tuto 3)  
  上下文：121152 index10（Attack→Wait→end）。
- **121012 `Wait5minutes`** — 跨教程共享的长等待：121166 与 121182 各 1 槽。  
  值：GenerationType=7; Duration=300; 2 slots / 2 generators / 2 strategies  
  上下文：121166 index10（Attack→Wait300→Defense）；121182 index7（Attack→Wait300→Attack）。
- **121014 `Wait6minutes`** — 4 个 0 入边（未用）对象之一；唯一的 6 分钟（360 秒）样本。  
  值：GenerationType=7; Duration=360; 0 slots  
  上下文：有唯一 EXPR 名、top-level、无任何 GeneratorList 引用。
- **121011 `Wait4minutes_b`** — 0 入边的 '_b' 重复时长变体代表（121009=3min_b、121011=4min_b、121016=8min 也未用）。  
  值：GenerationType=7; Duration=240; 0 slots  
  上下文：同 Duration=240 的 121010 Wait4minutes 被 121182 用 1 次；121011 未用。

## 5. 放置模式与教程上下文

### 5.1 全类 70 个槽的紧邻统计（0-based 位置）

| 邻居 | 前一项（previous） | 后一项（next） |
|---|---|---|
| AirStrike | 49 | 49 |
| Attack | 8 | 8 |
| Capture | 5 | 3 |
| Defense | 5 | 4 |
| Supply | 1 | 0 |
| Wait | 2 | 2 |
| (end) | 0 | 4 |
| **合计** | 70 | 70 |

位置直方（0-based）：`{"1": 3, "2": 3, "3": 1, "4": 3, "5": 6, "6": 24, "7": 12, "8": 6, "9": 5, "10": 4, "11": 1, "12": 1, "13": 1}`；第一项 0 个；表尾 4 个（121127、121152、121166、121182）；连续 Wait 段 68 个（67 个长 1 + 120431 的长 3）。

### 5.2 120583 Wait10sec 的 53 槽

- **46 个直接夹在两个 AirStrike 之间**（47 个前项 AirStrike、47 个后项 AirStrike）；`AirStrike→Wait→AirStrike` 共 46 对。
- **120431**（AI Rush 119939，单策略）第 7/8/9 位连续 3 个 Wait10sec，上下文 `…, AirStrike(120578), AirStrike(120346), Wait10×3, AirStrike(120346)` → 若累计就是 30 秒。
- 其余 4 个非空袭语境：**121110**（Turtle AI 121121）index 1 `Capture → Wait10 → Capture`；**121127**（AI Tuto 1 121130）index 2/4/6 `Defense→Wait10→Defense` ×2 + `Defense→Wait10→end`。
- **120349/120391** 各有两个 Wait10sec（每个都夹在 AirStrike 之间）；47 个生成器 → 53 槽。

### 5.3 三个教程长等待脚本（与 AI Tuto 1 对比）

```text
121152 (len 11; AI Tuto 3 / strategy 121155; FL=1, ratio=0.6)
  Defense 120577 → Capture 120569 → Wait30 121003 → Capture 121147 → Wait60 121005 →
  Attack 121148 → Wait3min 121008 → Attack 121149 → Wait3min_FixedSize 121017 →
  Attack 121150 → Wait4min_FixedSize 121018   [结尾]

121166 (len 13; AI Tuto 4 / strategy 121169; FL=1, ratio=0.85)
  Capture 120569 → Capture 121157 → Wait1min 121004 → Attack 121161 → Wait1min_b 121005 →
  Capture 121159 → Wait30 121003 → Defense 121160 → Wait3min 121008 → Attack 121162 →
  Wait5min 121012 → Defense 121163 → Wait5min_b 121013   [结尾]

121182 (len 14; AI Tuto 5 / strategy 121185; FL=1, ratio=0.6)
  Attack 120523 → Capture 120569 → Supply 120571 → Wait7min 121015 → Attack 121178 →
  Wait2min 121006 → Attack 121179 → Wait5min 121012 → Attack 121177 → Wait4min 121010 →
  AirStrike 121176 → Wait2min_b 121007 → AirStrike 121180 → Wait3min 121008   [结尾]

121127 (len 7; AI Tuto 1 / strategy 121130)
  Capture 120569 → Defense 121123 → Wait10 120583 → Defense 121124 → Wait10 120583 →
  Defense 121125 → Wait10 120583   [结尾]
```

读法：长等待几乎总是**紧跟在一个动作之后、下一个动作之前**（30 秒起，逐段拉长），并且 3 个教程生成器**都以 Wait 结尾**；AI Tuto 1 则用 3 个 Wait10sec 夹住 Defense。AI Tuto 2（121143）完全不使用 Wait。这不是随机分布，强烈支持「Wait 是该动作清单的停顿/节拍」。

### 5.4 其它上下文样本

- **120335**（11 个策略；len 8）：`Defense → Capture → Supply → Defense → AirStrike → AirStrike → Wait → AirStrike` — 全类最热门含 Wait 的生成器（11 个策略共用）：Wait10sec 位于第 3 次空袭之前。
- **120391**（1 个策略；len 12）：`AirStrike → Wait → AirStrike → Attack → Capture → Attack → Attack → Supply → AirStrike → AirStrike → Wait → AirStrike` — 单策略（AI Rush 119934）可控样本：两个 Wait10sec 各夹在两个 AirStrike 之间；WAIT-T1/T4 建议用它。

## 6. 与 Attack / Capture 等 9 个兄弟类的差异

| 类 | 对象 | 声明属性数 | GeneratorList 槽 | 被用对象 | GenerationType 分布 |
|---|---|---|---|---|---|
| `TMacroActionDescriptor_Capture` | 50 | 10 | 266 | 42 | {"7": 9, "1": 31, "4": 1, "2": 7, "8": 2} |
| `TMacroActionDescriptor_Attack` | 43 | 10 | 160 | 35 | {"1": 37, "8": 1, "4": 1, "6": 1, "7": 3} |
| `TMacroActionDescriptor_Defense` | 22 | 9 | 125 | 20 | {"1": 15, "5": 2, "8": 3, "4": 1, "7": 1} |
| `TMacroActionDescriptor_AirStrike` | 19 | 6 | 246 | 19 | {"1": 15, "8": 2, "7": 1, "4": 1} |
| `TMacroActionDescriptor_Wait` | 17 | 2 | 70 | 13 | {"7": 15, "1": 2} |
| `TMacroActionDescriptor_Test` | 14 | 4 | 14 | 14 | {"3": 14} |
| `TMacroActionDescriptor_Deploy` | 13 | 5 | 33 | 10 | {"7": 13} |
| `TMacroActionDescriptor_Supply` | 10 | 6 | 132 | 6 | {"1": 8, "4": 2} |
| `TMacroActionDescriptor_Reco` | 4 | 7 | 8 | 4 | {"9": 3, "4": 1} |
| `TMacroActionDescriptor_Harass` | 1 | 4 | 0 | 0 | {"1": 1} |

- Wait 只有 2 个声明属性（GenerationType、Duration），是 10 个宏类中属性最少的一个；没有 PoolModelList / PoolType / ProdProperties / NumberOfMacro / TargetSelection / MaintainForever，也没有任何 ObjectReference 出边（Capture 有 55 条到 TPoolModel，Attack 有 107 条）。
- Duration 只在 Wait 出现（prop 1895，UInt32）；Attack / Capture / 其余 8 个宏类没有 Duration。全库另一个同名属性是 THudSoundDescriptor.Duration（prop 194，Int32，9 个实例，值 2/3/4/10）——同名不同类不同 prop，无引用关系。
- GenerationType 是 10 个宏类各自声明的同名字段（prop id 各不相同；Wait=1894）。Wait 的分布 7:15 / 1:2 与 Attack（1:37,7:3,4:1,6:1,8:1）、Capture（1:31,7:9,2:7,8:2,4:1）明显不同：Wait 以 7 为绝对主流，而 1 只给两个 *FixedSize*。跨类 GT 7 也出现在 Deploy 全部 13 个、Capture/Attack/Defense/AirStrike 的教程或分区对象；不能简单说 7=教程。
- 规模上 Wait 17 个对象（第 5 大：Capture 50 > Attack 43 > Defense 22 > AirStrike 19 > Wait 17），70 个 GeneratorList 槽（第 6：Capture 266 > AirStrike 246 > Attack 160 > Supply 132 > Defense 125 > Wait 70）。被 GeneratorList 使用的对象 13 个（4 个 0 入边），少于 Capture 42 / Attack 35 / Defense 20 / AirStrike 19 / Test 14 / Deploy 10。
- Wait 与 Capture 的 '占领后等待'、Attack 的 'LaunchASAP_RatioMin 集结后再出发' 不是同一个东西：Wait 不选兵、不绝定目标；它只是一个带秒数的延时条目。TSequenceCondition_Wait（16 实例、仅 Time:Int32）是 TIAGeneralStrategyTransition.Condition 树里的条件（由 9 条 transition.Condition + TSequenceCondition_And.Condition1/2 入边引用），与宏动作 Wait 的 Duration 完全无关；Condition 的 Time 值有 1/30/60/90/100/120/180/240/360 等，也不是 Duration。
- 全库仅两个类声明名为 Duration 的属性：THudSoundDescriptor（prop 194，Int32，9 个实例，值 2/3/4/10；声音时长）与 TMacroActionDescriptor_Wait（prop 1895，UInt32，17 个实例，10–480 秒）。二者无引用关系、不是同一个属性。
- **TSequenceCondition_Wait**：16 个、只声明 `Time:Int32`；值分布 `{"240": 5, "180": 2, "60": 2, "1": 2, "100": 1, "90": 1, "30": 1, "360": 1, "120": 1}`；入边来源 `{"TIAGeneralStrategyTransition.Condition": 9, "TSequenceCondition_And.Condition1": 9, "TSequenceCondition_And.Condition2": 12}`。它是策略转移条件树里的等待条件，不是宏动作；只有 Time 字段，没有 Duration；不要在两者间搬字段。

## 7. 怎么用 / 怎么改

① 定位：按 class index 347 或类名 TMacroActionDescriptor_Wait 过滤；17 个 id = 120583（单件）+ 121003–121018（连续 16 个）。对象没有 ClassNameForDebug/_ShortDatabaseName，认对象用唯一 EXPR 导出名 $/GFX/Everything/Wait*（17/17，如 120583→Wait10sec、121017→Wait3minutes_FixedSize）。它不是单位模块，不在 /unit 的 T-34 闭包（295 对象/107 类）里，data/editor/project.json 也 0 命中；只能从 GeneratorList 或表编辑器/NDF 脚本进入。

② 选模板：常规遭遇战 AI 实际只用 120583 Wait10sec（GT7, 10 秒）；教程长等待参考 121003 Wait30sec（2 槽）、121008 Wait3minutes（3 槽，Tuto 3/4/5 都用）、121012 Wait5minutes（2 槽）等；两个 FixedSize（121017/121018）只在 AI Tuto 3 的生成器 121152 里。4 个 0 入边对象（121009/121011/121014/121016）可当克隆底稿，但单独改它们看不到效果。

③ 先隔离再改：120583 被 53 槽/47 生成器/20 策略共用，改它波及极广。正确顺序：克隆 Wait → 克隆含它的 TSequenceGeneratorDescriptor_Wargame（改 GeneratorList 里对应那一项）→ 若该生成器被多个策略用（120335 被 11 个策略、120348 被 2 个），还要克隆 TIAGeneralStrategy / TIAGeneralStrategyTransition 并把 FirstGenerator/Origine/Destination 指向新生成器；最后把新策略放回 TIASkirmishList 的对应槽。克隆的新 Wait 不会自动有 EXPR 名（原版 17/17 都有），是否影响加载未测（WAIT-T4）。

④ 字段只两个：GenerationType + Duration，17/17 都填。不要给 Wait 抄 Attack/Capture 的 PoolModelList、PoolType、ProdProperties、NumberOfMacro、TargetSelection、MaintainForever、Ratio* 等：NDF 的 Wait schema 不声明这些（EXE 基类槽虽存在，但 NDF 对象只有 2 个属性，属性顺序固定 1894→1895）。

⑤ 数值照原版：Duration 是 UInt32、单位秒（60=1 分钟；不要写毫秒或 50 表示 50%），原版只有 10/30/60/120/180/240/300/360/420/480 十档；常调项是 120583 的 10（WAIT-T1/T6）。GenerationType 原版 7:15、1:2，只有 *FixedSize* 两个是 1；照 donor 抄，不要按其它类“通常 1”去归一化（WAIT-T3）。

⑥ 位置/语义：原版 70 个槽没有一个在第 0 位，4 个在表尾（121127 的 120583、121152 的 121018、121166 的 121013、121182 的 121008）；其余多在中间。120431 的 3×Wait10sec 若按顺序累计就是 30 秒（WAIT-T2）。把 Wait 放首位、删末尾、增删重复的行为未测（WAIT-T5）。

⑦ 可达性：50 个含 Wait 的生成器里 41 个在策略图、假定 Origine 门控 38 个可达；12 个不可达：120349,120351,120353,121078,121079,121085,121086,121092,121093,121109,121112,121113（其中 9 个完全不在策略图：121078,121079,121085,121086,121092,121093,121109,121112,121113）。13 个被引用对象都至少有一个可达生成器；4 个 0 入边对象不在任何策略。

⑧ 验证：固定地图/种子/难度跑 AI 对 AI ≥3 局，看紧邻动作的间隔（AirStrike 时点、教程事件时点）是否随 Duration 线性变化；测试规格见本档 tests 的 WAIT-T1..T10 与 TSequenceGenerator 深档 SGEN-T1/T2。

## 8. 坑（pitfalls）

1. 不是单位模块：没有 ControllerName / InitStage / Selection / Default / _ShortDatabaseName / ClassNameForDebug / 任何字符串；Unit_T34_85M #19914 的 ObjectReference BFS 闭包为 295 对象/107 类，Wait=0、宏=0、generator=0；data/editor/project.json 也 0 命中。只能在表编辑器 / NDF 脚本 / GeneratorList 里改，/unit 的单位页点不到它。
2. 不是没有名字：17/17 都有唯一 EXPR 导出路径 $/GFX/Everything/<name>（Wait10sec、Wait30sec、Wait1minute、Wait1minute_b、…、Wait3minutes_FixedSize、Wait4minutes_FixedSize）；全库 15,874 条 EXPR 路径无重复。不要按 ClassNameForDebug 找（没有）。
3. id 不连续：17 个 id = 120583 + 121003–121018（两段；跨度 120583–121018 内缺 419 个 id，中间夹着别的类）。按 class index 347 过滤，不要按 id 区间遍历。
4. 别与 TSequenceCondition_Wait 混：后者 16 个，只有 Time:Int32，是 TIAGeneralStrategyTransition.Condition 条件树里的“等这么久才转状态”（被 9 条 transition.Condition + TSequenceCondition_And 共 21 条入边引用）；没有 Duration，不是 GeneratorList 项。也不要与 TCondition_WaitTime（RTTI 另一类）、Sequencing 的 TWaitInSec/TWaitInFrames（特效/动作时序）混。全库名为 Duration 的只有 Wait(1895) 与 THudSoundDescriptor(194) 两处，后者是声音时长。
5. Duration 是 UInt32、单位秒（由 17/17 名称↔数值证明），不是毫秒也不是 0–1 比例；不要写 0.5 或 500 表示半秒。原版只见过 10/30/60/120/180/240/300/360/420/480，无 0、无 >480。
6. 只有两个字段且 17/17 都填：GenerationType(Int32) 与 Duration(UInt32)，属性顺序固定 1894→1895。不要给 Wait 写 PoolModelList / PoolType / ProdProperties / NumberOfMacro / TargetSelection / MaintainForever 等 Attack/Capture 字段（NDF 的 Wait schema 不声明）。
7. EXE 基类有 10 个字段槽不等于 NDF 可写：基类注册 0x10742b0 有 GenerationType/ProdProperties/PoolModelList/PoolType/LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/NumberOfMacro/MaintainForever/MaintainDescriptor，Wait 子类只多 Duration(+0x48)，类大小 0x4c；但 NDF schema 与 17 个实例只有 2 个字段。
8. GenerationType 不要归一化：Wait 7:15（绝对主流）≠ 其他类常见的 1。只有 *FixedSize*（121017/121018）是 1；把 120583 的 7 改 1、或把 FixedSize 的 1 改 7 都属未测实验（WAIT-T3）。跨类 GT7 也被 Deploy 全部用，不能当“教程专用”。
9. 共享极重：120583 Wait10sec 被 53 槽 / 47 个生成器 / 20 个策略引用，占全类槽位 75.7%；120335（11 个策略）、120348（2 个策略）等生成器也共享。直接改 120583 的 Duration 会同时改变 20 个策略的空袭/动作节奏。先克隆 Wait → generator → strategy/transition（必要时），再替换引用。
10. 其余 12 个被用 Wait（17 槽）不是常规 AI 模板：121003–121015 的长等待与 121017/121018（GT1）全部只在 AI Tuto 3/4/5 的三个生成器 121152/121166/121182（对应策略 121155/121169/121185）里。不要把它们当普通遭遇战的可调“长冷却”；改教程时间会改教学节奏（WAIT-T10）。
11. 120583 的放置不是随机的：53 槽里 46 个正好夹在两个 AirStrike 之间（47 个前项 AirStrike、47 个后项 AirStrike）；120431 连续 3 个 Wait10sec 夹在 AirStrike×2 与 AirStrike 之间；AI Tuto 1 用 3 个隔开 Defense；121110 用它隔开 Capture。它看起来就是“等到下一发的冷却/间隔”，把 10 改小可能让空袭更密（WAIT-T1/T6）。
12. 70 槽 ≠ 70 对象；13 个对象被用，4 个 0 入边（121009 Wait3minutes_b、121011 Wait4minutes_b、121014 Wait6minutes、121016 Wait8minutes）。4 个 0 入边对象仍有唯一 EXPR 名、都是 top-level；改它们不会通过 generator 图产生效果（是否有按名/脚本读取未知）。
13. 位置：70 个 Wait 槽没有一个在第 0 位；4 个在表尾（121127→120583；121152→121018；121166→121013；121182→121008）。原版 Wait 多在动作之间；放首位/末尾/一次放多个的效果未测（WAIT-T5）。120431 的 3×Wait10sec 若按顺序累计可能是 30 秒，不要当成一次 30 秒字段。
14. 可达性：50 个含 Wait 的生成器里只有 41 个在策略图、假定 Origine 门控 38 个可达；12 个不可达（120349,120351,120353,121078,121079,121085,121086,121092,121093,121109,121112,121113），其中 9 个完全不在策略图（121078,121079,121085,121086,121092,121093,121109,121112,121113），另 3 个（120349,120351,120353）在策略图但只在门控不可达边上。改不可达生成器里的 Wait 可能看不到效果；13 个被引用 Wait 都至少有一个可达生成器，4 个 0 入边对象不在任何策略。
15. 不要把 Wait 与 Attack 的 LaunchASAP_RatioMin / Capture 的 CaptureMinPoolValue 当同类“等待/门槛”：那些是选兵/出发阈值，Wait 只是一个秒数计时条目，没有池、没有单位、没有目标。
16. 未证：GeneratorList 是否严格按序执行、Wait 是否阻塞后续所有宏、Duration 是否随暂停/加速而变、GenerationType 的 7/1 到底控制什么、0 或 >480 的边界、缺失字段默认值 —— 均需 WAIT-T1..T10 实机验证。

## 9. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

### WAIT-T1-duration-seconds-basic — `not_run`

验证 Duration 单位=秒且 Wait 会推迟下一个宏。用单策略 AI Rush 119934 的生成器 120391（[AirStrike, Wait10, AirStrike, Attack, Capture, Attack×2, Supply, AirStrike, AirStrike, Wait10, AirStrike]；只属 119934）。A=原版；B=克隆 120391+120583，把 index1 的 Wait10→1；C→30；D→60；E→0。固定地图/种子/难度 AI 对 AI 每档≥3 局，记录每次 AirStrike 的时点（战斗日志/回放/自写 observer）。判读：index1 与 index2 两个 AirStrike 的间隔随 Duration 线性变化→秒+阻塞成立；完全无差异→Wait 不是这个语义或该列表不按序消费。

**结果**：not_run（未启动游戏；本 Agent 只写实验规格）

### WAIT-T2-consecutive-waits-cumulative — `not_run`

验证连续多个 Wait 是否累计。用 AI Rush 119939 的生成器 120431（[.., AirStrike(120578), AirStrike(120346), Wait10×3, AirStrike(120346)]；只属 119939）。A=原版（3 个 Wait10sec）；B=删成 1 个 Wait10sec；C=删掉 3 个；D=把 3 个替换成 1 个 121003 Wait30sec（Duration30）。记录第 2 次与第 3 次 AirStrike 的间隔。判读：A≈30s、B≈10s、C≈0、D≈30s→Wait 按顺序累计阻塞；若 A≈B≈D/无差→也许只认第一个或另有合并逻辑。同时看 Wait 期间是否仍出现 Capture/Attack 命令（若出现→不阻塞全局）。

**结果**：not_run（未启动游戏）

### WAIT-T3-generationtype-7-vs-1 — `not_run`

验证 GenerationType 1/7 的含义（FixedSize？）。在 AI Tuto 3 生成器 121152（策略 121155）上：A=原版（121003/121005/121008 是 GT7，121017/121018 是 GT1）；B=克隆 121017 把 GT 1→7；C=克隆 121003 把 GT 7→1；D=克隆 121018 把 GT 1→7。另在常规生成器 120391 克隆里插入一个 GT7 的 120583 与一个克隆成 GT1 的 120583（E/F），在不同难度/军队规模下跑。记录时间线、是否重复生成 Wait、是否与兵力缩放、加载报错。判读：B/D 改变节奏→GT 影响 Wait 的执行/重复；C/E/F 出现重复/缩放→1 是另一种生成模式。若仅名字 FixedSize 对应 1 而无行为差→可能只是编辑器/生成提示。

**结果**：not_run（未启动游戏）

### WAIT-T4-clone-isolation-and-export — `not_run`

验证克隆隔离与 EXPORT 名。A=原版 119934；B=克隆 120583（Duration 10→30）→克隆 120391 换掉 index1 引用→克隆 119934 的 transition/FirstGenerator 指向新生成器，再放进 solo 槽；C=只原位改 120583（独立副本）；D=B 只 clone Wait 不新增 EXPR 路径。对比 119934（应只 B 变）与共用 120583 的 119927 等策略（应 A/C 不变或 C 变）。记录加载成功否、新对象 top/EXPR 情形、目标策略 AirStrike 间隔。判读：B 只影响目标策略→隔离流程可行；D 不生效→新对象需要 EXPORT/TOPO；C 多点改变→共享半径确认。

**结果**：not_run（未启动游戏）

### WAIT-T5-position-first-last — `not_run`

验证 Wait 在表首/表尾的作用与是否阻塞状态转移。A=AI Tuto 1 的 121127 原版（…Defense, Wait10 结尾）；B=克隆 121127 删去末尾 Wait；C=克隆 121127 把 1 个 Wait10 移到 index0；D=克隆 121152（末尾 121018 Wait4min_FixedSize）删末尾 Wait。观察 tutorial/AI 状态切换时点、第一个动作时点、是否卡住或直接结束。判读：末尾 Wait 延后切状态→Wait 在状态尾部也消费时间；删末尾无差→末尾项可能被忽略；把 Wait 放 index0 若延后全局→顺序消费。

**结果**：not_run（未启动游戏）

### WAIT-T6-airstrike-cadence-shared-120335 — `not_run`

验证行业最常见的用法：120335（11 个策略共用）[Defense, Capture, Supply, Defense, AirStrike, AirStrike, Wait10, AirStrike] 的 Wait10sec 是否只是空袭冷却。A=原版 121036（AI Defense）用 120335；B=克隆 120335 与 121036/相关 transition，把 Wait10 改 1；C=改 30；D=删掉；E=把 Wait10 改成 121008 Wait3minutes。记录 3 次 AirStrike 的时点、是否仍有第 3 次、是否有其他动作/cap 被推迟。判读：改大→第 3 次空袭更晚（且 Capture/Attack 也晚→阻塞全表；只 AirStrike 晚→只节流空袭）；改小→更密；删掉→连发。确保 11 个策略中的其它 10 个仍按原版。

**结果**：not_run（未启动游戏）

### WAIT-T7-boundaries-missing-and-overflow — `not_run`

验证边界/缺省/类型。逐个克隆 120583（默认 Duration10,GT7）并单改：A=Duration 0；B=1；C=600；D=3600；E=4294967295（UInt32 max）；F=删掉 Duration 字段；G=删掉 GenerationType；H=把 Duration 写成负数/浮点（若工具能写）或改 Int32。在 120391 的受控上下文各跑一次，记录加载、日志、AirStrike 间隔/是否卡死。判读：E 超长或回绕（变 0/立即）→溢出风险；F 采用默认值→可以确定缺省；F 加载失败→两字段必填；负数/浮点被拒→类型严格。

**结果**：not_run（未启动游戏）

### WAIT-T8-unreferenced-objects-dead-check — `not_run`

验证 4 个 0 入边对象（121009 Wait3minutes_b、121011 Wait4minutes_b、121014 Wait6minutes、121016 Wait8minutes）是否真的是死数据。A=原版；B=把 121009.Duration 180→1、121014.Duration 360→1（其它不动），看任何已知 41 策略/教程是否变化；C=克隆 120391，把其 Wait 槽换成 121009（先原值 180，再改 1），看引擎是否接受并等待。另检查 archive/scenarios 或其它 NDF 是否有按导出名/ID 引用（静态）。判读：B 无变化 + C 生效→它们只是未接线模板；B 有变化→存在静态图外的读取路径。

**结果**：not_run（未启动游戏）

### WAIT-T9-wait-vs-transition-condition — `not_run`

区分宏动作 Wait 与 TSequenceCondition_Wait 的计时。A=原版某训练/普通策略（例 119926 AI Attack：#119957 Condition Phase(2)、#119958 Condition Wait(Time=240) 转 Destination 120319；或 Tuto 4 的 Condition）；B=只克隆并改 transition 的 TSequenceCondition_Wait.Time 240→30；C=只改同状态下 GeneratorList 里的 120583.Duration 10→30；D=两者同改。比较状态切换时点（B 变）与状态内 AirStrike/动作间隔（C 变），确认互不影响。判读：B 只动边界时点、C 只动边界内部→两套计时独立；若 C 也动边界→Wait 可能参与状态时长。

**结果**：not_run（未启动游戏）

### WAIT-T10-tutorial-long-waits — `not_run`

验证 AI Tuto 3/4/5 的长等待是否在控制教程节奏。克隆 121152（AI Tuto 3/121155）、121166（AI Tuto 4/121169）、121182（AI Tuto 5/121185），各做一个去掉全部 Wait 的版本（A 原版 / B 去 Wait / C 把全部 Duration 改 1），走 AI Tuto 场景（同教程脚本/固定种子）。记录每个教学事件/动作触发时点、教程是否完成、是否卡住。判读：B/C 把事件挤在一起但教程仍完成→Wait 只是节奏；B/C 卡住/失败→教程脚本依赖这些等待；无差→Wait 在教程里不计时或另有控制。

**结果**：not_run（未启动游戏）

## 10. 未解 / 待验证（open_questions）

- Wait 的运行时语义：它是不是严格的顺序阻塞（等 Duration 秒再处理 GeneratorList 的下一项）？还是只限制同类的下一个动作（如 AirStrike），或是一个可被新状态打断的定时器？数据只给出放置模式与名字，未跟源码（WAIT-T1/T2/T6）。
- Duration 的单位是不是‘秒’、是否受游戏速度/暂停影响、从何时起算（前一个宏完成后？生成时刻？）：名称与数值 17/17 对应几乎锁定秒，但墙钟 vs 模拟秒未证。
- GenerationType 的 7 与 1 是什么：为什么 Wait 是 7 为绝对主流、只有 *FixedSize* 两个用 1？“FixedSize”指的是等待时长固定、生成数量固定（不受军力/难度缩放），还是另一回事？枚举成员名不存在于 NDF/EXE（WAIT-T3）。
- 为什么教程是 121152/121166/121182 这些长等待，且 `_b` 同值变体 5 个中 3 个被用（121005/121007/121013）、2 个不用（121009/121011），另有 Wait6minutes 121014 与 Wait8minutes 121016 也没人用？是旧版/废弃的节奏版本，还是留给场景脚本按名调用？全库所有 NDF 之外的包/脚本有没有读它们未查（WAIT-T8）。
- 120583 为何集中在 AirStrike 之间（46 个直接夹在两个空袭之间）？是给空袭加的 10 秒冷却吗？同一 Wait 在每个生成器里是否只算一次/每次状态循环都会重置？改小/删掉会不会让 AI 无限连发空袭（WAIT-T6）？
- 120431 的 3 个连续 Wait10sec 是 30 秒，还是引擎只识别一个/去重？120349/120391 各有两个相同 Wait 分散在列表里，语义是累计吗（WAIT-T2）？
- Wait 在 GeneratorList 表尾（121127/121152/121166/121182）时会不会延后到下一状态（transition）的时点，还是被直接忽略（WAIT-T5）？
- 把 Wait 放在 GeneratorList 第 0 位（原版 0 次）会怎样：先等再执行？还是被跳过？原版从无样本。
- 若去掉 Duration 或 GenerationType 会怎样（原版 0 缺失）：默认值/加载失败/被当成 0 秒？若 Duration=0 或极大（UInt32 溢出）会立即/卡死/回绕吗（WAIT-T7）？
- NDF 的 Wait schema 只声明 GenerationType 与 Duration，而 EXE 的基类注册表还有 ProdProperties/PoolModelList/PoolType/NumberOfMacro 等 8 个字段槽。若强制给 Wait 对象加这些属性（NDF 未声明）会加载失败、被忽略，还是引擎会读并让 Wait 变成会造兵的宏？未测。
- 13 个被引用 Wait 都可达（按 Origine 门控），但 12 个含 Wait 的生成器不可达（120349/120351/120353 + 9 个不在策略图）。这些生成器里的 120583 是否曾属于旧策略或未启用状态机？是否引擎还有非 FirstGenerator/Transition 的消费路径？
- `TTreeGenerator_WaitFreeAndFlee` 是唯一的 Wait 名行为树（没有 TTreeGenerator_Wait）；TMacroAction_Wait 到底由哪个行为树类执行、WaitFreeAndFlee 是不是“防守等待+逃跑”另一路由，RTTI 不能回答。
- 宏动作家族另外 9 个类（Attack 的 LaunchASAP_RatioMin、Capture 的 CaptureMinPoolValue 等）以阈值形式间接控制“何时开始”；Wait 是唯一纯时间动作，但它是否只是在 GeneratorList 里起延迟作用，还是会影响整个策略评分/优先级？未跟踪。
- 原版 41 个策略里有 18 个完全不含 Wait（含 7 个 AI Attack、5 个 AI Defense Progressive、1 个 AI Defense、AI Tuto 2，以及 4 个 StrategyName 未解析的策略），是设计差异（持续时间短/没有空袭/未配置）还是版本遗留？
- 全库 15,874 条 EXPR 路径全唯一，17 个 Wait 都有唯一导出名；但 EXE 字符串中 Wait* 导出名 0 命中且没有 Wait 专属调试串。导出名是否被引擎按名读取/仅给编辑器/工具用，克隆的新 Wait 无 EXPR 名是否被接受，未测（WAIT-T4）。
- 上述结论只对 data/ndf/everything.ndfbin 与 WarGame3.exe.orig 有效；其它 mod NDF、dlc 包或场景脚本里是否有额外的 Wait 实例/按名引用未全库扫描。

## 11. 证据与来源

### 11.1 关键证据（本轮只读重算）

- 类身份：TMacroActionDescriptor_Wait = classes[347]；17 个对象（按实例数 116/375）；2 个声明属性 pid 1894 GenerationType、1895 Duration；所有 17 个对象都恰好有这两个属性（顺序 1894→1895），没有第 3 个属性、没有字符串。
- snapshot：data/ndf/everything.ndfbin 1,578,004 B；SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR（全唯一）；385,812 个 ObjectReference 槽。
- 实例：17 个 id = 120583 + 121003–121018（两段；跨度内缺 419 个 id）；17/17 top-level；17/17 有唯一 EXPR 导出（$/GFX/Everything/Wait*），无重复、无一个多路径。
- 属性值：GenerationType 7×15 / 1×2（GT1 仅 121017、121018）；Duration 10×1, 30×1, 60×2, 120×2, 180×3, 240×3, 300×2, 360×1, 420×1, 480×1；17/17 填充；两个字段均为 100%。
- Duration 单位：17/17 导出名与整数值一一对应（Wait10sec=10; Wait30sec=30; Wait1minute(_b)=60; Wait2minutes(_b)=120; Wait3minutes(_b)=180; Wait4minutes(_b)=240; Wait5minutes(_b)=300; Wait6minutes=360; Wait7minutes=420; Wait8minutes=480; FixedSize 180/240）→ 秒。
- 入边：全库 126,019 个对象的所有属性递归扫描，共 70 个 ObjectReference 槽指向 Wait；来源 100% 是 TSequenceGeneratorDescriptor_Wargame.GeneratorList；50 个不同生成器（152 的 32.9%）/ 13 个不同 Wait 对象 / 64 个不同 (generator,Wait) 对；70/1,054=6.64%；target class id 无不匹配、无悬空目标。
- 入边分布：每生成器的 Wait 槽数 hist {1:43, 2:2, 3:2, 5:1, 6:2}；每对象槽数 120583=53，121008=3，121003/121005/121012=2，121004/121006/121007/121010/121013/121015/121017/121018=1，121009/121011/121014/121016=0；0 入边 4 个。
- 出边：0 条 ObjectReference（无 List/Map/MapList 嵌套引用）；只有 2 个标量字段；无字符串。
- 位置：0-based 位置 hist 1:3, 2:3, 3:1, 4:3, 5:6, 6:24, 7:12, 8:6, 9:5, 10:4, 11:1, 12:1, 13:1；第 0 位 0 个；末尾 4 个（120583@121127、121018@121152、121013@121166、121008@121182）；Wait 连续段只有 1 个：120431 的 [Wait×3]（其余 67 个 run 长度 1，共 68 run）。
- 紧邻：全 70 槽的 previous={AirStrike:49,Attack:8,Capture:5,Defense:5,Wait:2,Supply:1}，next={AirStrike:49,Attack:8,Defense:4,end:4,Capture:3,Wait:2}；47 对 AirStrike→AirStrike。120583 的 53 槽：47 个前项 AirStrike、47 个后项 AirStrike、46 个直接夹在两个 AirStrike 之间；120431 的 3 连 Wait10sec 在 AirStrike×2 与 AirStrike 之间。
- 策略：23/41 个策略含 Wait（静态与 Origine 门控可达同为 23）；其中 20 个只用 120583（含 AI Tuto 1），3 个教程（121155 AI Tuto 3、121169 AI Tuto 4、121185 AI Tuto 5）使用长等待；18 个策略不含 Wait（列表见 relations.reachability）。
- 生成器：含 Wait 的 50 个生成器中 41 个在策略图、38 个在 Origine 门控假设下可达；12 个不可达（120349,120351,120353,121078,121079,121085,121086,121092,121093,121109,121112,121113）；9 个完全不在策略图（121078,121079,121085,121086,121092,121093,121109,121112,121113）；13 个被引用 Wait 都至少有一个可达生成器。
- 共享：120583 53 槽/47 生成器/20 策略；121008 3/3；121003、121005、121012 各 2 槽；其余被用对象 1 槽；120335 是含 Wait 的最热生成器（11 个策略）；120348 2 个策略。120583 在同一生成器内重复：120349/120391 各 2 次，120431/121127 各 3 次，共 6 个多余槽（53 槽 − 47 生成器）。
- 教程上下文：121152（AI Tuto 3，11 项）含 121003/121005/121008/121017/121018（5 个 Wait）；121166（AI Tuto 4，13 项）含 121004/121005/121003/121008/121012/121013（6 个）；121182（AI Tuto 5，14 项）含 121015/121006/121012/121010/121007/121008（6 个）。AI Tuto 1 的 121127 用 120583×3；AI Tuto 2（121143）不用 Wait。
- T-34：Unit_T34_85M #19914 的 BFS 闭包 295 对象/107 类中 Wait=0、任何宏=0、generator=0；data/editor/project.json 对 TMacroActionDescriptor_Wait / Wait10sec 0 命中。
- EXE（只读 pefile+capstone）：data/orig/WarGame3.exe.orig 30,103,040 B；SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE。类名 TMacroActionDescriptor_Wait 在 file off 0x15f44e8=VA 0x19f50e8；类描述符构造在 0x10473bf–0x10473da 推 0x19f50e8/0x4c/0x1067450/[0x2058ce8]，存 [0x2058cb0]；Wait 子类注册函数 0x1074280 只注册 Duration(+0x48；字符串把 0x193fb78；type ctor 0x5447e0)；基类注册函数 0x10742b0 注册 GenerationType+0x0c 等 10 个字段；对象大小 0x4c。
- RTTI（archive/shelved/reverse_engineering/re_rtti.txt）：L12049 TMacroActionDescriptor_Wait、L12050 TMacroAction_Wait、L12080 TTreeGenerator_WaitFreeAndFlee、L11998 TCondition_WaitTime、L12152 TSequenceConditionInstance_Wait、L12154 TSequenceCondition_Wait、L11912–11913 TMacroActionGenerationType traits、L12005–12006 基类；无 TTreeGenerator_Wait 这个类名。
- EXE 字符串：无 Wait10sec/Wait30sec/…/Wait* 对象导出名（0 命中）；4 个 FixedSize 子串都是无关的 UI/容器名（HasFixedSize、AssumeChildrenAreFixedSize、TZQueryBatchFixedSizeArrayFloat3 ×2）；无 Wait 专属调试串；0x15f44e8 后的类属性名块是基类的 GenerationType..MaintainDescriptor，Duration 字符串 0x193fb78 在另一个通用字符串块，由 0x1074280 引用。
- 交叉深档：docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json 的 macro_action_anatomy：Wait 17 objects / 13 referenced / 70 occurrences / 2 props；本档与其一致。TMacroActionDescriptor_Attack/Capture 深档亦确认各自 10 个声明属性不含 Duration。docs/UNIT_SCHEMA.md:380：TMacroActionDescriptor_Wait 17 / 2 / Duration, GenerationType。
- schema：data/reports/schema_reference.json:28583–28616 TMacroActionDescriptor_Wait：objects=17，Duration(UInt32, used 17, fill 1.0, samples 10/30/60)，GenerationType(Int32, used 17, fill 1.0, samples 7/1)；与重算一致。

### 11.2 来源清单

- docs/modules/DEEP_PLAN.md:27–47（§2 深度档案格式）、:54–63（子 Agent 只读边界）
- data/reports/schema_reference.json:28583–28616（TMacroActionDescriptor_Wait：17 对象 / Duration、GenerationType / fill 1.0）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8；126,019 对象 / 375 类 / 1,996 属性 / 30,258 TOPO / 15,874 EXPR；只读 core/ndf.py 全量解析）
- docs/UNIT_SCHEMA.md:380,383（TMacroActionDescriptor_Wait 17 / 2 Duration, GenerationType；TSequenceCondition_Wait 16 / 1 Time）
- docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json / .md（macro_action_anatomy、152 个生成器、1,054 槽、GeneratorList 排序/共享/可达性；§2.2、§2.5、§5、§6）
- docs/modules/deep/TMacroActionDescriptor_Attack.json / .md（宏族 GenerationType 分布/比较、EXE 基类注册 0x10742b0、GeneratorList 共享/可达）
- docs/modules/deep/TMacroActionDescriptor_Capture.json / .md（宏族对照、EXE 子类注册做法、Pool 引用对照；CAP 的 Duration 说明：Duration 属 Wait）
- docs/modules/deep/TPoolElement.md（GeneratorList → 宏 → TPoolModel → TPoolElement 的 1,054/163 连接，用于确认 Wait 不参与池）
- docs/modules/DEEP_QA.md（必填 14 键；key_fields 覆盖全部声明属性；tests 全部 not_run）
- docs/NDF_DATA_GRAMMAR.md:39–86（对象/值类型；ObjectReference 8 字节=id+class seed；0x02/0x03 Int32/UInt32）
- docs/UNIT_AUTHORING_GUIDE.md:75–94（四条硬规则/标识）、§4（420–430 克隆底稿）；docs/modules/05-identity-logic.md:181–196（TIAStratModuleDescriptor，单位级）；docs/modules/00-overview.md:46（T-34 第 22 槽 IAStratController）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md、decks.md 及同目录 *.md（grep Wait/MacroAction/GeneratorList/Attendre/Duration：0 个宏/Generator 条目，仅 parWaitBetweenShot、FuelMoveDuration、DeploymentDuration 等同名子串无关项）
- archive/research/rd_mod-src/**/*.md（grep MacroAction/GeneratorList/Wait10/Duration/Attendre：0 命中本类）
- archive/shelved/reverse_engineering/re_rtti.txt:11912–11913,11998,12005–12006,12049–12050,12080,12152,12154（TMacroActionGenerationType / TMacroActionDescriptor_Wait / TMacroAction_Wait / TTreeGenerator_WaitFreeAndFlee / TCondition_WaitTime / TSequenceCondition_Wait）
- data/orig/WarGame3.exe.orig（30,103,040 B；SHA-256 FE70E785…ECDE）；只读 pefile+capstone：类描述符 0x10473bf–0x10473da；Wait 子类注册 0x1074280；基类注册 0x10742b0；类名 off 0x15f44e8；Duration 字符串 VA 0x193fb78；RTTI 0x1f6f0b8 / 0x1f6f0f4
- Eugen Systems · Steel Division: Normandy 44 Modding Manual — AI section（https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf ；2026-12-21 web_search 索引摘录；同厂 IAStrat 模型，无 Wait 字段级说明）
- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets （2026-12-21 web_fetch；AI 节只有 unit IAStrat/fuite_IAstrat，无宏动作/Wait）
- 2026-12-21 web_search："TMacroActionDescriptor_Wait" / "Wait10sec" / "Wait30sec" / "Wait3minutes_FixedSize" / "TMacroActionGenerationType" / "Wargame Red Dragon" GeneratorList AI — 无相关公开字段文档或枚举成员表
- 2026-12-21 本机只读重算：%TEMP%\wait_analyze.py、wait_context.py、wait_exe.py、wait_exe_reg.py、wait_exe_reg3.py、wait_exe_reg4.py、wait_build_json.py；数据源仅 everything.ndfbin、WarGame3.exe.orig、re_rtti.txt、本地文档（未启动游戏、未改 NDF、未改其它文件）

### 11.3 方法 / 边界

- **只读重算**：`%TEMP%\wait_analyze.py` 用 `core/ndf.py` 全量载入 `everything.ndfbin`（EXPR 树按 `(u32 token, u32 oid, u32 child_count, child_count×u32 relative_offset[])` 递归，token→`n.trans`）；`wait_context.py` 做紧邻/位置/教程上下文；`wait_exe.py` 做 EXE 字符串扫描；`wait_exe_reg*.py` 用 `archive/shelved/tools_legacy/re_pe.py` + capstone 只读反汇编类描述符与注册函数。**未启动游戏、未改 NDF、未改任何其它文件**（只写本档 JSON 与本 MD）。
- **口径**：引用计数 = 126,019 个对象全部属性递归 List/MapList/Map 的 ObjectReference 槽；可达性 = 沿用 TSequenceGenerator 深档的 Origine 门控假设 BFS；“策略数”是静态（FirstGenerator + 策略自己的 TransitionList 端点），不是实测。
- **不验证**：引擎何时/按什么顺序消费 GeneratorList、Wait 是否阻塞、Duration 的实际 tick/暂停行为、GenerationType 的 7/1 语义；这些只在 §9 的 tests 与 §10 的 open_questions。

## 附录 A：50 个含 Wait 的生成器（按 id）

> 列：生成器 id / 表长 / Wait 数 / Wait 位置（0-based）/ Wait 对象 ids / 静态策略数（门控可达数）/ FL ratio。

| 生成器 | len | Wait 数 | 位置 | Wait ids | 策略（可达） | FL/ratio |
|---|---|---|---|---|---|---|
| 120335 | 8 | 1 | 6 | 120583 | 11 (11) |  |
| 120338 | 8 | 1 | 6 | 120583 | 1 (1) |  |
| 120340 | 7 | 1 | 5 | 120583 | 1 (1) | 1/0.60 |
| 120342 | 8 | 1 | 6 | 120583 | 1 (1) |  |
| 120348 | 9 | 1 | 7 | 120583 | 2 (2) | 1/1.00 |
| 120349 | 12 | 2 | 1,10 | 120583,120583 | 1 (0) | 1/1.00 |
| 120351 | 8 | 1 | 6 | 120583 | 1 (0) | 1/0.60 |
| 120353 | 8 | 1 | 6 | 120583 | 1 (0) | 1/0.30 |
| 120357 | 10 | 1 | 8 | 120583 | 1 (1) | 1/0.60 |
| 120359 | 10 | 1 | 7 | 120583 | 1 (1) | 1/0.80 |
| 120361 | 9 | 1 | 7 | 120583 | 1 (1) |  |
| 120383 | 8 | 1 | 6 | 120583 | 1 (1) |  |
| 120385 | 7 | 1 | 5 | 120583 | 1 (1) | 1/0.60 |
| 120387 | 8 | 1 | 6 | 120583 | 1 (1) |  |
| 120391 | 12 | 2 | 1,10 | 120583,120583 | 1 (1) | 1/1.00 |
| 120393 | 8 | 1 | 6 | 120583 | 1 (1) | 1/0.60 |
| 120395 | 8 | 1 | 6 | 120583 | 1 (1) | 1/0.30 |
| 120397 | 10 | 1 | 8 | 120583 | 1 (1) | 1/0.60 |
| 120399 | 10 | 1 | 7 | 120583 | 1 (1) | 1/0.80 |
| 120401 | 9 | 1 | 7 | 120583 | 1 (1) |  |
| 120423 | 8 | 1 | 6 | 120583 | 1 (1) |  |
| 120425 | 7 | 1 | 5 | 120583 | 1 (1) | 1/0.60 |
| 120427 | 8 | 1 | 6 | 120583 | 1 (1) |  |
| 120431 | 11 | 3 | 7,8,9 | 120583,120583,120583 | 1 (1) | 1/1.00 |
| 120433 | 8 | 1 | 6 | 120583 | 1 (1) | 1/0.60 |
| 120435 | 8 | 1 | 6 | 120583 | 1 (1) | 1/0.30 |
| 120437 | 10 | 1 | 8 | 120583 | 1 (1) | 1/0.60 |
| 120439 | 10 | 1 | 7 | 120583 | 1 (1) | 1/0.80 |
| 120441 | 9 | 1 | 7 | 120583 | 1 (1) |  |
| 121020 | 7 | 1 | 5 | 120583 | 1 (1) |  |
| 121021 | 8 | 1 | 6 | 120583 | 1 (1) |  |
| 121022 | 7 | 1 | 5 | 120583 | 1 (1) | 1/0.60 |
| 121040 | 9 | 1 | 7 | 120583 | 1 (1) | 1/0.60 |
| 121041 | 8 | 1 | 6 | 120583 | 1 (1) |  |
| 121042 | 9 | 1 | 7 | 120583 | 1 (1) | 1/0.90 |
| 121078 | 8 | 1 | 6 | 120583 | 0 (0) | 1/0.60 |
| 121079 | 11 | 1 | 9 | 120583 | 0 (0) |  |
| 121085 | 8 | 1 | 6 | 120583 | 0 (0) | 1/0.60 |
| 121086 | 11 | 1 | 9 | 120583 | 0 (0) |  |
| 121092 | 8 | 1 | 6 | 120583 | 0 (0) | 1/0.60 |
| 121093 | 11 | 1 | 9 | 120583 | 0 (0) |  |
| 121109 | 8 | 1 | 6 | 120583 | 0 (0) | 1/0.60 |
| 121110 | 7 | 1 | 1 | 120583 | 1 (1) | 1/1.00 |
| 121111 | 11 | 1 | 7 | 120583 | 1 (1) |  |
| 121112 | 8 | 1 | 6 | 120583 | 0 (0) | 1/0.60 |
| 121113 | 8 | 1 | 6 | 120583 | 0 (0) | 1/0.30 |
| 121127 | 7 | 3 | 2,4,6 | 120583,120583,120583 | 1 (1) |  |
| 121152 | 11 | 5 | 2,4,6,8,10 | 121003,121005,121008,121017,121018 | 1 (1) | 1/0.60 |
| 121166 | 13 | 6 | 2,4,6,8,10,12 | 121004,121005,121003,121008,121012,121013 | 1 (1) | 1/0.85 |
| 121182 | 14 | 6 | 3,5,7,9,11,13 | 121015,121006,121012,121010,121007,121008 | 1 (1) | 1/0.60 |

## 附录 B：23 个含 Wait 的策略

| 策略 id | 名（StrategyName 解析） | Wait 槽 | Wait ids | 含 Wait 的生成器 |
|---|---|---|---|---|
| 119927 | AI Defense Progressive | 1 | 120583 | 120335 |
| 119928 | AI Defense Ultime | 3 | 120583 | 120338,120340,120342 |
| 119929 | AI Rush | 5 | 120583 | 120348,120349,120351,120353 |
| 119930 | AI alamo | 4 | 120583 | 120335,120357,120359,120361 |
| 119931 | AI Attack | 1 | 120583 | 120335 |
| 119932 | AI Defense Progressive | 1 | 120583 | 120335 |
| 119933 | AI Defense Ultime | 3 | 120583 | 120383,120385,120387 |
| 119934 | AI Rush | 4 | 120583 | 120391,120393,120395 |
| 119935 | AI alamo | 4 | 120583 | 120335,120397,120399,120401 |
| 119936 | AI Attack | 1 | 120583 | 120335 |
| 119937 | AI Defense Progressive | 1 | 120583 | 120335 |
| 119938 | AI Defense Ultime | 3 | 120583 | 120423,120425,120427 |
| 119939 | AI Rush | 5 | 120583 | 120431,120433,120435 |
| 119940 | AI alamo | 4 | 120583 | 120335,120437,120439,120441 |
| 119942 | AI Defense Progressive | 1 | 120583 | 120335 |
| 119949 | AI Attack | 1 | 120583 | 120335 |
| 121036 | AI Defense | 4 | 120583 | 120335,121020,121021,121022 |
| 121053 | Neutral AI | 3 | 120583 | 121040,121041,121042 |
| 121121 | Turtle AI | 3 | 120583 | 120348,121110,121111 |
| 121130 | AI Tuto 1 | 3 | 120583 | 121127 |
| 121155 | AI Tuto 3 | 5 | 121003,121005,121008,121017,121018 | 121152 |
| 121169 | AI Tuto 4（推认；StrategyName hash 未解析） | 6 | 121003,121004,121005,121008,121012,121013 | 121166 |
| 121185 | AI Tuto 5（推认；StrategyName hash 未解析） | 6 | 121006,121007,121008,121010,121012,121015 | 121182 |

*dossier_author: `deep-macro-wait` · updated: 2026-12-21 · 只写 `data/modules/deep/TMacroActionDescriptor_Wait.json` + `docs/modules/deep/TMacroActionDescriptor_Wait.md`；未启动游戏、未改任何 NDF。*
