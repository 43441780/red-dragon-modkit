# TSoundDescriptorList — 声音描述符列表（随机声音集合）

> **状态**：`needs_test` · **置信度**：结构/数据 `确定`（全量复算）/ 运行期语义未测
> **档案**：[TSoundDescriptorList.json](../../../data/modules/deep/TSoundDescriptorList.json) · 2026-12-21 · `deep-soundlist`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类）全库只读重算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。本轮未启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TSoundDescriptorList 是 TSoundHappening 的「随机声音集合」**：只有 `Items`（若干 `TSoundDescriptor` 引用，可夹 `TransTableReference`）和 `PlayInRandomOrder`（原版 65/65 = True）两个字段。它挂在 TSoundHappening 的 `SoundDescList`（普通声道）或 `SoundDescLRList`（长距离声道）上，只负责给候选；文件名、音量、距离、3D/循环/重复都在更深层。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **65**（`schema_reference.objects = 65`，数据 65） |
| 声明属性 | **2 个**：Items(1253)、PlayInRandomOrder(1254) |
| 字段填充 | Items 65 / PlayInRandomOrder 65（各 100%） |
| 列表项 | **206** = 196 个 TSoundDescriptor 引用（去重 **160**）+ 10 个 TRAN（10 名） |
| 长度 / 形态 | 2–9 项；62 个含 descriptor，3 个 TRAN-only；6 个含重复引用（16 个同列表重复槽） |
| 入边 | **99 条** / 66 个 TSoundHappening / 65 个列表（**65/65 都被用，0 孤儿**） |
| 共享 | 45 个列表 1 个 owner；20 个 ≥2 owner；最高 #94117 = 6 个 TSH / 47 单位可达 |
| 下游 | 160 TSoundDescriptor → 89 TSoundStream（全 .wav）+ 14 TSoundSettings；**0 个 UseSpecialLoop** |
| top-level | **仅 #94787**（其余 64 个不是） |
| T-34 | **0 个 TSoundDescriptorList**（T-34 的三条声音全是单值 descriptor） |

## 1. 它在声音链里做什么

```text
TSoundHappening
  ├ SoundDesc | SoundDescLR        → TSoundDescriptor
  └ SoundDescList | SoundDescLRList → TSoundDescriptorList
                                        ├ Items[] : ObjectReference → TSoundDescriptor ┐
                                        │           (偶有 TransTableReference)          │
                                        │                                               ├→ TSoundStream.FileName → .ess
                                        │                                               └→ TSoundSettings (3D/Fade/Volume…)
                                        └ PlayInRandomOrder : Bool
```

* **全库只有一种 owner 类**（遍历 126,019 个对象的所有属性，含嵌套 List/MapList/Map）：

  | owner / 字段 | 边 | 填该字段的 TSoundHappening | 不同列表 | 按唯一列表的项 |
  |---|---:|---:|---:|---:|
  | `TSoundHappening.SoundDescList` | 36 | 36 | **25** | 67（65 objectRef→63 distinct + 2 TRAN） |
  | `TSoundHappening.SoundDescLRList` | 63 | 63 | **40** | 139（131 objectRef→97 distinct + 8 TRAN） |
  | **合计** | **99** | 99 字段实例 / **66 个不同 TSH** | **65** | **206**（196 + 10 TRAN） |

* **没有其它 owner 类**：`TImpactHappening`/`TSelectHappening` 都不直接引用本类，它们是经 `TSoundHappening` 再进来的（`TImpactHappening #113629 → TSelectHappening → TSoundHappening → list`）。`TSoundManager` 也不引用本类。**没有 0 入边列表**。
* **不能从本类直接读到音频或设置**：它不引用 `TSoundStream` / `TSoundSettings`；路径是 Items → `TSoundDescriptor.TheSoundStream` → `TSoundStream.FileName`，设置是 `TSoundDescriptor.SoundSettingsForLoading` → `TSoundSettings`。
* **Toolkit 的印证**：WGRD Mod Toolkit 的武器编辑器里，`Normal sounds` / `Long-range sounds` 是两个独立声道；**“Adding another entry to an occupied channel creates a sound collection with Play in random order enabled by default”**（[weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md) L35），对应本类的 `PlayInRandomOrder=True`。同处还写明每个 sound entry 有自己的 Playback settings（L47–55）。这正是本类名与布尔字段语义的直接社区依据；没有 WGRD 反编译实现可读。
* **不是**：不是单个声音（`TSoundDescriptor`）、不是播放事件（`TSoundHappening`）、不是全局声音库（`TSoundManager`）。它没有延迟、概率、权重、冷却、循环、音量字段。

### 1.1 哪些 TSoundHappening 在用（66 个，字段组合）

| SoundDesc | SoundDescLR | SoundDescList | SoundDescLRList | 数量 | 说明 |
|---|---|---|---|---:|---|
| – | – | ✓ | ✓ | **33** | 普通 + 长距离都用列表（#81181 等） |
| ✓ | – | – | ✓ | **24** | 普通单值 + 长距离列表 |
| TRAN | – | – | ✓ | **6** | #81888/#81889/#113350/#113873/#113874/#113875 |
| – | ✓ | ✓ | – | **2** | #104555、#113863（反着配） |
| – | – | ✓ | – | **1** | #113683 |

合计 66 个 TSH、99 条边。**0 个 owner 同时用同一个列表两次；0 个列表同时被两种字段引用**。另有 64 个 list owner 没有任何 Repetition 字段；2 个（#104692、#106132）带 `RepetitionPeriod≈0.166667` + `RepetitionCount=5`（无 InfiniteLoop）。

