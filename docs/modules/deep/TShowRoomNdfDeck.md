# TShowRoomNdfDeck · 展示厅 NDF 预置牌组（牌组头）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-showroomdeck` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用 / 全部取值 = 全量只读复算；运行语义未实机）
>
> 机器可读版：[data/modules/deep/TShowRoomNdfDeck.json](../../../data/modules/deep/TShowRoomNdfDeck.json)。数据源：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象）。只读分析：未启动游戏、未改 NDF、未改其它文件。

## 0. 一句话

**`TShowRoomNdfDeck` 是 6 副「展示厅 NDF 预置牌组」的牌组头**：`NameToken` 显示名 + 可选的 `Nationality`（阵营 0/1）、`ConstraintCountry`（国家码）、`ConstraintUnitType`（特化 token）、`ConstraintCategory`（年代 token）标签 + 有序 `UnitPacks` 列表（30/9/31/9/43/38 = 160 个 `TShowRoomNdfDeckPack`）。只有 `TShowRoomNdfDeckManager.DecksByNation` 按阵营引用它们（6 条入边，每个 deck 入度 1）。

## 1. 在对象图里的位置

```text
TShowRoomNdfDeckManager #122357                       (top-level, TSingleton)
  DecksByNation MapList[2]                            (TWargameNationalite → evector<refptr<TShowRoomNdfDeck>>)
   ├─ 0 → [ #122274 US Battlegroup, #122222 BLUFOR Naval Deck, #122191 BLUFOR Starter Deck ]
   └─ 1 → [ #122318 Soviet Battlegroup, #122264 REDFOR Naval Deck, #122232 REDFOR Starter Deck ]

TShowRoomNdfDeck #122232 "REDFOR Starter Deck"        (top-level, class id 359)
  NameToken           → 221122185968075726  ("REDFOR Starter Deck")
  Nationality         = 1
  ConstraintUnitType  → 976658470415        ("None")
  ConstraintCategory  → 62505953911425      ("1986 and later")
  ConstraintCountry     (缺省)
  UnitPacks List[31]
    [17] ── ObjectReference ─▶ TShowRoomNdfDeckPack #122250
                                  ├─ MainUnit        → #19915 Unit_T34_85M1 (TUniteAuSolDescriptor)
                                  └─ ExperienceLevel = 1
```

- 本类**唯一入边**：`TShowRoomNdfDeckManager #122357.DecksByNation` 的 2 个 key × 3 个列表元素 = 6 条。全库 126,019 对象递归扫描（385,812 条 ObjectReference 边）没有其它引用。
- 本类**唯一出边**：6 个 `UnitPacks` 列表 → 160 条 → 160 个不同 `TShowRoomNdfDeckPack`（各入度 1，无共享）。不引用单位/模块/选择器，也不引用 `TDeckConstraints`、`TDeckRulesModifier`、`TShowRoomDeckSerializer`、`TShowRoomDeckRuleManager`、`TShowRoomNdfDeckManager`。
- 6 个 deck 全部 **top-level=True**；但无 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId`。可按对象 id 或解码后的 `NameToken` 定位（不能按名字字符串搜）。
- 相邻单例布局：`TUIWargameDeckConstraintManager #122190`、deck/pack 块 #122191–122356、`TShowRoomNdfDeckManager #122357`、`TShowRoomDeckSerializer #122358`；规则层 `TShowRoomDeckRuleManager #121517` 与 `TDeckAttributes #121331` 另有对象。RTTI 证实 `TShowRoomNdfDeckManager` 是 `TSingleton`（L8171–8174）。
- `TShowRoomNdfDeckPack` 的 4 个字段（MainUnit / ExperienceLevel / OptionalTransport / OptionalSuperTransport）与 160 包细账见 [docs/modules/deep/TShowRoomNdfDeckPack.md](TShowRoomNdfDeckPack.md)。

## 2. 全量账目

| 项目 | 数值 |
|---|---|
| 实例 | **6**（class id 359；schema_reference.objects=6） |
| 对象 id | 122191、122222、122232、122264、122274、122318（全部 top-level=True） |
| 声明属性 | **6**：PROP 1956 `NameToken`、1957 `ConstraintUnitType`、1958 `ConstraintCategory`、1959 `UnitPacks`、1964 `Nationality`、1965 `ConstraintCountry`（1960–1963 是 Pack 的 4 字段） |
| 属性个数分布 | 3 字段 1 个 / 4 字段 2 个 / 5 字段 2 个 / 6 字段 1 个 |
| 入边 | **6** = `TShowRoomNdfDeckManager.DecksByNation`；每个 deck 入度 1 |
| 出边 | **160** = `UnitPacks`；160 个不同 `TShowRoomNdfDeckPack`（每包入度 1） |
| 字段填充 | NameToken 6/6、ConstraintUnitType 6/6、ConstraintCategory 4/6、UnitPacks 6/6、Nationality 3/6、ConstraintCountry 2/6 |
| 显示名 | 6 个唯一 LocalisationHash；全库只被本类 `NameToken` 各用 1 次 |
| debug/short 名 | 无（0/6） |
| 对象共享 | 无（deck 入度 1；160 个包分属 6 个互不重叠的 list，每包入度 1） |

