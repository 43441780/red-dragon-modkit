# TModernWarfareVisibilityRollRule — 现代战争·可见性规则表（识别掷骰）深度档案

> 类 `TModernWarfareVisibilityRollRule` · **27 实例** · **4 个声明属性**（2×Float32 + 2×ObjectReference）· **2,229 单位** · 状态 `needs_test`（静态深挖完成；7 条实机实验待 lead 统一通道）· 总体置信度：**确定**（结构/数值/引用/共享/覆盖），公式与描述符字段语义另标“社区口径 / 推测 / 待实测”。
> 数据：`data/ndf/everything.ndfbin`（原版）2026-12-21 只读重算；T-34 链用 `Unit_T34_85M #19914`。
> 机读档案：`data/modules/deep/TModernWarfareVisibilityRollRule.json`（本文件是它的展开版；数字同源，全部 27 条见附录 A）。

**图例：** ✅ = 本轮从 NDF 直接统计；🟡 = 社区资料（2016–2022，可能过时）；❓ = 未验证/推断；`—` = 属性未写（**不是 0**）。

---

## 0. 核心结论（TL;DR）

1. **这是“发现之后能否认出来”的识别掷骰规则，不是隐蔽/被发现距离。** 它挂在观察者单位的 `TModernWarfareScannerModuleDescriptor.VisibilityRollRule` 上，每条 = `IdentifyBaseProbability`（基础成功率）+ `TimeBetweenEachIdentifyRoll`（重试间隔）+ 两个全场共享描述符引用。发现/视野/隐蔽属于 `TScannerConfigurationDescriptor` 与 `TVisibilityModuleDescriptor`，不在本类。✅
2. **27 条 rule ↔ 27 个 scanner 模块严格 1:1，覆盖 2,229 个单位。** 全部 2,204 个 `TUniteAuSolDescriptor`（一个不漏）+ 25 个 `TUniteDescriptor`（23 个 `Building_FOB_*` + 2 个 FakeTarget）。全库 126,019 个对象里，指向这 27 条 rule 的引用只有 `TModernWarfareScannerModuleDescriptor.VisibilityRollRule` 这一种，共 27 条边；每条 rule 入度 1，无孤儿。✅
3. **规则取值几乎完全由观察者的光学档决定**（本轮拟合）：地面/直升机 `base≈OpticalStrength/300`、`interval=ceil(600/OpticalStrength)`；飞机 `base=min(1,OpticalStrengthAltitude/500)`、`interval=900/OpticalStrengthAltitude`。非舰带光学的 1,873 个单位中 1,872 个符合（唯一例外 `#52126` Olifant Mk1A SA）；279/279 架飞机符合；25 艘舰另有 2 条独立规则。**所以 `#47333` 的 0.1333/15s 不是“T-34 规则”，而是 40 光学档的规则。** ✅/❓
4. **T-34 链：** `Unit_T34_85M #19914 → Modules['Scanner'] → TModuleSelector #20875 → Default #34426 TModernWarfareScannerModuleDescriptor → VisibilityRollRule #47333（0.13333334 / 15.0）→ VisibilityRuleDescriptor #59026 + DistanceMultiplierRule #59027`。`#20875 / #34426 / #47333` 都各被 **232** 个单位共用（含 T-34 系列与 Dana、Msta、Gvozdika 等火炮；共同点是 OpticalStrength=40）。✅
5. **共享很重：** `#47366` 630 单位、`#47381` 536、`#47333` 232、`#55623` 157、`#56844` 142；Top3 = 62.7%，Top10 = 92.5%。两个描述符 `#59026`（12 float）与 `#59027`（6 float）各是全库唯一实例，被 27 条 rule、2,229 个单位共享。改原件 = 全库平衡；必须先 clone。✅
6. **缺字段集中在特殊单位：** `IdentifyBaseProbability` 缺 4 条规则（`#55653/#56407/#58907/#113842`，51 单位；25 货运直升机 + 1 Mi-8P KPI + 23 FOB + 2 FakeTarget），`TimeBetweenEachIdentifyRoll` 缺 3 条（`#56407/#58907/#113842`，26 单位）。它们全是“非战斗/特殊”组，疑为**不需掷骰**，但缺省是 0、另有默认还是引擎特判，未证（VRR-T3）。✅/❓
7. **公式只有社区口径：** Toolkit 给 `chance=(base + distanceTerm + experienceTerm + movingTerm + previousAttempts*SeveralIdentifyModifier + recentSightTerm) * gameMultiplier`、`success=clamp(chance,0,1) > randomDraw`；并称“恰好 0 的 base 绕过识别掷骰”。各修正项的精确归属、`gameMultiplier` 公式、`experienceTerm` 来源均未实测。🟡

---

## 1. 它在单位链的哪里、引擎何时用它

```text
TUniteAuSolDescriptor  Unit_T34_85M #19914
 └ Modules["Scanner"] → TModuleSelector #20875（ControllerName="ScannerController"；Selection=[filter #34410]）
     └ Default → TModernWarfareScannerModuleDescriptor #34426（ControllerName="ScannerController"）
         └ VisibilityRollRule → TModernWarfareVisibilityRollRule #47333
             ├ IdentifyBaseProbability        = 0.13333334
             ├ TimeBetweenEachIdentifyRoll    = 15.0 秒
             ├ VisibilityRuleDescriptor       → TModernWarfareVisibilityRollRuleDescriptor #59026（12 float）
             └ DistanceMultiplierRule          → TModernWarfareDistanceMultiplierRollRuleDescriptor #59027（6 float）
```

- **数据形状（✅）**：`schema_reference.json` 报 objects=27、4 props；本轮重算一致。类声明属性：`DistanceMultiplierRule`、`VisibilityRuleDescriptor`、`TimeBetweenEachIdentifyRoll`、`IdentifyBaseProbability`。27 个实例的字段并集正好这 4 个；没有 List/Map，也没有 `ControllerName`／`ClassNameForDebug`。两个引用是 ObjectReference，两个数是 Float32。
- **入边（✅）**：全库 126,019 个对象逐属性递归 walk，目标为这 27 条 rule 的引用唯一来源是 `TModernWarfareScannerModuleDescriptor.VisibilityRollRule`：27 条边、27 个源模块、27 个目标，严格一一对应（`rule → module` 见附录 A）。没有其它类、没有其它属性引用。
- **单位可达路径（✅）**：27 个 scanner 模块中，26 个由 `TModuleSelector.Default` 指向（26 个 selector 的 `ControllerName` 都是 `"ScannerController"`）；这 26 个 selector 的 `Selection` 全部是同一个 `TModuleSelectorFilter #34410`（`Condition = OR(ParamId 11 == 1, ParamId 11 == 2)`，**没有 Descriptor**），所以 Default 才是生效模块。覆盖 2,227 个单位。剩下 1 个模块 `#113841` 不经过 selector，直接由 `FakeTargetInGeoDB #114260`、`FakeTargetForShowRoom #115169` 的 `Modules["Scanner"]` 引用（→ rule `#113842`），2 个单位。合计 **2,229**。
- **覆盖（✅）**：2,204/2,204 个 `TUniteAuSolDescriptor`（全部）+ 25/2,641 个 `TUniteDescriptor`（23 个 `Building_FOB_*` + 2 个 FakeTarget）。其余 2,616 个 `TUniteDescriptor` 是导弹等非可购买对象，没有 scanner rule。没有 `TUniteAuSolDescriptor` 缺该字段；按单位去重并集正好 2,229。
- **出边（✅）**：27/27 → `#59026`（`VisibilityRuleDescriptor`），27/27 → `#59027`（`DistanceMultiplierRule`）；两者各是全库唯一实例，二者自身没有出边（纯 Float32 叶子）。
- **谁识别谁（✅ 结构 + ❓ 实机）**：`TModernWarfareScannerModuleDescriptor` 是观察者的扫描器模块，且 rule 值按观察者的 `OpticalStrength` 档位成组——因此规则是**观察者识别目标的参数**（“我看你多久能认出型号”），不是目标的隐蔽值。证据：40 光学档的 T-34 与自行火炮共用 `#47333`；60 档 630 个单位共用 `#47366`；飞机按 `OpticalStrengthAltitude` 分 4 档。未实机反证；VRR-T1 可证伪。
- **不是发现（spotting）**：本类不控制「多远能看见无轮廓目标」「是否通过光学/隐蔽检定」。那由 `TScannerConfigurationDescriptor`（`PorteeVision`、`DetectionTBA`、`SpecializedDetections`、`OpticalStrength*`）和 `TVisibilityModuleDescriptor.UnitStealthBonus` 决定；本类只管**已发现之后**的识别步骤。

