# TCriticalEffect_RemoveAmmo · 致命效果·移除弹药（深度档案）

> 状态 **needs_test**（10 实例 / 3 个声明属性 / 取值 / 引用 / 共享 / T-34 链 / Salves 配置 = 回库确定；**LossRatio=损失比例、无 TimeOut 即瞬时** = 官方+社区逐项互证，但未实机；作用哪些 Salves 池、取整、同 Roll 多效果 = 未定）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_RemoveAmmo.json](../../../data/modules/deep/TCriticalEffect_RemoveAmmo.json) · 作者 deep-removeammo · 2026-12-21

## 1. 一句话 & 链上的位置

**“弹药架被打中”的叶子效果。** 它挂在车型级 `TCriticalEffectModuleDescriptor` 的 `EffectsOnFront / EffectsOnSides` 列表里；某次受击被判定暴击后，按 `Roll` 区间抽中它，就**立刻按 `LossRatio` 扣掉单位剩余备弹**：1.0=扣光、0.5=扣一半、0.25=扣四分之一。**它没有 TimeOut，也没有 HP 伤害字段**；掉血量来自同方向、同 Roll 的另一条 `TCriticalEffect_AddDamages`。10 个实例全部在用，7 份 CE 共覆盖 **1,553 / 2,204** 个单位。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888 → Default
 │     → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles（774 单位共享）
 │         EffectsOnSides[4]  #47352  TCriticalEffect_RemoveAmmo  {10:10}  LossRatio 1.0  Token "Ammo internal explosion"
 │         EffectsOnSides[5]  #47353  TCriticalEffect_AddDamages   {10:10}  Damages 2.0   ← 同 Roll 配对，不是本类字段
 └─ Modules["MouvementHandler"] → #22640 → #36088 → CriticalEffectModule → #34437（同对象）
```

- 本类 **只声明 3 个属性**：`Roll`、`Token`、`LossRatio`（prop id 749–751，类内声明顺序 `Roll → Token → LossRatio`）。**没有 `TimeOut`**（不是缺省，是根本未声明）、没有 `Damages`、`Multiplier`、目标武器/池字段。
- **没有出边**：3 个属性都不是 `ObjectReference`；10 个对象全库递归扫描 0 条出边。
- 触发概率不在本类：武器暴击在 `TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability`（T-34 两条规则均为 0.01），地形在 `TGameplayTerrain.CriticalEffectProbability`。本类只是“抽中后发生什么”的叶子。
- 只出现在 **Front 4 条 + Sides 6 条**；Rear 0、Terrain 0；Airplane 与 Infanterie 的 CE 没有本类。

## 2. 声明属性（3/3，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 10/10 | 在 CE 表里被抽中的区间 | `{10:10}`×6、`{9:9}`×3、`{7:9}`×1；全部在 Bounds `{1:10}` 内；不是概率小数。10 条中 9 条与同区间 `AddDamages` 成对。扩成 `{1:10}` = 每次符合方向的暴击都会中（roll 语义成立时）。见 §2.2 |
| **`Token`** | `LocalisationHash` | 4/10 | UI 提示文本哈希 | `Ammo internal explosion`×3、`Ammo box hit`×1；6 条船缺省。**可省，不能拿它判效果**；见 §2.3 |
| **`LossRatio`** | `Float32` | 10/10 | 扣掉的剩余弹药比例（不是保留比例） | 0.25×6、0.5×1、1.0×3；写 0–1 小数。0.25=扣四分之一（期望剩 75%）、0.5=扣半、1.0=扣光。见 §2.1 |

> 对照 schema：`data/reports/schema_reference.json` 的 `TCriticalEffect_RemoveAmmo` = `objects:10`，props `LossRatio`(Float32, 10/10)、`Roll`(Map, 10/10)、`Token`(LocalisationHash, 4/10)。本轮重算一致。  
> 旧 `docs/modules/02-defense.md` 说“10 个实例全部无 TimeOut”只是说实例里没写；更准确是 **`TimeOut` 不在本类声明里**（全库仅 11 个其它 `TCriticalEffect_*` 声明它）。

### 2.1 `LossRatio`：扣多少，不是剩多少

- 取值只有 3 种，没有 0/0.75/0.9：

| LossRatio | 条数 | 实例 | 对应 Token / 社区含义 |
|---:|---:|---|---|
| **0.25** | 6 | 三船：前 `#55265/#55293/#55337`；侧 `#55271/#55299/#55343` | RemoveAmmo 本身无 Token；配对 AddDamages 的 `Explosion in ammo room` / `Ammo box explosion`；社区：失 1/4 弹药 |
| **0.5** | 1 | 直升机 `#55607`（前 [2]） | `Ammo box hit`；社区：失去一半剩余弹药 |
| **1.0** | 3 | 三陆上 `#47315/#47352/#48040`（侧 [4]） | `Ammo internal explosion`；社区：失去全部弹药（并受 2 点伤害，来自配对 AddDamages） |

- **按“损失比例”解**：`新备弹 = 当前剩余 × (1 − LossRatio)`，即扣 `当前剩余 × LossRatio`。社区三种数值正好逐档对应（1.0 全失、0.5 失半、0.25 失四分之一），不是“剩余 = LossRatio”。“保留 25%”会让 1.0 变成保留 100%、0.5 保留一半、0.25 保留四分之一，与 `Ammo internal explosion` 及官方“all remaining rounds are lost”矛盾。
- **本类没有 TimeOut，不能套 LoseFuel 公式**：同名 `LossRatio` 只在 `TCriticalEffect_LoseFuel` 与 `TCriticalEffect_RemoveAmmo` 两个类声明（prop id 748 / 751）；Toolkit 的“零超时→余油=capacity×LossRatio、带 TimeOut→速率=capacity×LossRatio/TimeOut”是燃料篇的；本类没有 `TimeOut`，是立即扣弹药。
- **仍待实测**：扣的是“当前剩余”还是“最大备弹”；小数怎么取整；是所有武器/池都扣，还是像社区说的“一件或多件武器”（见 §5、§10 RM-T1/T2）。

### 2.2 `Roll`：1–10 的闭区间，不是概率小数

| `{lo:hi}` | 条数 | 位置 |
|---|---:|---|
| **7–9** | 1 | Helicopter `#55607`，EffectsOnFront[2] |
| **9–9** | 3 | 三船 `#55271/#55299/#55343`，EffectsOnSides[5] |
| **10–10** | 6 | 三陆上 `#47315/#47352/#48040`，EffectsOnSides[4]；三船 `#55265/#55293/#55337`，EffectsOnFront[6] |

