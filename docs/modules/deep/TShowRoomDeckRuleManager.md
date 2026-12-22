# TShowRoomDeckRuleManager · 展示厅牌组规则管理器

> 状态 **needs_test**（结构 / 唯一实例 / 9 属性 / 值 / 引用 / 分布全部只读重算确定；玩法公式来自 Toolkit + rd_mod 旁证，精确叠加范围、Alliance key、1986+ 年代等未实机） · 置信度 **确定**（结构）
> 数据基准：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 1,996 属性 / 126,019 对象 / 30,362 字符串），本轮只读重算，未改数据。
> 机器可读版：[TShowRoomDeckRuleManager.json](../../../data/modules/deep/TShowRoomDeckRuleManager.json) · 作者 deep-showroomdeckrule · 2026-12-22

## 1. 一句话 & 全貌

**TShowRoomDeckRuleManager 是玩家『军械库/展示厅（ShowRoom）→ 建立牌组』的全局规则单例：唯一实例 #121517，9 个字段 = 3 个基线（45 点 / 9 分区各 5 槽 / 9 分区各 9 项槽位价）+ 672 条合法性白名单引用 + 5 张奖励映射（45 个 TDeckRulesModifier）。它 0 入边、717 条出边全部一对一（717 个目标全库入度=1），不挂在任何单位上。**

```text
TShowRoomDeckRuleManager #121517  (top=True, class_id 356, TSingleton; 9 fields; 0 in-edges)
├─ DefaultActivationPoints = 45                        ← 预算基线
├─ DefaultSlotMatrix       = 9 Factory 分区 × 各 5 槽    ← 默认卡位
├─ DefaultCostMatrix       = 9 Factory 分区 × 9 项槽位价  ← 默认只开前 5 槽，后 4 项给加成开槽
├─ ValidCombinations       = List[672] → TDeckConstraints #121518–#122189   （合法性白名单）
└─ 5 张 ModifiersFor* ──→ 45 个 TDeckRulesModifier #121472–#121516（奖励包）
     ModifiersForCountry     23  key=国家码字符串      → 23 × {ActivationPoints 15, Availability}
     ModifiersForCoalition   11  key=联盟码字符串      → 11 × {ActivationPoints 10, Availability}
     ModifiersForAlliance     2  key=Nationalite 0/1  → 2 个空对象 {} （预留的 side 轴）
     ModifiersForUnitType     7  key=UnitType hash     → 6 个 {Cost, Slots, XP, Texture} + Naval {IsNavalDeck, Texture}
     ModifiersForUnitCategory 2  key=Category hash     → 2 个 {ActivationPoints, Texture}

  全库 0 条 ObjectReference 指向本对象；文中所说 717 个目标入度都 = 1（唯一引用者 = #121517）
```

| 关键事实 | 值 |
|---|---|
| 实例数 | **1**（class index 356，0 基）；唯一的 #121517 |
| 位置 | top=True；object offset 18,034,151；无 `ClassNameForDebug` / `_ShortDatabaseName` |
| 声明属性 | **9**，prop id 1939–1947，按声明序：ValidCombinations(1939)、ModifiersForCountry(1940)、ModifiersForCoalition(1941)、ModifiersForAlliance(1942)、ModifiersForUnitType(1943)、ModifiersForUnitCategory(1944)、DefaultCostMatrix(1945)、DefaultSlotMatrix(1946)、DefaultActivationPoints(1947) |
| 类型 | List / MapList×7 / UInt32；**没有 import（0x09+0xAAAAAAAA）字段** |
| 填充 | 9/9（每个 1/1）；0 个未声明属性 |
| 出边 | **717** = ValidCombinations 672（→TDeckConstraints）+ 45（23+11+2+7+2 → TDeckRulesModifier） |
| 入边 | **0**（全库 126,019 对象递归扫描）；无 EXPR 导出名；不在 T-34 闭包 |
| 共享 | 对象级 **0 共享**：717 个目标全部互不相同、每个入度=1；值级共享的是 hash/字符串词表（见 §6） |
| 语义一句话 | 预算 = 45 + Σ ActivationPoints；卡费 = max(陆地 1/海军 0, DefaultCostMatrix[f][i] + Σ ActivationCost)；槽 = DefaultSlot[f] + Σ SlotsAvailable；可用量 = Π(1+Avail/100)；另有 XP 加成与 Naval 标记；ValidCombinations 决定可不可选 |
| RTTI | `TShowRoomDeckRuleManager` + `TSingleton<TShowRoomDeckRuleManager>::Meta`（re_rtti L8176–8177）；字段 trait 见 §9 |

## 2. 9 个声明属性（与 `key_fields` 一一对应）

| # | 属性 | 类型 | 内容 | 含义一句话 |
|---:|---|---|---|---:|---|
| 1939 | `ValidCombinations` | `List<ObjectReference>` | 672 | 合法性白名单：672 个 TDeckConstraints 的入口（owner×特化×年代） |
| 1940 | `ModifiersForCountry` | `MapList<TableString, ObjectReference>` | 23 | 国家 → TDeckRulesModifier（原版全 +15 点 + Availability） |
| 1941 | `ModifiersForCoalition` | `MapList<TableString, ObjectReference>` | 11 | 联盟 → TDeckRulesModifier（原版全 +10 点 + Availability） |
| 1942 | `ModifiersForAlliance` | `MapList<Int32, ObjectReference>` | 2 | 阵营侧 0/1（`TWargameNationalite`）→ 2 个空对象 |
| 1943 | `ModifiersForUnitType` | `MapList<LocalisationHash, ObjectReference>` | 7 | 特化 token → TDeckRulesModifier（6 数值 + Naval 标记） |
| 1944 | `ModifiersForUnitCategory` | `MapList<LocalisationHash, ObjectReference>` | 2 | 受限年代 token → TDeckRulesModifier（1980− +10；1981–85 +5） |
| 1945 | `DefaultCostMatrix` | `MapList<Int32, List<Int32>>` | 9×9 | 每 Factory 9 个槽位价基线 |
| 1946 | `DefaultSlotMatrix` | `MapList<Int32, Int32>` | 9 | 每 Factory 默认槽位数（全 5） |
| 1947 | `DefaultActivationPoints` | `UInt32` | 45 | 默认激活点预算基线 |

