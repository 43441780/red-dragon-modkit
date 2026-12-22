# TSequenceCondition_Or · 序列条件·或（AI 通用策略转移条件树的二元 OR 复合条件）（深度档案）

> 状态：`needs_test`（结构 / 计数 / 引用 / 类型 / EXPR 名已全量复核；运行时语义未测） · 置信度：**推测**（结构 = 确定；布尔 OR 与 13–16 的含义 = 强推断，未实测） · 作者：`deep-seqcondor` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性定义）只读重算；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读字符串；`archive/shelved/reverse_engineering/re_rtti.txt`；仓内文档；社区 / 网络检索。
> 机器可读版：[`data/modules/deep/TSequenceCondition_Or.json`](../../../data/modules/deep/TSequenceCondition_Or.json) · schema：`data/reports/schema_reference.json:28500–28529` · `docs/UNIT_SCHEMA.md:613`
> **没有启动游戏；tests 全部是待执行的实验规格（not_run）；未改动 NDF 或其它仓库文件；本档只新建 / 修改自己的两个文件。**

---

## 0. 一句话与上游交办数字核对

`TSequenceCondition_Or` 是 AI 通用策略（`TIAGeneralStrategy`）状态转移条件树里的**二元逻辑 OR 内部节点**：`Condition1`、`Condition2` 各指向一个 `TSequenceConditionDescriptor` 子条件，任一为真则本节点为真（类名 + 两槽形状 + RTTI 运行时类 `TSequenceConditionInstance_Or` 的强推断，未实测）。全库**只有 1 个对象 #120516**（class index 344，top），只在策略 **#119950**（EXPR `Strategie_IA_Eco`）的 5 条 transition 条件树里：它直接作 #120269、#120270 的 Condition 根，并经 `Not #120520` 进入 #120271 / #120272 / #120273；**直接入边 3、树内出现 5 次（2 根 + 3 嵌套）、覆盖 5 条在用 transition**。树形是 `Or(Compare #120657, And(Compare #120889, Compare #120890))`；EXPR 名逐字写明 `TimeToWinAdvantage OR (SameTimeToWin AND MoneyAtEndAdvantage)`，指向 Economy 模式的「劣势→优势」判定。

| 上游说法 | 本次复核 | 证据 |
|---|---|---|
| `TSequenceCondition_Or` 全库只有 1 个对象 `#120516`（不是 2） | **✓ 对** | class index **344**、1 个对象（`class_schema_all` / `component_audit` / 本次重算一致） |
| 2 个对象的是 `TModuleSelectorCondition_OR`，另一族 | **✓ 对** | `TModuleSelectorCondition_OR` class index **124**，2 个对象 **#47305、#94109**，属性 **A、B**；与本类无引用边 |
| `#120516` 直接入度 **3**（`#120520` 的 child + 另 2 根） | **✓ 对** | `#120269.Condition`、`#120270.Condition`、`#120520.Condition`，3 个不同 owner；全库递归扫描（含 `Map` / `MapList`）无其它入边 |
| 覆盖 **5 条在用 transition**（`#120269–#120273`） | **✓ 对** | root ×2（#120269/#120270）+ nested ×3（#120271/#120272/#120273），全部在 `#119950.TransitionList` 的 0-based 槽 **4–8** |
| `#120520 = Not(Or(#120657, And(#120889,#120890)))` | **✓ 对** | #120520.Condition → Or #120516；C1 → Compare #120657 {[13],[14],op2,1.0}；C2 → And #120658 → Compare #120889 {[14],[13],op1,1.0} / #120890 {[15],[16],op3,1.0} |

**三个最容易被说错的地方：**

1. **1 个 Or、5 条 transition，不是「直接入度 3 = 只影响 3 条」**。`#120516` 本身 5 次出现；其 4 个后代（`#120657/#120658/#120889/#120890`）各只有 1 条直接入边，但同样出现 5 次。改这 5 个节点中的任意一个 → **5 条全部变**（`#119950`）。
2. **Or 的两个孩子是「Compare 或 And」，And 的 EXPR 名正好由两个孩子名字拼出**：`SameTimeToWin_And_MoneyAtEndAdvantage` = `SameTimeToWin` + `MoneyAtEndAdvantage`。这是作者意图的强命名证据：`TimeToWinAdvantage OR (SameTimeToWin AND MoneyAtEndAdvantage)`。
3. **它不是单位级 / `/unit` 对象**。T-34 BFS 295 个对象 0 个 `TSequenceCondition_*`；`data/editor/project.json` 无本类；它只在 IAStrat 全局策略层、`#119950` 内。单位级 AI 模块是 `TIAStratModuleDescriptor`，与本类没有引用边。

---

## 1. 它做什么：条件树里的 OR 内部节点

### 1.1 对象图里的位置（唯一在用的 Or #120516）

```text
TIAGeneralStrategy #119950  (EXPR: Strategie_IA_Eco)
  ├─ TransitionList[4] → TIAGeneralStrategyTransition #120269  Transition_Advantage_ECO_MODE
  │     Origine #120515 Phase_disavantage_ECO_MODE → Destination #120517 Phase_advantage_ECO_MODE
  │     Condition → TSequenceCondition_Or #120516  (Condition_Disavantage_To_Advantage_ECO_MODE)   ← 根
  │
  ├─ TransitionList[5] → TIAGeneralStrategyTransition #120270  Transition_Advantage_From_Rush_ECO_MODE
  │     Origine #120518 Phase_disavantage_Rush_ECO_MODE → Destination #120517 Phase_advantage_ECO_MODE
  │     Condition → TSequenceCondition_Or #120516   ← 同一个 Or，作根
  │
  ├─ TransitionList[6] → TIAGeneralStrategyTransition #120271  Transition_DisavantageRush_ECO_MODE
  │     Origine #120517 Phase_advantage_ECO_MODE → Destination #120518 Phase_disavantage_Rush_ECO_MODE
  │     Condition → And #120519 (Condition_Advantage_To_Disavantage_Rush_ECO_MODE)
  │                   ├─ Condition1 → Not #120520 (Condition_Advantage_To_Disavantage__ECO_MODE)
  │                   │                 └─ Condition → Or #120516  ← 同一个 Or
  │                   └─ Condition2 → Compare #120660 {Value1=[9], Value2 缺省, Operator=1, Multiplicator=1.0}
  │                                     (Condition_No_Point_Left_On_Map_ECO)
  │
  ├─ TransitionList[7] → TIAGeneralStrategyTransition #120272  Transition_Disavantage_ECO_MODE
  │     Origine #120517 → Destination #120515
  │     Condition → Not #120520 → Condition → Or #120516  ← 同一个 Or
  │
  └─ TransitionList[8] → TIAGeneralStrategyTransition #120273  Transition_DisavantageToRush_ECO_MODE
        Origine #120515 → Destination #120518
        Condition → And #120519 (共享) → Condition1 → Not #120520 (共享) → Condition → Or #120516 (共享)

Or #120516  (EXPR: Condition_Disavantage_To_Advantage_ECO_MODE)
  ├─ Condition1 → Compare #120657 {Value1=[13], Value2=[14], Operator=2, Multiplicator=1.0}
  │                EXPR Condition_TimeToWinAdvantage_ECO_MODE
  └─ Condition2 → And #120658 {Condition1 → Compare #120889 {Value1=[14], Value2=[13], Operator=1, Multiplicator=1.0}
  │                           Condition2 → Compare #120890 {Value1=[15], Value2=[16], Operator=3, Multiplicator=1.0}}
                   EXPR Condition_SameTimeToWin_And_MoneyAtEndAdvantage_ECO_MODE
                   120889 EXPR Condition_SameTimeToWin_ECO_MODE
                   120890 EXPR Condition_MoneyAtEndAdvantage_ECO_MODE
```

- **它是什么**：`TSequenceCondition_Or` 是 `IAStrat` 条件树的复合节点，声明且只声明两个 `ObjectReference`：`Condition1`（prop id 1888）、`Condition2`（prop id 1889）。条件树里的 7 个具体类（Compare / Phase / Wait / CmdInDeck / And / Or / Not）都派生自 `TSequenceConditionDescriptor`；Or 与 And 同形（两槽）但语义相反。读作 **inclusive OR**：任一子条件为真 → 本节点为真；两子都假 → 假。
- **它在数据里的份量**：**1/195** 个条件对象（0.51%）；260 条 transition 的 435 个树内节点出现里出现 **5 次（1.49%）**；在用 210 条 transition 的 335 个节点出现里也是 **5 次**；**5/210** 条在用 transition 含它（2.38%）；**2/210** 条在用 transition 的 Condition 根是它（0.95%）。root 类分布见 §2.5。
- **为什么它在 5 条树里**：两条 transition 直接以它为根（#120269、#120270）；同一个 Or 又被装入 Not #120520，`#120520` 既是 #120272 的根，又是 And #120519.Condition1，而 #120519 被两条 transition（#120271、#120273）作根。这不是 5 个 Or 实例，而是 **1 个对象在 5 棵树里各出现 1 次**。

### 1.2 条件类家族（同批 7 个具体类）

