# TConstantFloat · 浮点常量（深度档案）

> 状态：`needs_test`（静态数据 + 文档研究完成，未进游戏） · 置信度：**确定（结构/数值）** · 作者：`deep-constantfloat` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + 仓库文档 + 社区文档。
> **没有启动游戏；tests 全部是待执行的实验规格（not_run）。**

---

## 0. 一句话

只装一个 `Float32` 的**常量叶子对象**：`TActionCall.NamedParams`、`TPinnableValue.InitialValue`、`TIntrinsicCall_2Param/3Param` 的 Param 槽位直接指向它，求值器把它当数字字面量。它自身没有任何出引用。

- 实例 **115** 个（唯一声明属性 `Value`，`Float32`）；**114** 个有 Value、**1** 个（`#194`）**0 属性**（空对象）。
- 114 个值**互不相同**：范围 `-1.0`（#193）～ `300000.0`（#109747）；70 个整数 / 44 个小数；107 正 / 7 负；**没有显式 0.0**。
- 556 条入引用 / 367 个直接拥有者：`TActionCall.NamedParams` **389**（仅 `parPower` 201 + `parFluidFriction` 188）、`TPinnableValue.InitialValue` **86**、`TIntrinsicCall_2Param` **78**、`TIntrinsicCall_3Param` **3**；无出引用，0 个无人引用，0 个 top 对象。
- 引用最多：`0.01 #103336`(155)、`2.0 #103460`(74)、`3.0 #103334`(62)、`4.0 #106372`(31)、`5.0 #106709`(31)、`1.0 #180`(20)、空 `#194`(19)、`0.2 #106698`(16)。
- **T-34-85M 可达 12 个 TConstantFloat**（不是浅层文档写的 4 个）：6 个在三条开火链，6 个在 DeathExplosionAmmo 烟链。

---

## 1. 它做什么：求值树里的数字叶子

`TConstantFloat` 在类表里只有 1 个声明属性 `Value`（Float32，prop_id 150，class_id 25），没有 `_ShortDatabaseName`、`ExpectedType` 或任何指针。它有三个求值槽位：

```text
TActionCall.NamedParams["parPower" / "parFluidFriction"] ──→ TConstantFloat
TPinnableValue.InitialValue ─────────────────────────────→ TConstantFloat
TIntrinsicCall_2Param/3Param.ParamN (BinopCall 的运算数) ─→ TConstantFloat
```

- **值源定位**：`TActionCall.NamedParams` 的值源共 5 种：`TPinnableValue`、`TConstantFloat`、`TConstantBool`、`TConstantInteger`、`TIntrinsicCall_2Param`。TConstantFloat 是其中只装 Float32 的一类叶子。
- **RTTI 旁证**：`archive/shelved/reverse_engineering/re_rtti.txt` 有 `TProperty<evector<refptr<TEvaluable>>,TActionCall>`（01E49748）、`TTypedPropertyTraitsDico<TFastToken<9>, refptr<TEvaluable>>`（01E47E10）；`TPinnableValue@Evaluable@Eugen`（4976）、`TIntrinsicCall_2Param@Evaluable@Eugen`（14111）都是同一 Evaluable 家族。**re_rtti 里未检到 TConstantFloat 自身修饰名**，所以“它继承 Evaluable”是据槽位与类名的推断（见 §10）。
- **两个服务域**（不能只当作 GFX 参数）：
  1. **外观/动作参数**：T-34 的 parPower、parFluidFriction 直接常量；parInitialSpeed、parWaitBetweenShot、Radius/Height/Density 等则是 `TPinnableValue.InitialValue` 背后的常量或 `TIntrinsicCall` 表达式里的常量。
  2. **数值求值表达式**：`TModernWarfareUnitDescriptorResource #113877` 的 `AccuracyEvaluable`、`SpeedEvaluable`、`RangeIndexColorEvaluable` 等 `*Evaluable` 字段，经对象图可达 **46 个 TConstantFloat**（374 对象闭包）；`TFunctionCall #118 → TFunctionDeclaration #139.Code`（TStrategicMapAutoResolveCalculatorDescriptor 链）用 #180/#193/#194 三个。这些不属于 `TActionCall`，但也是本类的真实消费者。
- 它**不发声、不引用别的东西**：数组/映射都靠别的对象指进来，自身是叶子。

---

## 2. 声明属性（全部 1 个）

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `Value` | `Float32` | **114 / 115** | 唯一的声明属性；存一个 IEEE-754 binary32 字面量。无类型标签、无名字。 |

`schema_reference.json` 的该条目：`objects: 115`、`props: [Value, Float32, used 114, total 115, fill 0.991, samples 10.0 / 1000.0 / 35.0]`；与本次直接解析一致（10.0=#107、1000.0=#109、35.0=#112）。**#194 没有任何属性**（不是 Value 缺省，而是 `props=[]`）。

### 2.1 数值分布（114 个有值实例）

- **全不同**：114 个值没有重复（原版同一数值共用同一个对象；没有两个 TConstantFloat 取同一个 float32）。min `-1.0`（#193），max `300000.0`（#109747）。
- **整数居多**：70 个是整数值；44 个是小数。107 正、**7 负**（-1.0 #193、-0.5 #114128、-0.4 #114095、-0.3 #114047、-0.2 #113996、-0.1 #113947、-0.05 #114092）。**无 0.0、无 NaN/Inf、无 -0.0**。
- 全部 114 个值都是精确 float32（Python `struct.pack('<f', …)` 往返一致）。

