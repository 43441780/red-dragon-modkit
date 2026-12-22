# TCriticalEffect_IncreaseFuelConsumption · 致命效果·提高燃料消耗（深度档案）

> 状态 **needs_test**（3 实例 / 4 个声明属性 / 全部取值 / 3 条入边 / 1,259 单位覆盖 / T-34 #47359 已回库确定；“油耗 × Multiplier（2.0）、持续 TimeOut 秒”有类名 + 本机 WarGame3.exe 类描述串 + 只读反汇编支撑，但未实机；**社区把 `Rough ground` 说成减速，且无人说油耗**，此冲突是首要未决）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）；全部计数为本轮回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_IncreaseFuelConsumption.json](../../../data/modules/deep/TCriticalEffect_IncreaseFuelConsumption.json) · 作者 deep-increasefuel · 2026-12-21

## 1. 一句话 & 在链上的位置

**地形触发的限时油耗乘数。** 它挂在车型级 `TCriticalEffectModuleDescriptor` 的 `EffectsFromTerrain` 地形表里；地形事件按 `Roll` 抽中它后，在 `TimeOut` 秒内把燃料消耗乘以 `Multiplier`。全库只有 **3 个实例**，三份陆上 CE 各 1 条、都在 `EffectsFromTerrain[0]`：**#47322**（ToutTerrain `#34411`，{1:4}，60 s，×2.0）、**#47359**（Chenilles `#34437`，{1:5}，30 s，×2.0，**T-34 用**）、**#48047**（Roues `#35338`，{1:2}，60 s，×2.0）。三个 Token 全是 `Rough ground`。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888
 │     Default → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles
 │       ├─ EffectsFromTerrain[0]  #47359  TCriticalEffect_IncreaseFuelConsumption  {1:5}  30s  ×2.0  Rough ground   ← 本类
 │       ├─ EffectsFromTerrain[1]  #47360  TCriticalEffect_ReduceSpeed              {8:9}  15s  ×0.5  Track in the mud
 │       └─ EffectsFromTerrain[2]  #47361  TCriticalEffect_ReduceSpeed              {10:10} 60s  [缺 Multiplier]  Detracked
 ├─ Modules["MouvementHandler"] → selector #22640 → TMouvementHandlerLandVehicleDescriptor #36088
 │     CriticalEffectModule → #34437（同一 CE）
 └─ Modules["Fuel"] → selector #28607 → TFuelModuleDescriptor #41574：FuelCapacity 550.0 / FuelMoveDuration 400.0
```

- **只在 `EffectsFromTerrain`**：Front / Sides / Rear 都是 0；只出现在 3 份**陆上** CE。Airplane `#45192`、Helico `#43694`、三船 `#43388/#43401/#43434`、Infanterie `#34537` 都没有它。
- **完整入边只有 3 条**，每对象恰 1 条：`#34411[0]→#47322`、`#34437[0]→#47359`、`#35338[0]→#48047`。**无出边**（4 个字段都不是 ObjectReference）；无未用对象、无跨 CE 共享。
- **覆盖**：三份 CE 分别 436 / 774 / 49 个单位 → 合计 **1,259 / 2,204（57.1%）**；其中 1,215 个有 Fuel 模块，**44 个没有**（40 辆货运/补给卡车 + 4 个 Barge/ProtoBatal）。
- **只声明 4 个属性**：`Roll`（Map）、`Token`（LocalisationHash）、`TimeOut`（Float32）、`Multiplier`（Float32），prop id **754–757**（声明顺序 Roll、Token、TimeOut、Multiplier）。没有概率/叠层/速度/加速度字段。
- **冲突**：官方 Damage 页与 Fandom / Boot Camp / zoc 引文 / 200-Page Guide 都把 `Rough ground` 描述为“变慢直到计时或离开森林”，没有一处说油耗；而类名与引擎描述串明确写 “Increase fuel consumption. Multiplier : ”。见 §7、§8 与 IFC-T10。
- **旧浅层复核通过**：`docs/modules/02-defense.md` L192–198 的“仅地形 / 2.0 / 30 或 60 s / 恒 Rough ground / T-34 #47359”均复核通过；本轮补充 CE 与 Roll 的具体值、引用/共享、1,259 与 44 无 Fuel、地形概率、引擎串与反汇编。

## 2. 声明属性（4/4，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 3 个实例的值 / 改法 |
|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 3/3 | 在 CE 地形表里被抽中的骰区 | `{1:4}`（ToutTerrain #47322）、`{1:5}`（Chenilles #47359）、`{1:2}`（Roues #48047）；全部从 1 起。若均匀 d10 → 条件 40% / 50% / 20%。改 hi 扩概率；详 §2.3 |
| **`Token`** | `LocalisationHash` | 3/3 | 提示文本哈希（纯 UI） | 3/3 同一哈希 `59119659438275` = **`Rough ground`**；全库该哈希只在这 3 处 |
| **`TimeOut`** | `Float32`（秒） | 3/3 | 效果持续秒数 | 60.0×2（#47322、#48047）、30.0×1（#47359 / T-34）；不是 CE 的 `TerrainCriticalEffectTimer`（5.0） |
| **`Multiplier`** | `Float32`（乘数） | 3/3 | 油耗倍率 | **3/3 恒 2.0**（×2 = +100%，不是 +2%）；全库唯一值，没有 1.0 / 缺省样本 |

> `schema_reference.json` 按字母序列 `Multiplier, Roll, TimeOut, Token`；**类声明顺序（prop id）**是 `Roll 754`、`Token 755`、`TimeOut 756`、`Multiplier 757`。3 个对象都只写这 4 个属性，全部无 `ClassNameForDebug`、无其它已写属性；`schema_reference` 的 fill 全部 1.0。

### 2.1 `Multiplier`：2.0 是“油耗翻倍”

- 3/3 都填 **2.0**（Float32 精确值，raw `0x40000000`）；全库没有 1.0、0.5 或其它值，也没有缺省。
- 语义由三条证据叠起来：
  1. 类名 `TCriticalEffect_IncreaseFuelConsumption`；
  2. 本机 `WarGame3.exe` 的类描述串块：`TCriticalEffect_IncreaseFuelConsumption\0Increase fuel consumption. Multiplier : \0`（文件偏移 22,809,136 起）；
  3. 只读静态反汇编：本类 vtable 槽 16 用 `[this+0x2c]` 拼上述描述串 → `[this+0x2c]` 就是 `Multiplier`；槽 11 把某个运行时 1.0 基准槽 `[entry+0x28]` 乘以 `[this+0x2c]` 并写入，槽 12 把它复位 1.0；全 exe 只有本类调用这个 +0x28 setter（§8）。
