# TCriticalEffect_LimitVision · 致命伤·限制视野（深度档案）

> 状态 **needs_test**（10 实例 / 4 个声明属性 / 全部取值 / 10 条入边 / 方向与 CE / 共享 / T-34 / 单位覆盖 = 回库确定；`MaxRange 6000.0 → 80.77 m` 有社区 80 m 数值互证；**运行时是 min 上限还是赋值、钳哪些探测通道、Roll 机制等 = 未实测**）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_LimitVision.json](../../../data/modules/deep/TCriticalEffect_LimitVision.json) · 作者 deep-limitvision · 2026-12-21

## 1. 一句话 & 在链上的位置

**限时视野上限。** 它挂在车型级 `TCriticalEffectModuleDescriptor` 的 `EffectsOnFront / EffectsOnSides` 列表里；某次受击暴击按 `Roll` 抽中它后，在 `TimeOut` 秒内把**该单位自身**的视距上限压到 `MaxRange`。**10/10 的 `MaxRange` 恒 6000.0**（原始距离单位）；按 WGRD 距离换算 ×7/520（=÷74.285714）是 **80.77 m ≈ 80 m**。**10 个实例全部在用**（无孤儿、每对象恰 1 条入边；Front 7、Sides 3），覆盖 **7/9 个 CE、1,570/2,204 个单位**。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888
 │     Default → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles
 │       ├─ EffectsOnFront[0] #47343 ReduceIdentification  {5:5}  120 s  Token 'Optical failure'
 │       ├─ EffectsOnFront[1] #47344 LimitVision           {5:5}  120 s  MaxRange 6000.0 (→80.77 m)  [无 Token]
 │       ├─ EffectsOnFront[2] #47345 DisableShootInMotion {6:7}  120 s
 │       ├─ EffectsOnFront[3] #47346 LimitPrecision        {8:9}  60 s
 │       └─ EffectsOnFront[4] #47347 DisableShoot          {10:10} 60 s
 ├─ Modules["MouvementHandler"] → selector #22640 → #36088 → CriticalEffectModule → #34437（同对象）
 └─ Modules["ScannerConfiguration"] → selector #22899 → #36337（PorteeVision 260000→3500 m）
```

- 它是 `TCriticalEffect_*` 家族 15 类、133 个效果对象中的 10 个（10/133）；类 id 126。
- **概率不在本类**：暴击率在上游（如 `TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability`、地形 `TGameplayTerrain.CriticalEffectProbability`）；本类只是“被抽中后发生什么”的叶子效果，不带概率/触发字段。
- **本类只声明 4 个属性**（按声明顺序 / prop id）：`Roll`(725)、`TimeOut`(726)、`MaxRange`(727)、`Token`(887)。没有强度倍率/百分比、通道选择、叠层、识别或禁火字段。
- **没有出边**（4 个属性都不是 ObjectReference）；所有引用都是 `TCriticalEffectModuleDescriptor` 的 Effects* 列表 → 本类实例。
- **最常见误读**：6000 不是 6000 m，也不是 6 m；它只占 T-34 原视距（260000=3500 m）的 **2.31%**。旧浅层 02-defense 的 “520≈10 m” 是换算笔误（520=7.0 m，10 m≈743 raw）。

## 2. 声明属性（4/4，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 10/10 | 在 CE 表里被抽中的区间 | `{5:5}`×6、`{3:3}`×3、`{4:5}`×1；全部在 Bounds `{1:10}` 内；不是概率小数。见 §2.3 |
| **`TimeOut`** | `Float32` | 10/10 | 持续时间（秒） | 10×1、20×4、60×2、120×3；T-34 是 120。见 §2.2 |
| **`MaxRange`** | `Float32` | 10/10 | 视距上限（raw 距离） | **10/10 恒 6000.0 → 80.77 m**；这是本类的核心。见 §2.1 |
| **`Token`** | `LocalisationHash` | 6/10 | UI 提示文本哈希 | 4 个文本，只在船上；3 陆上 CE + Airplane 缺省。见 §2.4 |

### 2.1 `MaxRange` = 6000.0 raw = 80.77 m（10/10 恒等）

- **10/10 精确值都是 `6000.0`**，没有任何其它取值/缺省。Float32 直接写 6000，不是 5999.999 之类。
- **换算**：WGRD 通用距离 `米 = raw × 7/520 = raw ÷ 74.285714`（`docs/NDF_WEAPONS.md`、WGRD Mod Toolkit `values-and-ownership.md:12`）。`6000 × 7/520 = 80.7692 m`。社区写法会取整成 **80 m**。
- **社区数值互证**（읽기전용위키《워게임 시리즈》§4.6，注明参考 WGRD Critical Hits）：
  - `Optical Failure`：120 秒，“적 식별이 불가능해지며, 시야가 80m로 줄어든다”（不能识别敌人，视距缩到 80 m）。
  - `Radar Operator Killed / Radar Antenna Crippled`：60 秒，“시야가 80m로 줄어든다. CIW가 무력화되므로…”（视距 80 m，CIWS 失效）。
  - 数据恰好：三陆上 CE 的 Front `{5:5}` 上 LimitVision 120 s + 同槽 ReduceIdentification `'Optical failure'` 120 s；BoatMedium/Heavy 的 Front `'Radar operator killed'` 60 s。**换算、时长、文案三处都吻合**。
- **对照 T-34**：`ScannerConfiguration #36337.PorteeVision = 260000`（3500 m），6000 只占 **2.31%**（视距被压掉 97.69%）。覆盖的 1,570 个单位原 `PorteeVision` 全在 260000–416000 raw（3500–5600 m），6000 是它们的 **1.44%–2.31%**（见 §6）。
- **“上限 vs 直接赋值”未实测**：类名 `LimitVision` + 字段名 `MaxRange` + 社区“reduced to 80 m”都支持 **`min(原视距, MaxRange)` 的上限语义**；但若引擎是直接把视距设成 MaxRange，原视距小于 6000 的单位会被“提高”到 80.8 m。无原版样本可区分（所有受影响单位原值都 ≥ 260000）。→ LV-T2。
- **旧文档更正**：`02-defense.md` 写“`520`≈10 m”有误。520×7/520 = **7.0 m**；10 m ≈ **742.9 raw**。要完全致盲可用 520（7 m）或更小；0 / 负值 / 缺省的行为未知（LV-T9）。

### 2.2 `TimeOut` — 不是一律 120 s

| 秒 | 条数 | 在哪 |
|---:|---:|---|
| 10 | 1 | Airplane #56825（Front 4–5） |
| 20 | 4 | BoatMedium/BoatSmall/BoatHeavy 的 Sides 各 1；BoatSmall Front #55288 |
| 60 | 2 | BoatMedium/BoatHeavy Front（`Radar operator killed`） |
| 120 | 3 | ToutTerrain/Chenilles/Roues 的 Front（与 `Optical failure` 配对） |

- 范围 10–120 秒。T-34：`#47344.TimeOut = 120.0`，同槽 `#47343` 也是 120 s；社区 `Optical Failure: 120초` 对得上。
- 单位是秒，直接写数值。想更久就增大；0/负数/缺省/极长的边界未知（LV-T8）。重复触发是刷新、独立计时还是叠加也未知（LV-T7）。

