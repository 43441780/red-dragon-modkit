# TCriticalEffect_EvacuateAirplane · 致命伤·撤离飞机（深度档案）

> 状态 **needs_test**（class_id 152 / 2 实例 / 2 个声明属性 / 全部取值 / 2 条直接入边 / 279 架两路覆盖 / T-34 不在链 = 本轮回库复核确定；“立即强制撤离”有社区 + Fandom + EXE 静态三方证据；**Roll 均匀 d10、Apply 订单的精确语义、撤离后状态 = 未实测**）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）；EXE 基准：`WarGame3.exe`（Build 131544，30,103,040 B，只读静态分析，未启动游戏）。  
> 机器可读版：[TCriticalEffect_EvacuateAirplane.json](../../../data/modules/deep/TCriticalEffect_EvacuateAirplane.json) · 作者 deep-evacuateairplane · 复核 deep-evacuateairplane-b · 2026-12-22

## 1. 一句话 & 在链上的位置

**固定翼专属的“涡轮失效 → 立即强制撤离”暴击叶子效果。** 它只挂在全 279 架固定翼共用的 `TCriticalEffectModuleDescriptor #45192`（`CriticalEffectModule_Airplane`）方向表里：侧击 `EffectsOnSides[1] #56829 {7:9}`、后击 `EffectsOnRear[2] #56833 {8:9}`，两条 `Token` 都是 `Turbine failure`（59119659438339）。抽中它不扣血、不给期限，而是让飞机进入撤离（evac ordered）。

```text
Unit_A10_Thunderbolt_II #20557  (TUniteAuSolDescriptor, UnitMovingType=6)
 ├─ Modules["CriticModule"] → TModuleSelector #32296
 │     Default → TCriticalEffectModuleDescriptor #45192  CriticalEffectModule_Airplane
 │       ├─ EffectsOnSides[1] #56829  TCriticalEffect_EvacuateAirplane  {7:9}  "Turbine failure"
 │       └─ EffectsOnRear[2]  #56833  TCriticalEffect_EvacuateAirplane  {8:9}  "Turbine failure"
 └─ Modules["MouvementHandler"] → TModuleSelector #32303
       Default → TMouvementHandlerAirplaneDescriptor #45200
         └─ CriticalEffectModule → #45192（同一张表，第二路入边）
```

- **全库仅 2 个实例**（`class_id = 152`）；375 类里没有第二个 Evacuate 相关类。两个对象都只写 `Roll` 与 `Token` 两个属性（2/2 填充）。
- **0 条出边**：`Roll`（`Map<Int32,Int32>`）与 `Token`（`LocalisationHash`）都不是 `ObjectReference`。所有关系都是 CE 列表 → 本类实例。
- **只被一张 CE 的两个槽直接引用**：`#56829 → #45192.EffectsOnSides[1]`、`#56833 → #45192.EffectsOnRear[2]`，各恰 1 条入边；无跨 CE / 跨列表共享。
- **表级共享**：这张 CE 被 **279 / 2,204** 个单位使用（全部 `UnitMovingType=6`，Factory 7=264、12=15），且 279/279 的 CriticModule 链与 MouvementHandler 链都落到 `#45192`（0 mismatch）。
- **T-34 无关**：T-34 的 CE `#34437`（`CriticalEffectModule_Chenilles`，774 单位）里没有本类。全库只有固定翼 CE 有 EvacuateAirplane。
- **Roll 是区间不是概率**：`{7:9}` / `{8:9}`。若按均匀 d10 读，给定该方向暴击，侧 7–9 = **30%**、后 8–9 = **20%**；正面 0%（`EffectsOnFront` 无本类）。

## 2. 声明属性（2/2，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 2/2 | 在 CE 方向表里被抽中的数字区间 | `#56829 {7:9}`、`#56833 {8:9}`；2/2 在 `Bounds {1:10}` 内，lo < hi；不是概率小数。改区间要避开同向邻项。见 §2.1 |
| **`Token`** | `LocalisationHash` | 2/2 | 暴击提示的 UI 文案哈希 | 2/2 都是 `59119659438339` → en `Turbine failure`（fr `Panne turbine`、ru `Отказ турбины`）。只影响文案（强推测）。见 §2.2 |

### 2.1 `Roll`：区间不是概率

- 2/2 均为单对 `Map<Int32,Int32>`：`#56829 {7:9}`、`#56833 {8:9}`；两者都满足 `1 ≤ lo ≤ hi ≤ 10`，闭区间。
- **读法（强推测，同 CE 档案）**：暴击确定后在该方向表上掷一个 1–10 的整数，`lo ≤ n ≤ hi` 即抽中本条。若 d10 均匀：侧 3/10 = **30%**、后 2/10 = **20%**（条件于“该方向已经发生一次暴击”）。
- **不是概率小数、不是权重**：`{7:9}` 不能写成 `0.3`（类型会错）。掷骰范围来自 CE 的 `Bounds {1:10}`，不在本类。
- **同向无重叠**：Sides 为 `LoseFuel 2–6 / EvacuateAirplane 7–9 / AddDamages 10–10`，空 `1`；Rear 为 `ReduceIdentification 2–4 / LoseFuel 5–7 / EvacuateAirplane 8–9 / AddDamages 10–10`，空 `1`。`#56829` 与 `#56833` 各自所在的方向表里没有第二个效果吃同一 Roll。
- 空档 = 无效果、同 Roll = 全生效还是择一，均是强推测/未知，未实测（EV-T2、EV-T3、EV-T6）。原版没有 EvacuateAirplane 同 Roll 重叠样本。
- 两个实例的 Roll 不同，所以本类的 **参数签名 = 2 个**（Token 同哈希）。

### 2.2 `Token`：`Turbine failure`，但哈希要认清

| Token（en） | 哈希 | 本类次数 | fr / ru | 说明 |
|---|---:|---:|---|---|
| **`Turbine failure`** | **59119659438339** | **2** | Panne turbine / Отказ турбины | `#56829`、`#56833` 共用；**本类用的哈希** |
| `Turbine failure` | 59119659438217 | 0（对照） | Panne turbine / Отказ турбины | 直升机 CE `#43694` 的 `LoseFuel #55611`；**同文不同哈希、不同机制** |

