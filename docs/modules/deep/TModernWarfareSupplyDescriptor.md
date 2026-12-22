# TModernWarfareSupplyDescriptor 深度档案（现代战争补给描述符 · 四通道速率 / 成本 / 默认射程）

> 状态：**needs_test**（数据回库重算=确定；字段语义由 Toolkit 公式 + 贴吧 Id 映射 + Pijove 实测 + TK3600/Steam 互证；运行期公式、缺省值、CP 成本未实测；全部 `tests` = **not_run**）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，1,578,004 B，SHA-256 `6b829a65…c2c8`；375 类 / 1,996 属性 / 126,019 对象），本轮回库重算。  
> 标本：`#21` ← `Unit_Alvis_Stalwart #18726` → selector `#21562` → 模块 `#35069`；`#22` ← TeamAirport `#114247` ← `#114244` ← `#114243`。反例：`Unit_T34_85M #19914`（无 Supply 槽、295 对象前向闭包 0 命中）。  
> 机器可读版：[TModernWarfareSupplyDescriptor.json](../../../data/modules/deep/TModernWarfareSupplyDescriptor.json) · 作者 deep-mwsupplyrule · 2026-12-22

## 1. 一句话 & 对象拓扑

**一句话**：`TModernWarfareSupplyDescriptor` 是补给规则的**叶对象**（不能挂进单位）——**#21 是 18 个 Supply 模块 / 92 个普通补给单位共用的规则**（Fuel 30/s 耗 5、Health 0.1/s 耗 5、Ammo 25/s 耗 25、Supply 互补 50/s 耗 50、DefaultSupplyRange 52000 ≈ 700 m）；**#22 是固定翼 TeamAirport 专用规则**（Fuel 80/s 耗 ≈1e-5、Health 0.03/s 耗 5、Ammo 35/s 耗 35、SupplyPointCostInCommandPoints 0.01）。

```text
普通补给（18 个模块、18 个 selector、92 个单位）
Unit_Alvis_Stalwart #18726 (TUniteAuSolDescriptor)
└ Modules["Supply"] (index 14) → TModuleSelector #21562
      Default → TModuleModernWarfareSupplyDescriptor #35069  (SupplyCapacity 800.0, SupplyPriority 33)
          SupplyDescriptor → TModernWarfareSupplyDescriptor #21   ★ 9/10 fields
Building_FOB_ANZ #20835 → Modules["Supply"] → #34308 → #47203 (16000.0) → #21  (23 个 FOB 共用)

固定翼 / 团队机场（全库唯一 1 条链）
TUniteDescriptorConstantes #114243
└ TeamUnitDescriptor → TModularUnitDescriptor #114244 (WargameTeamUnitDescriptor, WorldIndex 2)
      Modules[0] "TeamAirportModule" → TModernWarfareTeamAirportModuleDescriptor #114247
          SupplyDescriptor → TModernWarfareSupplyDescriptor #22   ★ 7/10 fields
```

- **对象本身**：class_id=9，2 个实例（#21 offset 2881、#22 offset 2997），10 个声明属性（prop id 45–54，全是标量），**0 条 ObjectReference 出边**。两对象 `top=True`，无 `ClassNameForDebug` / `_ShortDatabaseName`、无其它字段。无 ControllerName、无 selector、无 `unit.Modules` 直挂。
- **直接入边 19 条**：#21 ← 18 个 `TModuleModernWarfareSupplyDescriptor.SupplyDescriptor`（18/18 全指它）；#22 ← 1 个 `TModernWarfareTeamAirportModuleDescriptor #114247.SupplyDescriptor`（1/1）。全库只有这两个类声明 `SupplyDescriptor`。
- **间接覆盖**：#21 → 18 模块 ↔ 18 个 TModuleSelector ↔ **92 个单位**（69 `TUniteAuSolDescriptor` + 23 `TUniteDescriptor`；41 补给车 + 26 补给直升机 + 2 补给舰 + 23 FOB）。#22 只到 TeamAirport 4 对象链（#22 → #114247 → #114244 → #114243）。
- **T-34 不可达**：`Unit_T34_85M #19914` 的 295 对象前向闭包含 0 个本类/TeamAirport 对象；25 条 Modules 键里没有 `Supply`。

## 2. 两个实例全表

| object | 角色 | offset | 字段数 | 缺的字段（10 个声明中） | 直接入边 |
|---:|---|---:|---:|---|---:|
| **#21** | 普通单位补给规则（18 模块 / 92 单位共用） | 2881 | 9/10 | SupplyPointCostInCommandPoints | 18 个 Supply 模块 |
| **#22** | 固定翼 / TeamAirport 补给规则（#114247 单引） | 2997 | 7/10 | SupplySupplyBySecond、SupplySupplyCostBySecond、DefaultSupplyRange | 1 个 TeamAirport 模块 |

**字段矩阵（#21 = normal units，`#22` = planes / TeamAirport）**

| 字段（prop id） | 类型 | #21 | #22 | 填充 |
|---|---|---:|---:|---:|
| FuelSupplyBySecond (46) | Float32 | 30.0 | 80.0 | 2/2 |
| FuelSupplyCostBySecond (45) | Float32 | 5.0 | 9.999999747378752e-06 | 2/2 |
| HealthSupplyBySecond (48) | Float32 | 0.10000000149011612 | 0.029999999329447746 | 2/2 |
| HealthSupplyCostBySecond (47) | Float32 | 5.0 | 5.0 | 2/2 |
| AmmunitionSupplyBySecond (49) | UInt32 | 25 | 35 | 2/2 |
| AmmunitionSupplyCostBySecond (50) | UInt32 | 25 | 35 | 2/2 |
| SupplySupplyBySecond (51) | Float32 | 50.0 | —（未写） | 1/2 |
| SupplySupplyCostBySecond (52) | Float32 | 50.0 | —（未写） | 1/2 |
| DefaultSupplyRange (53) | Float32 | 52000.0（700 m） | —（未写） | 1/2 |
| SupplyPointCostInCommandPoints (54) | Float32 | —（未写） | 0.009999999776482582 | 1/2 |

— = 该对象未写此字段，**不是 0**。六通道字段 2/2、四个仅单实例字段 1/2；合计 16/20 格。字段序列化顺序也按声明顺序（45→54 里的前一半成本/后一半输出交错）。

## 3. 10 个字段全解

