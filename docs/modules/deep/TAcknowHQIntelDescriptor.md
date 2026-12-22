# TAcknowHQIntelDescriptor — 总部/情报事件语音播报描述符

> **状态**：`needs_test` · **置信度**：`确定`（结构 / 官方枚举 / 全量数据复算；运行期语义未测）
> **档案**：[TAcknowHQIntelDescriptor.json](../../../data/modules/deep/TAcknowHQIntelDescriptor.json) · 2026-12-21 · `deep-hqintel`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类）只读全量复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；官方枚举名/值从 `WarGame3.exe`（30,103,040 B）的枚举反射表解出；资源存在性用 [vfs_index.json](../../../data/reports/vfs_index.json) 与 rd_mod 的 `local-artifacts.csv` 核对。本轮未启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TAcknowHQIntelDescriptor 是《红龙》“总部 / 情报事件播报”的候选语音行**：`Faction(0=HQ,1=Intel) × PrimaryType(事件大类) × State(事件状态) × TypeSpecific(事件子类型)` 确定事件，`Version 1..N` 是变体，`FXName → TSoundDescriptor → TSoundStream → .ol`（三语本地化语音）是声音。239 行、74 个事件组全部由 `TAcknowHQIntelContainerDescriptor #206.Content` 持有，经 `[TAcknowManagerDescriptor #926]` 挂在 `TWorldInterface #115030` 下。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **239**（class_id 30；id **#207–#445** 连续；全部 `top=false`、无 `ClassNameForDebug`） |
| 声明属性 | **11**（prop id 164–174）：FXName、Version、Priority、TimeBeforeLooping、Volume、PrimaryType、State、TypeSpecific、LifeDuration、SoundSet、Faction |
| 字段填充 | 6 个 239/239；PrimaryType 236、State 227、TypeSpecific 127、SoundSet 108、Faction 96；合计 **2,228** 个值 |
| 事件组 | **74** 个 `(Faction, PrimaryType, State, TypeSpecific)` 四元组；行数 1–8（Version 连续 1..N） |
| 两大舰队 | **HQ 143 行 / 44 组**（Faction 缺省=0）；**Intel 96 行 / 30 组**（Faction=1） |
| 入边 | **239 条 / 1 个 owner**：`TAcknowHQIntelContainerDescriptor #206.Content[0..238]`，每行 1 入边，0 孤儿 |
| 出边 | 239 → **239** 个 TSoundDescriptor（#446–#684，1:1）→ **239** 个 TSoundStream（#685–#923，1:1）→ 239 个 `.ol` → **717** 个 fr/ger/us `.ess`（全存在） |
| 共享 | **0**：SD / stream / 文件名全部 1:1（与单位表的 788 个共享 SD 相反） |
| 文件 | 239 个 stem：`HQ_*` 143 + `Intel_*` 96；全为 `GameData:/Assets/Sons/Generated/Acknows/*.ol` |
| 对照 | 兄弟类 **TAcknowUnitDescriptor** 6,580 行 / 9 属性，走 `#926.AcknowUnitContainer → #927.Content`；本类走 `#926.AcknowHqIntelContainer → #206.Content` |

## 1. 它做什么

### 1.1 在事件播报/声音体系里的位置

```text
TWorldInterface #115030
  .SoundAndMusicSwitchDescriptor → TSoundAndMusicSwitchDescriptor #18514
      .AcknowManagerDescriptor → TAcknowManagerDescriptor #926
          ├─ .AcknowHqIntelContainer → TAcknowHQIntelContainerDescriptor #206
          │      .Content[239] → TAcknowHQIntelDescriptor #207…#445           ← 本类
          │          .FXName → TSoundDescriptor #446…#684
          │              .Settings_Identifier = "GENERATED_ACKNOW_HQ"
          │              .TheSoundStream → TSoundStream #685…#923
          │                  .FileName = "GameData:/Assets/Sons/Generated/Acknows/HQ_Order_Move_All_1.ol"
          │                      ↳ allplatforms/sound/assets/sons/generated/acknows/{fr,ger,us}/hq_order_move_all_1.ess
          └─ .AcknowUnitContainer → TAcknowUnitContainerDescriptor #927
                 .Content[6580] → TAcknowUnitDescriptor #928…#7507           ← 兄弟类（单位应答）
```

- 一行 = 某事件的 1 条音频候选。数据上每个事件组由 **4 个枚举 + Version** 唯一确定：`Faction`（`THQIntelFaction`）× `PrimaryType`（`THQIntelPrimaryType`）× `State`（`THQIntelState`）× `TypeSpecific`（`THQIntelTypeSpecific`）。这 4 个 C++ 枚举名在 RTTI 中存在，成员名/值从 exe 的枚举反射表读出（§2.1），并与 239 行的文件名、事件语义逐项吻合；**引擎是否严格按四元组查找仍未实测**。
- `Faction=0/HQ`（143 行）是己方事件/命令反馈：`HQ_Order_*`、`HQ_Unit_*`、`HQ_Building_*`、`HQ_Score_*`、`HQ_Money_*`、`HQ_Research_*`、`HQ_EnemyUnit_Destroyed_*`。`Faction=1/Intel`（96 行）是情报/诈术/敌方警报：`Intel_Bluff_*`、`Intel_Decoy_*`、`Intel_EnemyBuilding_*`、`Intel_EnemyResearch_*`。所以类名里的 “HQIntel” 不是只指“总部情报语音”；它包含更广的己方事件反馈。
- **没有国别、兵种、动作、文本/本地化 token 字段**。`Faction` 只有 HQ/Intel 两值，并非国家或 NATO/PACT；语音本地化由 `.ol` 对应的 fr/ger/us 三份 `.ess` 承担。`MotherCountry`、`Action`、`Nationalite` 只属于兄弟类 TAcknowUnitDescriptor。
- `TWorldInterface #115030.AcknowHQ` 是 UI 用 Map（`Scene_2D_TopInterface → TRAN CalqueArray_TopUI`），**不是**本表；`PlayEventMessageSounds = True` 是可能的全局播报开关（未测）。`TWargameEventInfoManagerDescriptor #114252` 只有 `SoundAcknowUnitPriority=1` / `SoundAcknowUnitDuration=5`（Unit 命名，无 HQ 字段，NDF 无入边），不能当成本类 Priority/TimeBeforeLooping 的已证来源。
- 本表不挂在任何单位上；`Unit_T34_85M #19914` 无法到达本类（T-34 的 17 条语音是 TAcknowUnitDescriptor RDA×22，属另一张表）。

### 1.2 数字速查

- 239 行 → 74 组；组大小：**1 行×19 组、2×11、3×13、4×2、5×26、6×1、7×1、8×1**。最大 `HQ_Order_Move_All` 8 条（#231–#238），其次 `HQ_Order_Attack_All` 7 条（#239–#245），`HQ_EnemyUnit_Destroyed_All` 6 条（#278–#283）。
- 行数按 PrimaryType（含默认 0）：Research 3、Building 12、Unit 53、Money 15、Score 24、Bluff 73、Decoy 8、EnemyUnit 6、EnemyBuilding 10、EnemyResearch 5、Order 30；**FOW(7)=0 行**。
- Version 分布：1:74、2:55、3:44、4:31、5:29、6:3、7:2、8:1；**239/239 文件名尾数 = Version**，组内所有 Version 都是连续 1..N（无缺号/重号）。
- Priority 10 种（5–90）；TimeBeforeLooping 6 种（5/10/15/20/30/90）；Volume 2 种（1.0/0.4）；LifeDuration 2 种（1.0/5.0）；SoundSet 23 种（1–26 中 23 个）+ 131 行缺省。
- 239 个 SD **全部 top-level**（全库 272 个 top-level SD 中 #446–#684 占 239），全部只有 `{Settings_Identifier, TheSoundStream}` 两属性，全部 `GENERATED_ACKNOW_HQ`；239 个 stream 全部非 top-level、只有 `FileName`。全库 239 个 `.ol` 恰为本表全部。
- 239 个 stem × 3 语言 = **717 个 `.ess` 全存在**（11,142–60,782 B，合计 19,726,581 B）；`generated/acknows` 共 6,181 个 `.ess` = 5,464 单位 ack + 239×3 本表。

### 1.3 与 TAcknowUnitDescriptor 的区别（重点）