- 解码自游戏 `us` 字典（325 个 `.dic` / 11,992 键）；fr/ru 各也是 325 个 `.dic` / 11,992 键，同哈希同文。
- 同 CE `#45192` 的邻项文本：`Radar malfunctioning`（59119659438282，`#56824`/`#56831`）、`Kerosene leak`（59119659438337，`#56826`/`#56828`/`#56832`）、`HUD failure`（59119659438338，`#56827`）、`Critical incendiary`（59119659438340，`#56830`/`#56834`）。`#56825 LimitVision` 没有 Token。
- **Token 只当文案读**：同为 `Turbine failure`，直升机 `#55611` 却是 `LoseFuel`（`LossRatio 1.0`、无 TimeOut，靠燃油清零坠毁）；本类没有燃油字段。
- `schema_reference.json` 的 `Roll` `samples: ["None"]` 是 Map 标量采样显示的问题，不代表缺值——回库两对象都填了 `Roll`。

### 2.3 未声明的属性（别照别的 TCriticalEffect 补）

本类**不声明**：`TimeOut`、`Multiplier`、`Damages`、`LossRatio`、`Limitation`、`MaxRange`。这些是 CE 同表邻项的字段（例如 `LimitVision.MaxRange=6000`、`LimitPrecision.Limitation=0.05`、`LoseFuel.LossRatio=0.5`、`AddDamages.Damages=2.0`）。给本类写这些属性 NDF 校验不过，引擎也不读：EXE 的 slot 14 直接返回 0.0、slot 13 返回 false（§7.2）。

## 3. 2 个实例全表（全量回库）

| id | CE（简称） | 方向[idx] | Roll | 宽 | Token（en / hash） | TimeOut | 覆盖单位 |
|---:|---|---|---|---:|---|---|---:|
| **56829** | `#45192` Airplane | `EffectsOnSides[1]` | 7–9 | 3 | Turbine failure / 59119659438339 | — | 279 |
| **56833** | `#45192` Airplane | `EffectsOnRear[2]` | 8–9 | 2 | Turbine failure / 59119659438339 | — | 279 |

- 对象只写 `Roll`、`Token`；无 `_ShortDatabaseName`、无 `ClassNameForDebug`，没有第三个属性。
- 方向分布：Front **0** / Sides **1** / Rear **1** / Terrain **0**；CE 只有 `CriticalEffectModule_Airplane` 一张（2 条）。
- 每个对象**恰 1 条直接入边**（来自 #45192 的两个列表槽，见 §5）；无跨 CE / 跨列表共享。也就是说：**对象级不共享，表级 279 架共享**。
- `TimeOut` 一栏的 “—” 是“没有这个属性”，不是“写成 0”。

## 4. CE #45192 全表与 Roll 覆盖

`#45192`：`_ShortDatabaseName='CriticalEffectModule_Airplane'`，`ControllerName='CriticalEffectController'`，`Bounds {1:10}`，`TerrainCriticalEffectTimer 5.0`，**没有 `EffectsFromTerrain` 属性**（不是空列表）。共 11 条效果：Front 4、Sides 3、Rear 4。

| 方向[idx] | id | 类（`TCriticalEffect_*`） | Roll | TimeOut | 其它字段 | Token（en） |
|---|---:|---|---|---:|---|---|
| Front[0] | 56824 | ReduceIdentification | 1–3 | 10 | — | Radar malfunctioning |
| Front[1] | 56825 | LimitVision | 4–5 | 10 | MaxRange 6000.0 | （无） |
| Front[2] | 56826 | LoseFuel | 6–7 | 10 | LossRatio 0.5 | Kerosene leak |
| Front[3] | 56827 | LimitPrecision | 8–10 | 20 | Limitation 0.05 | HUD failure |
| Sides[0] | 56828 | LoseFuel | 2–6 | 10 | LossRatio 0.5 | Kerosene leak |
| **Sides[1]** | **56829** | **EvacuateAirplane** | **7–9** | — | — | **Turbine failure** |
| Sides[2] | 56830 | AddDamages | 10–10 | — | Damages 2.0 | Critical incendiary |
| Rear[0] | 56831 | ReduceIdentification | 2–4 | 10 | — | Radar malfunctioning |
| Rear[1] | 56832 | LoseFuel | 5–7 | 10 | LossRatio 0.5 | Kerosene leak |
| **Rear[2]** | **56833** | **EvacuateAirplane** | **8–9** | — | — | **Turbine failure** |
| Rear[3] | 56834 | AddDamages | 10–10 | — | Damages 2.0 | Critical incendiary |

- 11 条里 7 条是计时型（Front 4 + Sides LoseFuel + Rear RI/LF），4 条是立即型（2 条 EvacuateAirplane + 2 条 AddDamages）；本类的两条正是立即型。没有一条 EvacuateAirplane 在 Front。
- 同表 10:10 的 `AddDamages 2.0`（`Critical incendiary`）才是“额外掉血”的邻项；它的 `TimeOut` 也没有。

| 方向 | Roll 覆盖 | 空档 | EvacuateAirplane 条件概率（若 d10 均匀） | 本类实例 |
|---|---|---|---|---:|
| Front | 1–3 / 4–5 / 6–7 / 8–10 | 无 | 0% | 无 |
| Sides | 2–6 / 7–9 / 10–10 | `1` | 3/10 = **30%** | #56829 |
| Rear | 2–4 / 5–7 / 8–9 / 10–10 | `1` | 2/10 = **20%** | #56833 |

- 以上为“给定该方向已经发生一次暴击”的条件概率。基础暴击概率不在本类：在 `TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability` 等上游（社区手册称每次命中基础约 1%、步兵除外，此处只作背景，未复核）。
- 侧/后方向表的数字 1 空档、多条同 Roll 的优先级都未实测（EV-T2、EV-T6）。

## 5. 引用链与单位覆盖

### 5.1 入边（对全库 126,019 个对象、1996 个属性定义递归扫描）

| 目标 | 入边数 | 来源（唯一） |
|---|---:|---|
| **#56829** | **1** | `TCriticalEffectModuleDescriptor #45192.EffectsOnSides[1]` |
| **#56833** | **1** | `TCriticalEffectModuleDescriptor #45192.EffectsOnRear[2]` |
| #45192（CE） | **280** | 279 × `TMouvementHandlerAirplaneDescriptor.CriticalEffectModule` + 1 × `TModuleSelector #32296.Default` |
| #32296（CriticModule selector） | **279** | 279 × `TUniteAuSolDescriptor.Modules["CriticModule"]` |

