# TModuleModernWarfareSupplyDescriptor 深度档案（补给模块表 · 补给库存 / 优先级 / 部署时长）

> 状态：**needs_test**（18 实例、6 个声明属性、18 个 selector、92 个使用单位、全部字段值/分布/共享、与 Capturable 的 92 同集合、T-34 无 Supply、Stalwart 全链 = 回库重算，确定；运行公式/优先级方向来自 Toolkit + 社区，全部 `tests` = **not_run**）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，1,578,004 B，SHA-256 `6b829a65…c2c8`；375 类 / 1,996 属性 / 126,019 对象），本轮回库重算。  
> 标本：`Unit_Alvis_Stalwart #18726` → selector `#21562` → 模块 `#35069` → 规则 `#21`；反例：`Unit_T34_85M #19914`（25 个模块键里没有 Supply）。  
> 机器可读版：[TModuleModernWarfareSupplyDescriptor.json](../../../data/modules/deep/TModuleModernWarfareSupplyDescriptor.json) · 作者 deep-supply · 2026-12-21

## 1. 一句话 & 它怎么挂到单位

**一句话**：`unit.Modules['Supply']` 槽的补给模块描述符——**`SupplyCapacity` = 该单位初始=最大的补给库存；`SupplyPriority` = 补给单位链里谁从谁那里取（数字越小越上游）；`SupplyDescriptor` 指向全库共用的规则对象 `#21`（四类资源的每秒给受/成本与 700 m 射程）；`DeploymentDuration` / `WithdrawalDuration` 只有 15/18 个模块写了 0.2。** 18 个实例经 18 个 selector 覆盖 **92 个单位**：41 补给车 + 26 补给直升机 + 2 补给舰 + 23 FOB。

```text
Unit_Alvis_Stalwart #18726  (TUniteAuSolDescriptor, UnitMovingType=7, UK, Supply Truck)
├─ Modules["Supply"]  (索引 14) → TModuleSelector #21562
│     ControllerName = "ModernWarfareSupplyController"
│     Selection      = [ TModuleSelectorFilter #34410 ]
│                       → Condition #47305 OR( #47302 ParamId11=1, #47303 ParamId11=2 )
│     Default        → TModuleModernWarfareSupplyDescriptor #35069   (15 units 共用)
│           ControllerName     = "ModernWarfareSupplyController"
│           SupplyCapacity     = 800.0
│           SupplyDescriptor   → TModernWarfareSupplyDescriptor #21  (18 modules / 92 units 共用)
│           DeploymentDuration = 0.20000000298023224
│           WithdrawalDuration = 0.20000000298023224
│           SupplyPriority     = 33
├─ Modules["Capturable"] → selector #21279 → TCapturableModuleDescriptor #34816 (RadiusCapture 52000)
├─ Modules["Halo"]       → selector #20871 → THaloModuleDescriptor #34422 (haloSupply 52000, 独立对象)
└─ Company_Alvis_Stalwart #47832 → orderable #81594 (CanSupplyUnit=True) ; Label #81827 (IsSupply=True)
```

- **引用拓扑**：18 个模块，每个被恰好 **1** 个 `TModuleSelector.Default` 引用；18 个 selector 与 18 个模块**一一对应**。全库 ObjectReference 扫描：指向这 18 个模块的入边**只有这 18 条 Default**（无其它字段/类直引，无单位直挂）。这些 selector 再被 **92 个单位的 `Modules['Supply']`** 引用（92 条，无重复槽）。
- **全部 selector**：`ControllerName` 18/18 = `"ModernWarfareSupplyController"`；`Selection` 长度全 1、全为 `[#34410]`；只写 `ControllerName / Selection / Default` 三个属性（无 `InitStage` / `_ShortDatabaseName`）。`#34410` 是共享 filter（全库 10,918 个 selector 里 **3,741** 个用它），不是 Supply 专用。
- **18 个对象**的字段数：15 个写满 6 个；2 个写 4 个（#43489、#43508，缺两时长）；1 个写 3 个（#47203 FOB，缺 priority 与两时长）。所有对象都没有 `ClassNameForDebug` / `_ShortDatabaseName`。
- **T-34 没有**：`Unit_T34_85M #19914` 的 25 个 Modules 键中无 `Supply`（有 `Fuel`）；其公司 `Company_T34_85M #53657` 的 orderable `#81174` 13 个 True 里也没有 `CanSupplyUnit`。

## 2. 覆盖与共享（回库重算）

### 2.1 覆盖：92 个单位 = 69 AuSol + 23 FOB

| 角色 | 模块数 | 单位数 | SupplyCapacity | SupplyPriority | 时长字段 | 备注 |
|---|---:|---:|---|---|---|---|
| 补给车（MT2/3/7/8） | 9 | 41 | 500–2400 | 30–34（+ 1 个 4294967295） | 0.2/0.2 | 41 = 卡车整组 |
| 补给直升机（MT6） | 6 | 26 | 1000–6000 | 20–24 | 0.2/0.2 | |
| 补给舰（MT9） | 2 | 2 | 10000 / 15000 | 10 / 11 | **两字段均不写** | LCU1610、Muna |
| FOB（`Building_FOB_*`） | 1 | 23 | 16000 | **不写** | **两字段均不写** | TUniteDescriptor；同一个 #47203 |
| **合计** | **18** | **92** | 500–16000 | 10–34 + 哨兵 | — | |

- **69 个 TUniteAuSolDescriptor 的 UnitMovingType**：`2`=20、`3`=16、`6`=26、`7`=3、`8`=2、`9`=2（合计 69）。所以“69 个地面车”不准确：其中 26 架直升机、2 艘船、41 辆卡车。
- **23 个 FOB**：`Building_FOB_ANZ #20835` … `Building_FOB_YUG #20857`（连续 23 个 id），全部是 `TUniteDescriptor`，`Modules` 里 `Supply` 位于索引 7；全用模块 `#47203` / selector `#34308` / 容量 16000。
- 相对全库：AuSol 69/2,204 = **3.13%**；TUniteDescriptor 23/2,641 = **0.87%**（这 23 个全是 FOB）。
- **92 个 Supply 单位与 `Modules['Capturable']` 的 92 个完全相等**（对称差 0）。同时与以下两个 92 集合同样相等：公司描述符 `Label.IsSupply=True`（经 `CompanyUnit` → `TCompanyUnitModuleDescriptor.CompanyDescriptor` → 公司 `Modules['Label']`）、公司 `ModernWarfareOrderable.CanSupplyUnit=True`（4 个 orderable 描述符：`#81594` 41 家、`#89641` 2 家、`#89871` 26 家、`#94086` 23 家 = 92 家公司）。
- 23 个 FOB 有 `Building` 槽；69 个 AuSol 中 **只有 `Unit_Trabant01` 同时有 `Fuel` 槽**（其它 66 个无 Fuel；2 艘舰也无 Fuel；FOB 无 Fuel）。补给单位“基本不挂 Fuel”这一规律本轮再次确认。
- 原版 18 个模块**全部被使用**（无孤儿模板）；92 个单位每个恰好 1 条 Supply 槽；没有任何非 Unit 对象带 `Supply` 槽。

