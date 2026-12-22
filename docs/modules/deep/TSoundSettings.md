# TSoundSettings — 声音播放设置（3D / 距离淡入淡出 / 音量 / 音高）

> **状态**：`needs_test` · **置信度**：结构/字段/计数/引用/取值 `确定`；字段的运行期语义 `推测`（未实测）
> **档案**：[TSoundSettings.json](../../../data/modules/deep/TSoundSettings.json) · 2026-12-21 · `deep-soundsettings`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类）全库只读复算；schema 取自 [schema_reference.json](../../../data/reports/schema_reference.json) L20366 起。字段说明的社区依据：[weapon-editor.md](<../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md>) L45–55；旧 [FIELD_GLOSSARY.md](../../../archive/shelved/docs/FIELD_GLOSSARY.md) L365–386 部分有误（见 §7）。本轮不启动游戏，所有 `tests` 为 `not_run`。

## 0. 一句话

**TSoundSettings 是 TSoundDescriptor 的可选“播放参数包”：25 个顶层实例、13 个标量字段，给出 3D、距离淡入/淡出阈值、音量、音高、随机音高、循环标记/循环计数以及 fader 标签。它不引用任何对象，全库只被 `TSoundDescriptor.SoundSettingsForLoading` 引用（369 条 / 369 个 descriptor / 21 个 settings，另 4 个 0 引用）；值高度模板化，真正变化的只有 FadeOut 距离（25/25）、FadeIn 距离（11/25，几乎只给 LR）与 VolumeRef（23/25）。**

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **25**（schema `objects=25`；对象 id **94147–113847**；类下标 218；按对象数排 375 类第 103） |
| 声明属性 / 实际属性 | **13 / 13**（prop id **1330–1342**；0 未知 prop；0 `ClassNameForDebug`/`_ShortDatabaseName`） |
| 顶层 / 嵌套 | **25 / 0**（全部 `top=True`） |
| 入边 | **369 条**，全部 `TSoundDescriptor.SoundSettingsForLoading`；**369 个不同 descriptor / 21 个 settings**；其它 owner 类 0 |
| 被引用 / 孤儿 | **21 / 25** 被引用；**4** 个 0 入边：**#113844–#113847**（label 也 0 次出现在 descriptor） |
| 共享 Top | #100637 **57**、#97061/#94148 各 39、#102922/#102924 各 38、#94147 34、#103440 21、#103993 19；Top7 = 266/369（72.1%）；21 个被引用 settings 均值 17.57、中位 10 |
| 字段填充 | **10** 个属性 25/25；`VolumeRef` **23/25**；`FadeIn_3D_DistanceMin/Max` 各 **11/25** |
| 25/25 常量 | `Fader_Link=Generated`、`Use_3D=True`、`UseLoopMarker=True`、`UseMicroCanon=True`、`Looping=1`、`Pitch=1.0`、`RandomPitch=0.25` |
| 有变化 | FadeOut Min/Max（25/25；40,000–900,000）；FadeIn Min/Max（11/25；40,000–600,000；仅 LR，除 #113780）；VolumeRef（23/25；1.0 / 0.7 / 0.5 / 0.3） |
| T-34 可达 | **6** 个 settings：主炮 #97061/#100637、12.7mm #102844/#102846、烟雾 #111897/#111899（3 个 T-34 变体相同） |
| 单位反向可达 | 最多 #94147 **1,481 / 2,204** 个 `TUniteAuSolDescriptor`；烟雾两个各 **2,203**；Impact 全 **0**（在全局命中声树里） |

## 1. 它做什么、在声音管线中的位置

```text
TSoundHappening（SoundDesc/SoundDescLR，负责何时/是否连发）
TSoundDescriptorList（SoundDescList/SoundDescLRList 的候选）
        └── TSoundDescriptor        （Settings_Identifier、TheSoundStream、UseSpecialLoop）
               ├── TheSoundStream → TSoundStream.FileName   （用哪个音频文件）
               └── SoundSettingsForLoading → TSoundSettings 【本类：怎么播】
                      ├─ Identifier / Fader_Link              TableString（标量）
                      ├─ Use_3D / UseLoopMarker / UseMicroCanon  Bool
                      ├─ FadeIn_3D_DistanceMin/Max            Float32（源生距离）
                      ├─ FadeOut_3D_DistanceMin/Max           Float32（源生距离）
                      └─ Looping(Int8) / Pitch / VolumeRef / RandomPitch
```

* 它是**纯数据容器**：13 个字段全是 TableString / Bool / Int8 / Float32，无 ObjectReference、无 List/MapList、无 TRAN。它不引用 TSoundDescriptor、TSoundStream、TSoundHappening 或任何对象；也不含触发条件、延迟、重复次数、优先级、遮挡/Doppler 或声音并发上限。
* **“何时响、响几次”** 由 [TSoundHappening](TSoundHappening.md) 的 `RepetitionPeriod`/`InfiniteLoop`/`RepetitionCount` 或 [TSoundDescriptorList](TSoundDescriptorList.md) 的随机列表管；“用哪个文件”由 `TheSoundStream → TSoundStream.FileName` 管；`UseSpecialLoop` 是 TSoundDescriptor 自己的 Bool。本类只管这组播放参数。
* **唯一入边**：全库递归对象引用扫描（385,344 条）里指向本类的只有 `TSoundDescriptor.SoundSettingsForLoading` 的 **369 条边 / 369 个 descriptor / 21 个 settings**。没有任何别的类/字段引用它们（对象的或字符串的都没有；同 25 个 Identifier 字符串只出现在本类 `Identifier` 25 条与 descriptor `Settings_Identifier` 369 条）。4 个 0 入边是 #113844–#113847。
* 这 369 个带 settings 的 descriptor 都在 [TSoundDescriptor](TSoundDescriptor.md) §2.3 的 373 条**开火/命中**描述符里（其余 4 条开火描述符 #94642/#94643/#95501/#95502 没有 settings；5,748 条无 settings 的语音/运动/HUD/连续命中描述符也不经过本类）。按本类 `Identifier` 的家族：**Tir 307 条**（普通 141 + LR 166）、**Impact 60**（30 + 30）、**Fumigene 2**（1 + 1）；合计 369。
* 25 个 settings 全部 `top=True`（顶层对象），无 `ClassNameForDebug` / `_ShortDatabaseName`：**不能按名字找 settings**，只能按 id 或从 `TSoundDescriptor.SoundSettingsForLoading` 进入。`Identifier` 是属性字符串，不是对象名。
* 运行期类型旁证：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L2135–2138、L2145–2148、L2168、L2180、L2212–2221、L2242、L2249 有 `TSoundSettings`、`TSoundSettingsFader`（含 `TEugString` 属性）与 `refptr<TSoundSettings>` 的 traits；证明运行期类型存在，不能据此断定字段实现。NDF 里没有 `TSoundSettingsFader` 类/对象，也没有 `TSoundAndMusicVolumesDescriptor`/`TSoundServiceVolumesDescriptor` 等（RTTI 有，NDF 375 类里没有）。

## 2. 十三个声明属性

