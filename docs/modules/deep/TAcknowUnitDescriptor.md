# TAcknowUnitDescriptor — 单位语音应答描述符

> **状态**：`needs_test` · **置信度**：`确定`（结构 / 全量数据复算；运行期语义未测）
> **档案**：[TAcknowUnitDescriptor.json](../../../data/modules/deep/TAcknowUnitDescriptor.json) · 2026-12-21 · `deep-acknow`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…c2c8`，126,019 对象 / 375 类）只读全量复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。本轮未启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TAcknowUnitDescriptor 是“单位语音应答表”的一行**：`MotherCountry 国家 × TypeSpecific 兵种语音型 × Action 动作 × Version 变体 → FXName → TSoundDescriptor → TSoundStream → .ogg`。6,580 行，整张表由 `TAcknowUnitContainerDescriptor #927.Content` 持有，经 `TAcknowManagerDescriptor #926` / `TSoundAndMusicSwitchDescriptor #18514` 挂在 `TWorldInterface #115030` 下。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **6,580**（id #928–#7507，连续） |
| 声明属性 | **9**：FXName、Version、Priority、TimeBeforeLooping、Volume、MotherCountry、TypeSpecific、Action、Nationalite |
| 字段填充 | 前 8 个各 6,580；Nationalite 1,203 |
| 入边 | **6,580 条 / 1 个 owner**：`TAcknowUnitContainerDescriptor #927.Content[0..6579]`，每条 1 入边 |
| 被引用 | **6,580 / 6,580**（无孤儿）；全库没有其它类引用 |
| 出边 | 6,580 → **5,464** 个 TSoundDescriptor → 5,464 个 TSoundStream → 5,464 个不同 `.ogg` |
| 组合 | **1,570 / 2,184** 个 (国家, 型, 动作) 组合（21 国 × 26 型 × 4 动作，缺 614）；400 个 (国家, 型) 对 |
| 共享 | **788** 个 SD 被 2–6 行用（1,904 行）；4,676 个 SD 单用 |
| T-34 | RDA × 22 → **17 行**：#1828–#1844（Select 6 / Move 5 / Attack 5 / Event 1） |

## 1. 它做什么

### 1.1 在语音系统里的位置

```text
TWorldInterface #115030
  .SoundAndMusicSwitchDescriptor → TSoundAndMusicSwitchDescriptor #18514
      .AcknowManagerDescriptor → TAcknowManagerDescriptor #926
          ├─ .AcknowUnitContainer → TAcknowUnitContainerDescriptor #927
          │      .Content[6580] → TAcknowUnitDescriptor #928…#7507      ← 本类
          │          .FXName → TSoundDescriptor #7508…
          │              .Settings_Identifier = "GENERATED_ACKNOW_UNIT"
          │              .TheSoundStream → TSoundStream #12972…
          │                  .FileName = "GameData:/Assets/Sons/Generated/Acknows/TankSelect1_US.ogg"
          │                      ↳ 包内 allplatforms/sound/assets/sons/generated/acknows/tankselect1_us.ess
          └─ .AcknowHqIntelContainer → TAcknowHQIntelContainerDescriptor #206
                 .Content → 239 个 TAcknowHQIntelDescriptor               ← 兄弟类（HQ 情报）
```

- 一行 = 一条音频候选：**国家 / 兵种语音型 / 动作 / 变体号** 全部对上才命中。数据上每个 (国家, 型, 动作) 组合有 1–6 条 `Version` 平行行，文件名尾部数字基本等于 Version；选择机制（随机 / 按 Version）未测。
- 6,580 个对象全部 `top=false`、无 `ClassNameForDebug` / `_ShortDatabaseName`；只能按 id 或容器下标定位。
- `TWorldInterface.AcknowHQ` 是 UI 用 Map（`Scene_2D_TopInterface → TRAN CalqueArray_TopUI`），**不是** 这个 6,580 行容器。`TAcknowManagerDescriptor.AcknowHqIntelContainer` 才是 239 条 HQ 语音。
- `TWargameEventInfoManagerDescriptor #114252`（`ControllerName=EventInfoManagerController`）的 `SoundAcknowUnitPriority=1`、`SoundAcknowUnitDuration=5` 与本表全量常量 Priority=1、TimeBeforeLooping=5.0 同值；`#114252` 在 NDF 中无可见入边（top=false），是否默认值来源未验证。

### 1.2 数字速查

