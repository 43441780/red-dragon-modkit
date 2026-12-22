# TShowRoomNdfDeckPack · 展示厅 NDF 牌组包（预置牌组卡项）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-showroomdeckpack` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用 / 全部取值 = 全量只读复算；运行语义未实机）
>
> 机器可读版：[data/modules/deep/TShowRoomNdfDeckPack.json](../../../data/modules/deep/TShowRoomNdfDeckPack.json)。数据源：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象）。只读分析：未启动游戏、未改 NDF、未改其它文件。

## 0. 一句话

**预置 NDF 牌组（`TShowRoomNdfDeck`）的一张卡：`MainUnit` 主单位 + 可选 `ExperienceLevel`（1–4） + 可选第一层运输 `OptionalTransport` + 可选第二层（运输的运输）`OptionalSuperTransport`。** 160 个包 = 6 副预置牌组（BLUFOR/REDFOR Starter、BLUFOR/REDFOR Naval、US/Soviet Battlegroup）的 30/9/31/9/43/38 张卡，每个包只被所属牌组的 `UnitPacks` 引用一次，**无对象共享**。

## 1. 在对象图里的位置

```text
TShowRoomNdfDeckManager #122357               (top-level 单例)
  DecksByNation MapList[2]                    (TWargameNationalite → 3 副 deck)
   ├─ 0 → [ #122274 US Battlegroup, #122222 BLUFOR Naval Deck, #122191 BLUFOR Starter Deck ]
   └─ 1 → [ #122318 Soviet Battlegroup, #122264 REDFOR Naval Deck, #122232 REDFOR Starter Deck ]

TShowRoomNdfDeck #122232 "REDFOR Starter Deck"  (top-level)
  NameToken → 221122185968075726 ("REDFOR Starter Deck")
  ConstraintUnitType "None" / ConstraintCategory "1986 and later" / Nationality 1
  UnitPacks List[31]
    [17] ── ObjectReference ─▶ TShowRoomNdfDeckPack #122250      ← 本类
                                 ├─ MainUnit           → #19915 Unit_T34_85M1   (TUniteAuSolDescriptor)
                                 ├─ ExperienceLevel     = 1
                                 └─ (OptionalTransport / OptionalSuperTransport 缺省)
```

- 本类是**叶子数据**：没有 `Modules`、没有子描述符、**不引用任何模块/选择器**；只引用单位定义对象。
- 160 个包全部 **top-level=False**，无 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId`，所以**不能按名字查**；只能按 id（122192–122356，与 6 个 deck 的 id 交替）或从 `UnitPacks` 反查。
- 父级：`TShowRoomNdfDeck` 6 个（#122191、122222、122232、122264、122274、122318）→ `UnitPacks`；兄弟级：无。`TShowRoomDeckRuleManager #121517` / `TShowRoomDeckSerializer #122358` 是玩家牌组规则/序列化层，与本类**无对象边**，只共享 hash/成员池。

## 2. 全量账目

| 项目 | 数值 | 说明 |
|---|---:|---|
| 实例数 | **160** | class id=360；`schema_reference.json` objects=160 |
| 对象 id | 122192–122356 | 与 6 个 deck id 交替；非连续（见 §2.1） |
| 声明属性 | **4** | prop id 1960–1963：`MainUnit`、`ExperienceLevel`、`OptionalTransport`、`OptionalSuperTransport`；实际出现也只有这 4 个 |
| 属性个数分布 | 1 字段 29 / 2 字段 103 / 3 字段 26 / 4 字段 2 | 最小必有 `MainUnit` |
| 入边 | **160** | 全部来自 `TShowRoomNdfDeck.UnitPacks`；160 个包入度均为 1 |
| 出边 | **190** ObjectReference → **162** 个不同目标 | MainUnit 160（139 distinct）+ OT 28（21 distinct）+ OST 2（2 distinct）；三类目标无交集 |
| top-level | 0 / 160 | 匿名子对象 |
| 字段填充 | MainUnit 160/160；ExperienceLevel 131/160；OptionalTransport 28/160；OptionalSuperTransport 2/160 | fill 1.000 / 0.819 / 0.175 / 0.013 |
| 主单位 distinct | 139 | 17 个被多行复用 |
| 内容签名 distinct | 141 | 17 组重复、36 行、19 行多余（§2.4） |
| 主单位在 serializer 池 | 160 / 160 | 全在 `OtanUnitIds`(1499) 或 `PactUnitIds`(982) |

### 2.1 六副预置牌组

`us` 词典（325 个 `.dic` / 11,992 键）解出的 `NameToken`。**index 按 deck id 升序**（与 `UnitPacks` 顺序相同）。

| idx | deck id | 名字 | ConstraintCountry / UnitType / Category | Nat | UnitPacks | 包 id 范围 | exp 1/2/3/4/– | OT | OST | mgr 顺序 |
|---:|---:|---|---|---:|---:|---|---|---:|---:|---:|
| 0 | 122191 | BLUFOR Starter Deck | — / None / 1986 and later | — | 30 | 122192–122221 | 20/3/3/1/3 | 9 | 1 | 2 |
| 1 | 122222 | BLUFOR Naval Deck | — / Naval / — | — | 9 | 122223–122231 | 2/1/0/0/6 | 0 | 0 | 1 |
| 2 | 122232 | REDFOR Starter Deck | — / None / 1986 and later | 1 | 31 | 122233–122263 | 21/4/3/0/3 | 7 | 1 | 2 |
| 3 | 122264 | REDFOR Naval Deck | — / Naval / — | 1 | 9 | 122265–122273 | 2/1/0/0/6 | 0 | 0 | 1 |
| 4 | 122274 | US Battlegroup | US / Armored / 1980 and less | — | 43 | 122275–122317 | 19/9/5/4/6 | 6 | 0 | 0 |
| 5 | 122318 | Soviet Battlegroup | URSS / Armored / 1980 and less | 1 | 38 | 122319–122356 | 21/3/3/6/5 | 6 | 0 | 0 |

