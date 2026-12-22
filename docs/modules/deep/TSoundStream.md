# TSoundStream — 声音流（逻辑音频资源指针）

> **状态**：`needs_test` · **置信度**：结构/字段/计数/引用/路径 `确定`；运行期语义未测
> **档案**：[TSoundStream.json](../../../data/modules/deep/TSoundStream.json) · 2026-12-21 · `deep-soundstream`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类）全库只读复算；schema 取自 [schema_reference.json](../../../data/reports/schema_reference.json)；资源存在性核对 [vfs_index.json](../../../data/reports/vfs_index.json)。本轮不启动游戏，所有 `tests` 为 `not_run`。

## 0. 一句话

**TSoundStream 是 NDF 声音链最底层的“音频资源引用”：只有一个 `FileName`（TableStringFile，逻辑路径 `GameData:/Assets/Sons/...`）。5,938 个实例对应 5,938 个互异的 `FileName`（`.ogg` 5,465 / `.wav` 234 / `.ol` 239），全部恰好被 `TSoundDescriptor.TheSoundStream` 引用（6,117 条 / 6,117 个 descriptor）；它自己不含触发、音量、距离、循环或任何设置字段。**

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **5,938**（`schema_reference.objects=5938`；对象 id **685–113861**；类 id 32） |
| 类规模排名 | 375 类中**第 6**（前面是 15,909 / 10,918 / 10,871 / 6,580 / 6,117 的 5 个类） |
| 声明属性 / 实际 prop | **1 / 1**（`FileName`，prop id **177**，类型 `TableStringFile`；无未知 prop） |
| 填充 | `FileName` **5,938 / 5,938 (100%)**；5,938 个不同字符串表下标 → 5,938 个不同值 |
| 顶层 / 嵌套 | **1 / 5,937**（唯一 top-level 是 #103337 = `SFX_Tir_Rocket.wav`） |
| 入边 | **6,117** 条，全部来自 `TSoundDescriptor.TheSoundStream`；**6,117 个 owner / 5,938 个目标**；其他 owner 类 **0** |
| 共享 | 1 个 descriptor = 5,807；2 = 104；3 = 11；4 = 11；5 = 5（**131 个共享 stream、多 179 条边**） |
| 孤儿 stream | **0**（5,938 个全部被引用） |
| 后缀（唯一 stream） | `.ogg` **5,465** / `.wav` **234** / `.ol` **239** |
| 目录 | **11 个**；最大 `Generated/Acknows` 5,703（占 96.0%） |
| 包内 `.ess` | 被引用 **6,416** 个（5,699 直接 + 239×3 语言）全部存在；索引共 6,476 个，剩 **60** 个不被任何 TSoundStream 引用 |
| T-34-85M 可达 | **8 个** TSoundStream（主炮 2、12.7mm 2、烟雾 2、运动 2） |

## 1. 它做什么、在声音管线中的位置

```text
上层：TSoundHappening / TAcknowUnitDescriptor.FXName / TSoundDescriptorList / …
        └→ TSoundDescriptor                     （用哪条“设置”：Settings_Identifier、UseSpecialLoop）
                 ├─ SoundSettingsForLoading → TSoundSettings   （3D、FadeIn/Out、VolumeRef、Pitch、…）
                 └─ TheSoundStream → TSoundStream  【本类】    （只用哪个资源）
                          └─ FileName : TableStringFile       （唯一字段；5,938 个值互异）
                                  ↓ 逻辑名，不是对象引用
                     allplatforms/sound/assets/sons/…ess       （真实音频；.ol 还要 fr/ger/us 三份）
```

* TSoundStream 是**纯叶子数据对象**：唯一字段是字符串表里的一个资源名，没有 ObjectReference / TRAN / 列表出边，**不引用** TSoundDescriptor、TSoundSettings、TSoundHappening 或 TSoundDescriptorList。
* 它不声明/不存储**何时播、是否连发、概率、音量、3D、淡入淡出、音高、循环、优先级**——这些在 [TSoundDescriptor](TSoundDescriptor.md) 的 `SoundSettingsForLoading → TSoundSettings`、`UseSpecialLoop` 或上层 happening 里。
* 全库入边只有 `TSoundDescriptor.TheSoundStream`：6,117 条来自 6,117 个不同 descriptor，目标是 5,938 个不同 TSoundStream（0 孤儿）。一个 stream 被 2–5 个 descriptor 用是常态之一（131 个）。
* 运行期旁证：RTTI 有 `TSoundStream`、`TEssSoundStream`、`TAsyncFileOpSoundStreamJob/Manager`、`TRemapSoundFile`、`TSoundStreamManager`、`TSoundStreamIdManager` 等类型（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L2149–2202、L2226、L2236–2239），说明引擎确实有音频资源/流式加载层；NDF 里没有 `TSoundStreamManager` 类或隐藏字段，不能只靠 RTTI 断定扩展名选择 codec、缓存键或语言回退规则。
* 5,938 个对象里没有 `ClassNameForDebug` / `_ShortDatabaseName`（实际 prop 只有 `FileName`）——**不能按名字检索**，只能按 id 或从 descriptor/owner 链进入。

## 2. 唯一声明属性：`FileName`

| 属性 (prop id) | 类型 | 填充 | 含义与改法（摘要） |
|---|---|---:|---|
| `FileName` (177) | `TableStringFile` (0x1C；4 字节字符串表下标) | **5,938 (100%)** | 唯一字段。值是逻辑音频名 `GameData:/Assets/Sons/...`，不是 ObjectReference；文本/WSD 形态为 `t1c = w'…'`。**换音频就是换这个字符串**（克隆 stream 后）。 |