### 2.1 六副预置牌组（按 id 升序）

| idx | deck id | 显示名（NameToken hash） | mgr key / list idx | Nationality | ConstraintUnitType | ConstraintCategory | ConstraintCountry | UnitPacks（id 区间） |
|---:|---:|---|---:|---:|---|---|---|---|
| 0 | 122191 | BLUFOR Starter Deck (`221122185968010655`) | 0 / 2 | — | None | 1986 and later | — | 30（122192–122221） |
| 1 | 122222 | BLUFOR Naval Deck (`221122246063998367`) | 0 / 1 | — | Naval | — | — | 9（122223–122231） |
| 2 | 122232 | REDFOR Starter Deck (`221122185968075726`) | 1 / 2 | 1 | None | 1986 and later | — | 31（122233–122263） |
| 3 | 122264 | REDFOR Naval Deck (`221122246064063438`) | 1 / 1 | 1 | Naval | — | — | 9（122265–122273） |
| 4 | 122274 | US Battlegroup (`53985045533443`) | 0 / 0 | — | Armored | 1980 and less | US | 43（122275–122317） |
| 5 | 122318 | Soviet Battlegroup (`221122745301619459`) | 1 / 0 | 1 | Armored | 1980 and less | URSS | 38（122319–122356） |

- **manager 顺序 ≠ id 顺序**：`DecksByNation[0] = [122274, 122222, 122191]`，`DecksByNation[1] = [122318, 122264, 122232]`；两边同序 **Battlegroup → Naval → Starter**。id 升序是 Starter→Naval→Starter→Naval→Battlegroup→Battlegroup。
- `ConstraintCountry` 的 schema samples 是字符串池索引 343/347；解出实际字符串是 **US / URSS**。`Nationality` 只有 1（REDFOR 显式），BLUFOR 3 副全部省略（按惯例缺省=0）。
- 六副合计 30+9+31+9+43+38 = **160**。T-34 卡在 #122232 的 `UnitPacks[17]` → #122250。

### 2.2 字段取值分布

| 字段 | 类型 | 填充 | 取值分布（`count`） |
|---|---|---|---:|
| `NameToken` | LocalisationHash | 6/6 | 6 个唯一值：BLUFOR Starter Deck / BLUFOR Naval Deck / REDFOR Starter Deck / REDFOR Naval Deck / US Battlegroup / Soviet Battlegroup（各 1） |
| `ConstraintUnitType` | LocalisationHash | 6/6 | `None` 976658470415 ×2（122191、122232）；`Naval` 62506243794138 ×2（122222、122264）；`Armored` 4000399303472732 ×2（122274、122318） |
| `ConstraintCategory` | LocalisationHash | 4/6 | `1986 and later` 62505953911425 ×2；`1980 and less` 62505953911361 ×2；**缺** ×2（122222、122264） |
| `UnitPacks` | List | 6/6 | 长度 30/9/31/9/43/38；160 条 → 160 个不同目标 |
| `Nationality` | Int32 | 3/6 | `1` ×3（122232、122264、122318）；**缺** ×3（122191、122222、122274；全部 manager key 0） |
| `ConstraintCountry` | TableString | 2/6 | `US`（字符串池索引 343）×1（122274）；`URSS`（347）×1（122318）；缺 ×4 |

- 6 个 `NameToken` hash 在 126,019 个对象的全部 LocalisationHash 值里各只出现 1 次，且只在本类；`None` 976658470415 也只在本类出现 2 次。
- `Naval`/`Armored`/年代 hash/`US`/`URSS` 与 `TShowRoomDeckSerializer`、`TShowRoomDeckRuleManager`、`TDeckConstraints`、`TDeckAttributes`、`TTypeUnitModuleDescriptor` 等共享（值共享，不是对象引用；精确计数在 JSON `distribution[].values[].cross_use`）。
- `1981 to 1985` (62505953911366) 在 serializer.Categories 有，但本类没有 deck 使用。

### 2.3 约束与内容交叉核对（数据说：不是硬筛）

逐包读 160 个 `MainUnit` 的 `MotherCountry` / `ProductionYear` / `UnitTypeTokens`：

| deck | 主单位 | 国家分布 | 年份（有年份） | 缺年 | 有年份 `<1986` | 有年份 `>1980` | Armored / Naval token |
|---|---:|---|---:|---:|---:|---:|---:|
| 122191 BLUFOR Starter | 30 | US11 RFA6 FR5 ANZ3 UK2 ROK1 SWE1 JAP1 | 1955–1991（30） | 0 | 22 | 14 | 19 / 0 |
| 122222 BLUFOR Naval | 9 | US3 FR2 JAP1 RFA1 ROK1 ANZ1 | 1970–1992（9） | 0 | 6 | 5 | 8 / 0 |
| 122232 REDFOR Starter | 31（FOB 1） | URSS20 CHI3 NK3 RDA3 POL2 | 1960–1994（30） | 1 | 21 | 18 | 22 / 0 |
| 122264 REDFOR Naval | 9 | URSS5 CHI3 NK1 | 1970–1994（9） | 0 | 3 | 6 | 8 / 0 |
| 122274 US Battlegroup | 43（FOB 1） | US40 ROK1 FR1 ANZ1 | 1951–1992（42） | 1 | 41 | 1 | 43 / 0 |
| 122318 Soviet Battlegroup | 38（FOB 1） | URSS38 | 1960–1980（37） | 1 | 37 | 0 | 38 / 0 |