- 合计 30+9+31+9+43+38 = **160**；`mgr 顺序` 是该 deck 在其 manager 列表中的下标（每个键的列表顺序都是 **Battlegroup → Naval → Starter**，不是 id/字母序）。
- `Nat` 只有 REDFOR 三副写 `Nationality=1`；BLUFOR 三副不写（隐含 0）。`ConstraintCountry` 只有两副 Battlegroup 写（US / URSS）。
- 6 个 deck 都是 top-level；`TShowRoomNdfDeck.NameToken` 是 `LocalisationHash`（不是字符串）。
- **本类字段与这些 Constraint 无关**：预置牌组的 (UnitType,Category) 只有 2 副 Battlegroup 的 `(Armored, 1980 and less)` 在 672 行 `TDeckConstraints` 里（各 31 行）；Starter 的 `(None, 1986 and later)` 0 行；Naval 只有 `DC_ALL_NB×Naval×All` 一行而两副 Naval deck 根本没写 Category。构图也不遵守这些轴：BLUFOR Starter（1986 and later）里 1955–1991 年都有，US Battlegroup 里有 FR/ANZ/ROK 单位。别用 `TDeckConstraints` 校验它们（见 §7）。

### 2.2 字段取值分布

**MainUnit 目标类**：`TUniteAuSolDescriptor` 157 / `TUniteDescriptor` 3。
3 个 FOB：`Building_FOB_NK #20846`（REDFOR Starter，slot 5）、`Building_FOB_OTAN #20848`（US Battlegroup，slot 12）、`Building_FOB_Varsovie #20856`（Soviet Battlegroup，slot 2）。

**MainUnit 的 Factory**（9 个兵种页签，`NDF_DATA_GRAMMAR §4.7`）：

| Factory | 3 后勤 | 6 步兵 | 7 空军 | 8 车辆 | 9 坦克 | 10 侦察 | 11 直升机 | 12 海军 | 13 支援 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 行数 | 17 | 22 | 15 | 9 | 25 | 15 | 8 | 31 | 18 |

**ExperienceLevel**：`1` 85、`2` 21、`3` 14、`4` 11、**缺省 29**（合计 131 个有值）。
缺省 29 = 3 个 `TUniteDescriptor` FOB + 21 个 `Factory=12` 海军 + 5 个 `Factory=7` 固定翼（`Unit_F15_Eagle`、`Unit_Mig21SM_Fishbed`、`Unit_Mig23M_Flogger`、`Unit_Mig27`、`Unit_Su24_Fencer`）。完整名单见 JSON `distribution.missing_experience.by_factory`。
注意**不是**“海军/空军都没有经验”：仍有 10 行 `Factory=12` 和 10 行 `Factory=7` 写了 1–4（例：Kongo=2、Udaloy II=2、Su27K=3、Muna=1、LCU1610=1；Tornado IDS=1、A10=1、Su27=2）。所有 28 个带 OptionalTransport 的包都有 ExperienceLevel。

**OptionalTransport**：28/160，21 个不同目标。分布：BLUFOR Starter 9、REDFOR Starter 7、US Battlegroup 6、Soviet Battlegroup 6；两副 Naval 都为 0。
主单位 Factory：6 步兵 22 行、10 侦察 5 行、3 后勤 1 行。运输目标：Factory 8 地面（20 次使用 / 13 个不同目标）、Factory 11 运输直升机（8 次 / 8 个不同）。最常用 `Unit_M113A2`（5 行）、`Unit_MTLB`（3）、`Unit_BMP1`（2），其余 18 个各 1 次。详见 §4。

**OptionalSuperTransport**：2/160。`Unit_LCM_8 #20269` 与 `Unit_Type_068_Yuqing #20290`（各 1 行）；详见 §4.2。

### 2.3 六副牌的构成特征

- 两副 **Naval Deck**：9 张全部 `Factory=12`，每张主单位都带 `UnitTypeTokens`；BLUFOR Naval 国别 `US3/FR2/JAP1/RFA1/ROK1/ANZ1`；REDFOR Naval `URSS5/CHI3/NK1`；exp 均 2/1/0/0/6。
- 两副 **Starter Deck**：混合国别（BLUFOR：US11/RFA6/FR5/ANZ3/UK2/JAP1/ROK1/SWE1；REDFOR：URSS20/CHI3/NK3/RDA3/POL2），年份跨度 1955–1991 / 1960–1994，多专精混合；每副 30/31 张。
- **US Battlegroup**：43 张，US 40 + ROK 1（Unit_Chamsuri）+ FR 1（Unit_Lafayette）+ ANZ 1（Unit_F111G_ANZ），Factory 9 有 9 张；43 个主单位都带 `Armored` token（FOB 的 6 个 token 全有）。**Soviet Battlegroup**：38 张全部 URSS，Factory 9 有 9 张；全部带 `Armored`（含 FOB）。
- 只有 2 副 Battlegroup 的 `1980 and less` 约束基本成立：US 的 42 个有年份 AuSol 中 41 个 ≤1980，唯一例外 `Unit_Lafayette`（1992），另有 1 个无年份 FOB；Soviet 的 37 个有年份 AuSol 全部 ≤1980，另有 1 个无年份 FOB。两副 Starter 的年份/国别与 Constraint 明显不符（1986+ 却含 1955 年单位）；两副 Naval 只有 `Naval` 而未写 Category，不受年代轴约束。**数据说话：约束更像标签，不是硬筛。**