- 每组合行数分布：1:385、2:30、3:2、4:20、5:749、6:384。
- 按动作组合数：Select 400、Move 400、Attack 384、Event/Damage 386。
- 5,464 个 SD **全部只有 2 个属性**（`Settings_Identifier="GENERATED_ACKNOW_UNIT"`、`TheSoundStream`）；无 `SoundSettingsForLoading`、无 `UseSpecialLoop`。TSoundStream 全部只有 `FileName`。
- 5,464 个不同 `.ogg` basename 在 rd_mod 的 `local-artifacts.csv` → `generated/acknows/` 中**全部有同名 `.ess`（0 缺）**。该目录 5,703 basename = 5,464 ack + 143 `hq_*` + 96 `intel_*`。
- 全库 TSoundDescriptor 6,117 个：5,464 个只被本类引用；239 个给 HQ（`GENERATED_ACKNOW_HQ`）；其余 414 个非 ack。本类 5,464 个 SD 与 TSoundHappening 的 373 个没有交集（按 SD 入边核对）。
- 常量：Priority=1、TimeBeforeLooping=5.0、Volume=1.0（均 6,580/6,580）；Nationalite=1 仅 1,203 行（POL/RDA/TCH/URSS 四国，见 §2.5）。

## 2. 9 个声明属性（全部）

| 属性 (prop id) | 类型 | 填充 | 含义 / 典型值 / 改法 |
|---|---|---:|---|
| `FXName` (181) | `ObjectReference` | 6,580 | **唯一音频出口** → `TSoundDescriptor`。本表 5,464 个 SD 只有 `Settings_Identifier` 与 `TheSoundStream` 两属性；全是 `GENERATED_ACKNOW_UNIT`。`TheSoundStream → TSoundStream.FileName` 是逻辑名（`GameData:/…/Acknows/*.ogg`），包内真实文件是同名 `.ess`。典型：`#928 → SD #7508 → Stream #12972 → TankSelect1_US.ogg`。**改法**：克隆行 → 克隆 SD → 克隆 stream 改 FileName；不要直接改被 2–6 行共享的 SD/stream。 |
| `Version` (182) | `Int32` | 6,580 | **同组变体号** 1–6。分布 1:1568、2:1183、3:1155、4:1155、5:1135、6:384。同组通常 1..N 平行行（Select 多为 6、Move/Attack 多为 5、Event/Damage 多为 1）。有重号/缺号/文件名≠Version（见 §2.4）。**改法**：新增变体克隆同组一行、Version=N+1、换新 SD，append 到 Content。不要当主键。 |
| `Priority` (183) | `Int32` | 6,580 | 播放优先级。**全表恒 1**（唯一值）。与 `#114252.SoundAcknowUnitPriority=1` 同值（关系未验）。**改法**：不改；不是音量。 |
| `TimeBeforeLooping` (184) | `Float32` | 6,580 | 字面“循环前等待”，单位疑为秒（未验）。**全表恒 5.0**；与 `#114252.SoundAcknowUnitDuration=5` 同值。**不是**音频淡入/循环标记（本表 SD 无 `SoundSettingsForLoading`）。**改法**：只做实验（AUD-T7）。 |
| `Volume` (185) | `Float32` | 6,580 | 单条语音音量倍率。**全表恒 1.0**（无按国别/兵种变化）。**改法**：可试 0.2/0（未测）；不是修坏路径的字段。 |
| `MotherCountry` (186) | `TableString` | 6,580 | **国家代码 / 语音语言组**（21 个）。行数：SA 414、ISR 363、YUG 357、HOL 355、FIN 327、ITA 313、URSS 303、US/UK/FR/RDA/POL/TCH/ANZ 各 300、JAP 296、NK/ROK 295、DAN/SWE/NOR 293、CHI 283。**没有 CAN、RFA**（单位表有 23 国）。文件语言后缀≠代码：DAN→`_DA`、HOL→`_NL`、YUG→`_YOU`、SA 的 40–42→`_UNITA`、ITA→`ita_…` 小写短语命名。**改法**：克隆行改此字符串即可借语料（FIN 39 就复用 ISR）；CAN/RFA 无行无文件，见 §3.2。 |
| `TypeSpecific` (187) | `Int32` | 6,580 | **兵种语音型**（= 单位 `AcknowUnitType`；RTTI 有 `TAcknowUnitType` 枚举）。26 值；26 值表与行数/单位数见 §2.2。**改法**：要换单位音色改的是**单位** `AcknowUnitType`，不是 `TypeForAcknow`。37/38/39 是复制组（38 = 25 艘舰艇；37/39 无单位使用）。 |
| `Action` (188) | `Int32` | 6,580 | **动作键**（RTTI 有 `TAcknowUnitAction` 枚举）：1=Move、5=Attack、22=Select、23=Event/Damage。23 的文件名混用：182 行 `Event*` + 205 行 `Damage*`（含 `LiInfDamage2_Reserve_ISR.ogg`）。行数：22→2,375、1→1,996、5→1,822、23→387。**改法**：改某动作行的 FXName 换声音；不要靠改 Action 造触发。 |
| `Nationalite` (189) | `Int32` | 1,203 | 阵营/国籍标记常量。只有 1,203 行有，**全 =1**，且恰为 POL 300、RDA 300、TCH 300、URSS 303 四国（整块）。单位表同名字段是 8 国 PACT=1（多 CHI/FIN/NK/YUG），两者不同；**不能当 PACT 标志**。**改法**：不要补 0/1；作用未测（AUD-T8）。 |

