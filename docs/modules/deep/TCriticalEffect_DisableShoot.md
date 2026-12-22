# TCriticalEffect_DisableShoot · 致命伤·禁用射击（限时停火）（深度档案）

> 状态 **needs_test**（10 实例 / 3 个声明属性 / 填充 / 引用 / 共享 / T-34 / Roll 单点独占 = 回库确定；**“限时禁止开火”** 由类名 + 官方 Damage 页 + 社区数字互证；**Roll 的抽签算法、停火覆盖哪些武器、BoatSmall crew token 是否同时停移动 = 推测/未测**，全部 tests not_run）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本轮回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_DisableShoot.json](../../../data/modules/deep/TCriticalEffect_DisableShoot.json) · 作者 deep-disableshoot · 2026-12-21

## 1. 一句话 & 在链上的位置

**限时停火。** 它挂在车型级 `TCriticalEffectModuleDescriptor` 的 `EffectsOnFront` / `EffectsOnSides` 列表里；某次受击暴击按 `Roll` 抽中它后，在 `TimeOut` 秒内禁止单位开火，到期恢复。**10 个实例全部在用**，Roll 都是**单点且独占**（`{4:4}` / `{6:6}` / `{10:10}`），TimeOut 10–60 秒。官方 Damage 页写得很直接：**Jammed weapon: the weapon cannot be used until the timer comes to an end**；直升机/船的对应提示也是“不能射击 / 不能使用武器”。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888
 │     Default → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles
 │       EffectsOnFront = [
 │         [0] #47343 ReduceIdentification   {5:5}  120s   Optical failure
 │         [1] #47344 LimitVision            {5:5}  120s   —
 │         [2] #47345 DisableShootInMotion   {6:7}  120s   Stabilization malfunctioning
 │         [3] #47346 LimitPrecision         {8:9}   60s   Firing computer reset
 │         [4] #47347 DisableShoot           {10:10} 60s   Weapons jammed   ← 本类
 │       ]   （1–4 段为空；5/5 有两条；10/10 仅此一条）
 └─ Modules["MouvementHandler"] → selector #22640 → #36088 → CriticalEffectModule → #34437（同对象）
```

- **10 个对象**（类 id 129），是 `TCriticalEffect_*` 家族 15 类 133 个叶子效果之一；**7/9 份 CE** 有它，覆盖 **1,553/2,204** 个单位。
- **概率不在本类**：战斗暴击概率在 `TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability`（旧档 T-34 为 0.01），地形概率在 `TGameplayTerrain.CriticalEffectProbability`。本类只是“抽中后发生什么”的叶子。
- **本类只声明 3 个属性**：`Roll`、`Token`、`TimeOut`（prop id 735/736/737，按声明顺序）。**没有** `Multiplier` / `LossRatio` / `Limitation` / `Damages` / `LimitOnMG` 等字段：它不减速、不扣血、不清弹药、不降精度。
- **没有出边**（3 个属性都不是 ObjectReference）；引用全是 CE 列表 → 本类实例。
- **与 `TCriticalEffect_DisableShootInMotion` 是两类**：后者 3 个实例全在正面、恒 120s、Token `Stabilization malfunctioning`（T-34 #47345）。T-34 正面两条都有，但 Roll 不同（6–7 vs 10）。

## 2. 声明属性（3/3，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 10/10 | 在 CE 表里被抽中的区间 | 10 条全部是**单点** `{lo:hi}`（lo=hi）：10–10×4、6–6×3、4–4×3；全部独占、无重叠。不是概率小数。见 §3.3 |
| **`Token`** | `LocalisationHash` | 10/10 | 屏幕上的暴击提示文本哈希 | 6 个文本（`Weapons jammed`×3、`Fire in arms room`×2、`Weapon system reboot`×2、`Turret crew unconscious`×1、`Turret crew losses`×1、`Fire control malfunctioning`×1）；只影响文案（推测）。见 §3.4 |
| **`TimeOut`** | `Float32` | 10/10 | 停火持续时间（秒） | 10–60 秒：60×6、15×2、30×1、10×1。想更久加大；0/负数/缺省未测（DS-T3） |

### 2.1 三个属性的读法

- **`Roll` 是区间不是概率**：10 条全部 lo=hi，且逐 CE/方向检查**没有任何其它效果与它同点**。若引擎对 `Bounds {1:10}` 均匀掷 d10，则每条的条件概率是 1/10 = 10%。T-34 正面只有 10 这一个点给本类。
- **`Token` 只是 UI 文案（推测）**：本类 10/10 都填、无缺省样本；同一 hash 可被多个 CE 共用（`Weapons jammed` = 923744678725 由三张陆上 CE 共用）。不要拿 Token 判类：T-34 的 `Firing computer reset` 是 LimitPrecision，`Stabilization malfunctioning` 是 DisableShootInMotion。
- **`TimeOut` 是秒数，不是概率/次数**：原版全填、10–60 秒，最短样本是 BoatSmall 侧表的 10 秒。本类没有强度、叠层、刷新字段。重复触发/边界行为未测。

### 2.2 Token 的完整文本（6 个，en 字典 11,992 条全部解码）

| Token（en） | 次数 | hash | 出现位置（CE / 方向） | 对应 TimeOut |
|---|---:|---:|---|---|
| Weapons jammed | 3 | 923744678725 | ToutTerrain / Chenilles / Roues，均 Front[4] | 60 |
| Fire in arms room | 2 | 59119659438345 | BoatMedium / BoatHeavy，均 Front[2] | 15 |
| Weapon system reboot | 2 | 59119659438344 | BoatMedium / BoatHeavy，均 Sides[1] | 60 |
| Turret crew unconscious | 1 | 59119659438465 | BoatSmall，Front[2] | 30 |
| Turret crew losses | 1 | 59119659438468 | BoatSmall，Sides[1] | 10 |
| Fire control malfunctioning | 1 | 59119659438214 | Helico，Front[3] | 60 |

- T-34 用到的唯一一条：`Weapons jammed`（hash **923744678725**）。
- 这 6 个 hash 在全部 133 个 `TCriticalEffect_*` 对象中**只被这 10 个 DisableShoot 实例使用**（不跨类复用文本）。
- 同大类里的近义文本不要混：`Firing computer reset`（923744678724，LimitPrecision，3 条）、`Stabilization malfunctioning`（923744678723，DisableShootInMotion，3 条）、`Optical failure`（923744678722，ReduceIdentification，3 条）——哈希连续但类不同。
- Token 对照社区：`Weapons jammed` ↔ 车辆 *Weapon Jammed*（60s，不能使用武器）；`Fire in arms room` ↔ 舰船 *Fire in Arms Room*（15s，不能射击）；`Weapon system reboot` ↔ 舰船 *Weapon System Reboot*（60s，不能射击）；`Fire control malfunctioning` ↔ 直升机 *Firing Computer Reset*（60s，不能射击，wiki 用语）。`Turret crew losses/unconscious` 在 wiki 通用舰船列表里查不到。详见 §6。

## 3. 10 个实例的分布（全量回库）

### 3.1 方向 × CE 矩阵

| CE | Front | Sides | Rear | Terrain | 合计 | 使用该 CE 的单位数 |
|---|---:|---:|---:|---:|---:|---:|
| `#34411` ToutTerrain | 1 | 0 | 0 | 0 | **1** | 436 |
| `#34437` Chenilles（T-34） | 1 | 0 | 0 | 0 | **1** | 774 |
| `#35338` Roues | 1 | 0 | 0 | 0 | **1** | 49 |
| `#43388` BoatMedium | 1 | 1 | 0 | 0 | **2** | 10 |
| `#43401` BoatSmall | 1 | 1 | 0 | 0 | **2** | 12 |
| `#43434` BoatHeavy | 1 | 1 | 0 | 0 | **2** | 10 |
| `#43694` Helico | 1 | 0 | 0 | 0 | **1** | 262 |
| `#45192` Airplane | 0 | 0 | 0 | 0 | **0** | 279 |
| `#34537` Infanterie | 0 | 0 | 0 | 0 | **0** | 372 |
| **合计** | **7** | **3** | **0** | **0** | **10** | **2,204** |

