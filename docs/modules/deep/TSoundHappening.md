# TSoundHappening — 声音动作事件（Happening 叶子）

> **状态**：`needs_test` · **置信度**：结构/数据`确定`（全量复算）/ 运行期语义未测
> **档案**：[TSoundHappening.json](../../../data/modules/deep/TSoundHappening.json) · 2026-12-21 · `deep-soundhappening`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类）全库只读重算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。本轮未启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TSoundHappening 是 happening 家族里只负责“放声音”的叶子节点**：四个声道字段给普通/长距离两路单声音或随机声音集合（`SoundDesc`/`SoundDescLR` → `TSoundDescriptor`；`SoundDescList`/`SoundDescLRList` → `TSoundDescriptorList`），另有 `RepetitionPeriod`/`InfiniteLoop`/`RepetitionCount` 三个连发重复字段。它没有延迟、时长、条件、概率、权重字段。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **225**（`schema_reference.objects = 225`，数据 225；全部 top-level） |
| 声明属性 | **7 个**：SoundDesc(1076)、SoundDescLR(1077)、SoundDescLRList(1110)、SoundDescList(1186)、RepetitionPeriod(1240)、InfiniteLoop(1239)、RepetitionCount(1407) |
| 字段填充 | 187 / 157 / 63 / 36 / 26 / 18 / 8（按上列顺序；无其它隐藏字段，无 ClassNameForDebug） |
| 入边 | **2,418 条** / 1,316 个 owner：`TDepictionTemplate.Actions` 1,685 · `TCompositeHappening.SubHappenings` 673 · `TSelectHappening.SubHappenings` 60 |
| 被引用 | 214 / 225；**11 个 0 入边孤儿** |
| 直接下游 | 373 个 `TSoundDescriptor`、65 个 `TSoundDescriptorList`、198 个 `TSoundStream`、21 个 `TSoundSettings` |
| T-34 | **3 个** TSoundHappening：`#81412`（85 炮）、`#81185`（12.7mm 连发）、`#108474`（烟雾声，走死亡爆炸弹链） |

## 1. 它在 happening 系统里做什么

```text
单位 → ApparenceModel → Depiction → TDepictionTemplate.Actions[ 键 ]
   ├─ 直挂（原版仅 11 个不同 TSH；9 导弹声 + 1 烟雾声 + 1 空）→ TSoundHappening
   └─ TCompositeHappening.SubHappenings[1] → TSoundHappening #81412
          ├─ SoundDesc #94350   → TSoundDescriptor { TheSoundStream → TSoundStream .wav, SoundSettingsForLoading → TSoundSettings }
          └─ SoundDescLR #94351 → TSoundDescriptor { ... _LR.wav, ... }
```

* **三处 owner（全库递归扫描，只有这三类）**：

  | owner / 属性 | 条数 | 不同 owner | 不同 TSH | 说明 |
  |---|---:|---:|---:|---|
  | `TDepictionTemplate.Actions` | 1,685 | 631 模板 | **11** | 键 1,674 条为 3 段 `[weapon_effet_tagN, tir, slot]`（全是 `tir`，无 `tir_c`）；11 条为 1 段 `[fx_smoke_sound]`（→ #108474）。**无 2 段键** |
  | `TCompositeHappening.SubHappenings` | 673 | 673 个 composite | 186 | **673/673 都在 `[1]`**（393 条 Seq+Sound、239 条 Firing+Sound、41 条 Bomb+Sound） |
  | `TSelectHappening.SubHappenings` | 60 | 12 个 select | 23 | 全部 `Criteria = parPower`；10 个 select（→21 个 TSH）在 `TImpactHappening #113629` 的命中声子树里，另 2 个 select `#113816/#113821`（→#113817/#113822）是孤儿批次 |

* **不做什么**：没有 duration、delay、probability、condition、enabled、weight。时间只在更深层的 `TFiringHappening.WaitBetweenShot`、`TActionCall.MaxDuration` 或 TSoundSettings 里；条件只在 `TSelectHappening`/`TImpactHappening` 的矩阵或武器 `EffectTag` 匹配里。它只回答“触发时放哪些声音、重复吗”。
* **引擎侧**：RTTI 有 `TSoundHappening` → `TSoundHappeningInstance` → `TPoolAllocation<TSoundHappeningInstance>`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L15568–15574），说明运行期会为触发创建实例；没有公开的实现可读，触发时机/优先级/与 FX 的先后未实测。
* **社区叫法**：WGRD Mod Toolkit 武器编辑器把左侧面板叫 **Happening Composite**，写明是 “sounds and visual effects triggered when the weapon fires”，其中 `+ Add happening → Firing sound`；每个 sound 卡片下有 **Normal sounds** 和 **Long-range sounds** 两个独立通道（[weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md) L8/L30–35）。这验证了 `SoundDesc*` = 普通声道、`SoundDescLR*` = 长距离声道，而不是旧浅层疑的“低优先级”。

### 1.1 直接 `Actions` 的 11 个对象（全是导弹/烟雾/空）

`TDepictionTemplate.Actions` 的 1,685 条 TSoundHappening 值只落在 **11 个对象**上：