### 2.1 `Action`：4 个值

| 值 | 文件动词 | 行数 | 组合数 | 备注 |
|---:|---|---:|---:|---|
| 1 | `Move` | 1,996 | 400 | 移动/指令确认 |
| 5 | `Attack` | 1,822 | 384 | 攻击确认 |
| 22 | `Select` | 2,375 | 400 | 选中应答（最多；通常是 6 条变体） |
| 23 | `Event` 或 `Damage` 混用 | 387 | 386 | 182 行 Event* + 205 行 Damage*；schema_reference 只写 Damage；触发未测 |

全表 4 个动作并不齐全：有的 (国家, 型) 只有 1–3 个动作，见 §3。

### 2.2 `TypeSpecific`：26 个值

“标签”来自 5,464 个 `.ogg` 文件名前缀，不是官方枚举名（EXE 中没有枚举成员名）。单位数列 = 2,204 个 `TUniteAuSolDescriptor.AcknowUnitType` 的计数。

| 值 | 文件名前缀 / 标签 | 行数 | 单位数 | 说明 |
|---:|---|---:|---:|---|
| 12 | `LiInf…_Reserve` (Reserve) | 17 | 1 | 仅 ISR；`LiInfSelect7–12_Reserve_ISR.ogg` 等；唯一单位 `Unit_Miluim #19540` |
| 15 | AirSup | 99 | 11 | 仅 FIN/HOL/ISR/ITA/SA/YUG 6 国 |
| 16 | Multirole | 93 | 13 | 6 国；HOL/FIN/ISR 缺 Event |
| 17 | GroundAtk | 96 | 8 | 6 国；SA/ITA 缺 Event；`Unit_MB339CB_ANZ` 指 17 但 ANZ 无行 |
| 18 | SEAD | 79 | 2 | 仅 HOL/ISR/ITA/SA/YUG 5 国；2 个单位均 ISR |
| 22 | Tank | 354 | 284 | 21 国；T-34 用 22 |
| 23 | Vehicle | 356 | 155 | 21 国 |
| 24 | Reco | 356 | 267 | 21 国 |
| 25 | Logistic | 266 | 78 | 21 国；**13 国缺 Attack**（只有 US/UK/FR/RDA/URSS/POL/TCH/ANZ 有） |
| 26 | Command | 357 | 79 | 21 国 |
| 27 | AttackHeli | 353 | 353 | 21 国；单位侧 353 个（含大量固定翼，别按字面理解） |
| 28 | Engineers（部分借 LiInf） | 341 | 12 | 缺 FIN；CHI/ISR 用 LiInf；YUG 16 Engineers + 1 Command；SA 18 行 |
| 29 | Transport | 355 | 302 | 21 国 |
| 30 | MissileAA | 357 | 130 | 21 国 |
| 31 | CanonAA | 355 | 62 | 21 国 |
| 32 | ArtShell | 322 | 108 | 21 国；JAP 15 ArtShell + 1 ArtRckt |
| 33 | LiInf | 340 | 219 | **缺 ISR**；但 9 个 ISR 步兵仍指 33（无行，见 §3.2） |
| 34 | SFInf（部分借 LiInf） | 351 | 14 | HOL/NK/ROK 全用 LiInf；FIN/YUG 16+1；CHI 仅 11 行 |
| 35 | ArtRckt（部分借 ArtShell） | 348 | 48 | HOL/NK/ROK 用 ArtShell；其余 ArtRckt |
| 36 | ATInf（部分借 LiInf） | 357 | 29 | CHI/HOL/NK/ROK 用 LiInf；其余 ATInf |
| 37 | Logistic / Command / Destroyer / Tank 混合 | 302 | 0 | **无单位用**；缺 ITA；按国借 25/26/22/军舰语料；DAN/SWE/NOR 还缺 Attack |
| 38 | Vehicle / Command / Destroyer / Tank 混合（**舰艇组**） | 338 | 25 | 缺 ITA；**25 个单位全是舰艇**（Barge/Chamsuri/Komar/Nanuchka/Osa/Pegasus/Pohang/Shmel/Tarantul/…） |
| 39 | Tank / Command / Destroyer 混合 | 338 | 0 | **无单位用**；缺 ITA；FIN 39 的 Select v1–6 复用 ISR 的 `TankSelect1–6_ISR.ogg` |
| 40 | LiInf (UNITA) | 17 | 1 | 仅 SA；`_UNITA` 后缀；`Unit_B10_UNITA_SA #18735` |
| 41 | Buffalo (UNITA) | 16 | 2 | 仅 SA；`Unit_Buffalos_85_SA #18854`、`Unit_Buffalos_SA #18855` |
| 42 | MissileAA (UNITA) | 17 | 1 | 仅 SA；`Unit_Stinger_UNITA_SA #19883` |

