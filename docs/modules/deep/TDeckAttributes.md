# TDeckAttributes · 牌组属性单例（阵营→国家/联盟、特化/年代词表与年代上限）

> 状态 **needs_test**（结构 / 1 实例 / 6 属性 / 全量取值 / 集合关系 = 本轮只读复算确定；原生消费点未实机/未逐调用点反汇编） · 置信度 **确定**（结构）
> 数据基准：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 30,258 top-level）
> 机器可读版：[data/modules/deep/TDeckAttributes.json](../../../data/modules/deep/TDeckAttributes.json) · 作者 `deep-deckattributes` · 2026-12-22
> 只读分析：未启动游戏、未改 NDF、未改其它文件；本轮只写了本 md 与对应 JSON。

## 0. 一句话

**`TDeckAttributes` 是组牌系统的全局词表/关系单例**：它把两个阵营（0 = BLUFOR/NATO，1 = REDFOR/PACT）映射到可选国家与可用联盟，列出每个联盟的成员国，并给出 7 个组牌特化、年代词表及年代 → `ProductionYear` 上限。全库只有 **#121331** 一个实例，6 个字段全部填充；**全库 385,812 条 ObjectReference 里没有任何一条指向它，它也没有任何出边**。下游的 `TShowRoomDeckSerializer` / `TShowRoomDeckRuleManager` / `TDeckConstraints` / `TShowRoomNdfDeck` / 单位表都只是**按值复制**同一套 token，不会自动随它变。

## 1. 在对象图里的位置：孤立单例，全靠值共享

```text
TDeckAttributes #121331   class index 352, top-level=True, TSingleton
   ├─ MapFactionToCountry     {0:[15 国], 1:[8 国]}              ─╮
   ├─ MapFactionToCoalition   {0:[7 联盟], 1:[4 联盟]}            │
   ├─ MapCoalitionToCountry   11 联盟 → [2–3 个成员国]           │  ═══ 值共享，不是 ObjectReference
   ├─ UnitTypeList            7 个 LocalisationHash              │
   ├─ UnitCategoryList        2 个 LocalisationHash（无 1986+）  │
   └─ MapUnitCategoryToDate   3 个 年代→年份上限                  ─╯
        │
        ├─ 值对齐 → TShowRoomDeckSerializer #122358（UnitTypes 7 / Categories 3 / Coalitions 12 / CountriesNATO 17 / CountriesPACT 9）
        ├─ 值对齐 → TShowRoomDeckRuleManager #121517（ModifiersForCountry 23 / Coalition 11 / UnitType 7 / UnitCategory 2 / Alliance 2）
        ├─ 值对齐 → TDeckConstraints ×672（只经 #121517.ValidCombinations 被引用；本表不引用它）
        ├─ 值对齐 → TShowRoomNdfDeck ×6（预置牌组只用 token，不引用本表）
        └─ 值对齐 → 单位：MotherCountry / UnitTypeTokens / TTypeUnitModuleDescriptor.Filters[2]/[3]
```

- **对象层**：入边 0、出边 0；不是任何 class 的 `ClassNameForDebug` 目标（它自己也没有 debug 名/短名）。只能按 object id `#121331` 或类名 `TDeckAttributes` 定位。
- **不在 unit 图里**：`Unit_T34_85M #19914` 的 unit/company/module 链 0 条边到本表；`/unit` 对象页不会显示本类。
- **不是牌组**：合法性是 `TDeckConstraints`（672 行，经 `TShowRoomDeckRuleManager.ValidCombinations` 引用），加成是 `TDeckRulesModifier`（45 个），序列化名单是 `TShowRoomDeckSerializer`，6 副预置牌是 `TShowRoomNdfDeck`，936 个战役战斗群是 `TWargameNationDeck`（与本表 **0 值共享、0 对象边**）。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L8072–8073 有 `.?AVTDeckAttributes@IA@Eugen@@` 与 `.?AV?$TSingleton@VTDeckAttributes@IA@Eugen@@$0A@@Meta@Eugen@@` → 单例。
- **EXE 旁证**：只读查 `WarGame3.exe`，`.rdata` 文件偏移 0x15ba234 起依次是 6 个字段名（顺序同 PROP 声明）；0xbca5f0 的反射注册块按 0x44/0x4c/0x54/0x5c/0x6c/0x7c 依次注册这 6 个字段。**只确认注册，不等于确认消费方**。

## 2. 唯一实例与全量账目

| 项目 | 值 |
|---|---|
| 类 | `TDeckAttributes`，class index **352** |
| 实例 | **1**，object id **121331**（`top_objects=True`） |
| 声明属性 | **6**，prop id 1920–1925，全部填充（6/6） |
| 属性顺序 | MapFactionToCountry → MapFactionToCoalition → MapCoalitionToCountry → UnitTypeList → UnitCategoryList → MapUnitCategoryToDate |
| debug/短名 | 无 `ClassNameForDebug` / `_ShortDatabaseName` |
| ObjectReference | 入边 **0**，出边 **0**（全库扫描 385,812 条边） |
| 同类重名属性 | 6 个属性名全库只在本类声明 |
| top-level 相邻 id | 121330 `TIAGeneralStrategyTransition`、121331 本类、121332 `TWargameNationDeck`（仅 id 邻近，无关系） |

| 属性 | prop id | 实际类型（动态） | 规模 | 内容 |
|---|---:|---|---:|---|
| `MapFactionToCountry` | 1920 | MapList: Int32 → List&lt;TableString&gt; | 2 项 → 15 + 8 | 阵营 → 国家码 |
| `MapFactionToCoalition` | 1921 | MapList: Int32 → List&lt;TableString&gt; | 2 项 → 7 + 4 | 阵营 → 联盟码 |
| `MapCoalitionToCountry` | 1922 | MapList: TableString → List&lt;TableString&gt; | 11 项 → 25 条成员（19 国） | 联盟 → 成员国 |
| `UnitTypeList` | 1923 | List&lt;LocalisationHash&gt; | 7 | 组牌特化词表 |
| `UnitCategoryList` | 1924 | List&lt;LocalisationHash&gt; | 2 | 受限年代词表（不含 1986+） |
| `MapUnitCategoryToDate` | 1925 | MapList: LocalisationHash → UInt32 | 3 | 年代 → ProductionYear 上限 |