- 两个 EvacuateAirplane 对象 **0 条出边**（`Roll`、`Token` 都不是 `ObjectReference`）；无其它 CE / selector / 单位直挂；全库无孤儿。
- #45192 的 279 条 handler 入边来自 **279/279 个** `TMouvementHandlerAirplaneDescriptor`（全库该类的 279 个对象全部被用、且全部指 #45192）。
- #32296 的 `ControllerName='CriticalEffectController'`、`Selection=[#34410]`、`Default=#45192`；它被 279 个单位的 `Modules` 列表项 `CriticModule` 引用。
- 同 CE 其余 9 条效果也各有 1 条直接入边（同表），没有孤儿；因此本类 2 条处在同一张被 279 个单位读的表里。

### 5.2 279 架固定翼的两路覆盖（逐单位）

| 指标 | 数值 |
|---|---:|
| `TUniteAuSolDescriptor` 总数 | 2,204 |
| CriticModule → selector → CE #45192 | **279** |
| MouvementHandler → selector → handler → `CriticalEffectModule` → #45192 | **279** |
| 两路都落到 #45192（交集） | **279** |
| mismatch | **0** |
| 全部为 `UnitMovingType=6`（固定翼） | **279 / 279** |
| Factory 7 / 12 | 264 / 15 |
| 使用 selector #32296 的单位 | 279 |
| 全库 `TMouvementHandlerAirplaneDescriptor` | 279（279 个都被引用） |
| 航空 Orderable `#91303`（selector `#77123`） | 279 家公司；`CanAirplaneEvacuate=True` |

- **表级共享**：2 个对象各 1 条入边，但都位于 #45192 这张共用表；279 架任一架上命中都是同一对对象。原地改任一个值 → 279 架一起变。
- **两路无例外**：279/279 个固定翼单位的 `CriticModule` 和 `MouvementHandler.CriticalEffectModule` 同指 #45192，0 mismatch；不存在只走一路的飞机。使用 #32296 的 279 个单位 = 使用 #45192 的 279 个单位。
- **航空 Orderable**：`CanAirplaneEvacuate=True` 在 #91303 上，被 279 家公司通过 #77123 引用（#77123 被引用 279 次）。把它改 False 是否阻止本类强制撤离未知（EV-T9）。

### 5.3 T-34 与当前 project.json

**T-34 不在链上：**

`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888 → Default → TCriticalEffectModuleDescriptor #34437（CriticalEffectModule_Chenilles，774 单位）`；`Modules["MouvementHandler"] → #22640 → TMouvementHandlerLandVehicleDescriptor #36088 → CriticalEffectModule → #34437`。`#34437` 的 Front 5 / Sides 6 / Rear 5 / Terrain 3 条里没有 `TCriticalEffect_EvacuateAirplane`。全库只有这一个 Evacuate 类，T-34 链上没有它。

- `data/editor/project.json`（66,566 字符；1 单位 / 206 模块的 T-34 草稿）不含 45192 / 56829 / 56833 / Evacuate / Airplane 任何字样；要在 `/unit` 点进这些对象，须先导入或克隆整条 CE / handler / selector 链。全部原版对象只在 NDF 里，不在 project。
- 旧浅层 `docs/modules/02-defense.md` 只在范围提醒里列了这 2 个对象，没有行为描述；本档是首份深档。

## 6. 样本：A-10 全链与五架对照

以 `Unit_A10_Thunderbolt_II #20557` 为例（本轮回库核对）：

```text
#20557（UnitMovingType=6，Factory=7）
 ├─ Modules["CriticModule"] #32296（TModuleSelector；ControllerName=CriticalEffectController；Selection=[#34410]）
 │     Default → #45192
 └─ Modules["MouvementHandler"] #32303（TModuleSelector）
       Default → #45200（TMouvementHandlerAirplaneDescriptor；UnitMovingType=6、Maxspeed=26000、
                           FlyingAltitude=26000、MinimalAltitude=5200、PhysicsConfiguration=#56843）
         CriticalEffectModule → #45192
```

五架不同来源的样本（全部两路覆盖、同一 CE、同一 CriticModule selector）：

| 单位 id | 名称 | MouvementHandler selector | handler | CriticModule selector | CE |
|---:|---|---:|---:|---:|---:|
| 20557 | `Unit_A10_Thunderbolt_II` | 32303 | 45200 | 32296 | 45192 |
| 20635 | `Unit_F16C_Block_50_52_US` | 32897 | 45796 | 32296 | 45192 |
| 20755 | `Unit_Mig31_Foxhound` | 33746 | 46645 | 32296 | 45192 |
| 20693 | `Unit_JH7_CHI` | 33309 | 46208 | 32296 | 45192 |
| 20673 | `Unit_Harrier_GR1` | 33168 | 46067 | 32296 | 45192 |

- 279 架使用同一个 `CriticModule` selector #32296、同一个 CE #45192；handler 及其 selector 是逐架不同对象（上面五架各异）。全库 279 个 airplane handler / 279 个被引用的 handler 一一对应。
- `#45200` 的 `ControllerName='MouvementHandlerController'`；`UnitMovingType=6`、`Maxspeed=26000`、`FlyingAltitude=26000`、`MinimalAltitude=5200` 都指向固定翼处理器。
- 五架同链；把这个结构与 §5 的 279 单位统计合起来，就是“全库所有固定翼都吃到这两条 Roll”。

## 7. 语义：这到底发生什么？

### 7.1 社区与官方资料

- **Wargame Fandom「Damage」→ List of Critical Hits**（上一轮搜索摘要，链接见 §12；原文）：
  > “Some critical hits have no timer and take effect instantly, such as Ammunition Hit and Turbine Failure.”
  > “Turbine Failure: Causes the affected helicopter to crash regardless of remaining hit points. Planes are instead forced to evacuate immediately, regardless of remaining fuel or ammo.”
  对固定翼就是**立刻强制撤离**，与剩余燃油 / 弹药无关；不是掉血，不是计时 debuff。
- **Razzmann's Extensive Wargame: Red Dragon Tutorial**（Steam 指南，搜索摘要）：WGRD 的 evac 有 4 种，第 4 种叫 **evac ordered**，由“a special kind of critical hit”触发，“very rarely”。→ 社区把暴击强制撤离归为 evac 的一种。
- **俄文 Steam 指南「Большой гайд по Wargame: Red Dragon」**（id=589975255，搜索摘要）：evac 时飞机朝自己的空中走廊转向并爬升；玩家不能操控、不能取消；撤离后航空单位要整备冷却（维修、重新装弹、加油）。→ “立即”不等于“瞬间从地图消失”，更像与手动 evac 同类的订单；精确细节待测。
- **Eugen 官方 Damage 页**只写直升机分支（“Faulty turbine: critical hit, the helicopter crashes”），没列固定翼分支；固定翼语义来自 Fandom + 游戏内静态证据。

