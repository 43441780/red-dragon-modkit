# TDeckRulesModifier · 牌组规则修正器

> 状态 **needs_test**（结构 / 45 实例 / 7 属性 / 值分布 / 引用确定；运行期公式来自 Toolkit + rd_mod 旁证，精确求和、经验加成机制、IsNavalDeck 未实机） · 置信度 **确定**（结构）
> 数据基准：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 30,362 字符串），本轮只读重算，未改数据。
> 机器可读版：[TDeckRulesModifier.json](../../../data/modules/deep/TDeckRulesModifier.json) · 作者 deep-deckrulesmodifier · 2026-12-21

## 1. 一句话 & 全貌

**TDeckRulesModifier 是挂在 TShowRoomDeckRuleManager #121517 上的 45 个「牌组奖励包」：一个对象 = 一组增量数值 / 外观 / 标志，按 5 张 ModifiersFor* 的 key 给国家、联盟、阵营侧、特化、年代发奖金。** 它不管「能不能选」（那是 `TDeckConstraints`）；45 个对象被 manager 引用 45/45、每个入度 1，自身 0 条 ObjectReference 出边。

```text
TShowRoomDeckRuleManager #121517  (top-level 单例，9 字段，0 入边)
├─ DefaultActivationPoints = 45                     ← 预算基线
├─ DefaultSlotMatrix       = 9 分区 × 5 槽            ← 每分区默认槽位
├─ DefaultCostMatrix       = 9 分区 × 9 项槽位价        ← 默认只开前 5 个槽
├─ ValidCombinations       = List[672] → TDeckConstraints     （合法性；不属本类）
└─ 5 张 ModifiersFor* ──→ 45 个 TDeckRulesModifier（本档，id 121472–121516）
     ModifiersForCountry     23  key=国家码字符串   → 23 个 {ActivationPoints, Availability}
     ModifiersForCoalition   11  key=联盟码字符串   → 11 个 {ActivationPoints, Availability}
     ModifiersForAlliance     2  key=Nationalite 0/1 → 2 个空对象 {}
     ModifiersForUnitType     7  key=UnitType hash   → 6 个 {Cost, Slots, XP, Texture} + Naval {IsNavalDeck, Texture}
     ModifiersForUnitCategory 2  key=Category hash   → 2 个 {ActivationPoints, Texture}
     45 个对象全部 top-level；入度=1；出边 ObjectReference=0；无 ClassNameForDebug
```

| 关键事实 | 值 |
|---|---|
| 实例数 | **45**（class index 355） |
| 对象 id | 121472–121516 连续；**45/45 top-level**；无 ClassNameForDebug / 短名 |
| 声明属性 | **7**：ActivationPoints(1932)、Availability(1933)、ActivationCost(1934)、SlotsAvailable(1935)、ExperienceBonus(1936)、Texture(1937)、IsNavalDeck(1938) |
| 属性组合 | 5 种：{AP,Avail}×34；{Cost,Slots,XP,Texture}×6；{Texture,IsNavalDeck}×1；{AP,Texture}×2；空×2 |
| 填充 | 36 / 34 / 6 / 6 / 6 / 9 / 1（共 98 次） |
| 入边 | 仅 TShowRoomDeckRuleManager #121517 的 5 张 map：23+11+2+7+2 = **45**；每个对象入度=1、无重复引用 |
| 出边 | **0** 条 ObjectReference；Texture 是 9 个 TransTableReference（313–321，全库仅本类用） |
| 共享 | **0**：45 对象 ↔ 45 map 项一对一；值重复但对象不共享（19 种不同内容，45 个对象） |
| 分布要点 | AP 15×23 / 10×12 / 5×1；Availability 0×4、10×5、15×4、20×10、30×7、40×4（均值 20）；Cost 13 对全 −1；Slot 14 对（2×5、3×1、4×8）；XP 11 对（1×9、2×2） |
| 语义一句话 | 预算 = 45 + Σ AP；卡费 = max(1/海 0, 基线 + Δ)；可用量 = Π(1 + Avail%/100)；槽 = 5 + Δ；XP = Δ 老兵；Naval 用 IsNavalDeck |

## 2. 45 个实例的全部分布（矩阵）

### 2.1 国家：23 个（ModifiersForCountry，id 121472–121494）

| 国家 key | modifier id | ActivationPoints | Availability 非海军各分区（%） | 9 键 Availability |
|---|---|---|---|---|
| US | #121472 | 15 | 10 | 8 项同值，海军 12=0 |
| UK | #121473 | 15 | 20 | 8 项同值，海军 12=0 |
| FR | #121474 | 15 | 20 | 8 项同值，海军 12=0 |
| RFA | #121475 | 15 | 20 | 8 项同值，海军 12=0 |
| CAN | #121476 | 15 | 40 | 8 项同值，海军 12=0 |
| DAN | #121477 | 15 | 40 | 8 项同值，海军 12=0 |
| SWE | #121478 | 15 | 30 | 8 项同值，海军 12=0 |
| NOR | #121479 | 15 | 40 | 8 项同值，海军 12=0 |
| URSS | #121489 | 15 | 10 | 8 项同值，海军 12=0 |
| RDA | #121488 | 15 | 20 | 8 项同值，海军 12=0 |
| POL | #121490 | 15 | 20 | 8 项同值，海军 12=0 |
| TCH | #121491 | 15 | 30 | 8 项同值，海军 12=0 |
| NK | #121493 | 15 | 40 | 8 项同值，海军 12=0 |
| ROK | #121482 | 15 | 30 | 8 项同值，海军 12=0 |
| CHI | #121492 | 15 | 30 | 8 项同值，海军 12=0 |
| JAP | #121481 | 15 | 30 | 8 项同值，海军 12=0 |
| ANZ | #121480 | 15 | 30 | 8 项同值，海军 12=0 |
| HOL | #121483 | 15 | 20 | 8 项同值，海军 12=0 |
| ISR | #121484 | 15 | 10 | 8 项同值，海军 12=0 |
| FIN | #121485 | 15 | 20 | 8 项同值，海军 12=0 |
| YUG | #121486 | 15 | 15 | 8 项同值，海军 12=0 |
| SA | #121487 | 15 | 30 | 8 项同值，海军 12=0 |
| ITA | #121494 | 15 | 15 | 8 项同值，海军 12=0 |

- **23 国 ActivationPoints 全部 = 15**；Availability 见上（CAN/DAN/NOR/NK 最高 40；US/URSS/ISR 最低 10；YUG/ITA 15）。
- 典型样本 US #121472 = `ActivationPoints=15` + `Availability={3:10,10:10,9:10,6:10,13:10,8:10,11:10,7:10,12:0}`。

### 2.2 联盟：11 个（ModifiersForCoalition，id 121495–121505）

| 联盟 key | modifier id | ActivationPoints | Availability 非海军各分区（%） | 9 键 Availability |
|---|---|---|---|---|
| EURO | #121495 | 10 | 0 | 8 项同值，海军 12=0 |
| SCAND | #121496 | 10 | 15 | 8 项同值，海军 12=0 |
| CMW | #121497 | 10 | 15 | 8 项同值，海军 12=0 |
| BLUEDRAG | #121498 | 10 | 20 | 8 项同值，海军 12=0 |
| REDDRAG | #121505 | 10 | 20 | 8 项同值，海军 12=0 |
| NSWP | #121504 | 10 | 10 | 8 项同值，海军 12=0 |
| LAND | #121499 | 10 | 20 | 8 项同值，海军 12=0 |
| NORAD | #121503 | 10 | 0 | 8 项同值，海军 12=0 |
| NLGR | #121500 | 10 | 10 | 8 项同值，海军 12=0 |
| FINPOL | #121501 | 10 | 0 | 8 项同值，海军 12=0 |
| YUGVAK | #121502 | 10 | 0 | 8 项同值，海军 12=0 |

- **11 联盟 ActivationPoints 全部 = 10**；Availability：BLUEDRAG/REDDRAG/LAND=20、SCAND/CMW=15、NSWP/NLGR=10、EURO/NORAD/FINPOL/YUGVAK=0。
- 没有 JUCHE（Serializer.Coalitions 有 12 个含 JUCHE）；**11 个 = TDeckConstraints 里出现的 11 个联盟**。

### 2.3 其余 11 个：2 阵营侧 + 7 特化 + 2 年代

