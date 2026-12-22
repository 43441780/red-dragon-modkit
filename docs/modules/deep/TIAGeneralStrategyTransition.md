# TIAGeneralStrategyTransition · AI 通用策略过渡

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-iastrat-trans` · 状态 **needs_test** · 置信度 **推测**
>
> 机器可读版：[`data/modules/deep/TIAGeneralStrategyTransition.json`](../../../data/modules/deep/TIAGeneralStrategyTransition.json) · schema：`data/reports/schema_reference.json:27394–27443`
>
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B；126,019 对象 / 375 类 / 1,996 属性；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）；`data/orig/WarGame3.exe.orig` 只读字符串；`archive/shelved/reverse_engineering/re_rtti.txt`。**本次未启动游戏、未改 NDF / 游戏文件、未执行测试。**

## 0. 一句话

41 个 AI 通用策略的有向状态转移边：Origine（当前生成器）经 Condition（Phase/Wait/Compare/And/Or/Not 条件树）判定后切到 Destination（下一个 TSequenceGeneratorDescriptor_Wargame），从而把 AI 的宏观行动编排（GeneratorList 里的 Capture/Attack/Defense/AirStrike…）换成下一套。全库 260 条，只有 TIAGeneralStrategy.TransitionList 一个入边属性：221 个槽位→210 条在用（199×1+11×2），50 条无人引用；不挂在任何单位/T-34 模块链上。

关键数字先放这里：**260 条 transition / 3 个属性**；**210 条在用（221 个 TransitionList 槽位；199×1 + 11×2）/ 50 条 0 入边**；**41 个 TIAGeneralStrategy（30 个被 TIASkirmishList 或 TIASkirmishDescriptor 引用，11 个 0 入边）**；**152 个 TSequenceGeneratorDescriptor_Wargame（137 个出现在策略图，15 个从未；3 个全库 0 入边）**；**195 个 TSequenceCondition_* 对象（152 个根对象、152 个叶对象、10 个无入边）**；最热条件 **#120334 被 60 条 transition、12 个策略共享**；**15 条列表内边 Origine 不可达（6 策略）**；**26 条自环 / 12 对重复 (O,D)**。

## 1. 它是什么：对象图里的位置

`TIAGeneralStrategyTransition` 是战略 AI「通用策略（TIAGeneralStrategy）」的**有向状态转移记录**。每条记录只有 3 个属性、全是 ObjectReference：`Origine` → 源生成器，`Condition` → 条件树，`Destination` → 目标生成器。把 41 个策略的 `TransitionList` 当边表读，就得到 41 张小状态机：初始状态是 `FirstGenerator`，某条边的 Condition 成立时从 Origine 跳到 Destination。

生成器是 `TSequenceGeneratorDescriptor_Wargame`：它的 `GeneratorList` 是一串 `TMacroActionDescriptor_*` 的引用（Capture / Attack / Defense / AirStrike / Supply / Deploy / Wait / Reco / Test）。因此一次 transition 切换的不是单个单位，而是**AI 之后一段宏观行动清单**。例如 `#120335` 的 GeneratorList 是 `Defense, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike`（8 项）。

- **引用谁（出边）**：`Origine` 260 条 → 136 个 `TSequenceGeneratorDescriptor_Wargame`；`Destination` 260 条 → 103 个同型对象（两者并集 148 个）；`Condition` 260 条 → 152 个不同根条件对象（全部递归共 185/195 个 TSequenceCondition_* 对象，152 个不同叶对象）。没有标量、字符串或本地化字段。
- **被谁引用（入边）**：全库 ObjectReference 递归扫描只有 `TIAGeneralStrategy.TransitionList` 一个来源——221 个槽位、40 个策略；去重 210 个 transition（199 条×1 + 11 条×2）。其余 50 条 0 入边。其它类/其它属性 0 条；TIASkirmishList / TIASkirmishDescriptor 只指向 TIAGeneralStrategy，不直接指向本类。
- **不在 T-34 链里**：从 `Unit_T34_85M #19914` 沿 ObjectReference 递归 BFS 295 个对象，0 个 `TSequence*` / `TIAGeneralStrategy*` / `TSequenceGenerator*`。T-34 的第 22 槽是 `IAStratModule #21184 → TIAStratModuleDescriptor #34723`（单位级、78 个），与本类**没有任何引用边**。

```text
TIASkirmishList #119925（选择入口）
 ├ IAStrategyListForSoloCampaign[0] ───────────────→ TIAGeneralStrategy #119926「AI Attack」
 ├ IAStrategyConfiguration[0][1][0..2] ───────────→ TIAGeneralStrategy #119949 / #119927 / #119929
 └ IATestAntiRegressionDescriptor → #119948 ──────→ TIAGeneralStrategy #120254（0 条 transition 的测试策略）

TIAGeneralStrategy #119926「AI Attack」（hash 788632811471）
 ├ StrategyName  → LocalisationHash 788632811471 → us "AI Attack"
 ├ FirstGenerator → TSequenceGeneratorDescriptor_Wargame #119956
 │                    GeneratorList = [Capture, Attack, Attack, Attack, Attack, Deploy, Supply]
 └ TransitionList → [ #119957, #119958 ]
      #119957  Origine #119956  ── Condition #120316 (PhaseType=2) ──→  Destination #120317
      #119958  Origine #120317  ── Condition #120318 (Time=240)   ──→  Destination #120319

Destination #120317 的 GeneratorList = [Capture, Attack, AirStrike, Supply]
Destination #120319 的 GeneratorList = [Capture, Attack, Supply, AirStrike, Capture]
```

注意：**图上的读法是根据字段名与图结构**。引擎是否真的在『当前 generator == Origine』时检查 Condition、TransitionList 是否按顺序优先级，RTTI/字符串/数据都没有直接证明；原版数据里 50 条孤儿边与 15 条不可达边还提示旧数据/死分支。故本档记 `推测 / needs_test`。

### 1.1 容易混淆的邻居

| 类 | 数量 | 是什么 | 与本类关系 |
|---|---:|---|---|
| `TIAGeneralStrategyTransition` | 260 | 本类：一条状态转移边（Origine / Condition / Destination） | — |
| `TIAGeneralStrategy` | 41 | AI 通用策略本体：StrategyName + FirstGenerator + TransitionList | `TransitionList` 是唯一入边（221 条 → 210 个）；`FirstGenerator` 指向另一类（生成器） |
| `TSequenceGeneratorDescriptor_Wargame` | 152 | AI 宏观行动生成器：GeneratorList（`TMacroActionDescriptor_*`）+ 可选 FrontLineType / ForcedFrontlineRatio | 本类的 Origine 与 Destination 全部指向它（260+260 条 → 148 个不同对象） |
| `TSequenceCondition_*` | 195 | 条件树节点：Compare / Phase / Wait / And / Or / Not / CmdInDeck | 本类的 Condition 全部指向它（260 条 → 152 个根） |
| `TMacroActionDescriptor_*` | 193 | 宏动作描述符（Capture/Attack/Defense/AirStrike/Supply/Deploy/Wait/Reco/Test/Harass） | **不是**本类直接目标；它们被生成器的 GeneratorList 引用（1,054 项） |
| `TIAStratModuleDescriptor` | 78 | 单位级 AI 兵种/行为/采购池描述符（经 selector 上单位） | 与本类**无引用边**；不要混。T-34 的 `IAStratModule` 是它 |
| `TIASkirmishList` / `TIASkirmishDescriptor` | 1 / 1 | 全局选择入口：22 条 solo campaign 列表、3×4 策略配置、anti-regression 描述符 | 指向 TIAGeneralStrategy（30 个不同策略），不直接指向 transition |

`TSequenceCondition_*` 在 NDF 共 7 个可实例化类（Compare 103、Phase 38、Wait 16、And 34、Or 1、Not 2、CmdInDeck 1）；`TSequenceGeneratorDescriptor_Wargame` 的 152 个实例里有 47 个写 `FrontLineType=1` 和 `ForcedFrontlineRatio`（0.3–1.0）。这些都属于相邻类，不是本类的声明属性。

## 2. 全库数据画像（只读重算）

### 2.1 声明属性：3 个，全部必填、全部 ObjectReference

| # | 属性 | NDF 类型 | 填充 | 含义（本档判断） |
|---:|---|---|---:|---|
| 1 | `Origine` | ObjectReference → `TSequenceGeneratorDescriptor_Wargame` | 260/260 | 源生成器；按名字与图结构是「当前状态」，是否硬门控未测 |
| 2 | `Condition` | ObjectReference → `TSequenceCondition_*` | 260/260 | 布尔条件树根；6 个根类，可嵌套 |
| 3 | `Destination` | ObjectReference → `TSequenceGeneratorDescriptor_Wargame` | 260/260 | 目标生成器；条件成立后切换到的状态（推断） |

- **类表**：class index **331**；声明属性 id **1824 Origine / 1825 Condition / 1826 Destination**；没有第 4 个属性。
- **实例**：**260 个**，object id **119957–121330**（有空洞，和策略/条件/生成器对象交错）；260/260 都是 **TOPO 顶层对象**；**没有** `ClassNameForDebug` / `_ShortDatabaseName` / GUID（无法按名字找，只能按 id + 关系）。
- **值类型**：3 个属性各 260 次，全部 `0xBBBBBBBB` ObjectReference；没有 Bool/Int/Float/List/String 字段，没有缺省或空列表。`schema_reference` 的 `used/total=260/260, fill=1.0` 与本档重算一致。
- `schema_reference.json:27394–27443` 的三条 meaning 是自动直译（origine/destination/condition），没有语义；本档不采信直译，字段含义来自字段名、类型、RTTI 与整图结构。

### 2.2 入边全部来自 TIAGeneralStrategy.TransitionList

- **总数**：`TIAGeneralStrategy.TransitionList` 是 `List<ObjectReference>`。221 个槽位 → **210 个不同 transition**（199 条 ×1 + **11 条 ×2**）；40 个策略写了 TransitionList（41 个中的 1 个没写：`#120254`）。**另外 50 条 transition 0 入边**；全库没有任何其它类/属性指向它们。
- **槽位长度直方图**（按策略 count）：`0:1, 1:6, 2:5, 3:5, 4:3, 5:6, 6:1, 8:7, 10:2, 13:4, 14:1`，合计 **221**。最长 14 条（#119951），最多见的 8 条（7 个策略）。
- **共享 transition**（被 2 个策略的 TransitionList 同时收录）：

| transition | 被哪些 TIAGeneralStrategy 引用 |
|---|---|
| 119957 | 119926, 121070 |
| 119958 | 119926, 121070 |
| 120105 | 119946, 119947 |
| 120106 | 119946, 119947 |
| 120107 | 119946, 119947 |
| 120291 | 119952, 119953 |
| 120306 | 119954, 119955 |
| 120307 | 119954, 119955 |
| 120308 | 119954, 119955 |
| 120309 | 119954, 119955 |
| 120310 | 119954, 119955 |

- `#119926` 与 `#121070` 的 **TransitionList 完全相同**（[119957, 119958]），但 FirstGenerator 不同（#119956 vs #121071）。`#119946` 与 `#119947` 共享 3 条，`#119952`/`#119953` 共享 1 条，`#119954`/`#119955` 共享 5 条。
- **孤儿**：50 条，id 见 §2.5 / 附录 B / JSON `named_anomalies.unused_transition_ids`。根条件类为 32 Compare（其中 **19 条**用共享条件 #120334：15 条→#120335、4 条→#120561）、14 And、3 Wait、1 Phase。
- **41 个策略的名字**（us 字典解析 35/41；16 个名字）：AI Attack 10、AI Defense Progressive 9、AI Defense Ultime 3、AI Rush 3、AI alamo 3、AI Defense 2、Neutral AI 1、Turtle AI 1、AI Tuto 1/2/3 各 1；另有 6 个策略的 hash 在 4,230 个 .dic 中无条目（§2.6）。

### 2.3 Condition 解剖：6 个根类、7 个条件类、共享很重