### 2.3 `Roll` — 单对 `{lo:hi}` 闭区间

- 10/10 填；**没有 `None`**（`schema_reference.json` 的 `samples: ["None"]` 只是采样器没把 Map 渲染出来；回库全是单对 Int32→Int32）。
- 分布：**`{5:5}`×6、`{3:3}`×3、`{4:5}`×1**。分方向：Front = `{5:5}`×6 + `{4:5}`×1；Sides = `{3:3}`×3。全部 1≤lo≤hi≤10，且所在 CE 的 `Bounds` 全 `{1:10}`。
- 语义是“掷中区间”，不是概率小数/权重：若 1–10 均匀 d10，`{5:5}`=10%、`{3:3}`=30%、`{4:5}`=20%、`{1:10}`=100%（不是 5/10）。精确随机算法未实测（LV-T5）。
- **三陆上 CE 的 Front `{5:5}` 与 `TCriticalEffect_ReduceIdentification {5:5}` 同槽**（见 §3.3）。改区间时这对要一起考虑。

### 2.4 `Token` — 6/10，只在船上；4 条缺省

| Token（en 字典） | hash | 次数 | id / 位置 |
|---|---:|---:|---|
| `Radar operator killed` | 59119659438341 | 2 | #55260 BoatMedium Front；#55332 BoatHeavy Front |
| `Radar antenna crippled` | 59119659438407 | 2 | #55266 BoatMedium Sides；#55338 BoatHeavy Sides |
| `Smoke on bridge` | 59119659438410 | 1 | #55288 BoatSmall Front |
| `Spotter crew stunned `（**末尾有空格**） | 59119659438467 | 1 | #55294 BoatSmall Sides |

- **缺省 4 个**：#47307、#47344、#48032（三陆上 CE 的 Front）与 #56825（Airplane Front）。无 Token 不影响效果（推断；4/10 原版如此）——只是没有它自己的提示。
- **T-34 的 `'Optical failure'` 不是 LimitVision 的 Token**：它来自同槽 `#47343 TCriticalEffect_ReduceIdentification`。LimitVision `#47344` 自己没有 Token。三陆上 CE 都是这样。
- **Airplane `#56825` 没有任何同槽文本**：4–5 档的视距压制很可能是“静默”的（若确实生效）。社区固定翼状态列表也没写它（LV-T11）。
- Token 是 UI 文案（推测），不是效果类型/强度/触发条件；与强度解耦（本类里 `Radar operator killed` = 60 s/80 m，`Smoke on bridge` = 20 s/80 m，不能靠 Token 推时长/通道）。删/换/不写的边界见 LV-T6。

## 3. 10 个实例的分布（全量回库）

### 3.1 方向 × CE 矩阵

| CE | Front | Sides | Rear | Terrain | LimitVision 合计 | 使用该 CE 的单位数 |
|---|---:|---:|---:|---:|---:|---:|
| `#34411` ToutTerrain | 1 | 0 | 0 | 0 | **1** | 436 |
| `#34437` Chenilles（T-34） | 1 | 0 | 0 | 0 | **1** | 774 |
| `#35338` Roues | 1 | 0 | 0 | 0 | **1** | 49 |
| `#43388` BoatMedium | 1 | 1 | 0 | 0 | **2** | 10 |
| `#43401` BoatSmall | 1 | 1 | 0 | 0 | **2** | 12 |
| `#43434` BoatHeavy | 1 | 1 | 0 | 0 | **2** | 10 |
| `#43694` Helico | 0 | 0 | 0 | 0 | **0** | 262 |
| `#45192` Airplane | 1 | 0 | 0 | 0 | **1** | 279 |
| `#34537` Infanterie | 0 | 0 | 0 | 0 | **0** | 372 |
| **合计** | **7** | **3** | **0** | **0** | **10** | **2,204** |

- 10 条全部有入边、全部可达（无未用/孤儿）；**每对象恰 1 条入边**，没有跨 CE 或同 CE 两个列表共享。
- **带 LimitVision 的 7 个 CE 覆盖 1,570/2,204 单位（71.23%）**：436+774+49+10+12+10+279。Helico（262）+ Infanterie（372）= 634 单位没有任何 LimitVision。
- 每个带 LimitVision 的 CE，它在 **Front 的 index 1**、**Sides 的 index 0**（固定槽位，复制时保持列表顺序）。
- 有 Front 条目的 7 个 CE 才带 LimitVision；**Rear / Terrain 从未出现**（不是遗漏了某张表，是全库 0 条）。船是唯一同时有 Front + Sides 的车型。

### 3.2 10 条全表

`方向[idx]` 是该对象在 CE 对应 `Effects*` List 里的下标。

| CE（简称） | 方向[idx] | id | Roll | TimeOut | MaxRange | Token | 单位 |
|---|---|---:|---|---:|---:|---|---:|
| ToutTerrain | Front[1] | 47307 | 5–5 | 120 | 6000.0 | — | 436 |
| Chenilles | Front[1] | **47344** | 5–5 | 120 | 6000.0 | — | 774 |
| Roues | Front[1] | 48032 | 5–5 | 120 | 6000.0 | — | 49 |
| BoatMedium | Front[1] | 55260 | 5–5 | 60 | 6000.0 | Radar operator killed | 10 |
| BoatMedium | Sides[0] | 55266 | 3–3 | 20 | 6000.0 | Radar antenna crippled | 10 |
| BoatSmall | Front[1] | 55288 | 5–5 | 20 | 6000.0 | Smoke on bridge | 12 |
| BoatSmall | Sides[0] | 55294 | 3–3 | 20 | 6000.0 | Spotter crew stunned （尾随空格） | 12 |
| BoatHeavy | Front[1] | 55332 | 5–5 | 60 | 6000.0 | Radar operator killed | 10 |
| BoatHeavy | Sides[0] | 55338 | 3–3 | 20 | 6000.0 | Radar antenna crippled | 10 |
| Airplane | Front[1] | 56825 | 4–5 | 10 | 6000.0 | — | 279 |

**参数签名只有 6 种**（同值≠同一对象）：

| Roll | TimeOut | Token | 次数 | 对象 |
|---|---|---:|---:|---|
| 5–5 | 120 | — | 3 | #47307 / #47344 / #48032 |
| 5–5 | 60 | Radar operator killed | 2 | #55260 / #55332 |
| 5–5 | 20 | Smoke on bridge | 1 | #55288 |
| 3–3 | 20 | Radar antenna crippled | 2 | #55266 / #55338 |
| 3–3 | 20 | Spotter crew stunned （尾随空格） | 1 | #55294 |
| 4–5 | 10 | — | 1 | #56825 |

### 3.3 同槽重叠（Roll 区间）

只有 3 个陆上 CE 的 `EffectsOnFront` 有重叠，且是**完全相同**的区间的并列：

| CE | Roll | LimitVision | 同槽的另一条 |
|---|---:|---|---|
| `#34411` ToutTerrain | `{5:5}` | #47307（120 s，6000，无 Token） | #47306 `ReduceIdentification`（120 s，Token `Optical failure`） |
| `#34437` Chenilles | `{5:5}` | #47344（同上） | #47343 `ReduceIdentification`（同上） |
| `#35338` Roues | `{5:5}` | #48032（同上） | #48031 `ReduceIdentification`（同上） |