| 轴 | key | modifier id | 属性 |
|---|---|---|---|
| Alliance | 0（BLUFOR） | #121506 | {}（空对象，0 属性） |
| Alliance | 1（REDFOR） | #121507 | {}（空对象，0 属性） |
| UnitType | `0xe36579765e` Motorized | #121510 | ActivationCost{10:−1, 8:−1, 6:−1}; SlotsAvailable{10:+2, 8:+2, 6:+2}; ExperienceBonus{10:+1, 8:+1, 6:+1}; Texture=315 |
| UnitType | `0xe36578b71765c` Armored | #121508 | ActivationCost{9:−1}; SlotsAvailable{9:+4}; ExperienceBonus{9:+2}; Texture=313 |
| UnitType | `0xe36579d7da` Support | #121513 | ActivationCost{13:−1, 3:−1}; SlotsAvailable{13:+4, 3:+4}; ExperienceBonus{13:+1}; Texture=318 |
| UnitType | `0x38d95e60b823` Marine | #121512 | ActivationCost{7:−1, 6:−1}; SlotsAvailable{7:+2, 12:+3, 6:+2}; ExperienceBonus{7:+1, 6:+1}; Texture=317 |
| UnitType | `0xe3657973cd48b` Mechanized | #121509 | ActivationCost{8:−1, 6:−1}; SlotsAvailable{8:+4, 6:+4}; ExperienceBonus{8:+2}; Texture=314 |
| UnitType | `0x38d95e68b70b` Airborne | #121511 | ActivationCost{6:−1, 11:−1, 7:−1}; SlotsAvailable{11:+4, 7:+4, 6:+4}; ExperienceBonus{6:+1, 11:+1, 7:+1}; Texture=316 |
| UnitType | `0x38d95e7524da` Naval | #121514 | IsNavalDeck=True; Texture=319 |
| UnitCategory | `0x38d94d2de241` 1980 and less | #121516 | ActivationPoints=10; Texture=321 |
| UnitCategory | `0x38d94d2de246` 1981 to 1985 | #121515 | ActivationPoints=5; Texture=320 |

**7 个特化 full 值**（key 顺序 = ModifiersForUnitType / TDeckAttributes.UnitTypeList 的顺序）：

- **Motorized** 0xe36579765e `#121510`：`ActivationCost{10:−1, 8:−1, 6:−1}`；`SlotsAvailable{10:+2, 8:+2, 6:+2}`；`ExperienceBonus{10:+1, 8:+1, 6:+1}`；`Texture=TRAN[315] LogicManagers`。
- **Armored** 0xe36578b71765c `#121508`：`ActivationCost{9:−1}`；`SlotsAvailable{9:+4}`；`ExperienceBonus{9:+2}`；`Texture=TRAN[313] Wargame2InGameHUDResource`。
- **Support** 0xe36579d7da `#121513`：`ActivationCost{13:−1, 3:−1}`；`SlotsAvailable{13:+4, 3:+4}`；`ExperienceBonus{13:+1}`；`Texture=TRAN[318] ShowRoomLogicManagerHandler`。
- **Marine** 0x38d95e60b823 `#121512`：`ActivationCost{7:−1, 6:−1}`；`SlotsAvailable{7:+2, 12:+3, 6:+2}`；`ExperienceBonus{7:+1, 6:+1}`；`Texture=TRAN[317] StrategicLogicManagerHandler`。
- **Mechanized** 0xe3657973cd48b `#121509`：`ActivationCost{8:−1, 6:−1}`；`SlotsAvailable{8:+4, 6:+4}`；`ExperienceBonus{8:+2}`；`Texture=TRAN[314] UIWargame2InGameAlertMessagesResource`。
- **Airborne** 0x38d95e68b70b `#121511`：`ActivationCost{6:−1, 11:−1, 7:−1}`；`SlotsAvailable{11:+4, 7:+4, 6:+4}`；`ExperienceBonus{6:+1, 11:+1, 7:+1}`；`Texture=TRAN[316] InGameLogicManagerHandler`。
- **Naval** 0x38d95e7524da `#121514`：`Texture=TRAN[319] ShowRoomTexture_IconRankTired`；`IsNavalDeck=True`；无其它属性。

- 特化顺序说明：map/UnitTypeList 顺序是 Motorized, Armored, Support, Marine, Mechanized, Airborne, Naval；对象 id 顺序是 Armored(121508)…Naval(121514)。**不要拿 id 顺序当 map 顺序**。
- 年代 2 个：`1981 to 1985` `#121515` = ActivationPoints 5 + Texture 320（ShowRoomTexture_IconRankRookie）；`1980 and less` `#121516` = ActivationPoints 10 + Texture 321（ShowRoomTexture_IconRankRookieTired）。map 顺序是 1980− 在前、1981–85 在后。
- 阵营侧 2 个是**空对象** #121506/#121507，但确实被 ModifiersForAlliance {0,1} 引用；key 是 `TWargameNationalite` 枚举（0=BLUFOR/1=REDFOR）。

### 2.4 填充、取值、内容重复

| 属性 | PROP | 声明类型 | 填充/45 | 取值集合 / 说明 |
|---|---|---|---|---|
| ActivationPoints | 1932 | Int32 | 36 | {15:23, 10:12, 5:1} |
| Availability | 1933 | MapList | 34 | 9 对；非海军 8 项同值 ∈ {0,10,15,20,30,40}，海军 0 |
| ActivationCost | 1934 | MapList | 6 | 13 对全 −1（6 个特化） |
| SlotsAvailable | 1935 | MapList | 6 | 14 对 ∈ {2,3,4}（6 个特化） |
| ExperienceBonus | 1936 | MapList | 6 | 11 对 ∈ {1,2}（6 个特化） |
| Texture | 1937 | TransTableReference | 9 | 9 个各不同：TRAN 313–321 |
| IsNavalDeck | 1938 | Bool | 1 | 仅 #121514=True |

- 属性组合 5 种：`{ActivationPoints,Availability}`×34、`{}`×2、`{ActivationCost,SlotsAvailable,ExperienceBonus,Texture}`×6、`{Texture,IsNavalDeck}`×1、`{ActivationPoints,Texture}`×2。
- 45 个对象按内容去重后 = **19** 种（多个国家/联盟内容相同但对象不同）；全部对象入度 1，无共享。
- Availability 的 key 顺序 34/34 完全一致：`[3,10,9,6,13,8,11,7,12]`；DefaultSlotMatrix 同序；**DefaultCostMatrix 是 `[3,13,6,9,10,8,11,7,12]`**（顺序不同，按 id 匹配）。

## 3. 七个声明属性（全部 key_fields）

| # | 属性 | 类型 | PROP id | 填充 | 一句话 |
|---|---|---|---|---|---|
| 1 | **ActivationPoints** | Int32 | 1932 | 36/45 (80%) | 牌组激活点预算的加法修正（不是总额、不是百分比）。 |
| 2 | **Availability** | MapList | 1933 | 34/45 (75.6%) | owner 牌组的可用量百分比加成（每工厂分区一项）。 |
| 3 | **ActivationCost** | MapList | 1934 | 6/45 (13.3%) | 各工厂分区每张卡的激活费加减量：cardCost = max(下限, DefaultCostMatrix[factory][槽位] + Σ ActivationCost)。 |
| 4 | **SlotsAvailable** | MapList | 1935 | 6/45 (13.3%) | 各工厂分区卡位数的加法修正：槽位数 = DefaultSlotMatrix[factory](全=5) + Σ SlotsAvailable。 |
| 5 | **ExperienceBonus** | MapList | 1936 | 6/45 (13.3%) | 各工厂分区单位的老兵/经验等级调整。 |
| 6 | **Texture** | TransTableReference | 1937 | 9/45 (20%) | 牌组加成的 [Bonus image] 外观资源（Toolkit Appearance 页的 Bonus image）。 |
| 7 | **IsNavalDeck** | Bool | 1938 | 1/45 (2.2%) | 海军专用牌组标记，只在 Naval 特化 #121514 上为 True。 |

### 3.1 `ActivationPoints` （Int32，36/45 (80%)）

- **含义**：牌组激活点预算的加法修正（不是总额、不是百分比）。总量 = TShowRoomDeckRuleManager.DefaultActivationPoints(45) + 所有适用修正器的 ActivationPoints 之和；国家、联盟、年代三轴原版只用这个字段。
- **典型值 / 全库**：23 国全部 15；11 联盟全部 10；1981 to 1985 #121515 = 5；1980 and less #121516 = 10；其余 9 个对象（2 Alliance + 7 UnitType）没有该属性（=+0）。全库：15×23、10×12、5×1。示例：US×All×All = 45+15=60；US×All×1980− = 45+15+10=70；US×All×1981–85 = 65；EURO×All×All = 45+10=55。
- **怎么改 / 坑**：改某国预算就改它自己的对象：US #121472.ActivationPoints 15→20（US 预算 60→65）；想给特化加点可新增该属性（rd_mod 实测 Armored #121508 设 36 → 81 点）。不要改 TDeckConstraints 期待加/减点（它不管分数）。All (no bonus) 无 key 无对象 → 0。值是点数可直接相加，负值合法但未测。

### 3.2 `Availability` （MapList，34/45 (75.6%)）