| 字段（prop id） | 类型 / 填充 | 含义（单位） | 典型值 #21 / #22 | 改法 / 坑 |
|---|---|---|---|---|
| **FuelSupplyBySecond** (46) | Float32 / 2/2 | 满额交付时每秒向受补单位补充的燃油量。普通单位规则 #21 = 30/s；固定翼 TeamAirport 规则 #22 = 80/s。（单位：fuel / s（与 FuelCapacity 同单位；社区口径 L/s）） | #21 30.0；#22 80.0（2.667×）。每 0.2 s tick 满额最多 6 L / 16 L。 | 按秒填，不按 tick。只加它（不一起加 FuelSupplyCostBySecond）→ 补油更快且每升油更便宜；要等比例保持每升成本就把两个字段同乘。只改一台需 clone #21→R'，再让该单位模块的 SupplyDescriptor 指向 R'（见 how_to_use）。 |
| **FuelSupplyCostBySecond** (45) | Float32 / 2/2 | 满额交付时每秒从补给方的 SupplyCapacity 扣掉的补给库存。它不是『每升燃油的价格』（那是 cost/delivery 的比值），也不是受补方的耗油。（单位：补给库存 / s（L/s）） | #21 5.0 → 5/30 = 0.1667 L 补给/L 燃油；#22 9.999999747378752e-06 → 1.25e-7 L/L，近似免费。 | 越小越经用（贴吧 Id 45『油料补给每秒消耗量，越小越好』）。按 Toolkit 公式，受补方缺额小时 cost 会按 delivered/maximum 少扣。改 0 是否=不耗库存/无限补给未实测。 |
| **HealthSupplyBySecond** (48) | Float32 / 2/2 | 满额交付时每秒修复的 HP（受补单位生命值）。（单位：HP / s） | #21 0.10000000149011612（Float32 的 0.1）→ 10 s/HP；#22 0.029999999329447746（=0.03）→ 33.33 s/HP。Pijove 实测固定翼 1 HP≈33 s，与 #22 吻合。 | 0.1→0.2 即 5 s/HP；若 HealthSupplyCostBySecond 仍 5，则每 HP 补给由 50 L→25 L。只改一台要 clone #21 给该单位独享。 |
| **HealthSupplyCostBySecond** (47) | Float32 / 2/2 | 满额修理时每秒扣补给方库存的补给量。#21 与 #22 都是 5.0。（单位：补给库存 / s（L/s）） | #21 5.0 → 5/0.1 = 50 L/HP（Pijove：9 HP 花 451 L → ≈50 L/HP，吻合）；#22 5.0 → 5/0.03 ≈ 166.7 L/HP。 | 只改它不改 HealthSupplyBySecond → 修理时间不变，只改每个 HP 的补给价；5→2.5 即 25 L/HP。它和输出字段成对调才保每单位成本不变。 |
| **AmmunitionSupplyBySecond** (49) | UInt32 / 2/2 | 满额交付时每秒交付的弹药补给点数；每发弹按 TAmmunition.SupplyCost 折算为可装填的发数。1 点 = 1 L 补给（社区口径）。（单位：弹药补给点 / s（≈L/s）） | #21 25（每 0.2 s 5）；#22 35（Pijove 实测固定翼 35 L/s）。补多少发还取决于 TAmmunition.SupplyCost（本 Build 1,930 个值域 2–6500，T-34 为 15/15/20）。Pijove 的实测回推口径：小武器≈1 L/发、主炮 10+、ATGM 75–243；与字段值域的换算口径未实测。 | UInt32，只能写整数（不能 25.5）。加它=补弹更快；每发弹的总补给成本由 TAmmunition.SupplyCost 决定。只想提速不改每点价格时，把 AmmunitionSupplyCostBySecond 一起同乘。小值（如 1，每 tick 0.2）如何取整未测。 |
| **AmmunitionSupplyCostBySecond** (50) | UInt32 / 2/2 | 满额补弹时每秒扣补给方 SupplyCapacity 的补给量。（单位：补给库存 / s（L/s）） | #21 25；#22 35。两个对象的 Ammo 输出都=成本 → 1 点弹药补给点 = 1 L 补给（1:1）。 | 贴吧 Id 50『弹药补给每秒消耗量』；越小越省。不要把 49/50 对调；想更省弹就降低 50（如 25→12），不要改 49。 |
| **SupplySupplyBySecond** (51) | Float32 / 1/2（仅 #21） | 补给单位之间互补的『补给』通道：满额时每秒向另一个补给单位库存转移多少补给。优先级方向（Toolkit：供方 priority < 受方）决定谁补谁。不是给普通作战单位补油/修血/补弹的速率。（单位：补给 / s（L/s）） | #21 50.0（每 0.2 s 10；800 容量空→满理论 16 s）；#22 未写。 | 只 #21 写。50→100 让补给链内部转移快一倍；若 Cost 仍 50，则每转移 1 L 的库存成本减半。贴吧 Id 51 是『补给单位互相补给时每秒输出量』。 |
| **SupplySupplyCostBySecond** (52) | Float32 / 1/2（仅 #21） | 补给单位互补时满额每秒从供方扣的补给库存；与 SupplySupplyBySecond 相等=1:1 无损耗转移。（单位：补给库存 / s（L/s）） | #21 50.0；#22 未写。 | 贴吧 Id 52『补给单位互相补给时每秒消耗量』。改小→更省；改大→有损耗。只把 52 改成 25 → 供方 1 L 可补受方 2 L（若公式如 Toolkit）。 |
| **DefaultSupplyRange** (53) | Float32 / 1/2（仅 #21） | 普通补给单位的默认补给距离（供方→受方）。Toolkit 说它是可被 unit 自己的 SupplyRange 覆盖的默认值；本 Build 375 类 / 1,996 属性名里没有 SupplyRange，故这是唯一实际距离字段。（单位：raw 距离；米 = raw / 74.2857142857） | #21 52000.0 → 700.0 m（贴吧：Id 53 是所有补给单位的补给距离，52000/74.285≈700）。#22 未写（固定翼 EVAC 回场整备，不靠范围）。 | 米→raw ×74.2857142857（或 ×520/7）；700 m=52000，1400 m=104000。改 #21 = 18 模块/92 单位一起改射程；只改一台需 clone。THalo 黄圈的 DefaultRadius 也是 52000 但属独立对象，可能不随动（未测）。 |
| **SupplyPointCostInCommandPoints** (54) | Float32 / 1/2（仅 #22） | 直译『每补给点在指挥点里的成本』；只有 TeamAirport #22 写 0.01。WGRD 语境的 CommandPoints 通常指部署点/收入（EXE 另有 CommandPointResource、TModernWarfareCommandPointGenerationHelper）。没有任何文档/实测说明它是每点、每秒还是每次整备，或是否真被消费。（单位：待定（名字：指挥点 / 补给点）） | #22 0.009999999776482582（=0.01）；#21 未写。若按『每补给点』推演：35 点/s → 0.35 CP/s，但这是未证实的算术。 | 别猜。要验证就 clone #22（全库唯一引用链）后改 0/1，观察整备时 CP 有无变化（TMWSD-09）。对 92 个普通补给单位无影响（#21 不写该字段）。 |

> 贴吧字段映射（V16.08.23 修改教程，搜索摘要）：**Id 45、47、50、52 = 油料 / 修理 / 弹药 / 补给单位互补的每秒消耗量（越小越好）；Id 46、48、49、51 = 以上四种补给的每秒输出量（越大越好）；Id 53 = 所有补给单位的补给距离**。Id 54（`SupplyPointCostInCommandPoints`）不在该教程里。

## 4. 速率 / 成本 / 射程的算法 & 换算

### 4.1 Toolkit 的 0.2 s 公式（`units.md` L123–129）

```text
maximum   = deliveryRate * 0.2 * gameMultiplier
delivered = min(maximum, recipientDeficit)
cost      = costRate * 0.2 * gameMultiplier * delivered / maximum
```

即：**成本字段不是固定每秒扣，而是按本次交付占满额的比例扣**。缺口小时交付少、成本也按比例少。gameMultiplier 取 1 做下面示例；0.2 s tick 与 multiplier 是本仓库未实测的 Toolkit 断言。

### 4.2 #21（普通单位）的每 tick 数

| 通道 | 每秒输出 | 每秒成本（满额） | 每 0.2 s 输出 / 成本（满额） | 折合 |
|---|---:|---:|---:|---|
| Fuel | 30.0 L | 5.0 L | 6.0 / 1.0 | 5/30 = 0.1667 L 补给 / L 燃油 |
| Health | 0.1 HP | 5.0 L | 0.02 HP / 1.0 | **50 L/HP**（10 s/HP） |
| Ammunition | 25 点 | 25 L | 5 / 5 | 1:1（还须除以 TAmmunition.SupplyCost 换发数） |
| Supply | 50.0 L | 50.0 L | 10.0 / 10.0 | 1:1（补给单位互相互补） |

### 4.3 #22（固定翼 TeamAirport）的每 tick 数

| 通道 | 每秒输出 | 每秒成本（满额） | 每 0.2 s 输出 / 成本（满额） | 折合 |
|---|---:|---:|---:|---|
| Fuel | 80.0 L | 9.9999997e-06 L | 16.0 / 2e-06 | 1.25e-7 L 补给 / L 燃油 ≈ 免费 |
| Health | 0.03 HP | 5.0 L | 0.006 HP / 1.0 | 166.7 L/HP（33.33 s/HP） |
| Ammunition | 35 点 | 35 L | 7 / 7 | 1:1；Pijove 实测整备 35 L/s |
| Supply | — 未写 | — 未写 | — | 该通道不用于 #22 |
| SupplyPointCostInCommandPoints | 0.01（全对象） | — | — | 语义未知（见 §10） |

