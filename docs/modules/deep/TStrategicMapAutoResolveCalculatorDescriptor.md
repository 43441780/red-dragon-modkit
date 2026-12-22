# TStrategicMapAutoResolveCalculatorDescriptor · 战略地图自动解析计算器描述符（战略地图自动结算评分）

> 状态：`needs_test`（静态数据 + schema + RTTI/EXE 字符串研究完成，未进游戏） · 置信度：**确定（结构 / 实例 / 引用图 / 公式）**；引擎何时调用、结果如何消费、round 取整为**高可信推断、未实测** · 作者：`deep-autoresolvec` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,258 TOPO，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + RTTI + `WarGame3.exe` 字符串 + 兄弟深档。
> **没有启动游戏；下文 tests 全部是待执行规格（not_run）。**
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`。
> 口径：`0x09+0xAAAAAAAA` 是 **IMPR import 引用**，不是 TRAN 下标；`Intrinsic` / `Variability` 也是 import slot（`DEEP_ERRATA.md` E-001 / E-004）。本档按 IMPR ReferenceTree 解析，不再引用 `n.trans[raw]` 的假名。

---

## 0. 一句话

战略地图自动结算（Army General auto-resolve）的**评分公式单例**：全库只有 **1 个实例 #113**（top-level、0 入边），7 个 `*Evaluable` 字段全是指向 `TFunctionCall` 的 ObjectReference；闭包 **94 个对象**。它把两营的 morale / cohesion / deckValue / typeValue / 支援 pawn 数按 5 项公式合成 partial，再 **`clamp(round(p), −5, 5)`**。当前权重：**morale ×1、cohesion ×1、deckValue ×3、typeValue 恒 0（Code 是空常量 #160）、supportBonus ±1**。不是单位模块、`/unit` 不可达（仅经 3 个共享常量与 T-34 闭包相交）。

- **1 个实例**（与 `schema_reference.json` 一致），**7 个声明属性 7/7 填满**（fill 1.0）；class_id **26**，属性 prop_id **151–157**，全部 `ObjectReference` → `TFunctionCall`。
- **0 条入边**；`#113` 在 TOPO 顶层（30,258 TOPO 之一），是闭包内唯一 top-level；**出边 7 条** → 7 个不同 TFunctionCall（#114–#120）。
- **闭包 94 对象 / 129 条边**；`TIntrinsicCall_1Param` 全库唯一实例 #196（round）在这里；`#113` 也是唯一能到达 #196 的 TOP 根。
- 7 个函数：MoralEvaluator / CohesionEvaluator / DeckValueEvaluator / TypeValueEvaluator / SupportBonusEvaluator / PartialResultEvaluator / TotalEvaluator（20 个槽、20 个不同 TAlias，9 int / 9 float / 2 unsigned）。
- T-34-85M #19914 闭包 295 对象里 **0 个本类**；`data/editor/project.json` 无本类/无表达式树类；`core/assemble_model.py` 无表达式 op。**`/unit` 看不到、也改不到**。

---

## 1. 它做什么

### 1.1 角色与运行期线索

`TStrategicMapAutoResolveCalculatorDescriptor` 是 **Eugen::IA** 命名空间下的战略地图数据描述符；RTTI 同时给出一个 `Eugen::Meta::TSingleton<...>` 条目：

- `archive/shelved/reverse_engineering/re_rtti.txt` **L9046** `.?AVTStrategicMapAutoResolveCalculatorDescriptor@IA@Eugen@@`
- **L9047** `.?AV?$TSingleton@VTStrategicMapAutoResolveCalculatorDescriptor@IA@Eugen@@$0A@@Meta@Eugen@@`

→ 它是**单例元数据、由引擎按单例定位**，不是靠对象引用被谁挂上来的（全库对 #113 的 ObjectReference 入边是 0，见 §2.3）。

EXE 字符串（`data/orig/WarGame3.exe.orig`，SHA-256 `FE70E785…CDE`）里**类名、7 个字段名、20 个上下文键全部出现**（偏移见 §7.3），说明这些名字是引擎使用的名字而不是留给编辑器的注释。在它们附近（22832732–22833010）还能看到 `AutoResolveBattleResolutionTable`、`AutoResolveBattleKillRatio`、`AutoResolveBattleKillRatioForUC`、`AutoResolveBattleWinnerKilledUnitRatio`、`AutoResolveBattleFightingTypeValueTable` 等字串——**只是自动结算语境的旁证**：375 类的 schema 中 0 个字段叫这些名字，也没有找到它们到 #113 的 NDF 引用。**推断**：引擎在 Army General 的 auto-resolve 时读取这个单例的 7 条 `*Evaluable`，把总分（−5..5，整数）用于结算；具体调用时机、总分如何进入胜负/伤亡公式、是否在某种界面显示，均**未实测**。

### 1.2 七条公式（AST 只读重算）

> 把 `TIntrinsicCall_2Param/3Param` 的 `Intrinsic` 按 IMPR 路径翻译（30=ifte、31=Mul、32=Greater、33=Add、34=Sub、35=Div、36=Lesser、37=round、38=Equal），`TConstantInteger/Float` 取 `Value`（空对象按使用位置推断为 0 / 0.0）。

| 字段 | TFunctionCall → TFunctionDeclaration → Code | 公式（p = partialEvaluation） |
|---|---|---|
| `MoralEvaluable` | #114 → #124 **MoralEvaluator** → #148（2Param） | `((firstBattalionMoral − secondBattalionMoral) × (maxBattalionMoral == 0 ? 0 : 1.0/maxBattalionMoral)) × 1` |
| `CohesionEvaluable` | #115 → #128 **CohesionEvaluator** → #152（2Param） | 同上，换成 First/Second/MaxBattalionCohesion；末尾 **× 1** |
| `DeckValueEvaluable` | #116 → #132 **DeckValueEvaluator** → #156（2Param） | 同上，换成 First/Second/MaxBattalionDeckValue；末尾 **× 3** |
| `TypeValueEvaluable` | #117 → #136 **TypeValueEvaluator** → #160 **空 TConstantInteger** | **0**（3 个 float 形参 #161–#163 是死参数，Code 不读别名） |
| `SupportBonusEvaluable` | #118 → #139 **SupportBonusEvaluator** → #164（3Param ifte） | `firstSupportPawn > secondSupportPawn ? 1.0 : (first < second ? −1.0 : 0.0)` |
| `PartialResultEvaluable` | #119 → #145 **PartialResultEvaluator** → #167（2Param `+` 链） | `moralEvaluation + cohesionEvaluation + deckValueEvaluation + typeValueEvaluation + supportBonusEvaluation` |
| `TotalEvaluable` | #120 → #147 **TotalEvaluator** → #173（3Param ifte） | `IF(5 < round(p)){5} ELSE IF(round(p) < −5){−5} ELSE {round(p)}` = `clamp(round(p), −5, 5)` |