- 全部是单对 `Map<Int32,Int32>`；全部 `1 ≤ lo ≤ hi ≤ 10`；所在 9 份 CE 的 `Bounds` 都是 `{1:10}`。无 `Roll={1:10}` 的原版 RemoveAmmo。
- **9/10 与同表同方向 `TCriticalEffect_AddDamages` 完全同区间**：三陆上 `{10:10}`→2.0；BoatMedium/Heavy 前 `{10:10}`→25.0、侧 `{9:9}`→50.0；BoatSmall 前 `{10:10}`→5.0、侧 `{9:9}`→5.0。只有直升机 `#55607 {7:9}` 无同区间伙伴。
- 因此 `{10:10}` 不应读成“10% 概率”；按同族强推断是 1–10 取整数落在 [lo,hi]（`{10:10}` 为 1/10 档、`{7:9}` 为 3/10 档）。抽样算法未实测（RM-T10）；Roll 本身的语义不是本类声明的，而是 CE 的通用约定，详见 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) §5。

### 2.3 `Token`：只应有 UI 文案作用，而且可省

- 4/10 有值，en 字典（11,992 条）全部解码：
  - `Ammo internal explosion` = `923744678729`（三陆上 `#47315/#47352/#48040`）
  - `Ammo box hit` = `59119659438213`（直升机 `#55607`）
- **6/10 缺省，全部是三船 RemoveAmmo**（`#55265/#55271/#55293/#55299/#55337/#55343`）。它们同 Roll 的 `AddDamages` 带 Token：BoatMedium/BoatHeavy 是 `Explosion in ammo room`（hash 59119659438401），BoatSmall 是 `Ammo box explosion`（hash 59119659438472）。因此“缺 Token”是原版合法形态；提示很可能由配对 AddDamages 的那条显示（未实机）。
- Token 只是文案，不能用它反推效果：RemoveAmmo 的 6 条船 Token 为空却仍正常配置；删 Token 是否只少提示未实测（RM-T5）。

### 2.4 不属本类的字段（别写）

- **`TimeOut` ✗**：未声明。效果是瞬时的；社区 WGRD Critical Hits 引文也明确说 “Some critical hits have no timer and take effect instantly, such as Ammunition Hit and Turbine Failure”。不要写 `TimeOut=0/60` 来“调时长”。
- **`Damages` ✗**：未声明。HP 伤害在配对的 `TCriticalEffect_AddDamages`（T-34 `#47353` Damages 2.0；船 25.0/50.0/5.0）；只改 `LossRatio` 不会改伤害。
- **`Multiplier` ✗**、**目标武器/池索引 ✗**：本类没有任何指向 `TWeaponManagerModuleDescriptor`、`Salves` 或挂载的字段；不能从效果对象上选“只扣主炮/只扣机枪”。

## 3. 10 个实例的全量分布

### 3.1 方向 × CE 矩阵

| CE | id | Front | Sides | Rear | Terrain | 合计 | 使用该 CE 的单位数 | RemoveAmmo 的位置 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| ToutTerrain | 34411 | 0 | 1 | 0 | 0 | **1** | 436 | 侧[4] → #47315 |
| Chenilles（T-34） | 34437 | 0 | 1 | 0 | 0 | **1** | 774 | 侧[4] → #47352 |
| Roues | 35338 | 0 | 1 | 0 | 0 | **1** | 49 | 侧[4] → #48040 |
| BoatMedium | 43388 | 1 | 1 | 0 | 0 | **2** | 10 | 前[6] → #55265；侧[5] → #55271 |
| BoatSmall | 43401 | 1 | 1 | 0 | 0 | **2** | 12 | 前[6] → #55293；侧[5] → #55299 |
| BoatHeavy | 43434 | 1 | 1 | 0 | 0 | **2** | 10 | 前[6] → #55337；侧[5] → #55343 |
| Helico | 43694 | 1 | 0 | 0 | 0 | **1** | 262 | 前[2] → #55607 |
| Airplane | 45192 | 0 | 0 | 0 | 0 | **0** | 279 | — |
| Infanterie | 34537 | 0 | 0 | 0 | 0 | **0** | 372 | — |
| **合计** | | **4** | **6** | **0** | **0** | **10** | **2,204** | |

- 7 份 CE 含 RemoveAmmo，合计覆盖 **1,553 / 2,204** 单位（436+774+49+10+12+10+262）。Airplane（279）与 Infanterie（372）共 **651** 个单位完全不会遇到本类。
- **能碰到的方向**：有 Front 入口的 CE 覆盖 294 单位（船 32 + 直升机 262）；有 Sides 入口的覆盖 1,291 单位（陆上 1,259 + 船 32）；Rear/Terrain 0。32 条船同时拥有前/侧两个入口，故两者之和 1,585 = 1,553 + 32。  
- 按大类：陆上三 CE **1,259** 单位（1.0/侧10:10）；船 **32** 单位（0.25/前10:10+侧9:9）；直升机 **262** 单位（0.5/前7:9）。
- 全部 10 条都有入边、全部可达；**对象级无共享**：每个 RemoveAmmo 恰 1 条入边，无跨 CE、同 CE 两表复用、无孤儿。

### 3.2 10 条全表

`方向[idx]` 是对象在所属 CE 的 `Effects*` 列表下标。

| id | CE | 方向[idx] | Roll | LossRatio | Token（en） | 同 Roll 配对的 AddDamages | 单位 |
|---:|---|---|---|---:|---|---|---:|
| **47315** | ToutTerrain | 侧[4] | 10–10 | 1.0 | Ammo internal explosion | #47316 侧[5] {10:10} 2.0 | 436 |
| **47352** | Chenilles | 侧[4] | 10–10 | 1.0 | Ammo internal explosion | #47353 侧[5] {10:10} 2.0 | 774 |
| **48040** | Roues | 侧[4] | 10–10 | 1.0 | Ammo internal explosion | #48041 侧[5] {10:10} 2.0 | 49 |
| **55265** | BoatMedium | 前[6] | 10–10 | 0.25 | （无） | #55264 前[5] {10:10} 25.0，Token Explosion in ammo room | 10 |
| **55271** | BoatMedium | 侧[5] | 9–9 | 0.25 | （无） | #55270 侧[4] {9:9} 50.0，Token Explosion in ammo room | 10 |
| **55293** | BoatSmall | 前[6] | 10–10 | 0.25 | （无） | #55292 前[5] {10:10} 5.0，Token Ammo box explosion | 12 |
| **55299** | BoatSmall | 侧[5] | 9–9 | 0.25 | （无） | #55298 侧[4] {9:9} 5.0，Token Ammo box explosion | 12 |
| **55337** | BoatHeavy | 前[6] | 10–10 | 0.25 | （无） | #55336 前[5] {10:10} 25.0，Token Explosion in ammo room | 10 |
| **55343** | BoatHeavy | 侧[5] | 9–9 | 0.25 | （无） | #55342 侧[4] {9:9} 50.0，Token Explosion in ammo room | 10 |
| **55607** | Helico | 前[2] | 7–9 | 0.5 | Ammo box hit | （无同区间 AddDamages） | 262 |