- **读法**：最终油耗 = 基础/当前油耗 × `Multiplier`（2.0 → 2 倍；比无效果多 100%）。不是百分数（别写 200）、不是增量（不是 “+2 倍”）。没有 1.0 或 0 的原版样本，是否 clamp / 0 和负数行为未测。
- **量级**：按 Toolkit 的 `baseFuelUsePerUpdate = FuelCapacity / FuelMoveDuration × 0.2`（0.2 s tick）：T-34 `550/400` → 0.275/tick = **1.375 L/s**；×2 → 0.55/tick = **2.75 L/s**；#47359 的 30 s 共 **82.5 L（油箱 15%）**，比基线多 41.25 L（7.5% 容量，= 60 s 的基础耗油）。这是公式推算，未实测。
- 与其它系统叠加：Toolkit 说 “Activity multipliers and leaks also affect consumption”，但未点名本类；活动倍率、LoseFuel、地形基础减速、压制等如何一起算，全未测（IFC-T1/T8）。

### 2.2 `TimeOut`：30 / 60 秒

- #47359（Chenilles / T-34）**30.0 s**；#47322（ToutTerrain）与 #48047（Roues）都 **60.0 s**。
- 含义按同族读作“从被选中起持续的秒数”；是否只在实际移动 / 仍在有效地形内时计时、暂停是否停表、到期是否同 tick 恢复，均未测。
- 与 `TerrainCriticalEffectTimer`（三份 CE 均 5.0）不是一回事：后者是 CE 级表字段，最像“地形暴击检查间隔 / 冷却”（CE 档案未定），不是本效果的持续时间。
- 全库 3/3 都填，无 0 / 负 / 缺省样本（IFC-T4）。

### 2.3 `Roll`：三条低段区间 + 同表 ReduceSpeed 的完整对照

三份 CE 的 `EffectsFromTerrain` 都恰 3 条、索引 0 都是本类；**本类区间与同表 ReduceSpeed 不重叠**，但表内有空洞：

| CE（`_ShortDatabaseName`） | [0] 本类 IncreaseFuelConsumption | [1] ReduceSpeed | [2] ReduceSpeed | 空洞 |
|---|---|---|---|---|
| #34411 `CriticalEffectModule_ToutTerrain`（436 单位） | **#47322** `{1:4}` 60 s ×2.0 `Rough ground` | #47323 `{6:7}` 30 s ×0.5 `Mud` | #47324 `{9:10}` 30 s [缺 Multiplier] `Stuck in the mud` | 5、8 |
| #34437 `CriticalEffectModule_Chenilles`（774 单位） | **#47359** `{1:5}` 30 s ×2.0 `Rough ground` | #47360 `{8:9}` 15 s ×0.5 `Track in the mud` | #47361 `{10:10}` 60 s [缺 Multiplier] `Detracked` | 6–7 |
| #35338 `CriticalEffectModule_Roues`（49 单位） | **#48047** `{1:2}` 60 s ×2.0 `Rough ground` | #48048 `{4:5}` 30 s ×0.5 `Mud` | #48049 `{8:10}` 60 s [缺 Multiplier] `Stuck in the mud` | 3、6–7 |

- 若 Roll 是 CE.Bounds `{1:10}` 上的均匀 d10 闭区间，则“已发生一次地形暴击”的条件下本类被选中的概率：ToutTerrain **4/10**、Chenilles **5/10**、Roues **2/10**。**这是推断，未测**。
- 空洞 = 该 CE 该地形表没有任何条目覆盖的 roll 值；是否等于“什么都不发生”未测（CE 档案的强推测）。不要把洞补满；想只测本类就清掉同表其它条目。
- 扩大 Roll 要检查同表重叠：例如 Chenilles `{1:5}` → `{1:10}` 会覆盖 `#47360 {8:9}` 与 `#47361 {10:10}`；`{1:5}` → `{1:7}` 只填 6–7 洞，不重叠。若区间重叠时全部生效还是择一，未测。
- 三个 CE 的 `Bounds` 全是 `{1:10}`，`TerrainCriticalEffectTimer` 全是 5.0；没有第二套 Roll 规则可对照。

### 2.4 `Token`：全部 `Rough ground`

- 3/3 都填同一个 `LocalisationHash` **59119659438275** → `Rough ground`（游戏 us 字典 11,992 条解码）。全库扫描该哈希只命中这 3 个 `Token` 字段。
- 纯 UI 提示（同族口径）；改它不会改倍率。**社区却把这个 Token 当成减速状态名**（§7）；不要用 Token 反推效果。删 Token 是否只是不出字/校验失败未测（原版无缺省样本）。

## 3. 3 个实例全表 & 分布

| id | CE | `_ShortDatabaseName` | 方向 / 索引 | Roll | TimeOut | Multiplier | Token | 单位数（有 Fuel） |
|---:|---:|---|---|---|---:|---:|---|---:|
| **47322** | 34411 | CriticalEffectModule_ToutTerrain | EffectsFromTerrain[0] | {1:4} | 60.0 | 2.0 | Rough ground | 436（416） |
| **47359** | 34437 | CriticalEffectModule_Chenilles | EffectsFromTerrain[0] | {1:5} | 30.0 | 2.0 | Rough ground | 774（770） |
| **48047** | 35338 | CriticalEffectModule_Roues | EffectsFromTerrain[0] | {1:2} | 60.0 | 2.0 | Rough ground | 49（29） |

- **3 个参数签名**（三条互不相同：Roll 与 TimeOut 都不同）：没有跨实例同值合并；差异只在所在 CE（与 id）。
- 方向分布：Front 0 / Sides 0 / Rear 0 / **Terrain 3**；CE 分布：ToutTerrain 1 / Chenilles 1 / Roues 1；其余 6 份 CE 全 0。
- 值域：Multiplier `{2.0:3}`；TimeOut `{60.0:2, 30.0:1}`；Roll `{1:2}×1、{1:4}×1、{1:5}×1`；Token `Rough ground×3`。
- **覆盖**：#34411 436（MT3 293 + MT7 143）、#34437 774（MT5 516 + MT8 258）、#35338 49（MT2 49）→ **1,259 / 2,204 = 57.1%**（按两条入边链重算 0 mismatch）。
- **44 个受影响 CE 的单位没有 Fuel 模块**（无油可耗，推定为空操作；未测）：
  - ToutTerrain 20 = MT3 15 辆货运/补给卡车（`Unit_CAN_HLVW`、`Unit_FIAT_6602_ITA`、`Unit_HEMTT`、`Unit_Kolos`、`Unit_MAN_Kat1_6x6`、`Unit_MC3_Cargo_ANZ`、`Unit_Oshkosh`、`Unit_P93_Scania`、`Unit_SAMIL_100_SA`、`Unit_SAMIL_50_supply_SA`、`Unit_T813`、`Unit_T815_Kolos`、`Unit_T815_RDA`、`Unit_Ural_4320`、`Unit_HEMTT_E3`）+ MT7 5 个（`Unit_Alvis_Stalwart`、`Unit_Amfibiebil_101`、`Unit_Terra_865BM_KPI`、`Unit_Barge_OTAN`、`Unit_ProtoBatal_OTAN`）。
  - Chenilles 4（全 MT8）：`Unit_AMX_PRVR_NL`、`Unit_MTLBVM`、`Unit_Barge_PACT`、`Unit_ProtoBatal_PACT`。
  - Roues 20（全 MT2）：全部为 cargo/supply 卡车（`Unit_DAF4440_Cargo_NL`、`Unit_M35_Cargo`、`Unit_Ural_375D_cargo` 等）。
