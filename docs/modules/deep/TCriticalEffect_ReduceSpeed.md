# TCriticalEffect_ReduceSpeed · 致命伤·降低速度（深度档案）

> 状态 **needs_test**（37 实例 / 4 个声明属性 / 取值 / 引用 / 共享 / T-34 / 9 个缺 Multiplier = 回库确定；Multiplier 的速度倍率语义有社区逐项数值互证；**“缺 Multiplier = 0（停车）”与 Roll 的掷骰机制 = 强推测**，未实测）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_ReduceSpeed.json](../../../data/modules/deep/TCriticalEffect_ReduceSpeed.json) · 作者 deep-reducespeed · 2026-12-21

## 1. 一句话 & 在链上的位置

**限时速度乘数。** 它挂在车型级 `TCriticalEffectModuleDescriptor` 的 `EffectsOnFront / EffectsOnSides / EffectsOnRear / EffectsFromTerrain` 列表里；某次受击暴击或地形事件按 `Roll` 抽中它后，在 `TimeOut` 秒内把单位速度乘以 `Multiplier`。0.5 = 半速、0.25 = 四分之一、0.1 = 只剩 10%、0.9 = 还有 90%。**37 个实例全部在用**（1,553/2,204 个单位的 CE 含至少一条）；**缺 `Multiplier` 的 9 个**都对应“断履带 / 熄火 / 陷泥 / 脱轨”，推定缺省 = 0（**停车**），不是“无效果”。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888
 │     Default → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles
 │       ├─ EffectsOnSides[0]     #47348 ReduceSpeed  {4:6}  60s   ×0.5  Track / transaxial hit
 │       ├─ EffectsOnSides[3]     #47351 ReduceSpeed  {9:9}  60s   [Multiplier 缺省]  Lost track / transaxial broke
 │       ├─ EffectsOnRear[0]      #47354 ReduceSpeed  {3:5}  120s  ×0.25 Gearbox hit
 │       ├─ EffectsOnRear[2]      #47356 ReduceSpeed  {8:9}  120s  [缺省]  Engine stall
 │       ├─ EffectsFromTerrain[1] #47360 ReduceSpeed  {8:9}  15s   ×0.5  Track in the mud
 │       └─ EffectsFromTerrain[2] #47361 ReduceSpeed  {10:10} 60s  [缺省]  Detracked
 └─ Modules["MouvementHandler"] → selector #22640 → #36088 → CriticalEffectModule → #34437（同对象）
```

- 它是 **`TCriticalEffect_*` 家族数量最多的一类**：37 个对象；全库 15 类 `TCriticalEffect_*` 共 133 个对象。
- **概率不在本类**：战斗暴击概率在 `TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability`（T-34 0.01），地形概率在 `TGameplayTerrain.CriticalEffectProbability`（全库仅 5/31 地形有值，0.01–0.02）。本类只是“抽中后发生什么”的叶子效果。
- **本类只声明 4 个属性**：`Roll`、`Token`、`TimeOut`、`Multiplier`（prop id 738–741，按声明顺序）。没有加速度/转向/炮塔转速/触发概率/叠层字段；转向减速是另一个类 `TCriticalEffect_ReduceRotation`。
- 本类 **没有出边**（4 个属性都不是 ObjectReference）；所有引用都是 CE 列表 → 本类实例。

## 2. 声明属性（4/4，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 37/37 | 在 CE 表里被抽中的区间 | 全部 1≤lo≤hi≤10；13 种区间；不是概率小数。改区间时保证不越 `Bounds {1:10}`，并看同方向其它类是否同区间。见 §3.4 |
| **`Token`** | `LocalisationHash` | 37/37 | UI 提示文本哈希 | 15 个文本；全填；只影响文案（推测）。**不能拿它判效果**（同 Token 可配 0.9 或停车）；见 §3.5、§7 |
| **`TimeOut`** | `Float32` | 37/37 | 持续时间（秒） | 15–120；60 最多（14 条）。想更久加大；0/负数/缺省行为未测（RS-T6） |
| **`Multiplier`** | `Float32` | 28/37 | 速度倍率（乘数） | 0.5×18、0.25×4、0.1×3、0.9×3；缺省×9 → 推定 0/停车；没有 1.0。写 0.5 不是 50；见 §2.1 |

### 2.1 `Multiplier` 是核心，且“缺省”有专门含义

- 已填 28 个的取值：**0.5×18、0.25×4、0.1×3、0.9×3**（Float32 里 0.1 / 0.9 的 raw 是 `0.10000000149011612` / `0.8999999761581421`，正常精度）。范围 **0.1–0.9**，全库没有 `1.0`。
- 语义是 **“乘以多少”**（社区表逐项对得上，见 §7）：0.5 → 速度变一半；0.25 → 四分之一；0.1 → 10%；0.9 → 90%（只慢 10%）。
- **最特殊的是 9 个缺省**。它们恰好全是“不能动”类：`Lost track / transaxial broke`、`Engine stall`、`Stuck in the mud`、`Detracked`；官方 Damage 页和社区表都把这四类描述成 **immobilized / cannot move**，并且每个缺省的 `TimeOut` 与社区给的禁行秒数吻合（60 / 120 / 30·60 / 60）。所以 **缺省 = 0（停车）** 是很强的推测。另一种可能是“缺省 = 1.0”，但那会让 9 个原版停车效果全都变成没事发生，与官方/社区描述矛盾。**没有源码/默认值文档，必须做 RS-T2 才能钉死。**
- 要“轻微减速”一定显式写值（例如 0.9）；要停车可保留缺省或显式写 0.0。
- 这 9 个缺省全在 3 个陆上 CE（ToutTerrain / Chenilles / Roues），每表 3 条（侧/后/地形 各 1）；三船与直升机没有缺省。

### 2.2 `Token` 的完整文本（15 个）

| Token（en） | 次数 | | Token（en） | 次数 |
|---|---:|---|---|---:|
| Water ingress | 5 | | Panic in engine room | 2 |
| Engine stall | 4 | | Track in the mud | 1 |
| Track / transaxial hit | 3 | | Detracked | 1 |
| Lost track / transaxial broke | 3 | | Small water ingress | 1 |
| Gearbox hit | 3 | | Transaxial hit | 1 |
| Officers injured on bridge | 3 | | Mud | 2 |
| Captain killed on bridge | 3 | | Stuck in the mud | 2 |
| Propeller hit | 3 | | | |

- T-34 六条用到：`Track / transaxial hit`、`Lost track / transaxial broke`、`Gearbox hit`、`Engine stall`、`Track in the mud`、`Detracked`。
- 哈希例：`Track / transaxial hit` = 923744678726；`Lost track / transaxial broke` = 923744678728；`Gearbox hit` = 923744678730；`Engine stall` = 59119659438210；`Detracked` = 59119659438277；`Transaxial hit` = 59119659438215。
- **Token 只是文案**：BoatSmall 的 `#55301` Token = `Engine stall`，但 `Multiplier=0.9`、`TimeOut=30`（90% 速度，不是停车）；3 个陆上 CE 的 `Engine stall` 才是缺省（停车）。不能靠 Token 推效果。