- 10 条全部有入边、全部可达（无未用/孤儿）；**没有任何一个 DisableShoot 被两个 CE 或同 CE 两个列表共享**（10 条边 → 10 个不同对象，各 1 次）。
- **带 DisableShoot 的 CE 覆盖 1,553 / 2,204 个单位**：436+774+49+10+12+10+262。Airplane（279）与 Infanterie（372）合计 **651** 个单位完全没有停火效果。
- **Rear 与 Terrain 全库都是 0**；Front 7 条（三陆上 + 三船 + 直升机的各一条）、Sides 3 条（仅三船各一条）。T-34 只有正面 1 条。
- 这 1,553 个 DS 覆盖单位中 **1,357 有 WeaponManager、196 没有**（全库 2,008/2,204 有 WM；没有 WM 的 196 个单位恰好全在这 7 份 CE 内）。这 196 个（补给/运输等）多半永远用不到 DS（推测）。
- 「单位数」是按 `TUniteAuSolDescriptor.Modules["CriticModule"] → TModuleSelector.Default` 统计；用 `MouvementHandler.CriticalEffectModule` 独立统计也是同一组数，2,204/2,204 单位 **0 mismatch**。

### 3.2 TimeOut 分布

| 秒 | 条数 | 出现在哪里（id / Token） |
|---:|---:|---|
| 10 | 1 | BoatSmall 侧 `#55295` `Turret crew losses`（全库最短） |
| 15 | 2 | BoatMedium 前 `#55261`、BoatHeavy 前 `#55333` `Fire in arms room` |
| 30 | 1 | BoatSmall 前 `#55289` `Turret crew unconscious` |
| 60 | 6 | 三陆上 `#47310/#47347/#48035`（Weapons jammed）+ BoatMedium/BoatHeavy 侧 `#55267/#55339`（Weapon system reboot）+ Helico `#55608`（Fire control malfunctioning） |

范围 **10–60 秒**。按方向：Front {10,15,30,60}、Sides {10,60}。T-34 是 **60**。社区给的四类数值（Weapons jammed 60 / Fire in arms room 15 / Weapon system reboot 60 / 直升机 fire-control 60）与本表逐项吻合。

### 3.3 Roll 分布

| {lo:hi} | 条数 | 出现在哪里（id / CE / 方向） |
|---|---:|---|
| 4–4 | 3 | 三船 Sides[1]：`#55267`（BoatMedium）、`#55295`（BoatSmall）、`#55339`（BoatHeavy） |
| 6–6 | 3 | 三船 Front[2]：`#55261`（BoatMedium）、`#55289`（BoatSmall）、`#55333`（BoatHeavy） |
| 10–10 | 4 | 三陆上 Front[4] `#47310/#47347/#48035` + 直升机 Front[3] `#55608` |

- 10/10 是**单对 Int32→Int32 Map**，全部 `lo=hi`，全部在 `Bounds {1:10}` 内；**9 个 CE 的 Bounds 全为 `{1:10}`**。
- **全部独占**：逐条比较其所在 CE/同方向的所有效果，DS 的 roll 与任何其它效果都不相交（0 重叠）。原版没有“同点并列”的 DS 样本。
- 同一个 roll 点被同一 CE 的其它方向使用不相关（方向表各自独立）。例如 BoatMedium 的 6 只用于 Front，侧表 6 属于 `Water ingress`。
- 分 CE 看，T-34 正面覆盖 5–10（`{5:5}×2`、`{6:7}`、`{8:9}`、`{10:10}`），1–4 空；船前 4–10（1–3 空）、船侧 3–10（1–2 空）、直升机前 5–10（1–4 空）。这些空档是**整张表的**空档，不只是 DS 的。
- **Roll 是区间不是概率**：`{4:4}` 是 1 个结果点（若 d10 则 10%），不是 0.4 或 4%。精确抽样算法未实测（DS-T2）。

### 3.4 Roll/Token 组合签名

10 条只有 **6 个**不同 `(Roll, TimeOut, Token)` 组合：

| (Roll, TimeOut, Token) | 条数 | id |
|---|---:|---|
| (10:10, 60, Weapons jammed) | 3 | 47310, 47347, 48035 |
| (10:10, 60, Fire control malfunctioning) | 1 | 55608 |
| (6:6, 15, Fire in arms room) | 2 | 55261, 55333 |
| (6:6, 30, Turret crew unconscious) | 1 | 55289 |
| (4:4, 60, Weapon system reboot) | 2 | 55267, 55339 |
| (4:4, 10, Turret crew losses) | 1 | 55295 |