### 1.1 Toolkit 的识别公式（🟡 社区口径，未实测）

来源：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` § “Identification rule and band tables”。

```text
chance = (base + distanceTerm + experienceTerm + movingTerm
        + previousAttempts * SeveralIdentifyModifier + recentSightTerm)
         * gameMultiplier
success = clamp(chance, 0, 1) > randomDraw
```

- `base` 对应 `IdentifyBaseProbability`；`previousAttempts * SeveralIdentifyModifier`、`movingTerm`（`MovingTargetModifier`）在 Toolkit 里点名；`ShortDistancePercent`/`MediumDistancePercent` 是“按有效距离比例的带边界”。
- `distanceTerm`、`experienceTerm`、`recentSightTerm`、`gameMultiplier` 只是公式里的抽象名字；**它们各自精确取哪些字段、怎么算，Toolkit 没有展开**。我们按名字推测：`distanceTerm` → `Short/MediumDistanceModifier`（+ `Percent` 定带），`recentSightTerm` → `IdentifyAgainLessThanTime1–3Modifier`（+ `Time1–3ForAlreadyIdentifyModifier` 定阈），`gameMultiplier` → `DistanceMultiplierRule` 描述符。`experienceTerm` 在本类与两个描述符里找不到对应字段（是老兵？Optics？其它？）。❓
- **恰好 0 的 `IdentifyBaseProbability` 会“绕过识别掷骰”**（WGRD Mod Toolkit 的说明，按语义重述：该值恰为 0 时会跳过识别掷骰）。bypass 是“发现即直接识别”还是“永不识别”未证；原版 27 条 rule 中没有 0 值样本（缺字段另说）。

---

## 2. 四个声明属性逐个说

| 属性 | 类型 | 填充 | 值域 / 众数 | 社区语义 | T-34 |
|---|---|---|---:|---|---|
| `IdentifyBaseProbability` | Float32 | 23/27 | 0.13–1.0；13 个不同值；0.2 最多（4 条规则/810 单位） | 每次识别的基础成功率（0–1）；chance 公式的 base 项；0 → bypass | **0.13333334** |
| `TimeBetweenEachIdentifyRoll` | Float32 | 24/27 | 1–30 秒；11 个不同值；8s×5 条规则、10s×787 单位 | 重试间隔（秒）；随机重试需 >约 0.0001 | **15.0 秒** |
| `VisibilityRuleDescriptor` | ObjectReference | 27/27 | 全部 → `#59026`（全库唯一，12 float） | 共享距离带/再次识别/移动/重试修正表（只有部分字段被 Toolkit 明确） | → **#59026** |
| `DistanceMultiplierRule` | ObjectReference | 27/27 | 全部 → `#59027`（全库唯一，6 float） | 共享距离–概率倍率曲线（近 4× / 远 1× / 指数 3；公式未证） | → **#59027** |

> 全部是 0–1 的 Float32（概率）或秒（间隔）；原值不是整齐十进制：`0.13333334028720856`、`0.20000000298023224`、`0.2666666805744171`。编辑时写 0.1333 / 0.2 / 0.2667 即可，比较时别直接 `==`。✅

### 2.1 `IdentifyBaseProbability` — 基础成功率

- **填充/分布（✅）**：23/27 写。13 个不同值：`0.13`×1（#48359，8 单位）、`0.133333`×1（#47333，232）、`0.2`×4（#47366 630 / #55623 157 / #55285 22 / #52126 1 = 810）、`0.266667`×2（#47381 536 / #55642 17 = 553）、`0.27`×2（#47875 14 / #55837 2 = 16）、`0.3`×2（#55438 3 / #56844 142 = 145）、`0.4`×2（#47512 97 / #55709 6 = 103）、`0.566667`×2（#47446 96 / #55662 38 = 134）、`0.57`×2（#47714 6 / #55628 2 = 8）、`0.6`×1（#56936，74）、`0.733333`×2（#47760 17 / #55666 15 = 32）、`0.9`×1（#57003，59）、`1.0`×1（#57257，4：F-14 ×2、MiG-31 ×2）。
- **语义（🟡）**：Toolkit 的 base 项，不是最终成功率；`chance` 还要加上若干项、乘距离倍率并 clamp。`0` 会 bypass，方向未知；缺省不是 0。
- **典型值**：T-34 `#47333` = **0.13333334（40/300）**；60 档 `#47366` = 0.2；80 档 `#47381` = 0.266667；120 档 `#47512` = 0.4；170 档 `#47446` = 0.566667；220 档 `#47760` = 0.733333；飞机 150/300/450/900 档 = 0.3/0.6/0.9/1.0。
- **改法**：先 clone rule（`tmodernwarfarevisibilityrollrule_47333`），再 clone scanner module（`tmodernwarfarescannermoduledescriptor_34426`）并把 `VisibilityRollRule` 指过去；写 0–1 小数。`0.1333 → 1.0` 的隔离实验见 VRR-T1。

### 2.2 `TimeBetweenEachIdentifyRoll` — 重试间隔

- **填充/分布（✅）**：24/27 写。11 个不同值 1–30 秒：`8s`×5（#47381/#47875/#52126/#55642/#55837）、`4s`×4（#47446/#47714/#55628/#55662）、`3s`×3（#47760/#55666/#56936）、`15s`×2（#47333/#48359）、`10s`×2（#47366/#55623）、`5s`×2（#47512/#55709）、`6s`×2（#55438/#56844）、`7s`×1（#55285）、`30s`×1（#55653）、`2s`×1（#57003）、`1s`×1（#57257）。按单位数：10s=787、8s=570、15s=240、6s=145、4s=142、3s=106、5s=103、2s=59、30s=25、7s=22、1s=4。
- **语义（🟡）**：Toolkit：“Retry interval. Randomized retries require more than about `0.0001`”。可粗略用 `间隔 / base` 做档位量尺（假设独立同分布且不加其它项）：T-34 15/0.1333 ≈ **112.5 s**，80 档 8/0.2667 ≈ 30 s，120 档 12.5 s，170 档 ≈7.1 s，220 档 ≈4.1 s，飞机 150 档 20 s → 300 档 5 s → 450 档 2.2 s → 900 档 1 s。**只是量尺，不是实际延迟**（实际还受修正/距离/移动/多次尝试等影响）。
- **改法**：先 clone，再写秒数。T-34 `15 → 1`：名义期望 112.5 s → 7.5 s（VRR-T2）；`15 → 8` ≈60 s。不要写 0 或 ≤0.0001。

### 2.3 `VisibilityRuleDescriptor` — 共享 12-float 修正表

- 27/27 写，全部 → `TModernWarfareVisibilityRollRuleDescriptor #59026`（全库唯一）。字段值与语义见 §3.1。
- **改法**：只改 base/time 不用碰它（继续共享）。要改 12 项必须先 `clone-module tmodernwarfarevisibilityrollruledescriptor_59026 --id g_vrd`，再让新 rule 的 `VisibilityRuleDescriptor` 指 `'@g_vrd'`；只在 `g_vrd` 上改。直接改 `#59026` 会影响全部 2,229 单位。
- 逐字段表见 §3.1；`ShortDistanceModifier`、`MediumDistanceModifier` 与 6 个 Time/IdentifyAgain 字段只有名字、值，没有 Toolkit 明文（❓）。

### 2.4 `DistanceMultiplierRule` — 共享 6-float 距离倍率

- 27/27 写，全部 → `TModernWarfareDistanceMultiplierRollRuleDescriptor #59027`（全库唯一）。字段值与语义见 §3.2。
- 推测它对应 `chance` 公式末尾的 `gameMultiplier`：近端 4×、远端 1×、指数 3；`WhileMoving` 组 4/1/3 与静止组**完全相同**。
- **改法**：先 `clone-module tmodernwarfaredistancemultiplierrollruledescriptor_59027 --id g_dm` 并改新 rule 的引用；只改 base/time 时不用动它。

---

## 3. 两个共享描述符

### 3.1 `TModernWarfareVisibilityRollRuleDescriptor #59026`（12 float，全局唯一）

被 27/27 条 rule 的 `VisibilityRuleDescriptor` 引用；无出边；12/12 字段均填。