**TotalEvaluator 的节点图**（最值得会的一条链）：

```text
#113 TStrategicMapAutoResolveCalculatorDescriptor
  └─ TotalEvaluable → #120 TFunctionCall
       ├─ Function → #147 TFunctionDeclaration "TotalEvaluator"  (Params[0] → #174)
       └─ EffectiveParams[0] → #146 TGetFromContext_Float Name="PartialEvaluation"
                                      │  (Value 的上下文键，按名注入)
#147.Code → #173 TIntrinsicCall_3Param  (ifte; Intrinsic raw 30 → IMPR $/System/EvaluableIntrinsics/ifte)
  ├─ Param0 → #183 TIntrinsicCall_2Param (<) ── Param0 → #184 TConstantInteger 5
  │                                              └ Param1 → #196 TIntrinsicCall_1Param round
  ├─ Param1 → #184 TConstantInteger 5
  └─ Param2 → #185 TIntrinsicCall_3Param (ifte)
        ├─ Param0 → #197 TIntrinsicCall_2Param (<) ── Param0 → #196 (round)
        │                                              └ Param1 → #198 TConstantInteger −5
        ├─ Param1 → #198 TConstantInteger −5
        └─ Param2 → #196 TIntrinsicCall_1Param round
#196.Intrinsic raw 37 → IMPR $/System/EvaluableIntrinsics/round ; #196.Param → #174 TAlias partialEvaluation:float
```

- `round` 节点 #196 在 `TotalEvaluator` 里被引用 **3 次**：#183.Param1、#197.Param0、#185.Param2。
- `#184=5` 在公式里被引用 **2 次**：比较阈值 #183.Param0 + THEN 分支返回值 #173.Param1；`#198=−5` 同样 2 次：#197.Param1 + #185.Param1。
- 输入上下文键共 **20 个**（见 §3 的表）：9 个 int（3 组 × First/Second/Max）、9 个 float（typeValue 3 个 + 5 个 *Evaluation + PartialEvaluation）、2 个 unsigned（SupportPawnNumber ×2）。

### 1.3 数值推演（示例，未实测）

假定 round = 四舍五入到最近整数：

| 输入 | 值 | 评分项 |
|---|---:|---:|
| First/Second/MaxBattalionMoral | 60 / 40 / 100 | `(60−40) × (1/100) × 1 = 0.20` |
| First/Second/MaxBattalionCohesion | 45 / 55 / 100 | `(−10) × (1/100) × 1 = −0.10` |
| First/Second/MaxBattalionDeckValue | 80 / 40 / 100 | `40 × (1/100) × 3 = 1.20` |
| TypeValue（死参数） | — | 0 |
| First/SecondBattalionSupportPawnNumber | 3 / 1 | `+1.00` |
| **partial** | | **2.30** → round **2** → Total **2**（在 [−5,5] 内） |

边界：partial=4.6 → round 5 → `5<5` 假 → 返回 5；5.6 → 6 → `5<6` 真 → 5；−4.6 → −5 → `−5<−5` 假 → 返回 −5；−5.6 → −6 → `−6<−5` 真 → −5。即公式在 **闭区间 [−5, 5]** 做饱和。

---

## 2. 全库数据画像（只读重算）

### 2.1 唯一实例与声明属性

`data/reports/schema_reference.json` L2189–2289：`objects: 1`；7 个 props **used=1 / total=1 / fill=1.0**，samples 全 `["-> TFunctionCall"]`。

```text
#113 TStrategicMapAutoResolveCalculatorDescriptor   class_id=26, top=True (TOPO), 7 props
├─ 151 MoralEvaluable           : ObjectReference → #114 TFunctionCall
├─ 152 CohesionEvaluable        : ObjectReference → #115 TFunctionCall
├─ 153 DeckValueEvaluable       : ObjectReference → #116 TFunctionCall
├─ 154 TypeValueEvaluable       : ObjectReference → #117 TFunctionCall
├─ 155 SupportBonusEvaluable    : ObjectReference → #118 TFunctionCall
├─ 156 PartialResultEvaluable   : ObjectReference → #119 TFunctionCall
└─ 157 TotalEvaluable           : ObjectReference → #120 TFunctionCall
```

- 没有 `ClassNameForDebug`、没有缺属性、没有 Unset；7 条 OREF 的第二 u32 均为 16（同类型标签）。
- **全库 TStrategicMapAutoResolveCalculatorDescriptor 只有 1 个对象**：#113。它不在任何 Modules 表中，也不被任何其它对象引用（0 入边）。

### 2.2 闭包 94 对象 / 129 条边

`#113` 的 BFS 闭包 = **94** 个对象、**129** 条引用边（把 List / MapList / Map 递归展开）。类构成：

| 类 | 数量 | 对象 id |
|---|---:|---|
| TIntrinsicCall_2Param | 23 | 148, 152, 156, 167, 175, 176, 177, 179, 182, 183, 186, 188, 190, 192, 195, 197, 199, 200, 201, 202, 203, 204, 205 |
| TAlias | 20 | 149–151, 153–155, 157–159, 161–163, 165–166, 168–172, 174 |
| TGetFromContext_I32 | 9 | 121–123, 125–127, 129–131 |
| TGetFromContext_Float | 9 | 133–135, 140–144, 146 |
| TFunctionCall | 7 | 114–120 |
| TFunctionDeclaration | 7 | 124, 128, 132, 136, 139, 145, 147 |
| TIntrinsicCall_3Param | 7 | 164, 173, 181, 185, 187, 189, 191 |
| TConstantInteger | 5 | 102, 160, 178, 184, 198 |
| TConstantFloat | 3 | 180, 193, 194 |
| TGetFromContext_U32 | 2 | 137, 138 |
| TStrategicMapAutoResolveCalculatorDescriptor | 1 | **113** |
| TIntrinsicCall_1Param | 1 | **196** |
| **合计** | **94** | |

各 call 的根闭包（含自身，节点互相重叠）：**114=17、115=17、116=17、117=9、118=13、119=16、120=11**。

### 2.3 引用 / 入边 / top-level