### 2.4 共享 / 重复

- **对象共享：无。** 160 条入边 → 160 个不同包，每包恰好 1 个 `TShowRoomNdfDeck.UnitPacks[i]` 位置；没有 `TModuleSelector` 复用、没有跨 deck 共享同一个 pack。
- **内容重复：有，且不是共享。** (MainUnit, ExperienceLevel, OT, OST) 四元组：160 行 → **141 个唯一签名**；**17 组重复、36 行、19 行多余**；17 个主单位被多行使用。
  - 同副重复（有意多张）：`Unit_Riflemen` ×3（122290/122291/122292，exp2 + M113A2）、`Unit_M1_Abrams` ×2、`Unit_M551_A1` ×2、`Unit_LAAD_Redeye` ×2、`Unit_M901_TOW` ×2、`Unit_Motorstrelki` ×2（exp2+BMP1）、`Unit_T72` ×2。
  - 跨副重复：`Unit_LCU1610` ×3（两个 Starter + US Battlegroup）、`Unit_Fremantle` / `Unit_Pohang` / `Unit_Lafayette` / `Unit_Tarantul_III` / `Unit_Type_053HT_Jianghu_III` / `Unit_Muna` / `Unit_A7_Corsair_II` / `Unit_M1_Abrams_Tuto` / `Unit_9K35_Strela10` 各 2 行。
  - 这些是**各自独立的 pack 对象**（不是共享），改一行只影响一个 slot；要“全牌组同步改”必须遍历所有同签名行。**不要为了去重删除重复行**——重复就是“带 3 张 Riflemen 卡”。

## 3. 四个声明属性逐一

> `key_fields` 的机器可读详注在 JSON。这里给压缩版。

### 3.1 `MainUnit` — ObjectReference，160/160

- 这张卡的**主单位**，必填。157 条 → `TUniteAuSolDescriptor`；3 条 → `TUniteDescriptor`（FOB，见 §2.2）。
- 160 条 → **139 distinct**；17 个目标被多行复用。**160/160 都在 `TShowRoomDeckSerializer.OtanUnitIds`(1499) 或 `PactUnitIds`(982) 中**（`Unit_Combat_Boat #20262` 两边都有）。
- 改法：指向单位定义（不要改到模块/运输/其它类）。**改这里不改单位本体**；改单位本体影响所有引用者。
- **换 MainUnit 后必须复核运输字段**：新主单位的 `Transportable.TransportListAvailableForSpawn` 是否包含旧 `OptionalTransport`（否则成为 §4 的 7 条反例之一）；不行就把 OptionalTransport/OptionalSuperTransport 删掉或换成白名单内的单位。

### 3.2 `ExperienceLevel` — Int32，131/160（81.9%）

- **不是对象引用**（无指向 `TModernWarfareExperienceLevelDescriptor` 的边）；只是整数。观测值 **1–4**，从不 0 / 5。
- 语义（**推测**，未实机）：与经验等级表的 `Level` 口径一致——**1=Regular、2=Veteran、3=Crack、4=Elite**；未写疑为 **0=Bleu（Rookie）**。侧证：`TShowRoomDeckSerializer.MaxExperienceLevel=5`（0..4 共 5 档）；等级表 6 个对象中 `Bleu` 未写 `Level`、其余 1–4 有名（见 `TModernWarfareExperienceModuleDescriptor.md §5`）。
- 分布：1:85、2:21、3:14、4:11、缺省:29（= FOB 3 + Factory12 21 + Factory7 5，见 §2.2）。
- **它不是 `ShowInMenu` 的下标**：20 个包的主单位 `ShowInMenu=[True,False,False,False,False]`，其中 **11 个仍写 1–3 级**（9 个 1、1 个 2、1 个 3；都是固定翼）。说明预置牌组的老兵等级可以越过常规牌组开关。别拿 `ShowInMenu` 反推本字段。
- 不要与 `TDeckRulesModifier.ExperienceBonus`（6 个特化的初始经验加成，值 1/2）混；两者无对象边。
- 改法：写 1–4；要“Rookie/默认”就省略（推测 0，待 SPK-01）。不要写 5（`MaxExperienceLevel=5` 是“档数 0..4”，不是“最大可写 5”）。

### 3.3 `OptionalTransport` — ObjectReference，28/160（17.5%）

- 这张卡**选定的第一层运输单位**（单值；不是列表）。28/28 目标都是 `TUniteAuSolDescriptor`，**全部带 `Transporter` 模块**。
- **21/28 在对应主单位 `Modules['Transportable']` 描述符的 `TransportListAvailableForSpawn` 白名单内；7/28 不在**（§4.1）。21 个不同目标；最常用 M113A2×5、MTLB×3、BMP1×2。
- 分布：BLUFOR Starter 9、REDFOR Starter 7、US Battlegroup 6、Soviet Battlegroup 6；两副 Naval 均 0。主单位以步兵（22）、侦察（5）为主，另有后勤 1。
- **白名单不在本类**：在主单位 `Modules['Transportable']` 的 `TTransportableModuleDescriptor.TransportListAvailableForSpawn`（本版 290 个描述符里 281 个有；T-34 用的 #21209 没有）。
- 改法：先读主单位白名单，选一个**带 Transporter 模块**的单位填；无合适选项就整段省略（原版 132/160 没有）。**不要照抄那 7 条越白名单反例**。

### 3.4 `OptionalSuperTransport` — ObjectReference，2/160（1.25%）

- **第二层（嵌套）运输**：“运输的运输”。不是给主单位直接选的另一台运输，也不能脱离 `OptionalTransport` 单独存在。
- 两条（都同时有 OptionalTransport）：