| 属性 (prop id) | 类型 | 填充 | 原版取值 | 一句话作用 |
|---|---|---|---:|---|
| `Identifier` (1330) | `TableString` | 25/25 | 25 个互异 | 唯一标签；与 descriptor 的 `Settings_Identifier` 369/369 相等 |
| `Fader_Link` (1331) | `TableString` | 25/25 | `Generated` ×25 | 疑为运行期 fader/混音通道路由名；NDF 无对象 |
| `Use_3D` (1332) | `Bool` | 25/25 | `True` ×25 | 3D 定位（社区文档明示） |
| `UseLoopMarker` (1333) | `Bool` | 25/25 | `True` ×25 | 用音频文件内 loop marker（社区明示） |
| `UseMicroCanon` (1334) | `Bool` | 25/25 | `True` ×25 | game 的 micro-cannon mode；行为未确认 |
| `FadeOut_3D_DistanceMin` (1335) | `Float32` | 25/25 | 10 种，40000–700000 | 淡出开始距离（旧词表；单位不明） |
| `FadeOut_3D_DistanceMax` (1336) | `Float32` | 25/25 | 10 种，50000–900000 | 淡出终点距离 |
| `Looping` (1337) | `Int8` | 25/25 | 1 ×25 | 数字循环字段；含义未确认 |
| `Pitch` (1338) | `Float32` | 25/25 | 1.0 ×25 | 音高（疑为倍率） |
| `VolumeRef` (1339) | `Float32` | 23/25 | 1.0×15 / 0.7×3 / 0.5×4 / 0.3×1 | Reference volume（相对音量） |
| `RandomPitch` (1340) | `Float32` | 25/25 | 0.25 ×25 | 随机音高变化幅度 |
| `FadeIn_3D_DistanceMin` (1341) | `Float32` | 11/25 | 6 种，40000–400000 | 淡入起点；仅 LR 设置 |
| `FadeIn_3D_DistanceMax` (1342) | `Float32` | 11/25 | 7 种，50000–600000 | 淡入终点；仅 LR 设置 |

* 13 个属性名在全局 property 表里都**只属于 TSoundSettings**（prop id 1330–1342），无其它类同名复用。25 个实例只出现这 13 个 prop id，没有未知 prop。
* schema_reference 的 `samples` 是原始字符串表下标：`Identifier` 的 “20247/20248/21481” 实际是 `SoundSettings_Tir_1147069069960530902` / `SoundSettings_Tir_LR_1091613907344487669` / `SoundSettings_Tir_322319124291972074`；`Fader_Link` 的 “24944” 实际是 `Generated`。自动中文 meaning 是直译（`Use_3D` “使用3”、`UseMicroCanon` “使用微型炮”、`Fader_Link` “渐变器链接”），不能当语义依据。

### 2.1 `Identifier`、`Fader_Link` —— 标签不是指针

* **`Identifier`**：25 个全异，长度 36–45；格式 `SoundSettings_<Tir|Fumigene|Impact>[_LR]_<17–19 位数字>`。369 个带 settings 的 descriptor 的 `Settings_Identifier` 与目标的 `Identifier` **369/369 逐字相等**；21 个被引用 label 与 21 个 settings **一一对应**（没有 label 指向多个设置）。4 个孤儿 label（`SoundSettings_Impact_290761840617602374`、`SoundSettings_Impact_LR_739046260246679218`、`SoundSettings_Tir_501133199234419063`、`SoundSettings_Tir_LR_1706488797343304038`）在任何 descriptor 的字符串字段中 0 次出现。是否同时按字符串查表未测；**真正连接对象的是 `SoundSettingsForLoading` 指针**。
* **`Fader_Link`**：25/25 等于 `Generated`（raw 24944，字符串表只出现一次；全 NDF 只有 25 个 `TSoundSettings.Fader_Link` 用它）。没有 Fader 命名的字符串/对象，NDF 类表没有 `TSoundSettingsFader`；RTTI 有该运行期类（带 `TEugString` 属性）。旧 FIELD_GLOSSARY 称“音频混音通道/Fader 名”——很可能是运行期 fader 的字符串键、`Generated` 是默认/自动生成名，但解析规则和换别的字符串会怎样都未知。**它不是音量旋钮**（调音量用 `VolumeRef`）。

### 2.2 三个 Bool：`Use_3D` / `UseLoopMarker` / `UseMicroCanon`

| 字段 | 原版 | 社区文档/旧词表 | 判断 |
|---|---|---|---|
| `Use_3D` | True ×25 | WGRD Mod Toolkit：“3D (`Use_3D`) positions playback at the sound emitter.” 旧词表：“3D 音效” | 3D 空间化/定位开关。原版全 True，没有 False 样本；2D 行为未知。 |
| `UseLoopMarker` | True ×25 | Toolkit：“Loop (`UseLoopMarker`) uses loop markers in the audio file. This is **not** the same as the separate numeric **Looping** field.” | 是否采用 wav 内 loop marker。25 个全 True，包含大量单发开火/命中声（文件无 marker 时可能 harmless）。与数字 `Looping`、descriptor 的 `UseSpecialLoop` 不是同一字段。 |
| `UseMicroCanon` | True ×25 | Toolkit：“Micro (`UseMicroCanon`) is the game's micro-cannon mode; its precise playback behavior is not confirmed by the available game source.” 旧词表猜“麦克风效果/近场” | 具体效果未知。25/25 连烟雾/命中声都 True，更像生成器默认而非“仅微型炮使用”。 |

**烟雾循环的旁证（推测）**：#111897/#111899 的 stream 是 `GameData:/Assets/Sons/SFX_Wargame/Smoke/SFX_Looping_Smoke.wav` / `SFX_Looping_Smoke_LR.wav`；而承载它们的 `TSoundHappening #108474` 只有 `SoundDesc`/`SoundDescLR`，**没有 InfiniteLoop/RepetitionPeriod/RepetitionCount**（数据核实）。烟雾声的持续循环因此很可能来自 wav 内 loop marker（`UseLoopMarker=True` 是必要前提），而不是 happening 重复；未实测（SS-T5）。

### 2.3 距离字段：FadeOut（25/25）与 FadeIn（11/25，几乎只给 LR）

| 字段 | 填充 | distinct | 范围 | 取值×次数（完整） |
|---|---:|---:|---|---|
| `FadeOut_3D_DistanceMin` | 25/25 | 10 | 40000–700000 | 40000×2、50000×4、100000×3、200000×3、250000×2、300000×2、400000×1、500000×3、600000×4、700000×1 |
| `FadeOut_3D_DistanceMax` | 25/25 | 10 | 50000–900000 | 50000×2、100000×3、150000×1、300000×3、400000×3、500000×4、600000×1、700000×5、800000×2、900000×1 |
| `FadeIn_3D_DistanceMin` | 11/25 | 6 | 40000–400000 | 40000×1、100000×4、200000×3、300000×2、400000×1；14 个未写（13 normal + #113780） |
| `FadeIn_3D_DistanceMax` | 11/25 | 7 | 50000–600000 | 50000×1、200000×1、300000×4、400000×2、500000×2、600000×1；14 个未写 |

