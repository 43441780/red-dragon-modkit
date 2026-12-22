# TSoundDescriptor — 声音描述符

> **状态**：`needs_test` · **置信度**：结构/字段/引用为 `确定`；运行期语义未测
> **档案**：[TSoundDescriptor.json](../../../data/modules/deep/TSoundDescriptor.json) · 2026-12-21 · `deep-sounddescriptor`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类）全库只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；资源存在性另核对 [vfs_index.json](../../../data/reports/vfs_index.json)。本轮不启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TSoundDescriptor 是全局声音描述符：必填一个设置标签 `Settings_Identifier`、一个 `TheSoundStream → TSoundStream.FileName` 逻辑音频路径，可选挂 `SoundSettingsForLoading → TSoundSettings`（3D/淡入淡出/音量/音高）和 `UseSpecialLoop`。它不管“何时响、重复几次”，而是被各种发声者引用；6,117 条里 5,703 条（93.2%）其实是语音确认声，只有 373 条（6.1%）用于开火/命中。**

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **6,117**（schema `objects=6117`；id 446–113867） |
| 声明属性 / 实际字段 | **4 / 4**（无未知 prop、无 ClassNameForDebug） |
| `Settings_Identifier` | 6,117（100%），TableString，48 个不同字符串 |
| `TheSoundStream` | 6,117（100%）→ **5,938** 个 TSoundStream / 5,938 个不同 FileName |
| `SoundSettingsForLoading` | **369（6.03%）**→ 21 个不同 TSoundSettings（全库 25 个）；**全部在开火描述符里** |
| `UseSpecialLoop` | **119（1.95%）**，出现即 True；114 条开火 + 5 条连续命中 |
| 入边 | **7,397 条 / 7,091 个 owner / 6,108 个不同目标**；**9 个 0 入边孤儿** |
| 用途分桶（互斥） | 应答 5,703 + 开火 373 + 运动 22 + 连续命中 5 + HUD 5 + 孤儿 9 = 6,117 |
| T-34-85M 可达 | **8 个** TSoundDescriptor（主炮/机枪 4 + 运动 2 + 烟雾 2） |

## 1. 它做什么、谁在用它

```text
TSoundDescriptor                              （纯数据描述符，不是 happening/动作节点）
├─ Settings_Identifier : TableString          （必填；设置/资源族标签，不是对象引用）
├─ TheSoundStream -> TSoundStream             （必填；TSoundStream 唯一字段 FileName: TableStringFile）
├─ SoundSettingsForLoading -> TSoundSettings  （可选，369/6117；全部属开火桶）
│    Identifier, Fader_Link, Use_3D, UseLoopMarker, UseMicroCanon,
│    FadeIn_3D_DistanceMin/Max, FadeOut_3D_DistanceMin/Max,
│    Looping, Pitch, VolumeRef, RandomPitch
└─ UseSpecialLoop : Bool                      （可选，119/6117，出现即 True）
```

它不声明触发条件、延迟、重复次数、优先级或直接的 Volume/Fade/Pitch 字段；**何时播放、是否连发、随机选哪条**由引用它的 owner 决定。具体 owner 与场景：

| Owner.字段 | 边数 | 不同 owner | 不同 TSoundDescriptor | 作用 |
|---|---:|---:|---:|---|
| `TAcknowUnitDescriptor.FXName` | 6,580 | 6,580 | **5,464** | 单位选中/移动/攻击/受损等的语音确认；就是全部 `GENERATED_ACKNOW_UNIT` 描述符 |
| `TAcknowHQIntelDescriptor.FXName` | 239 | 239 | **239** | 总部/情报播报；1:1 覆盖全部 `GENERATED_ACKNOW_HQ` 描述符 |
| `TSoundHappening.SoundDesc` | 181 | 181 | 111 | 普通（近距）单声音 |
| `TSoundHappening.SoundDescLR` | 157 | 157 | 102 | 长距离单声音 |
| `TSoundDescriptorList.Items` | 196 | 62 个列表 | 160 | `TSoundHappening.SoundDescList/SoundDescLRList` 的随机集合 |
| `TCosmeticMovementSoundOperatorDesc.RunSound` | 15 | 15 | 14 | 车辆/飞机/步兵的运动循环声 |
| `TCosmeticMovementSoundOperatorDesc.IdleAndStopSound` | 12 | 12 | 8 | 怠速/停止声 |
| `THudSoundDescriptor.SoundDescriptor` | 9 | 9 | 5 | HUD 提示（`TSoundManager` 先指向 9 个 THudSoundDescriptor） |
| `TContinuousSoundImpactHappening` ×4 字段 | 8 | 2 | 5 | 高/低射速连续命中声 #113620/#113621 |
| **合计** | **7,397** | **7,091** | **6,108**（有 9 个未用） | |

* `TSoundHappening` 两字段合计 **338 条 / 184 个 TSH / 213 个不同目标**（普通 111 + LR 102，互不重叠）；列表另给 **160 个**与这 213 个完全不重叠的目标，所以开火可达 = **373 个**（6.1%）。全库 65 个列表里 62 个含 descriptor 项，3 个（#94786/#94787/#95966）只有 TRAN 项。
* 全部对象互斥地分为：应答 unit 5,464 + 应答 HQ 239 + 开火 373 + 运动 22（Run 14 + Idle 8）+ 连续命中 5 + HUD 5 + 孤儿 9 = **6,117**。即 414 条非应答 = 373 + 22 + 5 + 5 + 9。
* 注：`TSoundManager.SoundDescriptors` **不是**直接指向本类，它是指向 9 个 `THudSoundDescriptor` 的 MapList；后者才经 `SoundDescriptor` 指向 TSoundDescriptor。
* 社区把这一组叫“Playback settings”；RTTI 中也可看到 `TSoundDescriptor`、`TSoundSettings`、`TSoundStreamManager`、`TActionDescriptorPlay<TSoundDescriptor>` 等类（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L2149–2181、L9329–9342），但本档没有运行期反编译证据，不能由此推演字段实现。

## 2. 四个声明属性（全部）

| 属性 (prop id) | 类型 | 填充 | 含义与改法（摘要） |
|---|---|---:|---|
| `Settings_Identifier` (175) | TableString | 6,117 (100%) | 设置/资源族标签。369 条带 settings 的描述符与目标 `TSoundSettings.Identifier` 逐字相等；5,703 条应答只用两个常量。**不是对象引用**。 |
| `TheSoundStream` (176) | ObjectReference → TSoundStream | 6,117 (100%) | 指向唯一带 `FileName` 的 TSoundStream；6,117 条全部解析，去重 5,938 stream / 5,938 路径。 |
| `SoundSettingsForLoading` (1224) | ObjectReference → TSoundSettings | 369 (6.03%) | 可选播放设置指针（3D/衰减/音量/音高/循环标记）；只在开火桶；21 个不同 TSoundSettings。 |
| `UseSpecialLoop` (1304) | Bool | 119 (1.95%) | 可选特殊循环标志；只存 True，114 条 TSH 直接引用 + 5 条连续命中；不是 `UseLoopMarker`/`Looping`/`InfiniteLoop`。 |