> `schema_reference.json` 的 6 行都是 used/total = 1、fill = 1.0，与实读一致。ZIP 数据只读；未修改。

## 3. 六个声明属性逐一

### 3.1 `MapFactionToCountry` — 阵营 → 国家清单 · 1920

```text
0 (BLUFOR / NATO / OTAN) : US, UK, FR, RFA, CAN, DAN, SWE, NOR, ANZ, JAP, ROK, HOL, ISR, SA, ITA      (15)
1 (REDFOR / PACT)         : RDA, URSS, POL, FIN, YUG, TCH, CHI, NK                                     (8)
```

- **含义**：每方（Toolkit 里叫 **Alliance** / side）可提供的国家码清单。0 = 蓝方/NATO，1 = 红方/PACT。证据：0 侧有 US/UK/FR，1 侧有 URSS；`ModifiersForAlliance` 的 key 是 0/1；`TShowRoomNdfDeck.Nationality` 0/1；rd_mod `country_probe.py` 也按 `k==0` 给蓝方、`k==1` 给红方追加（SAHOL 走 key 0，RUS 走 key 1）。
- **23 国 = `ModifiersForCountry` 的 23 key = `TDeckConstraints.Country` 的 23 个实名国家**（约束另有 `DC_ALL_NB` 22 行，不在 map）。`TShowRoomDeckSerializer` 是**集合超集、且顺序不同**：`CountriesNATO`（17）= 本表 0 侧 15 国 ∪ {FIN, YUG}（实际顺序是在 ISR 后插入 FIN、YUG，再到 SA、ITA），`CountriesPACT`（9）= 本表 1 侧 8 国 ∪ {SWE}（顺序不同）。FIN、YUG、SWE 在 serializer 两侧都出现，而本表两阵营**互斥**（15+8=23）。
- **典型**：见上（顺序按数据保存；它是否就是界面显示/枚举顺序、是否有语义，未证）。`USA` 不在词表：数据是 `US`；`URSS` 不是 `USSR`；RFA = 西德、RDA = 东德、TCH = 捷克斯洛伐克、CHI = 中国、NK = 朝鲜。
- **改法/坑**：改阵营名单 = 改对应内嵌 List。**新增国家不能只加这里**：还要 `ModifiersForCountry`、`TDeckConstraints` 行、`TShowRoomDeckSerializer.CountriesNATO/PACT`、旗帜/词典、单位 `MotherCountry` 等。rd_mod 的 `--with-russia` 原型补齐了国家/约束/旗帜/词典/单位克隆，**实机仍失败**（旗回退 US、克隆单位不出现）→ 原生 23 国索引是硬闭包，不建议新国家。改现有国家归属还需单位 `Nationalite`、`OtanUnitIds/PactUnitIds`、运输搭配、旧卡组编码。不要把 `DC_ALL_NB` 写进这里或单位 `MotherCountry`；key 是 Int32 不是字符串。

### 3.2 `MapFactionToCoalition` — 阵营 → 联盟清单 · 1921

```text
0 : EURO, SCAND, CMW, BLUEDRAG, LAND, NORAD, NLGR        (7)
1 : NSWP, REDDRAG, FINPOL, YUGVAK                         (4)
```

- **含义**：每方允许/展示的联盟码清单（按阵营的联盟菜单/资格索引）。0/1 与 3.1 同口径；11 个值恰好是 `MapCoalitionToCountry` 的 11 个 key、`TDeckConstraints.Coalition` 的 11 个值、`ModifiersForCoalition` 的 11 个 key（集合相等，顺序不必相同）。
- **典型**：见上。11/11 全部有约束与 modifier；**`JUCHE` 不在这里**（只在 `TShowRoomDeckSerializer.Coalitions`，见 §4）。
- **改法**：新联盟必须按所属阵营追加于此，并同步 `MapCoalitionToCountry`、`TShowRoomDeckRuleManager.ModifiersForCoalition` + `ValidCombinations`（复制 donor 的 16 行）、`TShowRoomDeckSerializer.Coalitions`；`country_probe.py` 的 SAHOL 就是在 key 0 追加。只改这里不够。原版两个列表的先后顺序与 serializer 的过滤顺序只有部分一致，**不要用下标当联盟 id**。

### 3.3 `MapCoalitionToCountry` — 联盟 → 成员国 · 1922

| 联盟 | 阵营 | 成员国（原顺序） | 约束行数 | 全库出现次数 |
|---|---|---:|---:|---:|
| EURO | 0 | FR, RFA | 21 | 25 |
| SCAND | 0 | DAN, SWE, NOR | 21 | 25 |
| CMW | 0 | ANZ, UK, CAN | 21 | 25 |
| BLUEDRAG | 0 | JAP, ROK | 21 | 25 |
| LAND | 0 | RFA, DAN | 18 | 22 |
| NORAD | 0 | US, CAN | 21 | 25 |
| NLGR | 0 | HOL, RFA | 16 | 20 |
| NSWP | 1 | RDA, POL, TCH | 21 | 25 |
| REDDRAG | 1 | NK, CHI | 21 | 25 |
| FINPOL | 1 | POL, FIN | 21 | 25 |
| YUGVAK | 1 | YUG, TCH | 21 | 25 |

- **结构统计**：11 个 key、**25 条成员、19 个不同国家**（2–3 国/联盟）。**25/25** 成员都在同一阵营的 `MapFactionToCountry` 列表内。
- **没有联盟归属的 4 国**：ISR、SA、ITA（0 侧）与 URSS（1 侧）。它们仍有自己的国家 modifier 与约束行（ISR 21 / SA 17 / ITA 42 / URSS 21）→ 单国牌组仍可组。
- **属多联盟的 5 国**：RFA ×3（EURO、LAND、NLGR）；CAN（CMW、NORAD）；DAN（SCAND、LAND）；POL（NSWP、FINPOL）；TCH（NSWP、YUGVAK）。
- **含义**：联盟牌组的国家成员池（Toolkit 的 **Members**）。rd_mod `DECK_AND_FACTIONS.md`：“联盟增减成员的核心是 `MapCoalitionToCountry`”；其 SAHOL 新联盟（`SAHOL → [SA,HOL]`）在实机单位池/部署验证过，是本数据入口有效的最强旁证（社区实机，不是本轮）。
- **改法**：改成员 = 直接改该联盟的 List（追加/删除国家码）。新增 key 必须同时进 `MapFactionToCoalition` 所属侧、`ModifiersForCoalition`（克隆 donor）、`ValidCombinations`（复制 donor 行）、`Serializer.Coalitions`。成员必须在同侧国家清单里（原版 25/25）；跨阵营写法未测。不要写 `DC_ALL_NB` 或中文名。

