# TUniteAuSolDescriptor · 单位本体表（深度档案）

> 数据：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象 / **2,204** 个 `TUniteAuSolDescriptor`），本轮只读全量重算；标本 `Unit_T34_85M #19914`。
> 状态：**`needs_test`**；置信度：**确定**（结构/计数/引用/分布/共享/T-34 全字段 = 数据实证）；运行时语义未测，见 §11 / §12（tests 全部 `not_run`，本子 Agent 未启动游戏）。
> 配套 JSON：`data/modules/deep/TUniteAuSolDescriptor.json`（35 个 `key_fields` 全覆盖；含 `t34_modules`、`slot_catalog`、`stats`）。
> `#数字` = NDF object id；`List[n]` = 列表；「缺省」= 属性未写（稀疏）。除特别注明，所有数字均为本轮对 `everything.ndfbin` 的独立重算。

## 0. 一句话结论

`TUniteAuSolDescriptor` 是《战争游戏：红龙》的**兵牌（单位）主对象**：35 个直属属性管「我是谁、哪国、哪个页签、哪年、多少钱、几张卡、哪些特化、什么图标」，`Modules`（24–28 个槽、35 种槽名、全库 55,916 条边）把功能模块挂上来。**它名为 AuSol 但覆盖全部 2,204 个可玩单位：陆、直升机、固定翼、舰艇都在这个类**；公司/编制（`Company_*`）是另一个类 `TUniteDescriptor`，要经 `Modules['CompanyUnit']` 才接得上。

**最重要的 10 条**

1. **2,204 个实例，35 个声明属性**（不是约 35：`schema_reference` 实为 35，本轮逐项重算填充一致）。T-34 填 30 个，缺 5 个（`UpgradeRequire`、`TextureTransportForInterface`、`IsPrototype`、`HitRollECMModifier`、`Key`）。
2. **不是只有「地面」**：`UnitMovingType` 分布 6:541、5:516、1:372、3:293、8:258、7:143、2:49、9:32；其中 1,663 个用 `TMouvementHandlerLandVehicleDescriptor`（**含 32 艘舰**）、262 个直升机、279 个固定翼。旧称「地面单位表」是历史名字。
3. **`Modules` = 35 种槽名、21 种全勤（18 个 selector 槽 + 直挂 Flags/LinkTeam/Debug）+ 14 种按需**；每单位 24–28 条（24:402、25:1003、26:392、27:395、28:12）。值的两种形态：**45,138 条 `TModuleSelector`**（8,614 个不同对象，7,887 个只被 1 个单位用）与 **10,778 条直挂描述符**（2,269 个不同对象）。
4. **T-34 的 25 条 = 20 个 selector + 5 个直挂**。selector 里只有 `TypeUnit #28609`、`CompanyUnit #28610`、`WeaponManager #28612` 是私有（入边 1）；其余共享（4 个被 2,204 个单位用）。直挂里只有 `ApparenceModel #28611` 私有。
5. **`ProductionPrice` 不是「第 0 项实际价、其余占位 15」**。`[0]` 才是军械库价格；`[1..4]` 是无消费者的旧数据（社区/rd_mod 只改 `[0]`；2,202 个中只有 240 个五项全等；1,136 个首项 > 后四项，826 个首项 < 后四项）。T-34 `[15,15,15,15,15]` = 15 元。`data/schema/units.csv` 的 `price` 是五项**之和**（T-34 显示 75），别用。
6. **`ShowInMenu` 5 个布尔**：全 True 1,863；`(T,F,F,F,F)` 300（297 个空中单位）；`(F,T,T,T,T)` 39；全 False 2（`Unit_HEMTT_E3`、`Unit_Mirage_IIIE2Z_SA`）。社区只确定「第一项 → 军械库是否可见」（恢复隐藏单位：第一项设 True）；Toolkit 的「老兵等级可选」说法与数据矛盾（300 组仍有很多 `MaxDeployableAmount[1..4]`>0）→ 语义未定。
7. **同一字段在别处有副本**：`NameInMenuToken` 与 `MotherCountry` 在 `TTypeUnitModuleDescriptor` 主件 + 瘦身件里各一份（2204/2204 全等），名称还在公司 `Label.CompanyName`；`ProductionYear` 派生主件 `Filters[2]`（2163/2163）；`UnitTypeTokens` ↔ 主件 `Filters[3]`（2086/2163 相等，77 个只多 Naval）；`Factory` 只在单位上，不进 Filters。
8. **引用入边 11,727 条（8 个类、15 个「类+属性」对）**：TLimitationPerUnit 3,825+1,063+2、TAllUnits.PlayableUnits 2,202、TShowRoomDeckSerializer 1,482+973、TTransportableModuleDescriptor 932、UpgradeRequire(自类) 787、TUnitSpawnInfos 161+28、TShowRoomNdfDeckPack 157+28+2、TWargameDeckEndOfMissionRules 64+21。**没有** `ModuleCopies` 字段/类（375 类 / 1,996 属性中 grep 0）。
9. **共享是默认，私有是例外**：`DeathExplosionAmmo` 仅 11 个弹药（T-34 的 `#20901` 被 1,220 个单位用）；`Flags #20917` 626、`LinkTeam #20864` 2,587（含公司）、`Debug #20881` 2,227、`Transportable #21209` 182、`Selection #20882` 4,454；改前必须 clone，否则串改全库。
10. **《单位》的「牌组可玩」还靠名单**：`TAllUnits.PlayableUnits` 2,225 项 = 2,202 AuSol + 23 FOB，缺 `Unit_HEMTT_E3 #113400`、`Unit_Mirage_IIIE2Z_SA #113417`；Otan/Pact 名单（1,482/973）并集只缺 HEMTT_E3。新单位还要登记名单 + `$/GFX/Everything` 导出路径（rd_mod 的 J20/AWACS 配方）。

### 本轮更正旧浅层档案的地方

| 旧说法 | 本轮实测 |
|---|---|
| `ProductionPrice` 其余 4 项是占位 15 | 错。240 个五项全等；1,136 个首项>后四项、826 个首项<后四项；社区/rd_mod 只认 `[0]` |
| `Nationalite` 2,116 个单位全为 1 | 错。只有 **905** 个有，全为 1，且只出现在 8 国 |
| `ShowInMenu`：True=真单位，导弹为 False | 这是 `TUniteDescriptor` 的 360 个 Missile；本类只有 2 个全 False；还有 300 个 `TFFFF` 等模式 |
| `StickToGround`：地面单位=True | 实为「全部 LandVehicle handler = 1,663」，**含 32 艘舰**、缺 541 个航空 |
| `HitRollECMModifier` 仅飞机/舰船 | 更精确：206 个固定翼 + 15 艘舰；**0 直升机、0 陆上** |
| `Fuel` 缺 474 全是「372 步兵 + 32 舰船」 | 另有 70 个非步兵也缺（26 直升机、20 轮重、15 轮轻、5 两栖轮、4 两栖履带） |

## 1. 它是什么、2,204 是怎么分布的

- 2,204 个实例全部 `ClassNameForDebug` 以 `Unit_` 开头（2,204/2,204）；`_ShortDatabaseName = "Descriptor_" + ClassNameForDebug` 2,204/2,204；两名各自 2,204 个唯一。
- **不是** `TUniteDescriptor`（2,641 个）：后者 = 2,227 个 `Company_*` + 360 个 `Missile_*` + 23 个 `Building_FOB_*` + 14 个 `Smoke*` + 8 个 `Fire*` + 9 个杂项（`BatimentGhost`、`UniteGhost`、`WargameGroup`、`FakeTargetInGeoDB`、`VictoryPoint`、`FakeTargetForShowRoom`、`WargameFireForTestIA`、`WargameSmokeForTestIA`、`FireWithHighSpreadProba`）。公司、导弹、FOB 都不是本类。
- 最小/最大模块数 24/28；常见 25；无重复槽名；每个单位都有 `Modules`。
- 全部 2,204 个都是「兵牌」主体：军械库列表 + 牌组卡 + 战场上单位的主描述符。卡面的「军械库名」→ `NameInMenuToken`；「国家」→ `MotherCountry`；「年份」→ `ProductionYear`；「价格」→ `ProductionPrice[0]`；「每卡数量（5 级）」→ `MaxDeployableAmount`；「几张卡」→ `MaxPacks`；「特化」→ `UnitTypeTokens`。

### 1.1 枚举分布（全量）

**`Factory` 页签**（2,204）：

| 值 | 页签 | 数量 |
|---:|---|---:|
| 3 | 后勤 | 218 |
| 6 | 步兵 | 294 |
| 7 | 空军 | 264 |
| 8 | 车辆 | 398 |
| 9 | 坦克 | 232 |
| 10 | 侦察 | 243 |
| 11 | 直升机 | 167 |
| 12 | 海军 | 65 |
| 13 | 支援 | 323 |

**`UnitMovingType`**（2,204）：1 步兵 372；2 轮式重 49；3 轮式轻 293；5 履带 516；6 空中 541；7 两栖轮 143；8 两栖履带 258；9 海军 32。→ handler 类：LandVehicle 1,663（1/2/3/5/7/8/9）、Helicopter 262、Airplane 279（都从 6 里拆）。

**`MotherCountry`**（23 国，2,204）：URSS 205、US 173、POL 108、RDA 106、ITA 104、NK 102、CHI 102、TCH 98、YUG 97、ISR 96、UK 95、SA 93、FR 92、RFA 88、FIN 87、HOL 80、ROK 80、ANZ 73、CAN 71、SWE 67、JAP 66、DAN 61、NOR 60。