字段组合：settings-only **257**；settings + UseSpecialLoop **112**；UseSpecialLoop-only **7**；两者皆无 **5,741**。共 6,117。

### 2.1 `Settings_Identifier`

* **全库 48 个不同值**。最大两类是纯标签：`GENERATED_ACKNOW_UNIT` **5,464**、`GENERATED_ACKNOW_HQ` **239**（合计 5,703，占 93.2%）。
* 369 条带 `SoundSettingsForLoading` 的描述符使用 **21 个 `SoundSettings_*` 值**，每个值都映射到一个 TSoundSettings，且与目标 `TSoundSettings.Identifier` **369/369 完全相等**：
  * 普通 `SoundSettings_Tir_*` 141 条；LR `SoundSettings_Tir_LR_*` 166 条；`SoundSettings_Impact*` 60 条；`SoundSettings_Fumigene*` 2 条，共 369。
* 另 45 条无 settings 的非应答描述符使用 **25 个非 settings 标签**：`MOTOR*` 30 条、`SFX*` 9 条（4 条开火 + 5 条连续命中）、`HUD_SOUND_SETTINGS_1_0` 5 条、`GENERATED_DIALOG_GFX` 1 条。
* Top 值（按描述符数）：`GENERATED_ACKNOW_UNIT` 5,464、`GENERATED_ACKNOW_HQ` 239、`SoundSettings_Tir_LR_1085061540316631597` 57、`SoundSettings_Tir_322319124291972074` 39、`SoundSettings_Tir_LR_1091613907344487669` 39、`SoundSettings_Tir_2050283586291385367` 38、`SoundSettings_Tir_LR_600658349834878905` 38、`SoundSettings_Tir_1147069069960530902` 34、`...1596801535394062077` 21、`...1808652158010336657` 19。
* 无空串、最短 14 / 最长 45 字符；它是分组的标签而非唯一主键（单值可覆盖数千对象）。
* **改法**：克隆时保留字符串；若改/克隆 settings，让它与 `TSoundSettings.Identifier` 保持一致。**不要只改这个字符串当作换音量/距离的方法**——实际指针是 `SoundSettingsForLoading`；是否还参与查表未测（SD-T2）。

### 2.2 `TheSoundStream` 与资源路径

6,117 条都指向合法 `TSoundStream`，`TSoundStream` 只有一个字段 `FileName`（`TableStringFile`）。去重为 **5,938 个 TSoundStream / 5,938 个不同文件名**，并且全库 5,938 个 TSoundStream **全部被至少一条 TSoundDescriptor 引用**（0 个未引用 stream）。

| 扩展名 | 唯一 stream | descriptor 链接 | 说明 |
|---|---:|---:|---|
| `.ogg` | 5,465 | 5,465 | 单位应答（以及 1 条孤儿对白） |
| `.wav` | 234 | 413 | 开火、命中、运动、HUD 等；有 179 条链接落在重复的 stream 上 |
| `.ol` | 239 | 239 | HQ 本地化逻辑名 |
| **合计** | **5,938** | **6,117** | |

目录分布：

| 目录 | 唯一 stream | descriptor 链接 |
|---|---:|---:|
| `GameData:/Assets/Sons/Generated/Acknows` | 5,703 | 5,703 |
| `GameData:/Assets/Sons/SFX_Wargame/Bullet` | 89 | 147 |
| `GameData:/Assets/Sons/SFX_Wargame/Bushmaster` | 58 | 101 |
| `GameData:/Assets/Sons/SFX_Wargame/Canon` | 45 | 108 |
| `GameData:/Assets/Sons/SFX_Deplacement` | 21 | 23 |
| `GameData:/Assets/Sons/SFX_Moteur` | 7 | 7 |
| `GameData:/Assets/Sons/Acknows/Alarms` | 5 | 5 |
| `GameData:/Assets/Sons/SFX_Wargame/Missile` | 4 | 12 |
| `GameData:/Assets/Sons/SFX_Wargame/Smoke` | 4 | 6 |
| `GameData:/Assets/Sons/Generated/Dialogues` | 1 | 1 |
| `GameData:/Assets/Sons/SFX_Wargame/LanceFlammes` | 1 | 4 |

