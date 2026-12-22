# TCriticalEffect_LoseFuel · 致命伤·漏油（深度档案）

> 状态 **needs_test**（17 实例 / 4 个声明属性 / 全部取值 / 引用 / 共享 / T-34 / 1,730 个燃油单位覆盖 = 回库确定；`LossRatio`=损失比例、带 `TimeOut` 为限时泄漏、`10:10` 组合有 Toolkit + 社区 + AddDamages 数值互证；**零 TimeOut 分支（瞬间清空 vs Toolkit 字面“满油”）、泄漏基数 / 叠加 / 边界 = 强推测，未实测**）
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。
> 机器可读版：[TCriticalEffect_LoseFuel.json](../../../data/modules/deep/TCriticalEffect_LoseFuel.json) · 作者 deep-losefuel · 2026-12-21

## 1. 一句话 & 在链上的位置

**“燃油损失”叶子效果。** 它挂在车型级 `TCriticalEffectModuleDescriptor` 的 `EffectsOnFront / EffectsOnSides / EffectsOnRear` 列表里；某次受击暴击按 `Roll` 抽中它后：
- **带 `TimeOut`** → 在这段时间内按 `FuelCapacity × LossRatio / TimeOut` 的速率漏油（WGRD Mod Toolkit）；
- **无 `TimeOut`**（原版 7/7 都是 `LossRatio=1.0`）→ 社区/字段语义是**瞬间损失全部燃油**（1.0 → 0）；Toolkit 的 zero-timeout 原句却写“余油 = capacity×LossRatio”，与本数据的 token/社区/伴生 AddDamages 全部矛盾，见 §2.2。

```text
Unit_T34_85M #19914
 ├─ Modules["CriticModule"] → TModuleSelector #20888
 │     ControllerName = "CriticalEffectController"
 │     Selection      = [ TModuleSelectorFilter #34410 ]
 │     Default        → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles
 │       ├─ EffectsOnSides[2] #47350 TCriticalEffect_LoseFuel  {7:8}   0.25 / 60 s   "Fuel leak"
 │       ├─ EffectsOnRear[1]  #47355 TCriticalEffect_LoseFuel  {6:7}   0.5  / 60 s   "Major fuel leak"
 │       └─ EffectsOnRear[3]  #47357 TCriticalEffect_LoseFuel  {10:10} 1.0  / [缺省] "Fuel tank explosion"
 └─ Modules["MouvementHandler"] → #22640 → TMouvementHandlerLandVehicleDescriptor #36088
        └─ CriticalEffectModule → #34437（同一个对象）
Unit_T34_85M → Modules["Fuel"] → #28607 → TFuelModuleDescriptor #41574
        FuelCapacity 550.0 · FuelMoveDuration 400.0
```

- 17 个对象，**17/17 被引用**（各 1 条入边，无孤儿、无跨 CE 共享）；分布在 **8 份 CE**，`Infanterie #34537` 没有（4 个 Effects 属性缺省）。
- 方向：**Front 1、Sides 6、Rear 10、Terrain 0**。**没有任何 `EffectsFromTerrain` 的 LoseFuel**；地形只有 `IncreaseFuelConsumption` 与 `ReduceSpeed`。
- **17 条中 7 条 `{10:10}`** 都与同表同方向的一条 `TCriticalEffect_AddDamages` 同 Roll 重叠（陆 1.0、直升机 2.0、船 50.0）——这是社区“Fuel Tank Explosion：1 伤害 + 全油 / Turbine Failure：2 伤害 + 全油 / Fuel Tank Fire：50 伤害 + 全油”的落地方式（§6）。
- **概率不在本类**：战斗暴击在 `TModernWarfareHitRollRule.MinimalCritProbability`（T-34 0.01），地形在 `TGameplayTerrain.CriticalEffectProbability`（5/31 地形有值，0.01–0.02）。本类只负责“抽中后发生什么”。
- **本类只声明 4 个属性**：`Roll`、`Token`、`TimeOut`、`LossRatio`（prop id 745–748，按声明顺序）。没有触发概率、叠层、阈值、目标选择字段；4 个属性都不是 `ObjectReference`，**出边 0**。
- **覆盖修正**：8 份带 LF 的 CE 去重 1,832/2,204 单位，但其中只有 **1,730 个有 `TFuelModuleDescriptor`**（正好等于全库燃油单位总数）。102 个无 Fuel（32 艘船全部 + 70 个陆/直升机保障单位）收到 LF 也无油可漏（强推测）。所以“17/17 在用（可达）”要精确成“**14 条 LF 命中带 Fuel 的单位；3 条船 LF 很可能只是死条目**”。

## 2. 四个声明属性（4/4，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---:|---|---|
| **`LossRatio`** | `Float32` | 17/17 | 损失比例（0.25=失 1/4；0.5=失 1/2；1.0=全失） | 0.25×4、0.5×6、1.0×7；写 0–1 小数；见 §2.1 |
| **`TimeOut`** | `Float32` | 10/17 | 泄漏持续时间（秒）；缺省（零超时）走瞬间分支 | 60×7、10×3，缺省×7（全部 1.0）；见 §2.2 |
| **`Roll`** | `Map<Int32,Int32>` 单对 `{lo:hi}` | 17/17 | 在 CE 该方向表被抽中的区间（强推测） | 7–8×3、6–7×4、10–10×7、7–9、2–6、5–7；见 §2.3 |
| **`Token`** | `LocalisationHash` | 17/17 | 暴击提示的 UI 文本 | 6 哈希 / 5 文本；只作文案；见 §2.4 |

### 2.1 `LossRatio` 是“损失比例”，不是剩余比例，也不是百分数

- 17/17 取值：**0.25×4、0.5×6、1.0×7**。没有 0、负数、>1、0.75 或其它值。
- 语义证据：
  1. 字段名本身是 **Loss**Ratio，`data/reports/schema_reference.json` 的 curated 注释也是“损失比例”。
  2. 带 `TimeOut` 的 4 条 0.25/60 s：社区写 **“60 秒内损失 1/4 的燃油”**；3 条 0.5/60 s：社区写 **“60 秒内损失一半”**；3 条飞机 0.5/10 s：社区写 **“10 秒内损失一半”**。
  3. 同名字段在 `TCriticalEffect_RemoveAmmo`（10 对象、无 `TimeOut`）也是 `LossRatio`：三船 0.25 配 AddDamages 25/50 “Explosion in ammo room”，社区写“失 1/4 弹药”；直升机 `#55607` 0.5 的 Token 是 `Ammo box hit`，社区写“失一半弹药”；陆上 1.0 配 AddDamages 2.0，社区写“失全部弹药”。0.25/0.5/1.0 与“1/4 / 一半 / 全部”逐级吻合——**LossRatio 是损失掉的比例，不是剩下的比例**。
  4. 7 条无 `TimeOut` 的 1.0 若按“余油=cap×LossRatio”会变成“满油”（0.25 则只剩 1/4），与它们的 Token（`Fuel tank explosion`、`Turbine failure`、船 `Fuel leak` 组合）和社区“all fuel lost”完全相反。
- **唯一反证**是 Toolkit 的 zero-timeout 原句（见 §2.2）——本档案判定为文档歧义/笔误，但必须用 LF-T1 实测才可钉死。
- 改法：写 **0–1 小数**（`0.25`、`0.5`、`1.0`），**不要写 25/50**。写 25 会让“每秒泄漏 = 25×容量/时长”，几乎瞬空（并且若引擎不 clamp，数值会溢出）。

### 2.2 `TimeOut` 与零 TimeOut 的核心冲突

- 10/17 有 `TimeOut`：**60 s×7**（3 个陆上 CE 的侧 .25、后 .5，以及直升机 #55610 .25）、**10 s×3**（飞机三条 .5/10）；**7/17 缺省**，而且这 7 条 **全部 `LossRatio=1.0`**（3 个陆上 CE 后 1.0、3 船后 1.0、直升机 #55611 1.0）。
- 反过来说：所有 `LossRatio<1` 的 10 条都有 `TimeOut`；所有无 `TimeOut` 的 7 条都是 1.0。**原版没有 0.25/0.5 无 TimeOut，也没有 1.0 + TimeOut 的样本。**