### 4.4 三方对账

- **Pijove 实测**：固定翼 EVAC 整备 35 L/s（4000 L 需 113 s、2000 L 需 57 s）；1 HP ≈ 33 s；地面 1 HP ≈ 50 L（9 HP 花 451 L）。→ #22 的 `AmmunitionSupplyBySecond=35`、`HealthSupplyBySecond=0.03`（1/0.03=33.33）与 #21 的 `HealthSupplyCostBySecond/HealthSupplyBySecond=5/0.1=50` 全部吻合。
- **贴吧**：Id 45/47/50/52 成本、46/48/49/51 输出；Id 53 距离（52000/74.285≈700 m）→ 与本 Build prop id 一一对上。
- **TK3600 / Steam**：`Tmodernwarfaresupplydescriptor 21: normal units 22: planes`；Steam WARNO 论坛回忆 WGRD 有 21=land、22=air 两个实例。

### 4.5 射程换算

`米 = raw ÷ 74.2857142857`（= raw × 7/520，Toolkit `values-and-ownership.md` L12）。**DefaultSupplyRange 52000 → 700.0 m**；要 1400 m 写 104000。仅 #21 写它；#22 缺写，固定翼是 EVAC 回场整备、不靠范围（Pijove）。同值的 `TCapturableModuleDescriptor.RadiusCapture`、THalo 的 `haloSupply`/`DefaultRadius` 都是独立对象。

## 5. 引用与覆盖、共享

### 5.1 引用拓扑（全库递归 ObjectReference 扫描）

- **出边 0**：本类没有 ObjectReference 字段。
- **入边 19**：18 条来自 `TModuleModernWarfareSupplyDescriptor.SupplyDescriptor` → #21（模块 id 见附录）；1 条来自 `TModernWarfareTeamAirportModuleDescriptor #114247.SupplyDescriptor` → #22。没有第三条链。
- **多 hop 路径**：
  - `Unit_Alvis_Stalwart #18726` → `Modules['Supply']` → selector `#21562` → module `#35069` → **#21**。
  - `Building_FOB_ANZ #20835` → `Modules['Supply']` → selector `#34308` → module `#47203` → **#21**（23 个 FOB 全共用）。
  - `TUniteDescriptorConstantes #114243.TeamUnitDescriptor` → `TModularUnitDescriptor #114244.Modules[0] 'TeamAirportModule'` → `#114247` → **#22**。
- **反向闭包**：#21 = **995 个对象 / 18 类**（TWargameNationDeck 547、TLimitationPerUnit 267、TUniteAuSolDescriptor 69、TUniteDescriptor 23、TModuleModernWarfareSupplyDescriptor 18、TModuleSelector 18、TShowRoomNdfDeckPack 15、TUnitSpawnInfos 13、TEugBListPBaseClass 11、TShowRoomNdfDeck 6、其余 8 类各 1），#22 = **4 个对象 / 4 类**（#22、#114247、#114244、#114243）。
- **T-34**：#19914 前向闭包 295 对象，与 {21,22,114244} 交集为空；T-34 没有 Supply 槽，无法挂本类。

### 5.2 #21 的共享：18 模块 → 92 单位

- 单位拆解：**69 `TUniteAuSolDescriptor` + 23 `TUniteDescriptor` = 41 补给车 + 26 补给直升机 + 2 补给舰 + 23 FOB**。
- units-per-module 直方图：`1:7、2:1、4:2、5:3、6:1、7:1、9:1、15:1、23:1`（7 个独用、11 个共享、85/92 单位走共享模块）。selector 的共享与模块完全一致（1:1）。
- 全库 18 个模块全部被用；没有任何单位直挂本类；`TModuleSelector` 的 18 个 Default 与 18 个模块一一对应。

### 5.3 #22 的共享：全库 1 条链

#22 只被 `TModernWarfareTeamAirportModuleDescriptor #114247` 引用；#114247 是 `TModularUnitDescriptor #114244` 的 `Modules[0]`（槽名 `TeamAirportModule`）；#114244 由 `TUniteDescriptorConstantes #114243.TeamUnitDescriptor` 指向。#114243 是 top-level 且 0 条入边（常量根）。改 #22 的影响面 = 这条 4 对象链（推测=固定翼整备）。不改 92 个普通补给单位。

## 6. 怎么改

### 6.1 全局改 #21（影响 92 个单位）

直接改 `#21` 的标量（如 `DefaultSupplyRange 52000→104000` 或 `FuelSupplyBySecond 30→60`）会同时作用于 **18 个模块 / 92 个单位**（含 41 车、26 直、2 舰、23 FOB）。这是“全库普通补给规则”的全局改动，通常只在做总 overhaul 时用；**只改一台单位不要这么干**。

### 6.2 只改一台单位（clone 三件套）

1. clone `TModernWarfareSupplyDescriptor #21` → `R'`（复制全部 9 个字段；新增/删字段另说）；
2. clone 该单位的 `TModuleModernWarfareSupplyDescriptor`（如 `#35069`）→ `F'`，把 `F'.SupplyDescriptor` 从 `#21` 改指 `R'`；
3. clone 它的 selector（如 `#21562`）→ `S'`（保留 `ControllerName='ModernWarfareSupplyController'`、`Selection=[#34410]`），`S'.Default → F'`；
4. 把 `unit.Modules['Supply']` 那一条 map 的 value 从旧 selector 改为 `S'`；
5. 再改 `R'` 的速率/成本/射程。

**只 clone 模块不改 `SupplyDescriptor`** → 仍指 #21，白改；**只换 selector 不改 `Default`** → 仍指原模块；**只 clone 模块但共享它的 15/23 个单位** → 它们都仍共用一个对象，要么都变，要么要按单位 clone 模块+selector。

### 6.3 只改固定翼规则 #22

直接改 `#22` 的 7 个标量即可：全库只有 `#114247` 一条入边、`#114244.Modules[0]` 一条入边（无 selector）。可改 `FuelSupplyBySecond 80`、`HealthSupplyBySecond 0.03`、`AmmunitionSupplyBySecond 35`、`HealthSupplyCostBySecond 5`、`AmmunitionSupplyCostBySecond 35`、`FuelSupplyCostBySecond 1e-5`、`SupplyPointCostInCommandPoints 0.01`；**不要**把普通单位的 30/0.1/25 直接抄来覆盖。

### 6.4 字段调法（保平衡）

- 所有 `*BySecond` 都是**每秒**值。只改输出 → 更快但每单位补给更省；把输出和成本同乘 → 只变快、每单位成本不变；只改成本 → 时间不变、只变价格。
- 成本字段（Id 45/47/50/52）越大扣库存越快（越不经用），输出字段越大越快。**不要把两串对调**。
- Ammo 输出和成本是 **UInt32**（整数）；其它都是 Float32。Ammo 输出/成本 1:1（`25/25`、`35/35`），实际发数还要除以每发弹的 `TAmmunition.SupplyCost`（2–6500）。
- 射程只写 `#21.DefaultSupplyRange`：米×74.2857142857；700 m=52000，1400 m=104000。`#22` 无射程字段。
- **缺字段不要乱补**：#21 没有 `SupplyPointCostInCommandPoints`；#22 没有 `SupplySupplyBySecond` / `SupplySupplyCostBySecond` / `DefaultSupplyRange`。缺字段 ≠ 0，引擎 fallback 未知。

### 6.5 `/unit` 编辑器现状

