# TSequenceCondition_And · 序列条件·与（AI 通用策略转移的 AND 复合条件）（深度档案）

> 状态：`needs_test`（结构 / 计数 / 引用已全量复核；运行时语义未测） · 置信度：**推测**（结构、计数、引用 = 确定；布尔与行为 = 强推断未实测） · 作者：`deep-seqand` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性定义）只读重算；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读字符串；`archive/shelved/reverse_engineering/re_rtti.txt`；仓库文档；社区 / 网络检索。
> **没有启动游戏；tests 全部是待执行的实验规格（not_run）。**

---

## 0. 一句话

`TSequenceCondition_And` 是 AI 通用策略（`TIAGeneralStrategy`）状态转移条件树里的**二元 AND（逻辑与）内部节点**：`Condition1`、`Condition2` 各引用一个 `TSequenceConditionDescriptor` 子条件（34/34 两个槽都填），两者都成立本条件才为真。全库 **34 个**，全部是 top 对象；**出引用 68 槽 → 42 个不同子对象**（Compare 32、Wait 21、And 12、Not 2、CmdInDeck 1）；**入边 62 条** = 49 条 `TIAGeneralStrategyTransition.Condition` + 12 条 `And.Condition1/2` + 1 条 `Or.Condition2`；**31 个进过条件树（在用 26）**，3 个从未进树，5 个只在孤儿树。

- 结构、计数、类型、引用：**确定**（2026-12-21 对 everything.ndfbin 只读全量重算，与 schema_reference、RTTI、EXE 字段名逐项一致）。
- 布尔与：类名 `And` + 两个条件槽 + EXE RTTI 里的运行时类 `TSequenceConditionInstance_And`（`re_rtti.txt` L12141）共同支持，**强推断**；但求值顺序、短路、求值频率、缺槽行为都**未实测**（§7、§11）。
- **不挂任何单位**：从 T-34-85M #19914 沿引用 BFS 295 个对象，0 个 `TSequenceCondition_*`；`data/editor/project.json` 里 0 个本类/策略对象。单位级的 AI 模块是 `TIAStratModuleDescriptor`，与本类没有任何引用边。

---

## 1. 它做什么：条件树里的 AND 内部节点

### 1.1 对象图里的位置

最简样本 `#120332`（AI Defense Progressive #119927，root 被 #119965/#119966 两条 transition 共用）：

```text
TIAGeneralStrategy #119927
  └─ TransitionList[i] → TIAGeneralStrategyTransition #119965
        ├─ Origine      → TSequenceGeneratorDescriptor_Wargame #120325
        ├─ Destination  → TSequenceGeneratorDescriptor_Wargame #120333
        └─ Condition    → TSequenceCondition_And #120332
                             ├─ Condition1 → TSequenceCondition_Compare #120581
                             │                 Value1=[9] Value2=∅ Operator=3 Multiplicator=1.0 AddToValue2=2.0
                             └─ Condition2 → TSequenceCondition_Wait #120582 (Time=180)
```

带嵌套的样本 `#120494`（AI Attack #119946/#119947 与无名的 #119951）：

```text
TIAGeneralStrategyTransition #120106 .Condition
  → TSequenceCondition_And #120494
      ├─ Condition1 → TSequenceCondition_Wait #120635 (Time=30)
      └─ Condition2 → TSequenceCondition_And #120533
                        ├─ Condition1 → TSequenceCondition_And #120664
                        │                 ├─ Condition1 → Compare #120894 {Value1=[2], Operator=4, Multiplicator=1.0, AddToValue2=300.0}
                        │                 └─ Condition2 → Compare #120662 {Value1=[10], Operator=4, Multiplicator=1.0}
                        └─ Condition2 → TSequenceCondition_CmdInDeck #120665 (0 属性)
```

- **它是什么**：`TSequenceCondition_And` 是 `IAStrat` 条件树的复合节点。字段只有 `Condition1` / `Condition2` 两个 `ObjectReference`（RTTI 属性类型是 `refptr<TSequenceConditionDescriptor>`，`re_rtti.txt` L12118–12121）；NDF 的 7 个具体条件类都以它为公共基类。对象名 `And` + 两个输入槽 + 运行时类 `TSequenceConditionInstance_And` 说明它是**布尔与**：父 transition 的 `Condition` 若为它，两个子树都为真才整条成立。
- **它在数据里的份量**：34 个对象，是 7 个条件类里的第三多（Compare 103、Phase 38、**And 34**、Wait 16、Not 2、Or 1、CmdInDeck 1；合计 195）。在 260 条 transition 的树里，And 出现 **81 次**（31 个不同对象；在用 210 条树里 56 次 / 26 个）；**49/260 条 transition 的 `Condition` 根就是 And**（在用 35/210），还有 3 条根是 Or/Not 的树经子树碰到 And。
- **运行时线索**：RTTI 同族有 `TSequenceConditionInstance`、`TSequenceConditionInstance_And`、`_Not`、`_Or`、`_Wait`（L12140–12154），**没有** `Instance_Compare` / `Instance_Phase` / `Instance_CmdInDeck`。这支持「And 是独立运行时复合节点」的读法，但没有函数级代码/文档证实它怎样求值（§11）。这不是脚本系统，是 NDF 数据对象。

### 1.2 条件类家族（同批 7 个具体类）

| 类 | 对象数 | 声明属性 | 在树里的位置 |
|---|---:|---|---|
| `TSequenceCondition_Compare` | 103 | Value1, Value2, Operator, Multiplicator, AddToValue1, AddToValue2 | 叶 |
| `TSequenceCondition_Phase` | 38 | PhaseType（38/38 = 2） | 叶；只作 transition 根（40 条根边），0 条被 And/Or/Not 引用 |
| `TSequenceCondition_Wait` | 16 | Time（1–360） | 叶；最常被 And 引用（21 槽 / 9 个对象） |
| `TSequenceCondition_CmdInDeck` | 1 | （无属性，#120665） | 叶；只作 #120533.Condition2 |
| **`TSequenceCondition_And`** | **34** | Condition1, Condition2 | 内部节点（本类） |
| `TSequenceCondition_Or` | 1 | Condition1, Condition2 | 内部节点；全库唯一 #120516 |
| `TSequenceCondition_Not` | 2 | Condition | 内部节点；#120520、#121062 |
| `TSequenceConditionDescriptor` | — | RTTI 里的基类名（L12054） | NDF 375 类里没有它，只有 7 个具体类 |

- **And 的直接父槽只有四种**：`TIAGeneralStrategyTransition.Condition`（49 条）、`TSequenceCondition_And.Condition1`（10 条）、`TSequenceCondition_And.Condition2`（2 条）、`TSequenceCondition_Or.Condition2`（1 条，全库唯一 Or #120516 → #120658）。`TSequenceCondition_Not.Condition` → And **0 条**。没有其它类/字段/脚本引用它。
- **And 的孩子只用过 5 种条件类**：Compare 32 槽、Wait 21 槽、And 12 槽、Not 2 槽、CmdInDeck 1 槽；**Phase 0 条、Or 0 条**（类型基类相同，但原版没这么用；不要当作合法模式的证据）。
- **容易混淆的邻居（无关）**：`TIAStratModuleDescriptor`（单位级 AI 偏好，78 个，经 TModuleSelector→TUnite 的 `IAStratModule` 槽）、`TModuleSelectorCondition_*`（模块选择器条件，另一套树）、`TSequenceGeneratorDescriptor_Wargame`（状态自身，出边的目的地）、`TMacroActionDescriptor_*`（生成器里的宏动作）。

### 1.3 它不在单位 / T-34 链里

- 从 `Unit_T34_85M` #19914 沿 `ObjectReference` / `List` / `MapList` 递归 BFS：**295 个对象，0 个 `TSequenceCondition_And`，0 个 `TSequenceCondition_*`，0 个 `TIAGeneralStrategy*`**。
- `data/editor/project.json`：字符串 `TSequenceCondition_And` / `TSequenceCondition` / `GeneralStrategy` / `TSequenceGenerator` 各 0 次——当前单位编辑器工程没有导入任何策略对象，`/unit` 看不到它，编辑它不会改变 T-34 的任何属性。
- 全库所有指向本类的边，owner 只有 `TIAGeneralStrategyTransition` / `TSequenceCondition_And` / `TSequenceCondition_Or` 三类（§4.2）；不存在从 `TUnite*` / module 指向它的边。
- 上游入口是 `TIAGeneralStrategy.TransitionList`（§4.4）；要编辑它必须从策略对象 / 表编辑器 / 直接操作 NDF 层进入。

---

## 2. 全库数据画像（只读重算，2026-12-21）

### 2.1 声明属性：2 个，34/34 全填

class index **341**；对象 id 范围 **120332–121309**；34/34 都是 top 对象（`o.top`）；只有 `Condition1`（prop_id **1872**）和 `Condition2`（prop_id **1873**）两个属性，类型都是 `ObjectReference`，填充 **34/34（100%）**；没有 `ClassNameForDebug`，没有第三属性。`data/reports/schema_reference.json` L28275–28309 的 `TSequenceCondition_And` 条目就是这 2 个属性。