> 单位侧 `AcknowUnitType` 用 24 个值（不用 37/39）：22:284、27:353、29:302、24:267、33:219、23:155、30:130、32:108、26:79、25:78、31:62、35:48、36:29、38:25、34:14、16:13、28:12、15:11、17:8、18:2、41:2、12:1、40:1、42:1。

### 2.3 `MotherCountry`：21 国（+ CAN/RFA 缺口）

`MotherCountry` 是 `TableString`（不是数字；schema_reference 的 samples `"343","344","345"` 其实是字符串表索引 = US/UK/FR）。按对象/国家分布的完整表见 §3.1。语言文件名后缀：`DAN→DA`、`HOL→NL`、`YUG→YOU`、`SA→SA`（40–42 用 `UNITA`）、ITA 用 `ITA_…` 前缀。

### 2.4 `Version`：1–6，有缺号/重号

- 分布：1:1568、2:1183、3:1155、4:1155、5:1135、6:384。
- 每动作同组行数：Select 6:381 / 5:14 / 4:4 / 3:1；Move 5:394 / 4:5 / 6:1；Attack 5:341 / 2:29 / 4:11 / 3:1 / 6:2；Event/Damage 1:385 / 2:1。
- **异常**：DAN、NOR 的 ArtShell(32) Attack 只有 Version 4,5（`ArtShellAttack4/5_DA`、`_NOR`）；URSS 37/38/39 Move 的 v2 和 v3 都指 `#8775 DestroyerMove2_URSS.ogg`（v1→#8774 Move1、v4→#8776 Move3、v5→#8777 Move5）；**48 行**文件名尾数 ≠ Version（FIN 16 Select v3→`MultiroleSelect4_FIN`、YUG 22 Select v2→`TankSelect3_YOU`、ISR 12 用 `LiInfSelect7–12_Reserve_ISR` 而 Version 重编号 1–6 等）；ISR 31 Event 有 v1,v2。
- 结论：Version 只是组内变体标号/文件名编号，不是连续主键，不能当查表 index。

### 2.5 常量与 `Nationalite`

- `Priority` 6,580/6,580=1、`TimeBeforeLooping` 6,580/6,580=5.0、`Volume` 6,580/6,580=1.0；无其它值。
- `Nationalite`：1,203/6,580（18.3%）=1；**POL 300/300、RDA 300/300、TCH 300/300、URSS 303/303**；其余 17 国 0 行，无 0 值。`TUniteAuSolDescriptor.Nationalite` 是 8 国 PACT=1（CHI/FIN/NK/POL/RDA/TCH/URSS/YUG，905 单位）；集合不同。
- `TAcknowHQIntelDescriptor`（239 行）是兄弟类，属性更多（Version 1–8、Priority 10 种、TimeBeforeLooping 6 种、Volume 1.0/0.4、Faction/PrimaryType/State/TypeSpecific/LifeDuration/SoundSet），说明这些字段在兄弟类里确实会变化。

### 2.6 `FXName` 语音链

```text
#928 (US,22,Select,v1)
  FXName → TSoundDescriptor #7508
            Settings_Identifier = "GENERATED_ACKNOW_UNIT"
            TheSoundStream → TSoundStream #12972
                             FileName = "GameData:/Assets/Sons/Generated/Acknows/TankSelect1_US.ogg"
#1828 (RDA,22,Select,v1) → SD #8264 → Stream #13728 → TankSelect1_RDA.ogg
#1844 (RDA,22,Event,v1)  → SD #8280 → Stream #13744 → TankEvent1_RDA.ogg
```

- 5,464 个 SD 全部只有 2 个属性；无 `SoundSettingsForLoading` / `UseSpecialLoop`。
- 全部 `FileName` 前缀 `GameData:/Assets/Sons/Generated/Acknows/`、扩展 `.ogg`；共 5,464 个不同 basename。
- 5,464 个同名 `.ess` 在 rd_mod manifest 的 `generated/acknows` 全部命中，0 缺；无 CAN/RFA 文件。

## 3. 分布与缺口

### 3.1 按国家（21 个有 ack 的国家 + 2 个只有单位的国家）