**与直升机 “Turbine failure” 的对照（同文不同机制）：**

| 项 | 本类（固定翼） | 直升机对照 |
|---|---|---|
| 效果类 | `TCriticalEffect_EvacuateAirplane` | `TCriticalEffect_LoseFuel` |
| 所在 CE | #45192 Airplane | #43694 Helico |
| 实例 | #56829（侧 7–9）、#56833（后 8–9） | #55611（侧 10–10） |
| 字段 | 只有 Roll、Token | Roll、Token、`LossRatio 1.0`，**无 TimeOut** |
| Token 哈希 | **59119659438339** | **59119659438217**（en 同为 Turbine failure） |
| 机制（强推测/社区） | 立刻强制撤离 | 瞬间失去全部燃油 → 坠毁；同 Roll #55612 还有 AddDamages 2.0 |

- 不要把直升机 `#55611` 的 `LossRatio=1.0` 补到本类，也不要把本类的哈希写到直升机上；两者只是 UI 同名。

### 7.2 EXE 静态证据（Build 131544；本轮已独立复跑）

只读反汇编 `WarGame3.exe`（30,103,040 B，未启动游戏）。**以下事实由本轮 `pefile`+`capstone` 只读复查**（对上一轮 `exe_static` 的独立验证）：

| 项 | 值 | 含义 |
|---|---|---|
| RTTI | `re_rtti.txt:8468` → `.?AVTCriticalEffect_EvacuateAirplane@IA@Eugen@@` @ 0x1EE6490（type_descriptor 0x1EE6488，COL 0x1BC0DE4） | 类真实存在 |
| vtable | **0x19C1260**，17 槽（0..16） | 本轮读 PE：slot 10–16 与下表逐一吻合 |
| 构造器 | 0xC579F0（alloc 0x28） | 先写基类 vtable 0x19C0E10，后写本类 vtable 0x19C1260 |
| 类注册 | 0xC54C1F..0xC54C35 | 类名 0x19C1684、ctor 0xC579F0、size 0x28 |
| 描述串 | 0x19C16A8 = `Evacuate!` | slot 16 用 `push 0x19C16A8; call 0x4E6E60` |

| slot | 地址 | 本轮读到的内容 |
|---|---:|---|
| 10 | 0xC51380 | `push [esp+4]; call 0xCC3830; add esp,4; ret 4` — **适用性检查**。0xCC3830 内有 `cmp dword ptr [eax+0x14], 4; sete al`；全 `.text` 有 **17 处** call 0xCC3830（含 0xC51384、0xD9153F、0xD915BF、0xD915D4）。强推测“只对固定翼”；`+0x14` 字段名未定位 |
| 11 | 0xC5F0F0 | **Apply**：函数内调 `0xB3C160`、`0xB6E4E0`、`0xB353F0`（本轮确认 call 目标）构造并提交订单式结构；未追到具名函数 |
| 12 | 0x4D7EA0 | `ret 4`（空操作；没有需要撤销的定时状态） |
| 13 | 0x57A260 | `xor al,al; ret 4` → 恒 false（无 Multiplier 比较） |
| 14 | 0x6B0A80 | `fldz; ret` → 返回 0.0（无 TimeOut） |
| 15 | 0x4DE3B0 | `xor eax,eax; ret` → 效果类型枚举 **0**（立即型；与 AddDamages、DieDieDie、RemoveAmmo 同组） |
| 16 | 0xC5CC90 | 用 0x19C16A8 `Evacuate!` 调 0x4E6E60（编辑器描述串） |

**调度（本轮跟随 0xC50C50 反汇编，已确认）**：先 `call [vtable+0x28]`（slot 10）检查适用性；再 `call [vtable+0x3c]`（slot 15）取类型。

- 返回 **0** → 直接 `call [vtable+0x2c]`（slot 11 Apply），**不读 slot 14**；同时把“当前时刻 + `[0x194BEA0]`（= 5.0 秒）”与 effect 成对写入 `[edi+0x70]` 的表（见到 `addss xmm0,[0x194BEA0]`），用途未证。
- 返回 **非 0** → `call [vtable+0x38]`（slot 14 TimeOut），加到到期表。→ 说明只有计时型效果会读 TimeOut，本类没有。
- **RTTI 旁证**：`TAirplaneEvacuateOrderParameters` @ 0x1EF62A8（`re_rtti.txt:8841`）与 `TAirplaneEvacuateCustomData` @ 0x1EF8CA4（`:8949`）确实存在；与 Apply 构造订单式结构方向一致，但静态没有把 Apply 明确绑到该符号。
- EXE 地址只对 Build 131544 成立。静态证据能说明“类型 0、无 TimeOut、无 Multiplier、会提交订单式结构、检查运行时对象的 `[+0x14]==4`”，不能替代游戏内验证 Apply 的完整效果。

## 8. 怎么用 / 怎么改

### 8.1 选模板

| 需求 | 模板（实例） | 说明 |
|---|---|---|
| 固定翼暴击强制撤离（原版分布） | `#56829`（侧 7–9）、`#56833`（后 8–9） | 只挂在 #45192；全 279 架共用的原版表 |
| 只让某架更容易撤离 | clone 该单位的 CE / handler / selector + clone 效果 | 见 §8.2；**不要原地改** |
| 正面也强制撤离 | clone CE，在 `EffectsOnFront` 增加 clone 的效果 | 原版正面没有；先处理 Roll 重排 |
| 直升机 / 坦克 / 船 | — | 不适用；EXE slot 10 检查 `[obj+0x14]==4`（强推测=固定翼），EV-T5 未跑 |
| 不要这个效果 | 从 CE 的对应 `Effects*` 列表删掉该项 | 不是把 Roll 改到空档；见 §9 第 8 条 |
| 让提示文字不同 | 改 `Token` 哈希 | UI 文案（强推测），行为不变 |

### 8.2 NDF 级最小改法（示意，只影响一架 A-10）

以 `Unit_A10_Thunderbolt_II #20557` 为例。**当前 `project.json` 没有这条链，要先从 NDF 导入 / 克隆。**