**同值≠同一对象**：三条陆上 DS 参数完全一样，但是三个 id、各被自己的 CE 引用一次；BoatMedium 与 BoatHeavy 的两对也同值但 id 不同。改一个 id 不会改另一个，却会影响它所在 CE 的所有单位。

### 3.5 10 个实例全表

`方向[idx]` 中的 idx 是该对象在 CE 对应 `Effects*` List 的下标。

| CE（简称） | 方向[idx] | id | Roll | TimeOut | Token（en） | 单位 |
|---|---|---|---:|---:|---|---:|
| ToutTerrain | 前[4] | 47310 | 10–10 | 60 | Weapons jammed | 436 |
| Chenilles | 前[4] | 47347 | 10–10 | 60 | Weapons jammed | 774 |
| Roues | 前[4] | 48035 | 10–10 | 60 | Weapons jammed | 49 |
| BoatMedium | 前[2] | 55261 | 6–6 | 15 | Fire in arms room | 10 |
| BoatMedium | 侧[1] | 55267 | 4–4 | 60 | Weapon system reboot | 10 |
| BoatSmall | 前[2] | 55289 | 6–6 | 30 | Turret crew unconscious | 12 |
| BoatSmall | 侧[1] | 55295 | 4–4 | 10 | Turret crew losses | 12 |
| BoatHeavy | 前[2] | 55333 | 6–6 | 15 | Fire in arms room | 10 |
| BoatHeavy | 侧[1] | 55339 | 4–4 | 60 | Weapon system reboot | 10 |
| Helico | 前[3] | 55608 | 10–10 | 60 | Fire control malfunctioning | 262 |

- 三船（#43388/#43401/#43434）的两条 DS 恰好占前[2] 与侧[1]；三陆上占前[4]；直升机占前[3]。**前[4] / 侧[1] 等是列表下标，不是 Roll 值**。
- 三陆上与直升机都是 `10–10`，所以通常的“最后一档（10）给最重效果”在本类体现为 60s 武器卡死；三船则把 6 档和 4 档分给 Fire in arms room / Weapon system reboot / crew token。

## 4. T-34-85M 的那 1 条 DisableShoot

**链**：`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888 → Default → TCriticalEffectModuleDescriptor #34437 CriticalEffectModule_Chenilles`（774 单位共享；同 selector 774）。同单位 `Modules["MouvementHandler"] → #22640 → TMouvementHandlerLandVehicleDescriptor #36088 → CriticalEffectModule → #34437`。`#36088` / `#22640` 各 83 单位。#34437 的 CE 覆盖 774 单位。

**T-34 的整个正面表（5 条）**：

| 位置 | id | 类 | Roll | TimeOut | Token | 粗读 |
|---|---:|---|---|---:|---|---|
| `EffectsOnFront[0]` | 47343 | ReduceIdentification | 5–5 | 120 | Optical failure | 观瞄失效 |
| `EffectsOnFront[1]` | 47344 | LimitVision | 5–5 | 120 | — | 视野压到 6000 |
| `EffectsOnFront[2]` | 47345 | DisableShootInMotion | 6–7 | 120 | Stabilization malfunctioning | 行进间停火（另一类） |
| `EffectsOnFront[3]` | 47346 | LimitPrecision | 8–9 | 60 | Firing computer reset | 精度限到 0.05 |
| **`EffectsOnFront[4]`** | **47347** | **DisableShoot** | **10–10** | **60** | **Weapons jammed** | **停火 60s（本类）** |

- **T-34 的 DisableShoot 只有 1 个实例：#47347**，在 `EffectsOnFront[4]`，`Roll {10:10}`、`TimeOut 60.0`、`Token 923744678725 'Weapons jammed'`。
- **正面 1–4 段为空**。5/5 由 ReduceIdentification 与 LimitVision **并列两条**（原版就重叠）；6–7 是 DisableShootInMotion、8–9 是 LimitPrecision；**10/10 只有 #47347 一条 DS**。所以如果 Roll 是均匀 d10，T-34 正面暴击的 10 才会停火 60 秒，且不会同时命中别的效果。
- T-34 的侧面/后方/地形表**都没有** DisableShoot。`EffectsOnSides` 的 10–10 是 RemoveAmmo + AddDamages；`EffectsOnRear` 的 10–10 是 LoseFuel + AddDamages；地形表也没有 DS（其 10–10 是 ReduceSpeed 的 `Detracked`）。
- T-34 的正面另有 `#47346` Token `Firing computer reset`（60s）——**那是 LimitPrecision**，不是本类。不要把“Firing computer reset”当成停火（它在 wiki 的车辆条目里也是“主炮命中率降到 5%”）。
- `project.json` 里的 T-34 对象名是 `tcriticaleffect_disableshoot_47347`；CE `tcriticaleffectmoduledescriptor_34437.EffectsOnFront` 的 `$ref` 含它。project 里同类 DS 只此一个。

## 5. 引用关系与共享

- **出边 0**：3 个属性都不是 ObjectReference。
- **入边 10 条**：递归扫描全库 126,019 个对象的所有 ObjectReference，命中这 10 个 id 的边正好 10 条；10 个对象各恰 1 条；**全部来自 `TCriticalEffectModuleDescriptor` 的 `EffectsOnFront`（7）与 `EffectsOnSides`（3）**，无其它类/属性入边，无未用对象。
- 方向/CE 明细：
  - `EffectsOnFront`：`#34411[4] #47310`、`#34437[4] #47347`、`#35338[4] #48035`、`#43388[2] #55261`、`#43401[2] #55289`、`#43434[2] #55333`、`#43694[3] #55608`。
  - `EffectsOnSides`：`#43388[1] #55267`、`#43401[1] #55295`、`#43434[1] #55339`。
  - `EffectsOnRear` / `EffectsFromTerrain`：0。
- **对象级无共享**（1 边/对象），也**没有跨 CE / 跨列表共享**；但是**表级共享极重**：

| CE | 单位数 | 本类条数 | 本类对象（id） |
|---|---:|---:|---|
| `#34437` Chenilles | 774 | 1 | 47347 |
| `#34411` ToutTerrain | 436 | 1 | 47310 |
| `#43694` Helico | 262 | 1 | 55608 |
| `#35338` Roues | 49 | 1 | 48035 |
| `#43401` BoatSmall | 12 | 2 | 55289, 55295 |
| `#43388` BoatMedium | 10 | 2 | 55261, 55267 |
| `#43434` BoatHeavy | 10 | 2 | 55333, 55339 |
| **合计带 DS 的 CE** | **1,553** | **10** | — |
| `#45192` Airplane | 279 | 0 | — |
| `#34537` Infanterie | 372 | 0 | — |