## 2. 声明属性（2 个，全部）

| 属性 (id) | 类型 | 填充 | 含义 / 典型值 / 改法 |
|---|---|---:|---|
| `Items` (1253) | `List`（元素：`ObjectReference` → TSoundDescriptor 或 `TransTableReference`） | 65 | **列表本体**。206 项 = 196 ObjectReference + 10 TRAN；去重 160 个 TSoundDescriptor；长度 2–9（2×28、3×16、4×15、5×2、7×2、9×2）；去重后 descriptor 数 0×3、2×29、3×14、4×15、5×4。改：克隆列表 + 克隆 descriptor（+stream/settings）后换项；重复引用同一 descriptor 疑似权重（16 个同列表重复槽）；3 个 TRAN-only 别当模板。 |
| `PlayInRandomOrder` (1254) | `Bool` | 65 | **随机播放开关**；原版 65/65 显式 True。True = 从 Items 随机取（字段名 + Toolkit）；False 的真实行为无原版样本。改：保持 True；要测 False 见 SDL-T2。 |

### 2.1 项类型、长度与重复（全部数字）

* **206 项** = **196** 个 `TSoundDescriptor` 引用 + **10** 个 `TransTableReference`（10 个不同名；不是对象）。
* **160** 个不同的 TSoundDescriptor = 63 个普通 + 97 个长距离（**无交集**）；196 个对象项去重 160，**重引用 36 条**：
  * **16 条**是同列表重复槽（6 个列表，全部是 SoundDescLRList）：#94189、#94206、#94368、#94370、#94650、#95030；
  * **20 条**来自 20 个 descriptor 跨列表复用（8 个各 2 个列表；12 个各在 3 个槽：同一列表 ×2 + 另一个列表 ×1）。
  * 引用频次：1 次 136 个、2 次 12 个、3 次 12 个。**不要对原版 Items 去重**。
* 含重复的 6 个列表（全为长距离声道）：

  | 列表 | 项/去重 | 重复项 | owners | 单位可达 |
  |---|---|---|---|---:|
  | #94189 | 7 / 4 | 102899×2、102900×2、102901×2（102898×1） | #81246、#81489 | 177 |
  | #94206 | 9 / 5 | 102910–102913 各×2（102909×1） | #81268、#81566、#85286、#113862 | 104 |
  | #94368 | 9 / 5 | 103197–103200 各×2（103196×1） | #81427 | 21 |
  | #94370 | 7 / 4 | 103203–103205 各×2（103202×1） | #81429、#84032 | 14 |
  | #94650 | 3 / 2 | 103342×2（103341×1） | #81715 | 13 |
  | #95030 | 3 / 2 | 103550×2（103549×1） | #82491 | 3 |

* **3 个 TRAN-only 列表**（62 个列表含 descriptor）：

  | 列表 | 字段 | owners | 项（全部 TRAN） |
  |---|---|---|---|
  | #94786 | SoundDescLRList | #81888、#113350、#113872、#113873 | UIInGameCompanyLabelResources、FX_Vehicule_Dest02_Leger、FX_Vehicule_CadavreSticker、VFX_Bank |
  | #94787 | SoundDescLRList | #81889、#83618、#113874、#113875 | SFX_Tir_CanonAP_2_Instant_01、ImposteurSystemProxy、MultiRenderTypeMaterialPack_Fake、ShaderForLevelBuild_CaseInfoKey |
  | #95966 | SoundDescList | #83618、#113872 | Fx_Amphibie_Splash、Fx_Deplacement_Amphibie_NoPropulsion |

* 10 个 TRAN 名互不相同；它们看起来像 UI / shader / 材质 / 两栖 FX 名，不是音频。**哪些是真语义事件、哪些是坏数据，静态无法判**（SDL-T5）。

### 2.2 `PlayInRandomOrder`

* 65 个列表全是 **True**；**没有 False，也没有省略该字段的实例**。
* 结合 `SoundDescList` / `SoundDescLRList` 与 Toolkit 的 sound collection 说明：True 大概率表示“每次从候选里随机选一条”。**具体算法（均匀？无放回？每发重抽？）没有实测**。
* 这个字段**不是** `TSoundSettings.UseLoopMarker` / `Looping`（后者是音频文件内部 loop/设置层）。

## 3. 全量分布与共享

### 3.1 65 个实例

* 只有 **2 个声明属性**，无任何名称/标识字段（无 ClassNameForDebug / _ShortDatabaseName / Identifier）；只能按 id 或引用链定位。
* **top-level 只有 #94787**（唯一一个）；其余 64 个都不是 top-level。对照：TSoundHappening 225/225 是 top-level。**不要用 top-level 枚举本类**。
* id 范围 84571–113853（22 个 <100000，43 个 ≥100000；只是 id 段观察）。
* 全部 65 个 id 见 JSON `distribution.ids`；按声道分：`normal_list_ids` 25 个、`lr_list_ids` 40 个。

### 3.2 按声道拆

| 指标 | SoundDescList（普通） | SoundDescLRList（长距离） | 合计 |
|---|---:|---:|---:|
| 不同列表 | 25 | 40 | 65 |
| 引用的 TSH / 边 | 36 / 36 | 63 / 63 | 不同 TSH 66 / 99 边 |
| 唯一列表的项 | 67 | 139 | 206 |
| ObjectReference | 65 | 131 | 196 |
| 不同 TSoundDescriptor | 63 | 97 | 160（交集 0） |
| TRAN 项 | 2 | 8 | 10 |
| 长度 | 2:13、3:7、4:5 | 2:15、3:9、4:10、5:2、7:2、9:2 | 2:28、3:16、4:15、5:2、7:2、9:2 |
| 含重复的列表 | 0 | 6 | 6 |
| 不同 TSoundStream / settings | 43 / 7 | 58 / 7 | 89 / 14 |

