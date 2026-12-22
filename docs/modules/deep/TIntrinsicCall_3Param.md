# TIntrinsicCall_3Param · 三元内建调用（Evaluable 三目条件 ifte）（深度档案）

> 状态：`needs_test`（静态数据 + 文档/RTTI/本地化研究完成，未进游戏） · 置信度：**确定（结构 / 分布 / 公式形态）；`Intrinsic` 内码解释为高可信推断** · 作者：`deep-intrinsic3` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + 仓库文档 + RTTI + 本机 `.dic`。
> **没有启动游戏；下文 tests 全部是待执行规格（not_run）。**
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`。

---

## 0. 一句话

`Eugen::Evaluable` 表达式树里的**三元节点**，124 个实例**全部按 `IF(Param0){Param1}ELSE{Param2}` 使用（ifte）**：`_ShortDatabaseName` 统一 `BinopCall_"[]"`，`Intrinsic` 统一 `TRAN[30] EvaluableIntrinsics`（按枚举内码 30 = `ifte`）。它不是单位模块、没有顶层实例；124 个全挂在 **3 个宿主系统 / 21 个字段**上：XP 计算器 `#50`（3）、战略自动结算 `#113`（7）、现代战争 UI 资源 `#113877`（114）。**T-34-85M 可达闭包里 0 个**。

- **124 个**（与 `schema_reference.json` 一致），**5/5 属性填满**：`_ShortDatabaseName`、`Intrinsic`、`Param0`、`Param1`、`Param2`；无 `ClassNameForDebug`，无 TOPO 顶层。
- 两个关键字段都**只有 1 种值**：`BinopCall_"[]"` ×124；`Intrinsic` 原始值 30 ×124（`n.trans[30]="EvaluableIntrinsics"`）。
- **入边 127 条**（其中 3Param 内部 106：Param2 90 + Param1 16 边/13 个节点；TFunctionDeclaration.Code 9；2Param.Param1 3；#113877 的 9 个字段各 1）。**124/124 有入边**，0 孤儿。
- **出边 372 条 → 242 个不同目标**，0 悬空；只落在 Evaluable 节点 / 常量 / TAlias / localisation token 上。**没有 TActionCall、TPinnableValue、NParam 直接边**。
- **只有 2 个 3Param 被多个父对象共享**：`#114040`（Canon 与 Artillery 两支共用）、`#114151`（Grenade / LAW / Rocket 三支共用），都在 `AmmoCapacityIndexColorEvaluator` 内。
- ⚠ 本类 `_ShortDatabaseName` 不是运算符；`Intrinsic` 也不是 `n.trans[30]` 字面的 “EvaluableIntrinsics” 函数——见 §1.2、§2.1。

---

## 1. 它做什么：Evaluable 的三目（ifte）

### 1.1 语义与证据

RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：

- `14112`：`TIntrinsicCall_3Param@Evaluable@Eugen`（`14110–14113` 是 1/2/3/NParam 四兄弟）；
- `14465`：`TTernaryIntrinsic@Evaluable@Eugen`；`14477`：`TIfThenElse@Evaluable@Eugen`；
- `14470–14473`：`TNamedBinaryFold/NAry/Unary/BinaryIntrinsic`；`2522–2524`：`TUnaryIntrinsic/TIntrinsic/TBinaryIntrinsic`（另一套通用 intrinsic 机制）。

它求值 3 个 Evaluable 子节点，按 **Param0 条件 → 真取 Param1 / 假取 Param2** 返回其中一个。**21 个宿主字段的公式全部可这样还原**（不是数组下标 `[]`）：

```text
GameDurationXPEvaluator #57 (Code #74):
  IF((((1 - ((35.0 - inGameDuration) / 35.0)) * 100) > 100)) {100} ELSE {((1 - ((35.0 - inGameDuration) / 35.0)) * 100)}

WinstreakMultiplierEvaluator #62 (Code #79):
  IF((((inWinstreak / 10.0) + 1) > 2)) {2} ELSE {((inWinstreak / 10.0) + 1)}

BonusEvaluator #67 (Code #81):
  IF(inTheMoreTheBest:bool) { ((inGameDurationXP*inWinStreakMultiplier)/1000.0)*inPercent }
  ELSE { ((inGameDurationXP*inWinStreakMultiplier)/1000.0)*(100-inPercent) }

SupportBonusEvaluator #139 (Code #164, else → #181):
  IF(firstSupportPawn > secondSupportPawn) {1.0}
  ELSE IF(firstSupportPawn < secondSupportPawn) {-1.0}
  ELSE {<float:none>}

TotalEvaluator #147 (Code #173, else → #185):
  IF(5 < U(partialEvaluation)) {5}
  ELSE IF(U(partialEvaluation) < -5) {-5}
  ELSE {U(partialEvaluation)}          U = 唯一 TIntrinsicCall_1Param #196（raw 37；推断=round）

AccuracyEvaluator #113899 (Code #113933):
  IF(parAmmoType == 'Artillery') { parRange / (parDispersionAngle * 100000) }
  ELSE { parHitProbability * 20 }
```

另 3 个**嵌在 2Param.Param1 里的 3Param** 是除零守卫：`MoralEvaluator #124 → #148 → #175.Param1 → #187 = IF(maxBattalionMoral == 0){0}ELSE{1.0/maxBattalionMoral}`；`#189`（Cohesion，经 #128→#152→#176）、`#191`（DeckValue，经 #132→#156→#177）同形。**这 3 个的父是 2Param，不是顶层 Code。**

### 1.2 ⚠ `Intrinsic = 30`：枚举内码，不是 TRAN 字面名（高可信推断）

124/124 的 `Intrinsic` 原始值都是 **30**，`n.trans[30]="EvaluableIntrinsics"`（这是枚举类型名/命名空间名，不是函数名）。把 4 个兄弟类的原始值放在一起，可以看到一个统一的**枚举内码**模型：

| 内码 | 运算 | 出现在 | 2Param 短名 / 实例数 |
|---:|---|---|---|
| **30** | **ifte（三目）** | **3Param ×124** | — |
| 31 | IntrinsicOperatorMul | 2Param | `"*"` ×20 |
| 32 | IntrinsicOperatorGreater | 2Param | `">"` ×8 |
| 33 | IntrinsicOperatorAdd | 2Param | `"+"` ×8 |
| 34 | IntrinsicOperatorSub | 2Param | `"-"` ×6 |
| 35 | IntrinsicOperatorDiv | 2Param | `"/"` ×10 |
| 36 | IntrinsicOperatorLesser | 2Param | `"<"` ×68 |
| 37 | round | 1Param #196 ×1 | — |
| 38 | IntrinsicOperatorEqual | 2Param | `"=="` ×18 |
| 266 | IntrinsicOperatorAnd | 2Param | `"&"` ×19 |
| 267 | IntrinsicOperatorGreaterEqual | 2Param | `">="` ×18 |
| 268 | IntrinsicOperatorOr | 2Param | `"|"` ×2 |
| 182 | ?（NParam 的 WSD 写 `ToVector`） | NParam ×2 | — |

