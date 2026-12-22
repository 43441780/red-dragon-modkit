# TSequenceCondition_Not · 序列条件·非（AI 通用策略转移条件树的一元 NOT）（深度档案）

> 状态：`needs_test`（结构 / 计数 / 引用 / EXPR 名已全量复核；运行时语义未测） · 置信度：**推测**（结构 = 确定；布尔取反 = 强推断，未实测） · 作者：`deep-seqnot` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性定义）只读重算；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读字符串；`archive/shelved/reverse_engineering/re_rtti.txt`；仓内文档；社区 / 网络检索。
> **没有启动游戏；tests 全部是待执行的实验规格（not_run）；未改动 NDF 或其它仓库文件。**

---

## 0. 一句话

`TSequenceCondition_Not` 是 AI 通用策略（`TIAGeneralStrategy`）状态转移条件树里的**一元逻辑 NOT 内部节点**：唯一属性 `Condition` 引用一个 `TSequenceConditionDescriptor` 子条件并把它取反。全库 **2 个**对象：**#120520 在用**（`Not(Or(Compare,And(Compare,Compare)))`，策略 #119950 的 3 条 transition 的条件树，出现 3 次 = 1 次根 + 2 次 `And.Condition1`），**#121062 只在不可达分支**（`Not(Compare{5,6,op4,1.2})`，挂在 0 入边的 #121064.Condition2 下，0 条树可达）。3 条直接入边（transition.Condition 1 + And.Condition1 1 + And.Condition2 1），2 条出引用（Or 1、Compare 1），0 自环，全条件图无环。不挂任何单位（T-34 BFS 295 对象 0 命中）。

- 结构、计数、类型、引用、EXPR 名：**确定**（2026-12-22 对 everything.ndfbin 只读全量重算；与 schema_reference、UNIT_SCHEMA、RTTI、EXE 字符串、同族深档逐项一致）。
- 「Not = 布尔取反」：**强推测**。证据 = 类名 `Not` + 唯一单输入槽 `Condition` + EXE RTTI 运行时类 `TSequenceConditionInstance_Not`（`re_rtti.txt` L12142）+ 作者 EXPR 导出名成对相反（#120520 `Condition_Advantage_To_Disavantage__ECO_MODE` 对 #120516 `Condition_Disavantage_To_Advantage_ECO_MODE`；#121062 `Condition_avantage_ennemi` 对 #121061 `Condition_avantage_IA`）。**没有官方文档、没有反编译、没有实测**。
- **不挂任何单位**：从 T-34-85M #19914 沿引用 BFS 295 个对象，0 个 `TSequenceCondition_*`；`data/editor/project.json` 里 0 个本类 / 策略对象。单位级的 AI 模块是 `TIAStratModuleDescriptor`，与本类没有任何引用边。

---

## 1. 它做什么：条件树里的 NOT 内部节点

### 1.1 对象图里的位置

在用样本 **#120520**（策略 #119950，根是 #120272；同一对象也被 #120519 的 Condition1 用）：

```text
TIAGeneralStrategy #119950  (EXPR: Strategie_IA_Eco)
  └─ TransitionList[8] → TIAGeneralStrategyTransition #120272  (Transition_Disavantage_ECO_MODE)
        ├─ Origine      → TSequenceGeneratorDescriptor_Wargame #120517 (Phase_advantage_ECO_MODE)
        ├─ Destination  → TSequenceGeneratorDescriptor_Wargame #120515 (Phase_disavantage_ECO_MODE)
        └─ Condition    → TSequenceCondition_Not #120520  (Condition_Advantage_To_Disavantage__ECO_MODE)
                             └─ Condition → TSequenceCondition_Or #120516  (Condition_Disavantage_To_Advantage_ECO_MODE)
                                              ├─ Condition1 → TSequenceCondition_Compare #120657
                                              │                 Value1=[13] Value2=[14] Operator=2 Multiplicator=1.0
                                              └─ Condition2 → TSequenceCondition_And #120658
                                                                ├─ Condition1 → TSequenceCondition_Compare #120889
                                                                │                 Value1=[14] Value2=[13] Operator=1 Multiplicator=1.0
                                                                └─ Condition2 → TSequenceCondition_Compare #120890
                                                                                  Value1=[15] Value2=[16] Operator=3 Multiplicator=1.0
```

同一条 #120520，也出现在 #120271 / #120273 的树里（它们共用 And #120519，Not 是 `Condition1`）：

```text
TIAGeneralStrategyTransition #120271  (Transition_DisavantageRush_ECO_MODE; 120517 → 120518)
  └─ Condition → TSequenceCondition_And #120519  (Condition_Advantage_To_Disavantage_Rush_ECO_MODE)
                   ├─ Condition1 → TSequenceCondition_Not #120520  （同一个 Not！）
                   └─ Condition2 → TSequenceCondition_Compare #120660
                                     Value1=[9] Value2=∅ Operator=1 Multiplicator=1.0
                                     (EXPR: Condition_No_Point_Left_On_Map_ECO)
```

- **它是什么**：`TSequenceCondition_Not` 是 `IAStrat` 条件树的复合节点，只声明一个 `Condition`（`ObjectReference`；schema 属性 id **1890**；RTTI 属性类型 `refptr<TSequenceConditionDescriptor>`，`re_rtti.txt` L12118–12121 / L12131）。条件树里的 7 个具体类（Compare / Phase / Wait / CmdInDeck / And / Or / Not）都派生自 `TSequenceConditionDescriptor`。类名 `Not` + 一个输入槽 + 运行时类 `TSequenceConditionInstance_Not` → 读作**把子条件取反的布尔 NOT**。
- **它在数据里的份量**：2 个对象（195 个条件对象的 1.0%）；260 条 transition 的条件树里 Not 节点出现 **3 次**（435 个树内节点出现的 0.7%），全部来自 #120520；#121062 0 次。**1/260 条 transition 的 Condition 根是 Not**（#120272；在用 210 条里也是 1 条）；3/260 条树含 Not（在用 3/210）。
- **运行时线索**：RTTI 同族有 `TSequenceConditionInstance`、`_And`、`_Not`（L12142）、`_Or`、`_Wait`（L12151–12152）；**没有** `Instance_Compare` / `Instance_Phase` / `Instance_CmdInDeck`。这支持「Not 是独立运行时复合节点」的读法，但没有函数级代码 / 文档证实它怎样求值（§9）。它不是脚本系统，是 NDF 数据对象。