**没有其它属性**：NDF 声明层只有 1 个 prop（id 177）；5,938 个实例实际也只出现 id 177，类型全是 `TableStringFile`；0 未知 prop、0 类名/调试名字段。

### 2.1 `FileName` 的值分布

* **5,938 个不同 `FileName`**（5,938 个不同字符串表下标；大小写不敏感也仍 5,938 个）；**basename 也 5,938 个互异**（0 个重复；大小写不敏感、去掉扩展名后也互异）。
* 全部以 `GameData:/Assets/Sons/` 开头；正斜杠；纯 ASCII、无空格；路径长 **46–113** 字符。无空值、无反斜杠、无其它根目录。
* 扩展名（唯一 stream）：**`.ogg` 5,465 / `.wav` 234 / `.ol` 239**。按 descriptor 链接计：`.ogg` 5,465 / `.wav` 413 / `.ol` 239（多出的 179 条链接就是共享的 wav）。
* 85 个文件的 stem 以 `_LR` 结尾，**全是 `.wav`**：Bullet 43 / Bushmaster 30 / Canon 11 / Smoke 1（不要拿文件名判 LR，见 §6）。

**11 个目录**（唯一 stream / descriptor 链接）：

| 目录 | 唯一 stream | descriptor 链接 | 构成 |
|---|---:|---:|---|
| `GameData:/Assets/Sons/Generated/Acknows` | 5,703 | 5,703 | `.ogg` 5,464 + `.ol` 239 |
| `…/SFX_Wargame/Bullet` | 89 | 147 | 全 `.wav` |
| `…/SFX_Wargame/Bushmaster` | 58 | 101 | 全 `.wav` |
| `…/SFX_Wargame/Canon` | 45 | 108 | 全 `.wav` |
| `…/SFX_Deplacement` | 21 | 23 | 全 `.wav` |
| `…/SFX_Moteur` | 7 | 7 | 全 `.wav` |
| `…/Acknows/Alarms` | 5 | 5 | 全 `.wav` |
| `…/SFX_Wargame/Missile` | 4 | 12 | 全 `.wav` |
| `…/SFX_Wargame/Smoke` | 4 | 6 | 全 `.wav` |
| `…/Generated/Dialogues` | 1 | 1 | `.ogg`（1 个孤儿对白） |
| `…/SFX_Wargame/LanceFlammes` | 1 | 4 | `.wav` |
| **合计** | **5,938** | **6,117** | |

* `.ogg` = 5,464 个单位语音（`GENERATED_ACKNOW_UNIT`）+ 1 个对白；`.ol` = 239 个 HQ 语音（`GENERATED_ACKNOW_HQ`，全部在 `Generated/Acknows`）；`.wav` = 234 个开火/命中/运动/HUD/连续命中及 8 个 motor 孤儿文件。
* 例子：#12972 = `GameData:/Assets/Sons/Generated/Acknows/TankSelect1_US.ogg`（descriptor #7508）；#685 = `…/Generated/Acknows/HQ_Score_VictoryCondition_VictoireMineure_1.ol`；#103182 = `…/SFX_Wargame/Canon/SFX_Tir_Canon_85.wav`；#102845 = `…/SFX_Wargame/Bullet/SFX_Tir_127_Auto_550_LR.wav`。

### 2.2 逻辑名 → 包内 `.ess`

```text
GameData:/Assets/Sons/<rel>.ogg 或 .wav
  → allplatforms/sound/assets/sons/<rel>.ess            （包内路径小写）

GameData:/Assets/Sons/Generated/Acknows/HQ_Score_VictoryCondition_VictoireMineure_1.ol
  → allplatforms/sound/assets/sons/generated/acknows/{fr,ger,us}/hq_score_victorycondition_victoiremineure_1.ess
```

* 用 `vfs_index.json` 复核：**5,699 / 5,699** 个 `.ogg/.wav` stream 的 `.ess` 命中；**239 个 `.ol` × fr/ger/us = 717 / 717** 命中；共 **6,416** 个不同 `.ess` 被引用；索引共 6,476 个 `.ess`，剩 **60** 个不被任何 TSoundStream 引用。无缺失。
* 6,416 个被引用 `.ess` 的大小 1,948–232,052 B，总 292,688,249 B（vfs 索引里的 size）。
* 60 个未引用 `.ess`：perpetualmusic 19、hud 2、ingame 2、outgame 2、sfx_env 1、sfx_wargame bullet 13 / canon 13 / dest 6 / env 1 / missile 1；没有一条 ack/dialogue。它们是音乐/菜单/胜负/环境/一些 SFX 风格文件（如 `sfx_tir_bullet_2_instant_01.ess`、`sfx_preimpact_he_01.ess`、`sfx_dest_1.ess`），由谁加载未追查。
* 全库以 `GameData:/Assets/Sons/` 开头的字符串**只有 TSoundStream 持有**（5,938 个不同字符串，5,938 条）——上层对象里不会再有第二份可改的路径副本。
* `.ess` 是实际包内格式（专有编码，不是浏览器能播的 WAV/OGG；见 [ESS_AUDIO_RESEARCH.md](../../../archive/shelved/docs/ESS_AUDIO_RESEARCH.md)）。`.ol` 是本地化逻辑名，不是“包的实存文件名”。