- **这正是社区说的 `Optical failure`**：`ReduceIdentification` 负责“120 秒不能识别敌人”，`LimitVision` 负责“视距 80 m”；一对同槽同 120 秒。T-34 的提示文案来自 `#47343`，不是 `#47344`。
- 其余 7 条 LimitVision（3 船 Front + 3 船 Sides + Airplane Front）与同方向其它效果**无 Roll 重叠**。
- 同槽两条是否同时生效（还是随机择一）未实测 —— 若择一，就不会出现社区的“同时不能识别 + 80 m”；强推测是都生效（LV-T4/T5；CE 的 CM-T2/T3）。

## 4. T-34-85M（#19914）的那一条 LimitVision

```text
Unit_T34_85M #19914
 → Modules['CriticModule'] → TModuleSelector #20888
   (ControllerName='CriticalEffectController', Selection=[#34410], Default=#34437)
 → TCriticalEffectModuleDescriptor #34437 'CriticalEffectModule_Chenilles'（774 单位共享）
 → EffectsOnFront[1] → #47344 TCriticalEffect_LimitVision
      Roll {5:5} · TimeOut 120.0 · MaxRange 6000.0 · Token 缺省
 同单位 Modules['MouvementHandler'] → selector #22640 → TMouvementHandlerLandVehicleDescriptor #36088
   → CriticalEffectModule = #34437（同一对象）
```

T-34 的正面 5 条（`EffectsOnFront` 长度 5，1–4 段为空）：

| idx | id | 类 | Roll | TimeOut | 其他 | 备注 |
|---:|---:|---|---|---:|---|---|
| 0 | 47343 | `ReduceIdentification` | 5–5 | 120 | Token `Optical failure` | 与 LimitVision 同槽；文案来自它 |
| **1** | **47344** | **`LimitVision`** | **5–5** | **120** | **MaxRange 6000.0，无 Token** | **本档案唯一 T-34 实例** |
| 2 | 47345 | `DisableShootInMotion` | 6–7 | 120 | Token `Stabilization malfunctioning` | — |
| 3 | 47346 | `LimitPrecision` | 8–9 | 60 | Limitation 0.05，Token `Firing computer reset` | — |
| 4 | 47347 | `DisableShoot` | 10–10 | 60 | Token `Weapons jammed` | — |