### 1.2 条件类家族（同批 7 个具体类）

| 类 | 对象数 | 声明属性 | 在树里的位置 |
|---|---:|---|---|
| `TSequenceCondition_Compare` | 103 | Value1, Value2, Operator, Multiplicator, AddToValue1, AddToValue2 | 叶 |
| `TSequenceCondition_Phase` | 38 | PhaseType（38/38 = 2） | 叶；只作 transition 根（40 条根边），0 条被 And/Or/Not 引用 |
| `TSequenceCondition_Wait` | 16 | Time（1–360） | 叶；最常被 And 引用（21 槽 / 9 个对象） |
| `TSequenceCondition_CmdInDeck` | 1 | （无属性，#120665） | 叶；只作 #120533.Condition2 |
| `TSequenceCondition_And` | 34 | Condition1, Condition2 | 内部节点 |
| `TSequenceCondition_Or` | 1 | Condition1, Condition2 | 内部节点；全库唯一 #120516 |
| **`TSequenceCondition_Not`** | **2** | **Condition** | **内部节点（本类）；#120520（在用）、#121062（死）** |
| `TSequenceConditionDescriptor` | — | RTTI 里的基类名（L12054） | NDF 375 类里没有它，只有 7 个具体类 |

- **Not 的直接父槽只有三种**：`TIAGeneralStrategyTransition.Condition`（1 条，#120272→#120520）、`TSequenceCondition_And.Condition1`（1 条，#120519→#120520）、`TSequenceCondition_And.Condition2`（1 条，#121064→#121062）。全库递归扫描无其它类 / 字段 / 脚本引用它。
- **Not 的孩子只用过 2 种**：`TSequenceCondition_Or`（1 条，#120520→#120516）、`TSequenceCondition_Compare`（1 条，#121062→#121061）。**没有** And / Wait / Phase / CmdInDeck / Not 作 Not 孩子的原版样本（类型上层都是同一个基类，≠ 实测可用）。
- **容易混淆的邻居（无关）**：`TModuleSelectorCondition_*`（模块选择器条件，例如 `TModuleSelectorCondition_OR` 有 2 个对象——**不是**本类的 Or）；`TIAStratModuleDescriptor`（单位级 AI 偏好，78 个）；`TSequenceGeneratorDescriptor_Wargame`（状态自身，出边的目的地）；`TMacroActionDescriptor_*`（生成器里的宏动作）。

> **纠正一个数字**：`TSequenceCondition_Or` 全库只有 **1** 个对象 `#120516`（schema_reference 也是 objects=1）。有 **2** 个对象的是 `TModuleSelectorCondition_OR`（另一族，124 号类），别把两者混写。

### 1.3 它不在单位 / T-34 链里

- 从 `Unit_T34_85M` #19914 沿 `ObjectReference` / `List` / `MapList` 递归 BFS：**295 个对象，0 个 `TSequenceCondition_Not`，0 个 `TSequenceCondition_*`，0 个 `TIAGeneralStrategy*`**。
- `data/editor/project.json`：`TSequenceCondition_Not` / `TSequenceCondition` / `TIAGeneralStrategy` / `TSequenceGeneratorDescriptor` 各 **0** 次 —— `/unit` 看不到它。
- 全库所有指向本类的边，owner 只有 `TIAGeneralStrategyTransition` / `TSequenceCondition_And` 两类（§3.2）；不存在从 `TUnite*` / module 指向它的边。
- 上游入口是 `TIAGeneralStrategy.TransitionList`（§4）；要编辑它必须从策略对象 / 表编辑器 / 直接操作 NDF 层进入。

---

## 2. 全库数据画像（只读重算，2026-12-22）

### 2.1 两个实例

| id | top | EXPR 导出名（`$/GFX/Everything/` 后） | Condition → | 形状 | 状态 |
|---:|---|---|---|---|---|
| **120520** | True | `Condition_Advantage_To_Disavantage__ECO_MODE` | `Or #120516` | `Not(Or(Compare,And(Compare,Compare)))` | **在用**（3 条 transition，出现 3 次） |
| **121062** | True | `Condition_avantage_ennemi` | `Compare #121061` | `Not(Compare)` | **死**（0 条树可达） |

- 两个实例都 `top=True`，都有 EXPR 路径（2/2），**都没有 `ClassNameForDebug`**（无法按名字 find，只能按 id / EXPR 名）。
- id 范围 120520–121062；class index **345**；无第三属性。
- `top=True` 只是导出/顶层标志：**#121062 也 top，却 0 次出现在任何条件树** → top ≠ 生效。

### 2.2 声明属性：只有 1 个，2/2 全填

`data/reports/schema_reference.json` L28531–28549 的 `TSequenceCondition_Not` 条目：objects=2，唯一属性 `Condition`（ObjectReference，used 2 / total 2 / fill 1.0，samples → `TSequenceCondition_Or`、`TSequenceCondition_Compare`）。NDF 的 class_id 345 也只有这一条 Property（id **1890**）。`docs/UNIT_SCHEMA.md:489` 的表格行：`TSequenceCondition_Not | 2 | 1 | Condition`。

