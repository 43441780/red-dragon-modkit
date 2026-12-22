# TGetFromContext_U32 · 从上下文获取·U32（深度档案）

> 类名 `TGetFromContext_U32` · class_id **17** · **11 个实例** · 2 个声明属性（Name / Variability） · 状态 **needs_test**（数据/引用图确定；运行时取值语义未实测） · 作者 `deep-ctx-u32` · 2026-12-21
> 对应 JSON：[data/modules/deep/TGetFromContext_U32.json](../../../data/modules/deep/TGetFromContext_U32.json)
> 同族已深档：[TGetFromContext_Float](TGetFromContext_Float.md)（29 个实例）

**一句话**：它不是单位模块，而是 `Eugen::Evaluable` 的**无符号 32 位整数（U32）「从求值上下文取值」叶子**——只有 Name（上下文键）与 Variability 两个标量，没有 Value、没有出引用；11 个对象全部是 `TFunctionCall.EffectiveParams` 的实参，只供给两个 top-level 全局单例：#50 的 XP 计算（9 个）与 #113 的战略自动结算（2 个）。

**目录**

- [0. 一句话 / 结论摘要](#0-一句话--结论摘要)
- [1. 它做什么：Evaluable 的无符号整数上下文取值叶子](#1-它做什么evaluable-的无符号整数上下文取值叶子)
- [2. 声明属性（全部 2 个）](#2-声明属性全部-2-个)
- [3. 11 个实例全表](#3-11-个实例全表)
- [4. 引用关系](#4-引用关系)
- [5. T-34-85M 与共享](#5-t-34-85m-与共享)
- [6. 怎么用 / 怎么改](#6-怎么用--怎么改)
- [7. 坑（TL;DR）](#7-坑tldr)
- [8. 证据与来源](#8-证据与来源)
- [9. 实验规格（全部 not_run）](#9-实验规格全部-not_run)
- [10. 未决问题](#10-未决问题)
- [附录 A · 六个函数的公式（U32 的去向）](#附录-a--六个函数的公式u32-的去向)
- [附录 B · 11 个实例的紧凑清单](#附录-b--11-个实例的紧凑清单)

---

## 0. 一句话 / 结论摘要

| 问题 | 结论 | 证据强度 |
|---|---|---|
| 它是什么 | `Eugen::Evaluable` 的 unsigned 32-bit 上下文取值叶子（RTTI `TGetFromContextWithExpectedType<I>`，I=unsigned） | RTTI + 类名 + 11/11 槽位/别名类型；高可信，未反编译 |
| 有多少个 | **11** 个；10 个不同 Name（`InGameDurationXP` ×2）；无 `_ShortDatabaseName` | 全库只读解析，确定 |
| 在哪 | 两个 top-level 单例：#50 `TModernWarfarePlayerXPCalculatorDescriptor` 9 个；#113 `TStrategicMapAutoResolveCalculatorDescriptor` 2 个；#113877 UI 资源 **0** 个 | 闭包 BFS，确定 |
| 怎么被用 | 11/11 都是 `TFunctionCall.EffectiveParams[i]` → 6 个 call / 6 个函数；**0 条直接 2Param/3Param 入边**（经 TAlias 间接 14 条边 / 11 个节点） | 全量入边，确定 |
| 出引用 | **0**（2 个属性都是标量） | 确定 |
| 共享 | getter 不跨宿主共享（每个入度=1）；TAlias **#77 inGameDurationXP** 被 #60/#67 共享；#58/#63 同名不同对象 | 确定 |
| T-34 | #19914 的 295 对象闭包 **0** 个本类（同族 0、TAlias 0） | BFS，确定 |
| 运行时读哪个名字 / 上下文值从哪来 | **未测**：Name vs TAlias 名、大小写、未知键、上下文注入均未知 | needs_test |
| 与 Float 比 | 29 vs 11；Float 多 9 个直连 2Param getter + 9 个 SDN；U32 全是 EffectiveParams、无 SDN、无 UI 宿主 | 两档交叉，确定 |

---

## 1. 它做什么：Evaluable 的无符号整数上下文取值叶子

### 1.1 RTTI：它是 `TGetFromContextWithExpectedType<I>`（I=unsigned）

`archive/shelved/reverse_engineering/re_rtti.txt`：

| 行 | 符号 | 说明 |
|---|---|---|
| 15206 | `TGetFromContext@Evaluable@Eugen` | 基类（从求值上下文取值） |
| 15241 | `TGetFromContextWithExpectedType@M@Evaluable@Eugen` | **M = float**（MSVC 修饰名）；NDF 类 `TGetFromContext_Float` 的模板 |
| 15245 / **15246** / 15251 | 同模板的 `@H@`(int) / **`@I@`(unsigned)** / `@_N@`(bool) | 兄弟 NDF 类 `TGetFromContext_I32` / **`TGetFromContext_U32`** / `TGetFromContext_Bool` |
| 15273 / 15274 | `TTypedEvaluableGetFromContext@I$00/$0A` | 带缓存的 unsigned typed getter（两特化） |
| 666 | `TVariability@Evaluable@Eugen` | Variability 属性的类型（`const TVariability*`） |
| 15189–15192 / 15297 | `PBVTVariability` 属性 traits | 同上字段的 traits |
| 14107–14111 | `TAlias` / `TFunctionDeclaration` / `TFunctionCall` / `TIntrinsicCall_1Param` / `TIntrinsicCall_2Param@Evaluable@Eugen` | 同一 Evaluable 表达式家族的邻居 |

**解释（高可信，未反编译）**：求值表达式走到这个叶子时，用它的 **Name** 到当前 Evaluable 求值上下文里查一个 unsigned（32-bit）值并返回。它自己没有 `Value`、没有默认值、没有子节点；不是常量，也不是模块。NDF 类名里的 U32 与 RTTI 的 `I`（unsigned）以及 11/11 槽位的 TAlias `ExpectedType='unsigned'` 三者一致。

### 1.2 使用方式：11/11 都是函数实参（EffectiveParams）

```text
XP（宿主 #50 TModernWarfarePlayerXPCalculatorDescriptor）
  #50.GameDurationXPEvaluable → TFunctionCall #51
      EffectiveParams[0] → TGetFromContext_U32 #56  Name="InGameDuration"
      Params[0]          → TAlias #75              inGameDuration : unsigned
      Code               → #57 GameDurationXPEvaluator / #74
  求值：读 ctx.InGameDuration → 按槽位传给 inGameDuration → 函数体 #111 / #91 等处使用

战略（宿主 #113 TStrategicMapAutoResolveCalculatorDescriptor）
  #113.SupportBonusEvaluable → TFunctionCall #118
      EffectiveParams[0] → TGetFromContext_U32 #137 Name="FirstBattalionSupportPawnNumber"
      EffectiveParams[1] → TGetFromContext_U32 #138 Name="SecondBattalionSupportPawnNumber"
      Params[0/1]        → TAlias #165 / #166          : unsigned
      Code               → #139 SupportBonusEvaluator / #164
```

**没有 TGetFromContext_U32 直接当 2Param/3Param 的操作数**：2Param 节点读到的是 **TAlias 叶子**，不是 getter 对象。11 个 alias 的表达式入边共 **14 条 alias→2Param 边、11 个不同节点**（§4.3）；3Param 直接引用 0 条。

### 1.3 两个宿主是什么

| # | 宿主类（唯一实例） | 角色 | 闭包对象 / 其中本类 | U32 getter |
|---|---|---|---:|---|
| 50 | `TModernWarfarePlayerXPCalculatorDescriptor` | 对局 XP 公式（GameDuration / VictoryLevel / Winstreak / Bonus / Total，call #51–55） | 63 / **9** | #56 #58 #61 #63 #65 #68 #69 #70 #71 |
| 113 | `TStrategicMapAutoResolveCalculatorDescriptor` | 战略地图自动结算（7 个 call，SupportBonus 在 #118） | 94 / **2** | #137 #138 |
| — | `TModernWarfareUnitDescriptorResource` **#113877**（不是本类宿主） | 现代战争 UI 的单位 token/色阶求值资源（同族 Float 的宿主） | 374 / **0** | — |

两个宿主都是**各自类的唯一实例、top-level（0 入边）**：NDF 里没有任何对象指向它们，引擎按类取这个单例来用。所以图上看不到从单位到它们的边（T-34 闭包里也没有），但运行时可能是全局结算规则。对比：同为上下文 getter，Float 有三个宿主（多一个 #113877 UI 资源，17 个 Float）；U32 完全不进 #113877。

### 1.4 它不是什么

- **不是模块**：不在任何 `Modules` 里；`data/editor/project.json` 中 `TGetFromContext* / TFunctionCall / TAlias` 计数全 0；`core/assemble_model.py` 的 op 词汇里没有表达式构造。`/unit` 当前完全看不到本类。
- **不是常量**：没有 `Value` 属性；**不能**把 getter 的数值直接改。
- **不是 `TAlias`**：TAlias 是函数形参声明（`_ShortDatabaseName` + `ExpectedType`），本类是实参 getter（`Name` + `Variability`）。
- **不是 `TPinnableValue`**（后者有 `InitialValue`、在 LocalVariables/NamedParams 里）。
- 没有任何出引用：2 个属性分别 TableString / TransTableReference。

---

## 2. 声明属性（全部 2 个）

| 属性 | prop_id | 类型 | 填充 | 值分布 | 一句话 |
|---|---:|---|---|---|---|
| `Name` | 129 | TableString | **11/11**（fill 1.0） | 10 个不同字符串（`InGameDurationXP` ×2） | **上下文键**（读哪个 unsigned 参数），不是显示名 |
| `Variability` | 130 | TransTableReference | **11/11**（fill 1.0） | 11/11 原始值 29（按 TRAN 表读 `System`） | TVariability 标签；语义未证 |

- **属性顺序 11/11 都是 `[Name, Variability]`**；没有 `_ShortDatabaseName`、没有 `ClassNameForDebug`、没有其它属性（因此也不存在 Float #114009 那种 Name/SDN 冲突）。
- 11/11 在 30,258 个 top-level 对象里为 **0**；0 条出边。

> ⚠ `schema_reference.json` 的自动释义不能照字面：`Name`=「名称（直译）」、`Variability`=「变化幅度」。
> 本类真实值是上下文键 / TVariability 标签。schema 的 samples 是 STRG/TRAN **下标**
> （Name 14/16/19 → `InGameDuration` / `InGameDurationXP` / `InWinstreak`；`TRAN System` → n.trans[29]），
> 不是数值本身。`Variability` 另见 §2.2 的 TransTableReference 读法警示。

### 2.1 `Name`（上下文键）

- **含义**：求值时上下文里要读哪个 unsigned 参数的名字。
- **11/11 有值、10 个不同**：`InGameDuration` (#56)、`InGameDurationXP` (#58 #63，两个不同对象)、`InWinstreak` (#61)、`InPercent` (#65)、`InVictoryLevelXP` (#68)、`InKillsBonusXP` (#69)、`InCommandPointsBonusXP` (#70)、`InCasualtiesBonusXP` (#71)、`FirstBattalionSupportPawnNumber` (#137)、`SecondBattalionSupportPawnNumber` (#138)。
- **与 TAlias 的关系**：11/11 与对应 `TAlias._ShortDatabaseName` 忽略大小写相同，但 **0 个完全相同、11 个仅大小写不同**：getter 用 PascalCase，alias 用 lowerCamel（`InGameDuration`↔`inGameDuration`、`InWinstreak`↔`inWinstreak`、`FirstBattalionSupportPawnNumber`↔`firstBattalionSupportPawnNumber` …）。
- **语义（由公式/形参名反推，不是运行时实测）**：
  - `InGameDuration`：对局时长；`#57` 公式按 35.0 封顶（>100 钳到 100）。
  - `InGameDurationXP`：对局时长给出的 XP 基数；分别在 `#60` 乘 `inVictoryLevelMultiplier`、在 `#67` 乘连胜倍率后进奖励百分比分支。
  - `InWinstreak`：连胜数；`#62` 中 `/10.0 + 1` 后封顶 2。
  - `InPercent`：奖励百分比；`#67` 中按 bool 条件选 `inPercent` 或 `100 - inPercent`。
  - `InVictoryLevelXP` / `InKillsBonusXP` / `InCommandPointsBonusXP` / `InCasualtiesBonusXP`：四项 XP 奖励分；`#73` 求和后乘 `inTotalXpMultiplier`。
  - `First/SecondBattalionSupportPawnNumber`：战略自动结算中双方支援 pawn 数；`#139` 比较两者给 +1.0 / −1.0 / 0。
- **原拼写照抄**：`InWinstreak`（没有第二个大写 S；Float 的对应键叫 `InWinStreakMultiplier` 是不同对象）；`InGameDuration` 与 `InGameDurationXP` 是两个键。
- **改法**：改它 = 换读哪个上下文键（未知键/大小写行为未测，先克隆 getter；见 §6、§9）。

### 2.2 `Variability`（原始值 29，TRAN 读法 `System`）

- **原始值 11/11 = 29**；按 `n.trans` 表读是 `System`。全库同族 5 个 `TGetFromContext_*` 类共 **55** 个实例也全是 29/`System`（Float 29 / U32 11 / I32 11 / String 3 / Bool 1）。
- RTTI：`TVariability@Evaluable@Eugen`（:666），属性类型 `const TVariability*`，属性 traits 在 :15189–15192 / :15297。
- 它**不是** auto 释义的“变化幅度”数值；具体可变性语义/是否被校验/是否作缓存键未证（needs_test）。
- ⚠ 读法谨慎：同族的 `TIntrinsicCall.Intrinsic` 字段也是 `TransTableReference` 类型，但它的数值实际是 EvaluableIntrinsics **枚举内码**，不能当 TRAN 下标读（TIntrinsicCall_2Param 深档 errata）。所以这里只断言 **“原始值 29；按 TRAN 表读作 System”**，不宣称引擎语义就是字符串 System。
- **改法**：原版无第二种值，勿改/删；要试就克隆（`ctxu32_t07`：删属性 / 改 28='Fx' 等看加载/求值是否报错）。保留时照抄 TransTableReference 原始值 29。

---

## 3. 11 个实例全表

属性顺序均为 `[Name, Variability]`；Name 下标是 STRG 下标；TAlias 全部 `ExpectedType=unsigned`；名字匹配 11/11 都是 `case_only`。

| #id | Name | STRG | 宿主 | 宿主字段 | call | slot | 函数 → Code | TAlias |
|---:|---|---:|---|---|---:|---:|---|---|
| 56 | `InGameDuration` | 14 | #50 | `GameDurationXPEvaluable` | #51 | 0 | #57 `GameDurationXPEvaluator` → #74 | #75 `inGameDuration` |
| 58 | `InGameDurationXP` | 16 | #50 | `VictoryLevelXPEvaluable` | #52 | 0 | #60 `VictoryLevelXPEvaluator` → #76 | #77 `inGameDurationXP` |
| 61 | `InWinstreak` | 19 | #50 | `WinstreakMultiplierEvaluable` | #53 | 0 | #62 `WinstreakMultiplierEvaluator` → #79 | #80 `inWinstreak` |
| 63 | `InGameDurationXP` | 16 | #50 | `BonusEvaluable` | #54 | 0 | #67 `BonusEvaluator` → #81 | #77 `inGameDurationXP` |
| 65 | `InPercent` | 22 | #50 | `BonusEvaluable` | #54 | 2 | #67 `BonusEvaluator` → #81 | #83 `inPercent` |
| 68 | `InVictoryLevelXP` | 25 | #50 | `TotalXPEvaluable` | #55 | 0 | #73 `TotalXPEvaluator` → #85 | #86 `inVictoryLevelXP` |
| 69 | `InKillsBonusXP` | 26 | #50 | `TotalXPEvaluable` | #55 | 1 | #73 `TotalXPEvaluator` → #85 | #87 `inKillsBonusXP` |
| 70 | `InCommandPointsBonusXP` | 27 | #50 | `TotalXPEvaluable` | #55 | 2 | #73 `TotalXPEvaluator` → #85 | #88 `inCommandPointsBonusXP` |
| 71 | `InCasualtiesBonusXP` | 28 | #50 | `TotalXPEvaluable` | #55 | 3 | #73 `TotalXPEvaluator` → #85 | #89 `inCasualtiesBonusXP` |
| 137 | `FirstBattalionSupportPawnNumber` | 67 | #113 | `SupportBonusEvaluable` | #118 | 0 | #139 `SupportBonusEvaluator` → #164 | #165 `firstBattalionSupportPawnNumber` |
| 138 | `SecondBattalionSupportPawnNumber` | 68 | #113 | `SupportBonusEvaluable` | #118 | 1 | #139 `SupportBonusEvaluator` → #164 | #166 `secondBattalionSupportPawnNumber` |

### 3.1 分布速查

- **ID**：低簇 `56–71`（9 个：56,58,61,63,65,68,69,70,71）+ `137–138`（2 个）；无高 id 簇。
- **宿主**：#50 = 9， #113 = 2；#113877 = 0。全部在 `EffectiveParams`，无 direct expression getter。
- **call / 函数 / Code**：6 个 call（51,52,53,54,55,118）→ 6 个函数（57,60,62,67,73,139）→ 6 个 Code（74,76,79,81,85,164）。
- **槽位**：`EffectiveParams[0]` ×6、`[1]` ×2、`[2]` ×2、`[3]` ×1。11/11 getter 入度=1。
- **名字**：10 个不同；`InGameDurationXP` ×2（#58/#63），其余 9 个各 1。
- **TAlias**：10 个不同（#75 #77 #80 #83 #86 #87 #88 #89 #165 #166）；#77 被 2 个函数声明共享。
- **类型**：11/11 `ExpectedType='unsigned'`；11/11 名字 lower() 一致、0 完全一致、11 仅大小写一致。
- **Variability**：11/11 原始值 29。
- **出边 / top-level**：0 / 0。
- **闭包**：#50 63 对象、#113 94 对象、#113877 374 对象；T-34 #19914 295 对象。

---

## 4. 引用关系

### 4.1 出引用：0

2 个属性全是标量（TableString / TransTableReference），11/11 没有任何 ObjectReference、List 或 Map 引用；它不指向 TAlias、常量或任何 Evaluable。

### 4.2 入引用：11 条，全部来自 TFunctionCall.EffectiveParams

| call | 宿主字段 → 函数 | 槽 → getter | U32 个数 |
|---:|---|---|---:|
| #51 | #50.`GameDurationXPEvaluable` → #57 `GameDurationXPEvaluator` (#74) | [0]→#56 `InGameDuration` | 1 |
| #52 | #50.`VictoryLevelXPEvaluable` → #60 `VictoryLevelXPEvaluator` (#76) | [0]→#58 `InGameDurationXP`（[1]=#59 Float） | 1 |
| #53 | #50.`WinstreakMultiplierEvaluable` → #62 `WinstreakMultiplierEvaluator` (#79) | [0]→#61 `InWinstreak` | 1 |
| #54 | #50.`BonusEvaluable` → #67 `BonusEvaluator` (#81) | [0]→#63 `InGameDurationXP`；[2]→#65 `InPercent`（[1]=#64 Float、[3]=#66 Bool） | 2 |
| #55 | #50.`TotalXPEvaluable` → #73 `TotalXPEvaluator` (#85) | [0]→#68；[1]→#69；[2]→#70；[3]→#71（[4]=#72 Float） | 4 |
| #118 | #113.`SupportBonusEvaluable` → #139 `SupportBonusEvaluator` (#164) | [0]→#137 `FirstBattalionSupportPawnNumber`；[1]→#138 `SecondBattalionSupportPawnNumber` | 2 |

- 全库枚举（126,019 个对象的所有 ObjectReference / List / MapList / Map 递归）：除这 11 条外**无任何入边**；没有 `TFunctionDeclaration.Code` / `TIntrinsicCall_*` / `TAlias` / 其它描述符字段直接指向本类。
- 11/11 每个 getter 入度恰为 1；6 条入边来自同一宿主 #50、1 条来自 #113。
- 两个宿主本身是 top-level、0 入边、每类唯一实例 → NDF 内没有从单位图到这些 getter 的路径。

### 4.3 与 TAlias / 2Param / 3Param 的关系

- **槽位配对**：11/11 getter 所在 `EffectiveParams[i]` 的声明 `Params[i]` 都是 TAlias 且 `ExpectedType='unsigned'`；11/11 lower() 同名，0 完全同名、11 仅大小写不同。45/45 全类槽位对齐表也记 unsigned 11 槽 / 10 个 TAlias / getter 类 TGetFromContext_U32（TFunctionCall 深档 §3.3）。
- **10 个 TAlias**：#75 `inGameDuration`、#77 `inGameDurationXP`、#80 `inWinstreak`、#83 `inPercent`、#86 `inVictoryLevelXP`、#87 `inKillsBonusXP`、#88 `inCommandPointsBonusXP`、#89 `inCasualtiesBonusXP`、#165 `firstBattalionSupportPawnNumber`、#166 `secondBattalionSupportPawnNumber`。
- **#77 跨函数共享**：#77 同时是 #60 `VictoryLevelXPEvaluator.Params[0]` 与 #67 `BonusEvaluator.Params[0]`（入度 4 = 2 个 Params + #76/#108 两个 2Param）。#58/#63 两个 getter 同名 `InGameDurationXP`、都槽位 0、都配 #77，但它们是**两个独立对象**。
- **2Param 只是间接引用 alias**（不是直接引用 getter）：14 条 alias→2Param 边、11 个不同节点；0 条直接指向本类对象的入边。

| TAlias（unsigned） | 2Param 节点（短名） | 在公式里的位置 |
|---|---|---|
| #75 `inGameDuration` | #111 `-` | `35.0 - inGameDuration` |
| #77 `inGameDurationXP` | #76 `*`；#108 `*` | `inGameDurationXP * inVictoryLevelMultiplier`；`inGameDurationXP * inWinStreakMultiplier` |
| #80 `inWinstreak` | #101 `/` | `inWinstreak / 10.0` |
| #83 `inPercent` | #97 `*`；#104 `-` | `(...) * inPercent`；`100 - inPercent` |
| #86 `inVictoryLevelXP` | #110 `+` | `inVictoryLevelXP + inKillsBonusXP` |
| #87 `inKillsBonusXP` | #110 `+` | 同上（同一节点读两 alias） |
| #88 `inCommandPointsBonusXP` | #105 `+` | `(... + inCommandPointsBonusXP)` |
| #89 `inCasualtiesBonusXP` | #99 `+` | `(... + inCasualtiesBonusXP)` |
| #165 `firstBattalionSupportPawnNumber` | #179 `>`；#192 `<` | 两个比较的左侧 |
| #166 `secondBattalionSupportPawnNumber` | #179 `>`；#192 `<` | 两个比较的右侧 |

- **3Param**：0 条直接入边；10 个 U32 alias 也从不作为 3Param 的直接叶子（IF 条件是 #74/#79/#81/#164 的 Param0，它们引用嵌套 2Param 或 bool alias #84；U32 只在子树里的 2Param 出现）。

### 4.4 共享与宿主闭包

- **11 个 getter 互不共享、各只有一个父**（11 条入边 / 11 个父槽）。删除/重指一个不影响其它槽。
- 但**名字会重**：`InGameDurationXP` 两个对象 #58（#52） / #63（#54）；按名查找是否会合流未知（`ctxu32_t05`）。
- **下游共享**：TAlias #77（#60/#67 两个声明）；再往下 2Param 节点共享（#110 同时读 #86/#87；#179/#192 同时读 #165/#166）。改函数体常量/节点会外溢（见 TIntrinsicCall 深档）。
- **闭包构成为（复核）**：
  - #50：63 对象 = TIntrinsicCall_2Param 18、TAlias 12、**TGetFromContext_U32 9**、TFunctionCall 5、TFunctionDeclaration 5、TGetFromContext_Float 3、TIntrinsicCall_3Param 3、TConstantInteger 3、TConstantFloat 3、TGetFromContext_Bool 1、宿主 1。
  - #113：94 对象 = TIntrinsicCall_2Param 23、TAlias 20、TGetFromContext_I32 9、TGetFromContext_Float 9、TFunctionCall 7、TFunctionDeclaration 7、TIntrinsicCall_3Param 7、TConstantInteger 5、TConstantFloat 3、**TGetFromContext_U32 2**、宿主 1、TIntrinsicCall_1Param 1。
  - #113877：374 对象 = …、TGetFromContext_Float 17、I32 2、String 3、**U32 0**。
- 三个宿主都是各自类唯一实例、top-level、0 入边；NDF 里没有对象指向它们。

### 4.5 T-34 相关（详见 §5）

`Unit_T34_85M #19914` 的 295 对象闭包中 `TGetFromContext_U32`=0、`TGetFromContext_*` 全族 0、TAlias 0；#50/#113/#113877 都不在闭包。`data/editor/project.json` 中 TGetFromContext_U32 / TGetFromContext / TFunctionCall / TAlias 计数全 0。

### 4.6 与已深档 `TGetFromContext_Float`（29）逐项对比

| 维度 | TGetFromContext_Float（29） | TGetFromContext_U32（11） |
|---|---|---|
| 实例数 | 29 | 11 |
| 声明属性 | Name, Variability, `_ShortDatabaseName`（3） | Name, Variability（2） |
| `_ShortDatabaseName` | 9/29 有（全部是 2Param 直连 getter） | **0/11**（类没有此属性，无 Name/SDN 冲突） |
| 宿主 | #50=3、#113=9、**#113877=17** | #50=9、#113=2、**#113877=0** |
| 用法 | 20 个 EffectiveParams 实参 + 9 个直接 2Param 操作数（44 条直接 2Param 边） | 11 个 EffectiveParams 实参；0 个直接 2Param/3Param（经 alias 间接 14 边/11 节点） |
| 入边 | 64 | 11 |
| TAlias 名匹配 | 20 个 EffectiveParams：8 完全同 + 12 仅大小写不同 | 11 个 EffectiveParams：**0 完全同 + 11 仅大小写不同** |
| 不同 Name / 不同 TAlias | 25 / 19 | 10 / 10 |
| 共享 alias | #113932 `parRange`（Range slot1 / Accuracy slot2）；#113931 `parAmmoType`（String，3 函数） | **#77 `inGameDurationXP`**（#60 / #67 的 Params[0]） |
| ID 簇 | 59–146（12）、113893–114024（17） | 56–71（9）、137–138（2） |
| Variability | 29/29 原始值 29（System） | 11/11 原始值 29（System）；全族 55 个相同 |
| T-34 闭包 | 0 | 0 |
| 特殊名字冲突 | #114009：SDN=`parOptics` / Name=`parStabilizer`（唯一，7 个 2Param） | **无** |

**差异要点**：U32 是 Float 的兄弟但更窄——只喂 XP 与战略自动结算两个非 UI 计算器，没有一个对象进 #113877 UI 资源；命名重复更少（只有 `InGameDurationXP` 一个重名）；没有直连 2Param 操作数，也没有 SDN 冲突；全部 11 个槽的 Name 与 alias 名都只差大小写（Float 有 8 个完全同名）。共同点：都无 Value/无出引用、都是 EffectiveParams 实参、都 T-34 静态不可达、Variability 全同。

---

## 5. T-34-85M 与共享

- `Unit_T34_85M` = `TUniteAuSolDescriptor` **#19914**；全对象图 BFS 闭包 **295 个对象**。
- 闭包里 **TGetFromContext_U32 = 0**，`TGetFromContext_*` 全族 = 0，`TAlias` = 0；三个宿主 #50 / #113 / #113877 全都不在闭包。
- `data/editor/project.json`（/unit 的数据）里 `TGetFromContext* / TFunctionCall / TFunctionDeclaration / TIntrinsicCall_* / TAlias` 计数全 0；`core/assemble_model.py` 的 op 词汇没有表达式类 → **/unit 当前完全看不到本类**。
- 所以：**T-34 与 TGetFromContext_U32 在 NDF 数据图上没有关系**。想通过改本类来改 T-34 的数值/显示，静态上没有路径。
- 但两个宿主是 top-level 单例（0 入边、各自类唯一）：引擎很可能按类查找；若 T-34 参与对局 XP 结算 / 战略自动结算，运行时仍可能被间接用到——只是 NDF 图里没有边。“按类单例”的调用关系无法从数据里证明（`ctxu32_t09`）。

---

## 6. 怎么用 / 怎么改

**入口现状**：不是模块，不能 add_unit_module；`/unit`（`data/editor/project.json`）里相关类 0 个；`core/assemble_model.py` 无表达式 op；`core/ndf_edit.py` 的 `NdfEditor.set_scalar` 只能改标量。要动只能通用 NDF 编辑/脚本，且在测试副本上验证（改 NDF 要重启加载）。本档案的 tests 全是规格，`not_run`。

### 6.1 找槽（先定位，别乱改）

1. **XP（#50）**：5 个 `*Evaluable` 字段 → call #51–55 → 函数 #57/#60/#62/#67/#73。
   - U32 槽：**#51[0]=#56**；**#52[0]=#58**；**#53[0]=#61**；**#54[0]=#63、[2]=#65**；**#55[0..3]=#68/#69/#70/#71**。
   - 同 call 其它槽：#52[1] Float #59；#54[1] Float #64、[3] Bool #66；#55[4] Float #72。
2. **战略自动结算（#113）**：7 个 `*Evaluable` 字段 → call #114–120 → 函数 #124/128/132/136/139/145/147。
   - U32 只在 **#118.SupportBonusEvaluable**：call #118[0]=#137、[1]=#138 → #139 `SupportBonusEvaluator`（Code #164）。
   - 其它 4 个 float getter 在 #117（3 个死参）/ #119（5 个）/ #120（1 个），与 U32 无关。

### 6.2 怎么改（按影响面从小到大）

1. **只调分档/阈值/常数 → 别动 getter**。改函数 `TFunctionDeclaration.Code` 里的 `TConstantFloat` / `TConstantInteger`（如 #57 的 35.0、#62 的 10.0/2、#67 的 1000.0/100、#73 的倍率在 Float #72 槽）。这些常量可能被多父共享（#160/#194 之类），先数父、要隔离就克隆常量并重指父节点。
2. **换读哪个上下文键**：改 getter 的 `Name`；最安全是先**克隆 getter**（11/11 单父、无出引用，克隆安全），再只重指目标 `TFunctionCall.EffectiveParams[i]`（i 不能错）。EffectiveParams 的 element 是对象引用列表的一个位置；只改这一条受影响。
   - 如果只想改某一函数而不影响另一处同名 getter（#58 vs #63），只改其中一个对象或其父槽。—— 按名是否有共享缓存未知（`ctxu32_t05`）。
   - 不可只改 TAlias 名字就以为改绑 getter；绑定规则未知（§10）。
3. **想硬编码数值**：把 getter 槽**换成 `TConstantInteger`**（本库没有 TConstantU32；unsigned 槽用 signed 常量是否被接受未测）。若加载失败/计算异常，就仍需保留 unsigned getter（`ctxu32_t08`）。
4. **增/删形参**：保持 `TFunctionDeclaration.Params` 与 `TFunctionCall.EffectiveParams` **同长度、同位置、同类型**。新 unsigned 形参：同位置加 `TAlias`（ExpectedType=unsigned）+ 同位置加 `TGetFromContext_U32`（Name 对齐、PascalCase 原样）；函数体再引用新 alias。不要重排（原版 11/11 且全类 45/45 对齐）。
5. **换整个函数/公式**：`Function` 改到另一 `TFunctionDeclaration` 要核对参数个数/类型（#54 是 4 参：U32/Float/U32/Bool；#55 是 5 参；#118 是 2 参全 U32）。
6. **顺序建议**：先备好新 getter/常量 → 改父指针/EffectiveParams → 最后改宿主字段 → 保存 → 重启验证。克隆父链时注意共享（#77 alias、2Param 节点、常量）。

### 6.3 不能做的事

- 不能直接改 getter 的“值”（没有 Value）；值来自上下文。
- 不能在 `/unit` 里看到它；不要试图 add_unit_module。
- 不要改 `Variability`、不要乱改 Name 的大小写/拼写（除非测试）。
- 不要给 U32 getter 加 `_ShortDatabaseName`（类未声明，严格 schema）。
- 不要重排 EffectiveParams / Params（即使若干槽都是 U32）。
- 不要把 InGameDuration 与 InGameDurationXP、InWinstreak 与 InWinStreakMultiplier 混为同一个键。
- 不要直接改原 `everything.ndfbin`；在测试副本上做。

---

## 7. 坑（TL;DR）

1. **schema 自动释义全不适用**：Name=上下文键（非显示名）；Variability=TVariability 标签（不是“变化幅度”数值）；samples 14/16/19 是 STRG 下标，不是数字。
2. **只有 2 个属性**（Name/Variability）；11/11 都是 `[Name, Variability]`，无 `_ShortDatabaseName`、无 Value、无 ClassNameForDebug。不要比照 Float/I32 补 SDN。
3. **11/11 名字仅大小写不同**：getter PascalCase ↔ alias lowerCamel；0 个完全同名。不要“统一大小写”，原版拼写（`InWinstreak` 无大写 S）照抄。
4. **`InGameDurationXP` 有两个独立 getter**：#58（#52）与 #63（#54）；同名但不同对象、各入度 1、都槽位 0 配同一 TAlias #77。改一个静态上只影响一个 call；别以为同名同 id；是否有按名共享未知。
5. **TAlias #77 跨 #60/#67 共享**（入度 4：2 个 Params + 2 个 2Param #76/#108）；改 #77 或改函数体会同时影响两个函数。改 getter 的 Name 不改 #77；绑定规则未知。
6. **没有 2Param/3Param 直接入边**：它们读的是 TAlias（#111/#76/#108/#101/#97/#104/#110/#105/#99/#179/#192）；改 getter 的 Name 只改传入 alias 的 unsigned 值。若 alias 未被函数体使用，改了也不变结果。
7. **没有 Value**：不能把 InGameDuration 直接改 35；要改数值得改上下文来源（NDF 未定义）或 Code 常量/公式，或试换 TConstantInteger（未测）。
8. **宿主是全局单例**（top-level、0 入边、各自类唯一）：就地改动影响所有 XP 结算 / 战略自动结算，不是 T-34 私有；要隔离需整链克隆（当前 /unit 无表达式 op）。
9. **T-34 静态不可达**（295 闭包 0 个本类）；但宿主是全局单例，不能据此断言运行时 T-34 界面/结算绝不用它。
10. **TFunctionCall._ShortDatabaseName 不是函数名**：6 个调用也是 `BinopCall_"[]"`（STRG 13）；真名在 Function→TFunctionDeclaration._ShortDatabaseName（`GameDurationXPEvaluator` …）。
11. **ExpectedType='unsigned'**：别与 TGetFromContext_I32（int）或 Float（float）混用；原版 11/11 类型对齐。
12. **键义易混**：InGameDuration（#56，时长）vs InGameDurationXP（#58/#63，时长XP基数）；InWinstreak（#61，连胜计数）vs Float 的 InWinStreakMultiplier（#64，连胜倍率）；InPercent（#65）只在 BonusEvaluator 的百分比分支。
13. **公式有封顶/分支**：GameDuration 的式子 >100 钳 100（等价 35 分钟封顶）；Winstreak 的 /10+1 在 >2 时钳 2；Bonus 按 bool 选 inPercent 或 100−inPercent；SupportBonus 只给 1.0/−1.0/0 三值。换键/改值的结果不一定线性。
14. **Variability 不要动**：全族 55 个都只有原始值 29；删/改是否仍加载、是否影响缓存未知。
15. **未测项**：未知键行为、名称大小写敏感度、EffectiveParams 按槽位还是按 Name 绑定、TConstantInteger 是否可替换 getter —— 本档 tests 全 `not_run`。

---

## 8. 证据与来源

**数据（2026-12-21 只读重解析）**

- `data/reports/schema_reference.json` → `TGetFromContext_U32`：objects=11；2 个属性 Name（TableString, used 11/11, fill 1.0, samples `["14","16","19"]`）、Variability（TransTableReference, 11/11, fill 1.0, samples `["TRAN System"]`）。解析：`n.strings[14/16/19]` = `InGameDuration` / `InGameDurationXP` / `InWinstreak`；`n.trans[29]` = `System`。
- `data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 30,258 top-level）：class_id=17；prop_id 129 (Name) / 130 (Variability)；11 个实例 id = **56,58,61,63,65,68,69,70,71,137,138**；11/11 恰为 `[Name, Variability]`；0 个 top-level；0 条出边。
- 值：Name 10 个不同（`InGameDurationXP` ×2），STRG 下标 14/16/19/22/25/26/27/28/67/68；这 10 个下标在全库**只被本类 11 个 Name 属性使用**（不存在其它对象引用这些字符串）→ 上下文键的定义不在 NDF 数据里。
- Variability：11/11 原始值 29；同族 5 类 55 个全为 29（Float 29、U32 11、I32 11、String 3、Bool 1）。
- 入边 11 条：TFunctionCall.EffectiveParams；call #51[0]=#56；#52[0]=#58；#53[0]=#61；#54[0]=#63、[2]=#65；#55[0]=#68、[1]=#69、[2]=#70、[3]=#71；#118[0]=#137、[1]=#138。6 call / 6 函数；槽位 `[0]`×6、`[1]`×2、`[2]`×2、`[3]`×1；11/11 getter 入度=1。
- 槽位对齐（独立复核）：11/11 `Params[i]` 是 TAlias 且 ExpectedType=`unsigned`；11/11 lower() 同名，0 完全同、11 仅大小写；10 个 TAlias（#75/#77/#80/#83/#86/#87/#88/#89/#165/#166）；#77 被 #60/#67 共享；#58/#63 是不同对象。
- 间接表达式：14 条 alias→2Param 边 / 11 个不同节点（#111,#76,#108,#101,#97,#104,#110,#105,#99,#179,#192）；0 条 3Param 直连；没有任何 TAlias/2Param/3Param 直接指向本类对象。
- 闭包（BFS）：#50=63（U32 9）、#113=94（U32 2）、#113877=374（U32 0、Float 17、I32 2、String 3）；三个宿主均各自类唯一、top-level、0 入边；9+2=11 无跨宿主共享。
- T-34 #19914 闭包 295 对象：U32 0、Float 0、I32 0、String 0、Bool 0、TAlias 0；三个宿主不在闭包。
- `archive/builds/pre-restore/everything_live.ndfbin`：同样 11 个 id、同样 Name/Variability/属性顺序 → 版本间稳定。
- `data/editor/project.json`：相关类/字符串计数全 0。`core/assemble_model.py` 的 op：clone_unit / clone_module / add_ref / add_unit_module / set_prop / remove_ref / remove_unit_module / check（`check`）；无表达式 op。`core/ndf_edit.py` 的 `NdfEditor.set_scalar`（:56）可改标量。
- `data/reports/ndf_dictionary.json`：TGetFromContext_U32 n=11，p=[Name TableString 100, Variability TransTableReference 100]；`data/schema/unit_schema/class_schema_all.json`：objects 11、property_count 2（各 11）。与本次一致（dictionary 的 meaning 是 auto 释义，见 §7）。

**RTTI（archive/shelved/reverse_engineering/re_rtti.txt）**

- :15206 `TGetFromContext@Evaluable@Eugen`；:15241 `TGetFromContextWithExpectedType@M@`（float）；:15245 `@H@`（int）；**:15246 `@I@`（unsigned）**；:15251 `@_N@`（bool）；:15273/:15274 `TTypedEvaluableGetFromContext@I$00/$0A`；:666 `TVariability@Evaluable@Eugen`；:15189–15192 / :15297 `PBVTVariability` traits；:14107–14111 TAlias/TFunctionDeclaration/TFunctionCall/TIntrinsicCall_1Param/TIntrinsicCall_2Param。

**交叉一致性**

- TFunctionCall 深档：45/45 槽位对齐表，unsigned 11 槽（10 个 TAlias），getter 类 TGetFromContext_U32；#51–#55/#118 的 U32 槽与本表相同。
- TAlias 深档：#165/#166 入边（Params + #179/#192）、#77 共享、#75/#80/#83/#86/#87/#88/#89 入边。
- TFunctionDeclaration 深档 §6：给出 #57/#60/#62/#67/#73/#139 六条公式；#136 的 TypeValue 是死参数（与 U32 无关，别混）。
- TIntrinsicCall_2Param 深档：其 errata 说明 `Intrinsic` 数值是枚举内码而不是 TRAN 下标 → 本档只对 Variability 说“原始值 29；按 TRAN 表读作 System”，不宣称引擎语义。
- TIntrinsicCall_3Param 深档：#164 SupportBonus 的 IF 结构（#179/#192 两个 2Param 作条件）；#113 闭包 9 个 Float 的直连字段不经过 U32。
- TGetFromContext_Float 深档：29 实例 / 3 属性（含 SDN 9）/ 三宿主 / 64 入边 / 20 EffectiveParams + 9 直连 / #114009 冲突（本类不适用）。

**社区 / 文档查过什么（均无相关）**

- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`：grep `GetFromContext` / `Context` → 0 命中。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（含 `effects.md`）：grep `GetFromContext` / `Evaluable` / `parNumber` / `Context` / `unsigned` → 0 命中。
- `archive/research/rd_mod-src/development/docs/*.md`：全量 grep → 0 命中。
- `archive/research` 下 `*.md/*.json/*.wsd/*.py/*.txt` 全量 grep `TGetFromContext` / `GetFromContext` / `InGameDuration` / `InWinstreak` / `SupportPawnNumber` / `InPercent` → 0 命中。
- `web_search`（"TGetFromContext_U32"、"TGetFromContext" "Evaluable" Eugen、"TModernWarfarePlayerXPCalculatorDescriptor" "InGameDurationXP"、"FirstBattalionSupportPawnNumber" OR "SecondBattalionSupportPawnNumber"、Wargame Red Dragon "InWinstreak" "InPercent" XP Evaluable）→ 无相关公开命中（仅无关结果）。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4：TableString=STRG 下标、TransTableReference、严格 schema、稀疏实例、弱类型 ObjectReference。
- `docs/UNIT_SCHEMA.md`:396–397（U32 11/2；I32 11/3）、:357、:463、:500（兄弟类）、:499 / :501（两个宿主类）。
- 全部来源清单见 JSON `sources`。

---

## 9. 实验规格（全部 not_run）

| id | 怎么做（测试副本） | 看什么 / 判读 |
|---|---|---|
| `ctxu32_t01_name_is_context_key` | 克隆 #56（InGameDuration，call #51[0]），Name 改另一个现有键（如 InPercent / InWinstreak），只把 #51.EffectiveParams[0] 重指克隆体；跑一场对局/结算看 GameDurationXPEvaluable。 | 输出变成被换键的公式形态 → Name 是按名查上下文的键；不变/报错 → 另有绑定或键不在该上下文。 |
| `ctxu32_t02_missing_key_behaviour` | 克隆 #56，Name 改不存在键（InNoSuchKey），重指 #51[0]；跑一场能产生 XP 的结算。 | 看 GameDurationXPEvaluable 是 0 / 异常 / 回退满值 / 不加载 → 未知键默认行为。 |
| `ctxu32_t03_name_case_sensitivity` | 克隆 #56，Name 改与 alias 完全同的小写 `ingameduration`，重指 #51[0]；也可试全大写。 | 仍生效 → 大小写不敏感（或按 alias 名绑定）；归零/报错 → 大小写敏感。 |
| `ctxu32_t04_effective_params_slot_or_name` | 克隆 call #54（BonusEvaluable，4 参；如需要连 #50 父字段克隆），只交换克隆的 EffectiveParams[0]（#63 InGameDurationXP）与 [2]（#65 InPercent），不动 #67.Params、不改 Name；选两数值差大的状态看 BonusEvaluator 输出。 | 输出把两数角色互换 → 按槽位绑定（禁止重排）；仍按名字对应 → 按 Name 解析。 |
| `ctxu32_t05_duplicate_getter_independence` | 克隆 #58（InGameDurationXP，call #52[0]），改 Name=InPercent；只重指 #52[0]（#50.VictoryLevelXPEvaluable 走克隆 call）；看 #52 结果与 #54 BonusEvaluator（仍用 #63）。 | #52 变、#54 不变 → 同名 getter 是独立对象、按对象绑槽；两处都变 → 按名共享缓存。 |
| `ctxu32_t06_support_bonus_compare` | 克隆 #137/#138 或只改克隆 Name；在克隆的 #113 上交换 call #118.EffectiveParams[0]/[1]（不换 TAlias），或互换两者 Name；触发战略自动结算（双方支援 pawn 数不等），看 SupportBonus 的 +1/−1 方向。 | 翻转 → 槽位/Name 决定比较双方；顺带确认 +/− 方向的上下文含义。 |
| `ctxu32_t07_variability_effect` | 克隆 #56：A 删 Variability；B 把原始值改成 28='Fx'；只重指 #51[0]（或克隆宿主链）。 | 都无影响 → 仅元数据；加载/求值报错 → 被校验的标签。 |
| `ctxu32_t08_constant_replacement` | 把 #51.EffectiveParams[0] 换成 TConstantInteger（Value=35，使 GameDuration 顶到 100）；看是否加载/求值。 | 生效且变 100 → 槽可硬编码；加载失败/异常 → 需要 unsigned getter/类型校验。 |
| `ctxu32_t09_host_to_t34_runtime` | 保持数据不变做运行时观测：在 T-34-85M 参与的对局/战略自动结算中，看 #50 的 GameDurationXPEvaluable / #55 TotalXPEvaluable、#113 的 SupportBonusEvaluable 是否被求值（可用改宿主为易辨认值的测试副本看 T-34 那场是否变）。 | 静态闭包 0 条边；此实验确认全局单例是否在 T-34 实际模式中被引擎调用（静态不可判定）。 |

---

## 10. 未决问题

1. **绑定依据**：求值时按 getter.Name、TAlias._ShortDatabaseName，还是槽位/位置？11/11 原版 Name 与 alias 名只差大小写，静态不可分辨；大小写敏感度也未测（t01–t04）。
2. **上下文值从哪来/谁填**：10 个键的字符串全库只出现在这 11 个 Name 属性；NDF 没有数据源定义。XP 的时长/连胜/奖励分、支援 pawn 数应由引擎/调用方提供，但数据通路、场景、取整规则未知。
3. **量纲/范围**：InGameDuration 是否分钟（35.0 封顶暗示 35 分钟）、InWinstreak 是否胜场数（/10+1 封顶 2 暗示 10 连胜）、InPercent 0–100、四项 XP 单位、SupportPawnNumber 的计数口径；全部只由公式反推。
4. **未知键行为**：0 / 异常 / 回退？大小写敏感？能否用 TConstantInteger 等别的 Evaluable 叶子替换 EffectiveParams 槽？均未测（t02/t08）。
5. **Variability 原始值 29 的语义**（TVariability 的哪一项、是否用于校验/缓存）；RTTI 有 `TVariability@Evaluable@Eugen`，但没有与 System 同组的明确证据；改变/删除后果未知（t07）。
6. **为什么本类没有 _ShortDatabaseName**（Float 9/29、I32 1/11 有）？是 NDF schema 的批次差异/旧式，还是 U32 从不需要第二键？引擎对无 SDN 的类是否只读 Name？
7. **同名双 getter #58/#63**（都配 #77）为何不共享对象？改一个 Name 是否影响另一个按名取值？是否有按 Name 的全局上下文缓存（t05）？
8. **TAlias #77 跨 #60/#67**：改 #77 的名字/绑定是否同时影响两个函数？原版没有按名改绑的样本。
9. **两个 top-level 宿主在何时/何种模式被取用**？NDF 没有入边/调用者；T-34 的静态闭包 0 个本类，运行时 XP/自动结算是否走这些单例未证（t09）。
10. **U32 vs I32**：仅差有/无符号；原版有没有把 signed getter/alias 与 U32 混用？本次只核本类槽位（45/45 对齐表称 0 错配），运行时类型规则未知。
11. **其它 .ndfbin / 版本**：除 everything.ndfbin 与 pre-restore 副本外是否有更多或不同实例？本次只查两份（一致）。
12. **空常量 `<none>`**（SupportBonus else 分支的 #194 空 TConstantFloat）是否真为 0？只按同族深档推测，未实测。
13. **PascalCase vs lowerCamel 的哪一侧参与运行时查找**（全库一致，Float 亦如此）；是否先按 Name 找再落到 alias？尚无运行时证据。

---

## 附录 A · 六个函数的公式（U32 的去向）

> 由 `TFunctionDeclaration.Code` AST 重读；符号约定同 TFunctionDeclaration 深档（`IF(c){a}ELSE{b}`；`<none>` = 空常量，推测 0，未实测）。`* / + - < >` 是 2Param 短名；`IF` 是 3Param。

```text
#57 GameDurationXPEvaluator  (call #51, Code #74)    U32 #56 → alias #75 inGameDuration
    IF((((1 - ((35.0 - inGameDuration) / 35.0)) * 100) > 100)){100}
    ELSE{((1 - ((35.0 - inGameDuration) / 35.0)) * 100)}

#60 VictoryLevelXPEvaluator  (call #52, Code #76)     U32 #58 → alias #77 inGameDurationXP
    (inGameDurationXP * inVictoryLevelMultiplier)

#62 WinstreakMultiplierEvaluator  (call #53, Code #79)  U32 #61 → alias #80 inWinstreak
    IF((((inWinstreak / 10.0) + 1) > 2)){2}
    ELSE{((inWinstreak / 10.0) + 1)}

#67 BonusEvaluator  (call #54, Code #81)              U32 #63 → #77 inGameDurationXP；U32 #65 → #83 inPercent
    IF(inTheMoreTheBest){
      (((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * inPercent)
    } ELSE {
      (((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * (100 - inPercent))
    }

#73 TotalXPEvaluator  (call #55, Code #85)            U32 #68/#69/#70/#71 → #86/#87/#88/#89
    ((((inVictoryLevelXP + inKillsBonusXP) + inCommandPointsBonusXP) + inCasualtiesBonusXP)
      * inTotalXpMultiplier)

#139 SupportBonusEvaluator  (call #118, Code #164)     U32 #137/#138 → #165/#166 first/secondBattalionSupportPawnNumber
    IF(firstBattalionSupportPawnNumber > secondBattalionSupportPawnNumber){1.0}
    ELSE{IF(firstBattalionSupportPawnNumber < secondBattalionSupportPawnNumber){-1.0}
         ELSE{<none>}}
```

6 个函数涉及的 **11 个 U32 getter** 全部列在 §3；U32 值经 10 个 TAlias 进入 11 个 2Param 节点（§4.3）。#136 `TypeValueEvaluator`（Code=空 #160）的 3 个 float 死参数与 U32 无关。

---

## 附录 B · 11 个实例的紧凑清单

```text
56  InGameDuration                         → #50.GameDurationXPEvaluable    [51,0] → #57 GameDurationXPEvaluator (74)   alias #75 inGameDuration:unsigned
58  InGameDurationXP                       → #50.VictoryLevelXPEvaluable    [52,0] → #60 VictoryLevelXPEvaluator (76)  alias #77 inGameDurationXP:unsigned
61  InWinstreak                            → #50.WinstreakMultiplierEvaluable [53,0] → #62 WinstreakMultiplierEvaluator (79) alias #80 inWinstreak:unsigned
63  InGameDurationXP                       → #50.BonusEvaluable             [54,0] → #67 BonusEvaluator (81)           alias #77 inGameDurationXP:unsigned
65  InPercent                              → #50.BonusEvaluable             [54,2] → #67 BonusEvaluator (81)           alias #83 inPercent:unsigned
68  InVictoryLevelXP                       → #50.TotalXPEvaluable           [55,0] → #73 TotalXPEvaluator (85)         alias #86 inVictoryLevelXP:unsigned
69  InKillsBonusXP                          → #50.TotalXPEvaluable           [55,1] → #73 TotalXPEvaluator (85)         alias #87 inKillsBonusXP:unsigned
70  InCommandPointsBonusXP                  → #50.TotalXPEvaluable           [55,2] → #73 TotalXPEvaluator (85)         alias #88 inCommandPointsBonusXP:unsigned
71  InCasualtiesBonusXP                     → #50.TotalXPEvaluable           [55,3] → #73 TotalXPEvaluator (85)         alias #89 inCasualtiesBonusXP:unsigned
137 FirstBattalionSupportPawnNumber         → #113.SupportBonusEvaluable      [118,0] → #139 SupportBonusEvaluator (164) alias #165 firstBattalionSupportPawnNumber:unsigned
138 SecondBattalionSupportPawnNumber        → #113.SupportBonusEvaluable      [118,1] → #139 SupportBonusEvaluator (164) alias #166 secondBattalionSupportPawnNumber:unsigned
```

（同一行的属性都是 `[Name, Variability]`，Variability 原始值 29；所有 Name 与 alias 名忽略大小写相同、仅大小写不同。）
