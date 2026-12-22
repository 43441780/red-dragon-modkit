# TConstantInteger · 整数常量（深度档案）

> 状态：`needs_test`（静态数据 + 文档研究完成，未进游戏；空 #160 的运行时语义待测） · 置信度：**确定（结构/数值）**
> 作者：`deep-constantinteger` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 条引用边）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + 仓库文档 + 社区文档。
> **没有启动游戏；tests 全部是待执行实验规格（not_run）。**

---

## 0. 一句话

只装一个 `Int32` 的**常量叶子对象**：`TActionCall.NamedParams`、`TPinnableValue.InitialValue`、`TIntrinsicCall_2Param/3Param.ParamN`、`TIntrinsicCall_NParam.Params`、`TFunctionDeclaration.Code` 直接指向它，求值器/参数系统把它当整数或零字面量；自身没有任何出引用。

- 实例 **72** 个（class_id 24），唯一声明属性 `Value`（Int32，prop_id 149）；**71** 个有 Value，**1** 个（`#160`）**0 属性**（空对象）。
- 71 个值**互不相同**：范围 `−5`（#198）～ `100000`（#114080），中位 450；**没有显式 0**（TConstantFloat 也没有 0.0，TConstantBool 也没有 False）。
- **283 条入边 / 204 个直接拥有者**：`TActionCall.NamedParams` **117**、`TIntrinsicCall_3Param` **99**、`TIntrinsicCall_2Param` **46**、`TPinnableValue.InitialValue` **14**、`TIntrinsicCall_NParam.Params` **6**、`TFunctionDeclaration.Code` **1**。
- 引用最多：`#178=3`(39)、`#106211=4`(39)、空 `#160`(38)、`#102=1`(36)、`#95=2`(32)、`#184=5`(15)、`#92=100`(5)。
- **T-34-85M 只可达 2 个 TConstantInteger**：`#102=1`（`parScale`、`parTerrain` 的初值）与空 `#160`（`parInitialShotDelay`、`parShotCount` 的初值）。
- `TActionCall.NamedParams` 里只有 3 个键直接指向它：`parPaleLength`、`parPaleCount`、`parPower`；全部 117 条只落在 2 个 Action 名上（`SFX_Tir_CanonAP_3_Instant_02_LR` ×114、`FX_Vehicule_Dest02_Fire` ×3）。

---

## 1. 它做什么：求值树里的整数叶子

`TConstantInteger` 的类声明只有 `Value`（Int32）1 个属性，没有 `_ShortDatabaseName`、`ExpectedType`、任何指针或列表。它是纯叶子：**0 条出引用**，72/72 不是 top 对象，也没有 `ClassNameForDebug` 名字。类名/数值都靠**引用它的槽位**获得语义：

```text
TActionCall.NamedParams[parPaleLength / parPaleCount / parPower] ──→ TConstantInteger
TPinnableValue.InitialValue ─────────────────────────────────────────→ TConstantInteger
TIntrinsicCall_2Param.Param0/1 (BinopCall 的操作数/阈值) ───────────→ TConstantInteger
TIntrinsicCall_3Param.Param1/Param2 (ifte 的 then/else 返回值) ──────→ TConstantInteger
TIntrinsicCall_NParam.Params[0..2] (ToVector 的三个分量) ──────────→ TConstantInteger
TFunctionDeclaration.Code (#136 TypeValueEvaluator) ─────────────→ 空 #160
```

**两个服务域**（不能只当“GFX 参数”）：

| 域 | 边数 | 内容 |
|---|---:|---|
| ① 外观/动作参数 | 117 + 14 | `TActionCall.NamedParams` 直接常量 117（parPaleLength/parPaleCount/parPower）；`TPinnableValue.InitialValue` 14（parScale、parTerrain、parShotCount、parPower 等） |
| ② 数值求值表达式 | 99 + 46 + 6 + 1 | `TIntrinsicCall_3Param` 99、`TIntrinsicCall_2Param` 46、`TIntrinsicCall_NParam` 6、`TFunctionDeclaration.Code` 1；宿主是 TModernWarfareUnitDescriptorResource #113877 的 UI 分档字段与 12 个 TFunctionDeclaration |

`TConstantInteger` 的 RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` 里 grep `ConstantInteger|ConstantFloat|ConstantBool` **没有匹配**（只有 `TUniformShaderParameterConstantFloat4`）；只能由槽位（`TActionCall` 的 `TProperty<evector<refptr<TEvaluable>>>` / `TTypedPropertyTraitsDico<...,refptr<TEvaluable>>`、`TPinnableValue@Evaluable@Eugen`、`TIntrinsicCall_NParam@Evaluable@Eugen`）和无出引用推它是 Evaluable 家族叶子（与 TConstantFloat 的结论相同）。

---

## 2. 声明属性（全部 1 个）

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `Value` | `Int32` | **71 / 72**（fill 0.986） | 唯一声明属性；有符号 32 位整数字面量。无类型标签、无名字。 |

`schema_reference.json` 条目：`objects: 72`、`props: [{prop: Value, type: Int32, used: 71, total: 72, fill: 0.986, samples: ["100","2","1"]}]`；samples 对应 `#92=100`、`#95=2`、`#102=1`。本次直接解析一致：71 个 `Value` 的 NdfType 全是 `0x02`（Int32），#160 的 `props=[]`（**0 个属性**，不是 Value 缺省）。

### 2.1 数值分布（71 个有值实例）

- **全不同**：71 个值没有重复（原版同一数值全局只用一个对象；跨域也用同一个对象——#102=1 同时是 Action 参数、PV 初值、2Param/3Param 操作数）。
- **范围**：min `−5`（#198）、max `100000`（#114080）、中位数 450、总和 157,688；只有 1 个负值，只有 1 个 ≥10000。
- **无显式 0**：和 TConstantFloat（无 0.0）、TConstantBool（无 False）一样，原版用 0 属性空对象代替“0”。
- 值全部是 Python int（Int32 有符号），没有 float 舍入问题，没有 NaN/Inf。

| 桶 | 个数 | 值 |
|---|---:|---|
| `< 0` | 1 | −5 |
| 1–4 | 4 | 1, 2, 3, 4 |
| 5–9 | 5 | 5, 6, 7, 8, 9 |
| 10–99 | 5 | 10, 11, 20, 30, 40 |
| 100–999 | 29 | 100, 107, 110, 150, 155, 215, 236, 237, 240, 280, 290, 300, 310, 322, 370, 376, 377, 387, 408, 430, 450, 500, 570, 580, 650, 700, 860, 900, 967 |
| 1000–9999 | 26 | 1000, 1075, 1100, 1140, 1182, 1200, 1290, 1398, 1419, 1450, 1500, 1505, 1537, 1600, 1612, 1742, 1775, 1800, 1849, 2000, 2150, 2230, 2311, 3000, 3547, 3548 |
| ≥ 10000 | 1 | 100000 |

