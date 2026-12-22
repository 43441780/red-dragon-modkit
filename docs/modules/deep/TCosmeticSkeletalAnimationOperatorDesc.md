# TCosmeticSkeletalAnimationOperatorDesc — 外观骨骼动画操作符表（cosmetic skeletal animation operator）

> **状态**：`needs_test`（深度静态分析 2026-12-21；全部 tests `not_run`） · **置信度**：确定（静态数据层） · **27 实例**（id 94255–114632）
> 作者：deep-skeletonanim · 数据源：`data/ndf/everything.ndfbin` 只读全量重算 + `data/reports/schema_reference.json`

## 0. 一句话

`TDepictionTemplate.Operators[0]` 上的**外观骨骼动画算子（Biped）**：`OperatorId="biped"`、默认状态 `DefaultAnimationKey="STAND"`，用 `AnimationFastAccessor` 把骨架接到 GDC 动画表（`TUnite_Gdc_AnimationFastAccessor → TMultipleResourceAnimationMapHolder → TResourceAnimationMapHolder` 的 t_/b_ 状态键 → `TGfxDescriptorAnimation` 片段），并可选挂一个 `Torso` 扭转子算子。**27 个对象 = 2 个共享步兵算子（#94255 被 372 个模板、#94263 被 370 个模板引用）+ 25 个乘员算子（各 1 个乘员模板，但模板经 TSubDepiction 共享到 678 个宿主模板）**；全部 767 条入边只来自 `TDepictionTemplate.Operators`，且全在 `Operators[0]`。全库 767 个模板、**1,122 个单位图可达**（直接单位 1,050）。

- 767 / 5,175 个模板（14.8%）；767 / 14,168 个 Operators 项（5.4%）；27 / 196 个 operator 对象（13.8%）。
- 共享：#94255 **372 模板**（主武器 body）、#94263 **370 模板**（副武器 body）；其余 25 个对象入度 1，但引用它们的乘员模板最多被 **392 个宿主模板**（#89825，Pilot）共享。
- 下游：27 accessor → 27 multiple → 30 leaf → 410 条状态映射 → **194 个 TGfxDescriptorAnimation / 46 个 clip**。
- **T-34 不用本类**（从 #19914 BFS 295 个对象 0 命中）。

## 1. 它做什么 / 引擎何时用它

1. 它是 `TDepictionTemplate.Operators` 列表里的一个对象（不是 Modules 模块）。`TDepictionTemplate.Selector`（本类 767 个模板全用共用 `TLodSelector #94256`）按距离选 LOD/档位；`DepictionAlternatives` 给网格；`Operators` 里的本类对象负责“Biped 骨架的动画状态 → 片段”。
2. 字段层面的用途（由字段名、下游数据、RTTI 与社区文档推得，未实测）：
   - `OperatorId` = 算子名（27/27 `biped`）；
   - `DefaultAnimationKey` = 进入/复位时默认状态（27/27 `STAND`，且 27/27 的链里都有 `FastAccesKey.Key=="STAND"` 的 `t_stand/b_stand` 映射）；
   - `AnimationFastAccessor` = 整包动画表入口（指向 `TUnite_Gdc_AnimationFastAccessor`，不是直接的 multiple/leaf/gfx）；
   - `Torso` = 可选 `TCosmeticTorsoTwisterOperatorDesc`（唯一实例 #103130，`OperatorId="torso"`、`OperatedBone="Bip01 Spine"`），只在两个共享步兵算子上；
   - `Camera` = `TRAN[3] DefaultWorld`（TransTableReference，非对象指针）。
3. 它的下游是 GDC 动画表：accessor → `TMultipleResourceAnimationMapHolder.ResourceAnimationsList`（槽位含 NULL）→ `TResourceAnimationMapHolder.ResourceAnimations`（MapList：`t_<state>` 上半身 / `b_<state>` 下半身）→ `TGfxDescriptorAnimation`（`FileName`、`Mask`、`FastAccesKey`、`PlayInLoop`、`UsefulnessMask`）。**状态键不在本类里**。全链 410 条映射 → 194 个 gfx、46 个不同 clip 文件名（43 `Fusilier_*` + `Driver_Stand` + `Tireur_Debout` + `Pilot_Stand`）。
4. 它**不存**模型、骨骼名、LOD 阈值、玩法/武器数值或 AI 状态机。步兵行为侧另有 372 个 `TUniteBehaviourDescriptor.AnimationFastAccessor`（同类 accessor，不同对象），本类是与它并列的“外观侧”入口。
5. RTTI 有 `TCosmeticSkeletalAnimationOperatorDesc` 与 runtime 类 `TCosmeticSkeletalAnimationOperator`；`TCosmeticTorsoTwisterOperator` 也存在。运行时具体如何消费这些字段（见 §9）没有源码或实机证据。

## 2. 全量实例图景

### 2.1 声明属性与真实取值（27/27 重算，与 schema_reference 一致）

| 属性 | 类型 | 填充 | 全库取值 | 说明 |
|---|---|---:|---|---|
| `OperatorId` | TableString | 27/27 | `biped` ×27 | 只在这 27 个字段出现；不是跨对象绑定键 |
| `DefaultAnimationKey` | TableString | 27/27 | `STAND` ×27 | 27/27 链的 FastAccesKey.Key 里都存在 |
| `AnimationFastAccessor` | ObjectReference | 27/27 | **27 个不同对象** | 各入度 1；→ `TUnite_Gdc_AnimationFastAccessor` |
| `Torso` | ObjectReference | **2/27** | `#103130` ×2（#94255/#94263） | → `TCosmeticTorsoTwisterOperatorDesc` |
| `Camera` | TransTableReference | 27/27 | `TRAN[3] DefaultWorld` ×27 | TRAN 下标，不是对象引用 |

