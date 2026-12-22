# TCriticalEffect_AddDamages · 致命伤·追加伤害（深度档案）

> 状态 **needs_test**（18 实例 / 3 个声明属性 / 全部取值 / 18 条入边 / 方向 / 单位覆盖 / T-34 / 同 Roll 配对 / 满血击杀阈值 = 回库确定；“Damages=固定 HP 追加、与 MaxDamages 同尺度”有官方 Damage 页、readonly wiki 与 TModernWarfareDamageModuleDescriptor 档案互证；是否无视装甲、是否触发掉血档/士气、与普通命中扣血的先后、Roll 与同 Roll 多条的精确执行顺序未实测，tests 全部 not_run）。  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_AddDamages.json](../../../data/modules/deep/TCriticalEffect_AddDamages.json) · 作者 deep-adddamages · 2026-12-21

## 1. 一句话 & 在链上的位置

**暴击后立刻追加的固定 HP 伤害。** 它挂在 `TCriticalEffectModuleDescriptor` 的四个 `Effects*` 列表里；一次暴击的 Roll 落在 `{9:9}` / `{10:10}` 时执行，按 `Damages` 扣 1–50 点 HP（与 `MaxDamages` 同尺度），**没有 TimeOut、没有概率字段**。18 条全部在用，分布在 8 份 CE（9 份中只有 Infanterie 没有），覆盖 **1,832 / 2,204** 个单位；16/18 与同 Roll 的 `RemoveAmmo` / `LoseFuel` 配成“弹药内爆 / 油箱爆炸 / 涡轮故障”等事件。它不必定秒杀：满血只有 BoatMedium 的 50 点侧/后能杀 Chamsuri/Osa；T-34 侧 +2.0（20%）、后 +1.0（10%）。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888 → Default → #34437 CriticalEffectModule_Chenilles
 │    ├─ EffectsOnSides[4]  #47352 RemoveAmmo  {10:10} LossRatio 1.0  Token "Ammo internal explosion"
 │    ├─ EffectsOnSides[5]  #47353 AddDamages {10:10} Damages   2.0  (无 Token)
 │    ├─ EffectsOnRear[3]   #47357 LoseFuel   {10:10} LossRatio 1.0  Token "Fuel tank explosion"
 │    └─ EffectsOnRear[4]   #47358 AddDamages {10:10} Damages   1.0  (无 Token)
 └─ Modules["MouvementHandler"] → #22640 → #36088 → CriticalEffectModule → #34437
```

- 本类只声明 **3 个属性**（prop 752 / 753 / 888，按声明顺序）：`Roll`、`Damages`、`Token`。**没有 `TimeOut`，也没有单数的 `Damage`**。类 id 134。
- 3 个属性都不是 ObjectReference → **无出边**（18 个对象没有任何对象引用）。
- 18 个对象**各被 1 个 CE 引用 1 次**；没有孤儿、没有跨 CE 共享。
- **概率不在本类**：先由 `TAmmunition.HitRollRule` 的 `TModernWarfareHitRollRule.MinimalCritProbability`（T-34 三弹均 0.01）与命中流程触发暴击；方向表选哪条由 CE 的 `Effects*` + `Roll` + `Bounds {1:10}` 决定。
- 18 条 `Roll` 全在最高两档：`{10:10}`×15、`{9:9}`×3；3 条 `{9:9}` 全是三型船的 `EffectsOnSides`。
- 16/18 与同 CE/同方向/同 Roll 的一条 `RemoveAmmo` 或 `LoseFuel` 严格配对；只有 Airplane 的 #56830/#56834 独立。

## 2. 三个声明属性（3/3，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 18/18 | 在 CE 表里被抽中的 Roll 区间 | `{10:10}`×15、`{9:9}`×3；全在 1–10 最高档。改区间=改触发机会；须在 `Bounds {1:10}` 内。见 §2.1 |
| **`Damages`** | `Float32` | 18/18 | 立刻追加扣除的 HP 点数（同 `MaxDamages` 尺度） | 1.0×3、2.0×6、5.0×3、25.0×2、50.0×4；范围 1.0–50.0。不是百分比 / AP / 压制。见 §2.2 |
| **`Token`** | `LocalisationHash` | 11/18 | UI 暴击提示文本 hash | 5 个文本；7 条缺省。只影响文案（推测）；T-34 两条均无，推断文本在同伴上。见 §2.3 |

### 2.1 `Roll` 是区间，不是概率

- 18/18 为**单对 Int32→Int32 Map**，不是 List、不是概率小数；全部 `1 ≤ lo ≤ hi ≤ 10`。9 份 CE 的 `Bounds` 都是 `{1:10}`。
- 分布只有两种：`{10:10}`×15；`{9:9}`×3（#55270 / #55298 / #55342，全部是 BoatMedium / BoatSmall / BoatHeavy 的 `EffectsOnSides`）。
- 全库 133 个 `TCriticalEffect_*` 对象中：`{10:10}` 共 37 条（AddDamages 占 15 条）、`{9:9}` 共 9 条（AddDamages 占 3 条）——本类 18 条全部落在最高两档，没有一条低档。
- 若按 CE 档案的“每次暴击从 Bounds 均匀抽 1–10”模型，`{10:10}` 与 `{9:9}` 都是一个骰面的 10%，不是“10–10% 概率”；`{1:10}` 才是必中。**确切抽样未实测**（§9 / CE 档案）。
- 同一 Roll 的重叠不是偶发：16/18 条同 Roll 上有一条同伴（§4）。改 Roll 时不能只看 AddDamages。
- 船侧为何是 `{9:9}` 而非 `{10:10}`：三型船侧表的 `{10:10}` 被 `ReduceSpeed`（Captain killed on bridge，#55272 / #55300 / #55344）占用；AddDamages + RemoveAmmo 这对被放到 `{9:9}` 看起来是为避开它（数据事实 + 设计意图推测）。

### 2.2 `Damages` 是绝对 HP，不是百分比

- 18/18 填；**1.0×3、2.0×6、5.0×3、25.0×2、50.0×4**；范围 1.0–50.0；无 0 / 负 / 缺省。
- 场景：陆上（ToutTerrain / Chenilles / Roues）侧 2.0、后 1.0；直升机侧 2.0；固定翼侧/后 2.0；BoatSmall 三向 5.0；BoatMedium / BoatHeavy 前 25.0、侧 50.0、后 50.0。
- 与 `TModernWarfareDamageModuleDescriptor.MaxDamages` 同尺度（真实 HP；WGRD Toolkit 把 MaxDamages 叫 Health，Values Manual 叫 HP）。T-34 的 `#34656`：MaxDamages 10.0 / MaxHPForHUD 10；2.0=20%、1.0=10%。
- **非** AP / 穿甲、**非** 压制、**非** 百分比。写 50 对 10 HP 坦克=5 倍过杀，对 300 HP 舰只掉 1/6。
- **没有 TimeOut**：不是 DoT；给克隆对象写 `TimeOut` 会被 check 判“未声明属性”，也不会变成持续伤害。