- **1986 and later 不是内容筛选**：两副 Starter 分别有 22/30、21/30 个有年份单位早于 1986（最早 1955 / 1960；最晚 1991 / 1994）。US Battlegroup 在 `1980 and less` 下含唯一晚于 1980 的 `Unit_Lafayette #20271`（FR，1992）。
- **ConstraintCountry 不是硬白名单**：US Battlegroup 的 43 个主单位 = US40 + ROK1 + FR1 + ANZ1；只有 Soviet Battlegroup 是单一 URSS。US/Soviet 均有 1 个 FOB 无年份（`TUniteDescriptor`）。
- **ConstraintUnitType=Armored 与内容一致**：43/43、38/38 个主单位带 `Armored` `UnitTypeTokens`。**Naval 不是单位 tag**：全库没有任何单位的 `UnitTypeTokens` 含 Naval；两副 Naval 的 9+9 个主单位都是 0。`None` 则是“无特化”哨兵。
- **TDeckConstraints（672 行）值匹配**：

| deck | UT / Cat / Country | 命中 TDeckConstraints |
|---|---|---|
| 122191 BLUFOR Starter | None / 1986 and later / — | **0 行**（None 与 1986+ 都不是 672 行的值） |
| 122222 BLUFOR Naval | Naval / 缺 / — | 1 行 `#121539 DC_ALL_NB×Naval×All (no bonus)`；deck 没有 ConstraintCountry，未按 owner 匹配 |
| 122232 REDFOR Starter | None / 1986 and later / — | **0 行** |
| 122264 REDFOR Naval | Naval / 缺 / — | 1 行（同 `#121539`） |
| 122274 US Battlegroup | Armored / 1980 and less / US | 1 行 `#121555`（同 UT×Cat 的任意 owner 行共 31） |
| 122318 Soviet Battlegroup | Armored / 1980 and less / URSS | 1 行 `#121863`（同 UT×Cat 的任意 owner 行共 31） |

- TDeckConstraints 用 `All (no bonus)` 4000379085411852 表示无限制，**不是**本类的 `None` 976658470415；`1986 and later` 在 TDeckConstraints 中 **0 行**（见 TDeckConstraints 深档 L87/L314）。所以**不能拿 TDeckConstraints 校验预置牌组**；预置牌组与玩家组牌规则是两套轴，只共用 token 词表。

### 2.4 共享

- **对象层：无共享。** 6 个 deck 入度 1；6 个 `UnitPacks` 的 160 个元素互不重叠，160 个包的入度全 = 1。没有「同一列表对象」被两个 deck 引用（列表是内嵌值）。
- **值层：共享 token。** 详见 §2.2 与 JSON `distribution`；类型汇总：
  - `None` (976658470415) → 只在本类 `ConstraintUnitType` 2 次；`NameToken` 6 个 hash 只在本类 `NameToken`。
  - `Naval` (62506243794138) → `TTypeUnitModuleDescriptor.Filters` 77、`TDeckAttributes.UnitTypeList` 1、`TShowRoomDeckRuleManager.ModifiersForUnitType` 1、`TDeckConstraints.UnitType` 1、`TShowRoomNdfDeck.ConstraintUnitType` 2、`TShowRoomDeckSerializer.UnitTypes` 1；**`UnitTypeTokens` 0**。
  - `Armored` (4000399303472732) → `TUniteAuSolDescriptor.UnitTypeTokens` 1,526、`TUniteDescriptor.UnitTypeTokens` 23、`TTypeUnitModuleDescriptor.Filters` 1,540、`TDeckAttributes.UnitTypeList` 1、`TShowRoomDeckRuleManager.ModifiersForUnitType` 1、`TDeckConstraints.UnitType` 102、`TShowRoomDeckSerializer.UnitTypes` 1、本类 2。
  - `1986 and later` (62505953911425) → `TTypeUnitModuleDescriptor.Filters` 586、`TDeckAttributes.MapUnitCategoryToDate` 1、`TShowRoomDeckSerializer.Categories` 1、本类 2；`TDeckConstraints` **0**。
  - `1980 and less` (62505953911361) → `TTypeUnitModuleDescriptor.Filters` 1,298、`TDeckAttributes.UnitCategoryList` 1 / `MapUnitCategoryToDate` 1、`TShowRoomDeckRuleManager.ModifiersForUnitCategory` 1、`TDeckConstraints.Category` 211、`TShowRoomDeckSerializer.Categories` 1、本类 2。
  - `US` / `URSS` → `TShowRoomDeckSerializer` 的 CountriesNATO/PACT；TDeckConstraints.Country；单位 `MotherCountry` 等。