- **参数签名等于“每个 CE 一套”**：同 CE 只有一条 IFC；同一 CE 的所有单位共享这一条，不存在按单位覆写。

## 4. 地形「表」：`TGameplayTerrain.CriticalEffectProbability`（5/31）

NDF 里**没有任何 ObjectReference 从地形指向 CE 或本效果**；地形对象 31 个里只有 5 个写了 `CriticalEffectProbability`，它们的量级/名称如下（用回库脚本复核）：

| 地形 id | Name | CriticalEffectProbability | SpeedModifierTrack | SpeedModifierWheel | 备注 |
|---:|---|---:|---:|---:|---|
| #115225 | BocageLourd | 0.02 | 0.36 | 0.30 | 树篱（重） |
| #115226 | BocageMoyen | 0.01 | 0.50 | 0.40 | 树篱（中） |
| #115230 | ChampFriche | 0.01 | 0.90 | 0.70 | 休耕地 |
| #115233 | ForetDense | 0.02 | 0.60 | 0.30 | 密林 |
| #115234 | ForetLegere | 0.02 | 1.00 | 1.00 | 疏林（地形本身完全不减速） |

- 其余 26 个 `TGameplayTerrain` 连 `CriticalEffectProbability` 字段都没有；没有名叫 `Mud` 的地形对象（`Mud` / `Track in the mud` 等只是同表 ReduceSpeed 的 Token）。
- 全库没有任何 ObjectReference 指向这 5 个地形（31 个地形里只有 3 个 Smoke 被 `TSmokeModuleDescriptor` 引用）；地形是由地图/关卡系统按名称等其它路径选用的（NDF 内无引用）。
- **条件概率推算（推断，未测）**：如果每次先由 `CriticalEffectProbability` 决定“发生一次地形暴击”，再按 `Bounds {1:10}` 均匀 d10 掷 Roll，那么单次检查选中本类的概率 = 地形概率 × 区间长度/10：

| 地形 | 概率 | ToutTerrain #34411（1–4） | Chenilles #34437（1–5） | Roues #35338（1–2） |
|---|---:|---:|---:|---:|
| ForetDense / ForetLegere / BocageLourd | 0.02 | 0.008（0.8%） | 0.010（1.0%） | 0.004（0.4%） |
| BocageMoyen / ChampFriche | 0.01 | 0.004（0.4%） | 0.005（0.5%） | 0.002（0.2%） |

- 但“每次检查”是什么：每 tick？每 `TerrainCriticalEffectTimer=5.0 s`？只在移动中？速度加权？**未知**（CE 档案 CM-T6/CM-T9、本档案 IFC-T11）。这里的地形概率是整张地形表的共同入口，不是本类专属概率。
- 地形自带 `SpeedModifier*` 是**另一层**减速：ForetDense 的 track 0.6、wheel 0.3；但 ForetLegere 全 1.0 也有 0.02 概率。所以“在森林里变慢”与“Rough ground 提示”在实机里未必是同一机制。

## 5. T-34-85M：是哪一条 & 数值推算

**链**：`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888（ControllerName='CriticalEffectController'，Selection=[#34410]）→ Default → TCriticalEffectModuleDescriptor #34437 CriticalEffectModule_Chenilles`；同单位 `Modules["MouvementHandler"] → TModuleSelector #22640 → Default → TMouvementHandlerLandVehicleDescriptor #36088 → CriticalEffectModule = #34437`。全库 2,204/2,204 单位两条入边指向同一 CE（0 mismatch）。#20888 与 #34437 各 774 单位；#22640 与 #36088 各 83 单位。

- **T-34 的 IFC = `#47359`**：`#34437.EffectsFromTerrain[0]`，Roll `{1:5}`、TimeOut **30.0**、Multiplier **2.0**、Token `Rough ground`。同表 `[1] #47360`（ReduceSpeed，{8:9}/15s/0.5/Track in the mud）与 `[2] #47361`（ReduceSpeed，{10:10}/60s/缺Multiplier/Detracked）；6–7 空。
- T-34 的正面 5 条 / 侧面 6 条 / 后方 5 条都没有 IFC：它**只能从地形表触发**，受击暴击不会抽到（原版）。
- T-34 的 Fuel = `#41574`（`FuelCapacity 550.0`、`FuelMoveDuration 400.0`，5 单位共享：T-34B / T-34-85M / T-34-85M1 / T-34NK / T-34-85 URSS）。按 Toolkit 公式：
  - `baseFuelUsePerUpdate = 550/400 × 0.2 = 0.275` / 0.2 s tick = **1.375 L/s**；满油 400 s。
  - IFC ×2.0 → 0.55 / tick = **2.75 L/s**；30 s 共 **82.5 L = 容量 15%**；基线 30 s 为 41.25 L，**额外 41.25 L（7.5% 容量，等价 60 s 基础耗油）**。
- 三个 CE 的量级样例（同公式；假设整个 TimeOut 都在移动、只算基础耗油，未实测）：

| CE / 实例 | 代表单位 | Fuel（其自身 Fuel 对象） | 基础 L/s | TimeOut | ×2 期间总耗 | 基线 | 额外 | 占容量 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| ToutTerrain #34411 / #47322 | `Unit_AMX_10_RC #18669` | 520 L / 1000 s | 0.52 | 60 s | 62.4 L | 31.2 L | 31.2 L | 12.0%（额外 6.0%） |
| Chenilles #34437 / #47359 | `Unit_T34_85M #19914` | 550 L / 400 s | 1.375 | 30 s | 82.5 L | 41.25 L | 41.25 L | 15.0%（额外 7.5%） |
| Roues #35338 / #48047 | `Unit_BOV_1_POLO #18773` | 220 L / 600 s | 0.3667 | 60 s | 44.0 L | 22.0 L | 22.0 L | 20.0%（额外 10.0%） |

> 这些数字说明“一次 30–60 秒的 ×2”大约吃掉 12–20% 的油箱（其中一半是本应消耗的基线）；数值随各车 `FuelCapacity/FuelMoveDuration` 变，不是固定值。如果社区说的减速同时成立，按秒计费会让森林中的“每公里油费”更高，但这一点未被官方/数据确认。

## 6. 引用关系与共享

| CE | selector（ControllerName / Selection） | selector 用户 | handler `CriticalEffectModule` 引用数 | CE 单位（有 Fuel） | 含 IFC 的入边 |
|---|---|---:|---:|---:|---|
| #34411 ToutTerrain | #20860 / CriticalEffectController / [#34410] | 436 | 73 | 436（416） | #34411.EffectsFromTerrain[0] → #47322 |
| #34437 Chenilles | #20888 / CriticalEffectController / [#34410] | 774 | 98 | 774（770） | #34437.EffectsFromTerrain[0] → #47359 |
| #35338 Roues | #21839 / CriticalEffectController / [#34410] | 49 | 8 | 49（29） | #35338.EffectsFromTerrain[0] → #48047 |

