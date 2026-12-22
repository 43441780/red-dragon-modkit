# TFunctionDeclaration · 求值函数声明（Evaluable 具名表达式函数）（深度档案）

> 状态：`needs_test`（静态数据 / RTTI / 文档研究完成，未进游戏） · 置信度：**确定（结构、分布、引用）** · 作者：`deep-functiondecl` · 2026-12-21
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读解析 + `data/reports/schema_reference.json` + RTTI + 仓库文档；`data/editor/project.json` 与 `core/assemble_model.py` 可达性核对。
> **没有启动游戏；下文 tests 全部是待执行规格（not_run）。** JSON：[TFunctionDeclaration.json](../../../data/modules/deep/TFunctionDeclaration.json)

---

## 0. 一句话

`Eugen::Evaluable` 的**具名单表达式函数**：17 个 `TFunctionDeclaration` 各有函数名 `_ShortDatabaseName`、形参表 `Params`（45 槽 / 41 个 `TAlias`）和单根函数体 `Code`（3Param 9 / 2Param 7 / `TConstantInteger #160` 1）；17 个 `TFunctionCall` 一一调用它们，调用侧的 45 个 `EffectiveParams` 按槽位提供上下文值。全部只服务三个宿主：XP 计算（5）、战略自动结算（7）、现代战争 UI 资源（5）；T-34-85M 闭包与 `/unit` 工程中 0 个。

- 17 实例、3/3 属性填满、无 top-level、无孤儿；每个恰好 1 条入边（`TFunctionCall.Function`），17 个 call 与 17 个声明 1:1。
- `Code` 根不是全部 3Param：**3Param 9、2Param 7、TConstantInteger 1**（`#136 TypeValueEvaluator → #160`，空对象，推测 0）。
- `Params` 45 槽 / 41 个别名，3 个跨函数共享（#77、#113931、#113932）；Code 根没有跨函数共享（但 #160 是全局热共享的常量）。
- 17 个声明起点的并集闭包 = **314 对象**；从三个宿主起（含宿主自身）的闭包 = 63 / 94 / 374。
- `T-34-85M` 闭包 295 对象里 **0 个 TFunctionDeclaration / 0 个 TAlias**；`data/editor/project.json` 0 个。

---

## 1. 它做什么

### 1.1 Evaluable 家族与求值链

RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）把本类写在 `Evaluable::Eugen`：

- `:14107 TAlias@Evaluable@Eugen`
- `:14108 TFunctionDeclaration@Evaluable@Eugen`
- `:14109 TFunctionCall@Evaluable@Eugen`
- `:14110–14113 TIntrinsicCall_1Param / 2Param / 3Param / NParam@Evaluable@Eugen`
- `:14086–14089` 有 `refptr<TFunctionDeclaration>` 的属性 traits；`:14258–14259` 有 `evector<refptr<TAlias>>` / `refptr<TFunctionDeclaration>` 的读写字段 traits。

一个具体函数（XP 时长）的完整链条：

```text
TModernWarfarePlayerXPCalculatorDescriptor #50                     (top-level，全库 1 个)
  GameDurationXPEvaluable → TFunctionCall #51                       (_ShortDatabaseName = BinopCall_"[]")
      ├─ Function → TFunctionDeclaration #57 "GameDurationXPEvaluator"
      │    ├─ Params[0] → TAlias #75  inGameDuration:unsigned
      │    └─ Code      → TIntrinsicCall_3Param #74
      │                     = IF((((1 - ((35.0 - inGameDuration) / 35.0)) * 100) > 100)){100}ELSE{((1 - ((35.0 - inGameDuration) / 35.0)) * 100)}
      └─ EffectiveParams[0] → TGetFromContext_U32 #56  InGameDuration
```

读法：宿主字段 → `TFunctionCall` → `Function` 指向声明；`EffectiveParams[i]` 是实参 getter（`TGetFromContext_*`），`Params[i]` 是声明的类型化形参（`TAlias`），函数体 `Code` 里的 `TAlias` 叶子就是读取形参的位置。数据给出 45/45 槽「名字 lower() 相同 + 类型对应」的结果，支持“按槽位把 `EffectiveParams` 的上下文值传给 `Params[i]`，函数体内以同一 `TAlias` 对象读值”的统一解释；未反编译、未进游戏。

它**只是一个声明对象**：没有 `EffectiveParams`（那是 `TFunctionCall` 的），没有 `ControllerName`，不是模块、也不是 `TFunctionCall` 的替代品。声明本身没有属性表达“返回类型”，输出类型只能从表达式和宿主字段推断。

### 1.2 三个宿主系统：5 / 7 / 5

| 系统 | 宿主（全库 1 个，top-level） | 字段 → call → FD | 函数数 | 槽 / 去重别名 | 槽位类型 |
|---|---|---|---:|---:|---|
| XP | `TModernWarfarePlayerXPCalculatorDescriptor #50` | GameDurationXPEvaluable #51→#57；VictoryLevelXPEvaluable #52→#60；WinstreakMultiplierEvaluable #53→#62；BonusEvaluable #54→#67；TotalXPEvaluable #55→#73 | 5 | 13 / 12 | unsigned 9、float 3、bool 1 |
| 战略 | `TStrategicMapAutoResolveCalculatorDescriptor #113` | MoralEvaluable #114→#124；CohesionEvaluable #115→#128；DeckValueEvaluable #116→#132；TypeValueEvaluable #117→#136；SupportBonusEvaluable #118→#139；PartialResultEvaluable #119→#145；TotalEvaluable #120→#147 | 7 | 20 / 20 | float 9、int 9、unsigned 2 |
| UI | `TModernWarfareUnitDescriptorResource #113877` | RangeIndexColorEvaluable #113878→#113894；AccuracyEvaluable #113879→#113899；AmmoCapacityIndexColorEvaluable #113881→#113904；SpeedEvaluable #113884→#113913；FuelCapacityIndexColorEvaluable #113890→#113927 | 5 | 12 / 9 | float 8、estring 3、int 1 |

三个宿主类全库各只有 1 个实例、都是 top-level（TOPO）、0 条入边：`TModernWarfarePlayerXPCalculatorDescriptor #50`（16 属性，5 个 `*Evaluable`）、`TStrategicMapAutoResolveCalculatorDescriptor #113`（7 个属性全是 `*Evaluable`）、`TModernWarfareUnitDescriptorResource #113877`（32 属性，14 个 `*Evaluable`）。

> ⚠ #113877 的 14 个 `*Evaluable` 字段里，**只有 5 个**走 `TFunctionCall` → `TFunctionDeclaration`；另有 9 个直接指向 `TIntrinsicCall_3Param` 表达式（`AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880`、`SizeTokenEvaluable #113882`、`ECMTokenEvaluable #113883`、`SpeedIndexColorEvaluable #113885`、`StabilizerTokenEvaluable #113886`、`OpticsTokenEvaluable #113887`、`SealthTokenEvaluable #113888`、`AutonomyIndexColorEvaluable #113889`、`LogisticCapacityIndexColorEvaluable #113891`）。所以宿主全闭包 374 明显大于“函数子图”229。

### 1.3 17 个实例的 ID 与闭包规模

- 低 ID 簇：`57–147` 共 12 个（XP 5 + 战略 7），是 `#50` / `#113` 引用的小对象；高 ID 簇：`113894–113927` 共 5 个（UI）。
- 每个声明的闭包（从 FD 出发，经 Code + Params）4–121 个对象；最小 `#60 VictoryLevelXPEvaluator`（4），最大 `#113894 RangeIndexColorEvaluator`（121）。
- 全类并集闭包 314 对象：TFunctionDeclaration 17、TAlias 41、TIntrinsicCall_2Param 114、TIntrinsicCall_3Param 83、TIntrinsicCall_1Param 1、TConstantFloat 29、TConstantInteger 20、TConstantWideString 9。

