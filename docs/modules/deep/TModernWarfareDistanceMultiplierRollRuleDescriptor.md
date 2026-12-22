# TModernWarfareDistanceMultiplierRollRuleDescriptor — 现代战争·距离倍率判定规则描述符（识别概率的距离曲线）深度档案

> 类 `TModernWarfareDistanceMultiplierRollRuleDescriptor` · **1 实例 #59027** · **6 个声明属性（全 Float32）** · **27 条 rule / 27 个 scanner 模块 / 2,229 个单位** · 状态 `needs_test`（静态深挖完成；5 条实机实验 DMR-T1…T5 待 lead 统一通道） · 总体置信度：**推测**（结构 / 值 / 引用 / 覆盖 = 确定；字段语义和公式 = 推测 / 未证）。
> 数据：`data/ndf/everything.ndfbin`（原版）2026-12-21 只读重算；T-34 链用 `Unit_T34_85M #19914`。
> 机读档案：`data/modules/deep/TModernWarfareDistanceMultiplierRollRuleDescriptor.json`（本文是它的展开版，数字同源；27 条 rule 见附录 A）。

**图例：** ✅ = 本轮从 NDF 直接统计；🟡 = 社区文档（非官方，可能过时）；❓ = 未验证/推断；`—` = 字段未写（**不是 0**）。

---

## 0. 核心结论（TL;DR）

1. **它是什么：** 识别掷骰的「距离 → 概率倍率」曲线，6 个 Float32。近端 `MultiplierAtMinRange=4.0`（×4）、远端 `MultiplierAtMaxRange=1.0`（×1）、中间由 `ProbabilityExponent=3.0` 的幂指数过渡（具体插值式未证）；另有一组 `*WhileMoving` / `ProbabilityExponentWhileMoving` 原版逐值相同（4.0/1.0/3.0）。✅ 值；❓ 语义。
2. **全库唯一实例 `#59027`**，无 `ClassNameForDebug`，6/6 字段都有值，无 List/Map、无出边（6 个 Float32 叶子）。类声明 6 个属性 id 1063–1068，对象属性集合与声明完全一致。✅
3. **27/27 条 `TModernWarfareVisibilityRollRule` 的 `DistanceMultiplierRule` 都指它**；同一批 27 条 rule 的 `VisibilityRuleDescriptor` 也全都指 `#59026`（12 float）。`#59026` 与 `#59027` 对象 id 相邻（59026→59027）、互不引用，是**并列的两个全局共享描述符**。全库对 `#59027` 的入边恰好 27 条，全部来自这一个属性。✅
4. **覆盖 2,229 个单位**：27 条 rule ↔ 27 个 `TModernWarfareScannerModuleDescriptor.VisibilityRollRule`（1:1）→ 2,204 个 `TUniteAuSolDescriptor`（全部）+ 25 个 `TUniteDescriptor`（23 个 FOB + 2 个 FakeTarget）。**每一个带 scanner 的单位都间接使用 #59027，没有例外**；27 条 rule 没有一条指别的距离描述符。✅
5. **T-34 链：** `Unit_T34_85M #19914 → Modules['Scanner'] → TModuleSelector #20875 → Default #34426 → VisibilityRollRule #47333（base 0.13333334 / time 15s）→ DistanceMultiplierRule #59027`。`#20875/#34426/#47333` 各被 232 单位共用；`#59027` 被 2,229 单位共用。✅
6. **为什么只有 1 个：** 27/27 全指同一对象、6 个值简单通用且不随光学/兵种/国家变化（对比 rule 的 base/time 分 13/11 种值）、与 #59026 同批相邻生成、没有孤儿或第二实例、WhileMoving 三值也与静止组全同——**数据像「全库一刀切的全局常量（或未分化的默认值）」**；无法从静态数据证明是刻意设计还是占位，也证不了未来会不会分化。✅ 事实 / ❓ 意图。
7. **它不是发现距离、不是隐蔽、不是命中率。** 发现/视野由 `TScannerConfigurationDescriptor`（PorteeVision / DetectionTBA / SpecializedDetections / OpticalStrength…）与 `TVisibilityModuleDescriptor`（UnitStealthBonus）管；命中率在 `TModernWarfareHitRollRule`。本类只在「已发现 → 能否认出型号」的识别掷骰链上。✅ 结构。
8. **公式没有出处：** WGRD Mod Toolkit 的识别公式 `chance=(base+distanceTerm+experienceTerm+movingTerm+previousAttempts*SeveralIdentifyModifier+recentSightTerm)*gameMultiplier` 里**没有出现**这 6 个字段（Toolkit 全文甚至没提 `DistanceMultiplierRule`）；社区没有任何本类说明；EXE 只有 RTTI 类名/属性 traits，没有公式。**「近 4× 远 1× 指数 3」只是字段名的字面读法**；插值式、t 的归一化范围、乘在哪一项、WhileMoving 指谁移动，全部待 DMR-T1…T5。🟡 / ❓

---

## 1. 它在单位链的哪里、数据长什么样

```text
TUniteAuSolDescriptor  Unit_T34_85M #19914
 └ Modules["Scanner"] → TModuleSelector #20875（ControllerName="ScannerController"）
     └ Default → TModernWarfareScannerModuleDescriptor #34426
         └ VisibilityRollRule → TModernWarfareVisibilityRollRule #47333
             ├ IdentifyBaseProbability        = 0.13333334
             ├ TimeBetweenEachIdentifyRoll    = 15.0 秒
             ├ VisibilityRuleDescriptor       → TModernWarfareVisibilityRollRuleDescriptor #59026（12 float）
             └ DistanceMultiplierRule          → TModernWarfareDistanceMultiplierRollRuleDescriptor #59027（6 float，本类）
```

- **类/实例（✅）**：375 个类里本类索引 173（0-based）；全库 126,019 个对象中本类 **1 个实例 = #59027**。`schema_reference.json` 也报 objects=1、6 props、每个 used/total/fill 都 = 1/1/1.0。
- **对象形状（✅）**：#59027 有 6 个属性、全部 Float32、全有值；无 `ClassNameForDebug`、无 List/Map、无 `_ShortDatabaseName`、无任何 ObjectReference 出边。
- **声明的属性（✅）**：类声明 6 个属性、id 1063–1068，声明顺序为 `MultiplierAtMaxRange` → `MultiplierAtMinRange` → `ProbabilityExponent` → `MultiplierAtMaxRangeWhileMoving` → `MultiplierAtMinRangeWhileMoving` → `ProbabilityExponentWhileMoving`（`schema_reference.json` 按字母序展示，字段相同）。对象属性集与声明集完全一致（6/6）。

### 1.1 声明属性与 #59027 全值