* **普通与长距离列表完全不交叉**：0 个列表跨字段引用；两边 descriptor 集合 0 交集。这是静态事实，是否引擎约束未知。
* **按 owner 引用边累计**（共享列表重复计入）：SoundDescList 98 槽（94 object+4 TRAN；#95966 的 2 项 × 2 owner）；SoundDescLRList 252 槽（220 object+32 TRAN；#94786/#94787 各 4 项 × 4 owner）。唯一列表才是 206 槽。
* 长度和去重后数量的关系：6 个重复列表让 7/9/3 槽只对应 4/5/2 个 descriptor；去重后最多 5 个（0×3 是 TRAN-only）。

### 3.3 共享（谁用同一个列表）

入度（按 TSoundHappening owner 去重）：**1×45、2×13、3×2、4×4、6×1**；即 **20 个列表 ≥2 owner**。最高：

| 列表 | 字段 | owner 数 | owner ids | 单位可达 |
|---|---|---:|---|---:|
| #94117 | SoundDescList | **6** | 81181, 81183, 81715, 82482, 82973, 113863 | 47 |
| #94118 | SoundDescLRList | 4 | 81181, 81308, 84251, 89581 | 63 |
| #94206 | SoundDescLRList | 4 | 81268, 81566, 85286, 113862 | 104 |
| #94786 | SoundDescLRList | 4 | 81888, 113350, 113872, 113873 | 18 |
| #94787 | SoundDescLRList | 4 | 81889, 83618, 113874, 113875 | 24 |
| #95033 | SoundDescLRList | 3 | 82493, 105460, 105652 | 69 |
| #108929 | SoundDescLRList | 3 | 104102, 104365, 106132 | 21 |

其余 13 个 2-owner 列表（完整 20 个见 JSON `distribution.sharing.shared_lists`）：#94189、#94370、#94382、#95024、#95966、#97215、#100035、#108718、#108719、#108721、#108906、#108907、#108928。**#94189 只有 2 个 TSH owner，却有 177 个单位可达**（共享经过模板复用放大）；只看 owner 数会低估影响。

### 3.4 下游：160 个 descriptor → 89 stream / 14 settings

| 指标 | 值 |
|---|---:|
| 不同 TSoundDescriptor | **160**（普通 63 + LR 97，0 交集） |
| 与直接单值声道的 213 个目标交集 | **0** |
| TSoundHappening 可见 descriptor 并集 | **373** / 6117（6.1%） |
| 有 SoundSettingsForLoading | **160 / 160** |
| 有 UseSpecialLoop | **0 / 160**（直接 373 中 114 个为 True） |
| 不同 TSoundStream / 不同 FileName | **89 / 89**，全 `.wav` |
| Stream 目录 | Bullet 58、Canon 31 |
| Descriptor 目录（按不同对象） | Bullet 86、Canon 74 |
| 不同 TSoundSettings | **14**（普通 7 + LR 7） |
| 普通 / LR 共用 stream | 12（2 个 155mm wav + 10 个 Impact wav：103548、108461、113806–113815） |

* normal settings（7）：97061、102922、103993、113759、113779、113785、113802；LR settings（7）：100637、94148、102924、103440、113760、113780、113786。它们都是 TSoundSettings 全库 25 个里的同一批共享对象；`Use_3D` / `UseLoopMarker` / `UseMicroCanon` 均 True，`Fader_Link=Generated`。
* 160 个 descriptor 的 identifier：普通 **0/63** 带 `_LR`，LR **97/97** 带 `_LR`；但 LR 文件名只有 **71/97** 带 `_LR`（26 个不带）——LR 是通道身份，不是文件名后缀。
* 普通 63 个 descriptor → 43 个 stream，LR 97 个 → 58 个 stream，并集 89、交集 12。

### 3.5 谁的单位可达（反向 BFS 概况）

* 66 个 list owner 中 **46 个**反向可达 ≥1 个 `TUniteAuSolDescriptor`，**20 个 0 单位可达**：11 个在 `TImpactHappening #113629` 子树、8 个是 0 入边 TSH、1 个是 #113350。
* 65 个列表里 **21 个 0 单位可达**：19 个在 #113629（113715–113749 中的 19 个）；2 个（#113852、#113853）只被孤儿 TSoundHappening #113851 引用。
* 单位可达 top（反向 BFS 能到达的不同 TUniteAuSolDescriptor 数，含所有复用路径，**不是**权威使用/触发次数）：#94189 177、#108721 145、#108722 135、#108718 106、#94206 104、#108719 101、#95033 69、#95032 65、#94118 63、#95024 49、#95025 48、#94117 47、#94787 24、#108850/108851 22、#94368/108929 21、#108753/108754 20、#94786 18。

## 4. 典型样本