| 属性 | prop_id | schema 类型 | 填充（used/2） | 观测到的实际形态 |
|---|---:|---|---:|---|
| `Condition` | 1890 | `ObjectReference` | **2**（100%） | #120520 → `TSequenceCondition_Or` #120516；#121062 → `TSequenceCondition_Compare` #121061。2 个不同目标（Or 1、Compare 1） |
| （无其它） | — | — | — | 2 个对象都只写这 1 个属性；无 `Condition1`/`Condition2` / 标量 / 字符串 |

- 类型是弱类型 ObjectReference，但 RTTI 的 field traits 明确写 `refptr<TSequenceConditionDescriptor>`（`re_rtti.txt` L12118–12121 与 L12131），不是任意对象。
- 该类的 `Condition` 与 `TIAGeneralStrategyTransition.Condition` 同名但不是同一个属性（不同 class、不同 prop_id）。

### 2.3 两个实例的子树

**#120520（6 节点，深度 4）**

```text
Not #120520
  Condition → Or #120516
                Condition1 → Compare #120657  {Value1=[13], Value2=[14], Operator=2, Multiplicator=1.0}
                Condition2 → And #120658
                              Condition1 → Compare #120889  {Value1=[14], Value2=[13], Operator=1, Multiplicator=1.0}
                              Condition2 → Compare #120890  {Value1=[15], Value2=[16], Operator=3, Multiplicator=1.0}
```

**#121062（2 节点，深度 2）**

```text
Not #121062
  Condition → Compare #121061  {Value1=[5], Value2=[6], Operator=4, Multiplicator=1.2}
```

（Operator / Value 枚举的语义未定，见 `TSequenceCondition_Compare` 深档。）

---

## 3. 引用关系

### 3.1 出边（2 槽 → 2 个不同目标）

- `#120520.Condition → TSequenceCondition_Or #120516`
- `#121062.Condition → TSequenceCondition_Compare #121061`
- 每个目标只被 1 个 Not 引用；无重复、无自环。
- 直接引用之外，Not 子树里其余对象（作为「间接影响面」）：#120516 的子节点 #120657 / #120658 / #120889 / #120890（#120520 的 6 节点子树）；#121061（#121062 的 2 节点子树）。

### 3.2 入边（3 条 / 3 个不同 owner / 2 个目标）

| owner | owner 类 | 槽 | → 目标 | 状态 |
|---|---|---|---|---:|
| #120272 | `TIAGeneralStrategyTransition` | `Condition` | #120520 | 在用（strategy #119950） |
| #120519 | `TSequenceCondition_And` | `Condition1` | #120520 | 在用（#120271 / #120273 共用） |
| #121064 | `TSequenceCondition_And` | `Condition2` | #121062 | **死**（#121064 0 入边） |

- 直接入度：**#120520 = 2**（#120272.Condition、#120519.Condition1）；**#121062 = 1**（#121064.Condition2）。没有同一 owner 重复引用同一个 Not；0 自环；全 195 个条件对象引用图 DFS **无环**。
- 对全库 126,019 个对象的所有 `ObjectReference` / `List` / `MapList` 递归扫描：指向 Not 的边只有这 3 条，**没有别的类 / 属性 / 脚本**引用它。
- 直接入边 **3**；其中「能在 260 条 transition 树里走到」的只有 2 条（#120272、#120519）——它们汇总成 3 条在用 transition 的出现（§3.3）。

### 3.3 树内出现（260 条 transition 全展开）

| 指标 | 数值 |
|---|---:|
| 条件对象总数 | 195 |
| 在任意 transition 树里出现过的条件对象 | 185 |
| 在**在用** transition 树里出现过的条件对象 | 169 |
| transition 总数 / 在用 / 孤儿 | 260 / **210** / 50 |
| strategies 总数 / 有 TransitionList | 41 / 40 |
| Not 节点出现（全 260 / 在用 210） | **3 / 3**（全是 #120520） |
| 其中根位置 / 嵌套位置 | **1 / 2** |
| 含 Not 的不同 transition | **3**：#120271、#120272、#120273（全部在用，全属 #119950） |
| 含 Not 的不同策略 | **1**：#119950 |
| #121062 的出现次数 | **0** |
| 根类分布（全 260） | Compare 159、And 49、Phase 40、Wait 9、Or 2、**Not 1** |
| 根类分布（在用 210） | Compare 127、And 35、Phase 39、Wait 6、Or 2、**Not 1** |

- 全 260 条 transition 的树内节点出现合计 435（在用 335）；Not 的 3 次是「#120271 的树 + #120272 的树 + #120273 的树」各 1 次。
- **位置**：#120272 的 Condition 根就是 #120520；#120271 与 #120273 的 Condition 根是 And #120519，Not 是它的 Condition1（两条 transition 共用这个 And）。
- **直接入度 ≠ 影响半径**：#120520 直接入度 2，却经 #120519 覆盖 3 条 transition；它的孩子 **#120516 直接入度 3**（#120269.Condition、#120270.Condition、#120520.Condition）→ 覆盖 **5** 条在用 transition（#120269–#120273）。#120519 与 #120660 各 2 次；#120657 / #120658 / #120889 / #120890 各 5 次。

### 3.4 共享 / 克隆要点

| 对象 | 类 | 树内出现 | 直接入度 | 直接 owner | 说明 |
|---|---:|---:|---:|---|---|
| **120520** | Not | 3 | **2** | 120272.Condition、120519.Condition1 | 本类在用对象；改它的 Condition → 3 条 transition 变 |
| **120516** | Or | 5 | **3** | 120269.Condition、120270.Condition、120520.Condition | 全库唯一 Or；也是 Not 孩子；改它的子树 → 5 条 transition 变 |
| 120657 | Compare | 5 | 1 | 120516.Condition1 | 在 #120516 子树里 → 5 条 |
| 120658 | And | 5 | 1 | 120516.Condition2 | 同上 |
| 120889 | Compare | 5 | 1 | 120658.Condition1 | 同上 |
| 120890 | Compare | 5 | 1 | 120658.Condition2 | 同上 |
| 120519 | And | 2 | 2 | 120271.Condition、120273.Condition | 两条用同一个 And（Not C1 + Compare #120660 C2） |
| 120660 | Compare | 2 | 1 | 120519.Condition2 | And 的另一半（`Condition_No_Point_Left_On_Map_ECO`） |
| 121062 | Not | **0** | 1 | 121064.Condition2 | 死对象 |
| 121061 | Compare | **0** | 2 | 121062.Condition、121063.Condition2 | 两个 owner 都死 |
| 121060 | And | 1 | 3 | 121063.C1、121064.C1、121067.Condition | 经 #121067 出现 1 次（#121068 不在任何 TIAS 列表） |
| 121063 / 121064 | And | **0** | **0** | — | 0 入边；capture_capture / capture_attaque 变体 |