> 每个属性的详细 `meaning / typical / edit_tip` 在 JSON 的 `key_fields`（9 项，无遗漏）。下面是叙述版。

### 2.1 基线：DefaultActivationPoints / DefaultSlotMatrix / DefaultCostMatrix

- **Factory 是 9 个兵种分区**（`TUniteAuSolDescriptor.Factory` 的全部 9 个值；UI 页签顺序 = 后勤、步兵、支援、坦克、侦察、车辆、直升机、空军、海军）。
- **DefaultSlotMatrix 的 key 序**：`[3,10,9,6,13,8,11,7,12]`，全 = 5。
- **DefaultCostMatrix 的 key 序**：`[3,13,6,9,10,8,11,7,12]`，每值 9 个 Int32。
- 两表 **key 集相同但顺序不同**；按下标配对会错。

| Factory | UI 页签 | DefaultSlotMatrix | DefaultCostMatrix（槽 1→9） |
|---:|---|---:|---|
| 3 | 后勤 | 5 | 1,2,2,2,3,1,1,1,1 |
| 6 | 步兵 | 5 | 1,2,2,2,3,1,1,1,1 |
| 13 | 支援 | 5 | 1,2,2,2,3,1,1,1,1 |
| 9 | 坦克 | 5 | 1,2,2,2,3,1,1,1,1 |
| 10 | 侦察 | 5 | 1,2,2,2,3,1,1,1,1 |
| 8 | 车辆 | 5 | 1,2,2,2,3,1,1,1,1 |
| 11 | 直升机 | 5 | 1,2,2,3,3,1,1,1,1 |
| 7 | 空军 | 5 | 1,2,3,4,5,1,1,1,1 |
| 12 | 海军 | 5 | 0,0,0,0,0,0,0,0,0 |

- 基础只开 **5 槽**，所以前 5 项是当前价；**后 4 项是特化 SlotsAvailable 把槽开到 6–9 时用的预留价**（全为 1；海军全 0）。Toolkit 明确：槽位加成只 expose 已有的 cost-list 项，不会创建新项。
- 5 槽合计价（基线）：后勤/步兵/支援/坦克/侦察/车辆 = 10；直升机 = 11；空军 = 15；海军 = 0。
- 公式（Toolkit `parameters/decks.md`）：

```text
budget            = DefaultActivationPoints(45) + Σ ActivationPoints
cardCost          = max(minimumCost, DefaultCostMatrix[factory][slotIndex] + Σ ActivationCost)
                    minimumCost：陆战=1，海军=0
slots             = DefaultSlotMatrix[factory] + Σ SlotsAvailable
availabilityFactor= Π(1 + Availability / 100)        # 两次 +20% → 1.44，之后才取整/封顶
Naval deck        = IsNavalDeck → resets the running budget to zero and applies naval slots
```

- 派生示例（未实机，来自 Toolkit + TDeckRulesModifier 表）：**US × Armored × 1980 and less** → 预算 45 + 15(US) + 10(1980−) = **70**；坦克槽 5 + 4 = **9**；坦克价 `[1,2,2,2,3,1,1,1,1] − 1 = [1,1,1,1,2,1,1,1,1]`；坦克 XP +2；US Availability +10%（8 个非海军分区 ×1.10）。US×All×All = 60，EURO×All×All = 55。
- `DefaultActivationPoints` 是 UInt32，基线 45，不是上限；改一款即全体基线平移（45→50 ⇒ 全部 +5）。

### 2.2 五张 ModifiersFor* 映射

45 个 TDeckRulesModifier **id 121472–121516 连续**、全部 top-level、**各自由本 manager 恰好引用 1 次**。字段细节见 [TDeckRulesModifier.md](TDeckRulesModifier.md)。

#### 国家（23 项）

key 顺序 = `US, UK, FR, RFA, CAN, DAN, SWE, NOR, URSS, RDA, POL, TCH, NK, ROK, CHI, JAP, ANZ, HOL, ISR, FIN, YUG, SA, ITA`（**不是** `MapFactionToCountry` 的顺序，也不是 id 顺序）。全部 ActivationPoints=15；Availability 是 8 个非海军分区同值、海军 12=0。

| 国家 | id | AP | Avail% | 国家 | id | AP | Avail% |
|---|---:|---:|---:|---|---:|---:|---:|
| US | 121472 | 15 | 10 | URSS | 121489 | 15 | 10 |
| UK | 121473 | 15 | 20 | RDA | 121488 | 15 | 20 |
| FR | 121474 | 15 | 20 | POL | 121490 | 15 | 20 |
| RFA | 121475 | 15 | 20 | TCH | 121491 | 15 | 30 |
| CAN | 121476 | 15 | 40 | NK | 121493 | 15 | 40 |
| DAN | 121477 | 15 | 40 | ROK | 121482 | 15 | 30 |
| SWE | 121478 | 15 | 30 | CHI | 121492 | 15 | 30 |
| NOR | 121479 | 15 | 40 | JAP | 121481 | 15 | 30 |
| | | | | ANZ | 121480 | 15 | 30 |
| | | | | HOL | 121483 | 15 | 20 |
| | | | | ISR | 121484 | 15 | 10 |
| | | | | FIN | 121485 | 15 | 20 |
| | | | | YUG | 121486 | 15 | 15 |
| | | | | SA | 121487 | 15 | 30 |
| | | | | ITA | 121494 | 15 | 15 |

- 23 个 key 集合 = `TDeckAttributes.MapFactionToCountry` 的 23 个国家字符串（15 BLUFOR + 8 REDFOR），**只共键、无对象边**。
- Availability 分布：10×3（US/URSS/ISR）、15×2（YUG/ITA）、20×7、30×7、40×4（CAN/DAN/NOR/NK）。
- 例：#121472（US）= `ActivationPoints 15 + Availability {3:10,10:10,9:10,6:10,13:10,8:10,11:10,7:10,12:0}`。

#### 联盟（11 项）

key 顺序 = `EURO, SCAND, CMW, BLUEDRAG, REDDRAG, NSWP, LAND, NORAD, NLGR, FINPOL, YUGVAK`；全部 ActivationPoints=10。