- **含义**：owner 牌组的可用量百分比加成（每工厂分区一项）。游戏 tooltip：'%1% availability for units of type %2'；Toolkit 公式 availabilityFactor = product(1 + Availability/100)，乘到单位每卡可部署量（MaxDeployableAmount，随 veterancy 变化）上，再舍入/封顶。只出现在 23 国 + 11 联盟修正器上。
- **典型值 / 全库**：34 个对象，每个固定 9 对 MapList，key 顺序在 34 个中完全一致：[3,10,9,6,13,8,11,7,12]；8 个非海军分区同值、海军(12)=0（34/34）。分布：0×4、10×5、15×4、20×10、30×7、40×4，均值 20。国家 40：CAN/DAN/NOR/NK；30：SWE/TCH/ROK/CHI/JAP/ANZ/SA；20：UK/FR/RFA/RDA/POL/HOL/FIN；15：YUG/ITA；10：US/URSS/ISR。联盟 20：BLUEDRAG/REDDRAG/LAND；15：SCAND/CMW；10：NSWP/NLGR；0：EURO/NORAD/FINPOL/YUGVAK。
- **怎么改 / 坑**：值是百分点不是倍率：写 10 = ×1.10，不是 ×10。改 US 就改 #121472.Availability 的 8 个非海军项（原版全同值，建议保持；12 恒 0）。只影响每卡可用数量，不是卡位（SlotsAvailable）、不是 MaxPacks、不是价格。8 项不同值/负值/缺 key 的行为未测。旧版 patch note 有把这种 0–40 的数值叫 'activation points bonus …%' 的写法，别与 ActivationPoints(5/10/15) 混。

### 3.3 `ActivationCost` （MapList，6/45 (13.3%)）

- **含义**：各工厂分区每张卡的激活费加减量：cardCost = max(下限, DefaultCostMatrix[factory][槽位] + Σ ActivationCost)。它只减/增造牌花多少激活点，不是单位局内 ProductionPrice。只由 6 个非 Naval 特化使用。
- **典型值 / 全库**：6 个特化，共 13 对，全部 −1：Armored {9:−1}；Mechanized {8:−1,6:−1}；Motorized {10:−1,8:−1,6:−1}；Airborne {6:−1,11:−1,7:−1}；Marine {7:−1,6:−1}；Support {13:−1,3:−1}。未列出的工厂=不调整(0)。
- **怎么改 / 坑**：key 是工厂 id（3/6/7/8/9/10/11/12/13），不是名字。负得再多也会夹住：陆战最低 1、海军最低 0（rd_mod 注 EXE BEABD0..BEABEA，并用 −2 实测把费用压成 1 成功）。例 Armored 坦克九价 [1,2,2,2,3,1,1,1,1] → [1,1,1,1,2,1,1,1,1]。正数（涨价）原版无样本，未测。

### 3.4 `SlotsAvailable` （MapList，6/45 (13.3%)）

- **含义**：各工厂分区卡位数的加法修正：槽位数 = DefaultSlotMatrix[factory](全=5) + Σ SlotsAvailable。Toolkit：'Slot bonuses expose existing cost-list entries. They do not create more entries.' —— 推断：DefaultCostMatrix 每分区已有 9 项价格（默认只开放前 5 个槽），+4 恰好把 5→9 全用上；9=5+4 与价格向量长度正好吻合，但引擎内部如何 expose 未反编译。
- **典型值 / 全库**：6 个非 Naval 特化，共 14 对，值 2/3/4：Armored {9:+4}→9 坦克槽；Mechanized {8:+4,6:+4}→各 9；Motorized {10:+2,8:+2,6:+2}→各 7；Airborne {11:+4,7:+4,6:+4}→各 9；Marine {7:+2,12:+3,6:+2}→空 7 / 海 8 / 步 7；Support {13:+4,3:+4}→各 9。值分布 2×5、3×1、4×8。
- **怎么改 / 坑**：值是增量不是总数：+4 = 5+4=9。原版最大到 9（正好 = DefaultCostMatrix 的 9 项）；再往上（+5 → 10）会超出价格向量，未测，预计被夹/忽略。rd_mod 把 Armored 的 SlotsAvailable 改成 9 个分区全 +4，实机九栏各 6 张、每栏 9 格、54/81 点，是直接证据。新增分区就 append [factoryId, delta]；缺 key=0（其余分区仍 5 槽）；不要写成名字/浮点。

### 3.5 `ExperienceBonus` （MapList，6/45 (13.3%)）

- **含义**：各工厂分区单位的老兵/经验等级调整。Toolkit：'Available veterancy adjustment'；游戏 tooltip：'%1 XP for units of type %2'。只出现在 6 个非 Naval 特化上。
- **典型值 / 全库**：6 个特化，共 11 对，值只有 1 或 2：Armored {9:+2}；Mechanized {8:+2}；Motorized {10:+1,8:+1,6:+1}；Airborne {6:+1,11:+1,7:+1}；Marine {7:+1,6:+1}；Support {13:+1}。值分布 1×9、2×2。
- **怎么改 / 坑**：这是牌组建牌层的经验/老兵等级加成，不是战斗内经验、不是经验倍率；别与 TModernWarfareExperienceModuleDescriptor、TShowRoomNdfDeckPack.ExperienceLevel(1–4)、TShowRoomDeckSerializer.MaxExperienceLevel(5) 混。数值 1/2 很小；确切是‘初始老兵等级’还是‘可解锁老兵等级’，未在本仓实测（社区说装甲坦克 +2 XP）。缺 key=0；原版只给非 Naval 特化。

### 3.6 `Texture` （TransTableReference，9/45 (20%)）

- **含义**：牌组加成的 [Bonus image] 外观资源（Toolkit Appearance 页的 Bonus image）。它是转表引用，不是 ObjectReference，也没有玩法数值。9 个对象有，两两不同（转表索引 313–321）；全库只有本类引用这 9 个 TRAN 项。
- **典型值 / 全库**：Armored→313 Wargame2InGameHUDResource；Mechanized→314 UIWargame2InGameAlertMessagesResource；Motorized→315 LogicManagers；Airborne→316 InGameLogicManagerHandler；Marine→317 StrategicLogicManagerHandler；Support→318 ShowRoomLogicManagerHandler；Naval→319 ShowRoomTexture_IconRankTired；1981–85→320 ShowRoomTexture_IconRankRookie；1980−→321 ShowRoomTexture_IconRankRookieTired。
- **怎么改 / 坑**：纯外观（Toolkit：Appearance/Flags 不改数值）。换图标用 Toolkit 的 Appearance→Bonus image 或改转表索引；不要填单位贴图/模型路径。前 6 个名字像 UI 管理器、后 3 个像等级图标，名字不可靠；Texture 还是本类唯一一个与别类重名的字段（TGfxDescriptorPath 等 5 个类也有 Texture），别跨类套类型/含义。

### 3.7 `IsNavalDeck` （Bool，1/45 (2.2%)）

- **含义**：海军专用牌组标记，只在 Naval 特化 #121514 上为 True。游戏 tooltip：'Naval maps can be played with this deck'。Toolkit：'Naval deck (IsNavalDeck) resets the running budget to zero and applies naval slots.' —— 它不是普通加成包，而是把整副牌切成海军制（预算清零、只开海军槽）。
- **典型值 / 全库**：仅 #121514（hash 62506243794138，Naval）= True；其余 44 个没有此属性（=False）。#121514 只有 Texture=319 + IsNavalDeck=True，没有别的数值。
- **怎么改 / 坑**：别把它加到国家/联盟/年代或普通特化上（后果未测）。想让某特化变海军制就改它对应 UnitType 修正器（原版只有 Naval）。Bool，缺失=False。它还要配合 TDeckConstraints 的唯一 Naval 行（#121539 DC_ALL_NB×Naval×All）才会在组牌器出现；Naval token 没有任何单位带。

> **Tooltip 旁证（游戏自带 en .dic）**：`.dic` 里直接能查到与字段一一对应的 tooltip 串，如 ActivationPoints `+ %1 activation points`、Availability `%1% availability for units of type %2`、ActivationCost `All units of type %2 cost %1 activation points.`、SlotsAvailable `%1 slots available for unit type %2`、ExperienceBonus `%1 XP for units of type %2`、IsNavalDeck `Naval maps can be played with this deck`。这些 hash 在 `everything.ndfbin` 的数值里 0 命中（不是对象/枚举引用），只能当措辞旁证；完整 hash 列表在 JSON `tooltips_localisation`。

## 4. 公式、基线与派生结果

Toolkit `parameters/decks.md` 给出的计算（`sum` 指所有适用修正器；同一时刻各轴只命中一个 key）：

```text
budget            = DefaultActivationPoints(45) + Σ ActivationPoints
cardCost[f][slot] = max(minimumCost, DefaultCostMatrix[f][slot] + Σ ActivationCost[f])   # minimumCost: 陆战 1，海军(12) 0
availability      = product(1 + Availability[f] / 100)                                  # 百分比乘数，逐项乘
slots[f]          = DefaultSlotMatrix[f] (=5) + Σ SlotsAvailable[f]
```

Manager #121517 的基线（不属本类，但不算它算不出结果）：

- `DefaultActivationPoints = 45`
- `DefaultSlotMatrix`：9 分区全部 5；key 顺序 `3,10,9,6,13,8,11,7,12`。
- `DefaultCostMatrix`：每分区 9 项（默认只开前 5 个槽；slot 加成只是把已有项 expose 出来）：