`data/editor/project.json` 与 `core/deep_clone.CLONE_CLASSES` 都不含 `TModernWarfareSupplyDescriptor`，它的对象也不是任何 `unit.Modules` 槽的 value——**不要在“添加模块”里找它**。请在 Supply 模块的 `SupplyDescriptor` 引用处（或 TeamAirport 模块的 `SupplyDescriptor`）进入，或用 NDF 工具直接改标量。

## 7. 坑 & 纠偏

1. 不能挂：本类无 ControllerName、无 selector、0 个单位直挂；它是 SupplyDescriptor 指向的规则叶对象。单位侧入口是 unit.Modules['Supply'] → TModuleSelector → TModuleModernWarfareSupplyDescriptor → SupplyDescriptor → 本类。
2. 18/18 都指 #21：原地改 #21 一处就会改 92 个单位（41 车 + 26 直 + 2 舰 + 23 FOB）的四通道和射程。只改一台必须克隆 #21 + 模块 + selector 三件并逐级重指。
3. 不要和 TModuleModernWarfareSupplyDescriptor 混：类名只差 Module。前者的 6 个字段是 ControllerName / SupplyCapacity / SupplyDescriptor / SupplyPriority / DeploymentDuration / WithdrawalDuration；本类 10 个字段是速率/成本/DefaultSupplyRange/CP 成本。搜索 'TModernWarfareSupply' 会同时出现两个类。
4. 两个实例不是同一回事：#21=普通单位（18 模块/92 单位），#22=固定翼 TeamAirport（#114247 单引）。TK3600 原文『21: normal units 22: planes』；Pijove 固定翼 35 L/s、33 s/HP 对上 #22；不要拿 #21 的值覆盖 #22。
5. 成本 4 个字段方向容易反：Id 45/47/50/52（*CostBySecond）是每秒消耗量（越小越经用），Id 46/48/49/51 是每秒输出量（越大越快）。只加输出不加成本=更快且更省；同倍放大输出+成本=只提速不改每单位成本。
6. 不是每 tick 的数：所有 *BySecond 按秒。0.2 s 结算请用 maximum=rate×0.2×mult；#21 每 tick 6/0.02/5/10。不要直接把 30 当每 tick 值或把 0.2 秒除两次。
7. 字段类型：AmmunitionSupplyBySecond / AmmunitionSupplyCostBySecond 是 UInt32（整数）；其余 8 个 Float32。Float32 读数有 IEEE754 尾巴（0.1→0.10000000149011612、0.03→0.029999999329447746、1e-5→9.999999747378752e-06、0.01→0.009999999776482582）；不要以为是精确小数。
8. #21 没写 SupplyPointCostInCommandPoints；#22 没写 SupplySupplyBySecond / SupplySupplyCostBySecond / DefaultSupplyRange。字段未写不是 0，也不能假定引擎回退到某个数；要补/删请先在副本实验。
9. DefaultSupplyRange 只有 #21 写（1/2）。#22 没写，固定翼不是靠范围补给，而是 EVAC 回场整备（Pijove）。不要给 #22 补 52000 当射程；也不要在本 Build 里找名为 'SupplyRange' 的字段（0 个声明，只有 DefaultSupplyRange）。
10. 距离换算是 raw ÷74.2857142857（×7/520）。52000=700 m，不是 52 km，也不是 52000 m。1400 m 写 104000。
11. 52000 多处同值：TCapturableModuleDescriptor.RadiusCapture=52000、THalo 链 haloSupply / DefaultRadius=52000；它们是独立对象。改 #21.DefaultSupplyRange 不会自动改占领半径，黄圈是否联动未测。
12. SupplySupplyBySecond / SupplySupplyCostBySecond 是『补给单位互相补给』通道（补给库存→另一个补给单位库存），不是给普通单位回血/补油/补弹；那些用 Fuel / Health / Ammunition 通道。
13. HealthSupplyBySecond 不是『每 50 L』：50 L/HP 是 5/0.1 推出来的。把 0.1→0.2（Cost 仍 5）会变成 25 L/HP；要保 50 L/HP 得同时把 HealthSupplyCostBySecond ×2。
14. SupplyPointCostInCommandPoints 只有 #22 一处 0.01，语义不明（每补给点？每秒？每次整备？）。EXE 有 CommandPointResource / TModernWarfareCommandPointGenerationHelper / EarnCommandPoints 等字符串，但没找到字段消费的说明。不要当已证实的票价。
15. #22 的 Health/Ammo/Fuel 与 #21 不同：Health 0.03（33.3 s/HP）、Ammo 35（Pijove 实测 35 L/s）、Fuel 80/s（2.67×）且成本≈0（1.25e-7 L 补给/L 燃油）；不要照抄 #21 的 0.1 / 25 / 30 / 5。
16. Toolkit 说 Range（SupplyRange, DefaultSupplyRange）positive unit range overrides the default——本 Build 375 类 / 1,996 属性名里没有 SupplyRange（0），只有 DefaultSupplyRange（1 个对象）；别造 SupplyRange 字段。
17. 没有 /unit 模块条目：data/editor/project.json 与 core/deep_clone.CLONE_CLASSES 都不含 TModernWarfareSupplyDescriptor；不要在『添加模块』里找它。请经 Supply / TeamAirport 模块的 SupplyDescriptor 引用或 NDF 工具编辑。
18. 两对象 top=True、无 ClassNameForDebug / _ShortDatabaseName；不要补调试名。top-level 不等于全局入口：它们仍有 19 条直接入边。
19. 『22=planes』里 planes 只指固定翼：26 架补给直升机走 #21 的 18 个模块/92 个单位（它们有 Supply 槽）。别把所有航空器都算进 #22。

## 8. 证据 & 来源

### 8.1 回库证据（本轮重算）

