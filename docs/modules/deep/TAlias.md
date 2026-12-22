# TAlias · 求值参数别名（深度档案）

> 状态：`needs_test`（静态数据 + 文档/RTTI 研究完成，未进游戏） · 置信度：**确定（结构 / 计数 / 引用拓扑）** · 作者：`deep-alias` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读解析 + `data/reports/schema_reference.json` + `data/reports/ndf_dictionary.json` + 仓库文档 + RTTI。
> **没有启动游戏；下文 tests 全部是待执行实验规格（not_run）。**
> 配套 JSON：[`data/modules/deep/TAlias.json`](../../../data/modules/deep/TAlias.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`。

---

## 0. 一句话

`Eugen::Evaluable` 求值函数（`TFunctionDeclaration`）的**具名形参**：`_ShortDatabaseName` 是形参名（`parRange`、`inGameDuration`…），`ExpectedType` 是逻辑类型标签（`float` / `int` / `unsigned` / `bool` / `estring`）；同一个对象同时又是函数体表达式树里的**叶子**，被 `TIntrinsicCall_2Param / 3Param / 1Param` 直接引用来读该形参的值。它只有“声明 + 读取”两个位置，**0 条出边**；不是模块、没有初值、不是单位的显示别名。

**关键数字（全部只读重算）**

- 实例 **41**（class_id 22）；只声明 2 个属性 `_ShortDatabaseName`（prop 143）、`ExpectedType`（prop 144），**41/41 两个都填**（fill 1.0），属性顺序固定。0 个 `ClassNameForDebug`、0 个 TOPO 顶层、**0 条出引用**。
- **137 条入边 / 41 个别名全部有入边**：`TIntrinsicCall_2Param` 90（Param0 67 + Param1 23）、`TFunctionDeclaration.Params` 45、`TIntrinsicCall_3Param.Param0` 1（#84）、`TIntrinsicCall_1Param.Param` 1（#174）。99 个不同父对象（17 个函数 + 82 个表达式节点）。
- **17 个 TFunctionDeclaration** 的 `Params` 共 **45 槽 / 41 个不同别名**：XP 5 函数 13 槽 / 12 别名；战略 7 函数 20 槽 / 20 别名；现代战争 UI 5 函数 12 槽 / 9 别名。
- **3 个跨函数共享**：`#77 inGameDurationXP` ×2、`#113932 parRange` ×2、`#113931 parAmmoType` ×3（所以 45 槽只有 41 个对象）。
- **38 个别名**在表达式里被读（92 条边：2Param 90、3Param 1、1Param 1）；**3 个死形参** `#161/#162/#163` 只被 `TypeValueEvaluator #136` 的 Params 引用、表达式里 0 次（Code 是空 int `#160`）。
- 类型：`float` 19、`int` 10、`unsigned` 10、`bool` 1、`estring` 1。名字三族 12（XP `in*`）+ 20（战略 `*Battalion*`/`*Evaluation`）+ 9（UI `par*`）。
- **T-34-85M 闭包（295 对象）里 0 个 TAlias**，`data/editor/project.json` 0 个 TAlias → 当前 `/unit` 看不到本类。
- 入度 Top：`#113932 parRange` 27、`#113941 parCapacity` 17、`#113931 parAmmoType` 12、`#77 inGameDurationXP` 4、`#83 inPercent` 3、`#151/#155/#159` 各 3。

---

## 1. 它做什么：同一条形参的“声明 + 读取”

### 1.1 RTTI 与家族位置

- `archive/shelved/reverse_engineering/re_rtti.txt:14107` → `TAlias@Evaluable@Eugen`；紧邻 `:14108 TFunctionDeclaration@Evaluable@Eugen`、`:14109 TFunctionCall@Evaluable@Eugen`、`:14110-14113 TIntrinsicCall_1/2/3/NParam@Evaluable@Eugen`。**TAlias 是 `Eugen::Evaluable` 求值器家族的一员**，不是 Sequencing / GFX 的参数。
- `:14080-14085`：`TPropertyTraits<evector<refptr<TAlias>>>`、`TPropertyTraits<refptr<TAlias>>` 等容器 traits；`:14258`：`TPropertyFastAndDumbReadWriteField<evector<refptr<TAlias>>>`。这与“**函数 Params 是 TAlias 列表**、表达式节点单值引用 TAlias”的两个位置吻合。
- 同族的 `TActionAlias@Evaluable@Eugen` 也出现在 RTTI（`:3729`、`:3745` 等），但 **375 类里没有 `TActionAlias`，也没有实例**；不要把它和本类混。

### 1.2 一次调用：参数怎么进来、怎么被读

```text
TFunctionDeclaration #60 "VictoryLevelXPEvaluator"        （Params 是 TAlias 列表）
  ├─ Params : [ TAlias #77 inGameDurationXP:unsigned,
  │             TAlias #78 inVictoryLevelMultiplier:float ]
  └─ Code   : TIntrinsicCall_2Param #76  (_ShortDatabaseName = BinopCall_"*")
                  ├─ Param0 → TAlias #77  (inGameDurationXP)
                  └─ Param1 → TAlias #78  (inVictoryLevelMultiplier)

TFunctionCall #52                                          （对 #60 的调用）
  ├─ Function → TFunctionDeclaration #60
  └─ EffectiveParams : [ #58 TGetFromContext_U32   Name="InGameDurationXP",
                         #59 TGetFromContext_Float Name="InVictoryLevelMultiplier" ]
```

读法（静态验证过的三点）：

1. **声明**：`TAlias` 是 `TFunctionDeclaration.Params[i]` 的元素（45 槽 / 41 个对象），`_ShortDatabaseName` 是形参名、`ExpectedType` 是类型标签。
2. **实参**：`TFunctionCall.Function` 指向声明；`TFunctionCall.EffectiveParams[i]` 是 `TGetFromContext_*` 取值器（按位置与 Params 对齐，45/45 类型对应、45/45 名字忽略大小写相同；见 §2.2）。
3. **读取**：**同一个 TAlias 对象（同 id）**又出现在 `Code` 的表达式树里，作为 `TIntrinsicCall_2Param.Param0/1`、`TIntrinsicCall_3Param.Param0`、`TIntrinsicCall_1Param.Param` 的叶子；求值时读到的就是该形参绑定的值。例：#113932 `parRange` 同时是 RangeIndexColorEvaluator.Params[1]、AccuracyEvaluator.Params[2]，以及 25 个 2Param 节点的操作数。

**统计验证**：17 个 `TFunctionDeclaration` ↔ 17 个 `TFunctionCall`（`Function` 1:1）；45 槽 Params ↔ 45 条 EffectiveParams，长度 17/17 一致；45/45 类型与名字（lower()）匹配；`TFunctionCall.EffectiveParams` 里**没有一个** TAlias（全是 TGetFromContext_*）——TAlias 从不携带值，只做形参声明与读取。

### 1.3 证据分层

| 结论 | 证据 | 等级 |
|---|---|---|
| 41 个、2 属性全填、0 出边、入边 137、类型/名字分布 | 直接解析 `everything.ndfbin` + `schema_reference.json` | **数据确定** |
| TAlias 是 TFunctionDeclaration 的形参、并在表达式树里作叶子读取该参数 | RTTI `TAlias@Evaluable@Eugen` + `evector<refptr<TAlias>>`；45/45 槽位类型/名字与 `EffectiveParams` 对齐；同一个 id 同时出现在 Params 与表达式叶子 | **高可信推断**（统一解释；未反编译） |
| 运行时按对象引用 / 槽位下标 / 字符串名字哪个绑定；`ExpectedType` 是否强制 | 原版三者一致，静态分不出 | **未知（待测）** |

### 1.4 它不是哪几个东西

| 名称 | 数量 | 用在哪 | 关键差别 |
|---|---:|---|---|
| **TAlias（本类）** | 41 | `TFunctionDeclaration.Params` + `TIntrinsicCall_*` 表达式叶子 | 只有名+类型；无初值；函数形参 |
| `TPinnableValue` | 114 | `LocalVariables`、`TActionCall.NamedParams`、6 个 `2Param.Param0` | 有 `InitialValue`，是具名局部变量/可重绑定值源；`ExpectedType` 有 float3，2 个缺属性 |
| `AliasName`（单位字段） | — | `TAlias` 之外的单位显示字段（WideString） | 显示别名，不是求值器；grep Alias 时容易误命中 |
| `TActionAlias@Evaluable@Eugen` | 0（仅 RTTI） | — | 本库无此类/实例 |

---

## 2. 声明属性（全部 2 个）

| 属性 | prop_id | 类型 | 填充 | 一句话 |
|---|---:|---|---:|---|
| `_ShortDatabaseName` | 143 | TableString | **41/41** | 形参/别名名（`parRange`、`inGameDuration`…），不是 Descriptor 短名 |
| `ExpectedType` | 144 | TableString | **41/41** | 该形参接收值的逻辑类型标签：float/int/unsigned/bool/estring |

对象形状：41/41 都是 `[_ShortDatabaseName, ExpectedType]` 两字段（属性顺序固定）；无 `ClassNameForDebug`、无任何引用字段、无缺省样本。

### 2.1 `_ShortDatabaseName`（TableString，prop 143；41/41）

- **含义**：`TFunctionDeclaration.Params[i]` 里的**形参名**，也是函数体表达式里那个 TAlias 叶子的名字。41 个值**互不重复**、全为 lowerCamelCase。与 `TFunctionCall.EffectiveParams[i]` 的 `TGetFromContext_*.Name` 逐位**忽略大小写**一致（45/45；12 个完全相同，33 个仅大小写不同，如 `inTotalXpMultiplier` vs `InTotalXPMultiplier`）。
- **schema 释义误导**：`schema_reference.json` / `ndf_dictionary.json` 的 curated 释义写“内部短名（Descriptor_ 前缀）”——本类 41 个值**没有一个**带 `Descriptor_` 前缀，全是函数参数名。以值/用法为准。
- **典型（三族，全部 41 见附录 A）**：
  - XP 的 `in*` **12**：`inGameDuration`、`inGameDurationXP`、`inVictoryLevelMultiplier`、`inWinstreak`、`inWinStreakMultiplier`、`inPercent`、`inTheMoreTheBest`、`inVictoryLevelXP`、`inKillsBonusXP`、`inCommandPointsBonusXP`、`inCasualtiesBonusXP`、`inTotalXpMultiplier`。
  - 战略结算 **20**：`first/second/maxBattalionMoral|Cohesion|DeckValue|TypeValue`、`first/secondBattalionSupportPawnNumber`、`moralEvaluation`、`cohesionEvaluation`、`deckValueEvaluation`、`typeValueEvaluation`、`supportBonusEvaluation`、`partialEvaluation`。
  - 现代战争 UI 的 `par*` **9**：`parAmmoType`、`parRange`、`parHitProbability`、`parDispersionAngle`、`parCapacity`、`parSpeed`、`parSpeedFakeFactor`、`parAutonomy`、`parFuelCapacity`。
- **改法**：字符串是 TableString（STRG 下标）。改名前先确认共享（§3.3）。只改一个函数时克隆 TAlias，并同时重指该函数的 `Params[slot]` 与函数体里所有指向旧别名的叶子。**改名会不会破坏运行时绑定未测**（`alias_t01`）：在原版里 Name 与别名大小写不敏感一致，若引擎按名解析就必须同步改。不要随意“统一大小写”。
- **schema_reference samples 是 STRG 原始下标**（31/34/35）：`n.strings[31]='inGameDuration'`、`[34]='inGameDurationXP'`、`[35]='inVictoryLevelMultiplier'`；ExpectedType 的 samples 32/36/41 → `unsigned`/`float`/`bool`。别把 samples 当数值。

### 2.2 `ExpectedType`（TableString，prop 144；41/41）

**含义**：形参接收值的逻辑类型标签。**不是 NDF 的 `NdfType`**（NDF 没有 `unsigned`、`estring` 这样的值类型）；是 Evaluable 求值层的类型名。

| `ExpectedType` | 别名数 | 调用侧 `TGetFromContext_*` 子类 | 45 个 Params 槽计数 |
|---|---:|---|---:|
| `float` | 19 | `TGetFromContext_Float` | 20 |
| `int` | 10 | `TGetFromContext_I32` | 10 |
| `unsigned` | 10 | `TGetFromContext_U32` | 11 |
| `bool` | 1 | `TGetFromContext_Bool` | 1 |
| `estring` | 1 | `TGetFromContext_String` | 3 |
| **合计** | **41** | | **45** |

> 槽计数 ≠ 别名数，因为 3 个共享别名被多次放进 Params：float 的 `parRange` 占 2 槽（+1）、unsigned 的 `inGameDurationXP` 占 2 槽（+1）、estring 的 `parAmmoType` 占 3 槽（+2）。

- 45/45 类型对应、45/45 名称 lower() 相同；**没有任何类型错配样本**（例如没有 float 别名收 I32 getter 的情况）。
- `estring` 只有 `parAmmoType`：被 9 个 `==` 与 9 个 `TConstantWideString` 比较，值是 `ATGM / SAM / Canon / Autocannon / Artillery / Grenade / Bullet / LAW / Rocket`；**不是数字枚举、不是 TRAN 下标**。未知字符串落 else（RangeIndexColorEvaluator 的 else 分支）。
- **改法**：三处保持一致 —— `TAlias.ExpectedType`、`TFunctionCall.EffectiveParams` 同位的 `TGetFromContext_*` 子类、表达式里允许的运算。原版只出现这 5 个字面量，别写 `float32`/`string`/`enum`。`ExpectedType` 是否被运行时强制/转换未测（`alias_t02`）。

### 2.3 形状与 schema 交叉

- `schema_reference.json`：objects=41；`_ShortDatabaseName` used 41/41、`ExpectedType` used 41/41，fill 1.0，samples 见上。
- 只读重解析确认：class_id 22；声明的 prop_id 正是 143/144；41 个对象全都有且仅有这两属性；`n.top_objects`（30,258 个）里 0 个 TAlias；0 条出引用；0 个 ClassNameForDebug。
- 没有“缺省 ExpectedType / 空名”的 TAlias 样本；不要把 TPinnableValue 的缺属性样本（114 个里 2 个缺 ExpectedType）类推到本类。

---

## 3. 41 个实例分布

### 3.1 三大求值器系统（全部 41 个别名）

| 系统 | 宿主（根）；入口 | TFunctionCall → TFunctionDeclaration | 别名 | Params 槽 | 表达式叶子 | 宿主闭包对象 |
|---|---|---|---:|---:|---:|---:|
| XP 计算 | `TModernWarfarePlayerXPCalculatorDescriptor #50`（16 属性；5 个 `*Evaluable` 字段，另 10 个倍率浮点） | #51→#57、#52→#60、#53→#62、#54→#67、#55→#73 | 12 | 13 | 14 | 63 |
| 战略自动结算 | `TStrategicMapAutoResolveCalculatorDescriptor #113`（7 属性，7 个 `*Evaluable`） | #114→#124、#115→#128、#116→#132、#117→#136、#118→#139、#119→#145、#120→#147 | 20 | 20 | 22 | 94 |
| 现代战争 UI | `TModernWarfareUnitDescriptorResource #113877`（32 属性；5 个 TFunctionCall 字段 + 9 个**直连** 3Param 字段） | #113878→#113894、#113879→#113899、#113881→#113904、#113884→#113913、#113890→#113927 | 9 | 12 | 56 | 374 |
| **合计** | | 17 调用 / 17 函数 | **41** | **45** | **92** | |

- 宿主的入口字段名与完整签名见附录 B。`#113877` 的 9 个直连 `TIntrinsicCall_3Param` 字段（AccuracyAndHEAPPowerAndArmorIndexColorEvaluable 等）**不使用 TAlias**（它们的读取走 `TGetFromContext_*`/`parNumber`，不是本类）；TAlias 只出现在它的 5 个 TFunctionCall 字段对应的 5 个函数里。
- 闭包数：从宿主做对象引用 BFS 得到的可达对象数（63 / 94 / 374；T-34-85M 是 295）。三宿主互不相交的 TAlias 集合 12+20+9=41。

### 3.2 类型、ID 与名字

| 维度 | 分布 |
|---|---|
| ExpectedType | float 19、int 10、unsigned 10、bool 1、estring 1 |
| ID 簇 | 低 32 个（75–174，XP 12 + 战略 20）；高 9 个（113931–113974，UI 9） |
| 名字族 | XP `in*` 12；战略 `*Battalion*`/`*Evaluation` 20；UI `par*` 9 |
| 唯一名 | 41/41 互不重复 |

### 3.3 共享：45 槽 ↔ 41 对象

- 只有 3 个对象被跨函数声明（唯一“重复槽”来源）：

| 别名 | 声明函数（槽） | 声明槽数 | 表达式叶子 | 入边合计 |
|---|---|---:|---:|---:|
| `#113931 parAmmoType:estring` | RangeIndexColorEvaluator[0]；AccuracyEvaluator[0]；AmmoCapacityIndexColorEvaluator[0] | 3 | 9（9 个 `==`） | 12 |
| `#113932 parRange:float` | RangeIndexColorEvaluator[1]；AccuracyEvaluator[2] | 2 | 25（`<`23、`>=`1、`/`1） | 27 |
| `#77 inGameDurationXP:unsigned` | VictoryLevelXPEvaluator[0]；BonusEvaluator[0] | 2 | 2（都在 `*`） | 4 |

- 其余 38 个别名各声明 1 次。45 槽 − 41 对象 = 4 个重复槽（#113931 多 2 + #113932 多 1 + #77 多 1）。
- 表达式侧共享更强：#113931 的 9 个 `==` 里有 8 个是 Range 与 AmmoCapacity 两函数共用（#113979/#114030/#114039/#114089/#114141/#114166/#114189/#114209），`#113982`(Artillery) 被 3 个函数共用（Range/Accuracy/AmmoCapacity）；#113932 的 25 个叶子中 24 个是 Range 的阈值/守卫、1 个是 Accuracy 的除法。**改一个共享 TAlias/叶子会外溢到多个求值函数/多个 UI 字段。**
- 入度 Top：`#113932` 27、`#113941` 17、`#113931` 12、`#77` 4、`#83`/`#151`/`#155`/`#159` 各 3。

### 3.4 3 个死形参（`TypeValueEvaluator #136`）

`#161 firstBattalionTypeValue`、`#162 secondBattalionTypeValue`、`#163 maxBattalionTypeValue`（float，TypeValueEvaluator Params[0..2]）**只被 Params 引用，表达式里 0 次**。`TypeValueEvaluator` 的 `Code` 是空 `TConstantInteger #160`（0 属性，疑为 0）→ 这 3 个形参目前不参与任何计算，`typeValueEvaluation` 项疑恒 0（`TConstantInteger.md` §3.7 也提到）。

---

## 4. 引用关系

### 4.1 入边（137 条，41/41 有入边）

| 父类 . 属性 | 边数 | 目标别名数（不同） | 说明 |
|---|---:|---:|---|
| `TIntrinsicCall_2Param.Param0` | **67** | 18 | 二元表达式左操作数（别名叶子） |
| `TIntrinsicCall_2Param.Param1` | **23** | 21 | 二元表达式右操作数 |
| `TIntrinsicCall_3Param.Param0` | **1** | 1 | `#84 inTheMoreTheBest:bool`，BonusEvaluator #81 的 IF 条件（直接 bool 别名） |
| `TIntrinsicCall_1Param.Param` | **1** | 1 | `#174 partialEvaluation:float`，TotalEvaluator #147 的 #196（raw 37，读作 round） |
| `TFunctionDeclaration.Params` | **45** | 41 | 17 个函数的形参表（3 个共享 → 45 槽） |
| **合计** | **137** | 41 | 99 个不同父对象：17 FD + 82 表达式节点 |

- 按根属性名汇总：`Param0` 68（67 2Param + 1 3Param）、`Param1` 23、`Params` 45、`Param` 1。
- 2Param 的 90 条覆盖 **36 个别名**（18 个在 Param0、21 个在 Param1，交集 3 个）；3Param 直接 1 个（#84）；1Param 直接 1 个（#174）。36+1+1=38 = 有表达式使用的别名数。
- 没有来自 TActionCall / TFunctionCall / TPinnableValue / TGetFromContext_* / TIntrinsicCall_NParam 的入边。

### 4.2 出边 = 0

- 两个属性都是 TableString，没有任何 ObjectReference / List / Map → **出边 0**。所以 TAlias 不是“别名指向另一个对象”，而是名字与类型标签本身；它的含义完全由**引用它的位置**（Params 的槽 + 表达式叶子的运算）给出。
- 0 个 top-level（`n.top_objects`），0 个无引用，0 个 `ClassNameForDebug`。

### 4.3 表达式里被怎么用（92 条别名→算子边）

| 算子（2Param `_ShortDatabaseName`） | 边数 | 典型 |
|---|---:|---|
| `<` | 40 | `parRange < 阈值`（23）、`parCapacity < 阈值`（15）、`firstBattalionSupportPawnNumber < second…`（2） |
| `==` | 12 | `parAmmoType == 'ATGM'` 等 9 个；`maxBattalion* == 空 int #160` 3 个 |
| `+` | 9 | TotalXP 的 4 个 `in*BonusXP` 相加；PartialResult 的 5 个 `*Evaluation` 相加 |
| `/` | 9 | `parFuelCapacity / parAutonomy`、`parSpeed / 26.0`、`parSpeedFakeFactor` 等 |
| `*` | 8 | `inGameDurationXP * inVictoryLevelMultiplier` 等 XP 乘法；`parHitProbability * 20`、`parDispersionAngle * 100000` |
| `-` | 8 | `firstBattalion* - secondBattalion*`（Moral/Cohesion/DeckValue）、`35.0 - inGameDuration`、`100 - inPercent` |
| `>` / `>=` | 2 / 2 | SupportBonus 的 `>`；`parRange >= 空 #194`、`parCapacity >= 空 #160` |
| 3Param `Param0`（IF 条件） | 1 | `#84 inTheMoreTheBest`（BonusEvaluator #81） |
| 1Param `Param` | 1 | `#174 partialEvaluation`（TotalEvaluator #196，读作 round） |

- 有 82 个不同表达式节点引用了 TAlias（90 + 1 + 1 = 92 条边；同一个节点可同时读 2 个别名，如 #76 读 #77+#78、#114106 读 #113974+#113973）。
- 2Param 的 `TAlias` 出目标贡献：Param0 67 边 / 18 别名，Param1 23 边 / 21 别名（与 `TIntrinsicCall_2Param.md` §2.3 的 67/18 与 23/21 一致）。

### 4.4 T-34-85M 与编辑器可达性

- `Unit_T34_85M #19914` 的 295 对象闭包：**0 个 TAlias、0 个 TFunctionDeclaration**。T-34 唯一可达的 2Param 是烟雾链的 `#108478 = PV(Radius) × 0.8`，不经过 TAlias。
- `data/editor/project.json`：**0 个 TAlias**（只导入 1 单位 / 206 模块），也没有 3 个宿主。`core/assemble_model.py` 没有表达式构造/克隆 op。
- 结论：`/unit` 的对象页面式编辑器目前**完全看不到本类**；要查看/修改只能走通用 NDF 表编辑器或以后补的对象图导入。TAlias 不是“添加模块”那一类对象。

---

## 5. 典型样本

1. **最简单的形参读取** — `GameDurationXPEvaluator #57`（Code #74；call #51→#50.GameDurationXPEvaluable）：形参 `inGameDuration:unsigned`（#75）→
   `IF((((1 - ((35.0 - inGameDuration) / 35.0)) * 100) > 100)){100}ELSE{((1 - ((35.0 - inGameDuration) / 35.0)) * 100)}`。#75 只被 #111 `-` 引用一次。
2. **两形参相乘** — `VictoryLevelXPEvaluator #60`（Code #76；call #52）：`inGameDurationXP(#77) * inVictoryLevelMultiplier(#78)`；#77 也是 `BonusEvaluator #67` 的 Params[0]（跨函数共享）。
3. **唯一的 bool 别名直接作 IF 条件** — `BonusEvaluator #67`（Code #81；call #54）：`IF(inTheMoreTheBest(#84)){(((inGameDurationXP(#77) * inWinStreakMultiplier(#82)) / 1000.0) * inPercent(#83))}ELSE{(((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * (100 - inPercent))}`；#84 就是 #81.Param0（不是 2Param 比较）。
4. **槽位顺序不是“看起来的顺序”** — `AccuracyEvaluator #113899`（Code #113933；call #113879）：`parAmmoType[0] #113931, parHitProbability[1] #113934, parRange[2] #113932, parDispersionAngle[3] #113935` → `IF(parAmmoType == 'Artillery'){parRange / (parDispersionAngle * 100000)}ELSE{parHitProbability * 20}`。**parRange 在 slot 2**。
5. **最大消费者** — `RangeIndexColorEvaluator #113894`（Code #113930，40 个 2Param）：`parAmmoType(#113931)` 9 个 `==` 比 ATGM/SAM/Canon/Autocannon/Artillery/Grenade/Bullet/LAW/Rocket；`parRange(#113932)` 25 个叶子 = 24 个阈值/守卫比较 + 1 个除法。按 ammoType 分 5 档颜色 0..4（分档表见 `TIntrinsicCall_2Param.md` 附录 B）。
6. **整数別名 + 空常量守卫** — `AmmoCapacityIndexColorEvaluator #113904`（Code #113940）：`parCapacity(#113941)` 16 个比较 = `>= <空 TConstantInteger #160>` + 15 个 `<` 阈值（2/3/4/5/6/8/10/20/30/40/500/1000/1500/2000/3000）→ 5 档色。
7. **两形参相除 + 空 float 下界** — `FuelCapacityIndexColorEvaluator #113927`（Code #113972）：`parFuelCapacity(#113974) / parAutonomy(#113973)`（#114106）→ `>= <空 float #194> & < 1` → 4、`<2`→3、`<3`→2、`<4`→1、else→空 int #160（0）。
8. **死形参** — `TypeValueEvaluator #136`：`Params=[#161 firstBattalionTypeValue:float, #162 second…:float, #163 max…:float]`，但 `Code = 空 TConstantInteger #160`（0 属性）→ 3 个形参在表达式树里 0 次出现。
9. **1Param 读法** — `TotalEvaluator #147`（Code #173）：`partialEvaluation(#174)` 仅经 `TIntrinsicCall_1Param #196`（raw Intrinsic 37，读作 round）→ `IF(5 < round(partialEvaluation)){5}ELSE{IF(round(partialEvaluation) < -5){-5}ELSE{round(partialEvaluation)}}`（clamp −5..5）。
10. **战略三胞胎** — `MoralEvaluator #124`（Code #148）：`(firstBattalionMoral #149 − secondBattalionMoral #150) × IF(maxBattalionMoral(#151) == <空 int #160>){<空 int>}ELSE{1.0/maxBattalionMoral} × 1`；Cohesion #128、DeckValue #132 同形（每个 `max*` 别名 2 条叶子：`==` 与 `/`）。
11. **纯除法链** — `SpeedEvaluator #113913`（Code #113951）：`(parSpeed(#113952) / 26.0) / parSpeedFakeFactor(#113953)`。`TotalXPEvaluator #73`：`((((inVictoryLevelXP #86 + inKillsBonusXP #87) + inCommandPointsBonusXP #88) + inCasualtiesBonusXP #89) * inTotalXpMultiplier #90)`。

---

## 6. 怎么用 / 怎么改

### 6.1 定位一个别名（读）

1. 从宿主进入（三者之一）→ `TFunctionCall` → `TFunctionDeclaration`。`Function` 指向声明；`Params` 是 TAlias 列表。
2. 在 `Params` 里找 TAlias 的**槽序号 i** → 看 `TFunctionCall.EffectiveParams[i]` 的 `TGetFromContext_*.Name`（`float`→Float、`unsigned`→U32、`int`→I32、`bool`→Bool、`estring`→String）。原版 45/45 名字 lower 一致、类型对齐。
3. 用同一个 TAlias id 在函数体表达式里找它的叶子：`TIntrinsicCall_2Param.Param0/1`（看 `_ShortDatabaseName` 是哪个 BinopCall）、`3Param.Param0`（IF 条件）、`1Param.Param`（可能是 round）。看它和哪些常量/别名一起参与运算。
4. 关键值/阈值都在别的对象里：`TConstantFloat`/`TConstantInteger`/`TConstantWideString`；改阈值优先改它们（先查共享）。

### 6.2 想要“只改一个函数”时

1. **先数父对象**：只有 3 个死形参 `#161–#163` 入度为 1（只有 Params；改了不影响输出）；其余 38 个都 ≥2 条入边（Params + 表达式叶子，如 #113941 共 17 条、#113932 27 条、#113931 12 条）。3 个跨函数共享的（#113931 3 个声明 + 9 个叶子，#113932 2+25，#77 2+2）必须先隔离。
2. 克隆 TAlias 对象（新 id，`_ShortDatabaseName` 改一个不会撞的名字）→ 改目标函数的 `Params[slot]` → **同时**把该函数表达式里引用旧别名的叶子（可能多个，且有些叶子本身跨函数共享，如 #113982 被 3 个函数用）克隆/重指。**只改 Params 槽不保证生效**——取决于运行时是按对象引用还是按槽位解析（`alias_t04`）；未测前按“按对象引用”的保守做法把所有该函数内旧别名的叶子一并处理。
3. 若只是改阈值/返回标签：不要动别名；改对应 `TConstant*` 或 `TConstantWideString`，同样注意其多父。
4. **顺序**：准备新别名（或新常量）→ 重指本函数的所有引用（Params 槽 + 表达式叶子）→ 最后才改 `_ShortDatabaseName`/`ExpectedType`；不要先改共享原件。

### 6.3 新增一个形参（实验性，未验证）

1. 新建 TAlias：`_ShortDatabaseName` = 新形参名（lowerCamel，与现有 41 个不重名）；`ExpectedType` = 原版 5 字面量之一。
2. 在 `TFunctionDeclaration.Params` 末尾追加该对象引用。
3. 在对应 `TFunctionCall.EffectiveParams` **同位置**追加匹配类型的 `TGetFromContext_*`，其 `Name` 与小写一致的形参名对齐。
4. 在 `Code` 表达式树的新节点里引用新 TAlias 对象；保持 Params 与 EffectiveParams 同长度、同顺序。
5. 不能保证引擎接受实验性签名——见 `alias_t08`（not_run）。

### 6.4 当前工具/编辑能力

- 不是模块：`/unit` 模块表、`add_unit_module` 没有它的位置；T-34 与 `project.json` 里 0 个 TAlias。
- 现有 `core/assemble_model.py` 的 op 不构造表达式；只能走通用 NDF 表编辑器（`data/editor/project.json` 目前不含这些宿主）或后续对象图导入。
- 没有专用表达式/求值器编辑 UX。

---

## 7. 坑（pitfalls）

1. **不是模块，也不是单位直属字段**：只在 `TFunctionDeclaration.Params` 与求值表达式节点里。T-34-85M 闭包 295 个对象里 0 个 TAlias；`project.json` 0 个 TAlias；`assemble_model.py` 无表达式构造 op。不要用 `add_unit_module` 挂它。
2. **`_ShortDatabaseName` 的 schema 释义误导**：`schema_reference`/`ndf_dictionary` 写“内部短名（Descriptor_ 前缀）”，但 41 个真实值全是 `parRange` / `inGameDuration` 这样的形参名，没有 `Descriptor_` 前缀。以值为准。
3. **不是 `TPinnableValue`**：后者（114 个）有 `InitialValue`、在 `LocalVariables` / `TActionCall.NamedParams` 里；本类（41 个）只有两个字符串，无初值、只做函数形参/表达式叶子。也不是单位的 `AliasName`（WideString 显示别名），也不是只存在于 RTTI 的 `TActionAlias@Evaluable@Eugen`。
4. **同一对象同时出现在 Params 声明与表达式叶子里**：只克隆别名的 Params 槽而不重指函数体叶子，可能仍读旧别名（若按对象引用绑定；`alias_t04`）。克隆别名但不重指任何父 = 白克隆。
5. **共享不是少数**：#113931 parAmmoType 被 3 个函数声明 + 9 个表达式叶子引用；#113932 parRange 被 2 个函数声明 + 25 个叶子（共 27 条入边）；#77 inGameDurationXP 被 2 个函数声明 + 2 个叶子；#113941 parCapacity 17 条入边。改前先数父对象，再克隆隔离。
6. **45 个 Params 槽 ≠ 41 个别名对象**：17 个函数共 45 槽；3 个别名跨函数共享（#77、#113931、#113932）造成 4 个重复槽。别把 41 当形参总数。
7. **形参顺序就是签名**：`AccuracyEvaluator #113899` 的 `parRange` 在 slot[2]（不是 slot[1]）；不要按字母/直觉重排 Params 或在中间插入。要加形参就在 Params 与 EffectiveParams 的同一位置追加，且类型对应、Name 对齐。
8. **名字大小写不一致是常态**：45/45 lower() 相同，但只有 12 个完全相同，33 个只是首字母大写（`inTotalXpMultiplier` vs `InTotalXPMultiplier` 连 XP 都不同）。不要盲目“修正”一致；改名是否影响绑定见 `alias_t01`。
9. **`ExpectedType` 不是 NDF 类型**：只有 float/int/unsigned/bool/estring 五种值；没有 string/float32/enum。它对应调用侧 `TGetFromContext_Float/U32/I32/Bool/String` 五种子类（45/45）。新增时照原版字面量写，不要自造。
10. **estring 只用于 parAmmoType**：9 个 `==` 的另一侧是 `TConstantWideString` 裸值（ATGM/SAM/Canon/Autocannon/Artillery/Grenade/Bullet/LAW/Rocket），不是数字枚举、不是 TRAN 下标。未匹配任何分支会落到 else。
11. **空常量不是坏引用**：`parRange >= 空 float #194`、`parCapacity >= 空 int #160`、`maxBattalion* == 空 int #160`、`TypeValueEvaluator.Code = 空 int #160` 都是原版数据；疑为 0，未实测（见 `TConstantInteger.md`/`TIntrinsicCall_2Param.md`）。别在共享 #160/#194 上直接补 Value。
12. **TypeValueEvaluator #136 的 3 个形参（#161/#162/#163）是死形参**：只被 Params 引用、表达式里 0 次；Code 是空 int #160 → 该评分项疑恒 0。改它们不会影响输出，除非重写 Code。
13. **schema_reference 的 samples 是 STRG 原始下标**（31/34/35 与 32/36/41），不是值：`n.strings[31]='inGameDuration'`、`[34]='inGameDurationXP'`、`[35]='inVictoryLevelMultiplier'`、`[32]='unsigned'`、`[36]='float'`、`[41]='bool'`。看 samples 别误判成数字。
14. **41/41 两个属性全填**，本类没有“缺省 ExpectedType / 空名”的样本（与 TPinnableValue 的 2 个缺属性样本不同）。缺失时会怎样、能否只写一个属性，静态无法推断，别照别的类补。
15. **别与 `TFunctionCall._ShortDatabaseName` 混**：17 个 TFunctionCall 的短名全是 `BinopCall_"[]"`（通用调用封装），17 个 TFunctionDeclaration 的短名才是函数名（GameDurationXPEvaluator…）。函数根的 Code 类型：3Param 9、2Param 7、TConstantInteger #160 1。
16. **函数形参名、TGetFromContext.Name、TPinnableValue 名都可能长得像**（`parRange`…），但三者是不同对象族；本库 TAlias 41 个名字唯一，别按字符串去 Units/NamedParams 里找。

---

## 8. 证据与来源

### 8.1 数据 / RTTI 证据（全部只读重算）

- `schema_reference.json → TAlias`：objects 41；`_ShortDatabaseName` 与 `ExpectedType` 均 used 41 / total 41 / fill 1.0；samples：`_ShortDatabaseName` ["31","34","35"]、`ExpectedType` ["32","36","41"] → 解析为 `inGameDuration` / `inGameDurationXP` / `inVictoryLevelMultiplier` 与 `unsigned` / `float` / `bool`。
- 只读重解析 `data/ndf/everything.ndfbin`（126,019 对象 / 375 类）：class_id=22，声明 prop_id 143/144；41 个对象全都有且仅有这两属性、顺序固定；无缺省；无 ClassNameForDebug；`n.top_objects` 30,258 个中 0 个 TAlias；0 出边。
- 41 个 `_ShortDatabaseName` 互不重复；`ExpectedType` 分布 float 19 / int 10 / unsigned 10 / bool 1 / estring 1；名族 12+20+9；低 id 32 个（75–174）+ 高 id 9 个（113931–113974）。
- 入边 137 条，41/41 有入边：2Param 90（Param0 67、Param1 23）、TFunctionDeclaration.Params 45、3Param.Param0 1（#84）、1Param.Param 1（#174，#196 节点）。含 82 个不同表达式节点、99 个不同父对象（17 FD + 82 节点）。
- 17 个 TFunctionDeclaration 的 Params 共 45 槽 / 41 个不同别名：XP 5 函数 13 槽 12 别名；战略 7 函数 20 槽 20 别名；UI 5 函数 12 槽 9 别名。38 个别名各声明 1 次，3 个跨函数共享（#77 ×2、#113932 ×2、#113931 ×3）。
- 表达式叶子 92 条来自 38 个别名：2Param 90、3Param 1、1Param 1；#161/#162/#163 只有声明、0 表达式引用（TypeValueEvaluator Code = 空 TConstantInteger #160）。
- 入度 Top：#113932 27、#113941 17、#113931 12、#77 4、#83/#151/#155/#159 各 3。2Param 的 90 条覆盖 36 个别名（18 个 Param0、21 个 Param1，交集 3）。算子直方图：`<`40、`==`12、`+`9、`/`9、`*`8、`-`8、`>`2、`>=`2、3Param IF-cond 1、1Param `[]` 1。
- 17 个 TFunctionCall 的 45 个 EffectiveParams 全是 TGetFromContext_*；与 Params 逐位：float→Float 20、unsigned→U32 11、int→I32 10、estring→String 3、bool→Bool 1；45/45 类型对应；45/45 名称 lower() 相同（12 完全相同、33 仅大小写不同）。
- 宿主闭包：`#50` 63 对象 / 12 TAlias / 5 函数；`#113` 94 / 20 / 7；`#113877` 374 / 9 / 5（12+20+9=41）。T-34-85M #19914 的 295 对象闭包：0 个 TAlias、0 个 TFunctionDeclaration。`data/editor/project.json` 0 个 TAlias；`core/assemble_model.py` 无表达式 op。
- 17 个 TFunctionDeclaration 的 `_ShortDatabaseName` 是函数名（GameDurationXPEvaluator…），17 个 TFunctionCall 的均为 `BinopCall_"[]"`；17 个 TFunctionCall 与 17 个 TFunctionDeclaration 通过 `Function` 1:1 对应。
- RTTI：`re_rtti.txt:14107 TAlias@Evaluable@Eugen`；`:14108 TFunctionDeclaration`；`:14109 TFunctionCall`；`:14110-14113 TIntrinsicCall_1/2/3/NParam`；`:14080-14085` TAlias 的 `evector<refptr<TAlias>>`/`refptr<TAlias>` traits；`:14258 TPropertyFastAndDumbReadWriteField<evector<refptr<TAlias>>>`。
- `TActionAlias@Evaluable@Eugen` 只在 RTTI（`:3729` / `:3745`）；375 类里没有 TActionAlias（类名含 Alias 的只有 TAlias；含 Function 的只有 TFunctionCall、TFunctionDeclaration）。
- 旧浅层文档 `docs/modules/03-visual.md`、`docs/modules/00-overview.md` 对 Alias/别名/Evaluable 无命中；`docs/UNIT_SCHEMA.md:347` 只有 `TAlias | 41 | 2 | _ShortDatabaseName, ExpectedType`，`:357 TGetFromContext_Float 29/3`，`:377-378 TFunctionCall/TFunctionDeclaration 17/3`。
- `archive/builds/pre-restore/everything_live.ndfbin` 也是 41 个 TAlias、相同 id 前缀 [75,77,78,80,82]；`archive/shelved/bigmek_data/schema/component_audit.json` 的 TAlias：count 41、prop_count 2、sample_ids [75,77,78,80]；`class_schema_all.json` occurrences=41。
- `schema_reference`/`ndf_dictionary` 对 `_ShortDatabaseName` 的 curated 释义“内部短名（Descriptor_ 前缀）”与本类 41 个真实值不对应（全为 lowerCamelCase 形参名，无 Descriptor_ 前缀）。

### 8.2 文档 / RTTI / 社区（查过什么）

- 仓库文档：`docs/modules/DEEP_PLAN.md` §2；`docs/UNIT_SCHEMA.md:347,357,377-378`；`docs/NDF_DATA_GRAMMAR.md:39-69`；`docs/modules/deep/TIntrinsicCall_2Param.md/.json`（§2.3 的 36 个 TAlias 出目标、§4.2、§5、§6、附录 B 的 17 函数公式）；`docs/modules/deep/TIntrinsicCall_3Param.md/.json`（§2.2 唯一直接 TAlias 条件 #84；闭包 19 个别名）；`docs/modules/deep/TPinnableValue.md/.json` §0–2（对照）；`docs/modules/deep/TConstantInteger.md/.json`（空 #160、TypeValueEvaluator Code=#160）；`docs/modules/deep/TConstantFloat.md`。
- `docs/SCRIPTING.md`、`docs/SCRIPT_DSL.md`：已 grep，只讲 Python XYZ 场景脚本 / effect-map DSL，无 TAlias/Evaluable 说明。
- `docs/UNIT_AUTHORING_GUIDE.md`：无 TAlias；其中 `AliasName` 是单位显示别名（WideString），与本类无关。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt:14080-14085, 14107-14113, 14258`（以及 `:3729` 等 TActionAlias）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`（无 TAlias/Evaluable/parRange；只有 effect 参数）；该目录 `parameters/*.md` 全量 grep `Alias/Evaluatable` 无相关；`archive/research/rd_mod-src/development/docs/*.md` 全量 grep 无 TAlias/Evaluable/TFunctionDeclaration/EvaluatedType 说明；WSD 示例 `XJU9_J20_CHI.unit.wsd:1068-1072` 只有 `EvaluableIntrinsics/ToVector` 的 TIntrinsicCall_NParam 文本（无 TAlias）。
- Web：搜过 `Wargame Red Dragon "TAlias" Evaluable modding`、`"TFunctionDeclaration" Eugen Evaluable`、`"EvaluableIntrinsics" Wargame`、`"parRange" "parCapacity" Wargame Red Dragon`、`"TAlias" "Evaluable" Eugen`、`wgrd ndf TAlias ExpectedType`、`"ExpectedType" "estring" Wargame Red Dragon` → 无相关公开结果（只有无关 TAlias/Eugen 文本或 WGRD 数值导出）。
- 数据旁证：`archive/builds/pre-restore/everything_live.ndfbin`（也 41 个同 id 前缀）、`archive/shelved/bigmek_data/schema/component_audit.json`（count 41, prop_count 2）、`data/modules/deep_state.json`（TAlias researching，count 41，group other）。

---

## 9. 待测实验（全部 `not_run`）

> 由 lead 的统一测试通道执行；子 Agent 没有启动游戏、没有改 NDF。每条都是“只动一处”的对照设计。

| id | 规格（what） | 判别（result） |
|---|---|---|
| `alias_t01_name_binding` | 只把 #77 `inGameDurationXP` 的 `_ShortDatabaseName` 改为 `inGameDurationXP_renamed`（不动 #52/#54 的 EffectiveParams，不动其 `Name=InGameDurationXP`；#77 被 #60 与 #67 的 Params[0] 声明）。跑 XP 结算比较两函数输出。 | 未运行。结果不变 → 绑定不靠 `_ShortDatabaseName`（按对象引用/位次）；归零/回退/报错 → 名字参与解析，改名要同步改 EffectiveParams.Name。 |
| `alias_t02_expected_type_metadata` | 只把 #113941 `parCapacity` 的 `ExpectedType` 由 `int` 改为 `float`（或 `estring`），不动 #113903(TGetFromContext_I32)/表达式；看 `#113877.AmmoCapacityIndexColorEvaluable` 的 5 档色是否仍正确。 | 未运行。档位不变 → ExpectedType 仅元数据/未强制；异常/变化 → 参与类型校验或求值路径选择。 |
| `alias_t03_slot_index_binding` | 只交换 `AccuracyEvaluator #113899` 的 `Params[1]` 与 `Params[2]`（#113934 parHitProbability 与 #113932 parRange，均 float），保留 EffectiveParams 原顺序；用火炮单位（parAmmoType='Artillery'）比较 `AccuracyEvaluable`。 | 未运行。原版 `parRange/(parDispersionAngle*100000)`；交换后若按位置绑定 ≈ `parHitProbability/(parDispersionAngle*100000)`（量级骤降）→ 位置绑定，禁止重排；不变 → 按名/对象绑定。**注意 #113932 是共享对象，这里只动 #113899 的 Params 列表。** |
| `alias_t04_clone_alias_repoint` | 克隆 #113932 `parRange` 为 `parRange_A`；只把 `AccuracyEvaluator #113899` 的 `Params[2]` 改为克隆体（EffectiveParams 与叶子 #113983/#114034 等仍指原 #113932）；火炮准确率分支比较。 | 未运行。若 AccuracyEvaluable 仍用原值 → 叶子按对象引用绑定，克隆后必须同时重指该函数内所有别名叶子；若改用新别名 → 叶子按槽位解析，只改 Params 即可。 |
| `alias_t05_unused_typevalue_params` | 把 #161 `firstBattalionTypeValue` 改名/改类型，或把 #117 调用（#133/#134/#135）的值改成极端值，观察 `#113.TypeValueEvaluable` 是否恒 0（Code=空 #160）。 | 未运行。仍为 0 → 3 个 Params 未被 Code 使用；有变化 → 还有隐藏绑定或 #160 非 0。 |
| `alias_t06_estring_domain` | 把 #113931 `parAmmoType` 的 `ExpectedType` 由 `estring` 改为 `float` 或 `string`（不动 TGetFromContext_String #113892）；及/或把一处 `TConstantWideString.Value`（如 `Artillery`）改成 `artillery`，看 `#113894 RangeIndexColorEvaluable` 是否仍匹配 Artillery 分支。 | 未运行。estring→其他仍原样分档 → ExpectedType 不参与；`artillery` 不匹配 → 比较大小写敏感全字。 |
| `alias_t07_shared_scope` | 只把 `AmmoCapacityIndexColorEvaluator #113904` 的 `Params[0]` 指向克隆 alias（或移除该槽），观察 #113894、#113899、#113904 三个 UI 字段哪个先坏（#113931 同时在 3 个 Params 与 9 个表达式里）。 | 未运行。预期只有被改的函数受影响 → 共享对象必须整链克隆。 |
| `alias_t08_add_param` | 给 `SpeedEvaluator #113913` 末尾追加 `parSpeedBonus:float` 的新 TAlias；`TFunctionCall #113884.EffectiveParams` 末尾追加 TGetFromContext_Float（Name 对齐）；把 Code #113951 改成 `parSpeed / 26.0 / parSpeedFakeFactor * parSpeedBonus`。 | 未运行。UI 速度显示按新因子变化 → 追加形参按 index 对齐可行；错位/崩 → 有更严格签名校验。 |

---

## 10. 未解问题（open questions）

1. **运行时绑定依据**：同 id 对象引用、Params 槽位下标、还是 `_ShortDatabaseName` / TGetFromContext.Name 字符串？原版三者一致，静态分不出（`alias_t01/t03/t04`）。
2. **`ExpectedType` 是否被强制**：运行时类型检查/转换，还是纯元数据/提示？改类型但 getter 类不变会怎样（`alias_t02/t06`）。
3. **`estring` 的域**：只见到 9 个 TConstantWideString 比较值与 else 分支；是否大小写敏感/全等/封闭清单未知。
4. **unsigned × float 的隐式提升**（如 `inGameDurationXP unsigned * inVictoryLevelMultiplier float`）只从 AST 读，无运行验证。
5. **TypeValueEvaluator #136** 为什么保留 3 个形参而 Code 是空 #160（0）？占位、弃用还是构建残留？改输入是否影响总分（`alias_t05`）。
6. **共享的用意**：为什么 #77、#113931、#113932 复用同一 TAlias 对象？编译器去重还是源文件手写共享；修改是否依赖“同一对象=同一参数”？
7. **新增/重排的签名约束**：Params 与 EffectiveParams 是否必须严格 1:1、同长度、同位置、同类型？原版 17/17 与 45/45 对齐，没有错配样本。
8. **名字大小写**：TAlias 名（lowerCamel）与 TGetFromContext.Name（UpperCamel）33/45 仅大小写不同（如 `inTotalXpMultiplier` vs `InTotalXPMultiplier`）：命名习惯还是说明大小写无关？引擎读哪个字段、是否规范化？
9. **与 TPinnableValue 的关系**：两者都属 Evaluable、都有 `_ShortDatabaseName`/`ExpectedType`；本类无 InitialValue、只在 Params/表达式叶子。是否还有本库之外的用法（顶层变量/action 参数）？
10. **`TActionAlias@Evaluable@Eugen`** 只在 RTTI 出现，与 TAlias 的关系未知（本库 375 类没有该类/实例）。
11. **其它 .ndfbin / 版本** 是否还有更多 TAlias？本次只全量解析 `data/ndf/everything.ndfbin`（pre-restore 副本同为 41 个）。
12. **缺省行为**：41/41 两属性全填，无缺省样本；缺失 `_ShortDatabaseName` 或 `ExpectedType` 时如何回退，静态不能推断。
13. **求值副作用/短路**：函数调用是否短路、是否有副作用、别名读取是否拷贝/擦除类型：Evaluable 看似纯表达式，但未运行验证。

---

## 附录 A — 41 个 TAlias 全表（按 id；`表达式` 列 = 该别名的表达式叶子边数，`入边` = 含 Params 槽的总入边）

| # | `_ShortDatabaseName` | ExpectedType | 表达式边 | 声明（函数[slot]） | 入边 |
|---:|---|---|---:|---|---:|
| #75 | `inGameDuration` | unsigned | 1 | GameDurationXPEvaluator[0] | 2 |
| #77 | `inGameDurationXP` | unsigned | 2 | VictoryLevelXPEvaluator[0], BonusEvaluator[0] | 4 |
| #78 | `inVictoryLevelMultiplier` | float | 1 | VictoryLevelXPEvaluator[1] | 2 |
| #80 | `inWinstreak` | unsigned | 1 | WinstreakMultiplierEvaluator[0] | 2 |
| #82 | `inWinStreakMultiplier` | float | 1 | BonusEvaluator[1] | 2 |
| #83 | `inPercent` | unsigned | 2 | BonusEvaluator[2] | 3 |
| #84 | `inTheMoreTheBest` | bool | 1 | BonusEvaluator[3] | 2 |
| #86 | `inVictoryLevelXP` | unsigned | 1 | TotalXPEvaluator[0] | 2 |
| #87 | `inKillsBonusXP` | unsigned | 1 | TotalXPEvaluator[1] | 2 |
| #88 | `inCommandPointsBonusXP` | unsigned | 1 | TotalXPEvaluator[2] | 2 |
| #89 | `inCasualtiesBonusXP` | unsigned | 1 | TotalXPEvaluator[3] | 2 |
| #90 | `inTotalXpMultiplier` | float | 1 | TotalXPEvaluator[4] | 2 |
| #149 | `firstBattalionMoral` | int | 1 | MoralEvaluator[0] | 2 |
| #150 | `secondBattalionMoral` | int | 1 | MoralEvaluator[1] | 2 |
| #151 | `maxBattalionMoral` | int | 2 | MoralEvaluator[2] | 3 |
| #153 | `firstBattalionCohesion` | int | 1 | CohesionEvaluator[0] | 2 |
| #154 | `secondBattalionCohesion` | int | 1 | CohesionEvaluator[1] | 2 |
| #155 | `maxBattalionCohesion` | int | 2 | CohesionEvaluator[2] | 3 |
| #157 | `firstBattalionDeckValue` | int | 1 | DeckValueEvaluator[0] | 2 |
| #158 | `secondBattalionDeckValue` | int | 1 | DeckValueEvaluator[1] | 2 |
| #159 | `maxBattalionDeckValue` | int | 2 | DeckValueEvaluator[2] | 3 |
| #161 | `firstBattalionTypeValue` | float | 0 | TypeValueEvaluator[0] | 1 |
| #162 | `secondBattalionTypeValue` | float | 0 | TypeValueEvaluator[1] | 1 |
| #163 | `maxBattalionTypeValue` | float | 0 | TypeValueEvaluator[2] | 1 |
| #165 | `firstBattalionSupportPawnNumber` | unsigned | 2 | SupportBonusEvaluator[0] | 3 |
| #166 | `secondBattalionSupportPawnNumber` | unsigned | 2 | SupportBonusEvaluator[1] | 3 |
| #168 | `moralEvaluation` | float | 1 | PartialResultEvaluator[0] | 2 |
| #169 | `cohesionEvaluation` | float | 1 | PartialResultEvaluator[1] | 2 |
| #170 | `deckValueEvaluation` | float | 1 | PartialResultEvaluator[2] | 2 |
| #171 | `typeValueEvaluation` | float | 1 | PartialResultEvaluator[3] | 2 |
| #172 | `supportBonusEvaluation` | float | 1 | PartialResultEvaluator[4] | 2 |
| #174 | `partialEvaluation` | float | 1 | TotalEvaluator[0] | 2 |
| #113931 | `parAmmoType` | estring | 9 | RangeIndexColorEvaluator[0], AccuracyEvaluator[0], AmmoCapacityIndexColorEvaluator[0] | 12 |
| #113932 | `parRange` | float | 25 | RangeIndexColorEvaluator[1], AccuracyEvaluator[2] | 27 |
| #113934 | `parHitProbability` | float | 1 | AccuracyEvaluator[1] | 2 |
| #113935 | `parDispersionAngle` | float | 1 | AccuracyEvaluator[3] | 2 |
| #113941 | `parCapacity` | int | 16 | AmmoCapacityIndexColorEvaluator[1] | 17 |
| #113952 | `parSpeed` | float | 1 | SpeedEvaluator[0] | 2 |
| #113953 | `parSpeedFakeFactor` | float | 1 | SpeedEvaluator[1] | 2 |
| #113973 | `parAutonomy` | float | 1 | FuelCapacityIndexColorEvaluator[0] | 2 |
| #113974 | `parFuelCapacity` | float | 1 | FuelCapacityIndexColorEvaluator[1] | 2 |

> 核验：表达式边合计 92；声明槽 45；入边合计 137；行数 41。`#113931/#113932/#77` 的声明出现多处即共享。

## 附录 B — 17 个 TFunctionDeclaration 签名、45 槽与调用（按系统）

列：函数 id（FD）、函数名、Code 根、调用 id（TFunctionCall）、宿主.字段、Params（`slot name:ExpectedType (#alias)`）。`EffectiveParams` 逐一放在 JSON 的 `function_bindings` 里（45/45 已校验）。

**XP（宿主 `#50 TModernWarfarePlayerXPCalculatorDescriptor`，5 函数 / 13 槽 / 12 别名 / 14 表达式边）**

| FD | 函数 | Code | Call | 宿主字段 | Params |
|---:|---|---:|---:|---|---|
| #57 | `GameDurationXPEvaluator` | #74 | #51 | #50.GameDurationXPEvaluable | 0 `inGameDuration:unsigned` (#75) |
| #60 | `VictoryLevelXPEvaluator` | #76 | #52 | #50.VictoryLevelXPEvaluable | 0 `inGameDurationXP:unsigned` (#77); 1 `inVictoryLevelMultiplier:float` (#78) |
| #62 | `WinstreakMultiplierEvaluator` | #79 | #53 | #50.WinstreakMultiplierEvaluable | 0 `inWinstreak:unsigned` (#80) |
| #67 | `BonusEvaluator` | #81 | #54 | #50.BonusEvaluable | 0 `inGameDurationXP:unsigned` (#77); 1 `inWinStreakMultiplier:float` (#82); 2 `inPercent:unsigned` (#83); 3 `inTheMoreTheBest:bool` (#84) |
| #73 | `TotalXPEvaluator` | #85 | #55 | #50.TotalXPEvaluable | 0 `inVictoryLevelXP:unsigned` (#86); 1 `inKillsBonusXP:unsigned` (#87); 2 `inCommandPointsBonusXP:unsigned` (#88); 3 `inCasualtiesBonusXP:unsigned` (#89); 4 `inTotalXpMultiplier:float` (#90) |

**战略自动结算（宿主 `#113 TStrategicMapAutoResolveCalculatorDescriptor`，7 函数 / 20 槽 / 20 别名 / 22 表达式边）**

| FD | 函数 | Code | Call | 宿主字段 | Params |
|---:|---|---:|---:|---|---|
| #124 | `MoralEvaluator` | #148 | #114 | #113.MoralEvaluable | 0 `firstBattalionMoral:int` (#149); 1 `secondBattalionMoral:int` (#150); 2 `maxBattalionMoral:int` (#151) |
| #128 | `CohesionEvaluator` | #152 | #115 | #113.CohesionEvaluable | 0 `firstBattalionCohesion:int` (#153); 1 `secondBattalionCohesion:int` (#154); 2 `maxBattalionCohesion:int` (#155) |
| #132 | `DeckValueEvaluator` | #156 | #116 | #113.DeckValueEvaluable | 0 `firstBattalionDeckValue:int` (#157); 1 `secondBattalionDeckValue:int` (#158); 2 `maxBattalionDeckValue:int` (#159) |
| #136 | `TypeValueEvaluator` | #160 | #117 | #113.TypeValueEvaluable | 0 `firstBattalionTypeValue:float` (#161); 1 `secondBattalionTypeValue:float` (#162); 2 `maxBattalionTypeValue:float` (#163) |
| #139 | `SupportBonusEvaluator` | #164 | #118 | #113.SupportBonusEvaluable | 0 `firstBattalionSupportPawnNumber:unsigned` (#165); 1 `secondBattalionSupportPawnNumber:unsigned` (#166) |
| #145 | `PartialResultEvaluator` | #167 | #119 | #113.PartialResultEvaluable | 0 `moralEvaluation:float` (#168); 1 `cohesionEvaluation:float` (#169); 2 `deckValueEvaluation:float` (#170); 3 `typeValueEvaluation:float` (#171); 4 `supportBonusEvaluation:float` (#172) |
| #147 | `TotalEvaluator` | #173 | #120 | #113.TotalEvaluable | 0 `partialEvaluation:float` (#174) |

**现代战争 UI（宿主 `#113877 TModernWarfareUnitDescriptorResource`，5 函数 / 12 槽 / 9 别名 / 56 表达式边）**

| FD | 函数 | Code | Call | 宿主字段 | Params |
|---:|---|---:|---:|---|---|
| #113894 | `RangeIndexColorEvaluator` | #113930 | #113878 | #113877.RangeIndexColorEvaluable | 0 `parAmmoType:estring` (#113931); 1 `parRange:float` (#113932) |
| #113899 | `AccuracyEvaluator` | #113933 | #113879 | #113877.AccuracyEvaluable | 0 `parAmmoType:estring` (#113931); 1 `parHitProbability:float` (#113934); 2 `parRange:float` (#113932); 3 `parDispersionAngle:float` (#113935) |
| #113904 | `AmmoCapacityIndexColorEvaluator` | #113940 | #113881 | #113877.AmmoCapacityIndexColorEvaluable | 0 `parAmmoType:estring` (#113931); 1 `parCapacity:int` (#113941) |
| #113913 | `SpeedEvaluator` | #113951 | #113884 | #113877.SpeedEvaluable | 0 `parSpeed:float` (#113952); 1 `parSpeedFakeFactor:float` (#113953) |
| #113927 | `FuelCapacityIndexColorEvaluator` | #113972 | #113890 | #113877.FuelCapacityIndexColorEvaluable | 0 `parAutonomy:float` (#113973); 1 `parFuelCapacity:float` (#113974) |

> 槽计数：13+20+12 = 45；不同别名 12+20+9 = 41。Code 根类型：3Param 9（#74、#79、#81、#164、#173、#113930、#113933、#113940、#113972）、2Param 7（#76、#85、#148、#152、#156、#167、#113951）、TConstantInteger 1（#136 的 Code 为空 int #160）。EffectiveParams 逐槽 id 见 JSON `function_bindings[*].params[*].effective`。

## 附录 C — 自检 / 复现（只读，%TEMP%）

```python
import sys, collections
sys.path.insert(0, r"core")
import ndf
n = ndf.load(r"data\ndf\everything.ndfbin")
pname = {p.id: p.name for p in n.properties}
by_id = {o.id: o for o in n.objects}
A = [o for o in n.objects if n.classes[o.class_id] == "TAlias"]
assert len(A) == 41
def s(v): return n.strings[v.value]
def prop(o, nm):
    return next(v for k, v in o.props if pname.get(k) == nm)
# 2 个声明属性、41/41 全填
for o in A:
    assert sorted(pname[k] for k, _ in o.props) == ["ExpectedType", "_ShortDatabaseName"]
assert len({s(prop(o, "_ShortDatabaseName")) for o in A}) == 41
print(collections.Counter(s(prop(o, "ExpectedType")) for o in A))
# => float 19, unsigned 10, int 10, bool 1, estring 1

# 入边统计（递归走 ObjectReference；跳过 Unset 0xFFFFFFFF）
def refs(o):
    out = []
    def w(v):
        if v.type == ndf.T_OBJECTREF: out.append(v.value[0])
        elif v.type == ndf.T_LIST:
            for x in (v.items or []): w(x)
        elif v.type == ndf.T_MAPLIST:
            for _, x in (v.items or []): w(x)
        elif v.type == ndf.T_MAP:
            w(v.items[1])
    for _, v in o.props: w(v)
    return out
ids = {o.id for o in A}
cnt = collections.Counter()
for o in n.objects:
    for t in refs(o):
        if t in ids: cnt[n.classes[o.class_id]] += 1
print(cnt)  # TIntrinsicCall_2Param 90, TFunctionDeclaration 45, TIntrinsicCall_3Param 1, TIntrinsicCall_1Param 1
print(sum(cnt.values()))  # 137
```

> 复现说明：`walk` 时要容忍 `ObjectReference = 0xFFFFFFFF`（Unset）的“空引用”，先判 id ∈ by_id / ids。本文的计数均已用上述只读方式复核（并额外校验了 17 个函数、45 槽、45 个 EffectiveParams 逐位对齐）。完整 17 函数 × 45 槽 × EffectiveParams 的机器可读表在 JSON 的 `function_bindings`。

---

*没有启动游戏、没有修改 NDF；`tests` 全部 `not_run`，待 lead 的统一测试通道执行。*