WGRD Mod Toolkit（`movement-sensors.md` L41–44）的说明（以下为按语义重述，不是逐字引用）：这类临界燃油效果由 `LossRatio` 与 `TimeOut` 两个参数决定——`TimeOut` 为零时，剩余燃油会直接降到 `capacity * LossRatio`；带计时效果时，会额外产生速率为 `capacity * LossRatio / TimeOut` 的泄漏。

两种读法：

| 读法 | 有 `TimeOut` | 无 `TimeOut` | 与数据相容性 |
|---|---|---|---|
| **A. LossRatio=损失比例（本档案采用）** | 每秒 `cap×LR/TO`，到期停漏；总损失=cap×LR | 立刻扣 `cap×LR`（1.0 → 0；余油=0） | 与 0.25/60 失 1/4、0.5/60 失 1/2、0.5/10 失 1/2、7 条 1.0 的 Token/社区/伴生 AddDamages 全部吻合 |
| **B. 余油=cap×LossRatio（Toolkit 字面）** | 同 A 的 rate 句（但若 LR 是余量，定时句本身语义自相矛盾） | 1.0 → 余油=满油；0.25 → 只剩 1/4 | 与 7/7 Token（爆炸/全失）、社区 all fuel lost、同 Roll AddDamages 数值全矛盾 |
| **C. 余油=cap×(1−LR)** | 同 A | 1.0 → 0 | 与 A 在满油时等价；半箱时与 A 不同（见下） |

- **A 与 C 的差别**只在“起始油量不满”时的零超时结果：A 是扣 `cap×LR`（可能扣到 0 后 clamp），C 是设成 `cap×(1−LR)`。原版无低价油对照，需 LF-T3。
- 有 `TimeOut` 的 rate 公式本身（A 的定时半句）与社区数值完全一致，是最可信的部分。**“到期停漏”是 Toolkit 公式暗示，未实测**；社区用“60 秒内/10 秒内”也支持到期停止。
- **T-34 数值**（详见 §4）：基础耗油 550/400=1.375 L/s；#47350 2.2917 L/s×60 s=137.5 L（25% ✓）；#47355 4.5833 L/s×60 s=275 L（50% ✓）；#47357 无 TimeOut 按 A 瞬间 −550 L（按 B 则满油——待 LF-T1）。

### 2.3 `Roll`

- 17/17 是**单对 `Map<Int32,Int32>`**（`{lo:hi}`，闭区间）；全部 `1 ≤ lo ≤ hi ≤ 10`；9 个 CE 的 `Bounds` 全部 `{1:10}`。
- 分布：**7–8×3、6–7×4、10–10×7、7–9×1、2–6×1、5–7×1**。
- **语义（强推测，与 CE 档案一致）**：每次暴击在 Bounds {1:10} 内掷 1 个整数，落在 `lo..hi` 就选中该条；不是概率小数、不是权重、不是百分比。本类自己的实验 LF-T7 负责用 LF 行复核。
- **同区间重叠**：7 条 `{10:10}` 全部与同表同方向的 `TCriticalEffect_AddDamages {10:10}` 重叠（不是 LF 彼此重叠）。其余 10 条 LF 在同 CE/同方向没有别的效果同区间。重叠是否“全部生效”未实测，但社区把 10:10 的组合写成一个事件（§6）。
- 有空洞是常态，原版不要求铺满 1–10（完整对照见 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) §4/§5）。

### 2.4 `Token`

17/17 都填；用游戏 `us` 字典 11,992 条全部解码成功。

| Token（en） | 哈希 | 条数 | 实际效果（不是 Token 决定的） |
|---|---:|---:|---|
| `Fuel leak` | 923744678727 | 3 | 3 个陆上 CE 侧 .25/60 s |
| `Fuel leak` | 59119659438216 | 4 | 3 条船后 1.0/无 TimeOut + 直升机侧 #55610 .25/60 s |
| `Major fuel leak` | 59119659438209 | 3 | 3 个陆上 CE 后 .5/60 s |
| `Fuel tank explosion` | 59119659438211 | 3 | 3 个陆上 CE 后 1.0/无 TimeOut |
| `Kerosene leak` | 59119659438337 | 3 | 飞机前/侧/后 .5/10 s |
| `Turbine failure` | 59119659438217 | 1 | 直升机侧 #55611 1.0/无 TimeOut |

- **同文本可以是不同机制**：`Fuel leak` 7 条中，陆上 3 条 + 直升机 1 条是 .25/60 s；船 3 条是 1.0/无 TimeOut（全失）。同文本 `Fuel leak` 还有**两个哈希**。
- 别用 Token 当效果类型；`Fuel tank explosion` 与 `Turbine failure` 不是“爆炸/故障伤害”（伤害在同 Roll 的 AddDamages 上），LoseFuel 这里只负责燃油。
- 17/17 全填，没有“缺 Token”的原版样本；删除是否只是没提示还是加载/触发失败未测（LF-T9）。

## 3. 17 个实例的分布（全量回库）

### 3.1 CE × 方向矩阵

| CE | Front | Sides | Rear | Terrain | 合计 | 使用该 CE 的单位 | 其中有 Fuel |
|---|---:|---:|---:|---:|---:|---:|---:|
| `#34411` ToutTerrain | 0 | 1 | 2 | 0 | **3** | 436 | 416 |
| `#34437` Chenilles（T-34） | 0 | 1 | 2 | 0 | **3** | 774 | 770 |
| `#34537` Infanterie | 0 | 0 | 0 | 0 | **0** | 372 | 0 |
| `#35338` Roues | 0 | 1 | 2 | 0 | **3** | 49 | 29 |
| `#43388` BoatMedium | 0 | 0 | 1 | 0 | **1** | 10 | 0 |
| `#43401` BoatSmall | 0 | 0 | 1 | 0 | **1** | 12 | 0 |
| `#43434` BoatHeavy | 0 | 0 | 1 | 0 | **1** | 10 | 0 |
| `#43694` Helico | 0 | 2 | 0 | 0 | **2** | 262 | 236 |
| `#45192` Airplane | 1 | 1 | 1 | 0 | **3** | 279 | 279 |
| **合计** | **1** | **6** | **10** | **0** | **17** | **2,204** | **1,730** |

- 17 条全部有入边、全部可达（无未用/孤儿）；**没有任何一个 LoseFuel 被两个 CE 或同一个 CE 的两个列表共享**（17 条边 → 17 个不同对象，各 1 次）。
- 带 LF 的 CE 去重覆盖 **1,832 / 2,204** 单位（83.1%：436+774+49+10+12+10+262+279）；**正好 1,730 个有 Fuel 模块 = 全库全部燃油单位**，即每个燃油单位所在的 CE 都含至少 1 条 LF。
- 无 Fuel 的 102 个：32 艘船全部 + 70 个陆/直升机保障单位（ToutTerrain 20、Chenilles 4、Roues 20、Helico 26；多为 MT2/3 卡车、MT7/8 两栖/驳船、MT6 运输直升机）。**3 条船 LF 覆盖的 32 艘船全部无 Fuel**；因此有油可漏的是 14 条（陆上 9 + 直升机 2 + 飞机 3）/1,730 单位。
- 17 条按各自 CE 的单位数逐条相加是 **5,170 单位次**（3×436+3×774+3×49+10+12+10+2×262+3×279），**去重 1,832**。这个差就是 CE 级共享的量化。
- 「单位数」按 `TUniteAuSolDescriptor.Modules["CriticModule"] → TModuleSelector.Default` 统计；用 `MouvementHandler.CriticalEffectModule` 独立统计同一组数，**2,204/2,204 单位 0 mismatch**。

### 3.2 LossRatio × TimeOut 配对（只有 4 种）