**克隆规则**：改 #120520.Condition → 至少克隆 #120519 与 #120272 两个 owner 并重指其 C1 / Condition，且只克隆 transition 不够（#120519 被 2 条 transition 用，#120520 被 2 个 owner 用）；改 #120516 或它的叶子 → 还要克隆 #120269/#120270 两条以它为根的 transition。**只克隆 Not 而不改父指针 = 没改；只克隆父节点不克隆孩子仍会串到共享孩子**。

---

## 4. 在用样本：#120520 与 #119950

### 4.1 #119950 是什么

- `TIAGeneralStrategy #119950`（`TransitionList` 共 10 条，`FirstGenerator` #120264，5 个不同生成器节点，5 个都从 FirstGenerator 可达）。
- **EXPR 导出名 `Strategie_IA_Eco`**。`StrategyName` hash 1817195111376 与另外 8 个策略共用（119927/119932/119937/119942/119952/119953/119954/119955），按 `.dic` 显示为「AI Defense Progressive」——同名不代表同图；**按 EXPR 名 `Strategie_IA_Eco` 区分**。
- 选择入口：`TIASkirmishList #119925.IAStrategyConfiguration` → `mapType 0` → `victory 3` → `[119950]`（一个槽）。119950 的 10 条 transition 全部只属于它（无策略共享，连那 11 条被两策略共用的 transition 都不在其中）。
- 5 个生成器：120264 `Phase_Deploiement_ECO_MODE`、120513 `Phase_Deploiement_SpendMoney_ECO_MODE`、120515 `Phase_disavantage_ECO_MODE`、120517 `Phase_advantage_ECO_MODE`、120518 `Phase_disavantage_Rush_ECO_MODE`。

### 4.2 3 条含 Not 的 transition（都在 #119950）

| transition | EXPR 名 | Origine → Destination | Condition 根 | Not 的位置 |
|---:|---|---|---|---|
| **120271** | `Transition_DisavantageRush_ECO_MODE` | 120517 `Phase_advantage` → 120518 `Phase_disavantage_Rush` | And #120519 | **Condition1** |
| **120272** | `Transition_Disavantage_ECO_MODE` | 120517 `Phase_advantage` → 120515 `Phase_disavantage` | **Not #120520** | **根** |
| **120273** | `Transition_DisavantageToRush_ECO_MODE` | 120515 `Phase_disavantage` → 120518 `Phase_disavantage_Rush` | And #120519 | **Condition1** |

- #120271 / #120273 的 And #120519 = `And(Not #120520, Compare #120660 {Value1=[9], Value2 缺省, Operator=1, Multiplicator=1.0})`；#120660 的 EXPR 名是 `Condition_No_Point_Left_On_Map_ECO`。
- #120519 的 EXPR 名 `Condition_Advantage_To_Disavantage_Rush_ECO_MODE`；#120520 的 `Condition_Advantage_To_Disavantage__ECO_MODE`（注意两个下划线）。
- #120269（`Transition_Advantage_ECO_MODE`, 120515→120517）与 #120270（`Transition_Advantage_From_Rush_ECO_MODE`, 120518→120517）的 Condition 根直接是 Or #120516——**Not #120520 的孩子**。所以 #120516 是「被 Not 否定」与「被单独当条件」两种用法共享的；这正是 #120516 覆盖 5 条在用 transition 的原因。

### 4.3 EXPR 名给出的语义线索

`EXPR` section 的路径名（`$/GFX/Everything/...`）是作者导出名，不是本地化文本，但语义配对非常清楚：

| 对象 | 类 | EXPR 名 | 含义（直译） |
|---:|---|---|---|
| 120520 | Not | `Condition_Advantage_To_Disavantage__ECO_MODE` | 优势→劣势 |
| 120516 | Or（#120520 的孩子） | `Condition_Disavantage_To_Advantage_ECO_MODE` | 劣势→优势 |
| 120519 | And | `Condition_Advantage_To_Disavantage_Rush_ECO_MODE` | 优势→劣势（Rush） |
| 120660 | Compare | `Condition_No_Point_Left_On_Map_ECO` | 地图上已无点 |
| 120657 | Compare | `Condition_TimeToWinAdvantage_ECO_MODE` | 时间胜势 |
| 120658 | And | `Condition_SameTimeToWin_And_MoneyAtEndAdvantage_ECO_MODE` | 同时胜 + 终局金钱优势 |
| 120889 | Compare | `Condition_SameTimeToWin_ECO_MODE` | 同时胜 |
| 120890 | Compare | `Condition_MoneyAtEndAdvantage_ECO_MODE` | 终局金钱优势 |
| 121062 | Not | `Condition_avantage_ennemi` | 敌方优势 |
| 121061 | Compare | `Condition_avantage_IA` | AI 优势 |

- 作者把「劣势→优势」的否定写成「优势→劣势」——`Not(Or(TimeToWinAdvantage, SameTimeToWin ∧ MoneyAtEndAdvantage))` 的意图就是「优势正在转向劣势」。
- `Condition_avantage_ennemi`（敌方优势）是 `Not(Condition_avantage_IA)`（非 AI 优势）——另一处「自然语言的相反」配对。