### 2.3 `Token` 的完整文本（5 个，11/18）

| Token（en） | 次数 | 哪一条 |
|---|---:|---|
| Explosion in ammo room | 4 | 三船前/侧：Medium #55264（25）、#55270（50）；Heavy #55336（25）、#55342（50） |
| Fuel tank fire | 2 | BoatMedium #55275、BoatHeavy #55347（后 50） |
| Ammo box explosion | 2 | BoatSmall #55292（前 5）、#55298（侧 5） |
| Critical incendiary | 2 | Airplane #56830（侧）、#56834（后） |
| Engine fire | 1 | BoatSmall #55303（后 5） |
| **缺省** | **7** | 三陆上 CE 各 2（#47316 / #47321 / #47353 / #47358 / #48041 / #48046）+ Helico #55612 |

- 缺省 7 条**全部**与一个带 Token 的同 Roll 同伴配对（陆上 RemoveAmmo / LoseFuel、Helico LoseFuel）。T-34 自己两条 AddDamages 没 Token，但同 Roll 同伴带 `Ammo internal explosion` / `Fuel tank explosion`，社区事件名也正好对应——**推断** HUD 文案来自同伴（待 AD-T8 实测）。
- Token 只说明文案（未测删除后是否完全无提示）；同一个 `Explosion in ammo room` 同时配 25 与 50。不要用 Token 反推数值。

## 3. 18 个实例的分布（全量回库）

### 3.1 方向 × CE 矩阵

| CE | Front | Sides | Rear | Terrain | 合计 | 该 CE 单位数 |
|---|---:|---:|---:|---:|---:|---:|
| `#34411` ToutTerrain | 0 | 1 | 1 | 0 | **2** | 436 |
| `#34437` Chenilles（T-34） | 0 | 1 | 1 | 0 | **2** | 774 |
| `#35338` Roues | 0 | 1 | 1 | 0 | **2** | 49 |
| `#43388` BoatMedium | 1 | 1 | 1 | 0 | **3** | 10 |
| `#43401` BoatSmall | 1 | 1 | 1 | 0 | **3** | 12 |
| `#43434` BoatHeavy | 1 | 1 | 1 | 0 | **3** | 10 |
| `#43694` Helico | 0 | 1 | 0 | 0 | **1** | 262 |
| `#45192` Airplane | 0 | 1 | 1 | 0 | **2** | 279 |
| `#34537` Infanterie | 0 | 0 | 0 | 0 | **0** | 372 |
| **合计** | **3** | **8** | **7** | **0** | **18** | **2,204** |

- 18 条全部有入边、全部可达（无未用/孤儿）；**没有任何 AddDamages 被两个 CE 或同 CE 两个列表共享**（18 条边 → 18 个不同对象，各 1 次）。
- **带 AddDamages 的 CE 覆盖 1,832 / 2,204 单位**：436+774+49+10+12+10+262+279。Infanterie 372 没有 AddDamages；官方/社区说步兵不吃暴击，一致。
- 按方向的覆盖单位：**Sides 1,832**（全部 8 份 CE）；**Rear 1,570**（除 Helico 外的 7 份）；**Front 32**（仅三船，10+12+10）；**Terrain 0**。
- 单位数按 `TUniteAuSolDescriptor.Modules["CriticModule"] → TModuleSelector.Default` 统计；用 `MouvementHandler.CriticalEffectModule` 独立统计也是同一组数，2,204/2,204 单位 0 mismatch、0 个 selector 缺 Default。

### 3.2 18 条全表

`方向[idx]` = 在 CE 对应 `Effects*` List 中的下标。“同 Roll 伙伴”是同一 CE/方向/同一 Roll 的另一条效果（不是对象引用，只是同表并列）。最后一列是“该 CE 中 MaxDamages ≤ Damages 的单位数”（满血可以被这一条打死）。

| CE | 方向[idx] | id | Roll | Damages | Token（en） | 同 Roll 伙伴 | 单位 | 满血击杀 |
|---|---|---|---:|---:|---|---|---:|---:|
| ToutTerrain | 侧[5] | 47316 | 10–10 | 2.0 | — | RemoveAmmo 1.0 `Ammo internal explosion` | 436 | 0 |
| ToutTerrain | 后[4] | 47321 | 10–10 | 1.0 | — | LoseFuel 1.0 `Fuel tank explosion` | 436 | 0 |
| Chenilles | 侧[5] | **47353** | 10–10 | **2.0** | — | RemoveAmmo 1.0 `Ammo internal explosion` | 774 | 0 |
| Chenilles | 后[4] | **47358** | 10–10 | **1.0** | — | LoseFuel 1.0 `Fuel tank explosion` | 774 | 0 |
| Roues | 侧[5] | 48041 | 10–10 | 2.0 | — | RemoveAmmo 1.0 `Ammo internal explosion` | 49 | 0 |
| Roues | 后[4] | 48046 | 10–10 | 1.0 | — | LoseFuel 1.0 `Fuel tank explosion` | 49 | 0 |
| BoatMedium | 前[5] | 55264 | 10–10 | 25.0 | Explosion in ammo room | RemoveAmmo 0.25 | 10 | 0 |
| BoatMedium | 侧[4] | 55270 | 9–9 | 50.0 | Explosion in ammo room | RemoveAmmo 0.25 | 10 | **2** |
| BoatMedium | 后[2] | 55275 | 10–10 | 50.0 | Fuel tank fire | LoseFuel 1.0 (`Fuel leak`) | 10 | **2** |
| BoatSmall | 前[5] | 55292 | 10–10 | 5.0 | Ammo box explosion | RemoveAmmo 0.25 | 12 | 0 |
| BoatSmall | 侧[4] | 55298 | 9–9 | 5.0 | Ammo box explosion | RemoveAmmo 0.25 | 12 | 0 |
| BoatSmall | 后[2] | 55303 | 10–10 | 5.0 | Engine fire | LoseFuel 1.0 (`Fuel leak`) | 12 | 0 |
| BoatHeavy | 前[5] | 55336 | 10–10 | 25.0 | Explosion in ammo room | RemoveAmmo 0.25 | 10 | 0 |
| BoatHeavy | 侧[4] | 55342 | 9–9 | 50.0 | Explosion in ammo room | RemoveAmmo 0.25 | 10 | 0 |
| BoatHeavy | 后[2] | 55347 | 10–10 | 50.0 | Fuel tank fire | LoseFuel 1.0 (`Fuel leak`) | 10 | 0 |
| Helico | 侧[3] | 55612 | 10–10 | 2.0 | — | LoseFuel 1.0 `Turbine failure` | 262 | 0 |
| Airplane | 侧[2] | 56830 | 10–10 | 2.0 | Critical incendiary | —（独立） | 279 | 0 |
| Airplane | 后[3] | 56834 | 10–10 | 2.0 | Critical incendiary | —（独立） | 279 | 0 |