| LossRatio | TimeOut | 条数 | 出现在哪里 | Token |
|---:|---:|---:|---|---|
| 0.25 | 60 | 4 | 3 个陆上 CE 侧 `[2]`（#47313/#47350/#48038）+ 直升机侧 `[1]` #55610 | Fuel leak |
| 0.5 | 60 | 3 | 3 个陆上 CE 后 `[1]`（#47318/#47355/#48043） | Major fuel leak |
| 0.5 | 10 | 3 | 飞机前 `[2]` #56826、侧 `[0]` #56828、后 `[1]` #56832 | Kerosene leak |
| 1.0 | 缺省 | 7 | 3 个陆上 CE 后 `[3]`（#47320/#47357/#48045）+ 3 船后 `[3]`（#55276/#55304/#55348）+ 直升机侧 `[2]` #55611 | Fuel tank explosion×3 / Fuel leak×3 / Turbine failure×1 |

没有 0.25 无 TimeOut、0.5 无 TimeOut、1.0 + TimeOut、或其它数值组合。`TimeOut` 分布在有值样本中是 60×7、10×3（无 15/20/30/120）。

### 3.3 Roll 分布与 10:10 的跨类重叠

| Roll | 条数 | 在哪里 |
|---|---:|---|
| 2–6 | 1 | Airplane 侧 #56828 |
| 5–7 | 1 | Airplane 后 #56832 |
| 6–7 | 4 | 3 个陆上 CE 后（#47318/#47355/#48043）+ Airplane 前 #56826 |
| 7–8 | 3 | 3 个陆上 CE 侧（#47313/#47350/#48038） |
| 7–9 | 1 | Helico 侧 #55610 |
| 10–10 | 7 | 3 陆上后（#47320/#47357/#48045）、3 船后（#55276/#55304/#55348）、Helico 侧 #55611 |

**7/7 个 `{10:10}` 的 LF 全与 AddDamages 同 Roll 重叠：**

| LF 所在 | LF id | 同 Roll 的 AddDamages | Damages | 社区组合名 |
|---|---:|---|---:|---|
| 3 个陆上 CE 后 `[3]` | #47320 / #47357 / #48045 | #47321 / #47358 / #48046 | 1.0 | Fuel Tank Explosion：1 伤害 + 全部燃油 |
| 直升机侧 `[2]` | #55611 | #55612 | 2.0 | Turbine Failure：2 伤害 + 全部燃油 |
| 3 船后 `[3]` | #55276 / #55304 / #55348 | #55275 / #55303 / #55347（Token `Fuel tank fire`） | 50.0 | Fuel Tank Fire：50 伤害 + 全部燃油 |

- 其余 **10 条 LF** 在同 CE/同方向没有别的效果同区间（陆上侧 .25/60 ×3、陆上后 .5/60 ×3、直升机侧 .25/60、飞机前/侧/后 ×3）。
- `Roll` 10–10 与 1–10 的 Bounds 均为闭区间；10–10 不是概率 100%，是“只掷到 10 才中”（若 d10 读法成立）。

### 3.4 17 个实例全表

`方向[idx]` 的 idx 是对象在 CE 对应 `Effects*` List 的下标；“—”= `TimeOut` 缺省（不是 0）。`单位（有Fuel）` 是该 CE 的单位数及其中有 Fuel 的个数。

| CE（简称） | 方向[idx] | id | Roll | LossRatio | TimeOut | Token（en） | 单位（有Fuel） |
|---|---|---:|---|---:|---:|---|---:|
| ToutTerrain | 侧[2] | 47313 | 7–8 | 0.25 | 60 | Fuel leak | 436 (416) |
| ToutTerrain | 后[1] | 47318 | 6–7 | 0.5 | 60 | Major fuel leak | 436 (416) |
| ToutTerrain | 后[3] | 47320 | 10–10 | 1.0 | — | Fuel tank explosion | 436 (416) |
| Chenilles | 侧[2] | **47350** | 7–8 | 0.25 | 60 | Fuel leak | 774 (770) |
| Chenilles | 后[1] | **47355** | 6–7 | 0.5 | 60 | Major fuel leak | 774 (770) |
| Chenilles | 后[3] | **47357** | 10–10 | 1.0 | — | Fuel tank explosion | 774 (770) |
| Roues | 侧[2] | 48038 | 7–8 | 0.25 | 60 | Fuel leak | 49 (29) |
| Roues | 后[1] | 48043 | 6–7 | 0.5 | 60 | Major fuel leak | 49 (29) |
| Roues | 后[3] | 48045 | 10–10 | 1.0 | — | Fuel tank explosion | 49 (29) |
| BoatMedium | 后[3] | 55276 | 10–10 | 1.0 | — | Fuel leak | 10 (0) |
| BoatSmall | 后[3] | 55304 | 10–10 | 1.0 | — | Fuel leak | 12 (0) |
| BoatHeavy | 后[3] | 55348 | 10–10 | 1.0 | — | Fuel leak | 10 (0) |
| Helico | 侧[1] | 55610 | 7–9 | 0.25 | 60 | Fuel leak | 262 (236) |
| Helico | 侧[2] | 55611 | 10–10 | 1.0 | — | Turbine failure | 262 (236) |
| Airplane | 前[2] | 56826 | 6–7 | 0.5 | 10 | Kerosene leak | 279 (279) |
| Airplane | 侧[0] | 56828 | 2–6 | 0.5 | 10 | Kerosene leak | 279 (279) |
| Airplane | 后[1] | 56832 | 5–7 | 0.5 | 10 | Kerosene leak | 279 (279) |

**参数签名**：17 条只有 **9 个**不同 `(Roll, LossRatio, TimeOut, Token)` 组合 = 4 组×3 + 5 个单例。4 个三元组：3 个陆上 CE 侧 `.25/60/7–8/Fuel leak`、3 个陆上 CE 后 `.5/60/6–7/Major fuel leak`、3 个陆上 CE 后 `1.0/无/10–10/Fuel tank explosion`、3 条船 `1.0/无/10–10/Fuel leak`。单例是直升机 #55610、#55611 与飞机三条（0.5/10，但 Roll 分别是 6–7、2–6、5–7）。**同值 ≠ 同一对象**：例如 #47313/#47350/#48038 参数完全一样但是三个 id，分属三个 CE；改一个不会改另外两个。

## 4. T-34-85M 的 3 条 LoseFuel 与燃油数值

**链**：`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888 → Default → TCriticalEffectModuleDescriptor #34437 CriticalEffectModule_Chenilles`（774 单位共享；同 selector 774）。同单位 `Modules["MouvementHandler"] → #22640 → TMouvementHandlerLandVehicleDescriptor #36088 → CriticalEffectModule → #34437`；`#36088` / `#22640` 各 83 单位。Fuel 链：`Modules["Fuel"] → TModuleSelector #28607 → TFuelModuleDescriptor #41574`（`FuelCapacity 550.0`、`FuelMoveDuration 400.0`；#41574/#28607 各 5 单位——T-34 五个变体）。

| 位置 | id | Roll | LossRatio | TimeOut | Token | 粗读（T-34 的 550 L 油箱） |
|---|---:|---|---:|---:|---|---|
| `EffectsOnSides[2]` | **47350** | 7–8 | 0.25 | 60 | Fuel leak | 60 s 内漏 25% = **137.5 L**（2.2917 L/s） |
| `EffectsOnRear[1]` | **47355** | 6–7 | 0.5 | 60 | Major fuel leak | 60 s 内漏 50% = **275 L**（4.5833 L/s） |
| `EffectsOnRear[3]` | **47357** | 10–10 | 1.0 | — | Fuel tank explosion | 瞬间全失 **550 L**（读法 A；读法 B 则满油，待 LF-T1） |

- **正面 5 条与地形 3 条都没有 LoseFuel**：T-34 的正面暴击不会漏油（5 条是 ReduceIdentification / LimitVision / DisableShootInMotion / LimitPrecision / DisableShoot），地形只有 Rough ground ×2 油耗（不是 LF）+ 两个 ReduceSpeed。
- **后 10:10 同时有 AddDamages #47358（Damages 1.0，无 Token）**：社区 `Fuel Tank Explosion` 的“1 伤害 + 全部燃油”就由这两条组成；只测 LF 或只想改 LF 时注意还存在这条。
- **侧 7–8、后 6–7 没有别的效果同区间**；侧 9 是 ReduceSpeed 停车、侧 10 是 RemoveAmmo+AddDamages、后 8–9 是 ReduceSpeed 停车、后 10 除 LF 外有 AddDamages。
- `#34437/#20888` 都服务 774 单位；`#36088/#22640` 各 83 单位。**只改一台必须先 clone CE + 效果 + selector + MH 链。**