1. clone CE `#45192` → CE′。保留 `_ShortDatabaseName='CriticalEffectModule_Airplane'`、`ControllerName='CriticalEffectController'`、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0`；原版没有 `EffectsFromTerrain`，别补；保留 Front/Sides/Rear 列表顺序（否则 index 会变，本档的 `[1]`/`[2]` 就对不上）。
2. clone 要改的 EvacuateAirplane（`#56829` → E′ 或 `#56833` → E′），改 `Roll` / `Token`；把 CE′ 对应方向列表里的那个槽换成 E′。
3. clone `TModuleSelector #32296` → S′（`ControllerName='CriticalEffectController'`、`Selection` 照旧 `[#34410]`），`S′.Default = CE′`；把 `unit.Modules["CriticModule"]` 从 #32296 换成 S′。
4. **第二路也要接**：clone `TMouvementHandlerAirplaneDescriptor #45200` → H′，`H′.CriticalEffectModule = CE′`；clone `TModuleSelector #32303` → M′，`M′.Default = H′`；把 `unit.Modules["MouvementHandler"]` 从 #32303 换成 M′。原版 279/279 两路同指 #45192（0 mismatch）；只改一路会留下两套表，哪一路驱动战斗暴击未证（EV-T8）。
5. 跑 `python core\unit_editor.py check` 校验。以上是 NDF / 编辑器层推演，未进游戏验证。

### 8.3 调参速查

| 想要 | 改什么 | 约束 / 风险 |
|---|---|---|
| 侧击更易 / 更难出 | `#56829.Roll`（原 `{7:9}`） | 留在 `1≤lo≤hi≤10` 内，避让同向 LoseFuel `2–6`、AddDamages `10–10`；空档只有 `1`。想 `{1:10}` 先克隆 CE 并清掉同向其它条 |
| 后击更易 / 更难出 | `#56833.Roll`（原 `{8:9}`） | 避让同向 ReduceIdentification `2–4`、LoseFuel `5–7`、AddDamages `10–10`；空档只有 `1` |
| 正面也能撤 | 在 `EffectsOnFront` 新增 clone 的 Evac 项 | 原版 Front 已铺满 `1–3 / 4–5 / 6–7 / 8–10`；加进去要处理同 Roll 重叠，语义未测（EV-T3） |
| 禁用该效果 | 从对应 `Effects*` 列表删条目 | 把 Roll 挪走只是挪触发区；空档 1 只让 1 变无效果，别的数字仍可能触发 |
| 同一次暴击同时撤离 + 掉血 | 人工让 Evac 与 AddDamages 同 Roll | 原版没有重叠样本；先后顺序 / 是否两效都发生未知（§11） |
| 只改提示文字 | 改 `Token` 哈希 | 只影响 UI 文案（强推测）；保持 59119659438339 或换别的 `LocalisationHash` |
| 让飞机更耐 / 更脆 | — | 不在本类；看 CE 里 10:10 的 AddDamages 2.0 或上游 Damage / 护甲 |

### 8.4 在 project.json / `/unit` 页

- `data/editor/project.json`（66,566 字符，`meta.schema=wargame-rd-131544`）目前只有 T-34 整图：**1 单位 / 206 模块**，不含 `#45192`、`#56829`、`#56833`、`Evacuate`、`Airplane`。`/unit` 页自然点不到；要在 `/unit` 编辑，需先导入或克隆固定翼模块链。
- 想全 279 架一起改：只需改 `#45192` 的两个列表（两条入边就是这张表；`#32296.Default` 仍指 #45192，不必换），但影响 279 架全部；别在共享对象上原地改后又以为只改了一架。
- 想只影响一个单位：按 §8.2 克隆 CE + 效果 + 两个 selector + handler。`#45192` 与 `#32296` 都被 279 架共用；`#56829`/`#56833` 对象级各 1 入边，但仍在共享表里。
- 编辑器命令：先 `clone-module`，再 `set`；列表引用用「接引用 / 移除引用」或 `set ... EffectsOnSides 'json:[...]'`（保留其他条目）；最后 `check`。命令风格参考 [UNIT_EDITOR.md](../../UNIT_EDITOR.md) 与 [TCriticalEffect_ReduceSpeed.md](TCriticalEffect_ReduceSpeed.md) §8.3。

## 9. 坑（必须记住）

1. **#45192 与 #32296 被 279 架固定翼全部共享**；#56829/#56833 虽各只 1 条直接入边，仍在共享表里。原地改任一项 → 279 架一起变。要改先 clone CE、要改的效果、selector/handler。
2. **两条入边必须一起换**：单位的 `CriticModule`（#32296.Default）与每架 handler 的 `CriticalEffectModule`。279/279 同指 #45192、0 mismatch；只改一条会造成两套表并存（哪条驱动战斗暴击未证，EV-T8）。
3. **它不是限时 debuff**：没有 TimeOut，也没有 Multiplier / Damages / LossRatio。EXE slot 15 返回 0（立即），slot 14 返回 0.0，slot 12 空操作——不能照别的 TCriticalEffect 补 TimeOut（该类没声明，写了也不会被读）。
4. **不是击落 / 掉血**：Fandom 原文 “Planes are instead forced to evacuate immediately, regardless of remaining fuel or ammo.” 强制撤离 = 放弃任务、转向返航（与手动 evac 同类）；飞机仍可能在返航途中被打掉。本 CE 里 10:10 的 AddDamages 2.0（Token `Critical incendiary`）才是掉血的另一条。
5. **别和直升机的 `Turbine failure` 混**：直升机 CE #43694 的 `LoseFuel #55611`（1.0 / 无 TimeOut，Token 哈希 59119659438217）才让直升机燃油归零坠毁；本类 Token 哈希 59119659438339、无任何燃油字段。同文案，不同机制。
6. **只挂在 Sides 和 Rear**。正面 `EffectsOnFront` 没有 EvacuateAirplane（1–3 RI、4–5 LV、6–7 LF、8–10 LP）。想在正面触发必须自己加一条（并处理 Roll 重叠）。
7. **Roll `{7:9}` / `{8:9}` 是区间，不是概率**：不要写成 0.3（`Map<Int32,Int32>` 会类型错）。若均匀 d10，侧击暴击的条件概率 30%、后击 20%；这个读法本身来自 CE 深档的强推测，未实测。
8. **别把 Roll 改到空档当禁用**：改只是换区间（空档两侧仍可能被别的条目覆盖；把 Roll 设成 1 只是让 1 变成撤离）。禁用要删列表项。
9. **EXE 适用性检查（0xCC3830）要求目标运行时对象 `[obj+0x14]==4`**；该 helper 全库 17 处调用，含 0xD9153F / 0xD915BF / 0xD915D4 的路径，强推测 = 固定翼。放到 T-34 / 直升机 / 船 CE 大概率静默无效（EV-T5）。
10. **Token 只改 UI**；全库两个对象用同一哈希。别把直升机 LoseFuel 的哈希 59119659438217 或相邻的 `HUD failure` 之类拖进来。
11. **`data/editor/project.json` 目前只有 T-34**，不含 #45192 / #56829 / #56833；`/unit` 页面要能点进它们，需先导入对应模块链。
12. **T-34 不适用**：不要在 T-34 链上找；全库唯一的 EvacuateAirplane 只在 Airplane CE；全库也没有别的 Evacuate 相关类。
13. **`schema_reference.json` 的 Roll `samples: ["None"]`** 是 Map 字段的采样显示，不代表缺值（回库是 `{7:9}` / `{8:9}`）。
14. **全库只有这 2 个原版实例**、无缺省 / 缺 Token 样本；Roll 改到 `{1:10}` / `{1:1}` / 空表等均无原版对照，只能实测。
15. **放回自家克隆时，两个对象不要跨 CE 共享**（原版无此样本；共享则一改两处）。
16. **“立即”不等于“瞬间从地图消失”**：Apply 走订单式结构（0xB353F0 等），社区文字也是 “forced to evacuate immediately”；是否 / 多久飞出地图、能否取消、回不回可用池，都要实验（EV-T4）。
17. **旧浅层 `02-defense.md` 只在范围提醒里提到这 2 个对象**，无行为描述；本档是首份深档。`archive/shelved/bigmek_data` 的 TC 本地化表在相邻 token 上似乎整体偏移（…339 显示为 `HUD failure`），语义应以 `us` 字典为准。
18. **`CanAirplaneEvacuate`**：279 家航空公司的 `ModernWarfareOrderable #91303`（selector #77123）里都是 True；把它设 False（或公司 Orderable 缺失）是否会阻止暴击强撤，未知（EV-T9）。
19. **`EffectsFromTerrain` 不存在**（不是空列表）。本 CE 的 `TerrainCriticalEffectTimer=5.0` 是 CE 级参数，但飞机 CE 没有地形效果表；别为了“地形也能触发”硬补，原版无样本。

