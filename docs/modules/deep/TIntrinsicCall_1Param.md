# TIntrinsicCall_1Param · 固有调用·1参数（Evaluable 一元内建 · round）（深度档案）

> 状态：`needs_test`（静态数据 + RTTI/EXE/WSD/文档研究完成，未进游戏） · 置信度：**确定（结构 / 分布 / 引用图 / 公式位置）**；`Intrinsic` raw 37 = round 为**高可信推断、未实测** · 作者：`deep-intrinsic1param` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + RTTI + `WarGame3.exe` 字符串 + WSD + 兄弟深档。
> **没有启动游戏；下文 tests 全部是待执行规格（not_run）。**
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`。
> ⚠ 早先摘要“#196 很可能是 round（不是 group）”：**复核成立（高可信推断）**。`Intrinsic` raw 37 是 EvaluableIntrinsics 枚举内码（=round），不是 `n.trans[37]` 的字面 `IntrinsicOperatorLesser`；`_ShortDatabaseName = BinopCall_"[]"` 是泛化调用标签，不是括号分组。详见 §1.3 与 JSON `early_summary_check`。

---

## 0. 一句话

`Eugen::Evaluable` 表达式树里的**一元内建调用**节点：全库只有 **1 个实例 #196**，`_ShortDatabaseName = BinopCall_"[]"`、`Intrinsic` 原始值 **37**（枚举内码 → `round`）、`Param → TAlias #174 partialEvaluation:float`，即 **`round(partialEvaluation)`**。它只出现在战略自动结算 `TStrategicMapAutoResolveCalculatorDescriptor #113 → TotalEvaluable #120 → TFunctionDeclaration #147 "TotalEvaluator"` 的最终限幅公式里：`IF(5 < round(p)){5} ELSE IF(round(p) < -5){-5} ELSE {round(p)}`（clamp 到 −5..5；同一公式引用它 3 次）。**不是单位模块、0 个 top-level、T-34-85M 不可达、当前 `/unit` 编辑不到。**

- **1 个实例**（与 `schema_reference.json` 一致），3 个声明属性 **3/3 填满**：`_ShortDatabaseName`、`Intrinsic`、`Param`；**没有 Param0/Param1、没有 Params、没有 ClassNameForDebug**。
- `_ShortDatabaseName` = `BinopCall_"[]"`（STRG 13）×1；`Intrinsic` raw **37** ×1；`Param` → TAlias #174（`partialEvaluation`:float）×1。
- **入边 3 条 / 3 个不同父**（#183.Param1、#197.Param0、#185.Param2）；**出边 1 条 → #174**。0 孤儿、0 top-level。
- 30,258 个 top-level 对象中，只有 **#113** 的闭包可达它；#113 闭包 94 个对象。T-34-85M #19914 的 295 对象闭包里 **0 个本类**。
- `data/editor/project.json` 0 个本类/0 个宿主族（只有 1 unit + 206 modules）；`core/assemble_model.py` 无表达式构造 op。

---

## 1. 它做什么：一元 intrinsic 求值 AST 节点

### 1.1 RTTI 位置与结构

- `archive/shelved/reverse_engineering/re_rtti.txt:14110–14113` 是 `TIntrinsicCall_1Param / 2Param / 3Param / NParam @Evaluable@Eugen` 四兄弟；14110 是本类。
- 同段还有 `TAlias`、`TFunctionDeclaration`、`TFunctionCall`（Evaluable 表达式家族）。RTTI 2522–2524 的 `TUnaryIntrinsic` / `TIntrinsic@Evaluable@Eugen` / `TBinaryIntrinsic` 是**另一组符号**，不是本类。
- RTTI 15079–15082 有 4 个 `TTypedUnaryEvaluableWithEvaluator<TEvaluatorRound<...>>`（vector/vector 与 float/float 各 2 个模板实参形状），说明引擎有一元 `round` 求值器；这是“raw 37 = round”的旁证（不是本类继承关系的直接证明）。

**结构（schema 的 3 个声明属性）**

```text
TIntrinsicCall_1Param #196   (class_id 28; top=False; 3 props)
├─ _ShortDatabaseName : TableString          = STRG[13]  BinopCall_"[]"          (调用形状标签，不是运算符)
├─ Intrinsic          : TransTableReference  = raw 37 → n.trans[37] "IntrinsicOperatorLesser"
│                                              （机械字面；按 EvaluableIntrinsics 内码 = round）
└─ Param              : ObjectReference      → TAlias #174  ("partialEvaluation", ExpectedType="float")
```

它是编译后表达式 AST 的一个节点：对 `Param` 这一个 Evaluable 求值，再按 `Intrinsic` 选中的一元运算（本例 round）得到结果。**只有 1 个参数**，所以字段名是单数 `Param`；没有 `Param0`/`Param1`，也没有变长 `Params`。它不是 `TFunctionCall`：后者是函数调用（`Function` 指向 `TFunctionDeclaration`），本类是内建一元运算。

> 读法说明：RTTI 只给出类名，看不到字段读取代码；“按 `Intrinsic` 分派到一元 evaluator”是从 AST + 枚举模型 + `TEvaluatorRound` 推出，未反编译、未实测。

### 1.2 唯一实例在 TotalEvaluator 里的位置（宿主链）

```text
TStrategicMapAutoResolveCalculatorDescriptor #113   (top-level；全库唯一；0 入边；7 个 *Evaluable)
└─ TotalEvaluable → TFunctionCall #120
     ├─ _ShortDatabaseName = BinopCall_"[]"
     ├─ Function → TFunctionDeclaration #147 "TotalEvaluator"
     │    ├─ Params[0] → TAlias #174  partialEvaluation:float
     │    └─ Code → TIntrinsicCall_3Param #173  (BinopCall_"[]", raw 30 = ifte)
     │         ├─ Param0 → TIntrinsicCall_2Param #183  (< ; raw 36)
     │         │    ├─ Param0 → TConstantInteger #184  (Value=5)
     │         │    └─ Param1 → TIntrinsicCall_1Param #196 (round)    ← 本类（第 1 次）
     │         │         └─ Param → TAlias #174  partialEvaluation:float
     │         ├─ Param1 → TConstantInteger #184  (Value=5)
     │         └─ Param2 → TIntrinsicCall_3Param #185  (ifte)
     │              ├─ Param0 → TIntrinsicCall_2Param #197  (< ; raw 36)
     │              │    ├─ Param0 → TIntrinsicCall_1Param #196       ← 同一节点（第 2 次）
     │              │    └─ Param1 → TConstantInteger #198  (Value=-5)
     │              ├─ Param1 → TConstantInteger #198  (Value=-5)
     │              └─ Param2 → TIntrinsicCall_1Param #196            ← 同一节点（第 3 次）
     └─ EffectiveParams[0] → TGetFromContext_Float #146
           Name = "PartialEvaluation";  Variability = TRAN[29] "System"
```