| pack | 主单位 | OptionalTransport | OptionalSuperTransport | OT 的白名单 | 主单位白名单含 OT？ |
|---:|---|---|---|---|---|
| 122210 | Unit_FR_CdoMarine #18996 | Unit_VAB_T20_13 #20127 | Unit_LCM_8 #20269 | `[Unit_LCM_8]` ✅ | ❌（白名单 `VAB / SA_330H_Puma / SA_330H_Puma_Pirate / AS565_Panther_FR`） |
| 122237 | Unit_URSS_90_Morskaya #20100 | Unit_BTR80A_URSS #18812 | Unit_Type_068_Yuqing #20290 | `[Unit_Type_068_Yuqing]` ✅ | ❌（白名单 `MTLB / BTR80 / Ka_29TB`） |

- **结构性证据**：两个 OptionalTransport 目标自己的 `TransportListAvailableForSpawn` **恰好分别只有** LCM_8 / Yuqing，并且包含对应的 OptionalSuperTransport。两个 Super 目标都是 `Factory=12`、带 `Transporter`、`Transporter.Categories=['barge']`。
- 相关但不是同一机制：`TShowRoomDeckSerializer.MaxNbSuperTransports=16`、`MaxNbTransports=32`（牌组码解码上限；Toolkit：decoded transported/nested-transport cards）；`TLimitationPerUnit.SuperTransporter`（2 条，都 → Yuqing，是战役战斗群层）。
- 改法：一般留空。要写：先设置 OptionalTransport，然后查该运输单位自己的白名单（不是主单位的），填里面的艇。

## 4. 运输关系深挖

### 4.1 28 条 OptionalTransport：21 条合白名单，7 条不合

白名单口径：`MainUnit.Modules['Transportable']` → （若有 `TModuleSelector` 则跟 `Default`）→ `TTransportableModuleDescriptor.TransportListAvailableForSpawn` 的 ObjectReference 集合。复算 21/28 在名单内、7/28 不在（与 `TTransportableModuleDescriptor.md L345` 的 21/7 一致）。

| pack | deck | 主单位 | 选的 OptionalTransport | 主单位白名单（→ 反例） |
|---:|---|---|---|---|
| 122203 | BLUFOR Starter | Unit_US_SMAW | **Unit_LVTP_7A1** | M998_Humvee / Unit_LVTP_7 / UH1N_Twin_Huey |
| 122204 | BLUFOR Starter | Unit_US_90_Lt_Rifles | **Unit_UH60A_Black_Hawk** | M998_Humvee / UH1H_Huey / UH1N_Twin_Huey |
| 122210 | BLUFOR Starter | Unit_FR_CdoMarine | **Unit_VAB_T20_13** | Unit_VAB / SA_330H_Puma / SA_330H_Puma_Pirate / AS565_Panther_FR |
| 122220 | BLUFOR Starter | Unit_Panzergrenadier | **Unit_Marder_1_A3** | M113GA1 / Marder_1 / Marder2_RFA |
| 122237 | REDFOR Starter | Unit_URSS_90_Morskaya | **Unit_BTR80A_URSS** | MTLB / BTR80 / Ka_29TB |
| 122253 | REDFOR Starter | Unit_Spetsnaz_VMF | **Unit_BTR70** | Ural_375D / BTR60PZ / BTR80 / Ka_29TB / MI_24A |
| 122343 | REDFOR Starter | Unit_Razvedka | **Unit_MI_24D** | Ural_375D / BTR60PZ / MTLB / MI_8TV / MI_24A |

**模式**：7 条多是“同族升级型”（LVTP_7 → LVTP_7A1、Marder_1 → Marder_1_A3、VAB → VAB_T20_13、BTR80 → BTR80A_URSS、UH1H → UH60A、BTR60PZ → BTR70、MI_24A → MI_24D）。可能是旧版白名单/牌组数据未同步，也可能是预置牌组（Showroom）故意绕过白名单。**是否生效未实测**（SPK-02）。对改法：不能拿原版是否含该值来判断“预置牌组合法”；要按白名单写新值。

**7 条反例全部落在两副 Starter Deck 里**（BLUFOR Starter 4 条、REDFOR Starter 3 条）；两副 Battlegroup 的 12 条 OptionalTransport **全部**在白名单内。白名单内 21 条 = BLUFOR Starter 5（Fernspaher→RFA_CH53_Trans、US_SEAL→CH46_Phrog_US、2eme_REP→SA_330H_Puma、SAS→Lynx_AH1、Jager→M113GA1）+ REDFOR Starter 5（Spetsnaz→BTR80、Schutzen→BMP2_No_missile、Motorstrelki→BTR60PZ、Metys→MI2T、NK_Riflemen→VTT_323_NK）+ US Battlegroup 6（LAAD_Redeye×2→M113A2、Riflemen×3→M113A2、Rangers→CH47_Chinook）+ Soviet Battlegroup 5（PTUR_Faktoria→MTLB、PZRK_Strela_3→MTLB、Motorstrelki→MTLB、Motorstrelki→BMP1、Motorstrelki→BMP1）。完整 28 行见 JSON `transport_analysis.rows`；白名单内 21 次使用覆盖 14 个不同目标。

### 4.2 两条二级运输：白名单的“白名单”