| 联盟 | id | AP | Avail% | 联盟 | id | AP | Avail% |
|---|---:|---:|---:|---|---:|---:|---:|
| EURO | 121495 | 10 | 0 | LAND | 121499 | 10 | 20 |
| SCAND | 121496 | 10 | 15 | NORAD | 121503 | 10 | 0 |
| CMW | 121497 | 10 | 15 | NLGR | 121500 | 10 | 10 |
| BLUEDRAG | 121498 | 10 | 20 | FINPOL | 121501 | 10 | 0 |
| REDDRAG | 121505 | 10 | 20 | YUGVAK | 121502 | 10 | 0 |
| NSWP | 121504 | 10 | 10 | | | | |

- 11 个 key 集合 = `TDeckAttributes.MapFactionToCoalition` 的 11 联盟。`TShowRoomDeckSerializer.Coalitions` 有 **12** 个（多 `JUCHE`），`JUCHE` **不在**本 map，也 **不在** ValidCombinations。不要从 serializer 的 12 推断本 map 的 11。
- Availability 分布：0×4（EURO/NORAD/FINPOL/YUGVAK）、10×2、15×2、20×3。

#### 阵营侧（2 项）

- `ModifiersForAlliance = [[0, #121506], [1, #121507]]`；**key 类型是 Int32 的 `TWargameNationalite` 枚举**（RTTI 为 `W4Type<TWargameNationalite>`），不是联盟字符串；0/1 通常 = BLUFOR/REDFOR（`TShowRoomDeckSerializer.Nationalities=[0,1]`）。
- 两个 modifier **都是 0 属性空对象**（top-level、入度各 1）。原版没有阵营侧奖励；这是预留轴。这里 `Alliance` 不是 `ModifiersForCoalition` 的 coalition。

#### 特化（7 项）——key 顺序 = UnitTypeList = Serializer.UnitTypes（逐值核实）

| 顺序 | 特化 | hash | hex | modifier | 效果（cost=ActivationCost / slots=SlotsAvailable / XP=ExperienceBonus） | Texture IMPR slot |
|---:|---|---|---|---:|---|---:|
| 1 | Motorized | 976660035166 | 0xe36579765e | 121510 | cost {10,8,6:−1}; slots {10,8,6:+2}; XP {10,8,6:+1} | 315 |
| 2 | Armored | 4000399303472732 | 0xe36578b71765c | 121508 | cost {9:−1}; slots {9:+4}; XP {9:+2} | 313 |
| 3 | Support | 976660060122 | 0xe36579d7da | 121513 | cost {13,3:−1}; slots {13,3:+4}; XP {13:+1} | 318 |
| 4 | Marine | 62506242455587 | 0x38d95e60b823 | 121512 | cost {7,6:−1}; slots {7:+2,12:+3,6:+2}; XP {7,6:+1} | 317 |
| 5 | Mechanized | 4000399501350027 | 0xe3657973cd48b | 121509 | cost {8,6:−1}; slots {8,6:+4}; XP {8:+2} | 314 |
| 6 | Airborne | 62506242979595 | 0x38d95e68b70b | 121511 | cost {6,11,7:−1}; slots {11,7,6:+4}; XP {6,11,7:+1} | 316 |
| 7 | Naval | 62506243794138 | 0x38d95e7524da | 121514 | IsNavalDeck=True；无数值 | 319 |

- **map 顺序不是对象 id 顺序**：id 升序是 121508 Armored, 121509 Mechanized, 121510 Motorized, 121511 Airborne, 121512 Marine, 121513 Support, 121514 Naval。要按 hash key 查。
- `All (no bonus)` 4000379085411852 **没有** ModifiersForUnitType key ⇒ 无特化牌组不吃特化奖励。
- 没有第八个特化；牌组码 specialization 只有 3 bit（7 特化 + 通用已占满），rd_mod 的九槽 Armored 是改 #121508，不是追加新特化。

#### 年代（2 项）

| key | hash | modifier | ActivationPoints | Texture IMPR slot |
|---|---|---:|---:|---:|
| 1980 and less | 62505953911361 | 121516 | 10 | 321 |
| 1981 to 1985 | 62505953911366 | 121515 | 5 | 320 |

- **map 顺序 = [1980−, 1981–85]**，与 `TDeckAttributes.UnitCategoryList`（[1981–85, 1980−]）**相反**，只是同集合。
- 不含 `1986 and later` 62505953911425，也不含 `All (no bonus)` 4000379085411852。
- 两对象另有 Texture（见 E-001 更正，§9）；没有其它数值。

## 3. ValidCombinations：672 行白名单

`ValidCombinations = List[672]`，恰好是 #121518–#122189 连续 672 个 TDeckConstraints，**每个对象入度 = 1、无重复**。一条 TDeckConstraints = owner（Country **或** Coalition，二选一）+ UnitType + Category；行存在=这个组合允许在组牌器选（Toolkit: Combinations permits country/coalition, specialization, and era selections），缺行=不可选（运行时精确语义未实机）。它**不含任何数值**——点数、卡位、卡费、经验、可用量都不在 TDeckConstraints。

| 统计 | 值 |
|---|---:|
| 行数 | 672 |
| Country 行 / Coalition 行 | 449 / 223（both=0，neither=0） |
| 不同 owner 值 | **35**（23 真实国家 + `DC_ALL_NB` + 11 联盟） |
| owner 段数 | **36**（ITA 出现两段） |
| unique (owner, UnitType, Category) | **651** |
| 重复 tuple | 21（全是 ITA 两段相同） |
| 7×3 基线 | 35×21 = 735 格；缺 **85** 格；额外 **1** 格 `DC_ALL_NB × Naval × All` |
| UnitType 计数 | All 108 / Motorized 96 / Armored 102 / Mechanized 103 / Airborne 86 / Support 107 / Marine 69 / Naval 1 |
| Category 计数 | All 235 / 1981–85 226 / 1980− 211 |
| 1986 and later 行 | **0** |
| Naval 行 | **1**（#121539，DC_ALL_NB × Naval × All (no bonus)） |

- owner 行数：ITA 42、DC_ALL_NB 22、FR/ISR/URSS/POL/NK/CHI/EURO/NORAD/CMW/NSWP/SCAND/BLUEDRAG/FINPOL/YUGVAK/REDDRAG 各 21、US 20、UK 19、YUG 19、RFA/ROK/RDA/TCH/LAND 18、CAN 17、SA 17、NOR/FIN/NLGR 16、JAP 14、HOL 14、SWE 13、ANZ 13、DAN 9。完整逐 owner 缺格见 [TDeckConstraints.md](TDeckConstraints.md)。
- **owner 段序（按 ValidCombinations 顺序）**：

