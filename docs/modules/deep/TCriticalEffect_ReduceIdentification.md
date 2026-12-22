# TCriticalEffect_ReduceIdentification · 致命伤·降低识别（深度档案）

> 状态 **needs_test**（5 实例 / 3 个声明属性 / 全部取值 / 5 条入边 / 方向与 CE / 共享 / T-34 / 单位覆盖 = 回库确定；`TimeOut 120/10 s` 与 `Token` 文案由읽기전용위키 §4.6 逐字互证；**运行时是识别概率归零、跳过掷骰、置标志还是清除已识别状态，是否影响全部通道/已识别目标/开火，Roll 精确算法 = 未实测**）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_ReduceIdentification.json](../../../data/modules/deep/TCriticalEffect_ReduceIdentification.json) · 作者 deep-reduceidentification · 2026-12-21

## 1. 一句话 & 在链上的位置

**限时识别阻断。** 它挂在车型级 `TCriticalEffectModuleDescriptor` 的 `EffectsOnFront / EffectsOnRear` 列表里；某次受击暴击按 `Roll` 抽中它后，在 `TimeOut` 秒内让**该单位无法识别敌人**。它**本身没有视距、命中或禁火的参数字段**，也没有强度倍率——那些分别由 `LimitVision` / `LimitPrecision` / `DisableShoot` 等类负责（是否还间接影响开火见 RI-T7/T9）。**5 个实例全部在用**，覆盖 **4/9 个 CE、1,538/2,204 个单位（69.78%）**：3 个陆上 CE 的 `EffectsOnFront[0]` 各 1 条（`{5:5}` / 120 s / `Optical failure`，与 `LimitVision` 同槽配对）；`Airplane` 的 `EffectsOnFront[0]` 与 `EffectsOnRear[0]` 各 1 条（`{1:3}` / `{2:4}` / 10 s / `Radar malfunctioning`）。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888
 │     Default → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles
 │       ├─ EffectsOnFront[0] #47343 ReduceIdentification {5:5}  120 s  Token 'Optical failure'  ← 本类
 │       ├─ EffectsOnFront[1] #47344 LimitVision          {5:5}  120 s  MaxRange 6000.0 (→80.77 m)  [无 Token]
 │       ├─ EffectsOnFront[2] #47345 DisableShootInMotion {6:7}  120 s
 │       ├─ EffectsOnFront[3] #47346 LimitPrecision        {8:9}   60 s
 │       └─ EffectsOnFront[4] #47347 DisableShoot          {10:10} 60 s
 ├─ Modules["MouvementHandler"] → selector #22640 → #36088 → CriticalEffectModule → #34437（同对象）
 ├─ Modules["Scanner"] → selector #20875 → #34426 → VisibilityRollRule #47333（识别掷骰；0.1333 / 15 s）
 └─ Modules["ScannerConfiguration"] → selector #22899 → #36337（PorteeVision 260000→3500 m）