**27 个对象的属性集合恰好就是这 5 个声明属性**（4 个必填 + Torso 可选；无额外/未用属性）。全类非 accessor 字段的取值只有 4 项（biped / STAND / DefaultWorld / #103130），对象之间真正的差别只在 `AnimationFastAccessor` 与 `Torso` 的指针。

### 2.2 27 个实例的分布

| 类别 | 对象 | 被 TDepictionTemplate 引用 | 说明 |
|---|---|---:|---|
| 共享步兵主武器 operator | `#94255` | **372** | `TWeaponModelHolder.GfxWeaponModel` → carrier → 主模板；`Torso #103130`；accessor #103129 |
| 共享步兵副武器 operator | `#94263` | **370** | `GfxSecondaryWeaponModel` → carrier → 副模板；`Torso #103130`；accessor #103138 |
| 乘员 operator（25 个） | #94634 … #100165（22 个有单位）、#114620/#114626/#114632（3 个 0 单位） | **各 1** | 每个只被 1 个乘员体表模板引用；无 Torso |

- 入度分布（对象数）：**1 次 = 25 个；370 次 = 1 个；372 次 = 1 个**。总计 767 条；767 个不同模板；**每个模板恰好 1 条本类引用，且都在 `Operators[0]`**（这些模板的 `Operators` 长度均为 1）。
- 对象 id 全集：`94255, 94263, 94634, 94740, 94745, 94763, 94797, 94922, 94989, 95019, 95191, 95577, 95651, 95694, 95955, 95971, 96119, 96567, 96835, 97060, 97140, 98307, 99827, 100165, 114620, 114626, 114632`。
- `#94263` 的 370 = `#94255` 的 372 个步兵单位去掉 **`Unit_Soldat_Allemand_Leger_SOLO #19862`** 与 **`Unit_Soldat_US_Leger_SOLO #19866`**（这两个单位缺 `GfxSecondaryWeaponModel`）。
- **单位可达**（2,204 个 `TUniteAuSolDescriptor` 全 BFS）：
  - **direct 1,050** = 372 主步兵 + 370 副步兵 + **678 乘员宿主单位**（三组互不重叠）；
  - **all-reachable 1,122** = direct ∪ 经 `TTransportableModuleDescriptor.TransportListAvailableForSpawn`（运输/可生成单位列表）再可达的 72 个单位；
  - 24/27 个算子有单位可达；**3 个末段乘员算子（114620/114626/114632）0 单位**。旧 `bigmek` / `UNIT_PROPERTY_SCHEMA` 的 `units_using=1122` 与 all-reachable 数值相同（旧工具算法未核对）。

### 2.3 两条入口与 767 个模板的拆分

**A · 步兵武器体表（742 模板）**：`Unit → Modules['GroupeCombat'] → TModuleSelector → TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder.GfxWeaponModel / GfxSecondaryWeaponModel → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Operators[0] → 本类`。
- 742 = **372** 个 `GfxWeaponModel`（→ `#94255`）+ **370** 个 `GfxSecondaryWeaponModel`（→ `#94263`）；carrier ↔ template 全部 1:1；对应 372 个 `TWeaponModelHolder` / 372 个 `TGroupeCombatModuleDescriptor`。
- 例：`Unit_CHI_85_Riflemen #18880 → selector #22496 → GC #35973 → holder #48545 → carrier #61447/#61448 → template #82688/#82689 → #94255/#94263`。

**B · 乘员体表（25 模板 / 42 条锚点）**：`Unit → Modules['ApparenceModel'] → TApparenceModelModuleDescriptor → TTimelyReceiverFactoryCarrier → TDepictionTemplate（宿主）→ SubDepictions[i]（TSubDepiction，Anchor=Driver / Driver_2 / Tireur_1 / Tireur_2 / Tireur_Debout / Pilot / Pilot2）→ Depiction → 乘员 TDepictionTemplate.Operators[0] → 本类`。
- **42 条 `TSubDepiction.Depiction` 入边 / 42 个不同 TSubDepiction** → 25 个乘员模板（每模板 1–4 条锚点）。
- 锚点分布（42 条全量）：`Driver 17、Driver_2 7、Tireur_1 7、Tireur_Debout 7、Tireur_2 2、Pilot 1、Pilot2 1`。
- 其中 **4 个 TSubDepiction 无主**：`#114617`（Anchor Driver，挂在活算子 `#98307` 的模板上）、`#114618 / #114624 / #114630`（Anchor Tireur_Debout；对应 3 个末段 operator 的整链，见 §2.5）。活的 38 条锚点落在 **678 个宿主 TDepictionTemplate**；678 host ↔ 678 direct crew units（1:1）。
- 单个算子最大扩散：`#100165`（模板 `#89825`，`Pilote.Ase2NdfBin`）→ **392 个 host 模板 / 392 direct units / 506 all-reachable**；其后 `#94740 → #81831` 58 hosts / 119 reach、`#94797 → #81902` 38 / 66、`#94989 → #82459` 26 / 50、`#95971 → #83625` 19 / 30、`#94922 → #82249` 18 / 36。