## 3. 37 个实例的分布（全量回库）

### 3.1 方向 × CE 矩阵

| CE | Front | Sides | Rear | Terrain | 合计 | 使用该 CE 的单位数 |
|---|---:|---:|---:|---:|---:|---:|
| `#34411` ToutTerrain | 0 | 2 | 2 | 2 | **6** | 436 |
| `#34437` Chenilles（T-34） | 0 | 2 | 2 | 2 | **6** | 774 |
| `#35338` Roues | 0 | 2 | 2 | 2 | **6** | 49 |
| `#43388` BoatMedium | 2 | 2 | 2 | 0 | **6** | 10 |
| `#43401` BoatSmall | 2 | 2 | 2 | 0 | **6** | 12 |
| `#43434` BoatHeavy | 2 | 2 | 2 | 0 | **6** | 10 |
| `#43694` Helico | 0 | 1 | 0 | 0 | **1** | 262 |
| `#45192` Airplane | 0 | 0 | 0 | 0 | **0** | 279 |
| `#34537` Infanterie | 0 | 0 | 0 | 0 | **0** | 372 |
| **合计** | **6** | **13** | **12** | **6** | **37** | **2,204** |

- 37 条全部有入边、全部可达（无未用/孤儿）；**没有任何一个 ReduceSpeed 被两个 CE 或同 CE 两个列表共享**（37 条边 → 37 个不同对象，各 1 次）。
- **带 ReduceSpeed 的 CE 覆盖 1,553 / 2,204 个单位**：436+774+49+10+12+10+262。Airplane（279）与 Infanterie（372）合计 651 个单位完全没有 ReduceSpeed。
- 只有 3 条船 CE 在 **Front** 有 ReduceSpeed；所有陆上/直升机在正面都没有。T-34 的正面 5 条效果里 0 条 ReduceSpeed。
- 「单位数」是按 `TUniteAuSolDescriptor.Modules["CriticModule"] → TModuleSelector.Default` 统计；用 `MouvementHandler.CriticalEffectModule` 独立统计也是同一组数，2,204/2,204 单位 0 mismatch。

### 3.2 Multiplier 分布

| 值 | 条数 | 出现在哪里（id / 场景） |
|---|---:|---|
| 0.5 | 18 | 最广：陆上 Track / transaxial hit（3×60s）、Mud / Track in the mud（3）、船 Water ingress / Propeller / Officers 等、直升机 Transaxial hit |
| 0.25 | 4 | 3 个陆上 Gearbox hit（#47317 / #47354 / #48042，120s）+ BoatSmall Propeller hit（#55302，80s） |
| 0.1 | 3 | 三船 Captain killed on bridge（#55272 / #55300 / #55344，60s） |
| 0.9 | 3 | BoatMedium/BoatHeavy Panic in engine room（#55273 / #55345，20s）+ BoatSmall Engine stall（#55301，30s） |
| **缺省** | **9** | 三陆上 CE 的 Lost track（60s）/ Engine stall（120s）/ Stuck in the mud 或 Detracked（30/60s）→ 推定 0 = 停车 |
| 1.0 | 0 | 全库没有“无效果”的 ReduceSpeed |

- 每个方向上的 Multiplier 组合：**Front 六条全是 0.5**；Sides = 7×0.5 + 3×缺省 + 3×0.1；Rear = 4×0.25 + 3×缺省 + 3×0.9 + 2×0.5；Terrain = 3×0.5 + 3×缺省。
- 0.1 只出现在“舰桥舰长阵亡”；0.9 只在船（大多 `Panic in engine room`）。

### 3.3 TimeOut 分布

| 秒 | 条数 | 备注 |
|---:|---:|---|
| 15 | 4 | 地形 `Track in the mud`（#47360）、三船的短水浸/小水浸等 |
| 20 | 2 | 两船 `Panic in engine room` |
| 30 | 6 | 地形 Mud/Stuck、Officers（2）、BoatSmall Engine stall 等 |
| 45 | 4 | BoatMedium / BoatHeavy 的 Water ingress 与 Propeller（各 2） |
| 60 | 14 | 最多：Lost track、Captain、多数 Track/Water、Officers 等 |
| 80 | 1 | BoatSmall Propeller hit（#55302，配 ×0.25） |
| 120 | 6 | 3 个陆上 Gearbox hit + 3 个陆上 Engine stall |

范围 **15–120 秒**。按方向：Front {15,30,60}、Sides {45,60}、Rear {20,30,45,80,120}、Terrain {15,30,60}。T-34 六条：60、60、120、120、15、60。

### 3.4 Roll 分布

| {lo:hi} | 条数 | | {lo:hi} | 条数 | | {lo:hi} | 条数 |
|---|---:|---|---|---:|---|---|---:|
| 3–5 | 3 | | 6–7 | 1 | | 9–9 | 3 |
| 4–4 | 3 | | 6–8 | 3 | | 9–10 | 1 |
| 4–5 | 1 | | 6–9 | 3 | | 10–10 | 4 |
| 4–6 | 4 | | 8–9 | 7 | | | |
| 5–5 | 3 | | 8–10 | 1 | | | |