```

- 它是 `TCriticalEffect_*` 家族 15 类、133 个效果对象中的 5 个（5/133）；类 id 125；RTTI `.?AVTCriticalEffect_ReduceIdentification@IA@Eugen@@`（`re_rtti.txt` L8457）。
- **概率不在本类**：暴击率在上游（`TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability`、地形 `TGameplayTerrain.CriticalEffectProbability`、`CE.Bounds`）；本类只是“被抽中后发生什么”的叶子效果。
- **本类只声明 3 个属性**（声明序 / prop id）：`Roll`(722)、`Token`(723)、`TimeOut`(724)。**没有 MaxRange / Multiplier / Limitation / 强度百分比 / 通道 / 叠层**。
- **无出边**（3 个属性都不是 ObjectReference）；所有引用都是 `TCriticalEffectModuleDescriptor` 的 Effects* 列表 → 本类实例。与 Scanner / VisibilityRollRule 链之间也没有数据引用边。
- **最常见误读**：把 `'Optical failure'` 的“视距 80 m”当成 RI 的效果——那是同槽 `LimitVision` 的 `MaxRange 6000.0`（6000×7/520 = **80.77 m**）；RI 只负责“120 s 无法识别”。飞机同理：`'Radar malfunctioning'` 只是 RI 的 Token，数据里飞机的 LimitVision 在另一格（Front 4–5，Rear 根本没有）。

## 2. 三个声明属性（3/3，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 5/5 | 在 CE 方向表里被抽中的区间 | `{5:5}`×3、`{1:3}`×1、`{2:4}`×1；全部在 Bounds `{1:10}` 内；不是概率小数。见 §2.1 |
| **`TimeOut`** | `Float32` | 5/5 | 识别阻断持续秒数 | 120×3（陆上）、10×2（飞机）；T-34 = 120。见 §2.2 |
| **`Token`** | `LocalisationHash` | 5/5 | UI 提示文案哈希 | 仅 2 个：`Optical failure`×3、`Radar malfunctioning`×2。见 §2.3 |

> 三个属性每个对象都写全；无 `ClassNameForDebug`、无 `_ShortDatabaseName`、无 `ControllerName`，没有其它字段。`data/reports/schema_reference.json` 的 `objects=5`、三项均 `used=5/total=5` 与回库一致；其中 `Roll` 的 sample 显示 `None` 只是 Map 未被 schema 渲染。

### 2.1 `Roll` — 单对 `{lo:hi}` 闭区间，不是概率

- **含义**：先在所在 CE 的 `Bounds {1:10}` 内掷点（**强推测**为均匀 d10，未实测），落入 `lo..hi` 才选中本条；不是 1–10 的权重，也不是“5/10 概率”。
- **全部值**：`{5:5}`×3（#47306 ToutTerrain、#47343 Chenilles、#48031 Roues 的 `EffectsOnFront`）；`{1:3}`×1（#56824 Airplane `EffectsOnFront`）；`{2:4}`×1（#56831 Airplane `EffectsOnRear`）。9 份 CE 的 Bounds 全部 `{1:10}`。
- **怎么改**：保持 `1 ≤ lo ≤ hi ≤ 10` 且不越 CE.Bounds。要“每次该方向暴击必触发”测试，用 `{1:10}`（若均匀 d10：`{5:5}`=10%、`{1:3}`=30%、`{2:4}`=30%）。**三陆上 CE 的 Front 5:5 同槽并列 LimitVision**；改 RI 的区间前想清楚这对要不要一起改。把 `{5:5}` 改成 `{1:10}` 会同时与同表其它效果（DSM 6–7 / LP 8–9 / DS 10）重叠，归因前先 clone CE 隔离。
- **证据强度**：Roll 是区间（而非概率）在所有 `TCriticalEffect_*` 的 133 个对象上口径一致（CE 档案），但**精确抽取算法、同区间多条是否都生效、空洞是否无效果未实测** → RI-T3 / RI-T2（CE 的 CM-T2/T3）。

### 2.2 `TimeOut` — 持续秒数，不是全类统一的 120

- **含义**：识别阻断持续 `TimeOut` 秒，到期应恢复原识别能力。社区最具体的口径是읽기전용위키 §4.6：地面 Optical Failure「120초 동안 적 식별이 불가능해지며, 시야가 80m로 줄어든다」；固定翼 Radar Malfunctioning「10초 동안 적 식별이 불가능해진다」。他们说的是**识别不可能**，不是百分比。本类没有强度字段，所以这里是硬编码的限时阻断；**“降低”只是类名措辞**。
- **全部值**：`120.0`×3（三陆上 CE 的 Front：#47306/#47343/#48031）；`10.0`×2（Airplane：#56824 Front、#56831 Rear）。T-34 #47343 = **120.0 s**。
- **怎么改**：单位秒，直接写 Float（30 / 120 / 300）。想更久就加大。`0`、负数、删掉该属性、极长的行为未知（RI-T4）；重复触发是刷新、独立计时还是叠加未知；暂停/维修时是否计时未知；到期瞬时恢复还是渐变未知。**本类没有“识别强度/倍率”可调**——要“半识别”只能靠外部手段，原版无样本。

### 2.3 `Token` — UI 文案，5/5 都有

- **含义**：暴击提示的本地化文本哈希（en `.dic`）。按同类档案与社区对照，纯 UI 文案（推断），不决定效果类型/强度/时长。**注意：本类 5/5 都有 Token**，与 LimitVision 的 4/10 缺省不同，原版没有“无 Token 也工作”的样本 → 删 Token 是否仍正常触发未测（RI-T5）。
- **全部值**（用 `schema_audit.load_dic_index(g,'us')` 解出；325 个 `.dic`、11,992 keys）：

| hash | 文本 | 用在哪 | 全库用量 |
|---:|---|---|---:|
| `923744678722` | `Optical failure` | #47306 / #47343 / #48031（三陆上 CE Front 5:5） | 3（只在本类） |
| `59119659438282` | `Radar malfunctioning` | #56824（Airplane Front）/ #56831（Airplane Rear） | 2（只在本类） |

- **连续 hash 别抄错**：`923744678722`（Optical failure，本类）后面是 `923744678723`=`Stabilization malfunctioning`（DisableShootInMotion）、`923744678724`=`Firing computer reset`（LimitPrecision）、`923744678725`=`Weapons jammed`（DisableShoot）；它们都在同一张陆上 CE 的邻项里，但属于不同类。飞机邻项的 `59119659438337`=`Kerosene leak`、`…338`=`HUD failure`、`…339`=`Turbine failure`、`…340`=`Critical incendiary` 也不是本类。
- **T-34 的 `'Optical failure'` 就是 #47343 的 Token**；同槽 LimitVision #47344 **没有 Token**。改 Roll/删条目时，这对“Optical failure 两半”一起考虑。

## 3. 五个实例的分布（全量回库）

### 3.1 CE × 方向矩阵（5 条入边，每对象恰 1 条）

| CE | id | 单位数 | EffectsOnFront | EffectsOnSides | EffectsOnRear | EffectsFromTerrain |
|---|---:|---:|---|---|---|---|
| ToutTerrain | 34411 | 436 | **[0] #47306** | 0 | 0 | 0 |
| Chenilles | 34437 | 774 | **[0] #47343** | 0 | 0 | 0 |
| Roues | 35338 | 49 | **[0] #48031** | 0 | 0 | 0 |
| Airplane | 45192 | 279 | **[0] #56824** | 0 | **[0] #56831** | 0 |
| BoatMedium | 43388 | 10 | 0 | 0 | 0 | 0 |
| BoatSmall | 43401 | 12 | 0 | 0 | 0 | 0 |
| BoatHeavy | 43434 | 10 | 0 | 0 | 0 | 0 |
| Helico | 43694 | 262 | 0 | 0 | 0 | 0 |
| Infanterie | 34537 | 372 | 0 | 0 | 0 | 0 |

- 合计 **Front 4 / Sides 0 / Rear 1 / Terrain 0**；覆盖 **1,538 / 2,204 = 69.78%** 的单位；无 RI 的 666 单位 = Infanterie 372 + Helico 262 + BoatSmall 12 + BoatMedium 10 + BoatHeavy 10。
- 用 `Modules['CriticModule']→TModuleSelector.Default→CE` 与 `Modules['MouvementHandler']→handler.CriticalEffectModule` 两条路径分别统计，分布相同、**0 mismatch（2,204/2,204）**。
- 没有“孤儿”/未用对象；5 个对象各恰 1 条入边；**对象级无共享**（每个 RI 只在一个 CE 列表里出现一次），共享在 CE / selector 层级。

### 3.2 五个实例全值

| # | id | CE | 方向/下标 | Roll | TimeOut | Token（hash） | 覆盖单位 | 同槽/同表备注 |
|---:|---:|---|---|---|---:|---|---:|---|
| 1 | 47306 | ToutTerrain #34411 | Front[0] | 5–5 | 120.0 | Optical failure (923744678722) | 436 | 同槽 #47307 LimitVision {5:5}/120 s/6000 |
| 2 | **47343** | Chenilles #34437 | Front[0] | 5–5 | 120.0 | Optical failure (923744678722) | **774** | 同槽 #47344 LimitVision；**T-34 的实例** |
| 3 | 48031 | Roues #35338 | Front[0] | 5–5 | 120.0 | Optical failure (923744678722) | 49 | 同槽 #48032 LimitVision {5:5}/120 s/6000 |
| 4 | 56824 | Airplane #45192 | Front[0] | 1–3 | 10.0 | Radar malfunctioning (59119659438282) | 279 | 同表 Front[1] #56825 LimitVision {4:5}（不同格） |
| 5 | 56831 | Airplane #45192 | Rear[0] | 2–4 | 10.0 | Radar malfunctioning (59119659438282) | 279 | Rear 无 LimitVision；Rear 1 是空洞 |

**3 种参数签名**（仅 Roll/TimeOut/Token 不同；没有一个 Unique 签名的对象带额外字段）：

| Roll | TimeOut | Token | 数量 | ids |
|---|---|---|---:|---|
| {5:5} | 120.0 | Optical failure | 3 | 47306, 47343, 48031 |
| {1:3} | 10.0 | Radar malfunctioning | 1 | 56824 |
| {2:4} | 10.0 | Radar malfunctioning | 1 | 56831 |

### 3.3 同槽/同表重叠

- **只有 3 个陆上 CE 的 Front {5:5} 有重叠**：#34411 的 #47306(RI) + #47307(LV)、#34437 的 #47343(RI) + #47344(LV)、#35338 的 #48031(RI) + #48032(LV)。都是 120 s；RI 带 `Optical failure`，LV 的 `MaxRange 6000.0`（→80.77 m）且**无 Token**。读“Optical Failure 120 s 不能识别 + 视距 80 m”时要两份一起看。
- **飞机没有 RI 与 LimitVision 同 Roll**：Airplane Front 是 1–3 RI、4–5 LV、6–7 LoseFuel、8–10 LimitPrecision（完整覆盖 1–10）；Rear 是 1 空档、2–4 RI、5–7 LoseFuel、8–9 EvacuateAirplane、10 AddDamages。**Rear 根本没有 LimitVision**——这是检验“Radar malfunctioning 是否也降对空视距”的关键（RI-T6）。
- 其余 7 个 CE 的对应表没有 RI；`EffectsFromTerrain` 全库没有 RI（地形表只有 IncreaseFuelConsumption / ReduceSpeed）。

## 4. T-34-85M（#19914）的那一条

```text
Unit_T34_85M #19914
 ├─ Modules["CriticModule"] → TModuleSelector #20888（ControllerName="CriticalEffectController"，
 │      Selection=[#34410]，Default=#34437）
 │   → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles（774 单位共享）
 │       └─ EffectsOnFront[0] #47343 TCriticalEffect_ReduceIdentification
 │            Roll {5:5} / TimeOut 120.0 / Token 923744678722 "Optical failure"
 ├─ Modules["MouvementHandler"] → TModuleSelector #22640（83 单位）
 │   → TMouvementHandlerLandVehicleDescriptor #36088（83 单位）
 │       └─ CriticalEffectModule → #34437（同一个 CE）
 ├─ Modules["Scanner"] → TModuleSelector #20875 → TModernWarfareScannerModuleDescriptor #34426
 │   → VisibilityRollRule #47333（IdentifyBaseProbability 0.13333334 / TimeBetweenEachIdentifyRoll 15.0）
 └─ Modules["ScannerConfiguration"] → TModuleSelector #22899 → TScannerConfigurationDescriptor #36337
     （PorteeVision 260000=3500 m / DetectionTBA 364000=4900 m / OpticalStrength 40 / …）
```

- T-34 **只有 Front[0] #47343 一条 RI**；`EffectsOnSides`（#47348–#47353）、`EffectsOnRear`（#47354–#47358）、`EffectsFromTerrain`（#47359–#47361）都没有。
- #34437 的 `EffectsOnFront`：`[0] #47343 RI 5:5/120s`、`[1] #47344 LimitVision 5:5/120s/6000`、`[2] #47345 DisableShootInMotion 6:7/120s`、`[3] #47346 LimitPrecision 8:9/60s`、`[4] #47347 DisableShoot 10:10/60s`。**1–4 段空；5 段两条并列**；6–7/8–9/10 各一条。
- 共享：#34437 与 selector #20888 各 **774** 单位；MH #36088 与 selector #22640 各 **83** 单位；CE #34437 被 **98** 个 `TMouvementHandlerLandVehicleDescriptor` 的 `CriticalEffectModule` 指向。**改任一原件会连坐**。#34437/#20888 同时服务 T-80U(#19978)、Shilka(#19855)、M1 Tuto(#19394)、BMP1(#18750) 等。
- `#47343` 的对象本身只被 #34437 的 `EffectsOnFront[0]` 引用一次；共享完全来自 CE 层。

## 5. 引用关系与共享

### 5.1 入边（全库 126,019 对象递归扫 ObjectReference）

| 来自 | 边数 | 明细 |
|---|---:|---|
| `TCriticalEffectModuleDescriptor.EffectsOnFront` | 4 | #34411[0]→#47306、#34437[0]→#47343、#35338[0]→#48031、#45192[0]→#56824（全部 index 0） |
| `TCriticalEffectModuleDescriptor.EffectsOnRear` | 1 | #45192[0]→#56831 |
| EffectsOnSides / EffectsFromTerrain | 0 / 0 | — |
| 其它类 / 其它属性 / 非 CE 引用 | 0 | 反查命中这 5 个 id 的边总共恰好 5 条，5 个各 1 条 |
| **出边** | **0** | 3 个属性均非 ObjectReference |

### 5.2 共享层级（对象不共享，CE/selector 重共享）

| CE | CE→单位数 | CriticModule selector（单位数） | MH `CriticalEffectModule` 入边数 | 备注 |
|---|---:|---|---:|---|
| #34411 ToutTerrain | 436 | #20860（436） | 73 | Front[0] #47306 |
| #34437 Chenilles | 774 | #20888（774） | 98 | Front[0] #47343；T-34 的 selector #20888、MH #36088（83 单位） |
| #35338 Roues | 49 | #21839（49） | 8 | Front[0] #48031 |
| #45192 Airplane | 279 | #32296（279） | 279 | Front[0] #56824 + Rear[0] #56831（每架飞机 1 个 handler） |

- 两条入边口径：`Modules['CriticModule'] → TModuleSelector.Default → CE` 与 `Modules['MouvementHandler'] → handler.CriticalEffectModule → CE`。全库 2,204/2,204 单位两者指向同一 CE（0 mismatch）；原版只改一边会留下旧表。
- T-34 的 `#36088` / `#22640` 各 83 单位；clone 时这两件也要 clone，否则会连带 82 台其它单位（或产生悬空/不同步）。

## 6. 识别链：Scanner / VisibilityRollRule / ScannerConfiguration

**本类与识别链没有数据引用边**（RI 0 出边；Scanner→VisibilityRollRule 链也不指向任何 `TCriticalEffect_*`）。RI 是引擎原生类（RTTI 存在）在运行时施加的定时减益；数据上只能看到它挂在 CE 上。与它最相关的是“已发现之后认出型号”的观察者侧识别链：

```text
Modules["Scanner"] → TModernWarfareScannerModuleDescriptor #34426（232 单位）
    VisibilityRollRule → TModernWarfareVisibilityRollRule #47333（232 单位）
        IdentifyBaseProbability    = 0.13333334028720856   （基础成功率）
        TimeBetweenEachIdentifyRoll= 15.0                  （重试间隔，秒）
        VisibilityRuleDescriptor   → #59026（12 Float32）
        DistanceMultiplierRule     → #59027（6 Float32）
```

| T-34 链节点 | id | 值/共享 |
|---|---:|---|
| Scanner selector | 20875 | Default #34426 |
| Scanner module | 34426 | VisibilityRollRule #47333；232 单位共享 |
| VisibilityRollRule | 47333 | base 0.13333334 / 间隔 15 s；232 单位共享 |
| VisibilityRuleDescriptor | 59026 | 全库唯一；12 个 Float32（Short/MediumDistance 修正、Time1–3=10/20/30、IdentifyAgain<Time1–3=.3/.2/.1、MovingTargetModifier .05、SeveralIdentifyModifier .05） |
| DistanceMultiplierRule | 59027 | 全库唯一；6 个 Float32（近 4×/远 1×、指数 3，移动同值） |
| ScannerConfiguration selector | 22899 | Default #36337；24 单位共享 |
| ScannerConfiguration | 36337 | PorteeVision 260000（3500 m）、DetectionTBA 364000（4900 m）、OpticalStrength 40、OpticalStrengthAltitude 20、SpecializedOpticalStrengths {6:40}、SpecializedDetections {4:416000（5600 m）,6:1040000（14000 m）}、UnitType 1；无 PorteeVisionTBA / PorteeIdentification |

- **Scanner 链负责“发现后识别”**；发现距离/光学强度由 `TScannerConfigurationDescriptor` 负责；隐蔽由 `TVisibilityModuleDescriptor` 的 `UnitStealthBonus` 负责。本类**不直接改**它们。
- Toolkit 公式（社区口径，未实测）：`chance = (base + distanceTerm + experienceTerm + movingTerm + previousAttempts*SeveralIdentifyModifier + recentSightTerm) * gameMultiplier`；`success = clamp(chance,0,1) > randomDraw`。`base = IdentifyBaseProbability`。`PorteeIdentification` 在 WGRD 的 `TScannerConfigurationDescriptor` 里不存在（Toolkit 可能混入别的版本）。
- **推测**：RI 生效时，引擎临时阻断这条识别掷骰/识别能力（概率→0、跳过、置标志或清除已识别状态，四者谁对未测）；到 `TimeOut` 后恢复。`LimitVision` 的 80 m 是另一条：它压的是 `PorteeVision` 等视距，不是识别链。
- 观察者侧归属的旁证（Scanner 档案）：rule 的 base/interval 按**观察者自己的** `OpticalStrength` 分档（40 档的 T-34 与火炮共用 #47333；60 档 630 单位共用 #47366）；社区也说“观察者老兵/光学影响识别”。所以 RI 的“无法识别敌人”应理解成**受害者认不出别人**，不是敌人更难认出受害者。该归属未直接实机（RI-T1 可证伪）。

## 7. 社区资料对照：数值语义怎么定下来

1. **읽기전용위키（나무위키 미러）《워게임 시리즈》§4.6 상태이상**（本次已 fetch；该段注明参考 *WGRD Critical Hits*）
   - 地面：`광학장치 고장(Optical Failure): 120초 동안 적 식별이 불가능해지며, 시야가 80m로 줄어든다.`（120 秒内无法识别敌人，视距缩到 80 m）
   - 固定翼：`레이더 오작동(Radar Malfunctioning): 10초 동안 적 식별이 불가능해진다.`（10 秒内无法识别敌人）
   - 与数据**逐项吻合**：三陆上 CE 的 `{5:5}` 上 120 s 的 RI（`Optical failure`）+ 120 s 的 LimitVision（6000→80.77 m）是同一槽；Airplane 的 RI 恰为 10 s，Token 就是 `Radar malfunctioning`。
   - **差异/注意**：wiki 把“识别不可能”和“视距 80 m”写成一个状态，NDF 是两条独立对象。**80 m 是 LimitVision 的贡献，不是 RI 的字段。**
2. **同 wiki 的舰船段**（对照）：`Radar Operator Killed, Radar Antenna Crippled: 60초 동안 시야가 80m로 줄어든다. CIW가 무력화…`——三船 CE 只有 LimitVision、**没有 RI**；数据里船侧 LimitVision 是 20 s（wiki 写 60 s，另一条类的差异）。船没有“识别不可能”的条目，这与数据“船无 RI”一致。CIWS 失效在数据里没有对应字段（LimitVision 档案有讨论）。
3. **Wargame Fandom「Damage」**（oldid=34247；本次 fetch 超时，只用搜索摘要）
   - `Optical Failure: The unit cannot see or fire on enemy units until the timer expires.`
   - `Radar Malfunctioning: Planes only. Interferes with the operation of radar-based weapons and reduces air spotting range.`
   - **判断**：这是状态级的旧概说——把 RI（识别）+ LimitVision（看不到/80 m）混在一句；`Radar Malfunctioning` 的“reduces air spotting range”也可能是把同一 Airplane CE 的 LimitVision（只在 Front 4–5）算进去了，因为 **Rear 只有 RI 没有 LimitVision**。不能拿它当 RI 单类有视距/雷达字段的证据；RI-T6 直接检验。
4. **Boot Camp guide 2.1（Reddit 镜像搜索摘要，fetch 超时）**：`Optical Failure: The affected unit cannot see or fire upon enemy units for the duration of the crit.` 同样是合并描述，无数字。
5. **Eugen 官方 Damage 页（本次已 fetch）**：`Faulty optics: firing impossible`、`Restarting 'firing computer': unable to fire…`；**不点名** ReduceIdentification、没有 120/10 s、没有识别机制、没有 80 m。只能说明光学/火控故障可致失能，不能拿“Faulty optics”当成 RI 的字段说明。
6. **WGRD Critical Hits（Google Docs）**：本次 fetch 超时，只能通过 wiki 转引（wiki 明说该段参考它）。上列 1/2 的数字与句子均来自 wiki 的转引。

> **结论口径**：RI 的“120 s / 10 s 无法识别”有社区逐字口径 + `TimeOut`/`Token` 数据互证，置信高；同槽 80 m 是 LimitVision。Fandom 的“cannot see or fire / reduces air spotting range”只按**组合状态概说**处理，不作为 RI 单类语义。

## 8. 怎么用 / 怎么改

### 8.1 选模板

| 场景 | 推荐模板 | 说明 |
|---|---|---|
| T-34 / 履带（主模板） | **`#47343`**（Chenilles Front[0]，`{5:5}`、120 s、`Optical failure`） | 与 #47344 LimitVision 同槽；全地形 #47306、轮式 #48031 同值 |
| 只改数值 | clone `#47343` → RI'，并 clone CE `#34437` | 不能只改 #47343（774 单位） |
| 飞机 | `#56824`（Front[0]，`{1:3}`、10 s）+ `#56831`（Rear[0]，`{2:4}`、10 s），Token 都 `Radar malfunctioning` | Airplane 是唯一有 2 个 RI 实例的 CE；Front 的 LimitVision #56825 是另一格；Rear 无 LimitVision |
| 船 / 直升机 / 步兵 | — | CE 里没有 RI（三船只有 LimitVision；直升/步兵两者都没有） |

### 8.2 NDF 级：只改 T-34 一台（推荐流程）

1. **clone CE** `#34437` → CE'（保留 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName='CriticalEffectModule_Chenilles'`、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0` 与四表顺序/长度）。**不要原地改 #34437（774 单位）**。
2. **clone RI** `#47343` → RI'，改 `TimeOut` / `Roll` / `Token`；在 CE' 的 `EffectsOnFront[0]` 把旧引用换成 RI'。
3. **clone selector** `#20888` → S'，`S'.Default = CE'`，把 `Unit_T34_85M.Modules['CriticModule']` 的 selector 换成 S'。
4. **第二条入边也接 CE'**：clone `TMouvementHandlerLandVehicleDescriptor #36088` → MH'，`MH'.CriticalEffectModule = CE'`；clone 其 selector `#22640` 并把 unit 的 `MouvementHandler` 换到新 selector。全库原版 2,204/2,204 单位两条入边指向同一 CE，只改一边会留下旧表。
5. `python core\unit_editor.py check` 校验。（细节同 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) §6/§8。）

