# TSmokeModuleDescriptor · 烟雾模块描述符（深度档案）

> 状态：`needs_test`（静态数据 + 仓库文档 + 引擎字符串研究完成，**未进游戏**） · 置信度：**推测**（结构/计数 100% 确定；运行时语义、单位换算为推断）
> 作者：`deep-smoke` · 2026-12-21
> 主数据：`data/ndf/everything.ndfbin`（12 个实例）＋ `data/reports/schema_reference.json`。
> 同链交叉档案：`TGameplayTerrain`、`TPositionModuleDescriptor`、`TUniteDescriptor`、`TIAStratModuleDescriptor`。
> **没有启动游戏；tests 全部是待执行实验规格（`not_run`）。**

---

## 0. 一句话

`TSmokeModuleDescriptor` 是**烟幕实体单位**（15 个 `WorldIndex=8` 的 `TUniteDescriptor`：14 个 `Smoke_Fumi*` + `WargameSmokeForTestIA`）上 `Modules['SmokeModule']` **直挂**的 6 属性模块：

- **`Radius`**：烟幕半径（raw；÷74.2857 = 米；260–13000 raw = 3.5–175 m）；
- **`TimeToLive`**：烟幕存活（70 s ×11，测试烟 40 s ×1；秒为推测）；
- **`Altitude`**：烟幕高度（13312 ×11，测试烟 5000 ×1；单位/语义未证）；
- **`Terrain`**：`→ TGameplayTerrain`，指向 3 个烟幕地形 **LightSmoke #94138 / MediumSmoke #108514 / HeavySmoke #108467**（StealthBonus 3.75/4.0/4.25，Dissimulation 20/25/30）；
- 占位/分派：**`ControllerName='SmokeController'`**、**`InitStage=1`**。

它自己**不发射烟**、**没有扩散/伤害/颜色/FX 字段**。烟来自 `TAmmunition.SmokeDescriptor`（75 条 → 9 个烟幕单位 → 6 个模块）或 `TFireModuleDescriptor.SmokeDescriptor`（7 条 → 5 个烟幕单位 → 5 个模块）生成的烟幕单位；本类只决定这朵烟的半径、时长、高度与隐蔽地形档。全库 **12 个实例 / 15 条直接入边 / 12 条 Terrain 出边到 3 个地形**。

---

## 1. 它做什么：烟幕云实体的参数叶子

### 1.1 数据给出的图景

```text
TAmmunition.SmokeDescriptor (75/2092 填) ─┐
                                          ├─→ 烟幕 TUniteDescriptor (WorldIndex=8, 15 个)
TFireModuleDescriptor.SmokeDescriptor (7/10) ┘        │
                                                      └─ Modules['SmokeModule'] ── 直挂，无 selector
                                                                ↓
                                                   TSmokeModuleDescriptor (12 个实例)
                                                     ├─ ControllerName = 'SmokeController' (12/12)
                                                     ├─ InitStage      = 1 (12/12)
                                                     ├─ Radius         = 260 … 13000 raw
                                                     ├─ TimeToLive     = 70 ×11 / 40 ×1
                                                     ├─ Altitude       = 13312 ×11 / 5000 ×1
                                                     └─ Terrain ─→ TGameplayTerrain
                                                                     ├─ LightSmoke  #94138 (4 模块 / 4 单位)
                                                                     ├─ MediumSmoke #108514 (3 模块 / 5 单位)
                                                                     └─ HeavySmoke  #108467 (5 模块 / 6 单位)
```

### 1.2 两条烟源入口（都指向 `TUniteDescriptor`，不是本类）

| 入口字段 | 填充 | 落到烟幕单位 | 落到 TSmoke 模块 |
|---|---:|---|---|
| `TAmmunition.SmokeDescriptor` | 75 / 2092 | **9 个**烟幕单位 | 6 个模块（#102852、#102916、#102935、#103193、#103210、#103615） |
| `TFireModuleDescriptor.SmokeDescriptor` | 7 / 10 | **5 个**烟幕单位 | 5 个模块（#81207、#111291、#111326、#111783、#115180） |

- 两批烟幕单位**互不相交**；余下第 15 个单位 `#113378 Smoke_FumiTest1`（模块 `#113381`）**没有任何弹药/火入边**（测试孤儿）。
- `TAmmunition.SmokeDescriptor` 是"这发弹打出去生成哪朵烟"的开关（WGRD-Mod-Toolkit 文档把 `Sets fires` / `Lays smoke` 列为 gameplay 效果开关）；`TFireModuleDescriptor.SmokeDescriptor` 是"火燃烧时旁边生成哪朵烟"。
- 全库 **没有** `SmokeRadius` / `SmokeDuration` / `SmokeColor` 字段（schema 名全扫 0 命中）；半径/时长/地形就是本类的 `Radius` / `TimeToLive` / `Terrain`。

### 1.3 它不是什么（字段对照）

| 你可能想找的烟幕能力 | 实际在哪 | 证据 |
|---|---|---|
| 烟幕半径 / 时长 | **本类 `Radius` / `TimeToLive`** | 12/12 填；schema_reference |
| 烟幕高度 | **本类 `Altitude`** | 12/12 填；仅 TFire 也有同名字段 |
| 烟幕隐蔽档（轻/中/重） | **本类 `Terrain` → TGameplayTerrain** | LightSmoke #94138 / MediumSmoke #108514 / HeavySmoke #108467 |
| 烟幕伤害/压制 | **本类没有**；看 `TAmmunition` 的 `PhysicalDamages` / `SuppressDamages` / `RadiusSplash*` | 本类 6 字段里没有 |
| 烟幕扩散/蔓延 | **本类没有**；`TFireModuleDescriptor` 有 `TimeBeforeSpreading` / `TimeBeforeSpreadAttempt` / `SpreadProbability` / `IsNewFireProbability` / `TimeBetweenBurns` 等 8 个火专有字段 | 本类只有 6 字段 |
| 烟的可见 FX | **烟幕单位的 `Modules['FxModule']`** → `TModuleFxLauncherDescriptor #102854` → `fx_smoke` / `fx_smoke_sound` | 本类没有 FX 字段 |
| 烟的颜色/透明度 | **本类/全库 schema 都没有**；`TGfxDescriptorPathZonePortee #18546 ColorSmoke` 只是射程/散布圈 UI 色 | 见 §5.3 |
| 烟"属于哪个单位/玩家" | 烟幕 `TUniteDescriptor` 自己被弹药/火生成 | 本类不引用单位 |

---

## 2. 12 个实例（全量）