| 列表 | 字段 | 项/去重 | 内容（文件） | settings | 上游 |
|---|---|---|---:|---:|---|
| #94117 | SDL | 2 / 2 | SFX_Tir_Canon_155.wav、SFX_Tir_Canon_155_2.wav | 97061 | 6 TSH / 47 单位 → M109 等 |
| #94118 | LRL | 4 / 4 | SFX_Tir_CanonAP_5_Instant_01..04_LR.wav | 100637 | 4 TSH / 63 单位（M109） |
| #94189 | LRL | 7 / 4 | SFX_Tir_Canon_105_LR.wav、_LR2、_LR3、_LR4（3 个 ×2） | 100637 | 2 TSH / 177 单位 → AMX-30B 等 |
| #94206 | LRL | 9 / 5 | SFX_Tir_Canon_120_LR.wav、_LR2.._LR5（后 4 个 ×2） | 100637 | 4 TSH / 104 单位 → 2S1 Gvozdika 等 |
| #84571 | LRL | 4 / 4 | SFX_Tir_CanonAP_3_Instant_01..04_LR.wav | 94148 | 1 TSH（#64562，直挂）/ 1 单位 → Kyu_MAT_JAP |
| #95024 / #95025 | SDL / LRL | 3 / 3 | 762_600_rpm_auto*.wav / _LR*.wav | 103993 / 103440 | #82483 / 49、48 单位 → Stridsvagn 103B（tir_c） |
| #108906 / #108907 | SDL / LRL | 4 / 4 | 556_singles*.wav / _LR*.wav | 103993 / 103440 | #103889、#104692（5 连响）/ 13 单位 → FKP 等 |
| #113715 | SDL | 4 / 4 | SFX_Impact_Ground_Bullet_1..4_01.wav | 113802 | #113683 / #113629 impact 子树 / 0 单位 |
| #94786 / #94787 / #95966 | LRL / LRL / SDL | 4/4/2，全 TRAN | 见 §2.1 | – | 18 / 24 / 2 单位；含 #83618 全 TRAN |

### 4.1 M109 #19318 的标准列表对：#94117 / #94118

```text
Unit_M109 #19318 (TUniteAuSolDescriptor)
 └ Modules[10][ApparenceModel] → TApparenceModelModuleDescriptor #25173
   └ Depiction → TTimelyReceiverFactoryCarrier #38391
     └ DepictionTemplate → TDepictionTemplate #50762
       └ Actions['weapon_effet_tag1','tir','1'] / ['weapon_effet_tag2','tir','1'] → TCompositeHappening #59000
         └ SubHappenings[1] → TSoundHappening #81181
           ├ SoundDescList   → TSoundDescriptorList #94117
           │     Items = [102827 → SFX_Tir_Canon_155.wav, 102828 → SFX_Tir_Canon_155_2.wav]
           │     PlayInRandomOrder = True（settings 97061）
           └ SoundDescLRList → TSoundDescriptorList #94118
                 Items = [102829–102832 → SFX_Tir_CanonAP_5_Instant_01..04_LR.wav]
                 PlayInRandomOrder = True（settings 100637）
```

* #94117 被 6 个 TSoundHappening 共用（含孤儿 #113863）；#94118 被 4 个共用（#81181、#81308、#84251、#89581）。改任一对象都会影响多个炮兵单位。

### 4.2 重复槽样本：#94189（105mm LR）与 #94206（120mm LR）

* **#94189**（owner #81246、#81489；AMX-30B #18674 链）：7 槽 = `[102898, 102899, 102900, 102901, 102899, 102900, 102901]`，即 4 个候选里 102899/102900/102901 各占 2 槽，102898 占 1 槽。文件 `SFX_Tir_Canon_105_LR.wav`、`_LR2`、`_LR3`、`_LR4`；设置 100637。2 个 TSH owner 覆盖 177 个可达单位。
  * 链：`Unit_AMX_30B #18674 → ApparenceModel #21205 → Depiction #34743 → TDepictionTemplate #47567 → Actions['weapon_effet_tag2','tir','1'] → TCompositeHappening #59434 → SubHappenings[1] → TSoundHappening #81246 → SoundDescLRList #94189`。
* **#94206**（owner #81268、#81566、#85286、#113862）：9 槽 = 102909×1 + 102910–102913 各×2；文件 `SFX_Tir_Canon_120_LR.wav`、`_LR2.._LR5`；设置 100637。2S1 Gvozdika #18640 → #20945 → #34491 → #47394.Actions['weapon_effet_tag1','tir','1'] → #59115 → [1] → #81268 → #94206。
* 如果重复槽真是权重，#94189 中 99 会以 2/7 的期望出现；若按去重对象均匀抽则 1/4。**这是 SDL-T3 要测的**；原版没有一个明确的 weight 字段。

### 4.3 同构 4 项 LR 列表：#94118（CanonAP_5）/ #94120（CanonAP_3）

* #94118 = `SFX_Tir_CanonAP_5_Instant_01..04_LR.wav` 4 个变体，settings 100637，owner #81181（M109 链）、#81308、#84251、#89581，共 63 个单位可达。它的同 owner 普通声道兄弟是 #94117（2 个 155mm wav，settings 97061）。
* #94120 = `SFX_Tir_CanonAP_3_Instant_01..04_LR.wav`（4 项，settings 100637），只被 #81183 用（14 单位可达）。同一口径的 LR 列表存在多份同构副本（#94118/#94120/#94189/#94206/…），共享是 owner 级而非全局模板。

### 4.4 直接挂在 `TDepictionTemplate.Actions` 的列表：#84571