### 2.2 共享：只有 7/18 个对象独用，11 个共享覆盖 85/92 单位

- units-per-module 直方图：`1:7, 2:1, 4:2, 5:3, 6:1, 7:1, 9:1, 15:1, 23:1`。**selector 的 units-per-selector 直方图与模块完全一致**（1:1 对应、同样共享）。
- 7 个独用：#36580、#37445、#40901、#43489、#43508、#44454、#44895。
- 11 个共享：#47203(23)、#35069(15)、#43901(9)、#34815(7)、#43748(6)、#35916(5)、#36575(5)、#44082(5)、#39367(4)、#44126(4)、#42121(2)。

| module | 单位数 | 容量 | priority | 角色 | 示例 / 说明 |
|---:|---:|---:|---|---|---|
| #47203 | 23 | 16000 | 未写 | FOB | 全部 `Building_FOB_*` |
| #35069 | 15 | 800 | 33 | truck | `Unit_Alvis_Stalwart`，最常用 |
| #43901 | 9 | 1500 | 23 | heli | AS332 / AS532 / Chinook HC1 / Mi-8 等 |
| #34815 | 7 | 500 | 34 | truck | AMX PRVR_NL、MTLBVM、SAMIL 50 等 |
| #43748 | 6 | 1000 | 24 | heli | AB204B、Hkp 4A、KV 107、Mi-4 等 |
| #35916 | 5 | 1750 | 31 | truck | CAN HLVW、Kolos、MAN Kat1 等 |
| #36575 | 5 | 2400 | 30 | truck | FAP 2832A、HEMTT、Oshkosh、T815 等 |
| #44082 | 5 | 2500 | 22 | heli | CH147、CH-47 系列、H47J 等 |
| #39367 | 4 | 1100 | 32 | truck | MD Jupiter、P93 Scania、Ural 4320 等 |
| #44126 | 4 | 3700 | 21 | heli | CH53、Mi-6 ×3 |
| #42121 | 2 | 1000 | 4294967295 | truck | `Unit_Trabant01`、`Unit_HEMTT_E3`（异常哨兵） |

- **规则 #21 的共享**：18/18 个模块、92/92 个单位。改 #21 的任何速率/成本/射程 → 全库补给一起变。
- **共享条件 `#34410`**：18 个 selector 的 `Selection` 都只有它；全库 3,741 个 selector 共用它（各大模块类都有）。改它会波及大量无关模块。

### 2.3 全 18 个实例（按 id）

| module | selector | SupplyCapacity | SupplyPriority | Deployment / Withdrawal | 角色 | 单位数 | 移动类型分布 |
|---:|---:|---:|---|---|---|---:|---|
| 34815 | 21278 | 500 | 34 | 0.2 / 0.2 | truck | 7 | MT2×3, MT3×1, MT7×1, MT8×2 |
| 35069 | 21562 | 800 | 33 | 0.2 / 0.2 | truck | 15 | MT2×13, MT7×2 |
| 35916 | 22437 | 1750 | 31 | 0.2 / 0.2 | truck | 5 | MT3×5 |
| 36575 | 23157 | 2400 | 30 | 0.2 / 0.2 | truck | 5 | MT2×1, MT3×4 |
| 36580 | 23163 | 1750 | 30 | 0.2 / 0.2 | truck | 1 | MT3×1 |
| 37445 | 24148 | 1100 | 33 | 0.2 / 0.2 | truck | 1 | MT2×1 |
| 39367 | 26151 | 1100 | 32 | 0.2 / 0.2 | truck | 4 | MT2×2, MT3×2 |
| 40901 | 27865 | 2400 | 33 | 0.2 / 0.2 | truck | 1 | MT3×1 |
| 42121 | 29158 | 1000 | 4294967295 | 0.2 / 0.2 | truck | 2 | MT3×2 |
| 43489 | 30587 | 10000 | 11 | — / — | ship | 1 | MT9（LCU1610） |
| 43508 | 30607 | 15000 | 10 | — / — | ship | 1 | MT9（Muna） |
| 43748 | 30850 | 1000 | 24 | 0.2 / 0.2 | heli | 6 | MT6 |
| 43901 | 31003 | 1500 | 23 | 0.2 / 0.2 | heli | 9 | MT6 |
| 44082 | 31185 | 2500 | 22 | 0.2 / 0.2 | heli | 5 | MT6 |
| 44126 | 31229 | 3700 | 21 | 0.2 / 0.2 | heli | 4 | MT6 |
| 44454 | 31557 | 6000 | 20 | 0.2 / 0.2 | heli | 1 | MT6（MI26） |
| 44895 | 31998 | 3700 | 24 | 0.2 / 0.2 | heli | 1 | MT6（SA_321） |
| 47203 | 34308 | 16000 | — | — / — | FOB | 23 | TUniteDescriptor（Building_FOB_*） |

- `0.2` 的精确 Float32 值是 `0.20000000298023224`；`—` = 字段未写，不是在数据里等于 0。
- 每模块的完整单位名单（id + name）在 JSON `all_instances[]`；附录也列了一份。

## 3. 字段全解（6 个声明属性）

> 类声明（property id 665–670）：`ControllerName`, `SupplyCapacity`, `SupplyDescriptor`, `DeploymentDuration`, `WithdrawalDuration`, `SupplyPriority`。18 个对象只写这 6 个字段，没有别的（无 `_ShortDatabaseName`）。