---

## 2. 声明属性（全部 3 个）

| 属性 | prop id | 类型 | 填充 | 一句话 |
|---|---:|---|---:|---|
| `_ShortDatabaseName` | 131 | `TableString` | **17 / 17** | 函数名/唯一可读标识；不是 schema 中不存在的 `Name`。值全为 `*Evaluator`。 |
| `Code` | 132 | `ObjectReference` | **17 / 17** | 单根表达式树（函数体）；根类 3Param 9 / 2Param 7 / TConstantInteger 1。 |
| `Params` | 133 | `List` | **17 / 17** | `TAlias` 形参表：45 槽 / 41 个不同对象；与 `TFunctionCall.EffectiveParams` 按槽位对齐。 |

三个属性 17/17 全部存在，顺序 17/17 均为 `[_ShortDatabaseName, Code, Params]`；没有其它已填属性，也没有 `ClassNameForDebug`。**schema 没有 `Name` 字段**——题述/口头说的 Name 就是 `_ShortDatabaseName`。`schema_reference.json` 里 `_ShortDatabaseName.samples = [15,18,20]` 是 STRG 下标（`n.strings[15]="GameDurationXPEvaluator"` 等），不是函数名；`Params.samples = List[1]/List[2]/List[4]` 是列表长度；`Code.samples` 是目标类显示。

### 2.1 `_ShortDatabaseName`（TableString，17/17）