| 属性 | prop_id | schema 类型 | 填充（used/34） | 观测到的实际形态 |
|---|---:|---|---:|---|
| `Condition1` | 1872 | `ObjectReference` | **34**（100%） | 全部解析到存在的条件对象：Compare 14、And 10、Wait 9、Not 1；去重后 25 个目标 |
| `Condition2` | 1873 | `ObjectReference` | **34**（100%） | 全部解析到存在的条件对象：Compare 18、Wait 12、And 2、CmdInDeck 1、Not 1；去重后 17 个目标 |

- 34 个对象都恰好有 2 个属性；属性 id / 类型 / 名称与 schema 一致。
- 所有 ObjectReference 都有 `value[0]` 为对象 id（都已解析）；没有空值、没有悬空引用。
- 两个槽的目标 **id 集合不相交**（25 + 17 = 42），全库没有一个孩子同时当两个槽；`Condition1 == Condition2` 的同对象引用 0 例。
- 对象簇（按 id）：`120332–120464`（4）、`120486–120559`（14）、`120658–120681`（7）、`121060–121189`（4）、`121285–121309`（5）——共 34。id 不连续，别按号段或数量猜对象。

### 2.2 出引用：68 槽 → 42 个不同子对象

| 子类 | C1 槽 | C1 去重 | C2 槽 | C2 去重 | 合计槽 | 合计去重 |
|---|---:|---:|---:|---:|---:|---:|
| `TSequenceCondition_Compare` | 14 | 9 | 18 | 11 | **32** | **20** |
| `TSequenceCondition_Wait` | 9 | 6 | 12 | 3 | **21** | **9** |
| `TSequenceCondition_And` | 10 | 9 | 2 | 1 | **12** | **10** |
| `TSequenceCondition_Not` | 1 | 1 | 1 | 1 | 2 | 2 |
| `TSequenceCondition_CmdInDeck` | 0 | 0 | 1 | 1 | 1 | 1 |
| `TSequenceCondition_Phase` | 0 | 0 | 0 | 0 | 0 | 0 |
| `TSequenceCondition_Or` | 0 | 0 | 0 | 0 | 0 | 0 |
| **合计** | **34** | **25** | **34** | **17** | **68** | **42** |

- **孩子复用 top**（“总入度”= 全库直接 ObjectReference 入边，含 And 之外父）：

| 子对象 | 类型与关键值 | 被 And 槽引 | 槽 | 总入度 |
|---|---|---|---:|---:|
| `#120582` | Wait，Time=180 | **7** | 全是 C2 | 7 |
| `#120551` | Compare：Value1=[2]，无 Value2，op3，mul1.0，AddToValue2=700 | 4 | C2 | **10**（另 6 条 transition 直当根） |
| `#120581` | Compare：Value1=[9]，无 Value2，op3，mul1.0，AddToValue2=2.0 | 4 | C1 | 4 |
| `#120634` | Wait，Time=60 | 4 | C1 | 4 |
| `#120909` | Wait，Time=60 | 4 | C2 | 4 |
| `#120673` | Compare：Value1=[2]，无 Value2，op3，mul1.0，AddToValue2=350 | 3 | C2 | 3 |
| `#120910` | Compare：Value1=[9]，无 Value2，op3，mul1.0，AddToValue2=2.0 | 3 | C1 | 3 |
| `#120496` | Compare：Value1=[2]，无 Value2，op3，mul1.0，AddToValue2=500 | 2 | C2 | 3（另 1 条 transition 根） |
| `#120533` | And（见 §5.4） | 2 | C2 | 4（另 2 条 transition 根） |
| `#121060` | And（见 §5.5） | 2 | C1 | 3（另 1 条 transition 根） |

- 其余子对象被 1–2 个 And 引用（完整清单见附录 A 的 C1/C2 列）。最大复用集中在 Wait 180（#120582，7 个 And）与少数阈值 Compare。
- `And → And` 12 条边、10 个不同目标：`#120533` 被 2 个 And 指（#120494.C2、#121189.C2），`#121060` 被 2 个 And 指（#121063.C1、#121064.C1）；其余 8 个各 1 次（#120664→#120533；#120671→#120544；#120672→#120545；#120677→#120552；#120680→#120558；#120681→#120559；#121285→#121286；#121308→#121309；方向为 owner → target，见附录 A 父列）。

### 2.3 形状、深度与子树规模

按“槽位类名递归”共 **9 种形状**（完整清单与对象 id 见附录 B）：

| 形状 | 数量 | 例子 |
|---|---:|---|
| `And(Compare,Wait)` | **12** | #120332、#120671、#121306 |
| `And(And(Compare,Wait),Compare)` | **7** | #120544、#120545、#120552、#120558、#120559、#121286、#121309 |
| `And(Wait,Compare)` | **7** | #120486、#120493、#120512、#120529、#120530、#120531、#121060 |
| `And(Compare,Compare)` | 2 | #120658、#120664 |
| `And(Wait,And(And(Compare,Compare),CmdInDeck))` | 2 | #120494、#121189 |
| `And(And(Compare,Compare),CmdInDeck)` | 1 | #120533 |
| `And(And(Wait,Compare),Compare)` | 1 | #121063 |
| `And(And(Wait,Compare),Not(Compare))` | 1 | #121064 |
| `And(Not(Or(Compare,And(Compare,Compare))),Compare)` | 1 | #120519 |

- 把每个叶子对象的字段也写进签名后，34 个 And 子树有 **23 种**不同的叶值签名，其中 **17 种只出现 1 次**——说明 And 树多为手工配置，不是单一模板的机械复制。
- 子树节点数：3×21、5×9、6×1、7×2、8×1；子树内 And 数：1×21、2×11、3×2；子树最大深度（边数，叶=1）：1×21、2×10、3×2、4×1。
- 最深：`#120519`（8 节点、深度 4：And→Not→Or→And→Compare）；最多 And：`#120494` 与 `#121189`（3 个 And、7 节点）。#120494 在用，#121189 未达。
- 子树叶类统计（34 个本地子树展开、含重复孩子）：Compare 51、Wait 30、CmdInDeck 3；**无 Phase、无 Or、无 Not 叶**（Not 只在 #120519 / #121064 的中间层）。

### 2.4 角色：根 / 嵌套 / 两者 / 未用

| 角色 | 对象数 | 对象 id |
|---|---:|---|
| 只作根 | 20 | 120332, 120380, 120420, 120464, 120486, 120493, 120494, 120512, 120519, 120529, 120530, 120531, 120544, 120545, 120552, 120558, 120559, 121286, 121306, 121309 |
| 只作嵌套 | 9 | 120658, 120664, 120671, 120672, 120677, 120680, 120681, 121285, 121308 |
| 根 + 嵌套（both） | 2 | **120533, 121060** |
| 未用 | 3 | **121063, 121064, 121189** |

- 有 transition 根入边的 And：20 + 2 = **22 个**（在用 19 个，孤儿根 3 个：#121286、#121306、#121309）；被父条件指向的 And：9 + 2 = **11 个**。
- 进入条件树的对象：**31 / 34**；在用树可见 **26 / 34**。只在孤儿树（5）：`121285, 121286, 121306, 121308, 121309`。从未进树（3）：`121063, 121064, 121189`。
- 树内出现次数（= 命中它的不同 transition 数，因为同一树内无重复 And；最大 5，无重复计数）：
  - 5 次：#120658；4 次：#120512、#120533、#120664；3 次：#120544、#120545、#120552、#120558、#120559、#120671、#120672、#120677、#120680、#120681、#121285、#121286、#121308、#121309；2 次 9 个；1 次 4 个；0 次 3 个。
- 用边直方图（同一 And 出现在多少条 transition 树里）：全部 260 条 `{0:208, 1:25, 2:25, 3:2}`；在用 210 条 `{0:172, 1:22, 2:14, 3:2}`。含 And 的 transition：**52 / 260**（在用 **38 / 210**）；其中 49 / 35 以 And 为根。**非 And 根但含 And** 的 3 条：`120269, 120270`（root Or #120516）、`120272`（root Not #120520）。
- 策略：41 个 `TIAGeneralStrategy`（40 个有 TransitionList，221 个槽 → 210 条不同在用 transition；50 条孤儿）。含 And 树的 **14 个**：`119927, 119932, 119937, 119942, 119945, 119946, 119947, 119950, 119951, 119952, 119953, 119954, 119955, 121068`。按名字：AI Defense Progressive 9、AI Attack 3、无解析名 2（119951、121068）。14 个都在用（每个至少有 1 条在用 transition）。

---

## 3. 声明属性逐项（`key_fields` 摘要）

### 3.1 `Condition1` — 第一／左合取项

- **类型**：`ObjectReference`；RTTI 是 `refptr<TSequenceConditionDescriptor>`（7 个具体条件类的公共基类指针）。
- **含义**：AND 的第一个输入条件；34/34 全填。槽内目标类：Compare 14、And 10、Wait 9、Not 1；去重 25 个目标（Compare 9、And 9、Wait 6、Not 1）。唯一的 Not 是 #120520 → Or #120516（在 #120519.Condition1）。
- **典型**：Compare 占 14/34（41.2%）。被复用最多：#120581（Compare，4 次，在 #120332/#120380/#120420/#120464）与 #120634（Wait 60，4 次，在 #120493/#120529/#120530/#120531），其次 #120910（Compare，3 次）。最简样本：`#120332.Condition1 = #120581`（Value1=[9]，无 Value2，op3，mul1.0，AddToValue2=2.0）。
- **怎么改**：只写对象引用，不能内联字段或写 List 一次塞多个条件。原版都非空，不要留空（缺槽行为未测：AND-T4）。要 >2 个条件就在本槽接一个 And（原版 10/12 条 And→And 边在本槽，如 #120494.C1 是 Wait #120635、C2 接 And #120533；#120544.C1 接 And #120671）。改共享目标前先克隆目标和父链（原地改 #120581 → 4 个 And / 4 个策略受影响）。