| 维度 | TAcknowUnitDescriptor（单位语音） | TAcknowHQIntelDescriptor（本类） |
|---|---|---|
| 规模 / 容器 | 6,580 行，`#927.Content`（`#926.AcknowUnitContainer`） | **239 行**，`#206.Content`（`#926.AcknowHqIntelContainer`） |
| 声明属性 | **9** 个：FXName, Version, Priority, TimeBeforeLooping, Volume, MotherCountry, TypeSpecific, Action, Nationalite | **11** 个：FXName, Version, Priority, TimeBeforeLooping, Volume, PrimaryType, State, TypeSpecific, LifeDuration, SoundSet, Faction |
| 键 | MotherCountry × TypeSpecific(`TAcknowUnitType`) × Action(`TAcknowUnitAction`) × Version | Faction(`THQIntelFaction`) × PrimaryType(`THQIntelPrimaryType`) × State(`THQIntelState`) × TypeSpecific(`THQIntelTypeSpecific`) × Version |
| 同名共用字段 | FXName, Version, Priority, TimeBeforeLooping, Volume | 同左 5 个；**TypeSpecific 同名但不同枚举** |
| 独有字段 | MotherCountry, Action, Nationalite | LifeDuration, PrimaryType, State, SoundSet, Faction |
| 音频设置 | `GENERATED_ACKNOW_UNIT` | `GENERATED_ACKNOW_HQ` |
| 资源 | 5,464 个 `.ogg`（1 个 `.ess`/条） | 239 个 `.ol`（**fr/ger/us 三份 `.ess`**/条） |
| SD 共享 | 788 个 SD 被 2–6 行用（1,904 行）；6580→5464 SD | **0 共享**；239→239 SD、239 stream |
| Version | 1–6，有重号/缺号；48 行文件名≠Version | 1–8，组内连续、无重复；**239/239 文件名尾数=Version** |
| Priority / TBL / Volume | 恒 1 / 5.0 / 1.0（全表常量） | 10 种 / 6 种 / 2 种（按事件调过） |
| 是否挂单位 | 是（单位 MotherCountry + AcknowUnitType 决定命中） | **否**（事件枚举触发，无单位引用路径） |
| 典型 | T-34 RDA×22 → 17 行（Select 6、Move 5、Attack 5、Event 1） | T-34 无路径；例：HQ_Order_Move 8 条、HQ_Building_Captured 2 条 |

两者只在 `TAcknowManagerDescriptor #926` 汇合（同一个 manager 的两个容器字段），没有相互引用。

## 2. 11 个声明属性（全部）

| 属性 (prop id) | 类型 | 填充 | 含义 / 典型值 / 改法（摘要） |
|---|---|---:|---|
| `FXName` (164) | `ObjectReference` | 239 | 唯一声音出口 → `TSoundDescriptor`。239 行 → 239 个不同 SD（#446–#684，1:1，无共享）；每个 SD 只有 `Settings_Identifier="GENERATED_ACKNOW_HQ"` 与 `TheSoundStream` 两属性，全部 top-level。`TheSoundStream → TSoundStream #685–#923.FileName` = `GameData:/Assets/Sons/Generated/Acknows/<stem>.ol`。**改**：整链克隆（行→SD→stream→三语 .ess）。 |
| `Version` (165) | `Int32` | 239 | 事件组内变体号 1–8；组内恒连续 1..N；文件名尾数 = Version（239/239）。分布 74/55/44/31/29/3/2/1。**改**：加变体克隆行、N+1、新 SD/stream、append `#206.Content`。 |
| `Priority` (166) | `Int32` | 239 | 播放/排队优先级（推测越大越优先；不是音量）。10 值 5–90。分布 10:101、40:32、50:27、20:23、5:20、80:10、90:9、60:7、15:5、70:5。组内例外：**#226=50（GoHome v1，其余 20）**、**#359=90（Lose v3，其余 10）**。 |
| `TimeBeforeLooping` (167) | `Float32` | 239 | 字面“循环前等待”（旧标签“循环前时间”）；疑为同事件再次播放的冷却秒数（未测）。6 值：10.0:164、5.0:33、20.0:25、30.0:10、90.0:5、15.0:2。**不是** SD 的循环设置（SD 无 SoundSettingsForLoading / UseSpecialLoop）。 |
| `Volume` (168) | `Float32` | 239 | 音量倍率。1.0:209、0.4:30。0.4 恰为 30 行：#221–#225 Stop、#226–#230 GoHome、#231–#238 Move、#239–#245 Attack、#273–#277 Building_Started；ImpossibleOrder 仍 1.0。**改**：0.2/0 未测；别当 Priority。 |
| `PrimaryType` (169) | `Int32` | 236 | 事件大类，`THQIntelPrimaryType` 0–11。**缺 3 行（#284/#365/#366）= 默认 0=Research**。行数（含默认）：Research 3、Building 12、Unit 53、Money 15、Score 24、Bluff 73、Decoy 8、EnemyUnit 6、EnemyBuilding 10、EnemyResearch 5、Order 30；**7=FOW 0 行**。 |
| `State` (170) | `Int32` | 227 | 事件状态，`THQIntelState` 0–30。**缺 12 行 = 默认 0=Completed**（#263–267、#365–366、#416–420）。26 种在用（含 0），未用 6 Danger / 10 Spotted / 13 ImpossibleProduction / 20 Stealth / 21 InProgress。行数见 §2.1/§3.1。 |
| `TypeSpecific` (171) | `Int32` | 127 | 事件子类型，`THQIntelTypeSpecific`（**不是** `TAcknowUnitType`）。**缺 112 行 = 默认 0=All**。56 个命名值（0–57，缺 13、14），在用 35 个（含 0），21 个未用。例：16 SupplyTruck、18 Fund、21 Win、22 Lose、38 RadioSilence、50 Building、51 Unit。 |
| `LifeDuration` (172) | `Float64` | 239 | 旧标签“持续时间”；疑为提示/消息在 UI/队列的存活时长（秒？未测），不是音频长度。1.0:237、5.0:2；**只有 #363/#364（HQ_Building_Captured v1/v2）=5.0**。 |
| `SoundSet` (173) | `Int8` | 108 | 旧标签“音效组”；无同名 RTTI 枚举。推测为音频分组/槽位（排队/互斥/替换）。只在 108 行、23 个事件组出现，23 个值 1–26 与 23 组 1:1（组内固定）；131 行缺省。**不指向 TSoundDescriptor**。 |
| `Faction` (174) | `Int32` | 96 | `THQIntelFaction`：**0=HQ（缺省）、1=Intel**。不是国家/阵营！96 行显式=1，文件前缀全 `Intel_*`；143 行缺省=0，全 `HQ_*`。组数 HQ 44 / Intel 30。 |

### 2.1 四个官方枚举（`THQIntel*`）