```text
TotalEvaluator(p) = IF(5 < round(p)) { 5 }
                    ELSE IF(round(p) < -5) { -5 }
                    ELSE { round(p) }
                  = clamp(round(p), -5, 5)         (p = partialEvaluation)
```

- 宿主 `#113` 的 7 个字段全是 `*Evaluable`：`MoralEvaluable #114`、`CohesionEvaluable #115`、`DeckValueEvaluable #116`、`TypeValueEvaluable #117`、`SupportBonusEvaluable #118`、`PartialResultEvaluable #119`、`TotalEvaluable #120`。`#119 → #145 PartialResultEvaluator` 的 Code #167 是 5 项求和链（`moralEvaluation + cohesionEvaluation + deckValueEvaluation + typeValueEvaluation + supportBonusEvaluation`）；`#120` 的实参名恰好是 `PartialEvaluation`，看起来就是该结果喂给 TotalEvaluator。**两者没有对象引用边**（走 system context 的 `TGetFromContext_Float #146`），这条“#119 输出 → #146 输入”的注入关系是命名/接线推断，未实测（见 §11）。
- 公式结构：`#173` 的 THEN 是 `#184=5`；ELSE 是 `#185`；`#185` 的 THEN 是 `#198=-5`，ELSE 是 `#196`。条件分别是 `5 < round(p)`（#183）与 `round(p) < -5`（#197）。三个 `#196` 引用都在同一棵树内。
- 类型：`p` 是 float（#174 ExpectedType=float）；`#184`/`#198` 是 `TConstantInteger`，同时用于浮点比较阈值与分支返回值——原版接受 int/float 混用。`round` 的输出类型（float 还是 int）没有字段标注。

### 1.3 “round，不是 group”的复核（高可信推断）

**结论：早先摘要成立。** 依据：

1. **四兄弟原始值在同一套 EvaluableIntrinsics 内码序列上**（不是 TRAN 下标）：

   | raw | `n.trans[raw]` 的机械字面 | 内码语义（模型） | 谁在用 |
   |---:|---|---|---|
   | 30 | `EvaluableIntrinsics` | ifte（三目） | TIntrinsicCall_3Param ×124 |
   | 31 | `ifte` | Mul | 2Param ×20（`*`） |
   | 32 | `IntrinsicOperatorMul` | Greater | 2Param ×8（`>`） |
   | 33 | `IntrinsicOperatorGreater` | Add | 2Param ×8（`+`） |
   | 34 | `IntrinsicOperatorAdd` | Sub | 2Param ×6（`-`） |
   | 35 | `IntrinsicOperatorSub` | Div | 2Param ×10（`/`） |
   | 36 | `IntrinsicOperatorDiv` | Lesser | 2Param ×68（`<`） |
   | **37** | **`IntrinsicOperatorLesser`** | **round** | **TIntrinsicCall_1Param ×1（#196）** |
   | 38 | `round` | Equal | 2Param ×18（`==`） |
   | 266 | `CalqueArray_Objective` | And | 2Param ×19（`&`） |
   | 267 | `CalqueArray_Labels` | GreaterEqual | 2Param ×18（`>=`） |
   | 268 | `CalqueArray_2DInterface_InGame` | Or | 2Param ×2（`\|`） |
   | 182 | `FX_Binder_Deplacement_Roues` | ToVector | TIntrinsicCall_NParam ×2 |

   `n.trans[31..39] = ifte, IntrinsicOperatorMul, …, IntrinsicOperatorLesser, round, IntrinsicOperatorEqual`：raw 31–38 恰好对应“TRAN 下标 −1”的语义；266–268 对应 280–282 的 And/GreaterEqual/Or；182 对应 WSD 的 `$/System/EvaluableIntrinsics/ToVector`（ToVector 的 TRAN 下标是 194）。把 4 个兄弟类的 raw 放在一起，37 的唯一空位就是 `round`。`TRAN[37]` 的字面 `IntrinsicOperatorLesser` 是另一套 TRAN 字符串，不能按它读。
2. **RTTI 有一元 round 求值器**：`re_rtti.txt:15079–15082` 的 4 个 `TTypedUnaryEvaluableWithEvaluator<TEvaluatorRound<...>>`（float/float 和 vector）；`WarGame3.exe` 字符串表 offset 23227280/23227288 正是 `round`/`TEvaluatorRound`。同一张字符串表上还有 `TEvaluatorSigne`、`TEvaluatorNormalized`、`TEvaluatorLength`、`TEvaluator_saturate`、`TEvaluator_sqr`、`TEvaluator_abs`、`TEvaluatorNeg` 等一元 evaluator——是存在的一元家族，不是凭空造名。
3. **`BinopCall_"[]"` 不是括号**：同一字符串被 124 个 3Param（ifte）、17 个 TFunctionCall 和 1 个 1Param 共用（全库 142 次）。3Param 深档已按 21 个宿主字段公式 + RTTI `TTernaryIntrinsic`/`TIfThenElse` 证明它是 ifte；TFunctionCall 的 `[]` 也表示“函数调用”。它是泛化的调用形状标签，不能读作 group。
4. **公式读法**：若真是 group，`round(p)` 会是 `p`，Total = clamp(p, −5, 5)；若 round，Total = clamp(round(p), −5, 5)。单看公式两者都能写成 clamp，所以**公式本身不能证明**；但 raw 37 恰好空位是 round、又存在 `TEvaluatorRound`，且旧 group 读法无法解释 raw 37。故以高可信度取 round（仍待 intr1_t01/t02）。

> 旧 2Param 档案在 errata 前曾把 #196 写成 `[group partialEvaluation]`；`TIntrinsicCall_2Param.json` 的 `lead_errata_2026_12_21` 已改读作很可能的 `round(partialEvaluation)`（枚举内码 37=round）。本档复核后维持 round 读法。

---

## 2. 声明属性（全部 3 个）

