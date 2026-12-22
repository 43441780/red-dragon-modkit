# TCriticalEffect_LimitPrecision · 致命伤·限制精度（深度档案）

> 状态 **needs_test**（12 实例 / 5 个声明属性 / 全部取值 / 12 条入边 / 共享 / T-34 / 1,832 单位覆盖 = 回库确定；“Limitation = 命中率封顶到 5%/15%”有社区数值逐项互证；**最终命中率 clamp 还是基础值封顶、LimitOnMG 是“也限”还是“仅限” = 未实测**）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_LimitPrecision.json](../../../data/modules/deep/TCriticalEffect_LimitPrecision.json) · 作者 deep-limitprecision · 2026-12-21

## 0. 核心结论（TL;DR）

1. **一句话：限时把（主）武器命中率压到 `Limitation`。** 它挂在车型级 `TCriticalEffectModuleDescriptor` 的 `EffectsOnFront` / `EffectsOnSides` 列表里，被 `Roll` 抽中后在 `TimeOut` 秒内把命中率封顶到 **0.05 = 5%** 或 **0.15 = 15%**。它不是减 5/15 个百分点，也不是 ×0.05/×0.15（社区数值逐项对上）。
2. **12 个实例全部在用，全部只进正面或船侧面。** Front 9、Sides 3、Rear 0、Terrain 0；9 份 CE 中 8 份带它（只有 Infanterie 没有），覆盖 **1,832 / 2,204 单位（83.12%，全部非步兵）**。12 个效果对象各恰被 1 个 CE 引用 1 次（无孤儿、无跨 CE 共享）；但 CE 本身共享很重（#34437 Chenilles 774 单位）。
3. **`Limitation` 的语义已由社区数值钉到“5% / 15% 的命中率上限”。** readonly.wiki 的数值表写明：车辆 `Firing computer reset` 60s **主炮 5%**；舰船 `Weapon operator injured` 30s **主武器 5%**、`Weapon officer down` 60s **主武器 15%**；直升机 `Targeting system hit` 60s **5%**；固定翼 `HUD failure` 20s **主武器 5%**。与 NDF 的 (Token, TimeOut, Limitation) 一一对应（§2.1）。
4. **`LimitOnMG` 全库只有 1 个 True。** 在直升机正面 `#55605`（普通）+ `#55606`（`LimitOnMG=True`、**无 Token**）：两条 **同 Roll {5:6}、同 0.05、同 60s**，是一对。字段名直读是“也限制机枪”，结合社区只写“主武器/主炮”，默认 LP 应只压主武器，这对用来把机枪也锁到 5%。**是“也限”还是“仅限”，没有文档，未测。**
5. **T-34 只有 1 条：** `EffectsOnFront[3] #47346`，Roll `{8:9}`、TimeOut 60、Limitation 0.05、Token `Firing computer reset`、无 LimitOnMG。链：`#19914 → CriticModule selector #20888 → #34437`；`MouvementHandler selector #22640 → #36088 → CriticalEffectModule #34437`。侧面/后面/地形没有 LP。
6. **最大冲突：官方 Damage 页把 “Restarting firing computer” 写成 `unable to fire`，而本 build 的 NDF 把 `Firing computer reset` 放在 LimitPrecision（0.05/60s），社区数值也说 5% 命中（不是禁火）。** 本档案以 NDF + 数值表为准；T-34 的禁火是另一个效果 `#47347 DisableShoot {10:10}/60s 'Weapons jammed'`。仍建议 LP-T2 实机确认。

## 1. 它是什么 & 在链上的位置

`TCriticalEffect_LimitPrecision` 是 `TCriticalEffect_*` 家族里负责“限时降低精度”的叶子效果（12 个对象）。它不作为模块直接挂在单位上，只作为 CE 效果列表的条目；某次受击暴击时 CE 按 `Roll` 选中它，然后单位的命中率在 `TimeOut` 秒内受 `Limitation` 约束。类本身只有 5 个标量/Map 属性——没有出边、没有触发概率、没有武器槽位引用。

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888
 │     Default → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles
 │       EffectsOnFront[3] #47346 LimitPrecision  {8:9}  60s  0.05  Firing computer reset
 │       （Front[0] #47343 ReduceIdentification {5:5} 120s；[1] #47344 LimitVision {5:5} 120s；
 │         [2] #47345 DisableShootInMotion {6:7} 120s；[4] #47347 DisableShoot {10:10} 60s）
 │       EffectsOnSides / Rear / Terrain：无 LimitPrecision
 └─ Modules["MouvementHandler"] → selector #22640 → TMouvementHandlerLandVehicleDescriptor #36088
       CriticalEffectModule → #34437（同一个对象）