- **入边 0**：对全库 126,019 个对象的 ObjectReference（含 List / MapList / Map 递归；全库 385,391 条引用边）枚举，没有一条目标 = #113。
- **top-level**：`top=True`，∈ TOPO（30,258 个对象）。闭包内只有 #113 是 TOP。
- 反推：30,258 个 TOP 根中能到达 #196 的只有 #113（1 个）；能到达 #196 的对象祖先总集 8 个、到 #113 只剩 1 个。
- 引擎找到它靠的是 **TSingleton 元数据**（RTTI）；静态对象图上没有“从别处走过来的边”。
- 只有 7 个 call 指向的声明/函数体在本闭包内是独占的：**#114–#120 各自只有父 #113**；除共享常量外闭包内每个节点都只有一个父（TAlias 的 2–3 父来自本函数 Params + Code 内部复用，属正常）。

### 2.4 共享（全库入边统计）

以下都是**全局热常量**，不是本类私有；原地改会波及全库其它公式 / 动作 / 单位字段：

| id | 类 | 值 | 闭包内入边（父） | 全库边 / 不同父 | 可达它的 TOP 根数 |
|---:|---|---|---|---:|---:|
| 102 | TConstantInteger | 1 | 2（#148, #152） | 36 / 34 | 7,715 |
| 160 | TConstantInteger | 空对象→0（推断） | 7（#136, #187, #189, #191, #199, #201, #203） | 38 / 36 | 7,242 |
| 178 | TConstantInteger | 3 | 1（#156） | 39 / 39 | 882 |
| 180 | TConstantFloat | 1.0 | 4（#164, #200, #202, #204） | 20 / 20 | 6,012 |
| 184 | TConstantInteger | 5 | 2（#173, #183） | 15 / 15 | 731 |
| 194 | TConstantFloat | 空对象→0.0（推断） | 1（#181） | 19 / 19 | 22 |
| 193 | TConstantFloat | −1.0 | 1（#181） | 1 / 1 | 1（#113） |
| 198 | TConstantInteger | −5 | 2（#185, #197） | 2 / 2 | 1（#113） |
| 196 | TIntrinsicCall_1Param | round | 3（#183, #185, #197） | 3 / 3 | 1（#113） |

- #102 被 #148.Param1 与 #152.Param1 同时用作 ×1，**也是 XP 计算器 #50 等 7,715 个 TOP 根的共享常量**。
- #160 是 TConstantInteger 里入边最多的空对象（38 条边 / 36 父）；本闭包 7 条入边里，1 条是 TypeValueEvaluator 的 Code，其余 6 条是三处 `max == 0` 守卫里的 0 与 three `IF(max==0){0}` 的 then 返回。
- #194 是 TConstantFloat 的空对象（19 父），本闭包只做 SupportBonus 平局的 0.0。
- #193 的 −1.0 与 #198 的 −5 只被本闭包使用；#196 同理（整个全库唯一 1Param）。

### 2.5 T-34 与编辑器现状（/unit）

- **T-34-85M #19914**（TUniteAuSolDescriptor）闭包 **295 对象**：0 个本类、0 个 TFunctionCall、0 个 TFunctionDeclaration、0 个 TAlias、0 个 TIntrinsicCall_*、0 个 TGetFromContext_*。与 #113 闭包的交集只有 **3 个共享常量**：#102、#160、#180。
- `data/editor/project.json` = `units` 1 个 + `modules` 206 个。**不含**本类 / TFunctionCall / TFunctionDeclaration / TIntrinsicCall / TAlias / TGetFromContext；但**含**这些共享常量（`tconstantinteger_160`、`tconstantinteger_102`、`tconstantfloat_180` 等），因为它们被 T-34 动作模块的 `TPinnableValue` 引用：
  - #180 (1.0) ← `tpinnablevalue_102820` parShotCount、`102833` parWaitBetweenShot（在 `tactiondescriptorlauncheffetonsousmobile_94119` / `tactioncall_102835` 等下面）；
  - #160 (空) ← `tpinnablevalue_102822` parInitialShotDelay、`102840` parShotCount（在 `94121` / `94674` 等下面）；
  - #102 (1) ← `tpinnablevalue_102825` parTerrain、`94124` parScale（在 `94119` / `94121` / `81186` 等下面）。
  - → **在 /unit 里从 T-34 的某个动作模块点进去，顺手改一个 `TPinnableValue` 的值，就等于改了这个自动结算公式的权重/常量**（因为现在是同一个对象）。这是共享常量最现实的坑。
- `core/assemble_model.py` 的 op 只有 `clone_unit / clone_module / add_ref / add_unit_module / set_prop / remove_unit_module / remove_ref / check`，没有表达式构造/克隆 op；`/unit` 当前完全看不到本类。

### 2.6 版本稳定性

`archive/builds/pre-restore/everything_live.ndfbin`（1,578,005 B）里同样只有 1 个 #113、top=True、7 个 OREF 同为 114..120（无差异）。旧 `archive/shelved/bigmek_data/schema/component_audit.json` 记 `count=1` / `sample_ids=[113]` / 7 props 各 count=1（与今日一致）；`class_schema_all.json` L11260 同记录；`archive/shelved/projects/editor/zh_labels.json` L1755 的标签就是英文类名（没有中文别名）。

---

## 3. 七个声明属性逐条

全部是 `ObjectReference`（0xBBBBBBBB，8 字节 = id + 类型标签 16），目标类都是 **TFunctionCall**，读/写方式相同：不能改名/改类型，只能改**指向哪个 TFunctionCall**（`$ref`）。`key_fields` 的完整机器可读版见同名 JSON。

### 3.1 `MoralEvaluable`（prop 151 → #114）

- **含义**：士气评分。`#114 → #124 MoralEvaluator → Code #148`。
- **公式**：`((firstBattalionMoral − secondBattalionMoral) × IF(maxBattalionMoral == 0){0}ELSE{1.0/maxBattalionMoral}) × 1`。
- **输入**：I32 getter #121 `FirstBattalionMoral`、#122 `SecondBattalionMoral`、#123 `MaxBattalionMoral`；形参别名 #149/#150/#151。
- **typical**：唯一值 #114；`TFunctionCall._ShortDatabaseName = BinopCall_"[]"`；Code #148 是 2Param（`*` 外层 + 内层）。
- **改**：权重在 #148.Param1 → **#102=1（全库 36 边 / 34 父，不能原地改）**，clone 后重接；换输入键改 getter 的 `Name`（clone 后），别改 #149–#151（它们同时被 #124.Params 与 Code 用）。

### 3.2 `CohesionEvaluable`（prop 152 → #115）