| 属性 | prop id | 类型 | 填充 | 一句话 |
|---|---:|---|---:|---|
| `_ShortDatabaseName` | 160 | `TableString` | **1 / 1** | 泛化的调用形状标签 `BinopCall_"[]"`（STRG 13）。不是运算符/不是括号。 |
| `Param` | 161 | `ObjectReference` | **1 / 1** | 唯一操作数：→ `TAlias #174 partialEvaluation:float`。单数，不是 Param0，也不是 Params。 |
| `Intrinsic` | 162 | `TransTableReference` | **1 / 1** | raw **37**；EvaluableIntrinsics 内码 = `round`（不是 TRAN[37] 的 `IntrinsicOperatorLesser`）。 |

`data/reports/schema_reference.json` 条目：`objects: 1`；三个属性 `used=1, total=1, fill=1.0`；samples = `["13"]` / `["TRAN IntrinsicOperatorLesser"]` / `["-> TAlias"]`。这些 sample 都是机械渲染：`13` 是 STRG 下标、`TRAN …` 是 n.trans[raw]、`-> TAlias` 是目标类名。只读解析：唯一对象 #196 有且仅有这 3 个属性，无 `ClassNameForDebug`，`top=False`。

### 2.1 `_ShortDatabaseName`（prop 160）

- 唯一值 `BinopCall_"[]"`（`n.strings[13]`），1/1。
- 全库同串用法：`TIntrinsicCall_3Param` 124、`TFunctionCall` 17、`TIntrinsicCall_1Param` 1 = **142**。2Param 的 10 种 `BinopCall_"<"` 等运算符短名才是“选择运算”的字段（`<` 68、`*` 20、`&` 19、`==` 18、`>=` 18、`/` 10、`>` 8、`+` 8、`-` 6、`|` 2）。
- schema 自动释义“内部短名（Descriptor_ 前缀）”是通用套话，对本类不适用；schema sample `13` 不是字面值。
- **怎么改**：必须整串照抄 `BinopCall_"[]"`（含内嵌双引号）。不要改成 `BinopCall_"<"` 等来“选择 round”——2Param 的短名法则不适用于本类。是否参与运行时分派未实测（intr1_t03）。

### 2.2 `Intrinsic`（prop 162）：raw 37 = round（枚举内码，高可信推断）

- 原始整数 **37**；`n.trans[37] = "IntrinsicOperatorLesser"`，`n.trans[38] = "round"`。**字段不是 TRAN 下标**：按 TRAN 读会得到“小于运算符”，但同一个数字按内码读正好是 round。
- 全库 `Intrinsic` 字段的 raw 分布只有 13 种：30×124、31×20、32×8、33×8、34×6、35×10、36×68、**37×1**、38×18、266×19、267×18、268×2、182×2。**raw 37 在整个 everything.ndfbin 的任何字段里只出现这一次，就在 #196.Intrinsic。**
- 依据与兄弟类交叉：见 §1.3 的表、3Param 深档 §1.2、2Param 深档 `lead_errata_2026_12_21`、NParam §2.1；RTTI `TEvaluatorRound` 与 exe 字符串是旁证。**没有导出的枚举表、没有反编译字段读取、没有实测**。
- **怎么改**：复制时照抄 raw 37，不要写 TRAN 下标 38，也不要写字符串 `round`。想换别的运算符没有可用内码/样本（见 §11）。引擎读 `Intrinsic` 还是 `_ShortDatabaseName` 未实测。

### 2.3 `Param`（prop 161）

- 类型 `ObjectReference` → `TAlias #174`：`_ShortDatabaseName='partialEvaluation'`，`ExpectedType='float'`。
- **也是** `TFunctionDeclaration #147.Params[0]`：这个 TAlias 同时是函数形参（2 条入边：#147.Params[0]、#196.Param）。
- 本类没有 `ExpectedType`/返回类型字段；输出类型靠上下文（#183/#197 做浮点比较、#173 的旁支是整数常量）推断为 float。`round` 输出可能是 int 也可能仍是 float，未测。
- **怎么改**：改 #196.Param 可把 round 输入换成另一个 Evaluable（先 clone 共享节点）；不要把改 #174 当“换输入”——它是函数形参。要改元数就改用 2Param/3Param，不能给本类加 Param0。

### 2.4 四兄弟对照

| 类 | 实例 | 参数属性 | `_ShortDatabaseName` | `Intrinsic` raw | 语义 |
|---|---:|---|---|---|---|
| **TIntrinsicCall_1Param** | **1** | `Param` | `BinopCall_"[]"` | **37** | **round** |
| TIntrinsicCall_2Param | 177 | `Param0`,`Param1` | `BinopCall_"<"` 等 10 种 | 31–38、266–268 | 二元运算 |
| TIntrinsicCall_3Param | 124 | `Param0`,`Param1`,`Param2` | `BinopCall_"[]"` | 30 | ifte（cond/then/else） |
| TIntrinsicCall_NParam | 2 | `Params`（List, 长 3） | **没有**该属性 | 182 | ToVector |

规律：**参数个数由类决定**（字段名/个数固定），`Intrinsic` 决定运算；`[]` 是多元变体（3Param / NParam 无 SDN / TFunctionCall）的通用标签。1Param 是唯一参数数为 1 的类。

---

## 3. 唯一实例分布

| 项 | 值 |
|---|---:|
| 本类实例 | **1**（#196） |
| class_id | 28 |
| 声明属性 / 实际属性 | 3 / 3（全部填满） |
| prop ids | `_ShortDatabaseName` 160、`Param` 161、`Intrinsic` 162 |
| top-level | **0** |
| `ClassNameForDebug` | 0 |
| `_ShortDatabaseName` 值 | `BinopCall_"[]"` ×1 |
| `Intrinsic` raw | 37 ×1 |
| `Param` 目标 | TAlias ×1（#174） |
| 入边 / 不同父 | 3 / 3 |
| 出边 / 不同目标 | 1 / 1 |
| 可达闭包（#196 出发） | 2 个对象（#196、#174） |
| 宿主闭包 #147 / #120 / #113 | 9 / 11 / 94 |
| 可达 #196 的 top-level 根 | 1 个（#113；候选总数 30,258） |
| T-34-85M #19914 闭包 | 295 个；含本类 **0**，含 #113/#147/#120 **0** |