* `Unit_Kyu_MAT_JAP #19235 → #24705 → Depiction #37942 → TDepictionTemplate #50343 → Actions['weapon_effet_tag1','tir','1'] → TSoundHappening #64562`（**没有 composite 包装，直接挂在 Actions 上**）`→ SoundDescLRList #84571`。
* #84571 = 97062–97065 → `SFX_Tir_CanonAP_3_Instant_01..04_LR.wav`，settings 94148。
* 原版 99 条列表入边中只有这一条是从 `TDepictionTemplate.Actions` 直挂 TSH 进来的（TSH #64562 是 11 个直挂 TSH 中唯一带列表的）。其余 98 条都经 TCompositeHappening/ TSelectHappening 的 TSoundHappening owner。

### 4.5 连发 `tir_c` 与步兵列表：#95024/#95025、#108906/#108907

* **Stridsvagn 103B #19895**：`Modules[10][ApparenceModel] #28499 → Depiction #41472 → DepictionTemplate #53564 → Actions['weapon_effet_tag3','tir_c','1'] → TCompositeHappening #61148 → SubHappenings[1] → TSoundHappening #82483`。
  * SoundDescList #95024 = 103542–103544 → `762_600_rpm_auto.wav`、`_2`、`_3`（settings 103993）；SoundDescLRList #95025 = 103545–103547 → `_LR.wav`、`_2_LR`、`_3_LR`（settings 103440）。
  * **列表可以出现在 `tir_c` 连发键**，不是单发专属；但 #82483 自己没有 Repetition 字段。#105460 也与 #82483 共享 #95024（#95024 的 owner 是 #82483、#105460）；#95025 只被 #82483 用（见 JSON）。
* **FKP #18993（步兵）**：`Modules[13][GroupeCombat] → TModuleSelector #23210.Default → TGroupeCombatModuleDescriptor #36627 → GfxWeaponModels #49124 → TWeaponModelHolder #62496 → TTimelyReceiverFactoryCarrier/GfxWeaponModel #62496 → DepictionTemplate #83304 → Actions['weapon','1'] → TCompositeHappening #95714 → [1] → TSoundHappening #103889 → SoundDescList #108906 / SoundDescLRList #108907`。
  * #108906 = 111394–111397 → `556_singles.wav`、`_2.._4`（settings 103993）；#108907 = 111398–111401 → `_LR.wav`…（settings 103440）。
  * **TSH #104692 用这一对 #108906/#108907，#106132 用同构的另一对 #108928/#108929**；它们是 66 个 list owner 中仅有的 2 个带 `RepetitionPeriod≈0.166667` + `RepetitionCount=5` 的：连发/点射时列表随机与重复字段可以同时存在。

### 4.6 Impact 子树：#113715（0 单位可达）

`TMimeticWorldDescriptor #113619.Happenings['impact'] → TCompositeHappening #113622 → SubHappenings[1] → TImpactHappening #113629 → Happenings[0][3] → TSelectHappening #113653 → SubHappenings[0] → TSoundHappening #113683 → SoundDescList #113715`。

* #113715 = 113750–113753 → `SFX_Impact_Ground_Bullet_1_01.wav`..`_4_01.wav`，settings 113802（Impact_…）。
* #113629 子树可达 **21 个 TSH / 19 个 TSoundDescriptorList**（113715–113749 里的 19 个），全部 0 单位可达（它们由全局 impact 系统触发，经 TMimeticWorldDescriptor 而不是单位 Actions）。19 个 **Impact** 列表用 7 个 Impact settings（113759/113760/113779/113780/113785/113786/113802）。
* 另有 **#113852/#113853**（2 个列表，#113851 的 SDL/LRL，普通和 LR 各 2 项），其 owner #113851 是 0 入边孤儿。这两个列表也 0 单位可达。

### 4.7 TRAN-only 列表与活动单位

* #83618（= `Unit_G6_Renoster_SA #19054` 的链：`#19054 → #23590 → #36974 → #49413.Actions['weapon_effet_tag1','tir','1'] → #63033 → [1]`）没有 SoundDesc / SoundDescLR，只有 `SoundDescList=#95966`（`Fx_Amphibie_Splash`、`Fx_Deplacement_Amphibie_NoPropulsion`）+ `SoundDescLRList=#94787`（`SFX_Tir_CanonAP_2_Instant_01` 等 4 个）——**两个都是 TRAN-only**。
* #81888/#81889（B1 Centauro_ITA 等 18/24 单位可达；`#60063/#60064`）的 `SoundDesc` 是 `TRAN Camera`，并各带 `SoundDescLRList #94786/#94787`。其他 4 个 TRAN 组合 owner 的 SoundDesc 是 `FX_Tir_Rocket_M752_Lance` / `DynamicCampaignShadingScene`。
* 所以 TRAN-only 列表**不是没人用的死数据**：它们连着活动单位和 impact 链，但字段里是 UI/Shader/材质/两栖名。不要直接删，也不要用作新建模板；运行期行为见 SDL-T5。

## 5. T-34 与列表

**T-34 的 TSoundDescriptorList 数为 0**。从 `Unit_T34_85M #19914` 可达的 3 个 TSoundHappening：

| TSH | 键 / 链 | 声音字段 | descriptor |
|---|---|---|---|
| #81412 | tag1/tag2 → #59858/#59859 → [1] | SoundDesc #94350、SoundDescLR #94351 | 85mm 普通/LR，单值 |
| #81185 | tag3 tir_c → #59002 → [1] | SoundDesc #94122、SoundDescLR #94123 | 12.7mm 连发，单值 |
| #108474 | 烟雾 `fx_smoke_sound` | SoundDesc #111218、SoundDescLR #111219 | 烟雾循环，单值 |