| pack | MainUnit | OptionalTransport | OptionalSuperTransport | OT 的 Transportable 白名单 | 主单位白名单 |
|---:|---|---|---|---|---|
| 122210 | Unit_FR_CdoMarine | Unit_VAB_T20_13 | Unit_LCM_8 (#20269) | `[Unit_LCM_8]` | 不含 VAB_T20_13（反例） |
| 122237 | Unit_URSS_90_Morskaya | Unit_BTR80A_URSS | Unit_Type_068_Yuqing (#20290) | `[Unit_Type_068_Yuqing]` | 不含 BTR80A_URSS（反例） |

**读法**：主单位 → 坐 VAB_T20_13（陆路运输）→ 而 VAB_T20_13 自己可以被 LCM_8 载 → `OptionalSuperTransport=LCM_8`。即预置牌组的“二级运输”入口。**OT→OST 依赖是结构性可见的**；运行时是否真的两级装载、生成顺序如何未知（SPK-03）。注意这两个包的主单位自己的白名单既不含所选 OT（越白名单），说明它们是“特例包”，不是普通白名单样例。

### 4.3 相邻字段（都不是本类字段）

| 字段 | 出处 | 规模 / 值 | 与本类的关系 |
|---|---|---|---|
| `TransportListAvailableForSpawn` | TTransportableModuleDescriptor | 281/290 有；932 边→189 目标 | 值比对；本类 OptionalTransport 应与之一致（21/28） |
| `Categories` | TTransportable / TTransporter | `barge` / `infanterie` | 类别相交（部署运输选项的门，未实机） |
| `MaxNbTransports` / `MaxNbSuperTransports` | TShowRoomDeckSerializer #122358 | 32 / 16 | 牌组码解码上限（Toolkit）；非本类、0 边；本类 deck 最多 9 个 OT、1 个 OST |
| `ExperienceBonus` | TDeckRulesModifier（6 个，值 1/2，#121508–#121513） | 6 个特化 | 牌组初始经验加成；不是 ExperienceLevel |
| `MaxExperienceLevel` | TShowRoomDeckSerializer #122358 | 5 | 0..4 共 5 档 |
| `SuperTransporter` / `Transporter` | TLimitationPerUnit（战役战斗群） | 2 / 1,063 | 另一套运输入口；0 边（Super 2 条都 → Yuqing） |
| `TransportDescriptor` | TUnitSpawnInfos | 28/166 | 另一套（0/28 在白名单内）；0 边 |
| `ShowInMenu` | TUniteAuSolDescriptor | 5 布尔 | 常规老兵菜单开关；与 ExperienceLevel 不一致（11 行） |
| `UnitTypeTokens` / `ProductionYear` | TUniteAuSolDescriptor | — | 预置牌组的 Constraint 轴没在数据上严格匹配这些 |

## 5. 典型样本：REDFOR Starter Deck 的 T-34 卡（#122250）

> 题目所说的“T-34 牌组”= 唯一包含 T-34 家族的预置包。它不是 `Unit_T34_85M #19914`，而是波兰 `Unit_T34_85M1 #19915`。**160 个包里只有这 1 个 T-34 包**（搜 T34/T_34 全部主单位名）。

```text
TShowRoomNdfDeckManager #122357.DecksByNation[1]
  → #122232 "REDFOR Starter Deck"  (ConstraintUnitType=None, ConstraintCategory="1986 and later", Nationality=1)
      UnitPacks[17]
        → TShowRoomNdfDeckPack #122250                 ← 本类对象
            MainUnit        → #19915 Unit_T34_85M1   (TUniteAuSolDescriptor)
            ExperienceLevel = 1                          (隐含 Regular? 待 SPK-01)
            OptionalTransport / OptionalSuperTransport   缺省

Unit_T34_85M1 #19915:
  Factory 9（坦克）· MotherCountry POL · ProductionYear 1969 · MaxPacks 2
  ProductionPrice [15,15,15,15,15] · MaxDeployableAmount [0,24,18,0,0] · ShowInMenu [T,T,T,T,T]
  UnitTypeTokens: Motorized, Support, Mechanized, Armored（4 个）
  Modules['Transportable'] → #21209（TTransportableModuleDescriptor，直接引用，不是 selector）
     Categories = ['barge']；无 TransportListAvailableForSpawn → 无部署运输白名单
     TransportedTexture → transport_armored.png（同 T-34 家族）
```

- **#19915 和 #19914 `Unit_T34_85M` 共用同一个 `Transportable` #21209**；#21209 没有 `TransportListAvailableForSpawn`（原版 9 个缺白名单的描述符之一，`TTransportableModuleDescriptor.md §8`）。因此 **#122250 没有 OptionalTransport 是自洽的**：不是漏填，T-34 本来就没有可选运输。
- `#19914 Unit_T34_85M` 自身**不在任何 TShowRoomNdfDeckPack 中**；T-34 家族被预置牌组选了 1 次（#19915，波兰，REDFOR Starter）。其它 T-34 变体（`Unit_T34B #19913`、`Unit_T_34_NK #19992`、`Unit_T_34_URSS #19993`）也都不在。
- 为什么在 REDFOR Starter 里用波兰 T-34-85M1 而不是苏联 T-34：6 副牌本来就是跨国混编的（Starter 是“展示用”示例），**不要拿预置牌组的国别/年代去反推编成规则**。
- **想改这个包的“等级”**：直接改 #122250.`ExperienceLevel`；无共享，只改这张卡；不要改 #19915 本体，它被常规单位池引用。
- **想给它加运输**：原版 #21209 没白名单；需克隆 #21209、加 `TransportListAvailableForSpawn`（如 #20269 LCM_8，barge 类别符合）并把 #19915 的 `Modules['Transportable']` 改指克隆（先克隆 #19915；这会全局影响其引用——要试验请用克隆单位）。**不要只给包加 OptionalTransport 而不改单位的白名单**（推测不会生效，SPK-02）。

## 6. 怎么用 / 怎么改

1. **定位**：从 6 个 `TShowRoomNdfDeck`（名字见 §2.1）的 `UnitPacks` 或按包 id 122192–122356 找。不要按 `ClassNameForDebug` 找（没有）。
2. **改一张已有卡**：改它的 4 个字段。包对象**不共享**；但 `MainUnit` 指向的单位是共享的——不要把“改卡”误当“改单位数值”。`ExperienceLevel` 只影响这 1 张预置卡。
3. **加一张卡**：**clone** 一个已有包（改 `MainUnit`/`ExperienceLevel`/运输），把新 id **append** 进目标 `TShowRoomNdfDeck.UnitPacks`。没有 DescriptorId，靠新 id + 引用。建议主单位先选 `TShowRoomDeckSerializer.OtanUnitIds/PactUnitIds` 里、符合该牌组阵营的单位（原版 160/160 都在池里）。可以在同一个 UnitPacks 里重复 MainUnit（Riflemen ×3），不需要唯一。
4. **加第一层运输**：读 MainUnit 的 `Modules['Transportable']` → `TransportListAvailableForSpawn`（**直挂** TTransportableModuleDescriptor；若是 selector 就跟 `Default`）。把其中一台带 Transporter 的 `TUniteAuSolDescriptor` 填进 `OptionalTransport`；没有合适就留空（132/160 都留空）。
5. **加第二层运输**：先设 `OptionalTransport`（必须存在），再读**那个运输单位自己**的 `TransportListAvailableForSpawn`，从里面选登录艇填 `OptionalSuperTransport`（原版两条分别对应 LCM_8、Yuqing）。
6. **按原版惯例**：`ExperienceLevel` 不写 = 默认（推测 0/Rookie）；FOB 与多数海军/部分固定翼不写；带运输的卡全部写。
7. **验证**：保存前用全库引用扫描确认：`UnitPacks` 长度=包数量，无悬空 id；若要删卡先移引用，再决定是否删对象（对象存在但没人引用 = 死数据，无害但脏）。之后走实验规格（§9）在游戏里做 A/B。
8. **不要动的地方**：`TDeckConstraints`（玩家牌组合法性）、`TDeckRulesModifier`（激活点/加成）、`TLimitationPerUnit`（战役战斗群数量）都与本类无对象边；别试图用它们“修”预置牌组。

## 7. 坑（按危险度）

1. **无共享 ≠ 可随便去重**：160 个包无共享，但 17 组内容重复（36 行 / 19 行多余），17 个主单位被多行用。`Unit_Riflemen`×3、`Unit_Motorstrelki`×4 是牌组构成，不要“清理重复”；改相同的另一张卡要遍历所有同签名行。
2. **OptionalTransport 是“选定的运输”不是“选项列表”**；白名单在 MainUnit 的 `Transportable.TransportListAvailableForSpawn`（本类无此字段）。**7/28 原版条目不满足白名单**（122203/122204/122210/122220/122237/122253/122343），不要当校验依据或模板。
3. **OptionalSuperTransport 是第二层**（运输的运输），2 条都同时有 OT；其目标在 OT 的白名单里但不在主单位白名单。不要拿它当“第二台可选运输”，也不要单独写；两个 Super 目标（LCM_8、Yuqing）不要硬塞进主单位白名单。
4. **ExperienceLevel 是 Int32 不是引用，也不是 ShowInMenu 下标**；20 个包的主单位 ShowInMenu 只有首项 True，其中 11 个仍写 1–3。1–4→Regular/Crack/Elite 映射与缺省=0 是推测（SPK-01）。不要写 5；`MaxExperienceLevel=5` 是档数。
5. **MainUnit 有 3 个不是 AuSol**（FOB：`Building_FOB_NK #20846`、`Building_FOB_OTAN #20848`、`Building_FOB_Varsovie #20856`），且它们都没有 ExperienceLevel。遍历时按类区分。
6. **匿名对象**：160 个全部 top=False、无 ClassNameForDebug/_ShortDatabaseName/DescriptorId。只能按 id 或引用找；加/删引用要自己维护。不要按名字搜索而不查 UnitPacks。
7. **预置牌组不是玩家牌组校验层**：Starter 用 `(None, 1986 and later)`（TDeckConstraints 0 行）但内容 1955–1991 年、多国多专精；US Battlegroup 有 FR/ANZ/ROK 单位；两副 Naval 是 `Naval` 但未写 Category。**别用 TDeckConstraints 或 `ProductionYear` 去“校验/修正”这些包。**
8. **别混相邻机制**：`TWargameNationDeck`/`TLimitationPerUnit`（936 个战役战斗群，`Transporter`/`SuperTransporter`）、`TUnitSpawnInfos.TransportDescriptor`（166 中 28，0/28 在白名单）、`MaxNbTransports=32`/`MaxNbSuperTransports=16`（牌组码解码上限）、`TDeckRulesModifier.ExperienceBonus`。全部 0 对象边。
9. **换 MainUnit 不会自动换单位池**：原版 160/160 主单位在 `OtanUnitIds`/`PactUnitIds`；新单位不在池里可能常规牌组不可选（预置牌组是否受影响未测）。照原版应同步登记。
10. **红蓝别看名字**：`DecksByNation` 的 0→[US Battlegroup, BLUFOR Naval, BLUFOR Starter]，1→[Soviet Battlegroup, REDFOR Naval, REDFOR Starter]；BLUFOR 3 副不写 Nationality（隐含 0），REDFOR 3 副写 1。判断以 manager 键/`Nationality` 为准。

## 8. 证据（数字怎么来的）

- **数据库**：`data/ndf/everything.ndfbin`，SHA-256 `6b829a65…9dc2c8`；`core/ndf.py` 只读加载：375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 30,258 top-level。`TShowRoomNdfDeckPack` class id=360，声明属性（PROP id 1960–1963）恰为 `MainUnit`、`ExperienceLevel`、`OptionalTransport`、`OptionalSuperTransport`；没有第 5 个、没有 debug/short/DescriptorId。
- **实例**：160 个，id 122192–122356，与 6 个 `TShowRoomNdfDeck`（#122191、122222、122232、122264、122274、122318）交替；#122357 Manager、#122358 Serializer。全部 top=False。属性个数：1 字段 29 / 2 字段 103 / 3 字段 26 / 4 字段 2。
- **引用**：全库 126,019 对象全部属性递归（List/Map/MapList/Map）扫描 → 入边 160，全部来自 `TShowRoomNdfDeck.UnitPacks`，160 包每包入度 1；无其它类/属性。出边 190 条 ObjectReference → 162 个不同目标（主单位 139、OT 21、OST 2，无交集）。
- **六副牌**：`UnitPacks` 长度 30/9/31/9/43/38；包 id 连续段 122192–122221 / 122223–122231 / 122233–122263 / 122265–122273 / 122275–122317 / 122319–122356。
- **Manager**：`#122357.DecksByNation` MapList[2]：0→[122274,122222,122191]，1→[122318,122264,122232]。
- **词典**：`us` 325 个 `.dic`/11,992 键。NameToken → BLUFOR Starter Deck / BLUFOR Naval Deck / REDFOR Starter Deck / REDFOR Naval Deck / US Battlegroup / Soviet Battlegroup；Constraint → None、Naval、Armored、1986 and later、1980 and less。相关 UI 文案（同 .dic）：`Starter Decks` 258524132264163102、`Random PreMade Deck` 511222701369385813（未证与本类相连）。
- **ExperienceLevel**：131 值：1:85、2:21、3:14、4:11；缺 29 = FOB 3 + Factory12 21 + Factory7 5（名字：F15_Eagle、Mig21SM_Fishbed、Mig23M_Flogger、Mig27、Su24_Fencer）。对照 ShowInMenu：20 个包主单位仅首项 True（其中 11 个有 1–3 级）。
- **OptionalTransport**：28 行 → 21 distinct；主单位 Factory 6:22 / 10:5 / 3:1；目标 Factory 8 有 13 个不同目标共 20 次、Factory 11 有 8 个不同目标共 8 次；全部 28 个目标有 Transporter 模块。白名单重算 21 在 / 7 不在，与 `TTransportableModuleDescriptor.md` 一致。
- **OptionalSuperTransport**：2 行 → LCM_8 #20269（122210，经 VAB_T20_13 #20127）、Yuqing #20290（122237，经 BTR80A_URSS #18812）。OT 白名单 → 分别 `[LCM_8]`、`[Yuqing]`；主单位白名单不含所选 OT（两组都如此）。
- **重复**：141 不同签名；17 组重复、36 行、19 行多余；17 个主单位被多行使用。
- **成员池**：160/160 主单位在 OtanUnitIds(1499)/PactUnitIds(982)，`Unit_Combat_Boat #20262` 两边都有；OT 28 与 OST 2 也都在池里。
- **约束交叉**：只有两副 Battlegroup 的 `(Armored, 1980 and less)` 命中 672 行 TDeckConstraints（各 31 行）；`(None, 1986 and later)` 0 行；Naval 仅 `DC_ALL_NB×Naval×All` 一行。
- **EXE（只读）**：`data/orig/WarGame3.exe.orig` ASCII 0x15bb2e8 `TShowRoomNdfDeckPack` 后依次 `MainUnit` 0x15bb300、`ExperienceLevel` 0x15bb30c、`OptionalTransport` 0x15bb31c、`OptionalSuperTransport` 0x15bb330；0x15bb348 `TShowRoomNdfDeck` 块（Nationality/ConstraintCountry/ConstraintCoalition/ConstraintUnitType/ConstraintCategory/UnitPacks）；0x15bb3c4 `TShowRoomNdfDeckManager`+`DecksByNation`。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L8127–8140（evector<refptr<TShowRoomNdfDeckPack>>）、L8171–8174（类 + TSingleton<Manager>）、L8189–8190（fast-and-dumb fields）、L11031–11058（TFastHashMap<I, refptr<TShowRoomNdfDeck>>）、L12085。原生引擎类，不是工具自造。
- **没找到**：旧浅档 03-visual / 05-identity-logic / 00-overview grep `ShowRoom|DeckPack|OptionalTransport` = 0；Toolkit 全套 md 无 `ShowRoomNdfDeckPack`/`ShowRoomNdfDeck` 命中（仅 decks.md 的 MaxNb* 间接说明）；rd_mod 全套 md/源码无该类命中。**社区没有本类专页**——这份档案的语义只能靠数据/邻档/RTTI 推。

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 验证什么（提要） | 结果 |
|---|---|---|
| **SPK-01** experience-level-mapping-and-omission | T-34 包 #122250 做 A 原样 exp=1 / B=4 / C 删字段 / D=0 或 5；看预置牌组界面老兵等级与实战部署等级/XP；对照 F15_Eagle（ShowInMenu 仅首项）加 exp=2 看是否越过 ShowInMenu。判 1–4 映射与缺省=0。 | not_run |
| **SPK-02** transport-whitelist-mismatch | A 原样 #122210（VAB_T20_13 不在白名单）/#122203（LVTP_7A1）；B 改白名单内 Unit_VAB #20123；C 删 OT；D 克隆后写回白名单外值。看界面是否显示/可选/部署运输 → 判定 7 条越白名单是否生效。 | not_run |
| **SPK-03** super-transport-nesting | A 原样 #122210（VAB_T20_13→LCM_8）；B 删 OST；C 删 OT 留 OST；D OST 换不在 OT 白名单的艇。部署看两级装载/出场/报错。判定嵌套语义与 OT 白名单是否必需。 | not_run |
| **SPK-04** visibility-consumer-and-adding-a-card | 找 6 副牌在哪个界面出现（Starter Decks / Random PreMade / Showroom / 遭遇战选牌）并记录能否选/复制；给 #122191.UnitPacks 追加 clone 包看是否多一张卡；改 NameToken、删 manager 列表项做反证。 | not_run |
| **SPK-05** unitpacks-order | 交换 BLUFOR Starter 的 UnitPacks[0]/[1]（#122192↔#122193）看界面顺序；append 新包看是否在末尾；看 manager 的 3 副顺序（Battlegroup→Naval→Starter）是否影响显示。 | not_run |
| **SPK-06** constraint-fields-vs-pack-content | （跨 TShowRoomNdfDeck）原版 BLUFOR Starter 是否显示 1955 Unimog 等 1986 前单位；改 ConstraintCountry/UnitType 是否被拒/过滤。判 Constraint* 是标签还是硬校验。 | not_run |

完整 what（含 A/B/C/D 臂与判据）在 JSON `tests`。

## 10. 未解问题

1. **这 6 副预置牌组到底在哪出现**：Deck 界面的 “Starter Decks”（us .dic 有该 UI 串）、随机预置牌组（Random PreMade Deck）、还是仅 Showroom/教程展示？谁消费 `DecksByNation`（只有 RTTI/EXE 名字，无调用点实证）？→ SPK-04。
2. **ExperienceLevel 的精确语义**：1–4 是否严格对应 Regular/Veteran/Crack/Elite，缺省是否=0/Bleu；是否叠加 `ExperienceBonus`；为何 11 张 ShowInMenu 只开首档的固定翼仍写 1–3 级。→ SPK-01。
3. **7 条越白名单的 OptionalTransport** 是旧数据/笔误还是预置牌组故意绕过白名单？UI/战斗是否生效？→ SPK-02。
4. **OptionalSuperTransport 的运行时**：是否真的两级装载（FR_CdoMarine 坐 VAB、VAB 坐 LCM_8）、生成顺序、与 `MaxNbSuperTransports=16` 的关系。→ SPK-03。
5. **UnitPacks 顺序**是否=显示顺序；`DecksByNation` 两个键内列表顺序（Battlegroup→Naval→Starter）是否有意义。→ SPK-05。
6. **TShowRoomNdfDeck 的 Constraint\*/Nationality** 对预置牌组的筛选/校验力（Starter 用 None+1986+、内容 1955–1991 多国；数据上不像硬约束）。→ SPK-06 / TDC-03。
7. **为什么恰好 29 个包不写 ExperienceLevel**（FOB、多数海军、5 个 Factory7），但仍有 10 艘海军/10 架 Factory7 写了？缺省=0 老兵、不可选、还是遗留？
8. **这些牌组如何生成**（人工 vs 工具）、为何是这 6 副、改版后是否会被覆盖重生成。
9. **跨文件引用**：only everything.ndfbin 扫描了；其它 NDF/存档/profile（如 TWargamePlayerShowRoomDecks）或脚本是否按名字引用这些 deck/pack？EXE 只查了字符串/RTTI，未反编译。
10. **`MaxNbTransports=32` / `MaxNbSuperTransports=16`** 与本类字段的实际关系（本类 deck 最多 9 个 OT、1 个 OST）。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）。
- `data/reports/schema_reference.json` → `TShowRoomNdfDeckPack`（objects=160；4 props），及邻表 `TShowRoomNdfDeck` / `TShowRoomNdfDeckManager` / `TShowRoomDeckSerializer`。
- `data/ndf/everything.ndfbin`（全部数字只读复算）；`data/orig/WarGame3.exe.orig` 字段名块。
- `docs/UNIT_SCHEMA.md` L322（本类 160/4 属性）、L424（TShowRoomNdfDeck）、L618–619；`docs/NDF_DATA_GRAMMAR.md` §2.1 L92–102、§4.6 L372–413、§4.7 L415–441。
- `docs/modules/deep/TTransportableModuleDescriptor.md` §9 L344–346（21/7、Super 2）、§8 L315–329（无白名单 9 个）、§2/§3（白名单/类别）。
- `docs/modules/deep/TModernWarfareExperienceModuleDescriptor.md` §5 L118–147（6 等级表 Level 0..4）、§7.8 L216。
- `docs/modules/deep/TDeckConstraints.md` §3.2 L79–90、§5.2 L255–270、§7.12 L314。
- `docs/modules/deep/TWargameNationDeck.md` §4.4 L248–253、§6.3 L346–348；`docs/modules/deep/TLimitationPerUnit.md` L43、L110、L194、L257。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md` L14–53（`MaxNbTransports` / `MaxNbSuperTransports`、decoded transported/nested-transport cards、ExperienceBonus）；`parameters/units.md` L15–47（经验/ShowInMenu）；`guides/showroom.md`、`guides/decks.md`（Showroom/Decks 工作区）。
- `archive/research/rd_mod-src/development/docs/DECK_AND_FACTIONS.md`（牌组规则/国家/联盟实测；不含本类）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L8127–8140、L8171–8174、L8189–8190、L11031–11058、L12085。
- `archive/shelved/bigmek_data/schema/component_audit.json` → TShowRoomNdfDeckPack（count 160；只有自动中文标签）。
- 检索过而**没找到本类说明**的关键词：`TShowRoomNdfDeckPack` / `ShowRoomNdfDeck` / `DeckPack` / `OptionalSuperTransport` / `OptionalTransport`（旧浅档 03-visual、05-identity-logic、00-overview；Toolkit md；rd_mod md/源码）。