| TSH | 条数 | 模板 | 内容 |
|---|---:|---:|---|
| #59045 | 1,383 | 551 | Missile_Medium，SD #81219 + LR #81220（同一 wav） |
| #59285 | 123 | 34 | Missile_Small，SD #81388 + LR #81389 |
| #60087 | 88 | 28 | Missile_Large，SD #81903 + LR #81904 |
| #69244 | 39 | 14 | Missile_Medium，仅 SoundDesc #81219 |
| #77638 | 16 | 8 | **四个声道字段全空**（静音占位；另被 21 composite + 5 select 用，合计 42 入边） |
| #76529 | 12 | 3 | Missile_Small，SD #81388 + LR #90982 |
| #108474 | 11 | 11 | 烟雾循环声 → SFX_Looping_Smoke.wav；键 `fx_smoke_sound`（15 单位） |
| #68152 | 6 | 2 | Missile_Medium，SD #84570 + LR #81220 |
| #68548 | 4 | 1 | Missile_Large SD #81903 + LR #81220（混搭） |
| #77846 | 2 | 1 | 仅 LR #81220 |
| #64562 | 1 | 1 | SD Missile_Medium #84570 + SoundDescLRList #84571（CanonAP_3 的 4 个 LR 变体） |

* 9 个是导弹/火箭声（`Missile/*.wav`），1 个烟雾声，1 个空；**没有 2 段键、没有 tir_c**。原版就是“导弹/烟雾没有（或有很简化的）视觉链，Actions 直接挂 SoundHappening”。机炮/坦克炮则都走 composite。
* 3 段键里 `weapon_effet_tag1` 占最多（653 条 3 段值；top 键 `[weapon_effet_tag1,tir,1]=277`），#59045 一个对象就覆盖 551 个模板（82% 的直挂值）。改它=改全库导弹声。
* `TSelectHappening` 的 60 条全是 parPower：命中声按威力分档；这 23 个 TSH 大多（21 个）位于 mimetic world 的 `impact` 声音层 #113629；4 个 parTerrain 的 select 只包 `TSequencingActionHappening`（不在本类）。

## 2. 声明属性（7 个，全部）

| 属性 (id) | 类型 | 填充 | 含义 / 典型值 / 改法 |
|---|---|---:|---|
| `SoundDesc` (1076) | `ObjectReference`｜`TransTableReference` | 187 (83.1%) | **普通声道**，单值。181 指向 `TSoundDescriptor`，6 是 TRAN（Camera×2、FX_Tir_Rocket_M752_Lance×2、DynamicCampaignShadingScene×2）。与 SoundDescList 原版从不同时填。改：克隆 TSH → 克隆 TSoundDescriptor → 克隆 TSoundStream 改 FileName（或换成别的现成 descriptor）。TRAN 是合法分支但语义未测（地图脚本也写 TRAN，见 §2.4）。 |
| `SoundDescLR` (1077) | `ObjectReference` | 157 (69.8%) | **长距离声道**（Toolkit 的 Long-range sounds）。157 个全为 `TSoundDescriptor`。与 SoundDesc 成对 154；单 LR 1（#77846）；LR+SoundDescList 2（#104555/#113863）。与 SoundDescLRList 不同时填（0 例）。典型：#81412 → #94350/#94351。改：同 SoundDesc；注意 154 对里有 31 对共用同一个 wav（不同 settings）。 |
| `SoundDescLRList` (1110) | `ObjectReference` | 63 (28.0%) | **长距离随机列表** → `TSoundDescriptorList`。与 SoundDescList 33、与单 SoundDesc 24、与 TRAN SoundDesc 6。63 次引用落在 40 个不同列表上，合计 252 项 = 220 个 descriptor 引用 + 32 个 TRAN 项（#94786/#94787 各 4 次引用×4 项）。改：克隆正常列表（如 #94189）；Items 2–9 项，`PlayInRandomOrder=True`（65/65 全 True）；重复引用=权重。 |
| `SoundDescList` (1186) | `ObjectReference` | 36 (16.0%) | **普通声道随机列表** → `TSoundDescriptorList`。与 LRList 33、与单 LR 2、单独 1（#113683）。长度 2–9；65 个列表共 206 项 = 196 个 TSoundDescriptor 引用 + 10 个 TRAN 项。改：新建 TSoundDescriptorList → Items → PlayInRandomOrder=True → 接此字段；列表可被多个 TSH 共享，先克隆。 |
| `RepetitionPeriod` (1240) | `Float32` | 26 (11.6%) | **重复周期，推测为秒**（0.1–4.0；没有单位字段）。只与 InfiniteLoop=True（18）或 RepetitionCount=5（8）同现。取值：0.166667×8、0.2×5、0.1×5、0.6×3、4.0×3、0.4×1、1.0×1。全部连发武器上下文。改：必须与 InfiniteLoop 或 RepetitionCount 配对；不代表音频文件内部 loop（那是 TSoundSettings）。 |
| `InfiniteLoop` (1239) | `Bool` | 18 (8.0%) | **无限循环**；18 个全 True，且全部同时有 RepetitionPeriod。12 个 3 段 `tir_c` + 6 个 2 段 `weapon,N`。原版无单独 True。**不是** 音频 loop 标记（`UseLoopMarker`/`Looping` 在 TSoundSettings 里，Toolkit 明说二者不同）。 |
| `RepetitionCount` (1407) | `UInt32` | 8 (3.6%) | **重复次数**，8 个全为 5，且全部 `RepetitionPeriod=1/6 s`、全部 2 段 `weapon,N`（步兵）。是“共 5 次”还是“额外 5 次”无法从数据判断（SH-T4）。原版不与 InfiniteLoop 并存。 |