- **成员池（旁证）**：160 个主单位全在 `TShowRoomDeckSerializer.OtanUnitIds`(1,499) 或 `PactUnitIds`(982) 中（见 TShowRoomNdfDeckPack 深档）；本类自身不引用该 serializer。

## 3. 六个声明属性逐一

> 机器可读详注见 JSON `key_fields`。这里给压缩版。

### 3.1 `NameToken` — LocalisationHash · 1956 · 6/6

- 显示名 token（u64），用 us .dic（325 文件 / 11,992 键）解码：`BLUFOR Starter Deck`、`BLUFOR Naval Deck`、`REDFOR Starter Deck`、`REDFOR Naval Deck`、`US Battlegroup`、`Soviet Battlegroup`。6 个 hash 全库唯一且只用于本类。
- 6 个 deck 没有其它名字字段（无 ClassNameForDebug/_ShortDatabaseName/DescriptorId）。改显示名必须换成已有或新增的 .dic token；写成不存在 hash 可能显示缺失（未测）。不要写成 TableString。

### 3.2 `ConstraintUnitType` — LocalisationHash · 1957 · 6/6

- 牌组特化/类型标签：`None` 976658470415（无特化哨兵）×2、`Naval` 62506243794138 ×2、`Armored` 4000399303472732 ×2。
- 后两者是 `TShowRoomDeckSerializer.UnitTypes` 的 7 个真特化之一（Motorized 976660035166、Armored 4000399303472732、Support 976660060122、Marine 62506242455587、Mechanized 4000399501350027、Airborne 62506242979595、Naval 62506243794138）。`None` 不在 7 个真特化里，也不在 TDeckConstraints 里，只在本类出现 2 次。
- **不是单位 `UnitTypeTokens`**：全库没有单位在 UnitTypeTokens 里用 Naval；Naval 只是牌组类型/IsNavalDeck 规则层的 token。Armored 与内容相符（43/43、38/38）。
- 改法：写 serializer.UnitTypes 的 7 个 hash 之一或无特化写 None；不要写 `All (no bonus)` 4000379085411852。改值的真实效果未测（SND-03）。

### 3.3 `ConstraintCategory` — LocalisationHash · 1958 · 4/6

- 年代标签：`1986 and later` 62505953911425 ×2（两副 Starter）、`1980 and less` 62505953911361 ×2（两副 Battlegroup）；两副 Naval **缺**（推测=不限定年代）。serializer.Categories 的第三值 `1981 to 1985` 62505953911366 没被任何 deck 用。
- 与 `TDeckAttributes.MapUnitCategoryToDate` 对应：1980−→1980、1981–85→1985、1986+→1990。
- 不筛内容（§2.3）；TDeckConstraints 里 1986+ 0 行。改法：用 serializer.Categories 的 3 个 hash 或省略；别为了匹配去删卡。真实性未测（SND-02）。

### 3.4 `UnitPacks` — List（ObjectReference → TShowRoomNdfDeckPack）· 1959 · 6/6

- 牌组的**有序卡牌列表**，也是本类唯一出边属性：30/9/31/9/43/38 = 160 条 → 160 个不同 pack（每包入度 1）。
- 各 deck 的 pack id 是连续区间：122192–122221 / 122223–122231 / 122233–122263 / 122265–122273 / 122275–122317 / 122319–122356。
- **T-34 卡**：`#122232.UnitPacks[17]` → `#122250` → `MainUnit #19915 Unit_T34_85M1`，`ExperienceLevel=1`（无运输）。苏军 `Unit_T34_85M #19914` 不在任何预置包中。
- 改法：改列表（加/删/重排引用）；加卡 = clone 一个 pack 改字段再 append；不要两副 deck 共享同一 pack。单张卡的 4 个字段/运输白名单见 TShowRoomNdfDeckPack 深档。

### 3.5 `Nationality` — Int32（TWargameNationalite）· 1964 · 3/6

- **阵营/side**：0=BLUFOR（NATO/OTAN）、1=REDFOR（PACT）。原版只有 REDFOR 3 副（122232、122264、122318）显式写 `1`；BLUFOR 3 副（含 US Battlegroup）省略 → 按原版惯例缺省 0。无 0 值、无其它值。
- 证据：manager.DecksByNation 的 key 在 RTTI 是 `TWargameNationalite`；serializer.Nationalities = [0,1]；`TShowRoomDeckRuleManager.ModifiersForAlliance` 的 key 0/1（同枚举）；单位 `Nationalite` 同一 0 蓝/1 红口径。
- **不是国家**。国家是 `ConstraintCountry`；别写国家字符串到 Nationality。移动 deck 到另一阵营要同时改 manager 的 key 和本字段（原版 6/6 一致；冲突后果未测，SND-04）。

### 3.6 `ConstraintCountry` — TableString · 1965 · 2/6