**`IconeType`**：1:1,913；3:159；2:132。**`TypeForAcknow`**：105:541；101:520；125:372；108:256；119:172；123:158；109:144；16:41。**`AcknowUnitType`**（24 值）：27:353、29:302、22:284、24:267、33:219、23:155、30:130、32:108、26:79、25:78、31:62、35:48、36:29、38:25、34:14、16:13、28:12、15:11、17:8、18:2、41:2、12:1、40:1、42:1。

**`ProductionYear`**：1943–1996，52 个值；top 1975:265、1980:111、1985:107、1990:90、1989:77、1984:71、1979:68、1995:65。**`ProductionTime`**：10:1662、5:262、2:1；缺 279 = 全部固定翼（Factory 7 的 264 + 舰载 15）。**`MaxPacks`**：2:1174、1:693、3:265、5:32、9:18、7:6、6:3、4:2。**`CoutEtoile`**：1:834、2:559、3:243、4:101、5:42、6:33、7:13、8:10。

**`HitRollSizeModifier`**（6 值，1,040 个）：−0.15:372、−0.05:300、+0.05:286、−0.2:50、−0.1:22、+0.1:10；陆 836 + 直升机 204，固定翼 0。**`HitRollECMModifier`**（6 值，221 个）：−0.3:56、−0.2:55、−0.1:46、−0.4:45、−0.5:17、−0.6:2；固定翼 206（共 279）+ 舰 15（共 32），其它 0。

**`Nationalite`**（905，全 =1）只出现在 8 国：URSS 205、POL 108、RDA 106、CHI 102、NK 102、TCH 98、YUG 97、FIN 87。其余 15 国缺省。**`Key`**（13，ASCII 字母）：104×3、118×3、120×2、98×1、102×1、103×1、110×1、119×1。

## 2. 35 个声明属性（逐项）

> 每组 = 身份/显示、牌组/数量、机动/命中、引用；`典型` = 全库实测；`T-34` 值见 §6。逐项更长的 `meaning/edit_tip` 在 JSON 的 `key_fields`。

### 2.1 身份 / 命名 / 显示 / 旧分类（16）

| # | 属性 | 类型 | 填充 | T-34 | 要点 |
|---:|---|---|---:|---|---|
| 1 | `_ShortDatabaseName` | TableString | 2204 | `Descriptor_Unit_T34_85M` | = `Descriptor_`+ClassNameForDebug（2204/2204）；唯一；非显示名 |
| 2 | `ClassNameForDebug` | TableString | 2204 | `Unit_T34_85M` | NDF/工具定位名；2204 唯一；全 `Unit_` 前缀 |
| 3 | `DescriptorId` | DescriptorId（16B） | 2204 | `00000000000000000000000023070000` | 2,204 唯一；4×u32；末 u32∈1000–2494（T-34=1827）；≠对象 id（T-34=#19914）；克隆必须新值 |
| 4 | `MotherCountry` | TableString | 2204 | `RDA` | 23 国；TypeUnit 主/瘦身副本 2204/2204 相等；旗贴图在 TRAN、牌组名单在 Otan/Pact |
| 5 | `NameInMenuToken` | LocalisationHash | 2204 | 32280711575 → `KPz T-34/85M` | 2193 不同（11 组同名）；TypeUnit 主/瘦身 + 公司 Label.CompanyName 四份一致 |
| 6 | `AliasName` | WideString | 1626 | `KPz T-34/85M` | 1397 不同；578 缺；与 .dic name_en 只 875/1626 全等；rd_mod 改名不写它；非主显示名 |
| 7 | `TextureForInterface` | ObjectRef→TUIResourceTexture | 2204 | #28613 → `PACT/T34_85M.png` | 2204 个不同（1:1 私有） |
| 8 | `TextureMotherCountryForInterface` | TransTableReference | 2204 | raw 80 → 语义 RDA；core 直查显示 SWE | 23 个值；raw+8 才与国家一致（见 §9 坑） |
| 9 | `TextureTransportForInterface` | ObjectRef→TUIResourceTexture | 1017 | 缺省 | 363 不同；#20885 共享 655；运输背景图 |
| 10 | `IconeType` | Int32 | 2204 | 1 | 1 默认/2 火炮反舰/3 防空；纯卡面 |
| 11 | `AcknowUnitType` | Int32 | 2204 | 22（Tank） | 语音确认枚举；24 个值；不参与平衡 |
| 12 | `TypeForAcknow` | Int32 | 2204 | 108（Armor） | 语音兵种大组；8 个值 |
| 13 | `Category` | Int32 | 2204 | 3 | 1–6 遗留（4 未用）；无规律 |
| 14 | `PositionInMenu` | Int32 | 2204 | 1 | 遗留/疑似旧排序；与 Otan/Pact 序无关 |
| 15 | `CoutEtoile` | Int32 | 1835 | 1 | 旧「星级」；与指挥无相关；未找到消费者 |
| 16 | `Key` | Int8 | 13 | 缺省 | 13 个 ASCII 字母，全在较新机型；未解 |

### 2.2 牌组 / 数量 / 价格 / 特化（10）

| # | 属性 | 类型 | 填充 | T-34 | 要点 |
|---:|---|---|---:|---|---|
| 17 | `Factory` | Int32 | 2204 | 9 | 9 个页签（3/6/7/8/9/10/11/12/13）；不进 TypeUnit |
| 18 | `ProductionYear` | UInt32 | 2171 | 1969 | 1943–1996；缺 33；TypeUnit.Filters[2] 分桶 2163/2163 |
| 19 | `ProductionPrice` | List[5] Int32 | 2202 | [15,15,15,15,15] | **[0]=价**；[1..4] 旧数据（非占位 15）；缺 2 驳船 |
| 20 | `MaxPacks` | UInt32 | 2193 | 2 | 1–9；缺 11 |
| 21 | `MaxDeployableAmount` | List[5] Int32 | 2204 | [0,24,18,0,0] | Rookie→Elite 每卡数量；75 种模式；0=该级无 |
| 22 | `ShowInMenu` | List[5] Bool | 2204 | 全 True | 4 种模式 1863/300/39/2；语义未定（§2.4） |
| 23 | `UnitTypeTokens` | List<u64> | 2176 | 4 个（Motorized/Support/Mechanized/Armored） | 6 种在用 token + 1 个未用 Naval；长度 1–6；28 个无 |
| 24 | `ProductionTime` | Int32 | 1925 | 10 | 10/5/2；缺 279 = 全部固定翼 |
| 25 | `Nationalite` | Int32 | 905 | 1 | 只 8 国写 1；其余缺省；无 0 |
| 26 | `IsPrototype` | Bool | 334 | 缺省 | 都是 True；都在 PlayableUnits、有 token/价格；效果不明 |

### 2.3 机动 / 命中 / 特殊引用（9）

| # | 属性 | 类型 | 填充 | T-34 | 要点 |
|---:|---|---|---:|---|---|
| 27 | `UnitMovingType` | Int32 | 2204 | 5 | 8 个值；决定 handler 类（6 拆直升机/固定翼）；改需换 handler |
| 28 | `VitesseCombat` | Float32 | 2204 | 2600.0（50 km/h） | 33 值；÷52=km/h；≠handler.Maxspeed 的常见值；固定翼全 16900 |
| 29 | `StickToGround` | Bool | 1663 | True | 恰 = 全部 1663 个 LandVehicle handler（含 32 舰）；541 航空缺省 |
| 30 | `ManageUnitOrientation` | Bool | 1832 | True | 恰 = 全部非步兵（372 步兵缺省）；全 True；语义有冲突 |
| 31 | `HitRollSizeModifier` | Float32 | 1040 | 0.05 | 6 值；陆 836+直升机 204；固定翼无 |
| 32 | `HitRollECMModifier` | Float32 | 221 | 缺省 | 6 负值；206 固定翼+15 舰；0 直升机 |
| 33 | `UpgradeRequire` | ObjectRef→本类 | 787 | 缺省 | 787 边、787 目标、入度 1、无环、最长 5；新→旧；T-34 无 |
| 34 | `Modules` | List（MapList 槽→ObjectRef） | 2204 | 25 条 | 见 §3；35 种槽、24–28 条/单位 |
| 35 | `DeathExplosionAmmo` | ObjectRef→TAmmunition | 2202 | #20901（1,220 单位共享） | 11 个弹药；缺 2（#19881、#20015） |

### 2.4 五个必须单独说的字段

#### `ProductionPrice` = 5 个整数的旧列表，只有 `[0]` 是价格
- 2,202/2,204 填，缺 `Unit_Barge_OTAN #20259`、`Unit_Barge_PACT #20260`；318 种完整模式；`[0]` 42 个值（1–500）。
- **不是 15 占位**：240 个五项全等；1,136 个首项 > 后四项（如 `[90,15,15,15,15]`、Dana）；826 个首项 < 后四项（如 `[100,200,200,200,200]`、`[15,20,20,20,20]`）。
- 3DMGAME 教程：「**only the top cost of the list actually matter**, the rest are probably remanent of WEE」；rd_mod `DATA_MODEL`/`PRICE_MODEL` 只改 `[0]`；ResidentMario 导出的 Price 也只取一个值。
- **不要用 `data/schema/units.csv` 的 `price` 列**：`core/export_units.py` 对 `ProductionPrice` 做了 `sum(...)` → T-34 是 75（应为 15）；`max_deploy` 是 `max(...)`（24，不是 5 元数组）。
- 改价：只改 `[0]`；`[1..4]` 按 donor 原样保留，别按「占位 15」去填。