- 37/37 是 **单对 Int32→Int32 Map**（闭区间 `{lo:hi}`），全部 `1 ≤ lo ≤ hi ≤ 10`；37 个 CE 的 `Bounds` 全为 `{1:10}`。
- 分方向：Front `4–4×3、8–9×3`；Sides `4–6×4、9–9×3、6–8×3、10–10×3`；Rear `3–5×3、8–9×3、5–5×3、6–9×3`；Terrain `4–5、6–7、8–9、8–10、9–10、10–10` 各 1–2。
- **ReduceSpeed 实例之间**在同 CE/同方向不重叠（无两个 RS 吃同一 roll）。但**跨类可以同区间**：三个陆上 CE 的侧表 4–6 同时是 ReduceSpeed 与 `TCriticalEffect_ReduceRotation`（ToutTerrain #47312、Chenilles #47349、Roues #48037，均 ×0.5 / 60s，T-34 是 #47348 + #47349）；其余 34 条 RS 在其 CE/方向无其它类同区间。
- 也有空洞：T-34 侧 1–3、后 1–2、地形 6–7；原版没有要求铺满 1–10。掷到空洞是否=无效果未实测（强推测）。
- **Roll 是区间不是概率**：`{4:6}` 是 3/10 机会（若均匀 d10），不是 4/6 也不是 4–6%。

### 3.5 37 个实例全表

`方向[idx]` 中的 idx 是该对象在 CE 对应 `Effects*` List 的下标。`x` = 缺省 Multiplier（推定 0）。

| CE（简称） | 方向[idx] | id | Roll | Mult | TimeOut | Token（en） | 单位 |
|---|---|---:|---|---:|---:|---|---:|
| ToutTerrain | 侧[0] | 47311 | 4–6 | 0.5 | 60 | Track / transaxial hit | 436 |
| ToutTerrain | 侧[3] | 47314 | 9–9 | x | 60 | Lost track / transaxial broke | 436 |
| ToutTerrain | 后[0] | 47317 | 3–5 | 0.25 | 120 | Gearbox hit | 436 |
| ToutTerrain | 后[2] | 47319 | 8–9 | x | 120 | Engine stall | 436 |
| ToutTerrain | 地形[1] | 47323 | 6–7 | 0.5 | 30 | Mud | 436 |
| ToutTerrain | 地形[2] | 47324 | 9–10 | x | 30 | Stuck in the mud | 436 |
| Chenilles | 侧[0] | 47348 | 4–6 | 0.5 | 60 | Track / transaxial hit | 774 |
| Chenilles | 侧[3] | 47351 | 9–9 | x | 60 | Lost track / transaxial broke | 774 |
| Chenilles | 后[0] | 47354 | 3–5 | 0.25 | 120 | Gearbox hit | 774 |
| Chenilles | 后[2] | 47356 | 8–9 | x | 120 | Engine stall | 774 |
| Chenilles | 地形[1] | 47360 | 8–9 | 0.5 | 15 | Track in the mud | 774 |
| Chenilles | 地形[2] | 47361 | 10–10 | x | 60 | Detracked | 774 |
| Roues | 侧[0] | 48036 | 4–6 | 0.5 | 60 | Track / transaxial hit | 49 |
| Roues | 侧[3] | 48039 | 9–9 | x | 60 | Lost track / transaxial broke | 49 |
| Roues | 后[0] | 48042 | 3–5 | 0.25 | 120 | Gearbox hit | 49 |
| Roues | 后[2] | 48044 | 8–9 | x | 120 | Engine stall | 49 |
| Roues | 地形[1] | 48048 | 4–5 | 0.5 | 30 | Mud | 49 |
| Roues | 地形[2] | 48049 | 8–10 | x | 60 | Stuck in the mud | 49 |
| BoatMedium | 前[0] | 55259 | 4–4 | 0.5 | 30 | Officers injured on bridge | 10 |
| BoatMedium | 前[4] | 55263 | 8–9 | 0.5 | 15 | Water ingress | 10 |
| BoatMedium | 侧[3] | 55269 | 6–8 | 0.5 | 45 | Water ingress | 10 |
| BoatMedium | 侧[6] | 55272 | 10–10 | 0.1 | 60 | Captain killed on bridge | 10 |
| BoatMedium | 后[0] | 55273 | 5–5 | 0.9 | 20 | Panic in engine room | 10 |
| BoatMedium | 后[1] | 55274 | 6–9 | 0.5 | 45 | Propeller hit | 10 |
| BoatSmall | 前[0] | 55287 | 4–4 | 0.5 | 60 | Officers injured on bridge | 12 |
| BoatSmall | 前[4] | 55291 | 8–9 | 0.5 | 15 | Small water ingress | 12 |
| BoatSmall | 侧[3] | 55297 | 6–8 | 0.5 | 60 | Water ingress | 12 |
| BoatSmall | 侧[6] | 55300 | 10–10 | 0.1 | 60 | Captain killed on bridge | 12 |
| BoatSmall | 后[0] | 55301 | 5–5 | 0.9 | 30 | Engine stall | 12 |
| BoatSmall | 后[1] | 55302 | 6–9 | 0.25 | 80 | Propeller hit | 12 |
| BoatHeavy | 前[0] | 55331 | 4–4 | 0.5 | 30 | Officers injured on bridge | 10 |
| BoatHeavy | 前[4] | 55335 | 8–9 | 0.5 | 15 | Water ingress | 10 |
| BoatHeavy | 侧[3] | 55341 | 6–8 | 0.5 | 45 | Water ingress | 10 |
| BoatHeavy | 侧[6] | 55344 | 10–10 | 0.1 | 60 | Captain killed on bridge | 10 |
| BoatHeavy | 后[0] | 55345 | 5–5 | 0.9 | 20 | Panic in engine room | 10 |
| BoatHeavy | 后[1] | 55346 | 6–9 | 0.5 | 45 | Propeller hit | 10 |
| Helico | 侧[0] | 55609 | 4–6 | 0.5 | 60 | Transaxial hit | 262 |

**参数签名**：37 条只有 **22 个**不同 `(Roll, Multiplier, TimeOut, Token)` 组合——5 组×3（Track/transaxial 4–6 ×0.5/60；Lost track 9–9 缺省/60；Gearbox 3–5 ×0.25/120；Engine stall 8–9 缺省/120；Captain killed 10–10 ×0.1/60）、5 组×2（Officers 4–4 ×0.5/30；Panic 5–5 ×0.9/20；Water ingress 6–8 ×0.5/45；Propeller 6–9 ×0.5/45；Water ingress 8–9 ×0.5/15）、12 个单例。**同值≠同一对象**：例如 #47311 / #47348 / #48036 参数完全一样但是三个 id、各被自己的 CE 引用一次。