- **4 个不同参数签名**：(10–10, 1.0, Ammo internal explosion)×3；(10–10, 0.25, 无)×3；(9–9, 0.25, 无)×3；(7–9, 0.5, Ammo box hit)×1。同值不同对象（如 #47315/#47352/#48040 完全同值）各自独立，改一个不影响别 CE，但影响自己 CE 的全体单位。
- 三船并非一套数：RemoveAmmo 参数相同，但配对的 AddDamages 与 Token 在 BoatSmall 上不同（5.0 / Ammo box explosion）。

## 4. T-34-85M 的唯一实例 `#47352`

**链**：`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888 → Default → #34437 CriticalEffectModule_Chenilles`（774 单位共享；selector 也 774）；同单位 `Modules["MouvementHandler"] → selector #22640 → TMouvementHandlerLandVehicleDescriptor #36088 → CriticalEffectModule → #34437`。`#36088/#22640` 各 83 单位。

| 字段 / 位置 | 值 | 说明 |
|---|---|---|
| 对象 | **#47352** `TCriticalEffect_RemoveAmmo` | T-34 唯一一条本类 |
| 位置 | `#34437.EffectsOnSides[4]` | 仅侧面；Front 5 条、Rear 5 条、Terrain 3 条都没有本类 |
| `Roll` | `{10:10}` | 在 Bounds `{1:10}` 内；若 roll 语义成立，是侧暴击 1/10 档 |
| `LossRatio` | `1.0` | 扣光全部剩余弹药（社区“Ammo Internal Explosion”） |
| `Token` | `923744678729` → `Ammo internal explosion` | 无 TimeOut |
| 同 Roll 配对 | `#47353 TCriticalEffect_AddDamages` 在 `EffectsOnSides[5]`：`{10:10}`、`Damages 2.0`、无 Token | 所以 T-34 侧甲掷到 10 的文件效果是“清空备弹 + 2.0 伤害”（若同区间都触发，见 §7）。只想要清弹时需处理这条 |

- T-34 **正面不会掉弹药**：正面 5 条是 ReduceIdentification / LimitVision / DisableShootInMotion / LimitPrecision / DisableShoot；后、地形也没有本类。它只有侧面 `{10:10}`。
- `data/editor/project.json`（meta.schema=`wargame-rd-131544`）是 T-34 整图：1 单位 / 206 模块，已含 `tcriticaleffect_removeammo_47352`（Roll `{"$map":[[10,10]]}`、Token `{"$hash":923744678729}`、LossRatio 1.0）、配对的 `tcriticaleffect_adddamages_47353`、CE `tcriticaleffectmoduledescriptor_34437`、MH `tmouvementhandlerlandvehicledescriptor_36088`、管理器 `tweaponmanagermoduledescriptor_41579`。

## 5. 与 `Salves` 备弹池 / `LossRatio` 的对应

**RemoveAmmo 不引用任何备弹池对象**；它与 `TWeaponManagerModuleDescriptor` 之间没有边。游戏只能在该单位运行时拿当前备弹来扣。NDF 里能确定的是“备弹池长什么样”，不能确定“这次命中扣哪几个池、扣当前还是最大”。

T-34 的备弹池（`TWeaponManagerModuleDescriptor #41579`，`Salves=[38,10,-1×27]` 共 29 槽；`SalvoIsMainSalvo=[False,False,False,False]`）：

| 槽 | 值 | 使用该槽的挂载 → 弹药 | 说明 |
|---:|---:|---|---|
| 0 | 38 | 炮塔 #53659：挂载 **#70663 → 弹药 #87905（AP）**、**#70664 → 弹药 #87906（HE）**，两者都没写 `SalvoStockIndex`（缺省=0） | **AP 与 HE 共用一个池**；两行显示会一起变。`NbTirParSalves=1`、`AffichageMunitionParSalve=1`，38 个基数即 38 发（实际/卡面同） |
| 1 | 10 | 炮塔 #53660：挂载 **#70665 → 弹药 #81197（DShK 12.7mm）**，`SalvoStockIndex=1` | **10 个基数**；`NbTirParSalves=10`、`AffichageMunitionParSalve=100`、`NbrProjectilesSimultanes=1` → 实际最多 10×10=100 发，卡面 1000 发 |
| 2–28 | -1 | 无挂载 | 空/未用 |

- **`Salves` 是备弹池存量（基数/齐射数），不是一条伤害或时长**。Toolkit：`Ammo pool (SalvoStockIndex)` 选共享存量，“Mounts using the same pool consume it together”；`Pool stock (Salves)`：0=空，-1=未配置。改 `Salves[0] 38→…` 是改备弹容量；改 `LossRatio` 才是改暴击时扣多少比例。
- **无法从本类指定池**：没有字段。T-34 的 1.0 是否把 AP/HE 池 0 与 DShK 池 1 一起清零？社区用的措辞是 “Ammunition Hit: All rounds for **one or more** of the vehicle's weapons is instantly depleted” 与 “Ammo Box Hit: … lose half of their remaining ammo for **one or more** weapons”——暗示可能只作用一（几）件武器，也可能是翻译概括；**必须 RM-T2 实测**。不能先假定“全车所有武器都清空”。
- **计算口径**：若按“当前剩余”的比例，`新量 = 当前剩余 × (1 - LossRatio)`；0.25→剩 75%、0.5→剩 50%、1.0→0。若按“最大备弹”，已打出部分后的扣减会不同（RM-T1 用“先打 5 发 AP 再触发”分辨）。取整也可能因池存量为整数而出现 28/29、7/8 的差别（38×0.75=28.5、10×0.75=7.5）。
- **`Salves` 的单位口径会影响观察**：T-34 池 1 的 10 是“基数”，真正可发 100 发；不要因为看到“10→5”就以为掉 5 发，它可能是 5 个基数=50 发。卡面又按 `AffichageMunitionParSalve` 放大。实验要同时记录实际可发数与卡面数。

