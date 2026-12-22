# TDeckConstraints · 牌组约束表（合法性组合矩阵）

> 状态 **needs_test**（结构 / 词表 / 计数确定；引擎精确匹配、`DC_ALL_NB` 语义等运行期问题未实机） · 置信度 **确定**（结构）
> 数据基准：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 30,362 字符串），本轮只读重算。
> 机器可读版：[TDeckConstraints.json](../../../data/modules/deep/TDeckConstraints.json) · 作者 deep-deckconstraints · 2026-12-21

## 1. 一句话

**TDeckConstraints 是「牌组能不能这么建」的 672 行白名单：一行 = 一个 owner（国家或联盟，二选一）× 一个特化 × 一个年代。** 它只有 4 个分类字段，**不含激活点、卡位、经验或单位数量上限**；那些在 `TShowRoomDeckRuleManager.Default*` 与 `TDeckRulesModifier` 里。

```text
TShowRoomDeckRuleManager #121517  (顶层单例, 9 个字段)
├─ ValidCombinations : evector<refptr<TDeckConstraints>>  ──→ 672 个 TDeckConstraints (#121518–#122189)
│      每条:  { Country | Coalition ,  UnitType ,  Category }
│              └── owner 二选一 ──┘     └ 特化 ┘    └ 年代 ┘
├─ DefaultActivationPoints = 45
├─ DefaultCostMatrix   (9 个 Factory, 各 9 个卡位费用)
├─ DefaultSlotMatrix   (9 个 Factory, 各 5 个卡位)
├─ ModifiersForCountry    (23) ─┐
├─ ModifiersForCoalition  (11) ─┤
├─ ModifiersForAlliance   (2)  ─┼─→ TDeckRulesModifier (45 个, 45/45 被这里引用)
├─ ModifiersForUnitType   (7)  ─┤      用同一套 country/coalition 字符串或 UnitType/Category hash 做 key
└─ ModifiersForUnitCategory (2) ┘    但与本表**没有对象指针** (只共享 key 词表)
```

| 关键事实 | 值 |
|---|---|
| 实例数 | **672** |
| 对象 id | 121518–122189（连续；全部不是 top-level） |
| class index | 357 |
| 声明属性 | 4：`Country`(1948)、`UnitType`(1949)、`Category`(1950)、`Coalition`(1951)；无 `ClassNameForDebug`/短名 |
| 属性组合 | `{Country,UnitType,Category}` **449**；`{Coalition,UnitType,Category}` **223**；没有第三/第四种 |
| owner | 35 个 distinct 标签 = 24 个 country 标签（23 国 + `DC_ALL_NB`）+ 11 联盟 |
| 每 owner 行数 | min 9（DAN）/ median 20 / mean 19.2 / max 42（ITA） |
| 入边 | 仅 `TShowRoomDeckRuleManager #121517.ValidCombinations` 的 **672** 条；每个对象入度=1 |
| 出边 | **0** 条 `ObjectReference`；不在任何 unit 对象图里 |
| unique (owner, UnitType, Category) | **651**（35×21=735 的 baseline 缺 85 格）；仅 ITA 有 21 对重复 |
| 词表 | UnitType 8 值；Category 3 值；Country 标签 24；Coalition 11 |
| `All (no bonus)` 哨兵 | `4000379085411852`（UnitType 与 Category 共用，全库只在本类 343 次） |

## 2. 对象与四个声明属性

`TDeckConstraints` (class index 357) 672 个实例全部**只写 3 个字段**：

- **Country 行**：`{Country, UnitType, Category}` = 449 个（含 `DC_ALL_NB` 22 个）。
- **Coalition 行**：`{Coalition, UnitType, Category}` = 223 个。

没有同时写 `Country` 和 `Coalition` 的行，也没有两者都空的。没有 `_ShortDatabaseName`/`ClassNameForDebug`，没有额外属性。

| PROP id | 属性 | 声明类型 | 填充 | 取值数 | 一句话 |
|---:|---|---|---:|---:|---|
| 1948 | **Country** | TableString | 449 / 672 | 24 标签（23 国 + `DC_ALL_NB`） | 国家 scope；与 Coalition 互斥 |
| 1949 | **UnitType** | LocalisationHash | 672 / 672 | 8（7 特化 + `All (no bonus)`） | 允许的特化 |
| 1950 | **Category** | LocalisationHash | 672 / 672 | 3（`All`、1981–85、≤1980） | 允许的年代档；**没有 1986+** |
| 1951 | **Coalition** | TableString | 223 / 672 | 11 | 联盟 scope；与 Country 互斥 |

> 解码方式：`Country`/`Coalition` 是 `TableString`，要读 `n.strings[val.value]`；`UnitType`/`Category` 是 `LocalisationHash`，在 `*.dic` 里查（本轮 `schema_audit.load_dic_index('us')`：325 个 .dic、11,992 keys）。
> **样例陷阱**：`schema_reference.json` / `UNIT_SCHEMA.md` 中 Country 的 `29885 / 343 / 344`、Coalition 的 `29874 / 29878 / 29879` 是**字符串池索引**（≠ 真实值）：`n.strings[29885]="DC_ALL_NB"`、`[343]="US"`、`[344]="UK"`、`[29874]="EURO"`、`[29878]="LAND"`、`[29879]="NORAD"`。原因见 `core/schema_reference.py` 的 `value_desc()` 没有解码 TableString。BigMek audit 里的 Country/Coalition 示例是真串，但它给 UnitType/Category 套的自动释义（“扫描器/单位类型枚举 range 1~6”“兵牌分类枚举”）是错的。

## 3. 全部取值词表

### 3.1 UnitType — 8 个 LocalisationHash

| 显示值（us .dic） | hash（dec） | hex | 行数 | distinct owner 覆盖 |
|---|---:|---|---:|---:|
| All (no bonus) | 4000379085411852 | 0xe3652d65a560c | 108 | 35 |
| Motorized | 976660035166 | 0xe36579765e | 96 | 34 |
| Armored | 4000399303472732 | 0xe36578b71765c | 102 | 35 |
| Mechanized | 4000399501350027 | 0xe3657973cd48b | 103 | 34 |
| Airborne | 62506242979595 | 0x38d95e68b70b | 86 | 31 |
| Support | 976660060122 | 0xe36579d7da | 107 | 35 |
| Marine | 62506242455587 | 0x38d95e60b823 | 69 | 23 |
| Naval | 62506243794138 | 0x38d95e7524da | 1 | 1 |