| 类 | 对象数 | 声明属性 | 在树里的位置 |
|---|---:|---|---|
| `TSequenceCondition_Compare` | 103 | Value1, Value2, Operator, Multiplicator, AddToValue1, AddToValue2 | 叶（本树里有 3 个） |
| `TSequenceCondition_Phase` | 38 | PhaseType（38/38 = 2） | 叶；只作 transition 根 |
| `TSequenceCondition_Wait` | 16 | Time（1–360） | 叶；多在 And 下 |
| `TSequenceCondition_CmdInDeck` | 1 | （0 属性，#120665） | 叶；只作 #120533.Condition2 |
| `TSequenceCondition_And` | 34 | Condition1, Condition2 | 内部节点（本树的 #120658、#120519、#120512） |
| **`TSequenceCondition_Or`** | **1** | **Condition1, Condition2** | **内部节点；全库唯一 #120516** |
| `TSequenceCondition_Not` | 2 | Condition | 内部节点；#120520（在用）、#121062（死） |
| `TSequenceConditionDescriptor` | — | RTTI 基类名（`re_rtti.txt` L12054） | 不是 NDF 375 类之一，只有 7 个具体类 |

- Or 的**直接父槽**只有两种：`TIAGeneralStrategyTransition.Condition`（2 条，#120269、#120270）与 `TSequenceCondition_Not.Condition`（1 条，#120520）；全库递归扫描无其它类 / 字段引用它。
- Or 的**直接孩子**只有两种：`TSequenceCondition_Compare`（Condition1，#120657）、`TSequenceCondition_And`（Condition2，#120658）；**没有** Or→Or / Wait / Phase / Not / CmdInDeck 样本。
- **容易混淆的邻居（无关）**：`TModuleSelectorCondition_OR`（2 个对象 #47305、#94109，属性 A/B，class index 124）、`TModuleSelectorCondition_AND`（1 个 #102816，A/B）、`TIAStratModuleDescriptor`（单位级 AI 偏好）、`TSequenceGeneratorDescriptor_Wargame`（状态自身，transition 的 Origine/Destination）、`TMacroActionDescriptor_*`（生成器里的宏动作）。它们都与本类没有引用边。

### 1.3 它不在单位 / T-34 链里

- 从 `Unit_T34_85M` #19914 沿全部引用字段（`ObjectReference` / `List` / `MapList` / `Map` 都递归）做 BFS：**295 个对象，0 个 `TSequenceCondition_Or`，0 个 `TSequenceCondition_*`，0 个 `TIAGeneralStrategy*`**。只碰到 1 个 `TIAStratModuleDescriptor`（单位级 AI 偏好）和 12 个 `TSequencingActionHappening`（**动作**序列，不是条件树）。
- `data/editor/project.json`：`TSequenceCondition_Or` / `TSequenceCondition` / `TIAGeneralStrategy` 均 **0** 次——`/unit` 看不到它。它不是单位模块，不能挂到单位 / 模块 / selector 上。
- 全库没有从 `TUnite*` / module / script 指向本类的引用边（§4.2）。它的上游入口只有 `TIAGeneralStrategy.TransitionList`。
- 单位级 AI 是 `TIAStratModuleDescriptor`（78 个；`docs/modules/05-identity-logic.md:181–196`），与本类无任何引用边；本类属于**全局 IA 策略**（`TIAGeneralStrategy`）状态机的条件。

### 1.4 运行时线索（只有名字，没有函数级证明）

- EXE RTTI 有 `TSequenceConditionInstance`（L12140）、`TSequenceConditionInstance_And`（L12141）、`TSequenceConditionInstance_Not`（L12142）、**`TSequenceConditionInstance_Or`（L12151）**、`TSequenceConditionInstance_Wait`（L12152）；**没有** `Instance_Compare` / `_Phase` / `_CmdInDeck`。这支持「Or 是独立运行时复合节点」的读法（Or/And/Not/Wait 有独立实例类），但没有函数级代码 / 文档证实它怎样求值、是否缓存、是否短路。
- EXE 字符串里 `TSequenceCondition_Or` 出现在 0x15f61a0（类名）与 0x1b742ec（`.?AVTSequenceCondition_Or@IAStrat@IA@Eugen@@` RTTI）；`TSequenceConditionInstance_Or` 在 0x1b7426c 附近。没有字段名之外的更多语义串。
- 它不是脚本系统，也不是本地化文本对象；EXPR 路径是作者的导出名（`$/GFX/Everything/...`），能当命名线索，不是官方说明书。

---

## 2. 全库数据画像（只读重算，2026-12-22）

### 2.1 唯一实例

| id | class | top | EXPR 导出名（`$/GFX/Everything/` 后） | Condition1 → | Condition2 → | 状态 |
|---:|---|---|---|---|---|---|
| **120516** | `TSequenceCondition_Or` | True | `Condition_Disavantage_To_Advantage_ECO_MODE` | Compare #120657 | And #120658 | **在用**（5 条 transition；5 次出现） |

- 类：class index **344**，1 个对象，id 120516，top=True，offset 17,934,689，**没有 ClassNameForDebug**（debug=None）。1/1 有 EXPR 路径。无第二实例、无死 Or。
- 属性：只有 `Condition1`、`Condition2`（2 个 ObjectReference，prop id 1888 / 1889）；2/2 填，0 标量，0 列表，0 默认缺省。
- 与 `TSequenceCondition_And`（34 个）不同类：本类只有 1 个；`TSequenceCondition_Not` 有 2 个（#120520、#121062）。

### 2.2 声明属性：只有 2 个，2/2 全填

`data/reports/schema_reference.json:28500–28529`：objects=1；`Condition1`（ObjectReference，used 1 / total 1 / fill 1.0，samples → `TSequenceCondition_Compare`）；`Condition2`（同，samples → `TSequenceCondition_And`）。`docs/UNIT_SCHEMA.md:613`：`TSequenceCondition_Or | 1 | 2 | Condition1, Condition2`。NDF 的 class_id 344 也只有这两条 Property。

| 属性 | prop_id | schema 类型 | 填充（used/1） | 观测到的实际形态 |
|---|---:|---|---:|---|
| `Condition1` | 1888 | `ObjectReference` | **1**（100%） | #120516 → `TSequenceCondition_Compare` #120657（[13]/[14]/op2/mul1.0；`TimeToWinAdvantage`） |
| `Condition2` | 1889 | `ObjectReference` | **1**（100%） | #120516 → `TSequenceCondition_And` #120658（And(#120889, #120890)；`SameTimeToWin_And_MoneyAtEndAdvantage`） |
| （无其它） | — | — | — | 1 个对象只写这 2 个属性；没有 Condition / Condition3 / 标量 / 字符串 / 列表 |

- 类型是弱类型 `ObjectReference`（8 字节 id + 序号），但 RTTI 的 field traits 写 `refptr<TSequenceConditionDescriptor>`（`re_rtti.txt` L12118–12121 与 L12131），不是任意对象。写一个 transition / generator / 不相关模块到这两个槽没有原版依据，也不保证加载。
- 这两个属性的名称与 `TSequenceCondition_And.Condition1/2` 相同，但属于不同 class（不同 class / prop id 不同对象）；不要拿 And 的对象当 Or 或用错类。

### 2.3 Or 子树（5 节点，深度 2 条边）

```text
Or #120516  (Condition_Disavantage_To_Advantage_ECO_MODE)
├─ Condition1 → Compare #120657 {Value1=[13], Value2=[14], Operator=2, Multiplicator=1.0}
│                (Condition_TimeToWinAdvantage_ECO_MODE)
└─ Condition2 → And #120658  (Condition_SameTimeToWin_And_MoneyAtEndAdvantage_ECO_MODE)
                 ├─ Condition1 → Compare #120889 {Value1=[14], Value2=[13], Operator=1, Multiplicator=1.0}
                 │                (Condition_SameTimeToWin_ECO_MODE)
                 └─ Condition2 → Compare #120890 {Value1=[15], Value2=[16], Operator=3, Multiplicator=1.0}
                                  (Condition_MoneyAtEndAdvantage_ECO_MODE)
```