### 2.3 ⚠ `schema_reference` 的样例 `102/103/104` 是下标，不是文件名

[schema_reference.json](../../../data/reports/schema_reference.json) 的 TSoundStream 条目：

```json
"FileName": {"type": "TableStringFile", "used": 5938, "total": 5938, "fill": 1.0,
             "samples": ["102", "103", "104"]}
```

这三个 “samples” 是 `val.value` 原样（字符串表下标），**不是**三个文件名。`n.strings[102/103/104]` 才是：

```text
#685 → GameData:/Assets/Sons/Generated/Acknows/HQ_Score_VictoryCondition_VictoireMineure_1.ol
#686 → …/HQ_Score_VictoryCondition_VictoireMajeure_1.ol
#687 → …/HQ_Score_VictoryCondition_VictoireTotale_1.ol
```

自动读 schema_reference 时必须先按本库字符串表解析；不要把这些数字当路径（`value_desc` 对 TableStringFile 直接 `str(val.value)`）。

## 3. 引用、共享、孤儿

### 3.1 入边全量（递归扫 126,019 个对象的所有 prop）

| Owner.字段 | 边 | 不同 owner | 不同目标 |
|---|---:|---:|---:|
| `TSoundDescriptor.TheSoundStream` | **6,117** | **6,117** | **5,938** |
| 其它任何类 / 字段 / 列表 / TRAN | **0** | 0 | 0 |

* 6,117 个引用元组的 class id 全部 = 32（TSoundStream）；6117 = 5938 + 179 条额外共享链接。
* **0 个 TSoundStream 零入边**。TSoundHappening、TAcknowUnitDescriptor、TSoundDescriptorList、TSoundSettings、THudSoundDescriptor 等**都不直接**引用 TSoundStream；到它们要经 TSoundDescriptor。
* 上游（定位链）：`TSoundDescriptor.TheSoundStream ← TSoundDescriptor ← TSoundDescriptorList.Items / TSoundHappening.SoundDesc·SoundDescLR·SoundDescList·SoundDescLRList / TAcknowUnitDescriptor.FXName / TAcknowHQIntelDescriptor.FXName / TCosmeticMovementSoundOperatorDesc.RunSound·IdleAndStopSound / THudSoundDescriptor.SoundDescriptor / TContinuousSoundImpactHappening 的 4 个字段`。全库 TSoundDescriptor 入边 7,397 条见 [TSoundDescriptor.json](../../../data/modules/deep/TSoundDescriptor.json)。

### 3.2 共享分布

| 每个 stream 被几个 descriptor 用 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| stream 个数 | **5,807** | **104** | **11** | **11** | **5** |

* **131 个共享 stream，多 179 条链接**。
* 被 **5** 个用：#102845（`SFX_Tir_127_Auto_550_LR.wav`）、#113808–#113811（4 个 `SFX_Impact_Ground_CanonAP_4/5_0x.wav`）。
* 被 **4** 个用：#102908、#103337、#103437、#103548、#103992、#104539、#106777、#113758、#113761、#113806、#113807（共 11 个）。
* 被 **3** 个用：含 #18459、#94146、#94333、#102921 等 11 个。
* 全部 **131 个共享 stream 都是非应答 `.wav`**。5,464 个 ack_unit（`.ogg`）与 239 个 ack_hq（`.ol`）的 stream **全部 1:1**，0 共享。
* 共享不是“同音频同设置”：131 个里有 **126 个**被至少两种 `TSoundSettings` 的 descriptor 共用（仅 5 个全同 settings）；**51** 个的 descriptor `Settings_Identifier` 全带 `_LR`、**50** 个全不带、**30** 个 `_LR`/非 `_LR` 混用；**13** 个同时被 `UseSpecialLoop=True` 与未写该字段的 descriptor 引用。TSoundStream 本身没有这些设置——它是一个被复用的资源指针。
* 被 settings-bearing descriptor 引用的 stream **196 个**；被带 `UseSpecialLoop` 的 descriptor 引用的 stream **75 个**（对应 369 / 119 条 descriptor；同一 stream 可计多个）。

### 3.3 按 stream 汇总用途（引用它的 descriptor 的 owner 类别并集）

| stream 级类别 | stream 数 | 后缀 |
|---|---:|---|
| 仅单位应答 `ack_unit` | 5,464 | 全 `.ogg` |
| 仅 HQ 应答 `ack_hq` | 239 | 全 `.ol` |
| 仅开火 `firing` | 197 | 全 `.wav` |
| 仅运动 `movement` | 20 | 全 `.wav` |
| 仅 HUD `hud` | 5 | 全 `.wav` |
| 仅连续命中 `continuous` | 3 | 全 `.wav` |
| **连续命中 + 开火共用** | **1** | `.wav`；#113651 `SFX_Impact_Ground_Bullet_1_01.wav`（descriptor #113628 + #113750） |
| 仅被 0 入边 TSoundDescriptor 引用（`orphan descriptor`） | 9 | 1 个 `.ogg` 对白 + 8 个 `.wav` motor |
| **合计** | **5,938** | |

* **类别不是 stream 的固有属性**：#113651 同时服务连续命中与开火两种 descriptor，说明“开火 stream 集合”与“连续命中 stream 集合”有且仅有这 1 个交集；任何按描述符 bucket 分流的统计要留意共享。
* 9 个“仅孤儿 descriptor” 的 descriptor 是 TSoundDescriptor 深档里的 9 个零入边消息（1 dialogue + 8 motor）；**stream 本身都仍被这个 descriptor 引用**，不是零入边 stream。