```

- **概率不在本类**：战斗暴击概率在 `TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability`（T-34 两条规则都是 .01）；地形概率在 `TGameplayTerrain.CriticalEffectProbability`。本类只决定“抽中后发生什么”。
- **效果强度只在 `Limitation`**：没有单独的“强度等级/百分比”字段；时长在 `TimeOut`，机枪开关在 `LimitOnMG`。
- **本类没有出边**：5 个属性都不是 ObjectReference；全库递归扫描 12 个对象 0 条出边。

## 2. 声明属性（5/5，schema 与回库一致）

| 属性（声明序） | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 12/12 | 在 CE 表里被抽中的区间 | 5–5×3、5–6×2、7–7×3、8–9×3、8–10×1；T-34 `{8:9}`。见 §3 |
| **`Token`** | `LocalisationHash` | 11/12 | UI 提示文本 | 6 个文本；唯一缺省 `#55606`。只影响文案（推测） |
| **`TimeOut`** | `Float32` | 12/12 | 持续时间（秒） | 20×1、30×3、60×8；T-34 60 |
| **`Limitation`** | `Float32` | 12/12 | 命中率上限（绝对概率） | 0.05×9、0.15×3；T-34 0.05。写 0.05 不是 5 |
| **`LimitOnMG`** | `Bool` | 1/12 | 是否同时限制机枪 | 仅 `#55606=True`；其余缺省（推定 false） |

> 声明顺序（prop id）：`Roll` 731、`Token` 732、`TimeOut` 733、`Limitation` 734、`LimitOnMG` 889。**schema 中没有 `LimitMachineGun` / `LimitMG`**；实际字段名是 `LimitOnMG`。12 个对象都没有 `ClassNameForDebug`。

### 2.1 `Limitation`：社区数值 → NDF 的逐项对照（本类的核心）

| 社区效果（readonly.wiki §4.6） | 社区写法 | NDF 实例 | Limitation | TimeOut | Token |
|---|---|---:|---:|---:|---|
| 车辆 **Firing Computer Reset** | 60 秒，**主炮**命中率 → 5% | #47309 / #47346 / #48034 | 0.05 | 60 | `Firing computer reset` |
| 舰船 **Weapon Operator Injured** | 30 秒，**主武器**命中率 → 5% | #55262 / #55334；#55290（同值，Token 不同，见下） | 0.05 | 30 | `Weapon operator injured` / `Turret crew injured` |
| 舰船 **Weapon Officer Down** | 60 秒，**主武器**命中率 → 15% | #55268 / #55296 / #55340 | 0.15 | 60 | `Weapon officer down` |
| 直升机 **Targeting System Hit** | 60 秒，命中率 → 5% | #55605（+#55606 的 LimitOnMG 对） | 0.05 | 60 | `Targeting system hit` / 无 |
| 固定翼 **HUD Failure** | 20 秒，**主武器**命中率 → 5% | #56827 | 0.05 | 20 | `HUD failure` |

- **三项（Token、TimeOut、Limitation）全部逐项吻合**：Token 的名字、TimeOut 的秒数、Limitation 的 0.05/0.15 与社区写 5%/15% 一格不差。所以 `Limitation` 应读作 **“命中率被压到的上限/目标值（绝对概率）”**：`0.05 = 5%`、`0.15 = 15%`。不是 −5/15 个百分点，也不是 ×0.05/×0.15。
- **剩余未定的是“上限怎么作用”**：`min(最终命中率, Limitation)` 的最终值 clamp，还是只把基础 `HitProbability` 置为 Limitation、之后仍吃距离/老兵/目标尺寸/ECM/士气修正？社区写“命中率变成 5%”更偏前者，但这不是引擎代码证据，需 LP-T1 / LP-T4 实机。
- **与 `MinimalHitProbability=.05` 的关系**：全库 107 条 `TModernWarfareHitRollRule` 的 `MinimalHitProbability` 都是 .05（T-34 的 #94387 与 #94136 也一样）。LP 的 0.05 恰好等于这个地板；把 `Limitation` 设到 0.05 以下（或 0 / 缺省）是会被地板抬回 5% 还是允许更低，未测。
- **官方页冲突**：Eugen 官方 Damage 页写 `Restarting 'firing computer': unable to fire until the timer comes to an end`。但本 build 的 NDF 里 `Firing computer reset` 是 LimitPrecision（0.05/60s），不是 DisableShoot；社区数值表也写主炮 5% 命中 60s。T-34 正面的“不能开火”效果是另一个条目 `#47347 TCriticalEffect_DisableShoot {10:10}/60s 'Weapons jammed'`。**按官方页把 LP 当禁火会把实验做错**（LP-T2 验证）。

### 2.2 `LimitOnMG` 与直升机成对实例

`#55606` 是全库唯一写 `LimitOnMG` 的 LP：

| id | CE / 方向 / 下标 | Roll | Limitation | TimeOut | Token | LimitOnMG |
|---:|---|---:|---:|---:|---|---|
| #55605 | Helico #43694 / Front[0] | {5:6} | 0.05 | 60 | `Targeting system hit` | 缺省 |
| #55606 | Helico #43694 / Front[1] | {5:6} | 0.05 | 60 | **缺省** | **True** |

- 两条**同 Roll、同值、同秒**，一条有 Token、一条无 Token；同表的 `#55607 RemoveAmmo {7:9}`、`#55608 DisableShoot {10:10}` 不重叠。这看起来是刻意的一对：普通 LP 压“主武器”，`LimitOnMG=True` 那条把机枪也纳入（也可能是只压机枪）。
- 社区文字只写“主炮/主武器命中率”，没说机枪；因此默认 LP 不应压机枪。**“也限”是最自然的读法**（字段名是 affirmative 的 `LimitOnMG`，不是 `OnlyOnMG`），但数据无法区分“也限”与“仅限”，必须 LP-T3 / LP-T6。
- 哪类武器算 MG（`Arme=1` 重机枪？`Arme=0` 小口径？同轴枪/高射机枪/机炮/CIWS？）也没有字段说明。T-34 的 DShK 是 `Arme=1` 重机枪。