### 2.1 四个声道字段的组合（9 种，共 225）

| SoundDesc | SoundDescLR | SoundDescList | SoundDescLRList | 实例数 | 说明 |
|---|---|---|---:|---:|---|
| ✓ | ✓ | – | – | **154** | 最常见：普通+长距离各一个 descriptor（T-34 #81412/#81185） |
| – | – | ✓ | ✓ | **33** | 普通+长距离各一个随机列表 |
| ✓ | – | – | ✓ | **24** | 普通单个 + 长距离随机列表（很多炮） |
| TRAN | – | – | ✓ | **6** | #81888/#81889/#113350/#113873/#113874/#113875；LR 列表是 TRAN-only 的 #94786/#94787 |
| ✓ | – | – | – | 3 | #69244、#105575、#113702 |
| – | ✓ | ✓ | – | 2 | #104555、#113863（唯一的两例反着配） |
| – | – | – | – | 1 | **#77638 全空** |
| – | ✓ | – | – | 1 | #77846 |
| – | – | ✓ | – | 1 | #113683 |

* **互斥规则（仅由数据得出）**：225 例里 0 例同时填 `SoundDesc` 与 `SoundDescList`；0 例同时填 `SoundDescLR` 与 `SoundDescLRList`。原版数据把“单值 / 列表”当二选一。
* 全部字段都缺的只有 #77638，且它不是死数据（42 条入边，三路 owner 都用）。是否“故意静音”未测（SH-T6）。

### 2.2 重复字段（26 个实例）

| 组合 | 实例 | RepetitionPeriod | 键上下文 | 例 |
|---|---:|---|---|---|
| Period + InfiniteLoop=True | 18 | 0.1×5、0.2×5、0.6×3、4.0×3、0.4×1、1.0×1 | 12 个 3 段 `tir_c` + 6 个 2 段 `weapon,N` | #81447（0.2，31 模板/31 单位）、#81873（0.6）、#82368（0.1）、#103647（4.0） |
| Period + RepetitionCount=5 | 8 | 全部 0.166667 | 全部 2 段 `weapon,N`（步兵） | #103297、#103609、#103831、#103968、#104120、#104692、#105620、#106132 |

* 18 个 InfiniteLoop 中前 12 个是 3 段 tir_c（#81447、#81873、#81910、#82237、#82368、#82540、#83579、#83634、#88364、#89553、#90286、#91514），后 6 个是 2 段 weapon（#103647、#103668、#103732、#104462、#105742、#105800）。
* 8 个 Count 中 6 个是 SD+LR 单描述符对，2 个是 SDL+LRL 列表对（#104692、#106132）。
* **单位是秒是推测**：0.1≈600 rpm、0.2≈300 rpm 与文件名里的 `_600`/`_550` 等有相关性，但文件本身常已录多发音效，不能当证明。原版无单用 Period、无单用 InfiniteLoop、无 InfiniteLoop+Count 并存。
* **T-34 的 #81185 没有重复字段**：12.7mm 连发节拍由 `TFiringHappening.WaitBetweenShot=0.2` 驱动；`UseSpecialLoop=True` 在 descriptor 上，不在本类。

### 2.3 值与类型

* `SoundDesc` 值：`TSoundDescriptor` 181、`TransTableReference` 6（Camera、FX_Tir_Rocket_M752_Lance、DynamicCampaignShadingScene 各 2）。
* `SoundDescLR` 值：全 `TSoundDescriptor` 157。
* `SoundDescList` / `SoundDescLRList` 值：全 `TSoundDescriptorList`（36 / 63）。
* `InfiniteLoop` 出现即 True；`RepetitionCount` 出现即 5。
* 225 个 TSH 全是 top-level、无 `ClassNameForDebug`/`_ShortDatabaseName`：只能按 id 或链定位。

### 2.4 TRAN 分支（合法但语义未知）

* 核心数据 6 条 `SoundDesc = TRAN`：`Camera`×2（#81888/#81889，用于 B1 Centauro、C1 Ariete、Challenger 3、Eland、Ferret、Ratel 等 TOW/ENTAC 类车辆模板）、`FX_Tir_Rocket_M752_Lance`×2（#113350、#113874）、`DynamicCampaignShadingScene`×2（#113873、#113875；后 4 个都在 1138xx 孤儿批次里）。
* 地图脚本里也见 `TSoundHappening { SoundDesc TRAN: Pion_CampagneDynamique_Unknown_Pact; SoundDescLR TRAN: Pion_CampagneDynamique_Unknown_Neutre }`（[SCRIPTING.md](../../SCRIPTING.md) §2 L252–254）——说明 TRAN 是真实支持的“命名声音事件”分支，不是解析错误。
* 但核心数据这 6 个名字不像音频；“LR 列表”是 TRAN-only 的 #94786/#94787（4 项全是 UI/FX/材质名）。**新建 mod 请用 `TSoundDescriptor`，不要照抄这 6 条**；它们是否发声、走什么通道未知（SH-T8）。

## 3. 下游声音链