#### `ShowInMenu` = 5 个布尔，实测 4 种模式
| 模式 | 数量 | 成员特征（本轮） |
|---|---:|---|
| `[T,T,T,T,T]` | 1,863 | 大多数单位（286 个 IsPrototype 也在此） |
| `[T,F,F,F,F]` | 300 | 297 个空中（Factory 7 263 + 11 15 + 12 15 等）；有 48 个 IsPrototype |
| `[F,T,T,T,T]` | 39 | 多为教程/无年份/无 token 的旧单位（如 2eme_REP_FAMAS、BRDM2U_Tuto、M113、T55AM1、Barge ×2、LCM 8…），32 个无 ProductionYear、28 个无 token |
| `[F,F,F,F,F]` | 2 | `Unit_HEMTT_E3 #113400`、`Unit_Mirage_IIIE2Z_SA #113417`（恰好是仅有的两个不在 PlayableUnits 的 AuSol） |

- 社区（3DMGAME）：`ShowInMenu : list of boolean determining if a unit can be viewable in the Armory`；红龙修改手册：恢复隐藏单位 → `ShowInMenu` **第一项 False 改 True**（再给 TypeUnit 套同型号）；TK3600：`ShowInMenu set to True` 让 Type 80-II 出现。
- Toolkit `decks.md` 写「Visible levels (ShowInMenu) | Which veterancy choices are offered」——与数据矛盾：300 个 `(T,F,F,F,F)` 的空中单位仍有 `MaxDeployableAmount[1..4]` 非零（例 AH-64A `[0,3,2,0,0]`、Ka-50 `[0,2,0,1,0]`、A129 `[0,4,3,0,0]`）。**不要把它当 5 个老兵等级的可选开关。**
- 实践：新可玩单位写 `[True]*5`（rd_mod AWACS）；隐藏单位写 `[False]*5`（rd_mod FPV）；恢复隐藏原版：`index 0` True。真正牌组资格还在名单（§4）。

#### `UnitTypeTokens` = 牌组特化资格（7 个 token，单位只用 6 个）
| token | 特化 | 单位数 |
|---|---|---:|
| `976660035166` (0xE36579765E) | Motorized 摩托化 | 1,699 |
| `4000399501350027` (0xE3657973CD48B) | Mechanized 机械化 | 1,625 |
| `976660060122` (0xE36579D7DA) | Support 支援 | 1,618 |
| `4000399303472732` (0xE36578B71765C) | Armored 装甲 | 1,526 |
| `62506242979595` (0x38D95E68B70B) | Airborne 空降 | 1,199 |
| `62506242455587` (0x38D95E60B823) | Marine 陆战队 | 974 |
| `62506243794138` (0x38D95E7524DA) | Naval 海军牌组 | **0**（只在 TypeUnit.Filters[3] 与规则表） |

- 长度 1:109、2:302、3:417、4:452、5:507、6:389；28 个无 token（不进任何特化，军械库只作战役/教程/AI 变体；如 `Unit_AH1_Cobra`、`Unit_T55AM1`、`Unit_MI24_Hind`）。
- 语义：`TShowRoomDeckRuleManager.ModifiersForUnitType` 7 项 → `TDeckRulesModifier` 的卡位/经验/激活费奖励（详见 `NDF_DATA_GRAMMAR.md` §4.6）。第 7 个 `Naval` 属于 `IsNavalDeck`，没有单位带。
- 与 `TypeUnit.Filters[3]`：**2,086/2,163 相等**；77 个 TypeUnit 只多 Naval（51 舰、21 固定翼、3 直升机、1 侦察、1 后勤）。这是单位表 ↔ 模块表最重要的一对派生/副本。改牌组资格要**两处一起改**。

#### `VitesseCombat` = 独立的速度副本（用途未钉死）
- 2,204 全填，33 个值（1,170–36,400）；top 16900:297（= 279 固定翼 + 18 直升机）、3380:195、3120:193、2600:187、3640:142、13000:134、2340:133、1560:124、20800:116、4160:103、1170:97…。T-34=2600 → ÷52 = **50 km/h**。
- 它不等于 handler 的 `Maxspeed`：在 1,730 个有 Fuel 的单位里两者相等仅 **1,231**（Land 1,203/1,215；Heli 28/236；Airplane **0/279**）。279 个固定翼全部是 16900（325 km/h）——而它们 handler.Maxspeed 各不相同，显系占位。
- rd_mod 的实测经验：改速度时把 `MouvementHandler.Maxspeed` 与 `unit.VitesseCombat` **两处一起改**（0.3.0 的 ZTZ 例）；`core/export_units.py` 的编辑器把它显示为「战斗速度」（mode=speed，÷52）。但「只改 Maxspeed 会不会被 VC 限速」未证（MH-T1）。
- 算续航必须用 `handler.Maxspeed`，不要用 VC（`TFuelModuleDescriptor` 深档）。

#### `ManageUnitOrientation` / `StickToGround` = 两个与 handler 类一一对应的布尔
- `ManageUnitOrientation`：1,832 个全 True；缺省 **372 = 全部 `UnitMovingType=1` 步兵**；无 False。两种解释：社区/Manual「能否被给位置朝向命令（Shift+Drag）」，或 `NDF_WEAPONS`「目标出界时车体转向补位」。`TTurretUnitDescriptor` 深档已把此冲突登记为开放问题，未实测。注意它与 `TModernWarfareDamageModuleDescriptor.AutoOrientation` **不是同一个字段**（后者 185 True/24 缺；T-34 的 Damage #34656 里也是 True）。
- `StickToGround`：1,663 个全 True = **恰好**所有使用 `TMouvementHandlerLandVehicleDescriptor` 的单位（含 32 个 `UnitMovingType=9` 的舰）；541 个缺省 = 262 直升机 + 279 固定翼。旧释「地面单位」不够：舰也有。

## 3. `Modules`：35 种槽、T-34 的 25 条

### 3.1 结构

```text
unit.Modules  (List; 实际上每项是 Map{TableString 槽名 → ObjectReference})
  ├─ TModuleSelector (ControllerName / Selection[filters] / Default 描述符)
  │     ├─ Selection[i] → TModuleSelectorFilter { Condition, [Descriptor 覆盖] }
  │     │      Condition → TModuleSelectorCondition_*（ParamId=11 的 1/2 等）
  │     └─ Default → 模块描述符 …（GhostManager / Cadavre 例外：无 Default，只有 filter.Descriptor）
  └─ 直挂模块描述符（自己带 ControllerName）
```

- **全量**：2,204 单位 × 24–28 条 = **55,916 条**：其中 selector 值 **45,138**（8,614 个不同 selector；7,887 个仅 1 单位用）；直挂 **10,778**（2,269 个不同）。
- 21 种全勤槽（18 selector + 3 直挂）见 §3.2 的 count=2204 行。
- 18 个全勤 selector 的 ControllerName 依次为：TypeUnit、CriticalEffect、TargetCoordinator、Position、Inflammable、Experience、CompanyUnit、Visibility、Damage、Halo、MouvementHandler、ScannerConfiguration、Scanner、GhostManager、Cadavre、IAStrat、StateEngine、Selection。
- 2 个「无 Default」：`GhostManager`（filter #34428 → Descriptor `TGhostManagerDescriptor #47334`）与 `Cadavre`（filter #34429 → `TModernWarfareCadavreModuleDescriptor #47335`）——2204 个单位都如此（全库另有 6 个特例）。
- TypeUnit 主件的 2,204 个 P11=2 filter 是瘦身件（每单位唯一）：`TModuleSelectorFilter.Descriptor` → `TTypeUnitModuleDescriptor`；主件由 `Default` 指向，shared filter #34407（P11=1，无 Descriptor）作兜底。
- `Modules` 顺序不是语义（用槽名）；原版无重复槽名，0 例。T-34 的 0-based 顺序见 §3.3。

### 3.2 35 种槽目录（按出现次数降序）

| 槽名 | 出现单位数 | 形态 | ControllerName（selector 槽） | 目标类 / 不同目标 |
|---|---:|---|---|---|
| TypeUnit | 2204 | selector | TypeUnitController | TTypeUnitModuleDescriptor（2204） |
| Flags | 2204 | **直挂** | — | TFlagsModuleDescriptor（12 个不同；#20917=626） |
| CriticModule | 2204 | selector | CriticalEffectController | TCriticalEffectModuleDescriptor（2204） |
| TargetCoordinatorModule | 2204 | selector | TargetCoordinatorController | TTargetCoordinatorModuleDescriptor（2204） |
| Position | 2204 | selector | PositionController | TPositionModuleDescriptor（2204） |
| Inflammable | 2204 | selector | InflammableController | TInflammableModuleDescriptor（2204） |
| LinkTeam | 2204 | **直挂** | — | TLinkTeamModuleDescriptor（1：#20864，另 383 TUniteDescriptor，共 2587） |
| Experience | 2204 | selector | ExperienceController | TModernWarfareExperienceModuleDescriptor（2204） |
| CompanyUnit | 2204 | selector | CompanyUnitController | TCompanyUnitModuleDescriptor（2204） |
| Visibility | 2204 | selector | VisibilityController | TVisibilityModuleDescriptor（2204） |
| Damage | 2204 | selector | DamageController | TModernWarfareDamageModuleDescriptor（2204） |
| Halo | 2204 | selector | HaloController | THaloModuleDescriptor（2204） |
| MouvementHandler | 2204 | selector | MouvementHandlerController | LandVehicle 1663 / Helicopter 262 / Airplane 279 |
| ScannerConfiguration | 2204 | selector | ScannerConfigurationController | TScannerConfigurationDescriptor（2204） |
| Scanner | 2204 | selector | ScannerController | TModernWarfareScannerModuleDescriptor（2204） |
| GhostManager | 2204 | selector | GhostManagerController | 无 Default；filter→TGhostManagerDescriptor（2204） |
| Cadavre | 2204 | selector | CadavreController | 无 Default；filter→TModernWarfareCadavreModuleDescriptor（2204） |
| IAStratModule | 2204 | selector | IAStratController | TIAStratModuleDescriptor（2204 个 Default 目标；共享 selector #21184 被 26 单位用，全库 52 次） |
| StateEngine | 2204 | selector | StateEngineController | TStateEngineModuleDescriptor（2204） |
| Debug | 2204 | **直挂** | — | TDebugModuleDescriptor（1：#20881，另 23 FOB） |
| Selection | 2204 | selector | SelectionController | TSelectionModuleDescriptor（2204 个 Default 目标；共享 selector #20882 全库 4454 次） |
| WeaponManager | 2008 | selector | WeaponManagerController | TWeaponManagerModuleDescriptor（2008） |
| ApparenceModel | 1832 | **直挂** | — | TApparenceModelModuleDescriptor（1832 个不同，1:1） |
| Fuel | 1730 | selector | FuelController | TFuelModuleDescriptor（1730） |
| Transportable | 1627 | **直挂** | — | TTransportableModuleDescriptor（290 个不同） |
| MissileCarriage | 489 | selector | MissileCarriageController | TMissileCarriageModuleDescriptor（489） |
| GroupeCombat | 372 | selector | GroupeCombatController | TGroupeCombatModuleDescriptor（372；=全部步兵） |
| FlareModule | 315 | **直挂** | — | TFlareModuleDescriptor_MW（2：#32312=279、#30474=36） |
| Transporter | 287 | selector | TransporterController | TTransporterModuleDescriptor（287） |
| AttacheAeroport | 279 | selector | AttacheAeroportController | TAttacheAeroportModuleDescriptor（279） |
| HeliApparence | 262 | **直挂** | — | THeliApparenceModuleDescriptor（1：#30805） |
| CommandManager | 163 | selector | CommandManagerController | TCommandManagerModuleDescriptor（163） |
| TurretSkeleton | 130 | **直挂** | — | TTurretSkeletonModuleDescriptor（130，1:1） |
| Supply | 69 | selector | ModernWarfareSupplyController | TModuleModernWarfareSupplyDescriptor（69） |
| Capturable | 69 | selector | CapturableController | TCapturableModuleDescriptor（69） |