### 2.4 25 个乘员算子全表

（`mesh` = 乘员模板的 high 网格；`clip` = 该算子 leaf 的 t_stand/b_stand 指向的 TGfxDescriptorAnimation.FileName；`hosts` = 引用它的宿主 TDepictionTemplate 数；`direct/all` = 单位数。subdeps/accessor/multiple/leaf id 见 JSON `instance_stats.crew_operator_table`。）

| operator | 模板 | mesh | clip | 锚点 | subdeps | hosts | direct/all |
|---|---:|---|---|---|---:|---:|---:|
| 94634 | 81681 | Driver_ITA | Driver_Stand | Driver, Driver_2 | 2 | 13 | 13 / 23 |
| 94740 | 81831 | Driver | Driver_Stand | Driver, Driver_2 | 2 | 58 | 58 / 119 |
| 94745 | 81845 | Driver_SWE | Driver_Stand | Driver | 1 | 13 | 13 / 26 |
| 94763 | 81867 | Driver_RDA | Driver_Stand | Driver, Driver_2 | 2 | 9 | 9 / 18 |
| 94797 | 81902 | Driver_URSS | Driver_Stand | Driver, Driver_2, Tireur_1, Tireur_2 | 4 | 38 | 38 / 66 |
| 94922 | 82249 | Driver_ISR | Driver_Stand | Driver, Tireur_1 | 2 | 18 | 18 / 36 |
| 94989 | 82459 | Driver_SA | Driver_Stand | Driver, Tireur_1 | 2 | 26 | 26 / 50 |
| 95019 | 82476 | Driver_FR | Driver_Stand | Driver, Driver_2 | 2 | 10 | 10 / 20 |
| 95191 | 82641 | Driver_CAN | Driver_Stand | Driver | 1 | 12 | 12 / 18 |
| 95577 | 83136 | Driver_HOL | Driver_Stand | Driver | 1 | 7 | 7 / 16 |
| 95651 | 83196 | Driver_DAN | Driver_Stand | Driver | 1 | 14 | 14 / 17 |
| 95694 | 83251 | Driver_YUG | Driver_Stand | Driver, Tireur_1 | 2 | 15 | 15 / 20 |
| 95955 | 83604 | Driver_NOR | Driver_Stand | Driver, Tireur_1 | 2 | 12 | 12 / 27 |
| 95971 | 83625 | Driver_FIN | Driver_Stand | Driver, Tireur_1, Driver_2 | 3 | 19 | 19 / 30 |
| 96119 | 83736 | Driver_RDA | **Tireur_Debout** | Tireur_Debout | 1 | 2 | 2 / 2 |
| 96567 | 84018 | Driver_JAP | Driver_Stand | Driver | 1 | 14 | 14 / 25 |
| 96835 | 84224 | Driver_UK | Driver_Stand | Driver, Driver_2 | 2 | 7 | 7 / 9 |
| 97060 | 84566 | Driver_JAP | **Tireur_Debout** | Tireur_Debout | 1 | 1 | 1 / 1 |
| 97140 | 84665 | Driver_UK | **Tireur_Debout** | Tireur_Debout | 1 | 1 | 1 / 1 |
| 98307 | 86758 | Driver_POL | Driver_Stand | Tireur_1, Tireur_2, Driver | 3 | 1 | 1 / 3 |
| 99827 | 89021 | Driver_ITA | **Tireur_Debout** | Tireur_Debout | 1 | 1 | 1 / 5 |
| 100165 | 89825 | Pilote | **Pilot_Stand** | Pilot, Pilot2 | 2 | 392 | 392 / 506 |
| 114620 | 114619 | Driver_FIN | Tireur_Debout | Tireur_Debout | 1（无主） | 0 | 0 / 0 |
| 114626 | 114625 | Driver_SWE | Tireur_Debout | Tireur_Debout | 1（无主） | 0 | 0 / 0 |
| 114632 | 114631 | Driver | Tireur_Debout | Tireur_Debout | 1（无主） | 0 | 0 / 0 |

- 25 个乘员**模板网格**大多是 `Driver_*`（另有 1 个 `Pilote`），但动画 clip 由 gfx 决定：**17 个**算子用 `Driver_Stand`，**7 个**用 `Tireur_Debout`，**1 个**（100165）用 `Pilot_Stand`。例如 #96119 模板网格是 `Driver_RDA.Ase2NdfBin`，clip 却是 `Tireur_Debout.Ase2NdfBin`。
- 25 个乘员算子只共用 **6 个 gfx**（3 对）：`Driver_Stand` 对 `#111976/#111977`（17 个算子共用）、`Tireur_Debout` 对 `#112042/#112043`（7 个算子）、`Pilot_Stand` 对 `#112160/#112161`（1 个算子）。三对都指向 `Mask #112363`（MaskUnionCode 65535、DefaultWeight 1.0）和 `FastAccesKey #108562/#108563`（Key `STAND`、Mask `TOP/BOTTOM`）。

### 2.5 下游动画链（只统计 27 个算子可达部分）