- **两条单位入边**：2,204/2,204 个单位的 `Modules['CriticModule'].Default` 的 CE 与 `MouvementHandler.CriticalEffectModule` 的 CE 是同一个（0 mismatch）。`#34437`/`#20888` 各 774 单位、`#36088`/`#22640` 各 83 单位共享。
- 值级重复：三条陆上 DS、两条 Fire in arms room、两条 Weapon system reboot 各自同值不同 id；改一个 id 不会改另一个，却会影响它所在 CE 的所有单位。
- 无“未用/遗留”的 DisableShoot；Airplane/Infanterie 为 0 不是遗漏，是它们没有本类。

## 6. 社区资料对照：数值语义怎么定下来

| 社区条目（出处） | 社区描述 | 对应 NDF | 是否对上 |
|---|---|---|---:|
| 官方 Damage · Jammed weapon | 武器不能使用，直到 timer 结束 | 三陆上 `Weapons jammed` 60s | ✅ 语义 |
| 官方 Damage · Restarting firing computer | 不能开火直到 timer 结束 | 直升机 #55608 `Fire control malfunctioning` 60s（措辞不同但同义） | ✅ 语义 |
| 官方 Damage · Crew KO | 单位 immobilized 且不能行动，直到 timer 结束 | BoatSmall crew token 只有 DisableShoot；**不一致/待测** | ⚠ DS-T7 |
| Fandom（zoc 引文）· Weapon Jammed | One or more of a vehicle's weapons cannot be used until timer expires | DS `Weapons jammed` 60s | 部分（“one or more” 暗示可能只禁部分武器） |
| Fandom（zoc 引文）· Firing Computer Reset | The unit cannot fire for the duration of the effect | 直升机 #55608 60s（Token 不同） | 部分/语义 |
| 읽기전용위키 · 车辆 Weapon Jammed | 60 秒不能用武器 | 三陆上 60s | ✅ |
| 읽기전용위키 · 舰船 Fire in Arms Room | 15 秒不能射击 | BoatMedium/BoatHeavy 前 15s | ✅（BoatSmall 是另有 token） |
| 읽기전용위키 · 舰船 Weapon System Reboot | 60 秒不能射击 | BoatMedium/BoatHeavy 侧 60s | ✅ |
| 읽기전용위키 · 直升机 Firing Computer Reset | 60 秒不能射击 | 直升机 #55608 60s | ✅（Token 文本是 Fire control malfunctioning） |
| 읽기전용위키 · 车辆 Firing Computer Reset | 60 秒主炮命中率降到 5% | LimitPrecision #47346：Limitation 0.05 / 60s | 同名不同类；不是本类 |
| 읽기전용위키 · 舰船 Weapon Operator Injured / Weapon Officer Down | 30s / 60s 主武器命中率降低 | LimitPrecision #55262/#55268 | 不是本类 |
| 旧 02-defense 概括的 “武器卡壳 / 失火 / 炮手伤亡” | 这几种 Token 的字面意思 | 三陆上 Weapons jammed；三船 Fire in arms room / Turret crew…；直 Fire control | ✅ 同一停火类 |

- **官方 Damage 页只有措辞、没有数字**：`Jammed weapon: the weapon cannot be used until the timer comes to an end`；`Restarting “firing computer”: unable to fire until the timer comes to an end`；`Faulty optics: firing impossible`；`Stabilizer hit: firing accuracy reduced in movement`；`Crew KO: the unit is immobilized and cannot act until the timer comes to an end`。
- **带数字的社区来源**是 readonly wiki 的 §4.6（注明参考 WGRD Critical Hits 文档，Google Docs 本次无法打开）：车辆 Weapon Jammed 60s；船 Fire in Arms Room 15s、Weapon System Reboot 60s；直升机 Firing Computer Reset 60s。这四条和 NDF 的 TimeOut 完全对上，是“本类=停火 + 时长”的主要旁证。
- **社区没给 BoatSmall 的 crew token 数字**（它的通用舰船列表没有 Turret crew 条目）。BoatSmall 前 30s / 侧 10s 是本 build NDF 的独立取值，不能从 wiki 验证；且官方把 Crew KO 写成 immobilized，所以这两条要 DS-T7 实测是只停火还是也停移动。
- Fandom 页面本次直连超时，使用搜索摘要与 GitHub `ozkriff/zoc` issue #233 的 2016-09-05 评论引文。Values Manual 的搜索摘要只用于背景（每次命中基础 1% 暴击、步兵除外），未取全文逐页核。
- **未找到的**：没有任何社区页面/源码文档解释 `Roll` 的 1–10 抽签、`Bounds`、`Token` 字段或 `TimeOut` 的边界行为；本地 WGRD Mod Toolkit 快照 `parameters/units.md` 也没有 Critical Effect / DisableShoot 专节。

## 7. 怎么用 / 怎么改

### 7.1 选模板

| 需求 | 推荐模板（实例） | 说明 |
|---|---|---|
| 履带/坦克 停火 60s | `#47347`（Chenilles 前[4] {10:10}/60s） | T-34 用；`#34437` 774 单位；`Weapons jammed` |
| 全地形 / 轮式 停火 60s | `#47310`（ToutTerrain）、`#48035`（Roues） | 同值不同 id，各服务 436 / 49 单位 |
| 中型/重型船 前 15s、侧 60s | `#55261`/`#55267`（BoatMedium）、`#55333`/`#55339`（BoatHeavy） | 两船数值同但对象不同；`Fire in arms room` / `Weapon system reboot` |
| 小型船 前 30s / 侧 10s | `#55289` / `#55295`（BoatSmall） | `Turret crew unconscious` / `Turret crew losses`；全库最短 10s |
| 直升机 正面 60s | `#55608`（Helico 前[3]） | `Fire control malfunctioning`；CE #43694 262 单位 |
| 飞机 / 步兵 | — | 这两类的 CE 没有 DisableShoot，不能当模板 |