## 4. 缺 Multiplier 的 9 个实例（核心未决）

| id | CE | 方向[idx] | Roll | TimeOut | Token | 社区对应状态（推定） |
|---:|---|---|---|---:|---|---|
| 47314 | ToutTerrain | 侧[3] | 9–9 | 60 | Lost track / transaxial broke | 60s 不能动（cannot move） |
| 47319 | ToutTerrain | 后[2] | 8–9 | 120 | Engine stall | 120s 不能动（immobilized） |
| 47324 | ToutTerrain | 地形[2] | 9–10 | 30 | Stuck in the mud | 30s 不能动 |
| 47351 | Chenilles | 侧[3] | 9–9 | 60 | Lost track / transaxial broke | 60s 不能动 |
| 47356 | Chenilles | 后[2] | 8–9 | 120 | Engine stall | 120s 不能动 |
| 47361 | Chenilles | 地形[2] | 10–10 | 60 | Detracked | 60s 不能动 |
| 48039 | Roues | 侧[3] | 9–9 | 60 | Lost track / transaxial broke | 60s 不能动 |
| 48044 | Roues | 后[2] | 8–9 | 120 | Engine stall | 120s 不能动 |
| 48049 | Roues | 地形[2] | 8–10 | 60 | Stuck in the mud | 60s 不能动 |

**结论（推测，需 RS-T2）**：

1. 9/9 都是“不能动”类 Token；官方 Damage 页与社区表逐项说对应状态是 immobilized/cannot move。
2. 它们的 TimeOut 与社区给的禁行秒数完全对上：Lost track 60、Engine stall 120、Stuck in the mud 30/60、Detracked 60。
3. 9 个恰好在 3 个陆上 CE 的固定槽位（侧表 [3]、后表 [2]、地形表 [2]），像是有意的“停车档”；船/直升机无缺省。
4. **因此“缺 Multiplier 按 0 处理（停车）”是强推测**。反证法：若缺省是 1.0（无减速），这 9 条原版就只是放了一句“已断履带”的假提示，与三个来源的描述、以及时长/槽位设计都矛盾。但源码/默认值文档没有，**必须 RS-T2 对照**。

> 旧 `02-defense.md` 的口径“缺 Multiplier 的 9 个≈0（停车）”本轮维持；但把置信度写清楚：**是强推测，不是直接可证的字段值**。

## 5. T-34-85M 的 6 条 ReduceSpeed

**链**：`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888 → Default → TCriticalEffectModuleDescriptor #34437 CriticalEffectModule_Chenilles`（774 单位共享；同 selector 774）。同单位 `Modules["MouvementHandler"] → #22640 → TMouvementHandlerLandVehicleDescriptor #36088 → CriticalEffectModule → #34437`。`#36088` / `#22640` 各 83 单位。`#34437` 的 CE 覆盖 516 辆履带（UnitMovingType 5）+ 258 辆两栖履带（8）。

| 位置 | id | Roll | Multiplier | TimeOut | Token | 粗读 |
|---|---:|---|---:|---:|---|---|
| `EffectsOnSides[0]` | **47348** | 4–6 | 0.5 | 60 | Track / transaxial hit | 履带/横轴被击中：半速 60s |
| `EffectsOnSides[3]` | **47351** | 9–9 | **缺省** | 60 | Lost track / transaxial broke | 断履带：停 60s（推定） |
| `EffectsOnRear[0]` | **47354** | 3–5 | 0.25 | 120 | Gearbox hit | 变速箱：四分之一速 120s |
| `EffectsOnRear[2]` | **47356** | 8–9 | **缺省** | 120 | Engine stall | 引擎熄火：停 120s（推定） |
| `EffectsFromTerrain[1]` | **47360** | 8–9 | 0.5 | 15 | Track in the mud | 泥泞：半速 15s |
| `EffectsFromTerrain[2]` | **47361** | 10–10 | **缺省** | 60 | Detracked | 断履带/脱轨：停 60s（推定） |

- T-34 **正面没有 ReduceSpeed**（5 条是 ReduceIdentification / LimitVision / DisableShootInMotion / LimitPrecision / DisableShoot）。所以 T-34 的减速/停车只来自侧、后、地形。
- 6 条里 3 条缺省：`#47351`（侧 9）、`#47356`（后 8–9）、`#47361`（地形 10）。把它们当成“没写完”补 1.0 会让 9/8–9/10 档丢失停车效果。
- 侧表 4–6 同时是 #47348 ReduceSpeed 与 #47349 ReduceRotation（都 0.5/60s）；10–10 是 RemoveAmmo + AddDamages，不含 ReduceSpeed；后 10–10 是 LoseFuel + AddDamages，不含 ReduceSpeed。详细全表见 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) §4。
- project.json 的 T-34 只有这 6 个 ReduceSpeed 模块与 CE `tcriticaleffectmoduledescriptor_34437`；`tcriticaleffectmoduledescriptor_34437.EffectsOnSides` 的 `$ref` 就是它们。

## 6. 引用关系与共享

- **出边 0**：4 个属性都不是 ObjectReference。
- **入边 37 条**：递归扫描全库 126,019 个对象的所有 ObjectReference，命中这 37 个 id 的边正好 37 条；37 个对象各恰 1 条；**全部来自 `TCriticalEffectModuleDescriptor` 的 4 个 Effects* 列表**，无其它类/属性入边。方向：**Sides 13、Rear 12、Front 6、Terrain 6**。
- **对象级无共享**：没有哪个 ReduceSpeed 被两个 CE 或同一 CE 两个列表共用（1 边/对象）。
- **表级共享极重**：对象只服务其所在 CE；CE 被大量单位共享：
  - `#34437` Chenilles → **774** 单位（T-34 的 #47348 等 6 条都作用在这 774 单位上）
  - `#34411` ToutTerrain → **436**；`#43694` Helico → **262**；`#35338` Roues → **49**
  - BoatSmall **12**；BoatMedium／BoatHeavy 各 **10**
  - 合计带 ReduceSpeed 的 CE 覆盖 **1,553/2,204** 单位。