### 3.2 `Condition2` — 第二／右合取项

- **类型**：`ObjectReference`（同 `refptr<TSequenceConditionDescriptor>`）。
- **含义**：AND 的第二个输入条件；34/34 全填。槽内目标类：Compare 18、Wait 12、And 2、CmdInDeck 1、Not 1；去重 17 个目标（Compare 11、Wait 3、And 1、CmdInDeck 1、Not 1）。与 Condition1 的目标 id 集不相交。唯一的 CmdInDeck 是 #120665（#120533.C2）；唯一的 And 目标是 #120533（#120494、#121189 的 C2）；唯一的 Not 是 #121062（#121064.C2）。
- **典型**：Compare 18/34（52.9%）+ Wait 12/34（35.3%）= 88.2%。复用最多：#120582（Wait 180，7 次）、#120551（Compare v1=2/op3/mul1/add2=700，4 次）、#120909（Wait 60，4 次）、#120673（Compare v1=2/op3/add2=350，3 次）。最简样本：`#120332.Condition2 = #120582 {Time=180}`。
- **怎么改**：同 ObjectReference。数据里 `And(Compare,Wait)` 12 例、`And(Wait,Compare)` 7 例——两种书写顺序都有，**不能由顺序推断求值先后**。想接 CmdInDeck，原版唯一用法是 #120533.C2=#120665（4 条在用 transition / 3 策略）；想接 Not 只有未达的 #121064.C2=#121062。C2 复用更集中（#120582 7 个父），原地改的影响通常比 C1 大。

---

## 4. 引用关系（全量）

### 4.1 出引用：68 条槽（34 × 2）

- 全部是 `ObjectReference`；无标量 / 字符串 / TRAN 属性；0 自环；把 195 个条件对象都当点时，条件引用图 DFS 无环（是树/DAG，不是环）。
- 目标按类：Compare 32 槽（20 个对象）、Wait 21（9）、And 12（10）、Not 2（2）、CmdInDeck 1（1），合计 68 槽 / 42 对象。

### 4.2 直接入边：62 条 / 31 个对象有入边

| owner 类.属性 | 条数 | 备注 |
|---|---:|---|
| `TIAGeneralStrategyTransition.Condition` | **49** | 49 个不同 transition；22 个不同 And 根目标；在用 35 条，孤儿 14 条 |
| `TSequenceCondition_And.Condition1` | 10 | 10 个不同 owner And |
| `TSequenceCondition_And.Condition2` | 2 | #120494→#120533、#121189→#120533（同目标） |
| `TSequenceCondition_Or.Condition2` | 1 | #120516→#120658（全库唯一 Or） |
| `TSequenceCondition_Not.Condition` | 0 | 两条 Not：#120520→Or #120516、#121062→Compare #121061 |
| **合计** | **62** | **62 个不同 owner**；0 个 owner 重复引用同一 And |

- 直接入度：0×3、1×12、2×9、3×8、4×2（#120512、#120533）；入度 3 的 8 个：#120544、#120545、#120552、#120558、#120559、#121060、#121286、#121309。
- **有入边的对象 31 个**；没有入边的 3 个是 #121063、#121064、#121189（全部从未进树）。
- 入边里只有 1 条来自 Or（#120516.C2→#120658）；没有来自 Not 的。`And` 的父必在 `TIAGeneralStrategyTransition` / `TSequenceCondition_And` / `TSequenceCondition_Or` 三类中。

### 4.3 条件树内的真实暴露：81 次出现 / 31 个对象；在用 56 次 / 26 个

- 260 条 transition 展开（And/Or/Not 递归，叶子计数）：And 出现 **81 次**，31 个不同对象；210 条在用 transition：**56 次**，26 个不同对象。树中同一 And 不重复出现（每个树内互异）。
- 52/260 条 transition 至少含 1 个 And（在用 38/210）；49/260 以 And 为根（在用 35/210，19 个不同根 And）。
- **非 And 根但含 And** 的 3 条：`120269`、`120270`（root Or #120516，经 C2→And #120658）、`120272`（root Not #120520→Or #120516→C2→And #120658）。
- 5 个只在孤儿树：`121285, 121286, 121306, 121308, 121309`；3 个从未进树：`121063, 121064, 121189`。**34 = 26 在用 + 5 孤儿-only + 3 未达**。

### 4.4 上游入口：41 个策略 → 221 个槽 → 210 条在用 transition

- 41 个 `TIAGeneralStrategy` 里 40 个有 `TransitionList`（#120254 无/空，是测试策略；别学）；221 个槽 → 199 条 ×1 + 11 条 ×2 = 210 条不同在用 transition；**50 条孤儿** transition 没有入边。
- 含 And 的策略 **14 个**：`119927, 119932, 119937, 119942, 119945, 119946, 119947, 119950, 119951, 119952, 119953, 119954, 119955, 121068`。名字（来自 TIAGeneralStrategyTransition 深档 strategy_table）：AI Defense Progressive ×9、AI Attack ×3、`None`（本地化名未解析）×2。这 14 个都至少有 1 条在用 transition；其余 27 个策略的树不含 And。
- 根 And 目标（22 个）的 transition 数：120512×4（3 在用 + 1 孤儿）、120544×3、120545×3、120552×3、120558×3、120559×3、121286×3（全孤儿）、121309×3（全孤儿）、120332×2、120380×2、120420×2、120464×2、120494×2、120519×2、120529×2、120530×1、120531×2、120533×2、121060×1、121306×2（全孤儿）、120486×1、120493×1。
- 每条 root And 的完整 transition id 见附录 A 的“父”列（T 开头）。最常见的根复用是 #120512（4 条 transition，其中 #121069 是孤儿）与 #120533（2 条 transition + 2 条 And 父）。

### 4.5 共享排行（对象级；全 = 260 条树，在用 = 210 条树）

| id | 角色 | 直接入度 | 出现 全/在用 | 用边 全/在用 | 策略 全/在用 | 父（T=transition, A=And, O=Or） |
|---|---:|---:|---:|---:|---:|---|
| 120658 | 嵌 | 1 | 5/5 | 5/5 | 1/1 | O120516 |
| 120512 | 根 | 4 | 4/3 | 4/3 | 1/1 | T120265,T120266,T120274,T121069 |
| 120533 | 根+嵌 | 4 | 4/4 | 4/4 | 3/3 | T120281,T120282,A120494,A121189 |
| 120664 | 嵌 | 1 | 4/4 | 4/4 | 3/3 | A120533 |
| 120544 | 根 | 3 | 3/2 | 3/2 | 1/1 | T120292,T120294,T121318 |
| 120545 | 根 | 3 | 3/2 | 3/2 | 1/1 | T120293,T120295,T121315 |
| 120552 | 根 | 3 | 3/2 | 3/2 | 1/1 | T120302,T120304,T121316 |
| 120558 | 根 | 3 | 3/2 | 3/2 | 2/2 | T120307,T120309,T121292 |
| 120559 | 根 | 3 | 3/2 | 3/2 | 2/2 | T120308,T120310,T121290 |
| 121286 | 根 | 3 | 3/0 | 3/0 | 0/0 | T121289,T121291,T121293 |
| 121309 | 根 | 3 | 3/0 | 3/0 | 0/0 | T121314,T121317,T121319 |
| 120671 | 嵌 | 1 | 3/2 | 3/2 | 1/1 | A120544 |
| 120672 | 嵌 | 1 | 3/2 | 3/2 | 1/1 | A120545 |
| 120677 | 嵌 | 1 | 3/2 | 3/2 | 1/1 | A120552 |
| 120680 | 嵌 | 1 | 3/2 | 3/2 | 2/2 | A120558 |
| 120681 | 嵌 | 1 | 3/2 | 3/2 | 2/2 | A120559 |
| 121285 | 嵌 | 1 | 3/0 | 3/0 | 0/0 | A121286 |
| 121308 | 嵌 | 1 | 3/0 | 3/0 | 0/0 | A121309 |

- 另有 1 次出现的 4 个：#120486、#120493、#120530、#121060；2 次 9 个；0 次 3 个（#121063、#121064、#121189）。
- 因「共享祖先」而出现多于直接入度的典型：#120664（1 条直接父边却 4 条 transition / 3 策略）、#120658（1 条直接父边却 5 条 transition / 1 策略）。反之 #120533 直接入度 4、树内 4、3 策略，一致。

### 4.6 T-34 / 单位链：0 命中