> 附加关系：`ApparenceModel` 缺省 372 = 全部步兵（它的外观在 `GroupeCombat` 的 GfxPorteur/GfxWeaponModels 等里）；`GroupeCombat` 372 = 全部 `UnitMovingType=1`；`Transportable` 1627 = 全部非航空（1/2/3/5/7/8），`Transporter` 287 是运输方；`Fuel` 1730 缺 474 = 372 步兵 + 32 舰 + 70 其他；`WeaponManager` 缺 196 = 130 陆战 + 66 直升机。

### 3.3 T-34 #19914 的 25 条模块明细（0-based）

| # | 槽 | 值 # | 形态 | Controller | Default → 类 # | 备注 |
|---:|---|---:|---|---|---|---|
| 0 | TypeUnit | #28609 | selector | TypeUnitController | #41576 → TTypeUnitModuleDescriptor | Selection #34407(P11=1，无 Descriptor) + #41575(P11=2→#53656 瘦身) |
| 1 | Flags | #20917 | 直挂 | — | TFlagsModuleDescriptor | 626 单位共享 |
| 2 | CriticModule | #20888 | selector | CriticalEffectController | #34437 → TCriticalEffectModuleDescriptor | Selection #34410 |
| 3 | TargetCoordinatorModule | #20861 | selector | TargetCoordinatorController | #34412 → TTargetCoordinatorModuleDescriptor | 2204 共享 |
| 4 | Position | #21125 | selector | PositionController | #34664 → TPositionModuleDescriptor | Selection #34635→Descriptor #47498 |
| 5 | Inflammable | #20863 | selector | InflammableController | #34415 → TInflammableModuleDescriptor | 2204 共享 |
| 6 | LinkTeam | #20864 | 直挂 | — | TLinkTeamModuleDescriptor | 2204 地面 + 383 TUniteDescriptor = 2587 |
| 7 | Experience | #20865 | selector | ExperienceController | #34416 → TModernWarfareExperienceModuleDescriptor | Selection #34407 |
| 8 | CompanyUnit | #28610 | selector | CompanyUnitController | #41577 → TCompanyUnitModuleDescriptor | → Company_T34_85M #53657 |
| 9 | Visibility | #20867 | selector | VisibilityController | #34418 → TVisibilityModuleDescriptor | Selection #34410 |
| 10 | ApparenceModel | #28611 | 直挂 | — | TApparenceModelModuleDescriptor | T-34 私有 |
| 11 | WeaponManager | #28612 | selector | WeaponManagerController | #41579 → TWeaponManagerModuleDescriptor | T-34 私有；炮塔 #53659/#53660 |
| 12 | Damage | #21116 | selector | DamageController | #34656 → TModernWarfareDamageModuleDescriptor | Selection #34410；AutoOrientation=True |
| 13 | Halo | #20871 | selector | HaloController | #34422 → THaloModuleDescriptor | Selection #34410 |
| 14 | MouvementHandler | #22640 | selector | MouvementHandlerController | #36088 → TMouvementHandlerLandVehicleDescriptor | Maxspeed 2600、UnitMovingType 5、SpeedBonusOnRoad 1.2 |
| 15 | Fuel | #28607 | selector | FuelController | #41574 → TFuelModuleDescriptor | T-34 私有 selector |
| 16 | ScannerConfiguration | #22899 | selector | ScannerConfigurationController | #36337 → TScannerConfigurationDescriptor | Selection #34407 |
| 17 | Scanner | #20875 | selector | ScannerController | #34426 → TModernWarfareScannerModuleDescriptor | Selection #34410 |
| 18 | Transportable | #21209 | 直挂 | — | TTransportableModuleDescriptor | 182 单位共享 |
| 19 | GhostManager | #20877 | selector | GhostManagerController | 无 Default；filter #34428→#47334 TGhostManagerDescriptor | 2204 共享 |
| 20 | Cadavre | #20878 | selector | CadavreController | 无 Default；filter #34429→#47335 TModernWarfareCadavreModuleDescriptor | 1291 共享 |
| 21 | IAStratModule | #21184 | selector | IAStratController | #34723 → TIAStratModuleDescriptor | Selection #34410；公司共用 |
| 22 | StateEngine | #20880 | selector | StateEngineController | #34431 → TStateEngineModuleDescriptor | Selection #34410 |
| 23 | Debug | #20881 | 直挂 | — | TDebugModuleDescriptor | 2204 地面 + 23 FOB = 2227 |
| 24 | Selection | #20882 | selector | SelectionController | #34432 → TSelectionModuleDescriptor | 全库 4454 次 = 2204 地面 + 2227 公司 + 23 FOB |

T-34 的「20 selector + 5 直挂」：直挂 = 1 Flags、6 LinkTeam、10 ApparenceModel、18 Transportable、23 Debug。

### 3.4 T-34 下层链（择要）

```text
WeaponManager #28612 → Default #41579 (TWeaponManagerModuleDescriptor)
   TurretDescriptorList → #53659, #53660 (TTurretTwoAxisDescriptor)
   Salves [38, 10, -1, …], SalvoIsMainSalvo [F,F,F,F]
   →（见 TWeaponManager/TAmmunition 深档：#70663→#87905 等）

MouvementHandler #22640 → #36088 (TMouvementHandlerLandVehicleDescriptor)
   Maxspeed 2600 / UnitMovingType 5 / SpeedBonusOnRoad 1.2 / TempsDemiTour 5
   MaxAcceleration 1300 / MaxDeceleration 2600 / CriticalEffectModule #34437

Damage #21116 → #34656 (TModernWarfareDamageModuleDescriptor)
   MaxDamages 10 / MaxHPForHUD 10 / Experience "Experience" / AutoOrientation True
   CommonDamageDescriptor #47511

TypeUnit #28609 → #41576（主件）/ #53656（P11=2 瘦身）
CompanyUnit #28610 → #41577 → CompanyDescriptor #53657 ← TUniteDescriptor Company_T34_85M
```

### 3.5 共享 / 私有（T-34 视角）

- **T-34 私有 selector**：`TypeUnit #28609`、`CompanyUnit #28610`、`WeaponManager #28612`（入边各 1）；**私有直挂**：`ApparenceModel #28611`；**私有 TTypeUnit** 主件 #41576/瘦身 #53656/filter #41575 也各 1 入边。
- **共享 selector（单位引用数）**：TargetCoordinator #20861 2204、Inflammable #20863 2204、GhostManager #20877 2204、Selection #20882 2204（含公司共 4454）、Experience #20865 2131、StateEngine #20880 1925、Visibility #20867 1631、Halo #20871 1291、Cadavre #20878 1291、CriticModule #20888 774、Scanner #20875 232、Position #21125 228、MouvementHandler #22640 83、IAStratModule #21184 26（全库 52）、Damage #21116 28、ScannerConfiguration #22899 24、Fuel #28607 5。
- **共享直挂**：Flags #20917 626、LinkTeam #20864 2587、Debug #20881 2227、Transportable #21209 182。
- **共享其它**：DeathExplosionAmmo #20901 1220；`Selection #20882` 4454 次、`IAStrat #21184` 52、`StateEngine #20880` 1948、`LinkTeam #20864` 2587、`Debug #20881` 2227。
- 另一头：**Flags 12 个对象**的入度：#20917 626、#21009 349、#20887 345、#32295 279、#30793 246、#20859 171、#21393 113、#20991 23、#30482 21、#31041 16、#30519 11、#30466 4；`Transportable` 290 个对象有 194 个仅 1 单位用，最大 #20926=209、#21121=185、#21209=182、#21599=138。

## 4. 引用关系（全库）

### 4.1 出边（本类 → 别类）

