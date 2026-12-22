# TShowRoomDeckSerializer · 展示厅牌组序列化器（组牌码槽位表 + 单位编号池）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-showroomserializer` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 值 / EXE 反射 = 只读全量复算；运行时语义未实机）
>
> 机器可读版：[data/modules/deep/TShowRoomDeckSerializer.json](../../../data/modules/deep/TShowRoomDeckSerializer.json)。数据源：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性）。只读分析：未启动游戏、未改 NDF、未改其它文件。
>
> 口径：本类 **没有** import（`0x09+0xAAAAAAAA`）字段 —— 11 个属性全是内联 `List` / `MapList`（Int32 / TableString / LocalisationHash / ObjectReference）。E-001 的 IMPR 纠正不改变本类的任何值。

## 0. 一句话

**`TShowRoomDeckSerializer` 是牌组导出/导入码（`@…`）的全局槽位表与编号池**：唯一实例 **#122358**（class 362，top-level，11/11 属性全写，**0** 条 ObjectReference 入边，不在 EXPR），保存国家（17/9）、联盟（12）、特化（7）、年代（3）、阵营（[0,1]）五组码值词表，以及 **OtanUnitIds 1,499 / PactUnitIds 982** 的「11-bit 单位号 → 单位」MapList；另有 `MaxNbSuperTransports=16`、`MaxNbTransports=32`、`MaxExperienceLevel=5` 三个解码上限。它**不是牌组**：预置牌组在 `TShowRoomNdfDeck`，合法性在 `TDeckConstraints` + `TShowRoomDeckRuleManager`，加成的数值在 `TDeckRulesModifier`。

## 1. 身份与对象图位置

| 项目 | 值 |
|---|---|
| class | `TShowRoomDeckSerializer`（class index **362**） |
| 实例 | **1**：`#122358`，`top=True`，11 个属性全写（11/11） |
| 原生类型 | RTTI `Eugen::IA::TShowRoomDeckSerializer` + `TSingleton<...,0a>`（re_rtti.txt L8276–8277） |
| 名字 / GUID | **无** `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId` |
| 定位 | `class-objs TShowRoomDeckSerializer` 或 `by_id[122358]`；`/unit` 的 unit→module 图到不了它 |
| EXPR | **不在** 15,874 个导出路径/对象槽里（「Serializer」路径 0 条） |
| TOPO | 在（top-level），靠 TSingleton 类型/名（不是 EXPR 名）被引擎取 |
| 入边 | **0**（126,019 对象、所有属性递归（含 MapList 的 key 位置）全扫） |
| 出边 | **2,481** = OtanUnitIds 1,499 + PactUnitIds 982 → **2,226** 个不同目标（2,203 `TUniteAuSolDescriptor` + 23 FOB `TUniteDescriptor`） |
| 邻接 | `#122357` `TShowRoomNdfDeckManager`（top）│ `#122358` 本类（top）│ `#122359+` `TDynamicCampaignEventDescriptor`（top） |
| 对象字节 | 解压后 OBJE 偏移 **18,091,883**，长 **60,124 B**，下一个对象 18,152,007（PROP 1967–1977，实例属性顺序=声明顺序） |

```text
[无 ObjectReference 入边]           TShowRoomDeckSerializer #122358 (top-level, TSingleton)
                                   ├─ Nationalities [0,1]             ──► 2-bit faction
                                   ├─ CountriesNATO [17] / CountriesPACT [9] ──► 5-bit country
                                   ├─ Coalitions [12]                  ──► 5-bit coalition
                                   ├─ UnitTypes [7]                    ──► 3-bit specialization (7=无)
                                   ├─ Categories [3]                   ──► 2-bit era
                                   ├─ MaxNbSuperTransports 16 / MaxNbTransports 32 / MaxExperienceLevel 5
                                   ├─ OtanUnitIds MapList[1499] ──► 1,482 AuSol + 17 FOB
                                   └─ PactUnitIds MapList[982]  ──►   973 AuSol +  9 FOB
                                                   │
                                                   └── 2,481 refs → 2,226 distinct targets（共享单位；不拥有它们）
```

**它不是** `TShowRoomNdfDeck`（6 副预置牌）、`TShowRoomNdfDeckPack`（160 包）、`TDeckConstraints`（672 行合法性）、`TShowRoomDeckRuleManager`（规则/加成索引）或 `TDeckRulesModifier`（45 个数值包）。这些类与本类 **0 条 ObjectReference 边**，只按值共享 token / 键；改一边不会自动改另一边。

## 2. 全量账目

### 2.1 11 个声明属性（`schema_reference.objects=1`，全部 1/1 使用）

| # | 属性 | 类型（NDF） | prop_id | 实测值 / 规模 |
|---:|---|---|---:|---|
| 1 | `Nationalities` | List\<Int32> | 1967 | `[0, 1]` |
| 2 | `CountriesNATO` | List\<TableString> | 1968 | 17 项（见 2.2） |
| 3 | `CountriesPACT` | List\<TableString> | 1969 | 9 项 |
| 4 | `Coalitions` | List\<TableString> | 1970 | 12 项 |
| 5 | `UnitTypes` | List\<LocalisationHash> | 1971 | 7 项 |
| 6 | `Categories` | List\<LocalisationHash> | 1972 | 3 项 |
| 7 | `MaxNbSuperTransports` | Int32 | 1973 | **16** |
| 8 | `MaxNbTransports` | Int32 | 1974 | **32** |
| 9 | `MaxExperienceLevel` | Int32 | 1975 | **5** |
| 10 | `OtanUnitIds` | MapList\<UInt32 → ObjectReference> | 1976 | **1,499** 对 |
| 11 | `PactUnitIds` | MapList\<UInt32 → ObjectReference> | 1977 | **982** 对 |

- `schema_reference.json` 的 samples 对字符串字段显示的是**字符串池索引**（343/347/6415…），不是字面值；对 List 只显示 `List[n]`。以下均按 `n.strings[...]` 解码。
- 这 11 个名字/属性只在本类声明（PROP 1967–1977 连续）。
- 全部属性、无缺省；**无** `ClassNameForDebug`、`_ShortDatabaseName`、`DescriptorId`。

### 2.2 五组码值词表（顺序 = 下标 = 码值，不要当集合）