- 17 个值互不重复，全部以 `Evaluator` 结尾，无 `Descriptor_` 前缀。STRG 下标为 `15,18,20,24,30,54,58,62,66,69,75,77,29544,29547,29550,29554,29557`。
- 分三组：XP 的 `GameDurationXPEvaluator`(#57)、`VictoryLevelXPEvaluator`(#60)、`WinstreakMultiplierEvaluator`(#62)、`BonusEvaluator`(#67)、`TotalXPEvaluator`(#73)；战略的 `MoralEvaluator`(#124)、`CohesionEvaluator`(#128)、`DeckValueEvaluator`(#132)、`TypeValueEvaluator`(#136)、`SupportBonusEvaluator`(#139)、`PartialResultEvaluator`(#145)、`TotalEvaluator`(#147)；UI 的 `RangeIndexColorEvaluator`(#113894)、`AccuracyEvaluator`(#113899)、`AmmoCapacityIndexColorEvaluator`(#113904)、`SpeedEvaluator`(#113913)、`FuelCapacityIndexColorEvaluator`(#113927)。
- 改法：先查共享（17 个声明各自唯一），但函数名是否被运行时当作查找键未测（`fndecl_t03`）。**不要与 `TFunctionCall._ShortDatabaseName` 混淆**：17 个 call 的值全部是 `BinopCall_"[]"`；函数名在本类上。改 TableString：改 STRG 字符串的引用，不要手填 15 这类下标；语义上别按 `Descriptor_` 短名规范套。

### 2.2 `Code`（ObjectReference，17/17）

- 单根表达式树=函数体；不是列表、不是多条语句字节码、没有单独 ReturnType。
- 目标类型分布（17 个根互不相同）：

| Code 根类型 | 个数 | Code 根 id（所属 FD） |
|---|---:|---|
| `TIntrinsicCall_3Param` | 9 | #74(#57)、#79(#62)、#81(#67)、#164(#139)、#173(#147)、#113930(#113894)、#113933(#113899)、#113940(#113904)、#113972(#113927) |
| `TIntrinsicCall_2Param` | 7 | #76(#60)、#85(#73)、#148(#124)、#152(#128)、#156(#132)、#167(#145)、#113951(#113913) |
| `TConstantInteger` | 1 | #160(#136 TypeValueEvaluator) |

- 16 个根只有所属声明一个父；**#160 是唯一例外**：全局 38 条入边 / 36 个不同父（23 条来自 3Param、5 条 2Param、6 条 `TPinnableValue.InitialValue`、3 条来自 `TIntrinsicCall_NParam #106161.Params`、1 条本类 `#136.Code`）。#160 是 0 属性的空 `TConstantInteger`，被当作 0 用是推断。
- 改结构：克隆同形态的可求值子树再重指 `Code`。不要假设 Code 根是 3Param（只有 9/17；Moral/Cohesion/DeckValue 是 2Param 根、3Param 嵌在 `Param1` 下面）。改 #136.Code 时切勿原地改 #160，先克隆（要测 0 可克隆为显式 `Value=0`）。

### 2.3 `Params`（List，17/17）

- 元素 100% 是 `TAlias` 对象引用（45 条边 / 41 个不同对象）。每个 `TAlias` 只有 `_ShortDatabaseName`（形参名）与 `ExpectedType` 两个属性；它不是“单位的显示别名”。
- 长度直方图：`1 槽 ×3、2 槽 ×6、3 槽 ×4、4 槽 ×2、5 槽 ×2`（无 0 槽）。最长 5 槽：`#73 TotalXPEvaluator` 与 `#145 PartialResultEvaluator`。
- 45 个槽的类型：`float 20、unsigned 11、int 10、estring 3、bool 1`；41 个唯一别名的类型：`float 19、int 10、unsigned 10、bool 1、estring 1`（差值来自 3 个共享别名）。
- 调用侧的 45 个 `EffectiveParams` 全是 `TGetFromContext_*`：`Float 20、U32 11、I32 10、String 3、Bool 1`；45/45 与 `Params` 槽 lower() 同名、类型对齐。12 个完全相同、33 个仅大小写不同（例：`inTotalXpMultiplier` ↔ `InTotalXPMultiplier`），这是原版常态。
- 共享别名（只改一个函数必须克隆）：

| TAlias | 名 | 类型 | 复用（FD slot） |
|---:|---|---|---|
| #77 | `inGameDurationXP` | unsigned | #60 slot0、#67 slot0 |
| #113931 | `parAmmoType` | estring | #113894 slot0、#113899 slot0、#113904 slot0 |
| #113932 | `parRange` | float | #113894 slot1、#113899 slot2 |

- 改/加形参要三处一起：`Params` 槽的 `TAlias`、`TFunctionCall.EffectiveParams` 同槽的 `TGetFromContext_*`、`Code` 里对该 alias 的叶子引用。`ExpectedType` 只用原版的 5 个字面量：`float`/`int`/`unsigned`/`bool`/`estring`。别重排只改一侧（原版按槽位对齐）。

---

## 3. 17 个实例分布

### 3.1 全表（按系统，`Params` 槽按顺序）

| FD | 函数名 | 系统 | 宿主字段（call） | Params（按槽顺序） | Code 根 |
|---:|---|---|---|---|---|
| #57 | `GameDurationXPEvaluator` | XP | `GameDurationXPEvaluable` (#51) | inGameDuration:unsigned | `TIntrinsicCall_3Param` #74 |
| #60 | `VictoryLevelXPEvaluator` | XP | `VictoryLevelXPEvaluable` (#52) | inGameDurationXP:unsigned, inVictoryLevelMultiplier:float | `TIntrinsicCall_2Param` #76 |
| #62 | `WinstreakMultiplierEvaluator` | XP | `WinstreakMultiplierEvaluable` (#53) | inWinstreak:unsigned | `TIntrinsicCall_3Param` #79 |
| #67 | `BonusEvaluator` | XP | `BonusEvaluable` (#54) | inGameDurationXP:unsigned, inWinStreakMultiplier:float, inPercent:unsigned, inTheMoreTheBest:bool | `TIntrinsicCall_3Param` #81 |
| #73 | `TotalXPEvaluator` | XP | `TotalXPEvaluable` (#55) | inVictoryLevelXP:unsigned, inKillsBonusXP:unsigned, inCommandPointsBonusXP:unsigned, inCasualtiesBonusXP:unsigned, inTotalXpMultiplier:float | `TIntrinsicCall_2Param` #85 |
| #124 | `MoralEvaluator` | 战略 | `MoralEvaluable` (#114) | firstBattalionMoral:int, secondBattalionMoral:int, maxBattalionMoral:int | `TIntrinsicCall_2Param` #148 |
| #128 | `CohesionEvaluator` | 战略 | `CohesionEvaluable` (#115) | firstBattalionCohesion:int, secondBattalionCohesion:int, maxBattalionCohesion:int | `TIntrinsicCall_2Param` #152 |
| #132 | `DeckValueEvaluator` | 战略 | `DeckValueEvaluable` (#116) | firstBattalionDeckValue:int, secondBattalionDeckValue:int, maxBattalionDeckValue:int | `TIntrinsicCall_2Param` #156 |
| #136 | `TypeValueEvaluator` | 战略 | `TypeValueEvaluable` (#117) | firstBattalionTypeValue:float, secondBattalionTypeValue:float, maxBattalionTypeValue:float | `TConstantInteger` #160 |
| #139 | `SupportBonusEvaluator` | 战略 | `SupportBonusEvaluable` (#118) | firstBattalionSupportPawnNumber:unsigned, secondBattalionSupportPawnNumber:unsigned | `TIntrinsicCall_3Param` #164 |
| #145 | `PartialResultEvaluator` | 战略 | `PartialResultEvaluable` (#119) | moralEvaluation:float, cohesionEvaluation:float, deckValueEvaluation:float, typeValueEvaluation:float, supportBonusEvaluation:float | `TIntrinsicCall_2Param` #167 |
| #147 | `TotalEvaluator` | 战略 | `TotalEvaluable` (#120) | partialEvaluation:float | `TIntrinsicCall_3Param` #173 |
| #113894 | `RangeIndexColorEvaluator` | UI | `RangeIndexColorEvaluable` (#113878) | parAmmoType:estring, parRange:float | `TIntrinsicCall_3Param` #113930 |
| #113899 | `AccuracyEvaluator` | UI | `AccuracyEvaluable` (#113879) | parAmmoType:estring, parHitProbability:float, parRange:float, parDispersionAngle:float | `TIntrinsicCall_3Param` #113933 |
| #113904 | `AmmoCapacityIndexColorEvaluator` | UI | `AmmoCapacityIndexColorEvaluable` (#113881) | parAmmoType:estring, parCapacity:int | `TIntrinsicCall_3Param` #113940 |
| #113913 | `SpeedEvaluator` | UI | `SpeedEvaluable` (#113884) | parSpeed:float, parSpeedFakeFactor:float | `TIntrinsicCall_2Param` #113951 |
| #113927 | `FuelCapacityIndexColorEvaluator` | UI | `FuelCapacityIndexColorEvaluable` (#113890) | parAutonomy:float, parFuelCapacity:float | `TIntrinsicCall_3Param` #113972 |

### 3.2 分布数字

- 按系统：XP 5 / 战略 7 / UI 5；调用侧 `TFunctionCall` 17 个；`Params` 槽 13 + 20 + 12 = **45**；去重别名 12 + 20 + 9 = **41**。
- 槽位类型：XP `unsigned 9、float 3、bool 1`；战略 `float 9、int 9、unsigned 2`；UI `float 8、estring 3、int 1`。
- 宿主全闭包（含宿主自身）与函数子图：

| 宿主 | class | 完整闭包（含宿主） | 函数子图（仅 call 字段） | 其中 FD / TAlias |
|---|---|---:|---:|---|
| #50 | `TModernWarfarePlayerXPCalculatorDescriptor` | 63 | 62 | 5 / 12 |
| #113 | `TStrategicMapAutoResolveCalculatorDescriptor` | 94 | 93 | 7 / 20 |
| #113877 | `TModernWarfareUnitDescriptorResource` | 374 | 229 | 5 / 9 |

- 并集闭包 314：`TIntrinsicCall_2Param 114、TIntrinsicCall_3Param 83、TAlias 41、TConstantFloat 29、TConstantInteger 20、TFunctionDeclaration 17、TConstantWideString 9、TIntrinsicCall_1Param 1`。
- 全部实例的 ID 属于两簇：`57–147`（12 个）、`113894–113927`（5 个）。

---

## 4. 引用关系

### 4.1 出边（声明 → 谁）

- `Code`：17 条 → 17 个不同根（3Param 9、2Param 7、TConstantInteger 1）。无重复、无悬空。
- `Params`：45 条 → 41 个不同 `TAlias`；重复 4 条来自 3 个跨函数共享别名：#77（2 次）、#113931（3 次）、#113932（2 次）。
- 直接出边合计 **62 条 → 58 个不同目标**（17 个 Code 根 + 41 个 TAlias）。不直接引用 `TFunctionCall`、`TGetFromContext_*`、`TConstantFloat`、`TConstantWideString` ——后者都只在 Code 子树中间接可达。
- 全部 17 个函数的并集闭包：**314 对象**（构成见 §3.2）。

### 4.2 入边（谁 → 声明）

- 只有 `TFunctionCall.Function`：**17 条 / 17 个不同父**，1:1：
  - `#51→#57、#52→#60、#53→#62、#54→#67、#55→#73`
  - `#114→#124、#115→#128、#116→#132、#117→#136、#118→#139、#119→#145、#120→#147`
  - `#113878→#113894、#113879→#113899、#113881→#113904、#113884→#113913、#113890→#113927`
- 每个声明入度恰好 1：0 孤儿、0 top-level、0 `ClassNameForDebug`；没有其它类直接引用。
- 再往上一层由宿主字段引用 `TFunctionCall`：XP `#50` 5 个字段、战略 `#113` 7 个字段、UI `#113877` 5 个字段（字段名见 §3.1 全表）。三宿主均全库唯一、top-level、0 入边。
- 17 个 `TFunctionCall` 的 `_ShortDatabaseName` **全部** `BinopCall_"[]"`（不是函数名），有效参数合计 45 个、45 个不同对象、每个 1 父、全部 `TGetFromContext_*`；无嵌套调用、无 call 位于 Code 树中（与 deep-functioncall 直接对账一致）。

### 4.3 共享

- **声明对象**：17 个各被 1 个 call 引用，无共享声明。
- **Code 根**：17 个不同；无跨函数共享根。唯一例外是 `#160` 这个共享常量对象（`#136` 把它当 Code；还被其它 35 个父用）。
- **TAlias**：3 个跨函数共享（表见 §2.3）。其余 38 个各只在 1 个函数的 1 个槽。
- **更深层节点/常量**：把每个函数的闭包取成员计，有 **32 个对象**同时被 ≥2 个函数闭包可达。典型（括号内为可达它的函数闭包数）：
  - `TConstantInteger #102=1`（7）、`#160` 空 int（7）、`#95=2`（4）、`#178=3`（4）、`TConstantFloat #180=1.0`（4）、`#194` 空 float（3）、`#106211=4`（3）
  - `TIntrinsicCall_2Param #113982`（3）；`TAlias #113931`（3）、`#77`（2）、`#113932`（2）
- 全局父数更高（含非函数宿主）。**改前必读**：`#160` 空 int 38 条入边 / 36 父（3Param 23、2Param 5、PV 6、NParam 3 条来自同一父、FD 1）；`#102=1` 36 边 / 34 父；`#106211=4` 39 父；`#178=3` 39 父；`#95=2` 32 父；`#180=1.0` 20 父；`#194` 空 float 19 父。这些数来自全库父子扫描，不只是 17 个函数的子图。

### 4.4 T-34-85M 与 `/unit`

- `Unit_T34_85M #19914` 的 295 对象可达闭包：**0 个 TFunctionDeclaration、0 个 TAlias**（仅 1 个 `TIntrinsicCall_2Param #108478` 在烟雾 `parRadius` 表达式）。T-34 的模块/武器链完全不经过 Evaluable 函数。
- `data/editor/project.json`：`TFunctionDeclaration` / `TFunctionCall` / `TAlias` / `IntrinsicCall_2Param` 字符串计数均为 **0**；`core/assemble_model.py` 的 op 没有表达式构造/克隆。当前 `/unit` 页面看不到、也改不到本类；要测试/编辑需要通用 NDF 表编辑器、脚本副本编辑或后续对象图导入。

---

## 5. 典型样本（细看）

### 5.1 XP：`#57 GameDurationXPEvaluator`（1 槽 unsigned，3Param）

```text
Params[0] = TAlias #75 inGameDuration:unsigned        ← EffectiveParams[0] = TGetFromContext_U32 #56 InGameDuration
Code #74 = IF((((1 - ((35.0 - inGameDuration) / 35.0)) * 100) > 100)){100}ELSE{((1 - ((35.0 - inGameDuration) / 35.0)) * 100)}
```

以 35.0 为基准的线性时间分，超过 100 就封顶 100（`inGameDuration` 的具体单位未证）。`#57` 的 `_ShortDatabaseName` 在 STRG 15；`#51` 的短名是 `BinopCall_"[]"`。这是“名字/形参/Code 根类型”三件套最干净的样本。

### 5.2 XP：`#67 BonusEvaluator`（4 槽，3Param 条件直接用 bool 别名）

`Params`：`inGameDurationXP:unsigned #77`、`inWinStreakMultiplier:float #82`、`inPercent:unsigned #83`、`inTheMoreTheBest:bool #84`。`Code #81.Param0` 直接是 `TAlias #84`（不是 2Param 比较）：

```text
IF(inTheMoreTheBest){(((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * inPercent)}
ELSE{(((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * (100 - inPercent))}
```

`#77` 同时是 `#60` 与 `#67` 的 slot0（共享别名）。#67 是 4 槽函数，也是 XP 组唯一带 bool 形参的函数（XP 组参数最多的是 5 槽的 #73）。

### 5.3 战略：`#136 TypeValueEvaluator`（3 槽，Code 直接是空常量 #160）

- `Params`：`firstBattalionTypeValue:float #161`、`secondBattalionTypeValue:float #162`、`maxBattalionTypeValue:float #163`；call `#117` 的 `EffectiveParams` 是 `#133/#134/#135` 三个 `TGetFromContext_Float`（45/45 对齐的一部分）。
- `Code = #160`（0 属性 `TConstantInteger`）。3 个 `TAlias` 在函数体内 **0 次出现**，是全部 41 个别名里唯一的死形参组。`#160` 同时被全局其它 35 个父引用（见 §4.3），不能原地改。它作为 `PartialResultEvaluator` 的 `typeValueEvaluation` 输入，故该分项推测恒 0；`TotalEvaluator` 用 `round(partialEvaluation)` 夹到 −5..5。

### 5.4 战略：`#147 TotalEvaluator`（1 槽 float，3Param + 1Param round）

```text
IF((5 < round(partialEvaluation))){5}ELSE{IF((round(partialEvaluation) < -5)){-5}ELSE{round(partialEvaluation)}}
```

`partialEvaluation` 只经唯一的 `TIntrinsicCall_1Param #196`（raw Intrinsic 37，按枚举内码推断 = round）使用。这是 17 个函数里唯一引用 1Param 的路径。

### 5.5 UI：`#113899 AccuracyEvaluator`（4 槽，3Param）

- slot 顺序：`parAmmoType:estring #113931`、`parHitProbability:float #113934`、`parRange:float #113932`、`parDispersionAngle:float #113935`；`parRange` 不在 slot1，且 `#113932` 也被 `#113894 RangeIndexColorEvaluator` 使用。
- `Code #113933`：`IF((parAmmoType == 'Artillery')){(parRange / (parDispersionAngle * 100000))}ELSE{(parHitProbability * 20)}`。测试“按槽位还是按名绑定”时，可用它换 `EffectiveParams[1]` / `[2]`（`fndecl_t02`）。
- 其它 UI 函数见 §6 全公式：`#113894`（按弹药类型 5 档射程色阶，40 个 2Param）、`#113904`（按弹药类型 5 档备弹色阶，30 个 2Param）、`#113913`（速度 `(parSpeed / 26.0) / parSpeedFakeFactor`）、`#113927`（`parFuelCapacity / parAutonomy` 的 4/3/2/1/空油量色阶）。

---

## 6. 全部 17 个公式（按当前 Code 树递归渲染）

约定：`IF(c){a}ELSE{b}` = `TIntrinsicCall_3Param`（raw Intrinsic 30，ifte）；`* / + - < > >= == & |` = `TIntrinsicCall_2Param`（枚举内码 31–38/266–268，来自 TIntrinsicCall 2Param/3Param 深档的推断）；`round(x)` = `TIntrinsicCall_1Param`（raw 37，推断）；`<none>` = 0 属性空 `TConstantInteger #160` / 空 `TConstantFloat #194`，**推测值 0，未实测**；单引号内是 `TConstantWideString.Value`。这里只重放结构，不是游戏实测。

```text
#57 GameDurationXPEvaluator = IF((((1 - ((35.0 - inGameDuration) / 35.0)) * 100) > 100)){100}ELSE{((1 - ((35.0 - inGameDuration) / 35.0)) * 100)}
#60 VictoryLevelXPEvaluator = (inGameDurationXP * inVictoryLevelMultiplier)
#62 WinstreakMultiplierEvaluator = IF((((inWinstreak / 10.0) + 1) > 2)){2}ELSE{((inWinstreak / 10.0) + 1)}
#67 BonusEvaluator = IF(inTheMoreTheBest){(((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * inPercent)}ELSE{(((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * (100 - inPercent))}
#73 TotalXPEvaluator = ((((inVictoryLevelXP + inKillsBonusXP) + inCommandPointsBonusXP) + inCasualtiesBonusXP) * inTotalXpMultiplier)
#124 MoralEvaluator = (((firstBattalionMoral - secondBattalionMoral) * IF((maxBattalionMoral == <none>)){<none>}ELSE{(1.0 / maxBattalionMoral)}) * 1)
#128 CohesionEvaluator = (((firstBattalionCohesion - secondBattalionCohesion) * IF((maxBattalionCohesion == <none>)){<none>}ELSE{(1.0 / maxBattalionCohesion)}) * 1)
#132 DeckValueEvaluator = (((firstBattalionDeckValue - secondBattalionDeckValue) * IF((maxBattalionDeckValue == <none>)){<none>}ELSE{(1.0 / maxBattalionDeckValue)}) * 3)
#136 TypeValueEvaluator = <none>
#139 SupportBonusEvaluator = IF((firstBattalionSupportPawnNumber > secondBattalionSupportPawnNumber)){1.0}ELSE{IF((firstBattalionSupportPawnNumber < secondBattalionSupportPawnNumber)){-1.0}ELSE{<none>}}
#145 PartialResultEvaluator = ((((moralEvaluation + cohesionEvaluation) + deckValueEvaluation) + typeValueEvaluation) + supportBonusEvaluation)
#147 TotalEvaluator = IF((5 < round(partialEvaluation))){5}ELSE{IF((round(partialEvaluation) < -5)){-5}ELSE{round(partialEvaluation)}}
#113894 RangeIndexColorEvaluator = IF((parAmmoType == 'ATGM')){IF(((parRange >= <none>) & (parRange < 6500.0))){<none>}ELSE{IF((parRange < 7000.0)){1}ELSE{IF((parRange < 7500.0)){2}ELSE{IF((parRange < 8000.0)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'SAM')){IF(((parRange >= <none>) & (parRange < 7000.0))){<none>}ELSE{IF((parRange < 8000.0)){1}ELSE{IF((parRange < 9000.0)){2}ELSE{IF((parRange < 10000.0)){3}ELSE{4}}}}}ELSE{IF(((parAmmoType == 'Canon') | (parAmmoType == 'Autocannon'))){IF(((parRange >= <none>) & (parRange < 4000.0))){<none>}ELSE{IF((parRange < 4500.0)){1}ELSE{IF((parRange < 5000.0)){2}ELSE{IF((parRange < 5500.0)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Artillery')){IF(((parRange >= <none>) & (parRange < 30000.0))){<none>}ELSE{IF((parRange < 80000.0)){1}ELSE{IF((parRange < 100000.0)){2}ELSE{IF((parRange < 120000.0)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Grenade')){IF(((parRange >= <none>) & (parRange < 500.0))){<none>}ELSE{IF((parRange < 700.0)){1}ELSE{IF((parRange < 900.0)){2}ELSE{IF((parRange < 1200.0)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Bullet')){IF(((parRange >= <none>) & (parRange < 1000.0))){<none>}ELSE{IF((parRange < 2000.0)){1}ELSE{IF((parRange < 3000.0)){2}ELSE{IF((parRange < 5000.0)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'LAW')){IF(((parRange >= <none>) & (parRange < 1000.0))){<none>}ELSE{IF((parRange < 1500.0)){1}ELSE{IF((parRange < 2000.0)){2}ELSE{IF((parRange < 2500.0)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Rocket')){IF(((parRange >= <none>) & (parRange < 1000.0))){<none>}ELSE{IF((parRange < 2000.0)){1}ELSE{IF((parRange < 3000.0)){2}ELSE{IF((parRange < 4000.0)){3}ELSE{4}}}}}ELSE{<none>}}}}}}}}
#113899 AccuracyEvaluator = IF((parAmmoType == 'Artillery')){(parRange / (parDispersionAngle * 100000))}ELSE{(parHitProbability * 20)}
#113904 AmmoCapacityIndexColorEvaluator = IF(((parAmmoType == 'ATGM') | (parAmmoType == 'SAM'))){IF(((parCapacity >= <none>) & (parCapacity < 2))){<none>}ELSE{IF((parCapacity < 4)){1}ELSE{IF((parCapacity < 6)){2}ELSE{IF((parCapacity < 8)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Canon')){IF(((parCapacity >= <none>) & (parCapacity < 10))){<none>}ELSE{IF((parCapacity < 20)){1}ELSE{IF((parCapacity < 30)){2}ELSE{IF((parCapacity < 40)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Autocannon')){IF(((parCapacity >= <none>) & (parCapacity < 500))){<none>}ELSE{IF((parCapacity < 1000)){1}ELSE{IF((parCapacity < 2000)){2}ELSE{IF((parCapacity < 3000)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Artillery')){IF(((parCapacity >= <none>) & (parCapacity < 10))){<none>}ELSE{IF((parCapacity < 20)){1}ELSE{IF((parCapacity < 30)){2}ELSE{IF((parCapacity < 40)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Grenade')){IF(((parCapacity >= <none>) & (parCapacity < 3))){<none>}ELSE{IF((parCapacity < 4)){1}ELSE{IF((parCapacity < 5)){2}ELSE{IF((parCapacity < 6)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Bullet')){IF(((parCapacity >= <none>) & (parCapacity < 500))){<none>}ELSE{IF((parCapacity < 1000)){1}ELSE{IF((parCapacity < 1500)){2}ELSE{IF((parCapacity < 2000)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'LAW')){IF(((parCapacity >= <none>) & (parCapacity < 3))){<none>}ELSE{IF((parCapacity < 4)){1}ELSE{IF((parCapacity < 5)){2}ELSE{IF((parCapacity < 6)){3}ELSE{4}}}}}ELSE{IF((parAmmoType == 'Rocket')){IF(((parCapacity >= <none>) & (parCapacity < 3))){<none>}ELSE{IF((parCapacity < 4)){1}ELSE{IF((parCapacity < 5)){2}ELSE{IF((parCapacity < 6)){3}ELSE{4}}}}}ELSE{<none>}}}}}}}}
#113913 SpeedEvaluator = ((parSpeed / 26.0) / parSpeedFakeFactor)
#113927 FuelCapacityIndexColorEvaluator = IF((((parFuelCapacity / parAutonomy) >= <none>) & ((parFuelCapacity / parAutonomy) < 1))){4}ELSE{IF(((parFuelCapacity / parAutonomy) < 2)){3}ELSE{IF(((parFuelCapacity / parAutonomy) < 3)){2}ELSE{IF(((parFuelCapacity / parAutonomy) < 4)){1}ELSE{<none>}}}}
```

---

## 7. 怎么用 / 怎么改

1. **不是模块，不要 `add_unit_module`**：本类不在任何 `Modules`；T-34-85M 闭包 0 个；`project.json` 0 个；`core/assemble_model.py` 现有 op 没有表达式构造/克隆。当前 `/unit` 编辑不到，需用通用 NDF 表编辑器/脚本或后续对象图导入。
2. **入口**：三个 top-level 宿主的 `*Evaluable` 字段：
   - `TModernWarfarePlayerXPCalculatorDescriptor #50`：`GameDurationXPEvaluable→#51→#57`、`VictoryLevelXPEvaluable→#52→#60`、`WinstreakMultiplierEvaluable→#53→#62`、`BonusEvaluable→#54→#67`、`TotalXPEvaluable→#55→#73`。
   - `TStrategicMapAutoResolveCalculatorDescriptor #113`：`MoralEvaluable→#114→#124`、`CohesionEvaluable→#115→#128`、`DeckValueEvaluable→#116→#132`、`TypeValueEvaluable→#117→#136`、`SupportBonusEvaluable→#118→#139`、`PartialResultEvaluable→#119→#145`、`TotalEvaluable→#120→#147`。
   - `TModernWarfareUnitDescriptorResource #113877`：`RangeIndexColorEvaluable→#113878→#113894`、`AccuracyEvaluable→#113879→#113899`、`AmmoCapacityIndexColorEvaluable→#113881→#113904`、`SpeedEvaluable→#113884→#113913`、`FuelCapacityIndexColorEvaluable→#113890→#113927`。
3. **读函数**：`TFunctionDeclaration._ShortDatabaseName` 得名 → `Params[i]` 的 `TAlias`（名+`ExpectedType`）→ 对 `TFunctionCall.EffectiveParams[i]` 的 getter 名/类 → 递归展开 `Code`，把 TAlias 当变量名读。不要用 `TFunctionCall._ShortDatabaseName` 当函数名（全是 `BinopCall_"[]"`）。
4. **只改一个函数先克隆**：17 个声明与 17 个 Code 根各自私有，但共享 TAlias（#77/#113931/#113932）、32 个对象跨函数闭包可达，且常量全局父更多（§4.3）。先克隆要改的叶子/子树与共享 TAlias；只把本函数的 Params 槽和**Code 中所有旧别名叶子**重指克隆体；再改值。不要原地改 #160、#180、#102、#95、#178、#106211、#194 等热常量。
5. **改结构**：克隆兼容的 Evaluable 子树（或整棵 Code 树）→ 改 `TFunctionDeclaration.Code`。如果换根类型（2Param↔3Param），确认子节点类型/元数；不要把 `TFunctionDeclaration` 当多个 statement 的列表。
6. **加参数**：在 `Params` 末尾加 `TAlias`（名字 + 原版 5 个 `ExpectedType` 之一）→ 在对应 `TFunctionCall.EffectiveParams` 同位置加 `TGetFromContext_*`（类型对应：float→Float、unsigned→U32、int→I32、bool→Bool、estring→String；Name 对齐）→ 在 Code 中引用新 alias。不要只改一边、不要重排只改一侧。
7. **新函数/新调用**：声明必须被 `TFunctionCall.Function` 指、call 必须被宿主 `*Evaluable` 字段指。最小接线：`host.Field → TFunctionCall{Function→新声明, EffectiveParams→匹配 getter 列表}`；函数体内每个 alias 属于 own `Params`，槽位数=EffectiveParams 长度。不要删掉仍被引用的声明/call。
8. **测试**：只对测试副本做；不写原 NDF、不启动游戏。验证改名/绑定/空常量/新增形参的规格见 §10；由 lead 统一测试通道执行。

---

## 8. 坑（pitfalls）

1. schema 只有 3 个属性：`_ShortDatabaseName` / `Code` / `Params`；**没有 `Name`**。题述 Name 就是 `_ShortDatabaseName`；别杜撰/查找 Name 属性。
2. 别把 `TFunctionCall._ShortDatabaseName` 当函数名：17 个 call 全是 `BinopCall_"[]"`；函数名在声明对象上。
3. 不是模块、不是单位字段：不在任何 `Modules`；T-34 闭包 0 个；`project.json` 0 个；`assemble_model` 无表达式 op。不能用 `/unit` 的“添加模块”挂载。
4. 不是所有 `Code` 都是 3Param：9 个 3Param、7 个 2Param、1 个 `TConstantInteger #160`。旧“10 个 3Param”口径错误；Moral/Cohesion/DeckValue 的根是 2Param，3Param 在 `Param1` 子树里。
5. `#136 TypeValueEvaluator` 的 3 个形参是**死形参**：`Code=#160` 从不引用任何 `TAlias`。改它们（或 call #117 的 EffectiveParams）不会改变输出，除非先改 Code。
6. `#160` 不是“Value=0 的常量”，是 0 属性的空 `TConstantInteger`；“当 0”是未实测推断。别给它补 Value、别原地改（36 个不同父/38 条边）。要测 0 就克隆为显式 `Value=0`，或把 `#136.Code` 指向克隆体。
7. 共享 `TAlias` 先克隆：#77（#60/#67）、#113931（#113894/#113899/#113904）、#113932（#113894/#113899）。只改一个函数的 Params 槽不够，Code 中旧 alias 叶子还指旧对象（若按对象指针绑定）。
8. 函数间共享常量/子表达式：32 个对象被 ≥2 个函数闭包可达——`#102=1`（7 函数）、`#160`（7）、`#95=2`（4）、`#178=3`（4）、`#180=1.0`（4）、`#194` 空 float（3）、`#106211=4`（3）、2Param `#113982`（3）等；全局父数更多（#106211 39 父、#102 34 父）。克隆之前别改。
9. Code 根 16/17 私有，但 `#136` 的 `#160` 是全局热共享（GFX 的 6 个 PV、NParam、2Param、3Param 都用）；改它绝不只影响 TypeValueEvaluator。
10. `Params` 与 `EffectiveParams` 按槽位对齐（45/45 lower() 同名同类型；12 个完全同、33 个仅大小写差）。不要重排/增删只改一边，也不要因大小写差异去“统一”。
11. 加/改形参三件套：`Params` 里的 TAlias、call 同槽的 `TGetFromContext_*`（匹配类型）、Code 中该 alias 的叶子。类型字面量只用 `float/int/unsigned/bool/estring`。
12. 求值由 `TFunctionCall` 发起：只有声明无人调用、或只有 call 删了 Function，都不会工作；必须把宿主字段指到新 call 才影响面板。TFunctionCall 深档未交前以本次数据对账为准。
13. 公式读法依赖未实测的枚举内码（ifte=30、round=37、2Param 31–38/266–268；空常量=0）。`_ShortDatabaseName` 与 Intrinsic 语义一致（高可信），不要按 TRAN 字面名改 `Intrinsic`。
14. 别把 `#113877` 整页 `*Evaluable` 都当函数：14 个 `*Evaluable` 字段中 5 个走 call→FD，另 9 个直接是 3Param（`#113880/#113882/#113883/#113885/#113886/#113887/#113888/#113889/#113891`）。
15. `TableString` 的 `_ShortDatabaseName` 是 STRG 下标（15/18/…）；修改要通过字符串池/编辑器，`schema_reference.samples` 只是下标。
16. 没有 `ReturnType` 字段；返回类型只能从表达式和宿主字段推断。`#113894/#113904/#113927` 的分支返回 0..4 整数分档，`Accuracy`/`Speed` 返回浮点公式值；改类型/运算符时要复核调用侧期望。
17. 不要用 T-34 或 `project.json` 验证本类：它们里 0 个本类。测试需先导入三个 host（#50/#113/#113877）与对应 call/alias/code 子树，或在通用 NDF 副本编辑器里做。

---

## 9. 证据与来源

### 9.1 证据（数据）

- **实例/属性**：17 个 `TFunctionDeclaration`（class_id 18）；prop 131/132/133 三个属性均 17/17 fill；顺序 17/17 一致；无 top-level / `ClassNameForDebug`。
- **名字**：17 个 `_ShortDatabaseName` 互不重复、全为 `*Evaluator`；STRG 下标 `15,18,20,24,30,54,58,62,66,69,75,77,29544,29547,29550,29554,29557`。
- **Code**：17 个不同根 — 3Param 9（`#74,#79,#81,#164,#173,#113930,#113933,#113940,#113972`）、2Param 7（`#76,#85,#148,#152,#156,#167,#113951`）、TConstantInteger 1（`#160`，属于 `#136`）。16 个根只被所属 FD 引用；`#160` 全局 38 边/36 父（3Param 23、2Param 5、PV 6、NParam 3 条、FD 1）。
- **Params**：45 槽 / 41 个 TAlias；长度直方图 1×3、2×6、3×4、4×2、5×2；槽位类型 float20/unsigned11/int10/estring3/bool1；唯一别名 float19/int10/unsigned10/bool1/estring1。
- **系统**：XP #50→5 个（13 槽 / 12 别名）；战略 #113→7 个（20 槽 / 20 别名）；UI #113877→5 个（12 槽 / 9 别名）；三个宿主各 1 个、top-level、0 入边。
- **call 对账**（与 deep-functioncall 独立一致）：17 个 call（`51–55、114–120、113878/113879/113881/113884/113890`）；全部 `_ShortDatabaseName=BinopCall_"[]"`；`Function` 17/17 一一指向 17 个声明；每个 call 恰 1 条入边；无嵌套调用；EffectiveParams 45 个、45 个不同对象、每对象 1 父、全 `TGetFromContext_*`；45/45 lower() 同名、类型匹配。
- **入/出边**：入 17 条全来自 `TFunctionCall.Function`；出 62 条（Code 17 + Params 45）→ 58 个不同目标（17 根 + 41 别名）；0 孤儿。
- **闭包**：17 个 FD 并集闭包 314（17 FD + 41 TAlias + 114 2Param + 83 3Param + 1 1Param + 29 TConstantFloat + 20 TConstantInteger + 9 TConstantWideString）；各函数闭包 4–121；宿主闭包（含宿主）63/94/374，函数子图 62/93/229。
- **共享**：3 个 TAlias 跨函数共享；32 个对象跨 ≥2 个函数闭包可达（`#102=1` 7、`#160` 7、`#95=2` 4、`#178=3` 4、`#180=1.0` 4、`#194` 3、`#106211=4` 3、`#113982` 3、`#113931` 3、`#77` 2、`#113932` 2 等）。
- **RTTI**：见 §1.1（14107–14113、14086–14089、14258–14259）。
- **T-34 / project**：T-34-85M 闭包 295 中 0 FD、0 TAlias、仅 1 个 2Param `#108478`；`project.json` 四类计数均为 0。
- **旧浅层文档**：`03-visual.md:210/240/241/254` 只在 TActionCall 的 NamedParams 提到 `TIntrinsicCall_2Param/NParam`，无 TFunctionDeclaration/TFunctionCall 专条；`00-overview.md` grep 无命中。
- **公式复核**：用 2Param/3Param 深档的算子语义（ifte、round、按枚举内码）对 17 个 Code 根递归渲染，与 `TIntrinsicCall_2Param.md` 附录 B 的 17 行一致；本次对 `function_bindings[].formula` 与 `TFunctionCall` 对账均一致。

### 9.2 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）
- `data/reports/schema_reference.json` → `TFunctionDeclaration`（objects 17；3 props 全 17/17 fill）
- `data/schema/unit_schema/class_schema_all.json` → `TFunctionDeclaration`（objects 17 / property_count 3）
- `data/ndf/everything.ndfbin` 只读解析（`core/ndf.py`、`core/ndf_explore.py`、`core/nest_graph.py`）：17 实例、62 出边、17 入边、314 并集闭包
- `docs/UNIT_SCHEMA.md:378`（TFunctionDeclaration | 17 | 3 | _ShortDatabaseName, Code, Params）、`:377`（TFunctionCall）、`:347`（TAlias）
- `docs/NDF_DATA_GRAMMAR.md` §1.2/§1.3–1.4（TableString=STRG 下标、ObjectReference 弱类型、List；:50–79）
- `archive/shelved/reverse_engineering/re_rtti.txt:14107–14113`、`:14086–14089`、`:14258–14259`
- `docs/modules/deep/TAlias.json` / `TAlias.md`（41 别名、45 槽、3 共享、17 个 function_bindings、45/45 逐位对齐）
- `docs/modules/deep/TIntrinsicCall_2Param.md` 附录 B / `TIntrinsicCall_2Param.json`（17 公式）
- `docs/modules/deep/TIntrinsicCall_3Param.md` / `.json`（9 个 3Param Code 根；ifte 语义与宿主）
- `docs/modules/deep/TConstantInteger.md` / `.json`（`#160` 全局 38 边/36 父；空常量；`#136.Code`）
- `docs/modules/deep/TConstantFloat.md` / `.json`（`#180/#194` 等共享与用途）
- `docs/modules/deep/TGetFromContext_Float.md`（float 槽；调用侧 getter 对齐）
- 对账：`deep-functioncall` 2026-12-21 消息（17 call/17 FD 一一对应、无嵌套、45 EffectiveParams 全 TGetFromContext_* 且不同 id 单父、Code 9/7/1）；本档直接解析一致；`TFunctionCall.json` 尚未落盘
- `docs/modules/03-visual.md:210/240/241/254`；`docs/modules/00-overview.md`（grep 无命中）
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`（全文读过；grep `TFunctionDeclaration|TFunctionCall|TAlias|Evaluable|IntrinsicCall` 无命中）；`archive/research/rd_mod-src/development/docs/*.md` 全量 grep 无命中
- web_search：`"TFunctionDeclaration" "Evaluable" Wargame Red Dragon`、`"TFunctionCall" "TFunctionDeclaration" NDF`、`Wargame Red Dragon NDF Evaluable function declaration modding` → 无相关公开资料
- `data/editor/project.json`（四类字符串 0 次）；`core/assemble_model.py`（无表达式 op）

---

## 10. 待测实验（全部 `not_run`；只写规格，由 lead 统一测试通道执行）

1. **`fndecl_t01_code_pointer_and_empty_const`** — `not_run`
   - **what**：验证 `Code` 是函数体且空 TConstantInteger #160 当 0：测试副本中 (a) 克隆 #160 为显式 `TConstantInteger{Value=0}`，把 #136 TypeValueEvaluator 的 `Code` 指向它，比较 #117 TypeValueEvaluable 与 #120 TotalEvaluable 在同一组上下文下与未改前是否一致；(b) 再把 #136.Code 指向克隆的 #102（Value=1），看 #117/#120 是否随之 +1。
   - **result**：未运行。若 (a) 一致、(b) 变 1，则 Code 是函数体且 #160 读作 0；若 (a) 报错/不同，则空常量另有默认/错误路径。勿改原 #160（36 个父）。
2. **`fndecl_t02_params_slot_alignment`** — `not_run`
   - **what**：验证 Params 与 EffectiveParams 按槽位而非按名绑定：只交换 TFunctionCall #113879 的 EffectiveParams[1]（#113896 parHitProbability）与 [2]（#113897 parRange），不改声明 #113899 的 Params 和任何 Name；用 parAmmoType='Artillery' 与其它弹药、给定 parRange/parHitProbability/parDispersionAngle 的上下文比较 AccuracyEvaluable #113899。
   - **result**：未运行。若按槽位，Artillery 分支的 parRange 与 parHitProbability 会互换、输出改变（或触发类型/名校验错误）；若按名绑定则基本不变。可判定绑定机制。
3. **`fndecl_t03_function_name_runtime_role`** — `not_run`
   - **what**：验证 `_ShortDatabaseName` 是否参与运行时查找：测试副本把 #57 GameDurationXPEvaluator 的 `_ShortDatabaseName` 改为 `GameDurationXPEvaluator_renamed`（TFunctionCall #51.Function 指针不动），同输入比较 #51 GameDurationXPEvaluable 的输出。可在 #136 上重复（改 #136 名，读 #117）。
   - **result**：未运行。若输出不变，名字只作调试/编辑标签、调用靠对象指针；若解析失败/输出变默认，则名字是运行时键，改名必须同步引用/加载表。
4. **`fndecl_t04_shared_leaf_clone`** — `not_run`
   - **what**：验证函数跨闭包共享常量与隔离方法：测试副本把 #180（1.0，4 个函数闭包共享，全局 20 父）的 Value 原地改为 2.0，比较 MoralEvaluator #124、Cohesion #128、DeckValue #132（1.0/max → 2.0/max）与 SupportBonus #139（1.0 → 2.0）以及非函数宿主（GFX）是否一起变；然后恢复，克隆 #180 为 2.0，仅把 #139.Code(#164).Param1 重指克隆，确认只有 #139 变。
   - **result**：未运行；若原地改导致多函数/GFX 联动、克隆后只变 #139，则证明共享与克隆的必要性。仅测试副本，绝不写原 NDF。
5. **`fndecl_t05_add_unused_param`** — `not_run`
   - **what**：验证新增形参的接线规则：给 #147 TotalEvaluator 与 #120 TotalEvaluable 末尾同时追加一套：新 TAlias（如 extraUnused:float）、新 TGetFromContext_Float（Name=ExtraUnused，克隆 #146）、#120.EffectiveParams 追加该 getter；不改 Code。比较 #120 输出与原始。
   - **result**：未运行。若输出/加载不变，说明可加未用形参并验证 Params/EffectiveParams 同长同型；若报错，说明槽位数/使用需严格一致。失败时再用新别名替换 Code 中一个叶子，确认使用路径。
6. **`fndecl_t06_call_reuse_declaration`** — `not_run`
   - **what**：验证一个 TFunctionDeclaration 能否被多个 TFunctionCall 共用：测试副本把 TFunctionCall #53（WinstreakMultiplierEvaluable，1 个 U32 EffectiveParams）的 Function 改为 #57 GameDurationXPEvaluator（1 个 unsigned 形参），看 #53 字段能否用 InWinstreak 的值算出 GameDuration 公式，以及是否触发名称/类型校验。
   - **result**：未运行。若成功，说明声明可共享（当前数据只是 1:1 惯例）；若报错/回退，说明引擎要求函数名/调用关系校验。不要拿未克隆的 #57 做长期改动。

---

## 11. 未解问题

1. `_ShortDatabaseName` 到底是运行时查找键还是纯标签？改名 #57 是否影响 #51 的求值（fndecl_t03）未测。
2. Params 与 EffectiveParams 是按槽位、按名，还是两者校验？ExpectedType 是否在运行时限类型/强制转换？数据 45/45 对齐支持槽位模型但未实测（fndecl_t02）。
3. 空 TConstantInteger #160 作为求值结果/比较操作数时是否读作 0（还是 C++ 默认/报错）？#136 TypeValueEvaluator 是“故意恒 0”还是占位/历史遗留？
4. TFunctionDeclaration 没有 ReturnType/Flags 字段；求值结果类型如何决定？操作数类型不匹配（如 int 槽做 float 除法）时引擎是拒绝、截断还是自动转换？
5. 目前 17 个声明与 17 个 call 是严格 1:1、全员有入边且非 top-level；引擎是否允许多个 call 共享一个声明、未被调用的声明、或把声明放 top-level？未知（fndecl_t06）。
6. Code 根是否可以是任意 Evaluable（例如把 2Param/1Param 放到原本 3Param 的函数）？还是必须 root 可求值为声明期许的类型？无字段可证。
7. 为什么 TypeValueEvaluator #136 有 3 个 float 形参却在 Code 中 0 次使用（死形参）？是 UI/战略结算的临时占位，还是曾有公式被删？
8. 为什么 17 个 TFunctionCall 的 `_ShortDatabaseName` 全是 `BinopCall_"[]"`（通用调用包装的标签）？它是否参与求值/调试，还是只是导出名？待 TFunctionCall 深档或实验。
9. 17 个声明各只服务一个宿主字段；这些字段在游戏里的求值时机/频率/缓存、缺失时回退值是未知（本轮仅静态数据）。
10. 公式读法的 ifte、round、compare/logical 运算符内码来自 TIntrinsicCall 2Param/3Param 深档的高可信推断（30 ifte、37 round、31–38/266–268 等），未进游戏；`<none>`=0 同样是推断。
11. 字段/类名在 RTTI 中位于 `Evaluable::Eugen`，但引擎是否把这些声明与 `TFunctionCall` 当作同家族可执行对象来绑定（还是另有加载器转换）未反编译证明。
12. 源码/社区侧对 TFunctionDeclaration/TFunctionCall 没有公开文档（grep 与 web_search 无相关）；将来补到官方/社区资料后需复核公式读法与命名。
13. 本库只检到 17 个实例（everything.ndfbin）；其它发行版/资料片是否在本类上更多实例、或是否复用同一命名约定未知（超出本轮数据范围）。
14. 17 个 `_ShortDatabaseName` 在类内唯一，但全库跨类是否重名、引擎是否只在 Evaluable 命名空间内查找，未测。

---

## 附录 A — 自检 / 复现

只读脚本（`%TEMP%` 或 inline；未写 NDF、未启动游戏）：

```python
import sys, os, collections
sys.path.insert(0, r"core")
import ndf
n = ndf.load(r"data/ndf/everything.ndfbin")
pname = {p.id: p.name for p in n.properties}
byid = {o.id: o for o in n.objects}
cls = n.classes
fd = [o for o in n.objects if o.class_id == cls.index("TFunctionDeclaration")]
assert len(fd) == 17
for o in fd:
    d = {pname[p]: v for p, v in o.props}
    assert sorted(d) == ["Code", "Params", "_ShortDatabaseName"]
    assert len(o.props) == 3 and not o.top
    assert cls[byid[d["Code"].value[0]].class_id] in (
        "TIntrinsicCall_3Param", "TIntrinsicCall_2Param", "TConstantInteger")
print(collections.Counter(
    cls[byid[{pname[p]: v for p, v in o.props}["Code"].value[0]].class_id] for o in fd))
# -> TIntrinsicCall_3Param 9, TIntrinsicCall_2Param 7, TConstantInteger 1
alias_slots = [(o.id, i, x.value[0]) for o in fd for i, x in
               enumerate({pname[p]: v for p, v in o.props}["Params"].items)]
print(len(alias_slots), len({x[2] for x in alias_slots}))  # -> 45 41
print(collections.Counter(len({pname[p]: v for p, v in o.props}["Params"].items) for o in fd))
# -> {1: 3, 2: 6, 3: 4, 4: 2, 5: 2}
```

其他对账数字：

- 17 个 call 的 `Function` 目标集合 == 17 个 FD id 集合；每个 FD 恰 1 条入边。
- 45 个 `EffectiveParams` id 互不相同、每个 1 父；45/45 与 Params 槽 lower() 同名 + `TGetFromContext_*` 类型对应。
- 17 个 Code 根彼此不同；`#160` 的全局入边 38 条 / 36 个不同父。
- 17 个 FD 并集闭包 314；宿主闭包（含宿主）63/94/374；函数子图 62/93/229；跨函数共享闭包对象 32。

## 附录 B — 与旧档 / 其它深档的对账

| 说法 | 本档结论 |
|---|---|
| 旧 2Param 浅档“17 个函数里 10 个 Code=3Param” | 错；实测 **9 个 3Param + 7 个 2Param + 1 个 TConstantInteger #160**。Moral/Cohesion/DeckValue 的 Code 是 2Param，内嵌 3Param。 |
| schema_reference `_ShortDatabaseName.samples = 15/18/20` | 那是 STRG 下标，不是函数名；真实名 `GameDurationXPEvaluator` 等。 |
| 题述“Name” | schema 无 Name；即 `_ShortDatabaseName`。 |
| `TFunctionCall._ShortDatabaseName` | 17/17 都是 `BinopCall_"[]"`，不是函数名；与 `TFunctionDeclaration` 的名字区分。 |
| TFunctionCall 独立对账（deep-functioncall） | 17/17 一致；无嵌套；45 EffectiveParams 全 TGetFromContext_*、不同 id、单父；Code 9/7/1。 |
| TAlias 深档 | 45 槽 / 41 别名 / 3 共享 / 45 个 EffectiveParams 对位 / 17 function_bindings —— 完全一致；本档新增 declaration 视角的 `Code` 根统计、系统闭包与修改规程。 |

---

*作者：deep-functiondecl · 2026-12-21 · 未启动游戏、未改 NDF；只写本档 JSON/MD 与 %TEMP% 只读脚本。*