### 3.4 孤儿 / 未引用资源

* **没有零入边 TSoundStream**（5,938/5,938 都被至少一条 TSoundDescriptor 引用）。
* 包内有 **60 个 `.ess` 不被任何 TSoundStream 引用**（分解见 §2.2）：音乐 19、UI/胜负 6、环境 1、SFX 34。它们可能由别的系统按文件名/音乐配置/UI 资源加载（本档未追查），不能当作 TSoundStream 的空洞证据，也不要以为可以直接拿未引用的 `.ess` 当已有 stream（需要新建 TSoundStream + descriptor）。
* 反向：唯一 top-level 的 TSoundStream 是 **#103337**（`SFX_Tir_Rocket.wav`，descriptor #94642/#94643/#100132/#100133 共用；前两条无 SoundSettingsForLoading）；另外 5,937 个全是嵌套对象。**按 top_objects 枚举只会拿到 1 条**。

## 4. T-34-85M 样本：8 个可达 TSoundStream

链：`Unit_T34_85M #19914 → ApparenceModel #28611 → Depiction #41578 → DepictionTemplate #53658`。T-34 单位链上可达 3 个 TSoundHappening：#81412 主炮、#81185 12.7mm 在 #53658.Actions 的 composite 里；#108474 烟雾声走 DeathExplosionAmmo 烟模板 #102855 的 `fx_smoke_sound`，不在 #53658.Actions。4 对 TSoundDescriptor（8 个 descriptor）各指向一个 stream：

| 用途 | TSoundDescriptor | TSoundStream | FileName | descriptor 共用数（含自己） |
|---|---|---|---|---:|
| 主炮普通 | #94350 | **#103182** | `GameData:/Assets/Sons/SFX_Wargame/Canon/SFX_Tir_Canon_85.wav` | **2**（94350, 94923） |
| 主炮 LR | #94351 | **#103183** | `…/SFX_Wargame/Canon/SFX_Tir_Canon_85_LR.wav` | **2**（94351, 94837） |
| 12.7mm 普通 | #94122 | **#102843** | `…/SFX_Wargame/Bullet/SFX_Tir_127_Auto_550.wav` | **2**（94122, 94802） |
| 12.7mm LR | #94123 | **#102845** | `…/SFX_Wargame/Bullet/SFX_Tir_127_Auto_550_LR.wav` | **5**（94123, 94803, 94841, 99982, 100348） |
| 烟雾普通 | #111218 | **#111896** | `…/SFX_Wargame/Smoke/SFX_Looping_Smoke.wav` | 1 |
| 烟雾 LR | #111219 | **#111898** | `…/SFX_Wargame/Smoke/SFX_Looping_Smoke_LR.wav` | 1 |
| 运动 run | #18460 | **#18461** | `…/SFX_Deplacement/vehicle_loop_move_medium_track.wav` | 1 |
| 运动 idle/stop | #18462 | **#18459** | `…/SFX_Deplacement/engine_shutdown_0.wav` | **3**（18458, 18462, 18465） |

* 主炮链：`#53658.Actions['weapon_effet_tag1','tir','1'] → #59858 → [1] #81412 → SoundDesc #94350 / SoundDescLR #94351`。12.7mm：`Actions['weapon_effet_tag3','tir_c','1'] → #59002 → [1] #81185 → #94122/#94123`。烟雾：`DeathExplosionAmmo` 经 #20901→#34434→#47339→#59029→#81208→#94139→#102855→`Actions['fx_smoke_sound']`→#108474→#111218/#111219。运动：#18460/#18462 是 `TCosmeticMovementSoundOperatorDesc` 的 RunSound/IdleAndStopSound（无 SoundSettingsForLoading）。
* **5 / 8 个 T-34 stream 不是 T-34 独占**：103182、103183、102843、102845、18459；只有 111896、111898、18461 是 1:1。改前必须克隆。
* 8 个路径对应的 `.ess` 全部在 vfs_index 命中：如 #103182 → `allplatforms\sound\assets\sons\sfx_wargame\canon\sfx_tir_canon_85.ess`（49,302 B）；#102845 → `…\bullet\sfx_tir_127_auto_550_lr.ess`（22,659 B）；#18459 → `…\sfx_deplacement\engine_shutdown_0.ess`（40,580 B）。
* 共享细节：#102845 的 5 个 descriptor settings 是 #102846 / #102924 / #103440 / #102846 / #103440，`UseSpecialLoop` 为 True/False/True/False/False；#102843 的 #94122（UseSpecialLoop True）与 #94802（未写）同 settings #102844；#18459 的 3 个 descriptor 是 `MOTOR_CHAR_LEGER/MOYEN/LOURD_IDDLE`（轻/中/重怠速），**不是 T-34 专用**。

## 5. 怎么用 / 怎么改

### 5.1 找到目标

1. 从 `TSoundDescriptor.TheSoundStream` 取 stream id（例：T-34 主炮 `#94350 → #103182`），再看它的 `FileName`。
2. 反向定位：`TSoundDescriptorList.Items` / `TSoundHappening.SoundDesc·SoundDescLR·SoundDescList·SoundDescLRList` / `TAcknowUnitDescriptor.FXName` / `TAcknowHQIntelDescriptor.FXName` / `TCosmeticMovementSoundOperatorDesc.RunSound·IdleAndStopSound` / `THudSoundDescriptor.SoundDescriptor` / `TContinuousSoundImpactHappening` 的 4 个字段 → `TSoundDescriptor` → `TheSoundStream` → `TSoundStream`。
3. TSoundStream 没有调试名；不要按名字搜。按 id 或从上层链进入（T-34 的 4 条链见 §4）。