- `Unit_T34_85M` #19914 的 295 对象 BFS：0 个 `TSequenceCondition_*` / `TIAGeneralStrategy*`。
- `data/editor/project.json`：`TSequenceCondition_And` / `TSequenceCondition` / `GeneralStrategy` / `TSequenceGenerator` 各 0 次。
- 因此：不能也无需从 `/unit` 进入；不要尝试把它加到单位 `Modules`（它不是模块，也没有相应 controller/slot）。

---

## 5. 典型样本（全值）

### 5.1 `#120332` — 最简模板，4 个策略复制、共用同一对叶

```text
And #120332
  Condition1 → Compare #120581 { Value1=[9]  Value2=∅  Operator=3  Multiplicator=1.0  AddToValue2=2.0 }
  Condition2 → Wait #120582 { Time=180 }
父：TIAGeneralStrategyTransition #119965.Condition、#119966.Condition
树：119927 的 2 条在用 transition；策略 119927（AI Defense Progressive）
```

- #119965 是 Origine #120325 → Destination #120333；#119966 是 #120333 → #120333。
- 同型复制：#120380（119932；T #120007/#120008）、#120420（119937；T #120049/#120050）、#120464（119942；T #120085/#120086）——4 个 And 结构一致、**共用同一对子叶 #120581/#120582**。改叶的值会波及 4 个策略；只改一个 And 的连线（复制 And + transition）则只动本策略。

### 5.2 `#120658` — 树内出现最多（5 条在用 transition），藏在 Or 的 C2

```text
Or #120516
  Condition1 → Compare #120657 { Value1=[13]  Value2=[14]  Operator=2  Multiplicator=1.0 }
  Condition2 → And #120658
                  Condition1 → Compare #120889 { Value1=[14]  Value2=[13]  Operator=1  Multiplicator=1.0 }
                  Condition2 → Compare #120890 { Value1=[15]  Value2=[16]  Operator=3  Multiplicator=1.0 }
```

- 直接父只有 `Or #120516.Condition2`（入度 1），却在 5 条在用 transition 树里出现：root Or #120516（#120269/#120270）、root And #120519（C1=Not #120520→Or #120516；#120271/#120273）、root Not #120520（#120272）——全属 #119950 AI Defense Progressive。
- 这是「入度 ≠ 影响半径」的最典型 And：改 #120658 会影响 5/10 条 transition（5 条全在用）；改它的叶 #120889/#120890 也波及同样 5 条。

### 5.3 `#120494` — 最深在用 And 链（3 个 And / 7 节点 / 深度 3）

```text
And #120494
  Condition1 → Wait #120635 { Time=30 }
  Condition2 → And #120533
                  Condition1 → And #120664
                                  Condition1 → Compare #120894 { Value1=[2]  Operator=4  Multiplicator=1.0  AddToValue2=300.0 }
                                  Condition2 → Compare #120662 { Value1=[10]  Operator=4  Multiplicator=1.0 }
                  Condition2 → CmdInDeck #120665 (0 属性)
父：T #120106.Condition（119946/119947 AI Attack）、T #120285.Condition（119951）
```

- #120106：Origine #120492 → Destination #120495；#120285：Origine #120526 → Destination #120526。
- 示例读法（猜测，仅示结构）：`Wait(30) AND ((Compare(2, op4, add2=300) AND Compare(10, op4)) AND CmdInDeck)`——一个三层与门。#120494 自身经 #120285 也归 #119951；它的孩子 #120533/#120664 还被 #119951 的 root 树 #120281/#120282 共享（见下）。

### 5.4 `#120533` — 既作根又被嵌套（both），跨 3 个策略

```text
And #120533
  Condition1 → And #120664 { #120894 {Value1=[2], op4, mul1, AddToValue2=300}; #120662 {Value1=[10], op4, mul1} }
  Condition2 → CmdInDeck #120665
直接父：T #120281、T #120282、A #120494.Condition2、A #121189.Condition2（dead）
用边：T #120106、#120281、#120282、#120285（全在用）；策略 119946、119947、119951
```

- 同时是 #119951 的 root（#120281/#120282）与 #120494 的 C2（AI Attack #120106、#119951 #120285）；第 4 条入边来自未达的 #121189（不贡献在用树）。
- 直接改 #120533 或它的孩子 #120664/#120665：影响 4 条在用 transition / 3 个策略（AI Attack ×2 + 未命名 119951）。#120664 本身也有同样范围（1 条直接父边，4 条树内出现）。

### 5.5 `#120519` — 最深的树（8 节点 / 深度 4 / 5 层节点）

```text
And #120519
  Condition1 → Not #120520
                  Condition → Or #120516
                                Condition1 → Compare #120657 {13, 14, op2, mul1.0}
                                Condition2 → And #120658 {#120889 {14,13,op1,mul1.0}; #120890 {15,16,op3,mul1.0}}
  Condition2 → Compare #120660 { Value1=[9], Value2=∅, Operator=1, Multiplicator=1.0 }
父：T #120271、T #120273（均 119950）
```

- 这是唯一一棵含 `And→Not→Or→And→Compare` 五层节点的树；它和 root Not #120272 的树都同时含 Or、Not、And（本树经 #120519；#120272 是 Not→Or→And）。
- `#120519` 与 `#120520` 只服务 119950；`#120660` 是 Value2 缺省且无 AddToValue2 的两个 Compare 之一（另一个 #120662），语义见 Compare 深档的未解项。
- `#121060` 的树（Wait 180 ∧ Compare{Value1=2,op4,add2=600}）是另一种 both：root #121067（121068，无名）在用；但另两条入边来自没有任何入边的 #121063/#121064（dead）。#121064 的 C2=Not #121062→Compare #121061 是全库唯一的「And 下接 Not」。

### 5.6 未用 / 孤儿样本

- **#121189**（未用）：`And #121189 { C1 → Wait #121188 {Time=120}; C2 → And #120533 {...} }`，0 入边、0 树内出现，最深 3 个 And / 7 节点。虽未用却指向在用的 #120533；像未接线草稿。删它不动在用树。
- **#121063 / #121064**（未用）：C1 都是 #121060；C2 分别是 Compare #121061（5,6,op4,mul1.2）和 Not #121062→#121061。没任何人引用它们。
- **#121286**（只孤儿）：`And(And(Compare #121284 {6,5,op2,mul1.2}, Wait #120909{60}), Compare #120551 {2,∅,op3,add2=700})` → 3 条孤儿 transition #121289/#121291/#121293，0 策略。#121309（3 条孤儿）同型；#121306（2 条孤儿）：`Compare #120910 ∧ Wait #120582`。它们的叶（#120909、#120551、#120582）都是活的热叶。

---

## 6. 共享与影响半径（改之前必读）

1. **按对象 id 共享，不按字段相等共享**。和 Compare 一样：两个对象字段逐字相同也互不关联。改某个 id 只影响指向该 id 的父；找模板要看 id 的父引用，不看字段像不像。
2. **共享叶子**（改它们会过多个 And）：
   - `#120582`（Wait 180）被 **7 个 And** 的 Condition2 引用（4 个 root #120332/#120380/#120420/#120464 + #120672/#120681 + 孤儿 #121306）→ 总入度 7。
   - `#120551`（Compare 2/op3/add2=700）被 4 个 And 的 C2 用，**另被 6 条 transition 直接当根** → 总入度 10。
   - `#120581`（Compare 9/op3/add2=2.0）被 4 个 And 的 C1 用（4 个不同 Defense Progressive 策略的 8 条 root transition）；`#120634`（Wait 60）4 个 C1；`#120909`（Wait 60）4 个 C2；`#120673`（Compare 2/op3/add2=350）3 个 C2；`#120910`（Compare 9/op3/add2=2.0）3 个 C1。
3. **共享 And 本体**：`#120658`（5 条在用 transition）、`#120533`（4 条入边 / 4 条在用 transition / 3 策略）、`#120664`（1 条直接入边、4 条在用 transition / 3 策略）、`#120512`（4 条 transition：3 在用 + 1 孤儿）、`#120544/#120545/#120552/#120558/#120559`（各 3 条：2 在用 + 1 孤儿）。**改这些的任何一个字段/子引用之前，必须把 And + 所有祖先 + 要改的孩子一起克隆并逐级重指。**
4. **角色 both 不能只按单边估**：`#120533` 既是 #119951 的 2 条 root，又是 #120494（AI Attack #120106、#119951 #120285）的 C2，且还有 dead 父 #121189；`#121060` 既是 #121067 的 root，又是 dead #121063/#121064 的 C1。只 clone root 不 clone 嵌套路径、或反之，都会漏。
5. **直接入度低 ≠ 影响小**：#120658（入度 1 → 5 条在用 transition）、#120664（入度 1 → 4 条 / 3 策略）、#120671/#120672/#120677（入度 1 → 3 条 / 1 策略）。同时 #120464 组（4 个 And 各 2 条 transition）是「4 个策略各有独立 And、却共用叶子」的结构——要确定改的是 And 还是叶子。
6. **整条链一起克隆**：`TIAGeneralStrategy` → `TransitionList` → `TIAGeneralStrategyTransition` → `Condition`（若经过 Or/Not，二者也克隆）→ And → `Condition1/Condition2`（每个要改的孩子递归克隆）。只克隆 And 不改父 transition 的 Condition，等于改原 transition；只改父 transition 不改孩子，仍在改共享叶子。
7. **In-degree 是局部数**：本档的“出现 全/在用”“用边”“策略”已按树内展开与在用列表计算；做影响评估时优先看这些，而不是只看直接入边数。