**T-34 推算**（公式来自 Toolkit；假设满油、全速连续移动、漏油与基础耗油线性相加、TimeOut 到期停漏；全部未实测）：

| 量 | 原版（无暴击） | 侧 #47350 .25/60 | 后 #47355 .5/60 |
|---|---:|---:|---:|
| 漏率（L/s） | — | 2.2917 | 4.5833 |
| 60 s 漏量（L）/ 占容量 | — | 137.5 / 25% | 275 / 50% |
| 漏率 / 基础耗油率（1.375 L/s） | — | 1.6667× | 3.3333× |
| 满油全速 60 s 基础耗油（L） | 82.5 | 82.5 | 82.5 |
| 60 s 总耗（基础+漏） | 82.5 | 220 | 357.5 |
| 60 s 后余油（L） | 467.5 | 330 | 192.5 |
| 之后还能全速跑（s） | 340 | 240 | 140 |
| 从满油全速到空的总时长（s） | **400** | **300**（−25%） | **200**（−50%） |

- 基础耗油：`FuelCapacity / FuelMoveDuration = 550/400 = 1.375 L/s`（Toolkit 的 0.2 s tick 写法是 `550/400×0.2=0.275 L/tick`）。
- #47357：按 A 瞬间 −550 L → 0；无“60 s”过程；按 B 则余油=550（满油）——所以它既是唯一“无 TimeOut”也是唯一“全失”的 T-34 条目，是 LF-T1 的试金石。
- 换成 `FuelCapacity` 改变会同步改漏油绝对量（`cap×LR/TO`）与基础耗油；`FuelMoveDuration` 不改漏油量，只改基础耗油/满油时长（详见 [TFuelModuleDescriptor.md](TFuelModuleDescriptor.md)）。

## 5. 引用关系、共享与覆盖

- **出边 0**：4 个属性（Roll / Token / TimeOut / LossRatio）都不是 `ObjectReference`。
- **入边 17 条**：递归扫描全库 126,019 个对象的所有 `ObjectReference`，命中这 17 个 id 的边正好 17 条；**17/17 各恰 1 条**；**全部来自 `TCriticalEffectModuleDescriptor` 的 Effects\* 列表**：`EffectsOnSides` 6、`EffectsOnRear` 10、`EffectsOnFront` 1、`EffectsFromTerrain` 0。无其它类/属性入边、无未用、无跨 CE 共享、无同 CE 双列表共享。
- **CE 共享（表级）**：
  - `#34437` Chenilles → **774** 单位（T-34 的 3 条 LF 都作用在这 774 单位上）
  - `#34411` ToutTerrain → **436**；`#45192` Airplane → **279**；`#43694` Helico → **262**；`#35338` Roues → **49**
  - BoatSmall **12**；BoatMedium / BoatHeavy 各 **10**
  - 总计带 LF 的 CE 覆盖 **1,832 / 2,204** 单位；其中 **1,730 有 Fuel**；另 102 无 Fuel（见 §3.1）。
- **值级重复**：17 条只有 9 个参数签名；四个三元组跨 CE 同值，但各 CE 的对象是不同的 id（#47313/#47350/#48038 等）。改一个不影响另一个；改一个会影响它所在 CE 的全部单位。
- **两条单位入边**：`Modules["CriticModule"].selector.Default` 与 `MouvementHandler*.CriticalEffectModule` 在 2,204/2,204 单位上指向同一个 CE，0 mismatch。受击暴击读哪条、两条不一致时谁生效，见 CE 档案的 CM-T1（未实测）。
- **没有未引用的 LoseFuel**；Infanterie 没有（它四表缺省，且无 Fuel）；Airplane / Helico / 船都有 LF 但形式不同（§3）。
- **“17/17 在用”的精确定义**：17/17 有 CE 引用的入边，但其中 3 条船 LF 的 32 艘船无 Fuel，可能无实际效果（LF-T10）；另有 70 个无 Fuel 的陆/直保障单位也在含 LF 的 CE 中。不要把“引用可达”当成“所有单位都会掉油”。

## 6. 社区资料对照：数值语义怎么定下来

| 社区条目 | 社区给的数值 | NDF 对应 | 是否对上 |
|---|---|---|---:|
| Fuel Leak（陆/直升机） | 60 s，失 **1/4** | #47350/#47313/#48038：0.25 / 60 s；#55610：0.25 / 60 s | ✅ |
| Major Fuel Leak | 60 s，失 **1/2** | #47355/#47318/#48043：0.5 / 60 s | ✅ |
| Kerosene Leak（飞机） | 10 s，失 **1/2** | #56826/#56828/#56832：0.5 / 10 s | ✅ |
| Fuel Tank Explosion（陆） | **1 伤害 + 全部燃油** | #47357 1.0/无 TimeOut；同 Roll #47358 AddDamages 1.0 | ✅（读法 A） |
| Turbine Failure（直升机） | **2 伤害 + 全部燃油** | #55611 1.0/无 TimeOut；同 Roll #55612 AddDamages 2.0 | ✅（读法 A） |
| Fuel Tank Fire（船） | **50 伤害 + 全部燃油** | #55276/#55304/#55348 1.0/无 TimeOut；同 Roll AddDamages 50.0（#55275/#55303/#55347，Token `Fuel tank fire`） | ✅（但船无 Fuel） |

- 带数字的社区来源是 **읽기전용위키(나무위키 미러)「워게임 시리즈」§4.6 상태이상**，注明参考了 **WGRD Critical Hits** 文档（Google Docs 本次 fetch 超时）。它逐项给出：Fuel Leak 60 s −1/4；Major Fuel Leak 60 s −1/2；Kerosene Leak 10 s −1/2；Fuel Tank Explosion 1 伤害+全油；Turbine Failure 2 伤害+全油；Fuel Tank Fire 50 伤害+全油。**这和 NDF 的 0.25/60、0.5/60、0.5/10、1.0/无 TimeOut 以及 3 组同 Roll AddDamages 数值全吻合。**
- **官方 Damage 页**只给文字：“Fuel leak: the unit loses fuel, **even at a standstill**”；没有数字、没提 Fuel Tank Explosion。
- **Wargame Fandom（搜索摘要；页面 fetch 超时）**：“Fuel Leak: The unit rapidly loses fuel for the effect's duration, even at a standstill.”；“Some critical hits have no timer and take effect instantly, such as Ammunition Hit and Turbine Failure.” 支持“有 TimeOut 才持续、无则瞬时”。
- **Toolkit**（唯一与数据冲突的来源）：`Zero timeout sets remaining fuel to capacity * LossRatio` 与 7/7 的 1.0 + Token + 社区“all fuel lost”矛盾；`timed: capacity * LossRatio / TimeOut` 与全部社区数值吻合。**本档案按 A（LossRatio=损失比例）记，但把零 TimeOut 当强推测、待 LF-T1。**
- **跨类旁证**（`LossRatio` 的名字/语义）：同名字段 `TCriticalEffect_RemoveAmmo`（10 实例、无 TimeOut）0.25 配“Explosion in ammo room”社区“失 1/4 弹药”、0.5 配“Ammo box hit”社区“失一半”、1.0 配“Ammo internal hit”社区“失全部”。见 §2.1。
- 社区表的船条目只有 Fuel Tank Fire（50 伤害+全油），没有单列船版 “Fuel leak”；NDF 的船 LF Token 是 `Fuel leak`、实际 1.0/无 TimeOut，伤害来自同 Roll 的 AddDamages（Token `Fuel tank fire`）。别拿 Token 反推事件名。
- 社区表与 NDF 在 LF 上**没有数值冲突**（ReduceSpeed 档案发现的直升机 Transaxial 30 vs 60 的差异不在本类）。
- 2,204 个单位中 372 步兵没有 CE 表（无暴击）、也无 Fuel；官方/Fandom 说 critical hits 不适用于步兵（Values Manual 搜索摘要：基础 1% 暴击、步兵除外）。LF 不覆盖步兵的原因与 CE 一致。