| Factory | 分区 | DefaultCostMatrix（槽 1–9） | DefaultSlotMatrix |
|---|---|---|---|
| 3 | 後勤 LOG | [1, 2, 2, 2, 3, 1, 1, 1, 1] | 5 |
| 6 | 步兵 INF | [1, 2, 2, 2, 3, 1, 1, 1, 1] | 5 |
| 13 | 支援 SUP | [1, 2, 2, 2, 3, 1, 1, 1, 1] | 5 |
| 9 | 坦克 TNK | [1, 2, 2, 2, 3, 1, 1, 1, 1] | 5 |
| 10 | 偵察 REC | [1, 2, 2, 2, 3, 1, 1, 1, 1] | 5 |
| 8 | 車輛 VHC | [1, 2, 2, 2, 3, 1, 1, 1, 1] | 5 |
| 11 | 直升機 HEL | [1, 2, 2, 3, 3, 1, 1, 1, 1] | 5 |
| 7 | 空軍 AIR | [1, 2, 3, 4, 5, 1, 1, 1, 1] | 5 |
| 12 | 海軍 NAV | [0, 0, 0, 0, 0, 0, 0, 0, 0] | 5 |

**把 6 个特化的修正套上去（受影响分区；未列出的分区保持默认 5 槽、原价、XP 0）**：

| 特化 / modifier | Factory | 基础 9 价 | ΔCost | 生效 9 价（已夹） | 基础槽 | ΔSlot | 槽合计 | ΔXP |
|---|---|---|---|---|---|---|---|---|
| Armored #121508 | 9 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 4 | 9 | 2 |
| Mechanized #121509 | 6 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 4 | 9 | 0 |
| Mechanized #121509 | 8 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 4 | 9 | 2 |
| Motorized #121510 | 6 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 2 | 7 | 1 |
| Motorized #121510 | 8 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 2 | 7 | 1 |
| Motorized #121510 | 10 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 2 | 7 | 1 |
| Airborne #121511 | 6 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 4 | 9 | 1 |
| Airborne #121511 | 7 | [1, 2, 3, 4, 5, 1, 1, 1, 1] | -1 | [1, 1, 2, 3, 4, 1, 1, 1, 1] | 5 | 4 | 9 | 1 |
| Airborne #121511 | 11 | [1, 2, 2, 3, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 2, 2, 1, 1, 1, 1] | 5 | 4 | 9 | 1 |
| Marine #121512 | 6 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 2 | 7 | 1 |
| Marine #121512 | 7 | [1, 2, 3, 4, 5, 1, 1, 1, 1] | -1 | [1, 1, 2, 3, 4, 1, 1, 1, 1] | 5 | 2 | 7 | 1 |
| Marine #121512 | 12 | [0, 0, 0, 0, 0, 0, 0, 0, 0] | 0 | [0, 0, 0, 0, 0, 0, 0, 0, 0] | 5 | 3 | 8 | 0 |
| Support #121513 | 3 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 4 | 9 | 0 |
| Support #121513 | 13 | [1, 2, 2, 2, 3, 1, 1, 1, 1] | -1 | [1, 1, 1, 1, 2, 1, 1, 1, 1] | 5 | 4 | 9 | 1 |

> 这些 `costs_after` 是按 Toolkit 公式 + manager 基线算的（本轮未逐槽实机）。其中 `DefaultCostMatrix` 的 9 项很关键：`[1,2,2,2,3,1,1,1,1]` 的第 6–9 项全是 1，`[1,2,3,4,5,1,1,1,1]` 的第 6–9 项也全是 1；所以 +4 槽后多出来的槽位都有价可查。

**预算实例（按 Toolkit 公式推算、未实机；组合合法性来自 TDeckConstraints；`All` 在特化/年代轴均指 All (no bonus)）**：

| 组合 | 算式 | 预算 |
|---|---|---|
| US × All(no bonus) × All | 45 + 15(US) | **60** |
| US × All × 1980 and less | 45 + 15(US) + 10(1980−) | **70** |
| US × All × 1981 to 1985 | 45 + 15(US) + 5(1981–85) | **65** |
| US × Armored × All | 45 + 15(US) + 0(Armored 无 AP) | **60** |
| EURO × All × All | 45 + 10(EURO) | **55** |
| US × Armored × 1980 and less | 45 + 15 + 0 + 10 | **70** |
| US × Armored × 1981 to 1985 | 45 + 15 + 0 + 5 | **65** |
| New deck（rd_mod，蓝方；无 owner 修正器）× Armored | 45 + 0 + 36(rd_mod 给 Armored 加的 AP) | **81**（实机 54/81） |

> Toolkit 公式 + rd_mod 旁证：SAHOL 新联盟（克隆 NLGR 的 modifier，AP=10）实机显示 **55 点**；rd_mod 给 Armored 加 ActivationPoints=36 后实机 81 点，九类各 9 槽（SlotsAvailable 全分区 +4）、费用 1/张（ActivationCost 陆战 −2）—— 证明 `ActivationPoints` 在特化上也能读、`SlotsAvailable`/`ActivationCost` 的加法模型与夹取方向。

## 5. 引用、共享与对象图

- **入边（全库对象属性递归扫描）**：45 条，全部来自 `TShowRoomDeckRuleManager #121517`：ModifiersForCountry 23、ModifiersForCoalition 11、ModifiersForAlliance 2、ModifiersForUnitType 7、ModifiersForUnitCategory 2。45 个目标互不重复、每个入度 1；manager 是 top-level、自身 0 入边（按顶层单例读取，推测）。
- **出边**：0 条 ObjectReference。Texture 是 `TransTableReference`，9 个 trans 索引 313–321 在**全库**只被本类一个对象各引用一次（其它类/对象 0 次）。
- **共享**：原版 **0 共享**。45 个对象内容去重后 19 种，但对象一一对应 map key；改某国/某联盟不影响别人。新增 key 时如果复用 donor 对象就制造了共享（country_probe.py 用克隆，不共享）。
- **top-level**：45/45 都是 top-level（`top_objects` 含全部 45 个）；没有 ClassNameForDebug / _ShortDatabaseName；只能通过 manager map 或 id 找。
- **不在 unit 图**：T-34 #19914 / company 链 0 边；`/unit` 页面不会显示。也不指向 TDeckConstraints / TWargameNationDeck / TShowRoomNdfDeck / TDeckAttributes / Serializer。
- **与 TDeckConstraints 的关系**：只共享 key 词表（country/coalition 串、7 UnitType + 2 Category hash），无对象指针。合法性在 672 行的 ValidCombinations，奖励在本类 45 个 map 项；同一 key 在两边独立存在或缺失都可能。
- **RTTI / EXE**：`re_rtti.txt` L8149/L8155/L8157/L8159 显示 5 张 map 是 `TFastHashMap<TFastToken|TLocalisationToken|W4Type<TWargameNationalite>, refptr<TDeckRulesModifier>>`，L8170 有类 RTTI，L8194–8197 是对应属性 trait；EXE rdata 0x19bc040 起有 6 个字段名并被 0xbf12eb… 的连续 push 引用（类属性注册段，紧邻 ValidCombinations 的 0xbf13ab）。未反编译玩法算法。

## 6. 怎么用 / 怎么改

① 入口：manager #121517 的 5 张 ModifiersFor* 就是 45 个对象的索引。对象本身全是 top-level、没有 ClassNameForDebug/短名，只能靠 id 或 `core/ndf_explore.py class-objs TDeckRulesModifier` 定位；按 key 查：国家串（US…）、联盟串（EURO…）、UnitType hash（Armored=4000399303472732…）、Category hash（1981–85=62505953911366；1980−=62505953911361）。② 改预算：改对应对象的 ActivationPoints（US #121472 15→20 ⇒ 60→65）；或改 manager.DefaultActivationPoints(45) / DefaultCostMatrix / DefaultSlotMatrix 的基线。可以给特化补 ActivationPoints（rd_mod：Armored #121508 加 36 ⇒ 81 点，实机 54/81）。③ 改可用量：改国家/联盟对象的 Availability 8 个非海军项（百分点；建议保持 12=0）。④ 改特化的卡位/费用/经验：改 6 个非 Naval UnitType 对象的对应 MapList，按 factory id 匹配（缺 key=0；槽位原版最大 9 = 5+4，DefaultCostMatrix 每分区恰 9 项；费用夹到陆 1 / 海 0）。⑤ 海军：Naval #121514 用 IsNavalDeck=True，不是普通数值包。⑥ 新增国家/联盟：克隆 donor 修正器（country_probe.py 为 SAHOL 克隆 NLGR #121500）、append [key, ref] 到 manager 对应 MapList，同时补 TDeckConstraints 行与 TDeckAttributes / Serializer 等；不要直接复用一个原对象（共享会连带改动 donor）。⑦ 工具路线：WGRD Mod Toolkit 的 Decks 页 → 选条目 → Activation points / Costs / Slots / Veterancy / Unit availability / Appearance。⑧ 改完回读：45 个对象、45 条 map 引用、每个入度 1、无悬空。本轮只写 %TEMP% 只读脚本，没有修改数据。