| 层 | 数量 | 说明 |
|---|---:|---|
| `TUnite_Gdc_AnimationFastAccessor` | **27** | 27 个不同，入度各 1（另一使用类 `TUniteBehaviourDescriptor` 另有 372 个） |
| `TMultipleResourceAnimationMapHolder` | **27** | 27 个不同（全库 400 = 372 行为 + 2 共享外观 + 25 乘员 + 1 孤儿 #114362） |
| `TResourceAnimationMapHolder`（leaf） | **30** | #94255=2、#94263=3、25 乘员各 1；33 个列表槽含 3 个 NULL 槽 |
| `ResourceAnimations` MapList 条目 | **410** | t_/b_ 状态键 → gfx；含重复表（见下） |
| `TGfxDescriptorAnimation`（gfx） | **194** | 410 条映射去重；46 个不同 clip |
| `THierarchicalASEModelSkeletonMask` | **3** | #108520（94 gfx）、#108522（94）、#112363（6，乘员全身） |
| `TGdcFastAccessKey` | **188** | #108562/#108563 为 STAND/TOP、STAND/BOTTOM（各被 4 个 gfx 用） |

**共享链逐项：**

| operator | accessor | multiple | ResourceAnimationsList | 条目 / gfx |
|---|---:|---:|---|---|
| #94255 | 103129 | 108710 | `[NULL, #111227(62), #111228(110), NULL]` | 172 / 172 |
| #94263 | 103138 | 108717 | `[NULL, #111240(62), #111241(110), #111242(16)]` | 188 / 188 |
| 25 个乘员 | 见 crew 表 | 见 crew 表 | `[一个 2 键叶]` | 各 2 / 各 2 |

- `#111227` 与 `#111240` 的 62 条映射**逐键同值**；`#111228` 与 `#111241` 的 110 条**逐键同值**。
- `#111242` = **16 个 `*_special`**（`t/b_stand_vise_special`、`t/b_tir_special`、`t/b_transition_to/from_special`、`t/b_course_*_vise_special` 等），指向 `Fusilier_bazooka_*`、`Fusilier_course_vise`、`Fusilier_bazooka_transition1/2`；只有副武器链有。
- 其余 172+16+6 = 194 个 gfx。
- **#102977 / #102978**（`t_stand/b_stand` → `Fusilier_stand.Ase2NdfBin`，Mask #108520 TOP / #108522 BOTTOM，FastAccesKey #108562/#108563）各被 **375 个 holder** 引用：372 个行为叶 + 2 个共享步兵算子叶（#111227/#111240）+ 1 个孤儿 holder #114364。

## 3. 字段速查（全量版见 JSON `key_fields`）

| 字段 | 含义 / 典型值 | 改法 / 坑 |
|---|---|---|
| `OperatorId` | 算子名，27/27 `biped`；全库字符串仅此 27 处出现，不在任何 DisabledOperators/Tag | 正常不改；没有 Tag 式绑定；不能拿 `biped` 去 DisabledOperators 禁用（0 次） |
| `DefaultAnimationKey` | 默认状态，27/27 `STAND`；27/27 链的 FastAccesKey.Key 有 STAND | 只能填链里存在的 Key（大写，如 COURSE）；不是 leaf 小写键 t_stand/b_stand；改前 clone |
| `AnimationFastAccessor` | → `TUnite_Gdc_AnimationFastAccessor`；27 个不同（#94255→103129、#94263→103138、乘员 #103331…） | 必须是 accessor 类，不能直填 multiple/leaf；换它=换整包表；共享 operator 变更波及 372/370 模板 |
| `Torso` | 2/27（#94255/#94263）→ **#103130**（`torso`，`Bip01 Spine`）；25 乘员无 | 唯一入边仅这两条；不在 Operators 里；#103130 共享，改前 clone；乘员不要硬加 |
| `Camera` | 27/27 `TRAN[3] DefaultWorld`（TransTableReference） | 不是 ObjectPointer；照抄默认；WSD 写 `$/M3D/Scene/CameraPrincipale`，别当 TableString；影响未测 |

## 4. 关系与对账

### 4.1 引用图（全库只读重算）

```
TWeaponModelHolder (372)
 ├ GfxWeaponModel (372) → carrier (372) → TDepictionTemplate (372) → Operators[0] → #94255 → accessor #103129 → multiple #108710 → [NULL,111227(62),111228(110),NULL] → 172 gfx ; Torso #103130
 └ GfxSecondaryWeaponModel (370) → carrier (370) → TDepictionTemplate (370) → Operators[0] → #94263 → accessor #103138 → #108717 → [NULL,111240(62),111241(110),111242(16)] → 188 gfx ; Torso #103130

TDepictionTemplate (678 个宿主) → SubDepictions[i] (42 个 TSubDepiction, 38 活)
 → Depiction → 乘员 TDepictionTemplate (25) → Operators[0] → 乘员 operator (25) → accessor → multiple → 1 个 2 键 leaf → 6 个共享 gfx
```

- **出边**：`AnimationFastAccessor` 27 条 + `Torso` 2 条（对象引用）；`Camera` 是 TRAN。没有别的类被本类引用（无 mesh/骨骼/数值）。
- **入边**：767 条，**100% 来自 `TDepictionTemplate.Operators`，位置全为 `Operators[0]`**；767 个模板；无其它类/字段。入边计数见 §2.2。
- **模板 → 单位**：742 个武器模板 = 372 个有 `GroupeCombat` 的步兵单位的主/副模板；25 个乘员模板 = 678 个 host 模板（678 个直接单位）；all-reachable 1,122（+72 经运输/生成列表）。
- **覆盖率**：767/5,175 模板 = 14.8%；767/14,168 Operators 项 = 5.4%；27/196 operator 对象 = 13.8%。
- **同层对照**：767 个模板的 `TLodSelector #94256` 全共用；`DepictionAlternatives` 每模板 4 档（high/mid/low/none）；**3,068 个描述符的 `DisabledOperators` 全空（0 条）**，`biped`/`torso` 从不出现在禁用表里。