| 国家 | ack 行 | 类型数 | 单位数 | 该国内部缺的 (类型,动作) |
|---|---:|---:|---:|---|
| US | 300 | 18 | 173 | — |
| UK | 300 | 18 | 95 | — |
| FR | 300 | 18 | 92 | — |
| RDA | 300 | 18 | 106 | — |
| URSS | 303 | 18 | 205 | — |
| POL | 300 | 18 | 108 | — |
| TCH | 300 | 18 | 98 | — |
| DAN | 293 | 18 | 61 | 25 缺 Attack；37 缺 Attack |
| SWE | 293 | 18 | 67 | 25 缺 Attack；37 缺 Attack |
| NOR | 293 | 18 | 60 | 25 缺 Attack；37 缺 Attack |
| NK | 295 | 18 | 102 | 25 缺 Attack |
| ROK | 295 | 18 | 80 | 25 缺 Attack |
| CHI | 283 | 18 | 102 | 25 缺 Attack |
| JAP | 296 | 18 | 66 | 25 缺 Attack |
| ANZ | 300 | 18 | 73 | — |
| HOL | 355 | 22 | 80 | 15/16/17/18 缺 Event；25 缺 Attack |
| ISR | 363 | 22 | 96 | 16 缺 Event；25 缺 Attack |
| FIN | 327 | 20 | 87 | 15/16/17 缺 Event；25 缺 Attack |
| YUG | 357 | 22 | 97 | 16/17/18 缺 Event；25 缺 Attack |
| SA | 414 | 25 | 93 | 17 缺 Event；25 缺 Attack |
| ITA | 313 | 19 | 104 | 17/18 缺 Event；25 缺 Attack |
| **CAN** | **0** | 0 | 71 | **整国无 ack 行、无 .ess** |
| **RFA** | **0** | 0 | 88 | **整国无 ack 行、无 .ess** |
| 合计 | **6,580** | | **2,204** | |

注：“类型数”是该国拥有的 `TypeSpecific` 个数；“缺”只列该国内部已有类型里缺的动作，**整类缺失**见 §3.2。

### 3.2 组合缺口（1570 / 2184）

- 21 国 × 26 型 × 4 动作 = **2,184**；实际 **1,570** 个 (国家, 型, 动作) 组合（71.9%），缺 614；不同 (国家, 型) 400 对。
- 整类只覆盖少数国家：12 仅 ISR；15–17 仅 FIN/HOL/ISR/ITA/SA/YUG；18 仅 HOL/ISR/ITA/SA/YUG；40–42 仅 SA；28 缺 FIN；33 缺 ISR；37–39 缺 ITA。
- 动作缺口：**25(Logistic) Attack 只有 8 国**（US/UK/FR/RDA/URSS/POL/TCH/ANZ），其余 13 国没有；DAN/SWE/NOR 的 37 也缺 Attack；HOL/FIN/YUG/ISR/SA/ITA 的 15–18 里有若干缺 Event。
- 单位侧（2,204 个 `TUniteAuSolDescriptor`，23 国）：
  - **CAN 71 + RFA 88 = 159 个单位** 的 `MotherCountry` 在本表没有任何行（也没有 `.ess`）；是静音还是按阵营/语言回退未知。
  - 其余有 **10 个单位** 没有对应 (国家, 类型) 行：**ISR `AcknowUnitType=33` 9 个**（Unit_Dorban_LR、Gavnuni、Givati、Hapak、Malkar、Rovait、Rovait_90、Tzanhanim、Tzanhanim_95）+ **ANZ `AcknowUnitType=17` 1 个**（Unit_MB339CB_ANZ）。
  - 另有 **18 个在用的 (国家, 类型) 对**缺 1–2 个动作（主要是 Logistic 缺 Attack，以及 DLC 15–18 缺 Event）。
- 这些缺口是原版真实状态，不是漏抄；补行前先测引擎是否有回退（AUD-T5/T6）。

### 3.3 共享（788 个 SD / 1,904 行）

- SD 入度分布：1:4,676、2:570、3:117、4:93、5:7、6:1 → 788 个 SD 被 2–6 行引用，涉及 1,904 行。
- **782 个**是“同国同动作、跨 `TypeSpecific`”复用：例如 US 22 与 39 Select 共用 `TankSelect1–6_US.ogg`；HOL 的 34/36 借 `LiInf`；37/38/39 整组复制 22/23/25/26 的语料。
- **6 个**跨国家：`#11402–#11407` = ISR 22/37/38/39 + **FIN 39** 的 Select v1–6 共用 `TankSelect1–6_ISR.ogg`。都在原版无单位使用的 **TypeSpecific=39** 上，不影响任何原版单位。
- 共享只发生在 FXName 的 `TSoundDescriptor` 层；本类每一行自身只有 `#927.Content[i]` 一个入边（行本身不共享）。

## 4. 怎么用 / 怎么改