| 字段 | 值 | 置信 | 含义（标 🟡 的是 Toolkit 明确；其余按名字/公式位置推测） |
|---|---:|---|---|
| `ShortDistancePercent` | 0.1 | 🟡 | **近距离带边界**：占有效距离的比例（10%） |
| `MediumDistancePercent` | 0.5 | 🟡 | **中距离带边界**：占有效距离的比例（50%） |
| `ShortDistanceModifier` | 1.0 | ❓ | 推断为近距离带内的 `distanceTerm` 加项（**不是倍率**）；1.0 是最高一档 |
| `MediumDistanceModifier` | 0.1 | ❓ | 推断为中距离带内的 `distanceTerm` 加项 |
| `Time1ForAlreadyIdentifyModifier` | 10.0 | ❓ | 推断为“已识别后再次识别”的第 1 档时间阈值（疑为秒） |
| `Time2ForAlreadyIdentifyModifier` | 20.0 | ❓ | 同上，第 2 档 |
| `Time3ForAlreadyIdentifyModifier` | 30.0 | ❓ | 同上，第 3 档 |
| `IdentifyAgainLessThanTime1Modifier` | 0.3 | ❓ | 推断为落在 Time1 档的“再次识别”加项（`recentSightTerm` 的候选）；0.3/0.2/0.1 递减 |
| `IdentifyAgainLessThanTime2Modifier` | 0.2 | ❓ | Time2 档的再次识别加项 |
| `IdentifyAgainLessThanTime3Modifier` | 0.1 | ❓ | Time3 档的再次识别加项 |
| `MovingTargetModifier` | 0.05 | 🟡 | **目标通过移动测试时**加到 chance 的项（加项，不是隐蔽惩罚） |
| `SeveralIdentifyModifier` | 0.05 | 🟡 | 每次先前识别尝试累加的项：`previousAttempts × 此值` |

- Toolkit 还给出：`ShortDistancePercent`、`MediumDistancePercent` 是“distance-band boundaries as fractions of effective range”。**“有效距离”本身是哪一项（`PorteeVision` / `DetectionTBA` / `SpecializedDetections` / 内部识别范围）没有说明**；Toolkit 在扫描章节提到的 `PorteeIdentification` 在 WGRD 的 `TScannerConfigurationDescriptor`（11 字段）里不存在，该文档可能混入后续作品/未导出数据 → 不能照搬。
- `Time1–3` 与 `IdentifyAgainLessThanTime1–3` 是成对命名，疑似“若在 TimeN 内再次识别则加 ModifierN”；但也可能是反向不等式或“已持续识别多久”的阈值。**触发方向、量纲（秒？）、是否要求“先前已识别”都未证**。
- 改它之前必须 clone（见 §6）；全库唯一，没有第二份原版可比。

### 3.2 `TModernWarfareDistanceMultiplierRollRuleDescriptor #59027`（6 float，全局唯一）

被 27/27 条 rule 的 `DistanceMultiplierRule` 引用；无出边；6/6 字段均填。

| 字段 | 值 | 置信 | 推测含义 |
|---|---:|---|---|
| `MultiplierAtMinRange` | 4.0 | ❓ | 最小距离端的概率倍率（近端 4×） |
| `MultiplierAtMaxRange` | 1.0 | ❓ | 最大距离端的概率倍率（1×） |
| `ProbabilityExponent` | 3.0 | ❓ | 距离曲线的指数（越大越偏近距）；插值式未知 |
| `MultiplierAtMinRangeWhileMoving` | 4.0 | ❓ | WhileMoving 分支最小距离端倍率；原版与静止组相同 |
| `MultiplierAtMaxRangeWhileMoving` | 1.0 | ❓ | WhileMoving 分支最大距离端倍率；同上 |
| `ProbabilityExponentWhileMoving` | 3.0 | ❓ | WhileMoving 分支指数；同上；启用条件未知 |

- Toolkit 只列了 `DistanceMultiplierRule` 的引用关系，**没有给公式**；`MultiplierAtMinRange=4, AtMaxRange=1, ProbabilityExponent=3` 的最自然读法是 `gameMultiplier` 的近/远端端点 + 指数，但 `t` 怎么归一化、是 `min+(max-min)*t^e` 还是别的、`WhileMoving` 指谁移动（射手 or 目标），都未证（VRR-T6）。
- 原版 `WhileMoving` 三值与静止三值完全相同（4.0/1.0/3.0），**数据本身无法区分何时走这个分支**。

---

## 4. 27 条规则、光学档与共享

### 4.1 光学档 → 规则（本轮数据拟合，✅ 统计 / ❓ 设计意图）

对所有 2,229 个单位，把 rule 与单位 `TScannerConfigurationDescriptor` 的 `OpticalStrength` / `OpticalStrengthAltitude` 交叉：

| 观察者档位 | 规则（条数/单位） | base | 间隔 | 单位数（非舰） |
|---|---|---:|---:|---:|
| 地面 OS 40 | `#47333`(232) + `#48359`(8) | 0.133333 / 0.13 | 15 | 240 |
| 地面 OS 60 | `#47366`(630) + `#55623`(156) + `#52126`(1) | 0.2 | 10（#52126 为 8） | 787 |
| 地面 OS 80 | `#47381`(536) + `#47875`(14) + `#55837`(2) + `#55642`(17) | 0.266667 / 0.27 | 8 | 569 |
| 地面 OS 120 | `#47512`(97) + `#55709`(6) | 0.4 | 5 | 103 |
| 地面 OS 170 | `#47446`(96) + `#47714`(6) + `#55628`(2) + `#55662`(38) | 0.566667 / 0.57 | 4 | 142 |
| 地面 OS 220 | `#47760`(17) + `#55666`(15) | 0.733333 | 3 | 32 |
| 飞机 OSA 150 | `#56844`(142) | 0.3 | 6 | 142 |
| 飞机 OSA 300 | `#56936`(74) | 0.6 | 3 | 74 |
| 飞机 OSA 450 | `#57003`(59) | 0.9 | 2 | 59 |
| 飞机 OSA 900 | `#57257`(4) | 1.0 | 1 | 4 |

- **拟合（✅）**：
  - 非舰、带 `OpticalStrength` 的 **1,873** 个单位中，**1,872** 个满足 `base ≈ OpticalStrength/300` 且 `interval = ceil(600/OpticalStrength)`（在 Float32 上四舍五入）；唯一例外是 **Unit_Olifant_Mk1A_SA**（rule `#52126`，OS=60，base 0.2 对，但 interval=8 不是 10）。
  - 全部 **279** 架飞机满足 `base = min(1, OpticalStrengthAltitude/500)`、`interval = 900/OpticalStrengthAltitude`。
  - **25 艘舰船**不走光学梯：22 艘共用 `#55285`（0.2 / 7 s；OS 混合 60–220），3 艘（Oliver Hazard Perry、Pohang、Tarantul III）用 `#55438`（0.3 / 6 s）。
  - 无光学的 **52** 个单位：51 个特殊单位（25 货运直升机 `#55653`、1 Mi-8P KPI `#56407`、23 FOB `#58907`、2 FakeTarget `#113842`）+ `Unit_HEMTT_E3`（1 个，混在 `#55623` 里但 `OpticalStrength`/`OpticalStrengthAltitude` 都缺）。
- SA/意大利的两位小数变体：`#48359` = 0.13/15（OS40）、`#47875`/`#55837` = 0.27/8（OS80）、`#47714`/`#55628` = 0.57/4（OS170）——只是把 OS/300 舍入到两位小数，时间符合 `ceil(600/OS)`。`#52126` 的 interval 例外没有找到解释。
- 这只是**值表与光学档的统计拟合**：rule 是独立对象，改 `OpticalStrength` 不会自动改 rule。运行时有没有读 `OpticalStrength` 再算识别项（如 `experienceTerm`），需 VRR-T7。❓
- `TModernWarfareScannerModuleDescriptor` 是 T-34 的 25 个 Modules 之一（键名 `Scanner`）；T-34 的 `TScannerConfigurationDescriptor #36337` 为 `OpticalStrength=40、OpticalStrengthAltitude=20、PorteeVision=260000、DetectionTBA=364000`。低光学档正是它落在 `#47333` 的原因。

### 4.2 共享（按单位数）