| prop id | 字段 | 组 | `#59027` 值 | Float32 位模式 |
|---:|---|---|---:|---|
| 1063 | `MultiplierAtMaxRange` | 静止（默认）组 | **1.0** | `0x3f800000` |
| 1064 | `MultiplierAtMinRange` | 静止（默认）组 | **4.0** | `0x40800000` |
| 1065 | `ProbabilityExponent` | 静止（默认）组 | **3.0** | `0x40400000` |
| 1066 | `MultiplierAtMaxRangeWhileMoving` | WhileMoving 组 | **1.0** | `0x3f800000` |
| 1067 | `MultiplierAtMinRangeWhileMoving` | WhileMoving 组 | **4.0** | `0x40800000` |
| 1068 | `ProbabilityExponentWhileMoving` | WhileMoving 组 | **3.0** | `0x40400000` |

> `schema_reference.json` 的 `meaning`（「倍率最大范围（直译）」等）与旧 `archive/shelved/docs/FIELD_GLOSSARY.md`、bigmek `field_docs.json` 都是机翻/字面翻译，**不能当语义证据**。本档案的语义只基于字段名 + 结构 + 引用关系。

### 1.2 27 条 rule 全部共享，27 个 scanner 模块 → 2,229 单位

- **入边（✅）**：全库 126,019 个对象逐属性递归 walk（含 List/Map 内部），指向 #59027 的引用**恰好 27 条**，全部来自 `TModernWarfareVisibilityRollRule.DistanceMultiplierRule`；27 条 rule 是：
  `47333, 47366, 47381, 47446, 47512, 47714, 47760, 47875, 48359, 52126, 55285, 55438, 55623, 55628, 55642, 55653, 55662, 55666, 55709, 55837, 56407, 56844, 56936, 57003, 57257, 58907, 113842`。
  没有别的类、别的属性引用它；27 条 rule 每条只有这一个 `DistanceMultiplierRule` 值，且没有第二条指向别处的。
- **#59026 的同一批引用者（✅）**：这 27 条 rule 的 `VisibilityRuleDescriptor` 也 27/27 指 #59026；对 #59026 的全库入边也只有 27 条、源 rule 集合与上表逐一相同。两描述符**互不引用**，都是叶子。
- **scanner 与单位（✅）**：27 条 rule 被 27 个 `TModernWarfareScannerModuleDescriptor.VisibilityRollRule` 1:1 引用 → 覆盖 **2,229 个不同单位** = 2,204 个 `TUniteAuSolDescriptor`（该类 2,204/2,204 全部）+ 25 个 `TUniteDescriptor`（23 个 `Building_FOB_*` + `FakeTargetInGeoDB #114260`、`FakeTargetForShowRoom #115169`）。每个 scanner 模块都已绑定 rule（无缺 rule 的模块）；每个 rule 至少 1 个单位（无孤儿）。
- **使用量（按 rule 覆盖单位数，和 = 2,229）**：630 `#47366` > 536 `#47381` > 232 `#47333`（T-34）> 157 `#55623` > 142 `#56844` > 97 `#47512` > 96 `#47446` > 74 `#56936` > 59 `#57003` > 38 `#55662` > 25 `#55653` > 23 `#58907` > 22 `#55285` > 17 `#47760`、`#55642` > 15 `#55666` > 14 `#47875` > 8 `#48359` > 6 `#47714`、`#55709` > 4 `#57257` > 3 `#55438` > 2 `#55628`、`#55837`、`#113842` > 1 `#52126`、`#56407`。完整表见附录 A。
- **T-34（✅）**：`#19914 → #20875 → #34426 → #47333 → {base 0.13333334, time 15.0, VisibilityRuleDescriptor #59026, DistanceMultiplierRule #59027}`。`#20875/#34426/#47333` 各 232 单位；#59027 是 2,229 单位。不要因为走的是 T-34 就以为这个描述符是「T-34 的」——它是全库的。

### 1.3 与 `TModernWarfareVisibilityRollRuleDescriptor #59026` 的关系

同一批 27 条 rule 同时引用两个描述符；**一个管「距离带/时间/移动/累积尝试」的修正量（#59026，12 float），一个管「距离 → 概率倍率曲线」（#59027，6 float）**——这是按字段名的分工读法，二者组合公式未证。✅ 结构：同级、并列、无互相引用；id 相邻（#59026 紧挨 #59027），都没有调试名，像同批生成的一对。

`#59026` 全值（本轮从二进制复核，12/12 填；供对照）：

| 组 | 字段 = 值 |
|---|---|
| 距离带边界 | `ShortDistancePercent` 0.1；`MediumDistancePercent` 0.5 |
| 距离带修正 | `ShortDistanceModifier` 1.0；`MediumDistanceModifier` 0.1 |
| 已识别后时间阈值 | `Time1ForAlreadyIdentifyModifier` 10.0；`Time2...` 20.0；`Time3...` 30.0 |
| 短时再识别修正 | `IdentifyAgainLessThanTime1Modifier` 0.3；`...2...` 0.2；`...3...` 0.1 |
| 移动目标加项 | `MovingTargetModifier` 0.05 |
| 多次尝试加项 | `SeveralIdentifyModifier` 0.05 |

> Toolkit 对 #59026 的部分字段给了语义（MovingTargetModifier = 目标移动测试通过时的加项；SeveralIdentifyModifier = 每次先前尝试的加项；Short/MediumDistancePercent = 距离带边界占有效距离的比例），但仍未说它与 #59027 如何合成；#59026 的详细档案在本轮目标之外（尚无独立深度档案）。不要把 #59026 的 1.0/0.1「Modifier」与本类的 4.0/1.0「Multiplier」混为同一组字段。

### 1.4 为什么只有 1 个实例

**数据事实（✅）：**

1. 27/27 条 rule 全指 #59027；没有任何一条 rule 有自己的距离描述符副本，也没有第二个目标。
2. 6 个值都是简单小整数 4 / 1 / 3，不随光学档、单位类型或国家变化；而 rule 的 `IdentifyBaseProbability` 有 13 个不同值、间隔有 11 个不同值，且按观察者光学档分档（T-34 的 40 档 #47333 vs 60 档 #47366 等）。
3. 同类 `TModernWarfareVisibilityRollRuleDescriptor #59026` 也是全库唯一；两对象 id 相邻（59026 → 59027），都没有 `ClassNameForDebug`，像数据烘焙时成对生成的两个全局常量。
4. 没有孤儿实例、没有第二个同类对象、没有近似类可参照（类名含 Multiplier / RollRuleDescriptor 的只有 `TPathAndArrowSizeMultiplierHelper`、`TModernWarfareVisibilityRollRuleDescriptor` 和本类）。全库也只有本类声明 `ProbabilityExponent*`。
5. `WhileMoving` 组的三个值也与静止组逐值相同——像「另一条分支的曲线，但从来没被填成不同值」（也可能只是默认占位）。

