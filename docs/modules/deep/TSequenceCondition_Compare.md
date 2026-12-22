# TSequenceCondition_Compare · 序列条件·比较（深度档案）

> 状态：`needs_test`（结构 / 计数 / 引用已全量复核；运行时语义未测） · 置信度：**推测**（结构=确定，枚举与运算符语义=推测） · 作者：`deep-seqcompare` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性）只读重算；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读字符串；`archive/shelved/reverse_engineering/re_rtti.txt`；仓库文档；社区 / 网络检索。
> **没有启动游戏；tests 全部是待执行的实验规格（not_run）。**

---

## 0. 一句话

`TSequenceCondition_Compare` 是 AI 通用策略（`TIAGeneralStrategy`）状态转移条件树中的**比较叶**：两个各含 1 个 `TSequenceConditionValues` 枚举下标的 `List<Int32>`（`Value1` / `Value2`）、一个 `TOperatorType` 枚举 `Operator`（数据只出现 1–5）、一个 `Float32` `Multiplicator`，以及可选的 `Float32` `AddToValue1` / `AddToValue2`。它**没有任何出引用**；103 个实例全部是 top 对象，**159 条 `TIAGeneralStrategyTransition.Condition` 直接指向它**，另有 34 条来自 And / Or / Not，合计 **193 条直接入边 / 100 个实例有直接入边**。

- 结构、计数、类型、引用：**确定**（2026-12-21 对 everything.ndfbin 全量只读重算，与 schema_reference、RTTI、EXE 字段名逐项一致）。
- `TSequenceConditionValues` 的 1..16 各是什么、`TOperatorType` 的 1..5 如何对应关系运算符、`Multiplicator` 乘在谁身上、`AddToValue*` 在乘前还是乘后：**全是推测**（无文档 / 无源码 / 未实测，见 §7、§11）。
- **不挂任何单位**：从 T-34-85M #19914 做 ObjectReference BFS 295 个对象，0 个 `TSequenceCondition_*`；`data/editor/project.json` 里 0 个本类对象。单位级的 AI 模块是 `TIAStratModuleDescriptor`，与本类没有任何对象引用边。

---

## 1. 它做什么：条件树里的比较叶

对象图里的位置（实例 `#120003`，来自 AI Defense Progressive #119932）：

```text
TIAGeneralStrategy #119932
  └─ TransitionList[i] → TIAGeneralStrategyTransition #120003
        ├─ Origine      → TSequenceGeneratorDescriptor_Wargame #120373
        ├─ Destination  → TSequenceGeneratorDescriptor_Wargame #120375
        └─ Condition    → TSequenceCondition_Compare #120374
                             Value1=[5]  Value2=[6]
                             Operator=2  Multiplicator=0.8
```

复合条件里的例子（实例 `#119965`，同一策略）：

```text
TIAGeneralStrategyTransition #119965 .Condition
  → TSequenceCondition_And #120332
      ├─ Condition1 → TSequenceCondition_Compare #120581
      │                 Value1=[9]  Value2=∅  Operator=3  Multiplicator=1.0  AddToValue2=2.0
      └─ Condition2 → TSequenceCondition_Wait #120582 (Time=180)
```

- **推断的求值身份**：RTTI 类名 `TSequenceCondition_Compare@IAStrat@IA@Eugen`（`re_rtti.txt` L12055）；`TIAGeneralStrategyTransition.Condition` 的引用类型是 `refptr<TSequenceConditionDescriptor>`（L12118–12121），And / Or / Not 的 child 属性也一样引用这个基类型；NDF 里只有 7 个具体条件类（本类 + Phase / Wait / CmdInDeck / And / Or / Not）。因此它是这个布尔条件树的一个叶节点，没有子对象，也不写任何状态。
- **字段告诉我们的求值意图**：从两个 `TSequenceConditionValues` 枚举槽取两个量（`Value1`、`Value2`），经 `Multiplicator`、可选的 `AddToValue*` 调整后，按 `Operator` 比较，得到一个布尔值；这个布尔值决定 `TIAGeneralStrategyTransition` 是否成立。**具体公式（乘在左、乘在右、加法位置、缺省值）没有文档也没有实测，不要当作官方结论。**
- **它在数据里的份量**：103 个对象，是 7 个条件类中**对象数最多**的（103/195 = 52.8%；其余 Phase 38、And 34、Wait 16、Not 2、Or 1、CmdInDeck 1）；260 条 transition 的 346 次叶出现中 Compare 占 **248 次（71.7%）**；159/260 条 transition 的 Condition 根就是 Compare（61.2%）。
- **运行时线索**：`re_rtti.txt` 有 `TIAStratEngine_Strategic`、`TSequenceConditionInstance`、`TSequenceConditionInstance_And/_Not/_Or/_Wait`，但**没有** `TSequenceConditionInstance_Compare`（也没有 Phase / CmdInDeck 的 Instance 类）；所以 Compare 是否由通用路径直接求值、还是漏检，未知（§11）。没有函数代码或脚本被找到——这不是脚本系统，是 NDF 数据对象。

### 1.1 条件类家族（同批 7 个具体类）

| 类 | 对象数 | 声明属性 | 在树里的位置 |
|---|---:|---|---|
| **`TSequenceCondition_Compare`** | **103** | Value1, Value2, Operator, Multiplicator, AddToValue1, AddToValue2 | 叶（本类） |
| `TSequenceCondition_Phase` | 38 | PhaseType | 叶；38/38 的 PhaseType=2 |
| `TSequenceCondition_Wait` | 16 | Time | 叶；Time 1–360 |
| `TSequenceCondition_CmdInDeck` | 1 | （无属性，#120665） | 叶 |
| `TSequenceCondition_And` | 34 | Condition1, Condition2 | 内部节点 |
| `TSequenceCondition_Or` | 1 | Condition1, Condition2 | 内部节点；全库唯一 #120516 |
| `TSequenceCondition_Not` | 2 | Condition | 内部节点 |
| `TSequenceConditionDescriptor` | — | RTTI 里的基类名（L12054） | NDF 375 类里没有它，只有 7 个具体类 |

- **Compare 的直接父节点只有五种属性槽**：`TIAGeneralStrategyTransition.Condition`、`TSequenceCondition_And.Condition1/2`、`TSequenceCondition_Or.Condition1`、`TSequenceCondition_Not.Condition`（§4.2）。没有任何其它类、字段或脚本引用它。
- **兄弟结构**：And / Or / Not 只引用「条件」不引用 Compare 的值；Phase / Wait 的条件由 `PhaseType` / `Time` 决定。Compare 是唯一做双侧比较的叶。
- **容易混淆的邻居（无关）**：`TIAStratModuleDescriptor`（单位级 AI 偏好，78 个，经 TModuleSelector→TUnite 的 `IAStratModule` 槽）、`TModuleSelectorCondition_*`（模块选择器条件，与本类不同树）、`TSequenceGeneratorDescriptor_Wargame`（状态本身，出边目的地）、`TMacroActionDescriptor_*`（状态里的宏动作）。

### 1.2 它不在单位 / T-34 链里

- 从 `Unit_T34_85M` #19914 沿 ObjectReference 递归 BFS：**295 个对象，0 个 `TSequenceCondition_Compare`，0 个 `TSequenceCondition_*`，0 个 `TIAGeneralStrategy*`**。
- `data/editor/project.json`：字符串 `TSequenceCondition_Compare` / `TSequenceCondition` / `GeneralStrategy` / `TSequenceGenerator` 各 0 次 —— 当前单位编辑器工程**没有导入**任何策略对象，所以 `/unit` 页面看不到它，编辑它不会改变 T-34 的任何属性。
- 全库所有指向本类的边，owner 只有 `TIAGeneralStrategyTransition` / `TSequenceCondition_And` / `_Or` / `_Not` 四种类（§4.2），不存在从 `TUnite*` / `TUniteAuSolDescriptor` / module 指向它的边。
- 上游入口是 `TIAGeneralStrategy.TransitionList`（§4.4）；要编辑它，必须从策略对象 / 表编辑器 / 直接操作 NDF 层进入，而不是从单位页。

---

## 2. 全库数据画像（只读重算，2026-12-21）

### 2.1 声明属性：6 个（4 个必填 + 2 个可选）

class index **340**；对象 id 范围 **120326–121313**；103/103 都是 top 对象（`o.top`）。属性 id 与 schema 一致：Value1=1866、Value2=1867、Operator=1868、Multiplicator=1869、AddToValue1=1874、AddToValue2=1887。`data/reports/schema_reference.json` 的 `TSequenceCondition_Compare` 条目（L28184 起）就是这 6 个属性。

| 属性 | prop_id | schema 类型 | 填充（used/103） | 观测到的实际形态 |
|---|---:|---|---:|---|
| `Value1` | 1866 | `List` | **103**（100%） | `List<Int32>`，**103/103 恰好 1 个元素**；值 1–15，共 9 种 |
| `Value2` | 1867 | `List` | **85**（82.5%） | `List<Int32>`，有值的 85/85 恰好 1 个元素；值 3–16，共 7 种；18 个缺省 |
| `Operator` | 1868 | `Int32` | **103**（100%） | RTTI 类型 `TOperatorType::Type`；值 1–5（5 种） |
| `Multiplicator` | 1869 | `Float32` | **103**（100%） | 10 个不同 Float32 值，0.5–2.2 |
| `AddToValue1` | 1874 | `Float32` | **1**（0.97%） | 唯一 #120334，值 400.0 |
| `AddToValue2` | 1887 | `Float32` | **16**（15.5%） | 10 种值：2.0（×6）… 900.0（×1） |

- 与 schema_reference 的 `fill`（1.0 / 0.825 / 1.0 / 1.0 / 0.155 / 0.01）和 samples 一致；没有空列表，没有 0 长度 Value。
- 属性 id 不连续（AddToValue1 1874、AddToValue2 1887 与 1866–1869 隔开），但名称 / 类型一致；不要按属性号排序或重建 schema。

### 2.2 每个字段的取值频次（对象级，103 个对象）

**`Operator`（Int32；TOperatorType）**

| 值 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| 对象数 | 2 | **45** | **47** | 8 | 1 |

**`Multiplicator`（Float32；显示为原值的四舍五入，存储是 binary32）**