**数值与域并不一一对应**：小值（1–8）既做 parPaleCount，也做公式阈值；中值（100–1849）一半是 parPaleLength，一半是牌组值/颜色档位的阈值；100000 是 `parDispersionAngle * 100000` 的乘数；−5 只做 TotalEvaluator 的下界。**同值只存一个对象**，所以 `#102=1` 等 10 个值同时被动作域与表达式域引用（见 §3.8）。

**引用最多的 16 个常量**

| # | 常量 | Value | 入引用 | 宿主构成 |
|---:|---|---:|---:|---|
| 1 | #178 | 3 | 39 | A:parPaleCount ×16；2Param ×5；3Param ×18 |
| 2 | #106211 | 4 | 39 | A:parPaleCount ×19；2Param ×2；3Param ×18（Param1 1 + Param2 17） |
| 3 | #160 | ∅（0 属性） | 38 | 2Param ×5；3Param ×23；PV ×6；NParam ×3；FunctionDecl ×1 |
| 4 | #102 | 1 | 36 | A:parPower ×3；2Param ×6；3Param ×18；PV ×6；NParam ×3 |
| 5 | #95 | 2 | 32 | A:parPaleCount ×8；2Param ×5；3Param ×19 |
| 6 | #184 | 5 | 15 | A:parPaleCount ×9；2Param ×3；3Param ×1；PV ×2 |
| 7 | #92 | 100 | 5 | A:parPaleLength ×1；2Param ×3；3Param ×1 |
| 8 | #106224 | 280 | 3 | A:parPaleLength ×3 |
| 9 | #106537 | 6 | 3 | A:parPaleCount ×2；2Param ×1 |
| 10 | #198 | −5 | 2 | 2Param ×1；3Param ×1 |
| 11 | #106228 | 1612 | 2 | A:parPaleLength ×2 |
| 12 | #106263 | 1800 | 2 | A:parPaleLength ×2 |
| 13 | #106316 | 900 | 2 | A:parPaleLength ×2 |
| 14 | #106317 | 155 | 2 | A:parPaleLength ×2 |
| 15 | #106351 | 7 | 2 | A:parPaleCount ×1；2Param ×1 |
| 16 | #106381 | 1849 | 2 | A:parPaleLength ×2 |