- **ID 簇**：唯一实例 #196 在低 ID 簇——#113 的 94 个对象实际跨 #102–#205；不是高 ID 的 UI 资源簇（#113877 起）。
- **#113 闭包 94 个对象**：TAlias 20、TConstantFloat 3、TConstantInteger 5、TFunctionCall 7、TFunctionDeclaration 7、TGetFromContext_Float 9、TGetFromContext_I32 9、TGetFromContext_U32 2、TIntrinsicCall_1Param 1、TIntrinsicCall_2Param 23、TIntrinsicCall_3Param 7、TStrategicMapAutoResolveCalculatorDescriptor 1。
- **#113 本身**：`TStrategicMapAutoResolveCalculatorDescriptor` 全库 1 个实例、top=True、0 入边、7 个 `*Evaluable` 字段。它是整个闭包唯一的 top-level 根（也是全库 30,258 个 TOPO 中唯一能到达 #196 的根）。
- **快照一致性**：`archive/builds/pre-restore/everything_live.ndfbin` 同为 126,019 对象，TIntrinsicCall_1Param 也只有 #196（3 个属性值相同）。
- **编辑器状态**：`data/editor/project.json` = `units` 1 个（Unit_T34_85M）+ `modules` 206 个。没有 `TIntrinsicCall_1Param`、`TIntrinsicCall_2Param/3Param`、`TFunctionDeclaration`、`TFunctionCall` 或 `TStrategicMapAutoResolveCalculatorDescriptor` 对象；`core/assemble_model.py` 的 op 只有 `clone_unit` / `clone_module` / `add_ref` / `add_unit_module` / `set_prop` / `remove_unit_module` / `remove_ref` / `check`，没有表达式构造/克隆。因此 `/unit` 当前看不到、也改不到它（不是“没有模块入口”那么简单，是对象图未导入）。

---

## 4. 引用图

### 4.1 出边（1 条）

| 字段 | 目标 | 备注 |
|---|---|---|
| `Param` | `TAlias #174`（`partialEvaluation`, ExpectedType=float） | 唯一出边；#174 的闭包 {#196, #174} |

无其它出引用；0 悬空。

### 4.2 入边（3 条，全部同公式）

| 父对象 | 父类 / 运算 | 字段 | 在该处的角色 |
|---|---|---|---|
| #183 | TIntrinsicCall_2Param（`<`, raw 36） | `Param1` | `5 < round(p)` 的右操作数 |
| #197 | TIntrinsicCall_2Param（`<`, raw 36） | `Param0` | `round(p) < -5` 的左操作数 |
| #185 | TIntrinsicCall_3Param（`[]`, raw 30 = ifte） | `Param2` | 最内层 ELSE 分支返回 `round(p)` |

- 3 条边、3 个不同父；**全部在 TFunctionDeclaration #147 TotalEvaluator 的 Code 树内**；没有跨函数/跨单位/跨类的引用。
- 从 #196 沿入边反向走，闭包 8 个对象：`{#113, #120, #147, #173, #183, #185, #196, #197}`（外加出边上的 #174，以及旁支常量/参数节点）。
- **向上链**（唯一）：`#196` ← `#183` / `#197` / `#185` ← `#173`（`#147.Code`）← `#147`（`#120.Function`）← `#120`（`#113.TotalEvaluable`）← `#113`（top-level）。
- 配套绑定：`#147.Params[0]` → `#174`；`#120.EffectiveParams[0]` → `TGetFromContext_Float #146`（Name=`PartialEvaluation`，Variability=TRAN[29] `System`）。
- 其它类/其它单位没有直接引用；0 个孤儿、0 个 top-level。

### 4.3 共享关系

| 对象 | 入边/引用 | 说明 |
|---|---|---|
| **#196**（本类） | **3** 条：#183.Param1、#197.Param0、#185.Param2 | 同一公式内 3 次，改它三处一起变；不跨函数共享。 |
| **#174** TAlias | 2 条：#147.Params[0]、#196.Param | 形式参数与 round 的操作数是同一个对象。 |
| **#184** TConstantInteger(5) | **15 条直接入边**：本公式 2 条（#173.Param1 的 then 值、#183.Param0 的阈值）+ 9 条 `TActionCall.NamedParams.parPaleCount`（#100209、#100289、#100319、#100373、#100387、#100411、#100482、#100588、#100649）+ 2 条 `TPinnableValue.InitialValue`（#111315 parShotCount、#113703 parPower）+ 2 条其它 2Param（#113938 在 #113880 `AccuracyAndHEAPPowerAndArmorIndexColorEvaluable` 树内 `#113985 parNumber < #184`；#114212 在 UI 树内 `#113941 parCapacity < #184`）。**全局热常量，绝不能原地改。** |
| **#198** TConstantInteger(-5) | 2 条：#185.Param1（then 值 −5）、#197.Param1（阈值 −5） | 只在本公式内，但阈值与饱和值共用同一对象；要解耦需克隆。 |
| **#146** TGetFromContext_Float | 1 条：#120.EffectiveParams[0] | Name=`PartialEvaluation`，Variability=TRAN[29] System。与 #174 的名字仅大小写差异（`PartialEvaluation` vs `partialEvaluation`）。 |
| #173 / #183 / #185 / #197 | 各自 1 条入边（从 196 反推的链上） | #173→#183/#185、#185→#197 都是单亲，无其它调用点。 |

> 结论：本类**没有“跨函数/跨单位共享的 #196”**；它的共享是同一公式内 3 处引用 + 一个函数形参 #174。风险主要来自周围热常量 #184 和“改一次＝改三处”。

---

## 5. 典型样本与数值推演

唯一实例即样本：

```text
#196 TIntrinsicCall_1Param
  _ShortDatabaseName = BinopCall_"[]"
  Intrinsic = 37  → round
  Param → TAlias #174 partialEvaluation:float
  = round(partialEvaluation)
```

它被 `#183.Param1`（`5 < round(p)`）、`#197.Param0`（`round(p) < -5`）、`#185.Param2`（else 返回 `round(p)`）引用，组成：

```text
TotalEvaluator(p) = clamp(round(p), -5, 5)
```

**按 round 读法的推演（均未实测，仅供实验预期）**

| p | round(p)（假设） | #120 输出 | 说明 |
|---:|---:|---:|---|
| 0.4 | 0 | 0 | 两个条件都假 → 返回 round(p) |
| 0.6 | 1 | 1 | 同上 |
| 4.4 | 4 | 4 | 同上 |
| 4.6 | 5 | 5 | `5 < 5` 假 → 返回 5 |
| 5.0 | 5 | 5 | 同上 |
| 5.6 | 6 | 5 | `5 < 6` 真 → THEN 返回 5（饱和） |
| −4.6 | −5 | −5 | `−5 < −5` 假 → 返回 −5 |
| −5.0 | −5 | −5 | 同上 |
| −5.6 | −6 | −5 | `−6 < −5` 真 → #185 THEN 返回 −5（饱和） |
| 0.5 / 1.5 / 2.5 | 未知 | 取决于模式 | 半走离零 / 半到偶数 / floor / trunc 结果不同，见 intr1_t02 |