按 Terrain 分组、组内按 Radius 升序。`米 = raw × 7 / 520`（520 raw = 1 m，TPosition 档案同款）。

| 模块 id | Terrain | Radius raw | m | TTL | Altitude | 所属烟幕单位（id 名） | 弹药引用条数 | 火模块引用 | FxModule |
|---|---:|---:|---:|---:|---:|---|---:|---|---|
| #113381 | LightSmoke #94138 | 260 | 3.5 | 70 | 13312 | #113378 Smoke_FumiTest1 | 0 | — | ✔ |
| #81207 | LightSmoke #94138 | 2600 | 35 | 70 | 13312 | #59029 Smoke_FumiIncendie | 0 | #47339 | ✘ |
| #103193 | LightSmoke #94138 | 3900 | 52.5 | 70 | 13312 | #94363 Smoke_Fumi60mm | 4 | — | ✔ |
| #103615 | LightSmoke #94138 | 5200 | 70 | 70 | 13312 | #95156 Smoke_Fumi81mm | 7 | — | ✔ |
| #111291 | MediumSmoke #108514 | 2600 | 35 | 70 | 13312 | #108760 Smoke_FumiNapalmleger | 0 | #103291 | ✘ |
| #103210 | MediumSmoke #108514 | 6500 | 87.5 | 70 | 13312 | #94377 Smoke_Fumi105mm<br>#96847 Smoke_Fumi107mm | 10 | — | ✔ |
| #102916 | MediumSmoke #108514 | 7800 | 105 | 70 | 13312 | #94209 Smoke_Fumi122mm<br>#94220 Smoke_Fumi120mm | 16 | — | ✔ |
| #115180 | HeavySmoke #108467 | 2600 | 35 | **40** | **5000** | #115176 WargameSmokeForTestIA | 0 | #115174 | ✔ |
| #111326 | HeavySmoke #108467 | 5200 | 70 | 70 | 13312 | #108802 Smoke_FumiNapalm | 0 | #103452, #103997, #115191 | ✘ |
| #102852 | HeavySmoke #108467 | 9100 | 122.5 | 70 | 13312 | #94132 Smoke_Fumi152mm<br>#94451 Smoke_Fumi155mm | 30 | — | ✔ |
| #111783 | HeavySmoke #108467 | 10400 | 140 | 70 | 13312 | #109801 Smoke_FumiNapalmlourd | 0 | #106742 | ✘ |
| #102935 | HeavySmoke #108467 | 13000 | 175 | 70 | 13312 | #94234 Smoke_Fumi203mm | 8 | — | ✔ |

### 2.1 值分布

| 字段 | 分布 |
|---|---|
| `ControllerName` | `SmokeController` ×12（唯一值） |
| `InitStage` | `1` ×12（唯一值） |
| `Altitude` | `13312.0` ×11；`5000.0` ×1（#115180） |
| `TimeToLive` | `70.0` ×11；`40.0` ×1（#115180） |
| `Radius` | 260×1、2600×3、3900×1、5200×2、6500×1、7800×1、9100×1、10400×1、13000×1 |
| `Terrain` | LightSmoke #94138 ×4；MediumSmoke #108514 ×3；HeavySmoke #108467 ×5（**按模块**） |
| Terrain（按烟幕单位展开） | Light 4 / Medium 5 / Heavy 6 个单位 |

### 2.2 轻重档的规律（按名观察，未证是否设计规则）

- Light：60 mm（3900）、81 mm（5200）、Incendie（2600）、Test1（260）。
- Medium：105 mm（6500）、107 mm（6500）、120 mm（7800）、122 mm（7800）、Napalm léger（2600）。
- Heavy：152/155 mm（9100）、203 mm（13000）、Napalm（5200）、Napalm lourd（10400）、TestIA（2600）。

口径大体随口径/当量升高，但同半径的 #111291（Light 2600 的 Napalm léger 被标 Medium）与 #81207/#115180（2600 被标 Light/Heavy）不同档 → **档位是手配的，不是由 Radius 自动决定**；三档实际只差 `StealthBonus`、`Dissimulation*`、`SDBMask`、`DebugColor`（见 §3.6）。

### 2.3 共享

- **9 个模块 1→1；3 个模块 1→2**（各被 2 个烟幕单位共用）：
  - `#102852` ← Smoke_Fumi152mm #94132 + Smoke_Fumi155mm #94451（30 发弹药）。
  - `#102916` ← Smoke_Fumi122mm #94209 + Smoke_Fumi120mm #94220（16 发）。
  - `#103210` ← Smoke_Fumi105mm #94377 + Smoke_Fumi107mm #96847（10 发）。