## 6. 引用关系与共享

- **出边 0**：Roll / Token / LossRatio 都不是 ObjectReference。
- **入边 10 条**（全库 126,019 个对象、所有属性递归扫描）：10 个 RemoveAmmo 各恰 1 条；全部来自 `TCriticalEffectModuleDescriptor`；Sides 6、Front 4；无其它类/属性入边、无未用对象、无跨 CE/跨表共享。
- **表级共享**（单位数按 `CriticModule → TModuleSelector.Default` 统计，与 `MouvementHandler → handler.CriticalEffectModule` 逐单位对比 **2,204/2,204 一致、0 mismatch**）：

| CE | id | 单位数 | 本类条数 | 备注 |
|---|---:|---:|---:|---|
| Chenilles | 34437 | **774** | 1 | T-34 所在；共享最重 |
| ToutTerrain | 34411 | 436 | 1 | |
| Helico | 43694 | 262 | 1 | 262 个单位共用；共享度仅次于 Chenilles/ToutTerrain |
| Roues | 35338 | 49 | 1 | |
| BoatSmall | 43401 | 12 | 2 | 12 个单位；配对的 AddDamages 伤害（5.0）与 Token（Ammo box explosion）都和 BoatMedium/Heavy 不同 |
| BoatMedium | 43388 | 10 | 2 | |
| BoatHeavy | 43434 | 10 | 2 | |
| Airplane | 45192 | 279 | 0 | 无本类 |
| Infanterie | 34537 | 372 | 0 | 无本类 |

- 合计带 RemoveAmmo 的 CE 覆盖 **1,553 / 2,204**。其中 32 条船同时有前/侧入口；按方向可及单位：Front 294、Sides 1,291。
- 改任何一条原版 RemoveAmmo（如 T-34 `#47352`）会波及整张 CE 的 **774** 单位；要只改一台，必须 clone CE + clone RemoveAmmo，并同时处理 CriticModule 与 MouvementHandler 两条入边（见 §8）。

## 7. 社区资料对照：数值、时机与伤害

| 来源 | 社区说法（原文/译文） | 对应当前 NDF | 对上？ |
|---|---|---|---|
| Eugen 官方 Damage 页 | “**Ammunition compartment hit**: all remaining rounds are lost” | 陆上 `LossRatio 1.0`；船/直升机还有 0.25/0.5 两档；本类无 TimeOut | ✅ 定性 |
| WGRD Critical Hits 引文（zoc issue #233 评论，2016；Fandom 同） | “Some critical hits have no timer and take effect instantly, such as **Ammunition Hit** and Turbine Failure” | `TCriticalEffect_RemoveAmmo` 没有 `TimeOut` 属性；10/10 未写 | ✅ |
| 同上 | “**Ammunition Hit**: All rounds for **one or more** of the vehicle's weapons is instantly depleted” | 陆上 Token `Ammo internal explosion`、`LossRatio 1.0`、无 TimeOut | ✅（“one or more”的范围待测） |
| 同上 / Fandom / Reddit Boot Camp | “**Ammo Box Hit**: Affects helicopters, causing them to lose half of its remaining ammo”（Reddit 加 “for one or more weapons”） | 直升机 `#55607`：Token `Ammo box hit`、`LossRatio 0.5`、Front `{7:9}`、262 单位 | ✅ |
| 나무위키 미러「워게임 시리즈」§4.6（注明参考 WGRD Critical Hits） | “**Ammo Internal Hit**：受 2 的伤害并失去全部弹药” | T-34 `#47352` `LossRatio 1.0` + 同 Roll `#47353` `AddDamages 2.0`；三陆上均如此 | ✅ 同时解释“清弹之外还掉 2 血”是另一条效果 |
| 同上 | “**Ammo Box Hit**：失去一半剩余弹药” | `#55607` `LossRatio 0.5` | ✅ |
| 同上 | “**Explosion in Ammo Room**：25 的伤害并失去四分之一弹药” | BoatMedium/BoatHeavy 的 `Token` 为 `Explosion in ammo room`、`LossRatio 0.25`，配对 AddDamages 正面 25.0、侧面 **50.0**；BoatSmall 为 `Ammo box explosion`、AddDamages **5.0** | 部分：0.25/失 1/4 对上；伤害按游戏当前 NDF 分船型/方向（25/50/5），并非统一 25 |
| Reddit Boot Camp 搜索摘要 | “Ammo Internal Explosion: The unit loses all ammunition and takes huge damage”；“Ammo Box Hit: The unit loses half of their remaining ammo for one or more weapons” | 同上 | ✅ |

- **“LossRatio=损失比例”的旁证**：`0.25` 只出现在船的 `Explosion in ammo room / Ammo box explosion`，社区 Korea wiki 把它写成“失去四分之一弹药”；`0.5` 只配 `Ammo box hit`（失一半）；`1.0` 配 `Ammo internal explosion`（失全部）。三档同时吻合，若按“剩=LossRatio”读，1.0 会变成“全保留”，明显与名字、Token、官方文案都矛盾。  
- **不要被“无 TimeOut”误导**：这是立即效果，不是“0 秒结束”。`TimeOut` 不在本类 schema；旧 `02-defense.md` 的 D20 用“是否立即生效”来设问，答案从 schema 直接确定（instant），剩下的悬念是 LossRatio 的方向与取整。  
- **伤害由独立类承担**：社区说“Ammo Internal Explosion 受 2 伤害”，但 `TCriticalEffect_RemoveAmmo` 的 3 个属性里没有 `Damages`；这 2.0 来自同 Roll `TCriticalEffect_AddDamages #47353`。同样，船的“爆炸”伤害来自配对的 AddDamages，不由本类扣。  
- **来源限制**：官方页只给定性无数字；带数字的 Korea wiki 不是官方，且其船的“25 damage”是概括值（当前 NDF 分 25/50/5）；Fandom/Reddit 这次 fetch 超时，仅用搜索结果摘要；Google Docs 原文 `WGRD Critical Hits` 本次取不到，但 zoc issue #233 的 2016 评论完整引用了它。**所有社区语义都必须用 RM-T 系列在 Build 131544 实机确认。**

## 8. 怎么用 / 怎么改

