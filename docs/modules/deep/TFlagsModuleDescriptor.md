# TFlagsModuleDescriptor — 初始 Flag 位集合（深度档案）

> 状态：**needs_test**（结构 / 引用 / 计数 = 确定；编号语义 = 部分确定、多数待实验）· 置信度：**推测**  
> 数据基准：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象，Build 131544），全部计数为本轮重算；样本 `Unit_T34_85M #19914`。  
> 机器可读版：[TFlagsModuleDescriptor.json](../../../data/modules/deep/TFlagsModuleDescriptor.json) · 作者 deep-flags · 2026-12-21

## 1. 一句话 & 它做什么

**`TFlagsModuleDescriptor` 是单位 `Modules['Flags']` 的直挂「初始 flag 模板」：只有 `ControllerName` 和 `InitialFlagSet` 两个字段。全库 20 个对象 = 20 套 flag 编号集合；T-34 用 `#20917`，626 个单位共用。** 这些编号会被引擎装进 128-bit 位集，参与武器目标资格（`flag57`）、目标分类 / 射程通道（`101/98/99/109/110`）以及一堆尚未命名的状态判断。

```text
TUniteAuSolDescriptor #19914 (Unit_T34_85M)
  Modules[1]  key = "Flags"  ──►  TFlagsModuleDescriptor #20917   （直挂，无 TModuleSelector）
                                    ControllerName  = "FlagsController"
                                    InitialFlagSet  = [24, 43, 10, 22, 41, 50, 53, 57, 55]
```

- **只挂单位**：2,593 条入边全是各类单位 `Modules` 列表里 key 为 `Flags` 的值；**0 个 TModuleSelector 指向它**，也没有任何其它属性引用它。
- **20 套模板**：12 套给 2,204 个 `TUniteAuSolDescriptor`；7 套给 388 个 `TUniteDescriptor`（FOB、普通导弹、反舰导弹、假目标、ghost、VictoryPoint）；1 套给 `TUniteDescriptorBarycentre`。20/20 被引用，每套 1–626 条。
- **不是 NDF 位掩码**：`InitialFlagSet` 是 **flag 编号表**（元素 UInt32，全库 34 个不同编号，1..110），不是 `1<<N`。引擎内部的 `TFlagSet` 才是 4×32-bit 位集：编号 N → word `N>>5`、bit `N&31`。
- **社区现状**：ResidentMario 的内部手册写到这一节只有一句 `Uknown.`；Toolkit 参数文档没有 Flags；网上没有公开的编号→语义表。本档案里可证的编号语义主要来自仓库内 rd_mod 的 EXE 调查（57 / 109 / 101 / 99 / 110 / 98），再加上全库数据等价关系。

## 2. 两个声明属性（全部）

| 属性 | 声明类型 | 填充 | 含义 / 实测 |
|---|---|---|---|
| **`ControllerName`** | TableString | 20 / 20 | 控制器类型名。19 个 `FlagsController`（2,592 条引用）；1 个 `VictoryFlagsController` → `#114267`（VictoryPoint）。**不等于槽名**：槽 key 固定是 `Flags`。 |
| **`InitialFlagSet`** | List&lt;UInt32&gt; | 20 / 20 | flag 编号列表；元素类型实测 UInt32，不是 Int32。20 套互不相同；长度 1–12；套内无重复；次序非升序（追加式）。全库并集 34 个 ID：1,2,4,10,14,17,21,22,24,33,34,38,41,42,43,50,53,55,57,58,67,78,97,99,100,101,102,103,104,105,107,108,109,110。 |

> 20 个对象都没有 `ClassNameForDebug`；表页/对象页里没有名字，只能靠 id 或所属单位认。  
> **位布局**：`flag57 → word1 bit25`（0x02000000）、`flag109 → word3 bit13`（0x2000）有 EXE 指令证据；其余按同一公式推得。以 T-34 `#20917` 为例，4 个 word 为 `0x01400400 / 0x02A40A00 / 0x00000000 / 0x00000000`。

## 3. 20 套 `InitialFlagSet` 全表（谁用哪套）