> `#34437` / `#20888` 各 774 单位；`#36088` / `#22640` 各 83 单位；另有 98 个 MH 描述符指向 `#34437`。只隔离 T-34 必须 clone CE、效果、selector、MH 四层。

### 8.3 在 `project.json` / `/unit` 页改（当前仓库）

- `data/editor/project.json`（meta.schema=`wargame-rd-131544`，**206 个模块**）当前只有 T-34 这一支：`tcriticaleffect_reduceidentification_47343`（`Roll: {$map:[[5,5]]}`、`Token: {$hash:923744678722}`、`TimeOut: 120.0`）与 CE `tcriticaleffectmoduledescriptor_34437`（`EffectsOnFront[0]` 已 `$ref` 它）。**其余 4 个 RI 对象与其它 CE 未导入。**
- project 的单位模块表把 `TModuleSelector` 平铺成 `controller + default + selection`（不是独立模块），所以 **project 里不用 clone selector**，而是 clone CE/RI/MH 后用 `link` 改 `default`；`clone-module` 是浅拷贝（引用仍共享），clone CE 后还要另 clone RI 并把列表项换成 `g_ri`。命令行示意（**未执行**，仅按 `UNIT_EDITOR.md` 语法）：

```powershell
python core\unit_editor.py clone-module tcriticaleffect_reduceidentification_47343 --id g_ri
python core\unit_editor.py set g_ri TimeOut 30
python core\unit_editor.py set g_ri Roll 'json:{"$map":[[1,10]]}'
python core\unit_editor.py set g_ri Token 'hash:923744678722'

python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# /unit 页：g_ce 的 EffectsOnFront[0] 由 tcriticaleffect_reduceidentification_47343 换成 g_ri；或
# set g_ce EffectsOnFront 'json:[{"$ref":"g_ri"},{"$ref":"tcriticaleffect_limitvision_47344"},{"$ref":"tcriticaleffect_disableshootinmotion_47345"},{"$ref":"tcriticaleffect_limitprecision_47346"},{"$ref":"tcriticaleffect_disableshoot_47347"}]'

python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule '@g_ce'
python core\unit_editor.py link Unit_T34_85M CriticalEffectController g_ce
python core\unit_editor.py link Unit_T34_85M MouvementHandlerController g_mh
python core\unit_editor.py check
```

