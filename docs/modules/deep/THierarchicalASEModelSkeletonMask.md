# THierarchicalASEModelSkeletonMask — 层级 ASE 模型骨架掩码（GDC 步兵/乘员动画分层骨骼蒙版）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-skeletonmask` · 状态 **needs_test** · 置信度 **确定**
> （6 个实例的字段/类型/值分布/入边/可达性均从 `data/ndf/everything.ndfbin` 只读重算并与 `schema_reference.json` 逐条一致；`MaskUnionCode` 的位义与 `AnimationSlot`/`Weights` 的精确混合公式是推断，见 §8。）
> 机器可读版：[`data/modules/deep/THierarchicalASEModelSkeletonMask.json`](../../../data/modules/deep/THierarchicalASEModelSkeletonMask.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 条 ObjectReference）+ `data/reports/schema_reference.json`。未启动游戏、未改 NDF。

## 0. 一句话与速览

**GDC 步兵/乘员动画链的『分层骨骼蒙版』**：6 个顶层对象，4 个声明属性。它被每个 `TGfxDescriptorAnimation.Mask` 引用（309 条边），负责告诉引擎这条 clip 作用于骨架的哪一层、哪些骨用多大权重；**上半身 #108520（0xFF00 + AnimationSlot 1 + 31 个权重）、下半身 #108522（0x00FF + 14 个权重）、乘员全身 #112363（0xFFFF + DefaultWeight 1.0）**。另 3 个无引用对象（#114614/#114615/#114616）是备用写法。

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | 纯数据资源（不是模块、不进单位 Modules）：`MaskUnionCode`、`AnimationSlot`、`DefaultWeight` 三个标量 + `Weights`（骨名→Float32 权重 MapList）。无逻辑、无脚本。 |
| 它引用谁 | **无**（出边 0）。`Weights` 的键是 TableString（STRG 下标），不是 ObjectReference。 |
| 谁引用它 | 只有 `TGfxDescriptorAnimation.Mask`：**309 条入边 / 309 个 gfx** → 按目标 153 / 150 / 6 / 0 / 0 / 0。 |
| 谁间接需要它 | 309 gfx 中 273 个被 `TResourceAnimationMapHolder` 使用、36 个只在未接线 `TDepictionAnimationTreeNode` 中、2 个两边共用。反图可达 **1,122 / 2,204** 个 `TUniteAuSolDescriptor`、1,149 个 holder、39 个 tree 节点。 |
| 6 个实例 | #108520 TOP（31 对权重，slot 1）；#108522 BOTTOM（14 对）；#112363 全身（DefaultWeight 1.0）；#114614 全身显式 40 对全 1.0；#114615/#114616 全身 DefaultWeight 1.0。**前 3 个被用，后 3 个 0 入边。** |
| 共享 | #108520 被 153 gfx、#108522 150、#112363 6；受影响 1,124+25 个 holder（并集=全库 1,149）。**改前必 clone。** |
| T-34 | 0：Unit_T34B #19913 / Unit_T34_85M #19914 / Unit_T34_85M1 #19915 的 295 个可达对象里本类、gfx、key 全为 0。载具不走 GDC 步兵动画链。 |
| 最大坑 | 共享极广 + 6 个对象都无名（无 ClassNameForDebug）；`#108520`/`#108522` 不是 `TGdcFastAccessKey`；`Weights` 缺省 ≠ 无动画（#112363 靠 `DefaultWeight=1.0` 驱动全身）；3 个无引用 mask 不是现役配置。 |

## 1. 对象图里的位置

```text
Unit_CHI_85_Riflemen #18880
 └ Modules['GroupeCombat'] → TModuleSelector #22496 → TGroupeCombatModuleDescriptor #35973
    └ BehaviourDescriptor #48544 (TUniteBehaviourDescriptor)
       └ AnimationFastAccessor #61446 (TUnite_Gdc_AnimationFastAccessor)
          └ ResourceAnimationHolder #82687 (TMultipleResourceAnimationMapHolder)
             └ ResourceAnimationsList[1] → #95221 (TResourceAnimationMapHolder)
                ├ t_stand → #102977 → Mask #108520   (TOP；31 个上体权重，AnimationSlot=1)
                ├ b_stand → #102978 → Mask #108522   (BOTTOM；14 个下体权重)
                ├ t_course → #102937 → Mask #108520
                └ b_course → #102938 → Mask #108522
```

```text
Unit_AR59_M40A1_ITA #18699
 └ Modules[10] → TApparenceModelModuleDescriptor #21385 → carrier #34902 → TDepictionTemplate #47706
    └ SubDepictions[0] #59727 → Depiction #81681 → Operators[0] #94634 (biped, STAND)
       └ AnimationFastAccessor #103331 → Multiple #108768 → ResourceAnimationsList[0] #111301
          └ t_stand → #111976 → Mask #112363 (0xFFFF, DefaultWeight=1.0, 无 Weights)
             b_stand → #111977 → Mask #112363（同一 mask，同文件 Driver_Stand）
```

- **T-34**：`Unit_T34B #19913` / `Unit_T34_85M #19914` / `Unit_T34_85M1 #19915` 正向可达各 295 个对象：`THierarchicalASEModelSkeletonMask`、`TGfxDescriptorAnimation`、`TGdcFastAccessKey` 计数均 **0**。不要往载具里塞动画链。
- **乘员**：6 个 gfx（Driver/Tireur/Pilot 的 STAND 各 TOP+BOTTOM）都指向 #112363，FastAccesKey.Mask 仍是 TOP/BOTTOM（Key STAND）。经 25 个 `TCosmeticSkeletalAnimationOperatorDesc` / 25 个 holder 到达 **962** 个单位（212 个同时也有普通步兵上/下半身链）。
- **孤儿 tree**：39 个 `TDepictionAnimationTreeNode` 全部未接线（根 #114509 无入边，无 unit/template 祖先）；它们也经 gfx.Mask 指向 #108520（39 个节点）/#108522（25 个节点），但不影响任何单位。

## 2. 全库数据画像

### 2.1 类声明与 6 个实例

`data/reports/schema_reference.json` 的 `THierarchicalASEModelSkeletonMask`：`objects=6`，4 个属性；
类索引 **234**；声明属性 id：**1412 Weights、1413 MaskUnionCode、1414 AnimationSlot、1418 DefaultWeight**
（1415–1417 正好是 `TGdcFastAccessKey` 的 Key/Mask/Variant，说明类边界）。**无 `ClassNameForDebug`、无 `_ShortDatabaseName`**。

| id | 角色 | MaskUnionCode | AnimationSlot | DefaultWeight | Weights 对数 | 入边 | 可达 holder / 单位 / tree |
|---:|---|---|---:|---:|---:|---:|---|
| **#108520** | 上半身 TOP（被用） | **65280 = 0xFF00** | **1** | — | **31** | 153 | 1,124 / 372 / 39 |
| **#108522** | 下半身 BOTTOM（被用） | **255 = 0x00FF** | — | — | **14** | 150 | 1,124 / 372 / 25 |
| **#112363** | 乘员全身（被用） | **65535 = 0xFFFF** | — | **1.0** | — | 6 | 25 / 962 / 0 |
| **#114614** | 未引用：全身显式权重 | 65535 = 0xFFFF | — | — | **40**（全 1.0） | 0 | 0 / 0 / 0 |
| **#114615** | 未引用：全身 DefaultWeight | 65535 = 0xFFFF | — | **1.0** | — | 0 | 0 / 0 / 0 |
| **#114616** | 未引用：全身 DefaultWeight | 65535 = 0xFFFF | — | **1.0** | — | 0 | 0 / 0 / 0 |

- **字段组合只有 3 种**：`Weights+MaskUnionCode+AnimationSlot`（#108520，1 个）；`Weights+MaskUnionCode`（#108522/#114614，2 个）；`MaskUnionCode+DefaultWeight`（#112363/#114615/#114616，3 个）。**没有任何对象同时有 Weights 与 DefaultWeight。**
- 6/6 是 TOPO 的 `toplevel` 对象（编译库 30,258/126,019 个 top-level 对象）；无额外字段、无越界属性。
- id 不连续：邻接检测显示 `108519 TTimelyReceiverFactoryCarrier`、`108521/108523 TGdcFastAccessKey`、`112362 TActionCall`、`112364 TResourceMultiMaterialMesh`、`114613 TResourceMultiMaterialMesh`、`114617 TSubDepiction`（108520/108521/108522/108523 成对交替是 mask 与 TGdcFastAccessKey）。
- 原始值类型：`Weights` = MapList（key TableString，value Float32）；`MaskUnionCode` = UInt32；`AnimationSlot` = UInt32；`DefaultWeight` = Float32。

### 2.2 Weights：完整分布

3 个实例共 85 对（31+14+40）；**全部值 = 1.0 / 0.5 / 0.0**：

| 实例 | 对数 | 1.0 | 0.0 | 0.5 |
|---|---:|---:|---:|---:|
| #108520 TOP | 31 | 29 | 1（`Bip01`） | 1（`Bip01 Xtra01`） |
| #108522 BOTTOM | 14 | 10 | 3（`Bip01 Pelvis`、`Bip01 Spine`、`Bip01 Spine1`） | 1（`Bip01 Xtra01`） |
| #114614 未引用 | 40 | 40 | 0 | 0 |

**#108520（31 个键）**

- 0.0：`Bip01`
- 0.5：`Bip01 Xtra01`
- 1.0（29 个）：`Bip01 Pelvis`、`Bip01 Spine`、`Bip01 Spine1`、`Bip01 Neck`、`Bip01 Head`、`Bip01 L Clavicle`、`Bip01 R Clavicle`、`Bip01 L UpperArm`、`Bip01 R UpperArm`、`Bip01 L Forearm`、`Bip01 R Forearm`、`Bip01 L Hand`、`Bip01 R Hand`、`Bip01 L Finger0/1/2`（3）、`Bip01 R Finger0/1/2`（3）、`Bip01 L Finger01/11/21`（3）、`Bip01 R Finger01/11/21`（3）、`Arme_1`、`Arme_2`、`FX_Tir_01`、`FX_Tir_02`

**#108522（14 个键）**

- 0.0：`Bip01 Pelvis`、`Bip01 Spine`、`Bip01 Spine1`
- 0.5：`Bip01 Xtra01`
- 1.0（10 个）：`Bip01`、`Bip01 Footsteps`、`Bip01 L Thigh`、`Bip01 R Thigh`、`Bip01 L Calf`、`Bip01 R Calf`、`Bip01 L Foot`、`Bip01 R Foot`、`Bip01 L Toe0`、`Bip01 R Toe0`

**#114614（40 个键，全 1.0）** = TOP∪BOTTOM：

```text
Arme_1, Arme_2, Bip01, Bip01 Footsteps, Bip01 Head, Bip01 L Calf, Bip01 L Clavicle,
Bip01 L Finger0, Bip01 L Finger01, Bip01 L Finger1, Bip01 L Finger11, Bip01 L Finger2,
Bip01 L Finger21, Bip01 L Foot, Bip01 L Forearm, Bip01 L Hand, Bip01 L Thigh, Bip01 L Toe0,
Bip01 L UpperArm, Bip01 Neck, Bip01 Pelvis, Bip01 R Calf, Bip01 R Clavicle, Bip01 R Finger0,
Bip01 R Finger01, Bip01 R Finger1, Bip01 R Finger11, Bip01 R Finger2, Bip01 R Finger21,
Bip01 R Foot, Bip01 R Forearm, Bip01 R Hand, Bip01 R Thigh, Bip01 R Toe0, Bip01 R UpperArm,
Bip01 Spine, Bip01 Spine1, Bip01 Xtra01, FX_Tir_01, FX_Tir_02
```

- 两表交集 **5** 个：`Bip01`、`Bip01 Pelvis`、`Bip01 Spine`、`Bip01 Spine1`、`Bip01 Xtra01`；只 TOP 26、只 BOTTOM 9；并集 **40**（= #114614 的键集合）。
- 5 个交集骨是躯干/根的中轴：TOP 给 `Bip01=0`、骨盆/脊柱=1；BOTTOM 反过来 `Bip01=1`、骨盆/脊柱=0；`Xtra01` 两边 0.5。**这是『同一骨架被上、下两条 clip 按骨权重切分后叠加』的最强数据证据。**
- 仅 TOP 的骨：颈/头、双锁骨/上臂/前臂/手/每手 6 个手指骨、`Arme_1/2`、`FX_Tir_01/02`（上体 + 挂点/枪口 FX）。仅 BOTTOM：`Bip01 Footsteps`、双大腿/小腿/脚/脚趾（腿脚 + 脚步声）。
- `#112363`/#114615/#114616 不写 Weights，靠 `DefaultWeight=1.0`。`#114614` 的权重键集合正好是 TOP∪BOTTOM 的 40 个骨全量枚举，值全 1.0，且没有 DefaultWeight。

### 2.3 引用、入边、出边

| 目标 | 入边（源对象） | 来源字段 | 可达 holder | 可达单位 | tree 节点 |
|---|---:|---|---:|---:|---:|
| #108520 | 153 | `TGfxDescriptorAnimation.Mask` ×153 | 1,124 | 372 | 39 |
| #108522 | 150 | `TGfxDescriptorAnimation.Mask` ×150 | 1,124 | 372 | 25 |
| #112363 | 6 | `TGfxDescriptorAnimation.Mask` ×6 | 25 | 962 | 0 |
| #114614 | 0 | — | 0 | 0 | 0 |
| #114615 | 0 | — | 0 | 0 | 0 |
| #114616 | 0 | — | 0 | 0 | 0 |

- 全库 385,763 条 ObjectReference 递归扫描（List/MapList/Map）后：指向本类的入边 **309 条、309 个不同源对象，100% 来自 `TGfxDescriptorAnimation.Mask`**；其它类 0 条。
- **本类出边 0 条**；`Weights` 的键是 TableString，不是引用。`TGfxDescriptorAnimation` 309/309 都有 `Mask`；全库没有第三种来源。
- `gfx.Mask × FastAccesKey.Mask` 交叉（309 个 gfx）：

| | #108520 | #108522 | #112363 |
|---|---:|---:|---:|
| FastAccesKey.Mask=TOP | 153 | 0 | 3 |
| FastAccesKey.Mask=BOTTOM | 0 | 150 | 3 |
| 合计 | 153 | 150 | 6 |

  即 **乘员 3 对（6 个）gfx 的 FastAccesKey.Mask 仍是 TOP/BOTTOM（`Key=STAND`，#108562/#108563），但 gfx.Mask 都用全身 #112363**——不要按 FastAccesKey.Mask 反推该用半身 mask。

### 2.4 共享、可达性、T-34

| 指标 | #108520 | #108522 | #112363 |
|---|---:|---:|---:|
| gfx 数 | 153 | 150 | 6 |
| ├ holder 使用（含共用） | 134 | 133 | 6 |
| ├ 仅 holder | 133 | 132 | 6 |
| ├ holder + tree 共用 | 1 | 1 | 0 |
| └ 仅 tree | 19 | 17 | 0 |
| 反图可达 holder | 1,124 | 1,124 | 25 |
| 反图可达 `TUniteAuSolDescriptor` | 372 | 372 | 962 |
| 反图可达 tree 节点 | 39 | 25 | 0 |
| 反图全部对象 | 7,024 | 7,007 | 5,949 |

- 309 gfx = 273 个 holder-used（271 仅 holder + 2 共用）+ 36 个 tree-only；`#102977`/`#102978` 是 holder 与 orphan tree 共用的 2 个。
- **单位集合**：#108520 与 #108522 的 372 个单位**完全相同**；与 #112363（962）交集 212；只用 #112363 的 750；372+750=**1,122 / 2,204**。三者并集的反图对象 11,861 个。
- **holder**：1,124（上/下） + 25（全身）= **1,149** = 全库全部 `TResourceAnimationMapHolder`。全部 holder 都被这 3 个已用 mask 覆盖；#114614/#114615/#114616 反图只有自身。
- **T-34**：`Unit_T34B #19913` / `Unit_T34_85M #19914` / `Unit_T34_85M1 #19915` 正向可达各 295 个对象，本类、`TGfxDescriptorAnimation`、`TGdcFastAccessKey` 均 0 个。
- 编辑影响半径：原地改 `#108520` 的任一字段 → 153 个 gfx、1,124 个 holder（含 1 个无单位可达的 orphan holder #114363 及其 80 键）、372 个单位、39 个 orphan tree 节点全部受影响；`#108522` 同理（150 gfx / 372 单位）；`#112363` → 6 gfx / 25 holder / 962 单位。

## 3. 字段语义（含推断）

### 3.1 `Weights`（MapList；3/6）

逐骨动画混合权重。键是骨架 pivot 名，值 Float32 0.0–1.0。TOP 与 BOTTOM 的 5 个共享键数值互补（0/1/0.5）证明它不是简单复制，而是把一条全身骨架按上/下两半分工后叠加的权重表。键的精确集合与值见 §2.2 与 JSON `weight_analysis`。
RTTI 旁证：`re_rtti.txt` L15354 附近，`THierarchicalASEModelSkeletonMask@Eugen` 后面紧跟 `ITypedProperty<TContiguousVectorWithInSituStorage<EugPair<TEugString,float>>>`（MSVC 名尾 `M`=float）。

### 3.2 `MaskUnionCode`（UInt32；6/6）

原版只有三值：`0xFF00`（上体）/ `0x00FF`（下体）/ `0xFFFF`（全身）。字段宽 UInt32，但**原版只用低 16 位**；不是骨数、不是骨骼 ID 列表。`0xFF00` 总与 `AnimationSlot=1` 同现，`0x00FF`/`0xFFFF` 都不写 slot，强烈提示：**低字节=槽 0（下半身基础层）的域，高字节=槽 1（上半身覆盖层）的域**（H2，推测）。每个 bit 对应哪些骨没有公开资料。

### 3.3 `AnimationSlot`（UInt32；1/6）

仅 `#108520=1`；其余 5 个缺字段（UInt32 缺省按 0 读）。它是『上半身 clip 作为槽 1 叠在槽 0 下半身之上』的最直接数据证据。是否只有 0/1 两槽、缺省是否显式 0、槽 1 是覆盖还是加权混合未验证。

### 3.4 `DefaultWeight`（Float32；3/6，全 1.0）

写出的 3 个对象（#112363/#114615/#114616）都没有 Weights：`0xFFFF + DefaultWeight=1.0` = 全身每骨权重 1.0。TOP/BOTTOM 不写 DefaultWeight 且不驱动未列骨 → 缺省推断为 **0**。语义有两种等价解释：Weights 缺失时的统一默认，或 Weights 未列骨的兜底；静态数据无法区分。

### 3.5 组合模式与推断

| 模式 | 对象 | 写法 | 作用（推断） |
|---|---|---|---|
| 上半身 | #108520 | 0xFF00 + AnimationSlot 1 + Weights 31 对 | 槽 1 覆盖层；颈/头/双臂/手指/挂点，中轴骨按 0–1 切分 |
| 下半身 | #108522 | 0x00FF + 不写槽位 + Weights 14 对 | 槽 0 基础层；根/腿脚/脚步声，中轴骨按 1/0 切分 |
| 乘员全身 | #112363（及 #114615/#114616） | 0xFFFF + DefaultWeight 1.0 + 无 Weights | 全身所有骨权重 1.0（未列骨兜底 1.0） |
| 备选全身 | #114614 | 0xFFFF + 显式 40 骨全 1.0 + 无 DefaultWeight | 枚举式全身；未列骨若存在则权重 0；未被引用 |
| 组合（H1/H2/H3） | — | 槽 0 下半身 + 槽 1 上半身；MaskUnionCode 选域，Weights 定骨权重，DefaultWeight 兜底 | 数据一致；精确公式/钳制/归一化未实测（§8） |

## 4. 典型样本

| gfx | Mask | holder / 键 | FileName | FastAccesKey（Key/Mask） |
|---:|---:|---|---|---|
| **#102977** | **#108520** | #95221 `t_stand` | `…/Common/Fusilier_stand.Ase2NdfBin` | #108562（STAND/TOP） |
| **#102978** | **#108522** | #95221 `b_stand` | `…/Common/Fusilier_stand.Ase2NdfBin` | #108563（STAND/BOTTOM） |
| **#102937** | **#108520** | #95221 `t_course` | `…/Common/Fusilier_course.Ase2NdfBin` | #108521（COURSE/TOP） |
| **#102938** | **#108522** | #95221 `b_course` | `…/Common/Fusilier_course.Ase2NdfBin` | #108523（COURSE/BOTTOM） |
| **#111976** | **#112363** | #111301 `t_stand` | `…/Common/Driver/Driver_Stand.Ase2NdfBin` | #108562（STAND/TOP） |
| **#111977** | **#112363** | #111301 `b_stand` | `…/Common/Driver/Driver_Stand.Ase2NdfBin` | #108563（STAND/BOTTOM） |
| #112042 / #112043 | #112363 | Tireur_Debout 的 t/b_stand | `…/Driver/Tireur_Debout.Ase2NdfBin` | #108562/#108563 |
| #112160 / #112161 | #112363 | Pilot_Stand 的 t/b_stand | `…/Driver/Pilot_Stand.Ase2NdfBin` | #108562/#108563 |

完整链：`Unit_CHI_85_Riflemen #18880 → … → #95221.t_course=#102937 → Mask #108520`（8 跳）；乘员链 `Unit_AR59_M40A1_ITA #18699 → … → #111301.t_stand=#111976 → Mask #112363`（11 跳）。详见 §1。

**唯一 WSD 实例**（`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L401–423）：

```text
Mask : t09 = @object_70 THierarchicalASEModelSkeletonMask toplevel (
    MaskUnionCode : t03 = 65535u
    DefaultWeight : t05 = 1.0
)
...
Mask : t09 = &object_70
```

`t_stand` 与 `b_stand` 两条 gfx 共用同一个 `&object_70`（全身 0xFFFF + DefaultWeight 1.0），FastAccesKey 仍分别 TOP/BOTTOM。WSD 中**没有** Weights / AnimationSlot 的源文本例子。

## 5. 共享与修改半径

- **#108520**：153 个 gfx（holder 134 = 133 仅 holder + 1 共用；tree-only 19）→ 1,124 holder / 372 单位 / 39 tree。
- **#108522**：150 个 gfx（holder 133 = 132 + 1；tree-only 17）→ 1,124 holder / 372 单位 / 25 tree。
- **#112363**：6 个 gfx（全部 holder）→ 25 holder / 962 单位。
- **#114614/#114615/#114616**：0 入边、0 holder、0 单位、0 tree（仅自身反图）。
- 并集：1,149 holder（全部）/ 1,122 单位（2,204 的 50.9%）/ 11,861 个反图对象。
- 1,124 个 holder 里包含 1 个无单位可达的 orphan holder `#114363`（80 键，G4 `_replace`/`_special` gfx 40 个用 #108520、39 个用 #108522），说明「holder 可达」≠「单位可达」。
- 2 个 tree 共用 gfx `#102977`/`#102978`；39 个 tree 节点都未接线，但共享 mask 被改后它们行为也会跟着变。

## 6. 怎么用 / 怎么改

1. **先读链**：步兵班从 `Unit… → Modules['GroupeCombat'] → Behaviour → AnimationFastAccessor → TMultipleResourceAnimationMapHolder → TResourceAnimationMapHolder → gfx → Mask`；乘员从 `… → TApparenceModelModuleDescriptor → carrier → TDepictionTemplate → SubDepictions → operator → accessor → … → gfx → Mask`（§1 已给两条实链）。
2. **只换动画/状态**：不动本类。改叶子 MapList 的 value 或换已有 gfx 指针即可。
3. **改某条动画的蒙版或权重**：先 clone 该 `TGfxDescriptorAnimation`（很多被数百 holder 共享）→ 再 clone 想改的 mask（本类）→ 改 clone 的字段 → 令 clone gfx.Mask 指向 clone mask → 让克隆叶（或克隆整条行为链/单位）指向 clone gfx。
4. **半身/全身三项成套**：上半身 = 0xFF00 + AnimationSlot 1 + 上体权重；下半身 = 0x00FF + 不写 slot + 下体权重；全身 = 0xFFFF + DefaultWeight 1.0 且不写 Weights（或 #114614 式 40 骨全 1.0）。
5. **权重写法**：键逐字等于骨名（带空格、大小写、`Finger01` 与 `Finger0` 并存）；值用 0.0/0.5/1.0。先 clone 再增删；改 TOP 不要丢 `Bip01=0` 和 `Xtra01=0.5`，改 BOTTOM 不要丢 Pelvis/Spine/Spine1=0。删 Weights 前想清楚 DefaultWeight。
6. **无名定位**：6 个对象都没有 `ClassNameForDebug`/`_ShortDatabaseName`；不能按名字 `ndf_explore` find，只能按 id 或 gfx 的 FileName/状态键辨。
7. **克隆工具缺口**：`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类、`TGfxDescriptorAnimation`、`TGdcFastAccessKey`、`TResourceAnimationMapHolder`、`TMultipleResourceAnimationMapHolder`、`TUnite_Gdc_AnimationFastAccessor`、`TUniteBehaviourDescriptor`；整单位克隆不会自动复制动画链，要手工逐层 clone 并重接。

## 7. 坑（改前必读）

1. **硬共享**：#108520 153 gfx、#108522 150、#112363 6 → 1,124+25 holder（=全库 1,149）、1,122 单位。原地改字段 = 全库动画一起变；**改前必 clone**。
2. **#108520/#108522 是本类，不是 `TGdcFastAccessKey`**：后者的 `Mask` 是 TableString `TOP`/`BOTTOM`；`AnimationSlot` 只在本类声明（used 1/6）。不要把 0xFF00/0x00FF 写进 key.Mask。
3. **无名**：无 `ClassNameForDebug`/`_ShortDatabaseName`，只能按 id 定位；6 个对象全是 toplevel。
4. **MaskUnionCode 不是骨数/ID 列表**：UInt32 但只用低 16 位，原版仅 0xFF00/0x00FF/0xFFFF；不要写零散位或 >0xFFFF。须与 AnimationSlot、Weights/DefaultWeight 成套改。
5. **Weights 键是字符串，不是引用**：带空格/大小写/数字后缀的骨名（`Bip01 L Finger01` 与 `Bip01 L Finger0`、`Bip01 Xtra01`、`Bip01 Footsteps`、`Arme_1/2`、`FX_Tir_01/02`）；写错被忽略/未验证，不要按索引写。全库 40 个 distinct 键。
6. **缺 Weights ≠ 无动画**：#112363（及 #114615/#114616）故意不写 Weights，用 DefaultWeight=1.0 全身驱动；半身 mask 不写 DefaultWeight、未列骨推断按 0。别给半身 mask 加 DefaultWeight=1.0，也别把 #112363 的空表模式误套上半身。
7. **中轴骨不能当重复删**：TOP/BOTTOM 共享 `Bip01`、`Bip01 Pelvis`、`Bip01 Spine`、`Bip01 Spine1`、`Bip01 Xtra01`，按 0/0.5/1 互补切分（Bip01 0 vs 1；Pelvis/Spine/Spine1 1 vs 0；Xtra01 0.5/0.5）。
8. **乘员不能用半身 mask**：6 个乘员 gfx 的 FastAccesKey.Mask=TOP/BOTTOM，但 gfx.Mask 都是 #112363；改 #108520/#108522 预期 Driver 只剩上半身/腿。普通步兵 gfx 也不要换 #112363。
9. **3 个无引用 mask 不是现役资源**：#114614（40 骨全 1.0）、#114615/#114616（同 #112363）；0 入边 / 0 单位。只可当模板，写进正式 gfx.Mask 前须 T-MASK-06。
10. **孤儿 tree 也引用现役 mask**：39 个 `TDepictionAnimationTreeNode`（根 #114509 无入边、0 单位可达）经 gfx 引用 #108520（39 节点）/#108522（25 节点）；改共享 mask 也会改它们（当前不影响单位）。
11. **deep_clone 不覆盖动画链**（见 §6 第 7 点）；`core/deep_clone.py` 白名单里只有 `TTurretSkeletonModuleDescriptor` 等，不含本类或 GDC 动画类。
12. **原版没有的取值别用于正式内容**：DefaultWeight 只有 1.0；Weights 只有 0/0.5/1；MaskUnionCode 只有 0xFF00/0x00FF/0xFFFF；AnimationSlot 只有 1；显式 0/删字段的等价性未测。

## 8. 未知项 / 需要实测

1. **MaskUnionCode 的精确位义**：0xFF00 / 0x00FF / 0xFFFF 是低字节=槽 0 域、高字节=槽 1 域吗？每位是否对应骨组？还是只是 0/1/2 的枚举？无公开资料/反编译符号；需 T-MASK-03 或反汇编。
2. **四字段的精确混合公式**：AnimationSlot 是否只选 base/overlay？MaskUnionCode 是准入过滤还是 layer mask？Weights 直接乘/归一化/插值？0.5 是逐 clip 还是最终权重（Xtra01 两边都 0.5 会相加成 1？）——未测。
3. **DefaultWeight 语义**：是 Weights 整个缺失时才生效，还是未列骨兜底？缺省是否=0？#114614 与 #112363 是否等价（40 个键之外还有没有未列骨，SPK 无法验证）？
4. **AnimationSlot 缺省**：是否=0、显式 0 与不写是否等价、合法范围是否只有 0/1、多个 clip 同为槽 1 如何合并、全身 #112363 不写 slot 是以 base 还是同时覆盖？
5. **3 个无引用 mask 的来源**：遗留/裁掉的内容/编辑器模板？#114614 的 40 键恰为 TOP∪BOTTOM 全 1.0，是早期『显式全身』方案吗？#114615/#114616 为什么和 #112363 完全同形？
6. **乘员全身 vs TOP/BOTTOM 查找**：6 个乘员 gfx 的 FastAccesKey.Mask 仍 TOP/BOTTOM 且与 Fusilier 共用 #108562/#108563；同一文件在 t_stand/b_stand 各播一次是否重复驱动？是否 key 冲突由 operator/holder 上下文区分？
7. **Weights 的 40 个键是否逐字等于真实骨架 pivot**：尝试解析 skeleton_all.spk 3,540 个块（仅 17 块能解出名字）及原始字节搜索 `Bip01`/`Xtra01`/`Pelvis`（skeleton_* 与 mesh_all.spk 均 0 命中，可能压缩/哈希）→ 无法确认键名到真实骨的映射、是否还有未列骨、拼错是否静默忽略。
8. **ASE / MaskUnionCode 命名来源**：`THierarchicalASEModelSkeleton` 为引擎运行时类（RTTI L15352），与 3ds Max `.ase` 导出链的关系没有一手文档；MaskUnionCode 无任何社区解释。
9. **缓存/生效时机**：mask 是否在 clip 加载时预计算/缓存；数据改后要不要重启或 repack；未测。
10. **两条全身路线并存原因**：#114614 显式 40 权重 vs #112363 DefaultWeight 1.0；以及 orphan tree 的 39 个节点在什么情况下被使用（当前 0 单位可达）。

## 9. 实验规格（status 全为 `not_run`；lead 统一测试通道执行）

| id | 做什么 | 预期 / 判定 |
|---|---|---|
| **T-MASK-01** | 克隆 #18880 动画链的最小部分（叶 #95221 → t_stand gfx #102977 → mask #108520），克隆 #108520 为 W0：31 个权重全改 0.0（另一组删 Weights + DefaultWeight 0.0），克隆 gfx.Mask→W0；b_stand 仍 #108522；接回实验单位看站立 idle。 | 上半身停住/不随原动画而下半身继续动 → Weights 有效；若上半身照常动 → 权重未走该路径或被 MaskUnionCode/AnimationSlot 压过。 |
| **T-MASK-02** | 克隆 #108520：W1 只把 `Bip01 L UpperArm` 1.0→0.0；W2 只在 Weights 追加 `Bip01 L Thigh`=1.0；各配克隆 t_stand 接回，看左臂/左腿。 | W1 左臂不再被驱动（右臂正常）→ 逐骨生效；W2 若 clip 含腿轨→左腿被上层拉走/错位；无变化→不按名称读或 clip 无该轨。 |
| **T-MASK-03** | 克隆 #108520 为 W3a 只改 MaskUnionCode 0xFF00→0x00FF（权重 31 对、AnimationSlot=1 保持）；W3b 只改 0xFFFF；各配克隆 #102977（t_stand TOP）接回看上半身/腿。 | W3a 选错层（上半身不被驱动/与下半身冲突）；W3b 可能近似全身。若都不变→不是运行时过滤位或只在缓存预载读。 |
| **T-MASK-04** | 克隆 #108520 为 W4a，AnimationSlot 1→0（或删字段）；克隆 #108522 为 W4b 追加 AnimationSlot=1；分别配克隆 #102977/#102978 接回，看上半身是否还叠在腿上/腿是否被盖。 | W4a 上层失效或抢骨抖动；W4b 可能下半身反向盖上半身。都不变→slot 可能只供编辑器/不影响混合。 |
| **T-MASK-05** | ① 克隆 #112363 为 W5a：删 DefaultWeight + 空 Weights（或 DefaultWeight=0.0），令克隆 #111976（Driver_Stand, STAND/TOP）的 Mask→W5a，看乘员是否不动；② 克隆 #108520 为 W5b：删 Weights + DefaultWeight=1.0，经克隆 t_stand 接回看腿是否随上半身 clip。 | W5a 乘员僵住→缺省按 0；W5b 腿开始被上层驱动→DefaultWeight 是兜底且 1.0 打开全部；不符合则推断有误。 |
| **T-MASK-06** | 克隆 #111976 为 G6a/b/c，分别把 Mask 指向 #114614（显式 40 骨全 1.0）、#114615、#114616，接回同一乘员模板，比较 Driver_Stand 与原 #112363 是否一致。 | #114615/#114616 预期等效；#114614 若 40 键覆盖全部变形骨则等效、否则缺动 → 区分显式枚举与 DefaultWeight 兜底；若都正常→可当模板。 |
| **T-MASK-07** | 克隆 #108520 为 W7：`Bip01 Spine` 1.0 依次改 0.5 / 2.0 / −1.0，各经克隆 t_stand 接回；看半混合/过度/反向/报错。 | 低优先；预期 0.5 部分混合、越界被钳或扭曲 → 确认编辑器是否应阻止越界；原版无负值/>1 先例。 |

## 10. 来源与检索记录

- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py`：本轮全量只读重算（126,019 对象 / 375 类 / 1,996 properties / 30,362 strings / 385,763 条 ObjectReference；类索引 234；统计脚本只在 `%TEMP%`，未入仓库）。
- `data/reports/schema_reference.json` → `THierarchicalASEModelSkeletonMask`（objects 6；4 个 prop 的 used/total 逐条一致）。
- `docs/modules/DEEP_PLAN.md` §2（deep 档案必需键；key_fields 覆盖全部声明属性）；`docs/UNIT_SCHEMA.md` L422（6 实例 / 4 属性 / MaskUnionCode, DefaultWeight, Weights, AnimationSlot）。
- 同批 deep 档案：[`TGfxDescriptorAnimation.json`](../../../data/modules/deep/TGfxDescriptorAnimation.json)（309 gfx、Mask→3 mask）、[`TGdcFastAccessKey.json`](../../../data/modules/deep/TGdcFastAccessKey.json)（TOP/BOTTOM 127、#108520/#108522 属本类的纠错）、[`TResourceAnimationMapHolder.json`](../../../data/modules/deep/TResourceAnimationMapHolder.json)（1,149 holder）、`TMultipleResourceAnimationMapHolder.md`、`TUnite_Gdc_AnimationFastAccessor.md`、`TCosmeticSkeletalAnimationOperatorDesc.md`、`TSubDepiction.json`、`TDepictionTemplate.md`。
- `docs/modules/03-visual.md`（旧浅层底稿；grep `SkeletonMask|ASE|AnimationSlot` 无本类）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_AUTHORING_GUIDE.md` §3.7/§4.5。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` §Animation（L37–41：*Animation binding (FileName) selects the clip asset for that entry*；未提 mask）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L265–274（27 个 TCosmeticSkeletalAnimationOperatorDesc；1,149 holder 键值）。
- 唯一 WSD 实例：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L401–423（0xFFFF + DefaultWeight 1.0；`&object_70` 共享；字段类型标签 t03/t05）。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L15331/L15352–15354（`THierarchicalASEModelSkeleton`、`THierarchicalASEModelSkeletonMask`、`EugPair<TEugString,float>`）、L5561–5568（refptr traits）、L5676、L1970（`THierarchicalASEModelController`）。
- 旧统计：`archive/shelved/bigmek_data/schema/property_classification.json`（objects 6 / units_using 1122 / clone_policy share_optional；occurrences 3/6/1/3）、`class_schema_all.json`、`component_audit.json`；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md` L236（6 / 1122 / 4 / share_optional）。
- 社区/网页搜索（2026-12-21）：web_search `THierarchicalASEModelSkeletonMask`、`MaskUnionCode` Eugen Wargame、Wargame Red Dragon NDF `AnimationSlot` skeleton mask、rd_mod `THierarchicalASEModelSkeletonMask` → **无相关命中**（返回无关论文/通用动画/其它游戏文档）；本类只见仓库内文档与数据。仓库 grep 关键词 `HierarchicalASEModel|SkeletonMask|MaskUnionCode|AnimationSlot` 只命中本类相关档案与一个 WSD 实例。
- **负结果**：`core/skeleton_lookup.py` 扫 skeleton_all.spk 3,540 个块仅 17 块能解出名字（如 `chassis`）；对 skeleton_all/us/ger/common 与 mesh_all.spk 原始字节搜 `Bip01`（ASCII/UTF-16）、`FX_Tir_01`、`Xtra01`、`Pelvis` 均 0 命中 → 无法用现有 SPK 解析器核对 40 个权重键与真实 pivot 的对应。