- **值级重复**：37 条只有 22 个不同参数签名；同值的独立对象（如 #47311/#47348/#48036）分属各自 CE，改一个不会改另一个，但会改它所在 CE 的所有单位。
- 无“未用/遗留”的 ReduceSpeed；Airplane/Infanterie 为 0 不是遗漏，是它们没有这张表。

## 7. 社区资料对照：数值语义怎么定下来

| 社区条目 | 社区给的数值 | 对应 NDF（例） | 是否对上 |
|---|---|---|---:|
| Gearbox hit | 120s，速度降到 **1/4** | #47354 / #47317 / #48042：0.25，120s | ✅ |
| Track / transaxial hit（地面） | 60s，速度 **1/2** | #47348 / #47311 / #48036：0.5，60s | ✅ |
| Lost track / transaxial broke | 60s，**cannot move** | #47351 / #47314 / #48039：缺省，60s | 推定 ✅ |
| Engine stall（陆上） | 120s，**cannot move** | #47356 / #47319 / #48044：缺省，120s | 推定 ✅ |
| Detracked | 60s，**cannot move** | #47361：缺省，60s | 推定 ✅ |
| Stuck in the mud | 30/60s，**cannot move** | #47324（30）/ #48049（60）：缺省 | 推定 ✅ |
| Mud（轮式/轻轮） | 30s，速度 **1/2** | #47323（ToutTerrain）/ #48048（Roues）：0.5，30s | ✅ |
| Track in the mud（履带） | 15s，速度 **1/2** | #47360：0.5，15s | ✅ |
| Water ingress | 15/45s，速度 **1/2** | #55263（15）/ #55269（45）/ #55297（60 小艇）等：0.5 | ✅（小艇有 60s 变体） |
| Officers injured on bridge | 30s，速度 **1/2** | #55259 / #55331：0.5，30s；BoatSmall #55287 是 60s | 部分（BoatSmall 变体） |
| Captain killed on bridge | 60s，速度 **10%** | #55272 / #55300 / #55344：0.1，60s | ✅ |
| Panic in engine room | 20s，速度 **90%** | #55273 / #55345：0.9，20s | ✅ |
| Propeller hit | 45s，速度 **1/2** | #55274 / #55346：0.5，45s；BoatSmall #55302 是 0.25，80s | 部分（BoatSmall 变体） |
| 直升机 Transaxial hit | 30s，速度 **1/2** | #55609：0.5，**60s** | ❌ wiki 30s vs NDF 60s |
| BoatSmall Engine stall | 社区表未单列 | #55301：**0.9**，30s | Token 与效果解耦 |

- **官方 Damage 页只给措辞、不给数字**：`Gearbox hit: speed comes down considerably until the timer comes to an end`；`Track/Transaxial stuck: ... immobilized until the timer comes to an end`；`Detracked: ... immobilized until the timer comes to an end`；`Engine stall: the unit is immobilized`；`Muddy ground / Arduous ground: moves more slowly ...`。这些措辞支持“缺省 = 停车”和“Multiplier = 速度倍率”。
- 带数字的社区来源是 **읽기전용위키(나무위키 미러)「워게임 시리즈」§4.6 상태이상**，它注明参考了 WGRD Critical Hits 文档（Google Docs 本次无法打开）。它把陆上 0.5/0.25/缺省 的数值和秒数逐项对上，是“Multiplier = 速度乘数、缺省 = 停车”的主要旁证。
- **与当前 build 的差异**：该 wiki 的直升机 `Transaxial hit` 写 30s，而本 build NDF 是 60s；BoatSmall 的差异（Officers 60s、Small water ingress、Water ingress 60s、Engine stall 0.9/30s、Propeller 80s/0.25）也不在它的通用条目里。以 NDF 为准，并在 RS-T9/T10 实测确认。
- 其他来源（官方 Damage 页、Wargame Fandom、Values Manual、Reddit Boot Camp）只用来核对“这些状态意味着什么”（immobilized / 减速），没有 ReduceSpeed 字段的直接说明。

## 8. 怎么用 / 怎么改

### 8.1 选模板

| 需求 | 推荐模板（实例） | 说明 |
|---|---|---|
| 履带/坦克 半速 60s | `#47348`（侧 4–6，0.5，60s） | T-34 用法；三个陆上 CE 同值但各自 id |
| 履带/坦克 四分之一速 120s | `#47354`（后 3–5，0.25，120s） | Gearbox hit |
| 履带/坦克 停车类 | `#47351`（侧 9，60s）、`#47356`（后 8–9，120s）、`#47361`（地形 10，60s） | 缺省 Multiplier；要显式可写 0.0 |
| 轮式全地形 | ToutTerrain #34411 的 6 条（#47311…#47324） | #47323 Mud 是 6–7 30s×0.5；#47324 Stuck 9–10 30s 缺省 |
| 轮式重 | Roues #35338 的 6 条（#48036…#48049） | 地形区间与 ToutTerrain 不同；Mud 4–5，Stuck 8–10 |
| 船 轻度减速 90% | `#55273` / `#55345`（后 5，0.9，20s） | Panic in engine room |
| 船 重减速 10% | `#55272` / `#55300` / `#55344`（侧 10，0.1，60s） | Captain killed on bridge |
| 船 水浸/螺旋桨 | `#55263 / #55269 / #55274` 等 | 三船数值不完全一样，见 §3.5 |
| 直升机 半速 | `#55609`（侧 4–6，0.5，60s） | 唯一一条；Token `Transaxial hit` |
| 飞机/步兵 | — | 它们的 CE 里没有 ReduceSpeed |

### 8.2 NDF 级：只改 T-34 一台（推荐流程）

1. **clone CE** `#34437` → CE′（保留 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName`、`Bounds`、`TerrainCriticalEffectTimer`、4 个 Effects 列表的长度/顺序）。不要原地改 #34437（774 单位）。
2. **clone 要改的 ReduceSpeed**（如 #47348）→ RS′，只改 `Roll` / `Multiplier` / `TimeOut`（`Token` 可沿用作文案）；在 CE′ 对应 `EffectsOnSides / EffectsOnRear / EffectsFromTerrain` 列表里把旧引用换成 RS′。
3. **clone selector** `#20888` → S′，`S′.Default = CE′`，把 `Unit_T34_85M.Modules["CriticModule"]` 的 selector 换成 S′。
4. **另一条入边也接到 CE′**：clone `TMouvementHandlerLandVehicleDescriptor #36088` → MH′，`MH′.CriticalEffectModule = CE′`；clone 其 selector `#22640` 并把 unit 的 `MouvementHandler` 换到新 selector。全库原版 2,204/2,204 单位两条入边指向同一个 CE，只改一边会留下旧表。
5. `python core/unit_editor.py check` 校验。（以上细节同 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) §6/§8。）

