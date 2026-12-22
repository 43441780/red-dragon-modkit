# TCriticalEffect_DisableShootInMotion · 致命伤·稳定器故障（禁止行进间射击）（深度档案）

> 状态 **needs_test**（3 个实例 / 3 个声明属性 / 全部取值 / 3 条入边 / CE 覆盖 / T-34 链 / T-34 测试陷阱 = 回库确定；**“120 秒内不能行进间开火”是强推测，官方 Damage 页字面写的是移动命中率下降**，未实测）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数与值本轮重算并用断言脚本复核；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_DisableShootInMotion.json](../../../data/modules/deep/TCriticalEffect_DisableShootInMotion.json) · 作者 deep-disableshootmotion · 2026-12-21

## 0. 核心结论（TL;DR）

1. **全库只有 3 个实例**：#47308（ToutTerrain）、#47345（Chenilles，T-34 用）、#48033（Roues）。三者**逐字段完全相同**：`Roll {6:7}`、`TimeOut 120.0`、`Token 923744678723 = "Stabilization malfunctioning"`。全库没有第 4 个，也没有变体。
2. **只声明 3 个属性**：`Roll`、`Token`、`TimeOut`（prop id 728–730）。**没有 `Multiplier`**，也没有 `Limitation`、`Damages` 等任何“强度”字段——旧 `NEEDS_USER.md` 的 “`Multiplier?`” 疑问可以划掉。这是一个**开关式**的限时状态：只能调“多久”和“多容易被抽中”，没法调“多严重”。
3. **它只出现在三张陆地 CE 的 `EffectsOnFront[2]`**：ToutTerrain / Chenilles / Roues 的正面表。`EffectsOnSides` / `EffectsOnRear` / `EffectsFromTerrain` 为 0，海军、直升机、飞机、步兵 CE 的正面表也没有它。覆盖 **1,259 / 2,204 单位（57.1%）**。
4. **它做什么，尚未钉死。** 强倾向的解释：**触发后 `TimeOut` 秒内被当作“没有稳定器”，不能行进间开火；停车仍可正常开火，120 秒后恢复**。依据：类名 `DisableShootInMotion`、只有时长没有精度数值、2014 平衡补丁“无稳定器车辆不能行进间开火”、2016 手册“0%/'None' 不能行进间开火”、韩文 wiki 明确“120 秒内不能行进间射击”。**反证**：Eugen 官方 Damage 页字面是 `Stabilizer hit: Firing accuracy reduced in movement`（仍能开火、移动命中下降）。两者必须用 **DSM-T1** 实测区分。
5. **不要和 `TCriticalEffect_DisableShoot` 混**：DisableShoot（T-34 正面 [4] #47347，`{10:10}` / 60s / `"Weapons jammed"`）是限时**完全不能开火**；本类（T-34 正面 [2] #47345，`{6:7}` / 120s）只针对 **in motion**。测试要同时做“停车开火”和“行进开火”两臂。
6. **T-34 主炮不能当试验台**：T-34 主炮挂载 #70663 / #70664 本来就没写 `TirEnMouvement`（不能行进间射击，T-34 的 filters 里还带 `[STAT] Stationary`）。触发本效果后主炮仍不能移动开火，看不出差别。T-34 上只有同轴机枪 #70665（DShK）能移动射击；要干净验证请用 **Unit_Leopard_2A5 #19295 / Unit_M1A1_Abrams #19390 / Unit_T80BV #19977**（CE 34437，主炮可行进间射击）。
7. **共享很重**：3 个效果对象各恰被 1 张 CE 引用 1 次（对象级无共享、无出边、无未用）；但 CE 表被大量单位共享——#34437 **774** 单位、#34411 **436**、#35338 **49**。原地改 #47345 会波及 774 个单位（含 T-34 系列），只改一台必须 clone CE + 效果 + selector + MH，**两条入边都接 CE′**。

## 1. 一句话 & 在链上的位置