### 8.1 选模板

| 需求 | 推荐模板（实例） | 说明 |
|---|---|---|
| 陆上/坦克：侧击清空弹药 | **`#47352`**（Chenilles，侧 `{10:10}` / 1.0 / `Ammo internal explosion`）；同值 `#47315`（ToutTerrain）、`#48040`（Roues） | T-34 原版就是 #47352；都带同 Roll 的 `AddDamages 2.0`；三 CE 各 774/436/49 单位 |
| 直升机：失一半剩余弹药 | **`#55607`**（Helico，前 `{7:9}` / 0.5 / `Ammo box hit`） | 无同区间 AddDamages；262 单位 |
| 船：失 1/4 弹药（前） | **`#55265`** BoatMedium、**`#55293`** BoatSmall、**`#55337`** BoatHeavy（前 `{10:10}` / 0.25） | 都无 Token；配对的 AddDamages 才有提示（25/5/25） |
| 船：失 1/4 弹药（侧） | **`#55271`** BoatMedium、**`#55299`** BoatSmall、**`#55343`** BoatHeavy（侧 `{9:9}` / 0.25） | 配对的 AddDamages 50/5/50 |
| 只想“清弹”、不要附带伤害 | 用 #47352 的 CE，但把同 Roll 的 `#47353` 从 CE 列表移除（先 clone CE） | 需要 RM-T4 确认“同区间都触发” |
| 只扣一部分（如 25%） | 在 T-34 上 clone `#47352` 后改 `LossRatio 0.25`；保留或调整配对 AddDamages | 无 TimeOut 可调；0.25 的 T-34 原版没有，但字段是 Float32 |
| 航空器/步兵 | — | Airplane（279）、Infanterie（372）的 CE 没有本类；不能当模板 |

### 8.2 NDF 级：只改 T-34 一台

1. **clone CE** `#34437` → `CE′`（保留 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName`、`Bounds`、`TerrainCriticalEffectTimer 5.0` 和四张表长度/顺序）。
2. **clone RemoveAmmo** `#47352` → `RA′`，改 `Roll` / `LossRatio` / `Token`（Token 可删）。把 `CE′.EffectsOnSides[4]` 的引用从 `#47352` 换成 `RA′`。
3. **clone selector** `#20888` → `S′`，`S′.Default = CE′`，把 `Unit_T34_85M.Modules['CriticModule']` 的 selector 换成 `S′`。
4. **第二条入边也要接**：clone `TMouvementHandlerLandVehicleDescriptor #36088` → `MH′`，`MH′.CriticalEffectModule = CE′`；clone 它的 selector `#22640` → `S2′`，把 unit 的 `Modules['MouvementHandler']` 换到 `S2′`。原版 2,204/2,204 单位两条路径指向同一 CE；#36088/#22640 各 83 单位、#20888 774 单位，不能只改一条。
5. **伤害是另一条对象**：`CE′.EffectsOnSides[5]` 还引用 `#47353 AddDamages 2.0`（同 `{10:10}`）。只想清弹就把这一条从 `CE′` 的列表移除；想保留伤害就原样映射到 CE′（或 clone 后改）。只改 `RA′.LossRatio` 不会改 2.0。
6. `python core\unit_editor.py check`；原 project 是 0 errors / 2 warnings（既有 GhostManager/Cadavre 缺省，不是这次修改造成的）。

### 8.3 当前 `project.json` / `/unit` 页

`data/editor/project.json`（meta.schema=`wargame-rd-131544`）现在含 T-34 整图（1 单位 / 206 模块）。可用对象页从 `Unit_T34_85M` → `CriticalEffectController` 的模块页 `#34437` → `EffectsOnSides[4] #47352` 进入 → 「克隆此模块」→ 改属性 → 回 CE 页用「接引用 / 移除引用」换引用。命令行示例（**本次只读，未执行**）：

```powershell
python core\unit_editor.py clone-module tcriticaleffect_removeammo_47352 --id g_ra
python core\unit_editor.py set g_ra LossRatio 0.25
# 如还要改 Roll：值语法是 JSON，例如 set g_ra Roll 'json:{"$map":[[1,10]]}'
python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# 用 /unit 页「接引用 / 移除引用」把 g_ce.EffectsOnSides 的 #47352 换成 g_ra；
# 若不想掉血，同时移除 g_ce.EffectsOnSides 里的 #47353
python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule @g_ce
# 再用 link / 页面「改默认」：
#   unit 的 CriticalEffectController → g_ce；MouvementHandlerController → g_mh
python core\unit_editor.py check
```

- 当前 project 里 `tcriticaleffect_removeammo_47352` 的值：`{"Roll":{"$map":[[10,10]]},"Token":{"$hash":923744678729},"LossRatio":1.0}`；`tcriticaleffect_adddamages_47353`、`tcriticaleffect_removeammo_47352`、CE `tcriticaleffectmoduledescriptor_34437` 均已在。**project 是草稿，不是 NDF 写回**；要进游戏仍需导出。
- `/unit` 页修改后 KB 会读取本档案（what / how_to_use / key_fields / pitfalls）。如果只想改 `LossRatio` 试验，可只克隆效果与 CE；要绝对不影响原版 T-34 共享表，请把 MH/两条默认也一起 clone（见上）。

### 8.4 常见需求速查

| 想要 | 改什么 | 坑 |
|---|---|---|
| T-34 侧击 100% 清空 | `#47352.Roll {10:10}→{1:10}`（在 CE′ 上） | 原来的 `#47353 AddDamages` 仍为 `{10:10}`；只在 10 档附带 2.0 伤害。要每次都扣血就把 CE′ 里它的 Roll 也改 `{1:10}` |
| 扣 25% 而不是清空 | 克隆 `#47352` 设 `LossRatio 0.25` | 不要写成 25 或 0.75；作用于哪些池/取整未定（RM-T1/T2） |
| 去掉附带 2 血伤害 | clone CE，移除同向同 Roll 的 `#47353 AddDamages` | 不要改 `LossRatio` 期待伤害变化；AddDamages 是独立对象 |
| 改文案 | `Token` 改为另一个 hash，如 `hash:59119659438213`（Ammo box hit） | Token 可省；船 RemoveAmmo 无 Token 用配对 AddDamages 的 Token |
| 让触发更频繁（不总中） | `Roll` 扩大（须在 `{1:10}` 内，留空段不要求） | 同向同区间还有 AddDamages 时必须同步考虑 |
| 直升机的“减半” | 用 `#55607`（0.5/`{7:9}`，前） | 只有 Helico 有，且只在正面；没有配对伤害 |
| 船式 1/4 | 用 `#55265/#55271` 等 | 无 Token；加 Token 需自己给 hash；BoatSmall 的伤害只有 5.0 |
| 改时长 | **本类没有 TimeOut** | 不能设置；立即生效。想要有时长只能改别的效果类型 |