- **含义**：凝聚力评分。`#115 → #128 CohesionEvaluator → Code #152`。
- **公式**：与 Moral 同形，换成 `First/Second/MaxBattalionCohesion`（I32 getter #125/#126/#127；别名 #153/#154/#155）；末尾 **×1**。
- **typical**：唯一值 #115；Code #152 2Param。
- **改**：同 Moral：权重 #152.Param1 → #102（同一共享 1）；守卫 #189 → #201/#202。

### 3.3 `DeckValueEvaluable`（prop 153 → #116）

- **含义**：牌组值（DeckValue）评分。`#116 → #132 DeckValueEvaluator → Code #156`。
- **公式**：同形，`First/Second/MaxBattalionDeckValue`（I32 getter #129/#130/#131；别名 #157/#158/#159），但末尾 **×3**（`#156.Param1 → #178 TConstantInteger 3`）。
- **typical**：唯一值 #116；Code #156。三项归一化差里唯一有放大系数的一项（理论上 ±3）。
- **改**：权重 #178=3 是全库 39 边 / 39 父的热常量（882 个 TOP 根可达），**必须 clone**；守卫 #191 → #203/#204。

### 3.4 `TypeValueEvaluable`（prop 154 → #117）

- **含义**：类型价值评分。`#117 → #136 TypeValueEvaluator`。
- **关键事实**：**Code = #160（空 TConstantInteger，0 属性；无 Value → 默认 0）**。3 个 float 形参 #161/#162/#163（`firstBattalionTypeValue` / `secondBattalionTypeValue` / `maxBattalionTypeValue`:float）只在 `Params` 里；Code 里一个 TAlias 都没有 → **死参数**。对应 3 个 float getter #133/#134/#135（`First/Second/MaxBattalionTypeValue`）仍被 #117.EffectiveParams 引用，但**不参与求值** → 该项当前恒 0（推断）。
- **typical**：唯一值 #117；**17 个 TFunctionDeclaration 中唯一 Code 根不是 TIntrinsicCall 的**（TypeValueEvaluator → #160 空 TConstantInteger）。
- **改**：改 #133–#135 的 Name 不改变结果。要启用必须换 #136.Code（可以克隆 Moral 的归一化公式做成 float 参数版；是否可行未验证）。**绝不要改 #160 的 Value**：38 条边 / 36 个不同父（本闭包 7 条）的全局 0 常量。

### 3.5 `SupportBonusEvaluable`（prop 155 → #118）

- **含义**：支援奖励。`#118 → #139 SupportBonusEvaluator → Code #164`（3Param ifte）。
- **公式**：`IF(firstBattalionSupportPawnNumber > secondBattalionSupportPawnNumber){1.0} ELSE IF(first... < second...){−1.0} ELSE {0.0}`。U32 getter #137/#138；别名 #165/#166。
- **typical**：唯一值 #118；+1.0 = #180（20 父共享）、−1.0 = #193（单父）、0.0 = #194（空 TConstantFloat，19 父共享）。只按大小给符号，不按数量比例。
- **改**：改幅度：+1.0 处 #164.Param1 → #180 **必须 clone**；−1.0 #193 是单父可原地改；0.0 #194 是共享 19 父不能动。改比较方向：交换 #179 的 Param0/Param1（#165/#166 是别名）。

### 3.6 `PartialResultEvaluable`（prop 156 → #119）

- **含义**：中间合计。`#119 → #145 PartialResultEvaluator → Code #167`（2Param `+` 的左结合链）。
- **公式**：`((((moralEvaluation + cohesionEvaluation) + deckValueEvaluation) + typeValueEvaluation) + supportBonusEvaluation)`。
- **输入**：5 个 float getter #140–#144 `MoralEvaluation / CohesionEvaluation / DeckValueEvaluation / TypeValueEvaluation / SupportBonusEvaluation`（注意是 **Evaluation**，带 `-uation`）；别名 #168–#172。
- **typical**：唯一值 #119；无权重，纯相加。
- **改**：这里没有可改的权重；要加权改上游 Evaluator 或重写这棵树（先 clone）。别把上下文键拼成 "Evaluator"。

### 3.7 `TotalEvaluable`（prop 157 → #120）

- **含义**：最终限幅。`#120 → #147 TotalEvaluator → Code #173`（3Param ifte）。
- **公式**：`IF(5 < round(partialEvaluation)){5} ELSE IF(round(partialEvaluation) < −5){−5} ELSE {round(partialEvaluation)}` = **clamp(round(p), −5, 5)**；p 来自 #146 `TGetFromContext_Float` Name=`PartialEvaluation`；形参 #174 `partialEvaluation`:float。
- **round 节点**：#196 `TIntrinsicCall_1Param`，`Intrinsic` raw 37 → IMPR `$/System/EvaluableIntrinsics/round`；`Param` → #174 `partialEvaluation`。同一 #196 被 3 个父引用（#183/#185/#197）。
- **typical**：唯一值 #120；结果范围 [−5,5] 的整数（假设 round 返整数）。若 partial 超出就饱和为 5 / −5。
- **改**：限幅边界 **5 = #184**（15 父，13 条在公式外，不能原地改）、**−5 = #198**（2 父：#185.Param1 与 #197.Param1；同一对象既是阈值又是分支返回值，改一处两边都变 → 要分开就 clone）。改 round 要改 #196（3 处）或换节点；round 的取整模式未知。

---

## 4. 典型样本与定位路径

### 4.1 从 #113 走到 round 的最短路径

```text
#113.TotalEvaluable
  → #120 TFunctionCall
    → .Function #147 TFunctionDeclaration "TotalEvaluator"
      → .Code #173 TIntrinsicCall_3Param (ifte)
        → .Param0 #183 TIntrinsicCall_2Param (<) → .Param1 #196 TIntrinsicCall_1Param (round)
        → .Param2 #185 TIntrinsicCall_3Param (ifte) → .Param2 #196 (round)
  #196.Param → #174 TAlias partialEvaluation:float  ← 也是 #147.Params[0]
#120.EffectiveParams[0] → #146 TGetFromContext_Float Name="PartialEvaluation" (Variability IMPR[29] = $/Variability/Fx)
```

### 4.2 四类子结构形状