### 4.4 它所在的互补回路

在 #119950 里同时有：

```text
120515 Phase_disavantage --(Or #120516)--> 120517 Phase_advantage        [#120269]
120517 Phase_advantage --(Not #120520 → Or #120516)--> 120515 Phase_disavantage   [#120272]
120517 Phase_advantage --(And(Not #120520, NoPointLeft #120660))--> 120518 Phase_disavantage_Rush  [#120271]
120515 Phase_disavantage --(And(Not #120520, NoPointLeft #120660))--> 120518 Phase_disavantage_Rush  [#120273]
```

两个方向共用同一个 Or 谓词：`Or` 真 → 120515→120517；`Not(Or)` 真 → 120517→120515。这**形似**互补的布尔用法（NOT 的意图），但「是否按真值取反、是否同时成立、TransitionList 的顺序/短路」都**没有实测**（NOT-T1）。

---

## 5. 死样本：#121062 与 #121063 / #121064

`#121062` 的 `Condition` 是 `Compare #121061`，唯一 owner 是 `#121064.Condition2`——而 #121064 **没有任何入边**。附近的完整图景：

```text
#121068 TIAGeneralStrategy  Strategie_IA_mode_conquete  (0 入边，不在任何 TIAS 列表/配置)
  TransitionList = [121065, 121066, 121067]
  121065 Transition_Deploy_Neutre_conquete  121054 Phase_Deploiement_conquete → 121055 Phase_neutre_conquete
         Condition = Phase #120324
  121066 Transition_Neutre_Capture_conquete  121055 → 121056 Phase_capture_conquete
         Condition = Wait #121058 {Time=180, timer_boucle}
  121067 Transition_Capture_Capture_conquete 121056 → 121056
         Condition = And #121060  (condition_suite_capture)
               ├─ Condition1 → Wait #121058 {Time=180}
               └─ Condition2 → Compare #121059 {Value1=[2], Operator=4, Multiplicator=1.0, AddToValue2=600.0}
                                (EXPR: Condition_argent_sup_600)

（以下 3 个 0 入边、0 次出现的对象——准备好了但没接进任何 transition）
  121063 And  (condition_capture_capture)
         ├─ Condition1 → #121060   （与 121067 的 And 是同一个对象）
         └─ Condition2 → Compare #121061 (Condition_avantage_IA)
  121064 And  (condition_capture_attaque)
         ├─ Condition1 → #121060
         └─ Condition2 → Not #121062 (Condition_avantage_ennemi)
                              └─ Condition → Compare #121061 (与 121063.Condition2 同一个 Compare 对象)
```

- **0 次出现**：#121061、#121062、#121063、#121064 都在 260 条 transition 的任何树里找不到（也是全库 10 个从未出现在任何树里的条件对象之一：#121037、#121038、#121057、#121061、#121062、#121063、#121064、#121188、#121189、#121255）。
- **#121060 是活的**：它还被 transition #121067 直接作根（1 次出现）；#121063 / #121064 虽引用它但本身不可达。
- **#121068 不在任何 TIAS 列表/配置（0 入边）**：41 个策略里的 11 个 0 入边之一；其 StrategyName hash 58918822541199 在 21 语言 3,575 个 `.dic` 里也没有条目。因此即使 #121063/#121064 接上，还可能受「策略是否被选中」限制。
- **推测的意图**：#121063 的 `condition_capture_capture`（AI 优势）对上 #121067 的 `Transition_Capture_Capture_conquete`；#121064 的 `condition_capture_attaque`（敌方优势 = Not AI 优势）像是为「Capture→Attack」准备的条件——但当前 #121068 的 TransitionList 里并没有指向 Attack 生成器的边。像旧数据 / 未完成设计。**别把它当当前生效的 AI 行为**，也别擅自「修好」（NOT-T5 是接线实验）。

---

## 6. 语义 = 布尔 NOT：证据与不确定性

**支持（强）**

1. 类名 `TSequenceCondition_Not`；RTTI 同族有 `TSequenceConditionInstance_Not`（`re_rtti.txt` L12142）——独立的运行时实例类。
2. 唯一属性 `Condition`（单输入），没有第二槽；与 And/Or 的 Condition1/Condition2 明显不同。
3. EXPR 名成对相反（§4.3）：#120520 对 #120516 `...Disavantage_To_Advantage...`；#121062 `avantage_ennemi` 对 #121061 `avantage_IA`。
4. 数据布局：同一节点既作根（#120272）又作 And 的 C1（#120271/#120273）；#120272 与 #120269 构成「Or / Not(Or)」互补回路。

**不支持 / 未知**

- **无**官方文档、反编译、实测。EXE 里只有类名字符串和 RTTI / 字段块，没有可读的求值代码（未反编译）。
- 求值频率、缓存、短路、与子条件计时（Wait）的交互都是**未知**。
- 无原版样本的孩子类型（Wait / Phase / CmdInDeck / And / Not）能否用、成环是否被 loader 拦、缺 Condition 的默认行为——全部未知。

**结论**：本档把「布尔 NOT」记为**强推测**，`status=needs_test`；在真正跑到 NOT-T1/T2 之前，不要把它写成已证事实。

---

## 7. 怎么用 / 怎么改

### 7.1 定位（不在 `/unit`）

表编辑器 / NDF 对象层：

```text
TIAGeneralStrategy (41 个；40 个有 TransitionList)
  → TransitionList[i] → TIAGeneralStrategyTransition
    → Condition → [ And.Condition1/2 | Or.Condition1/2 | Not.Condition ]*
      → 叶：Compare / Phase / Wait / CmdInDeck
```

- T-34 BFS 295 个对象 0 命中；`data/editor/project.json` 0 次；`/unit` 看不到它。
- 要改的单位级 AI（`TIAStratModuleDescriptor`）与这里无关。
- 用 id / EXPR 名找对象：120520（`Condition_Advantage_To_Disavantage__ECO_MODE`）、121062（`Condition_avantage_ennemi`）。