## 9. 坑（必须记住）

1. **`TimeOut` 不在本类**：只声明 Roll / Token / LossRatio。10 个实例没写不是遗漏；别加、别期待有时长。
2. **LossRatio 是“扣多少”**：0.25→扣 25%（剩 75%），不是“剩 25%”；写 0.25 不是 25%。也不是剩余比例。
3. **HP 伤害与扣弹分离**：T-34 的 2.0 伤害在 `#47353 (AddDamages)`；船的 25/50/5 在各自配对的 AddDamages；直升机 #55607 无同区间伤害。改 LossRatio 不影响伤害。
4. **同 Roll 重叠不是巧合**：10 条里 9 条与同方向 AddDamages 同区间；社区对 Ammo Internal Explosion/Explosion in Ammo Room 同时说扣弹 + 伤害，支持“同区间都触发”。若只改 RemoveAmmo 的 Roll，会被保持在同区间的 AddDamages 错配（RM-T4）。
5. **T-34 只在侧面、且只 10 档**：`#47352 #34437.EffectsOnSides[4]`；正面/后/地形无本类。别以为任意方向暴击都掉弹。
6. **对象 1:1，但 CE 重共享**：`#34437` 774 单位、`#34411` 436、`#43694` 262、`#35338` 49、船 10/12/10；带本类 CE 共 1,553 单位。原地改 `#47352` 会改 774 单位；先 clone CE + RA。
7. **两条入边**：原版 2,204/2,204 的 CriticModule selector 与 MH.CriticalEffectModule 指向同一 CE；只改一个是错的。`#36088/#22640` 各 83 单位、`#20888` 774 单位也共享。
8. **不是“全车必清空”**：社区写 “one or more weapons”；对象没有目标池字段。实际可能只作用部分 Salves 池/武器；必须 RM-T2。
9. **与 Salves 没引用边**：T-34 `Salves=[38,10,-1×27]`；池 0=AP+HE 共用 38，池 1=DShK 10 个基数（实际 100 发、卡面 1000）。不能从 RemoveAmmo 指定池；`Salves` 是存量不是比例。
10. **取整/当前量未定**：38×0.75=28.5、10×0.75=7.5；可能 28/29、7/8。先射若干发再触发，才能分清“当前剩余×比例”还是“最大×比例”（RM-T1）。
11. **Token 可省且不是效果**：6 条船 RemoveAmmo 全无 Token；配对 AddDamages 才有 `Explosion in ammo room`/`Ammo box explosion`。别按 Token 判效果，也别把提示文本套到别的效果。
12. **船不是一套数**：BoatMedium/BoatHeavy 的 RemoveAmmo 参数同（.25），但 AddDamages 前 25、侧 50；BoatSmall 的 AddDamages 只 5.0，Token `Ammo box explosion`，别整段照抄。
13. **方向/车型限制**：Front 仅 3 条船 + 1 条直升机；陆上只有 Sides；Rear/Terrain 0；Airplane/Infanterie 0。不要给不存在的方向加模板假设。
14. **缺少/孤立字段**：无 `ClassNameForDebug`；全库 10 个都在用。新克隆的命名 `tcriticaleffect_removeammo_<id>` 只是 project 习惯，不是 NDF 必需。
15. **LossRatio 边界/缺省未知**：全库只有 .25/.5/1.0 且 10/10 都写；0、>1、负、删除后的行为未测（RM-T8）。编辑器不做业务范围校验。

## 10. 实验规格（全部 **not_run**；由 lead 统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **RM-T1** | LossRatio 方向 + 取整（旧 D20 加强版） | 复制 T-34；clone CE→CE′、#47352→RA′；CE′ 侧表换 RA′，暂移除 #47353；RA′.Roll→{1:10}、LossRatio→0.25；两入边接 CE′。A 满弹、B 先打 5 发 AP 再触发、C=.5、D=1.0；记录 AP/HE/MG 池，≥3 次 | A 池 0≈28/29（剩 75%）、MG≈7/8；B 按剩余 33 算≈24/25；.5≈半；1.0=0。若 .25 只剩 9–10 则方向相反；记录取整 |
| **RM-T2** | 一次触发扣哪些武器/池？ | T-34 clone CE+RA′，Roll {1:10}、LossRatio=.5（或 1.0）；侧击后逐次记 AP/HE（共用池 0）与 MG（池 1）的卡面/实际量；复位再打≥8 次。另用 AH-1 的 #55607（.5）复核多武器直升机 | 三者都掉、只主炮掉、只机枪掉，还是随机“一或多件武器”？AP/HE 是否永远同步（支持池级）？决定能否声称“全车清空” |
| **RM-T3** | 是否立即且持续？ | T-34 clone CE+RA′（Roll {1:10}、.25）；触发后 0.2s/1s/5s/60s 采样，不补给；再补给一次；对照不触发 | 首采样即已扣、60s 不回；补给能复原。验证“无 TimeOut=瞬时、非定时漏弹” |
| **RM-T4** | 同 Roll 的 AddDamages 是否一起生效？ | T-34 克隆 CE′；克隆 #47352→RA′、#47353→AD′；两者 Roll 都设 {1:10}；侧击≥10 次看是否每次同时“显示 Ammo internal explosion”且 HP 10→8。另臂 RA′{1:10} vs 原 AD{10:10}，n≥30 统计频率；反向臂 | 臂 1 若每次两者都有→同区间全部触发；臂 2 若 RA 总出、AD 约 1/10→两条独立抽样；若 AD 也总出→同一掷骰命中即都触发 |
| **RM-T5** | Token 是否只 UI、能否删？ | T-34 clone CE+RA′（1.0/{1:10}）；A 把 Token 换为 59119659438213（Ammo box hit）；B 用 rm-prop 删 Token（并移除 #47353，保证无任何 Token）；C 原样 | 效果不变、文案变/无提示；删后仍生效且校验通过（原版 6 条船无 Token）→可选；否则记录校验/日志 |
| **RM-T6** | 直升机 Ammo Box Hit 是否减半、有没有伤害？ | 用 AH-1（CE #43694）；clone CE、#55607→RA′，CE′.EffectsOnFront 换引用，RA′.Roll→{1:10}，LossRatio .5；正面打出≥3 次 | 剩弹按 .5 减半（范围可能只部分武器，见 T2）；无 HP 伤害；文案 Ammo box hit；记录所有武器池 |
| **RM-T7** | 船 0.25 是否“失 1/4”与 Token 配对 | 用 Unit_Chamsuri（BoatMedium）；clone CE #43388、#55271→RA′（侧 {1:10}）；保留/对齐 #55270 AddDamages {9:9}/50，看扣弹、HP、屏幕文字；另测 BoatSmall #55299+#55298（5.0） | 若扣 25%（剩 75%）→与社区一致；若剩 25%→更正方向。配对的 AddDamages 显示 Explosion in ammo room / Ammo box explosion |
| **RM-T8** | LossRatio 边界/缺省 | T-34 clone CE+RA′，Roll {1:10}，只留 RA′（可留 AddDamages 但记录）：依次设 0.0、0.01、0.5、0.75、0.99、1.0、1.5、−0.25 与 rm-prop；各自侧击触发，看校验/崩溃/夹值 | 0=不扣、1=全清；>1 是否 clamp、负值/缺省行为未知；只记录不改判 |
| **RM-T9** | 清空后的后果/补给 | T-34 CE+RA′（1.0/{1:10}）侧击全清后：检查是否全武器无法开火、补给车/FOB 恢复时间与点数、再次命中是否生效、DeathExplosionAmmo 是否不变 | 预期可正常补给、只清当前弹药、无永久损坏/HP 上限变化；若异常记录 |
| **RM-T10** | Roll 闭区间/频率 | T-34 CE+RA′，侧表只留 RA′：臂 {10:10}/{1:10}/{9:9}/{7:9}；高射速机炮侧击累计≥100 次暴击，统计 `Ammo internal explosion` 出现率（先移走同区间 AddDamages） | 预期约 10% / 100% / 10% / 30%（若均匀 d10 闭区间）；否则修正 Roll 语义 |