### 2.3 `Token` 的完整文本（6 个 + 1 缺省）

| Token（en） | 次数 | 实例 |
|---|---:|---|
| Firing computer reset | 3 | #47309, #47346, #48034 |
| Weapon officer down | 3 | #55268, #55296, #55340 |
| Weapon operator injured | 2 | #55262, #55334 |
| Turret crew injured | 1 | #55290 |
| Targeting system hit | 1 | #55605 |
| HUD failure | 1 | #56827 |
| （无 Token） | 1 | #55606 |

哈希：`Firing computer reset` 923744678724；`Weapon officer down` 59119659438406；`Weapon operator injured` 59119659438408；`Turret crew injured` 59119659438466；`Targeting system hit` 59119659438212；`HUD failure` 59119659438338。用游戏 en 字典 11,992 条全部解码成功。

- **Token 只是 UI 文案**：同值同秒的 0.05/30s，BoatMedium / BoatHeavy 写 `Weapon operator injured`，BoatSmall 写 `Turret crew injured`；`#55606` 干脆没有 Token 仍被引用。不要拿 Token 反推效果，也不要以为缺 Token 会失效。
- `Turret crew injured` 没有独立的社区数值条目；按“同 0.05 / 30s、同在三船正面 [3]”推定为同等效果（未单独实测，LP-T7）。

## 3. 12 个实例的分布（全量回库）

### 3.1 方向 × CE 矩阵

| CE | Front | Sides | Rear | Terrain | 合计 | 使用该 CE 的单位数 |
|---|---:|---:|---:|---:|---:|---:|
| `#34411` ToutTerrain | 1 | 0 | 0 | 0 | **1** | 436 |
| `#34437` Chenilles（T-34） | 1 | 0 | 0 | 0 | **1** | 774 |
| `#35338` Roues | 1 | 0 | 0 | 0 | **1** | 49 |
| `#43388` BoatMedium | 1 | 1 | 0 | 0 | **2** | 10 |
| `#43401` BoatSmall | 1 | 1 | 0 | 0 | **2** | 12 |
| `#43434` BoatHeavy | 1 | 1 | 0 | 0 | **2** | 10 |
| `#43694` Helico | 2 | 0 | 0 | 0 | **2** | 262 |
| `#45192` Airplane | 1 | 0 | 0 | 0 | **1** | 279 |
| `#34537` Infanterie | 0 | 0 | 0 | 0 | **0** | 372 |
| **合计** | **9** | **3** | **0** | **0** | **12** | **2,204** |

- 12 条全部有入边、全部可达（无未用/孤儿）；**没有任何一个 LP 被两个 CE 或同 CE 两个列表共享**（12 条边 → 12 个不同对象，各 1 次）。同值的三条陆上 LP 是三个独立 id。
- 带 LP 的 8 份 CE 覆盖 **1,832 / 2,204 单位**：436+774+49+10+12+10+262+279；只有 Infanterie 的 372 单位完全没有 LP（步兵不吃暴击，CE 四表全空）。
- **只有船在侧面有 LP**（`Weapon officer down` 0.15/60s）；陆上/直升机/飞机的侧面均无 LP。所有非步兵 CE 的正面都有 LP。
- “单位数”按 `TUniteAuSolDescriptor.Modules["CriticModule"] → TModuleSelector.Default` 统计；用 `MouvementHandler.CriticalEffectModule` 独立统计也是同一组数，2,204/2,204 单位 0 mismatch。

### 3.2 Limitation / TimeOut / Roll 分布

| Limitation | 条数 | 出现在哪里 |
|---|---:|---|
| 0.05 | 9 | 三陆上正面、三船正面、直升机一对、飞机正面 |
| 0.15 | 3 | 三船侧面 `Weapon officer down`（#55268/#55296/#55340，60s） |

| TimeOut | 条数 | 出现在哪里 |
|---|---:|---|
| 20s | 1 | 飞机正面 `HUD failure` #56827 |
| 30s | 3 | 三船正面 `Weapon operator injured` / `Turret crew injured` |
| 60s | 8 | 三陆上正面、三船侧面、直升机一对 |

| Roll | 条数 | 出现位置 |
|---|---:|---|
| `{5:5}` | 3 | 三船侧面（Weapon officer down） |
| `{5:6}` | 2 | 直升机正面 #55605 + #55606（**唯一重复**） |
| `{7:7}` | 3 | 三船正面（Weapon operator injured / Turret crew injured） |
| `{8:9}` | 3 | 三陆上正面（Firing computer reset） |
| `{8:10}` | 1 | 飞机正面（HUD failure） |