### 7.2 模板

- 在用：**#120520** → `Not(Or(Compare #120657 {13,14,op2}, And(Compare #120889 {14,13,op1}, Compare #120890 {15,16,op3})))`。
- 最简：**#121062** → `Not(Compare #121061 {5,6,op4,mul1.2})`（死数据，只当结构）。
- 只当结构模板；Compare 的 Value1/Value2 枚举与 Operator 语义未定（见 Compare 档）；不要照抄数值当「正确的比较」。

### 7.3 克隆顺序（共享很重）

1. 克隆目标 transition（#120271 / #120272 / #120273），并克隆路径上每个节点：`#120519`（若经过 And）、`#120520`、孩子 `#120516` / `#120657` / `#120658` / `#120889` / `#120890`（或 #121061）。
2. 把父指针改到克隆：`#120519.Condition1` → 克隆 Not；`transition.Condition` → 克隆根（#120272 直接指克隆 Not；#120271/#120273 指克隆 And）。
3. **不要**只克隆 Not 而不改父指针（等于没改）；**不要**只克隆父而不克隆孩子（孩子仍共享 → 改孩子影响原版）；**不要**直接原地改 #120520 / #120516 / 任一 Compare 叶（见 §3.4 半径）。
4. 如果还要换生成器 / 改 GeneratorList，还要克隆 `TSequenceGeneratorDescriptor_Wargame` 与其中的 `TMacroActionDescriptor_*` / `TPoolModel`（见 TIAGeneralStrategy 档）。

### 7.4 改字段

- 只有一个可改字段 `Condition`（ObjectReference，pid 1890）：写入另一个**条件对象**（`TSequenceCondition_*`）的引用；建议先克隆目标。
- **不要**写 `Condition1` / `Condition2`（未声明）；不要写标量 / 字符串 / 列表；不要指向非条件对象。
- 原版孩子只有 `Or` 和 `Compare`。要用 Not 包 `And` / `Wait` / `Phase` / `CmdInDeck` / `Not` 属于未验证范围（NOT-T4）。
- 要让「非(A 且 B)」：Not.Condition → And 对象；原版示范 Not(Or(...))。双非（Not 包 Not）没有原版样本，未测。
- 别制造环（Condition 指向自己/祖先）；原版图无环。loader 是否拦截未知。

### 7.5 让它生效

- #119950 通过 `TIASkirmishList #119925` 的 `IAStrategyConfiguration`（mapType 0, victory 3 → `[119950]`）被选中。克隆 #119950 后要让克隆被选中，需改列表入口（见 TIAGeneralStrategy 档）或做独立 mod 覆写原 id。
- #119950 的 10 条 transition 都只属于它 → 改父指针不需要克隆别的策略；但共享的 #120520/#120519/#120516 与叶子必须按 §7.3 克隆。
- #121068 没在任何 TIAS 列表里 → 想测试 #121062 的 Not(Compare) 需要先把 #121068 接到可用的选择入口（NOT-T5），否则改了也看不到。

---

## 8. 坑（速查）

1. **单槽**：Not 只有 `Condition`；别写 `Condition1/2`，别拿 And/Or 的两槽模板套。
2. **共享半径 ≠ 直接入度**：#120520 直接入度 2 → 3 条 transition；#120516 直接入度 3 → 5 条 transition；改叶子（#120657 等）同样 5 条。先克隆整条路径。
3. **死数据不是样本**：#121062 0 次出现（父 #121064 0 入边）；#121061/#121063/#121064 也是。别按它们推当前行为；#121068 还是 0 入边策略。
4. **`top=True` ≠ 生效**：#121062 也 top、也有 EXPR 名，却完全不可达。
5. **别把 Or 的数量记成 2**：`TSequenceCondition_Or` 只有 1 个 #120516；`TModuleSelectorCondition_OR` 才有 2 个（另一族，别混）。
6. **孩子类型没测过**：原版 Not 的孩子只出现 Or / Compare；其它 5 个类（含 Not）作孩子没有样本、未验证。
7. **别拍脑袋写取反**：NOT 语义是强推断（类名 + Instance_Not + EXPR 名），无文档无实测；求值频率、短路、循环、缺 Condition 的行为全部未知。
8. **别把这个类挂到单位/模块**：IAStrat 全局策略层对象；T-34 BFS 0 命中；单位级 AI 是 TIAStratModuleDescriptor。
9. **别把 Not 写进 TransitionList**：那里只接受 `TIAGeneralStrategyTransition`；Not 只能出现在 `.Condition` 或 And/Or/Not 的 Condition 槽。
10. **两个 Not 都没有 ClassNameForDebug**：只能靠 id / EXPR 名。
11. **EXPR 名是作者命名线索**，不是官方语义 / 不是本地化文本。
12. **StrategyName 不可当唯一身份**：1817195111376 被 9 个策略共用（按 .dic 显示 AI Defense Progressive）；119950 的 EXPR 名是 `Strategie_IA_Eco`，按 id 定位。
13. **不要漏统计**：260 条 transition 全展开时 Not 出现 3 次；只算「root」会得到 1，只算「in-use」还是 3（3 条都在用）——别把 #121062 算进去。
14. **`TSequenceCondition_Not` 的 `Condition` 目标也可能是共享对象**：#120516 同时是 2 条 transition 的 Condition 根；只克隆 Not 不克隆它 → 改它仍串 5 条。

---

## 9. 未知项与建议实验

### 9.1 未决问题（摘要；完整见 JSON `open_questions`，15 条）