- 当前 project 是编辑草稿，**还没导出回 NDF**；`check` 的既有 warnings（GhostManager/Cadavre 等）与本类无关。

### 8.4 常见需求速查

| 想要 | 改什么 | 提示 |
|---|---|---|
| T-34 每次正面暴击都触发 | clone CE+RI；`RI.Roll {5:5}→{1:10}` | 会与同表其它效果重叠；归因先隔离（RI-T2/T3） |
| 更久 / 更短 | `TimeOut 120→300 / 30` | 单位秒；0/负/缺省未测（RI-T4） |
| 只换提示文字 | `Token` 换别的 LocalisationHash，或沿用 | Token 只像 UI（RI-T5）；原版 5/5 都有 |
| 只测“识别”不测“视距” | clone CE，只留 RI'；同槽 LV' 删除或单独成臂 | 否则 80 m 视距与识别阻断混在一起（RI-T2） |
| 做完整 Optical failure | 保留 RI + LimitVision 两条同 5:5 / 120 s | 80 m 来自 LV；文案来自 RI |
| 飞机版（10 s） | 用 #56824（Front）/ #56831（Rear） | Front 另有 LV 4–5；Rear 无 LV |
| 让某单位没有这个效果 | clone CE，删掉对应 Effects 列表项 | 不要删共享 CE 里的条目；别用 TimeOut=0 赌“无效果” |
| 加到 Sides/Terrain/船/直升/步兵 | clone CE + 加 RI' | 原版无样本，未验证（RI-T10） |