```text
TSoundHappening
  ├ SoundDesc | SoundDescLR  ─→ TSoundDescriptor
  │                                ├ Settings_Identifier : TableString（标签，如 SoundSettings_Tir_...）
  │                                ├ TheSoundStream → TSoundStream.FileName = "GameData:/Assets/Sons/SFX_Wargame/…wav"
  │                                ├ SoundSettingsForLoading → TSoundSettings（3D/距离/音量/音高/循环标记）
  │                                └ UseSpecialLoop : Bool（可选，原版出现即 True）
  └ SoundDescList | SoundDescLRList → TSoundDescriptorList { Items: List<TSoundDescriptor>, PlayInRandomOrder }
```

### 3.1 四个下游类（全库 vs 本类可达）

| 类 | 全库实例 | 本类可达 | 关键字段 | 备注 |
|---|---:|---:|---|---|
| `TSoundDescriptor` | 6,117 | **373**（6.1%） | Settings_Identifier(TableString) 373/373、TheSoundStream 373/373、SoundSettingsForLoading 369/373、UseSpecialLoop 114（全 True） | 4 个没有 settings：94642、94643、95501、95502 |
| `TSoundDescriptorList` | 65 | **65** | Items、PlayInRandomOrder（65/65 True） | 全库都被本类引用；长度 2:28 / 3:16 / 4:15 / 5:2 / 7:2 / 9:2 |
| `TSoundStream` | 5,938 | **198** | FileName | 198 个全 `.wav`、198 个唯一；6 个目录（见下） |
| `TSoundSettings` | 25 | **21** | Identifier、Fader_Link、Use_3D、UseLoopMarker、UseMicroCanon、FadeIn/Out_3D_DistanceMin/Max、Looping、Pitch、VolumeRef、RandomPitch | 4 个未引用（113844–113847 新批次）；引用条数 369，全来自 TSoundDescriptor |

* **TSoundDescriptor 远不只给 TSoundHappening 用**：全局入边 7,397 条 = `TAcknowUnitDescriptor.FXName` 6,580 + `TAcknowHQIntelDescriptor.FXName` 239 + `TSoundDescriptorList.Items` 196 + 本类 SoundDesc 181 + SoundDescLR 157 + `TCosmeticMovementSoundOperatorDesc.RunSound` 15 / `IdleAndStopSound` 12 + `THudSoundDescriptor.SoundDescriptor` 9 + `TContinuousSoundImpactHappening` 4 字段×2=8。**大头是单位语音应答**；本类只用 373 个（多是 Tir/Impact 文件）。随手拿一个 TSoundDescriptor 不一定是开火声。
* `TSoundDescriptor` 被几个 TSH 引用：1:226、2:96、3:24、4:14、5:6、6:7。最高 6 个的 descriptor：102827、102828、102912、102913、102909、102910、102911（各 6）；81220、102829、102830、94356、95912、96844（各 5）。
* `TSoundDescriptorList` 项：共 206 项，其中 196 个 `TSoundDescriptor` 引用、10 个 TRAN 项（#94786 4、#94787 4、#95966 2）；6 个列表含重复引用（权重）；3 个列表是 TRAN-only。**列表去重后 180 个 descriptor**。
* `TSoundStream` 目录分布：Bullet **89**、Bushmaster **57**、Canon **43**、Smoke 4、Missile 4、LanceFlammes 1。文件名像 `SFX_Tir_Canon_85.wav`、`SFX_Tir_762_Auto_600.wav`、`Akan_20_Burst_1000.wav`、`SFX_Impact_Ground_CanonAP_4_01.wav`、`SFX_Looping_Smoke.wav`。全部在 `GameData:/Assets/Sons/SFX_Wargame/<目录>/` 下。

### 3.2 普通声道 vs 长距离声道（数据证据）

| 指标 | 数值 |
|---|---|
| SoundDesc+SoundDescLR 成对 | 154 |
| 其中共用同一 TSoundStream（同 wav、不同 settings） | **31** |
| 其中换文件的 | 123 |
| 其中共用 settings 对象 | 0（成对永远不同 TSoundSettings） |
| 普通声道 descriptor（去重） | 111 |
| LR 声道 descriptor（去重） | 102 |
| 普通 stream 去重 / LR stream 去重 / 交集 | 105 / 123 / 30 |
| identifier 带 `_LR` 的引用 | 普通字段 **0/275**；LR 字段 **377/377** |
| 文件名带 `_LR` | 普通单值 descriptor 里 1 个带；LR 单值 descriptor 里 24 个不带（→ LR 可以复用普通 wav） |
| 设置：Use_3D/UseLoopMarker/UseMicroCanon/Looping=1/Pitch=1.0 | 普通 11 个设置与 LR 10 个设置都全为 True/1（RandomPitch 全 0.25） |
| 设置：FadeIn_3D 字段 | 普通 11 个设置都没有；LR 10 个里有 6 个有 |
| 设置：FadeOut 3D 距离 | 普通：40000–500000 原始单位；LR：50000–900000（典型 600000–900000） |
| 设置：VolumeRef | 普通 {0.5,0.7,1.0}；LR {0.3,0.5,0.7,1.0} |

