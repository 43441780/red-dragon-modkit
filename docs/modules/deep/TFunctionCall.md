# TFunctionCall · 求值函数调用（深度档案）

> 类名 `TFunctionCall` · class_id **16** · **17 个实例** · 3 个声明属性（`_ShortDatabaseName` / `EffectiveParams` / `Function`）
> 状态 **needs_test**（数据、引用图、45 槽对齐确定；运行时绑定/类型/返回规则未测）· 置信度 **确定（数据面）** · 作者 `deep-functioncall` · 2026-12-21
> 对应 JSON：[data/modules/deep/TFunctionCall.json](../../../data/modules/deep/TFunctionCall.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`
> 数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）、`data/reports/schema_reference.json`、`re_rtti.txt`、仓库 docs、`archive/research` 社区源码。
> **没有启动游戏；下文 tests 全部是待执行实验规格（`not_run`）。**

**一句话**：`TFunctionCall` 是 `Eugen::Evaluable` 求值表达式的「已绑定实参的函数调用」节点——`Function` 指向 `TFunctionDeclaration`（17 个 call ↔ 17 个声明，1:1），`EffectiveParams` 是 1–5 个 `TGetFromContext_*` 取值器（45 个，与声明 `Params` 逐位 45/45 类型+名字对齐），而 `_ShortDatabaseName` 17/17 是模板短名 `BinopCall_"[]"`（不是函数名）。17 个实例全部挂在三个 top-level 单例描述符的 `*Evaluable` 字段（XP 5 / 战略自动结算 7 / 现代战争 UI 资源 5），每个 call 恰好 1 条入边；T-34-85M 闭包与 `data/editor/project.json` 里 0 个。

**目录**

- [0. 结论摘要](#0-结论摘要)
- [1. 它做什么：Evaluable 的函数调用节点](#1-它做什么evaluable-的函数调用节点)
- [2. 声明属性（全部 3 个）](#2-声明属性全部-3-个)
- [3. 17 个实例分布](#3-17-个实例分布)
- [4. 引用关系](#4-引用关系)
- [5. 典型样本（XP / 战略 / UI）](#5-典型样本xp--战略--ui)
- [6. 怎么用 / 怎么改](#6-怎么用--怎么改)
- [7. 坑（pitfalls）](#7-坑pitfalls)
- [8. 证据与来源](#8-证据与来源)
- [9. 实验规格（全部 not_run）](#9-实验规格全部-not_run)
- [10. 未决问题](#10-未决问题)
- [附录 A · 17 个调用 × 45 槽逐位绑定](#附录-a--17-个调用--45-槽逐位绑定)
- [附录 B · 只读复现](#附录-b--只读复现)

---

## 0. 结论摘要

| 问题 | 结论 | 证据强度 |
|---|---|---|
| 它是什么 | `Eugen::Evaluable` 的**函数调用节点**：`Function` → 声明；`EffectiveParams` → 已给实参（上下文 getter）；`_ShortDatabaseName` 是模板短名 | RTTI :14109 + 结构 + TAlias 深档，高可信 |
| 有多少 | **17** 个；class_id 16；3 属性全 17/17 填满；0 个 top-level / ClassNameForDebug | 全库只读解析，确定 |
| 在哪 | 全部是 3 个 top-level 单例描述符的字段：XP #50（**5**）、战略自动结算 #113（**7**）、UI 资源 #113877（**5**） | 入边全量枚举，确定 |
| 被谁调用 | 17 个 `TFunctionDeclaration`，**1:1**；Code 根：3Param 9 / 2Param 7 / TConstantInteger 1（#136→#160） | 引用枚举，确定 |
| 实参是什么 | **45** 个 `TGetFromContext_*`：Float 20 / U32 11 / I32 10 / String 3 / Bool 1；**45 个不同对象、各单父**；Name 只有 41 个不同值 | 引用枚举，确定 |
| 对齐 | 17/17 与 `Params` 等长；45/45 类型对应；45/45 名字 lower() 相同（12 完全同 / 33 仅大小写）；0 错配 | 逐槽比对，确定 |
| 共享 | call 对象 0 共享；getter 0 共享；声明 1:1（入度 1）；下游 TAlias / 2Param 仍跨函数共享 | 入边枚举，确定 |
| 嵌套 | **0**：没有任何 TFunctionCall 在 `Code` / EffectiveParams / 内部表达式里，也没有 TFunctionCall→TFunctionCall 边 | 全量入边，确定 |
| T-34 | #19914 的 295 对象闭包 **0** 个；project.json **0** 个；`/unit` 无入口 | BFS + grep，确定 |
| 运行时 → 谁被调用/如何绑实参 | `Function` 决定函数体？实参按槽位还是名字绑定？**未测** | `needs_test`：fc_t01–t03 |
| 返回类型 / 类型校验 | `TFunctionDeclaration` 没有 ReturnType 属性；是否强制 `ExpectedType` 未测 | `needs_test`：fc_t05/t07 |

---

## 1. 它做什么：Evaluable 的函数调用节点

### 1.1 RTTI 与家族位置

`archive/shelved/reverse_engineering/re_rtti.txt`：

| 行 | 符号 | 说明 |
|---|---|---|
| 14109 | `TFunctionCall@Evaluable@Eugen` | **本类** |
| 14107 / 14108 | `TAlias@Evaluable@Eugen` / `TFunctionDeclaration@Evaluable@Eugen` | 形参 / 声明；同一 Evaluable 家族 |
| 14110–14113 | `TIntrinsicCall_1/2/3/NParam@Evaluable@Eugen` | 运算符与三目节点（兄弟，不是本类） |
| 14086–14090 | `TPropertyTraits<refptr<TFunctionDeclaration>>`、`TPropertyTraits<TContiguousVectorWithInSituStorage<refptr<TEvaluable>, $03 …>>` | 两个引用属性的 traits，**形状**对应 `Function` 与 `EffectiveParams` |
| 14259–14260 | `TPropertyFastAndDumbReadWriteField<refptr<TFunctionDeclaration>>`、`…<TContiguousVectorWithInSituStorage<refptr<TEvaluable>, $03 …>>` | 同类 traits（字段读写）；RTTI 没有字段名可直接对应，归属是推断 |
| 14090（trait 内） | `VTEvaluable@Evaluable@Eugen` | `EffectiveParams` 的 RTTI 元素类型是 `refptr<TEvaluable>`，比 `TGetFromContext_*` 宽 |

**解释（高可信，未反编译）**：`TFunctionCall` 是“函数调用表达式”的实例；`Function` 选被调用的 `TFunctionDeclaration`，`EffectiveParams` 是实参求值节点列表。RTTI 只给了类型 traits，**没有**给字段名；`Function` / `EffectiveParams` 的语义由 NDF 属性名、1:1 关系、45/45 对齐和 TAlias 的 `Params` 用法支持。

### 1.2 结构图：一个调用 = 声明引用 + 实参表

```text
TFunctionDeclaration #60 "VictoryLevelXPEvaluator"       ← 声明：真正的函数名在 _ShortDatabaseName
  ├─ Params : [ TAlias #77 inGameDurationXP:unsigned,
  │             TAlias #78 inVictoryLevelMultiplier:float ]
  └─ Code   : TIntrinsicCall_2Param #76  _ShortDatabaseName = BinopCall_"*"
                  Param0 → TAlias #77 ;  Param1 → TAlias #78

TFunctionCall #52                                         ← 调用：本类
  ├─ _ShortDatabaseName : "BinopCall_\"[]\""  (STRG 13，模板短名)
  ├─ Function           → #60 TFunctionDeclaration
  └─ EffectiveParams    : [ slot0 #58 TGetFromContext_U32   Name="InGameDurationXP"
                            slot1 #59 TGetFromContext_Float Name="InVictoryLevelMultiplier" ]
                           （与 Params 数组逐位对齐；TAlias 名 lower() 相同）
```

```text
#113877 (TModernWarfareUnitDescriptorResource).SpeedEvaluable
  → TFunctionCall #113884
       Function → #113913 SpeedEvaluator ; Code #113951 = (parSpeed/26.0)/parSpeedFakeFactor
       EffectiveParams = [ #113911 TGetFromContext_Float Name="parSpeed",
                           #113912 TGetFromContext_Float Name="parSpeedFakeFactor" ]
```

### 1.3 求值过程（推断）

1. 求值 `EffectiveParams[i]`：本库 100% 是 `TGetFromContext_*` 叶子 → 按 getter 的 `Name` 从当前 Evaluable 求值上下文读对应值（`InGameDurationXP`、`FirstBattalionMoral`、`parRange`…）。
2. 把结果按槽位 i 绑定到 `TFunctionDeclaration.Params[i]` 的 `TAlias`（函数体里同 id 的 TAlias 叶子就是读它）。
3. 走 `TFunctionDeclaration.Code`（2Param 运算符 / 3Param 三目 / 1Param round / 常量；17 个函数里只有这些）。
4. 把结果交回宿主字段（XP 的 `TotalXPEvaluable`、战略的 `TotalEvaluable`、UI 的 `SpeedEvaluable`…）。

**证据**：RTTI 的两个 `refptr` traits；45/45 类型对应与 45/45 名字 lower() 相同；同一个 TAlias id 同时出现在 `Params` 与表达式叶子（TAlias 深档 §1.2）。**未反编译、未进游戏**；按位置/名字/对象引用哪种绑定未定（见 §9）。

### 1.4 三个宿主是什么

| # | 宿主类（全库唯一实例，top-level，0 入边） | 角色 | 其中 TFunctionCall 字段 | 宿主闭包对象 |
|---:|---|---|---|---:|
| 50 | `TModernWarfarePlayerXPCalculatorDescriptor` | 战后/对局 XP 公式（GameDuration、VictoryLevel、Winstreak、Bonus、Total） | 5：`GameDurationXPEvaluable`→#51、`VictoryLevelXPEvaluable`→#52、`WinstreakMultiplierEvaluable`→#53、`BonusEvaluable`→#54、`TotalXPEvaluable`→#55 | 63 |
| 113 | `TStrategicMapAutoResolveCalculatorDescriptor` | 战略地图自动结算评分（Moral / Cohesion / DeckValue / TypeValue / SupportBonus / Partial / Total） | 7：`MoralEvaluable`→#114、`CohesionEvaluable`→#115、`DeckValueEvaluable`→#116、`TypeValueEvaluable`→#117、`SupportBonusEvaluable`→#118、`PartialResultEvaluable`→#119、`TotalEvaluable`→#120 | 94 |
| 113877 | `TModernWarfareUnitDescriptorResource` | 现代战争 UI/HUD 的单位面板 evaluator 资源（色阶/数值；rd_mod 注释称 “HUD lookup expression trees”） | 5：`RangeIndexColorEvaluable`→#113878、`AccuracyEvaluable`→#113879、`AmmoCapacityIndexColorEvaluable`→#113881、`SpeedEvaluable`→#113884、`FuelCapacityIndexColorEvaluable`→#113890 | 374 |

- 三个宿主都是**各自类的唯一实例、top-level、0 入边**：NDF 里没有对象指针从单位/模块指向它们；引擎应按类取这个单例来用（推断，未反编译）。所以从 T-34 单位图下钻不到它们，T-34 闭包里 0 个本类也是这个原因。
- **#50** 共 16 属性：5 个 call 字段 + 11 个 `XPMultiplier*` Float32（Value 0.4–1.2：TotalVictory 1.0、MajorVictory 0.9、MinorVictory 0.8、TotalDefeat 0.4、MajorDefeat 0.5、MinorDefeat 0.6、Draw 0.7、Skirmish 0.8、Campaign 1.0、Multi 1.0、Ranked 1.2）。这 11 个标量**不**在本类引用图里，不保证改它们会改 evaluator 输出。
- **#113** 共 7 属性，**全是** call 字段（没有别的）。
- **#113877** 共 32 属性：5 个 call 字段（本类）+ 9 个**直连** `TIntrinsicCall_3Param` evaluator 字段（Size/ECM/Stabilizer/Optics/Sealth/SpeedIndexColor/Autonomy/LogisticCapacity/AccuracyAndHEAPPowerAndArmor 等）+ 4 个 fake-factor Float32（RateOfFireHowitzer 0.66、SpeedFakeFactorVehicle 2.0、Infantry 3.0、Air 2.0）+ 12 个 LocalisationHash token + 2 个 MapList。**不是每个 `*Evaluable` 字段都是 TFunctionCall**（32 个属性里只有 5 个是）。

### 1.5 它不是什么

| 混淆对象 | 差别 |
|---|---|
| `TFunctionDeclaration`（17） | 声明：`_ShortDatabaseName` = 真函数名（`GameDurationXPEvaluator`…）+ `Code` + `Params`；本类是**调用点**：模板短名 + 实参表 + `Function` 引用。 |
| `TIntrinsicCall_2Param` / `_3Param`（177 / 124） | 运算符 / IF 三目节点，有 `Intrinsic` 字段；本类没有 `Intrinsic`，短名虽同为 `BinopCall_"[]"` 但不是同一回事。 |
| `TAlias`（41） | 形参声明 + 表达式叶子（只有两个字符串，0 出边）；本类的 `EffectiveParams` 里**一个 TAlias 都没有**（45/45 是 getter）。 |
| `TGetFromContext_*`（45 个作实参） | 取自上下文的值叶子（无出引用）；它们是本类的**实参**，不是本类。 |
| 模块 / 单位字段 | 不在任何 `Modules`；不能用 `add_unit_module`；`/unit` 的 `project.json` 里 0 个。 |
| top-level 对象 | 17 个 call 全部 `top=False`；top-level 的是 3 个宿主。 |

---

## 2. 声明属性（全部 3 个）

| 属性 | prop_id | 类型 | 填充 | 值分布 | 一句话 |
|---|---:|---|---:|---|---|
| `_ShortDatabaseName` | 126 | TableString | **17/17**（fill 1.0） | 唯一值 `BinopCall_"[]"`（STRG 13） | 模板/内部短名，**不是函数名** |
| `EffectiveParams` | 127 | List（元素 ObjectReference） | **17/17**（fill 1.0） | 长度 1–5；45 条 → 45 个 `TGetFromContext_*` | 已给实参，按槽位与 `Params` 对齐 |
| `Function` | 128 | ObjectReference → `TFunctionDeclaration` | **17/17**（fill 1.0） | 17 个不同声明（1:1） | 被调用的函数声明 |

对象形状：17/17 都恰好是 `[_ShortDatabaseName, EffectiveParams, Function]`（顺序固定）；无 `ClassNameForDebug`、无缺省样本、0 个 top-level。`schema_reference` 的自动释义（“内部短名（Descriptor_ 前缀）”）不适用；3 个 samples 都是**原始下标/形状**，不是可读值（见 §2.4）。

### 2.1 `_ShortDatabaseName`（TableString，prop 126；17/17）

- **真实值**：17/17 都是 `BinopCall_"[]"`，来自 `n.strings[13]`。`schema_reference` 的 samples `["13"]` 就是 STRG 下标。
- **不是函数名、不是唯一键**：17 个值全同；同一条 STRG 条目还被 `TIntrinsicCall_3Param` 124 个、`TIntrinsicCall_1Param` 1 个使用（共 **142** 个对象的 `_ShortDatabaseName`）。而 3Param 的同名短名对应实际语义是 **IF(ifte)**（3Param 深档），说明它只是编译后 Evaluable 节点的模板标签，不能按字面读成数组下标。
- **真函数名**去 `Function` 指向的 `TFunctionDeclaration._ShortDatabaseName` 找：`GameDurationXPEvaluator`、`VictoryLevelXPEvaluator`、`MoralEvaluator`、`RangeIndexColorEvaluator`……（17 个，互不相同）。
- **改法**：别改共享的 `STRG[13]`（会波及 142 个节点）。要实验，只能克隆一个 call，把它的 `_ShortDatabaseName` 指向另一个 STRG 下标（fc_t06，未测）。

### 2.2 `EffectiveParams`（List，prop 127；17/17）

- **含义**：调用的**实参表**（“effective” 可理解为已给定的实际参数）。本库 **45/45 是 `TGetFromContext_*`**，没有 TAlias、没有 TConstant*、没有运算符节点。45 个 getter 全部只有 `Name` + `Variability` 两属性（**没有 `_ShortDatabaseName`**），`Variability` 45/45 = `TRAN[29] System`。
- **与形参对齐**（详见 §3.3）：
  - 长度：17/17 与声明的 `Params` 等长（1–5；分布 1×3、2×6、3×4、4×2、5×2）。
  - 类型：45/45 对应（`ExpectedType` float→`TGetFromContext_Float` 20、unsigned→`U32` 11、int→`I32` 10、estring→`String` 3、bool→`Bool` 1）。
  - 名字：45/45 lower() 相同；**12 完全相同、33 仅大小写不同**（如 `InTotalXPMultiplier` ↔ `inTotalXpMultiplier`）。
- **对象共享**：45 个不同 id；**每个 getter 全局入度 1**（只属于这个 call 的这个槽位），没有跨 call 共享。只有上下文键名会重复：`parAmmoType`×3（#113892/#113895/#113902）、`InGameDurationXP`×2（#58/#63）、`parRange`×2（#113893/#113897）——**同名 ≠ 同对象**。
- **值从哪来**：getter 的 `Name` 是上下文键；上下文值不在 NDF 里（估值器上下文由引擎提供）。45/45 都是 `System` Variability。
- **RTTI 类型**：同段 traits 为 `refptr<TEvaluable>` 的连续向量（`TContiguousVectorWithInSituStorage<…,$03>`；小容量原地存储），理论上元素可以是任何 Evaluable（如 `TConstantFloat`）；**但原版 0 样本**，是否接受未测（fc_t04）。
- **改法**：替换一个槽位——克隆对应 getter（或新建同类）→ 改 `Name`/类 → 只改该 `EffectiveParams[i]`。增减必须与 `Params` 同步；不要只改 list 长度（fc_t05）。

### 2.3 `Function`（ObjectReference，prop 128；17/17）

- **含义**：被调用的 `TFunctionDeclaration` 引用；声明才有函数名、`Params` 与 `Code`。RTTI 同段 traits：`refptr<TFunctionDeclaration>`。
- **1:1**：17 个 call 指向 17 个不同声明；每个声明的全局入度也是 1（只被这一个 call 的 `Function` 引用）。
- **Code 根类型**（17 个）：`TIntrinsicCall_3Param` **9**、`TIntrinsicCall_2Param` **7**、`TConstantInteger` **1**（#136 TypeValueEvaluator → 空 `#160`，0 属性，疑 0）。
- **代表映射**：#51→#57 `GameDurationXPEvaluator`；#52→#60 `VictoryLevelXPEvaluator`；#53→#62 `WinstreakMultiplierEvaluator`；#54→#67 `BonusEvaluator`；#55→#73 `TotalXPEvaluator`；#114→#124 `MoralEvaluator`；#115→#128 `CohesionEvaluator`；#116→#132 `DeckValueEvaluator`；#117→#136 `TypeValueEvaluator`；#118→#139 `SupportBonusEvaluator`；#119→#145 `PartialResultEvaluator`；#120→#147 `TotalEvaluator`；#113878→#113894 `RangeIndexColorEvaluator`；#113879→#113899 `AccuracyEvaluator`；#113881→#113904 `AmmoCapacityIndexColorEvaluator`；#113884→#113913 `SpeedEvaluator`；#113890→#113927 `FuelCapacityIndexColorEvaluator`。完整逐槽见附录 A。
- **改法**：换 `Function` 前先核对目标声明的 `Params`（个数/类型/名字）与该 call 的 `EffectiveParams` 是否兼容；原版 17/17、45/45 全对齐，**没有错配样本**。`Function` 与 `EffectiveParams` 是一对（fc_t01/t07）。`Function` 置空 / 指向非声明：无样本、未测。

### 2.4 schema 交叉与取样陷阱

- `schema_reference.json → TFunctionCall`：`objects: 17`；3 个 prop 全 `used 17 / total 17 / fill 1.0`。
- samples：`_ShortDatabaseName: ["13"]` → **STRG 下标**，`n.strings[13]='BinopCall_"[]"'`；`EffectiveParams: ["List[1]","List[2]","List[4]"]` → 这是**列表形状**（不是只有 3 种长度，实际还含 3 和 5）；`Function: ["-> TFunctionDeclaration"]` → 这是**类型提示**，不是具体对象 id。
- `ndf_dictionary.json` 同样把 `_ShortDatabaseName` 写成“内部短名（Descriptor_ 前缀）”，不适用；`EffectiveParams` / `Function` 只有 auto 直译。
- 旧浅层文档 `docs/modules/03-visual.md`、`docs/modules/00-overview.md` 对 `TFunctionCall` / `EffectiveParams` / `Evaluable` **无命中**；`docs/UNIT_SCHEMA.md:377` 只有一行 `TFunctionCall | 17 | 3 | _ShortDatabaseName, EffectiveParams, Function`。

---

## 3. 17 个实例分布

### 3.1 全表（按系统）

#### XP —— 宿主 `#50 TModernWarfarePlayerXPCalculatorDescriptor`（5 call / 13 槽）

| Call | 宿主字段 | Function → 函数名 | Code | EffectiveParams（slot：子类 Name） |
|---:|---|---|---:|---|
| #51 | `GameDurationXPEvaluable` | #57 `GameDurationXPEvaluator` | #74 3Param | 0 `U32 InGameDuration` |
| #52 | `VictoryLevelXPEvaluable` | #60 `VictoryLevelXPEvaluator` | #76 2Param | 0 `U32 InGameDurationXP`；1 `Float InVictoryLevelMultiplier` |
| #53 | `WinstreakMultiplierEvaluable` | #62 `WinstreakMultiplierEvaluator` | #79 3Param | 0 `U32 InWinstreak` |
| #54 | `BonusEvaluable` | #67 `BonusEvaluator` | #81 3Param | 0 `U32 InGameDurationXP`；1 `Float InWinStreakMultiplier`；2 `U32 InPercent`；3 `Bool InTheMoreTheBest` |
| #55 | `TotalXPEvaluable` | #73 `TotalXPEvaluator` | #85 2Param | 0 `U32 InVictoryLevelXP`；1 `U32 InKillsBonusXP`；2 `U32 InCommandPointsBonusXP`；3 `U32 InCasualtiesBonusXP`；4 `Float InTotalXPMultiplier` |

#### 战略自动结算 —— 宿主 `#113 TStrategicMapAutoResolveCalculatorDescriptor`（7 call / 20 槽）

| Call | 宿主字段 | Function → 函数名 | Code | EffectiveParams（slot：子类 Name） |
|---:|---|---|---:|---|
| #114 | `MoralEvaluable` | #124 `MoralEvaluator` | #148 2Param | 0 `I32 FirstBattalionMoral`；1 `I32 SecondBattalionMoral`；2 `I32 MaxBattalionMoral` |
| #115 | `CohesionEvaluable` | #128 `CohesionEvaluator` | #152 2Param | 0 `I32 FirstBattalionCohesion`；1 `I32 SecondBattalionCohesion`；2 `I32 MaxBattalionCohesion` |
| #116 | `DeckValueEvaluable` | #132 `DeckValueEvaluator` | #156 2Param | 0 `I32 FirstBattalionDeckValue`；1 `I32 SecondBattalionDeckValue`；2 `I32 MaxBattalionDeckValue` |
| #117 | `TypeValueEvaluable` | #136 `TypeValueEvaluator` | #160 `TConstantInteger`（空） | 0 `Float FirstBattalionTypeValue`；1 `Float SecondBattalionTypeValue`；2 `Float MaxBattalionTypeValue` |
| #118 | `SupportBonusEvaluable` | #139 `SupportBonusEvaluator` | #164 3Param | 0 `U32 FirstBattalionSupportPawnNumber`；1 `U32 SecondBattalionSupportPawnNumber` |
| #119 | `PartialResultEvaluable` | #145 `PartialResultEvaluator` | #167 2Param | 0 `Float MoralEvaluation`；1 `Float CohesionEvaluation`；2 `Float DeckValueEvaluation`；3 `Float TypeValueEvaluation`；4 `Float SupportBonusEvaluation` |
| #120 | `TotalEvaluable` | #147 `TotalEvaluator` | #173 3Param | 0 `Float PartialEvaluation` |

#### 现代战争 UI 资源 —— 宿主 `#113877 TModernWarfareUnitDescriptorResource`（5 call / 12 槽）

| Call | 宿主字段 | Function → 函数名 | Code | EffectiveParams（slot：子类 Name） |
|---:|---|---|---:|---|
| #113878 | `RangeIndexColorEvaluable` | #113894 `RangeIndexColorEvaluator` | #113930 3Param | 0 `String parAmmoType`；1 `Float parRange` |
| #113879 | `AccuracyEvaluable` | #113899 `AccuracyEvaluator` | #113933 3Param | 0 `String parAmmoType`；1 `Float parHitProbability`；2 `Float parRange`；3 `Float parDispersionAngle` |
| #113881 | `AmmoCapacityIndexColorEvaluable` | #113904 `AmmoCapacityIndexColorEvaluator` | #113940 3Param | 0 `String parAmmoType`；1 `I32 parCapacity` |
| #113884 | `SpeedEvaluable` | #113913 `SpeedEvaluator` | #113951 2Param | 0 `Float parSpeed`；1 `Float parSpeedFakeFactor` |
| #113890 | `FuelCapacityIndexColorEvaluable` | #113927 `FuelCapacityIndexColorEvaluator` | #113972 3Param | 0 `Float parAutonomy`；1 `Float parFuelCapacity` |

### 3.2 尺寸 / 类型 / id 分布

- **ID**：低簇 `51–55`（5，XP）、`114–120`（7，战略）、高簇 `113878–113890`（5，UI）。17 个：`51,52,53,54,55,114,115,116,117,118,119,120,113878,113879,113881,113884,113890`。
- **有效参数长度**：1×3（#51、#53、#120）、2×6（#52、#118、#113878、#113881、#113884、#113890）、3×4（#114–#117）、4×2（#54、#113879）、5×2（#55、#119）。
- **槽位引用数**（EffectiveParams[i] 的元素计数）：slot0 **17**、slot1 **14**、slot2 **8**、slot3 **4**、slot4 **2**。
- **getter 子类**：`TGetFromContext_Float` 20、`TGetFromContext_U32` 11、`TGetFromContext_I32` 10、`TGetFromContext_String` 3、`TGetFromContext_Bool` 1。
- **EffectiveParams getter.Name 重复**：45 个 → 41 个不同 Name；`parAmmoType`×3、`InGameDurationXP`×2、`parRange`×2。
- **Function Code 根类型**：3Param 9（XP 3、战略 2、UI 4）、2Param 7（XP 2、战略 4、UI 1）、TConstantInteger 1（战略 #136→#160）。
- **短名**：`BinopCall_"[]"` ×17（唯一值；STRG 13，被 142 个对象共用）。
- **闭包对象**：宿主 #50 63 / #113 94 / #113877 374；其中本类 5 / 7 / 5。

### 3.3 45 槽逐位对齐（类型 + 名字）

| ExpectedType | 槽数 | 不同 TAlias | getter 类 | 名字完全相同 | 只差大小写 |
|---|---:|---:|---|---:|---:|
| `float` | 20 | 19（`parRange` 被 2 个函数声明） | `TGetFromContext_Float` | 8 | 12 |
| `unsigned` | 11 | 10（`inGameDurationXP` 被 2 个函数声明） | `TGetFromContext_U32` | 0 | 11 |
| `int` | 10 | 10 | `TGetFromContext_I32` | 1 | 9 |
| `estring` | 3 | 1（`parAmmoType` 被 3 个函数声明） | `TGetFromContext_String` | 3 | 0 |
| `bool` | 1 | 1 | `TGetFromContext_Bool` | 0 | 1 |
| **合计** | **45** | **41** | | **12** | **33** |

- **17/17 长度一致**、**45/45 类型一致**、**45/45 lower() 一致**、**0 错配**。
- 45 槽 → 41 个 TAlias 对象：共享出现在 `#77 inGameDurationXP`（2 函数）、`#113931 parAmmoType`（3 函数）、`#113932 parRange`（2 函数）；TAlias 侧详情见 [TAlias 深档](TAlias.md)。
- 45 个 **EffectiveParams getter 对象**与 TAlias 不同：45 个全是独立对象（虽然 Name 会重名，如 `InGameDurationXP` 有 #58、#63 两个不同 getter）。
- getter 的 **Name 与 TAlias 名大小写不一致**是原版常态（如 `InTotalXPMultiplier` ↔ `inTotalXpMultiplier`、`InWinStreakMultiplier` ↔ `inWinStreakMultiplier`、`InVictoryLevelMultiplier` ↔ `inVictoryLevelMultiplier`）；不要“统一”。

### 3.4 共享 / 隔离

- **TFunctionCall 自身 17/17 单父**：每条入边来自宿主的一个字段；没有两个宿主字段共用一个 call。
- **EffectiveParams getter 45/45 单父**：全库没有任何其它对象引用它们；删/改一个 getter 只影响所属 call 的实参。
- **Function 声明 17/17 入度 1**：17 个声明各只被一个 call 引用（没有多 call 共用声明）。
- **下游仍共享**（改声明/叶子会外溢，详见 §7、[TAlias 深档](TAlias.md)）：
  - 3 个 TAlias 跨函数：`#77 inGameDurationXP`（#60/#67）、`#113931 parAmmoType`（Range/Accuracy/AmmoCapacity）、`#113932 parRange`（Range slot1 / Accuracy slot2）。
  - 9 个 `TIntrinsicCall_2Param` 跨函数共享：8 个 `parAmmoType == …` 判断节点（#113979、#114030、#114039、#114089、#114141、#114166、#114189、#114209；Range 与 AmmoCapacity 共用）+ #113982（Artillery）被 3 个函数共用。
  - 常量如 `#160`（空 int，38 父）、`#194`（空 float，19 父）、`#106211`（4，39 父）、`#178`（3，39 父）等全库热共享。
- **宿主是单例**：3 个宿主类各 1 个对象，top-level、0 入边；`#113877` 的 9 个直连 3Param evaluator 与这 5 个 call 共处一个宿主，但那条链不经过本类。

---

## 4. 引用关系

### 4.1 入边：17 条，全部来自 3 个宿主的 17 个字段

| 父类（宿主，唯一实例） | 字段 → call id | 条数 |
|---|---|---:|
| `TModernWarfarePlayerXPCalculatorDescriptor #50` | `GameDurationXPEvaluable`→51、`VictoryLevelXPEvaluable`→52、`WinstreakMultiplierEvaluable`→53、`BonusEvaluable`→54、`TotalXPEvaluable`→55 | 5 |
| `TStrategicMapAutoResolveCalculatorDescriptor #113` | `MoralEvaluable`→114、`CohesionEvaluable`→115、`DeckValueEvaluable`→116、`TypeValueEvaluable`→117、`SupportBonusEvaluable`→118、`PartialResultEvaluable`→119、`TotalEvaluable`→120 | 7 |
| `TModernWarfareUnitDescriptorResource #113877` | `RangeIndexColorEvaluable`→113878、`AccuracyEvaluable`→113879、`AmmoCapacityIndexColorEvaluable`→113881、`SpeedEvaluable`→113884、`FuelCapacityIndexColorEvaluable`→113890 | 5 |

- **全库枚举**（126,019 个对象的所有 ObjectReference / List / MapList / Map 递归）：**除这 17 条外，没有任何入边**；没有 FunctionDeclaration.Code / IntrinsicCall / TAlias / 其它描述符字段引用本类。
- 17/17 每个 call 恰好 1 条入边；17 条入边 → 17 个不同父字段（3 个父对象）。
- 3 个宿主本身都是 top-level、0 入边、每类唯一实例 → NDF 内没有从单位图到这些 call 的路径。

### 4.2 出边：62 条，62 个不同目标

| 字段 | 目标类 | 条数 | 不同目标 | 说明 |
|---|---|---:|---:|---|
| `Function` | `TFunctionDeclaration` | 17 | 17 | 每声明全局入度 1 |
| `EffectiveParams` | `TGetFromContext_Float` | 20 | 20 | 每 getter 全局入度 1 |
| `EffectiveParams` | `TGetFromContext_U32` | 11 | 11 | 同上 |
| `EffectiveParams` | `TGetFromContext_I32` | 10 | 10 | 同上 |
| `EffectiveParams` | `TGetFromContext_String` | 3 | 3 | 同上 |
| `EffectiveParams` | `TGetFromContext_Bool` | 1 | 1 | 同上 |
| **合计** | | **62** | **62** | 无未解析目标 / 无 Unset |

### 4.3 没有嵌套 / 递归

- 17 个 TFunctionCall 全部只被宿主字段引用；**没有任何 TFunctionCall 出现在 Code、EffectiveParams、TIntrinsicCall_* 或 TAlias 的位置**。
- 没有 `TFunctionCall → TFunctionCall` 边；调用图深度 1；声明不调用声明（17 个函数体里只有 2Param/3Param/1Param/常量/TAlias）。
- 因此“函数调用嵌套 / 递归 / 多处调用同一函数”在原版里 0 样本（能否人为构造见 fc_t08）。

### 4.4 T-34-85M 与编辑器可达性

- `Unit_T34_85M #19914` 的 **295 对象闭包**：**0 个 TFunctionCall**、0 个 TFunctionDeclaration、0 个 TAlias。
- `data/editor/project.json`：`TFunctionCall`、`TFunctionDeclaration`、3 个宿主类、`TGetFromContext`、`TAlias`、`TIntrinsicCall_3Param` 的字符串计数 **全 0**（project 只导入 1 个单位 / 206 个 module）。三个宿主也不在其中。
- `core/assemble_model.py` 只有 `clone_unit / clone_module / add_ref / add_unit_module / set_prop / remove_*` 等 op，**没有表达式构造/克隆 op**；`/unit` 当前完全看不到本类。`add_unit_module` 不能挂它（不是模块）。
- 要读/改只能：通用 NDF 表编辑器、`core/ndf_edit.py` 的 `NdfEditor`（`set_scalar` 等），或在 lead 的测试副本/写回通道里做（见 `docs/modules/TEST_PLAN.md`、`EXPERIMENT_LOG.md`）。不要直接改原 `everything.ndfbin`。

---

## 5. 典型样本（XP / 战略 / UI）

> 以下公式均由 `everything.ndfbin` 的 `TFunctionDeclaration.Code` AST 重读；结果类型/求值行为未实测。括号里 `#id` 为对象 id。

### XP（宿主 #50，5 个 call）

1. **#51 → #57 `GameDurationXPEvaluator`**（Code #74 3Param）：`EffectiveParams=[#56 U32 InGameDuration] ↔ Params[0] #75 TAlias inGameDuration:unsigned`。
   `IF((((1 - ((35.0 - inGameDuration) / 35.0)) * 100) > 100)){100}ELSE{((1 - ((35.0 - inGameDuration) / 35.0)) * 100)}`
2. **#52 → #60 `VictoryLevelXPEvaluator`**（Code #76 2Param `*`）：`[#58 U32 InGameDurationXP, #59 Float InVictoryLevelMultiplier] ↔ [#77 inGameDurationXP:unsigned, #78 inVictoryLevelMultiplier:float]`。
   `inGameDurationXP * inVictoryLevelMultiplier`（#77 也是 #67 的 Params[0]，跨函数共享 TAlias）。
3. **#54 → #67 `BonusEvaluator`**（Code #81 3Param；4 参，含唯一的 bool 实参）：
   `[#63 U32 InGameDurationXP, #64 Float InWinStreakMultiplier, #65 U32 InPercent, #66 Bool InTheMoreTheBest] ↔ #77/#82/#83/#84`。
   `IF(InTheMoreTheBest){((inGameDurationXP*inWinStreakMultiplier)/1000.0)*inPercent}ELSE{((inGameDurationXP*inWinStreakMultiplier)/1000.0)*(100-inPercent)}`
4. **#55 → #73 `TotalXPEvaluator`**（Code #85 2Param `*`；5 参，最多）：
   `[#68 U32 InVictoryLevelXP, #69 U32 InKillsBonusXP, #70 U32 InCommandPointsBonusXP, #71 U32 InCasualtiesBonusXP, #72 Float InTotalXPMultiplier] ↔ #86–#90`。
   `((((inVictoryLevelXP+inKillsBonusXP)+inCommandPointsBonusXP)+inCasualtiesBonusXP) * inTotalXpMultiplier)`

### 战略自动结算（宿主 #113，7 个 call）

5. **#114 → #124 `MoralEvaluator`**（Code #148 2Param；除零守卫 #187 在 Param1）：
   `[#121 I32 FirstBattalionMoral, #122 I32 SecondBattalionMoral, #123 I32 MaxBattalionMoral] ↔ #149/#150/#151`。
   `(firstBattalionMoral - secondBattalionMoral) * IF(maxBattalionMoral == 0){0}ELSE{1.0/maxBattalionMoral} * 1`
   （#115 Cohesion、#116 DeckValue 同形；DeckValue 末尾 ×3。）
6. **#119 → #145 `PartialResultEvaluator`**（Code #167 2Param `+` 链；5 参）：
   `[#140–#144 五个 Float：MoralEvaluation、CohesionEvaluation、DeckValueEvaluation、TypeValueEvaluation、SupportBonusEvaluation] ↔ #168–#172`。
   `moralEvaluation+cohesionEvaluation+deckValueEvaluation+typeValueEvaluation+supportBonusEvaluation`
7. **#117 → #136 `TypeValueEvaluator`**（Code **#160 空 TConstantInteger**；3 个死参数）：
   `[#133 Float FirstBattalionTypeValue, #134 Float SecondBattalionTypeValue, #135 Float MaxBattalionTypeValue] ↔ #161/#162/#163`。
   Code 不引用任何别名 → **3 个实参不参与计算**（typeValueEvaluation 疑恒 0；改这三个槽不会改变输出）。
8. **#120 → #147 `TotalEvaluator`**（Code #173 3Param；1 参）：
   `[#146 Float PartialEvaluation] ↔ #174 partialEvaluation`。
   `IF(5 < round(partialEvaluation)){5} ELSE IF(round(partialEvaluation) < -5){-5} ELSE {round(partialEvaluation)}`（1Param #196 raw 37 读作 `round`，推断；clamp −5..5）。

### 现代战争 UI 资源（宿主 #113877，5 个 call）

9. **#113879 → #113899 `AccuracyEvaluator`**（Code #113933 3Param；4 参，唯一 estring+3 float）：
   `[#113895 String parAmmoType, #113896 Float parHitProbability, #113897 Float parRange, #113898 Float parDispersionAngle] ↔ Params [#113931 parAmmoType:estring, #113934 parHitProbability:float, #113932 parRange:float, #113935 parDispersionAngle:float]`。
   `IF(parAmmoType == 'Artillery'){parRange/(parDispersionAngle*100000)}ELSE{parHitProbability*20}`
   —— **parRange 在 slot 2（不是 slot 1）**。
10. **#113884 → #113913 `SpeedEvaluator`**（Code #113951 2Param；2 个 float）：
    `[#113911 Float parSpeed, #113912 Float parSpeedFakeFactor] ↔ [#113952 parSpeed:float, #113953 parSpeedFakeFactor:float]`。
    `(parSpeed / 26.0) / parSpeedFakeFactor`
11. **#113878 → #113894 `RangeIndexColorEvaluator`**（Code #113930，40 个 2Param 的档位链；2 参）：
    `[#113892 String parAmmoType, #113893 Float parRange] ↔ [#113931 parAmmoType:estring, #113932 parRange:float]`。
    9 个 `==` 分 8 条支路（`Canon` | `Autocannon` 合并：Range 代码里是 `(parAmmoType == 'Canon') | (parAmmoType == 'Autocannon')`），每支用 `parRange` 阈值分 0..4 色：例如 `Artillery`: `<30000→0`（要先 `>= 0`）、`<80000→1`、`<100000→2`、`<120000→3`、else→4；`ATGM`: 6500/7000/7500/8000；`SAM`: 7000/8000/9000/10000；`Grenade`: 500/700/900/1200；`Bullet`: 1000/2000/3000/5000；`LAW`: 1000/1500/2000/2500；`Rocket`: 1000/2000/3000/4000；其它 ammoType → 0。
12. **#113890 → #113927 `FuelCapacityIndexColorEvaluator`**（Code #113972；2 个 float）：
    `[#113925 Float parAutonomy, #113926 Float parFuelCapacity] ↔ [#113973 parAutonomy:float, #113974 parFuelCapacity:float]`。
    `parFuelCapacity / parAutonomy` 的 `>=0 & <1→4`、`<2→3`、`<3→2`、`<4→1`、else→空 int #160(0)。

> 另：**#113881 → #113904 `AmmoCapacityIndexColorEvaluator`** 的 `EffectiveParams=[#113902 String parAmmoType, #113903 I32 parCapacity]`，公式按 ammoType 分 8 支、用 `parCapacity` 阈值分 0..4 档（`ATGM|SAM`: 2/4/6/8；`Canon`/`Artillery`: 10/20/30/40；`Autocannon`: 500/1000/2000/3000；`Grenade`: 3/4/5/6；`Bullet`: 500/1000/1500/2000；`LAW`/`Rocket`: 3/4/5/6；else→0）。TAlias 档写“15 个 `<` 阈值”是同一批；完整列表见 TAlias 附录 B 与本类 `function_bindings`。

---

## 6. 怎么用 / 怎么改

### 6.1 读取一个调用（定位路径）

1. **从宿主字段进**：3 个 top-level 单例之一的 `*Evaluable` 字段 → TFunctionCall id（§1.4 表）。
2. 看 `Function` → `TFunctionDeclaration`：`_ShortDatabaseName` 是**真函数名**，`Params` 是形参（TAlias），`Code` 是函数体。
3. 看 `EffectiveParams[i]`：getter 的类（Float/U32/I32/String/Bool）与 `Name`（上下文键），并和 `Params[i]` 的 `ExpectedType`/`_ShortDatabaseName` 对照（原版 45/45 对齐）。
4. 看 Code 里同 id 的 TAlias 叶子（2Param 操作数 / 3Param 条件 / 1Param 参数）如何参与公式；阈值和分支常量在 `TConstantFloat` / `TConstantInteger` / `TConstantWideString` 等叶子。
5. 要改某个具体数值，先判断它属于 **调用接线**（本类三字段）还是 **函数体**（TFunctionDeclaration.Code 里的常量/共享节点）：大多“调数值”应改叶子常量，而不是改 `TFunctionCall`。

### 6.2 按目的改（先选最小改动）

| 目的 | 改哪里 | 注意 / 更安全做法 |
|---|---|---|
| 改阈值/档位/分支返回值 | `TFunctionDeclaration.Code` 里的 TConstantFloat / TConstantInteger / TConstantWideString（或改比较常量） | 这些常量常被多父共享（#160 38 父、#194 19 父、#106211/#178 39 父）；先数父再克隆。不经过 `TFunctionCall` 的字段。 |
| 换一个上下文取值（例如把 `parSpeed` 改读别的键） | 对应 `EffectiveParams[i]` getter 的 `Name` | 先克隆 getter 再换该槽；45 个 getter 单父，只影响该 call（fc_t03）。Name 大小写/键是否存在有风险。 |
| 想硬编码一个值 | 克隆 TConstantFloat/TConstantInteger，替换 `EffectiveParams[i]` | 原版 0 样本；RTTI 元素是 `TEvaluable` 但运行时可能要求 getter（fc_t04）。 |
| 换整个公式 | `Function` 改到另一 `TFunctionDeclaration` | 必须核对目标 `Params` 个数/类型与 `EffectiveParams`；原版没有错配样本（fc_t01/t07）。 |
| 交换两个同类实参 | 交换 `EffectiveParams[i]` / `[j]` | 是否按槽位绑定未知；若按位置，交换会改变结果（fc_t02；TAlias 侧 alias_t03 也测）。 |
| 给函数加一个形参 | `TFunctionDeclaration.Params` 末尾加 TAlias + `TFunctionCall.EffectiveParams` 同位置加同类 getter + Code 用新 TAlias | 两处同长同序同类型；原版 17/17 等长。相关实验 alias_t08 / gfcf_t04（not_run）。 |
| 删除形参 | 两列表同位置删；Code 里一并删叶子 | 同上；没有缺参样本（fc_t05）。 |
| 给 call 改名/贴标签 | 不建议改 `_ShortDatabaseName`；要改就改声明 `_ShortDatabaseName` 或克隆 call 换 STRG 下标 | 共享 STRG 13 有 142 个用户，绝不能直接改它（fc_t06）。 |

### 6.3 增 / 删一个形参（实验性，未验证）

1. 新建 TAlias（`_ShortDatabaseName` 新形参名、`ExpectedType` 取原版五值之一）。
2. 在 `TFunctionDeclaration.Params` 的**末尾**追加（不要插队/重排）。
3. 在 `TFunctionCall.EffectiveParams` 的**同位置**追加匹配类型的 `TGetFromContext_*`，`Name` 与 TAlias 名 lower() 对齐（原版 33/45 是仅大小写不同，所以“一致”指忽略大小写）。
4. 在函数体 `Code` 里新建节点引用新 TAlias（或改已有表达式）；若是删形参，同时去掉 Code 里对应叶子。
5. 保持 `Params.length == EffectiveParams.length`。签名约束/求值器是否真的接受，未测（fc_t05；alias_t08）。

### 6.4 克隆 / 隔离（“只想动一个字段”时）

- **TFunctionCall 本身**：每个只被一个宿主字段引用 → 可原地改 3 个属性而只影响这个字段。若要保留原版或做 A/B，克隆 call + 克隆它引用的 getter，再把宿主字段重指新 call。
- **Function 指向的声明**：虽有 1:1 调用关系，但声明里的 TAlias/2Param/常量可能跨函数共享；要改函数体，克隆 `TFunctionDeclaration`（以及它引用到的共享叶子/别名，必要时整棵表达式），再重指 `TFunctionCall.Function`。
- **克隆 call 后不要忘了重指宿主字段**（否则是白克隆）；**克隆声明后不要忘了重指 Function**。
- 只克隆 call 而共用原声明：改 Function 目标会只影响该 call；但如果改的是原声明本身，就会影响原 call。
- 用 lead 的测试副本/写回通道验证（`docs/modules/TEST_PLAN.md`、`docs/modules/EXPERIMENT_LOG.md`），**不要直接改原 `everything.ndfbin`**。

### 6.5 工具现状

- `/unit`（`core/assemble_model.py`）没有表达式类导入/构造 op；`data/editor/project.json` 0 个本类与 3 个宿主 → 目前**看不到、挂不上**（不是模块）。
- 可用：`core/ndf_edit.py` 的 `NdfEditor`（改已有标量/引用），通用 NDF 表编辑器（`data/editor` 的 84 类之外类）；或 lead 的测试副本脚本（clone object / repoint）。
- 没有专用 evaluator/表达式编辑 UX；`docs/modules/EXPERIMENT_LOG.md` 的写回链路（NDF_Win.dat 重建）可复用。

---

## 7. 坑（pitfalls）

1. **不是模块，也不是单位直属字段**：17 个 TFunctionCall 都不在 `Modules`；T-34-85M 闭包 0 个；`project.json` 0 个；`assemble_model.py` 无表达式 op。不要用 `add_unit_module` 挂它，`/unit` 当前看不到。
2. **`_ShortDatabaseName` 不是函数名**：17/17 是 `BinopCall_"[]"`（STRG 13），124 个 3Param + 1 个 1Param + 17 个本类共用（142 个对象）；3Param 的同名短名实际是 IF。找函数名请看 `Function` → 声明的 `_ShortDatabaseName`（`GameDurationXPEvaluator`…）。
3. **schema_reference 的 samples 是原始下标/形状**：`"13"` 是 STRG 下标（→ `BinopCall_"[]"`）；`"List[1]"` 等是长度形状；`"-> TFunctionDeclaration"` 是类型提示。
4. **TFunctionCall ≠ TFunctionDeclaration**：前者 3 属性 = 模板短名 / 实参表 / 声明引用；后者 3 属性 = 真函数名 / `Params`(TAlias) / `Code`。17:17 一一对应，很容易把两者说反。
5. **TFunctionCall ≠ TIntrinsicCall_2Param/3Param**：后者有 `Intrinsic`、做运算/三目；本类没有 `Intrinsic`，`Function` 指向声明。不要因为短名同为 `BinopCall_"[]"` 就当 IF 节点。
6. **单父 ≠ 下游私有**：每个 call 只有 1 个父字段，但声明内的 TAlias / 2Param 可能跨函数共享（#77、#113931、#113932；#113982 等 9 个 2Param）。改声明/叶子会外溢；要隔离就克隆整条声明链。
7. **45 个 getter 都不同，但 Name 会重复**：`parAmmoType`×3（#113892/#113895/#113902）、`InGameDurationXP`×2（#58/#63）、`parRange`×2（#113893/#113897）。同名不是同一对象；改一个只影响所属 call。
8. **原版 17/17 等长、45/45 类型对齐**（float→Float 20、unsigned→U32 11、int→I32 10、estring→String 3、bool→Bool 1），**没有错配样本**。不要凭直觉换 getter 子类；不要重排（`#113899` 的 parRange 在 slot 2；`#113884` 的除法对 `[0]/[1]` 顺序敏感）。
9. **名字大小写差异是常态**：45/45 lower() 相同，但 12 完全同、33 仅大小写不同（如 `InTotalXPMultiplier` vs `inTotalXpMultiplier`、`InGameDurationXP` vs `inGameDurationXP`、`InWinStreakMultiplier` vs `inWinStreakMultiplier`）。不要盲目统一；绑定是否按名也未测。
10. **`EffectiveParams` 45/45 是 `TGetFromContext_*`**，不是 TAlias、不是常量、不是运算符节点。RTTI 的 `vector<refptr<TEvaluable>>` 理论允许 TConstantFloat 等，但原版 0 样本，是否接受未测（fc_t04）。
11. **不要改 `STRG[13]`**：142 个对象共用；要测短名影响只能克隆 call 后换一个 STRG 下标（fc_t06）。
12. **没有嵌套调用**：17 个 call 全在宿主字段；任何 Code / EffectiveParams / Intrinsic 树里都没有本类，也没有 TFunctionCall→TFunctionCall 边（fc_t08 才能试嵌套）。
13. **17 个声明入度都是 1**，但这不证明“禁止共用”：没有两个 call 指向同一声明 / 错配的样本；多种未知状态别当原版规律。
14. **3 个宿主是 top-level 单例、0 入边**：从 T-34 单位图下钻不到；必须按类/固定 id 找。
15. **XP 宿主 #50 的 11 个 `XPMultiplier*` Float32 不在本类引用图里**（宿主直接标量）；不要假设改它们会改 evaluator 输出（可能由引擎填上下文，未证）。
16. **TypeValueEvaluator #136 的 3 个 float 形参是死参数**：Code #160 空 TConstantInteger，无任何别名叶子 → #117 的 3 个 getter（#133/#134/#135）不参与计算，TypeValueEvaluation 疑恒 0。别拿它做参数绑定实验。
17. **有效实参 getter 都是 `[Name, Variability]`、没有 `_ShortDatabaseName`**（45/45；Variability=TRAN[29] System）。别与 UI 里 9 个直连 getter（有 SDN）混淆。
18. **17 个 call 都 `top=False`**；top-level 的是 3 个宿主（每类 1 个）。schema_reference `objects=17` 不要与 top-level 混淆。
19. **没有声明返回类型**：`TFunctionDeclaration` 只有 3 属性（无 `ReturnType`）；返回类型由 Code/宿主隐式决定。换成不同返回类型的声明是否报错未知（fc_t07）。
20. **空 #160 / #194 不是坏引用**：`#160` 是空 TConstantInteger（0 属性，疑 0；38 父）、`#194` 空 TConstantFloat（19 父）；`#136.Code=#160` 与多处 0 档分支都用它们。别在共享原件上补 Value。

---

## 8. 证据与来源

### 8.1 数据 / RTTI 证据（本次只读复核）

- `schema_reference.json → TFunctionCall`：`objects=17`；3 个 prop 全 `used 17/17`、`fill 1.0`：`_ShortDatabaseName`（TableString；samples `['13']`）、`EffectiveParams`（List；samples `['List[1]','List[2]','List[4]']`）、`Function`（ObjectReference；samples `['-> TFunctionDeclaration']`）。13 是 STRG 下标；另外两个 sample 是形状/类型提示。
- 只读重解析 `data/ndf/everything.ndfbin`（126,019 对象 / 375 类）：TFunctionCall `class_id=16`；prop_id **126** `_ShortDatabaseName`、**127** `EffectiveParams`、**128** `Function`；17 个对象全部恰好这 3 属性、顺序固定 `[_ShortDatabaseName, EffectiveParams, Function]`；0 个 `ClassNameForDebug`；30,258 个 top 对象中 0 个本类。
- 17 个 id：`51, 52, 53, 54, 55, 114, 115, 116, 117, 118, 119, 120, 113878, 113879, 113881, 113884, 113890`。
- 入边 17 条，17/17 恰 1 父（宿主导）：#50 5 条、#113 7 条、#113877 5 条（字段→id 见 §4.1）；全库枚举所有对象的所有 List/MapList/Map/ObjectReference，再无其它入边。
- 3 个宿主都是本类唯一实例（各 1 个）、top-level、0 入边：#50 16 属性（5 call + 11 `XPMultiplier*` Float32）、#113 7 属性全为 call、#113877 32 属性（5 call + 9 直连 3Param evaluator + 4 fake factor + 12 LocalisationHash token + 2 MapList）。从宿主 BFS 的闭包 63 / 94 / 374 个对象（其中 TFunctionCall 5 / 7 / 5）。
- 出边 62 = `Function` 17 + `EffectiveParams` 45；62 个不同目标（17 个 TFunctionDeclaration + 45 个 TGetFromContext_*）；每个目标全局入度都是 1。
- 45 个 EffectiveParams getter 的类：Float 20 / U32 11 / I32 10 / String 3 / Bool 1；45/45 恰好 `{Name, Variability}` 两属性（无 `_ShortDatabaseName`），Variability 45/45 = `TRAN[29] System`；getter.Name 有 **41** 个不同值（parAmmoType×3：#113892/#113895/#113902；InGameDurationXP×2：#58/#63；parRange×2：#113893/#113897）。
- 长度：1×3、2×6、3×4、4×2、5×2；EffectiveParams 槽 0..4 引用数 17/14/8/4/2；17/17 与声明 Params 等长；45/45 类型对应；45/45 名字 lower() 相同（exact 12 / case-only 33 / mismatch 0）。按类型：float 20 槽/19 别名/8 exact、unsigned 11/10/0、int 10/10/1、estring 3/1/3、bool 1/1/0。
- 17 个声明与 17 个 call 1:1：57 / 60 / 62 / 67 / 73 / 124 / 128 / 132 / 136 / 139 / 145 / 147 / 113894 / 113899 / 113904 / 113913 / 113927；声明的 `_ShortDatabaseName` 是真函数名，本类全是 `BinopCall_"[]"`；Code 根类型 3Param 9 / 2Param 7 / TConstantInteger 1（#136→#160）。
- 同批 [TFunctionDeclaration 深档](TFunctionDeclaration.md) 交叉核对一致：17 个声明各恰 1 条入边（均来自 `TFunctionCall.Function`，1:1）；`Params` 45 槽与 `EffectiveParams` 45 条逐位 45/45 对齐；Code 根 9/7/1；没有任何 TFunctionCall 嵌在 Code 树里。
- 没有嵌套/递归：全库没有 TFunctionCall 的入边来自 `TFunctionDeclaration.Code`、`TIntrinsicCall_*`、`TAlias` 或其它；17 条入边全来自 3 个宿主字段；17 个声明也各只有 1 个调用者。
- 共享：TFunctionCall 17/17 单父；45 个 getter 45/45 单父；声明各入度 1。下游共享（TAlias 档）：#77 被 2 个函数声明、#113931 被 3、#113932 被 2；9 个 2Param 跨函数共享（#113982 被 3 函数用）。
- T-34-85M #19914 的 295 对象闭包 0 个 TFunctionCall（也 0 个 TAlias / TFunctionDeclaration）；`data/editor/project.json` 中 TFunctionCall、TFunctionDeclaration、3 宿主类、TGetFromContext、TAlias、TIntrinsicCall_3Param 字符串计数全 0；`core/assemble_model.py` 无表达式 op。
- RTTI：`re_rtti.txt:14109 TFunctionCall@Evaluable@Eugen`；同段 :14107 TAlias、:14108 TFunctionDeclaration、:14110–14113 TIntrinsicCall_1/2/3/NParam；:14086–14090 的 `TPropertyTraits<refptr<TFunctionDeclaration>>` 与 `TPropertyTraits<TContiguousVectorWithInSituStorage<refptr<TEvaluable>, $03 …>>`；:14259–14260 的 `TPropertyFastAndDumbReadWriteField<…>` 同形 traits（归属推断：RTTI 无字段名）。
- STRG 共享：`n.strings[13]='BinopCall_"[]"'` 被 142 个对象当 `_ShortDatabaseName` 用：TIntrinsicCall_3Param 124 + TFunctionCall 17 + TIntrinsicCall_1Param 1。
- pre-restore 副本 `archive/builds/pre-restore/everything_live.ndfbin` 也 17 个、同 id 集、同属性值（逐对象规范化比较 0 diff）；旧审计 `archive/shelved/bigmek_data/schema/component_audit.json`：TFunctionCall count 17、prop_count 3、sample_ids [51,52,53,54]、missing_props [EffectiveParams, Function]（旧词典没释义，不等于缺样本）。
- 旧浅层：`docs/UNIT_SCHEMA.md:377` `TFunctionCall | 17 | 3 | _ShortDatabaseName, EffectiveParams, Function`；`:499` #50 行、`:501` #113 行、`:569` #113877 行；`docs/modules/03-visual.md`、`docs/modules/00-overview.md`、`docs/UNIT_AUTHORING_GUIDE.md`、`docs/SCRIPTING.md`、`docs/SCRIPT_DSL.md` 对 TFunctionCall / EffectiveParams / Evaluable 无命中。
- `rd_mod` 旁证：`archive/research/rd_mod-src/development/tools/audit/build.py:69` 注释称这些 evaluator 树为 “HUD lookup expression trees”，`:79` 对 `(113884, 113887, 113888)` 做闭包跟踪；只说明 #113877 的表达式树在 rd_mod 被当 HUD 查询表达式保留/使用，非官方文档。
- 样本公式已用 AST 重读复核（§5）：例如 `#113884` 的 Code #113951 = `(parSpeed/26.0)/parSpeedFakeFactor`；`#113899` = `IF(parAmmoType=='Artillery'){parRange/(parDispersionAngle*100000)}ELSE{parHitProbability*20}`；`#113927` = `parFuelCapacity/parAutonomy` 的 4..0 反向分档。
- 社区/web：docs 与 archive/research 的 grep 对 TFunctionCall / EffectiveParams 无技术说明；4 组 web_search 无相关文档（仅 moddingSuite、tree-sitter-ndf、一个中文工具页提到字段名/通用资料），详见 sources。

### 8.2 来源清单

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段与验收标准）
- `data/reports/schema_reference.json → TFunctionCall`（objects=17；3 属性 17/17；samples 13 / List[1]… / -> TFunctionDeclaration）
- `data/ndf/everything.ndfbin`（126,019 对象 / 375 类；class_id=16，prop_id 126–128）；`data/reports/ndf_dictionary.json`、`schema_classes.json`
- `docs/UNIT_SCHEMA.md:377, :499, :501, :569`；`docs/NDF_DATA_GRAMMAR.md:39–69`（对象/value 类型、TableString=STRG 下标、ObjectReference 弱类型、严格 schema）
- [TAlias 深档](TAlias.md) / `TAlias.json`（`function_bindings` 17×45 槽；Params↔EffectiveParams 对齐、共享、3 个死形参）
- [TGetFromContext_Float 深档](TGetFromContext_Float.md) / `.json`（29 getter、20 个 EffectiveParams 槽位、Name/Variability、9 个直连 getter 的对照）
- [TIntrinsicCall_2Param 深档](TIntrinsicCall_2Param.md) / `.json`、[TIntrinsicCall_3Param 深档](TIntrinsicCall_3Param.md) / `.json`（17 函数公式、Code 根 9/7/1、BinopCall 短名与 Intrinsic 读法）
- [TFunctionDeclaration 深档](TFunctionDeclaration.md) / `.json`（同批：17 个声明、`Params` 45 槽、Code 根 9/7/1、被 `TFunctionCall.Function` 17 条 1:1 引用；与本档计数交叉核对一致）
- [TConstantInteger 深档](TConstantInteger.md) / `.json`、[TConstantFloat 深档](TConstantFloat.md)（空 #160 的上下文；#136 Code=#160；共享阈值）
- `archive/shelved/reverse_engineering/re_rtti.txt:14086–14090, 14107–14113, 14259–14260`（TFunctionCall@Evaluable@Eugen 与 refptr traits）
- `archive/research/rd_mod-src/development/tools/audit/build.py:69–79`（'HUD lookup expression trees' 注释；descend 113884/113887/113888）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd:1068–1072`、`XJU9_KJ2000_CHI.unit.wsd:1020–1024`（只出现 `EvaluableIntrinsics/ToVector` 的 TIntrinsicCall_NParam 文本，不是 TFunctionCall）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md` 与 `parameters/*.md` 全量 grep：无 TFunctionCall/EffectiveParams/Evaluable；`archive/research/rd_mod-src/development/docs/*.md` 全量 grep：无 TFunctionCall/TFunctionDeclaration/Evaluable 说明
- `archive/shelved/bigmek_data/schema/component_audit.json`（count 17、prop_count 3、sample_ids 51–54）；`archive/builds/pre-restore/everything_live.ndfbin`（同 17 id、属性逐项一致）
- web_search 2026-12-21：`Wargame Red Dragon NDF TFunctionCall EffectiveParams`、`Wargame Red Dragon "Evaluable" modding TFunctionDeclaration`、`Eugen NDF "TFunctionCall" "TFunctionDeclaration"`、`Wargame Red Dragon "parRange" "parCapacity" Evaluable` → 无相关技术文档；只命中 [moddingSuite](https://github.com/is-consulting/moddingSuite)、[tree-sitter-ndf](https://github.com/Ulibos/tree-sitter-ndf)、[中文工具页](https://www.cr173.com/soft/83311.html) 与通用游戏资料
- `docs/modules/DEEP_COVERAGE.md`、`data/modules/deep_state.json`（TFunctionCall researching，batch19，count 17，group other）
- 旧浅层：`docs/modules/03-visual.md`、`docs/modules/00-overview.md`（grep 无命中）；`docs/UNIT_AUTHORING_GUIDE.md`（读/查过，无本类）

---

## 9. 实验规格（全部 `not_run`）

> 由 lead 的统一测试通道在**测试副本**执行；本子 Agent 未启动游戏、未改 NDF。每条只动一处。详细 `result` 判别见 JSON `tests`。

| id | what（只动一处） | 判别（result 摘要） |
|---|---|---|
| `fc_t01_function_pointer_selects_body` | 只把 `#113884.Function` 由 `#113913` SpeedEvaluator 改为 `#113927` FuelCapacityIndexColorEvaluator（均 2 个 float 形参）；EffectiveParams 不变。看 SpeedEvaluable。 | 速度变燃料比值/异常 → Function 决定函数体；完全不变 → 另有选择机制；报错 → 按旧名查上下文失败。 |
| `fc_t02_effective_params_slot_order` | 只交换 `#113884.EffectiveParams[0]/[1]`（#113911 parSpeed ↔ #113912 parSpeedFakeFactor），不动 Params/Code/Function。 | 变 → 实参按槽位对齐（禁止重排）；不变 → 按名/引用匹配。与 gfcf_t03 互补。 |
| `fc_t03_getter_name_is_context_key` | 只把 `#113911.Name` 由 `parSpeed` 改成合法键 `parFuelCapacity`；不动其余。 | 值变 → getter.Name 是上下文查键；归零/报错 → 缺省行为；不变 → 不按 getter.Name。 |
| `fc_t04_effective_param_constant` | 克隆 TConstantFloat 设 Value=26.0，只把 `#113884.EffectiveParams[0]` 换成它。 | 速度变 `(26/26)/parSpeedFakeFactor`（factor=2 → 0.5）→ 接受任意 TEvaluable；失败 → 必须 getter。 |
| `fc_t05_arity_mismatch` | 只删 `#113884.EffectiveParams[1]`（1 实参对 2 形参），加载看 Speed/日志。先备份。 | 加载拒绝/崩溃/字段空 → 严格等长；仍可求值 → 宽松。原版 17/17 等长无错配样本。 |
| `fc_t06_shortdbname_metadata` | 克隆 #51，只把克隆的 `_ShortDatabaseName` 换一个 STRG 下标（如 `GameDurationXPEvaluator`；**不动 STRG[13]**），宿主字段重指克隆。 | 一致 → 只是模板标签；不一致/报错 → 短名参与查找。 |
| `fc_t07_parameter_type_mismatch` | 只把 `#113884.Function` 由 #113913（2 float）改成 #113894（estring+float，2 参）；EffectiveParams 仍是两个 Float getter。 | 报错 → 有参数类型校验；仍可数值化 → 不严格检查。原版 0 错配样本。 |
| `fc_t08_nested_call_in_code` | 克隆 #51 为 #51c，把 `#60` 的 Code `#76.Param0` 由 TAlias #77 改成 #51c（保留 #78）。比较 VictoryLevel 输出。 | 值变（如 d=60 → 100 参与乘积）→ Code 内可嵌套 call；报错/仍读别名 → 不能嵌套。 |

> 关联的既有测试（TAlias / TGetFromContext_Float / Intrinsic / TFunctionDeclaration 档）：`alias_t01/t03/t04/t08`、`gfcf_t03/t04/t05/t08`、`fndecl_t02_params_slot_alignment`（Accuracy 的同型 slot 交换）、`fndecl_t06_call_reuse_declaration`（#53.Function→#57 测调用复用声明）等；本类测试侧重 `Function` 指针与 `EffectiveParams` 槽位/类型。

---

## 10. 未决问题

1. **运行时绑定依据**：`EffectiveParams` 与 `TFunctionDeclaration.Params` 是按对象引用、槽位下标，还是 getter.Name / TAlias._ShortDatabaseName 字符串绑定？原版 45/45 对齐，静态分不出（fc_t02/t03；另见 alias_t01/t03/t04、gfcf_t03）。
2. **`EffectiveParams` 的元素类型限制**：必须 `TGetFromContext_*`，还是任何 `TEvaluable`（RTTI 是 `vector<refptr<TEvaluable>>`）都行？原版 45/45 getter，0 常量/TAlias/运算节点（fc_t04）。
3. **实参个数**：必须与 `Params` 等长吗？17/17 等长、45/45 对齐，无缺参/多参样本；删/加一个会怎样（fc_t05）。
4. **类型校验**：运行时是否校验 `ExpectedType` / getter 子类？45/45 全对齐，0 错配样本（fc_t07 / alias_t02）。
5. **返回类型**：`TFunctionDeclaration` 只有 3 属性、无 `ReturnType`；结果类型由 Code 根推断、宿主字段决定，还是 Evaluable 动态返回？类型不匹配会怎样未知。
6. **上下文值从哪来、何时求值**：三个宿主 top-level 单例、0 入边；战后 XP 结算 / 战略地图自动结算 / HUD 面板刷新各自何时填上下文？Host #113877 的 HUD 用途只有 rd_mod 注释旁证，未在游戏验证。
7. **`_ShortDatabaseName = BinopCall_"[]"` 的意义**：124 个 3Param 也是这个名字且实际是 IF，它只像编译模板标签；运行时是否读取？fc_t06。
8. **为何 1:1 且无复用**：17 个 call ↔ 17 个声明恰好一一对应；两个 call 共用一个声明是否被允许？改共享有何后果？（另见 fndecl_t06_call_reuse_declaration）
9. **为何 0 嵌套**：没有任何 TFunctionCall 在 Code/EffectiveParams 里，是编译器限制、作者未用，还是 Evaluable 基础规则不允许？fc_t08。
10. **TypeValueEvaluator #136 的 3 个死形参**：Code=空 int #160，是有意让 typeValueEvaluation 恒 0，还是占位？改输入/改 Code 会怎样？
11. **“effective” 的含义**：是否存在未求值/默认实参机制？TFunctionDeclaration 没有默认值字段，call 也只有这一组实参。
12. **求值顺序/缓存/短路**：实参是否 eager、按序、每次重算、结果是否缓存？getter 本身无副作用，未测。
13. **Variability=System**：45/45 实参 getter 都是 `TRAN[29] System`；它是否参与取值/校验？与 TGetFromContext_Float 深档的 9 个直连 getter 的 Variability 是否同义？
14. **名字大小写**：33/45 只差大小写；引擎查找是否大小写不敏感/规范化？
15. **其它 .ndfbin / 版本**：本次全量 `everything.ndfbin`；pre-restore 副本同 17 个；其它文件未查。
16. **宿主字段是否全部实际生效**：17 个宿主字段是否都影响游戏显示/数值（有些可能弃用）？XP 公式是否真结算 XP、HUD 字段是否真显示，未实测。

---

## 附录 A · 17 个调用 × 45 槽逐位绑定

| Call | 宿主.字段 | Function（声明） | Code | slot | TAlias（id 名:ExpectedType） | EffectiveParams（id 类 Name） |
|---:|---|---|---:|---:|---|---|
| #51 | `#50.GameDurationXPEvaluable` | #57 `GameDurationXPEvaluator` | #74 TIntrinsicCall_3Param | 0 | #75 `inGameDuration`:unsigned | #56 `TGetFromContext_U32` `InGameDuration` |
| #52 | `#50.VictoryLevelXPEvaluable` | #60 `VictoryLevelXPEvaluator` | #76 TIntrinsicCall_2Param | 0 | #77 `inGameDurationXP`:unsigned | #58 `TGetFromContext_U32` `InGameDurationXP` |
| #52 | `#50.VictoryLevelXPEvaluable` | #60 `VictoryLevelXPEvaluator` | #76 TIntrinsicCall_2Param | 1 | #78 `inVictoryLevelMultiplier`:float | #59 `TGetFromContext_Float` `InVictoryLevelMultiplier` |
| #53 | `#50.WinstreakMultiplierEvaluable` | #62 `WinstreakMultiplierEvaluator` | #79 TIntrinsicCall_3Param | 0 | #80 `inWinstreak`:unsigned | #61 `TGetFromContext_U32` `InWinstreak` |
| #54 | `#50.BonusEvaluable` | #67 `BonusEvaluator` | #81 TIntrinsicCall_3Param | 0 | #77 `inGameDurationXP`:unsigned | #63 `TGetFromContext_U32` `InGameDurationXP` |
| #54 | `#50.BonusEvaluable` | #67 `BonusEvaluator` | #81 TIntrinsicCall_3Param | 1 | #82 `inWinStreakMultiplier`:float | #64 `TGetFromContext_Float` `InWinStreakMultiplier` |
| #54 | `#50.BonusEvaluable` | #67 `BonusEvaluator` | #81 TIntrinsicCall_3Param | 2 | #83 `inPercent`:unsigned | #65 `TGetFromContext_U32` `InPercent` |
| #54 | `#50.BonusEvaluable` | #67 `BonusEvaluator` | #81 TIntrinsicCall_3Param | 3 | #84 `inTheMoreTheBest`:bool | #66 `TGetFromContext_Bool` `InTheMoreTheBest` |
| #55 | `#50.TotalXPEvaluable` | #73 `TotalXPEvaluator` | #85 TIntrinsicCall_2Param | 0 | #86 `inVictoryLevelXP`:unsigned | #68 `TGetFromContext_U32` `InVictoryLevelXP` |
| #55 | `#50.TotalXPEvaluable` | #73 `TotalXPEvaluator` | #85 TIntrinsicCall_2Param | 1 | #87 `inKillsBonusXP`:unsigned | #69 `TGetFromContext_U32` `InKillsBonusXP` |
| #55 | `#50.TotalXPEvaluable` | #73 `TotalXPEvaluator` | #85 TIntrinsicCall_2Param | 2 | #88 `inCommandPointsBonusXP`:unsigned | #70 `TGetFromContext_U32` `InCommandPointsBonusXP` |
| #55 | `#50.TotalXPEvaluable` | #73 `TotalXPEvaluator` | #85 TIntrinsicCall_2Param | 3 | #89 `inCasualtiesBonusXP`:unsigned | #71 `TGetFromContext_U32` `InCasualtiesBonusXP` |
| #55 | `#50.TotalXPEvaluable` | #73 `TotalXPEvaluator` | #85 TIntrinsicCall_2Param | 4 | #90 `inTotalXpMultiplier`:float | #72 `TGetFromContext_Float` `InTotalXPMultiplier` |
| #114 | `#113.MoralEvaluable` | #124 `MoralEvaluator` | #148 TIntrinsicCall_2Param | 0 | #149 `firstBattalionMoral`:int | #121 `TGetFromContext_I32` `FirstBattalionMoral` |
| #114 | `#113.MoralEvaluable` | #124 `MoralEvaluator` | #148 TIntrinsicCall_2Param | 1 | #150 `secondBattalionMoral`:int | #122 `TGetFromContext_I32` `SecondBattalionMoral` |
| #114 | `#113.MoralEvaluable` | #124 `MoralEvaluator` | #148 TIntrinsicCall_2Param | 2 | #151 `maxBattalionMoral`:int | #123 `TGetFromContext_I32` `MaxBattalionMoral` |
| #115 | `#113.CohesionEvaluable` | #128 `CohesionEvaluator` | #152 TIntrinsicCall_2Param | 0 | #153 `firstBattalionCohesion`:int | #125 `TGetFromContext_I32` `FirstBattalionCohesion` |
| #115 | `#113.CohesionEvaluable` | #128 `CohesionEvaluator` | #152 TIntrinsicCall_2Param | 1 | #154 `secondBattalionCohesion`:int | #126 `TGetFromContext_I32` `SecondBattalionCohesion` |
| #115 | `#113.CohesionEvaluable` | #128 `CohesionEvaluator` | #152 TIntrinsicCall_2Param | 2 | #155 `maxBattalionCohesion`:int | #127 `TGetFromContext_I32` `MaxBattalionCohesion` |
| #116 | `#113.DeckValueEvaluable` | #132 `DeckValueEvaluator` | #156 TIntrinsicCall_2Param | 0 | #157 `firstBattalionDeckValue`:int | #129 `TGetFromContext_I32` `FirstBattalionDeckValue` |
| #116 | `#113.DeckValueEvaluable` | #132 `DeckValueEvaluator` | #156 TIntrinsicCall_2Param | 1 | #158 `secondBattalionDeckValue`:int | #130 `TGetFromContext_I32` `SecondBattalionDeckValue` |
| #116 | `#113.DeckValueEvaluable` | #132 `DeckValueEvaluator` | #156 TIntrinsicCall_2Param | 2 | #159 `maxBattalionDeckValue`:int | #131 `TGetFromContext_I32` `MaxBattalionDeckValue` |
| #117 | `#113.TypeValueEvaluable` | #136 `TypeValueEvaluator` | #160 TConstantInteger | 0 | #161 `firstBattalionTypeValue`:float | #133 `TGetFromContext_Float` `FirstBattalionTypeValue` |
| #117 | `#113.TypeValueEvaluable` | #136 `TypeValueEvaluator` | #160 TConstantInteger | 1 | #162 `secondBattalionTypeValue`:float | #134 `TGetFromContext_Float` `SecondBattalionTypeValue` |
| #117 | `#113.TypeValueEvaluable` | #136 `TypeValueEvaluator` | #160 TConstantInteger | 2 | #163 `maxBattalionTypeValue`:float | #135 `TGetFromContext_Float` `MaxBattalionTypeValue` |
| #118 | `#113.SupportBonusEvaluable` | #139 `SupportBonusEvaluator` | #164 TIntrinsicCall_3Param | 0 | #165 `firstBattalionSupportPawnNumber`:unsigned | #137 `TGetFromContext_U32` `FirstBattalionSupportPawnNumber` |
| #118 | `#113.SupportBonusEvaluable` | #139 `SupportBonusEvaluator` | #164 TIntrinsicCall_3Param | 1 | #166 `secondBattalionSupportPawnNumber`:unsigned | #138 `TGetFromContext_U32` `SecondBattalionSupportPawnNumber` |
| #119 | `#113.PartialResultEvaluable` | #145 `PartialResultEvaluator` | #167 TIntrinsicCall_2Param | 0 | #168 `moralEvaluation`:float | #140 `TGetFromContext_Float` `MoralEvaluation` |
| #119 | `#113.PartialResultEvaluable` | #145 `PartialResultEvaluator` | #167 TIntrinsicCall_2Param | 1 | #169 `cohesionEvaluation`:float | #141 `TGetFromContext_Float` `CohesionEvaluation` |
| #119 | `#113.PartialResultEvaluable` | #145 `PartialResultEvaluator` | #167 TIntrinsicCall_2Param | 2 | #170 `deckValueEvaluation`:float | #142 `TGetFromContext_Float` `DeckValueEvaluation` |
| #119 | `#113.PartialResultEvaluable` | #145 `PartialResultEvaluator` | #167 TIntrinsicCall_2Param | 3 | #171 `typeValueEvaluation`:float | #143 `TGetFromContext_Float` `TypeValueEvaluation` |
| #119 | `#113.PartialResultEvaluable` | #145 `PartialResultEvaluator` | #167 TIntrinsicCall_2Param | 4 | #172 `supportBonusEvaluation`:float | #144 `TGetFromContext_Float` `SupportBonusEvaluation` |
| #120 | `#113.TotalEvaluable` | #147 `TotalEvaluator` | #173 TIntrinsicCall_3Param | 0 | #174 `partialEvaluation`:float | #146 `TGetFromContext_Float` `PartialEvaluation` |
| #113878 | `#113877.RangeIndexColorEvaluable` | #113894 `RangeIndexColorEvaluator` | #113930 TIntrinsicCall_3Param | 0 | #113931 `parAmmoType`:estring | #113892 `TGetFromContext_String` `parAmmoType` |
| #113878 | `#113877.RangeIndexColorEvaluable` | #113894 `RangeIndexColorEvaluator` | #113930 TIntrinsicCall_3Param | 1 | #113932 `parRange`:float | #113893 `TGetFromContext_Float` `parRange` |
| #113879 | `#113877.AccuracyEvaluable` | #113899 `AccuracyEvaluator` | #113933 TIntrinsicCall_3Param | 0 | #113931 `parAmmoType`:estring | #113895 `TGetFromContext_String` `parAmmoType` |
| #113879 | `#113877.AccuracyEvaluable` | #113899 `AccuracyEvaluator` | #113933 TIntrinsicCall_3Param | 1 | #113934 `parHitProbability`:float | #113896 `TGetFromContext_Float` `parHitProbability` |
| #113879 | `#113877.AccuracyEvaluable` | #113899 `AccuracyEvaluator` | #113933 TIntrinsicCall_3Param | 2 | #113932 `parRange`:float | #113897 `TGetFromContext_Float` `parRange` |
| #113879 | `#113877.AccuracyEvaluable` | #113899 `AccuracyEvaluator` | #113933 TIntrinsicCall_3Param | 3 | #113935 `parDispersionAngle`:float | #113898 `TGetFromContext_Float` `parDispersionAngle` |
| #113881 | `#113877.AmmoCapacityIndexColorEvaluable` | #113904 `AmmoCapacityIndexColorEvaluator` | #113940 TIntrinsicCall_3Param | 0 | #113931 `parAmmoType`:estring | #113902 `TGetFromContext_String` `parAmmoType` |
| #113881 | `#113877.AmmoCapacityIndexColorEvaluable` | #113904 `AmmoCapacityIndexColorEvaluator` | #113940 TIntrinsicCall_3Param | 1 | #113941 `parCapacity`:int | #113903 `TGetFromContext_I32` `parCapacity` |
| #113884 | `#113877.SpeedEvaluable` | #113913 `SpeedEvaluator` | #113951 TIntrinsicCall_2Param | 0 | #113952 `parSpeed`:float | #113911 `TGetFromContext_Float` `parSpeed` |
| #113884 | `#113877.SpeedEvaluable` | #113913 `SpeedEvaluator` | #113951 TIntrinsicCall_2Param | 1 | #113953 `parSpeedFakeFactor`:float | #113912 `TGetFromContext_Float` `parSpeedFakeFactor` |
| #113890 | `#113877.FuelCapacityIndexColorEvaluable` | #113927 `FuelCapacityIndexColorEvaluator` | #113972 TIntrinsicCall_3Param | 0 | #113973 `parAutonomy`:float | #113925 `TGetFromContext_Float` `parAutonomy` |
| #113890 | `#113877.FuelCapacityIndexColorEvaluable` | #113927 `FuelCapacityIndexColorEvaluator` | #113972 TIntrinsicCall_3Param | 1 | #113974 `parFuelCapacity`:float | #113926 `TGetFromContext_Float` `parFuelCapacity` |

## 附录 B · 只读复现

```python
import sys, collections
sys.path.insert(0, r"core")
import ndf

n = ndf.load(r"data\ndf\everything.ndfbin")
cls = n.classes
pn = {p.id: p.name for p in n.properties}
by = {o.id: o for o in n.objects}
FC = [o for o in n.objects if cls[o.class_id] == "TFunctionCall"]
assert len(FC) == 17
FCid = {x.id for x in FC}

def sval(v):
    return n.strings[v.value] if v.type == ndf.T_TABLESTRING else v.text()

def walk(v, path, out):
    if v.type == ndf.T_OBJECTREF:
        out.append((v.value[0], path))
    elif v.type == ndf.T_LIST:
        for i, x in enumerate(v.items or []):
            walk(x, "%s[%d]" % (path, i), out)
    elif v.type == ndf.T_MAPLIST:
        for k, x in (v.items or []):
            walk(x, "%s.%s" % (path, sval(k)), out)
    elif v.type == ndf.T_MAP:
        walk(v.items[1], path, out)

def refs(o):
    out = []
    for pid, v in o.props:
        walk(v, pn.get(pid, "?"), out)
    return out

# 入边：应只有 17 条，来自 3 个宿主字段
in_e = []
for o in n.objects:
    for tid, path in refs(o):
        if tid in FCid:
            in_e.append((o.id, cls[o.class_id], path, tid))
print("in", len(in_e), collections.Counter((c, p) for _, c, p, _ in in_e))

# 每个 call 与声明 Params 等长；逐槽打印 TAlias 与等效 getter
for x in FC:
    p = {pn[pid]: v for pid, v in x.props}
    eps = p["EffectiveParams"].items
    fd = by[p["Function"].value[0]]
    fp = {pn[pid]: v for pid, v in fd.props}
    assert len(eps) == len(fp["Params"].items), x.id
    for e, a in zip(eps, fp["Params"].items):
        ao = by[a.value[0]]
        an = sval(next(v for k, v in ao.props if pn[k] == "_ShortDatabaseName"))
        et = sval(next(v for k, v in ao.props if pn[k] == "ExpectedType"))
        eo = by[e.value[0]]
        en = sval(next(v for k, v in eo.props if pn[k] == "Name"))
        print(x.id, fd.id, sval(fp["_ShortDatabaseName"]), an, et, cls[eo.class_id], en)
print("ok: 17 calls / 45 slots checked")
```