### 3.4 `UnitTypeList` — 组牌特化词表 · 1923 · 7 项（全库三处同序）

| order | 名称（us .dic） | hash | hex | 全库出现次数（含本表） |
|---:|---|---:|---|---:|
| 0 | Motorized | 976660035166 | 0xe36579765e | 3,532 |
| 1 | Armored | 4000399303472732 | 0xe36578b71765c | 3,196 |
| 2 | Support | 976660060122 | 0xe36579d7da | 3,382 |
| 3 | Marine | 62506242455587 | 0x38d95e60b823 | 2,058 |
| 4 | Mechanized | 4000399501350027 | 0xe3657973cd48b | 3,392 |
| 5 | Airborne | 62506242979595 | 0x38d95e68b70b | 2,524 |
| 6 | Naval | 62506243794138 | 0x38d95e7524da | 83 |

- **三处逐项同序**（已核）：本表 `UnitTypeList` = `TShowRoomDeckSerializer.UnitTypes`（7）= `TShowRoomDeckRuleManager.ModifiersForUnitType` 的 key 顺序。`TDeckConstraints.UnitType` 使用这 7 个值外加 **`All (no bonus)` 4000379085411852**（108 行；不在本表）。本表也不含 `TShowRoomNdfDeck` 的 `None` 976658470415（只在 NdfDeck 出现 2 次）。
- **Naval 特例**：Naval 在全库只有 83 次：`TTypeUnitModuleDescriptor.Filters[3]` 77 + `TShowRoomNdfDeck.ConstraintUnitType` 2 + 本表 1 + `TDeckConstraints.UnitType` 1 + modifier key 1 + serializer 1；**单位 `UnitTypeTokens` 全库 0 次 Naval**（TUniteAuSolDescriptor 0、TUniteDescriptor 0）。所以不能拿 `UnitTypeTokens` 判断“Naval 不可组牌”；牌组资格读 `UnitTypeTokens` 还是 `Filters[3]` 未验（TTypeUnit 深档 TU-T2）。
- **卡组码宽度旁证**：`deck_code.py` 的 header 是 `faction 2 bits + country 5 + coalition 5 + specialization 3 + era 2`。社区速查表说 3-bit 被“7 个专精 + 通用类型”填满；rd_mod 实机导出样本 `@SN8Ak9p7ye0+Ah3L2w==` 解出 `specialization=7`（该实验并没有向 UnitTypeList 加第 8 项），所以码值域 ≠ `UnitTypeList` 的 7 项——码值 `7` 的含义、与 `All (no bonus)` 的关系未证。Toolkit 文档警告：“重新分配已占用的 deck-code slot 会改变已有卡组码”。
- **改法**：加特化必须成套：本表 + `TShowRoomDeckSerializer.UnitTypes` + `ModifiersForUnitType`（新 `TDeckRulesModifier`）+ 单位 `UnitTypeTokens` / `Filters[3]` + `TDeckConstraints` 行。**不要把 `All (no bonus)` 塞进本表**。

### 3.5 `UnitCategoryList` — 受限年代词表 · 1924 · 2 项（顺序是反的）

| order | 名称（us .dic） | hash | hex |
|---:|---|---:|---|
| 0 | 1981 to 1985 | 62505953911366 | 0x38d94d2de246 |
| 1 | 1980 and less | 62505953911361 | 0x38d94d2de241 |

- **它只列 2 个年代**，不含 `1986 and later` 62505953911425。集合 = `ModifiersForUnitCategory` 的 2 个 key = `TDeckConstraints.Category` 的非 All 值（1980− 211 行、1981–85 226 行）；但**顺序**是 [1981–85, 1980−]，而后两者都是 [1980−, 1981–85]（`MapUnitCategoryToDate`/`Serializer.Categories` 还多 1986+）。
- **解读（推测，未实机）**：这两个是**有年限/有规则的受限年代**；1986+ 是 unrestricted（没有 Constraint 行、没有 `ModifiersForUnitCategory` 条目、无 `TDeckRulesModifier`），所以不进本表。Toolkit：“Unrestricted eras ignore year limits and bonuses.” 真实用途（年代菜单 vs 仅标记）需 TDA-05。
- **改法**：不要把它当完整年代词表，也不要把下标 0 当 1980。改/加年代需同步 `MapUnitCategoryToDate` + `ModifiersForUnitCategory` + `Serializer.Categories` + `ValidCombinations` + 单位 `Filters[2]`/`ProductionYear`；1986+ 的启用见 TDeckConstraints 深档 TDC-03。

### 3.6 `MapUnitCategoryToDate` — 年代 → ProductionYear 上限 · 1925 · 3 项

| 年代 | hash | 上限 | TDeckConstraints 行 | 单位 Filters[2] 行 | NdfDeck 使用 | 全库出现次数 |
|---|---:|---:|---:|---:|---:|---:|
| 1980 and less | 62505953911361 | **1980** | 211 | 1,298 | 2 | 1,515 |
| 1981 to 1985 | 62505953911366 | **1985** | 226 | 348 | 0 | 578 |
| 1986 and later | 62505953911425 | **1990** | **0** | 586 | 2 | 590 |