```text
DC_ALL_NB, US, UK, FR, RFA, CAN, DAN, SWE, NOR, JAP, ANZ, ITA, ROK, HOL, ISR,
YUG, FIN, SA, ITA, URSS, RDA, POL, TCH, NK, CHI,
EURO, LAND, NORAD, CMW, NSWP, SCAND, BLUEDRAG, NLGR, FINPOL, YUGVAK, REDDRAG
```

- **段内顺序**：Category 外层 `[All, 1981–85, 1980−]`，UnitType 内层 `[All, Motorized, Armored, Mechanized, Airborne, Support, Marine]`，缺格跳过。例：US 段 #121540 All×All → … → #121546 Marine×All → #121547 All×1981–85 → … → #121554 All×1980−（无 Motorized）→ #121555 Armored×1980− → … → #121559 Marine×1980−。
- 样本：#121518 DC_ALL_NB×All×All；#121539 DC_ALL_NB×Naval×All；#121540 US×All×All；#121542 US×Armored×All；#121555 US×Armored×1980−；#121700 与 #121826 都是 ITA×All×All（两段）；#121967 EURO×All×All；#122169 REDDRAG×All×All。
- **ITA 双段**：#121700–#121720 与 #121826–#121846 各 21 行，`(owner, UnitType, Category)` 元组集合完全一致。要撤 ITA 的某组合必须两段都动；原因未知（见 open questions）。
- **DC_ALL_NB** 是「All nations scope」的 owner（不是 TDeckAttributes 的 23 国之一）：22 行 = 21 个常规格 + 唯一的 Naval×All 格。
- **没有 1986+ 行**：虽然 62505953911425 在 `TTypeUnitModuleDescriptor.Filters[2]`（586）、`TShowRoomDeckSerializer.Categories`、`TDeckAttributes.MapUnitCategoryToDate`（→1990）、2 副 `TShowRoomNdfDeck` 里都有。Toolkit 说 unrestricted era 忽略年限/奖励；这里 0 约束、0 modifier，很可能是 unrestricted 形态（未证 → TDC-03）。
- **All (no bonus) 4000379085411852** 同时充当 UnitType 与 Category 的「无/不选」哨兵（343 次全在 TDeckConstraints）；不在 UnitTypeList / UnitCategoryList，也没有 modifier。

## 4. 引用、共享与对象图

```text
#121517 出边 717 → 全部目标入度 1
├── 672 → TDeckConstraints #121518–#122189（ValidCombinations，全部 672 个）
└── 45  → TDeckRulesModifier #121472–#121516
         ├─ country 23：121472–121494（非 id 序；US 121472 … ITA 121494）
         ├─ coalition 11：121495–121505
         ├─ alliance 2：121506–121507
         ├─ unitType 7：121508–121514
         └─ unitCategory 2：121515–121516
#121517 入边 0；无 EXPR 名；未在任何 OREF 闭包中被引用
```

- **出边**：全库 385,812 条 ObjectReference 槽位里，来自 #121517 的 717 条；717 个目标互不相同，每个的**全库入度都恰 =1**（唯一引用者 #121517），无悬空、无共享目标。
- **入边**：全库 126,019 个对象递归（List/MapList/Map）**0 条**指向 #121517。EXPR 15,874 条无 121517 导出；`n.strings` 无相关名字；IMPR 无相关路径。是 top=True 的 `TSingleton` 根、由引擎按类取。
- **不在 T-34**：从 #19914 BFS 的 OREF 闭包 = 295 对象 / 107 类，不含 #121517 及其 717 个目标；`/unit` 对象页（单位模块树）到不了这里，需要单独 deck rules 入口。
- **共享**：对象级 0。4 个空/单字的重复只是内容相同，不是同一对象（45 个对象各被引用 1 次）。值级词表共享（≠对象引用）：

| token / 词表 | 共享的地方 |
|---|---|
| 7 个 UnitType hash | TDeckAttributes.UnitTypeList、TShowRoomDeckSerializer.UnitTypes、**本类 ModifiersForUnitType key**、TDeckConstraints.UnitType、TTypeUnitModuleDescriptor.Filters[3]、TUniteAuSolDescriptor/TUniteDescriptor.UnitTypeTokens、TShowRoomNdfDeck.ConstraintUnitType（Armored/Naval）等 |
| 2 个受限年代 hash | TDeckAttributes.UnitCategoryList / MapUnitCategoryToDate、Serializer.Categories、**本类 ModifiersForUnitCategory key**、TDeckConstraints.Category、TTypeUnit.Filters[2]、TShowRoomNdfDeck.ConstraintCategory 等 |
| 23 国家 / 11 联盟字符串 | TDeckAttributes.MapFactionToCountry / MapCoalitionToCountry / MapFactionToCoalition、TShowRoomDeckSerializer.Countries*/Coalitions、**本类 ModifiersForCountry/Coalition key**、TDeckConstraints.Country/Coalition |
| Factory 9 个值 | TUniteAuSolDescriptor.Factory、**本类 DefaultCostMatrix / DefaultSlotMatrix 的 key**、TDeckRulesModifier.ActivationCost/SlotsAvailable/ExperienceBonus 的 key |

- **邻居（都无 ObjectReference 边）**：`TDeckAttributes #121331`（1，top）、`TShowRoomDeckSerializer #122358`（1，top）、`TShowRoomNdfDeckManager #122357`（1）、`TUIWargameDeckConstraintManager #122190`（1，4 个 import 图标）、`TShowRoomNdfDeck` 6 个（#122191–#122318）、`TShowRoomNdfDeckPack` 160 个、`TWargameDecks #121471`。**不存在 `TShowRoomDeckRule` 这个类**（375 类全表核对）；相近名只有本类、`TDeckRulesModifier`、`TDeckConstraints`。
- `TShowRoomDeckSerializer.Coalitions` 有 12（多 `JUCHE`）；`ModifiersForCoalition` 与 ValidCombinations 都是 11（无 JUCHE）；Serializer 的 Countries 含 FIN/YUG/SWE 可跨阵营重复等，本类 ModifiersForCountry 只按 23 个国名各一份。
- `TDeckAttributes.UnitTypeList` = `Serializer.UnitTypes` = **ModifiersForUnitType key 顺序**（逐值核实）；`UnitCategoryList` 与 **ModifiersForUnitCategory key** 只是同集合、顺序相反。