| 形状 | 函数 | Code 根 | 说明 |
|---|---|---|---|
| 归一化差 × 权重 | Moral / Cohesion / DeckValue | #148 / #152 / #156（2Param `*`） | `(first−second) × IF(max==0){0}ELSE{1.0/max} × weight`；weight 是 #102（1，两次）或 #178（3） |
| 常数 0 | TypeValue | #160（空 TConstantInteger） | 3 个 float 形参死；唯一 Code 是常量的函数 |
| 三目比较 | SupportBonus | #164（3Param ifte） | 两 U32 比较 → 1.0 / −1.0 / 0.0 |
| 求和 / 限幅 | Partial / Total | #167（2Param `+` 链） / #173（3Param ifte） | 5 项相加 / round 后夹到 [−5,5] |

### 4.3 数据样本

- 唯一实例 #113：7 个字段全填、全部指向 TFunctionCall；`_ShortDatabaseName` 只有 TFunctionDeclaration 的名字有意义。
- 7 个 TFunctionCall 的 `_ShortDatabaseName` 都是 `BinopCall_"[]"`（STRG 13）——这不是函数名，别拿它认函数；函数名看 `TFunctionDeclaration._ShortDatabaseName`（`MoralEvaluator` 等）。
- 20 个 getter 只有 `Name` + `Variability` 两个属性（无 `_ShortDatabaseName`）；`Variability` 全为 raw 29 → IMPR `$/Variability/Fx`。
- `#160`（TConstantInteger）与 `#194`（TConstantFloat）是 **0 属性空对象**；按使用位置（IF 守卫的 0、SupportBonus 平局的分支）推断为 0 / 0.0，不是确证的显式值。

---

## 5. 怎么用 / 怎么改

### 5.1 在哪里编辑

- **不在 /unit**：不是模块、不在任何 Modules 表；editor project 没导入本类与表达式树类。
- 只能：① 通用 NDF 表编辑器 / `core/ndf_edit.py` 的 `NdfEditor`（只支持同尺寸标量）；② 结构改动（clone + 改引用）走 `core/deep_clone.py` / `core/ndf_build.py` 类工具 + 写回通道（`core/edat_write.py` 的 replace）。现在没有针对本类的 op / 模板，只能做测试副本级别的操作。
- 写回前备份、写回后重新解析校验（7 条 OREF、闭包 94、class_id / prop_id 不变）；**不要原地改 `data/ndf/everything.ndfbin`**。

### 5.2 读取顺序

1. `#113` 的 7 个字段（或直接 id 114–120）→ TFunctionCall。
2. `TFunctionCall.Function` → TFunctionDeclaration：`_ShortDatabaseName` 是函数名（MoralEvaluator…）；`Params` 是形参 TAlias。
3. `TFunctionCall.EffectiveParams[i]` → `TGetFromContext_*` 实参：`Name` 是上下文键，`Variability` 是 IMPR[29]。
4. `TFunctionDeclaration.Code` → AST：`TIntrinsicCall_*` 用 `Intrinsic` 的 **IMPR 路径**认 op；`TAlias` 按 `_ShortDatabaseName` 对形参；`TConstantInteger/Float` 的 `Value`。
5. 任何一步要看“谁还引用我”：算全库 OREF 入边（注意 List/Map 递归）——共享常量才能看出波及面。

### 5.3 按目的改（最小改动）

| 目标 | 改哪里 | 注意 / 更安全做法 |
|---|---|---|
| 改 Moral 权重（1→x） | clone #102，改新常量的 Value，只把 **#148.Param1** 指过去 | #102 还连 #152 等 36 边；不要原地改。 |
| 改 Cohesion 权重 | clone #102，只重接 **#152.Param1** | 与 Moral 共用 #102。 |
| 改 DeckValue 权重（3→x） | clone **#178**（3，39 父），只重接 **#156.Param1** | #178 全库热常量。 |
| 改 SupportBonus 幅度 | −1.0：#193（单父）；+1.0：clone #180（20 父）；0.0：#194（19 父，不能动） | +1.0 槽 #164.Param1；−1.0 在 #181.Param1。 |
| 改限幅范围 | clone **#184**（5）和 **#198**（−5），接 #183.Param0 / #173.Param1 与 #197.Param1 / #185.Param1 | #184 有 13 个公式外父；#198 阈值与返回值共用，要分开必须 clone。 |
| 改上下文输入 | clone getter 后改 `TGetFromContext_*.Name`（如把 `FirstBattalionMoral` 换别的键） | 有没有别的合法 key 未验证；不要指望改 `_ShortDatabaseName`。 |
| 换整个公式 | 改 `TFunctionCall.Function` 到另一个 TFunctionDeclaration | 必须核对 Params 个数/类型与 EffectiveParams 对得上（原版无错配样本）。 |
| 启用 TypeValue | 换 **#136.Code**（克隆一条归一化差公式，float 参数对得上） | 原版 type 3 个 getter 是死参数；改 Code 前先测 3 个键是否填值。 |
| 只看不改 | 读 §4 的链 / 用只读脚本复算 | 不需要写回。 |

### 5.4 安全流程

1. 只做测试副本；先记原哈希 / 原闭包（94 / 129）。
2. **clone → 改新对象 → 只重接目标槽**（同闭包里常量共享，改旧对象 = 改多处）。
3. 每次只改一个变量（一个槽 / 一个常量）并记录；重新解析验证结构（对象数、OREf 目标、TOPO）。
4. 用 lead 的统一测试通道跑（写回 → 启动 → 观察 → 还原）；不要直接动原版 everything.ndfbin。
5. 失败先回滚、别连续叠加改动。

---

## 6. 坑（务必看）