- 键顺序与 `TShowRoomDeckSerializer.Categories` 完全一致（[1980−, 1981–85, 1986+]，和 `UnitCategoryList` 不同）。
- **含义**：Toolkit 的 `Production-year limit`；单位 `ProductionYear` 与选中年代的年限比较（Toolkit `parameters/units.md` L14：“Compared with the selected era's year limit”）。`TTypeUnitModuleDescriptor.Filters[2]` 实测按 ≤1980 / 1981–85 / ≥1986 分三桶（地面主件 1,275 / 325 / 563；含 FOB 1,298 / 348 / 586），与 `TDeckAttributes` 的 3 个 key 对准（见 TTypeUnit 深档 L296）。TUniteAuSolDescriptor 的 `ProductionYear` 为 1943–1996（2,204 个对象中 2,171 个有值，33 个无）。
- **⚠ 1990 与 1996**：ProductionYear >1990 的 TUniteAuSolDescriptor 有 **242** 个；1986+ 又无约束/无 modifier；Toolkit 说 unrestricted era 忽略年限与加成；两副 1986+ 预置 NdfDeck 含 1991–1994 年的单位。→ 1990 是否真被比较、还是旧“1990”时代占位，**未证**。不要为匹配 1990 去删 1991–96 单位；先做 TDA-06。
- **改法**：改上限 = 改对应 UInt32，但会改变与实际单位的筛选一致性；需同步重算单位 Filters[2]。`1980` 在 TAmmunition.SupplyCost 也出现 4 次，那是纯数值巧合不是引用。

## 4. 与邻表的值级同步（谁引用谁）

**没有任何对象边**。以下都是同一 token 出现在别的表/对象里（值共享）：

| 邻表 | 字段 / 规模 | 与 `TDeckAttributes` 的关系 |
|---|---|---|
| `TShowRoomDeckSerializer` #122358（11 属性） | `CountriesNATO` 17、`CountriesPACT` 9、`Coalitions` 12、`UnitTypes` 7、`Categories` 3；`Nationalities` [0,1]；`MaxExperienceLevel` 5；`MaxNbTransports` 32；`MaxNbSuperTransports` 16；`OtanUnitIds` 1,499；`PactUnitIds` 982 | UnitTypes 与 `UnitTypeList` 同序 7；Categories 与 `MapUnitCategoryToDate` 同序 3；CountriesNATO（17）与 CountriesPACT（9）分别是 `MapFactionToCountry` 两方清单的集合超集（各多 FIN/YUG、SWE；且顺序不同）；Coalitions 12 = 11 联盟 + JUCHE |
| `TShowRoomDeckRuleManager` #121517（9 属性） | `ValidCombinations` 672 → TDeckConstraints；`ModifiersForCountry` 23；`ModifiersForCoalition` 11；`ModifiersForAlliance` 2（key 0/1）；`ModifiersForUnitType` 7；`ModifiersForUnitCategory` 2；`DefaultActivationPoints` 45；`DefaultCostMatrix` 9 key；`DefaultSlotMatrix` 9 key | 23 国 = f2c 23 国；11 联盟 = 11 联盟；7 UT 与 `UnitTypeList` 同序；2 Cat = `UnitCategoryList` 集合（逆序）；共 717 条引用 → 672 个 Constraint + 45 个 Modifier（45/45 入度 1） |
| `TDeckConstraints` ×672（只经 `#121517.ValidCombinations` 引用，每个入度 1） | Country 449 行、Coalition 223 行、UnitType 8 值、Category 3 值 | Country = 23 实名国家 + `DC_ALL_NB` 22；Coalition = 11 联盟；UnitType = 7 + `All` 108；Category = 2 + `All` 235；**1986+ 0 行** |
| `TShowRoomNdfDeck` ×6 | 6 副预置牌组；`ConstraintUnitType` 6/6、`ConstraintCategory` 4/6、`ConstraintCountry` 2/6 | 用了 Naval×2、Armored×2、`None`×2；1980−×2、1986+×2；US、URSS 各 1。`None` 不在本表 |
| 单位 | `TUniteAuSolDescriptor.UnitTypeTokens`、`TUniteDescriptor.UnitTypeTokens`、`TTypeUnitModuleDescriptor.Filters[2]/[3]`、`MotherCountry` 等 | 7 个 UT hash 共 3,532/3,196/3,382/2,058/3,392/2,524/83 次；3 个年代 hash 共 1,515/578/590 次；23 国串大量出现在各单位 MotherCountry |
| `TShowRoomDeckSerializer.Coalitions` 多出的 `JUCHE` | 全库仅 1 次 | 不在任何 map / modifier / constraint；不要当第 12 个可用联盟 |
| `All (no bonus)` 4000379085411852 | 全库 343 次，全部在 `TDeckConstraints`（UnitType 108、Category 235） | 不在本表；不是 `UnitTypeList`/`UnitCategoryList` 成员 |
| `None` 976658470415 | 全库 2 次，仅在 `TShowRoomNdfDeck.ConstraintUnitType` | 不在本表；不是 `All`，也不是 7 个特化之一 |
| `TWargameNationDeck` ×936 | BGTitleToken / DescriptionToken / UnitLimitations | **0 值共享、0 对象边**（与本表无关） |
| `TUIWargameDeckConstraintManager` #122190 | 4 个 TransTableReference（TRAN 322–325：ResourcesForCountry/Coalition/UnitType/Category） | 不是对象引用；没有指向本表 |

### 4.1 token 出现次数（全量叶子扫描，含本表）

| token | 总数 | 主要分布 |
|---|---:|---|
| Motorized | 3,532 | Filters 1,711 / AuSol.UnitTypeTokens 1,699 / Constraints 96 / Unite.UnitTypeTokens 23 / 本表+RM+Ser 各 1 |
| Armored | 3,196 | Filters 1,540 / AuSol 1,526 / Constraints 102 / Unite 23 / NdfDeck 2 / 本表+RM+Ser 各 1 |
| Support | 3,382 | Filters 1,631 / AuSol 1,618 / Constraints 107 / Unite 23 / 本表+RM+Ser 各 1 |
| Marine | 2,058 | Filters 989 / AuSol 974 / Constraints 69 / Unite 23 / 本表+RM+Ser 各 1 |
| Mechanized | 3,392 | Filters 1,638 / AuSol 1,625 / Constraints 103 / Unite 23 / 本表+RM+Ser 各 1 |
| Airborne | 2,524 | Filters 1,213 / AuSol 1,199 / Constraints 86 / Unite 23 / 本表+RM+Ser 各 1 |
| Naval | 83 | Filters[3] 77 / NdfDeck 2 / Constraints 1 / 本表+RM+Ser 各 1 / **UnitTypeTokens 0** |
| 1980 and less | 1,515 | Filters[2] 1,298 / Constraints 211 / NdfDeck 2 / 本表 2 / RM 1 / Ser 1 |
| 1981 to 1985 | 578 | Filters 348 / Constraints 226 / 本表 2 / RM 1 / Ser 1 |
| 1986 and later | 590 | Filters 586 / NdfDeck 2 / 本表 Map 1 / Ser 1 / **Constraints 0、RM 0** |
| All (no bonus) | 343 | TDeckConstraints.UnitType 108 + TDeckConstraints.Category 235；别处 0 |
| JUCHE | 1 | 仅 TShowRoomDeckSerializer.Coalitions |