入度分布：**1×53、2×10、3×2、5×1、15×1、32×1、36×1、38×1、39×2**。19 个常量被 ≥2 个父对象引用；53 个只有 1 条入边；0 个无人引用。完整 72 行见[附录 A](#附录-a--72-个实例全表按-value-升序空-160-最后)。

### 2.2 唯一空对象 #160

- `#160` 的 `props=[]`（**0 个属性**），不是 `Value=0`；38 条入边 / **36 个父对象**（差 2 是因为 #106161 的三个 Params 槽都指它）。
- 38 条的构成：`TIntrinsicCall_3Param.Param1` 20、`.Param2` 3、`TIntrinsicCall_2Param.Param1` 5、`TPinnableValue.InitialValue` 6、`TIntrinsicCall_NParam.Params` 3、`TFunctionDeclaration.Code` 1。
- 为什么判它“像 0”（**强推断，未实测**）：
  - `TIntrinsicCall_NParam #106161` 的三个 Params 都指 #160；另一个 `#106162` 的三个都指 `#102=1`。两者 Intrinsic raw=182（WSD 文本写 `ToVector`），即 `(0,0,0)` 与 `(1,1,1)`；`#106161` 被 PV `#99988 parInitialSpeed(float3)`、`#113706 parRadius(float3)` 引用，`#106162` 被 `#99989 parColor(float3)` 引用。
  - `TIntrinsicCall_2Param` 里 `>= #160` 2 次（`x >= 0` 守卫）与 `== #160` 3 次（`maxBattalionMoral == 0` 等除零守卫；公式还原见 TIntrinsicCall_2Param 深档）。
  - `TIntrinsicCall_3Param` 的 5 档色阶里，#160 作为“0 档 / else 分支”的返回值（Param1 20 次、Param2 3 次）。
  - `TFunctionDeclaration #136 TypeValueEvaluator` 的 `Code` 直接就是 #160（该函数疑恒返回 0，作为 TotalEvaluator 的 typeValueEvaluation 项）。
  - `rd_mod` 的 `missile.md:576` 把 parInitialShotDelay → 常数 160 记作“缺省 float 零”。
- 反证/保留：全库**没有任何显式 Value=0 的 TConstantInteger**（TConstantFloat 也没 0.0，TConstantBool 也没 False）；WGRD Mod Toolkit 的《Value controls》明确说 **Unset 与 zero/false/empty text 不同，fallback depends on the field**。所以“空 #160 = 0”是推断，不是实证；不要在共享 #160 上直接补 Value（见 §7）。
- 在 T-34 中 #160 是 `parInitialShotDelay`（tag1，#102822，ExpectedType=float）和 `parShotCount`（tag3，#102840，float）的初值。`parShotCount=0` 究竟表示“0 发/没有特效”还是“用默认/未设置”，也属于运行时疑问（T-CI-01）。

### 2.3 Int32 有符号；缺属性 ≠ Value 0

- `Value` 是 **Int32（0x02）**，不是 UInt32。−5 #198 是合法原版样本：它在 TotalEvaluator 的 `round(partialEvaluation) < -5` 里作下界（2Param #197），也在 `IF(...){...}` 分支里作为 −5 结果（3Param）。
- 空 #160 是“对象存在、属性不写”（稀疏实例），不是 `Value=0` 的缩写。NDF 语法允许这种稀疏实例；引擎如何读缺失属性未知（见 §10）。

---

## 3. 引用关系

### 3.1 直接引用（全部 283 条）

| 引用位置 | 条数 | 拥有者 | 不同常量 | 细分 |
|---|---:|---:|---:|---|
| `TActionCall.NamedParams`（map 值） | 117 | 60 个 TActionCall | 59 | parPaleLength 57、parPaleCount 57、parPower 3 |
| `TIntrinsicCall_3Param` | 99 | 81 个 3Param | 8 | Param1 79、Param2 20 |
| `TIntrinsicCall_2Param` | 46 | 46 个 2Param | 23 | Param1 43、Param0 3 |
| `TPinnableValue.InitialValue` | 14 | 14 个 PV | 3 | #102×6、#160×6、#184×2 |
| `TIntrinsicCall_NParam.Params` | 6 | 2 个 NParam | 2 | #160×3、#102×3 |
| `TFunctionDeclaration.Code` | 1 | #136 TypeValueEvaluator | 1 | #160 |
| **合计** | **283** | **204 个直接拥有者** | **72（全部）** | |

- 0 条出引用、0 个 top、0 个无引用、0 个有 `ClassNameForDebug`。
- 只按宿主类汇总：TActionCall 117；TIntrinsicCall_3Param 99；TIntrinsicCall_2Param 46；TPinnableValue 14；TIntrinsicCall_NParam 6；TFunctionDeclaration 1。
- 域重叠：**仅动作域 49 个；仅表达式域 13 个；两域共用 10 个**（#92、#95、#102、#178、#184、#106211、#106351、#106448、#106537、#106580）。表达式域（2Param ∪ 3Param ∪ NParam ∪ FD）23 个常量，3Param 的 8 个与 NParam 的 2 个、FD 的 1 个全都在 2Param 的 23 个里。

### 3.2 `TActionCall.NamedParams`（117 条 / 60 调用 / 59 常量）

| key | 条数 | 不同常量 | 取值（次数） |
|---|---:|---:|---|
| `parPaleLength` | 57 | 50 | 100–3548；`280`×3，`155 / 900 / 1612 / 1800 / 1849` 各×2，其余 44 个值各×1 |
| `parPaleCount` | 57 | 8 | `4`×19、`3`×16、`5`×9、`2`×8、`6`×2、`11`×1、`7`×1、`8`×1 |
| `parPower` | 3 | 1 | 全部 `#102=1` |

- **60 个父 TActionCall = 57 个 parPale 调用 + 3 个 parPower 调用**。
- **Action 只有 2 个**：
  - `SFX_Tir_CanonAP_3_Instant_02_LR`：114 条 = 57 个调用 × (parPaleLength + parPaleCount)。这 57 个调用被 **60 个** `TActionDescriptorLaunchEffetOnSousMobile` 引用（有共享），其 `SousMobile` 全是直升机 **Bloc_Moteur_1 ×28 / Bloc_Moteur_2 ×32**；例：#89826 → TActionCall #100166，parPaleLength=#106210=1419、parPaleCount=#106211=4。
  - `FX_Vehicule_Dest02_Fire`：3 条 = 3 个 TActionCall（#99531、#108786、#108943）的 `parPower=1`（#102），由 `TSequencingActionHappening` #88622 / #103411 / #104181 直接调用（它们没有 LaunchEffet 描述符）。
- 只有这 3 个键直接指向 TConstantInteger。其它整数样子的键**不是**直接常量：`parTerrain` 214 条全是 TPinnableValue，`parShotCount` 201 条全是 TPinnableValue，`parInitialShotDelay` 154 条全是 TPinnableValue；`parPower` 的 230 条 = TConstantFloat 201 + TConstantInteger 3 + TPinnableValue 26。不要按“名字像整数”就把常量塞进去。
- 语义：Toolkit 的 effects.md 只解释 parPower（Effect-specific visual power）、parShotCount/parWaitBetweenShot/parInitialShotDelay 等，**没有** parPaleLength/parPaleCount 的字段说明。rd_mod 的 WSD 示例（FPV_Visual）把同两键用于 `FX_Binder_Rotor` 的 FX_Helice_1/2（`Bloc_Moteur_1/2`，值 1182/4 与 215/2），法语 *pale* 有“桨叶”之意；原件数据里这 57 个调用的 Action 却是 SFX_Tir_CanonAP_3_Instant_02_LR。因此“parPaleLength=桨叶长度、parPaleCount=桨叶数量”只能算**推测**，单位未知（T-CI-05）。

### 3.3 `TPinnableValue.InitialValue`（14 条 / 14 PV / 3 常量）

| PV | 变量 `_ShortDatabaseName` | ExpectedType | 常量 |
|---:|---|---|---|
| #94124 | parScale | float | #102=1 |
| #94191 | parVehicleWidth | float | #160 空 |
| #94192 | parVehicleLength | float | #160 空 |
| #99986 | parIntensite | float | #102=1 |
| #99987 | parTaille | float | #102=1 |
| #99991 | parSweepAngle | float | #160 空 |
| #102822 | parInitialShotDelay | float | #160 空 |
| #102825 | parTerrain | int | #102=1 |
| #102840 | parShotCount | float | #160 空 |
| #103332 | parShotCount | float | #102=1 |
| #111315 | parShotCount | float | #184=5 |
| #112705 | parShotCount | int | #102=1 |
| #112706 | parTerrain | int | #160 空 |
| #113703 | parPower | float | #184=5 |

- 其中 **11 个 PV 的 ExpectedType=float 却指向 TConstantInteger**（#94124、#94191、#94192、#99986、#99987、#99991、#102822、#102840、#103332、#111315、#113703）；3 个是 int（#102825、#112705、#112706）。原版如此，别“修正”。
- 6 个指向空 #160 的 PV 就是“空常量=0/缺省”的全部 PV 用法（`#94191/#94192/#99991/#102822/#102840/#112706`）。

### 3.4 `TIntrinsicCall_2Param`（46 条 / 46 对象 / 23 常量）

| 位置 / 运算 | 条数 | 说明 |
|---|---:|---|
| Param1 `BinopCall_"<"` | 25 | 阈值（`parNumber < 3`、`5 < round(partialEvaluation)` 的 #183 是 Param0）等 |
| Param1 `*` | 6 | 乘数（`parHitProbability * 20` #114035、`parDispersionAngle * 100000` #114080 等） |
| Param1 `==` | 6 | `maxBattalionMoral == 0`、`maxBattalionCohesion == 0`、`maxBattalionDeckValue == 0` 的除零守卫（#199/#201/#203），以及 `ctx.parSealth == 1 / 2 / 3` 的档位判断（#113921/#114015/#114104） |
| Param1 `>` | 3 | |
| Param1 `>=` | 2 | 都是 `x >= #160`（≥0 守卫） |
| Param1 `+` | 1 | |
| Param0 `−` | 2 | 被减数 |
| Param0 `<` | 1 | #183：`5 < round(partialEvaluation)`（TotalEvaluator） |

常量分布：#102×6、#160×5、#95×5、#178×5、#184×3、#92×3、#106211×2、#114035×2；其余 15 个各 1（#198=−5、#106351=7、#106448=8、#106537=6、#106580=1500、#114062=700、#114080=100000、#114081=9、#114145=10、#114169=30、#114171=500、#114172=1000、#114192=40、#114193=2000、#114211=3000）。

典型例子：AccuracyEvaluator #113899 = `IF(parAmmoType == 'Artillery'){parRange/(parDispersionAngle*100000)} ELSE {parHitProbability*20}`（#114080、#114035）；TotalEvaluator #147 的 5 与 −5（#184、#198）；FuelCapacityIndexColorEvaluator #113927 的 `(parFuelCapacity/parAutonomy) >= <none>`（#160）。宿主为 12 个 TFunctionDeclaration 与 `TModernWarfareUnitDescriptorResource #113877`（见 §3.8）。

### 3.5 `TIntrinsicCall_3Param`（99 条 / 81 对象 / 8 常量）

全部 `_ShortDatabaseName = BinopCall_"[]"`、`Intrinsic` raw=30（按 TIntrinsicCall_3Param 深档的枚举内码模型读作 **ifte / 三目**：Param0 条件 → Param1 then / Param2 else）。

| 常量 | Param1 | Param2 | 总 |
|---:|---:|---:|---:|
| #160 空 | 20 | 3 | 23 |
| #95 = 2 | 19 | 0 | 19 |
| #102 = 1 | 18 | 0 | 18 |
| #178 = 3 | 18 | 0 | 18 |
| #92 = 100 | 1 | 0 | 1 |
| #184 = 5 | 1 | 0 | 1 |
| #198 = −5 | 1 | 0 | 1 |
| #106211 = 4 | 1 | 17 | 18 |
| **合计** | **79** | **20** | **99** |

- 这 8 个都是 2Param 的 23 个常量的子集；3Param 不是单独的新常量池，而是在共用同一些阈值/档位值。
- 宿主例子：RangeIndexColorEvaluator #113894 / AmmoCapacityIndexColorEvaluator #113904 / FuelCapacityIndexColorEvaluator #113927 的 5 档色阶表（0 档返回 #160），以及 `TModernWarfareUnitDescriptorResource #113877` 的 9 个 UI 求值字段、XP/战略求值函数。
- #160 在 Param1/Param2 的 23 条就是“返回 0 档/else 0”；#106211=4 的 17 条 Param2 主要是颜色档的“4 档”结尾默认值。

### 3.6 `TIntrinsicCall_NParam.Params`（6 条 / 2 对象）

| 对象 | Intrinsic | Params | 被谁引用 |
|---:|---|---|---|
| #106161 | TRAN 182（raw；WSD 文本称 `ToVector`） | [#160, #160, #160] → (0,0,0) | PV #99988 parInitialSpeed(float3)、#113706 parRadius(float3) |
| #106162 | 同上 | [#102, #102, #102] → (1,1,1) | PV #99989 parColor(float3) |

两个 NParam 的 `Params` 都是 List，三个元素是**三个独立 ObjectReference 槽**（因此 #160 的 38 条边只有 36 个父）。这是“空 #160 读作 0”最直观的一处，但仍未实测。

### 3.7 `TFunctionDeclaration.Code`（1 条）

- `#136 TypeValueEvaluator`（`_ShortDatabaseName`）的 `Code → #160`，另有 Params = TAlias #161/#162/#163。它是 17 个 TFunctionDeclaration 中**唯一 Code 直接是 TConstantInteger** 的（其余 9 个 Code=3Param、7 个 Code=2Param）。
- 在 `TFunctionDeclaration #147 TotalEvaluator` 的公式里，`typeValueEvaluation` 由 TypeValueEvaluator 提供，因此这一项疑恒为 0。是“故意为 0 的叶子”还是占位，未知。

### 3.8 间接上游与共享

- **表达式宿主**（12 个 TFunctionDeclaration + 1 个 Resource）：#57 GameDurationXPEvaluator、#62 WinstreakMultiplierEvaluator、#67 BonusEvaluator、#124 MoralEvaluator、#128 CohesionEvaluator、#132 DeckValueEvaluator、#136 TypeValueEvaluator、#147 TotalEvaluator、#113894 RangeIndexColorEvaluator、#113899 AccuracyEvaluator、#113904 AmmoCapacityIndexColorEvaluator、#113927 FuelCapacityIndexColorEvaluator；`TModernWarfareUnitDescriptorResource #113877`（9 个 `*Evaluable` 字段）。
- **TActionCall 上游**：60 个 parPale 描述符（`TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch`）的父级；3 个 parPower 调用由 TSequencingActionHappening 直接挂。57 个 parPale 调用可由 60 个描述符共享；`SousMobile` 只用 Bloc_Moteur_1/2。
- **PV 上游**：`TActionDescriptorLaunchEffetOnSousMobile.LocalVariables`、`TActionCall.NamedParams`、`TActionCall.LocalVariables`、`TSimultaneousAction.LocalVariables` 等（详见 TPinnableValue 深档）。
- **反向闭包（含自身）**：

| 常量 | Value | 入边 | 上游对象 | TDepictionTemplate | TUniteAuSolDescriptor |
|---:|---:|---:|---:|---:|---:|
| #102 | 1 | 36 | 22,741 | 2,996 | 2,204（=全库 2,204） |
| #160 | ∅ | 38 | 21,343 | 2,650 | 2,109 |
| #178 | 3 | 39 | 2,235 | 135 | 283 |
| #106211 | 4 | 39 | 1,032 | 84 | 160 |
| #184 | 5 | 15 | 1,910 | 151 | 239 |
| #95 | 2 | 32 | 1,500 | 79 | 224 |
| #92 | 100 | 5 | 145 | 5 | 17 |

全库 TDepictionTemplate=5,175、TUniteAuSolDescriptor=2,204。**反向闭包说明“入度 1”也不等于私有**：`#106224=280` 只有 3 个父（parPaleLength），但反向仍可追到 12 个地面单位/11 个模板。

---

## 4. T-34-85M 用到的 TConstantInteger（仅 2 个）

Unit_T34_85M #19914 的 BFS 闭包是 **295 个对象**（18 个 TPinnableValue、11 个 TActionCall、12 个 TConstantFloat、1 个 TIntrinsicCall_2Param、0 个 TIntrinsicCall_3Param），其中 **TConstantInteger 只有 2 个**：`#102`（Value=1）与空 `#160`。它们通过 **4 条 PV.InitialValue 边**被用到：

| # | PV（名 / ExpectedType） | InitialValue | 所在 descriptor / 路径 |
|---:|---|---|---|
| 1 | #102822 parInitialShotDelay / float | 空 #160 | #94119（weapon_effet_tag1,tir,1）LocalVariables[5] |
| 2 | #102825 parTerrain / int | #102=1 | #94119 LocalVariables[8] |
| 3 | #102840 parShotCount / float | 空 #160 | #94121（weapon_effet_tag3,tir_c,1）LocalVariables[3] |
| 4 | #94124 parScale / float | #102=1 | TActionCall #81186 LocalVariables[0] 与 NamedParams['parScaleFactor']（Fx_Cadavre_OnCrash） |

**完整路径前缀**：`Unit_T34_85M #19914 → Modules[10]{ApparenceModel} #28611 TApparenceModelModuleDescriptor → Depiction #41578 TTimelyReceiverFactoryCarrier → DepictionTemplate #53658 TDepictionTemplate → Actions[...]`。之后：

- `['weapon_effet_tag1','tir','1'] → #59858 TCompositeHappening → SubHappenings[0] #81182 TSequencingActionHappening → ActionDescriptor #94119 TActionDescriptorLaunchEffetOnSousMobile → LocalVariables[5] #102822 → InitialValue 空 #160`；`#94119 LocalVariables[8] #102825 → #102`。
- `['weapon_effet_tag3','tir_c','1'] → #59002 TCompositeHappening → SubHappenings[0] #81184 TFiringHappening → ActionDescriptor #94121 → LocalVariables[3] #102840 → InitialValue 空 #160`（同 descriptor 的 LocalVariables[5] 还有 #102822 → #160）。
- `['Fx_Cadavre_OnCrash'] → #59003 TSequencingActionHappening → ActionDescriptor #81186 TActionCall（Action=MultiRenderTypeMaterialPack_CampWithDistAttenuation）→ LocalVariables[0] #94124 → #102`（#81186 的 NamedParams['parScaleFactor'] 也指 #94124，所以 #94124 有 2 条入边来自同一父对象）。

注意点：

- T-34 闭包唯一可达的 `TIntrinsicCall_2Param #108478` 是 `PV(Radius) * TConstantFloat #109094(0.8)`，**不含整数常量**；T-34 没有 3Param 整数常量使用。所以 T-34 对 TConstantInteger 的全部用法就是上面 4 条 PV 初值。
- `#102=1` 同时做 **parScale（float PV）** 与 **parTerrain（int PV）**；空 #160 同时做 **parInitialShotDelay（float）** 与 **parShotCount（float）**。在 T-34 里改其中一个槽也会改另一个槽（更别说全库）。
- `data/editor/project.json` 只导入了 2 个 TConstantInteger：`tconstantinteger_160`（props={}）、`tconstantinteger_102`（Value=1）；project 内它们只被 4 个 PV 引用：`tconstantinteger_160 ← tpinnablevalue_102822 / tpinnablevalue_102840`，`tconstantinteger_102 ← tpinnablevalue_102825 / tpinnablevalue_94124`。
- 浅层 `03-visual.md` 没有 TConstantInteger 专节；只提到 TActionCall.NamedParams 里 `TConstantInteger 117`、TPinnableValue.InitialValue 里 `TConstantInteger 14`。其“T-34 用到 #103460=2.0 等”是 TConstantFloat 的清单，**不要**与本类的 2 个混淆。

---

## 5. 兄弟常量类对照

| 类 | 实例 | 有值 | 空对象 | 总入边 | 主要用途 |
|---|---:|---:|---|---:|---|
| **TConstantInteger** | **72** | 71（71 个互异） | **#160** | **283** | 整数参数 / 初值 / 表达式阈值与分支值 |
| TConstantFloat | 115 | 114（互异） | #194 | 556 | parPower / parFluidFriction 直接参数、PV 初值、表达式小数 |
| TConstantBool | 2 | 1（True #103335） | #106674 | 379 | parTirPhysic/parTirTendu/parShotOnGround 等布尔参数 |
| TConstantWideString | 9 | 9 | 无 | 9 | AmmoType 字符串（ATGM/Artillery/SAM/Canon/Autocannon/Grenade/Bullet/LAW/Rocket） |
| TConstantLocalisationToken | 12 | 12（LocalisationHash） | 无 | 30 | UI 评级 token（Very big/Big/…；Bad/Poor/…） |

- 五个类都**只声明 Value 一个属性**（各自 prop_id：Integer 149、Float 150、Bool 1408、WideString 1581、LocalisationToken 1578），都是纯叶子；TConstantFloat/TConstantBool 的前两个分别有 0 属性空对象（#194/#106674），TConstantInteger 只有 #160。
- 空常量三者互不相同：**#160 TConstantInteger（38 条）≠ #194 TConstantFloat（19 条）≠ #106674 TConstantBool（82 条）**。不要把空 TConstantInteger 与空 TConstantFloat 混用（`TConstantInteger` 没有 ExpectedType，只有被槽位选中的那一个才是“对”的类型）。

---

## 6. 怎么用 / 怎么改

1. **先定位槽位，不是找模块**：在引用图里找 `TActionCall.NamedParams[<key>]`、`TPinnableValue.InitialValue`、`TIntrinsicCall_2Param/3Param.ParamN`、`TIntrinsicCall_NParam.Params`、`TFunctionDeclaration.Code`。它不在单位的 `Modules` 表，也不能用 /unit 的“添加模块”挂上。
2. **当前 project 可编辑的只有 2 个常量**：`tconstantinteger_160`（props {}）与 `tconstantinteger_102`（Value=1），被 4 个 PV 引用（§4）。要做单槽实验，**常量、PV、descriptor、happening、template 逐层 clone 并重接**；`unit_editor.py clone-module` 只是 JSON 深拷贝当前模块（引用对象仍共享），clone 之后必须手动把父对象的 `$ref`/列表项换成新 id。
3. **命令形态**（在测试副本上，不直接改原 `data/editor/project.json`）：

   ```powershell
   python core\unit_editor.py clone-module tconstantinteger_102 --id ci_102_v2
   python core\unit_editor.py set ci_102_v2 Value 2
   python core\unit_editor.py clone-module tpinnablevalue_102825 --id pv_terrain_v2
   python core\unit_editor.py set pv_terrain_v2 InitialValue @ci_102_v2
   # 再 clone 拥有该 PV 的 TActionDescriptorLaunchEffetOnSousMobile #94119 等，
   # 把它的 LocalVariables 列表项换成新 PV，并沿 Actions/happening/template 往上 clone。
   ```

   `set` 的值走 JSON 解析，写 `2` 得到 int；写 `2.0` 会得到 float（不要给 Int32 槽写浮点）。`unit_model.py` 的 `set_prop` 只是写 `props[prop]`，不会自动 clone 引用。
4. **空 #160 怎么测 0**：不要往共享 #160 上 `set Value 0`。克隆它后 `set <clone> Value 0`（或 `new-module TConstantInteger --id ci_zero --prop Value=0`），把需要测的 PV/Param 指向这个显式 0 的新对象；原始 #160 作为 baseline。要测“缺省/未设”就删掉该 PV 的 `InitialValue` 属性（不是设 0）。
5. **表达式域（2Param/3Param/NParam/FunctionDeclaration）当前 project.json 没导入**（0 个 TIntrinsicCall、没有 #113877 资源）：/unit 改不到；需要通用 NDF 表编辑器或后续补导入。克隆整个表达式子树，再改 `ParamN`/`Code` 的 `$ref`；`_ShortDatabaseName` / `Intrinsic`（raw 30=ifte）不要按语义重写（照现有节点整抄）。
6. **批量改值**：原版 71 个值全局唯一对象是“按值 intern”的约定；克隆会产生同值副本，是否与同值另一对象等价未知。不要按值批量替换，按对象 id / 引用图逐条走（#102、#160、#178、#106211 等被多个域共用）。

---

## 7. 坑（TL;DR）

1. **共享面极大**：`#102=1` 36 条入边/34 个父、反向 2,204/2,204 地面单位；空 `#160` 38 条/36 个父、2,109 个单位；`#178`/`#106211` 各 39 条；`#95=2` 32；`#184=5` 15。**先克隆，再沿父链重指**；只 clone 常量而不换父指针 = 改了所有共用者。
2. **T-34 的 2 个整数常量都跨槽**：#102 同时是 `parScale` 与 `parTerrain` 的初值；#160 同时是 `parInitialShotDelay` 与 `parShotCount` 的初值。不要直接 `set tconstantinteger_102 Value ...` / `tconstantinteger_160 Value ...`。
3. **空 #160 ≠ Value=0**：它是 0 属性对象。0 的证据（ToVector (0,0,0)、`>= #160`、`== #160`、0 档分支、#136 Code、rd_mod 的“缺省 float 零”）很强，但 Toolkit 说 Unset≠0，且原版无显式 0，**未实测**。不要给 #160 补 Value，也不要把空常量当坏引用删掉。
4. **NamedParams 只有 3 个键用整数常量**：parPaleLength、parPaleCount、parPower（parPower 3 条 int 1；parPower 其余 201 float + 26 PV）。`parTerrain`/`parShotCount`/`parInitialShotDelay` 等键全经 TPinnableValue——不要在 NamedParams 里直接塞 TConstantInteger。
5. **别把三个空常量混了**：#160 TConstantInteger（38）、#194 TConstantFloat（19）、#106674 TConstantBool（82）。它们不是同一类，也不是同一个对象。
6. **int/float 混用**：11 个 ExpectedType=float 的 PV 指向 TConstantInteger；2Param/3Param 的阈值/分支里也混用 int/float。不要“修正”；改成 float 类型之后的运行时行为未测。
7. **全不同 ≠ schema 要求**：71 个值互异只是原版值 interning 的惯例；克隆同值对象是否被引擎接受/是否等价，未知。
8. **Int32 有符号**：−5 #198 合法（TotalEvaluator 下界）；不要按 unsigned 处理。
9. **`TFunctionDeclaration.Code → #160` 只有一个**（#136 TypeValueEvaluator）。不要把 #136 当 2Param/3Param；也不要以为 17 个函数都有整数 const（12 个有）。
10. **NParam 三个槽都指同一个对象**：#160 38 条边只有 36 个父（#106161 的 Params[0..2]）；不要按条数 = 父数。
11. **parPaleLength / parPaleCount 语义未证**：Toolkit 文档无字段说明；只有 mod WSD 示例用于 `FX_Binder_Rotor`（pale=桨叶），但原版 57 个调用 Action 是 `SFX_Tir_CanonAP_3_Instant_02_LR`、SousMobile 是 Bloc_Moteur_1/2。单位/语义改前先做视觉实验。
12. **值全不同、原版 71 个对象都没有 debug 名、全部非 top**：不是模块，也不是任何 `Modules` 表的项；`/unit` 只在 PV InitialValue 子对象里看得到它们。
13. **表达式域没有进 project**：`/unit` 的当前项目看不到 23 个表达式域常量（以及任何 TIntrinsicCall）；要改只能走通用表编辑器或补导入。
14. **不改 `data/editor/project.json`**：实验走 lead 统一测试通道（本档 tests 全 not_run）。

---

## 8. 证据与来源（摘要）

- 解析 `data/ndf/everything.ndfbin`：126,019 对象 / 375 类 / 385,763 条引用边。TConstantInteger class_id 24、prop_id 149 `Value`；72 个实例，71 个有 Value（全是 Int32 0x02），#160 props=[]；top=0、debug 名=0、无入边=0、出边=0。
- 值 71 个全不同，−5～100000，中位 450，总和 157,688；桶见 §2.1；无 0。
- 引用 283 条 / 204 父：NamedParams 117（60 父/59 常量）、3Param 99（81/8）、2Param 46（46/23）、PV 14（14/3）、NParam 6（2/2）、FD 1（1/1）。入度分布与 top 见 §2.1 与 §3.8。
- T-34 闭包 295 对象 → 2 个 TConstantInteger（#102、#160）、4 条 PV 边；路径见 §4。project 2 个 module 与 4 个 PV 引用亦与之一致。
- 201–240 行浅层 03-visual.md 的计数（NamedParams 117、Initial 14）与本次一致；浅层没有 TConstantInteger 专节，也没有 T-34 的 2 个清单（本档补上）。
- 兄弟实测：TConstantFloat 115/556、TConstantBool 2/379、TConstantWideString 9/9、TConstantLocalisationToken 12/30。
- 社区：WGRD Mod Toolkit `effects.md`（parPower/parShotCount/parWaitBetweenShot/parInitialShotDelay 的编辑器含义）、`values-and-ownership.md`（Unset≠零）；rd_mod `missile.md:576`（parInitialShotDelay→常数 160，“缺省 float 零”）；rd_mod 的 XJU9_FPV_Visual WSD 第 478–509 行（parPaleLength/parPaleCount 用于 FX_Binder_Rotor 的 FX_Helice_1/2，1182/4、215/2）。**Toolkit / rd_mod 均无 TConstantInteger 字段级文档，也无 parPaleLength/parPaleCount 的词条**。
- WRG-Patcher `GraphEquivalence.h:74–100`：CopySafe 白名单含 TConstantInteger。
- web_search（英语/中文关键词）：未找到 TConstantInteger 的字段级社区文档；TK3600 wiki 的 cheat sheet 未提常量类。
- 完整来源清单见 `data/modules/deep/TConstantInteger.json` 的 `sources`。

**可复现的关键断言（只读）**

```python
import sys
sys.path.insert(0, r"core")
import ndf_explore as E
m = E.Model(); n = m.n
ci = [o for o in n.objects if m.cls(o) == "TConstantInteger"]
assert len(ci) == 72 and sum(1 for o in ci if not o.props) == 1
assert [o.id for o in ci if not o.props] == [160]
vals = sorted(o.props[0][1].value for o in ci if o.props)
assert len(vals) == 71 and len(set(vals)) == 71
assert (vals[0], vals[-1]) == (-5, 100000)
assert all(o.props[0][1].type == 0x02 for o in ci if o.props)   # Int32
assert not any(o.top for o in ci)
# 入边/按宿主统计的 walker（略）→ 283 / 204；宿主分别是 117/99/46/14/6/1
```

---

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 做什么 | 预期 / 判据 |
|---|---|---|
| **T-CI-01** | 空 #160 vs 显式 0/1/缺 Init：克隆 T-34 tag1 的 #94119→#102822(parInitialShotDelay, float) 与 tag3 的 #94121→#102840(parShotCount, float)，A=原 #160；B=克隆 #160 改 Value=0；C=克隆改 Value=1（或 2）；D=删除 InitialValue。触发 T-34 开火对比首轮延迟/特效次数。 | A≈B 且 C 变化 → #160=0；A≈D → #160 更像 Unset；否则空 #160 有独立默认。 |
| **T-CI-02** | 静态写回：测试副本 `new-module TConstantInteger --id ci_zero --prop Value=0` 或 clone #160 后 `set Value 0`，保存/重载 `unit_editor check`，看 Int32 0 是否被接受、props 是否出现 Value=0、引用是否保留。 | 预期接受（schema 无 0 禁区）；若 check 报错 → 显式 0 不可用。 |
| **T-CI-03** | float 类型 PV 的 int 常量：克隆 #59003→TActionCall #81186→PV #94124 parScale(float, InitialValue=#102=1)，把副本 #102 改 Value=2；另用 TConstantFloat 2.0 对照；看 Fx_Cadavre_OnCrash / Stress 烟是否放大。 | int 2 与 float 2.0 同效 → 隐式按 float 读；否则 int 写法在该槽不生效/走别的路径。 |
| **T-CI-04** | 表达式 0 档：克隆 #113877 的 FuelCapacityIndexColorEvaluator #113927 的 0 档分支（3Param Param1/Param2 → #160），换成新建 TConstantInteger Value=0；单位燃料比 <1 时比较卡面色档。再换 Value=1 对照。 | 显式 0 与原 #160 同档 → 该分支确为 0；不同 → 空对象非字面 0。 |
| **T-CI-05** | parPaleLength / parPaleCount 语义：克隆 #89826 TActionDescriptorLaunchEffetOnSousMobile → #100166 TActionCall（SFX_Tir_CanonAP_3_Instant_02_LR；parPaleLength=#106210=1419、parPaleCount=#106211=4），分别改 3000 / 8，观察 Bloc_Moteur 旋翼/发动机特效或声音变化。 | 长度变化使桨叶/尾迹变长、数量变化改变叶片数量/密度 → 证实“pale=桨叶”；否则是占位/别的含义。 |
| **T-CI-06** | parPower 的 int 写法：克隆 TSequencingActionHappening #88622 → TActionCall #99531（FX_Vehicule_Dest02_Fire，parPower→#102=1）并改 Value=3；再对照 TConstantFloat 3.0。观察载具毁伤火焰。 | int 3 与 float 3.0 同效 → parPower 槽会把 int 当 float 读；int 无效而 float 有效 → 3 处是遗留/错配。 |
| **T-CI-07** | ToVector：克隆 #99988(parInitialSpeed,float3)、#113706(parRadius,float3)（InitialValue=#106161，三个 #160）与 #99989(parColor,float3)（#106162，三个 #102=1），把 Params 的 3 个空 #160 换成显式 0 新常量、3 个 #102 换成显式 1 新常量；比干扰弹速度/半径/颜色。 | 显式 0 与原 #160 同效、parColor 仍白 → 空 #160 在 ToVector 中确为 0。 |

（`tests` 原样写在 JSON 里，全部 `status: "not_run"`；本档未启动游戏、未写 NDF。）

---

## 10. 未决问题

1. **空 #160 的运行时值**：是字面 0，还是 Unset/默认？正向证据（ToVector 的 (0,0,0)、`>=`/`==` 比较、0 档、#136 Code、rd_mod 笔记）很多，但无显式 0 样本、Toolkit 说 Unset≠0、未实测。
2. **显式 Value=0 是否合法**：全库 0 个 TConstantInteger=0（TConstantFloat 无 0.0、TConstantBool 无 False）；是否被引擎保留/禁止、是否有隐藏规则，未知。
3. **Value 缺失的读值路径**：C++ 默认 0、求值器特判空对象，还是报错回退？#136 TypeValueEvaluator.Code=#160 是“故意为 0 的叶子”还是占位？
4. **int/float 隐式转换**：11 个 float PV 指向 TConstantInteger；2Param/3Param 混用 int/float 常量与上下文变量。引擎是 coerce、按声明、还是报错？换成 TConstantFloat 是否等价未知。
5. **类层次**：TConstantInteger 是否继承 `Eugen::Evaluable`：re_rtti.txt 未检出 TConstantInteger 的符号，只能由槽位与叶子结构推。
6. **parPaleLength / parPaleCount 的真实语义/单位**：文档无字段级说明；mod WSD 的 FX_Binder_Rotor 用法 vs 原版 SFX_Tir_CanonAP_3_Instant_02_LR + Bloc_Moteur_1/2 不一致；“pale=桨叶”是推断。
7. **3 个 parPower 用 int 1**：是有意的整数写法还是旧模板/复制错？改成 TConstantFloat 1.0 是否等价未测。
8. **为何 57 个 Bloc_Moteur 调用的 Action 名是 SFX_Tir_CanonAP_3_Instant_02_LR**（名字像反坦克炮音效）却有旋翼参数：TActionCall.Action 是通用调用名；是共享/组合动作还是历史遗留，无引擎文档可证。
9. **同值对象重复是否合法/等价**：原版 71 个值全局唯一对象；克隆出同值对象是否被接受、是否按值 intern，未知。
10. **统计范围**：仅 `data/ndf/everything.ndfbin`；docs/SCRIPTING.md §2.1 说明 `ndfscripting.ndfbin` 里另有 TConstantInteger×2，其它场景/战役 ndf 未纳入，所以全游戏常量数可能 >72。
11. **#136 TypeValueEvaluator 恒 0**：是否意味着 typeValueEvaluation 项永远为 0、该评分维度已弃用，还是 #160 在此有“无/未填”的特殊含义？
12. **空 #160 作模板**：克隆 #160 并补 Value=0 后是否与 #160 行为一致？若引擎按“空对象”特判则不一致（T-CI-01/02 待做）。
13. **T-34 的 #102 / #160 四个槽是否都真被运行时读**：parTerrain/parScale、parInitialShotDelay/parShotCount 中可能有些只是默认占位；如 #102840 parShotCount=0 是否表示“无特效/默认 1”未知（T-CI-01）。

---

## 附录 A · 72 个实例全表（按 Value 升序，空 #160 最后）

> 宿主缩写：**A** = `TActionCall.NamedParams`（`pL`=parPaleLength、`pC`=parPaleCount、`pW`=parPower）；**2P** = `TIntrinsicCall_2Param`；**3P** = `TIntrinsicCall_3Param`；**PV** = `TPinnableValue.InitialValue`；**NP** = `TIntrinsicCall_NParam.Params`；**FD** = `TFunctionDeclaration.Code`。
> 入引用 = 指向该常量的 ObjectReference 边数（含同一父对象的多个槽）。

| Value | 对象 | 入引用 | 宿主构成 |
|---|---:|---:|---|
| -5 | #198 | 2 | 2P×1 3P×1 |
| 1 | #102 | 36 | A:pW×3 2P×6 3P×18 PV×6 NP×3 |
| 2 | #95 | 32 | A:pC×8 2P×5 3P×19 |
| 3 | #178 | 39 | A:pC×16 2P×5 3P×18 |
| 4 | #106211 | 39 | A:pC×19 2P×2 3P×18 |
| 5 | #184 | 15 | A:pC×9 2P×3 3P×1 PV×2 |
| 6 | #106537 | 3 | A:pC×2 2P×1 |
| 7 | #106351 | 2 | A:pC×1 2P×1 |
| 8 | #106448 | 2 | A:pC×1 2P×1 |
| 9 | #114081 | 1 | 2P×1 |
| 10 | #114145 | 1 | 2P×1 |
| 11 | #106322 | 1 | A:pC×1 |
| 20 | #114035 | 2 | 2P×2 |
| 30 | #114169 | 1 | 2P×1 |
| 40 | #114192 | 1 | 2P×1 |
| 100 | #92 | 5 | A:pL×1 2P×3 3P×1 |
| 107 | #106329 | 1 | A:pL×1 |
| 110 | #106536 | 1 | A:pL×1 |
| 150 | #106331 | 1 | A:pL×1 |
| 155 | #106317 | 2 | A:pL×2 |
| 215 | #106231 | 1 | A:pL×1 |
| 236 | #106215 | 1 | A:pL×1 |
| 237 | #106212 | 1 | A:pL×1 |
| 240 | #106532 | 1 | A:pL×1 |
| 280 | #106224 | 3 | A:pL×3 |
| 290 | #106229 | 1 | A:pL×1 |
| 300 | #106320 | 1 | A:pL×1 |
| 310 | #106341 | 1 | A:pL×1 |
| 322 | #106354 | 1 | A:pL×1 |
| 370 | #106221 | 1 | A:pL×1 |
| 376 | #106235 | 1 | A:pL×1 |
| 377 | #106600 | 1 | A:pL×1 |
| 387 | #106233 | 1 | A:pL×1 |
| 408 | #106450 | 1 | A:pL×1 |
| 430 | #106444 | 1 | A:pL×1 |
| 450 | #106586 | 1 | A:pL×1 |
| 500 | #114171 | 1 | 2P×1 |
| 570 | #106531 | 1 | A:pL×1 |
| 580 | #106352 | 1 | A:pL×1 |
| 650 | #106534 | 1 | A:pL×1 |
| 700 | #114062 | 1 | 2P×1 |
| 860 | #106449 | 1 | A:pL×1 |
| 900 | #106316 | 2 | A:pL×2 |
| 967 | #106214 | 1 | A:pL×1 |
| 1000 | #114172 | 1 | 2P×1 |
| 1075 | #106330 | 1 | A:pL×1 |
| 1100 | #106220 | 1 | A:pL×1 |
| 1140 | #106328 | 1 | A:pL×1 |
| 1182 | #106230 | 1 | A:pL×1 |
| 1200 | #106232 | 1 | A:pL×1 |
| 1290 | #106535 | 1 | A:pL×1 |
| 1398 | #106353 | 1 | A:pL×1 |
| 1419 | #106210 | 1 | A:pL×1 |
| 1450 | #106567 | 1 | A:pL×1 |
| 1500 | #106580 | 2 | A:pL×1 2P×1 |
| 1505 | #106409 | 1 | A:pL×1 |
| 1537 | #106234 | 1 | A:pL×1 |
| 1600 | #106340 | 1 | A:pL×1 |
| 1612 | #106228 | 2 | A:pL×2 |
| 1742 | #106599 | 1 | A:pL×1 |
| 1775 | #106399 | 1 | A:pL×1 |
| 1800 | #106263 | 2 | A:pL×2 |
| 1849 | #106381 | 2 | A:pL×2 |
| 2000 | #114193 | 1 | 2P×1 |
| 2150 | #106349 | 1 | A:pL×1 |
| 2230 | #106371 | 1 | A:pL×1 |
| 2311 | #106350 | 1 | A:pL×1 |
| 3000 | #114211 | 1 | 2P×1 |
| 3547 | #106447 | 1 | A:pL×1 |
| 3548 | #106533 | 1 | A:pL×1 |
| 100000 | #114080 | 1 | 2P×1 |
| ∅（0 属性） | #160 | 38 | 2P×5 3P×23 PV×6 NP×3 FD×1 |

> 行数复核：71 个有值 + 1 个空 = 72；有值 71 个互不相同。入引用逐行相加 = 283，与 §3.1 / §2.1 一致。