| 值 | 1.0 | 1.2 | 0.8 | 1.1 | 2.0 | 1.6 | 0.5 | 0.9 | 1.5 | 2.2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 对象数 | 38 | 21 | 13 | 10 | 6 | 6 | 3 | 3 | 2 | 1 |

> 实际存储：1.2 → `1.2000000476837158`；0.8 → `0.800000011920929`；1.1 → `1.100000023841858`；0.9 → `0.8999999761581421`；1.6 → `1.600000023841858`；2.2 → `2.200000047683716`。10 个值全是正的有限 Float32，**没有 0 / 负数 / NaN**。

**`Value1`（List<Int32>，每对象恰好 1 元素；TSequenceConditionValues 下标）**

| 值 | 5 | 2 | 1 | 9 | 6 | 13 | 10 | 14 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 对象数 | **71** | 10 | 8 | 7 | 3 | 1 | 1 | 1 | 1 |

**`Value2`（List<Int32>，每对象恰好 1 元素；缺省 18）**

| 值 | 6 | 3 | 5 | 8 | 13 | 14 | 16 | 缺省 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 对象数 | **71** | 8 | 2 | 1 | 1 | 1 | 1 | **18** |

- 全部 `Value1`/`Value2` 元素都是 NDF `Int32`（已检查元素类型）；值域是 1..16 的一个子集：两列合起来出现过 **{1,2,3,5,6,8,9,10,13,14,15,16}** 共 12 个，**4 / 7 / 11 / 12 从未出现**（不知道枚举总长，也不知道这些号是否合法）。
- **`Value1` 的 5 与 `Value2` 的 6 完全绑定**：Value1=5 的 71 个对象全部 Value2=6；Value2=6 的 71 个对象也全部 Value1=5。另外 (1,3) 8 个、(6,5) 2 个、(6,8) 1 个、(13,14)/(14,13)/(15,16) 各 1 个。

**`AddToValue1` / `AddToValue2`（Float32）**

| 字段 | 值 → 对象数 |
|---|---|
| `AddToValue1` | 400.0 → 1（仅 **#120334**） |
| `AddToValue2` | 2.0→6；280.0→2；150.0、200.0、300.0、350.0、500.0、600.0、700.0、900.0 各 1（共 16） |

- `AddToValue2` 的 16 个对象全部 **没有 Value2**；其中 `Value1=9` 的 6 个全是 op3 + mul1.0 + add2=2.0；`Value1=2` 的 10 个是 op3×5（add2 = 280,280,350,500,700）+ op4×5（150,200,300,600,900）。
- 唯一有 `AddToValue1` 的 #120334 同时有 `Value2=[8]`、`Value1=[6]`、op3、mul1.0；也是全库唯一 `Value2=8` 的对象。
- **数据里的互斥模式**：`Value2` 与 `AddToValue2` 从来不同时出现（0 个）；`AddToValue1` 与 `AddToValue2` 从来不同时出现（0 个）；`Value2` 与 `AddToValue1` 只共现 1 次（#120334）。18 个无 Value2 的 = 16 个有 AddToValue2 + **2 个两者都没有**（#120660 Value1=[9] op1 mul1.0；#120662 Value1=[10] op4 mul1.0）。

### 2.3 (Value1, Value2) 配对与操作符交叉

| Value1 | Value2 | 对象数 | 操作符（对象数） | 备注 |
|---:|---:|---:|---|---|
| 5 | 6 | **71** | op2×35, op3×33, op4×2, op5×1 | 绝对主力；mul 0.8–2.2（op2 的 0.8–1.6 / op3 的 1.0–2.0 / op4 1.2×2 / op5 0.9×1） |
| 2 | 缺省 | 10 | op3×5, op4×5 | 全部带 AddToValue2（150–900） |
| 1 | 3 | 8 | op2×7, op3×1 | mul 0.5/0.8/1.5/2.2 |
| 9 | 缺省 | 7 | op3×6, op1×1 | 6 个 op3 全带 add2=2.0；op1 是无 add2 的 #120660 |
| 6 | 5 | 2 | op2×2 | 反向对；mul 1.2；只在孤儿树（#121284/#121307） |
| 6 | 8 | 1 | op3×1 | #120334 独有；带 add1=400.0 |
| 13 | 14 | 1 | op2×1 | 只在 Or 树 #120657 |
| 10 | 缺省 | 1 | op4×1 | 无 add2；#120662，只在嵌套 |
| 14 | 13 | 1 | op1×1 | 只在 Or 树 #120889 |
| 15 | 16 | 1 | op3×1 | 只在 Or 树 #120890 |

- 全部 103 个对象的 (Value1, Value2, Operator, Multiplicator, AddToValue1, AddToValue2) 六元组去重后只有 **33 种**；其中 **19 种只出现 1 次**，最大的一组有 **16 个字段完全相同的副本**（`v1=5,v2=6,op=3,mul=1.2`）。完整清单见附录 B。
- 这说明本类**不共享「值对象」**：相同条件的复用靠把多个父对象指向**同一个对象 id**（例如 #120334 60 条入边），不是靠一个规范值对象；不同 id 即使字段一模一样，也是各自独立的对象。

### 2.4 角色：根 / 嵌套 / 两者 / 未使用

| 角色 | 对象数 | 含义 / 名单 |
|---|---:|---|
| 只作根 | 79 | 只被某条 `TIAGeneralStrategyTransition.Condition` 直接指向 |
| 只作嵌套叶 | 16 | 只被 And / Or / Not 指向（可被多个 transition 经父树间接使用） |
| 根 + 嵌套叶 | 4 | **#120496, #120535, #120536, #120551** |
| 从未出现 | 4 | **#121037, #121038, #121061, #121255** |

- 作过根的 83 个对象（79+4）；作过嵌套叶的 20 个对象（16+4）；因此 103 个中 **99 个**至少出现在某棵 transition 条件树，**4 个从未出现**。
- 在「在用」的 210 条 transition 条件树里出现过 **91 个**；另外 **8 个只在孤儿树**（无任何策略引用的 transition 树）里：#121284, #121287, #121288, #121307, #121310, #121311, #121312, #121313。它们全部是 5/6 对偶或 6/5 的常规值。
- 从未出现的 4 个中，#121037、#121038、#121255 **直接入度都是 0**（孤立对象），字段与活对象 #120581/#120910/#120913 完全相同（`Value1=[9]`, 无 Value2, op3, mul1.0, add2=2.0）；#121061（`v1=5,v2=6,op=4,mul=1.2`）有 2 条入边但**两条都来自不可达条件**（Not #121062.Condition、And #121063.Condition2）。整体 10 个不可达的条件对象 = 这 4 个 Compare + Phase #121057 + Wait #121188 + Not #121062 + And #121063/#121064/#121189。

---

## 3. 声明属性逐项（`key_fields` 摘要）

> 声明属性全部 6 个都在这里；类型名称按 `schema_reference.json`；「典型 / 改法」是静态数据 + 行业常理，不是实测。

### 3.1 `Value1` — 左值选择器（List<Int32>，TSequenceConditionValues 下标）

- **含义**：左侧比较量的枚举下标。RTTI：`evector<W4Type@TSequenceConditionValues@IAStrat@IA@Eugen>`（`re_rtti.txt` L11932–11935 / L12108）；不是数字字面量。Schema 只给 `List`，元素是 `Int32`。
- **典型**：103/103 有；长度恰好 1；`5`×71（69%）、`2`×10、`1`×8、`9`×7、`6`×3，`10/13/14/15` 各 1；全部只出现 9 个号。`Value1=5` 的 71 个全部与 `Value2=6` 成对。
- **改法**：必须保留「1 个 Int32 元素的 List」（`[5]`，不是裸 `5`，不是字符串）。只复用数据里出现过的号；枚举成员名未知，不能凭「5 大 6 小」把它当算术值。改 `Value1` 时通常要连同 `Value2` / `Operator` / `Multiplicator` 一起换成一个已存在的配对（复制整组更稳）。

### 3.2 `Value2` — 右值选择器（List<Int32>，可缺省）

- **含义**：右侧比较量的枚举下标（同 `TSequenceConditionValues`）。**可选**：85/103 有；18 个缺省（17.5%）。有值时永远是长度 1 的 Int32 List。
- **典型**：`6`×71、`3`×8、`5`×2、`8/13/14/16` 各 1；缺省 18。缺省的 18 个里 16 个写了 `AddToValue2`，2 个两个都没写。**没有任何对象同时有 Value2 和 AddToValue2**。
- **改法**：不要「顺手」给缺省对象补 `Value2=[0]`（原版缺省 ≠ 0 未被证明；零值是否可接受未知）。阈值型条件按原版习惯是**省略 Value2、写 AddToValue2**（16 例）。如果实验要测「Value2 缺省等价于什么」，先克隆再试（CMP-T4）。

### 3.3 `Operator` — 比较操作符（Int32；TOperatorType 枚举）

- **含义**：关系运算符的枚举下标。RTTI：`TPropertyFastAndDumbReadWriteField<W4Type@TOperatorType@IAStrat@IA@Eugen>`（L12109）；不是字符串/符号。
- **典型**：103/103 有；`3`×47、`2`×45、`4`×8、`1`×2、`5`×1；**只观测到 1–5**（没有 0）。`op1` 只在 (13,14) 与 (9,∅) 的嵌套叶；`op5` 只在 #120536 的 (5,6)；`op4` 出现在 (5,6)×2、(2,∅)×5、(10,∅)×1。
- **语义**：**未知（推测）**。数据形态只支持「2 与 3 是一对相反方向的关系」这一弱结论：在 (5,6) 对里 op2 的多为 mul≤1.1（攻势方向）、op3 的多为 mul≥1.0（守势方向）；见 §5.2、§7。op1/4/5 没有可判别的自然实验。
- **改法**：只能填 1–5（原版仅此五值）；换 op 时保持两个 Value 与 mul 不变，用**克隆的整条策略**测一次，别直接改共享对象。不要填 `">"` / `"<"` 字符串，也不要假设 1 最小/5 最大。

### 3.4 `Multiplicator` — 乘数（Float32）