| 属性 | 类型 | 填充 | 含义 / 单位 | 典型 / 范围（n=18） | 改法 / 坑 |
|---|---|---|---|---|---|
| `ControllerName` | TableString | 18/18 | 模块控制器名/派发键；selector 同名同值；**不是** `Modules` 的槽键（槽键叫 `Supply`） | 恒 `"ModernWarfareSupplyController"` | 保持原值。不要填 `Supply` 或 `ModernWarfareSupplyDescriptor`；改错会与 selector 不匹配 |
| `SupplyCapacity` | Float32 | 18/18 | **初始=最大补给库存**（Toolkit：Initial and maximum supply stock；社区口径 L / 补给点）。不是速率、不是半径 | **500–16000**，13 个不同值（见下）；按角色：卡车 500–2400、直升机 1000–6000、舰 10000/15000、FOB 16000。中位（单位加权）1750；Alvis=**800** | 800→2000 只改库存（×2.5），不改速率。先 clone 本模块 + selector 再改（共享 7/15/23 单位）；Float32 直接写数，无换算 |
| `SupplyDescriptor` | ObjectReference → `TModernWarfareSupplyDescriptor` | 18/18 | 指向**规则**：四通道每秒给受（`*BySecond`）、每秒耗库存（`*CostBySecond`）、统一射程 `DefaultSupplyRange`。目标类名只差一个“Module” | **18/18 全指向 #21**：#21 有 9 个字段（Fuel 30/5、Health 0.1/5、Ammo 25/25、Supply 50/50、DefaultSupplyRange 52000≈700 m）。另一个 #22 是 TeamAirport | 调速率/射程必须 clone #21 再 clone 本模块 + selector 重指；只改库存不需要动它 |
| `DeploymentDuration` | Float32 | 15/18 | “部署时长”；Toolkit 只说 **Timing inputs for the selected behavior**——是什么行为、单位是否秒、缺省多少**未定**；与 WithdrawalDuration 总是成对 | 15 个写 `0.20000000298023224`（无其它值）；缺 3 个：#43489、#43508、#47203 | 别当“0.2 秒”已证实，别把缺失当 0；改前 clone 模块 + selector；同名字段全库仅本类与 TCommandManagerModuleDescriptor |
| `WithdrawalDuration` | Float32 | 15/18 | “撤离/撤回时长”；同上，语义/单位/缺省未知；成对出现，没有只写一个的原版实例 | 15 个 `0.20000000298023224`；缺 #43489、#43508、#47203 | 与 DeploymentDuration 一起改/删（SUP-T8） |
| `SupplyPriority` | UInt32 | 17/18 | 补给优先级：Toolkit **供方 priority 必须低于受方** 才能 supply-to-supply；ResidentMario：数字越小，越多其它补给单位会从它取。社区链：FOB > 舰(10–11) > 直升机(20–24) > 卡车(30–34) > 需补给的普通单位 | 10–34（33×3、30×2、24×2；31/32/34/23/22/21/20/11/10 各 1）+ **4294967295**（#42121，UInt32 的 -1）；FOB 未写 | 数字越大越下游；33→5 是变成更上游的**供方**，不是“更优先被补”。工具文档的判据只讲 supply-to-supply；普通作战单位没有 priority 字段（推测不受此限）。别把 4294967295 当普通数调；别把 FOB 缺省当 0（SUP-T2/3/9） |

**SupplyCapacity 的 13 个不同值（对象数）**：500×1、800×1、1000×2、1100×2、1500×1、1750×2、2400×2、2500×1、3700×2、6000×1、10000×1、15000×1、16000×1。  
**按单位加权**（每个单位计一次）：16000×23、800×15、1500×9、1000×8、500×7、1750×6、2400×6、1100×5、2500×5、3700×5、10000×1、15000×1、6000×1；均值 5406.52（被 23 个 FOB 拉高）、中位 1750。

### 3.1 规则对象 `#21`：`TModernWarfareSupplyDescriptor`（10 个声明属性，写 9 个）

`SupplyDescriptor` 指的是**另一个类**：`TModernWarfareSupplyDescriptor`（没有 Module 字样，全库 2 个实例）。它才是速率/成本/射程的所在。

| 属性 | 类型 | #21（普通补给） | #22（TeamAirport） | 含义 |
|---|---|---:|---:|---|
| `FuelSupplyBySecond` | Float32 | **30.0** | 80.0 | 燃料每秒交付量 |
| `FuelSupplyCostBySecond` | Float32 | **5.0** | 9.999999747378752e-06 | 满额交付时每秒消耗的补给库存 |
| `HealthSupplyBySecond` | Float32 | **0.10000000149011612** | 0.029999999329447746 | HP / 秒（修理） |
| `HealthSupplyCostBySecond` | Float32 | **5.0** | 5.0 | 满额时每秒补给库存（→ 50 补给/HP） |
| `AmmunitionSupplyBySecond` | UInt32 | **25** | 35 | 弹药 / 秒 |
| `AmmunitionSupplyCostBySecond` | UInt32 | **25** | 35 | 满额时每秒补给库存 |
| `SupplySupplyBySecond` | Float32 | **50.0** | —（不写） | “补给库存”通道每秒交付量（补给单位互补） |
| `SupplySupplyCostBySecond` | Float32 | **50.0** | —（不写） | 同通道满额时每秒补给库存 |
| `DefaultSupplyRange` | Float32 | **52000.0**（≈700 m） | —（不写） | 默认补给半径（raw；×7/520=米） |
| `SupplyPointCostInCommandPoints` | Float32 | —（不写） | 0.009999999776482582 | 指挥点成本（语义未知；只有 #22 写） |

**交付/成本公式（WGRD Mod Toolkit `units.md` L114–129）**

```text
按 0.2 s tick（Toolkit；本仓库未直接测原生 tick）：
maximum   = deliveryRate * 0.2 * gameMultiplier
delivered = min(maximum, recipientDeficit)
cost      = costRate * 0.2 * gameMultiplier * delivered / maximum
```

| 通道 | 每秒交付 | 每 0.2 s 满额 | 每秒耗库存（满额） | 每 0.2 s 耗库存 |
|---|---:|---:|---:|---:|
| Fuel | 30.0 | 6.0 | 5.0 | 1.0 |
| Health | 0.1 HP | 0.02 HP | 5.0 | 1.0 |
| Ammunition | 25 | 5 | 25 | 5 |
| Supply | 50.0 | 10.0 | 50.0 | 10.0 |

- 折合：Fuel = 5/30 = 0.1667 补给/单位燃料；Health = 5/0.1 = **50 补给/HP**（与 Pijove 的 1HP≈50L 一致）；Ammo = 25/25 = 1:1；Supply = 50/50 = 1:1。
- **射程换算**：`米 = raw ÷ 74.2857142857`（=`×7/520`，Toolkit `values-and-ownership.md` L12）→ 52000 = **700 m**；1400 m 写 104000。
- **#22 不是本类用的规则**：#22 只被 `TModernWarfareTeamAirportModuleDescriptor #114247`（ControllerName `TeamAirportController`）引用，后者又被 `TModularUnitDescriptor #114244`（`WargameTeamUnitDescriptor`）用。不要因为都叫 `SupplyDescriptor` 就改错。
- 改 #21 会同时影响 18 个模块 / 92 个单位；要只改一台：clone #21 → 新规则，再 clone 本模块 + selector 把 `SupplyDescriptor` 指新规则。