### 4.2 与行为侧 accessor 的区分（重要）

`TUnite_Gdc_AnimationFastAccessor` 全库 399 个 = **372 个 `TUniteBehaviourDescriptor.AnimationFastAccessor` + 27 个本类**（互不重叠）。
- 行为侧：372 个不同 accessor → 372 个不同 multiple，各 3 个叶 [NULL,62,110,16]；对应 372 个步兵班。
- 外观侧（本类）：27 个不同 accessor → 27 个不同 multiple；2 个共享步兵算子（2/3 叶）+ 25 个乘员（1 叶）。
- 两侧在 **gfx 层交叉**：#102977/#102978（STAND 上半/下半）被 375 个 holder 用（372 行为叶 + 2 共享 operator 叶 + 1 孤儿 #114364）；`#108562/#108563` 也全库级共享。改一侧的 leaf 一般不影响另一侧，但改共享 gfx 或 FastAccesKey 会两侧/全库一起变。

### 4.3 Torso / Camera 细节

- `Torso` → `#103130 TCosmeticTorsoTwisterOperatorDesc`（唯一对象）：字段 `OperatorId="torso"`、`OperatedBone="Bip01 Spine"`。全库入边：仅 `#94255.Torso` 与 `#94263.Torso`；不在任何 `TDepictionTemplate.Operators` 列表。经两个共享 operator 可达 **372 个单位**。字段名/类名/RTTI（`TCosmeticTorsoTwisterOperator`、`TPropertyFastAndDumbReadWriteField<refptr<const TCosmeticTorsoTwisterOperatorDesc>>`）支持“上身扭转子算子”的解释；**是否由本字段直接激活、扭转角来自哪里，未实测**。
- `Camera`：27/27 都是 `TRAN[3] DefaultWorld`。同样的值出现在 `TLodSelector #94256`、`TWreckageAndLodSelector #58999`、`TDepictionMissileSelector`、`TCosmeticMovementSoundOperatorDesc #77136` 等；WSD 文本示例写 `$/M3D/Scene/CameraPrincipale`。视为相机/场景上下文句柄；不是动画选择字段。

### 4.4 模板与 LOD（数据事实）

| 项 | 767 个模板 |
|---|---|
| Selector | `TLodSelector #94256` ×767（全库共用） |
| DepictionAlternatives | 全部 4 档：high / mid / low / none（各 767） |
| DisabledOperators | 3,068 个描述符 **全空** |
| high / mid | 767/767 有 `MeshDescriptor` |
| low | 742 个武器模板有 mesh；**25 个乘员模板 `RequireOthersSkeleton=True` 且无 mesh** |
| none | 767/767 `RequireOthersSkeleton=True` 且无 mesh |

## 5. 典型样本

### 5.1 步兵主/副武器 — `Unit_CHI_85_Riflemen #18880`

```
Unit_CHI_85_Riflemen #18880
└ Modules[13] → TModuleSelector #22496 → TGroupeCombatModuleDescriptor #35973
   ├ GfxWeaponModels → TWeaponModelHolder #48545
   │  ├ GfxWeaponModel → carrier #61447 → TDepictionTemplate #82688
   │  │    → Operators[0] #94255 (TCosmeticSkeletalAnimationOperatorDesc)
   │  │       OperatorId=biped ; DefaultAnimationKey=STAND ; Camera=TRAN[3] DefaultWorld
   │  │       AnimationFastAccessor → #103129 → #108710 → [NULL, #111227(62), #111228(110), NULL]
   │  │       Torso → #103130 (torso / Bip01 Spine)
   │  │       t_stand→#102977 / t_course→… ; b_stand→#102978
   │  │       [t_stand] Fusilier_stand.Ase2NdfBin ; Mask #108520 (TOP) ; FastAccesKey #108562 (STAND)
   │  │       [b_stand] Fusilier_stand.Ase2NdfBin ; Mask #108522 (BOTTOM) ; FastAccesKey #108563 (STAND)
   │  └ GfxSecondaryWeaponModel → carrier #61448 → TDepictionTemplate #82689
   │       → Operators[0] #94263 → #103138 → #108717 → [NULL, #111240(62), #111241(110), #111242(16)]
   │       Torso → #103130；#111242 = 16 个 *_special（Fusilier_bazooka_* 等）
```

- 主模板 372 个、副模板 370 个共享这两个 operator 对象；**改它们任一个字段会波及 372/370 个步兵班**。该单位 #18880 → 主模板 #82688 的 carrier → holder 链是单位私有的，但 operator → accessor → … → 共享 gfx 不属于。
- 模板 #82688/#82689 均 4 档 high/mid/low/none；DisabledOperators 全空；low 有 mesh（武器模板）。

### 5.2 乘员 — `Unit_AR59_M40A1_ITA #18699`（Driver）

```
Unit_AR59_M40A1_ITA #18699
└ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #21385
   → TTimelyReceiverFactoryCarrier #34902 → TDepictionTemplate #47706（host；AR59_M40A1）
      → SubDepictions[0] #59727 (TSubDepiction, Anchor='Driver')
         → Depiction → 乘员 TDepictionTemplate #81681（Driver_ITA.Ase2NdfBin）
            → Operators[0] #94634 (biped / STAND / Camera DefaultWorld ; 无 Torso)
               → AnimationFastAccessor #103331 → TMultiple #108768 → leaf #111301
                  t_stand → #111976 → Driver_Stand.Ase2NdfBin ; Mask #112363 ; FastAccesKey #108562 (STAND/TOP)
                  b_stand → #111977 → Driver_Stand.Ase2NdfBin ; Mask #112363 ; FastAccesKey #108563 (STAND/BOTTOM)
```