## 10. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **EV-T1-forced-evac-basic** | 侧/后暴击是否真的“立即强制撤离” | 复制 A-10 #20557；clone CE #45192 → CE′，Sides 只留 clone #56829（Roll `{1:10}`）、Rear 只留 clone #56833（`{1:10}`）；两条入边都换 CE′；先用机炮从侧、再从后打到暴击（先消耗油/弹）；对照原版 #45192 的记录 | 出现 `Turbine failure` 文案、立即转向返航、HP 不额外掉、与剩余油/弹无关；否则语义或 Roll 读法有误 |
| **EV-T2-roll-interval-d10** | Roll 是否均匀 d10 闭区间 | 后向表只留 #56833 clone，分 A `{1:10}`、B `{1:1}`、C `{8:9}`；侧向 `{1:10}`。统计真实暴击后撤离比例（可临时调高上游 MinimalCritProbability） | 若均匀：约 100% / 10% / 20% / 100%；偏离则 Roll 读法错 |
| **EV-T3-direction-front** | 是否按命中面选表 | 原版 CE 从正面打暴击，确认不撤离；clone CE′ 把 #56829 clone 加进 `EffectsOnFront`、清掉原 4 条、`{1:10}`，正面暴击；侧/后原版看 30%/20% | 原版正面不撤；人为加进 Front 后正面能撤；侧/后按区间 |
| **EV-T4-post-evac-state** | 强制撤离之后到底发生什么 | 触发后观察：能否取消 / 改令；是否掉头朝走廊并爬升（同手动 V 键？）；途中能否被 AA/战斗机击落；飞出地图后是否回可用池并按正常整备；击杀 / 战损 / XP / 分数怎么计；途中再暴击怎样 | 预期近似手动 evac ordered：不可取消、朝走廊离场、途中可被击落、离场后正常整备（均未证） |
| **EV-T5-applicability-non-airplane** | 非固定翼是否完全无效 | clone T-34 CE #34437 → CE′，Rear 插入 #56833 clone、`{1:10}` 并清掉原条目；换 #20888/#36088 两链；后用机炮打暴击多次。直升机 CE #43694 对照 | 预期无可见效果（slot 10 的 `[obj+0x14]==4`）；若 T-34 能“撤离”，门槛语义读错 |
| **EV-T6-remove-entry-vs-gap** | 删条目与改空档的区别 | clone CE′：A 侧表删 #56829（保留 2–6 LF / 10 AD），B 保留 #56829 但 Roll 改 `{1:1}`；侧向暴击滚 7–9 / 1 两次对照 | A：7–9 无效果；B：7–9 无效果但 1 会撤离 → 空档≠禁用 |
| **EV-T7-token-ui-only** | Token 是否只影响文案 | clone #56829 → E′，Token 换成 59119659438340 或 59119659438338，其余不动；触发侧向暴击看提示文本与行为 | 文案变成新哈希文本，仍强制撤离 → 仅 UI |
| **EV-T8-two-incoming-edges** | 哪条入边驱动战斗暴击（Airplane 版） | A-10 四臂：A 只换 `CriticModule` selector → 含 `{1:10}` 本类的 CE′；B 只换 handler.CriticalEffectModule → CE′；C 两者都换；D 原样。侧/后打暴击 | A、B 至少一个生效（数据上两路 279/279 同指，无法从数据判断） |
| **EV-T9-can-airplane-evacuate-false** | 命令许可是否管强制撤离 | clone 航空 Orderable #91303（selector #77123）→ `CanAirplaneEvacuate=False`，挂到 clone 公司；CE 保持原版；触发本类，并试手动 V | 未知：若 Apply 直接发撤离订单，可能绕过；若被门控则不生效 |
| **EV-T10-fuel-ammo-edge** | “regardless of fuel or ammo”的边界 | 让 A-10 燃油 / 弹药接近耗尽（在自动 evac bingo / winchester 之前）再打出本类；另试 0 油 / 0 弹 | 预期仍立刻强制撤离；要区分自动撤离是否抢先生效 |

> 统一测试通道由 lead 执行；本子 Agent 不启动游戏。JSON 的 `tests` 保存了每条完整步骤与 `result`（均 `not_run`）。本轮复核**没有运行任何游戏内测试**，也未改变 `status=needs_test`。