## 4. 标本：`Unit_Alvis_Stalwart #18726`

| 项 | 值 |
|---|---|
| 单位 | `Unit_Alvis_Stalwart #18726`，`TUniteAuSolDescriptor`，alias `ALVIS STALWART`，UK，Supply Truck，价 95，1966，MT7（amphibious-wheeled），25 个模块键 |
| Supply selector | `TModuleSelector #21562`：ControllerName `"ModernWarfareSupplyController"`、Selection `[#34410]`、Default → `#35069` |
| 模块 `#35069`（索引 14） | **SupplyCapacity 800.0**；**SupplyDescriptor → #21**；**DeploymentDuration 0.20000000298023224**；**WithdrawalDuration 0.20000000298023224**；**SupplyPriority 33**；ControllerName `"ModernWarfareSupplyController"` |
| 共享 | **15 个单位**共用 #35069 / #21562：Alvis Stalwart、Amfibiebil 101、DAF4440 Cargo NL、FAP 2026A、KM250 Cargo ROK、M35 Cargo、M621 Cargo、Rio、SA 150、SX250 Cargo、Star 266、Ural 375D Cargo、VLRA 650、ZIL 130 NK、can M35 Cargo（完整 id 见 JSON `sample_stalwart.shared_with_15`） |
| Capturable | selector `#21279` → `TCapturableModuleDescriptor #34816`，`RadiusCapture 52000.0`（≈700 m） |
| Halo | selector `#20871` → `THaloModuleDescriptor #34422`；haloSupply 圈 52000（**独立** TCosmeticHaloDesc，不是从 #21 读） |
| 公司 | `Company_Alvis_Stalwart #47832` → Label `#81827` `IsSupply=True`；orderable `#81594` `CanSupplyUnit=True`（11 个 Can* True，含 CanAskForSupply / CanGoGetSupply / CanMove…） |
| Fuel | **无**（69 个 Supply AuSol 里唯一有 Fuel 的是 `Unit_Trabant01`） |
| 用 #21 的折算 | 800 库存；Fuel 6/0.2s、Health 0.02/0.2s、Ammo 5/0.2s、Supply 10/0.2s；射程 700 m |

**对照：FOB `Building_FOB_ANZ #20835`（TUniteDescriptor）** → selector `#34308` → 模块 `#47203`：`ControllerName="ModernWarfareSupplyController"`、`SupplyCapacity=16000.0`、`SupplyDescriptor→#21`；**不写** SupplyPriority / DeploymentDuration / WithdrawalDuration。23 个 `Building_FOB_*`（#20835–#20857）全共用它。

**反例：T-34** `Unit_T34_85M #19914`：25 个模块键（TypeUnit/Flags/…/Fuel/…），**无 Supply、无 Capturable**；Fuel selector #28607→#41574（550/400）。公司 `Company_T34_85M #53657` → orderable selector `#58983` → `#81174`：13 个 True（CanMove/CanAttack/CanStop/CanFollowFormation/CanShoot/CanMerge/CanMoveAndAttack/CanSplitCompany/CanSpread/CanReverse/CanAskForSupply/CanGoGetSupply/CanLoadIntoTransport），**没有 CanSupplyUnit**。

## 5. 怎么用 / 怎么改

### 5.1 选模板（容量 / priority / 覆盖单位数）

- **卡车**：#35069（800 / 33 / 15，`Unit_Alvis_Stalwart` 常用）；最小 #34815（500 / 34 / 7）；大卡 #36575（2400 / 30 / 5）；#35916（1750 / 31 / 5）；#36580（1750 / 30 / 1，FIAT 6602）；#37445（1100 / 33 / 1，Iveco）；#39367（1100 / 32 / 4）；#40901（2400 / 33 / 1，SAMIL 100）；#42121（1000 / 4294967295 / 2，哨兵，不建议当模板）。
- **补给直升机**：#43901（1500 / 23 / 9）、#44082（2500 / 22 / 5）、#44126（3700 / 21 / 4）、#43748（1000 / 24 / 6）、#44454（6000 / 20 / 1，MI26）、#44895（3700 / 24 / 1，SA_321）。
- **补给舰**：#43489（10000 / 11 / LCU1610）、#43508（15000 / 10 / Muna）。
- **FOB**：#47203（16000 / 无 priority / 23 个 FOB，**缺两时长**）。
- 选 donor 时优先同角色（卡车别抄 FOB 的 3 字段模板；直升机容量/priority 档与卡车不同）。

### 5.2 改 NDF（只改一个单位）

1. clone 本模块 `#35069` → `F'`；
2. clone 它的 selector `#21562` → `S'`，`S'.Default → F'`（ControllerName、Selection `[#34410]` 不动）；
3. 把 `unit.Modules['Supply']` 那条 map 的 value 换成 `S'`（槽键仍 `Supply`）；
4. 设 `F'` 的 `SupplyCapacity` / `SupplyPriority` / `DeploymentDuration` / `WithdrawalDuration`（Float32 / UInt32，写数值）。

**不要只 clone 模块不换 selector**：单位还指着原 selector → 原对象，等于没改（15 个单位仍一起变/不变）。**不要只换 selector 不改 Default** → 仍指原模块。18 个模块 ↔ 18 个 selector 一一对应。

### 5.3 改速率 / 射程（规则也要 clone）

1. clone `TModernWarfareSupplyDescriptor #21` → `R'`；
2. clone 本模块 `#35069` → `F'`，把 `F'.SupplyDescriptor → R'`；
3. clone selector `#21562` → `S'`，`S'.Default → F'`，`unit.Modules['Supply'] → S'`；
4. 改 `R'` 的字段：射程写 raw（1400 m → 104000）；要更快的修理改 `HealthSupplyBySecond` 或 `HealthSupplyCostBySecond`；要更快的补油改 `FuelSupplyBySecond` / `FuelSupplyCostBySecond`。

**直接改 #21** 会改动全部 18 个模块 / 92 个单位（含 FOB、舰、直升机），且 #21 是 `TModernWarfareSupplyDescriptor`（不是本类）。改之前确认这是全局改动。**只改库存/priority** 不需要动 #21。

### 5.4 加 / 删

- **加给本来没有 Supply 的单位（如 T-34）**：clone 一个模块 + selector，给单位的 `Modules` 增加 `Supply` 槽（指向新 selector）。按 **92/92** 的对应经验，还要 clone 其公司 orderable 并把 `CanSupplyUnit` 设 True（未实测，SUP-T10）；否则可能没有补给命令/不工作。原版没有“无 Supply 仍能补给”的单位。
- **删**：去掉 `unit.Modules['Supply']` 条。只删槽不会自动删 `Capturable` / 改 `Label.IsSupply` / 改 orderable `CanSupplyUnit`；92/92 原版一致，加/删时建议四处同步（SUP-T11）。
- **改共享件**：`#35069` 影响 15 单位、`#47203` 影响 23 个 FOB、`#21` 影响 92 单位、`#34410` 被 3,741 个 selector 用。都先 clone。