* 所有值都是 **10,000 的整数倍**；没有 0、没有负值；25/25 满足 `FadeOutMin < FadeOutMax`；11/11 有 FadeIn 的满足 `FadeInMin < FadeInMax ≤ FadeOutMin < FadeOutMax`（25 个全部顺序合法）。
* **FadeIn 只出现在 LR 设置**（`_LR`）上：12 个 LR 中 11 个有；13 个非 LR 一个都没有。唯一的 LR 缺 FadeIn 是 **#113780**（Impact_LR，FadeOut 50000–100000，与普通 #113779 相同）。11 个 FadeIn 的起点是 40000–400000，与普通层 FadeOutMin 同量级。
* **与 normal/LR 通道的关系（推测）**：通过 TSoundHappening 的 SoundDesc↔SoundDescLR（含列表展开）可得 18 个不同 normal→LR settings 对。17 对有 LR FadeIn，其中 **16 对**的 LR FadeIn 范围与同一 happening 里 normal 的 FadeOut 范围重叠或端点相接。这强烈提示 normal 层“随距离淡出”和 LR 层“随距离淡入”是配套的；但不是严格一一配对（normal 可搭多个 LR，LR 也可搭多个 normal）：#94147 可搭 #94148/#100637；#102844 可搭 #102846/#102924/#103440。16/17 的说法只基于这 18 个实际配对。
* 典型配对：

| normal settings | normal FadeOut | 配到的 LR settings | LR FadeIn | LR FadeOut |
|---|---|---|---|---:|
| 94147 | 200000–300000 | 94148 | 200000–300000 | 600000–800000 |
| 97061 | 300000–500000 | 100637 | 400000–600000 | 700000–900000 |
| 102844 | 250000–400000 | 102846 | 300000–400000 | 600000–700000 |
| 102922 | 250000–400000 | 102924 | 300000–400000 | 600000–700000 |
| 103993 | 100000–300000 | 103440 | 100000–300000 | 500000–700000 |
| 111897 | 50000–150000 | 111899 | 100000–200000 | 200000–400000 |
| 113759 | 100000–500000 | 113760 | 100000–500000 | 500000–700000 |
| 113779 | 50000–100000 | 113780 | —（缺） | 50000–100000 |
| 113785 | 100000–500000 | 113786 | 100000–500000 | 500000–700000 |

* **单位未知**：旧 FIELD_GLOSSARY 把 FadeOut 标成“毫米”，L369–371 又把 FadeIn 标“原始值”；WGRD Mod Toolkit 明确说 Fade in/out 是 source 的 **native distance units**，“Do not assume these values are metres”。本档只报源生数值，不换算。数值 40,000–900,000 看起来像某个距离刻度（若以厘米计 400–9,000 m、以毫米计 40–900 m，均未证实），测试见 SS-T2。
* `FadeIn` 不是“从 0 距离淡入”：它只在 LR 上有、终点 ≤ FadeOutMin，而 normal 一律没有。更合理的解读是“远距离 LR 层的淡入段”。但 #113780 的缺 FadeIn、以及给 normal 加 FadeIn 是否有意义都未测（SS-T3/SS-T11）。

### 2.4 `VolumeRef`、`Pitch`、`RandomPitch`、`Looping`

| 字段 | 原版取值 | 证据/解释 |
|---|---|---|
| `VolumeRef` | 1.0×15、0.7×3、0.5×4、0.3×1；未写 2（#113846/#113847，均为孤儿） | UI 名 `Reference volume`；旧词表“相对音量倍率”。float32 读回 `0.699999988`/`0.3000000119`。≤1.0。同一 normal/LR 对里 LR 常更低（#111897 0.5→#111899 0.3；#102922 0.7→#102924 0.5）。线性还是感知刻度、相对基准、缺省值均未知。 |
| `Pitch` | 1.0 ×25 | Toolkit 的 native playback value；旧词表“播放音高倍率”。无其它取值、未测单位。 |
| `RandomPitch` | 0.25 ×25 | Toolkit：“Random pitch variation”；旧词表“每次播放随机音高幅度”。是 ±0.25、0.75–1.25 区间还是 ±25% 未测。 |
| `Looping` | 1 ×25（Int8） | 旧词表写“是否循环播放”，但 Toolkit 明说 numeric Looping field 无确认解释，且与 `UseLoopMarker` 是两件事。原版没有 0/2，无法判断 1 是开关、循环次数还是枚举默认。 |

### 2.5 字段组合 / 缺失

| 字段组合 | 属性数 | 个数 | settings id |
|---|---:|---:|---|
| FadeIn + VolumeRef（满字段） | 13 | 10 | 94148、100637、102846、102924、103440、103994、111899、113760、113786、113845 |
| 只有 VolumeRef（没有 FadeIn） | 12 | 13 | 94147、97061、102844、102922、103993、104750、111897、113759、113779、113780、113785、113802、113844 |
| 只有 FadeIn（无 VolumeRef） | 12 | 1 | 113847 |
| FadeIn 与 VolumeRef 都没有 | 11 | 1 | 113846 |

* 25 个对象都至少有 11 个属性；25/25 的 10 个属性是：Identifier、Fader_Link、Use_3D、UseLoopMarker、UseMicroCanon、FadeOutMin/Max、Looping、Pitch、RandomPitch；`VolumeRef` 23/25，FadeIn 两个各 11/25。
* 两个缺 `VolumeRef` 的 #113846/#113847 都是 0 引用孤儿；因此**原版没有“缺 VolumeRef 仍正常播放”的可听样本**，不能假设缺省等于 1.0 或 0.0。

## 3. 25 个实例全表

`单位可达` = 反向 ObjectReference BFS 能到达该 settings 的 `TUniteAuSolDescriptor` 数量（全库 2,204 个；详见 §4.3 与 JSON `distribution.reverse_reachable_units`）。

| id | Identifier | 路 | descs | 单位可达 | FadeIn Min–Max | FadeOut Min–Max | VolumeRef |
|---:|---|---|---:|---:|---|---|---:|
| 94147 | `SoundSettings_Tir_1147069069960530902` | N | 34 | 1481 | — | 200000–300000 | 1.0 |
| 94148 | `SoundSettings_Tir_LR_1091613907344487669` | LR | 39 | 1344 | 200000–300000 | 600000–800000 | 1.0 |
| 97061 | `SoundSettings_Tir_322319124291972074` | N | 39 | 1249 | — | 300000–500000 | 1.0 |
| 100637 | `SoundSettings_Tir_LR_1085061540316631597` | LR | 57 | 1341 | 400000–600000 | 700000–900000 | 1.0 |
| 102844 | `SoundSettings_Tir_408398197634772260` | N | 10 | 1082 | — | 250000–400000 | 1.0 |
| 102846 | `SoundSettings_Tir_LR_1501563150547185377` | LR | 10 | 1010 | 300000–400000 | 600000–700000 | 1.0 |
| 102922 | `SoundSettings_Tir_2050283586291385367` | N | 38 | 599 | — | 250000–400000 | 0.7 |
| 102924 | `SoundSettings_Tir_LR_600658349834878905` | LR | 38 | 703 | 300000–400000 | 600000–700000 | 0.5 |
| 103440 | `SoundSettings_Tir_LR_1596801535394062077` | LR | 21 | 147 | 100000–300000 | 500000–700000 | 1.0 |
| 103993 | `SoundSettings_Tir_1808652158010336657` | N | 19 | 124 | — | 100000–300000 | 1.0 |
| 103994 | `SoundSettings_Tir_LR_53223460534618874` | LR | 1 | 10 | 200000–300000 | 400000–600000 | 1.0 |
| 104750 | `SoundSettings_Tir_1815201893374233007` | N | 1 | 3 | — | 300000–500000 | 1.0 |
| 111897 | `SoundSettings_Fumigene_1455627698355339810` | N | 1 | 2203 | — | 50000–150000 | 0.5 |
| 111899 | `SoundSettings_Fumigene_LR_1080151929572829443` | LR | 1 | 2203 | 100000–200000 | 200000–400000 | 0.3 |
| 113759 | `SoundSettings_Impact_715222291556182668` | N | 13 | 0 | — | 100000–500000 | 1.0 |
| 113760 | `SoundSettings_Impact_LR_2218877676071854670` | LR | 13 | 0 | 100000–500000 | 500000–700000 | 1.0 |
| 113779 | `SoundSettings_Impact_762895371397471036` | N | 5 | 0 | — | 50000–100000 | 1.0 |
| 113780 | `SoundSettings_Impact_LR_762895371397471036` | LR | 9 | 0 | —（缺） | 50000–100000 | 1.0 |
| 113785 | `SoundSettings_Impact_278497110984594772` | N | 8 | 0 | — | 100000–500000 | 0.7 |
| 113786 | `SoundSettings_Impact_LR_1658032625925386063` | LR | 8 | 0 | 100000–500000 | 500000–700000 | 0.7 |
| 113802 | `SoundSettings_Impact_1109524360756887141` | N | 4 | 0 | — | 40000–50000 | 0.5 |
| 113844 | `SoundSettings_Impact_290761840617602374` | N | 0 孤儿 | 0 | — | 40000–50000 | 1.0 |
| 113845 | `SoundSettings_Impact_LR_739046260246679218` | LR | 0 孤儿 | 0 | 40000–50000 | 50000–100000 | 0.5 |
| 113846 | `SoundSettings_Tir_501133199234419063` | N | 0 孤儿 | 0 | — | 200000–300000 | 未写 |
| 113847 | `SoundSettings_Tir_LR_1706488797343304038` | LR | 0 孤儿 | 0 | 200000–300000 | 600000–800000 | 未写 |