- **含义**：按名是一个乘法系数（乘在比较的某一侧 / 整个比较，位置未知）。与 `Operator` 一起调节阈值。
- **典型**：103/103；1.0×38、1.2×21、0.8×13、1.1×10、2.0×6、1.6×6、0.5×3、0.9×3、1.5×2、2.2×1。10 个值、全正有限；(5,6) 对覆盖 0.8–2.2（9 个档位；全库最小 0.5 只在 (1,3)）。
- **改法**：Float32，写数字；读到 1.2 会显示 `1.2000000476837158`，属 binary32 正常误差，不要当数据损坏。没有 0 / 负数样本；把 1.0 改成 0.8/1.2 是原版已经大量使用的档位。**改它时要意识到可能是在改「一侧的阈值」而不是两边公平乘法**（未知）。

### 3.5 `AddToValue1` — 左值加项（Float32，极稀有）

- **含义**：按名是加在 Value1 一侧的偏移/阈值。含义与加法位置未知。
- **典型**：**1/103**，唯一 **#120334** = `400.0`；该对象同时有 `Value1=[6]`、`Value2=[8]`、`Operator=3`、`Multiplicator=1.0`。它也是全库最热的共享条件（60 条直接入边、12 个策略）。
- **改法**：除非在专门复刻 #120334 的阈值回退模式，否则不要碰它；不要把它理解成给左值列表「追加元素」。测试时克隆 #120334 和它的祖先，变体 0 / 400 / 4000 做剂量反应；注意原对象被 60 条边共用。

### 3.6 `AddToValue2` — 右值加项 / 常数阈值（Float32，16 例）

- **含义**：按名是加在 Value2 一侧的偏移/阈值；**16/16 都同时缺省 Value2**，因此推测它在语义上充当「没有枚举右值时的数值常数」或「阈值」。语义和位置未知。
- **典型**：16/103；2.0×6（全配 Value1=9, op3）；280×2；150/200/300/350/500/600/700/900 各 1。按操作符：op3×11（2.0×6、280×2、350、500、700），op4×5（150、200、300、600、900）。按 Value1：2→10 个（150–900 的秒级阈值样），9→6 个（2.0 的计数样）。
- **改法**：Float32 数字（`700.0`），不要同时再加 Value2；不要把它和 `Value1=2` / `Value1=9` 这两套完全不同的量纲互换。数值改大改小时请注意未知「加在乘法前还是后」。

---

## 4. 引用关系（全量）

### 4.1 出引用：0

本类 6 个声明属性全部是 `List<Int32>` / `Int32` / `Float32`；**没有任何 ObjectReference、TRAN、字符串、本地化或脚本属性**。103 个对象都是叶子，0 条出边；不引用 TSequenceConditionValues 的枚举定义（枚举不是 NDF 对象）。

### 4.2 直接入边：193 条 / 100 个对象有入边 / 191 个直接拥有者

| 拥有者类 | 属性 | 边数 | 不同拥有者 |
|---|---|---:|---:|
| `TIAGeneralStrategyTransition` | `Condition` | **159** | 159（每条 transition 最多 1 个 Condition） |
| `TSequenceCondition_And` | `Condition1` | 14 | 14 |
| `TSequenceCondition_And` | `Condition2` | 18 | 18 |
| `TSequenceCondition_Or` | `Condition1` | 1 | 1（#120516 → #120657） |
| `TSequenceCondition_Not` | `Condition` | 1 | 1（#121062 → #121061，不可达） |
| **合计** | | **193** | **191**（And 去重后 30 个；159+30+1+1） |

- **有直接入边的对象 100 个；无直接入边 3 个**：#121037、#121038、#121255（都是 `v1=9, v2=∅, op3, mul1.0, add2=2.0`，与活对象 #120581/#120910/#120913 同字段的孤立副本）。
- **直接入度分布（103 个对象）**：0×3、1×78、2×16、3×3、4×1、10×1、60×1（合计 193 条）。入度不是「使用量」的全部：条件树嵌套 + 树共享会放大叶出现次数（§4.3）。
- **直接入边不等于「根出现次数」**：159 条 transition 入边是「这个 Compare 直接作根」的 159 个 condition 根；And/Or/Not 的 34 条是嵌套父边。
- **没有其它入边**：全库每个对象每个属性递归扫描，指向这 103 个 id 的只有上表 5 种 (class, prop)。没有任何 `TIAGeneralStrategy` / `TSequenceGeneratorDescriptor_Wargame` / TUnite* / 模块 / 脚本类直接引用。

### 4.3 条件树内的真实暴露：248 次叶出现；在用 191 次

把 260 条 `TIAGeneralStrategyTransition.Condition` 当根，递归展开 And / Or / Not：

| 统计（按叶出现计，对象可重复） | 全部 260 条树 | 在用的 210 条树 |
|---|---:|---:|
| Compare 叶出现 | **248** | **191** |
| 其中作根 | 159 | 127 |
| 其中作嵌套叶 | 89 | 64 |
| 至少出现过的不同 Compare 对象 | 99 | 91 |

- 260 条 transition 的条件根类：Compare 159、And 49、Phase 40、Wait 9、Or 2、Not 1；全部 346 个叶出现中 Compare 248（71.7%）。
- **每条 transition 的 Compare 叶数**：0 个的 49 条、1 个的 181 条、2 个的 25 条、3 个的 3 条、4 个的 2 条（最多 4 个；#120271 与 #120273 的 `And(Not(Or(CMP…, And(CMP…, CMP…))), CMP…)`）。合计 181+50+9+8=248。
- **树共享 / 多次出现**：同一对象可在多棵树中逐字重复出现，例如 #120334 出现 60 次、#120551 出现 18 次（它只被 10 个父对象直接引用，但经父树展开后叶出现 18 次）。所以「改一个对象会波及多少 transition」要看叶出现与策略数，不是只看直接入度。
- **未使用 / 仅孤儿**：#121037、#121038、#121061、#121255 从未在任何树；8 个只出现在 50 条孤儿 transition（0 策略引用）的树里，名单见 §2.4。91 个在用树出现，另 8 个只在孤儿树，4 个从未出现（91+8+4=103）。

### 4.4 上游入口：41 个策略 → 221 个槽位 → 210 条在用 transition；另 50 条孤儿

- 41 个 `TIAGeneralStrategy` 里 40 个有 `TransitionList`（#120254 是 0 条 transition 的测试策略）；`TransitionList` 共 **221 个槽位**，去重 **210 条**不同 transition（199 条×1 + 11 条×2）。全库 260 条 transition 中 **50 条**没有任何入边（不在任何策略列表里）。
- 159 条 Compare 根 transition 里：**127 条**在在用 transition 集合；**32 条**只属于孤儿（159−127）。在用树上 Compare 的 191 次叶出现 = 127 次根 + 64 次嵌套。
- 41 个策略中，**至少间接用到一个 Compare 的有 29 个**；12 个策略的 transition 树里 0 个 Compare（#119926、#119941、#119943、#119944、#120254、#121070、#121101、#121130、#121143、#121155、#121169、#121185；其中 #120254 只有 0 条 transition，其余如 #119926 / #121070 走 Phase/Wait）。父级结构细节见 `TIAGeneralStrategyTransition` 深度档案。
- 直接引用 #120334 的 12 个策略（按策略）：#119927、#119930、#119931、#119932、#119935、#119936、#119937、#119940、#119942、#119949、#119952、#121036。

### 4.5 共享排行（对象级；`叶用/叶全` = 在用树 / 全部树中的叶出现）

| 对象 | 字段签名 | 直接入度 | 叶用 / 叶全 | 不同在用 transition | 不同策略 |
|---:|---|---:|---:|---:|---:|
| **#120334** | v1=[6] v2=[8] op=3 mul=1.0 **add1=400** | **60** | 41 / 60 | 41 | **12** |
| #120551 | v1=[2] v2=∅ op=3 mul=1.0 add2=700 | 10 | 6 / 18 | 6 | 4 |
| #120673 | v1=[2] v2=∅ op=3 mul=1.0 add2=350 | 3 | 6 / 9 | 6 | 4 |
| #120581 | v1=[9] v2=∅ op=3 mul=1.0 add2=2.0 | 4 | 8 / 8 | 8 | 4 |
| #120910 | v1=[9] v2=∅ op=3 mul=1.0 add2=2.0 | 3 | 4 / 8 | 4 | 2 |
| #120890 | v1=[15] v2=[16] op=3 mul=1.0 | 1 | 5 / 5 | 5 | 1 |
| #120889 | v1=[14] v2=[13] op=1 mul=1.0 | 1 | 5 / 5 | 5 | 1 |
| #120662 | v1=[10] v2=∅ op=4 mul=1.0 | 2 | 5 / 5 | 5 | 3 |
| #120657 | v1=[13] v2=[14] op=2 mul=1.0 | 1 | 5 / 5 | 5 | 1 |
| #120894 | v1=[2] v2=∅ op=4 mul=1.0 add2=300 | 1 | 4 / 4 | 4 | 3 |
| #120655 | v1=[2] v2=∅ op=4 mul=1.0 add2=200 | 1 | 3 / 4 | 3 | 1 |
| #120496 | v1=[2] v2=∅ op=3 mul=1.0 add2=500 | 3 | 3 / 3 | 3 | 3 |
| #120535 | v1=[5] v2=[6] op=4 mul=1.2 | 2 | 3 / 3 | 3 | 1 |
| #120536 | v1=[5] v2=[6] op=5 mul=0.9 | 2 | 3 / 3 | 3 | 1 |
| #120912 | v1=[5] v2=[6] op=2 mul=0.9 | 1 | 2 / 3 | 2 | 2 |
| #120913 | v1=[9] v2=∅ op=3 mul=1.0 add2=2.0 | 1 | 2 / 3 | 2 | 2 |
| #120908 | v1=[5] v2=[6] op=2 mul=0.9 | 1 | 2 / 3 | 2 | 1 |

- 不同策略数分布（103 个对象）：0×12（4 个从未出现 + 8 个只在孤儿）、1×81、2×3（#120910/#120912/#120913）、3×3（#120496/#120662/#120894）、4×3（#120551/#120581/#120673）、12×1（#120334）。合计 103。
- **`#120334` 一骑绝尘**：直接 60 条 transition（52→#120335、4→#120548、4→#120561）、在用 41 条、12 个策略。它也是唯一带 `AddToValue1`、唯一 `Value2=[8]` 的对象。**改它之前必须先克隆整条路径。**

### 4.6 T-34 / 单位链：0 命中

见 §1.2。补充：`data/editor/project.json` 不含任何策略对象；`docs/modules/deep/TIAGeneralStrategyTransition.md` §1 也记录 T-34 BFS 0 命中。不要在 `/unit` 页面找它，也不要用单位模块编辑器改它。