**推断（❓）：** 作者把「识别概率随距离的变化曲线」当成全库统一的全局常量（默认恒定、与观察者光学档无关）；没有按 rule、单位、国家特化。**不能**从静态数据区分「刻意统一」与「尚未分化/默认占位」，也不能据「只有 1 个」断定运行时不存在按单位覆盖的隐藏路径。schema 本身允许多实例（对象引用可指多个），只是原版数据只有 1 个。

---

## 2. 六个字段逐个说

> 共同点：都是 Float32、无量纲；原版 6/6 有值；全库只有 #59027 这 1 组值，没有第二组可比较。改法都要先 clone 描述符并让 rule 的 `DistanceMultiplierRule` 指向副本（见 §4）。

### 2.1 静止（默认）组

#### `MultiplierAtMinRange` — 4.0（prop 1064）

- **字面/结构（推测）：** 距离倍率曲线在「最近端」的取值；4.0 读作**最近距离处 ×4**。它是**概率倍率**，不是距离（米）、不是范围。是否「最近端 = 0 m / 紧贴」、是否与 #59026 的距离带边界（Short 0.1 / Medium 0.5）配合，未证。
- **典型：** 1/1 填；唯一值 4.0。
- **改法/坑：** 写无单位 float（4.0，不是 400/4%/400%）；设 1.0 可以测「近端加成消失」。**不要原地改**（27 条 rule、2,229 单位一起变）。若倍率乘在 chance 上并 clamp 到 [0,1]，对 base 高的 rule 近端加成可能饱和（见 §5）。

#### `MultiplierAtMaxRange` — 1.0（prop 1063）

- **字面/结构（推测）：** 「最远端」（有效范围的最大距离）处的倍率；1.0 = ×1（中性）。与 Min=4.0 一起是曲线的两个端点。它不把识别范围延长；超出范围时会怎样（clamp 到 1.0？不再掷骰？）未知。
- **典型：** 1/1 填；唯一值 1.0；WhileMoving 组也是 1.0。
- **改法/坑：** 写 float；1.0 中性。Min/Max 都设 1.0 可做「无距离加成」对照；极端值（0、负、>1）的截断/反号行为未测。

#### `ProbabilityExponent` — 3.0（prop 1065）

- **字面/结构（推测）：** 距离→概率曲线的幂指数（无量纲）；原版 3.0。**名字只证明「它是指数」，不能证明公式。** 若按候选 A（`m=1+3(1−t)^3`）理解，越大越偏近距；按候选 B（`m=4−3t^3`）则越大越偏远端；也可能是对概率本身取幂（见 §3.3）。全库只有本类声明这个字段名（没有其它类的 "ProbabilityExponent" 或类似指数可供参照）。
- **典型：** 1/1 填；唯一值 3.0。
- **改法/坑：** 写 float；若公式是幂插值，1.0 退化为线性/一次方，0.5 与 2.0 改变弯度；0、负数、极大值在 `pow` 下可能未定义/NaN/反号，未测。改后要在 ≥3 个距离上采样，不能只看端点（端点由 Min/Max 决定）。

### 2.2 WhileMoving 组

| 字段 | 值 | 与静止组的差 |
|---|---:|---|
| `MultiplierAtMinRangeWhileMoving`（1067） | 4.0 | 同 `MultiplierAtMinRange` |
| `MultiplierAtMaxRangeWhileMoving`（1066） | 1.0 | 同 `MultiplierAtMaxRange` |
| `ProbabilityExponentWhileMoving`（1068） | 3.0 | 同 `ProbabilityExponent` |

- **字面/结构（❓ 不确定）：** 名叫「WhileMoving」，应是「移动时」的另一条距离曲线；原版与静止组**逐值完全相同**，所以静态数据无法分辨①何时切换到它；②谁算「移动」（观察者、目标、双方，还是任一）；③这 3 个字段是否真的被读取。
- **不要想当然：** #59026 的 `MovingTargetModifier`（0.05）才是 Toolkit 明确说「目标移动测试通过时」的加项；`WhileMoving` 未必是同一个开关，也可能是射手移动分支或根本没启用。要测只能把它们改成明显不同的值再做四臂对照（DMR-T3）。
- **典型：** 1/1 填；唯一值 4.0 / 1.0 / 3.0。
- **改法/坑：** 无量纲 float。先 DMR-T3 再谈效果；原版值没有直接可比的差异。

---

## 3. 和 Toolkit 识别公式、社区资料、EXE 线索

### 3.1 Toolkit 的公式原文（🟡 社区口径）

`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` 第 59–76 行「Identification rule and band tables」：

```text
chance = (base + distanceTerm + experienceTerm + movingTerm
        + previousAttempts * SeveralIdentifyModifier + recentSightTerm)
         * gameMultiplier
success = clamp(chance, 0, 1) > randomDraw
```

同节列出的字段只有 `IdentifyBaseProbability`（base term）、`TimeBetweenEachIdentifyRoll`（重试间隔；随机重试要 > 约 0.0001）、`MovingTargetModifier`（目标移动测试通过时的加项）、`SeveralIdentifyModifier`（每次先前尝试的加项）、`ShortDistancePercent` / `MediumDistancePercent`（距离带边界，占有效距离的比例）；并说「恰好 0 的 `IdentifyBaseProbability` 绕过识别掷骰」。

**它没有说：** `distanceTerm` / `experienceTerm` / `gameMultiplier` 的公式或来源，也没出现本类的任何字段名。对 Toolkit 全目录 grep `MultiplierAtMinRange|MultiplierAtMaxRange|ProbabilityExponent|DistanceMultiplierRule` = **0 命中**。所以「#59027 就是 gameMultiplier」只是猜测（DMR-T1/T2/T5 要验）。

### 3.2 本类可能接在公式的哪里（全部是假设，未证）

| 假设 | 内容 | 留意的证据 / 反证 |
|---|---|---|
| **H1** | `m(t)` 乘在整条 `(base + …)` 求和之后（即 `gameMultiplier` 或等价最后一步），再 clamp | 最常见「距离倍率」读法；若如此，近端 ×4 对所有项一起放大；高 base 容易饱和 |
| **H2** | 只乘 base（如 `distanceTerm = base*(m−1)`，等价于 `base*m + 其余`） | 与 Toolkit 公式的加法结构相容；需 DMR-T5 区分 |
| **H3** | 进入 `distanceTerm`，或与 #59026 的 Short/MediumDistanceModifier、Short/MediumDistancePercent 组合 | #59026 已经有一套「距离带修正」；两套如何叠加（相加？相乘？二选一？）无文档 |
| **H4** | 公式根本没用这 6 个字段（残留/未启用），或只用了 Min/Max 不用 Exponent | WhileMoving 三值与静止组全同、无任何社区说明，不能排除；若 DMR-T1 改端点也完全无效果，要考虑它 |