**为什么不是 TRAN 下标**：`n.trans[31..39] = ifte, Mul, Greater, Add, Sub, Div, Lesser, round, Equal`，而 2Param 的 `*` 原始值是 31（对 TRAN 名 = ifte）、`<` 是 36（= Div）……每个算术/比较运算都比“正确 TRAN 下标”少 1；逻辑运算少 14（266→280 And、267→281 GreaterEqual、268→282 Or）。而 `TRAN[280..282]` 的这三个名字在原版又被别的类当枚举值使用（`TGfxDescriptorTexte.FreeTypeGenerator` 用 280、`TGfxDescriptorPath.Material` 用 281、`TUITacticalShootingCursorResource.UILayer` 用 282），`TRAN[266..268]` 是 UI 图层名——说明它们只是同名 TRAN 字符串。**因此 `Intrinsic` 应按枚举内码读，而不是按 `n.trans[value]` 的名字读。**

旁证：
- 1Param 唯一实例 `#196` 的原始值 **37** → 内码 37 = `round`（若按 TRAN 字面则误读为 `IntrinsicOperatorLesser`）。它正是 TotalEvaluator 里的 `U(partialEvaluation)`；`round(partialEvaluation)` 的读法比旧档的 “`[group ...]`” 更合理。
- `TIntrinsicCall_NParam` 的 2 个实例原始值都是 182，而 WSD 文本写的是 `Intrinsic : $/System/EvaluableIntrinsics/ToVector`（`ToVector` 的 TRAN 下标是 194，`n.trans[182]=FX_Binder_Deplacement_Roues`）。这只能说明 raw 不是“TRAN 下标”。
- moddingSuite 的读取器（`archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Model/Ndfbin/Types/NdfTypeManager.cs:95-97`）也是 `new NdfTrans(mgr.Trans[id3])`——字面把 raw 当下标，所以工具里显示的名字会错位。

> 结论（实用）：**`Intrinsic` 30 读作 `ifte`（三目）；`_ShortDatabaseName = BinopCall_"[]"` 只是形状标签。** 复制 3Param 时两个字段原样照抄。未做运行时验证（见 tests）；
> 旧 2Param 档案的“`Intrinsic` 10 对全错位、短名才是语义”可以更简单地解释为**枚举内码 vs TRAN 下标的解码假象**——2Param 的两个字段其实一致。

---

## 2. 声明属性（全部 5 个）

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `_ShortDatabaseName` | `TableString` | **124 / 124** | 统一的调用形状名 `BinopCall_"[]"`（唯一值，STRG 13）。不是运算符。 |
| `Intrinsic` | `TransTableReference` | **124 / 124** | 原始值 30（TRAN[30] `EvaluableIntrinsics`）；枚举内码读作 `ifte`。唯一值。 |
| `Param0` | `ObjectReference` | **124 / 124** | 条件（bool）：123 个 2Param + 1 个 `TAlias #84 inTheMoreTheBest:bool`。 |
| `Param1` | `ObjectReference` | **124 / 124** | then 分支；124 条边/124 个不同目标（无共享）。 |
| `Param2` | `ObjectReference` | **124 / 124** | else 分支；124 条边/103 个不同目标（90 条继续 3Param）。 |

schema_reference：`objects: 124`；5 属性全部 `used=124,total=124,fill=1.0`；`_ShortDatabaseName.samples=["13"]` 是字符串下标（`n.strings[13]="BinopCall_"[]""`）。只读重解析：**124 个对象全都有且仅有这 5 个属性**。

### 2.1 `_ShortDatabaseName` / `Intrinsic` 的唯一取值

- `_ShortDatabaseName`：`BinopCall_"[]"` ×124（没有第二种值）。2Param 的同一字段写的是真运算符（`BinopCall_"<"` 等），1Param/3Param 都写泛化的 `[]`。schema 的通用释义“内部短名（Descriptor_ 前缀）”是对所有类的套话，**不适用**。
- `Intrinsic`：原始值 30（显示 `TRAN[30] EvaluableIntrinsics`）×124（没有第二种值）。内码 30 = `ifte`。
- **如何新建/改写**：从现有 3Param 克隆后 5 属性原样保留；不要按 `n.trans` 名字去“纠正” Intrinsic，也不要把它换成 2Param 的短名。

### 2.2 `Param0`（条件）的类型分布

| 目标类 | 边 | 不同 |
|---|---:|---:|
| `TIntrinsicCall_2Param` | 123 | 105 |
| `TAlias` | 1 | 1（#84 `inTheMoreTheBest:bool`） |

123 个 2Param 条件的运算符：`<` **63**、`==` **24**、`&` **22**、`>=` **8**、`>` **4**、`|` **2**。典型：`(ctx.parNumber >= 0) & (ctx.parNumber < 3)`（#113900）、`parAmmoType == 'Artillery'`（#113982）、`ctx.parSpeed >= 0`（#113954）。**唯一非 2Param 条件**是 #81 BonusEvaluator 直接读 bool 别名 #84。

### 2.3 `Param1`（then）的类型分布

| 目标类 | 边 | 不同 | 典型 |
|---|---:|---:|---|
| `TConstantInteger` | **79** | 8 | `#160` 空×20、`#95`=2×19、`#102`=1×18、`#178`=3×18、`#106211`=4×1、`#92`=100×1、`#184`=5×1、`#198`=-5×1 |
| `TConstantLocalisationToken` | 25 | 11 | None/Bad/Medium/Good/Very good/Exceptional/Poor/Very big/Big/Medium/Small |
| `TIntrinsicCall_3Param` | **16** | 13 | 嵌套档位（#113980、#113989、#114031、#114040、#114078、#114090、#114117、#114142、#114151、#114167、#114177、#114190、#114210） |
| `TIntrinsicCall_2Param` | 2 | 2 | #97（Bonus then）、#113983（Accuracy then） |
| `TConstantFloat` | 2 | 2 | #180=1.0、#193=-1.0 |

### 2.4 `Param2`（else）的类型分布

| 目标类 | 边 | 不同 | 典型 |
|---|---:|---:|---|
| `TIntrinsicCall_3Param` | **90** | 90 | else-if 链（所有 90 个都不同，无共享） |
| `TConstantInteger` | 20 | 2 | `#106211`=4 ×17、`#160` 空 ×3 |
| `TIntrinsicCall_2Param` | 7 | 7 | #93、#96、#98、#200、#202、#204、#113984 |
| `TConstantLocalisationToken` | 5 | 2 | #114097 Exceptional ×4、#114046 Very small ×1 |
| `TConstantFloat` | 1 | 1 | #194（空 float；#181 的 else） |
| `TIntrinsicCall_1Param` | 1 | 1 | #196（`round(partialEvaluation)`；#185 的 else） |

**合计**：Param1 无共享；Param2 的 90 个 3Param 无共享。出边 372 条 → 242 个不同目标（详见 §4.2）。
**唯一共享的 3Param 自身**（作为别人的 Param1）：`#114040` 被 `#113990`(Canon) 与 `#114091`(Artillery) 共用；`#114151` 被 `#114127`(Grenade)、`#114178`(LAW)、`#114198`(Rocket) 共用。

### 2.5 共享常量 / token（改前必看）

3Param 的出目标中被 ≥2 个 3Param 引用的有 28 个：