### 8.3 在 `project.json` / `/unit` 页改（当前仓库）

- `data/editor/project.json`（meta.schema=`wargame-rd-131544`）现在是 T-34 整图：**1 单位 / 206 模块**，其中有 T-34 的 6 个 ReduceSpeed 与 CE `tcriticaleffectmoduledescriptor_34437`；CE 的 `EffectsOnSides/Rear/FromTerrain` 就是这些 `$ref`；`tmouvementhandlerlandvehicledescriptor_36088.CriticalEffectModule` 也 ref 同一个 CE。
- 命令行示例：

```powershell
python core\unit_editor.py clone-module tcriticaleffect_reducespeed_47348 --id g_rs
python core\unit_editor.py set g_rs Multiplier 0.2
python core\unit_editor.py set g_rs TimeOut 30

python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# 用 /unit 模块页的「接引用 / 移除引用」把 g_ce 列表里的旧 RS 换成 g_rs；
# 或 set g_ce EffectsOnSides 'json:[{"$ref":"g_rs"}, ...]'（保留其它条目）

python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule '@g_ce'
# 再把 Unit_T34_85M 的 CriticalEffectController → g_ce、
# MouvementHandlerController → g_mh（link 命令 / 页面「改默认 / 接引用」）
python core\unit_editor.py check    # 原项目 0 errors / 2 warnings
```

- `/unit` 页：`Unit_T34_85M` → 模块页 `TCriticalEffectModuleDescriptor #34437` → 点 `EffectsOnSides[0]` 的 `#47348` 进入 ReduceSpeed 对象页 → 「克隆此模块」→ 改属性 → 回 CE 页把引用换成克隆体。右侧 KB 会显示本档案。
- 当前 project 只是编辑草稿，**还没导出回 NDF**；要进游戏仍需导出器/社区工具。2 条 warnings 是原版 GhostManager / Cadavre 缺 Default 的既有现象，不是改坏了。

### 8.4 常见需求速查

| 想要 | 改什么 | 提示 |
|---|---|---|
| 半速 60s 更狠 | `#47348.Multiplier 0.5→0.05`，`TimeOut 60→30` | 预期几乎停 30s（旧 D13 / RS-T1） |
| 更容易被侧击减速 | clone CE；`#47348.Roll {4:6}→{1:10}`，并把同侧表其它条目处理掉 | 侧 4–6 还有同区间的 ReduceRotation；先 RS-T3 / RS-T8 |
| 只轻微减速 | 显式 `Multiplier=0.9`（参考 #55273） | 缺 Multiplier 是停车，不是“不变” |
| 更久/更短 | 改 `TimeOut`（15–120 秒样本） | 0/负数未测 |
| 正向也减速（仅船） | 船的 `EffectsOnFront` 已有 2 条；陆地没有 | 给陆地加条目要自行 clone CE 并接受未验证 |
| 让提示文字不同 | 改 `Token` hash | UI 文案（推测），不改效果 |
| 地形减速 | 只对 `EffectsFromTerrain`（3 个陆上 CE 各 2 条） | 触发概率在地形，不在本类；参考 CE 的 CM-T5/T6 |

## 9. 坑（必须记住）

1. **缺 Multiplier ≠ 无效果**：9 个缺省全是停车类；要轻微减速必须显式写 0.9 之类。反之想做“无效果占位”别删 Multiplier。
2. **Multiplier 是乘数不是百分数**：0.5=半速、0.25=四分之一、0.1=10%、0.9=90%；写 50 不是半速。全库没有 1.0 的 ReduceSpeed。
3. **对象不共享，CE 表共享**：#34437 774 单位、#34411 436、#43694 262、#35338 49、船 10/12/10。改任何 RS 对象会波及整张 CE 的所有单位；改前 clone CE + RS，只改一台还要同步两条入边（selector 与 MH）。
4. **T-34 6 条不是 37 条，其中 3 条缺 Multiplier**（#47351 / #47356 / #47361）。不要“补全”1.0，也不要删这 3 条。
5. **跨类同 Roll 区间会重叠**：三陆上 CE 侧 4–6 同时是 ReduceSpeed（0.5/60s）和 ReduceRotation（0.5/60s）；旧 02-defense 的“同方向互不重叠”不准确（RS 彼此不重叠，但跨类可以）。其余 34 条 RS 无同向跨类重叠。
6. **Roll 有空洞**：T-34 侧 1–3、后 1–2、地形 6–7；原版不要求铺满。掷到空洞是否无事发生是强推测；不要随意“补满”。
7. **Roll 是闭区间**（{4:6} 含 4/5/6），不是概率小数/权重；须在 Bounds {1:10} 内。精确抽样机制未定。
8. **Token 只是 UI 文本**：BoatSmall 的 `#55301` Token `Engine stall` 却配 0.9/30s；`#55302` `Propeller hit` 是 80s×0.25。别用 Token 判停车/倍率。
9. **三船不是一套数**：BoatMedium 与 BoatHeavy 的 6 条同值（但各自独立 id）；BoatSmall 的 6 条里 5 条不同（Officers 30→60s、Small water ingress、Water ingress 45→60s、尾部 `Engine stall` 0.9/30s（不是 Panic 0.9/20s）、Propeller 45s×0.5→80s×0.25），仅 Captain killed 60s×0.1 同。
10. **正面没有陆上/直升机 ReduceSpeed**：Front 的 6 条全在三船；T-34 正面 0 条。坦克只有侧面、后方、地形能减速/停车。
11. **Airplane（279）与 Infanterie（372）没有 ReduceSpeed**；全库 37 条只在 7 份 CE。
12. **两条入边必须一起接**：2,204/2,204 原版 CriticModule.Default 与 MouvementHandler.CriticalEffectModule 同 CE；selector #20888 774 单位、MH #36088/#22640 各 83 单位也可共享，只改一边会不一致。
13. **在 project 里改**：`data/editor/project.json` 只有 T-34 的 6 个 RS 与 #34437；clone-module 后再 set；列表引用用『接引用/移除引用』；改完 check。project 是草稿，不能直接写回 NDF。
14. **TimeOut 边界**：0 / 负数 / 缺省的行为未知；别当“立即恢复”。15 秒是最短原版样本。
15. **Float32 显示**：0.1/0.9 变 0.10000000149011612 / 0.8999999761581421 是正常精度。