### 6.1 读法 / 编辑配方

| 想做什么 | 改哪里（具体 id） | 不要做什么 |
|---|---|---|
| US 预算 +5 | 改 #121472.ActivationPoints 15→20（US 预算 60→65）；整个国家只影响 US | 别改 TDeckConstraints；别把 15 当总额 |
| 1980− 年代再 +5 | 改 #121516.ActivationPoints 10→15（US×All×1980− 70→75） | 别改 #121515（那是 1981–85=5） |
| 某特化加预算 | 给该特化对象新增 ActivationPoints（rd_mod：Armored #121508 = 36 → 81 点） | 原版 7 个特化都没有该字段；别以为不能加 |
| 提高 US 可用量 | 改 #121472.Availability 的 8 个非海军项（10→20 ⇒ ×1.10→×1.20；12 保持 0） | 别写 1.1（按公式仅 ×1.011；要 +10% 写 10）；别动 12 海军；别跟卡位混 |
| 装甲坦克更多槽 | 改 #121508.SlotsAvailable {9:+4}（5→9 槽）；费用 −1 使前 5 槽 [1,1,1,1,2] | 别把 +4 当总数；+5 超过 9 项价格向量；缺 key=0 |
| 改陆战队/机械化等 | 按 §2.3/§4 的 key 改对应对象；例如 Marine #121512 的 slots {7:+2,12:+3,6:+2} | 不要照抄 Armored 的 map；每个特化分区不同 |
| 改海军特化 | #121514.IsNavalDeck=True（原版已是）；不要给它加数值字段来当普通加成 | 它没有 AP/槽/费/XP 数值；预算是清零逻辑（Toolkit） |
| 换加成图标 | Toolkit Appearance→Bonus image；或改 Texture 的 TRAN 索引 313–321 | Texture 不是 ObjectReference；别填单位贴图；无玩法效果 |
| 新联盟（SAHOL 模式） | clone NLGR #121500 → append ["SAHOL", ref] 到 ModifiersForCoalition；再克隆 16 行 TDeckConstraints + Map*/Serializer | 只加 TDeckConstraints 不够；复用 donor 对象会共享；用 0 行的 JUCHE 当模板 |
| 全阵营侧加成（待测） | ModifiersForAlliance 的 #121506/#121507 现在空；加字段是否给 BLUFOR/REDFOR 全体，见 DRM-06 | 未测前别在生产改动里依赖 |
| 工具路线 | WGRD Mod Toolkit → Decks → 选条目 → Activation points / Costs / Slots / Veterancy / Unit availability / Appearance | Toolkit 的 Appearance 不改数值；Unit availability 是 Availability 百分比 |

## 7. 坑（按危险度）

1. 不是合法性表：TDeckRulesModifier 只给奖励数值，不给「能不能选」。组合合法性在 TDeckConstraints 白名单，两者没有对象指针、必须分别维护；有 modifier 没合法行（或反过来）时奖励可能根本用不上（运行时行为待测）。
2. 基线在 manager，不在本类：DefaultActivationPoints=45、DefaultSlotMatrix（9 分区全 5）、DefaultCostMatrix（9 分区各 9 项）都在 #121517；本类字段只是增量。预算=45+Σ ActivationPoints，不是把某个 ActivationPoints 当成总额。
3. ActivationPoints 是点数不是百分比：23 国 15、11 联盟 10、1980− 10、1981–85 5。旧 patch note 有把 0–40 的可用量加成也写成 'activation points bonus …%' 的历史措辞，别与这些 5/10/15 混。
4. Availability 是百分比不是点：写 10 表示 ×1.10（不是 +10 个激活点，也不是 ×10）；乘数按 product 叠，两次 +20% 是 1.44 不是 1.4。只出现在国家/联盟修正器（34 个），8 个非海军分区同值，海军(12)=0。
5. Availability 不是卡位/不是 MaxPacks：它乘的是单位每卡可部署量（MaxDeployableAmount，随 veterancy 下降）；卡位是 SlotsAvailable，单卡数量上限是 TUniteAuSolDescriptor.MaxPacks，单位局内价格是 ProductionPrice。三者别混。
6. ExperienceBonus 不是战斗经验/不是倍率：Toolkit 只写 Available veterancy adjustment，.dic tooltip '%1 XP for units of type %2'；别去改 TModernWarfareExperienceModuleDescriptor；与预置牌组 TShowRoomNdfDeckPack.ExperienceLevel(1–4) 无关。
7. ActivationCost 不是 ProductionPrice：它改的是组牌时的激活点花费。下限：陆战 1、海军 0（rd_mod 注 EXE BEABD0..BEABEA，并用 −2 折扣实测），再减也压不到 0/负；baseCost 每槽不同（空军 [1,2,3,4,5]，陆战多数 [1,2,2,2,3]，直升机 [1,2,2,3,3]），不是每槽同价。
8. SlotsAvailable 是增量不是总数：base=5，+4=9。DefaultCostMatrix 每分区已有 9 项价格，Toolkit 明说 slot 加成只 expose 已有项、不 create 新项；原版最高正好到 9。不要随手 +5 或更大；负值未测。
9. MapList 的 key 是工厂 id 不是名字：分区 3=后勤、6=步兵、13=支援、9=坦克、10=侦察、8=车辆、11=直升机、7=空军、12=海军。缺 key=不调整（0），不是把该项归零/删槽；六个特化的稀疏 map 都证明（没列出的分区仍 5 槽、原价）。
10. MapList 的顺序不统一：Availability 的 key 顺序是 [3,10,9,6,13,8,11,7,12]，DefaultSlotMatrix 同；DefaultCostMatrix 是 [3,13,6,9,10,8,11,7,12]。不要按位置配对，永远按 factory id 查。
11. 45 个对象没有共享：45 条 map 引用、45 个对象、每个入度=1。改哪个影响哪个 key；不要按 TTypeUnit 那种深共享经验来。反过来说，新增国家/联盟若直接复用 donor 对象就会人为共享（同时改 donor）；country_probe.py 的做法是 clone。
12. 45 个全是 top-level、无 ClassNameForDebug / 短名：无法按调试名找，/unit 也没有入口。只能由 manager 的 key 查 id；`core/ndf_explore.py` 的 class-objs 只能列出匿名 id。
13. Texture 是转表引用（TransTableReference），不是 ObjectReference、不是单位贴图；9 个 trans 索引 313–321 各自只被本类一个对象引用。纯外观（Toolkit 说 Appearance 不改数值）。它的名字（Wargame2InGameHUDResource… / IconRankRookieTired）与语义不一致，别从名字推断。
14. Texture 字段名在 5 个别类也出现（TGfxDescriptorPath / TGfxDescriptorPathZonePortee / TModernWarfareExperienceLevelDescriptor / TStrategicMapEventPopupDescriptor / TTFSCommand_UISymbol）；本类的另外 6 个字段名唯一。别跨类借用字段定义。
15. Naval #121514 结构特殊：只有 {Texture, IsNavalDeck=True}，没有 ActivationPoints/ActivationCost/Slots/XP/Availability。Toolkit 说 IsNavalDeck 会把 running budget 清零并套用海军槽；游戏 tooltip 说可打海军地图；社区说只用 Fleet 页/海军地图。不要把它当普通点数包，也不要在它上面找数值。
16. ModifiersForAlliance 的 2 个对象是零属性空对象（#121506 key 0、#121507 key 1，RTTI 为 TWargameNationalite 枚举 = BLUFOR/REDFOR）；它们不是垃圾、确实被 map 引用。原版不加任何东西；如果往这里加字段会不会成为「全阵营侧」加成，未知。
17. All (no bonus) 两个轴都没有 modifier：没有 key、没有对象（但 TDeckConstraints 有 35 个 owner 的 All 行，可选、只是无奖励）。1986 and later 也没有 ModifiersForUnitCategory key（虽然 Serializer.Categories / 单位 Filters[2] 有它），且 TDeckConstraints 0 行。不要为 All / 1986+ 自造「默认修正器」。
18. ActivationPoints 也可以放在特化上：原版 7 个 UnitType 都没这个字段，但 rd_mod 给 Armored 加了 36 并实机看到 81 点。别以为只有 country/coalition/era 能用；同理不要把「字段缺失」当只读。
19. schema 不校验：7 个字段全是普通 Int32 / MapList / Bool / TransTableReference，允许负值、重复 key、未知 factory id、超过 9 的槽位等。原版样本只有小集合值（AP 5/10/15、Availability 0/10/15/20/30/40、cost −1、slot 2/3/4、xp 1/2）；手改越界/重复 key 的引擎行为未测。
20. 不要在同一份数据里把这 45 个对象和 TDeckConstraints 词表一起「顺手」改成 4 档年代/加 JUCHE：本类只有 1980− / 1981–85 两个 key，ModifiersForCoalition 无 JUCHE；新增要一整套同步（详见 TDeckConstraints 档）。
21. T-34 等 unit 页面不出现本类：它不在 Modules / Company 链；不要尝试给单位挂 TDeckRulesModifier。要编辑走 manager；本仓 /unit 编辑器目前没有针对 deck 规则的表单（未实现）。

