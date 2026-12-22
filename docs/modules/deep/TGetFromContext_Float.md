# TGetFromContext_Float · 从上下文获取·浮点（深度档案）

> 类名 `TGetFromContext_Float` · class_id **19** · **29 个实例** · 3 个声明属性（Name / Variability / _ShortDatabaseName）
> 状态 **needs_test**（数据/引用图确定；运行时读 Name 还是 _ShortDatabaseName 等未测）· 作者 `deep-getfromcontext` · 2026-12-21
> 对应 JSON：[data/modules/deep/TGetFromContext_Float.json](../../../data/modules/deep/TGetFromContext_Float.json)

**一句话**：它不是单位模块，而是 `Eugen::Evaluable` 的**浮点「从求值上下文取值」叶子**——没有 Value、没有出引用；29 个对象全在三个 top-level 单例求值器宿主里：20 个作 `TFunctionCall.EffectiveParams` 的 float 实参（与 TAlias 形参按位对齐），9 个作 `TIntrinsicCall_2Param` 比较的操作数（读 `parSize…parLogisticCapacity` 9 个上下文键，44 条边）。

**目录**

- [0. 一句话 / 结论摘要](#0-一句话--结论摘要)
- [1. 它做什么：Evaluable 的上下文取值叶子](#1-它做什么evaluable-的上下文取值叶子)
- [2. 声明属性（全部 3 个）](#2-声明属性全部-3-个)
- [3. 29 个实例全表](#3-29-个实例全表)
- [4. 引用关系](#4-引用关系)
- [5. T-34-85M 与共享](#5-t-34-85m-与共享)
- [6. 怎么用 / 怎么改](#6-怎么用--怎么改)
- [7. 坑（TL;DR）](#7-坑tldr)
- [8. 证据与来源](#8-证据与来源)
- [9. 实验规格（全部 not_run）](#9-实验规格全部-not_run)
- [10. 未决问题](#10-未决问题)
- [附录 A · 8 个 UI 字段的公式（9 个直连 getter 的去向）](#附录-a--8-个-ui-字段的公式9-个直连-getter-的去向)
- [附录 B · 29 个实例的紧凑清单](#附录-b--29-个实例的紧凑清单)

---

## 0. 一句话 / 结论摘要

| 问题 | 结论 | 证据强度 |
|---|---|---|
| 它是什么 | `Eugen::Evaluable` 的浮点上下文 getter 叶子（泛型 `TGetFromContextWithExpectedType<float>` 的 NDF 类） | RTTI + 槽位 + 命名；高可信 |
| 有多少 | 29 个；Name 25 个不同、SDN 9 个不同 | 全库只读解析，确定 |
| 在哪 | 三个 top-level 单例：XP 计算器 #50（3）、战略自动结算 #113（9）、现代战争 UI 资源 #113877（17） | 闭包 BFS，确定 |
| 怎么被用 | 20 个 = `TFunctionCall.EffectiveParams`（10 个 call / 10 个函数）；9 个 = `TIntrinsicCall_2Param` 的 Param0/1（44 个结点，8 个 UI 字段） | 入边全量枚举，确定 |
| 出引用 | 0（3 个属性全是标量） | 确定 |
| 共享 | 无跨宿主共享；20 个实参单父；9 个直连 getter 被同一字段的 1–7 个比较共用 | 确定 |
| T-34 | #19914 的 295 对象闭包里 **0** 个本类（也没有任何 TAlias） | BFS，确定 |
| 运行时按哪个名字找值 | **Name 还是 _ShortDatabaseName？未测**；唯一冲突 #114009 | 待测 gfcf_t01 |
| 上下文值从哪来 | NDF 里没有；宿主无入边，应有引擎/调用方填 | 未决 |

---

## 1. 它做什么：Evaluable 的上下文取值叶子

### 1.1 RTTI：它就是 `TGetFromContextWithExpectedType<float>`

`archive/shelved/reverse_engineering/re_rtti.txt`：

| 行 | 符号 | 说明 |
|---|---|---|
| 15206 | `TGetFromContext@Evaluable@Eugen` | 基类（上下文 getter） |
| 15241 | `TGetFromContextWithExpectedType@M@Evaluable@Eugen` | **M = float**（MSVC 名字修饰）；NDF 类 `TGetFromContext_Float` 对应这个特化 |
| 15245 / 15246 / 15251 | 同模板的 `@H@`(int) / `@I@`(unsigned) / `@_N@`(bool) | 兄弟 NDF 类 `_I32` / `_U32` / `_Bool`（另有 String 两版） |
| 15283 / 15284 | `TTypedEvaluableGetFromContext@M$00/$0A` | 带缓存的 typed getter（两个特化） |
| 666 | `TVariability@Evaluable@Eugen` | Variability 属性的类型；属性 traits 在 15189–15192、15297（`PBVTVariability`） |
| 14107–14111 | `TAlias` / `TFunctionDeclaration` / `TFunctionCall` / `TIntrinsicCall_1Param` / `TIntrinsicCall_2Param@Evaluable@Eugen` | 同属 Evaluable 表达式的邻居 |

**解释（高可信，未反编译）**：求值表达式走到这个叶子时，用它的**名字**到当前 Evaluable 求值上下文里查一个 float 并返回。它自己没有 `Value`、没有默认值、没有子节点；不是常量，也不是模块。

### 1.2 三种被使用的方式

```text
方式 A：作为函数调用的实参（20 个）
  TFunctionCall #52.EffectiveParams[1] ──按槽位 i──▶ TFunctionDeclaration #60.Params[1]
          │                                                 （TAlias "inVictoryLevelMultiplier": float）
          └─ TGetFromContext_Float #59  Name="InVictoryLevelMultiplier"
             求值：从上下文取 InVictoryLevelMultiplier → 传给函数体里 alias #78

方式 B：直接当比较操作数（9 个 getter → 44 个 TIntrinsicCall_2Param）
  #113877.SizeTokenEvaluable #113882
    └─ TIntrinsicCall_3Param(BinopCall_"[]")
         ├─ Param0 = 2Param(>=): Param0=#113942 parSize, Param1=0.1 …
         └─ 同一 #113942 还被该字段的另外 6 个比较引用（共 7 个父）
```

### 1.3 三个宿主是什么

| # | 宿主类（唯一实例） | 角色 | 闭包对象 / 其中本类 | 本类 getter |
|---|---|---|---:|---|
| 50 | `TModernWarfarePlayerXPCalculatorDescriptor` | 战后 XP 计算的公式（VictoryLevel/Bonus/TotalXP 等） | 63 / 3 | #59, #64, #72 |
| 113 | `TStrategicMapAutoResolveCalculatorDescriptor` | 战略地图自动结算（Moral/Cohesion/DeckValue/TypeValue/Partial/Total） | 94 / 9 | #133–135, #140–144, #146 |
| 113877 | `TModernWarfareUnitDescriptorResource` | 现代战争 UI 的单位信息 token/色阶求值资源（HUD，见 `rd_mod tools/audit/build.py:69` 的“HUD lookup expression trees”注释） | 374 / 17 | 8 个实参 + 9 个直连 |

三个宿主都是**各自类的唯一实例、top-level（0 入边）**：NDF 里没有任何对象指向它们，引擎应按类取这个单例来用。所以图上看不到从单位到它们的边（T-34 的闭包里也没有），但运行时它们可能是全局的 UI/结算规则。

### 1.4 它不是什么

- 不是模块，不在 `Modules` 里；`/unit`、`data/editor/project.json` 中 **0** 个相关类/宿主（见 §8），`core/assemble_model.py` 也没有表达式构造 op。
- 不是常量：没有 `Value` 属性；**不能**把 getter 的数值直接改。
- 不是 `TPinnableValue`（后者有 `InitialValue`、在 LocalVariables/NamedParams 里）；也不是 `TAlias`（后者是函数形参声明，只有 2 个属性）。
- 没有任何出引用：3 个属性分别为 TableString / TransTableReference / TableString。

---

## 2. 声明属性（全部 3 个）

| 属性 | prop_id | 类型 | 填充 | 值分布 | 一句话 |
|---|---:|---|---|---|---|
| `Name` | 134 | TableString | **29/29**（fill 1.0） | 25 个不同字符串 | **上下文键**（读哪个参数），不是显示名 |
| `Variability` | 135 | TransTableReference | **29/29**（fill 1.0） | 29/29 = TRAN[29] `System` | TVariability 标签，语义未证 |
| `_ShortDatabaseName` | 1579 | TableString | **9/29**（fill 0.31） | 9 个不同（8 个 = Name，1 个冲突） | 直连表达式 getter 的第二个键；#114009=parOptics |

属性顺序：20 个老式 `[Name, Variability]`；9 个新式 `[_ShortDatabaseName, Name, Variability]`。没有 ClassNameForDebug，没有其它属性。

> ⚠ `schema_reference.json` 的自动释义三条都不能照字面：`Name`=「名称（直译）」、`Variability`=「变化幅度」、
> `_ShortDatabaseName`=「内部短名（Descriptor_ 前缀）」。本类真实值是上下文键 / TVariability 标签 / 第二个上下文键，
> 没有 Descriptor_ 前缀。schema 的 samples 是 STRG/TRAN **下标**（Name 17/21/29 → InVictoryLevelMultiplier /
> InWinStreakMultiplier / InTotalXPMultiplier；SDN 29559/29560/29561 → parSize / parECM /
> parPourcentageTirDirectEnMouvement；Variability 的 "TRAN System" → n.trans[29]）。

### 2.1 `Name`（上下文键）

- **含义**：求值时上下文里要取哪个 float 的名字。
  - 20 个 EffectiveParams getter：与对应 `TAlias._ShortDatabaseName` 忽略大小写 **20/20** 相同。其中 **8 个完全相同**（全是 UI 的 8 个 `par*`），**12 个仅大小写不同**（XP/战略的 PascalCase 对形参 lowerCamel：`InVictoryLevelMultiplier` ↔ `inVictoryLevelMultiplier`、`InTotalXPMultiplier` ↔ `inTotalXpMultiplier`）。
  - 9 个直连 getter：是 UI 统计键（`parSize`、`parECM`、`parSealth`、`parSpeed`、`parStabilizer`、`parOptics`、`parAutonomy`、`parLogisticCapacity`、`parPourcentageTirDirectEnMouvement`）。
- **25 个不同值**（出现 >1 的 4 个）：
  - `parRange`×2：#113893（RangeIndexColorEvaluable[1]）、#113897（AccuracyEvaluable[2]）
  - `parSpeed`×2：#113911（SpeedEvaluator[0]）、#114001（SpeedIndexColorEvaluable）
  - `parAutonomy`×2：#113925（FuelCapacityIndexColorEvaluable[0]）、#114017（AutonomyIndexColorEvaluable）
  - `parStabilizer`×2：#114006（StabilizerTokenEvaluable 直连）、#114009（OpticsTokenEvaluable 的 **Name**；其 SDN=parOptics）
  - 其余 21 个各 1 次：XP 3 个 `In*`；战略 6 个 `*Evaluation` + 3 个 `*TypeValue`；UI 的 `parHitProbability`、`parDispersionAngle`、`parSpeedFakeFactor`、`parFuelCapacity`、`parSize`、`parECM`、`parPourcentageTirDirectEnMouvement`、`parSealth`、`parLogisticCapacity`。
- **改法**：改它 = 换读哪个上下文键。未知键的后果（0 / 报错 / 回退）未知（gfcf_t05）；有 SDN 的 9 个要两个名字一起改；#114009 是例外，先测。
- **坑**：`parSealth` 原版是 Sealth 不是 Stealth；`TableString` 是 STRG 下标，不是内联文本。

### 2.2 `Variability`（29/29 = `System`）

- **类型**：`TransTableReference`，存的是 TRAN 下标：29 → `n.trans[29] == "System"`。
- **RTTI**：`TVariability@Evaluable@Eugen`（:666）、`TVariabilities` 单例、属性 traits `PBVTVariability@Evaluable@Eugen`（:15189–15192、15297）。所以它是指向一个 TVariability 类别（或该枚举的名字）的标签，不是数值。
- **值**：全库 29/29 = System；**整个 everything.ndfbin 只有 5 个 `TGetFromContext_*` 类带 Variability 属性，共 55 个实例全部是 System**（Float 29 / I32 11 / U32 11 / String 3 / Bool 1）。别处没有这个属性，没有第二种值。
- **语义**：TRAN 邻位 27=Variability, 28=Fx, 29=System, 30=EvaluableIntrinsics, 31=ifte…（同一命名块）；exe 里有 `TVariability` 类及 `Constant / GameMap / GraphicsDevice / Frame / RenderLayer / Pinnable / Spawner / Always / ParticleAlways / IncGraphicsDeviceVariability` 等串（没有 System 同组）。看起来是“可变性/取值来源”分类（System = 系统上下文），但**未验证**（gfcf_t07）。
- **改法**：保留原样，照抄 TRAN 下标 29；不要当作数值“变化幅度”去改。

### 2.3 `_ShortDatabaseName`（只有 9 个直连 getter 有）

- **填充**：9/29；**恰好是 9 个作为 2Param 操作数的 getter**（也即 3Param 闭包里的 9 个 TGetFromContext_Float）。20 个 EffectiveParams getter 完全没有这个属性。
- **9 个值，互不相同**：`parSize` #113942、`parECM` #113946、`parPourcentageTirDirectEnMouvement` #113958、`parSealth` #113965、`parSpeed` #114001、`parStabilizer` #114006、**`parOptics` #114009**、`parAutonomy` #114017、`parLogisticCapacity` #114024。
- **8/9 与 Name 完全相同**；唯一不同：

  | id | Name | _ShortDatabaseName | 被谁引用 |
  |---|---|---|---|
  | **#114009** | `parStabilizer` | **`parOptics`** | OpticsTokenEvaluable #113887 的 7 个比较，全指它 |

- 所以：**按 SDN 有 9 个不同名字；按 Name 只有 8 个（parStabilizer 重复）**。旧 2Param 档案的“8 个名字”就是按 Name 数的。
- **哪个名字算数？未测**。若引擎读 Name，则 OpticsToken 实际用的是 `parStabilizer`（很可能是原版复制粘贴 bug）；若读 SDN，则 `parOptics` 生效。gfcf_t01。
- **改法**：要换直连 getter 的键时，Name 与 SDN 一起改成一致（8/9 原版一致）；不要“好心”把 #114009 改一致再测。
- 不是 Descriptor_ 短名；schema 的通用释义不适用。

---

## 3. 29 个实例全表

ID 两簇：**59–146**（12 个，老式；XP 3 + 战略 9）与 **113893–114024**（17 个，新式；UI 8 个实参 + 9 个直连）。
12 个低 ID 全部只有 Name+Variability；17 个高 ID 里前 8 个（113893–113926）是老式（只有 Name+Variability），后 9 个（113942–114024）才有 `_ShortDatabaseName`。

### 3.1 20 个 EffectiveParams getter（TFunctionCall.EffectiveParams，按槽位配 TAlias）

| id | Name | call | slot | 函数（声明） | 对应 TAlias | 宿主.字段 | Name vs alias |
|---:|---|---:|---:|---|---|---|---|
| 59 | InVictoryLevelMultiplier | 52 | 1 | VictoryLevelXPEvaluator #60 | inVictoryLevelMultiplier #78 | #50.VictoryLevelXPEvaluable | 仅大小写 |
| 64 | InWinStreakMultiplier | 54 | 1 | BonusEvaluator #67 | inWinStreakMultiplier #82 | #50.BonusEvaluable | 仅大小写 |
| 72 | InTotalXPMultiplier | 55 | 4 | TotalXPEvaluator #73 | inTotalXpMultiplier #90 | #50.TotalXPEvaluable | 仅大小写 |
| 133 | FirstBattalionTypeValue | 117 | 0 | TypeValueEvaluator #136 † | firstBattalionTypeValue #161 | #113.TypeValueEvaluable | 仅大小写 |
| 134 | SecondBattalionTypeValue | 117 | 1 | TypeValueEvaluator #136 † | secondBattalionTypeValue #162 | #113.TypeValueEvaluable | 仅大小写 |
| 135 | MaxBattalionTypeValue | 117 | 2 | TypeValueEvaluator #136 † | maxBattalionTypeValue #163 | #113.TypeValueEvaluable | 仅大小写 |
| 140 | MoralEvaluation | 119 | 0 | PartialResultEvaluator #145 | moralEvaluation #168 | #113.PartialResultEvaluable | 仅大小写 |
| 141 | CohesionEvaluation | 119 | 1 | PartialResultEvaluator #145 | cohesionEvaluation #169 | #113.PartialResultEvaluable | 仅大小写 |
| 142 | DeckValueEvaluation | 119 | 2 | PartialResultEvaluator #145 | deckValueEvaluation #170 | #113.PartialResultEvaluable | 仅大小写 |
| 143 | TypeValueEvaluation | 119 | 3 | PartialResultEvaluator #145 | typeValueEvaluation #171 | #113.PartialResultEvaluable | 仅大小写 |
| 144 | SupportBonusEvaluation | 119 | 4 | PartialResultEvaluator #145 | supportBonusEvaluation #172 | #113.PartialResultEvaluable | 仅大小写 |
| 146 | PartialEvaluation | 120 | 0 | TotalEvaluator #147 | partialEvaluation #174 | #113.TotalEvaluable | 仅大小写 |
| 113893 | parRange | 113878 | 1 | RangeIndexColorEvaluator #113894 | parRange #113932 | #113877.RangeIndexColorEvaluable | 完全同 |
| 113896 | parHitProbability | 113879 | 1 | AccuracyEvaluator #113899 | parHitProbability #113934 | #113877.AccuracyEvaluable | 完全同 |
| 113897 | parRange | 113879 | 2 | AccuracyEvaluator #113899 | parRange #113932（复用） | #113877.AccuracyEvaluable | 完全同 |
| 113898 | parDispersionAngle | 113879 | 3 | AccuracyEvaluator #113899 | parDispersionAngle #113935 | #113877.AccuracyEvaluable | 完全同 |
| 113911 | parSpeed | 113884 | 0 | SpeedEvaluator #113913 | parSpeed #113952 | #113877.SpeedEvaluable | 完全同 |
| 113912 | parSpeedFakeFactor | 113884 | 1 | SpeedEvaluator #113913 | parSpeedFakeFactor #113953 | #113877.SpeedEvaluable | 完全同 |
| 113925 | parAutonomy | 113890 | 0 | FuelCapacityIndexColorEvaluator #113927 | parAutonomy #113973 | #113877.FuelCapacityIndexColorEvaluable | 完全同 |
| 113926 | parFuelCapacity | 113890 | 1 | FuelCapacityIndexColorEvaluator #113927 | parFuelCapacity #113974 | #113877.FuelCapacityIndexColorEvaluable | 完全同 |

† **死参数**：TypeValueEvaluator #136 的 `Code = TConstantInteger #160`（0 属性空对象，估计=0）；它的 3 个 float 形参在函数体里 0 次出现 → #133/#134/#135 是死实参，改它们不会改变输出（除非重写 Code）。

**怎么读这些函数体**（TAlias / 2Param 档案已重建）：

- #60 VictoryLevelXPEvaluator：`inGameDurationXP * inVictoryLevelMultiplier`
- #67 BonusEvaluator：`IF(inTheMoreTheBest){((inGameDurationXP*inWinStreakMultiplier)/1000)*inPercent}ELSE{...*(100-inPercent)}`
- #73 TotalXPEvaluator：`((victoryLevelXP+killsBonusXP+commandPointsBonusXP+casualtiesBonusXP) * inTotalXpMultiplier)`
- #145 PartialResultEvaluator：`moralEvaluation + cohesionEvaluation + deckValueEvaluation + typeValueEvaluation + supportBonusEvaluation`
- #147 TotalEvaluator：`clamp(round(partialEvaluation), -5, 5)`（1Param `[]` 疑为 round）
- #113894 RangeIndexColorEvaluator：按 `parAmmoType`（9 种）选 4 个 `parRange` 阈值档；例 ATGM: 6500/7000/7500/8000，Artillery: 30000/80000/100000/120000
- #113899 AccuracyEvaluator：`IF(parAmmoType=='Artillery'){parRange/(parDispersionAngle*100000)}ELSE{parHitProbability*20}`
- #113913 SpeedEvaluator：`(parSpeed/26.0)/parSpeedFakeFactor`
- #113927 FuelCapacityIndexColorEvaluator：`parFuelCapacity/parAutonomy` 的比值 `>=0 & <1→4；<2→3；<3→2；<4→1；else 空 int(0)`

### 3.2 9 个直连表达式 getter（2Param 操作数，全在 #113877）

| id | Name | _ShortDatabaseName | 宿主字段（3Param 根） | 2Param 入边 | 算子（Param0 / Param1） |
|---:|---|---|---|---:|---|
| 113942 | parSize | parSize | SizeTokenEvaluable #113882 | **7** | `>=`×3、`>`×4（Param0 4 / **Param1 3**） |
| 113946 | parECM | parECM | ECMTokenEvaluable #113883 | 5 | `>=`×5 |
| 113958 | parPourcentageTirDirectEnMouvement | 同左 | StabilizerTokenEvaluable #113886 | 1 | `==`×1 |
| 113965 | parSealth | parSealth | SealthTokenEvaluable #113888 | 5 | `==`×5 |
| 114001 | parSpeed | parSpeed | SpeedIndexColorEvaluable #113885 | 5 | `>=`×1、`<`×4 |
| 114006 | parStabilizer | parStabilizer | StabilizerTokenEvaluable #113886 | 4 | `>`×1、`>=`×2、`<`×1 |
| **114009** | **parStabilizer** | **parOptics** | OpticsTokenEvaluable #113887 | **7** | `>=`×1、`<`×6 |
| 114017 | parAutonomy | parAutonomy | AutonomyIndexColorEvaluable #113889 | 5 | `>=`×1、`<`×4 |
| 114024 | parLogisticCapacity | parLogisticCapacity | LogisticCapacityIndexColorEvaluable #113891 | 5 | `>=`×1、`<`×4 |

- 44 条 = `Param0` 41 + `Param1` 3；44 个 2Param 结点**互不相同**（全部在 #113877 闭包内）。
- **Param1 的 3 条全是 #113942 parSize**：#113991（`>`）、#114042（`>`）、#114093（`>=`）——把 getter 写在比较的右侧（如 `0.10 > ctx.parSize`）。等号归属与正向写不同，见 §7。
- #113958 与 #114006 同属 StabilizerTokenEvaluable；其余每个字段各 1 个直连 getter。
- `AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880` 用的是 `TGetFromContext_I32 #113985 parNumber`，**不是**本类。
- 9 个直连 getter 全都有 `_ShortDatabaseName`；20 个 EffectiveParams getter 全都没有。

### 3.3 分布速查

- 角色：20 effective_param / 9 expression_operand；宿主 50→3、113→9、113877→17。
- Name 25 个不同（4 个 ×2，21 个 ×1）；SDN 9 个不同；Name∪SDN 26 个。
- Variability：29/29 System。
- top_level：0；out_edges：0；in_edges：64。
- EffectiveParams 对齐：20 个槽 → 19 个不同 TAlias（#113932 parRange 复用）；8 个名称完全相同、12 个仅大小写。
- 实例没有 ClassNameForDebug。

---

## 4. 引用关系

### 4.1 出引用：0

3 个属性都是标量：TableString / TransTableReference / TableString。29/29 无 ObjectReference/List/Map 引用，不是 TAlias 的引用者，也不指向任何 Evaluable。它是纯叶子。

### 4.2 入引用：64 条

| 父.属性 | 条数 | 目标 | 备注 |
|---|---:|---|---|
| `TFunctionCall.EffectiveParams` | 20 | 20 个不同 getter | 10 个 TFunctionCall → 10 个不同函数（17 个函数中的 10 个） |
| `TIntrinsicCall_2Param.Param0` | 41 | 9 个直连 getter 中的 9 个 | 44 - 3；全部比较 `>= < > ==` |
| `TIntrinsicCall_2Param.Param1` | 3 | 仅 #113942 parSize | #113991、#114042、#114093 |
| **合计** | **64** | 29/29 有入边 | 0 个无引用、0 个 top-level |

- 没有其它类引用本类：无 TFunctionDeclaration、TActionCall、TPinnableValue、TIntrinsicCall_3Param 的直接边（3Param 通过 2Param 子树可达，闭包里含这 9 个 getter）。
- TAlias 与本类没有对象引用：只有「Params[i] ↔ EffectiveParams[i]」的槽位/名称对齐关系（见 §4.3）。

### 4.3 与 TAlias 的配对（20 个 EffectiveParams）

- 17 个 TFunctionDeclaration 共 45 个 Params 槽（41 个不同 TAlias）；其中 **float 形参 20 槽 / 19 个不同 alias** 正好对应本类的 20 个 EffectiveParams getter。全类 45/45 类型 + 名称 lower() 一致（TAlias 档案）。
- 20 处**槽位一一对应**（上表 §3.1）；`#113932 parRange` 被 RangeIndexColorEvaluator 与 AccuracyEvaluator 两个函数共用，所以两个独立 getter 对象（#113893、#113897）读同一个上下文键。
- **3 个死槽**：#133/#134/#135 与 TypeValueEvaluator #136 的 3 个 float 形参对齐，但 #136.Code = 空 TConstantInteger #160（0 属性）。
- **没有** EffectiveParam getter 使用 `_ShortDatabaseName`；它们的 Name 与 TAlias 名 8/20 完全相同（UI 8 个）、12/20 仅大小写不同（XP/战略 12 个）。

### 4.4 与 2Param / 3Param 的关系（9 个直连）

- 9 个 getter 是 44 个 `TIntrinsicCall_2Param` 比较的**操作数**（不是 IF 条件本身之外的运算）：算子合计 `>=`14、`>`5、`<`19、`==`6。
- 这些 2Param 全都是 #113877 的 8 个 `*Evaluable` 字段（`TIntrinsicCall_3Param` 的 IF 条件/分支子树）成员；**9 个 3Param 根**（#113880 不用本类）。
- 闭包交叉核对：`TIntrinsicCall_3Param` 闭包 398 对象 / 10 类，其中 TGetFromContext_Float 9 + I32 #113985 parNumber 1（3Param 档案 §2）。
- `TIntrinsicCall_2Param` 档案：Param0 的 TGetFromContext_Float 41 条（9 对象）、Param1 3 条（1 对象）——与本档完全一致。

### 4.5 共享与宿主闭包

| 宿主 | 关闭包对象 | 本类 getter | 是否 top-level | 入边 |
|---|---:|---:|---|---:|
| #50 `TModernWarfarePlayerXPCalculatorDescriptor` | 63 | 3 | 是（唯一实例） | 0 |
| #113 `TStrategicMapAutoResolveCalculatorDescriptor` | 94 | 9 | 是（唯一实例） | 0 |
| #113877 `TModernWarfareUnitDescriptorResource` | 374 | 17 | 是（唯一实例） | 0 |

- **无跨宿主共享**：3 + 9 + 17 = 29，每个 getter 只属于一个宿主的闭包。
- 20 个 EffectiveParams getter **单父**（只被一个 TFunctionCall 的 EffectiveParams 引用），通常克隆它/重指很简单。
- 9 个直连 getter **在同一字段内被多条比较复用**（1–7 个 2Param 父）。改该 getter 的名字 = 该字段所有比较一起换输入；要只改一条比较，克隆 getter 并只重指那个 2Param 的 Param0/Param1。
- 同名不同对象（独立）：`parRange`→#113893/#113897；`parSpeed`→#113911/#114001；`parAutonomy`→#113925/#114017；`parStabilizer`→#114006/#114009.Name。对象图上看互不影响（是否有引擎按名缓存未知）。
- 宿主是全局单例：就地改任何 getter/字段都会影响所有单位的所有 UI 或全局结算（XP / 战略结算），不是某一个单位或 T-34 的私有。

### 4.6 T-34 相关

见 §5。

---

## 5. T-34-85M 与共享

- `Unit_T34_85M` = `TUniteAuSolDescriptor` **#19914**；它的全对象图 BFS 闭包 **295 个对象**（含 25 TModuleSelector、18 TPinnableValue、12 TConstantFloat、11 TActionCall…）。
- 闭包里 **TGetFromContext_Float = 0**，所有 `TGetFromContext_*` = 0，`TAlias` = 0；三个宿主 #50 / #113 / #113877 全都不在闭包。
- `data/editor/project.json`（/unit 的数据）里 `TGetFromContext* / TFunctionCall / TFunctionDeclaration / TIntrinsicCall_* / TAlias` 计数全 0；`core/assemble_model.py` 的 op 没有表达式类 → **/unit 当前完全看不到本类**。
- 所以：**T-34 与 TGetFromContext_Float 在 NDF 数据图上没有关系**。想通过改本类来改 T-34 的数值/显示，静态上没有路径。
- 但要注意：三个宿主是 top-level 单例（0 入边，各自类唯一），引擎很可能按类查找；如果现代战争 UI 的显示逻辑对 T-34 也生效，运行时仍可能被间接用到——只是 NDF 图里没有边。这个“按类单例”的调用关系无法从数据里证明。

---

## 6. 怎么用 / 怎么改

**入口现状**：不是模块，不能 add_unit_module；`/unit`（`data/editor/project.json`）里相关类 0 个；`core/assemble_model.py` 无表达式 op；`core/ndf_edit.py` 的 `NdfEditor.set_scalar` 只能改标量。要动只能通用 NDF 编辑/脚本，且在测试副本上验证（改 NDF 需要重启加载）。本档案的 tests 全是规格，`not_run`。

### 6.1 找槽（先定位，别乱改）

1. **XP（#50）**：5 个 `*Evaluable` 字段 → TFunctionCall #51–55 → TFunctionDeclaration #57/#60/#62/#67/#73。float getter 在 call **#52**（slot1，#59）、**#54**（slot1，#64）、**#55**（slot4，#72）。
2. **战略自动结算（#113）**：7 个 `*Evaluable` 字段 → call #114–120 → 函数 #124/128/132/136/139/145/147。float getter 在 call **#117**（slots0–2，#133–135，死参数）、**#119**（slots0–4，#140–144）、**#120**（slot0 #146）。
3. **现代战争 UI（#113877）**：
   - EffectiveParams：call #113878[1]=#113893；#113879[1..3]=#113896/#113897/#113898；#113884[0..1]=#113911/#113912；#113890[0..1]=#113925/#113926。
   - 直连字段：#113882 ← #113942；#113883 ← #113946；#113885 ← #114001；#113886 ← #113958 + #114006；#113887 ← #114009；#113888 ← #113965；#113889 ← #114017；#113891 ← #114024。

### 6.2 怎么改（按影响面从小到大）

1. **只调档位/阈值 → 别动 getter**。改它旁边的 `TConstantFloat` 阈值（如 Speed 与 Optics **共用** 的 #114003=60.0），先克隆常量、重指父 2Param。
2. **换读哪个上下文键**：改 getter 的 `Name`（有 `_ShortDatabaseName` 的同时改 SDN，保持一致），或者克隆 getter 后只重指目标父槽。克隆 getter 安全（无出引用）。父槽：
   - EffectiveParams：把 `TFunctionCall.EffectiveParams[i]` 的 element 换成克隆 id（**i 不能错**，见 §7）；要避免改到共享 call，克隆 TFunctionCall 再克隆宿主字段链。
   - 直连：只重指某一个 `TIntrinsicCall_2Param.Param0/Param1`。
3. **想硬编码数值**：把 getter 槽**换成 `TConstantFloat`**（同为 float Evaluable 叶子；未测）。EffectiveParams 槽理论可换，但若引擎校验类型/类可能失败（gfcf_t04）。
4. **增/删形参**：保持 `TFunctionDeclaration.Params` 与 `TFunctionCall.EffectiveParams` **同长度、同位置、同类型**。新 float 形参：在同位置加 `TAlias`（ExpectedType=float）+ 同位置加 `TGetFromContext_Float`（Name 对齐），函数体再引用新 alias。不要重排（原版 45/45 对齐）。
5. **顺序建议**：先备好新 getter/常量 → 改父指针/槽位 → 最后改宿主字段 → 保存 → 重启验证。克隆父链时，注意它可能共享（例：#113932 parRange 被两函数共用、#114003 阈值跨字段共用）。

### 6.3 不能做的事

- 不能直接改 getter 的“值”（没有 Value）；值来自上下文。
- 不能在 `/unit` 里看到它；不要试图 add_unit_module。
- 不要改 `Variability`、不要乱改 Name 的大小写/拼写（除非测试）。
- 不要重排 EffectiveParams / Params（即使两个都是 float）。
- 不要把 #114009 的 Name/SDN 未测就“统一”。

---

## 7. 坑（TL;DR）

1. **schema 自动释义全不适用**：Name=上下文键（非显示名）；Variability=TVariability 标签（不是“变化幅度”）；`_ShortDatabaseName`=第二个键（不是 Descriptor_ 短名）。
2. **#114009 两个名字冲突**（唯一）：SDN=`parOptics`，Name=`parStabilizer`；被 OpticsTokenEvaluable #113887 的 7 个比较全量引用。若引擎读 Name，则 optics token 实际读的是 stabilizer（疑似原版 bug）。按 Name 只有 8 个不同名字（parStabilizer×2），按 SDN 有 9 个（多 parOptics）。不要未测就统一。
3. **两套式样**：20 个 EffectiveParams getter 只有 Name+Variability；9 个直连 getter 多 `_ShortDatabaseName`（恰为 2Param 操作数那 9 个）。别假设 29 个都有 SDN，也别随意给老 getter 补 SDN。
4. **EffectiveParams 按槽位对齐**：20 个 float 槽与 TAlias 名 lower() 20/20 一致（8 完全同、12 仅大小写）。不要重排/删改 EffectiveParams 而不同步 Params；`InTotalXPMultiplier` ↔ `inTotalXpMultiplier` 大小写差异是原版常态，别“统一”。
5. **3 个死参数**：#133/#134/#135 对应 TypeValueEvaluator #136，其 Code=空 TConstantInteger #160（0 属性）→ 函数体 0 次引用；改它们无效（除非重写 Code）。
6. **getter 没有 Value**：它只读上下文，不能把 1.0 改 2.0；要改数值得改上下文数据源（未知）或阈值，或试换 TConstantFloat（未测）。
7. **直连 getter 字段内共享**：#113942 被 7 个 2Param 引用（`>=`3、`>`4，其中 3 条是 Param1 反写比较）；#114009 也被 7 个引用。改 getter → 该字段所有判断一起变。只改一档要克隆 getter 并只重指那一条 2Param。
8. **宿主是全局单例**（top-level、0 入边、各自类唯一实例）：就地改动会影响所有单位的现代战争 UI 统计 / XP 结算 / 战略自动结算，不是 T-34 私有；要隔离就整链克隆（当前无 UI 支持）。
9. **T-34 静态不可达**（295 闭包 0 个本类）；但宿主是全局 UI 资源，不能据此断言运行时 T-34 界面不用它。
10. **拼写照抄**：`parSealth`（不是 Stealth）、`parPourcentageTirDirectEnMouvement`（法英混合）、`parStabilizer` 等；搜索要用原拼写。
11. **parSize 的 3 条 Param1 反写**：`0.10 > ctx.parSize` 不含 0.10，而 `ctx.parSize >= 0.05` 含 0.05。不要随便交换 Param0/Param1 或改 `>`/`>=`。阈值为 float32（0.05→0.05000000074505806；0.1→0.10000000149011612；1.15→1.149999976158142）；`==` 是精确浮点比较（parPourcentage...==0.05、parSealth==1/1.5/2/2.5/3）。
12. **Variability 不要动**：全库只有 System；删/改后是否加载、是否影响缓存未知（gfcf_t07 只是规格）。
13. **全库只有这 3 个宿主用到本类**（64 条入边，无其它类别入边）；没有 TActionCall.NamedParams / TPinnableValue / 3Param 直接引用它。NDF 里看不到 C++ 按类查找这些 top-level 资源。

---

## 8. 证据与来源

**数据（全部为 2026-12-21 只读重解析）**

- `data/reports/schema_reference.json` → objects=29；Name TableString 29/29 fill 1.0 samples 17/21/29；Variability TransTableReference 29/29 fill 1.0 samples ["TRAN System"]；_ShortDatabaseName TableString 9/29 fill 0.31 samples 29559/29560/29561。**samples 是 STRG/TRAN 下标**：n.strings[17/21/29]=InVictoryLevelMultiplier/InWinStreakMultiplier/InTotalXPMultiplier；[29559/29560/29561]=parSize/parECM/parPourcentageTirDirectEnMouvement；n.trans[29]=System。
- `data/ndf/everything.ndfbin`（126,019 对象 / 375 类）：class_id=19；prop_id 134/135/1579；29 = 20×[Name,Variability] + 9×[_ShortDatabaseName,Name,Variability]；无 ClassNameForDebug；0 个在 30,258 个 top_objects 里；0 出边。
- 值：Name 25 个不同；SDN 9 个不同；8/9 同 Name，唯一 #114009；Name∪SDN 26 个；Variability 29/29 = System；全库带 Variability 的只有 5 个 TGetFromContext_* 类，共 55 个全 System。
- 入边 64 条 = EffectiveParams 20 + 2Param.Param0 41 + 2Param.Param1 3；29/29 有入边；无其它类别；44 个 2Param 父互不相同。
- 闭包：#50=63（本类 3）、#113=94（9）、#113877=374（17）；3+9+17=29 无跨宿主共享。三个宿主都是各自类唯一实例、top-level、0 入边。
- T-34 #19914 闭包 295 对象：本类 0、TGetFromContext_* 0、TAlias 0；三个宿主不在闭包。
- `archive/builds/pre-restore/everything_live.ndfbin`：同样 29 个、同样 id、同样 Name/SDN/Variability。
- `data/editor/project.json`：TGetFromContext / TFunctionCall / TFunctionDeclaration / TIntrinsicCall_* / TAlias / 三宿主 全部 0 次。
- `archive/shelved/bigmek_data/schema/component_audit.json` / `class_schema_all.json`：objects=29、3 属性、属性填充同本次。

**RTTI（archive/shelved/reverse_engineering/re_rtti.txt）**

- :15206 `TGetFromContext@Evaluable@Eugen`；:15241 `TGetFromContextWithExpectedType@M@Evaluable@Eugen`（M=float）；:15245 H=int、:15246 I=unsigned、:15251 _N=bool；:15283/:15284 `TTypedEvaluableGetFromContext@M$00/$0A`；:666 `TVariability@Evaluable@Eugen`；:15189–15192/:15297 `PBVTVariability` traits；:14107–14111 TAlias/TFunctionDeclaration/TFunctionCall/TIntrinsicCall_1Param/TIntrinsicCall_2Param。
- `WarGame3.exe` 串：46 处 `GetFromContext`、`TVariability` / `TVariabilities` 串；`$/System/EvaluableIntrinsics/...` 命名空间；exe 的 Variability 串组没有 System → 只是旁证，不是语义证据。

**交叉一致性**

- TIntrinsicCall_2Param 档案：Param0 41 条/9 对象、Param1 3 条/1 对象（=本档 41/3）。
- TIntrinsicCall_3Param 档案：3Param 闭包 9 个 TGetFromContext_Float（同一批 id）、9 个名字、#114009 冲突；5.3 的阈值公式来自 3Param。
- TAlias 档案：EffectiveParams float→TGetFromContext_Float 20 个；45/45 类型+名字 lower() 对齐；#113932 复用。
- TConstantFloat / TConstantInteger 档案：空 #194/#160；阈值 float32；`==` 档位。

**社区/文档查过什么**

- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`：grep `GetFromContext` / `Context` / `parOptics` → 0 命中。
- Toolkit `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`：无 GetFromContext / Evaluable / parRange。
- `archive/research/rd_mod-src/development/docs/*.md`：无 Evaluable/getter 说明；两处 WSD（XJU9_J20_CHI / XJU9_KJ2000_CHI）只有 `TIntrinsicCall_NParam ( Intrinsic : $/System/EvaluableIntrinsics/ToVector )`（:1068–1072），不能说明上下文 getter。
- `archive/research/rd_mod-src/development/tools/audit/build.py:69` 把 #113877 的表达式树注释成 “HUD lookup expression trees”（旁证）。
- `web_search`（"TGetFromContext"、"TGetFromContext_Float"、"TTypedEvaluableGetFromContext"、"TGetFromContextWithExpectedType"、"TVariability" Eugen Evaluable、"parOptics" OR "parStabilizer" Wargame NDF 等）：无相关公开命中。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4：TableString=STRG 下标、TransTableReference=TRAN 下标、严格 schema、稀疏实例、弱类型 ObjectReference。
- `docs/UNIT_SCHEMA.md`:357（TGetFromContext_Float 29/3）、:396–397、:463、:500（5 个兄弟类）。
- 全部来源清单见 JSON `sources`。

---

## 9. 实验规格（全部 not_run）

| id | 怎么做（测试副本） | 看什么 / 判读 |
|---|---|---|
| `gfcf_t01_name_vs_sdn_optics` | 只改 #114009.Name：parStabilizer→parOptics（SDN 仍 parOptics）；再反向只改 SDN→parStabilizer。选 optics 与 stabilizer 档位不同的单位，看 OpticsTokenEvaluable #113887 的 token（对照 Sealth #113888 不变）。 | 只改 Name 变 → Name 权威（原版 optics 实际读 stabilizer，疑似 bug）；只改 SDN 才变 → SDN 权威；都不变 → 另有名字/缓存。 |
| `gfcf_t02_name_is_key_for_old_getter` | 克隆 #113942，Name 改 parECM（SDN 暂留 parSize），重指 SizeTokenEvaluable #113882 的 7 个 2Param；再做只改 SDN 的变体。 | Size token 变成 ECM 档 → Name 是键；只改 SDN 无效 → 老 getter 不看 SDN；顺便看未知键行为。 |
| `gfcf_t03_effective_params_slot_or_name` | 只交换 call #113879.EffectiveParams[1]/[2]（#113896 parHitProbability ↔ #113897 parRange），不动 #113899.Params、不动 Name；对比 Artillery 与其它弹药单位的 AccuracyEvaluable。 | 变化 → 按槽位绑定（禁止重排）；不变 → 按 Name 解析。 |
| `gfcf_t04_effective_param_constant_or_clone` | 克隆 call #52 与其 EffectiveParams[1] #59：先把克隆 getter 的 Name 改成不存在键/InWinStreakMultiplier；再把该槽换成 value=3.0 的 TConstantFloat。只重指 #50.VictoryLevelXPEvaluable（或克隆 #50）。 | 换名能改值 → 按名取上下文；TConstantFloat 生效 → EffectiveParams 可硬编码；加载失败 → 必须保留 TGetFromContext_*。 |
| `gfcf_t05_missing_key_behaviour` | 克隆 #59，Name 改成不存在键（parNoSuchKey），重指 call #52.EffectiveParams[1]；跑一场有 XP 的结算。 | VictoryLevelXPEvaluable 输出 0 / 异常 / 回退 / 崩溃 → 未知键默认行为。 |
| `gfcf_t06_direct_shared_getter_split` | 克隆 #113942，Name/SDN 改 parECM；只把 #113905.Param0 重指克隆体，其余 6 个仍指 #113942。 | 预期只有那一比较改读 ECM；若全部变 → 缓存/复用超预期。 |
| `gfcf_t07_variability_effect` | 克隆 #113911：A 删除 Variability；B 改为 TRAN[28]='Fx'；分别重指 call #113884.EffectiveParams[0]。 | 都无影响 → Variability 仅元数据；加载/求值报错 → 它是被校验的枚举标签。 |
| `gfcf_t08_name_case_sensitivity` | 克隆 #59，Name 改 invictorylevelmultiplier（与 TAlias 同小写）重指 call #52.EffectiveParams[1]；或把 #113942 的 Name 改 PARSize。 | 仍生效 → 名字查找大小写不敏感；归零/报错 → 大小写敏感。 |

---

## 10. 未决问题

1. **Name vs _ShortDatabaseName 哪个是运行时查找键**？#114009 是唯一冲突样本（被 OpticsTokenEvaluable 的 7 个比较引用）；若读 Name，则 optics 实际读 stabilizer（疑原版 bug）。gfcf_t01。
2. **上下文值从哪来**：三个宿主无入边、是 top-level 单例；XP/战略的 `In*`、`MoralEvaluation` 等应由调用方/引擎填；UI 的 `parSize/parECM/parSpeed/parOptics` 等是 `TUniteAuSolDescriptor` 原字段、模块聚合值还是做过 log/线性变换？NDF 没有定义。
3. **Variability='System' 的语义与是否被读**：TVariability 类、TVariabilities 单例、PBVTVariability traits 都在；exe 串里 Variability 名称有 Constant/GameMap/... 但没 System 同组。可能是求值可变性/缓存来源的枚举，未证。
4. **为什么只有 9 个直连 getter 有 _ShortDatabaseName**（恰在 3Param 闭包里）、20 个 EffectiveParams getter 没有？旧式/新式差异？缺 SDN 时引擎是否回退到 Name？
5. **EffectiveParams 绑定依据**：槽位 index 还是 Name 字符串？45/45 对齐、20 个 float 槽里 12 个仅大小写差异；分不清。gfcf_t03/t08。
6. **上下文键查找规则**：大小写敏感？未知键回退（0/null/异常）？无样本。gfcf_t05/t08。
7. **能否把 getter 槽换成 TConstantFloat/TConstantInteger 或其它 Evaluable**：未测（gfcf_t04）。
8. **#133–135 是否纯死参数**：TypeValueEvaluator #136.Code=空 #160 应恒 0；是否另有隐藏绑定，未知。
9. **9 个直连键的量纲/变换**：parSize ±0.05/±0.10、parECM −0.10…−0.50、parOptics 40…220、parSpeed 50…80、parAutonomy 300…900、parLogisticCapacity 500…10000、parStabilizer 1.15/1.25/2、parPourcentage… 0.05、parSealth 1…3 —— 只能从阈值反推档位，没有文档。
10. **同名独立 getter 不复用对象**：parRange ×2、parSpeed ×2、parAutonomy ×2、parStabilizer ×2（含 #114009.Name）；对象图上互不影响，但引擎会不会按名缓存？
11. **三个 top-level 宿主如何被引擎找到、何时启用**（#50/#113 像结算，#113877 像现代战争 UI）；因此 T-34 界面运行时是否用到 #113877 也不确定。
12. 其它 .ndfbin/版本是否有更多本类：本次全量解析 everything.ndfbin，pre-restore 副本一致（29/29）；别处未查。
13. #114009 的冲突是否原版 bug；实际游戏里 optics 档位按什么值分级未验证。

---

## 附录 A · 8 个 UI 字段的公式（9 个直连 getter 的去向）

记号：`p` = 该字段 getter 读到的上下文值；`<none>` = 0 属性空常量（#160 TConstantInteger / #194 TConstantFloat，推测=0）。阈值按 3Param 深档（已按原始表达式复核）。

| 字段（3Param 根） | getter → 公式 | token（us 文案） |
|---|---|---|
| SizeTokenEvaluable `#113882` | `parSize`：#113942；p≥0.10→Very big；0.10>p≥0.05→Big；0.05>p>−0.05→Medium；−0.05≥p>−0.10→Small；else→Very small | Very big/Big/Medium/Small/Very small |
| ECMTokenEvaluable `#113883` | `parECM`：#113946；p≥−0.10→Bad；≥−0.20→Medium；≥−0.30→Good；≥−0.40→Very good；≥−0.50→Exceptional；else→Exceptional | Bad/Medium/Good/Very good/Exceptional |
| StabilizerTokenEvaluable `#113886` | `parPourcentageTirDirectEnMouvement` #113958：==0.05→None；否则 `parStabilizer` #114006：>2→Bad；≥1.25→Medium；≥1.15→Good；<1.15→Very good；else→Exceptional（**末尾不可达**） | None/Bad/Medium/Good/Very good |
| OpticsTokenEvaluable `#113887` | `parOptics`：#114009（**Name=parStabilizer**）；p≥0 & <40→None；<60→Bad；<80→Poor；<120→Medium；<170→Good；<220→Very good；else→Exceptional | None/Bad/Poor/Medium/Good/Very good/Exceptional |
| SealthTokenEvaluable `#113888` | `parSealth`：#113965；p==1→None；1.5→Bad；2→Good；2.5→Very good；3→Exceptional；else→Exceptional（跳过 Medium） | None/Bad/Good/Very good/Exceptional |
| SpeedIndexColorEvaluable `#113885` | `parSpeed`：#114001；p≥0 & <50→0；<60→1；<70→2；<80→3；else→4 | 色索引 0..4 |
| AutonomyIndexColorEvaluable `#113889` | `parAutonomy`：#114017；p≥0 & <300→0；<500→1；<700→2；<900→3；else→4 | 色索引 0..4 |
| LogisticCapacityIndexColorEvaluable `#113891` | `parLogisticCapacity`：#114024；p≥0 & <500→0；<1000→1；<5000→2；<10000→3；else→4 | 色索引 0..4 |

注：`AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880` 用 `TGetFromContext_I32 #113985 parNumber`，与 Float 无关。
`parSize` 的 7 条比较里 3 条是 Param1 反写（`0.10 > p` 等）；其他直连 getter 全在 Param0。

---

## 附录 B · 29 个实例的紧凑清单

**EffectiveParams（20）**：`59, 64, 72`（#50）· `133, 134, 135, 140, 141, 142, 143, 144, 146`（#113）· `113893, 113896, 113897, 113898, 113911, 113912, 113925, 113926`（#113877）。

**直连（9，全部有 SDN）**：`113942, 113946, 113958, 113965, 114001, 114006, 114009, 114017, 114024`。

**有 SDN 的 9 个按 SDN 名称**：parSize、parECM、parPourcentageTirDirectEnMouvement、parSealth、parSpeed、parStabilizer、parOptics (#114009)、parAutonomy、parLogisticCapacity。

**29 个逐 id、逐值、宿主/槽位/别名的机器可读表**：见 JSON `instances` 数组（含 role / host / host_field / call / slot / function / alias / host_fields / expression_roots / param0_refs / param1_refs / operators / parents_2param）。