**`Nationalities` = `[0, 1]`**
0=BLUFOR/NATO，1=REDFOR/PACT（TWargameNationalite；RTTI 为 `evector<TWargameNationalite::Type>`）。与 `TDeckAttributes.MapFactionToCountry` 的 key、`TShowRoomDeckRuleManager.ModifiersForAlliance` 的 key、单位 `Nationalite` 同口径。**不是国家表**。

**`CountriesNATO`（17）**
`0 US, 1 UK, 2 FR, 3 RFA, 4 CAN, 5 DAN, 6 SWE, 7 NOR, 8 ANZ, 9 JAP, 10 ROK, 11 HOL, 12 ISR, 13 FIN, 14 YUG, 15 SA, 16 ITA`
- 字符串池索引：US 343 / UK 344 / FR 345 / RFA 6415 / CAN 5995 / DAN 350 / SWE 351 / NOR 352 / ANZ 357 / JAP 356 / ROK 354 / HOL 358 / ISR 359 / FIN 360 / YUG 361 / SA 362 / ITA 363。
- 集合 = `TDeckAttributes.MapFactionToCountry[0]` 的 15 国 **∪ {FIN, YUG}**；但**顺序不同**（FIN、YUG 插在 ISR 之后、SA/ITA 之前）。
- 5-bit country 字段 = 本表下标；**长度 17 被当作「无国家」槽**（联盟牌组：社区 Commonwealth 码 country=17），17 之后的 18..31 未用。**「All (no bonus)」的选项目前无法从码里识别**：社区 Botswana 的 All 牌组 c=15（=SA），纯 SA 国家牌组也是 15（见 §3、§10）——不要把 c=15 直接当 SA 国家牌组。

**`CountriesPACT`（9）**
`0 RDA, 1 URSS, 2 POL, 3 TCH, 4 CHI, 5 NK, 6 FIN, 7 YUG, 8 SWE`
- 字符串池索引：RDA 346 / URSS 347 / POL 348 / TCH 349 / CHI 355 / NK 353 / FIN 360 / YUG 361 / SWE 351。
- 集合 = `MapFactionToCountry[1]`（8 国）**∪ {SWE}**，顺序也不同（FIN/YUG/SWE 挪到末尾）。
- 5-bit 字段 = 下标；`9` 推测同样是「无国家」槽（未取到 PACT 联盟码样本）。
- 与 NATO 并集 = **23** 国（FIN/YUG/SWE 双列；其余 20 国单列），恰等于单位 `MotherCountry` 的 23 个值。

**`Coalitions`（12）**
`0 EURO, 1 SCAND, 2 CMW, 3 BLUEDRAG, 4 REDDRAG, 5 NSWP, 6 LAND, 7 JUCHE, 8 NORAD, 9 NLGR, 10 FINPOL, 11 YUGVAK`
- 5-bit coalition 字段 = 下标；**长度 12 =「无联盟」槽**（国家牌组：社区 Botswana 码 coalition=12；rd_mod 加 SAHOL 后长度 13，其导出码 coalition=13）。
- 顺序 = `TShowRoomDeckRuleManager.ModifiersForCoalition` 的 11 个 key 顺序 **把 JUCHE 插在 LAND 之后（下标 7）**；`TDeckAttributes.MapCoalitionToCountry` 是同一 11 联盟的**不同顺序**。
- **JUCHE 只在本表出现 1 次**：TDeckAttributes 的 map、RM.ModifiersForCoalition、ValidCombinations、TDeckConstraints 全部没有它 —— 原版不能当第 12 个可用联盟。

**`UnitTypes`（7）**
| 下标 | 名称 | LocalisationHash |
|---:|---|---:|
| 0 | Motorized | 976660035166 |
| 1 | Armored | 4000399303472732 |
| 2 | Support | 976660060122 |
| 3 | Marine | 62506242455587 |
| 4 | Mechanized | 4000399501350027 |
| 5 | Airborne | 62506242979595 |
| 6 | Naval | 62506243794138 |

- 逐项同序 = `TDeckAttributes.UnitTypeList` = `TShowRoomDeckRuleManager.ModifiersForUnitType` 的 key。
- 3-bit `specialization` = 下标 0..6；**7 = 无特化（不在表内）**：社区 Commonwealth「无特化限制」牌组 specialization=7；rd_mod SPECIAL 导出码也是 7。Botswana 码 specialization=0，页面写 deck type=**Motorized** → 0=Motorized 有实证。
- `All (no bonus)` 4000379085411852 **不在**本表（只在 TDeckConstraints 343 次）；`None` 976658470415 也只在 TShowRoomNdfDeck（2 次）。

**`Categories`（3）**
| 下标 | 名称 | LocalisationHash | MapUnitCategoryToDate |
|---:|---|---:|---:|
| 0 | 1980 and less | 62505953911361 | 1980 |
| 1 | 1981 to 1985 | 62505953911366 | 1985 |
| 2 | 1986 and later | 62505953911425 | 1990 |

- 逐项同序 = `TDeckAttributes.MapUnitCategoryToDate` 的 key。
- 2-bit `era`：社区 Botswana '85 码 era=1（页面 Era: pre-1985）→ 1=1981 to 1985；Commonwealth 通用码 era=2（页面 Era: All (no bonus) / 不限制年代）→ **2=1986 and later = Category A / 默认不限年代**（Toolkit：unrestricted era 忽略年限与加成）。era=0 推定为 1980 and less（未取到干净的 CatC 码样本；见 §10）。
- TDeckConstraints 里 **1986+ 0 行**、`ModifiersForUnitCategory` 无 key（因此 era=2 无约束/无加成）；1980− 与 1981–85 分别有 211/226 行与 +10/+5 分。
- `TShowRoomNdfDeck.ConstraintCategory` 也使用 1986+（2 次），但其内容不受约束（见该档）。

### 2.3 单位编号池（两张 MapList）

| 指标 | `OtanUnitIds` | `PactUnitIds` |
|---|---:|---:|
| 键数 | **1,499** | **982** |
| 键类型 / 范围 | UInt32，1..1499 | UInt32，1..982 |
| 连续 / 升序 / 唯一 | 是 / 是 / 是 | 是 / 是 / 是 |
| distinct 目标 / 重复 | 1,499 / 0 | 982 / 0 |
| 存储 class ≠ 实际 | 0 | 0 |
| 悬空 | 0 | 0 |
| `TUniteAuSolDescriptor` | **1,482** | **973** |
| `TUniteDescriptor`（仅 FOB） | **17** | **9** |
| 下一空闲键 | **1500** | **983** |
| 并集 / 交集 | 2,226 / 255 | 同 |