### 3.1 按 Identifier 家族汇总

| 族 | settings（N+LR） | descriptor 链接（N+LR） | 被引用 / 孤儿 | 单位可达 | 备注 |
|---|---|---:|---|---|---|
| **Tir**（开火） | 14（7+7） | 307（141+166） | 12 / 2（#113846、#113847） | 0–1,481 | T-34 主炮/机枪在此；Bushmaster/Bullet/Canon/Missile 的 stream |
| **Fumigene**（烟雾） | 2（1+1） | 2（1+1） | 2 / 0 | 2,203 | 经共享烟雾弹药（TAmmunition 575、TMountedWeaponDescriptor 1,096 等反向上下文）；T-34 也可达 |
| **Impact**（命中） | 9（5+4） | 60（30+30） | 7 / 2（#113844、#113845） | 0 | 不在任何单位前向闭包里；在全局命中声树（见 §4.3） |
| **合计** | **25（13+12）** | **369（172+197）** | **21 / 4** | — | 21 个被引用 settings 全部有 ≥1 个 descriptor |

* Tir settings 的 307 条 descriptor 链接的 stream 目录合计：`SFX_Wargame/Bullet` **142**、`Bushmaster` **97**、`Canon` **54**、`Missile` **10**、`LanceFlammes` **4**（=307）；Fumigene 的 2 条全在 `Smoke`（`SFX_Looping_Smoke*.wav`）；Impact 的 60 条 = `Canon` 52、`Smoke` 4、`Bullet` 4。这里只是名称/路径旁证，分类以 `Identifier` 的家族词为准。
* 25 个的 **id 两段**：94147–104750（12 个，早期 Tir），111897–113847（13 个，Fumigene + Impact + 4 个孤儿）。按对象数排 375 类第 103。
* 按目标 settings 分组的 `TSoundDescriptor.UseSpecialLoop=True` 计数（descriptor 级）：#100637 29、#97061 27、#94147 24、#94148 17、#102844/#102846 各 5、#103440 2、#102922/#102924/#103993 各 1，合计 112；其余 0。这些计数是 TSoundDescriptor 侧的，不是本类字段。

### 3.2 共享分布（每个 settings 被多少个 descriptor 引用）

| descriptor 数 | settings 数 | id |
|---:|---:|---|
| 57 | 1 | #100637 |
| 39 | 2 | #97061、#94148 |
| 38 | 2 | #102922、#102924 |
| 34 | 1 | #94147 |
| 21 | 1 | #103440 |
| 19 | 1 | #103993 |
| 13 | 2 | #113759、#113760 |
| 10 | 2 | #102844、#102846 |
| 9 | 1 | #113780 |
| 8 | 2 | #113785、#113786 |
| 5 | 1 | #113779 |
| 4 | 1 | #113802 |
| 1 | 4 | #111897、#111899、#104750、#103994 |
| 0 | 4 | #113844、#113845、#113846、#113847 |

* Top7 = 266/369（72.1%）；21 个被引用 settings 均值 **17.57**、中位数 **10**；17 个被 ≥2 个 descriptor 用，4 个仅 1 个用。

## 4. 引用、共享、入边

### 4.1 出边：没有

25 个实例的所有属性都是标量：TableString 2 个（Identifier、Fader_Link）、Bool 3 个、Int8 1 个、Float32 7 个。**无 ObjectReference / List / MapList / TRAN**。`Identifier` / `Fader_Link` 只是字符串；`Fader_Link`=Generated 在字符串表中唯一，仅这 25 个字段使用。

### 4.2 入边全量（对象引用递归扫描）

| owner 类.字段 | 边数 | 不同 descriptor | 不同 settings | label 一致 |
|---|---:|---:|---:|---:|
| `TSoundDescriptor.SoundSettingsForLoading` | 369 | 369 | 21 | 369/369 |
| 其他类/字段 | 0 | 0 | 0 | — |
| **合计** | **369** | **369** | **21** | 21 个 label ↔ 21 个 settings（1:1） |

* 全库对象引用 385,344 条中指向本类的仅 369 条（全部来自上述一个字段）；没有其它 owner 类。字符串扫描：25 个 Identifier 只见于本类 `Identifier`（25 条）与 descriptor `Settings_Identifier`（369 条）；4 个孤儿 label 在 descriptor `Settings_Identifier` 中 0 次。
* 369 条边的 descriptor 全是开火/命中描述符（[TSoundDescriptor.md](TSoundDescriptor.md) §2.3：373 条开火描述符中 369 条带 settings；缺的 4 条是 #94642/#94643/#95501/#95502）。5,748 条无 settings 的 descriptor（语音 5,703、MOTOR 30、HUD 5、SFX 9、对白 1）没有这个指针。
* 4 个 0 入边：#113844、#113845、#113846、#113847。它们 `Identifier` 0 次出现在 descriptor 字符串中；`#113846/#113847` 结构几乎等同于 #94147/#94148 克隆（只差 Identifier 且完全没有 VolumeRef），#113844/#113845 是 40000–50000/50000–100000 的 Impact 风距离组。

### 4.3 反向可达单位（“单位可达”列的定义与限制）