- 7 个真实特化 token 与 `TDeckAttributes.UnitTypeList`（7）、`ModifiersForUnitType` 的 key（7）、`TShowRoomDeckSerializer.UnitTypes`（7）、单位 `UnitTypeTokens` / `TTypeUnitModuleDescriptor.Filters[3]` 是**同一套 hash**。
- **Naval 只有 1 行**：`#121539`，`DC_ALL_NB × Naval × All (no bonus)`（`ValidCombinations` index 21）。
- `All (no bonus)` **不是**特化 token：不在 `UnitTypeList` 里，也没有 `ModifiersForUnitType` 条目。它只是「无特化」的占位值。

### 3.2 Category — 3 个 LocalisationHash

| 显示值（us .dic） | hash（dec） | hex | 行数 | distinct owner 覆盖 |
|---|---:|---|---:|---:|
| All (no bonus) | 4000379085411852 | 0xe3652d65a560c | 235 | 35 |
| 1981 to 1985 | 62505953911366 | 0x38d94d2de246 | 226 | 35 |
| 1980 and less | 62505953911361 | 0x38d94d2de241 | 211 | 35 |

- **没有 `1986 and later`（62505953911425）的任何一行**：虽然该 hash 在 `TTypeUnitModuleDescriptor.Filters[2]`（出现 586 次）、`TShowRoomDeckSerializer.Categories`（1）、`TDeckAttributes.MapUnitCategoryToDate`（1）、`TShowRoomNdfDeck.ConstraintCategory`（2）里都出现。
- 三个 Category 在 **每个 owner** 上都至少出现一次；缺的是某些 `UnitType × Category` 格（见 §4）。
- 两个受限年代的 hash 同时是 `ModifiersForUnitCategory` 的 key：1980 and less → 修正器 `#121516` ActivationPoints=10；1981 to 1985 → `#121515` =5。`All (no bonus)` 无 key、无修正器。
- **别与 `TUniteAuSolDescriptor.Category` 混淆**：后者是 1–6 的单位字段，社区手册和旧档都说它是无逻辑的遗留字段（`NDF_DATA_GRAMMAR.md §4.9`）。

### 3.3 同一个 `All (no bonus)` 哨兵：`4000379085411852`

- UnitType 用 108 次 + Category 用 235 次 = **343 次**；全库扫描只在 TDeckConstraints 出现（别处 0 次）。
- 语义：两个轴的「不选/无奖励」占位：对 UnitType = 无特化（通用牌组）；对 Category = 无年代奖励（unrestricted）。
- 它不在 `TDeckAttributes.UnitTypeList`（7 个全是真特化）或 `UnitCategoryList`（2 个受限年代）里；不要往这些列表加它，也不要为它建 `TDeckRulesModifier`。

### 3.4 Country — 24 个标签

`23 个真实国家码`（与 `TUniteAuSolDescriptor.MotherCountry` 的 23 个值、`TShowRoomDeckSerializer.CountriesNATO∪CountriesPACT` 的 23 个值集合完全一致）加 1 个特殊标签 `DC_ALL_NB`：

| 标签 | 行数 | 备注 |
|---|---:|---|
| ITA | 42 | **完整 21 组重复两遍**（见 §4） |
| DC_ALL_NB | 22 | 7×3 基础 + `Naval×All`；Toolkit 显示为 “All nations” scope，不是国家 |
| FR / ISR / URSS / POL / NK / CHI | 各 21 | 完整 7×3 |
| US | 20 | 缺 Mot@1980− |
| UK / YUG | 各 19 | UK 缺 Mot@80−、Air@80−；YUG 缺 Air@80−、Air@81–85 |
| RFA / ROK / RDA / TCH | 各 18 | RFA/RDA/TCH 缺 Marine 全部；ROK 缺 Arm@80−/81–85、Air@80− |
| CAN / SA | 各 17 | CAN 缺 Marine 全部 + Mec@80−；SA 缺 Mec 全部 + Mar@80− |
| NOR / FIN | 各 16 | NOR 缺 Mar 全部 + Mot@80− + Air@80−；FIN 缺 Air 全部 + Mar@80−/81–85 |
| JAP / HOL | 各 14 | 均缺 Air/Mar（细节见 §4） |
| SWE / ANZ | 各 13 | 差异见 §4 |
| DAN | 9 | 最少 |

真实国家码：`US UK FR RFA CAN DAN SWE NOR ANZ JAP ROK HOL ISR FIN YUG SA ITA RDA URSS POL TCH CHI NK`。
注意：`TDeckAttributes.MapFactionToCountry` 列 15+8=23 国，集合与这里的 23 个真实国家码相同（**不含 `DC_ALL_NB`**）；`DC_ALL_NB` 不是国家，不要写进单位 `MotherCountry`。

### 3.5 Coalition — 11 个标签

| 联盟 | 行数 | 成员（`TDeckAttributes.MapCoalitionToCountry`） |
|---|---:|---|
| EURO | 21 | FR, RFA |
| NORAD | 21 | US, CAN |
| CMW | 21 | ANZ, UK, CAN |
| NSWP | 21 | RDA, POL, TCH |
| SCAND | 21 | DAN, SWE, NOR |
| BLUEDRAG | 21 | JAP, ROK |
| FINPOL | 21 | POL, FIN |
| YUGVAK | 21 | YUG, TCH |
| REDDRAG | 21 | NK, CHI |
| LAND | 18 | RFA, DAN（缺 Marine 全部 3 个年代） |
| NLGR | 16 | HOL, RFA（缺 Air@80−/81–85、Marine 全部） |

- `TShowRoomDeckSerializer.Coalitions` 有 **12** 个，多出来的 **`JUCHE`** 在 `TDeckConstraints`、`ModifiersForCoalition`、`MapCoalitionToCountry`、`MapFactionToCoalition` 里**全部缺席**。原版没有给它任何合法组合（成因/是否可补，见 open questions）。
- 223 = 9×21 + 18 + 16。

### 3.6 词表跨表复用（同一 hash / 字符串）