- 键是 **UInt32 (0x03)**（RTTI：`TFastHashMap<unsigned int, TUniteDescriptor*>`；旧档常写 Int32，按实测改）。每个 MapList 项 24 B = key（0x03 + u32，8 B）+ ObjectReference（0x09 + 0xBBBBBBBB + u32 id + u32 class id，16 B）。Otan 的 value 区 8+1499×24 = 35,984 B；Pact 8+982×24 = 23,576 B。
- **Otan 的组成**：CountriesNATO 17 国的全部 AuSol 1,483 个 **− `Unit_HEMTT_E3` #113400**（ShowInMenu 全 False；US）= 1,482；其中包含 ShowInMenu 全 False 的 `Unit_Mirage_IIIE2Z_SA` #113417（key 1388；不在 TAllUnits）；包含 FIN/YUG/SWE/SA 的单位；17 个 FOB（每国 1 个）。
- **Pact 的组成**：CountriesPACT 9 国全部 972 个 AuSol **+ 1 个例外 `Unit_Bosvark_SA` #18850（MotherCountry=SA；SA 不在 CountriesPACT）** = 973；9 个 FOB。
- **交集 255** = 252 AuSol（YUG 98 + FIN 88 + SWE 68 + SA 的 Bosvark 1）+ 3 FOB（`Building_FOB_FIN #20840`、`Building_FOB_SWE #20854`、`Building_FOB_YUG #20857`）。
- **并集 2,226** = 2,203 AuSol + 23 FOB；与 `TAllUnits.PlayableUnits`（2,225）的关系：**Playable = 并集 − {Mirage}**（`Playable − union = ∅`，`union − Playable = {Mirage}`，`Otan − Playable = {Mirage}`，`Pact ⊆ Playable`）。
- **FOB 键**（名字≠国名的情况用括号标）：
  - Otan：CAN 787、DAN 788、FR 789、NOR 790、US(**FOB_OTAN**) 791、RFA 792、SWE 793、UK 794、ANZ 834、JAP 835、ROK 836、HOL 1015、ISR 1113、FIN 1298、YUG 1299、SA 1390、ITA 1399。
  - Pact：TCH(**FOB_CZ**) 615、POL 616、RDA 617、URSS(**FOB_Varsovie**) 618、CHI(**FOB_CHINE**) 637、NK 638、SWE 795、FIN 976、YUG 977。
- **典型键**：`1` Otan → Unit_2eme_REP #18648；`1` Pact → Unit_152mm_SpGH_Dana #18633；`280` Pact → **Unit_T34_85M #19914**；`567` Otan / `780` Pact → Unit_Combat_Boat #20262；`1373` Otan / `982` Pact → Unit_Bosvark_SA #18850；`1388` Otan → Unit_Mirage_IIIE2Z_SA #113417；`1498` Otan → Unit_Leopard_AS1_reco_ANZ #19299；`1499` Otan → Unit_ITA_Fantaria_90 #19106。
- 键顺序**不是**对象 id / 国名排序：整体近似升 id（Otan 开头 18648, 18649, 18659…；Pact 开头 18633, 18634…），但末尾有回插（Otan 1498→#19299、1499→#19106；Pact 976→#20840、977→#20857、978→#18956…982→#18850）。**不要**假设 key = 单位 id 顺序。
- 池覆盖率旁证：`TShowRoomNdfDeckPack` 160/160 MainUnit、28/28 OptionalTransport、2/2 OptionalSuperTransport 全部在 Otan∪Pact（本轮复算）。

### 2.4 词表共享（值，不是对象边）

| token | 全库出现 | 主要位置（除本类外） |
|---|---:|---|
| Motorized | 3,532 | TypeUnit.Filters 1,711；AuSol.UnitTypeTokens 1,699；Constraints 96；TUniteDescriptor.UnitTypeTokens 23；TDeckAttributes/RM 各 1 |
| Armored | 3,196 | Filters 1,540；UnitTypeTokens 1,526；Constraints 102；NdfDeck 2；… |
| Support / Mechanized / Airborne / Marine | 3,382 / 3,392 / 2,524 / 2,058 | 以 Filters、UnitTypeTokens、Constraints 为主 |
| **Naval** | **83** | Filters 77；NdfDeck 2；TDeckAttributes/RM/Constraints/本类各 1；**`UnitTypeTokens` 0** |
| 1980 and less | 1,515 | Filters 1,298；Constraints 211；NdfDeck 2；… |
| 1981 to 1985 | 578 | Filters 348；Constraints 226；… |
| 1986 and later | 590 | Filters 586；NdfDeck 2；TDeckAttributes 1；**Constraints 0** |
| All (no bonus) | 343 | 只在 TDeckConstraints（Category 235 + UnitType 108） |
| None | 2 | 只在 TShowRoomNdfDeck.ConstraintUnitType |

`TShowRoomNdfDeck` / `TShowRoomNdfDeckPack` / `TDeckAttributes` / `TShowRoomDeckRuleManager` / `TDeckConstraints` / 单位标签使用的都是**按值复制**的 token；**没有任何对象引用**连到本对象。

## 3. 牌组码格式 ↔ 11 个字段（本轮的关键对照）

来源：rd_mod 只读解码器 `.../special_category/deck_code.py`（retail 131544），测试 `test_deck_code.py`。

```text
26-bit header (FACTION..transport_count):
  faction 2 | country 5 | coalition 5 | specialization 3 | era 2 | double_count 4 | transport_count 5
card records (每条后的取法 3-bit veterancy 开头):
  独立卡（14 bit）      : veterancy 3 | unit 11
  单运输卡（25 bit）    : veterancy 3 | unit 11 | transport 11
  双运输/嵌套卡（36 bit）: veterancy 3 | unit 11 | transport 11 | supertransport 11
```