* **结论**：LR 是独立的**长距离播放通道**，身份由 descriptor 的 `Settings_Identifier` 里的 `_LR` 和 settings 体现；文件可以相同（31 对），也可以不同。Toolkit 说明两个通道是独立的 game-data channel，“可能引用同一音频或不同音频；部分原版武器两个通道都留空”。
* LR 距离示例（T-34）：普通 settings #97061 FadeOut 300000–500000；LR settings #100637 FadeIn 400000–600000、FadeOut 700000–900000。T-34 MG：普通 #102844 FadeOut 250000–400000，LR #102846 FadeIn 300000–400000 / FadeOut 600000–700000。
* Toolkit 警告 Fade in/Fade out 用“原生距离单位，不要假设是米”；本档没验证换算。
* settings 缺失的 4 个 descriptor（94642、94643、95501、95502）是否用默认设置未知。
* `TSoundSettings` 的 `Identifier` 常与 descriptor 的 `Settings_Identifier` 同名（如 `SoundSettings_Tir_322319124291972074`），但它是字符串标签，不是引用。

## 4. 入边、共享、孤儿

| owner | 条数 | 不同 owner | 不同 TSH | 备注 |
|---|---:|---:|---:|---|
| `TDepictionTemplate.Actions` | 1,685 | 631 模板 | 11 | 9 导弹 + 1 烟雾 + 1 空；键 3 段 `tir` 或 1 段 `fx_smoke_sound` |
| `TCompositeHappening.SubHappenings` | 673 | 673 composite | 186 | 全部 index 1（与 TCompositeHappening 深档一致） |
| `TSelectHappening.SubHappenings` | 60 | 12 select | 23 | Criteria 全 `parPower` |
| **合计** | **2,418** | **1,316** | 214 | 11 个 TSH 没被任何 owner 引用 |

* **入度分布**：0:11、1:88、2:50、3:21、4:20、5:8、6:4、7:3、8:3、9:2、11:3、12:3、16:1、18:2、29:1、42:2、141:1、164:1、1421:1。
* **Top 入度**：#59045 1,421（1,383 Actions + 38 composite）· #60087 164（88 + 76）· #59285 141（123 + 18）· #69244 42（39 + 3）· #77638 42（16 Actions + 21 composite + 5 select，三路全用）· #81699 29 · #81246 18 · #81268 18 · #81412 16 · #76529 / #81427 / #82331 各 12。
* **owner 类型重叠**：direct-only 6、composite-only 181、select-only 22；direct∩composite = 59045 / 59285 / 60087 / 69244 / 77638；direct∩select 与 composite∩select 都只有 77638。
* **孤儿（0 入边，11 个）**：#113848、#113849、#113851、#113862、#113863、#113864、#113866、#113872、#113873、#113874、#113875。多在第 1138xx 新批次；同批还有 4 个悬挂 TSoundSettings 113844–113847（无人引用）和 15 个 0 入边 TCompositeHappening（见 TCompositeHappening 深档 #113315…#113368）。
* **直接 Actions 的 11 个对象**（见 §1.1）本身也极重共享：#59045 被 551 个模板用；#81412、#81185 则是 composite 子对象，绝不可就地改。
* **TSoundDescriptorList 也共享**（例：#94189 被多个 TSH 用；#94118 被 #81308/#84251/#89581 等用）。

## 5. T-34 的 3 条声音链

入口：`Unit_T34_85M #19914`（TUniteAuSolDescriptor）→ `Modules['ApparenceModel']` → `TApparenceModelModuleDescriptor #28611` → `Depiction #41578`（TTimelyReceiverFactoryCarrier）→ `DepictionTemplate #53658`。单位可达 295 个对象，其中 TSoundHappening **3 个**（#53658.Actions 本身 11 个键、0 个直挂 TSH）。

### 5.1 #81412 — 主炮 85mm（tag1 与 tag2 共用）

```text
[weapon_effet_tag1, tir, 1] → TCompositeHappening #59858 ─[1]→ TSoundHappening #81412
[weapon_effet_tag2, tir, 1] → TCompositeHappening #59859 ─[1]→ 同一个 #81412（#81412 共被 16 个 composite 用）
   SoundDesc   #94350 → TSoundDescriptor { Settings_Identifier=SoundSettings_Tir_322319124291972074
                      TheSoundStream #103182 = GameData:/Assets/Sons/SFX_Wargame/Canon/SFX_Tir_Canon_85.wav
                      SoundSettingsForLoading #97061 (FadeOut 300000–500000, VolumeRef 1.0) }
   SoundDescLR #94351 → TSoundDescriptor { Settings_Identifier=SoundSettings_Tir_LR_1085061540316631597
                      TheSoundStream #103183 = .../Canon/SFX_Tir_Canon_85_LR.wav
                      SoundSettingsForLoading #100637 (FadeIn 400000–600000, FadeOut 700000–900000, VolumeRef 1.0) }
```

### 5.2 #81185 — 12.7mm 连发（tag3）

```text
[weapon_effet_tag3, tir_c, 1] → TCompositeHappening #59002 ─[1]→ TSoundHappening #81185
   #81185 被 3 个 composite 用：#59002、#59386、#64774
   SoundDesc   #94122 → stream #102843 = .../Bullet/SFX_Tir_127_Auto_550.wav   + settings #102844, UseSpecialLoop=True
   SoundDescLR #94123 → stream #102845 = .../Bullet/SFX_Tir_127_Auto_550_LR.wav + settings #102846, UseSpecialLoop=True
   TSoundHappening 自身：无 RepetitionPeriod/InfiniteLoop/RepetitionCount
   —— 连发节拍来自兄弟 TFiringHappening #81184 的 WaitBetweenShot=0.2。
```