- 数据：data/ndf/everything.ndfbin（Build 131544，1,578,004 B，SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8）375 类 / 1,996 属性 / 126,019 对象；TModernWarfareSupplyDescriptor 仅 2 实例（class_id=9）：#21 offset 2881、#22 offset 2997；两者 top=True，无 ClassNameForDebug / _ShortDatabaseName，无其它字段。
- 声明（property id 45–54，共 10 个，全是标量）：45 FuelSupplyCostBySecond Float32；46 FuelSupplyBySecond Float32；47 HealthSupplyCostBySecond Float32；48 HealthSupplyBySecond Float32；49 AmmunitionSupplyBySecond UInt32；50 AmmunitionSupplyCostBySecond UInt32；51 SupplySupplyBySecond Float32；52 SupplySupplyCostBySecond Float32；53 DefaultSupplyRange Float32；54 SupplyPointCostInCommandPoints Float32。
- 字段填充：45–50 六个通道字段 2/2；51 SupplySupplyBySecond、52 SupplySupplyCostBySecond、53 DefaultSupplyRange、54 SupplyPointCostInCommandPoints 各 1/2。合计 16/20 格；按对象 9/10（#21）与 7/10（#22）。
- #21 的 9 个字段（对象内序列化顺序）：FuelSupplyCostBySecond=5.0，FuelSupplyBySecond=30.0，HealthSupplyCostBySecond=5.0，HealthSupplyBySecond=0.10000000149011612，AmmunitionSupplyBySecond=25，AmmunitionSupplyCostBySecond=25，SupplySupplyBySecond=50.0，SupplySupplyCostBySecond=50.0，DefaultSupplyRange=52000.0；未写 SupplyPointCostInCommandPoints。
- #22 的 7 个字段：FuelSupplyCostBySecond=9.999999747378752e-06，FuelSupplyBySecond=80.0，HealthSupplyCostBySecond=5.0，HealthSupplyBySecond=0.029999999329447746，AmmunitionSupplyBySecond=35，AmmunitionSupplyCostBySecond=35，SupplyPointCostInCommandPoints=0.009999999776482582；未写 SupplySupplyBySecond、SupplySupplyCostBySecond、DefaultSupplyRange。
- 直接入边（递归扫全库 T_LIST / T_MAPLIST / T_MAP 中 ObjectReference）：#21 恰 18 条，全部来自 TModuleModernWarfareSupplyDescriptor.SupplyDescriptor（34815, 35069, 35916, 36575, 36580, 37445, 39367, 40901, 42121, 43489, 43508, 43748, 43901, 44082, 44126, 44454, 44895, 47203）；#22 恰 1 条，来自 TModernWarfareTeamAirportModuleDescriptor #114247.SupplyDescriptor。两对象 ObjectReference 出边 0 条。
- 全库只有 2 个类声明 SupplyDescriptor：TModuleModernWarfareSupplyDescriptor（18 个对象）与 TModernWarfareTeamAirportModuleDescriptor（1 个对象）；前者 18/18→#21、后者 1/1→#22。没有第三种 SupplyDescriptor 拥有者。
- 18 个 Supply 模块分别被 18 个 TModuleSelector（21278, 21562, 22437, 23157, 23163, 24148, 26151, 27865, 29158, 30587, 30607, 30850, 31003, 31185, 31229, 31557, 31998, 34308）的 Default 引用；这 18 个 selector 经 Modules['Supply'] 被 92 个不同单位引用 = 69 TUniteAuSolDescriptor + 23 TUniteDescriptor（41 补给车 + 26 补给直升机 + 2 补给舰 + 23 FOB）。units-per-module 直方图 1:7、2:1、4:2、5:3、6:1、7:1、9:1、15:1、23:1；top：#47203 23 FOB、#35069 15、#43901 9、#34815 7、#43748 6。
- TeamAirport 链：#114243 TUniteDescriptorConstantes.TeamUnitDescriptor → #114244 TModularUnitDescriptor（_ShortDatabaseName='WargameTeamUnitDescriptor'，WorldIndex=2，8 个 Modules 直挂）→ Modules[0] key='TeamAirportModule' → #114247 TModernWarfareTeamAirportModuleDescriptor（ControllerName='TeamAirportController'）→ SupplyDescriptor→#22。反向闭包 #22 仅 4 个对象（#22、#114247、#114244、#114243）；#114243 是 top、0 条 NDF 入边。
- 反向闭包 #21 = 995 个对象 / 18 类：TWargameNationDeck 547、TLimitationPerUnit 267、TUniteAuSolDescriptor 69、TUniteDescriptor 23、TModuleModernWarfareSupplyDescriptor 18、TModuleSelector 18、TShowRoomNdfDeckPack 15、TUnitSpawnInfos 13、TEugBListPBaseClass 11、TShowRoomNdfDeck 6，另 8 类各 1（含 TModernWarfareSupplyDescriptor 自身、TAllUnits、TWargameDecks 等）。即 92 单位 + 卡组/限制/展示层。
- T-34 反例：Unit_T34_85M #19914 的 295 对象前向闭包不含 #21 / #22 / #114244（0 条路径）；25 个 Modules 键无 Supply，公司 orderable 无 CanSupplyUnit。普通作战单位（例如 T-34）只用 Fuel/弹药等被补通道，不挂规则对象。
- 样本：Unit_Alvis_Stalwart #18726 → Modules['Supply']（索引 14）→ TModuleSelector #21562（ControllerName='ModernWarfareSupplyController'，Selection=[#34410]，Default→#35069）→ TModuleModernWarfareSupplyDescriptor #35069（ControllerName='ModernWarfareSupplyController'，SupplyCapacity=800.0，SupplyPriority=33，DeploymentDuration=WithdrawalDuration=0.20000000298023224，SupplyDescriptor→#21），15 单位共用。FOB 样本 Building_FOB_ANZ #20835 → selector #34308 → 模块 #47203（16000）→ #21，23 个 Building_FOB_* 共用。
- 公式/换算（社区文档）：WGRD Mod Toolkit units.md L114–129：SupplyCapacity=Initial and maximum supply stock；Range（SupplyRange, DefaultSupplyRange）positive unit range overrides the default；Priority requires supplier priority below recipient；0.2 s tick：maximum = deliveryRate * 0.2 * gameMultiplier；delivered = min(maximum, recipientDeficit)；cost = costRate * 0.2 * gameMultiplier * delivered / maximum。values-and-ownership.md L12：metres = raw / 74.2857142857。
- 数值自洽（按 Toolkit 公式，gameMultiplier 取 1）：#21 每 0.2 s 满额 Fuel 6 / Health 0.02 / Ammo 5 / Supply 10，满额耗库存 1 / 1 / 5 / 10；折合 Fuel 5/30=0.1667 L 补给/L 燃油、Health 5/0.1=50 L/HP（Pijove 实测 9 HP 花 451 L → ≈50 L/HP）、Ammo 1:1、Supply 1:1。射程 52000 → 700.0 m。
- 社区实测对表（Pijove, 2021）：固定翼 EVAC 整备 35 L/s（4000 L 需 113 s、2000 L 需 57 s），1 HP≈33 s；#22 的 AmmunitionSupplyBySecond=35（=Cost 35）与 HealthSupplyBySecond=0.03（1/0.03=33.33 s）吻合，FuelSupplyBySecond=80。
- 社区字段映射（百度贴吧 V16.08.23 修改教程，搜索摘要）：『Id 45、47、50、52 分别是油料补给、修理、弹药补给、补给单位互相补给时 每秒消耗量（越小越好）；Id 46、48、49、51 是以上四种补给的每秒补给输出量（越大越好）』；另一楼 http://c.tieba.baidu.com/p/5304514963?pid=119749880992 摘要：『Id 53 是所有补给单位的补给距离，52000/74.285...（520/7）就是游戏内的距离』。两段与本 Build 的 prop id 一一对上。
- 社区角色标识：TK3600 速查表原文 'Tmodernwarfaresupplydescriptor 21: normal units 22: planes'；Steam WARNO Modding 讨论回复『In Wargame: Red Dragon, there are two separate instances describing supply modules for land and air units; they are located in everything.bin, TModernWarfareSupplyDescriptor, where instance 21 for land units and instance 22 for air units.』（以 search 摘要读取；Steam 页直接 fetch 超时）。
- EXE 只读字符串（data/orig/WarGame3.exe.orig）：offset 22826916 起为 TModernWarfareSupplyDescriptor 后紧跟 10 个字段名（顺序与 NDF prop 顺序一致，至 22827176 的 SupplyPointCostInCommandPoints）；RTTI 见 TModernWarfareSupplyInfo@ModernWarfareSupplyUpdater、TSupplyType、TModernWarfareSupplyUpdaterService（28227652–28228947）、TDeferredFunctionCallWithParams<TObjectId,TSupplyType,bool>（29005264）；TeamAirport 的 TModernWarfareTeamAirportModuleDescriptor / TModernWarfareTeamAirportModule / TModernWarfareLogicTeamAirportModuleData（28250048 起）与 'TeamAirportController'（22699312）。说明本类由 ModernWarfareSupplyUpdater 的 supply service 消费、TeamAirport 有对应运行期模块；未找到可读出 CP 成本语义的字段串（字段名全库仅 22827176 一处）。
- 归档元数据：archive/shelved/bigmek_data/schema/component_audit.json → TModernWarfareSupplyDescriptor count=2、sample_ids [21,22]、10 props 全 translated、0 documented，zh labels（燃料补给/燃料补给消耗/…/默认补给射程/补给消耗指挥）；editor_property_map.json → units_using=92、clone_policy=clone；archive/shelved/projects/editor/zh_labels.json 同。均为 UI/统计元数据，不是行为证据。
- 交叉核对：docs/modules/deep/TModuleModernWarfareSupplyDescriptor.json 的 supply_rule_21 / supply_rule_22、18 模块、18 selector、92 单位、9/7 字段与本轮回算一致；TModularUnitDescriptor.md L41/L87/L175/L251 的 #22→#114247→#114244→#114243 与此一致；TFuelModuleDescriptor.md L168/L203 的 #21 30/5 与 #22 80/~1e-5 一致；旧浅档 docs/modules/06-misc.md L198–217 的 #21/#22 值一致；docs/modules/06-misc.md L215 亦指『要改流速/射程必须克隆共用规则 #21』。