* 方法：把全库所有 ObjectReference 建成反向图，从 settings 反向 BFS，统计可达的 `TUniteAuSolDescriptor`（总库 **2,204** 个）。它包含经共享弹药/武器/模板/deck 的路径，**不是直接引用**，也不是“多少个单位会播放它”的精确计数。
* 数值：#94147 **1,481**、#94148 1,344、#97061 1,249、#100637 1,341、#102844 1,082、#102846 1,010、#102922 599、#102924 703、#103440 147、#103993 124、#103994 10、#104750 3、#111897/#111899 各 **2,203**；Impact 的 7 个被引用设置与 4 个孤儿全 0。
* **Impact 0 单位不是没用**：7 个被引用 Impact settings 在全局 `TMimeticWorldDescriptor #113619`（top-level，无对象引用）的 `Happenings` → `TImpactHappening #113629`（top-level）→ … → TSoundDescriptor 树里；反向祖先只出现 TSoundDescriptor / TSoundHappening / TSoundDescriptorList / TSelectHappening / TCompositeHappening / TImpactHappening / TMimeticWorldDescriptor 等类。它们通过全局世界特效/命中表生效，不挂在单位资产下。
* **Fumigene 2,203 的原因**：2 个 settings 经共享烟雾弹药链（TAmmunition 575、TMountedWeaponDescriptor 1,096、TTurret* 等反向上下文）覆盖几乎所有单位；T-34 也通过 `DeathExplosionAmmo` 的烟雾链进入。不要因为 2,203 大就认为它是每个单位单独复制。

## 5. T-34 链（#97061/#100637/#102844/#102846 + 烟雾 #111897/#111899）

`Unit_T34_85M #19914`、`Unit_T34B #19913`、`Unit_T34_85M1 #19915` 三个变体的可达 settings 都是 **6 个**（可达 TSoundDescriptor 8 个：上述 6 个 + 运动声 #18460/#18462，运动声不带 settings）。

```text
Unit_T34_85M #19914
├─ [weapon_effet_tag1, tir, 1] → TCompositeHappening #59858 → SubHappenings[1] TSoundHappening #81412
│    ├─ SoundDesc   #94350 → TSoundSettings #97061   (Tir)  FadeOut 300000–500000 | VolumeRef 1.0
│    └─ SoundDescLR #94351 → TSoundSettings #100637  (LR)   FadeIn 400000–600000 | FadeOut 700000–900000 | VolumeRef 1.0
├─ [weapon_effet_tag3, tir_c, 1] → TCompositeHappening #59002 → SubHappenings[1] TSoundHappening #81185
│    ├─ SoundDesc   #94122 → TSoundSettings #102844   (Tir)  FadeOut 250000–400000 | VolumeRef 1.0 | UseSpecialLoop=True
│    └─ SoundDescLR #94123 → TSoundSettings #102846  (LR)   FadeIn 300000–400000 | FadeOut 600000–700000 | VolumeRef 1.0 | UseSpecialLoop=True
└─ DeathExplosionAmmo #20901 → TAmmunition #20901 → #34434 (Fire_Incendie)
     → TFireModuleDescriptor #47339 → SmokeDescriptor #59029 (Smoke_FumiIncendie)
     → TApparenceModelModuleDescriptor #81208 → TTimelyReceiverFactoryCarrier #94139 → TDepictionTemplate #102855
     → Actions['fx_smoke_sound'] → TSoundHappening #108474（无 Repetition 字段）
          ├─ #111218 → #111897 (Fumigene)    FadeOut 50000–150000 | VolumeRef 0.5
          └─ #111219 → #111899 (Fumigene LR) FadeIn 100000–200000 | FadeOut 200000–400000 | VolumeRef 0.3
```

* 主炮 #81412 的 SoundDesc #94350 被 2 个 TSH 用、SoundDescLR #94351 被 4 个 TSH 用；机枪 #94122 被 2 个、#94123 被 1 个；#111218/#111219 各 1 个。**T-34 链上的 descriptor 与 settings 都共享**：settings #97061 被 39 个 descriptor 用，#100637 被 57 个，#102844/#102846 各 10 个；#111897/#111899 各 1 个。
* 任务给的 4 个编号（#97061/#100637/#102844/#102846）正是 T-34 的主炮与 12.7mm 机枪的 normal/LR settings；**T-34 还会经共享烟雾弹药链触达两个 Fumigene 设置 #111897/#111899**（不要漏）。#97061/#100637 与 #102844/#102846 都是满字段（无缺失）；#102844/#102846 对应 descriptor 还带 `UseSpecialLoop=True`（descriptor 级，不是本类字段）。
* 路径验证：用 `core/ndf.py` 自写的只读 ObjectReference BFS 从 #19914 到 6 个 settings 的最短路径都经 `ApparenceModel→Depiction→DepictionTemplate→Composite→TSoundHappening→TSoundDescriptor→SoundSettingsForLoading` 7 步（烟雾是 10 步，经 DeathExplosionAmmo 的共享弹链）。3 个 T-34 变体同构。

## 6. 怎么用 / 怎么改

1. **找目标**：从单位 → `Modules[ApparenceModel] → Depiction → DepictionTemplate.Actions[...] → TCompositeHappening → TSoundHappening → SoundDesc/SoundDescLR`（或 `SoundDescList/SoundDescLRList → TSoundDescriptorList.Items`）→ `TSoundDescriptor.SoundSettingsForLoading` → **TSoundSettings**。命中声从 `TMimeticWorldDescriptor #113619 → TImpactHappening #113629` 树进入。TSoundSettings 没有名称，只能按 id / 指针。
2. **只换音频（想保留原播放行为）**：不碰 `SoundSettingsForLoading`，克隆 `TSoundDescriptor → TheSoundStream → TSoundStream`，只改 `TSoundStream.FileName`。settings 自动沿用。
3. **改播放参数**：先把目标 TSoundSettings **整对象深克隆**（13 个标量一起复制）→ 在副本改字段（如 VolumeRef、FadeOut）；克隆目标 descriptor，把 `SoundSettingsForLoading` 指向副本；将克隆 descriptor 的 `Settings_Identifier` 改成副本的 `Identifier`（同时建议给副本换一个**唯一的新 Identifier**，原版 25 个互异、369/369 标签相等）。不要就地改共享 settings。
4. **只影响一个单位/一条声音**：从单位向下克隆整条链。以 T-34 主炮为例：克隆 `#81412` → 克隆 `#59858`（#59858 被 73 个模板用）→ 克隆 `#53658` 并把其 `Actions['weapon_effet_tag1','tir','1']` 指向新 composite → 克隆 `#94350`（及 `#94351`）→ 克隆 `#103182`/`#103183` stream，改 FileName → 克隆 `#97061`/`#100637` settings 改字段 → 把新 descriptor 的指针指到新 settings 并同步 label。只改 settings 而不克隆 descriptor/template 会污染所有共享者。
5. **改距离**：`FadeOutMin < FadeOutMax` 必填；LR 设置再保持 `FadeInMin < FadeInMax ≤ FadeOutMin < FadeOutMax`。想整体缩短听觉范围就把一对阈值同比例缩放（如 300000–500000 → 30000–50000）；想改“从多远开始衰减”就单独动 Min。**单位未知**：按 SS-T2 实测，不要当毫米。25 个原版都是 10,000 的倍数，改动沿用这个粒度不会引入奇怪值。
6. **改音量/音高**：`VolumeRef` 原版 0.3–1.0（缺省未知）；小幅下调用 0.7/0.5/0.3 这类；`Pitch`=1.0、`RandomPitch`=0.25 是原版常值，先按 SS-T6 判单位再动。`Pitch`/`RandomPitch` 都是克隆后只改副本。
7. **循环**：单发枪/命中声虽然 `UseLoopMarker=True`、`Looping=1`，通常无需改。需要循环的烟雾：保留 `UseLoopMarker=True`，`Looping` 与 `UseLoopMarker` 的分工先按 SS-T5 验证；事件级重复（TSoundHappening.InfiniteLoop/RepetitionPeriod）是另一条路，二者不要混写。`TSoundDescriptor.UseSpecialLoop` 是第三个东西。
8. **新建 settings**：最安全是深克隆一个被引用的 settings（T-34 主炮 #97061/#100637 是好模板；不要用缺 VolumeRef 的孤儿 #113846/#113847，不要用缺 FadeIn 的 LR #113780）。照抄 13 个字段；Identifier 起新的唯一串；Fader_Link 保持 Generated；Use_3D/UseLoopMarker/UseMicroCanon 按原版 True；Looping=1；Pitch=1.0；RandomPitch=0.25；FadeOut 先用已有 300000–500000 一类的值；VolumeRef 1.0；要 LR 就补 FadeIn。WGRD Mod Toolkit 的武器编辑器把这一组以 **Playback settings** 显示（3D / Loop / Micro / Fade in / Fade out / Pitch / Reference volume / Random pitch variation），并可 “Add property” 暴露支持的原生属性；改完回读 NDF、重打包，再进游戏 A/B。
9. **验证**：改完用 `ndf_explore.py class-objs TSoundSettings --limit 25` 看实例/属性；确认 descriptor 的 `Settings_Identifier` 与 `SoundSettingsForLoading` 目标 `Identifier` 一致；确认没有把改动泄露到共享对象（克隆链每一层都要换成新 id）；最后按 §9 的测试规格选做。