## 7. 怎么用 / 怎么改

### 7.1 选模板

| 需求 | 推荐模板（实例） | 说明 |
|---|---|---|
| 陆上：侧 25%/60 s | **#47350**（Chenilles）/ #47313（ToutTerrain）/ #48038（Roues） | 三者同值不同 id，各在侧[2] {7:8} |
| 陆上：后 50%/60 s | **#47355** / #47318 / #48043 | 各自后[1] {6:7}，Token `Major fuel leak` |
| 陆上：后 100% 瞬间 | **#47357** / #47320 / #48045 | 各自后[3] {10:10}，1.0、无 TimeOut；同 Roll 有 AddDamages 1.0 |
| 直升机：侧 25%/60 s | #55610（侧[1]，{7:9}） | 同 CE 还有 #55611 全失（侧[2] {10:10}，Token `Turbine failure`，同 Roll AddDamages 2.0） |
| 飞机：10 s 失 50% | #56826（前[2] {6:7}）、#56828（侧[0] {2:6}）、#56832（后[1] {5:7}） | 三条均 .5/10 `Kerosene leak` |
| 船：后 100% 瞬间 | #55276 / #55304 / #55348（后[3] {10:10}） | **不建议当模板**：32 艘船全部无 Fuel 模块；社区叫 Fuel Tank Fire（来自 AddDamages 50） |
| 步兵 | — | #34537 四表缺省，没有 CE 暴击表；也无可漏燃油 |

### 7.2 原版 NDF 形态下只改一台（T-34 为例）

1. **clone CE** `#34437` → CE′；保留 `ControllerName="CriticalEffectController"`、`_ShortDatabaseName`、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0` 与四个列表的长度/顺序（要加减条目时才改列表）。不要原地改 #34437（774 单位）。
2. **clone 要改的 LF**（#47350 等）→ LF′，改 `LossRatio` / `TimeOut` / `Roll`（`Token` 可沿用作文案）；在 CE′ 对应 `EffectsOnSides / EffectsOnRear` 列表里把旧引用换成 LF′；要加新漏油条目就 clone 一条 LF 后加入。
3. **clone selector** `#20888` → S′，`S′.Default=CE′`，把 `Unit_T34_85M.Modules["CriticModule"]` 的 selector 换成 S′。
4. **另一条入边也接 CE′**：clone `TMouvementHandlerLandVehicleDescriptor #36088` → MH′，`MH′.CriticalEffectModule=CE′`；clone 其 selector `#22640`，把 unit 的 `MouvementHandler` 换到新 selector。全库原版 2,204/2,204 单位两条入边指向同一个 CE；只改一边会留下旧表或两处不一致。
5. `python core/unit_editor.py check` 校验。

### 7.3 当前 `project.json` / `/unit` 页

`data/editor/project.json`（meta.schema=`wargame-rd-131544`）是 T-34 整图：**1 单位 / 206 模块**，其中有 T-34 的 **3 个 LF**（`tcriticaleffect_losefuel_47350` / `_47355` / `_47357`）与 CE `tcriticaleffectmoduledescriptor_34437`；`CE.EffectsOnSides[2]`、`EffectsOnRear[1]`、`EffectsOnRear[3]` 就是这三个 `$ref`；`tmouvementhandlerlandvehicledescriptor_36088.CriticalEffectModule` 与 unit 的 `CriticalEffectController` link 都 ref 同一个 CE。**project 里另有 16 条 T-34 CE 效果也在**（ReduceSpeed×6、AddDamages×2、DisableShoot、DisableShootInMotion、LimitPrecision、LimitVision、ReduceIdentification、ReduceRotation、RemoveAmmo、IncreaseFuelConsumption 各 1；连同 3 条 LF 共 19 条 T-34 CE 效果）。

```powershell
python core\unit_editor.py clone-module tcriticaleffect_losefuel_47350 --id g_lf
python core\unit_editor.py set g_lf LossRatio 0.5
python core\unit_editor.py set g_lf TimeOut 30

python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# CE′ 的侧表：用 refs: 列表把原三号位的 #47350 换成 g_lf（保留其它 5 条），或在 /unit 页用「接引用 / 移除引用」
python core\unit_editor.py set g_ce EffectsOnSides refs:tcriticaleffect_reducespeed_47348,tcriticaleffect_reducerotation_47349,g_lf,tcriticaleffect_reducespeed_47351,tcriticaleffect_removeammo_47352,tcriticaleffect_adddamages_47353

python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule @g_ce
python core\unit_editor.py link Unit_T34_85M CriticalEffectController g_ce
python core\unit_editor.py link Unit_T34_85M MouvementHandlerController g_mh
python core\unit_editor.py check   # 原项目 0 errors / 2 warnings（GhostManager / Cadavre 缺 Default 的既有现象）
```

- `/unit` 页：`Unit_T34_85M` → 模块页 `CriticalEffectController` → `TCriticalEffectModuleDescriptor #34437` → 点 `EffectsOnSides[2]` 的 `#47350` 进入 LoseFuel 对象页 →「克隆此模块」→ 改属性 → 回 CE 页把引用换成克隆体。右侧 KB 会显示本档案。
- **project 里的 CE 与 MH 都要改**：`CriticalEffectController` 的 link 默认（`link` 命令只改 default，保留 selection）和 `MouvementHandlerController` 的 link（新 MH′）、以及 `g_mh.CriticalEffectModule=@g_ce`。只改 CE link 而不改 MH 的话，project 仍然有 `tmouvementhandlerlandvehicledescriptor_36088.CriticalEffectModule → 旧 CE`。
- 当前 project 里没有 `TModuleSelector` 对象（扁平化后由 unit.modules 的 controller/default 表示），所以不用 clone selector；在 NDF 完整形态才需要 §7.2 的 selector。project 只是编辑草稿，**还没写回 NDF**。
- 上面的命令示例**本次分析未执行**（不改 project；只用只读脚本查过）。执行后 `check` 仍应是 0 errors / 2 既有 warnings。

### 7.4 常见需求速查

| 想要 | 改什么 | 提示 / 预期 |
|---|---|---|
| 侧漏 60 s 25% → 50% | `#47350` 克隆后 `LossRatio 0.25→0.5`，`TimeOut` 60 | 速率 2.2917→4.5833 L/s；总损失 137.5→275 L（满油） |
| 漏同样的 25%，但更快漏完 | `TimeOut 60→30`，`LossRatio` 仍 0.25 | 速率翻倍 4.5833 L/s；总损失仍是 25%，30 s 后停（未测到期停漏） |
| 立刻全失 | 用 `#47357` 的 1.0 + 无 TimeOut，或 clone 它 | 读法 A 下瞬间 0 L；**读法 B 下会满油 → 必须 LF-T1** |
| 有提示但几乎不掉油 | `LossRatio 0.0`（保留 TimeOut 60）或 0.01 | 无原版样本；0 + TimeOut 是否等价“漏率 0”未测 |
| 正面也能漏油 | clone CE；clone/新增一条 LF 放进 `EffectsOnFront` 并设 Roll | 原版陆/直正面没有 LF；Front 只有飞机 #56826 |
| 更常见/更少见 | 只改 `Roll` 区间（保持 Bounds {1:10}，注意同表重叠） | 17 条中 7 条 10:10 与 AddDamages 重叠；别误删别的 |
| 改变绝对漏油量 | 改 `FuelCapacity`（clone Fuel + selector） | 550→1100 会让漏率与基础耗油都翻倍；`FuelMoveDuration` 只改基础耗油/满油时长，不改漏率 |
| 换提示文字 | 改 `Token` 哈希 | 只影响 UI（推测）；不要拿 Token 判断效果 |
| 只测漏油 | CE′ 目标方向只留 1 条 LF、Roll {1:10}；后 10:10 要移开 AddDamages | 否则同 Roll 的 AddDamages 会一起掉血 |

## 8. 坑（必须记住）