> “本表 2” = `MapUnitCategoryToDate` key + `UnitCategoryList` 元素各 1；`UnitTypeList` 中各 1。`RM` = `ModifiersFor*` 的 key。`Ser` = serializer 列表。

## 5. 典型样本：T-34/85M 在六字段里怎么落位

| 事实 | 值 | 落在 `TDeckAttributes` 的哪里 |
|---|---|---|
| `Unit_T34_85M` #19914 | `MotherCountry = RDA` | `MapFactionToCountry[1]`（REDFOR/PACT）的成员 |
| 国家 RDA | — | `MapCoalitionToCountry["NSWP"] = [RDA, POL, TCH]`；`MapFactionToCoalition[1]` 有 NSWP |
| `ProductionYear = 1969` | ≤1980 | 对应 `62505953911361`（1980 and less），`MapUnitCategoryToDate` 上限 1980 |
| `UnitTypeTokens = [Motorized, Support, Mechanized, Armored]` | 4 个 token | 4 个都在 `UnitTypeList`；**不是按 UnitTypeList 顺序排的** |
| 与 `TDeckAttributes` 的对象关系 | 无 | 全库入边 0，所以 unit/module/company 链 0 边 |

`Unit_T34_85M1 #19915` 是同一组 token 的波兰版（`MotherCountry = POL`，`ProductionYear = 1969`）。

## 6. 怎么用 / 怎么改

### 6.1 编辑机制

- 这是**单例**：定位 `#121331`，不要 clone。没有 `ClassNameForDebug`，用 `Model.by_id[121331]` 或 class 名。
- 6 个字段都是**内嵌值**；rd_mod 的 `Editor.patch` 是整组读-改-写 MapList。追加成员/联盟 = 读旧 list，拼新 list，写回，不是改子对象引用。
- 改完做**读回校验**：6 个字段规模 = **23 / 11 / 25 / 7 / 2 / 3**（成员不同国家 19），并核对 0 条悬空、邻表集合一致。只写本表几乎一定会产生“词表已变、菜单/约束/加成没变”的漂移。

### 6.2 改/加联盟成员（有社区实机范本）

`rd_mod country_probe.py` 的 SAHOL recipe（社区记录，实机成功；本轮未跑）：

1. `MapFactionToCoalition[0]` 追加 `SAHOL`；
2. `MapCoalitionToCountry` 追加 `SAHOL → [SA, HOL]`；
3. `ModifiersForCoalition` 追加 `SAHOL → 克隆自 NLGR #121500 的 TDeckRulesModifier`；
4. `ValidCombinations` 追加从 `TDeckConstraints` 中克隆的 NLGR **16 行**（改 `Coalition` 为 `SAHOL`）；
5. `TShowRoomDeckSerializer.Coalitions` 末尾追加 `SAHOL`；
6. UI 旗帜 `components.ndfbin` + `interface_outgame.dic` 显示名（另配）。
7. 实测：建 SAHOL 牌组，选 OLIFANT BV（SA）+ LARO CO（HOL），保存、重开、进 Mud Fight 并部署都成功；单张联盟旗是借 NLGR 的占位。

若只是给**已有联盟**增减成员：改 `MapCoalitionToCountry[联盟]` 的 List 即可作为第一手尝试（rd_mod 文档称这是核心入口），但“只改成员表”的最小实验未做过 → TDA-02。

### 6.3 改/加特化

- 词表：`UnitTypeList`（本表）+ `TShowRoomDeckSerializer.UnitTypes` + `TShowRoomDeckRuleManager.ModifiersForUnitType` → 新 `TDeckRulesModifier`。
- 单位资格：`TUniteAuSolDescriptor.UnitTypeTokens`、`TUniteDescriptor.UnitTypeTokens`、`TTypeUnitModuleDescriptor.Filters[3]`。
- 合法性：`TDeckConstraints` 加行（参考现成 owner 的 7 组）。
- 码：`specialization` 3 bits；社区文档说 3-bit 已被 7 真特化 + 通用类型占满，rd_mod 的 SPECIAL 实机导出样本 `specialization=7` 而该实验未向 UnitTypeList 加第 8 项 → 码值域比 UnitTypeList 的 7 项宽，码值 7 的含义未证；重排会改变已有卡组码。
- 只加 `UnitTypeList` 不加其余预计 0 效果或异常（待 TDA-04/08）。

### 6.4 改/加年代 / 年限

- 词表：`UnitCategoryList`（受限 2 个） + `MapUnitCategoryToDate`（3 个上限） + `Serializer.Categories`（3 个）。
- 规则：`ModifiersForUnitCategory`（2 个）+ `TDeckConstraints.Category`。
- 单位：`TTypeUnitModuleDescriptor.Filters[2]` 与 `ProductionYear`。
- 1986+ 目前是“unrestricted”形态：不在 `UnitCategoryList`、0 约束、0 modifier；但它在 `MapUnitCategoryToDate`（1990）、`Serializer.Categories`、`Filters[2]`、2 副 NdfDeck 中。要把它变成有约束/有加成的年代，需按 TDC-03 成套补，且先回答 1990 上限问题。

### 6.5 改国家 / 阵营

- 已生效的路线是**复用现有国家**：改显示/旗帜/单位归属；`MapFactionToCountry` 与 `MapCoalitionToCountry` 是数据入口（rd_mod 记录）。
- **新增第 24 个国家**：rd_mod `--with-russia` 数据补齐后实机仍失败 → 原生 23 国索引容量有限；不建议走纯数据新增国家路线。
- 改归属至少牵动：本表 `MapFactionToCountry`、单位 `MotherCountry`/`Nationalite`、`ModifiersForCountry`、`TDeckConstraints`、`Serializer.CountriesNATO/PACT`、`OtanUnitIds/PactUnitIds`、运输搭配、旧卡组编码、旗帜/词典。未完整实机。