## 7. 坑（以及旧文档需要纠正的地方）

* **共享极高，先克隆**：#100637 57 个 descriptor、#97061/#94148 39、#102922/#102924 38、#94147 34、#103440 21、#103993 19。T-34 的 #100637 也被 57 个 descriptor 用；直接改会改到很多武器。克隆 settings，克隆 descriptor 并把指针指向它；要单位级隔离就必须整条链克隆（TSH/composite/template/descriptor/stream/settings）。
* **T-34 不只 4 个设置**：主炮/机枪是 4 个（#97061/#100637/#102844/#102846），另有烟雾 #111897/#111899——经共享弹药链 `#20901 → #34434 → #47339 → #59029 → …` 到达。烟雾 settings 被 2,203/2,204 个单位反向可达（共享弹药），不要当 T-34 专属。运动声 #18460/#18462 没有 settings。
* **FadeIn 只有 LR 有**：11/12 个 `_LR` 有 FadeIn（唯一缺 #113780），13 个非 LR 一个都没有。顺序约束 25/25 成立：有 FadeIn 时 `FadeInMin < FadeInMax ≤ FadeOutMin < FadeOutMax`；只有 FadeOut 时 `FadeOutMin<FadeOutMax`。不要给 normal 加 FadeIn 而不测。
* **Fade 单位未知**：旧 FIELD_GLOSSARY 的“毫米”无依据；WGRD Mod Toolkit 明确“native distance units，不要假设米”。数值 40,000–900,000 全是 10,000 的倍数；不要自行 /1000 后宣称米。
* **7 个字段原版恒定，没有原版对照**：Fader_Link=Generated、Use_3D=True、UseLoopMarker=True、UseMicroCanon=True、Looping=1、Pitch=1.0、RandomPitch=0.25。风险最低的调法是 `VolumeRef`（0.3–1.0）和 Fade 阈值；其它开关先按 §9 做 A/B。
* **旧译名/自动释义不可信**：`UseMicroCanon` 不是“麦克风效果”（旧词表）也不是“使用微型炮”（schema 自动直译），Toolkit 说它是 game 的 micro-cannon mode 且行为未确认；25/25 全是 True（连烟雾、命中声），显然不是只给微型炮。`Use_3D` 的“使用3”是截断直译。`Fader_Link` 的“渐变器链接”也是直译。
* **Loop 三兄弟别混**：`UseLoopMarker`（本类 Bool，用 wav 内 loop marker）≠ `Looping`（本类 Int8，全 1，数值含义未确认）≠ `TSoundDescriptor.UseSpecialLoop`（descriptor 级，119 个 True）≠ `TSoundHappening.InfiniteLoop/RepetitionPeriod/RepetitionCount`（事件重发）。烟雾 #108474 没有 Repetition 字段、流名 `SFX_Looping_Smoke.wav`，是“循环靠文件 marker / 本类布尔”的旁证（未实测）。
* **数字 `Looping` 原版唯一值是 1**：类型是 Int8，不是 Bool；旧词表“是否循环播放”把它当布尔，Toolkit 明说无确认解释。不要直接写 True/False 或改 0/2 后假设结果（SS-T5）。
* **VolumeRef 缺省未知**：#113846/#113847 两个孤儿没有该属性，没有可听样本。不要假定缺省=0 或=1.0；不要写 >1.0 当增益（原版最大 1.0）。float32 的 0.7/0.3 读回 `0.699999988`/`0.3000000119`，不是坏数据。
* **`Identifier` 是标签，`SoundSettingsForLoading` 才是指针**：369/369 label 相等只是强相关。只改 descriptor 的 `Settings_Identifier` 字符串、或只改 settings.Identifier，都不保证换参数/生效；要同时改指针并同步 label。是否按字符串二次查表未测（SS-T10 / SD-T2）。
* **`Fader_Link` 不是音量旋钮**：全 25 个只有 `Generated` 一个字符串；NDF 无 `TSoundSettingsFader`/可解析 fader 对象（只有 RTTI 的运行期类）。写别的字符串可能被忽略也可能查找失败（SS-T7）；调音量用 `VolumeRef`。
* **schema_reference 的 samples 是原始字符串表下标**：`Identifier` 的 “20247/20248/21481” 实际是 `SoundSettings_Tir_*` 字符串，`Fader_Link` 的 “24944” 实际是 `Generated`；不是数字 id。
* **类没有名称字段**（0 `ClassNameForDebug`/`_ShortDatabaseName`）：不能按名字找 settings，只能按 id 或从 descriptor 的 `SoundSettingsForLoading` 进入；`Identifier` 是属性字符串，不是对象名。
* **4 个孤儿不是普通备用值**：#113844–#113847 0 入边、label 0 次出现在 descriptor；#113846/#113847 缺 VolumeRef。没有证据说明它们被动态逻辑使用；不要拿它们当模板（SS-T9 可试）。
* **Impact 的“单位可达 = 0”不等于没用**：7 个被引用 Impact settings 在全局 `TMimeticWorldDescriptor #113619 → TImpactHappening #113629` 命中声树里，对应 60 个 descriptor 链接；它们与单位资产无关。分析“25 实例分布”时不要只用单位可达否定 Impact。
* **全部 top-level（25/25）**：它们是全局根对象；删除或改 TOPO 索引的后果未测。WSD 社区样本也把每个 settings 写成 `@object TSoundSettings toplevel`。
* **本类不覆盖优先级/遮挡/Doppler/并发上限/2D 回退**。RTTI 里的 `TSoundAndMusicVolumesDescriptor`、`TSoundServiceVolumesDescriptor`、`TSoundServiceModeSelector`、`TSoundMapConfig` 在 NDF 375 类里没有对象（只有运行期类名）；这些属性若存在，只能在引擎或其它配置。
* **旧文档需要纠正**：