### 3.3 取值分布

**Damages**（18/18）：

| 值 | 条数 | 位置 |
|---:|---:|---|
| 1.0 | 3 | 三陆上 CE 的 Rear（#47321 / #47358 / #48046） |
| 2.0 | 6 | 三陆上 CE 的 Sides（#47316 / #47353 / #48041）+ Helico Sides #55612 + Airplane Sides/Rear #56830 / #56834 |
| 5.0 | 3 | BoatSmall 三向（#55292 / #55298 / #55303） |
| 25.0 | 2 | BoatMedium/BoatHeavy Front（#55264 / #55336） |
| 50.0 | 4 | BoatMedium/BoatHeavy Sides+Rear（#55270 / #55275 / #55342 / #55347） |

**Roll**：`{10:10}`×15；`{9:9}`×3（三船 Sides：#55270 / #55298 / #55342）。

**Token**：见 §2.3（11/18 有、5 个文本；7 条缺省）。

**参数签名**：`(Roll, Damages, Token)` 只有 **9 个**不同组合——4×{10,2.0,无}、3×{10,1.0,无}、2×{10,25.0,Explosion in ammo room}、2×{9,50.0,Explosion in ammo room}、2×{10,50.0,Fuel tank fire}、2×{10,2.0,Critical incendiary}、1×{10,5.0,Ammo box explosion}、1×{9,5.0,Ammo box explosion}、1×{10,5.0,Engine fire}。**同值≠同一对象**：#47353 / #47316 / #48041 参数完全一样，但是三个 id、各被自己的 CE 引用一次。

### 3.4 单位 HP 与满血一击杀

按 `Modules["Damage"] → TModuleSelector.Default → TModernWarfareDamageModuleDescriptor.MaxDamages` 逐单位算（2,204 个全部有值）：

| CE | 单位数 | MaxDamages 分布（HP×数量） | 该 CE 的 AddDamages | 满血可击杀单位 |
|---|---:|---|---|---|
| ToutTerrain #34411 | 436 | 10×290、5×144、3×1、100×1 | 侧 2.0 / 后 1.0 | 0（最低 HP 3，Unit_Monkija） |
| Chenilles #34437 | 774 | 10×774 | 侧 2.0 / 后 1.0 | 0 |
| Roues #35338 | 49 | 10×7、5×42 | 侧 2.0 / 后 1.0 | 0 |
| BoatMedium #43388 | 10 | 50×2、60×2、80×3、100×2、120×1 | 前 25 / 侧 50 / 后 50 | **2：Unit_Chamsuri、Unit_Osa（均 50）** |
| BoatSmall #43401 | 12 | 40×7、50×2、60×2、100×1 | 前/侧/后 5.0 | 0 |
| BoatHeavy #43434 | 10 | 150×4、175×1、180×1、200×1、250×2、300×1 | 前 25 / 侧 50 / 后 50 | 0 |
| Helico #43694 | 262 | 4×92、6×84、8×46、10×40 | 侧 2.0 | 0 |
| Airplane #45192 | 279 | 10×276、15×3 | 侧/后 2.0 | 0 |

- **满血一击杀只在 2 条实例上成立**：#55270（BoatMedium Sides，50）与 #55275（BoatMedium Rear，50），能打死 HP=50 的 `Unit_Chamsuri` 与 `Unit_Osa`；两者同属 BoatMedium。
- 其余 **16/18 条对各自 CE 的满血单位 0 击杀**。受覆盖单位最低 HP=**3.0**（Unit_Monkija，ToutTerrain）；最高 **300.0**（Unit_Udaloy_II，BoatHeavy）。所以“Damages≥MaxDamages 会即时击毁”这句话对 T-34 的 2.0/1.0 **不成立**；只有在目标已被打残（HP≤2 侧 / ≤1 后）时才会补成最后一击。
- T-34 #19914：`Damage selector #21116 → #34656`，MaxDamages 10.0 / MaxHPForHUD 10；2.0=20%、1.0=10%。全 774 个 Chenilles 单位 HP=10.0。
- 满血阈值只算了 `Damages ≥ MaxDamages` 的静态情况；触发暴击的那一发普通伤害通常已在结算（先后未知），所以实战里“看似满血”也可能靠叠加致死。

## 4. 同 Roll 配对：16/18 是“事件包”