- 常量：`#160`（空 int）**23** 边、`#95`（2）19、`#102`（1）18、`#106211`（4）18、`#178`（3）18。
- token：`#114097` Exceptional 6、`#113909` Bad 4、`#113998` Good 4、`#114049` Very good 4、`#113917` None 3、`#113949` Medium 3。
- 2Param 条件：`#113982`（`parAmmoType == 'Artillery'`）3、`#114187` 3、`#114205` 3；`#114084`、`#114113`、`#114119`、`#114125`、`#114141`、`#114149`、`#114158`、`#114166`、`#114173`、`#114189`、`#114209`、`#114217` 各 2。
- 3Param：`#114040` 2、`#114151` 3。

**全局共享更大**（含 3Param 以外的父；改前务必克隆）：

| 常量 | 总父数 | 来自 3Param | 来自其它类 |
|---|---:|---:|---|
| `#106211` = 4 | **39** | 18 | TActionCall 19、2Param 2 |
| `#178` = 3 | **39** | 18 | TActionCall 16、2Param 5 |
| `#160` 空 int | **38** | 23 | 2Param 5、TPinnableValue 6、NParam 3、TFunctionDeclaration 1（#136 TypeValueEvaluator） |
| `#102` = 1 | **36** | 18 | 2Param 6、TPinnableValue 6、TActionCall 3、NParam 3 |
| `#95` = 2 | **32** | 19 | 2Param 5、TActionCall 8 |
| `#180` = 1.0 | 20 | 1 | 2Param 3、TActionCall 12、TPinnableValue 4 |
| `#194` 空 float | 19 | 1 | 2Param 6、TActionCall 11、TPinnableValue 1 |
| `#184` = 5 | 15 | 1 | 2Param 3、TActionCall 9、TPinnableValue 2 |
| `#92` = 100 | 5 | 1 | 2Param 3、TActionCall 1 |
| `#198` = -5 | 2 | 1 | 2Param 1 |

阈值也跨评测器共享：`#114003`=60.0 同时用于 Speed 的 `<60`（#113956）与 Optics 的 `<60`（#113963）；`#114057`=80.0 同时用于 Speed 80 与 Optics 80。

---

## 3. 124 实例分布：3 个宿主系统

### 3.1 按系统（可达闭包）

| 宿主系统 | 根对象 | 3Param 数 | 2Param 数 | 对象闭包 | 主要函数/字段 |
|---|---|---:|---:|---:|---|
| XP 计算 | `TModernWarfarePlayerXPCalculatorDescriptor #50`（16 属性，5 个 `*Evaluable`→TFunctionCall #51–55） | **3** | 18 | 63 | GameDurationXPEvaluator #57、WinstreakMultiplierEvaluator #62、BonusEvaluator #67（#60 VictoryLevelXP 与 #73 TotalXP 的 Code 是 2Param，不经 3Param） |
| 战略自动结算 | `TStrategicMapAutoResolveCalculatorDescriptor #113`（7 属性，7 个 `*Evaluable`→TFunctionCall #114–120） | **7** | 23 | 94 | Moral #124（#187）、Cohesion #128（#189）、DeckValue #132（#191）的 3 个守卫；SupportBonus #139（#164/#181）；Total #147（#173/#185）。TypeValue #136（Code=#160 常量）与 PartialResult #145（Code=2Param）无 3Param |
| 现代战争 UI 资源 | `TModernWarfareUnitDescriptorResource #113877`（唯一实例，32 属性，**0 入边**） | **114** | 130 | 374 | 4 个有 3Param 的 TFunctionCall（Range 40 / Accuracy 1 / AmmoCapacity 28 / FuelCapacity 4）+ 9 个直接字段 41 个；SpeedEvaluator #113913 的 Code 是 2Param（0 个 3Param） |
| **合计** | | **124** | 151（3Param 闭包） | — | |

- **ID 两簇**：`74–205` 有 **10** 个（全部 XP + 战略：74,79,81,164,173,181,185,187,189,191）；`113880–114231` 有 **114** 个（现代战争 UI）。
- **17 个 TFunctionDeclaration** 的 Code 类型实测：**3Param 9、2Param 7、TConstantInteger 1（#136→#160）**；17 个 TFunctionCall 与之 1:1。旧 2Param 档案写“10 个 Code 是 3Param”是误计（应为 9）。

### 3.2 21 个宿主字段（3Param 的根）

**12 个 TFunctionDeclaration / 3Param 根字段**：

| # | 函数 / 根 | 3Param 数 | 3Param ID |
|---:|---|---:|---|
| 57 | GameDurationXPEvaluator | 1 | 74 |
| 62 | WinstreakMultiplierEvaluator | 1 | 79 |
| 67 | BonusEvaluator | 1 | 81 |
| 124 | MoralEvaluator | 1 | 187（Code=2Param #148，3Param 在 2Param.Param1） |
| 128 | CohesionEvaluator | 1 | 189（Code=#152） |
| 132 | DeckValueEvaluator | 1 | 191（Code=#156） |
| 139 | SupportBonusEvaluator | 2 | 164, 181 |
| 147 | TotalEvaluator | 2 | 173, 185 |
| 113894 | RangeIndexColorEvaluator | 40 | 见附录 A |
| 113899 | AccuracyEvaluator | 1 | 113933 |
| 113904 | AmmoCapacityIndexColorEvaluator | 28 | 见附录 A |
| 113927 | FuelCapacityIndexColorEvaluator | 4 | 113972, 114023, 114067, 114108 |

**#113877 的 9 个直接字段 / 3Param 根**（`TModernWarfareUnitDescriptorResource`，括号=数量）：

| 字段 | 数量 | 3Param ID |
|---|---:|---|
| AccuracyAndHEAPPowerAndArmorIndexColorEvaluable | 4 | 113880, 113901, 113939, 113987 |
| SizeTokenEvaluable | 4 | 113882, 113907, 113945, 113995 |
| ECMTokenEvaluable | 5 | 113883, 113910, 113950, 113999, 114050 |
| SpeedIndexColorEvaluable | 4 | 113885, 113915, 113957, 114005 |
| StabilizerTokenEvaluable | 5 | 113886, 113918, 113960, 114008, 114056 |
| OpticsTokenEvaluable | 6 | 113887, 113920, 113964, 114013, 114059, 114102 |
| SealthTokenEvaluable | 5 | 113888, 113922, 113967, 114016, 114061 |
| AutonomyIndexColorEvaluable | 4 | 113889, 113924, 113971, 114021 |
| LogisticCapacityIndexColorEvaluable | 4 | 113891, 113929, 113978, 114026 |