## 6. 坑 & 纠偏

1. **`SupplyCapacity` 不是半径、不是速率**：只是“初始=最大”的补给库存；半径只在 `#21.DefaultSupplyRange`（52000≈700 m），四通道速率/耗库存在 `#21` 的 8 个 `*BySecond` 字段。
2. **18/18 全指 #21**。原地改 #21 会同时改 92 个单位的速率/成本/射程；只改一台必须把规则、模块、selector 三件都 clone 并逐级重指。
3. **只 clone 模块不重接 selector = 没改**；只换 selector 不改 Default = 仍指原件。18 个 selector 与 18 个模块 1:1（selector 共享直方图一致）。
4. **`SupplyPriority` 方向反直觉**：数字越小越上游；Toolkit 说供方必须低于受方。舰 10–11 → 直升机 20–24 → 卡车 30–34；FOB 不写。33→5 是让该车成为**供方**、可以给其它补给单位补，不是“普通单位更优先受补”。
5. **`4294967295` 是 `UInt32` 的 -1**，也是全库**唯一**的 UInt32 4294967295；只在 `#42121.SupplyPriority`，由 `Unit_Trabant01 #20015` 与 `Unit_HEMTT_E3 #113400` 共用（HEMTT_E3 的 alias 字段为 `DEPRECATED`、Trabant01 price=801）。它是哨兵/不可被补/最高接受/遗留错误未知（SUP-T3），别当普通数字改。
6. **FOB 模板 #47203 只写 3 个字段**：缺 SupplyPriority、两时长。2 舰也缺两时长；其余 15 个写 0.2/0.2。不要拿 FOB 当车辆模板，也不要把“缺失”当 0（缺省未知）。
7. **92 ≠ 92 辆地面车**：41 卡车 + 26 直升机 + 2 舰 + 23 FOB；69 个 AuSol 的 MT：MT6=26、MT2=20、MT3=16、MT7=3、MT8=2、MT9=2。
8. **92 个 Supply 单位 = 92 个 Capturable = 92 个公司 Label.IsSupply = 92 个公司 CanSupplyUnit**。加/删补给能力时四处同步（Capturable / Label / orderable / Supply 槽）；拆 Supply 槽不自动删 Capturable。
9. **黄圈 haloSupply 是独立链**：`THaloModuleDescriptor` → `TCosmeticHaloDesc #81203`（车/建筑）或 `#89831`（直升机/固定翼），`DefaultRadius=52000`；改 #21 射程后黄圈**可能**仍是 700 m（显示/实际脱节）。要同时改 halo 的 DefaultRadius 与 CircleDrawer 的 `MaxStepCountRadius`（见 `THaloModuleDescriptor.md`）。未实测（SUP-T5）。
10. **Toolkit 的 `SupplyRange` 在本 Build 不存在**：375 类 / 1,996 属性名里没有它，只有 `#21.DefaultSupplyRange`（1 个对象写）。不要凭 Toolkit 那句话去造 `SupplyRange` 字段。
11. **距离不是米**：raw × 7/520 = 米（÷74.2857）。52000→700 m；要 1400 m 写 104000。别去改别处的 52000（如 halo）。
12. **`SupplyDescriptor` 不是本类**：它指向 `TModernWarfareSupplyDescriptor`（2 个实例）。#21=普通补给；#22=TeamAirport（Fuel 80/s、Health 0.03/s、Ammo 35/s、SupplyPointCostInCommandPoints 0.01）。`SupplySupplyBySecond`/`DefaultSupplyRange` 只有 #21 写；别改错对象。
13. **T-34 没有是正常**：无 Supply、无 Capturable；公司 orderable #81174 没有 CanSupplyUnit。给 T-34 加补给要同时补模块和公司 orderable（未测）。
14. **`DeploymentDuration` / `WithdrawalDuration` 不是已证实的“秒”**：0.2 只是 Float32 的 0.2；Toolkit 只说 Timing inputs；0.2→2.0 的影响未知（SUP-T8）。
15. **四通道不是“万能修理”**：Fuel 30/s 耗 5/s；Health 0.1 HP/s 耗 5/s（=50 补给/HP）；Ammo 25/s 耗 25/s；Supply 50/s 耗 50/s。都从同一个 `SupplyCapacity` 库存扣。费率与库存换算不同，不能只看“容量”判断补给强不强。
16. **多源叠加**：Pijove 说单位在多个补给源范围内会各源同率叠加（×4 更快）。本类每单位只写一个 SupplyCapacity，叠加在引擎多源结算里，不在本类字段；每源独立扣库与否未实测（SUP-T12）。
17. **Deployment / Withdrawal 同名字段只在两个类**（本类 + `TCommandManagerModuleDescriptor`）。别把 CommandManager 的 152/163 分布当本类的语义证据；只说明值 0.2 可能复用默认样式。

## 7. 证据 & 来源

### 7.1 回库证据（`everything.ndfbin`，本轮重算）