---

## 7. 语义：数据支持的倾向性读法（全是推测，不是官方）

| 观察（数据事实） | 倾向性读法（未证） | 反例 / 保留 |
|---|---|---|
| 类名 `TSequenceCondition_And`；只有两个 `ObjectReference`：Condition1、Condition2；EXE RTTI 有 `TSequenceConditionInstance_And`，与 `_Not/_Or/_Wait` 同族 | 布尔与：两个子条件都为真 → 本节点为真；否则为假。它是 7 个条件类里唯一做合取的二元内部节点 | 没跑游戏；是否为严格布尔、是否存在三态/未知值，未证。求值顺序/短路/每 tick 频率未知（AND-T1/T2） |
| `And(Compare,Wait)` 12 例、`And(Wait,Compare)` 7 例；`And(Compare,Compare)` 2 例；`And(And(Compare,Wait),Compare)` 7 例；最深 4 层（#120519） | And 可任意组合叶/内部节点；作者按表达需要选择子条件顺序，不是固定模板 | 顺序可能完全无意义（逻辑与可交换）；也可能引擎从左到右短路（AND-T2）。不能从出现比例推断优先级 |
| 12 条 And→And 边（C1 10、C2 2），如 #120494.C2→#120533→C1→#120664；#120544.C1→#120671 等 | 用嵌套 And 把 2 输入扩成 n 输入；C1 接链更常见 | 结合律/求值顺序未测；是否有深度限制未知（最大 3 个 And、5 层节点） |
| And 下 Wait 21 槽 / 9 个对象（C1 9、C2 12）；Wait 通常作 C2；同 Wait 被多树共享 | Wait 很可能是「某状态持续/经过 N 秒」的门（Time 1–360）；共享 Wait 若按对象计时会影响其它策略 | Wait.Time 的单位、起点、是否可被短路、是否每 transition 单独实例均未知（Wait 属于另一个类，需其深档/实验） |
| 0 条 And 子边指向 Phase，0 条指向 Or；Or 只在 #120516（→#120658）；Not 只在 #120519（→Or）与 #121064（→Compare，未达） | 原始数据把所有复合条件集中在 #119950 的 Or/Not/And 树与若干纯 And 树；类型上其它组合未尝试 | 基类是同一个 `TSequenceConditionDescriptor`，**不能据此断言引擎禁用了 Phase/Or**；只是没有原版样本 |
| 34/34 两槽都填；0 个同对象双槽；0 个自环；全图无环 | 编辑时保持两槽填满、互异、无环是最稳的做法 | 缺槽 / 同对象 / 自环在引擎里的行为未知（AND-T4/T5）；校验可能只检查类型 |
| 3 个 And 无入边（121063、121064、121189），5 个只在孤儿树（121285、121286、121306、121308、121309） | 数据像迭代遗留：可能是旧版本/未来内容，或复制但没接线 | 是否真的永不求值取决于 50 条孤儿 transition 是否永不生效（与 TIAGeneralStrategyTransition 同问）；未知 |

**注意**：比较叶 `TSequenceCondition_Compare` 的 Value1/Value2 1–16 枚举、Operator 1–5 映射、Multiplicator/AddToValue 语义**仍然是推测**（见 `TSequenceCondition_Compare` 深档）。讨论「And 树会怎么触发」时，不能把 Compare 当已知数字关系。

---

## 8. 怎么用 / 怎么改

**先分清层**：本类在 IAStrat 全局「通用策略」层（`TIAGeneralStrategy` → `TransitionList` → `TIAGeneralStrategyTransition.Condition`），不是单位的 `IAStratModule`（那是 `TIAStratModuleDescriptor` / `TIAStratController`）。`/unit` 的 T-34 链没有它；`data/editor/project.json` 也没有导入任何策略对象。因此：

1. **定位**：在表编辑器 / NDF 对象层打开一个 `TIAGeneralStrategy`（如 119932、119950），点它的 transition → `Condition`。根可能是 Compare（159 条）或 And（49 条）或 Or/Not/Phase/Wait；嵌套 And 要顺 `Condition1`/`Condition2` 往下点。也可从本档附录 A 的 id 直接跳。没有 debug 名，按 id 或父引用找。
2. **选模板**（尽量用结构同型、你要的叶类型也齐的）：
   - 最简 `And(Compare, Wait)`：**#120332**（119927），#120380（119932），#120420（119937），#120464（119942）。4 个共用叶 #120581/#120582，克隆时把两片叶都克隆。
   - `And(Wait, Compare)`：#120486（Wait90 + Compare #120496 add2=500）、#120493（Wait60 + Compare #120496）、#120512（Wait1 + Compare #120655 add2=200）、#120529（Wait60 + Compare #120536：5,6/op5/mul0.9）、#120530（Wait60 + Compare #120662：10/op4）、#120531（Wait60 + Compare #120535：5,6/op4/mul1.2）、#121060（Wait180 + Compare #121059 add2=600）。
   - `And(And(Compare,Wait),Compare)`：#120544/#120545/#120552/#120558/#120559（2 层，C2 是 300–700 的 Compare 阈值），可作「比较+等待再 AND 阈值」模板。
   - 更复杂：**#120494**（3 层 + CmdInDeck）、**#120519**（And→Not→Or→And 的最深树）、**#120533**（CmdInDeck + 2 层）。
3. **克隆顺序**（必须整链）：
   - 克隆 `TIAGeneralStrategy`（或做独立 mod 覆盖）；
   - 克隆 `TransitionList` 里要改的 `TIAGeneralStrategyTransition`（别改原 transition，它可能被两个策略共用，如 11 条 ×2）；
   - 从该 transition 的 `Condition` 出发：若根是 And 就克隆 And；若经过 Or/Not 就逐层克隆；把克隆父对象的子槽指向克隆孩子（Or 的 `Condition2` 可指向 And）；
   - 克隆要改字段的叶子（Compare/Wait/CmdInDeck 等）；不需要改的叶子可继续共享（但知道改它们会波及——所以“不改”）；
   - 逐级重指：克隆 transition.Condition → 克隆 And；克隆 And.Condition1/2 → 克隆孩子；克隆策略.TransitionList 的那一项 → 克隆 transition。**原对象一律不动**。
   - 一个对象在两个槽/多棵树被用（#120533、#120664 等）时，确认所有引用来自你的克隆对象或决定保留共享。
4. **改值规则（数据支持的最大安全范围）**：
   - 只改两个对象引用：`Condition1`、`Condition2`。不能把它们写成字段内联、字符串或 List；每个引用必须指向 7 个条件类之一的对象（实际基类 `TSequenceConditionDescriptor`；原版只出现 Compare/Wait/And/Not/CmdInDeck）。
   - 34/34 两槽都填；不要留空、不要给两槽写同一个对象（除非做 AND-T5 实验）。没有第三/第四槽；要更多条件就在 C1 或 C2 接另一个 And（原版 C1 10 条、C2 2 条）。
   - 换条件类型时保持孩子是新克隆且已修好自身字段：如接 Wait 必须写 `Time`（#120582=180 等）；接 Compare 必须给 Value1/Operator/Multiplicator 与可选 Value2/AddToValue*（参考 Compare 深档；不要补 0 或瞎填）。
   - 不要改 And 为其它类、不要改 schema；And 没有标量字段。
5. **验证**：重算对象的直接入边（应仍是 62）、树内出现（81 / 在用 56）、含 And 的 strategy 数（14）；确认新克隆 And 至少被一条在用 transition 的树可达（不是孤儿）；确认没有误改原 id。若新增 And，更新图上的入口（transition.Condition 或父条件的槽），否则不会被任何树看到。
6. **测试**：语义未定（AND-T1..T7）；由 lead 的统一测试通道执行，本档没有启动游戏。改数值前先读 Compare 深档的枚举/公式未知项。

---

## 9. 常见坑（TL;DR）