- 仅两副 Battlegroup：`US`（`n.strings[343]`；#122274）、`URSS`（`n.strings[347]`；#122318）。Starter/Naval 缺。
- **schema_reference 的 samples 是 343/347 字符串池索引**；真正值是 `US`/`URSS`。词汇与 `TShowRoomDeckSerializer.CountriesNATO/CountriesPACT`、`TDeckConstraints.Country` 相同。
- 与 TDeckConstraints 的匹配：#121555（US×Armored×1980−）、#121863（URSS×Armored×1980−）各 1 行。
- 内容不排他：US Battlegroup 有 ROK1/FR1/ANZ1（US40）；Soviet 全 URSS。更像“所属/展示国家”标签，不是硬白名单。
- 改法：写 serializer 国家码字符串（US、URSS、UK…）或省略；DB 没有 `ConstraintCoalition` 字段（虽然 EXE 名块有这个字符串）。改值效果未测（SND-04）。

## 4. 典型样本：T-34 所在的 REDFOR Starter Deck（#122232）

```text
TShowRoomNdfDeckManager #122357.DecksByNation[1][2]  →  TShowRoomNdfDeck #122232 "REDFOR Starter Deck"
  NameToken           = 221122185968075726   ("REDFOR Starter Deck")
  Nationality         = 1
  ConstraintUnitType  = 976658470415         ("None")
  ConstraintCategory  = 62505953911425       ("1986 and later")
  ConstraintCountry   = 缺省
  UnitPacks           = List[31]（122233–122263，连续）
    [17] → TShowRoomNdfDeckPack #122250
             ├─ MainUnit        → #19915 Unit_T34_85M1  (TUniteAuSolDescriptor；POL；1969)
             ├─ ExperienceLevel = 1
             └─ OptionalTransport / OptionalSuperTransport 缺省
```

- 「T-34 牌组」= 唯一含 T-34 家族的预置牌组；它选的是波兰 `Unit_T34_85M1 #19915`，不是 `Unit_T34_85M #19914`。160 个包里只有这 1 个 T-34 包。
- 想改这张卡的等级/运输：改 `#122250`（pack），不是 deck 头；想改 T-34 的单位数值：改 `#19915` 本体（共享单位）。详见 [TShowRoomNdfDeckPack.md](TShowRoomNdfDeckPack.md) §5–§6。
- 这正说明约束字段不是硬筛：deck 标 `1986 and later`，但 T-34/85M1 是 1969 年（该 deck 30 个有年份单位中 21 个早于 1986）。不要为了“年份一致”删掉 T-34 卡。

## 5. 怎么用 / 怎么改

1. **定位**：`TShowRoomNdfDeckManager #122357.DecksByNation` → key 0/1 各 3 副 → 6 个 deck id（§2.1）。六副都是 top-level，但没有 debug 名；用 id 或 `NameToken`。也可以在 0x15bb348 的 EXE 名串/`TShowRoomNdfDeck` 类筛选里认出。
2. **读牌组头**：`NameToken`（us .dic 解码）、`Nationality`、`ConstraintCountry`、`ConstraintUnitType`、`ConstraintCategory`；`UnitPacks` 长度就是卡数。
3. **改已有牌组属性**：直接改该 deck 的 6 个字段之一。阵营（Nationality）和 manager key 同改；Constraint 值按 §3 的 token/字符串写。
4. **改卡序/卡数**：直接改 `UnitPacks` 的顺序/增删引用。没共享：6 个 deck 的列表互不重叠。删引用会留下 orphan pack。
5. **加一张卡**：clone 一个 `TShowRoomNdfDeckPack`（新 id，改 `MainUnit` / `ExperienceLevel` / `OptionalTransport` / `OptionalSuperTransport`，先查主单位运输白名单），把新 id append 到目标 `UnitPacks`；不要跨 deck 共用 pack。
6. **加一副新牌组**：clone 一个 deck 与它的 n 个 pack（新 id），改 `NameToken` / 标签 / `Nationality`；把新 deck id append 到 manager 对应的 `DecksByNation` 列表；保持新 deck 是 top-level。若只克隆 deck 而保留原 pack 引用，会破坏原版「每包入度 1」的不变量（是否可运行未测）。
7. **删一副牌组**：从 manager 对应列表移除 deck 引用（其 pack 也是孤儿，如不再用可删；删前核对没有其它入边）。不要只删 manager 列表而保留期待它仍被索引的 UI。
8. **验证**：全库引用扫描确认（manager 6 条、160 packs、每包入度 1、无悬空）；修改后用 §8 的 SND 测试做 A/B。不要用 TDeckConstraints / TDeckRulesModifier 去“修”预置牌组。
9. **不要改的地方**：`TDeckConstraints`（玩家牌组合法性矩阵）、`TShowRoomDeckRuleManager`/`TDeckRulesModifier`（激活点/卡位/经验）、`TWargameNationDeck`/`TLimitationPerUnit`（战役战斗群）、`TShowRoomDeckSerializer`（成员池/牌组码上限）都不与本类有对象边，只共享 token。预置牌组内容不遵守约束标签，别为了“一致”删卡。

## 6. 坑（按危险度）