`t` 的归一化范围也同样未知：可能是观察者 `TScannerConfigurationDescriptor` 的 `PorteeVision`（T-34 260000→3500 m）、`DetectionTBA`（364000→4900 m）、`PorteeVisionTBA`、`SpecializedDetections[4]`（416000→5600 m）或 `[6]`（1040000→14000 m），也可能是别的最大范围/常量。Toolkit 提到的 `PorteeIdentification` 在本库 `TScannerConfigurationDescriptor` 的 11 个字段里**不存在**（详见 `TScannerConfigurationDescriptor` 的深度档案）。所以连「3500 m 处 = 1×」这种算数目前都不能当真（DMR-T4）。

### 3.3 候选曲线形状（全部是候选，不是公式）

设 `t ∈ [0,1]` 为归一化距离（0 = 最近端、1 = 最远端）；原版 `Min=4.0, Max=1.0, Exponent=3.0`。仅为了给 DMR-T2 一个可判方向：

| t | A: `1+3(1−t)^3`（从近端衰减型） | B: `4−3t^3`（向远端衰减型） | C: 线性 `4−3t` | D: 几何 `4^(1−t)` |
|---:|---:|---:|---:|---:|
| 0 | 4.000 | 4.000 | 4.000 | 4.000 |
| 0.10 | 3.187 | 3.997 | 3.700 | 3.482 |
| 0.25 | 2.266 | 3.953 | 3.250 | 2.828 |
| 0.50 | 1.375 | 3.625 | 2.500 | 2.000 |
| 0.75 | 1.047 | 2.734 | 1.750 | 1.414 |
| 0.90 | 1.003 | 1.813 | 1.300 | 1.149 |
| 1 | 1.000 | 1.000 | 1.000 | 1.000 |

- **A 与 B 的差别巨大**（t=0.5：1.375 vs 3.625）。DMR-T2 把 `ProbabilityExponent` 从 3.0 改 1.0：A 下中段倍率 1.375→2.5（识别变快），B 下 3.625→2.5（识别变慢）——**延迟变化的方向能区分 A/B**；如果中段完全不变，则指数可能作用在概率本身、公式不是这种幂插值、或字段未读取。
- 另有可能 `ProbabilityExponent` 是对概率本身取幂（`chance^e`），此时端点 `MultiplierAt*` 如何同时使用更不清楚；只是待排除的备选。
- **量级示意（仅给实验设计参考，不是预测）：** 若只保留 T-34 的 base=0.1333、忽略其它项、把 `m(t)` 直接乘在 chance 上，则候选 A 在 t=0.10/0.50/0.90 的首掷成功率名义约 42.5% / 18.3% / 13.4%，按 15 s 一次独立重试的期望时间（首掷在发现时，`(1/p−1)×15s`）约 20 / 67 / 97 s；候选 B 下约 53.3% / 48.3% / 24.2% → 约 13 / 16 / 47 s。原版未改时（忽略其它项）名义约 112.5 s。这些只是量级参考。

### 3.4 社区资料怎么说（🟡）

| 来源 | 对本类 / 识别公式的说法 |
|---|---|
| **WGRD Mod Toolkit** `parameters/movement-sensors.md`（本地 archive，L59–76） | 有识别 chance 公式与 base/retry/MovingTargetModifier/SeveralIdentifyModifier/Short·MediumDistancePercent；**不提本类 6 字段，也不提 DistanceMultiplierRule**。全文 grep = 0。 |
| **rd_mod** `development/docs/DATA_MODEL.md:200` | 仅一行：`VisibilityRollRule` 判定 = `IdentifyBaseProbability` 0.2667、每 8 秒一次、`DistanceMultiplierRule`；无公式。`modern data/SENSOR_MODEL.md` 只讲光学/隐蔽/识别 0.2667+8 秒基线。 |
| **rd_mod WSD 文本导出**（11 个 `.unit.wsd`） | 例：`.../ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd:1089–1096`，`DistanceMultiplierRule : t09 = @object_186 TModernWarfareDistanceMultiplierRollRuleDescriptor ( MultiplierAtMaxRange : t05 = 1.0; MultiplierAtMinRange : t05 = 4.0; ProbabilityExponent : t05 = 3.0; MultiplierAtMaxRangeWhileMoving : t05 = 1.0; MultiplierAtMinRangeWhileMoving : t05 = 4.0; ProbabilityExponentWhileMoving : t05 = 3.0 )`。11 个样本全同值；是类型（t05=Float32、t09=ObjectReference）旁证，无解释。 |
| **bigmek / 旧字段表** `FIELD_GLOSSARY.md:30,44–49`、`field_docs.json:3138–3175` | 只有字面机翻：「最小距离倍率 4.0」「最大距离倍率 1.0」「概率指数 3.0」「移动·…」。不是公式。 |
| **ResidentMario/wargame-data README §Vision** | 明说「**Not much is known about the mechanics of vision**」；`IdentifyBaseProbability`、`TimeBetweenEachIdentifyRoll` 都标 Unknown。无距离倍率字段。 |
| **WARNO-DATA Data-Dictionary**（WARNO 是后继作） | 同名字段 `IdentifyBaseProbability` / `TimeBetweenEachIdentifyRoll` 只有 **Guess** 级解释；没有距离倍率六字段。 |
| **Quarter To Three 论坛 2014-04 帖** | 玩家讨论：可见但未识别具体型号；观察者光学/老兵影响「chance-to-identify」。只有背景，无公式。 |
| **web_search 精确检索** | `TModernWarfareDistanceMultiplierRollRuleDescriptor`、`MultiplierAtMinRange`、`MultiplierAtMaxRange`、`MultiplierAtMinRangeWhileMoving`、`ProbabilityExponent`、`DistanceMultiplierRule` + Wargame/WARNO：**没有**任何 WGRD 本类/公式资料命中（命中的是无关词或其它游戏）。 |

**结论：** 社区只到「有 DistanceMultiplierRule 这个引用」与「识别 chance 的粗公式」两层；没有任何人写出这 6 个字段怎么用。

### 3.5 EXE / 反汇编线索

