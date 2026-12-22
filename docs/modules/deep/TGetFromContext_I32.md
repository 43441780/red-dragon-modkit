# TGetFromContext_I32 · 从上下文获取·I32（深度档案）

> 类名 `TGetFromContext_I32` · class_id **27** · **11 个实例** · 3 个声明属性（Name / Variability / _ShortDatabaseName）
> 状态 **needs_test**（数据/引用图确定；运行时读 Name 还是 _ShortDatabaseName、上下文值从哪来等未测）· 作者 `deep-ctx-i32` · 2026-12-21
> 对应 JSON：[data/modules/deep/TGetFromContext_I32.json](../../../data/modules/deep/TGetFromContext_I32.json)

**一句话**：它不是单位模块，而是 `Eugen::Evaluable` 的 **int32「从求值上下文取值」叶子**——只读 3 个标量、0 出引用；11 个对象全在两个 top-level 单例求值器宿主里：9 个作战略自动结算的 int 实参（Moral / Cohesion / DeckValue × first-second-max），2 个在 `TModernWarfareUnitDescriptorResource #113877`（`parCapacity` 走 EffectiveParams；`parNumber` 直接喂 5 个 2Param 比较）。

**目录**

- [0. 一句话 / 结论摘要](#0-一句话--结论摘要)
- [1. 它做什么：Evaluable 的 int32 上下文取值叶子](#1-它做什么evaluable-的-int32-上下文取值叶子)
- [2. 声明属性（全部 3 个）](#2-声明属性全部-3-个)
- [3. 11 个实例全表](#3-11-个实例全表)
- [4. 引用关系](#4-引用关系)
- [5. 怎么用 / 怎么改](#5-怎么用--怎么改)
- [6. 与 TGetFromContext_Float（29 实例）深档的对照](#6-与-tgetfromcontext_float29-实例深档的对照)
- [7. 坑（TL;DR）](#7-坑tldr)
- [8. 证据与来源](#8-证据与来源)
- [9. 实验规格（全部 not_run）](#9-实验规格全部-not_run)
- [10. 未决问题](#10-未决问题)
- [附录 A · 公式与色阶](#附录-a--公式与色阶)
- [附录 B · 紧凑清单](#附录-b--紧凑清单)

---

## 0. 一句话 / 结论摘要

| 问题 | 结论 | 证据强度 |
|---|---|---|
| 它是什么 | `Eugen::Evaluable` 的 int32 上下文 getter 叶子（`TGetFromContextWithExpectedType<int>` 的 NDF 类） | RTTI（H 特化）+ 槽位 + 用法；高可信，未反编译 |
| 有多少 | 11 个；Name 11 个互不相同；只有 1 个带 SDN（`parNumber`） | 全库只读解析，确定 |
| 在哪 | 两个 top-level 单例：`TStrategicMapAutoResolveCalculatorDescriptor #113`（9）、`TModernWarfareUnitDescriptorResource #113877`（2） | 闭包 BFS，确定 |
| 怎么被用 | 10 个 = `TFunctionCall.EffectiveParams` 的 int 实参（#114/#115/#116/#113881，10 个不同 TAlias，全部在函数体被引用）；1 个 = `TIntrinsicCall_2Param.Param0` ×5（#113985 parNumber） | 入边全量枚举，确定 |
| 出引用 | 0（3 个属性全是标量） | 确定 |
| 共享 | 10 个 EffectiveParams getter 单父；#113985 被同一棵树内 5 个 2Param 共用；无跨宿主共享；两宿主为全局单例 | 确定 |
| T-34 | #19914 的 295 对象闭包里 **0** 个本类（也没有任何 `TGetFromContext_*` / `TAlias`） | BFS，确定 |
| 运行时按哪个名字取值 | `Name` 还是 `_ShortDatabaseName`？**未测**；唯一有 SDN 的 #113985 两者都=parNumber（无冲突样本） | 待测 gfi32_t01 |
| 上下文值从哪来 | NDF 里没有；两宿主都无入边（top-level 单例），应由引擎/调用方填 | 未决 |
| 与 Float 比 | 同模板（`<H>` vs `<M>`）；29 vs 11；20+9 vs 10+1；Float 有 3 个死参数和 #114009 冲突，I32 都没有 | 见 §6 |

---

## 1. 它做什么：Evaluable 的 int32 上下文取值叶子

### 1.1 RTTI：它就是 `TGetFromContextWithExpectedType<int>`

`archive/shelved/reverse_engineering/re_rtti.txt`：

| 行 | 符号 | 说明 |
|---|---|---|
| 15206 | `TGetFromContext@Evaluable@Eugen` | 基类（上下文 getter） |
| 15245 | `TGetFromContextWithExpectedType@H@Evaluable@Eugen` | **H = int**（MSVC 名字修饰）；NDF 类 `TGetFromContext_I32` |
| 15275 / 15276 | `TTypedEvaluableGetFromContext@H$00/$0A` | 带缓存的 int typed getter（两个特化） |
| 15241 | `TGetFromContextWithExpectedType@M@Evaluable@Eugen` | M = float（`TGetFromContext_Float`，29 实例） |
| 15246 / 15251 | `TGetFromContextWithExpectedType@I@…` / `@_N@…` | 兄弟类：unsigned / bool |
| 666 | `TVariability@Evaluable@Eugen` | Variability 属性的类型 |
| 15189–15192、15297 | `PBVTVariability@Evaluable@Eugen` traits | 同族属性 traits |
| 14107–14111 | `TAlias` / `TFunctionDeclaration` / `TFunctionCall` / `TIntrinsicCall_1Param` / `TIntrinsicCall_2Param` | 同属 Evaluable 表达式的邻居 |

**解释（高可信，未反编译）**：求值表达式走到这个叶子时，按它的**名字**到当前 Evaluable 求值上下文里查一个 int32 并返回。它自己没有 `Value`、没有默认值、没有子节点；不是常量，也不是模块。数据里 11 个实例全是 `int` 槽/比较用，没有任何 float/字符串运算把它当别用。

### 1.2 两种使用方式

```text
方式 A：函数实参（10 个，全在 EffectiveParams）
  #113.MoralEvaluable #114
    ├─ EffectiveParams[0] = #121 TGetFromContext_I32  Name="FirstBattalionMoral"
    │       ……→ #124 MoralEvaluator.Params[0] = TAlias #149 "firstBattalionMoral":int
    ├─ [1] #122 SecondBattalionMoral  ↔ #150 secondBattalionMoral
    └─ [2] #123 MaxBattalionMoral     ↔ #151 maxBattalionMoral
  Code #148 = (((first − second) × IF(max == 0){0} ELSE {1.0/max}) × 1)

方式 B：直接当比较操作数（仅 #113985 parNumber，5 个 2Param 节点）
  #113877.AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880 (TIntrinsicCall_3Param)
    └─ IF((ctx.parNumber >= 0) & (ctx.parNumber < 3)){0}
       ELSE IF(parNumber < 5){1} ELSE IF(<7){2} ELSE IF(<9){3} ELSE {4}
      其中五个 `ctx.parNumber` 全是同一个对象 #113985（5 个 TIntrinsicCall_2Param.Param0）
```

- 方式 A 的 **10 个 getter 都只被一个 `TFunctionCall.EffectiveParams` 槽引用一次（单父）**，且与 TAlias 逐槽对齐。
- 方式 B 只有一个 getter 对象，被 5 个 2Param 共用（不是 5 个对象）。

### 1.3 两个宿主

| # | 宿主类（唯一实例） | 角色 | 闭包对象 / 其中本类 | 本类 getter |
|---|---|---|---:|---|
| 113 | `TStrategicMapAutoResolveCalculatorDescriptor` | 战略地图自动结算的评分公式（Moral / Cohesion / DeckValue / TypeValue / SupportBonus / PartialResult / Total） | 94 / 9 | #121–123、#125–127、#129–131 |
| 113877 | `TModernWarfareUnitDescriptorResource` | 现代战争 UI 的单位信息 token/色阶求值资源（14 个 `*Evaluable` 字段 + token/MapList） | 374 / 2 | #113903 parCapacity、#113985 parNumber |
| 50 | `TModernWarfarePlayerXPCalculatorDescriptor` | XP 计算器；**不是**本类宿主（只用到 Float/U32/Bool） | 63 / 0 | — |

两个宿主都是**各自类的唯一实例、top-level（0 入边）**：NDF 里没有任何对象指向它们，引擎应按类取这个单例来用。图上看不到从单位到它们的边（T-34 闭包里也没有），但运行时它们可能是全局 UI / 战略结算规则。

### 1.4 它不是什么

- 不是模块：11 个对象都不在任何 `Modules` 里；`data/editor/project.json` 相关字符串全 0，`/unit` 看不到。
- 不是常量：没有 `Value` 属性；不能把 getter 的数值直接改。
- 不是 `TAlias`（形参声明，只有 `_ShortDatabaseName` / `ExpectedType` 两个属性）；也不是 `TPinnableValue`（有 `InitialValue`）。
- 没有任何出引用：3 个属性为 `TableString` / `TransTableReference` / `TableString`，不含 `ObjectReference` / `List` / `Map`。

---

## 2. 声明属性（全部 3 个）

| 属性 | prop_id | 类型 | 填充 | 值分布 | 一句话 |
|---|---:|---|---|---|---|
| `Name` | 158 | TableString | **11/11**（fill 1.0） | 11 个不同字符串 | **上下文键**（读哪个 int 参数），不是显示名 |
| `Variability` | 159 | TransTableReference | **11/11**（fill 1.0） | 11/11 = TRAN[29] `System` | TVariability 标签，语义未证 |
| `_ShortDatabaseName` | 1580 | TableString | **1/11**（fill 0.091） | 1 个 = `parNumber`（=Name） | 直连表达式 getter 的第二个键；仅 #113985 |

属性顺序：10 个老式 `[Name, Variability]`；1 个新式 `[_ShortDatabaseName, Name, Variability]`（仅 #113985）。没有 `ClassNameForDebug`，没有其它属性。

> ⚠ `schema_reference.json` 的自动释义三条都不能照字面：`Name`=「名称（直译）」、`Variability`=「变化幅度」、
> `_ShortDatabaseName`=「内部短名（Descriptor_ 前缀）」。本类真实值是上下文键 / TVariability 标签 / 第二个上下文键，
> 没有 Descriptor_ 前缀。schema 的 samples 是 STRG/TRAN **下标**：Name 51/52/53 → FirstBattalionMoral /
> SecondBattalionMoral / MaxBattalionMoral；SDN 29563 → parNumber；Variability 的 "TRAN System" → n.trans[29]。

### 2.1 `Name`（上下文键）

- **含义**：求值时从上下文里取哪个 int32 的名字。
  - 10 个 EffectiveParams getter：与对应 `TAlias._ShortDatabaseName` 忽略大小写 **10/10** 相同；其中 **9 个仅大小写不同**（PascalCase ↔ lowerCamel：`FirstBattalionMoral` ↔ `firstBattalionMoral` 等），**1 个完全相同**（`parCapacity`）。
  - 1 个直连 getter：`parNumber`（#113985），是 `AccuracyAndHEAPPowerAndArmorIndexColorEvaluable` 的输入。
- **11 个值，互不相同**（全部 11 个 Name 都是唯一的）：9 个战略 `First/Second/MaxBattalion{Moral,Cohesion,DeckValue}` + 2 个 UI `parCapacity` / `parNumber`。
- **改法**：改它 = 换读哪个上下文键；未知键/大小写的后果未测（gfi32_t04/t02/t07）。`TableString` 是 STRG 下标，不是内联文本。
- **坑**：原版 PascalCase 的上下文键不是笔误（9/10 与 alias 大小写不同）；不要把 `FirstBattalionMoral` 改成跟 alias 一样来「统一」。

### 2.2 `Variability`（11/11 = `System`）

- **类型**：`TransTableReference`，存 TRAN 下标：29 → `n.trans[29] == "System"`。
- **RTTI**：`TVariability@Evaluable@Eugen`（:666）、`PBVTVariability` traits（:15189–15192、15297）。不是数值。
- **值**：11/11 = System；**全库只有 5 个 `TGetFromContext_*` 类带 Variability 属性，共 55 个实例全部 System**（Float 29 / I32 11 / U32 11 / String 3 / Bool 1）。别处没有这个属性，没有第二种值。
- **语义**：可能是取值的可变性/来源分类（System = 系统上下文），**未验证**（gfi32_t06）。
- **改法**：保留原样，照抄 TRAN 下标 29；不要当数值「变化幅度」改。

### 2.3 `_ShortDatabaseName`（仅 1 个直连 getter 有）

- **填充**：1/11；**恰好是唯一作为 2Param 操作数的 getter #113985**（Float 是 9 个直连 getter 有，20 个 EffectiveParams getter 没有 —— 同一规律）。
- **值**：仅 `#113985 parNumber`，与 `Name` **完全相同**；没有冲突样本。
- **谁是权威？未测**。Float 有唯一冲突 `#114009`（Name=parStabilizer / SDN=parOptics）；本类没有这种原版 bug 样本，必须人为造冲突（gfi32_t01）。
- **改法**：要换 #113985 的键时 Name/SDN 一起改；不要「好心」只改一个再宣称验证过。其余 10 个 getter 没有该属性，别随意补。

---

## 3. 11 个实例全表

ID 两簇：**121–131**（9 个，老式，只有 Name+Variability）与 **113903、113985**（2 个高 id；113903 老式，113985 新式带 SDN）。

### 3.1 10 个 EffectiveParams getter（TFunctionCall.EffectiveParams，按槽位配 TAlias）

| id | Name | call | slot | 函数（声明） | 对应 TAlias | 宿主.字段 | Name vs alias | alias 表达式引用 |
|---:|---|---:|---:|---|---|---|---:|---:|
| 121 | FirstBattalionMoral | 114 | 0 | MoralEvaluator #124 | firstBattalionMoral #149 | #113.MoralEvaluable | 仅大小写 | 1 |
| 122 | SecondBattalionMoral | 114 | 1 | MoralEvaluator #124 | secondBattalionMoral #150 | #113.MoralEvaluable | 仅大小写 | 1 |
| 123 | MaxBattalionMoral | 114 | 2 | MoralEvaluator #124 | maxBattalionMoral #151 | #113.MoralEvaluable | 仅大小写 | 2 |
| 125 | FirstBattalionCohesion | 115 | 0 | CohesionEvaluator #128 | firstBattalionCohesion #153 | #113.CohesionEvaluable | 仅大小写 | 1 |
| 126 | SecondBattalionCohesion | 115 | 1 | CohesionEvaluator #128 | secondBattalionCohesion #154 | #113.CohesionEvaluable | 仅大小写 | 1 |
| 127 | MaxBattalionCohesion | 115 | 2 | CohesionEvaluator #128 | maxBattalionCohesion #155 | #113.CohesionEvaluable | 仅大小写 | 2 |
| 129 | FirstBattalionDeckValue | 116 | 0 | DeckValueEvaluator #132 | firstBattalionDeckValue #157 | #113.DeckValueEvaluable | 仅大小写 | 1 |
| 130 | SecondBattalionDeckValue | 116 | 1 | DeckValueEvaluator #132 | secondBattalionDeckValue #158 | #113.DeckValueEvaluable | 仅大小写 | 1 |
| 131 | MaxBattalionDeckValue | 116 | 2 | DeckValueEvaluator #132 | maxBattalionDeckValue #159 | #113.DeckValueEvaluable | 仅大小写 | 2 |
| 113903 | parCapacity | 113881 | 1 | AmmoCapacityIndexColorEvaluator #113904 | parCapacity #113941 | #113877.AmmoCapacityIndexColorEvaluable | **完全相同** | 16 |

- **10 个 alias 全活**（都在函数体里被引用），不像 Float 的 3 个死参数（#133–135）。
- `#113881.EffectiveParams[0]` 是 `TGetFromContext_String #113902 parAmmoType`（同 call 的另一个实参，不是本类）。
- 每个 getter 恰好 1 个父（单引用）；alias 自身有多个叶子（`max*` 2 个，#113941 16 个）。

### 3.2 1 个直连表达式 getter（2Param 操作数）

| id | Name | _ShortDatabaseName | 宿主字段（3Param 根） | 2Param 入边 | 算子（全部 Param0） |
|---:|---|---|---|---:|---|
| 113985 | parNumber | parNumber | AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880 | **5** | `>=`×1（p>=0）、`<`×4（p<3 / p<5 / p<7 / p<9） |

5 个 2Param 父（互不相同；全部是 Param0，没有 Param1 用法）：

| 2Param | 表达式 | 阈值常量 | 父 |
|---:|---|---|---|
| 113936 | `parNumber >= <none>` | 空 TConstantInteger **#160**（疑=0） | #113900.Param0 |
| 113937 | `parNumber < 3` | TConstantInteger **#178**（Value=3） | #113900.Param1 |
| 113938 | `parNumber < 5` | TConstantInteger **#184**（Value=5） | #113901.Param0 |
| 113986 | `parNumber < 7` | TConstantInteger **#106351**（Value=7） | #113939.Param0 |
| 114036 | `parNumber < 9` | TConstantInteger **#114081**（Value=9） | #113987.Param0 |

- #113936 与 #113937 先被 `&` (#113900) 组合；#113900 = `(p>=0) & (p<3)`。
- 完整嵌套：`#113880 → #113901(P2) → #113939(P2) → #113987(P2)`，4 个 3Param、6 个 2Param、8 个 TConstantInteger、1 个 I32 getter（#113880 闭包 **19** 对象）。

### 3.3 分布速查

- 角色：effective_param 10 / expression_operand 1；宿主 #113→9、#113877→2；top_level 0；out_edges 0；in_edges 15。
- Name 11 个不同；SDN 1 个不同；Name∪SDN 11 个（没有第二个名字）；Variability 11/11 System。
- EffectiveParams 对齐：10 槽 → 10 个不同 TAlias；1 个名称完全相同（parCapacity）、9 个仅大小写；10/10 lower() 相同；10/10 alias 被函数体引用。
- direct：1 个 getter、5 条 2Param 边 → 5 个不同父；算子 `>=` 1、`<` 4；全部 Param0。
- 无 `ClassNameForDebug`；无其它引用类；无 Param1 入边。

---

## 4. 引用关系

### 4.1 出引用：0

3 个属性都是标量：TableString / TransTableReference / TableString。11/11 无 ObjectReference / List / Map 引用，不是 TAlias 的引用者，也不指向任何 Evaluable。它是纯叶子。

### 4.2 入引用：15 条

| 父.属性 | 条数 | 目标 | 备注 |
|---|---:|---|---|
| `TFunctionCall.EffectiveParams` | 10 | 10 个不同 getter | 4 个 call：#114×3、#115×3、#116×3、#113881×1；每 getter 单父 |
| `TIntrinsicCall_2Param.Param0` | 5 | 仅 #113985 | #113936/#113937/#113938/#113986/#114036 |
| **合计** | **15** | 11/11 有入边 | 0 个无引用；0 个 top-level |

- 没有其它类直接引用本类：无 `TFunctionDeclaration` / `TActionCall` / `TAlias` / `TPinnableValue` 的直接边。
- TAlias 与本类没有对象引用：只有「`Params[i]` ↔ `EffectiveParams[i]`」的槽位/名称对齐关系（§4.3）。
- 全部 15 个父都落在两个宿主闭包内（见 §4.5）。

### 4.3 与 TAlias 的配对（10 个 EffectiveParams）

- 相应函数声明的 `Params[i]` 与 `EffectiveParams[i]` **10/10 槽位一一对应**，名字 lower() 相同（9 个仅大小写、1 个完全相同）。所有 `ExpectedType` 都是 `int`。
- 10 个 TAlias 的引用计数（含 `Params` 1 条）：#149=2、#150=2、#151=3、#153=2、#154=2、#155=3、#157=2、#158=2、#159=3、#113941=17。
  - 也就是表达式内叶子：1、1、2、1、1、2、1、1、2、16；**全部 >0（没有死槽）**。
- 3 个战略函数同形：`((first − second) × IF(max == 0){0} ELSE {1.0/max}) × {1,1,3}`；`Moral/Cohesion` 的末尾 ×1 共用 `TConstantInteger #102=1`，`DeckValue` 的 ×3 用 `#178=3`。
- 1 个 UI 函数 `AmmoCapacityIndexColorEvaluator #113904`：alias #113941 `parCapacity` 被 16 个 2Param.Param0 引用（16 个不同阈值常量，见附录 A）。
- `#113985 parNumber` 不配 TAlias：它是直连操作数，不是 EffectiveParams；不要为它硬找 alias。

### 4.4 与 2Param / 3Param 的关系

- **直接**：只有 #113985 指向 5 个 `TIntrinsicCall_2Param`（全为 Param0）：
  - #113936 (>= 空#160) 与 #113937 (<3) 经 `&` (@113900) 组成第一个条件；
  - #113938 (<5)、#113986 (<7)、#114036 (<9) 各是一个 3Param 的条件。
  - 它们都在 `AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880` 的闭包（19 对象）里；完整式见附录 A。
- **间接**：`#113881` 的 `TIntrinsicCall_3Param #113940` 使用 alias #113941 的 16 个 2Param；它由 `TIntrinsicCall_3Param` 深档计为 30 个 2Param、28 个 3Param（#113940 表达式闭包 86 对象；含 #113904 声明的闭包 87 对象）。这些与 #113985 的树是不同字段。
- 3Param 深档（398 对象 / 10 类）里唯一的 `TGetFromContext_I32` 就是 #113985（与我们的闭包复核一致）。
- 2Param 深档的 `TGetFromContext_I32`：Param0 5 条 / 1 对象（=本档）；Param1 0 条。
- `TFunctionCall` 深档的 `TGetFromContext_I32`：10 个实参（=本档），各单父。

### 4.5 共享与宿主闭包

| 对象 | 闭包对象 | 本类 getter | 是否 top-level | 入边 |
|---|---:|---:|---|---:|
| #113 `TStrategicMapAutoResolveCalculatorDescriptor` | 94 | 9 | 是（唯一实例） | 0 |
| #113877 `TModernWarfareUnitDescriptorResource` | 374 | 2 | 是（唯一实例） | 0 |
| #50 `TModernWarfarePlayerXPCalculatorDescriptor` | 63 | 0 | 是（唯一实例） | 0 |
| #19914 `Unit_T34_85M`（对照） | 295 | 0 | 否（被单位系统链引用） | — |

- **无跨宿主共享**：9 + 2 = 11，每个 getter 只属于一个宿主的闭包。
- 10 个 EffectiveParams getter **单父**（只被一个 TFunctionCall 的 EffectiveParams 引用），克隆它/重指简单。
- **#113985** 被同一表达式树内 5 个 2Param 共用：改它的 Name/SDN = 5 个判断一起换输入；只改一个条件要克隆 getter 再只重指那个 2Param。
- **邻近共享节点**（改阈值前必看）：
  - #113941 `parCapacity` alias：**17** 条入边（`Params[1]` + 16 个 `2Param.Param0`）；
  - 空 `#160` TConstantInteger：**38** 条入边（36 个父，包含本类 2 处：parNumber 的 `>= 0` 与 0 档返回值）；
  - `#178=3`：39 条入边；`#184=5`：15 条；`#106351=7`：2 条；`#114081=9`：1 条（仅本类）；
  - 分支/守卫常量：`#95=2` 32 条、`#102=1` 36 条、`#106211=4` 39 条；`#180` TConstantFloat=1.0 20 条。
  - `parCapacity` 的 16 个阈值常量里 9 个被全库共用（见附录 A），只有 7 个是该表达式独有的（#114145=10、#114169=30、#114171=500、#114172=1000、#114192=40、#114193=2000、#114211=3000）；其余 `#160`、`#95`、`#106211`、`#106537`、`#114035`、`#106448`、`#178`、`#184`、`#106580` 都是共享的。
- 分支子树共享（3Param 深档 + 入边复核）：**Canon 与 Artillery 共用 #114040**（2 个父，#114040 内有 10/20/30/40 四个比较）；**Grenade / LAW / Rocket 共用 #114151**（3 个父，3/4/5/6）；改其中一档会同时影响这些支。

### 4.6 T-34 相关

- `Unit_T34_85M` = `TUniteAuSolDescriptor` **#19914**；它的 295 对象全图闭包里 **TGetFromContext_I32 = 0**，所有 `TGetFromContext_*` = 0，`TAlias` = 0；两宿主 #113 / #113877 也都不在闭包。
- `data/editor/project.json` 里 `TGetFromContext* / TFunctionCall / TFunctionDeclaration / TIntrinsicCall_* / TAlias` 以及两宿主、`parCapacity`、`parNumber` 的字符串计数全 0；`core/assemble_model.py` 无表达式 op → **/unit 完全看不到本类**。
- 所以：**T-34 与 TGetFromContext_I32 在 NDF 数据图上没有关系**（静态上改本类不会通过对象图影响 T-34）。
- 但两个宿主是 top-level 单例（0 入边、各自类唯一）：如果现代战争 UI（#113877）或战略自动结算运行时对 T-34 也生效，仍可能被间接调用——只是 NDF 图里没有边，无法从数据证明。

---

## 5. 怎么用 / 怎么改

**入口现状**：不是模块，不能 add_unit_module；`/unit`（`data/editor/project.json`）里相关类 0 个；`core/assemble_model.py` 没有表达式 op。只能通用 NDF 编辑/脚本：
`core/ndf_build.py` 有 `clone_object` / `add_string` 等可缩放重建；`core/ndf_edit.py` 的 `NdfEditor.set_scalar` 只支持数值/Bool 标量（Name 是 TableString，不能直接用它改），也不处理 ObjectReference 重指。测试请用副本，保存后**重启**（NDF 启动加载）再验。

### 5.1 先定位

1. **战略自动结算 #113**：`MoralEvaluable #114` → #124 MoralEvaluator ← #121/#122/#123（slots 0/1/2，alias #149/#150/#151）；`CohesionEvaluable #115` → #128 ← #125/#126/#127（#153–155）；`DeckValueEvaluable #116` → #132 ← #129/#130/#131（#157–159）。
2. **现代战争 UI #113877**：
   - `AmmoCapacityIndexColorEvaluable #113881`：`EffectiveParams[1]` = #113903 parCapacity（slot1 ↔ #113941）；`[0]` 是 String getter parAmmoType。
   - `AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880`：直接 3Param 树；5 个 `parNumber` 比较 = #113936/#113937/#113938/#113986/#114036。

### 5.2 怎么改（按影响面从小到大）

1. **只调档位/阈值 → 别动 getter**：改它旁边的 `TConstantInteger` 阈值/分支值。阈值几乎全是共享对象（§4.5），先克隆常量、只重指目标 2Param/3Param；例如 parNumber 的 3/5/7/9 分别 #178/#184/#106351/#114081，只有 #114081 是独占的，其余必须克隆。
2. **换读哪个上下文键**：克隆 getter → 改 `Name`（#113985 两个名字一起改）→ 重指调用侧（`TFunctionCall.EffectiveParams[i]` 的元素、或某个 `2Param.Param0`）。
   - EffectiveParams：把 `EffectiveParams[i]` 的元素换成克隆 id（i 不能错，见坑 6）；要避免改共享 call 就克隆整条链。
   - 直连：#113985 被 5 个父共用；要只改一条比较，克隆 getter 并只重指该 2Param。
3. **想硬编码数值**：克隆 call 后把 getter 槽换成 `TConstantInteger`（同为 int Evaluable 叶子；未测，gfi32_t05）。若引擎校验类型/类可能加载失败。
4. **增/删形参**：保持 `TFunctionDeclaration.Params` 与 `TFunctionCall.EffectiveParams` 同长度、同位置、同类型。新 int 形参：同位置加 `TAlias`（ExpectedType=int）→ 同位置加 `TGetFromContext_I32`（Name 对齐）→ 函数体引用新 alias。不要重排（原版 10/10 对齐）。
5. **顺序**：先备好新 getter/常量 → 改父指针/槽位 → 最后改宿主字段 → 保存 → 重启 → 触发战略自动结算或看现代战争 UI 色阶（对比基线）。
6. 要隔离全局影响，只能整链克隆（两个宿主是 top-level 单例，目前无 UI 支持）；别直接改宿主字段/共享常量做实验。

### 5.3 不能做的事

- 不能直接改 getter 的「值」（没有 Value）；值来自上下文。
- 不能在 `/unit` 里看到它；不要试图 add_unit_module。
- 不要改 `Variability`、不要乱改 Name 的大小写/拼写（除非测试）。
- 不要重排 EffectiveParams / Params。
- 不要把 #113985 的 Name/SDN 单独改一面试图证明权威性（gfi32_t01 才能判读）。
- 不要因为「T-34 没有」就断言运行时 #113877 不会用于 T-34。

---

## 6. 与 TGetFromContext_Float（29 实例）深档的对照

> 对照文件：[TGetFromContext_Float.json](../../../data/modules/deep/TGetFromContext_Float.json) / [TGetFromContext_Float.md](TGetFromContext_Float.md)

| 维度 | TGetFromContext_Float | TGetFromContext_I32 |
|---|---|---|
| RTTI 特化 | `TGetFromContextWithExpectedType<M>`（float） | `<H>`（int） |
| class_id / 实例 | 19 / 29 | 27 / 11 |
| prop_id | 134 Name / 135 Var / 1579 SDN | 158 Name / 159 Var / 1580 SDN |
| 宿主 | #50 XP（3）、#113 战略（9）、#113877 UI（17） | #113 战略（9）、#113877 UI（2）；#50 无 |
| 用法 | 20 EffectiveParams + 9 直连（44 条 2Param 边：Param0 41 / Param1 3） | 10 EffectiveParams + 1 直连（5 条 2Param 边，全 Param0） |
| 有效参数死活 | 20 个中 3 个死参数（#133–135；#136.Code=空 #160） | 10/10 全活（alias 在函数体都有叶子） |
| SDN | 9 个直连全有；20 个 EffectiveParams 全无 | 仅 1 个直连 (#113985) 有；10 个 EffectiveParams 全无 |
| Name/SDN 冲突 | 唯一 #114009（Name=parStabilizer / SDN=parOptics） | 无（唯一 SDN 的 #113985 两者=parNumber） |
| 入边 / 出边 | 64 / 0；29/29 有入边 | 15 / 0；11/11 有入边 |
| 阈值常量 | 直连为 TConstantFloat（float32） | 全部 TConstantInteger（int32） |
| T-34 | 闭包 0、project 0 | 闭包 0、project 0 |
| 相同点 | 同模板同 3 属性同义；`Variability` 全 System；0 出边；EffectiveParams 按槽位对齐 alias；直连才有 SDN；宿主都是 top-level 单例 | 同左 |

**综上**：I32 是 Float 的整数兄弟，结构规律几乎一样，但 I32 的 10 个函数实参全部被使用、没有 Name/SDN 冲突；它的 1 个直连 getter 是 UI 通用整数索引 `parNumber`。

---

## 7. 坑（TL;DR）

1. **schema 自动释义全不适用**：Name=上下文键（非显示名）；Variability=TVariability 标签（不是「变化幅度」）；`_ShortDatabaseName`=第二个上下文键（不是 Descriptor_ 短名）。
2. **只有 3 个属性**：Name 11/11、Variability 11/11、SDN 1/11（仅 #113985）；没有 Value、没有 ClassNameForDebug；其余 10 个没有 SDN，别随意补。
3. **不是模块、不是常量、0 出引用**：`/unit` 和 `project.json` 0 命中；不能 add_unit_module，也不能直接 set 一个「值」。
4. **Name vs SDN 未测且无冲突样本**：唯一有 SDN 的 #113985 Name=SDN=parNumber。不要拿「两者相同」当权威性证据；要 gfi32_t01 人为造冲突。
5. **两套式样**：10 个 `[Name, Variability]` + 1 个 `[_ShortDatabaseName, Name, Variability]`；前者是所有的 EffectiveParams getter，后者是唯一的直连 getter。Float 亦同（20/9）。
6. **EffectiveParams 按槽位对齐**：10/10 类型+名字 lower() 对齐；9 个仅大小写不同（FirstBattalionMoral↔firstBattalionMoral 等），parCapacity 完全相同。不要重排/删改一侧；别「统一」大小写。
7. **10 个 EffectiveParams alias 全活**：不是 Float 那种 3 个死参数。max* 各有 2 个叶子，parCapacity 有 16 个；改这些 getter 会变公式。
8. **#113985 5 个父共用**：改它=5 个比较一起换输入；只改一条要克隆 getter 后只重指那个 2Param。
9. **阈值/分支常量高度共享**：空 #160 38 条、#178=3 39 条、#184=5 15 条、#106351=7 2 条、#114081=9 1 条；#95=2 32、#102=1 36、#106211=4 39。不要直接 set 共享常量；先 clone 再沿父链重指。parCapacity 16 个阈值中 9 个也是共享的（#160/#95/#106211/#106537/#114035/#106448/#178/#184/#106580）。
10. **alias/子树也共享**：#113941 parCapacity 17 条入边（Params+16 个 2Param），#113931 parAmmoType 被 3 个函数声明共享；Canon/Artillery 共用 #114040（10/20/30/40），Grenade/LAW/Rocket 共用 #114151（3/4/5/6）。改一个阈值可能跨支生效。
11. **两宿主是全局单例**：#113（战略自动结算）与 #113877（现代战争 UI 资源）都是各自类唯一实例、top-level、0 入边。就地改动影响所有结算/所有单位 UI，不是某个单位或 T-34 私有。
12. **T-34 静态不可达**：295 闭包 0 个本类、0 TGetFromContext_*、0 TAlias；project 0。但宿主无入边 top-level，运行时 T-34 的现代战争 UI 是否用它不能由数据图断言。
13. **int/float 混算**：战略三式的除法是 `1.0/max`（TConstantFloat #180），末尾 ×1/×3 是 int（#102/#178）→ 输出 float。不要为了「整数」改 1.0；#178=3 同时是 `<3` 阈值和全库 39 条入边。
14. **空 #160 是 0 属性对象（不是 Value=0）**：`parNumber >= 0`、`max* == 0`、0 档返回都靠它；沿用 TConstantInteger 深档的推断（未实测）。不要给它补 Value，也别当坏引用删掉。
15. **负输入边界**：按原式，负的 parNumber 会（首支要求 >=0）落入 `p<5` 的 1 档、不是 0；负的 parCapacity 对已知 ammoType 也同理。别擅自交换 Param0/Param1 或改条件顺序。
16. **别和 Float 混**：#113880 用 I32 #113985 parNumber（不是 TGetFromContext_Float）；#113877 的 AmmoCapacityIndexColorEvaluable 用 parCapacity（I32，EffectiveParams），同字段同 call 的 `parAmmoType` 是 TGetFromContext_String #113902。
17. **Variability 不要动**：全库 55 个 getter 全是 System，没第二种值；删/改效果未测（gfi32_t06）。
18. **别把 `_ShortDatabaseName` 的大小写当普通名字**：`parNumber` 与 `parCapacity` 原拼写如此；搜索时用原字符串。

---

## 8. 证据与来源

**数据（全部为 2026-12-21 只读重解析）**

- `data/reports/schema_reference.json` → TGetFromContext_I32：objects=11；Name TableString 11/11 fill 1.0 samples 51/52/53；Variability TransTableReference 11/11 fill 1.0 samples ["TRAN System"]；_ShortDatabaseName TableString 1/11 fill 0.091 samples 29563。解析：n.strings[51/52/53]=FirstBattalionMoral / SecondBattalionMoral / MaxBattalionMoral；n.strings[29563]=parNumber；n.trans[29]=System。
- `data/ndf/everything.ndfbin`（126,019 对象 / 375 类）：class_id=27；prop_id 158/159/1580；11 = 10×[Name,Variability] + 1×[_ShortDatabaseName,Name,Variability]；无 ClassNameForDebug；0 top-level；0 out_edges。
- 值：Name 11 个不同；SDN 1 个（=Name）；Variability 11/11=System；全库带 Variability 的只有 5 个 TGetFromContext_* 类，共 55 个实例全 System。
- 入边 15 = TFunctionCall.EffectiveParams 10 + TIntrinsicCall_2Param.Param0 5；11/11 有入边；无其它类直接入边；无 Param1 入边。
- 10 个 EffectiveParams 的映射/alias/引用计数见 §3.1；10 个 alias 都 >0（全活）；9 个 Name 仅大小写不同 + parCapacity 完全相同。
- #113985 的 5 个 2Param 父与阈值：#113936>=空#160 / #113937<3#178 / #113938<5#184 / #113986<7#106351 / #114036<9#114081；#113880 闭包 19 对象（4×3Param、6×2Param、8×TConstantInteger、1×I32 getter）。
- 闭包：#113=94（本类 9）、#113877=374（2）、#50=63（0）、T-34 #19914=295（0）；#113/#113877 是各自类唯一实例、top-level、0 入边。
- 共享复核：空 #160 38 入边/36 父；#178 39；#184 15；#106351 2；#114081 1；#95 32；#102 36；#106211 39；#180 20；#113941 alias 17。
- `archive/builds/pre-restore/everything_live.ndfbin`：同 11 个、同 id、同 Name/SDN/Variability。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`：TGetFromContext_I32 objects=11、property_count=3、Name 11/Variability 11/_ShortDatabaseName 1，与本次一致。
- `data/editor/project.json`：相关类/键字符串全 0；`core/assemble_model.py` 仅有 clone_unit/clone_module/add_ref/add_unit_module/set_prop/check（无表达式 op）；`core/ndf_edit.py` 的 set_scalar 只支持数值/Bool；`core/ndf_build.py` 有 clone_object/add_string。

**RTTI（archive/shelved/reverse_engineering/re_rtti.txt）**

- :15206 `TGetFromContext@Evaluable@Eugen`；:15245 `TGetFromContextWithExpectedType@H@Evaluable@Eugen`（int）；:15275–15276 `TTypedEvaluableGetFromContext@H$00/$0A`；:15241 M(float)；:15246 I(unsigned)；:15251 _N(bool)；:666 `TVariability@Evaluable@Eugen`；:15189–15192 / :15297 traits；:14107–14111 家族。
- 未反编译；`Name` vs `_ShortDatabaseName`、上下文填充、缓存行为均未证。

**交叉一致性**

- TFunctionCall 深档：EffectiveParams 45 个全为 TGetFromContext_*，其中 I32 10 个（+1 个直连 #113985 不在实参中），与本次 10 槽完全一致。
- TAlias 深档：int 形参 10 ↔ TGetFromContext_I32 10；#113941 17 条入边；#149–159 的引用计数一致。
- TIntrinsicCall_2Param 深档：TGetFromContext_I32 Param0 5 条 / 1 对象；#113900、#113937 等节点一致。
- TIntrinsicCall_3Param 深档：I32 #113985 是唯一一个；AccuracyAndHEAPPowerAndArmor 的 4 个 3Param 根（#113880/#113901/#113939/#113987）一致；parNumber 色阶 `[0,3)→0; <5→1; <7→2; <9→3; else 4`（同 §附录 A）。
- TConstantInteger 深档：空 #160 38/36、#178 39、#184 15、#106351 2、#114081 1；与本次一致。
- TGetFromContext_Float 深档：29 个 Float、20 EffectiveParams、9 直连、#114009 冲突；对照见 §6。

**社区/文档查过什么**

- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`：grep `GetFromContext` / `parNumber` / `parCapacity` / `BattalionMoral` → 0 命中。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（含 `effects.md`）：只有 effect 参数（`parPower`、`parShotCount` 等），全量 grep `GetFromContext` / `Evaluable` / `parNumber` / `TAlias` → 0 命中。
- `archive/research/rd_mod-src/development/docs/*.md`：grep `Evaluable` / `GetFromContext` / `TAlias` / `TFunctionCall` / `IntrinsicCall` / `parNumber` / `parCapacity` → 0 命中。
- `archive/research` 全量检索（含 `GetFromContext` / `parNumber` / `BattalionMoral` / `parCapacity` / `TGetFromContext_I32`）→ 0 命中；`archive/shelved/docs/COMPONENT_AUDIT.md` 只列 1 条 TGetFromContext_Float；`archive/shelved/projects/editor/zh_labels.json` 只列 5 个类名。
- `web_search`：`TGetFromContext_I32`、`TGetFromContext` Wargame Red Dragon、`parNumber` `parCapacity` Wargame Evaluable、`AccuracyAndHEAPPowerAndArmorIndexColorEvaluable`、Eugen `TGetFromContextWithExpectedType` int → 无相关公开命中（只返回无关结果/SteamDB 等）。
- 全部来源清单见 JSON `sources`（含 DEEP_PLAN §2、docs/NDF_DATA_GRAMMAR.md §1.2–1.4、UNIT_SCHEMA 等）。

---

## 9. 实验规格（全部 not_run）

| id | 怎么做（测试副本） | 看什么 / 判读 |
|---|---|---|
| `gfi32_t01_name_vs_sdn_parnumber` | 克隆 #113985 为两变体：A 只把 SDN 改 parCapacity（Name 仍 parNumber）；B 只把 Name 改 parCapacity（SDN 仍 parNumber）；分别把 #113936/#113937/#113938/#113986/#114036 的 Param0 全重指克隆，让 #113880 走克隆。找 parCapacity 与 parNumber 档位不同的单位，比较 #113877 该字段 0..4 输出。 | 只改 SDN 就变 → SDN 权威；只改 Name 就变 → Name 权威；都不变 → 另有缓存/文件不读。这是本类唯一能查明 Name vs SDN 的办法（原版无冲突样本）。 |
| `gfi32_t02_name_case_sensitivity` | 克隆 #121，Name `FirstBattalionMoral`→`firstBattalionMoral`（跟 alias 同大小写），重指 #114.EffectiveParams[0]；跑 first/second Moral 不等、非 0 的战略自动结算，和基线比。 | 结果相同 → 上下文键查找不区分大小写（或规范化）；归零/报错/变化 → 区分大小写。 |
| `gfi32_t03_effective_params_slot_vs_name` | 只交换 #114.EffectiveParams[0] 与 [1]（#121 ↔ #122），不动 Params/alias/Name；跑同一战略结算局面，看 Moral 符号是否翻转。 | 翻转 → 按槽位绑定到 Params[i]（禁止重排）；不变 → 按名绑定或场景无差别。 |
| `gfi32_t04_missing_context_key` | 克隆 #121，Name→不存在的 `NoSuchBattalionMoral`，重指 #114.EffectiveParams[0]；触发战略自动结算看 Moral 项/加载日志。 | 0 / 缺省 / 报错 / 崩溃 → unknown key 行为。 |
| `gfi32_t05_constant_in_effective_param` | 克隆 TFunctionCall #114（保留 Function=#124），克隆的 EffectiveParams[0] 换成显式 TConstantInteger Value=100 或 5；#113.MoralEvaluable 重指克隆 call；跑同一局面。 | 能加载且输出变 → EffectiveParams 可硬编码 int；加载失败 → 必须保留 TGetFromContext_I32。 |
| `gfi32_t06_variability_effect` | 克隆 #121：A 删 Variability；B 改为另一 TRAN（如 TRAN[28]='Fx'）；分别重指 #114.EffectiveParams[0]。 | 无影响 → 只是元数据；加载/求值出错或变化 → 被校验/被读的标签。 |
| `gfi32_t07_parcapacity_missing_key` | 克隆 #113903，Name→不存在的 `parNoSuchCapacity`，重指 #113881.EffectiveParams[1]；选已知 parAmmoType/容量的单位看 AmmoCapacityIndexColorEvaluable 的 0..4。 | 0 / 异常 / 回退 → unknown key；值不变则复核该字段是否读 parCapacity。 |
| `gfi32_t08_parnumber_threshold_9` | 克隆 #114081（9）→10，只重指 #114036.Param1；若能找到/构造 parNumber∈[9,10) 的样本，比较 AccuracyAndHEAPPowerAndArmorIndexColorEvaluable 是否 4→3。 | 变化 → 阈值活、按 parNumber 分档；不动 → 先确认 parNumber 输入来源。 |
| `gfi32_t09_effective_key_cross` | 克隆 #121，Name→已存在的 `FirstBattalionCohesion`，重指 #114.EffectiveParams[0]；选 Moral 与 Cohesion 输入不同的局面。 | 变化 → Name 是上下文键且可复用；不变/归零 → 有白名单或另有绑定。 |
| `gfi32_t10_parcapacity_branch_share` | 克隆 #114145（10）→12，重指共享子树 #114040 内的对应 2Param.Param1；分别用 Canon/Artillery 单位（parCapacity≈10..12）比较 AmmoCapacityIndexColorEvaluable 的 1/2 档边界。 | 两支同时移动 → 证明 #114040 共用；只一支动 → 需重核 3Param 深档共享关系（预期同动）。 |

---

## 10. 未决问题

1. **Name vs `_ShortDatabaseName` 谁被运行时读**（或优先级/回退）？本类唯一 SDN 的 #113985 两者=parNumber，无冲突样本；需 gfi32_t01。
2. **战略三输入的上下文值由谁/何时填入**：First/Second/Max Battalion Moral、Cohesion、DeckValue 在 NDF 里没有任何定义对象/字段，只有 getter 名；#113 是无入边 top-level 单例。
3. **`parCapacity` 的值来源**：现代战争 UI 的弹药容量到底是哪个单位字段/聚合结果（最大弹药数、弹匣数、武器汇总…）？NDF 只给名字+阈值，没有来源。
4. **`parNumber` 的值来源/量纲**：如何从武器/装甲数据合成、是否 0 起连续整数、`HEAP` 具体指什么；NDF 只给 3/5/7/9 的 0..4 色阶。
5. **上下文键查找是否区分大小写**：9/10 个 EffectiveParams Name 与 TAlias 仅大小写不同，原版能跑；gfi32_t02。
6. **EffectiveParams ↔ Params 绑定依据**：槽位 index 还是 Name？原版一一对应，静态分不出；gfi32_t03。
7. **未知上下文键行为**：返回 0 / 缺省 / 报错 / 崩溃？无样本；gfi32_t04、gfi32_t07。
8. **EffectiveParams 能否接受 TConstantInteger 或其它 Evaluable**：RTTI 是 `vector<refptr<TEvaluable>>`（比 TGetFromContext_* 宽），但全库 45/45 实参都是 getter；gfi32_t05。
9. **Variability=System 的语义与是否校验**：全库 55 个 getter 全 System，无第二种值；gfi32_t06。
10. **为什么只有直连 getter 带 SDN**（I32 1 个、Float 9 个都是直连；所有 EffectiveParams getter 都没有）？是对象新旧式差异吗？补/删 SDN 是否影响加载？
11. **负输入边界**：按原式，负 parNumber 会落到 1 档；负 parCapacity 对已识别 ammoType 同理。运行时是否可能传负值？
12. **两宿主如何被引擎找到/何时启用**：#113 像战略地图自动结算，#113877 像现代战争 UI；无入边 top-level，图上看不出来。若 T-34 在现代战争 UI 中显示，运行时可能间接用 #113877。
13. **空 #160 运行时是否确实=0**：`parNumber>=0`、`max*==0`、各 0 档返回都依赖它；沿用 TConstantInteger 深档推断，未实测。
14. **其它版本/文件是否还有 I32 实例**：只查 `everything.ndfbin` 与 pre-restore（11/11 一致），其它 pak 未查。

---

## 附录 A · 公式与色阶

记号：`p` = 该字段 getter 读到的上下文 int；`<none>` = 0 属性空常量（#160 TConstantInteger，疑=0）。

### A.1 战略自动结算三式（#113）

| 函数（Code） | getter → alias | 公式（按表达式树逐字复核） |
|---|---|---|
| #124 MoralEvaluator（#148） | #121 FirstBattalionMoral→#149；#122 SecondBattalionMoral→#150；#123 MaxBattalionMoral→#151 | `((firstBattalionMoral − secondBattalionMoral) × IF(maxBattalionMoral == 0){0} ELSE {1.0 / maxBattalionMoral}) × 1` |
| #128 CohesionEvaluator（#152） | #125 FirstBattalionCohesion→#153；#126 SecondBattalionCohesion→#154；#127 MaxBattalionCohesion→#155 | `((firstBattalionCohesion − secondBattalionCohesion) × IF(maxBattalionCohesion == 0){0} ELSE {1.0 / maxBattalionCohesion}) × 1` |
| #132 DeckValueEvaluator（#156） | #129 FirstBattalionDeckValue→#157；#130 SecondBattalionDeckValue→#158；#131 MaxBattalionDeckValue→#159 | `((firstBattalionDeckValue − secondBattalionDeckValue) × IF(maxBattalionDeckValue == 0){0} ELSE {1.0 / maxBattalionDeckValue}) × 3` |

- 结构：`(first − second)` 是 2Param；乘 `TIntrinsicCall_3Param` 守卫（#187/#189/#191）；守卫条件 `max == 空 #160`，then 为 0，else 为 `TConstantFloat #180=1.0 / max`；最后乘 `#102=1`（Moral/Cohesion 共用）或 `#178=3`。
- 因 `1.0/max` 是 float，整式输出 float；`×1`/`×3` 的 TConstantInteger 只是末尾常量（别为了「整数」改）。
- 下游（供参照）：#119 PartialResultEvaluator 把 moralEvaluation + cohesionEvaluation + deckValueEvaluation + typeValueEvaluation + supportBonusEvaluation 相加（这些是 TGetFromContext_Float 的键）；#120 TotalEvaluator 做 round/clamp。I32 getter 本身只负责前三个函数的 first/second/max 输入。

### A.2 parNumber → AccuracyAndHEAPPowerAndArmorIndexColorEvaluable（#113877 字段，根 #113880）

`IF((p >= 0) & (p < 3)){0} ELSE IF(p < 5){1} ELSE IF(p < 7){2} ELSE IF(p < 9){3} ELSE {4}`

| p 区间 | 输出 |
|---|---:|
| [0,3) | 0 |
| [3,5) | 1 |
| [5,7) | 2 |
| [7,9) | 3 |
| ≥9 | 4 |
| 负值（按原式） | 1（首支因 >=0 失败，落到 p<5；不是无值） |

阈值对象：#160（空，≥0 守卫）、#178=3、#184=5、#106351=7、#114081=9；分支值 #160=0、#102=1、#95=2、#178=3、#106211=4。

### A.3 parCapacity → AmmoCapacityIndexColorEvaluable（#113877 字段，根 #113940）

每个已知 parAmmoType 的分支：`IF((parCapacity >= 0) & (parCapacity < t1)){0} ELSE IF(p < t2){1} ELSE IF(p < t3){2} ELSE IF(p < t4){3} ELSE {4}`；未知 ammoType → 0。

| parAmmoType（estring） | t1 / t2 / t3 / t4 | 0 / 1 / 2 / 3 / 4 档 |
|---|---|---|
| ATGM、SAM | 2 / 4 / 6 / 8 | [0,2) / [2,4) / [4,6) / [6,8) / ≥8 |
| Canon | 10 / 20 / 30 / 40 | [0,10) / [10,20) / [20,30) / [30,40) / ≥40 |
| Autocannon | 500 / 1000 / 2000 / 3000 | [0,500) / [500,1000) / [1000,2000) / [2000,3000) / ≥3000 |
| Artillery | 10 / 20 / 30 / 40 | 同 Canon（共用 #114040 子树） |
| Grenade | 3 / 4 / 5 / 6 | [0,3) / [3,4) / [4,5) / [5,6) / ≥6 |
| Bullet | 500 / 1000 / 1500 / 2000 | [0,500) / [500,1000) / [1000,1500) / [1500,2000) / ≥2000 |
| LAW | 3 / 4 / 5 / 6 | 同 Grenade |
| Rocket | 3 / 4 / 5 / 6 | 同 Grenade（Grenade/LAW/Rocket 共用 #114151 子树） |
| 其它 | — | 0 |

阈值对象映射：2=#95、3=#178、4=#106211、5=#184、6=#106537、8=#106448、10=#114145、20=#114035、30=#114169、40=#114192、500=#114171、1000=#114172、1500=#106580、2000=#114193、3000=#114211、0=#160。16 个比较节点（16 个不同阈值）全部 `Param0=#113941`、`Param1=阈值`。`#114035`(20) 有 2 个父（#113984/#114122），`#106580`(1500)、`#106448`(8)、`#106537`(6) 等也跨支复用。

---

## 附录 B · 紧凑清单

**EffectiveParams（10）**：`121,122,123`（#114→#124；slots 0/1/2 ↔ #149/#150/#151）· `125,126,127`（#115→#128；0/1/2 ↔ #153/#154/#155）· `129,130,131`（#116→#132；0/1/2 ↔ #157/#158/#159）· `113903`（#113881[1]→#113904；↔ #113941）。

**直连（1，唯一有 SDN）**：`113985` `parNumber`（=SDN），5 个 2Param 父 `113936,113937,113938,113986,114036`（全 Param0）。

**11 个 Name**：FirstBattalionMoral、SecondBattalionMoral、MaxBattalionMoral、FirstBattalionCohesion、SecondBattalionCohesion、MaxBattalionCohesion、FirstBattalionDeckValue、SecondBattalionDeckValue、MaxBattalionDeckValue、parCapacity、parNumber（全不同）。

**逐 id、逐值、宿主/槽位/别名的机器可读表**：见 JSON `instances` 数组；公式与阈值见 JSON `formulas`；与 Float 的对照见 `comparison_with_float`。