| 属性 | 条数 | 目标 | 去重 |
|---|---:|---|---:|
| `Modules` | 55,916 | selector 45,138 + 直挂 10,778 | 8,614 selector + 2,269 直挂 |
| `DeathExplosionAmmo` | 2,202 | TAmmunition 11 个（#20901=1220、32313=279、20883=226、21005=162、30808=138、30998=105、21563=33、30835=19、30516=13、30529=5、30589=2） | 11 |
| `TextureForInterface` | 2,204 | TUIResourceTexture | 2,204（1:1） |
| `TextureTransportForInterface` | 1,017 | TUIResourceTexture | 363（#20885=655） |
| `UpgradeRequire` | 787 | TUniteAuSolDescriptor（自类） | 787 |

### 4.2 入边（别类 → 本类；完整扫描 126,019 对象）

| 源类.属性 | 条数 | 说明 |
|---|---:|---|
| TLimitationPerUnit.Descriptor | 3,825 | 3,881 个限制对象 → 1,008 个不同 AuSol；每单位可多条（最多 30） |
| TLimitationPerUnit.Transporter | 1,063 | 运输单位标记 |
| TLimitationPerUnit.SuperTransporter | 2 | 超级运输 |
| TAllUnits.PlayableUnits | 2,202 | 单例 #18632；列表 2,225 项 = 2,202 AuSol + 23 FOB；缺 HEMTT_E3、Mirage_IIIE2Z_SA |
| TShowRoomDeckSerializer.OtanUnitIds | 1,482 | 单例 #122358；MapList<连续 Int32 1..N, unit>；总 1,499 项 = +17 FOB |
| TShowRoomDeckSerializer.PactUnitIds | 973 | 总 982 项 = +9 FOB；252 单位两边都有；并集 2,203（仅缺 HEMTT_E3） |
| TTransportableModuleDescriptor.TransportListAvailableForSpawn | 932 | 281 个货模块 → 189 个不同运输单位（白名单：哪些载具可载它） |
| TUniteAuSolDescriptor.UpgradeRequire | 787 | 同类升级链（新→旧） |
| TUnitSpawnInfos.Descriptor | 161 | 166 个 spawn info，21 个不同描述符（20 AuSol + 1 FOB） |
| TUnitSpawnInfos.TransportDescriptor | 28 | 运输描述符 |
| TShowRoomNdfDeckPack.MainUnit | 157 | 136 个不同 AuSol |
| TShowRoomNdfDeckPack.OptionalTransport | 28 | |
| TShowRoomNdfDeckPack.OptionalSuperTransport | 2 | |
| TWargameDeckEndOfMissionRules.ComboToRebuild | 64 | MapList 内；5 个规则对象 |
| TWargameDeckEndOfMissionRules.TransportsNotToSave | 21 | |
| **合计** | **11,727** | **8 个源类、15 个 (类,属性) 对** |

**间接持有者（不在上表，因为他们不直接指向 unit）**：
- `TWargameNationDeck.UnitLimitations` → TLimitationPerUnit（6,457 条，934 个 deck）；`TWargameNationDeck.EndOfMissionRules` → 5 个规则对象。
- `TEugBListPBaseClass.Value` → TUnitSpawnInfos（166 条，102 个对象）；`TIASkirmishDescriptor.MissionAndUnitList_OnlyForTest` 150、`MissionAndTargetList_OnlyForTest` 61、`MissionAndFriendList_OnlyForTest` 3。
- `TShowRoomNdfDeck.UnitPacks` → TShowRoomNdfDeckPack（160 条，6 个 owner）。
- `TAllUnits` 单例 & `TShowRoomDeckSerializer` 单例是名单/序列化器，没有其它入边。

### 4.3 不存在的引用
- `TModuleSelector` / `TTypeUnitModuleDescriptor` / `TCompanyUnitModuleDescriptor` 都**不**直接指回 unit：它们持的是字段副本（NameInMenuToken、MotherCountry）或向下的模块/公司引用。
- **`ModuleCopies`**：375 类、1,996 属性、schema_reference 全文 grep 均 0 条。若你看到「TypeUnit ModuleCopies」这种叫法，可能是指 TypeUnit 的「主件 + 瘦身件」两份或 `TUnitListCompany` 的运行期成员容器（C++ 成员，不在 NDF），不是可编辑字段。
- 没有 TShowRoomDeckRuleManager → unit 的直接引用；没有 TDeckConstraints → unit。

### 4.4 名单 / 注册表细节

- **TAllUnits**（#18632）：唯一属性 `PlayableUnits`，2,225 项，含 23 个 FOB；缺 2 个 AuSol：`#113400 Unit_HEMTT_E3`、`#113417 Unit_Mirage_IIIE2Z_SA`。此二者 `ShowInMenu` 全 False；HEMTT_E3 还缺 `ProductionYear`、`UnitTypeTokens`、`MaxPacks`、`CoutEtoile`、`IsPrototype`（售价 [30,25,25,25,25]、MaxDeploy 全 0、ProductionTime 2）；Mirage 有全部 token（6 个）、无 ProductionTime。
- **TShowRoomDeckSerializer**（#122358）：`OtanUnitIds` 1,499 项 / `PactUnitIds` 982 项，键 1..N 连续；非单位项都是 17/9 个 FOB；252 个单位同时在两边；并集 2,203 个 AuSol。缺的只有 `Unit_HEMTT_E3`。
- **TLimitationPerUnit**（3,881）：`Descriptor`、`NbUnitByLevel`（5 项长度 3,879 个、4 项长度 2 个）、可选 `Transporter`/`SuperTransporter`；一个单位可有多条（由 TWargameNationDeck.UnitLimitations 分配），推测是「国别/战役牌组限额」。
- **TShowRoomNdfDeckPack**（160）：`MainUnit`(157)+`ExperienceLevel`、`OptionalTransport`(28)、`OptionalSuperTransport`(2)；是 `TShowRoomNdfDeck.UnitPacks` 里的预设牌组。
- **TUnitSpawnInfos**（166）：`Descriptor`、`NbUnitByLevel`、`Position` 93、`SpawnInCompanies` 67、`TransportDescriptor` 28、`FuelRatio` 12、`AmmunitionRatio` 8；属于 skirmish 的 `Mission*List_OnlyForTest`/`EugBListPBaseClass`，不是牌组。
- **TWargameDeckEndOfMissionRules**（5）：`ComboToRebuild`、`TransportsNotToSave`，属于 `TWargameNationDeck`。

## 5. 单位字段 ↔ `TTypeUnitModuleDescriptor` / 公司（副本 / 派生）

| 单位字段 | 对应模块字段 | 关系（全量重算） |
|---|---|---|
| `NameInMenuToken` | TypeUnit 主件 #41576.NameInMenuToken；瘦身 #53656.NameInMenuToken；Company Label.CompanyName | **2204/2204 全等**（T-34 = 32280711575） |
| `MotherCountry` | TypeUnit 主/瘦身.MotherCountry | 2204/2204 全等（T-34=RDA） |
| `UnitTypeTokens` | TypeUnit 主件.Filters[3] | 2086/2163 集合相等；77 个只多 Naval（UnitTypeTokens 0 个 Naval） |
| `ProductionYear` | TypeUnit 主件.Filters[2] | 2163/2163 由年份派生（≤1980 / 1981–85 / ≥1986） |
| `Factory` | 无 | 只在单位；不进 Filters |
| `UnitMovingType` | handler 类；TypeUnit.Filters[4] 的 `Movement:*` | 不逐字拷贝；handler 与 UnitMovingType 配对一致 |
| `TypeUnitValue` / `TypeUnitHintToken` | 只在 TypeUnit 与公司 Label.HintToken | T-34: 4 / 935153265904 (`Cavalry Tank`)；Company Label.HintToken 同值 |
| `CompanyUnit` | TCompanyUnitModuleDescriptor.CompanyDescriptor → Company #53657 | 2204/2204 各配 1 个不同公司（TUniteDescriptor） |
| `Nationalite` | — | 不在 TypeUnit/公司里（只有 8 国单位有） |
| 价格/数量/可见性 | 只在本类 | `ProductionPrice`、`MaxDeployableAmount`、`ShowInMenu`、`MaxPacks` 都无 TypeUnit 副本（TypeUnit 无价格） |

T-34 主件 `#41576` 的 `Filters`：1 = `543605503591310869`（Cavalry tank）；2 = `62505953911361`（1980 and less）；3 = 4 个 UnitTypeTokens；4 = `543605514563610379` Movement: Tracked、`8493836045710046` Trait: [HEAT]、`8493836048655070` Trait: [STAT] Stationary ×2。

**公司**（TCompany 深档，t34 快照）：#53657 `Company_T34_85M`（TUniteDescriptor），8 条模块：UnitListCompany #58979（直挂；NbUniteInCompagnieToSpawn=1、Max=4、MergeRadius 26000、Spacing 4000）、Label selector #70656→#87907（CompanyName=32280711575、HintToken=935153265904）、TargetManager #81172、StateEngine #81173、ModernWarfareOrderable #81174、GroupableUnit #81175、IAStratModule #34723、Selection #34432。命令/编制数据都在这里，**不在**本类。

## 6. T-34 #19914 全字段值（30 填 / 35 声明）