### 5.2 只换音频（推荐：整链克隆）

以 T-34 主炮为例：克隆 `TSoundHappening #81412 → tsh2`、`TSoundDescriptor #94350 → sd2`、`TSoundStream #103182 → st2`；只改 `st2.FileName = "GameData:/Assets/Sons/SFX_Wargame/Canon/SFX_Tir_Canon_120.wav"`；让 `sd2.TheSoundStream = st2`、`tsh2.SoundDesc = sd2`；把 `tsh2` 填进克隆的 `#59858.SubHappenings[1]`，再把克隆 composite 填回克隆 `#53658` 的 `['weapon_effet_tag1','tir','1']`。原 descriptor 的 `SoundSettingsForLoading`（#97061）与 `Settings_Identifier` 保持不动——它们不属于 TSoundStream，保留即可保留原音量/衰减。LR 侧同理（#94351→#103183 或另选 `_LR` 路径）。

**必须克隆的原因**：#103182 还被 #94923 用；#103183 还被 #94837 用；#102843 还被 #94802 用；#102845 被 5 个 descriptor 用；#18459 被 3 个用；descriptor/composite 也都共享（见 [TSoundDescriptor.md](TSoundDescriptor.md) / [TSoundHappening.md](TSoundHappening.md)）。只克隆 stream 而没克隆 descriptor 仍会改到别人。

### 5.3 复用现成音频（不建新资源）

克隆 descriptor 后，直接把它 `TheSoundStream` 指向已有的 stream（例：#102908 = `SFX_Tir_Canon_120.wav`，4 个 descriptor 共用）。不用新建 TSoundStream，也不用新 `.ess`；但音频数据仍共享。

### 5.4 新建声音（`.ogg/.wav`）