- #94634 被模板 #81681 的 2 个 TSubDepiction 引用（#59727 Driver、#68684 Driver_2）→ 13 个 host 模板 → 13 个 direct units → **23 all-reachable**。
- 同样一条链在 #100165（Pilot）最大：模板 #89825 → 392 hosts（Pilot/Pilot2）→ 392 direct units / 506 reachable。

### 5.3 WSD 文本样本 — `XJU9_J20_CHI.unit.wsd` L393 `@object_65`

这是 `archive/research/rd_mod-src/...` 里唯一一条本类 WSD 实例（mod 源，非编译库）：`OperatorId='biped'`、`DefaultAnimationKey='STAND'`、内联 `TUnite_Gdc_AnimationFastAccessor` → `TMultipleResourceAnimationMapHolder` → **1 个** `TResourceAnimationMapHolder`（`t_stand`/`b_stand`）→ `TGfxDescriptorAnimation`（`Pilot_Stand.Ase2NdfBin`、`PlayInLoop=True`、`Mask.MaskUnionCode=65535`、`FastAccesKey Key='STAND' Mask='TOP'/'BOTTOM'`）；`Camera=$/M3D/Scene/CameraPrincipale`。它位于 `TSubDepiction`（Anchor `Pilot`）→ 乘员模板 → `Operators[0]`，与编译库 #100165 样本同构（Camera 写法不同，见 §9）。

### 5.4 三个孤儿链

```
114618 (TSubDepiction, 无主, Anchor Tireur_Debout) → 114619 (template, Driver_FIN) → 114620 (op) → 114621 → 114622 → 114623 (2键 leaf) → Tireur_Debout gfx
114624 (无主, Tireur_Debout) → 114625 (template, Driver_SWE) → 114626 → 114627 → 114628 → 114629
114630 (无主, Tireur_Debout) → 114631 (template, Driver) → 114632 → 114633 → 114634 → 114635
```

0 单位可达；对象/模板/leaf/gfx 都在，但链条上没有 host 模板。另有 #98307 的第 3 个无主 TSubDepiction **#114617**（Anchor Driver）——#98307 自己仍有 2 个活锚点（68611 Tireur_1、68612 Tireur_2，host 52472）→ 1 direct unit / 3 reachable。

## 6. 怎么用 / 怎么改

1. **先定位**：步兵走 `GroupeCombat → GfxWeaponModels → GfxWeaponModel/GfxSecondaryWeaponModel → carrier → template → Operators[0]`；乘员走 `ApparenceModel → carrier → host template → SubDepictions[i] → Depiction → 乘员 template → Operators[0]`。它是 `Operators` 里的对象，不在 Modules 表，`/unit` 要用对象页逐层下钻。
2. **看是否共享**：先看对象是 #94255/#94263（372/370 模板）还是乘员；乘员再看它模板被几个 TSubDepiction / 多少 host 模板引用（crew 表 `hosts` 列）。入度 1 不代表安全。
3. **克隆链**：想只改一个模板/单位，按“入口的上一层对象 → 目标层”整链 clone 并改指针。最小链：operator → `TUnite_Gdc_AnimationFastAccessor` → `TMultipleResourceAnimationMapHolder` → `TResourceAnimationMapHolder` → `TGfxDescriptorAnimation`（需要改 clip 时）→（`THierarchicalASEModelSkeletonMask` / `TGdcFastAccessKey` 如要动）。改共享模板还要 clone template/carrier 或 subdepiction。
4. **改 DefaultAnimationKey**：只能填该链 FastAccesKey.Key 中存在的值（全库只有 `STAND`、`COURSE`、`ACCROUPI` 等；乘员单叶只有 `STAND`），要 clone 后再改（CSA-T1）。
5. **换片段**：定位 leaf 的 `ResourceAnimations` 中 `t_<state>`/`b_<state>` → `TGfxDescriptorAnimation`；`FileName` 为 `GameData:/Assets/3D/Units/Common/...Ase2NdfBin`（不是 `.baf`）。改 `FileName` 前 clone gfx（或至少 clone 它所在的整链）；只改 MapList 值也要 clone leaf。
6. **改 Torso**：只对两个共享步兵算子存在；clone #103130 后改 `OperatedBone`，并改 clone operator 的 `Torso` 指向；不要直接改 #103130（372 单位一起变）。
7. **不要做**：把 `OperatorId` 改成随机值当试验以外用途；在 `DisabledOperators` 里写 `biped`（全库 0 先例，本类模板全空）；给乘员硬加 Torso；改 `Camera` 为 ObjectReference；把 T-34 当模板；把 `46 个 clip` 的 `.Ase2NdfBin` 文件名改成 `.baf`。
8. **验证**：用 `/unit` 校验/面包屑确认引用、备份 NDF 后做上机实验（§8，全 not_run）。

## 7. 主要坑（完整 16 条见 JSON）