1. **别把本类当战役战斗群。** `TWargameNationDeck` 936 个（`UnitLimitations`→`TLimitationPerUnit`），名称里也常带 Battlegroup；本类只有 6 个展示厅预置牌组。两者 0 对象边、0 token 共享。
2. **`Constraint*` 不是硬筛/合法性校验。** 1986+ 的 Starter 分别有 22/30、21/30 有年份单位早于 1986（最早 1955/1960）；US Battlegroup 在 1980− 下含 1992 年的 Unit_Lafayette #20271，且有 ROK/FR/ANZ 单位（ConstraintCountry=US）；两副 Naval 没写 Category。不要删卡“修一致”，也不要用 672 行 TDeckConstraints 校验预置牌组。
3. **`Nationality` 是阵营枚举 0/1，不是国家。** 原版只给 REDFOR 3 副写 1；BLUFOR 3 副省略（推断 0）。国家是 `ConstraintCountry` 的字符串 US / URSS。
4. **`ConstraintCountry` 的 343/347 是字符串池索引。** schema_reference 的 samples 显示的是索引；真正值是 `US`/`URSS`。别写整数 343。
5. **`ConstraintUnitType` 的 Naval 不是单位 token。** 全库 0 个单位 `UnitTypeTokens` 含 Naval；两副 Naval 的 9+9 主单位也没带 Naval。`None`(976658470415) 是“无特化”哨兵，不是 TDeckConstraints 的 `All (no bonus)`(4000379085411852)。不能拿单位 token 判断约束。
6. **`ConstraintCategory` 缺失 ≠ 1981 to 1985。** 1986+ 在 TDeckConstraints 0 行；原版不用 1981–1985；缺失更像“不限定年代”。
7. **顺序 ≠ id 序。** id 升序是 BLUFOR Starter→BLUFOR Naval→REDFOR Starter→REDFOR Naval→US Battlegroup→Soviet Battlegroup；manager key 0 是 [US Battlegroup, BLUFOR Naval, BLUFOR Starter]，key 1 是 [Soviet Battlegroup, REDFOR Naval, REDFOR Starter]。把 id 顺序当显示顺序会错；UnitPacks 顺序是否显示序未测（SND-05）。
8. **无对象共享 ≠ 可随便共享 pack。** 原版 160 个包各只被 1 副 deck 引用 1 次、6 个列表互不重叠；克隆 deck 要深克隆其包，否则跨 deck 共享并互相影响（是否允许未测）。删引用会造 orphan pack。
9. **6 个 deck 是 top-level，但没有名字可搜。** 无 ClassNameForDebug/_ShortDatabaseName/DescriptorId；`NameToken` 是 LocalisationHash，不是普通字符串。换未注册 hash 可能显示缺失（未测），新名字要 .dic 词条。
10. **本类只连 TShowRoomNdfDeckPack。** 没有 Modules/子描述符，也不直接引用单位。改 T-34 数值去改 `#19915`；改它在牌组中的等级/运输去改 `#122250`。
11. **别改错层：** `TShowRoomDeckRuleManager`、`TDeckConstraints`、`TDeckRulesModifier`、`TShowRoomDeckSerializer` 与本类 0 对象边、只共享 token；`TUIWargameDeckConstraintManager` 只有 4 个图标；`MaxNbTransports=32` / `MaxNbSuperTransports=16` 是牌组码解码上限，不是这里。
12. **EXE/DB schema 漂移：** EXE 的 TShowRoomNdfDeck 名块含 `ConstraintCoalition` 但没有 `NameToken`；DB 声明 `NameToken`（6/6 使用）且 1,996 个属性里完全没有 `ConstraintCoalition`。不要凭 EXE 往 NDF 加未声明字段。
13. **历史实验：** 2026-11-27 把 `TShowRoomNdfDeckPack.MainUnit`（M35→clone）替换后，战斗界面卡组栏没有正常展开（只剩 MISIAI CP 一张）；当时判断可能是改到 showroom deck 而非战斗默认卡组，未复现。别把 6 副预置牌组当战斗默认牌组来源。
14. **玩家自定义牌组可能不在这个 NDF 表里：** 历史记录称 `PROFILE.wargameprofile` 含 `TWargamePlayerShowRoomDecks/TShowRoomNdfDeck/TShowRoomNdfDeckPack`；RTTI 也有 `TFastHashMap<unsigned, refptr<TShowRoomNdfDeck>>`。改 everything.ndfbin 只改 6 副预置。

## 7. 证据（数字怎么来的）