---

## 5. 典型样本（全值）

### 5.1 共享王 #120334：唯一带 AddToValue1 的阈值门

```text
TSequenceCondition_Compare #120334
  Value1=[6]  Value2=[8]  Operator=3  Multiplicator=1.0  AddToValue1=400.0
```

- 直接入边 60 条全部是 `TIAGeneralStrategyTransition.Condition`（60 个不同 transition）；叶出现 60；在用 41 条 transition；间接 12 个策略（§4.4）。
- 60 条的目标生成器：**#120335×52、#120548×4、#120561×4**。#120335 的 GeneratorList = `Defense, Capture, Supply, Defense, AirStrike, AirStrike, Wait, AirStrike`（52 次指向）；#120548 与 #120561 都为 `Capture, Defense, AirStrike, Defense`（各 4 次）。19 条是孤儿（不在任何策略）。
- **改法**：任何想改 #120334 的编辑都必须克隆它并把克隆的 60 条边中你要的那几条重新指过去（不能只改 1 条父 transition，因为它本身被 60 个父引用）。最小安全路径：克隆策略 → 克隆 transition → 只把克隆 transition 的 Condition 指向克隆 Compare；保留原对象不动。
- 它的唯一性（add1=400）、最高共享（60）、以及 52 条指向 #120335 的集中度，让它看起来像一个「回退 / 保守」门——但「#120334 何时为真」没有实测，属开放问题。

### 5.2 攻 / 守对偶：#120374 与 #120376（AI Defense Progressive #119932）

| transition | Condition | Value1 | Value2 | Operator | Multiplicator | 其他 | Origine | Destination |
|---:|---|---:|---:|---:|---:|---|---:|---:|
| #120003 | **#120374** | [5] | [6] | 2 | 0.8 | — | #120373 | #120375 |
| #120004 | **#120376** | [5] | [6] | 3 | 1.2 | — | #120373 | #120377 |

- 两条 transition 同属策略 #119932，Origine 都是 #120373；目标：#120375 的 GeneratorList = `Capture×2, Defense, Supply, AirStrike×2, Attack`，并带 `FrontLineType=1`、`ForcedFrontlineRatio=0.6`；#120377 = `Capture, Defense, Capture, Supply, AirStrike×2`（没有 Attack，无 FL）。
- 这是全库最有语义味道的一对：`(5,6,op2,mul0.8)` → 带 Attack + 前线的进攻态；`(5,6,op3,mul1.2)` → 没有 Attack 的守势。如果 `Multiplicator` 乘在 Value1 上且 op2≈>、op3≈<，这正好读成「5 的加权值 > 6 → 转攻；否则转守」。**但枚举名、乘的位置、OP 映射均未证，只能当实验假设。**
- 这两条的字段各有很多完全相同的副本（`v1=5,v2=6,op2,mul0.8` 共 10 个对象；`op3,mul1.2` 共 16 个对象），所以改条件前务必确认你改的是 **#120374 / #120376** 这两个 id，而不是某个同字段副本（§2.3、附录 B）。

### 5.3 嵌套叶 #120581：And(Compare(9,∅,op3,add2=2.0), Wait(180))

```text
#119965 (strategy #119927 AI Defense Progressive)
  Condition → TSequenceCondition_And #120332
      Condition1 → TSequenceCondition_Compare #120581
                     Value1=[9] Value2=∅ Operator=3 Multiplicator=1.0 AddToValue2=2.0
      Condition2 → TSequenceCondition_Wait #120582 (Time=180)
  Origine=#120325  Destination=#120333
```

- #120581 直接被 And #120332、#120380、#120420、#120464 的 Condition1 引用（4 条），叶出现 8 次、在用 8 次、4 个策略；同字段的还有 #120910/#120913 与 3 个不可达副本 #121037/#121038/#121255。 
- 同策略的 #119966 也把 #120332 当根（自环 #120333→#120333）。#119965 的 Condition2 是 Wait(180)；按 op3≈< 的推测读法，这两个 transition 共同把「Value1=9 的某个量 < 2.0 且已等 180」当作门（仅推测）。
- 改它要先克隆 And、Wait、Compare 以及父 transition/策略；只改 Compare 而留 And 会因共享影响 4 条父边、进而 8 次叶出现。

### 5.4 全库唯一的 Or / Not 树（#119950）与嵌套比较

`#120516` 是全库唯一 `TSequenceCondition_Or`，被 strategy #119950 的 transitions #120269 / #120270 直接当根，也被 Not #120520 当孩子（#120271 / #120272 / #120273）。完整表达式（附对象 id）：

```text
Or #120516 (
  Compare #120657  Value1=[13] Value2=[14] Operator=2 Multiplicator=1.0,
  And #120658 (
    Compare #120889 Value1=[14] Value2=[13] Operator=1 Multiplicator=1.0,
    Compare #120890 Value1=[15] Value2=[16] Operator=3 Multiplicator=1.0
  )
)
Not #120520( Or #120516(...) )
And #120519( Not #120520(...), Compare #120660 Value1=[9] Value2=∅ Operator=1 Multiplicator=1.0 )
And #120512( Wait #120654(Time=1), Compare #120655 Value1=[2] Value2=∅ Operator=4 Multiplicator=1.0 AddToValue2=200.0 )
```

- 这个 Or 树里的 4 个 Compare（#120657/#120889/#120890/#120660）**只作嵌套叶**，作过根的 83 个对象不含它们；#120660 还是两个「既无 Value2 也无 AddTo」的对象之一。全库只有这里出现 `Value1=13/14/15` 和 `Value2=16`。
- `#120271` / `#120273` 的 condition 树含 4 个 Compare 叶（全库最多）；`#120274` 是 `And(Wait(1), #120655)`，其中 #120655 的 add2=200.0。
- 语义联想（不证）：13–16 这一组只在同一棵 Or/Not 树里使用，更像 4 个「阵营/阶段/状态」量；op1 只在这里与 #120660 出现。不要用这组号去套其它语境。

### 5.5 未引用 / 孤儿样本

- #121037、#121038、#121255：`Value1=[9]`, `Value2=∅`, op3, mul1.0, add2=2.0；**0 直接入边、0 叶出现**；与 #120581/#120910/#120913 字段完全一致。
- #121061：`Value1=[5]`, `Value2=[6]`, op4, mul1.2；直接入边 2 条（#121062 Not.Condition、#121063 And.Condition2），但 #121062/#121063 都不在任何 transition 树里 → 叶出现 0。
- 8 个只在孤儿 transition 树中的对象：#121284、#121287、#121288、#121307、#121310、#121311、#121312、#121313（字段见附录 A；多为 5/6 对偶的常规变体）。它们不是「活跃策略的条件」，不要按它们的内容去推断哪个策略会触发。

---

## 6. 共享与影响半径（改之前必读）

1. **按对象 id 共享，不按字段相等共享**。103 个对象只有 33 种字段签名；16 个对象字段逐字相同（`5,6,op3,mul1.2`），但它们互不关联。改某个 id 只影响指向该 id 的父对象；反之，**要找「模板」不能只看字段，要看 id 的父引用**。不要因为两个对象同字段就以为改一个会同步另一个。
2. **最热的 #120334**：60 条直接入边（60 个 transition）、12 个策略、41 条在用 transition。它带唯一 `AddToValue1=400`，且是唯一 `Value2=8` 的对象。改它=影响 12 个策略的 60 条边中的若干，未克隆不要碰。若只想给某策略改，必须克隆 strategy → transition → Compare 整条路径，并把 transition 的 Condition 指向克隆 Compare。
3. **第二梯队**：#120551（10 条入边、18 次叶出现、4 策略）、#120581（4/8/4）、#120673（3/9/4）、#120910（3/8/2）、#120496（3/3/3）、#120662（2/5/3）、#120894（1/4/3）。榜单见 §4.5；这些对象也最好「克隆 + 重指」而不是原地改。
4. **直接入度低估**：#120551 只被 10 个父对象直接引用，但 18 次叶出现；#120673 直接 3、叶 9；#120910 直接 3、叶 8。因为 And 树被多个 transition 共享，同叶多次展开。**改对象前用 page 的叶出现 / 策略数估计半径，而不是只数 parent。**
5. **反向的陷阱**：一个 Compare 是某 transition 的根，不代表它「只属于该 transition」——#120334 的 60 条根全部是 `Condition` 边，但属于 60 个不同 transition / 12 个策略。`TransitionList` 中同一个 transition 也可能出现在两个策略里（11 条 transition ×2）。
6. **把整个路径一起克隆**：`TIAGeneralStrategy` → `TransitionList` → `TIAGeneralStrategyTransition` → `Condition`（复合条件的 And/Or/Not 子节点也都要克隆）→ `TSequenceCondition_Compare`。只克隆 Compare 不克隆父 transition，等于对原 transition 做原地修改；只克隆 transition 而不克隆 Compare，仍在改共享的 Compare。
7. **测一次再改**：本类的运行时语义全是推测。任何要改条件数值的尝试，先在克隆策略上、以一条可观察的 transition 为目标，做「单变量 + 对照」实验（§10），不要把未经证实的「2=>、3=<、mul 乘左」当定论写进数据注释。

---

## 7. 语义：数据支持的倾向性读法（全是推测，不是官方）

> 枚举名在 EXE / RTTI / 本地化字典 / 社区都没有找到（EXE 只有 RTTI 类型名 `TSequenceConditionValues` / `TOperatorType`，没有成员字符串）。下表只用于「选实验」，**不能**当编辑器说明书或改模依据。