**根类（每条 transition 的 Condition 直接指向的类）与出现次数**

| 根类 | 全部 260 条 | 在用 210 条 | 孤儿 50 条 |
|---|---:|---:|---:|
| `TSequenceCondition_Compare` | 159 | 127 | 32 |
| `TSequenceCondition_And` | 49 | 35 | 14 |
| `TSequenceCondition_Phase` | 40 | 39 | 1 |
| `TSequenceCondition_Wait` | 9 | 6 | 3 |
| `TSequenceCondition_Or` | 2 | 2 | 0 |
| `TSequenceCondition_Not` | 1 | 1 | 0 |
| **合计** | **260** | **210** | **50** |

**展开后的叶子出现次数**（`And`/`Or`/`Not` 递归，按引用出现计；同一叶对象可被多条 transition/多个树共用）

| 叶类 | 全部 260 条 | 在用 210 条 |
|---|---:|---:|
| Compare | 248 | 191 |
| Wait | 54 | 37 |
| Phase | 40 | 39 |
| CmdInDeck | 4 | 4 |
| **合计** | **346** | **271** |

**条件对象池**：195 个 TSequenceCondition_* 对象 = Compare 103 + Phase 38 + Wait 16 + And 34 + Or 1 + Not 2 + CmdInDeck 1。其中 **185 个**被某条 transition 的树引用、**10 个无入边**（121037, 121038, 121057, 121061, 121062, 121063, 121064, 121188, 121189, 121255）、**33 个只作内部节点**；全部树共 **152 个不同根对象**、**152 个不同叶对象**。

**Compare 的字段分布**（103 个对象 = 所有 Compare 对象；右列是在用 210 条 transition 树里按出现次数统计的 191 个 Compare 叶）

| 字段 | 全量 103 个 Compare 对象 | 在用树的 191 次叶出现 |
|---|---|---|
| `Operator` | 3:47, 2:45, 4:8, 1:2, 5:1 | 3:112, 2:50, 4:19, 1:7, 5:3 |
| `Multiplicator` | 1.0:38, 1.2:21, 0.8:13, 1.1:10, 2.0:6, 1.6:6, 0.5:3, 0.9:3, 1.5:2, 2.2:1 | 1.0:120, 1.2:22, 0.8:16, 1.1:8, 0.9:7, 2.0:6, 1.6:6, 0.5:3, 1.5:2, 2.2:1 |
| `Value1`（TSequenceConditionValues 下标） | 5:71, 2:10, 1:8, 9:7, 6:3, 13/10/14/15 各1 | 5:78, 6:41, 2:28, 9:16, 1:8, 10:5, 13:5, 14:5, 15:5 |
| `Value2` | 6:71, 3:8, 5:2, 8/14/13/16 各1；**缺省 18** | 6:78, 8:41, 3:8, 14:5, 13:5, 16:5；**缺省 49** |
| `AddToValue1` | 唯一值 400.0（1 个对象） | 400.0（41 次） |
| `AddToValue2` | 2.0:6, 280:2, 150/200/300/350/500/600/700/900 各1（16 个对象） | 2.0:14, 700:6, 350:6, 300:4, 500:3, 200:3, 150:2, 280:2, 600:1, 900:1 |

两个 `Value` 字段在 **103/103** 个 Compare 对象里都**恰好 1 个元素**（`Value1` 103/103；`Value2` 的 85 个有值对象 85/85），元素是 Int32 枚举下标。RTTI 明确写出其类型是 `evector<W4Type@TSequenceConditionValues@IAStrat@IA@Eugen>`，`Operator` 是 `W4Type@TOperatorType@IAStrat@IA@Eugen`（`re_rtti.txt` L11932–11939、L12108–12109）。

**Compare 的 (Value1, Value2, Operator) 模式**（全量 103 个对象，16 种；下表为前 10）

| Value1 | Value2 | Operator | 对象数 |
|---|---|---|---|
| [5] | [6] | 2 | 35 |
| [5] | [6] | 3 | 33 |
| [1] | [3] | 2 | 7 |
| [9] | 缺省 | 3 | 6 |
| [2] | 缺省 | 3 | 5 |
| [2] | 缺省 | 4 | 5 |
| [5] | [6] | 4 | 2 |
| [6] | [5] | 2 | 2 |
| [6] | [8] | 3 | 1 |
| [5] | [6] | 5 | 1 |

**最热共享条件（下表前 8 条；完整 12 条见 JSON `condition_anatomy.top_shared_root_conditions`）**

| condition | 根类 | 条件文本（本档缩写） | transition 引用 | 在用 | 策略数 |
|---|---|---|---|---|---|
| 120334 | Compare | CMP v1=[6] v2=[8] op=3 mul=1.0 add1=400.0 | 60 | 41 | 12 |
| 120551 | Compare | CMP v1=[2] v2=None op=3 mul=1.0 add2=700.0 | 6 | 2 | 1 |
| 120512 | And | And(Wait(1), CMP v1=[2] v2=None op=4 mul=1.0 add2=200.0) | 4 | 3 | 1 |
| 120544 | And | And(And(CMP v1=[5] v2=[6] op=2 mul=0.9, Wait(60)), CMP v1=[2] v2=None op=3 mul=1.0 add2=700.0) | 3 | 2 | 1 |
| 120545 | And | And(And(CMP v1=[9] v2=None op=3 mul=1.0 add2=2.0, Wait(180)), CMP v1=[2] v2=None op=3 mul=1.0 add2=350.0) | 3 | 2 | 1 |
| 120552 | And | And(And(CMP v1=[9] v2=None op=3 mul=1.0 add2=2.0, Wait(360)), CMP v1=[2] v2=None op=3 mul=1.0 add2=350.0) | 3 | 2 | 1 |
| 120558 | And | And(And(CMP v1=[5] v2=[6] op=2 mul=0.9, Wait(60)), CMP v1=[2] v2=None op=3 mul=1.0 add2=700.0) | 3 | 2 | 2 |
| 120559 | And | And(And(CMP v1=[9] v2=None op=3 mul=1.0 add2=2.0, Wait(180)), CMP v1=[2] v2=None op=3 mul=1.0 add2=350.0) | 3 | 2 | 2 |

> 缩写解释：`CMP(v1=[5], v2=[6], op=2, mul=0.8)` 依次对应 `Value1 / Value2 / Operator / Multiplicator`；`v2=None` 表示 `Value2` 属性**缺省**（不是 0/空列表）；`add1/add2` 对应 `AddToValue1/AddToValue2`（缺省即没写）。`Wait(240)` 是 `TSequenceCondition_Wait.Time=240`；`Phase(2)` 是 `PhaseType=2`；`(AND A B)` / `(OR A B)` / `(NOT A)` 是树结构。

**特殊条件结构**

- **Or**：全库只有 1 个 `TSequenceCondition_Or` 对象 `#120516`，被 `#119950` 的 transition `#120269`（#120515→#120517）与 `#120270`（#120518→#120517）当根；内容是 `Or(CMP(13,14,op2,mul1.0), And(CMP(14,13,op1,mul1.0), CMP(15,16,op3,mul1.0)))`。
- **Not**：2 个对象——`#120520` 作 `#119950` 的 `#120272` 的根；`#121062` 无入边（`Not(CMP(5,6,op4,mul1.2))`，属于 `#121061` 等未用条件链）。
- **CmdInDeck**：只有 1 个对象 `#120665`，**没有任何声明属性**。4 个叶出现：`#120106`（被 `#119946`、`#119947` 引用，和 Wait(30) 等组合）与 `#119951` 的 `#120281 / #120282 / #120285`。
- **Phase**：38 个对象，**全部 `PhaseType=2`**（40 次叶出现，39 在用）。别把它和 `TWargameStrategicGamePhaseDescriptor.GamePhaseType` 的 3/4/5 混为一谈——不是同一个枚举。
- **Wait**：16 个对象；`Time` 对象级：240×5、180×2、60×2、1×2、100/90/30/360/120 各1；叶级（含共享）：240×5、180×18、60×18、1×6、360×3、30×2、100×1、90×1。

**从模式可以猜什么（不是定论）**：`120334` 的 `CMP(v1=[6], v2=[8], op=3, mul=1.0, add1=400)` 的 60 条引用中有 52 条指向偏防守的 #120335（Defense 2 次 + AirStrike 3 次），另 4 条→#120548、4 条→#120561（二者都是 `Capture,Defense,AirStrike,Defense` 的偏守清单）——像「某项指标 6 明显弱于指标 8+400 → 转防守」的回退门。`CMP(v1=[5], v2=[6], op=2, mul=0.8)` 在 #119932 从基线 #120373（`Defense,Capture,Supply,AirStrike,Capture`）切到 #120375（`FrontLineType=1, ratio=0.6`、含 Attack 和 AirStrike）；`op=3, mul=1.2` 则切到 #120377（无 FL、偏守）。若把 `Multiplicator` 乘在 Value1 上，这恰好与 **op2≈>、op3≈<** 相容（5:6 对比→攻势 vs 防守）；`op=4/5/1` 缺少能区分的自然实验。**Value1/Value2 的枚举成员名在 EXE/RTTI/文档/社区都找不到**，不要把这些「看起来像战力/时间」的猜法写成官方语义。

### 2.4 Destination 的另一半：152 个生成器

- **TSequenceGeneratorDescriptor_Wargame**：152 个。3 个声明属性：`GeneratorList`（152/152）、`FrontLineType`（47/152，全 = 1）、`ForcedFrontlineRatio`（47/152：0.6×28、1.0×6、0.3×5、0.8×5、0.85×2、0.9×1）。无其它字段。
- **GeneratorList**：总 1,054 项，每个 1–14 项（众数 8：31 个）。项类型：Capture 266、AirStrike 246、Attack 160、Supply 132、Defense 125、Wait 70、Deploy 33、Test 14、Reco 8；**85 种不同类序**；Harass 从未出现（其 1 个对象闲置）。

| 出现次数 | GeneratorList 类序（去掉 TMacroActionDescriptor_ 前缀） |
|---|---|
| 8 | Capture, Attack, Attack, Supply, AirStrike, AirStrike, Wait, AirStrike |
| 5 | Defense, Capture, Supply, Defense, AirStrike, AirStrike, Wait, AirStrike |
| 4 | Capture, Capture, Capture, Deploy, Defense, Supply, Supply |
| 4 | Capture, Attack, Supply, AirStrike, Capture |
| 4 | Defense, Capture, Supply, AirStrike, Capture |
| 4 | Defense, Capture, Supply, AirStrike, Capture, Capture |

- **被策略图用到的范围**：137/152 个生成器出现在某个策略的 FirstGenerator 或 TransitionList 边端点。15 个从不出现（121072,121073,121078,121079,121085,121086,121092,121093,121109,121112,121113,121280,121281,121282,121305）；其中 12 个只在孤儿边里；**3 个全库 0 入边**（121109, 121112, 121113）。
- **共享**：`#120335` 出现在 11 个策略的图（其中 52 条 Destination，11 个策略见 §2.5/§4.3）；`#120333` 在 3 个策略；12 个生成器×2 策略（119956, 120317, 120319, 120348, 120492, 120495, 120546, 120290, 120543, 120560, 120305, 120557）。`#120290`/`#120305` 各是 2 个策略的 FirstGenerator。
- **宏动作对象也共享**：`TMacroActionDescriptor_*` 共 193 个对象，其中 163 个被 GeneratorList 引用（共 1,054 项，单对象最多 108 次引用）；30 个不被引用（Attack 8、Capture 8、Supply 4、Wait 4、Deploy 3、Defense 2、Harass 1）。改 `Destination` 的 GeneratorList 前也要克隆这些宏动作对象。
- **直接样本**：`#120335 = Defense,Capture,Supply,Defense,AirStrike,AirStrike,Wait,AirStrike`；`#120375 = Capture,Capture,Defense,Supply,AirStrike,AirStrike,Attack`（FL=1, ratio=0.6）；`#120543 = Capture,AirStrike,Attack,Attack,Attack,AirStrike`（FL=1, ratio=0.6）；`#121071 = Capture,Attack×4,Reco,Deploy,Supply`（#121070 的 FirstGenerator）；`#120500 = Test×14`（#120254 的 FirstGenerator）。