## 11. 未决问题（open_questions 摘要）

1. **Roll 的精确语义**：是否 CE.Bounds `{1:10}` 均匀 d10、闭区间、空档 = 无效果、重叠 = 全部生效还是随机取一条；本 CE 无重叠样本。→ EV-T2 / EV-T3 / EV-T6。
2. **“forced to evacuate immediately”的精确执行**：Apply 0xC5F0F0 提交的订单式结构（0xB3C160 / 0xB6E4E0 / 0xB353F0）未追到具名函数；RTTI 有 `TAirplaneEvacuateOrderParameters` / `TAirplaneEvacuateCustomData`。是否完全等价手动 evac、是否立刻掉头 / 爬升、多久离场均未知。→ EV-T4。
3. **撤离后**：是否回可用池并按正常整备 / 冷却计时；是否算战损 / 给分；返航途中被击落怎么计；能否取消 / 改令（俄文指南说不可控制、不可取消）。→ EV-T4。
4. **适用性门槛 `[obj+0x14]==4` 的字段名 / 真正语义**未知：只能从 17 个调用点、其中 3 个飞机相关 VA 和本类名推断为固定翼。放直升机 / 陆 / 海 CE 是否完全无效。→ EV-T5。
5. **“immediate”是否只是发一个普通 evac 指令**？是否受 `CanAirplaneEvacuate=False` 影响？会否与玩家当前命令 / 路径冲突？→ EV-T9。
6. **方向**：Sides / Rear 的命中面判定（相对机头方位角阈值）是否与地面单位一致；不同方位命中用哪张表，未做游戏内验证。→ EV-T3。
7. **反复触发**：没有计时状态、Remove 是空操作 → 第二次 trigger 是否只重发订单、是否刷新什么、是否重复显示；撤离途中再中暴击怎样。
8. **“regardless of remaining fuel or ammo”的边界**：0 油 / 0 弹、或已到 evac bingo / winchester 临界时再中此暴击；会不会被自动撤离抢先生效。→ EV-T10。
9. **若 EvacuateAirplane 与 AddDamages 2.0 同 Roll（人工叠加）**：先 evac 还是先受伤、伤害会不会把飞机打死（本 CE 原版无重叠）→ 重叠语义。
10. **Token `Turbine failure` 除 UI 之外**是否还有别的引擎提示 / 音效 / 特效由本类触发，未查。
11. **全库只有 2 个原版实例**：无缺省样本；Roll `{1:10}` / `{1:1}` / `{10:10}` / 空表、缺 Token 都只能实测。→ EV-T2 / EV-T6 / EV-T7。
12. **Build 131544 的 EXE 地址只对该版本成立**；其它 build 是否同构未知；0xCC3830 的 4 到底是什么类别没有枚举名。
13. **`archive/shelved/bigmek_data/schema/loc_tc_unites.json`** 的相邻哈希整体比 `us` 偏一位（en …339 = `Turbine failure`，TC …339 = `抬頭顯示器故障`）；是旧档镜像错位还是语言表另有版本差，未查。语义以 `us` 字典为准。
14. **旧深档悬着的“两条入边哪条驱动战斗暴击”**（CM-T1 / MA-T7）对 Airplane 也未做；本类能否生效可能取决于走哪条。→ EV-T8。
15. **Evacuate 在任意任务阶段（巡航 / 投弹 / dogfight）是否都能触发**；在低空 / 机场附近是否直接离场 / 落地；有无最小高度门槛。

## 12. 证据 & 来源

### 12.1 本轮独立复核（2026-12-22，`%TEMP%` 只读脚本，未写仓库数据）

- **规模 / 类**：`everything.ndfbin` 载入 375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串。`TCriticalEffect_EvacuateAirplane` 为 `class_id 152`，声明属性恰 2 个：`902 Roll`、`903 Token`；实有对象 2 个：`56829`、`56833`。与 `data/reports/schema_reference.json`（objects 2 / 2 props）一致。
- **全值**：`#56829` 仅 `Roll=[7,9]`、`Token=59119659438339`；`#56833` 仅 `Roll=[8,9]`、`Token=59119659438339`；无 `_ShortDatabaseName` / `ClassNameForDebug` / 第三属性。两个 Roll 都满足 `1 ≤ lo < hi ≤ 10`。
- **入边**：全库扫描 1.1 s；`#56829` 命中 1 条（`45192.EffectsOnSides[1]`），`#56833` 命中 1 条（`45192.EffectsOnRear[2]`）；`#45192` 入边 280 = 279 `TMouvementHandlerAirplaneDescriptor` + 1 `TModuleSelector #32296`；`#32296` 入边 279 = 279 `TUniteAuSolDescriptor.Modules["CriticModule"]`；同 CE 另 9 条效果各 1 条入边。
- **CE #45192**：`_ShortDatabaseName='CriticalEffectModule_Airplane'`、`ControllerName='CriticalEffectController'`、`Bounds=[1,10]`、`TerrainCriticalEffectTimer=5.0`、无 `EffectsFromTerrain`；Front 4 / Sides 3 / Rear 4 的 id、类、Roll、TimeOut、Token、LossRatio / Limitation / MaxRange / Damages 均与 §4 表逐项一致。
- **覆盖**：2,204 个 `TUniteAuSolDescriptor` 中，CriticModule 链到 #45192 = 279、MouvementHandler 链 = 279、交集 = 279、mismatch = 0；279 个的 `UnitMovingType` 全 6；Factory 7=264 / 12=15；这 279 个单位都用 CriticModule selector #32296；全库 `TMouvementHandlerAirplaneDescriptor` 共 279 个、279 个都被引用。
- **抽样**：`20557` A-10（critic 32296 / handler 32303→45200）、`20635` F-16C（32897→45796）、`20755` MiG-31（33746→46645）、`20693` JH-7（33309→46208）、`20673` Harrier GR1（33168→46067）两路均到 #45192。
- **T-34**：`#19914 → CriticModule #20888 → #34437`；`MouvementHandler #22640 → #36088 → #34437`；#34437 的 Front 5 / Sides 6 / Rear 5 / Terrain 3 条里无 EvacuateAirplane；全库类名含 “evac” 的只有 `TCriticalEffect_EvacuateAirplane`。
- **Orderable**：`#91303 TModernWarfareOrderableModuleDescriptor` 的 `CanAirplaneEvacuate=True`；selector `#77123` 被 279 处引用、`#91303` 被 1 处引用。
- **Token**：`core.game_data` + `schema_audit.load_dic_index`（us/fr/ru 各 325 个 `.dic`、11,992 键）：59119659438339 = Turbine failure / Panne turbine / Отказ турбины；59119659438217 同文（直升机 LoseFuel）；邻项 59119659438282 Radar malfunctioning、59119659438337 Kerosene leak、59119659438338 HUD failure、59119659438340 Critical incendiary。**本轮未重新 web fetch 社区页面**，Fandom / Steam 引文沿用上一轮搜索摘要。
- **project.json**：66,566 字符，`modules` 206 项，`units` 为 T-34；全文不含 45192 / 56829 / 56833 / Evacuate / Airplane。
- **EXE（本轮只读复查，pefile + capstone）**：RTTI 0x1EE6490；vtable 0x19C1260 的 17 个槽中 slot 10..16 恰好是 `0xC51380, 0xC5F0F0, 0x4D7EA0, 0x57A260, 0x6B0A80, 0x4DE3B0, 0xC5CC90`；字节验证 slot 12=`c20400`、13=`32c0c20400`、14=`d9eec3`、15=`33c0c3`；0x19C1684=类名串、0x19C16A8=`Evacuate!`；0xCC3830 中有 `cmp dword ptr [eax+0x14], 4; sete al`，全 `.text` 17 处 call 0xCC3830（含 0xC51384 / 0xD9153F / 0xD915BF / 0xD915D4）；0xC50C50 先 slot10 → slot15，0 分支调 slot11 且把时间加 `[0x194BEA0]`(5.0) 入表，非 0 分支才调 slot14；0xC5F0F0 内 call 目标含 0xB3C160 / 0xB6E4E0 / 0xB353F0；RTTI 有 `TAirplaneEvacuateOrderParameters`（re_rtti.txt:8841）与 `TAirplaneEvacuateCustomData`（:8949）。