| 头字段 | bits | 本表来源 | 观测对照 |
|---|---:|---|---|
| faction | 2 | `Nationalities` `[0,1]` | 0=BLUFOR、1=REDFOR；所有样本一致 |
| country | 5 | 对应阵营 `CountriesNATO/PACT` 的 0 基下标；**长度 =「无国家」** | South Africa Motorized 码 country=15→CountriesNATO[15]=SA（44 个目标全 SA）；US 码 c=0；Chinese 码 f=1 c=4→CHI；Commonwealth 联盟牌组 c=17=len；Botswana 的「All (no bonus)」码也 c=15（编码未解，见 §10） |
| coalition | 5 | `Coalitions` 的 0 基下标；**长度 =「无联盟」** | Commonwealth 2→CMW；Botswana 12=len；SAHOL 追加后（13）的码 13=len |
| specialization | 3 | `UnitTypes` 的 0 基下标；**7=无特化** | Botswana 0→Motorized（页面 deck type）；Commonwealth 7=unrestricted |
| era | 2 | `Categories` 的 0 基下标 | Botswana '85 码 1→1981–85（pre-1985）；Commonwealth 2→1986+「All (no bonus)」；0 未见样本（推测 1980−） |
| double_count | 4 | `MaxNbSuperTransports` 16 = 2^4 容量 | 双运输卡条数（0..15，36-bit 记录） |
| transport_count | 5 | `MaxNbTransports` 32 = 2^5 容量 | 单运输卡条数（0..31，25-bit 记录） |
| unit / transport / supertransport | 11 | `OtanUnitIds` / `PactUnitIds` 的 **MapList 键** | 社区码里所有 unit/transport 数字都在这两池中（见下） |
| veterancy | 3 | `MaxExperienceLevel` 5（档数 0..4） | 原版 pack 1..4，码里 0..4 |

**社区码验证（只读、全命中）**：

| 样本 | 头字段 | 卡数 | 检查 |
|---|---|---:|---|
| Botswana「The Deck」（steamsolo; 2021 更新；页面 Deck Type: Motorized / Era: All (no bonus) / National/Coalition Deck: All (no bonus)） | f=0, **c=15**, **co=12**, **s=0**, **e=2** | 34 | 34 张卡的 unit/transport 全在 OtanUnitIds；co=12=len；c=15 与 SA 国家牌组同值但页面标「All (no bonus)」→ All 编码未解 |
| Botswana「The Deck '85」（页面 Era: pre-1985） | f=0, c=15, co=12, s=0, **e=1** | 32 | 全在 OtanUnitIds；era=1 |
| **South Africa Motorized**（2026；纯 SA 国家牌组） | f=0, **c=15**, co=12, **s=0**, **e=2** | 36 | 44 个不同目标全在 OtanUnitIds，MotherCountry 全为 **SA**；c=15→CountriesNATO[15]=SA；co=12=len |
| Commonwealth 通用（2026；页面无特化、无年代限制） | f=0, **c=17**, **co=2**, **s=7**, **e=2** | 29 | 全在 OtanUnitIds；单位只属 CAN/ANZ/UK；c=17=len、co=2=CMW |
| rd_mod SPECIAL 实机导出 `@SN8Ak9p7ye0+Ah3L2w==` | f=1, c=4, co=13, s=7, e=2 | 4 | unit 986、transport 990/992 都是当时追加进 PactUnitIds 的键；country 4→CHI；co=13=len（加入了 SAHOL） |

> **注意**：`country` / `coalition` 的「无 (= len)」结论是由 3 个码（17 / 12 / 13）推断的，并非引擎定义；且追加新国家/新联盟会把旧码中的 len 撞成新条目（见坑 §7.17）。**「All (no bonus)」的编码未解**：Botswana 指南的 All 牌组 c=15，与纯 South Africa 国家牌组同值（后者 44 个目标全 SA），所以 c=15 不能直接读成「这是 SA 国家牌组」——All 可能不在这 5-bit 字段里（→ SRS-10）。2015 年旧帖里的 CatC 码用当前宽度解码得 era=2，疑似旧格式，不用于推断。

## 4. 11 个字段逐一（速览；完整解释见 JSON `key_fields`）

1. **`Nationalities`** — List〈Int32〉· 1967 · `[0,1]`。阵营侧枚举，不是国家。牌组码 2-bit faction。不要加 3。
2. **`CountriesNATO`** — List〈TableString〉· 1968 · 17 项。BLUFOR 的 country 槽位表（下标=5-bit；17=无国家）。集合 = TDeckAttributes f0 15 国 ∪ {FIN,YUG}，顺序不同。**顺序敏感**。EXE 23 国原生索引是硬上限（RUS 原型实机失败）。
3. **`CountriesPACT`** — 1969 · 9 项 `[RDA,URSS,POL,TCH,CHI,NK,FIN,YUG,SWE]`。同上的 REDFOR 侧；**PactUnitIds 的 Bosvark_SA 的 SA 不在此表**（数据不一致）。
4. **`Coalitions`** — 1970 · 12 项。下标=5-bit；12=无联盟。含 **JUCHE**（仅此表）；顺序=RM.ModifiersForCoalition 去 JUCHE 同序。新增用 append（SAHOL 已成功）+ 全套邻表。
5. **`UnitTypes`** — 1971 · 7 个 LocalisationHash。下标=3-bit；7=无特化（表外）。与 UnitTypeList/RM key 同序。3-bit 的 8 槽已用完。
6. **`Categories`** — 1972 · 3 个 LocalisationHash（1980− / 1981–85 / 1986+）。下标=2-bit era；1、2 有社区实证，0 仅推测；1986+ 无约束/无加成。
7. **`MaxNbSuperTransports`** — Int32 · 1973 · **16**。解码双运输/嵌套运输卡上限容量（Toolkit），与 4-bit `double_count` 吻合；实际最大可表示 15。
8. **`MaxNbTransports`** — Int32 · 1974 · **32**。解码单运输卡上限容量（Toolkit），与 5-bit `transport_count` 吻合；实际最大可表示 31。
9. **`MaxExperienceLevel`** — Int32 · 1975 · **5**。经验档数 0..4 共 5 档（Bleu 0 → Elite 4），不是「最大下标 4」；不是经验加成。
10. **`OtanUnitIds`** — MapList〈UInt32→ObjectReference〉· 1976 · **1,499**。键 1..1499 连续；1,482 AuSol + 17 FOB；**下一空闲 1500**；11-bit 上限 2047。T-34 **不在** Otan。
11. **`PactUnitIds`** — 1977 · **982**。键 1..982 连续；973 AuSol + 9 FOB；**下一空闲 983**；**T-34 #19914 = 键 280**；含 Bosvark_SA（982）。

## 5. 典型样本

### 5.1 T-34（改池 / 查码）