来源：`WarGame3.exe` 的枚举反射表（enum meta 表文件偏移 26823668 起，每条 12 B；成员值对数组 VA：`0x1D950A0` / `0x1D95108` / `0x1D95208` / `0x1D95220`）。C++ 类型名另见 [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6629–6702。**逐值名称与 239 行的文件名/事件语义完全吻合**，因此下面不是猜名。

```text
THQIntelFaction (2):   0=HQ, 1=Intel
THQIntelPrimaryType (12): 0=Research, 1=Building, 2=Unit, 3=Money, 4=Score, 5=Bluff,
                           6=Decoy, 7=FOW, 8=EnemyUnit, 9=EnemyBuilding, 10=EnemyResearch, 11=Order

THQIntelState (31):
  0 Completed      1 Started        2 Deployed       3 Cancelled       4 Destroyed
  5 Captured       6 Danger         7 Attacked       8 Ambushed        9 OpenFire
 10 Spotted       11 UberStressed  12 Lost          13 ImpossibleProduction
 14 Insufficent   15 Resources     16 VictoryCondition 17 Time          18 Deception
 19 Discovered    20 Stealth       21 InProgress    22 Unlocked        23 Removed
 24 Stop          25 GoHome        26 Move          27 Attack          28 ImpossibleOrder
 29 OutOfAmmo     30 Abort

THQIntelTypeSpecific (56 个命名值；13、14 不在枚举里):
  0 All                  1 ForwardDeploymentBase  2 AdministrativeBuilding 3 SupplyDepot
  4 ArmoredFactory       5 Barracks               6 ArtilleryFactory       7 Airfield
  8 PrototypeFactory     9 AntitanksFactory      10 LightDefense          11 MediumDefense
 12 HeavyDefense        15 HQ                    16 SupplyTruck           17 ConstructionTruck
 18 Fund                19 Depleted              20 NearlyDepleted        21 Win
 22 Lose                23 VictoireMineure       24 VictoireMajeure       25 VictoireTotale
 26 StatusQuo           27 DefaiteMineure        28 DefaiteMajeure        29 DefaiteTotale
 30 HalfTime            31 QuaterTime            32 FiveLeft              33 FourLeft
 34 ThreeLeft           35 TwoLeft               36 OneLeft               37 FakeBuilding
 38 RadioSilence        39 CamouflageBuilding    40 FakePlan              41 Deciphering
 42 Commando            43 Spy                   44 FakeOffensive         45 Interference
 46 Blitz               47 Propaganda            48 Fanatism              49 Enemy
 50 Building            51 Unit                  52 EnemyUnit             53 EnemyBuilding
 54 AtomicAnnieLaunchingPad  55 V2launchingPad   56 V2Rocket              57 NuclearV2
```

- **默认 0 会被 NDF 省略**：Faction 0=HQ（143 行）、PrimaryType 0=Research（3 行）、State 0=Completed（12 行）、TypeSpecific 0=All（112 行）。数据里没有任何显式写 0 的行。缺字段不是未知值。
- 用到的值：Faction 2/2；PrimaryType **11/12**（未用 FOW 7）；State **26/31**（未用 6/10/13/20/21）；TypeSpecific **35/56**（未用 1、2、4–12、15、40、42、49、52–57 共 21 个）。
- `Faction` 与原版数据里的 PrimaryType 完全可分：HQ 行只用 0–4、8、11，Intel 行只用 5、6、9、10。所以原版 `(PrimaryType,State,TypeSpecific)` 三元组已唯一分出 74 组；Faction 是否还单独参与运行期键/显示，未测（HQI-T8）。

### 2.2 事件组与 Version

- 用缺失取 0 的 `(Faction,PrimaryType,State,TypeSpecific)` 归并 239 行 → **74 组**；组大小分布：1×19、2×11、3×13、4×2、5×26、6×1、7×1、8×1。
- 每组 Version 都是 **1..N 连续、无重复**；无重复 `(key,Version)`；**239/239 文件名 `_N` 后缀 == Version**（单位表有 48 行不一致，本表没有）。
- 但 **Content/id 顺序不是 Version 顺序**：`HQ_Score_VictoryCondition_Lose` 的 v1=#355、v2=#356、v4=#357、v5=#358、**v3=#359**（#359 排在 v4/v5 后）。要找变体按 Version，不要按 id 相邻。
- 组内其它字段通常恒定；**仅有两处 Priority 组内不一致**（§3.3）。

### 2.3 播放参数五件套

| 字段 | 取值分布（239 行） | 读法 / 备注 |
|---|---|---|
| Priority | 10:101、40:32、50:27、20:23、5:20、80:10、90:9、60:7、15:5、70:5 | 10 值、5 的倍数；不是音量。组级例：Started 5、Deployed 50、Destroyed 90、Lost 90、Attacked 60、Ambushed 70、UberStressed 80、ImpossibleOrder 80、Money NearlyDepleted 10、Lost SupplyTruck 10、Lost ConstructionTruck 40。 |
| TimeBeforeLooping | 10.0:164、5.0:33、20.0:25、30.0:10、90.0:5、15.0:2 | 组级例：Lost SupplyTruck 90.0、EnemyBuilding_Deployed 30.0、OpenFire 20.0、Attacked 10.0、Order 5.0（ImpossibleOrder 10.0）、Research_Completed 15.0。 |
| Volume | 1.0:209、0.4:30 | 0.4 全在 5 组：Order Stop / GoHome / Move / Attack（#221–#245，共 25 行）+ Building_Started（#273–#277，5 行）。 |
| LifeDuration | 1.0:237、5.0:2 | 5.0 仅 #363/#364。 |
| SoundSet | 1–26 中的 23 个值，108 行；131 行缺省 | 23 个值 ↔ 23 个事件组 1:1；同组恒定。见 §2.4。 |

**SoundSet 的已知全量映射**（值 = 组，行数）：

```text
1=HQ_Order_Stop_All(5)              2=HQ_Order_Move_All(8)               3=HQ_Order_Attack_All(7)
4=HQ_Order_ImpossibleOrder_All(5)    6=HQ_Unit_UberStressed_All(5)        7=HQ_Unit_Completed_All(5)
8=HQ_Unit_Started_All(5)             9=HQ_Building_Started_All(5)         10=HQ_EnemyUnit_Destroyed_All(6)
12=Intel_Decoy_Deception_Building(3) 13=Intel_Decoy_Deception_Unit(5)     14=HQ_Unit_Lost_SupplyTruck(5)
15=HQ_Unit_Attacked_All(5)           16=HQ_Unit_OpenFire_All(5)           17=Intel_Bluff_Discovered_CamouflageBuilding(3)
18=Intel_Bluff_Discovered_RadioSilence(3) 19=Intel_Bluff_Discovered_Interference(3) 20=Intel_Bluff_Discovered_Blitz(2)
21=Intel_Bluff_Discovered_Propaganda(3)   22=HQ_Unit_Ambushed_All(5)       23=HQ_Money_Insufficent_Fund(5)
25=Intel_EnemyBuilding_Deployed_All(5)    26=Intel_EnemyBuilding_Deployed_SupplyDepot(5)
```

值 5、11、24 未出现；没有 SoundSet 的 131 行覆盖其余 51 个事件组。RTTI 四个 `THQIntel*` 枚举与 exe 枚举表中都没有 `SoundSet` 枚举；旧 `zh_labels.json` 把它叫“音效组”。它究竟是排队/互斥/替换槽位还是历史遗留，未测（HQI-T7）。

### 2.4 FXName 音频链

```text
HQ #207 ─ FXName → TSoundDescriptor #446
          ├─ Settings_Identifier = "GENERATED_ACKNOW_HQ"   （239/239）
          └─ TheSoundStream → TSoundStream #685
                 └─ FileName = "GameData:/Assets/Sons/Generated/Acknows/HQ_Score_VictoryCondition_VictoireMineure_1.ol"
                        ↳ allplatforms\sound\assets\sons\generated\acknows\{fr,ger,us}\hq_score_victorycondition_victoiremineure_1.ess
```

- **239 个 SD 全部只有 2 个属性**（Settings_Identifier 必填 239、TheSoundStream 必填 239），**无** `SoundSettingsForLoading`、**无** `UseSpecialLoop`；没有任何音效设置挂在 SD 上。全库 6,117 个 SD 中 `GENERATED_ACKNOW_HQ` 恰有 239 个且全被本表引用；本表 SD 与 TSoundHappening / TSoundDescriptorList / 其它类无交叉。
- **239 个 SD 全部 top-level**（#446–#684）；**239 个 stream 全部 top=false**（全库唯一 top-level TSoundStream 是 #103337）。SD 入边只有对应的一条 FXName；stream 入边只有对应的一条 SD。所有链接都 1:1、0 共享。
- 239 个 `.ol` 文件名互异（`HQ_*` 143 + `Intel_*` 96），全在 `Generated/Acknows`；`.ol` 是**本地化逻辑名**，不是包内实体：每个 stem 在 `fr`、`ger`、`us` 三个子目录各有一份 `.ess`，239×3=**717/717 存在**（大小 11,142–60,782 B，合计 19,726,581 B）。不要套单位 ack 的 `.ogg → 单 .ess` 规则。
- 原版 id 关系（只读数据巧合，别写死）：`HQ.id = 207+i`、`Content[i].id = 207+i`、`SD.id = HQ.id+239`、`stream.id = HQ.id+478`；#207→#446→#685、#445→#684→#923 全部验证。

## 3. 239 行分布

### 3.1 按枚举的分布

**Faction**：HQ 143 行 / 44 组；Intel 96 行 / 30 组。

**PrimaryType**（含缺省 0=Research；行数 / 组数）：

| 值 名称 | 行 | 组 | 值 名称 | 行 | 组 |
|---|---:|---:|---|---:|---:|
| 0 Research | 3 | 2 | 6 Decoy | 8 | 2 |
| 1 Building | 12 | 5 | 7 FOW | **0** | 0 |
| 2 Unit | 53 | 12 | 8 EnemyUnit | 6 | 1 |
| 3 Money | 15 | 3 | 9 EnemyBuilding | 10 | 2 |
| 4 Score | 24 | 16 | 10 EnemyResearch | 5 | 1 |
| 5 Bluff | 73 | 25 | 11 Order | 30 | 5 |

**State**（含缺省 0=Completed；行数）：0 Completed 12 · 1 Started 10 · 2 Deployed 45 · 3 Cancelled 3 · 4 Destroyed 9 · 5 Captured 2 · 7 Attacked 5 · 8 Ambushed 5 · 9 OpenFire 5 · 11 UberStressed 5 · 12 Lost 15 · 14 Insufficent 5 · 15 Resources 10 · 16 VictoryCondition 17 · 17 Time 7 · 18 Deception 8 · 19 Discovered 15 · 22 Unlocked 5 · 23 Removed 19 · 24 Stop 5 · 25 GoHome 5 · 26 Move 8 · 27 Attack 7 · 28 ImpossibleOrder 5 · 29 OutOfAmmo 5 · 30 Abort 2。未用：6 Danger、10 Spotted、13 ImpossibleProduction、20 Stealth、21 InProgress。

**TypeSpecific**（含缺省 0=All；行数）：0 All 112 · 3 SupplyDepot 5 · 16 SupplyTruck 5 · 17 ConstructionTruck 5 · 18 Fund 5 · 19 Depleted 5 · 20 NearlyDepleted 5 · 21 Win 5 · 22 Lose 5 · 23–36 各 1（VictoireMineure…OneLeft）· 37 FakeBuilding 3 · 38 RadioSilence 10 · 39 CamouflageBuilding 9 · 41 Deciphering 5 · 43 Spy 4 · 44 FakeOffensive 5 · 45 Interference 8 · 46 Blitz 6 · 47 Propaganda 9 · 48 Fanatism 6 · 50 Building 3 · 51 Unit 5。未用 21 个命名值（1、2、4–12、15、40、42、49、52–57）。

**Version**：1:74、2:55、3:44、4:31、5:29、6:3、7:2、8:1（均值 239/74≈3.23 行/组；组大小分布见 §1.2）。

### 3.2 事件组全表（74 组；完整字段见 JSON `distribution.event_groups.index`）

按族速览：Research 2 组/3 行；Building 5/12；Unit 12/53；Money 3/15；Score 16/24；Bluff 25/73；Decoy 2/8；EnemyUnit 1/6；EnemyBuilding 2/10；EnemyResearch 1/5；Order 5/30。

下表每行一个事件组，`Faction` 写 HQ/Intel；`PrimaryType / State / TypeSpecific` 同时写数值和官方名；`优先=Priority`、`TBL=TimeBeforeLooping`、`Vol=Volume`、`LD=LifeDuration`、`SS=SoundSet`；`ids` 为该组行 id 范围（非连续时逐条列在 JSON）。组内字段一般恒定；不一致处已在 §3.3 标出。

| 事件组（.ol stem） | Faction | PrimaryType | State | TypeSpecific | 行 | Versions | 优先 | TBL | Vol | LD | SS | ids |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| `HQ_Score_VictoryCondition_VictoireMineure` | HQ | 4 Score | 16 VictoryCondition | 23 VictoireMineure | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 207 |
| `HQ_Score_VictoryCondition_VictoireMajeure` | HQ | 4 Score | 16 VictoryCondition | 24 VictoireMajeure | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 208 |
| `HQ_Score_VictoryCondition_VictoireTotale` | HQ | 4 Score | 16 VictoryCondition | 25 VictoireTotale | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 209 |
| `HQ_Score_VictoryCondition_StatusQuo` | HQ | 4 Score | 16 VictoryCondition | 26 StatusQuo | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 210 |
| `HQ_Score_VictoryCondition_DefaiteMineure` | HQ | 4 Score | 16 VictoryCondition | 27 DefaiteMineure | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 211 |
| `HQ_Score_VictoryCondition_DefaiteMajeure` | HQ | 4 Score | 16 VictoryCondition | 28 DefaiteMajeure | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 212 |
| `HQ_Score_VictoryCondition_DefaiteTotale` | HQ | 4 Score | 16 VictoryCondition | 29 DefaiteTotale | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 213 |
| `HQ_Score_Time_HalfTime` | HQ | 4 Score | 17 Time | 30 HalfTime | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 214 |
| `HQ_Score_Time_QuaterTime` | HQ | 4 Score | 17 Time | 31 QuaterTime | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 215 |
| `HQ_Score_Time_FiveLeft` | HQ | 4 Score | 17 Time | 32 FiveLeft | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 216 |
| `HQ_Score_Time_FourLeft` | HQ | 4 Score | 17 Time | 33 FourLeft | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 217 |
| `HQ_Score_Time_ThreeLeft` | HQ | 4 Score | 17 Time | 34 ThreeLeft | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 218 |
| `HQ_Score_Time_TwoLeft` | HQ | 4 Score | 17 Time | 35 TwoLeft | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 219 |
| `HQ_Score_Time_OneLeft` | HQ | 4 Score | 17 Time | 36 OneLeft | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 220 |
| `HQ_Order_Stop_All` | HQ | 11 Order | 24 Stop | 0 All | 5 | 1-5 | 50 | 5.0 | 0.4 | 1.0 | 1 | 221-225 |
| `HQ_Order_GoHome_All` | HQ | 11 Order | 25 GoHome | 0 All | 5 | 1-5 | 20/50 | 5.0 | 0.4 | 1.0 | — | 226-230 |
| `HQ_Order_Move_All` | HQ | 11 Order | 26 Move | 0 All | 8 | 1-8 | 40 | 5.0 | 0.4 | 1.0 | 2 | 231-238 |
| `HQ_Order_Attack_All` | HQ | 11 Order | 27 Attack | 0 All | 7 | 1-7 | 50 | 5.0 | 0.4 | 1.0 | 3 | 239-245 |
| `HQ_Order_ImpossibleOrder_All` | HQ | 11 Order | 28 ImpossibleOrder | 0 All | 5 | 1-5 | 80 | 10.0 | 1.0 | 1.0 | 4 | 246-250 |
| `HQ_Unit_OutOfAmmo_All` | HQ | 2 Unit | 29 OutOfAmmo | 0 All | 5 | 1-5 | 20 | 10.0 | 1.0 | 1.0 | — | 251-255 |
| `HQ_Unit_Abort_All` | HQ | 2 Unit | 30 Abort | 0 All | 2 | 1-2 | 20 | 10.0 | 1.0 | 1.0 | — | 256-257 |
| `HQ_Unit_UberStressed_All` | HQ | 2 Unit | 11 UberStressed | 0 All | 5 | 1-5 | 80 | 10.0 | 1.0 | 1.0 | 6 | 258-262 |
| `HQ_Unit_Completed_All` | HQ | 2 Unit | 0 Completed | 0 All | 5 | 1-5 | 20 | 10.0 | 1.0 | 1.0 | 7 | 263-267 |
| `HQ_Unit_Started_All` | HQ | 2 Unit | 1 Started | 0 All | 5 | 1-5 | 5 | 10.0 | 1.0 | 1.0 | 8 | 268-272 |
| `HQ_Building_Started_All` | HQ | 1 Building | 1 Started | 0 All | 5 | 1-5 | 5 | 5.0 | 0.4 | 1.0 | 9 | 273-277 |
| `HQ_EnemyUnit_Destroyed_All` | HQ | 8 EnemyUnit | 4 Destroyed | 0 All | 6 | 1-6 | 50 | 10.0 | 1.0 | 1.0 | 10 | 278-283 |
| `HQ_Research_Cancelled_All` | HQ | 0 Research | 3 Cancelled | 0 All | 1 | 1 | 20 | 5.0 | 1.0 | 1.0 | — | 284 |
| `HQ_Building_Cancelled_All` | HQ | 1 Building | 3 Cancelled | 0 All | 1 | 1 | 20 | 5.0 | 1.0 | 1.0 | — | 285 |
| `Intel_Bluff_Deployed_RadioSilence` | Intel | 5 Bluff | 2 Deployed | 38 RadioSilence | 4 | 1-4 | 10 | 10.0 | 1.0 | 1.0 | — | 286-289 |
| `Intel_Bluff_Deployed_CamouflageBuilding` | Intel | 5 Bluff | 2 Deployed | 39 CamouflageBuilding | 3 | 1-3 | 10 | 10.0 | 1.0 | 1.0 | — | 290-292 |
| `Intel_Bluff_Deployed_Deciphering` | Intel | 5 Bluff | 2 Deployed | 41 Deciphering | 5 | 1-5 | 10 | 10.0 | 1.0 | 1.0 | — | 293-297 |
| `Intel_Bluff_Deployed_Spy` | Intel | 5 Bluff | 2 Deployed | 43 Spy | 2 | 1-2 | 10 | 10.0 | 1.0 | 1.0 | — | 298-299 |
| `Intel_Bluff_Deployed_FakeOffensive` | Intel | 5 Bluff | 2 Deployed | 44 FakeOffensive | 5 | 1-5 | 10 | 10.0 | 1.0 | 1.0 | — | 300-304 |
| `Intel_Bluff_Deployed_Interference` | Intel | 5 Bluff | 2 Deployed | 45 Interference | 3 | 1-3 | 10 | 10.0 | 1.0 | 1.0 | — | 305-307 |
| `Intel_Bluff_Deployed_Blitz` | Intel | 5 Bluff | 2 Deployed | 46 Blitz | 2 | 1-2 | 10 | 10.0 | 1.0 | 1.0 | — | 308-309 |
| `Intel_Bluff_Deployed_Propaganda` | Intel | 5 Bluff | 2 Deployed | 47 Propaganda | 4 | 1-4 | 10 | 10.0 | 1.0 | 1.0 | — | 310-313 |
| `Intel_Bluff_Deployed_Fanatism` | Intel | 5 Bluff | 2 Deployed | 48 Fanatism | 3 | 1-3 | 10 | 10.0 | 1.0 | 1.0 | — | 314-316 |
| `Intel_Bluff_Deployed_FakeBuilding` | Intel | 5 Bluff | 2 Deployed | 37 FakeBuilding | 3 | 1-3 | 10 | 10.0 | 1.0 | 1.0 | — | 317-319 |
| `Intel_Bluff_Removed_RadioSilence` | Intel | 5 Bluff | 23 Removed | 38 RadioSilence | 3 | 1-3 | 40 | 10.0 | 1.0 | 1.0 | — | 320-322 |
| `Intel_Bluff_Removed_CamouflageBuilding` | Intel | 5 Bluff | 23 Removed | 39 CamouflageBuilding | 3 | 1-3 | 40 | 10.0 | 1.0 | 1.0 | — | 323-325 |
| `Intel_Bluff_Removed_Spy` | Intel | 5 Bluff | 23 Removed | 43 Spy | 2 | 1-2 | 40 | 10.0 | 1.0 | 1.0 | — | 326-327 |
| `Intel_Bluff_Removed_Interference` | Intel | 5 Bluff | 23 Removed | 45 Interference | 2 | 1-2 | 40 | 10.0 | 1.0 | 1.0 | — | 328-329 |
| `Intel_Bluff_Removed_Blitz` | Intel | 5 Bluff | 23 Removed | 46 Blitz | 2 | 1-2 | 40 | 10.0 | 1.0 | 1.0 | — | 330-331 |
| `Intel_Bluff_Removed_Propaganda` | Intel | 5 Bluff | 23 Removed | 47 Propaganda | 2 | 1-2 | 40 | 10.0 | 1.0 | 1.0 | — | 332-333 |
| `Intel_Bluff_Removed_Fanatism` | Intel | 5 Bluff | 23 Removed | 48 Fanatism | 2 | 1-2 | 40 | 10.0 | 1.0 | 1.0 | — | 334-335 |
| `Intel_Bluff_Removed_All` | Intel | 5 Bluff | 23 Removed | 0 All | 3 | 1-3 | 40 | 10.0 | 1.0 | 1.0 | — | 336-338 |
| `Intel_Bluff_Unlocked_All` | Intel | 5 Bluff | 22 Unlocked | 0 All | 5 | 1-5 | 10 | 10.0 | 1.0 | 1.0 | — | 339-343 |
| `HQ_Unit_Cancelled_All` | HQ | 2 Unit | 3 Cancelled | 0 All | 1 | 1 | 10 | 10.0 | 1.0 | 1.0 | — | 344 |
| `HQ_Money_Insufficent_Fund` | HQ | 3 Money | 14 Insufficent | 18 Fund | 5 | 1-5 | 50 | 10.0 | 1.0 | 1.0 | 23 | 345-349 |
| `HQ_Score_VictoryCondition_Win` | HQ | 4 Score | 16 VictoryCondition | 21 Win | 5 | 1-5 | 10 | 10.0 | 1.0 | 1.0 | — | 350-354 |
| `HQ_Score_VictoryCondition_Lose` | HQ | 4 Score | 16 VictoryCondition | 22 Lose | 5 | 1-5 | 10/90 | 10.0 | 1.0 | 1.0 | — | 355-358 |
| `HQ_Building_Destroyed_All` | HQ | 1 Building | 4 Destroyed | 0 All | 3 | 1-3 | 90 | 10.0 | 1.0 | 1.0 | — | 360-362 |
| `HQ_Building_Captured_All` | HQ | 1 Building | 5 Captured | 0 All | 2 | 1-2 | 60 | 10.0 | 1.0 | 5.0 | — | 363-364 |
| `HQ_Research_Completed_All` | HQ | 0 Research | 0 Completed | 0 All | 2 | 1-2 | 50 | 15.0 | 1.0 | 1.0 | — | 365-366 |
| `Intel_Bluff_Discovered_CamouflageBuilding` | Intel | 5 Bluff | 19 Discovered | 39 CamouflageBuilding | 3 | 1-3 | 10 | 20.0 | 1.0 | 1.0 | 17 | 367-369 |
| `Intel_Bluff_Discovered_RadioSilence` | Intel | 5 Bluff | 19 Discovered | 38 RadioSilence | 3 | 1-3 | 10 | 20.0 | 1.0 | 1.0 | 18 | 370-372 |
| `Intel_Bluff_Discovered_Interference` | Intel | 5 Bluff | 19 Discovered | 45 Interference | 3 | 1-3 | 10 | 20.0 | 1.0 | 1.0 | 19 | 373-375 |
| `Intel_Bluff_Discovered_Blitz` | Intel | 5 Bluff | 19 Discovered | 46 Blitz | 2 | 1-2 | 10 | 20.0 | 1.0 | 1.0 | 20 | 376-377 |
| `Intel_Bluff_Discovered_Fanatism` | Intel | 5 Bluff | 19 Discovered | 48 Fanatism | 1 | 1 | 10 | 20.0 | 1.0 | 1.0 | — | 378 |
| `Intel_Bluff_Discovered_Propaganda` | Intel | 5 Bluff | 19 Discovered | 47 Propaganda | 3 | 1-3 | 10 | 20.0 | 1.0 | 1.0 | 21 | 379-381 |
| `HQ_Building_Deployed_All` | HQ | 1 Building | 2 Deployed | 0 All | 1 | 1 | 50 | 5.0 | 1.0 | 1.0 | — | 382 |
| `Intel_Decoy_Deception_Building` | Intel | 6 Decoy | 18 Deception | 50 Building | 3 | 1-3 | 10 | 10.0 | 1.0 | 1.0 | 12 | 383-385 |
| `Intel_Decoy_Deception_Unit` | Intel | 6 Decoy | 18 Deception | 51 Unit | 5 | 1-5 | 10 | 20.0 | 1.0 | 1.0 | 13 | 386-390 |
| `Intel_EnemyBuilding_Deployed_All` | Intel | 9 EnemyBuilding | 2 Deployed | 0 All | 5 | 1-5 | 5 | 30.0 | 1.0 | 1.0 | 25 | 391-395 |
| `Intel_EnemyBuilding_Deployed_SupplyDepot` | Intel | 9 EnemyBuilding | 2 Deployed | 3 SupplyDepot | 5 | 1-5 | 5 | 30.0 | 1.0 | 1.0 | 26 | 396-400 |
| `HQ_Unit_Lost_All` | HQ | 2 Unit | 12 Lost | 0 All | 5 | 1-5 | 90 | 10.0 | 1.0 | 1.0 | — | 401-405 |
| `HQ_Unit_Lost_SupplyTruck` | HQ | 2 Unit | 12 Lost | 16 SupplyTruck | 5 | 1-5 | 10 | 90.0 | 1.0 | 1.0 | 14 | 406-410 |
| `HQ_Unit_Lost_ConstructionTruck` | HQ | 2 Unit | 12 Lost | 17 ConstructionTruck | 5 | 1-5 | 40 | 10.0 | 1.0 | 1.0 | — | 411-415 |
| `Intel_EnemyResearch_Completed_All` | Intel | 10 EnemyResearch | 0 Completed | 0 All | 5 | 1-5 | 10 | 10.0 | 1.0 | 1.0 | — | 416-420 |
| `HQ_Money_Resources_NearlyDepleted` | HQ | 3 Money | 15 Resources | 20 NearlyDepleted | 5 | 1-5 | 10 | 10.0 | 1.0 | 1.0 | — | 421-425 |
| `HQ_Money_Resources_Depleted` | HQ | 3 Money | 15 Resources | 19 Depleted | 5 | 1-5 | 15 | 10.0 | 1.0 | 1.0 | — | 426-430 |
| `HQ_Unit_Attacked_All` | HQ | 2 Unit | 7 Attacked | 0 All | 5 | 1-5 | 60 | 10.0 | 1.0 | 1.0 | 15 | 431-435 |
| `HQ_Unit_Ambushed_All` | HQ | 2 Unit | 8 Ambushed | 0 All | 5 | 1-5 | 70 | 10.0 | 1.0 | 1.0 | 22 | 436-440 |
| `HQ_Unit_OpenFire_All` | HQ | 2 Unit | 9 OpenFire | 0 All | 5 | 1-5 | 20 | 20.0 | 1.0 | 1.0 | 16 | 441-445 |

### 3.3 异常行（逐行核对的全部例外）

1. **Priority 组内不一致（仅 2 组）**
   - `HQ_Order_GoHome_All`（Faction 0，PrimaryType 11 Order，State 25 GoHome，TS 0 All）：**v1 #226 Priority=50**；v2–v5 #227–#230=20。
   - `HQ_Score_VictoryCondition_Lose`（0，PrimaryType 4 Score，State 16 VictoryCondition，TS 22 Lose）：v1 #355=10、v2 #356=10、v4 #357=10、v5 #358=10、**v3 #359=90**（#359 在 id/Content 顺序中排 v4/v5 之后）。
2. **Volume=0.4 恰 30 行**（不是所有指令/事件）：`HQ_Order_Stop_All` #221–#225、`HQ_Order_GoHome_All` #226–#230、`HQ_Order_Move_All` #231–#238、`HQ_Order_Attack_All` #239–#245、`HQ_Building_Started_All` #273–#277。`HQ_Order_ImpossibleOrder_All` 为 1.0。
3. **LifeDuration=5.0 仅 2 行**：#363、#364（`HQ_Building_Captured_All` v1、v2）；其余 237 行 1.0，包括同一族其它 Building 组与全部其它组。
4. **Version 不按 id/Content 顺序**：上条 Lose 组；`HQ_Order_Move_All` v1–v8 倒确实 #231–#238 连续，但不要把这个特例推广。
5. **缺省 0**：PrimaryType 缺 3 行（#284、#365、#366 = Research）；State 缺 12 行（#263–#267 Completed、#365–#366 Completed、#416–#420 Completed）；TypeSpecific 缺 112 行（All）；Faction 缺 143 行（HQ）。没有任何显式 0。

### 3.4 共享、顶层与入边的完整口径

- **入边**：递归扫全库 `T_LIST/T_MAPLIST/T_MAP/T_OBJECTREF` 后，239 条入边全部是 `TAcknowHQIntelContainerDescriptor #206.Content[0..238]`，对象集合与 #207–#445 双射；每行入度 1；**没有其它类/字段引用**。本类 239 行全部 `top=false`、无调试名（只能按 id / Content / 类筛）。
- **容器链**：`TWorldInterface #115030.SoundAndMusicSwitchDescriptor` → `TSoundAndMusicSwitchDescriptor #18514.AcknowManagerDescriptor` → `TAcknowManagerDescriptor #926.AcknowHqIntelContainer` → `TAcknowHQIntelContainerDescriptor #206.Content` → 239 行。每一跳都只有 1 条入边；`#206/#926/#18514/#115030` 全部 top=true；`#115030` 在 NDF 中无入边。
- **出边 0 共享**：239 个 SD、239 个 stream、239 个 FileName 全部 1:1；239 SD 入边=239 条 FXName（每 SD 1），239 stream 入边=239 条 TheSoundStream（每 stream 1）；0 孤儿行/SD/stream。SD 全 top-level，stream 全非 top。
- **同 manager 的兄弟**：`#926.AcknowUnitContainer → #927` 的 6,580 个 TAcknowUnitDescriptor 与本表无直接边；改本表时不要动 #927。

## 4. 怎么用 / 怎么改

1. **找到事件组**：按上表/ `distribution.event_groups.index` 用 Faction+PrimaryType+State+TypeSpecific 找组，再按 Version。例：想改“下达 Move 指令的播报”→ `HQ_Order_Move_All`，Faction 缺省 0、PrimaryType 11 Order、State 26 Move、TypeSpecific 缺省 0 All，Version 1–8，id #231–#238。若要从单位入口找：**找不到**——本类不挂单位，T-34 没有路径。
2. **只换一条现有声音（不留旧版）**：原版本表无共享，可以改该行 FXName 指向的 SD 的 TheSoundStream → stream.FileName 到新 `.ol`（并备三语 .ess）。但推荐仍克隆行+SD+stream，保留原行可回滚；SD 全 top-level 且可按 id 达，不要误改到别的 top-level SD。
3. **换某个事件的整套语音（加新候选）**：克隆该组全部行 → 每行克隆 SD（保留 `Settings_Identifier="GENERATED_ACKNOW_HQ"`）与 stream → FileName 换新 stem → 三份 `.ess` 放到 `allplatforms/sound/assets/sons/generated/acknows/{fr,ger,us}/<小写stem>.ess` → 新行 append 到 `#206.Content`。新行无入边就无效。
4. **只加一个变体**：克隆该组任一行 → `Version=N+1`（原版组内连续 1..N；全表最大 N=8 只是数据事实，不是已验证硬上限）→ 新 SD/stream → append。组内选择是否等概率随机未测。
5. **不要造新事件触发**：`PrimaryType/State/TypeSpecific/Faction` 是事件键，本类没有任何触发对象；改键只是把候选挪走（是否命中未测）。新增枚举组合前先确认游戏会查那个键；FOW、未用 State/TS 值目前 0 行，缺省不代表可随手补。
6. **本地化**：`.ol` 不是 `.ogg`；每个 stem 要 fr/ger/us 三份 `.ess`。要换法语/德语/英语台词就换对应子目录的 `.ess`（不要改 FileName 扩展名）。语言按什么选、缺一份时回退/静音/报错都未测（HQI-T9）。本类无可改的文本 token。
7. **改完自检**：新行在 `#206.Content`；`FXName` 的 SD 仍只有 `GENERATED_ACKNOW_HQ` + `TheSoundStream`（无 SoundSettingsForLoading/UseSpecialLoop）；stream 只有 FileName 且 `.ol` 三语存在；四元组/Version 符合预期；`#206.Content` 未重排/漏行；不要改 `#927` 单位表或 `TWorldInterface.AcknowHQ` UI Map。

## 5. 坑

1. **不是“国别/文本”表**：无 MotherCountry/Nationalite/文本/LocalisationHash/Language；`Faction` 只有 0=HQ、1=Intel。不要拿单位表的 MotherCountry/Action 改法套用。
2. **同名 TypeSpecific 不同枚举**：本类 `THQIntelTypeSpecific`：16=SupplyTruck、22=Lose、38=RadioSilence、50=Building；单位表 `TAcknowUnitType`：22=Tank、16=Multirole……数字不可通用。
3. **缺失 = 默认 0，且 0 有意义**：Faction 0=HQ（143 行）；PrimaryType 0=Research（3 行）；State 0=Completed（12 行）；TypeSpecific 0=All（112 行）。不能补 0、不能当未知。数据里没有显式 0。
4. **不只是“情报”**：143/239 行是 HQ_ 前缀（44 组）己方反馈；只有 96 行（30 组）是 Intel_ 前缀。按文件名看最直观（HQ_Order/HQ_Unit/HQ_Building/HQ_Score/HQ_Money/HQ_Research/HQ_EnemyUnit vs Intel_Bluff/Intel_Decoy/Intel_EnemyBuilding/Intel_EnemyResearch）。
5. **没有笛卡尔积**：PrimaryType 12 × State 31 × TypeSpecific 56 × Faction 2 的可能组合极大，原版只 74 组/239 行。FOW(7) 0 行；State 6/10/13/20/21 无行；TS 21 个命名值无行。不要假设每组固定 5 条、4 动作齐全之类（那是单位表的事）。
6. **Version**：组内 1..N 连续无重，239/239 文件名尾数 = Version。但 **#359 是 Lose v3 却排在 v4/v5 后**；Content/id 顺序不是 Version 顺序。N 最大 8（Move 组），别按 6 封顶。
7. **两处 Priority 异常**：#226（GoHome v1）=50（其余 20）、#359（Lose v3）=90（其余 10）。不要按组首行复制断言全组；也不要随意“修正”。
8. **Volume 0.4 不是所有 Order**：Stop/GoHome/Move/Attack + Building_Started 共 30 行；ImpossibleOrder=1.0。0.4 之外全 1.0。
9. **LifeDuration 5.0 仅 Capture v1/v2**：#363/#364；其余 237 行 1.0。不是 Capture 全组，也未必是音频长度。
10. **SoundSet 未知 > 不要臆测**：108 行/23 组、23 个值 1–26 1:1；131 行缺省；无 RTTI/枚举表同名类型；只是旧标签“音效组”。别当 TSoundDescriptor 设置或布尔开关。
11. **无共享也要克隆**：本表 239 SD/stream/文件名全部 1:1、0 共享（与单位表 788 共享 SD/1904 行相反）；但 SD 全 top-level（按 id 独立可达），克隆/记录仍是最安全改法。复制行时复用同一 SD 会让两行共享。
12. **无名字可搜**：239 行全 top=false、无 ClassNameForDebug/_ShortDatabaseName；按 #207–#445、#206.Content 下标或按类筛。SD 却全 top=true（#446–#684），stream 全 top=false。
13. **必须 append 到 #206.Content**：克隆行不 append = 无入边/不进表。原版 Content[i].id=207+i、SD=id+239、stream=id+478 只是数据巧合，不要写死；新行能否命中、Content 顺序是否敏感未测（HQI-T10）。
14. **二进制属性顺序有 12 种**：声明顺序固定，但对象里属性出现顺序不同（例 #396 的 SoundSet/Faction 排在 PrimaryType 前）。脚本必须按属性名读。
15. **`.ol` 不是 `.ogg`**：239 个全是 `.ol`、都在 Generated/Acknows；每个 stem 需 fr/ger/us 三份 `.ess`（717 全在）。别套 unit ack 的 `.ogg→.ess` 单文件。
16. **三个近名别混**：`TWorldInterface.AcknowHQ` = UI Map（不是表）；`TAcknowHQIntelContainerDescriptor #206` = 本表容器；`TAcknowUnitContainerDescriptor #927` = 单位表容器。`TAcknowManagerDescriptor #926` 同时指 #206 与 #927。
17. **`TWargameEventInfoManagerDescriptor #114252` 不是 HQ 参数源**：它只有 `SoundAcknowUnitPriority=1` / `SoundAcknowUnitDuration=5`（Unit 命名，无 HQ 字段，NDF 无入边）。`PlayEventMessageSounds=True` 也只是可能总开关。
18. **只读**：本轮未启动游戏、未改 NDF/资源；所有运行期说法均未实测，tests 全部 not_run。

## 6. 证据（复核口径）

- **全量/规模**：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类。按类筛出 239 个 TAcknowHQIntelDescriptor（class_id 30，id #207–#445 连续，top=false，无 ClassNameForDebug/_ShortDatabaseName）；与 `schema_reference.objects=239`、`UNIT_SCHEMA.md` L315 一致。
- **属性**：11 个声明属性（prop id 164–174；声明序 FXName, Version, Priority, TimeBeforeLooping, Volume, PrimaryType, State, TypeSpecific, LifeDuration, SoundSet, Faction）。填充 239×6+236+227+127+108+96=**2,228** 次，与 schema_reference 的 used/total 完全一致，0 未知 prop。每对象属性数 6:2、7:1、8:35、9:108、10:66、11:27；12 种序列化顺序。
- **官方枚举**：从 `WarGame3.exe`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）PE 枚举反射表解出：enum meta 表文件偏移 26823668 起（12 B/条）；成员值对数组 VA `0x1D950A0`（PrimaryType，12 个：0–11）、`0x1D95108`（State，31 个：0–30）、`0x1D95208`（Faction，2 个：0–1）、`0x1D95220`（TypeSpecific，56 个：0–57 缺 13、14）。C++ 类型名亦见 `re_rtti.txt` L6629–6702。逐值与文件名/语义吻合（TS 16→SupplyTruck、State 24 Stop→Order_Stop、PT 11 Order→HQ_Order…）。
- **默认 0**：Faction=1 的 96 行文件全 `Intel_*`，缺省 143 行全 `HQ_*`；PrimaryType 缺 3 行=Research，State 缺 12 行=Completed，TypeSpecific 缺 112 行=All；数据里无显式 0。含默认后 PrimaryType 11 种、State 26 种、TypeSpecific 35 种、Faction 2 种。
- **事件组**：`(Faction,PrimaryType,State,TypeSpecific)`（缺省取 0）恰分 74 组：大小 1:19、2:11、3:13、4:2、5:26、6:1、7:1、8:1；组内 Version 连续 1..N、无重复；无重复 `(key,Version)`；239/239 文件名尾数=Version；原版 `(PrimaryType,State,TypeSpecific)` 三元组已唯一。
- **入边**：递归扫 T_LIST/T_MAPLIST/T_MAP/T_OBJECTREF → 239 条全来自 `#206.Content[0..238]`，精确覆盖 #207–#445，每行入度 1，无其它类/字段。`#206` ←1 `#926.AcknowHqIntelContainer`；`#926` ←1 `#18514.AcknowManagerDescriptor`；`#18514` ←1 `#115030.SoundAndMusicSwitchDescriptor`；`#115030` 无 NDF 入边；这些对象 top=true。#927/#926/#18514 同链验证。
- **出边**：239 FXName → SD #446–#684（239 个、1:1，sd.id=HQ.id+239）；SD 全部只有 `{Settings_Identifier, TheSoundStream}`，239/239 `GENERATED_ACKNOW_HQ`；SD 入边均只有对应 FXName；239 SD 全部 top=true（全库 272 个 top-level SD 中 #446–#684 占 239）。239 TheSoundStream → stream #685–#923（239 个、1:1，st.id=HQ.id+478）；stream 只有 FileName，全 `.ol`、同目录、239 个不同 stem（143 HQ_* + 96 Intel_*）；stream 入边均只有对应 SD；HQ stream 全部 top=false（全库唯一 top-level stream #103337）。
- **语料**：`vfs_index.json`：239 stem × fr/ger/us = **717/717 .ess 存在**（11,142–60,782 B，总 19,726,581 B）；`generated/acknows` 下 6,181 个 `.ess` = 5,464 单位 ack + 239×3。`rd_mod/.../v1.1.0-dev.1/local-artifacts.csv`：`generated/acknows/*.ess` 6,181 行 / 5,703 个不同 basename（5,464 + 143 hq + 96 intel）；本表 239 全命中 0 缺。
- **数值**：Version 1:74/2:55/3:44/4:31/5:29/6:3/7:2/8:1；Priority 10:101/40:32/50:27/20:23/5:20/80:10/90:9/60:7/15:5/70:5；TBL 10.0:164/5.0:33/20.0:25/30.0:10/90.0:5/15.0:2；Volume 1.0:209/0.4:30；LifeDuration 1.0:237/5.0:2。行数按 Faction：HQ 143 / Intel 96。
- **异常**：GoHome v1 #226 Priority=50 vs 20；Lose v3 #359=90 vs 10；Volume 0.4 的 30 行=#221–245 + #273–277；LifeDuration 5.0 仅 #363/#364。
- **SoundSet**：108 行/131 缺省；23 值 1–26（无 5/11/24）与 23 组 1:1、组内固定（映射见 §2.3）；RTTI 与 exe 枚举表无同名枚举；旧 `zh_labels.json` 标“音效组”。
- **对照**：TAcknowUnitDescriptor 6,580 行/9 属性/`#927`；键 MotherCountry×TypeSpecific(TAcknowUnitType)×Action×Version；Priority/TBL/Volume 恒 1/5.0/1.0；5464 SD、788 个共享（被 2–6 行用）；.ogg 单 .ess；Version 1–6 有 48 行文件名≠Version（详见其深档）。
- **RTTI**：`re_rtti.txt` L6629–6702 有 TAcknowHQIntelDescriptor、TAcknowHQIntelContainerDescriptor、TAcknowDescriptor（基类）、TAcknowManagerDescriptor、TAcknowManager、TAcknowSoundReferenceContainer、TUnitAcknowSoundReference、THQIntel* 的 traits。NDF 只存在 5 个具体 Acknow 类（无 TAcknowDescriptor 对象）。
- **无关项**：`TWorldInterface.AcknowHQ` 是 UI Map（Scene_2D_TopInterface→TRAN CalqueArray_TopUI），非本表；`PlayEventMessageSounds=True` 为候选总开关。`TWargameEventInfoManagerDescriptor #114252` 只有 SoundAcknowUnitPriority=1/SoundAcknowUnitDuration=5（无 HQ 字段、无 NDF 入边）。
- **旧资料**：`bigmek_data/schema/class_schema_all.json` 有 239/11 计数但无语义；`zh_labels.json` 给出旧标签（LifeDuration=持续时间、SoundSet=音效组、TimeBeforeLooping=循环前时间、Volume=音量、Priority=优先级）。WGRD Mod Toolkit `parameters/*.md`+tutorials 与 rd_mod docs grep `AcknowHQIntel|GENERATED_ACKNOW_HQ|AcknowHqIntel|HQIntel` → **0 命中**；`00-overview.md`/`06-misc.md` 无本类。
- **只读**：本轮未启动游戏、未改 NDF/资源；tests 全部 not_run。

## 7. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）、§3（只读范围）。
- `data/reports/schema_reference.json` → TAcknowHQIntelDescriptor（objects 239；11 props；prop id 164–174）与 TAcknowHQIntelContainerDescriptor / TAcknowManagerDescriptor / TAcknowUnitContainerDescriptor。
- `docs/UNIT_SCHEMA.md` L315（239 objects，11 props）、L503–504（Container 1 / Manager 2）；`docs/NDF_DATA_GRAMMAR.md` §3.1–3.2（L140–195；`GENERATED_ACKNOW_HQ` 样例、`.ol→fr/ger/us .ess`）；`docs/UNIT_AUTHORING_GUIDE.md`。
- `data/modules/deep/TAcknowUnitDescriptor.json` / `docs/modules/deep/TAcknowUnitDescriptor.md`（6580 行兄弟类逐项对照）。
- `data/modules/deep/TSoundDescriptor.json` / `docs/modules/deep/TSoundDescriptor.md`（6117 SD；239 GENERATED_ACKNOW_HQ 1:1 指向本表）；`TSoundStream.json` / `TSoundStream.md`（5938 stream；239 `.ol` 三语 .ess）。
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65…9dc2c8`）只读全量复算 + `core/ndf.py`；`data/reports/schema_classes.json`。
- `data/reports/vfs_index.json`（31,263 条；本表 717 .ess 全存在）；`archive/research/rd_mod-src/development/versioning/v1.1.0-dev.1/local-artifacts.csv`（generated/acknows .ess，6,181 行 / 5,703 basename）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6629–6702（Acknow 类族与 THQIntel* 枚举 traits）。
- `WarGame3.exe`（`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B，SHA-256 `FE70E785…82ECDE`）枚举反射表：meta 表文件偏移 26823668；成员数组 VA `0x1D950A0`/`0x1D95108`/`0x1D95208`/`0x1D95220`（PE 解析，只读）。
- `archive/shelved/projects/editor/zh_labels.json`（旧标签：持续时间 / 音效组 / 循环前时间 / 音量 / 优先级）；`archive/shelved/bigmek_data/schema/class_schema_all.json`（239/11 计数）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md` 与 tutorials（关键词 0 命中）；`archive/research/rd_mod-src/development/docs`（0 命中）；`docs/modules/00-overview.md`、`06-misc.md`（无本类）。
- web_search：`Wargame Red Dragon AcknowHQIntelDescriptor`、`Wargame Red Dragon HQIntel modding`、`Wargame Red Dragon SoundSet PrimaryType`、`HQIntelTypeSpecific`（无本类字段语义；通用 NDF 工具：<https://github.com/ev1313/wgrd-cons-tools>、<https://github.com/is-consulting/moddingSuite>）。

## 8. 实验规格（全部 `not_run`，由 lead 测试通道执行）

| id | 实验 | 判据 / 预期 |
|---|---|---|
| **HQI-T1** | 查表键：以 HQ_Order_Move（#231–#238：Faction 0、PT 11 Order、State 26 Move、TS 0 All）为基线；把 8 行 FXName 全指向 HQ_Order_Stop 的 SD #460（或克隆）；下 Move → 应播 Stop 声。再克隆改 State 26→25 / TS 0→1，下 Move 看是否不再命中。 | 验证 (Faction,PrimaryType,State,TypeSpecific) 四元组是运行期键，并分别验证维度。 |
| **HQI-T2** | 把 Move 8 个变体 FXName 分别指向 8 条听感可区分的声音；连续下 40 次 Move 记录出现次数；再删 v2..v8、克隆增 v9。 | 判断 Version 是等概率随机、首条、轮播、加权；是否允许 >8/删除兼容。 |
| **HQI-T3** | Priority：Move 组克隆改 40→95（或 5），紧接触发 HQ_Unit_Attacked（60）与 Move；再对照 #226=50、#359=90。 | 判断 Priority 是否被读、越大越优先？打断/排队/混播？ |
| **HQI-T4** | TimeBeforeLooping：Move 克隆改 5→0.5/60，快速连下 Move 10 次；再把 Lost_SupplyTruck 90→1、OpenFire 20→0.5。 | 单位是否秒？按行还是按组冷却？ |
| **HQI-T5** | Volume：Move 组 0.4→1.0（再试 0.1/0），对比响度；只改一个 Version 看同组是否大小声。 | 验证 0.4 是否比 1.0 小 60%、是否乘总线、行级作用。 |
| **HQI-T6** | LifeDuration：#363/#364 的 5.0→1.0，触发建筑被占；把 Move 1.0→5.0。 | 它是否控制提示停留/队列存活/音频时长（5s vs 1s）？是否只管 UI？ |
| **HQI-T7** | SoundSet：Move 组（原 2）删去/改 1/改 11/24；并发 Move+Stop/ImpossibleOrder；给无 SoundSet 的 Attacked 组加 1。 | 是否是音频组/槽位；是否导致替换/排队/丢播。 |
| **HQI-T8** | Faction/默认 0：HQ_Order_Move 加 Faction=1；Intel_Bluff_Deployed 删 Faction；对 Completed 行显式写 State=0/TS=0、Research 行写 PrimaryType=0，对比省略行为。 | Faction 是否参与键；省略 0 与显式 0 是否等价。 |
| **HQI-T9** | .ol 语言：把某 stem 的 fr/ger/us 三份 .ess 改成三版可辨声音，切游戏语言到法/德/英触发；再移走一份；再把 .ol 改名 .ogg。 | 选哪份目录（us=英语？）、按客户端还是会话语言；缺一份的回退；.ol 是否必须。 |
| **HQI-T10** | 新链/入表：#231 克隆 + 新 SD/stream + 新 .ol 三语 + Version=9，append 到 #206.Content 末尾；再试插中间/改顺序/删行；试新 SD 不 top。 | 是否必须 append、顺序敏感否、N 上限、SD 是否要 top、偏移是否硬编码。 |
| **HQI-T11** | 把 #115030.PlayEventMessageSounds=True→False，分别触发 Move/Attacked/Bluff；再把 #114252 的 SoundAcknowUnitPriority/Duration 1/5→0/0，触发单位 ack 与 HQ 播报。 | PlayEventMessageSounds 是否本类总开关；#114252 是否只管单位 ack。 |

## 9. 未解问题

1. 运行期查表键是否精确等于 `(Faction,PrimaryType,State,TypeSpecific)`？Version 是等概率随机、固定首条、轮播还是权重？原版三元组已唯一分组，Faction 是否独立参与键？
2. 各事件组的触发条件分别是什么？FOW(7) 为什么 0 行；State 的 Danger(6)/Spotted(10)/ImpossibleProduction(13)/Stealth(20)/InProgress(21) 与 21 个未用 TypeSpecific 值是真的没触发，还是被脚本/其它系统使用？
3. SoundSet 到底是什么：23 值 ↔ 23 组 1:1、另 131 行缺省——排队/互斥/替换槽位，还是历史遗留？为什么恰好这 23 组有？
4. Priority / TimeBeforeLooping / Volume / LifeDuration 的精确含义、单位、作用域（行/组/事件）：Priority 越大越优先？TBL 按组还是按行冷却？LifeDuration 是 UI 提示还是队列存活？为什么只有 #363/#364=5.0？
5. 两处 Priority 异常（#226=50 vs 20；#359=90 vs 10）是有意还是旧数据错误？#359 为何在 Content/id 顺序上排在 v4/v5 后？
6. `.ol` 的语言分派：fr/ger/us 怎么选（客户端语言？us=英语？）；缺一份时回退另一语言/静音/报错？更多语言是否只有三份？
7. “文本”在哪：本类无文本/本地化 token/标题；屏幕上的提示文字是否另由某个类/本地化表按同一枚举键驱动？LifeDuration 是否就是其显示时长？
8. 谁触发这些播报：`TWorldInterface.PlayEventMessageSounds` 是不是总开关？`TWargameEventInfoManagerDescriptor #114252` 为什么只有 SoundAcknowUnit*？`TAcknowManager` 实现与仅 RTTI 可见的 `TAcknowSoundReferenceContainer` / `TUnitAcknowSoundReference` 是什么关系？
9. 为什么 HQ/Intel 两个家族、PrimaryType 又把二者完全分开？Faction 是纯显示样式/索引，还是决定播报位置/总线？
10. 239 个 SD 全 top-level（而 stream 只有 #103337 top）——引擎按 top-level 列表枚举还是只沿 FXName？新增 SD 是否必须 top、能否共享/复用？
11. Version 上限是 8 吗（只在 HQ_Order_Move 见 v8）？增 v9 或删中间版本会怎样（HQI-T2/T10）？
12. 新行/重排是否安全：引擎线性扫 #206.Content、哈希，还是假定 id 连续（HQ=207+i、SD=id+239、stream=id+478）？Content 顺序影响同 Version 选择吗？
13. TypeSpecific 的 1–12 建筑类型、15 HQ、54–57 特殊建筑等在本表外是否同一 `THQIntelTypeSpecific` 枚举的其它用法？13、14 的空洞是删除还是从没用？
14. 239 行是否全部实机可达？是否有废弃行/仅特定模式/旧版本事件？原版 74 组是否按战役/多人模式或 HUD 区域分组？
15. 以上运行期机制未确认：未逆向 `TAcknowManager`，只做了 NDF 全量复算 + exe 枚举反射表读取。