- 选模板时按“目标单位所在 **CE**”选同一份表。boat 的三个 CE 不同（10/12/10 单位）；直升机 `#43694` 与陆上 CE 也不同。
- 想要现成单位做实验：T-34 用 `Unit_T34_85M`；BoatSmall 可用 `Unit_Combat_Boat` / `Unit_Muna`；BoatMedium 可用 `Unit_Chamsuri` / `Unit_Donghae`；BoatHeavy 可用 `Unit_Kongo` / `Unit_Hatsuyuki`；直升机可用 `Unit_AH1_Cobra`。改它们需先从 NDF 导入对应 CE 与原对象（当前 project 只有 T-34）。

### 7.2 NDF 级：只改 T-34 一台（推荐流程）

1. **clone CE** `#34437` → CE′（保留 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName`、`Bounds`、`TerrainCriticalEffectTimer` 及 4 个 Effects 列表的长度/顺序）。不要原地改 #34437（774 单位）。
2. **clone 要改的 DisableShoot** `#47347` → DS′，只改 `Roll` / `TimeOut` / `Token`（Token 可沿用作文案）；在 CE′ 的 `EffectsOnFront[4]` 把旧引用换成 DS′。
3. **clone selector** `#20888` → S′，`S′.Default = CE′`，把 `Unit_T34_85M.Modules["CriticModule"]` 的 selector 换成 S′。
4. **另一条入边也接到 CE′**：clone `TMouvementHandlerLandVehicleDescriptor #36088` → MH′，`MH′.CriticalEffectModule = CE′`；clone 其 selector `#22640` 并把 unit 的 `MouvementHandler` 换到新 selector。原版 2,204/2,204 单位两条入边指向同一个 CE；只改一边会留下旧表。
5. `python core\unit_editor.py check` 校验。（CE 结构同上族深档 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) §6/§8。）

### 7.3 在 `project.json` / `/unit` 页改（当前仓库）

- `data/editor/project.json`（meta.schema=`wargame-rd-131544`）现在是 T-34 整图：**1 单位 / 206 模块**，其中有 CE `tcriticaleffectmoduledescriptor_34437`、CE 的 `EffectsOnFront` `$ref` 含 `tcriticaleffect_disableshoot_47347`，也有对应的 `tcriticaleffect_disableshootinmotion_47345`；`tmouvementhandlerlandvehicledescriptor_36088.CriticalEffectModule` 也 ref 同一个 CE。**project 里只有 T-34 的这 1 个 DS**，其它 9 个（三船/直升机的）对象不在 project 里。
- 命令行示例：

```powershell
python core\unit_editor.py clone-module tcriticaleffect_disableshoot_47347 --id g_ds
python core\unit_editor.py set g_ds TimeOut 15
# 想加概率而保留原表：set g_ds Roll 'json:{"$map":[[1,4]]}'  （T-34 正面 1–4 是空档）
# 或做 100% 触发测试：先 clone g_ce 并把它的 EffectsOnFront 清到只剩 g_ds，再把 g_ds 的 Roll 设 {1:10}

python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# 用 /unit 的「接引用 / 移除引用」把 g_ce 的 EffectsOnFront 旧 #47347 换 g_ds；
# 或者 set g_ce EffectsOnFront 'json:[{"$ref":"..."}, ...]'（保留其它 4 条旧 ref）

python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule '@g_ce'
# 再把 Unit_T34_85M 的 CriticalEffectController → g_ce、MouvementHandlerController → g_mh
python core\unit_editor.py check
```

- `/unit` 页：`Unit_T34_85M` → 模块表 `CriticalEffectController` → `TCriticalEffectModuleDescriptor #34437` 的对象页 → 点 `EffectsOnFront` 里的 `#47347` → 「克隆此模块」→ 改 `TimeOut` / `Roll` → 回 CE 页用「接引用 / 移除引用」换成克隆体。右侧 KB 会显示本档案。
- 当前 project 只是编辑草稿，**还没导出回 NDF**；要进游戏仍需导出器/社区工具。`check` 基线：**0 errors / 2 warnings**，是原版 GhostManager / Cadavre 缺 Default 的既有现象，不是改坏了。
- **不要**在 project 里直接改 `tcriticaleffect_disableshoot_47347` 的原对象（会影响共享 CE 的 774 单位）或直接改 `tcriticaleffectmoduledescriptor_34437`；先 clone。

### 7.4 常见需求速查

| 想要 | 改什么 | 提示 |
|---|---|---|
| T-34 停火变短/变长 | clone #34437 + #47347；`#47347.TimeOut 60→15`（或 120） | 原版 10–60；0/负数未测（DS-T1/T3） |
| 让 T-34 更容易停火 | clone 后 DS′.Roll `{10:10}→{1:4}`（正面空档）；或清空正面表设 `{1:10}` | `{1:4}` 不与原效果重叠；`{1:10}` 会与 5/6–7/8–9 重叠（DS-T2/T6） |
| 只禁主炮 / 只禁机枪 | — | 本类无按挂载/武器类别的字段；实测覆盖范围（DS-T4） |
| 停火同时减速/扣血 | 另加 TCriticalEffect_ReduceSpeed / AddDamages | 本类没有这些字段，需同表再加条目，注意 Roll 不重叠 |
| 停火提示文字变不同 | 改 Token hash（如换成 59119659438345 Fire in arms room） | 只是文案（推测）；删 Token 未测（DS-T5） |
| 船用停火 | BoatMedium/Heavy：前 15s `#55261/#55333`、侧 60s `#55267/#55339`；BoatSmall：前 30s `#55289`、侧 10s `#55295` | 三船不是一套数；BoatSmall 的 crew token 语义待测（DS-T7/T9） |
| 直升机停火 | `#55608`（Helico 前[3] {10:10}/60s） | 该 CE #43694 262 单位；武器覆盖范围未测（DS-T9） |
| 从表里去掉停火 | clone CE，把 DS 的 ref 从对应 `EffectsOn*` 删掉（保留其它效果） | 其余效果/空档逻辑照旧；不要改原 CE |
| 飞机/步兵也能停火 | — | 这两类 CE 没有 DS；需自行建新表，未验证 |

## 8. 坑（必须记住）