| 节点 | 类 | 直接入边 / owner | 全树出现（全部 / 在用） | 备注 |
|---|---|---|---:|---|
| **120516** | Or | 3：120269.Condition、120270.Condition、120520.Condition | **5 / 5** | root ×2 + nested ×3；深度直方图 {0:2, 1:1, 2:2} |
| 120657 | Compare | 1：120516.Condition1 | 5 / 5 | [13] vs [14], Operator 2, ×1.0；叶 |
| 120658 | And | 1：120516.Condition2 | 5 / 5 | And(#120889, #120890) |
| 120889 | Compare | 1：120658.Condition1 | 5 / 5 | [14] vs [13], Operator 1, ×1.0；叶 |
| 120890 | Compare | 1：120658.Condition2 | 5 / 5 | [15] vs [16], Operator 3, ×1.0；叶 |

- 5 个节点全部 **top=True**，全部有 EXPR 名，全部**无** ClassNameForDebug。3 个 Compare 叶都没有 `AddToValue1` / `AddToValue2`，也没有 `Value2` 缺省（本树 3 叶的 Value1、Value2 都是长度 1 的 List<Int32>）。
- 3 个 Compare 叶的值都在 {13,14,15,16} 里；这 4 个值**只出现在本 Or 树**。`op1` 全库只有 2 个对象：#120889（本树）与 #120660（`No_Point_Left_On_Map_ECO`，在 And #120519 的另一半）。
- 子树内无环；全 195 个条件对象的引用图 DFS 也没有环；本对象无自引用。

### 2.4 树内位置（5 条在用 transition，全部属于 #119950）

| transition | #119950 槽（0-based） | EXPR 名 | Origine → Destination | Condition 根 | Or 的位置（根起深度） |
|---|---:|---|---|---|---|
| **120269** | 4 | `Transition_Advantage_ECO_MODE` | 120515 `Phase_disavantage_ECO_MODE` → 120517 `Phase_advantage_ECO_MODE` | **120516 Or** | root / 深度 0 |
| **120270** | 5 | `Transition_Advantage_From_Rush_ECO_MODE` | 120518 `Phase_disavantage_Rush_ECO_MODE` → 120517 `Phase_advantage_ECO_MODE` | **120516 Or** | root / 深度 0 |
| **120271** | 6 | `Transition_DisavantageRush_ECO_MODE` | 120517 → 120518 | And #120519 | 深度 2（And.Condition1 → Not #120520 → Condition） |
| **120272** | 7 | `Transition_Disavantage_ECO_MODE` | 120517 → 120515 | Not #120520 | 深度 1（Not.Condition） |
| **120273** | 8 | `Transition_DisavantageToRush_ECO_MODE` | 120515 → 120518 | And #120519 | 深度 2（与 #120271 共用同一个 And / Not / Or） |

- **5 条全部在用**（都在 #119950.TransitionList 里；共 221 个槽→210 条在用 transition；本策略的 10 条都在 TransitionList 里且都从 FirstGenerator 可达）；0 条孤儿、0 条跨策略共享。
- `#120516` 的出现 5 次 = root #120269 + root #120270 + nested #120272 + nested #120271 + nested #120273；每个含它的树里只出现 1 次。
- 5 条之外的 #119950 边：#120265、#120266、#120267、#120268、#120274 不含 Or（用 And #120512 或 Phase #120514）。

### 2.5 它在全库的份额 / 分布

- 195 个条件对象：Compare 103 / Phase 38 / Wait 16 / And 34 / Or 1 / Not 2 / CmdInDeck 1。
- 260 条 transition（210 在用 + 50 无策略引用）：435 个树内节点出现（在用 335）；**Or 出现 5 次，全部在用**。
- **Condition 根**的类分布（全部 260 / 在用 210）：Compare 159 / 127；And 49 / 35；Phase 40 / 39；Wait 9 / 6；**Or 2 / 2**；Not 1 / 1。Or 作根只有 2 条，都是 #119950 的 #120269、#120270。
- 占比：1/195 条件对象（0.51%）、5/335 在用节点出现（1.49%）、5/210 在用 transition（2.38%）、2/210 在用根条件（0.95%）。

---

## 3. 声明属性逐项（`key_fields` 摘要）

### 3.1 `Condition1` — 第一个（左）子条件

- **类型 / id**：ObjectReference（prop_id **1888**）；RTTI 期望 `refptr<TSequenceConditionDescriptor>`。
- **含义**：Or 的并立项之一。与 Condition2 任一为真则本节点为真（inclusive OR，强推断）。唯一原版样本指向 Compare 叶 #120657。不能从「第一」推断优先级 / 短路顺序（只有 1 个样本）。
- **典型**：1/1 填（fill 1.0）：`#120516.Condition1 → TSequenceCondition_Compare #120657`，`Value1=[13]`, `Value2=[14]`, `Operator=2`, `Multiplicator=1.0`，EXPR `Condition_TimeToWinAdvantage_ECO_MODE`。该槽唯一原版目标。
- **改法**：先克隆目标条件再改引用；必须写另一个条件对象（该槽只接过 Compare；其他子类未测）。不要写整数 / 字符串 / List / transition / generator。只让一条 transition 变时，要一起克隆该 transition、路径节点与 Or 子树并重指（§6）。

### 3.2 `Condition2` — 第二个（右）子条件

- **类型 / id**：ObjectReference（prop_id **1889**）；同样 `refptr<TSequenceConditionDescriptor>`。
- **含义**：Or 的另一个并立项。唯一原版样本指向 And #120658 = `And(Compare #120889, Compare #120890)`，即 `SameTimeToWin AND MoneyAtEndAdvantage`。两槽地位对称（数据只有 1 个样本，交换顺序未测）。
- **典型**：1/1 填（fill 1.0）：`#120516.Condition2 → TSequenceCondition_And #120658`；其 Condition1 → #120889 {[14],[13],op1,1.0}；Condition2 → #120890 {[15],[16],op3,1.0}。该槽唯一原版目标。
- **改法**：同 Condition1。原版 Or 只接过 Compare 与 And；Or→Or / Wait / Phase / Not / CmdInDeck 都是 0 样本。删掉一个槽或两槽都空的行为未知（原版 2/2 全填）。要三项 OR 可嵌套 Or 或 De Morgan 改写，未实测。

> 读 `Condition1` / `Condition2` 时的**安全默认**：把它俩当成"两个等价的条件槽"；不要给它们赋予主次、优先级、强制顺序。`Condition1` 碰巧是 Compare，`Condition2` 碰巧是 And，这只说明作者这样写。

---

## 4. 引用关系（全量）

### 4.1 出引用：2 槽 → 2 个不同对象

- `#120516.Condition1 → TSequenceCondition_Compare #120657`（EXPR `Condition_TimeToWinAdvantage_ECO_MODE`）。
- `#120516.Condition2 → TSequenceCondition_And #120658`（EXPR `Condition_SameTimeToWin_And_MoneyAtEndAdvantage_ECO_MODE`）。
- 0 标量、0 List、0 自环；`#120657` / `#120889` / `#120890` 是 Compare 叶、0 出引用；`#120658` 是 And，另出 2 个 Compare（见上）。
- 类型：NDF 的字段是弱类型 ObjectReference；RTTI 的 `refptr<TSequenceConditionDescriptor>` traits（`re_rtti.txt` L12118–12121 / L12131）说明应当是条件对象。全 7 个条件类派生自该基类，但 Or 只接了 Compare 与 And 两种（2/2），类型兼容 ≠ 实测可用。

### 4.2 直接入边：3 条 / 3 个不同 owner（全库递归扫描）

扫描范围：126,019 个对象的**所有属性**，递归 `ObjectReference`、`List`、`MapList`、`Map` 值；不只是同族字段。结果：

| #120516 的直接入边 owner | 类 | 属性 | 说明 |
|---|---|---|---|
| **#120269** | TIAGeneralStrategyTransition | `Condition` | 120515 → 120517；Or 作根 |
| **#120270** | TIAGeneralStrategyTransition | `Condition` | 120518 → 120517；Or 作根 |
| **#120520** | TSequenceCondition_Not | `Condition` | Not 的孩子；其父是 #120272 / #120519 |

- 入边计数 **3**；不同 owner **3**；没有同一 owner 重复指向；0 自环；无来自模块 / 单位 / 其它类的边。
- 子树其它节点的直接入边：#120657 ← #120516.Condition1（1）；#120658 ← #120516.Condition2（1）；#120889 ← #120658.Condition1（1）；#120890 ← #120658.Condition2（1）。
- 子树之外：#120520 直接入度 2（#120272.Condition、#120519.Condition1）；#120519 直接入度 2（#120271.Condition、#120273.Condition）；#120660 直接入度 1（#120519.Condition2）。

### 4.3 树内真实暴露：5 次出现、5 条在用 transition

- 全部 260 条 transition 的树展开：`#120516` 出现在 #120269、#120270、#120271、#120272、#120273（5 条，各 1 次）；5 条**全部 used**。root 2 次（#120269、#120270）；nested 3 次（#120272 深度 1；#120271、#120273 深度 2）。
- **直接入度 3 ≠ 影响半径 5**：#120516 直接入度 3，经 #120520 又覆盖 3 条（#120271/#120272/#120273）再加上直接 2 条根 = 5 条。其 4 个后代各直接入度 1，也都在 5 条树里 → 同样 5 次。
- 这些树**全部属于一个策略 #119950**；没有跨策略共享。若只看直接入边，就漏了经 #120520/#120519 的 3 条。

### 4.4 上游入口：#119950 与 #119925 配置

- **策略**：`TIAGeneralStrategy #119950`，EXPR **`Strategie_IA_Eco`**，`StrategyName` hash **1817195111376**（与 119927/119932/119937/119942/119950/119952/119953/119954/119955 共 9 个共用；按 `.dic` 显示为「AI Defense Progressive」，用 EXPR 名区分）。
- `FirstGenerator` #120264（`Phase_Deploiement_ECO_MODE`）；`TransitionList` 10 条（#120265–#120274）；5 个生成器（120264、120513、120515、120517、120518）— 全部从 FirstGenerator 可达；10 条 transition 全部可达。
- `#119950` 的唯一引用是 **`TIASkirmishList #119925.IAStrategyConfiguration{mapType 0}{victory key 3}[0]` → [119950]**。它**不在** `IAStrategyListForSoloCampaign`（22 槽，119926–119947）里；#119948.GeneralStrategy 的测试策略是 #120254，不含它。
- 意义：只有 **mapType 0 / victory key 3** 选用 #119950 时才轮到 Or 参与求值；克隆 #119950 不会自动被选中（要改 #119925 的配置槽，或已存在的测试入口）。

### 4.5 家族 / 名字

- 同族对象数：Compare 103、Phase 38、Wait 16、And 34、Or 1、Not 2、CmdInDeck 1 = **195**；`TSequenceConditionDescriptor` 是 RTTI 基类，不是 375 个 NDF 类之一。
- Or 的 And 子节点 **#120658** 与 Not **#120520** 都是各自类的普通对象，不是 Or 的变体；#120512/#120514 是 #119950 里其它 transition 的根。
- 易混 `TModuleSelectorCondition_OR`（class index 124）：#47305 {A→#47302, B→#47303}、#94109 {A→#102816, B→#47302}；字段 A/B；与本类无引用，不要混统计。也不存在 `TSequenceCondition_OR`（大写 OR）这个类名。
- 旧 zh_labels `TSequenceCondition_Or` = 「条件或」只是旧编辑器译名，不等于字段语义。

---

## 5. 在用样本：#119950 的状态机与 Or 的位置

### 5.1 #119950 的 10 条 transition（全部在用、全部属于它）

| # | id | EXPR 名 | Origine → Destination | Condition 根 | 含 Or？ |
|---:|---:|---|---|---|---|
| 0 | 120265 | `Transition_Deploy_To_SpendMoney_ECO_MODE` | 120264 `Phase_Deploiement_ECO_MODE` → 120513 `Phase_Deploiement_SpendMoney_ECO_MODE` | And #120512 | — |
| 1 | 120266 | `Transition_LaunchSpendMoneyAgain_ECO_MODE` | 120513 → 120513（自环） | And #120512 | — |
| 2 | 120267 | `Transition_LaunchCommandFromDeploy_ECO_MODE` | 120264 → 120515 `Phase_disavantage_ECO_MODE` | Phase #120514 | — |
| 3 | 120268 | `Transition_LaunchCommandFromSpend_ECO_MODE` | 120513 → 120515 | Phase #120514 | — |
| 4 | **120269** | `Transition_Advantage_ECO_MODE` | 120515 → 120517 `Phase_advantage_ECO_MODE` | **Or #120516** | **✓ root** |
| 5 | **120270** | `Transition_Advantage_From_Rush_ECO_MODE` | 120518 `Phase_disavantage_Rush_ECO_MODE` → 120517 | **Or #120516** | **✓ root** |
| 6 | **120271** | `Transition_DisavantageRush_ECO_MODE` | 120517 → 120518 | And #120519 | **✓ 嵌套** |
| 7 | **120272** | `Transition_Disavantage_ECO_MODE` | 120517 → 120515 | Not #120520 | **✓ 嵌套** |
| 8 | **120273** | `Transition_DisavantageToRush_ECO_MODE` | 120515 → 120518 | And #120519 | **✓ 嵌套** |
| 9 | 120274 | `Transition_DisavantageLoop_ECO_MODE` | 120515 → 120515（自环） | And #120512 | — |

- #120512 = `And(Wait #120654 {Time=1}, Compare #120655 {Value1=[2], Operator=4, Multiplicator=1.0, AddToValue2=200.0})`（EXPR `Condition_spendMoneyDuringDeploy_NoWait_ECO_MODE`）。#120514 = Phase {PhaseType=2}（EXPR `Condition_End_Deploy_ECO_MODE`）。
- #120519 = `And(Not #120520 → Or #120516, Compare #120660 {Value1=[9], Value2 缺省, Operator=1, Multiplicator=1.0})`；#120660 的 EXPR 是 `Condition_No_Point_Left_On_Map_ECO`。
- 5 个生成器的 GeneratorList 宏动作（按类名，重复保留）：120264 Capture, Deploy, AirStrike, Capture, Attack, Capture, Supply；120513 Capture, Attack, AirStrike, Attack；120515 Capture, Attack, AirStrike, Attack, Attack, Capture；120517 Capture, AirStrike, Defense；120518 Capture, Attack, AirStrike, Attack。

### 5.2 状态图（只看 Or 相关的「劣势 / 优势 / Rush」三角）

```text
120264 Phase_Deploiement --Phase(2) #120267--> 120515 Phase_disavantage
120513 Phase_Deploiement_SpendMoney --Phase(2) #120268--> 120515

120515 Phase_disavantage ──[Or #120516, #120269]───────────────→ 120517 Phase_advantage
120518 Phase_disavantage_Rush ──[Or #120516, #120270]──────────→ 120517 Phase_advantage
120517 Phase_advantage ──[Not #120520 → Or, #120272]───────────→ 120515 Phase_disavantage
120517 Phase_advantage ──[And(Not #120520 → Or, #120660), #120271]→ 120518 Phase_disavantage_Rush
120515 Phase_disavantage ──[And(Not #120520 → Or, #120660), #120273]→ 120518 Phase_disavantage_Rush
120515 Phase_disavantage ──[And #120512, #120274]──────────────→ 120515 Phase_disavantage (loop)
```

- 这说明同一 Or 的 **真值** 决定两个方向：Or 真 → 进优势（#120269/#120270）；Not(Or) 真 → 出优势（#120272），而 Not(Or) ∧ NoPointLeft 真 → 进 disadvantage_Rush（#120271/#120273）。改动 Or 的子树会同时波及「进」与「出」两侧，不能只按一根 transition 想。
- `#120270` 从 Rush 回优势也要靠同一个 Or；Rush 状态的进入需要 #120660 的 NoPointLeft 与 Not(Or) 同时成立。
- 这些边都是**候选**：#119950 由 #119925 的 mapType 0/victory key 3 选择；在其它模式不会选中它。状态机是否按 Origine 门控 / TransitionList 顺序 / 同时可触发多个，仍未有运行时证据（同族 tran 档的开放项）。

---

## 6. 共享与影响半径（改之前必读）

### 6.1 对象级共享表

| 节点 | 类 | 直接入度 | owner | 树内出现（全 / 在用） | 改它的影响 |
|---|---|---:|---|---:|---|
| **120516** | Or | 3 | 120269.Condition、120270.Condition、120520.Condition | 5 / 5 | **5 条**（120269–120273） |
| 120657 | Compare | 1 | 120516.Condition1 | 5 / 5 | **5 条** |
| 120658 | And | 1 | 120516.Condition2 | 5 / 5 | **5 条** |
| 120889 | Compare | 1 | 120658.Condition1 | 5 / 5 | **5 条** |
| 120890 | Compare | 1 | 120658.Condition2 | 5 / 5 | **5 条** |
| 120520 | Not | 2 | 120272.Condition、120519.Condition1 | 3 / 3 | **3 条**（120271、120272、120273） |
| 120519 | And | 2 | 120271.Condition、120273.Condition | 2 / 2 | **2 条**（120271、120273） |
| 120660 | Compare | 1 | 120519.Condition2 | 2 / 2 | **2 条**（120271、120273） |

- **按对象 id 共享，不按字段相等共享**。例如 #120657 与 #120889 字段正好互为 13↔14、op2↔op1，但它们是两个不同对象；改一个不会同步另一个。它们各自都在 5 条树里。
- 全 5 个 Or 子树节点都是「树内 5 次」；#120520/#120519/#120660 是子树之外的共享：改它们要按表中对应影响面算。
- **删/换引用**同样按 owner 生效：把 #120516.Condition1 换成别的对象，会影响所有以 #120516 为入口的 5 条树；只改 #120269 的 Condition 指针则只影响该条。

### 6.2 克隆规则

1. **只改一条 transition**：克隆目标 `TIAGeneralStrategyTransition`（例如 #120269）→ 克隆其 `Condition` 及路径上全部共享节点（根是 Or 就克隆 #120516 及其要改的子树；经 Not/And 就连 #120520、#120519 一起克隆）→ 逐级重指（新 transition.Condition → 新根；新 Not.Condition → 新 Or；新 Or.Condition1/2 → 新叶；新 And 同理）→ 把 **#119950.TransitionList 的对应槽**（#120269 在槽 4）改成新 transition。
2. **只克隆 Not 但不改父指针 = 没改**；**只克隆父不克隆孩子 = 孩子仍共享**：#120657/#120658/#120889/#120890 还在原 #120516 下，你改孩子会串到 5 条（以及其它所有引用该叶的树，如果有）。
3. **要 5 条全用新逻辑**：克隆它们全部及路径上的所有共享节点（Or 子树、#120520、#120519、#120660）并逐个重指；或直接改原对象（不推荐；原版会一起变、难以回退）。
4. **策略层**：#119950 的 10 条 transition 都不被其它策略共享，所以改 #119950 的 TransitionList 本身只影响它。但**克隆 #119950 不会自动被选中**；要生效须改 #119925 的 `IAStrategyConfiguration{mapType 0}{victory key 3}`（现 `[119950]`），或在已有测试入口（#119948.GeneralStrategy，仅测试）里接。把克隆策略仅新增到 `TIAGeneralStrategy` 表里不会上场。
5. **验证**：写回后重算 2/2 fill、目标类、直接入边 3、树内 5、strategies={119950}、无环、无孤儿；尤其检查是否仍被 #119925 配置选中。

---

## 7. 语义：EXPR 命名支持的读法（全部推测，不是官方）

> EXPR 路径（`$/GFX/Everything/...`）是作者的导出名，不是本地化文本；但本树的 5 个名字与 2 个子 Compare 的名字高度自洽。它们是**命名证据**，不能代替运行证明，也不应当被当成字段说明。

### 7.1 名字对照

| 对象 | 类 | EXPR 名（`$/GFX/Everything/` 后） | 直读 |
|---:|---|---|---|
| 120516 | Or | `Condition_Disavantage_To_Advantage_ECO_MODE` | 劣势 → 优势 |
| 120657 | Compare | `Condition_TimeToWinAdvantage_ECO_MODE` | TimeToWin 有优势 |
| 120658 | And | `Condition_SameTimeToWin_And_MoneyAtEndAdvantage_ECO_MODE` | 同时到点 且 终局资金有优势 |
| 120889 | Compare | `Condition_SameTimeToWin_ECO_MODE` | 同时到点 |
| 120890 | Compare | `Condition_MoneyAtEndAdvantage_ECO_MODE` | 终局资金有优势 |
| 120519 | And | `Condition_Advantage_To_Disavantage_Rush_ECO_MODE` | 优势 → 劣势（Rush） |
| 120520 | Not | `Condition_Advantage_To_Disavantage__ECO_MODE` | 优势 → 劣势（取反） |
| 120660 | Compare | `Condition_No_Point_Left_On_Map_ECO` | 地图上已无点 |

- `Condition_SameTimeToWin_And_MoneyAtEndAdvantage_ECO_MODE` 正好 = `SameTimeToWin` + `MoneyAtEndAdvantage`；其 And 的两个孩子就是这两个名字。父名 = 两子名的合取，是 And 语义 / 树意图的最强命名证据。
- Or 名为「Disavantage → Advantage」，Not #120520 为「Advantage → Disavantage」；一对相反命名共享同一个 Or 谓词。**这也说明同一个 Or 同时给「进优势」和「出优势」用**（#120269/#120270 vs #120272 等）。

### 7.2 公式（作者意图的读法）

```text
Or #120516  :=  TimeToWinAdvantage #120657
                OR  ( SameTimeToWin #120889  AND  MoneyAtEndAdvantage #120890 )
```

- 若把它当 boolean，这是「领先则优势；若预测到点时间打成平手，则用终局资金/指挥点优势破平局」的自然读法。这是解释学推测；没有公式说明 / 源码证据。
- 13–16 的枚举语义：13/14 是 TimeToWin 的成对量（120657 用 13 vs 14 op2；120889 用 14 vs 13 op1）；15/16 是 MoneyAtEnd 的成对量（120890 用 15 vs 16 op3）。**方向**：同族 5/6 的 EXPR 名（`avantage_IA` 用 5*1.2 vs 6；`score_inf` 用 5 vs 6 op2；`score_sup` 用 6 vs 5）支持 5=己方、6=对方，以及 op2≈小于、op3≈大于；若沿用，则 13/15 可能是己方、14/16 是对方；op1 很可能是「相等」（`SameTimeToWin`；#120660 `No_Point_Left` 的 9 op1 无 Value2 可能对应 0）。**都未实测**，见 Compare 深档的 CMP-T1/T5 与 Open Questions。
- `Operator` 的值在 103 个 Compare 里只出现 1–5；本树的 3 个叶只用到 1/2/3，乘数都是 1.0，没有 AddToValue*。不要按数字大小直接推断比较方向。

### 7.3 为什么说是「Economy 模式的 AI 优势判定」？

- 策略 #119950 的 EXPR 是 `Strategie_IA_Eco`；五个状态/生成器全带 `ECO_MODE`：`Phase_Deploiement_ECO_MODE`、`Phase_Deploiement_SpendMoney_ECO_MODE`、`Phase_disavantage_ECO_MODE`、`Phase_advantage_ECO_MODE`、`Phase_disavantage_Rush_ECO_MODE`。transition 名有 `Advantage`、`From_Rush`、`Disavantage`、`DisavantageToRush`、`DisavantageLoop`。
- #119950 的唯一入口是 `#119925.IAStrategyConfiguration{mapType 0}{victory key 3}[0]`。RTTI 的类型是 `TFastHashMap<TMapTypeForSkirmishList::Type, TFastHashMap<ModernWarfareEndGameVictoryCondition::Type, evector<refptr<TIAGeneralStrategy>>>>`（见 TIAGeneralStrategy 深档 L243）；**枚举成员名没有文档**，victory key 3 是否就是 Economy 并**未证**。
- 官方 .dic（经 `TModernWarfareTacticalGameRulesHelper` 深档转引）：`GRL_ECO` = 「Mode: economy」；`HGM_ECO` = 「…the first team to reach the target score wins. **Target score decreases within time.**」；`ECOLOCWIN` = 「Your team owns %1%% of the command points needed to win.」这正好对应「Money / 终局 money」和「Time to Win」的 Economy 语言。
- 社区模式说明（搜索索引，非本类文档）：Wargame Fandom Gameplay 的 Economy 段：「…Victory points and requisition points are shared so deploying more troops will increase time to victory. Required points for victory decrease over time…」；Steam《Victory conditions doubt》也说 Economy 的 money 是 victory progress。
- **推断**：Or 是一个 Economy 专用 AI 的「现在是否已经从劣势翻到优势」判据；「优势」由预测到点时间为主、终局资金为平局判据。`ECO_MODE` 很可能指 Economy 胜利条件，但 victory key 3 / mapType 0 的具体枚举成员名仍未证，别把它推广到其它模式。

---

## 8. 怎么用 / 怎么改

**先分清层**：本类在 IAStrat 全局「通用策略」（`TIAGeneralStrategy` → `TransitionList` → `TIAGeneralStrategyTransition.Condition`），不是单位级 `IAStratModule`（`TIAStratModuleDescriptor`）。`/unit` 的 T-34 链看不到它；`data/editor/project.json` 没有导入任何策略。

1. **定位**：表编辑器 / NDF 对象层打开 `TIAGeneralStrategy #119950`（EXPR `Strategie_IA_Eco`）→ `TransitionList[4..8]` → #120269..#120273 → `Condition`；#120269/#120270 直接是 Or #120516；#120272 的根是 Not #120520（Condition → Or）；#120271/#120273 的根是 And #120519 → Condition1 Not #120520 → Condition Or #120516。也可按 id 120516 / EXPR 名查；没有 ClassNameForDebug。
2. **选模板**：全库只有 #120516 一个 Or；不要凭空发明。其子树的 3 个 Compare 叶组合就是模板（13/14/op2；14/13/op1；15/16/op3；mul 全 1.0，无 AddToValue*）。要改 Compare 的字段，先读 Compare 深档的 6 属性与坑。
3. **克隆顺序**：见 §6.2。要点：克隆 transition → 路径全部共享节点 → Or 子树；逐级重指；`#119950.TransitionList` 对应槽改到克隆 transition；不要只克隆一个点。
4. **改字段**：只改 `Condition1` / `Condition2` 的 ObjectReference。原版只出现 Compare（C1）和 And（C2）。要「三项 OR」可嵌套 Or 或 De Morgan 改写，但 Or→Or 没有原版样本；要先测。不要写 Condition / Condition3 / 标量 / List；也不要拿 Not 的单槽模板套过来。
5. **让它生效**：原版 #119950 是在 `#119925.IAStrategyConfiguration{mapType 0}{victory key 3}` 的一个槽里；只有在相应模式/胜利条件下才会选它。若做克隆，改这个槽（或使用 #119948.GeneralStrategy 仅测试入口，其值现为 #120254）重指；只新增 `TIAGeneralStrategy` 对象不会被选中。不要把 119950 加进 `IAStrategyListForSoloCampaign` 就以为可以（它会改变 solo 列表，风险更大）。
6. **验证**：静态重算两槽 fill=1、目标类正确、直接入度 3、树内出现 5、strategies={119950}、无环、无孤儿；确保没意外改到 #120520/#120519/#120660/#120657/#120658/#120889/#120890 的原共享引用。若无法加载/行为不变，先排查是加载失败、类型非法，还是 #119925 没选中。运行时实验见 §10。

---

## 9. 常见坑（TL;DR）

1. **数量**：`TSequenceCondition_Or` 全库 **1** 个（#120516）；2 个的是 `TModuleSelectorCondition_OR`（#47305、#94109；属性 A/B；另一族）。
2. **只有两槽** `Condition1`、`Condition2`；不要套 Not 的单槽 `Condition`，也不要加第三属性。NDF 严格 schema，未声明属性不合法。
3. **直接入度 3 ≠ 影响 3 条**：它覆盖 5 条在用 transition；4 个后代各直接入度 1 也都出现 5 次。
4. **共享半径**：改 #120516 或任意 Or 子树后代（#120657/#120658/#120889/#120890）→ **5 条全变**；改 #120520 → 3 条；改 #120519 或 #120660 → 2 条。先克隆整条路径并重指父指针。
5. **同一 Or 同时用于正向与 Not 反向**：改它会让「劣势→优势」和「优势→劣势/Rush」一起变；不能只考虑一根 transition。
6. **不要只克隆父不克隆孩子**：孩子（#120657 等）仍被原 #120516 指向，改孩子仍串 5 条。只克隆 Not 不改父指针 = 没改。
7. **克隆策略不会自动上场**：#119950 只在 `#119925.IAStrategyConfiguration{mapType 0}{victory key 3}[0]`；要改这个槽或走测试入口。`/unit` / T-34 里没有它。
8. **类型不是任意的**：ObjectReference 在弱类型层可写任意 id，但 RTTI 是 `refptr<TSequenceConditionDescriptor>`；原版 Or 只接过 Compare 与 And。Or→Or/Wait/Phase/Not/CmdInDeck 无样本。
9. **无顺序 / 短路证据**：两个槽没有主次；唯一树只是 C1=Compare、C2=And。不要把「先判 Condition1」写成事实。
10. **语义是强推断不是官方**：类名 Or + 两槽 + `TSequenceConditionInstance_Or` 支持布尔 OR，但没有函数级 / 实测证据。`TSequenceConditionInstance_Or` 只证明运行时类名，不证明实现。
11. **13–16 / op1–5 不是普通数字**：它们是 TSequenceConditionValues / TOperatorType 下标；EXPR 名给出「TimeToWin 成对 / MoneyAtEnd 成对」「op1≈equals」的强线索，但方向、公式未测。不要按大小猜比较方向后写成结论。
12. **ECO_MODE** 很可能 = Economy 胜利条件（策略名、生成器名、官方 HGM_ECO/GRL_ECO 支持），但 **victory key 3 → Economy 的枚举成员名未证**；mapType 0 的类型也未证。
13. **top / EXPR 不等于生效**：本对象在用，但仍须 #119925 配置选中；`data/editor/project.json` 0 命中；T-34 295 BFS 0 条件对象。
14. **名字拼写**：`Condition_Disavantage_To_Advantage_ECO_MODE`（Disavantage 少一个 s）；Not 是 `...Disavantage__ECO_MODE`（双下划线）。搜索时都要试；EXPR 名不是本地化显示文本。
15. **无 ClassNameForDebug**：只能用 id 或 EXPR 名定位。旧 zh_labels「条件或」只是译名。
16. **别混淆** 同族其它类 / 单位级 `TIAStratModuleDescriptor`（78 个） / `TSequencingActionHappening`（12 个，T-34 BFS 内，动作不是条件） / `TSequenceGeneratorDescriptor_Wargame`（状态节点） / `TModuleSelectorCondition_OR`（另一族）。
17. **所有语义与路径都要测试**：本档没有启动游戏，tests 全 not_run；不要把 "needs_test" 当 "已证"。

---

## 10. 实验规格（全部 `not_run`，交 lead 统一测试通道）

> 子 Agent 不启动游戏；以下是交给 lead 的规格。通用：同图 / 同难度 / 同种子 AI 对 AI 每档 ≥3 局，记录 #120269–#120273 的触发时刻 / 频率与生成器驻留（必要时记录 #119950 的生成器宏清单变化），对照不改。#119950 的克隆必须从 #119950 本身、10 条 transition、条件节点一路克隆；若要用克隆策略，还得改 #119925 配置槽或测试入口。

### OR-T1 `OR-T1-union-vs-intersection` — 布尔语义：并集 / 交集

- **做法**：克隆 #119950（strategy + 10 transitions + 全部条件节点），用同一替换 V 覆盖克隆里所有指向 #120516 的引用（#120269.Condition、#120270.Condition、#120520.Condition）。A=原样 Or(#120657,#120658)；B=仅 #120657（TimeToWinAdvantage）；C=仅 #120658（And）；D=新 And(#120657,#120658)（克隆 #120658 并改两子）；E=Or(#120658,#120657)（交换两槽）。同图/难度/种子每档 ≥3 局。
- **判读**：A 的行为 ≈ B∪C、D≈B∩C（D⊆B,C）、E≈A → 支持 inclusive OR 且 And 为合取；A≈B → 右项被忽略；A≈C → 左项被忽略；A≈D → 更像 And；A 与 E 不同 → 求值顺序/短路副作用。
- **状态**：not_run。

### OR-T2 `OR-T2-demorgan-not-or` — 与 Not / And 的 De Morgan 配对

- **做法**：基线 #120520=Not(Or(A=#120657,B=#120658))。克隆整条树。A=原样。B=把克隆的 #120520.Condition 改为 `And(Not(A),Not(B))`（用两个新 Not 克隆），则 #120520 变为 Not(And(Not A,Not B))，应与正向 Or 同值、与 A 相反。C=把克隆 #120272.Condition 由 #120520 改为克隆 #120516（去 Not）作对照。D=把克隆 #120516 换成 `Not(And(Not A,Not B))`（5 条树都用 De Morgan 写法）。记录 120515⇄120517、120517→120518、120515→120518 的触发。
- **判读**：B/D 与正向 Or 一致且与 A 互补 → 标准布尔与 De Morgan；不等价 → 某层不是布尔或存在求值/顺序异常。依赖 NOT-T1 / AND-T1 先做。
- **状态**：not_run。

### OR-T3 `OR-T3-arity-type-boundary` — 槽 / 类型 / 环边界

- **做法**：克隆 #120516 及父路径，接在一条在用 transition（如 #120269）上；逐变体只读加载并记录日志，能加载再观察触发。A 原样；B 交换 C1↔C2；C 两槽同指一叶；D 删 Condition2；E 删 Condition1；F 删两槽；G Condition1→#120516 自己；H Condition1→#120520 或 #120519（祖先）；I Condition1→非条件对象（#120269 transition / #120518 generator）；J→Wait #120654 {Time=1}；K→Phase #120514 {PhaseType=2}；L→Not #120520；M→CmdInDeck #120665；N→另一个 Or 克隆（Or→Or）。
- **判读**：B≈A → 两槽可交换；D/E/F 加载失败/报错 → 两槽必填；能加载不触发 → 缺省=false/忽略；G/H 报错/崩溃 → 禁止环；I 被拒/忽略 → 非条件非法；J–N 能加载求值 → 基类允许任意条件子类；只有部分能加载 → 存在白名单/特殊求值。
- **状态**：not_run。

### OR-T4 `OR-T4-share-isolation` — 共享半径与克隆隔离

- **做法（静态可先做）**：NDF 副本上：A 原地改 #120516 的一个叶（如 #120657.Operator）→ 重算应见 #120269..#120273 全 5 条树变；B 原地改 #120520.Condition → 只 3 条（#120271/#120272/#120273）；C 原地改 #120519 或 #120660 → 只 2 条（#120271/#120273）。运行时：A 原版；B 克隆 #120269 + #120516 子树并把克隆 transition.Condition 指到克隆 Or（其余 4 条不动）→ 应只 #120269 变；C 克隆 #120272/#120520/#120516 子树并把克隆 strategy 的 TransitionList[7] 指到克隆 transition → 只 #120272 变；D 只克隆 Or 但不改父指针（负例）→ 无变化；E 只克隆 transition/Not 而孩子仍指原 #120516 → 改孩子仍串 5 条。
- **判读**：B/C 隔离；D/E 无效 → 共享模型正确；B 波及其它 transition → 有漏指/缓存。
- **状态**：not_run（静态部分可由 lead 做 NDF 副本回读）。

### OR-T5 `OR-T5-eco-values` — 13–16 的所指与 Economy 语义

- **做法**：在 Economy 对局跑 #119950 克隆，同时记录 5 条 transition 触发时刻与可得的比分 / 指挥点 / 目标分 / 占区 / 时间。按 OR-T1 的隔离逐个改：#120657 Operator 2→3；#120889 Operator 1→3、1→2；#120890 Operator 3→2；交换 #120657 或 #120890 的 Value1/Value2；对照用 #120889 14==13 / #120660 9 op1（无 Value2）。每档 ≥3 局。
- **判读**：若 #120657 翻转时点与 TimeToWin 从领先→落后一致；#120889 仅在两值相等时；#120890 仅在 MoneyAtEnd 领先时 → 支持 §7 的 H3/H4。若 #120889 改 op 后行为完全不变 → op1 可能无作用或被忽略。若无法记录内部数值，只能记触发时点，标为部分结论。依赖 CMP-T5 的枚举/数值实验。
- **状态**：not_run。

### OR-T6 `OR-T6-selection-and-evaluation` — 入口与求值频率

- **做法**：A 选择验证：#119925.IAStrategyConfiguration{0}{3}[0] 现为 [119950]；在可设 victory key 3 的 mapType 0 对局观察是否出现 `Phase_*_ECO_MODE` 的生成器切换；把该槽改成 [119926] 作对照，验证 victory key 3 是否 = Economy 且 #119950 是否被选中。B 求值频率：把克隆 #120516.Condition1 换成 Phase(2) 克隆或 Wait(1) 等时变条件，观察 120515→120517 是一进入 120515 就切（每次 tick 求值）还是只在进入状态时求值；再与直接单条件（不经 Or）对照。C 计时子条件：Or(Wait(180), Compare) 或 Or(Phase(2), Compare) 看 180s 前后是否切换、是否要两个都等。
- **判读**：A 选择随配置变 → 入口成立；B 立即切 vs 延迟 → 求值频率；C 若 Or 等同「先满足任一」→ OR 语义，若必须都等 → 特殊/合取。Phase/Wait 语义需先看各自深档的实验。
- **状态**：not_run。

---

## 11. 未决问题（open questions）

1. TSequenceCondition_Or 运行时是否就是标准 inclusive OR（任一真即真）？类名、两槽、RTTI `TSequenceConditionInstance_Or` 都支持，但没有代码 / 文档 / 实测；求值顺序、短路、每 tick 重算与否也不知道。
2. 缺 Condition1、缺 Condition2 或两槽都空：加载报错 / 永远假 / 忽略缺槽 / 永远真？原版 2/2 全填，无法从数据得到默认值。
3. 7 个条件子类是否都能作 Or 的孩子？原版只接过 Compare 与 And；Or→Wait / Phase / Not / CmdInDeck / Or 全部 0 样本、未实测。`refptr<TSequenceConditionDescriptor>` 只是类型上限。
4. 自引用 / 祖先环（Condition1→自己或 #120520/#120519）时的加载与求值行为？原版无环，未知是拒绝、永远假还是崩溃。
5. TSequenceConditionValues 13–16 的精确含义：EXPR 命名提示 13/14=TimeToWin 成对量、15/16=MoneyAtEnd 成对量；哪一方？是绝对时间、剩余时间、预测到阈值时间还是别的？MoneyAtEnd 是终局指挥点、余额、目标分还是别的？未测。
6. Operator 1–5 到关系符的精确映射：命名支持 op1≈相等、op2≈小于/不利、op3≈大于/有利、op4/op5≈非严格比较；无运行时证据。13–16 的方向也依赖该映射。
7. victory key 3 是否就是 Economy？#119950 的 EXPR `Strategie_IA_Eco`、生成器 `Phase_*_ECO_MODE`、官方 HGM_ECO/GRL_ECO 文案都支持；但 `ModernWarfareEndGameVictoryCondition` 的成员名/编号没有文档，mapType 0 是什么地图类型也未知。
8. 为什么全库只有 1 个 Or、只有 #119950 使用？经济模式专用策略的刻意设计，还是旧数据/未完成内容？无设计文档；其它 40 个策略没有 Or 树。
9. 同一个 #120516 被 5 条 transition 共享时，求值结果按对象缓存一份，还是每条 transition 独立算？若以后接 Wait 等有状态子节点，差异会怎样？RTTI 有 `TSequenceConditionInstance_Or`，但无函数级证据。
10. TSequenceConditionInstance_Or 存在，而同族没有 Instance_Compare/Phase/CmdInDeck：是否只有 And/Or/Not/Wait 有独立运行时实例？Or 是否缓存子结果或短路？
11. 作者为什么把 And 放在 Condition2 而不是 Condition1？两槽是否完全对称、是否有求值顺序/优先级？其它 And 树的两个孩子来回都有（比较无固定次序），唯一 Or 样本不足以判断。
12. 为什么 #120657 用 13 op2 14、#120889 用 14 op1 13（反序）？只是等式的对称写法，还是两值不是同一对量？
13. Rush 分支：`#120518 Phase_disavantage_Rush` 由 And(Not(Or), NoPointLeft) 进入，也同时用了 Or 的否定与 #120660（9 op1 无 Value2，EXPR No_Point_Left_On_Map_ECO）；「no point left」与 Or 的组合是否真的是「已无点且优势不再」？#120660 的 op1/缺省右值也未知。
14. #120516 被直接根与 Not 同时引用，改它会让「优势→劣势」反向逻辑一起变；作者是有意用同一谓词两面，还是应拆成两个对象？无注释 / 无修改记录。
15. Condition1/Condition2 的 EXPR 名只写在对象上（无 ClassNameForDebug）；克隆新 Or/And/Compare 时是否必须补 top / EXPR 才能被引擎加载为条件？原版 5 个节点都 top 且有 EXPR；新对象默认 top 否、无 EXPR 的后果未知。
16. ECO_MODE 的 ECO 是否只指 Economy 胜利条件，还是也含某种 AI 内部省钱/攒钱模式？名字与生成器动作（SpendMoney / SpendMoneyAgain）像经济管理流程，但无注释。
17. `TSequenceCondition_Or` 能否被脚本 DSL 或其它系统引用？全库扫描只有 3 条对象引用入边（2 transition + 1 Not），无字符串/脚本引用；EXE 的类型名串只是 RTTI。

---

## 12. 证据与来源

### 12.1 关键证据（只读，2026-12-22 全量重算）

- **数据基准**：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性；本类 class index 344。
- **schema / UNIT_SCHEMA**：`schema_reference.json:28500–28529` objects=1，两个 ObjectReference（used 1 / total 1 / fill 1.0，samples → Compare / And）；`UNIT_SCHEMA.md:613` 的表格行一致。
- **NDF 声明**：class_id 344 只有 Property 1888 Condition1、1889 Condition2；对象 #120516 top=True、offset 17,934,689、无 ClassNameForDebug、无额外属性；EXPR `$/GFX/Everything/Condition_Disavantage_To_Advantage_ECO_MODE`。
- **属性 / 出边**：2/2 填；Condition1 → #120657 Compare；Condition2 → #120658 And；出 2 槽 → 2 个不同目标。
- **子树（5 节点 / 深度 2 边）**：#120516 C1 → Compare #120657 {[13],[14],op2,1.0}；C2 → And #120658 → Compare #120889 {[14],[13],op1,1.0} / #120890 {[15],[16],op3,1.0}。3 个 Compare 叶都没有 AddToValue1 / AddToValue2。
- **入边（全库 126,019 对象、所有属性、递归 ObjectReference / List / MapList / Map）**：#120516 只 3 条 / 3 个不同 owner —— #120269.Condition、#120270.Condition、#120520.Condition。无其它类/字段引用；0 重复 owner；0 自环；条件图 DFS 无环。4 个后代各 1 条直接入边（见 §2.3）。
- **树统计**：260 条 transition，210 在用 + 50 无策略引用；435 个节点出现（在用 335）；Or 出现 5 次（全在用），root 2 / nested 3，深度分布 {0:2, 1:1, 2:2}；含 Or 的 5 条：#120269–#120273，全部在用；其 root 分别是 120516/120516/120519/120520/120519。
- **槽位 / 策略**：#120269–#120273 全在 #119950.TransitionList 0-based 槽 4–8；10 条边都只属于 #119950；无跨策略共享。root 类分布（全部 260 / 在用 210）：Compare 159/127、And 49/35、Phase 40/39、Wait 9/6、**Or 2/2**、Not 1/1。
- **#119950 结构**：EXPR `Strategie_IA_Eco`，FirstGenerator #120264，10 条 transition（120265–120274），5 个生成器（120264/120513/120515/120517/120518）；全部 10 条边可达。生成器动作见 §5.1。
- **选择入口**：#119925 `IAStrategyConfiguration{mapType 0}{victory key 3}[0]` → [119950]（唯一引用）；#119950 不在 `IAStrategyListForSoloCampaign`（22 槽 119926–119947）；#119948.GeneralStrategy → 120254。
- **同族**：Compare 103 / Phase 38 / Wait 16 / And 34 / Or 1 / Not 2 / CmdInDeck 1 = 195；`TSequenceConditionDescriptor` 仅为 RTTI 基类；Instance 类（L12140–12154）有 And/Not/Or/Wait，无 Compare/Phase/CmdInDeck。
- **EXPR 名**：见 §7.1；解析自 EXPR 段（路径型 `$/GFX/Everything/...`），不是 TRAN 下标。
- **T-34 / 配置**：BFS 295 对象，0 条件对象，0 策略；只有 TIAStratModuleDescriptor ×1、TSequencingActionHappening ×12；`data/editor/project.json` 0 次。
- **易混**：`TModuleSelectorCondition_OR` 2 个（#47305、#94109，A/B）class index 124；本类 class index 344、1 个 #120516。
- **EXE / RTTI**：`WarGame3.exe.orig` SHA-256 如上；`TSequenceCondition_Or` at 0x15f61a0（类名字串）与 0x1b742ec（RTTI 名）；`TSequenceConditionInstance_Or` 0x1b7426c 附近 / re_rtti L12151；没有成员名或函数。
- **旧审计**：`class_schema_all.json` objects=1、properties 2；`component_audit.json:52862–52917` count 1、sample [120516]、两槽分别 → `TSequenceCondition_Compare#120657` / `TSequenceCondition_And#120658`；`zh_labels.json:1733`「条件或」。与本次一致。

### 12.2 来源清单

- `docs/modules/DEEP_PLAN.md` §2（L29–L47 深度档案格式）；`docs/modules/DEEP_QA.md`（14 必填键、key_fields 覆盖全部声明属性、tests 全 not_run）。
- `docs/modules/DEEP_ERRATA.md` E-001（`0x09+0xAAAAAAAA` = IMPR import，不是 TRAN 下标）与 E-004；本类及子树 0 个 import 字段，按 ObjectReference + EXPR 读取。
- `data/reports/schema_reference.json:28500–28529, 28531–28549, 28184 起, 28275 起`；`docs/UNIT_SCHEMA.md:613` 及 L475–476、L547、L550、L489。
- `docs/NDF_DATA_GRAMMAR.md:59, 63–69, 79`。
- `data/ndf/everything.ndfbin`（SHA-256 见上；EXPR 段 254,028 B）只读全量；临时分析脚本 `%TEMP%\seqor\an1.py / expr1.py / stats.py / sel1.py` 与 `all_expr.txt`。
- `data/orig/WarGame3.exe.orig` 只读字符串（0x15f61a0, 0x1b742ec, 0x1b7426c 附近）；`archive/shelved/reverse_engineering/re_rtti.txt` L12054、12118–12121、12131、12140–12142、12151–12154。
- `docs/modules/deep/TSequenceCondition_Not.json` / `.md`（batch26）；`TSequenceCondition_Compare.json` / `.md`（batch15）；`TSequenceCondition_And.json` / `.md`（batch17）；`TSequenceCondition_Phase`、`Wait` 深档（CmdInDeck 的 0 属性 / 单对象 #120665 从 Not 档与数据复核）。
- `docs/modules/deep/TIAGeneralStrategy.json` / `.md`；`TIAGeneralStrategyTransition.json` / `.md`。
- `docs/modules/deep/TModernWarfareTacticalGameRulesHelper.md` L223–236、287–292（`HGM_ECO` / `GRL_ECO` / `ECOLOCWIN` 官方本地化原文与 Economy 说明）。
- `docs/modules/05-identity-logic.md:181–196`（单位级 TIAStratModuleDescriptor；本类 grep 0）；`docs/UNIT_AUTHORING_GUIDE.md`（grep 0）；`docs/modules/00-overview.md:16,46`。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`（TSequenceCondition_Or objects 1 / property_count 2）；`component_audit.json:52862–52917`；`archive/shelved/projects/editor/zh_labels.json:1733`（条件或）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（12 篇参数文档 grep SequenceCondition / GeneralStrategy 0 命中）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:78`（IAStratModule 是 TIAStratModuleDescriptor，非本类）。
- Eugen Systems《Modding Manual — Steel Division: Normandy 44》AI 节（搜索索引摘要：『The AI navigates from one TSequenceGeneratorDescriptor to another depending on TIAGeneralStrategyTransition.』；SD44 非 WGRD，仅结构旁证；PDF 直连 `https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf` 本次 404 / 未取回）。
- Wargame Fandom · Gameplay（搜索索引 2026-12-22，https://wargame.fandom.com/wiki/Gameplay）：Economy 段「…Victory points and requisition points are shared so deploying more troops will increase time to victory. Required points for victory decrease over time…」。
- Steam《Victory conditions doubt》（https://steamcommunity.com/app/251060/discussions/0/2592234299549147691，搜索摘要 2026-12-22）：Economy 的 money = victory progress、占区得钱、买单位扣钱；仅模式级旁证。
- TK3600《Wargame-Red-Dragon-modding-wiki · TK3600's cheat sheets》（https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets，同批 Not 档 2026-12-22 抓取 200）：AI 节只提 fuite_IAstrat / IA comportement；无本类。
- 2026-12-22 `web_search`：`TSequenceCondition_Or`、`TSequenceConditionInstance_Or`、`TSequenceCondition` `TIAGeneralStrategy`、`Strategie_IA_Eco`、`ECO_MODE Wargame Red Dragon`、`Wargame Red Dragon AI general strategy modding TSequenceCondition` 等——无本类专页 / 无枚举成员名 / 无字段语义；grep.app API 返回 429 / timeout。只找到上述模式级与 SD44 旁证。

### 12.3 方法与边界

- **只读**：`everything.ndfbin` 用 `core/ndf.py` / `core/ndf_explore.py` 解析（Model），对所有 126,019 个对象的所有属性递归读取引用（ObjectReference / List / MapList / Map）；没有改动 NDF、exe、其它类档案或任何其它仓库文件。脚本在 `%TEMP%\seqor\`，不是提交物。
- **EXPR 名**：独立解析 `EXPR` section 的 ReferenceTree（与 Not 档 `expr_names*.py` 同法），路径段是 `trans[token]`，不是 `TRAN[n]` 推断；本类无 import 字段，故 E-001/E-004 不改变结果。
- **计数口径**：「直接入度」= 全库对象属性直接引用 `#120516` 的边数；「树内出现」= 260 条 transition 的 Condition 根沿 And/Or/Not 递归后该 id 出现的总次数（每个 transition 最多计一次该 id）；「在用」= 该 transition id 至少被一个 `TIAGeneralStrategy.TransitionList` 引用（210 条）；「策略」= 该 transition 所在策略的集合。两种口径不要混。
- **重算差异**：本档的所有数字与 Not 档一致（#120516 1 个、直接入度 3、5 次出现 / 5 条 transition）；本档新增的是 Or 自身完整档案、EXPR 名语义、状态机位置与实验规格。上游说「2 个」的若指对象数则是把 `TModuleSelectorCondition_OR` 混进来了。

---

## 附录 A · Or 子树全字段（按对象）

| 对象 | 类型 | 全部属性（原样值） | EXPR 名 |
|---:|---|---|---|
| **120516** | TSequenceCondition_Or | Condition1 → 120657；Condition2 → 120658 | `Condition_Disavantage_To_Advantage_ECO_MODE` |
| 120657 | TSequenceCondition_Compare | Value1=[13]；Value2=[14]；Operator=2；Multiplicator=1.0 | `Condition_TimeToWinAdvantage_ECO_MODE` |
| 120658 | TSequenceCondition_And | Condition1 → 120889；Condition2 → 120890 | `Condition_SameTimeToWin_And_MoneyAtEndAdvantage_ECO_MODE` |
| 120889 | TSequenceCondition_Compare | Value1=[14]；Value2=[13]；Operator=1；Multiplicator=1.0 | `Condition_SameTimeToWin_ECO_MODE` |
| 120890 | TSequenceCondition_Compare | Value1=[15]；Value2=[16]；Operator=3；Multiplicator=1.0 | `Condition_MoneyAtEndAdvantage_ECO_MODE` |

## 附录 B · 5 条含 Or 的在用 transition（速查）

| transition | 槽 | EXPR | Origine → Destination | Or 位置 |
|---:|---:|---|---|---|
| 120269 | 4 | `Transition_Advantage_ECO_MODE` | 120515 → 120517 | 根 |
| 120270 | 5 | `Transition_Advantage_From_Rush_ECO_MODE` | 120518 → 120517 | 根 |
| 120271 | 6 | `Transition_DisavantageRush_ECO_MODE` | 120517 → 120518 | And #120519.C1 → Not #120520 → Or |
| 120272 | 7 | `Transition_Disavantage_ECO_MODE` | 120517 → 120515 | Not #120520 → Or |
| 120273 | 8 | `Transition_DisavantageToRush_ECO_MODE` | 120515 → 120518 | 同 #120271（共用 And / Not / Or） |

## 附录 C · 与上游/邻档的接口

- **Compare 档**：本档建议把 13–16 记为「13/14 = TimeToWin 成对、15/16 = MoneyAtEnd 成对」的命名证据（原 Compare §5.4 / §7 还写着可能是四个状态量）；op1 的两处（#120889、#120660）与「相等 / 无点」相符。请 lead 复核后回填 Compare 档，本档不修改它的文件。
- **Not 档（#120520）**：本档核对 Or 的 5 次出现（root 2 + nested 3）与其 3 条 Not 覆盖一致；#120520 的单槽 `Condition` 直接指向本类 #120516，因此改 Or 子树也会改 Not 路径。
- **And 档（#120658 / #120519）**：#120658 的唯一父是 Or #120516.Condition2；#120519 是 Or 的间接父（And #120519.Condition1 = Not #120520 → Or）。两者与 Or 共享 5 条 / 2 条。
- **TIAGeneralStrategy / Transition 档**：#119950 的配置入口是 #119925 IAStrategyConfiguration{0}{3}[0]；Or root 2 条；#119950 的 10 条边 / 5 个生成器 / 10 条全可达与它们的统计一致。