### 5.3 #108474 — 烟雾循环声（经 `DeathExplosionAmmo` 的烟链，不在 #53658.Actions）

```text
#19914.DeathExplosionAmmo → TAmmunition #20901
  #20901.FireDescriptor → TUniteDescriptor #34434
    #34434.Modules → TFireModuleDescriptor #47339
      #47339.SmokeDescriptor → TUniteDescriptor #59029
        #59029.Modules → TApparenceModelModuleDescriptor #81208
          #81208.Depiction → TTimelyReceiverFactoryCarrier #94139
            #94139.DepictionTemplate → TDepictionTemplate #102855
              #102855.Actions['fx_smoke']       → #108473 TSequencingActionHappening
              #102855.Actions['fx_smoke_sound'] → TSoundHappening #108474
   SoundDesc   #111218 → #111896 = .../Smoke/SFX_Looping_Smoke.wav    + settings #111897 (FadeOut 50000–150000, VolumeRef 0.5)
   SoundDescLR #111219 → #111898 = .../Smoke/SFX_Looping_Smoke_LR.wav + settings #111899 (FadeIn 100000–200000, FadeOut 200000–400000, VolumeRef 0.3)
   #108474 被 11 个模板的 ['fx_smoke_sound'] 引用（15 个单位）。
```

### 5.4 T-34 的共享清单（改前必看）

| 对象 | 被几个上层用 |
|---|---:|
| TSoundHappening #81412 / #81185 / #108474 | 16 composite / 3 composite / 11 模板（15 单位） |
| TSoundDescriptor #94350 / #94351 / #94122 / #94123 / #111218 / #111219 | 2 / 4 / 2 / 1 / 1 / 1 个 TSH |
| TSoundStream #103182 / #103183 / #102843 / #102845 / #111896 / #111898 | 2 / 2 / 2 / 5 / 1 / 1 个 descriptor |
| TSoundSettings #97061 / #100637 / #102844 / #102846 / #111897 / #111899 | 39 / 57 / 10 / 10 / 1 / 1 个 descriptor |
| TCompositeHappening #59858 / #59859 / #59002 | 73 / 70 / 220 个模板（含同模板多键） |

## 6. 怎么用 / 怎么改（可操作清单）

1. **找入口**：单位 → `ApparenceModel`（经 selector 时看 `Default`）→ `Depiction` → carrier → `DepictionTemplate` → `Actions`。键 = `[EffectTag, "tir"|"tir_c", 槽]`（步兵 `["weapon",N]` 走 GfxWeaponModel）。T-34：tag1→#59858→[1]#81412，tag3→#59002→[1]#81185。
2. **改一个正在用的声音（推荐整链克隆）**：克隆 TSH → 克隆 `TSoundDescriptor` → 克隆 `TSoundStream` 改 `FileName`（如 85→`.../Canon/SFX_Tir_Canon_120.wav`）。保留原 `SoundSettingsForLoading` 指针即保留原距离/音量；要改距离/音量就再克隆 `TSoundSettings`。`Settings_Identifier` 只是字符串标签，改成新名字不会自动换设置。
3. **在 composite 里换/加/删声音**：先把父 `TCompositeHappening` 也克隆（T-34 三个父各被 73/70/220 模板用）；把新 composite 填回克隆模板的目标 Actions 键。T-34 tag1 的 `[0]` 是视觉、`[1]` 是声音；只静音可删 `[1]`（原版 54 个单 Firing 就是无声音形态）；只留声可删视觉半（rd_mod 有单 Sound 的 WSD 源先例，未实测）。
4. **给导弹/烟雾这类直挂**：Actions 值可直接指向 TSH，键 `[weapon_effet_tagN,"tir",slot]`；烟雾 1 段 `fx_smoke_sound`。原版直挂只有 9 导弹 + 1 烟雾 + 1 空共 11 个对象；不要给机炮/坦克炮新造直挂（原版没有）。
5. **换随机集合**：新建 `TSoundDescriptorList`，`Items` 列 2–9 个 `TSoundDescriptor`，`PlayInRandomOrder=True`，接到 `SoundDescList` 或 `SoundDescLRList`；重复引用同一 descriptor 就是加权。**不要同时填单值字段和列表字段**（原版 0 例）。
6. **连发循环**：克隆 TSH 后同时设 `RepetitionPeriod`（推测秒）+ `InfiniteLoop=True`（无限，18 例）或 `RepetitionCount=N`（原版仅 5，8 例，全部步兵 2 段键）。原版不会单独出现其中任何一个。T-34 机枪的连发不是用这些字段，而是 `TFiringHappening`。
7. **静音**：把 4 个声道字段清空（原版 #77638 的形状，8 模板 16 Actions 键在用），或删 composite 的 `[1]`。是否真的完全无声未测（SH-T6）。
8. **不要做的**：照抄 6 个 TRAN `SoundDesc` 或 3 个 TRAN-only list；把 `UseLoopMarker`/`Looping`（TSoundSettings）当成 `InfiniteLoop`；只克隆叶子不克隆父/下游；直接改 #59045 / #81412 / #97061 这类共享对象。
9. **改完自查**：所有引用 id 可解析；新 composite 确实被某条 Actions 键引用；键与挂载的 EffectTag、TirContinu 对应；没把原版对象污染；必要时回读数据（参见 docs/UNIT_AUTHORING_GUIDE.md §3.7、TCompositeHappening 深档 §6）。