| 观察（数据事实） | 倾向性读法（未证） | 反例 / 保留 |
|---|---|---|
| `(Value1=5, Value2=6)` 占 71/103；op2 多为 mul 0.8–1.6，op3 多为 mul 1.0–2.0；`op2,mul0.8`→进攻态、`op3,mul1.2`→守势（#119932） | 5/6 像「我 / 敌」两方的某种战力/规模量；op2≈`>`、op3≈`<`；`Multiplicator` 乘在「我方」一侧，`Value1*mul` 与 `Value2` 比 | 没有读到任何运行时值；5/6 也可能是别的成对量（控制区、占分、单位数）。乘在 Value2 上也能拟合部分数据。 |
| `Value1=2` 的 10 个对象都只写 `AddToValue2`，阈值 150/200/300/600/900（op4）与 280/350/500/700（op3）；`Value1=9` 的 6 个 op3 写 add2=2.0 | 2 像「时间 / 进度」量，阈值像秒（150–900）；op4≈`≥`、op3≈`<`；9 像「数量」量，阈值 2（个） | 也可能是资源/得分/指令点；add 的量纲与乘法位置未知。 |
| `Value1=1, Value2=3`（8 个，op2，mul 0.5–2.2）只在少数策略；`6 vs 5`（2 个，op2，1.2）反向 | 1/3 是另一对可比量（可能是兵力/控制区等）；5/6 是方向明确的成对量 | 无任何运行时外部数据可锚定；不能当作「1/3=兵力」。 |
| `13/14/15/16` 只出现在唯一 Or/Not 树（#120516），且 op1 只用在这里与 #120660 | 13–16 像一组状态/阵营标志（4 个枚举值成组使用）；op1 可能是「相等」类 | 样本只有 1 个策略；op1 也许不是相等。 |
| op4 / op5 的样本少（8 / 1 个对象），op4 在 (5,6)×2 与 (2,∅)×5、(10,∅)×1 | op4/op5 可能是 `≥` / `≤` 之类的非严格比较 | 没有自然实验能区分 op4=≥ 还是 ≤；op5 只有 #120536 一个样本。 |
| `Value2` 缺省 18 个：16 写 add2、2 都不写 | 缺省 Value2 不是「自动 0」，更可能表示「右值由 AddToValue2 常量给出」或「无右值」 | 2 个裸对象（#120660/#120662）没有 add2/Value2，怎么求值完全未知。 |

---

## 8. 怎么用 / 怎么改

**先分清层**：本类在 IAStrat 全局「通用策略」层（`TIAGeneralStrategy` → `TransitionList` → `TIAGeneralStrategyTransition.Condition`），不是单位的 `IAStratModule`（那是 `TIAStratModuleDescriptor` / `TIAStratController`）。`/unit` 的 T-34 链里没有它；当前 `data/editor/project.json` 也没有导入任何策略对象。因此：

1. **定位**：在表编辑器 / NDF 对象层打开一个 `TIAGeneralStrategy`（40/41 有 `TransitionList`；不要拿 0 条 transition 的测试策略 #120254 学）。点它的 transition → `Condition`。根可能是 Compare（159 条）或复合条件。根 Compare 的字段直接可读；嵌套 Compare 要顺 And/Or/Not 的 `Condition1` / `Condition2` / `Condition` 往下点。
2. **选模板**：不要从零造 enum 值。先找「同样 (Value1, Value2) 且 Operator/Multiplicator 接近你想要」的既有对象克隆，再只改需要变化的字段：
   - 5/6 对偶：`#120374`（op2,0.8）、`#120376`（op3,1.2）、`#120330`（op2,1.1）、`#120328`（op3,1.2，有 16 个同字段副本可当对照）。
   - 2 时间/阈值样：`#120551`（op3,add2=700）、`#120496`（op3,500）、`#120673`（op3,350）、`#120534`（op4,150）、`#120655`（op4,200）、`#120894`（op4,300）、`#121059`（op4,600）、`#120550/#120562`（op3,280）。
   - 9 / 2.0 样：`#120581`（活，8 次叶出现）、`#120910`、`#120913`。
   - 唯一 add1 样：`#120334`（**别名对象，克隆前先读 §6**）。
3. **克隆顺序**（必须整条链）：
   - `TIAGeneralStrategy` → 克隆；
   - `TransitionList` 里要改的那条 `TIAGeneralStrategyTransition` → 克隆（只改原 transition 也会影响共享它的另一个策略，如 11 条被两个策略共用的 transition）；
   - 它的 `Condition`（若是复合条件，And/Or/Not 的每个孩子 → 递归克隆）→ 克隆；
   - 目标 `TSequenceCondition_Compare` → 克隆；
   - 把克隆路径上的指针逐级重指：克隆 transition.Condition → 克隆 Compare；克隆策略.TransitionList 的那一项 → 克隆 transition。原对象一律不改。
   - 引用共享的其它孩子（如 And 的 Wait / 另一个 Compare）若也需要改才克隆，否则可继续共享；但要知道你改了它们会波及其它策略。
4. **改值规则（数据支持的最大安全范围）**：
   - `Value1` / `Value2` 必须是 `List<Int32>`，现网全部长度 1；写 `[5]`。只用出现过的号（1,2,3,5,6,8,9,10,13,14,15,16）；不要填 4/7/11/12（未观测，可能非法）或任意整数。
   - `Operator` 只用 1–5；`Multiplicator` 用 Float32（1.0/0.8/1.2/1.1/0.9/1.5/1.6/2.0/2.2/0.5 是现网档位）。
   - `Value2` 和 `AddToValue2` 现网**没有共存**；要阈值常量时照原版省略 Value2，只写 AddToValue2。`AddToValue1` 现网只在 #120334 与 Value2=[8] 共现。
   - 不要为了「看起来完整」把缺省 Value2 补 0；不要给无 add1 的对象加 add1 后当原版语义。
5. **验证**：重算新对象的直接入边、叶出现、策略数；确认新 Compare 至少被一条在用 transition 的树可达（不是孤儿）；确认没有意外改到原 id。如果写回 NDF，重新解析核对数值（Float32 读回误差正常）。
6. **测试**：语义未定，先把要改的条件放到§10 的实验里；由 lead 统一测试通道执行，本文档没有启动游戏。

---

## 9. 常见坑（TL;DR）

- **#120334 是最热对象**（60 条直接入边 / 41 条在用 transition / 12 个策略 / 唯一 add1=400）：原地改会串到 12 个策略。克隆整条路径。
- **字段相同 ≠ 同一个对象**：103 个对象 33 种签名，19 种只有 1 个；16 个对象逐字相同（5,6,op3,mul1.2）。要找共享关系看 id / 入边；不要以为改 #120374 会改 #120376 或某个同字段副本。
- **入度 ≠ 叶出现**：#120551 直接 10 条但叶出现 18 次；#120673 直接 3、叶 9。#120334 的 60 条根边分散在 60 条 transition 上，41 条在用、19 条孤儿。
- **Value2 缺省 18 个不是 0**：16 个用 AddToValue2 替代（阈值量 150–900 / 2.0 两套量纲），2 个两者都无（#120660/#120662）。现网 0 个同时有 Value2 和 AddToValue2。
- **枚举不是数字**：Value1/Value2 是 `TSequenceConditionValues` 下标（RTTI），Operator 是 `TOperatorType` 下标；数据中只出现 Value 的 12 个号、Operator 的 1–5。成员名、映射都不在 EXE/RTTI/本地化/社区里；不要按大小推断关系或把 4/7/11/12 当作「未用所以可填」。
- **语义全是推测**：2/3 的方向、mul 乘哪侧、AddToValue 加的时机、缺省 Value2 的默认，全部没有实测。写在文档里的假设都要标「推测」。
- **Float32**：1.2 读回 `1.2000000476837158`，0.8→`0.800000011920929`，不是坏数据；比较请用 float32 容差。Multiplicator 没有 0 / 负数样本。
- **本类不在单位链**：T-34 BFS 295 个对象 0 命中；改本类对单位属性（火力/装甲/视野等）没有任何引用路径。不要拿 `/unit` 找它。
- **不要混淆兄弟类**：`TSequenceCondition_Phase`（PhaseType=2 全部）、`TSequenceCondition_Wait`（Time 1–360）、`TSequenceCondition_CmdInDeck`（0 属性）、And/Or/Not（内部节点）。`TSequenceConditionDescriptor` 只是 RTTI 基类，不是 NDF 类。
- **4 个从未出现 + 8 个只在孤儿**：它们仍是有字段的合法对象，但没有任何在用策略走到；别按它们的内容推策略行为，也别把它们当「待修复 bug」（可能是旧数据 / 未来内容）。
- **唯一 Or 树 #120516、唯一 Not → Compare 是 #121062 → #121061（而且不可达）**：不要把「Not 孩子」当作活样本；活的 Not #120520 指向 Or #120516。
- **测试先行**：本类所有语义判断都应进入 §10 的实验，不允许把推测直接设为 `deep_done` 语义结论。

---

## 10. 实验规格（全部 `not_run`，交 lead 统一测试通道）

> 前提：子 Agent 不启动游戏；以下均由 lead 的测试通道执行。通用基线：克隆 `TIAGeneralStrategy` 及整条路径；同图/同难度/同种子 AI 对 AI 至少 3 局；记录 transition 触发 / Destination 的宏观行动清单变化；对照不改。

### CMP-T1 `CMP-T1-operator-enum` — Operator 1–5 语义映射

- **做法**：基线 AI Defense Progressive #119932（#120003 → #120374 `v1=5,v2=6,op2,mul0.8`；#120004 → #120376 `v1=5,v2=6,op3,mul1.2`；Origine #120373）。克隆策略，在克隆里把 #120003 的 Compare 克隆并依次改 `Operator` 为 1 / 3 / 4 / 5（其余字段不动；`Operator` 原本 2），每个变体独立存档；另做一个「#120003 删掉、只留 #120004」和一个「#120004 的 op 改为 2」的对照。观察 #120373 是否 / 何时切到 #120375（攻，带 Attack/FL）还是 #120377（守，无 Attack），或不再切。
- **判读**：若 op2→op3 让同一状态从进攻分支翻到守势分支，说明 2/3 是相反方向（支持 2≈>、3≈<）；op1/4/5 出现额外分支可给出 ≥/≤/== 的候选映射。全部不变 → 该字段不生效或这些值非法。
- **状态**：not_run（未启动游戏；按 DEEP_PLAN §2 由 lead 统一测试通道执行）。

### CMP-T2 `CMP-T2-multiplicator` — Multiplicator 的剂量反应（乘在哪一侧 / 阈值方向）

- **做法**：克隆 #119932 与 #120003/#120374，把 `Multiplicator` 依次改成 0.5 / 0.8 / 0.9 / 1.0 / 1.1 / 1.2 / 1.5 / 1.6 / 2.0 / 2.2（其他不变；op2）。另做 op3 对应变体（从 #120376 出发 mul 1.2 → 0.8/1.0/1.2/1.6/2.0）。记录从 #120373 切到 #120375 / #120377 的时点与频率；如测试通道能记录游戏内数值（时间、单位数、前线上方量），同时记录当时的 `5`/`6` 读数（若允许）。
- **判读**：mul 变化使切换在阈值附近翻转 → 乘数参与阈值；若翻转点与 `Value2/Value1` 之比一致（如 6/5=1.2）→ 支持乘在 Value1 上；若与 `Value1/Value2` 一致 → 乘在 Value2 上；若只放大差异不翻转 → 位置不同。无反应 → 乘数可能仅在特定 op 才用。剂量反应表用于拟合公式（不预设）。
- **状态**：not_run。