- 12 条全在 CE 的 `Bounds {1:10}` 内；1–4 从没有分给 LP。
- **重叠检查（对 8 份 CE 的全部 4 个列表逐条比对）**：只有 Helico Front 的 #55605 与 #55606 同 `{5:6}`；其余 10 条与同 CE / 同方向的任何类效果都不重叠。T-34 正面的 LP {8:9} 不碰 `{5:5}`（两效果）、`{6:7}`、`{10:10}`。
- 若 Roll 是 Bounds 1–10 的均匀 d10（强推测，未测）：{8:9}=2/10、{7:7}=1/10、{5:5}=1/10、{5:6}=2/10、{8:10}=3/10。T-34 正面有 4/10 的空洞（1–4=无效果），LP 只在 8/9 出。

### 3.3 12 个实例全表

| id | CE | 方向 [idx] | Roll | Limitation | TimeOut | Token | LimitOnMG | 单位 |
|---:|---|---|---|---:|---:|---|---|---:|
| 47309 | ToutTerrain | Front [3] | 8:9 | 0.05 | 60 | Firing computer reset | — | 436 |
| 47346 | Chenilles（T-34） | Front [3] | 8:9 | 0.05 | 60 | Firing computer reset | — | 774 |
| 48034 | Roues | Front [3] | 8:9 | 0.05 | 60 | Firing computer reset | — | 49 |
| 55262 | BoatMedium | Front [3] | 7:7 | 0.05 | 30 | Weapon operator injured | — | 10 |
| 55268 | BoatMedium | Sides [2] | 5:5 | 0.15 | 60 | Weapon officer down | — | 10 |
| 55290 | BoatSmall | Front [3] | 7:7 | 0.05 | 30 | Turret crew injured | — | 12 |
| 55296 | BoatSmall | Sides [2] | 5:5 | 0.15 | 60 | Weapon officer down | — | 12 |
| 55334 | BoatHeavy | Front [3] | 7:7 | 0.05 | 30 | Weapon operator injured | — | 10 |
| 55340 | BoatHeavy | Sides [2] | 5:5 | 0.15 | 60 | Weapon officer down | — | 10 |
| 55605 | Helico | Front [0] | 5:6 | 0.05 | 60 | Targeting system hit | — | 262 |
| 55606 | Helico | Front [1] | 5:6 | 0.05 | 60 | （无） | **True** | 262 |
| 56827 | Airplane | Front [3] | 8:10 | 0.05 | 20 | HUD failure | — | 279 |

- 7 个不同的 `(Roll, Limitation, TimeOut, Token, LimitOnMG)` 签名：三陆上正面同签名 ×3；三船侧面同签名 ×3；BoatMedium/BoatHeavy 正面同签名 ×2；其余 4 个单例。同值不同 id 的对象改一个不会波及其它 CE。
- Float32 raw：0.05 = `0.05000000074505806`、0.15 = `0.15000000596046448`；是正常精度，不是脏数据。

## 4. T-34-85M 的实例（只有 1 条）

- **链**：`Unit_T34_85M #19914` → `Modules["CriticModule"]` → selector **#20888**（`CriticalEffectController`，`Default=#34437`）→ **#34437 CriticalEffectModule_Chenilles**（774 单位共享）；`Modules["MouvementHandler"]` → selector **#22640** → **#36088** → `CriticalEffectModule=#34437`（#36088 与 #22640 各 83 单位）。
- **唯一 LP**：`#34437.EffectsOnFront[3] #47346` — Roll `{8:9}`、TimeOut 60.0、Limitation 0.05、Token `Firing computer reset`（hash 923744678724）、无 LimitOnMG。侧/后/地形没有 LP。
- T-34 正面 5 条完整表（Roll 1–4 空）：

| idx | id | 类 | Roll | TimeOut | 参数 / Token |
|---:|---:|---|---:|---:|---|
| 0 | #47343 | ReduceIdentification | 5:5 | 120 | Optical failure |
| 1 | #47344 | LimitVision | 5:5 | 120 | MaxRange 6000 |
| 2 | #47345 | DisableShootInMotion | 6:7 | 120 | Stabilization malfunctioning |
| 3 | **#47346** | **LimitPrecision** | **8:9** | **60** | **Limitation 0.05，Firing computer reset** |
| 4 | #47347 | DisableShoot | 10:10 | 60 | Weapons jammed |

- **武器锚点（估计量级用）**：主炮 S-53，AP `#87905` / HE `#87906` 共用 `TModernWarfareHitRollRule #94387`：`HitProbability .40`、`WhileMoving .05`、`MinimalHitProbability .05`、`MinimalCritProbability .01`；DShK 重机枪 `#81197`（Arme 1）→ `#94136`（.10/.05/.05/.01）。LP 不改这些对象，只在其上施加命中率限制。
- 因而若 LP 是最终上限：触发后主炮命中率从“按当时距离/老兵修正后的基线”掉到 ≤5%，60 秒后恢复；DShK 默认不受影响（除非 `LimitOnMG=True`）。T-34 主炮挂载都没有 `TirEnMouvement`，不能移动射击，所以测主炮要在静止状态。

## 5. 引用关系与共享

- **出边 0**：5 个声明属性全不是 ObjectReference；12 个对象全库递归 0 条出边。
- **入边 12 条**：只来自 `TCriticalEffectModuleDescriptor` — `EffectsOnFront` 9 条、`EffectsOnSides` 3 条；`EffectsOnRear` / `EffectsFromTerrain` 0。每个 LP 恰 1 条入边；没有其它类/属性引用它，也没有 TModuleSelector 直接指向它。
- **效果对象不共享、CE 共享**：