1. 把实际音频放进包的正确位置：`allplatforms/sound/assets/sons/<rel>.ess`（小写；本库现有 5,699 个）。`.ess` 是 Eugen 专有格式（当前仓库没有可靠的编码器链，[ESS_AUDIO_RESEARCH.md](../../../archive/shelved/docs/ESS_AUDIO_RESEARCH.md)）。
2. 新建 `TSoundStream`：`FileName` 写 `GameData:/Assets/Sons/<rel>.wav`（或 `.ogg`）——**写逻辑名，不要写 `.ess`**。
3. 新建 `TSoundDescriptor`：填 `Settings_Identifier`，`TheSoundStream → 新 stream`，按需另挂 `SoundSettingsForLoading → TSoundSettings`。
4. 接到 owner（`TSoundHappening.SoundDesc`、`TAcknowUnitDescriptor.FXName` 等；触发键见 [TSoundHappening.md](TSoundHappening.md) / [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.3）。
5. **WGRD Mod Toolkit 的 Add sound 只是从现有 sound library 选条目，不是文件导入器**；Change sound 是改音频同时保留 playback settings（[weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md) L28–55）。

### 5.5 `.ol` 本地化声音

`.ol` 全部 239 个在 `Generated/Acknows`，1:1 对应 239 个 `GENERATED_ACKNOW_HQ`。**每个 `.ol` 逻辑名要求三份 `.ess`**：

```text
allplatforms/sound/assets/sons/generated/acknows/{fr,ger,us}/<同 stem>.ess
```

原版 239×3 全存在；选择哪种语言、缺一份如何回退未测（TS-T4）。要新增 `.ol`，三语文件都要备好；不要把这套当 `.ogg/.wav` 普通路径。

### 5.6 改完检查

* 所有 `TSoundDescriptor.TheSoundStream` 解析到预期 TSoundStream；新 `FileName` 与其 `.ess` 映射一致（用 `vfs_index.json` 的 lower-case 键核对）。
* 没有改到共享 stream（查每个 stream 的 descriptor 数；原版 131 个被 2–5 个用）。
* 原版参照链仍读到原 `FileName`；克隆链的 descriptor 仍指向克隆的 stream。
* 若改 settings/settings_identifier，按 [TSoundDescriptor.md](TSoundDescriptor.md) 的校验；TSoundStream 本身没有 settings。
* 运行时验证：TS-T1…TS-T8（§7）。

## 6. 坑

1. **这里没有音量/衰减/循环/3D/触发**。只有一个 `FileName`；别在 TSoundStream 找调音参数。那些在 `TSoundSettings` / `TSoundDescriptor` / `TSoundHappening`。
2. **逻辑名不是物理文件**：`.ogg/.wav` → `allplatforms/sound/assets/sons/<rel>.ess`，`.ol` → `<目录>/{fr,ger,us}/<stem>.ess`。写 `.ess` 物理路径、反斜杠、别的根目录在原版 0 例（未测）。
3. **`.ol` 不是普通文件**：239 个全是 HQ 应答；每个要 fr/ger/us 三份 `.ess`；包内路径/文件名变全小写。
4. **`schema_reference` 的 `samples` 是字符串表下标**（`102/103/104`），不是路径；解析后才是 #685–#687 的 HQ `.ol` 文件名。
5. **共享很多，改前克隆**：131 个 stream 被 2–5 个 descriptor 用；Top #102845、#113808–#113811 各 5；#102908/#103337/#103437/#103548/#103992/#104539/#106777/#113758/#113761/#113806/#113807 各 4。
6. **T-34 的 stream 也不独占**：#103182/#103183/#102843 各 2 个 descriptor、#102845 5 个、#18459 3 个；8 个里 5 个共享。只克隆 TSoundStream 也不够，descriptor/上层也共享。
7. **原版 5,938 个 FileName 全互异**（basename 也全互异）。克隆 stream 不改 FileName = 同一音频；要新声音必须换路径并备 `.ess`。原版没有重复 FileName 不能证明引擎要求全局唯一（TS-T7 未跑）。
8. **别用扩展名或 `_LR` 文件名推断声道/编码**：只有 85 个文件名以 `_LR` 结尾；TSoundDescriptor 深档里 24 个 LR descriptor 的文件名没有 `_LR`；30 个共享 stream 同时被 `_LR` 与非 `_LR` ident 的 descriptor 用。映射后全是 `.ess`。
9. **stream 级别用途有交集**：#113651（`SFX_Impact_Ground_Bullet_1_01.wav`）同时被连续命中 #113628 与开火 #113750 用；不要假设“开火 stream 集合”与“连续命中集合”互斥。
10. **应答 stream 全是 1:1**：5,464 ack_unit + 239 ack_hq 无共享；131 个共享全在非应答 `.wav`。要测共享语义别拿 ack stream。
11. **只有 1 个 top-level（#103337）**，其余 5,937 个嵌套；按 top_objects 枚举会漏 5,937 个。**没有 ClassNameForDebug/_ShortDatabaseName**，不能按名搜。
12. **没有孤儿 TSoundStream，但有 60 个未引用 `.ess`**（音乐 19、UI/胜负 6、环境 1、SFX 34）。它们归谁加载未知；不能当“已有 stream”用，也不能当“可以删”的证据。
13. **别把 `.ol` 和 `.ogg` 的 5,465/239 混起来**：.ogg 是 5,464 单位语音 + 1 对白；.ol 全是 HQ；.wav 是 234 个特效/运动等。原版分布与用途强相关，但不是类别必填规则。
14. **路径大小写**：原 NDF 混合大小写（`SFX_Tir_Canon_85.wav`），VFS 键全小写；按 lower-case 比对，不要误判缺失。
15. **SD44 手册的 `GameData/Assets/SoundModding/` 相对路径是 Steel Division: Normandy 44 的流程**（搜索摘要），WGRD 原版 0 个相对路径/0 个该目录；不要直接照搬，先跑 TS-T6。
16. **RTTI 里的 `TSoundStream/TEssSoundStream` 是运行期类型**，不是 NDF 字段，也不能凭它确定扩展名分派/缓存/回退规则（未反编译）。

## 7. 实验规格（全部 `not_run`）

> 本子 Agent 不启动游戏；下列是给 lead 统一测试通道的规格。详细步骤与预期在 [TSoundStream.json](../../../data/modules/deep/TSoundStream.json) 的 `tests`。

| id | 问题 | 一句话做法 |
|---|---|---|
| **TS-T1** | `FileName` 是否是换音频的唯一入口？ | 克隆 T-34 主炮链 #81412→#94350→#103182；只改 st2.FileName 为 `…/Canon/SFX_Tir_Canon_120.wav`（或指向现成 #102908）；开炮听近/远；对照原版仍 85mm。 |
| **TS-T2** | 共享 stream 的修改隔离 | 克隆 #102843→st2（或 #102845→st2），FileName 改 `SFX_Tir_127_YakB.wav`（或 `_LR.wav`），只接克隆 #94802→sd2；核对原 T-34 链 #94122 仍是 127 Auto 550。 |
| **TS-T3** | `.ogg/.ol` 后缀在运行期是否只逻辑名 | T-34 主炮克隆 descriptor 的 TheSoundStream 改指 #12972（.ogg）/ #685（.ol）；与 .wav 原链对比是否能播/报错。 |
| **TS-T4** | `.ol` 语言选择/回退 | 用 #685 的 .ol 接可触发 HQ 语音的克隆每条，切 fr/ger/us 触发；再临时移走一个语言 .ess 看静音/回退/报错。 |
| **TS-T5** | 缺 `.ess` 时行为 | 克隆 #103182→st2，FileName 改成不存在的 `…/TS_Not_Exist.wav`，接 T-34 主炮克隆开炮；观察静音/日志/回退/崩溃。 |
| **TS-T6** | FileName 的路径形态 | 克隆 #103182→st2，分别试相对路径 `SoundModding/TS_Test.wav`、换根 `GameData:/Assets/SoundModding/…`、反斜杠、直接 `.ess`；逐个开炮。 |
| **TS-T7** | 重复 FileName / 缓存键 | 克隆 #103182→st2 不改 FileName，再克隆 descriptor 指向它；看两对象同名路径是否都能播/被合并；再把 st2 改路径看是否解耦。 |
| **TS-T8** | 同 stream 不同 settings / UseSpecialLoop 的语义 | 用 #102845（5 个 descriptor 三种 settings、special 混合）或 #102843（#94122 special True / #94802 未写）：触发不同 descriptor，比较音量/尾音/连发循环是否按各 descriptor 生效。 |

## 8. 未知项

* **运行期映射**：FileName → 包内 `.ess` 的精确规则（是否把扩展名换成 `.ess`、大小写处理、路径 hash/查找、是否加载期校验存在）。静态映射 100% 已验，动态未测。
* **后缀的作用**：`.ogg/.wav/.ol` 是否区分 loader（SD44 报错日志有 `TOggSoundStream`，RTTI 有 `TEssSoundStream`，但 WGRD 没有反编译证据）；`.ol` 的语言顺序/回退、非 fr/ger/us 语言怎么走（TS-T3/T4）。
* **路径形态**：是否支持相对路径/换根/反斜杠/`.ess` 直写？SD44 手册的 `GameData/Assets/SoundModding/` 例子能否用于 WGRD（TS-T6）。
* **缺失资源**：无 `.ess`、空/错扩展名时静音还是报错/回退/崩溃（TS-T5）。
* **重复与缓存**：两个 TSoundStream 同 FileName 是否合法；缓存按对象 id 还是路径；同一 path 会不会被合并（TS-T7）。
* **共享 stream 的运行期状态**：131 个共享里 126 个的 descriptor 有不同 settings、13 个 mixed UseSpecialLoop——同一 stream 被不同 descriptor 用，播放参数是否仍各按 descriptor 生效、播放状态是否互相影响（TS-T8）；共享只是资源复用还是也共享解码/播放实例？
* **top-level 的含义**：只有 #103337 是 top-level，是加载顺序、常驻、导出方便还是工具遗留？对加载/热重载是否有影响未知。
* **131 个共享全为非应答**是原版设计还是打包/生成工具产物？5,703 个应答 stream 为什么全都 1:1（连 #8775 那种共用 descriptor 的应答，其 stream 仍只 1 个）未知。
* **60 个未引用 `.ess`** 由谁加载（音乐/UI/环境/34 个 SFX 风格文件）；能否被新 TSoundStream 复用、应写什么逻辑名未知。
* **隐藏运行期属性**：NDF 只显示 FileName；RTTI 的 `TProperty<H,TSoundStream>`、`TPropertyFastAndDumbReadWriteField<refptr<TSoundStream>>` 是 C++ 属性模板，不是 NDF 字段；是否有不落 NDF 的字段未知。
* **并发/重复触发**：同一 stream 同时被多个事件触发时是各自一份还是打断/共用播放实例。
* **大小写**：VFS 全小写、NDF 混合大小写；新文件必须匹配哪种拼写未知。
* **原版 RTTI `TSoundStream`（头文件注释里常是 Playground SDK 的流类）与 Eugen NDF `TSoundStream` 同名仅是线索**；本档只把 RTTI 当“有运行期流类”的弱证据，未反编译。

## 9. 证据与来源

### 9.1 全量复算证据（2026-12-21，只读）

* `data/ndf/everything.ndfbin`：1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类。TSoundStream **5,938**（=`schema_reference.objects`），375 类中排名 **6**；class_id **32**，id **685–113861**；top-level **1**（#103337），nested **5,937**。
* schema 声明**只有 1 个 prop**：id **177** `FileName`；5,938/5,938 实例实际都只有它，`type=0x1C TableStringFile`；无其它 prop、无 `ClassNameForDebug`。
* `schema_reference.json`：objects=5938；`FileName/TableStringFile/used 5938/total 5938/fill 1.0`；samples `["102","103","104"]` = 字符串表下标（#685–#687 的 `.ol` 值）。
* 值：**5,938 个不同字符串表下标 → 5,938 个不同 FileName**；大小写不敏感 5,938、basename/stem 也 5,938 个互异；长度 46–113；全部 `GameData:/Assets/Sons/` 前缀、正斜杠、ASCII、无空格；空值 0。
* 扩展：唯一 stream `.ogg 5,465 / .wav 234 / .ol 239`；按链接 `.ogg 5,465 / .wav 413 / .ol 239`。
* 目录（unique/links）：Generated/Acknows 5703/5703、Bullet 89/147、Bushmaster 58/101、Canon 45/108、SFX_Deplacement 21/23、SFX_Moteur 7/7、Acknows/Alarms 5/5、Missile 4/12、Smoke 4/6、Generated/Dialogues 1/1、LanceFlammes 1/4；11 个目录。
* 入边（对 126,019 对象的所有 prop 递归 ObjectReference/List/MapList/Map）：**6,117 条，全部 6,117 条都是 TSoundDescriptor.TheSoundStream**；6,117 个不同 descriptor、5,938 个目标；class id 全 32；0 其它 owner；**0 个零入边 TSoundStream**。
* 共享分布 `1:5807, 2:104, 3:11, 4:11, 5:5`；131 个共享、多 179 条边；top 见 §3.2。共享 stream 属性：5 个 settings 全同 / 126 个至少两种；ident all-_LR 51 / all-non-LR 50 / 混 30；mixed UseSpecialLoop 13。
* stream 级用途 union（按 descriptor 的 owner）：ack_unit 5,464 (`.ogg`)、ack_hq 239 (`.ol`)、firing only 197、movement only 20、hud only 5、continuous only 3、continuous+firing 1 (#113651)、orphan descriptor only 9（1 `.ogg` + 8 `.wav`）；合计 5,938。
* vfs_index：5,699/5,699 `.ogg/.wav` → `.ess`；239 个 `.ol` × fr/ger/us = 717/717；6,416 different `.ess` 被引用；索引总 6,476 个 `.ess`，60 个未被引用（perpetualmusic 19、hud 2、ingame 2、outgame 2、sfx_env 1、bullet 13、canon 13、dest 6、env 1、missile 1）；无缺失；大小 1,948–232,052 B，总 292,688,249 B。
* 全库 `GameData:/Assets/Sons/` 字符串共 5,938 个，**只被 TSoundStream 持有**（其它类 0 条）；没有第二份路径。
* 唯一 top-level #103337 = `SFX_Tir_Rocket.wav`，descriptor #94642/#94643/#100132/#100133；见 §3.4。
* T-34 8 个 stream：见 §4；#102845 的 5 descriptor、#18459 的 3 descriptor 的 settings/ident 见 §4；8 个 `.ess` 均在 vfs 命中。
* RTTI：`re_rtti.txt` L2149 TSoundStream、L2156 TEssSoundStream、L2158–2159 TAsyncFileOpSoundStreamJob/Manager、L2162 TRemapSoundFile、L2181 TSoundStreamIdManager、L2195 TSoundStreamManager、L2226 TProperty<H,TSoundStream>、L2236–2239 property traits。
* rd_mod WSD 实例：`ztz99a-toolkit-original.unit.wsd` L344/350（RunSound→TheSoundStream→TSoundStream FileName = `…/SFX_Deplacement/vehicle_loop_move_heavy_track.wav`；IdleAndStopSound→`engine_shutdown_0.wav`）；L429…L617 有更多同形 TSoundStream，全部只有 FileName。

### 9.2 仓库内/社区来源

* [docs/NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.1–3.3（L140–195）：TSoundDescriptor → TSoundStream → `.ess` 三层、5,699/239 映射、加声音 4 步。
* [docs/SCHEMA_AUDIT.md](../../SCHEMA_AUDIT.md) L206：TSoundStream 5938；扩展名 `{ol:239, ogg:5465, wav:234}`；`.ess` 覆盖 100%。[docs/UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L277：5938 / 1 prop / FileName。
* [TSoundDescriptor.json](../../../data/modules/deep/TSoundDescriptor.json) / [TSoundDescriptor.md](TSoundDescriptor.md) §2.2–§4：6,117 条 TheSoundStream、5,938 streams、6,416 `.ess`、共享/T-34 链；[TSoundHappening.json](../../../data/modules/deep/TSoundHappening.json) / [TSoundHappening.md](TSoundHappening.md)：198 个 TSH 下游 stream（全 `.wav`）、T-34 三链；[TCompositeHappening.md](TCompositeHappening.md) L125–148、L173。
* [WGRD Mod Toolkit weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md) L28–55：Add sound = 从已有 sound library 选（不是导入）；Change sound 保留 playback settings；Normal/Long-range 是独立 channel、可同/不同音频；Playback settings（Use_3D、UseLoopMarker、Looping、Fade、Pitch、VolumeRef）属 TSoundSettings。`parameters/effects.md` 与 `visuals.md` 已查无 TSoundStream。
* [FIELD_GLOSSARY.md](../../../archive/shelved/docs/FIELD_GLOSSARY.md) L103/L332/L374（FileName）、L381（TheSoundStream）；[ESS_AUDIO_RESEARCH.md](../../../archive/shelved/docs/ESS_AUDIO_RESEARCH.md)（.ess 专有格式/解码）；[DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) L31（`.ess`=音效）。
* [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L2149–2202、L2226、L2236–2239（运行期类型）。
* [ztz99a-toolkit-original.unit.wsd](../../../archive/research/rd_mod-src/development/archive/local-investigations/v1.1.0-dev.1/development/build/modeling/ztz99a/ztz99a-toolkit-original.unit.wsd) L344–352、L429…（WSD 的 `TSoundStream { FileName : t1c = w'…' }`）。

### 9.3 外部检索（web_search；未作为 WGRD 事实直接采信）

* **Eugen 官方《Steel Division: Normandy 44 Modding Manual》SOUND 段**（[PDF 原链接](https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf)，现 404，仅 Google 搜索摘要可见）：redirect 已有 sound 需把 `TSoundStream / Template_GlobalAcknow / Template_UnitAcknow / TemplateSoundDescriptor` 替换为 modded 版本，再把 FileName 设为相对 `GameData/Assets/SoundModding/` 的路径（例 `MG_shot.wav`）；支持 OGG/WAV；搜索摘要还出现 `TSoundStream -> SoundStreamModded`。**这是 SD44 的引擎/流程，不保证 WGRD；本档只作方法旁证（TS-T6）。**
* **Steam 社区 SD44 报错帖**（[链接](https://steamcommunity.com/app/572410/discussions/0/3163190952017298717/)）：加载音乐 mod 报 `TOggSoundStream.cpp(144)` 断言——说明 Eugen 引擎有按格式的 OGG stream 实现（旁证，不是 WGRD 数据）。
* **Zenhax「Wargame *.ess」帖**（[链接](https://www.aluigi.zenhax.com/viewtopic.php@t=988&start=20.html)，搜索摘要）：WGRD 的 weapon SFX 是 `.wav`、voices 是 `.ogg`；有 `.ess` 解码器、但缺可靠编码器。与本库 `.wav`=SFX、`.ogg`=语音的分布一致。
* 检索词：`"TSoundStream" Wargame Red Dragon`、`"SoundStreamModded"`、`"GameData:/Assets/Sons"`、`Wargame Red Dragon sound mod .ess .ogg`、`Eugen NDF TSoundStream FileName` 等。**没有找到 WGRD 的 TSoundStream 字段级社区文档**；WGRD Mod Toolkit 的 sound library UI 与 WSD 示例是仓库内最直接的可编辑证据。