## 9. 坑（必须记住）

1. **不是“视野”，也不是“隐蔽”**：本类只让受害单位无法识别敌人。视距/发现归 `TScannerConfigurationDescriptor` 与 `LimitVision`；敌人更难发现你归 `UnitStealthBonus`。本类只有 Roll / TimeOut / Token，**没有 MaxRange / Multiplier / Limitation / 强度倍率**。
2. **“降低”≠可调百分比**：没有强度字段，只有触发区间、时长和 Token；社区写的是“无法识别／不可能”。应理解为引擎硬编码的限时识别阻断（可能是把概率压 0、跳过掷骰或置标志，未实测）。要调强弱只能改 `TimeOut`。
3. **社区 Optical failure = RI + LimitVision 两条**：三陆上 CE 的 Front `{5:5}` 并列 RI（#47306/#47343/#48031）与 LimitVision（#47307/#47344/#48032），都是 120 s；`'Optical failure'` 文案来自 RI，LimitVision 无 Token。只删 RI → 仍 80 m 但静默；只删 LimitVision → 仍有 120 s 无法识别。做测试/平衡时这对“两半”要一起考虑，别把 80 m 写进本类字段。
4. **飞机的 `'Radar malfunctioning'` 别自动等同 LimitVision**：Airplane Front 的 RI `{1:3}` 与 LimitVision `{4:5}` 不同 Roll；Rear 的 RI `{2:4}` 根本没有 LimitVision（Rear 1 还是空洞）。Fandom 说 Radar Malfunctioning “reduces air spotting range”，但 RI 字段没有视距参数；Rear 是检验它是否另有隐藏效果的关键（RI-T6）。
5. **只在 4 个 CE、Front（陆上）/ Front+Rear（飞机）**：3 个陆上 CE 的 Front[0] + Airplane 的 Front[0]/Rear[0]；EffectsOnSides / EffectsFromTerrain 为 0。船（3 个 CE、32 艘）、直升机（262）、步兵（372）完全没有（666 单位，30.22%）。给 Sides/Terrain/船/直升机/步兵添加 RI 属无样本改动（RI-T10）。
6. **Roll 是区间不是概率/权重**：`{5:5}`×3、`{1:3}`×1、`{2:4}`×1，全部在 CE.Bounds `{1:10}` 内。若均匀 d10，`{5:5}` 只占 1/10（10%），不是 5/10（50%）；`{1:3}`/`{2:4}` 各 3/10。精确算法、空洞是否无效果、同区间多条是否都生效都未实测（RI-T3、RI-T2；CE 的 CM-T2/T3）。
7. **T-34 的 5 段是两条并列**：Front 1–4 空；5:5 是 RI #47343 + LimitVision #47344；6–7 DisableShootInMotion；8–9 LimitPrecision；10 DisableShoot。把 RI.Roll 改成 `{1:10}` 会覆盖整张表并撞上其它效果；要隔离归因请 clone CE 并把列表清到只剩本类（或保留固定配对）。
8. **共享：改 RI 之前先克隆整条链**：#47343 经 CE #34437 作用于 774 单位；#47306 经 #34411 作用于 436；#48031 经 #35338 作用于 49；#56824/#56831 经 #45192 作用于 279 个飞机。RI 对象本身每个只 1 条入边，但改 CE / selector 会波及全部 owner。
9. **两条入边必须同步**：全库 2,204/2,204 单位的 `Modules['CriticModule']` 与 `MouvementHandler.CriticalEffectModule` 指向同一个 CE（0 mismatch）。T-34 的 CriticModule selector #20888 与 CE #34437 各 774 单位，MH #36088 与 selector #22640 各 83 单位。只改 CriticModule 可能够用（CM-T1 未测），但按原版结构两条都接 CE' 才保险。
10. **project.json 只有 T-34 的一支**（206 模块）：只有 `tcriticaleffect_reduceidentification_47343` 与 CE #34437；其余 4 个 RI 实例/其它 CE 未导入。project 把 TModuleSelector 平铺成 unit.modules 的 controller+default+selection，**在 project 里用 link，不必克隆 selector 对象**；clone-module 是浅拷贝，clone CE 后 EffectsOnFront 仍引用原 5 个效果，必须单独 clone RI 并把列表项换成 g_ri。
11. **Token 只是 UI（推断），但没有“无 Token”样本**：5/5 全写，和 LimitVision 的 4/10 缺省不同。删/换 Token 是否仍触发未测（RI-T5）；沿用原 hash 最稳。`923744678722` 与 723/724/725 连续却分属 DisableShootInMotion / LimitPrecision / DisableShoot，别抄错。
12. **`'Radar malfunctioning'` 不代表只对雷达生效**：它只是飞机 RI 的 Token 文案；数据没有雷达判定字段。RI 挂在整架飞机的 CE 上，与飞机有没有雷达武器无关；不要把 Token 当条件。
13. **TimeOut 不是全类统一**：陆上 120 s×3，飞机 10 s×2。0、负、缺省、极长行为未知；重复触发是刷新、独立还是叠加未知；是否暂停/维修时计时未知（RI-T4）。
14. **对开火的间接影响未知**：RI 自身没有禁火字段；Fandom `cannot see or fire` 更像 RI+LimitVision 的组合（视距 80 m 后打不到）。RI 生效时，友军提供视野 / 已识别目标还能不能打 → RI-T7/T9。
15. **归属别读反**：这是受害者自己的识别能力（它认敌人），不是“敌人更难认出它”。依据：Scanner/VisibilityRollRule 链属观察者侧（规则按观察者光学档分组）；RI 挂在受害单位的 CE 上。RI 本身的观察者侧归属未直接实机。
16. **没有调试名/短名**：5 个原版对象都没有 `ClassNameForDebug`、`_ShortDatabaseName`、`ControllerName`。project 里的 `tcriticaleffect_reduceidentification_<id>` 只是项目命名惯例。
17. **project 只是草稿，尚未导出回 NDF**：改完要 `python core\unit_editor.py check`；既有 warnings（GhostManager/Cadavre 等）与本类无关。