## 10. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **RS-T1** | Multiplier 与 TimeOut 是否按乘数/秒生效（旧 D13） | 复制 T-34；clone CE #34437→CE′、#47348→RS′（0.5→0.05、60→30）；两入边接 CE′；机炮打侧面 ≥3 次，对照原版 | 速度约 5%、约 30s 恢复；原版半速 60s |
| **RS-T2** | 缺 Multiplier 是否 = 0（停车） | 复制 T-34 + CE′ + #47351；A 原样缺省，B 显式 0.0，C 显式 1.0；侧表只留该条 Roll {1:10}；打 ≥1 次 Lost track 后测 60s 速度 | A≈B（停）→缺省 0；A≈C（不变）→缺省 1.0；介于则记等效值。**最关键** |
| **RS-T3** | Roll 是否 1–10 闭区间抽签（旧 D14） | CE′ 侧表只留 #47348 克隆，Roll 1–10 / 3–5 / 5–5 三臂；每臂 ≥30 次侧暴击统计 'Track / transaxial hit' 出现率 | 100% / ≈30% / ≈10% 且出现即减速→区间抽签；否则重解 |
| **RS-T4** | 重复触发是刷新还是叠加 | CE′ 侧表只留 #47348 克隆（0.5/60，Roll {1:10}）；减速中再触发第二次，测速度 0.5 vs 0.25、计时是否重置 | 刷新→仍 0.5 时间变长；乘算→0.25；不续时→原计时 |
| **RS-T5** | Multiplier 作用于哪些运动量/如何叠加 | #47348 0.5/60 触发后（先移除 #47349 ReduceRotation 以拆开），测公路/越野前进极速、倒车、加速、车体转向、炮塔转速、油耗；另保留 #47349 对照 | 至少前进极速减半；是否只速度上限/加速度等由实测定；与同 Roll 的转动减速是否叠加 |
| **RS-T6** | TimeOut 的边界与时钟 | #47348 克隆设 TimeOut 0 / −1 / 0.1 / 3600，触发后观察恢复时机；另触发后静止 30s 再动 | 0/负未知（立即/永不）；0.1 约即时；静止是否计时 = TimeOut 是否绝对秒数 |
| **RS-T7** | Token 是否只是 UI | #47348 克隆 0.5/60 不变，只换 Token 文本 hash；另一臂删 Token；侧击后看效果/文案/校验 | 效果不变，只文案变/消失→仅 UI；若删后不生效则仍需 Token |
| **RS-T8** | 同 Roll 多条是否都生效 | CE′ 侧表只留 #47348 克隆与 #47349 克隆（ReduceRotation），均 Roll {1:10}、0.5/60；侧击一次，同时测速度和转向/炮塔转速 | 两者都半→全部生效；只中一种→择一/轮流；回答原版 4–6 组合 |
| **RS-T9** | 直升机 Transaxial hit 60s vs wiki 30s | 复制使用 #43694 的直升机（如 AH-1）；clone CE、#55609，侧表只留该条并将其 Roll 设 {1:10}，侧击 ≥3 次测半速持续时间 | 以实测确认 60s（NDF）还是 30s（wiki）；速度指最大平飞速度 |
| **RS-T10** | BoatSmall 'Engine stall' 是否只是文本 | 复制 BoatSmall（CE #43401），clone CE、#55301（后 5，30s，0.9，'Engine stall'）；尾表只留它、Roll {1:10}，尾击后测速/恢复 | 显示 Engine stall 但剩 90% 速度 30s（不是停车）→Token 仅文案 |
| **RS-T11** | 地形 ReduceSpeed 时长/触发 | 复制 T-34，clone CE、#47360（0.5/15s），地形表只留它、Roll {1:10}；ForetDense/ForetLegere 行驶 2–3 分钟，计数并测速；另静止对照 | 每次 Track in the mud 半速 15s；移动才触发；离开森林时按计时还是立即恢复 |

## 11. 未决问题（open_questions 摘要）

1. **缺 Multiplier 的运行时默认值**：0.0（停车）还是别的（例如 1.0）？所有旁证指向停车，但没有字段/文档直说 → RS-T2。
2. **Roll 的精确算法**：均匀 d10？空洞 = 无效果？多效果同区间 = 全部生效还是随机择一？列表顺序是否有意义？→ RS-T3 / RS-T8。
3. **Multiplier 的作用范围与叠加**：只乘最大前进速度，还是也影响加速度、倒车、车体转向、炮塔转速、公路/越野与油耗？与掉血档速度乘数、压制档、地形减速、多个 ReduceSpeed 同时生效时如何组合？→ RS-T5 / RS-T4。
4. **重复触发的语义**：刷新 TimeOut、乘算叠加（0.5→0.25）、还是取最严？计时从首次还是每次重算？→ RS-T4。
5. **TimeOut 边界与计时**：0/−1/缺省的行为；静止/暂停/维修是否暂停；恢复是瞬时还是渐变？→ RS-T6。
6. **地形减速 vs 离开地形**：官方说 Muddy ground 直到离开泥地、Arduous ground 直到计时或地形结束；NDF 又有 TimeOut 15/60s；谁是先到者、离开是否立即恢复未验证。
7. **与社区表的差异**：直升机 Transaxial 30 vs 60s；BoatSmall 的 Engine stall 0.9/30s、Propeller 80s/0.25、Officers 60s 是船型变体还是来源旧版？→ RS-T9 / RS-T10。
8. **Token 是否纯 UI**：删 Token 是否仍生效、只是没提示？37/37 都有 Token，无原版缺省样本 → RS-T7。
9. **Multiplier 的合法范围**：>1（加速）或负值能否写？编辑器只做 Float32 类型校验，引擎是否 clamp 未知。
10. **Roll 越界 / Bounds 被改**：超出 Bounds 是不触发、报错还是照抽？Bounds 是否参与掷骰（CE 的 CM-T4）？
11. **同方向多条效果是否独立抽签**：一次暴击只掷一个数，4–6 同时命中 ReduceSpeed 与 ReduceRotation 时是都中还是只中一条/按优先级？
12. **对象没有 ClassNameForDebug / debug 名**：新克隆的 RS 在 NDF 里要不要写名字、导出器/引擎如何识别，未知（project 的 `tcriticaleffect_reducespeed_<id>` 只是项目命名惯例）。

