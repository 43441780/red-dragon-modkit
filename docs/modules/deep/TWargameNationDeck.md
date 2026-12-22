# TWargameNationDeck · 战争游戏国家牌组（预置战斗群 / 战役牌组模板）

> 数据：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象 / 1,996 属性）全量只读重算；本类 **936** 实例、**5** 个声明属性。
> 状态：**`needs_test`**；置信度：**确定**（结构/计数/赋值/共享/引用/token 解析 = 本轮实测；运行时语义见 §9 tests，全 `not_run`，本子 Agent 未启动游戏）。
> 配套 JSON：`data/modules/deep/TWargameNationDeck.json`（5 个 `key_fields` 覆盖全部声明属性；另含 `stats`、`sample_decks`、`t34_check`）。
> 记号：`#数字` = NDF object id；`→` = ObjectReference；`$` = 导出路径；`UL` = `UnitLimitations`；除注明外所有数字均为本轮独立重算。

## 0. 一句话结论

**`TWargameNationDeck` 是 936 个“预置战斗群（battlegroup）/ 战役牌组模板”**：它不是玩家在军械库现拼的牌组，而是导出为 `$/GFX/Everything/Deck_<name>` 的对象；`UnitLimitations` 通过 `TLimitationPerUnit` 行列出这个战斗群可用的单位、各经验等级数量、可选运输；`BGTitleToken`/`DescriptionToken` 是显示名/描述，13 个教程/挑战/任务/DEV 牌组改用 `TitleToken`，5 个 O1M 牌组还带 `EndOfMissionRules`。单例 `TWargameDecks #121471` 是唯一 NDF ObjectReference 入边（14 条→13 个 deck）；战役场景 NDF 用 `Deck_*` 字符串按导出名找它（6 个文件、685 个不同名）。**与玩家组牌规则 `TDeckConstraints` 没有任何对象引用关系。**

**最重要的 10 条**

1. **936 实例 / 5 个声明属性**（`UnitLimitations` 934、`BGTitleToken` 914、`DescriptionToken` 914、`TitleToken` 13、`EndOfMissionRules` 5），与 `schema_reference.json` 逐项一致。**没有** `TWargameNationDeckDescriptor` 这个类；`TWargameNationDeck` 自身也**没有** `ClassNameForDebug`、`_ShortDatabaseName`、`DescriptorId`——**身份只有导出路径 `$/GFX/Everything/Deck_<name>`**（936 条唯一，全部在 TOPO/EXPR）。
2. **936 不是一种东西**：912 个 = BG+Description+UL（战役战斗群）；9 个 = 只有 UL（全 `Deck_IA_*`，AI 牌组）；8 个 = Title+UL；5 个 = EOM+Title+UL（O1M1..O1M4）；2 个 = 只有 BG+Description（`Deck_CJ_CHI_XianH6C`、`Deck_CJ_UK_Avro_Vulcan`，**没有 UL**）。
3. **UL 规模**：934 个 deck 共 **6,457** 条边 → **3,881** 个不同 `TLimitationPerUnit`（全部被用）；每 deck 1–65 项（中位 5、均值 6.91）。这些限制行覆盖 **1,008 个 `TUniteAuSolDescriptor`**（3,825 条）+ **15 种 FOB `TUniteDescriptor`**（56 条），共 1,023 个不同单位。**29.7% 的限制行（1,152/3,881）被多个 deck 共用**，最高 `#117160` 被 26 个 deck 用；`#115262`（FOB_Varsovie）被 25 个。
4. **`NbUnitByLevel` 是 5 槽数量向量**（schema：各经验等级数量上限）：3,879 条长度 5、2 条长度 4；236 种模式；3,663/3,881 只有一档非零；逐槽非零数是 0:946 / 1:1,143 / 2:1,420 / 3:500 / 4:123。**同一 deck 可对同一单位列多条**（48/934 个 deck 如此），别按单位去重。
5. **标题有大坑**：`BGTitleToken` 914 填 / 54 不同，但 **801/914 共用 `Jyske Division`**（`This is a Danish mechanized battlegroup.`）——不分国家；41 个用 `75. Gds Tank Rgt.`、18 个用 `1,/101st Air Assault`、4 个用 `199th Light Brigade`，只有 50 个是各自独有的真名（如 `Panzer-Regiment 21`）。**认 deck 要看导出名/单位，不要看 BGTitleToken**。`TitleToken` 是另一套（`maps.dic`，13 个），5 个 O1M token 全 4,230 个 `.dic` 都没有。
6. **唯一 NDF 直接入边 = `TWargameDecks #121471`**：`DefaultDeckByNation` 2 项（0→`Deck_US_DEV_TestAuto` #121447，1→`Deck_Allemagne_DEV_TestAuto` #121467）+ `DecksByMission` 12 个 TGUID 键→11 个不同 deck（O1M1、O1M2a、O1M2b、O1M3、O1M4、Apprentissage_01..05、challenge_01×2）。**这正好就是全部 13 个有 `TitleToken` 的 deck。** 全库没有任何其它类（含 `TDeckConstraints`、`TShowRoom*`）指向本类。
7. **战役/场景层是按名字引用，不是 ObjectReference**：6 个 `campdyn_*/ndfscripting.ndfbin` 里共 694 次 `Deck_*` 名、**685 个不同名**（全部能在 936 个导出名里找到）；其中 `TBattleGroupUnitListWargameModuleDescriptor.Deck` 属性 328 次/325 个不同名。`.xyz` 的 `DynamicCampaignUnlock/LockPurchasableBattleGroup.BattleGroupName`（392 次/150 不同）能匹配 83 个（前缀加 `Deck_`），67 个匹配不上（很多是旧的 `Crown_*` 命名）。三路并集覆盖 **701/936**，还有 **235** 个找不到任何静态引用。
8. **`TDeckConstraints` 与本类无关**：672 个 `TDeckConstraints` 只被 `TShowRoomDeckRuleManager.ValidCombinations`（#121517）的 `List[672]` 引用，是玩家军械库自建牌组的「国家/联盟 × 特化(7+all) × 年代(3+all)」合法性表；它**不**引用任何 `TWargameNationDeck`。两套系统只共用 hash 词汇（7 个 UnitType token、3 个年代 Category hash 等）。`TShowRoomNdfDeck`（6）、`TShowRoomDeckSerializer`、`TDeckRulesModifier` 也都不连本类。
9. **T-34 核对：RDA 的 T-34/85M #19914 不在任何 deck 的 UL 里（0 条）**。T-34 家族总共只有 3 条 deck 限制，且是 NK `Unit_T_34_NK #19992`（Deck_BvD_NK_ARM14、Deck_NK_Arm_93AR）与 URSS `Unit_T_34_URSS #19993`（Deck_BvD_URSS_ARM10）；T-34B #19913、T-34/85M1 #19915 也是 0。**RDA 预置战斗群样本用 `Deck_RDA_Arm_Panzerregiment21 #115683`（26 项，无 T-34）**，见 §5。
10. **社区/EXE 都印证这是战役 battlegroup**：EXE 有 `TWargameNationDeck` RTTI、`TFastHashMap<TWargameNationalite::Type, refptr<TWargameNationDeck>>` 与 `TFastHashMap<TGUID, refptr<TWargameNationDeck>>`、`TWargameNationDeckExportNDF.DeckUnitList`，并有报错提示「必须传 type TWargameNationDeck 的 NDF 对象名（不是 deck 名）且对象要 EXPORT；例：`export Deck_IA_Skirmish_OTAN is TWargameNationDeck(...)`」。Airland Dragon 评论说 battlegroups 在 everything > TWargameNationDeck、用 BGTitleToken 对 `battlegroup.dic` 查名字；Google Docs 的「Adding new slots to battle groups」就是在 TWargameNationDeck → Unit limitations 里加 `TLimitationPerUnit` 行。

## 1. 它是什么：术语与证据链