| #id | n | 引用者 · 槽位 | 用途（实测构成） | InitialFlagSet（原序） | 代表单位 |
|---:|---:|---|---|---|---|
| `#20859` | 171 | TUniteAuSolDescriptor×171 · idx1 | 炮兵/远程反舰导弹支援：165 Factory13 炮兵/MLRS/迫击炮 + 6 辆 Factory12 岸基反舰导弹车(moving 3) | `[24, 43, 1, 10, 22, 41, 50, 53, 57]` | Unit_2S3_Akatsiya, Unit_2S19_MstaS, Unit_M109, Unit_M270_MLRS, Unit_2S7_Pion, Unit_BAL_SSM, Unit_Type_88_SSM, Unit_152mm_SpGH_Dana |
| `#20887` | 345 | TUniteAuSolDescriptor×345 · idx1 | 防空 / 侦察 / 补给 / 支援车辆（通用 base8） | `[24, 43, 10, 22, 41, 50, 53, 57]` | Unit_2K12_Kub, Unit_2K22_Tunguska, Unit_9K33_OSA, Unit_9K37_Buk, Unit_FlakPz_Shilka, Unit_Ural_4320, Unit_M35_Cargo, Unit_Buffel_APC_SA, Unit_HEMTT_E3 |
| `#20917` | 626 | TUniteAuSolDescriptor×626 · idx1 | 主战坦克与装甲/机械化车辆（Factory 8+9；T-34 在本套） | `[24, 43, 10, 22, 41, 50, 53, 57, 55]` | Unit_T34_85M, Unit_T34B, Unit_T34_85M1, Unit_BMP1, Unit_BMP2, Unit_M1_Abrams, Unit_T72M, Unit_AMX_30B |
| `#20991` | 23 | TUniteAuSolDescriptor×23 · idx1 | 指挥步兵班（步兵 + 108 指挥） | `[24, 43, 10, 22, 41, 42, 50, 53, 57, 14, 108]` | Unit_2eme_REP, Unit_US_CMD_squad, Unit_URSS_CMD_squad, Unit_ANZ_CMD_Squad, Unit_Hapak, Unit_CAN_CMD_squad, Unit_CHI_CMD_squad, Unit_CMD_Squad_SA |
| `#21009` | 349 | TUniteAuSolDescriptor×349 · idx1 | 步兵（含 55 个侦察步兵） | `[24, 43, 10, 22, 41, 42, 50, 53, 57, 14]` | Unit_90_Motorstrelki, Unit_Fallschirmjager, Unit_SAS, Unit_US_Marines, Unit_Spetsnaz_GRU, Unit_Rangers, Unit_ANZ_Diggers, Unit_Bedouins |
| `#21393` | 113 | TUniteAuSolDescriptor×113 · idx1 | 指挥车辆（全部 CommandManager） | `[24, 43, 10, 22, 41, 50, 53, 57, 108]` | Unit_CMD_Leopard_2, Unit_CMD_T80UK, Unit_BMP1K_KOPA, Unit_BMD1K_URSS, Unit_M1_Abrams_Tuto, Unit_M1025_Humvee, Unit_AVGP_Grizzly_HQ, Unit_AR76_CMD_ITA |
| `#30466` | 4 | TUniteAuSolDescriptor×4 · idx1 | 驳船 / 原型营（TUniteDescriptor，水陆移动 7/8） | `[24, 43, 10, 22, 41, 50, 53, 57, 55, 21]` | Unit_Barge_OTAN, Unit_Barge_PACT, Unit_ProtoBatal_OTAN, Unit_ProtoBatal_PACT |
| `#30482` | 21 | TUniteAuSolDescriptor×21 · idx1 | 小型舰艇 / 快艇 / 两栖舰只（21，moving 9） | `[24, 43, 10, 22, 41, 50, 53, 57, 55, 110, 21]` | Unit_Chamsuri, Unit_Donghae, Unit_Nanuchka_III, Unit_Osa, Unit_Tarantul_III, Unit_Shmel, Unit_Howitzer, Unit_Zippo |
| `#30519` | 11 | TUniteAuSolDescriptor×11 · idx1 | 大型舰艇（11，moving 9，全部 108 指挥） | `[24, 43, 10, 22, 41, 50, 53, 57, 55, 110, 21, 108]` | Unit_Kongo, Unit_Udaloy_II, Unit_Sovremenny, Unit_Najin, Unit_Fremantle, Unit_Oliver_Hazard_Perry, Unit_Hatsuyuki, Unit_Lafayette |
| `#30793` | 246 | TUniteAuSolDescriptor×246 · idx1 | 直升机（246 = 167 HEL + 45 REC + 26 LOG + 8 NAV） | `[24, 43, 10, 22, 41, 50, 53, 57, 99, 100, 107]` | Unit_AH1F_Cobra, Unit_AH64_Apache, Unit_CH47_Cargo_ANZ, Unit_AH64D_Longbow, Unit_A109_CM_ITOW_ITA, Unit_A109_EOA_1_ITA, Unit_A109_EOA_2_ITA, Unit_A129_Mangusta_CBT_ITA |
| `#31041` | 16 | TUniteAuSolDescriptor×16 · idx1 | 指挥直升机（16，全 CommandManager） | `[24, 43, 10, 22, 41, 50, 53, 57, 99, 100, 107, 108]` | Unit_MI_4AVPK, Unit_OH58D_Kiowa, Unit_SA_330B_Puma, Unit_UH1A, Unit_CMD_Lynx_AH1, Unit_MI2D_NK, Unit_Alouette_III_CMD_SA, Unit_HK41_Komandni |
| `#32295` | 279 | TUniteAuSolDescriptor×279 · idx1 | 固定翼飞机（279 = 264 Factory7 + 15 舰载机 Factory12；moving 6） | `[24, 43, 2, 10, 22, 41, 50, 53, 57, 101, 100, 21]` | Unit_A10_Thunderbolt_II, Unit_F14_Tomcat, Unit_Tornado_GR1B, Unit_JH7_Xian_CHI, Unit_CF18_ASW, Unit_A37B_ROK, Unit_A4K_Kahu_ANZ, Unit_A4K_Skyhawk_ANZ |
| `#34305` | 23 | TUniteDescriptor×23 · idx1 | FOB 前进补给基地（23 国） | `[4, 10, 58, 24, 43, 41, 50, 53, 57]` | Building_FOB_ANZ, Building_FOB_CHINE, Building_FOB_FR, Building_FOB_CAN, Building_FOB_CZ, Building_FOB_DK, Building_FOB_FIN, Building_FOB_HOL |
| `#102865` | 328 | TUniteDescriptor×328 · idx1 | 普通导弹 / ATGM / AA 弹（328；有 109，无 10/57，带 78） | `[102, 24, 103, 67, 109, 78]` | Missile_9M113_Konkurs, Missile_9K121_Vikhr, Missile_9M114_Shturm, Missile_HJ8, Missile_9K111M_Faktoriya, Missile_9K111_Fagot, Missile_9K115_Metys, Missile_9K115_MetysM |
| `#103417` | 32 | TUniteDescriptor×32 · idx1 | 反舰导弹（32；有 109/10/57，无 78） | `[102, 24, 103, 67, 109, 10, 57]` | Missile_AGM84_Harpoon, Missile_AM39_Exocet, Missile_AGM119_Penguin, Missile_AS34_Kormoran, Missile_C802_Yingji_82, Missile_AGM119_Penguin_SeaHawk, Missile_AM39_Exocet_Puma, Missile_AM39_Exocet_Sol |
| `#114234` | 1 | TUniteDescriptor×1 · idx0 | BatimentGhost（建筑幽灵） | `[33, 34, 38, 41, 50, 53]` | BatimentGhost |
| `#114237` | 1 | TUniteDescriptor×1 · idx0 | UniteGhost（单位幽灵） | `[33, 41, 50, 53]` | UniteGhost |
| `#114239` | 1 | TUniteDescriptorBarycentre×1 · idx0 | UnitBarycentre（重心对象） | `[97]` | UnitBarycentre |
| `#114264` | 2 | TUniteDescriptor×2 · idx0 | FakeTargetForShowRoom / FakeTargetInGeoDB（假目标） | `[104, 105, 57, 24, 17]` | FakeTargetForShowRoom, FakeTargetInGeoDB |
| `#114267` | 1 | TUniteDescriptor×1 · idx0 | VictoryPoint（胜利点） | `[102]` | VictoryPoint |

