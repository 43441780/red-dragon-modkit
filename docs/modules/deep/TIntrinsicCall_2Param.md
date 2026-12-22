# TIntrinsicCall_2Param · 二元内建调用（Evaluable 表达式节点）（深度档案）

> 状态：`needs_test`（静态数据 + 文档/RTTI 研究完成，未进游戏） · 置信度：**确定（结构/分布/运算符语义）** · 作者：`deep-intrinsic2` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + 仓库文档 + RTTI。
> **没有启动游戏；下文 tests 全部是待执行规格（not_run）。**
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`。
> ⚠ **errata 2026-12-21（lead 补充任务）**：`Intrinsic` 的数值是 EvaluableIntrinsics 枚举内码，不是 TRAN 下标；旧稿“TRAN 名错位、以短名为准”的措辞作废。详见 §0 后的 errata 小节；1Param #196 也改读作很可能的 `round(partialEvaluation)`。

---

## 0. 一句话

`Eugen::Evaluable` 表达式树里的**二元运算节点**：`_ShortDatabaseName` = 10 种 `BinopCall_"…"` 运算之一，`Param0` / `Param1` 是两个求值器引用。它不是单位模块，没有顶层实例；177 个全部嵌在求值函数、一个 UI 资源与 6 个 `TActionCall.NamedParams["parRadius"]` 表达式里。**T-34-85M 只可达其中 1 个**：`#108478 = TPinnableValue(Radius) × 0.8`。

- **177 个实例**（与 `schema_reference.json` 一致），全部 **4/4 属性填满**：`_ShortDatabaseName`、`Intrinsic`、`Param0`、`Param1`；无 `ClassNameForDebug`、无 top-level 对象。
- ID 两簇：`76–205` 有 **41** 个（XP 计算 + 战略结算，共 12 个函数）；`108478–114230` 有 **136** 个（现代战争 UI 评分 + 烟雾动作）。
- 运算 10 种：`<` 68、`*` 20、`&` 19、`==` 18、`>=` 18、`/` 10、`>` 8、`+` 8、`-` 6、`|` 2。**全部是二元中缀，没有 Add/Min 之类命名函数**。
- **出边 354 条 → 196 个不同目标**；**入边 219 条**，**177/177 至少有 1 条入边**，没有孤儿。
- 宿主：**17 个求值函数**（`TFunctionDeclaration.Code`）、**TModernWarfareUnitDescriptorResource #113877 的 9 个直接表达式**、**6 个 `TActionCall` 的 `parRadius`**。
- ⚠ **errata 2026-12-21**：旧稿的“`Intrinsic` TRAN 名与真实运算对不上/错位”是误读。`Intrinsic` 数值是 EvaluableIntrinsics 枚举内码，不是 TRAN 下标；数值到语义：30 ifte, 31 Mul, 32 Greater, 33 Add, 34 Sub, 35 Div, 36 Lesser, 37 round, 38 Equal, 266 And, 267 GreaterEqual, 268 Or（推断）。`_ShortDatabaseName` 与它语义一致（短名仍是可读的运算符字段）。详见 §2.2 与下方 errata 小节。

### ⚠ errata 2026-12-21（lead 补充任务；据 TIntrinsicCall_3Param 深档交叉核对）

- **旧说法作废**：旧稿把 `Intrinsic` 原始值当 TRAN 下标（n.trans[31]=ifte、n.trans[36]=IntrinsicOperatorDiv…），于是称“10 对全错位、以短名为准、`Intrinsic` 只是成对复制的 token”。TRAN 下标 31 等只是另一套字符串标签，不是本字段的语义。
- **新解释（高可信推断，未实测）**：`Intrinsic` 是 EvaluableIntrinsics 枚举内码——数值到语义：30 ifte, 31 Mul, 32 Greater, 33 Add, 34 Sub, 35 Div, 36 Lesser, 37 round, 38 Equal, 266 And, 267 GreaterEqual, 268 Or（推断）。2Param 的 `_ShortDatabaseName` 与 `Intrinsic` 数值语义其实一致。
- **证据**：`TIntrinsicCall_3Param` 深档：124 个 3Param 全部 raw 30，21 个宿主字段（12 个 TFunctionDeclaration 根字段 + #113877 的 9 个直接字段）的公式全部还原为 `IF(cond){then}ELSE{else}`；RTTI 有 `TTernaryIntrinsic`（re_rtti.txt:14465）与 `TIfThenElse`（:14477）。1Param #196 raw 37 也属同一序列，读作 round。
- **同步更正**：1Param #196 由旧稿“括号分组（#196 包住 partialEvaluation）”改为“**很可能是 `round(partialEvaluation)`（枚举内码 37=round，未实测）**”，来自 3Param 深档对 #183/#197/#185 所引用 #196 的交叉核对。status 仍为 `needs_test`；引擎读哪个字段仍待 `intr2_t01`。完整 errata 见 JSON `lead_errata_2026_12_21`。
- **顺带同步（3Param 深档指出）**：`TGetFromContext_Float` 按 `_ShortDatabaseName` 是 9 个名字（新增 `parOptics`；#114009 的 `Name` 仍写 `parStabilizer`，待测）；17 个 TFunctionDeclaration 的 Code = 3Param 9 个 + 2Param 7 个 + TConstantInteger #160 1 个。

---

## 1. 它做什么：编译后的表达式 AST 节点

RTTI 把本类写在 `Eugen::Evaluable` 命名空间：

- `archive/shelved/reverse_engineering/re_rtti.txt:14110-14113`
  → `TIntrinsicCall_1Param/2Param/3Param/NParam@Evaluable@Eugen`
- 同段 14109-14113 还有 `TAlias`、`TFunctionDeclaration`、`TFunctionCall`；
- `re_rtti.txt:2522-2524` 另有 `TUnaryIntrinsic` / `TIntrinsic` / `TBinaryIntrinsic`（另一套通用 intrinsic 机制，非本类）。

它只做一件事：**对两个求值器求值，再按短名指定的运算合并**。

```text
TActionCall.NamedParams["parRadius"]
  → TIntrinsicCall_2Param #108478  (SDL=BinopCall_"*", Intrinsic raw=31 → 枚举内码 Mul)
        ├─ Param0 → TPinnableValue #108475  ("Radius", float; InitialValue=#111220=2600.0)
        └─ Param1 → TConstantFloat #109094  (0.8)
      = Radius × 0.8

TFunctionDeclaration #60 "VictoryLevelXPEvaluator"
  ├─ Params [TAlias #77 inGameDurationXP:unsigned, TAlias #78 inVictoryLevelMultiplier:float]
  └─ Code → TIntrinsicCall_2Param #76  (SDL=BinopCall_"*")
        = inGameDurationXP × inVictoryLevelMultiplier
```