- **18 个实例**，类声明 6 个属性（property id 665–670）：ControllerName, SupplyCapacity, SupplyDescriptor, DeploymentDuration, WithdrawalDuration, SupplyPriority。字段填充分布：6 字段 15 个、4 字段 2 个（#43489、#43508）、3 字段 1 个（#47203）；无其它字段。字段类型：ControllerName TableString、SupplyCapacity Float32、SupplyDescriptor ObjectReference、DeploymentDuration Float32、WithdrawalDuration Float32、SupplyPriority UInt32。
- **引用**：18 条 `TModuleSelector.Default`（18 个 selector：21278, 21562, 22437, 23157, 23163, 24148, 26151, 27865, 29158, 30587, 30607, 30850, 31003, 31185, 31229, 31557, 31998, 34308）；18 个 selector 全写 `ControllerName='ModernWarfareSupplyController'`、`Selection=[#34410]`、Default；没有其它对象指向这 18 个模块。selector 入边 = 92 条 `Modules['Supply']`（68 个 AuSol 的索引 14、`Unit_Trabant01` 的索引 15、23 个 FOB 的索引 7）；无其它入边。
- **覆盖**：69 个 `TUniteAuSolDescriptor` + 23 个 `TUniteDescriptor` = 92 个不同单位，每单位 1 条 Supply 槽。AuSol 按 `UnitMovingType`：2=20、3=16、6=26、7=3、8=2、9=2。按角色：补给车 41、补给直升机 26、补给舰 2、FOB 23（`Building_FOB_ANZ #20835` … `#20857`）。相对全库 69/2,204=3.13%、23/2,641=0.87%。
- **集合相等**：Supply 92 ↔ `Modules['Capturable']` 92（对称差 0）；↔ 公司 `Label.IsSupply=True` 经 `CompanyUnit → CompanyDescriptor → Label` 映射 92；↔ 公司 `ModernWarfareOrderable.CanSupplyUnit=True`（#81594 41 + #89641 2 + #89871 26 + #94086 23 = 92 家公司）92。只有 `Unit_Trabant01` 同时有 Fuel 槽；23 个 Supply 单位有 Building 槽。
- **共享**：直方图 1:7、2:1、4:2、5:3、6:1、7:1、9:1、15:1、23:1；11 个共享模块覆盖 85/92 单位；top #47203→23、#35069→15、#43901→9、#34815→7、#43748→6、#35916/#36575/#44082→5、#39367/#44126→4、#42121→2。selector 共享与模块完全一致。
- **数值**：SupplyCapacity 13 个不同值（500、800、1000×2、1100×2、1500、1750×2、2400×2、2500、3700×2、6000、10000、15000、16000）；单位加权中位 1750、均值 5406.52。SupplyPriority 17 个：33×3、30×2、24×2，31/32/34/23/22/21/20/11/10 各 1，4294967295×1；全库 Int32/UInt32 的 -1 共 50 处，其中 UInt32 4294967295 仅这 1 处（其它 49 个是 Int32 -1，别类）。
- **规则对象**：`TModernWarfareSupplyDescriptor` 2 个、声明 10 属性；#21 写 9 个（Fuel 30/5、Health 0.10000000149011612/5、Ammo 25/25、Supply 50/50、DefaultSupplyRange 52000；缺 SupplyPointCostInCommandPoints）；#22 写 7 个（Fuel 80/9.999999747378752e-06、Health 0.029999999329447746/5、Ammo 35/35、SupplyPointCostInCommandPoints 0.009999999776482582；缺 SupplySupply×2、DefaultSupplyRange）。#21 被 18 个模块引用；#22 被 `TModernWarfareTeamAirportModuleDescriptor #114247` 引用（后者被 `TModularUnitDescriptor #114244` 引用）。
- **Stalwart 全链**：`Unit_Alvis_Stalwart #18726` → selector #21562（ControllerName / Selection [34410] / Default #35069）→ 模块 #35069（800.0 / priority 33 / dd 0.20000000298023224 / wd 0.20000000298023224 / SupplyDescriptor→#21）；15 单位共享；Capturable selector #21279→#34816；Halo selector #20871→#34422；公司 #47832 → Label #81827 IsSupply=True、orderable #81594 CanSupplyUnit=True；无 Fuel 槽。
- **T-34**：`Unit_T34_85M #19914` 25 个模块键，无 Supply、无 Capturable，有 Fuel（#28607→#41574）；公司 #53657 → orderable selector #58983 → #81174（13 个 True，无 CanSupplyUnit）。
- **异常值**：`#42121.SupplyPriority=4294967295`；使用它的 `Unit_Trabant01 #20015`（US、price 801、MT3）与 `Unit_HEMTT_E3 #113400`（US、别名 DEPRECATED、MT3）共用 #42121 / #29158 selector。全库只有这一处 UInt32 4294967295。
- **公式**：Toolkit `units.md` L114–129（SupplyCapacity=Initial/maximum stock；priority 方向；0.2 s 的 maximum/delivered/cost 公式）。按此 #21 每 0.2 s 最多 Fuel 6、Health 0.02、Ammo 5、Supply 10；满额耗库存 1、1、5、10；折合每单位 Fuel 5/30、Health 50 补给/HP、Ammo 1、Supply 1。距离 raw÷74.2857142857 = m（52000→700）。
- **旧浅档复核**：`docs/modules/06-misc.md` L198–217 的 18 实例、6 字段、18 个 selector、92 单位、69+23、全指 #21、#21 各值、T-34 无、FOB 缺 3 字段、priority 分布，本轮全部复现。旧 E18/E19 并入本档 SUP-T1/T2/T4/T5。
- **对 49 个 Int32 -1**：本轮全库扫描得到 50 个 -1 数值（45 个 `TMountedWeaponDescriptor.SalvoStockIndex_ForInterface` 等 Int32 + 1 个本类 UInt32 4294967295）。所以“4294967295 全库唯一”仅限 UInt32 类型这个值；不要说“所有 -1 唯一”。

### 7.2 来源（看过/核对过）