### 6.6 最小同步集速查

| 你想改的东西 | 本表字段 | 还要同步（值共享，非引用） |
|---|---|---|
| 某联盟成员国 | `MapCoalitionToCountry[联盟]` | 通常只此一处；新联盟再加 §6.2 全套 |
| 某方可用联盟 | `MapFactionToCoalition[side]` | 新联盟需 `MapCoalitionToCountry`、`ModifiersForCoalition`、`ValidCombinations`、`Serializer.Coalitions` |
| 某方可用国家 | `MapFactionToCountry[side]` | `ModifiersForCountry`、`TDeckConstraints`、`Serializer.CountriesNATO/PACT`、旗帜/词典、单位 `MotherCountry`/`Nationalite` 等 |
| 特化集合/名称 | `UnitTypeList` | `Serializer.UnitTypes`、`ModifiersForUnitType`、单位 tokens/Filters[3]、`TDeckConstraints` |
| 年代集合/年限 | `UnitCategoryList`、`MapUnitCategoryToDate` | `Serializer.Categories`、`ModifiersForUnitCategory`、`TDeckConstraints`、单位 Filters[2]/ProductionYear |
| 新增“无加成/不限”值 | （不在本表） | `All (no bonus)` 只在 `TDeckConstraints`；`None` 只在 `TShowRoomNdfDeck`——不要误加到本表 |

## 7. 坑（按踩中概率）

1. **把它当牌组**：它不是牌组、不是规则，也不给加成。要看牌组内容 → `TShowRoomNdfDeck`；要合法性 → `TDeckConstraints` + `ValidCombinations`；要加成 → `TDeckRulesModifier`；要序列化名单 → `TShowRoomDeckSerializer`。
2. **以为改这里会自动传播**：对象引用 0、值共享多处；`UnitTypeList` 与 `Serializer.UnitTypes`、`ModifiersForUnitType`、单位 tokens/Filters[3] 是独立副本。
3. **把 serializer 的 17/9 当阵营名单**：serializer 的 `CountriesNATO` 多 FIN/YUG、`CountriesPACT` 多 SWE（26 条目 = 23 国 + 3 个双侧重复）；本表 `MapFactionToCountry` 是 15+8=23、两方互斥。且顺序不同（NATO 的 FIN/YUG 插在 ISR 后，不是末尾）。
4. **JUCHE 当第 12 个联盟**：只在 `TShowRoomDeckSerializer.Coalitions` 出现 1 次；所有 map / modifier / constraints 里都没有。
5. **以为每个国家必属某联盟**：ISR、SA、ITA、URSS 不在任何联盟；RFA 属 3 个，CAN/DAN/POL/TCH 各属 2 个。无联盟不等于无国家约束。
6. **按列表下标对名字**：`UnitCategoryList` = [1981–85, 1980−] 与其他两处相反；`MapCoalitionToCountry` key 顺序也不是阵营分组顺序。只有 `UnitTypeList` == `Serializer.UnitTypes` == `ModifiersForUnitType` key 三处同序（已核）。卡组码槽位是否用其中某个顺序未证。
7. **以为 1986+ 不存在/不可用**：它不在 `UnitCategoryList`，但 `MapUnitCategoryToDate`、`Serializer.Categories`、单位 Filters[2]、2 副 NdfDeck 都有；只是没有 Constraint/Modifier。反过来，也别以为它有加成。
8. **把 1990 当硬上限**：ProductionYear 最大 1996；>1990 有 242 个 TUniteAuSolDescriptor；1986+ 无 modifier，Toolkit 说 unrestricted era 忽略年限。TShowRoomNdfDeck 1986+ 预置牌含 1991–1994 单位。不要为 1990 去裁单位。
9. **把 `All (no bonus)` 或 `None` 塞进本表**：All（4000379085411852）只在 TDeckConstraints（343 次）；社区速查表写成 little-endian 字节串 `0C565AD652360E00` 指的就是它；None（976658470415）只在 TShowRoomNdfDeck（2 次）；两者都不属于 7 特化/3 年代词表。
10. **用 UnitTypeTokens 判断 Naval**：本表有 Naval，`TDeckRulesModifier` 也有 Naval 的 `IsNavalDeck=True` 规则，但单位 `UnitTypeTokens` 从没 Naval（0），只有 77 个 `Filters[3]` 有。资格路径未验（TU-T2）。
11. **新增国家只补数据**：rd_mod `--with-russia` 实机失败；原生 23 国索引闭包。现有国家的 `URSS` 拼写不是 `USSR`。
12. **新增联盟只加一个 key**：SAHOL 的成功是因为同步了 map + modifier + constraints + serializer；只改本表会缺规则/序列化。
13. **把 TDeckAttributes 放进 /unit 页面找**：0 入边，unit 图不可达；须用全局对象工具。
14. **类型混用**：`MapFactionToCountry`/`MapFactionToCoalition` 的 key 是 Int32；`MapCoalitionToCountry` key 是 TableString；UnitType/UnitCategory 是 `LocalisationHash` (u64)；`MapUnitCategoryToDate` value 是 UInt32。别把国家码写成 hash，也别把 hash 当普通整数比较。
15. **只看本表不看其它表**：国家串在 TAcknowUnitDescriptor / TUniteAuSolDescriptor / TTypeUnitModuleDescriptor / TUniteDescriptor 的 `MotherCountry` 出现（合计上千次），联盟串只在 Deck 四类表出现；改阵营要逐处同步。
16. **不备份就改**：写错 hash 在存储层不会报错；先用只读 diff 记录旧值，再整段写回，读回做集合/计数校验。

## 8. 证据与复算（只读）