| 证据 | 本轮观测 |
|---|---|
| `everything.ndfbin` | 375 类 / 126,019 对象 / 1,996 属性。`TWargameNationDeck` class index 325，**936** 个对象，id 范围 `#115242`..`#121467`（稀疏，跨度 6,226，密度 15.0%）。5 个声明属性只写在部分对象上（见 §2）。 |
| 对象自身的“名字” | **没有** `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId`。936/936 各有一条唯一 `$/GFX/Everything/Deck_<name>` 导出路径（全库 15,874 条导出路径，无碰撞），且 936 个对象全部在 TOPO 顶层。`<name>` 例如 `Deck_RDA_Arm_Panzerregiment21`、`Deck_SKW_USA_Avia9`。 |
| 外部 `TWargameDecks #121471` | `DefaultDeckByNation`=Map{0:→Deck_US_DEV_TestAuto #121447, 1:→Deck_Allemagne_DEV_TestAuto #121467}；`DecksByMission`=MapList[12]（16 字节 TGUID 键 → 11 个不同 deck）。见 §4.2。 |
| 战役场景 NDF | `pc/ndf/patchable/scenario/campdyn_*/ndfscripting.ndfbin` 里的 `TBattleGroupUnitListWargameModuleDescriptor.Deck`（TransTableReference）取值就是 `Deck_<name>`（例：`Deck_CJ_CHI_Avia2`）；另有 `TBattleGroupDescriptionModuleDescriptor` 的 `BattleGroupName`/`BattleGroupShortName`（本地化 hash）等，说明这是 Army General 的“战斗群”描述层。6 个文件里 685 个不同 `Deck_*` 名。 |
| `.xyz` 战役脚本 | 26 个 `.xyz` 中有 10 个（5 个战役 × 2 个 python 版本目录）出现 `DynamicCampaignUnlockPurchasableBattleGroup.BattleGroupName`（338 次）与 `DynamicCampaignLockPurchasableBattleGroup.BattleGroupName`（54 次），值形如 `'SKW_USA_Mar4_TR'`、`'SKW_USA_Heli1'`（不带 `Deck_` 前缀）；与 deck 导出名比对能配上 83 个。`docs/SCRIPT_DSL.md` 的汇总一致。脚本目录：SKW↔2nd_korean_war、CN↔climbnarodnaia、Crown↔crown_jewel、BvD↔proto1、BP↔pusan_pocket。 |
| EXE（`data/orig/WarGame3.exe.orig`） | 有类 RTTI 与 `TitleToken`/`BGTitleToken`/`UnitLimitations`/`EndOfMissionRules` 属性名字串；RTTI 含 `TFastHashMap<TWargameNationalite::Type, refptr<TWargameNationDeck>>` 和 `TFastHashMap<TGUID, refptr<TWargameNationDeck>>`（正对应 2 个 map 属性）。偏移 23016204 起帮助文本：`... La chaine de caracteres ... ne correspond a aucun deck connu.` → `Rappel : Il faut passer le nom d'un OBJET NDF de type TWargameNationDeck (PAS le nom du deck)` → `l'objet NDF correspondant doit etre EXPORT` → `Exemple : export Deck_IA_Skirmish_OTAN is TWargameNationDeck(...)`；还提到「若把军械库导出的 deck 传进来」. Profile 侧有 `TWargameNationDeckExportNDF@ProfileWargame`（`DeckUnitList`）、`TWargamePlayerShowRoomDecks`（`MissionDeckList` / `CustomDeckList` / `FavouritePreMadeDeckIndex` …）。 |
| 社区 | Airland Dragon（Nexus Mods）评论：battlegroups 在 everything > TWargameNationDeck，用 BGTitleToken 对 `battlegroup.dic` 查；BGManager 只是 GUI，也可手改 NDF。Google Docs 的 “Adding new slots to battle groups”：在 TWargameNationDeck 的 Unit limitations 里 add a new row，填 `TLimitationPerUnit` 项。SomethingAwful：`TLimitationPerUnit` 里有 `Transporter`。TK3600：battlegroup manager「不能新建也删除不了 battle group」。 |
| rd_mod 证据 | `XJU9_J20_CHI.unit.wsd:7` / `XJU9_KJ2000_CHI.unit.wsd:7` / `XJU9_FPV_Visual_CHI.unit.wsd:7–13` 的 `@membership` 明确写「Deck_CJ_CHI_Avia2 / Deck_USA_Air_101airborne1 … 的 TWargameNationDeck.UnitLimitations」；`reports-dump.json:1380–1500` 有 `Materialize ndf_list_insert: export:Deck_SKW_NK_Arm10/UnitLimitations` 的编辑日志。 |

**调用/引用总图（对象 id 用 #）**

```text
TWargameDecks #121471（单例，唯一 ObjectReference 入边源）
  ├─ DefaultDeckByNation: 0→Deck_US_DEV_TestAuto #121447, 1→Deck_Allemagne_DEV_TestAuto #121467
  └─ DecksByMission (12 个 TGUID 键): → O1M1 #121357 … Apprentissage_01..05 … challenge_01 #121332（2 键）
          │ ObjectReference（14 条→13 个不同 deck，全在 TOPO/EXPR）
          ▼
TWargameNationDeck（936，导出 $/GFX/Everything/Deck_<name>）
  ├─ UnitLimitations[]  → TLimitationPerUnit（3,881 个；6,457 条）
  │      ├─ Descriptor → TUniteAuSolDescriptor（3,825 条 / 1,008 个）或 TUniteDescriptor（56 条 / 15 个 FOB）
  │      ├─ NbUnitByLevel[5]（3,879 个 5 元 + 2 个 4 元；236 种模式）
  │      └─ Transporter?（1,063 条/130 个） / SuperTransporter?（2 条/1 个）
  ├─ BGTitleToken → battlegroup.dic（914 个 / 54 个 hash）
  ├─ DescriptionToken → battlegroup.dic（914 个 / 54 个 hash，与 BG 一一对应）
  ├─ TitleToken → maps.dic（13 个 / 13 个 hash；8 解出，5 个 O1M 未解）
  └─ EndOfMissionRules → TWargameDeckEndOfMissionRules（5 条 / 5 个；仅 O1M1..4）
          ├─ TransportsNotToSave[]（21 条单位）
          └─ ComboToRebuild[32 对]（单位→单位）

场景层（不是 ObjectReference）：
  campdyn_*/ndfscripting.ndfbin
    TBattleGroupUnitListWargameModuleDescriptor.Deck = "Deck_<name>"（328 次/325 不同）
    + 其它以 Deck_* 为值的 TRAN token（合计 6 文件 694 次/685 个不同名）
  *.xyz 脚本: DynamicCampaign*PurchasableBattleGroup.BattleGroupName = "<name>"（392 次/150 不同，83 匹配）
```

## 2. 936 实例分布

### 2.1 属性组合（逐对象）

| 组合 | 数量 | 说明 |
|---|---:|---|
| `BGTitleToken` + `DescriptionToken` + `UnitLimitations` | 912 | 正文“战役战斗群”；典型是 `Deck_RDA_Arm_Panzerregiment21` |
| 只有 `UnitLimitations` | 9 | 全 `Deck_IA_*`：`Deck_IA_Aero_PACT` #115349(22)、`Deck_IA_Skirmish_OTAN` #115435(24)、`Deck_IA_Skirmish_PACT` #115460(22)、`Deck_IA_meca_elite_PACT` #115482(21)、`Deck_IA_Tuto_1..5` #115494(5)/#115499(6)/#115505(9)/#115511(7)/#115516(16) |
| `TitleToken` + `UnitLimitations` | 8 | `Deck_challenge_01`、`Deck_Apprentissage_01..05`、`Deck_US_DEV_TestAuto`、`Deck_Allemagne_DEV_TestAuto` |
| `EndOfMissionRules` + `TitleToken` + `UnitLimitations` | 5 | `Deck_O1M1` #121357、`O1M2a` #121368、`O1M2b` #121383、`O1M3` #121403、`O1M4` #121435 |
| `BGTitleToken` + `DescriptionToken`（**无 UL**） | 2 | `Deck_CJ_CHI_XianH6C` #116924、`Deck_CJ_UK_Avro_Vulcan` #118625 |
| **合计** | **936** | 934 有 UL；914 有 BG/Desc；13 有 Title；5 有 EOM |

无 UL 的两个：`Deck_CJ_CHI_XianH6C`（BG `Jyske Division`）、`Deck_CJ_UK_Avro_Vulcan`（BG `75. Gds Tank Rgt.`，描述说 Soviet armored）——都没有任何 TitleToken/EOM。这像是占位或“无单位”的牌组；不要以为是空数组。

### 2.2 导出名前缀（战役/国家/系统族）

| 前缀 | 数量 | 本轮映射 / 说明 |
|---|---:|---|
| `Deck_SKW` | 210 | 2nd Korean War 战役（脚本 `campdyn_2nd_korean_war` 的 196 个 `Deck_*` 名全是 SKW） |
| `Deck_CN` | 146 | Climb Narodnaia（campdyn_climbnarodnaia，132 个名） |
| `Deck_BP` | 87 | Pusan Pocket（campdyn_pusan_pocket，86 个名） |
| `Deck_BvD` | 84 | proto1 / Bear vs Dragon（campdyn_proto1，152 个名，其中含 URSS/CHI/NK 等） |
| `Deck_CJ` | 72 | Crown Jewel（campdyn_crown_jewel，66 个名）。同名脚本 `.xyz` 里旧的 `Crown_*` 名字匹配 0 个 deck（见 §4.3） |
| `Deck_URSS` | 68 | 国家族（部分被 campdyn_debug / proto1 引用） |
| `Deck_CHI` | 65 | 同上（campdyn_debug / proto1） |
| `Deck_NK` | 45 | 同上（campdyn_debug / proto1） |
| `Deck_USA` | 41 | 同上（campdyn_debug） |
| `Deck_JAP` | 37 | 本轮没有任何静态引用 |
| `Deck_Rok` / `Deck_ROK` | 12 / 9 | 韩国，两份拼写；本轮没有静态引用（注意别把 `Rok` 当错字去合并） |
| `Deck_IA` | 9 | 仅 UL 的 AI 牌组 |
| `Deck_ANZ` | 8 | 本轮没有静态引用 |
| `Deck_SWE` | 6 | 6 个都有唯一 BG 标题，campdyn_debug 引用 |
| `Deck_Apprentissage` | 5 | 教程 Tuto 1..5（TitleToken→maps.dic） |
| `Deck_NOR` / `POL` / `RDA` | 4 / 4 / 4 | 都有唯一 BG 标题；campdyn_debug 引用 |
| `Deck_DAN` / `FR` / `UK` | 3 / 3 / 3 | 混合（部分有唯一标题） |
| `Deck_CAN` / `CZ` / `RFA` / `O1M1` / `O1M2a` / `O1M2b` / `O1M3` / `O1M4` / `challenge` / `US` / `Allemagne` | 各 1（11） | 单件；O1M 系列是 EOM；`US`/`Allemagne` 是 DEV 默认牌组 |
| **合计** | **936** |  |

> 注：`SKW`/`CN`/`BP`/`BvD` 的战役对应由 `.xyz` 脚本所在目录与 `BattleGroupName` 前缀实际匹配得出；`CJ` 是场景层 `campdyn_crown_jewel/ndfscripting.ndfbin` 中 `Deck_CJ_*` 的归属（旧 `.xyz` 用 `Crown_*`，匹配不上任何 deck）。`campdyn_debug` 的 ndfscripting 引用了 49/50 个有唯一真名标题的 deck（1 个不在任何场景字符串中）。国家族里只有部分被 campdyn_debug/proto1 覆盖（见 §4.3）。

### 2.3 标题 / 描述 / Title 的分布

- `BGTitleToken`：914 个有值、**54** 个不同 hash。`DescriptionToken`：914、**54**，与 BG **一一对应**（同一 BG hash 永不出现两种 description）。
  - `3454128214291970` `Jyske Division`：**801** 个（desc `This is a Danish mechanized battlegroup.`）
  - `3454265657770502` `75. Gds Tank Rgt.`：**41** 个（desc Soviet armored）
  - `221064206004564107` `1,/101st Air Assault`：**18** 个（desc American air assault）
  - `3454128218821322` `199th Light Brigade`：**4** 个（desc American air assault）
  - 其余 **50** 个：各 1 个，是真名（如 `Panzer-Regiment 21`、`5th CMBG`、`22. Special Airborne Rgt.`、`104. Gds VDV Rgt.`、`36. Air Assault Brigade` …）。
  - 22 个没有：9 个 IA_* + 13 个 TitleToken deck。
  - BG/Description 的 hash 在 `pc/localisation/<lang>/localisation/battlegroup.dic`（12 语言各一份，本轮用 us 复核；`battlegroup.dic` 是社区所指的名字）。
- `TitleToken`：13 个有值、13 个不同，全部在 `maps.dic` 里解出 8 个：`Challenge 01`、`Tuto 1..5`、`Start NATO Deck`、`Start Pact Deck`。其余 5 个是 O1M1..O1M4 的 token（`419808747316056214` / `278` / `342` / `406` / `470`），在 **全部 4,230 个 .dic**（含各语种和 deprecated）里都没有。13 个 TitleToken deck 全部没有 BGTitleToken/DescriptionToken，**且正好是 TWargameDecks 直接引用的 13 个 deck**。

### 2.4 几个总数

- 5 个属性填充数合计 2,780 / 4,680；没有额外属性（没有 `_ShortDatabaseName` 等）。
- 全库 936 个导出名唯一；`Deck_` 词在 everything.ndfbin 的解压数据中恰出现 936 次（全在 TRAN 的导出名里）。
- `TWargameDecks` 入边 14 条、13 个不同 deck，这一 13 集合与 TitleToken 的 13 集合完全相等。无其它 ObjectReference 入边。

## 3. 五个声明属性逐项

| # | 属性 | schema 类型 | 填充 | 一句话 | 典型 |
|---:|---|---|---:|---|---|
| 1 | `UnitLimitations` | List | 934 | 战斗群可用单位/数量/运输的引用清单 | 6,457 条→3,881 个 TLimitationPerUnit；中位 5 项；3,825 条 AuSol + 56 条 FOB |
| 2 | `BGTitleToken` | LocalisationHash | 914 | 战斗群显示名（battlegroup.dic） | 54 不同；801 = `Jyske Division`（占位） |
| 3 | `DescriptionToken` | LocalisationHash | 914 | 战斗群描述（battlegroup.dic） | 54 不同；与 BG 一一对应 |
| 4 | `TitleToken` | LocalisationHash | 13 | 教程/挑战/任务/DEV 牌组标题（maps.dic） | 13 不同；8 可解，5 个 O1M 未解 |
| 5 | `EndOfMissionRules` | ObjectReference | 5 | 任务结束/战后存续规则（O1M1..4） | 5 个不同；每 deck 1 个；全在同一批 O1M 上 |

### 3.1 `UnitLimitations` — 单位限制清单

值是 `List<ObjectReference→TLimitationPerUnit>`（NDF 类型 17 List；元素是 ObjectReference）。**它不是直接的单位 id 列表**，中间隔了一层 `TLimitationPerUnit`：

| TLimitationPerUnit 字段 | 类型 | 填充（/3,881） | 含义（schema 直译 + 本轮） |
|---|---|---:|---|
| `Descriptor` | ObjectReference | 3,881 | 被限制的单位：3,825 条→`TUniteAuSolDescriptor`（1,008 个不同），56 条→`TUniteDescriptor`（15 个 `Building_FOB_*`：20835 ANZ / 20836 CAN / 20837 CHINE / 20839 DK / 20841 FR / 20845 JAP / 20846 NK / 20847 NOR / 20848 OTAN / 20849 POL / 20851 RFA / 20852 ROK / 20854 SWE / 20855 UK / 20856 Varsovie）。 |
| `NbUnitByLevel` | List | 3,881 | 各经验等级数量上限。3,879 个长度 5（猜 Rookie→Elite），2 个长度 4；236 种模式；详见下。 |
| `Transporter` | ObjectReference | 1,063 | → TUniteAuSolDescriptor；130 个不同。通常是该单位的运输车（如 `#115687 MOT.-SCHUTZEN` → `#19824 SPz BMP-1 P/c`；`#115688 RESERVESCHUTZEN` → `#19818 SPW-50PK`）。按 deck 项计 1,441 项带 Transporter，其中把运输单位也单列成 UL 项的仅 7 项——运输多半靠这里隐式带入。 |
| `SuperTransporter` | ObjectReference | 2 | → `#20290 Unit_Type_068_Yuqing`（唯一目标；2 条）。疑似重型/额外运输。 |

**`UnitLimitations` 本身统计（934 个填充 deck）**

- 边数 6,457 → 不同 `TLimitationPerUnit` 3,881（全库 3,881 全被用，无孤儿）；每 deck 长度 1–65、中位 5、均值 6.913、Q1=2、Q3=10。
- 长度分布：1:162，2:101，3:100，4:90，5:65，6:51，7:42，8:46，9:35，10:32，11:33，12:29，13:30，14:12，15:17，16:10，17:7，18:11，19:8，20:7，21:7，22:7，23:4，24:4，25:3，26:4，27:7，28:4，29:2，32:2，56:1，65:1。>30 的只有 4 个（56=`Deck_O1M3`，65=`Deck_O1M4`）。
- 共享（按 deck 计入边）：1:2,729，2:645，3:239，4:114，5:44，6:31，7:22，8:10，9:7，10:7，11:7，12:3，13:7，14:1，15:2，16:4，17:3，19:2，20:2，25:1，26:1。→ 1,152/3,881（29.7%）被 ≥2 个 deck 用。Top：`#117160` 26，`#115262` 25，`#117578` 20，`#117830` 20，`#115350` 19，`#115775` 19，`#115463` 17，`#117813` 17，`#117820` 17，`#117623` 16。
- 在多个 deck 出现次数最多的单位：`#20191` ZIL-130 CARGO 86 个 deck；`#20856` Building_FOB_Varsovie 73；`#20012` CHUGATA CARGO 64；`#20118` URAL-4320 63；`#19832` SX250 Cargo 58；`#20081` 54；`#18920` 49；`#20025` 48；`#19234` 48；`#20161` 44。
- **同一 deck 内同一 Descriptor 可多条**：48/934 个 deck 有（例如 #116597 有 4 个单位各 2 条；#116381 有 1 个 2 条）。这通常表示同一单位有不同经验档的限制行——别去重。
- 唯一重复对象：`Deck_Rok_Mot_9brig #118444` 的 UL 里 `#118426`（Unit_M8_ROK #19479）出现两次。

**`NbUnitByLevel` 分布**（3,881 条）

- 长度：5 项 3,879 条；4 项 2 条（`#116858 [0,0,8,0]` = Unit_Type_56_CHI ZZC-56 #20025，`Deck_CJ_CHI_HQ6`；`#117788 [0,24,0,0]` = Unit_NK_Riflemen BOCHONGSU #19560，`Deck_BP_NK_Inf53`）。
- 非零槽数：0 个 2 条；1 个 3,663；2 个 187；3 个 23；4 个 4；5 个 2。
- 逐槽非零计数：槽 0=946，槽 1=1,143，槽 2=1,420，槽 3=500，槽 4=123（槽 2 最常用；若五槽= Rookie→Elite，则 Hardened 档最多）。
- 236 种模式。Top 模式：`[0,0,4,0,0]` 280；`[0,0,8,0,0]` 247；`[4,0,0,0,0]` 223；`[0,8,0,0,0]` 218；`[0,4,0,0,0]` 216；`[8,0,0,0,0]` 168；`[0,0,6,0,0]` 151；`[0,6,0,0,0]` 149；`[0,0,12,0,0]` 134；`[0,0,2,0,0]` 124；`[0,12,0,0,0]` 103；`[0,2,0,0,0]` 96；`[12,0,0,0,0]` 91；`[0,0,0,4,0]` 90；`[6,0,0,0,0]` 84；`[2,0,0,0,0]` 68；`[0,0,0,8,0]` 65；`[0,0,16,0,0]` 57；`[0,0,24,0,0]` 47；`[16,0,0,0,0]` 45。
- 值域：0 15,271 次；4 926；8 777；2 472；6 445；12 398；1 183；16 178；24 121；3 111；32 72；20 70；10 68；5 56；18 44；40 26；28 24；36 21；30 18；14 17；48 16；60 12；7 10；72 8；80 6；22 6；**999 5**；其余小量。最大和 4,995。
- 异常：`#117202 [0,0,0,0,0]`（HACHI-NEE SHIKI CV #18919，Deck_JAP_HQ_HiroshimaBG）；`#118202 [0,0,0,0,0]`（Building_FOB_RFA #20851，Deck_SKW_RFA_Arm1）；`#121468 [999,999,999,999,999]`（Unit_PZRK_Strela_2 #19642，Deck_Allemagne_DEV_TestAuto，疑似 sentinel/DEV 测试）。
- 含义：schema/命名 → “各经验等级数量上限”；与 `TUniteAuSolDescriptor.MaxDeployableAmount` 的 5 槽 [Rookie..Elite] 结构一致。**精确槽位含义与是否“上限/初始”未实测**。

### 3.2 `BGTitleToken`

- LocalisationHash；914/936 填；54 不同；56 字节? no. 直接 `battlegroup.dic`。
- 801 个共用 `Jyske Division`（`3454128214291970`）；41 `75. Gds Tank Rgt.`（`3454265657770502`）；18 `1,/101st Air Assault`（`221064206004564107`）；4 `199th Light Brigade`（`3454128218821322`）；其余 50 个为唯一真名。**它不能用于判断国家或 deck identity**。
- 22 个缺省：9 个 `Deck_IA_*` + 13 个 TitleToken deck（`O1M1..4`、`Apprentissage_01..05`、`challenge_01`、`US_DEV_TestAuto`、`Allemagne_DEV_TestAuto`）。
- 例：`Deck_RDA_Arm_Panzerregiment21 #115683` → `221073002043322562` → `Panzer-Regiment 21`；`Deck_RDA_Mec_Panzergrandier9 #115739` → `3454265656926922` → `Motor-Schützen-Rgt. 9`；`Deck_CJ_CHI_Avia2 #116823` → `3454128214291970` → `Jyske Division`（占位）。
- 编辑：改对应语言 `battlegroup.dic` 的 TRAD 表；12 语种各一份。只改英文只影响英文。

### 3.3 `DescriptionToken`

- 与 BGTitleToken 成对、54↔54 一一对应、同样 914 填 / 22 缺。
- 801 = `This is a Danish mechanized battlegroup.`（`3453735224784386`），41 = `This is a Soviet armored battlegroup.`（`3453735229309446`），18 = `This is an American air assault battlegroup.`（`221039054676078731`），4 = `3453735229313738` 同句 American air assault；其余 50 唯一。
- 例：`Deck_RDA_Arm_Panzerregiment21` → `221039054621814978` → `This is an East-German armored battlegroup.`；`Deck_USA_Air_101airborne1 #116222` → `221039054676078731` → `This is an American air assault battlegroup.`。
- 同 `battlegroup.dic`；占位时描述也错（`Deck_CJ_UK_Avro_Vulcan` 的描述是 Soviet armored）。改国家定位/复制 deck 时一起改。

### 3.4 `TitleToken`

- LocalisationHash，13 个有值、13 不同；**在 `maps.dic`（不是 battlegroup.dic）**——这解释了它和 BGTitleToken 不共存。
- 值：`Deck_challenge_01 #121332` → `60308618367042` → `Challenge 01`；`Deck_Apprentissage_01..05 #121342/#121343/#121346/#121349/#121352` → `99684979724354..58` → `Tuto 1..5`；`Deck_US_DEV_TestAuto #121447` → `62489180365528` → `Start NATO Deck`；`Deck_Allemagne_DEV_TestAuto #121467` → `62489180549982` → `Start Pact Deck`；`Deck_O1M1..O1M4 #121357/#121368/#121383/#121403/#121435` → `419808747316056214/278/342/406/470` → **未解**（全 4,230 个 .dic 无此 hash）。
- 13 个 TitleToken deck = TWargameDecks 直接引用的 13 个；其中 5 个 O1M 还带 EndOfMissionRules（#121367/#121382/#121402/#121434/#121446）。
- 它不像 BGTitleToken 那样有大面积占位；但 O1M 的 5 个 token 未解，UI 上显示什么未知。

### 3.5 `EndOfMissionRules`

`ObjectReference → TWargameDeckEndOfMissionRules`（5/936，5 个不同对象，入边各 1）。目标类只有 2 个字段：

- `TransportsNotToSave`：`List<ObjectReference→TUniteAuSolDescriptor>`，5 个对象分别为 1/2/6/6/6 项（合计 21 条）。
- `ComboToRebuild`：MapList 单位→单位，pair 数 2/3/9/9/9（合计 32 对；按 key+value 端点算 64 条 unit 引用）。示例：`JAGER #19164 → M113A1G #19356`、`HEIMATSCHUTZEN #19087 → #19356`、`GREEN JACKET #19070 → FV603 SARACEN #19018`、`PANZERGRENADIERE #19653 → MARDER 1 #19521`、`FERNSPAHER #19027 → Dornier 205 #20366`、`PARATROOPERS #19661 → Lynx AH1 #20400`、`SAS #19788 → #20400`。
- 5 个 owner：`Deck_O1M1 #121357→#121367`；`O1M2a #121368→#121382`；`O1M2b #121383→#121402`；`O1M3 #121403→#121434`；`O1M4 #121435→#121446`。
- `#121402`、`#121434`、`#121446` 的 **内容完全相同**（TransportsNotToSave 6 项、ComboToRebuild 9 对），但对象不同。三者的 ComboToRebuild 里 key `#19070` 都出现两次（→#19018）。
- 解释：任务结束规则（战后存续）——哪些运输不保存、哪些单位组合重建。`O1M1 → O1M2a → O1M2b → O1M3 → O1M4` 的规则逐渐增加，像教程/战役任务链的叠加。未实测。
- 编辑：库中只有这 5 个对象；要改先 clone；`TransportsNotToSave`/`ComboToRebuild` 里的都是 `TUniteAuSolDescriptor` 引用。

## 4. 引用关系

### 4.1 出边（本类 → 别类）

| 属性 | 条数 | 目标 | 去重 |
|---|---:|---|---:|
| `UnitLimitations` | 6,457 | `TLimitationPerUnit` | 3,881（全库该 3,881 全被用） |
| `EndOfMissionRules` | 5 | `TWargameDeckEndOfMissionRules` | 5（全库 5 个全被用） |
| **合计 ObjectReference** | **6,462** | | |
| （EXPR/TOPO，不是 ObjectReference） | 936 | 导出路径 `$/GFX/Everything/Deck_<name>`；936 个 top 根 | 936 |

间接：`TLimitationPerUnit.Descriptor` 3,825→`TUniteAuSolDescriptor`（1,008 个）+ 56→`TUniteDescriptor`（15 个 FOB）；`TLimitationPerUnit.Transporter` 1,063→130 个 `TUniteAuSolDescriptor`；`SuperTransporter` 2→`#20290 Unit_Type_068_Yuqing`。`TWargameDeckEndOfMissionRules` 再→`TUniteAuSolDescriptor`（ComboToRebuild 32 对、TransportsNotToSave 21）。**本类没有直接指向 unit / ammunition / TDeckConstraints 的边**；要读它包含的单位必须沿 UL→TLimitationPerUnit.Descriptor 两跳。

### 4.2 入边（全库 126,019 对象递归扫描，含 List / MapList / Map）

| 源 | 条数 | 说明 |
|---|---:|---|
| `TWargameDecks.DefaultDeckByNation`（单例 #121471） | 2 | Map{Int32 0→`Deck_US_DEV_TestAuto` #121447; Int32 1→`Deck_Allemagne_DEV_TestAuto` #121467}。key 是 `TWargameNationalite::Type`（RTTI 的 `TFastHashMap<TWargameNationalite::Type, refptr<TWargameNationDeck>>`）。这两个是 DEV 默认牌组（Title `Start NATO Deck` / `Start Pact Deck`）。 |
| `TWargameDecks.DecksByMission`（同一 #121471） | 12 | T_HASH（16 字节）键→11 个不同 deck：`Deck_O1M1 #121357`、`Deck_O1M2a #121368`、`Deck_O1M2b #121383`、`Deck_O1M3 #121403`、`Deck_O1M4 #121435`、`Deck_Apprentissage_01..05 #121342/#121343/#121346/#121349/#121352`、`Deck_challenge_01 #121332`（**两个不同 GUID 键都指它**）。RTTI：`TFastHashMap<TGUID, refptr<TWargameNationDeck>>`。 |
| **合计** | **14** | 13 个不同 deck（challenge_01 被引用 2 次）。**唯一源类 = TWargameDecks**。 |

**没有任何其它 NDF 类引用本类**：全库 recursion 扫描（对象所有属性值，List/MapList/Map 内含的 ObjectReference）只有上面 2 个“类+属性”对；`TDeckConstraints` / `TShowRoom*` / `TShowRoomNdfDeck*` / `TShowRoomDeckSerializer` / `TShowRoomDeckRuleManager` 均无入边。也**没有**名为 `TWargameNationDeckDescriptor` 的类（375 类逐一核对）。

### 4.3 按名字引用：战役场景 NDF 与 `.xyz` 脚本（不是 ObjectReference）

**场景 NDF**（`campdyn_*/ndfscripting.ndfbin`，通过 GameData 读、`ndf.Ndf(data)` 只读内存解析）：

- 6 个战役场景文件里有 `Deck_*` 名字：`2nd_korean_war` 196 个、`climbnarodnaia` 132、`crown_jewel` 66、`debug` 62、`proto1` 152、`pusan_pocket` 86；合计 **694 次 / 685 个不同名**。
- 这 685 个名字 **100% 命中**本类 936 个导出名（无生造/过期名）。
- 显式关联字段：`TBattleGroupUnitListWargameModuleDescriptor.Deck`（`TransTableReference`）有 **328 次以 `Deck_` 开头的值 / 325 个不同名**（全部在 685 集合内；该字段另有 302 个不同非 Deck 值如 FX/模型/贴图 token——该字段像通用“字符串 id”，不全是 deck）。
- 其余 `Deck_*` 串出现于：`TDepictionDescriptor.MeshDescriptor` 1,250、`TBattleGroupDescriptionModuleDescriptor.TextureIconInfo` 122、`TDepictionTemplate.Selector` 59、`TTypeUnitModuleDescriptor.TagSet` 43、`TDynamicCampaignProducerModuleDescriptor.DivisionTexture` 28 等（部分可能只是共用 TRAN 名字表的贴图/模型键，不宜都当 deck 引用，见 open questions）。
- `campdyn_debug` 的 ndfscripting 引用了 49/50 个唯一真名标题的 deck；五个主战役文件则各自只覆盖本战役前缀族（SKW/CN/CJ/BvD/BP）与少量其它（例如 proto1 还含 URSS/CHI/NK；见 §2.2）。

**`.xyz` 战役脚本**（26 个；`core/xyz_script`+`xyz_dis` 读）：

- 10 个脚本（5 战役 × 2 个 python 目录）出现 `BattleGroupName`：`DynamicCampaignUnlockPurchasableBattleGroup` 338 次、`DynamicCampaignLockPurchasableBattleGroup` 54 次；合 **392 次 / 150 个不同字符串**（`docs/SCRIPT_DSL.md` 汇总同数）。
- 与 `Deck_` + name 匹配：**83 个 deck / 234 次**；**67 个名字无 deck**（如 `Crown_ANZ_Art1`、`CN_URSS_HELI12` 等，很多是旧 `Crown_*` 前缀或改名遗留）。
- 每个脚本的 prefix 很纯：campdyn_2nd_korean_war→SKW 83；campdyn_climbnarodnaia→CN 48；campdyn_crown_jewel→Crown 15；campdyn_proto1→BvD 36；campdyn_pusan_pocket→BP 14。**Crown_* 这 15 个值与现存的 `Deck_CJ_*` 全不匹配**——脚本比数据旧或改名。

**三路并集 vs 未覆盖**：

| 来源 | 不同 deck | 备注 |
|---|---:|---|
| 场景 NDF `Deck_*` 名 | 685 | 见上 |
| NDF ObjectReference（TWargameDecks） | 13 | 全都不在场景 685 里 |
| `.xyz` BattleGroupName 独有 | 3 | `Deck_SKW_FR_Mar1_TR`、`Deck_SKW_USA_Mar2_TR`、`Deck_SKW_USA_Mar3_TR` |
| **并集** | **701 / 936** | |
| **无任何静态引用** | **235** | NK 40、JAP 37、USA 34、CHI 31、URSS 18、CN 14、Rok 12、SKW 11、IA 9、ROK 9、ANZ 8、CJ 6、BvD 4、CZ 1、BP 1 |

> 235 个“没查到静态引用”不等于死数据：可能被存档/动态战役/配置引用，也未扫全部 `.dat` 解压内容。别据此删 deck。

### 4.4 与 `TDeckConstraints`、`TShowRoom*` 的关系（重要：没有关系）

- `TDeckConstraints`：**672** 个实例，字段 `Category`（672/672）、`UnitType`（672/672）、`Country`（449）、`Coalition`（223）。全库只有 `TShowRoomDeckRuleManager.ValidCombinations`（单例 #121517 的 `List[672]`）引用它（672 条，无其它入边）。它是**玩家在军械库自建牌组**的“国家/联盟 × 特化（7+all） × 年代（3+all）”合法性组合表（docs/NDF_DATA_GRAMMAR.md §4.6）。**不引用、也不约束 TWargameNationDeck**；本类的 deck 都没有 UnitType/Category/ActivationPoints 字段。
- 同理：`TShowRoomDeckRuleManager #121517`（`DefaultActivationPoints` 45、`DefaultCostMatrix`、`DefaultSlotMatrix`、`ModifiersForCountry/Coalition/Alliance/UnitType/UnitCategory`、`ValidCombinations`）和 45 个 `TDeckRulesModifier` 是**玩家牌组**的激活点/卡位/特化加成；`TShowRoomDeckSerializer #122358` 是 `OtanUnitIds` 1499 / `PactUnitIds` 982 的 id 名单；`TShowRoomNdfDeck` 6 个是示例牌组（`UnitPacks`→`TShowRoomNdfDeckPack` 160）。它们**都不指向**本类。
- **唯一共享的是 hash 词汇**：UnitType token（如 `976660035166` Motorized、`4000399303472732` Armored、`976660060122` Support、`4000399501350027` Mechanized、`62506242455587` Marine、`62506242979595` Airborne、`62506243794138` Naval、`4000379085411852` All）与年代 hash（`62505953911361` 1980 and less、`62505953911366` 1981–1985、`62505953911425` 1990）在两套系统里都出现，但本类自己不存；单位的 `TTypeUnitModuleDescriptor.Filters[2]/[3]` 与 `UnitTypeTokens` 才是它们出现的地方。`TDeckAttributes #121331`（MapFactionToCountry/MapFactionToCoalition/MapCoalitionToCountry/UnitTypeList/UnitCategoryList/MapUnitCategoryToDate）也是共用字典，无对象边。
- 想改预置战斗群单位数量：改 `TLimitationPerUnit.NbUnitByLevel`（先看共享→clone）；改 `TDeckConstraints` 或 `TDeckRulesModifier` 不会改这里的预置战斗群。

### 4.5 EXE / Profile（不是 NDF）

- `TWargameNationDeck@IA@Eugen` RTTI；`TProperty<TFastHashMap<TWargameNationalite::Type, refptr<TWargameNationDeck>>>`（与 DefaultDeckByNation 对应）；`TProperty<TFastHashMap<TGUID, refptr<TWargameNationDeck>>>`（与 DecksByMission 对应）。
- `TWargameNationDeckExportNDF@ProfileWargame` 的属性 `DeckUnitList`（在 22961700 一带），`TWargamePlayerShowRoomDecks` 的 `MissionDeckList`/`CustomDeckList`/`CustomDeckIndex`/`FavouritePreMadeDeckIndex`——profile 保存层有 deck 导出/导入概念（`TWargameNationDeckExportNDF` 可能对应“把军械库牌组导成战斗群”）。本轮未深挖其字段语义。
- 报错文本（23016204 起）：把字符串传给按名查找 deck 的代码时，若对不上已知 deck，会提示：要传的是 **类型为 TWargameNationDeck 的 NDF 对象名（不是 deck 名）**，且该 NDF 对象必须 **EXPORT**；例如 `export Deck_IA_Skirmish_OTAN is TWargameNationDeck(...)`。并说明若传的是军械库导出的 deck，可能因 deck 非法（单位/组合无效、无 UC 等）——说明运行期确有按 export 名查 TWargameNationDeck 的路径。

## 5. 典型样本

### 5.1 `Deck_RDA_Arm_Panzerregiment21 #115683`（RDA 样本；26 条 UL，无 T-34）

`_ShortDatabaseName` 不存在；导出名 `$/GFX/Everything/Deck_RDA_Arm_Panzerregiment21`；`BGTitleToken 221073002043322562 → Panzer-Regiment 21`；`DescriptionToken 221039054621814978 → This is an East-German armored battlegroup.`；无 `TitleToken`、无 `EndOfMissionRules`；**26 条** `UnitLimitations`。它被 `campdyn_debug/ndfscripting.ndfbin` 的 `Deck_*` 名引用（不在主战役 5 个中）。

| # | UL 项 # | 单位 id / ClassNameForDebug / 显示名 | NbUnitByLevel | Transporter |
|---:|---:|---|---|---|
| 1 | 115262 | 20856 `Building_FOB_Varsovie` | [4,0,0,0,0] | —（此对象共 25 个 deck 共用） |
| 2 | 115684 | 19819 `Unit_SPW_50PU` / SPW-50PU | [0,0,0,0,8] | — |
| 3 | 115685 | 18914 `Unit_CMD_T72_RDA` / FUPz T-72(K1) | [0,0,0,0,8] | — |
| 4 | 115686 | 19980 `Unit_T813` / T813 KOLOS | [16,0,0,0,0] | — |
| 5 | 115687 | 19841 `Unit_Schutzen` / MOT.-SCHUTZEN | [0,0,24,0,0] | 19824 SPz BMP-1 P/c |
| 6 | 115688 | 19750 `Unit_Reserveschutzen` / RESERVESCHUTZEN | [12,0,0,0,0] | 19818 SPW-50PK |
| 7 | 115689 | 19039 `Unit_FlaRak_Strela2` / Fla-Kom STRELA-2 | [8,0,0,0,0] | 19818 SPW-50PK |
| 8 | 115690 | 19613 `Unit_PALR_Fagot` / PALR FAGOT | [4,0,0,0,0] | 19818 SPW-50PK |
| 9 | 115691 | 19669 `Unit_Pionier` / STURMPIONIER | [4,0,0,0,0] | 19818 SPW-50PK |
| 10 | 115692 | 19059 `Unit_GWSFL_120mm_Tundscha` / GW-SFL TUNDSCHA | [4,0,0,0,0] | — |
| 11 | 115693 | 19794 `Unit_SFL_Hb_2S1` / SFL-Hb 2S1 | [4,0,0,0,0] | — |
| 12 | 115694 | 19795 `Unit_SFL_Hb_2S3` / SFL-Hb 2S3 | [4,0,0,0,0] | — |
| 13 | 115695 | 19043 `Unit_FlakPz_Shilka` / Fla-SFL 23/4W1 | [6,0,0,0,0] | — |
| 14 | 115696 | 19040 `Unit_FlaRak_Strela_1` / Fla-Kom STRELA-1 | [2,0,0,0,0] | — |
| 15 | 115697 | 20256 `Unit_rda_2K12_Kub` / Fla-Kom KUB-M | [4,0,0,0,0] | — |
| 16 | 115698 | 19225 `Unit_Kpz_T72M` / KPz T-72M | [0,0,64,0,0] | — |
| 17 | 115699 | 19221 `Unit_Kpz_T55AM1B` / KPz T-55AM1PB | [0,32,0,0,0] | — |
| 18 | 115700 | 19813 `Unit_SPW_40P2` / SPW-40P2 | [6,0,0,0,0] | — |
| 19 | 115701 | 18734 `Unit_AufklFz_UAZ_KPV` / AufklFz UAZ KPV | [6,0,0,0,0] | — |
| 20 | 115702 | 19809 `Unit_SPPZ_PT76B` / SchwPz PT-76B | [4,0,0,0,0] | — |
| 21 | 115703 | 20430 `Unit_MI2_LSK` | [2,0,0,0,0] | — |
| 22 | 115704 | 19023 `Unit_Fallschirmjager` / FJB-40 | [0,0,8,0,0] | 20466 MI-8TV LSK |
| 23 | 115705 | 20390 `Unit_KHS_MI_8TVK` | [4,0,0,0,0] | — |
| 24 | 115706 | 20736 `Unit_Mig23MF_RDA` | [0,2,1,0,0] | — |
| 25 | 115707 | 20722 `Unit_Mig17PF_Fresco` | [0,3,2,0,0] | — |
| 26 | 115708 | 20735 `Unit_Mig23BN_RDA` | [0,4,0,0,0] | — |

> 注意第 5–9 项的 Transporter 单元（19824 / 19818 / 20466）**没有**单独出现在这 26 条 UL 中；运输靠 `Transporter` 隐式带入。该 deck 首项是 FOB（共享 `#115262`）；没有 T-34。RDA 其它 3 个 deck 同族：`Deck_RDA_Arm_Panzerregiment22 #115709`（26）、`Deck_RDA_Mar_Marineinfanterie28 #115716`（28）、`Deck_RDA_Mec_Panzergrandier9 #115739`（26）；四者的首项都引用 `#115262` FOB、`#115684` SPW-50PU、`#115685` FUPz T-72(K1)。

### 5.2 其它样本（一句话）

| 导出名 | id | BG 标题（→ dic） | UL 数 | 备注 |
|---|---:|---|---:|---|
| `Deck_USA_Air_101airborne1` | 116222 | `1,/101st Air Assault` | 20 | `T-34? no`；#115436 起列表；rd_mod FPV 用它；campdyn_debug 引用 |
| `Deck_CJ_CHI_Avia2` | 116823 | `Jyske Division`（占位） | 1 | 唯一行 `#116824 → Unit_J7C_CHI #20690 [0,0,8,0,0]`；rd_mod 往它 UL 加 J20/KJ2000；campdyn_crown_jewel 引用 |
| `Deck_CJ_CHI_XianH6C` | 116924 | `Jyske Division` | **无 UL** | 无 Title/EOM；campdyn_crown_jewel 引用 |
| `Deck_CJ_UK_Avro_Vulcan` | 118625 | `75. Gds Tank Rgt.`（占位） | **无 UL** | desc 是 Soviet armored（占位）；无 Title/EOM |
| `Deck_IA_Skirmish_OTAN` | 115435 | 无 | 24 | 仅 UL（EXE 帮助文本举的例子）；首项 `#115436 Building_FOB_OTAN #20848`；`Deck_IA_Aero_PACT` 等共 9 个 |
| `Deck_O1M1` | 121357 | TitleToken 未解 | 9 | EOM `#121367`；`DecksByMission` 之一；列表从 Building_FOB_OTAN 起，含 MD JUPITER、Leopard 1A1–A4 等 |
| `Deck_US_DEV_TestAuto` | 121447 | Title `Start NATO Deck`（maps.dic） | 20 | `DefaultDeckByNation[0]`；`DecksByMission` 之外 |
| `Deck_Allemagne_DEV_TestAuto` | 121467 | Title `Start Pact Deck` | 3 | `DefaultDeckByNation[1]`；`#121468 [999×5]`（Unit_PZRK_Strela_2）；`#121469/121470` |
| `Deck_challenge_01` | 121332 | Title `Challenge 01` | 21 | `DecksByMission` 两个 GUID 都指它 |
| `Deck_Apprentissage_01..05` | 121342 / 121343 / 121346 / 121349 / 121352 | Title `Tuto 1..5` | 1 / 3 / 4 / 5 / 5 | `DecksByMission`；除 01 外没有 EOM |

### 5.3 T-34 核对（为什么不能用 T-34 #19914 当 UL 成员）

`Unit_T34_85M #19914` 是 `TUniteAuSolDescriptor`（RDA，KPz T-34/85M，25 条 Modules），**在 936 个 deck 的 6,457 条 UL 里出现 0 次**。T-34 家族全库只出现 3 次：

| UL 项 | 目标单位 | ClassNameForDebug / Alias | NbUnitByLevel | 所在 deck |
|---:|---:|---|---|---|
| 117574 | 19992 | `Unit_T_34_NK` / T-34 | [0,28,0,0,0] | `Deck_BvD_NK_ARM14` |
| 117929 | 19992 | `Unit_T_34_NK` / T-34 | [0,0,0,24,0] | `Deck_NK_Arm_93AR` |
| 118822 | 19993 | `Unit_T_34_URSS` / T-34/85 Obr. 1969 | [0,32,0,0,0] | `Deck_BvD_URSS_ARM10` |

`Unit_T34_85M1 #19915` 与 `Unit_T34B #19913` 同样 0 条。**所以“T-34 的 RDA”在 deck 层不成立**：RDA T-34/85M 只出现在军械库/玩家牌组；RDA 的预置战斗群样本请用 §5.1 的 `Deck_RDA_Arm_Panzerregiment21`（不含 T-34）。如果要在战役里给 RDA 加 T-34，需要自己往某个 deck 的 UL 追加一条 `TLimitationPerUnit`（参考 §7）。

### 5.4 异常样本（全部在 §3.1）

`#121468 [999,999,999,999,999]`（Deck_Allemagne_DEV_TestAuto）；两条 4 元数组 `#116858` / `#117788`；两条全 0 `#117202` / `#118202`；`Deck_Rok_Mot_9brig` 的重复 `#118426`；EOM 的重复 key `#19070→#19018`（#121402/#121434/#121446）。

## 6. TLimitationPerUnit 与 TDeckConstraints（两个相关名字的边界）

### 6.1 TLimitationPerUnit（不是本类，但必须经它）

- 3,881 个对象，4 个字段：`Descriptor`（3,881/3,881）、`NbUnitByLevel`（3,881/3,881）、`Transporter`（1,063/3,881）、`SuperTransporter`（2/3,881）。**入边只有 `TWargameNationDeck.UnitLimitations` 6,457 条**（全库唯一源类/属性）。
- 共享是常态：2,729 个（70.3%）只属于 1 个 deck；1,152 个（29.7%）被多个 deck 共用；最高 26 个。改任何一行前先看入边。
- `Descriptor` 主要是 `TUniteAuSolDescriptor`，但 56 条是 `TUniteDescriptor` 的 15 个 FOB；FOB 不是 AuSol，别混。`Transporter`/`SuperTransporter` 都是 `TUniteAuSolDescriptor`（130 个 / 1 个不同）。
- 运输大多不单列成 UL 项：1,441 个带 `Transporter` 的 deck-项里，只有 7 个把运输单位本身也列在 UL；这说明 `Transporter` 是“绑定运输”的定义处（与 SomethingAwful 论坛的说法一致）。`SuperTransporter` 2 条都指 `#20290 Unit_Type_068_Yuqing`。
- 字段来源：schema_reference（properties 已给出 used/total）；统计由本轮重算一致；语义「各经验等级数量上限」来自 schema 的策划命名/注释，未见运行时验证。

### 6.2 TDeckConstraints（不相关）

- **672** 个实例：`Category` / `UnitType` 全填（672），`Country` 449，`Coalition` 223；`TShowRoomDeckRuleManager.ValidCombinations` 单例 #121517 的 `List[672]` 引用全部 672 个（唯一入边）。含义：玩家自建牌组可选的“国家/联盟 × 特化（7 个 UnitType token + all=4000379085411852） × 年代（3 个 + all；如 1980 and less、1981 to 1985）”。
- **和本类的对象关系：零。** 全库 ObjectReference 扫描：没有 `TDeckConstraints`→`TWargameNationDeck` 或反向的边；本类没有引用任何 TDeckConstraints。`TDeckConstraints` 也没有被本类任何字段（只有 5 个声明属性）。
- 为什么容易混：两者都在 `everything.ndfbin` 的 Deck* 类群，且以 hash 词汇表达 UnitType/年代。记住：**TWargameNationDeck = 预置战斗群的单位清单/数量；TDeckConstraints = 玩家牌组编辑器的合法性组合表**。要改预置战斗群 → `TLimitationPerUnit`；要改玩家牌组规则 → `TShowRoomDeckRuleManager` / `TDeckRulesModifier` / `TDeckConstraints`。
- 更多玩家组牌规则（激活点、卡位、修正）见 `WGRD-Mod-Toolkit .../parameters/decks.md` 与 `rd_mod .../DECK_AND_FACTIONS.md`；都是 TShowRoomDeckRuleManager/TDeckRulesModifier 层，不是本类。

### 6.3 其他“Deck”类（都无关）

`TShowRoomNdfDeck`（6，示例牌组：NameToken/ConstraintUnitType/ConstraintCategory/UnitPacks→160 TShowRoomNdfDeckPack）、`TShowRoomDeckSerializer`（OtanUnitIds 1,499 / PactUnitIds 982）、`TShowRoomDeckRuleManager`、`TDeckRulesModifier`（45）、`TDeckAttributes`、`TUIWargameDeckConstraintManager`。全库扫描无任何一条指向 `TWargameNationDeck` 的 ObjectReference（只有 TWargameDecks）。

## 7. 怎么用 / 怎么改（配方）

**A. 改某个预置战斗群的单位数量**

1. 在对象页打开目标 deck（按 `$/GFX/Everything/Deck_<name>`；例如 `Deck_RDA_Arm_Panzerregiment21 #115683`）。
2. 展开某条 `UnitLimitations` → `TLimitationPerUnit`，读 `Descriptor` 的别名确认目标单位；读 `NbUnitByLevel`（5 槽）。
3. 查这个 `TLimitationPerUnit` 的入边（`TLimitationPerUnit` 无 DescriptorId；用全库对象引用扫描/工具）。若入边 >1（共享），**clone** 它（新对象 id）→ 只改 clone 的 `NbUnitByLevel` → 把本 deck 的 UL 项改指 clone；若该限制行只此 deck 用，可原地改。
4. 不要改其它 deck 同样引用的对象；改完核对 deck 的 UL 长度、无 null。
5. 运行时验证（NATIONDECK-T1）：进对应战役（campdyn_debug 或该 family 的 campaign），看可用单位/经验档数量。

**B. 给某个 deck 加一个单位**

1. 选一条已有的 `TLimitationPerUnit` 作模板（最好 Descriptor 同单位、同运输），clone 成新对象（新 id）。
2. 改 `Descriptor` → 目标单位（`TUniteAuSolDescriptor`；FOB 才用 `TUniteDescriptor`），`NbUnitByLevel` 写 5 槽（一般只一档非零，如 `[0,0,4,0,0]`），需要时写 `Transporter`（→运输单位）与 `SuperTransporter`。
3. 把新对象 id append 进 deck 的 `UnitLimitations` List。可复用现成对象（社区 Google Docs 做法：add a new row → 选 TLimitationPerUnit 实例，如 112350），但复用共享对象会同时影响其它 deck。
4. 若该单位在原版里已有另一条限制（同 deck 多档），先保留再追加，不要替换。rd_mod 的 `@membership ... "TWargameNationDeck" "UnitLimitations" n` 就是这个操作的可参考 recipe（`XJU9_J20_CHI.unit.wsd:7`）。
5. 若该 deck 没有被任何战役/场景引用（例如 235 个未覆盖的之一），加了也可能看不见——优先选有引用的 deck（如 `Deck_CJ_CHI_Avia2`、`Deck_USA_Air_101airborne1`）。运行时验证 NATIONDECK-T3。

**C. 删单位 / 清空**

- 从本 deck 的 `UnitLimitations` 移除该项即可；**不要**删仍被别的 deck 引用的 `TLimitationPerUnit`（3,881 个里 1,152 个共享）。
- 不要因为“两个 deck 有同样的列表”而删共享对象：确实有 28 组完整 UL 列表完全相同的 deck（如 `Deck_CHI_AVIA_Standard` / `Deck_CHI_Avia_19AR`），它们共享同一批限制行是设计/复制结果。
- 两个无 UL 的 deck（`Deck_CJ_CHI_XianH6C`、`Deck_CJ_UK_Avro_Vulcan`）目前不能靠“UL 为空”玩；是否另有来源未明。

**D. 改 BG 标题 / 描述（战役战斗群显示）**

1. 找 BGTitleToken/DescriptionToken 的值 → 在 `pc/localisation/<lang>/localisation/battlegroup.dic` 的 TRAD 表里改文本/加 hash（本轮 US 等 12 语言索引均能解）。
2. 只改英文就只影响英文；要全局一致需 12 语言。
3. 不要用占位 token 作新 deck 的标题；801 个 deck 的 `Jyske Division` 是明显占位。改标题不动单位/引用；运行时验证 NATIONDECK-T4。
4. `TitleToken` 是另一套：只有 13 个 deck 用 → `maps.dic`（教程/挑战/任务/DEV）。不要把它当 BG 标题改。

**E. 改 EndOfMissionRules**

- 只 O1M1..4 有；目标 `TWargameDeckEndOfMissionRules` 只有 5 个。clone 规则对象后改 `TransportsNotToSave`（单位列表）与 `ComboToRebuild`（单位→单位 MapList，32 对/64 端点）；再把 deck 的 `EndOfMissionRules` 指向 clone。别原地改共享（虽然本类 5 个对象各自只被 1 个 deck 用，内容相同的 #121402/#121434/#121446 仍是不同对象）。运行时验证 NATIONDECK-T6。

**F. 克隆 / 新建 / 改名一个 deck**

1. 克隆 `TWargameNationDeck` 对象 → 新对象 id；**没有 DescriptorId 要换**。
2. 新导出名（EXPR）`$/GFX/Everything/Deck_<new>`；把新对象放进 TOPO；若不新加 EXPR，引擎按名找不到（EXE 帮助明确对象必须 EXPORT）。
3. 用 `Deck_<new>` 字符串把场景层字段（`TBattleGroupUnitListWargameModuleDescriptor.Deck` 等）或 `.xyz` 的 `BattleGroupName`（加 `Deck_` 前缀匹配）接到新名；否则只是孤立的导出对象。
4. 改旧名同理：同时改 EXPR 与所有场景字符串（全量 grep `Deck_<old>`）；EXE 的帮助文本说明 deck 是按 NDF 对象名查找的。
5. 社区 TK3600 说 BGManager「不能新建也不能删 battle group」；NDF 数据层能否仅靠克隆+导出+场景名成功，未测（NATIONDECK-T8）。谨慎：先备份/独立层。
6. 若要让新 deck 成为默认/任务牌组，可考虑 `TWargameDecks.DefaultDeckByNation`/`DecksByMission`（#121471），但其键有语义（国家型 / TGUID），不要乱填。也可只做 scene reference。

**G. 不要在错的层改**

- 想改“预置战斗群里某单位上限” → `TLimitationPerUnit.NbUnitByLevel`（不是 `TUniteAuSolDescriptor.MaxDeployableAmount`，后者是玩家军械库每卡数量；不是 `TDeckConstraints`）。
- 想改“玩家能不能用某国×特化×年代” → `TDeckConstraints` / `TShowRoomDeckRuleManager`，不是本类。
- 想改“军械库显示名/价格/标签” → `TUniteAuSolDescriptor` 的 NameInMenuToken / ProductionPrice / UnitTypeTokens 等，不是本类。

## 8. 坑（19 条）

1. **没有名字字段**：936 个 `TWargameNationDeck` 没有 `ClassNameForDebug`/`_ShortDatabaseName`/`DescriptorId`；对象页/工具必须从 EXPR 路径取 `Deck_<name>`。改导出名 = 改身份。
2. **先看共享再改 UL 行**：1,152/3,881 行被 ≥2 个 deck 用（最高 26）。改共享的 `NbUnitByLevel` 会改一片。
3. **同一 deck 同单位可有多条**：48/934 个 deck 如此（如 #116597 有 4 个各 2 条）。不要按 Descriptor 去重；不要合并。
4. **BGTitleToken 大面积占位**：801/914 是 `Jyske Division`/Danish mech；41 是 `75. Gds Tank Rgt.`；18 是 `1,/101st Air Assault`；4 是 `199th Light Brigade`。不能用来认国家/联想单位。
5. **TitleToken ≠ BGTitleToken**：前者在 `maps.dic`，13 个（教程/挑战/O1M/DEV）；后者在 `battlegroup.dic`，914 个。13 个 TitleToken deck 都没有 BGTitle；不要合并。
6. **O1M 的 5 个 TitleToken 未解**：全 4,230 个 .dic 没有；别写不存在的中文；UI 显示未知（可能为空/硬编码）。
7. **2 个 deck 无 UL**（`Deck_CJ_CHI_XianH6C`、`Deck_CJ_UK_Avro_Vulcan`）：不要当空列表，不要“补个默认”。
8. **Descriptor 可以是 FOB**：56 条→15 个 `TUniteDescriptor` 的 `Building_FOB_*`；其它 3,825 条是 `TUniteAuSolDescriptor`。两者别互换。
9. **TLimitationPerUnit 无 DescriptorId**：clone 需要真的新对象 id；没有“稳定 GUID”可用；不要直接复制引用当副本。
10. **NbUnitByLevel 不规整**：2 条长度 4；2 条全 0；1 条 999×5（DEV）；值域含 0/1/2/3/4/5/6/7/8/9/…/999。不要强制校验长度 5 或 >0；解释按经验档位但未实测。
11. **重复项/重复 key**：`Deck_Rok_Mot_9brig #118444` 的 `#118426` 出现两次；EOM 的 `#121402/#121434/#121446` 的 `ComboToRebuild` 里 key `#19070` 重复（→#19018）。可能是数据 bug/遗留，不要照抄成模板。
12. **EOM 是 O1M 专属的战后规则**：只有 5 个对象（#121367/#121382/#121402/#121434/#121446）；#121402/#121434/#121446 内容相同却是不同对象。不是通用字段；也不要挂到别 deck 当通用“任务结束”。
13. **TDeckConstraints / TShowRoom* 与这里无关**：672 条 TDeckConstraints 只被 TShowRoomDeckRuleManager.ValidCombinations 引用；改它不改预置战斗群单位。
14. **引用既有 ObjectReference 又有名字字符串**：TWargameDecks 是对象引用；场景 NDF 的 `Deck_*` 与 .xyz `BattleGroupName` 是字符串。改名要全部同步；只改 everything 的 EXPR 会断场景。
15. **235 个 deck 无静态引用**：不代表废弃，别乱删；可能被运行时/存档/未扫文件使用。要改优先选有引用的 deck（如 `Deck_CJ_CHI_Avia2`、`Deck_USA_Air_101airborne1`）。
16. **T-34/85M RDA #19914 不在任何 UL**；T-34 家族只有 NK/URSS 3 条（§5.3）。别以为 RDA T-34 在 RDA 预置战斗群里。
17. **场景层的其它 Deck_* 字符串**（TDepictionDescriptor.MeshDescriptor 等）可能不是 deck 引用；不要把 6 个文件里的 685 个都算成“直接消费者”。显式字段是 `TBattleGroupUnitListWargameModuleDescriptor.Deck`（328 次/325 个不同名）。
18. **`.xyz` 有 67 个 BattleGroupName 对不上**（旧 `Crown_*` 等）；不要按旧名去找 deck；场景层的 CJ 名是 `Deck_CJ_*`。
19. **BGManager 说不能新增/删除 battle group**：在 NDF/场景名字都做对之前，别承诺新 deck 可用。克隆现有 deck + 复用导出名/场景引用更稳。

## 9. 实验规格（tests，全部 not_run）

| id | 实验 | 预期/结果 |
|---|---|---|
| NATIONDECK-T1 | **NbUnitByLevel 槽位**：clone `#115698`（KPz T-72M，[0,0,64,0,0]；先查共享）→A 只改槽2=4；B 只改槽0=4；进对应战役看可用数量/经验档。 | 未执行。五槽大概 Rookie→Elite；确认各槽语义与上限/初始。 |
| NATIONDECK-T2 | **共享**：原地改 `#115262`（FOB_Varsovie，25 deck 共用）[4,0,0,0,0]→[1,…]；对照 clone 后只改该 deck 的引用。 | 未执行。原地改会让 25 个 deck 一起变（证明必须先 clone）。 |
| NATIONDECK-T3 | **给 deck 加单位**：clone 一条 TLimitationPerUnit → Descriptor 换目标、Nb=[0,0,4,0,0]、可选 Transporter → append 到有场景引用的 deck（如 `Deck_USA_Air_101airborne1 #116222`、`Deck_CJ_CHI_Avia2 #116823`）的 UL；看是否出现在单位列表并可部署。可顺手再在 `Deck_IA_Skirmish_OTAN` 试确认 AI 牌组。 | 未执行。若生效=只需 UL 追加；不生效 → 另有白名单（场景/其他表）。 |
| NATIONDECK-T4 | **BGTitleToken/DescriptionToken 显示位置**：把 `Deck_RDA_Arm_Panzerregiment21` 的 BG→`Jyske Division`、Desc→Danish；或在 battlegroup.dic 新建 hash；进 Army General/战斗群 UI 看标题描述变否。 | 未执行。若不变，则 UI 读场景层 `TBattleGroupDescriptionModuleDescriptor` 或别的来源。 |
| NATIONDECK-T5 | **TitleToken**：改 `Deck_Apprentissage_01` 的 Title 为 Tuto 2 的 hash 或删除；把 O1M1 未解 token 换成 Tuto 1。进教学/教程选单看。 | 未执行。确认 maps.dic 的标题显示位置与 O1M 未解 token 是否被 UI 当前使用。 |
| NATIONDECK-T6 | **EndOfMissionRules**：Deck_O1M1 删 EOM / 换成 clone 的规则（删 JAGER→M113A1G 对）；打完 O1M1（或模拟结束）看 TransportsNotToSave/ComboToRebuild 的变化。 | 未执行。确认战后保留/重建语义与方向（旧→新）。 |
| NATIONDECK-T7 | **场景名绑定**：把 campdyn_2nd_korean_war/ndfscripting 里某个 `TBattleGroupUnitListWargameModuleDescriptor.Deck` 的 `Deck_SKW_USA_Avia9` 改成 `Deck_IA_Skirmish_OTAN`；加载该战役看战斗群单位清单是否换成新 deck 的；再反向只改 EXPR 名。 | 未执行。预期场景按 `$/GFX/Everything/Deck_<name>` 查对象；只改一边会取不到/取到别的。 |
| NATIONDECK-T8 | **新建/克隆 deck**：克隆 `Deck_CJ_CHI_Avia2` → 新对象 + 新 EXPR 名 + 场景名指向；看战役/战斗群列表是否出现新战斗群；再试只加对象不加场景引用。 | 未执行。社区说 BGManager 不能新建/删除；验证数据层最小集，若失败记录断点。 |
| NATIONDECK-T9 | **异常值**：`#121468` [999×5]→[1×5]；删 `Deck_Rok_Mot_9brig` 重复 `#118426` 一项；把 2 条 4 元 Nb 补 5 元。 | 未执行。999 可能 sentinel/上限；重复项/4 元/全 0 的影响未知。 |

> 以上都不需要改 NDF 本体也能先做只读验证（T1/T4 等可只读 UI 对照先做）；真正写回按 lead 的统一测试通道，不在本子 Agent 做。未启动游戏。

## 10. 复算方法 / 证据清单（可复现）

- **加载**：`core/ndf.py` → `ndf.load('data/ndf/everything.ndfbin')`（zlib 解压；126,019 objects / 375 classes / 1,996 properties / 936 TWargameNationDeck）。`class_id` 是 `N.classes` 的索引（325）。
- **导出名**：`EXPR` 段（`N.sections['EXPR']`）按 `struct.unpack_from('<III', tree, off)` 读 `(token, oid, count)`，path 加 `N.trans[token]`，子节点相对偏移 `off+12+rel`；共 15,874 条路径；936 条以 `$/GFX/Everything/Deck_` 开头且无重复。`TOPO`（N.top_objects）包含 30,258 个 id，936 个 deck 全在其中。
- **入边**：遍历 126,019 个对象的每个属性值，递归 `List`（items）、`MapList`（key+value）、`Map`（两项），取 `ObjectReference.value[0]`；命中 deck id 的只有 `TWargameDecks`（121471）的 `DefaultDeckByNation` 2 条 + `DecksByMission` 12 条。同理对 `TLimitationPerUnit`（唯一来源=本类 UL 6,457 条）、`TWargameDeckEndOfMissionRules`（唯一来源=本类 EOM 5 条）、`TDeckConstraints`（唯一=ShowRoomDeckRuleManager.ValidCombinations 672 条）。
- **token**：用 `core/game_data.py` 的 `GameData()` 拿 31,263 个 VFS 文件（缓存 vfs_index），`core/schema_audit.py` 的 `read_dic` / `load_dic_index(g,'us')`（11,992 keys/325 文件）；再逐语言 fr/ger/ita/spa/pol/ru/tc/jpn/kor/ukr/dev 载入，均可解 BG/Desc 54、Title 8。全 4,230 个 `.dic` 搜索 O1M 的 5 个 hash 均无。定位：BG/Desc 在 `pc\localisation\<lang>\localisation\battlegroup.dic`；TitleToken 在 `maps.dic`。
- **场景 NDF**：`g.files` 中 1,948 个名称含 scenario/campdyn 的 `.ndfbin`（共约 3.9 MB），用 `ndf.Ndf(g.read(rel,f))` 直接内存加载（**不要**用 `ndf.load(bytes)`：它需要 path，会 UnicodeDecodeError）。`strings+trans` 里筛 `Deck_` → 6 文件 694 次/685 不同；显式 `TBattleGroupUnitListWargameModuleDescriptor.Deck` 的 TransTableReference 328 次/325 个不同 `Deck_` 名。`campdyn_debug` 覆盖 49/50 唯一标题 deck。
- **.xyz**：`core/xyz_script.py` + `xyz_dis.py` 的 `decode_xyz`→`parse_payload`→`code_nodes`→`statements`；正则 `BattleGroupName\s*=\s*['"]([^'"]+)`；26 个文件中 10 个有；392 次/150 不同；`Deck_`+名 匹配 83/234 次，67 个不匹配。与 `core/script_dsl.py` 的 338/54 计数一致。
- **T-34**：在 3,881 个 `TLimitationPerUnit` 的 `Descriptor` 值里找 19914 → 0；按 `ClassNameForDebug` 含 `T34` 的 `TUniteAuSolDescriptor` 交叉：19913/19914/19915 均 0；只有 19992/19993 的 3 条（§5.3）。
- **样本**：`Deck_RDA_Arm_Panzerregiment21` 26 条 UL 全量列表、各 deck 首项、8 个关键 deck 的 Title/BG/Desc token、EOM 5 个对象全字段均在本文件 §5 / §3.5。所有数字都能在 JSON `stats` 逐项复查。
- 全程只读；未改 NDF，未启动游戏。只写本文件和配套 JSON。

## 11. 来源

- 仓库：`docs/modules/DEEP_PLAN.md` §2；`docs/UNIT_SCHEMA.md` L260–267（TDeckConstraints）、L281（TLimitationPerUnit）、L291（TWargameNationDeck）、L435（TWargameDeckEndOfMissionRules）；`docs/NDF_DATA_GRAMMAR.md` §4.6（ValidCombinations / tokens）；`docs/SCRIPT_DSL.md`（338/54 BattleGroupName）；`docs/SCRIPTING.md:102`。
- 仓库深档：`docs/modules/deep/TUniteAuSolDescriptor.md` §4.2–4.3（6,457 条 UL→TLimitationPerUnit；TLimitationPerUnit 3,881；5 个 EOM；TDeckConstraints 无入边）；`TTypeUnitTag.md` §4（EXPR 解析法）；`data/reports/schema_reference.json` 相关条目；`data/reports/script_dsl.json`；`data/reports/vfs_index.json`。
- 案例：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd:7`（@membership → `Deck_CJ_CHI_Avia2`、UnitLimitations 0）、`XJU9_KJ2000_CHI.unit.wsd:7`（index 1）、`XJU9_FPV_Visual_CHI.unit.wsd:7–13`；`.../tools/model_probe/archive/toolkit_sessions/reports-dump.json:1380–1500`（Materialize ndf_list_insert）。`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:63`（936 国家/联盟卡组）；`DECK_AND_FACTIONS.md`。
- 社区：
  - Google Docs *Modding guide wargame red dragon* → Adding new slots to battle groups（TWargameNationDeck → Unit limitations → add row → TLimitationPerUnit；112350 可替换）— https://docs.google.com/document/u/0/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic
  - Nexus Mods Airland Dragon 评论：everything > TWargameNationDeck；BGTitleToken ↔ battlegroup.dic；BGManager 只是 GUI — https://www.nexusmods.com/wargamereddragon/mods/1?tab=posts
  - TK3600's cheat sheets（GitHub Wiki 镜像）：battlegroup manager 不能新增/删除；battlegroup 文件与 campaign editing；deck category hash — https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets
  - SomethingAwful 论坛 Wargame: Red Dragon 帖（p.158）：TLimitationPerUnit 里的 Transporter — https://forums.somethingawful.com/showthread.php?threadid=3626494&userid=0&perpage=40&pagenumber=158
  - WGRD-Mod-Toolkit `.../parameters/decks.md`（玩家牌组规则，用于对比）；`decks.md` / `text-settings.md` / `decks/` 无直接 TWargameNationDeck 条目。
- 本机只读：`D:\Program Files\Epic Games\WargameRedDragon\Data\WarGame\PC\...` 的 `.dic`（`battlegroup.dic`、`maps.dic`）；`data/orig/WarGame3.exe.orig`（RTTI/帮助字符串）；`data/reports/vfs_index.json`；campaign ndfscripting（`pc\ndf\patchable\scenario\campdyn_*\ndfscripting.ndfbin`）。
- 旧浅层：`docs/modules/05-identity-logic.md`、`00-overview.md` 经 grep Nation/Deck——只在 TypeUnit 牌组筛选语境提到，**没有 TWargameNationDeck 专条**（旧浅层只覆盖 84 类）。本份是该类的首个深档。

## 12. 未知项（open questions）

- `NbUnitByLevel` 五槽是否严格 = Rookie→Elite；数值是上限还是初始；4 元数组、全 0、999 在引擎里的处理。**未测**。
- `Transporter`/`SuperTransporter` 的精确机制（绑定运输、是否自动出现、额外重型运输）及运输单位不单列时如何被编入战斗群；只从论坛一句与计数推。**未测**。
- BGTitleToken/DescriptionToken 在 UI 的实际读取路径（Army General 战斗群列表？军械库？还是场景层 `TBattleGroupDescriptionModuleDescriptor.BattleGroupName` 才是显示）。801 占位是否真的不显示。**未测**。
- 5 个 O1M TitleToken 在任何 .dic 都无条目：删旧、硬编码、还是读别的源？UI 显什么？**未测**。
- 235 个 deck 没有静态引用：动态选择、存档/配置、遗留、或其它未扫文件引用？**未证**（没有全扫所有 .dat）。
- `TWargameDecks.DecksByMission` 的 12 个 16 字节 GUID 各对应哪个 mission；challenge_01 两个键；消费者是谁。RTTI 只证类型 TGUID。
- 场景 NDF 中 `TDepictionDescriptor.MeshDescriptor`、`TDepictionTemplate.Selector`、`TTypeUnitModuleDescriptor.TagSet` 等属性里以 `Deck_*` 为值的 TRAN token：是否都按 deck 导出解析，还是只是共用名表/同名资源。未逐项验证。
- `ComboToRebuild` 的方向/语义（旧→新？）与战后存续细节；3 个 EOM 内容相同为何分对象；重复 key 是否错误。
- `TLimitationPerUnit` 重复项 `#118426`（#118444）、4 元/全 0/999 是错误/遗留/刻意；UI 数量与合法性受影响未知。
- `TWargameNationDeckExportNDF.DeckUnitList` / `TWargamePlayerShowRoomDecks` 的字段语义、与 936 个固定 deck 的关系；玩家 armory deck「导出」为 NDF deck 的流程。
- 新建 deck 的数据级最小集（克隆对象 + EXPORT + TOPO + 场景字符串 + TWargameDecks?）；BGManager「不能新增/删除」是否只是工具限制。
- `.xyz` 的 67 个未匹配 BattleGroupName（旧 Crown_* 等）是废弃脚本、版本漂移，还是有映射规则？未追。