```text
TShowRoomDeckSerializer #122358
  PactUnitIds[280] = ObjectReference(id=19914, class=81 TUniteAuSolDescriptor)
                    → Unit_T34_85M #19914 (RDA, ProductionYear=1969)   ← 只存引用，不改单位本体
  OtanUnitIds: 无 19914
  T-34 的牌组码 unit 字段 = 280（11 bit = 0b00100011000）
  TAllUnits.PlayableUnits[1281] = #19914（另一个注册入口）
```

- 想让新克隆单位进入 BLUFOR 牌组：`OtanUnitIds` 末尾 append `[1500, ref(new_unit)]`；REDFOR 用 `[983, ref(new_unit)]`；都要同时 `TAllUnits.PlayableUnits.append`、加 EXPR 路径（`$/GFX/Everything/Descriptor_Unit_…`）、新 DescriptorId/公司/本地化。
- 想改 T-34 数值：改 `TUniteAuSolDescriptor #19914`，不要改这里。想让它从 REDFOR 牌组消失：从 PactUnitIds 删 280（但旧码会指向另一单位/无效，先测）。

### 5.2 FOB（`TUniteDescriptor`，非 AuSol）

- 17 (Otan) + 9 (Pact) = 26 条引用、23 个 FOB（SWE/FIN/YUG 的 3 个两边都有）；每个 FOB 在 AuSol 之外是仅有的 `TUniteDescriptor` 值。
- 例：`OtanUnitIds[791] → Building_FOB_OTAN #20848`（US）；`PactUnitIds[618] → Building_FOB_Varsovie #20856`（URSS）；`PactUnitIds[982] → Unit_Bosvark_SA` 是 AuSol 不是 FOB（不要被“末键”误导）。
- 如果新 FOB 要像原版一样可组卡：除 unit/公司/TypeUnit 外，还要同时进 TAllUnits、TLimitationPerUnit、TUnitSpawnInfos 等多张表（见 TUniteDescriptor 档）；本表只负责码号/池。

### 5.3 复制即破坏（不该做）

- 不要 `clone` #122358：它是 TSingleton，只有一个；克隆对象不会改任何 `[0x204c9f0]` 指针/反射读取。
- 不要把一个 `OtanUnitIds` 列表内部对象当独立对象：它是内联 MapList 值，改动必须重写整个对象记录。

## 6. 怎么用 / 怎么改

1. **定位**：`class index 362` / `#122358`；`ndf_explore.py object 122358 --depth 1` 或 `class-objs TShowRoomDeckSerializer`。没有 debug 名、没有 DescriptorId、没有 EXPR 名。
2. **读**：直接读 11 个字段。`OtanUnitIds`/`PactUnitIds` 的键是 UInt32（1..N），值是 `(object id, class id)`；class 81=AuSol，82=FOB 型 TUniteDescriptor。
3. **写**：字段都是内嵌 List/MapList → 不能用 `core.ndf_edit.set_scalar`；用 rd_mod `Editor.patch(serializer, OtanUnitIds=...)` 整表替换，或自写对象记录 + `core/ndf_build.rebuild` 重建 TOC。**不要 clone 对象**。
4. **注册新单位（rd_mod 实机配方）**：
   - 克隆 TUniteAuSolDescriptor → 新 DescriptorId、新公司、改 ClassNameForDebug/_ShortDatabaseName；
   - append `TAllUnits.PlayableUnits`；
   - append 对应阵营的 MapList `[next_key, ref(new_unit)]`：BLUFOR 下一空闲 **1500**，REDFOR **983**；键必须连续唯一、≤**2047**（11 bit）；
   - 给 unit+company 各补 EXPR `$/GFX/Everything` 路径（rd_mod `special_category/build.py` 的 export_units）；
   - 如需新国家/联盟/特化/年代，走下面第 5–6 步的成套修改。
5. **新联盟（SAHOL 实机成功）**：先改 `TDeckAttributes.MapFactionToCoalition` / `MapCoalitionToCountry` → `TShowRoomDeckRuleManager.ModifiersForCoalition`（clone donor 的 TDeckRulesModifier）→ clone donor 的 ValidCombinations 行（改 Coalition）→ 旗帜（components.ndfbin）→ 词典（interface_outgame.dic）→ 最后 `Coalitions.append('SAHOL')`。**不要**改旧下标；注意 append 会移动「无联盟」哨兵（12→13）。
6. **新国家**：纯新增在实机失败（EXE A67F40 逐个比较 23 国字符串；RUS 原型：旗回退 US、选卡池无克隆单位）。可行路线是替换现有国家内部码的显示名/旗帜/单位；不管哪种都要同步 `TDeckAttributes.MapFactionToCountry/MapCoalitionToCountry`、`ModifiersForCountry`、`ValidCombinations`、`TDeckConstraints`、单位 `MotherCountry`/`Nationalite`、`CountriesNATO/PACT`、旧码兼容。
7. **新特化/年代**：成套同步：本表 + `TDeckAttributes.UnitTypeList` / `MapUnitCategoryToDate` / `UnitCategoryList` + `TShowRoomDeckRuleManager.ModifiersForUnitType/UnitCategory`（clone donor TDeckRulesModifier）+ 单位 `UnitTypeTokens` / `TTypeUnitModuleDescriptor.Filters[3]`（或 Filters[2]）+ `TDeckConstraints` 行。3-bit 特化：7=无特化已占，不要以为还能加第 8 个；年代 2-bit 只有 4 槽。
8. **改 3 个 Int32 上限**：直接 patch 即可，但先做 A/B（§9 的 SRS-07/08）；不要把 MaxNb* 设到超过位宽（32/16）或把 MaxExperienceLevel 当最大下标。
9. **验证**：字段长度/值、键 1..N 连续唯一、0 重复目标、0 悬空、class 匹配；并集 = Playable ∪ {Mirage}；比较 community 码 / rd_mod 样本解码是否仍解析；改前后备份。
10. **不要改错层**：TAllUnits（全局可玩名单）、TDeckConstraints（672 行合法性）、TShowRoomDeckRuleManager/TDeckRulesModifier（预算/槽位/奖励）、TShowRoomNdfDeck/Pack（6 副预置、160 包）、TTransportableModuleDescriptor（运输白名单）、TLimitationPerUnit（战役限制）——与本表 0 对象边，只共享 token；改它们不会自动改本表，反之亦然。

## 7. 坑（按危险度）