| 特化 token | TDeckConstraints | 单位 UnitTypeTokens | TTypeUnit.Filters[3] | TUniteDescriptor.UnitTypeTokens | owner 覆盖 |
|---|---:|---:|---:|---:|---:|
| Motorized | 96 | 1,699 | 1,711 | 23 | 34 |
| Armored | 102 | 1,526 | 1,540 | 23 | 35 |
| Mechanized | 103 | 1,625 | 1,638 | 23 | 34 |
| Airborne | 86 | 1,199 | 1,213 | 23 | 31 |
| Support | 107 | 1,618 | 1,631 | 23 | 35 |
| Marine | 69 | 974 | 989 | 23 | 23 |
| Naval | 1 | 0 | 77 | 0 | 1 |

（出现次数；TTypeUnit 的 Filters 含 FOB 写多份等情况。`All (no bonus)` 只在 TDeckConstraints 出现，不在单位里。）

| 年代 token | TDeckConstraints | TTypeUnit.Filters[2] | ModifiersForUnitCategory | UnitCategoryList | Serializer.Categories | TShowRoomNdfDeck |
|---|---:|---:|---:|---:|---:|---:|
| 1980 and less | 211 | 1,298 | 1 | 1 | 1 | 2 |
| 1981 to 1985 | 226 | 348 | 1 | 1 | 1 | 0 |
| 1986 and later | **0** | 586 | **0** | 0 | 1 | 2 |
| All (no bonus) | 235 | 0 | 0 | 0 | 0 | 0 |

结论：这些表之间是**词表共享**而不是对象引用。改一个 token 必须在多张表同步，否则合法性、奖励、单位可用性会互相漂移（完整 `cross_use` 在 JSON）。

## 4. 672 行怎么组成：owner 矩阵

**基线 = 7 个特化 × 3 个年代 = 21 组 / owner**。35 个 owner 的基线共 735 格；实际 unique 组合 651 个（其中含 DC_ALL_NB 的 1 条 Naval），即 735−650 = **85 个基础格缺失**。

- 有 **16** 个 owner 拥有完整 21 组：`FR、ISR、URSS、POL、NK、CHI、EURO、NORAD、CMW、NSWP、SCAND、BLUEDRAG、FINPOL、YUGVAK、REDDRAG` + **ITA**。
- **18** 个 owner 缺至少 1 格（见下）；`DC_ALL_NB` 有 22 组（21 基础 + Naval×All）。
- **所有 35 个 owner 都有 3 个 Category，也都有 `All (no bonus)` UnitType 行**。
- 按 owner 计覆盖：All 35、Support 35、Armored 35、Motorized 34、Mechanized 34、Airborne 31、Marine 23、Naval 1。

下面 “缺” 用缩写：`All = All (no bonus)`、`80- = 1980 and less`、`81-85 = 1981 to 1985`；特化同理 `Mot/Arm/Mec/Air/Sup/Mar/Nav`。这是**相对 7×3 基线缺的格**（不是“全表缺失”）。

| owner | 类型 | 行数 | 缺（特化@年代） | 额外 |
|---|---|---:|---|---|
| DC_ALL_NB | All-nations | 22 | — | **Nav@All** |
| US | 国 | 20 | Mot@80- | — |
| UK | 国 | 19 | Mot@80-、Air@80- | — |
| FR | 国 | 21 | — | — |
| RFA | 国 | 18 | Mar@All、Mar@81-85、Mar@80- | — |
| CAN | 国 | 17 | Mar@All、Mar@81-85、Mar@80-、Mec@80- | — |
| DAN | 国 | 9 | Mot@All、Air@All、Mar@All、Mot@81-85、Air@81-85、Mar@81-85、Mot@80-、Arm@80-、Mec@80-、Air@80-、Sup@80-、Mar@80- | — |
| SWE | 国 | 13 | Air@All、Mar@All、Mot@81-85、Air@81-85、Mar@81-85、Mot@80-、Air@80-、Mar@80- | — |
| NOR | 国 | 16 | Mar@All、Mar@81-85、Mot@80-、Air@80-、Mar@80- | — |
| JAP | 国 | 14 | Mar@All、Mot@81-85、Mar@81-85、Mot@80-、Arm@80-、Air@80-、Mar@80- | — |
| ANZ | 国 | 13 | Mar@All、Mot@81-85、Air@81-85、Mar@81-85、Mot@80-、Arm@80-、Air@80-、Mar@80- | — |
| **ITA** | 国 | **42** | — | 21 组重复两遍 |
| ROK | 国 | 18 | Arm@81-85、Arm@80-、Air@80- | — |
| HOL | 国 | 14 | Air@All、Mar@All、Air@81-85、Mar@81-85、Arm@80-、Air@80-、Mar@80- | — |
| ISR | 国 | 21 | — | — |
| YUG | 国 | 19 | Air@81-85、Air@80- | — |
| FIN | 国 | 16 | Air@All、Air@81-85、Mar@81-85、Air@80-、Mar@80- | — |
| SA | 国 | 17 | Mec@All、Mec@81-85、Mec@80-、Mar@80- | — |
| URSS | 国 | 21 | — | — |
| RDA | 国 | 18 | Mar@All、Mar@81-85、Mar@80- | — |
| POL | 国 | 21 | — | — |
| TCH | 国 | 18 | Mar@All、Mar@81-85、Mar@80- | — |
| NK | 国 | 21 | — | — |
| CHI | 国 | 21 | — | — |
| EURO | 联盟 | 21 | — | — |
| LAND | 联盟 | 18 | Mar@All、Mar@81-85、Mar@80- | — |
| NORAD | 联盟 | 21 | — | — |
| CMW | 联盟 | 21 | — | — |
| NSWP | 联盟 | 21 | — | — |
| SCAND | 联盟 | 21 | — | — |
| BLUEDRAG | 联盟 | 21 | — | — |
| NLGR | 联盟 | 16 | Mar@All、Air@81-85、Mar@81-85、Air@80-、Mar@80- | — |
| FINPOL | 联盟 | 21 | — | — |
| YUGVAK | 联盟 | 21 | — | — |
| REDDRAG | 联盟 | 21 | — | — |

### 4.1 ITA 的 21 对重复（全库唯一）

- ITA 有 **42** 行，拆成两段**完全一致**的 21 行：
  - `#121700–#121720`（`ValidCombinations` 下标 182–202）
  - `#121826–#121846`（下标 308–328）