- 如果**旧 group 读法**成立，p=0.4 → 0.4、0.6 → 0.6、4.6 → 4.6（不被 clamp），因此 intr1_t01 的 0.4/0.6 观测就能直接分辨 round vs 恒等。
- 这些数值是“如果 37=round 且引擎按 Intrinsic 派发”的预期，不是实测结果；没有启动游戏。

---

## 6. 怎么用 / 怎么改

1. **它不是模块**：0 个 top-level、不在任何 `Modules`、T-34 闭包 0 个、`project.json` 0 个、`assemble_model` 无表达式 op。当前 `/unit` 用不了；只能用通用 NDF 表编辑器/脚本，或后续补导入对象图。不要用 `add_unit_module`。
2. **定位（读）**：`#113 TStrategicMapAutoResolveCalculatorDescriptor`（top-level 单例）→ `TotalEvaluable` → `#120 TFunctionCall` → `Function` → `#147 TFunctionDeclaration "TotalEvaluator"` → `Code` → `#173 TIntrinsicCall_3Param`。`#196` 的 3 个落点：`#173.Param0 → #183.Param1`、`#173.Param2 → #185.Param0 → #197.Param0`、`#185.Param2`。
3. **读参数**：`#147.Params[0]` 是 `TAlias #174 partialEvaluation:float`；`#120.EffectiveParams[0]` 是 `TGetFromContext_Float #146 Name="PartialEvaluation" Variability=System`。`#174` 在 Code 里只经 `#196.Param` 读取。
4. **改输入**：把 `#196.Param` 指向另一个 Evaluable（例如克隆的 `TConstantFloat`、另一个 `TGetFromContext_Float`）；或改 `#120.EffectiveParams[0]` / `#146.Name` 来换实参。若只改 `#147.Params[0]` 名字不会改实参。改共享 TAlias 前先 clone。
5. **改 clamp 边界**：`#184=5`、`#198=-5` 各自在“比较阈值”和“分支返回值”出现两次。**#184 是 15 父热常量**（9 个 parPaleCount 的 TActionCall、2 个 PV、2 个其它 2Param、本公式 2 处），先 clone 后只把你要改的那个槽重接（如只把 `#183.Param0` 指到克隆的 100，保留 `#173.Param1` 的原 #184，就只改阈值不改 then 值）。**#198 的 2 个父都在本公式**，改它会把阈值和饱和值一起改；要分离也需 clone。
6. **改一元运算**：唯一已知内码 37=round。改 `#196.Intrinsic` 会同时影响 3 个引用位置；没有其它 raw 的 1Param 样本，不能保证 36/38 等二元内码在一元节点上合法（可能加载失败）。要换运算请优先用“新建/克隆一个已验证的表达式（2Param/3Param）替换 #196，并同步改 3 条入边”；不要盲写 raw 值。
7. **新建 1Param**：没有第二个模板，最安全是 clone #196。必须照抄 `_ShortDatabaseName=BinopCall_"[]"`（含引号）、`Intrinsic` raw 37；`Param` 指向一个 Evaluable。字段名 singular `Param`；不要添加 `Param0`/`Params`。若需要 0 个或 2+ 个参数，用其它类/节点，不要在本类上硬加字段。克隆后只改要改的那条父引用。
8. **只改一处**：因为 #196 被同公式引用 3 次，clone 一个新 1Param（例如新 id 的副本）→ 只把 `#183.Param1` 或 `#185.Param2` 或 `#197.Param0` 其中一条改指向新对象；其余两条仍指 #196。若整体复制 clamp 子树，最省事是 clone #173 及其子树并重接 `#147.Code`，但别误clone/误改共享的 #174、#184、#198。
9. **测试**：任何修改只在测试副本；先备份对象图；实验设计见 §10（not_run）。不要原地改 #160/#102/#95/#178 这类热常量（与本类无关但同库常见）。

---

## 7. 坑（pitfalls）