1. **定位一行**：用单位的 `MotherCountry` + `AcknowUnitType` 在 `#927.Content` 找到 (国家, 型)；再按 `Action`/`Version` 分。T-34_85M `#19914`（RDA, 22）→ `#1828–#1844`。
2. **只改一个单位的音色（最小）**：把该单位的 `AcknowUnitType` 改到另一个已存在值（22→24 等）；保留 `MotherCountry`。不要就地改本表共享行（RDA 22 的 17 行被全部 RDA 坦克共用）。
3. **给某 (国家, 型) 换整套语音**：克隆该组全部 ack 行（新 id）→ 每行克隆 `FXName` 的 SD（保留 `Settings_Identifier="GENERATED_ACKNOW_UNIT"`）→ 克隆 TSoundStream 改 `FileName` → 放对应的 `.ess` 到 `allplatforms/sound/assets/sons/generated/acknows/`（basename 小写；5,464 个原版名字可对照 `local-artifacts.csv`）→ 把新行 **append 到 `#927.Content`** → 把单位 `AcknowUnitType` 指到新 `TypeSpecific`。原版单位未用 37/39，可拿来做新语音组；但它们现有的行复用 22/23/25/26 的 SD，需先克隆成独立 SD。
4. **只加一个变体**：克隆该组一行 → `Version=N+1`（原版 1–6，别造 >6）→ 接新 SD/stream → append 到 Content。别把 Version 当主键（有重号/缺号）。
5. **拆共享**：改任何 SD/stream 前查入度（1–6 行），受影响行一起评估或克隆。只改本行字段（如 Volume）可不克隆 SD；但克隆新行必须挂到 `#927.Content`，否则是孤立对象。
6. **不要顺手改**：`TypeForAcknow`（本类无此字段）、`TWorldInterface.AcknowHQ`（UI Map）、`TAcknowHQIntelDescriptor`（239 条 HQ 兄弟）。`Nationalite`、`Priority`/`TimeBeforeLooping`/`Volume` 先当只读常量。
7. **改完检查**：`FXName → TSoundDescriptor → TSoundStream → FileName` 链路可解析、`.ogg`→`.ess` 文件存在、新行已在 `#927.Content`、单位 `MotherCountry` 属于 21 国之一。

## 5. 坑

1. **Action 23 不是单一 Damage**：387 行里 182 行 `Event*` + 205 行 `Damage*`；官方枚举名/触发时机未测。
2. **不是完整笛卡尔积**：只有 1,570/2,184 组合；400 个 (国,型) 对；别假设每组 4 动作齐全。
3. **缺口真实存在**：13 国 Logistic 无 Attack；15–18 只 5–6 国；12 只 ISR；40–42 只 SA；28 缺 FIN；33 缺 ISR；37–39 缺 ITA。
4. **CAN/RFA 整国无行无 .ess**（159 单位）；另有 ISR 33×9 + ANZ 17×1 = 10 个单位无行；回退/静音未知。
5. **TypeForAcknow 不是本表键**：本类无该字段、无引用边；别把它设成 `TypeSpecific` 同值。
6. **共享**：788 个 SD 被 2–6 行用（1,904 行）；改前查 SD 入度。`#8775` 被 6 行用；`TankSelect1_ISR` 被 5 行用。
7. **Version 不是主键**：有重号（URSS v2/v3 同指 #8775）、缺号（DAN/NOR v4,v5）、48 行文件名≠Version；别写死 1..N。
8. **无名字可搜**：6,580 行全部 top=false、无 `ClassNameForDebug`；按 id（#928–#7507）或 Content 下标找。当前 `Content[i].id=928+i`，别写死偏移。
9. **必须挂 #927.Content**：唯一入边；孤立克隆不进表。
10. **HQ 兄弟与 UI Map 别混**：`TAcknowHQIntelDescriptor` 239 行走 `#926.AcknowHqIntelContainer`；`TWorldInterface.AcknowHQ` 是 UI Map。
11. **`.ogg` 是逻辑名**：实际是 `.ess`；本表 5,464 个 SD 无 `SoundSettingsForLoading`/`UseSpecialLoop`，不在这里调 3D/淡入淡出。
12. **常量字段**：Priority=1、TimeBeforeLooping=5.0、Volume=1.0；改值效果未测（`#114252` 的 1/5 只是同值线索）。
13. **Nationalite=1 只有 4 国**（POL/RDA/TCH/URSS），不等于单位表 PACT 的 8 国；别当阵营/语言判断。
14. **MotherCountry ≠ 语言后缀**：DAN→DA、HOL→NL、YUG→YOU、SA UNITA、ITA 小写短语；FIN 39 复用 ISR 文件。
15. **37/38/39 是复制组**：38 = 25 艘舰艇；37/39 无单位使用。别当新音色，更别拿 27=纯直升机（353 个单位里含大量固定翼）。
16. **12/40–42**：12=ISR 的 Reserve（Unit_Miluim）；40–42=SA 的 UNITA（LiInf/Buffalo/MissileAA）；官方枚举名未知。

## 6. 证据（复核口径）