## 10. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

> **识别要可观测**：T-34 原版识别规则 #47333 是 base 0.13333334、每 15 s 掷一次（期望≈112 s），与 120 s 阻断难以区分。建议同时 clone T-34 的 Scanner 链把识别调到 `IdentifyBaseProbability=1.0`、`TimeBetweenEachIdentifyRoll=1.0`（克隆 #20875/#34426/#47333 后接回；对照臂同改）；下列多数测试默认如此（完整参数见 JSON `tests`）。

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **RI-T1** | 基本效果与时长（旧 D23） | 复制 T-34；clone CE #34437→CE'、#47343→RI'；CE'.EffectsOnFront 只留 RI'（`{1:10}`、TimeOut 30）；两条入边接 CE'。识别链调 base 1.0 / 1 s；让 T-34 观察 1.5–2.5 km 静止敌方地面单位，正面打至暴击，记识别时刻与视距圈 | 对照 ~1–2 s 识别；实验组 30 s 内一直未识别、之后恢复，视距仍 3500 m。若识别耗时不变 → RI 不作用于该识别掷骰 |
| **RI-T2** | RI vs LimitVision 拆分 + Token 归属 | clone T-34 CE + 识别链；四臂只改 Front：A=RI'+LV' 都 `{1:10}`/120 s；B=只 RI'；C=只 LV'；D=清空。正面暴击，记 'Optical failure' 文案、识别延迟、首次发现距离、恢复 | A：文案+120 s 不识别+~80.8 m；B：文案+120 s 不识别、视距仍 3500 m；C：~80.8 m+仍识别+无文案；D 基线 |
| **RI-T3** | Roll 是均匀区间吗 | clone T-34 CE'，Front 只留 RI'（TimeOut 5）；三臂 Roll `{1:10}`、`{5:5}`、`{1:3}`；每臂 ≥30 次正面暴击，统计命中 RI 比例 | 若均匀 d10 且区间即触发：100% / ≈10% / ≈30%；否则重解 Roll |
| **RI-T4** | TimeOut 边界/重复触发 | clone T-34 CE'，只留 RI'（`{1:10}`）；A：TimeOut 5、120、0、−1、删除 → 记阻断秒数；B：TimeOut 60，t=0 暴击、t=30 再暴击 → 阻断到 60/90/更久？ | 5/120 对应 5/120 s；0/负/缺省按实记；B 判刷新/独立/叠加 |
| **RI-T5** | Token 是否纯 UI | clone T-34 CE'，只留 RI'（`{1:10}`、30 s）：A 原 Token；B 删 Token；C 换 `923744678725`（Weapons jammed）；D 换 `59119659438282`（Radar malfunctioning）；比文案/效果/check | 预期删/换只影响文案、效果不变；若删后不触发/报错 → Token 不是可选纯 UI |
| **RI-T6** | 飞机 Front/Rear 与 LimitVision | 以 `Unit_A10_Thunderbolt_II`（#45192）为例：A 只留 #56824 克隆（Front，`{1:10}`、10 s）；B 只留 #56831 克隆（Rear）；C 只留 #56825 LimitVision 克隆（Front、`{1:10}`）。正/后打至暴击，记录文案、识别延迟、对空/对地视距 | A/B：'Radar malfunctioning'、10 s 不识别、视距不变；C：~80.8 m、仍识别、无 Token。若 A/B 也降视距 → Fandom 的 radar 说法需重估 |
| **RI-T7** | 已识别目标/进度/开火 | clone T-34 CE'（只 RI'，`{1:10}`、60 s）+ 可观测识别链。①先识别 2000 m 目标，再暴击：是否变回未识别？②RI 中新目标：发现不识别？③对已识别目标能否开火？④结束后识别是否立刻恢复/进度保留？ | 记录 RI 是只挡新识别还是撤销已识别；是否禁火；恢复速度/进度。回写 open_questions |
| **RI-T8** | 影响哪些通道 | clone T-34 CE'，只 RI'（`{1:10}`、60 s）；分别测对静止地面车（PorteeVision 3500 m）、直升机（DetectionTBA 4900）、固定翼（Spec[4] 5600）、舰船（Spec[6] 14000）的识别延迟；无暴击基线对照 | 四类都 60 s 不识别 → 全局；只有部分 → 通道限定；发现也变慢 → 还影响探测 |
| **RI-T9** | 友军视野/已识别目标下开火 | clone T-34 CE'（只 RI'，`{1:10}`、60 s）。友军侦察在 T-34 视野外发现并识别一个敌方地面目标（在其武器射程内）。T-34 暴击进入 RI 后：①对友军识别目标下攻击 → 能否开火？②对 RI 前已识别目标下攻击；③无 RI 对照 | 预期 RI 只管识别，仍能开火；若不能 → RI 直接禁火，或引擎要求射手自己识别（Fandom 'cannot fire' 另有来源） |
| **RI-T10** | 加到没样本的槽/车型是否生效 | clone T-34 CE'：A Sides 加 RI'（`{1:10}`、30 s）；B Terrain 加 RI'（`{1:10}`、30 s；去 ForetDense/ForetLegere 行驶，地形暴击概率 0.02）；C clone BoatMedium #43388 把 RI' 加到 Front。分别侧击/林地行驶/船正面暴击，观察识别阻断/文案 | 都生效 → RI 是通用表项；某方向/车型无效 → 引擎按表/车型忽略；无样本改动，先记现象 |