1. **无 TimeOut ≠ 无漏油**：7/7 条无 TimeOut 全部 `LossRatio=1.0`；按 Token/社区/伴生 AddDamages 的最强读法是**瞬间清空**。Toolkit 的字面“余油=capacity×LossRatio”会让人以为 1.0 满油——这是唯一与全库数据矛盾的一句，务必用 **LF-T1** 实测后再下最终结论。
2. **`LossRatio` 是损失比例不是剩余比例、不是百分数**：0.25=失 1/4、0.5=失 1/2、1.0=全失；同名字段 RemoveAmmo 有 0.25→“失 1/4 弹药”、0.5→“失一半”、1.0→“失全部”的社区逐条对照。写 0–1 小数；写 25 会变成 25 倍容量/时长。
3. **带 TimeOut 时速率 = `FuelCapacity×LossRatio/TimeOut`**（WGRD Toolkit）。T-34 #47350=2.2917 L/s，60 s 共 137.5 L；#47355=4.5833 L/s，60 s 共 275 L。翻倍 TimeOut 不改变总损失（若跑完时长），只改速率。
4. **缺 TimeOut、写 0.0、写负值不是一回事的可能性**：原版没有显式 `TimeOut=0` 的样本；别把 `TimeOut=0.0` 当“关闭效果”——它很可能走 zero-timeout 分支。想做“有提示不掉油”，试 `LossRatio=0.0` + 保留 `TimeOut=60`（也要测）。
5. **原版用值把 LossRatio 与 TimeOut 绑死**：只有 0.25/0.5 配 TimeOut，1.0 全无 TimeOut；没有 0.25 无 TimeOut 或 1.0+60 s 的样本。不要假定“1.0 一定瞬间”或“无 TimeOut 一定清空”是跨值通用——要测（LF-T4）。
6. **共享极重（对象不共享、CE 共享）**：17 条各只有 1 条入边、无跨 CE 共享；但 #34437 服务 774 单位、#34411 436、#45192 279、#43694 262、#35338 49、三船 12/10/10；逐条求和 5,170 单位次、去重 1,832。原地改 #47350 会让 774 单位变；必须 clone CE+效果。
7. **三条陆上 CE 的 9 条 LF 数值完全相同但 id 不同**（#47313/#47350/#48038 等）；船 3 条也同值不同 id。改 #47350 不会改 #47313/#48038；反之亦然。
8. **两条入边必须同步**：2,204/2,204 单位 `CriticModule→selector→Default` 与 `MouvementHandler.CriticalEffectModule` 同 CE；只 clone CE / 改 CriticalEffectController 而漏掉 MH（或 selector 未换）会不一致。project 里要改 `CriticalEffectController` 与 `MouvementHandlerController` link + `MH.CriticalEffectModule`。
9. **Token 不是效果类型**：`Fuel leak` 出现 7 次却有两种机制（陆/直 .25/60 s；船 1.0/无 TimeOut 全失）和两个哈希；`Major fuel leak` 是 .5/60 s，`Fuel tank explosion`/`Turbine failure` 是 1.0 无 TimeOut，`Kerosene leak` 是 .5/10 s。别凭 Token 推断或写测试预期。
10. **7 个 {10:10} LF 全与同方向 AddDamages {10:10} 重叠**（陆 1.0、直 2.0、船 50.0，船 Token `Fuel tank fire`）。这不是 bug：社区把 `Fuel Tank Explosion` 描述为 1 伤害+全油、`Turbine Failure` 为 2 伤害+全油、`Fuel Tank Fire` 为 50 伤害+全油。只测 LF 时要把 AddDamages 去掉/错开，否则同时掉血。
11. **有 Fuel 才有油可漏**：带 LF 的 CE 覆盖 1,832 单位，但只有 1,730 个有 Fuel（正好=全库燃油单位）；102 个没有（32 艘船全部 + 70 个陆/直升机后勤，如 ToutTerrain 20、Chenilles 4、Roues 20、Helico 26）。3 条船 LF（#55276/#55304/#55348）作用对象无 Fuel，很可能是死条目；“17/17 被引用”≠“17/17 能观察到掉油”。
12. **地形没有 LF**：`EffectsFromTerrain` 只有 IncreaseFuelConsumption（×2.0）与 ReduceSpeed；不要往地形表找漏油。陆上/直升机正面没有 LF；Front 只有飞机 #56826。
13. **Roll 是 1–10 的闭区间不是概率**：17/17 单对 Map；2–6 到 10–10；须在 Bounds {1:10} 内。原版同方向有空洞；不要为了铺满而加条目，也别把 d10 概率当作已验证。
14. **Token 17/17 全填**：没有原版缺 Token 的 LF；删 Token 是否只是没提示、还是校验失败/不触发未测（LF-T9）。
15. **project 里只有 T-34 的 3 条 LF 与一个 CE**；其它 14 条 LF 不在 project。要在 project 里改其它车型的 LF 需先 import 那个单位/它的 CE 链（或新 clone 对应对象）。project 只是草稿，未写回 NDF；check 的 2 warnings（GhostManager / Cadavre 缺 Default）是原有。
16. **Float32 精度**：550.0 / 400.0 与 0.25/.5/1.0 都是普通 float32；用公式算的 2.2917 L/s 是四舍五入展示。LF 对象没有 `_ShortDatabaseName` / `ControllerName` / `ClassNameForDebug`；不要给 LF 对象加这些别的类的名字字段（未验证）。
17. **Group fuel is pooled and divided across members**（Toolkit）：有编组时漏油可能作用在共享油池，按单个单位算的 T-34 数字未必适用；未测。
18. **`FuelCapacity` 与 `LossRatio` 别混成百分数**：`FuelCapacity` 改大会让漏油的**绝对量**（和基础耗油）按比例变；`FuelMoveDuration` 只改基础耗油/满油时长，不改漏油量。