| 场景 | AddDamages | 同 Roll 的 RemoveAmmo / LoseFuel | 社区对应状态（readonly wiki） |
|---|---|---|---|
| 陆上 Sides（3 份 CE） | 2.0（无 Token） | RemoveAmmo LossRatio 1.0，Token `Ammo internal explosion` | Ammo Internal Hit：2 伤害 + 全部弹药 |
| 陆上 Rear（3 份 CE） | 1.0（无 Token） | LoseFuel LossRatio 1.0，Token `Fuel tank explosion` | Fuel Tank Explosion：1 伤害 + 全部燃料 |
| 船 Front（Med/Heavy） | 25.0，Token `Explosion in ammo room` | RemoveAmmo LossRatio 0.25（无 Token） | Explosion in Ammo Room：25 伤害 + 1/4 弹药（wiki 只列 25） |
| 船 Sides（三船） | 50.0，Token `Explosion in ammo room`（Roll 9:9） | RemoveAmmo LossRatio 0.25（无 Token） | wiki 同一条只写 25——**NDF 侧面是 50**（差异，见 §10） |
| 船 Rear（Med/Heavy） | 50.0，Token `Fuel tank fire` | LoseFuel LossRatio 1.0，Token `Fuel leak` | Fuel Tank Fire：50 伤害 + 全部燃料 |
| BoatSmall Front/Sides | 5.0，Token `Ammo box explosion` | RemoveAmmo LossRatio 0.25（无 Token） | wiki 没单列这个数值条目 |
| BoatSmall Rear | 5.0，Token `Engine fire` | LoseFuel LossRatio 1.0，Token `Fuel leak` | wiki 没单列这个数值条目 |
| Helico Sides | 2.0（无 Token） | LoseFuel LossRatio 1.0，Token `Turbine failure` | Turbine Failure（直升）：2 伤害 + 全部燃料 |
| Airplane Sides/Rear | 2.0，Token `Critical incendiary` | **无** | Critical Incendiary：2 伤害 |

- 1）**同一 Roll 上并列的效果是组合，不是重复数据**：社区表里“Ammo Internal Hit = 2 damage + all ammo”“Fuel Tank Explosion = 1 damage + all fuel”“Turbine Failure = 2 damage + all fuel”“Explosion in Ammo Room = 25 damage + 1/4 ammo”“Fuel Tank Fire = 50 damage + all fuel”逐项等于 `AddDamages` + 同 Roll `RemoveAmmo` 或 `LoseFuel` 两边数值拼接。这是“同 Roll 多条全部执行”的强旁证（还不是实测）。
- 2）**Token 常不在 AddDamages 上**：陆上 6 条、Helico 1 条无 Token，但它们的同伴带 Token（RemoveAmmo 的 `Ammo internal explosion`、LoseFuel 的 `Fuel tank explosion` / `Turbine failure`）。Airplane 无同伴，所以 Token 在 AddDamages 上。船是 AddDamages 带事件名 Token；`LoseFuel` 同伴的 `Fuel leak` 是另一条文本。
- 3）**独立样本只有 Airplane**：#56830 / #56834（2.0，Critical incendiary）同 Roll 无别的效果；可作为“纯 AddDamages”模板。陆地/船/直升机若要“纯追加伤害”，必须自己从 CE′ 删掉同伴。
- 4）官方 Damage 页只有措辞没有数字：`Critical hit: the unit suffers more damage than normal`；`Ammunition hit: critical hit; the unit will be destroyed shortly`。数字来自 readonly wiki（它注明参考 WGRD Critical Hits 文档）与 NDF 的互证。
- 5）wiki 的舰船表 `Explosion in Ammo Room` 只写 25；NDF 侧表 50 同 Token。BoatSmall 的 `Ammo box explosion` / `Engine fire` 5 也不在该 wiki 表内。是 wiki 归纳/旧版省略还是别的原因，未知；以 NDF 为准确认。

## 5. T-34-85M 的两条 AddDamages

**链**：`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888 → Default → TCriticalEffectModuleDescriptor #34437 CriticalEffectModule_Chenilles`（774 单位共享；同 selector 774 单位）。同单位 `Modules["MouvementHandler"] → #22640 → TMouvementHandlerLandVehicleDescriptor #36088 → CriticalEffectModule → #34437`（#36088 / #22640 各 83 单位）。`#34437` 四表 5 / 6 / 5 / 3 条。

| 位置 | id | Roll | Damages | Token | 同 Roll 同伴（值 / Token） | 粗读 |
|---|---:|---|---:|---|---|---|
| `EffectsOnSides[5]` | **47353** | 10–10 | **2.0** | — | `EffectsOnSides[4]` #47352 RemoveAmmo 1.0 / `Ammo internal explosion` | 侧 10 暴击：追加 2 点 + 清空备弹 |
| `EffectsOnRear[4]` | **47358** | 10–10 | **1.0** | — | `EffectsOnRear[3]` #47357 LoseFuel 1.0 / `Fuel tank explosion` | 后 10 暴击：追加 1 点 + 清空燃油 |

- T-34 **正面 0 条、地形 0 条**的 AddDamages：正面 10–10 是 `DisableShoot` #47347，地形是 `IncreaseFuelConsumption` + 2 条 `ReduceSpeed`。不要以为 T-34 任何方向都能追加伤害。
- 侧 10–10 的同伴是 `RemoveAmmo #47352`（LossRatio 1.0），后 10–10 的同伴是 `LoseFuel #47357`（LossRatio 1.0）。只 clone/只改了 #47353，备弹照样被清；要“只掉血”，须 clone CE 并从 `EffectsOnSides` 去掉 #47352（或把 AddDamages 移到一个独占的 Roll，同时清掉那个 Roll 上的其它条目）。
- T-34 自身 HP=10.0：侧 +2.0=20%、后 +1.0=10%。满血不会死；HP≤2 的侧暴击或 HP≤1 的后暴击才补刀。若把 Damages 改成 10.0，则满血 T-34 也会被侧暴击直接击杀（旧 D18 的玩法，但基础命中可能已先扣 1 点）。
- 两条 #47353 / #47358 各服务 **#34437 的 774 个单位**，不是只 T-34；#34437 被 774 个 Chenilles 单位共享。改前 clone CE；只改 T-34 一台还要同步 selector #20888 与 MH #36088/#22640。

## 6. 引用关系与共享

- **出边 0**：3 个属性都不是 ObjectReference。
- **入边 18 条**：递归扫描全库 126,019 个对象的所有 ObjectReference，命中 18 个 id 的边正好 18 条；每个对象恰 1 条；全部来自 `TCriticalEffectModuleDescriptor` 的四个 `Effects*` 列表，无其它类/属性入边、无未用对象。
  - `EffectsOnSides` 8：ToutTerrain #47316、Chenilles #47353、Roues #48041、BoatMedium #55270、BoatSmall #55298、BoatHeavy #55342、Helico #55612、Airplane #56830。
  - `EffectsOnRear` 7：ToutTerrain #47321、Chenilles #47358、Roues #48046、BoatMedium #55275、BoatSmall #55303、BoatHeavy #55347、Airplane #56834。
  - `EffectsOnFront` 3（仅三船）：#55264、#55292、#55336。
  - `EffectsFromTerrain` 0；Infanterie 的四表也为空。
- **对象级无共享，CE 表级共享极重**：18 个对象各 1 条入边，但所在 CE 被大量单位共用：