- **数据库**：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6b829a65…9dc2c8`；`core/ndf.py` 只读：375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 30,258 top-level；全库递归扫描 **385,812** 条 ObjectReference 边。
- **类/属性**：`TShowRoomNdfDeck` class id=359；6 个实例 #122191、#122222、#122232、#122264、#122274、#122318；全部 top-level=True；声明属性恰 6 个（PROP 1956–1959、1964–1965）；无 debug/short/DescriptorId。属性集：3 字段 1 / 4 字段 2 / 5 字段 2 / 6 字段 1。
- **填充/取值**：NameToken 6/6（6 个唯一，全库各 1 次且只在本类）；ConstraintUnitType None×2 / Naval×2 / Armored×2；ConstraintCategory 1986+×2 / 1980−×2 / 缺×2；Nationality 1×3（= manager key 1 的 deck）/ 缺×3（=key 0）；ConstraintCountry US（索引 343）×1 / URSS（347）×1。
- **词典**：us .dic 325 文件 / 11,992 键解出：`221122185968010655`=BLUFOR Starter Deck、`221122246063998367`=BLUFOR Naval Deck、`221122185968075726`=REDFOR Starter Deck、`221122246064063438`=REDFOR Naval Deck、`53985045533443`=US Battlegroup、`221122745301619459`=Soviet Battlegroup。
- **入边**：全库扫描仅 6 条 → `TShowRoomNdfDeckManager #122357.DecksByNation` 的 6 个列表元素：key 0 [122274@0, 122222@1, 122191@2]；key 1 [122318@0, 122264@1, 122232@2]。每个 deck 入度 1。
- **出边**：6 个 UnitPacks 共 160 条 → 160 个不同 `TShowRoomNdfDeckPack`；各段 id 连续且互不重叠：122192–122221 / 122223–122231 / 122233–122263 / 122265–122273 / 122275–122317 / 122319–122356；每包入度 1；本类没有别种 ObjectReference 出边。
- **词表共享**：serializer #122358：UnitTypes 7、Categories 3、Nationalities [0,1]、CountriesNATO 17、CountriesPACT 9；TDeckAttributes.MapUnitCategoryToDate 1980−→1980 / 1981–85→1985 / 1986+→1990。完整 cross-use 计数见 JSON `distribution[].values[].cross_use`。
- **约束-内容**：BLUFOR Starter 30 个（8 国，1955–1991，22/30<1986，14/30>1980）；REDFOR Starter 31 个（5 国，1960–1994，21/30<1986）；US Battlegroup 43 个（US40/ROK1/FR1/ANZ1，1 个 >1980：Unit_Lafayette #20271，1992）；Soviet Battlegroup 38 个全 URSS（37 有年 1960–1980）；Armored token 43/43、38/38；Naval token 0/9、0/9。
- **TDeckConstraints**：672 行；None 与 1986+ 都 0 行；Naval 仅 #121539（DC_ALL_NB×Naval×All (no bonus)）；US×Armored×1980−=#121555；URSS×Armored×1980−=#121863；同 UT×Cat 任意 owner 31 行。0 对象边连到本类。
- **EXE/RTTI**：`data/orig/WarGame3.exe.orig`（30,103,040 B）0x15bb348 起 TShowRoomNdfDeck 名块：Nationality(0x15bb35c)、ConstraintCountry(0x15bb368)、ConstraintCoalition(0x15bb37c)、ConstraintUnitType(0x15bb390)、ConstraintCategory(0x15bb3a4)、UnitPacks(0x15bb3b8)；随后 0x15bb3c4 Manager、0x15bb3dc DecksByNation。RTTI L8127–8140 / 8171–8174 / 8189–8190 / 11031–11058 / 12085；证原生消费，未反编译。
- **历史/社区**：rd_mod WSD `XJU9_FPV_Visual_CHI.unit.wsd` L14 把新单位按 `TShowRoomNdfDeck.UnitPacks[0]` @membership（Durable `showroom-deck:03119574e294c59f`）；`BIGMEK_PLAN_rounds1-24.md` §24.2 L865–875 的 PROFILE 与 MainUnit 替换记录；us .dic 有候选 UI 串 Starter Decks / Random PreMade Deck / Random Custom Deck / BLUFOR Decks / REDFOR Decks（无对象边，仅线索）。

## 8. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 验证什么（提要） | 结果 |
|---|---|---|
| **SND-01-deck-identity-consumer** | 6 副牌在哪出现/谁消费 DecksByNation；改 NameToken 看名称是否跟随；从 manager 删 122232 看是否消失。 | not_run |
| **SND-02-era-constraint-effect** | #122232 的 ConstraintCategory 1986+→1980− / 改 1981–85 / 删除；看显示、筛选、规则加成、内容是否变。 | not_run |
| **SND-03-unittype-constraint-effect** | #122232 的 None→Armored / Naval；#122274 Armored→None；看是否套用特化修正/过滤（Naval 无任何单位 token）。 | not_run |
| **SND-04-nationality-and-country-effect** | 改 Nationality 0/1、删除；改 ConstraintCountry US→URSS/UK；manager key 与字段冲突时谁优先。 | not_run |
| **SND-05-ordering** | 翻转 manager key0 的 3 副顺序；交换 #122191.UnitPacks[0]/[1]；append 新卡到末尾；看 UI 顺序。 | not_run |
| **SND-06-clone-new-deck** | clone #122232 + 深克隆 31 个 pack + 新 NameToken + manager append；对照只 clone deck 共享 pack。 | not_run |

完整 what（A/B/C/D 臂与判据）在 JSON `tests`。

## 9. 未解问题