### CMP-T3 `CMP-T3-addthreshold` — AddToValueX 的加法 / 阈值语义

- **做法**：A) 克隆 #119932 使用 #120334 的 transition（如 #120011，#120334 `v1=6,v2=8,op3,mul1.0,add1=400`），将它换成克隆 Compare，`AddToValue1` 依次 0 / 400 / 4000 / 40000；保留 `Value2=[8]`。B) 克隆 #120551（`v1=2,∅,op3,mul1.0,add2=700`，在用 6 条）的 Compare，`AddToValue2` 改 70 / 700 / 7000；观察进入使用它的 transition 的时点/频率。C) 把 #120334 的 `AddToValue1` 改 400 但把 Value2 同步清空（以对照是「左加」还是「右阈值」）。
- **判读**：阈值改 10 倍时切换时点/门槛是否按比例推迟 → add2 是时间/数值阈值；若改 add1 要远大于 400 才变 → 它是加法而不是替代值；B 若 700→70 门槛提前 → 支持「时间量 2 对阈值」的猜测（仅在 T4 也支持时才写）。
- **状态**：not_run。

### CMP-T4 `CMP-T4-missing-value2` — 缺省 Value2 与 AddToValue2 的默认行为

- **做法**：克隆 #120551 的 Compare：#120551 是 `Value1=[2], 无 Value2, op3, mul1.0, add2=700`。变体 A：删掉 `AddToValue2`（Value2 也不加）；变体 B：保留 `AddToValue2=700` 并加 `Value2=[0]`；变体 C：删掉 add2 并加 `Value2=[6]`；变体 D：原样（基线）。把变体分别接到使用 #120551 的在用 transition（#120292、#120294、#120301、#120303、#120307、#120309）之一，或克隆父 Condition。观察加载是否成功、是否永远真/假、触发时点是否变化。
- **判读**：A 若永不触发 → 缺省不是 0；A 若与 D 一样 → AddToValue2 只是优化写法的别名；B 若加载失败/行为变 → Value2 与 AddToValue2 不能共存；C 若等价把阈值当枚举下标 → 量纲不同。加载失败本身就是坑的答案。
- **状态**：not_run。

### CMP-T5 `CMP-T5-value-enum-meaning` — Value1/Value2 枚举下标的所指

- **做法**：在能记录 transition 触发与战场状态的测试通道里，跑 #119950 的 Or/Not 树（#120269/#120270/#120271/#120272/#120273，含 13/14/15/16 与 #120660 Value1=9）和 #119932 的 5/6 分支。在每次触发时快照并记录：游戏时间、双方单位数/战力、控制区/分数、指挥点、是否 phase、前线位置等。做相关分析 / 条件概率；或做因果实验：人为把某指标（如某方单位数）改到高低两档，看哪组 Compare 先翻。
- **判读**：哪项状态在阈值附近与 5/6、2、9→2.0、13–16 的行为一致 → 候选枚举语义；不一致就记「未知」。不要在未得分前把猜测写进 KB。若测试通道做不到状态日志，标 blocked（不让猜测变为结论）。
- **状态**：not_run。

### CMP-T6 `CMP-T6-clone-shared-120334` — 共享 120334 的隔离与影响半径

- **做法**：克隆 #119932；把克隆策略里 4 条直接指向 #120334 的 transition 的 Condition 依次替换为克隆 Compare（除 id 外字段相同），原 #120334 不动。A=原版；B=只换克隆策略的引用；C=独立 mod 直接改原 #120334 的 Operator（3→2）再跑另一个不相关策略（如 #119927、#119949）。记录 #120335/#120548/#120561 的切换频率与受影响策略数。
- **判读**：B 只改一个策略 → 克隆隔离成立；C 影响 12 个策略 → 共享半径；若 B 无变化 → 替换失败或 #120334 不生效。同时验证「直接改=波及」的坑。
- **状态**：not_run。

### CMP-T7 `CMP-T7-tree-composition` — Compare 在 And / Or / Not 树中的布尔合成（可选）

- **做法**：用 #119950 的 Or 树（#120516）与 #119932 的 `And(Compare, ...)`（#120332）。把其中 1 个 Compare 的字段改成恒真（或删掉该 Compare 换成 Phase(2) / Wait(1) 的已知真/假条件，若存在）做真值表；观察 Or / Not / And 的组合结果。也可使用「改 Operator 到与前两者相反的值」来制造 3 个分支重叠。
- **判读**：若 Or=至少一个为真、Not=取反、And=都真，则组合逻辑如常；若出现短路或求值顺序依赖，记录。该实验不解决枚举语义，只确认布尔合成 / 条件树的可测性。
- **状态**：not_run。

---

## 11. 未决问题（open questions）

1. **TSequenceConditionValues 枚举成员名与 1..16 的语义**：数据只出现 12 个号（Value1 的 1,2,5,6,9,10,13,14,15；Value2 的 3,5,6,8,13,14,16），没出现 4/7/11/12；不知道枚举总数、成员名，也不知道两列是否同一子集 / 哪个号是「己方 / 敌方」。
2. **TOperatorType 1–5 的映射**：只有 5 个数字；op2/3 的方向性有弱证据（§5.2），op1/4/5 无证据。是否就是 <、>、<=、>=、== 之类的 5 个关系？数值顺序与含义都不知道。
3. **Multiplicator 的乘位与时机**：乘在 Value1 还是 Value2、还是乘在比较结果上？乘法在 AddToValue 之前还是之后？是否对两个 Value 的枚举原始数值（不是上下文读值）做运算？无实测。
4. **AddToValue1 / AddToValue2 的语义**：是「给上下文值加偏移」「给枚举下标加偏移」「直接作为阈值」，还是「乘后的修正」？唯一 add1=400 与 16 个 add2 的数值量纲完全不同（400 vs 2.0/150–900），是两套语义还是同一机制？未测。
5. **缺省 Value2 的行为**：16 个用 AddToValue2 的 vs 2 个两者都无的（#120660/#120662）分别怎么求值？缺省是否等于 0、False、跳过比较，还是加载错误？未测。
6. **Value1 / Value2 为何是 evector<TSequenceConditionValues> 而不是单个枚举值**：可能支持多个「值」按某种方式组合（AND / OR / 取和 / 跨阵营），也可能只是通用容器遗留。数据 100% 长度 1，无法验证。
7. **运行时上下文与重求值时机**：Compare 的两个量来自哪里（全局 / 阵营 / 前线 / 玩家），多久求值一次，Compare 树是否被缓存，transition 是否按 TransitionList 顺序短路？只有 RTTI 线索（TIAStratEngine_Strategic、TSequenceConditionInstance_*），无代码/文档。
8. **Compare / Phase / CmdInDeck 没有 TSequenceConditionInstance_* 的 RTTI 类**：re_rtti 只有 Instance_And / Not / Or / Wait；它们是基类直接求值、被内联，还是这份 RTTI 抽取不全？未见代码，未知。
9. **#120334 为什么是唯一带 AddToValue1 且唯一 Value2=8 的对象**：是设计成「6 vs 8+400」的专用回退门，还是历史遗留 / 手工阈值？60 条边里 52 条指向 #120335（偏守清单）、19 条孤儿，是否说明它是唯一全策略默认回退？未测。
10. **4 个从未出现 + 8 个只在孤儿树 + 10 个不可达条件对象**：它们为何存在（旧版本残留 / 未来内容 / 手工复制）？删掉或修好是否影响加载 / 策略选择？未测。
11. **为什么有 33 种签名 / 19 种单例 / 16 个同字段副本**：数据制作流程似乎按策略复制 Compare 而不是共享；是否存在「规范值对象」的惯例要求？无文档；不建议按字段相等重建共享。
12. **字段的可写性与加载校验**：改 Value 到未出现的号（4/7/11/12）、改 Operator 到 0/6、让 Value2 与 AddToValue2 共存、给缺省值补 0 —— 是加载失败、忽略还是静默生效？未测；先克隆，再逐一实验。
13. **`Value1=9` + `AddToValue2=2.0` 的量**是不是「某类单位的数量 ≥/≤ 2」、`Value1=2` 的 150–900 是不是秒、`13–16` 是不是四个状态？全是猜测（§7），需要运行时观测。

---

## 12. 证据与来源

### 12.1 关键证据（只读，2026-12-21 全量重算）