## 7. 坑（速查）

* **共享**：#59045 入度 1,421（1,383 Actions + 38 composite，551 模板）；#60087 164；#59285 141；#81412 16；#81185 3。#81412 被 16 个 composite 用，#59858 被 73 模板用——只克隆叶子会改到全库。
* **下游共享**：descriptor #94350→2 TSH、#94351→4；stream #103182→2 desc、#102845→5 desc；settings #97061→39 desc、#100637→57、#102922/#102924→38、#94147→34。只改 settings 不克隆会改到很多炮。
* **LR 不等于不同的文件**：154 对中 31 对共用同一个 wav；102 个 LR descriptor 里 24 个文件名不带 `_LR`。判断 LR 用 `Settings_Identifier`（LR 引用 377/377 带 `_LR`，普通 275/275 不带），不是看文件名。
* **两声道都可缺**：SD only 3、LR only 1、SDL only 1、全空 1；缺 LR 时远端是静音还是回退未知。
* **单值/列表互斥**：0 例 SoundDesc+SoundDescList 并存，0 例 SoundDescLR+SoundDescLRList 并存。
* **TRAN**：核心 6 条 SoundDesc=TRAN（Camera 等）；3 个 TRAN-only list（#94786/#94787/#95966，10 项）；地图脚本也有 TRAN 写法。语义未测，别模仿。
* **#77638 全空还在用**：42 条入边（16 Actions + 21 composite + 5 select）。可能是静音占位也可能是坏数据。
* **InfiniteLoop ≠ 音频循环**：音频内 loop 是 TSoundSettings.UseLoopMarker/Looping；InfiniteLoop 只让 happening 每 `RepetitionPeriod` 重复触发。
* **RepetitionPeriod 单位是推测秒**；原版无单用；`RepetitionCount` 永远 5、全是 2 段步兵键、与 InfiniteLoop 不并存。
* **18 个 InfiniteLoop 全是连发上下文**；T-34 的 #81185 没有这些字段。别把它当“给单发炮加循环”的已验证方法。
* **T-34 有第三个声音 #108474**：走 `DeathExplosionAmmo`→烟模板 #102855 的 `fx_smoke_sound`，不在 #53658.Actions；漏掉会误判 T-34 只有 2 个。
* **TSoundDescriptor 全局 6,117 个，本类只用 373 个**；其余多数是单位语音应答（TAcknowUnitDescriptor.FXName 6,580 条）。别随手抓一个 descriptor。
* **TSoundDescriptor.UseSpecialLoop 是 descriptor 字段**（373 个可达里 114 个 True，86 个 TSH 链上有；T-34 机枪 94122/94123 都是 True，主炮不是）；未知语义。
* **4 个 descriptor 没有 SoundSettingsForLoading**：94642、94643、95501、95502；默认行为未知。
* **225 个 TSH 无 ClassNameForDebug / _ShortDatabaseName，全 top-level**：按 id/路径找，不能按名字。
* **孤儿不是样板**：11 个 0 入边 TSH（#113848…#113875）+ 15 个孤儿 composite（#113315…#113368）+ 4 个悬挂 settings（113844–113847）都是未接线批次。
* **Toolkit 的 Fade 单位警告**：FadeIn/FadeOut 是原生单位，不该假设米；用 SH-T9 之前不要按米换算。
* **不要混淆**：`THudSoundDescriptor`（9 个，HUD 音）与 `TContinuousSoundImpactHappening`（2 个，连续命中声）不是 TSoundHappening；`TCosmeticMovementSoundOperatorDesc` 直接管运动音（RunSound/IdleAndStopSound），也不经本类。

## 8. 未决问题与实验规格（全部 not_run）