三者都直接指向 `TSoundDescriptor`，没有任何 `SoundDescList` / `SoundDescLRList`。**要学列表请看 M109 #19318 → #81181 → #94117/#94118，或上面 §4 的样本；不要照 T-34 抄出“列表不存在”的结论。**

## 6. 怎么用 / 怎么改（可操作清单）

1. **找链**：单位 → `Modules[...][ApparenceModel]` → `TApparenceModelModuleDescriptor.Depiction` → carrier → `TTimelyReceiverFactoryCarrier.DepictionTemplate` → `TDepictionTemplate.Actions[键]` → `TCompositeHappening.SubHappenings[1]` → `TSoundHappening` → `SoundDescList` / `SoundDescLRList`。
   * 标准地面单位：`Modules[10][ApparenceModel]`（M109 等）；
   * 步兵：`Modules[13][GroupeCombat]` → `TModuleSelector.Default` → `TGroupeCombatModuleDescriptor.GfxWeaponModels` → `TWeaponModelHolder.GfxWeaponModel` → DepictionTemplate（FKP #18993）；
   * 少数直接挂：`TDepictionTemplate.Actions['weapon_effet_tag1','tir','1']` → TSoundHappening #64562 → #84571；
   * 键：`[weapon_effet_tagN,'tir'|'tir_c', slot]`，步兵 `['weapon',N]`；烟雾 `['fx_smoke_sound']`。
2. **查共享再克隆**：先读 `distribution.sharing.shared_lists`。列表本身 20/65 共享，且列表内的 `TSoundDescriptor`、`TSoundStream`、`TSoundSettings` 也共享（如 #94117 6 个 owner / 47 单位；#94118 4/63；#94206 4/104）。克隆整条链：单位 → 模板 → composite → TSoundHappening → TSoundDescriptorList → 每个要换的 TSoundDescriptor → TSoundStream（→ FileName） / TSoundSettings。
3. **改 Items**：在克隆列表里增删 `TSoundDescriptor` 引用。保持 2–9 项（原版）；`PlayInRandomOrder=True`。要增加随机变体就多加 descriptor（克隆 + 新 stream）；要加权可重复同一 descriptor（6 个原版 LR 列表有重复槽，未实测）；不要对原版 Items 去重。
4. **改音频/距离/音量**：不要改列表——改 `TSoundDescriptor.TheSoundStream.FileName`（`.wav` 逻辑路径）和 `TSoundDescriptor.SoundSettingsForLoading` 的 `TSoundSettings`（FadeIn/FadeOut 3D 距离、VolumeRef、Use_3D 等；TSoundSettings 独立深档尚未交付，暂参见 [TSoundHappening.md](TSoundHappening.md) §3）。克隆前记得这些 settings 也高度共享（列表用的 14 个，普通 7 / LR 7）。
5. **单值 ⇄ 列表**：原版同声道 0 例并存。若从 T-34 这种单值 TSoundHappening 改列表：清掉同声道的 `SoundDesc`（普通）或 `SoundDescLR`（LR），再填 `SoundDescList` / `SoundDescLRList`；另一声道可保持单值。若两个声道本来各有列表（33 例）就两边分别改。把单值 descriptor 直接塞进列表前，确认它带 `SoundSettingsForLoading`；原版列表 160 个全部带、0 个 UseSpecialLoop，而直接单值里有 4 个没 settings、114 个 UseSpecialLoop=True。
6. **选模板**：
   * 普通 155mm 随机 2 变体：#94117（2 项）→ 克隆；长距离：#94118（4 项）或 #94189（带权重）/ #94206。
   * 普通 762 自动炮 + LR：#95024/#95025（tir_c）。
   * 步兵 5 连发：#104692/#106132 用的 #108906/#108907 或 #108928/#108929（RepetitionPeriod=1/6, Count=5）。
   * 不要拿 #94786/#94787/#95966（TRAN-only）、#113715 等 impact 列表（0 单位）或 #94189 等 4-owner 共享列表直接当新模板而不克隆。
7. **新列表**（只应出现在 NDF 的 `TSoundDescriptorList` 对象；WSD 文本示例来自 rd_mod 作者，**不是原版**）：`TSoundDescriptorList { Items : [引用...], PlayInRandomOrder : True }` 作为 TSoundHappening 的 `SoundDescList` / `SoundDescLRList` 对象引用。原版 65 个里没有名称字段，也没有 `ClassNameForDebug`；编辑时不要试图给它加名字。WSD 例：[XJU9_ZTZ_99A_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd) L443–500（5 项 LR 列表）；[XJU9_ZTQ15_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTQ15_CHI.unit.wsd) L443/L553 同一个 object_79 被两个 `SoundDescLRList` 字段引用。
8. **回读检查**：Items 每个 id 存在且是 TSoundDescriptor（或有意保留的 TRAN）；总数 2–9；`PlayInRandomOrder` 是 True；同声道单值未同时填；对共享计数不减少（原版 65 列表/99 边/66 TSH 仍可解析）；没有改到原共享对象；如果修改模板/父 composite 也要克隆。对实验可读 [TSoundDescriptorList.json](../../../data/modules/deep/TSoundDescriptorList.json) 的 tests（SDL-T1…T8）。

## 7. 坑（速查）