- **不在 /unit**：T-34 链 295 个对象 0 命中；`project.json` 无策略对象。只在 IAStrat 全局策略层。
- **无 debug 名**：34 个全是 top、无 `ClassNameForDebug`；只能按 id 120332–121309 或父链定位。
- **两个槽都必填（现网形态）**：34/34 有值；不要留空、不要写三槽/List、不要把 Condition1 和 Condition2 指向同一 id（除实验）。没有第三条件槽 → 嵌套 And。
- **共享叶子极多**：#120582 被 7 个 And 引用；#120581/#120551/#120634/#120909 各 4 个；#120673/#120910 各 3 个。改一个叶值会跨多个 And/策略（例：#120581 影响 4 个策略的 8 条 root transition）。
- **共享 And 本体**：#120658 5 条在用 transition；#120533 4 条直接入边 / 3 策略；#120664 4 条 / 3 策略；#120512 4 条（3 在用 + 1 孤儿）；#120544/#120545/#120552/#120558/#120559 各 3 条（2 在用 + 1 孤儿）。改前克隆整条祖先链。
- **both 角色**：#120533、#121060 既 root 又 nested；且分别有 dead 父 #121189、#121063/#121064。影响范围不能按单边数。
- **入度 ≠ 影响半径**：#120658 入度 1 → 5 条在用 transition；#120664 入度 1 → 4 条 / 3 策略。看“树内出现 / 用边 / 策略”。
- **孤儿/未达不要当模板**：#121285/#121286/#121306/#121308/#121309 只在孤儿树，#121063/#121064/#121189 从未进树。不要按它们推断线上策略行为；也不要把它们当 bug 去修。
- **不同槽孩子类型不同是常态**：C1 里 Compare 14 / And 10 / Wait 9 / Not 1；C2 里 Compare 18 / Wait 12 / And 2 / CmdInDeck 1 / Not 1。不要按「只有 Compare 能当子条件」理解。
- **0 个 And 下接 Phase / Or**：原版 And 没用过它们（Phase 38 个只作根：40 条根边）。类型上可能行，但没样本——别当成已验证用法。唯一 Or #120516 的 C2 是 And #120658；唯一在树里的 Not #120520 指向 Or #120516；#121062→#121061 在未达树。
- **Or/Not 属性名不同**：Or 有 Condition1/Condition2；Not 只有 Condition。不要给 Not 写 Condition1/2，也不要把 Or 的两槽当 AND。
- **不要混淆优先级**：Condition1/2 是 AND 的并列输入，无先后优先级字段；TransitionList 里 transition 的先后/优先级属于 TIAGeneralStrategyTransition，是另一层。
- **4 个策略共用同一对叶子**：#120332/#120380/#120420/#120464 都等于 `Compare #120581 ∧ Wait #120582`。改 And 本体只动本地 2 条 transition；改叶则 4 个策略一起变。
- **3 条「非 And 根的 And 树」**：120269/120270（root Or #120516）、120272（root Not #120520）经子树含 #120658。查「And 影响谁」时别只找 root 为 And 的。
- **语义全未实测**：AND 布尔与直观但短路/时点/缓存/缺槽/同对象复用未证；Wait 计时也未知；Compare 的枚举/运算符更是推测。写数据/实验时按本档 §10 与 Compare 深档，不要把猜测写成官方规则。
- **校验基线**：若写回 NDF，重跑数字：34 对象、68 出槽 / 42 目标、62 入边、81 / 56 次树内出现、14 策略。本类没有 Float 字段，读回不存在 float 误差问题。

---

## 10. 实验规格（全部 `not_run`，交 lead 统一测试通道）

> 前提：子 Agent 不启动游戏；以下均由 lead 的测试通道执行。通用基线：克隆 `TIAGeneralStrategy` 及整条路径；同图/同难度/同种子 AI 对 AI 至少 3 局；记录 transition 触发 / Destination 的宏观行动清单变化；与不改的对照。所有叶子（Compare/Wait）也要用克隆，别动共享对象。

### AND-T1 `AND-T1-truth-table` — 布尔与真值表（用 Wait 当已知时长的布尔量）

- **做法**：先做 Wait 语义基线（单 Wait 的计时）；然后克隆 AI Defense Progressive #119927 与 root **#120332** 的两条 transition #119965（Origine #120325→Destination #120333）/#119966（#120333→#120333），克隆 #120332 与两片叶子。变体：A 原样 `Compare(9,∅,op3,mul1,add2=2.0) ∧ Wait(180)`；B `Wait(30) ∧ Wait(180)`；C `Wait(180) ∧ Wait(30)`；D `Wait(180) ∧ Wait(180)`；E `Wait(30) ∧ Wait(30)`（每个 Wait 用 #120582 克隆改 Time，两槽都填）。记录进入 Origine 状态到触发 Destination 的秒数。
- **判读**：B/D 约 180s、E 约 30s → 合取成立；B 或 E 在 30s 就触发 → 更像 OR/单边，不是 AND。若 Wait 行为不像预期，先改用已知真/假的 Compare 变体重做。
- **状态**：not_run（未启动游戏）。

### AND-T2 `AND-T2-order-shortcircuit` — 求值顺序 / 短路 / 计时起点

- **做法**：同基线，克隆 #120332 为 A = Wait(180) ∧ Wait(30)，B = Wait(30) ∧ Wait(180)，C = 单 Wait(180)，D = 单 Wait(30)，E = Wait(120) ∧ Wait(120)。若两个 Wait 从进入 Origine 并行计时：A/B 约 180s、E 约 120s。若按 C1→C2 惰性/短路（C2 在 C1 真后才起算）：A≈210s、B≈210s、E≈240s（或视 Wait 起点不同）。记录 A/B/E 的触发时刻差；亦可用 `Wait(300) ∧ Compare(已知很快为假)` 观察 C2 是否被求值。
- **判读**：A/B 同刻 180 → 并行；都 210 → 串行；次序不同 → 有顺序/短路依赖。
- **状态**：not_run。

### AND-T3 `AND-T3-nesting-associativity` — 嵌套 And 与结合律

- **做法**：用 Wait(30)/Wait(60)/Wait(120) 的克隆做 A = `And(And(W30,W60),W120)`、B = `And(W30,And(W60,W120))`、C 参照 #120494 的原版三 And 形状替换三叶（保留 CmdInDeck）；接到一条在用 transition（#119927 克隆）。再试 2/3/4 层嵌套（原版最大深度 4 边、3 个 And）。观察加载/是否崩溃/触发时刻。
- **判读**：A≈B≈120s → 结合律/嵌套可正常求值；不同 → 顺序或短路依赖；深报错 → 别超过原版深度。
- **状态**：not_run。

### AND-T4 `AND-T4-missing-slot` — 缺槽 / 非法槽行为

- **做法**：克隆 #120332 → A 删 Condition2；B 删 Condition1；C 两槽都删；D 把 Condition2 指向非条件类对象（若编辑器允许）；E 原样。独立 mod 的克隆策略。观察加载成功/日志/是否永不触发/永远真/崩溃。
- **判读**：加载失败 → 两槽实际必需；成功且不触发 → 像 false；成功且照常 → 缺省被当 true/忽略。原版 34/34 都填，所以这是边界实验，不把结果以外的猜测写成规则。
- **状态**：not_run。

### AND-T5 `AND-T5-same-child-both-slots` — 两槽同一对象

- **做法**：克隆 #120332，把 Condition1、Condition2 都指向同一个 Wait(180) 克隆；再做一份两槽指向不同 id 但字段相同的 Wait。观察加载、约 180s 触发、与单 Wait 是否一致。
- **判读**：成功且同刻 → 同对象复用合法、AND 幂等；加载失败 → 两槽必须不同对象；异常 → 有副作用累积（如 Wait 被重复计）。
- **状态**：not_run。

### AND-T6 `AND-T6-clone-isolation` — 共享隔离与影响半径

- **做法**：基线 #119932（AI Defense Progressive；#120007/#120008 根 **#120380** = Compare #120581 ∧ Wait #120582）。A 原版；B 克隆整个策略，克隆 #120380，把克隆 And 的 C1/C2 改指克隆的 #120581/#120582（可改 Wait 180→60）；C 独立 mod 直接改原 #120581.Operator 3→2 或 #120582.Time 180→60，再跑其他共享策略（#119927/#119937/#119942 也引用 #120581/#120582）。记录 #120007/#120008 与 #119965/#119966 的触发时点/频率。
- **判读**：B 只影响克隆策略 → 克隆隔离成立；C 波及 4 个策略 → 共享半径；B 无变化 → 替换失败或克隆未生效。
- **状态**：not_run。

### AND-T7 `AND-T7-both-role-sharing` — both 共享 And（#120533/#120664）的影响半径

- **做法**：基线 #119951；A 原版。B 克隆 #119951，把 #120281/#120282 的 Condition 改指克隆 #120533，并把克隆 #120533 的 C1 改指克隆 #120664（C1 的 #120894 可改值）。C 独立 mod 直接改原 #120664 的 Compare #120894.Operator（4→3）或 #120662；观察 AI Attack #119946/#119947 的 #120106 与 #119951 的 #120281/#120282/#120285 是否都受影响。
- **判读**：C 波及 4 条 transition / 3 策略 → 经 #120533/#120664 的共享半径（含 #120494 链）；B 只改克隆 → 克隆有效。不要把 dead 父 #121189 一起改（混淆变量；其是否生效本身是 open question）。
- **状态**：not_run。

---

## 11. 未决问题（open questions）