## 9. 实验规格（全部 `status=not_run`；由 lead 的统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **LF-T1** | 零 TimeOut 是“瞬间按损失比例扣”还是 Toolkit 字面的“余油=cap×LR”？对应旧 D15 / 燃料 T6 | 复制 T-34；clone CE #34437 + clone #47357→LF′；后表只剩 LF′、Roll {1:10}，两入边接 CE′；A=原样 1.0/无 TO，B=clone .25/无 TO，C=clone 1.0/+TO 60；满油停车，后击出 `Fuel tank explosion` | A→0 L、B→剩 75%、C→60 s 漏光 = 损失比例；A→满油、B→剩 25% = Toolkit 字面。**最关键** |
| **LF-T2** | 带 TimeOut 的速率/时长公式 | clone CE + #47350（.25/60）侧表只剩它、Roll {1:10}，两入边接 CE′；静止触发 `Fuel leak`，记 0–120 s 油量；另一臂 #47355（.5/60）从后方触发 | #47350 2.2917 L/s，60 s −137.5 L（25%）→停 412.5 L；#47355 4.5833 L/s，60 s −275 L（50%）→275 L；60 s 后不再掉 |
| **LF-T3** | 漏油按容量还是当前油量？与基础耗油是否线性相加？ | 同 LF-T2 装备；A：先全速开约 200 s 到 50% 油，停车后触发再静置 60 s；B：满油触发后立即全速开 60 s；C：满油静止对照 | A 容量基准→剩 137.5 L；当前量基准→剩 206.25 L。B 应总耗 220 L（剩 330 L；比静止多 82.5 L 基础耗油） |
| **LF-T4** | TimeOut 边界与解耦：缺省、0、负数、3600；1.0+TimeOut | clone CE + #47350 侧表只留它、Roll {1:10}；A 原 .25/60、B 删 TimeOut、C 0.0、D −1、E 3600；F clone #47357 加 TimeOut 60 | A→60 s 停；B/C→是否瞬间 −25%（或 Toolkit 余油 25%）；D 未知；E 极慢；F 若生效→60 s 漏光（说明 1.0 不一定瞬间） |
| **LF-T5** | 静止也漏？到期停？补油时也漏？ | clone CE + #47350 侧表只剩它、Roll {1:10}；触发后静止 60 s+再 60 s；另一臂开始漏 10 s 后让补给源持续补油并记油/补给曲线 | 静止也漏（官方：even at a standstill），60 s 后停；补油时净变化=补给率−2.2917 L/s，耗尽后继续漏 |
| **LF-T6** | 重复触发是刷新、叠加还是不生效？ | 同 LF-T2 装备；第一次 `Fuel leak` 未结束时再次打出第二次；记录之后 0–120 s 油量（满油起） | 刷新→仍 2.2917 L/s 但计时应重算；叠加→4.5833 L/s；不生效→原计时。可另做 #47357 两次瞬间全失 |
| **LF-T7** | Roll 是否 1–10 闭区间抽签 | clone CE #34437，侧表只剩 clone #47350；三臂 Roll {1:10}/{7:8}/{5:5}，各 ≥30 次侧暴击，数 `Fuel leak` 与掉油 | {1:10} 每次、{7:8}≈20%、{5:5}≈10%，出现即掉油；否则重解 Roll |
| **LF-T8** | 10:10 的 LF+AddDamages 是否都生效 | clone CE + #47357（LF 1.0/无 TO）+ #47358（AddDamages 1.0）；后表只留两条、均 Roll {1:10}，两入边接 CE′；满油满血从后触发；另做只留 LF 的对照臂 | 血 10→9 且油 0 → 全生效（合社区 `1 dmg + all fuel`）；若只中一条 → 择一/优先级；只留 LF 时不应明显掉血 |
| **LF-T9** | Token 是否纯 UI | clone CE + #47357 后表只剩它、Roll {1:10}；A=Token 改 59119659438209（`Major fuel leak`）、B=删 Token、C=原样；各触发一次 | A 油仍全失、仅提示变；B 若仍全失→Token 纯 UI；若 B 不触发/校验错→本类仍需 Token |
| **LF-T10** | 没有 Fuel 的船收到 LF 会怎样？ | BoatSmall CE #43401：clone CE、clone #55304（1.0/无 TO），后表只剩它 Roll {1:10}，两入边接 CE′，从后触发；第二臂给该船 clone/接一个 Fuel 模块后再试 | 预期无 Fuel → 无油可漏（可能只有提示）；接 Fuel 后才生效。若船仍停船→另有非 Fuel 路径，需回查 Fuel 覆盖结论 |
| **LF-T11** | 漏率是否随 FuelCapacity 缩放、与 Duration 无关？ | 复制 T-34，clone Fuel #41574 + selector #28607：A=Capacity 550→1100（Duration 400）；B=Duration 400→800（Capacity 550）；各配 clone CE+#47350 侧表只剩它、Roll {1:10}，满油静止触发 | A：4.5833 L/s，60 s 275 L（仍 25%）；B：仍 2.2917 L/s、137.5 L（仍 25%）。A 不变→公式需修；B 变→公式依赖 Duration |
| **LF-T12** | 飞机 10 s 与直升机两条变体 | A：CE #45192 的飞机（如 A-10），clone CE + #56828 侧表只剩它、Roll {1:10}，触发后记 0/5/10/15 s 油量并做无 LF 对照；B：CE #43694 的直升机（如 AH-1），分别 clone #55610（.25/60）与 #55611（1.0/无 TO） | A：10 s 约 −50%（另有基础耗油）；B：60 s −25%、满油触发 #55611→0。验证不同机型共用同一公式 |

## 10. 未决问题（open_questions 摘要）

1. **零 TimeOut 的 runtime 分支**：是“瞬间扣 `cap×LossRatio`（1.0→0）”还是 Toolkit 字面“余油=cap×LossRatio（1.0→满油）”？7/7 全是 1.0，Token/社区/AddDamages 数值都支持前者，但文档与数据直接冲突 → LF-T1。
2. **缺省 TimeOut 的默认值**是不是 0？显式写 0.0 / 负值 / 3600 如何分支/过期 → LF-T4。
3. **漏率基数**：`FuelCapacity`（Toolkit）还是当前余油？半箱起是否仍按满箱的 25%/60 s 扣 → LF-T3。
4. **与基础耗油的关系**：是否线性相加（T-34 移动 60 s=82.5+137.5=220 L）？是否受活动倍率、地形 `IncreaseFuelConsumption` 乘数影响 → LF-T3/T12。
5. **到期行为**：TimeOut 到点后是立即停漏（总损失=cap×LR）还是继续掉到某阈值？暂停 / 游戏速度是否影响计时 → 未测。
6. **重复触发**：刷新计时、乘算叠加（两次 .25→.5？）、相加（.5）还是不生效？不同 LF（.25 与 .5）同时中时叠加还是取最大 → LF-T6。
7. **Roll 的精确算法**：是否均匀 d10？同区间多条是全部生效还是择一？7 个 10:10 LF 都与 AddDamages 同区间，社区把组合描述为一个事件（1/2/50 伤害+全油）旁证“全生效”，但仍未实测 → LF-T8、CE 的 CM-T2/T3。
8. **船 3 条 LF / 无 Fuel 单位**：32 艘船 + 70 个陆/直后勤无 Fuel；收到 LF 是没效果、仍显示提示、还是另有油量路径？“17/17 被引用”只表示可达 → LF-T10。
9. **Token 纯 UI？** 17/17 都有，无缺省样本；删除/换哈希是否影响触发、加载？同文本 `Fuel leak` 两哈希、三种实际效果（陆 .25/60、直 .25/60、船 1.0/无）。
10. **LossRatio 合法域**：0 / 负数 / >1 会怎样？0.0 + TimeOut 60 能不能做“有提示不掉油”？引擎是否 clamp 到 [0,1] → LF-T4。
11. **FuelCapacity / FuelMoveDuration 联动**：漏率是否真的∝FuelCapacity？改 Capacity 后绝对漏量是否翻倍？“550→1100 同 Duration 仍 400 s”是否影响泄漏百分比 → LF-T11。
12. **编组油池**（Toolkit: Group fuel is pooled and divided across members）：一单位 LF 只扣自己份额还是整组共享池？运输载具/乘客同组怎么算？未测。
13. **LF 依赖 Fuel 模块存在性**：没有 Fuel 槽的单位是否根本没有油量可扣；给它接 Fuel 能否恢复 LF 效果 → LF-T10。
14. **初始油量不是满油时**（`TUnitSpawnInfos.FuelRatio` 有 0.1/0.5/−1 的样本）：1.0 的瞬间全失是否仍清到 0？容量基准是否用当前 FuelCapacity？→ LF-T3。
15. **原版为何在三陆 CE 重复三份同值 LF 而不共享？** 是否历史遗留/便于按车型改？不影响行为，但改之前要确认改的是哪一份。
16. **Toolkit L43 是否笔误？** 无源码/更新记录；若实测支持损失比例，建议在 KB 标注该行不可信。

## 11. 证据 & 来源

**数据证据（本轮 `%TEMP%` 只读脚本，对 `data/ndf/everything.ndfbin` + `core/ndf.py` / `ndf_explore.py` / `schema_reference.py` + 游戏 `us` 字典 11,992 条重算）**