1. **共享极重**：#94255 372 模板、#94263 370 模板；Torso #103130、共享 t_stand/b_stand gfx（#102977/#102978 各 375 holder）、FastAccesKey #108562/#108563 都是全库级共享。
2. **对象入度 1 ≠ 只影响一个单位**：25 个乘员算子各 1 个模板，但模板被 TSubDepiction 复用（#100165 → 392 host 模板）。
3. **克隆必须带整链**：本类 → accessor → multiple → leaf → gfx → mask/fastkey；只改 operator 指针不够。
4. **别混淆侧别**：27 个外观 accessor 与 372 个行为 accessor 不同批；399 = 372 + 27；共享 gfx #102977/#102978 在两侧交叉。
5. **OperatorId 不是绑定键**：全库 `biped` 只出现在这 27 个字段；无任何 DisabledOperators 命中；无法按炮塔经验禁用。
6. **27 个标量完全相同**：biped / STAND / DefaultWorld；差异只在 accessor 与 Torso；没有按 OperatorId 区分的模板。
7. **Torso 只在两个共享算子**：#103130 不在 Operators 列表；不要硬加到乘员；改它要 clone。
8. **clip 看 gfx.FileName，不看模板 mesh 名**：Driver_RDA 网格也可以配 Tireur_Debout 动画；25 个乘员只共用 6 个 gfx（17/7/1 组）。
9. **键名三层**：leaf MapList `t_stand/b_stand`（小写）；FastAccesKey.Key 与 DefaultAnimationKey `STAND`（大写）；FastAccesKey.Mask `TOP/BOTTOM`；骨骼 mask #108520/#108522 与 #112363 不要混。
10. **3 个末段乘员算子不可达**：114620/114626/114632 及其整链无主；#98307 另有 #114617 孤儿锚点；它们仍计入 27/42 统计。
11. **LOD**：767 模板全用 TLodSelector #94256；3,068 个 DisabledOperators 全空；乘员模板 low/none 是 RequireOthersSkeleton=True 无 mesh；改模型须保 Bip01 骨架。
12. **结构易误读**：这 767 模板 Operators 只有本类 1 项且在 [0]；其他模板 [0] 常是 SetToPose；不要按位置跳/套用。
13. **1,122 是 all-reachable**：包含运输/可生成单位传播；direct 是 1,050（372+370+678，互不重叠）。
14. **DefaultAnimationKey 不是自由文本**：STAND 在 27/27 链里存在；乘员只有 STAND；缺失键回退方式未测。
15. **Camera 是 TRAN 引用**：27/27 TRAN[3] DefaultWorld；WSD 的 `$/M3D/Scene/CameraPrincipale` 是文本写法；改它别指望换动画。
16. **不要拿 T-34 参照**：295 对象 0 命中；载具无 .baf 动画，炮塔等由程序化骨骼驱动。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | 测什么 | 做法（摘） | 预期 / 记录 |
|---|---|---|---|
| CSA-T1 | DefaultAnimationKey 语义 | clone #94255 → `DefaultAnimationKey='COURSE'` → 替换 #82688.Operators[0]（只属 #18880 的模板） | 若被读则静止开播 Fusilier_course；否则仍站立。记录待机/移动/开火/T-pose |
| CSA-T2 | Torso | clone #94255 + #103130；clone torso 的 `OperatedBone='Bip01_NoSuch'`（或删 clone 的 Torso）→ #82688.Operators[0] | 全身照播、上身扭转消失/异常 → 证明 Torso 被消费；无变化→另有用处 |
| CSA-T3 | OperatorId | clone #94255，`OperatorId='biped_x'` → #82688.Operators[0] | 若纯名字则无变化；若按 `biped` 选算子则停播/报错 |
| CSA-T4 | Camera | clone #94255，Camera 改 `TRAN[7] CameraPrincipale`/`TRAN[4]` → #82688.Operators[0] | 若只是上下文则无变化；否则模型/动画异常。记录是否渲染 |
| CSA-T5 | AnimationFastAccessor 是唯一动画源 | clone #94255，accessor 改 #103331（乘员 [t_stand,b_stand] Driver_Stand）→ #82688.Operators[0] | 改播 Driver_Stand，COURSE 等状态缺失→回退/停；若仍播 COURSE 说明还有表 |
| CSA-T6 | 乘员模板共享范围 | 备份 NDF：`#89825.Operators[0] ← #94634`（Driver operator） | 392 host 模板/392 direct units（506 reach）都改 Driver_Stand；验证入度 1≠影响 1 |
| CSA-T7 | 共享 gfx 扩散 | 备份 NDF：改 #112160/#112161.FileName 为 Tireur_Debout | 全部使用 #100165 的飞行员（392 host）改片段；证明 6 gfx 被 25 算子共用 |
| CSA-T8 | 删 leaf 半身键 | 克隆 #94634 链（op/accessor/multiple/leaf），leaf 删 `b_stand`，`#81681.Operators[0]` 指 clone | 上半身 Driver_Stand、下半身 T-pose/停住/回退——测缺键行为 |
| CSA-T9 | 共享原对象影响面 | 备份 NDF：直接改 #94255.DefaultAnimationKey='COURSE' 不 clone | 372 个主武器模板全部受影响；370 副武器/乘员不变 → 证明全库级共享 |

## 9. 未确认项（11 条，完整见 JSON `open_questions`）