| 规则 | base | 间隔 s | 单位 | 备注 |
|---:|---:|---:|---:|---|
| `#47366` | 0.2 | 10 | **630** | 最多；OS60；2K12 Kub、2K22 Tunguska、9K33 Osa、AMX-10P 等 |
| `#47381` | 0.2667 | 8 | **536** | OS80；2S15 Norov、AMX-30B2、90 Motorstrelki 等 |
| `#47333` | 0.1333 | 15 | **232** | **T-34** + Dana、Msta、Gvozdika 等；OS40 |
| `#55623` | 0.2 | 10 | 157 | 攻击直升机（AH-1 Cobra、AH-64、A129 等）；156 个 OS60 + HEMTT E3 无 OS |
| `#56844` | 0.3 | 6 | 142 | 对地攻击机（A-10、A-4、A-6、A-7 等）；OSA150 |
| `#47512` | 0.4 | 5 | 97 | OS120；AMX-10 RC、AMX-13/90、BRDM-2、ASLAV-25 等 |
| `#47446` | 0.5667 | 4 | 96 | OS170；ANZ SAS/Scouts 等 |
| `#56936` | 0.6 | 3 | 74 | 多用途战斗机（F-16、F-18、Harrier 等）；OSA300 |
| `#57003` | 0.9 | 2 | 59 | 制空机（F-15、F-16C、Typhoon 等）；OSA450 |
| `#55662` | 0.5667 | 4 | 38 | 侦察直升机（Alouette、AS350、Bo105 等）；OS170 |
| `#55653` | — | 30 | 25 | 货运直升机；**缺 base** |
| `#58907` | — | — | 23 | 全部 FOB；**两项都缺** |
| `#55285` | 0.2 | 7 | 22 | 舰船 |
| `#47760` / `#55642` | 0.7333 / 0.2667 | 3 / 8 | 17 / 17 | OS220 地面侦察 / OS80 攻击直升机 |
| `#55666` | 0.7333 | 3 | 15 | 武装/侦察直升机（AH-64D Longbow、Ka-52 等） |
| `#47875` | 0.27 | 8 | 14 | OS80 变体（SA/ITA） |
| `#48359` | 0.13 | 15 | 8 | OS40 的 SA 变体（G6、Ratel 等） |
| `#47714` / `#55709` | 0.57 / 0.4 | 4 / 5 | 6 / 6 | OS170 意大利变体 / OS120 侦察直升机 |
| `#57257` | 1.0 | 1 | 4 | F-14 ×2、MiG-31 ×2；OSA900 |
| `#55438` | 0.3 | 6 | 3 | 舰船（OHP、Pohang、Tarantul III） |
| `#55628` / `#55837` / `#113842` | 0.57 / 0.27 / — | 4 / 8 / — | 2 / 2 / 2 | A109 EOA / Atlas XTP1 Beta / 2 FakeTarget |
| `#52126` / `#56407` | 0.2 / — | 8 / — | 1 / 1 | Olifant Mk1A SA / MI_8P_KPI |

- Top10 = 2,061/2,229 = **92.5%**；Top3 = 1,398 = **62.7%**；中位 17、均值 82.56；27 条全被使用，无孤儿。
- 完整 27 条（含 selector、scanner module id、每个单位数）见 **附录 A**；机读版在 JSON 的 `rule_table`。

### 4.3 缺字段的 4 条规则（51 单位缺 base / 26 单位缺 time）

| 规则 | base | 间隔 | 单位 | 具体单位 |
|---|---:|---:|---:|---|
| `#55653` | **—** | 30 | 25 | 货运直升机：CH-47/CH-53/CH-147、Mi-6/Mi-8T/Mi-26、AS332/AS532、AB204B Cargo 等 |
| `#56407` | **—** | **—** | 1 | `Unit_MI_8P_KPI` |
| `#58907` | **—** | **—** | 23 | `Building_FOB_*`（ANZ/CAN/CHINE/CZ/DK/FIN/FR/HOL/ISR/ITA/JAP/NK/NOR/OTAN/POL/RDA/RFA/ROK/SA/SWE/UK/Varsovie/YUG） |
| `#113842` | **—** | **—** | 2 | `FakeTargetInGeoDB`、`FakeTargetForShowRoom` |

- 缺 base 的 51 单位全部在这 4 条 rule 中（25+1+23+2）；缺 time 的 26 单位是后 3 条。`#55653` 有 time=30 但 base 缺，是唯一“只缺一项”的缺省规则。
- 猜想（❓）：这些单位“不需要识别掷骰”——运输机/FOB/FakeTarget 要么一发现就显示具体型号（base=0 → bypass），要么永远只显示未知；具体是哪一个必须 VRR-T3。**不要**自动补 0，也不要把 `#55653` 当通用模板。
- 缺字段 ≠ 0：Toolkit/values-and-ownership 都强调 Unset 不同于零；引擎回退未知。

---

## 5. T-34 链（✅ 全部重算）

```text
Unit_T34_85M #19914（TUniteAuSolDescriptor）
  └ Modules["Scanner"]                         (原版 NDF 的 key 就叫 "Scanner"，不是 M{Scanner})
      → TModuleSelector #20875
          ControllerName = "ScannerController"
          Selection      = [TModuleSelectorFilter #34410]   ← OR(ParamId 11 == 1, == 2)；无 Descriptor
          Default        → TModernWarfareScannerModuleDescriptor #34426
              ControllerName     = "ScannerController"
              VisibilityRollRule → TModernWarfareVisibilityRollRule #47333
                  IdentifyBaseProbability      = 0.13333334
                  TimeBetweenEachIdentifyRoll  = 15.0
                  VisibilityRuleDescriptor     → TModernWarfareVisibilityRollRuleDescriptor #59026
                  DistanceMultiplierRule        → TModernWarfareDistanceMultiplierRollRuleDescriptor #59027
```

| 节点 | id | 共享 |
|---|---:|---|
| Unit_T34_85M | #19914 | — |
| TModuleSelector（Scanner） | #20875 | **232** 单位 |
| TModernWarfareScannerModuleDescriptor | #34426 | **232** 单位 |
| VisibilityRollRule | #47333 | **232** 单位 |
| VisibilityRuleDescriptor | #59026 | 27 条 rule / 2,229 单位（全局唯一） |
| DistanceMultiplierRule | #59027 | 27 条 rule / 2,229 单位（全局唯一） |

- `#47333` 的 232 个用户（全为 `TUniteAuSolDescriptor`）含 T-34 五个变体 **Unit_T34B、Unit_T34_85M、Unit_T34_85M1、Unit_T_34_NK、Unit_T_34_URSS**，以及 `Unit_152mm_SpGH_Dana`、`Unit_2S19_MstaS`、`Unit_2S1_Gozdzik`、`Unit_2S1_Gvozdika`、`Unit_2S23_Nona_SVK`、`Unit_2S3M_Akatsiya` 等。它们的共同点是 **OpticalStrength = 40**，不是“都是坦克”。
- 另一个“T-34 配置” selector：`Modules["ScannerConfiguration"] → TModuleSelector #22899 → TScannerConfigurationDescriptor #36337`（OpticalStrength 40、OpticalStrengthAltitude 20、PorteeVision 260000、DetectionTBA 364000）。**改本类不会改这个视野配置；改视野也不会自动改 `#47333` 的数值。**
- 想单独改 T-34：照 §6 的 CLI；只 clone rule 不改 scanner module 是白改，直接改 `#47333` / `#59026` / `#59027` 会影响 232 / 2,229 个单位。

---

## 6. 拼装 / 编辑器里怎么用

### 6.1 选模板（按观察者光学档）

| 用途 | 规则 | base / 间隔 | 单位数 | 备注 |
|---|---|---:|---:|---|
| 40 档（T-34、自行火炮等） | `#47333` | 0.1333 / 15 | 232 | T-34 原版；最慢档 |
| 60 档 | `#47366` | 0.2 / 10 | 630 | 最广泛；AA/装甲车辆等 |
| 80 档 | `#47381` | 0.2667 / 8 | 536 | 最广泛的中档 |
| 120 档 | `#47512` | 0.4 / 5 | 97 | 侦察车等 |
| 170 档 | `#47446` | 0.5667 / 4 | 96 | 精锐侦察 |
| 220 档 | `#47760` | 0.7333 / 3 | 17 | 最好地面光学 |
| 飞机 OSA 150 | `#56844` | 0.3 / 6 | 142 | A-10/A-4/A-6/A-7 类 |
| 飞机 OSA 300 | `#56936` | 0.6 / 3 | 74 | 多用途 |
| 飞机 OSA 450 | `#57003` | 0.9 / 2 | 59 | 制空 |
| 飞机 OSA 900 | `#57257` | 1.0 / 1 | 4 | F-14、MiG-31 |
| 舰船 | `#55285` / `#55438` | 0.2 / 7；0.3 / 6 | 22 / 3 | 不跟光学梯 |

> 只用原版模板时，克隆 scanner module 后把 `VisibilityRollRule` 指到目标 rule 即可（共享原档位规则）；不必 clone rule。不要选缺字段的 `#55653/#56407/#58907/#113842`，也不要把小样本 `#52126`（1 单位，0.2/8）当通用 60 档模板。