**真实用例（重建公式；读法见附录 B）**

| 宿主 | 节点 | 短名 | 表达式 |
|---|---|---|---|
| VictoryLevelXPEvaluator #60 | #76 | `*` | `inGameDurationXP * inVictoryLevelMultiplier` |
| TotalXPEvaluator #73 | #85 | `*` | `(((inVictoryLevelXP + inKillsBonusXP) + inCommandPointsBonusXP) + inCasualtiesBonusXP) * inTotalXpMultiplier` |
| TotalEvaluator #147 | #183 | `<` | `5 < partialEvaluation`（总结果 clamp 到 −5..5，3Param 条件实现） |
| 直接表达式 `AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880` | #113937 | `<` | `parNumber < 3`（`#178` 是值=3 的 TConstantInteger，**不是值 178**） |
| 直接表达式 #113880 内 | #113900 | `&` | `(parNumber >= 0) & (parNumber < 3)` |
| TActionCall #102856 | #108478 | `*` | `PV(Radius) * 0.8` |

**`Intrinsic` 与短名的关系（2026-12-21 更正）**：
- 旧稿按 `n.trans[value]` 读 `Intrinsic`（31→ifte、36→IntrinsicOperatorDiv…），于是得到“错位”的假象；这些 TRAN 字符串是另一套标签，不是本字段的语义。
- 按枚举内码（推断）：31=Mul、36=Lesser…，与 `_ShortDatabaseName` 完全一致；17 个函数按短名读都是有意义的数值公式（与参数名 `inGameDurationXP`、`inVictoryLevelMultiplier`、`parAmmoType`、`parCapacity` 完全一致）。3Param 深档（21 宿主公式 + RTTI `TTernaryIntrinsic`/`TIfThenElse`）支持这一读法（§2.2、errata）。
- 引擎到底读哪个字段尚未实测（intr2_t01）；可读公式与字段配对都支持短名，且现在两字段语义一致。

---

## 2. 声明属性（全部 4 个）

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `_ShortDatabaseName` | `TableString` | **177 / 177** | 真实运算符短名：`BinopCall_"<"` 等 10 种。不是 schema 自动释义说的 “Descriptor_ 前缀”。 |
| `Intrinsic` | `TransTableReference` | **177 / 177** | EvaluableIntrinsics 枚举内码（推断；不是 TRAN 下标）。10 个值与短名一一对应且语义一致：数值到语义：30 ifte, 31 Mul, 32 Greater, 33 Add, 34 Sub, 35 Div, 36 Lesser, 37 round, 38 Equal, 266 And, 267 GreaterEqual, 268 Or（推断）。旧说“名字与运算错位”已改正。 |
| `Param0` | `ObjectReference` | **177 / 177** | 左操作数（Evaluable）。 |
| `Param1` | `ObjectReference` | **177 / 177** | 右操作数（Evaluable）；比较式中通常是阈值常量。 |

`data/reports/schema_reference.json` 条目：`objects: 177`；四属性 `used=177, total=177, fill=1.0`。它的 `_ShortDatabaseName` samples 写作 `33 / 47 / 48`，那是 `schema_reference.py` 的 `value_desc()` 对 TableString 输出的**字符串下标**；`n.strings[33] = BinopCall_"*"`、`[47] = BinopCall_">"`、`[48] = BinopCall_"+"`，与本次解析一致。`Intrinsic` samples = `TRAN ifte / IntrinsicOperatorMul / IntrinsicOperatorGreater`——这是 schema_reference 按 TRAN 下标显示的字面标签，不是语义，见 §2.2 与 errata。

### 2.1 `_ShortDatabaseName` 的 10 种运算

| 短名 | 读作 | 个数 | `Intrinsic` 数值（枚举内码，推断） | 旧稿按 TRAN 下标误读成 |
|---|---|---:|---|---|
| `BinopCall_"<"` | 小于 | **68** | 36 = IntrinsicOperatorLesser | IntrinsicOperatorDiv |
| `BinopCall_"*"` | 乘 | **20** | 31 = IntrinsicOperatorMul | ifte |
| `BinopCall_"&"` | 逻辑与 | **19** | 266 = IntrinsicOperatorAnd | CalqueArray_Objective |
| `BinopCall_"=="` | 等于 | **18** | 38 = IntrinsicOperatorEqual | round |
| `BinopCall_">="` | 大于等于 | **18** | 267 = IntrinsicOperatorGreaterEqual | CalqueArray_Labels |
| `BinopCall_"/"` | 除 | **10** | 35 = IntrinsicOperatorDiv | IntrinsicOperatorSub |
| `BinopCall_">"` | 大于 | **8** | 32 = IntrinsicOperatorGreater | IntrinsicOperatorMul |
| `BinopCall_"+"` | 加 | **8** | 33 = IntrinsicOperatorAdd | IntrinsicOperatorGreater |
| `BinopCall_"-"` | 减 | **6** | 34 = IntrinsicOperatorSub | IntrinsicOperatorAdd |
| `BinopCall_"\|"` | 逻辑或 | **2** | 268 = IntrinsicOperatorOr | CalqueArray_2DInterface_InGame |

合计 177。`_ShortDatabaseName` 必须是这些精确字符串（保留下划线、`BinopCall_` 前缀与内嵌引号）；177 个实例的该字段**没有其它值**。

### 2.2 `Intrinsic` 数值：EvaluableIntrinsics 枚举内码（2026-12-21 更正，高可信推断）