### 8.2 EXE 只读旁证

- data/orig/WarGame3.exe.orig offset 22826916：TModernWarfareSupplyDescriptor 后紧跟 FuelSupplyCostBySecond, FuelSupplyBySecond, HealthSupplyCostBySecond, HealthSupplyBySecond, AmmunitionSupplyBySecond, AmmunitionSupplyCostBySecond, SupplySupplyBySecond, SupplySupplyCostBySecond, DefaultSupplyRange, SupplyPointCostInCommandPoints。10 个字段名与 NDF 声明完全一致、顺序一致。
- 同 EXE RTTI/字符串：TModernWarfareSupplyDescriptor@IA@Eugen@@（28227596 附近）、TModernWarfareSupplyInfo@ModernWarfareSupplyUpdater@IA@Eugen@@、TSupplyType、TModernWarfareSupplyUpdaterService（28228840 附近）、带 TObjectId/TSupplyType/bool 的 deferred call（29005264）。→ 运行期有 supply updater service 按 supply type 更新补给；只说明存在消费链，不证明具体字段的数学。
- TeamAirport：28250048 起 TModernWarfareTeamAirportModuleDescriptor、TModernWarfareTeamAirportModule、TModernWarfareLogicTeamAirportModuleData；22699312 附近有 TeamAirportController（字符串表，其它 controller 名也在同一区）。→ TeamAirport 是真实模块/控制器，且其 descriptor 只有 ControllerName+SupplyDescriptor 两个字段。
- SupplyPointCostInCommandPoints 在 EXE 只作为类字段名出现（22827176 一处）；CommandPoint 相关串另有 CommandPointResource、EarnCommandPointsWithSeveralUnitsOnCommandZone、TimeBeforeEarningCommandPoints、TModernWarfareCommandPointGenerationHelper。没有可读出的直接消费函数/默认值。
- 结论：EXE 静态只读证据支持『10 字段集合与顺序』以及『运行期存在 ModernWarfareSupplyUpdater 与 TeamAirport』，但不足以单凭字符串确定 SupplyPointCostInCommandPoints 的算法或缺失字段的默认值。

### 8.3 来源（看过 / 核对过）

- docs/modules/DEEP_PLAN.md §2（深度档案字段与验收标准）
- data/reports/schema_reference.json → TModernWarfareSupplyDescriptor（objects=2；10 props；六字段 2/2，四字段 1/2）；同 → TModuleModernWarfareSupplyDescriptor（18）与 TModernWarfareTeamAirportModuleDescriptor（1）
- data/ndf/everything.ndfbin（Build 131544，1,578,004 B，SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8）逐类/逐引用全量只读重算（core/ndf.py + core/ndf_explore.py Model；%TEMP% 脚本未写库）
- docs/UNIT_SCHEMA.md:466（TModernWarfareSupplyDescriptor 2 实例 / 10 属性）；:375（TModuleModernWarfareSupplyDescriptor 18/6）；:573（TeamAirport 1/2）
- docs/modules/06-misc.md:198–217（旧浅层 TModule 档，列 #21/#22 值；L215 说改速率/射程必须 clone #21）
- docs/modules/deep/TModuleModernWarfareSupplyDescriptor.json（supply_rule_21 / supply_rule_22 全值；coverage / sharing / evidence）与 docs/modules/deep/TModuleModernWarfareSupplyDescriptor.md:119–155, 239
- docs/modules/deep/TModularUnitDescriptor.md:41,87–88,175,251（#114243→#114244→#114247→#22；#22 全库仅 1 条入边）
- docs/modules/deep/TAttacheAeroportModuleDescriptor.md:108–109（TeamAirport；TK3600：21=normal units，22=planes）
- docs/modules/deep/TFuelModuleDescriptor.md:168,203（#21 30/5 与 #22 80/~1e-5；92 个 Supply 单位）
- docs/modules/deep/TCommandManagerModuleDescriptor.md:63,111（DeploymentDuration/WithdrawalDuration 同名只在两处；旁证不是本类语义）
- docs/modules/deep/TModuleSelector.md:51 / TModuleSelectorFilter.md:134（18 个 Supply selector 全用 #34410）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md:114–129（SupplyCapacity / Range / Priority / delivery-cost 公式）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md:12（metres = raw / 74.2857142857）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md:109（Supply → TModuleModernWarfareSupplyDescriptor，92）
- https://intrepidtoad.com/pijove/articles/Logistics.html（Pijove《Logistics – How logistics work in WG:RD》, 2021：1 HP≈50 L；固定翼整备 35 L/s、1 HP≈33 s；补给优先级链；多源叠加）
- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（TK3600 速查表：'Tmodernwarfaresupplydescriptor 21: normal units 22: planes'）
- https://steamcommunity.com/app/1611600/discussions/1/3812910027107183908/（Steam WARNO Modding『How to mod Airplane supply rate?』：WGRD 两个实例 21=land / 22=air；页面直接 fetch 超时，以搜索摘要为据）
- http://c.tieba.baidu.com/p/5304514963（百度贴吧《战争游戏红龙-V16.08.23中文版+修改教程》搜索摘要：Id 45/47/50/52=消耗、Id 46/48/49/51=输出；pid=119749880992 楼：Id 53=补给距离 52000/74.285≈700 m；直接 fetch 返回 403，以搜索摘要为据）
- archive/shelved/bigmek_data/schema/component_audit.json & editor_property_map.json & archive/shelved/projects/editor/zh_labels.json（count 2、sample_ids [21,22]、10 props、zh_label、units_using 92）
- data/orig/WarGame3.exe.orig 只读字符串扫描（offset 22826916 字段名区；28227596–28228947 supply updater RTTI；28250048 TeamAirport RTTI；22699312 TeamAirportController）
- 查过但无官方字段页：Eugen 官方 / WGRD wiki 没有 TModernWarfareSupplyDescriptor 的字段说明；web_search 查过 TModernWarfareSupplyDescriptor、SupplyPointCostInCommandPoints、DefaultSupplyRange、SupplySupplyBySecond、'21=normal units'、'22=planes'、WGRD supply mechanics、plane resupply 35 L/s 等关键词（SupplyPointCostInCommandPoints 无任何独立命中）；grep 全仓库后只有 schema / 元数据 / 上述引用；rd_mod docs 搜 supply 只有 DATA_MODEL 的 92 行与零散玩法笔记，无字段文档。

## 9. 实验规格（全部 `not_run`，子 Agent 不启动游戏）