- 每段都是完整 7×3：Cat All 的 7 个特化、Cat 81–85 的 7 个、Cat 80− 的 7 个（顺序 All→Mot→Arm→Mec→Air→Sup→Mar）。
- 两个 21 段的内容（owner、UnitType、Category 的每个值）逐行相同；除此以外没有第二个 owner 重复。
- 撤销/修改 ITA 的组合时要考虑**两段都动**；不要未经测试去重（TDC-04）。

### 4.2 行序规律

- owner 块顺序 = `ValidCombinations` 顺序：`DC_ALL_NB → US → UK → FR → RFA → CAN → DAN → SWE → NOR → JAP → ANZ → ITA → ROK → HOL → ISR → YUG → FIN → SA → ITA(第二段) → URSS → RDA → POL → TCH → NK → CHI → EURO → LAND → NORAD → CMW → NSWP → SCAND → BLUEDRAG → NLGR → FINPOL → YUGVAK → REDDRAG`。
- 每个 owner 块内部：**Cat All(7) → Cat 1981–85(7) → Cat 1980 and less(7)**，每段按 `All → Motorized → Armored → Mechanized → Airborne → Support → Marine`；缺格就跳过。
- `DC_ALL_NB` 的 21 条基础行之后，末尾追加 `#121539` `Naval × All`（列表 index 21）。
- 这个顺序是否被 UI 当作显示顺序、或只管数据可读，未知。

## 5. 引用关系：只被一个列表引用；与其他“牌组表”没有对象边

**入边扫描（全库所有对象的所有 List/MapList/Map 递归展开）：**

- 唯一来源：`TShowRoomDeckRuleManager #121517.ValidCombinations`，**672** 条 `ObjectReference`。
- 672 个目标 = 全部 TDeckConstraints；无重复；顺序 = id 升序 = 121518..122189；每个对象入度恰 1。
- 没有任何其它对象（unit、TDeckRulesModifier、TWargameNationDeck、TShowRoomNdfDeck、TUIWargameDeckConstraintManager、TDeckAttributes、TShowRoomDeckSerializer…）引用 TDeckConstraints。
- manager 自身 **0 入边**、是 **top-level** 对象（引擎按顶层单例读取，推测；数据只给出可达性）。
- **出边 = 0**：4 个字段里没有 ObjectReference（只有字符串和 hash）。所以「谁引用它 / 它引用谁」在本类是不对称的：只有 manager 列表 → 本类。

### 5.1 邻接的 manager 与 45 个 TDeckRulesModifier

| manager 字段 | 规模 | key 类型 | 值 / 含义 |
|---|---|---|---|
| `ValidCombinations` | 672 | — | `TDeckConstraints` 引用 → 本表全部实例 |
| `ModifiersForCountry` | 23 | country 字符串 | TDeckRulesModifier；**23 个全部 ActivationPoints=15** |
| `ModifiersForCoalition` | 11 | coalition 字符串 | TDeckRulesModifier；**11 个全部 ActivationPoints=10** |
| `ModifiersForAlliance` | 2（0/1） | Nationalite/阵营 | 2 个 **空** TDeckRulesModifier（零属性） |
| `ModifiersForUnitType` | 7 | UnitType hash | 6 个非 Naval：ActivationCost / SlotsAvailable / ExperienceBonus；Naval：#121514 只有 `IsNavalDeck=True` + Texture |
| `ModifiersForUnitCategory` | 2 | Category hash | 1980 and less→#121516 =10；1981 to 1985→#121515 =5；**没有 All / 1986+ key** |
| `DefaultActivationPoints` | 1 | — | **45** |
| `DefaultCostMatrix` | 9 Factory × 9 项 | Factory int | 例：3/6/9/10/13 = `[1,2,2,2,3,1,1,1,1]`；7 空军=`[1,2,3,4,5,1,1,1,1]`；12 海军全 0 |
| `DefaultSlotMatrix` | 9 Factory | Factory int | 每个 = 5 |

- 45 个 map 引用恰好覆盖全库 **45 个 TDeckRulesModifier**（无重复）：23 country + 11 coalition + 2 alliance（空）+ 7 UnitType + 2 Category = 45。
- 45 个里 **36 个**有 ActivationPoints（23+11+2）；Availability 34（23+11）；ActivationCost/SlotsAvailable/ExperienceBonus 各 6（6 个非 Naval 特化）；IsNavalDeck 1（Naval）；Texture 9。
- 社区 Toolkit 的公式：`budget = baseBudget + sum(pointAdjustments)`；`cardCost = max(minimumCost, baseCost + sum(costAdjustments))`；`availabilityFactor = product(1 + availabilityAdjustment/100)`；Naval 的最低费用 0，其余为 1（`parameters/decks.md` L31–43）。实测旁证：rd_mod SAHOL 新联盟牌组显示 **55 点** = 45 基线 + 10 联盟修正（`DECK_AND_FACTIONS.md` L52–53）。
- **关键**：约束表只决定「这个组合存不存在」；加成来自 `ModifiersFor*` 的同 key 同表项。两者之间没有指针——一个 token 在约束里有行、但 modifier map 里无 key（例如 1986+），或反过来，都可以存在；运行时怎么处理未测。

### 5.2 其他相邻表（都不是引用关系）