| 属性 | 值 | 备注 |
|---|---|---|
| `_ShortDatabaseName` | `Descriptor_Unit_T34_85M` | |
| `ClassNameForDebug` | `Unit_T34_85M` | |
| `DescriptorId` | `00000000000000000000000023070000` | 末 u32=1827 |
| `Modules` | **25 条** | 见 §3.3 |
| `StickToGround` | True | |
| `ManageUnitOrientation` | True | |
| `HitRollSizeModifier` | 0.05 | |
| `DeathExplosionAmmo` | → #20901（TAmmunition） | 1,220 单位共享 |
| `IconeType` | 1 | |
| `PositionInMenu` | 1 | |
| `NameInMenuToken` | 32280711575 | KPz T-34/85M |
| `AliasName` | `KPz T-34/85M` | |
| `Category` | 3 | |
| `AcknowUnitType` | 22 | Tank |
| `TypeForAcknow` | 108 | Armor |
| `Nationalite` | 1 | |
| `MotherCountry` | `RDA` | |
| `ProductionYear` | 1969 | → 1980 and less 桶 |
| `MaxPacks` | 2 | |
| `Factory` | 9 | 坦克 |
| `ProductionPrice` | `[15,15,15,15,15]` | 购买价 15 |
| `MaxDeployableAmount` | `[0,24,18,0,0]` | Trained 24 / Hardened 18 |
| `ShowInMenu` | `[true,true,true,true,true]` | |
| `ProductionTime` | 10 | |
| `CoutEtoile` | 1 | |
| `TextureForInterface` | → #28613 TUIResourceTexture；`GameData:/Assets/2D/Interface/Common/UnitsIcons/PACT/T34_85M.png` | |
| `TextureMotherCountryForInterface` | raw TRAN 80（语义 = RDA 旗；+8=88） | core 直查会显示 SWE |
| `UnitTypeTokens` | 976660035166、976660060122、4000399501350027、4000399303472732 | Motorized, Support, Mechanized, Armored |
| `UnitMovingType` | 5 | 履带；handler #36088 |
| `VitesseCombat` | 2600.0 | 50 km/h；handler.Maxspeed 也 2600 |
| `UpgradeRequire` | 缺省 | 无升级链 |
| `TextureTransportForInterface` | 缺省 | |
| `IsPrototype` | 缺省 | |
| `HitRollECMModifier` | 缺省 | |
| `Key` | 缺省 | |

T-34 的 `UnitTypeTokens` 与主件 `Filters[3]` 4 个完全相同（无 Naval）。`MotherCountry`、`NameInMenuToken` 与主/瘦身 4 份全等。公司 Label 见 §5。

## 7. 共享、克隆、改名（对象页配方）

### 7.1 克隆整单位（rd_mod AWACS/J20 实测做法）

1. **选 donor**（同 archetype；本表给 T-34 路径）。克隆 unit 本体；用工具的 `clone` 生成**新的 16 字节 DescriptorId**（不要复制）。
2. 改名：`ClassNameForDebug='Unit_<新后缀>'`、`_ShortDatabaseName='Descriptor_Unit_<新后缀>'`（保持 `Descriptor_`+ClassName 的 2204/2204 规则）。
3. 身份/显示：在 `.dic` 写新名字 hash（或先用现成 hash 试验）；把 **unit.NameInMenuToken、TypeUnit 主件、TypeUnit 瘦身件、Company Label.CompanyName** 四处设一致；`MotherCountry` 改 unit + TypeUnit 主/瘦身 + 国旗 TRAN（抄同国 donor）；`AliasName` 可不动。
4. 牌组：`Factory`、`ProductionYear`(+TypeUnit 主件.Filters[2])、`ProductionPrice[0]`（其余 4 项照抄 donor）、`MaxPacks`、`MaxDeployableAmount`、`ShowInMenu`、`UnitTypeTokens`(+TypeUnit 主件.Filters[3])、`ProductionTime`、`CoutEtoile`（可选）。
5. 模块：**只克隆被修改的那条链**。T-34 例子：身份链 = selector #28609 + filter #41575 + 主件 #41576 + 瘦身 #53656（共享 filter #34407 不能动）；武器链 = selector #28612 + #41579 + 炮塔 #53659/#53660 + 挂载 + 弹药（逐层 clone）。把克隆 unit 的 `Modules` 同槽值指向新对象。
6. 公司：克隆 Company #53657（TUniteDescriptor）与它的 8 条模块链；改 CompanyUnit 模块 #41577.CompanyDescriptor 指向新公司。还要克隆 CompanyUnit selector #28610 / #41577 本身（T-34 私有）。详见 `TCompanyUnitModuleDescriptor` 深档。
7. 注册：新 unit id 要进 **TAllUnits.PlayableUnits** 与 **TShowRoomDeckSerializer.OtanUnitIds / PactUnitIds**（同国侧），并保证 `$/GFX/Everything` 有 `Descriptor_Unit_<新>`、`Descriptor_Company_<新>` 的 EXPR 导出路径（rd_mod 的 J20/AWACS 都这样做）。
8. 先 `/unit` 校验，再按 §12 单测；不要批量/原地改共享对象。

### 7.2 改名（最少 4 处 + .dic）
`unites.dic` 新 hash → `unit.NameInMenuToken` + **TypeUnit 主件** + **TypeUnit 瘦身件** + **Company Label.CompanyName**。T-34 的四份都是 32280711575；只改 unit 会出现「军械库列表/卡面/地图标签」有的新有的旧（UNITSOL-T8 验证）。公司 Label 的 `HintToken` = TypeUnit.TypeUnitHintToken（不是名字）。`AliasName` 非主显示名，rd_mod 的改名配方不写它。11 组原版 unit 共享同一个 NameInMenuToken（如 `Unit_Ferret_Entac_ANZ`/`_SA`、`Unit_Rover_ANZ`/`Unit_Rover_Recon_SA`、`Unit_F14_Tomcat`/`_Army`…）——共享名字 hash 是原版就有的事。

### 7.3 哪类对象共享、何时必须 clone（T-34 实测数）
- **总是要 clone（共享）**：T-34 的 17 个共享 selector（见 §3.5）、Flags #20917(626)、LinkTeam #20864(2587)、Debug #20881(2227)、Transportable #21209(182)、DeathExplosionAmmo #20901(1220)。虽然多数 Default 描述符只被 1 条 selector 引用（如 T-34 的 Damage selector #21116 → Default #34656 只有 1 条入边），但 selector #21116 本身被 28 个单位共享 → 克隆 selector 时必须连 filter 与 Default 描述符一起克隆。
- **默认唯一可改**：unit 自身字段（本类无共享实例）、T-34 的 TypeUnit 主/瘦身/filter #41575/selector #28609、CompanyUnit #28610/#41577、WeaponManager #28612/#41579、ApparenceModel #28611、公司 #53657 与它 8 条链（公司本体不共享，但公司模块如 UnitListCompany #58979 被 1,520 家公司共享——要改也要 clone）。
- 判定共享最快的办法：看 `TModuleSelector.Default` 的入边（`core/ndf_explore.py` 或 `assemble_model.py check`）；入边 >1 就别原地改。

## 8. `/unit` 对象页怎么用

- 打开 `Unit_T34_85M #19914`：页头 = 类名 + 对象名 + `#19914`；**直属属性** = 本类 35 个（全部可改；JSON 的 `key_fields` 正好 35 条，逐条有 meaning/typical/edit_tip；可分组显示：身份/显示、牌组、机动、引用）。
- **模块表**：按 `Modules` 的 0-based 顺序显示 25 条（槽名 → 目标 #id / 类 / selector 或直挂）；点击 `TModuleSelector` 进入「模块页」看 `ControllerName` / `Selection` filters / `Default`；点 `Default` 再进入最终模块（如 WeaponManager #41579），继续沿它的对象引用点下去（炮塔 → 挂载 → 弹药）。
- **添加模块**：选 controller + 模板模块，克隆 selector(+filter)+Default（或直挂描述符），把值加到 `Modules` 的合适槽名；**不要重复槽名**；原版 21 个全勤槽不要删；若新 controller 类型无原版样本，不要自造字符串。
- **删除模块**：移除 Modules 对应槽并删掉仅被本链引用的对象（不要删共享对象）。`GhostManager`/`Cadavre` 的默认模块存在 filter.Descriptor，不在 Default。
- **克隆此单位**：见 §7.1（unit→TypeUnit 主/瘦身→Company→CompanyUnit→…）。
- **改属性**：直接改 35 个直属字段文本/数字/数组（`ProductionPrice`/`MaxDeployableAmount`/`ShowInMenu` 是 5 项数组，不是单个数字）；保存前确认类型与长度。`Texture*`/`DeathExplosionAmmo`/`UpgradeRequire` 是 ObjectReference，用「引用」控件，不要手输 id 文本。
- **校验提示**：字段名必须在本类 35 中；Modules 无重复槽名；对象引用存在；共享对象不应被原地改；单位/TypeUnit/Company 三处副本一致。

## 9. 坑（19 条）