1. **round，不是 group**：早先摘要经复核成立。`Intrinsic` raw 37 按 EvaluableIntrinsics 内码读作 round；`_ShortDatabaseName=BinopCall_"[]"` 是 3Param ifte、TFunctionCall 也共用的泛化调用标签（全库 142 次），不是括号/分组语法。不要退回旧 `[group partialEvaluation]` 读法。
2. **schema 的 `_ShortDatabaseName` sample 是下标**：`13` 是 STRG 下标，字面值是 `BinopCall_"[]"`；schema 的“内部短名（Descriptor_ 前缀）”释义不适用本类。
3. **`Intrinsic` 不要按 TRAN 下标读/写**：schema sample `TRAN IntrinsicOperatorLesser` 是 `n.trans[37]` 的机械字面，不是语义；按模型 raw 37=round（round 的 TRAN 下标是 38）。复制时照抄 raw 37，别写 38，也别写字符串 `round`。
4. **属性名是单数 `Param`**：本类只有 `_ShortDatabaseName`、`Param`、`Intrinsic` 三个属性；没有 Param0/Param1、没有 Params、没有 ExpectedType，也没有 ClassNameForDebug。照 2Param/3Param 模板抄字段会造出未声明属性。
5. **不是模块、不 top-level、T-34 不可达**：`project.json` 0 个本类/0 个宿主族（1 unit + 206 modules）；`/unit` 当前没有它；`assemble_model.py` 无表达式构造。不要 `add_unit_module`。
6. **改 #196 会同时改同公式 3 处**：#183.Param1、#197.Param0、#185.Param2 都指向同一个对象；它不跨函数/单位共享。要只改一处，先 clone #196 再只重接那条父边。
7. **#174 是函数形参，不是可随便替换的常量**：#174 同时是 #147.Params[0] 与 #196.Param；改 #174 的 `_ShortDatabaseName`/ExpectedType 会影响函数参数声明。`#146.Name='PartialEvaluation'` 与 #174 名 `partialEvaluation` 只有大小写差异（前档说法“仅大小写”），但名字查找是否大小写敏感未验证。
8. **#184=5 是全局热常量，绝不能原地改**：直接父 15 条 = 本公式 2 条（#173.Param1 的 then 值、#183.Param0 的阈值）+ 9 条 `TActionCall.NamedParams.parPaleCount`（#100209 等）+ 2 条 `TPinnableValue.InitialValue`（#111315 parShotCount、#113703 parPower）+ 2 条其它 2Param（#113938 在 #113880 Accuracy…树内 `parNumber < 5`、#114212 在 UI 树内 `parCapacity < 5`）。先 clone 再重接目标槽。
9. **#198=-5 只在本公式，但被用两次**：#185.Param1（then 分支返回 −5）与 #197.Param1（阈值）。原地改会把阈值和饱和值一起改；要只改一个就先 clone。
10. **#184 的 TConstantInteger 同时充当 float 比较阈值与分支返回值**：原版接受 int/float 混用，无严格类型标签；不要按“类型不一致”去修。round 的输出类型（int/float、−0）也未验证。
11. **round 语义未实测**：取整方向（半走离零 / 半到偶数 / floor / trunc）、负数、NaN/Inf、以及引擎究竟读 `Intrinsic` 还是 `_ShortDatabaseName`（本类 SDN 是 `[]`，无法编码 round）都未知；见 intr1_t01–t03 与 open_questions。
12. **只有一个 1Param 样本**：RTTI/exe 有一元 evaluator 家族（Round、Signe、Normalized、Length、saturate、sqr、abs、Neg 等），但 NDF 里本类只有 round；没有其它 raw 码或实例可推，不要假设任意 EvaluableIntrinsics 值都能放在 1Param，也不要凭空编号。
13. **别混淆类**：TFunctionCall（17 个，SDN 也是 `[]`）是函数调用、`Function` 指向声明；TIntrinsicCall_1Param 才是内建一元运算。RTTI 的 `TUnaryIntrinsic` / `TIntrinsic@Evaluable@Eugen` / `TBinaryIntrinsic`（`re_rtti.txt:2522–2524`）是另一组符号；`TTypedUnaryEvaluableWithEvaluator<TEvaluatorRound<...>>`（15079–15082）只是 round 一元求值器存在的旁证。
14. **不要把 #196 删/清空**：三个父会悬空；原版没有 0 属性/未设置样本。所有结构实验都先在测试副本做并保留 backup。

---

## 8. 证据