* **共享是常态**：65 个列表只有 45 个单 owner；#94117 6 owner/47 单位可达、#94118 4/63、#94206 4/104、#94786 4/18、#94787 4/24；#94189 仅 2 owner 但 177 单位可达。不克隆就改会波及多武器/多单位。
* **T-34 0 列表**：T-34 的 3 个 TSH 都是单值 descriptor；不要拿 #81412 当列表例子。
* **TRAN-only 不是 TSoundDescriptor**：3 个列表共 10 项；解析 Items 必须同时处理 `ObjectReference` 与 `TransTableReference`。这些列表连着活动单位（#83618 双列表全 TRAN；#81888/#81889 的 SoundDesc 也 TRAN），不要删，但不要照抄。
* **不要去重**：6 个 LR 列表有 16 个同列表重复槽；196 objectRef 去重 160；36 条重引用 = 16 同列表 + 20 跨列表。重复权重未实测。原版没有显式 weight/probability 字段。
* **列表内的 descriptor 也共享**：160 个只对应 89 stream / 14 settings；20 个 descriptor 跨列表、12 个占 3 槽。只克隆列表不够；改 descriptor/stream/settings 也要克隆。
* **普通/LR 完全分家**：25 个普通列表（63 descriptor，0 个 `_LR` identifier）对 40 个 LR 列表（97 descriptor，97/97 `_LR`）；0 列表跨字段。但 LR 文件名只有 71/97 带 `_LR`，且 normal/LR 共享 12 stream（2 个 155mm + 10 个 Impact）；不要靠文件名或“LR 必须换 wav”判断。
* **UseSpecialLoop 列表里 0/160**，直接可达 373 里 114/373 True；4 个直接 descriptor 无 settings。把直接开火 descriptor 塞进列表前先测。
* **同声道单值/列表互斥是数据规律**（0 例并存）；从单值 TSH 改列表要清掉同声道单值 field；另一个声道可留单值（原版有 24 SD+LRList、2 LR+SDL、1 SDL only、6 TRAN SD+LRList、33 双列表）。
* **top-level 不是全集**：仅 #94787；无名字字段；只能按 id / 引用链定位。不要用 top-level 遍历。
* **长度 2–9 只是原版范围**（2:28…9:2）；空/1 项/>9 未出现，引擎是否允许未知（SDL-T6）。
* **PlayInRandomOrder=False 无原版样本**；不要假设它等于顺序播放。也不等于 TSoundSettings 的 `UseLoopMarker` / `Looping`。
* **列表不存音量/距离/循环/重复**；这些分别在 `TSoundSettings` 与 TSoundHappening 的 Repetition 字段。66 个 list owner 里仅 #104692/#106132 有 Repetition（1/6 s×5）；无 InfiniteLoop。
* **0 单位可达的列表 21 个**：19 个在 TImpactHappening #113629 子树（113715–113749 里的 19 个）、2 个（#113852/#113853）只被孤儿 TSH #113851 用。20 个 owner 0 单位（11 impact、8 个 0 入边 TSH、#113350）。#94117 还被孤儿 #113863 引用。
* **66 个 owner 字段组合**：双列表 33、SD+LRList 24、TRAN SD+LRList 6、LR+SDL 2（#104555/#113863）、SDL only 1（#113683）；0 个 owner 把同一列表挂两字段；不要假设列表只属于一个 owner。
* **不要混淆**：TSoundDescriptor（单声+stream+settings）、TSoundHappening（事件+重复字段）、TSoundManager（全局单例）。本类没有 FS 路径；`TSoundDescriptorList` ≠ 列表文件/资源。

## 8. 未决问题与实验规格（全部 `not_run`）

| 实验 | 问题 | 实验规格（摘要） |
|---|---|---|
| SDL-T1 | True 真的是在 Items 中随机抽一条吗？ | T-34 克隆链（#19914/#53658/#59858/#81412），清 `SoundDesc`，把 `SoundDescList` 指向克隆的 #94117，Items=[sd85（#94350 克隆）, sd120（#94350 克隆，TheSoundStream→#102908 SFX_Tir_Canon_120.wav）]，开 20 炮看 85/120 序列。 |
| SDL-T2 | `PlayInRandomOrder=False` 是顺序、固定首项、还是仍随机？ | 同 SDL-T1，只把布尔改 False；开 20 炮；`True` 对照。 |
| SDL-T3 | 重复引用是否权重？ | Items=[sd85, sd120, sd120] vs [sd85, sd120]；True；各 30 炮，统计比例（期望 1:2 vs 1:1 vs 去重）。 |
| SDL-T4 | 同一列表能同时做两个声道吗？ | T-34 克隆 TSH 清掉两个单值 field，`SoundDescList` 和 `SoundDescLRList` 都设=listX（[sd85,sd120]），近/远各 10 炮。原版 0 例。 |
| SDL-T5 | TRAN-only 列表如何解析？ | T-34 克隆链清两个单值 field，`SoundDescList=#95966`（或 #94786/#94787），开炮看日志/静音/崩溃；或直接试 G6 Renoster #19054（原版双 TRAN 列表）。 |
| SDL-T6 | 引擎允许空/1 项/10 项吗？ | listX=[]、[sd85]、10 槽（重复也可）；各开 4 炮，观察加载/日志/静音/崩溃。 |
| SDL-T7 | 列表 descriptor 设 `UseSpecialLoop=True` 会怎样？ | 用 12.7mm 连发克隆链（#59002/#81185/#94122/#94123）改列表项并对比 True/False 的节奏/尾音。列表 160 个原版全没写该字段。 |
| SDL-T8 | 一次触发抽一次还是每发重抽/叠播？ | 单发开炮一次，听是否同时出现 85 与 120；重复 10 次；连发链（#95024 的 762 自动炮或 #104692 的 5 连响）看每发是否重抽。 |