| CE | 单位数 | 选它的 CriticModule selector | 带 LP 的条目 |
|---|---:|---:|---|
| #34411 ToutTerrain | 436 | #20860 | Front #47309 |
| #34437 Chenilles | 774 | #20888 | Front #47346 |
| #35338 Roues | 49 | #21839 | Front #48034 |
| #43388 BoatMedium | 10 | #30483 | Front #55262、Sides #55268 |
| #43401 BoatSmall | 12 | #30496 | Front #55290、Sides #55296 |
| #43434 BoatHeavy | 10 | #30532 | Front #55334、Sides #55340 |
| #43694 Helico | 262 | #30794 | Front #55605、#55606 |
| #45192 Airplane | 279 | #32296 | Front #56827 |

  （8 份 CE 的 `ControllerName` 都是 `CriticalEffectController`、`Bounds {1:10}`；三陆上 Timer=5.0、三船 Timer=1.0、Helico=5.0、Airplane=5.0。）
- **只改一台 T-34** 必须 clone 的共享链：CE `#34437`（774）、selector `#20888`（774）、MH `#36088`（83）、selector `#22640`（83）；两条入边（CriticModule 与 MouvementHandler.CriticalEffectModule）都要接新 CE，否则两处不一致。
- `data/editor/project.json` 里只有 T-34：`tcriticaleffect_limitprecision_47346`、`tcriticaleffectmoduledescriptor_34437`、`tmouvementhandlerlandvehicledescriptor_36088`；CE 的 Front[3] 与 MH 的 `CriticalEffectModule` 都指 #34437（`check` 0 errors / 2 warnings）。

## 6. 社区资料对照：语义是怎么定下来的

| 资料 | 内容 | 采用 |
|---|---|---|
| readonly.wiki（韩）§4.6 상태이상，转引 WGRD Critical Hits | 车辆 Firing Computer Reset：60 秒，**主炮命中率 5%**；舰船 Weapon Operator Injured：30 秒，**主武器 5%**；Weapon Officer Down：60 秒，**主武器 15%**；直升机 Targeting System Hit：60 秒，**命中率 5%**；固定翼 HUD Failure：20 秒，**主武器 5%** | **核心数值证据**：与 12 条的 Token / TimeOut / Limitation 逐项对上 |
| WGRD-Mod-Toolkit `parameters/weapons.md` | Accuracy（`HitProbability`）0.5=50%；Dispersion 是另一组字段（`DispersionAtMinRange` 等） | 佐证“精度”=命中率，不是散布字段；无 CriticalEffects 专节 |
| WGRD-Mod-Toolkit `parameters/units.md` | 掉血/压制/士气/经验公式；没有 Critical Effects / LimitPrecision 节 | 查过，无 LP 字段说明 |
| rd_mod `DATA_MODEL.md` | 只提 `CriticModule → TCriticalEffectModuleDescriptor` | grep 过；无 LimitPrecision / Limitation / LimitOnMG 字段级文档 |
| Eugen 官方 Damage 页（fetch 成功） | “Restarting ‘firing computer’: unable to fire until the timer” | **与 NDF 冲突**，只作反例/待验证（LP-T2） |
| Wargame Fandom Damage 页 | 搜索摘要：Weapon Operator Injured: “Effect unknown. May reduce rate of fire or accuracy.” | 旧表不精确；全文 fetch 超时，未采用数字 |

- **没有找到任何关于 NDF 字段 `Limitation` / `LimitOnMG` 的英文模组文档**（Google、GitHub/WGRD-Mod-Toolkit、rd_mod、搜索引擎都查过，见 sources 关键词）。目前的语义结论靠“社区 token 数值表 ↔ NDF 值”的逐项匹配，加上字段名与直升机成对实例的推断。
- `TCriticalEffect_LimitPrecision` 类在可执行文件 RTTI 中存在（`re_rtti.txt:8463`，基类 `TCriticalEffect` 在 :8453）；这只能证明类的真实性，不能给字段语义。

## 7. 怎么用 / 怎么改

### 7.1 选模板

| 目的 | 模板 | 值 |
|---|---|---|
| 坦克/履带/轮式正面 60s → 5% | `#47346`（履带 T-34）/ `#47309` / `#48034` | {8:9}、0.05、60s、Firing computer reset |
| 舰船侧面 60s → 15% | `#55268` / `#55296` / `#55340` | {5:5}、0.15、60s、Weapon officer down |
| 舰船正面 30s → 5% | `#55262` / `#55290` / `#55334` | {7:7}、0.05、30s |
| 直升机正面 60s → 5%，连机枪 | `#55605` + `#55606`（成对同 Roll） | {5:6}、0.05、60s；#55606 LimitOnMG=True |
| 飞机正面 20s → 5% | `#56827` | {8:10}、0.05、20s、HUD failure |

### 7.2 NDF 级：只改 T-34 一台（推荐流程）