| CE | 单位数 | 含 AddDamages 的对象 |
|---|---:|---|
| `#34437` Chenilles | **774** | #47353（侧）、#47358（后） |
| `#34411` ToutTerrain | 436 | #47316（侧）、#47321（后） |
| `#43694` Helico | 262 | #55612（侧） |
| `#45192` Airplane | 279 | #56830（侧）、#56834（后） |
| `#35338` Roues | 49 | #48041（侧）、#48046（后） |
| `#43401` BoatSmall | 12 | #55292 / #55298 / #55303 |
| `#43388` BoatMedium | 10 | #55264 / #55270 / #55275 |
| `#43434` BoatHeavy | 10 | #55336 / #55342 / #55347 |

- 值级重复：18 条只有 **9 个** `(Roll, Damages, Token)` 签名；同值不同对象（如 #47316 / #47353 / #48041）分属各自 CE，改一个不会改另一个，但会改它所在 CE 的全部单位。
- 两条入边：2,204/2,204 个单位的 `Modules["CriticModule"].selector.Default` 与 `MouvementHandler*.CriticalEffectModule` 指向同一个 CE；selector #20888 774 单位、MH #36088/#22640 各 83 单位。只改 CriticModule 一边会让 MH 仍指旧 CE。
- 与同 Roll 同伴的关系是“列表并列 + Roll 相等”，不是 ObjectReference；本类不引用它们。

## 7. 怎么用 / 怎么改

### 7.1 选模板

| 需求 | 推荐模板 | 说明 |
|---|---|---|
| 坦克/履带 侧 +2、后 +1（T-34） | `#47353`（侧 10:10/2.0）、`#47358`（后 10:10/1.0） | 原版无 Token；同 Roll 是 RemoveAmmo/LoseFuel（保留=原版事件） |
| 纯 AddDamages、有 Token、无同伴 | `#56830`（侧）/ `#56834`（后），2.0，Token `Critical incendiary` | Airplane 模板；照搬到地面会显示 incendiary 文案 |
| 更大的追加伤害 | `#55270`（船侧 50）、`#55275`（后 50）、`#55264` / `#55336`（前 25） | 注意船模板都带 RemoveAmmo/LoseFuel 同 Roll |
| 小船三向 5 点 | `#55292` / `#55298` / `#55303` | BoatSmall；含 Ammo box explosion / Engine fire |
| 直升机侧 2 点 | `#55612`（Helico 侧，10:10，2.0） | 同 Roll LoseFuel 1.0 `Turbine failure` |
| 全地形/轮式 | ToutTerrain #47316/#47321、Roues #48041/#48046 | 与履带同值不同 id |
| 地形触发 AddDamages / 坦克正面 AddDamages | — | 原版 0 条，没有模板；要自建并接受未验证 |

### 7.2 NDF 级：只改 T-34 一台（推荐流程）

1. **clone CE** `#34437` → CE′（保留 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName`、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0` 与 4 个 Effects 列表结构）。不要原地改 #34437（774 单位）。
2. **clone 要改的 AddDamages**（#47353 或 #47358）→ AD′，只改 `Roll` / `Damages` / `Token`；在 CE′ 对应 `EffectsOnSides` / `EffectsOnRear` 列表里把旧引用换成 AD′。如果目标 Roll 上还有同伴（原版 10:10 有 RemoveAmmo/LoseFuel），决定保留还是删掉。
3. **clone selector** `#20888` → S′，`S′.Default = CE′`，把 `Unit_T34_85M.Modules["CriticModule"]` 的 selector 换成 S′。
4. **另一条入边也接到 CE′**：clone `TMouvementHandlerLandVehicleDescriptor #36088` → MH′，`MH′.CriticalEffectModule = CE′`；clone 其 selector `#22640` 并把 unit 的 `MouvementHandler` 换到新 selector。原版 2,204/2,204 单位两条入边一致，只改一边会留下旧表。
5. `python core/unit_editor.py check` 校验。

### 7.3 在 `project.json` / `/unit` 页改（当前仓库）

- `data/editor/project.json`（meta.schema=`wargame-rd-131544`）现在是 T-34 整图：**1 单位 / 206 模块**。其中 `tcriticaleffect_adddamages_47353` 与 `tcriticaleffect_adddamages_47358` 各一条，属性与 NDF 一致（`Roll` 存为 `{"$map":[[10,10]]}`）；`tcriticaleffectmoduledescriptor_34437` 的 `EffectsOnSides/Rear` 用 `$ref` 引用它们；unit 的两个 controller 默认指向 CE #34437 与 #36088。
- 命令行示例：

```powershell
python core\unit_editor.py clone-module tcriticaleffect_adddamages_47353 --id g_ad
python core\unit_editor.py set g_ad Damages 5.0
python core\unit_editor.py set g_ad Roll 'json:{"$map":[[1,10]]}'

python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# /unit 模块页用「接引用 / 移除引用」把 g_ce.EffectsOnSides 旧项换成 g_ad；
# 或 set g_ce EffectsOnSides 'json:[...保留其它 $ref，把最后一项换为 {"$ref":"g_ad"} ...]'

python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule '@g_ce'
# 再把 Unit_T34_85M 的 CriticalEffectController 默认指向 g_ce、MouvementHandlerController 指向 g_mh
python core\unit_editor.py check
```

- `/unit` 页：`Unit_T34_85M` → `CriticalEffectController` → `TCriticalEffectModuleDescriptor #34437` → 点 `EffectsOnSides[5]` 的 `#47353` 进入 AddDamages 对象页 → 「克隆此模块」→ 改属性 → 回 CE 页把引用换成克隆体。右侧 KB 会显示本档案。
- 当前 project 是编辑草稿，**还没写回 NDF**；改完 check 0 errors / 2 warnings（GhostManager / Cadavre 缺 Default 是原版既有，不是改坏）。列表形状是 `[{"$ref":"..."}, ...]`；别直接手改错索引。

### 7.4 常见需求速查