- **全量**：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；`core/ndf.py` 得到 TAcknowUnitDescriptor 6,580 个（#928–#7507），与 schema_reference / UNIT_SCHEMA L275 一致。
- **属性**：9 个声明属性（181–189）；填充 6,580×8 + 1,203，逐字段与 schema_reference 一致。MotherCountry 的 samples 是字符串索引 343/344/345 = US/UK/FR。
- **入边**：递归扫描 T_LIST / T_MAPLIST / T_MAP / OBJECTREF；唯一入边是 `#927.Content` 的 6,580 槽；与对象集合双射，0 缺 0 重，`Content[i].id=928+i`。
- **链路**：`TWorldInterface #115030 → #18514 → #926 → #927 → #928–#7507`；`#926.AcknowHqIntelContainer → #206 → 239 个 TAcknowHQIntelDescriptor`；`TWorldInterface.AcknowHQ` 是 UI Map，不相关。
- **FXName**：6,580→5,464 SD；SD 全部恰好 2 属性、`GENERATED_ACKNOW_UNIT`；5,464 TSoundStream（1:1）全部只有 FileName，均 `.ogg`，5,464 不同 basename；5464 个 SD 的入边全为 ack（6580 条）。
- **语料**：`rd_mod/.../v1.1.0-dev.1/local-artifacts.csv`：`generated/acknows` 5,703 basename = 5,464 ack + 143 hq + 96 intel；5,464 ack 全命中，0 缺。
- **共享**：1/2/3/4/5/6 = 4,676/570/117/93/7/1；788 SD / 1,904 行；782 同国跨型 + 6 跨国（ISR↔FIN 39）。
- **动作/类型词**：Move 1,996；Attack 1,822；Select 2,375；Event 182 + Damage 205。TypeSpecific 词表见 §2.2；37/38/39 按国借 Destroyer/Command/Tank；38 的 25 单位全是舰。
- **单位对照**：2,204 单位；CAN 71 + RFA 88；10 个无行（ISR 33×9、ANZ 17×1）；18 个在用 (国,型) 对缺动作。
- **常量**：Priority 6,580=1；TimeBeforeLooping 6,580=5.0；Volume 6,580=1.0；`#114252` 的 SoundAcknowUnitPriority=1 / SoundAcknowUnitDuration=5（无 NDF 入边）。
- **Nationalite**：1,203 行=1，仅 POL/RDA/TCH/URSS；单位表 8 国 905 单位=1。
- **RTTI/EXE**：`archive/shelved/reverse_engineering/re_rtti.txt` L6654–6679 有 `TAcknowUnitType`、`TAcknowUnitAction`、`TAcknowDescriptor`、`TAcknowUnitDescriptor`、`TAcknowManager` 等；`WarGame3.exe` 30,103,040 B 的字符串表有属性名 `TAcknowUnitDescriptor|Nationalite|MotherCountry`，无枚举成员名。
- **版本异常**：DAN/NOR 32 Attack 只 v4,v5；URSS 37/38/39 Move v2/v3 同指 #8775；48 行文件名≠Version；ISR 12 Reserve 7–12→Version 1–6；ISR 31 Event v1,v2。

## 7. 来源