| 绝对值桶（读回值） | 个数 | 例 |
|---|---:|---|
| < 0.01 | 3 | 0.001 #113302、0.005 #109746、0.01 #103336（float32 读回 0.009999999776482582） |
| 0.01–0.1 | 13 | 0.012 #108499、0.05 #108818、−0.05 #114092 |
| 0.1–1 | 17 | 0.1 #108782、0.2 #106698、0.5 #106163、−0.5 #114128 |
| 1–10 | 20 | 1.0 #180、2.0 #103460、3.0 #103334、5.0 #106709、−1.0 #193 |
| 10–100 | 10 | 10.0 #107、35.0 #112、80.0 #114057 |
| 100–1000 | 9 | 120.0 #114100、500.0 #114019、1000.0 #109 |
| 1000–10000 | 22 | 2600.0 #111220、5200.0 #111221、9000.0 #114154 |
| 10000–100000 | 15 | 13312.0 #112324、55000.0 #108460、80000.0 #114180 |
| 100000–1000000 | 5 | 100000 #113301、120000 #108769、140000 #108506、180000 #108466、300000 #109747 |

> 桶边界用 Python 读回值：0.01 实际是 0.009999999776482582，所以落在 <0.01 桶。全表见[附录 A](#附录-a--114-个有值实例全表按-value-升序)。

**引用最多的 10 个常量**

| # | 常量 | Value | 入引用 | 构成 |
|---:|---|---|---:|---|
| 1 | #103336 | 0.01 (0.009999999776482582) | 155 | 154 个 TActionCall.parFluidFriction + 1 个 PV #107559 |
| 2 | #103460 | 2.0 | 74 | 72 个 TActionCall.parPower + 2 个 PV（#103179、#112712） |
| 3 | #103334 | 3.0 | 62 | 60 个 TActionCall.parPower + 2 个 PV（#103212、#112709） |
| 4 | #106372 | 4.0 | 31 | 29 个 TActionCall.parPower + 2 个 PV（#102918、#112703） |
| 5 | #106709 | 5.0 | 31 | 28 个 TActionCall.parPower + 3 个 PV（#102895、#111229、#112717） |
| 6 | #180 | 1.0 | 20 | 12 个 TActionCall.parPower + 4 个 PV + 3 个 TIntrinsicCall_2Param + 1 个 TIntrinsicCall_3Param |
| 7 | #194 | ∅（0 属性） | 19 | 11 个 TActionCall.parFluidFriction + 6 个 TIntrinsicCall_2Param + 1 个 TIntrinsicCall_3Param + 1 个 PV |
| 8 | #106698 | 0.2 (0.20000000298023224) | 16 | 15 个 TActionCall.parFluidFriction + 1 个 PV #102841 |
| 9 | #109094 | 0.8 (0.800000011920929) | 8 | 6 个 TIntrinsicCall_2Param + 2 个 PV |
| 10 | #106675 | 0.3 (0.30000001192092896) | 5 | 4 个 TActionCall.parFluidFriction + 1 个 PV #103344 |

入度分布：1 条×82、2×18、3×3、4×2、5×1、8×1、16×1、19×1、20×1、31×2、62×1、74×1、155×1。**33 个常量被 ≥2 处引用，82 个只有 1 条入引用，但没有一个无人引用。**

### 2.2 唯一空对象 #194

- `#194` 的 `props=[]`（**0 个属性**），不是只缺 Value；19 条入引用：
  - 11 个 `TActionCall.NamedParams["parFluidFriction"]`：**#113319、#113325、#113330、#113334、#113338、#113343、#113355、#113359、#113363、#113367、#113371**（这些 Action 全是 `FX_Dest01_Batiment_Base_33_100_Call`）。
  - 6 个 `TIntrinsicCall_2Param.Param1` 且 `_ShortDatabaseName = BinopCall">="`：**#113954、#113961、#113968、#113975、#114064、#114070**。前 4 个的 Param0 是 `TGetFromContext_Float`（读作 `x >= 0`），#114064 的 Param0 是另一个 TIntrinsicCall， #114070 的 Param0 是 TAlias。
  - `TIntrinsicCall_3Param #181.Param2`（#181 同时用 #193=-1.0 与 #194；`BinopCall"[]"` 索引表达式）。
  - `TPinnableValue #113305`（parWaitBetweenShot）的 `InitialValue`。
- 全库**没有**显式 `Value=0.0` 的 TConstantFloat；也**没有** TConstantInteger=0、TConstantBool=False 的实例（见 §5）。所以“空 #194 = 0.0”是**强推断而非实测**：
  - 支持：`x >= 空` 的 6 个比较、parFluidFriction=空的 11 个调用、parWaitBetweenShot=空 的初值，都是 0 才自然；rd_mod 把同形的空 TConstantInteger #160 记作「缺省 float 零」。
  - 反对/保留：WGRD Mod Toolkit《Value controls》明确说 **Unset 与 zero/false/empty text 不同，fallback depends on the field**。
- 因此：**不要给共享 #194 补 Value；不要把它复制成模板；要验证就克隆后测（T-CF-03）。**

### 2.3 Float32 不是十进制字面量

`Value` 存 binary32。读回常带误差，改值时按 Float32 写/比较：

| 输入概念 | 二进制读回 |
|---|---:|
| 0.01 | 0.009999999776482582（0x3C23D70A） |
| 0.1 | 0.10000000149011612 |
| 0.2 | 0.20000000298023224 |
| 0.3 | 0.30000001192092896 |
| 0.4 | 0.4000000059604645 |
| 2.4 | 2.4000000953674316 |
| 1/6 | 0.1666666716337204 |

---

## 3. 引用关系

### 3.1 直接引用（全部 556 条）

| 引用位置 | 条数 | 拥有者 | 不同常量 |
|---|---:|---|---:|
| `TActionCall.NamedParams`（map 值） | 389 | 201 个 TActionCall | 12 |
| `TPinnableValue.InitialValue` | 86 | 86 个 TPinnableValue | 72 |
| `TIntrinsicCall_2Param`（Param1 71 + Param0 7） | 78 | 78 个 2Param | 50 |
| `TIntrinsicCall_3Param`（Param1 2 + Param2 1） | 3 | 2 个 3Param（#164/#181） | 3 |
| **合计** | **556** | **367 个直接拥有者** | **115（全部）** |

- 无出引用（0 个 ObjectReference 属性）；115 个都不是 top 对象；0 个 unreferenced。
- 按直接拥有者类别汇总：仅 PV 54、仅 Intrinsic 41、PV+Intrinsic 8、Action+PV 8、Action+PV+Intrinsic 2（#180、#194）、仅 Action 2（#113302=0.001、#106676=0.45）。

### 3.2 `TActionCall.NamedParams`（389 条，201 个调用，只有两个键）

| key | 条数 | 常量取值（次数） |
|---|---:|---|
| `parPower` | 201 | 2.0×72、3.0×60、4.0×29、5.0×28、1.0×12 |
| `parFluidFriction` | 188 | 0.01×154、0.2×15、空 #194×11、0.3×4、0.001×2、0.45×1、0.15×1 |

- 201 个调用里，**188 个同时用两个键**、**13 个只用 parPower**（#94788、#100176、#101636、#112701、#112702、#112707、#112708、#112710、#112711、#112715、#112716、#112722、#112723）；没有只用 parFluidFriction 的调用。其余 128 个 TActionCall 不含直接 TConstantFloat。
- 其他 float 参数（`parInitialSpeed`、`parShotCount`、`parWaitBetweenShot`、`parRadius` 等）**不是**直接指向 TConstantFloat：前几个经 `TPinnableValue`，`parRadius` 经 `TIntrinsicCall_2Param`。

### 3.3 `TPinnableValue.InitialValue`（86 条，86 个 PV，72 个不同常量）

| `_ShortDatabaseName` | 条数 | 完整取值（float32 读回取近似） |
|---|---:|---|
| parWaitBetweenShot | 43 | 0.005, 0.01, 0.012, 0.015, 0.02, 0.025, 0.026, 0.03, 0.04, 0.045, 0.05, 0.06, 0.07, 0.08, 0.1, 0.15, 0.16667, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1, 2, 2.4, 3, 3.4, 4, 4.5, 5, 6, 6.5, 6.6, 7, 7.5, 8, 8.5, 10, 12, 15, 空 |
| parInitialSpeed | 15 | 250, 2750, 12000, 15000, 22000, 30000, 36000, 40000, 43000, 55000, 100000, 120000, 140000, 180000, 300000 |
| Radius | 11 | 260, 1300, 2600, 3900, 5200, 6500, 7800, 9100, 10400, 13000, 15600 |
| Density | 6 | 0.1, 0.5, 0.6, 0.7, 0.8, 1.0 |
| parPower | 5 | 1, 2, 3, 4, 5 |
| Height | 3 | 5200, 13312, 26000 |
| parShotCount | 2 | 1.0, 5.0 |
| parTimeBetweenFlare | 1 | 0.5 |

> 注：ExpectedType=float 的 PV 也可以指 TConstantInteger（原版如此）。上表只统计指向 TConstantFloat 的 86 条。

### 3.4 `TIntrinsicCall_2Param` / `_3Param`（80 个对象，81 条引用）

| `_ShortDatabaseName`（BinopCall） | 对象数 | Param0 / Param1 例 |
|---|---:|---|
| `"<"` | 41 | Param1 = 50.0、60.0、40.0…（比较上下文浮点） |
| `">="` | 16 | Param1 = 0.1、−0.1、−0.2、空 #194（`x >= 0`）等 |
| `"/"` | 7 | Param1 = 10.0、1000.0、35.0、1000.0…；#200/#202/#204 Param0 = 1.0 |
| `"*"` | 6 | Param1 = 0.8（全是 #109094） |
| `">"` | 4 | Param1 = 0.1、0.05、−0.05、−0.1（部分作 Param0） |
| `"=="` | 3 | Param1 = 0.05、1.5、2.5 |
| `"[]"` | 2 | #164 Param1=1.0；#181 Param1=−1.0、Param2=空 |
| `"-"` | 1 | #111 Param0=35.0 |

`TIntrinsicCall_2Param` 78 个对象、`_3Param` 2 个对象；`#181` 贡献 2 条（#193、#194）所以 81 条。大部分是单位面板的 `*Evaluable` 表达式，少部分是 T-34 的 smoke（#108478）。

### 3.5 间接上游 / 表达式域

- `TActionCall ← TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch / TSequencingActionHappening.ActionDescriptor / TSimultaneousAction.Actions`
- `TPinnableValue ← TActionDescriptorLaunchEffetOnSousMobile.LocalVariables / TActionCall.NamedParams / TActionCall.LocalVariables / TSimultaneousAction.LocalVariables`
- 表达式域：`TModernWarfareUnitDescriptorResource #113877`（1 个实例，32 个字段）的 `AccuracyEvaluable / SpeedEvaluable / RangeIndexColorEvaluable / ...` 闭包 374 个对象，含 **46 个 TConstantFloat**（#109、#194、#108769、#108782、#108818、#109755、#112738、#113301、#113947、#113996、#114002… 等）。`TFunctionCall #118 → TFunctionDeclaration #139.Code` 含 #180/#193/#194。

---

## 4. T-34-85M 用到的 TConstantFloat（12 个）

从 `Unit_T34_85M #19914` 对**全对象图**做 BFS：295 个可达对象（含 #19914 自身）中有 **12 个 TConstantFloat**、11 个 TActionCall。浅层 03-visual.md 只列了 4 个，**漏了 8 个**。

| # | 常量 | Value | T-34 引用槽（先克隆再改这些槽） | 备注 |
|---:|---|---:|---|---|
| 1 | #103460 | 2.0 | TActionCall #102835（tag1）/ #103352（tag2）/ #102842（tag3）的 `NamedParams["parPower"]` | 直连；三个调用都指同一个 #103460 |
| 2 | #103336 | 0.01 | 同上的 `NamedParams["parFluidFriction"]` | 直连；三个调用都指同一个 #103336 |
| 3 | #180 | 1.0 | #94119.LocalVariables[3] #102820（parShotCount）与 [4] #102833（parWaitBetweenShot）的 `InitialValue` | 一个常量被两个变量共用 |
| 4 | #108466 | 180000.0 | #94119.LocalVariables[7] #102834（parInitialSpeed）的 `InitialValue` | tag1 焰口初速；PV 共享 164 个描述符 |
| 5 | #108506 | 140000.0 | #94674.LocalVariables[7] #102902（parInitialSpeed）的 `InitialValue` | tag2（并列主炮）初速 |
| 6 | #106698 | 0.2 | #94121.LocalVariables[4] #102841（parWaitBetweenShot）的 `InitialValue` | tag3（TFiringHappening）等待 |
| 7 | #111220 | 2600.0 | #102856.LocalVariables[0] #108475（Radius）的 `InitialValue` | DeathExplosionAmmo 烟①；#111217 也复用此 PV |
| 8 | #111221 | 5200.0 | #102856.LocalVariables[1] #108476（Height）的 `InitialValue` | 烟① |
| 9 | #106163 | 0.5 | #102856.LocalVariables[2] #108477（Density）的 `InitialValue` | 烟① |
| 10 | #109094 | 0.8 | #102856.NamedParams["parRadius"] → TIntrinsicCall_2Param #108478（`BinopCall"*"`）.Param1 | Param0=#108475 Radius → radius×0.8 |
| 11 | #112324 | 13312.0 | #111217.LocalVariables[1] #111894（Height）的 `InitialValue` | 烟②（FX_Tir_ObusHE） |
| 12 | #108782 | 0.1 | #111217.LocalVariables[2] #111895（Density）的 `InitialValue` | 烟②；PV 也被其它烟调用共享 |

### 4.1 两条完整路径

**三条开火链（6 个常量）**：

```text
Unit_T34_85M #19914
 └ Modules[10] → TApparenceModelModuleDescriptor #28611
   └ Depiction → TTimelyReceiverFactoryCarrier #41578
     └ DepictionTemplate → TDepictionTemplate #53658
       ├ Actions['weapon_effet_tag1','tir','1'] → TCompositeHappening #59858 → #81182 → #94119
       │   ├ LocalVariables[7] #102834(parInitialSpeed).InitialValue → #108466 = 180000.0
       │   ├ LocalVariables[3] #102820(parShotCount).InitialValue → #180 = 1.0
       │   ├ LocalVariables[4] #102833(parWaitBetweenShot).InitialValue → #180 = 1.0
       │   └ EffetToLaunch → TActionCall #102835
       │       ├ NamedParams['parPower'] → #103460 = 2.0
       │       └ NamedParams['parFluidFriction'] → #103336 = 0.01
       ├ Actions['weapon_effet_tag2','tir','1'] → #59859 → #81760 → #94674 → #103352
       │   ├ LocalVariables[7] #102902(parInitialSpeed).InitialValue → #108506 = 140000.0
       │   └ #103352.NamedParams: parPower→#103460, parFluidFriction→#103336
       └ Actions['weapon_effet_tag3','tir_c','1'] → #59002 → #81184 → #94121 → #102842
           ├ LocalVariables[4] #102841(parWaitBetweenShot).InitialValue → #106698 = 0.2
           └ #102842.NamedParams: parPower→#103460, parFluidFriction→#103336
```

**DeathExplosionAmmo 烟链（6 个常量）**：

```text
Unit_T34_85M #19914.DeathExplosionAmmo → TAmmunition #20901
 └ FireDescriptor → TUniteDescriptor #34434
   ├ Modules[4] #47340 (TApparenceModelModuleDescriptor) → #59030 → #81209 → #94140 → ActionDescriptor #102856
   │   ├ LocalVariables[0] #108475(Radius).InitialValue → #111220 = 2600.0
   │   ├ LocalVariables[1] #108476(Height).InitialValue → #111221 = 5200.0
   │   ├ LocalVariables[2] #108477(Density).InitialValue → #106163 = 0.5
   │   ├ NamedParams['parRadius'] → TIntrinsicCall_2Param #108478(BinopCall"*").Param1 → #109094 = 0.8
   │   └ Action = FX_Prod_Batiment_Base_Smoke_33_Call
   └ Modules[3] #47339 (TFireModuleDescriptor).SmokeDescriptor → #59029
       └ Modules[4] #81208 → #94139 → #102855 → #108473 → ActionDescriptor #111217
           ├ LocalVariables[0] #108475(Radius).InitialValue → #111220 (复用)
           ├ LocalVariables[1] #111894(Height).InitialValue → #112324 = 13312.0
           ├ LocalVariables[2] #111895(Density).InitialValue → #108782 = 0.1
           └ Action = FX_Tir_ObusHE
```

### 4.2 共享提醒（T-34 这 12 个里）

- 重度共享：#103336 有 154 个调用 + 1 PV；#103460 有 72 个调用 + 2 PV；#106698 有 15 个调用 + 1 PV；#106163 3 个 PV；#109094 8 条；#180 20 条（12 个调用 + 4 PV + 4 Intrinsic）。
- **入度 1 不等于私有**：#108466 ← #102834（parInitialSpeed PV，被 **223** 处引用：164 个 TActionDescriptorLaunchEffetOnSousMobile + 59 个 TActionCall）；#108506 ← #102902（56 处）；#111220 ← #108475（8 处）；#112324 ← #111894（26 处）。常量本身只被 1 个对象指，但那个 PV 被很多单位共享。
- 反图闭包（含所有上游，不限本类语义）：#103336 可达 2,176 个 TDepictionTemplate / 2,003 个 TUniteAuSolDescriptor；#103460 1,270 / 1,835；#180 1,900 / 1,791；#108466 1,828 / 1,703；#106698 877 / 1,508。**必须克隆整条父链。**

---

## 5. 兄弟常量类对照

| 类 | 实例 | 有 Value | 空对象（入引用） | 不同值 | 入引用 | 主要引用位置 |
|---|---:|---:|---|---:|---:|---|
| **TConstantFloat** | 115 | 114 | #194（19） | 114 | 556 | NamedParams 389、PV 86、Intrinsic 81 |
| `TConstantInteger` | 72 | 71 | #160（38） | 71 | 283 | NamedParams 117、Intrinsic_3Param 99、Intrinsic_2Param 46、PV 14、Intrinsic_NParam 6、TFunctionDeclaration.Code 1 |
| `TConstantBool` | 2 | 1 | #106674（82） | 1（True） | 379 | NamedParams 376、PV 3 |
| `TConstantWideString` | 9 | 9 | — | 9 | 9 | TIntrinsicCall_2Param.Param1 9 |
| `TConstantLocalisationToken` | 12 | 12 | — | 12 | 30 | TIntrinsicCall_3Param.Param1 25 / Param2 5 |

- **TConstantInteger**：72 个对象、71 个不同值（-5～100000）；引用最多 #178=3（39）、#106211=4（39）、#160 空（38）、#102=1（36）、#95=2（32）、#184=5（15）、#92=100（5）。**没有显式 0**。T-34 的 `parInitialShotDelay` 初值就是 #160（不是本类）。
- **TConstantBool**：只有 2 个对象——#103335=True（297 条引用）与 **0 属性的 #106674（82 条）**；没有显式 False。T-34 的 parTirPhysic/parTirTendu 直接指 #103335；#106674 有 81 条 TActionCall.NamedParams 引用（68 个 parTirTendu、13 个 parTirPhysic，来自 70 个 TActionCall）+ 1 个 PV #112704。
- **TConstantWideString**：9 个值 = ATGM、Artillery、SAM、Canon、Autocannon、Grenade、Bullet、LAW、Rocket；全部被 TIntrinsicCall_2Param.Param1 引用（9 条，很可能是类型比较表达式的字符串）。
- **TConstantLocalisationToken**：12 个本地化 hash 值，30 条入引用，全部在 TIntrinsicCall_3Param。
- 结论：**数值/布尔常量族都用“0 属性空对象”承载零/False 的省略写法**（3 个空对象正是各类唯一的空）；但 Toolkit 文档的 Unset≠zero 提醒使这一点仍是待测推断。

---

## 6. 怎么用 / 怎么改

1. **定位**：先找引用槽，再决定改哪一层。T-34 主炮链：
   `Unit_T34_85M #19914 → #28611 → #41578 → #53658 → Actions[...] → #59858 → #81182 → #94119 → EffetToLaunch #102835`。`parPower`/`parFluidFriction` 的常量就在 #102835.NamedParams；`parInitialSpeed`/`parWaitBetweenShot` 在 #94119.LocalVariables 的 TPinnableValue.InitialValue。完整 12 个见 §4。
2. **克隆并改值**（CLI）：

   ```text
   python core\unit_editor.py clone-module tconstantfloat_103460 --id tconstantfloat_103460_v2
   python core\unit_editor.py set tconstantfloat_103460_v2 Value 20.0
   ```

   `unit_editor` 的 `set` 支持普通 JSON 数字（20.0 / 0.01）。`new-module TConstantFloat --id <id> --prop Value=20.0` 可建新对象。
3. **重指引用**：把要改的槽改成 `@tconstantfloat_103460_v2`。`NamedParams` 是 MapList，`set` 不能只改一键，需整表写回（`json:{"$map":[[{"$str":"parPower"},{"$ref":"tconstantfloat_103460_v2"}], …]}`）。TPinnableValue 是 `InitialValue` 一字段；Intrinsic 是 `Param0/Param1/Param2`。
4. **克隆父链**：只克隆常量/重指 NamedParams 不够——TActionCall #102835 自身被多处共享，改它的 NamedParams 会牵连其他模板。要逐层克隆 TActionCall → 描述符 → happening → 复合 happening → 模板 `Actions` 条目并重指。`unit_model.clone_module` 的注释也是“referenced objects stay shared until cloned themselves”。
5. **项目现状**：`data/editor/project.json` 的 206 个模块里只有 6 个 TConstantFloat：`tconstantfloat_180`=1.0、`tconstantfloat_108466`=180000、`tconstantfloat_103460`=2.0、`tconstantfloat_103336`=0.01、`tconstantfloat_108506`=140000、`tconstantfloat_106698`=0.2。DeathExplosionAmmo 烟链的 6 个（#111220/#111221/#106163/#109094/#112324/#108782）**没有导入**；要改需先 import / 新建。
6. **空对象别乱补**：#194（0 属性）是原版合法对象，19 处引用。不要给共享 #194 加 Value；如需零值，克隆后测（T-CF-03）。
7. **判断改哪层**：NamedParams 直指的 TConstantFloat 只有 parPower 与 parFluidFriction。要改 parInitialSpeed、parShotCount、parWaitBetweenShot、Radius/Height/Density，请改对应 `TPinnableValue.InitialValue`（并克隆该 PV）或 Intrinsic 表达式里的参数。不要“修” Key 与 `_ShortDatabaseName` 的错位（那是另一层，且是原版行为）。

---

## 7. 坑（TL;DR）

1. **共享极广**：#103336(0.01) 155 条入引用、#103460(2.0) 74、#103334(3.0) 62、#106372(4.0)/#106709(5.0) 各 31。改前克隆，且克隆整条父链。
2. **入度 1 ≠ 私有**：#108466 的唯一父对象 #102834 有 223 个父引用；#108506←#102902 56；#111220←#108475 8；#112324←#111894 26。
3. **同值多槽**：T-34 的 #180 同时供 parShotCount 与 parWaitBetweenShot；还供 12 个调用的 parPower 与 4 个 Intrinsic 运算数。就地改 1.0 会处处变。
4. **空对象 #194**：0 属性、19 条入引用；没有显式 0.0 的 float 常量。可能是 0.0，但 Unset≠零的社区文档与未实测要求**不要当事实**，也不要直接补 Value。
5. **NamedParams 直连浮点只有 parPower、parFluidFriction**；其他参数在 PV / Intrinsic 之后。改错层无效。
6. **Float32 误差**：0.01→0.009999999776482582、0.3→0.30000001192092896；比较/写回按 float32。114 个值 114 个不同：原版同值只存一份，克隆复制数值是预期。
7. **类只有 Value**：严格 schema，不能加 `ExpectedType`/`_ShortDatabaseName`。
8. **T-34 是 12 个不是 4 个**：补上 #108506、#106698 与 6 个烟常量。
9. **三个空常量不要混**：#194 TConstantFloat(19)、#160 TConstantInteger(38)、#106674 TConstantBool(82)。
10. **非 GFX 用途**：#113877 的 *Evaluable 表达式（46 个常量）、TFunctionDeclaration #139（3 个常量）；按名字只搜 TActionCall 会漏。
11. **project.json 只有 6 个** TConstantFloat；烟链 6 个未导入；NamedParams MapList 只能整表写回。

---

## 8. 证据与来源（摘要）

**数据（本档案全部实验依据，只读）**

- 解析 `data/ndf/everything.ndfbin`：115 个实例中 114 个有 `Value`（全为 Float32），1 个空（#194 0 属性）；114 个值互不相同；与 `schema_reference.json` 的 `objects=115, Value used 114/115, fill 0.991` 一致。
- 引用：556 条 / 367 个拥有者 = NamedParams 389（201 调用）+ PV.InitialValue 86（86 PV）+ Intrinsic2 78（78 对象）+ Intrinsic3 3（2 对象）；无出引用。
- T-34 BFS：从 #19914 可达 295 个对象 → 12 个 TConstantFloat（详细路径 §4）；11 个 TActionCall。
- 反图闭包：#103336→2,176 DepictionTemplate/2,003 单位；#103460→1,270/1,835；#180→1,900/1,791；#108466→1,828/1,703；#106698→877/1,508。
- 兄弟：TConstantInteger 72（71 值，空 #160 38）、TConstantBool 2（True #103335 297，空 #106674 82）、TConstantWideString 9、TConstantLocalisationToken 12；均只有 Value 一个声明属性。
- `data/editor/project.json`：6 个 TConstantFloat 模块（180/108466/103460/103336/108506/106698）。

**社区/文档**

- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/effects.md` §Weapon firing-effect overrides（53–61 行）：`parPower` = effect-specific visual power；`parShotCount`/`parWaitBetweenShot`/`parInitialShotDelay` = effect timing inputs；`parFluidFriction` = effect-motion friction；`parInitialSpeed` = physical unit unconfirmed。
- `.../parameters/values-and-ownership.md` §Types and absent values（30–34 行）：Unset 与 zero/false/empty text 不同，fallback depends on the field。
- `.../tutorials/weapons/weapon-editor.md` 17 行：共享武器要 Clone；57–59 行：Firing effect 在 Happening Composite。
- `archive/research/rd_mod-src/missile.md` 576 行：`parInitialShotDelay 126962→常数160，缺省float零`（这是 TConstantInteger #160，不是 TConstantFloat；仅作空常量语义旁证）。
- `docs/SCRIPTING.md` §2.1–2.3：effect-map 图中 TPinnableValue + TConstantFloat×4（#79 parPower 3.0 等）；scenario ndfscripting.ndfbin 不在本库，未统计。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` 01E47E10 / 01E484A0 / 01E49748 / 01E4A810（Evaluable 容器属性）、4976（TPinnableValue@Evaluable@Eugen）、14111（TIntrinsicCall_2Param@Evaluable@Eugen）；未检 TConstantFloat 自身符号。
- `archive/research/WRG-Patcher-src/src/ndf/classification/GraphEquivalence.h` 74–100 行：CopySafe 白名单含 TConstantFloat。
- web_search（"TConstantFloat Wargame Red Dragon"、"TConstantFloat Eugen NDF"、"NamedParams TActionCall Wargame Red Dragon"、"TPinnableValue Wargame"、"parFluidFriction parPower Wargame"）：**未找到本类字段级社区资料**；只有一般 modding 页面，不足引用。Toolkit 的 `parameters/*.md` 与 rd_mod `docs/*.md` 全 grep 也无 TConstantFloat 类条目。

---

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 改法（先克隆，再改） | 预期观察 |
|---|---|---|
| T-CF-01 | 克隆 T-34 主炮链（#102835/#94119/#81182/#59858 + 模板 Actions），只把副本 `NamedParams['parPower']` 由 #103460 改指 Value=20.0 的克隆常量 | 炮口烟/火光变大变亮（effects.md：parPower=effect-specific visual power）；不变则怀疑签名占位 |
| T-CF-02 | 克隆 #94119 + 9 个 LocalVariables；克隆 #180(1.0) 为 3.0；只把副本 #102820(parShotCount).InitialValue 指到克隆值（副本 #102833 仍指 #180）；再做双改变体 | 只改 count 时每发特效簇数变 3、间隔仍 1.0；双改则都变。若联动/原版也变，说明克隆链没断开 |
| T-CF-03 | 用 parFluidFriction 直指空 #194 的调用克隆链（如 #113319）：A=保留无属性 #194；B=克隆后加 Value=0.0；C=克隆后加 Value=0.2 | A 与 B 一致且异于 C → 空 #194 等价 0.0；否则 Unset 有独立默认 |
| T-CF-04 | 静态写回：克隆 #103336，写入 Value=0.01，重读 float32 应为 0x3C23D70A（0.009999999776482582）；0.3→0.30000001192092896；unit_editor set-save-reload 往返 | 数据测试；若十进制写回后读回不是这些位模式，写回有精度 bug |
| T-CF-05 | 克隆 T-34 主炮链（含 #94119 与 #102834），克隆 #108466=180000→90000，改副本 #102834.InitialValue 指向 | parInitialSpeed 降低 → 炮口粒子初速降低/射程变短；不变则可能只是签名占位 |
| T-CF-06 | 克隆 tag3 描述符 #94121 + #102841 变量，克隆 #106698=0.2→1.0，改副本 InitialValue 指向 | 第 3 条开火特效的 shot 间等待由 0.2 秒变 1.0 秒（parWaitBetweenShot=effect timing input）；不变则只是表现层输入 |

---

## 10. 未决问题

1. **空 #194 是否等于 0.0**：无显式 0.0 的 TConstantFloat；`x>=空`、parFluidFriction=空、parWaitBetweenShot=空 的用法都像 0，但未在引擎/游戏读值路径验证；Toolkit 说 Unset≠零、回退依字段。**T-CF-03 是检验。**
2. **显式 0.0/-0.0/删除 Value**：数据里没有 0.0 的 TConstantFloat 样本（int/bool 也没有 0/False 显式对象）；引擎接受度未测。
3. **继承关系**：re_rtti.txt 中未检到 TConstantFloat 自身修饰名；只能从 TActionCall 的 `refptr<TEvaluable>` 容器属性模板与同类命名推它是叶子 evaluable。
4. **缺失/类型不符的默认与 coerce 规则**：原版有 ExpectedType=float 却指 TConstantInteger 的 PV（#160/#102840 等）能工作；TConstantFloat 被当作 int/bool 槽会怎样未知。
5. **值全不同是否是引擎 intern**：同值复用同一对象是原版风格；重复建同值 TConstantFloat 是否合法/等价未知。
6. **三种入口是否等价**：NamedParams 直连、PV.InitialValue、Intrinsic 参数是否在求值时机/缓存/错误处理上一致？#180/#194 同时出现在三类里，未测。
7. **#113877 的 46 个常量映射到哪些 UI 字段/阈值未逐一映射**（#114002=50、#114003=60、#114010=40 像阈值但未证）；TFunctionDeclaration #139 的用途未解。
8. **统计范围**：仅 `data/ndf/everything.ndfbin`；scenario `ndfscripting.ndfbin`（VFX_Bank #73 等）不在本库，可能另有 TConstantFloat。
9. **T-34 的 12 个** 是对 #19914 做全对象图 BFS（295 个可达对象）所得；若运行时动态引用不在 NDF 图则可能漏。

---

## 附录 A · 114 个有值实例全表（按 Value 升序）

> Python 从 CNDF 读回的 float32 十进制值（未四舍五入）；`入引用` = 全库直接 ObjectReference 条数。另有 `#194` 无 Value、0 属性，19 条入引用（见 §2.2）。

| Value（float32 读回） | 对象 id | 入引用 |
|---|---:|---:|
| `-1.0` | #193 | 1 |
| `-0.5` | #114128 | 1 |
| `-0.4000000059604645` | #114095 | 1 |
| `-0.30000001192092896` | #114047 | 1 |
| `-0.20000000298023224` | #113996 | 1 |
| `-0.10000000149011612` | #113947 | 2 |
| `-0.05000000074505806` | #114092 | 2 |
| `0.0010000000474974513` | #113302 | 2 |
| `0.004999999888241291` | #109746 | 1 |
| `0.009999999776482582` | #103336 | 155 |
| `0.012000000104308128` | #108499 | 1 |
| `0.014999999664723873` | #108916 | 1 |
| `0.019999999552965164` | #109383 | 1 |
| `0.02500000037252903` | #109177 | 1 |
| `0.026000000536441803` | #108820 | 1 |
| `0.029999999329447746` | #108805 | 1 |
| `0.03999999910593033` | #108821 | 1 |
| `0.04500000178813934` | #108746 | 1 |
| `0.05000000074505806` | #108818 | 4 |
| `0.05999999865889549` | #108740 | 1 |
| `0.07000000029802322` | #109110 | 1 |
| `0.07999999821186066` | #108793 | 1 |
| `0.10000000149011612` | #108782 | 4 |
| `0.15000000596046448` | #108107 | 2 |
| `0.1666666716337204` | #109333 | 1 |
| `0.20000000298023224` | #106698 | 16 |
| `0.25` | #109102 | 1 |
| `0.30000001192092896` | #106675 | 5 |
| `0.4000000059604645` | #108795 | 1 |
| `0.44999998807907104` | #106676 | 1 |
| `0.5` | #106163 | 3 |
| `0.6000000238418579` | #108790 | 2 |
| `0.699999988079071` | #112741 | 1 |
| `0.800000011920929` | #109094 | 8 |
| `1.0` | #180 | 20 |
| `1.149999976158142` | #114098 | 2 |
| `1.25` | #114054 | 1 |
| `1.5` | #114014 | 1 |
| `2.0` | #103460 | 74 |
| `2.4000000953674316` | #109380 | 1 |
| `2.5` | #114103 | 1 |
| `3.0` | #103334 | 62 |
| `3.4000000953674316` | #108771 | 1 |
| `4.0` | #106372 | 31 |
| `4.5` | #109128 | 1 |
| `5.0` | #106709 | 31 |
| `6.0` | #108507 | 1 |
| `6.5` | #109168 | 1 |
| `6.599999904632568` | #108780 | 1 |
| `7.0` | #109104 | 1 |
| `7.5` | #108750 | 1 |
| `8.0` | #108742 | 1 |
| `8.5` | #108887 | 1 |
| `10.0` | #107 | 2 |
| `12.0` | #108517 | 1 |
| `15.0` | #108518 | 1 |
| `26.0` | #114051 | 1 |
| `35.0` | #112 | 2 |
| `40.0` | #114010 | 1 |
| `50.0` | #114002 | 1 |
| `60.0` | #114003 | 2 |
| `70.0` | #114052 | 1 |
| `80.0` | #114057 | 2 |
| `120.0` | #114100 | 1 |
| `170.0` | #114129 | 1 |
| `220.0` | #114153 | 1 |
| `250.0` | #111664 | 1 |
| `260.0` | #113388 | 1 |
| `300.0` | #114018 | 1 |
| `500.0` | #114019 | 3 |
| `700.0` | #114201 | 1 |
| `900.0` | #114105 | 2 |
| `1000.0` | #109 | 3 |
| `1200.0` | #114225 | 1 |
| `1300.0` | #113281 | 1 |
| `1500.0` | #114227 | 1 |
| `2000.0` | #114216 | 1 |
| `2500.0` | #114232 | 1 |
| `2600.0` | #111220 | 1 |
| `2750.0` | #113308 | 1 |
| `3000.0` | #114226 | 1 |
| `3900.0` | #112737 | 1 |
| `4000.0` | #114156 | 1 |
| `4500.0` | #114157 | 1 |
| `5000.0` | #114068 | 2 |
| `5200.0` | #111221 | 2 |
| `5500.0` | #114199 | 1 |
| `6500.0` | #112738 | 2 |
| `7000.0` | #114110 | 1 |
| `7500.0` | #114132 | 1 |
| `7800.0` | #112735 | 1 |
| `8000.0` | #114133 | 1 |
| `9000.0` | #114154 | 1 |
| `9100.0` | #112734 | 1 |
| `10000.0` | #114109 | 2 |
| `10400.0` | #112745 | 1 |
| `12000.0` | #113320 | 1 |
| `13000.0` | #112736 | 1 |
| `13312.0` | #112324 | 1 |
| `15000.0` | #113326 | 1 |
| `15600.0` | #112743 | 1 |
| `22000.0` | #108918 | 1 |
| `26000.0` | #113282 | 1 |
| `30000.0` | #109755 | 2 |
| `36000.0` | #108739 | 1 |
| `40000.0` | #108796 | 1 |
| `43000.0` | #108508 | 1 |
| `55000.0` | #108460 | 1 |
| `80000.0` | #114180 | 1 |
| `100000.0` | #113301 | 2 |
| `120000.0` | #108769 | 2 |
| `140000.0` | #108506 | 1 |
| `180000.0` | #108466 | 1 |
| `300000.0` | #109747 | 1 |
| （无 Value / 0 属性） | #194 | 19 |
