# TGdcFastAccessKey · GDC 快速访问键（动画状态查找键：Key × Mask × Variant × Version）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-gdcfastkey` · 状态 **needs_test** · 置信度 **确定**（类结构、计数、引用、共享、值分布为全量只读重算；运行时消费方式未实测，见 §8）
>
> 机器可读版：[`data/modules/deep/TGdcFastAccessKey.json`](../../../data/modules/deep/TGdcFastAccessKey.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）+ `data/reports/schema_reference.json`。所有统计为对本库的只读重算（%TEMP% 脚本）；未启动游戏、未改 NDF。

## 0. 一句话

**`TGfxDescriptorAnimation.FastAccesKey` 指向的叶子查找键值对象**：254 个对象，每个只有 2–4 个标量字段（Key / Mask / 可选 Variant / 可选 Version），没有任何出向引用。它不是动画片段、不是 `t_`/`b_` 的 MapList，也不是带 `0xFF00`/`0x00FF` 的骨骼掩码。全库 309 个 gfx 各引用它 1 次（唯一入边来源）；254 个 `(Key,Mask,Variant,Version)` 签名全不重复。188/254 个键可从 2,204 个单位到达（186 个各 372 个步兵单位、2 个 STAND 键各 1,122 个单位），其余 66 个 = 64 个 Version=2（孤儿 `_replace` 组）+ 2 个 KEY 占位（孤立动画树）。

| 问题 | 答案（本轮全量重算） |
|---|---|
| 它是什么 | 254 个 `TGdcFastAccessKey`；4 个标量属性 `Key`/`Mask`/`Variant`/`Version`；**0 条出边** |
| 谁引用它 | **只有** `TGfxDescriptorAnimation.FastAccesKey`：309 条入边 / 309 个 gfx；254/254 个键都被引用（0 零入边） |
| 间接上游 | `TUniteBehaviourDescriptor.AnimationFastAccessor`（372）+ `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor`（27）→ accessor → multiple → holder MapList → gfx → **本类** |
| 值域 | Key **89** 种；Mask TOP **127** / BOTTOM **127**；Variant 1×6、2×6（缺省 0）；Version 全 =2×64（缺省 0） |
| 共享 | key 入度 235×1、15×2、2×4、1×19、1×17；最大 `#108562/#108563` STAND（4 gfx，1,122 单位）；`#114534/#114535` KEY（19/17 gfx，0 单位） |
| 单位覆盖 | **1,122 / 2,204** 单位；**188 / 254** 键；186 个各 372 单位、2 个 STAND 各 1,122；66 个 0 |
| T-34 | 不用：`Unit_T34_85M` #19914 的 295 个可达对象里 0 个本类 / gfx / holder |

## 1. 对象图里的位置

```text
Unit_CHI_85_Riflemen #18880
 └ Modules['GroupeCombat'] → TGroupeCombatModuleDescriptor #35973
    └ BehaviourDescriptor → TUniteBehaviourDescriptor #48544
       └ AnimationFastAccessor → TUnite_Gdc_AnimationFastAccessor #61446
          └ ResourceAnimationHolder → TMultipleResourceAnimationMapHolder #82687
             └ ResourceAnimationsList[1] → TResourceAnimationMapHolder #95221   (62 键)
                └ ResourceAnimations : MapList
                   t_course     → TGfxDescriptorAnimation #102937 ─FastAccesKey→ TGdcFastAccessKey #108521 {Key=COURSE, Mask=TOP}
                   b_course     → #102938 ─FastAccesKey→ #108523 {COURSE, BOTTOM}
                   t_stand      → #102977 ─FastAccesKey→ #108562 {STAND, TOP}      ※ 4 个 gfx 共用；1,122 单位
                   b_stand      → #102978 ─FastAccesKey→ #108563 {STAND, BOTTOM}
                   t_stand_vise → #102965 ─FastAccesKey→ #108550 {STAND_VISE, TOP}
                   t_course2    → #102939 ─FastAccesKey→ #108524 {COURSE, TOP, Variant=1}
                   t_course3    → #102941 ─FastAccesKey→ #108526 {COURSE, TOP, Variant=2}

未接线的 G4（另一条 MapList，0 个单位可达）：
TMultipleResourceAnimationMapHolder #114362  ← 0 个 accessor 引用
 └ ResourceAnimationsList = [#114363(G4 80键), #114364(G0 62键), #114365(G1 110键), NULL]
    └ #114363: t_stand_vise_replace → #114368 ─FastAccesKey→ #114447 {STAND_VISE, TOP, Version=2}

孤立动画树（0 个单位可达，root 无入边）：
TDepictionAnimationTreeNode #114509
 └ … → Animations → TGfxDescriptorAnimation #114517 ─FastAccesKey→ #114534 {Key=KEY, Mask=TOP}
```

- **出边 = 0**：4 个字段全是标量（`Key`/`Mask` TableString；`Variant`/`Version` Int32），无 `ObjectReference`/`List`/`MapList`，连 `ClassNameForDebug` 都没有。
- **直接入边 = 309**，全部是 `TGfxDescriptorAnimation.FastAccesKey`（309/309 gfx 都填；无空、无 missing；254 个目标 distinct）。没有任何其它类/字段入边。
- **`TUniteBehaviourDescriptor` 并不直接引用本类**：它 46 个字段中只有 `AnimationFastAccessor` → accessor（不是 key）。从 Behaviour 到 key 要经过 5 层对象（accessor → multiple → leaf holder → MapList 值 gfx → FastAccesKey）。
- **T-34 不用**：`Unit_T34_85M` #19914 BFS 295 个对象里没有 `TGdcFastAccessKey` / `TGfxDescriptorAnimation` / `TResourceAnimationMapHolder` / `TMultipleResourceAnimationMapHolder`。坦克走另一套外观/程序化骨骼，缺这串对象正常。

## 2. 全量数据画像（254）

### 2.1 声明属性（4 个）

| 属性 | 类型 | 填充 | 分布（缺省=0） | 含义 |
|---|---|---:|---|---|
| `Key` | TableString | **254 / 254** | 89 种（全大写状态代码） | 状态码：COURSE、STAND、TIR、TIR_SECONDAIRE、ACCROUPI_VISE、STAND_VISE_SPECIAL… |
| `Mask` | TableString | **254 / 254** | TOP 127 / BOTTOM 127 | 层标识；不是位掩码（0xFF00 等不在这里） |
| `Variant` | Int32 | **12 / 254** | 1×6、2×6 | 变体（仅 COURSE/DEROUTE/TIR_SECONDAIRE） |
| `Version` | Int32 | **64 / 254** | 全 =2 | `_replace` 组（仅 32 个状态 ×2 mask） |

- schema_reference 一致：objects 254；`Key` TableString 254/254，`Mask` TableString 254/254，`Version` Int32 64/254，`Variant` Int32 12/254。**注意 schema_reference 的 samples 是 STRG 下标**：`28909`→`COURSE`、`28910`→`TOP`、`28920`→`BOTTOM`；本档案全用解析后的字符串。
- 类 index **235**；属性 id：1415 Key、1416 Mask、1417 Variant、1627 Version。
- id 分 4 段：**108521**（1 个）、**108523–108709**（187 个）、**114445–114508**（64 个）、**114534–114535**（2 个）。
- 属性集形态：`Key+Mask` **178** 个；`Key+Mask+Version` **64** 个；`Key+Mask+Variant` **12** 个；**无**同时带 Variant+Version 的对象；无额外字段、无 `ClassNameForDebug`、无 ObjectReference。
- **254 个 `(Key,Mask,Variant,Version)` 签名全不重复**；254/254 被引用（见 §2.3）。

### 2.2 89 个 Key 的家族与对象数

| 组 | Key 数 | 对象数 | 说明 |
|---|---:|---:|---|
| 仅基础态（Variant=0、Version=0、非 _SPECIAL、非 KEY） | 45 | 90 | 每 Key TOP+BOTTOM 各 1；清单见附录 A |
| 变体族 `COURSE` / `DEROUTE` / `TIR_SECONDAIRE` | 3 | **18** | 每 Key 6 个对象：基础 TOP/BOTTOM + Variant=1 TOP/BOTTOM + Variant=2 TOP/BOTTOM |
| `Version=2` 的 `_replace` 态 | 32 | **128** | 每 Key 4 个对象：Version=0 基础 TOP/BOTTOM + Version=2 TOP/BOTTOM；8 核心态 × 4（基础/_SUPPRESSED/_PINNED/_COWERING） |
| `_SPECIAL` 副武器/特殊态 | 8 | 16 | STAND_VISE_SPECIAL、COURSE_VISE_SPECIAL、COURSE_DROITE_VISE_SPECIAL、COURSE_GAUCHE_VISE_SPECIAL、COURSE_ARRIERE_VISE_SPECIAL、TIR_SPECIAL、TRANSITION_TO_SPECIAL、TRANSITION_FROM_SPECIAL |
| `KEY` 占位 | 1 | 2 | 仅 #114534/#114535，孤立动画树占位 |
| **合计** | **89** | **254** | 3 个键×6 + 32 个键×4 + 其余 54 个键×2 |

- `Version=2` 的 32 个 Key = 8 个核心态（**ACCROUPI_VISE、STAND_VISE、COURSE_VISE、COURSE_DROITE_VISE、COURSE_GAUCHE_VISE、COURSE_ARRIERE_VISE、RECHARGE、TIR**）× {基础, `_SUPPRESSED`, `_PINNED`, `_COWERING`}；完整清单见附录 A。它们全部同时有 Version=0 的基础对象。
- 变体族 3 个 Key：Variant=1/2，只在这 3 个 Key 上出现。
- 对象最多的 Key 是 `COURSE` / `DEROUTE` / `TIR_SECONDAIRE`（各 6 个对象）。

### 2.3 入边、引用、共享

| 事实 | 数字 |
|---|---:|
| 本类实例 | 254 |
| 入边总数 / 来源 | **309**，100% `TGfxDescriptorAnimation.FastAccesKey` |
| 被引用的 key / 零入边 | 254 / **0** |
| 入度 1 / 2 / 4 / 17 / 19 | 235 / 15 / 2 / 1 / 1 个 key |
| 本类出边 | 0 |

**共享清单（入度>1 的 19 个 key 对象；另附 #108697 作对照）**

| key | 签名 | 入度 | 来源 gfx | 单位可达 |
|---|---|---:|---|---:|
| #114534 | KEY / TOP | **19** | 36 个只用树的 gfx 中的 19 个（如 #114517、#114521、#114540…） | 0 |
| #114535 | KEY / BOTTOM | **17** | 36 个只用树的 gfx 中的 17 个（如 #114518、#114522…） | 0 |
| #108562 | STAND / TOP | **4** | 102977 Fusilier_stand、111976 Driver_Stand、112042 Tireur_Debout、112160 Pilot_Stand | **1,122** |
| #108563 | STAND / BOTTOM | **4** | 102978、111977、112043、112161（对应上面 4 个的 BOTTOM） | **1,122** |
| 15 个 `_SPECIAL` 键对象 | 7 个完整键对 + COURSE_VISE_SPECIAL/TOP，各 ×2 | **2** | 1 个可达 G2 gfx + 1 个 G4 #114363 gfx（如 #108694→#103109 与 #114430） | 372 |
| #108697 | COURSE_VISE_SPECIAL / BOTTOM | **1** | 唯一 gfx #103112（同时被 G2 与 G4 #114363 用） | 372 |

- **key 级入度 ≠ 影响面**：235 个 key 虽然只被 1 个 gfx 引用，但那个 gfx 往往是全体步兵共用的。例如 `#108521`→gfx `#102937` 被 **375 个 holder** 引用（372 个行为 holder + 2 个共享外观 holder + 1 个孤儿 G0 holder #114364）→ 372 个单位。273 个被 holder 用的 gfx 合计 **70,598** 次引用。
- 这 2 个 STAND key 是唯一能把本类带到乘员单位的键：372 步兵 + 962 乘员 − 212 重叠 = **1,122** 个单位（旧 bigmek `units_using = 1122` 与此一致）。
- **gfx 层额外共享**（不是本类对象，但改 gfx.FastAccesKey 指针前要看）：309 个 gfx 中 273 个被 holder 用（70,598 条），38 个被树用（49 条），2 个两边都用（102977/102978）；36 个仅树用。完整分布见 `TResourceAnimationMapHolder` 档案。
- **没有来自其它类的入边**：全库递归扫描 126,019 个对象（含 List/MapList/Map 嵌套）只找到 `TGfxDescriptorAnimation.FastAccesKey` 这一个来源（309 条）；`TUniteBehaviourDescriptor` / `TCosmeticSkeletalAnimationOperatorDesc` / `TResourceAnimationMapHolder` 都不直接引用本类。

### 2.4 单位覆盖：188 / 254 可达，66 个 0

| 对象 | 总数 | 从 2,204 个 `TUniteAuSolDescriptor` 可达 | 不可达说明 |
|---|---:|---:|---|
| **TGdcFastAccessKey** | 254 | **188** | 66 = 64 个 Version=2 + 2 个 KEY |
| TGfxDescriptorAnimation | 309 | **194** | 115 = 36 个仅树用（KEY）+ 79 个在 #114363 |
| TResourceAnimationMapHolder | 1,149 | 1,143 | 6 = #114363/#114364/#114365 + #114623/#114629/#114635 |
| TMultipleResourceAnimationMapHolder | 400 | 396 | #114362 + 3 个晚出乘员 multiple |
| TUniteAuSolDescriptor | 2,204 | — | 1,122 个可达本类 |

- **188 个可达 key**：186 个各 **372** 个单位；**2 个 STAND 键各 1,122** 个单位（#108562/#108563）；其余 **66** 个 0。单位数由反向 BFS 逐 key 重算（2,204 个单位、93,867 个可达对象并集）。
- **194 个可达 gfx**：188 个各 372 单位、2 个 ×511（Driver_Stand #111976/#111977）、2 个 ×506（Pilot_Stand #112160/#112161）、2 个 ×9（Tireur_Debout #112042/#112043）；115 个 0。
- **66 个不可达 key 的组成**：
  - **64 个 Version=2**（id 114445–114508）：32 个 `_replace` 状态 × TOP/BOTTOM；全部只在 `#114363`（G4，80 键）里。
  - **2 个 KEY 占位**（#114534/#114535）：只被 36 个树内 gfx 引用。
- **不可达 gfx 的组成**：#114362 是唯一无 accessor 的 multiple（[#114363(80 条/80 distinct gfx), #114364(G0 62), #114365(G1 110), NULL]）。#114363 的 80 个 gfx 里 **79 个** 0 单位可达；唯一可达的是 **#103112**（`b_course_vise_special`，被 G2 的 375 个 holder 与 #114363 共用）。所以 115 = 36 仅树用 + 79。
- **T-34 / 载具**：`Unit_T34_85M` #19914 BFS（295 个对象）→ 0 个本类 / gfx / holder。

### 2.5 与叶子 MapList 键、gfx.Mask 的对应（一致性证据）

`TResourceAnimationMapHolder.ResourceAnimations`：**1,149 个 holder、70,598 条 MapList 条目、252 个 distinct 键（126 对 t_/b_）、273 个 distinct gfx**。

| 检查 | 结果 |
|---|---:|
| `t_…` → `FastAccesKey.Mask = TOP`；`b_…` → `BOTTOM` | **70,598 / 70,598** 一致 |
| 去掉 `t_`/`b_` 后 `stem.upper() == Key`（严格字面） | **66,034 / 70,598** 条（176 / 252 个 distinct 键） |
| 例外 | **4,564** 条 / 76 个 distinct 键 = 4,500 条变体（12 个 map 键 ×375 holder）+ 64 条 `_replace`（32 个 map 键 ×1，全在 #114363） |
| 按后缀规则归一后 | **70,598 / 70,598** 一致 |

> 对账：前序 `TResourceAnimationMapHolder` §3.3 的“70,522 条 / 76 条例外”是 **distinct-key 口径**（252 个键：176 个按字面匹配 + 76 个例外）；本表按 **MapList 条目** 重算是 66,034 条匹配 + 4,564 条例外。两者不矛盾。

**后缀规则（实测）**

| Key | Variant | MapList 键（t_/b_） | gfx FileName |
|---|---:|---|---|
| COURSE | 0（缺省） | t_course / b_course | Fusilier_course.Ase2NdfBin |
| COURSE | **1** | t_course**2** / b_course2 | Fusilier_course2.Ase2NdfBin |
| COURSE | **2** | t_course**3** / b_course3 | Fusilier_course3.Ase2NdfBin |
| DEROUTE | 1 / 2 | deroute2 / deroute3 | Fusilier_deroute2 / 3 |
| TIR_SECONDAIRE | 1 / 2 | tir_secondaire2 / tir_secondaire3 | Fusilier_grenade2 / 3 |
| 32 个 `_replace` 态 | Version=**2** | `<state>_replace` | 同名 `Fusilier_*`（如 t_stand_vise_replace→Fusilier_stand） |

**gfx.Mask（THierarchicalASEModelSkeletonMask）× FastAccesKey.Mask 交叉（309 gfx）**

| key.Mask | gfx.Mask | gfx 数 |
|---|---|---:|
| TOP | **#108520**（0xFF00，AnimationSlot=1） | 153 |
| BOTTOM | **#108522**（0x00FF） | 150 |
| TOP | **#112363**（0xFFFF，全身） | 3 |
| BOTTOM | **#112363**（0xFFFF，全身） | 3 |

- 6 个 mask 对象：`#108520` {MaskUnionCode 65280, AnimationSlot 1, 31 对 Weights}；`#108522` {255, 14 对 Weights}；`#112363` {65535, DefaultWeight 1.0}；`#114614` {65535, 40 对 Weights}、`#114615/#114616` {65535, DefaultWeight 1.0}（后三个 0 入边）。
- 乘员（Driver_Stand / Pilot_Stand / Tireur_Debout）的 6 个 gfx 的 gfx.Mask 是全身体 #112363，但它们的 **FastAccesKey 仍是 STAND/TOP、STAND/BOTTOM**（复用 #108562/#108563）——这是原版正常形态。

### 2.6 ⚠ 纠错：#108520 / #108522 不是本类；`AnimationSlot` 不在本类

任务描述里的“#108520 mask 0xFF00、#108522 0x00FF”**属于 `THierarchicalASEModelSkeletonMask`，不属于 `TGdcFastAccessKey`**：

| id | 实际类 | 字段 |
|---|---|---|
| **#108520** | `THierarchicalASEModelSkeletonMask` | Weights[31]、**MaskUnionCode=65280=0xFF00**、**AnimationSlot=1** |
| **#108521** | `TGdcFastAccessKey` | **Key='COURSE'、Mask='TOP'** |
| **#108522** | `THierarchicalASEModelSkeletonMask` | Weights[14]、**MaskUnionCode=255=0x00FF** |
| **#108523** | `TGdcFastAccessKey` | **Key='COURSE'、Mask='BOTTOM'** |

- schema_reference 的 `THierarchicalASEModelSkeletonMask`：6 个，`AnimationSlot` 为 UInt32，**used 1/6**（唯一有值者 = #108520=1）；`MaskUnionCode` 65280/255/65535；`DefaultWeight` 3/6=1.0；`Weights` 3/6。
- `TGdcFastAccessKey` 的 `Mask` 是 **TableString `TOP`/`BOTTOM`**，不是数字位掩码、不是 `AnimationSlot`、也不是对象引用。**不要把 `0xFF00`/`0x00FF` 写进本类字段，也不要给本类加 `AnimationSlot`**。
- 这两个类在 id 上交错（mask 108520 → key 108521 → mask 108522 → key 108523），且 #108520/#108522 是 gfx.Mask 的引用目标（153/150 个 gfx），非常容易张冠李戴。

## 3. 四个字段逐条

| 字段 | 类型 | 含义 | 典型值 | 怎么改 / 坑 |
|---|---|---|---|---|
| **Key** | TableString（254/254） | 动画状态码，查找元组第 1 项；不是显示名、不是 FileName、不是本地化 token | 89 种：STAND、COURSE、TIR、RECHARGE、ACCROUPI_VISE、STAND_VISE_SPECIAL、TRANSITION_TO_SPECIAL、KEY… | 全大写+下划线、区分大小写；不要写 `t_course` 或小写。原版 89 个，可能是枚举（RTTI: TBaseUniteGdcAnimation::Type ↔ TEugString）；不要造新值。改它可能让状态查不到（若引擎使用它）；先 clone key+gfx+leaf，见 T-GDCKEY-01 |
| **Mask** | TableString（254/254） | 上/下半身层，查找元组第 2 项；与 MapList 前缀 `t_`/`b_` 100% 对应 | TOP 127 / BOTTOM 127 | 只能 TOP/BOTTOM；不要填 0xFF00/0x00FF，不要改成引用 mask 对象。真实权重在 gfx.Mask→THierarchicalASEModelSkeletonMask；乘员全身体仍用 TOP/BOTTOM 键。见 T-GDCKEY-02 |
| **Variant** | Int32（12/254；缺省=0） | 变体序号；只 COURSE/DEROUTE/TIR_SECONDAIRE；1↔后缀 2，2↔后缀 3 | 1×6、2×6；其余 242 个缺省 0 | 别自造 3 或给别的 Key 加；缺省=基础 0。改它改变签名 → 可能 miss（若引擎用）；见 T-GDCKEY-03 |
| **Version** | Int32（64/254；缺省=0） | 替代组版本（`_replace`）；不是 NDF 格式版本；原版只 =2，只在 32 个状态 ×TOP/BOTTOM | 全 2；id 114445–114508；只在孤儿 #114363 用 | 不要当 schema version 升；不要去掉 Version=2（会与同 Key/Mask/Variant 的 Version=0 基础对象撞签名）。见 T-GDCKEY-04 |

> 缺省约定：178 个对象只写了 Key+Mask；Variant/Version 缺省按 **0** 读（数据+统计均成立）；没有“显式 0 vs 删字段”等价性的实测（T-GDCKEY-06）。254 个对象的 `Key`/`Mask` 都填了（无缺字段先例）。

## 4. 典型样本（全值）

### 4.1 CHI_85_Riflemen 的键对象（Behaviour 侧，可达）

```text
Unit_CHI_85_Riflemen #18880
 → TModuleSelector #22496 → TGroupeCombatModuleDescriptor #35973
 → BehaviourDescriptor = TUniteBehaviourDescriptor #48544
 → AnimationFastAccessor = TUnite_Gdc_AnimationFastAccessor #61446
 → ResourceAnimationHolder = TMultipleResourceAnimationMapHolder #82687
 → ResourceAnimationsList = [NULL, #95221(62 键), #95222(110 键), #95223(16 键)]
   #95221: t_course      → gfx #102937 → key #108521 {Key=COURSE, Mask=TOP}
   #95221: b_course      → gfx #102938 → key #108523 {Key=COURSE, Mask=BOTTOM}
   #95221: t_stand       → gfx #102977 → key #108562 {Key=STAND, Mask=TOP}
   #95221: b_stand       → gfx #102978 → key #108563 {Key=STAND, Mask=BOTTOM}
   #95221: t_stand_vise  → gfx #102965 → key #108550 {Key=STAND_VISE, Mask=TOP}
```

`gfx #102937` 全值：FastAccesKey→#108521、FileName=`GameData:/Assets/3D/Units/Common/Fusilier_course.Ase2NdfBin`、Mask→#108520（0xFF00，AnimationSlot=1）、UsefulnessMask=81920、PlayInLoop=True。`#108521` 本身只有 `Key='COURSE'` 与 `Mask='TOP'` 两个字段（无 Variant/Version）。

### 4.2 Variant（三个变体族）

| key id | 签名 | gfx / 文件 | MapList 键（#95221） |
|---|---|---|---|
| #108521 / #108523 | COURSE / TOP、BOTTOM（缺省） | #102937 / #102938 — Fusilier_course.Ase2NdfBin | t_course / b_course |
| #108524 / #108525 | COURSE / TOP、BOTTOM，**Variant=1** | #102939 / #102940 — Fusilier_course2.Ase2NdfBin | t_course2 / b_course2 |
| #108526 / #108527 | COURSE / TOP、BOTTOM，**Variant=2** | #102941 / #102942 — Fusilier_course3.Ase2NdfBin | t_course3 / b_course3 |
| #108570 / #108571 | TIR_SECONDAIRE / TOP、BOTTOM，Variant=1 | #102985 / #102986 — Fusilier_grenade2.Ase2NdfBin | t_tir_secondaire2 / b_… |
| #108572 / #108573 | TIR_SECONDAIRE / TOP、BOTTOM，Variant=2 | #102987 / #102988 — Fusilier_grenade3.Ase2NdfBin | t_tir_secondaire3 / b_… |

（DEROUTE 同理：#108534/#108535 基础，108536–108539 为 Variant=1/2；FileName Fusilier_deroute2/3。）

### 4.3 Version=2 与孤儿 G4

```text
#114362 (multiple；0 个 accessor) → #114363 (80 键 G4) → t_stand_vise_replace → gfx #114368 → key #114447 {Key=STAND_VISE, Mask=TOP, Version=2}
#114363 → t_accroupi_vise_replace → gfx #114366 → key #114445 {Key=ACCROUPI_VISE, Mask=TOP, Version=2}
#114363 → t_stand_vise_special → gfx #114430 → key #108694 {Key=STAND_VISE_SPECIAL, Mask=TOP}（与 G2 的 #103109 共用）
```

- 64 个 `Version=2` key 对象 = 32 个状态（8 核心态 ×4 修饰）×2 mask；64 个对应 gfx 全部在 #114363；全部 0 单位可达。
- #114363 的 80 个 gfx = 64 个 Version=2 gfx + 16 个 `_SPECIAL` 条目（15 个新 gfx + 复用 #103112）。其中 79 个 0 单位可达，唯一可达的是 #103112。
- `Version=2` 的 MapList 键以 `_replace` 结尾；`Version=0` 是常规动画。**Version 不是 NDF 格式版本**。

### 4.4 KEY 占位 / 孤立动画树

```text
TDepictionAnimationTreeNode #114509（root，无入边） … Animations → #114517 → #114534 {Key=KEY, Mask=TOP}
#114534（×19 gfx，如 #114517 Fusilier_mort_balle、#114540 Fusilier_stand_vise、#114582 Fusilier_tir）
#114535（×17 gfx，如 #114518、#114522…）
```

- 39 个树节点（id 114509–114585），root #114509 **无入边**（仅 Childs[4]）；30 个节点有 Animations（49 条引用 → 38 个不同 gfx）；19 个 Childs；32 个 IAStates。
- 树用到的 38 个 gfx 中 36 个独占（全部挂 KEY 占位键）；另 2 个（#102977/#102978）也挂在行为 holder 上（STAND 键）。
- **0 个单位可达**（整棵树）。这 36 个 gfx 都不是单位状态表的一部分；不要拿它们说明某状态可用。

## 5. 相近类，别混淆

| 类 | 数量 | 与本类的关系 / 区别 |
|---|---:|---|
| **TGdcFastAccessKey** | 254 | 本类；4 个标量字段，0 出边 |
| `TGfxDescriptorAnimation` | 309 | 本类**唯一**引用者 `FastAccesKey`（309/309）；6 字段：FastAccesKey、FileName、Mask→mask 类、UsefulnessMask=81920、PlayInLoop、ForceDuree |
| `THierarchicalASEModelSkeletonMask` | 6 | gfx.Mask 指向它；#108520=TOP(0xFF00, AnimationSlot=1)、#108522=BOTTOM(0x00FF)、#112363=全身(0xFFFF)；AnimationSlot 在此不在本类。**#108520/#108522 不是本类** |
| `TUnite_Gdc_AnimationFastAccessor` | 399 | 单字段 `ResourceAnimationHolder`→multiple；名字里的 FastAccessor ≠ 本类 FastAccesKey；无名字/状态字段 |
| `TResourceAnimationMapHolder` | 1,149 | 叶子表：`ResourceAnimations` MapList 的 t_/b_ 键→gfx；本类不与它直接相连 |
| `TMultipleResourceAnimationMapHolder` | 400 | `ResourceAnimationsList`；#114362 是唯一无 accessor 的（内含 G4 #114363/G0 #114364/G1 #114365） |
| `TDepictionAnimationTreeNode` | 39 | 孤立动画树（root #114509 无入边，0 单位）；36 个 gfx 只用 KEY 占位键 |
| `TUniteBehaviourDescriptor` / `TCosmeticSkeletalAnimationOperatorDesc` | 372 / 27 | 上游两类各有一个 `AnimationFastAccessor` 字段 → accessor（不是 key）；不要把它当本类入边 |
| `TGfxDescriptorAnimationFastAccesKey`（仅 RTTI 名） | — | RTTI 里 gfx.FastAccesKey 属性 traits 用 `refptr<TGfxDescriptorAnimationFastAccesKey@Eugen>`；NDF 实例类却是 `TGdcFastAccessKey@IA@Eugen`。两者关系/双名原因未知 |

## 6. 怎么用 / 怎么改

1. **定位**：单位 → `Modules['GroupeCombat']` → selector → 模块 → `BehaviourDescriptor` → `AnimationFastAccessor` → accessor → `ResourceAnimationHolder` → multiple → `ResourceAnimationsList[i]` → 叶子 holder → `ResourceAnimations` 的 t_/b_ → gfx → **`FastAccesKey`** → 本类。外观/乘员侧从 `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor`（27 个，2 共享 + 25 乘员）进入同一条下层链。样本见 §4.1。
2. **读**：本类页只显示 2–4 个字段、没有名称/调试名；只能按对象 id 或 (Key,Mask,Variant,Version) 定位。id 段：108521；108523–108709；114445–114508；114534–114535。
3. **内容修改走别处**：换一个状态的动画 → 改叶子 `TResourceAnimationMapHolder.ResourceAnimations` 的 value（优先换成已有 gfx）。换文件/循环/时长 → clone `TGfxDescriptorAnimation`，改 FileName / PlayInLoop / ForceDuree，再让叶子 value 指向克隆体。
4. **必须动本类时**：先 clone gfx 与 key（如要改 mask 权重，再 clone mask），原对象不动。步骤：① clone `TGfxDescriptorAnimation`；② clone `TGdcFastAccessKey`（必要的话 clone `THierarchicalASEModelSkeletonMask`）；③ 改克隆 key 的字段（并同步改叶子 MapList 键，如果改的是状态语义）；④ 让 clone gfx 的 `FastAccesKey` 指向 clone key；⑤ 让克隆 leaf 的 MapList 值指向 clone gfx；⑥ 挂回克隆单位/链。**未实测，见 T-GDCKEY-01～06**。
5. **共享/隔离先看数**：`#108562/#108563`（STAND）4 gfx、1,122 单位；`#114534/#114535`（KEY）19/17 gfx、0 单位；15 个 `_SPECIAL` 键对象各×2；235 个单引用 key 的 gfx 仍常被 375 个 holder 共用。原版里没有“只影响一个单位”的 key 可随便改——先 clone 整条链。
6. **新增/变体**：只看到 89 个 Key、TOP/BOTTOM、Variant 1/2（3 个族）、Version=2（32 个 `_replace` 状态）。造新变体须同时新增/克隆 key + 对应 MapList 键 + gfx，并保 `(Key,Mask,Variant,Version)` 唯一；后缀规则 1↔2、2↔3；没有实机证明前只做实验。
7. **保持四处一致**：MapList 键（`t_`/`b_` + state + 可能的后缀）、gfx.FastAccesKey 的 (Key,Mask,Variant,Version)、gfx.Mask（TOP→#108520/BOTTOM→#108522，乘员→#112363）、gfx.FileName。只改其中一处会导致查找/层次不匹配（机制未实测）。

## 7. 坑（改前必读）

1. **#108520/#108522 不是本类**：它们是 `THierarchicalASEModelSkeletonMask`（0xFF00=#108520，0x00FF=#108522，AnimationSlot=1 只在 #108520）。本类 `Mask` 是 **字符串 TOP/BOTTOM**；不要往里写 16 进制。
2. **`AnimationSlot` 不在本类**：schema 里只有 `THierarchicalASEModelSkeletonMask` 声明它（UInt32，used 1/6）；不要给 `TGdcFastAccessKey` 加这个字段。
3. **拼写**：gfx 的字段是 `FastAccesKey`（一个 s）；类是 `TGdcFastAccessKey`（Access 双 s）。搜索 `FastAccessKey` 会 0 命中。不要与 `TUnite_Gdc_AnimationFastAccessor`（399 个）混淆。
4. **不是 map、不存 FileName**：本类只有 2–4 个标量；无法在这里加 `t_stand`、换片段或挂 mask 对象。
5. **不要原地改**：`#108562/#108563` → 4 gfx / 1,122 单位；`#114534/#114535` → 19/17 gfx；15 个 `_SPECIAL` 键对象各×2；入度 1 的 235 个 key 的 gfx 仍常被 375 holder 用。先 clone gfx+key+叶子链。
6. **key 入度 ≠ 影响面**：235 个 key 各 1 个 gfx，但 gfx 共享于 375 holder；判断影响要沿 key→gfx→holder→multiple→accessor→owner→unit 走到底。
7. **66/254 个键 0 单位可达**（64 个 Version=2 + 2 个 KEY）；它们仍然全被 gfx 引用（不是零入边）。在单位链上改它们没有游戏效果（除非做接线实验）。
8. **Version 不是 schema version**：只在 `_replace` 出现、恒 =2；去掉 Version=2 会与同 Key/Mask/Variant 的 Version=0 基础对象撞签名（32 组并存）。
9. **Variant 只有 1/2，只 3 个 Key 族**；1↔后缀 2、2↔后缀 3；缺省=0=基础。别自造 3，也别给别的 Key 加变体。
10. **乘员 TOP/BOTTOM 不是错误**：Driver/Pilot/Tireur 的 gfx.Mask 全指 #112363（0xFFFF、全身），key.Mask 仍是 TOP/BOTTOM（#108562/#108563 与 Fusilier 共用）。不要把 key.Mask 改成“全身”。
11. **`Key='KEY'` 是占位**：仅 #114534/#114535；只给 36 个仅树用 gfx；0 单位可达。别当默认值或 map 状态。
12. **枚举式字符串**：区分大小写、全大写、下划线；Key 不带 `t_`/`b_` 前缀。原版只有 89 个 Key/2 个 Mask；非法字符串可能加载失败或查不到（无先例）。
13. **Variant/Version 可缺省**：178 个只有 Key+Mask、64 个加 Version、12 个加 Variant，没有两者都带的对象。缺省读作 0；是否“显式 0 == 删字段”未测（T-GDCKEY-06）。
14. **运行时主键未知**：MapList 键与 FastAccesKey 元组数据上 100% 一致，但引擎按哪套查没有证据；若引擎忽略本类，改它完全无效。
15. **T-34/载具不用**：BFS 0 个；不要为载具硬造这套对象。

## 8. 未知项 / open questions

1. **运行时主键**：引擎按 MapList 字符串键（t_/b_+state）、按 gfx.FastAccesKey 的元组（Key,Mask,Variant,Version）还是两者都用？只确认数据 100% 对应，没有源码/实测（T-RAMH-07、T-GDCKEY-01～04 未跑）。
2. 若用 FastAccesKey：Variant=1/2 是候选循环还是优先级？Version=2 是替代覆盖/优先级还是独立组？缺省 0 是否等价显式 0？
3. **“GDC”展开**：未找到官方定义；RTTI 有 `TBaseUniteGdcAnimation`/`TBaseUniteGdcMask`/`TUnite_Gdc_AnimationFastAccessor`、类在 IA 命名空间；“Groupe de Combat” 只是很可能（372 个 Behaviour 唯一走 GroupeCombat），未确证。
4. Key 的合法值集合是否就是这 89 个（RTTI 似为枚举 `TBaseUniteGdcAnimation::Type`）？是否还有引擎内建但未使用的值？任意字符串会怎样（加载失败/回退/miss）？
5. Mask 是否只有 TOP/BOTTOM？`TBaseUniteGdcMask::Type` 是否有第三值（如 FULL）？为何乘员全身不用 FULL 键而用 TOP/BOTTOM（与 Fusilier 共用 STAND 键）？
6. Variant 编号为何 +1 偏移（Variant=1↔文件名后缀 2）？有更多变体（4…）吗？
7. **Version=2 为何全在孤儿 G4**（#114363 ← #114362 ← 0 accessor）？未启用/遗留/预留？把它接到 accessor 是否生效？
8. **双 RTTI 名**：gfx.FastAccesKey 的 traits 用 `refptr<TGfxDescriptorAnimationFastAccesKey@Eugen>`，NDF 实例类是 `TGdcFastAccessKey@IA@Eugen`；同物异名还是两层包装？
9. `Key='KEY'`（TOP/BOTTOM）与 39 节点 TDepictionAnimationTreeNode（root #114509 无入边、0 单位）到底是什么？占位哨兵还是历史遗留？
10. 签名必须唯一吗？运行时若两条相同 (Key,Mask,Variant,Version) 哪条优先（gfx id/顺序）？新建重复签名会报错吗？
11. 字段必需性：原版 254/254 有 Key+Mask；缺 Key/Mask 无先例。Variant/Version 省略=0 与显式 0 等价吗？
12. 共享键是“值相同”还是引擎级共享？若引擎按 key 对象身份建表，拆成同值对象是否等价（未测）？
13. 为何 key.Mask=TOP/BOTTOM 而 gfx.Mask 可以是 #112363（3+3 个乘法员 gfx）？0xFF00/0x00FF/0xFFFF 与 AnimationSlot=1 的精确混合算法未解（属 mask 类）。
14. T-34 等载具不用本链；除步兵/乘员外，G4（#114363）原本打算给谁用、与 TDepictionAnimationTreeNode 的关系是什么？

## 9. 实验规格（status 全为 not_run；由 lead 的统一测试通道执行）

> 子 Agent 不启动游戏、未改 NDF。完整 `what` / `result` 见 JSON `tests`。以下均为**克隆副本内**的诊断，不能当内容改法。

| # | 实验 | 做法 / 预期（判定点） |
|---|---|---|
| **T-GDCKEY-01** | `Key` 是否参与查找 | 克隆 #18880 链（#48544→#61446→#82687→叶 #95221）；叶的 t_course→克隆 gfx（原 #102937），克隆 gfx.FastAccesKey→克隆 key（原 #108521），改克隆 key 的 Key='STAND'（或不存在的 'FOO'）；挂回。若引擎用 Key：t_course 查不到（缺片/回退）或串成 STAND；若只用 MapList 键：course 照常。也对照 T-RAMH-07。 |
| **T-GDCKEY-02** | `Mask` 是否参与查找 | 同上克隆；克隆 key #108521 的 Mask 改 BOTTOM（map 键仍 t_course、gfx.Mask 仍 #108520）；另一组指向已有 #108523（COURSE/BOTTOM）。若比较 Mask：上半身查询 miss/错层；否则不变。只填字符串 TOP/BOTTOM，不填 0xFF00。 |
| **T-GDCKEY-03** | `Variant` 是否参与查找 | 克隆 t_course 的克隆 gfx 指向已有 `#108524`（COURSE/TOP/Variant=1）；另组 t_course2 的克隆 gfx 指向 #108521（Variant=0）。若 Variant 参与：变体 0 的查询 miss/回退或播错片；若只看 map 键：按 FileName 不动。 |
| **T-GDCKEY-04** | `Version` 是否参与查找 | 用 STAND_VISE（t_stand_vise→#102965→key #108550，Version=0）与已有 Version=2 的 #114447（→gfx #114368）。克隆链后让克隆的 t_stand_vise 指向一个 FastAccesKey=#114447 的克隆 gfx。若 Version 参与：Version0 查询 miss/回退或选替代片；否则正常。 |
| **T-GDCKEY-05** | 共享 key 的克隆边界 | 克隆乘员 Driver_Stand 的叶 #111301→gfx #111976→key #108562 链；克隆 key #108562 改 Key='FOO'，克隆 gfx 指向它，接回克隆叶。预期只有克隆链异常；原版 #108562 的 4 个 gfx / 1,122 单位不受影响。验证必须 clone key+gfx+leaf。 |
| **T-GDCKEY-06** | 可缺省/默认 0 | 克隆 #108521 显式补 Variant=0、Version=0；克隆 #114447 删 Version（变 0）；另组删 Key/Mask。预期补 0 与缺省等价；删 Version=2 会与基础对象撞签名（冲突/异常）；删 Key/Mask 若加载失败说明必需。 |

相关（前序档案已立）：**T-RAMH-07**（MapList 键 vs FastAccesKey 谁主键）、T-RAMH-01～03（换 gfx/分层/mask）、T-ANIMFA-01/02（accessor 指针与共享 operator 克隆边界）。

## 10. 来源与检索记录

- **主数据**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）＋ `core/ndf.py` / `core/ndf_explore.py` 只读重算：254 个对象全字段、126,019 对象递归入边（含 List/MapList/Map）、2,204 单位多源 BFS、70,598 MapList 键对应、309 gfx / 6 mask 分布、39 树节点。脚本在 %TEMP%，未入仓库。
- `data/reports/schema_reference.json` → TGdcFastAccessKey（objects 254；Key/Mask/Version/Variant 的 used/fill；samples 是 STRG 下标，如 28909→COURSE、28910→TOP、28920→BOTTOM）＋ TGfxDescriptorAnimation / THierarchicalASEModelSkeletonMask / TResourceAnimationMapHolder / TDepictionAnimationTreeNode / TUniteBehaviourDescriptor 对照。
- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）。
- `docs/NDF_DATA_GRAMMAR.md` L52–59、L69–79（Int32/TableString/ObjectReference 编码；“TableString：名字、代码、枚举字符串”）。
- `docs/UNIT_SCHEMA.md` L300–314（TUnite_Gdc_AnimationFastAccessor 399 / TUniteBehaviourDescriptor 372 / TGfxDescriptorAnimation 309 / TGdcFastAccessKey 254，列 Key, Mask, Version, Variant）、L422（THierarchicalASEModelSkeletonMask 的 AnimationSlot）。
- `docs/UNIT_AUTHORING_GUIDE.md` §4.2、§4.4、§4.5（L420–497：先 clone 底稿/整链，不原地改共享对象）。
- `docs/modules/03-visual.md` 与 `docs/modules/00-overview.md`：grep `GdcFastAccessKey|FastAccesKey|Gdc|AnimationSlot` → 0 命中（旧浅层未覆盖本类）。
- `docs/modules/deep/TResourceAnimationMapHolder.md` / `.json`：§2.4、§3.3（本类、254、309 次）、§3.4（mask 三件套）、§7–§9、T-RAMH-07（L130–213、292、317–319、335–345）。
- `docs/modules/deep/TUnite_Gdc_AnimationFastAccessor.md` / `.json`：§2.4、§5、§6（399 accessor、372+27、1,122 单位、T-ANIMFA 实验）。
- `docs/modules/deep/TMultipleResourceAnimationMapHolder.md`、`TGroupeCombatModuleDescriptor.md`、`TUniteBehaviourDescriptor.md`、`TSubDepiction.md`（上游 372+25 乘员、operator 共享、GroupeCombat 的上下文）。
- **社区**：archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md §Animation — “Animation binding (FileName) selects the clip asset for that entry”；Play/Pause/Rewind/Skin weights 是预览控制（未提 FastAccesKey）。archive/research/rd_mod-src/development/docs/DATA_MODEL.md §10 L266–274 — TCosmeticSkeletalAnimationOperatorDesc（DefaultAnimationKey 'STAND' + AnimationFastAccessor）、TResourceAnimationMapHolder 以 t_course/b_course 键挂剪辑（未提 FastAccesKey）。
- **RTTI**：archive/shelved/reverse_engineering/re_rtti.txt L5565–5568（refptr<TGfxDescriptorAnimationFastAccesKey> traits）、L5613–5614（TGfxDescriptorAnimationFastAccesKey / TGfxDescriptorAnimation）、L7895–7898（TBaseUniteGdcAnimation / TBaseUniteGdcMask 的 W4Type + TEugString traits）、L7910（TGdcFastAccessKey@IA@Eugen）、L7931–7935（枚举 FastAndDumb 字段 + TStringStreamableImpl）。
- **旧档案**：archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md L224（254 / units 1122 / 4 / share_optional）；archive/shelved/docs/COMPONENT_AUDIT.md L180（GDC快速访问键 254 / 4）；archive/shelved/bigmek_data/schema/class_schema_all.json（objects 254、property_count 4；Key 254/Mask 254/Variant 12/Version 64）、property_classification.json（units_using 1122、visual_audio、share_optional）；archive/shelved/projects/editor/zh_labels.json（类名标签「GDC快速访问键」）。
- **web_search 2026-12-21**：`"TGdcFastAccessKey"`、`"FastAccesKey" Wargame Red Dragon`、`"TGfxDescriptorAnimation" "FastAccesKey"`、`Wargame Red Dragon NDF animation FastAccesKey Key Mask Variant Version` → 无相关社区文档/源码命中（只返回无关 RTS/引擎页面）。社区线只能引用上面两条仓库内文档。
- 截至本稿 `docs/modules/deep/` 里尚未见 `TGfxDescriptorAnimation.*` 与 `THierarchicalASEModelSkeletonMask.*` 独立档案；其 309 gfx / 6 mask 的关键分布已在本档案由原始数据补算，后续可交叉核对。

## 附录 A：89 个 Key 清单

**变体族（3 个；各 6 对象）**：`COURSE`、`DEROUTE`、`TIR_SECONDAIRE`

**Version=2 的 `_replace` 态（32 个；各 4 对象 = Version0 基础 TOP/BOTTOM + Version2 TOP/BOTTOM）**
`ACCROUPI_VISE`, `ACCROUPI_VISE_COWERING`, `ACCROUPI_VISE_PINNED`, `ACCROUPI_VISE_SUPPRESSED`, `COURSE_ARRIERE_VISE`, `COURSE_ARRIERE_VISE_COWERING`, `COURSE_ARRIERE_VISE_PINNED`, `COURSE_ARRIERE_VISE_SUPPRESSED`, `COURSE_DROITE_VISE`, `COURSE_DROITE_VISE_COWERING`, `COURSE_DROITE_VISE_PINNED`, `COURSE_DROITE_VISE_SUPPRESSED`, `COURSE_GAUCHE_VISE`, `COURSE_GAUCHE_VISE_COWERING`, `COURSE_GAUCHE_VISE_PINNED`, `COURSE_GAUCHE_VISE_SUPPRESSED`, `COURSE_VISE`, `COURSE_VISE_COWERING`, `COURSE_VISE_PINNED`, `COURSE_VISE_SUPPRESSED`, `RECHARGE`, `RECHARGE_COWERING`, `RECHARGE_PINNED`, `RECHARGE_SUPPRESSED`, `STAND_VISE`, `STAND_VISE_COWERING`, `STAND_VISE_PINNED`, `STAND_VISE_SUPPRESSED`, `TIR`, `TIR_COWERING`, `TIR_PINNED`, `TIR_SUPPRESSED`

**`_SPECIAL`（8 个；各 2 对象）**
`COURSE_ARRIERE_VISE_SPECIAL`, `COURSE_DROITE_VISE_SPECIAL`, `COURSE_GAUCHE_VISE_SPECIAL`, `COURSE_VISE_SPECIAL`, `STAND_VISE_SPECIAL`, `TIR_SPECIAL`, `TRANSITION_FROM_SPECIAL`, `TRANSITION_TO_SPECIAL`

**仅基础态（45 个；各 2 对象）**
`ACCROUPI`, `ACCROUPI_COWERING`, `ACCROUPI_PINNED`, `ACCROUPI_STUNNED`, `ACCROUPI_SUPPRESSED`, `COURSE_ARRIERE`, `COURSE_COWERING`, `COURSE_DROITE`, `COURSE_GAUCHE`, `COURSE_PINNED`, `COURSE_SUPPRESSED`, `DEROUTE_STUNNED`, `HIT`, `HIT_COWERING`, `HIT_DOS`, `HIT_DOS_COWERING`, `HIT_DOS_PINNED`, `HIT_DOS_STUNNED`, `HIT_DOS_SUPPRESSED`, `HIT_EXPLOSION`, `HIT_EXPLOSION_COWERING`, `HIT_EXPLOSION_PINNED`, `HIT_EXPLOSION_STUNNED`, `HIT_EXPLOSION_SUPPRESSED`, `HIT_PINNED`, `HIT_STUNNED`, `HIT_SUPPRESSED`, `LOOK_AROUND`, `LOOK_AROUND_COWERING`, `LOOK_AROUND_PINNED`, `LOOK_AROUND_SUPPRESSED`, `MORT_BALLE`, `MORT_BALLE_DOS`, `MORT_BALLE_VIOLENTE`, `MORT_EXPLOSION`, `MORT_EXPLOSION_DOS`, `STAND`, `STAND_COWERING`, `STAND_PINNED`, `STAND_STUNNED`, `STAND_SUPPRESSED`, `TIR_SECONDAIRE_COWERING`, `TIR_SECONDAIRE_PINNED`, `TIR_SECONDAIRE_STUNNED`, `TIR_SECONDAIRE_SUPPRESSED`

**占位（1 个；2 对象）**：`KEY`

- 合计：3 + 32 + 8 + 45 + 1 = **89** 个 Key；对象数 18 + 128 + 16 + 90 + 2 = **254**。
- `Version=2` 的 32 个 Key 全部同时存在于基础态（Version=0）；变体族 3 个 Key 的基础态也在上面的 45 个之外单独存在（同一 Key 的 Variant=0 对象）。
- 每 Key 的 `Version=2` 对象只在 #114363（孤儿 G4）的 MapList 中；`KEY` 只在孤立树。

---

*本档案只写 `data/modules/deep/TGdcFastAccessKey.json` 与 `docs/modules/deep/TGdcFastAccessKey.md`；未启动游戏、未改 NDF、未改其它文件。*