- `archive/shelved/reverse_engineering/re_rtti.txt`（15,615 行 RTTI 名表）：
  - 第 **8657** 行 `01EEB9D0 .?AVTModernWarfareDistanceMultiplierRollRuleDescriptor@IA@Eugen@@` — 原生类 TypeDescriptor 存在。
  - 第 **8743–8746** 行：`TPropertyTraits<refptr<TModernWarfareDistanceMultiplierRollRuleDescriptor>>`、`TBasePropertyTraitsOfPointerLikeTypes<...>`、`TPropertyTraitsOfSubClassSpecialization<...>`、`TTypedDerivesFromTBaseClassPropertyTraits<...>`。
  - 第 **8798** 行：`TPropertyFastAndDumbReadWriteField<refptr<TModernWarfareDistanceMultiplierRollRuleDescriptor>>`。
  - 同表也有 `TModernWarfareVisibilityRollRuleDescriptor` 的同类条目。这些只说明**引擎里有这个类，并且它是被 refptr 属性（即 DistanceMultiplierRule → ObjectReference）引用的对象类型**，与 NDF 结构一致。
- 在这些 RTTI 名表里 grep `MultiplierAtMinRange` / `ProbabilityExponent` / `IdentifyBaseProbability` = **0 命中**；`re_hits.txt` 是 MASK 指令扫描（不是符号/函数库），也没有本类字段。仓库里没有 `engine_functions.json` 或函数级反汇编导出，本轮**没有**做函数级反汇编（不启动游戏、不改二进制），也**没有**找到读取这 6 个字段的代码点。
- **所以：** EXE 证据只到「类存在 + 属性 traits 类型」，**不能**证明公式、插值、WhileMoving 分支或归一化范围。

### 3.6 已查范围（检索记录）

- 本地全文 grep（md/txt/py/json/cs/xml…）：`DistanceMultiplierRule|MultiplierAtMinRange|MultiplierAtMaxRange|ProbabilityExponent|DistanceMultiplierWhileMoving` → 仅本类/相关 deep 文档与数据、`docs/modules/04-move-sense.md`、bigmek 字面表、`re_rtti.txt`、rd_mod WSD 与 `DATA_MODEL.md:200`；**无**公式。
- Toolkit 源目录全 walk 上述词 → 0 命中（只在其 schema/数据里可能没有；`movement-sensors.md` 只有 chance 公式）。
- rd_mod 文档/源码全 walk 上述词 → 只有 WSD 文本与 `DATA_MODEL.md:200`（无数值模型/无公式）。
- `archive/shelved/reverse_engineering`：`re_rtti.txt` 有类名；`re_hits.txt`、`re_xrefs.pkl` 没有字段名（`re_xrefs.pkl` 是地址→交叉引用指令文本，未用于函数级还原）。
- 外部 web_search 多组精确词 → 无 WGRD 本类资料；能引的只有 WARNO 数据字典的 Guess 与 ResidentMario 的 Unknown。

---

## 4. 怎么用 / 怎么改

### 4.1 对象页路径（T-34）

`Unit_T34_85M #19914` → `Modules['Scanner']` → `TModuleSelector #20875` → `Default #34426 TModernWarfareScannerModuleDescriptor` → `VisibilityRollRule #47333` → `DistanceMultiplierRule #59027`（本类）。

### 4.2 只改一条 rule 的距离曲线（推荐、隔离）

`data/editor/project.json` 里已有 T-34 导入的对象：`tmodernwarfarevisibilityrollrule_47333`、`tmodernwarfaredistancemultiplierrollruledescriptor_59027`、`tmodernwarfarescannermoduledescriptor_34426`（206 个 modules 中都有）。下面命令只改 project 草稿：

```powershell
# 1) 克隆 rule 与距离描述符（修改草稿，不动 NDF）
python core\unit_editor.py clone-module tmodernwarfarevisibilityrollrule_47333 --id g_vis
python core\unit_editor.py clone-module tmodernwarfaredistancemultiplierrollruledescriptor_59027 --id g_dm
# 2) 让新 rule 的距离引用指向副本（不 set 这一行 = 改的是全局 #59027）
python core\unit_editor.py set g_vis DistanceMultiplierRule '@g_dm'
# 3) 克隆 scanner 模块并把它的 rule 指过去
python core\unit_editor.py clone-module tmodernwarfarescannermoduledescriptor_34426 --id g_scanner
python core\unit_editor.py set g_scanner VisibilityRollRule '@g_vis'
# 4) 把 T-34 的 ScannerController 槽 Default 换到新 scanner
python core\unit_editor.py link Unit_T34_85M ScannerController g_scanner
# 5) 改副本的 6 个字段（示例：抬高近端到 6 倍，其余不动）
python core\unit_editor.py set g_dm MultiplierAtMinRange 6.0
python core\unit_editor.py check
```

- **必须四步都在**：clone rule ↔ set `DistanceMultiplierRule` ↔ clone scanner module + set `VisibilityRollRule` ↔ `link` 单位。缺「set g_vis DistanceMultiplierRule」= 仍指向全局 #59027；缺「set g_scanner VisibilityRollRule」/「link」= T-34 仍走 #34426→#47333→#59027。
- **clone 是浅拷贝**：clone-module 的 rule 自带两个 ObjectReference 仍指共享的 #59026 / #59027；不改引用就在副本里改不到本类。只 clone 描述符、不把它接到 rule 上同理等于没改。
- **同时要改 #59026**：再 `clone-module tmodernwarfarevisibilityrollruledescriptor_59026 --id g_vrd`，`set g_vis VisibilityRuleDescriptor '@g_vrd'`。只动本类时不必。
- **只调 T-34 的识别基础概率/重试间隔**：不要动本类；按 `TModernWarfareVisibilityRollRule` 深度档案的 how_to_use 改 `g_vis` 的 `IdentifyBaseProbability` / `TimeBetweenEachIdentifyRoll`（同样要 clone rule + scanner 模块 + link）。
- **落地边界**：以上命令只改 `data/editor/project.json` 草稿，`check` 可验 schema；本轮没有改 project.json / NDF，没有导出 `.ndfbin`，没有启动游戏。所有行为都待 DMR-T1…T5 由 lead 统一通道实测。

### 4.3 选模板 / 不建议的做法

- 没有第二个同类描述符可抄值：全库唯一 #59027、唯一这 6 个值的组合。要改就得 clone（见上）。
- 不要拿它去「扩大视野」：改 `TScannerConfigurationDescriptor`（T-34 的 `#36337` 经 selector `#22899`）或 `TVisibilityModuleDescriptor.UnitStealthBonus`。本类只影响「已发现后多久认出型号」。
- 不要原地改 `#59027` 的任何字段（「全库平衡」）。
- 不要只改 `MultiplierAtMinRange` 不做 DMR-T1 就宣布「近距加成没了」——还有 #59026 的 Short/MediumDistanceModifier 与 clamp 的可能。

---

## 5. 坑（按撞车概率排序）