1. **不是牌组**：无 Name/UnitPacks/卡内容/合法组合。别把牌组内容写进这 11 个字段。
2. **全局单例，别克隆**：全库只 1 个、TSingleton、0 入边、无 EXPR 名；引擎按类型/反射取它。克隆对象不会被读。
3. **键/下标 = 玩家旧卡组码的持久化语义**：旧码存 country/coalition/spec/era 下标与 11-bit 单位号；**重排、删除、改指向**都会让旧码变义/失效。改前备份，尽量只 append。
4. **顺序敏感，别拿邻表顺序替代**：CountriesNATO/PACT 与 TDeckAttributes 的阵营国家表集合近似但顺序不同；Coalitions 与 RM.ModifiersForCoalition 仅「去 JUCHE 后同序」；UnitTypes 才三处完全同序。TDeckConstraints 的 owner 顺序、TDeckAttributes 的 map 顺序都**不是**本表下标。
5. **位宽上限**：unit/transport/supertransport 11 bit → ≤2047（rd_mod 用 `range(1,2048)` 找空键）；country/coalition 5 bit → ≤31；specialization 3 bit → 0..6 + 7 无；era 2 bit → 4 槽。不要加第 8 个特化、不要追加到 32 国/32 联盟以上。
6. **`MaxNbTransports=32` / `MaxNbSuperTransports=16` 不是「最多 32/16 张」**：等于 5-bit/4-bit 容量（实际 count 最大 31/15）；精确比较（`<N` 还是 `≤N`/数组长）未测。它们与 `TLimitationPerUnit`、运输白名单、`TShowRoomNdfDeckPack.Optional*` 无对象边。
7. **`MaxExperienceLevel=5` 是档数，不是最大值 4**：0..4 共 5 档；码 veterancy 3-bit 可到 7。别写 4 想「启用 Elite」；也不是 ExperienceBonus / pack.ExperienceLevel。
8. **Nationalities 不是国家**：只 [0,1] 两个 side；国家是 Countries* 字符串，单位 MotherCountry 才是国家。
9. **JUCHE 是词表孤儿**：只在 Coalitions[7]；TDeckAttributes map、ModifiersForCoalition、ValidCombinations、TDeckConstraints 全没有。不要当可用第 12 联盟。
10. **三个例外/不一致，别擅自修**：① `PactUnitIds[982]=Unit_Bosvark_SA #18850`（MotherCountry=SA，SA 不在 CountriesPACT；同时还是 Otan 1373）；② `Unit_HEMTT_E3 #113400` 不在任何池（也不在 TAllUnits）；③ `Unit_Mirage_IIIE2Z_SA #113417` 只在 Otan 1388、不在 TAllUnits（ShowInMenu 全 False）。池 ≠ 可玩/合法名单的严格函数。
11. **FIN/YUG/SWE 双列、23 个 FOB 双列**：这 3 国同时在两个 Countries 表；252 个 AuSol 与 3 个 FOB 同时在两池。FOB 名不要按国名推（US=FOB_OTAN、URSS=FOB_Varsovie、CHI=FOB_CHINE、TCH=FOB_CZ）。
12. **1986+ 无约束/无加成**：TDeckConstraints 0 行、ModifiersForUnitCategory 无 key；它有 Categories 下标 2、MapUnitCategoryToDate→1990。不要拿 TDeckConstraints 去校验 1986+ 或预置牌组。
13. **改表不会自动同步邻表**：全是按值共享 token / 0 条对象边；本表只决定「码能表示什么/读成什么」，不会产生国家/联盟/特化/年代修正或单位标签；要成套改。
14. **0 入边 / 无 EXPR ≠ 死数据**：TSingleton + top-level；反过来 /unit 页面也进不来。
15. **EXE 23 国硬上限**：A67F40 逐个比 23 国串（US..ITA），未知回退 0；纯新增国家实机失败。优先复用内部码改显示。
16. **原始类型别写错**：Countries*/Coalitions 是 TableString（池下标）；UnitTypes/Categories 是 LocalisationHash（u64）；不是 ObjectReference、不是字面字符串；schema samples 的整数是池下标。
17. **追加国家/联盟会移动「无」哨兵**：country=17 / coalition=12（SAHOL 后 13）等 len 值都被当「无」。append 新条目后，旧码的 len 值会落到新条目上（旧国家/联盟码可能变义）。SAHOL 追加是否破坏旧 BLUFOR 国家牌组码未测（SRS-05）。
18. **不要混淆 token / 键**：`All (no bonus)` 4000379085411852 只在 TDeckConstraints（343 次）；`None` 976658470415 只在 TShowRoomNdfDeck；`Naval` 是牌组特化 token，却又没有任何单位 UnitTypeTokens 带它。别拿单位 token 判断牌组码。
19. **改文件要重建 TOC**：字段内嵌 MapList；写回需重写对象记录并重算 section offset（`core/ndf_build.rebuild`）。手动改 count/字节会炸；rd_mod Editor.patch 更安全。
20. **「All (no bonus)」编码未解，别把 country=15 当定论**：Botswana 指南的 All 牌组 c=15（含多国单位），纯 South Africa 国家牌组也是 c=15（44 个目标全 SA）。证明不了 All 用哪个槽；看到 country=15 别断言「SA 国家牌组」，反之也别断言「All」→ SRS-10。

## 8. 证据（怎么算的 / 可复核）