| 想要 | 改什么 | 提示 |
|---|---|---|
| T-34 侧 2→10（旧 D18） | clone CE + #47353，`Damages=10.0`、`Roll={1:10}` | 满血 10 HP 会死；清掉同 Roll 的 RemoveAmmo 才能只掉血（并清理其它 Roll） |
| 每次暴击都追加伤害 | AD′.Roll → `{1:10}`，并处理同向其它条目 | 原版 Roll 在 9/10，非每次 |
| 更频繁但仍只是概率 | 扩大 Roll 区间（如 `{8:10}`）且保持 Bounds 内 | 这个 Roll 若有其它条目会同中 |
| 只掉血、不额外清弹药/燃油 | 从 CE′ 删掉同 Roll 的 RemoveAmmo / LoseFuel | T-34 侧 10–10 与后 10–10 都有同伴 |
| 换提示文字 | 给 AD 设 `Token`（hash）；或改同伴 Token | 只影响文案；T-34 的原文本推断在同伴上（待 AD-T8） |
| 写百分比/持续伤害 | 不能直接写；按目标 MaxDamages 换算，或换其它类 | 本类无 TimeOut、无百分比字段 |
| 正面/地形也追加伤害 | 往 EffectsOnFront / EffectsFromTerrain 加新条目 | 原版无样本，是否被对应事件触发未验证 |
| 真正的必杀 | 用 `TCriticalEffect_DieDieDie`（仅 #55615）或把 Damages 设 ≥目标 HP | 100 点可杀 10 HP 坦克，但杀不了 300 HP 舰 |

## 8. 坑（必须记住）

1. **没有 `TimeOut`，也不是 `Damage` 单数**：只有 `Roll` / `Damages` / `Token`。写未声明字段会被 check 告警，也不会生效。
2. **“可自毁/直接打爆”要加条件**：HP ≤ Damages 才死。原版仅 BoatMedium #55270（侧 50）/ #55275（后 50）能满血杀 50 HP 的 Unit_Chamsuri / Unit_Osa；其余 16 条满血击杀数 0。T-34 +2/+1 是 10 HP 的 20%/10%；HP≤2 / ≤1 才是最后一击。受覆盖单位最低 HP=3。
3. **真正无条件击毁的是 `TCriticalEffect_DieDieDie`**（#55615，Helico Rear 10:10，Token `Tail rotor destroy`），不是 AddDamages。两者别混。
4. **16/18 是事件包**：同 CE/方向/同 Roll 有 RemoveAmmo 或 LoseFuel。只 clone AddDamages 不会去掉同伴；只测 AddDamages 要从 CE′ 删同伴。社区“2 damage + all ammo / 1 damage + all fuel”正是两边都生效。
5. **别只把 Roll 改 `{1:10}`**：同向其它档（T-34 侧 4–6、7–8、9–9；后 3–5、6–7、8–9）还在，会一起触发。原版 18 条都在 9–10 的最高档。
6. **对象级无共享、CE 表级重共享**：#47353/#47358 各服务 774 个 Chenilles 单位；#34437=774、#34411=436、#43694=262、#45192=279、#35338=49、Boat=10/12/10。改原对象/原 CE 会波及整类车型。
7. **两条入边必须一起接**：CriticModule selector.Default 与 MouvementHandler*.CriticalEffectModule 原版 2,204/2,204 一致；selector #20888（774）与 MH #36088/#22640（各 83）也共享，要 clone。只改一边会留旧 CE。
8. **Token 不是语义**：7/18 缺省（T-34 两条就无），同 Roll 的同伴带 Token（推断文本来自它，待 AD-T8）；同一 `Explosion in ammo room` 配 25 和 50。不要按文本猜数值，也不要说“无 Token 就没效果”。
9. **Damages 不是百分比 / 压制 / AP**：绝对 HP 点数；50 只等于 300 HP 靶的 1/6。不要直接写 50 当 50%。
10. **方向限制**：Terrain 0 条；Front 仅 3 条（三船）；T-34 正面/地形 0 条。往没有样本的列表加，是否被地形/正面事件调用未知。
11. **只有 Airplane 是独立 AddDamages**（#56830/#56834），也是唯一的固定翼 `Critical incendiary`；别以为 18 条是 18 个独立事件（只有 9 个 `(Roll,Damages,Token)` 参数签名，15 条落在 6 个重复组合里）。
12. **船侧 `{9:9}` 不是笔误**：10:10 已被同侧 `ReduceSpeed`（Captain killed on bridge）占用，AddDamages+RemoveAmmo 这对在 9:9。改船模板时要同时看 9:9 与 10:10 两条。
13. **project 只是草稿**：`Roll` 的 project 形状是 `{"$map":[[10,10]]}`；改列表用 /unit 的接引用/移除引用；改完 check。`data/editor/project.json` 未写回 NDF。
14. **旧 D18 要补全**：仅改 `#47353.Damages 2→10`、`Roll→{1:10}` 会让 T-34 侧暴击直接击杀，但就地把同 Roll 的 RemoveAmmo 也触发（清空备弹）；还要清掉同侧其它条目，才是一个干净的“每次暴击-10”试验。
15. **不要用 Damages 做治疗**：负数在 schema 无约束，但原版 1.0–50.0 没有负值样本；0/负值/超大值的运行时行为未测（AD-T10）。