- **解析**：`core/ndf.py` / `core/ndf_explore.py` 读取 `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A...DC2C8`；126,019 对象 / 375 类 / 1,996 属性）；`n.classes[340] == "TSequenceCondition_Compare"`；103 个对象，id 120326–121313，全部 top。与 `data/reports/schema_reference.json`（L28184 起，objects 103；6 props）逐项一致。
- **属性填充**：Value1 103/103、Value2 85/103、Operator 103/103、Multiplicator 103/103、AddToValue1 1/103、AddToValue2 16/103。`Value1` 与有值 `Value2` 各 100% 恰好 1 个元素，元素类型全是 NDF `Int32`（不是 Int8 / Float32 / 字符串）。
- **数值分布（对象级）**：Operator {1:2, 2:45, 3:47, 4:8, 5:1}；Multiplicator 10 种（1.0:38, 1.2:21, 0.8:13, 1.1:10, 2.0:6, 1.6:6, 0.5:3, 0.9:3, 1.5:2, 2.2:1）；Value1 {5:71, 2:10, 1:8, 9:7, 6:3, 13/10/14/15:各1}；Value2 {6:71, 3:8, 5:2, 8/13/14/16:各1} + 缺省 18；AddToValue1 {400.0:1}；AddToValue2 {2.0:6, 280.0:2, 150/200/300/350/500/600/700/900:各1}。上述合计经 103 对象逐字段核对。
- **组合**：33 种六元组签名；最大同字段组 16 个（`v1=[5],v2=[6],op=3,mul=1.2`，id 列表见附录 B）；19 种只出现 1 次。`Value2` 与 `AddToValue2` 共现 0；`AddToValue1` 与 `AddToValue2` 共现 0；`AddToValue1`+`Value2` 共现 1（#120334）。18 个无 Value2 中 16 个有 add2、2 个两者都无（#120660/#120662）。
- **出引用**：103 个对象的全部 6 属性都不是 ObjectReference（List 元素是 Int32；其余 Int32/Float32）→ **0 条出边**。
- **入边（全库扫描，递归 List）**：193 条 / 100 个目标对象 / 191 个直接拥有者：`TIAGeneralStrategyTransition.Condition` 159（159 个）、`TSequenceCondition_And.Condition1` 14 + `.Condition2` 18（30 个 And）、`TSequenceCondition_Or.Condition1` 1、`TSequenceCondition_Not.Condition` 1。直接入度分布：0×3 (#121037/#121038/#121255)、1×78、2×16、3×3、4×1、10×1 (#120551)、60×1 (#120334)。无其它类/属性入边。
- **树遍历**：260 条 transition → Condition → 递归 And/Or/Not；Compare 叶出现 **248**（根 159 + 嵌套 89），其中在用 210 条 transition 树 **191**（根 127 + 嵌套 64）。出现过的对象 99 个（在用树 91 个）；从未出现 4 个；只在孤儿树 8 个（§2.4）。条件根类 Compare 159 / And 49 / Phase 40 / Wait 9 / Or 2 / Not 1；叶类合计 248 Compare / 54 Wait / 40 Phase / 4 CmdInDeck = 346。
- **角色**：只作根 79、只作嵌套 16、根+嵌套 4（#120496/#120535/#120536/#120551）、从未出现 4。
- **策略与共享**：41 个 TIAGeneralStrategy；221 个 TransitionList 槽位 → 210 个不同在用 transition（199×1 + 11×2）；50 条孤儿。不同策略数分布（103 对象）：0×12、1×81、2×3、3×3、4×3、12×1。Top：#120334 直接入度 60 / 叶 60 / 在用叶 41 / 41 条在用 transition / 12 策略；#120551 10/18/6/6/4；#120673 3/9/6/6/4；#120581 4/8/8/8/4；#120910 3/8/4/4/2；#120890/#120889/#120662/#120657 叶 5。完整表见 §4.5 / 附录 A。
- **样本**：#120334 的目标分布 120335×52、120548×4、120561×4；#119932 的 #120003 (#120374 5/6 op2 0.8 → #120375) 与 #120004 (#120376 5/6 op3 1.2 → #120377)；#119965 Condition = And #120332(Compare #120581(9,∅,3,1.0,add2=2.0), Wait #120582(180))；#120516 Or(#120657(13,14,op2,1.0), And(#120889(14,13,op1,1.0), #120890(15,16,op3,1.0)))；#120520 Not→#120516；#120519 And(Not#120520, #120660(9,∅,op1,1.0))；#120512 And(Wait#120654(1), #120655(2,∅,op4,1.0,add2=200))。均从对象全值解码（`core/ndf_explore.py` 的 render 语义）。
- **RTTI / EXE**：`archive/shelved/reverse_engineering/re_rtti.txt` L11932–12154（TSequenceConditionValues、TOperatorType、TSequenceGeneratorDescriptor、TIAGeneralStrategyTransition、ConditionInstance_*、TSequenceCondition_*）；`data/orig/WarGame3.exe.orig` 0x15f4880 `TSequenceCondition_Compare`、0x15f489c Value1、0x15f48a4 Value2、0x15f48ac Operator、0x15f48b8 Multiplicator、0x15f48c8 AddToValue1、0x15f48d4 AddToValue2；EXE 0x1b6ae60 起 `TSequenceConditionValues` RTTI。EXE 里没有枚举成员字符串（`TSequenceConditionValues` / `TOperatorType` 只有 RTTI 名字）。
- **T-34 / 编辑器**：T-34 #19914 BFS 295 对象、0 命中本类（也无任何 TSequenceCondition_* / TIAGeneralStrategy*）；`data/editor/project.json` 中 `TSequenceCondition_Compare` 0 次、`GeneralStrategy` 0 次。`data/editor/project.json` 不导入本类。
- **TIAStrat 相关数据**：`docs/modules/deep/TIAGeneralStrategyTransition.json` / `.md`（batch14，已核对）；旧浅层 `docs/modules/05-identity-logic.md:181–196` 只讲 `TIAStratModuleDescriptor`、`00-overview.md` 无本类；`docs/UNIT_SCHEMA.md:332` 只列本类 103/6 行。

### 12.2 来源清单

- `docs/modules/DEEP_PLAN.md` §2（L29–L47 深度档案格式）；`docs/modules/DEEP_QA.md`（必填键 / key_fields 覆盖全属性）。
- `data/reports/schema_reference.json:28184–28274`（TSequenceCondition_Compare：103 对象 / 6 属性）；同文件 27343–27393（TSequenceGeneratorDescriptor_Wargame）、27394–27443（TIAGeneralStrategyTransition）、27199–27250（TIAGeneralStrategy）。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）只读全量解析。复算脚本仅在 `%TEMP%`（`cmp_analysis*.py`、`cmp_rows.py`、`cmp_app.py` 等，不属仓库文件）。
- `docs/UNIT_SCHEMA.md:332`（本类行）、`:313`（TIAGeneralStrategyTransition）、`:348`（TIAGeneralStrategy）、`:350`（Phase）、`:354`（And）、`:489`（Not）。
- `docs/modules/00-overview.md:16/46`（旧总览 / 第 22 槽 IAStratController → TIAStratModuleDescriptor）；`docs/modules/05-identity-logic.md:181–196`（旧浅层 TIAStrat 节，无 Compare）；`docs/NDF_DATA_GRAMMAR.md`；`docs/UNIT_AUTHORING_GUIDE.md`。
- `docs/modules/deep/TIAGeneralStrategyTransition.json` / `.md`（batch14 深度档案；§2.3 的 Compare 字段分布 / 共享；用于交叉核对，本档独立重算）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L11864–11869, L11932–11939, L12053–12059, L12108–12154（TSequenceConditionValues / TOperatorType / TSequenceCondition_* / ConditionInstance_*）。
- `data/orig/WarGame3.exe.orig` 只读字符串（0x15f4880 字段块；0x1b6ae60 RTTI 区）。SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。
- 社区：官方 Eugen **Steel Division: Normandy 44 Modding Manual**（`https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf`，2026-12-21 直接访问为 404，但搜索索引的摘要仍载明 AI 节：「The AI navigates from one TSequenceGeneratorDescriptor to another depending on TIAGeneralStrategyTransition」/「A TSequenceGeneratorDescriptor describes the AI's priorities while it is active」）。**这是 SD44 的文档，不是 WGRD 的，且没有描述 Compare 字段**；只作为「AI 策略 = 生成器 + transition 图」的旁证。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（units/index/decks 等）：grep `GeneralStrategy` / `TSequence` / `IAStrat` / `TSequenceCondition` 0 命中（Toolkit 只讲单位级 IAStrat）。
- `archive/research/rd_mod-src/development/docs/*.md`：grep `GeneralStrategy` / `TSequenceCondition` / `SequenceCondition` 0 命中；`DATA_MODEL.md:78` 仅有单位级 IAStratModule。
- 2026-12-21 web_search：`TIAGeneralStrategyTransition` / `TSequenceCondition_Compare` / `TSequenceConditionValues` / `TSequenceCondition` / `Wargame AI strategy generator` 等无本类/字段专页；grep.app API 返回 429 / 超时。Steam 讨论「Modding AI and game speed」只谈单位 IAStrat，无本类。
- 仓库内只读重算（未启动游戏）：`core/ndf.py`、`core/ndf_explore.py`、`core/schema_reference.py` 的数据与计数；T-34 BFS 295 对象 0 命中；`data/editor/project.json` 0 命中。

### 12.3 方法与边界

- 全部统计来自对 `everything.ndfbin` 的只读 Python 重算：class → objects → props → 递归 List / ObjectReference 扫描；条件树遍历按 `TIAGeneralStrategyTransition.Condition` 为根、`And/Or/Not` 的 child 引用递归；`在用` = `TIAGeneralStrategy.TransitionList` 中出现过的 transition 集合（210 条），`孤儿` = 其余（50 条）。
- 「入度 / 叶出现 / 策略数」分别指：直接 ObjectReference 入边数 / 条件树展开后的叶出现次数 / 经在用 transition 间接用它的不同 TIAGeneralStrategy 数。三者口径不同，文中每次都给其中一个或多个，不要混用。
- 「语义」全部标为推测；没有反编译、没有运行游戏、没有动 NDF。EXE 只做只读字符串检索（字段名 / RTTI）；模板函数与求值公式未反编译。
- 字典文件 / 本地化的检索未发现 `TSequenceConditionValues` 的成员字符串（EXE 的 RTTI 只给类型名）；若后续找到官方枚举名，请回填并复核 §7。

## 附录 A · 103 个实例全表（按对象 id 升序）

> `角色`：根 = 只作某条 transition.Condition 的根；嵌 = 只作 And/Or/Not 的后代；根+嵌 = 两者都有；未用 = 不在任何 transition 条件树。`入度` = 全库直接 ObjectReference 入边数。`叶用/叶全` = 在 210 条在用 transition 树中的叶出现次数 / 在全部 260 条树中的出现次数。`用边` = 引用到它的在用 transition 条数。`策略` = 经在用 transition 间接用它的 TIAGeneralStrategy 数。

| id | Value1 | Value2 | Op | Mul | Add1 | Add2 | 角色 | 入度 | 叶用/叶全 | 用边 | 策略 |
|---:|---|---|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 120326 | 5 | 6 | 2 | 0.8 | — | — | 根 | 2 | 2/2 | 2 | 1 |
| 120328 | 5 | 6 | 3 | 1.2 | — | — | 根 | 2 | 2/2 | 2 | 1 |
| 120330 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120331 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120334 | 6 | 8 | 3 | 1 | 400 | — | 根 | 60 | 41/60 | 41 | 12 |
| 120339 | 5 | 6 | 2 | 0.8 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120341 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120343 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120344 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120350 | 1 | 3 | 2 | 0.8 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120352 | 1 | 3 | 2 | 0.5 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120358 | 5 | 6 | 2 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120360 | 5 | 6 | 3 | 2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120362 | 5 | 6 | 2 | 1.6 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120363 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120366 | 5 | 6 | 2 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120368 | 5 | 6 | 3 | 2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120370 | 5 | 6 | 2 | 1.6 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120371 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120374 | 5 | 6 | 2 | 0.8 | — | — | 根 | 2 | 2/2 | 2 | 1 |
| 120376 | 5 | 6 | 3 | 1.2 | — | — | 根 | 2 | 2/2 | 2 | 1 |
| 120378 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120379 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120384 | 5 | 6 | 2 | 0.8 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120386 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120388 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120389 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120392 | 1 | 3 | 2 | 0.8 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120394 | 1 | 3 | 2 | 0.5 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120398 | 5 | 6 | 2 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120400 | 5 | 6 | 3 | 2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120402 | 5 | 6 | 2 | 1.6 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120403 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120406 | 5 | 6 | 2 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120408 | 5 | 6 | 3 | 2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120410 | 5 | 6 | 2 | 1.6 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120411 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120414 | 5 | 6 | 2 | 0.8 | — | — | 根 | 2 | 2/2 | 2 | 1 |
| 120416 | 5 | 6 | 3 | 1.2 | — | — | 根 | 2 | 2/2 | 2 | 1 |
| 120418 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120419 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120424 | 5 | 6 | 2 | 0.8 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120426 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120428 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120429 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120432 | 1 | 3 | 2 | 0.8 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120434 | 1 | 3 | 2 | 0.5 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120438 | 5 | 6 | 2 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120440 | 5 | 6 | 3 | 2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120442 | 5 | 6 | 2 | 1.6 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120443 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120458 | 5 | 6 | 2 | 0.8 | — | — | 根 | 2 | 2/2 | 2 | 1 |
| 120460 | 5 | 6 | 3 | 1.2 | — | — | 根 | 2 | 2/2 | 2 | 1 |
| 120462 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120463 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120496 | 2 | — | 3 | 1 | — | 500 | 根+嵌 | 3 | 3/3 | 3 | 3 |
| 120503 | 5 | 6 | 2 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120505 | 5 | 6 | 3 | 2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120507 | 5 | 6 | 2 | 1.6 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120508 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 120527 | 2 | — | 4 | 1 | — | 900 | 根 | 1 | 1/1 | 1 | 1 |
| 120534 | 2 | — | 4 | 1 | — | 150 | 根 | 2 | 2/2 | 2 | 1 |
| 120535 | 5 | 6 | 4 | 1.2 | — | — | 根+嵌 | 2 | 3/3 | 3 | 1 |
| 120536 | 5 | 6 | 5 | 0.9 | — | — | 根+嵌 | 2 | 3/3 | 3 | 1 |
| 120550 | 2 | — | 3 | 1 | — | 280 | 根 | 1 | 1/1 | 1 | 1 |
| 120551 | 2 | — | 3 | 1 | — | 700 | 根+嵌 | 10 | 6/18 | 6 | 4 |
| 120562 | 2 | — | 3 | 1 | — | 280 | 根 | 1 | 1/1 | 1 | 1 |
| 120581 | 9 | — | 3 | 1 | — | 2 | 嵌 | 4 | 8/8 | 8 | 4 |
| 120655 | 2 | — | 4 | 1 | — | 200 | 嵌 | 1 | 3/4 | 3 | 1 |
| 120657 | 13 | 14 | 2 | 1 | — | — | 嵌 | 1 | 5/5 | 5 | 1 |
| 120660 | 9 | — | 1 | 1 | — | — | 嵌 | 1 | 2/2 | 2 | 1 |
| 120662 | 10 | — | 4 | 1 | — | — | 嵌 | 2 | 5/5 | 5 | 3 |
| 120673 | 2 | — | 3 | 1 | — | 350 | 嵌 | 3 | 6/9 | 6 | 4 |
| 120889 | 14 | 13 | 1 | 1 | — | — | 嵌 | 1 | 5/5 | 5 | 1 |
| 120890 | 15 | 16 | 3 | 1 | — | — | 嵌 | 1 | 5/5 | 5 | 1 |
| 120894 | 2 | — | 4 | 1 | — | 300 | 嵌 | 1 | 4/4 | 4 | 3 |
| 120908 | 5 | 6 | 2 | 0.9 | — | — | 嵌 | 1 | 2/3 | 2 | 1 |
| 120910 | 9 | — | 3 | 1 | — | 2 | 嵌 | 3 | 4/8 | 4 | 2 |
| 120912 | 5 | 6 | 2 | 0.9 | — | — | 嵌 | 1 | 2/3 | 2 | 2 |
| 120913 | 9 | — | 3 | 1 | — | 2 | 嵌 | 1 | 2/3 | 2 | 2 |
| 121024 | 5 | 6 | 2 | 0.8 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121025 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121026 | 5 | 6 | 3 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121027 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121037 | 9 | — | 3 | 1 | — | 2 | 未用 | 0 | 0/0 | 0 | 0 |
| 121038 | 9 | — | 3 | 1 | — | 2 | 未用 | 0 | 0/0 | 0 | 0 |
| 121044 | 5 | 6 | 2 | 0.8 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121045 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121046 | 5 | 6 | 3 | 1.5 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121047 | 5 | 6 | 2 | 1.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121059 | 2 | — | 4 | 1 | — | 600 | 嵌 | 1 | 1/1 | 1 | 1 |
| 121061 | 5 | 6 | 4 | 1.2 | — | — | 未用 | 2 | 0/0 | 0 | 0 |
| 121115 | 1 | 3 | 3 | 2.2 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121116 | 1 | 3 | 2 | 1.5 | — | — | 根 | 1 | 1/1 | 1 | 1 |
| 121255 | 9 | — | 3 | 1 | — | 2 | 未用 | 0 | 0/0 | 0 | 0 |
| 121284 | 6 | 5 | 2 | 1.2 | — | — | 嵌 | 1 | 0/3 | 0 | 0 |
| 121287 | 5 | 6 | 3 | 1.2 | — | — | 根 | 2 | 0/2 | 0 | 0 |
| 121288 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 0/1 | 0 | 0 |
| 121307 | 6 | 5 | 2 | 1.2 | — | — | 嵌 | 1 | 0/3 | 0 | 0 |
| 121310 | 5 | 6 | 2 | 0.8 | — | — | 根 | 2 | 0/2 | 0 | 0 |
| 121311 | 5 | 6 | 3 | 1 | — | — | 根 | 1 | 0/1 | 0 | 0 |
| 121312 | 5 | 6 | 3 | 1.2 | — | — | 根 | 2 | 0/2 | 0 | 0 |
| 121313 | 5 | 6 | 2 | 1.1 | — | — | 根 | 1 | 0/1 | 0 | 0 |

## 附录 B · 33 种字段签名（103 个对象按全字段去重）

| 对象数 | 字段签名 | 对象 id |
|---:|---|---|
| 16 | `v1=[5] v2=6 op=3 mul=1.2` | 120328, 120341, 120363, 120371, 120376, 120386, 120403, 120411, 120416, 120426, 120443, 120460, 120508, 121026, 121287, 121312 |
| 10 | `v1=[5] v2=6 op=2 mul=0.8` | 120326, 120339, 120374, 120384, 120414, 120424, 120458, 121024, 121044, 121310 |
| 10 | `v1=[5] v2=6 op=2 mul=1.1` | 120330, 120343, 120378, 120388, 120418, 120428, 120462, 121027, 121288, 121313 |
| 10 | `v1=[5] v2=6 op=3 mul=1` | 120331, 120344, 120379, 120389, 120419, 120429, 120463, 121025, 121045, 121311 |
| 6 | `v1=[5] v2=6 op=2 mul=1` | 120358, 120366, 120398, 120406, 120438, 120503 |
| 6 | `v1=[5] v2=6 op=2 mul=1.6` | 120362, 120370, 120402, 120410, 120442, 120507 |
| 6 | `v1=[5] v2=6 op=3 mul=2` | 120360, 120368, 120400, 120408, 120440, 120505 |
| 6 | `v1=[9] v2=— op=3 mul=1 add2=2` | 120581, 120910, 120913, 121037, 121038, 121255 |
| 3 | `v1=[1] v2=3 op=2 mul=0.5` | 120352, 120394, 120434 |
| 3 | `v1=[1] v2=3 op=2 mul=0.8` | 120350, 120392, 120432 |
| 2 | `v1=[2] v2=— op=3 mul=1 add2=280` | 120550, 120562 |
| 2 | `v1=[5] v2=6 op=2 mul=0.9` | 120908, 120912 |
| 2 | `v1=[5] v2=6 op=4 mul=1.2` | 120535, 121061 |
| 2 | `v1=[6] v2=5 op=2 mul=1.2` | 121284, 121307 |
| 1 | `v1=[10] v2=— op=4 mul=1` | 120662 |
| 1 | `v1=[13] v2=14 op=2 mul=1` | 120657 |
| 1 | `v1=[14] v2=13 op=1 mul=1` | 120889 |
| 1 | `v1=[15] v2=16 op=3 mul=1` | 120890 |
| 1 | `v1=[1] v2=3 op=2 mul=1.5` | 121116 |
| 1 | `v1=[1] v2=3 op=3 mul=2.2` | 121115 |
| 1 | `v1=[2] v2=— op=3 mul=1 add2=350` | 120673 |
| 1 | `v1=[2] v2=— op=3 mul=1 add2=500` | 120496 |
| 1 | `v1=[2] v2=— op=3 mul=1 add2=700` | 120551 |
| 1 | `v1=[2] v2=— op=4 mul=1 add2=150` | 120534 |
| 1 | `v1=[2] v2=— op=4 mul=1 add2=200` | 120655 |
| 1 | `v1=[2] v2=— op=4 mul=1 add2=300` | 120894 |
| 1 | `v1=[2] v2=— op=4 mul=1 add2=600` | 121059 |
| 1 | `v1=[2] v2=— op=4 mul=1 add2=900` | 120527 |
| 1 | `v1=[5] v2=6 op=2 mul=1.2` | 121047 |
| 1 | `v1=[5] v2=6 op=3 mul=1.5` | 121046 |
| 1 | `v1=[5] v2=6 op=5 mul=0.9` | 120536 |
| 1 | `v1=[6] v2=8 op=3 mul=1 add1=400` | 120334 |
| 1 | `v1=[9] v2=— op=1 mul=1` | 120660 |