合计 **83 + 41 = 124**。`#113877` 的另外 5 个 TFunctionCall 字段是 `RangeIndexColorEvaluable`(→#113878→#113894)、`AccuracyEvaluable`(→#113879→#113899)、`AmmoCapacityIndexColorEvaluable`(→#113881→#113904)、`SpeedEvaluable`(→#113884→#113913，无 3Param)、`FuelCapacityIndexColorEvaluable`(→#113890→#113927)。

### 3.3 顶层 / 嵌套 / 深度

- **顶层 3Param（父不是表达式）= 18**：9 个 `TFunctionDeclaration.Code` 根（#74, #79, #81, #164, #173, #113930, #113933, #113940, #113972）+ 9 个 `#113877` 字段（#113880, #113882, #113883, #113885, #113886, #113887, #113888, #113889, #113891）。
- **没有 3Param 父的 3Param 根 = 21**：再加 #187/#189/#191（父是 2Param.Param1，但它们是 3Param 子树的根）。
- **嵌套在别的 3Param 下 = 106**：Param2 90 个（90 个不同）、Param1 13 个不同（16 条边）、另 3 个来自 2Param.Param1（#187/#189/#191）。
- 21 棵 3Param 树的**深度**（根=0）：0 层 21 个、1 层 16、2 层 16、3 层 18、4 层 13、5 层 10、6 层 9、7 层 8、8 层 6、9 层 4、10 层 2、11 层 1（最大 11 层，在 RangeIndexColor 的 else 链末端）。**无环**。
- 3Param 闭包 = **398 个对象 / 10 类**：`TIntrinsicCall_2Param` 151、`TIntrinsicCall_3Param` 124、`TConstantFloat` 49、`TConstantInteger` 23、`TAlias` 19、`TConstantLocalisationToken` 12、`TGetFromContext_Float` 9、`TConstantWideString` 9、`TIntrinsicCall_1Param` 1（#196）、`TGetFromContext_I32` 1（#113985 parNumber）。151/177 个 2Param 在本闭包内；不在的 26 个：7 个 Code 根（#76/#85/#148/#152/#156/#167/#113951）、6 个 parRadius（含 #108478）、#175/#176/#177 三个“父”节点，以及 XP Total 与 PartialResult 的中间 2Param。

---

## 4. 引用关系

### 4.1 入边（谁引用它）—— 127 条，124/124 有入边

| 父类.属性 | 边 | 不同 3Param 目标 | 说明 |
|---|---:|---:|---|
| `TIntrinsicCall_3Param.Param2` | 90 | 90 | else-if 链 |
| `TIntrinsicCall_3Param.Param1` | 16 | 13 | 嵌套 then（#114040×2、#114151×3） |
| `TFunctionDeclaration.Code` | 9 | 9 | #57→#74、#62→#79、#67→#81、#139→#164、#147→#173、#113894→#113930、#113899→#113933、#113904→#113940、#113927→#113972 |
| `TIntrinsicCall_2Param.Param1` | 3 | 3 | #175→#187、#176→#189、#177→#191（Moral/Cohesion/DeckValue 的守卫） |
| `TModernWarfareUnitDescriptorResource` 的 9 个字段 | 9 | 9 | 见 §3.2 表（每个字段 1 条） |
| **合计** | **127** | **124** | 0 孤儿、0 top-level |

**多父对象（只有 2 个）**：`#114040` ← `#113990`(Canon).Param1、`#114091`(Artillery).Param1；`#114151` ← `#114127`(Grenade).Param1、`#114178`(LAW).Param1、`#114198`(Rocket).Param1。
**没有** 来自 TActionCall / TFunctionCall / TPinnableValue / TGetFromContext_* 的入边。

### 4.2 出边（它引用谁）—— 372 条 → 242 个不同目标

| 目标类 | 边 | 不同 | 说明 |
|---|---:|---:|---|
| `TIntrinsicCall_2Param` | 132 | 114 | Param0 123 / Param1 2 / Param2 7 |
| `TIntrinsicCall_3Param` | 106 | 103 | Param1 16 边→13 个；Param2 90 边→90 个 |
| `TConstantInteger` | 99 | 8 | #92=100、#95=2、#102=1、#160 空、#178=3、#184=5、#198=-5、#106211=4 |
| `TConstantLocalisationToken` | 30 | 12 | Param1 25 边（11 个 token）/ Param2 5 边（2 个 token） |
| `TConstantFloat` | 3 | 3 | #180=1.0（#164.Param1）、#193=-1.0（#181.Param1）、#194 空（#181.Param2） |
| `TAlias` | 1 | 1 | #84 `inTheMoreTheBest:bool`（#81.Param0） |
| `TIntrinsicCall_1Param` | 1 | 1 | #196（#185.Param2、#183.Param1、#197.Param0） |
| **合计** | **372** | **242** | 0 悬空 |

- 没有直接引用 `TConstantWideString`（9 个 wide string 经 2Param 条件可达）、`TGetFromContext_*`（9 个 Float + 1 个 I32 经 2Param 可达）、`TPinnableValue`、`TIntrinsicCall_NParam`、`TActionCall`。
- 151 个 2Param 的运算符分布：`<` 68、`&` 19、`==` 18、`>=` 18、`>` 8、`/` 8、`*` 6、`-` 3、`|` 2、`+` 1。
- 9 个 `TConstantWideString`（经 2Param 条件）：`#114027` ATGM、`#114033` Artillery、`#114074` SAM、`#114086` Canon、`#114124` Autocannon、`#114163` Grenade、`#114186` Bullet、`#114207` LAW、`#114221` Rocket。
- 9 个 `TGetFromContext_Float`：113942 parSize、113946 parECM、113958 parPourcentageTirDirectEnMouvement、113965 parSealth、114001 parSpeed、114006 parStabilizer、114009 **parOptics（Name=parStabilizer）**、114017 parAutonomy、114024 parLogisticCapacity；`TGetFromContext_I32 #113985` parNumber。

### 4.3 与 TActionCall / T-34 / 编辑器

- **TActionCall：0 条直接边。** 全库 329 个 TActionCall；`parRadius` 的 6 个 2Param（#108478、#112727、#112729、#112733、#113280、#113292）**不在**本类闭包里（151/177 个 2Param 在闭包，缺的 26 个就含这 6 个）。
- **T-34-85M #19914：闭包 295 个对象，0 个 3Param、1 个 2Param（#108478）。** 124 个 3Param 中无一可达；它不参与烟雾/动作参数。
- `data/editor/project.json`：字符串计数 `TIntrinsicCall_3Param` = 0，宿主 #50/#113/#113877/#19914 也都是 0；`core/assemble_model.py` 的 op 无表达式构造。**/unit 现阶段看不到本类。**
- `#113877` 是**没有被任何对象引用**的孤立单例（0 入边）；41 个直连 3Param 只能靠“唯一资源对象”语义到达，不在单位图里。

---

## 5. 典型样本（细看几个）

### 5.1 最简单的三目 + 直接 bool 条件

```text
#74 GameDurationXPEvaluator (#57)
  Param0 #91 (>):  (#93 * 100) > 100
                   #93 = #100 * 100; #100 = 1 - #106; #106 = #111 / 35.0; #111 = 35.0 - inGameDuration(#75)
  Param1 #92 = 100
  Param2 #93
  → IF((((1 - ((35.0 - inGameDuration)/35.0))*100) > 100)) {100} ELSE { ... }

#81 BonusEvaluator (#67)
  Param0 #84 = TAlias inTheMoreTheBest:bool  ← 唯一非 2Param 条件
  Param1 #97 = ((inGameDurationXP * inWinStreakMultiplier)/1000.0) * inPercent
  Param2 #98 = ((...)/1000.0) * (100 - inPercent)
```

### 5.2 两层 / 嵌套链

```text
#164 SupportBonusEvaluator (#139): IF(a>b){1.0} ELSE {#181};  #181: IF(a<b){-1.0} ELSE {空 float #194}
#173 TotalEvaluator (#147): IF(5 < round(p)){5} ELSE {#185}; #185: IF(round(p) < -5){-5} ELSE {round(p)}
#187 MoralEvaluator 守卫: IF(maxBattalionMoral == 0){0} ELSE {1.0/maxBattalionMoral}
  （#124 → Code #148(2Param *) → Param0 #175(2Param *) → Param1 #187；#189、#191 同形）
```

### 5.3 现代战争 UI 的 5 个信息 token（#113877 直连字段）

| 字段 | 公式（p = 对应 context 值） | token 文案（us） |
|---|---|---|
| SizeTokenEvaluable `#113882` | p≥0.10→Very big；0.10>p≥0.05→Big；0.05>p>−0.05→Medium；−0.05≥p>−0.10→Small；else→Very small | Very big/Big/Medium/Small/Very small |
| ECMTokenEvaluable `#113883` | p≥−0.10→Bad；≥−0.20→Medium；≥−0.30→Good；≥−0.40→Very good；≥−0.50→Exceptional；else→Exceptional | Bad/Medium/Good/Very good/Exceptional |
| StabilizerTokenEvaluable `#113886` | `parPourcentageTirDirectEnMouvement==0.05`→None；否则 `parStabilizer>2`→Bad；≥1.25→Medium；≥1.15→Good；<1.15→Very good；else→Exceptional（**末尾不可达**） | None/Bad/Medium/Good/Very good |
| OpticsTokenEvaluable `#113887` | p≥0 & <40→None；<60→Bad；<80→Poor；<120→Medium；<170→Good；<220→Very good；else→Exceptional（p 用 `ctx.parOptics` 的 #114009，见 §7） | None/Bad/Poor/Medium/Good/Very good/Exceptional |
| SealthTokenEvaluable `#113888` | p==1→None；1.5→Bad；2→Good；2.5→Very good；3→Exceptional；else→Exceptional（跳过 Medium） | None/Bad/Good/Very good/Exceptional |

颜色索引字段（0..4 整数）：

```text
AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880:  ctx.parNumber: [0,3)→0; <5→1; <7→2; <9→3; else 4
SpeedIndexColorEvaluable #113885:                         ctx.parSpeed:  <50→0; <60→1; <70→2; <80→3; else 4
AutonomyIndexColorEvaluable #113889:                      ctx.parAutonomy: <300→0; <500→1; <700→2; <900→3; else 4
LogisticCapacityIndexColorEvaluable #113891:              ctx.parLogisticCapacity: <500→0; <1000→1; <5000→2; <10000→3; else 4
```

### 5.4 两棵大色阶树

**RangeIndexColorEvaluator `#113894`（40 个 3Param，9 种 parAmmoType × 5 档）**：`parAmmoType` 用 `==` 链（ATGM / SAM / Canon \| Autocannon / Artillery / Grenade / Bullet / LAW / Rocket / else）；每支先 `(parRange >= <empty float 0>) & (parRange < T0)` → 空 int(0)，随后 `< T1` → 1 … else → 4。

| parAmmoType | T0 | T1 | T2 | T3 |
|---|---:|---:|---:|---:|
| ATGM | 6500 | 7000 | 7500 | 8000 |
| SAM | 7000 | 8000 | 9000 | 10000 |
| Canon / Autocannon | 4000 | 4500 | 5000 | 5500 |
| Artillery | 30000 | 80000 | 100000 | 120000 |
| Grenade | 500 | 700 | 900 | 1200 |
| Bullet | 1000 | 2000 | 3000 | 5000 |
| LAW | 1000 | 1500 | 2000 | 2500 |
| Rocket | 1000 | 2000 | 3000 | 4000 |

**AmmoCapacityIndexColorEvaluator `#113904`（28 个 3Param）**，`parCapacity`：

| parAmmoType | T0 | T1 | T2 | T3 |
|---|---:|---:|---:|---:|
| ATGM / SAM | 2 | 4 | 6 | 8 |
| Canon / Artillery（共用 `#114040`） | 10 | 20 | 30 | 40 |
| Autocannon | 500 | 1000 | 2000 | 3000 |
| Grenade / LAW / Rocket（共用 `#114151`） | 3 | 4 | 5 | 6 |
| Bullet | 500 | 1000 | 1500 | 2000 |

（各支最后的 else 都是 4；**空 `TConstantInteger #160` = 0 档**，由 0-属性常量给出，非缺值。）

**FuelCapacityIndexColorEvaluator `#113927`（4 个 3Param）**：`parFuelCapacity/parAutonomy` 的 `>= 0 & <1`→4，`<2`→3，`<3`→2，`<4`→1，else→空 int(0)（反向 4..0）。

---

## 6. 怎么用 / 怎么改

**它不是“添加模块”那类东西。** 124 个对象全是 `TFunctionDeclaration.Code` / `#113877.*Evaluable` / 3Param.ParamN / 2Param.Param1 / `TFunctionCall` 之下的表达式子对象，单位模块槽没有它的位置。

1. **找槽**（先定位，再改）：
   - XP：`#50` 的 `GameDurationXPEvaluable`(#51)/`WinstreakMultiplierEvaluable`(#53)/`BonusEvaluable`(#54) → 对应函数 #57/#62/#67 → Code #74/#79/#81。
   - 战略：`#113` 的 7 个 `*Evaluable` → `TFunctionCall #114–120` → `TFunctionDeclaration.Code`（#187/#189/#191 在 2Param 子树里）。
   - UI：`#113877` 的 9 个直连字段 + 5 个 TFunctionCall 字段（其中 4 个函数有 3Param）。
   - 注意 `TFunctionCall.EffectiveParams` 是 `TGetFromContext_*`（#113878→#113892 parAmmoType,#113893 parRange 等），不是表达式节点。
2. **只改叶子**：分支返回值（TConstantInteger / TConstantLocalisationToken）、阈值（TConstantFloat / TConstantInteger）、`TAlias`（#84 是唯一被 3Param 直接读的 bool 别名）。**先看共享**：有的常量有 32–39 个父（见 §2.5）；`#114003=60.0` 同时是 Speed 与 Optics 的阈值。**克隆常量再改**（并重指父）。
3. **加/换条件**：克隆同形 3Param（简单三目用 **#74** 或 **#113933**；档位链用 #113885 / #113933 里的子树），**5 属性成组写**：
   - `_ShortDatabaseName = BinopCall_"[]"`（原样）；
   - `Intrinsic = 原值 30（TRAN[30] EvaluableIntrinsics）`（原样；**别改成 `n.trans` 下标 31 的 ifte**；按内码 31=Mul）；
   - `Param0` → bool Evaluable：2Param 比较/逻辑（如 `(x >= 下界) & (x < 上界)`）或 bool TAlias；
   - `Param1`/`Param2` → then/else：常量、2Param、嵌套 3Param、localisation token 常量。
   - 顺序：先备好条件与两个分支 → 建节点设 5 属性 → 最后改父槽。
4. **共享树先克隆**：`#114040`（Canon/Artillery 的同一阈值链）或 `#114151`（Grenade/LAW/Rocket）要只改一支，就克隆该 3Param 子树（连同阈值常量）并把对应父 Param1 指过去。直接改会同时改多支。
5. **按系统接线**：#50 的 5 个 `*Evaluable` 字段、#113 的 7 个字段、#113877 的 14 个 evaluator 字段（5 FC + 9 直连）；TFunctionCall 的 `Function` → declaration，`EffectiveParams` → context getter。
6. **当前没有专用表达式编辑 UX / 模板库**（project.json 0 个本类/宿主，assemble_model 无表达式 op）；要用通用 NDF 表编辑器或后续导入链。游戏内验证请交 lead 的统一测试通道；本档案 tests 是规格，全部 not_run。

---

## 7. 坑（pitfalls）

1. **`Intrinsic` 不要按字面读**：124/124 都是 `TRAN[30] EvaluableIntrinsics`（枚举名）；按 2Param 的 10 对运算反推，原始值是**枚举内码**（30=ifte、31=Mul、…、37=round、38=Equal、266=And、267=GreaterEqual、268=Or）。不要把 3Param 的 30 “纠正”成别的名字；新建节点 5 属性整抄。旧 2Param 档案所谓“Intrinsic 全错位”很可能是把内码当 TRAN 下标的解码假象。
2. **`_ShortDatabaseName = BinopCall_"[]"` 不是数组下标**：3 个参数是 cond/then/else 三目（ifte）；1Param 的 `[]` 也很可能不是分组而是 `round(partialEvaluation)`。别搬 2Param “短名=运算符”的套路。
3. **共享 3Param**：`#114040`（父 #113990 Canon、#114091 Artillery）、`#114151`（父 #114127 Grenade、#114178 LAW、#114198 Rocket）。要只改一支必须先克隆子树。
4. **常量全局热共享**：`#106211`(4) 39 父（19 TActionCall+2 2Param+18 3Param）、`#178`(3) 39、`#160` 38（含 6 TPinnableValue、3 NParam、1 TFunctionDeclaration）、`#102` 36、`#95` 32、`#180` 20、`#194` 19、`#184` 15、`#92` 5、`#198` 2。改阈值/分支值前克隆。
5. **阈值跨评测器共享**：`#114003`=60.0 同时用于 Speed 的 `<60`（#113956）与 Optics 的 `<60`（#113963）；`#114057`=80.0 同时用于 Speed 80 与 Optics 80；`#178/#95/#102/#106211` 也到处共用。
6. **空常量不是坏引用**：`#160` TConstantInteger（0 属性，23 条 3Param 边：Param1 20 / Param2 3）、`#194` TConstantFloat（0 属性，#181.Param2）位置相当于 0 / 0.0（推测，未实测）。它们也被多个 2Param / TPinnableValue / TActionCall 共享；删掉/显式 0 先测。
7. **`parOptics` 的两个名字字段冲突**：唯一特例 `#114009`：`_ShortDatabaseName=parOptics`、`Name=parStabilizer`（另 8 个现代 getter 一致；更早 20 个只有 Name）。OpticsTokenEvaluable 的 7 个比较全指 #114009。**若引擎读 Name，它实际用 parStabilizer**。不要未测就改。
8. **StabilizerToken 末尾 Exceptional 不可达 + 反直觉档位**：`parStabilizer>2`→Bad、≥1.25→Medium、≥1.15→Good、<1.15→Very good、else→Exceptional（对实数永远到不了）；第一条件还是 float 精确 `parPourcentageTirDirectEnMouvement == 0.05`。Sealth 用精确 `==` 跳过 Medium 并落在 Good。判读档位时要小心。
9. **首档 `>=0` 守卫与后续 `<T` 不对称**：Speed、Size、Optics 的首档是 `(x >= 0) & (x < T0)`，后续只有 `x < T1/T2/...`。负值不会回 0，而会落进第一个满足的 `<` 档（例如 Size 的负值区间）；不要按无符号输入随意调阈值顺序。
10. **类型混用、无类型标签**：条件里 `parCapacity:int`、`parRange:float`、`parAmmoType:estring`、`parNumber:ctx.I32`；分支混用 TConstantInteger / TConstantFloat；float 阈值是 float32（0.1 → 0.10000000149）。原版有 int/float 混算，别假设隐式转换。
11. **localisation token 不是引用/字符串**：`TConstantLocalisationToken.Value` 是 LocalisationHash（u64）。本类 12 个 hash 已由 us/tc `.dic` 解出（见附录 B）；`#113877` 还自带 2 张 token→色阶 map（Stabilizer/Optics、Sealth）；Size/ECM 没有本地 map，颜色由别处决定。改 token 会同时改所有引用它的档位。
12. **不是模块、T-34 也没有**：`/unit` 模块表没有它，project.json 0 个本类/宿主，assemble_model 无表达式 op；T-34 295 对象闭包 0 个 3Param。
13. **多父判断不要只看 Param1**：`#187/#189/#191` 是 3Param 子树根，但父是 2Param.Param1；只数 `TFunctionDeclaration.Code` 会漏掉它们。17 个函数里 Code 的类型是 3Param 9 / 2Param 7 / 常量 1（#136）；旧 2Param 档“10 个 Code=3Param”是误计。
14. **无环、别造环**：3Param→3Param 106 条边，21 棵根、最大嵌套 11 层；无自指。人为造环可能无限递归（未测）。
15. **不要接 TActionCall**：0 条直接边；`parRadius` 6 个 2Param（含 T-34 的 #108478）不在闭包。把 3Param 塞进 NamedParams 不是这些字段的用法。

---

## 8. 证据与来源

**数据计数（全部由 `data/ndf/everything.ndfbin` 只读解析复核）**

- `schema_reference.json`：objects 124；5 属性 used/total=124/124、fill=1.0；只读解析 124 个都有且仅有 5 属性；无 top-level。
- `_ShortDatabaseName` 全 `BinopCall_"[]"`（STRG 13）；`Intrinsic` 全 raw 30（TRAN[30] EvaluableIntrinsics）。**没有第二种值。**
- ID 两簇：74–205 10 个、113880–114231 114 个。宿主系统：XP 3 / 战略 7 / UI 114；21 个根字段（12 函数 + 9 字段）。闭包大小：63 / 94 / 374；T-34 295 且 0 个 3Param。
- 入边 127（`3Param.Param2` 90 / `3Param.Param1` 16→13 / `Code` 9 / `2Param.Param1` 3 / #113877 9）；多父 2 个（#114040、#114151）；124/124 有入边。
- 出边 372 → 242 个不同目标；类分布见 §4.2；闭包 398 对象 / 10 类。151/177 个 2Param 在闭包；TActionCall 0 条直接边。
- 2Param 运算符（闭包）：`<`68、`&`19、`==`18、`>=`18、`>`8、`/`8、`*`6、`-`3、`|`2、`+`1；Param0 条件运算符：`<`63、`==`24、`&`22、`>=`8、`>`4、`|`2。
- 共享：3Param 自身只有 #114040/#114151；热常量与全局父数见 §2.5；6 个 token 对象被多档共用。
- 旧浅层交叉一致：`docs/modules/03-visual.md:254` 的 `TConstantFloat ← TIntrinsicCall_3Param 3`（本次 3Param→TConstantFloat 3 条）；`TConstantFloat.md:254/259` 的 `TConstantLocalisationToken 12 对象 / 30 条入引用（Param1 25 / Param2 5）`（本次一致）；`docs/UNIT_SCHEMA.md:327` 124 个 / 5 属性、`:569` #113877 1 个 / 32 属性。
- 编辑器：project.json 0 个本类/宿主；assemble_model 无表达式 op。

**RTTI / 文本 / 本地化**

- `archive/shelved/reverse_engineering/re_rtti.txt:14110–14113`（四兄弟）、`:14112` 本类；`:14465` `TTernaryIntrinsic`、`:14477` `TIfThenElse`、`:14470–14473` `TNamed*Intrinsic`、`:2522–2524` `TUnaryIntrinsic/TIntrinsic/TBinaryIntrinsic`。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd:1068–1075`（KJ2000 同）：`TIntrinsicCall_NParam ( Params : t11=[...] Intrinsic : t09 = $/System/EvaluableIntrinsics/ToVector )` —— 枚举命名空间是 `EvaluableIntrinsics`；编译后的 raw 182 ≠ TRAN 下标 194。
- `archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Model/Ndfbin/Types/NdfTypeManager.cs:95-97`：`int id3 = ...; return new NdfTrans(mgr.Trans[id3]);` —— 工具按字面 TRAN 下标读，故名字错位可解释。
- 本机 `.dic`（`D:\Program Files\Epic Games\WargameRedDragon`，us：325 个 .dic / 11,992 键）→ 12 个 token 文案（附录 B）；`#113877` 的 MapStabilizerAndOpticsTokenToIndexColor / MapSealthTokenToIndexColor 用同一批 hash 作 key，值 0..4。
- 文档：`docs/NDF_DATA_GRAMMAR.md` §1.2/§1.4（TRAN 下标、LocalisationHash 可解）、`docs/NDF_FORMAT.md` §2（段表）、`docs/UNIT_AUTHORING_GUIDE.md` §2.2（库规模）、`docs/SCRIPTING.md` / `docs/SCRIPT_DSL.md`（已读，讲 Python XYZ 与 effect-map DSL，无 Evaluable 说明）、`docs/modules/00-overview.md`（总览，grep Intrinsic 无专条）、`archive/shelved/docs/COMPONENT_AUDIT.md:189`（旧表：124 个 / 5 属性，与本次一致）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`（grep 无 Intrinsic/BinopCall/Evaluable）；`archive/research/rd_mod-src/development/docs/*.md` 全量 grep 无 IntrinsicCall/EvaluableIntrinsics；web_search `Wargame Red Dragon TIntrinsicCall EvaluableIntrinsics ifte NDF`、`"EvaluableIntrinsics" "ifte"`、`"IntrinsicCall_3Param"` 无相关公开结果（只有无关条目）。

---

## 9. 待测实验（全部 `not_run`）

| id | 规格 | 期望 |
|---|---|---|
| `intr3_t01_ifte_branch_semantics` | 测试副本：`#57`（Code #74）的 `#74.Param1` → 新建 TConstantInteger 200（**不改共享 #92=100**）；用 TFunctionCall #51 的 InGameDuration 输入 d=0 与 d=60（x≈171.4），比较 #51 返回值。 | 若 Param0=条件/Param1=then：d=60 原版 100、改后 200；d=0 仍 0。 |
| `intr3_t02_which_field_selects_operator` | 不改操作数：A) 只把 #74 的 `_ShortDatabaseName` `BinopCall_"[]"` → `BinopCall_"<"`；B) 只把 `Intrinsic` 30 → 36（内码假设=Lesser）。比较 #51 输出/报错。 | 能判定引擎读 SDN/元数还是 Intrinsic；若 B 改运算则支持内码模型（30=ifte、36=Lesser）。 |
| `intr3_t03_one_param_is_round` | 验证 TotalEvaluator #147 的 #196（1Param，raw 37）是否 = round(partialEvaluation)：让 #146/#196 的值取 0.4、0.6（克隆替换），读 #120 输出。 | 内码模型：0.4→0、0.6→1（或等价取整）；若仍是 0.4/0.6 则是旧档的“分组括号”。顺带确认负数/0.5 的取整模式。 |
| `intr3_t04_optics_context_name_field` | 把 `#114009.Name` 由 parStabilizer 改成 parOptics（SDN 保持 parOptics）或反向；选 optics 与 stabilizer 不同的单位看 `OpticsTokenEvaluable #113887` token 是否变。 | 若 Name 权威 → 修正 Name 变评级（原版数据 bug）；若 SDN 权威 → 不变。 |
| `intr3_t05_shared_threshold_clone` | `#114003`=60.0 同时是 Speed `<60`(#113956) 与 Optics `<60`(#113963) 的阈值：克隆为 100.0 并只把 #113956.Param1 指克隆，比较 Speed 与 Optics 评级。 | Speed 档移动、Optics 不变；直接改原常量应两边一起变。 |
| `intr3_t06_shared_3param_clone` | #114040 被 Canon(#113990.Param1) 与 Artillery(#114091.Param1) 共用：克隆 #114040+阈值，只给 #113990 用并把阈值 10→12；#113904 输入 Canon/Artillery × parCapacity 12。 | Canon 档变、Artillery 不变；不克隆则同变。 |
| `intr3_t07_localisation_tokens` | 把 ECMTokenEvaluable 的 Bad token #113909 克隆成 Good token #113998，观察显示是否由 Bad 变 Good；12 个 hash 已由 us/tc .dic 解出。 | 显示随 token 变 → 确为文案 token；静态已全命中。 |
| `intr3_t08_stabilizer_unreachable_else` | 喂 `parStabilizer` 1.0/1.15/1.25/2.0/2.5（Pourcentage≠0.05），读 #113886 返回 token；再用 NaN。 | 预期 Very good/Good/Medium/Medium/Bad；Exceptional 不出现（除非 NaN 等）。 |
| `intr3_t09_float_equality_005` | 喂 `parPourcentageTirDirectEnMouvement` 精确 float32(0.05)=0.05000000074505806 与 0.050001、0.049999，看谁命 None 分支。 | 只有精确值命中；并查该上下文值来自哪、0.05 含义。 |

---

## 10. 未解问题 / 待校正

1. **`Intrinsic` 原始值 = 枚举内码**（30=ifte、31=Mul…、37=round、266=And…）是最自洽的解释，但没有导出的 EEvaluableIntrinsics 枚举表或反编译字段读取证据；需要 `intr3_t02` 或二进制枚举来定论。引擎到底读 `Intrinsic`、`_ShortDatabaseName` 还是只按元数，静态分不出。
2. **#196 是否 round(partialEvaluation)**：内码 37=round 很顺，但旧 2Param 档案读作 `[group ...]`；round 的取整模式（四舍五入/银行家/负数）也未知。
3. **#114009 的 `_ShortDatabaseName=parOptics` vs `Name=parStabilizer`** 哪个被引擎读？若读 Name，OpticsTokenEvaluable 实际读 stabilizer（可能是原版 bug）。旧 2Param 档案按 Name 得“8 个名字（parStabilizer×2）”，本次按 SDN 得 parOptics。
4. **StabilizerTokenEvaluable**：`parStabilizer > 2 → Bad` 表示数值越小越好，这个字段到底代表什么？“末尾 else→Exceptional 不可达”是有意的 fallback、复制残留，还是 NaN 分支？`== 0.05` 的精确 float 比较与 0.05 的含义？
5. **Size/ECM 的 token 如何转颜色/显示**：`#113877` 只有 Stabilizer/Optics 与 Sealth 两张 map；Size/ECM 的 token 映射在别处未找到。
6. **0..4 色阶与 `parNumber` 的具体来源/含义**：只确认了公式与阈值（以及 FuelCapacity 的反向档）；AccuracyAndHEAPPowerAndArmorIndexColorEvaluable 的 `ctx.parNumber` 如何从武器/装甲数据生成未解。
7. `Intrinsic` 的 TRAN 字面错位、266–268 与 280–282 差 14 的生成原因（枚举声明顺序/字符串池顺序）无源码证据。
8. 3Param 是否短路（只求选中分支）；若 Evaluable 无副作用则无差别，未测。
9. 所有 124 个都在 `everything.ndfbin` 内找到入边且无 top-level；其它 `.ndfbin` 或运行时 holder 是否还有 3Param 调用，静态不可证。

**对旧 2Param 档案的校正**（详见 JSON `corrections`）：
- 旧档“`Intrinsic` 10 对与短名全错位、短名才是语义”：把 1Param(37)、3Param(30)、NParam(182) 一起看，原始值更像 EvaluableIntrinsics 的**枚举内码**；2Param 两个字段其实一致。
- 旧档“17 个 TFunctionDeclaration 中 7 个 Code=2Param、另 10 个 Code=3Param”：实测 9 个 Code=3Param + 7 个 Code=2Param + 1 个 Code=TConstantInteger #160。
- 旧档把 #196 读作 `[group partialEvaluation]`：内码 37=round，推断更像 `round(partialEvaluation)`（待测）。
- 旧档 TGetFromContext_Float “8 个名字（parStabilizer×2）”：那是按 Name；按 `_ShortDatabaseName` 是 9 个名字（#114009=parOptics，Name=parStabilizer）。

---

## 附录 A — 124 个 3Param 实例（按宿主）

**XP 计算器 #50（3）**
- `GameDurationXPEvaluator #57`（1）：74
- `WinstreakMultiplierEvaluator #62`（1）：79
- `BonusEvaluator #67`（1）：81

**战略自动结算 #113（7）**
- `MoralEvaluator #124`（1）：187
- `CohesionEvaluator #128`（1）：189
- `DeckValueEvaluator #132`（1）：191
- `SupportBonusEvaluator #139`（2）：164, 181
- `TotalEvaluator #147`（2）：173, 185

**现代战争 UI 资源 #113877 的 4 个函数（73）**
- `RangeIndexColorEvaluator #113894`（40）：113930, 113980, 113981, 114029, 114031, 114032, 114073, 114076, 114078, 114079, 114112, 114114, 114116, 114117, 114118, 114135, 114138, 114140, 114142, 114143, 114159, 114162, 114165, 114167, 114168, 114182, 114185, 114188, 114190, 114191, 114203, 114206, 114208, 114210, 114218, 114220, 114222, 114228, 114229, 114231
- `AccuracyEvaluator #113899`（1）：113933
- `AmmoCapacityIndexColorEvaluator #113904`（28）：113940, 113989, 113990, 114038, 114040, 114041, 114085, 114088, 114090, 114091, 114120, 114123, 114126, 114127, 114147, 114150, 114151, 114152, 114174, 114176, 114177, 114178, 114196, 114197, 114198, 114213, 114214, 114224
- `FuelCapacityIndexColorEvaluator #113927`（4）：113972, 114023, 114067, 114108

**#113877 的 9 个直连字段（41）**
- `AccuracyAndHEAPPowerAndArmorIndexColorEvaluable`（4）：113880, 113901, 113939, 113987
- `SizeTokenEvaluable`（4）：113882, 113907, 113945, 113995
- `ECMTokenEvaluable`（5）：113883, 113910, 113950, 113999, 114050
- `SpeedIndexColorEvaluable`（4）：113885, 113915, 113957, 114005
- `StabilizerTokenEvaluable`（5）：113886, 113918, 113960, 114008, 114056
- `OpticsTokenEvaluable`（6）：113887, 113920, 113964, 114013, 114059, 114102
- `SealthTokenEvaluable`（5）：113888, 113922, 113967, 114016, 114061
- `AutonomyIndexColorEvaluable`（4）：113889, 113924, 113971, 114021
- `LogisticCapacityIndexColorEvaluable`（4）：113891, 113929, 113978, 114026

（3 + 7 + 73 + 41 = **124**）

---

## 附录 B — 12 个 TConstantLocalisationToken 的 hash 文案

| 对象 | Value（LocalisationHash） | us | tc | 用在（示例） |
|---:|---:|---|---|---|
| 113906 | 2013873985548 | Very big | 極大 | Size #113882.Param1 |
| 113944 | 31466781004 | Big | 大 | Size #113907.Param1 |
| 113994 | 31466781016 | Medium | 適中 | Size #113945.Param1 |
| 114045 | 31466781021 | Small | 小 | Size #113995.Param1 |
| 114046 | 2013873985565 | Very small | 極小 | Size #113995.Param2 |
| 113909 | 49870 | Bad | 不佳 | ECM #113883/Stab #113918/Optics #113920/Sealth #113922 的 Param1 |
| 113949 | 26196669142 | Medium | 適中 | ECM #113910/Stab #113960/Optics #114013 |
| 113998 | 4560462 | Good | 優秀 | ECM #113950/Sealth #113967/Stab #114008/Optics #114059 |
| 114049 | 541431374 | Very good | 極佳 | ECM #113999/Sealth #114016/Stab #114056/Optics #114102 |
| 114097 | 4072271 | Exceptional | 非凡 | ECM #114050(P1+P2)/Stab #114056.P2/Sealth #114061(P1+P2)/Optics #114102.P2 |
| 113917 | 6395407 | None | 無 | Stab #113886/Optics #113887/Sealth #113888 的 Param1 |
| 114012 | 6919772 | Poor | 差勁 | Optics #113964.Param1 |

`#113877.MapStabilizerAndOpticsTokenToIndexColor`：`6395407→0, 49870→1, 6919772→1, 26196669142→2, 4560462→3, 541431374→3, 4072271→4`。
`#113877.MapSealthTokenToIndexColor`：`6395407→0, 49870→1, 4560462→2, 541431374→3, 4072271→4`。

---

## 附录 C — 自检 / 复现

只读统计脚本（`%TEMP%`，未写库）：

```python
import sys, collections
sys.path.insert(0, r"core")
import ndf_explore as E
m = E.Model(); n = m.n
C = n.classes.index("TIntrinsicCall_3Param")
objs = [o for o in n.objects if o.class_id == C]
assert len(objs) == 124
for o in objs:                      # 5 个声明属性全填
    names = sorted(m.pname[pid] for pid, _ in o.props)
    assert names == ["Intrinsic", "Param0", "Param1", "Param2", "_ShortDatabaseName"], names
sdn = collections.Counter(
    n.strings[next(v for p, v in o.props if m.pname[p] == "_ShortDatabaseName").value].split('"')[1]
    for o in objs)
assert sdn == {"[]": 124}, sdn
raw = collections.Counter(v.value for o in objs for p, v in o.props if m.pname[p] == "Intrinsic")
assert raw == {30: 124}, raw
```

要点复算：`_ShortDatabaseName`→`[]` 124；`Intrinsic`→30 124；入边 127、出边 372/242、多父 #114040/#114151、T-34 闭包 0 个 3Param、闭包 398 对象 / 10 类。

`tests` 全部 `not_run`（见 §9）；未启动游戏、未改 NDF、未改其它文件。