### 6.2 CLI 最小流程（以 T-34 为例，在 `data/editor/project.json` 草稿里）

```powershell
# 0) 已有导入的 Unit_T34_85M；没有就先 import-unit（本轮未写 project.json）
# 1) clone T-34 的识别规则，只改 base 和间隔（示例值）
python core\unit_editor.py clone-module tmodernwarfarevisibilityrollrule_47333 --id g_vis
python core\unit_editor.py set g_vis IdentifyBaseProbability 0.2
python core\unit_editor.py set g_vis TimeBetweenEachIdentifyRoll 10

# 2) clone T-34 的 scanner 模块，把它的 VisibilityRollRule 指到新 rule
python core\unit_editor.py clone-module tmodernwarfarescannermoduledescriptor_34426 --id g_scanner
python core\unit_editor.py set g_scanner VisibilityRollRule '@g_vis'

# 3) 把单位 ScannerController 槽的 Default 换成新 scanner（Selection 过滤器 #34410 保留）
python core\unit_editor.py link Unit_T34_85M ScannerController g_scanner
python core\unit_editor.py check
```

**关键：编辑器的 TModuleSelector 会被 `import_unit` 展开。** 导入后 `project.units["Unit_T34_85M"]["modules"]` 的 Scanner 项是：

```python
{"controller": "ScannerController",
 "default": {"$ref": "tmodernwarfarescannermoduledescriptor_34426"},
 "selection": [{"$ref": "tmoduleselectorfilter_34410"}]}
```

所以 project 里**没有** `tmoduleselector_20875` 这个 module —— 不要执行 `clone-module tmoduleselector_20875`（会 module not found）。`link Unit_T34_85M ScannerController g_scanner` 只替换 `default`，`selection` 原样保留；filter #34410 没有 Descriptor，所以仍走 Default。若手写 NDF/另造 selector，则要 clone `#20875`，因为它也被 232 单位共用。

**改 12/6 项描述符：**

```powershell
python core\unit_editor.py clone-module tmodernwarfarevisibilityrollruledescriptor_59026 --id g_vrd
python core\unit_editor.py clone-module tmodernwarfaredistancemultiplierrollruledescriptor_59027 --id g_dm
python core\unit_editor.py set g_vis VisibilityRuleDescriptor '@g_vrd'
python core\unit_editor.py set g_vis DistanceMultiplierRule '@g_dm'
# 之后只改 g_vrd / g_dm 的字段；g_vis 不必是 §6.2-1 那个（也可另 clone #47333）
```

- 不 clone 描述符而直接 `set #59026/#59027` = 全局改动（2,229 单位）。`clone_module` 只是 JSON 浅拷贝，clone rule 后两个引用仍指向原单例；必须分别 clone 并重接。
- **只换档**：clone scanner module，然后 `set g_scanner VisibilityRollRule '@<目标 rule id>'`（如 `@tmodernwarfarevisibilityrollrule_47381` 用 80 档）再 link；如果不打算再改 rule，无需 clone 目标 rule（共享原模板）。
- **只改数值、不改识别**：继续共享原 rule，什么都不用 clone。
- **落地状态**：`core/unit_editor.py` 只写 `data/editor/project.json` 草稿，尚不导出 `.ndfbin`；本轮未进游戏，所有测试均为 `not_run`。已在内存 import_unit 的 T-34 项目上 dry-run 上述 `clone → set → clone scanner → set ref → link → validate`：**0 errors**（保留原版已有的 GhostManager/Cadavre 两条 warning；未写盘）。
- **对象页路径**：`Unit_T34_85M` → 模块 `Scanner`（selector #20875）→ scanner #34426 → rule #47333 → 两个描述符 #59026 / #59027；页面上的“克隆此对象”等会分配新 id。修改前先看 `relation` 共享数（#47333 232、#59026/#59027 2,229）。

---

## 7. 坑（按事故概率排序）

1. **方向别搞反。** 这是观察者单位的识别规则（挂在它的 Scanner 模块），不是它作为靶子的“被识别难度”。改 T-34 的 `#47333` 是让 T-34 认别人更慢/更快；要让 T-34 更难被看见/识别，去 `TVisibilityModuleDescriptor.UnitStealthBonus`、`TScannerConfigurationDescriptor` 的探测距离（另一类）。强证据：规则值按观察者 `OpticalStrength` 分组（40 档的 T-34 与火炮共用 `#47333`）。
2. **只 clone rule 不改 scanner 模块 = 白改；改共享原件 = 全库平衡。** `#47333` 232 单位、`#47366` 630、`#47381` 536；`#59026/#59027` 27 条 rule / 2,229 单位。正确顺序：clone rule → clone scanner module → `set g_scanner VisibilityRollRule '@g_vis'` → `link Unit_T34_85M ScannerController g_scanner`。
3. **clone_module 是浅拷贝。** clone rule 后两个 ObjectReference 仍指向 `#59026/#59027`；要改 12/6 个修正量必须再 clone 两个描述符并分别 `set g_vis VisibilityRuleDescriptor '@g_vrd'`、`set g_vis DistanceMultiplierRule '@g_dm'`。只改 base/time 时继续共享即可。
4. **编辑器的 selector 是展开的。** `import_unit` 后 project 里没有 `tmoduleselector_20875`，`link ... ScannerController g_scanner` 只换 default，selection `[#34410]` 保留；不要照抄“clone tmoduleselector_20875”。若手工写 NDF，selector #20875 也被 232 单位共用，要 clone。
5. **缺字段 ≠ 0。** base 缺 4 条（51 单位）、time 缺 3 条（26 单位）；全是货运直升机、Mi-8P KPI、FOB、FakeTarget。不要克隆它们当模板，别自动补 0；缺省回退未知（VRR-T3）。`#55653` 有 time=30 却缺 base，尤其说明字段使用规则不是简单的“0”。
6. **`IdentifyBaseProbability=0` 的语义只到 Toolkit 的 “bypass”。** 原版 27 条没有 0 值样本；“绕过”到底=立即识别还是永不识别，未证。别把它当概率 0% 写死，也别当必中。
7. **间隔不要设 0。** Toolkit：随机重试需 >约 0.0001；原版 1–30 秒；0/极小值可能进入无重试/确定性分支。
8. **光学档拟合不是引擎现算。** `base≈OS/300`、`interval=ceil(600/OS)`（飞机 `base=min(1,OSA/500)`、`interval=900/OSA`）是数据模式；rule 是独立对象，改 `OpticalStrength` 不会自动换 rule。要与新档匹配请把 `VisibilityRollRule` 指到相应模板；运行时是否另有联动需 VRR-T7。
9. **描述符语义只有一部分被 Toolkit 钉死。** 明确：`MovingTargetModifier`、`SeveralIdentifyModifier`、`Short/MediumDistancePercent`；其余 8 个（2 个 distance modifier + 6 个 Time/IdentifyAgain）只有名字和值。**有效距离**用哪个范围、`PorteeIdentification`（WGRD 无此字段）从何而来，均未证。别把推断写成定论。
10. **`WhileMoving` 三值与静止组完全同值**（4/1/3），无法由数据判断启用条件（射手动？目标动？）；`MovingTargetModifier` 明确是“目标移动测试通过”。不要想当然认为 WhileMoving 组代表同一分支。
11. **T-34 的 `#47333` 不是“坦克规则”而是“40 光学档规则”。** 同组 232 单位既有 T-34 系列，也有 Dana、Msta、Gvozdika 等火炮。要提速可换 80 档 `#47381`（.2667/8），但这不会提高发现距离。
12. **旧文档写 `M{Scanner}`，实际键名是 `Scanner`。** 26 个 scanner selector 的 Selection 都是同一个 filter `#34410`（OR：ParamId 11 = 1 或 2），不带 Descriptor，所以 Default 才生效；不要把 filter 当另一个 scanner。selector 与 module 的 ControllerName 都是 `ScannerController`。
13. **没有 debug 名，id 要靠类名小写 + id。** rule：`tmodernwarfarevisibilityrollrule_47333`；两个描述符：`tmodernwarfarevisibilityrollruledescriptor_59026`、`tmodernwarfaredistancemultiplierrollruledescriptor_59027`；scanner module：`tmodernwarfarescannermoduledescriptor_34426`。别自己编 debug 名。
14. **严格 schema + 稀疏：** 本类只声明 4 个属性，没有 `ControllerName`/List/其它；不要加未声明字段。Float32 存储不精确（0.13333334028720856 等），比较不用 `==`。
15. **小样本/特例不要当模板：** `#52126`（Olifant Mk1A SA，1 单位，OS60 但 interval=8）、`#56407`（MI_8P_KPI，1 单位，两项缺）、`#55628`（2 单位）、`#55837`（2 单位）、`#113842`（2 FakeTarget）。它们是原版特例/特殊对象。
16. **本轮只读，不进游戏。** 当前编辑器只写 `data/editor/project.json` 草稿、不导出 `.ndfbin`；27 条 rule 的结构是确定的，但公式/缺省/描述符语义都要等 VRR-T1…T7。