- **语义/运行时**：Not 是否纯布尔 NOT、求值频率/缓存、是否每次 tick 重算子条件；根与嵌套是否等价；共享对象是否按实例缓存（尤其是子条件有状态时）。
- **边界**：缺 Condition / 非条件对象 / 自环或成环 / 其它子类（And/Wait/Phase/CmdInDeck/Not）作孩子——加载报错、永远假、永远真、崩溃？全未测。
- **作者意图**：#121062 / #121063 / #121064 为什么准备却不接？#121068 是否由教程/任务脚本按 EXPR 名引用？`ECO_MODE` 对应哪个模式（119950 在 mapType 0/victory 3 槽）？
- **RTTI**：为何只有 And/Not/Or/Wait 有 `Instance_*` 类？是否只有它们有独立运行时实现？
- **Counts**：`TSequenceCondition_Or` 只有 1 个（#120516）——上游笔记里的「OR 2」若是本类就是错的；2 个的是 `TModuleSelectorCondition_OR`。
- **枚举语义**：13/14、14/13、15/16、5/6 与 Operator 2/1/3/4 的含义依赖 Compare 深档 CMP-T5 等，未定。

### 9.2 建议实验（全部 `not_run`，由 lead 的统一测试通道执行；本档未启动游戏）

| id | 目的 | 做法摘要 | 判读 |
|---|---|---|---|
| `NOT-T1-boolean-inversion-loop` | NOT 是否真取反 | #119950 克隆：A 原样；B #120272 的 Condition 直连 #120516（去 Not）；C 双非（Not→Not→#120516）；D Not(Not(#120520))。记录 #120269⇄#120272 的触发时点 | A/C/D 为互补、B 去掉 Not 后同时成立（可能来回）→ NOT 成立 |
| `NOT-T2-phase-truth-table` | 已知会翻转的叶（Phase 2）做真值表 | #119926 的 #119957（Phase #120316）克隆；A=Phase2；B=Not(Phase2)；C=Not(Not(Phase2))；D=Not(Phase1)。看 #119956 何时切 #120317 | A 在部署末切；B 提前（Phase2 前为真）；C≈A；D 另样 → 取反 |
| `NOT-T3-clone-isolation` | 共享隔离与克隆正确性 | NDF 副本：只改 #120520.Condition → 应 3 条变；只改 #120516 的 Compare 叶 → 应 5 条变；正确克隆路径 → 只有克隆链变；只克隆 Not 不改父 / 只克隆父不克隆子 → 反例 | 影响集合符合 §3.4 → 共享模型/克隆法正确 |
| `NOT-T4-missing-illegal-and-cycles` | 边界与类型约束 | 克隆 #120520：删 Condition / 自指 / 指祖先成环 / 指非条件对象 / 指 Wait、Phase、CmdInDeck、And、Not | 加载失败→校验；能加载则记录真/假/忽略；哪些子类可用 |
| `NOT-T5-wire-dead-not-121062` | 验证死数据里的 Not(Compare) | #121068（并用 TIAS 入口让它可选）：#121067 的条件换成 #121063（AI 优势）vs #121064（Not→敌方优势）vs 单独 #121062；观察 Capture 态（#121056）的时长/切出 | C 与 B 相反 → Not 取反 + #121062 可用；相同 → 未求值 |
| `NOT-T6-demorgan-and-eval-frequency` | De Morgan / 求值时机（可选） | 由 #120272 的 Not(Or) 构造 And(Not #120657, Not #120658) 比较；再试 Not(Wait 180) vs Wait 180（依赖 WAIT-T1） | B 与 A 同 → 布尔取反对 Or 成立；看 Not(Wait) 是初真还是后真 |

> 静态题（无需游戏）：NOT-T3 的 NDF 副本影响集回读可以立刻做；它同时验证「直接入度 vs 树内出现」的计数。

---

## 10. 证据与来源

### 10.1 关键证据（数字可复核）

- DB：126,019 对象 / 375 类 / 1,996 属性；`TSequenceCondition_Not` class index **345**；id 120520、121062。
- 声明属性 1 个（`Condition`，pid 1890，ObjectReference），2/2 填；schema_reference L28531–28549；UNIT_SCHEMA:489。
- 两个对象都 top=True、有 EXPR 路径；无 ClassNameForDebug。
- 出引用 2 槽 → 2 个不同目标（Or #120516、Compare #121061）。
- 入边 3 / 3 owner / 2 目标：#120272.Condition、#120519.Condition1 → #120520；#121064.Condition2 → #121062。无重复 owner、0 自环、无环。
- 树内：Not 出现 3 次（全 #120520，全在用），3 条 transition（120271/120272/120273），1 个策略（119950）；根 1、嵌套 2；#121062 0 次。根类分布全 260：…Not 1；在用 210：…Not 1。
- 家族 195：Compare 103 / Phase 38 / Wait 16 / And 34 / Or 1 / Not 2 / CmdInDeck 1；185/195 条件对象在树中出现，169/195 用在用树；10 个从未出现（含 121062）。
- 共享：#120520 直接入度 2 → 3 条；#120516 直接入度 3 → 5 条；#120519 → 2 条；#120657/#120658/#120889/#120890 各 5 次；#120660 2 次。
- #119950 = `Strategie_IA_Eco`（STRATEGYNAME hash 1817195111376，9 个策略同名）；FirstGenerator 120264；TransitionList 10 条，5 节点全可达；入口 119925.IAStrategyConfiguration mapType0/victory3。
- EXPR 名：#120520 `Condition_Advantage_To_Disavantage__ECO_MODE`；#120516 `Condition_Disavantage_To_Advantage_ECO_MODE`；#120519 `Condition_Advantage_To_Disavantage_Rush_ECO_MODE`；#120660 `Condition_No_Point_Left_On_Map_ECO`；#121062 `Condition_avantage_ennemi`；#121061 `Condition_avantage_IA`。
- 死端：#121064 = And(#121060, #121062) 0 入边；#121063 = And(#121060, #121061) 0 入边；#121060 经 #121067 在用 1 次；#121068 `Strategie_IA_mode_conquete` 0 入边、不在任何 TIAS 列表。
- T-34 BFS 295 对象 0 命中；`data/editor/project.json` 0 次。
- RTTI：`re_rtti.txt` L12118–12121 / L12131（refptr<TSequenceConditionDescriptor> traits）、L12128–12129（transition / strategy）、L12140–12154（Instance_* / TSequenceCondition_*；Instance_Not L12142、Not L12144）。
- EXE 字符串：0x15f6020 `TSequenceCondition_Not` 字段块；0x15f61a0 `TSequenceCondition_Or`；0x1b73c80 `TSequenceConditionInstance_Not`；0x1b73cf8 附近 RTTI 名（未反编译）。
- 对账：TIAGeneralStrategyTransition 深档 root Not 1；Compare 深档 Not.Condition 1（#121062→#121061）；And 深档 C1 Not 1 / C2 Not 1；本档独立重算一致。**Or 只有 1 个 #120516。**