### 2.5 图结构：强规律与异常

- **首条 = FirstGenerator 的 Phase(2)**：40 个有 TransitionList 的策略中 **38 个**的 `TransitionList[0]` 的 `Origine == FirstGenerator` 且 Condition 是 `PhaseType=2`。两个例外是 `#119950`（FirstGenerator #120264 有两条出边；首条 #120265 是 `And(Wait(1), CMP(v1=[2], op=4, add2=200.0))`，#120267 才是 Phase(2)）与 `#121070`（首条 Origine #119956 ≠ FirstGenerator #121071）。
- **不可达边**：把 `TransitionList` 当边表、从 FirstGenerator 做可达性 BFS，**15 条**列表内边的 Origine 不可达（**6 个策略**）：

| 策略 | 名称 | 不可达边数 | transition id |
|---|---|---|---|
| 119929 | AI Rush | 2 | 119981, 119982 |
| 119932 | AI Defense Progressive | 4 | 120008, 120009, 120010, 120012 |
| 119937 | AI Defense Progressive | 4 | 120050, 120051, 120052, 120054 |
| 119952 | AI Defense Progressive | 2 | 120296, 120298 |
| 119954 | AI Defense Progressive | 1 | 120311 |
| 121070 | ∅ | 2 | 119957, 119958 |

- **#121070 的异常**：TransitionList 与 #119926 完全相同（[119957,119958]），但 FirstGenerator=#121071；两条边的 Origine 分别 #119956/#120317，都不等于 #121071。它也不被 TIASkirmishList/TIASkirmishDescriptor 引用；StrategyName hash 7948190870992734 未解析。若引擎按 Origine 门控，它的列表永远不触发；若不门控，则它只是一个换了开场清单的 Attack 变体。
- **自环**：26 条 `Origine == Destination`；20 条被策略列表引用（如 #119966、#120008、#120050、#120086、#120102、#120105、#120266、#120274、#120283–120285、#120292、#120295、#120300、#120301、#120304、#121067），6 条孤儿。**重复 (Origine, Destination)**：12 对，额外 15 条（最大 120543↔120546 各 3 条；#119952/#119953 的 120543→120543×3、120546→120543×3、120546→120546×3）。`TransitionList` 没有 priority 字段，别默认能排序/去重。
- **唯一 {O,D} 对**：245；不同 Origine 136、不同 Destination 103、并集 148、加 41 个 FirstGenerator 后 149（全库 152 个生成器）。最多出边：#120546 9、#120543 8、#120549 7、#121281 6、#120557/#120560 5；最多入边：#120335 52、#120543 9、#120546 8、#121281 6、#120325/#120373/#120413/#120457/#120528/#120548 各 5。
- **孤儿 50 条**：见 JSON `named_anomalies.unused_transition_ids`（121069, 121074, 121077, 121080–121084, 121087–121091, 121094–121098, 121289–121303, 121314–121330）。它们的根条件类 32 Compare/14 And/3 Wait/1 Phase；其中 **19 条共享 #120334**，4 条共享 #120551，3 条共享 #121286，3 条共享 #121309。

### 2.6 选择入口：TIASkirmishList（不是本类，但决定哪些策略上场）

`TIASkirmishList #119925` 是主要选择入口（另一个直接引用点是 `TIASkirmishDescriptor #119948.GeneralStrategy`）：

```text
TIASkirmishList #119925
  IAStrategyListForSoloCampaign: List[22]  = 119926,119927,119928,119929,119930,
       119931,...,119947（按顺序；前 5 个 × 3 组 + 6 个 AI Attack + 1 个 AI Defense Progressive = 22）
  IAStrategyConfiguration: Map[3]（外层 key 0/1/2；RTTI 外层 key 类型 TMapTypeForSkirmishList）
     0: {1: [119949×3, 119927×3, 119929], 2: [119930], 3: [119950], 4: [119951]}
     1: {1: [119952], 2: [119952], 3: [119952], 4: [119953]}
     2: {1: [119954], 2: [119954], 3: [119954], 4: [119955]}
     （内层 key 1–4；RTTI 内层 key 类型 ModernWarfareEndGameVictoryCondition；共 18 条引用）
  IATestAntiRegressionDescriptor → TIASkirmishDescriptor #119948.GeneralStrategy → #120254
```

- **30 个不同策略**被 `TIASkirmishList` / `TIASkirmishDescriptor` 直接引用（22 solo + 7 个配置新增 + #120254）；**11 个策略 0 入边**：121036, 121053, 121068, 121070, 121101, 121121, 121130, 121143, 121155, 121169, 121185（其中含 `AI Defense`×2、`Neutral AI`、`Turtle AI`、`AI Tuto 1–3` 和 3 个未解析名）。
- **未解析的 StrategyName hash**（4,230 个 .dic 全扫无条目）：`58918822541199` → 119951、121068；`776944135737` → 120254；`7948190870992734` → 121070；`511567429` → 121169；`511567430` → 121185。
- **EXE 的佐证**：0x15f5c20 区有法文调试串「… ne correspond a aucune strategie connue.」「Rappel : Il faut passer le nom d'un OBJET NDF de type TIAGeneralStrategy (PAS le StrategyName).」「Rappel#2 : L'objet NDF correspondant doit etre EXPORT pour qu'on puisse y acceder.」「Exemple : export Strategie_IA_Attaque is TIAGeneralStrategy(...)」；另有「L'indice de strategie IA Strat demande n'est pas valide.」「L'IA lancee sera la premiere de la liste, si celle-ci n'est pas vide.」。这支持「脚本按导出对象名或列表索引选策略」；`IAStrategyOverrideByMap` 也是 EXE 里注册的属性名，但 NDF 类表没有它（本库不出现）。

## 3. 每个声明属性（key_fields 摘要）

### 3.1 `Origine` — 源生成器（ObjectReference → TSequenceGeneratorDescriptor_Wargame）

- **含义**：法语 origine = 来源；一条边从哪个生成器出发。按字段名与图结构是 AI 当前（或期望当前）的 TSequenceGeneratorDescriptor_Wargame。
- **典型**：260/260 有值、全部该类；136 个不同源；最多出边 #120546 9 条、#120543 8、#120549 7、#121281 6、#120557/#120560 5。#119957.Origine=#119956（AI Attack 初始，GeneratorList = Capture,Attack×4,Deploy,Supply）。
- **怎么改**：只能是 TSequenceGeneratorDescriptor_Wargame；不能填宏动作/策略/单位。先克隆再改；注意源生成器也常被多个策略/多条边共享；15 条列表边的 Origine 从 FirstGenerator 不可达，另有 #121070 的整个列表不匹配；不要假定「写上去就会被触发」。

### 3.2 `Condition` — 条件树（ObjectReference → TSequenceCondition_*）

- **含义**：布尔条件树的根；叶子是 Compare / Phase / Wait / CmdInDeck，内部节点是 And/Or/Not。Compare 的 `Value1/Value2` 是 `TSequenceConditionValues` 枚举下标（List<Int32>，长度 1），`Operator` 是 `TOperatorType` 1–5，`Multiplicator` 与可选的 `AddToValue1/2` 是 Float32。
- **典型**：260/260 有值；152 个不同根对象（195 个条件对象里 185 个被树引用、10 个无入边；33 个只作内部节点）。最热 #120334（60 条/12 策略）；#120551 ×6、#120512 ×4、#120544/#120545/#120552/#120558/#120559/121286/121309 ×3。根类 159 Compare/49 And/40 Phase/9 Wait/2 Or/1 Not。叶子出现 346：Compare 248、Wait 54、Phase 40、CmdInDeck 4。
- **怎么改**：共享极高，改之前必须克隆整棵 Condition 树（含 And/Or/Not 的 children；Condition 对象可被多条边共享）。不能把 `Value1/Value2` 当自由数值；`Value2` 可缺省（18 个对象）、`AddTo*` 可选；原版没有 0 值/空列表样本。`Operator` 数值含义未公开；`PhaseType` 全 2；`Wait.Time` 1–360 但单位未测。

### 3.3 `Destination` — 目标生成器（ObjectReference → TSequenceGeneratorDescriptor_Wargame）

- **含义**：Condition 成立时要切到的生成器（推断），决定后续 GeneratorList。
- **典型**：260/260 有值、全部该类；103 个不同目标；#120335 52 条（11 策略）、#120543 9、#120546 8、#121281 6、#120325/#120373/#120413/#120457/#120528/#120548 各 5。样本 #119957.Destination=#120317（Capture,Attack,AirStrike,Supply）；#120011/#120012/#120013/#120014→#120335。
- **怎么改**：同 Origine。可保留自环（26 条，20 在用）与重复边（12 对）；不要随意删。换 #120335 这类共享生成器的动作清单前要连 generator 与其 GeneratorList 的 TMacroActionDescriptor_* 一起克隆（宏动作对象也可共享，单对象最多 108 次）。

## 4. 典型样本（全值）

### 4.1 AI Attack #119926（2 条 transition：最短全链）

| 项 | 值 |
|---|---|
| TIAGeneralStrategy | #119926，StrategyName hash 788632811471 → us `AI Attack`，FirstGenerator #119956，TransitionList [119957, 119958] |
| FirstGenerator | #119956；GeneratorList = [120312 Capture, 120313 Attack, 120313 Attack, 120313 Attack, 120313 Attack, 120314 Deploy, 120315 Supply]（7 项） |
| Transition #119957 | Origine #119956；Condition #120316 → `TSequenceCondition_Phase {PhaseType=2}`；Destination #120317 |
| → #120317 | GeneratorList = [120569 Capture, 120570 Attack, 120346 AirStrike, 120571 Supply]（4 项；无 FL） |
| Transition #119958 | Origine #120317；Condition #120318 → `TSequenceCondition_Wait {Time=240}`；Destination #120319 |
| → #120319 | GeneratorList = [Capture, Attack, Supply, AirStrike, Capture]（5 项） |

两条边都被 `#119926` 与 `#121070` 共享（`#121070` 的 FirstGenerator=#121071，列表逐字相同）。#119957 是「首条 Phase(2) 从 FirstGenerator 出发」的典型；#119958 是 Wait 边。

### 4.2 AI Defense Progressive #119932（13 条，展示比较门/回退）

FirstGenerator #120001：GeneratorList = [120320 Capture, 120321 Capture, 120321 Capture, 120322 Deploy, 120323 Defense, 120315 Supply, 120315 Supply]（7 项）。13 条边如下（条件用 §2.3 的缩写：`CMP(v1,v2,op,mul[,add1][,add2])`）：

| transition | Origine → Destination | Condition |
|---|---|---|
| 120002 | 120001 → 120373 | `Phase(2)` |
| 120003 | 120373 → 120375 | `CMP(v1=[5], v2=[6], op=2, mul=0.8)` |
| 120004 | 120373 → 120377 | `CMP(v1=[5], v2=[6], op=3, mul=1.2)` |
| 120005 | 120377 → 120373 | `CMP(v1=[5], v2=[6], op=2, mul=1.1)` |
| 120006 | 120375 → 120373 | `CMP(v1=[5], v2=[6], op=3, mul=1.0)` |
| 120007 | 120373 → 120333 | `(And CMP(v1=[9], v2=None, op=3, mul=1.0, add2=2.0) Wait(180))` |
| 120008 | 120381 → 120381 | `(And CMP(v1=[9], v2=None, op=3, mul=1.0, add2=2.0) Wait(180))` |
| 120009 | 120381 → 120373 | `CMP(v1=[5], v2=[6], op=3, mul=1.2)` |
| 120010 | 120381 → 120373 | `CMP(v1=[5], v2=[6], op=2, mul=0.8)` |
| 120011 | 120373 → 120335 | `CMP(v1=[6], v2=[8], op=3, mul=1.0, add1=400.0)` |
| 120012 | 120381 → 120335 | `CMP(v1=[6], v2=[8], op=3, mul=1.0, add1=400.0)` |
| 120013 | 120377 → 120335 | `CMP(v1=[6], v2=[8], op=3, mul=1.0, add1=400.0)` |
| 120014 | 120375 → 120335 | `CMP(v1=[6], v2=[8], op=3, mul=1.0, add1=400.0)` |