1. **共享模块先 clone**：T-34 20 个 selector 中 17 个共享（数字见 §3.5）；直挂 Flags/LinkTeam/Debug/Transportable 等也共享。原地改 = 改全库。
2. **`ProductionPrice` 不是「占位 15」**：只认 `[0]`；后面 4 项是旧数据。别用 `units.csv` 的 `price`（=五项之和，T-34 75 ≠ 15）；`max_deploy` 只是 max。
3. **`ShowInMenu` 不是老兵等级**：300 个 `(T,F,F,F,F)` 单位仍有非零 `MaxDeployableAmount[1..4]`；Toolkit 的说法与数据冲突；社区只证实 index0 的军械库可见性。
4. **改名要 4 处同步**：unit/TypeUnit 主/瘦身/Company Label + .dic；`MotherCountry` 3 处 + 国旗；`ProductionYear` ↔ Filters[2]；`UnitTypeTokens` ↔ Filters[3]。原版 2204/2204 与 2163/2163 的等式别打破。
5. **`Nationalite` 只 8 国有**：URSS/POL/RDA/CHI/NK/TCH/YUG/FIN（905 个=1）；不要给其余 15 国补 0/1。
6. **`StickToGround` 含 32 艘舰**：它 = LandVehicle handler 全集（1663）；`ManageUnitOrientation` = 非步兵全集（1832，372 步兵缺省）。别用“地面/步兵”直觉去补。
7. **`VitesseCombat` 不是移动速度权威**：≠Maxspeed 常见；固定翼全 16900；算续航用 handler.Maxspeed；改速两处一起。
8. **`DeathExplosionAmmo` #20901 共享 1,220 单位**：改弹药 = 改它们的死亡爆炸；要 clone TAmmunition 或清零。
9. **`UpgradeRequire` 方向新→旧、无二叉**：787 个目标入度全 1；不要造环；T-34 无升级链。
10. **`DescriptorId` 不是对象 id、也不是名字哈希**：T-34 末 u32=1827；克隆必须新 16B；别复制它单位。
11. **国旗 TRAN 下标坑**：`core/ndf.py` 的 `N.trans[v]` 对本字段疑偏移 +8（T-34 raw 80→SWE 而 +8=88→RDA；23 国全 +8 一致）；用 MotherCountry 判国家，不要相信直接解出的国旗名。
12. **`AliasName` 不是主显示名**：只 875/1626 与 .dic name_en 全等；rd_mod 改名不写它。
13. **`IsPrototype` 无法照字面用**：334 个全 True、全在 PlayableUnits、有 token 与价格；schema『不能用全局牌组』与数据不符；rd_mod 会把要作战的单位设 False。
14. **本类 ≠ TUniteDescriptor**：公司（Company_*）是 2,227 个 TUniteDescriptor；把 CompanyUnit.CompanyDescriptor 指到 AuSol 单位会错。TUniteDescriptor 还有 360 Missile/23 FOB/14 Smoke/8 Fire/9 杂项。
15. **别删 21 个全勤槽**：18 selector + Flags/LinkTeam/Debug；原版最少 24 条；缺了行为未测。
16. **`Factory=14` 不是原版页签**：rd_mod AWACS 实验用；原版只 3/6/7/8/9/10/11/12/13。
17. **id vs DescriptorId 两套；EXPR 导出**：新 unit/公司要 `$/GFX/Everything` 路径 + 名单登记（rd_mod 经验）。新对象必须可达。
18. **2 个隐藏单位**：HEMTT_E3、Mirage_IIIE2Z_SA 是仅有的不在 PlayableUnits 的；Mirage 仍在 Otan，HEMTT 不在两边。别擅自补。
19. **`ManageUnitOrientation` vs `AutoOrientation`**：两个不同字段（前者在单位，后者在 Damage 模块 #34656）；别混。手册对前者两种解释冲突。

## 10. 关键证据（本轮复算，全部只读）

- 2,204 个 `TUniteAuSolDescriptor`（class_id 81），375 类 / 126,019 对象；`TUniteDescriptor` 2,641 = 2,227 Company + 360 Missile + 23 Building + 14 Smoke + 8 Fire + 9 杂项。
- 35 个声明属性填充（本轮 = schema_reference）：18 个 2,204/2,204；`DeathExplosionAmmo`/`ProductionPrice` 2,202；`MaxPacks` 2,193；`UnitTypeTokens` 2,176；`ProductionYear` 2,171；`ProductionTime` 1,925；`CoutEtoile` 1,835；`ManageUnitOrientation` 1,832；`StickToGround` 1,663；`AliasName` 1,626；`HitRollSizeModifier` 1,040；`TextureTransportForInterface` 1,017；`Nationalite` 905；`UpgradeRequire` 787；`IsPrototype` 334；`HitRollECMModifier` 221；`Key` 13。
- T-34 30/35；缺 5（UpgradeRequire、TextureTransportForInterface、IsPrototype、HitRollECMModifier、Key）；25 条模块逐条 ids 见 §3.3。
- 名字：`_ShortDatabaseName == 'Descriptor_'+ClassNameForDebug` 2,204/2,204；两列各自 2,204 唯一；`DescriptorId` 2,204 唯一（末 u32 1000–2494，T-34 1827；1,495 个首 3 word 为 0，709 个第二 word∈{3,4,5,7,11,13}）；对象 id 全部不同。
- Modules：55,916 = 45,138 selector + 10,778 direct；长度分布见 §3；35 种槽（21 全勤/14 按需）；无重复槽名；8,614 selector（7,887 个入度 1；最大 2,204）；直挂 2,269 distinct；18 个全勤 selector + Flags/LinkTeam/Debug。
- 入边 11,727（8 类、15 个类属性对；逐条见 §4）；PlayableUnits 2,225（2,202 AuSol + 23 FOB，缺 2）；Otan 1,499（1,482+17）/Pact 982（973+9），重叠 252，并集 2,203；TLimitationPerUnit 3,881 个→1,008 个不同 AuSol；TransportList 932→189 个运输单位；TUnitSpawnInfos 166（描述符 21 个不同）；ShowRoomNdfDeckPack 160；WargameDeckEndOfMissionRules 5。
- UpgradeRequire：787 边 / 787 目标 / 入度最大 1 / 深度 1:520,2:216,3:47,4:4 / 无环 / 267 个目标自身也有 / 最长链 M1A2→M1A1HA→M1A1→M1IP→M1。
- ProductionPrice：2,202 填 / 318 模式 / [0] 42 个值（1–500）/ 240 uniform / 1,136 首>后 / 826 首<后 / 缺 2 驳船；ShowInMenu 4 模式 1863/300/39/2。
- 副本：NameInMenuToken/MotherCountry ↔ TypeUnit 主+瘦身 2204/2204；Filters[2] ↔ ProductionYear 2163/2163；Filters[3] ↔ UnitTypeTokens 2086/2163（77 个只多 Naval）。
- T-34 旗帜：raw=80 → `N.trans[80]`="…Flag_SWE"、`N.trans[88]`="…Flag_RDA"；23 国 `raw+8` 与旗名 23/23 一一对应（raw 67..89 → 旗 75..97）。
- `data/schema/units.json` 的 `name_en` 用 .dic 解开（T-34 → KPz T-34/85M）；`units.csv` 由 `core/export_units.py` 生成，其 `price`=sum(ProductionPrice)、`max_deploy`=max(MaxDeployableAmount)（本轮核实）。
- 范围：2,204 个全部入统计、无抽样；脚本只在 `%TEMP%`、只读 NDF；未改 NDF/游戏。

## 11. 开放问题（`open_questions`；详见 JSON）

1. `ShowInMenu` 5 个布尔的分工；Toolkit「veterancy levels」与数据冲突；社区只钉死 index0。→ UNITSOL-T2。
2. `ProductionPrice[1..4]` 是否完全无消费者；240 个全等、1,136 首>后、826 首<后如何解释。→ T1。
3. `VitesseCombat` 的运行时角色（上限/战斗速度/AI/占位）；固定翼全 16900；与 Maxspeed 不一致的 499 个单位。→ T4。
4. `ManageUnitOrientation`：Shift+拖拽位置朝向 vs 车体补位；与 AutoOrientation 的关系。→ T5。
5. `IsPrototype` 实际效果（『不能用全局牌组』与 334 个全在名单/有 token 矛盾）。→ T6。
6. `HitRollSizeModifier`/`HitRollECMModifier` 的精确公式/符号；ECM 为何无直升机、73 个固定翼也空。→ T10。
7. `Nationalite` 缺失是否等于 0/NATO；为何只 8 国、FIN/YUG 有而 SWE 无；影响语音/旗/牌组池？→ T14。
8. `TextureMotherCountryForInterface` 的 TRAN +8 偏移根因（是 core/ndf.py 的读取问题还是 TransTableReference 的统一基址？跨类同样疑偏移）。→ T15。
9. `DescriptorId` 第二个 u32 的含义（1,495 个 0；709 个 ∈{3,4,5,7,11,13}）。
10. `CoutEtoile`/`PositionInMenu`/`Key`/`Category` 是否真的无消费者；`Key` 的 13 个 ASCII 字母规律未解；PositionInMenu 与牌组顺序不符。
11. `ModuleCopies` 这个说法：本库无此字段/类（375 类 / 1,996 属性，0 条）。
12. 新单位注册最少集合（PlayableUnits / Otan-Pact / EXPR）是否缺一不可？→ T9。
13. 2 个不在 PlayableUnits 的单位（HEMTT_E3、Mirage_IIIE2Z_SA）的历史原因；Mirage 在 Otan 但不可玩？
14. `DeathExplosionAmmo` 缺省回退；UpgradeRequire 的 UI 方向与链；AliasName 的真实消费者。

## 12. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行；本子 Agent 未启动游戏）

| id | 实验 | 想钉死 |
|---|---|---|
| UNITSOL-T1 | T-34 clone：A 只改 `ProductionPrice[0]` 15→35；B 只改 `[1..4]`→200；C 全改 | 是否只有 [0] 生效、后 4 项是否无消费者 |
| UNITSOL-T2 | T-34 clone + HEMTT_E3 clone：`ShowInMenu` 改 5 种模式；HEMTT 仅 index0→True | 5 个布尔各自的作用；Armory 可见性 |
| UNITSOL-T3 | T-34 clone：只在 unit.UnitTypeTokens 加/删 Naval、Armored；只在主件 Filters[3] 加/删 | 牌组特化资格读哪边（或都读） |
| UNITSOL-T4 | T-34 clone：A 只 Maxspeed 2600→5200；B 只 VitesseCombat→5200；C 都改；D 原样 | VC 与 Maxspeed 谁是速度/是否限速 |
| UNITSOL-T5 | T-34 clone：ManageUnitOrientation True→False；删除；另做炮塔出界/Shift 拖拽 | 语义冲突定案 |
| UNITSOL-T6 | T-34 clone 设 IsPrototype=True；2S15 Norov clone 设 False | IsPrototype 的实际效果 |
| UNITSOL-T7 | T-34 clone 设 UpgradeRequire→旧坦克；再克隆一个 3 级链；试环 | 升级箭头/右侧显示/环 |
| UNITSOL-T8 | T-34 clone 依次改 unit→主件→瘦身→CompanyLabel 的 NameInMenuToken | 各 UI 读哪一份名字 |
| UNITSOL-T9 | T-34 clone：不注册 / 只 PlayableUnits / 只 Otan / 都注册 / +EXPR | 新单位出现所需的最少注册 |
| UNITSOL-T10 | T-34 clone Size 0.05→0.1/−0.2；飞机加 ECM 0→−0.3 | 命中公式的方向/幅度 |
| UNITSOL-T11 | 改共享 #20901 的 SuppressDamages；再 clone 改 0 | 确认共享；死亡爆炸效果与静音法 |
| UNITSOL-T12 | T-34 clone Factory 9→8；再试 Factory=14 | 页签归属；14 是否有效 |
| UNITSOL-T13 | T-34 clone ProductionYear 1969→1990，只改/同步 Filters[2] | 年代筛选读哪边 |
| UNITSOL-T14 | T-34 clone 删 Nationalite；US clone 加 1 | Nationalite 影响（语音/旗/池） |
| UNITSOL-T15 | T-34 raw TRAN 80→88（或 US 77），不动/同步 MotherCountry | +8 偏移是不是读取问题 |