- `docs/modules/DEEP_PLAN.md` §2 / §3（深度标准、只读范围）。
- `data/reports/schema_reference.json` → TAcknowUnitDescriptor（objects 6580；9 props）。
- `docs/NDF_DATA_GRAMMAR.md` §3.1–3.2（L140–195；TSoundDescriptor/TSoundStream 三层与 `.ogg→.ess` 映射）、§4.5（L340–370；AcknowUnitType / TypeForAcknow 枚举）。
- `docs/UNIT_SCHEMA.md` L275；`docs/UNIT_AUTHORING_GUIDE.md` L172 / L187；`docs/SCHEMA_AUDIT.md` L16 / L71–72 / L285–340。
- `docs/modules/deep/TUniteAuSolDescriptor.md` L576–577（附录 C：枚举名表）及 L63 / L89–90。
- `docs/modules/deep/TSoundHappening.md` L141 / L266 与 `TSoundHappening.json`（TSoundDescriptor 入边口径）。
- `archive/research/rd_mod-src/development/versioning/v1.1.0-dev.1/local-artifacts.csv`（`generated/acknows/*.ess` 5,703 basename）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（类计数；无字段语义）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md` L28–55（只写武器 Normal/Long-range 声音；**无 Acknow**）；`parameters/*.md` 与 toolkit 代码 grep `Acknow|AcknowUnit|TypeForAcknow` 0 命中。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6654–6679；`WarGame3.exe` 只读 strings 扫描。
- `archive/shelved/bigmek_data/schema/{class_schema,field_docs,unit_schema}*.json` 无 TAcknowUnitDescriptor 条目（旧浅层未覆盖）。
- 社区：<https://github.com/ev1313/wgrd-cons-tools>（NDF/XML 工具，无本类字段说明）；<https://steamcommunity.com/app/251060/discussions/0/618456760278932897> 与 <https://w.atwiki.jp/gcmatome/pages/5862.html>（玩家称单位台词用所属国家语言；仅作 MotherCountry=语言 的旁证）。
- 检索关键词：`Wargame Red Dragon TAcknowUnitDescriptor AcknowUnitType voice acknowledgements modding`、`AcknowUnitType Wargame`、`Wargame Red Dragon unit voice lines per nation`（均无本类专属文档）。

## 8. 实验规格（全部 `not_run`，由 lead 测试通道执行）

| id | 实验 | 判据 / 预期 |
|---|---|---|
| AUD-T1 | US 单位（AcknowUnitType=22）克隆后只改 AcknowUnitType=24/23/27 | 选择/移动/攻击声是否切到 Reco/Vehicle/AttackHeli 组 → 验证 (MotherCountry, AcknowUnitType) 查表键 |
| AUD-T2 | 同单位只把 `TypeForAcknow` 108→125（`AcknowUnitType` 不变） | 预期声音不变（本类无该字段、无引用边）；若变说明另有读法 |
| AUD-T3 | RDA 坦克 `#1844→TankEvent1_RDA.ogg`：分别在被命中/残血/被压制时听 | 确定 Action 23 的来源（Event vs Damage）和触发时机 |
| AUD-T4 | 把 RDA Tank Select 6 行中 1 行的 FXName 换成独特短音，连选 40 次；再删/改 Version | 判断等概率随机 / 固定首条 / 按 Version 加权 |
| AUD-T5 | CAN `Unit_CAN_Leopard_C2`、RFA `Unit_Marder2_RFA` 听语音；再改 MotherCountry→US/RDA | 判断无行国家的回退（语言/阵营/静音） |
| AUD-T6 | ISR `Unit_Tzanhanim_95`（33）、ANZ `Unit_MB339CB_ANZ`（17）听；克隆 (ISR,33,22,1) 行并 append 到 Content | 判断缺口是否无声/回退；验证 append 新行是否生效 |
| AUD-T7 | 克隆行分别改 Priority=100、Volume=0.2、TimeBeforeLooping=0.5/15 | 观察打断/响度/间隔；与 `#114252` 的 1/5 对照 |
| AUD-T8 | RDA 行删 Nationalite、US 行加 Nationalite=1（均克隆） | 是否影响播放（滤波/音色/是否响） |
| AUD-T9 | 克隆 (US,22,22,v7) append/插到 `#927.Content`；从 Content 删/交换两行 | 是否顺序敏感、是否必须保持 `Content[i].id=928+i` |
| AUD-T10 | 不改 NDF，只放同名 `allplatforms/sound/assets/sons/generated/acknows/tankselect1_rda.ess` 启用 sound mod | 验证 `.ogg` 逻辑名→`.ess` 映射与 SOUND mod 加载 |
| AUD-T11 | 绑/改 `TWargameEventInfoManagerDescriptor #114252` 的 SoundAcknowUnitPriority/Duration | 验证它们是本表 Priority/TimeBeforeLooping 的默认来源 |

## 9. 未解问题

1. Action 23 的官方枚举名与触发条件（`Event*` 182 vs `Damage*` 205）？
2. Version 是随机候选、权重，还是只做标号（有重号/缺号/同名 SD）？
3. 缺组合（(国,型) 或单个动作）时引擎是静音、借别型/别国，还是按阵营/语言回退？
4. CAN/RFA 159 个单位没有 ack 行也没有 `.ess`：原版怎样发声/是否无声？
5. ISR 33×9 + ANZ 17×1 的缺口是漏配还是有意？
6. Nationalite=1 只在 4 国（而单位表 8 国 PACT=1）的来源与作用？
7. Priority/TimeBeforeLooping/Volume 是否被运行期读取；TimeBeforeLooping 单位是秒吗；和 `#114252` 怎么组合？
8. TypeSpecific 37/38/39、12、40–42 的官方枚举名与 37–39 复制 22/23/25/26 的原因？
9. TypeForAcknow（单位侧 8 值）在本类无字段无引用边——是遗留还是另有一套逻辑读它？
10. 引擎如何遍历 `#927.Content`（线性/哈希/假定排序）？新增/插入/删行是否安全？
11. 只替换同名 `.ess`（SOUND mod，不改 NDF）能否换语音？`.ogg→.ess` 映射与 sound mod 加载是否如社区教程？
12. `TWorldInterface.AcknowHQ` 这个 UI Map 的用途；与 AcknowHQIntelContainer 有关吗？
13. 13 国 Logistic 缺 Attack 是否实际会用到？
14. 5,464 个 SD 均无 SoundSettingsForLoading/UseSpecialLoop：都走系统默认 2D/3D 与 Acknow2D/Acknow3D 总线吗？
15. MotherCountry 是国别键还是语言键（SA/UNITA、ITA 短语、FIN 39 借 ISR）？是否存在语言映射层？
16. 单位侧 AcknowUnitType 15–18 与 27 的官方语义（多数固定翼仍用 27 AttackHeli）。