读法：#120002 是 Phase(2) 初始门；#120003/#120004 是 5 vs 6 的相反比较（mul 0.8 / 1.2）；#120005/#120006 是回到基线；#120007/#120008 是 `And(Compare 9 + Wait 180)`；#120011–#120014 是 4 条相同的 `CMP(6,8,op3,add1=400)` 回退到 #120335（#120335 同时被 11 个策略共享，见 §4.3）。#120008 是自环（120381→120381）。

### 4.3 共享回退：#120334 + #120335

- `#120334` = `TSequenceCondition_Compare {Value1=[6], Value2=[8], Operator=3, Multiplicator=1.0, AddToValue1=400.0}`
- 被 **60 条 transition** 引用（60 个不同 Origine；41 在用 / 19 孤儿），跨 **12 个策略**：119927, 119930, 119931, 119932, 119935, 119936, 119937, 119940, 119942, 119949, 119952, 121036。
- 这 60 条边的 Destination 分布：**#120335 52 条、#120548 4 条、#120561 4 条**。#120335 的 GeneratorList = `Defense, Capture, Supply, Defense, AirStrike, AirStrike, Wait, AirStrike`（8 项；被 11 个策略引用为节点）。#120548/#120561 = `Capture, Defense, AirStrike, Defense`（4 项）。
- **影响半径**：改 #120334 的一个枚举/加值，12 个策略的『回退防守』判断一起变；改 #120335 的 GeneratorList 同样影响 11 个策略。这就是为什么必须深克隆 Condition 树与 Generator，不能原地改。

### 4.4 特殊树样本：#119950（Or/Not；首条不是 Phase(2)）与 #119951（Op 4/5、CmdInDeck）

- **#119950「AI Defense Progressive」**：FirstGenerator #120264，TransitionList = [120265,…,120274]（10 条）。#120265 的 Origine=#120264，Condition 是 `And(Wait(1), CMP(v1=[2], v2=None, op=4, mul=1.0, add2=200.0))`（不是 Phase(2)）；随后 #120266 是 #120513→#120513 的同条件自环；#120267 才是 #120264 的 Phase(2)。#120269/#120270 的根是唯一 Or #120516；#120271/#120273 用 `And(Not(Or(...)), CMP(9,None,op1))`；#120272 是纯 `Not(Or(...))`；#120274 是 #120515 的 `And(Wait(1), CMP(2,op4,add2=200))` 自环。
- **#119951**（StrategyName hash 58918822541199 未解析；被 IAStrategyConfiguration[0][4] 引用）：FirstGenerator #120275，14 条边。它包含 Operator 4/5 的 5 vs 6 比较（#120278/#120280/#120286–#120289）、大量 #1202xx 的 AddToValue2 与 Wait，以及 4 个 `CmdInDeck` 叶（#120281/#120282/#120285 + #119946/#119947 的 #120106）；有 3 条自环（#120283/#120284/#120285）。

### 4.5 零 transition 的测试策略：#120254

`TIASkirmishList.IATestAntiRegressionDescriptor → TIASkirmishDescriptor #119948.GeneralStrategy → TIAGeneralStrategy #120254`：StrategyName hash 776944135737（未解析），FirstGenerator #120500，**没有 TransitionList 属性**（不是空列表），GeneratorList = 14×`TMacroActionDescriptor_Test`。它是 anti-regression 测试策略，不是普通 AI；不要拿它推断 Phase(2) 规律，也不要给它补边。

## 5. 共享与影响半径（改之前先看）

| 共享对象 | 数量/影响 |
|---|---|
| Transition 被 2 个策略的 TransitionList 共用 | 11 条（表见 §2.2）：119957/119958→119926+121070；120105/106/107→119946+119947；120291→119952+119953；120306–120310→119954+119955 |
| 相同 TransitionList 的两个策略 | 119926 与 121070 完全同表 [119957,119958] |
| 条件 #120334 | 60 条 transition / 12 个策略 / 3 个不同 Destination（§4.3） |
| 其它共享条件 | #120551 ×6（1 策略）、#120512 ×4（1）、#120544/#120545/#120552/#120558/#120559 ×3、#121286/#121309 ×3（0 在用）、#120324 Phase(2) ×2、#120326 ×2 |
| 生成器 #120335 | 11 个策略；52 条 Destination |
| 生成器 #120333 | 3 个策略（119927,119932,119937） |
| 生成器 ×2 | 119956, 120317, 120319, 120348, 120492, 120495, 120546, 120290, 120543, 120560, 120305, 120557 |
| FirstGenerator 共用 | 120290→119952/119953；120305→119954/119955 |
| GeneratorList 宏动作对象 | 163/193 个被引用；共 1,054 项；单对象最多 108 次引用 |
| 条件共享（同对象多边） | 见 §2.3 的 Compare、top_shared_root_conditions |

**默认动作**：不要原地改 `#120334`、`#120335`、`#120324`、`#120551`，也不要改只被两个策略重复使用的 transition；先克隆 `TIAGeneralStrategy` → `TIAGeneralStrategyTransition` →（若需要）整棵 Condition 树 / Generator（含 GeneratorList 的宏动作对象）。

## 6. 怎么改（操作手册）

1. **定位**：表编辑器 → `TIAGeneralStrategy`（41 个，id/名见附录 A）→ 它的 `TransitionList`。不要从 `/unit` 找；T-34 链 0 命中。
2. **定策略**：选一个模板：`#119926` AI Attack（2 条，最短：Phase(2)→Wait(240)）；`#119932` AI Defense Progressive（13 条，5/6 比较 + 回退）；`#119951`（Or/Not/CmdInDeck + Op 4/5）；`#120254`（0 条 Test，仅测试）。
3. **克隆顺序**：`TIAGeneralStrategy`（主体）→ 要改的 `TIAGeneralStrategyTransition` → `Condition` 根及整棵子树（用新 id）→ 如需改生成器，再克隆 `TSequenceGeneratorDescriptor_Wargame` 及其 GeneratorList 里要动的 `TMacroActionDescriptor_*`。把克隆 strategy 的 `TransitionList[i]` 改为新 transition id；原共享对象不动。
4. **字段约束**：`Origine`、`Destination` 只能是 `TSequenceGeneratorDescriptor_Wargame`；`Condition` 只能是 6 个 `TSequenceCondition_*` 之一（根类也不能是别的）。三条都是必填（原版 260/260 全填）。对象引用在二进制里是 8 字节 id；没有 `TransitionList` 的 strategy 要新增该属性，必须保持 `List<ObjectReference>` 形状。
5. **保持图/顺序规律**：初始边用 `FirstGenerator` 的 Phase(2)（38/40 的策略如此）；把新边放在应评估的位置。不要排序、去重、删自环。若只是把 `FirstGenerator` 换新值，请检查列表里仍存在从它的 Phase(2) 边（#121070 反例）。
6. **选入口**：`StrategyName` 是本地化 hash，不决定选择。要让新的策略真正上场，改 `TIASkirmishList #119925` 的 `IAStrategyListForSoloCampaign` 对应槽或 `IAStrategyConfiguration` 对应 [mapType][innerKey] 列表；EXE 调试串说 solo campaign 脚本按导出 `TIAGeneralStrategy` 对象名/索引选。修改这三个入口同样要克隆 `TIASkirmishList`/列表（它们是单例对象）。
7. **验证**：先做静态校验（所有引用类型正确；strategy 的 TransitionList 含新边；没有把共享 object 改坏），再按 §7 做 AI 对 AI 对照。没有游戏内实测前，别宣称某种 Condition 数值有特定行为。

## 7. 实验规格（全部 `not_run`；由 lead 统一测试通道执行）

### IAGST-T1 `IAGST-T1-initial-phase-transition` — `not_run`

首条 Phase(2) 是否被求值：用 solo campaign / 使用 IAStrategyListForSoloCampaign 的入口把 AI Attack #119926 的克隆放入策略槽（若入口不方便，用相同结构的 119949 及 IAStrategyConfiguration 路线）。A=原版；B=克隆但把首条 #119957.Condition 从 #120316(Phase(2)) 改成 Wait(1) 的克隆（Origine #119956、Destination #120317 不变）；C=改成 PhaseType=1。同地图、同难度、同种子 AI 对 AI 每档≥3 局；记录 #119956 的 GeneratorList（Capture,Attack×4,Deploy,Supply）何时被 #120317（Capture,Attack,AirStrike,Supply）替换、AirStrike/Attack 的出现时点。判读：B 开局即切到 #120317、C 不切/延后 → PhaseType 被消费、首条是初始转移；都无差异 → 条件/入口未生效或 Phase 语义不是此解释。

**结果**：not_run（未启动游戏；按 DEEP_PLAN §2 由 lead 的统一测试通道执行）。

### IAGST-T2 `IAGST-T2-origine-gating` — `not_run`

Origine 是硬门控还是元数据：克隆 #119926（AI Attack）；A=原版；B=把 #119957.Origine 由 #119956 改为链末 #120319；C=改为 #120317；D=删掉 #119957 只留 #119958（其 Origine=#120317 仍在）。另把 #121070 的 FirstGenerator #121071 改回 #119956 或把其首条 Origine 改为 #121071。记录 Phase(2) 后是否仍由 #119956 切到 #120317。判读：B/C 仍按条件切换 → Origine 不参与（121070 与 15 条不可达边是旧数据）；不切换 → 源状态是硬门控（这些是不可达死分支）。

**结果**：not_run（未启动游戏）。

### IAGST-T3 `IAGST-T3-transitionlist-order` — `not_run`

TransitionList 顺序是否优先级：克隆 AI Defense Progressive #119932。状态 #120373 有 #120003（Compare v1=[5] v2=[6] op2 mul0.8→#120375；#120375 含 FrontLineType=1 ratio0.6、Attack 和 AirStrike）与 #120004（op3 mul1.2→#120377；防御型）；原列表 #120003 在 #120004 前。A=原版；B=在克隆表里交换两条；C=把 #120003 mul 改 1.0，#120004 mul 改 0.5 使两者可能同时为真。照 #120375/#120377 的 GeneratorList 差异（前者 3×Attack、FL；后者无 FL 且多 Defense）判断进入哪个状态。判读：B 切到另一状态或 C 下先出现的那条生效 → 顺序即优先级；无变化 → 条件并非同时为真或另有评估规则。

**结果**：not_run（未启动游戏）。

### IAGST-T4 `IAGST-T4-compare-operator-enum` — `not_run`

Operator/Value 枚举语义：克隆 #119932 的 #120003（5/6，op2，mul0.8，原为 120373→120375 攻势变体）。B=op3；C=op4；D=op5；E=op1（其余字段不动）；F=mul 由0.8改1.25/2.0做剂量反应。另把 #120011（6/8 op3 AddToValue1=400→#120335 防守回退）的 op3 改 op2/op4 验证。AI 对 AI 记录 120373→120375 是否发生、何时发生及进入 #120335 的次数。判读：若 op2 在强势时切攻势、op3 在弱势时切防御 → 2=>、3=<（且 mul 乘在 Value1）；op4/5/1 分别给出 ≥/≤/= 的候选映射；全无变化 → 枚举不能按数字直觉解释。

**结果**：not_run（未启动游戏）。

### IAGST-T5 `IAGST-T5-wait-time-unit` — `not_run`