1. **schema**：`data/reports/schema_reference.json` → TIntrinsicCall_1Param：objects=1；`_ShortDatabaseName`/`Intrinsic`/`Param` 均 used=1/total=1/fill=1.0；samples `["13"]` / `["TRAN IntrinsicOperatorLesser"]` / `["-> TAlias"]`（机械渲染，不是语义）。
2. **只读解析** `data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 strings / 16,219 TRAN）：class_id=28；prop ids 160=_ShortDatabaseName、161=Param、162=Intrinsic；唯一对象 #196 恰有 3 个属性、无 ClassNameForDebug、`top=False`。
3. **值**：`_ShortDatabaseName` v=13 → `n.strings[13]` = `BinopCall_"[]"`；`Intrinsic` raw=37 → `n.trans[37]` = `IntrinsicOperatorLesser`（`n.trans[38]` = `round`）；`Param`=(174,22) → TAlias #174（`partialEvaluation`，ExpectedType=`float`）。
4. **图**：入边 3 条（183.Param1、197.Param0、185.Param2）；出边 1 条（196.Param→174）；3 个不同父都在 TotalEvaluator 树内。反向闭包 8 个对象 `{#113,#120,#147,#173,#183,#185,#196,#197}`。
5. **top-level**：30,258 个 TOPO 对象中只有 #113 的闭包含 #196。闭包：113=94（TAlias 20、TConstantFloat 3、TConstantInteger 5、TFunctionCall 7、TFunctionDeclaration 7、TGetFromContext_Float 9、TGetFromContext_I32 9、TGetFromContext_U32 2、TIntrinsicCall_1Param 1、TIntrinsicCall_2Param 23、TIntrinsicCall_3Param 7、TStrategicMapAutoResolveCalculatorDescriptor 1）；120=11；147=9；196=2。
6. **T-34**：Unit_T34_85M #19914 闭包 295 个对象，含 TIntrinsicCall_1Param 0 个，含 #113/#147/#120 0 个。`data/editor/project.json`（1 unit / 206 modules）无本类/相关类；`core/assemble_model.py` 的 op 只有 clone_unit/clone_module/add_ref/add_unit_module/set_prop/remove_unit_module/remove_ref/check，无表达式 op。
7. **共享**：#196 同公式 3 父；#174 被 #147.Params[0] 与 #196.Param 引用（2）；#184 直接入边 15（本公式 2 + 9 TActionCall parPaleCount + 2 PV.InitialValue #111315/#113703 + 2 其它 2Param #113938/#114212）；#198 直接入边 2（#185.Param1、#197.Param1）；#146 只有 1 父 #120.EffectiveParams[0]。
8. **枚举内码**：raw 37 在全库所有字段只出现 1 次。`Intrinsic` raw 分布：3Param 30×124；2Param 31×20、32×8、33×8、34×6、35×10、36×68、38×18、266×19、267×18、268×2；1Param 37×1；NParam 182×2。`n.trans[31..39]=ifte,IntrinsicOperatorMul,…,IntrinsicOperatorLesser,round,IntrinsicOperatorEqual`，与 raw 31..38 语义整体错位一位（raw=TRAN 下标−1）；266–268 对应 280–282 的 And/GreaterEqual/Or；182 对应 WSD 的 ToVector（TRAN 194，而 n.trans[182]=FX_Binder_Deplacement_Roues）。这支撑 37=round。
9. **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt:14110–14113` = TIntrinsicCall_1Param/2Param/3Param/NParam@Evaluable@Eugen（14110 是本类）；15079–15082 = 4 个 `TTypedUnaryEvaluableWithEvaluator<TEvaluatorRound<...>>`；2522–2524 = TUnaryIntrinsic/TIntrinsic/TBinaryIntrinsic（另一组符号）。
10. **EXE 字符串**：`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）offset 23227280 `round`、23227288 `TEvaluatorRound`；23228129/23228273 两处含 `EvaluableIntrinsics`（`$/System/EvaluableIntrinsics/GoodPrecisionRcp`、`.../IntrinsicOperatorMul`）；全 exe 无 `IntrinsicOperatorLesser` 字面串、无 `EvaluableIntrinsics/round` 路径串。
11. **WSD**：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd:1068–1075`、`XJU9_KJ2000_CHI.unit.wsd:1018–1025` 只有 `TIntrinsicCall_NParam ( ... Intrinsic : $/System/EvaluableIntrinsics/ToVector )`；全库无 1Param 的 WSD 文本实例。
12. **兄弟深档交叉一致**：TAlias.md（1Param.Param 1 条 = #174 partialEvaluation）；TFunctionDeclaration.md §5.4 / #147（同一公式）；TFunctionCall.md（#120 EffectiveParams[0]=#146 PartialEvaluation ↔ #174）；TGetFromContext_Float.md 行 170；3Param 深档（30=ifte、37=round）；NParam 深档（182=ToVector）；2Param 深档 errata（枚举模型）。
13. **快照/旧档**：`archive/builds/pre-restore/everything_live.ndfbin` 同为 126,019 对象且 TIntrinsicCall_1Param 仅 #196（3 属性值相同）；`archive/shelved/bigmek_data/schema/component_audit.json` 记录 class TIntrinsicCall_1Param count=1 sample_ids=[196]、3 props；`class_schema_all.json` objects=1 property_count=3；旧中文标签“内置调用参数”只是机器标签。
14. **旧浅层**：`docs/modules/03-visual.md` 只统计 TIntrinsicCall_2Param/3Param/NParam，未提 1Param；`docs/modules/00-overview.md` 无 Intrinsic/Evaluable 内容；`docs/UNIT_SCHEMA.md:502` 记 `TIntrinsicCall_1Param | 1 | 3 | _ShortDatabaseName, Intrinsic, Param`，与本次一致。
15. **社区查过、无可用资料**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md` 全文 0 命中 Intrinsic/Evaluable/Binop/TFunction；WGRD-Mod-Toolkit 全部 md 0 命中 TIntrinsicCall/EvaluableIntrinsics/BinopCall；`rd_mod-src/development/docs/*.md` 0 命中；GitHub wiki “TK3600's cheat sheets” 页面无 Evaluable/Intrinsic 条目；web_search `TIntrinsicCall_1Param` / `EvaluableIntrinsics round Eugen NDF` / `Wargame Red Dragon NDF TIntrinsicCall BinopCall` 没有技术相关结果（只返回通用攻略）。

---

## 9. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）
- `data/reports/schema_reference.json` → TIntrinsicCall_1Param（objects 1；3 props used/total=1/1、fill=1.0）
- `data/ndf/everything.ndfbin` 只读解析（`core/ndf.py`、`core/ndf_explore.py`；126,019 对象 / 375 类 / 1,996 属性；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）；`archive/builds/pre-restore/everything_live.ndfbin` 对照
- `docs/UNIT_SCHEMA.md:502`（`TIntrinsicCall_1Param | 1 | 3 | _ShortDatabaseName, Intrinsic, Param`）
- `docs/NDF_DATA_GRAMMAR.md:54–59、75–80`（TableString = STRG 下标；TransTableReference = TRAN 下标；ObjectReference = 对象 id；引用是弱类型指针）
- `archive/shelved/reverse_engineering/re_rtti.txt:14110–14113`（TIntrinsicCall_1/2/3/NParam@Evaluable@Eugen）、`15079–15082`（TTypedUnaryEvaluableWithEvaluator<TEvaluatorRound<...>>）、`2522–2524`（TUnaryIntrinsic/TIntrinsic/TBinaryIntrinsic）
- `data/orig/WarGame3.exe.orig` 只读字符串扫描（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）；偏移 23227280/23227288/23228129/23228273
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd:1068–1075`；`XJU9_KJ2000_CHI.unit.wsd:1018–1025`（TIntrinsicCall_NParam 与 `$/System/EvaluableIntrinsics/ToVector`）
- 兄弟深档：`docs/modules/deep/TIntrinsicCall_2Param.md`（`lead_errata_2026_12_21` 的 EvaluableIntrinsics 内码模型）、`TIntrinsicCall_3Param.md`（§1.2：30=ifte、37=round、公式）、`TIntrinsicCall_NParam.md`（182=ToVector）、`TFunctionDeclaration.md` §5.4、`TFunctionCall.md`、`TAlias.md`、`TGetFromContext_Float.md`、`TConstantInteger.md`；对应 `data/modules/deep/*.json`
- 旧浅层：`docs/modules/03-visual.md:210、240–241、254`；`docs/modules/00-overview.md`（查过；未提 1Param）
- `archive/shelved/bigmek_data/schema/component_audit.json`、`class_schema_all.json`；`archive/shelved/projects/editor/zh_labels.json`（旧中文标签“内置调用参数”）
- `data/editor/project.json`（1 unit / 206 modules；0 个本类/宿主族）；`core/assemble_model.py`（op 无表达式构造）
- 社区查过（无相关命中）：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`（0 命中）；WGRD-Mod-Toolkit 全部 md（0 命中 TIntrinsicCall/EvaluableIntrinsics/BinopCall）；`archive/research/rd_mod-src/development/docs/*.md`（0 命中）；[TK3600's cheat sheets](https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（无相关条目）；web_search 三组关键词无技术结果

---

## 10. 待测实验（全部 not_run；只写规格，由 lead 的统一测试通道执行）

| id | 状态 | 规格 | 预期 / 判据 |
|---|---|---|---|
| `intr1_t01_round_vs_identity` | not_run | 在测试副本把 `#120.EffectiveParams[0]`（原 #146）逐次改指新建 `TConstantFloat` 常量 p=0.4、0.6、4.4、4.6（也可改 `#196.Param` 指常量，保留 #146 原链），读 #120 TotalEvaluable 输出。 | 按 37=round：0.4→0、0.6→1、4.4→4、4.6→5；若输出仍是 0.4/0.6/4.4/4.6 或报错，则 round 读法/该节点被求值的假设不成立（旧 group 读法会给小数）。 |
| `intr1_t02_round_ties_and_negatives` | not_run | 同通道喂 p=0.5、1.5、2.5、−0.5、−1.5、−2.5、−4.5（逐次）；若可注入再试 NaN/Inf，看报错、夹取或输出类型。 | std::round 半走离零：0.5→1、1.5→2、2.5→3、−0.5→−1、−1.5→−2、−2.5→−3；半到偶数：0.5→0、1.5→2、2.5→2、−0.5→0、−1.5→−2、−2.5→−2；floor/trunc 又不同。由此确定取整模式、负数与输出类型（float/int、−0）。 |
| `intr1_t03_dispatch_field` | not_run | 测试副本对 #196 只改一个字段：A) `_ShortDatabaseName` 从 `BinopCall_"[]"` 改为 `BinopCall_"<"`（Intrinsic raw 37 不动）；B) `Intrinsic` raw 37→36（Lesser 内码假设）/ 38（Equal）（SDN 不动）。比较 #120 输出与加载日志。 | B 改变或报错而 A 不变 → 引擎按 Intrinsic 内码分派；A 改变 → 引擎读 SDN；都无变化 → 可能按类/元数直接 round 或 #120 未被触发。36/38 是二元内码，放在一元节点可能直接加载失败，这也算证据。 |
| `intr1_t04_clamp_threshold_clone` | not_run | 测试副本克隆 #184（TConstantInteger 5）为 100，只把 #183.Param0 改指克隆（保留 #173.Param1 与全库其它 #184 引用）；给 #120.EffectiveParams[0] 喂 TConstantFloat(50.0)。原始：`5<round(50)=50` → 5；改后：`100<50` 假 → #185 → round(50)=50。 | 输出由 5 变 50 → 证明 #183 是 `5 < round(p)` 的比较、#173.Param1 是 then 值 5；也证明不能原地改 #184（会波及 9 个 parPaleCount TActionCall、2 个 PV、2 个其它 2Param）。 |
| `intr1_t05_alias_and_effectiveparam_binding` | not_run | 测试副本把 #120.EffectiveParams[0] 从 #146（PartialEvaluation）改指 #140（MoralEvaluation，float），形参 #174 不动；比较 #120 输出是否随 MoralEvaluation 变化。另把 #146.Name 改成小写 `partialEvaluation`（#174 名不动），看是否仍能求值。 | 输出随 MoralEvaluation 变 → 参数按槽位绑定、名字/大小写不是硬键；若加载/求值失败 → #146.Name 精确匹配或大小写敏感。 |

> 备注：`intr3_t03_one_param_is_round`（3Param 深档）与本档 `intr1_t01` 目标重叠，可合并执行；`intr1_t01/t02` 是它的加强版（加 4.4/4.6、半值、负数）。所有测试均未运行。

---

## 11. 未知项（open_questions）

1. `Intrinsic` raw 37 = round 依赖 EvaluableIntrinsics 枚举内码模型；没有导出的枚举表或反编译字段读取证据。需要 intr1_t01/t02 或二进制枚举验证（37 的 TRAN 字面是 `IntrinsicOperatorLesser`）。
2. 引擎求值时到底读 `Intrinsic` 还是 `_ShortDatabaseName`（还是按类/元数直接派发）？本类 SDN 是泛化 `[]`，只有 Intrinsic 能编码 round；未实测（intr1_t03）。
3. round 的取整模式（半走离零 / 半到偶数 / floor / trunc）、负数与 NaN/Inf 行为、输出是 float 还是 int、是否产生 −0，全都未知（intr1_t02）。
4. RTTI/exe 里还有大量一元 evaluator（TEvaluatorRound、TEvaluatorSigne、TEvaluatorNormalized、TEvaluatorLength、TEvaluator_saturate、TEvaluator_sqr、TEvaluator_abs、TEvaluatorNeg 等），但 NDF 只有 round 一个 1Param 实例；其它一元运算的 raw 枚举值、是否都走 TIntrinsicCall_1Param、SDN 是否仍为 `[]`，均无样本/无表，不能猜编号。
5. `TStrategicMapAutoResolveCalculatorDescriptor #113` 是 top-level 单例、0 入边；引擎何时（战役/遭遇战/自动结算？）以及如何找到并调用它的 7 个 `*Evaluable` 字段，静态数据无证据；`TotalEvaluable` 的结果如何被消费/显示（分数？UI？）未知。
6. `#120.EffectiveParams[0]` 的 `TGetFromContext_Float #146 Name='PartialEvaluation'` 如何从 #119 `PartialResultEvaluator` 的结果注入？两者没有对象引用边，只有命名/槽位关系（#146 与 #174 仅大小写不同）；是否按名字注入、大小写敏感与否未实测。
7. 其它 `.ndfbin`（world.ndfbin 等，仓库内没有）或运行期动态构造的 Evaluable 是否还有 TIntrinsicCall_1Param 实例？本次只核对 everything.ndfbin 与其 pre-restore 快照，都是 1 个；WSD 也无 1Param 文本样本。
8. 唯一 1Param 的三个入边是否在每次 `TotalEvaluable` 求值都被执行（#183 成立时可能短路 #185/#197，不同分支只走一部分 round）？AST 静态只能看到引用，实际求值次数不知道；对最终数值的影响可能只是性能/日志差异。
9. 若把 `#196.Param` 换成非 float/其他类型的 Evaluable，round 会隐式转换、报错还是当作 0？以及 TIntrinsicCall_1Param 是否接受 `TAlias` 以外的常量/ctx PV（无样本）未知。

---

## 附录 A · 相关对象 id 速查

| id | 类 | 角色 |
|---:|---|---|
| 113 | TStrategicMapAutoResolveCalculatorDescriptor | top-level 单例；`TotalEvaluable` 的宿主 |
| 120 | TFunctionCall | `#113.TotalEvaluable`；Function→#147；EffectiveParams[0]→#146 |
| 147 | TFunctionDeclaration | `TotalEvaluator`；Params[0]→#174；Code→#173 |
| 173 | TIntrinsicCall_3Param | Code 根（ifte）；Param0→#183、Param2→#185、Param1→#184 |
| 183 | TIntrinsicCall_2Param | `5 < round(p)`；Param0→#184、Param1→#196 |
| 185 | TIntrinsicCall_3Param | 内层 ifte；Param0→#197、Param1→#198、Param2→#196 |
| 197 | TIntrinsicCall_2Param | `round(p) < -5`；Param0→#196、Param1→#198 |
| **196** | **TIntrinsicCall_1Param** | **本类唯一实例（round）** |
| 174 | TAlias | `partialEvaluation`:float；同时是 #147.Params[0] 与 #196.Param |
| 146 | TGetFromContext_Float | Name=`PartialEvaluation`；Variability=TRAN[29] `System` |
| 184 | TConstantInteger | Value=5（15 个直接父，热常量） |
| 198 | TConstantInteger | Value=−5（本公式 2 个父） |

— 完 —