| 旧说法 | 本档 | 依据 |
|---|---|---|
| FIELD_GLOSSARY：`UseMicroCanon`=麦克风效果；`FadeOut` 单位毫米；`Looping`=是否循环播放 | micro-cannon mode（行为未确认）；native distance units（不假定米）；numeric Looping 无确认解释 | weapon-editor.md L50–53 |
| schema_reference 自动 meaning：`Use_3D`“使用3”、`UseMicroCanon`“使用微型炮”、`Fader_Link`“渐变器链接” | 直译/截断，不是语义 | 对照字段名与社区文档 |
| 03-visual / NDF_DATA_GRAMMAR / UNIT_SCHEMA 没有 TSoundSettings 专节（UNIT_SCHEMA L365 只列 6 个字段名） | 本档补齐 13 字段 / 25 实例 / 369 入边 / 4 孤儿 / 6 个 T-34 settings | 本档 §2–§5 |
| 任务简述“T-34 用 #97061/#100637/#102844/#102846” | 4 个是主炮+机枪 normal/LR；T-34 还经烟雾链达 #111897/#111899（另有 2 个运动 descriptor 无 settings） | 本档 §5 |

## 8. 证据、口径与复算方法

* **数据**：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性定义 / 30,362 strings / 16,219 trans。读取用 `core/ndf.py`（`Ndf` 解析 CLAS/PROP/STRG/TRAN/TOPO/OBJE）；统计脚本在 `%TEMP%/tsoundsettings_deep/`（临时、只读、不属于交付物），本轮未启动游戏、未改 NDF。
* **复算 API**：`n = ndf.load('data/ndf/everything.ndfbin')`；`obj.props` 给出 `(prop_id, Value)`；`n.properties` 的 `class_id` 找 TSoundSettings 的 13 个声明（id 1330–1342）；`TransTableReference` 和字符串分别用 `n.trans`/`n.strings` 解。`python core\ndf_explore.py props TSoundSettings` 可确认声明；`class-objs TSoundSettings --limit 25` 列出 25 个 id（无名称）。
* **计数**：25 个实例；`schema_reference.objects=25`（L20366 起）；25 个全 `top=True`、`ClassNameForDebug=0`、未知 prop=0。属性填充/取值频次见 §2 与 JSON `distribution.field_fill` / `field_value_counts`。
* **引用重算**：递归遍历所有对象的所有属性（含 List/MapList/Map）收集 ObjectReference 边，全库 385,344 条边；其中 369 条指向本类，全为 `TSoundDescriptor.SoundSettingsForLoading`。369 个 owner 去重后 369；目标 21；逐条比较 `owner.Settings_Identifier == target.Identifier` 得到 369/369；`Identifier` 字符串在别的字段中 0 处出现。没有其它 owner 类。
* **分布/单位可达**：反向图 BFS，统计 `TUniteAuSolDescriptor`（2,204 个）中可达者；结果见 §3 表；`Impact` 为 0 的上下文和 `Fumigene` 2,203 的共享弹药来源见 §4.3。`TSoundDescriptor` 6,117 / `TSoundStream` 5,938 / `TSoundHappening` 225 / `TSoundDescriptorList` 65 来自同库复算，与各自深档一致。
* **T-34 链**：从 `Unit_T34_85M #19914` 的 ObjectReference 图 BFS 到 6 个 settings（主炮/机枪 7 步，烟雾 10 步，经 `DeathExplosionAmmo #20901`）；`Unit_T34B #19913`/`Unit_T34_85M1 #19915` 同构。链上每一跳 id 见 §5。
* **社区依据**：WGRD Mod Toolkit 的 weapon-editor.md L45–55 对 `Use_3D`、`UseLoopMarker`、`UseMicroCanon`、Fade 单位、Pitch/Reference volume/Random pitch variation、numeric Looping 的说明；rd_mod 的 `XJU9_ZTZ_99A_CHI.unit.wsd` L423–500 是社区 WSD 里 `TSoundSettings toplevel` 的活样本（13 字段、`&object_82` 被 5 个 LR descriptor 共用）。旧 FIELD_GLOSSARY 只作历史参考并已标出错误。
* **未做**：未启动游戏、未执行测试。所有运行期语义为 `推测/未测`，写在 §10 与 JSON `open_questions`。

## 9. 实验规格（全部 `not_run`）

完整 what/result 在 [TSoundSettings.json](../../../data/modules/deep/TSoundSettings.json) 的 `tests`；此处摘要（lead 的统一测试通道执行）。

| id | 测什么 | 最简做法 | 预期 |
|---|---|---|---|
| SS-T1 | VolumeRef 是否控制音量/线性 | T-34 克隆链；克隆 #97061 的 VolumeRef=1.0→0.7/0.5/0.3；近/中/远听 | 音量随值递减；无变化先查克隆链 |
| SS-T2 | FadeOut 单位/可闻边界 | 克隆 #97061 FadeOut 300000–500000→1/10、1/100；逐点移动记录开始衰减/消失距离 | 边界随数值成比例缩放；反推单位 |
| SS-T3 | FadeIn 语义、normal 加 FadeIn | #100637 FadeIn→0–10000 / 删除；#97061 加 FadeIn；近→远录音 | LR 层提前可闻；D 组可判是否通用 |
| SS-T4 | Use_3D=False 的效果 | 克隆 #97061 Use_3D=False；相机不同方位/距离听 | 失去定位/衰减；若无变化记录 |
| SS-T5 | UseLoopMarker vs Looping | 克隆烟雾链 #108474→#111897：A UseLoopMarker=False；B/C Looping=0/2；主炮组同法 | A 停止循环；B/C 判计数/开关；#108474 无重复字段 |
| SS-T6 | Pitch/RandomPitch 口径 | 克隆 #97061：Pitch=0.5；RandomPitch=0/0.5/1.0；各 10 发录音 | Pitch 0.5 更低；0 消除离散；记录范围 |
| SS-T7 | Fader_Link 是否被解析 | 克隆 #97061 Fader_Link `Generated`→`Generated_Test`；看日志/静音/回退 | 未知值可能忽略/报错/静音；记结果 |
| SS-T8 | UseMicroCanon 的作用 | 克隆 #97061、#102844 的 UseMicroCanon=False；近/中听 | 记录差异或完全无差（Toolkit 未确认） |
| SS-T9 | 缺失 VolumeRef/FadeIn 的缺省 | 克隆 #97061：删 VolumeRef / VolumeRef=0.0 / 1.0；删 FadeIn；直接挂孤儿 #113846/#113847 | 判缺省与孤儿是否可用 |
| SS-T10 | Identifier 是否参与查表 | #94350→setX（VolumeRef 0.3）：A 标签旧/指针新；B 标签新/指针旧；C 都新 | 指针是生效连接；A 变小声则标签只校验 |
| SS-T11 | LR 缺 FadeIn、normal 加 FadeIn | 用 #113780、#97061 加 FadeIn、#100637 删 FadeIn | 判缺省与 FadeIn 适用范围 |

## 10. 未知项（open_questions）