1. clone CE `#34437` → `CE'`（保持 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName`、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0`）。
2. clone LP `#47346` → `LP'`，改 `Limitation` / `TimeOut` / `Roll`（Token 可留｜可换）；把 `CE'.EffectsOnFront[3]` 换成 `LP'`，其余 4 项别动（别误删/重排；`Limitation` 只在这一条上）。
3. clone selector `#20888` → `S'`，`S'.Default=CE'`，把 `Unit_T34_85M.Modules["CriticModule"]` 的 selector 换成 `S'`。
4. 另一条入边：clone MH `#36088` → `MH'`，`MH'.CriticalEffectModule=CE'`；clone selector `#22640` → `S2'`，把 `Modules["MouvementHandler"]` 的 selector 换成 `S2'`。
5. 原因：`#34437` 774 单位、`#20888` 774、`#36088`/`#22640` 各 83；只改一处会波及全库或让 CriticModule 与 MH 指的不是同一 CE。

### 7.3 在 `project.json` / `/unit` 页改（当前仓库）

当前 project 只有 `tcriticaleffect_limitprecision_47346` 一条 LP、`tcriticaleffectmoduledescriptor_34437` 一份 CE（meta.schema=wargame-rd-131544；1 单位 / 206 模块）。

```powershell
python core\unit_editor.py clone-module tcriticaleffect_limitprecision_47346 --id g_lp
python core\unit_editor.py set g_lp Limitation 0.15     # 想放宽；保持 0.05 则不改
python core\unit_editor.py set g_lp TimeOut 30
python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# /unit 模块页用『接引用 / 移除引用』把 g_ce.EffectsOnFront 里的旧 LP 换成 g_lp；
# 或：
python core\unit_editor.py set g_ce EffectsOnFront 'json:[{"$ref":"tcriticaleffect_reduceidentification_47343"},{"$ref":"tcriticaleffect_limitvision_47344"},{"$ref":"tcriticaleffect_disableshootinmotion_47345"},{"$ref":"g_lp"},{"$ref":"tcriticaleffect_disableshoot_47347"}]'
python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule @g_ce
python core\unit_editor.py link Unit_T34_85M CriticalEffectController g_ce
python core\unit_editor.py link Unit_T34_85M MouvementHandlerController g_mh
python core\unit_editor.py check
```

- `link` 会替换该 controller 的 `default` 引用并保留 selection；`check` 原项目 0 errors / 2 warnings（`GhostManagerController` / `CadavreController` Unset，原版就有）。project 是草稿，不写回 NDF。
- 要“同 Roll 两条 LP”的直升机式全武器限制：clone 两份 LP，一份无 `LimitOnMG`、一份写 `LimitOnMG=True`，两条 Roll 相同，都留在 `EffectsOnFront`。

### 7.4 常见需求速查

| 想要 | 改什么 |
|---|---|
| 惩罚更轻（5%→15%） | `Limitation` 0.05→0.15；想更轻只能自己试更高值（原版只有两档） |
| 持续更久/更短 | `TimeOut`（原版 20/30/60；0/负值别乱用） |
| 连机枪一起限 | `LimitOnMG=True`（先 LP-T3 定方向）；照抄直升机 #55605+#55606 的一对最稳 |
| 让正面更容易/更难抽到 LP | 改 `Roll` 区间大小（仍在 1–10 内；别与同方向其它条目重叠） |
| 只换提示文字 | `Token` 换任意已知文本 hash / 删（UI 专属） |
| 想“不能开火” | 别用本类；用 `TCriticalEffect_DisableShoot`（T-34 #47347） |
| 给 T-34 加侧面 LP | 往 `EffectsOnSides` 追加一条新 LP，Roll 用空档 **1–3**（现 4–6 / 7–8 / 9 / 10 已占）；并接回 clone 的 CE |

## 8. 坑（必须记住）

1. **字段名不是 `LimitMachineGun`**：是 `LimitOnMG`（Bool，仅 #55606=True，其余缺省推定 false）。5 个声明属性：Roll、Token、TimeOut、Limitation、LimitOnMG。
2. **`Limitation` 是上限，不是减量/乘数**：0.05=5%、0.15=15%；写 0.05 不是 5。0.15 只出现在三船侧面。
3. **官方页 vs NDF**：官方把 `Restarting firing computer` 写成 unable to fire；NDF+社区数值是 **5% 命中 60s**。要禁火用 `DisableShoot`（T-34 #47347）。以 LP-T2 实机为准。
4. **默认只压主武器**：唯一 `LimitOnMG=True` 的 #55606 与 #55605 同 Roll {5:6}、同 0.05/60s、无 Token，是直升机正面的一对。它到底是“也限”还是“仅限”MG 未测；别把单条 True 当万能。
5. **不要“消重”直升机那对**：这是全库唯一的同 Roll 重叠（#55605↔#55606），其余 10 条与同 CE/方向任何效果都不重叠。同 Roll 多效果是都生效还是择一未测。
6. **共享在 CE**：#47346 只被 #34437 引用一次，但 #34437 服务 774 单位；#34411 436、#35338 49、三船 10/12/10、#43694 262、#45192 279。只改 T-34 要 clone CE+selector+#36088/#22640 两条路；否则全库一起变或两路不一致。
7. **没有出边、不引用 HitRollRule**：LP 和 `TAmmunition.HitRollRule` 无直接关系。0.05 恰等于全库 `MinimalHitProbability=.05`；设 <0.05 / 0 是否被地板抬回 5% 未测（LP-T4）。
8. **只在正面与船侧面**：Rear/Terrain 0；T-34 只有正面有 LP，侧面的 6 条是别的效果。要加侧面选空档 1–3。
9. **T-34 正面 Roll 1–4 是空的**：不要为了填满把 LP Roll 改成 1–10（会撞上 5、6–7、10 的效果）；原版 LP 只在 8–9（若 d10 = 2/10）。
10. **Token 只是 UI 且可缺**：BoatSmall 同值同秒写 `Turret crew injured`，BoatMedium/Heavy 写 `Weapon operator injured`；#55606 无 Token 仍被引用。不要用 Token 做逻辑。
11. **0.05 不是唯一档**；0.15 只三船侧面。改 0.05→0.95 是放宽不是加重。写到 <0.05 是否生效待测。
12. **Roll 不是概率小数**：{8:9} 是闭区间 [8,9]，不是 8.9%；Bounds {1:10}。
13. **TimeOut/叠层未测**：重复触发是刷新、叠加还是取最严；0.05 与 0.15 并存怎么算；0/负数/缺省的行为。别把 TimeOut 当“立即恢复”。
14. **Float32 正常精度**：0.05/0.15 读作 0.05000000074505806/0.15000000596046448。
15. **“精度”是 Accuracy/命中率，不是 Dispersion/瞄准时间**；是否影响间瞄/散布/导弹重掷未测。project 的 `check` 2 warning 是原版 GhostManager/Cadavre，不是 LP 问题。