1. **DisableShoot ≠ DisableShootInMotion**：T-34 正面同时有 #47345（{6:7}/120s/‘Stabilization malfunctioning’）与 #47347（{10:10}/60s/‘Weapons jammed’）。前者是另一类（全库 3 个、全在前表），后者才是本类；别按 Token 里的 firing/jam 选类。
2. **只有 3 个字段，别补 Multiplier / LossRatio / Limitation / Damages**：本类不减速、不扣血、不清弹药、不降精度。要这些用 ReduceSpeed / AddDamages / RemoveAmmo / LimitPrecision。未声明属性会被 check 告警。
3. **本类不决定“会不会暴击”**：概率在 `TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability`（T-34 0.01，旧资料）或地形 `CriticalEffectProbability`；本类只是 Roll 命中后“发生什么”。
4. **原版 10 条 Roll 全部单点且独占**：`{10:10}×4`、`{6:6}×3`、`{4:4}×3`；逐条比较同 CE/同方向，没有任何其它效果与它共享一个 roll。若 Roll=均匀 d10，则每条被抽中后必是 DS，条件概率 10%。与 ReduceSpeed 在陆上侧表 4–6 与 ReduceRotation 同点**不同**。
5. **Roll 不是概率**：`{4:4}` 是闭区间里的 1 个点（若 d10 为 1/10），不是 0.4 或 4%；Roll 必须在 `Bounds {1:10}` 内。空洞是否=无效果、重叠是否都生效/择一，未实测。
6. **给 T-34 加触发率别直接 Roll {1:10}**：T-34 正面 1–4 是空档（可改 `{1:4}`，不撞原版其它效果）；5/5 同时是 ReduceIdentification 与 LimitVision、6–7 是 DisableShootInMotion、8–9 是 LimitPrecision。要测 100% 触发就 clone CE′ 并把 `EffectsOnFront` 只留 DS′ 再设 `{1:10}`。
7. **对象级无共享，但 CE 共享极重**：10 个 DS 各只有 1 条入边（无跨 CE/列表共享），但所在 CE 被大量单位共用——#34437 774、#34411 436、#43694 262、#35338 49、Boat 10/12/10。原地改 #47347 会让 774 个 Chenilles 单位（含 T-34）一起变；必须先 clone CE + clone DS（只改一台还要 clone selector 与 MH）。
8. **两条入边必须一起接**：`CriticModule→selector→Default` 与 `MouvementHandler.CriticalEffectModule` 在 2,204/2,204 单位上都指向同一个 CE。克隆时 #34437/#20888 各 774、#36088/#22640 各 83 单位共享；只改一边会留下旧表。
9. **原版 7/9 份 CE 有 DS，Airplane（279）与 Infanterie（372）完全没有；Rear/Terrain 全库都是 0**。T-34 只有正面 1 条。不要假设每张表每个方向都有停火。
10. **三船不是一套数**：BoatMedium 与 BoatHeavy 数值相同（前 15s Fire in arms room；侧 60s Weapon system reboot）但对象不同（#55261/#55267 vs #55333/#55339）；BoatSmall 是另一套（前 30s Turret crew unconscious；侧 10s Turret crew losses，全库最短）。别把 BoatSmall 当通用船值，也别把三船当一套。
11. **Token 只是 UI 文案（推测）**：T-34 的 `Firing computer reset`（#47346，LimitPrecision）、`Optical failure`（#47343，ReduceIdentification）、`Stabilization malfunctioning`（#47345，DisableShootInMotion）都不是本类；DS 的 T-34 Token 是 `Weapons jammed`。同一 hash 923744678725 也由三张陆上 CE 共用。
12. **官方 Crew KO 与 NDF 的冲突**：官方 Damage 页写 `Crew KO: the unit is immobilized and cannot act until the timer comes to an end`；但 NDF 里 `Turret crew losses`（10s）/`Turret crew unconscious`（30s）是 TCriticalEffect_DisableShoot（只有 TimeOut，没有 Multiplier/减速字段），在 BoatSmall 前/侧。可能实际只禁开火，也可能引擎按 Token 另有停移动；须 DS-T7。
13. **官方“Jammed weapon: the weapon cannot be used” / Fandom“One or more of a vehicle's weapons cannot be used”** 暗示可能只禁部分武器，但本类没有挂载/炮塔编号、没有 LimitOnMG 之类的字段。实际是全禁、随机禁一个挂载还是怎样未知；是否禁炮塔转动/瞄准/移动也未知 → DS-T4。
14. **Fire in arms room / Turret crew… 不等于 AddDamages 的 Explosion in ammo room / Ammo box explosion**：后者是 AddDamages / RemoveAmmo（同表 10 段）。本类只有停火，没有额外扣血/弹药损失字段。
15. **Token 缺失/替换**：10/10 都有 Token，无原版缺省样本；删 Token 是只丢文字还是导致校验/触发失败需测（DS-T5）。10 条 Token 都是 en 字典可解码的 LocalisationHash。
16. **TimeOut 边界**：原版 10–60 秒、全填。0/负数/缺省/很小的小数未测；最短样本是 BoatSmall #55295 的 10 秒，不是 0。不要把它当即时效果。重触发是刷新还是叠加未测（DS-T8）。
17. **project.json 只有 T-34 的 #47347（外加 InMotion #47345）和 #34437**；没有 #47310/#48035/三船/直升机的 DS。要改它们需先从 NDF 导入对应单位/表。project 是草稿（不写回 NDF），`check` 基线 0 errors / 2 warnings（GhostManager/Cadavre 的 Unset 是原版既有）。
18. **未武装单位**：CE 含 DS 的 1,553 单位里 1,357 有 WeaponManager、196 没有（全库 2,008/2,204 有 WM；没有 WM 的 196 个恰好全在这 7 份 CE）。对这 196 个（补给/运输等）DS 多半永远不生效（推测）。
19. 旧 `02-defense.md` 的“同方向互不重叠”是总体不准确的（同表有重叠，例如 T-34 前 5、侧 4–6 与 10、后 10）；但**本类 10 条恰好确实各自独占**。新克隆的 DS 没有 `ClassNameForDebug` / `_ShortDatabaseName`；project 的 `tcriticaleffect_disableshoot_<id>` 只是命名惯例。