## 11. 未决问题（open_questions 摘要）

1. **运行时机制与量级**：识别概率乘 0/设为 0、跳过识别掷骰、置“不可识别”标志，还是清除已识别状态？类名是 ReduceIdentification，但社区写“不可能”，数据也没有强度字段。→ RI-T1 / RI-T7。
2. **观察者侧归属**：作用在受害单位的识别能力（它认别人），还是别人对它？Scanner 规则按观察者光学档分组、社区原文 `적 식별` 支持前者；RI 自身未实机 → RI-T1（及 Scanner 的 SM-T2）。
3. **已识别目标**：RI 触发会不会把当前已识别目标打回未识别？先前识别尝试/计时是否清零？结束时立即恢复还是重新掷骰？→ RI-T7。
4. **通道范围**：PorteeVision、DetectionTBA、SpecializedDetections[4]/[6]、其它通道是否都受影响？→ RI-T8。
5. **开火耦合**：RI 本身是否禁止对友军识别的目标开火，或要求射手自己识别？Fandom 的 `cannot fire` 是否只是 LimitVision 压到 80 m 后的结果？→ RI-T7 / RI-T9。
6. **飞机**：`Radar malfunctioning` 是否也降低对空视距/影响雷达制导武器？Rear 只有 RI（无 LimitVision），是检验点 → RI-T6。
7. **Roll 精确算法**：是否对 CE.Bounds `{1:10}` 均匀抽整数；同区间多条是否都生效；空洞是否真无效果？→ RI-T3 / RI-T2（CE 的 CM-T2/T3）。三陆上 Front 5:5 的 RI+LimitVision 是否同时生效，直接决定社区 Optical failure 的“两条一起”能否成立。
8. **重复触发**：刷新计时、独立计时还是叠加？同一方向先后两次 RI、或 RI 与其它同区间效果同时命中时的处理？→ RI-T4。
9. **TimeOut 边界与计时**：0、负数、缺省、极长；绝对秒还是游戏时间；暂停、维修、修理工是否影响；到期瞬时恢复还是渐进？→ RI-T4。
10. **Token**：5/5 都有 Token；删/换是否仍正常触发/加载？是否必须用原 hash？提示文本是否逐字显示 `Optical failure` / `Radar malfunctioning`？→ RI-T5。
11. **为什么只有 4 个 CE / 这些方向**：Helico、Infanterie、三船完全没有；陆上只在 Front，飞机却有 Rear；是设计（这些车型没有“识别故障”概念）还是历史遗留？→ RI-T10。
12. **和目标侧/共享识别的关系**：若友军已识别某目标，RI 受害者能否共享该识别结果？若目标被 RI 受害者以前识别过、或后来再次进入视野，是否重新掷骰？数据没有直接字段，未测 → RI-T7 / RI-T9。
13. **RI 与“雷达”的关系**：飞机/地面 RI 可能都是光学或雷达观瞄失效的统称；数据没有雷达检测条件，也没有按单位类型区分；是否有未导出的引擎分支（仅对带雷达单位生效等）未知。