---

## 8. 证据、复算方法

- **实例/声明**：126,019 个对象中 `TModernWarfareVisibilityRollRule` 27 个；`schema_reference` objects=27。类声明 4 属性；27 个实例字段并集正好这 4 个；无额外字段、无 List/Map、无 `ClassNameForDebug`。✅
- **填充**：`VisibilityRuleDescriptor` 27/27；`DistanceMultiplierRule` 27/27；`TimeBetweenEachIdentifyRoll` 24/27；`IdentifyBaseProbability` 23/27；两项俱全 23/27 条 rule（2,178 单位）。
- **值分布**：base 13 个不同值（详见 §2.1）；time 11 个不同值（1–30 秒，详见 §2.2）；(base,time) 组合 17 种（含 3 条 `(—,—)` 与 1 条 `(—,30)`）。
- **缺省**：base 缺 `#55653`（25 单位，time 30）、`#56407`(1)、`#58907`(23)、`#113842`(2)，共 51 单位；time 缺 `#56407/#58907/#113842`，共 26 单位。缺 base 的 51 单位恰好是货运直升机 25 + Mi-8P KPI 1 + FOB 23 + FakeTarget 2。
- **出边**：27/27 → `#59026`；27/27 → `#59027`；反查 `#59026/#59027` 入边只有 27 条 `VisibilityRuleDescriptor` 与 27 条 `DistanceMultiplierRule`；两者都是全库唯一实例、无其它引用。
- **入边**：逐对象、逐属性（含 List/Map）递归扫描 126,019 个对象：指向 27 条 rule 的引用只有 `TModernWarfareScannerModuleDescriptor.VisibilityRollRule`，27 条边、27 个源模块、27 个目标，入度全 1；无其它类/属性，无孤儿。
- **单位覆盖**：在 4,845 个 `TUniteAuSolDescriptor`/`TUniteDescriptor` 对象中，沿 `Modules` 解析 `TModuleSelector.Default`（ScannerController；selector 的 selection 无 Descriptor）或直挂 scanner module，并映射到 rule；得到 2,229 个不同单位 = **2,204/2,204 TUniteAuSolDescriptor** + **25 TUniteDescriptor**（23 FOB + 2 FakeTarget；全体 `TUniteDescriptor` 2,641 个，其余为导弹等）。selector 路径 2,227 + 直挂 2 = 2,229。
- **共享**：按单位数 630(#47366) > 536(#47381) > 232(#47333) > 157(#55623) > 142(#56844) > 97(#47512) > 96(#47446) > 74(#56936) > 59(#57003) > 38(#55662)；Top10=2,061/2,229=92.5%；Top3=1,398=62.7%；中位 17、均值 82.56；27 条全有 ≥1 单位。完整排序见附录 A。
- **T-34 链**：`Unit_T34_85M #19914 → Modules['Scanner'] → TModuleSelector #20875 → Default #34426 → VisibilityRollRule #47333 (0.13333334/15.0) → #59026 / #59027`；#20875/#34426/#47333 各 232 单位；T-34 的 scanner config #22899 → #36337（OpticalStrength 40, OpticalStrengthAltitude 20, PorteeVision 260000, DetectionTBA 364000）。
- **光学档拟合**：非舰带 OS 1,873 个中 1,872 个符合 base≈OS/300 & interval=ceil(600/OS)（唯一例外 #52126 Olifant Mk1A SA，interval 8 vs 10）；279/279 飞机符合 base=min(1,OSA/500) & interval=900/OSA；25 舰独立；51 无光学特殊 + 1 HEMTT E3 无光学。
- **描述符**：`#59026` 12 个值与 `#59027` 6 个值全部在 §3；均为 1 个实例、12/12 与 6/6 填。
- **编辑器干跑（内存，不写盘）**：在 `import_unit(Model, 'Unit_T34_85M')` 的 Project 上：clone rule #47333→g_vis；set base 0.2/time 10；clone scanner #34426→g_scanner；set VisibilityRollRule `{'$ref':'g_vis'}`；`link Unit_T34_85M ScannerController g_scanner`；`validate` → errors=0（仅原版 GhostManager/Cadavre 两条 warning）。link 后 Scanner 链接的 selection 仍 `[#34410]`，default 变 g_scanner。这证明 §6.2 的命令链与编辑器展开方式一致（未执行游戏）。
- **只读脚本**（都在 `%TEMP%`，未入库）：`visrule_analyze.py`（规则值）、`visrule_usage.py`（入边/单位）、`visrule_optics.py`（光学交叉）、`visrule_hyp.py`（档位拟合）、`visrule_detail.py`（缺省/分类）、`visrule_summary.py`（分布/共享）、`visrule_table.py`（附录表）、`visrule_t34.py`、`visrule_dryrun.py`、`visrule_gen.py`（生成本档案 JSON）。临时输出 `visrule_rules.json`、`visrule_table.json` 可复算。
- **统计口径**：单位 = `TUniteAuSolDescriptor` ∪ `TUniteDescriptor`；只统计通过 `Modules` 能到 scanner module 的对象（`TModuleSelector.Default` 或直挂）。去重后并集 2,229；`TUniteDescriptor` 的 25 个含 23 个 `Building_FOB_*` 与 2 个 FakeTarget。这些口径与旧 `04-move-sense.md` 的 2,229/2,204/26×2 一致。

---

## 9. 待做实验（全部 `not_run`；lead 统一通道）

| ID | 测什么 | 改法 / 对照 | 判定 / 预期 |
|---|---|---|---|
| **VRR-T1** | base 与“观察者方向” | 复制 T-34；clone `#47333`→g_vis，base .1333→1.0（time 仍 15）；clone `#34426`→g_scanner，`set g_scanner VisibilityRollRule '@g_vis'`，`link Unit_T34_85M ScannerController g_scanner`；对照未改 T-34/2S19。让两车只观察、不射击，对同一敌方目标记录“发现→显示具体型号”的时间，≥10 次；可加 base=.5 臂 | 预期 15/1.0=15 s 对 15/.1333≈112.5 s（首掷时刻偏移另计）；.5 臂≈30 s；未改 T-34 仍≈112.5 s。若改动后是“T-34 被敌人识别变快/变慢”而不是“T-34 认别人变快”→ 方向推断反了，必须重写档案 |
| **VRR-T2** | 重试间隔 | clone `#47333`→g_vis2，只把 `TimeBetweenEachIdentifyRoll` 15→1（base 仍 .1333）；同 T1 接回 T-34。测识别延迟 ≥10 次；可加 15→8 臂 | 预期 112.5 s → 7.5 s（15→8 ≈60 s）。完全不变 → interval/链未生效；明显不同 → 另有修正/节流 |
| **VRR-T3** | 0 与缺字段 | A：clone rule 设 base 0；B：clone rule 后 `rm-prop IdentifyBaseProbability`（保留 time 15）；C：原版 .1333。三臂都走 T1 的 scanner clone/link。看：发现即显示型号、仍每 15 s 掷、永远未知？再做 D：原版货运直升机 `#55653`（缺 base/time 30）与有值单位被识别速度的对照 | 若 A、B 都发现即显示型号 → 0=免掷骰/自动成功，缺字段疑同 0；若都永不识别 → 0=关闭识别，与“特殊单位不需识别”一致；若 B≠A → 缺字段有独立默认。Toolkit 只到 “bypass” |
| **VRR-T4** | 共享 12-float 表：距离带 | clone `#47333`→g_vis_d；clone `#59026`→g_vrd、`#59027`→g_dm；g_vis_d 两引用指向副本；g_vrd `ShortDistanceModifier` 1.0→0（或 .1）；scanner 隔离同 T1。对照 5–10% 与 20–50% 有效距离的识别延迟；可加 `MediumDistanceModifier` .1→0 臂 | 若 distanceTerm=modifier、Percent 定带：近距臂加成消失→变慢，中距变化较小；若两距离都无差异→字段名推断错或有效距离定义不同。#59027 的 4× 仍在，两臂同距离比较 |
| **VRR-T5** | 移动项与累积项 | clone rule + `#59026` 副本。A：`MovingTargetModifier` .05→.5，比较静止靶 vs 移动靶；B：`SeveralIdentifyModifier` .05→.5，看多次尝试后成功率/延迟分布（生存曲线） | A：移动靶变快、静止不变→支持“目标移动测试”；只与射手移动有关→主体不同。B：长尾明显缩短→支持 `previousAttempts × modifier`；无变化/只影响首掷→需修公式 |
| **VRR-T6** | 距离倍率 | clone rule（`#59026` 可共享）→g_vis_m；clone `#59027`→g_dm2；g_vis_m 的 DistanceMultiplierRule→g_dm2；`MultiplierAtMinRange` 4→1（Max 仍 1）；scanner 隔离。对照 5–10% 与 70–90% 有效距离；可加 `ProbabilityExponent` 3→1 臂 | 若 DMR 就是 gameMultiplier：近距明显变慢、远距基本不变；指数 3→1 改变曲线弯度。近距无变化 → gameMultiplier 另有来源或插值式不同 |
| **VRR-T7** | 光学档与 rule 是否联动 | 复制 T-34；A：只把 ScannerConfiguration `#36337` 的 OpticalStrength 40→80（不动 rule）；B：同改光学，同时 clone scanner 把 VisibilityRollRule 换成 `#47381`（80 档）。比视野/发现距离与识别延迟 | A 应只扩大发现/光学检出，识别仍 .1333/15；B 才变 .2667/8。若 A 识别也变快 → 光学参与识别（或 rule 只是派生影子），不能靠只改 rule 控制 |

> 本轮未启动游戏、未改 NDF；7 项全未执行。旧 `04-move-sense.md` 的两个实验构想（间隔 15→1、base .133→1/0）分别并入 VRR-T2/T1/T3。

---

## 10. 开放问题（不确定项及已查范围）

1. **精确公式/各项来源**：Toolkit 的 `chance = (base + distanceTerm + experienceTerm + movingTerm + previousAttempts * SeveralIdentifyModifier + recentSightTerm) * gameMultiplier` 是社区文档，非官方、未见反编译。`experienceTerm` 在本类与两个描述符中没有对应字段（士兵经验？Optics？其它？）；`recentSightTerm` 映射哪组字段；乘/加顺序与 clamp 位置未实测。需要 VRR-T1/T4/T5/T6。
2. **`TModernWarfareVisibilityRollRuleDescriptor` 的 12 字段只明确 3 类含义**（MovingTargetModifier、SeveralIdentifyModifier、Short/MediumDistancePercent）。其余 8 个（2 个 distance modifier、Time1–3ForAlreadyIdentifyModifier、IdentifyAgainLessThanTime1–3Modifier）只有名字+值：`<` 还是 `>` 阈值、是否要求先前已识别、Time 单位、距离带开闭区间、modifier 是加项还是倍率，均未证（VRR-T4/T5）。
3. **缺省回退完全未知**：4 条/51 单位缺 base、3 条/26 单位缺 time；这些单位恰好是货运直升机、Mi-8P KPI、FOB、FakeTarget。缺省是 0、另有默认、还是引擎特判“不需/不能识别”？`#55653` 保留 `Time=30`——若 base 缺=0=bypass，time 本应无关，为何还写 30？需 VRR-T3。
4. **`IdentifyBaseProbability` 恰好为 0 的行为**：Toolkit 只说“bypass”，未说立即识别（成功）还是永不识别（关闭）；原版 27 条无 0 值样本。它影响“缺字段疑为 0”的推断（VRR-T3）。
5. **特殊组 #55653/#56407/#58907/#113842**：货运直升机缺 base（time 30）、MI_8P_KPI 与 FOB/FakeTarget 两项都缺。它们是“发现即识别”还是“永远未知”？为何 #55653 单写 time？无社区解释。
6. **距离倍率与有效范围**：`#59027` 的 4.0/1.0/3.0 插值式、距离 `t` 用哪个范围（`PorteeVision`/`DetectionTBA`/`SpecializedDetections`/内部识别范围）均无文档。Toolkit 的 `PorteeIdentification` 在 WGRD 的 `TScannerConfigurationDescriptor` 11 个字段里不存在，可能该文档混入后续作品；需 VRR-T6。
7. **WhileMoving 组**：`MultiplierAtMinRangeWhileMoving` 4.0、`AtMaxRangeWhileMoving` 1.0、`ProbabilityExponentWhileMoving` 3.0 与原版静止组完全相同；无法判断谁移动时启用、是否真被读取；`MovingTargetModifier` 按 Toolkit 是“目标移动测试通过”的加项，二者是否同一分支未知。
8. **规则归属（观察者 vs 目标）**：强证据是它挂在观察者的 `TModernWarfareScannerModuleDescriptor` 上，且按观察者 `OpticalStrength` 档位分组；但尚无实机验证“改某单位的 rule 只改它认别人、不改别人认它”（VRR-T1 可证伪）。若要做正式文档/编辑器提示，仍应保留“观察者”结论的证据标签。
9. **光学档→rule 的生成规律**：非舰带 OS 的 1,873 个单位中 1,872 个符合 base≈OS/300、interval=ceil(600/OS)（唯一例外 Olifant Mk1A SA 的 #52126：OS60 但 interval 8）；279/279 飞机符合 base=min(1,OSA/500)、interval=900/OSA；25 舰船不用光学梯。这是有意的策划配方还是巧合？为何 SA/意大利有 .13/.27/.57 舍入与 Olifant 例外？为何舰船独立？均无文档。
10. **OpticalStrength 是否运行时参与识别**：NDF 上 rule 与 scanner config 是独立对象；若引擎还从 Optics/老兵/经验计算 `experienceTerm`，改 OpticalStrength 可能间接影响识别（VRR-T7）。
11. **识别/发现的触发语义**：是否每次到间隔就对当前被发现的每个目标逐个掷？离开 LOS 再回来是否重置 `previousAttempts` 或 again 计时？多个观察者是否各自用各自 rule 掷？`already identify` 阈值从何时起算？均无数据/文档。
12. **资料缺口**：对 `IdentifyAgainLessThanTime1Modifier`、`SeveralIdentifyModifier`、`TModernWarfareVisibilityRollRuleDescriptor`、`VisibilityRollRule` 的公开搜索（含 GitHub/grep.app 尝试）除 WGRD Mod Toolkit 文档外无更细来源；grep.app 限流未取到。2016 ResidentMario 手册只确认 Scanner→VisibilityRollRule 的结构/共享效应、无公式；WARNO 数据字典只是 Guess 且把字段写在 Unit Descriptor 上，不能当 WGRD 语义。未能独立验证社区来源权威性。

---

## 11. 来源

**本项目数据与笔记（本地）**
- `data/ndf/everything.ndfbin` + `core/ndf_explore.py`、`core/nest_graph.py`、`core/unit_model.py`：本轮 `%TEMP%` 只读重算（27 实例、值分布/缺省、27 入边、2,229 单位、共享、光学档拟合；`import_unit` 内存 dry-run）。
- `data/reports/schema_reference.json` → `TModernWarfareVisibilityRollRule`（objects=27；4 props；used 27/27/24/23）、`TModernWarfareScannerModuleDescriptor`、`TModernWarfareVisibilityRollRuleDescriptor`、`TModernWarfareDistanceMultiplierRollRuleDescriptor`。
- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/04-move-sense.md` §TModernWarfareVisibilityRollRule、§Scanner、§两个描述符（旧浅层参考；本轮重算并补正 `Scanner` 键名、光学档规律、缺省集、使用数）；`docs/modules/00-overview.md` §移动/感知链；`docs/modules/NEEDS_USER.md` #7。
- `docs/UNIT_AUTHORING_GUIDE.md` §1.2–1.4、§3（Scanner/ScannerController）、§4.4（clone-module/set/link 语法）；`docs/NDF_DATA_GRAMMAR.md` §1.3–1.4、§5.2；`docs/UNIT_SCHEMA.md`（27/4、Scanner 27/3、VisibilityRuleDescriptor 1/12、DistanceMultiplierRollRuleDescriptor 1/6）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` § “Identification rule and band tables”（chance 公式、base/retry、MovingTargetModifier、SeveralIdentifyModifier、Short/MediumDistancePercent、0→bypass、PorteeIdentification）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md`（Unset ≠ 0/false；删除字段 ≠ 清零）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §6（VisibilityRollRule：`IdentifyBaseProbability 0.2667`、每 8 秒一次、`DistanceMultiplierRule`）。
- `archive/shelved/docs/FIELD_GLOSSARY.md`（字段直译、0–1、秒、#59027）、`archive/shelved/docs/NEEDS_USER.md` #7。

**社区/外部（按本轮查阅方式）**
- [Wargame: Red Dragon Internal Mechanics Manual（Resident Mario，2016）](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex) — `TScannerModuleDescriptor` 一节：含 `TModernWarfareVisibilityRollRule` 子表与两个 Descriptor 依赖；“a relatively small number of tables of the latter two types ultimately control large swatches of unit vision ranges”；**无公式**。本轮抓到全文并查阅。
- [Pijove, Suppression of Enemy Air Defences（2022）](https://intrepidtoad.com/pijove/articles/SEAD.html) — Recon stats 的三个联动值：OpticalStrengthAir {150,300,450} ↔ IdentifyBaseProbability {0.3,0.6,0.9} ↔ TimeBetweenEachIdentifyRoll {6,3,2}；与本次拟合的飞机档位完全一致。本轮抓到全文并查阅。
- [WARNO Data Dictionary（dreamfarer/WARNO-DATA wiki 镜像）](https://github-wiki-see.page/m/dreamfarer/WARNO-DATA/wiki/Data-Dictionary) — 仅 Guess（“prob. uniquely identified”“time in-between trying”），且把字段列在 Unit Descriptor；WARNO 资料，**不能**当 WGRD 语义/归属依据。
- 查过但没找到更多：公开搜索 `IdentifyAgainLessThanTime1Modifier`、`SeveralIdentifyModifier`、`TModernWarfareVisibilityRollRuleDescriptor`、`VisibilityRollRule`（Google/Bing 型检索、GitHub/grep.app 尝试）除 WGRD Mod Toolkit 文档外无详情；grep.app 限流/连接失败。2016 手册与 WARNO 字典都被看过，未含所需公式。

---

## 附录 A · 27 条规则速查（按单位数降序）

| 名次 | 规则 | base | 间隔 s | scanner 模块 | selector | 单位 | 光学（OS / OSA） | 例子 |
|---:|---:|---:|---:|---:|---:|---:|---|---|
| 1 | #47366 | 0.2 | 10 | #34445 | #20896 | 630 | OS 60×630；OSA 250×101, 120×57, 10×1, 20×287, 40×182, 80×2 | 2K12_Kub、2K22M_Tunguska_M、2K22_Tunguska、9K33M3_Romb |
| 2 | #47381 | 0.266667 | 8 | #34472 | #20925 | 536 | OS 80×536；OSA 40×359, 20×122, 80×54, 250×1 | 2S15_Norov、2eme_REP、75_Highlanders、90_Motorstrelki |
| 3 | #47333 | 0.133333 | 15 | #34426 | #20875 | 232 | OS 40×232；OSA 10×201, 20×24, 40×7 | T34_85M、2S19_MstaS、152mm_SpGH_Dana、2S1_Gvozdika |
| 4 | #55623 | 0.2 | 10 | #43705 | #30804 | 157 | OS 60×156；OSA 80×146, 170×10 | A109_CM_ITOW_ITA、AB204B_NL、AH1_Cobra、AH1_Cobra_Sidewinder |
| 5 | #56844 | 0.3 | 6 | #45203 | #32306 | 142 | OSA 150×142 | A10_Thunderbolt_II、A37B_ROK、A4K_Kahu_ANZ、A4K_Skyhawk_ANZ |
| 6 | #47512 | 0.4 | 5 | #34660 | #21120 | 97 | OS 120×97；OSA 40×76, 20×11, 80×4, 120×3, 250×2, 160×1 | AMX13_FL12_NL、AMX_10_RC、AMX_13_90、ASLAV25_ANZ |
| 7 | #47446 | 0.566667 | 4 | #34560 | #21017 | 96 | OS 170×96；OSA 40×90, 80×3, 120×3 | 2eme_REP_FAMAS、ANZ_NZSAS、ANZ_Scouts、ATGM_Dragon_II |
| 8 | #56936 | 0.6 | 3 | #45315 | #32417 | 74 | OSA 300×74 | AV8B_Harrier_II、AV_8B_Harrier_ITA、CF18_ASW、CF18_Hornet |
| 9 | #57003 | 0.9 | 2 | #45384 | #32485 | 59 | OSA 450×59 | CF18、Carver_SA、Cheetah_C_SA、Eurofighter_Typhoon_UK |
| 10 | #55662 | 0.566667 | 4 | #43770 | #30871 | 38 | OS 170×38；OSA 170×38 | AB206_ITA、AS350B_A22_Squirrel_ANZ、AS350_NOR、Alouette_III |
| 11 | #55653 | — | 30 | #43750 | #30852 | 25 | — | AB204B_Cargo_NL、AS332_NOR、AS532_Cougar_NL、CH147 |
| 12 | #58907 | — | — | #47207 | #34312 | 23 | — | Building_FOB_ANZ、Building_FOB_CAN、Building_FOB_CHINE、Building_FOB_CZ |
| 13 | #55285 | 0.2 | 7 | #43397 | #30492 | 22 | OS 80×4, 220×2, 120×9, 60×4, 170×3；OSA 40×12, 250×1, 20×4, 80×1, 160×1, 120×3 | Chamsuri、Combat_Boat、Donghae、Fremantle |
| 14 | #47760 | 0.733333 | 3 | #34983 | #21467 | 17 | OS 220×17；OSA 40×17 | ASLAV_S_ANZ、AufkPz_BRM1、BRM1、BRM1K |
| 15 | #55642 | 0.266667 | 8 | #43731 | #30832 | 17 | OS 80×17；OSA 170×7, 80×10 | A129_Mangusta_CBT_ITA、A129_Mangusta_ITA、AH64_Apache、AH64_Escort_NL |
| 16 | #55666 | 0.733333 | 3 | #43778 | #30879 | 15 | OS 220×15；OSA 170×15 | AB212_Heligulfo_ITA、AH64D_Longbow、Gazelle_AH1、Gazelle_AH1_SNEB |
| 17 | #47875 | 0.27 | 8 | #35124 | #21623 | 14 | OS 80×14；OSA 40×9, 20×5 | B1_Centauro_ITA、Buffalos_85_SA、Buffalos_SA、Buffel_CMD_SA |
| 18 | #48359 | 0.13 | 15 | #35748 | #22251 | 8 | OS 40×8；OSA 10×8 | Bateleur_SA、G6_Renoster_SA、Ratel_120mm_SA、Ratel_81mm_SA |
| 19 | #47714 | 0.57 | 4 | #34922 | #21406 | 6 | OS 170×6；OSA 40×6 | AR76_Carabineri_ITA、AR76_reco_ITA、B1_Centauro_reco_ITA、ITA_Bersaglieri |
| 20 | #55709 | 0.4 | 5 | #43821 | #30922 | 6 | OS 120×6；OSA 120×6 | AH1J_US、Alouette_XH1_Alpha_SA、HI45_Hera_2、MD_500_Scout |
| 21 | #57257 | 1 | 1 | #45647 | #32748 | 4 | OSA 900×4 | F14_Tomcat、F14_Tomcat_Army、Mig31M_Foxhound、Mig31_Foxhound |
| 22 | #55438 | 0.3 | 6 | #43537 | #30636 | 3 | OS 120×3；OSA 160×1, 40×2 | Oliver_Hazard_Perry、Pohang、Tarantul_III |
| 23 | #55628 | 0.57 | 4 | #43713 | #30814 | 2 | OS 170×2；OSA 170×2 | A109_EOA_1_ITA、A109_EOA_2_ITA |
| 24 | #55837 | 0.27 | 8 | #43993 | #31096 | 2 | OS 80×2；OSA 80×1, 170×1 | Atlas_XTP1_Beta_90_SA、Atlas_XTP1_Beta_SA |
| 25 | #113842 | — | — | #113841 | 直挂×2 | 2 | — | FakeTargetInGeoDB、FakeTargetForShowRoom |
| 26 | #52126 | 0.2 | 8 | #39942 | #26791 | 1 | OS 60×1；OSA 20×1 | Olifant_Mk1A_SA |
| 27 | #56407 | — | — | #44680 | #31783 | 1 | — | MI_8P_KPI |

> 单位数合计 2,229；全部 27 条都有 ≥1 单位。“—”=字段未写（不是 0）。`selector` 列为 `TModuleSelector` 的 id；“直挂×2”=不经 selector，由 FakeTarget 两单位直挂。例子只列前 4 个（#47333 特意列 T-34）。完整字段 `unit_classes` / `ground_optics` / `air_optics` 见 JSON `rule_table`。