## 5. 怎么用 / 怎么改

### 5.1 读

`TShowRoomDeckRuleManager` 不是模块，`/unit` 或 `data/editor/project.json` 里也没有入口（本轮 grep 0 命中）。用 `core/ndf.py` 按 class_id 356 或 id #121517 直接取；例如：

```python
import sys; sys.path.insert(0, 'core'); import ndf
d = ndf.load('data/ndf/everything.ndfbin')
cls = d.classes.index('TShowRoomDeckRuleManager')          # 356
o = [x for x in d.objects if x.class_id == cls][0]         # #121517, top=True
pm = {p.id: p for p in d.properties}
mp = {pm[pid].name: v for pid, v in o.props}
```

### 5.2 改基线

- **预算**：改 `DefaultActivationPoints`（45）。这是全体基线；US×All×All 60 → 改 50 后 65。
- **槽位**：按 `DefaultSlotMatrix` 的 factory key 改数值。别超过9项的价格表，别让 total slots > 9。
- **槽价**：按 `DefaultCostMatrix` 的 factory key 改对应下标的 Int32。陆地卡费最终 max(1, …)、海军 max(0, …)（rd_mod 读 EXE `BEABD0..BEABEA`）。`ActivationCost` 的加成在 TDeckRulesModifier 里。
- 改完在组牌器读回（未实机前先备份）；没有自动同步、没有校验。

### 5.3 改奖励

- 沿 5 张 `ModifiersFor*` 找对应 TDeckRulesModifier：
  - 国家：按国家串 key；改 `ActivationPoints` / `Availability`。
  - 联盟：按联盟串 key；改 `ActivationPoints` / `Availability`。
  - 年代：`1980 and less→#121516`、`1981 to 1985→#121515`；改 `ActivationPoints`。
  - 特化：`Armored→#121508` 等；改 `ActivationCost`/`SlotsAvailable`/`ExperienceBonus`（按 Factory key）；Naval #121514 只有 `IsNavalDeck=True`。
  - 阵营侧：`0→#121506`、`1→#121507` 为空对象；可加 TDeckRulesModifier 字段试（未测）。
- 也可以给空对象（121506/121507）或 Naval 添加字段——原版无字段，行为未知。
- 不要改 TDeckConstraints 期待加/减数值；也不需改本 manager 的 key 名来改奖励。

### 5.4 增删合法性（ValidCombinations）

- **加行**：clone 一个同 owner 的 TDeckConstraints（例如 US×Armored×All #121542），只改 UnitType / Category（保持 Country 与 UnitType 同 owner；Example 给 US 在 1980− 开 Motorized：clone US×Motorized×All #121541，把 Category 改成 62505953911361），然后 append 到 `ValidCombinations`。
- **撤权**：只从 `ValidCombinations` 删除对该 TDeckConstraints 的引用（不要删对象留悬空）；ITA 要删两段。
- **新增 owner**：新增联盟走 clone donor 全行 + 新 modifier 的完整流程（见下）；新增国家还要面对 EXE 固定 23 国表。
- **确认**：改动前后都回读 `ValidCombinations` 的长度/目标类/去重/入度。

### 5.5 成套同步清单（不是只改本类）

| 目标 | 必须同时改的地方 |
|---|---|
| 新国家 | 本类 `ModifiersForCountry`（clone donor）+ `ValidCombinations`（clone donor 国全行改 Country）+ TDeckAttributes.MapFactionToCountry/MapCoalitionToCountry + TShowRoomDeckSerializer.CountriesNATO/PACT + 旗帜/名称（`interface_outgame.dic` 等）。**纯新增原生国家在本作失败**（rd_mod RUS 原型：UI 名字显示 RUS、旗回退美国、选卡池无克隆单位；EXE A67F40 固定 23 国串）→ 优先替换内部国家名的显示/归属。 |
| 新联盟 | 本类 `ModifiersForCoalition`（clone donor，如 NLGR #121500）+ `ValidCombinations`（clone donor 联盟全行，NLGR 16 行，改 Coalition）+ TDeckAttributes.MapFactionToCoalition/MapCoalitionToCountry + TShowRoomDeckSerializer.Coalitions（末尾）+ 旗帜/名称。**SAHOL 实机成功**（55 点、可选单位）。 |
| 新特化 | TDeckAttributes.UnitTypeList + Serializer.UnitTypes + 本类 ModifiersForUnitType + TDeckConstraints 行 + 单位 UnitTypeTokens/Filters[3]；牌组码 3-bit 已满，rd_mod 选择改 Armored #121508 走九槽路线。 |
| 新年代 | TDeckAttributes.UnitCategoryList / MapUnitCategoryToDate + Serializer.Categories + 本类 ModifiersForUnitCategory + ValidCombinations 行 + 单位 Filters[2] / ProductionYear。1986+ 是否可变成受限年代未证（TDC-03）。 |

### 5.6 工具路线

- **WGRD Mod Toolkit**（Decks 页）：选 Baseline / Specialization / Era category / Country / Coalition → Inspector 的 Combinations、Costs、Slots、Veterancy、Availability、Translations/Appearance 等；参数语义见 `parameters/decks.md`、`guides/decks.md`、`tutorials/decks/*.mdx`。
- **rd_mod 原生脚本**（真实写回/实机旁证）：
  - `development/tools/controller/deck_rules.py`：读 manager → `ModifiersForUnitType` 找 Armored → 改写 ActivationCost/SlotsAvailable/ActivationPoints 成九槽 81 点；
  - `development/tools/runtime/deck_layout.py` L96–101：回读断言；
  - `development/tools/runtime/country_probe.py` L45–78：clone 国家/联盟 modifier + ValidCombinations 行的标准配方。
- 读/写工具提示：本类字段是 List/MapList/UInt32，没有 import；`core/ndf_edit.NdfEditor.set_scalar` 只适合同尺寸标量（DefaultActivationPoints 等）；增删 list/map 项要用 `core/ndf_build.py` / 容器重建。写回前备份，写回后回读校验。

## 6. 坑（按危险度）