- **T-34 只有这一条 LimitVision**；`EffectsOnSides / EffectsOnRear / EffectsFromTerrain` 里都没有。从侧面/后面打暴击不会看到 LimitVision；它的触发方向是**正面**。
- 该 CE 被 **774 个单位**共享（`#20888` 也是 774）；`#36088` / `#22640` 只服务 83 个单位，`#34437` 还被 98 个 `TMouvementHandlerLandVehicleDescriptor` 的 `CriticalEffectModule` 指向（全库 2,204/2,204 单位两条入边同 CE，0 mismatch）。
- T-34 的 scanner：selector `#22899` → `#36337`（**24 单位共享**）：`PorteeVision 260000`（3500 m）、`DetectionTBA 364000`（4900 m）、`SpecializedDetections {4:416000（5600 m）, 6:1040000（14000 m）}`、无 `PorteeVisionTBA`、`OpticalStrength 40`、`OpticalStrengthAltitude 20`、`UnitType 1`。
- `data/editor/project.json`（meta.schema=`wargame-rd-131544`，206 个模块）里有 `tcriticaleffect_limitvision_47344`（`Roll: {$map:[[5,5]]}`、`TimeOut:120.0`、`MaxRange:6000.0`）与 CE `tcriticaleffectmoduledescriptor_34437.EffectsOnFront[1]` 的 `$ref`。路径：Unit_T34_85M → CriticalEffectController (#34437) → EffectsOnFront[1] #47344。

## 5. 引用关系与共享

- **出边 0**：4 个声明属性都不是 ObjectReference。
- **入边 10 条**：对全库 126,019 个对象的所有属性递归扫 ObjectReference（含 List/Map/MapList 嵌套），命中这 10 个 id 的边恰 10 条，**每对象恰好 1 条**；全部来自 `TCriticalEffectModuleDescriptor` 的 `EffectsOnFront`（7）/ `EffectsOnSides`（3）；`EffectsOnRear` / `EffectsFromTerrain` 0 条。无其它类/属性入边，无未用/孤儿对象。
- **对象级无共享**：没有哪个 LimitVision 被两个 CE/两个列表共用（1 边/对象）。
- **表级共享很重**：对象只服务其所在 CE；CE 被大量单位共享：

| CE | 对象 | 单位数 | 说明 |
|---|---|---:|---|
| ToutTerrain #34411 | #47307 | 436 | 陆上 1 条，Front[1] |
| Chenilles #34437 | #47344 | **774** | T-34 所在；Front[1] |
| Roues #35338 | #48032 | 49 | 陆上 1 条，Front[1] |
| BoatMedium #43388 | #55260 / #55266 | 10 | Front[1] + Sides[0] |
| BoatSmall #43401 | #55288 / #55294 | 12 | Front[1] + Sides[0] |
| BoatHeavy #43434 | #55332 / #55338 | 10 | Front[1] + Sides[0] |
| Airplane #45192 | #56825 | 279 | Front[1] |
| **合计** | **10 条** | **1,570** | 71.23% 的 2,204 单位 |

- **无 LimitVision 的 CE**：Helico #43694（262 单位）、Infanterie #34537（372 单位）。两者都真实存在效果对象（Helico 有 11 条，Infantry 四张表全缺省），只是没有 LimitVision。
- 值级重复：10 条只有 6 种参数签名；同值对象是独立 id，改一个只影响其所在 CE（但会波及该 CE 的全部单位）。
- **T-34 的 `#47344` 改动会影响 774 个单位**（所有使用 `#34437` 的履带/两栖履带单位）。只测一台必须 clone CE + 效果 + 两条入边（见 §8.2）。

## 6. 与 TScannerConfiguration.PorteeVision 的对照

`TScannerConfigurationDescriptor`（99 实例）是单位的观瞄参数卡；`PorteeVision` 是通用/地面视野的**原始距离输入**（×7/520→米），不是保证发现距离（还要过地形/隐蔽/光学检定）。本类只有 `MaxRange` 一个数值，没有“通道”选择字段。

| T-34 `#36337` 字段 | raw | 换算 | 若被 LimitVision（6000 raw）钳住 |
|---|---:|---:|---:|
| `PorteeVision` | 260000 | 3500 m | **80.77 m**（−97.69%） |
| `DetectionTBA` | 364000 | 4900 m | 未知（若也钳 → 80.77 m） |
| `PorteeVisionTBA` | 缺省 | — | 未知（T-34 本来没有） |
| `SpecializedDetections[4]` | 416000 | 5600 m | 未知（若也钳 → 80.77 m） |
| `SpecializedDetections[6]` | 1040000 | 14000 m | 未知（若也钳 → 80.77 m） |
| `OpticalStrength` / `OpticalStrengthAltitude` | 40 / 20（档位） | — | 不是距离；是否受影响未知 |
| `SpecializedOpticalStrengths` | `{6:40}`（档位） | — | 同上 |

**覆盖单位的 `PorteeVision`（1,570 单位加权）**

| raw | 米 | 单位数 | 6000 占原值 |
|---:|---:|---:|---:|
| 260000 | 3500 | 1506 | 2.31% |
| 312000 | 4200 | 17 | 1.92% |
| 338000 | 4550 | 5 | 1.78% |
| 364000 | 4900 | 33 | 1.65% |
| 390000 | 5250 | 3 | 1.54% |
| 416000 | 5600 | 6 | 1.44% |

- **所有 1,570 个单位都有 scanner 配置，且原 PorteeVision 全部 ≥ 3500 m**；6000 raw 仅相当于基线的 **1.44%–2.31%**，全部会被压低。被压的是 **单位自己的视野**（受害单位看得少），不是“敌人更难发现它”的隐蔽。
- 其它通道（加权）：`DetectionTBA` = 364000×1569 / 624000×1；`PorteeVisionTBA` = 364000×279（全是 Airplane）/ 缺省 1291；`SpecializedDetections[4]` = 416000×1104 / 780000×186 / 2340000×279 / 缺省×1；`[6]` = 1040000×1297 / 520000×257 / 364000×7 / 416000×4 / 缺省×5。
- **未定**：`LimitVision` 是否只钳 `PorteeVision`，还是连 `DetectionTBA / PorteeVisionTBA / SpecializedDetections` 也一起钳。名字和社区“80 m”主要指 `PorteeVision`；但 Fandom 对舰船 `Radar Operator Killed` 的描述是“cannot operate radar-based weapons and/or CIWS may be nonfunctional. Air spotting range may also be reduced”，提示可能影响更广。→ LV-T3 / LV-T10。
- 另：`TModernWarfareScannerModuleDescriptor.VisibilityRollRule` 是“发现后识别”的概率，不由本类直接改；`ReduceIdentification` 才是同槽的识别效果。

## 7. 社区资料对照：数值语义怎么定下来

| 社区条目（来源） | 社区给的数值 | 对应 NDF（例） | 是否对上 |
|---|---|---|---|
| Optical Failure（읽기전용위키 §4.6） | 120 s；不能识别敌人；视距 **80 m** | T-34 前 `{5:5}`：#47343 `ReduceIdentification`（120 s，Token `Optical failure`）+ #47344 `LimitVision`（120 s，6000=80.77 m） | ✅ 数值/时长/同槽；是**两条一组** |
| Radar Operator Killed（同上） | 60 s；视距 **80 m**；CIWS 无力化 | BoatMedium #55260 / BoatHeavy #55332：Front `{5:5}`，60 s，6000，Token `Radar operator killed` | ✅（CIWS 效果数据里无字段，未证） |
| Radar Antenna Crippled（同上） | 60 s；视距 **80 m** | BoatMedium #55266 / BoatHeavy #55338：Sides `{3:3}`，**20 s**，6000，Token `Radar antenna crippled` | ⚠️ 80 m/文本对得上；**时长 60 vs 20 s 不一致** |
| Smoke on bridge（仅 NDF） | — | BoatSmall #55288：Front `{5:5}`，20 s，6000，Token `Smoke on bridge` | wiki 未列 |
| Spotter crew stunned（仅 NDF） | — | BoatSmall #55294：Sides `{3:3}`，20 s，6000，Token `Spotter crew stunned `（尾随空格） | wiki 未列 |
| 固定翼状态列表（同上） | Radar malfunctioning 10 s、HUD failure 20 s、Kerosene leak 10 s、Critical incendiary、Turbine failure | Airplane Front[1] **#56825 LimitVision** `{4:5}`，10 s，6000，**无 Token**；邻项 #56824（1–3，`Radar malfunctioning`）、#56827（8–10，`HUD failure`）都在 | ⚠️ 邻项对得上；**4–5 档的 LimitVision 没被列入** |
| Wargame Fandom「Damage」（fetch 超时，仅搜索摘要） | Radar Operator Killed：ship cannot operate radar-based weapons and/or CIWS may be nonfunctional; air spotting range may also be reduced. Optical Failure：cannot see or fire until timer. Radar Malfunctioning：planes only；reduces air spotting range. | 支持“视距/雷达武器/对空视野”相关；光学故障是组合效果 | 定性支持；不能逐项归到 LimitVision 字段 |
| [Eugen 官方 Damage 页](http://www.wargame-rd.com/en/rd-gameplay-damage.html)（已 fetch） | `Faulty optics: firing impossible`、`Jammed weapon…`、`Crew KO…`、`Gearbox hit…` 等列表 | 只给机制概述，**没有 80 m、没有数字、没有 LimitVision 字段** | 仅定性；`Faulty optics` 是光学类状态统称 |

- **带数字的来源**是 [읽기전용위키（나무위키 미러）《워게임 시리즈》§4.6 상태이상](https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88)，它注明参考了 **WGRD Critical Hits** 文档（Google Docs 本次连接超时打不开）。它给出 Optical Failure = 120 s / 80 m、舰船雷达状态 = 60 s / 80 m，恰好和本库 6000×7/520=80.77 m、以及 120/60 s 的槽位对得上。
- **与当前 build 的差异**：wiki 把 Radar antenna crippled 也写 60 s（本库 Sides 是 20 s）；wiki 没列 BoatSmall 的 `Smoke on bridge`/`Spotter crew stunned `；固定翼列表没有 4–5 档 LimitVision。以 NDF 为准，需 LV-T10/T11 实测；不排除 wiki 用了旧版/只列典型条目。
- **查不到直接字段说明**：WGRD-Mod-Toolkit 的 `parameters/units.md`、`movement-sensors.md`、`values-and-ownership.md` 与 rd_mod 文档 grep `LimitVision` 0 命中（Toolkit 只有燃料 `LossRatio/TimeOut` 公式和 scanner 字段清单，没有 `TCriticalEffect_*` 逐字段说明）；archive 里的 `LimitVision` 只命中 RTTI（`re_rtti.txt:8456`：`TCriticalEffect_LimitVision@IA@Eugen`）、旧 bigmek 数据与旧 JSON；ResidentMario《Internal Mechanics Manual》的 `TCriticalEffectModuleDescriptor` 节直接说 “we will omit further details”。所以 **80 m 是社区转引数值 + 数据换算**，不是官方文档。

## 8. 怎么用 / 怎么改

### 8.1 选模板

| 场景 | 推荐模板 | 说明 |
|---|---|---|
| T-34 / 履带（主模板） | **`#47344`**（Chenilles Front[1]，`{5:5}`，120 s，6000，无 Token） | 与 #47343 `Optical failure` 同槽；全地形 #47307、轮式 #48032 同值 |
| T-34 / 履带（只想改数值） | clone `#47344` → LV'，并 clone CE `#34437` | 不能只改 #47344（774 单位） |
| 船（中/重） | BoatMedium `#55260`（Front 5:5 / 60 s / `Radar operator killed`）+ `#55266`（Sides 3:3 / 20 s / `Radar antenna crippled`）；BoatHeavy `#55332` + `#55338` | 三船不是一套数；BoatSmall 另有一套 |
| 船（小） | BoatSmall `#55288`（Front 5:5 / 20 s / `Smoke on bridge`）+ `#55294`（Sides 3:3 / 20 s / `Spotter crew stunned `） | 20 s 版本；无 `Radar operator killed` |
| 飞机 | `#56825`（Airplane Front，4–5 / 10 s / 无 Token） | 唯一飞机版；社区列表未列；可能静默 |
| 直升机 / 步兵 | — | CE 里没有 LimitVision（也没有替代类） |

### 8.2 NDF 级：只改 T-34 一台（推荐流程）

1. **clone CE** `#34437` → CE'（保留 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName='CriticalEffectModule_Chenilles'`、`Bounds {1:10}`、`TerrainCriticalEffectTimer` 与四个 Effects 列表的长度/顺序）。**不要原地改 `#34437`（774 单位）**。
2. **clone 要改的 LimitVision**（如 `#47344`）→ LV'，只改 `MaxRange` / `TimeOut` / `Roll`（`Token` 可选）；在 CE' 的 `EffectsOnFront[1]` 把旧引用换成 LV'。
3. **clone selector** `#20888` → S'，`S'.Default = CE'`，把 `Unit_T34_85M.Modules['CriticModule']` 的 selector 换成 S'。
4. **另一条入边也接到 CE'**：clone `TMouvementHandlerLandVehicleDescriptor #36088` → MH'，`MH'.CriticalEffectModule = CE'`；clone 其 selector `#22640` 并把 unit 的 `MouvementHandler` 换到新 selector。全库原版 2,204/2,204 单位两条入边指向同一 CE，只改一边会留下旧表。
5. `python core\unit_editor.py check` 校验。（以上细节同 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) §6/§8。）

> `#34437` / `#20888` 各 774 单位；`#36088` / `#22640` 各 83 单位。全库还有 98 个 MH 描述符指向 `#34437`——所以“只改 T-34”必须克隆 CE、效果、selector、MH 四层。

### 8.3 在 `project.json` / `/unit` 页改（当前仓库）

- `data/editor/project.json`（meta.schema=`wargame-rd-131544`，**206 个模块**）现在是 T-34 整图：已有 `tcriticaleffect_limitvision_47344`（`Roll: {$map:[[5,5]]}`、`TimeOut: 120.0`、`MaxRange: 6000.0`）与 CE `tcriticaleffectmoduledescriptor_34437`；CE 的 `EffectsOnFront[1]` 是 `$ref` 到它；`tmouvementhandlerlandvehicledescriptor_36088.CriticalEffectModule` 也 ref 同一个 CE。
- 命令行示例：

```powershell
python core\unit_editor.py clone-module tcriticaleffect_limitvision_47344 --id g_lv
python core\unit_editor.py set g_lv MaxRange 520
python core\unit_editor.py set g_lv TimeOut 30

python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# 用 /unit 模块页的「接引用 / 移除引用」把 g_ce 列表里的旧 LV 换成 g_lv；
# 或 set g_ce EffectsOnFront 'json:[{"$ref":"g_lv"},{"$ref":"tcriticaleffect_reduceidentification_47343"},...]'（保留其它条目）

python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule '@g_ce'
# 再把 Unit_T34_85M 的 CriticalEffectController → g_ce、MouvementHandlerController → g_mh
python core\unit_editor.py check
```

- `/unit` 页：`Unit_T34_85M` → 模块页 `TCriticalEffectModuleDescriptor #34437` → 点 `EffectsOnFront[1]` 的 `#47344` 进入 LimitVision 对象页 →「克隆此模块」→ 改属性 → 回 CE 页把引用换成克隆体。右侧 KB 会显示本档案。
- 当前 project 只是编辑草稿，**还没导出回 NDF**；要进游戏仍需导出器/社区工具。`check` 的既有 warnings（GhostManager/Cadavre 等）与本类无关。

### 8.4 常见需求速查

| 想要 | 改什么 | 提示 |
|---|---|---|
| T-34 每次正面暴击都致盲 | clone CE + `#47344`；`Roll {5:5}→{1:10}`；把 CE'.EffectsOnFront 清到只剩 LV'（或同时决定 #47343 的去留） | 同槽还有 ReduceIdentification；隔离后才好归因（LV-T1/T4） |
| 更狠：几乎全盲 | `MaxRange 6000→520`（**7 m**）或更小 | 不是 10 m！10 m≈743 |
| 更弱：只限到 700 m | `MaxRange→52000` | 原单位 3500–5600 m；比原值大应无感（未测） |
| 更久 / 更短 | `TimeOut 120→300 / 30` | 单位秒；0/负数未测 |
| 改变触发概率 | `Roll` 区间（`{1:10}`=100%、`{5:5}`≈10% 若均匀 d10） | 在 CE.Bounds {1:10} 内；注意同槽 |
| 换提示文字 | `Token` 换一个 LocalisationHash；或不写 | 只影响 UI（推测）；`Spotter crew stunned ` 尾随空格要照原样 |
| 让某单位彻底没有此效果 | clone CE，删对应 Effects 列表项 | 不要删共享 CE 里的条目；别用 `MaxRange=0` 赌“没效果” |
| 给船 / 飞机用 | 选 §8.1 对应模板 | 数值/Token 不同；飞机可能静默 |
| 给 Rear / Terrain 加 | clone CE，在对应列表新增引用 | 原版无样本；触发机制未验证（LV-T12） |

## 9. 坑（必须记住）

1. **6000 不是 6000 m、也不是 6 m**：`MaxRange` 是内部 raw 距离，×7/520 后 6000.0 = **80.77 m（≈80 m）**；T-34 原 `PorteeVision 260000`=3500 m，只剩 2.31%。旧 02-defense 的 “520≈10 m” 是笔误——520=7.0 m，10 m≈743 raw。
2. **是绝对上限，不是减量/百分比**：`LimitVision/MaxRange` 与社区 “vision reduced to 80m” 指向 `min(原视距, MaxRange)` 的 cap；不是减 6000、不是乘倍率。若 MaxRange 比原视距还大，预期无感（未实测，LV-T2）。
3. **对象 1:1，CE 重共享**：10 个对象各 1 条入边，但所在 CE 给成百上千单位共用——`#47344` 经 `#34437` 作用于 **774** 个单位；`#34437/#20888` 各 774，`#36088/#22640` 各 83。不要原地改共享对象。
4. **只改一台要同步两条入边**：clone CE `#34437`→CE'；clone `#47344`→LV' 并替换 `CE'.EffectsOnFront[1]`；clone selector `#20888`→S'（Default=CE'）；clone MH `#36088`→MH'（CriticalEffectModule=CE'）及其 selector `#22640`。原版 2,204/2,204 单位两条入边同 CE；只改一条会留下旧表。
5. **T-34 只有 Front 有 LimitVision**：侧面/后面/地形没有；从侧后打暴击不会看到它。正面 5 条里它在 index 1（Roll 5），其余为 ReduceIdentification / DisableShootInMotion / LimitPrecision / DisableShoot（Roll 1–4 空）。
6. **别把 `Optical failure` 当成 LimitVision 的 Token**：T-34 的 `#47344` 没有 Token；文案来自同槽 `#47343 TCriticalEffect_ReduceIdentification`（`{5:5}`/120 s）。三陆上 CE 都如此。改 Roll/删条目时这对“Optical failure 两半”要一起考虑。
7. **4/10 没有 Token 不等于没效果**：3 个陆上 CE 与 Airplane 的 LimitVision 都不写 Token；无 Token 仍有效（推断），只是没有自己的提示。飞机 4–5 档因此很可能是“静默致盲”（若确实生效）。
8. **Token 是 UI 文本不是类型/强度**：6/10 只有 4 个文本；`Spotter crew stunned ` 末尾有空格，hash `59119659438467`。同文本同 hash；别把相邻类（ReduceIdentification 的 `Optical failure`）混进来。
9. **TimeOut 不是一律 120 s**：陆上 120、BoatMedium/BoatHeavy Front 60、BoatSmall Front 20、三船 Sides 20、Airplane 10。照抄时按模板；改时长写 `TimeOut`（秒）；0/负值/缺省未知（LV-T8）。
10. **Roll 是 `{lo:hi}` 闭区间，不是概率/权重**：本类 `{5:5}`×6、`{3:3}`×3、`{4:5}`×1，全在 CE.Bounds `{1:10}` 内；`{5:5}` 只占 1/10（若均匀 d10），不是 5/10。同向同区间原版可出现多条（三陆上 Front 5:5 与 ReduceIdentification）。
11. **不是所有 CE/方向都有**：只有 7/9 个 CE、1,570/2,204 单位；Helico（262）与 Infanterie（372）完全没有；Rear/Terrain 为 0。给这些表添 LimitVision 是未验证改动（LV-T12）。
12. **社区表有差异，以 NDF 为准**：wiki 写 Radar antenna crippled 60 s，本库 Sides 是 20 s；wiki 未列 Smoke on bridge / Spotter crew stunned；固定翼列表也没有 4–5 的 LimitVision。需实测确认是本 build 的差异还是 wiki 的概值。
13. **别把它当“禁火/禁识别/隐蔽”**：它只压自己的视距；禁火是 `TCriticalEffect_DisableShoot`，限精度是 `LimitPrecision`，降识别是 `ReduceIdentification`；不是让敌人更难发现你（不是 stealth）。官方 “Faulty optics: firing impossible” 把几种光学故障混着说，不能归到本类字段。
14. **限制哪些探测通道未定**：`TScannerConfiguration` 有 `PorteeVision / DetectionTBA / PorteeVisionTBA / SpecializedDetections` 四套距离；名字与 wiki 的 80 m 主要指 `PorteeVision`，但 Fandom 的舰船描述（雷达/CIWS 失效、对空视野下降）暗示可能更广。只按 `PorteeVision` 算数值前先做 LV-T3/T10。
15. **新克隆对象的命名/调试名**：10 个原版对象都没有 `ClassNameForDebug`、无 `_ShortDatabaseName`、无 `ControllerName`；project 里的 `tcriticaleffect_limitvision_<id>` 只是项目惯例。
16. **project.json 只是草稿**：当前 project 只有 T-34 的 `tcriticaleffect_limitvision_47344` 与 CE `#34437` 的 `$ref`；克隆后要替换 CE 列表引用并同步 MouvementHandler/selector 链（对象页的接引用/移除引用），改完跑 `unit_editor.py check`；尚未导出回 NDF。

## 10. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **LV-T1** | 基本效果与时长（旧 D21） | 复制 T-34；clone CE `#34437`→CE'、`#47344`→LV'；CE'.EffectsOnFront 只留 LV'（`{1:10}`、TimeOut 30、MaxRange 6000）；两条入边接 CE'。正面打至暴击，把静止敌方地面单位从 3.5 km 移近，记首次被发现距离与恢复 | 对照 3500 m → 暴击后 **约 80 m**、30 s 后恢复 → 支持上限+换算；若仍 3500 或变成 6000 m，需重解 |
| **LV-T2** | MaxRange 换算 + 上限 vs 赋值 | 同上五臂只改 MaxRange：520（7 m）、6000（80.8 m）、52000（700 m）、260000（3500 m=T-34 原值）、520000（7000 m）；测首次发现距离 | 前三条 ≈7/81/700 m → ×7/520；D 仍 3500；E 仍 3500 → `min` 上限，E 升 7000 → 直接赋值 |
| **LV-T3** | 钳哪些探测通道 | clone T-34 + CE' + 只留 LV'（6000/{1:10}/120 s）；触发后分别测对地面（PV 3500）、直升机（TBA 4900）、固定翼（Spec[4] 5600）、舰（Spec[6] 14000）的首次发现距离；Airplane 测 PVTBA（4900） | 只钳 PV → 仅地面 3500→≈81；全钳 → 全 ≈81；部分按实记。解释舰船 CIWS/雷达失效 |
| **LV-T4** | 与 ReduceIdentification 的 5:5 同槽 | clone T-34 + CE'：A 原样两条 `{5:5}/120 s`；B 只 ReduceIdentification（`{1:10}`）；C 只 LimitVision（`{1:10}`）；正面打至暴击，记文本、识别、视距、时长 | A = 文本+不能识别+81 m/120 s（社区 Optical failure）；B 有文本无视距降；C 视距 81 m 无文本/仍识别（静默） |
| **LV-T5** | Roll 是否 d10 区间概率 | clone T-34 + CE'，只留 LimitVision；三臂 Roll `{1:10}`、`{5:5}`、`{1:3}`；每臂 ≥30 次正面暴击，统计视距 ~81 m 的出现率 | 100% / ≈10% / ≈30% → 支持均匀 d10；不符则重解 Roll |
| **LV-T6** | Token 是否可选 UI | clone T-34 + CE'，只留 LV'（`{1:10}`/120 s/6000）：A 无 Token；B 补 `Smoke on bridge`（hash 59119659438410）；C 原版链（含 #47343）。正面暴击，记提示与视距 | A 有效但静默；B 有文字且有效；C 显示 `Optical failure`（来自 #47343）。若 A 不生效/删换影响效果 → Token 不只是 UI |
| **LV-T7** | 重复触发 / 两条 LimitVision | clone T-34 + CE'；EffectsOnFront 放两条 LV 克隆（都 `{1:10}`）：L1=6000/60 s、L2=52000/30 s。暴击一次看起效上限与时长；15 s 后再暴击看刷新/独立/最严；隔 180 s 复核 | 判定上限合并规则（min/列表序/最后生效）与重复触发语义；记录 81 m 与 700 m 的时间线 |
| **LV-T8** | TimeOut 边界/计时 | clone T-34 + CE' 只留 LV'（`{1:10}`/6000）；臂：0、−1、0.5、3600、删 TimeOut；正面暴击后测首次发现距离；另在 120 s 臂暴击后静止 60 s 再动 | 0.5 s≈立即恢复、3600=长时；0/−1/缺省未知（立即/永久/忽略/报错）；静止是否计时 → 绝对秒数 vs 活动时钟 |
| **LV-T9** | MaxRange 边界 | clone T-34 + CE' 只留 LV'（`{1:10}`/120 s）；臂：0、−1、未写、1、520（7 m）；暴击后测首次发现距离/能否开火 | 1→≈0.013 m（全盲）、520→7 m；0/−1/缺省未知（全盲/被 clamp/忽略/回退/报错）。若 0 无效，不能拿 0 当致盲 |
| **LV-T10** | 舰船雷达/CIWS 后果（社区说法） | 选带雷达制导武器或 CIWS 的船（如 `Unit_Nanuchka_III`、`Unit_Sovremenny`，CE #43388/#43434）；clone CE + LimitVision，触发 Front/Side 暴击；记录 >81 m 敌机时 SAM/CIWS 是否开火/拦截、对空探测/面板、恢复时间 | 若 LimitVision 单独即可废掉 CIWS/SAM → 影响不只 PorteeVision；若不影响 → wiki 说法另有来源/旧版/仅部分舰 |
| **LV-T11** | 飞机 #56825 的实际作用与静默 | clone `Unit_A10_Thunderbolt_II`（CE #45192）→ CE'，只留 `#56825`（`{1:10}`/10 s/6000）；正面暴击，测对地/PVTBA 发现距离是否 10 s 内 ≈81 m 后恢复；记有无文案 | 预期 10 s 视距 ≈81 m、无文案（无 Token+无同槽文字）。完全无变化 → 4–5 档可能无效/被忽略；有隐藏文字则记录 |
| **LV-T12** | 加进 Rear/Terrain 是否生效 | clone T-34 + CE'：A 在 EffectsOnRear 增 LV'（`{1:10}`）；B 在 EffectsFromTerrain 增 LV'（`{1:10}`）；删原正面 LimitVision；背击/森林泥地行驶触发后测视距 | 通用则生效（≈81 m）；不生效 → 方向白名单/另有条件。地形概率在 `TGameplayTerrain.CriticalEffectProbability`（仅 5/31 地形，0.01–0.02），可在 ForetDense/ForetLegere 行驶 |

## 11. 未决问题（open_questions 摘要）

1. **MaxRange 的运行时语义**：`min(原视距, MaxRange)` 的上限，还是直接把视距设为 MaxRange？原视距 <6000 的新单位会不会反而被“提高”到 80.8 m？→ LV-T2。
2. **限制哪些通道**：只钳 `TScannerConfiguration.PorteeVision`，还是也钳 `DetectionTBA`、`PorteeVisionTBA`、`SpecializedDetections`、识别/光学强度？社区说舰船 Radar Operator Killed 会让雷达武器/CIWS 失效，可能不止 PorteeVision。→ LV-T3/T10。
3. **换算是否直接适用**：社区 80 m 与 6000×7/520 完全吻合，但没人直接测过 MaxRange 的米数，也未验证是否取整为 80 m。→ LV-T1/T2。
4. **Roll 精确算法**：是否按 Bounds `{1:10}` 均匀抽整数；空洞是否无效果；同方向同区间多条是否全部生效？三陆上 Front 5:5 上 LimitVision 与 ReduceIdentification 并列（Optical failure 的两半）。→ LV-T4/T5（及 CE 的 CM-T2/T3）。
5. **重复触发 / 两条 LimitVision**：刷新 TimeOut、独立计时，还是取最严/叠加？不同 MaxRange 的两条同中时用哪一个？→ LV-T7。
6. **TimeOut 边界与计时**：0、负数、缺省、极长；静止/维修/暂停是否计时；到期是瞬时恢复还是渐变；维修会不会提前解除？→ LV-T8。
7. **MaxRange 边界**：0、负数、缺省、极小（1）时是“全盲”“忽略”“回退原视距”还是报错？是否有下限 clamp？→ LV-T9。
8. **Token 与静默**：4/10 没有 Token；删/换 Token 是否真的只影响文案？飞机 #56825 没有同槽文字，是否真的一声不响？T-34 的 `Optical failure` 实际来自 #47343。→ LV-T6/T11。
9. **飞机 4–5 档是否有效**：社区固定翼列表没有“视距 80 m”条目；数据 #56825 有 MaxRange 6000/10 s 但 0 Token。是隐藏触发、旧版残留，还是被引擎忽略？→ LV-T11。
10. **舰船数据与社区表不同**：wiki 把 Radar operator killed / Radar antenna crippled 都写 60 s、80 m、CIWS disabled；本库 Front 的 Radar operator killed 60 s，Side 的 Radar antenna crippled 20 s；BoatSmall 另有 20 s 的 Smoke on bridge / Spotter crew stunned （wiki 未列）。是 wiki 用通用值/旧版，还是 Side 槽有额外机制？→ LV-T10。
11. **LimitVision 是否影响开火能力本身**：它只压视野；社区说 Optical Failure “cannot see or fire”、雷达状态会让雷达武器/CIWS 失效。是“看不到→不能打”的间接结果，还是引擎直接禁用武器？若友军提供视野，受害单位还打不打得到 81 m 外的目标？→ LV-T10/T3。
12. **是否影响敌方对该单位的发现/识别**：LimitVision 是受害单位自己的视野，不是隐蔽/伪装；数据没有关联字段，推测不会；未测。
13. **直升机和步兵没有 LimitVision**：是设计（直升机没有此类“光学故障”）还是缺表？Helico CE 有 LimitPrecision/ReduceSpeed/DisableShoot 等，却 0 条 LimitVision；未找到替代类。
14. **T-34 的 DetectionTBA=4900 m、SpecializedDetections {4:5600 m, 6:14000 m}**：若只钳 PorteeVision，它是否仍能在 80 m 外探测直升机/飞机/舰船？→ LV-T3（同第 2 条，但影响具体 T-34 玩法）。

## 12. 证据 & 来源

**数据证据（本轮 `%TEMP%` 只读脚本，对 `data/ndf/everything.ndfbin` + `core/ndf.py` / `ndf_explore.py` / `schema_reference.py` + 游戏 en 字典 11,992 条重算）**

- 类 id **126**，10 个对象：47307、47344、48032、55260、55266、55288、55294、55332、55338、56825。4 个声明属性（prop id）：`Roll` 725、`TimeOut` 726、`MaxRange` 727、`Token` 887。与 `data/reports/schema_reference.json`（objects 10；MaxRange 10/10、Roll 10/10、TimeOut 10/10、Token 6/10）一致；schema 的 Roll samples `None` 只是 Map 渲染限制，回库全是单对 Int32→Int32。
- 全值：`MaxRange` 10/10 精确 **6000.0**；`TimeOut` 120.0×3、60.0×2、20.0×4、10.0×1；`Roll` `{5:5}`×6、`{3:3}`×3、`{4:5}`×1；`Token` 6/10（4 个文本，4 个缺省）；6 种参数签名；均无 `ClassNameForDebug` / `_ShortDatabaseName` / `ControllerName`。
- 入边：递归扫描全库 **126,019** 个对象的全部 ObjectReference（含嵌套），命中这 10 个 id 的边恰 **10** 条，每对象恰 1 条；全部来自 `TCriticalEffectModuleDescriptor`：`EffectsOnFront` 7、`EffectsOnSides` 3、`EffectsOnRear` 0、`EffectsFromTerrain` 0；无其它类/属性入边，无孤儿；出边 0。
- CE：7 个（详见 §3.1）；`#43694 Helico`（262 单位）与 `#34537 Infanterie`（372 单位）没有。带 LimitVision 的 7 个 CE 覆盖 **1,570/2,204 = 71.23%** 单位；独立用 `MH.CriticalEffectModule` 统计同分布、0 mismatch。
- 同槽重叠：仅 3 个陆上 CE 的 Front `{5:5}`：`#47306/#47307`、`#47343/#47344`、`#48031/#48032`（ReduceIdentification + LimitVision，均 120 s）；其余 7 条无重叠。
- T-34 链：`Unit_T34_85M #19914 → Modules['CriticModule'] → TModuleSelector #20888 → Default #34437 → EffectsOnFront[1] #47344`（Roll `{5:5}`、TimeOut 120.0、MaxRange 6000.0、无 Token）；`Modules['MouvementHandler'] → #22640 → #36088 → CriticalEffectModule #34437`（同对象）；T-34 只有这一条 LimitVision。`#34437/#20888` 各 774 单位，`#36088/#22640` 各 83 单位；`#34437` 被 98 个 MH 描述符指向；T-34 scanner `#36337` 24 单位共享。
- Scanner 对照：T-34 `#36337` = PorteeVision 260000（3500 m）、DetectionTBA 364000（4900 m）、SpecializedDetections `{4:416000（5600 m）, 6:1040000（14000 m）}`、OpticalStrength 40、OpticalStrengthAltitude 20、无 PVTBA。覆盖单位 PorteeVision 分布（1,570 加权）：260000×1506、312000×17、338000×5、364000×33、390000×3、416000×6（3500–5600 m）；6000 为 1.44%–2.31%。
- 换算：`米 = raw × 7/520 = raw / 74.2857142857`（Toolkit `values-and-ownership.md:12`；`docs/NDF_WEAPONS.md:58,75–79,129`；T-34 PorteeVision 260000→3500 m）。`6000×7/520 = 80.7692 m`。旧 02-defense “520≈10 m” 是笔误：520=7.0 m，10 m≈742.9 raw。
- 社区：읽기전용위키 §4.6 写 Optical Failure 120 s/80 m、Radar Operator Killed & Radar Antenna Crippled 60 s/80 m/CIWS；与 6000→80.77 m、陆上 120 s、BoatMedium/Heavy Front 60 s 吻合。差异：Side 的 Radar antenna crippled 本库 20 s；wiki 未列 Smoke on bridge/Spotter crew stunned；固定翼列表未列 4–5 档。官方页只有定性、无数字。
- 旧快照：`archive/shelved/bigmek_data/schema/Unit_T80_full.json`、`Unit_Shilka_full.json`、`Unit_M1_Abrams_Tuto_full.json` 里 `#47344` 仍为 `{5:5}/120.0/6000.0`，与当前一致；`data/editor/project.json`（206 模块）有 `tcriticaleffect_limitvision_47344` 与 CE `#34437` 的 `$ref`。
- 查过无专文：WGRD-Mod-Toolkit `units.md` / `movement-sensors.md` / `values-and-ownership.md` 与 rd_mod 文档 grep `LimitVision` 0 命中（Toolkit 无 `TCriticalEffect_*` 逐字段说明，只有燃料公式和 scanner 字段清单）；archive 的 `LimitVision` 只命中 RTTI（`re_rtti.txt:8456`）、旧 bigmek 数据/旧 JSON；ResidentMario 手册该节“we will omit further details”；WGRD Critical Hits Google Doc 本次超时打不开，80 m 仅经镜像 wiki 转引。
- 375 类全库扫描：除 CE 的四种 Effects* 列表外，无指向这 10 个 id 的边；10 个对象无 `_ShortDatabaseName` / `ControllerName` / `ClassNameForDebug`（不是模块，是叶子效果）。

**来源**

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）
- `docs/modules/02-defense.md` §TCriticalEffect_LimitVision（L168–174）、§TCriticalEffectModuleDescriptor（L104–110）、§待验证 D21（L256）、§口径与不确定项（L272）——旧浅层参考；本轮复核并更正 “520≈10 m”（520=7.0 m）
- `docs/modules/deep/TCriticalEffectModuleDescriptor.md` / `.json`（同族：9 CE 全表、T-34 四向、133 效果、0 mismatch）
- `docs/modules/deep/TScannerConfigurationDescriptor.md` §4 / §8 / §11（PorteeVision 等 11 字段、T-34 #36337 与单位分布）
- `docs/modules/04-move-sense.md` L133（PorteeVision 260000→3500 m）、`docs/modules/00-overview.md`（T-34 链/换算）、`docs/UNIT_AUTHORING_GUIDE.md` L311（距离 ÷74.2857）
- `docs/NDF_WEAPONS.md` L58、L75–79、L129（raw×7/520=m；260000→3500 m）、`docs/UNIT_SCHEMA.md` L399、`docs/NDF_DATA_GRAMMAR.md` §4.2、`docs/UNIT_EDITOR.md` / `docs/TABLE_EDITOR.md`
- [WGRD Mod Toolkit `movement-sensors.md`](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md) L41–57（燃料、scanner 字段清单；无 LimitVision）、`values-and-ownership.md` L12（metres = raw / 74.2857142857）、`units.md`（查过：无 CriticalEffects / LimitVision）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L93（CriticModule→CE 2,204）、L191–205（Scanner 四通道 ×7/520）
- [Eugen 官方 Damage 系统页](http://www.wargame-rd.com/en/rd-gameplay-damage.html)（已 fetch；critical 列表、Faulty optics: firing impossible；无数字/无 LimitVision）
- [읽기전용위키（나무위키 미러）《워게임 시리즈》§4.6 상태이상](https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88)（已 fetch；Optical Failure 120 s/80 m；Radar Operator Killed, Radar Antenna Crippled 60 s/80 m/CIWS；注明参考 WGRD Critical Hits）
- [Wargame Fandom「Damage」](https://wargame.fandom.com/wiki/Damage?oldid=34247)（本次 fetch 超时；仅用搜索结果摘要：Optical Failure / Radar Operator Killed / Radar Malfunctioning）
- [WGRD Critical Hits（Google Docs）](https://docs.google.com/document/d/1cUyJFaJAiMl4WnQMEmGw_D955oEgDUjGwFMnxboZewQ/)（本次连接超时；只能经 wiki 转引）
- [ResidentMario《Wargame: Red Dragon Internal Mechanics Manual》](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex)（TCriticalEffectModuleDescriptor 节：we will omit further details；无 LimitVision 数值）
- `archive/shelved/reverse_engineering/re_rtti.txt` L8456（TCriticalEffect_LimitVision RTTI 子类）
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py` / `core/schema_reference.py` + `game_data.GameData` / `schema_audit.load_dic_index`（本轮只读脚本全库重算；en 字典 11,992 条解 Token）、`data/reports/schema_reference.json`、`data/editor/project.json`
- `archive/shelved/bigmek_data/schema/Unit_T80_full.json`、`Unit_Shilka_full.json`、`Unit_M1_Abrams_Tuto_full.json`（#47344 旧快照一致）
- 搜索关键词（未找到专门说明）：LimitVision、TCriticalEffect_LimitVision、MaxRange 6000 critical、Radar operator killed、Radar antenna crippled、Smoke on bridge、Spotter crew stunned、WGRD Critical Hits；本地 WGRD-Mod-Toolkit / rd_mod 全部 md 0 命中 LimitVision

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- Eugen 官方 Damage 系统页：https://www.wargame-rd.com/en/rd-gameplay-damage.html （critical 列表、Faulty optics: firing impossible；无数字/无 LimitVision；本次已 fetch）