1. **求值顺序**：Condition1 先、Condition2 先，还是并行/无固定顺序？数据里 `And(Compare,Wait)` 12 例与 `And(Wait,Compare)` 7 例都有，只说明写法多样，不说明引擎顺序；无源码/文档/实测。
2. **短路**：Condition1 为假时是否完全不求值 Condition2？对纯 Compare 不影响结果，但对 Wait（可能按进入状态计时/有状态）会改变时点。AND-T2 设计用于分辨。
3. **求值频率/缓存**：TIAStratEngine_Strategic 是每 tick 轮询、按事件、还是进入状态时求值一次？TSequenceConditionInstance_And 每次新建还是缓存？RTTI 只有类名，没有调用点证据。
4. **Wait 子条件的实例/计时是否按每个父 And 引用单独计时**：同一 Wait 对象 #120582 被 7 个 And 引用（跨 4 策略）。若运行时按 refptr 共享实例，可能共享时间基准；若每 transition 单独实例则不。未知。
5. **缺槽 / 非法值**：34/34 两槽都填。删除 Condition1/2、给非条件类引用、两槽同对象、自引用/成环时，加载失败/忽略/false/崩溃，未知（AND-T4/T5）。
6. **类型约束**：RTTI 是 `refptr<TSequenceConditionDescriptor>`，理论上 7 个条件类都可作子节点；数据只用 Compare/Wait/And/Not/CmdInDeck（And 下 0 个 Phase、0 个 Or）。是引擎限制、编辑习惯还是偶然？未知。
7. **嵌套上限与代价**：原版最深 4 条边 / 3 个 And（#120494 在用，#121189 同构未达）；引擎是否限制深度、过深会不会崩溃或忽略，未知。
8. **3 个无入边 And（#121063、#121064、#121189）与 5 个只在孤儿树的 And（#121285、#121286、#121306、#121308、#121309）**：是旧版/未来内容还是被别处动态引用？50 条孤儿 transition 是否真的永不求值未测（与 TIAGeneralStrategyTransition 同问）。#121189 还指向热的 #120533；删除它不影响在用树，但设计意图未知。
9. **为何 4 个策略（119927/119932/119937/119942）各自有独立 And（120332/120380/120420/120464）却共用同一对叶 #120581/#120582**：是有意按策略克隆 And、叶只读复用，还是复制粘贴遗留？
10. **唯一 Or #120516（C2=And #120658）与 Not #120520** 构成 #119950 的 `Not(Or(Compare, And(Compare,Compare)))` 形状；其语义意图（否定一个析取）未证，且它与 #120272（root Not）并存。运行时是否严格按树求值未知。
11. **`TSequenceConditionInstance_And` 存在而 `Instance_Compare/Phase/CmdInDeck` 未在 RTTI 中找到**：And 的子节点是否统一转成 Instance 再回调？Compare/Phase/CmdInDeck 是否走基类通用求值？未知。
12. **为什么 34 个 And 几乎只由 AI Defense Progressive / AI Attack / 2 个无名策略使用**：是这些 AI 模板需要多条件门，还是旧内容未清理？没有设计文档。

---

## 12. 证据与来源

### 12.1 关键证据（只读，2026-12-21 全量重算）

- `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A…DC2C8`）：126,019 对象 / 375 类 / 1,996 属性定义；class index **341** = `TSequenceCondition_And`；34 对象、id 120332–121309、全部 top、全部只有 Condition1(1872)/Condition2(1873) 两个 ObjectReference，fill 34/34。
- 槽分布：C1 → Compare 14、And 10、Wait 9、Not 1（去重 25）；C2 → Compare 18、Wait 12、And 2、CmdInDeck 1、Not 1（去重 17）；两槽目标 id 集不相交；合计 68 槽 / 42 对象。
- 出边 top：`#120582` 7（Wait 180）、`#120581` 4、`#120551` 4、`#120634` 4、`#120909` 4、`#120673` 3、`#120910` 3；`#120551` 总入度 10（另 6 条 transition 根）。
- 入边 62 条 / 62 owner / 31 目标有入边；`TIAGeneralStrategyTransition.Condition` 49、`And.Condition1` 10、`And.Condition2` 2、`Or.Condition2` 1、`Not.Condition` 0；入度 0×3、1×12、2×9、3×8、4×2（#120512、#120533）。
- 树内：260 条 transition → 81 次 And 出现 / 31 个对象；210 条在用 → 56 次 / 26 个。52/260 条 transition 含 And（在用 38/210）；49/260 以 And 为根（35/210）；另 3 条 root Or/Not 但子树含 And（#120269/#120270/#120272）。
- 角色 root 20 / nested 9 / both 2（#120533、#121060）/ none 3（#121063、#121064、#121189）；34 = 26 在用 + 5 孤儿-only（#121285/#121286/#121306/#121308/#121309）+ 3 未达。
- 形状 9 种；叶值签名 23 种（17 个单例）；子树深度 1×21、2×10、3×2、4×1；子树 And 数 1×21、2×11、3×2；节点数 3×21、5×9、6×1、7×2、8×1；最深 #120519（8 节点 / 深度 4）。
- 上游：41 策略（40 有 TransitionList；221 槽 → 210 条不同在用；50 条孤儿）；含 And 的策略 14 个（9 AI Defense Progressive、3 AI Attack、2 无解析名）；其余 27 个策略不含 And。
- T-34 隔离：Unit_T34_85M #19914 的 BFS 295 个对象，0 个 `TSequenceCondition_*`；`data/editor/project.json` 0 个相关字符串。
- EXE：`data/orig/WarGame3.exe.orig` 0x15f5f8c 字段名块 `TSequenceCondition_And\0\0Condition1\0\0Condition2`（0x15f5fa4 / 0x15f5fb0）；0x1b73c40 `TSequenceConditionInstance_And`、0x1b73cc0 `TSequenceCondition_And`；`re_rtti.txt` L12141 / L12143 对应；L12118–12121 的 refptr 基类；L12140–12154 的 Instance_Not/_Or/_Wait 与 Or/Wait。
- schema：`data/reports/schema_reference.json` L28275–28309 `objects=34`，`Condition1` / `Condition2` 均 `ObjectReference`、`used=34`、`fill=1.0`，samples 为 Compare/Wait/Not 与 Wait/Compare/And。
- 交叉核对：`TIAGeneralStrategyTransition` 深档 `condition_anatomy` 记 And 根 49 / 出现 81；`TSequenceCondition_Compare` 深档记 And.Condition1 14、Condition2 18；本档独立重算逐项一致。

### 12.2 来源清单

- `docs/modules/DEEP_PLAN.md` §2（L29–L47，深度档案格式 / 验收标准）；`docs/modules/DEEP_QA.md`（必填键 / key_fields 覆盖全部声明属性）。
- `data/reports/schema_reference.json`:28275–28309（TSequenceCondition_And：34 对象 / 2 属性）。
- `docs/UNIT_SCHEMA.md`:354（TSequenceCondition_And 34/2）；:332（Compare）、:350（Phase）、:383（Wait）、:489（Not）、:613（Or）。
- `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）只读全量解析（`core/ndf.py`、`core/ndf_explore.py`）。
- `docs/modules/00-overview.md`:16（05-identity-logic 含 AI 战略）、:46（22 号单位级 IAStratController → TIAStratModuleDescriptor）；`docs/modules/05-identity-logic.md`:181–196（旧浅层 TIAStratModuleDescriptor 节；单位级 AI，无本类 / 无 And）。
- `docs/UNIT_AUTHORING_GUIDE.md` §1.2–1.4（L47–94）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（L39–86）——NDF 对象/硬规则/标识；两文没有 TSequenceCondition / GeneralStrategy 专节。
- `docs/modules/deep/TIAGeneralStrategyTransition.json` / `.md`（batch14；condition_anatomy 的 And 49 根 / 81 出现；strategy_table 的名称；用于交叉核对）。
- `docs/modules/deep/TSequenceCondition_Compare.json` / `.md`（batch15；And.Condition1 14 / Condition2 18；Compare 字段 / 枚举 / 共享对照）。`TSequenceCondition_Phase` 本批尚无深档可核。
- `archive/shelved/reverse_engineering/re_rtti.txt` L12053–12057、L12108–12109、L12118–12121、L12140–12143、L12151–12154（7 个描述符类、TSequenceConditionInstance_And 等运行时类、refptr<TSequenceConditionDescriptor>）。
- `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读字符串：0x15f5f8c 字段名块；0x1b73c40 `TSequenceConditionInstance_And`；0x1b73cc0 `TSequenceCondition_And`。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（units/index/decks/weapons 等）grep `GeneralStrategy` / `TSequence` / `SequenceCondition` / `IAStrat` 0 命中；`archive/research/rd_mod-src/development/docs/*.md`（DATA_MODEL 等）同关键词 0 命中（只列单位级 IAStratModule）。Toolkit 只讲单位级 `IAStrat`。
- 网络（2026-12-21）：web_search `TSequenceCondition_And` / `TSequenceConditionInstance_And` / `TIAGeneralStrategyTransition` / `Wargame Red Dragon AI GeneralStrategy TransitionList` 无本类专页；最相关为 Eugen *Steel Division: Normandy 44 Modding Manual*（https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf；搜索索引摘要的 AI 节只讲 “A TSequenceGeneratorDescriptor describes the AI's priorities while it is active” 与 strategy，未提条件；直接 web_fetch 返回 404）；Steam 讨论 https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/ 只谈单位 IAStrat。
- 本机只读重算脚本：`%TEMP%\and_an1.py`（字段/引用）、`and_an2.py`（树/角色/使用）、`and_an3.py`（形状/共享/策略）、`and_examples.py`（样本树）、`and_slots.py`（槽统计）、`and_stats_extra.py`；汇总 `and_rows.json`。

### 12.3 方法与边界