1. **全局单例，改一处全体生效**：不是单位模块，T-34 闭包不可达；所有国家、联盟、菜单共用 #121517。任何改动都会影响整个组牌系统。
2. **基线不在 modifier**：45 / 9×5 / 9×9 在 manager；TDeckRulesModifier 只是增量。别把 `ActivationPoints` 当总额；预算 = 45 + Σ（国 15 或盟 10 + 年代 10/5 + 可叠加的 side/特化）。
3. **0 对象边 ≠ 自动同步**：TDeckAttributes / Serializer / TDeckConstraints / 单位 tags 与本类只共享 token 值。增删轴要成套改（§5.5）；只改一处不会有传播。
4. **两张矩阵 key 顺序不同**：cost `[3,13,6,9,10,8,11,7,12]`、slot `[3,10,9,6,13,8,11,7,12]`；按 key（Factory）查，不按下标。9 个 key = 单位 Factory 的 9 个值。
5. **槽位/价格宽度**：DefaultCostMatrix 每值 9 项 = 5 基础槽 + 4 预留；`SlotsAvailable` 只 expose 已有项、不创建新项。总槽 > 9 未测，可能越界/崩溃。默认槽 5 是数字，不是可用量/不是 MaxPacks。
6. **ModifiersForUnitType 顺序**：map 顺序 = UnitTypeList = Serializer.UnitTypes（Motorized, Armored, Support, Marine, Mechanized, Airborne, Naval），不是 id 升序（Armored…Naval）。要按 hash key。
7. **ModifiersForUnitCategory 反序**：map 是 [1980−, 1981–85]，UnitCategoryList 是 [1981–85, 1980−]；只是同集合。没有 All、没有 1986+ 的 key。
8. **ModifiersForAlliance 是 side 枚举**：key 是 Int32 0/1（`TWargameNationalite`），不是联盟串；两个对象是空对象。别删、别写字符串、别与 Coalition 混。
9. **1986+ 在别处有、在这里没有**：Filters[2]/Serializer/NdfDeck/MapUnitCategoryToDate 都有，本类 ValidCombinations 0 行 + 无 modifier key。Toolkit 说 unrestricted era 忽略年限/奖励；不要只补一处就以为启用（TDC-03 / SRM-05/06）。
10. **All (no bonus) 4000379085411852** 只在 TDeckConstraints（343 次）；不是第 8 特化、不在词表、无 modifier key。不要塞进 UnitTypeList / UnitCategoryList；对它加 key 效果未测。
11. **ITA 双份**：ValidCombinations 有 2×21 行完全相同的 ITA 段（#121700–#121720、#121826–#121846）；撤权/改行必须两段都动，否则行为可能只改一半。原因未知。
12. **DC_ALL_NB 是「All nations scope」**：不是真实国家、不在 TDeckAttributes 23 国；22 行中有唯一一条 Naval×All（#121539）。不要当国家码，也不要把它当第 24 个国家来算 23 国同步。
13. **Naval 的特殊**：ValidCombinations 仅 1 行（DC_ALL_NB×Naval×All）；modifier #121514 只有 IsNavalDeck=True + Texture；没有点数/槽位/经验数字。Toolkit 的海军『预算清零、套用海军槽』语义未见具体数字；不要期待 121514 给奖励。
14. **新国家 ≠ 新联盟**：新联盟 SAHOL 实机成功（clone NLGR modifier + 16 行）；纯追加新国家（RUS）实机失败（EXE 固定 23 国串表）。优先替换内部国家名的显示/归属/单位，而不是强加第 24 国。
15. **第 8 特化/牌组码**：3-bit specialization 已被 7 特化 + 通用占满；rd_mod 用改 Armored 实现九槽，而不是新增。别轻易往 UnitTypeList/ModifiersForUnitType 追加第 8 个。
16. **E-001（邻接）**：manager 自身 0 import 字段；但其 map 指向的 TDeckRulesModifier.Texture 原始 313–321 是 IMPR slot（0x09+0xAAAAAAAA），不是 TRAN 下标。旧 TDeckRulesModifier 深档的 TRAN 名作废；正确路径见 §8。改 Texture 要维护 IMPR/raw，不能写 n.trans 下标。
17. **重复/异常数据未定义**：重复 map key、非法约束行（Country+Coalition 同填/皆空/未知 hash）、多个 manager 实例、槽 > 9 的行为全未测（SRM-07/08/09）；做实验副本前先备份。
18. **改动后的回读基线**：0 入边、717 出边、717 目标入度 1、9 属性全填、1 实例、top=True。任何一步不满足说明你动了不该动的地方。

## 7. 典型样本

```text
#121517 (top, class 356):
  DefaultActivationPoints = 45
  DefaultSlotMatrix = [[3,5],[10,5],[9,5],[6,5],[13,5],[8,5],[11,5],[7,5],[12,5]]
  DefaultCostMatrix = [[3,[1,2,2,2,3,1,1,1,1]], [13,[...same...]], [6,[...]], [9,[...]],
                       [10,[...]], [8,[...]], [11,[1,2,2,3,3,1,1,1,1]],
                       [7,[1,2,3,4,5,1,1,1,1]], [12,[0×9]]]
  ModifiersForCountry: US→121472 ... ITA→121494（23 项）
  ModifiersForCoalition: EURO→121495 ... YUGVAK→121502（11 项）
  ModifiersForAlliance: 0→121506, 1→121507（两个空对象）
  ModifiersForUnitType: 976660035166 Motorized→121510, Armored→121508, Support→121513,
                        Marine→121512, Mechanized→121509, Airborne→121511, Naval→121514
  ModifiersForUnitCategory: 62505953911361 1980−→121516 (AP10),
                            62505953911366 1981–85→121515 (AP5)
  ValidCombinations: 672 refs, 121518 ... 122189

TDeckConstraints 样本：
  #121518 DC_ALL_NB × All (no bonus) × All (no bonus)
  #121539 DC_ALL_NB × Naval × All (no bonus)          ← 全表唯一 Naval 行
  #121540 US × All × All
  #121542 US × Armored × All
  #121555 US × Armored × 1980 and less
  #121700 / #121826 ITA × All × All（双份）
  #121967 EURO × All × All
  #122169 REDDRAG × All × All
```

## 8. 证据（数字如何得到）