## 9. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **DS-T1** | 基本停火与 TimeOut（旧 D16） | 复制 T-34；clone CE #34437→CE′、#47347→DS′（TimeOut 60→15）；正面表只留 DS′，Roll {1:10}；两入边接 CE′；对照原版 #47347 {10:10}/60s；正面暴击 ≥3 次 | 15s 内不能开火、约 15s 恢复；对照原版仅 roll 10 出现、60s |
| **DS-T2** | Roll 是否 1–10 闭区间掷骰 | CE′ 正面只留 DS′，A {1:10} / B {3:5} / C {5:5}；TimeOut 30；每臂 ≥30 次正面暴击 | A≈100%、B≈30%、C≈10% → 均匀闭区间抽签；否则另解 |
| **DS-T3** | TimeOut 边界与时钟 | DS′ 设 0 / −1 / 0.1 / 600 / 删除；另一臂触发后暂停或静止 30s 看计时 | 0/负未知（立即/永不过期）；0.1 近瞬时；600 仍不可射；静止照走=绝对秒数 |
| **DS-T4** | 禁哪些武器、是否影响动作 | 触发后试 85mm 主炮（AP #87905 / HE #87906）、机枪 #81197、手动强制开火/切目标/切武器；看炮塔瞄准/转速、移动、装填是否照常；另用多武器单位/直升机对照 | 全武器都不能用、移动/瞄准/装填照常 → 停火；若只禁主炮或随机挂载、或炮塔也停转 → 修正语义 |
| **DS-T5** | Token 是否只是 UI | clone DS′，A 换 Token hash（如 59119659438345）；B 删除 Token；C 保留；TimeOut 30、Roll {1:10} | A/B 效果仍 30s，只文案变/消失 → 仅 UI；B 不触发/报错 → 实际必需 |
| **DS-T6** | 同 Roll 多条是否都生效 | CE′ 只留 clone #47347 + clone #47346（LimitPrecision，均 Roll {10:10}）；正面 ≥20 次暴击；另组侧表 ReduceSpeed 与 DS 同 {4:6} | 都中→列表里所有匹配条目一起生效；只中一个→择一/固定优先 |
| **DS-T7** | BoatSmall crew token 是否只停火 | 复制 BoatSmall，clone CE #43401 与 #55289（前 30s）/ #55295（侧 10s），各清空方向表并 {1:10}；触发后记开火/移动/转向/掉血 | 只停火（可动）→ 语义一致；若也移动不能 → 引擎按 Token 额外处理 / 官方 Crew KO 适用 |
| **DS-T8** | 重复触发是刷新还是叠加 | CE′ 只留 DS′（Roll {1:10}，TimeOut 30）；禁火中再触发第二次，记总时长 | 刷新→从第二次重新计 30s；叠加→延长/层数；不刷新→第一次起 30s |
| **DS-T9** | 直升机/船是否同语义、时长按表 | 直升机 clone CE #43694 + #55608（前 60s），清前表 {1:10}；船 clone #55261 前 15s / #55267 侧 60s，各触发后测是否停火/可动 | 都只停火、时长按表（heli 60、boat 15/60）；若只部分武器失效则记录 |

## 10. 未决问题（open_questions 摘要）

1. **停火覆盖哪些武器**：主炮、并列/车顶机枪、ATGM、防空炮、舰炮/CIWS、直升机火箭/机炮是全禁，还是只禁部分/随机一个挂载？官方两种措辞不一致（Jammed weapon: the weapon cannot be used vs Fandom One or more ... weapons）。→ DS-T4/T9。
2. **停火期间是否还能移动、转炮塔/瞄准、使用侦察/雷达/烟幕等非射击动作？** 会不会重置装填/开火冷却？→ DS-T4。
3. **Crew KO 冲突**：官方说 Crew KO 会 immobilized；NDF 的 `Turret crew losses`（10s）/`Turret crew unconscious`（30s）只有 DisableShoot 字段。实际只禁开火还是也停移动？→ DS-T7。
4. **Roll 的精确算法**：均匀 d10？`Bounds {1:10}` 怎么用？闭区间？空洞=无效果？重叠（改 DS 的 Roll 成 {1:10} 时）是全部匹配都生效，还是挑一个/固定顺序/权重？→ DS-T2/T6（以及 CE 的 CM-T2/T3）。
5. **TimeOut 的边界与计时**：0/负数/缺省怎么表现？0.1 是否近似瞬时？暂停/静止/运输中是否照走？到期是立即恢复还是等装填完？→ DS-T3。
6. **重复触发同一 DS（或与其它停火类同时生效）** 是刷新时间、叠加还是取最长？→ DS-T8。
7. **Token 是否纯 UI**：删 Token 会不会不触发/报错？本类 10/10 都有 Token，无缺省样本。→ DS-T5。
8. **Fire in arms room（15s）是否只是停火**，还是同时有失火/伤害的隐藏效果？NDF 该对象只有 DS 三字段，同表 10 段有 AddDamages 的 Explosion in ammo room/Ammo box explosion；本类本身没有 Damages。→ DS-T4/T9 看是否掉血。
9. **BoatSmall 的 crew token 为什么不在 wiki 通用舰船列表里**？是 BoatSmall 独有（三船表不同），还是 wiki 未收？没有第二来源数字。
10. **Fire control malfunctioning（heli #55608）与 wiki 的直升机 Firing Computer Reset 是否同一条目**？T-34 的 Firing computer reset（#47346）却是 LimitPrecision（0.05/60s）；同名/近义 Token 跨类。
11. **本类与 DisableShootInMotion 的运行时关系**：能否同时生效？T-34 正面 6–7 与 10 不重叠；人为设成同 Roll 会怎样？→ DS-T6。
12. **对无武器模块的单位**：196 个无 WeaponManager 的单位也在 7 份 CE 覆盖内，它们的 DS 是否永不触发/被忽略？未验证。
13. **新克隆的 DS 要不要写 ClassNameForDebug / _ShortDatabaseName**（原版 10 个都没有）；project 的 `tcriticaleffect_disableshoot_<id>` 只是命名惯例，NDF 导出时对象命名/TOC 未定。
14. **舰船 3 表的 Fire in arms room/Weapon system reboot 与陆上 Weapons jammed、直升机 Fire control malfunctioning 是否同一引擎路径**；是否也禁 CIWS/反舰导弹等所有武器？→ DS-T9。

## 11. 证据 & 来源

**数据证据（本轮 `%TEMP%` 只读脚本，对 `data/ndf/everything.ndfbin` + `core/ndf.py` / `ndf_explore.py` / `schema_reference.py` + 游戏 en 字典 11,992 条重算）**