## 9. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **AD-T1** | 追加伤害是否立即、固定（旧 D18 基础） | 复制 T-34；unit-local CE′（clone #34437 + selector #20888 + MH #36088/#22640 两入边）；clone #47353，`Damages=5.0`、`Roll={1:10}`，CE′.EffectsOnSides 只留它；低伤武器侧击触发暴击 | HP 立刻 -5（原版对照 -2），无持续/恢复计时；10 HP 剩 5 |
| **AD-T2** | 致死阈值与过杀（旧 D18 核心） | 同上 CE′ 只留 clone #47353，Roll {1:10}；Damages 分别 0.5 / 9.5 / 10.0 / 15.0 / 0.0；低伤武器单次暴击 | HP≤Damages 即死；10/15 满血击杀 T-34；9.5 剩 0.5；0.5/0 不致死 |
| **AD-T3** | 是绝对 HP 还是百分比 | clone Damage #34656→D′，MaxDamages=20；同一 CE′（Damages 5.0）分别打 10 HP / 20 HP T-34 | 两者都 -5（50% / 25%）；若 20 HP 只 -2.5 则是百分比 |
| **AD-T4** | Roll 是否 1–10 闭区间均匀抽样 | clone MG #81197 的 HitRollRule #94136，MinimalCritProbability=1.0；CE′ 侧表只留 clone #47353，Roll 分别 {1:10}/{4:6}/{9:9}/{10:10}；每臂 ≥200 有效命中 | 触发率约 100/30/10/10%；{9:9}≈{10:10}；不成立则 Roll 语义回退 |
| **AD-T5** | 同 Roll 的同伴是否一起执行 | T-34 unit-local CE′ 侧表只留 clone #47352 RemoveAmmo 1.0 + clone #47353 2.0（都 {1:10}）；第二臂删 RemoveAmmo | 第一臂 HP-2 且备弹清空；第二臂只 HP-2、备弹不变 |
| **AD-T6** | 是否绕过护甲/不要求普通伤害 | T-34 CE′ 侧只留 clone #47353 {1:10}/2.0；用打不穿侧甲的 MG #81197 打，MinimalCritProbability 调到 1.0 | 不穿甲也触发并 -2 → 直接扣 HP、不走护甲；否则记录门槛 |
| **AD-T7** | 是否套用正常掉血档/是否加士气压制 | clone Damage #34656→MaxDamages 40；CE′ 侧只留 clone #47353，Damages=20；低伤武器侧暴击 | HP 40→20 后 50% 档速度/转向倍率生效；压制/士气无额外增加；记录 XP 等 |
| **AD-T8** | Token 是否纯 UI | CE′ 侧 clone #47352 + #47353；AD′.Token 改 `hash:59119659438404`（Fuel tank fire）；另一臂无 Token；再一臂只留无 Token 的 AD′ | 只改文案；无 Token 仍扣血；独立无 Token 可能没有文字；若删 Token 不触发则非纯 UI |
| **AD-T9** | 同 Roll 两条 AddDamages 是否都加 | CE′ 侧只留 A=clone #47353（1.0）与 B=clone #47353（2.0），均 {1:10}；另臂 A {1:10} / B {5:5} | 同 Roll 若全执行→一次 -3.0；若择一→-1 或 -2。为 CE 重叠语义提供直接证据 |
| **AD-T10** | 边界值 0 / 负 / 超大 | CE′ 侧只留 clone #47353，Roll {1:10}；Damages 分别 0.0 / -1.0 / 1000.0（勿用 NaN） | 0 无伤或无效；负值行为未知；1000 秒杀 <1000HP 目标；原版只有 1–50 |

> 完整 what/result 文字见 JSON 的 `tests`。所有实验只读/在项目副本上做，未运行；不启动游戏、不改 NDF。

## 10. 未决问题（open_questions 摘要）

- **结算方式**：Damages 是无视护甲/角度/类型直接扣 MaxDamages，还是走普通物理伤害矩阵？和触发命中那一发的普通伤害谁先谁后？超过剩余 HP 是否截断？需 AD-T6 / AD-T1。
- **HP 派生联动**：追加伤害是否触发 `PaliersPhysicalDamages` 的掉血档（速度/转向倍率）、士气/压制/眩晕、击杀经验、残骸爆炸？需 AD-T7。
- **Roll 的精确算法**：是否均匀 d10？空洞=无效果？同 Roll 多条全部触发还是择一/按顺序？列表顺序有影响吗？（16/18 的配对与社区复合数值是强旁证，但未实测；见 AD-T4/T5/T9 与 CE 实验。）
- **船侧 9:9 的设计意图**：10:10 已被 ReduceSpeed（Captain killed on bridge）占用；是否只是避重叠，另有引擎语义？
- **数值域**：所有原版在 1.0–50.0；0、负、超大、NaN、缺省时怎么处理？是否随难度/老兵/护甲/掩体/距离/类型缩放？是否随 MaxDamages 变化而缩放？
- **可自毁的边界**：只有 BoatMedium 50 点侧/后满血杀 50 HP 船；HP≤Damages 就一定死吗？有防秒杀/保护？T-34 的 2/1 只是补刀。
- **Token**：无 Token 的独立 AddDamages 是否完全无提示或显示通用提示？两个 Token 同时出现在 HUD 时显示哪一个？需 AD-T8。
- **未使用的方向**：把 AddDamages 加到 EffectsFromTerrain 或坦克的 EffectsOnFront 会生效吗（原版 0 条）？地形事件能否触发它？
- **多弹丸/重复触发**：一发多弹丸是否每弹丸都可触发？同一暴击事件里多条 AddDamages/多次触发是叠加、刷新还是只一条？（原版无重复同 Roll 的 AddDamages 样本，AD-T9 自建。）
- **社区差异**：wiki 的 Explosion in Ammo Room 只写 25，NDF 船侧 50 同 Token；BoatSmall 的 5 点 Ammo box explosion / Engine fire 未在 wiki 列出。
- **触发概率背景**：`MinimalCritProbability` 2,091/2,092 弹药=0.01、1 个=0.05；实际暴击还受命中与其它规则影响（不属于本类）。本次未把这条链完整实验化。
- **调试名**：18 个对象都无 `ClassNameForDebug`；新 clone 是否需要补调试名/DescriptorId，导出时未定。

## 11. 证据 & 来源

### 11.1 数据证据（本轮回库重算）