**逻辑路径 → 游戏包内 `.ess`**（按 [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.1，并用 `vfs_index.json` 复核）：

```text
GameData:/Assets/Sons/<rel>.ogg  或 .wav
  → allplatforms/sound/assets/sons/<rel>.ess

GameData:/Assets/Sons/Generated/Acknows/HQ_Score_VictoryCondition_VictoireMineure_1.ol
  → allplatforms/sound/assets/sons/generated/acknows/{fr,ger,us}/hq_score_victorycondition_victoiremineure_1.ess
```

* 5,699 个 `.ogg/.wav` stream 的 `.ess` 路径在 VFS 索引中 **5,699/5,699 命中**；239 个 `.ol` 每个都在 fr/ger/us 三个语言目录各有一份 `.ess`（**239×3=717 全命中**）。共 **6,416** 个被引用 `.ess`；索引中共 6,476 个 `.ess`，另 60 个不被这 5,938 个 stream 引用（归属未追查）。
* **共享**：5,807 个 stream 被 1 个 descriptor 用；2 个=104、3 个=11、4 个=11、5 个=5 个 stream，额外 179 条链接。最重：#102845（`SFX_Tir_127_Auto_550_LR.wav`）与 #113808–#113811（4 个 CanonAP Impact wav）各被 5 个 descriptor 用；#102908、#103337、#103437、#103548、#103992 各 4 个。
* **改法**：换音频要克隆 `TSoundStream` 改 `FileName`；仅把克隆 descriptor 的 `TheSoundStream` 指向现成 stream 也可，但音频本身仍共享。`.ogg/.wav/.ol` 是逻辑名，**不是磁盘上可直接播放的 wav**；`.ess` 是专有编码（见 [ESS_AUDIO_RESEARCH.md](../../../archive/shelved/docs/ESS_AUDIO_RESEARCH.md)）。

### 2.3 `SoundSettingsForLoading`（TSoundSettings）

* 填充 **369/6,117**；全部 369 条在 373 条开火描述符里；**没有一条应答/运动/HUD/连续命中描述符带它**。369 条边全部指向 **21 个不同 TSoundSettings**（全库 25 个里的 21 个；#113844–#113847 四个无引用）。
* `Settings_Identifier` 与目标 `TSoundSettings.Identifier` **369/369 相等**，且 21 个 label 每个只映射到一个 settings 对象。
* 4 条开火描述符缺此字段：**#94642、#94643**（TSH #81699 的普通/LR，共用 stream #103337 = `SFX_Tir_Rocket.wav`）与 **#95501、#95502**（TSH #82965 的普通/LR，`MG42.wav` / `MG42_LR.wav`；同时 `UseSpecialLoop=True`）。
* 其余 5,748 条无 settings：5,703 应答 + 30 MOTOR + 5 HUD + 9 SFX（其中 4 条开火 + 5 条连续命中）+ 1 对白。

**全部 25 个 TSoundSettings**（`descs` = 引用它的 TSoundDescriptor 个数；距离是源生原值）：

| id | Identifier | descs | FadeIn Min–Max | FadeOut Min–Max | VolumeRef |
|---:|---|---:|---|---|---:|
| 94147 | `SoundSettings_Tir_1147069069960530902` | 34 | — | 200000–300000 | 1.0 |
| 94148 | `SoundSettings_Tir_LR_1091613907344487669` | 39 | 200000–300000 | 600000–800000 | 1.0 |
| 97061 | `SoundSettings_Tir_322319124291972074` | 39 | — | 300000–500000 | 1.0 |
| 100637 | `SoundSettings_Tir_LR_1085061540316631597` | 57 | 400000–600000 | 700000–900000 | 1.0 |
| 102844 | `SoundSettings_Tir_408398197634772260` | 10 | — | 250000–400000 | 1.0 |
| 102846 | `SoundSettings_Tir_LR_1501563150547185377` | 10 | 300000–400000 | 600000–700000 | 1.0 |
| 102922 | `SoundSettings_Tir_2050283586291385367` | 38 | — | 250000–400000 | 0.7 |
| 102924 | `SoundSettings_Tir_LR_600658349834878905` | 38 | 300000–400000 | 600000–700000 | 0.5 |
| 103440 | `SoundSettings_Tir_LR_1596801535394062077` | 21 | 100000–300000 | 500000–700000 | 1.0 |
| 103993 | `SoundSettings_Tir_1808652158010336657` | 19 | — | 100000–300000 | 1.0 |
| 103994 | `SoundSettings_Tir_LR_53223460534618874` | 1 | 200000–300000 | 400000–600000 | 1.0 |
| 104750 | `SoundSettings_Tir_1815201893374233007` | 1 | — | 300000–500000 | 1.0 |
| 111897 | `SoundSettings_Fumigene_1455627698355339810` | 1 | — | 50000–150000 | 0.5 |
| 111899 | `SoundSettings_Fumigene_LR_1080151929572829443` | 1 | 100000–200000 | 200000–400000 | 0.3 |
| 113759 | `SoundSettings_Impact_715222291556182668` | 13 | — | 100000–500000 | 1.0 |
| 113760 | `SoundSettings_Impact_LR_2218877676071854670` | 13 | 100000–500000 | 500000–700000 | 1.0 |
| 113779 | `SoundSettings_Impact_762895371397471036` | 5 | — | 50000–100000 | 1.0 |
| 113780 | `SoundSettings_Impact_LR_762895371397471036` | 9 | — | 50000–100000 | 1.0 |
| 113785 | `SoundSettings_Impact_278497110984594772` | 8 | — | 100000–500000 | 0.7 |
| 113786 | `SoundSettings_Impact_LR_1658032625925386063` | 8 | 100000–500000 | 500000–700000 | 0.7 |
| 113802 | `SoundSettings_Impact_1109524360756887141` | 4 | — | 40000–50000 | 0.5 |
| 113844 | `SoundSettings_Impact_290761840617602374` | **0（孤儿）** | — | 40000–50000 | 1.0 |
| 113845 | `SoundSettings_Impact_LR_739046260246679218` | **0（孤儿）** | 40000–50000 | 50000–100000 | 0.5 |
| 113846 | `SoundSettings_Tir_501133199234419063` | **0（孤儿）** | — | 200000–300000 | 未写 |
| 113847 | `SoundSettings_Tir_LR_1706488797343304038` | **0（孤儿）** | 200000–300000 | 600000–800000 | 未写 |

* **25 个设置共同值**：`Fader_Link=Generated`、`Use_3D=True`、`UseLoopMarker=True`、`UseMicroCanon=True`、`Looping=1`、`Pitch=1.0`、`RandomPitch=0.25`（各 25/25）。`VolumeRef` 23/25 有值：1.0=15、0.5=4、0.7=3、0.3=1；未写的 2 个正好是孤儿 113846/113847。25 个都有 FadeOut，11 个有 FadeIn。
* **改法**：只换音频、保留声音属性 → 保留原 `SoundSettingsForLoading` 指针即可。改音量/衰减/音高 → 克隆 TSoundSettings，在克隆体改字段，再让克隆 descriptor 指向它，并同步 `Settings_Identifier`。**不要直接改共享的 #100637（57 个 descriptor）、#94148/#97061（各 39）、#102922/#102924（各 38）** 等。
* **单位/语义警告**：Fade 距离是源生原值；WGRD Mod Toolkit 明说“不要假设是米”，旧 glossary 的“毫米”未经验证。`VolumeRef` 是否线性、`RandomPitch` 的绝对含义也未知（SD-T5）。字段名带 `ForLoading` 但实际是这组 Playback settings；不要因为名字以为只是部署时使用。
* 这 25 个设置对象全部 `top=True`；有引用的 21 个都只被 TSoundDescriptor 引用（369 条），对全库直接/嵌套扫描未发现其他 owner 类引用它们。

### 2.4 `UseSpecialLoop`

* **119/6,117（1.95%）**，出现即 `True`（119/119）；无显式 `False`。未写的 5,998 条是否等同 False 未验证（很可能默认否，但不要当已证）。
* 分桶：**114 条是 TSoundHappening 直接引用的开火描述符**（覆盖 86 个 TSH，且这 86 个的普通与长距离声道都带 True；**TSoundDescriptorList 的 160 个列表目标中 0 条**）；另 **5 条是 TContinuousSoundImpactHappening**（#113624–#113628）。
* 112 条同时有 `SoundSettingsForLoading`；7 条没有：`#95501`、`#95502`（TSH #82965 的 MG42 普通/LR）和 `#113624`–`#113628`（连续命中）。
* 全部是 `.wav`（119 条，75 个不同文件名）：Bushmaster 92、Bullet 25、Canon 2（按描述符数）。
* 家族分布（Top）：`SoundSettings_Tir_LR_1085061540316631597` 29、`SoundSettings_Tir_322319124291972074` 27、`SoundSettings_Tir_1147069069960530902` 24、`SoundSettings_Tir_LR_1091613907344487669` 17、`SoundSettings_Tir_408398197634772260` 5、`SoundSettings_Tir_LR_1501563150547185377` 5；`...Tir_LR_1596801535394062077` / `SFX_Impact_Sol` / `SFX_Impact_Sol_LR` 各 2；其余 6 个标签各 1。
* **不是“自动武器专用”**：#94833 的文件名是 `SFX_Tir_GMG_Single.wav` 却也是 True，5 条连续命中也不是连发武器。数据能确定的只是“集中在 Bushmaster/机炮类的特殊播放 + 连续命中”；具体听感变化未知（SD-T3）。
* **改法**：原样克隆保留。它是 descriptor 自己的布尔，**不**是 `TSoundHappening.InfiniteLoop/RepetitionPeriod`（连发事件计时）、**不**是 `TSoundSettings.UseLoopMarker`（用文件内 loop marker）、**不**是数字 `Looping`。T-34 的 12.7mm #94122/#94123 是 True；85mm #94350/#94351 没写。

## 3. 引用、共享、孤儿

### 3.1 入边全量

全库对象（含嵌套 List/MapList/Map）递归扫描 7,397 条指向 TSoundDescriptor 的 ObjectReference：

| owner 类.属性 | 边数 | 不同 owner | 不同目标 |
|---|---:|---:|---:|
| `TAcknowUnitDescriptor.FXName` | 6,580 | 6,580 | 5,464 |
| `TAcknowHQIntelDescriptor.FXName` | 239 | 239 | 239 |
| `TSoundDescriptorList.Items` | 196 | 62 | 160 |
| `TSoundHappening.SoundDesc` | 181 | 181 | 111 |
| `TSoundHappening.SoundDescLR` | 157 | 157 | 102 |
| `TCosmeticMovementSoundOperatorDesc.RunSound` | 15 | 15 | 14 |
| `TCosmeticMovementSoundOperatorDesc.IdleAndStopSound` | 12 | 12 | 8 |
| `THudSoundDescriptor.SoundDescriptor` | 9 | 9 | 5 |
| `TContinuousSoundImpactHappening`（4 字段） | 8 | 2 | 5 |
| **合计** | **7,397** | **7,091** | **6,108** |

* `TAcknowUnitDescriptor` 的 5,464 个目标**恰好** = 全部 `GENERATED_ACKNOW_UNIT` 描述符；`TAcknowHQIntelDescriptor` 的 239 个目标**恰好** = 全部 `GENERATED_ACKNOW_HQ` 描述符。应答有 6,580 条边但只有 5,464 个目标（1,116 条重复引用）；HQ 是 239/239 的 1:1。
* `TSoundHappening` 两字段合计 338 条 / 184 个 TSH / 213 个目标；**213 = 111 + 102**，普通与 LR 目标无交集。列表的 160 个目标也与这 213 个完全无交集，合计 373。
* 列表 196 个 objectRef 项去重后 **160 个**（不是 180；详见 §3.4 订正）。196 项中有 36 个重复引用（6 个列表：#94189、#94206、#94368、#94370、#94650、#95030）；另外 10 项是 TRAN，不属本类。
* 入度分布（全部 6,117 个 descriptor）：**0:9、1:5,203、2:648、3:143、4:102、5:11、6:1**。最高入度 6 是应答 **#8775**（`DestroyerMove2_URSS.ogg`，6 条 `TAcknowUnitDescriptor.FXName` 共用）。非应答最高 5：**#81220、#94356、#95912、#96844**；4 次：#81219、#94188、#94205、#94351、#94367、#94802、#108878、#113628、#113730。

非应答 Top 共享：

| descriptor | 入度 | Identifier | 文件名（基名） | 引用上下文 |
|---:|---:|---|---|---|
| 81220 | 5 | SoundSettings_Tir_LR_1091613907344487669 | SFX_Tir_Missile_Medium.wav | TSH.SoundDescLR ×5 |
| 94356 | 5 | SoundSettings_Tir_LR_1085061540316631597 | SFX_Tir_AutoCanon_200ms_LR.wav | TSH.SoundDescLR ×5 |
| 95912 | 5 | SoundSettings_Tir_1808652158010336657 | SFX_Tir_lanceFlammes.wav | TSH.SoundDesc ×5 |
| 96844 | 5 | SoundSettings_Tir_322319124291972074 | SFX_Tir_CanonAP_2_Instant_01.wav | TSH.SoundDesc ×5 |
| 81219 | 4 | SoundSettings_Tir_1147069069960530902 | SFX_Tir_Missile_Medium.wav | TSH.SoundDesc ×4 |
| 94188 | 4 | SoundSettings_Tir_322319124291972074 | SFX_Tir_Canon_105.wav | TSH.SoundDesc ×4 |
| 94205 | 4 | SoundSettings_Tir_322319124291972074 | SFX_Tir_Canon_120.wav | TSH.SoundDesc ×4 |
| 94351 | 4 | SoundSettings_Tir_LR_1085061540316631597 | SFX_Tir_Canon_85_LR.wav | TSH.SoundDescLR ×4 |
| 94367 | 4 | SoundSettings_Tir_1147069069960530902 | SFX_Tir_Canon_120.wav | TSH.SoundDesc ×4 |
| 94802 | 4 | SoundSettings_Tir_408398197634772260 | SFX_Tir_127_Auto_550.wav | TSH.SoundDesc ×4 |
| 108878 | 4 | SoundSettings_Tir_LR_600658349834878905 | SFX_Tir_Bullet_1_Instant_01.wav | TSH.SoundDescLR ×4 |
| 113628 | 4 | SFX_Impact_Mitrailleuse | SFX_Impact_Ground_Bullet_1_01.wav | 连续命中 #113621 的 4 个字段 |
| 113730 | 4 | SoundSettings_Impact_762895371397471036 | SFX_Impact_Vehicule_CanonAP_5_01.wav | TSH.SoundDesc ×4 |

### 3.2 共享总结

* **TSoundDescriptor**：非应答有 13 个 ≥4 入边的对象（上表）；很多开火描述符本身是“一枪一档”，最大仅 5。T-34 的 #94350 被 2 个 TSH 直接引用、#94351 被 4 个、#94122 被 2 个、#94123 被 1 个，仍不是私有对象。
* **TSoundStream**：131 个 stream 被 2–5 个 descriptor 共用（+179 条链接）。Top：#102845、#113808–#113811 各 5；见 §2.2。改 `FileName` 前必须看引用数。
* **TSoundSettings**：21 个被引用 settings 中 #100637=57、#94148/#97061=39、#102922/#102924=38、#94147=34……（见 §2.3 表）。改 settings 一次会波及大量开火描述符；WSD 社区样本里一个 LR 列表的多个 `TSoundDescriptor` 也共用同一个 `TSoundSettings`（证明这种共享模式在社区编辑文本中同样存在）。

### 3.3 孤儿 / 未使用对象

* **9 个 TSoundDescriptor 0 入边**：`#924`（`GENERATED_DIALOG_GFX` → `Generated/Dialogues/NE_PAS_ENLEVER.ogg`）以及 8 个 MOTOR：`#18494`、`#18498`、`#18502`、`#18504`、`#18506`、`#18508`、`#18510`、`#18512`。它们都没有 `SoundSettingsForLoading`，文件名是飞机/船等运动音；不要当“已跑通”的开火示例。
* **4 个 TSoundSettings 0 引用**：`#113844`–`#113847`（见 §2.3 表后 4 行），全为 1138xx 新批次；其中 `#113846/#113847` 连 `VolumeRef` 都未写。
* **3 个 TSoundDescriptorList 无 TSoundDescriptor 项**：`#94786`、`#94787`、`#95966`（Items 全为 TRAN，10 项）——不是本类对象；不能拿来学 TSoundDescriptor 列表结构。
* 这些孤儿与新批次 `TSoundHappening`、`TCompositeHappening` 未接线数据同批出现；是删剩、未完成还是待用的未知。

### 3.4 与 TSoundHappening 深档的核校

`TSoundHappening.md/json` §3.1 写“列表去重后 **180** 个 descriptor”。本档全量复算：**196 个 TSoundDescriptor 对象引用去重后为 160 个**（6 个列表含重复引用，共 36 条重复项），另有 10 个 TRAN 项；160 + 213 = 373 且两集合无交集。建议以 160 为准。

## 4. T-34-85M 样本（8 个可达 TSoundDescriptor）

`Unit_T34_85M #19914` 可达对象里共有 8 个 TSoundDescriptor：主炮 2、12.7mm 2、运动 2、烟雾 2。仅数 `#53658.Actions` 会漏掉运动和烟雾链。

| descriptor | 角色 | `Settings_Identifier` | stream → 文件 | settings | UseSpecialLoop | 直接入度 |
|---:|---|---|---|---:|---|---:|
| **#94350** | 85mm 普通 | `SoundSettings_Tir_322319124291972074` | #103182 → `.../Canon/SFX_Tir_Canon_85.wav` | #97061 | 未写 | 2（TSH 81412/81986） |
| **#94351** | 85mm 长距离 | `SoundSettings_Tir_LR_1085061540316631597` | #103183 → `.../Canon/SFX_Tir_Canon_85_LR.wav` | #100637 | 未写 | 4（TSH 81412/86384/86584/89727） |
| **#94122** | 12.7mm 普通 | `SoundSettings_Tir_408398197634772260` | #102843 → `.../Bullet/SFX_Tir_127_Auto_550.wav` | #102844 | **True** | 2（TSH 81185/81997） |
| **#94123** | 12.7mm 长距离 | `SoundSettings_Tir_LR_1501563150547185377` | #102845 → `.../Bullet/SFX_Tir_127_Auto_550_LR.wav` | #102846 | **True** | 1（TSH 81185） |
| #18460 | 中履带运动 | `MOTOR_CHAR_MOYEN_RUN` | #18461 → `.../SFX_Deplacement/vehicle_loop_move_medium_track.wav` | — | 未写 | 1（Cosmetic.RunSound） |
| #18462 | 中履带怠速/停 | `MOTOR_CHAR_MOYEN_IDDLE` | #18459 → `.../SFX_Deplacement/engine_shutdown_0.wav` | — | 未写 | 2（Cosmetic.IdleAndStopSound） |
| #111218 | 烟雾普通 | `SoundSettings_Fumigene_1455627698355339810` | #111896 → `.../Smoke/SFX_Looping_Smoke.wav` | #111897 | 未写 | 1（TSH 108474） |
| #111219 | 烟雾长距离 | `SoundSettings_Fumigene_LR_1080151929572829443` | #111898 → `.../Smoke/SFX_Looping_Smoke_LR.wav` | #111899 | 未写 | 1（TSH 108474） |

### 4.1 T-34 主炮（#81412）

```text
#53658.Actions['weapon_effet_tag1','tir','1'] → TCompositeHappening #59858 → [1] TSoundHappening #81412
#81412.SoundDesc #94350：
  Settings_Identifier      SoundSettings_Tir_322319124291972074
  TheSoundStream           #103182 = GameData:/Assets/Sons/SFX_Wargame/Canon/SFX_Tir_Canon_85.wav
  SoundSettingsForLoading  #97061  (Identifier 同名，Fader_Link Generated, Use_3D/UseLoopMarker/UseMicroCanon True,
                                   Looping 1, Pitch 1.0, RandomPitch 0.25,
                                   FadeOut_3D_DistanceMin 300000, FadeOut_3D_DistanceMax 500000, VolumeRef 1.0)
  UseSpecialLoop          未写

#81412.SoundDescLR #94351：
  Settings_Identifier      SoundSettings_Tir_LR_1085061540316631597
  TheSoundStream           #103183 = GameData:/Assets/Sons/SFX_Wargame/Canon/SFX_Tir_Canon_85_LR.wav
  SoundSettingsForLoading  #100637  (同上公共值 + FadeIn_3D_DistanceMin 400000/Max 600000,
                                   FadeOut_3D_DistanceMin 700000/Max 900000, VolumeRef 1.0)
  UseSpecialLoop          未写
```

### 4.2 T-34 12.7mm（#81185）

```text
#53658.Actions['weapon_effet_tag3','tir_c','1'] → TCompositeHappening #59002 → [1] TSoundHappening #81185
#81185.SoundDesc #94122：
  Settings_Identifier      SoundSettings_Tir_408398197634772260
  TheSoundStream           #102843 = .../Bullet/SFX_Tir_127_Auto_550.wav
  SoundSettingsForLoading  #102844 (FadeOut 250000–400000, VolumeRef 1.0)
  UseSpecialLoop           True
#81185.SoundDescLR #94123：
  Settings_Identifier      SoundSettings_Tir_LR_1501563150547185377
  TheSoundStream           #102845 = .../Bullet/SFX_Tir_127_Auto_550_LR.wav
  SoundSettingsForLoading  #102846 (FadeIn 300000–400000, FadeOut 600000–700000, VolumeRef 1.0)
  UseSpecialLoop           True
```

两组 settings 的公共值均为：Fader_Link Generated、Use_3D True、UseLoopMarker True、UseMicroCanon True、Looping 1、Pitch 1.0、RandomPitch 0.25。#81185 自身没有 Repetition 字段（连发节拍来自兄弟 TFiringHappening #81184 的 WaitBetweenShot=0.2，详见 TSoundHappening 深档）。#102845 还被 #94803、#94841、#99982、#100348 共用（5 个 descriptor），不是 T-34 私有。

### 4.3 其余 4 个

* 运动 #18460/#18462 无 `SoundSettingsForLoading`（`Settings_Identifier` 是 MOTOR_CHAR_MOYEN_RUN / IDDLE），由 `TCosmeticMovementSoundOperatorDesc` 引用。
* 烟雾 #111218/#111219 无 `UseSpecialLoop`，分别用 `SFX_Looping_Smoke.wav` / `_LR.wav`、settings #111897/#111899（VolumeRef 0.5 / 0.3）。它们经 `DeathExplosionAmmo → TAmmunition #20901 → TFireModuleDescriptor #47339 → 烟单位 #59029 → TApparenceModel #81208 → TTimelyReceiverFactoryCarrier #94139 → TDepictionTemplate #102855 → TSoundHappening #108474` 才到达，不在 #53658.Actions 的 11 个键里。

## 5. 怎么用 / 怎么改

### 5.1 先选对对象

1. 勿按名字搜：本类 **0 个 ClassNameForDebug**；272 个 top-level / 5,845 nested，按顶层列表遍历会漏。用 id 或 owner 链定位。
2. 开火声：单位→ApparenceModel→Depiction→TDepictionTemplate.Actions→TCompositeHappening[1]→TSoundHappening→SoundDesc*。随机多声走 `TSoundDescriptorList.Items`。
3. 语音确认：`TAcknowUnitDescriptor.FXName`（单位）或 `TAcknowHQIntelDescriptor.FXName`（总部）；不要从动作链里找。
4. 运动：`TCosmeticMovementSoundOperatorDesc.RunSound/IdleAndStopSound`；HUD：`THudSoundDescriptor.SoundDescriptor`；连续命中：`TContinuousSoundImpactHappening` 四字段。

### 5.2 只换音频（最小改法）

1. 克隆上层 owner（TSoundHappening + 其父 TCompositeHappening 与模板键；或 TAcknowUnitDescriptor；或列表）。
2. 克隆要改的 TSoundDescriptor（如 #94350）。
3. 克隆其 TheSoundStream（如 #103182），只改 `FileName`（如改成 `GameData:/Assets/Sons/SFX_Wargame/Canon/SFX_Tir_Canon_120.wav`）。
4. 或者，仅在克隆 descriptor 上把 `TheSoundStream` 指向另一个现成 TSoundStream；不用新资源，但共享该音频。
5. 保留原 `SoundSettingsForLoading` 指针即保留原 3D/音量/衰减；是否保留 `Settings_Identifier` 由你改不改 settings 决定。

### 5.3 改音量 / 衰减 / 音高

1. 看目标 descriptor 是否 `SoundSettingsForLoading` 有值（369 个才有）；没有值的 5,748 个（含全部应答/运动/HUD/连续命中）不要默认认为“加一个 settings 就行”。
2. 克隆那个 TSoundSettings（如 #97061），改 `VolumeRef`、`FadeIn_3D_DistanceMin/Max`、`FadeOut_3D_DistanceMin/Max`、`Pitch`、`RandomPitch`、`Use_3D`、`UseMicroCanon`、`UseLoopMarker`、`Looping`。
3. 让克隆 descriptor 的 `SoundSettingsForLoading` 指向克隆 settings；建议给克隆 settings 一个新的 `Identifier` 并同步 descriptor 的 `Settings_Identifier`（原版 369/369 相等）。
4. 不要改原共享对象：例如 #100637 被 57 个 descriptor 用，#97061 被 39 个用；即使只改一个字段也会影响所有引用者。
5. Fade 距离单位未证实；先做小步改动（如 300000→200000）并听感对照。Toolkit 明说原源数值不是米。

### 5.4 换资源 / 新建声音

按 [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.3 的 4 步：

1. 把 `.ess` 放到 `allplatforms/sound/assets/sons/...`（按语言或资源映射；.ess 是专有格式，不能用普通 wav 直接冒充，除非你的打包/构建链会做转换）。
2. 新建 TSoundStream，`FileName` 写 `GameData:/Assets/Sons/...` 逻辑名。
3. 新建 TSoundDescriptor：写 `Settings_Identifier`，`TheSoundStream` 指新 stream；需要 3D/衰减则新建或复制 TSoundSettings 并填 `SoundSettingsForLoading`。
4. 在 owner 的字段里引用它（TSoundHappening.SoundDesc/SoundDescLR、TAcknowUnitDescriptor.FXName、TSoundDescriptorList.Items 等）。

WGRD Mod Toolkit 的 **Add sound** 是从既有 sound library 选条目，**不是文件导入按钮**；`Change sound` 换音频但保留 Playback settings；加第二条目会创建 sound collection，默认 `Play in random order`（对应 TSoundDescriptorList 的布尔）。工具链说明不要把它当任意 wav 导入器。

**随机多声**：新建 TSoundDescriptorList（Items 列克隆后的 TSoundDescriptor 列表，`PlayInRandomOrder=True`；原版重复引用可当权重），接到 `TSoundHappening.SoundDescList` 或 `SoundDescLRList`；不要往单个 TSoundDescriptor 里塞多个 stream，也不要同时填单值字段与列表字段（TSoundHappening 原版 0 例）。

### 5.5 回读检查

* 所有 ObjectReference 解析到预期类（TheSoundStream→TSoundStream、SoundSettingsForLoading→TSoundSettings、owner→TSoundDescriptor 等）；
* 369/369 的 Settings_Identifier 与目标 settings.Identifier 相等这条原版规律仍成立；
* 没有意外改到共享的 descriptor/stream/settings（改前记录入度：descriptor 最大 5、stream 最大 5、settings 最大 57）；
* 4 个无 settings 开火描述符仍需单独检查缺省行为（SD-T4）。

## 6. 坑

1. **找不到音量/衰减字段不是分析错了**：TSoundDescriptor 不声明 Volume/Fade/Pitch；那些在 TSoundSettings。字段名 `SoundSettingsForLoading` 易被误读为“仅加载/部署用”，社区工具视其为每条声音的 Playback settings。
2. **Settings_Identifier 不是指针**：369 条里与目标 Identifier 全等不代表只改它就能生效；改设置请改 `SoundSettingsForLoading` 指针（SD-T2）。
3. **不要随手拿一条 TSoundDescriptor 当炮声**：5,703 条（93.2%）是应答声；开火/命中仅 373 条。
4. **共享比看起来高**：TSoundSettings #100637 被 57 个 descriptor 用、#97061 被 39 个；TSoundStream #102845 被 5 个用；TSoundDescriptor #94351 被 4 个 TSH 用。
5. **T-34 的 4 条开火 descriptor 都非私有**：#94350 2、#94351 4、#94122 2、#94123 1 个直接 TSH；不要把其当作 T-34 专属原地改。
6. **列表的 160 不是 180**：196 个对象项有 36 个重复引用（6 个列表）；另有 10 个 TRAN 项、3 个 TRAN-only 列表。重复引用可能是权重。
7. **别把 `.wav` 当物理文件**：5,938 个 stream 实际映射 5,699 个直接 `.ess` + 717 个三语 `.ess`（6,416）。`.ol` 是本地化逻辑名；只有 239 个 HQ 用，不要乱复制。
8. **TSoundStream 也共享**：5,807 个只被 1 个 descriptor 用；131 个被 2–5 个 descriptor 共用；改 `FileName` 前克隆。
9. **UseSpecialLoop 三不混**：不是 `TSoundHappening.InfiniteLoop`/`RepetitionPeriod`，不是 `TSoundSettings.UseLoopMarker`，也不是数字 `Looping`。它原版仅 True，T-34 机枪是 True、主炮未写；列表目标 0 条 True，另有 5 条连续命中。
10. **UseSpecialLoop 不是自动武器判定**：#94833 的 `SFX_Tir_GMG_Single.wav` 也是 True；不要凭它推断“这是连发”。
11. **4 条开火描述符没有 settings**（94642/94643/95501/95502）；5,748 条无 settings 不等于没声音，它们仍有 stream。默认回退未知。
12. **25 个 TSoundSettings 全是 Use_3D/UseLoopMarker/UseMicroCanon=True、Looping=1、Pitch=1.0、RandomPitch=0.25**；别把“全为 True”理解为单发炮会循环（单发主炮也用这些 settings）。这些值在原版没有变化样本。
13. **孤儿别学**：9 个 0 入边 descriptor（#924 对白 + #18494…18512 的 8 个 MOTOR）+ 4 个无人引用 settings（113844–113847）+ 3 个 TRAN-only 列表都未接线。
14. **Fade 距离原值不能当米**：Toolkit 警告 native units；旧 glossary 的毫米也未验证。`VolumeRef` 线性性、`RandomPitch` 的 ± 范围也未测。
15. **272 个 top-level / 5,845 个 nested，且无 ClassNameForDebug**：不要只扫顶层；按 id 或 owner 链找。
16. **TSoundManager 不是直接引用本类**：它指向 THudSoundDescriptor；找 HUD 声要再下钻一层。
17. **T-34 不止 4 个开火 descriptor**：还有 #18460/#18462 运动与 #111218/#111219 烟雾（通过死亡爆炸烟链可达）。
18. **新 wav 不能直接丢进游戏**：需 TSoundStream→TSoundDescriptor→owner + `.ess`/本地化资源打包；工具 Add sound 是选现有库而非 import。

## 7. 实验规格（全部 `not_run`）

| id | 主题 | 操作要点 | 观察/判据 |
|---|---|---|---|
| SD-T1 | settings 指针是否控制音量/距离 | 克隆 T-34 #94350/#97061/#103182；改克隆 settings VolumeRef 1→0.1、FadeOut 300k–500k→100k–200k，接回克隆链 | 近/中/远是否明显小声/更早消失；无变化则指针/字段未必生效 |
| SD-T2 | Settings_Identifier 是标签还是键 | A 只改新字符串保留指针；B 保留旧字符串换到小声 settings；C 两者同步；三份接主炮克隆对比 | B 变而 A 不变→指针权威；A 也变→字符串参与查表/回退；记录报错 |
| SD-T3 | UseSpecialLoop 作用 | T-34 12.7mm 克隆：A 普通声道 False、B 两声道 False、C 两声道删字段、D 主炮克隆加 True | 连发节奏/尾音/循环是否变化；无变化说明需音频标记/其它条件 |
| SD-T4 | 缺 SoundSettingsForLoading 的默认 | 克隆 #94122 后删 settings 指回 #81185 链；另观察原版 #95501/#95502（MG42） | 是否仍响；与原版比音量/可闻距离是否不同；判断默认值 |
| SD-T5 | Fade 距离单位/阈值 | 克隆 #97061，只改 FadeOut Min/Max 到 100k/200k；固定镜头由近到远 | 可闻边界与世界距离关系；不要预设米或毫米 |
| SD-T6 | UseLoopMarker / Looping / UseSpecialLoop 拆分 | T-34 12.7mm 克隆 settings：A UseLoopMarker False；B Looping 1→0；C 普通声道 UseSpecialLoop False；D 原版 | 开火/停火时尾音/持续循环差异，厘清三者分工 |
| SD-T7 | 换音频的最小链 | 克隆 #94350→#103182，只改 FileName 为 SFX_Tir_Canon_120.wav；另 B 直接指既有 stream #102908 | 是否变成 120mm 炮声且原版不变；验证 TheSoundStream+FileName 足够 |
| SD-T8 | 应答描述符共享 | 取 #8775（6 个 TAcknowUnitDescriptor.FXName）；克隆 descriptor/stream 并把一条 owner 的 FXName 改指克隆 | 仅那一条语音变、其他 5 条不变；确认无 settings 的应答仍能播 |

完整实验文字/预期见 [TSoundDescriptor.json](../../../data/modules/deep/TSoundDescriptor.json) 的 `tests`；全部 **not_run**，本档没有开始游戏或修改任何 NDF。

## 8. 未知项

* `Settings_Identifier` 是纯标签还是加载查找键？只改字符串、只改指针、二者不一致时行为如何（SD-T2）。
* `UseSpecialLoop` 具体听感语义：特殊循环、尾音保持还是音频标记开关？为何原版全 True，且包含 Single 文件和连续命中？未写默认是什么（SD-T3）。
* 4 条开火描述符没有 `SoundSettingsForLoading` 时用哪个默认值；5,748 条无 settings 的描述符（应答/MOTOR/HUD/对白/连续命中）由哪个 owner 字段或全局默认给音量、3D、衰减。
* Fade 字段源生单位、换算/曲线；`VolumeRef` 是线性还是感知刻度；`Pitch` 是否倍率；`RandomPitch=0.25` 表示 ±25% 还是 0.75–1.25。
* 25 个 settings 全部 UseLoopMarker=True、Looping=1、Pitch=1.0、RandomPitch=0.25、Fader_Link=Generated 的含义；单发炮也 UseLoopMarker=True 是否只是未用默认；`Looping` 数字字段是否实际有效。
* TSoundSettings 仅 21/25 被引用，113844–113847 是否待接的新批次；9 个孤儿 descriptor（1 dialogue + 8 motor）是删剩还是外部系统使用。
* 5 条连续命中（113624–113628）全带 UseSpecialLoop=True 却无 settings 的原因；TContinuousSoundImpactHappening 的高低射速切换与 `UseSpecialLoop` 的配合。
* 272 top-level / 5,845 nested 的 top 标记是否影响加载/热重载；TSoundDescriptor 没名字，只能 id/owner 定位。
* TheSoundStream 的共享（179 条额外链接）是设计复用还是合并遗留；同一 stream 可否在不同 descriptor 用不同设置并行播放（原版有 31 对普通/LR 共用 stream、不同 settings 的例子，但运行期未测）。
* `.ol` 在非 fr/ger/us 语言下的选择/回退；VFS 中额外 60 个未引用 `.ess` 的归属。
* Settings_Identifier 与 TSoundSettings.Identifier 必须相等的约束是否硬性；不一致会报错、回退还是照常播放。
* 外部 `pc/ndf/nonpatchable/soundsettings*.ndfbin`、`soundservicevolumes.ndfbin` 等 VFS 条目没有被本档逐一加载；它们是否与本类的 `Settings_Identifier`/`Fader_Link` 有关（本档仅在 vfs 索引看到条目名，未证明无关系）。

## 9. 证据与来源

**数据证据（本档自行复算）**

* `data/ndf/everything.ndfbin` 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8，1,578,004 B，126,019 对象 / 375 类；`TSoundDescriptor` 6,117 实例，实际只有四个 prop（175/176/1224/1304），填充 6,117/6,117/369/119；0 ClassNameForDebug；272 top-level。
* 48 个设置标签；5,464+239 应答常量；369 条 settings 描述符的 21 个标签与 21 个目标 `TSoundSettings.Identifier` 全等；27 个无 settings 标签覆盖 5,748 条，其中 25 个非应答标签覆盖 45 条。
* 6,117 stream 链接 → 5,938 个唯一 `TSoundStream`/`FileName`；按 stream 去重：ogg 5,465 / wav 234 / ol 239；按链接：5,465 / 413 / 239。目录表与 Top 共享见 §2.2。全部 5,938 个 TSoundStream 都被引用；6,416 个被引用 `.ess` 在 `vfs_index.json` 全部命中。
* 25 个 TSoundSettings：21 被引用、4 孤儿；#100637 57、#94148/#97061 39 等；全值摘要见 §2.3。369 条 settings 指针全来自开火桶，其余 5,748 条没 settings。
* `UseSpecialLoop` 119/119 True：114 条 TSH 直接引用 + 5 条连续命中；114 覆盖 86 个 TSH（普通+LR 都 True），列表 160 个目标 0 条；112 有 settings；全部 wav，75 不同文件。反例 #94833 与 #113624–8。
* 入边 7,397 / 7,091 个 owner / 6,108 个目标 / 9 个 0 入边；按 owner 字段与分桶见 §1、§3.1；入度分布 0:9、1:5,203、2:648、3:143、4:102、5:11、6:1；最高 #8775=6。
* T-34：单位 #19914 可达 8 个 descriptor（见 §4）；#94350/#94351/#94122/#94123/#18460/#18462/#111218/#111219；样本 settings 与 stream 已逐字段对照。

**社区 / 文档**

* [WGRD Mod Toolkit — weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md) L28–55：Normal sounds / Long-range sounds；Change sound 保留 Playback settings；Add sound 从已有 library 选（非 import）；第二条目生成 sound collection，默认 Play in random order；Use_3D、UseLoopMarker（≠ Looping）、Fade native distance units（不要假设米）、Pitch/VolumeRef/RandomPitch。
* 同 toolkit 的 `parameters/effects.md` 与 `parameters/visuals.md` 已查：分别是粒子特效与模型/材质/动画，无 TSoundDescriptor 字段。`rd_mod` docs 也无字段级说明；但其 [XJU9_ZTZ_99A_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd) L424–492/L592–632 展示相同的 TSoundDescriptor/SoundSettingsForLoading/UseSpecialLoop 结构和 settings 共享形态。
* [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.1–3.3：TSoundDescriptor→TSoundStream→`.ess` 映射、5,699/239 口径、加声音四步；§4.5：TAcknowUnitDescriptor.FXName→TSoundDescriptor 的语音链。
* [FIELD_GLOSSARY.md](../../../archive/shelved/docs/FIELD_GLOSSARY.md) L365–386（旧中文标签，仅供字段名语源；其“加载/部署时”“毫米”两处未被本档采信，列为待测）。
* [ESS_AUDIO_RESEARCH.md](../../../archive/shelved/docs/ESS_AUDIO_RESEARCH.md)：`.ess` 是实际游戏音频，NDF 是逻辑 .wav；ESS 专有编码、当前无浏览器可播解码链。
* [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L2149–2181、L9329–9342：TSoundDescriptor、TSoundStreamManager、TSoundSettingsFader、TActionDescriptorPlay<TSoundDescriptor> 等 RTTI。
* [TSoundHappening 深档](TSoundHappening.md) / [JSON](../../../data/modules/deep/TSoundHappening.json) §3–§5：本档复核了它的 373、114、369、21 和 T-34 三链；并对列表去重 160 作核校。
* 外部 web_search 查询 `TSoundDescriptor`、`UseSpecialLoop`、`SoundSettingsForLoading`、`Settings_Identifier`+`TSoundDescriptor` 等无字段级社区资料；只返回 [ModdingSuite](https://github.com/is-consulting/moddingSuite)、[wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools) 等通用工具。有效社区解释来自仓库内 WGRD Mod Toolkit 镜像。

**核校注记**：本档所有数量以 2026-12-21 本次全库只读扫描为准；不修改原 NDF、不启动游戏、不写其他文件。唯一「订正」是相对 TSoundHappening 深档的列表去重口径：**196 个对象引用 → 160 个不同 descriptor，不是 180**（36 个重复引用 + 10 个 TRAN 项）。
