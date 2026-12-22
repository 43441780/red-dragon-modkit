# TCriticalEffectModuleDescriptor · 致命伤模块表（深度档案）

> 状态 **needs_test**（结构 / 属性 / 引用 / 共享 / T-34 内容 = 确定；Roll 的掷骰与重叠语义、Bounds 的运行时作用、TerrainCriticalEffectTimer 的方向 = 推测）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffectModuleDescriptor.json](../../../data/modules/deep/TCriticalEffectModuleDescriptor.json) · 作者 deep-criticalmodule · 2026-12-21

## 1. 一句话 & 它在单位里怎么接

**它是“暴击之后发生什么”的车型级后果查找表。** 它自己不掷概率：每个单位通过 `Modules["CriticModule"]` 的 selector 落到 9 份之一；命中/地形事件真的发生暴击后，引擎按方向或地形取它的 `EffectsOnFront / EffectsOnSides / EffectsOnRear / EffectsFromTerrain` 列表，再按列表中每个 `TCriticalEffect_*` 自带的 `Roll` 区间选具体效果。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor，Modules 是 List<Map<key, ObjectRef>>)
 ├─ Modules["CriticModule"]      → TModuleSelector #20888
 │      ControllerName = "CriticalEffectController"
 │      Selection      = [ TModuleSelectorFilter #34410 ]   （OR(P11=1, P11=2)，无 Descriptor）
 │      Default        → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles
 │                         ├─ EffectsOnFront     [5 个 TCriticalEffect_*]
 │                         ├─ EffectsOnSides     [6 个]
 │                         ├─ EffectsOnRear      [5 个]
 │                         ├─ EffectsFromTerrain [3 个]
 │                         ├─ Bounds {1:10}
 │                         └─ TerrainCriticalEffectTimer 5.0
 └─ Modules["MouvementHandler"]  → TModuleSelector #22640 → TMouvementHandlerLandVehicleDescriptor #36088
        └─ CriticalEffectModule  → #34437   （和 CriticModule.Default 是同一个对象！）
```

- 两条入边在 **2,204/2,204** 个单位上指向同一个 CE，逐单位比较 **0 mismatch**（见 §6）。
- **概率不在这里**：战斗暴击概率在 `TAmmunition → TModernWarfareHitRollRule` 的 `MinimalCritProbability`（T-34 两条规则都 `0.01`；社区手册说“每次命中基础 1%、步兵免疫、未击穿也能暴击”）；地形暴击概率在 `TGameplayTerrain.CriticalEffectProbability`（全库仅 **5/31** 个地形有，0.01–0.02）。本类只负责“触发了以后选哪个故障”。
- **数值也不在这里**：`TimeOut`、`Multiplier`、`LossRatio`、`Damages`、`Limitation`、`MaxRange`、`LimitOnMG` 全在被引用的 `TCriticalEffect_*` 上；本类只有 4 个列表 + `Bounds` + `TerrainCriticalEffectTimer` + 两个名字字段。

## 2. 9 个实例（全表）

9 个对象、8 个声明属性（prop id 577–584），覆盖全部 2,204 个单位。`ControllerName` 9/9 都是 `"CriticalEffectController"`；`Bounds` 9/9 都是 `{1:10}`。

| # | `_ShortDatabaseName` | 单位数 | CriticModule selector | MH 引用数 | Front / Sides / Rear / Terrain | Timer | 单位例子（采样） |
|---|---:|---:|---:|---:|---|---:|---|
| #34411 | CriticalEffectModule_ToutTerrain | 436 | #20860 | 73 | 5 / 6 / 5 / 3 | 5.0 | Unit_AML_60_20_Serval、Unit_2S23_Nona_SVK、Unit_9K33_OSA |
| #34437 | CriticalEffectModule_Chenilles | 774 | #20888 | 98 | 5 / 6 / 5 / 3 | 5.0 | **Unit_T34_85M**、Unit_2S19_MstaS、Unit_2S7_Pion |
| #34537 | CriticalEffectModule_Infanterie | 372 | #20992 | 4 | — / — / — / —（4 个属性全缺省） | 5.0 | Unit_2eme_REP、Unit_90_Motorstrelki、Unit_ANZ_Commando |
| #35338 | CriticalEffectModule_Roues | 49 | #21839 | 8 | 5 / 6 / 5 / 3 | 5.0 | Unit_BOV_1_POLO、Unit_BOV_3、Unit_DAF4440_NL |
| #43388 | CriticalEffectModule_BoatMedium | 10 | #30483 | 9 | 7 / 7 / 4 / — | 1.0 | Unit_Chamsuri、Unit_Nanuchka_III、Unit_Tarantul_III |
| #43401 | CriticalEffectModule_BoatSmall | 12 | #30496 | 9 | 7 / 7 / 4 / — | 1.0 | Unit_Combat_Boat、Unit_Komar、Unit_Shmel |
| #43434 | CriticalEffectModule_BoatHeavy | 10 | #30532 | 10 | 7 / 7 / 4 / — | 1.0 | Unit_Kongo、Unit_Sovremenny、Unit_Udaloy_II |
| #43694 | CriticalEffectModule_Helico | 262 | #30794 | 69 | 4 / 4 / 3 / — | 5.0 | Unit_AH1_Cobra、Unit_MI24_Hind 族、Unit_AB204B_NL |
| #45192 | CriticalEffectModule_Airplane | 279 | #32296 | 279 | 4 / 3 / 4 / — | 5.0 | Unit_A10_Thunderbolt_II、Unit_A6_Intruder、Unit_A4K_Skyhawk_ANZ |

合计：单位数 **2,204**（774+436+372+49+262+279+10+12+10）；列表条数 44+46+34+9 = **133**；MH 引用数 98+73+4+8+9+9+10+69+279 = **559**。

**各方向的列表条数分布（长度随车型）**

| 车型 CE | Front | Sides | Rear | Terrain |
|---|---:|---:|---:|---:|
| ToutTerrain / Chenilles / Roues | 5 | 6 | 5 | 3 |
| BoatMedium / BoatSmall / BoatHeavy | 7 | 7 | 4 | 0（缺省） |
| Helico | 4 | 4 | 3 | 0（缺省） |
| Airplane | 4 | 3 | 4 | 0（缺省） |
| Infanterie | 0 | 0 | 0 | 0（**四个属性都缺省**） |

- 8 个有表的 CE 里，Front 用 9 类效果、Sides 9 类、Rear 8 类、Terrain 只有 2 类（`IncreaseFuelConsumption`×3 + `ReduceSpeed`×6）。
- `Infanterie` 只有 4 个属性：`_ShortDatabaseName`、`ControllerName`、`Bounds`、`TerrainCriticalEffectTimer`——**四个 Effects 属性是省略，不是空列表**。这对应“步兵没有暴击表”的原版事实（社区手册：critical hits 可施加于 vehicle/tank/plane/helicopter/ship，但 except infantry）。
- 还有 3 个“有 Timer 但没有地形表”的类别（Infanterie / Helico / Airplane）和 1 个“有 Timer 但船没有地形表”的类别（三船）：说明 `TerrainCriticalEffectTimer` 是 9/9 的通用字段，不依赖地形表是否存在。

## 3. 八个声明属性（全表）

类型 / 填充来自 `data/reports/schema_reference.json` + 本轮重算；**加粗**的是实际改表最常动的字段。

| 属性 | 声明类型 | 填充 | 含义 / 典型值 | 改法 / 坑 |
|---|---|---:|---|---|
| **`_ShortDatabaseName`** | TableString | 9/9 | 车型模板内部短名：`CriticalEffectModule_ToutTerrain / Chenilles / Infanterie / Roues / BoatMedium / BoatSmall / BoatHeavy / Helico / Airplane`；9 个值全部唯一。 | 纯标签，不是引用、不参与分派；克隆后保留作备注即可。决定“实际挂到哪个单位”的是 `unit.Modules["CriticModule"]` 指向哪个 selector。 |
| **`ControllerName`** | TableString | 9/9 | 恒为 `"CriticalEffectController"`；与 unit 槽键 `CriticModule`、selector 的 `ControllerName` 三者配套。 | 保持原样；不要写成类名 `TCriticalEffectModuleDescriptor`、字段名 `CriticalEffectModule` 或槽键 `CriticModule`。 |
| **`EffectsOnFront`** | List\<ObjectReference → TCriticalEffect_*\> | 8/9 | 正面暴击表。8 份共 44 条（9 类）。T-34：5 条，见 §4。 | 新效果先 clone 对应 `TCriticalEffect_*`，设 `Roll`/`TimeOut`/数值后加进克隆 CE 的列表；不要原地改共享 #34437 的效果。 |
| **`EffectsOnSides`** | List\<ObjectReference → TCriticalEffect_*\> | 8/9 | 侧面暴击表。8 份共 46 条（9 类）。T-34：6 条。 | 同上。T-34 侧表 4–6 与 10 段各并列两条（减速+转向 / 清弹药+追加伤害）。 |
| **`EffectsOnRear`** | List\<ObjectReference → TCriticalEffect_*\> | 8/9 | 后面暴击表。8 份共 34 条（8 类）。T-34：5 条。 | 同上。没有 `EffectsOnTop`；顶部命中归哪张表未验证。 |
| **`EffectsFromTerrain`** | List\<ObjectReference → TCriticalEffect_*\> | 3/9 | 地形触发暴击表。只有 ToutTerrain / Chenilles / Roues 有，各 3 条，共 9 条（2 类）。T-34：3 条。 | 只有陆地三表有；给 Helico/Airplane/船/步兵加这张表是否生效未知。触发概率在 `TGameplayTerrain.CriticalEffectProbability`（不是本类）。 |
| **`Bounds`** | Map\<Int32,Int32\>（单对 lo→hi） | 9/9 | 9/9 恒 `{1:10}`；全库**只有本类**声明 `Bounds`。不是概率、不是计数器；较像“Roll 的取值域 / 上下界”。 | 建议保持 `{1:10}`；所有效果 `Roll` 都落在界内。改它会不会改变随机域未知（CM-T4）。别把 `Bounds` 与效果的 `Roll` 混淆。 |
| **`TerrainCriticalEffectTimer`** | Float32 | 9/9 | 秒。**5.0×6**（ToutTerrain、Chenilles、Infanterie、Roues、Helico、Airplane）+ **1.0×3**（BoatMedium、BoatSmall、BoatHeavy）。T-34 = 5.0。最像“每 N 秒一次地形暴击检查 / 冷却”；未实测。 | 只对 `EffectsFromTerrain` 非空的表可能有可见作用（推测）。CM-T6：5.0→0.1 看是否更频繁；船/机/直/步兵虽有值但不出地形表。 |

> 类声明了 8 个属性，`Infanterie` 只写了 4 个；其余 8 个实例 8/8 全写。表中所有数值、长度和对象 id 都重新扫过 `everything.ndfbin`。

## 4. T-34 `#34437 CriticalEffectModule_Chenilles` 全明细

**链**：`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888 → Default → #34437`；`Modules["MouvementHandler"] → #22640 → TMouvementHandlerLandVehicleDescriptor #36088 → CriticalEffectModule → #34437`。  
`#34437` 被 **774 单位 / 98 个 LandVehicle 处理器**引用；`#20888` 也是 774 单位；`#36088` 与 `#22640` 各 83 单位。`Bounds {1:10}`，`TerrainCriticalEffectTimer 5.0`，四表长度 **5 / 6 / 5 / 3**。

### 4.1 正面 `EffectsOnFront`（5 条）——瞄具 / 火控 / 主炮

| 对象 id | 类 | Roll | TimeOut | 其他参数 | Token（游戏 en 字典） | 粗读 |
|---:|---|---|---:|---|---|---|
| #47343 | TCriticalEffect_ReduceIdentification | 5:5 | 120 | — | Optical failure | 观瞄故障：识别下降 120 s |
| #47344 | TCriticalEffect_LimitVision | 5:5 | 120 | MaxRange 6000.0 | （无 Token） | 视距上限压到 `MaxRange` 6000（原始值；单位换算见 LimitVision 档案） |
| #47345 | TCriticalEffect_DisableShootInMotion | 6:7 | 120 | — | Stabilization malfunctioning | 稳定器故障：行进间停火/精度问题 |
| #47346 | TCriticalEffect_LimitPrecision | 8:9 | 60 | Limitation 0.05 | Firing computer reset | 火控计算机重启：精度受限 |
| #47347 | TCriticalEffect_DisableShoot | 10:10 | 60 | — | Weapons jammed | 武器卡死：停火 60 s |

- 1–4 段**空**；5 段两条并列（识别 + 视距）。

### 4.2 侧面 `EffectsOnSides`（6 条）——履带 / 油箱 / 弹药架

| 对象 id | 类 | Roll | TimeOut | 其他参数 | Token | 粗读 |
|---:|---|---|---:|---|---|---|
| #47348 | TCriticalEffect_ReduceSpeed | 4:6 | 60 | Multiplier 0.5 | Track / transaxial hit | 履带/横轴被击中：半速 60 s |
| #47349 | TCriticalEffect_ReduceRotation | 4:6 | 60 | Multiplier 0.5 | （无 Token） | 某类转速减半 60 s（车体 or 炮塔未定） |
| #47350 | TCriticalEffect_LoseFuel | 7:8 | 60 | LossRatio 0.25 | Fuel leak | 漏油：60 s 内泄 25% 油量 |
| #47351 | TCriticalEffect_ReduceSpeed | 9:9 | 60 | （无 Multiplier→≈0） | Lost track / transaxial broke | 断履带：停 60 s |
| #47352 | TCriticalEffect_RemoveAmmo | 10:10 | （无） | LossRatio 1.0 | Ammo internal explosion | 弹药内爆：清空备弹（即时） |
| #47353 | TCriticalEffect_AddDamages | 10:10 | （无） | Damages 2.0 | （无 Token） | 追加 2.0 点伤害（即时） |

- 1–3 段**空**；4–6 段两条并列（减速 + 转向）；10 段两条并列（清弹药 + 追加伤害）。

### 4.3 后面 `EffectsOnRear`（5 条）——变速箱 / 引擎 / 油箱

| 对象 id | 类 | Roll | TimeOut | 其他参数 | Token | 粗读 |
|---:|---|---|---:|---|---|---|
| #47354 | TCriticalEffect_ReduceSpeed | 3:5 | 120 | Multiplier 0.25 | Gearbox hit | 变速箱：四分之一速 120 s |
| #47355 | TCriticalEffect_LoseFuel | 6:7 | 60 | LossRatio 0.5 | Major fuel leak | 大量漏油：60 s 泄 50% |
| #47356 | TCriticalEffect_ReduceSpeed | 8:9 | 120 | （无 Multiplier→≈0） | Engine stall | 引擎熄火：停 120 s |
| #47357 | TCriticalEffect_LoseFuel | 10:10 | （无） | LossRatio 1.0 | Fuel tank explosion | 油箱爆炸：油清空（即时） |
| #47358 | TCriticalEffect_AddDamages | 10:10 | （无） | Damages 1.0 | （无 Token） | 追加 1.0 点伤害（即时） |

- 1–2 段**空**；10 段两条并列（油箱爆炸 + 追加伤害）。

### 4.4 地形 `EffectsFromTerrain`（3 条）——崎岖地面 / 泥地 / 断履带

| 对象 id | 类 | Roll | TimeOut | 其他参数 | Token | 粗读 |
|---:|---|---|---:|---|---|---|
| #47359 | TCriticalEffect_IncreaseFuelConsumption | 1:5 | 30 | Multiplier 2.0 | Rough ground | 崎岖地面：油耗 ×2，30 s |
| #47360 | TCriticalEffect_ReduceSpeed | 8:9 | 15 | Multiplier 0.5 | Track in the mud | 泥泞：半速 15 s |
| #47361 | TCriticalEffect_ReduceSpeed | 10:10 | 60 | （无 Multiplier→≈0） | Detracked | 断履带：停 60 s |

- 6–7 段**空**。这三条只由“带 `CriticalEffectProbability` 的地形”触发；全库实际有值的只有 5 个地形（见 §5.3）。

## 5. Roll / Bounds / 地形概率：数据能说什么、不能说什么

### 5.1 形态

- 133 个效果的 `Roll` 全部是 **单对 `Map<Int32,Int32>`**（`{lo: hi}`，不是 List、不是概率小数）；全部 `1 ≤ lo ≤ hi ≤ 10`。
- 9 个 CE 的 `Bounds` 全部是 `Map{1:10}`。`Bounds` 是全库**仅有**本类声明的字段，没有第二个类可对照。
- 各表同方向区间**不是互斥且铺满**：
  - 27 个“方向表”（8 个 CE × 3 个战斗方向 + 3 个地形表）中 **26 个有空洞**、**20 个有重叠**；只有 **Airplane 的 EffectsOnFront** 完整覆盖 1–10（4 条：1–3 / 4–5 / 6–7 / 8–10）。
  - 27 张表里共有 **23 组**“同一表同一方向出现完全相同的 Roll 区间”（例如 T-34 侧表两条 4–6、三条表里的 10）。
  - 空洞例子：T-34 前 1–4、侧 1–3、后 1–2、地形 6–7；重叠例子：T-34 前 5、侧 4–6 与 10、后 10。

### 5.2 推测（不是已证实）

- **最符合数据的读法**：战斗事件先决定“要出一个暴击”（概率在 HitRollRule 的 `MinimalCritProbability`，社区说基础 1%），然后按 `Bounds {1:10}` 掷一个 1–10 的数；该数落在哪个效果的 Roll 区间，就执行/允许该效果；落在空洞里可能什么都不发生；多条区间重叠时可能全部触发，也可能随机挑一条。**低段普遍是轻效果或空、10 段几乎总是重效果（停火、断履带、弹药架、熄火、击毁）**，看起来像“严重度阶梯”——但这是从数据分布得到的解释，未被源码/文档/实机证实。
- 空段也可能是“这一严重度没有故障”的设计，不必认为数据有错。
- Airplane 的 Front 表没有空洞，说明“必须铺满 1–10”不是硬规则。

### 5.3 地形触发概率（跨类证据）

`TGameplayTerrain` 共 31 个对象，只有 5 个有 `CriticalEffectProbability`（Float32），其余 26 个连字段都没有：

| 地形对象 | Name | CriticalEffectProbability |
|---:|---|---:|
| #115225 | BocageLourd | 0.02 |
| #115226 | BocageMoyen | 0.01 |
| #115230 | ChampFriche | 0.01 |
| #115233 | ForetDense | 0.02 |
| #115234 | ForetLegere | 0.02 |

- 全是植被/田地（树篱、休耕地、密林、疏林），没有名字叫 Mud 的 `TGameplayTerrain`；所以 “Track in the mud” 只是复用的 Token 文案，不代表有一个专门的泥地地形对象在触发它。
- 只有 3 个陆地 CE（ToutTerrain/Chenilles/Roues）有 `EffectsFromTerrain`；Helico/Airplane/三船/Infanterie 均无。
- 精确公式（每次 `TerrainCriticalEffectTimer` 掷一次？是否按速度/地形掩码加权？）未知；也未实测 `TerrainCriticalEffectTimer` 是检查间隔还是冷却。

## 6. 引用关系（全库重扫，已核实）

**入边只有两类，共 568 条：**

| 入边 | 引用数 | 说明 |
|---|---:|---|
| `TModuleSelector.Default` | **9** | 每 CE 恰 1 个 selector：#20860→#34411、#20888→#34437、#20992→#34537、#21839→#35338、#30483→#43388、#30496→#43401、#30532→#43434、#30794→#43694、#32296→#45192。9 个 selector 的 `ControllerName` 全 `CriticalEffectController`，`Selection` 全 `[#34410]`（共享 filter，`OR(P11=1,P11=2)`，无 Descriptor）。 |
| `MouvementHandler*.CriticalEffectModule` | **559** | LandVehicle 211 个（7 个目标：ToutTerrain 73 / Chenilles 98 / Infanterie 4 / Roues 8 / BoatMedium 9 / BoatSmall 9 / BoatHeavy 10）+ Helicopter 69 个（全 #43694）+ Airplane 279 个（全 #45192）。 |

- 逐对象递归扫全库 `ObjectReference`（包括 List / Map / MapList 内部）只找到上表两种；**没有任何别的类或属性**引用这 9 个 CE。
- 单位层：2,204/2,204 个 `TUniteAuSolDescriptor` 都有 `Modules["CriticModule"]`（全库只有这一个类有这个槽，共 2,204 条）。`CriticModule` 槽的值全是 9 个 selector；selector 的引用数就是上表的“单位数”一列（436/774/372/49/10/12/10/262/279）。
- 两条入边一致性：对每个单位走 `Modules["MouvementHandler"] → selector → Default → CriticalEffectModule`，与 `Modules["CriticModule"] → selector → Default` 比较：**2,204 个单位全部同目标，0 mismatch，0 解析失败**。

**出边与效果图：**

- 4 个列表共 **133** 条引用 → **133 个互不相同**的 `TCriticalEffect_*` 对象，每个恰被 1 个 CE 引用 1 次；133 个正好等于全库全部 `TCriticalEffect_*` 类对象（15 个类），**没有未引用效果，也没有跨 CE 共享效果**。
- 分方向：Front **44**（9 类）、Sides **46**（9 类）、Rear **34**（8 类）、Terrain **9**（2 类）。合计 133。
- 15 个被引用的类：AddDamages、DieDieDie、DisableShoot、DisableShootInMotion、Disrupt、EvacuateAirplane、IncreaseFuelConsumption、LimitPrecision、LimitVision、LoseFuel、ReduceHelicoManiability、ReduceIdentification、ReduceRotation、ReduceSpeed、RemoveAmmo。
- **共享点**：CE 本身被数百单位共享（#34437 774、#34411 436、#34537 372、#45192 279、#43694 262、#35338 49、三船 10/12/10）；selector 同样共享（#20888 774 等）；MH 处理器也共享（#36088 83）。效果对象虽 1:1，但通过 CE 被整类车型共享。

**Token 文本**（用游戏 en 字典 `core/schema_reference.load_dic_index`，11,992 条，把 52 个哈希解为 50 个文本）：133 个效果里 112 个有 `Token`、21 个无（LimitVision 4、ReduceRotation 3、AddDamages 7、RemoveAmmo 6、LimitPrecision 1）。Token 只影响 UI 文案，不是效果类型。

## 7. 拼装怎么用

### 7.1 选模板

| 你要的单位 | 克隆哪个 CE |
|---|---|
| 履带（T-34 这类） | **#34437 CriticalEffectModule_Chenilles** |
| 全地形轮 | #34411 CriticalEffectModule_ToutTerrain |
| 轮式 | #35338 CriticalEffectModule_Roues |
| 步兵（无暴击表） | #34537 CriticalEffectModule_Infanterie（4 属性，四表缺省） |
| 中型/小型/重型船 | #43388 / #43401 / #43434 |
| 直升机 | #43694 CriticalEffectModule_Helico |
| 飞机 | #45192 CriticalEffectModule_Airplane |

单位本身在 2,204/2,204 中都有 `CriticModule` 槽；新建单位不能没有它（原版全勤）。

### 7.2 在原版 NDF 形态下只改一个单位（T-34 为例）

1. `clone #34437` → CE′。保留 `ControllerName="CriticalEffectController"`、`_ShortDatabaseName`、`Bounds {1:10}`、`TerrainCriticalEffectTimer`。
2. 要改哪个效果就 `clone` 哪个效果对象（如 `#47348`），改 `Roll` / `TimeOut` / `Multiplier` 等；在 CE′ 的对应列表里把旧引用替换为克隆体。
3. 入边 ①：`clone TModuleSelector #20888` → S′，`S′.ControllerName` 照旧、`S′.Selection` 可仍引用共享 `#34410`，`S′.Default → CE′`；把 `unit.Modules["CriticModule"]` 从 `#20888` 改指 S′。
4. 入边 ②：`clone #36088` → MH′（`#36088` 被 83 单位共用）、`clone #22640` → S2′（83 单位共用）；`S2′.Default → MH′`，`MH′.CriticalEffectModule → CE′`；`unit.Modules["MouvementHandler"]` 改指 S2′。
5. 不改共享的 `#34437`、`#20888`、`#36088`、`#22640`、`#34410`。完成。两条入边必须同步（见 CM-T1）。
6. 最小验证：`core/unit_editor.py check` 或拼装页 check；检查所有引用闭合、无悬空。

### 7.3 当前扁平 `project.json` / 对象页怎么改

- `data/editor/project.json` 里没有 `TModuleSelector` 对象（206 个 modules 都是描述符/filter 一类）；T-34 的模块表以 controller 名直挂：
  - `unit.modules[CriticalEffectController].default → tcriticaleffectmoduledescriptor_34437`；
  - `tmouvementhandlerlandvehicledescriptor_36088.props.CriticalEffectModule → tcriticaleffectmoduledescriptor_34437`。
- 改表时要**同时**动这两处：unit 的 `CriticalEffectController` link 的 `default`，以及 `MouvementHandler` 对象里的 `CriticalEffectModule` 属性；只改前面那个，移动处理器还指着旧 CE（反之亦然）。要只改 T-34 而别的 82 个用 `#36088` 的坦克不变，需要先 `clone-module tmouvementhandlerlandvehicledescriptor_36088`，再把 unit 的 `MouvementHandlerController` link 的 `default` 指向克隆 MH。
- 对象页上：T-34 → 模块表点 `CriticalEffectController` 进入 CE 页（可见 8 个直属属性 → 4 个效果列表 → 逐个 `TCriticalEffect_*` 子对象）；点 `MouvementHandlerController` 进入 MH 页，其中 `CriticalEffectModule` 是指回同一 CE 的子模块引用。当前 `/unit` 的 `add_ref`/`remove_ref` 与模块说明按 `DEEP_PLAN §5` 接通后，克隆 CE 的手工步骤与上面一致；`project.json` 的 CE 是完整 8 属性副本（`Bounds` 写作 `{"$map":[[1,10]]}`）。
- 添加/删除列表项：加 `ObjectReference` 到 CE 的 `EffectsOn*`；新效果必须先 clone 一个同类 `TCriticalEffect_*` 再设置 Roll/TimeOut；删就是把引用从列表里去掉。**空表不要留 `[]`**——照 Infanterie 直接省略属性。别把一个对象同时塞进两个列表/两张 CE（原版无此样本）。

### 7.4 想加/改“严重度”

- 只改 Roll 区间：`Roll {lo:hi}` 是 `Map`，在 CE 的 EffectsOn* 里进入具体效果对象改（先在 CE 克隆的列表里换成克隆效果）。
- 只改持续/倍率/阈值：改对应效果对象的 `TimeOut` / `Multiplier` / `LossRatio` / `Damages` / `Limitation` / `MaxRange` / `LimitOnMG`，不碰 CE。
- 想改触发频率：战斗暴击率 → `TModernWarfareHitRollRule.MinimalCritProbability`（另一个类）；地形 → `TGameplayTerrain.CriticalEffectProbability`（另一个类）。
- `Bounds`：保留 `{1:10}`，新 Roll 仍在 1–10 内；`TerrainCriticalEffectTimer`：陆地表 5.0、船 1.0，改前想清楚。

## 8. 坑（务必先看）

1. **共享极重**：#34437 被 **774 个单位**引用（#20888 也 774；MH 侧 #36088/#22640 各 83）；其余 436/372/279/262/49/10/12/10。原地改 CE 或列表里的效果会波及整类车型。
2. **两条入边，要一起改**：`Modules["CriticModule"].selector.Default` 与 `MouvementHandler*.CriticalEffectModule` 在 2,204/2,204 上指同一个 CE。只改一边可能“表没换到”/两套效果混用。哪条真正驱动受击暴击尚未实测（CM-T1）。
3. **四个名字不同**：槽键 `CriticModule`、controller `CriticalEffectController`、MH 字段 `CriticalEffectModule`、类 `TCriticalEffectModuleDescriptor`。不要互相写错。
4. **不要改共享 selector/filter**：#20888 等 9 个 selector 与 `#34410`（3,741 条 Selection 边）都不要原地改；要改就 clone selector 并把 unit 的 `CriticModule` 值换过去。
5. **效果对象 1:1，但别以为“只被引一次”就安全**：133 个效果跨 CE 不共享（各 1 次），却通过 CE 被成百上千单位共享。改一个效果前先 clone CE + 该效果，并把 CE′ 的引用换掉。
6. **Infanterie 的四个 Effects 属性是“缺省”**，不是空 List；不要“修复”成 `[]` 或补条目。这大概率就是“步兵免疫暴击”的落地方式。
7. **Roll 有空洞，也有重叠**：T-34 前 1–4 空、5 两条；侧 1–3 空、4–6 两条、10 两条；后 1–2 空、10 两条；地形 6–7 空。原版不要求铺满。别把重叠当 bug 删，也别把空洞当“漏写”乱填。
8. **Bounds 不是概率**：它是 Int32 对 `{1:10}`，全库仅本类声明；不要把 `Roll` 写成小数、字符串或 List。`Roll` 越界可能永不命中（推测）。
9. **TerrainCriticalEffectTimer 不是 TimeOut**：9/9 有值（5.0×6、1.0×3 船）；只有 3 个陆地 CE 有 `EffectsFromTerrain`。给船/机/直/步兵加地形表是否生效未知；船写 1.0 但没地形表，说明它是独立字段。
10. **触发概率不在本类**：战斗暴击看 `MinimalCritProbability`（T-34 0.01）；地形看 `TGameplayTerrain.CriticalEffectProbability`（5/31，0.01–0.02）。本类只负责“选哪个效果”。
11. **数值都在效果对象上**：`TimeOut` 可能是秒；本类除 `Bounds`/`Timer` 外无数值 gameplay 字段，要在 CE 上直接找 `Multiplier`/`TimeOut` 是找不到的。
12. **Token 只是文案**：112/133 个有、21 个无；同一文本可用不同哈希（“Fuel leak”两处）。不要用 Token 判效果。
13. **没有 `EffectsOnTop`**：官方 Damage 页把顶部也算一个装甲面，但本类没有顶表；顶部命中怎么处理未知（CM-T8）。
14. **`_ShortDatabaseName` 只是标签**：9 个唯一值；不改控制器映射。真正决定用哪张表的是 unit 的 selector Default。

## 9. 关键计数（复核口径）

| 项 | 值 |
|---|---:|
| CE 实例 | **9**（8 属性；prop id 577–584） |
| 单位总数 / 有 CriticModule | **2,204 / 2,204**（全勤） |
| 9 个 selector 的 Default 入边 | **9**（每 CE 1） |
| MH.CriticalEffectModule 入边 | **559**（Land 211 + Heli 69 + Air 279） |
| 总入边 | **568**（没有其它类/属性） |
| 两条路径 mismatch | **0 / 2,204** |
| 效果对象（TCriticalEffect_*） | **133**（15 类），全部被引用、全部 1 次、无共享 |
| 列表条数 Front/Sides/Rear/Terrain | **44 / 46 / 34 / 9** |
| 27 个方向表的空洞 / 重叠 | 26 个表有 72 个空洞值；20 个表有 30 个重叠值；23 组同区间重复 |
| 完整覆盖 1–10 的方向表 | 仅 Airplane.EffectsOnFront |
| Bounds | 9/9 = {1:10} |
| TerrainCriticalEffectTimer | 5.0×6（陆 3 表 + 步兵 + 机 + 直）；1.0×3（三船） |
| 带 CriticalEffectProbability 的地形 | **5 / 31**（BocageLourd 0.02、BocageMoyen 0.01、ChampFriche 0.01、ForetDense 0.02、ForetLegere 0.02） |
| Token | 112/133 有；52 哈希→50 文本；21 个无 Token |
| T-34 CE / selector / MH / MH selector | #34437 / #20888 / #36088 / #22640（774 / 774 / 83 / 83 单位） |

## 10. 实验规格（全部 `status=not_run`；由 lead 的统一测试通道执行）

| id | 改什么 | 看什么 / 判定 |
|---|---|---|
| **CM-T1** 两入边谁驱动 | A：clone #20888 + #34437→CE′，CE′ 的 Front 换成 clone #47347（Roll 1:10, 120s, Weapons jammed），只把 unit.Modules["CriticModule"] 换到克隆 selector；MH 链保持原样。B：只把 clone #36088 的 CriticalEffectModule 指 CE′（clone #22640），CriticModule 保持原链。 | 正面打到暴击：A 出现 120s Weapons jammed → 受击暴击读 CriticModule；B 出现 → 读 MH；都不出现 → 另有来源。确定两条入边的运行时分工。 |
| **CM-T2** Roll 是否区间掷骰 | clone #34437 + clone #47347，把 Roll 从 {10:10} 改 {1:10}，Front 只留这条；两入边接 CE′；对照保留 {10:10}。正面机炮各 ≥20 次暴击。 | {1:10} 若 100% 触发、{10:10} 约 10% → Roll 是 1–10 的覆盖区间；否则是别的权重。 |
| **CM-T3** 空洞与重叠 | clone #34437：a) 侧表只留 Roll {5:5} 的可辨效果，≥30 次侧暴击，数“暴击却无效果”的次数；b) 侧表同时放 clone #47348 ReduceSpeed {4:6} 与 clone #47353 AddDamages {4:6}（2.0），看同一次暴击是否掉血+减速都出现。 | a) 空洞是否真=无效果；b) 同区间多条是全部生效还是择一/加权。 |
| **CM-T4** Bounds 作用 | clone #34437，Bounds {1:10}→{5:5}（再接两条入边），正面 ≥30 次暴击；复测 {1:5}。 | 若只剩 Roll 5 的 Optical failure / LimitVision → Bounds 是随机/校验域；若全不变 → 只是编辑器元数据。 |
| **CM-T5** 清空地形表 | clone #34437→CE′ 两入边接 CE′，省略 EffectsFromTerrain；T-34 在 ForetDense/ForetLegere 跑 3–5 分钟，对照原版。可加原地不动臂。 | Rough ground / Track in the mud / Detracked 与速度/履带效果是否消失；是否只有移动才触发。 |
| **CM-T6** Timer 方向 | clone #34437（两入边接 CE′），Timer 5.0→0.1（A）/ 5.0→50.0（B）/ 留 5.0（C）；同路线同速各 60 s，数地形暴击（或 Detracked）。 | A 明显多于原版、B 几乎不出 → 检查间隔/冷却（秒）；与 Timer 无关 → 另有含义。 |
| **CM-T7** 空表 / 换表 | A：步兵 Unit_2eme_REP 的 CriticModule 改指 clone #34437 的 selector；B：T-34 的 CriticModule 改指 #34537。 | A 步兵是否开始出车辆故障、B 坦克是否停止出暴击 → 证“空 Effects=无效果”+ CriticModule 是入口（若不变回 CM-T1）。 |
| **CM-T8** 顶部命中 | 用迫击炮/榴弹/航弹从上方打 T-34，与正/侧/后对照。 | 出现哪张表的效果，或完全无故障 → 判定没有 Top 表时 top 命中的归属。 |
| **CM-T9** 地形概率（跨类） | clone TGameplayTerrain.ForetDense #115233：CriticalEffectProbability 0.02→0.5 / 0（另开地图），其余原样。 | 地形暴击频率是否随字段变 → 确认触发概率来源；设 0 应无地形暴击。 |

## 11. 未解 / open_questions

- **Roll 精确语义**：1–10 的均匀 d10？空洞=无效果还是默认回退？重叠=全部生效还是择一/加权？为什么既有大量空洞也有 23 组重复区间？只能通过 CM-T2/T3 定。
- **Bounds 的运行时作用**：全库仅本类声明、9/9 都是 `{1:10}`；是随机域、校验范围，还是纯编辑器标注？改它是否改变随机域？
- **TerrainCriticalEffectTimer 到底是什么**：每 N 秒一次检查 / 两次地形暴击的最小间隔 / 一次地形效果最长持续？船 1.0 但无地形表、陆/机/直 5.0，为何不同？
- **地形触发的完整公式**：`TGameplayTerrain.CriticalEffectProbability`（5/31 地形，1–2%）与 Timer 如何组合？每次 tick 掷一次？按速度/地形掩码加权？为什么没有任何“泥地”地形有该字段，却有 `Track in the mud`/`Stuck in the mud` 这些 Token（还有别的触发路径还是纯文案）？
- **两条入边分工**：2,204/2,204 上 CriticModule→selector→Default 与 MH.CriticalEffectModule 同目标；受击暴击读哪条、地形读哪条？不同步时哪边生效？
- **顶部命中 / 无 Top 表**：顶部命中归 Rear、归别处、还是完全不进本类？官方页面只称 top 是一个装甲分区。
- **暴击触发前提**：基础 1% 每次命中（含未穿透）、步兵免疫、accuracy >85% 溢出加暴击率——均来自社区手册（标 POSSIBLY WRONG），且 `MinimalCritProbability` 是底限还是基础未明（详 `TModernWarfareHitRollRule` 档案）；它如何把“暴击事件”接到 Roll 表也不清楚。
- **`_ShortDatabaseName` 是否纯标识**：9 个唯一值，是否被引擎某个地方按名取模板？
- **给本来无地形表的车型加 `EffectsFromTerrain` 是否生效**（Helico / Airplane / 三船 / Infanterie），它们仍有 Timer。
- **效果对象跨表/跨 CE 共享**：原版 133 个严格 1:1；克隆后让两个方向共用同一效果对象是否可接受，未知。
- **缺省 vs 空 List**：Infanterie 是省略 4 个属性；显式写 `[]` 是否等价、能否加载？原版无样本。

## 12. 来源

- `docs/UNIT_AUTHORING_GUIDE.md` §3.2（T-34 模块表第 3 行 CriticModule→CriticalEffectController→TCriticalEffectModuleDescriptor）、§3.3（2,204 全勤）、§3.6（T-34 关键字段）
- `docs/NDF_DATA_GRAMMAR.md` §4.2（全勤 2,204 含 CriticalEffect；T-34 链）
- `docs/modules/02-defense.md` §TCriticalEffectModuleDescriptor + 各 `TCriticalEffect_*` 节（旧浅层；本轮逐项复算）
- `docs/modules/00-overview.md` §3（共享 #34437 774、#36088 83 等）
- `docs/modules/deep/TModuleSelector.json` / `.md`（selector 机制、Selection=[#34410]、ControllerName 表）
- `docs/modules/deep/TModernWarfareHitRollRule.json` / `.md`（MinimalCritProbability=0.01、1% 基础暴击、accuracy 溢出说法）
- `docs/modules/deep/TModernWarfareDamageModuleDescriptor.json` / `.md`（MaxDamages 与 AddDamages 的扣血关系）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` §Fuel（LossRatio / TimeOut 语义）；同目录 `units.md` 本构建只有 health/armor/experience/morale，**没有 critical effects 段**
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`（CriticModule → TCriticalEffectModuleDescriptor，2,204）
- [Eugen 官方 Damage 页](https://www.wargame-rd.com/en/rd-gameplay-damage.html)（critical blows 非穷举列表与地形故障；无 Roll/Bounds 公式）
- [Wargame: Red Dragon Values Manual §6.6 Critical Hits](https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf)（每次命中基础 1% 暴击；除步兵外皆可；未造成伤害也可暴击；accuracy >85% 溢出加暴击率，作者标 POSSIBLY WRONG）
- [Wargame Fandom Damage 页](https://wargame.fandom.com/wiki/Damage)（List of Critical Hits；本轮 fetch 超时，仅用搜索摘要，不作数值依据）
- `archive/shelved/bigmek_data/schema/loc_tc_unites.json`（TC 本地化表；仅交叉核对 Token，最终用游戏 en 字典）
- `data/ndf/everything.ndfbin` + `core/ndf_explore.py` / `core/schema_reference.py`（本轮 %TEMP% 只读脚本全库重算：对象/属性/入边/单位/Roll/Bounds/Timer/Token/地形概率）
- 查过但没找到：`EffectsOnFront`、`EffectsOnSides`、`EffectsOnRear`、`EffectsFromTerrain`、`TerrainCriticalEffectTimer`、`TCriticalEffectModuleDescriptor`、`CriticalEffectModule`、`Roll 1-10` —— 没有专门讲解本类 / Roll 机制的社区整页文档。