## 8. 证据（数字如何得到）

- 数据基准：data/ndf/everything.ndfbin，1,578,004 B，SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8；375 类 / 126,019 对象 / 30,362 字符串 / 1,996 声明属性。本轮只读用 core/ndf.py 重算：TDeckRulesModifier = 45 个，class index 355，id 121472–121516 连续；45/45 在 top_objects（top=True）；无 ClassNameForDebug / _ShortDatabaseName；0 个未声明属性。
- 声明属性 7 个（PROP id 1932–1938，按声明顺序）：ActivationPoints(1932, Int32)、Availability(1933, MapList)、ActivationCost(1934, MapList)、SlotsAvailable(1935, MapList)、ExperienceBonus(1936, MapList)、Texture(1937, TransTableReference)、IsNavalDeck(1938, Bool)。填充 36 / 34 / 6 / 6 / 6 / 9 / 1（共 98 次）。
- 属性组合只有 5 种：{ActivationPoints, Availability} × 34（23 国 + 11 联盟）；{ActivationCost, SlotsAvailable, ExperienceBonus, Texture} × 6（6 个非 Naval 特化）；{Texture, IsNavalDeck} × 1（Naval）；{ActivationPoints, Texture} × 2（两个受限年代）；空对象 × 2（2 个 Alliance）。没有第 6 种。
- 引用（全库对象属性递归 List/MapList/Map 扫描）：入边恰 45 条，全部来自 TShowRoomDeckRuleManager #121517 的 5 张 MapList：ModifiersForCountry 23 + ModifiersForCoalition 11 + ModifiersForAlliance 2 + ModifiersForUnitType 7 + ModifiersForUnitCategory 2 = 45；45 个目标互不重复、每个入度=1；其它类/字段=0。出边 ObjectReference=0（Texture 是 TransTableReference，不是对象引用）。manager 0 入边、top-level。
- ID 分组与顺序：country 23 = 121472–121494（US, UK, FR, RFA, CAN, DAN, SWE, NOR, URSS, RDA, POL, TCH, NK, ROK, CHI, JAP, ANZ, HOL, ISR, FIN, YUG, SA, ITA）；coalition 11 = 121495–121505（EURO, SCAND, CMW, BLUEDRAG, REDDRAG, NSWP, LAND, NORAD, NLGR, FINPOL, YUGVAK）；alliance 2 = 121506(0), 121507(1)；UnitType 7 = 121508–121514（Armored, Mechanized, Motorized, Airborne, Marine, Support, Naval）；UnitCategory 2 = 121515(1981–85), 121516(1980−)。连续块与 5 张 map 的分组完全吻合。
- ActivationPoints：36 个 = 23 国全 15 + 11 联盟全 10 + #121515(1981–85)=5 + #121516(1980−)=10；分布 15×23、10×12、5×1。其余 9 个（2 Alliance + 7 UnitType）没有该属性。
- Availability：34 个对象（23 国 + 11 联盟）。每个 9 对 MapList，key 顺序在 34 个中完全一致 [3,10,9,6,13,8,11,7,12]；每个对象的 8 个非海军分区同值、海军 12=0（34/34）。分布：0×4、10×5、15×4、20×10、30×7、40×4（均值 20）。国家：40 = CAN/DAN/NOR/NK；30 = SWE/TCH/ROK/CHI/JAP/ANZ/SA；20 = UK/FR/RFA/RDA/POL/HOL/FIN；15 = YUG/ITA；10 = US/URSS/ISR。联盟：20 = BLUEDRAG/REDDRAG/LAND；15 = SCAND/CMW；10 = NSWP/NLGR；0 = EURO/NORAD/FINPOL/YUGVAK。
- UnitType 7 个：6 个非 Naval 都是 4 属性 {ActivationCost, SlotsAvailable, ExperienceBonus, Texture}；Naval #121514 是 {Texture, IsNavalDeck=True}。#121508 Armored: cost{9:−1}, slots{9:+4}, xp{9:+2}, texture 313；#121509 Mechanized: cost{8:−1,6:−1}, slots{8:+4,6:+4}, xp{8:+2}, texture 314；#121510 Motorized: cost{10:−1,8:−1,6:−1}, slots{10:+2,8:+2,6:+2}, xp{10:+1,8:+1,6:+1}, texture 315；#121511 Airborne: cost{6:−1,11:−1,7:−1}, slots{11:+4,7:+4,6:+4}, xp{6:+1,11:+1,7:+1}, texture 316；#121512 Marine: cost{7:−1,6:−1}, slots{7:+2,12:+3,6:+2}, xp{7:+1,6:+1}, texture 317；#121513 Support: cost{13:−1,3:−1}, slots{13:+4,3:+4}, xp{13:+1}, texture 318。合计 cost 13 对（全 −1）、slots 14 对（2×5、3×1、4×8）、xp 11 对（1×9、2×2）。
- Texture 9 个（9/45）：313 Wargame2InGameHUDResource (#121508)、314 UIWargame2InGameAlertMessagesResource (#121509)、315 LogicManagers (#121510)、316 InGameLogicManagerHandler (#121511)、317 StrategicLogicManagerHandler (#121512)、318 ShowRoomLogicManagerHandler (#121513)、319 ShowRoomTexture_IconRankTired (#121514)、320 ShowRoomTexture_IconRankRookie (#121515)、321 ShowRoomTexture_IconRankRookieTired (#121516)。全库扫描：9 个 trans 索引各自只被本类一个对象引用，没有其它类/对象引用（0 次）。
- Manager #121517 基线：DefaultActivationPoints=45（UInt32）；DefaultSlotMatrix 9 分区全=5（key 顺序 3,10,9,6,13,8,11,7,12）；DefaultCostMatrix 9 分区各 9 个 int（key 顺序 3,13,6,9,10,8,11,7,12）：3/6/9/10/13/8 = [1,2,2,2,3,1,1,1,1]；11(HEL) = [1,2,2,3,3,1,1,1,1]；7(AIR) = [1,2,3,4,5,1,1,1,1]；12(NAV) = 全 0。
- key 解码（schema_audit.load_dic_index(us)：325 个 .dic / 11,992 keys）：UnitType 976660035166 Motorized、4000399303472732 Armored、976660060122 Support、62506242455587 Marine、4000399501350027 Mechanized、62506242979595 Airborne、62506243794138 Naval；UnitCategory 62505953911361 '1980 and less'、62505953911366 '1981 to 1985'。UnitType 的 map 顺序与 TDeckAttributes.UnitTypeList 一致（Motorized, Armored, Support, Marine, Mechanized, Airborne, Naval）；UnitCategory 顺序为 1980− 在前、1981–85 在后。
- 游戏自带 en .dic 的 tooltip 串（措辞与字段一一对应）：'+ %1 activation points' (#4000380194435934) → ActivationPoints；'%1%% availability for units of type %2' (#4000380194437131) → Availability；'All units of type %2 cost %1 activation points.' (#256024332443899779) → ActivationCost；'%1 slots available for unit type %2' (#256025498465392478) → SlotsAvailable；'%1 XP for units of type %2' (#62505940539546) → ExperienceBonus；'Naval maps can be played with this deck' (#256025143170102101) → IsNavalDeck（按措辞推断）。注意：这些 hash 在 everything.ndfbin 全部标量/LocalisationHash 值里 0 命中，所以不是引用边，只能作措辞/机制旁证（可能由 UI 代码或别的 NDF 使用）。另发现 #577365210 'the more experienced, the more efficient in combat, but the less availability per slot.' 说明老兵越高每槽可用量越少。
- Toolkit（社区维护）parameters/decks.md L18–53：逐字段说明（DefaultActivationPoints=起始预算、ActivationPoints=预算调整、ActivationCost=每分区卡费调整、SlotsAvailable=每分区卡位调整、ExperienceBonus=可用老兵调整、Availability=可用量百分比调整、IsNavalDeck=Naval deck）；并给公式 budget = baseBudget + sum(pointAdjustments)、cardCost = max(minimumCost, baseCost + sum(costAdjustments))、availabilityFactor = product(1 + availabilityAdjustment/100)、最低卡费陆 1 海 0、两次 +20% 乘成 1.44、slot 加成只 expose 已有价格项、Naval deck 预算清零并套用海军槽。
- Toolkit guides/decks.md L12–30 + tutorials/decks/{availability,specialization,era,artwork}.mdx：Baseline=起始点数/费用/卡位；Specialization=牌型加成；Era category=年份上限+加成；Alliance lists the countries offered by a side；Inspector tabs = Costs/Slots/Veterancy/Availability；Appearance=bonus image；Unrestricted 忽略年份/加成（与无 key 的 All (no bonus) 一致）。截图 screenshots/decks/specialization-general.png 显示 Armored 的 Activation points = 0 并列出 tabs；bonus-image-preview.png 显示 Appearance→Bonus image（Texture）。
- rd_mod 实机旁证（DECK_AND_FACTIONS.md L37–59）：SAHOL 新联盟从 NLGR 复制 16 条 ValidCombinations + 克隆 TDeckRulesModifier 后，实机新联盟牌组显示 55 点 = 45+10（联盟修正），保存、退出重开、进 Mud Fight 都成功。
- rd_mod 实机/反汇编旁证（deck_rules.py L13–49、deck_layout.py L90–107）：只改 Armored 的 TDeckRulesModifier（#121508）：ActivationPoints 设 36（→45+36=81 点）、SlotsAvailable 把 9 个分区全设 +4（→5+4=9 槽）、ActivationCost 陆战设 −2（把 5 个基础费用压成 1）、保留 ExperienceBonus；实机新建 Armored 牌组九栏各 6 张、54/81 点，退出重开仍保留、能进 Mud Fight 并部署。注释记 'EXE BEABD0..BEABEA 最低夹到 1（海 0）'。
- RTTI（re_rtti.txt）：L8149 / L8155 是 TFastHashMap<TFastToken,...>→refptr<TDeckRulesModifier>；L8157 是 TFastHashMap<W4Type<TWargameNationalite>,...>；L8159 是 TFastHashMap<TLocalisationToken,...>；L8170 是 TDeckRulesModifier 类 RTTI；L8194–8197 是这些 map 在 TShowRoomDeckRuleManager 的属性 trait。证原生消费这些 map。
- EXE 只读字符串：data/orig/WarGame3.exe.orig 的 rdata 0x19bc040 起连续存着 ActivationCost, SlotsAvailable, ExperienceBonus, ActivationPoints, Availability, IsNavalDeck 六个字段名（旁边还有 TDeckConstraints / TShowRoomDeckRuleManager 的字段名块）；各被一条 push 指令引用（0xbf12eb、0xbf1304、0xbf131d、0xbf1336、0xbf134f、0xbf1381；与 ValidCombinations 的 0xbf13ab 同段，像类属性注册）。TDeckRulesModifier 字符串在 0x19bbff4。未继续反编译玩法算法。
- 交叉核对：data/reports/schema_reference.json 的 TDeckRulesModifier 条目（objects 45； props ActivationPoints used 36、Availability 34、Texture 9、ActivationCost 6、ExperienceBonus 6、SlotsAvailable 6、IsNavalDeck 1）与 data/schema/unit_schema/class_schema_all.json 的 types/occurrences 一致；docs/UNIT_SCHEMA.md §TDeckRulesModifier L234–244 的 used/sample 也一致（sample 只有 Map[1]… 不含 key 细节）。data/modules/deep/TDeckConstraints.json 已记 45 个 modifier 全部被 manager map 引用、23 国全 15、11 联盟全 10、2 年代 10/5、2 alliance 空、6 非 Naval 特化等；本轮全部复算一致。
- 社区网页（web_search / web_fetch，2026-12-21）：TK3600 的 Wargame Red Dragon modding wiki cheat sheet 列 TDeckRulesModifier 六个特化 id（旧版本号 121808–121813）、九分区 3=LOG / 10=REC / 9=TNK / 6=INF / 13=SUP / 8=VHC / 11=HEL / 7=PLA / 12=NAV、七特化 hash；与本轮数据一致（本版本 id 121508–121513）。Red Dragon v.130278 patch notes（只拿到搜索摘要，页面抓取超时）列出的 availability 调整（South Africa 20→30%、Commonwealth 10→15%、LANDJUT 15→20%、Denmark 50→40%、Sweden 40→30%、Norway 50→40%、Scandinavian 25→15%）与本类对应值完全吻合（SA=30、CMW=15、LAND=20、DAN=40、SWE=30、NOR=40、SCAND=15）。

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 要验证什么（提要） | 预期 / 结果 |
|---|---|---|
| **DRM-01-activation-points-sum-and-scope** | A 原版在组牌器读预算：US×All(no bonus)×All 期望 60；US×All×1980 and less 期望 70；US×All×1981 to 1985 期望 65；EURO×All×All 期望 55；US×Armored×All 期望 60。B 改 #121472（US）ActivationPoints 15→20，重启看 US×All×All 是否 65；C 改 #121516（1980−）ActivationPoints 10→0，看 US×All×1980− 是否 70→60（1981–85 不应变）；D 改 #121517.DefaultActivationPoints 45→50，看全体是否 +5。逐组回滚。 | 预期：预算 = 45 + Σ ActivationPoints；US 60/70/65，EURO 55；#121472 只影响 US；#121516 只影响 1980− 档；基线改全体。与 TDC-05 部分重叠，这里专测本类字段。；**not_run** |
| **DRM-02-availability-percent-and-scope** | A 选 US（Availability=10）建牌，取同一单位、同一 veterancy、同一 transport，记录每卡可用量；B 把 #121472.Availability 的 8 个非海军项 10→0，看 US 是否回到基线；C 改 0→100（期望约 ×2.0），记录各级 veterancy 的取整与封顶；D 只改 9（坦克）键为 50、其余留 10，看是否只有坦克变化（原版无不同值样本）；E 确认海军键 12=0 时海军可用量是否不受影响；F 给 1980− 年代修正器 #121516 加 Availability 看是否生效（原版年代无该字段）。 | 预期：10 → ×1.10；0 = 基线；100 ≈ ×2；原版 8 分区同值应一起变；海军不受；未测部分按结果记录。；**not_run** |
| **DRM-03-slots-cost-floor-and-cap** | A 原版 Armored 牌组：坦克 9 槽、逐槽费用 = DefaultCostMatrix[9] + (−1) = [1,1,1,1,2,1,1,1,1]（前 5 槽 [1,1,1,1,2]）；B 验证 Support 后勤/支援各 9 槽、费用 [1,1,1,1,2,1,1,1,1]，Marine 海军 8 槽且费用全 0；C 把 #121508.ActivationCost 的 9 改 −3，确认被夹到最低 1（不出现 0/负）；D 把 #121508.SlotsAvailable 的 9 由 +4 改 +5（→10 槽），看第 10 槽是否出现（DefaultCostMatrix 只有 9 项，Toolkit 说不会新建条目）；E 删掉 Armored.SlotsAvailable 的 9 键，看坦克槽是否回 5。 | 预期：各特化槽/费如 derived 表；非海军卡费 min 1、海军 min 0；槽位应最多 9 或第 10 槽被夹/忽略；缺 key=0 回默认 5。；**not_run** |
| **DRM-04-experience-bonus-semantics** | A 同一坦克（如 US M1A2）分别在无特化 All 与 Armored 牌组里比较 5 个 veterancy 档：可选性、可用量、经验显示、费用；Armored 的 ExperienceBonus {9:+2}。B 把 #121508.ExperienceBonus 的 9 改成 0，重启再比；C 改 1 / 4，看是否线性；D 检查非坦克分区是否不受影响。记录它是‘初始老兵等级’还是‘可解锁更高老兵等级’。 | 预期：装甲坦克比无特化多 +2 老兵/经验等级（Toolkit 'Available veterancy adjustment'，tooltip '%1 XP for units of type %2'）；精确机制待测。；**not_run** |
| **DRM-05-isnavaldeck-runtime** | A 原版（允许组合：DC_ALL_NB×Naval×All #121539）进入 Naval 牌组，记录预算（Toolkit：running budget=0）、可见分区/槽数、是否只能海军地图/只用 Fleet 页；B 把 #121514.IsNavalDeck 改 False（保留 Texture），重启看 Naval 特化变成什么、是否回落到 45+国家/年代点；C 给 #121508.Armored 加 IsNavalDeck=True，看 Armored 是否被改成海军制；D 给 Naval 加普通 SlotsAvailable/ActivationPoints，看是否被读取（原版只有 Texture+IsNavalDeck）。 | 预期：Toolkit：预算清零、套用海军槽；游戏 tooltip 'Naval maps can be played with this deck'；社区称只用海军页、海军槽约 9（5+4）。；**not_run** |
| **DRM-06-alliance-empty-modifiers** | A 给 #121506（key 0）加 ActivationPoints=20，给 #121507（key 1）加 30；重启看 BLUFOR 的普通国家/联盟牌组是否都 +20、REDFOR 是否 +30，还是只对某个无国家牌组（rd_mod 的 New deck）生效；B 若生效，再给 #121506 的 Availability 改成 8 区 20，看是否 BLUFOR 全体可用量 +20%；C 另核 key 0=BLUFOR / 1=REDFOR。 | 预期：未知；若生效＝给整个阵营侧的全局加成入口。原版两者为空，故必须测。；**not_run** |
| **DRM-07-maplist-missing-duplicate-out-of-range** | A 从 #121508.SlotsAvailable 删 9 键，看坦克槽=5（缺省 0）还是 0；B 给 #121508.SlotsAvailable 追加重复 [9,2]，看哪项生效/是否报错；C ActivationCost 给 9 写 +2（涨价）与 −9（触底）分别看；D Availability 写 −50 与 150；E ExperienceBonus 写 0 / 5；F SlotsAvailable 写负值（9:−2）。逐项回滚、先在副本分组测。 | 预期：未证；预期缺 key=0；负值/越界可能被夹、忽略或异常，故分组隔离。；**not_run** |
| **DRM-08-clone-vs-shared-new-owner** | 复现 rd_mod country_probe：clone #121500（NLGR）为 SAHOL 的 coalition modifier、append 到 ModifiersForCoalition，配齐 TDeckConstraints 16 行 + MapCoalitionToCountry + Serializer.Coalitions；看新联盟可用、预算 55、可用量同 NLGR 的 10%。反例：新 key 直接指向原 #121500（不 clone），把该对象 ActivationPoints 15→20，看 NLGR 是否也一起变（共享陷阱）。 | 预期：clone 方式：新联盟 55 点及 +10%（DECK_AND_FACTIONS 已实机看过 55 点）；直接复用会连带改 donor，证明必须克隆。；**not_run** |

（每条完整 `what` / `expected` / `result` 见 JSON `tests`；`status` 均为 `not_run`，`result` 均为“未运行（not_run）”。本轮未启动游戏、未改 NDF。）

## 10. 未解问题（open questions）

1. 精确的求和范围：Toolkit 只写 budget = baseBudget + sum(pointAdjustments)。一个 deck 同一时刻命中一个 owner（country 或 coalition）、一个 UnitType、一个 Category、一个 Nationalite（0/1）；ModifiersForAlliance(0/1) 是否也总是叠加？在什么条件下叠加？→ DRM-06。
2. ExperienceBonus 的确切机制：是‘可选的最高老兵等级 +N’、‘初始 veteran level +N’、还是别的‘可用老兵’算法？Toolkit 只写 Available veterancy adjustment，.dic 只写 '%1 XP for units of type %2'；社区说装甲坦克 +2 XP。取整/封顶/叠加未证。→ DRM-04。
3. Availability 的取整/封顶：乘在每个 veterancy 的 MaxDeployableAmount 后是 floor/round？上限多少？是否会被 1 卡或某最大值夹住？是否影响运输/援军？负值/超大值如何处理？→ DRM-02。
4. Availability 能否按分区给不同值：schema/MapList 允许 9 键各自不同，但原版 34 个全是 8 个同值 + 海军 0；UI/引擎是读一个值还是逐键？如果只改坦克键会怎样？→ DRM-02 D。
5. IsNavalDeck 的全部运行后果：Toolkit 说重置预算为 0 并套用海军槽；社区说只用海军地图/Fleet 页、海军槽约 9；但对象本身无数值。究竟预算归零是清掉默认 45 还是连国家/年代加成的总和也清掉？是否禁用其它 8 个分区？海军槽是 9 吗？给非 Naval modifier 加 True 会生效吗？→ DRM-05。
6. ModifiersForAlliance 两个空对象的意义：key 是 TWargameNationalite（RTTI 的 W4Type）0/1 = BLUFOR/REDFOR；为什么原版为空？历史上是否用于 side 级修正？现在引擎是否仍读？→ DRM-06。
7. MapList 缺 key / 重复 key：缺 key 是否严格 = 0（不调整）？重复 key 哪个生效、是否报错？原版 Availability 是全 9 键，cost/slots/xp 是稀疏只列受影响分区；→ DRM-07。
8. SlotsAvailable 的硬上限：DefaultCostMatrix 每分区 9 项（Toolkit：slot 加成 expose existing entries，不 create more）；原始 +2/+3/+4 最大把 5 变成 9。+5 以上是否被夹到 9/忽略/越界？负值减槽？→ DRM-03。
9. ActivationCost 的正值（涨价）与触底：下限已知陆 1/海 0（rd_mod 反汇编注 + −2 实测）；正数原版无样本。组合多个修正器时如何先加后夹？上限多少？
10. 给数值轴补字段的通用性：rd_mod 已证给特化补 ActivationPoints=36 可用；但给国家/联盟补 ActivationCost/SlotsAvailable/ExperienceBonus、给 UnitType 补 Availability、给年代补 Availability 是否生效？→ DRM-01/02/03/06。
11. Texture 的转表索引→实际图片：6 个名字像 UI 管理器、3 个像 rank 图标（Rookie/Tired 等）；是否就是 Appearance 里显示的 bonus image？逐一未在游戏里核对；纯外观应无玩法影响（Toolkit 说 Appearance 不改数值）。
12. 共享：原版 45 对象 / 45 引用一对一、0 共享；若人为把同一对象挂到两个 key（复用 donor），引擎应能读同一个对象，但会同时改两者；未做这类共享副本的实机/回读测试。新增 SAHOL 原型用的是克隆。
13. 生效时机/缓存：修改这些对象后，组牌器需新开、重开、还是重启才重新读？旧卡组/存档/联机会不会重算？是否只在军械库层生效、不影响已有对局？未测。
14. 与 TDeckConstraints 的边界：某 key 有合法行但无 modifier、或有 modifier 无合法行时，组牌器能否选中/显示什么/是否报错？TDC 档已列 TDC-01..06，本类未另设实验。
15. 是否存在对 map 顺序/对象 id 顺序的依赖（组牌器 bonus 的显示/优先级）？原版 5 张 map 顺序一致、对象 id 连续；重排/随机序未测。
16. ModifiersForUnitCategory 原版只有 1980− 与 1981–85 两个 key；1986 and later 在 Serializer.Categories / 单位 Filters[2] 有但本类无 key。若给它补一个 TDeckRulesModifier + TDeckConstraints 行（TDC-03），本类字段会被读取吗？未测。
17. ActivationPoints 为何原版只用于 country/coalition/category 而不用于 specialization/alliance？是设计留白还是引擎只在这些轴读它？（rd_mod 已实证特化上的能读）→ DRM-01 顺带确认。

## 11. 来源

- docs/modules/DEEP_PLAN.md §2（深度档案标准；本文件字段按此）。
- data/reports/schema_reference.json → TDeckRulesModifier（45 objects / 7 props）与 TShowRoomDeckRuleManager 条目；data/schema/unit_schema/class_schema_all.json → TDeckRulesModifier（types、occurrences）。
- docs/UNIT_SCHEMA.md §TDeckRulesModifier L234–244、§TShowRoomDeckRuleManager L246–258；docs/NDF_DATA_GRAMMAR.md §4.6 L372–413（7 特化 token / 年代 token / ValidCombinations 672）、§4.7 L415–441（Factory 9 分区）；docs/modules/00-overview.md L65、docs/modules/05-identity-logic.md L57–64（词表上下文；两者 grep TDeckRulesModifier 无命中）。
- docs/modules/deep/TDeckConstraints.json 与 TDeckConstraints.md（§5.1 L236–253 的 manager/45 modifier 邻接、§6 L291 修改配方、§9 TDC-05）；docs/modules/deep/TModernWarfareExperienceModuleDescriptor.md L147/L216/L248/L265、TShowRoomNdfDeckPack.md L119/L180/L235、TWargameNationDeck.md L251/L343–344、TUniteAuSolDescriptor.md L158、TTypeUnitModuleDescriptor.md L196（用于区分相邻概念）。
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md L6–53（字段语义、公式、Naval deck、Unrestricted、Appearance）；guides/decks.md L12–30；tutorials/decks/availability.mdx、specialization.mdx、era.mdx、artwork.mdx；screenshots/decks/specialization-general.png、bonus-image-preview.png。
- archive/research/rd_mod-src/development/docs/DECK_AND_FACTIONS.md L20–23、L37–59；development/tools/controller/deck_rules.py L13–49；development/tools/runtime/deck_layout.py L90–107；development/tools/runtime/country_probe.py L52–78。
- archive/shelved/reverse_engineering/re_rtti.txt L8149–8160、L8170、L8194–8197；re_xrefs.pkl（配合 data/orig/WarGame3.exe.orig 的只读字符串寻址：0x19bbff4 / 0x19bc040–0x19bc094 → 0xbf12eb…0xbf1381 的 xref）。
- 游戏自带本地化 .dic（us；经 core/game_data.py + core/schema_audit.load_dic_index：325 个 .dic / 11,992 keys）→ 6 条 tooltip 字符串（hash 见 evidence）：4000380194435934、4000380194437131、256024332443899779、256025498465392478、62505940539546、256025143170102101；另 577365210。
- archive/shelved/bigmek_data/schema/component_audit.json → TDeckRulesModifier（count 45；7 props，samples/ranges：ActivationPoints 5–15；MapList 样例为 'None' 只因未解码）。
- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（TDeckRulesModifier 特化 id、Factory 分区编号、七特化 hash；查询日 2026-12-21）。
- https://wargame.fandom.com/wiki/Red_Dragon_v.130278_patch_notes（web_search 摘要：deck availability 百分比调整与本类数值吻合；整页 fetch 超时，未逐字核对）。
- data/ndf/everything.ndfbin SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8（全部计数的唯一数据基准；本轮未修改任何数据）。