- [WGRD Mod Toolkit · units.md §Supply capacity and supply rules](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md)（L114–129：SupplyCapacity = Initial/maximum supply stock；Range (SupplyRange, DefaultSupplyRange)；Priority：supplier priority below recipient；交付/成本公式）
- [WGRD Mod Toolkit · values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)（L12：metres = raw / 74.2857142857）
- [Pijove · Logistics – How logistics work in WG:RD](https://intrepidtoad.com/pijove/articles/Logistics.html)（补给链 FOB > Ship[1X] > Helicopter[2X] > Truck[3X] > 需要补给的兵；Muna[10] 可补 LCU[11]；多补给源叠加；1HP≈50L）
- [ResidentMario/wargame-data README](https://github.com/ResidentMario/wargame-data)（SupplyCapacity；SupplyPriority — the lower the number, the greater the number of other supply units which will draw from this one）
- [百度贴吧 · 战争游戏红龙 V16.08.23 中文版+修改教程](http://c.tieba.baidu.com/p/5304514963)（Id 45/47/50/52 = 油料/修理/弹药/补给互补时每秒消耗；Id 46/48/49/51 = 每秒给受量；Id 53 补给距离 52000/74.2857≈700 m）
- [Steam · Steel Division 2 同引擎 Workshop Q&A](https://steamcommunity.com/app/919640/discussions/0/3338785229798860570/?l=english&ctp=18)（同引擎的 TSupplyModuleDescriptor 写 SupplyDescriptor / SupplyCapacity / DeploymentDuration / WithdrawalDuration / SupplyPriority=-1；旁证字段同名，不是 WGRD 数据）
- 仓库文档：[06-misc.md](../06-misc.md) L198–217、[00-overview.md](../00-overview.md) L85、[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L375、[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) L231–258/L273–289、[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) L238–260/L305–315
- 深档：[TModuleSelector.md](TModuleSelector.md)（L41–51）、[TModuleSelectorFilter.md](TModuleSelectorFilter.md)（L134 #34410）、[TCommandManagerModuleDescriptor.md](TCommandManagerModuleDescriptor.md)（L58–63、L111–113）、[TFuelModuleDescriptor.md](TFuelModuleDescriptor.md)（L168、L203）、[THaloModuleDescriptor.md](THaloModuleDescriptor.md)（L93–102、L263）、[TCompanyUnitModuleDescriptor.md](TCompanyUnitModuleDescriptor.md)（L276–278）、[TIAStratModuleDescriptor.md](TIAStratModuleDescriptor.md)（L118–138、L485–486）
- [rd_mod · DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) L109（Supply → TModuleModernWarfareSupplyDescriptor，92）
- 查过但无官方页面：Eugen 官方 / WGRD wiki 对 `TModuleModernWarfareSupplyDescriptor` 的字段说明；web_search `TModuleModernWarfareSupplyDescriptor`、`SupplyPriority`、`DefaultSupplyRange`、`DeploymentDuration` `WithdrawalDuration` Wargame；rd_mod docs/源码搜 `SupplyPriority|DefaultSupplyRange|SupplyCapacity` 无命中。

## 8. 实验规格（全部 `not_run`，子 Agent 不启动游戏）

| id | 做法 | 预期 / 判据 |
|---|---|---|
| **SUP-T1** capacity-stock | clone Stalwart 的 #35069 + #21562，只把 SupplyCapacity 800→2000 并重接单位；打空一个有高耗弹/油需求的单位，反复补到卡车空 | 初始/最大库存显示 2000，累计可补量约 2.5×；共享 #35069 的另 14 个单位仍 800 |
| **SUP-T2** priority-direction | clone #35069/#21562，priority 33→5；让原版 33 与 clone 5 都半满/空、互相在范围内，看谁给谁补；再设 60 反向；普通作战单位也看 | 5 能补 33（5<33），33 不能补 5；60 连 33 补给车也补不了；普通单位受补不受 priority 影响（按 Toolkit） |
| **SUP-T3** priority-sentinel | 用原版 Trabant01 / HEMTT_E3（#42121）看能否给普通单位补、能否被别的补给车补；clone 后改 0/10/33/100；普通卡车改 4294967295 对比 | 判断 -1 是“不可被补/最高接受/禁止互补/遗留错误”；至少确认仍可向普通单位输出（库存 1000） |
| **SUP-T4** range-shared-vs-clone | A：直接 #21.DefaultSupplyRange 52000→26000（≈350 m），在 300/400/600/800 m 量 cutoff；B：clone #21→R' + clone #35069/#21562 只接一辆 Alvis，R' 改 104000（≈1400 m） | A 全部 92 单位 cutoff ~700→~350 m；B 只有被改的 Alvis ~1400 m，其它仍 ~700 m；确认半径是中心距离还是接触距离 |
| **SUP-T5** halo-vs-rule | 做题 SUP-T4 的规则改射程（不碰 THalo），看 haloSupply 黄圈是否变；再 clone halo 模板 / TCosmeticHaloDesc 只改 DefaultRadius 与 drawer MaxStepCountRadius，看显示与实际谁变 | 预期规则改不改黄圈（独立资产，DefaultRadius=52000），改 halo 不改实际 cutoff；若联动则推翻 |
| **SUP-T6** delivery-rate-and-tick | clone #21，仅把 FuelSupplyBySecond 30→60（Cost 5 不变）；空油 T-34 由该源补，记满油时间与源库存每 0.2 s 下降；再仅 Cost 5→0 | 每 0.2 s maximum 6→12；T-34（550）空满 18.33→9.17 s；Cost→0 时库存不降、时间不变。若时间整体差常数则 tick 假设错 |
| **SUP-T7** four-channels | clone #21 分别只改 HealthSupplyBySecond 0.1→0.2、AmmunitionSupplyBySecond 25→50、SupplySupplyBySecond 50→100；看是否只影响对应通道，以及 Ammo 25 与 TAmmunition.SupplyCost 的换算 | 各通道线性、互不影响；成本按 costRate×0.2×delivered/maximum；记录补 1 发弹/1HP 消耗的库存 |
| **SUP-T8** durations | clone #35069/#21562：A 0.2→2.0（两字段）；B 删两字段；C 给 2 舰 #43489/#43508 补 2.0/删，给 FOB #47203 补/删；观察补给开始/停止延迟、移动/转向、任何计时/UI | 无既有理论；记录哪个动作出现 ~2 s 差；0.2 是否秒、缺省是否 0；若无变化则可能复用 CommandManager 逻辑或纯占位 |
| **SUP-T9** fob-missing-defaults | clone FOB #47203 + #34308：A 加 SupplyPriority=40（或 0）与 0.2/0.2；B 原样；C 卡车 clone 删 SupplyPriority；让舰/机/卡车与 FOB 互为范围 | FOB 缺省是 0、最高、还是不可被补？加字段后 FOB 能否被回充/排到链尾？记录缺省对行为影响 |
| **SUP-T10** add-supply-to-t34 | clone Alvis #35069 + #21562 给 T-34 的 Modules 加 Supply；再 clone 公司 orderable #81174 把 CanSupplyUnit 设 True 并接回；分只加 Supply / 两者都加两组 | 只加 Supply 可能无补给命令或不工作；Supply+CanSupplyUnit 才工作。检验 92/92 对应是否因果 |
| **SUP-T11** remove-supply | clone Alvis，删 Modules['Supply']（保留 Capturable/Label/orderable）；看是否不能补给，以及是否仍可被占领 | 预期不能补给；Capturable 仍在（数据无依赖）。若 Capturable 也失效，记意外 |
| **SUP-T12** multi-supplier | 1/2/4 辆 800 Alvis（或克隆）紧挨一个打空的高耗单位，记每 0.2 s 受补速率与各源库存下降；再做 800+1500 混合 | Pijove 说多源同率叠加（4 辆≈×4）。看是否线性叠加、deficit 是否截断、各源怎么分摊/扣库 |

## 9. 未决问题

1. **`DeploymentDuration` / `WithdrawalDuration` 语义**：是什么行为、单位是否秒、0.2 是否 0.2 s、缺省是否 0？为何两艘补给舰（#43489/#43508）与 FOB（#47203）不写而 15 个陆/空模块写 0.2？是否与 CommandManager 同名字段共用逻辑？（SUP-T8/T9）
2. **`SupplyPriority=4294967295` 的语义**：全库唯一 UInt32 4294967295，只在 #42121；用于 `Unit_Trabant01` 与 `Unit_HEMTT_E3`（alias DEPRECATED、price 801，都异常）。哨兵/禁止互补/最高接受/遗留错误？（SUP-T3）
3. **FOB 缺 `SupplyPriority` 的缺省**（0？最高？不可被补？）和缺两时长的原因；FOB 能否被舰/机/卡车回充？（SUP-T9）
4. **`DefaultSupplyRange` 的 52000 是否真是 700 m 半径**、是中心距离还是接触距离；对空/对海是否同半径？社区只给了 52000/74.2857=700，未实测。
5. **haloSupply 黄圈与 #21 的联动**：两者数值 52000 相同但数据是两套对象；改 #21 后圈是否跟着变？若不变是显示不同步还是另有读取？（SUP-T5）
6. **Toolkit 的 `SupplyRange`**：Build 131544 的 375 类/1,996 属性里没有它；是别的版本字段、其它标题字段，还是隐藏机制？
7. **`SupplyPointCostInCommandPoints`**：只有 #22 写 0.01；它是什么的指挥点成本？是否 TeamAirport 飞机补给？对本类 92 单位无影响（没有本类对象写它）。
8. **公式细节**：cost 里的 delivered/maximum 是逐 tick 还是累计；库存扣减是否浮点逐 tick 取整；`AmmunitionSupplyBySecond`（UInt32 25）与弹药 `SupplyCost`（2–6500）的换算是否 1 点=1 单位；不同弹药实际体验未测。
9. **初始库存**：`SupplyCapacity` 是否真“出生满库/各模式相同”？原版无 Initial 字段。800 卡车从空到满用 #21 的 Supply 50/s = 16 s 是否理论值？
10. **为什么 92/92 的 Supply 单位都带 Capturable、IsSupply、CanSupplyUnit**：作者约定还是引擎硬需求？只加 Supply 槽够不够？（SUP-T10/T11）
11. **priority 比较**：严格 < 还是 <=？按数值还是硬编码类别（FOB 天然最上）？是相对顺序还是绝对门槛（30 vs 60 与 30 vs 31）？（SUP-T2/T3）
12. **多源叠加**：是否 ×N、每源是否独立扣库、deficit 是否按序截断（Pijove 说 ×4 更快）？（SUP-T12）
13. **60 秒未开火才能补给**（社区 Steam 指南摘要）：是否属实、是否本类字段控制（本类无此字段）、是否适用于 92 个单位？
14. 单位加权容量均值 5406.52 被 23 个 FOB ×16000 拉高；是否还有基于价格的隐藏产能倍率（社区按 points 平衡）未验证。

## 附录 A：18 个模块 × 单位名单（id + name，回库）

- **34815** (500, 34, 7): Unit_AMX_PRVR_NL #18685, Unit_MTLBVM #19506, Unit_SAMIL_50_supply_SA #19787, Unit_Terra_865BM_KPI #20001, Unit_Toyota_Type_73 #20012, Unit_Unimog_Cargo_ANZ #20114, Unit_Unimog_Cargo_DK #20115
- **35069** (800, 33, 15): Unit_Alvis_Stalwart #18726, Unit_Amfibiebil_101 #18729, Unit_DAF4440_Cargo_NL #18961, Unit_FAP_2026A #18982, Unit_KM250_cargo_ROK #19193, Unit_M35_Cargo #19410, Unit_M621_Cargo #19456, Unit_Rio #19755, Unit_SA_150 #19792, Unit_SX250_cargo #19832, Unit_Star_266 #19880, Unit_Ural_375D_cargo #20117, Unit_VLRA_650 #20137, Unit_ZIL_130_NK #20191, Unit_can_M35_Cargo #20217
- **35916** (1750, 31, 5): Unit_CAN_HLVW #18871, Unit_Kolos #19210, Unit_MAN_Kat1_6x6 #19488, Unit_MC3_Cargo_ANZ #19495, Unit_T813 #19980
- **36575** (2400, 30, 5): Unit_FAP_2832A #18983, Unit_HEMTT #19075, Unit_Oshkosh #19609, Unit_T815_Kolos #19981, Unit_T815_RDA #19982
- **36580** (1750, 30, 1): Unit_FIAT_6602_ITA #18984
- **37445** (1100, 33, 1): Unit_Iveco_ACM80_Cargo_ITA #19141
- **39367** (1100, 32, 4): Unit_MD_Jupiter_cargo #19497, Unit_P93_Scania #19612, Unit_Ural_4320 #20118, Unit_dan_MD_Jupiter_cargo #20241
- **40901** (2400, 33, 1): Unit_SAMIL_100_SA #19785
- **42121** (1000, 4294967295, 2): Unit_Trabant01 #20015, Unit_HEMTT_E3 #113400
- **43489** (10000, 11, 1): Unit_LCU1610 #20270
- **43508** (15000, 10, 1): Unit_Muna #20272
- **43748** (1000, 24, 6): Unit_AB204B_Cargo_NL #20300, Unit_Hkp_4A #20386, Unit_KV_107IIA_JAP #20391, Unit_MI_4_CZ_LOG #20453, Unit_MI_4_HQ_NK #20455, Unit_SA_330L_Puma #20505
- **43901** (1500, 23, 9): Unit_AS332_NOR #20322, Unit_AS532_Cougar_NL #20325, Unit_Chinook_HC1 #20365, Unit_HT40_Teretni #20383, Unit_MI_8P_KPI #20461, Unit_MI_8T #20462, Unit_MI_8T_LSK #20469, Unit_RFA_CH53G #20492, Unit_Yasur #20546
- **44082** (2500, 22, 5): Unit_CH147 #20353, Unit_CH47_Cargo_ANZ #20357, Unit_CH47_Super_Chinook #20360, Unit_CH_47C_Supply_ITA #20363, Unit_H47J_JAP #20372
- **44126** (3700, 21, 4): Unit_CH53 #20361, Unit_Mi_6 #20477, Unit_Mi_6_CHI #20478, Unit_Mi_6_POL #20479
- **44454** (6000, 20, 1): Unit_MI26 #20419
- **44895** (3700, 24, 1): Unit_SA_321_Superfrelon_SA #20501
- **47203** (16000, 未写, 23): Building_FOB_ANZ #20835, CAN #20836, CHINE #20837, CZ #20838, DK #20839, FIN #20840, FR #20841, HOL #20842, ISR #20843, ITA #20844, JAP #20845, NK #20846, NOR #20847, OTAN #20848, POL #20849, RDA #20850, RFA #20851, ROK #20852, SA #20853, SWE #20854, UK #20855, Varsovie #20856, YUG #20857（全名 `Building_FOB_*`）

---

*档案完。所有数据回库自 `data/ndf/everything.ndfbin`（Build 131544）；所有测试均为 not_run；静态逆向仅只读分析、未启动游戏。*