- 10 个短名与 10 个 `Intrinsic` 数值**固定一一对应**（上表，177 个实例无例外）。
- 旧稿把数值当 `n.trans` 下标，得到 `*`=ifte、`<`=IntrinsicOperatorDiv、`&`=CalqueArray_Objective 等配对，误称“10 对全错位”。那只是 TRAN 字符串池里的另一套标签（31 ifte、36 IntrinsicOperatorDiv…），不是这个字段指的函数名。
- 按 **3Param 深档**交叉核对：`TIntrinsicCall_3Param` 124 个的 raw Intrinsic 全是 30，而 21 个宿主字段的公式全部是 IF(cond){then}ELSE{else}（ifte）；RTTI 有 `TTernaryIntrinsic`（re_rtti.txt:14465）和 `TIfThenElse`（:14477）。把 2Param 的 10 种值、1Param #196 的 37 放进同一序列，得到：**数值到语义：30 ifte, 31 Mul, 32 Greater, 33 Add, 34 Sub, 35 Div, 36 Lesser, 37 round, 38 Equal, 266 And, 267 GreaterEqual, 268 Or（推断）**。
- 与“TRAN 下标”的巧合：31–38、266–268 恰好也落在 n.trans 的有效范围里（31=ifte、32=IntrinsicOperatorMul…），所以旧读法能自圆其说却对不上公式；266–268 还正好是 CalqueArray_* 图层名，280–282 的 IntrinsicOperatorAnd/GreaterEqual/Or 被图形/UI 字段当别的枚举用。这些字符串只是同名/相邻的 TRAN 项，不是本字段的语义表。
- 结论（实用）：**`_ShortDatabaseName` 与 `Intrinsic` 现在语义一致（推断）**；复制时按 key_fields 的数值内码/短名配对整抄，不要按 n.trans 字面名改写。此模型尚无导出枚举表或反编译字段读取证据，**仍为高可信推断、未实测**；引擎究竟读哪个字段仍需 `intr2_t01`。完整 errata 见 JSON `lead_errata_2026_12_21`。

### 2.3 `Param0` / `Param1` 类型分布（按目标对象类别，边数 / 不同对象数）