## 9. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

完整 what/result 见 JSON `tests`。以下为摘要（T-34 除注明外）：

| id | 做什么 | 看什么 / 预期 |
|---|---|---|
| **LP-T1-limitation-cap-levels** | clone CE+LP，Front 只留 LP'、Roll {1:10}、60s；Limitation = 0.05 / 0.15 / 0.40 / 0.95 / 0.01；每臂主炮 ≥60 发 | 若为绝对上限：A≈5%、B≈15%、C/D≈基线(.40)、E 可能被 .05 地板抬回 5%；若乘法/扣减则曲线不同 |
| **LP-T2-fire-not-disabled** | 触发 'Firing computer reset' 后立刻主炮射击 ≥30 发，记能否开火与恢复秒数 | 社区预期：仍可开火、命中≈5%、60s 恢复；官方“unable to fire”不成立 |
| **LP-T3-limit-on-mg-semantics** | 单 LP 臂：不写 LimitOnMG / 写 True / 照直升机放两条同 Roll；分别测主炮与 DShK 机枪命中 | A：主炮≈5%、机枪≈10%；B：若“也限”→都≈5%，若“仅限”→主炮≈基线、机枪≈5%；C：都≈5% |
| **LP-T4-min-floor-and-final-vs-base** | Limitation 0.01 / 0.0 / 0.05 的命中；0.05 在远/近距离、Rookie/Elite 的命中 | 0.01/0 是否仍≈5%（地板）；近距/精英是否仍≤5%（最终 clamp）还是 >5%（只封基础） |
| **LP-T5-timeout-stack-refresh** | 60s 内再次触发；同时放 0.05 与 0.15 两条；TimeOut 10/60s 的恢复时刻 | 刷新还是叠加；两上限是 min=5% 或后者覆盖；计时是否重置；暂停/静止是否停顿 |
| **LP-T6-helo-pair** | 用 CE #43694 的直升机（Unit_AH1F_Cobra 等），Front 只留 #55605+#55606 的 clone，Roll {1:10}；另做单留 #55605 / 单留 #55606 | 一对是否同中、提示是否出现、主武器与机枪是否都≈5%；单留 #55606 可定 LimitOnMG 方向 |
| **LP-T7-boat-015-and-005** | BoatMedium（Unit_Chamsuri）clone 侧面 #55268（0.15/60s）；BoatSmall（Unit_Combat_Boat）clone 正面 #55290（0.05/30s） | #55268 主武器≈15%、60s；#55290 ≈5%、30s；证明 0.15/0.05 的绝对值与不同 Token 同效果 |
| **LP-T8-token-ui-only** | 把 T-34 LP Token 换成 HUD failure hash；另一臂删 Token | 命中/时长仍 5%/60s，只文案变/消失 → Token 纯 UI；#55606 原版无 Token 是旁证 |
| **LP-T9-roll-interval-semantics** | Front 只留 LP'，Roll 分别 {1:10}/{8:9}/{5:5}/{5:6}，每臂累计 ≥100 次正面暴击 | 若均匀 d10：出现率约 100% / 20% / 10% / 20%；不符则 Roll 机制另解 |

优先级：**LP-T1（语义）→ LP-T3（LimitOnMG）→ LP-T2（官方冲突）→ LP-T4（floor/final）**；其余看测试通道时间。

## 10. 未决问题（open_questions 摘要）

