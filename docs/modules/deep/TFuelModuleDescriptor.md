# TFuelModuleDescriptor 深度档案（燃料表 · 油箱容量 / 满油秒数）

> 状态：**needs_test**（281 实例 / 3 声明属性 / selector 链 / 1,730 单位覆盖 / 分布 / 共享 / T-34 全值 = 回库重算，确定；运行公式来自 Toolkit + rd_mod + 社区交叉，全部 `tests` = **not_run**）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；2,204 个 `TUniteAuSolDescriptor`），本轮回库重算。  
> 标本：`Unit_T34_85M #19914` → `TFuelModuleDescriptor #41574`。机器可读版：[TFuelModuleDescriptor.json](../../../data/modules/deep/TFuelModuleDescriptor.json) · 作者 deep-fuel · 2026-12-21

## 1. 一句话 & 它怎么挂到单位

**一句话**：`TUniteAuSolDescriptor.Modules['Fuel']` 槽的燃油描述符——**`FuelMoveDuration` = 满油全速可跑的秒数（决定续航）**，**`FuelCapacity` = 油箱容量/升（按比例放大耗油率、补给与漏油量；单独改不改变满油全速时长）**。281 个对象经 281 个 `FuelController` selector 覆盖 **1,730 个单位**（占 2,204 个 AuSol 的 78.5%）。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor, UnitMovingType=5, VitesseCombat=2600)
├─ Modules["Fuel"] → TModuleSelector #28607
│     ControllerName = "FuelController"
│     Selection      = [ TModuleSelectorFilter #34410 ]
│                       → Condition #47305 OR( #47302 ParamId11=1, #47303 ParamId11=2 )
│     Default        → TFuelModuleDescriptor #41574   (5 units 共用)
│           ControllerName    = "FuelController"
│           FuelCapacity      = 550.0
│           FuelMoveDuration  = 400.0
├─ Modules["MouvementHandler"] → selector #22640 → #36088
│     Maxspeed 2600 → 50 km/h ; SpeedBonusOnRoad 1.2 → 公路 110 km/h ; MT5
└─ Modules["CriticModule"] → selector #20888 → TCriticalEffectModuleDescriptor #34437
      Sides #47350 LoseFuel 0.25/60s ; Rear #47355 LoseFuel 0.5/60s ;
      Rear #47357 LoseFuel 1.0/无 TimeOut ; Terrain #47359 IncreaseFuelConsumption ×2.0/30s
```

- **引用拓扑**：281 个 fuel 对象，每个被恰好 **1** 个 `TModuleSelector.Default` 引用；281 个 selector 与 281 个 fuel 对象**一一对应**。全库 ObjectReference 扫描：指向 281 个 fuel 对象的入边**只有这 281 条 Default**（无其它字段/类直引，无 unit 直挂）。这些 selector 再经 `unit.Modules['Fuel']` 落到 **1,730 个不同单位**（1,730 条、无重复 Fuel 键）。
- **全部 selector**：`ControllerName` 281/281 = `"FuelController"`；`Selection` 长度全 1、全为 `[#34410]`；只写 `ControllerName/Selection/Default` 三个属性（无 `_ShortDatabaseName`/`InitStage`）。`#34410` 是共享 filter（全库 10,918 个 selector 里 **3,741** 个用它），不是 Fuel 专用。
- **281 个对象都只写 3 个属性**：`ControllerName`、`FuelCapacity`、`FuelMoveDuration`（281/281 写满；类声明也只有这 3 个）。
- **全部在用**：281 个 fuel ↔ 281 个 selector 都接在单位上，没有无主对象/未用模板。

## 2. 覆盖与共享（回库重算）

### 2.1 覆盖：1,730 / 2,204 个 `TUniteAuSolDescriptor`

| UnitMovingType | 含义 | handler 类 | 有 Fuel 的单位 | FuelCapacity 中位 | FuelMoveDuration 中位 | 推算里程中位 |
|---:|---|---|---:|---:|---:|---:|
| 2 | 轮式重 | LandVehicle | 29 | 220 | 650 s | 11.11 km |
| 3 | 轮式轻 | LandVehicle | 278 | 120 | 750 s | 14.58 km |
| 5 | 履带 | LandVehicle | 516 | 1000 | 500 s | 8.33 km |
| 6 | 空中 | Helicopter 236 + Airplane 279 | 515 | 2000 | 195 s | 34.38 km |
| 7 | 两栖轮 | LandVehicle | 138 | 300 | 700 s | 18.06 km |
| 8 | 两栖履 | LandVehicle | 254 | 400 | 500 s | 8.67 km |
| **合计** | | Land 1,215 / Heli 236 / Air 279 | **1,730** | 550（全库） | 500（全库） | 11.67 km（全库） |

- 有 Fuel 的 1,730 个**全部**是 `TUniteAuSolDescriptor`；`unit.UnitMovingType == handler.UnitMovingType` **1,730/1,730**；全部有 `MouvementHandler`。
- **没有 Fuel 的 474 个 AuSol**：步兵 372（MT1）、舰船 32（MT9）、带 Supply 槽的补给/运输 66（MT2 20、MT3 15、MT6 26、MT7 3、MT8 2）、以及 4 个无 Supply 的 `Unit_Barge_OTAN` / `Unit_Barge_PACT` / `Unit_ProtoBatal_OTAN` / `Unit_ProtoBatal_PACT`（MT7/MT8）。
  - 无 Fuel 的 70 个“非步兵/非舰船”AuSol 中 **66 个有 Supply 槽**（运货卡车、补给卡车、运输/补给直升机）；另 4 个是 barge/prototype。→ 原版“补给/运输单位”基本不挂 Fuel。
  - 69 个 AuSol 有 Supply：66 无 Fuel + **Unit_Trabant01（有 Fuel，#36108: 60/1000，MT3）** + 2 艘船（`Unit_LCU1610`、`Unit_Muna`）。23 个 FOB 建筑也有 Supply。**Trabant01 是唯一同时有 Fuel 与 Supply 的原版单位**。
- 其余无 Fuel 槽的类：`TUniteDescriptor` 2,641（建筑/FOB 等）、`TModularUnitDescriptor` 4、`TUniteDescriptorBarycentre` 1。燃料表不服务这些类。
- 1,730 个单位的 `unit.VitesseCombat == handler.Maxspeed` 只有 **1,231**（Land 1,203/1,215，12 例外 = 3 个 OF-40 + 9 个 Ratel；Heli 28/236；Airplane 0/279）→ **算续航必须用 handler.Maxspeed，不能用 VitesseCombat**。

### 2.2 共享：只有 87/281 个对象独用，194 个共享覆盖 1,643 单位（95%）

- units-per-fuel 直方图：`1:87, 2:51, 3:24, 4:22, 5:16, 6:10, 7:8, 8:7, 9:4, 10:4, …, 20:4, 23:1, 25:2, 29:2, 31:2, 32:1, 35:1, 36:2, 37:1, 41:1, 49:1, 80:1`。**selector 的 units-per-selector 直方图与 fuel 完全一致**（1:1、同样共享）。
- 281 个 `(FuelCapacity, FuelMoveDuration)` 对**全部不同**（尽管 cap 只有 89 个不同值、dur 只有 65 个不同值）。

| fuel 对象 | 单位数 | FuelCapacity | FuelMoveDuration | 示例 |
|---:|---:|---:|---:|---|
| #34679 | 80 | 360 | 480 | Unit_AMX13_VTT（AMX-13 VTT 族） |
| #45218 | 49 | 2500 | 75 | Unit_A37B_ROK（固定翼） |
| #36168 | 41 | 1600 | 700 | Unit_CMD_T72（T-72 族） |
| #34649 | 37 | 1000 | 500 | Unit_AMX105_Mk61_NL |
| #34746 | 36 | 1000 | 600 | Unit_AMX_30B |
| #45272 | 36 | 2000 | 60 | Unit_A5I_Nanchang_NK |
| #45245 | 35 | 3000 | 90 | Unit_A4M_Skyhawk_II |
| #34693 | 32 | 500 | 600 | Unit_AMX_10_P |
| #34914 | 31 | 80 | 750 | Unit_AR76_CMD_ITA |
| #36938 | 31 | 1280 | 600 | Unit_FlammPz_TO55 |
| #34456 | 29 | 500 | 500 | Unit_2K22_Tunguska |
| #45313 | 29 | 5000 | 150 | Unit_AV8B_Harrier_II |
| #44229 | 25 | 1500 | 550 | Unit_HT40 |
| #45290 | 25 | 5500 | 165 | Unit_A6F_Intruder |
| #34605 | 23 | 450 | 500 | Unit_9K35_Strela10 |

→ 改原件前必须 clone **fuel 对象 + 它的 selector** 两件（见 §5）。

## 3. 字段全解（3 个声明属性，281/281 写满）

| 属性 | 类型 | 含义 / 单位 | 典型 / 范围（n=281） | 改法 / 坑 |
|---|---|---|---|---|
| `ControllerName` | TableString | 模块控制器分派键；selector 同名同值 | **恒 `"FuelController"`**（281/281）；T-34 `#41574` 同值 | 保持原值；不要写成 `FuelModuleController` 或槽键 `Fuel`。本类没有 `_ShortDatabaseName`。 |
| `FuelCapacity` | Float32 | **油箱容量（升，社区口径）**；基础耗油的分子 | 45–6500；中位 **550**，均值 839.73；p25/p75 = 300/1000；89 个不同值；常见 1000×18、300×15、450×14、200×12、500×11、1500×10。最大 #45519 = 6500（EF-111/F-111，22 单位）；最小 #42841 = 45（Volvo L3304）。T-34 = **550** | `550→1100` 会把耗油率也翻倍（0.275→0.55/0.2s tick）→ **满油秒数不变**（≈400 s，按公式）；但补满 18.3→36.7 s、补给 91.7→183.3 L、漏油 137.5→275。**要更耐跑改 `FuelMoveDuration`**。 |
| `FuelMoveDuration` | Float32 | **满油全速持续移动的秒数**（不是公里/距离）；基础耗油的分母 | **60–2000**；中位 **500**，均值 538.17；p25/p75 = 400/650；65 个不同值；常见 500×33、600×21、400×18、450×14、1000×12、750×11、480×11、300×11、350×11、650×11。最小 #45272 = 60（A-5 等 36 单位）；最大 #44090 = 2000（CH-47/CH-53 类 6 单位）。T-34 = **400** | 直接改它：400→200 减半、→800 翻倍。要目标里程：`Duration = km×3600/速度km/h`。**别按卡面“Autonomy 425 km”理解**。共享广，先 clone。 |

**公式（Toolkit `movement-sensors.md` §Fuel）**

```text
baseFuelUsePerUpdate = FuelCapacity / FuelMoveDuration * 0.2        # 对正的容量与时长
# 0.2 s 一 tick（rd_mod：200 ms simulation tick）⇒ 每秒烧 FuelCapacity / FuelMoveDuration
# 满油连续全速移动：FuelMoveDuration 秒耗尽（HUD 每秒掉 1/Duration）
# 名义里程：range_km = (Maxspeed/52) * FuelMoveDuration / 3600
#          公路 = 再乘 (1 + SpeedBonusOnRoad)
```

- 全库推算耗油：每 0.2 s tick **0.012–6.6667**（中位 0.2727）；每秒 **0.06–33.3333**（中位 1.3636）。
- 推算里程：**1.92–177.78 km，中位 11.67 km**；1,215 个带公路加成的陆上单位公路中位 18.33 km、max 66.67 km。
  - 最低：`Unit_Bkan_1A` 1.92 km（MT5，1500 L/230 s，30 km/h）→ Sturmi 2.22 → Lvkv fm/43 2.29 → LVT-4 2.33 → ROKU-ICHI 2.5 → M36 2.78 → BKAN 1C 2.88 → Isherman 3.0 → M24 3.06。
  - 最高：CH-53/RFA CH53、CH-47 等 2000 s 直升机 177.78 km（320 km/h）/166.67 km（300 km/h）；固定翼最高 59.6 km（EF-111，6500 L/195 s，1100 km/h），最低 10.0 km（A-5，2000 L/60 s，600 km/h）。
  - 按类：固定翼 10.0–59.6 km（中位 25.0）；直升机 17.1–177.8 km（中位 41.2）。
- 其他影响耗油（不在本表）：活动倍率、`TCriticalEffect_LoseFuel` 漏油、`TCriticalEffect_IncreaseFuelConsumption`、地形暴击；Toolkit：**Group fuel is pooled and divided across members**（同组油量合并均摊）。

## 4. T-34 `Unit_T34_85M #19914` 全值

| 项 | 值 |
|---|---|
| 单位 | `Unit_T34_85M #19914`，AliasName `KPz T-34/85M`，RDA，UnitMovingType 5，VitesseCombat 2600 |
| Fuel selector | `TModuleSelector #28607` — ControllerName `"FuelController"`、Selection `[#34410]`、Default → #41574 |
| Fuel 对象 | **`TFuelModuleDescriptor #41574`**：ControllerName `"FuelController"`、**FuelCapacity 550.0**、**FuelMoveDuration 400.0** |
| 共享 | **5 个单位**：#19913 `Unit_T34B`、#19914 `Unit_T34_85M`、#19915 `Unit_T34_85M1`、#19992 `Unit_T_34_NK`、#19993 `Unit_T_34_URSS` |
| MouvementHandler | selector #22640 → `#36088`：Maxspeed 2600 → **50 km/h**；SpeedBonusOnRoad 1.2 → **110 km/h**；MT5（83 单位共用） |
| 耗油 | 0.275 / 0.2 s tick = **1.375/s**；**400 s** 耗尽；HUD 0.25%/s |
| 推算里程 | 越野 50×400/3600 = **5.56 km**；公路 110×400/3600 = **12.22 km** |
| 补满（#21 补给） | 30 燃料/s、5 补给 L/s → **18.33 s**、**91.67 L 补给**（空→满） |
| 暴击效果（#34437） | Sides #47350 LoseFuel `{7:8}` LossRatio .25 / TimeOut 60（Fuel leak）；Rear #47355 `{6:7}` .5/60（Major fuel leak）；Rear #47357 `{10:10}` 1.0 / 无 TimeOut（Fuel tank explosion）；Terrain #47359 `{1:5}` IncreaseFuelConsumption ×2.0 / 30 s（Rough ground） |

## 5. 怎么用 / 怎么改

### 5.1 选模板（括号内 = 覆盖单位数）

- **履带 MT5**：`#41574`（550/400，5，T-34）；`#36168`（1600/700，41，T-72 族）、`#34649`（1000/500，37）、`#34746`（1000/600，36）、`#36938`（1280/600，31）、`#34456`（500/500，29）。
- **轮式轻 MT3**：`#34679`（360/480，80，全库共享最多）、`#34693`（500/600，32）、`#34914`（80/750，31）。**轮式重 MT2 / 两栖 MT7/MT8**（共 421 单位）请从同 MT 目标单位克隆，别跨类型。
- **直升机**：`#44090`（2000/2000，6，CH-47/CH-53 类）、`#44229`（1500/550，25，Mi-8/Mi-4 类）。
- **固定翼**：`#45218`（2500/75，49）、`#45313`（5000/150，29）、`#45290`（5500/165，25）、`#45201`（4500/135，20）、`#45519`（6500/195，22）、`#45860`（6000/180，16）、`#45272`（2000/60，36）、`#45245`（3000/90，35）。

### 5.2 改 NDF（只改一个单位）

1. clone `#41574` → `F'`；
2. clone 它的 selector `#28607` → `S'`，`S'.Default → F'`（ControllerName、Selection `[#34410]` 不动）；
3. 把 `unit.Modules['Fuel']` 那条 map 的 value 换成 `S'`（槽键仍 `Fuel`）；
4. 设 `F'` 的 `FuelMoveDuration` / `FuelCapacity`（Float32，写小数）。

**不要只 clone fuel 不换 selector**：unit 还指着原 selector → 原 object，等于没改（5 个单位仍一起变/不变）。281 个 fuel ↔ selector 一一对应，selector 的共享直方图完全一致。

### 5.3 当前 `project.json` / 对象页

project 里**没有 TModuleSelector 对象**；`unit.modules` 的 Fuel 项是：

```json
{"controller":"FuelController","default":{"$ref":"tfuelmoduledescriptor_41574"},
 "selection":[{"$ref":"tmoduleselectorfilter_34410"}]}
```

本体 `project.modules["tfuelmoduledescriptor_41574"]` = `{"class":"TFuelModuleDescriptor","props":{"ControllerName":{"$str":"FuelController"},"FuelCapacity":550.0,"FuelMoveDuration":400.0}}`。

```python
from core.unit_model import Project
m = Project.load("data/editor/project.json")
mid = m.clone_module("tfuelmoduledescriptor_41574")       # JSON 深拷贝（Fuel 仅 3 标量、无子引用）
m.set_prop(mid, "FuelMoveDuration", 200.0)               # 或 FuelCapacity
m.link("Unit_T34_85M", "FuelController", mid)             # 替换同 controller 的 default，保留 selection
m.save("data/editor/project.json")
```

`link()` 替换同 controller 的 default 并保留 `selection`；直接 `set_prop("tfuelmoduledescriptor_41574", ...)` 会改共享原件，别这么做。

### 5.4 改数值

- **要耐跑（秒）**：直接设 `FuelMoveDuration`。400→200 减半，400→800 翻倍。
- **要里程 km**：`Duration = 目标 km × 3600 / 速度 km/h`；速度 = `Maxspeed/52`（越野），公路 ×`(1+SpeedBonusOnRoad)`。T-34 50 km/h→400 s 仅 5.56 km；110 km/h→12.22 km；要公路 10 km 就把 400→327。
- **要“油箱大小感”**：改 `FuelCapacity` → 补满时间 `capacity/30` s、补给 `capacity×5/30` L、漏油/暴击绝对量随比例变；**同倍放大两个字段不会让续航×2**。
- **别用 `unit.VitesseCombat`** 算里程（见 §2.1）。

### 5.5 配对 / 联动

- `TCriticalEffectModuleDescriptor`：漏油、油耗×2 在 `EffectsOn*` 的 `TCriticalEffect_LoseFuel`（17 个）/ `TCriticalEffect_IncreaseFuelConsumption`（3 个）对象里。T-34 四条见 §4。改 Fuel 表不改暴击；改暴击要 clone 对应 effect + CE 表 + 两处 selector（详见该类的深度档案）。
- `TModernWarfareSupplyDescriptor`（2 个）：**#21** = `FuelSupplyBySecond 30.0` / `FuelSupplyCostBySecond 5.0`（18 个 `TModuleModernWarfareSupplyDescriptor` 指它；92 个 Supply 单位 = 69 AuSol + 23 FOB 最终用它）；**#22** = `80.0 / ~1e-5`（`TModernWarfareTeamAirportModuleDescriptor #114247`，机场补给）。Toolkit `units.md`：每 0.2 s `maximum = deliveryRate×0.2×mult`；`delivered = min(maximum, deficit)`；`cost = costRate×0.2×mult×delivered/maximum`。
- `TUnitSpawnInfos.FuelRatio`：12/166 写，0.1 / 0.5 / −1.0（场景出生油量比例）。
- `TModernWarfareUnitDescriptorResource.AutonomyIndexColorEvaluable`：UI 颜色评估器的引用，不是燃料数据。
- 油尽影响：固定翼油尽自动进入 **Evac Bingo**（社区手册）；直升机油尽会落地而不是坠毁。

### 5.6 新增 / 删除

- 新增：clone 一个有 Fuel 单位的 selector+fuel，再 `link`；原版有 Fuel 的 1,730 个 AuSol 全都有 `MouvementHandler`。
- 删除：`unlink FuelController` 或删 `unit.modules` 里的 Fuel 条目。**无 Fuel = 没有燃油系统**（推测无限续航），未实测；给步兵/舰船/补给车加 Fuel 会不会开始耗油也未验证。不要直接改共享原件。

## 6. 坑 & 纠偏（重要）

1. **`FuelMoveDuration` 是秒，不是公里！** 卡面/维基的 `Autonomy` 数字就是它原值却写成 km——M1A2 Duration=425 被玩家称作 “listed ingame autonomy of 425 kilometres”，Bell 205 = 300 km、AH-64A = 500 km（数值均与数据吻合）。按秒算 T-34 只有 5.56 km 越野 / 12.22 km 公路；卡面的 km 数会大两个数量级。固定翼的 Duration = 60–195 s 的“目标上空滞留时间”。
2. **`FuelCapacity` 不是“改大就跑更久”**：公式 `FuelCapacity/FuelMoveDuration×0.2` 里它同在分子，单独改只改油箱尺寸/补满/漏油量。旧 [docs/modules/04-move-sense.md](../04-move-sense.md) 的“只改 FuelCapacity 会按正比改总续航 / 550→1100 续航 ×2”与 Toolkit 公式相矛盾（ResidentMario notebook 也注 `FuelCapacity` 本身 in-game 无影响、`FuelMoveDuration` 才是“满箱可跑的距离”）。**本档案按公式纠偏，并以 T2 实验裁决**。
3. **共享要 clone 两件**：194/281 个 fuel 被多单位共享（覆盖 1,643/1,730 单位）。只 clone fuel 不改 selector 的 Default 无效；只换 selector 不 clone fuel 会继续改原件。顺序：clone fuel → clone selector → selector.Default→clone fuel → unit.Modules['Fuel']→clone selector。`#41574` 的 selector `#28607` 也服务其余 4 个 T-34 变体。
4. **不要直接挂 TFuelModuleDescriptor 到 unit**：原版 1,730/1,730 全经 `TModuleSelector`（`ControllerName='FuelController'`）；槽键 `Fuel`。`Selection=[#34410]` 是共享条件（3,741 个 selector 共用），保留。
5. **不是所有单位都有 Fuel**：1,730/2,204 有；无 Fuel 的 474 = 372 步兵 + 32 舰船 + 66 补给/运输 + 4 barge/prototype；2,641 个 TUniteDescriptor（建筑/FOB 等）没有 Fuel 槽。无 Fuel 即没有油耗（社区指南：步兵/舰船 infinite）。补给单位 66/70 无 Fuel；唯一同时有 Fuel 的补给单位是 `Unit_Trabant01`。新建单位不要拿补给车当燃油模板。
6. **算里程只能用 `handler.Maxspeed`**：`unit.VitesseCombat == handler.Maxspeed` 只有 1,231/1,730（Land 1,203/1,215；Heli 28/236；Airplane 0/279）。公路再乘 `(1+SpeedBonusOnRoad)`。
7. **耗油按“移动的秒数”，不按公里/速度**：森林 20 km/h 与公路 110 km/h 每秒同耗（Steam 玩家实测）；停机与直升机悬停不耗油（原生）；rd_mod 因原生悬停不耗油而自写 0.5× 预算。400 s 是“不停全速”的上限；还会被 activity multipliers / 地形暴击（T-34 Rough ground ×2/30 s）/ 漏油放大。
8. **改本表不改暴击/补给**：漏油、×2 在 `TCriticalEffect_*`（T-34 #34437 的 #47350/#47355/#47357/#47359）；补满在 `TModernWarfareSupplyDescriptor`（#21 30/s 5/s；#22 80/s≈免费）。但改 `FuelCapacity` 会让 LossRatio 型效果的绝对量按容量成比例变。
9. **`TCriticalEffect_LoseFuel` 零 TimeOut 语义有歧义**：Toolkit 原文“零超时把余油设为 capacity×LossRatio”，照字面 #47357（LossRatio 1.0、无 TimeOut、Token “Fuel tank explosion”）会变满油——与名字矛盾（疑为“损失 100%”/余油 capacity×(1−LossRatio)）。不要据字面推断（T6）。
10. **升数只是社区口径**（liters）：部分恰与实车油箱相同（T-72 1600、T-64 2040、M1A2 1900、T-34 550），不保证全库按现实；**274/279 个固定翼 cap/dur 恒为 33.333/s**（5 个例外：Canadair Starfighter 2500/90、G91 R1 2500/120、G91 Y 2000/120、JH7 2500/165、Mirage IIIE2Z 2500/120）——不要拿飞机的升数当设计基准。
11. **别误改 T-34 模板**：`#41574`（5 单位）与 `#36088`（83 单位）都是共享原件；只改一台请走 §5.2/5.3。
12. 281 个 (cap,dur) 对全不同、全为整数；Float32 直接写数值。不要填 0/负（Capacity=0 会让 baseFuelUse=0，Duration=0 会除零——未测）；数据里没有缺省字段可依赖（281/281 写满）。

## 7. 证据 & 来源

### 7.1 回库证据（`everything.ndfbin`，本轮重算）

- 281 个 `TFuelModuleDescriptor`，3 个声明属性且 281/281 写满：`ControllerName` `"FuelController"` ×281、`FuelCapacity`、`FuelMoveDuration`；对象只写这 3 个字段。
- `FuelCapacity` 45–6500（中位 550，均值 839.73，p25/p75 300/1000，89 不同值）；`FuelMoveDuration` 60–2000（中位 500，均值 538.17，p25/p75 400/650，65 不同值）；281 个 (cap,dur) 全不同（r≈−0.236）。Top：cap 1000×18、300×15、450×14、200×12、500×11；dur 500×33、600×21、400×18、450×14、1000×12。max cap #45519 6500（22 单位）；min cap #42841 45（1）；min dur #45272 60（36）；max dur #44090 2000（6）。
- 引用：281 条 `TModuleSelector.Default`（281 个 FuelController selector，Selection 全 `[#34410]`，与 281 fuel 一一对应）；`unit.Modules['Fuel']` 1,730 条 / 1,730 个不同 AuSol；Fuel 键无重复。指向 fuel 的 ObjectReference 只有这 281 条。
- 覆盖：1,730/2,204 = 78.49%；MT2 29 / MT3 278 / MT5 516 / MT6 515（Heli 236 + Air 279）/ MT7 138 / MT8 254；handler Land 1,215 / Heli 236 / Air 279。无 Fuel 的 474 = 步兵 372 + 舰船 32 + 其它 70（66 有 Supply；4 为 Barge/ProtoBatal）。其它无 Fuel 类：TUniteDescriptor 2,641、TModularUnitDescriptor 4、TUniteDescriptorBarycentre 1。unit.MT==handler.MT 1,730/1,730；VC==Maxspeed 1,231/1,730。
- 共享：87 个独用；194 个共享覆盖 1,643/1,730；Top #34679 80 / #45218 49 / #36168 41 / #34649 37 / #34746 36 / #45272 36 / #45245 35 / #34693 32 / #34914 31 / #36938 31。selector 与 fuel 共享完全一致。
- T-34 全值：`Unit_T34_85M #19914` → selector #28607 → fuel #41574（`ControllerName` "FuelController"，550.0 / 400.0），5 单位共享（19913/19914/19915/19992/19993）；handler #36088 Maxspeed 2600（50 km/h）+ SpeedBonusOnRoad 1.2（110 km/h）。0.275/0.2 s tick、1.375/s、400 s、5.56/12.22 km；补给 #21 空→满 18.33 s / 91.67 L。
- 补给：TModernWarfareSupplyDescriptor #21（30 / 5；18 个 Supply module 引用，92 个 Supply 单位 = 69 AuSol + 23 FOB）与 #22（80 / ~1e-5；TeamAirport #114247）。92 个 Supply 单位中 AuSol 69 = 66 无 Fuel + Trabant01 + LCU1610/Muna。
- 固定翼 274/279 cap/dur = 33.333/s；5 个例外见 §6.10。T-34 暴击 4 条：`#47350`/`#47355`/`#47357`/`#47359`。
- 卡面交叉：M1A2 #19391（1900/425）↔ Steam “425 kilometres”；`Unit_Bell_205A`（800/300/220 km/h）↔ namu “800L / 300km / 220km/h”；`Unit_AH64_Apache`（1000/500）↔ fandom “fuel=1000, autonomy=500”；旧 NDF_WEAPONS 的“T-80 500”同样是 Duration=500 原值。→ 卡面数=Duration 原值，单位写成 km。
- rd_mod FPV：正式档 100 km / 200 km/h → `fuel_seconds=1800`、`FuelCapacity=100`；`verify_data.py` 断言 `FuelMoveDuration*speed/3600==100`；测试档 300 km/h → 1200 s，观测 0.0833334/s（=100/1200）、悬停 0.0419254/s≈半速（自建预算；tick 0.2 s、pause 不耗）。
- 无 Fuel 模式：70 个无 Fuel 非步兵/舰船 AuSol 中 66 有 Supply（MT2 20 + MT3 15 + MT6 26 + MT7 3 + MT8 2）；4 个是 Barge_OTAN/PACT、ProtoBatal_OTAN/PACT。69 个 AuSol 有 Supply（66 + Trabant01 + 2 船）；23 个 FOB 也有。

### 7.2 来源（看过/核对过）

- [WGRD Mod Toolkit · movement-sensors.md §Fuel](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md)（L31–44：`baseFuelUsePerUpdate = FuelCapacity / FuelMoveDuration * 0.2`；Activity multipliers and leaks；Group fuel pooled；LossRatio/TimeOut）
- [WGRD Mod Toolkit · units.md §Supply capacity and supply rules](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md)（L114–129 交付/花费公式）；[values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)（km/h=raw/52；road=base×(1+bonus)）
- [rd_mod · fpv.md](../../../archive/research/rd_mod-src/fpv.md) §2.10（L125–131、L187：0.0833334/s 实测、悬停半速、原生悬停不耗油→自建预算；100 km / 200 km/h = 1800 s）；[development/docs/FPV.md](../../../archive/research/rd_mod-src/development/docs/FPV.md) L60；[DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) L96/L308；[README.md](../../../archive/research/rd_mod-src/development/README.md) L121
- [rd_mod · fpv/build_data.py](../../../archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py) L174–177、219–220；[verify_data.py](../../../archive/research/rd_mod-src/development/tools/runtime/fpv/verify_data.py) L63
- 仓库文档：[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.2（L223）与 §3.6（L346）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §4.2；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L311；[NDF_WEAPONS.md](../../NDF_WEAPONS.md) §7.1 L297（FuelMoveDuration=Autonomy 秒，纠正 L226–228 的旧“公里数”说法）；旧浅层 [04-move-sense.md](../04-move-sense.md) §TFuelModuleDescriptor（本档案纠正其 FuelCapacity 续航判断）
- [ResidentMario/wargame-data README](https://github.com/ResidentMario/wargame-data)（FuelCapacity = liters / “how expensive it is to refuel”；Autonomy = seconds of movement）；[notebook 01](https://github.com/ResidentMario/wargame-data/blob/master/notebooks/01%20basic-data-exploration.ipynb)（FuelCapacity 注释 in itself has no impact in-game；FuelMoveDuration 是 movement distance allowed on a full tank）
- [dreamfarer/WARNO-DATA · Data Dictionary](https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)（FuelCapacity liters；FuelMoveDuration seconds）；[In-Depth Guide](https://github.com/dreamfarer/WARNO-DATA/wiki/In-Depth-Guide)（“In previous titles, this was measured in seconds”；WARNO 起改为 km；WARNO 公式仅 WARNO）
- [Steam · Fuel Consumption（WGRD）](https://steamcommunity.com/app/251060/discussions/0/364043054112521282/)（M1A2 “listed ingame autonomy of 425 kilometres”；“Fuel is used per second of movement … forest 20 kph … same as … road 110 kph”）
- [Pijove · Logistics – How logistics work in WG:RD](https://intrepidtoad.com/pijove/articles/Logistics.html)（燃料以 L 计、补给链、多补给叠加）
- [SteamSolo 转载 · WGRD основы механики（俄文）](https://steamsolo.com/guide/wargame-red-dragon-wargame-red-dragon/)（autonomy 坦克 200–900 / 其它地面 150–1200 / 直升机 300–2000；步兵/舰船 infinite；直升机只在移动时耗油；飞机 time over target 60–195 s、油尽 Evac Bingo）
- [namu wiki · Wargame: Red Dragon/South Korea](https://en.namu.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84:%20%EB%A0%88%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4/%EB%82%A8%ED%95%9C)（BELL 205：800L / 300km / 220km/h）；[fandom · AH-64A Apache](https://wargame.fandom.com/wiki/AH-64A_Apache)（fuel 1000 / autonomy 500）；[fandom · K242](https://wargame.fandom.com/wiki/K242)（旧修订 autonomy 400，与现数据 360/480 不符，未采信）
- [百度贴吧 · 红龙 V16.08.23 修改教程](http://c.tieba.baidu.com/p/5304514963)（旧 ModdingSuite 教程：618 FuelCapacity=燃料容量或补给容量；619 FuelMoveDuration=独立作战/T.T.T.）
- [Steam · WARNO Modding：fuel 讨论](https://steamcommunity.com/app/1611600/discussions/1/3278069673183576465/)（“change fuel consumption etc under TFuelModuleDescriptor (capacity & duration)”——同名类沿用的旁证）
- **查过但没找到**：Eugen 官方对 `TFuelModuleDescriptor`/`FuelModuleDescriptor` 的字段说明；网络搜索 `TFuelModuleDescriptor`、`FuelMoveDuration`、`Autonomie`、`WGRD fuel formula` 未见官方公式或官方文档页。公式来自 Toolkit + 社区 + 数据反推。

## 8. 实验规格（全部 `not_run`，子 Agent 不启动游戏；供 lead 统一测试）

| id | 做法 | 预期 / 判据 |
|---|---|---|
| **T1** fuel-duration-half-t34 | clone `#41574`+selector，只把 Duration 400→200；满油连续全速平地行驶（不停、不打、不进地形暴击），录油条到 0 的模拟时间与每 0.2 s 油量 | ~200 s 耗尽（原版 ~400 s）；0.55/0.2 s tick、HUD 0.5%/s。若仍 ~400 s → 公式/tick 假设错 |
| **T2** fuel-capacity-double-t34 | 只把 FuelCapacity 550→1100（Duration 400）；连续行驶计时；再空油在 #21 补给源补满并记补给库存 | 满油仍 ~400 s（不是 800）；0.55/0.2 s；补满 36.7 s、183.3 L（原 18.3 s / 91.67 L）。裁决旧 04 文档“容量×2 续航×2” |
| **T3** fuel-duration-double-t34 | 只把 Duration 400→800 | ~800 s 耗尽；50 km/h 越野 ~11.1 km、公路 24.4 km；线性 |
| **T4** speed-independence | 同一 T-34 不改数据：公路 110 km/h 与越野 50 km/h 各跑到空油；再加森林/慢速段 | 两者时长都 ~400 s（按移动秒数扣油），公路跑得更远（~12.2 vs ~5.6 km） |
| **T5** idle-and-hover | T-34 静止 60 s；AH-64A（1000/500）空中悬停 60 s；再开动 | 油条不动（原生仅移动耗油）；若静止也掉油则需改结论 |
| **T6** losefuel-and-multiplier | 让 T-34 侧面触发 `#47350`（0.25/60），记录 60 s 油量；再触发 `#47357`（1.0/无 TimeOut）；在 Rough ground `#47359` 下移动 | `#47350` 漏油 2.29/s、60 s 共 137.5（25%）；`#47355` 4.58/s；`#47357` 是立刻空油还是满油（Toolkit 字面矛盾）；`#47359` ×2 30 s |
| **T7** missing-fuel-module | 复制 T-34 后 unlink FuelController：看是否仍有油条/是否永不耗尽；低优先级：clone T-34 的 selector+fuel link 给无 Fuel 卡车 | 无 Fuel = 不耗油/无限；若不动或油 0 → 缺省不是无限；加给卡车是否开始耗油未知 |
| **T8** refuel-rate-and-cost | 空油 T-34 靠单个标准补给源（30/s、5/s）；两台补给源；再用 capacity 1100 版本 | 18.33 s 回满、补给掉 91.67；两台若叠加应 ~9.2 s；capacity 1100 → 36.7 s / 183.3 L |
| **T9** aircraft-loiter | A-10（4500/135、500 km/h）满油进场执行任务；再把 Duration 135→270 | “目标上空”约 135 s 后油尽 Evac Bingo；270 约翻倍（验证固定翼 Duration = time over target） |

## 9. 未决问题

1. **公式基线与 tick**：Duration 按 0.2 s tick 折成“满油 N 秒”来自 Toolkit + rd_mod 的 200 ms tick，本仓库未直接测原生扣油 tick；若原生不是 0.2 s，整体差一个常数（T1–T3 裁决）。
2. **FuelCapacity 的隐性作用**：除补满/漏油/出生比例外是否还有别的（补给优先级、重量、固定底数）；公式下对满油全速时长完全抵消，需 T2 确认。
3. **Activity multipliers 清单**：移动、倒车、原地转向、开火、林中、慢速档等倍率未公开；社区说按移动秒数、直升机悬停不耗，但地面车原地转向/倒车/压制等未证实。
4. **LoseFuel 零 TimeOut** 到底是“余油=cap×LossRatio”、“损失 cap×LossRatio”还是“余油=cap×(1−LossRatio)”；T-34 #47357（1.0/无 TimeOut、Fuel tank explosion）是试金石（T6）。
5. **无 Fuel = 无限油** 只有社区（步兵/舰船）+覆盖模式支持，无官方说明/运行时验证；去掉或添加 Fuel 的行为未知（T7）。
6. **卡面 Autonomy 的 km 标签**：3 个第三方卡面数值吻合（M1A2 425、Bell205 300、AH64A 500）+ 旧文档 T-80 500；是否所有兵种都显示原值、是否在 UI 真正标 km，未截图核验。WARNO-DATA 只说“previous titles 用秒、WARNO 改 km”。
7. **固定翼/直升机语义细节**：飞机 Duration 60–195 s 与 time over target 完全吻合，但油尽/Evac Bingo、机场 #22（80/s、≈免费）如何扣油未实测。
8. **5 个固定翼 cap/dur ≠ 33.333/s** 的原因（Canadair Starfighter、G91 R1、G91 Y、JH7、Mirage IIIE2Z）：刻意平衡还是遗留；274/279 恒 33.333/s 是否引擎期望。
9. **TUnitSpawnInfos.FuelRatio=−1.0** 的语义与换算（0.1/0.5/−1.0）。
10. **升(liters)** 只是社区口径，引擎无单位标注；FuelSupplyBySecond=30“升/秒”与 5 L/s 的换算按社区口径。
11. **补给叠加/取整**：多补给源是否线性叠加、每 tick 舍入未测（T8 初测）。
12. **配对规律**：(cap,dur) 对全不同但 cap 只有 89 值、dur 65 值，是否按军种/年代成套（不影响用法，未深挖）。

---
*作者 deep-fuel · 2026-12-21 · 机器可读版见 [data/modules/deep/TFuelModuleDescriptor.json](../../../data/modules/deep/TFuelModuleDescriptor.json)*

---

## 审计补录 · 数据依据（2026-12-22）

- 数据依据（本地从正版游戏提取的 data/ndf/everything.ndfbin，SHA-256 6b829a65…9dc2c8；2026-12-22 来源审计补录）：回库 everything.ndfbin（Build 131544）：TFuelModuleDescriptor 对象 281 个；类声明仅 3 个属性（ControllerName、FuelCapacity、FuelMoveDuration）；三者均 281/281 写满，无其它属性、无缺失；281 个对象只含这 3 个字段。