## 12. 证据 & 来源

### 12.1 关键证据（全部本轮重算）

- **类/声明**：类表 id=125；5 个对象，id 升序 47306, 47343, 48031, 56824, 56831；3 个声明属性（声明序/prop id）：Roll=722、Token=723、TimeOut=724。`schema_reference.json` objects=5；三项均 5/5；每个对象恰写这 3 个属性；无 ClassNameForDebug / _ShortDatabaseName / ControllerName / 其它字段。
- **全部取值**：3 种签名（见 §3.2）。`Roll` 声明类型 Map<Int32,Int32>；`TimeOut` Float32；`Token` LocalisationHash。
- **入边**：全库 126,019 对象递归扫 ObjectReference → 命中 5 个 id 的边恰好 5 条，每对象 1 条：Front 4（全部 index 0）、Rear 1（#45192[0]）、Sides/Terrain 0；无其它类/属性入边；无孤儿；无出边。
- **覆盖**：1,538/2,204 = 69.78%；CE×单位：Chenilles 774、ToutTerrain 436、Roues 49、Airplane 279；无 RI 666 = Infanterie 372 + Helico 262 + BoatSmall 12 + BoatMedium 10 + BoatHeavy 10。`CriticModule` 与 `MouvementHandler.CriticalEffectModule` 两路统计一致（0 mismatch）。
- **共享**：CE #34437/#20888 各 774；#34411/#20860 各 436；#35338/#21839 各 49；#45192/#32296 各 279；指向 CE 的 MH 入边 #34437 98、#34411 73、#35338 8、#45192 279；T-34 的 #36088/#22640 各 83。
- **T-34**：#19914 → #20888 → #34437 → Front[0] #47343（{5:5}/120.0/923744678722 'Optical failure'）；MH #22640→#36088→#34437；只有 Front[0] 这一条。
- **Token 解码**：`schema_audit.load_dic_index(g,'us')`（325 个 `.dic`、11,992 keys）→ 923744678722 `Optical failure`、59119659438282 `Radar malfunctioning`；全库只有这 3+2 个对象使用。邻项 hash 对照见 §2.3。
- **识别链**：T-34 #20875→#34426（232 单位）→#47333（232；base 0.13333334028720856、interval 15.0）→#59026/#59027；ScannerConfiguration #22899→#36337（24 单位；PorteeVision 260000.0=3500 m、DetectionTBA 364000.0=4900 m、OpticalStrength 40.0、OpticalStrengthAltitude 20.0、SpecializedOpticalStrengths {6:40.0}、SpecializedDetections {4:416000.0,6:1040000.0}、UnitType 1；无 PorteeVisionTBA/PorteeIdentification）。RI/CE 与链之间无 ObjectReference 边。
- **同槽**：3 陆上 CE Front 5:5 三项均 RI+LV/120 s；RI 是 `Optical failure` 唯一来源；Airplane Front/Rear 见 §3.3。飞机两处 RI 与同表其它 Roll 不重叠。
- **社区**：readonly.wiki §4.6 原文（地面 120 s/识别不可能/80 m；固定翼 10 s/识别不可能）；80 m 由 LimitVision 6000×7/520=80.77 m 对上。Fandom/Boot Camp 为状态级概说，已标差异。
- **RTTI**：`re_rtti.txt` L8457 `.?AVTCriticalEffect_ReduceIdentification@IA@Eugen@@`（仅类存在，无函数级语义）。
- **project.json**：只有 `tcriticaleffect_reduceidentification_47343` 与 CE #34437；`EffectsOnFront[0]` 已 `$ref` 它；其它 4 个实例未导入。

### 12.2 主要来源

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/02-defense.md` L184–190、L27、L264（旧浅层；本轮更正“削弱”→“无法识别”并补全）
- `docs/modules/deep/TCriticalEffectModuleDescriptor.md` §4（T-34 全表 L87–95）与 `.json`；`docs/modules/deep/TCriticalEffect_LimitVision.md` / `.json`（同槽配对、80 m、飞机 4–5、Rear 无 LimitVision）
- `docs/modules/deep/TModernWarfareScannerModuleDescriptor.md` §2（识别链、观察者侧、T-34 链）；`TModernWarfareVisibilityRollRule.md` §0–§2；`TScannerConfigurationDescriptor.md`；`TVisibilityModuleDescriptor.md`
- `docs/modules/04-move-sense.md` L146–177；`docs/UNIT_SCHEMA.md` L429；`docs/UNIT_AUTHORING_GUIDE.md` L210、L341–353、L544–557、L574–591；`docs/NDF_DATA_GRAMMAR.md` §4.2 L229–271、L76–83；`docs/UNIT_EDITOR.md` L50–62、L103–116
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` L46–76（Scanner configuration / Identification rule formula）；`units.md`（无识别/致命效果字段）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L93、L191–205；`archive/shelved/reverse_engineering/re_rtti.txt` L8457
- `archive/shelved/bigmek_data/schema/Unit_T80U_full.json`、`Unit_Shilka_full.json`、`Unit_M1_Abrams_Tuto_full.json`（旧快照确认这些单位也引用 #47343）
- [읽기전용위키（나무위키 미러）《워게임 시리즈》§4.6 상태이상](https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88)（本次已 fetch；注明参考 WGRD Critical Hits）
- WGRD Critical Hits（Google Docs，本次 fetch 超时，仅经 wiki 转引）；[Wargame Fandom「Damage」](https://wargame.fandom.com/wiki/Damage?oldid=34247)（fetch 超时，仅搜索摘要）；[Boot Camp guide 2.1](https://redlib.catsarch.com/r/wargamebootcamp/comments/4xiyik/boot_camp_guide_21_basic_combat_mechanics/)（fetch 超时，仅搜索摘要）；[Eugen 官方 Damage 系统页](http://www.wargame-rd.com/en/rd-gameplay-damage.html)（本次已 fetch）
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/game_data.py` / `core/schema_audit.py`（本轮 %TEMP% 只读脚本全库重算）；`data/reports/schema_reference.json`；`data/editor/project.json`
- 搜索关键词（没找到专门讲本类的社区文）：`TCriticalEffect_ReduceIdentification`、`ReduceIdentification Wargame`、`Optical failure identification`、`Radar malfunctioning Wargame`、`CriticalEffect ReduceIdentification`、`Optical Failure Wargame 120 identify`

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- WGRD Critical Hits（Google Docs）：https://docs.google.com/document/d/1cUyJFaJAiMl4WnQMEmGw_D955oEgDUjGwFMnxboZewQ/ （本次 fetch 超时；仅经 wiki 转引，未独立核对原文）