- 只读 `everything.ndfbin`：用 `core/ndf.py` / `ndf_explore.Model` 解析；对所有对象遍历属性中的 ObjectReference（含 List/Map/MapList）建立边；对条件树递归展开；对 260 条 transition 与 41 条策略的 TransitionList 全量重算。
- 没有启动游戏、没有改 NDF、没有改除本档两个文件以外的任何项目文件；tests 全部 not_run。
- 未验证：布尔求值、顺序、短路、缓存、Wait 计时、缺槽/复用行为、孤儿 transition 是否真的不求值、类型对 Phase/Or 的限制、深层嵌套上限。
- "叶"与"树内出现"术语：And 家族是内部节点；Compare/Phase/Wait/CmdInDeck 是叶（Not/Or/And 是内部节点）。"出现"指在该 transition 的 Condition 展开中计一次（同树不重复）。

---

## 附录 A · 34 个实例全表（按对象 id 升序）

> `角色`：根 = 只作某条 transition.Condition 的根；嵌 = 只作 And/Or/Not 的后代；根+嵌 = 两者都有；未用 = 不在任何 transition 条件树。`入度` = 全库直接 ObjectReference 入边数。`子树` = 节点数/And 节点数/深度（边数，叶=1，节点自身算 0 层）。`出现 全/在用` = 在 260 / 210 条 transition 树中的出现次数。`用边 全/在用` = 命中它的 transition 数。`策略 全/在用` = 经树可达的 TIAGeneralStrategy 数（含只孤儿的不计在用）。`父`：T=TIAGeneralStrategyTransition, A=TSequenceCondition_And, O=TSequenceCondition_Or, N=TSequenceCondition_Not（+ 对象 id）。

| id | 角色 | 入度 | Condition1 | Condition2 | 子树 节点/And/深 | 出现 全/在用 | 用边 全/在用 | 策略 全/在用 | 父 |
|---|---:|---:|---|---|---:|---:|---:|---:|---|
| 120332 | 根 | 2 | Compare #120581 | Wait #120582 | 3/1/1 | 2/2 | 2/2 | 1/1 | T119965,T119966 |
| 120380 | 根 | 2 | Compare #120581 | Wait #120582 | 3/1/1 | 2/2 | 2/2 | 1/1 | T120007,T120008 |
| 120420 | 根 | 2 | Compare #120581 | Wait #120582 | 3/1/1 | 2/2 | 2/2 | 1/1 | T120049,T120050 |
| 120464 | 根 | 2 | Compare #120581 | Wait #120582 | 3/1/1 | 2/2 | 2/2 | 1/1 | T120085,T120086 |
| 120486 | 根 | 1 | Wait #120621 | Compare #120496 | 3/1/1 | 1/1 | 1/1 | 1/1 | T120102 |
| 120493 | 根 | 1 | Wait #120634 | Compare #120496 | 3/1/1 | 1/1 | 1/1 | 2/2 | T120105 |
| 120494 | 根 | 2 | Wait #120635 | And #120533 | 7/3/3 | 2/2 | 2/2 | 3/3 | T120106,T120285 |
| 120512 | 根 | 4 | Wait #120654 | Compare #120655 | 3/1/1 | 4/3 | 4/3 | 1/1 | T120265,T120266,T120274,T121069 |
| 120519 | 根 | 2 | Not #120520 | Compare #120660 | 8/2/4 | 2/2 | 2/2 | 1/1 | T120271,T120273 |
| 120529 | 根 | 2 | Wait #120634 | Compare #120536 | 3/1/1 | 2/2 | 2/2 | 1/1 | T120278,T120289 |
| 120530 | 根 | 1 | Wait #120634 | Compare #120662 | 3/1/1 | 1/1 | 1/1 | 1/1 | T120279 |
| 120531 | 根 | 2 | Wait #120634 | Compare #120535 | 3/1/1 | 2/2 | 2/2 | 1/1 | T120280,T120288 |
| 120533 | 根+嵌 | 4 | And #120664 | CmdInDeck #120665 | 5/2/2 | 4/4 | 4/4 | 3/3 | T120281,T120282,A120494,A121189 |
| 120544 | 根 | 3 | And #120671 | Compare #120551 | 5/2/2 | 3/2 | 3/2 | 1/1 | T120292,T120294,T121318 |
| 120545 | 根 | 3 | And #120672 | Compare #120673 | 5/2/2 | 3/2 | 3/2 | 1/1 | T120293,T120295,T121315 |
| 120552 | 根 | 3 | And #120677 | Compare #120673 | 5/2/2 | 3/2 | 3/2 | 1/1 | T120302,T120304,T121316 |
| 120558 | 根 | 3 | And #120680 | Compare #120551 | 5/2/2 | 3/2 | 3/2 | 2/2 | T120307,T120309,T121292 |
| 120559 | 根 | 3 | And #120681 | Compare #120673 | 5/2/2 | 3/2 | 3/2 | 2/2 | T120308,T120310,T121290 |
| 120658 | 嵌 | 1 | Compare #120889 | Compare #120890 | 3/1/1 | 5/5 | 5/5 | 1/1 | O120516 |
| 120664 | 嵌 | 1 | Compare #120894 | Compare #120662 | 3/1/1 | 4/4 | 4/4 | 3/3 | A120533 |
| 120671 | 嵌 | 1 | Compare #120908 | Wait #120909 | 3/1/1 | 3/2 | 3/2 | 1/1 | A120544 |
| 120672 | 嵌 | 1 | Compare #120910 | Wait #120582 | 3/1/1 | 3/2 | 3/2 | 1/1 | A120545 |
| 120677 | 嵌 | 1 | Compare #120910 | Wait #120911 | 3/1/1 | 3/2 | 3/2 | 1/1 | A120552 |
| 120680 | 嵌 | 1 | Compare #120912 | Wait #120909 | 3/1/1 | 3/2 | 3/2 | 2/2 | A120558 |
| 120681 | 嵌 | 1 | Compare #120913 | Wait #120582 | 3/1/1 | 3/2 | 3/2 | 2/2 | A120559 |
| 121060 | 根+嵌 | 3 | Wait #121058 | Compare #121059 | 3/1/1 | 1/1 | 1/1 | 1/1 | A121063,A121064,T121067 |
| 121063 | 未用 | 0 | And #121060 | Compare #121061 | 5/2/2 | 0/0 | 0/0 | 0/0 | — |
| 121064 | 未用 | 0 | And #121060 | Not #121062 | 6/2/2 | 0/0 | 0/0 | 0/0 | — |
| 121189 | 未用 | 0 | Wait #121188 | And #120533 | 7/3/3 | 0/0 | 0/0 | 0/0 | — |
| 121285 | 嵌 | 1 | Compare #121284 | Wait #120909 | 3/1/1 | 3/0 | 3/0 | 0/0 | A121286 |
| 121286 | 根 | 3 | And #121285 | Compare #120551 | 5/2/2 | 3/0 | 3/0 | 0/0 | T121289,T121291,T121293 |
| 121306 | 根 | 2 | Compare #120910 | Wait #120582 | 3/1/1 | 2/0 | 2/0 | 0/0 | T121321,T121322 |
| 121308 | 嵌 | 1 | Compare #121307 | Wait #120909 | 3/1/1 | 3/0 | 3/0 | 0/0 | A121309 |
| 121309 | 根 | 3 | And #121308 | Compare #120551 | 5/2/2 | 3/0 | 3/0 | 0/0 | T121314,T121317,T121319 |

---

## 附录 B · 9 种形状与对象清单

按 `And`/`Or`/`Not` 递归，叶只写类名。括号内是子槽顺序 Condition1, Condition2。

| 形状 | 数量 | 对象 id |
|---|---:|---|
| `And(Compare,Wait)` | 12 | #120332, #120380, #120420, #120464, #120671, #120672, #120677, #120680, #120681, #121285, #121306, #121308 |
| `And(And(Compare,Wait),Compare)` | 7 | #120544, #120545, #120552, #120558, #120559, #121286, #121309 |
| `And(Wait,Compare)` | 7 | #120486, #120493, #120512, #120529, #120530, #120531, #121060 |
| `And(Compare,Compare)` | 2 | #120658, #120664 |
| `And(Wait,And(And(Compare,Compare),CmdInDeck))` | 2 | #120494, #121189 |
| `And(And(Compare,Compare),CmdInDeck)` | 1 | #120533 |
| `And(And(Wait,Compare),Compare)` | 1 | #121063 |
| `And(And(Wait,Compare),Not(Compare))` | 1 | #121064 |
| `And(Not(Or(Compare,And(Compare,Compare))),Compare)` | 1 | #120519 |

- 说明：`#120494` 与 `#121189` 共享同一个 C2=#120533；#120533 的 C1=#120664；所以形状是 `Wait,And(And(Compare,Compare),CmdInDeck)`。#120519 的 C1=#120520(Not)，其 Condition=#120516(Or)，Or.C2=#120658(And(Compare,Compare))。
- 全部叶值签名 23 种（17 个单例）；前 5 个最多签名：`And(Compare(9,∅,op3,mul1,add2=2.0),Wait(180))` ×7；`And(And(Compare(5,6,op2,mul0.9),Wait(60)),Compare(2,op3,add2=700))` ×2；`And(And(Compare(9,∅,op3,mul1,add2=2.0),Wait(180)),Compare(2,op3,add2=350))` ×2；`And(Compare(5,6,op2,mul0.9),Wait(60))` ×2；`And(Compare(6,5,op2,mul1.2),Wait(60))` ×2。（Float32 的 0.9 实存 0.899999976…、1.2 实存 1.200000047…，此处按短名写。）