- 类 id **132**，17 个对象；4 个声明属性（prop id **745–748**，声明顺序 Roll、Token、TimeOut、LossRatio）。填充：Roll 17/17、Token 17/17、TimeOut **10/17**（58.8%）、LossRatio 17/17。与 `data/reports/schema_reference.json` 的 objects=17 / 4 props 一致。17 个对象没有 ClassNameForDebug、没有额外属性；10 个写 4 属性、7 个写 3 属性（只缺 TimeOut，且 LossRatio 全 1.0）。
- 17 个 id（升序）：**47313, 47318, 47320, 47350, 47355, 47357, 48038, 48043, 48045, 55276, 55304, 55348, 55610, 55611, 56826, 56828, 56832**。
- LossRatio 0.25×4 / 0.5×6 / 1.0×7；TimeOut 60×7 / 10×3 / 缺省×7；Roll 见 §3.3；Token 见 §2.4（6 哈希 / 5 文本）。**9 个参数签名**（4×3 + 5×1）。
- 递归扫全库 126,019 对象的所有 `ObjectReference`：命中 LF 的入边 **17 条**，17/17 各 1 条，全部来自 CE 列表（**Sides 6 / Rear 10 / Front 1 / Terrain 0**）；无其它类入边、无未用、无跨 CE 共享。
- CE：**8/9** 含 LF；单位 436/774/49/10/12/10/262/279；其中含 Fuel 的单位 **416/770/29/0/0/0/236/279 = 1,730**；Infanterie 0（372 单位，四表缺省）。两条单位入边（CriticModule selector 与 MH.CriticalEffectModule）逐单位一致，**0 mismatch**。
- 覆盖：带 LF 的 CE 去重 **1,832/2,204**；其中 **1,730 有 Fuel**（=全库有 Fuel 的 1,730）；**102 无 Fuel**（32 艘船 + 70 个陆/直保障：ToutTerrain 20、Chenilles 4、Roues 20、Helico 26）。逐条求和 5,170 单位次。
- **7/7** 个 `{10:10}` LF 与同表同向 AddDamages `{10:10}` 重叠：陆 1.0（#47321/#47358/#48046）、直 2.0（#55612）、船 50.0（#55275/#55303/#55347，`Fuel tank fire`）。其余 10 条 LF 同方向无别的效果同区间。
- T-34：`#19914 → #20888 → #34437`（774 单位）与 `#22640 → #36088 → #34437`；`#28607 → #41574`（550/400，5 单位）。3 条 LF：#47350（侧[2]，{7:8}，.25/60）、#47355（后[1]，{6:7}，.5/60）、#47357（后[3]，{10:10}，1.0/无 TO）。见 §4。
- 推算（Toolkit 公式、未实测）：基础 1.375 L/s；#47350 2.2917 L/s，60 s 137.5 L，满油全速总续航 300 s（−25%）；#47355 4.5833 L/s，60 s 275 L，总续航 200 s（−50%）；#47357 瞬间 −550 L（读法 A）vs 满油（读法 B）。
- **跨类同名语义**：RemoveAmmo（10 实例）LossRatio 0.25/0.5/1.0 与社区“失 1/4、失一半、失全部弹药”逐级吻合 → 支持 LossRatio=损失比例。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt:8453` 基类 `TCriticalEffect`；`:8455` 子类 `TCriticalEffect_LoseFuel`（类真实存在）。
- `data/editor/project.json`：1 单位 / 206 模块；3 个 LF 模块 + CE `tcriticaleffectmoduledescriptor_34437`；CE 的三个 `$ref` 与 MH `CriticalEffectModule` 都指 #34437；当前 `check` = 0 errors / 2 warnings（既有 GhostManager/Cadavre）。
- 旧 `02-defense.md` 的计数复核通过（17/17 引用、Rear 10/Sides 6/Front 1、LossRatio 分布、TimeOut 10 条、T-34 三 ids/值），本轮补充“3 条船 LF 无 Fuel”“7/7 10:10 与 AddDamages 重叠”“17/17 引用≠17 条有油可漏（实际 14 条/1,730 单位）”。

**来源**

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）；`docs/modules/02-defense.md` §TCriticalEffect_LoseFuel（L120–126）、§TCriticalEffectModuleDescriptor（L104–110）、§口径与不确定项（L271，旧浅层）；`docs/modules/00-overview.md` L81、L95
- [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) / `.json`（同族深层档案：CE 结构、T-34 四向全表、Roll/Bounds 强推测、两条入边、Token 只是文案）
- [TCriticalEffect_ReduceSpeed.md](TCriticalEffect_ReduceSpeed.md) / `.json`（batch8 样板：字段口径、引用、分布、实验格式）
- [TFuelModuleDescriptor.md](TFuelModuleDescriptor.md) / `.json`（FuelCapacity/FuelMoveDuration、Toolkit 基础耗油公式、T-34 #41574=550/400、T-34 三条 LF、T6 实验、零 TimeOut 歧义）
- `docs/modules/deep/TMouvementHandlerAirplaneDescriptor.md`（#45192 三条 LF 位置）、`.../TMouvementHandlerHelicopterDescriptor.md`（#43694 两条 LF 位置）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.2 / §3.5 / §3.6 L351；`docs/NDF_DATA_GRAMMAR.md` §4.2；`docs/UNIT_SCHEMA.md` L379；`docs/UNIT_EDITOR.md` §2；`docs/TABLE_EDITOR.md` §对象页面式单位拼装
- [WGRD Mod Toolkit · movement-sensors.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md) L31–44（Fuel 公式 + zero-timeout 原句）；同目录 `units.md`（查过：没有 critical effects 段）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`（CriticModule → TCriticalEffectModuleDescriptor，2,204）
- [Eugen 官方 Damage 系统页](https://www.wargame-rd.com/en/rd-gameplay-damage.html)（`Fuel leak: the unit loses fuel, even at a standstill`）
- [읽기전용위키(나무위키 미러)「워게임 시리즈」§4.6 상태이상](https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88)（逐项数字：Fuel Leak 60 s −1/4、Major Fuel Leak 60 s −1/2、Kerosene Leak 10 s −1/2、Fuel Tank Explosion 1 dmg+全油、Turbine Failure 2 dmg+全油、Fuel Tank Fire 50 dmg+全油；注明参考 WGRD Critical Hits 文档）
- [Wargame Fandom「Damage」](https://wargame.fandom.com/wiki/Damage?oldid=34247)（本次 fetch 超时；搜索摘要：rapidly loses fuel for the effect's duration, even at a standstill；some critical hits have no timer and take effect instantly, such as Ammunition Hit and Turbine Failure）
- [Wargame: Red Dragon Values Manual（ResidentMario/wargame）](https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf)（搜索摘要：每次命中基础 1% 暴击、步兵除外；未逐页取全文）
- [TK3600/Wargame-Red-Dragon-modding-wiki「TK3600's cheat sheets」](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（已 fetch；查过：无 LoseFuel/LossRatio 内容）
- `archive/shelved/reverse_engineering/re_rtti.txt:8453–8455`；`data/ndf/everything.ndfbin`；`data/reports/schema_reference.json`；`data/reports/ndf_dictionary.json`；`data/editor/project.json`；`core/game_data.py` + `core/schema_audit.load_dic_index`（us 字典，11,992 条）
- 搜索关键词（未找到更专门的 LoseFuel 字段页/引擎源码）：`TCriticalEffect_LoseFuel`、`LoseFuel LossRatio`、`WGRD LoseFuel TimeOut`、`Wargame Red Dragon fuel leak critical 60 seconds`、`Fuel tank explosion all fuel`、`Kerosene leak 10 seconds`、`WGRD Critical Hits`（Google Docs 链接 fetch 超时）、`LossRatio Wargame NDF`

## 12. 关键计数（复核口径）

| 项 | 值 |
|---|---:|
| 类 id / 实例 | **132 / 17** |
| 声明属性（prop id 745–748） | **4**：Roll、Token、TimeOut、LossRatio |
| 填充 Roll / Token / TimeOut / LossRatio | **17 / 17 / 10 / 17** |
| 入边（全部来自 CE） | **17**（各 1 条） |
| 方向 Front / Sides / Rear / Terrain | **1 / 6 / 10 / 0** |
| 含 LF 的 CE | **8 / 9**（Infanterie 0） |
| 带 LF 的 CE 去重覆盖单位 | **1,832 / 2,204**（83.1%） |
| 其中有 Fuel / 无 Fuel | **1,730 / 102** |
| 全库有 Fuel 的单位 | **1,730**（全部落在带 LF 的 CE 内） |
| 有油可漏的 LF 条数（按 CE 有 Fuel 单位） | **14 / 17**（3 条船 LF 的 32 艘船无 Fuel） |
| 7 个 10:10 LF 与 AddDamages 重叠 | **7 / 7** |
| 参数签名 | **9**（4×3 + 5×1） |
| Token 哈希 / 文本 | **6 / 5**（`Fuel leak` 两哈希） |
| T-34 CE / selector / MH / MH selector | **#34437 / #20888 / #36088 / #22640**（774 / 774 / 83 / 83 单位） |
| T-34 Fuel 对象 | **#41574**（550.0 / 400.0，5 单位） |
| T-34 LF | **#47350** 侧[2] {7:8} .25/60；**#47355** 后[1] {6:7} .5/60；**#47357** 后[3] {10:10} 1.0/无 TO |
| 实验 | **12 条，全部 not_run** |