- **指纹**：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6B829A65…DC2C8`；375 类 / 1,996 声明属性 / 30,362 STRG / 16,219 TRAN / 126,019 对象 / 30,258 top-level / 15,874 EXPR / 385,812 条 ObjectReference 槽位（`core/ndf.py` 本轮只读重算）。
- **实例**：`d.classes.index('TShowRoomDeckRuleManager')==356`；class 恰 1 个对象 #121517，top=True，offset 18,034,151；9 个 prop id 1939–1947，9/9 填充、0 个未声明属性，无 `ClassNameForDebug` / `_ShortDatabaseName`。
- **引用**：出边 717 = 672 + 23+11+2+7+2；ValidCombinations 目标 #121518–#122189 连续、无重复；45 个 modifier 目标 #121472–#121516 连续、无重复；全库 385,812 条 OREF 扫描：717 个目标入度全部 = 1，**#121517 入度 = 0**。
- **ValidCombinations 统计**（§3）：672 行=449 Country + 223 Coalition；35 owner / 36 段（ITA 双段）；unique 651；35×21−85+1=651；UT 与 Category 计数见上表；1986+ 0 行、Naval 1 行。这组与 `TDeckConstraints` 深档的 672/449/223/缺失 85 一致。
- **基线**：DefaultActivationPoints=45；DefaultSlotMatrix key 序 [3,10,9,6,13,8,11,7,12] 全 5；DefaultCostMatrix key 序 [3,13,6,9,10,8,11,7,12]，矩阵见 §2.1；key 集 = `TUniteAuSolDescriptor.Factory` 的 9 个取值（3/6/7/8/9/10/11/12/13 全出现）。
- **词表**：`ModifiersForUnitType` 7 key 逐值 = `TDeckAttributes.UnitTypeList` = `TShowRoomDeckSerializer.UnitTypes`；`ModifiersForUnitCategory` 2 key 集合 = UnitCategoryList（顺序相反）；国家 23 / 联盟 11 的 key 集合 = TDeckAttributes 对应集合；Serializer.Coalitions 多 1 个 JUCHE（不在本类）。
- **RTTI**（`archive/shelved/reverse_engineering/re_rtti.txt`）：L8143–8144 `evector<refptr<TDeckConstraints>>`；L8149/8155 `TFastHashMap<TFastToken, refptr<TDeckRulesModifier>>`；L8157 `TFastHashMap<W4Type<TWargameNationalite>, refptr<TDeckRulesModifier>>`；L8159 `TFastHashMap<TLocalisationToken, refptr<TDeckRulesModifier>>`；L8176 `TShowRoomDeckRuleManager` 类、L8177 `TSingleton<TShowRoomDeckRuleManager>`；L8193–8200 的 property trait 类型与字段吻合。
- **EXE**：`data/orig/WarGame3.exe.orig` 0x15bb4a0–0x15bb608 有连续字段名块：`TDeckConstraints(Country,Coalition)` → `TShowRoomDeckRuleManager` → 9 个字段名（ValidCombinations, ModifiersForCountry, ModifiersForCoalition, ModifiersForAlliance, ModifiersForUnitType, ModifiersForUnitCategory, DefaultCostMatrix, DefaultSlotMatrix, DefaultActivationPoints），顺序=NDF 声明序。字段名地址处未在 re_xrefs.pkl 中查到直接 xref（未进一步反编译）。
- **T-34 不可达**：从 #19914 按 OREF BFS = 295 对象 / 107 类，不含 #121517；EXPR 无 121517；无字符串/IMPR 名称。
- **E-001 邻接复核（独立 IMPR 解析）**：TDeckRulesModifier.Texture 的 raw 313–321 是 0x09+0xAAAAAAAA 的 **IMPR slot**，旧 `n.trans[raw]` 名字（Wargame2InGameHUDResource、LogicManagers、…）均作废。IMPR[313]=`$/UI/Components/OutgameTexture_DeckBonusWeaponArmored`；314=…Mecanized；315=…Motorised；316=…Para；317=…Marine；318=…AirAssault；319=…Navy；320=`$/UI/Components/OutgameTexture_DeckBonusCatB`；321=…CatC。对象→slot：121508→313、121509→314、121510→315、121511→316、121512→317、121513→318、121514→319、121515→320、121516→321。**Manager 自身无 import 字段**。
- **社区/实机**：WGRD Mod Toolkit `parameters/decks.md` L18–53（字段/公式/最低价/两次 +20%=1.44/槽只 expose 已有项/Naval reset budget）；`guides/decks.md` L10–30；rd_mod `deck_rules.py`（读 manager，改 ModifiersForUnitType→Armored 的 ActivationCost/SlotsAvailable/ActivationPoints，并断言 base_slots.keys()==base_costs.keys()）；`deck_layout.py` L96–101 回读；`DECK_AND_FACTIONS.md` L20–29（Armored 九槽 54/81 实机）、L37–59（SAHOL 新联盟 clone NLGR 16 行、55 点实机）、`country_probe.py` L45–78（clone/append 配方）。
- **既有深档互证**：TDeckRulesModifier（45/45 入度 1、值分布/矩阵）、TDeckConstraints（672/672 入度 1；缺 85 格；无 1986+）、TDeckAttributes（7 UT 三处同序 / 2 Cat 反序 / 1986+ 缺）、TShowRoomNdfDeck（0 边）、TShowRoomNdfDeckPack（0 边）、TUniteAuSolDescriptor / TTypeUnitModuleDescriptor（Factory 9 值、UnitTypeTokens/Filters[3]）。

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 做法（摘要） | 期望 / 判断 |
|---|---|---|
| **SRM-01-defaults-activation-and-slot** | A 读回 45 / 9×5 / 9×9；B `DefaultActivationPoints` 45→50 看 US×All×All 60→65、EURO×All×All 55→60；C `DefaultSlotMatrix[9]` 5→6 看坦克分区槽 6、其它不动；回滚 | 基线改动全体 +5；单分区槽数只改该 Factory。 |
| **SRM-02-default-cost-matrix-and-clamps** | 改 DefaultCostMatrix[9] 第 2 项 2→5（只该槽变价）；全 0 / Armored −9 看陆战是否夹到 1；海军 +1 看 0→1；第 6–8 项置 7 + Armored +4 看第 6–9 槽是否读预留项 | 下标=槽 1..9；陆 1 / 海 0 夹紧；加成 expose 预留价。 |
| **SRM-03-alliance-nationality-bonus** | 给空对象 #121506（key 0）加 ActivationPoints=7；建 BLUFOR 与 REDFOR 牌组；再给 #121507 加 9 对照；查是否与 country 相加 | key 0 只影响 BLUFOR、key 1 只影响 REDFOR（若被消费）；否则原版空对象只是占位。 |
| **SRM-04-validcombinations-add-remove** | 删 US×Motorized×All #121541；clone #121541 改 Category=1980− append 看 US×Motorized×1980− 出现；删 #121539 看海军 | 行存在=允许；clone 新行可开原缺格。 |
| **SRM-05-all-sentinel-and-1986-plus** | 删 US×All×All #121540；给 US 加 1986+ 行 + ModifiersForUnitCategory 加 1986+ key（clone #121515）；只做一半对照 | All 行是通用牌组白名单；1986+ 是否变成受限/有奖年代。 |
| **SRM-06-unittype-map-order-missing-key-and-all-key** | 交换 ModifiersForUnitType 前两项顺序；删 Armored 条目；加 key=4000379085411852（All 哨兵）→clone Armored | 顺序不影响 key 查找；缺 key=无奖励；All key 行为。 |
| **SRM-07-malformed-and-duplicate-constraints** | 添加 Country+Coalition 同填/皆空/重复/未知 hash 的行；ModifiersForCountry 加重复 'US' key | 记录引擎忽略/报错/崩溃。 |
| **SRM-08-slot-width-overflow** | DefaultSlotMatrix[9]=9 且叠加 Armored +4（13>9），看 clamp/读 0/越界 | 验证槽位不能超出 9 项价格表。 |
| **SRM-09-multiple-instances** | clone #121517 一份看 TSingleton 取哪个/是否报错（副本，先备份） | 重复实例行为未定。 |

## 10. 未解问题（open questions）

1. `ModifiersForAlliance` 的 0/1（W4Type<TWargameNationalite>）何时被消费？所有 BLUFOR/REDFOR 牌组都叠加吗？给空对象加 ActivationPoints 真能加全体 side 奖励吗？→ SRM-03。
2. 「无 key = 无奖励」是否也适用于 `All (no bonus)` / `1986+`？给 All 哨兵加 key 会让无特化牌组吃奖励吗？给 1986+ 加 key 会使其成为受限年代吗？→ SRM-05/06。
3. ValidCombinations 的段序/段内序是 UI 顺序、牌组码槽位还是仅存储顺序？重排后菜单/旧牌组码会变吗？
4. ITA 为什么在 ValidCombinations 出现两段完全相同的 21 行？删一段是否等于没删？
5. `DC_ALL_NB` 的 22 行（含唯一 Naval×All）如何与具体国家的行合并（并集/覆盖/仅 UI 的 All nations scope）？它是 23 国之外的第 24 个 Country 值。
6. `1986 and later`（62505953911425）在别处都有、本类 0 约束/无 key；原版组牌器是否显示它？它是 unrestricted 吗？1990 上限是否生效？→ TDC-03。
7. 为什么 ModifiersForUnitCategory 的 map 顺序与 UnitCategoryList 相反？顺序影响 UI/码吗？
8. 槽位边界：DefaultSlot 全 5 + 最大 +4 = 9，恰用满 DefaultCostMatrix 的 9 项；若默认 >5 或再加槽，会 clamp、读 0 还是越界？cost list 能加长吗？→ SRM-08。
9. 默认矩阵缺 key/重复 key/负值/0 槽的行为；两表 key 顺序不同有没有语义？
10. ValidCombinations 的异常形状（Country+Coalition 同填/皆空/重复/未知 token）引擎忽略、报错还是崩？→ SRM-07。
11. MapList 重复 key 是 last-wins 还是未定义？删某 owner 的 modifier key 是「无奖励」还是不可建牌？
12. 多个 TShowRoomDeckRuleManager 实例 / 多层 NDF 合并时引擎取哪个？TSingleton 初始化/重复行为未知 → SRM-09。
13. 精确叠加范围与顺序：country 或 coalition 二选一，再加 Alliance(0/1)、UnitType、UnitCategory 是否全加？IsNavalDeck 清零 running budget 是否连 country/era 的 +15/+10 也清掉？ExperienceBonus 取整/封顶？→ 与 TDeckRulesModifier DRM-01/04/05 共享未证项。
14. UInt32/Int32 边界：DefaultActivationPoints 负值不可写；cost 负值/超大/溢出的行为与写回工具支持；server/client/replay 兼容性未调查。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）；`docs/modules/DEEP_ERRATA.md` E-001（IMPR vs TRAN）
- `data/reports/schema_reference.json` → TShowRoomDeckRuleManager（1 object / 9 props）；`data/schema/unit_schema/class_schema_all.json`；`data/reports/schema_classes.json`
- `docs/UNIT_SCHEMA.md` §TShowRoomDeckRuleManager L246–258、§TDeckRulesModifier L234–244、§TDeckConstraints L260–267
- `docs/NDF_DATA_GRAMMAR.md` §4.6 L372–413（7 特化 / 年代 / ValidCombinations 672）、§4.7 L415–441（Factory 9 分区）
- `docs/UNIT_DATABASE.md` L105–120（specializations 来自 ModifiersForUnitType）
- 深档：[TDeckRulesModifier.md](TDeckRulesModifier.md) / [TDeckRulesModifier.json](../../../data/modules/deep/TDeckRulesModifier.json)、[TDeckConstraints.md](TDeckConstraints.md)、[TDeckAttributes.md](TDeckAttributes.md)、[TShowRoomNdfDeck.md](TShowRoomNdfDeck.md)、[TShowRoomNdfDeckPack.md](TShowRoomNdfDeckPack.md)
- 社区/工具：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md` L18–53；`guides/decks.md` L10–30；`tutorials/decks/availability.mdx`、`specialization.mdx`、`era.mdx`
- rd_mod：`archive/research/rd_mod-src/development/docs/DECK_AND_FACTIONS.md` L9–59；`development/tools/controller/deck_rules.py`；`development/tools/runtime/deck_layout.py` L96–101；`development/tools/runtime/country_probe.py` L39–103
- 逆向只读：`archive/shelved/reverse_engineering/re_rtti.txt` L8143–8177 / L8193–8200；`data/orig/WarGame3.exe.orig` 0x15bb4a0–0x15bb608
- 数据：`data/ndf/everything.ndfbin`（本轮 `core/ndf.py` 全量只读复核，含 IMPR 树解析）