### 12.2 数据与静态证据（上一轮落盘，本轮抽样复核）

- `data/ndf/everything.ndfbin`（Build 131544）；`data/reports/schema_reference.json` 的 `TCriticalEffect_EvacuateAirplane` 条目（objects=2；Roll / Token）；`data/schema/unit_schema/class_schema_all.json`。
- `archive/shelved/reverse_engineering/re_rtti.txt:8468`（类名）、`:8841`（`TAirplaneEvacuateOrderParameters`）、`:8949`（`TAirplaneEvacuateCustomData`）；`WarGame3.exe` Build 131544 只读静态反汇编（未启动游戏、未改 EXE）。
- 旧资料：`docs/modules/02-defense.md` L53/L108（只列 2 对象，未展开）；`docs/UNIT_SCHEMA.md` L478（2 实例 / 2 属性 / Roll, Token）；[TMouvementHandlerAirplaneDescriptor.md](TMouvementHandlerAirplaneDescriptor.md) §5.3、§7；[TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) L45（Airplane CE 全表）、§5–§6。
- 相邻深档：[TCriticalEffect_LoseFuel.md](TCriticalEffect_LoseFuel.md)（`Turbine failure` 两种哈希、`Kerosene leak`）、[TCriticalEffect_AddDamages.md](TCriticalEffect_AddDamages.md)、[TCriticalEffect_ReduceIdentification.md](TCriticalEffect_ReduceIdentification.md)、[TCriticalEffect_Disrupt.md](TCriticalEffect_Disrupt.md) §6/§9/§10、[TCriticalEffect_ReduceSpeed.md](TCriticalEffect_ReduceSpeed.md)（风格与链路方法）。
- `docs/modules/05-identity-logic.md` §TModernWarfareOrderableModuleDescriptor（L250–269：24 套命令、#91303、CanAirplaneEvacuate）；`docs/NDF_DATA_GRAMMAR.md` §4.2；`docs/UNIT_AUTHORING_GUIDE.md` §3.2 / §3.5–3.6；`docs/modules/00-overview.md` §3（共享是常态，改前克隆）；`docs/UNIT_EDITOR.md`；`docs/modules/DEEP_PLAN.md` §2。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`（通读：无 Critical Effects 段）与 `effects.md`（粒子视觉，无关）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:231/245`、`AIR_COMMAND.md`（原生 EVAC 记录）。
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:113`（旧：2 实例 / 279 单位 / 2 属性 / clone）；`archive/shelved/bigmek_data/schema/loc_tc_unites.json`（TC 字典；相邻哈希似比 us 偏一位，勿用于语义）。
- `data/ndf/everything.ndfbin`；`core/ndf.py`、`ndf_explore.py`、`schema_audit.py`、`game_data.py`（本轮 `%TEMP%` 只读脚本重算）。

### 12.3 来源链接

- Wargame Fandom「Damage」→ List of Critical Hits：<https://wargame.fandom.com/wiki/Damage?oldid=34247#1>（Turbine Failure 对直升机 = crash；对 plane = forced to evacuate；无 timer 立即效果；上轮搜索摘要）
- Eugen 官方 Damage 系统：<https://www.wargame-rd.com/en/rd-gameplay-damage.html>（只列 “Faulty turbine: critical hit, the helicopter crashes”，未列固定翼分支）
- Steam 指南 Razzmann's Extensive Wargame: Red Dragon Tutorial：<https://steamcommunity.com/sharedfiles/filedetails/?id=758149660>（evac 4 种，含暴击触发的 evac ordered；上轮搜索摘要）
- Steam 指南（俄文）Большой гайд по Wargame: Red Dragon：<https://steamcommunity.com/sharedfiles/filedetails/?id=589975255>（撤离时掉头朝航空走廊、爬升；不可指挥 / 取消；撤离后整备冷却；上轮搜索摘要）
- 搜索关键词（未找到英文 / 源码级字段说明）：`TCriticalEffect_EvacuateAirplane`、`"EvacuateAirplane"`、WGRD `"Turbine Failure" evacuate`、`"forced to evacuate" wargame`、`"evac ordered" critical hit wargame`、`"Turbine Failure" planes evacuate immediately`。

> 未找到：WGRD-Mod-Toolkit `parameters/*.md` 无 `CriticalEffect_EvacuateAirplane` 专条；rd_mod docs 只在 `CanAirplaneEvacuate` / 航空 Orderable 与 AIR_COMMAND 的 EVAC 记录里提到相关概念。唯一语义来源是 Fandom + Steam 指南 + EXE 静态；没有源码级字段说明。