## 12. 证据 & 来源

**数据证据（本轮 `%TEMP%` 只读脚本，对 `data/ndf/everything.ndfbin` + `core/ndf.py` / `ndf_explore.py` / `schema_reference.py` + 游戏 en 字典 11,992 条重算）**

- 类 id 130，37 个对象；4 个声明属性（prop id 738–741）：Roll、Token、TimeOut、Multiplier。填充：Roll 37/37、Token 37/37、TimeOut 37/37、Multiplier 28/37。与 `data/reports/schema_reference.json` 的 37 objects / 4 props 一致。
- 37 个 id：47311, 47314, 47317, 47319, 47323, 47324, 47348, 47351, 47354, 47356, 47360, 47361, 48036, 48039, 48042, 48044, 48048, 48049, 55259, 55263, 55269, 55272, 55273, 55274, 55287, 55291, 55297, 55300, 55301, 55302, 55331, 55335, 55341, 55344, 55345, 55346, 55609。28 个写 4 属性；9 个写 3 属性（只缺 Multiplier）；均无 ClassNameForDebug。
- 取值分布（Multiplier / TimeOut / Roll / Token）见 §3，与 `distribution` 字段及 JSON `instances`（37 条逐条记录）一致。
- 引用：全库递归 ObjectReference 扫描，37 个对象 37 条入边、各 1 条、全部来自 CE 的 4 个 Effects*（Sides 13 / Rear 12 / Front 6 / Terrain 6）；无其它类入边、无未用。
- CE：7 份含 ReduceSpeed（每份 6/6/6/6/6/6/1），Airplane/Infanterie 0；CE 覆盖单位 436/774/49/10/12/10/262；两条单位入边（CriticModule selector 与 MH.CriticalEffectModule）逐单位一致，0 mismatch；合计带 RS 的 CE 覆盖 1,553/2,204 单位。
- T-34：`#19914 → #20888 → #34437`（774 单位）与 `#22640 → #36088 → #34437`；6 条 RS 的 id/方向/下标/值如 §5；正面 0。
- 9 个缺 Multiplier 的实例与社区 immobilised 时长逐项吻合（§4）。
- `data/editor/project.json`：1 单位 / 206 模块；6 个 RS（tcriticaleffect_reducespeed_47348/47351/47354/47356/47360/47361）+ CE `tcriticaleffectmoduledescriptor_34437` + MH `tmouvementhandlerlandvehicledescriptor_36088` 的 `CriticalEffectModule` 引用。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt:8453` 基类 `TCriticalEffect`、`:8454` 子类 `TCriticalEffect_ReduceSpeed`（类在可执行文件中真实存在）。

**来源**

- `docs/modules/DEEP_PLAN.md` §2（档案字段标准）
- `docs/modules/02-defense.md` §TCriticalEffect_ReduceSpeed（L112–118）、§TCriticalEffectModuleDescriptor（L104–110）、§口径与不确定项（L269–270）——旧浅层，本轮逐项复核并更正“同方向互不重叠”
- [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) / `.json`（同族深层档案：CE 结构、T-34 四向全表、Roll/Bounds 强推测、两条入边）
- `docs/modules/deep/TMouvementHandlerHelicopterDescriptor.md`（#43694 侧表含 #55609）
- `docs/modules/00-overview.md` §3；`docs/UNIT_AUTHORING_GUIDE.md` §3.2 / §3.5 / §3.6；`docs/NDF_DATA_GRAMMAR.md` §4.2；`docs/UNIT_SCHEMA.md` L351
- `docs/UNIT_EDITOR.md` §2；`docs/TABLE_EDITOR.md` §对象页面式单位拼装（clone-module / set / add_ref / remove_ref）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`（查过：本快照无 Critical Effect 专节）、`movement-sensors.md`（仅燃料 LossRatio/TimeOut）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`（CriticModule→TCriticalEffectModuleDescriptor）
- [Eugen 官方 Damage 系统](https://www.wargame-rd.com/en/rd-gameplay-damage.html)
- [읽기전용위키(나무위키 미러)「워게임 시리즈」§4.6 상태이상](https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88)（逐项数字；注明参考 WGRD Critical Hits）
- [Wargame Fandom「Damage」](https://wargame.fandom.com/wiki/Damage)（本次 fetch 超时，仅搜索摘要）
- [Wargame Values Manual（ResidentMario/wargame）](https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf)（搜索摘要：基础 1% 暴击、步兵除外）
- [Reddit r/wargamebootcamp「Boot Camp guide 2.1」](https://www.reddit.com/r/wargamebootcamp/comments/4xiyik/boot_camp_guide_21_basic_combat_mechanics/)（搜索摘要；镜像 fetch 超时）
- `archive/shelved/reverse_engineering/re_rtti.txt:8453–8454`
- `data/ndf/everything.ndfbin`、`data/reports/schema_reference.json`、`data/editor/project.json`、游戏 en 字典（`core/game_data.py` + `core/schema_audit.load_dic_index`）
- 搜索关键词（未找到专门页面）：`TCriticalEffect_ReduceSpeed`、`ReduceSpeed wargame Multiplier`、`WGRD critical Roll 1-10`、`Gearbox hit speed`、`Track / transaxial hit TimeOut`、`WGRD Critical Hits`（Google Docs 链接受阻）

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- Reddit r/wargamebootcamp「Boot Camp guide: 2.1 - Basic combat mechanics」：https://www.reddit.com/r/wargamebootcamp/comments/4xiyik/ （搜索摘要：Engine Stall = vehicle cannot move for the duration；镜像 fetch 超时）