- **数据源**：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top-level。
- **类**：class index 352；实例 1 个 `#121331`；6 个声明属性 prop id 1920–1925 全填充；无 debug 名；无其它类声明这 6 个属性名。
- **引用**：全库递归扫描 385,812 条 ObjectReference（含 MapList key 位置 47 条；只算 value 位置为 385,765）→ 目标是 `#121331` 的 0 条；`#121331` 内 0 条 ObjectReference。
- **MapFactionToCountry**：0 侧 15、1 侧 8，合计 23、互斥；= `ModifiersForCountry` 23 key；= `TDeckConstraints.Country` 23 个实名（另有 `DC_ALL_NB` 22 行不在 map）。
- **MapFactionToCoalition**：0 侧 7、1 侧 4，11 个 = MapCoalitionToCountry 11 key = ModifiersForCoalition 11 key = Constraints.Coalition 11 值。
- **MapCoalitionToCountry**：11 key / 25 成员 / 19 不同国家；25/25 同阵营；4 国无联盟、5 国多联盟。
- **UnitTypeList**：7 项，与 `TShowRoomDeckSerializer.UnitTypes`、`ModifiersForUnitType` key 逐项同序。
- **UnitCategoryList**：2 项，集合 = ModifiersForUnitCategory keys = Constraints.Category 非 All 值；顺序 [366, 361] 与后两者相反。
- **MapUnitCategoryToDate**：{361:1980, 366:1985, 425:1990}，键序 = Serializer.Categories。
- **Serializer**：#122358 的 11 字段（CountriesNATO 17 / CountriesPACT 9 / Coalitions 12 / UnitTypes 7 / Categories 3 / Nationalities [0,1] / MaxExperienceLevel 5 / MaxNbTransports 32 / MaxNbSuperTransports 16 / OtanUnitIds 1,499 / PactUnitIds 982）。
- **规则管理器**：#121517 的 9 字段、717 条对象引用 = 672 constraints + 45 modifiers；45 个 TDeckRulesModifier 全部入度 1。
- **约束**：672 行（Country 449 = 23 国 + DC_ALL_NB 22；Coalition 223 = 11 联盟）；UnitType = 7 特化 + All 108；Category = 2 年代 + All 235；1986+ 0 行；Naval 仅 1 行（DC_ALL_NB×Naval×All）。
- **token 全量**：见 §4.1 表；`All` 343 只在 constraints；`JUCHE` 1 次只在 serializer；`None` 2 次只在 NdfDeck。
- **单位年份**：TUniteAuSolDescriptor 2,204 个中 2,171 个有 ProductionYear（1943–1996）；>1990 242 个。有 Filters[2] 的 2,163 个按 ≤1980 / 1981–85 / ≥1986 = 1,275 / 325 / 563，与 Filters[2] 一致（含 FOB 全件 1,298 / 348 / 586）。
- **T-34 样本**：`Unit_T34_85M #19914`：MotherCountry RDA、ProductionYear 1969、UnitTypeTokens [Motorized, Support, Mechanized, Armored]。
- **RTTI/EXE**：`re_rtti.txt` L8072–8073 的 `TDeckAttributes` + `TSingleton`；`WarGame3.exe` 的 0x15ba234 字段名表与 0xbca5f0 反射注册块（只确认字段注册）。
- **社区**：rd_mod `DECK_AND_FACTIONS.md` 的 SAHOL 实机成功 / `--with-russia` 失败；Toolkit `parameters/decks.md`、`guides/decks.md`、`tutorials/decks/{era,specialization}.mdx`、`tutorials/units/change-membership.mdx`；`TK3600` 速查表 7 个 deck category hash + cate A/B/C 与本地解码一致。

复算脚本（只读，写在 `%TEMP%`）：加载 `core.ndf_explore.Model`，遍历 `n.objects` 全部 prop 的 `T_TABLESTRING / T_LOCALISATIONHASH / T_UINT32 / T_OBJECTREF` 叶子，统计 (class, prop) 频次；用 `schema_audit.load_dic_index(game_data.GameData(), 'us')`（325 个 .dic / 11,992 键）解码 hash。本轮在工作区只写了这两个交付文件。

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 要验证什么 | 最小改法 / 观察点 | 判据 |
|---|---|---|---|
| **TDA-01** faction-country-menu | `MapFactionToCountry` 是否决定每方可选国家 | 只把 SWE 追加到 `MapFactionToCountry[1]`（SWE 的 modifier、constraints、serializer 两侧都已有）；再试从 `[0]` 删除 | 追加后 REDFOR 出现 SWE、删除后 BLUFOR 消失 → 是菜单门槛；无变化 → 另有门槛 |
| **TDA-02** coalition-members-direct-edit | `MapCoalitionToCountry` 成员是否直接给联盟牌组加国家单位池 | 只给 `MapCoalitionToCountry["NLGR"]` 追加 ITA；看 NLGR 牌组能否选意大利单位；再删 RFA 做反向 | 出现/消失 → 直接生效；无变化 → 另有门控 |
| **TDA-03** faction-coalition-menu | `MapFactionToCoalition` 是否决定每方联盟菜单 | 只把 EURO 也追加到 `[1]`；只从 `[0]` 删 NLGR | 菜单跟随 → 是菜单表；不跟 → 读 Serializer |
| **TDA-04** unittypelist-order-and-sentinel | `UnitTypeList` 的消费方/顺序语义/缺 All | 只交换列表前两项；只追加 `All (no bonus)`；看菜单顺序、导出 code `specialization` 字段 | 顺序影响菜单/码 → 槽位相关；不影响 → 只是集合；All 是否可显示 |
| **TDA-05** unitcategorylist-menu | `UnitCategoryList` 是否驱动年代菜单 | 只把 1986+ 加入本表；只删 1981–85；看年代选项 | 选项增/减 → 驱动菜单；无变化 → 另有用途/残留 |
| **TDA-06** era-year-limit | `MapUnitCategoryToDate` 是否真被比较（尤其 1986+→1990） | 把 1981–85 的 1985 改 1984 看 1985 年单位；把 1986+ 的 1990 改 1980 或 1996 看 1986+ 单位池 | 单位池变化 → 上限生效；1986+ 不变 → unrestricted |
| **TDA-07** naval-eligibility | Naval 牌组资格读 `UnitTypeTokens` 还是 `Filters[3]` | 看 77 个仅 Filters[3] 有 Naval 的单位在 Naval 牌组是否可选；再给普通单位只改 UnitTypeTokens 加 Naval | 两路对照确定读哪边（TU-T2） |
| **TDA-08** cross-table-copy-drift | 不同步会怎样 / 最小同步集 | 只给 `UnitTypeList` 追加重复 Motorized；只删 NLGR 成员不动其它表；读回并开组牌器 | 存储层可写但 UI/规则异常 → 证明须同步；记录报错/回退 |