| 类 | 规模 | 与本类的关系 |
|---|---:|---|
| `TDeckRulesModifier` | 45 | 无直接引用；manager 的 5 个 `ModifiersFor*` 用同一套 token 做 key。45/45 被 manager 引用 |
| `TDeckAttributes` | 1 (#121331) | `UnitTypeList` 7（真特化，无 All）、`UnitCategoryList` 2（只列 1980−/1981–85）、`MapUnitCategoryToDate` 3（1980−→1980、1981–85→1985、1986+→1990）、`MapCoalitionToCountry` 11（无 JUCHE）、`MapFactionToCoalition` 2（7+4=11 联盟）、`MapFactionToCountry` 2（15+8=23 国，不含 DC_ALL_NB） |
| `TShowRoomDeckSerializer` | 1 (#122358) | `UnitTypes` 7、`Categories` 3（**含 1986+**）、`Coalitions` 12（**含 JUCHE**）、`CountriesNATO` 17、`CountriesPACT` 9；无对象指向本类 |
| `TShowRoomNdfDeck` | 6 | 预置牌组：本地字段 `ConstraintUnitType`（None×2、Naval×2、Armored×2）、`ConstraintCategory`（1986 and later×2、1980 and less×2）、`ConstraintCountry`（US、URSS）；**0 引用**本类，并用了本类没有的 `None`(976658470415)/`1986 and later` |
| `TShowRoomNdfDeckManager` | 1 (#122357) | `DecksByNation {0:[3],1:[3]}` → 上面 6 个 NdfDeck；与 TDeckConstraints 无关 |
| `TShowRoomNdfDeckPack` | 160 | 每个预置牌组的发包（MainUnit 等）；无本类引用 |
| `TUIWargameDeckConstraintManager` | 1 (#122190) | 只有 4 个 `TransTableReference` 图标（Country/Coalition/UnitType/Category 四轴）；不引用 TDeckConstraints，也不是校验器 |
| `TWargameNationDeck` | 936 | **0 边、0 token 共享**：934 个有 `UnitLimitations`（6,457 条→TLimitationPerUnit），5 个有 EndOfMissionRules；BGTitleToken 914 / DescriptionToken 914 / TitleToken 13。是战役/预置战斗群的每单位数量上限表（如 “5th CMBG”） |
| `TLimitationPerUnit` | 3,881 | 只被 TWargameNationDeck.UnitLimitations 引用（6,457 条）；与本类无关 |
| `TWargameDecks` | 1 (#121471) | `DecksByMission`/`DefaultDeckByNation` → TWargameNationDeck；与本类无关 |
| `TShowRoomDeckSerializer.OtanUnitIds/PactUnitIds` | 1,499 / 982 | 国家牌组可选单位序号表；与 TDeckConstraints 无引用（单位条件另在 unit 侧） |

**TL;DR**：`TDeckConstraints` 的“谁引用我”= `TShowRoomDeckRuleManager.ValidCombinations`；它不引用任何对象；`TDeckRulesModifier` 和 `TWargameNationDeck` 都不引用它（前者只通过 manager map 的 key 间接配对，后者走 TLimitationPerUnit 的另一套体系）。

## 6. 怎么用 / 怎么改

### 6.1 读法

1. 找顶层 `TShowRoomDeckRuleManager #121517`；`ValidCombinations[672]` 就是全部。
2. 每行解 3 个值：owner（Country 或 Coalition 字符串）、UnitType（hash→.dic）、Category（hash→.dic）。
3. 组合（owner, UnitType, Category）在**白名单**里 ⇒ 该 owner 牌组可同时选该特化与该年代；不在 ⇒ 不可选（运行时待 TDC-01）。
4. 别去单位页找本类：它不是 module，不在 `TUniteAuSolDescriptor.Modules` / company 链里。

### 6.2 改法配方（NDF 级）

| 想做什么 | 改哪里 / 顺序 | 不要做什么 |
|---|---|---|
| 给某国加一格（例：US×Mot×1980−） | 克隆 `#121541`（US×Mot×All）→ 只改 `Category=62505953911361` → append 引用到 `#121517.ValidCombinations` | 不要改 `#121541` 原对象（US 的 All 档会丢）；不要只新建对象不 append |
| 撤回一格 | 从 `ValidCombinations` 移除对应引用；不要删 object 引用后又不管 | 只删对象不删引用（悬空）；只改字段不删引用（该 owner 的旧格被替换） |
| 改 owner | 克隆整块（某国/联盟全部行），把 Country/Coalition 改为新码，append；同步 `TDeckAttributes` / Serializer / Modifiers 对应表 | 原行原地改 (除非就是要改那个 owner)；漏改相邻表 |
| 新联盟（SAHOL 模式） | 克隆 donor 联盟（NLGR）的 **16** 行 → 改 `Coalition=SAHOL` → append；新增 `ModifiersForCoalition` 条目（克隆 NLGR 的 TDeckRulesModifier）；`MapCoalitionToCountry`、`MapFactionToCoalition`、`TShowRoomDeckSerializer.Coalitions`、旗帜/UI 另配 | 只加 TDeckConstraints（缺 modifier/map/serializer 时不可用/显示不对）；用 0 行的 JUCHE 当模板 |
| 新国家 | 同「新联盟」+ `CountriesNATO/PACT`、`MapFactionToCountry`、`ModifiersForCountry`、单位 `MotherCountry`、公司/单位选择器等（rd_mod `--with-russia` 是失败候选：静态追加不够，EXE 原生国家索引容量有限） | 以为只加 TDeckConstraints 就能用新国家 |
| 改点数/卡位/费用/经验/可用量 | `#121517.DefaultActivationPoints` / DefaultCostMatrix / DefaultSlotMatrix / `ModifiersFor*`→TDeckRulesModifier 的相应字段（ActivationPoints、ActivationCost、SlotsAvailable、ExperienceBonus、Availability、IsNavalDeck） | 试图在 TDeckConstraints 找数值；只改约束行就想改点数 |
| 加一个新特化 | 新 hash 同步：`TDeckAttributes.UnitTypeList`、Serializer.UnitTypes、`ModifiersForUnitType`（新 TDeckRulesModifier）、单位 `UnitTypeTokens` 与 `Filters[3]`，最后才在本表加行 | 只加本表行；忘记单位侧两个 token 副本；往 UnitTypeList 里加 All 哨兵 |
| 加一个新年代 | 新 hash 同步：`TDeckAttributes.UnitCategoryList`/`MapUnitCategoryToDate`、Serializer.Categories、`ModifiersForUnitCategory`、单位 `Filters[2]`/ProductionYear，最后加行；1986+ 是否可这么开见 TDC-03 | 直接把 Category 改成 62505953911425 就以为能用 |

### 6.3 代码层面（本仓）

- 本仓的 `/unit` 对象页/`assemble_model.py` 是 unit/module 图；TDeckConstraints 不在里面（没有从 unit 到它的引用边），所以不要给 unit 加“DeckConstraint”模块。
- 若要在本仓做 NDF 级编辑，用 `TShowRoomDeckRuleManager` 的列表增删 + clone；`core/ndf_build.py` / `core/ndf_edit.py` / `core/ndf_container.py` 支持克隆/标量写回（流程见 `docs/modules/EXPERIMENT_LOG.md` 的 EXP-01，但 TDeckConstraints 的改法未实测）。
- 只读核对用 `core/ndf_explore.py`（`class-objs TDeckConstraints` / `object`）与 `core/schema_audit.py` 的 `.dic` 解码。

## 7. 坑（按危险度）

1. **不是数值表**：只有一个 3 元组 whitelist。点数/卡位/经验/单位上限不在本类。要改预算，去 `DefaultActivationPoints`/`TDeckRulesModifier`。
2. **一行的不变量**：`{Country,UnitType,Category}` 或 `{Coalition,UnitType,Category}`，Country/Coalition **二选一**（449+223=672）；每行恰好 3 字段。schema 不强制这个不变量，手改容易造出四字段/空 owner。
3. **ITA 重复 21 对**：`#121700–#121720` 与 `#121826–#121846` 完全相同；单改/单删一套不生效。不要无测试去重。
4. **`All (no bonus)` 两轴同 hash** `4000379085411852`：UnitType 108 + Category 235 = 343 次，全库只在 TDeckConstraints。写 UnitType=它是“无特化”；写 Category=它是“无年代奖励”。它不在 `UnitTypeList`/`UnitCategoryList`，也没有 modifier。
5. **没有 1986 and later 行**：`62505953911425` 在单位 Filters[2]、Serializer.Categories、NdfDeck 里有，但 TDeckConstraints 0 行、`ModifiersForUnitCategory` 无 key。别把 4 档当默认；是否/怎样启用见 TDC-03。
6. **本类没有对象共享**：672 行入度全是 1（唯一 manager 列表）。改值只影响该 owner 的该格（ITA 例外）。但**授权/撤权都要操作列表**：删对象不删引用→悬空；新建对象不 append→死对象。
7. **`DC_ALL_NB` 不是国家**：22 行（7×3 + Naval×All）；Toolkit 叫 “All nations” scope；不在 `MapFactionToCountry`；不要写进单位 `MotherCountry`。它是否对所有国家通配/全局门**未证**（见 §10、TDC-02）。
8. **Naval 的唯一行** `#121539` `DC_ALL_NB×Naval×All`；没有其它 owner/年代的 Naval 行。Naval 的 modifier `#121514` 只有 `IsNavalDeck=True`+Texture，没有点数/卡位/经验数值。
9. **行存在≠单位可用**：单位是否在该特化/年代可选用 `unit.UnitTypeTokens` + `TTypeUnitModuleDescriptor.Filters[3]` / `Filters[2]` 决定；TDeckConstraints 不引用任何单位。
10. **约束与奖励分开维护**：country 23 个 modifier 全 `ActivationPoints=15`；coalition 11 个全 10；年代 1980→10、1981–85→5、All 无；UnitType 特化在 modifier 里给卡位/费用/经验（6 个非 Naval），Naval 标记 IsNavalDeck。改约束不会自动改奖励，反之亦然。
11. **JUCHE** 只在 `Serializer.Coalitions`（12 个）里出现，不在 TDeckConstraints / ModifiersForCoalition / MapCoalitionToCountry / MapFactionToCoalition。别把它当第 12 个可用联盟。
12. **预置牌组（TShowRoomNdfDeck）另一套轴**：`ConstraintUnitType=None/Naval/Armored`、`ConstraintCategory=1986 and later/1980 and less`、`ConstraintCountry=US/URSS`，无引用，含本类没有的 `None`(976658470415) 与 1986+；别抄进本类。
13. **`TUIWargameDeckConstraintManager #122190`** 名字像校验器，实际只有 4 个 TRAN 图标（Country/Coalition/UnitType/Category 四轴），不引用本类、不校验。别被类名误导。
14. **`TWargameNationDeck` 无关**：936 个是战役/预置战斗群；934 个的 `UnitLimitations`→`TLimitationPerUnit`（6,457 条），5 个 EndOfMissionRules；无本类引用、无 token 命中。其 `BGTitleToken`（5th CMBG 等）是战斗群名。要改预置战役单位数量去 TLimitationPerUnit。
15. **样例索引陷阱**：schema_reference / UNIT_SCHEMA 的 Country/Coalition samples 是字符串池索引（29885=DC_ALL_NB, 343=US, 344=UK, 29874=EURO, 29878=LAND, 29879=NORAD）；BigMek audit 的 UnitType/Category 自动释义错误。
16. **类型别混**：Country/Coalition 用字符串池字符串（TableString）；UnitType/Category 用 u64 LocalisationHash 数值。不是显示文本。
17. **同步邻表**：加/改 Country、Coalition、UnitType、Category 都需要改 `TDeckAttributes`、`TShowRoomDeckSerializer`、`TShowRoomDeckRuleManager.ModifiersFor*` 甚至单位侧；country_probe.py 是标准范例（但它只动现有 token/政治表，不涉及新特化/新年代）。
18. **不按 single owner 假设全表**：DC_ALL_NB、23 国、11 联盟分块；85 个基础格缺失（例如 US 缺 Mot@1980−，DAN 只开 9 组）。拿一国行推断全库会错。
19. **不在 unit 对象图**：T-34 的 25 条 Modules 里没有它；`/unit` 面包屑不会到它。若要编辑，请走 manager 的 `ValidCombinations` 列表。

## 8. 证据（数字如何得到）

- **数据库**：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6B829A65…9DC2C8`；`core.ndf` 只读解析：375 类 / 126,019 对象 / 30,362 字符串。TDeckConstraints=672，class index=357，对象 121518–122189 连续、全部非 top-level（`top_objects` 里 0）。
- **属性**：4 个声明（PROP id 1948 Country、1949 UnitType、1950 Category、1951 Coalition）；无 debug/short name；属性集合只有 449 `{Country,UnitType,Category}` + 223 `{Coalition,UnitType,Category}`。
- **引用**：全库属性递归（List/MapList/Map）扫描 → 入边仅 `TShowRoomDeckRuleManager #121517.ValidCombinations` 的 672 条；unique=672、顺序==id 升序、每个入度=1；其它类/属性=0；出边 ObjectRef=0。manager 是 top-level、0 入边。
- **解码与计数**：us .dic 325 文件/11,992 key：UnitType 8（108/107/103/102/96/86/69/1）、Category 3（235/226/211）、Country 24 标签、Coalition 11 标签（数字见 §3）。`Country` 23 个真实码与 `MotherCountry` 23 个值、Serializer 的 23 个值集合一致。
- **owner 分布**：35 owner；行数 min 9 / max 42、mean 19.2 / median 20；16 owner 完整 21 组、18 owner 缺 1–12 格、DC_ALL_NB 22；unique(owner,UT,Cat)=651；35×21 基线缺 85；ITA 21 对重复；所有 owner 都有 3 个 Category 和 All UT。
- **词表复用**：完整 `cross_use` 在 JSON（Armored 例：TDeckConstraints 102 / UnitTypeTokens 1,526 / TTypeUnit.Filters 1,540 / TUniteDescriptor 23 / UnitTypeList 1 / ModifiersForUnitType 1 / Serializer 1 / NdfDeck 2；1980− 例：TDeckConstraints 211 / Filters 1,298 / ModifiersForUnitCategory 1 / UnitCategoryList 1 / Serializer 1 / NdfDeck 2；1986+：TDeckConstraints 0 / Filters 586 / NdfDeck 2 / Serializer 1 / MapUnitCategoryToDate 1）。All 哨兵 4000379085411852 全库 343 次、只在本类。
- **manager/modifier**：9 字段（见 §5.1）；45 个 TDeckRulesModifier 全部（45/45 unique）被 manager map 引用；23 country 全 15、11 coalition 全 10、2 年代 10/5、2 alliance 为空对象；6 个非 Naval UnitType modifier 带 ActivationCost/SlotsAvailable/ExperienceBonus；Naval #121514 IsNavalDeck=True；DefaultActivationPoints=45；DefaultCostMatrix 9×9；DefaultSlotMatrix 9 键=5。
- **TDeckAttributes #121331 / TShowRoomDeckSerializer #122358**：UnitTypeList 7、UnitCategoryList 2、MapUnitCategoryToDate 3、MapCoalitionToCountry 11；Serializer UnitTypes 7、Categories 3、Coalitions 12（含 JUCHE）、CountriesNATO 17、CountriesPACT 9。
- **TShowRoomNdfDeck 6 个**：ConstraintUnitType None×2/Naval×2/Armored×2；ConstraintCategory 4/6（1986 and later×2、1980 and less×2，另 2 个未写）；ConstraintCountry 2 个（US Battlegroup、URSS Soviet Battlegroup）；Nationality=1 有 3 个（REDFOR Starter/Naval + Soviet Battlegroup）；另 2 个 BLUFOR Starter/Naval 既无 Country 也无 Nationality；UnitPacks 全部有；0 条引用 TDeckConstraints。**TUIWargameDeckConstraintManager** #122190：4 个 TRAN 图标，无 refs。
- **TWargameNationDeck 936**：refs only TLimitationPerUnit 6,457 + TWargameDeckEndOfMissionRules 5；UnitLimitations 934、BGTitleToken 914、DescriptionToken 914、TitleToken 13、EndOfMissionRules 5；0 TDeckConstraints ref / 0 token 命中。`TLimitationPerUnit` 3,881 个只被 NationDeck 引用。
- **RTTI/EXE（只读）**：`archive/shelved/reverse_engineering/re_rtti.txt` L8143–8175 有 `TDeckConstraints`/`TShowRoomDeckRuleManager`，L8143/8144 显示 `evector<refptr<TDeckConstraints>>`；L8149/8155/8159 显示 `TFastHashMap<TFastToken|TLocalisationToken|W4Type(TWargameNationalite), refptr<TDeckRulesModifier>>`。`re_xrefs.pkl`：`"ValidCombinations"` xref 0xbf13ab；`"DC_ALL_NB"` 5 个 xref（0x122e5f0、0x122e6b8、0x123c279、0x123c376、0x123c3ce）。**没有**继续反编译出精确匹配算法（仅证原生消费）。
- **社区**：Toolkit `parameters/decks.md`（L18–53：基线/修饰器/公式/Unrestricted/Naval）；`guides/decks.md`（L22：Combinations permits country/coalition, specialization, and era selections）；`tutorials/decks/availability.mdx`（caption 用 “All nations scope”；要求设置 required specialization and era pairs）；`screenshots/decks/combinations.png`（#CatB Before 1985 + All nations ▼ 时，7 个 Specialization 勾选，Naval 未勾）；rd_mod `DECK_AND_FACTIONS.md`（SAHOL：从 NLGR 复制 16 条组合 + 加成，实机 NEW deck 显示 55 点）与 `country_probe.py`（L63–78 的克隆/改 owner/append 配方）；`deck_rules.py`/`deck_layout.py` 的 ActivationPoints 公式。ResidentMario 手册全文无 TDeckConstraints/ValidCombinations（0 命中），只描述单位层 `MaxPacks`/`MaxDeployableAmount`/`Filters[2]/[3]`/`UnitTypeTokens`。
- **取样陷阱**：schema_reference 的 TableString 样例是索引（见 §2）；BigMek audit 的自动 UnitType/Category 释义错。两者都不能直接当语义证据。

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 要验证什么（提要） | 结果 |
|---|---|---|
| **TDC-01** row-gate-add-remove | 克隆 `#121541` 改 Category 为 1980− 并 append → 看 US 是否多出 Motorized@1980−；从列表移除 `#121546`（US×Marine×All）引用 → 看它是否消失。验证「列表行存在=白名单、对象存在但未引用=无效」。 | not_run |
| **TDC-02** DC_ALL_NB-scope-semantics | 原版 US 是否可选 Naval（唯一行 `#121539`）；移除 `#121539` 后是否消失；克隆它改 Category=1980− 看是否让各国都出现在 1980 档；移除 `#121519`/`#121518` 看国别行是否受影响。判定 DC_ALL_NB 是通配/全局门 vs 仅 scope。 | not_run |
| **TDC-03** 1986-category-has-no-rows | 原版是否能在组牌器选 “1986 and later”；给 US 克隆 `#121546` 改 Category=62505953911425 后是否出现；再试补 `ModifiersForUnitCategory`。判定它只是单位/NdfDeck 桶还是可启用第 4 档。 | not_run |
| **TDC-04** ITA-duplicate-rows | 只移第二段 ITA 21 行（`#121826–#121846`）→ 看 ITA 组合是否还在；再移第一段 → 看是否全失/部分失；只改一套字段看另一套是否仍按旧值授权。 | not_run |
| **TDC-05** points-come-from-modifiers | 读 US×All×All（45+15=60）、US×All×1980−（45+15+10=70）、EURO×All×All（45+10=55）的预算；增删 TDeckConstraints 行确认预算不变；再改 `#121472` ActivationPoints 确认预算随 TDeckRulesModifier 变。 | not_run |
| **TDC-06** JUCHE-unlisted-coalition | 原版找 JUCHE 是否可选；克隆 NLGR 16 行，Coalition 改为 JUCHE，补 Modifier/MapCoalitionToCountry/Serializer 后再看是否出现。判定是未启用占位还是要全套数据。 | not_run |

（每条的完整 `what` 见 JSON `tests`；`status` 均 `not_run`，`result` 均为“未运行（not_run）”。）

## 10. 未解问题（open questions）

1. **`DC_ALL_NB` 的真实引擎语义**：是“所有国家通配入口”、与国别/联盟行求并/求交的全局门，还是仅编辑/展示 scope？Toolkit 称 “All nations”，唯一 Naval 行在它名下；但国别行仍有 85 格缺失（若通配则缺失没意义），且 rd_mod 新联盟 SAHOL 仍逐条克隆 NLGR 16 行。→ TDC-02。
2. **ITA 的 21 对重复** 是有意（DLC/双身份）还是笔误？单删一套是否无效/UI 是否重复显示？→ TDC-04。
3. **1986 and later** 在 Serializer.Categories、Filters[2]、MapUnitCategoryToDate、TShowRoomNdfDeck 里有，但本类 0 行、无 ModifiersForUnitCategory key；是否能在组牌器选择？若不能，是否只是预置 NdfDeck 与单位年的桶？→ TDC-03。
4. **JUCHE** 为何在 Serializer.Coalitions（12）里但四张相关表全无它？是遗留/DLC 未完成/别处启用？→ TDC-06。
5. **精确匹配算法** 未反汇编：很可能是 `(Country|Coalition, UnitType, Category)` 精确查找；是否 OR 上 DC_ALL_NB 通配、扫描顺序/重复行哪条生效、列表顺序是否影响 UI，未知。
6. **异常形状** 的引擎行为未知：同时写 Country+Coalition、两字段都空、未知 UnitType hash、Category=1986+、给不在国表的国家加行——原版无样本、schema 也不阻止；引擎忽略/报错/崩未测。
7. **约束行是否必须配 TDeckRulesModifier** 才能被选？例如加 1986+ 约束但无 modifier（是否能选、显示 no bonus？）；反过来有 modifier 无约束行如何？仅能据 Toolkit 推断。
8. **校验时机**：删除行只影响组牌 UI，还是加载旧牌组/存档/联机也会重验？被撤权的旧牌组会报错还是照常？未知。
9. **Category 与单位筛选的耦合**：年代档读 `TTypeUnitModuleDescriptor.Filters[2]` 还是 `ProductionYear`？旧档 TU-T3 未跑；本类只说“允许这个年代档”。
10. **`All (no bonus)` UnitType 哨兵** 不在 UnitTypeList；若清掉某个 owner 的 All 行，是否还能建“无特化”牌组？未测。
11. **`All (no bonus)` Category** 是否就是 Toolkit 的 unrestricted era（忽略年份限制和奖励）？Toolkit 没给 hash 对应，是推断。
12. **ModifiersForAlliance 的 2 个空 TDeckRulesModifier** 与 Nationalite(0/1) 的关系、是否有意占位（属邻表，不是本类）。
13. TDeckConstraints 是否有运行时缓存/哈希索引（EXE 只见到 `DC_ALL_NB` 的 5 个字符串 xref，未进一步反编译）；对动态新增 672+ 行/重排的容量限制未知。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）。
- `data/reports/schema_reference.json` → `TDeckConstraints` 及邻表 `TShowRoomDeckRuleManager` / `TDeckRulesModifier` / `TDeckAttributes` / `TShowRoomDeckSerializer` / `TShowRoomNdfDeck` / `TWargameNationDeck` / `TUIWargameDeckConstraintManager` / `TLimitationPerUnit`。
- `docs/UNIT_SCHEMA.md` §TDeckConstraints L260–267、§TShowRoomDeckRuleManager L246–258、§TDeckRulesModifier L234–244、§TShowRoomNdfDeck L424、§TWargameNationDeck L291、§TDeckAttributes L615、§TShowRoomDeckSerializer L619。
- `docs/NDF_DATA_GRAMMAR.md` §4.6 L372–413（7 特化 token / 年代 token / ValidCombinations 672）、§4.7 L415–441（Factory 9 分区）、§4.9 L472–489（unit.Category 1–6 遗留字段）。
- `docs/modules/05-identity-logic.md` L55–64、L292–293；`docs/modules/00-overview.md` L63–65。
- `docs/modules/deep/TTypeUnitModuleDescriptor.md` L112、L125、L138–140、L271、L296；`TUniteAuSolDescriptor.md` L158、L335、L353、L361、L386；`TModuleSelector.md`（单位对象图示例）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md` L18–53；`guides/decks.md` L12–30；`tutorials/decks/availability.mdx` L9–20；`tutorials/decks/era.mdx`、`specialization.mdx`、`coalition.mdx`；`src/assets/screenshots/decks/combinations.png`。
- `archive/research/rd_mod-src/development/docs/DECK_AND_FACTIONS.md` L20–23、L37–59、L62–78；`development/tools/runtime/country_probe.py` L52–78；`development/tools/controller/deck_rules.py` L13–46；`development/tools/runtime/deck_layout.py` L90–107。
- `archive/shelved/bigmek_data/schema/component_audit.json` → `details.TDeckConstraints`（count 672、真 Country/Coalition 样例；自动语义注释有误）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L8143–8175；`re_xrefs.pkl` + `data/orig/WarGame3.exe.orig`（字符串 xref：ValidCombinations 0xbf13ab；DC_ALL_NB 0x122e5f0/0x122e6b8/0x123c279/0x123c376/0x123c3ce）。
- `https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex`（社区手册；TDeckConstraints 0 命中，只提供单位层 MaxPacks/Filters 语义）。
- `core/schema_audit.py` L52–73（.dic 解码）与 `core/schema_reference.py` L505–523（TableString 样例未解码的原因）。
- `data/ndf/everything.ndfbin` SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`（全部计数的唯一数据基准）。