1. **Fade 的语义/单位**：FadeIn/FadeOut 是否就是“距离越远音量越低”的斜坡？FadeIn 是否专为 LR 层？插值曲线（线性/对数）？旧词表“毫米”与 Toolkit“native units，别假设米”冲突；测试 SS-T2/3。
2. **VolumeRef**：线性增益/感知刻度/dB？相对基准是什么？为何最大 1.0；缺属性时默认是 1.0、0、还是静音（只有 2 个孤儿缺，无正常样本）；SS-T1/9。
3. **Pitch / RandomPitch**：Pitch 的单位（倍率/半音/百分比）与范围；RandomPitch=0.25 是 ±0.25、0.75–1.25、±25% 还是别的；两者如何组合；SS-T6。
4. **Looping=1 的含义**：bool 开、循环次数（1 次）还是枚举默认？`UseLoopMarker=True` 在单发枪/命中声上是否真的没作用？烟雾循环是否就靠文件 loop marker（`#108474` 无任何重复字段）？SS-T5。
5. **UseMicroCanon**：真实作用是什么？为何 25/25 全 True（含烟雾/命中）？关闭会改变近场/滤波/音量还是无效？SS-T8。
6. **Fader_Link**：全 NDF 只有 `Generated`；没有可解析的 fader 对象，只有 RTTI 的 `TSoundSettingsFader`。换其它字符串会发生什么？是否关联 RTTI 里有、NDF 里没有的 TSoundAndMusicVolumesDescriptor/TSoundServiceVolumesDescriptor？SS-T7。
7. **Identifier**：只是标签/校验还是运行期查表键？369/369 相等是强相关；只改字符串或只改指针未测。SS-T10 / SD-T2。
8. **缺省属性语义**：VolumeRef 不写 = 1.0/0/静音？FadeIn 不写 = 无淡入/默认全量？给 normal 加 FadeIn 有意义吗？SS-T9/11。
9. **#113780 异常**：它是最接近“LR 但无 FadeIn”的样本（FadeOut 与 #113779 相同，50000–100000）。是遗漏/复制还是 LR 允许无淡入？它的 9 个 descriptor 实际听感如何？SS-T11。
10. **4 个孤儿的来历**：#113846/#113847 几乎是 #94147/#94148 的克隆且缺 VolumeRef；#113844/#113845 是 40000–50000/50000–100000 的 Impact 风距离。是为未发布/被禁用武器、编辑器残留还是会有动态按名加载？为何 label 在任何 descriptor 字符串里都 0 次出现？
11. **normal↔LR 不是一一配对**：TSoundHappening 链上有 18 个不同配对（#94147 可搭 #94148/#100637；#102844 可搭 #102846/#102924/#103440）。`_LR` 后缀是否只是命名约定、无运行期意义？同一 settings 在不同 TSH/单位中是否完全等价（共享缓存/随机音高状态是否互相影响）？
12. **top-level 的意义**：25/25 都是顶层、没有名称；移除 TOPO/索引或改为嵌套会怎样？为何 TSoundSettings 25/25 top-level，而 TSoundStream 只有 1/5,938？是否为了全局加载/注册表？
13. **优先级/遮挡/Doppler/并发上限/2D 回退**：这些完全不在本类；NDF 375 类里没有 TSoundAndMusicVolumesDescriptor/TSoundServiceVolumesDescriptor 等对象（只有 RTTI 类名），那它们在哪里配置？没有本类字段可调。
14. **Use_3D=False 的 2D 具体表现**：不定位、不衰减、恒定音量？原版 0 样本。SS-T4。
15. **Fade 阈值边界形态**：Min=Max（硬切）、倒置、0、负数是否被加载器拒绝/夹紧/无声？原版 25/25 都是合法顺序。未测。
16. **float32 精度**：原版 VolumeRef 0.7/0.3 读回 `0.699999988`/`0.3000000119`；WSD/编辑器写 0.7 是否等价、读取/写回是否保持 32-bit；距离 >65535 确认是 Float32 没问题。
17. **UseSpecialLoop 与本类的交互**：TSoundDescriptor 的 119 个 `UseSpecialLoop=True` 中 112 个带 settings；T-34 主炮不设、12.7mm 设 True，但两者 UseLoopMarker/Looping 都是 True/1。二者是否有组合效果未测。

## 11. 来源

* [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案字段标准）、§3（子 Agent 只读范围）
* [data/reports/schema_reference.json](../../../data/reports/schema_reference.json) — `TSoundSettings` 条目（L20366 起）：objects=25；13 props；fill/used/samples 与复算核对
* `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65…9dc2c8`；126,019 对象 / 375 类）+ [core/ndf.py](../../../core/ndf.py)；`%TEMP%/tsoundsettings_deep/` 只读脚本
* [TSoundDescriptor.json](../../../data/modules/deep/TSoundDescriptor.json) / [TSoundDescriptor.md](TSoundDescriptor.md) §2.3（L118–158）：25 个 settings 全表、369 条入边、369/369 label、373 条开火 descriptor 中 4 条无 settings、UseSpecialLoop 119
* [TSoundStream.json](../../../data/modules/deep/TSoundStream.json) / [TSoundStream.md](TSoundStream.md)：`TSoundDescriptor.TheSoundStream → TSoundStream.FileName → .ess` 三层与 T-34 路径
* [TSoundHappening.json](../../../data/modules/deep/TSoundHappening.json) / [TSoundHappening.md](TSoundHappening.md)：TSH #81412/#81185/#108474；`InfiniteLoop`/`RepetitionPeriod`/`RepetitionCount`；225 实例
* [TSoundDescriptorList.json](../../../data/modules/deep/TSoundDescriptorList.json) / [TSoundDescriptorList.md](TSoundDescriptorList.md)：Items 196 引用 → 160 descriptor；65 个列表
* [docs/NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.1–3.3 L140–195（TSoundDescriptor→TSoundStream→.ess 与加声音 4 步；**没有 TSoundSettings 专节**）
* [docs/UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L276（TSoundDescriptor 行）、L365（TSoundSettings 行：25 实例 13 属性，表里只列 6 个字段名）
* [docs/modules/03-visual.md](../03-visual.md) L259–274（旧浅层只在 TSoundHappening/TSoundDescriptor 提 `SoundSettingsForLoading`，无 TSoundSettings 专节）
* [archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md](<../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md>) L45–55（3D/Loop/Micro、Fade native units、Pitch/Reference volume/Random pitch variation、numeric Looping 无确认解释）
* [archive/shelved/docs/FIELD_GLOSSARY.md](../../../archive/shelved/docs/FIELD_GLOSSARY.md) L365–386（旧中文词表；本档 §7 标出其错误，只作历史参考）
* [archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd](<../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd>) L423–500（社区 WSD：TSoundSettings toplevel，13 字段，&object_82 被 5 个 LR descriptor 共用）
* [archive/shelved/reverse_engineering/re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L2135–2138、L2145–2148、L2168、L2180、L2212–2221、L2242、L2249（TSoundSettings / TSoundSettingsFader 运行期类型；无 NDF 实例）
* [docs/modules/00-overview.md](../00-overview.md) §3–§5（共享是常态、改前克隆、数据口径）
* web_search（`TSoundSettings` / `SoundSettingsForLoading` / `UseLoopMarker` / `UseMicroCanon` / `RandomPitch` + `VolumeRef` / `Fader_Link`）未找到除 WGRD Mod Toolkit 仓库内文档外的可信公开资料；关键词多返回通用音频文档，未作为语义依据。