**Factory / 移动类型分布**（TypeUnitValue 前几项也列出；`None` 表示该单位没有 TypeUnitValue，或该套不是 TUniteAuSolDescriptor）：

| #id | Factory 分布 | UnitMovingType 分布 | TypeUnitValue（前几） |
|---:|---|---|---|
| `#20859` | SUP 165 / NAV 6 | 5:80 / 3:49 / 8:37 / 7:5 | 22:76 / 26:46 / 23:43 |
| `#20887` | SUP 158 / REC 143 / LOG 40 / VHC 3 / TNK 1 | 3:118 / 5:98 / 8:56 / 7:50 / 2:23 | 7:106 / 11:62 / 8:35 / 15:33 / 10:3 / 9:2 / 25:1 |
| `#20917` | VHC 395 / TNK 231 | 5:303 / 8:136 / 3:91 / 7:70 / 2:26 | 2:197 / 10:117 / 12:90 / 25:40 / 16:37 / 4:27 / 24:9 / 3:7 |
| `#20991` | LOG 23 | 1:23 | — |
| `#21009` | INF 294 / REC 55 | 1:349 | 17:49 / 21:33 / 19:30 / 16:29 / 20:17 |
| `#21393` | LOG 113 | 3:35 / 5:35 / 8:27 / 7:16 | 14:33 |
| `#30466` | NAV 4 | 7:2 / 8:2 | — |
| `#30482` | NAV 21 | 9:21 | — |
| `#30519` | NAV 11 | 9:11 | — |
| `#30793` | HEL 167 / REC 45 / LOG 26 / NAV 8 | 6:246 | 33:72 / 27:52 / 32:44 / 31:31 / 34:26 / 29:15 / 30:6 |
| `#31041` | LOG 16 | 6:16 | 35:16 |
| `#32295` | PLA 264 / NAV 15 | 6:279 | — |
| `#34305` | LOG 23 | — | 1:23 |

**要点：**
- 全部 2,204 个 `TUniteAuSolDescriptor` 都有 Flags，且都在 `Modules[1]`（T-34 的第 2 条）。12 套地面模板**全部含 base8** `[24,43,10,22,41,50,53,57]`；地面 extras 并集 = `{1,2,14,21,42,55,99,100,101,107,108,110}`。
- 7 套 `TUniteDescriptor`：FOB `#34305`（23）、普通导弹 `#102865`（328）、反舰导弹 `#103417`（32）在 `Modules[1]`；BatimentGhost `#114234`、UniteGhost `#114237`、FakeTarget×2 `#114264`、VictoryPoint `#114267` 在 `Modules[0]`。
- 1 套 `TUniteDescriptorBarycentre`：`#114239`（UnitBarycentre，`[97]`，`Modules[0]`）。
- `#20859` 的 `1` 插在 `43` 后（`[24,43,1,10,...]`），说明列表是“历史追加”而非按 ID 排序；语义上按集合读即可。
- `#20887` 是“除炮兵 / 步兵 / 指挥车外”的支援大杂烩：158 Factory13 防空/支援 + 143 Factory10 侦察 + 40 Factory3 补给 + 3 辆 SA APC（Buffel + Casspir×2）+ 1 辆 HEMTT_E3。**`#20887` 没有 `55`。**
- 下文“地面”沿用旧档案对 `TUniteAuSolDescriptor` 的简称（实际含陆 / 海 / 空可购买单位）；“TUniteDescriptor”是其内部实体层（导弹 / FOB / 假目标 / ghost 等）。

## 4. flag 编号字典（34 个；word·bit 为推断的位位置）