1. **谁在哪个界面消费这 6 副牌**（Starter Decks？Random PreMade Deck？Showroom？遭遇战？）以及 `DecksByNation` 的调用点——RTTI/EXE 只证原生字段，未反编译。→ SND-01。
2. **ConstraintUnitType / ConstraintCategory / ConstraintCountry 的真实作用**：显示标签、加载成牌组的初始设置、套用规则加成/限制，还是硬校验？→ SND-02/03/04。
3. 缺省语义：Nationality 缺省是否严格=0（BLUFOR）；ConstraintCategory 缺省是否=不限定年代；ConstraintCountry 缺省是否=无国家；显式写 0/空 是否等价。
4. Nationality 与 manager.DecksByNation key 冲突时谁权威？为何两处都存阵营？
5. `None`(976658470415) 特化的准确含义（无特化/通用/无加成？）为何不用 `All (no bonus)`？玩家组牌界面有 None 选项吗？
6. 为何预置数据不遵守约束标签：1986+ 的 Starter 含 1955/1960 起单位；US Battlegroup 在 1980− 下含 1992 的 Lafayette 与 ROK/FR/ANZ；两副 Naval 不写 Category？是“展示用示例”、旧数据，还是字段已废弃？
7. 列表顺序的含义：manager 每 key 内 Battlegroup→Naval→Starter 不是 id/字母序；UnitPacks 卡序是否=显示序？→ SND-05。
8. 历史记录称 PROFILE.wargameprofile 里也有 `TShowRoomNdfDeck`/`TShowRoomNdfDeckPack`，RTTI 有 `TFastHashMap<unsigned, refptr<TShowRoomNdfDeck>>`：玩家自定义卡组是否用本类作 schema？与 6 个 NDF 预置对象是什么关系？
9. 为什么恰好 6 副（两阵营各 Starter/Naval/Battlegroup，Battlegroup 只给 US/USSR）？人工配置还是构建流程生成？更新会覆盖吗？
10. EXE 类名块有 `ConstraintCoalition` 但无 `NameToken`，DB 反之且无任何 `ConstraintCoalition` 属性：是引擎保留的废弃字段 / 别处注册 NameToken，还是 schema 漂移？做联盟约束应改哪？
11. TDeckConstraints 无 1986+ 行、无 None 特化：两副 Starter 能否作为普通牌组被选择/编辑？若能，规则层如何对待（不加成/不校验）？
12. 本轮只扫 `everything.ndfbin` 全库与 EXE 字符串/RTTI；其它 NDF 层、PROFILE/存档、脚本是否还有同类对象、别名或按名引用，未验证。
13. 修改预置牌组是否影响复制出的玩家牌组、导出卡组码、默认牌组表或教程/成就的引用（是否还有隐藏的按 token/序号绑定）？

## 10. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）。
- `data/reports/schema_reference.json` → `TShowRoomNdfDeck`（objects=6；6 props）及邻表 `TShowRoomNdfDeckPack` / `TShowRoomNdfDeckManager` / `TShowRoomDeckSerializer`。
- `data/ndf/everything.ndfbin`（全部数字只读复算）；`data/reports/schema_classes.json` L292。
- `docs/UNIT_SCHEMA.md` L424（本类 6 对象/6 属性）、L618–619（Manager / Serializer）。
- `docs/NDF_DATA_GRAMMAR.md` §2.1（L92–102，国家/联盟/阵营/特化/年代词表）、§2.3（Nationalite vs MotherCountry）、§4.6（L372–413，UnitTypeTokens=特化 token，Naval 0 单位）。
- `docs/modules/deep/TShowRoomNdfDeckPack.md` §2.1 / §3 / §5；`data/modules/deep/TShowRoomNdfDeckPack.json`。
- `docs/modules/deep/TDeckConstraints.md` L262–264、L314、L330；`data/modules/deep/TDeckConstraints.json`。
- `docs/modules/deep/TWargameNationDeck.md` L21、L251；`docs/modules/deep/TDeckRulesModifier.md` L119；`docs/modules/deep/TUniteAuSolDescriptor.md` L329。
- `docs/modules/00-overview.md`、`05-identity-logic.md`、`06-misc.md`（grep `ShowRoomNdfDeck` / `ShowRoomDeck` / `DecksByNation` = 0 命中；只有单位侧的牌组特化/年代词表）。
- `data/orig/WarGame3.exe.orig`（只读 ASCII 0x15bb348–0x15bb3c4）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L8127–8140、L8171–8174、L8189–8190、L11031–11058、L12085。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md` L14–53、`guides/decks.md`、`guides/showroom.md`（查过；无 TShowRoomNdfDeck 专页）。
- `archive/research/rd_mod-src/development/docs/DECK_AND_FACTIONS.md` L91、L38–51。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_FPV_Visual_CHI.unit.wsd` L14。
- `archive/shelved/docs/archive/BIGMEK_PLAN_rounds1-24.md` §24.2 L865–875。
- `data/reports/ndf_dictionary.json` → `TShowRoomNdfDeck`（只有自动空释；本档重算）。
- 检索过而**没有本类专页**的关键词：`TShowRoomNdfDeck` / `ShowRoomNdfDeck` / `ShowRoomDeck` / `UnitPacks` / `DecksByNation` / `ConstraintCoalition`（Toolkit md、rd_mod 文档/源码、旧浅档 00/05/06）。