其它未决（完整 18 条见 JSON `open_questions`）：6 个重复列表为什么全是 LR 列表；只有 #94787 是 top-level 的含义；为什么列表只覆盖 160/6117 个 TSoundDescriptor；TRAN 名混入 UI/shader/材质名；列表长度是否硬限制；普通/LR 分离是引擎还是约定；缺省 `PlayInRandomOrder` 是否为 True；#113629 impact 子树 19 个列表 / 0 单位是否未启用；20 个 0 单位 owner（11 impact + 8 孤儿 + #113350）的用途；`UseSpecialLoop` 对列表是否生效；共享列表改动是否即时生效；无名称字段时编辑器如何显示列表；Items 能否放 TSoundDescriptor 以外的对象。

## 9. 关键证据与来源

1. **全量重算**（2026-12-21）：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类。脚本只读放 `%TEMP%\tsdl_deep\`（用 `core/ndf.py`）。得到：65 实例；2 声明属性；206 项 = 196 object + 10 TRAN；160 distinct descriptor；99 入边 / 66 TSH owner；45 单 owner + 20 共享；14 settings；89 stream；0 UseSpecialLoop；1 top-level。全部细节见 [JSON](../../../data/modules/deep/TSoundDescriptorList.json)。
2. **schema**：[schema_reference.json](../../../data/reports/schema_reference.json) `TSoundDescriptorList`：objects=65；Items(List) used 65/65、samples `List[4]/List[2]/List[7]`；PlayInRandomOrder(Bool) used 65/65、sample `True`；和重算一致。[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L340 的 `TSoundDescriptorList | 65 | 2 | Items, PlayInRandomOrder` 一致。
3. **上游/下游交叉验证**：[TSoundHappening.md](TSoundHappening.md) §2–§5（99 条列表入边、65 个列表、66 个 TSH owner 的原始数字）和 [TSoundDescriptor.md](TSoundDescriptor.md)（196 个 Items / 62 个列表 / 160 distinct；列表目标 UseSpecialLoop 0/160；160 与 213 直接目标无交集；14 settings）；[TSoundStream.md](TSoundStream.md)（stream→FileName→.ess）。本档重算了这些数和 owner / 单位链。**注意 TSoundHappening.md L143 与 JSON 中“去重后 180”为误，应为 160**（[TSoundDescriptor.md](TSoundDescriptor.md) L191/L227 已订正）。
4. **T-34 链**：[TSoundHappening.md](TSoundHappening.md) §5（#81412 85mm、#81185 12.7mm、#108474 烟雾，均单值）；本档复核从 #19914 可达列表 = 0。
5. **代表链**（逐字段验证的 id 链）：M109 #19318→…→#81181→#94117/#94118；AMX-30B #18674→…→#81246→#94189；2S1 Gvozdika #18640→…→#81268→#94206；Stridsvagn 103B #19895→…→#82483→#95024/#95025；Kyu_MAT_JAP #19235→…→#64562→#84571；FKP #18993→…→#103889→#108906/#108907；#113629→#113653→#113683→#113715。完整链见 JSON `relations.examples` / `evidence`。
6. **社区/源码**：[WGRD Mod Toolkit weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md) L28–55（Normal vs Long-range 两个声道；sound collection 的 **Play in random order 默认开启**；settings 在条目上；Change sound 保留 settings）。[rd_mod XJU9_ZTZ_99A_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd) L443–500 是 5 项 TSoundDescriptorList 的文本样本；[XJU9_ZTQ15_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTQ15_CHI.unit.wsd) L443/L553 同一列表对象被两个 SoundDescLRList 字段共享。Toolkit 的 `parameters/effects.md`、`visuals.md` 已查，不含 SoundDescriptorList；rd_mod `development/docs/*.md` grep sound/audio/SFX 无匹配。
7. **搜索记录**：`web_search` 查过 `"TSoundDescriptorList"` Wargame、`"PlayInRandomOrder" "SoundDescList"`、`Wargame Red Dragon sound descriptor list modding`——没有相关可用结果。有效社区资料为仓库内镜像的 Toolkit 文档与 rd_mod 源码。
8. **仓库文档**：[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.1–3.3 L140–195（三层声音链、加声音 4 步）；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §1.3–1.4（严格 schema、弱类型引用）与 §3.7 L355–388（Actions↔EffectTag）；[03-visual.md](../03-visual.md) L259–274（旧浅层 TSoundHappening 节）；[00-overview.md](../00-overview.md) §3（共享必克隆）/§4（实验）/§6（方法）。

### 对既有档案的订正

* [TSoundHappening.md](TSoundHappening.md) L143 与 [TSoundHappening.json](../../../data/modules/deep/TSoundHappening.json) `key_fields[SoundDescList].edit_tip` 的“列表去重后 **180** 个 descriptor”应改为 **160**（196 个 objectRef 去重后；与 TSoundDescriptor.md 一致）。36 条重引用 = 16 个同列表重复槽 + 20 个跨列表额外引用；10 个 TRAN 不是 descriptor。
* TSoundHappening.md L71 的“63 次引用…合计 252 项=220 descriptor+32 TRAN”只是 **SoundDescLRList 按引用边累计**；SoundDescList 按边是 98 项=94+4；按唯一列表是 206 项。两种口径不要混。
* TSoundDescriptorList 65 个中仅 #94787 为 top-level（不是全部 top-level）；不要用 top-level 集合枚举本类。