- **数据库**：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6b829a65…9dc2c8`；`core/ndf.py` 只读：375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top。
- **类/对象**：class index 362；唯一 `#122358`，`top=True`、11/11 属性全写、无 debug/short 名；解压后 OBJE off 18,091,883、长 60,124 B、下一个 18,152,007；PROP 1967–1977（声明=实例顺序）。
- **两 MapList**：Otan 1,499（UInt32 键 1..1499 连续升序；1,482 AuSol + 17 FOB；distinct 1,499；class 全匹配；0 悬空）；Pact 982（键 1..982；973 + 9；distinct 982；0 悬空）。每项 24 B（0x03 键 8 B + 0x09 0xBBBBBBBB 值 16 B）。
- **集合运算**：交集 255 = 252 AuSol（YUG 98/FIN 88/SWE 68/SA 1）+ 3 FOB；并集 2,226 = 2,203 AuSol + 23 FOB；`TAllUnits.PlayableUnits` 2,225 = 并集 − Mirage；`Otan−Playable={Mirage}`、`Pact⊆Playable`、`Playable−union=∅`。
- **引用**：全库入边 0（126,019 对象、所有属性递归、含 MapList key 位置）；出边 2,481 → 2,226 distinct。EXPR 15,874 个唯一路径/对象槽（15,877 节点）**无 122358**；TOPO 含 122358。
- **预置包**：TShowRoomNdfDeckPack 160/160 MainUnit、28/28 OptionalTransport、2/2 OptionalSuperTransport 全部在 Otan∪Pact（本轮复算）。
- **词表关系**：TDeckAttributes：MapFactionToCountry 0→15 / 1→8 国；MapCoalitionToCountry 11 联盟；UnitTypeList 7（=UnitTypes 同序）；MapUnitCategoryToDate 3（=Categories 同序，1980/1985/1990）；RM.ModifiersForUnitType 7 同序；RM.ModifiersForCoalition 11 = Coalitions 去 JUCHE 后同序；ModifiersForAlliance [0,1]。
- **token 计数**：Motorized 3,532 / Armored 3,196 / Support 3,382 / Marine 2,058 / Mechanized 3,392 / Airborne 2,524 / Naval 83；1980− 1,515 / 1981–85 578 / 1986+ 590；All 343；None 2。
- **EXE**：`data/orig/WarGame3.exe.orig`（30,103,040 B，32-bit）RTTI `TShowRoomDeckSerializer` + `TSingleton`（re_rtti.txt L8276–8277；属性类型 L8281–8287）；字段名块 .rdata file 0x15bc8dc 起（VA 0x19bd4dc）；字段注册 **0xc121a0** 逐字段 push offset / 0 / name 并 call 工厂，偏移 **+0x1c / +0x30 / +0x44 / +0x58 / +0x6c / +0x80 / +0x94 / +0x98 / +0x9c / +0xa0 / +0xac**；对象大小 **0xb8**（0xc0e141 的 push 0xb8，ctor 0xc119a0）；入口 0xc0e100；accessor 0xc13b00 = `mov eax,[0x204c9f0]; ret`；RTTI 属性类型：`evector<TWargameNationalite::Type>`、`evector<TFastToken<…>>`、`evector<TLocalisationToken>`、`TFastHashMap<unsigned int, TUniteDescriptor*>`。
- **社区码**：见 §3 表（Botswana ×2、South Africa Motorized、Commonwealth、rd_mod SPECIAL，全部 unit/transport 数字可解析）；South Africa 码 44/44 目标 MotherCountry=SA → c=15 与 CountriesNATO[15] 对齐；Botswana「All (no bonus)」码 c=15 却含多国单位 → All 编码待测。Toolkit 文字（Deck-code slot 重排会改旧码含义；MaxNbTransports/MaxNbSuperTransports 是 decoded transported/nested-transport cards 上限；unrestricted 忽略年限/加成）。
- **rd_mod**：`SPECIAL_CATEGORY.md`（PactUnitIds 与 TAllUnits/EXPR 是不同入口；实机导出码）；`DECK_AND_FACTIONS.md`（SAHOL 追加 Coalitions 成功、国家迁移要同步 PactUnitIds/OtanUnitIds、旧卡组码）；`deck_code.py` bit layout；`country_probe.py`/awacs/datalink/engineer/electronic_warfare 的 `next(i for i in range(1,2048))` + append 配方。
- **历史/旧档**：`TAllUnits`（batch39）已提到 1,499/982；`TDeckAttributes`（batch34）提到 Countries 17/9、Coalitions、UnitTypes；`TShowRoomDeckRuleManager`（batch42）UnitTypeList 同序；`TShowRoomNdfDeck`（batch24）；本轮按 E-001 复核本类无 TRAN/IMPR 字段。
- **本轮复核脚本**（%TEMP%，只读）：`showroomserializer_verify.py`、`showroomserializer_membership.py`、`showroomserializer_crossuse.py`（未写入仓库）。

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 验证什么（提要） | 结果 |
|---|---|---|
| **SRS-01-code-slot-roundtrip** | 4 类牌组码（US 国家 / CMW 联盟 / 1985 / 1980）的 country/coalition/spec/era 是否恰好是本表下标/长度；era=0 需要造/找一张 CatC 码 | not_run |
| **SRS-02-new-unit-key-appended** | 克隆 T-34 只 append OtanUnitIds[1500] + TAllUnits + EXPR；导出码 unit 是否=1500；再用 2047/2048 测 11-bit 溢出 | not_run |
| **SRS-03-key-retarget-breaks-old-codes** | 把 PactUnitIds[280] 指向另一单位，导入旧码看 T-34 是否被替换；确认 key 是码的持久 id | not_run |
| **SRS-04-country-index-order-and-sentinel** | 交换 CountriesNATO[0]/[1] 后导入 US 旧码；append 国家后再导入 country=17 的旧联盟码（哨兵撞车）；验证 PACT 9 哨兵 | not_run |
| **SRS-05-coalition-append-sentinel** | 原版导出国家码（coalition=12）→ append SAHOL → 旧码 12 是否变 SAHOL；新 SAHOL 码 coalition=12/13? | not_run |
| **SRS-06-specialization-era-slots** | 交换/删除 UnitTypes 项后用旧 spec 码导入；交换 Categories；验证 era=0；尝试 append 第 8 个特化（3-bit） | not_run |
| **SRS-07-max-transport-limits** | 改 MaxNbTransports=1/0、MaxNbSuperTransports=1/0 后导入含 1 单运输/2 双运输卡的码；测 15/16、31/32 边界，弄清 `<N` 还是 `≤N` | not_run |
| **SRS-08-max-experience-level** | MaxExperienceLevel=5→4/0/7；含 veterancy=4 的牌组导出/导入是否还可写 Elite、是否被截断 | not_run |
| **SRS-09-bosvark-anomaly** | 原版 REDFOR 牌组能否用 Bosvark_SA；删 pact 982 / 追加 SA 进 CountriesPACT 再试；判断是遗留还是特例 | not_run |
| **SRS-10-all-no-bonus-encoding** | 游戏内新建 Nation/Coalition=All (no bonus) 的 BLUFOR/REDFOR 牌组，导出码看 country/coalition 究竟取什么；与 Botswana All 码（c=15）和 SA 国家码（c=15）对比；改 country=15/17/18/31 后能否导入。 | not_run |

完整 what/A-B-C-D/判据见 JSON `tests`。

## 10. 未解问题（open_questions）