> 全部测试只在复制品上进行，不启动游戏；由 lead 统一通道执行。当前 **0 条已跑**。旧 `02-defense.md` 的 D20 对应本表 RM-T1。

## 11. 未决问题（open_questions 摘要）

1. **LossRatio 的公式/方向/取整**：扣当前剩余还是最大？0.25 是扣 25% 还是剩 25%？38×0.75 / 10×0.75 怎么取整？（RM-T1；旧 D20 未跑）
2. **一次扣哪些武器/池**：全车所有 Salves 池，还是社区 “one or more weapons” 所说的部分/随机？T-34 的 AP+HE 共用池 0 会同步，MG 池 1 是否单独？（RM-T2）
3. **同 Roll 多效果是否都生效**：9/10 与 AddDamages 重叠；社区描述支持都触发，但本 build 未实测（RM-T4）。
4. **Token 是否纯 UI/删除后的行为**：6 条船无 Token 证明可省，但删掉是否只少提示未测；船是否靠配对 AddDamages 的 Token 显示文字？（RM-T5）
5. **LossRatio 边界与缺省**：0、>1、负值、删除后的行为/是否 clamp（RM-T8）。
6. **重复触发**：已扣过一部分后再中，是对“再剩余”继续扣、还是按最大备弹算？同帧多次命中怎样叠加？
7. **Salves 基数 vs 实际发数 vs 卡面**：0.25 扣的是池存量（机枪基数 10）还是实际可发弹（100）？卡面（1000）怎么变？（RM-T1/T2）
8. **清空后的联动**：是否自动切武器、是否永久无法开火、普通补给能否恢复、再次命中是否仍生效（RM-T9）。
9. **船的社区伤害值与 NDF 不同**：Korea wiki 概括“Explosion in Ammo Room=25 伤害”，当前 NDF BoatMedium/Heavy 正面 25、侧面 50，BoatSmall 是 5.0 + `Ammo box explosion`；这是方向差异还是来源简化？伤害由独立 AddDamages 控制。
10. **直升机的“一或多件武器”**：`#55607` LossRatio=0.5 到底扣一半的全车弹还是只某件武器？（RM-T6/T2）
11. **是否允许只对某池生效**：本类无目标字段；若引擎是“随机挑池”，能否通过别的对象/配置控制？未见文档。
12. **新克隆对象命名**：全库 10 个均无 `ClassNameForDebug`；project 的 `tcriticaleffect_removeammo_<id>` 是项目命名，导出后引擎如何识别未验证。

## 12. 证据 & 来源

**数据证据（本轮 `%TEMP%` 只读脚本，对 `data/ndf/everything.ndfbin` + `core/ndf.py` / `ndf_explore.py` / `schema_audit.py.load_dic_index('us')` / `game_data.py` / `schema_reference.json` / `project.json` 重算）**