| # | 问题 | 实验（预期） |
|---|---|---|
| SH-T1 | 改音频是否只靠 `TheSoundStream.FileName`？ | 克隆 #81412 → 克隆 #94350 / #103182（FileName→`SFX_Tir_Canon_120.wav`）；LR 同换；接克隆 #59858 / #53658 的 tag1；开炮。预期近远都变 120mm；不变→接线/克隆链不对。 |
| SH-T2 | LR 是必需的吗？缺 LR 时远端静音还是回退普通？ | 克隆链上删 #81412.SoundDescLR（A）；另换 LR 文件（B）；近景+远景听。预期 A 近不变、远无声或回落；B 只远变。若 A 远仍原声→有回退；若 B 近也变→不是独立通道。 |
| SH-T3 | InfiniteLoop+Period 是否让连发持续循环？ | 克隆 T-34 tag3 链（#59002/#81185/#94122/#94123），给克隆 TSH 加 InfiniteLoop=True + Period=0.2；接克隆模板的 tir_c 键；12.7mm 连发。B：period 0.05；C：只 True 无 period。预期 A 0.2 s 反复、B 更快、C 无循环/一次。看停火后是否停。 |
| SH-T4 | RepetitionCount=5 是总次数还是额外次数？ | 克隆 #81412，设 Period=0.2 + Count=3（不设 InfiniteLoop）；T-34 主炮开一炮。B：Count=1；C：再加 InfiniteLoop。预期 A 有限次（3 含首或首+3）；B 区分总次数；C 探优先级。 |
| SH-T5 | SoundDescList 的随机/权重/PlayInRandomOrder=False？ | 克隆 #81412，SoundDescList/SoundDescLRList 指向新列表 Items=[85mm desc, 120mm desc]，PlayInRandomOrder=True；连开 20 炮听。B：False；C：Items=[A,B,B]。预期 A 混播；B 固定/首项（若仍随机→字段可能无效）；C 中 B 约 2 倍。 |
| SH-T6 | 全空 TSH 是否静音占位？ | 克隆 #81412 并清空 4 个声道字段（形状如 #77638），接回 T-34 tag1。预期只剩 FX 无声；若仍响 85→清空/继承有问题；若报错→空合法性问题。对照可克隆 #77638 挂 tag1。 |
| SH-T7 | `UseSpecialLoop` 改变什么？ | 克隆 #94122/#94123，把 UseSpecialLoop True→False，接克隆 #81185 的 T-34 机枪；连发对比原版（B：只改普通声道）。若节奏/尾音变→它控制连发类播放；无差→兼容/保留字段。 |
| SH-T8 | TRAN `SoundDesc` 是合法命名事件还是坏数据？ | 用 #81888（SoundDesc=TRAN Camera）或把克隆 #81412.SoundDesc 设为 TRAN Camera；看是否加载、是否有声、是否走 LR。另查 #113873 的 DynamicCampaignShadingScene 对应资源。无报错但无声→疑坏数据/占位。 |
| SH-T9 | TSoundSettings 的 Fade/Volume 是否控制可闻距离/音量、单位是什么？ | 克隆 #97061→FadeOut_3D_DistanceMax 500000→100000、VolumeRef 1.0→0.1；克隆 #94350 指过去；T-34 主炮 A vs 原版 B，在近/中/远镜头听。预期 A 变小、距离缩短；不变→字段/单位理解错。 |

其它未决：LR 切换阈值/是否交叉淡化；RepetitionPeriod 的计时起点（开始到开始 vs 结束到开始）；InfiniteLoop 停止条件（停火/目标消失）；PlayInRandomOrder=False 的真实行为；TRAN 的解析路径；空值的默认；UseSpecialLoop；#108474 是否只用于死亡烟还是普通烟雾共用；4 个无 settings 的 descriptor 默认行为；`SoundSettingsForLoading` 名字与运行时参数的关系；Fade 距离单位；1138xx 新批次的用途；TSoundHappening 能否用于非武器的常驻循环（原版没有，引擎/音频系统可能另走 `TCosmeticMovementSoundOperatorDesc` 等）；225 个顶层对象的加载/热重载语义。完整 17 条见 JSON `open_questions`。

## 9. 关键证据与来源

1. **全量重算**（2026-12-21，`data/ndf/everything.ndfbin`，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类）：TSoundHappening 225；7 个声明属性；填充 187/157/63/36/26/18/8；9 种字段组合；入边 2,418（Actions 1,685 / Composite 673 / Select 60）；214 被用、11 孤儿；下游 373 descriptor / 65 list / 198 stream / 21 settings。脚本在 `%TEMP%`（只读）用 `core/ndf.py`；明细见 JSON `distribution`。
2. **schema**：[schema_reference.json](../../../data/reports/schema_reference.json) `TSoundHappening`（objects 225；props 的 used 与 samples 与本次复算一致，TRAN 样例 Camera/FX_Tir_Rocket_M752_Lance）。
3. **T-34 链**：§5 全 id；`#53658` 的 11 个 Actions 键；`#81412` 16 composite、`#81185` 3、`#108474` 11 个 `fx_smoke_sound`；descriptor/stream/settings 共享数见 §5.4。另见 [TCompositeHappening.md](TCompositeHappening.md) §4（#59858/#59859/#59002 的完整链）与 [TDepictionTemplate.md](TDepictionTemplate.md) §3.3。
4. **下游与共享**：descriptor 复用 1:226…6:7；stream 复用 1:70…5:5；settings 最重 100637=57、97061=39；普通 vs LR 见 §3.2。
5. **社区**：[WGRD-Mod-Toolkit weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md) L28–55（Happening Composite = 开火 sounds/visual；Normal vs Long-range sounds 独立通道、可同/不同音频；加第二条→sound collection 默认 Play in random order；Use_3D / UseLoopMarker / Looping 数字字段；Fade 为原生距离单位；Change sound 保留播放设置）。[rd_mod missile.md](../../../archive/research/rd_mod-src/missile.md) L439（一个 mod 记录引用 #59045，含原近/远音效）。
6. **仓库文档**：[SCRIPTING.md](../../SCRIPTING.md) §2（地图脚本 TSH 的 TRAN SoundDesc 例）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.1–3.3（三层声音、.ess 映射、加声音 4 步）；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.7；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) 类表行；[03-visual.md](../03-visual.md) L259–274（旧浅层；本档更正 LR 语义、直挂统计、T-34 第三声）；[FIELD_GLOSSARY.md](../../../archive/shelved/docs/FIELD_GLOSSARY.md) L365–387（旧字段释义）。
7. **RTTI**：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L15568–15574（TSoundHappening、TSoundHappeningInstance、TPoolAllocation）。
8. **搜索记录**：`web_search` 查过 `TSoundHappening`、`SoundDescLR`、`SoundDescLRList`、`Wargame Red Dragon sound happening`——没有可用直接结果；有效的社区文字资料是仓库内镜像的 WGRD Mod Toolkit 文档。