1. **全局单例：原地改 = 全库 2,229 个单位一起变。** #59027 是全库唯一实例，27/27 条 rule 都指它；很多单位共用。先 clone，再逐层改引用。
2. **clone rule 不会自动 clone 描述符。** clone 的 rule 两个引用仍指 #59026/#59027；必须 clone 本类并 set `DistanceMultiplierRule`。同样，clone 了 rule 不换 scanner 模块（`VisibilityRollRule`）或不 `link` 单位，也是白改。
3. **它不是发现距离/视野。** 本类没有距离字段；不会把视野或识别范围变远。发现/视野/光学在 `TScannerConfigurationDescriptor` 与 `TVisibilityModuleDescriptor.UnitStealthBonus`。#59027 的 "Distance" 是识别概率曲线的距离参数。
4. **它不是武器命中率。** 与 `TModernWarfareHitRollRule` 无关。别拿它调 HitProbability。
5. **公式无出处，别把字段名当公式。** Toolkit 的 chance 公式没有这 6 个字段；插值式（A/B/C/D…）、t 的归一化（哪条范围）、乘在哪一项、是否 clamp，全部未证。`4× / 1× / 3.0` 是字面读法，不是已证行为。
6. **WhileMoving 三值与静止组逐值相同（4.0/1.0/3.0）。** 不能由原版数据判断启不启用、谁动、是不是目标移动。不要把 `WhileMoving` 当「目标移动」——`MovingTargetModifier`（#59026）才是 Toolkit 明确说目标移动的加项。要测只能把 WhileMoving 改得和静止组明显不同（DMR-T3）。
7. **量纲是倍率/指数，不是百分比或米。** 4.0=×4（不是 4%、400）；3.0 是无量纲幂指数（不是 3 秒/3 米）。Float32 写小数，不要乘 100 或加单位。
8. **近端加成可能饱和。** 若倍率乘在 chance 上并 clamp 到 [0,1]，高 base 规则（#57257 base=1.0，4 单位；#57003 base=0.9，59 单位）近端 ×4 可能已到 1.0、看不出进一步变快。做实验优先选低 base 的 T-34 #47333（0.1333）或 #47366（0.2）的规则。
9. **不要把 #59026 与 #59027 混了。** #59026=12 个修正量（距离带 Short/MediumDistancePercent/Modifier、Time1–3、再识别修正、MovingTargetModifier、SeveralIdentifyModifier）；#59027=6 个距离倍率端点/指数。两者并列、互不引用，又同时被 27 条 rule 引用。做实验一次只改一个，另一个保持原样。
10. **距离基准未证。** T-34 的 PorteeVision=260000（≈3500 m）、DetectionTBA=364000（≈4900 m）、SpecializedDetections 4=416000（5600 m）/6=1040000（14000 m）相差很大；Toolkit 的 PorteeIdentification 在本库 ScannerConfiguration 11 字段里不存在。不要按 3500 m 硬算「3500 m = 1×」，也不要把 raw 距离填进本类（它没有距离字段）。
11. **没有第二个原版样本。** 6 个值只有一组；想对照只能改值做实验（DMR-T1…T5）。
12. **本类是描述符（子对象），不是单位模块。** 不能挂到 `unit.Modules`；只能被 `DistanceMultiplierRule` 的 ObjectReference 指向。
13. **不要拿 `schema_reference.json` 的自动 meaning 当语义。** 那是机翻（「倍率最大范围」等），本轮只用字段名+数据说话。

---

## 6. 待做实验（全部 `not_run`；lead 统一通道）

> 0 帧实测。DMR-T1 与 `TModernWarfareVisibilityRollRule` 档案的 VRR-T6 是同一实验，可合并执行。

### DMR-T1 — 端点倍率是否生效（= VRR-T6）

- **做法：** 按 §4.2 克隆 T-34 链（g_vis / g_dm / g_scanner，link）。A 对照（g_dm 原版 Min 4 / Max 1 / Exp 3）；B 只把 `g_dm.MultiplierAtMinRange 4.0→1.0`；C 只把 `g_dm.MultiplierAtMaxRange 1.0→4.0`；D 两端都 1.0。T-34 静止，目标为可见但未识别的地面静止单位，无遮挡、不射击；在约 5–10% 有效距离（T-34 PorteeVision 3500 m → 175–350 m）与 70–90%（2450–3150 m）两处，每臂每距离 ≥10 次、随机顺序，记录「未识别→出现型号」秒数与首掷是否成功。
- **判据：** B 的近距识别显著变慢（若 chance×倍率，粗估时间 ×约 4）、远距基本不变；C 远距变快、近距不变；D 全距离同倍率；A 近快远慢。若 B/C 完全无变化 → 端点不用于插值或字段未被读（做 DMR-T4/T2 后再判）。若 A 本身近远无差 → 先怀疑倍率不生效或 clamp 饱和（换低 base rule）。

### DMR-T2 — ProbabilityExponent 的作用与曲线形状（区分 A/B）

- **做法：** 同 DMR-T1 链；只改 `g_dm.ProbabilityExponent`：A=3.0（原版）、B=1.0、C=0.5、D=2.0；Min/Max 保持 4/1。在 4 个距离带 5–10% / 20–30% / 45–55% / 70–80% 有效距离（约 175–350 / 700–1050 / 1575–1925 / 2450–2800 m，按 PorteeVision 粗算，若 DMR-T4 发现基准不同再改）各测 ≥10 次。
- **判据：** 候选 A 下 e 3→1 中段倍率 1.375→2.5（中距识别变快）；候选 B 下 3.625→2.5（中距变慢）——**延迟变化方向即可区分 A/B**（t=0.1 处 A 3.187→3.7 变快、B 3.997→3.7 变慢，方向也反）。若中段完全无变化 → 指数可能作用在概率本身、插值不是幂形式、或字段未读。

### DMR-T3 — WhileMoving 组：谁算移动、是否被读

- **做法：** clone g_dm→g_dm_mv，设 `MultiplierAtMinRangeWhileMoving 4→1`、`MultiplierAtMaxRangeWhileMoving 1→4`、`ProbabilityExponentWhileMoving 3→1`，让 g_vis 指它。同一个观察者/目标、同一距离带（约 30–40% 有效距离）四臂：①都不动；②只观察者动（垂直于视线慢速来回，防脱视野）；③只目标动；④都动。另 E：另 clone #59026 把 `MovingTargetModifier 0.05→0.0`，只目标动，看 Toolkit 的「目标移动测试通过」加项是否仍在起作用。
- **判据：** ②或③相对①出现与改值方向一致的变化（Min=1 近端变慢 / Max=4 远端变快）→ 该臂使用 WhileMoving 分支；只 ③ 变 → 指目标；只 ② 变 → 指观察者；都不变 → 3 字段可能未被读取。若 E 仍改变「目标动」的延迟 → MovingTargetModifier 是另一条加项，与 WhileMoving 不（只）是同一开关。