| id | 做法 | 预期 / 判据 |
|---|---|---|
| **TMWSD-01** | 不改 NDF，#21 四通道基线：常规遭遇战用 Unit_Alvis_Stalwart #18726（#35069，800）分别给空油、受伤、空弹的 T-34 #19914 与另一辆空补给车补；录屏/回放计时并读 Alvis 库存。 | not_run（子 Agent 不启动游戏）。预期 Fuel 30/s（0.2 s 6）、Health 0.1 HP/s（10 s/HP，0.02/tick）、Ammo 25 点/s（5/tick）、Supply 50/s（10/tick）；Alvis 800 库存按满额消耗 5/1/5/10 总计 16 s 耗完。若整体差常数，先查 0.2 s tick / gameMultiplier 假设。 |
| **TMWSD-02** | cost 与 output 的缩放：clone #21 → R1（FuelSupplyBySecond 30→60，FuelSupplyCostBySecond 仍 5），另 R2（60 与 10），各接一辆 clone Alvis；记录空→满时间与 Alvis 库存下降，对比 TMWSD-01。 | not_run。预期 R1：满油时间减半（550 L: 18.33→9.17 s）、每秒仍扣 5 → 每 L 燃油成本由 0.1667→0.0833 L；R2：时间减半、每秒扣 10 → 每 L 成本不变。验证『只加输出会更省，两个同乘才只提速』。 |
| **TMWSD-03** | 只改 Health：clone #21 → R'，HealthSupplyBySecond 0.1→0.2（Cost 仍 5），用一份受伤单位的回血时间/库存花费对比原版；再做 Cost 5→2.5、BySecond 0.1 的另一组。 | not_run。预期 0.1→0.2 后 1 HP 由 10 s→5 s，满额 5 L/s 不变 → 50→25 L/HP；Cost 2.5 组：10 s/HP，25 L/HP。Fuel/Ammo/Supply 三通道不变。 |
| **TMWSD-04** | Ammo 通道：clone #21，AmmunitionSupplyBySecond 25→50（Cost 仍 25）；用 T-34（三弹药 SupplyCost 15/15/20）打空后补弹，记录补满耗时与库存下降。再设 26 或 1，观察 UInt32/0.2 s 取整；并对比不同 SupplyCost 的两件武器。 | not_run。预期速度约 ×2（耗时半；库存总花费仍=各发 SupplyCost 之和）；每发弹的时间由 TAmmunition.SupplyCost 决定。低值/非整数 tick 下的 ammo 点数是否被取整或累计未定。 |
| **TMWSD-05** | SupplySupply 通道：clone #21，SupplySupplyBySecond 50→100（Cost 仍 50），用优先级的供方给空补给车/直升机充库存并计时；再做 BySecond+Cost 同乘 100（仍 1:1）与 Cost 25（2:1）。同时看普通 T-34 的补油/补弹/回血是否变化。 | not_run。预期 50→100 时补给车互补 800 从 16 s→8 s，每秒耗 50→每 L 成本减半；同乘组不变；Cost 25 组每 L 供方库存可转 2 L。普通作战单位的 Fuel/Health/Ammo 通道不受 51/52 影响。 |
| **TMWSD-06** | DefaultSupplyRange：A) 直接 #21.DefaultSupplyRange 52000→26000（350 m），在 300/400/600/800 m 量受补 cutoff（T-34 与补给车各一）；B) clone #21→R'，只给一辆 clone Alvis 用 104000（1400 m），其余仍 #21；C) 记录是以中心距还是边界距、是否对直升机/舰/FOB 同半径。 | not_run。预期 A 所有 #21 受方 700→350 m；B 只该 Alvis 1400 m；C 若为边界距则不同大小单位的 cutoff 不同。若只测到 700 m 不变，说明 DefaultSupplyRange 不按预期被读取。 |
| **TMWSD-07** | 共享域实锤：直接改 #21 的 FuelSupplyBySecond 30→60（不 clone），分别用车辆（Unit_Alvis_Stalwart #18726）、补给直升机（#43901 组，如 Unit_AS332_NOR）、补给舰（Unit_Muna #20272）、FOB（Building_FOB_ANZ #20835）测补油速度；再看一架固定翼的整备时间是否不变。 | not_run。预期四个 #21 持有者全部翻倍（证明 18 模块/92 单位共享），固定翼仍按 #22 的 80/s 不受影响；若某类不变，需检查它是否真用 #21。 |
| **TMWSD-08** | #22 固定翼通道：clone #22（或直接改，#114247 是唯一引用）① AmmunitionSupplyBySecond 35→70，炸完 EVAC 记 2000 L 需时；② HealthSupplyBySecond 0.03→0.06，掉 5 HP 后 EVAC 记整备时间；③ FuelSupplyBySecond 80→160。分开只造一种缺额（只耗弹/只掉血/只耗油）以避免叠加。 | not_run。预期原版 2000 L 需 ≈57 s、1 HP≈33.3 s 与 Pijove 实测吻合；改后对应部分时间减半；普通地面/直升机（#21）不变。Pijove: Time = AmmoUsed + FuelNeeded + DamageTaken，需分通道隔离。 |
| **TMWSD-09** | SupplyPointCostInCommandPoints：记录一次固定翼 EVAC 整备前/中/后的指挥点（部署点）收入或点数；把 #22 的 0.01 改 0、1、10 再重复；同时看整备时长是否变。若常规遭遇战无效果，改在 Army General/战役模式做（本字段可能与战役指挥点相关）。 | not_run。要看它到底扣不扣 CP、是每补给点还是每次/每秒、扣的是哪个池子；如果改 0/10 都没任何变化，则本 Build 的常规对战中它可能是死字段或只在特定模式使用。 |
| **TMWSD-10** | 缺字段默认值：A) 给 #22 补 DefaultSupplyRange=52000 或 104000，看固定翼整备是否出现范围/延迟变化；B) 给 #22 补 SupplySupplyBySecond=50、Cost=50，看固定翼是否能与补给单位互补；C) 从 #21 删掉 DefaultSupplyRange，量补给距离是否变成某默认/0/失效。 | not_run。预期 A/B 无变化（固定翼没有这些通道）；C 若无距离/无法补给说明字段必须存在，若仍 700 m 说明有引擎 fallback。可给引擎缺省值提供直接证据。 |
| **TMWSD-11** | 换规则验证 #22 的消费方：把 #114247.SupplyDescriptor 从 #22 改指 #21（或 clone 一个 R'），固定翼 EVAC 后用 #21 的 25 L/s 与 0.1 HP/s 速率；另把 #21 的 AmmunitionSupplyBySecond 改 25→50 看固定翼是否受影响（预期不）。 | not_run。预期换指后固定翼整备速率变成地面值（弹药 25 L/s、1 HP 10 s），证明 #22 确由 TeamAirport #114247 读取；#21 的改动不碰固定翼。 |
| **TMWSD-12** | 逐 tick / 缺额比例成本：clone #21，FuelSupplyCostBySecond 保持 5；给 T-34 只留很小燃油缺额（如 1 L）在 #21 供方旁补，量 0.2 s tick 后 Alvis 库存下降；再按 1/2/6/30 L 不同缺额对比；另把 cost 改 0 看库存是否不减。 | not_run。Toolkit 公式预测缺额 1 L 时 cost=0.2×5×(1/6)=0.1667 L（按 delivered/maximum 缩放），不是固定 1 L；总补给结束后所花补给应≈缺额×5/30。若 cost 改 0 后库存不动且单位能补满，说明 0 可作为免费/无限。 |

## 10. 未决问题