| ID | word·bit | 单位数 | 套数 | 语义 / 证据（置信） |
|---:|---|---:|---:|---|
| **1** | 0·1 | 171 | 1 | 171 = 165 个 Factory13 炮兵/MLRS/迫击炮 + 6 辆 Factory12 岸基反舰导弹发射车（UnitMovingType=3：BAL_SSM、Berliet_Exocet、MOBA、Redut_SSM、Rubezh_SSM、Type_88_SSM）。165/171 有 TirIndirect 弹药，但 Factory8 的 AR76_FIROS #18702（TypeForAcknow=119，有间接射击）不带 1 → 不是单纯 TirIndirect。（**数据推断**） |
| **2** | 0·2 | 279 | 1 | 279 = 全部固定翼，与 101 完全同集，且 279/279 ↔ 有 AttacheAeroport 模块。（**数据等价**） |
| **4** | 0·4 | 23 | 1 | 23 = 全部 FOB（TUniteDescriptor），与 58 完全同集，23/23 ↔ 有 Building 模块。（**数据等价**） |
| **10** | 0·10 | 2259 | 14 | 2,259 = 全部 2,204 TUniteAuSolDescriptor + 23 FOB + 32 反舰弹；2,259/2,259 ↔ 有 Damage 模块（普通导弹 102865、ghost、fake、VictoryPoint、Barycentre 都没有）。rd_mod 可拦截化配方把 10 列为要补的位。（**数据等价**） |
| **14** | 0·14 | 372 | 2 | 372 = 全部 UnitMovingType=1 步兵，与 42 完全同集，372/372 ↔ 有 GroupeCombat 模块。（**数据等价**） |
| **17** | 0·17 | 2 | 1 | 只有 FakeTargetForShowRoom / FakeTargetInGeoDB 两个假目标（与 104、105、57、24 同套 #114264）。（**数据推断**） |
| **21** | 0·21 | 315 | 4 | 315 = 全部固定翼 279 + 全部舰船 32（30482 21 + 30519 11）+ 4 艘驳船（Factory12 moving7/8）；315/315 ↔ 有 FlareModule 模块。（**数据等价**） |
| **22** | 0·22 | 2204 | 12 | 2,204 = 全部 TUniteAuSolDescriptor（12 套地面模板共有），2,204/2,204 ↔ 有 CriticModule 模块；TUniteDescriptor 都没有。（**数据等价**） |
| **24** | 0·24 | 2589 | 16 | 2,589 = 有 Experience 模块的 2,587 个 + 2 个 fake target；含全部地面、FOB、两套导弹、假目标；不含两个 ghost、VictoryPoint、Barycentre。（**数据等价**） |
| **33** | 1·1 | 2 | 2 | 两个 ghost（BatimentGhost #114233、UniteGhost #114236）共有。（**数据推断**） |
| **34** | 1·2 | 1 | 1 | 仅 BatimentGhost（建筑 ghost）。（**数据推断**） |
| **38** | 1·6 | 1 | 1 | 仅 BatimentGhost（与 34 同套）。（**数据推断**） |
| **41** | 1·9 | 2229 | 15 | 2,229 = 2,204 地面 + 23 FOB + 2 个 ghost；与 50、53 完全同集；只比“有 Cadavre/CompanyUnit/Debug/GhostManager/Halo 等完整模块”的 2,227 多 2 个 ghost。（**数据等价**） |
| **42** | 1·10 | 372 | 2 | 372 = 全部步兵，与 14 完全同集，↔ GroupeCombat / UnitMovingType=1。（**数据等价**） |
| **43** | 1·11 | 2227 | 13 | 2,227 = 2,204 地面 + 23 FOB；2,227/2,227 ↔ 有 Cadavre、CompanyUnit、Debug、GhostManager、Halo、Inflammable、TargetCoordinatorModule 这 7 个模块的集合。（**数据等价**） |
| **50** | 1·18 | 2229 | 15 | 与 41、53 完全同集（2,229）。（**数据等价**） |
| **53** | 1·21 | 2229 | 15 | 与 41、50 完全同集（2,229）。（**数据等价**） |
| **55** | 1·23 | 662 | 4 | 662 = Factory8/9 的 630 辆中 626 辆（排除 Buffel #18856、Casspir APC #18927、Casspir KCar #18929、HEMTT_E3 #113400）+ 全部 32 艘 UnitMovingType=9 舰船 + 4 艘驳船（Factory12 moving7/8）。不含侦察车、防空车、补给卡车。（**数据推断**） |
| **57** | 1·25 | 2261 | 15 | DA2C70 目标资格位（EXE 0xDA2CFA：flags word1 bit25 = 0x02000000）；2,261 = 有 Damage 的 2,259 + 2 个 fake target；全部地面、FOB、反舰弹 103417、fake target 有；普通导弹 102865、ghost、VictoryPoint、Barycentre 无。（**EXE+数据**） |
| **58** | 1·26 | 23 | 1 | 23 = 全部 FOB，与 4 完全同集，↔ Building 模块。（**数据等价**） |
| **67** | 2·3 | 360 | 2 | 360 = 两种导弹模板并集，360/360 ↔ 有 GuidedMissile 模块。（**数据等价**） |
| **78** | 2·14 | 328 | 1 | 328 = 仅 #102865 普通导弹；反舰弹 103417 无。rd_mod 可拦截化时把 78 删掉并补 10/57/109（原弹已有 10/109 时实际补 57），但未做单 flag 对照 → 语义强推测。（**强推测**） |
| **97** | 3·1 | 1 | 1 | 仅 UnitBarycentre (#114238) 使用，单元素 [97]。（**数据推断**） |
| **99** | 3·3 | 262 | 2 | 直升机目标类 3（B9D2C0 → PorteeMaximaleTBA）；262 = 全部直升机，与 107 完全同集，262/262 ↔ 有 HeliApparence 模块。（**EXE+数据**） |
| **100** | 3·4 | 541 | 3 | 541 = 全部 UnitMovingType=6（279 固定翼 + 262 直升机），完全一致。（**数据等价**） |
| **101** | 3·5 | 279 | 1 | 固定翼目标类 5（B9D2C0 → PorteeMaximaleHA）；279 = 全部固定翼，与 2 完全同集，↔ 有 AttacheAeroport 模块。（**EXE+数据**） |
| **102** | 3·6 | 361 | 3 | 361 = 两种导弹 360 + VictoryPoint 1；此外无其它单位。（**数据推断**） |
| **103** | 3·7 | 360 | 2 | 360 = 两种导弹模板并集，↔ 有 GuidedMissile 模块。（**数据等价**） |
| **104** | 3·8 | 2 | 1 | 仅两个 fake target（与 105、17 同套 #114264）。（**数据推断**） |
| **105** | 3·9 | 2 | 1 | 仅两个 fake target（与 104、17 同套 #114264）。（**数据推断**） |
| **107** | 3·11 | 262 | 2 | 262 = 全部直升机，与 99 完全同集，↔ 有 HeliApparence 模块（是除目标类 99 外的另一个直升机标志）。（**数据等价**） |
| **108** | 3·12 | 163 | 4 | 163 = 113 指挥车 + 23 指挥步兵 + 16 指挥直升机 + 11 指挥大舰；163/163 ↔ 有 CommandManager 模块。（**数据等价**） |
| **109** | 3·13 | 360 | 2 | 弹丸目标类 6（B9D2C0 0xB9D32B：flags word3 bit13 = 0x2000 → PorteeMaximaleProjectile）；360 = 两种导弹并集，↔ GuidedMissile。T-34 不带 109。（**EXE+数据**） |
| **110** | 3·14 | 32 | 2 | 舰船目标类 1（B9D2C0 → PorteeMaximaleBateaux）；32 = 全部 UnitMovingType=9 舰船（30482 21 + 30519 11），↔ moving9。4 艘驳船、T-34 不带。（**EXE+数据**） |

### 4.1 EXE 指令级证据（57 / 109 / 101 / 99 / 110 / 98）

`rd_mod` 的 `weapon_target_probe.py` 锁定了 SHA256 的原版 `WarGame3.exe`（Build 15652829），用精确字节检查确认了两条读取 flag 的指令：

| 地址 | 字节 | 读取 | 含义 |
|---|---|---|---|
| `0xDA2CFA` | `25 00 00 00 02` = `and eax,0x02000000` | flags **word1 bit25** = flag **57** | DA2C70 目标资格检查要求该位 |
| `0xB9D32B` | `25 00 20 00 00` = `and eax,0x2000` | flags **word3 bit13** = flag **109** | B9D2C0 分类函数命中后返回目标类 **6**（弹丸） |

`WEAPON_TARGET_SYSTEM.md` 给出的 B9D2C0 分类顺序（从高到低命中即止）：

| 顺序 | flag | 目标类 | 用哪条射程（TAmmunition 字段） |
|---:|---:|---:|---|
| 1 | 101 | 5（飞机） | `PorteeMaximaleHA` |
| 2 | 98 | 4 | `PorteeMaximaleTBA` |
| 3 | 99 | 3（直升机相关） | `PorteeMaximaleTBA` |
| 4 | 109 | 6（弹丸） | `PorteeMaximaleProjectile` |
| 5 | 110 | 1（舰船） | `PorteeMaximaleBateaux` |
| — | 都不命中 | 2（普通地面） | `PorteeMaximale` |

- **flag98 不在任何 InitialFlagSet**（20 套并集没有 98），但它被分类函数读取；原研究也明确说 flag98/99 的完整状态迁移未跟踪 → 它（很可能）是运行时状态位。
- DA2C70 先检查“对应射程 > 0”并要求 flag57，再走特殊资格与伤害/装甲有效性检查。所以 flag57 看起来是**通用武器目标资格**（至少是所有非弹丸/反舰目标都带的位）。
- 反舰弹可拦截的四件套（WEAPON_TARGET_SYSTEM.md §目标方）：flags 57 + 109、`Position.InGeoDb=True`、有 `Damage` 模块；`flag109` 普通导弹也有，不足以让你能打它。

### 4.2 全库数据等价（强关联，因果未证）

在 2,593 个 flag 持有者上做集合比较，下列是**100% 同集**（不只是相关）：

| flag | 与它完全同集的模块/字段 | 单位数 |
|---:|---|---:|
| 10 | 有 `Damage` 模块 | 2,259 |
| 22 | 有 `CriticModule` 模块 | 2,204 |
| 43 | 有 `Cadavre` / `CompanyUnit` / `Debug` / `GhostManager` / `Halo` / `Inflammable` / `TargetCoordinatorModule`（7 个都同集） | 2,227 |
| 41 = 50 = 53 | 43 的 2,227 + 2 ghost | 2,229 |
| 14 = 42 | 有 `GroupeCombat` / `UnitMovingType=1` | 372 |
| 4 = 58 | 有 `Building` 模块 | 23 |
| 21 | 有 `FlareModule` 模块 | 315 |
| 67 = 103 = 109 | 有 `GuidedMissile` 模块 | 360 |
| 99 = 107 | 有 `HeliApparence` 模块 | 262 |
| 2 = 101 | 有 `AttacheAeroport` 模块 | 279 |
| 108 | 有 `CommandManager` 模块 | 163 |
| 100 | `UnitMovingType=6` | 541 |
| 110 | `UnitMovingType=9` | 32 |

**由集合加减得到的等式：**
- `flag57` = 有 Damage 的 2,259 + 2 个 fake target = **2,261**（fake target 无 Damage 也能被武器选？）。
- `flag24` = 有 Experience 的 2,587 + 2 个 fake target = **2,589**。
- `flag102` = GuidedMissile 360 + VictoryPoint 1 = **361**。
- `flag78` = 仅 328 个普通导弹（`#102865`）；反舰弹 `#103417` 没有。
- `flag55` = Factory 8/9 的 630 辆中 626 辆（排除 4）+ 全部 32 艘 moving9 舰船 + 4 艘驳船 = **662**。
- `flag1` = 165 Factory13 炮兵等 + 6 辆 Factory12 岸基反舰导弹车 = **171**；它不是 TirIndirect（AR76_FIROS #18702 有间接射击但没 flag1）。

**成对完全同现（单删哪个→效果未知）：** `14=42`（步兵）、`99=107`（直升机）、`2=101`（固定翼）。其中 99/101 已由 EXE 证实是目标类，另一半可能只是其它行为（或历史重复）。`41=50=53` 三连也完全同集。

### 4.3 特殊小群（唯一或 2 个对象）

- `33` → BatimentGhost + UniteGhost（2）；`34`、`38` → 仅 BatimentGhost；`97` → 仅 UnitBarycentre；`17`、`104`、`105` → 仅两个假目标；`102` → 两套导弹 + VictoryPoint；`4`、`58` → 仅 FOB。
- `78` → 仅普通导弹；`67/103/109` → 两套导弹。
- `55` 的 4 个例外：`Unit_Buffel_APC_SA #18856`、`Unit_Casspir_APC_SA #18927`、`Unit_Casspir_KCar_SA #18929`、`Unit_HEMTT_E3 #113400` 在 Factory 8/9 却带 `#20887`（base8，无 55）。**不要从“工厂=车辆/坦克”直接推 55。**

## 5. T-34 的取值与“同套 626 单位”

- `Unit_T34_85M #19914`（`TUniteAuSolDescriptor`），`Modules[0]=TypeUnit→#28609`（TModuleSelector），`Modules[1] key='Flags' → #20917`（**直挂**，不是 selector）。
- `#20917`：`ControllerName = FlagsController`，`InitialFlagSet = [24,43,10,22,41,50,53,57,55]`（原序，9 项）。**带 55、不带 109**。
- 同套还用于 625 个别的 `TUniteAuSolDescriptor`，含另两个 T-34：`Unit_T34B #19913`、`Unit_T34_85M1 #19915`。**合计 626**（占 2,204 个 TUniteAuSolDescriptor 的 28.4%）；同套伙伴如 `Unit_BMP1`、`Unit_BMP2`、`Unit_M1_Abrams`、`Unit_AMX_30B`、`Unit_M2A2_Bradley` 等。
- 这套 = base8 + `55`：Factory 8/9 的主战车辆（395 VHC + 231 TNK）。T-34 的位里：`57` 目标资格、`10`↔Damage、`22`↔CriticModule、`43`↔完整单位、`24`↔Experience、`41/50/53` 基础；加上全库只出现在 626 车辆 + 36 舰/驳船的 `55`。
- 以位集形式（按公式重建）：word0=`0x01400400`，word1=`0x02A40A00`，word2=word3=`0`。

## 6. 引用 / 被引用 / 谁没有 Flags

| 来源 | 数量 | 槽位 |
|---|---:|---|
| `TUniteAuSolDescriptor.Modules['Flags']` | **2,204**（该类全部） | 全部 index 1 |
| `TUniteDescriptor.Modules['Flags']` | **388** | FOB 23 + 普通导弹 328 + 反舰弹 32 → index 1（383）；ghost×2 + fake×2 + VictoryPoint → index 0（5） |
| `TUniteDescriptorBarycentre.Modules['Flags']` | **1**（#114238 → #114239） | index 0 |
| **合计** | **2,593** | 20/20 个 flags 对象都被引用；每套 1–626 条 |

- **出边**：0 条 ObjectReference（只有 TableString + UInt32 list）。没有对任何类的子引用。
- **被 selector 引用**：0 条。全库 10,918 个 TModuleSelector 没有任何一个 Default/目标指向 TFlagsModuleDescriptor。
- **没有 Flags 的单位**：`TUniteDescriptor` 2,641 个里 2,253 个没有 Flags（绝大多数武器/烟/火等内部实体）；`TUniteAuSolDescriptor` 2,204/2,204 全部有；`TUniteDescriptorBarycentre` 1/1 有。4,846 个 unit-ish 对象中 2,593 个有 Flags。
- 20 套里 12 套（2,204 个）是 `TUniteAuSolDescriptor` 的“常规可购买/可部署单位层”；`TUniteDescriptor` 的 388 个是 FOB、导弹、假目标、ghost、VictoryPoint 等特殊实体。

## 7. 怎么用 / 怎么改

1. **定位**：`/unit` 单位页 → `Modules` → `Flags`（T-34 是 index 1）→ 进入 TFlagsModuleDescriptor 对象页。
2. **先克隆**：`clone_module #20917` 得新 id（例如 `flags_t34_no55`），再把**克隆单位**的 `Modules['Flags']` 指到新对象。绝不要直接改 `#20917`（626 个单位、含 3 个 T-34 变体会一起变）。
3. **改 `InitialFlagSet`**：`/unit` 的 `set_prop` 用 `nums:` 语法，例：`nums:24,43,10,22,41,50,53,57,55`。增删编号，或整套换成同 archetype 的 donor。保持 `ControllerName`。
4. **选 donor**：见 §3 的 20 行表；按你的单位类别取最接近的（坦克/IFV→20917；步兵→21009；指挥步兵→20991；炮兵→20859；防空/侦察/补给→20887；指挥车→21393；固定翼→32295；直升机→30793；指挥直升机→31041；小艇→30482；大舰→30519；驳船→30466；普通导弹→102865；反舰弹→103417；FOB→34305）。
5. **校验**：`AssembleModel.op({"op":"check"})` / `/unit` 校验。至少确认 `InitialFlagSet` 仍是 1–12 项、无重复、未产生别的 `Flags` 槽。`set_prop` 解析不了的列表会报 `bad value`（`unit_editor.parse_value`）。
6. **典型实验改动**（都要有对照）：
   - 删 `57`（T-34）→ 测“是否所有武器都不能选中/攻击它”；
   - 删 `55`（T-34）→ 测车辆/舰船组位是否有可观察效果；
   - 加 `109`（T-34）→ 预测变目标类 6（弹丸，`PorteeMaximaleProjectile`），普通地面武器可能不再选它；
   - 加 `110`（T-34）→ 预测变舰船类 1（`PorteeMaximaleBateaux`）；
   - 普通导弹 `#102865` 克隆：删 `78`、补 `10`+`57`（109 原有），同时 `Position.InGeoDb=True` + 补 `Damage` → 尝试复刻 `#103417` 可拦截弹（rd_mod 配方；未单独验证每一步）。
7. **不要做**：自造未出现编号（98 或 >110）；原地改 20 套原版模板；把编号当位掩码；给 Flags 槽套 TModuleSelector；只改 flag 而不动部分 100% 同现的模块（108↔CommandManager、10↔Damage、21↔FlareModule、99/107↔HeliApparence、2/101↔AttacheAeroport、4/58↔Building、67/103/109↔GuidedMissile、22↔CriticModule、14/42↔GroupeCombat）。

## 8. 坑

1. **共享**：`#20917` 626 个引用（T-34 + BMP + M1…）。直接改会串改 626 个单位。
2. **不是位掩码**：值是 flag 编号（1..110），运行时才变成 word/bit；不满足 `1<<N`、也没有数值位权。
3. **没有名字**：20 个对象都没有 `ClassNameForDebug`，只看得到 id。
4. **直挂、非 selector**：全库 0 个 selector 指 flags；不适用 selector 的 Selection/Default 逻辑。
5. **别删 base 位**：base8 只对 57 有 EXE 证据，别的基础位语义未知；随意删可能触发未知行为。
6. **删 57 不是“只影响反舰拦截”**：DA2C70 是通用目标资格；D87CF0 对全部武器调用它，很可能让 T-34 对所有武器不可选。
7. **加分类位会改射程通道**：109→弹丸（类6），110→舰船（类1），101→飞机（类5），99→直升机（类3），98→类4（无初始集）；判定有先后（109 先于 110）。
8. **flag98 是运行时状态位**：不在任何 InitialFlagSet；只改初值可能覆盖不到它。
9. **成对编号**：14=42、99=107、2=101 全库完全同现；不要以为重复=可随便删。
10. **100% 同现的模块**不等于“只改 flag 就够”：108 与 CommandManager、10 与 Damage……单边修改可能得到不一致状态。
11. **`VictoryFlagsController`** 只给 `#114267`（VictoryPoint）；换到普通单位或反过来都未验证。
12. **普通导弹 ≠ 反舰弹**：`#102865` = `[102,24,103,67,109,78]`；`#103417` = `[102,24,103,67,109,10,57]`。可拦截化还要 InGeoDb + Damage。
13. **flag55 的 4 个例外**：Buffel #18856、Casspir APC #18927、Casspir KCar #18929、HEMTT_E3 #113400（Factory 8/9 但用 #20887）；不要凭 Factory 推 55。
14. **槽位不固定**：大部分 idx1，但 ghost/fake/VictoryPoint 是 idx0；按 key `Flags` 找。
15. **20 套没有模板/继承系统**：只能克隆已有对象，不能“定义新模板”。
16. **别从编号猜语义**：78、55、97 等与二进制位无关；只能看集合/实验。

## 9. 实验规格（全部 `not_run`）

| id | 改法 | 观察 / 目的 |
|---|---|---|
| `T1-remove57-from-t34` | 克隆 #20917 删 57 → 挂 T-34 克隆 | 敌方坦克主炮 / ATGM / 反舰弹是否还能选中、命中它；判定 57 是反舰资格还是通用目标资格 |
| `T2-remove55-from-t34` | 克隆 #20917 删 55（→base8） | 是否有任何可观察差异（选中/伤害/拦截/军械库/AI/运输） |
| `T3-add109-to-t34` | 克隆 #20917 追加 109 | 预期归目标类 6（PorteeMaximaleProjectile）；普通坦克能否再选它、仅 DEF 武器能否打它 |
| `T4-add110-to-t34` | 克隆 #20917 追加 110（不加 109） | 预期归舰船类 1（PorteeMaximaleBateaux）；与 T3 对照看优先级 |
| `T5-asm-flags-ablation` | #103417：A 删 109；B 加 78；C 只删 57 | 看哪一位导致失去 Projectile 类/可拦截资格 |
| `T6-ordinary-missile-interceptable-ablation` | #102865：A 只删 78；B 删 78 + 补 57/10；C B + InGeoDb + Damage；D 只 Position/Damage | 隔离 78 / 10 / 57 / 109 / InGeoDb / Damage 的必要性 |
| `T7-flag108-without-commandmanager` | T-34 克隆加 108（不加/再加 CommandManager） | 是否变成指挥单位（HQ 图标、指挥范围、部署限制） |
| `T8-missing-flags-or-empty-initialset` | 删 Flags 槽 / 空表 / 追加 98 或 >110 编号 | 加载、崩溃、默认位集、未知编号容错 |
| `T9-split-identical-pairs` | 99/107、2/101、14/42 三对各单删一位 | 哪一位是目标分类/模块行为真正需要的 |

详细步骤 / 预期 / 观测指标见 JSON 的 `tests`。本轮**未运行**，只做只读数据与 EXE 文档；不启动游戏、不改 NDF。

## 10. 未知（open questions）

- **编号→语义表大部分缺失**：34 个 ID 里只有 57/101/99/109/110 有 EXE 指令级语义；10、22、43、41/50/53、14/42、21、4/58、67/103、107、2、100、108、110、57、24、102 等是 100% 数据等价/强关联，但**因果未证**；其余（1、55、17、33/34/38、78、97、103、102、104/105）只知小群归属或配方。
- **flag98** 被分类函数读取却不在任何 InitialFlagSet：谁置位？是否直升机落地/高度状态？flag98/99 的完整状态迁移未跟踪。
- **57 删除后的影响范围**：全部武器不可选，还是只影响反舰/弹丸拦截？
- **10 与 Damage**：10 只是 Damage 的伴随位，还是真的“可受伤”资格？删 10 保留 Damage 会怎样？
- **成对编号**（14=42、99=107、2=101）哪个是哪一行为的驱动？为什么成对存在？
- **108 单独**是否足以变指挥单位？**ControllerName = VictoryFlagsController** 和 FlagsController 的差别？
- **`TModuleSelectorCondition_FlagMatch`**（RTTI 存在，re_rtti.txt:7326）不在 everything.ndfbin：是否有别的 NDF 文件/运行时用它做 flag 条件？当前只有 everything.ndfbin，无法验证。
- **55 的 4 个例外**（Buffel / Casspir×2 / HEMTT_E3）是故意还是数据遗漏？
- **运行时置位/清位**会不会覆盖 InitialFlagSet？缺 Flags 模块 / 空 InitialFlagSet / 未知编号（98、>110）的行为？
- flag 对 **AI 决策 / 军械库 UI 标签 / 卡牌能力**的影响（`TUnitLogicDataFlagsModule` 等 RTTI 类存在，但 everything.ndfbin 无实例）。

## 11. 主要证据与来源

**证据（关键数字）**

- `everything.ndfbin` 375 类 / 126,019 对象；`TFlagsModuleDescriptor` 20 个对象、2 个声明属性（20/20 填充）；20 套 `InitialFlagSet` 互不相同、长度 1–12、共 34 个不同编号 1..110、套内无重复；对象无 ClassNameForDebug。
- 入边 2,593 = TUniteAuSolDescriptor 2,204 + TUniteDescriptor 388 + TUniteDescriptorBarycentre 1；全部是 `Modules` 里 key=`Flags` 的 ObjectReference；0 个 selector 指向 flags。
- T-34 `#19914`：`Modules[1] Flags → #20917`，`[24,43,10,22,41,50,53,57,55]`；626 个 TUniteAuSolDescriptor 共用（含 `#19913 Unit_T34B`、`#19915 Unit_T34_85M1`）。
- 12 套地面模板全部含 base8 `[24,43,10,22,41,50,53,57]`，extras 并集 `{1,2,14,21,42,55,99,100,101,107,108,110}`。
- 集合等价：10↔Damage 2259；22↔CriticModule 2204；43↔完整单位 7 模块 2227；41=50=53=2229；14=42↔GroupeCombat 372；4=58↔Building 23；21↔FlareModule 315；67=103=109↔GuidedMissile 360；99=107↔HeliApparence 262；2=101↔AttacheAeroport 279；108↔CommandManager 163；100↔moving6 541；110↔moving9 32；57 = Damage 2259 + fake 2 = 2261；24 = Experience 2587 + fake 2 = 2589；102 = GuidedMissile 360 + VictoryPoint 1 = 361。
- EXE：`0xDA2CFA and eax,0x02000000` → word1 bit25 = flag57（DA2C70 要求）；`0xB9D32B and eax,0x2000` → word3 bit13 = flag109 → 目标类6。
- 分类表：101→5/HA；98→4/TBA；99→3/TBA；109→6/Projectile；110→1/Bateaux；其余→2/普通。flag98 不在任何 InitialFlagSet。
- rd_mod 配方：可拦截化 = Flags 删 78 补 10/57/109 + `Position.InGeoDb=True` + `Damage`；只是静态配方，无单 flag 对照。
- RTTI：`VTFlagSet@IA@Eugen`、`VTFlagsModuleDescriptor@IA@Eugen`、`VTFlagsModule@IA@Eugen`、`VTUnitLogicDataFlagsModule@Eugen`、`VTModuleSelectorCondition_FlagMatch@IA@Eugen`。

**来源**

1. `docs/modules/DEEP_PLAN.md §2`；`data/reports/schema_reference.json` → TFlagsModuleDescriptor。
2. `docs/modules/05-identity-logic.md §TFlagsModuleDescriptor`（L83-97）、L296 的 P1 实验；`docs/modules/00-overview.md:26`。
3. `docs/UNIT_AUTHORING_GUIDE.md §3.2`（L201-236，L209 Flags 行）；`docs/NDF_DATA_GRAMMAR.md:244`；`docs/UNIT_SCHEMA.md:372`。
4. `docs/modules/deep/TModuleSelector.json`（T-34 25 槽 = 20 selector + 5 直挂；Flags 是直挂之一）。
5. `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md:50-79,141-159,183-190,277-281`。
6. `archive/research/rd_mod-src/development/tools/runtime/weapon_target_probe.py:126-140,159-165`；`weapon_targets/build_data.py:81-89`；`weapon_targets/verify_data.py:61-64`；`archive/research/rd_mod-src/missile.md:220-223`。
7. `archive/shelved/reverse_engineering/re_rtti.txt:6974,7017-7023,7326`。
8. 社区：<https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex>（§TFlagsModuleDesciptor 原文 “Uknown.”）；<https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets>（查过，无 flag 字典）。
9. `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`、`decks.md`、`values-and-ownership.md`：grep Flags / InitialFlagSet / flag IDs 均 0 命中。
10. Web 检索（2026-12-21）关键词：`TFlagsModuleDescriptor`、`InitialFlagSet`、`FlagsController`、`WGRD flags 57 109`、`Wargame Red Dragon flags 24 43 10 22 41 50 53` → 无公开编号语义表；具体编号语义只来自本仓库 rd_mod 的 EXE 调查。

> 旧浅层文档核对：20 对象 / 20 套、12 套供 2,204、7 套供 388、1 套供 Barycentre、base8、T-34 #20917 与 626、34 个不同 ID、`FlagsController` 19/20 均复算正确。需修正：`InitialFlagSet` 元素是 **UInt32**（不是 Int32）；`#20859` 的 1 插在 43 之后（不是简单尾部追加）。