Wait.Time 的单位/起点：克隆 #119926；#120317→#120319 的 #120318 Wait(240) 分别改成 240、60、1、3600。记录从 #120317 开始（首条 Phase(2) 触发后）到切换到 #120319 的墙钟时间/游戏秒数。判读：60 约为 240 的 1/4、1 秒即切 → 秒；1 帧/数帧 → 帧；3600 可能永不触发 → 上限或量纲。

**结果**：not_run（未启动游戏）。

### IAGST-T6 `IAGST-T6-shared-condition-120334` — `not_run`

共享条件 120334 的实际影响面与三目标分支：克隆 #119932，把其树里的 #120334 引用替换成克隆件（原字段相同）；A=原版；B=只换该策略的引用；C=在独立 mod 直接改原件 #120334 的一个字段（如 Operator 3→2 或 AddToValue1 400→0），再跑一个使用它的另一策略（如 #119949）。记录切换至 #120335/#120548/#120561 的频率。判读：B 只影响该策略、C 影响 12 个策略 → 共享半径确认；三目标的分布（52/4/4）可用来判断目标分支是否还取决于别的状态。

**结果**：not_run（未启动游戏）。

### IAGST-T7 `IAGST-T7-orphans-and-empty-strategy` — `not_run`

孤儿边与 0 条策略：#119929（AI Rush）有 2 条不可达边 #119981/#119982；50 条孤儿中 #121082（Origine=120349, Condition=120334, Destination=120335）与它们相接。A=原版 #119929；B=克隆并追加 #121082 到 TransitionList；C=克隆 #121070（列表同 #119926、FirstGenerator #121071）并观察是否永不切 Phase(2)；D=把 #121070 FirstGenerator 改回 #119956。另观察 #120254（TIASkirmishDescriptor 的 anti-regression 测试策略，0 transition、FirstGenerator #120500=14×Test）是否只做 Test 动作。判读：B 增加一条可达分支 → TransitionList 是唯一生效入口；C/D 的差异 → FirstGenerator 的权威。

**结果**：not_run（未启动游戏）。

### IAGST-T8 `IAGST-T8-cmdindeck` — `not_run`

CmdInDeck 语义：#120665 无任何字段，4 个叶出现位于 #119946/#119947（经 #120106，Wait(30)+CMP v1=2 op4 + CMP v1=10 op4）与 #119951（#120281/#120282/#120285，CMP v1=2 op4 + CMP v1=10 op4 + CmdInDeck）。用可编辑 deck 分别加入/去掉命令卡（按名字猜是「某命令/卡在牌组里」）；A=原版 119951；B=把 CmdInDeck 换成已有 Compare(恒真/恒假)；C=只改 #120106 的字段。记录 #120281/#120282 分支是否触发。判读：卡在/不在 deck 改变触发 → 它检查 command/card 是否在 deck；否则可能是遗留占位或需要别的运行期上下文。

**结果**：not_run（未启动游戏）。

## 8. 未解 / 待验证（open_questions）

- TSequenceConditionValues 的枚举成员名与 1..16 每个数字的含义：数据里只出现 Value1 {1,2,5,6,9,10,13,14,15}、Value2 {3,5,6,8,13,14,16}，EXE/RTTI 只有 evector<...TSequenceConditionValues::Type>，找不到成员名（搜过 ASCII/RTTI/社区）。本档对「5/6 像双方战力、2 像时间」等只作倾向性推测，不写官方名。
- TOperatorType 的 1–5 对应关系：数据分布 2:45、3:47、4:8、1:2、5:1；数据形态（如 5 vs 6：op2 mul0.8 去攻势、op3 mul1.2 去防御）与 2=>、3=< 一致，但 4/5/1 没有证据。Multiplicator 是乘在 Value1 还是 Value2、AddToValue 是加在比较前还是乘后、缺省 Value2 是否等于 0，全部未知。
- Origine 的运行时地位：若它是「当前 generator 必须等于 Origine」的硬门控，则 15 条列表内边（6 个策略）和 #121070 的整个列表（FirstGenerator #121071 不是任何边的 Origine）都是死数据；若它不是门控（只作展示/编辑用），则这些边可能仍会按 Condition 触发。TIAStratEngine_Strategic 实际怎样读 Origine 未验证。
- TransitionList 是否按顺序取第一条满足条件的边、还是每条满足条件的边都会依次应用；没有 priority 字段。119932 的 120003/120004 看起来初值与条件可同时成立；原版把 #120003 放前面是否就是「优先攻势」未测。
- 自环的语义：26 条自环（20 条在列表，6 条孤儿），如 #120543→#120543（3 条重复）、#120546→#120546（3 条）在 119952/119953/119954/119955 中；是「重置 GeneratorList 指针」、「保持状态重新计等待」还是「重掷一次」未知。
- Wait.Time 的单位：1–360 的 9 个数值（对象级 16 个对象，240 最多）；看起来像秒，但没实测；1 是 1 秒还是 1 帧、是否受游戏速度/是否从 generator 进入时计时未知。
- PhaseType=2 的语义：38 个对象全为 2；但数据里 TWargameStrategicGamePhaseDescriptor 的 GamePhaseType 只有 3/4/5（#18629→#18630→#18631），两者不是同一个枚举。Phase 可能来自另一个 IAStrat 枚举；2 到底代表哪个阶段未知。
- 50 条 0 入边 transition 是否真的永不生效（引擎是否还会按类全集遍历）、它们在 #121289–121330 等号段的出现是不是未打包进策略列表的遗留/未来内容；19 条共享 #120334 的孤儿与 120335 的关系是什么。
- 11 个不被 TIASkirmishList/TIASkirmishDescriptor 引用的策略（含 AI Defense、Neutral AI、Turtle AI、AI Tuto 1–3 和 3 个未解析名）从哪里进入：EXE 调试串暗示按 export 的 TIAGeneralStrategy 对象名或 solo campaign 索引；哪些脚本/模式用到这几个，未知。
- 6 个策略的 StrategyName 本地化 hash（58918822541199×2、776944135737、7948190870992734、511567429、511567430 各1）在 us/fr 等 4,230 个 .dic 里全无条目；是后来新增/测试名、被移除还是另有动态文本？只能按 id 引用。
- TSequenceCondition_CmdInDeck（#120665，0 个属性）的真语义与求值上下文：是「某 command 卡在 deck」还是「牌堆里有命令」？它只在 4 个叶出现，2 个策略。
- TSequenceGeneratorDescriptor_Wargame.FrontLineType=1 与 ForcedFrontlineRatio（0.3–1.0）的语义：47 个生成器带值（41 个在策略图）；它们是不是「强制战线位置/比例」，以及 1 代表什么，没有文档；也是 Destination 的重要属性，但属于生成器类而非本类。
- GeneratorList 里的 TMacroActionDescriptor_* 只看到顺序和重复（如 Attack×4），不知道 repeats 是权重、次数还是循环序列；因此 transition 切到某 generator 后的具体效果只能通过宏动作清单间接推。
- 同名的多个策略（如 10×AI Attack、9×AI Defense Progressive）为何有不同图/长度：是不同地图/年代/难度变体，还是旧副本？IAStrategyListForSoloCampaign 的索引以及 IAStrategyConfiguration 的外层 TMapTypeForSkirmishList/内层 ModernWarfareEndGameVictoryCondition 数字→名称未知。
- 原版数据把同一个 condition #120334 指向三个不同 Destination（120335 52 条、120548 4、120561 4）且 19 条孤儿用同一 condition——是刻意做可复用回退条件，还是复制粘贴遗留？需在运行时观察 3 个目标分支的各自触发条件是否完全相同。

## 9. 证据与来源

### 9.1 关键证据