1. 最高优先：SupplyPointCostInCommandPoints 到底算什么？只有 #22 写 0.01（1/2），字段名直译『每补给点的指挥点成本』；它是每 1 点补给（L）、每秒、还是每次整备收 0.01 CP？扣的是对战的部署点/收入还是 Army General 的指挥点？#21 不写该字段——缺省=0 还是不适用？没找到任何官方/社区/引擎字段消费的说明（EXE 只有 CommandPointResource、TModernWarfareCommandPointGenerationHelper 等字符串）。
2. 为什么 #22 缺 DefaultSupplyRange 与 SupplySupplyBySecond/CostBySecond：是固定翼不适用（EVAC 回场不靠范围、也不会给别的补给单位补充），还是引擎有默认（0 或其它）？给 #22 补上这些字段有没有副作用？（TMWSD-10）
3. #22 的 FuelSupplyCostBySecond≈1e-5 是『免费』的意图吗？Pijove 说固定翼整备 no cost to your logistical resources, except time；但 Health Cost=5、Ammo Cost=35 仍在。TeamAirport 的整备是否有独立的 supply 池/只受时间限制？这三个成本在固定翼上实际扣什么？（Pijove 说 rearm 免费，数据却有成本，二者需要动态解释。）
4. 『22=planes』的 planes 是否仅限固定翼？26 架补给直升机走 #21 的 18 个模块/92 个单位（含 2 艘补给舰、23 FOB）；是否所有用 #21 的直升机也按 #21 的 30/0.1/25/50，而固定翼只走 #22？需要用改 #22 / 改 #21 的对照实验确认（TMWSD-08/11）。
5. Toolkit 的 gameMultiplier 是什么（遭遇战/战役/难度/模式?）；0.2 s tick 是 Toolkit 的断言，本仓库未实测。若 tick 不是 0.2 s 或 multiplier≠1，所有每 tick 数字要按比例重算。
6. cost 的 delivered/maximum 是逐 tick 还是累计；每 tick 是否逐通道独立结算；补给方库存的取整/扣减方式（Float32 库存，无 UI 小数）；AmmunitionSupplyBySecond 是 UInt32 而公式可出小数，引擎如何把弹药点折算为整数发/是否累计到下一 tick（TAmmunition.SupplyCost 2–6500）？
7. DefaultSupplyRange 52000 是半径还是直径、按中心距离还是边界距离？是否对 92 个单位（含 26 直升机、2 舰、23 FOB）一视同仁？是否也作用于直升机给直升机补？贴吧只说『所有补给单位的补给距离』，未实测。
8. 缺失的 DefaultSupplyRange 是否会 fallback 到某个全局默认（如 52000）？从 #21 删除 DefaultSupplyRange 会怎样（变成 0/无法补给，还是仍 52000）？（TMWSD-10）
9. THalo 黄圈的 DefaultRadius=52000 与 #21.DefaultSupplyRange 数值相同，但数据上没有引用边、是独立的 TCosmeticHaloDesc 对象；改 #21 的射程后黄圈会不会自动跟着变？（TMWSD-06 / 既有 SUP-T5）
10. SupplySupplyBySecond 是否只对『受方也是补给单位』生效？供受双方是否各读自己模块的 SupplyDescriptor（目前都 #21 所以看不出）？若某台补给单位 modules 改用另一个规则对象，互补速率跟供方还是受方？
11. #21 的 SupplyCapacity（在模块上，800/16000 等）与 50/s 的 Supply 通道：800 L 从空到满理论上 16 s（50/s）——是否准确、补给单位是否初始满库、是否受进入/离开范围的时间影响？这是模块侧字段，但通道速率归本类。
12. 为什么 Build 131544 里恰好只有这两个 TModernWarfareSupplyDescriptor？TModernWarfareSupplyInfo / ModernWarfareSupplyUpdater / TSupplyType 的 RTTI 表明运行期有供给更新服务，但没找到从 EXE 直接引用这两个对象的路径；它们是纯数据驱动还是另有硬编码入口？
13. 『SupplyPoint』在这个字段名里的确切单位是什么？是否就是社区说的 L（logistical supply points），还是另一套『补给点』（如每点=1/SupplyCapacity 的归一化值）？
14. Pijove 的按类弹药补给成本（小武器≈1、主炮 10+、ATGM 75–243）与 TAmmunition.SupplyCost 字段值域 2–6500（其中没有 1）口径对不上：是 Pijove 的回推算法/计量单位不同，还是每发弹药实际补给消耗还受别的字段（如武器/挂载组合）影响？需实测每发弹的真实 L 消耗与 SupplyCost 的换算。

## 附录 A：18 个 Supply 模块 × 共享明细（全部 `SupplyDescriptor → #21`）

| module | selector | 单位数 | SupplyCapacity | SupplyPriority | 角色 | 示例单位 |
|---:|---:|---:|---:|---|---|---|
| 47203 | 34308 | 23 | 16000.0 | — | fob | Building_FOB_ANZ, Building_FOB_CAN, Building_FOB_CHINE |
| 35069 | 21562 | 15 | 800.0 | 33 | truck | Unit_Alvis_Stalwart, Unit_Amfibiebil_101, Unit_DAF4440_Cargo_NL |
| 43901 | 31003 | 9 | 1500.0 | 23 | helicopter | Unit_AS332_NOR, Unit_AS532_Cougar_NL, Unit_Chinook_HC1 |
| 34815 | 21278 | 7 | 500.0 | 34 | truck | Unit_AMX_PRVR_NL, Unit_MTLBVM, Unit_SAMIL_50_supply_SA |
| 43748 | 30850 | 6 | 1000.0 | 24 | helicopter | Unit_AB204B_Cargo_NL, Unit_Hkp_4A, Unit_KV_107IIA_JAP |
| 35916 | 22437 | 5 | 1750.0 | 31 | truck | Unit_CAN_HLVW, Unit_Kolos, Unit_MAN_Kat1_6x6 |
| 36575 | 23157 | 5 | 2400.0 | 30 | truck | Unit_FAP_2832A, Unit_HEMTT, Unit_Oshkosh |
| 44082 | 31185 | 5 | 2500.0 | 22 | helicopter | Unit_CH147, Unit_CH47_Cargo_ANZ, Unit_CH47_Super_Chinook |
| 39367 | 26151 | 4 | 1100.0 | 32 | truck | Unit_MD_Jupiter_cargo, Unit_P93_Scania, Unit_Ural_4320 |
| 44126 | 31229 | 4 | 3700.0 | 21 | helicopter | Unit_CH53, Unit_Mi_6, Unit_Mi_6_CHI |
| 42121 | 29158 | 2 | 1000.0 | 4294967295 | truck | Unit_Trabant01, Unit_HEMTT_E3 |
| 36580 | 23163 | 1 | 1750.0 | 30 | truck | Unit_FIAT_6602_ITA |
| 37445 | 24148 | 1 | 1100.0 | 33 | truck | Unit_Iveco_ACM80_Cargo_ITA |
| 40901 | 27865 | 1 | 2400.0 | 33 | truck | Unit_SAMIL_100_SA |
| 43489 | 30587 | 1 | 10000.0 | 11 | ship | Unit_LCU1610 |
| 43508 | 30607 | 1 | 15000.0 | 10 | ship | Unit_Muna |
| 44454 | 31557 | 1 | 6000.0 | 20 | helicopter | Unit_MI26 |
| 44895 | 31998 | 1 | 3700.0 | 24 | helicopter | Unit_SA_321_Superfrelon_SA |

## 附录 B：对象字段原始读数

```text
#21 (9 fields, offset 2881, top=True)
FuelSupplyCostBySecond = 5.0
FuelSupplyBySecond = 30.0
HealthSupplyCostBySecond = 5.0
HealthSupplyBySecond = 0.10000000149011612
AmmunitionSupplyBySecond = 25
AmmunitionSupplyCostBySecond = 25
SupplySupplyBySecond = 50.0
SupplySupplyCostBySecond = 50.0
DefaultSupplyRange = 52000.0

#22 (7 fields, offset 2997, top=True)
FuelSupplyCostBySecond = 9.999999747378752e-06
FuelSupplyBySecond = 80.0
HealthSupplyCostBySecond = 5.0
HealthSupplyBySecond = 0.029999999329447746
AmmunitionSupplyBySecond = 35
AmmunitionSupplyCostBySecond = 35
SupplyPointCostInCommandPoints = 0.009999999776482582
```

## 附录 C：关键对象 / 模块 id 速查

- 本类：#21（普通规则）、#22（TeamAirport 规则）。
- 18 个 Supply 模块：#34815, #35069, #35916, #36575, #36580, #37445, #39367, #40901, #42121, #43489, #43508, #43748, #43901, #44082, #44126, #44454, #44895, #47203。
- 18 个 selector：#21278, #21562, #22437, #23157, #23163, #24148, #26151, #27865, #29158, #30587, #30607, #30850, #31003, #31185, #31229, #31557, #31998, #34308。
- TeamAirport 链：#114243 TUniteDescriptorConstantes → #114244 TModularUnitDescriptor → #114247 TModernWarfareTeamAirportModuleDescriptor → #22。
- 样本单位：Unit_Alvis_Stalwart #18726（#35069/#21562）、Building_FOB_ANZ #20835（#47203/#34308）、T-34 #19914（无 Supply）。

---

*档案完。所有数据回库自 `data/ndf/everything.ndfbin`（Build 131544）；所有测试均为 not_run；静态逆向仅只读分析、未启动游戏。*