**正面暴击的“稳定器故障”：正面受击发生暴击时，按 `Roll` 抽中它 → 在 `TimeOut` 120 秒内把车辆当作没有稳定器 → 最可能是不能行进间开火（停车仍可开火），到期恢复。** 它只是一个叶子效果对象，不掷暴击概率、不做判定；判定与概率都在别处。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888
 │     (ControllerName='CriticalEffectController', Selection=[#34410])
 │     Default → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles  (774 单位)
 │       └─ EffectsOnFront[2]  #47345 TCriticalEffect_DisableShootInMotion
 │              Roll {6:7}   TimeOut 120.0   Token 923744678723 "Stabilization malfunctioning"
 └─ Modules["MouvementHandler"] → selector #22640
       → TMouvementHandlerLandVehicleDescriptor #36088 (83 单位)
             CriticalEffectModule → #34437   （同 CE；两条路径全库 2,204 单位 0 mismatch）
```

- **触发链**：`TUniteAuSolDescriptor.Modules["CriticModule"]` → `TModuleSelector.Default` → `TCriticalEffectModuleDescriptor` →（暴击后）`EffectsOnFront` 列表里按各效果 `Roll` 选。
- **概率不在本类**：暴击概率在 `TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability`（T-34 两条规则 #94387/#94136 均为 0.01；社区口径“基础 1%”，公式未实测），地形概率在 `TGameplayTerrain.CriticalEffectProbability`（本类不在任何地形表里，地形事件触发不到它）。
- **本类没有出边**（0 条）：3 个属性都不是 `ObjectReference`；在对象页里它没有子模块。

## 2. 声明属性（3/3，schema 与回库一致）

| 属性 | prop id | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---:|---|---:|---|---|
| **`Roll`** | 728 | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 3/3 | 在 CE 的正面表里被抽中的掷骰区间 | 3/3 全为 `{6:7}`；不是概率小数。改时须在 `Bounds {1:10}` 内；见 §2.1 |
| **`Token`** | 729 | `LocalisationHash` | 3/3 | UI 提示文案的哈希 | 3/3 恒 `923744678723` → `"Stabilization malfunctioning"`；判定/效果都别靠它；见 §2.2 |
| **`TimeOut`** | 730 | `Float32` | 3/3 | 持续时间（秒） | 3/3 恒 `120.0`（全库唯一值）；改它只改时长；见 §2.3 |

- `data/reports/schema_reference.json` 对应条目：`objects: 3`，3 个 prop（`Roll` Map 3/3、`TimeOut` Float32 3/3 样例 `120.0`、`Token` LocalisationHash 3/3 样例 `Stabilization malfunctioning`）。与本轮回库完全一致。
- **未声明的属性**：`Multiplier`、`Limitation`、`Damages`、`LossRatio`、`MaxRange`、`LimitOnMG` 等统统没有；3 个对象也都只写了这 3 个属性（无多余、无缺省）。**没有 `ClassNameForDebug`**。
- 数据里 3 个对象的属性书写顺序都是 `Roll`、`Token`、`TimeOut`；Map 实际存储为单对 Int32→Int32。

### 2.1 `Roll`

- 3/3 全为 **`{6:7}`**。类型是 `Map<Int32,Int32>` 的单对（闭区间，包含 6 和 7），**不是** 0.2 / 20 / 6.5。
- 三张带它的正面表结构完全相同：`{5:5} × 2`、`{6:7}`（本类）、`{8:9}`、`{10:10}`；**1–4 段为空**。`{6:7}` 在该表中**唯一、不与其他效果重叠**。
- 掷骰机制是强推测：引擎在 CE.`Bounds {1:10}` 里掷数，落入 lo..hi 就选中。若均匀 d10，正面暴击有 **2/10** 抽中本类；一张正面表 5 条中，`{5:5}` 有两条（同时中还是择一未测），`{10:10}` 一条。
- 改法：保持 `1 ≤ lo ≤ hi ≤ 10` 且不越出 `Bounds {1:10}`。扩区间会提高触发率，但扩进 `{5:5}` / `{8:9}` / `{10:10}` 就与其它效果同区间（重叠时的行为未实测）。想测“必中”，建议 clone CE 后把 `EffectsOnFront` 清到只剩本效果（或至少只留它并 `Roll {1:10}`）。
- **不要以为 Roll 是权重**：同表 `{5:5}` 两条并列、`{10:10}` 多条（侧/后表也有）是原版常态，不是概率和超过 100% 的证据。

### 2.2 `Token`

- 3/3 都是 `923744678723`；用游戏 en 字典（11,992 条）解码为 **`Stabilization malfunctioning`**（“稳定器故障”）。旧 `02-defense.md` 的英文与本轮 CE 档案解码一致。
- 它是官方 Damage 页 **`Stabilizer hit`** 条目的对应用词；与相邻的 `"Weapons jammed"`（DisableShoot）、`"Firing computer reset"`（LimitPrecision）、`"Optical failure"`（ReduceIdentification）区分开。
- **Token 只是 UI 文本（推测）**：本类 3/3 同文案，没有第二文案、没有缺省样本；无法从本类数据单独证明。按同族经验（Token 可换文案不改效果）处理，但是否可省略未测（DSM-T7）。

### 2.3 `TimeOut`

- 3/3 恒 **`120.0`** 秒（全库同值）。同一正面表的其它条目：ReduceIdentification 120s、LimitVision 120s、LimitPrecision 60s、DisableShoot 60s。**120 秒是本类唯一的时长样本**。
- 语义：从正面暴击选中时刻起，120 秒内处于该状态；到期恢复（是否瞬时恢复、计时是否暂停未测）。`TimeOut` 只控时长，不控严重度。
- 改法：直接写秒数（想短测：clone 后 `120→20`，旧 D17 的建议）。**0 / 负数 / 删掉**的运行时行为未知，不要当“立即恢复”。重复触发是刷新、叠时长还是无效未知。

### 2.4 没有 `Multiplier`——这一点很重要

`data/reports/schema_reference.json` 的 `TCriticalEffect_DisableShootInMotion` 只列 3 个 prop；类定义（class id 127）也只有 3 个 prop。**没有 `Multiplier`**。所以：

- 不能通过“调倍率”把本效果从“禁射”改成“轻罚”；要可调命中惩罚，用 **`TCriticalEffect_LimitPrecision`**（有 `Limitation`，T-34 的 #47346 `{8:9}`/60s/0.05，Token `Firing computer reset`）。
- 不能通过“调倍率”把惩罚从 120 秒改成更久；只能改 `TimeOut`。
- 如果看到某处写本类“Multiplier?”，是旧笔记的疑问（`docs/modules/NEEDS_USER.md`），本轮以 schema 为准排除。

## 3. 3 个实例的分布（全量回库）

### 3.1 方向 × CE 矩阵

| CE | _ShortDatabaseName | Front | Sides | Rear | Terrain | 合计 | 使用 CE 的单位数（two paths 0 mismatch） |
|---|---|---:|---:|---:|---:|---:|---:|
| #34411 | CriticalEffectModule_ToutTerrain | 1 | 0 | 0 | 0 | **1** | 436 |
| #34437 | CriticalEffectModule_Chenilles | 1 | 0 | 0 | 0 | **1** | 774 |
| #35338 | CriticalEffectModule_Roues | 1 | 0 | 0 | 0 | **1** | 49 |
| 其余 6 份 CE（Infanterie/BoatMedium/BoatSmall/BoatHeavy/Helico/Airplane） | — | 0 | 0 | 0 | 0 | **0** | — |
| **合计** | | **3** | **0** | **0** | **0** | **3** | **1,259 / 2,204** |

- 三个对象各恰有 **1 条入边**，全部是 `EffectsOnFront[2]`。全库递归扫描所有对象的 ObjectReference：命中这 3 个 id 的边正好 3 条，无其它类/属性入边、无未用对象、无跨 CE 共享。
- **带本类的 CE 覆盖 1,259 / 2,204 单位 = 57.12%**。`Infanterie`（372）、飞机（279）、直升机（262）、三船（10/12/10）等的 CE 没有本类。
- 三份 CE 的 `UnitMovingType`：#34411 = {3: 293, 7: 143}（轮式/两栖轮式）；#34437 = {5: 516, 8: 258}（履带/两栖履带）；#35338 = {2: 49}（轮式）。

### 3.2 逐实例全字段（3/3）

| id | CE | CE 简称 | 方向[idx] | Roll | TimeOut | Token（en / hash） | 该 CE 单位数 |
|---:|---:|---|---|---|---:|---|---:|
| **47308** | 34411 | ToutTerrain | EffectsOnFront[2] | 6–7 | 120.0 | Stabilization malfunctioning / 923744678723 | 436 |
| **47345** | 34437 | Chenilles | EffectsOnFront[2] | 6–7 | 120.0 | Stabilization malfunctioning / 923744678723 | 774 |
| **48033** | 35338 | Roues | EffectsOnFront[2] | 6–7 | 120.0 | Stabilization malfunctioning / 923744678723 | 49 |

- 每个对象 `nprops=3`：`Roll`、`Token`、`TimeOut`；`ClassNameForDebug` 均不存在；无 `Multiplier`、无其它字段。
- **参数签名只有 1 个**：`(Roll {6:7}, TimeOut 120, Token Stabilization malfunctioning)` × 3。三个 id 是三个独立对象，只是值一样；改一个不会改另一个（但会改它所在 CE 的全部单位）。
- `data/editor/project.json` 里只有 T-34 的 `tcriticaleffect_disableshootinmotion_47345`；#47308/#48033 不在当前 project 里。

### 3.3 正面表上下文：三份 CE 的 5 个槽位

三份 CE 的 `EffectsOnFront` 不仅值相同，连类排列都相同；只是 id 各用各的：

| 槽 | 类 | Roll | TimeOut | 其它值 | ToutTerrain #34411 | Chenilles #34437 | Roues #35338 |
|---|---|---|---:|---|---:|---:|---:|
| [0] | ReduceIdentification | 5–5 | 120 | Token `Optical failure` | 47306 | 47343 | 48031 |
| [1] | LimitVision | 5–5 | 120 | MaxRange 6000 | 47307 | 47344 | 48032 |
| **[2]** | **DisableShootInMotion** | **6–7** | **120** | **Token `Stabilization malfunctioning`** | **47308** | **47345** | **48033** |
| [3] | LimitPrecision | 8–9 | 60 | Token `Firing computer reset`，Limitation 0.05 | 47309 | 47346 | 48034 |
| [4] | DisableShoot | 10–10 | 60 | Token `Weapons jammed` | 47310 | 47347 | 48035 |

- 空段：**1–4**（三份表都是）；5 段有两条并列（ReduceIdentification + LimitVision）；6–7 只有本类；8–9 LimitPrecision；10 DisableShoot。
- 所以：**{6:7} 在本表内是独占的**，不会和别的效果同区间；若要更易触发，往相邻空段扩是安全的，往 5/8/9/10 扩就有重叠问题。
- 1–4 段“未抽中则什么也没有”是推测（Roll 空洞），原版不要求铺满。

### 3.4 覆盖单位的“能否行进间射击”（本类的作用面）

| CE | 覆盖单位 | 有 ≥1 个可直接行进间射击的挂载（`TirEnMouvement=True` 且非间瞄） | 无任何这种挂载 |
|---|---:|---:|---:|
| #34411 ToutTerrain | 436 | 197 | 239 |
| #34437 Chenilles | 774 | 587 | 187 |
| #35338 Roues | 49 | **2** | 47 |
| **合计** | **1,259** | **786** | **473** |

- “可直接行进间射击”= 逐单位走 `WeaponManager → TurretDescriptorList → MountedWeaponDescriptorList → Ammunition`，至少一个 `TMountedWeaponDescriptor.TirEnMouvement=True` 且 `TAmmunition.TirIndirect` 非 True。
- 含义：**473 / 1,259 个单位本来就不能行进间开火**（如 2S1 Gvozdika、大量牵引/运输/火箭炮车）。如果本类真是“禁行进间开火”，对它们应该没有可观测作用；不要拿“没变化”当本类无效的证据（DSM-T8）。
- 连 `#35338 Roues` 的 49 个轮式单位里都只有 **2 个** 有移动射击挂载（BOV M86、M8 Greyhound 一类），其余 47 个即使中了本效果也看不出来。

## 4. T-34-85M 的实例与“测试陷阱”

**链**：`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888 → Default → TCriticalEffectModuleDescriptor #34437 CriticalEffectModule_Chenilles → EffectsOnFront[2] → #47345`。同单位 `Modules["MouvementHandler"] → #22640 → TMouvementHandlerLandVehicleDescriptor #36088 → CriticalEffectModule → #34437`。两条路径均为 #34437。`#34437` / `#20888` 各 774 单位；`#36088` / `#22640` 各 83 单位。

- T-34 用的就是 **#47345**（不是 #47308 或 #48033）：`Roll {6:7}`、`TimeOut 120.0`、`Token 923744678723 "Stabilization malfunctioning"`。
- T-34 正面 5 条：`[0] #47343 ReduceIdentification {5:5}/120s "Optical failure"`、`[1] #47344 LimitVision {5:5}/120s MaxRange 6000`、`[2] #47345 DisableShootInMotion {6:7}/120s`、`[3] #47346 LimitPrecision {8:9}/60s Limitation 0.05 "Firing computer reset"`、`[4] #47347 DisableShoot {10:10}/60s "Weapons jammed"`。1–4 段空。
- `data/editor/project.json`：T-34 里有 `tcriticaleffect_disableshootinmotion_47345`，`tcriticaleffectmoduledescriptor_34437.EffectsOnFront` 的第 3 项 `$ref` 就是它。

### 4.1 为什么 T-34 主炮不能验证本类

| 挂载 | 弹药 | Arme | TirEnMouvement | HitRollRule（Hit / WhileMoving / MinHit / MinCrit） |
|---|---:|---:|---|---|
| #70663（主炮，weapon_effet_tag1） | #87905 | 44 | **未写（=不能行进间射击）** | #94387：.40 / .05 / .05 / .01 |
| #70664（主炮 HE，weapon_effet_tag2） | #87906 | 3 | **未写（=不能行进间射击）** | #94387：.40 / .05 / .05 / .01 |
| #70665（同轴 DShK，weapon_effet_tag3） | #81197 | 1 | **True**（另有 TirContinu=True） | #94136：.10 / .05 / .05 / .01 |

- 门槛是挂载的 **`TirEnMouvement`**，不是弹药 `HitProbabilityWhileMoving`。T-34 主炮规则里虽有 .05 的 WhileMoving，但挂载没写 True → **原本就不能行进间开火**（`[STAT]`）。T-34 `TTypeUnitModuleDescriptor.Filters[4]` 里 `Trait: [STAT] Stationary` 甚至出现 ×2（原版重复是常态）。
- 所以：**在 T-34 上用主炮测本类，触发前后都是“不能移动开火”，得不出任何结论**（旧 D17“正面暴击后停车能射、移动不能射”若用主炮会假阳性）。T-34 上唯一能观察到的是 **#70665 DShK 的行进间射击是否被禁**。
- 干净试验车（CE 34437，主炮/全部挂载 TirEnMouvement=True）：
  - `Unit_Leopard_2A5 #19295`（3 个挂载均 True）
  - `Unit_M1A1_Abrams #19390`（4 个挂载均 True：主炮/HE/机枪/机枪）
  - `Unit_T80BV #19977`（4 个挂载均 True：主炮/HE/ATGM/机枪——还能用来测 ATGM 是否被禁）
- 反面样本：`Unit_2S1_Gvozdika #18640`（CE 34437，无任何移动射击挂载）适合验证“对无能力单位是否无感”（DSM-T8）。

## 5. 引用关系与共享

- **出边 0**：`Roll`、`Token`、`TimeOut` 均非 ObjectReference。
- **入边 3 条**：递归扫描全库 126,019 个对象的所有 ObjectReference，命中这 3 个 id 的边正好 3 条，每个对象恰 1 条：
  - `#34411.EffectsOnFront[2] → #47308`
  - `#34437.EffectsOnFront[2] → #47345`
  - `#35338.EffectsOnFront[2] → #48033`
  - 无其它类/属性入边；无孤儿；无跨 CE 共享；三者都是独立对象（值相同而已）。
- **对象级不共享、表级重共享**：
  - `#34437 Chenilles` → **774** 单位（含 T-34 系列），且 `#20888` selector 也 774 单位；`#36088`/`#22640` 各 83 单位。
  - `#34411 ToutTerrain` → **436** 单位；`#35338 Roues` → **49** 单位。
  - 合计 **1,259 / 2,204** 单位（57.12%）的 CE 里有本类；**2,204/2,204** 单位的两条路径（CriticModule selector.Default 与 MH.CriticalEffectModule）0 mismatch。
- **不要原地改**：#34437、#34411、#35338 和三把 selector/MH 都是共享对象。改 #47345 会让全部 774 个 Chenilles 用户同时变化。

## 6. 语义之争：到底“不能开火”还是“移动命中下降”？

### 6.1 两种读法

| 读法 | 内容 | 主要支持 |
|---|---|---|
| **A. 不能行进间开火（本档案主解释，强推测）** | 触发后 120s 内，车体一旦在移动就不能开火（开火命令被拒/无弹丸）；停车可正常开火；到期恢复。即“被当作没有稳定器”。 | 类名 `DisableShootInMotion`；只有时长没有精度参数；2014-07-24 官方补丁“无稳定器不能行进间开火”；2016 手册“0%/'None'=不能行进间开火”；韩文 wiki “120 秒内不能行进间射击”；Fandom “treated as having no stabilizer” |
| **B. 仍能开火，但移动命中率大降** | 触发后可以照常移动射击，但移动命中率大幅下降（可能到最低命中 5% 或 0）。 | Eugen 官方 Damage 页 `Stabilizer hit: Firing accuracy reduced in movement`；Fandom Stabilizer 旧版摘要“None ≈ 5% 命中” |

### 6.2 为什么主解释偏向 A

1. **类名直接**：`TCriticalEffect_DisableShootInMotion` = “禁止行进间射击”，不是 `ReducePrecisionInMotion` / `DisableStabilizer`。Eugen 的 NDF 类名通常就是运行时行为名（`DisableShoot` 也确实是完全禁火）。
2. **没有强度字段**：如果它是“命中率下降 X”，最自然要有 `Limitation` 或 `Multiplier` 一类的字段（对照 `TCriticalEffect_LimitPrecision` 的 `Limitation 0.05`）。本类只有 `Roll`/`Token`/`TimeOut`，是二值开关。当然，也可能“硬编码降到最低 5%”，所以这不是决定性。
3. **“没有稳定器”在这个 Build 里的含义**：2014-07-24 平衡补丁把“无稳定器”的坦克改成**不能行进间开火**（武器带 `[STAT] Stationary`）；2016 手册：Stabilizer 数值 0% 或 “None” 就是 **cannot fire on the move at all**。游戏里 T-34 主炮正是这种状态（挂载 `TirEnMouvement` 未写）。所以“treated as having no stabilizer”很自然等于“不能行进间射击”。
4. **韩文 wiki 的时长逐字对上**：它写 `Stabilizer Malfunction: 120초 동안 기동 간 사격이 불가능해진다`（120 秒内不能行进间射击），正好等于本类 `TimeOut=120`。同一段里其它数值（Firing computer reset 60s→主炮命中 5%、Gearbox 120s→1/4 速度等）都能与 NDF 一一对上，说明这份“WGRD Critical Hits”转述不是瞎写。
5. **官方页可能是旧文案/概括**：Eugen 官方 Damage 页的措辞可能沿用旧版或只是概括；而“无稳定器 = 不能行进间开火”的机制是 2014-07-24 补丁改的。旧文案写“accuracy reduced”未必精确对应现在的运行时。
6. **官方页其它条目也不逐字对应数据**：官方页把 `Restarting 'firing computer'` 写成 `unable to fire until the timer comes to an end`，但 Token 为 `Firing computer reset` 的是 **`TCriticalEffect_LimitPrecision`**（T-34 #47346，`Limitation 0.05`，60s），不是禁火类；韩文 wiki 把它解释为“主炮命中率降到 5%”。官方页只能当概括/旧文，不是逐字运行时规范。

### 6.3 为什么还不能定论

- **Eugen 官方 Damage 页白纸黑字**：`Stabilizer hit: Firing accuracy reduced in movement`。同页其它条目（Jammed weapon、Faulty optics 等）都能对上“不能开火”的读法，不能简单说这页不可信。
- 还有第三种实现可能：**移动中仍可下令/开火，但引擎把命中强制为 0 或最低 5%**（既像 B 又像 A 的观测）、或者 `HitProbabilityWhileMoving` 被运行时置 0。
- 没有源码、没有 NDJSON 之外的运行时证据。本类 3 个实例无一提供“移动/静止”“命中率”相关字段；同样没有“Stabilizer”字段可改。
- 因此：**主解释写进 what_it_does，但 status = needs_test，confidence = 推测**；决定性实验是 DSM-T1（看移动中是否真的射出弹丸，而不是只看命中）。

### 6.4 实测时怎么区分（关键）

- 只观察“命中率”会把“根本不能开火”误以为“命中率 0%”；
- 只观察“是否开火”分不清“不能开火”与“能开火但永远打不中”；
- **DSM-T1 必须同时记录**：开火指令是否被接受/是否有炮口焰、弹道、弹药减少 → 判定“有没有射出去”；再有命中次数 / 命中率 → 判定“射出去后是否准”。
- 如果移动中还能射 → 主解释错；测量命中率是否降到 5% 下限（`MinimalHitProbability` 全库 .05）或 0。
- 如果移动中根本没弹丸 → 支持 A；再看停车是否立刻可射、20 秒后是否恢复。
- 需要同时做停车对照，防止把“原本就不能移动射击”误当成本效果（T-34 主炮陷阱）。

## 7. 社区资料对照

| 来源 | 关键原话 / 摘要 | 对语义的含义 | 等级 |
|---|---|---|---|
| Eugen 官方 Damage 页（本轮 fetch 全文） | `Stabilizer hit: Firing accuracy reduced in movement` | 支持 B（读法：移动命中下降） | 官方，但可能旧/概括 |
| Wargame Fandom Damage（搜索摘要，fetch 超时；GitHub issue 有同句引用） | `Stabilizer Malfunction: Vehicle is treated as having no stabilizer until the timer expires.` | 把本类对应到“稳定器故障”，语义取决于“无稳定器”的后果 | 社区百科 |
| Wargame Fandom Stabilizer（搜索摘要，fetch 超时） | 旧版：`None means … roughly 5% accuracy when firing on the move`；新版：`In Wargame: Red Dragon, values … percentages` | 旧版“无稳定器=约 5%”支持 B；但也可能已过时 | 社区百科（版本不定） |
| Wargame Fandom PTZ-89（搜索摘要） | 无稳定器 ⇒ `it cannot fire on the move` | 现行玩家认知：无稳定器 = 不能行进间开火 → 支持 A | 社区百科 |
| 2014-07-24 官方平衡补丁（Quarter To Three 论坛转引） | `Tanks without stabilizers cannot fire while moving anymore (guns will have the STAT trait in the armory)` | **直接支持 A**：无稳定器 = 不能行进间开火 | 官方补丁转引 |
| Wargame: Red Dragon Mechanics Manual（ResidentMario，2016） | `Stabilizers … range from 0% or "None", in which case the unit cannot fire on the move at all, to 65% … changed to flat hit chance while moving.` | **直接支持 A**：None/0% = 不能行进间开火 | 社区手册（2016，本轮 fetch，相关节已核） |
| Wargame: Red Dragon Internal Mechanics Manual（ResidentMario，2016） | `TirEnMouvement`: Whether or not this weapon can be fired on the move. Null if no (grants the [STAT] tag) … actual moving accuracy is set within HitRollRule. | 机制：`TirEnMouvement` 是移动开火门槛 | 社区手册（2016，本轮 fetch，相关节已核） |
| 읽기전용위키（나무위키 미러）「워게임 시리즈」§4.6（注明参考 WGRD Critical Hits） | `안정장치 오작동(Stabilizer Malfunction): 120초 동안 기동 간 사격이 불가능해진다.` | **直接支持 A**，且 120 秒与本类 `TimeOut` 吻合 | 社区 wiki（转述，本轮全文已读） |
| Steam「200-Page Guide to Wargame: Red Dragon」（搜索摘要） | Accuracy decreases when moving; stabilizer = accuracy when firing on the move; `Units without good stabilizers should not fight on the move … stop to fire.` | 说明 stabilizer 是移动命中的控制项；不直接判本类 | 玩家指南（摘要） |
| WGRD Mod Toolkit（本地 archive） | `TirEnMouvement` = Mount's moving-fire capability；`HitProbabilityWhileMoving` = Base probability while the shooter moves | 数据字段含义；没有本类条目 | 技术文档 |
| 本类专页 / 源码 | 搜索 `TCriticalEffect_DisableShootInMotion`、`DisableShootInMotion`、`Stabilization malfunctioning` 未找到直接说明本类的页面 | 只能组合旁证 | — |

- **结论**：官方页面的 `accuracy reduced` 与 2014 补丁/2016 手册/韩文 wiki 的“不能移动射击”**互相矛盾**；数据本身（类名、无强度字段、`TimeOut=120` 正好匹配韩文 wiki 的 120 秒）更偏向“不能行进间开火”。在实测前不要把它写成定论——这正是 `status: needs_test` 的原因。
- 注意：**“无稳定器 = 不能行进间开火”是 2014-07-24 之后才成立的机制**；Fandom 的旧摘要（约 5% 命中）与官方页可能反映更早版本。当前 Build 131544 的实际行为需 DSM-T1。

## 8. 怎么用 / 怎么改

### 8.1 选模板

| 需求 | 模板 | 说明 |
|---|---|---|
| 履带车（T-34 同款 CE） | `#47345`（Chenilles #34437 的 Front[2]） | T-34-85M 使用；774 单位共享 → 必须 clone |
| 全地形/轮式 | `#47308`（ToutTerrain #34411 的 Front[2]） | 436 单位共享；值同 #47345 |
| 轮式（Roues） | `#48033`（Roues #35338 的 Front[2]） | 49 单位共享；值同 #47345；但只有 2 个用户有移动射击挂载 |
| 想要“完全禁火” | 不要用本类；用 `#47347` TCriticalEffect_DisableShoot | T-34 正面 [4]，{10:10}/60s/"Weapons jammed"；或其它 9 个实例 |
| 想要“可调命中惩罚” | 不要用本类；用 TCriticalEffect_LimitPrecision | T-34 的 #47346 {8:9}/60s/Limitation 0.05 |
| 海/空/直升机/步兵 | 没有原版实例 | 只能自行 clone 后加到 CE 正面表（未验证是否生效） |

### 8.2 NDF 级：只改 T-34 一台（推荐流程）

1. **clone CE** `#34437 → CE′`（保留 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName`、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0`、4 个 Effects 列表的长度/顺序）。
2. **clone 效果** `#47345 → DSM′`，只改 `Roll` / `TimeOut` / `Token`；在 `CE′.EffectsOnFront` 的 [2] 位置把旧引用换成 DSM′。
3. **clone selector** `#20888 → S′`，`S′.Default = CE′`，把 `Unit_T34_85M.Modules["CriticModule"]` 换到 S′。
4. **另一条入边也要接**：clone `TMouvementHandlerLandVehicleDescriptor #36088 → MH′`，`MH′.CriticalEffectModule = CE′`；clone selector `#22640 → S2′`，把 unit 的 `Modules["MouvementHandler"]` 换到 S2′。
5. `python core\unit_editor.py check`（原 project 0 errors / 2 warnings 是原版 GhostManager/Cadavre，不是改坏）。
6. 若想一次改变整族（不推荐），才原地改 `#34437` / `#47345`——会波及 774 单位。

### 8.3 在 `project.json` / `/unit` 页改（当前仓库）

- `data/editor/project.json`（meta.schema=`wargame-rd-131544`）目前是 T-34 整图：1 单位 / 206 模块。其中有 `tcriticaleffect_disableshootinmotion_47345` 和 CE `tcriticaleffectmoduledescriptor_34437`；CE 的 `EffectsOnFront` 第 3 项 `$ref` 指它。
- 命令示例：

```powershell
python core\unit_editor.py clone-module tcriticaleffect_disableshootinmotion_47345 --id g_dsm
python core\unit_editor.py set g_dsm TimeOut 20
# Roll 用对应 set 语法设成 {1:10}；Token 可沿用

python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# 在 /unit 模块页用「接引用 / 移除引用」把 g_ce.EffectsOnFront 的旧项换成 g_dsm；
# 或 set g_ce EffectsOnFront 'json:[...]'（保留其它条目）

python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule '@g_ce'
# 再把 Unit_T34_85M 的 CriticalEffectController → g_ce、MouvementHandlerController → g_mh 重接
python core\unit_editor.py check    # 原项目 0 errors / 2 warnings
```

- `/unit` 页：`Unit_T34_85M` → 模块页 `TCriticalEffectModuleDescriptor #34437` → 点 `EffectsOnFront[2]` 的 `#47345` 进入本类对象页 →「克隆此模块」→ 改 `TimeOut`/`Roll` → 回 CE 页把引用换成克隆体。右侧 KB 显示本档案。
- project 是编辑草稿，**还没有导出回 NDF**；要进游戏仍需导出器/社区工具。2 条 warnings 是原版既有，不是改坏。

### 8.4 常见需求速查

| 想要 | 改什么 | 提示 |
|---|---|---|
| 更短/更久 | `TimeOut`（120→20 / 240） | 秒；0/负数未测 |
| 更容易触发 | `Roll` 扩大（如 {1:10}） | 扩进 5/8/9/10 会与别的效果重叠；想必中就把 CE 前表只留本效果 |
| 换个提示文案 | `Token` hash | UI 文案（推测）；不改效果 |
| 让停车也不能开火 | 改用 TCriticalEffect_DisableShoot（#47347，T-34 正面 [4]） | 本类只针对 in motion；该类有独立 Roll/TimeOut |
| 让移动命中降到一个可调数值 | 用 LimitPrecision / 其它 | 本类没有 Limitation/Multiplier，不可调 |
| 只影响 T-34 | clone 整个链（CE+效果+selector+MH） | #34437/#20888 都 774 单位共享 |
| 把效果放到侧面/后面 | clone 效果并加进 CE′ 的对应 Effects 列表 | 原版没有样本；语义/触发方向待验证 |
| 只测 T-34 行不行 | **不行（主炮）**；用它的 DShK 或换 Leopard 2A5/M1A1/T-80BV | 见 §4.1、DSM-T1/T8 |

## 9. 坑（必须记住）

1. **没有 `Multiplier`、没有 `Limitation`**：只有 `Roll`、`Token`、`TimeOut` 三个声明属性（prop id 728–730）。别照 ReduceSpeed 的模板写 Multiplier；别照 LimitPrecision 的模板写 Limitation。
2. **不是 DisableShoot**：DisableShoot（T-34 #47347，正面 {10:10}/60s/"Weapons jammed"，10 个实例）是限时**完全不能开火**；本类（T-34 #47345，正面 {6:7}/120s/"Stabilization malfunctioning"，3 个实例）只针对**行进**。测本类必须同时测停车与行进两臂。
3. **只在三份陆地 CE 的 `EffectsOnFront[2]`**：ToutTerrain #34411、Chenilles #34437、Roues #35338；Side/Rear/Terrain 全 0；海军/直升机/飞机/步兵/三船 CE 也全 0。加去别处无原版样本。
4. **T-34 主炮不能做试验台**：T-34 主炮挂载 #70663/#70664 本来就没有 `TirEnMouvement`（不能行进间射击，T-34 filters 带 `[STAT] Stationary`，且重复 2 次）。触发后主炮仍不能移动射击 → 假阴性。T-34 上只有 #70665 DShK 可移动射击；干净试验车：Unit_Leopard_2A5 #19295 / Unit_M1A1_Abrams #19390 / Unit_T80BV #19977。
5. **覆盖 1,259/2,204 单位，但只有 786 个有移动射击能力**（34411 197/436、34437 587/774、35338 2/49）；473 个本来就不能移动开火，本效果对它们可能完全无感。Roues 49 个中只有 2 个能移动开火。
6. **CE 表共享很重**：#34437→774 单位（含 T-34）、#34411→436、#35338→49；#20888 也 774；#36088/#22640 各 83。原地改 #47345 会改 774 个单位，必须 clone CE+效果+selector+MH，并同时接两条入边（CriticModule selector 与 MH.CriticalEffectModule）。
7. **`Roll` 是闭区间**：{6:7} 含 6 和 7，不是 6.5，也不是 0.2/20；必须落在 `Bounds {1:10}` 内。三份 CE 的原表 1–4 段空（抽到可能无效果）；5 段两条并列、10 段一条。
8. **3 个实例同值不同 id**：#47308 ToutTerrain、#47345 Chenilles、#48033 Roues。改哪个只影响对应 CE 的用户；别以为改 #47345 影响全部 1,259 台。
9. **`Token` 只是 UI 文本（推测）**：全库仅 `"Stabilization malfunctioning"`；没有第二文案/缺省样本。不要把 Token 当判定依据；是否可删未测。
10. **别把官方页 `accuracy reduced in movement` 当定论**：它与类名、2014 补丁、2016 手册、韩文 wiki 冲突；本档案以“不能行进间开火”为主解释但不写死（needs_test）。实测看“移动中是否真的发射弹丸”，不要只看命中率/只看着弹。
11. **观测方式要同时覆盖两种解释**：只看“有没有开火”分不清“命中率降到 5%/0%”；只看命中率会把“根本不能开火”误判为 0% 命中。DSM-T1 同时记录：是否发射（炮口焰/弹道/弹药减少/开火指令是否被拒）、命中次数、停车时能否开火。
12. **`TimeOut=120` 很长**：同表 LimitPrecision/DisableShoot 只有 60 秒。短测可 clone 后 20s；0/负数/缺省的行为未知，别当“立即恢复”；重复触发刷新/叠加未知。
13. **3/3 都没有 `ClassNameForDebug`**；project 里的 `tcriticaleffect_disableshootinmotion_47345` 只是项目命名。引用靠 id。
14. **别改弹药/命中规则**：`HitProbabilityWhileMoving` 在 `TModernWarfareHitRollRule` 上；`TirEnMouvement` 在挂载上，本效果不修改任何 NDF 弹药/挂载数据。不要为了“模拟本效果”去动它们（想改平衡另说）。
15. **三份 CE 的正面表结构相同但不是同一批对象**：ToutTerrain 用 47306–47310、Chenilles 用 47343–47347、Roues 用 48031–48035；只 clone 其中一个 CE 的效果不会影响另两个。

## 10. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **DSM-T1** | 核心语义：移动中不能开火，还是仍能开火但命中下降（旧 D17 修正版） | 用 Unit_Leopard_2A5 #19295（或 M1A1 #19390 / T80BV #19977）CE 34437。clone CE→CE′、#47345→DSM′；前表只留 DSM′（或原表命中 6–7）；DSM′.Roll→{1:10}、TimeOut 120→20；两条入边接 CE′。正面打到 `Stabilization malfunctioning` 后：A 保持移动尝试开火 0–20s；B 停车尝试开火；20s 后再移动开火。记录弹丸是否射出 + 命中率 + 弹药变化。≥3 次 | 移动中不发射/停车立刻可射/约 20s 恢复 → 支持“不能开火”。移动中仍发射 → 主解释错；量命中率看是否降到 5%/0%。两者都记，不能只看一种 |
| **DSM-T2** | 影响哪些武器 | 用 Unit_T80BV #19977（主炮/同轴/ATGM/高机全部 TirEnMouvement=True）或 M1A1。同上触发后保持移动，逐武器试射；另把主炮挂载的 TirEnMouvement 去掉作对照 | 全部武器都禁 → 单位级 flag；只主炮禁 → 按挂载类型；ATGM([SA]) 仍可发 → 只作用于部分门控；先确认触发前都能移动发射 |
| **DSM-T3** | “in motion”如何判 | 同上（TimeOut 30）；触发后分别尝试：静止/刚起步/低速/前进/倒车/原地车体转向/只转炮塔/目标移动/暂停再开；并测触发瞬间瞄准/开火是否被打断、停车后是否立即解锁 | 只要车体位移/速度>0 就不能开火，停下即可；倒车同前进；原地转向/仅炮塔转动/目标移动不影响；是否“按键就算”按实测记录 |
| **DSM-T4** | TimeOut 边界、计时、重复触发 | clone CE+DSM′（Roll {1:10}）；分别 TimeOut=20 / 0 / −1 / 缺省；测精确恢复时间、静止/暂停是否照常计时；生效期内再触发一次看刷新/叠时长/无效。≥3 次 | 20→约 20s；0/负/缺省未知；静止仍计时→绝对秒数；重复触发可能刷新。原版只有 120s，无边界样本 |
| **DSM-T5** | Roll 语义/空洞/重叠 | clone CE+DSM′：A 只留它 {6:7}；B 只留它 {1:10}；C 只留它 {5:5}；D 保留原版前表 5 条。每臂 ≥30 次正面暴击，统计 `Stabilization malfunctioning` 比例；观察 1–4 空段触发时是否无事发生 | B 必出；A/C ≈20%/10%（若均匀 d10）；D 仅 6–7 出本类，其余出对应效果；比例不符→不是普通 d10 |
| **DSM-T6** | 与 DisableShoot 的区别 | Leopard 2A5/M1A1。A 臂前表只留 clone #47345（DSM′ {1:10}/20s）；B 臂只留 clone #47347（DisableShoot′ {1:10}/20s 或 60s）。正面触发后测静止与移动开火 | A：静止可射、移动不可射；B：静止/移动都不可射。A 若移动仍可射→accuracy 读法；A、B 若一样→本类其实就是完全禁火 |
| **DSM-T7** | Token 是否纯 UI | clone CE+DSM′（{1:10}）。A 把 Token 换成 923744678722（Optical failure）；B 删 Token；C 不改。触发后比较行为、文案、校验 | 效果/时长不变，仅文案变/消失→UI 文案；若删后不加载/不触发→本类必须写 Token（原版无缺省样本） |
| **DSM-T8** | 对无移动射击能力单位是否无感 + T-34 阳性对照 | A：Unit_2S1_Gvozdika #18640（CE 34437，无 TirEnMouvement=True 挂载）；B：Unit_T34_85M #19914（主炮不能移动射击，只有 #70665 DShK 能）。同样 clone CE+DSM′ {1:10}/20s 并接两入边；正面触发后测 A 主炮、B 主炮/DShK 的移动/停车开火 | A 前后无差别（无感）；B 主炮原本就不能移动射，DShK 移动中应被禁、停车可射→证明 T-34 主炮不能当试验台 |
| **DSM-T9** | 方向与同 Roll 重叠 | clone CE，正面留 DSM′ {1:10}；正面/侧面/后方各 ≥20 次暴击；另把 DSM′ Roll 改成与 LimitPrecision 克隆同 {5:5}（或 {8:9}），看是都生效/择一/轮流；再试 DSM′ + DisableShoot′ 同区间 | 只正面触发；同区间可能都生效或择一（未验证）；与 DisableShoot 同时中时被完全禁火覆盖、难分离；同时验证 1–4 空段是否无效果 |

## 11. 未决问题

1. **核心语义**：运行时是“不能开火”还是“仍能开火但移动命中骤降”？官方页 `accuracy reduced in movement` 与类名/补丁/手册/韩文 wiki 冲突 → DSM-T1（实测前主解释为“不能行进间开火”）。
2. **“in motion”判定**：任何速度>0、倒车、原地车体转向、目标移动、暂停/坡道滑动是否算？触发瞬间正在瞄准/开火是否被打断？停车后立刻可射还是需重新瞄准？→ DSM-T3。
3. **武器范围**：主炮/同轴 MG/高机/ATGM（[SA]）/烟幕/间瞄？单位级 flag 还是只锁 TirEnMouvement=True 的挂载/只锁直接射击？→ DSM-T2。
4. **TimeOut 边界与计时**：0/−1/缺省的行为；静止/暂停是否照常计时；重复触发刷新/叠时长/无效；到期恢复是否瞬时？→ DSM-T4。
5. **Roll 精确机制**：是否均匀 d10；{6:7} 是否正好 20%；1–4 空段是否无效果；同区间多条是全部生效/择一/顺序？→ DSM-T5/T9。
6. **Token 是否纯 UI**：换文案/删掉会怎样？本类 3/3 同文案、无缺省样本 → DSM-T7。
7. **对无移动射击能力单位（473/1,259）是否完全无感**：如 2S1、T-34 主炮？T-34 的 DShK 是否就会被禁？→ DSM-T8。
8. **官方 `Stabilizer hit` 是否就严格对应本类**（Token 对得上），还是有另一个未见的运行时机制参与？
9. **引擎实现**：改写 `HitRollRule.HitProbabilityWhileMoving`（NDF 不动、运行时）还是直接锁开火指令？若 DSM-T1 显示移动仍开火，需另测命中率是否落到 5% 下限或 0。
10. 三个实例值相同但 id 不同，是否在所有场合完全等价？是否有未记录的方向/单位差异？
11. 把本类放到 Side/Rear/Terrain 或海空 CE 的表是否仍生效？原版无样本。
12. 重复施加（同表多条/多源）及与其它症状的叠加/优先级？例如同时触发 DisableShoot 时完全禁火是否覆盖本类。
13. 新 clone 的 CE/效果是否要写 `ClassNameForDebug`？本类原版 3/3 都没有；导出器/引擎识别未知（通用问题）。

## 12. 证据 & 来源

**数据证据（本轮 `%TEMP%` 只读脚本，对 `data/ndf/everything.ndfbin` + `core/ndf.py` / `ndf_explore.py` / `schema_reference.py` + 游戏 en 字典 11,992 条重算，并用断言脚本复核通过）**

- 类 id 127，**3 个对象**：#47308、#47345、#48033。声明 3 个属性（prop id 728–730）：`Roll`、`Token`、`TimeOut`。填充分别 3/3；与 `data/reports/schema_reference.json` 的 `objects: 3` / 3 props 一致。
- **逐字段同值**：`Roll` = Map 单对 `{6:7}`；`Token` = 923744678723 → `"Stabilization malfunctioning"`；`TimeOut` = 120.0。3 个对象都只写 3 个属性；均无 `ClassNameForDebug`；无 `Multiplier`（类也不声明）。
- **入边**：全库所有对象所有属性递归扫描，命中这 3 个 id 的 ObjectReference 恰 3 条，各 1 条：`#34411.EffectsOnFront[2]→#47308`、`#34437.EffectsOnFront[2]→#47345`、`#35338.EffectsOnFront[2]→#48033`。无其它入边、无未用、无出边、无跨 CE 共享。
- **覆盖**：`CriticModule→selector.Default` 路径：ToutTerrain 436、Chenilles 774、Roues 49 = **1,259 / 2,204（57.12%）**；`MouvementHandler.CriticalEffectModule` 路径逐单位比对 0 mismatch。三 CE 的 `UnitMovingType`：34411 {3:293, 7:143}、34437 {5:516, 8:258}、35338 {2:49}。
- **正面表上下文**：三份表同构（[0]–[4] 见 §3.3）；`{6:7}` 唯一、无同区间其它效果；1–4 段空。
- **T-34 链**：`#19914 → CriticModule → selector #20888 (Default) → CE #34437 → EffectsOnFront[2] #47345`；`MouvementHandler → #22640 → #36088 → #34437`。`#34437`/`#20888` 各 774 单位；`#36088`/`#22640` 各 83 单位；两条路径 0 mismatch。
- **T-34 武器**：主炮挂载 #70663→#87905（Arme 44）与 #70664→#87906（Arme 3）未写 `TirEnMouvement`（不能移动射击）；同轴 MG #70665→#81197（Arme 1）`TirEnMouvement=True`。规则：主炮 #94387(.40/.05/.05/.01)，MG #94136(.10/.05/.05/.01)。T-34 filters 带 `Trait: [STAT] Stationary` ×2。
- **可移动射击能力**：1,259 覆盖单位中 786 个至少有一门 `TirEnMouvement=True` 的非间瞄直接射击挂载（34411 197/436、34437 587/774、35338 2/49）；473 个没有。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt:8458` `.?AVTCriticalEffect_DisableShootInMotion@IA@Eugen@@`（:8453 基类 `.?AVTCriticalEffect@IA@Eugen@@`）——运行时子类存在。
- **project.json**：唯一 `tcriticaleffect_disableshootinmotion_47345`（Roll `$map [[6,7]]`、Token `$hash 923744678723`、TimeOut 120.0）；CE `tcriticaleffectmoduledescriptor_34437` 的 `EffectsOnFront` 第 3 项 `$ref` 指它。
- **旧浅层复核**：`02-defense.md` 的 3 实例 / 仅 EffectsOnFront / T-34 #47345 {6:7}/120s 全部正确；`NEEDS_USER.md` 的 `Multiplier?` 疑问被 schema 排除（没有这个属性）。

**来源**

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）
- [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) / `.json`（同族深层档案：9 份 CE、T-34 四向全表、两条入边、Roll/Bounds 强推测）
- [TCriticalEffect_ReduceSpeed.md](TCriticalEffect_ReduceSpeed.md) / `.json`（同族档案格式与 clone 流程）
- [TModernWarfareHitRollRule.md](TModernWarfareHitRollRule.md)（HitProbabilityWhileMoving、MinimalCritProbability、T-34 两条规则）
- [TMountedWeaponDescriptor.md](TMountedWeaponDescriptor.md)（TirEnMouvement 是行进间射击门槛，T-34 仅 #70665 为 True；§5.5）
- [TTypeUnitModuleDescriptor.md](TTypeUnitModuleDescriptor.md)（T-34 Filters[4] 含 Trait: [STAT] Stationary ×2）
- `docs/modules/02-defense.md` §TCriticalEffect_DisableShootInMotion（L136–142）、§TCriticalEffectModuleDescriptor（L104–110）、§TCriticalEffect_DisableShoot（L128–134）、§口径与不确定项（L267–275）、D17（L263）
- `docs/modules/00-overview.md` §3；`docs/UNIT_AUTHORING_GUIDE.md` §3.2、§3.5、§3.6；`docs/NDF_DATA_GRAMMAR.md` §4.2；`docs/UNIT_SCHEMA.md` L452；`docs/UNIT_EDITOR.md` §2；`docs/TABLE_EDITOR.md`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`、`weapons.md`、`mounts-loadouts.md`（移动射击/命中字段；无本类条目）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`（CriticModule → TCriticalEffectModuleDescriptor）
- [Eugen 官方 Damage system 页](https://www.wargame-rd.com/en/rd-gameplay-damage.html)（`Stabilizer hit: Firing accuracy reduced in movement`）
- [Wargame: Red Dragon Mechanics Manual（ResidentMario，2016）](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.tex)（Stabilizers 节：“0% or None … cannot fire on the move at all”；“changed to flat hit chance while moving”；Critical Hits 基础 1%）
- [Wargame: Red Dragon Internal Mechanics Manual（ResidentMario，2016）](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex)（TirEnMouvement 定义 / [STAT] 标签 / HitRollRule 四变量）
- [Wargame Fandom Damage](https://wargame.fandom.com/wiki/Damage)（**仅搜索摘要**；fetch 超时；同句见 [ozkriff/zoc issue #233](https://github.com/ozkriff/zoc/issues/233)：`Stabilizer Malfunction: Vehicle is treated as having no stabilizer until the timer expires.`）
- [Wargame Fandom Stabilizer](https://wargame.fandom.com/wiki/Stabilizer)（**仅搜索摘要**：旧版 None≈5%；fetch 超时）；[PTZ-89 页摘要](https://wargame.fandom.com/wiki/PTZ-89)（无稳定器 ⇒ cannot fire on the move）
- [읽기전용위키（나무위키 미러）「워게임 시리즈」§4.6 상태이상](https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88)（`안정장치 오작동(Stabilizer Malfunction): 120초 동안 기동 간 사격이 불가능해진다`；注明参考 WGRD Critical Hits；**本轮 fetch 全文**）
- [Quarter To Three 论坛 2014-07-24 转引补丁](https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/374)（`Tanks without stabilizers cannot fire while moving anymore (guns will have the STAT trait in the armory)`；**本轮 fetch**）
- [Steam 官方讨论「[DLC 1] DEFCON moved from "Soon" to "Imminent"」](https://steamcommunity.com/app/251060/discussions/0/43099721431141669/)（EUG] MadMat，2014-07-17，**仅搜索摘要**：`Tanks without stabilizer cannot fire on the move anymore. You recognize them to the [STAT] trait on their gun`）
- [Steam「200-Page Guide to Wargame: Red Dragon」](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292)（**仅搜索摘要**：accuracy when moving/stabilizer）
- `archive/shelved/reverse_engineering/re_rtti.txt:8453, 8458`
- `data/ndf/everything.ndfbin`、`data/reports/schema_reference.json`、`data/editor/project.json`、游戏 en 字典（`core/game_data.py` + `core/schema_audit.load_dic_index`，11,992 条）
- 搜索关键词（**没找到本类专页/源码说明**）：`TCriticalEffect_DisableShootInMotion`、`DisableShootInMotion wargame`、`Stabilization malfunctioning`、`Stabilizer malfunction 120 seconds wargame`、`wargame red dragon stabilizer critical hit`；`WGRD Critical Hits` 的 Google Docs 原文（docs.google.com/document/d/1cUyJFaJAiMl4WnQMEmGw_D955oEgDUjGwFMnxboZewQ/）fetch 超时，仅通过 readonly.wiki 的转述引用