- 类 id 133，**10 个对象**；3 个声明属性（prop id 749–751）：`Roll`、`Token`、`LossRatio`。填充 Roll 10/10、Token 4/10、LossRatio 10/10。与 `data/reports/schema_reference.json` 的 10 objects / 3 props 一致；无其它已写属性。全库只有 `TCriticalEffect_LoseFuel` 与 `TCriticalEffect_RemoveAmmo` 声明 `LossRatio`（prop id 748/751）；`TimeOut` 在 11 个其它 `TCriticalEffect_*` 类里，**不在本类**。
- 10 个 id：`47315, 47352, 48040, 55265, 55271, 55293, 55299, 55337, 55343, 55607`（升序）；逐条位置/值见 §3.2 与 JSON `instances`。
- 取值：LossRatio `0.25×6, 0.5×1, 1.0×3`；Roll `{10:10}×6, {9:9}×3, {7:9}×1`；Token `Ammo internal explosion`×3（923744678729）、`Ammo box hit`×1（59119659438213）、缺省×6。4 个参数签名。
- 入边：递归扫描 126,019 对象全部 ObjectReference，命中 10 个 id 共 **10 条**、每对象恰 1 条；Sides 6 / Front 4；全来自 `TCriticalEffectModuleDescriptor`；无其它类/属性、无孤儿、无跨 CE 共享；10 个对象 0 出边。
- 精确入边：`34411[侧4]=47315`、`34437[侧4]=47352`、`35338[侧4]=48040`、`43388[前6]=55265`、`43388[侧5]=55271`、`43401[前6]=55293`、`43401[侧5]=55299`、`43434[前6]=55337`、`43434[侧5]=55343`、`43694[前2]=55607`。
- CE 单位覆盖：34411=436、34437=774、35338=49、43388=10、43401=12、43434=10、43694=262；45192=279 与 34537=372 为 0；含本类 CE 合计 1,553/2,204。按方向入口（CE 级，重叠 32 船）：Front 294、Sides 1,291。两条单位入边逐单位比较 **2,204/2,204 一致，0 mismatch**。
- T-34：`#19914 → #20888 → #34437`（774 单位）；`#22640 → #36088 → #34437`（同对象）。`#34437.EffectsOnSides[4] #47352` = Roll {10:10}、LossRatio 1.0、Token 923744678729='Ammo internal explosion'、无 TimeOut；`[5] #47353 AddDamages` = {10:10}、2.0；其余方向无本类。
- 同 Roll 9/10 配对 AddDamages 的完整 list：陆上 #47315+#47316、#47352+#47353、#48040+#48041（均 2.0）；BoatMedium #55265+#55264（前 25.0）、#55271+#55270（侧 50.0）；BoatSmall #55293+#55292（前 5.0）、#55299+#55298（侧 5.0）；BoatHeavy #55337+#55336（前 25.0）、#55343+#55342（侧 50.0）。对方 Token：Explosion in ammo room（59119659438401）/Ammo box explosion（59119659438472）。直升机 #55607 无同区间 AddDamages。
- T-34 备弹：manager #41579，`Salves=[38,10,-1×27]`、`SalvoIsMainSalvo=[False×4]`；`#70663→#87905`（AP）与 `#70664→#87906`（HE）均未写 `SalvoStockIndex`（=0），共用 `Salves[0]=38`；`#70665→#81197`（DShK）`SalvoStockIndex=1` 用 `Salves[1]=10` 个基数（NbTir 10、Affichage 100、实际 100/卡面 1000）。RemoveAmmo 没有指向 #41579/#87905/#87906/#81197 的引用。
- `data/editor/project.json`：meta `wargame-rd-131544`；1 单位 / 206 模块；`tcriticaleffect_removeammo_47352` 的值为 `{"Roll":{"$map":[[10,10]]},"Token":{"$hash":923744678729},"LossRatio":1.0}`；含配对 `tcriticaleffect_adddamages_47353`、CE `tcriticaleffectmoduledescriptor_34437`、MH `tmouvementhandlerlandvehicledescriptor_36088`、WM `tweaponmanagermoduledescriptor_41579`。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt:8461` 有 `.?AVTCriticalEffect_RemoveAmmo@IA@Eugen@@`；本次未做反汇编取公式。

**来源**

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案字段标准）
- [02-defense.md](../02-defense.md) §TCriticalEffect_RemoveAmmo（L160–166）、§TCriticalEffectModuleDescriptor（L104–110）、§口径与不确定项（L267–275）——旧浅层；计数复核通过，并更正 TimeOut 的表述
- [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) / `.json`（同族 CE 深层档案：9 份 CE 与四向全表、Bounds、两条入边）
- [TCriticalEffect_ReduceSpeed.md](TCriticalEffect_ReduceSpeed.md) / `.json`（同族 Roll/Bounds 强推测、同一 CE 表的单位覆盖与共享口径）
- [TAmmunition.md](TAmmunition.md) / `.json`、[TWeaponManagerModuleDescriptor.md](TWeaponManagerModuleDescriptor.md) / `.json`、[TMountedWeaponDescriptor.md](TMountedWeaponDescriptor.md) / `.json`（T-34 弹药、Salves 29 槽、SalvoStockIndex 选池、MinimalCritProbability）
- `docs/modules/00-overview.md` §3/§4（共享是常态、Salves 口径）；`docs/UNIT_AUTHORING_GUIDE.md` §3.2/§3.5/§3.6、§4；`docs/NDF_DATA_GRAMMAR.md` §4.2；`docs/UNIT_SCHEMA.md` L401；`docs/UNIT_EDITOR.md` §2；`docs/TABLE_EDITOR.md`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md`（`Ammo pool (SalvoStockIndex)` selects shared salvo stock；`Pool stock (Salves)`：zero empty，-1 unstocked）；`weapons.md`（NbTirParSalves、AffichageMunitionParSalve、MinimalCritProbability）；`movement-sensors.md` §Fuel（LossRatio/TimeOut 仅燃料）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`（CriticModule → TCriticalEffectModuleDescriptor，2,204）
- `archive/shelved/bigmek_data/schema/property_classification.json`（旧自动统计：objects 10，properties LossRatio/Roll/Token；仅旁证）
- [Eugen 官方 Damage 系统页](https://www.wargame-rd.com/en/rd-gameplay-damage.html)（fetch OK；`Ammunition compartment hit: all remaining rounds are lost`）
- [zoc issue #233 的 2016 评论（WGRD Critical Hits 引文，API 全文）](https://github.com/ozkriff/zoc/issues/233#issuecomment-244720655)（`no timer ... instantly, such as Ammunition Hit and Turbine Failure`；`All rounds for one or more ... instantly depleted`；`Ammo Box Hit ... lose half of its remaining ammo`）
- [Wargame Fandom「Damage」](https://wargame.fandom.com/wiki/Damage)（本次 fetch 超时；搜索摘要给同款文案）
- [읽기전용위키(나무위키 미러)「워게임 시리즈」§4.6 상태이상](https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88)（已取全文：Ammo Internal Hit 2 伤害+全部弹药；Ammo Box Hit 失一半；Explosion in Ammo Room 25 伤害+失 1/4）
- [Reddit r/wargamebootcamp「Boot Camp guide: 2.1」](https://www.reddit.com/r/wargamebootcamp/comments/4xiyik/boot_camp_guide_21_basic_combat_mechanics/)（仅搜索摘要；镜像 fetch 超时）
- `archive/shelved/reverse_engineering/re_rtti.txt:8461`
- `data/ndf/everything.ndfbin`、`data/reports/schema_reference.json`、`data/editor/project.json`、游戏 en 字典（11,992 条）、`core/` 只读脚本
- 搜索关键词（未找到该类专页/源码）：`TCriticalEffect_RemoveAmmo`、`RemoveAmmo Wargame`、`LossRatio Wargame Red Dragon`、`Ammo internal explosion`、`Ammo box hit`、`Ammunition compartment hit`、`WGRD Critical Hits`