- 类 id **129**，10 个对象；3 个声明属性（prop id 735/736/737）：`Roll`、`Token`、`TimeOut`。填充均 10/10。与 `data/reports/schema_reference.json` 的 10 objects / 3 props 一致（schema_reference 列序 Roll, TimeOut, Token）。
- 10 个 id：47310, 47347, 48035, 55261, 55267, 55289, 55295, 55333, 55339, 55608。全部写 3 个属性；无 ClassNameForDebug。
- 取值分布见 §3（TimeOut 10×1 / 15×2 / 30×1 / 60×6；Roll 10–10×4 / 6–6×3 / 4–4×3；Token 6 个文本，次数 3/2/2/1/1/1），与 JSON `distribution` 及 `instances`（10 条逐条记录）一致。
- 引用：全库递归 ObjectReference 扫描，10 个对象 10 条入边、各 1 条；全部来自 CE 的 `EffectsOnFront`（7）与 `EffectsOnSides`（3）；无其它类入边、无未用。
- CE/单位：带 DS 的 CE 7 份（ToutTerrain 1、Chenilles 1、Roues 1、BoatMedium 2、BoatSmall 2、BoatHeavy 2、Helico 1），Airplane/Infanterie 0；CE 覆盖单位 436/774/49/10/12/10/262；两条单位入边逐单位一致，0 mismatch；合计带 DS 的 CE 覆盖 1,553/2,204 单位（1,357 有 WM、196 没有）。
- T-34：`#19914 → #20888 → #34437`（774 单位）与 `#22640 → #36088 → #34437`；唯一 DS 是 `EffectsOnFront[4] #47347`（{10:10}/60s/`Weapons jammed`）；正面 5 条中 1–4 空、5/5 两条、6–7、8–9、10。详见 §4。
- 重叠检查：逐条比较 10 个 DS 所在 CE/同方向的所有效果，roll 相交数 0；DS 全部 `lo=hi`。
- 同一值不同对象：47310/47347/48035；55261/55333；55267/55339。
- Token 解码：6 个 hash 在 133 个 TCriticalEffect_* 对象中只被这 10 个 DS 使用；en 字典 11,992 条全部解码成功。
- `data/editor/project.json`：1 单位 / 206 模块；含 `tcriticaleffect_disableshoot_47347` 与 CE `tcriticaleffectmoduledescriptor_34437`；`tmouvementhandlerlandvehicledescriptor_36088.CriticalEffectModule` 指同 CE；`python core/unit_editor.py check` 本轮运行 = 0 errors / 2 warnings（GhostManager / Cadavre）。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt:8459` 有 `.?AVTCriticalEffect_DisableShoot@IA@Eugen@@`；:8458 是 DisableShootInMotion，:8453 是基类 TCriticalEffect。
- 社区数值逐项对上：车辆 Weapon Jammed 60s；船 Fire in Arms Room 15s / Weapon System Reboot 60s；直升机 Firing Computer Reset 60s（本表 Token 是 Fire control malfunctioning）。官方 Damage 页给出 Jammed weapon / firing computer 的措辞；`Crew KO` 的 immobilized 描述与 NDF 的 crew token 归类的冲突是未决项（DS-T7）。

**来源**

- `docs/modules/DEEP_PLAN.md` §2（档案字段标准）
- `docs/modules/02-defense.md` §TCriticalEffect_DisableShoot（L128–134）、§TCriticalEffect_DisableShootInMotion（L136–142）、§TCriticalEffectModuleDescriptor（L104–110）、§口径与不确定项（L269–272）——旧浅层，本轮逐项复核
- [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) / `.json`（同族深层档案：CE 结构、T-34 四向全表、Roll/Bounds 强推测、两条入边）
- [TCriticalEffect_ReduceSpeed.md](TCriticalEffect_ReduceSpeed.md) / `.json`（同族叶子效果写法与共享/克隆流程）
- [TMouvementHandlerHelicopterDescriptor.md](TMouvementHandlerHelicopterDescriptor.md)（#43694 的 Front 4 条含 #55608 DisableShoot）
- `docs/modules/00-overview.md` §3（共享是常态、只改克隆；#34437 774 单位）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.2（T-34 模块表第 3 项 CriticModule → CriticalEffectController）、§3.6（CE 概览）、§4 编辑器命令
- `docs/NDF_DATA_GRAMMAR.md` §4.2（Modules 是 MapList → TModuleSelector → 模块对象；CriticModule）
- `docs/UNIT_SCHEMA.md` L400（`TCriticalEffect_DisableShoot | 10 | 3 | Roll, TimeOut, Token`）与 L452（InMotion 3）
- `docs/UNIT_EDITOR.md` §2；`docs/TABLE_EDITOR.md` §对象页面式单位拼装（clone-module / set / add_ref / remove_ref）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`（查过：本快照没有 Critical Effect / DisableShoot 专节；只有 health/armor/experience/morale/suppression 等）与同目录 `movement-sensors.md`（也无）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`（CriticModule → TCriticalEffectModuleDescriptor，2,204）
- [Eugen 官方 Damage 系统页](https://www.wargame-rd.com/en/rd-gameplay-damage.html)：Jammed weapon / Restarting firing computer / Crew KO 等措辞；无数字
- [읽기전용위키(나무위키 미러)「워게임 시리즈」§4.6 상태이상](https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88)：车辆 Weapon Jammed 60s；舰船 Fire in Arms Room 15s、Weapon System Reboot 60s；直升机 Firing Computer Reset 60s；注明参考 WGRD Critical Hits
- [GitHub ozkriff/zoc issue #233](https://github.com/ozkriff/zoc/issues/233)（2016-09-05 评论引用 Wargame Fandom Damage 的 Weapon Jammed / Firing Computer Reset 等定义；无 Roll 字段）
- [Wargame Fandom「Damage」](https://wargame.fandom.com/wiki/Damage)（本次 fetch 超时；用搜索摘要与 zoc 引文）
- [Wargame: Red Dragon Values Manual（ResidentMario/wargame）](https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf)（搜索摘要：每次命中基础 1% 暴击、步兵除外；未取全文逐页核）
- `archive/shelved/reverse_engineering/re_rtti.txt:8453 / 8458–8459`
- `data/ndf/everything.ndfbin`、`data/reports/schema_reference.json`、`data/editor/project.json`、游戏 en 字典（`core/game_data.py` + `core/schema_audit.load_dic_index`）
- 搜索关键词（未找到该类专页/源码字段说明）：`TCriticalEffect_DisableShoot`、`DisableShoot Roll TimeOut`、`WGRD critical Roll 1-10`、`Weapons jammed 60`、`Fire in arms room 15`、`Weapon system reboot`、`Turret crew losses`、`Fire control malfunctioning`、`WGRD Critical Hits`（Google Docs 链接本次 fetch 超时）