## 10. 未决问题

1. **原生消费点未逐处定位**：RTTI 只证明 TSingleton，EXE 只做了字段反射注册；哪个界面/函数读 `UnitTypeList`/`UnitCategoryList`（而不是 serializer 的同名列表）未知。
2. **顺序是否 = deck-code slot**：`UnitTypeList` 与 serializer 同序；`UnitCategoryList` 却只有 2 项且逆序，而卡组码有 `specialization` 3 bits + `era` 2 bits，rd_mod 实机导出解出 `specialization=7, era=2`。无法同时用 `UnitCategoryList` 解释 era 槽位，具体映射未证。
3. **1986+→1990 是否真的生效**：ProductionYear 最大 1996；242 个单位 >1990；1986+ 没有 constraints/modifier；Toolkit 说 unrestricted era 忽略年限；预置 NdfDeck 含 1991–1994 单位。1990 是占位、旧“1990 时代”残留，还是真上限？
4. **`UnitCategoryList` 为什么只列 2 个年代**：是“只列受限年代”，还是 UI 年代菜单表/旧数据残留？把它加上 1986+ 会怎样？
5. **`All (no bonus)` 与第 8 个 code**：All 在 TDeckConstraints 有 108/235 行，却不在两个 list；`specialization=7` 是否就是通用/无加成编码？`All` 与 `None` 哪个才是“无特化”的真实语义？
6. **`MapFactionToCountry` vs Serializer 17/9 的 FIN、YUG、SWE 双列**：哪张表真正控制单国选择/序列化？rd_mod 只证明归属入口包括 map + 单位 `Nationalite`，没有“只改 map”的实机。
7. **顺序语义**：`MapFactionToCountry` / `MapFactionToCoalition` / `MapCoalitionToCountry` 的列表顺序是否影响菜单或编码？
8. **只改 `MapCoalitionToCountry` 成员**能否实机生效（SAHOL 是全新 key 的全套 recipe）；跨阵营成员会怎样？
9. **原生 23 国索引闭包**：具体限制在哪些界面/函数、是否有其他安全的复用/替换路线（超出本类）。
10. **`TUIWargameDeckConstraintManager` 的 4 个 TRAN 资源**（322–325）与这些 token 的 UI 对应关系未解。
11. **生效时机**：改完是否需要重开组牌器/重启游戏、旧存档/旧卡组码兼容怎样，未测。
12. **`TWargameNationDeck`（936 战役战斗群）** 有独立的阵容/限制体系，与本表 0 值共享、0 对象边；其国家/阵营判断不在 `TDeckAttributes`。

## 11. 来源

**仓库数据 / 文档**

- `docs/modules/DEEP_PLAN.md` §2（深度标准）；`data/reports/schema_reference.json` → `TDeckAttributes`。
- `docs/NDF_DATA_GRAMMAR.md` §2.1–2.2（L92–112：`TShowRoomDeckSerializer` + `TDeckAttributes #121331` 的映射表；L121–134 国家登记）。
- `docs/UNIT_SCHEMA.md` L615；`docs/modules/05-identity-logic.md` L57。
- 邻表深档：[TDeckConstraints.md](TDeckConstraints.md) / [.json](../../../data/modules/deep/TDeckConstraints.json)（尤其 L75–96、L115–155、L260、L288–293）；[TDeckRulesModifier.md](TDeckRulesModifier.md) / [.json](../../../data/modules/deep/TDeckRulesModifier.json)；[TShowRoomNdfDeck.md](TShowRoomNdfDeck.md) / [.json](../../../data/modules/deep/TShowRoomNdfDeck.json)；[TShowRoomNdfDeckPack.md](TShowRoomNdfDeckPack.md)；[TTypeUnitModuleDescriptor.md](TTypeUnitModuleDescriptor.md)（L143、L161、L196–207、L272、L296、L320）；[TWargameNationDeck.md](TWargameNationDeck.md)（L252、L348）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L8072–8073（`TDeckAttributes` + `TSingleton`）。
- 本机 `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（只读）：`.rdata` 0x15ba234–0x15ba29c 六个字段名；`.text` 0xbca5f0 反射注册块（偏移 0x44/0x4c/0x54/0x5c/0x6c/0x7c）。
- `data/modules/deep/TWargameNationDeck.json`、`TTypeUnitModuleDescriptor.json`、`TShowRoomNdfDeck.json`（数字交叉核对）。
- `docs/SCHEMA_AUDIT.md`（UnitType hash 词表旁证）。

**社区 / 研究仓库**

- `archive/research/rd_mod-src/development/docs/DECK_AND_FACTIONS.md`（SAHOL 联盟实机；`MapCoalitionToCountry` 核心入口；“国家蓝红归属入口：MapFactionToCountry 和单位 Nationalite”；`--with-russia` 失败候选）。
- `archive/research/rd_mod-src/development/tools/runtime/country_probe.py`（L45–57：读 `TDeckAttributes`，整组改写/追加 `MapFactionToCountry`、`MapFactionToCoalition`、`MapCoalitionToCountry`）。
- `archive/research/rd_mod-src/development/docs/SPECIAL_CATEGORY.md`（实机导出码 `@SN8Ak9p7ye0+Ah3L2w==`；26-bit 头）。
- `archive/research/rd_mod-src/development/tools/runtime/special_category/deck_code.py`、`test_deck_code.py`（`specialization` 3 bits、`era` 2 bits；样本 `specialization=7, era=2`）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md`（L6–57：Members、Combinations、Deck-code slot、unrestricted era）；`guides/decks.md`（L10–30）；`tutorials/decks/era.mdx`、`tutorials/decks/specialization.mdx`、`tutorials/units/change-membership.mdx`、`parameters/units.md` L14–16。
- 社区速查表：TK3600's cheat sheets — <https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets>（7 个 deck category hash + cate A/B/C；与本地 us `.dic` 解码一致）。