- 其余 9 个模块入度 1：`#81207`(#59029)、`#102935`(#94234)、`#103193`(#94363)、`#103615`(#95156)、`#111291`(#108760)、`#111326`(#108802)、`#111783`(#109801)、`#113381`(#113378)、`#115180`(#115176)。
- 全库只有 **15 条直接入边**，全部来自烟幕 `TUniteDescriptor.Modules['SmokeModule']`，**无 TModuleSelector**。

---

## 3. 字段逐个（6/6，12/12 全填）

### 3.1 `ControllerName` · TableString · prop_id 1215

- 值：**`SmokeController` ×12**（唯一）。
- 含义：模块控制器名；被 `Modules['SmokeModule']` 直挂的模块由 `SmokeController` 消费。同族：`SmokePositionController`（Position）、`SmokeTypeUnitController`、`SmokeApparenceController`、`SmokeFxController`、`SmokeLinkTeamController`；EXE 有 `SmokeControllerName` / `SmokeModuleName` 字符串。
- 改法/坑：**不要改**。是否被硬校验未测（SM-T5）；原版从未用 `TModuleSelector` 包装 Smoke 模块，别补。

### 3.2 `InitStage` · UInt16 · prop_id 1216

- 值：**1 ×12**。
- 全库只有 3 个描述符类声明它：`TFireModuleDescriptor` 10/10=1、`TSmokeModuleDescriptor` 12/12=1、`TIAStratModuleDescriptor` 78/78=2；`TModuleSelector` 侧只有 78 个 IAStrat selector=2（本类无 selector）。
- 推测是"世界效果实体的初始化阶段"；语义未证。**保持 1**（别照 TIAStrat 写 2）。SM-T6 低优先级实验。

### 3.3 `Altitude` · Float32 · prop_id 1217

- 值：**13312.0 ×11；5000.0 ×1（#115180 WargameSmokeForTestIA）**。
- 换算：按 Position 半径的 `520 raw = 1 m` 得 **179.2 m / 67.3 m**；若按飞机高度的 `/52` 说是 256 / 96.2 m。**单位未证。**
- 同名字段只在 `TFireModuleDescriptor`：10 个火模块取 5000/5200/13312/26000。它可能是烟柱高、粒子发射高度、视线遮挡高度之一；不控制半径/时长。
- 改法：普通烟保持 13312；做高度实验用克隆对象（SM-T3）。别按米写数字，也不要把飞机 `FlyingAltitude` 混进来。

### 3.4 `TimeToLive` · Float32 · prop_id 1218

- 值：**70.0 ×11；40.0 ×1（#115180）**。
- 全库**没有** `SmokeDuration` 字段 —— 这就是烟幕时长旋钮。社区笔记按 **秒** 理解（"52.5 米、70 秒"）；起算时刻、淡出、与 FxModule `OnRemoveFromWorld` 的先后未证。
- 改法：克隆后改；如 `70 → 20`。共享模块（#102852/#102916/#103210）与多弹药共用单位（#94451 21 发）必须克隆。若改后仍 ~70 s 消失 → 时长不在 TTL 或由 FX 决定（SM-T2）。

### 3.5 `Radius` · Float32 · prop_id 1219

- 值：260×1、2600×3、3900×1、5200×2、6500×1、7800×1、9100×1、10400×1、13000×1 → **3.5 / 35 / 52.5 / 70 / 87.5 / 105 / 122.5 / 140 / 175 m**（raw×7/520）。
- **15/15 与所属烟幕单位的 `TPositionModuleDescriptor.Radius` 严格相等**（连火合计 25/25，TPosition 档案）。
- 推测是烟云的地面覆盖半径（决定烟内隐蔽/遮挡区域）；与 Position.Radius 谁真正驱动作用范围未测。
- 改法：**同步改**烟幕单位的 `Position.Radius`；共享模块先克隆。例：#103193 3900 ↔ #103192 3900；#102852 9100 ↔ #102851 9100（#102851 也是 94132/94451 共用的！）。

### 3.6 `Terrain` · ObjectReference → `TGameplayTerrain` · prop_id 1220

12/12 指向 3 个对象（也是 `TGameplayTerrain` 全库唯一的 12 条入边来源）：

| Terrain | id | 模块数 / 单位数 | StealthBonus | DissimulationGroundGround / GroundAir | SDBMask | DebugColor |
|---|---:|---:|---:|---:|---:|---|
| LightSmoke | #94138 | 4 / 4 | 3.75 | 20 / 20 | 132 | (187,187,187,255) |
| MediumSmoke | #108514 | 3 / 5 | 4.0 | 25 / 25 | 140 | (156,156,156,255) |
| HeavySmoke | #108467 | 5 / 6 | 4.25 | 30 / 30 | 148 | (128,128,128,255) |

三档共同字段（全等，若期待差异会失望）：`Height=25.0`、`OneMeterInGameUnits=215.0`（**不是 520/7**）、`DissimulationSliceSizeInGameUnits=1.0`、`DamageModifierHEInfantry/BulletInfantry/HEVehicle/APVehicle=1.0`、`SpeedModifierInfantry/Wheel/AllTerrainWheel/HalfTrack/Track=1.0`、`BloqueBateau=True`、`ImpactVision1=True`、`WorldLayerActiveMask=255`。LocalizationToken 分别是 544779799389098966 / 967 / 962（对应 UI 名 Light/Medium/Heavy Smoke）。

- 含义：烟幕按该地形的隐蔽规则生效（推测是烟区视作该地形，或对烟内单位加该地形的 Stealth/Dissimulation；**未证**）。`BloqueBateau=True` 对烟幕是否真的挡船未测。
- 改法：克隆 `TGameplayTerrain` 改数值 → 克隆本类改 Terrain → 换烟幕单位的 SmokeModule；**不要原地改 3 个共享地形**。换成别的非烟幕地形（如 ForetDense）技术上可指，未测。

---

## 4. 引用关系

### 4.1 出边：12 条，只有 Terrain

- 12/12 各 1 条 `Terrain → TGameplayTerrain`；目标只有 3 个（见 §3.6）。
- 其他 5 个字段均为标量/字符串，无 List/Map；**无其它出边**，不引用 FX/颜色/弹药/武器/selector。

### 4.2 直接入边：15 条 `TUniteDescriptor.Modules['SmokeModule']`

全部直挂（Modules 是 `List<Map>`，每项一个 `{槽名: 对象}`），**无 TModuleSelector**：

| 烟幕单位 | id | SmokeModule | Terrain |
|---|---:|---:|---|
| Smoke_FumiIncendie | #59029 | #81207 | Light |
| Smoke_Fumi152mm | #94132 | #102852 | Heavy |
| Smoke_Fumi155mm | #94451 | #102852 | Heavy |
| Smoke_Fumi122mm | #94209 | #102916 | Medium |
| Smoke_Fumi120mm | #94220 | #102916 | Medium |
| Smoke_Fumi203mm | #94234 | #102935 | Heavy |
| Smoke_Fumi60mm | #94363 | #103193 | Light |
| Smoke_Fumi105mm | #94377 | #103210 | Medium |
| Smoke_Fumi107mm | #96847 | #103210 | Medium |
| Smoke_Fumi81mm | #95156 | #103615 | Light |
| Smoke_FumiNapalmleger | #108760 | #111291 | Medium |
| Smoke_FumiNapalm | #108802 | #111326 | Heavy |
| Smoke_FumiNapalmlourd | #109801 | #111783 | Heavy |
| Smoke_FumiTest1 | #113378 | #113381 | Light |
| WargameSmokeForTestIA | #115176 | #115180 | Heavy |

入度：`#102852` / `#102916` / `#103210` 各 2；其余 9 个各 1。

### 4.3 两跳间接：烟源（不是对 TSmoke 的引用）

**`TAmmunition.SmokeDescriptor` — 75 条 → 9 个烟幕单位 → 6 个 TSmoke 模块：**

| 烟幕单位 | 弹药数 | 模块 | 备注 |
|---|---:|---:|---|
| #94132 Smoke_Fumi152mm | 9 | #102852 | 与 155mm 共用模块 |
| #94451 Smoke_Fumi155mm | 21 | #102852 | 全部烟幕单位最多 |
| #94209 Smoke_Fumi122mm | 7 | #102916 | 与 120mm 共用 |
| #94220 Smoke_Fumi120mm | 9 | #102916 | |
| #94234 Smoke_Fumi203mm | 8 | #102935 | 最大半径 175 m |
| #94363 Smoke_Fumi60mm | 4 | #103193 | 社区 0.4.0 用的烟 |
| #94377 Smoke_Fumi105mm | 9 | #103210 | 与 107mm 共用 |
| #96847 Smoke_Fumi107mm | 1 | #103210 | |
| #95156 Smoke_Fumi81mm | 7 | #103615 | |
| 其余 6 个单位 | 0 | — | 5 个火烟 + 1 个测试孤儿 |

- 75 发中 **70 发**至少被一个 `TMountedWeaponDescriptor.Ammunition` 引用；**5 发 0 入边**：`#112973`→#94451、`#112977`→#94451、`#113084`→#94377、`#113088`→#94132、`#113096`→#94377。后两者是 rd_mod 0.4.0 用的直射烟弹 donor（M70 Smoke / S-5 Smoke，均无 `TirIndirect`）。

**`TFireModuleDescriptor.SmokeDescriptor` — 7 条 → 5 个烟幕单位 → 5 个模块：**

| 火模块 | 火单位 | → 烟幕单位 | TSmoke 模块 |
|---:|---|---:|---:|
| #47339 | Fire_Incendie #34434 | #59029 Smoke_FumiIncendie | #81207 |
| #103291 | Fire_NapalmLeger #94570 | #108760 Smoke_FumiNapalmleger | #111291 |
| #103452 | Fire_NapalmBuratino #94874 | #108802 Smoke_FumiNapalm | #111326 |
| #103997 | Fire_Napalm #95915 | #108802 Smoke_FumiNapalm | #111326 |
| #115191 | FireWithHighSpreadProba #115188 | #108802 Smoke_FumiNapalm | #111326 |
| #106742 | Fire_NapalmLourd #100861 | #109801 Smoke_FumiNapalmlourd | #111783 |
| #115174 | WargameFireForTestIA #115171 | #115176 WargameSmokeForTestIA | #115180 |

其余 3 个火模块（Fire_FireTest1/2/3 的 #113263/#113272/#113286）没有 SmokeDescriptor。

### 4.4 T-34：不可达

`Unit_T34_85M #19914` 的 25 个模块键里**没有 `SmokeModule`**；3 发弹药 `#87905` / `#87906` / `#81197` 都没有 `SmokeDescriptor`（`#87906` 只有 `FireDescriptor → #34434 Fire_Incendie`）。`Unit_T34_85M` 对象图没有路径到任何 `TSmokeModuleDescriptor`、烟幕单位或烟幕地形。
给 T-34 加烟 = 改弹药/挂载走 `TAmmunition.SmokeDescriptor` 路线，不是往其模块表塞本类。

### 4.5 完整示例链（60 mm 烟）

```text
Unit_AML_60_20_Serval #18659
  └─ Modules[11]{WeaponManager} → TModuleSelector #21090
       └─ Default → TWeaponManagerModuleDescriptor #34630
            └─ TurretDescriptorList[0] → TTurretTwoAxisDescriptor #47495
                 └─ MountedWeaponDescriptorList[2] → TMountedWeaponDescriptor #59324
                      └─ Ammunition → TAmmunition #81419 (SmokeDescriptor)
                           └─ #94363 Smoke_Fumi60mm（TUniteDescriptor, WorldIndex=8）
                                ├─ Modules[3]{SmokeModule}    → TSmokeModuleDescriptor #103193
                                │     ├─ Radius 3900 (=52.5 m) / TimeToLive 70 / Altitude 13312
                                │     └─ Terrain → #94138 LightSmoke
                                ├─ Modules[2]{Position}       → TPositionModuleDescriptor #103192 (Radius 3900, SmokePositionController)
                                ├─ Modules[4]{ApparenceModel} → #103194
                                ├─ Modules[5]{FxModule}       → #102854 (fx_smoke/fx_smoke_sound)
                                └─ Modules[1]{LinkTeam}       → #81205 (SmokeLinkTeamController)
```

---

## 5. 烟幕单位是谁：15 个 `TUniteDescriptor` + 兄弟模块

15 个烟幕单位全部 `WorldIndex=8`；**没有**同时带 `SmokeModule` 与 `FireModule` 的单位。全库 **10 个火单位 + 15 个烟单位 = 25 个火/烟单位**（与 TPosition 档案的 25/25 对账）。

| 单位 id | 名称 | SmokeModule | Position (Radius) | Terrain | 弹药数 | 火模块 | FxModule | 备注 |
|---:|---|---:|---|---|---:|---|---|---|
| #59029 | Smoke_FumiIncendie | #81207 | #81206 (2600) | Light #94138 | 0 | #47339 | — | 无 FxModule |
| #94132 | Smoke_Fumi152mm | #102852 | #102851 (9100) | Heavy #108467 | 9 | — | ✔ | |
| #94209 | Smoke_Fumi122mm | #102916 | #102915 (7800) | Medium #108514 | 7 | — | ✔ | |
| #94220 | Smoke_Fumi120mm | #102916 | #102915 (7800) | Medium #108514 | 9 | — | ✔ | |
| #94234 | Smoke_Fumi203mm | #102935 | #102934 (13000) | Heavy #108467 | 8 | — | ✔ | |
| #94363 | Smoke_Fumi60mm | #103193 | #103192 (3900) | Light #94138 | 4 | — | ✔ | |
| #94377 | Smoke_Fumi105mm | #103210 | #103209 (6500) | Medium #108514 | 9 | — | ✔ | |
| #94451 | Smoke_Fumi155mm | #102852 | #102851 (9100) | Heavy #108467 | 21 | — | ✔ | |
| #95156 | Smoke_Fumi81mm | #103615 | #103614 (5200) | Light #94138 | 7 | — | ✔ | |
| #96847 | Smoke_Fumi107mm | #103210 | #103209 (6500) | Medium #108514 | 1 | — | ✔ | |
| #108760 | Smoke_FumiNapalmleger | #111291 | #81206 (2600) | Medium #108514 | 0 | #103291 | — | 无 FxModule |
| #108802 | Smoke_FumiNapalm | #111326 | #103614 (5200) | Heavy #108467 | 0 | #103452, #103997, #115191 | — | 无 FxModule |
| #109801 | Smoke_FumiNapalmlourd | #111783 | #111782 (10400) | Heavy #108467 | 0 | #106742 | — | 无 FxModule |
| #113378 | Smoke_FumiTest1 | #113381 | #113380 (260) | Light #94138 | 0 | — | ✔ | 无弹药/火入边（测试孤儿） |
| #115176 | WargameSmokeForTestIA | #115180 | #115179 (2600) | Heavy #108467 | 0 | #115174 | ✔ | 无 LinkTeam；Position Gfx=#113586 且无 ClampInWorld/PorteurMustBeVisible |

### 5.1 兄弟模块（帮助克隆/定位）

| 槽 | 类型/控制器 | 全库特征 |
|---|---|---|
| `TypeUnit` | `TTypeUnitModuleDescriptor` · `SmokeTypeUnitController` | 15 个单位各有 1 个；`TypeUnitValue=36`、`TypeUnitHintToken=8953247449173034` 全部相同 |
| `LinkTeam` | `TLinkTeamModuleDescriptor` · `SmokeLinkTeamController` | `#81205` 被 14/15 单位共用；`#115176` 无 |
| `Position` | `TPositionModuleDescriptor` · `SmokePositionController` | 10 个对象供 15 单位共享；Radii 全等 SmokeModule；14 个用 `GfxDescriptorPorteur #18536` 且有 `ClampInWorld=True`、`PorteurMustBeVisible=True`；`#115179` 用 `#113586` 且这两个字段都缺 |
| `SmokeModule` | **本类** · `SmokeController` | 12 个模块（本档案） |
| `ApparenceModel` | `TApparenceModelModuleDescriptor` · `SmokeApparenceController` | 15 个私有对象；`DefaultVisibility=True`；`DefaultMultiRenderTypeMaterialPack=CommonTexture_MotherCountryFlag_CHI`；Depiction 都落到 **空网格** `#81200`（见 5.3） |
| `FxModule` | `TModuleFxLauncherDescriptor` · `SmokeFxController` | `#102854` 被 11/15 单位共用；4 个火烟单位无（见 5.2） |

### 5.2 FX：`fx_smoke` + `fx_smoke_sound`（#102854，11 个单位共用）

全库只有 2 个 `TModuleFxLauncherDescriptor`：#47341 `FireModuleFxLauncherDescriptor`（FireFxController，2 handler：fx_fire）与 **#102854 `SmokeModuleFxLauncherDescriptor`**（SmokeFxController，4 handler）：

| handler | Event | Fx | Action |
|---|---|---|---:|
| #108469 | FxEvent_OnAddToWorld (#111213) | `fx_smoke` | 1 |
| #108470 | FxEvent_OnRemoveFromWorld (#111214) | `fx_smoke` | 4 |
| #108471 | FxEvent_OnAddToWorld (#111215) | `fx_smoke_sound` | 1 |
| #108472 | FxEvent_OnRemoveFromWorld (#111216) | `fx_smoke_sound` | 4 |

- `#102854` 的 `Position='Position'`、`Apparence='ApparenceModel'`，有 4 个 Handlers；被 **11 个**烟幕单位使用（94132、94209、94220、94234、94363、94377、94451、95156、96847、113378、115176）。
- **4 个烟幕单位无 FxModule**：#59029、#108760、#108802、#109801，全都正好是 `TFireModuleDescriptor.SmokeDescriptor` 指向的「火烟」单位；它们没有弹药 SmokeDescriptor 入口。
- 全库字符串 `'fx_smoke'` / `'fx_smoke_sound'` 仅出现在 #108469–#108472 的 `Fx` 字段；EXE 里没有 `fx_smoke` 字面量（粒子名在 NDF/资产里）。
- **本类不含 FX 字段**：克隆 `TSmokeModuleDescriptor` 不会带来烟云表现；删掉单位的 FxModule 是否只是"隐形"还是"烟也不存在"要实测（SM-T8）。

### 5.3 视觉：烟幕单位的外观是空网格

- 15 个 `ApparenceModel` 都是私有对象、`SmokeApparenceController`、`DefaultVisibility=True`、`CommonTexture_MotherCountryFlag_CHI`。
- 15 个 `Depiction` 都是 `TTimelyReceiverFactoryCarrier → TDepictionTemplate`（11 个不同模板）→ `DepictionAlternatives[0]` = **共享的 `TDepictionDescriptor #81200`**（15/15 全共用）→ `MeshDescriptor #94137` → `FileName = CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin`（空占位）；`AdditionalMaterialTags #18565` 为空；Selector=`#18562 TDebugDepictionSelector`。
- 结论：**烟的可见形状不是来自 ApparenceModel 的 mesh**；最可能是 FxModule 的 `fx_smoke` 粒子。改 `#81200` 会同时改 15 个单位。
- 容易认错的三个全局东西：
  - `TGfxDescriptorPathZonePortee #18546`（GfxCercleDispersion）的 `ColorSmoke=(255,255,255,255)`：**射程/散布圈的 UI 颜色**，不是烟云颜色。
  - `TBaseUniteConstantes #18529.GfxFumigene` → `#18544 TTimelyReceiverFactoryCarrier → #18557 → #18561 → #18564`（`CommonData:/Assets/3D/Editor/FxBatiment.Ase2NdfBin`）：**全局 fumigene 命令标记模板**，不是烟幕云；`GfxFumigeneEtiquette #18545` 是 3D 标签。
  - `TUniteDescriptor.WorldIndex=8` 的 15 个 `Smoke_Fumi*` 才是烟幕云单位。

---

## 6. 与 `TFireModuleDescriptor` 兄弟对照

- `TFireModuleDescriptor`：10 个对象、13 个属性。
- 与 TSmoke **共享 5 个**：`ControllerName`、`InitStage`、`Altitude`、`TimeToLive`、`Radius`（值不同）。
- 火**独有 8 个**：`TimeBeforeSpreading`、`TimeBeforeSpreadAttempt`、`SpreadProbability`、`IsNewFireProbability`、`TimeBetweenBurns`、`AmmunitionForBurn`、`SmokeDescriptor`、`OverridenSpreadDescriptor`。
- **烟没有扩散**：TSmoke 只有 6 个字段，别把火的 8 个搬过来（也没有地方可填：严格 schema，越界属性会写坏对象）。
- 示例：`Fire_Napalm #95915 → FireModule #103997`（Radius 13000、TimeToLive 60、Altitude 5200、SmokeDescriptor→#108802）`→ #108802 Smoke_FumiNapalm → SmokeModule #111326`（Radius 5200、TimeToLive 70、Altitude 13312、Terrain #108467 HeavySmoke）。
- 另外火单位 10 个（Fire_Incendie、Fire_NapalmLeger、Fire_NapalmBuratino、Fire_Napalm、Fire_NapalmLourd、Fire_FireTest1/2/3、WargameFireForTestIA、FireWithHighSpreadProba）与 15 个烟单位不重叠。

---

## 7. 共享 / 克隆 / 怎么改

### 7.1 共享面

| 对象 | 数量 | 被谁共用 | 风险 |
|---|---:|---|---|
| TSmokeModuleDescriptor | 12 | 3 个各被 2 烟幕单位（#102852/#102916/#103210）；9 个单例 | 原地改同时改两门炮的烟 |
| TGameplayTerrain 烟幕地形 | 3 | 12 个模块 / 15 个单位 | 原地改全图同档烟都变 |
| TModuleFxLauncherDescriptor #102854 | 1 | 11 个烟幕单位 | 改 fx_smoke 配置全 11 单位一起变 |
| 烟幕 Position | 10 | 15 单位（#81206/#102851/#102915/#103209/#103614 各 2 单位） | 改 Radius 要同步；可能误伤另一门炮 |
| TDepictionDescriptor #81200 | 1 | 15 个单位 | 改网格/标签全 15 个单位 |
| 烟幕单位 | 15 | 9 个单位被 75 发弹药引用（#94451 21、#94363 4、…） | 只改一发要克隆弹药 |
| TLinkTeamModuleDescriptor #81205 | 1 | 14/15 个单位 | 改 LinkTeam 会影响 14 个烟单 |

### 7.2 最小克隆路线（推荐）

1. **克隆 `TSmokeModuleDescriptor`** 为目标 M′（别原位改共享对象）。
2. 改 `Radius` / `TimeToLive` / `Altitude` / `Terrain`（一次只动一个字段、留对照）。
3. 若改 `Radius`：把目标烟幕单位的 `TPositionModuleDescriptor.Radius` 一起改（**克隆 Position 再改**，共享 Position 不能直接写）。
4. 把目标烟幕单位的 `Modules['SmokeModule']` 从旧模块换成 M′（若该单位被多弹药共用，只影响这个单位，所有引用它的弹药都会变）。
5. 只想影响**一发弹药**：克隆 `TAmmunition` → 改克隆弹的 `SmokeDescriptor` → 克隆引用旧弹的 `TMountedWeaponDescriptor` 并改其 `Ammunition`（或直接让克隆弹接进同一挂载/武器管理器）。
6. 只想影响**一个烟幕单位**：克隆整个 `TUniteDescriptor` + 其 TypeUnit/Position/SmokeModule/ApparenceModel（FxModule 可共用 #102854；要改 FX 再克隆）；把弹药 SmokeDescriptor 指向克隆单位；新 `DescriptorId` 要不要重生成未测（存档/联网校验）。
7. 改完回读：`Radius == Position.Radius`、`Terrain` 指向的 `TGameplayTerrain` 真的被改/克隆、克隆的 `Modules['SmokeModule']` 指向 M′。
8. 自检：不要动 #102852/#102916/#103210 原对象；不要动 #94138/#108514/#108467、#102854、#81200 原对象。

### 7.3 社区先例与警告

- **rd_mod 0.4.0 / smoke-trial-0.4.0**（2026-12-05）：烟幕 = **弹药 `TAmmunition.SmokeDescriptor` → `Smoke_Fumi*` 单位（自带 `SmokeModule` 的 Radius/TimeToLive/Altitude + `FxModule`）**；给 ZTZ-100（单位 #20067）克隆 S-5 Smoke 弹 `113096 → 126030`（射程 52000→0、182000→1300、每轮 8→1、同时弹 2→1、间隔 0.2→2 s、`TirReflexe` 关、引燃概率 0.05→0、SupplyCost 180→300、**SmokeDescriptor 94377→94363**、图标 113097→94362、名称 token 63b7d69259918c05）、克隆挂载 `72210→126031`、炮塔 `54394` 追加第 4 件、WeaponManager `42405` `Salves[3]=8`。**未记录到用户验证烟效，只有待确认清单**。
- **0.4.1 / ztz100-smoke-removal**（2026-12-06）：用户反馈 attack 命令下主炮无法自动停车/瞄准/开火；0.4.1 撤下该第 4 挂载（`Salves[3]` 改回 -1 等）。**不能把 0.4.0 配方当已验证**；改动宜独立测试，尤其不要在炮塔里随意追加第 4 个挂载。
- 0.4.0 笔记明确"游戏里没有技能实体，烟幕本身 = 弹药 + 烟幕实体单位"，且现有 `S-5 Smoke #113096`、`M70 Smoke #113088` 是**不带 `TirIndirect` 的直射烟幕弹**——都是 0 入边 donor。

### 7.4 烟幕单位间共享核对（速查）

- `#102852`：94132（9 发）+ 94451（21 发）= 30 发，**同用 Position #102851**。
- `#102916`：94209（7）+ 94220（9）= 16 发，**同用 Position #102915**。
- `#103210`：94377（9）+ 96847（1）= 10 发，**同用 Position #103209**。
- `#103615`：95156（7 发）+ `#111326` 的 108802 也**共用 Position #103614**（但 SmokeModule 不同，注意位置共享与模块共享不是一一对应！）。
- `#81206`：59029 + 108760 共用（两不同模块：81207 / 111291）。

---

## 8. 典型样本

| 目的 | 样本 | 关键值 / 链 |
|---|---|---|
| 最小常用烟 | `#103193` ← #94363 Smoke_Fumi60mm | 3900=52.5 m、70 s、13312、Light #94138；4 发弹药（如 #81419，经 AML-60-20 Serval #18659 → 挂载 #59324 → 炮塔 #47495 → WM #34630 → selector #21090）；Fx #102854；Position #103192（3900） |
| 最大烟/共享 | `#102852` ← 94132 + 94451 | 9100=122.5 m、70、13312、Heavy #108467；30 发弹药（152mm 9 + 155mm 21）；共享 Position #102851 |
| 最大半径 | `#102935` ← #94234 Smoke_Fumi203mm | 13000=175 m、70、13312、Heavy；8 发弹药（8 个远火） |
| 火生烟 | `#111326` ← #108802 Smoke_FumiNapalm | 5200=70 m、70、13312、Heavy；无弹药引用，3 个火模块（#103452/#103997/#115191）指向它；**无 FxModule** |
| 测试例外 | `#115180` ← #115176 WargameSmokeForTestIA | **40 s / 5000 / 2600 / Heavy**；1 个火 #115174；有 Fx #102854；无 LinkTeam；Position #115179（Gfx #113586，缺 ClampInWorld/PorteurMustBeVisible） |
| 最小/孤儿 | `#113381` ← #113378 Smoke_FumiTest1 | 260=3.5 m、70、13312、Light；0 弹药/火；有 Fx；无入边 |

---

## 9. 坑（改之前看）

1. **名字会骗人**：它不发射烟、不是"烟幕弹描述符"，甚至不直接挂在炮兵/坦克上；是**烟幕实体**里的模块。烟源是 `TAmmunition.SmokeDescriptor` / `TFireModuleDescriptor.SmokeDescriptor`。
2. **没有扩散**：6 字段里没有 `TimeBeforeSpreading` / `SpreadProbability` 之类（火专有 8 字段）；不要照 `TFireModuleDescriptor` 抄。
3. **没有颜色/FX**：无 `SmokeColor`；颜色/形状由 `fx_smoke` 粒子与外部资产决定。`GfxFumigene`、`ColorSmoke` 都是别的 UI/命令标记。
4. **共享**：3 个模块各 2 单位共用；11/15 单位共用 Fx #102854；15 单位共用 10 个 Position；3 个烟幕地形全局共享；弹药用 `SmokeDescriptor` 共享烟幕单位（#94451 21 发）。改前克隆。
5. **Radius 必须与 Position.Radius 同步**（15/15 相等，含共享 Position #102851/#102915/#103209/#103614/#81206）；只改一边可能无效或错配；谁在真正驱动范围未测。
6. **TimeToLive 未证是秒**；别按帧/毫秒；`70 → 20` 后若不变则另有时长源。
7. **Altitude 未定**：别按米写；`13312/5000`；与飞机的 `FlyingAltitude` 无关。
8. **Terrain 是指针不是字符串**；只有 Light/Medium/HeavySmoke 三档在烟幕链使用；改这三对象全局生效；换成 ForetDense 等未测。
9. **三档地形只差 4 个字段**（StealthBonus / Dissimulation GG+GA / SDBMask / DebugColor），速度、伤害、Height=25、OneMeterInGameUnits=215、BloqueBateau/ImpactVision1 都相同；不要指望烟幕减速/伤害；`BloqueBateau=True` 可疑。
10. **4/15 单位没有 FxModule**（#59029/#108760/#108802/#109801，全为火烟、无弹药入口）；克隆模块不带 FX；`ApparenceModel` 是空网格 `Rien.Ase2NdfBin`（模板 #81200 全 15 单位共用）。
11. **测试对象别当模板**：#115180（40 s/5000/Heavy/2600）、#113381（260）+ #113378（孤儿）、#115176（无 LinkTeam、Position 特殊）。#113378 无任何烟源入边。
12. **两批烟源互不相交**：9 个弹药烟单位 ↔ 6 模块；5 个火烟单位 ↔ 5 模块；#113378 孤儿。别以为火烟也能被 `TAmmunition.SmokeDescriptor` 引用到（没有）。
13. **5 发 SmokeDescriptor 弹药 0 挂载引用**：112973、112977、113084、113088、113096；0.4.0 用了 113096/113088 当 donor。
14. **无 selector**：15 条入边全是直挂；别照 IAStrat 补 selector 或把 InitStage 改成 2。
15. **T-34 不可达**：T-34 无 SmokeModule；3 发弹药无 SmokeDescriptor；要给 T-34 加烟得走弹药/挂载路线（且注意 0.4.0/0.4.1 教训）。
16. **没有 `_ShortDatabaseName` / `ClassNameForDebug`**：12 个实例对象页里只能看 id；按所属烟幕单位 + Terrain 推断。
17. **schema 自动释义不可作语义**：`高度（直译）`、`时间live（直译）`；本档案的秒/米是换算推测（520/7）。未实测前不要把推测当结论。

---

## 10. 未决问题（open_questions 摘要）

1. **Altitude** 控制什么、单位是 520/7 还是 /52？13312 与 5000 的差异是粒子高度、烟柱高还是视线遮挡高？
2. **TimeToLive** 是秒吗？从何时起算？与 `FxModule` 的 OnAdd/OnRemove 生命周期谁先到？有无淡出？
3. **InitStage**（烟 1、IAStrat 2、只有 3 个类）真实语义？改 2/0/3 会怎样？
4. **ControllerName** 对直挂模块是硬校验还是元数据？能否给烟幕套 selector？
5. **Radius 谁说了算**：SmokeModule.Radius 还是 Position.Radius？作用区域是圆还是格？只改一边会怎样？
6. **Terrain 如何被消费**：临时替换地形、隐蔽标签还是别的？`Height=25`、`ImpactVision1`、`BloqueBateau`、`SDBMask`、`WorldLayerActiveMask` 各做什么？
7. 三档烟数值只差 0.25/0.5 StealthBonus 和 5/10 Dissimulation，实际观感/遮蔽差这么多小吗？是否另有公式/权重？
8. 烟没有扩散字段：玩法半径恒定、只是 FX 视觉扩散吗？
9. 为什么 4 个火烟单位（#59029/#108760/#108802/#109801）没有 FxModule？它们的烟是火特效（fx_fire）还是引擎自动？给 #59029 补 FxModule 会怎样？
10. 15 个 ApparenceModel 的 Depiction 都指向空网格 #81200——烟的形状完全由 `fx_smoke` 粒子决定吗？改 #81200/ApparenceModel 会怎样？
11. 全库没有烟色字段：轻/中/重烟的颜色/浓度差别配置在哪（`fx_smoke` 粒子参数？地形 DebugColor 只是调试？）
12. `#113378` / `#115176` 等测试烟的真实用途；无入口是否只能克隆使用？
13. 为什么 5 发 SmokeDescriptor 弹药 0 引用（112973、112977、113084、113088、113096）？是废弃还是 donor？
14. Terrain 指向非烟幕地形（如 ForetDense）是否合法？把本类挂到非烟幕单位会怎样？

---

## 11. 实验规格（全部 `not_run`，待 lead 统一测试通道）

| id | 实验 | 预期/判定 |
|---|---|---|
| **SM-T1** | 克隆 #103193→M′（Radius 3900→7800）并同步克隆 Position #103192→P′（3900→7800），换到 #94363 的 SmokeModule/Position，用 #81419 发烟；再做只改 M′、只改 P′ 两对照。 | 双写后范围翻倍→Radius 生效；只改 M 无效→Position 才是作用半径；都无效→由 FX/引擎固定。 |
| **SM-T2** | 克隆 #103193（TimeToLive 70→20）→ #94363；发烟计时（视觉消失/LOS 遮挡结束/被发现），与 70 s 对照；看 Fx OnRemove 是否同步。 | 20 s 消失→TTL 是秒且被消费；仍 70 s→由别处决定；不同步→记录两个时间。 |
| **SM-T3** | 克隆 #103193，Altitude 13312→5000 与 →26000，发烟对比烟柱高度、遮挡；可把 #115180 的测试烟改回 13312/70 做对照。 | 越高越挡→高度被消费；仅观感变→只是 FX 参数；无变化→未被消费。 |
| **SM-T4** | 克隆 #103193，只把 Terrain 改成 HeavySmoke #108467 后发烟，测敌方发现距离/时间；再把 Terrain 指到克隆 LightSmoke（StealthBonus 3.75→10、Dissim 20→60）放大差值。 | 更隐蔽→Terrain 参与隐蔽；无差→另有机制/未消费。 |
| **SM-T5** | 克隆 #103193，ControllerName 'SmokeController'→'FireController'/'NoSuchController'，发烟。 | 仍发烟→仅元数据；不出现/报错→硬校验。 |
| **SM-T6** | 克隆 #103193，InitStage 1→2，再做 0/3 坏值；发烟观察。 | 无差→遗留字段；异常→保持 1。低优先级。 |
| **SM-T7** | 整只克隆 #94363（含子模块）+ 克隆 #81419 弹药（SmokeDescriptor→克隆单位）+ 改挂载 #59324.Ammunition；改克隆的 TTL=15、Radius=5200（同步 Position）。 | 新 70 m/15 s 生效、旧 #94363 与其他 3 发仍 52.5 m/70 s → 隔离成功；旧弹也变→共享没切断。 |
| **SM-T8** | 克隆 #94363 删 FxModule 发烟，分别记录视觉与隐蔽/遮挡；再把 #102854 克隆后改/清 Handlers 挂上；或给 #59029 克隆补 #102854。 | 视觉没但隐蔽在→FX 与玩法分离；烟也整体消失→FxModule 是实体必要；#59029 补后出现烟→火烟原靠火特效。 |
| **SM-T9** | 备份副本里原地改 #102852 Radius 9100→5200 并同步 #102851，用 152mm 与 155mm 的弹药各发一发；再改 #102852.Terrain 看两门炮是否同变；完成后恢复。 | 两门炮同变→共享成立；只变一门→有独立副本/缓存。 |
| **SM-T10** | 复核社区 0.4.0：克隆 #113096 弹药，只改 SmokeDescriptor→#94363，克隆挂载挂到 ZTZ-100 #20067 炮塔 #54394（第 4 件，Salves[3]=8），进遭遇战近距直射发烟。 | 52.5 m/70 s 生效→SmokeDescriptor 切换被消费；若主炮 attack 指令异常→第 4 挂载路线不可取（0.4.1 已撤）。 |

---

## 12. 复算方法（只读）

- 数据：`data/ndf/everything.ndfbin`（1,578,004 B；126,019 对象 / 375 类）；`core/ndf.py` 的 `load()`；不依赖 `schema_reference` 的汇总，逐对象重算。
- 步骤：
  1. `n.classes.index("TSmokeModuleDescriptor")` → 204；`n.properties` 中 `class_id==204` → 6 个属性、prop_id 1215–1220。
  2. 12 个对象逐属性打印（`pname` + `ndf.TYPE_NAMES`）；统计值分布。
  3. 全对象递归遍历 `T_OBJECTREF`（穿过 `T_LIST` / `T_MAPLIST` / `T_MAP`）→ 统计出/入边；对 `TUniteDescriptor.Modules`（`List<Map>`）解 `{槽名:→#id}`。
  4. 反向建 `TAmmunition.SmokeDescriptor`、`TFireModuleDescriptor.SmokeDescriptor`、`TMountedWeaponDescriptor.Ammunition` 表；核对 75 / 7 / 70 等。
  5. 对 15 个烟幕单位读 Position/TypeUnit/LinkTeam/ApparenceModel/FxModule；比对 `SmokeModule.Radius == Position.Radius`；展开 3 个 Terrain 数值；循 Depiction→Template→Descriptor→Mesh 验证空网格。
  6. 引擎字符串：`WarGame3.exe`（30,103,040 B，`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`）ASCII 搜 `TSmokeModuleDescriptor` / `Terrain` / `SmokeControllerName` / `TimeToLive` / `SmokeDescriptor` / `fx_smoke`；RTTI 读 `archive/shelved/reverse_engineering/re_rtti.txt`。
- 复现入口：`python core\ndf_explore.py class-objs TSmokeModuleDescriptor --limit 12`；`python core\ndf_explore.py object 103193`；`python core\ndf_explore.py props TSmokeModuleDescriptor`。统计脚本在 `%TEMP%` 一次性地跑，未写入仓库。
- **本轮未启动游戏**；`tests` 全 `not_run`。

---

## 13. 来源

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_QA.md`
- `data/reports/schema_reference.json` → `TSmokeModuleDescriptor`（objects=12，6 props）
- `data/ndf/everything.ndfbin` 只读全量解析（`core/ndf.py`；section 12）
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_SCHEMA.md` L393
- `docs/modules/deep/TGameplayTerrain.json` / `.md`；`TPositionModuleDescriptor.json` / `.md`；`TUniteDescriptor.json` / `.md`；`TIAStratModuleDescriptor.json` / `.md`（交叉对账）
- `docs/modules/01-weapons.md` L170–172；`03-visual.md` L55；`05-identity-logic.md` L100–111
- `archive/research/rd_mod-src/development/logs/2026-12-05/smoke-trial-0.4.0/NOTES.md` L12–37, 39–50
- `archive/research/rd_mod-src/development/logs/2026-12-06/ztz100-smoke-removal/NOTES.md` L1–30
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L113、161、228–230、323、336–338
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md` L85–91；units.md / effects.md / guides/weapons.md 0 命中
- `archive/shelved/reverse_engineering/re_rtti.txt` L8881–8882（TSmokeModuleDescriptor / TSmokeModule）；01EF7BA0（refptr<VTGameplayTerrain> trait）
- `WarGame3.exe` 只读 ASCII 串：0x15c8eac `TSmokeModuleDescriptor`／0x15c8ec4 `Terrain`；0x15a5c4c `SmokeControllerName`；0x15aca18 `SmokeModuleName`；0x15be1a4 `SmokeDescriptor`；0x15c17a4 `TimeToLive`
- Web 搜索（TSmokeModuleDescriptor / SmokeController Wargame NDF / TimeToLive SmokeModule Eugen 等）：无本类直接资料；仅有社区说明烟幕由 artillery smoke pos/B 键发起、ResidentMario wargame-data 出现 `Weapon*SmokeDescriptor` 列名（对应 `TAmmunition.SmokeDescriptor`）。
- 未启动游戏；tests 全 `not_run`。