### 10.2 来源

- `docs/modules/DEEP_PLAN.md` §2（L29–L47 格式）；`docs/modules/DEEP_QA.md`（14 必填键 / key_fields 全覆盖 / tests 全 not_run）。
- `data/reports/schema_reference.json`：28531–28549（Not）、28184–28274（Compare）、28275–28309（And）、28029–28048（Wait）、27199–27250（TIAGeneralStrategy）、27394–27443（Transition）。
- `docs/UNIT_SCHEMA.md`:489 / :332 / :350 / :354 / :383 / :613；`docs/NDF_DATA_GRAMMAR.md`:59,63–69（ObjectReference 弱类型、严格 schema、无继承）；:79。
- `data/ndf/everything.ndfbin` 只读全量重算（`core/ndf.py`、`core/ndf_explore.py`；`%TEMP%\seqnot\an1–an5.py`、`expr_names*.py`）。
- 同族深档：`TIAGeneralStrategyTransition.json/.md`、`TIAGeneralStrategy.json/.md`、`TSequenceCondition_Compare.json/.md`、`TSequenceCondition_And.json/.md`、`TSequenceCondition_Phase.json/.md`、`TSequenceCondition_Wait.json/.md`、`TSequenceGeneratorDescriptor_Wargame.json/.md`。
- `archive/shelved/reverse_engineering/re_rtti.txt` L12118–12154；`data/orig/WarGame3.exe.orig` 只读字符串（`TSequenceCondition_Not` / `TSequenceConditionInstance_Not`）。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`、`component_audit.json`（count 2, sample_ids [120520,121062]）；`archive/shelved/projects/editor/zh_labels.json`（无中文名）。
- EXPR 导出名：`everything.ndfbin` 的 EXPR section 路径解析（`%TEMP%\seqnot\expr_names*.py`）。
- 社区（查过、无字段级资料）：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/*.md` 0 命中；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:78` 只讲单位级 IAStratModule；Eugen SD44 Modding Manual 的 AI 节（搜索索引摘要；PDF 直连 404）仅「AI navigates … depending on TIAGeneralStrategyTransition」；TK3600 wiki 的 AI 节只指 Google Doc（访问超时）；Steam「Modding AI and game speed」只谈单位级 IAStrat；2026-12-22 web_search 无本类专页；grep.app API 429。
- 旧浅层：`docs/modules/00-overview.md`; `docs/modules/05-identity-logic.md`（grep SequenceCondition / GeneralStrategy 0 命中；只覆盖单位级 IAStrat）。

---

## 11. 复核方法

```text
%TEMP%\seqnot\an1.py   — class/props/对象 dump、全库全字段入边扫描
%TEMP%\seqnot\an2.py   — 260 transition 树展开、Not 出现/根/策略、子树 dump、环检查
%TEMP%\seqnot\an3.py   — #119950 的 10 条 transition 全树、死组件 #121060–121068
%TEMP%\seqnot\an4.py   — 共享矩阵（occ all/used、直接入度、owner 分布）
%TEMP%\seqnot\an5.py   — transition owner、T-34 BFS、119950 的 TIAS 入边
%TEMP%\seqnot\expr_names*.py — EXPR section 路径（Not 的导出名与相邻对象的命名）
```

- 本次只写了 `data/modules/deep/TSequenceCondition_Not.json` 与 `docs/modules/deep/TSequenceCondition_Not.md` 两个文件；未启动游戏、未改 NDF、未改其它仓库文件。
- 2026-12-22 自检：JSON 解析通过；14 个必填键齐全；`key_fields` = `["Condition"]` = schema 声明属性（缺 0 多 0）；6 条 tests 全 `not_run`；15 条 open_questions；22 条 evidence；21 条 sources。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- Eugen Systems《Modding Manual — Steel Division: Normandy 44》AI 节（搜索索引摘要，2026-12-22；PDF 直连 https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf 返回 HTTP 404）：『The AI navigates from one TSequenceGeneratorDescriptor to another depending on TIAGeneralStrategyTransition.』——SD44 非 WGRD，只有结构旁证，没有 Not/字段级说明
- TK3600《Wargame-Red-Dragon-modding-wiki · TK3600's cheat sheets》（https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets，2026-12-22 抓取 200）：AI 节仅写 fuite_IAstrat / IA comportement 与 “see the deciphered AI code guide”；链接的 Google Doc（https://docs.google.com/document/d/1rRjeQjR8mwfssOEpy56_waRjL2MT1GtsP-Mh1uhnhqI/edit）2026-12-22 web_fetch 连接超时，未取到内容
- 2026-12-22 web_search：‘TSequenceCondition_Not’ / ‘TSequenceConditionInstance_Not’ / ‘TIAGeneralStrategyTransition’ / ‘Wargame Red Dragon AI general strategy TSequenceCondition’ 等：无本类专页；只命中上面 SD44 文档片段、Steam 『Modding AI and game speed』(https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/) 的单位级 IAStrat 讨论，以及无关的同名 NOR 术语；grep.app API 再次返回 429（Vercel checkpoint）