1. **运行时消费点未定位**：对 `[0x204c9f0]` 的直接引用只有生命周期/注册/accessor（0xc0bb97、0xc0c217、0xc0e112/15e/174、0xc119c9、0xc121a3、0xc13b01）。按 TSingleton/反射元数据推测牌组码 UI/编解码经由反射读这 11 个字段，但没有逐指令证明具体函数。
2. **MaxNbTransports / MaxNbSuperTransports** 精确语义与比较：容量（16/32）还是计数上界（<16）？与 4/5-bit 字段的对应仅由位宽推断（SRS-07）。
3. **MaxExperienceLevel=5**：档数（0..4）还是最大下标+1/3-bit 检查上界？没有消费点证据（SRS-08）。
4. **era=0** 未直接对照（推测 0=1980−）；1986+ 无约束/无加成，它在组牌器如何表示「不限年代」未知（TDC-03/SRS-06）。
5. **country/coalition 的「无」= 列表长度** 是 3 个社区码推断；append 新国家/联盟后旧码中的 len 会撞新条目（旧码兼容性未测，SRS-04/05）。
6. **JUCHE** 为何只在 Coalitions[7]；是否有隐藏用途/未完成内容？
7. **Unit_Bosvark_SA**（#18850，MotherCountry=SA）为何在 Otan 1373 与 Pact 982 同时存在，而 SA 只列在 CountriesNATO？有意（战利品/盟友）还是数据遗留？PACT 牌组是否真能选它？（SRS-09）
8. **HEMTT_E3 / Mirage**：前者不在任何池，后者只在 Otan（1388）且都不在 TAllUnits（ShowInMenu 全 False）。名单生成/遗漏规则不明，是否要补未验证。
9. **CountriesNATO/PACT 与 TDeckAttributes 的成员/顺序差异**（FIN/YUG/SWE 双列；FIN/YUG 位置）是分工还是遗留？CountriesPACT 的哨兵=9 未实测。
10. **FOB 双列与 key 顺序**：SWE/FIN/YUG 的 3 个 FOB 同时在两池；同 FOB 两阵营牌组如何区分？FOB key 不按国名/对象 id（Otan 787–794、834–836、1015、1113、1298–1299、1390、1399；Pact 615–618、637–638、795、976–977）。
11. **生效时机/缓存**：引擎何时载入、修改后是否要重启、是否在存档中被复制/重算 —— 本轮未启动游戏。
12. **NDF 之外的副本**：PROFILE 的玩家卡组保存、其它层 ndfbin 是否有同名/同类序列化数据？本轮只扫 `everything.ndfbin` 与 EXE 字符串。
13. **池的生成规则**：160/160 预置包主单位在池中，但池 ≠ 可玩名单（HEMTT/Mirage/Bosvark 例外；预置卡不受 TDeckConstraints 约束）。人工还是构建工具生成？
14. **Toolkit「Deck-code slot」在 NDF 的落点**：是这 4 个 List，还是另有独立表/视图？UI 侧如何把 slot 分配写回 NDF 未查。
15. **「All (no bonus)」Nation/Coalition 选项的编码**：Botswana 指南的 All 牌组码 country=15（含多国单位），而纯 South Africa 国家牌组码也是 country=15（44 个目标全 SA，已核）。All 可能不在 26-bit 的 country 槽、可能是另一个值、或者该页标签／代码非原版。这个没测清前，`country=15` 不能独立证明「SA 国家牌组」。→ SRS-10。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2/§3；`docs/modules/DEEP_ERRATA.md` E-001（本类无 import 字段，不受影响）；`docs/NDF_DATA_GRAMMAR.md` §2.1 L92–102、§2.3 L114–136；`docs/UNIT_SCHEMA.md` L619。
- `data/reports/schema_reference.json` → `TShowRoomDeckSerializer`（objects=1；11 props）；`data/ndf/everything.ndfbin`（全部数字只读复算）。
- `docs/modules/deep/`：`TAllUnits.md`（batch39 池数/TAllUnits 比较）、`TDeckAttributes.md`（batch34 token/顺序）、`TDeckConstraints.md`（672 行；1986+ 0 行）、`TShowRoomDeckRuleManager.md`（batch42 UnitTypes 同序/Modifier key）、`TShowRoomNdfDeck.md`（batch24）、`TShowRoomNdfDeckPack.md`（160 包/池覆盖）、`TUniteAuSolDescriptor.md`、`TUniteDescriptor.md`、`TModernWarfareExperienceLevelDescriptor.md`；及同名 `.json`。
- `data/orig/WarGame3.exe.orig`（只读：0x15bc8dc 字段名块；0xc121a0 字段注册；0xc0e100/0xc13b00；0xb8 对象大小）；`archive/shelved/reverse_engineering/re_rtti.txt` L8276–8277、L8281–8287。
- Toolkit：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md` L45–53；`guides/decks.md` L28；`tutorials/decks/specialization.mdx` L12–21；`tutorials/decks/era.mdx` L14–21。
- rd_mod：`archive/research/rd_mod-src/development/tools/runtime/special_category/deck_code.py`、`test_deck_code.py`；`.../docs/SPECIAL_CATEGORY.md` L23–25 / L57–60；`.../docs/DECK_AND_FACTIONS.md` L40–45 / L64–66 / L91–93；`.../tools/runtime/country_probe.py` L79–107；`awacs/build_data.py` L73–75；`datalink/build_data.py` L143–145；`engineer/build_data.py` L49–52；`electronic_warfare/build_data.py` L52–54。
- 社区网页（2026-12-22 阅读）：[Commonwealth 通用牌组（toramarugames.com）](https://toramarugames.com/games/wgrd/wgrd-deck/5523)；[South Africa Motorized（toramarugames.com）](https://toramarugames.com/games/wgrd/wgrd-deck/5540)（纯 SA 国家码对照）；[Botswana Defence Force Deck（steamsolo.com）](https://steamsolo.com/guide/botswana-defence-force-deck-wargame-red-dragon/)（All (no bonus)）；[200-Page Guide：Category A/B/C 定义（Steam）](https://steamcommunity.com/sharedfiles/filedetails?id=247884292)；[Cat C 帖（Steam，未用于结论）](https://steamcommunity.com/app/251060/discussions/0/412446292753407645)。
- 查过但无专页：Toolkit 全套 md（`TShowRoomDeckSerializer`/`OtanUnitIds`/`PactUnitIds` = 0 命中）；`docs/modules/05-identity-logic.md`（0 命中）；`data/modules/deep` 其余类仅按值引用。