- **入边**：全库 ObjectReference 递归扫描命中 3 个目标 id 的边共 **3 条**（每个对象恰 1 条，全在各自 CE 的 `EffectsFromTerrain[0]`）；没有其它类/属性引用它们。**出边 0 条**。
- **对象级不共享、CE 级共享极重**：3 个效果对象各自只被 1 个 CE 引用，但 CE 的 436 / 774 / 49 个单位都共享同一条效果。只改任意一个 `#473xx` 会波及整个 CE 覆盖的单位。
- `TModuleSelector.Default` 有 3 条（#20860/#20888/#21839，`CriticalEffectController`、`Selection=[#34410]`）；`TMouvementHandlerLandVehicleDescriptor.CriticalEffectModule` 有 73 + 98 + 8 = 179 条（另有 Infanterie 4、船 9+9+10、直升机 69、飞机 279 等其它 CE）。**这两条入边必须一起接**：全库 2,204 单位 0 mismatch。
- 无 `EffectsOnFront / EffectsOnSides / EffectsOnRear` 入边；原版 133 个 `TCriticalEffect_*` 对象都是 1 CE 1 次引用（CE 档案 §6）。

## 7. 社区资料对照：查过什么，冲突在哪

| 来源 | 说了什么 | 对本类意味着 |
|---|---|---|
| [Eugen 官方 Damage 页](https://www.wargame-rd.com/en/rd-gameplay-damage.html) | 非穷举清单：`Fuel leak: the unit loses fuel, even at a standstill`；`Muddy ground: moves more slowly up to the end of the muddy patch`；`Arduous ground: moves more slowly until the timer or the patch comes to an end`；Gearbox hit / Track/Transaxial stuck / Detracked / Engine stall… | **没有 “Rough ground” / “fuel consumption increased” 条目**；唯一燃料类条目是 Fuel leak（那是 LoseFuel）。官方没有给本类的数字/公式 |
| [Fandom Damage 页](https://wargame.fandom.com/wiki/Damage)（搜索摘要；直连超时） | “Rough Ground: The unit moves slower until the timer expires or the unit leaves the forested area.” 地形暴击来自 forest 等 rough terrain | 与“油耗 ×2”冲突；没有说 fuel |
| [ozkriff/zoc issue #233 comment](https://github.com/ozkriff/zoc/issues/233#issuecomment-244720655)（GitHub API 全文） | 引 Wargame RD critical hits 清单：“Rough Ground: The unit moves slower until the timer expires or the unit leaves the forested area.” | 与 Fandom 同一段文字；仍是减速 |
| [r/wargamebootcamp Boot Camp 2.1](https://www.reddit.com/r/wargamebootcamp/comments/4xiyik/boot_camp_guide_21_basic_combat_mechanics/)（搜索摘要；redlib 镜像直连超时） | “Rough Ground: Generally occurs in forests. The unit moves much slower until the crit expires or the unit leaves the forest.” | 仍是减速，未提 fuel |
| [Steam 200-Page Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292)（搜索摘要） | 粗糙地形会让单位变慢，出现 “Rough Ground debuffs” | 仍是减速（玩家用词），未提 fuel |
| [Steam 讨论 Fuel Consumption](https://steamcommunity.com/app/251060/discussions/0/364043054112521282/)（搜索摘要；直连超时） | “Fuel is used per second of movement… same fuel to travel at 20 kph [in wood] as on a road at 110 kph.” | 支持“按移动秒数耗油、不按里程”；没提本类 |
| WGRD Mod Toolkit `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` §Fuel | `baseFuelUsePerUpdate = FuelCapacity/FuelMoveDuration*0.2`；“Activity multipliers and leaks also affect consumption”；其后只讲 `LossRatio` / `TimeOut` 的漏油 | 给基础公式；**完全没有点名 IncreaseFuelConsumption / Multiplier / TimeOut** |
| 本机 `WarGame3.exe` 描述串 | `Increase fuel consumption. Multiplier : ` | 唯一直说 “increase fuel consumption” 的文本；来自可执行文件的类描述元数据 |

- 查过但没找到：`IncreaseFuelConsumption`、`Increase fuel consumption`、`Rough ground fuel` 的社区整页说明；WGRD Toolkit 与 rd_mod docs 里也没有本类。官方/社区的 “Rough ground” 语义**一致是减速**，**没有任何一处说油耗**。
- 两种可能：**(a)** 社区把地形自带 `SpeedModifier*` 与同表的 ReduceSpeed 条目（`Mud` / `Track in the mud` / `Stuck in the mud` / `Detracked`）统一叫做 “Rough Ground” 的减速——但 NDF 里 `Rough ground` Token 只挂在本类，所以这需要实机核实；**(b)** 引擎的 `IncreaseFuelConsumption` 类同时还施加隐藏的减速。**数据与可执行文件只能证明“油耗倍率”；不能证明“减速”**，反之社区也没提油耗。→ IFC-T10。

## 8. 静态反汇编（WarGame3.exe，Build 131544；只读、未运行）

用 `pefile` + `capstone` 在 `%TEMP%` 只读分析；RTTI 名 `archive/shelved/reverse_engineering/re_rtti.txt:8467`。地址均为 VA（imagebase 0x400000）：

1. **类链**：RTTI TD `0x01EE6448` → COL `0x01BC0D80` → **vtable `0x019C1218`**（17 槽）。槽 10 `0x00C51390`、槽 11 **`0x00C5F210`**、槽 12 **`0x00C59E20`**、槽 13 `0x00C582D0`、槽 16 `0x00C5CCB0`。
2. **槽 16 = 描述串**：读 `[esi+0x2c]`，`push 0x19c1658`（其 `.rdata` 内容为 `Increase fuel consumption. Multiplier : `）→ 拼接浮点数格式化 → **`[this+0x2c]` 就是 `Multiplier`**。槽 13 也拿 `[other+0x2c]` 与 `[this+0x2c]` 比较（排序/优先级）。
3. **槽 11（apply）**：先 `[0x202e330]+0x184` → 取数组 `[eax*4+0x2036ba0]` → 虚拟调用 `[vtable+0x40]` 取得两张列表 → 用 `[ebp+8]` 指向的 16 位 id 查 entry → `movss xmm0,[entry+0x28]`；`mulss xmm0,[this+0x2c]`；`call 0xC79090`。`0xC79090` 把 `[entry+0x28]` 写成 xmm0 并通知 entry+0xc 的关联对象（把同值写到它的 +0x28）。→ **用本类 Multiplier 乘一个运行时槽**。
4. **槽 12（reset）**：对同一 entry 调 `0xC79090(..., 1.0f)`（`0x3f800000`）→ **把该槽复位为 1.0**。
5. **专属 setter**：全 `.text` 的 `call 0xC79090` 只有两处——`0xC5F2EA`（槽 11）与 `0xC59EE8`（槽 12）；也就是说 **+0x28 这个 1.0 基准乘子槽只有本类在使用**。相比之下 LoseFuel 写的是 `0xC790C0`（entry+0x1c）与 `0xC790F0`（entry+0x24）；ReduceSpeed 写 handler 的 +0x138 容器；ReduceRotation 写 handler 的 +0x14c 容器（见各自档案）。
6. **解释边界**：这是“专属的、初值 1.0 的乘子槽”，与类名/描述串 “Increase fuel consumption. Multiplier : ” 高度一致；但 entry 的 C++ 类型、+0x28 的符号名无法从可执行文件还原（无调试符号），也没有运行时值。**它不能回答“是否同时减速”**——反汇编里没有碰速度/加速度的调用，但也没有完整语义。

## 9. 怎么用 / 怎么改

### 9.1 选模板

| 场景 | 模板 CE | 模板效果 | 值 |
|---|---|---|---|
| 履带（T-34、绝大多数坦克/自行炮） | `#34437` CriticalEffectModule_Chenilles | **#47359** | {1:5} / 30 s / ×2.0 / Rough ground |
| 全地形轮 / 中型轮式 | `#34411` CriticalEffectModule_ToutTerrain | **#47322** | {1:4} / 60 s / ×2.0 |
| 轮式（轻/重轮式） | `#35338` CriticalEffectModule_Roues | **#48047** | {1:2} / 60 s / ×2.0 |

- 三张表只有地形入口不同；**不要把这三条放到 Front/Sides/Rear**（原版没有，是否生效未测）。
- 船 / 直升机 / 飞机 / 步兵 的 CE 没有 `EffectsFromTerrain`，想给它们加本类只能自行建表（是否按地形路径生效未知，CE 档案未解）。

### 9.2 NDF 级：只改 T-34 一台（推荐流程）

1. `clone #34437` → **CE′**（保留 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName`、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0`）。
2. `clone #47359` → **IFC′**，改 `Roll` / `TimeOut` / `Multiplier`；把 CE′ 的 `EffectsFromTerrain[0]` 旧引用换成 IFC′。
3. `clone TModuleSelector #20888` → S′，`S′.Default = CE′`，把 `Unit_T34_85M.Modules['CriticModule']` 的 selector 换成 S′。
4. 第二条入边同步：`clone TMouvementHandlerLandVehicleDescriptor #36088` → MH′，`MH′.CriticalEffectModule = CE′`；`clone #22640` → S2′，`S2′.Default = MH′`；把 unit 的 `Modules['MouvementHandler']` 指向 S2′。
5. 不要改：`#34437`（774 单位）、`#20888`（774）、`#36088` / `#22640`（各 83）、`#34410`（共享筛选器）。改完跑 `unit_editor.py check` / 引擎校验。

### 9.3 当前 `project.json` / `/unit` 页（data/editor/project.json，meta.schema=wargame-rd-131544）

project 只有 T-34 这一条：`tcriticaleffect_increasefuelconsumption_47359`（Roll `{$map:[[1,5]]}`、Token `{$hash:59119659438275}`、TimeOut 30.0、Multiplier 2.0）；CE `tcriticaleffectmoduledescriptor_34437` 的 `EffectsFromTerrain[0]` 是它的 `$ref`；`tmouvementhandlerlandvehicledescriptor_36088.CriticalEffectModule` 指向同一 CE。**没有 #47322 / #48047，也没有 #34411 / #35338 的 CE**；project 是 1 单位 / 206 模块的草稿，不是 NDF 写回。

```powershell
# 复制要改的效果，改数值；再把 CE 的 EffectsFromTerrain 指向它（界面：接引用/移除引用）
python core\unit_editor.py clone-module tcriticaleffect_increasefuelconsumption_47359 --id g_ifc
python core\unit_editor.py set g_ifc Multiplier 20.0
python core\unit_editor.py set g_ifc TimeOut 60.0
# Roll 的 $map 用 json: 传；PowerShell 下注意引号
python core\unit_editor.py set g_ifc Roll 'json:{"$map":[[1,10]]}'

python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# 在 /unit 模块页把 g_ce.EffectsFromTerrain[0] 从 #47359 换成 @g_ifc；或：
# python core\unit_editor.py set g_ce EffectsFromTerrain 'json:[{"$ref":"g_ifc"}]'
python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule '@g_ce'
python core\unit_editor.py link Unit_T34_85M CriticalEffectController g_ce
python core\unit_editor.py link Unit_T34_85M MouvementHandlerController g_mh
python core\unit_editor.py check
```

> `link` 的 controller 参数用 `CriticalEffectController` / `MouvementHandlerController`（不是 NDF 的槽键 `CriticModule` / `MouvementHandler`）；当前基线 `check` = **0 errors / 2 warnings**（GhostManagerController、CadavreController 缺 Default 的既有 Unset 警告）。project 只写草稿，未回写 NDF。

### 9.4 常见需求速查

| 想要 | 改什么 | 注意 |
|---|---|---|
| 油耗惩罚更狠 | `IFC.Multiplier` 2.0 → 5.0 / 20.0 | 20.0 时 T-34 的 27.5 L/s：30 s 的 2.0 档本应 82.5 L，20× 下约 20 s 见底 |
| 更久 | `IFC.TimeOut` 30/60 更大 | 线性；30→60 双倍罚时（以移动耗油为基） |
| 更容易中 | `IFC.Roll` 的 hi 增大 | T-34 `{1:5}`→`{1:7}` 不重叠；→`{1:10}` 会覆盖 `[1]`/`[2]` ReduceSpeed（先清空或接受重叠） |
| 完全去掉 | 从 CE′.EffectsFromTerrain 删本项 | 先 clone CE；原版 3 条删 1 条 |
| 只做油耗实验 | CE′.EffectsFromTerrain **只留** IFC′、Roll `{1:10}` | 最干净的 IFC-T1 设置 |
| 改战场触发频率 | `TGameplayTerrain.CriticalEffectProbability`（5 个地形）或 CE.`TerrainCriticalEffectTimer`（5.0） | **不是本对象字段**；会同时改同表所有地形效果（ReduceSpeed）；地形概率是 0.01–0.02，影响全部用这 5 个地形的单位 |
| 换提示 | `IFC.Token` 换 LocalisationHash | 只改 UI 文案（推测）；`Rough ground` 这个文案本身在社区里被当成减速 |
| 改基础油耗量 | `TFuelModuleDescriptor.FuelCapacity/FuelMoveDuration`（另一类） | 会同时改漏油/补给/出生比例；不改本类。T-34 #41574 550/400 |

## 10. 坑（必须记住）

1. **改 #47359 会波及 774 单位**（#34437）；不是只改 T-34。先 clone CE + 效果 + selector #20888 + MH #36088/#22640；`CriticModule` 与 `MouvementHandler` 两条入边一起接。
2. 3 个效果对象各自只有 1 条入边、**不是同一个对象跨 CE 共享**；但各自通过 CE 被 436/774/49 单位共享。不要因为参数接近就以为共享。
3. 原版只在 **`EffectsFromTerrain`**；移到 Front/Sides/Rear 是否生效未测。别在 T-34 的正面/侧面/后方找它（那三张表没有）。
4. `Multiplier` 是乘数：**2.0 = ×2（+100%）**，不是 +2%、不是 +200%、不是“增加 2 倍”（×3）。全库没有 1.0 或其它值。
5. 社区/官方都把 `Rough ground` 描述为**减速**，无一处说油耗；不要用 Token 反推效果。本档案按类名 + 引擎描述串 + 反汇编读作“油耗 ×2”，但**是否同时减速 / 是否只是社区混淆，未测**（IFC-T10）。
6. 地形触发概率**不在本对象**：`TGameplayTerrain.CriticalEffectProbability`（只有 5/31 个地形，0.02×3、0.01×2）+ CE.`TerrainCriticalEffectTimer`（5.0）。改它们会影响同表 ReduceSpeed 的触发，不只是 IFC。
7. `TimeOut` ≠ `TerrainCriticalEffectTimer`：前者是效果持续（30/60 s），后者是 CE 级 5.0 s 计时器（像检查间隔/冷却，未定）。
8. T-34 的 `Roll {1:5}`（1–5 低段；若均匀 d10 条件 50%），6–7 空，8–9/10 是 ReduceSpeed。不要补满、不要扩到 8–10 造成重叠；重叠时“全部生效 vs 择一”未测。
9. 空洞是原版常态：ToutTerrain 5、8；Chenilles 6–7；Roues 3、6–7。空洞是否=无事发生未测；要隔离 IFC 就清掉其它地形条目。
10. **44 个受影响 CE 的单位没有 Fuel 模块**（40 辆货运/补给卡车 + 4 个 Barge/ProtoBatal）。没有油可耗，效果很可能是空操作（未测）。
11. T-34 的 #47359 只在 `EffectsFromTerrain[0]`，受击不能触发。
12. `Token` 3/3 同一哈希，全库只用于这 3 处；换/删 Token 不改变数值（删的后果未测）。
13. `data/editor/project.json` 只有 #47359 / #34437；没有 #47322 / #48047 / #34411 / #35338。project 是编辑草稿，不是 NDF。
14. `unit_editor.py check` 当前 0 errors / 2 warnings 是原项目 GhostManager/Cadavre 的 Unset 警告，不是本类造成。
15. 本效果不是漏油：`TCriticalEffect_LoseFuel` 是另一个类（LossRatio + TimeOut；T-34 侧 #47350、后 #47355/#47357）；本类无 LossRatio，是油耗倍率。
16. 3 个对象都无 `ClassNameForDebug` / `_ShortDatabaseName`，只有 4 个声明属性；克隆后不要加未声明属性。`tcriticaleffect_increasefuelconsumption_<id>` 只是 project 的模块 id 命名。
17. Float32：2.0 / 30.0 / 60.0 都精确，别用 raw bits 当显示值；`schema_reference` 样本里显示的 `Roll: "None"` 是展示占位，实际全有值。
18. 反汇编/VirtualTable 地址只对 Build 131544 有效、未实机；不要把 +0x28 的 slot 名当官方字段。

## 11. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **IFC-T1** multiplier-basic-t34 | Multiplier 是否直接乘油耗、2.0 是否 2 倍、20.0 是否巨量（旧 D24） | 复制 T-34；clone CE #34437→CE′、#47359→IFC′；CE′.EffectsFromTerrain 只留 IFC′、Roll {1:10}、2.0→**20.0**（A）/2.0（B）/1.0（C），两入边接 CE′；ForetDense 行驶到出 `Rough ground`，每 0.2 s 记油量 30 s 以上 | A ≈27.5 L/s（≈20 s 见底）、B 2.75 L/s 总 82.5 L、C 1.375 L/s（等于无效果）；若 B 总耗≈123.75 L 则 1+Multiplier；若 A 无效则不是油耗倍率 |
| **IFC-T2** three-instances-60s | 另两条 #47322 / #48047 是否也是 ×2、60 s | `Unit_AMX_10_RC #18669`（#34411）与 `Unit_BOV_1_POLO #18773`（#35338）各 clone CE，只留各自 IFC、Roll {1:10}，参数原样 60 s；T-34 30 s 对照 | AMX 1.04 L/s×60 s=62.4 L、BOV .7333 L/s×60 s=44 L；时长 60 s；记录任何不同 |
| **IFC-T3** roll-interval | Roll 是否 Bounds 1–10 均匀 d10 区间；空洞是否无效果；重叠呢 | T-34 clone；CE′.EffectsFromTerrain 只留 IFC′，三臂 Roll {1:10}/{5:5}/{6:7}；原表臂（{1:5} + 8–9、10–10）对照；Foret 行驶记 `Rough ground`/`Track in the mud`/`Detracked` 频次 | 清空后 {1:10}≈100% 地形暴击、{5:5}≈10%、{6:7}≈20%；原表 50/20/10/20（{6:7} 无事）。若不是 → Roll 不是简单均匀区间 |
| **IFC-T4** timeout-boundary | TimeOut 30/60 是否按秒持续；0 / −1 / 缺省如何 | T-34 clone + IFC′ 只留、Roll {1:10}；TimeOut 30、60、0、删、−1、3600；触发后每 0.2 s 记油量到恢复/120 s | 30/60 到点恢复 1.0；0/缺省/负值 记实际（立即结束/永久/异常）；3600 持续 |
| **IFC-T5** leave-forest | 离开有效地形是否提前结束 | T-34 clone + IFC′ 只留、Roll {1:10}、30 s；在 ForetDense 触发后立即驶出到无 CriticalEffectProbability 的开阔地/公路，继续移动；对照留在林内 | 离开即恢复 1× → 与地形存在性绑定；仍 ×2 到 30 s → 纯计时；官方 “until timer or patch ends” 不一定是本类 |
| **IFC-T6** stationary | 原地不动是否还额外耗油 | 触发 `Rough ground` 后立刻停车 30 s，前后油量；触发前停车对照 | 基础耗油只在移动时（社区）→ 停车油条基本不动；若仍 2.75 L/s → 本类自己也像漏油一样烧油 |
| **IFC-T7** repeat-refresh-stack | 重复触发是刷新/叠加/保持 | #47359 clone，CE′.EffectsFromTerrain 只留 IFC′、Roll {1:10}、TimeOut 120；连续行驶到第 2 次 `Rough ground` 尽量在第一次未结束时 | 2.0→4.0（叠）/仍 2.0（刷新或保持）；观察计时是否重置、先到期 reset 是否提前打回 1.0（RE 的推断） |
| **IFC-T8** fuel-duration-scaling | IFC 的绝对值是否随 Fuel 容量/时长缩放 | 复制 T-34，只把 Fuel #41574 的 FuelMoveDuration 400→200（走 Fuel 克隆链，别改共享）；CE′+IFC′ 同 IFC-T1 B 臂 | 基线 1.375→2.75 L/s；IFC 时 2.75→5.5 L/s；30 s 共 165 L（30% 容量）。若绝对增量不变 → 不是简单乘 base |
| **IFC-T9** nofuel-units | 无 Fuel 的 44 个单位触发本类会怎样 | `Unit_MTLBVM #19506`（#34437，无 Fuel；或 `Unit_AMX_PRVR_NL #18685`、无 Fuel 的 ToutTerrain/Roues 卡车）；clone CE/IFC′，Roll {1:10}、Multiplier 20.0、TimeOut 30；ForetDense 行驶触发后看提示/报错/任何变化 | 无 Fuel = 无油可耗 → 空操作（提示可能仍显示）；若异常/报错/出现其它变化则记录 |
| **IFC-T10** speed-conflict | 社区“Rough ground 减速” vs 类名“提高油耗”：本类是否也减速 | T-34 clone + IFC′ 只留、Roll {1:10}、2.0/30；ForetDense（地形 track×0.6）触发前后同格测速；再用 ForetLegere（SpeedModifier 全 1.0、0.02 概率）重复；对照 TimeOut 0 | 未触发≈30 km/h（Dense）；若本类仅油耗，触发后同地形速度不变；若再降或 ForetLegere 也降 → 类里有隐藏减速 |
| **IFC-T11** terrain-prob-timer | CriticalEffectProbability / TerrainCriticalEffectTimer 怎么影响触发 | T-34 clone + IFC′ 只留、Roll {1:10}；CE′.TerrainCriticalEffectTimer 5.0→0.1 / 50.0 / 原值，同路线 120 s 数 `Rough ground` 次数；ForetDense(0.02) vs ChampFriche(0.01) 对照；可 clone #115233 把概率 0.02→0.5/0（另开地图） | Timer 像检查间隔 → 0.1 更频繁、50 更少；地形概率应 2:1；概率 0 应无地形暴击。承 CE 的 CM-T6/CM-T9 |

- 所有测试：**not_run**（子 Agent 不启动游戏）；由 lead 的统一测试通道执行，结果回写本档案的 `tests[].result`。
- 测试前先看 §9.2 的克隆/两入边流程；不要直接在共享 #47359 / #34437 上改。
- 对照臂不要忘：原版 2.0/30、1.0、无效果（清空地形表或 TimeOut 0）。

## 12. 未决问题（open_questions 摘要）

1. **语义冲突（首要）**：社区一致把 `Rough ground` 说成减速（Fandom、zoc #233 引文、r/wargamebootcamp、200-Page Guide），官方 Damage 页也只有 Muddy/Arduous ground 的减速措辞；类名 + 引擎串却说油耗。是 (a) 纯油耗、社区把地形自带减速或同表 ReduceSpeed 混淆，(b) 还隐含减速，还是 (c) Token 在 UI 与减速状态共用？→ IFC-T10。
2. **运行时公式**：`Multiplier=2.0` 是否 `基础耗油×2.0`，还是 `×(1+2.0)` / 加法 / 百分数？是否只放大基础移动耗油，还是也放大 LoseFuel 漏油、活动倍率、补给消耗？→ IFC-T1/T8（LF-T12）。
3. **地形概率/节奏**：`CriticalEffectProbability`（0.01–0.02，5/31）是每 tick、每 `TerrainCriticalEffectTimer`(5 s)、还是别的？只在移动时掷？速度加权？它管整张地形表（所有效果）还是逐条？→ IFC-T11 / CE CM-T6、CM-T9。
4. **Roll 语义**：是否 `Bounds {1:10}` 均匀 d10 区间；空洞（T-34 6–7 等）是否无事发生；人为让区间与 ReduceSpeed 重叠时是全部生效、随机一条、还是按表序取第一个？→ IFC-T3。
5. **TimeOut 计时**：30/60 s 从选中时起算？是否只在移动/在触发地形时计时？暂停是否停表？离开触发地形是否立即结束（官方对 Muddy/Arduous ground 有 “until timer or patch ends”）？到期同 tick 恢复？→ IFC-T4/T5。
6. **TimeOut=0 / 负 / 缺省**：全库 3/3 都填，无样本；是立即结束（无效果）、永久，还是别的默认？→ IFC-T4。
7. **重复触发**：同一效果未结束时再中，是刷新 TimeOut、乘算叠层（2→4）、保持一份，还是其他？RE 看起来是“当前倍率×Multiplier / 复位 1.0”：若如此重复 apply 可叠 4.0，先到期的 reset 会把倍率打回 1.0；→ IFC-T7。
8. **静止是否扣油**：社区说基础耗油只在移动时；若 IFC 只放大基础耗油则停车无感；也可能它像漏油一样烧油。→ IFC-T6。
9. **无 Fuel 的 44 个受影响单位**（40 辆卡车 + 4 个 Barge/ProtoBatal）触发后：无提示、有提示无效果、报错、另有默认？→ IFC-T9。
10. **是否同时影响速度/加速度/转向**（社区减速说法能否由 NDF 解释）；还是社区把同表 `#47360/#47361` ReduceSpeed 与地形自带 `SpeedModifier` 误记为 `Rough ground`。→ IFC-T10。
11. **5 个地形是否都会触发本表**（含 SpeedModifier 全 1.0 的 ForetLegere）；`EffectsFromTerrain` 与具体地形/地图条件如何关联（NDF 内无 terrain→CE 引用）；为什么地形对象在 NDF 内没有被任何 ObjectReference 引用（应由地图/关卡数据按 Name 等选中）。→ IFC-T11 + 地图数据实验。
12. **三张表为何各不相同**（{1:4}/60s、{1:5}/30s、{1:2}/60s）：是车型平衡（履带更常见但更短、轮式更少见但更长）还是遗留？无文档。
13. **RE 的 entry+0x28 字段没有符号名**，不能 100% 证明它叫“油耗倍率”；全库也没有 1.0 / 缺省 Multiplier 样本（缺省=0/1.0/报错未测）。→ IFC-T1 实测为准。
14. **Token 缺省**会怎样（纯 UI 还是加载校验）？原版 3/3 都有 Token。
15. **暂停/游戏速度** 是否影响 TimeOut 计时（联机/慢放）？未测。

## 13. 证据 & 来源

### 13.1 回库重算（本轮，只读）

- 对象/属性：`data/ndf/everything.ndfbin`（Build 131544）Class id **135**，3 对象；声明属性 prop id **754–757**，顺序 **Roll、Token、TimeOut、Multiplier**；3/3 对象只有这 4 个属性、全填、无 `ClassNameForDebug`。与 `data/reports/schema_reference.json` 的 3 objects / 4 props / fill 1.0 一致（schema 展示按字母序）。
- 3 个对象值：见 §3 全表（#47322 `{1:4}`/60/2.0；#47359 `{1:5}`/30/2.0；#48047 `{1:2}`/60/2.0）；Token 全哈希 **59119659438275** → `Rough ground`（us 字典 11,992 条、325 个 `.dic`；该哈希全库只这 3 处用）。
- 引用：命中 3 个目标 id 的入边恰 **3**（全部 `EffectsFromTerrain[0]`，`#34411→#47322`、`#34437→#47359`、`#35338→#48047`）；出边 **0**；无未用、无跨 CE 共享、无其它类/属性入边。
- 共享/覆盖：`#34411` 436（MT3 293 + MT7 143）、`#34437` 774（MT5 516 + MT8 258）、`#35338` 49（MT2 49）→ **1,259/2,204（57.1%）**；1,215 有 Fuel、**44 无 Fuel**（ToutTerrain 20 = MT3 15 + MT7 5；Chenilles 4 = MT8；Roues 20 = MT2）。两条入边（CriticModule、MouvementHandler）全库 0 mismatch。
- CE/selector/handler：`#20860→#34411` 436、`#20888→#34437` 774、`#21839→#35338` 49（均 `CriticalEffectController`、`Selection=[#34410]`）；`CriticalEffectModule` handler 入边 73/98/8；`#36088/#22640` 各 83 单位。
- T-34 链：`#19914 → #20888 → #34437 → EffectsFromTerrain[0] #47359`（同 `#22640 → #36088 → #34437`）；T-34 `UnitMovingType=5`、`VitesseCombat=2600`；Fuel `#41574` **550 L/400 s**（5 单位共享）。按 Toolkit 公式得 1.375 L/s、×2 2.75 L/s、30 s 82.5 L（15% 容量；额外 41.25 L）。
- 地形：`TGameplayTerrain` 31 个，只有 5 个有 `CriticalEffectProbability`：#115225 0.02、#115226 0.01、#115230 0.01、#115233 0.02、#115234 0.02；其余 26 个连字段都没有；无地形 ObjectReference 指向 CE/效果（也无对象引用这 5 个地形）；没有 `Mud` 地形；ForetLegere SpeedModifier 全 1.0 也有 0.02。
- `data/editor/project.json`：只有 `tcriticaleffect_increasefuelconsumption_47359` + CE `tcriticaleffectmoduledescriptor_34437` + MH `tmouvementhandlerlandvehicledescriptor_36088`；`python core/unit_editor.py check` = 0 errors / 2 warnings（既有 GhostManager/Cadavre Unset）。

### 13.2 引擎串 & 静态反汇编（只读、未运行）

- `WarGame3.exe`（Build 131544）文件偏移 22,809,136 起：`TCriticalEffect_IncreaseFuelConsumption\0Increase fuel consumption. Multiplier : \0`；描述串 VA `0x19C1658`；RTTI 名 `re_rtti.txt:8467`。
- RTTI TD `0x01EE6448` → COL `0x1BC0D80` → vtable `0x019C1218`（17 槽）；槽 10/11/12/13/16 = `0xC51390` / `0xC5F210` / `0xC59E20` / `0xC582D0` / `0xC5CCB0`。
- 槽 16 用 `[this+0x2c]` 拼 `Increase fuel consumption. Multiplier : `（→ Multiplier 偏移 0x2c）；槽 13 比较 `[this+0x2c]`。
- 槽 11：`[entry+0x28] *= [this+0x2c]` → `call 0xC79090`；槽 12：`call 0xC79090(entry, 1.0f)`；全 `.text` 对 `0xC79090` 的调用只有这两处（`0xC59EE8`、`0xC5F2EA`），即 +0x28 是**本类专属、基准 1.0 的乘子槽**（对照：LoseFuel 的 setter 是 `0xC790C0/0xC790F0`，写 entry+0x1c/+0x24；ReduceSpeed/ReduceRotation 写 handler+0x138/+0x14c 容器）。
- 边界：entry 的类型/字段名无符号；没有运行时验证；别把 `+0x28` 当官方 NDF 字段。

### 13.3 来源清单

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准 / tests 写规格 / 子 Agent 不启动游戏）
- `docs/modules/02-defense.md` §TCriticalEffect_IncreaseFuelConsumption（L192–198）、§TCriticalEffectModuleDescriptor（L104–110）、§口径与不确定项（L269–271）
- `docs/modules/00-overview.md` §3（共享极重、先克隆）、§4–5（D24 与不确定项）
- `docs/modules/deep/TCriticalEffectModuleDescriptor.md` / `.json`（CE 9 属性、EffectsFromTerrain、Roll/Bounds 强推测、5/31 地形概率、TerrainCriticalEffectTimer、引用/共享）
- `docs/modules/deep/TCriticalEffect_ReduceSpeed.md` / `.json`（同三张地形表的 ReduceSpeed 邻项、Roll/TimeOut 口径、CE 覆盖）
- `docs/modules/deep/TFuelModuleDescriptor.md` / `.json`（baseFuelUsePerUpdate 公式、0.2 s tick、T-34 #41574 550/400、无 Fuel 的 474 单位）
- `docs/modules/deep/TMouvementHandlerLandVehicleDescriptor.md` / `.json`（CriticalEffectModule 入边、#36088/#22640 83 单位、handler 计数）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.2（T-34 Modules #3 CriticModule→CriticalEffectController）、§3.3（2,204 全勤）、§3.6（T-34 CE 关键字段）
- `docs/NDF_DATA_GRAMMAR.md` §4.2（Modules 是 MapList；CriticModule→TCriticalEffectModuleDescriptor）
- `docs/UNIT_SCHEMA.md` L454（`TCriticalEffect_IncreaseFuelConsumption | 3 | 4 | Multiplier, Roll, TimeOut, Token`）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` §Fuel（L31–44；只写 LossRatio/TimeOut 与 baseFuel 公式，未提到本类）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`（CriticModule → TCriticalEffectModuleDescriptor，2,204）
- `archive/shelved/reverse_engineering/re_rtti.txt:8467`（`01EE6450 .?AVTCriticalEffect_IncreaseFuelConsumption@IA@Eugen@@`）
- [Eugen 官方 Damage 页](https://www.wargame-rd.com/en/rd-gameplay-damage.html)（terrain critical 清单无 fuel consumption；有 Fuel leak / Muddy / Arduous ground）
- [Wargame Fandom Damage 页](https://wargame.fandom.com/wiki/Damage)（List of Critical Hits：Rough Ground → moves slower；直连 fetch 超时，仅用搜索摘要）
- [ozkriff/zoc issue #233 comment](https://github.com/ozkriff/zoc/issues/233#issuecomment-244720655)（引 Wargame RD critical hits 清单：Rough Ground → moves slower；GitHub API 已取全文）
- [r/wargamebootcamp Boot Camp 2.1](https://www.reddit.com/r/wargamebootcamp/comments/4xiyik/boot_camp_guide_21_basic_combat_mechanics/)（Rough Ground generally occurs in forests / moves much slower；搜索摘要，redlib 镜像直连超时）
- [Steam 200-Page Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292)（rough terrain → Rough Ground debuffs；搜索摘要）
- [Steam 讨论 Fuel Consumption](https://steamcommunity.com/app/251060/discussions/0/364043054112521282/)（fuel used per second of movement；搜索摘要，直连超时）
- 本机只读证据：`data/ndf/everything.ndfbin`（Build 131544）+ `WarGame3.exe` 字符串/反汇编（Build 131544；vtable `0x019C1218` 等）
- 查过但没找到：`IncreaseFuelConsumption` / `Increase fuel consumption` / `Rough ground` 的社区整页说明；WGRD Toolkit 与 rd_mod docs 无本类；官方 Damage 页无“提高油耗”条目。

### 13.4 数据口径备注

- 覆盖数一律以 2,204 个 `TUniteAuSolDescriptor` 的实际引用重算为准（1,259 个受影响 CE 单位、1,215 个有 Fuel）；没有拿旧 schema/统计文件里的其它计数当覆盖数。
- `docs/modules/02-defense.md` 说“航空/海 CE 无地形列表，装上去也不会按地形路径生效（推测）”，本轮回库确认它们确实没有 `EffectsFromTerrain`；是否硬性不生效未测。