1. **不是单位模块、不在 /unit**：全库 1 实例、top-level、0 入边；T-34 闭包 0 个本类/表达式类；`data/editor/project.json`、`core/assemble_model.py` 都没有表达式构造。别用 `add_unit_module`。
2. **共享常量是最大坑**：#102（36 边 / 34 父）、#160（38 / 36）、#178（39 / 39）、#180（20 / 20）、#184（15 / 15）、#194（19 / 19）都不是本类私有；原地改会波及全库。先 clone。
3. **#102 / #160 / #180 在 /unit 的 T-34 动作 TPinnableValue 里**（`parScale`/`parTerrain`/`parInitialShotDelay`/`parShotCount`/`parWaitBetweenShot`）——在 /unit 顺手改它们会静默改自动结算的权重 / 常量。
4. **`Intrinsic` / `Variability` 是 IMPR import slot，不是 TRAN 下标**：Variability raw 29 → `$/Variability/Fx`（不是 `System`）；Intrinsic raw 30–38 → `$/System/EvaluableIntrinsics/...`（ifte / Mul / Greater / Add / Sub / Div / Lesser / round / Equal）。`n.trans[30]='EvaluableIntrinsics'`、`n.trans[31]='ifte'` 等是错位假名（E-004）。写回要保留 raw slot。
5. **#198=−5 同时是阈值和分支返回值**（#197.Param1、#185.Param1）；**#184=5 同样两处**（#183.Param0、#173.Param1）且另有 13 个公式外父。原地改 = 阈值与饱和值一起变。
6. **#196 round 在 Total 公式里出现 3 次**；改它三处同变。round 的取整模式、负数/NaN、输出类型未知。
7. **TypeValue 是空 TConstantInteger #160，3 个 float 形参是死参数**：改 #133–#135 不影响结果；想启用必须换 #136.Code；**不要**给 #160 设 Value（38 边 / 36 父）。#136 也是 17 个函数里唯一 Code 根为常量的。
8. **`TFunctionCall._ShortDatabaseName` 全是 `BinopCall_"[]"`**，不是函数名；函数名在 TFunctionDeclaration。EXE 里 MoralEvaluator 等函数名字符串 0 命中（只在 NDF STRG 里），可能只是标签；不要假设它参与引擎查找。
9. **别把 schema 自动释义当铁证**：Cohesion/DeckValue/Moral 只能算字段名直译；PartialResult/SupportBonus 是 auto-partial（unknown_tokens 非空）；TypeValueEvaluator 没有公式证据（恒 0）。证据是字段名 + EXE 字符串 + 实际 AST。
10. **max == 0 → 0 的除零守卫**：三处（#187→#199/#200、#189→#201/#202、#191→#203/#204）；max=0 时返回 0。若 max 为负，1.0/max 为负，公式不防 → 未验证。
11. **乘法常量是 TConstantInteger 1 / 3（不是 float）**：float 表达式乘 int 常量，原版接受，别按“类型不一致”改。
12. **空 TConstant 无 Value 属性**：#160（int）、#194（float）是 0 属性空对象，按使用位置推断为 0 / 0.0，没有显式 runtime 证据。
13. **0 入边 + 单例**：任何“找所有引用者”的搜索都是 0；引擎靠 TSingleton 元数据（推断）。若克隆一份新对象，没有引用链，可能永远不会被调用。
14. **跨字段连锁**：改任何上游因子都会改 Partial/Total；Total 的两个边界 #184/#198 也与其它字段共用（#184）。不要只看单个字段的局部值。
15. **`#174` 是 TotalEvaluator 的形参别名（#147.Params[0] 与 #196.Param 2 父）**；#149–#172 是各函数 Params 与公式里的别名（2–3 父），不是可随便替换的常量。
16. **别混淆**：`TStrategicMapEventPopupDescriptor`、`TStrategicMapZoneManagerDescriptor_MW` 只是 `TStrategicMap*` 前缀的别类；`TModernWarfarePlayerXPCalculatorDescriptor #50`、`TModernWarfareUnitDescriptorResource #113877` 是另两个 Evaluable 宿主（#50 也共享 #102），本类不引用它们。
17. **没有实测**：调用时机、消费方式、UI、改值的实际效果全是推断，见 §8 与 JSON `open_questions`。

---

## 7. 证据 / 复算方法

### 7.1 只读复算要点

```python
# 需要 core/ndf.py；everything.ndfbin = 1,578,004 B
from core import ndf
n = ndf.load("data/ndf/everything.ndfbin")
cid = n.classes.index("TStrategicMapAutoResolveCalculatorDescriptor")   # 26
objs = [o.id for o in n.objects if o.class_id == cid]                  # [113]
o = n.objects[113]
print(o.top, [(p, v.value) for p, v in o.props])                        # True; 151..157 → (114..120,16)
# 闭包 BFS：沿 ObjectReference（含 List / Map / MapList 递归）
# 入边：反向枚举全部 OREF → 0 指向 113
```

AST 的 `Intrinsic` 数字不要按 `n.trans[...]` 认，要按 IMPR 解析：

```python
import struct
off, size = n.section("IMPR")
imp = {}
def walk(o, prefix):
    token, slot, cnt = struct.unpack_from("<III", n.data, off + o)
    path = prefix + [n.trans[token]]
    if slot != 0xFFFFFFFF:
        imp[slot] = "/".join(path)
    for rel in struct.unpack_from("<%dI" % cnt, n.data, off + o + 12):
        walk(o + 12 + rel, path)
walk(0, [])
print(imp[29])  # $/Variability/Fx
print(imp[37])  # $/System/EvaluableIntrinsics/round
```

（IMPR 规则：0x09+0xaaaaaaaa = IMPORT slot（4 字节），`ReferenceTree` 的节点 = token, slot, childCount，子偏移 = offset+12+relative；328 个 slot 全部被用。见 `WRG-Patcher-src` 的 `NativeValueLayout.h` L94–99、`ReferenceTree.h` L88–117。）

### 7.2 数据快照 / 哈希

- `data/ndf/everything.ndfbin`：1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 TOPO / 30,362 STRG / 16,219 TRAN / **328 IMPR slot**。
- `vfs_index.json`：`pc\ndf\patchable\gfx\everything.ndfbin`，容器 `131544\NDF_Win.dat`，1,578,004 B，md5 `0f653347ca8b414c48162e294360810a`。
- `archive/builds/pre-restore/everything_live.ndfbin`：同 1 个 #113、top=True、7 个 OREF 一致。
- `data/orig/WarGame3.exe.orig`：30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。

### 7.3 关键数字一览（答案卡）

| 项 | 值 |
|---|---|
| 实例 / id / class_id | 1 / **113** / 26 |
| 声明属性 / 填满 | 7 / 7（fill 1.0；prop_id 151–157） |
| 直接目标 | TFunctionCall #114–#120（7 条 OREF） |
| 入边 / top-level | **0** / 是（30,258 TOPO 之一） |
| 闭包 / 边 | **94** / 129 |
| 闭包大类 | 2Param 23、TAlias 20、Ctx_I32 9、Ctx_Float 9、FunctionCall 7、FunctionDecl 7、3Param 7、ConstInt 5、ConstFloat 3、Ctx_U32 2、本类 1、1Param 1 |
| 各根闭包 | 114=17、115=17、116=17、117=9、118=13、119=16、120=11 |
| 共享热常量 | #102(1)、#160(空)、#178(3)、#180(1.0)、#184(5)、#194(空)（另有本公式内 #193/#198/#196） |
| 输入键 | 9 I32 + 9 Float + 2 U32 = 20 |
| T-34 闭包 | 295 对象；0 个本类；交集 #102/#160/#180（3 个） |
| 结果 | clamp(round(partial), −5, 5)；partial = moral + cohesion + 3·deck + 0·type + supportBonus |
| EXE 类名 / 字段名 / 上下文键偏移 | 22850080 / 22850128–22850252 / 22848696–22849152 |
| RTTI | re_rtti.txt L9046–9047（TStrategicMapAutoResolveCalculatorDescriptor@IA@Eugen + TSingleton） |