| Param0（左） | 边 | 不同 | 典型 |
|---|---:|---:|---|
| `TAlias` | 67 | 18 | #113932 `parRange:float` ×25、#113941 `parCapacity:int` ×16、#113931 `parAmmoType:estring` ×9；XP/战略函数的 `in*`、`firstBattalion*` 等 |
| `TIntrinsicCall_2Param` | 47 | 34 | 子表达式（如 `#113936 = parNumber >= 0`） |
| `TConstantInteger` | 3 | 3 | #102=1、#92=100、#184=5 |
| `TConstantFloat` | 7 | 5 | 1.0(#180)×3、35.0(#112)、0.1(#108782)、0.05(#108818)、−0.05(#114092) |
| `TIntrinsicCall_1Param` | 1 | 1 | #196（很可能是 `round(partialEvaluation)`；枚举内码 37=round，未实测；3Param 深档交叉核对） |
| `TPinnableValue` | 6 | 6 | 全是 `Radius`：`#108475 #112713 #112714 #112731 #112728 #113278` |
| `TGetFromContext_Float` | 41 | 9 | 按 `_ShortDatabaseName` 是 9 个名字：`parSize`、`parECM`、`parSealth`、`parSpeed`、`parStabilizer`、`parOptics`、`parAutonomy`、`parLogisticCapacity`、`parPourcentageTirDirectEnMouvement`；#114009 的 `Name` 仍写 `parStabilizer`（待测） |
| `TGetFromContext_I32` | 5 | 1 | `parNumber` #113985 |

| Param1（右） | 边 | 不同 | 典型 |
|---|---:|---:|---|
| `TConstantFloat` | 71 | 49 | 阈值 6500.0(#112738) / 7000.0 / 8000.0 / 100 / 1000.0 / 35.0(#112) / −5.0 / −1.0(#193) / 0.8(#109094) … |
| `TConstantInteger` | 43 | 23 | 1(#102)、2(#95)、3(#178)、100(#92)、5(#184)、空 #160 |
| `TIntrinsicCall_2Param` | 24 | 24 | 子表达式 |
| `TAlias` | 23 | 21 | `inPercent`、`secondBattalion*`、`maxBattalion*`、`parSpeedFakeFactor` 等 |
| `TConstantWideString` | 9 | 9 | `ATGM`、`SAM`、`Canon`、`Autocannon`、`Artillery`、`Grenade`、`Bullet`、`LAW`、`Rocket` |
| `TIntrinsicCall_3Param` | 3 | 3 | #187、#189、#191（`IF(...)` 分支） |
| `TGetFromContext_Float` | 3 | 1 | #113942 `parSize` |
| `TIntrinsicCall_1Param` | 1 | 1 | #196 |

- 合计 **354 条出边 → 196 个不同目标**：`TIntrinsicCall_2Param` 58、`TConstantFloat` 50、`TAlias` 36、`TConstantInteger` 23、`TGetFromContext_Float` 9、`TConstantWideString` 9、`TPinnableValue` 6、`TIntrinsicCall_3Param` 3、`TIntrinsicCall_1Param` 1、`TGetFromContext_I32` 1。
- **0 个悬空引用**；所有 `Intrinsic` 都能在 TRAN 表解析到。
- **2Param→2Param 子图无环**（DFS 验证）；没有两个源文件互相需要的问题。
- 最热的出目标：`#113932 parRange` 25 次、`#113941 parCapacity` 16、`#113931 parAmmoType` 9、`#113942 parSize` 7、`#114009 parStabilizer` 7、`#102=1` 6、`#109094=0.8` 6、空 `#194` 6、`#95=2` 5、`#178=3` 5、空 `#160` 5。

### 2.4 共享、空常量

- **29 / 177** 有 ≥2 个不同父对象：`#114070` 6 父、`#114106` 5 父、`#114082` 4 父、`#108478 / #113982 / #114187 / #114205` 各 3 父；其余 22 个 2 父。
- **9 个实例跨 TFunctionDeclaration 共享**：`#113979、#114030、#114039、#114089、#114141、#114166、#114189、#114209` 各被 2 个函数用；`#113982` 被 3 个函数用（RangeIndexColorEvaluator / AccuracyEvaluator / AmmoCapacityIndexColorEvaluator）。它们是同一批 `parAmmoType == 'ATGM' / 'SAM'` 判断。
- `#108478` 被 3 个 `TActionCall.NamedParams` 用（#102856、#112357、#113268）；`#113292` 被 2 个用（#113291、#115185）。6 个 parRadius 表达式全部共享同一个 `#109094 = 0.8`。
- **空常量**：`#160`（`TConstantInteger`，0 个属性）与 `#194`（`TConstantFloat`，0 个属性）被多处比较式引用（各 5 / 6 次），公式重建显示为 `<none>`。它们**不是坏引用**，位置相当于 0（如 `parRange >= <none>`、`(maxBattalionMoral == <none>)`）；是否真为 0 待实测。

---

## 3. 177 实例分布：3 个宿主族

| 宿主族 | 根对象 | 函数/字段 | 2Param 个数 |
|---|---|---|---:|
| XP 计算 | `TModernWarfarePlayerXPCalculatorDescriptor #50` → 5 个 `TFunctionCall #51–55` | GameDurationXPEvaluator #57、VictoryLevelXPEvaluator #60、WinstreakMultiplierEvaluator #62、BonusEvaluator #67、TotalXPEvaluator #73 | **18** |
| 战略自动结算 | `TStrategicMapAutoResolveCalculatorDescriptor #113` → 7 个 `TFunctionCall #114–120` | MoralEvaluator #124、CohesionEvaluator #128、DeckValueEvaluator #132、TypeValueEvaluator #136、SupportBonusEvaluator #139、PartialResultEvaluator #145、TotalEvaluator #147 | **23** |
| 现代战争 UI 资源 | `TModernWarfareUnitDescriptorResource #113877` | 5 个 TFunctionCall（下方函数）+ 9 个直接 3Param 表达式字段 | **130**（函数去重后 73 + 直接 57；函数归属计数为 83） |
| 动作参数 | 9 个 `TActionCall` | 6 个不同的 2Param（全是 `parRadius`） | **6** |

（四行相加 = 18 + 23 + 130 + 6 = **177**；UI 的 83 是含跨函数重复归属的函数计数，去重后 73。）

- **ID 两簇**：`76–205` 41 个 = XP 18 + 战略 23；`108478–114230` 136 个 = UI 资源 83 个函数节点 + 57 个直接表达式 + 6 个动作节点 − 10 个“跨函数重复归属”。
- **根归属（每个 2Param 第一个非表达式父节点）**：`TFunctionDeclaration` 114 个（其中 8 个被 2 个函数用、1 个被 3 个函数用 → 函数归属计数 124）；`TModernWarfareUnitDescriptorResource` 直接表达式 57 个；`TActionCall` 6 个。**没有跨这三类的共享**；无 top-level。
- **17 个 TFunctionDeclaration**：7 个的 `Code` 直接是 2Param（见 §4）；9 个的 `Code` 是 `TIntrinsicCall_3Param`（2Param 在其子树里）；另 1 个 #136 TypeValueEvaluator 的 `Code` 是空 TConstantInteger #160。

**现代战争 UI 资源 #113877 的 5 个函数**（TFunctionCall #113878/#113879/#113881/#113884/#113890）：

| 函数 | 2Param 数 | 说明 |
|---|---:|---|
| RangeIndexColorEvaluator #113894 | 40 | 按 `parAmmoType` 分支，`parRange` 分 5 档返回颜色索引 0..4 |
| AccuracyEvaluator #113899 | 4 | 火炮：`parRange/(parDispersionAngle*100000)`；否则 `parHitProbability*20` |
| AmmoCapacityIndexColorEvaluator #113904 | 30 | 按 `parAmmoType` 分支，`parCapacity` 分 5 档返回 0..4 |
| SpeedEvaluator #113913 | 2 | `(parSpeed/26.0)/parSpeedFakeFactor` |
| FuelCapacityIndexColorEvaluator #113927 | 7 | `parFuelCapacity/parAutonomy` 的 4 档颜色索引 |

**9 个直接表达式字段**（都指向 `TIntrinsicCall_3Param`，内部含 57 个 2Param）：`AccuracyAndHEAPPowerAndArmorIndexColorEvaluable #113880`、`SizeTokenEvaluable #113882`、`ECMTokenEvaluable #113883`、`SpeedIndexColorEvaluable #113885`、`StabilizerTokenEvaluable #113886`、`OpticsTokenEvaluable #113887`、`SealthTokenEvaluable #113888`、`AutonomyIndexColorEvaluable #113889`、`LogisticCapacityIndexColorEvaluable #113891`。

**6 个 TActionCall 的 `parRadius` 表达式**（9 条引用）：`#108478`（3 个 AC）、`#112727`、`#112729`、`#112733`、`#113280`、`#113292`（2 个 AC）。全部是 `TPinnableValue(Radius) * #109094(0.8)`。
对应的单位：`#102856 → Unit_152mm_SpGH_Dana`、`#112357 → Unit_ANZ_Pioniers`、`#112378 → Unit_BM_24M`、`#112417 → Unit_FlammPz_TO55`、`#112591 → Unit_A7_Corsair_II`；其余是测试单位 `Fire_FireTest1 / Fire_FireTest2 / Fire_FireTest3 / WargameFireForTestIA`（TUniteDescriptor，无 TUniteAuSolDescriptor 父）。

---

## 4. 引用关系

### 4.1 入边（谁引用它）—— 219 条，177/177 有入边

| 父类.属性 | 边数 | 不同 2Param 目标 | 说明 |
|---|---:|---:|---|
| `TIntrinsicCall_3Param.Param0` | **123** | 105 | 3Param `BinopCall_"[]"` 的条件（`IF(cond){then}ELSE{else}`） |
| `TIntrinsicCall_2Param.Param0` | **47** | 34 | 二元左操作数递归子表达式 |
| `TIntrinsicCall_2Param.Param1` | **24** | 24 | 二元右操作数递归子表达式 |
| `TActionCall.NamedParams` | **9** | 6 | 键都是 `parRadius`，值 = `PV(Radius)*0.8` |
| `TFunctionDeclaration.Code` | **7** | 7 | 7 个函数根（下方） |
| `TIntrinsicCall_3Param.Param2` | **7** | 7 | 3Param 的 else 分支 |
| `TIntrinsicCall_3Param.Param1` | **2** | 2 | 3Param 的 then 分支 |

7 个 Code 直接是本类的函数：`#60 VictoryLevelXPEvaluator`（→#76）、`#73 TotalXPEvaluator`（→#85）、`#124 MoralEvaluator`（→#148）、`#128 CohesionEvaluator`（→#152）、`#132 DeckValueEvaluator`（→#156）、`#145 PartialResultEvaluator`（→#167）、`#113913 SpeedEvaluator`（→#113951）。

**共享最多**：`#114070` 6 个父（全是 2Param）、`#114106` 5 父、`#114082` 4 父、`#108478` 3 父（TActionCall）、`#113982` 3 父（3Param）、`#114187` 3 父、`#114205` 3 父。无 top-level 对象。

### 4.2 出边（它引用谁）—— 354 条 → 196 个不同目标

- 详见 §2.3 的两张类型分布表。
- 跨类引用到的实体：`TPinnableValue`（6 个，全是 Radius）、`TGetFromContext_Float`（9 个）、`TGetFromContext_I32`（1 个 parNumber）、`TAlias`（36 个）、`TConstantFloat`（50 个）、`TConstantInteger`（23 个）、`TConstantWideString`（9 个）以及 1/2/3 参数的 `TIntrinsicCall_*`。
- 没有引用 `TConstantBool`（布尔常量不直接进本类，而是走 TAlias `inTheMoreTheBest:bool`）。
- 没有出引用到结构/资源/单位类。

---

## 5. T-34-85M：只可达 1 个，`#108478`

`Unit_T34_85M #19914` 的可达闭包 295 个对象中，**只有 1 个 `TIntrinsicCall_2Param`：#108478**（其余 176 个不可达）。路径（按对象引用）：

```text
TUniteAuSolDescriptor Unit_T34_85M #19914
  → DeathExplosionAmmo → TAmmunition #20901
  → FireDescriptor → TUniteDescriptor "Fire_Incendie" #34434
  → TApparenceModelModuleDescriptor #47340
  → Depiction → TTimelyReceiverFactoryCarrier #59030
  → DepictionTemplate → TDepictionTemplate #81209
  → Actions{[1 items]} → TSequencingActionHappening #94140
  → ActionDescriptor → TActionCall #102856
  → NamedParams{"parRadius"} → TIntrinsicCall_2Param #108478
        ├─ Param0 → TPinnableValue #108475  "Radius" (float, InitialValue #111220 = 2600.0)
        └─ Param1 → TConstantFloat #109094  (0.8)
      = Radius × 0.8
```

- `#108478` 被 3 个 `TActionCall` 共享：`#102856`（这条链，也被 `Unit_152mm_SpGH_Dana` 使用）、`#112357`（`Unit_ANZ_Pioniers`）、`#113268`（`Fire_FireTest1`）。
- `#109094 = 0.8` 被 6 个 2Param 共享。
- 当前 `data/editor/project.json` 里 **0 个 TIntrinsicCall_2Param / 0 个 #108478 / 0 个 #108475**（只导入 1 个单位、206 个 module；T-34 的 DeathExplosionAmmo → Fire_Incendie → #81209 这条链未导入）。所以 `/unit` 现阶段看不到本类。

---

## 6. 怎么用 / 怎么改

**它不是“添加模块”那类东西。** 177 个对象全是 `TFunctionDeclaration.Code` 或 `TActionCall.NamedParams` 下面的表达式子对象；单位模块槽（`Modules`/`TModuleSelector`）没有它的位置。`core/assemble_model.py` 现有 op（`clone_unit / clone_module / add_ref / add_unit_module / set_prop / remove_unit_module / remove_ref`）也没有表达式构造或克隆。

实际改法（按优先级）：

1. **改叶子，不换骨架**：`TConstantFloat/TConstantInteger.Value`（例如 #109094=0.8、#112738=6500.0）、`TAlias` 绑定、`TGetFromContext_*.Name`。公式常量通常被多个 2Param/函数共享（#109094 ×6、#194 ×6、#160 ×5），先确认父对象。
2. **只改一个单位/函数时先克隆**：复制表达式子树与被引用的常量/PV（`#108478` 在 3 个 AC 里共用；`#113982` 在 3 个函数里共用），再把父槽（`TFunctionDeclaration.Code`、`TActionCall.NamedParams["parRadius"]`、3Param 的 Param0/1/2、2Param 的 Param0/1）重新指到克隆体。
3. **换/新建运算符**：从同短名的已有节点克隆（例如乘法用 #108478，比较用 #113937），**4 属性一起设**：
   - `_ShortDatabaseName` 精确取 §2.1 的 10 个字符串之一；
   - `Intrinsic` 使用 §2.1 表里与其配对的 TRAN 引用（这是原版唯一存在的 10 对）；
   - `Param0` / `Param1` 指向兼容的 Evaluable（常量、TAlias、TGetFromContext_*、TPinnableValue、子 2Param/1Param/3Param）。
   - 顺序：先准备两个操作数 → 再建节点并设 4 属性 → 最后改父槽引用。
4. **接线**（把新表达式送进系统）：
   - XP：`TModernWarfarePlayerXPCalculatorDescriptor #50` 的 `*Evaluable` → `TFunctionCall`（`Function` → `TFunctionDeclaration`，`EffectiveParams` 是实参）；
   - 战略：`TStrategicMapAutoResolveCalculatorDescriptor #113` 的 7 个 `*Evaluable` → `TFunctionCall`；
   - UI：`TModernWarfareUnitDescriptorResource #113877` 的 `*Evaluable` 字段（5 个是 TFunctionCall，9 个直接是 3Param）；
   - 特效：`TActionCall.NamedParams["parRadius"]`（T-34 链是 #102856）。
5. 当前没有专用表达式编辑 UX；要用 NDF 表编辑器/对象图导入后操作。任何改法都要保留 `_ShortDatabaseName`/`Intrinsic` 的 10 对固定配对。

---

## 7. 坑（pitfalls）

1. **`Intrinsic` 是枚举内码，不是 TRAN 名**：旧稿的“`*`→ifte、`<`→IntrinsicOperatorDiv… 10 对全错位”是把数值当 `n.trans` 下标造成的误读（31、36 等是另一套标签）。数值到语义：30 ifte, 31 Mul, 32 Greater, 33 Add, 34 Sub, 35 Div, 36 Lesser, 37 round, 38 Equal, 266 And, 267 GreaterEqual, 268 Or（推断）；与 `_ShortDatabaseName` 语义一致。两字段按 key_fields 配对整抄，不要单改其一，也不要按 n.trans 字面名改写。
2. **共享**：29/177 多父。#108478 被 3 个 TActionCall 用；#113982 被 3 个函数用；#114070 有 6 个父；#109094、#160、#194 等常量也是共享的。直接改会外溢到别的函数/单位/测试单位。
3. **schema 释义误导**：`_ShortDatabaseName` 的通用释义是“内部短名（Descriptor_ 前缀）”，本类实际是 `BinopCall_"<"`；`Intrinsic` 的“固有值”也没有语义。
4. **空常量不是坏引用**：#160（int）/ #194（float）都是 0 个属性，显示为 `<none>`，位置相当于 0。删掉或换成显式 0 可能改语义（待测）。
5. **WideString 不带引号**：`Value` 是 `ATGM` 等裸字符串；别按 UI 里的 `'ATGM'` 带引号写。
6. **混合类型**：unsigned × float、int 比较、float 除法原版都有；没有类型标签，别假设整数除法/隐式转换。
7. **不是模块**：`/unit` 的模块表没有它；`project.json` 0 个本类对象；`assemble_model.py` 无表达式 op。
8. **别造环**：当前 2Param→2Param 图无环；自指（Param0 = 自身）大概率无限递归（推测，未测）。
9. **T-34 唯一可达的是 #108478**，被 3 个 AC 共享，改它会影响 Dana / ANZ_Pioniers / Fire_FireTest1 的同一段烟雾（以及共用 #109094 的 6 处）；要在 T-34 单独改，克隆整条链。
10. **别把 3Param `BinopCall_"[]"` 当数组下标**：3 个参数在数据里是 IF(cond){then}ELSE{else}（#79、#139、#147、#113927 都是）；1Param `[]` 很可能是 `round`（#196 = round(partialEvaluation)；枚举内码 37=round，未实测，来自 3Param 深档交叉核对）。只有 2Param 是二元中缀。
11. **字符串转义**：短名含双引号（`BinopCall_"<"` 共 15 字符）；写 NDF/JSON 时按格式转义。

---

## 8. 证据与来源

**数据计数（全部由 `data/ndf/everything.ndfbin` 只读解析复核）**

- `schema_reference.json`：objects 177；4 属性 used 177 / total 177 / fill 1.0；本次解析 177 个对象均有且仅有这 4 个属性。
- 运算符分布：`<` 68、`*` 20、`&` 19、`==` 18、`>=` 18、`/` 10、`>` 8、`+` 8、`-` 6、`|` 2（合计 177）。
- Intrinsic 数值（10 种）：见 §2.1 表；高可信推断为 EvaluableIntrinsics 枚举内码，不是 TRAN 下标（数值到语义：30 ifte, 31 Mul, 32 Greater, 33 Add, 34 Sub, 35 Div, 36 Lesser, 37 round, 38 Equal, 266 And, 267 GreaterEqual, 268 Or（推断））。
- 3Param 深档交叉证据（lead_errata_2026_12_21）：`TIntrinsicCall_3Param` 124 个全部 `_ShortDatabaseName=BinopCall_"[]"`、raw Intrinsic=30；21 个宿主字段（12 个 TFunctionDeclaration 根字段 + #113877 的 9 个直接字段）的公式全部还原为 `IF(cond){then}ELSE{else}`。RTTI `re_rtti.txt:14465 TTernaryIntrinsic`、`:14477 TIfThenElse`；1Param #196 的 raw 37 按内码=round（被 #183/#197/#185 使用）。这支持 2Param 的 31–38/266–268 是枚举内码。
- 入边 219（3Param.Param0 123 / 2Param.Param0 47 / 2Param.Param1 24 / TActionCall.NamedParams 9 / TFunctionDeclaration.Code 7 / 3Param.Param2 7 / 3Param.Param1 2）；出边 354 → 196 个不同目标。
- 177/177 有入边；0 个 top-level；29 个多父；跨函数共享 9 个（#113982 3 函数）；#114070 6 父。
- 17 个 TFunctionDeclaration / 17 个 TFunctionCall；3 个宿主描述符 #50、#113、#113877。
- T-34 可达 295 对象，仅 #108478 是本类；路径见 §5。
- 旧浅层文档交叉一致：`docs/modules/03-visual.md` 的 `TActionCall.NamedParams → TIntrinsicCall_2Param 9`、`TPinnableValue ← TIntrinsicCall_2Param.Param0 6`、`TConstantFloat ← TIntrinsicCall_2Param 78` = Param0 7 + Param1 71。
- `data/editor/project.json`：0 个 TIntrinsicCall_2Param；`core/assemble_model.py` 无表达式 op。

**RTTI / 文档 / 社区**

- `archive/shelved/reverse_engineering/re_rtti.txt:14110-14113`：`TIntrinsicCall_1Param/2Param/3Param/NParam@Evaluable@Eugen`；`14111` 即本类；同段有 `TAlias`、`TFunctionDeclaration`、`TFunctionCall`；`2522-2524`：`TUnaryIntrinsic`、`TIntrinsic`、`TBinaryIntrinsic`。
- 3Param 深档引用的 RTTI：`re_rtti.txt:14465` `TTernaryIntrinsic@Evaluable@Eugen`、`:14477` `TIfThenElse@Evaluable@Eugen`（支持 3Param=三目、30=ifte 的枚举内码解释）。
- `docs/UNIT_SCHEMA.md:319`：`TIntrinsicCall_2Param | 177 | 4 | _ShortDatabaseName, Intrinsic, Param0, Param1`。
- `docs/NDF_DATA_GRAMMAR.md` §1/§3：TRAN 是 16,219 条标识符表（只有 263 条被引用），`TransTableReference` 是 TRAN 下标——但对本类的 `Intrinsic`，按 3Param 深档交叉核对更像是 EvaluableIntrinsics 枚举内码（不是字面 TRAN 下标；见 errata）。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd:1068-1072`：文本形态 `TIntrinsicCall_NParam ( Params ... Intrinsic : $/System/EvaluableIntrinsics/ToVector )`，证明命名空间是 EvaluableIntrinsics。
- `docs/modules/03-visual.md:210,240-241,254`：旧浅层引用计数，与本次一致。
- `docs/modules/deep/TPinnableValue.md`、`TConstantFloat.md`、`TActionCall.md`：引用计数 6 / 78 / 9 与本次一致。
- `docs/modules/deep/TIntrinsicCall_3Param.json` / `TIntrinsicCall_3Param.md` §1.2：EvaluableIntrinsics 枚举内码模型与 21 宿主公式（`lead_errata_2026_12_21` 的依据）。
- `docs/SCRIPTING.md`、`docs/SCRIPT_DSL.md`：查过，只讲 Python XYZ 场景脚本，不含 NDF Evaluable 表达式节点。
- 社区资料查过：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`（无 Intrinsic/BinopCall/EvaluableIntrinsics）；`archive/research/rd_mod-src/development/docs/*.md` 全量 grep 无 TIntrinsicCall_2Param 说明；web_search `IntrinsicOperatorDiv` / `EvaluableIntrinsics` / `BinopCall` 无相关公开结果。
- `archive/shelved/bigmek_data/schema/component_audit.json` 只有计数 177/sample，没有更深解释。

---

## 9. 待测实验（全部 `not_run`）

| id | 规格 | 期望 |
|---|---|---|
| `intr2_t01_which_field_drives_eval` | 测试副本：对 #60 的 Code #76 保留操作数，只把 `_ShortDatabaseName` 由 `BinopCall_"*"` 改为 `BinopCall_"+"`、Intrinsic 不动；用同参数调 TFunctionCall #52。反向再做：只把 #76.Intrinsic 的枚举内码从 31(Mul) 改成 32(Greater)（旧稿写作 TRAN 下标 31/32），短名不动。 | 若短名决定运算 → 前者由积变和、反向不变；若 Intrinsic 决定 → 相反。可判定哪个字段是语义。 |
| `intr2_t02_parradius_multiplier` | T-34 DeathExplosionAmmo 烟链：复制 #108478 并让 Param1 指向新克隆的常量 1.6（**不改共享 #109094=0.8**），让 T-34 的 #102856 用新公式；触发烟雾，比较可见半径。 | 半径随 0.8→1.6 增大（若半径可直读/目测）；其它 5 单位不受影响。 |
| `intr2_t03_ifte_3param_semantics` | 用 WinstreakMultiplierEvaluator #62 的 root #79（IF((inWinstreak/10+1)>2) then 2 else ...）：测试副本把 Param1 的 2 克隆成 99、比较阈值也改掉；喂 inWinstreak=0 与 30。 | 确认 3Param `BinopCall_"[]"` 是 cond?then:else 而非数组索引。 |
| `intr2_t04_empty_constant_semantics` | 把 #113927 中 `(parFuelCapacity/parAutonomy) >= <none>` 的空 TConstantInteger #160 换成新建显式 0；对空 TConstantFloat #194 做同法；比较 0 / 1×autonomy 边界结果。 | 若 `<none>` 等价 0.0，两版结果一致；否则揭示缺省行为。 |

---

## 10. 未解问题（open_questions）

1. **旧稿的“TRAN 标签错位”已撤销**：那是把数值当 n.trans 下标。按 3Param 深档（124 个 raw 30 + 21 宿主 IF 公式）与 RTTI（TTernaryIntrinsic/TIfThenElse）交叉核对，数值更像 EvaluableIntrinsics 枚举内码：数值到语义：30 ifte, 31 Mul, 32 Greater, 33 Add, 34 Sub, 35 Div, 36 Lesser, 37 round, 38 Equal, 266 And, 267 GreaterEqual, 268 Or（推断）。该模型尚无导出的枚举表/反编译字段读取证据，仍需测试；n.trans[266–268] 只是 UI 图层名、280–282 被别的类当字体/图层枚举用。
2. 引擎求值到底读 `Intrinsic` 还是 `_ShortDatabaseName`（或只把 `_ShortDatabaseName` 当调试名）？RTTI 只有类名，看不到字段。需要 `intr2_t01`。
3. 空 `TConstantInteger #160` / `TConstantFloat #194`（0 属性）是否求值为 0；若是，公式里的 `<none>` 就是 0（RangeIndex 下界、maxBattalionMoral=0 分支等）。未实测。
4. 3Param `BinopCall_"[]"` = 三目（3Param 深档已按 21 宿主公式 + RTTI TTernaryIntrinsic/TIfThenElse 交叉核对）；1Param `BinopCall_"[]"` 很可能是 `round(partialEvaluation)`（枚举内码 37=round，未实测）——来自 3Param 深档对 #196（raw 37，用于 #183/#197/#185）的交叉核对。
5. unsigned/int/float 的隐式转换与比较规则未从运行验证；现在仅按 AST 重建。
6. TRAN 里叫 `IntrinsicOperatorAnd / GreaterEqual / Or` 的字符串只被图形/UI 字段当枚举名用；但在枚举内码模型下，本类的 266/267/268 正是 And/GreaterEqual/Or（推断）。TRAN 字符串池与 EvaluableIntrinsics 枚举内码如何对应，尚无导出的枚举表。
7. 除已找到的 3 个宿主族外是否还有隐藏引用：在 everything.ndfbin 全库中 177 个都有入边、无 top-level，静态图内无遗漏；其它 .ndfbin 不在本库，不排除。

---

## 附录 A — 177 个实例（按运算符，全部 ID）

- **`<` (68)**：#183, #192, #197, #113937, #113938, #113955, #113956, #113962, #113963, #113969, #113970, #113976, #113977, #113986, #114004, #114011, #114020, #114025, #114036, #114053, #114058, #114063, #114065, #114066, #114069, #114071, #114072, #114083, #114084, #114099, #114101, #114107, #114111, #114113, #114119, #114121, #114122, #114130, #114131, #114134, #114136, #114137, #114144, #114146, #114148, #114149, #114155, #114158, #114160, #114161, #114170, #114173, #114179, #114181, #114183, #114184, #114194, #114195, #114200, #114202, #114204, #114205, #114212, #114215, #114217, #114219, #114223, #114230
- **`*` (20)**：#76, #85, #93, #97, #98, #108, #148, #152, #156, #175, #176, #177, #108478, #112727, #112729, #112733, #113280, #113292, #113984, #114034
- **`&` (19)**：#113900, #113914, #113919, #113923, #113928, #113943, #113993, #114022, #114028, #114037, #114044, #114075, #114087, #114115, #114125, #114139, #114164, #114175, #114187
- **`==` (18)**：#199, #201, #203, #113916, #113921, #113966, #113979, #113982, #114015, #114030, #114039, #114060, #114089, #114104, #114141, #114166, #114189, #114209
- **`>=` (18)**：#113905, #113908, #113936, #113948, #113954, #113961, #113968, #113975, #113992, #113997, #114007, #114048, #114055, #114064, #114070, #114082, #114093, #114096
- **`/` (10)**：#101, #103, #106, #200, #202, #204, #113951, #113983, #114000, #114106
- **`>` (8)**：#91, #94, #179, #113959, #113991, #114042, #114043, #114094
- **`+` (8)**：#96, #99, #105, #110, #167, #182, #195, #205
- **`-` (6)**：#100, #104, #111, #186, #188, #190
- **`|` (2)**：#113988, #114077

低 ID 簇（41 个）：#76, #85, #91, #93, #94, #96, #97, #98, #99, #100, #101, #103, #104, #105, #106, #108, #110, #111, #148, #152, #156, #167, #175, #176, #177, #179, #182, #183, #186, #188, #190, #192, #195, #197, #199, #200, #201, #202, #203, #204, #205。

---

## 附录 B — 17 个 TFunctionDeclaration 的公式还原

读法：`IF(cond){then}ELSE{else}` 是 `TIntrinsicCall_3Param`（`BinopCall_"[]"`）；`round(x)` 是 `TIntrinsicCall_1Param`（`[]`；很可能是 round，枚举内码 37=round，未实测，来自 3Param 深档交叉核对）；`ctx.*` 是 `TGetFromContext_*`；`<none>` 是 0 属性的空 `TConstantInteger #160` / `TConstantFloat #194`（推测 = 0）；`'ATGM'` 里的单引号是 repr 显示，实际 `TConstantWideString.Value` 是 `ATGM`。

```text
GameDurationXPEvaluator(#57)          = IF((((1 - ((35.0 - inGameDuration) / 35.0)) * 100) > 100)){100}ELSE{((1 - ((35.0 - inGameDuration) / 35.0)) * 100)}
VictoryLevelXPEvaluator(#60)          = (inGameDurationXP * inVictoryLevelMultiplier)
WinstreakMultiplierEvaluator(#62)     = IF((((inWinstreak / 10.0) + 1) > 2)){2}ELSE{((inWinstreak / 10.0) + 1)}
BonusEvaluator(#67)                   = IF(inTheMoreTheBest){(((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * inPercent)}ELSE{(((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * (100 - inPercent))}
TotalXPEvaluator(#73)                 = ((((inVictoryLevelXP + inKillsBonusXP) + inCommandPointsBonusXP) + inCasualtiesBonusXP) * inTotalXpMultiplier)
MoralEvaluator(#124)                  = (((firstBattalionMoral - secondBattalionMoral) * IF((maxBattalionMoral == <none>)){<none>}ELSE{(1.0 / maxBattalionMoral)}) * 1)
CohesionEvaluator(#128)               = (((firstBattalionCohesion - secondBattalionCohesion) * IF((maxBattalionCohesion == <none>)){<none>}ELSE{(1.0 / maxBattalionCohesion)}) * 1)
DeckValueEvaluator(#132)              = (((firstBattalionDeckValue - secondBattalionDeckValue) * IF((maxBattalionDeckValue == <none>)){<none>}ELSE{(1.0 / maxBattalionDeckValue)}) * 3)
TypeValueEvaluator(#136)              = <none>                      （Code = 空 TConstantInteger #160）
SupportBonusEvaluator(#139)           = IF((firstBattalionSupportPawnNumber > secondBattalionSupportPawnNumber)){1.0}ELSE{IF((firstBattalionSupportPawnNumber < secondBattalionSupportPawnNumber)){-1.0}ELSE{<none>}}
PartialResultEvaluator(#145)          = ((((moralEvaluation + cohesionEvaluation) + deckValueEvaluation) + typeValueEvaluation) + supportBonusEvaluation)
TotalEvaluator(#147)                  = IF((5 < round(partialEvaluation))){5}ELSE{IF((round(partialEvaluation) < -5)){-5}ELSE{round(partialEvaluation)}}
SpeedEvaluator(#113913)               = ((parSpeed / 26.0) / parSpeedFakeFactor)
AccuracyEvaluator(#113899)            = IF((parAmmoType == 'Artillery')){(parRange / (parDispersionAngle * 100000))}ELSE{(parHitProbability * 20)}
FuelCapacityIndexColorEvaluator(#113927) = IF((((parFuelCapacity / parAutonomy) >= <none>) & ((parFuelCapacity / parAutonomy) < 1))){4}ELSE{IF(((parFuelCapacity / parAutonomy) < 2)){3}ELSE{IF(((parFuelCapacity / parAutonomy) < 3)){2}ELSE{IF(((parFuelCapacity / parAutonomy) < 4)){1}ELSE{<none>}}}}
```

（上面 15 行；另 2 个 3Param 根函数是 RangeIndexColorEvaluator #113894 与 AmmoCapacityIndexColorEvaluator #113904，公式太长，展开为下面两张分档表。）

**RangeIndexColorEvaluator #113894（40 个 2Param，5 档分色）** 的分档边界（`parRange`，左闭右开）：

| parAmmoType | 0 档（返回 `<none>`/0） | →1 | →2 | →3 | →4 |
|---|---:|---:|---:|---:|---:|
| ATGM | < 6500 | 6500–7000 | 7000–7500 | 7500–8000 | ≥ 8000 |
| SAM | < 7000 | 7000–8000 | 8000–9000 | 9000–10000 | ≥ 10000 |
| Canon 或 Autocannon | < 4000 | 4000–4500 | 4500–5000 | 5000–5500 | ≥ 5500 |
| Artillery | < 30000 | 30000–80000 | 80000–100000 | 100000–120000 | ≥ 120000 |
| Grenade | < 500 | 500–700 | 700–900 | 900–1200 | ≥ 1200 |
| Bullet | < 1000 | 1000–2000 | 2000–3000 | 3000–5000 | ≥ 5000 |
| LAW | < 1000 | 1000–1500 | 1500–2000 | 2000–2500 | ≥ 2500 |
| Rocket | < 1000 | 1000–2000 | 2000–3000 | 3000–4000 | ≥ 4000 |
| 其它 | `<none>` | | | | |

**AmmoCapacityIndexColorEvaluator #113904（30 个 2Param，5 档分色）** 的分档边界（`parCapacity`）：

| parAmmoType | 0 档 | →1 | →2 | →3 | →4 |
|---|---:|---:|---:|---:|---:|
| ATGM 或 SAM | < 2 | 2–4 | 4–6 | 6–8 | ≥ 8 |
| Canon | < 10 | 10–20 | 20–30 | 30–40 | ≥ 40 |
| Autocannon | < 500 | 500–1000 | 1000–2000 | 2000–3000 | ≥ 3000 |
| Artillery | < 10 | 10–20 | 20–30 | 30–40 | ≥ 40 |
| Grenade | < 3 | 3–4 | 4–5 | 5–6 | ≥ 6 |
| Bullet | < 500 | 500–1000 | 1000–1500 | 1500–2000 | ≥ 2000 |
| LAW | < 3 | 3–4 | 4–5 | 5–6 | ≥ 6 |
| Rocket | < 3 | 3–4 | 4–5 | 5–6 | ≥ 6 |
| 其它 | `<none>` | | | | |

（原版两个大树用 3Param `[]` 把 `>= <none> & < 阈值` 写成嵌套条件；0 档返回空常量。）

---

## 附录 C — 自检/复现

只读统计脚本（`%TEMP%`，未写库）：

```python
import sys, collections
sys.path.insert(0, r"core")
import ndf_explore as E
m = E.Model(); n = m.n
C = n.classes.index("TIntrinsicCall_2Param")
objs = [o for o in n.objects if o.class_id == C]
assert len(objs) == 177
for o in objs:                      # 4 个声明属性全填
    names = sorted(m.pname[pid] for pid, _ in o.props)
    assert names == ["Intrinsic", "Param0", "Param1", "_ShortDatabaseName"]
print(collections.Counter(
    n.strings[next(v for p, v in o.props if m.pname[p] == "_ShortDatabaseName").value].split('"')[1]
    for o in objs))
# => <68, *20, &19, ==18, >=18, /10, >8, +8, -6, |2
```

`tests` 全部为 `not_run`（见 §9）；未启动游戏、未改 NDF。