### DMR-T4 — 归一化距离 t 用哪条范围

- **做法：** clone T-34 的 ScannerConfiguration 链（`TModuleSelector #22899 → TScannerConfigurationDescriptor #36337`）为 `g_sc` 并 link 到单位，g_dm 保持原版 4/1/3。臂：A 只改 `g_sc.PorteeVision 260000→520000`（3500→7000 m）；B 只改 `g_sc.DetectionTBA 364000→728000`（4900→9800 m）；C 只改 `g_sc.SpecializedDetections[4] 416000→832000`，用固定翼目标；D 只改 `[6]`（对舰），用舰船目标。测距固定为「原范围下 ~10% 与 ~60%」的物理距离（对地例如 350 m / 2100 m）；目标已发现但未识别，双方不动；每臂另做不改 g_sc 的对照。
- **判据：** 对地目标时 A 改 PorteeVision 让同一物理距离识别显著变快（t 变小、倍率升）→ 分母含 PorteeVision；B 改 DetectionTBA 才变 → 用低空/DetectionTBA 通道；对固定翼/舰船看 C/D 是否对应生效。都不变 → t 可能用别的内部范围/常量或不是 distance/R 形式。注意改范围也会改发现距离，务必选在所有臂都「已发现但未识别」的物理距离内，否则会把「发现不了」误当「识别慢」。

### DMR-T5 — 倍率乘在哪一层 + clamp 饱和（低优先级）

- **做法：** T-34 clone 链（base 0.13333334 / time 15）；另 clone #59026→g_vrd，设 `MovingTargetModifier 0.05→0.10`，g_vis 指 g_vrd；在近距（5–10% 有效距离）目标移动，做 Min=4.0 / Min=1.0 两臂（≥20 次看首次掷骰成功率/延迟），再与目标静止的两臂对照。另做高 base 饱和臂：clone rule 设 base 0.1333→0.9、time 15→2，Min=4.0 与 1.0 各测，近端倍率是否还带来可见加速。
- **判据：** 若 chance=(base+movingTerm+…)×multiplier（H1），Min=4 相对 Min=1 的提速应大于「只把 base×4 再加 movingTerm」（H2）的预测。数值示意：base .1333+moving .1 时，H1 近端=(.2333×4)=.933，H2=.533+.1=.633（样本量够可区分）。若 base 0.9 臂 Min 4 不比 Min 1 快 → 支持 clip 到 1 的饱和；若连该臂也无差 → 不是乘法或未生效。

---

## 7. 开放问题（不确定项 + 已试范围）

1. **公式：** 4.0 / 1.0 / 3.0 如何合成 `m(t)`？候选 A `1+3(1−t)^3`、B `4−3t^3`、C 线性、D 几何，以及「对概率本身取幂」；无任何文档/反汇编可选。需 DMR-T2。端点名称只说明 t=0/1 处值，未证 m 在 [1,4]、单调。
2. **t 的归一化 / 用哪条范围：** 3D 还是 2D 距离？分母是 PorteeVision（3500 m）、DetectionTBA（4900 m）、PorteeVisionTBA、SpecializedDetections[4]/[6]、最大视野、隐蔽修正后范围还是常量？Toolkit 提的 `PorteeIdentification` 在本库 TScannerConfigurationDescriptor（99 实例、11 字段）**不存在**。需 DMR-T4。
3. **与 Toolkit 公式的接口：** 是 `gameMultiplier` 的来源、`distanceTerm` 的一部分、只乘 base，还是独立最后一步？#59026 的 1.0/0.1 距离修正与本类 4×/1×/3.0 谁进哪一项、是否叠加/重复计算，无文档。需 DMR-T1/T5。
4. **WhileMoving：** ①是否真的被读取；②谁算移动；③触发条件（速度>0/移动指令/目标移动测试）；④与 #59026 的 `MovingTargetModifier=0.05` 是否互斥/叠加。原版逐值相同让静态数据无从分辨（DMR-T3）。
5. **clamp/饱和：** 若乘在 chance 上并 clamp[0,1]，base=1.0 的 #57257（4 单位）、base=0.9 的 #57003 等近端可能本来已饱和，×4 看不出效果；先乘还是先 clamp？0/负数极端值如何？原版没有 0 值样本（DMR-T5）。
6. **「MinRange」下界：** 本类没有距离字段，TScannerConfigurationDescriptor 也没有最小识别距离；MinRange 最可能指 t=0（紧贴），但未证；超出最大范围时 clamp 到 Max 还是不再掷骰、目标在最大发现距离之外如何，未知。
7. **为什么只 1 个 / 意图：** 数据支持「全库共享的全局常量或未分化默认」（27/27 全指它、值简单通用、与 #59026 相邻、无孤儿、WhileMoving 同值）；无法证明设计意图，也无法知道是否曾计划按单位分化。详见 §1.4。
8. **能否按单位分别设置：** 数据模型上 clone 描述符 + 改 rule 引用应当可行（schema 允许 ObjectReference 指任意同类对象）；但引擎是否按每条 rule 的引用读取、而不是按类名固定取 #59027，未证——只能靠 DMR-T1 的成功链来证明。
9. **值域/缺字段：** 0、负、超大指数、NaN 行为未知；删除某个 Float32 时的回退未知（原版无缺字段样本）；0 是否=关闭该端倍率未知。
10. **EXE 代码级证据缺位：** RTTI 只证明类/属性 traits 存在；RTTI/re_hits 无字段名字符串（NDF 属性名通常不存 EXE、走属性注册表/哈希）；无 `engine_functions.json`/函数级反汇编；本轮未启动游戏、未改二进制。**读取这 6 字段的函数/公式/分支没有源码级证据**，语义依据只是字段名 + 结构 + 数据规律。

---