### 7.4 来源 / 交叉一致

- schema: `docs/UNIT_SCHEMA.md` L501（`TStrategicMapAutoResolveCalculatorDescriptor | 1 | 7 | 属性名`）；`data/reports/schema_reference.json` L2189–2289。
- 兄弟深档交叉一致：`TIntrinsicCall_1Param`（batch41，唯一 #196 round、clamp、闭包 94）；`TIntrinsicCall_2Param/3Param`（raw 30–38 枚举模型、ifte）；`TFunctionCall`（7 call / 20 槽）；`TFunctionDeclaration`（7 声明 / 20 槽 / float 9 int 9 unsigned 2）；`TAlias`（20 别名 / 22 表达式边）；`TGetFromContext_Float/I32/U32`（9/9/2 个 getter 与 Name）；`TConstantInteger/TConstantFloat`（共享统计、空对象疑为 0）。
- EXE/RTTI：上述字符串偏移与 re_rtti 行；IMPR 参照 `WRG-Patcher-src`。

---

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

> 全部未执行（本 Agent 不启动游戏）。预期写法是假设，不是结果。

| id | 目的 | 步骤 | 预期 / 判定 |
|---|---|---|---|
| **TSARC-T01** | 基线与调用身份 | Army General 选一场可自动结算的战斗，断点设在 #113 的 7 个 TFunctionCall 求值处（或 #147 → #173）；跑一次自动结算；记录 7 个字段读取顺序、partial、Total；非 auto-resolve 战斗作对照 | 自动结算时单例被调用，Total ∈ [−5,5]；若不触发 → 仅在特定战役/模式，或另有消费路径 |
| **TSARC-T02** | Moral / Cohesion 权重 | clone #102=1 → 2，只把 #148.Param1 指向新常量（Moral 权重 ×2）；再另做一组只改 #152.Param1；读 MoralEvaluation / Partial / Total | Moral 的归一化差翻倍（0.20→0.40），partial 相应变；若不变 → 引擎没读该槽或读缓存。别改原 #102（共享 34 父） |
| **TSARC-T03** | 限幅范围 | 把 #184 / #198 克隆成 50 / −50，并分别重接本公式的 4 个槽（#183.Param0、#173.Param1、#197.Param1、#185.Param1）；造 partial > 5 与 < −5 的局，读 Total | 范围从 [−5,5] 变 [−50,50]，round 不变；若不变 → 夹取在别处或被消费端再夹 |
| **TSARC-T04** | TypeValue 恒 0 → 启用 | 先确认 #136 返回 0（对应 #160 空常量）；再把 #136.Code 指向按 Moral 归一化公式克隆的 float 版 AST（保留 #161–#163 形参、#133–#135 getter）；重跑 | 改前 TypeValueEvaluation=0 且改 3 个 getter 无效；改 Code 后读取 getter 并影响 partial。还 0 → context 没填 type 键，或 Code 形状另有要求 |
| **TSARC-T05** | SupportBonus ±1 | 两场只差支援 pawn 数（相等 / 一方多 1）的存档；读 SupportBonusEvaluation / Partial / Total | first>second → +1.0；< → −1.0；= → 0.0。若数值随差值线性变 → 读的是别的键 |
| **TSARC-T06** | 共享常量副作用（重点） | 在 /unit 的 T-34 动作 TPinnableValue（parShotCount→#180、parInitialShotDelay→#160、parTerrain→#102、parScale→#94124→#102）改值，观察 T-34 动作参数与 auto-resolve 的项是否同时变 | 两边同变（同一个对象）→ 证明必须 clone；若 T-34 端变而 auto-resolve 端不变 → 引擎读的是副本/缓存 |
| **TSARC-T07** | round 的取整模式 | 调试器在 #196 处注入 partialEvaluation ∈ {0.5, 1.5, 2.5, −0.5, −1.5, −2.5, 4.5, 5.5}，读 Total | 0.5→1/1.5→2/2.5→3 = 半离零；0.5→0/1.5→2/2.5→2 = 半到偶；向零 = trunc。同时看输出类型与 −0 |
| **TSARC-T08** | 除零守卫 | 调试器把 MaxBattalionMoral / MaxBattalionCohesion / MaxBattalionDeckValue 传 0 → 确认返回 0 且不崩；再传 −1、−100 | max=0 → 0；负数若未保证 → 结果项变负（公式只守 ==0）。记录引擎是否 clamp 上下文 |

---

## 9. 未知项（open_questions）

1. **何时/如何被调用**：静态只有 1 个 top-level 单例、0 入边，未见 spawn/脚本/UI 引用。是否在 Army General auto-resolve 时调用？是否只在某些战役/模式调用？——没有任何静态证据。
2. **结果如何被消费**：Total 的 −5..5 进哪里？胜负概率、伤亡倍率、显示分值？EXE 的 `AutoResolveBattleResolutionTable` / `KillRatio` 等只是相邻字符串，schema 里没有相应 NDF 字段（0 命中）。
3. **上下文键的来源与语义**：First / Second / MaxBattalion* 怎么算、First 是攻方还是玩家方、Max 是两者最大值还是编制上限？五个 `*Evaluation` 键是否由引擎先调用对应 Evaluator 再按名字注入（像 #146 `PartialEvaluation` ↔ #174 `partialEvaluation` 那样）？
4. **TypeValue 恒 0 是否有意**：Code = 空 #160，3 个 float 形参/3 个 getter 都留着但未用；是未完成/禁用还是本来返回 0？空 TConstantInteger 是否确定 = 0？三个 type 键是否被引擎填值？
5. **round 语义**：沿用 TIntrinsicCall_1Param 的开放问题——取整模式（0.5/1.5/2.5、负数）、输出类型（int/float）、NaN/Inf、−0；raw 37 的 IMPR 路径是 round 可确定，但 evaluator 是否使用该字段、如何取整未实测。
6. **权重 ×1 / ×3 的意图**：#102=1 被 Moral / Cohesion 末尾各乘一次（还共享 34 父）；#178=3 被 DeckValue 乘。是设计权重（可调）还是残留占位？
7. **没有第二样本**：全库仅此 1 个 #113；7 个 TFunctionCall 各仅 1 父。是否 world.ndfbin / 运行期另有实例（本次只查 everything.ndfbin + pre-restore 快照）未知。
8. **First / Second 与 max == 0 守卫**：max=0 分支只判 `== 0`；max 能否 < 0、能否被填为 0 未验证。
9. **改 #113 是否真的影响自动结算**：改后即时生效还是缓存/启动读取？无运行期证据。
10. **引用是否只靠 TSingleton**：RTTI 有 TSingleton 元数据，但未见注册/查找代码；EXE 字符串如何与对象绑定（GUID？类名？）未知。
11. **`_ShortDatabaseName` 是否参与查找**：TFunctionDeclaration 的函数名在 EXE 字符串 0 命中（仅 NDF STRG）；改函数名/类名是否影响引擎查表未知。
12. **TypeValue 的 3 个死参数**（#161–#163）是有意留空还是遗漏？为什么 Code 是 TConstantInteger #160 而不是某个 zero evaluator？