- `data/ndf/everything.ndfbin`（schema wargame-rd-131544；375 类 / 126,019 对象 / 1,996 条属性声明 / 2,204 个 `TUniteAuSolDescriptor`）：`TCriticalEffect_AddDamages` 类 id **134**，**18** 个对象；声明属性按序 **Roll（prop 752，Map）、Damages（prop 753，Float32）、Token（prop 888，LocalisationHash）**。填充 Roll 18/18、Damages 18/18、Token 11/18；无其它已写属性、无 `TimeOut`、无 `Damage`。与 `data/reports/schema_reference.json` 的 `objects=18` / `props=3` 一致。
- 18 个 id（升序）：47316, 47321, 47353, 47358, 48041, 48046, 55264, 55270, 55275, 55292, 55298, 55303, 55336, 55342, 55347, 55612, 56830, 56834。18 个都无 ClassNameForDebug；全部在用，无孤儿。
- Damages：1.0×3（#47321/#47358/#48046）、2.0×6（#47316/#47353/#48041/#55612/#56830/#56834）、5.0×3（#55292/#55298/#55303）、25.0×2（#55264/#55336）、50.0×4（#55270/#55275/#55342/#55347）；1.0–50.0。
- Roll：{10:10}×15；{9:9}×3（#55270/#55298/#55342，三船 Sides）。全 133 个 TCriticalEffect_*：{10:10} 37（本类 15）、{9:9} 9（本类 3）；CE Bounds 全 {1:10}。
- Token（en 字典 11,992 keys 全解）：11/18，5 个文本（§2.3）。7 条缺省均与有 Token 的同 Roll 同伴配对。
- 引用：递归扫描 126,019 对象全部 ObjectReference，18 条入边 / 18 个对象各 1 条，全来自 `TCriticalEffectModuleDescriptor`；方向 Sides 8 / Rear 7 / Front 3 / Terrain 0；CE 分布 ToutTerrain 2、Chenilles 2、Roues 2、BoatMedium 3、BoatSmall 3、BoatHeavy 3、Helico 1、Airplane 2、Infanterie 0。
- 单位覆盖：`Modules['CriticModule'] → Default` 2,204/2,204 解析，0 missing；与 `MouvementHandler.CriticalEffectModule` 逐单位 0 mismatch。CE 单位数 436 / 774 / 49 / 10 / 12 / 10 / 262 / 279（+ Infanterie 372），带 AddDamages 的 CE 覆盖 **1,832 / 2,204**（83.1%）；方向覆盖 Sides 1,832 / Rear 1,570 / Front 32 / Terrain 0。
- 同 Roll 配对：16/18 恰 1 条 RemoveAmmo 或 LoseFuel；Airplane #56830/#56834 独立。配对样例见 §4。
- 满血击杀：逐单位 `Damage selector → MaxDamages`；T-34 #19914 `#21116→#34656` MaxDamages 10.0 / MaxHPForHUD 10；全 774 Chenilles HP=10.0。仅 #55270/#55275 的 50.0 对 BoatMedium 的 Unit_Chamsuri / Unit_Osa（50）满血击杀；其余 16 条 0。受覆盖单位最低 HP=3.0（Unit_Monkija，ToutTerrain）；最高 300.0（Unit_Udaloy_II，BoatHeavy）。
- 参数签名 9 个（§3.3）。
- 触发背景：2,091/2,092 个 TAmmunition 的 HitRollRule.MinimalCritProbability=0.01，另 1 个=0.05；T-34 的 AP #87905 / HE #87906 规则 #94387、MG #81197 规则 #94136 均 0.01。CE Bounds 9/9 {1:10}。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt:8453` 基类 `.?AVTCriticalEffect@IA@Eugen@@`、`:8462` `.?AVTCriticalEffect_AddDamages@IA@Eugen@@`。
- `data/editor/project.json`：恰有 `tcriticaleffect_adddamages_47353` / `_47358`，CE `tcriticaleffectmoduledescriptor_34437` 列表 `$ref`、unit 两 controller 链；project `Roll` 以 `{"$map":[[10,10]]}` 存。project 为 1 单位 / 206 模块。
- 旧 `02-defense.md` 的 18 / 3 props / Sides 8 Rear 7 Front 3 / T-34 两条 / Damages 分布 / Token 11/18 复核通过；但“可把载具直接打爆”仅对 2 条 50 点船例成立，旧文也没点名 Airplane 的 2 条（虽已计入 18）。`data/schema/unit_schema/all_units_property_stats.json` 的 AddDamages=2,194 是 4,846 个各式 entity 的图覆盖口径；按 2,204 个 AuSol 单位是 1,832。

### 11.2 社区与文档来源

- 官方 **Damage system**：<https://www.wargame-rd.com/en/rd-gameplay-damage.html> — `Critical hit: the unit suffers more damage than normal`、`Ammunition hit: critical hit; the unit will be destroyed shortly`（无数字）。
- **읽기전용위키（나무위키 미러）「워게임 시리즈」§4.6 상태이상**：<https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88> — 数字：Ammo Internal Hit 2、Fuel Tank Explosion 1、Turbine Failure 2、Critical Incendiary 2、Explosion in Ammo Room 25、Fuel Tank Fire 50（注明参考 WGRD Critical Hits）。
- **Wargame: Red Dragon Values Manual**（ResidentMario/wargame）：<https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf> — 搜索摘要：每次命中基础 1% 暴击、步兵除外、未造成伤害的武器也能造成暴击（本次未逐页取全文）。
- **Wargame Fandom「Damage」**：<https://wargame.fandom.com/wiki/Damage> — 本次 fetch 超时，仅用搜索摘要（Ammunition Hit 清空弹药、Turbine Failure 无计时）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md` L18–26（MaxDamages = Health = physical damage capacity；MaxHPForHUD 仅是显示）；`weapons.md` L14（MinimalCritProbability 是独立的最低概率）；`movement-sensors.md` L39–43（Critical fuel effects 用 LossRatio/TimeOut）。该快照没有 AddDamages 专节。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`（CriticModule → TCriticalEffectModuleDescriptor；2,204）。
- 同族深层档案：`docs/modules/deep/TCriticalEffectModuleDescriptor.md` / `.json`（9 份 CE、T-34 四表、Roll/Bounds、两入边）；`TCriticalEffect_ReduceSpeed.md` / `.json`（同 CE 共享、Token 解码口径）；`TModernWarfareDamageModuleDescriptor.md` §2/§4.1 / `.json`（MaxDamages=真实 HP、MaxHPForHUD=显示、AddDamages 扣 MaxDamages）；`docs/modules/00-overview.md`。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.2/§3.5（L210、L345–351）；`docs/NDF_DATA_GRAMMAR.md` §4.2（Modules → selector → CE）；`docs/UNIT_SCHEMA.md` L376（`TCriticalEffect_AddDamages | 18 | 3 | Damages, Roll, Token`）；`docs/UNIT_EDITOR.md` §2（clone-module/set/check）；`docs/TABLE_EDITOR.md` /unit 对象页。
- `docs/modules/02-defense.md` §TCriticalEffect_AddDamages（L144–150）、§TCriticalEffectModuleDescriptor（L104–110）、§口径与不确定项（L269–270）——旧浅层参考，本轮复核并修正“可把载具直接打爆”。
- 搜索关键词：TCriticalEffect_AddDamages、AddDamages wargame NDF、WGRD critical hit damage、Ammo Internal Hit、Fuel Tank Explosion、Critical Incendiary、MinimalCritProbability、Ammo box explosion Wargame、Engine fire Wargame。未找到英文/源码级 AddDamages 字段说明；数字主要来自 readonly wiki 与 NDF 互证。
- 完整 `sources` / `evidence` / `tests` / `open_questions` 列表见 JSON（19 个顶层键，含 `distribution` 与 18 条 `instances` 的机器可读明细）。