1. **OperatorId 语义**：`biped` 全库仅出现在这 27 个字段，零 DisabledOperators/Tag 引用；引擎是否按字面值识别？改掉会不会停播？
2. **DefaultAnimationKey 查表方式**：与 FastAccesKey.Key `STAND` 一致，但 leaf 键是小写 `t_stand/b_stand`；何时读（实例化/复位/回退）？缺失键会怎样？
3. **Torso 是否真激活 #103130**：它不在任何 Operators 列表，仅由两条 Torso 引用；扭转角来源（瞄准/目标/移动）未知；乘员为何全无 Torso？
4. **Camera 的两种写法**：编译库全 `TRAN[3] DefaultWorld`，WSD 写 `$/M3D/Scene/CameraPrincipale`；是否等价、改值是否有影响？
5. **为何只有 2 个共享步兵 operator**、副链独有 16 个 `*_special`：何时选 special 键（武器/兵种？），是否要同步改行为/弹药侧？
6. **状态机是谁**：leaf 有 172+16 个 t_/b_ 状态，但本类无状态字段；是 `TUniteBehaviourDescriptor`（372 行为表）还是移动/瞄准驱动？两套 accessor 是否缺一不可？
7. **乘员 3 套 clip（17/7/1）是否适配所有 Driver_*/Pilote 网格**（37 骨 vs 41 骨）；.baf 姿态空间映射尚未解（ANIMATION_STATUS）。
8. **3 个末段乘员算子 + 4 个无主 TSubDepiction**：删剩数据还是未来变体？引擎是否仍加载/会否异常？
9. **低 LOD（RequireOthersSkeleton=True）**：乘员网格消失时本算子是否仍驱动骨骼、是否耗性能？3,068 个 DisabledOperators 全空。
10. **下游共享面**：动 #102977/#102978（375 holder）或 #108562/#108563（1,122 单位可达）会同时改哪些单位/哪一层（行为侧 vs 外观侧）？
11. **换表复用**：把 AnimationFastAccessor 指向另一套已存在链（94255↔94263、乘员↔步兵）只是换表吗？是否另有按 OperatorId 校验？

## 10. 来源与复核

**数据/核对**（全部只读 `data/ndf/everything.ndfbin` + `data/reports/schema_reference.json`）：

- schema_reference：27 objects；5 props：AnimationFastAccessor 27/27、Camera 27/27、DefaultAnimationKey 27/27、OperatorId 27/27、Torso 2/27。本次重算值/填充一致。
- 27 对象、5 个声明属性（属性集合 == 声明集合）；767 条入边全来自 `TDepictionTemplate.Operators`（全在 `Operators[0]`）；767 模板；742（372 主 + 370 副）+ 25（42 条 subdepiction，4 条无主，38 活，678 host）；direct 1,050 / all 1,122；下游 27→27→30→410→194，46 clip、3 mask、188 fastkey。
- T-34 #19914 BFS 295 对象 0 命中。

**文档/社区（查过什么写什么）**：

- `docs/modules/DEEP_PLAN.md` §2；`docs/UNIT_SCHEMA.md:362`；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.3；`docs/UNIT_AUTHORING_GUIDE.md:370` 附近。
- `docs/modules/00-overview.md`（本类 0 命中）；`docs/modules/03-visual.md:92–104` §TDepictionTemplate（旧浅层 Operators 14,168 条 / 16 类；**未列本类**，grep `SkeletalAnimationOperator`/`CosmeticSkeletal` 0 命中；14,168 数字与本次一致）。
- 深档（同批/已验收）：`TDepictionTemplate`、`TUnite_Gdc_AnimationFastAccessor`、`TMultipleResourceAnimationMapHolder`、`TResourceAnimationMapHolder`、`TWeaponModelHolder`、`TSubDepiction`、`TGdcFastAccessKey`、`TGfxDescriptorAnimation`、`TDepictionDescriptor`、`TUniteBehaviourDescriptor`、`TCosmeticTurretOperatorDesc`（对照）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md:39`：仅一篇 "Models, materials and animation"；Animation 节一句 *Animation binding (`FileName`) selects the clip asset for that entry*，**没有** OperatorDesc/DefaultAnimationKey 字段说明。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:267`：本类 27；"步兵骨架剪辑 `DefaultAnimationKey "STAND"` + `AnimationFastAccessor` + `Torso`"；TResourceAnimationMapHolder 以键值挂载 t_course/b_course。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd:393+`：@object_65 本类文本实例（§5.3）。
- `archive/shelved/docs/archive/research/ANIMATION_STATUS.md:8–18`、`docs/MODEL_PATTERNS.md:95`、`docs/SKELETON_SKINNING.md` §34：46 个 .baf（旧文子项 43+3+1+1=48 自相矛盾）、Bip01 骨架、bip01 spine。
- `archive/shelved/reverse_engineering/re_rtti.txt`：runtime 类 `TCosmeticSkeletalAnimationOperator`、`TCosmeticTorsoTwisterOperator`；`TPropertyFastAndDumbReadWriteField<refptr<const TCosmeticTorsoTwisterOperatorDesc>>`。
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:214`（27/1122/5/share_optional）；`archive/shelved/bigmek_data/schema/component_audit.json:2242`（zh_class 装饰骨骼动画操作符、documented_props 0）；`editor_property_map.json`/`property_classification.json`（分类）。

**没找到**：社区文档/README 里没有本类名、`OperatorId="biped"`、`DefaultAnimationKey` 语义、`Torso` 行为的说明（仅 DATA_MODEL.md 一行）；`03-visual.md`、`00-overview.md` 未覆盖。运行时消费方式全部留给 §8/§9。