---

## 10. 来源（查过什么 / 找到什么）

- `docs/modules/DEEP_PLAN.md` §2；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/modules/DEEP_ERRATA.md` E-001 / E-004。
- `data/reports/schema_reference.json` L2189–2289；`docs/UNIT_SCHEMA.md` L501；`data/reports/schema_classes.json`（375 类表）。
- `data/ndf/everything.ndfbin` 只读全量（SHA-256 6B829A…C2C8）；`archive/builds/pre-restore/everything_live.ndfbin` 对照；`data/reports/vfs_index.json`。
- `data/orig/WarGame3.exe.orig` 字符串与 SHA-256；`archive/shelved/reverse_engineering/re_rtti.txt` L9046–9047。
- `archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99，`ReferenceTree.h` L88–117（IMPR 结构）。
- 深档：`TIntrinsicCall_1Param`（batch41）、`TIntrinsicCall_2Param`、`TIntrinsicCall_3Param`、`TFunctionCall`、`TFunctionDeclaration`、`TAlias`、`TGetFromContext_Float/I32/U32`、`TConstantInteger`、`TConstantFloat`。
- 旧记录：`archive/shelved/bigmek_data/schema/component_audit.json`（count=1、sample [113]）；`class_schema_all.json` L11260；`archive/shelved/projects/editor/zh_labels.json` L1755。
- `data/editor/project.json`（1 unit + 206 modules；含 #102/#160/#180 共享常量，无表达式类）；`core/assemble_model.py`（无表达式 op）。
- 查过但本类无内容的：`docs/modules/05-identity-logic.md`、`docs/modules/00-overview.md`、`docs/modules/DEEP_COVERAGE.md`（仅进度条目 L358/L374）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src`、`rd_mod-src`、`WRG-Patcher-src` 全树检索 `AutoResolve` / `TFunctionCall` / `EvaluableIntrinsics` / `TIntrinsicCall` / `TotalEvaluator` / `StrategicMapAutoResolve` **0 命中**；TK3600 的 Wargame-Red-Dragon-modding-wiki cheat sheet 无相关条目；web_search 三组关键词（`TStrategicMapAutoResolveCalculatorDescriptor`、Wargame Red Dragon auto resolve formula、EvaluableIntrinsics round）只返回通用攻略/无关结果。

---

## 附录 A · 对象 id 速查（94 个闭包内关键节点）

| id | 类 | 角色 |
|---:|---|---|
| **113** | **TStrategicMapAutoResolveCalculatorDescriptor** | **唯一实例；top-level；0 入边** |
| 114 | TFunctionCall | MoralEvaluable → Function #124；EffectiveParams #121–#123 |
| 115 | TFunctionCall | CohesionEvaluable → #128；EffectiveParams #125–#127 |
| 116 | TFunctionCall | DeckValueEvaluable → #132；EffectiveParams #129–#131 |
| 117 | TFunctionCall | TypeValueEvaluable → #136；EffectiveParams #133–#135 |
| 118 | TFunctionCall | SupportBonusEvaluable → #139；EffectiveParams #137–#138 |
| 119 | TFunctionCall | PartialResultEvaluable → #145；EffectiveParams #140–#144 |
| 120 | TFunctionCall | TotalEvaluable → #147；EffectiveParams #146 |
| 124 / 128 / 132 | TFunctionDeclaration | MoralEvaluator / CohesionEvaluator / DeckValueEvaluator；Code #148 / #152 / #156 |
| 136 | TFunctionDeclaration | TypeValueEvaluator；Code **#160（空常量）** |
| 139 / 145 / 147 | TFunctionDeclaration | SupportBonusEvaluator / PartialResultEvaluator / TotalEvaluator；Code #164 / #167 / #173 |
| 148 / 152 / 156 | TIntrinsicCall_2Param | 归一化差×权重（`*`） |
| 160 | TConstantInteger | 空对象（0；Code 根 + 守卫分支） |
| 164 | TIntrinsicCall_3Param | SupportBonus 的 ifte |
| 167 | TIntrinsicCall_2Param | Partial 的 `+` 链根 |
| 173 | TIntrinsicCall_3Param | Total 的 ifte 根 |
| 183 / 197 | TIntrinsicCall_2Param | `5 < round(p)` / `round(p) < −5` |
| 184 / 198 | TConstantInteger | 5（15 父热常量）/ −5（2 父，本公式） |
| 185 | TIntrinsicCall_3Param | Total 内层 ifte（返回 −5 或 round） |
| **196** | **TIntrinsicCall_1Param** | **round；3 父（183/185/197）；全库唯一** |
| 174 | TAlias | `partialEvaluation`:float；#147.Params[0] 与 #196.Param |
| 146 | TGetFromContext_Float | Name=`PartialEvaluation`；Variability IMPR[29]=$/Variability/Fx |
| 102 / 178 | TConstantInteger | 1（36 边/34 父）/ 3（39 边/39 父），权重 |
| 180 / 193 / 194 | TConstantFloat | 1.0（20 父）/ −1.0（1 父）/ 空（19 父，0.0） |
| 149–151, 153–155, 157–159, 161–163, 165–166, 168–172, 174 | TAlias | 20 个形参别名（本函数 Params + Code 内部复用） |
| 121–123, 125–127, 129–131 | TGetFromContext_I32 | 9 个 int 上下文键（3 组 × First/Second/Max） |
| 133–135, 140–144, 146 | TGetFromContext_Float | 9 个 float 上下文键 |
| 137–138 | TGetFromContext_U32 | 2 个 unsigned 上下文键（SupportPawnNumber） |

— 完 —