## 13. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）；`data/reports/schema_reference.json` → TUniteAuSolDescriptor（35 行）。
- `data/ndf/everything.ndfbin`（375 类 / 126,019 对象全量重算）；`data/schema/units.json`、`units.csv`（name_en = .dic；本轮校正 price/max_deploy 口径）。
- 旧浅层：`docs/modules/00-overview.md`、`01-weapons.md`（WeaponManager 2,008）、`02-defense.md`、`03-visual.md`、`04-move-sense.md`（MouvementHandler/Fuel）、`05-identity-logic.md`（TypeUnit/CompanyUnit/Flags/LinkTeam/Debug/Position/Selector/IAStrat/StateEngine）、`06-misc.md`（Transportable/Transporter/CommandManager/Flare）。
- `docs/UNIT_AUTHORING_GUIDE.md` §1.2/§3.1–3.3（T-34 字段、25 条模块、21 全勤）、§4–§5；`docs/NDF_DATA_GRAMMAR.md` §1.4/§2/§4.5–4.7；`docs/UNIT_SCHEMA.md`；`docs/NDF_WEAPONS.md`；`docs/TABLE_EDITOR.md`（ProductionPrice 5 项编辑实测）。
- 深档：`TTypeUnitModuleDescriptor`（主/瘦身、Filters 4 轴）、`TCompanyUnitModuleDescriptor`（Company 链）、`TModuleSelector`（20 + 5、共享）、`TWeaponManagerModuleDescriptor`、`TAmmunition`、`TModernWarfareExperienceModuleDescriptor`（price 与 promotionThreshold）、`TMouvementHandlerLandVehicleDescriptor` / `TMouvementHandlerHelicopterDescriptor` / `TMouvementHandlerAirplaneDescriptor`（VC）、`TTurretUnitDescriptor` / `TTurretTwoAxisDescriptor` / `TModernWarfareDamageModuleDescriptor`（ManageUnitOrientation 冲突、AutoOrientation）、`TModernWarfareHitRollRule`、`TVisibilityModuleDescriptor`、`TFuelModuleDescriptor`、`TTransportableModuleDescriptor`、`TApparenceModelModuleDescriptor`、`TUIResourceTexture`。
- 社区：WGRD-Mod-Toolkit `parameters/units.md`、`decks.md`、`values-and-ownership.md`；rd_mod `DATA_MODEL.md` L117–130（字段表、Factory、UpgradeRequire、5 档）、`PRICE_MODEL.md`、`tools/editor/model.py`（只改 ProductionPrice[0]、VitesseCombat 显示）、`tools/runtime/awacs/build_data.py`（新单位配方）、`fpv/build_data.py`（隐藏单位）、`equipment_polish/build_data.py`（IsPrototype=False）。
- 3DMGAME 2014 教程（字段英文说明）：https://bbs.3dmgame.com/thread-4176597-12-1.html —— MaxDeployableAmount=老兵等级可用量；ShowInMenu=军械库可见性；ProductionPrice 只首项有效；PositionInMenu 疑似旧排序。
- 红龙修改手册：https://www.cnblogs.com/fengmao31/p/13908291.html（恢复隐藏单位：ShowInMenu 第一项 True + TypeUnit 套同型；改国籍注意）。
- ResidentMario/wargame-data：https://github.com/ResidentMario/wargame-data（Rookie..Elite 数量、Price、MaxPacks、ProductionTime、UpgradeFrom、IsPrototype、AutoOrientation 说明）。
- TK3600 cheat sheets（ShowInMenu=True 的隐藏单位案例；token 7 hash）。
- `archive/shelved/reverse_engineering/re_rtti.txt` 行 6405–6406（TUniteDescriptor / TUniteAuSolDescriptor @IA@Eugen）；`archive/shelved/docs/FIELD_GLOSSARY.md`。
- 搜索关键词：`TUniteAuSolDescriptor`, `ProductionPrice`, `ShowInMenu`, `MaxDeployableAmount`, `VitesseCombat`, `ManageUnitOrientation`, `MotherCountry`, `NameInMenuToken`, `Factory`, `UnitTypeTokens`, `PositionInMenu`, `CoutEtoile`；无官方引擎源码级字段说明。

## 附录 A · 11 组同名（NameInMenuToken 相同）的单位

| hash | 单位 |
|---:|---|
| 300298043360493158 | Unit_Ferret_Entac_ANZ, Unit_Ferret_Entac_SA |
| 126782784976420 | Unit_Rover_ANZ, Unit_Rover_Recon_SA |
| 484088156440467889 | Unit_ProtoBatal_OTAN, Unit_ProtoBatal_PACT |
| 206339163709780189 | Unit_AS350B_A22_Squirrel_ANZ, Unit_AS350_NOR |
| 51802584882794 | Unit_Alouette_III, Unit_Alouette_III_SA |
| 525531649965534374 | Unit_SA_330H_Puma, Unit_SA_330H_Puma_SA |
| 1109297055317 | Unit_CL_13B_Mk_6_Sabre_SA, Unit_F86F_ROK |
| 4512772415719865 | Unit_F14_Tomcat, Unit_F14_Tomcat_Army |
| 427472737212793902 | Unit_Mig21Bis_Fin, Unit_Mig21Bis_Fishbed |
| 427472745872955932 | Unit_Mig29_POL, Unit_Mig29_RDA |
| 7840268 | Unit_Su7B_CZ, Unit_Su7_B |

## 附录 B · 国旗 TRAN 下标：raw → 国家（正确旗 = raw+8）

| 国家 | raw | +8 → 旗名 |
|---|---:|---|
| TCH | 67 | CommonTexture_MotherCountryFlag_TCH |
| POL | 68 | …_POL |
| URSS | 69 | …_URSS |
| FR | 70 | …_FR |
| CAN | 71 | …_CAN |
| SWE | 72 | …_SWE |
| HOL | 73 | …_HOL |
| ANZ | 74 | …_ANZ |
| ITA | 75 | …_ITA |
| UK | 76 | …_UK |
| US | 77 | …_US |
| NK | 78 | …_NK |
| ISR | 79 | …_ISR |
| RDA | 80 | …_RDA（T-34） |
| SA | 81 | …_SA |
| CHI | 82 | …_CHI |
| FIN | 83 | …_FIN |
| YUG | 84 | …_YUG |
| RFA | 85 | …_RFA |
| DAN | 86 | …_DAN |
| ROK | 87 | …_ROK |
| NOR | 88 | …_NOR |
| JAP | 89 | …_JAP |

> 该表由 `MotherCountry` 组 × `MotherCountryFlag_*` 的 23 个名字匹配得到（23/23）；直接 `N.trans[raw]` 在这 23 行上全部错位（例：raw 80→SWE、raw 69→MaterialInterface2D_Blend）。原因待查，见 open_questions #8。

## 附录 C · 其它可复核事实

- `Factory` 页签：3 后勤 / 6 步兵 / 7 空军 / 8 车辆 / 9 坦克 / 10 侦察 / 11 直升机 / 12 海军 / 13 支援（旧档 UI 实测）。
- `AcknowUnitType` 枚举名（来自 TAcknowUnitDescriptor 的 .ogg 文件名）：12 LiInf、15 AirSup、16 Multirole、17 GroundAtk、18 SEAD、22 Tank、23 Vehicle、24 Reco、25 Logistic、26 Command、27 AttackHeli（单位侧常指固定翼）、28 Engineers、29 Transport、30 MissileAA、31 CanonAA、32 ArtShell、33 LiInf、34 SFInf、35 ArtRckt、36 ATInf、37 Logistic、38 Vehicle、39 Tank、40 LiInf、41 Buffalo、42 MissileAA。
- `TypeForAcknow` 8 值：16 Supply Truck、101 Ground vehicles、105 Aircraft、108 Armor、109 Recon、119 Artillery、123 Anti-Aircraft、125 Infantry。
- T-34 模块里 **没有** 的：MissileCarriage、GroupeCombat、FlareModule、Transporter、AttacheAeroport、HeliApparence、CommandManager、TurretSkeleton、Supply、Capturable（它是有炮塔的坦克但炮塔在 WeaponManager 的 TurretDescriptorList 里，不是 TurretSkeleton 槽）。
- `TApparenceModelModuleDescriptor` 的 ControllerName 为 `MainApparenceController`（直挂模块自带）；T-34 的 #28611 仅此单位引用。
- `TSelectionModuleDescriptor #34432`：IsSelectable/IsHighlightable 均 True（全库唯一）。
- 本轮没有修改任何 NDF/游戏文件；脚本只读 `data/ndf/everything.ndfbin`、`data/reports/schema_reference.json`、`data/schema/units.json` 与本目录文档。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- Web：https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（ShowInMenu=True 让隐藏单位出现；UnitTypeTokens 7 hash）