- 数据基准：data/ndf/everything.ndfbin（1,578,004 B，SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8）；core/ndf.py 载入 126,019 对象 / 375 类 / 1,996 属性；本档全部数字为 2026-12-21 只读重算（%TEMP%\iagst_analyze.py、%TEMP%\iagst_stats.json）。
- schema_reference.json:27394–27443 › TIAGeneralStrategyTransition：objects=260；3 条 props（Condition、Destination、Origine）全部 ObjectReference、used=260、fill=1.0；与本次重算完全一致。
- 类表位置：class index 331；声明属性 id 1824 Origine / 1825 Condition / 1826 Destination；260 个实例 id 119957–121330；三属性各 260 次且类型全为 0xBBBBBBBB（ObjectReference）；无第 4 属性、无 ClassNameForDebug/_ShortDatabaseName；260/260 为 TOPO 顶层对象。
- transition 入边：全库 ObjectReference 递归扫描只有 TIAGeneralStrategy.TransitionList 一个来源——221 个槽位（40 个策略有列表、1 个无），去重后 210 条（199 条×1 + 11 条×2）；50 条 0 入边。其它类/其它路径 0 条。
- Condition 根类（260 条）：Compare 159、And 49、Phase 40、Wait 9、Or 2、Not 1；152 个不同根对象。全部 195 个 TSequenceCondition_* 对象中 185 个被任何 transition 树引用、10 个无入边（121037,121038,121057,121061,121062,121063,121064,121188,121189,121255）、33 个只作内部节点；152 个不同叶对象。
- 叶出现（260 条，按共享对象出现次数）：346 = Compare 248 + Wait 54 + Phase 40 + CmdInDeck 4；在用 210 条：271 = Compare 191 + Wait 37 + Phase 39 + CmdInDeck 4；孤儿 50 条：75 = Compare 57 + Wait 17 + Phase 1。
- 条件共享：120334 = Compare {Value1=[6], Value2=[8], Operator=3, Multiplicator=1.0, AddToValue1=400.0} 被 60 条 transition 引用（41 条在用 / 19 条孤儿；60 个不同 Origine），跨 12 个策略（119927,119930,119931,119932,119935,119936,119937,119940,119942,119949,119952,121036）；目标分布 120335×52、120548×4、120561×4。其次 120551×6、120512×4、120544/120545/120552/120558/120559/121286/121309 各×3。
- Compare 全量（103 对象）：Operator 1:2, 2:45, 3:47, 4:8, 5:1；Multiplicator 1.0:38, 1.2:21, 0.8:13, 1.1:10, 2.0:6, 1.6:6, 0.5:3, 0.9:3, 1.5:2, 2.2:1；Value1={5:71,2:10,1:8,9:7,6:3,13:1,10:1,14:1,15:1}；Value2={6:71,3:8,5:2,8:1,14:1,13:1,16:1} + 缺省 18；AddToValue1 仅 1 个 400.0；AddToValue2 16 个（2.0×6,280×2,150/200/300/350/500/600/700/900 各1）；Value1/Value2 都是长度 1 的 List<Int32> 枚举值（RTTI：evector<TSequenceConditionValues::Type>）。
- Phase：38 个对象全部 PhaseType=2（40 次叶出现，39 条在用）；Wait：16 个对象、Time 值 240×5, 180×2, 60×2, 1×2, 100/90/30/360/120 各1；全树 Wait 叶值 240×5,180×18,60×18,1×6,360×3,30×2,100×1,90×1。
- 结构规律：40 个有 TransitionList 的策略中 38 个首条 = FirstGenerator 的 Phase(2) 转移；例外 #119950（FirstGenerator #120264 两条出边：首条 #120265=And(Wait(1), CMP v1=[2] op=4 add2=200.0)，#120267=Phase(2)）与 #121070（列表同 #119926，但 FirstGenerator=#121071，首条 Origine=#119956）。#120254 无 TransitionList（0 条）。
- 可达性异常：15 条已在 TransitionList 的边其 Origine 不在 FirstGenerator 可达集（若按源状态门控）：119929 2 条、119932 4 条、119937 4 条、119952 2 条、119954 1 条、121070 2 条；6 个策略。
- 41 个 TIAGeneralStrategy：TransitionList 长度直方图 {"2": 5, "13": 4, "5": 6, "3": 5, "8": 7, "4": 3, "10": 2, "14": 1, "6": 1, "0": 1, "1": 6}；槽位总数 221；自环与重复边：全库 260 条中 26 条自环（20 条在列表里、6 条孤儿）、12 对 (Origine,Destination) 重复（额外 15 条边）、245 个不同 (O,D) 对。
- 策略名称：us 字典解析 35/41；16 个名字（10 AI Attack、9 AI Defense Progressive、3 AI Defense Ultime、3 AI Rush、3 AI alamo、2 AI Defense、Neutral AI/Turtle AI/AI Tuto 1–3 各1、6 个未解析 hash）；未解析 hash：58918822541199（119951、121068）、776944135737（120254）、7948190870992734（121070）、511567429（121169）、511567430（121185）。
- 选择入口：TIASkirmishList #119925.IAStrategyListForSoloCampaign=List[22]（119926–119947 按序）；IAStrategyConfiguration=Map[3]{0,1,2} × 内层 key 1–4，共 18 条策略引用（0/1: [119949×3,119927×3,119929]，0/2:[119930]，0/3:[119950]，0/4:[119951]；1/1–3:[119952]，1/4:[119953]；2/1–3:[119954]，2/4:[119955]）；IATestAntiRegressionDescriptor→TIASkirmishDescriptor #119948.GeneralStrategy→#120254（0 transition、FirstGenerator #120500、14×Test）。共 30 个不同策略被 TIASkirmishList/TIASkirmishDescriptor 引用，11 个 0 入边（121036,121053,121068,121070,121101,121121,121130,121143,121155,121169,121185）。
- 生成器（Destination/Origine 的目标类，TSequenceGeneratorDescriptor_Wargame）：152 个；GeneratorList 共 1,054 项，长度 1–14（众数 8：31 个），类计数 Capture 266、AirStrike 246、Attack 160、Supply 132、Defense 125、Wait 70、Deploy 33、Test 14、Reco 8；85 种不同类序列；47 个有 FrontLineType=1 与 ForcedFrontlineRatio（0.3:5,0.6:28,0.8:5,0.85:2,0.9:1,1.0:6），其中 41 个在策略图中；152 个里 137 个出现在策略图，12 个只在孤儿边，3 个完全 0 入边（121109,121112,121113）。
- 生成器共享/入度：120335 被 11 个策略共享、作为 52 条 transition 的 Destination；120333 被 3 策略；另 12 个生成器各被 2 策略；120290 与 120305 各是 2 个策略的 FirstGenerator；最多出边 120546 9、120543 8、120549 7、121281 6、120557/120560 5。GeneratorList 的宏动作对象也大量共享（163/193 个被引用，单对象最多 108 次引用）。
- T-34 隔离：从 Unit_T34_85M #19914 沿 ObjectReference 递归 BFS 295 个对象，0 个 TSequence*/TIAGeneralStrategy*/TSequenceGenerator*；T-34 的 IAStratModule #21184→#34723 只是 TIAStratModuleDescriptor，与本类无引用边。
- RTTI（archive/shelved/reverse_engineering/re_rtti.txt）：L11932–11939 是 evector<TSequenceConditionValues::Type>、TOperatorType::Type、TFrontLineType::Type 的 traits；L11864–11869 TIAGeneralStrategy ref traits；L12053–12059 TSequenceCondition_CmdInDeck / TSequenceConditionDescriptor / Compare / Phase / TSequenceGeneratorDescriptor(_Wargame)；L12108–12132 是 TSequenceConditionValues 的属性 traits 与 TIAStratEngine_Strategic、TSequenceGeneratorDescriptor/TIAGeneralStrategyTransition/TIAGeneralStrategy 的引用 traits；L12140–12154 ConditionInstance_And/Not/Or/Wait。
- EXE 字符串（data/orig/WarGame3.exe.orig，30,103,040 B，SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE；与安装目录 exe 同 hash）：0x15f5894 TIAGeneralStrategyTransition；0x15f58b4 Origine；0x15f58bc TIAGeneralStrategy；0x15f58d0 StrategyName；0x15f58e0 FirstGenerator；0x15f58f0 TransitionList；0x15f4880/0x15f4920/0x15f621c TSequenceCondition_Compare/Phase/Wait 字段块；0x15f2ee0/0x15f2f20/0x15f2f38 IAStrategyListForSoloCampaign/IAStrategyConfiguration/IAStrategyOverrideByMap；0x15f5c20 起法国调试串说明按导出对象名（不是 StrategyName）查找 TIAGeneralStrategy、非法索引回退到列表第一个；0x1b6ae60 起 TSequenceConditionValues 的 RTTI。
- 社区/文档检索：WGRD-Mod-Toolkit 的 parameters/units.md、index.md 等 grep GeneralStrategy / TSequence / IAGeneralStrategy / Strategic 命中 0；rd_mod-src 的 *.md/*.wsd/*.py/*.json grep GeneralStrategy / TSequenceCondition 命中 0；旧 docs/modules/05-identity-logic.md:181–196 只讲 TIAStratModuleDescriptor，无本类；docs/modules/00-overview.md、UNIT_AUTHORING_GUIDE、NDF_DATA_GRAMMAR、UNIT_SCHEMA 只有 IAStrat 槽行/总数；2026-12-21 web_search 的 "TIAGeneralStrategy" / "TSequenceCondition_Compare" / "IAStrategyListForSoloCampaign" 无本类专页（只返回通用 AI 帖子）。
- 旧浅层审计：archive/shelved/docs/COMPONENT_AUDIT.md:179 与 bigmek_data/schema/component_audit.json:1366 等记录 260 实例 / 3 属性（Origine、Condition、Destination 全缺语义翻译）——与本次计数一致但无新语义。
- 独立复核脚本：%TEMP%\iagst_analyze.py（全量 ndf 读取、引用递归、条件树/生成器/策略统计）、%TEMP%\iagst_build_json.py（本档生成）、%TEMP%\iagst_build_md.py；数据文件只读 everything.ndfbin 与 WarGame3.exe.orig。

### 9.2 来源清单

- docs/modules/DEEP_PLAN.md §2（L29–L47，深度档案格式与验收）
- docs/modules/DEEP_QA.md L8–L10（必填键 / key_fields 必须覆盖全部声明属性）
- data/reports/schema_reference.json:27394–27443（TIAGeneralStrategyTransition：260 对象 / 3 属性 / 全 260 填充）；同文件 27199–27250（TIAGeneralStrategy）、27150–27198（TIASkirmishList）、27251–27342（TIASkirmishDescriptor）、27343–27393（TSequenceGeneratorDescriptor_Wargame）、28184–28274（TSequenceCondition_Compare）等
- data/ndf/everything.ndfbin（1,578,004 B，SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8，只读全量解析 core/ndf.py；126,019 对象/375 类/1,996 属性）
- docs/UNIT_SCHEMA.md:313（TIAGeneralStrategyTransition 260/3 行）、:348（TIAGeneralStrategy 41/3）
- docs/modules/00-overview.md:16（05 文档含 AI 战略）、:46（第 22 槽 IAStratController → TIAStratModuleDescriptor）
- docs/modules/05-identity-logic.md:181–196（旧浅层 TIAStratModuleDescriptor 节；明确无本类）；:246（TModuleSelector filter 链路；本类不经 selector）
- docs/UNIT_AUTHORING_GUIDE.md §1.3–1.4（L75–94，NDF 硬规则与标识）、§3.2（L201–236，T-34 25 条模块表）
- docs/NDF_DATA_GRAMMAR.md §1.2–1.4（L39–86，对象与类型/四条硬规则）
- archive/shelved/reverse_engineering/re_rtti.txt L11864–11869, L11932–11939, L12053–12059, L12108–12154（TIAStratEngine_Strategic、TSequenceConditionValues、TOperatorType、TFrontLineType、TSequenceGeneratorDescriptor_Wargame、TSequenceConditionInstance_*）
- data/orig/WarGame3.exe.orig（30,103,040 B，SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE）只读字符串：0x15f5894 起 TIAGeneralStrategyTransition 字段块；0x15f2ee0/0x15f2f20/0x15f2f38 策略列表/配置与 IAStrategyOverrideByMap；0x15f5c20 区法国调试串；0x1b6ae60 起 TSequenceConditionValues RTTI
- archive/shelved/docs/COMPONENT_AUDIT.md:179；archive/shelved/bigmek_data/schema/component_audit.json:1366；archive/shelved/bigmek_data/schema/class_schema_all.json（TIAGeneralStrategyTransition 260/3）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md、index.md、decks.md 等：grep GeneralStrategy / TSequence / IAGeneralStrategy 0 命中（社区手册无本类）
- archive/research/rd_mod-src/development/docs/*.md 与模型 .wsd：grep GeneralStrategy / TSequenceCondition / TSequenceGenerator 0 命中
- https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/（Modding AI and game speed，仅谈 unit IAStrat；无本类条目）
- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（只用 unit IAStrat 字段；无本类）
- 2026-12-21 web_search："TIAGeneralStrategy"、"TSequenceCondition_Compare"、"TSequenceGeneratorDescriptor_Wargame"、"IAStrategyListForSoloCampaign"、"Strategie_IA_Attaque"（无本类/本字段专页；grep.app 取回 429/超时）
- 本机只读重算：%TEMP%\iagst_analyze.py、%TEMP%\iagst_stats.json、%TEMP%\iagst_build_json.py；数据源仅 data/ndf/everything.ndfbin、data/orig/WarGame3.exe.orig、core/game_data.py 本地化字典及仓库内文档（未启动游戏）

### 9.3 方法/边界

- 本轮只读：`core/ndf.py` 全量解析 `everything.ndfbin`；`%TEMP%` 下 `iagst_analyze.py`（统计）、`iagst_build_json.py` / `iagst_build_md.py`（档案生成）；`game_data.py` + `schema_audit.read_dic` 只读本地化（us 字典 11,992 条；全部 4,230 个 .dic 查 5 个未解析 hash）；EXE 只做字节字符串扫描，没有运行游戏、没有反汇编执行。
- 全部计数可在 `data/modules/deep/TIAGeneralStrategyTransition.json` 的 `instances`（260 行）、`strategy_table`（41 行）、`condition_anatomy`、`generator_context`、`relations` 中复核。
- 未验证的是「引擎如何消费」：数据能证明**结构**（谁指向谁、什么类型、多少、如何共享），不能单独证明**运行时求值顺序/门控/枚举语义**；这些全部列进 open_questions 和 tests（全部 not_run）。

## 附录 A：41 个 TIAGeneralStrategy 全表

| id | StrategyName（us） | FirstGenerator | 边数 | 节点/可达 | TIAS 引用 | 备注 |
|---|---|---|---|---|---|---|
| 119926 | “AI Attack” | 119956 | 2 | 3/3 | 是 | 与 #121070 同 TransitionList |
| 119927 | “AI Defense Progressive” | 119959 | 13 | 6/6 | 是 | — |
| 119928 | “AI Defense Ultime” | 119973 | 5 | 4/4 | 是 | — |
| 119929 | “AI Rush” | 119979 | 3 | 2/5 | 是 | 不可达边 2 |
| 119930 | “AI alamo” | 119983 | 8 | 5/5 | 是 | — |
| 119931 | “AI Attack” | 119992 | 8 | 5/5 | 是 | — |
| 119932 | “AI Defense Progressive” | 120001 | 13 | 6/7 | 是 | 不可达边 4 |
| 119933 | “AI Defense Ultime” | 120015 | 5 | 4/4 | 是 | — |
| 119934 | “AI Rush” | 120021 | 3 | 4/4 | 是 | — |
| 119935 | “AI alamo” | 120025 | 8 | 5/5 | 是 | — |
| 119936 | “AI Attack” | 120034 | 8 | 5/5 | 是 | — |
| 119937 | “AI Defense Progressive” | 120043 | 13 | 6/7 | 是 | 不可达边 4 |
| 119938 | “AI Defense Ultime” | 120057 | 5 | 4/4 | 是 | — |
| 119939 | “AI Rush” | 120063 | 3 | 4/4 | 是 | — |
| 119940 | “AI alamo” | 120067 | 8 | 5/5 | 是 | — |
| 119941 | “AI Attack” | 120076 | 2 | 3/3 | 是 | — |
| 119942 | “AI Defense Progressive” | 120079 | 13 | 6/6 | 是 | — |
| 119943 | “AI Attack” | 120093 | 2 | 3/3 | 是 | — |
| 119944 | “AI Attack” | 120096 | 2 | 3/3 | 是 | — |
| 119945 | “AI Attack” | 120099 | 3 | 3/3 | 是 | — |
| 119946 | “AI Attack” | 120103 | 4 | 3/3 | 是 | — |
| 119947 | “AI Attack” | 120108 | 4 | 3/3 | 是 | — |
| 119949 | “AI Attack” | 120255 | 8 | 5/5 | 是 | — |
| 119950 | “AI Defense Progressive” | 120264 | 10 | 5/5 | 是 | 首条非 Phase(2)；FirstGenerator 2 条出边 |
| 119951 | ∅ hash 58918822541199 | 120275 | 14 | 5/5 | 是 | 含 Or/Not/CmdInDeck；名字 hash 未解析 |
| 119952 | “AI Defense Progressive” | 120290 | 10 | 4/6 | 是 | 不可达边 2 |
| 119953 | “AI Defense Progressive” | 120290 | 5 | 3/3 | 是 | — |
| 119954 | “AI Defense Progressive” | 120305 | 6 | 3/4 | 是 | 不可达边 1 |
| 119955 | “AI Defense Progressive” | 120305 | 5 | 3/3 | 是 | — |
| 120254 | ∅ hash 776944135737 | 120500 | 0 | 1/1 | 是 | 无 TransitionList（测试策略）；hash 未解析；0 条 = 测试 |
| 121036 | “AI Defense” | 121019 | 8 | 5/5 | 否 | TIAS 未引用 |
| 121053 | “Neutral AI” | 121039 | 5 | 4/4 | 否 | TIAS 未引用 |
| 121068 | ∅ hash 58918822541199 | 121054 | 3 | 3/3 | 否 | TIAS 未引用 |
| 121070 | ∅ hash 7948190870992734 | 121071 | 2 | 1/4 | 否 | TIAS 未引用；不可达边 2；FirstGenerator 不在其边上；同 #119926 表；FirstGenerator=#121071 |
| 121101 | “AI Defense” | 121102 | 1 | 2/2 | 否 | TIAS 未引用 |
| 121121 | “Turtle AI” | 121108 | 4 | 4/4 | 否 | TIAS 未引用；Turtle AI |
| 121130 | “AI Tuto 1” | 121126 | 1 | 2/2 | 否 | TIAS 未引用 |
| 121143 | “AI Tuto 2” | 121139 | 1 | 2/2 | 否 | TIAS 未引用 |
| 121155 | “AI Tuto 3” | 121151 | 1 | 2/2 | 否 | TIAS 未引用 |
| 121169 | ∅ hash 511567429 | 121165 | 1 | 2/2 | 否 | TIAS 未引用 |
| 121185 | ∅ hash 511567430 | 121181 | 1 | 2/2 | 否 | TIAS 未引用 |

> 说明：「节点/可达」= 列表边的端点并上 FirstGenerator 后的节点数 / 从 FirstGenerator 沿 Origine→Destination 可达的节点数；「TIAS 引用」= 是否出现在 `TIASkirmishList` 的 solo 列表/配置或 `TIASkirmishDescriptor.GeneralStrategy` 中。未解析 hash 见 §2.6。

## 附录 B：260 条 TIAGeneralStrategyTransition 全量索引

| id | Origine | Condition | Destination | Condition 根类 | TransitionList 归属策略 |
|---|---|---|---|---|---|
| 119957 | 119956 | 120316 | 120317 | Phase | 119926, 121070 |
| 119958 | 120317 | 120318 | 120319 | Wait | 119926, 121070 |
| 119960 | 119959 | 120324 | 120325 | Phase | 119927 |
| 119961 | 120325 | 120326 | 120327 | Compare | 119927 |
| 119962 | 120325 | 120328 | 120329 | Compare | 119927 |
| 119963 | 120329 | 120330 | 120325 | Compare | 119927 |
| 119964 | 120327 | 120331 | 120325 | Compare | 119927 |
| 119965 | 120325 | 120332 | 120333 | And | 119927 |
| 119966 | 120333 | 120332 | 120333 | And | 119927 |
| 119967 | 120333 | 120328 | 120325 | Compare | 119927 |
| 119968 | 120333 | 120326 | 120325 | Compare | 119927 |
| 119969 | 120325 | 120334 | 120335 | Compare | 119927 |
| 119970 | 120333 | 120334 | 120335 | Compare | 119927 |
| 119971 | 120329 | 120334 | 120335 | Compare | 119927 |
| 119972 | 120327 | 120334 | 120335 | Compare | 119927 |
| 119974 | 119973 | 120337 | 120338 | Phase | 119928 |
| 119975 | 120338 | 120339 | 120340 | Compare | 119928 |
| 119976 | 120338 | 120341 | 120342 | Compare | 119928 |
| 119977 | 120342 | 120343 | 120338 | Compare | 119928 |
| 119978 | 120340 | 120344 | 120338 | Compare | 119928 |
| 119980 | 119979 | 120347 | 120348 | Phase | 119929 |
| 119981 | 120349 | 120350 | 120351 | Compare | 119929 |
| 119982 | 120351 | 120352 | 120353 | Compare | 119929 |
| 119984 | 119983 | 120356 | 120357 | Phase | 119930 |
| 119985 | 120357 | 120358 | 120359 | Compare | 119930 |
| 119986 | 120357 | 120360 | 120361 | Compare | 119930 |
| 119987 | 120361 | 120362 | 120357 | Compare | 119930 |
| 119988 | 120359 | 120363 | 120357 | Compare | 119930 |
| 119989 | 120357 | 120334 | 120335 | Compare | 119930 |
| 119990 | 120361 | 120334 | 120335 | Compare | 119930 |
| 119991 | 120359 | 120334 | 120335 | Compare | 119930 |
| 119993 | 119992 | 120364 | 120365 | Phase | 119931 |
| 119994 | 120365 | 120366 | 120367 | Compare | 119931 |
| 119995 | 120365 | 120368 | 120369 | Compare | 119931 |
| 119996 | 120369 | 120370 | 120365 | Compare | 119931 |
| 119997 | 120367 | 120371 | 120365 | Compare | 119931 |
| 119998 | 120365 | 120334 | 120335 | Compare | 119931 |
| 119999 | 120369 | 120334 | 120335 | Compare | 119931 |
| 120000 | 120367 | 120334 | 120335 | Compare | 119931 |
| 120002 | 120001 | 120372 | 120373 | Phase | 119932 |
| 120003 | 120373 | 120374 | 120375 | Compare | 119932 |
| 120004 | 120373 | 120376 | 120377 | Compare | 119932 |
| 120005 | 120377 | 120378 | 120373 | Compare | 119932 |
| 120006 | 120375 | 120379 | 120373 | Compare | 119932 |
| 120007 | 120373 | 120380 | 120333 | And | 119932 |
| 120008 | 120381 | 120380 | 120381 | And | 119932 |
| 120009 | 120381 | 120376 | 120373 | Compare | 119932 |
| 120010 | 120381 | 120374 | 120373 | Compare | 119932 |
| 120011 | 120373 | 120334 | 120335 | Compare | 119932 |
| 120012 | 120381 | 120334 | 120335 | Compare | 119932 |
| 120013 | 120377 | 120334 | 120335 | Compare | 119932 |
| 120014 | 120375 | 120334 | 120335 | Compare | 119932 |
| 120016 | 120015 | 120382 | 120383 | Phase | 119933 |
| 120017 | 120383 | 120384 | 120385 | Compare | 119933 |
| 120018 | 120383 | 120386 | 120387 | Compare | 119933 |
| 120019 | 120387 | 120388 | 120383 | Compare | 119933 |
| 120020 | 120385 | 120389 | 120383 | Compare | 119933 |
| 120022 | 120021 | 120390 | 120391 | Phase | 119934 |
| 120023 | 120391 | 120392 | 120393 | Compare | 119934 |
| 120024 | 120393 | 120394 | 120395 | Compare | 119934 |
| 120026 | 120025 | 120396 | 120397 | Phase | 119935 |
| 120027 | 120397 | 120398 | 120399 | Compare | 119935 |
| 120028 | 120397 | 120400 | 120401 | Compare | 119935 |
| 120029 | 120401 | 120402 | 120397 | Compare | 119935 |
| 120030 | 120399 | 120403 | 120397 | Compare | 119935 |
| 120031 | 120397 | 120334 | 120335 | Compare | 119935 |
| 120032 | 120401 | 120334 | 120335 | Compare | 119935 |
| 120033 | 120399 | 120334 | 120335 | Compare | 119935 |
| 120035 | 120034 | 120404 | 120405 | Phase | 119936 |
| 120036 | 120405 | 120406 | 120407 | Compare | 119936 |
| 120037 | 120405 | 120408 | 120409 | Compare | 119936 |
| 120038 | 120409 | 120410 | 120405 | Compare | 119936 |
| 120039 | 120407 | 120411 | 120405 | Compare | 119936 |
| 120040 | 120405 | 120334 | 120335 | Compare | 119936 |
| 120041 | 120409 | 120334 | 120335 | Compare | 119936 |
| 120042 | 120407 | 120334 | 120335 | Compare | 119936 |
| 120044 | 120043 | 120412 | 120413 | Phase | 119937 |
| 120045 | 120413 | 120414 | 120415 | Compare | 119937 |
| 120046 | 120413 | 120416 | 120417 | Compare | 119937 |
| 120047 | 120417 | 120418 | 120413 | Compare | 119937 |
| 120048 | 120415 | 120419 | 120413 | Compare | 119937 |
| 120049 | 120413 | 120420 | 120333 | And | 119937 |
| 120050 | 120421 | 120420 | 120421 | And | 119937 |
| 120051 | 120421 | 120416 | 120413 | Compare | 119937 |
| 120052 | 120421 | 120414 | 120413 | Compare | 119937 |
| 120053 | 120413 | 120334 | 120335 | Compare | 119937 |
| 120054 | 120421 | 120334 | 120335 | Compare | 119937 |
| 120055 | 120417 | 120334 | 120335 | Compare | 119937 |
| 120056 | 120415 | 120334 | 120335 | Compare | 119937 |
| 120058 | 120057 | 120422 | 120423 | Phase | 119938 |
| 120059 | 120423 | 120424 | 120425 | Compare | 119938 |
| 120060 | 120423 | 120426 | 120427 | Compare | 119938 |
| 120061 | 120427 | 120428 | 120423 | Compare | 119938 |
| 120062 | 120425 | 120429 | 120423 | Compare | 119938 |
| 120064 | 120063 | 120430 | 120431 | Phase | 119939 |
| 120065 | 120431 | 120432 | 120433 | Compare | 119939 |
| 120066 | 120433 | 120434 | 120435 | Compare | 119939 |
| 120068 | 120067 | 120436 | 120437 | Phase | 119940 |
| 120069 | 120437 | 120438 | 120439 | Compare | 119940 |
| 120070 | 120437 | 120440 | 120441 | Compare | 119940 |
| 120071 | 120441 | 120442 | 120437 | Compare | 119940 |
| 120072 | 120439 | 120443 | 120437 | Compare | 119940 |
| 120073 | 120437 | 120334 | 120335 | Compare | 119940 |
| 120074 | 120441 | 120334 | 120335 | Compare | 119940 |
| 120075 | 120439 | 120334 | 120335 | Compare | 119940 |
| 120077 | 120076 | 120447 | 120448 | Phase | 119941 |
| 120078 | 120448 | 120449 | 120450 | Wait | 119941 |
| 120080 | 120079 | 120456 | 120457 | Phase | 119942 |
| 120081 | 120457 | 120458 | 120459 | Compare | 119942 |
| 120082 | 120457 | 120460 | 120461 | Compare | 119942 |
| 120083 | 120461 | 120462 | 120457 | Compare | 119942 |
| 120084 | 120459 | 120463 | 120457 | Compare | 119942 |
| 120085 | 120457 | 120464 | 120465 | And | 119942 |
| 120086 | 120465 | 120464 | 120465 | And | 119942 |
| 120087 | 120465 | 120460 | 120457 | Compare | 119942 |
| 120088 | 120465 | 120458 | 120457 | Compare | 119942 |
| 120089 | 120457 | 120334 | 120335 | Compare | 119942 |
| 120090 | 120465 | 120334 | 120335 | Compare | 119942 |
| 120091 | 120461 | 120334 | 120335 | Compare | 119942 |
| 120092 | 120459 | 120334 | 120335 | Compare | 119942 |
| 120094 | 120093 | 120469 | 120470 | Phase | 119943 |
| 120095 | 120470 | 120471 | 120472 | Wait | 119943 |
| 120097 | 120096 | 120476 | 120477 | Phase | 119944 |
| 120098 | 120477 | 120478 | 120479 | Wait | 119944 |
| 120100 | 120099 | 120482 | 120483 | Phase | 119945 |
| 120101 | 120483 | 120484 | 120485 | Wait | 119945 |
| 120102 | 120485 | 120486 | 120485 | And | 119945 |
| 120104 | 120103 | 120491 | 120492 | Phase | 119946 |
| 120105 | 120492 | 120493 | 120492 | And | 119946, 119947 |
| 120106 | 120492 | 120494 | 120495 | And | 119946, 119947 |
| 120107 | 120495 | 120496 | 120492 | Compare | 119946, 119947 |
| 120109 | 120108 | 120499 | 120492 | Phase | 119947 |
| 120256 | 120255 | 120501 | 120502 | Phase | 119949 |
| 120257 | 120502 | 120503 | 120504 | Compare | 119949 |
| 120258 | 120502 | 120505 | 120506 | Compare | 119949 |
| 120259 | 120506 | 120507 | 120502 | Compare | 119949 |
| 120260 | 120504 | 120508 | 120502 | Compare | 119949 |
| 120261 | 120502 | 120334 | 120335 | Compare | 119949 |
| 120262 | 120506 | 120334 | 120335 | Compare | 119949 |
| 120263 | 120504 | 120334 | 120335 | Compare | 119949 |
| 120265 | 120264 | 120512 | 120513 | And | 119950 |
| 120266 | 120513 | 120512 | 120513 | And | 119950 |
| 120267 | 120264 | 120514 | 120515 | Phase | 119950 |
| 120268 | 120513 | 120514 | 120515 | Phase | 119950 |
| 120269 | 120515 | 120516 | 120517 | Or | 119950 |
| 120270 | 120518 | 120516 | 120517 | Or | 119950 |
| 120271 | 120517 | 120519 | 120518 | And | 119950 |
| 120272 | 120517 | 120520 | 120515 | Not | 119950 |
| 120273 | 120515 | 120519 | 120518 | And | 119950 |
| 120274 | 120515 | 120512 | 120515 | And | 119950 |
| 120276 | 120275 | 120524 | 120525 | Phase | 119951 |
| 120277 | 120526 | 120527 | 120528 | Compare | 119951 |
| 120278 | 120525 | 120529 | 120528 | And | 119951 |
| 120279 | 120525 | 120530 | 120526 | And | 119951 |
| 120280 | 120525 | 120531 | 120532 | And | 119951 |
| 120281 | 120528 | 120533 | 120526 | And | 119951 |
| 120282 | 120532 | 120533 | 120526 | And | 119951 |
| 120283 | 120532 | 120534 | 120532 | Compare | 119951 |
| 120284 | 120528 | 120534 | 120528 | Compare | 119951 |
| 120285 | 120526 | 120494 | 120526 | And | 119951 |
| 120286 | 120528 | 120535 | 120532 | Compare | 119951 |
| 120287 | 120532 | 120536 | 120528 | Compare | 119951 |
| 120288 | 120526 | 120531 | 120532 | And | 119951 |
| 120289 | 120526 | 120529 | 120528 | And | 119951 |
| 120291 | 120290 | 120542 | 120543 | Phase | 119952, 119953 |
| 120292 | 120543 | 120544 | 120543 | And | 119952 |
| 120293 | 120543 | 120545 | 120546 | And | 119952 |
| 120294 | 120546 | 120544 | 120543 | And | 119952 |
| 120295 | 120546 | 120545 | 120546 | And | 119952 |
| 120296 | 120547 | 120334 | 120548 | Compare | 119952 |
| 120297 | 120546 | 120334 | 120548 | Compare | 119952 |
| 120298 | 120549 | 120334 | 120548 | Compare | 119952 |
| 120299 | 120543 | 120334 | 120548 | Compare | 119952 |
| 120300 | 120548 | 120550 | 120548 | Compare | 119952 |
| 120301 | 120543 | 120551 | 120543 | Compare | 119953 |
| 120302 | 120543 | 120552 | 120546 | And | 119953 |
| 120303 | 120546 | 120551 | 120543 | Compare | 119953 |
| 120304 | 120546 | 120552 | 120546 | And | 119953 |
| 120306 | 120305 | 120556 | 120557 | Phase | 119954, 119955 |
| 120307 | 120557 | 120558 | 120557 | And | 119954, 119955 |
| 120308 | 120557 | 120559 | 120560 | And | 119954, 119955 |
| 120309 | 120560 | 120558 | 120557 | And | 119954, 119955 |
| 120310 | 120560 | 120559 | 120560 | And | 119954, 119955 |
| 120311 | 120561 | 120562 | 120561 | Compare | 119954 |
| 121028 | 121019 | 121023 | 121020 | Phase | 121036 |
| 121029 | 121020 | 121024 | 121022 | Compare | 121036 |
| 121030 | 121020 | 121026 | 121021 | Compare | 121036 |
| 121031 | 121021 | 121027 | 121020 | Compare | 121036 |
| 121032 | 121022 | 121025 | 121020 | Compare | 121036 |
| 121033 | 121020 | 120334 | 120335 | Compare | 121036 |
| 121034 | 121021 | 120334 | 120335 | Compare | 121036 |
| 121035 | 121022 | 120334 | 120335 | Compare | 121036 |
| 121048 | 121039 | 121043 | 121040 | Phase | 121053 |
| 121049 | 121040 | 121044 | 121042 | Compare | 121053 |
| 121050 | 121040 | 121046 | 121041 | Compare | 121053 |
| 121051 | 121041 | 121047 | 121040 | Compare | 121053 |
| 121052 | 121042 | 121045 | 121040 | Compare | 121053 |
| 121065 | 121054 | 120324 | 121055 | Phase | 121068 |
| 121066 | 121055 | 121058 | 121056 | Wait | 121068 |
| 121067 | 121056 | 121060 | 121056 | And | 121068 |
| 121069 | 120518 | 120512 | 120518 | And | —（孤儿） |
| 121074 | 121071 | 121075 | 121072 | Phase | —（孤儿） |
| 121077 | 121072 | 121076 | 121073 | Wait | —（孤儿） |
| 121080 | 121078 | 120334 | 120335 | Compare | —（孤儿） |
| 121081 | 121079 | 120334 | 120335 | Compare | —（孤儿） |
| 121082 | 120349 | 120334 | 120335 | Compare | —（孤儿） |
| 121083 | 120351 | 120334 | 120335 | Compare | —（孤儿） |
| 121084 | 120353 | 120334 | 120335 | Compare | —（孤儿） |
| 121087 | 121085 | 120334 | 120335 | Compare | —（孤儿） |
| 121088 | 121086 | 120334 | 120335 | Compare | —（孤儿） |
| 121089 | 120391 | 120334 | 120335 | Compare | —（孤儿） |
| 121090 | 120393 | 120334 | 120335 | Compare | —（孤儿） |
| 121091 | 120395 | 120334 | 120335 | Compare | —（孤儿） |
| 121094 | 121092 | 120334 | 120335 | Compare | —（孤儿） |
| 121095 | 121093 | 120334 | 120335 | Compare | —（孤儿） |
| 121096 | 120431 | 120334 | 120335 | Compare | —（孤儿） |
| 121097 | 120433 | 120334 | 120335 | Compare | —（孤儿） |
| 121098 | 120435 | 120334 | 120335 | Compare | —（孤儿） |
| 121103 | 121102 | 121105 | 121106 | Phase | 121101 |
| 121117 | 121108 | 121114 | 121110 | Phase | 121121 |
| 121118 | 121110 | 121114 | 121111 | Phase | 121121 |
| 121119 | 121111 | 121115 | 120348 | Compare | 121121 |
| 121120 | 120348 | 121116 | 121111 | Compare | 121121 |
| 121129 | 121126 | 121128 | 121127 | Phase | 121130 |
| 121142 | 121139 | 121141 | 121140 | Phase | 121143 |
| 121154 | 121151 | 121153 | 121152 | Phase | 121155 |
| 121168 | 121165 | 121167 | 121166 | Phase | 121169 |
| 121184 | 121181 | 121183 | 121182 | Phase | 121185 |
| 121289 | 120557 | 121286 | 121281 | And | —（孤儿） |
| 121290 | 121281 | 120559 | 120560 | And | —（孤儿） |
| 121291 | 121281 | 121286 | 121281 | And | —（孤儿） |
| 121292 | 121281 | 120558 | 120557 | And | —（孤儿） |
| 121293 | 120560 | 121286 | 121281 | And | —（孤儿） |
| 121294 | 120560 | 121287 | 121281 | Compare | —（孤儿） |
| 121295 | 121280 | 121287 | 121281 | Compare | —（孤儿） |
| 121296 | 121281 | 121288 | 121280 | Compare | —（孤儿） |
| 121297 | 121281 | 120551 | 121282 | Compare | —（孤儿） |
| 121298 | 121282 | 121283 | 121281 | Wait | —（孤儿） |
| 121299 | 120557 | 120551 | 120557 | Compare | —（孤儿） |
| 121300 | 121280 | 120334 | 120561 | Compare | —（孤儿） |
| 121301 | 120560 | 120334 | 120561 | Compare | —（孤儿） |
| 121302 | 121281 | 120334 | 120561 | Compare | —（孤儿） |
| 121303 | 120557 | 120334 | 120561 | Compare | —（孤儿） |
| 121314 | 120543 | 121309 | 120549 | And | —（孤儿） |
| 121315 | 120549 | 120545 | 120546 | And | —（孤儿） |
| 121316 | 120549 | 120552 | 120546 | And | —（孤儿） |
| 121317 | 120549 | 121309 | 120549 | And | —（孤儿） |
| 121318 | 120549 | 120544 | 120543 | And | —（孤儿） |
| 121319 | 120546 | 121309 | 120549 | And | —（孤儿） |
| 121320 | 120547 | 121310 | 120543 | Compare | —（孤儿） |
| 121321 | 120547 | 121306 | 120546 | And | —（孤儿） |
| 121322 | 120546 | 121306 | 120546 | And | —（孤儿） |
| 121323 | 120546 | 121312 | 120547 | Compare | —（孤儿） |
| 121324 | 120546 | 121310 | 120543 | Compare | —（孤儿） |
| 121325 | 120547 | 121312 | 120549 | Compare | —（孤儿） |
| 121326 | 120549 | 121313 | 120547 | Compare | —（孤儿） |
| 121327 | 120549 | 120551 | 121305 | Compare | —（孤儿） |
| 121328 | 121305 | 121283 | 120549 | Wait | —（孤儿） |
| 121329 | 120543 | 121311 | 120547 | Compare | —（孤儿） |
| 121330 | 120543 | 120551 | 120543 | Compare | —（孤儿） |

> 本表 260 行 = `instances` 的 id/Origine/Condition/Destination/根类/归属；`—（孤儿）` 是 0 入边的 50 条。完整字段与 `used_by_strategies`/`self_loop` 见 JSON。