1. `Limitation` 是 `min(最终命中率, Limitation)` 的绝对上限，还是只把基础 Accuracy 设为 Limitation、之后仍吃老兵/距离/ECM/士气修正？
2. 与 `MinimalHitProbability=.05` 的先后：Limitation 设 0.01 / 0 / 缺省时，最终是 5%、0 还是基线？>1 或负值合法吗？
3. `LimitOnMG` 是“也限”还是“仅限”？哪些武器算 MG（Arme=1？小口径？机炮/同轴/CIWS）？直升机这对是两条都生效还是择一？
4. “主武器”边界：多炮塔/多挂载时哪些武器受影响？主炮、ATGM、火箭、鱼雷、炸弹、机炮、机枪、CIWS、固定翼各武器分别怎样？
5. 是否影响间瞄/散布（DispersionAtMinRange 等）或瞄准时间？社区只说命中率。
6. 原本命中率已 <5% 时，LP(0.05) 是只封顶不抬高，还是“设为 5%”反而 buff？
7. 重复触发是刷新/叠加/取最严？不同 Limitation 并存怎么组合？与压制/掉血/士气惩罚怎么叠？
8. TimeOut 0/负/缺省；真实秒还是游戏 tick；暂停/静止是否暂停；到期瞬时还是渐变。
9. Roll 是否均匀 d10 闭区间？空洞=无效果？重叠=都生效/择一/顺序？Bounds 参与掷骰吗？
10. 官方页的 “unable to fire” 是本 build 仍有的隐藏行为，还是旧版文案？LP-T2。
11. BoatSmall 的 `Turret crew injured`（0.05/30s）是否与 `Weapon operator injured` 同效？还有没有别的未收录 Token？
12. 12 个 LP 都没 ClassNameForDebug；新克隆是否要类名/调试名？LP 是否区分弹药/齐射/导弹重掷？数据无字段可判。

## 11. 证据 & 来源

**数据（全部本轮回库重算，`data/ndf/everything.ndfbin`，Build 131544）**

- class id 128；12 对象；5 声明属性（Roll 731 / Token 732 / TimeOut 733 / Limitation 734 / LimitOnMG 889）。填充：Roll 12/12、TimeOut 12/12、Limitation 12/12、Token 11/12、LimitOnMG 1/12；无其它已写属性；无 ClassNameForDebug。
- id：47309, 47346, 48034, 55262, 55268, 55290, 55296, 55334, 55340, 55605, 55606, 56827。
- Limitation 0.05×9 / 0.15×3；TimeOut 60×8 / 30×3 / 20×1；Roll 5–5×3、5–6×2、7–7×3、8–9×3、8–10×1；Token 6 文本 + #55606 缺省。
- 入边恰 12 条、各 1 条，全部来自 CE 的 Front 9 / Sides 3；出边 0；无孤儿/无跨 CE 共享。
- 覆盖 1,832/2,204 单位（83.12%）：436+774+49+10+12+10+262+279；仅 Infanterie 372 无 LP；CriticModule 与 MH 两路 0 mismatch。
- T-34：#19914 → selector #20888 → CE #34437（774）；selector #22640 → #36088 → CE #34437（83）；唯一 LP `EffectsOnFront[3] #47346` {8:9}/60s/0.05/'Firing computer reset'/hash 923744678724。主炮 #94387（.40/.05/.05/.01）、机枪 #94136（.10/.05/.05/.01）。
- 重叠检查：仅 Helico Front #55605↔#55606 同 {5:6}。
- `data/editor/project.json`：`tcriticaleffect_limitprecision_47346`、CE `tcriticaleffectmoduledescriptor_34437`、MH `tmouvementhandlerlandvehicledescriptor_36088`；`check` 0 errors / 2 warnings（原版 Unset）。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt:8453`（基类）/`:8463`（LimitPrecision）。

**社区 / 文档**

- readonly.wiki「워게임 시리즈」§4.6：<https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88>（数值逐项来源，注明参考 WGRD Critical Hits）。
- Eugen 官方 Damage 页：<http://www.wargame-rd.com/en/rd-gameplay-damage.html>（fetch 成功；与 NDF 冲突的 “unable to fire” 原文）。
- Wargame Fandom Damage 页：<https://wargame.fandom.com/wiki/Damage>（fetch 超时；仅搜索摘要，旧表写 “Effect unknown”）。
- WGRD-Mod-Toolkit：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md`（Accuracy=HitProbability，Dispersion 另列）、`units.md`（无 Critical Effects 节）。
- rd_mod：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（只有 CriticModule 映射）。
- 仓内：`docs/modules/02-defense.md` §TCriticalEffect_LimitPrecision / §TCriticalEffectModuleDescriptor；`docs/modules/deep/TCriticalEffectModuleDescriptor.md`、`TCriticalEffect_ReduceSpeed.md`、`TModernWarfareHitRollRule.md`、`TMouvementHandlerHelicopterDescriptor.md`、`TMouvementHandlerAirplaneDescriptor.md`；`docs/UNIT_SCHEMA.md` L390；`docs/NDF_WEAPONS.md` L96–100；`docs/NDF_DATA_GRAMMAR.md`；`docs/UNIT_AUTHORING_GUIDE.md`；`docs/modules/00-overview.md`。

**搜索关键词（未找到字段级文档）**：`TCriticalEffect_LimitPrecision`、`LimitOnMG`、`LimitMachineGun`、`Limitation` + wargame NDF、`Firing computer reset` accuracy、`Weapon officer down` 15%、`Weapon operator injured` 5%、`HUD failure` `Targeting system hit`、`Turret crew injured` accuracy。结论：数值语义来自 readonly.wiki；`LimitOnMG` 方向只能从直升机成对实例与字段名推断，必须实测。