## 8. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案键与「key_fields 覆盖全部声明属性」）。
- `data/reports/schema_reference.json` → `TModernWarfareDistanceMultiplierRollRuleDescriptor`（objects=1、6 props、used=1/1、samples 1.0/4.0/3.0）；并对照 `TModernWarfareVisibilityRollRule`、`TModernWarfareVisibilityRollRuleDescriptor`、`TScannerConfigurationDescriptor`。
- `data/ndf/everything.ndfbin`（原版；本轮 %TEMP% 只读脚本经 `core/ndf.py` 重算 375 类/126,019 对象/1,996 属性；`core/ndf_explore.py object 59027` / `class-objs` 可复现 #59027 全值）。
- `docs/modules/deep/TModernWarfareVisibilityRollRule.json` / `.md` §3.2（上一份 deep 档案的 27 条 rule 表、2,229 单位、光学档拟合；本轮独立复核 #59027 的 6 值、入边、覆盖与共享）。**勘误：** 该档案与旧浅层说「Toolkit 只列出 DistanceMultiplierRule 引用」——本轮全文 grep 证实 **Toolkit movement-sensors.md 根本没提 `DistanceMultiplierRule` 或本类 6 字段**，引用只在 rd_mod `DATA_MODEL.md:200`；其余数字与本档案一致。
- `docs/modules/04-move-sense.md` §TModernWarfareDistanceMultiplierRollRuleDescriptor（旧浅层、之前置信度 推测；值/唯一实例/27 引用/2,229 单位本轮复核无误）。
- `docs/modules/00-overview.md` §3（共享是常态/改前克隆；移动-感知链）；`docs/modules/NEEDS_USER.md` #7（旧未决）。
- `docs/UNIT_AUTHORING_GUIDE.md`（clone-module/set/link 语法、ObjectReference、T-34 模块）；`docs/NDF_DATA_GRAMMAR.md`（Float32、稀疏实例、属性/引用）；`docs/UNIT_SCHEMA.md`（本类 1 实例 6 字段；VisibilityRollRule 27/4；VisibilityRollRuleDescriptor 1/12）。
- `docs/modules/deep/TScannerConfigurationDescriptor.json` / `.md`（99 实例、2,229 owner；PorteeVision=260000→3500 m、DetectionTBA=364000→4900 m、SpecializedDetections{4:416000, 6:1040000}、OpticalStrength 40 等；用于说明本类不管发现距离与 t 基准候选）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` L59–76（识别公式/字段表；无本类）与 L46–57（Scanner configuration；PorteeIdentification 等）；`.../parameters/values-and-ownership.md`（Unset ≠ 0）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:200`（只列 DistanceMultiplierRule）；`archive/research/rd_mod-src/modern data/SENSOR_MODEL.md`（识别 0.2667/8 秒基线）。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd:1089–1096`（及同目录/探针源共 11 个 `.unit.wsd` 的相同 6 字段/值）。
- `archive/shelved/docs/FIELD_GLOSSARY.md:30,44–49`、`archive/shelved/bigmek_data/schema/field_docs.json:3138–3175`、`.../component_audit.json`（字面机翻 / 旧统计；非公式）。
- `archive/shelved/reverse_engineering/re_rtti.txt:8657,8743–8746,8798`（原生 RTTI TypeDescriptor 与 refptr 属性 traits；`re_hits.txt` 无字段名；无函数级符号）。
- 外部：<https://raw.githubusercontent.com/wiki/dreamfarer/WARNO-DATA/Data-Dictionary.md>（WARNO 数据字典，仅 Guess）；<https://raw.githubusercontent.com/ResidentMario/wargame-data/master/README.md> §Vision（「Not much is known about the mechanics of vision」，IdentifyBaseProbability/TimeBetweenEachIdentifyRoll = Unknown）；<https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/313>（玩家：可见≠识别；观察者光学/老兵影响识别）。
- 检索记录：本地 grep `DistanceMultiplierRule|MultiplierAtMinRange|ProbabilityExponent|DistanceMultiplierWhileMoving|TModernWarfareDistanceMultiplierRollRuleDescriptor`；web_search 精确字段名+Wargame/WARNO/identify——无 WGRD 本类公式资料。

---

## 附录 A · 27 条 rule 速查（按覆盖单位数降序）

全部 27 条 rule 的 `DistanceMultiplierRule` 都 = `#59027`、`VisibilityRuleDescriptor` 都 = `#59026`。`base` / `time` 来自 rule 本身（`null` = 字段未写，不是 0；详见 `TModernWarfareVisibilityRollRule` 档案）。

| rule id | base | time (s) | scanner module | 单位数 |
|---:|---:|---:|---:|---:|
| #47366 | 0.2 | 10 | #34445 | 630 |
| #47381 | 0.266667 | 8 | #34472 | 536 |
| #47333 | 0.133333 | 15 | #34426 | 232 |
| #55623 | 0.2 | 10 | #43705 | 157 |
| #56844 | 0.3 | 6 | #45203 | 142 |
| #47512 | 0.4 | 5 | #34660 | 97 |
| #47446 | 0.566667 | 4 | #34560 | 96 |
| #56936 | 0.6 | 3 | #45315 | 74 |
| #57003 | 0.9 | 2 | #45384 | 59 |
| #55662 | 0.566667 | 4 | #43770 | 38 |
| #55653 | — | 30 | #43750 | 25 |
| #58907 | — | — | #47207 | 23 |
| #55285 | 0.2 | 7 | #43397 | 22 |
| #47760 | 0.733333 | 3 | #34983 | 17 |
| #55642 | 0.266667 | 8 | #43731 | 17 |
| #55666 | 0.733333 | 3 | #43778 | 15 |
| #47875 | 0.27 | 8 | #35124 | 14 |
| #48359 | 0.13 | 15 | #35748 | 8 |
| #47714 | 0.57 | 4 | #34922 | 6 |
| #55709 | 0.4 | 5 | #43821 | 6 |
| #57257 | 1.0 | 1 | #45647 | 4 |
| #55438 | 0.3 | 6 | #43537 | 3 |
| #55628 | 0.57 | 4 | #43713 | 2 |
| #55837 | 0.27 | 8 | #43993 | 2 |
| #113842 | — | — | #113841 | 2 |
| #52126 | 0.2 | 8 | #39942 | 1 |
| #56407 | — | — | #44680 | 1 |
| **合计 27 条** | | | | **2,229** |

> 覆盖细节：2,204 个 `TUniteAuSolDescriptor` + 25 个 `TUniteDescriptor`（23 FOB + 2 FakeTarget）。`#58907`=23 FOB，`#113842`=2 FakeTarget（两者都缺 base/time，不要当模板）。`#47333` 是 232 单位的 40 光学档（T-34 等），`#47366` 是 630 单位的 60 档，`#47381` 是 536 单位的 80 档。base/time 与光学档的高度同步只是上一档案的数据拟合，与本类「距离曲线」无关（本类不随光学档变化）。

## 附录 B · 复算方法（只读）

```powershell
$py = 'C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
$env:PYTHONIOENCODING = 'utf-8'
& $py core\ndf_explore.py object 59027
& $py core\ndf_explore.py class-objs TModernWarfareDistanceMultiplierRollRuleDescriptor
& $py core\ndf_explore.py props TModernWarfareDistanceMultiplierRollRuleDescriptor
```

本轮另用 `%TEMP%\distmult_analyze.py`（未写仓库）经 `core/ndf.py` 递归 walk 全部 126,019 对象的 ObjectReference/List/Map，得出：27 条 `#59027` 入边、0 条其它边、#59026 的 27 条同源入边、27 条 rule→27 个 scanner→2,229 个 owner 单位；`class-objs` 只列 `#59027` 一个对象。
