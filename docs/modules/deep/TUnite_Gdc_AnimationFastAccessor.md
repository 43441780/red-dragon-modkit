# TUnite_Gdc_AnimationFastAccessor · 单位 GDC 动画快速访问器

> 深度档案（DEEP_PLAN §2） · 2026-12-21 · 作者 `deep-animaccessor` · 状态 **needs_test** · 置信度 **确定**（类结构、计数、引用与共享为全量只读重算；运行时消费方式未实测，见 §8）
>
> 机器可读版：[`data/modules/deep/TUnite_Gdc_AnimationFastAccessor.json`](../../../data/modules/deep/TUnite_Gdc_AnimationFastAccessor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）+ `data/reports/schema_reference.json`。所有统计为对本库的只读重算（%TEMP% 脚本）；未启动游戏、未改 NDF。

## 0. 一句话

**步兵动画链的一层单字段指针包装，不是「名字→动画」的表**：399 个对象全部只声明 `ResourceAnimationHolder`，各自指向一个互不重复的 `TMultipleResourceAnimationMapHolder`（400 个中除孤儿 `#114362` 外的全部）。它上接 372 个 `TUniteBehaviourDescriptor.AnimationFastAccessor` 和 27 个 `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor`，下接 multiple → `TResourceAnimationMapHolder` 的 `t_`/`b_` 键 → `TGfxDescriptorAnimation`。每个 accessor 入度恰为 1、无对象级共享；共享发生在 operator 层（2 个共享 operator 被 372/370 个模板用）与 gfx 层。**1,122 / 2,204 个单位可达**本类；T-34 / 载具不用。

| 问题 | 答案（本轮全量重算） |
|---|---|
| 它是什么 | 399 个 `TUnite_Gdc_AnimationFastAccessor` 对象；只 1 个声明属性 `ResourceAnimationHolder: ObjectReference` |
| 是名字→动画的 map 吗 | **不是**。没有名字/键/MapList 字段；实际状态键在叶表 `TResourceAnimationMapHolder.ResourceAnimations`，快速键在 `TGdcFastAccessKey` |
| 直接引用谁 | 399/399 → `TMultipleResourceAnimationMapHolder`（399 个不同目标，0 空、0 missing） |
| 被谁引用 | `TUniteBehaviourDescriptor.AnimationFastAccessor` **372** + `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor` **27**；各入度 1 |
| 共享吗 | accessor 自身不共享；2 个 operator（#94255/#94263）共享 → accessor #103129/#103138 间接服务 372/370 个模板；叶表/gfx 的共享见下 |
| 单位覆盖 | 1,122/2,204 个单位可达；396/399 个 accessor 有单位可达，3 个不可达 |
| T-34 | 不用；#19914 的 295 个可达对象里 0 个动画/Gdc 类 |

## 1. 对象图里的位置

```text
Unit_CHI_85_Riflemen #18880                       （Behaviour 侧，372 个步兵班之一）
 └ Modules['GroupeCombat'] → TModuleSelector #22496
    └ Default → TGroupeCombatModuleDescriptor #35973
       └ BehaviourDescriptor → TUniteBehaviourDescriptor #48544   (46 字段)
          └ AnimationFastAccessor → TUnite_Gdc_AnimationFastAccessor #61446   ← 本类（只 1 字段）
             └ ResourceAnimationHolder → TMultipleResourceAnimationMapHolder #82687
                └ ResourceAnimationsList = [NULL, #95221, #95222, #95223]   (62 / 110 / 16 键)
                   └ TResourceAnimationMapHolder.ResourceAnimations : MapList
                        t_stand / b_stand / t_course / … → TGfxDescriptorAnimation
                             ├ FileName / PlayInLoop / ForceDuree / UsefulnessMask
                             ├ FastAccesKey → TGdcFastAccessKey (Key/Mask/Variant/Version)
                             └ Mask → THierarchicalASEModelSkeletonMask

同一个单位的 cosmetic 侧（外观 operator，另一个入口）
 TWeaponModelHolder #48545
  ├ GfxWeaponModel → carrier #61447 → TDepictionTemplate #82688 → Operators[#94255]
  │    → TCosmeticSkeletalAnimationOperatorDesc → AnimationFastAccessor #103129
  │    → ResourceAnimationHolder #108710 → [NULL, #111227(62), #111228(110), NULL]
  └ GfxSecondaryWeaponModel → carrier #61448 → TDepictionTemplate #82689 → Operators[#94263]
       → AnimationFastAccessor #103138 → ResourceAnimationHolder #108717
       → [NULL, #111240(62), #111241(110), #111242(16)]
```

- **直接出边**：只有 `ResourceAnimationHolder`，399 条 → 399 个不同 `TMultipleResourceAnimationMapHolder`。
- **直接入边**：只有两个类同名的 `AnimationFastAccessor` 字段，372 + 27 条；每个 accessor 恰有 1 条入边，没有任何东西共享 accessor 对象本身。
- **无其它引用**：本类没有字符串/标量字段，也没有 `ClassNameForDebug`；399/399 都只写了 1 个属性。
- **T-34 不用**：Unit_T34_85M #19914 的 25 条 Modules 没有 GroupeCombat；从它 BFS 的 295 个对象里没有 `TUnite_Gdc_AnimationFastAccessor`、`TMultipleResourceAnimationMapHolder`、`TResourceAnimationMapHolder`、`TGfxDescriptorAnimation`、`TGdcFastAccessKey` 或 `TCosmeticSkeletalAnimationOperatorDesc`。

## 2. 全量数据画像（399）

### 2.1 声明属性（全类只有 1 个）

| 属性 | 类型 | 填充 | 说明 |
|---|---|---:|---|
| `ResourceAnimationHolder` | ObjectReference（0xBBBBBBBB） | **399 / 399** | 值 100% → `TMultipleResourceAnimationMapHolder`；0 空引用、0 missing、399 个不同目标 |

- 实例 399，id 范围 **59216–114633**；全部恰好 1 个属性；无 `ClassNameForDebug`、无额外字段。
- 与 `data/reports/schema_reference.json` 一致：`objects 399`；`ResourceAnimationHolder`，`ObjectReference`，`used 399 / total 399 / fill 1.0`，sample `-> TMultipleResourceAnimationMapHolder`，`meaning = 动画资源持有者`，`unknown_tokens = ["holder"]`。
- 本类 class index 185、该属性 id 1105（按 `core/ndf.py` 的加载顺序）。值类型 399/399 为 `0xBBBBBBBB`。

### 2.2 399 个 accessor 的组成与指向

| 上游所有者（经 `AnimationFastAccessor`） | accessor 数 | accessor id | 目标 multiple | `ResourceAnimationsList` | 叶子 |
|---|---:|---|---|---|---|
| 372 个 `TUniteBehaviourDescriptor` | **372** | 59216–73428 | 372 个互不重复（81337–89338） | 4 项：`[NULL, G0(62键), G1(110键), G2(16键)]` | 372×3 = 1,116 个叶 holder，各链独占 |
| 共享主武器 operator `#94255`（`TCosmeticSkeletalAnimationOperatorDesc`） | **1** | 103129 | #108710 | 4 项：`[NULL, #111227, #111228, NULL]` | 2 叶（62、110 键） |
| 共享副武器 operator `#94263` | **1** | 103138 | #108717 | 4 项：`[NULL, #111240, #111241, #111242]` | 3 叶（62、110、16 键） |
| 25 个乘员 operator | **25** | 103331…106209 等 + 114621/114627/114633 | 25 个互不重复 | 1 项：`[一个 2 键叶]` | 25 叶（Driver_Stand×17、Tireur_Debout×7、Pilot_Stand×1） |
| **合计** | **399** | 59216–114633 | **399 个不同** = 400 个 multiple 去掉 #114362 | 374 个 4 项 + 25 个 1 项 | **1,146 个不同叶 holder，0 重叠** |

- 全库 `TMultipleResourceAnimationMapHolder` **400**：被本类 399 个 accessor 各引用 1 次；唯一未引用的是 **#114362**（`[#114363(80), #114364(62), #114365(110), NULL]`，80 键 `_replace` 组）。
- 全库 `TResourceAnimationMapHolder` **1,149** = 本类链上的 **1,146** 个叶 + #114362 的 **3** 个；1,146 个叶的引用来去均为 1 对 1（每个叶只被一个 multiple 引用，且该 multiple 只被一个 accessor 引用）。
- **对象级不共享，共享从值开始**：399 条链的 accessor→multiple→leaf 都是独立对象；共享发生在 `TResourceAnimationMapHolder` 的 MapList 指向的 `TGfxDescriptorAnimation`（273 个不同 gfx；172 个 gfx 各被 375 个 holder 用，详见 TResourceAnimationMapHolder 档案）。

### 2.3 入边、共享、单位覆盖

| 事实 | 数字 |
|---|---:|
| 本类实例 / 有入边的 | 399 / 399 |
| 入边总数 / 入度为 1 的 accessor | 399 / 399 |
| `TUniteBehaviourDescriptor.AnimationFastAccessor` | 372 条（372 个不同 accessor） |
| `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor` | 27 条（27 个不同 accessor） |
| 其它类/字段入边 | **0** |
| 可达本类的单位（2,204 个 `TUniteAuSolDescriptor` 中） | **1,122** |
| 有单位可达的 accessor | **396 / 399** |
| 无单位可达的 accessor | 3（#114621、#114627、#114633） |
| behaviour 侧：accessor / 单位 | 372 / 372（每 accessor 恰好 1 单位） |
| operator 侧：accessor / 单位（并集） | 27 / 1,122 |
| 22 个可达乘员 operator accessor 的单位并集 | 962（与 372 班单位相交 212；750 个单位只经 operator 侧可达） |

**Behaviour 侧 1:1:1:1**：372 个 `TUniteBehaviourDescriptor`（id 47436–55058）各被 1 个 `TGroupeCombatModuleDescriptor` 引用；372 个模块经各自私有 selector 到 372 个单位；每个 behaviour 的 `AnimationFastAccessor` 各是 1 个不同 accessor。372 个 behaviour accessor 各只被 1 个单位可达。

**Operator 侧共享在 operator 对象，不在 accessor**：27 个 operator 各被 1 个不同 accessor 引用（27 个 accessor 入度仍都为 1）。`#94255` 被 372 个 `TDepictionTemplate.Operators` 引用 → 它的 accessor `#103129` 服务 372 个模板/372 单位；`#94263` 被 370 个模板引用 → `#103138` 服务 370 个模板/370 单位；其余 25 个 operator 各只被 1 个模板引用。27 个 operator 直接引用的模板并集 **767**（372 + 370 + 25）。**不要因为 accessor 入度为 1 就说这条链不共享**：改 `#103129`/`#103138` 的字段会通过共享 operator 波及 372/370 个模板。

**乘员 accessor**：25 个乘员 2 键叶（17 `Driver_Stand`、7 `Tireur_Debout`、1 `Pilot_Stand`）中，22 个有单位可达，并集 **962** 个单位（与 372 个步兵班单位相交 212）。单个 accessor 可达单位数：1,1,2,3,5,9,16,17,18,18,20,20,23,25,26,27,30,36,50,66,119,506（重叠计入）；最大 `#106209`（operator #100165 → multiple #109386 → leaf #111728，Pilot_Stand）= **506** 单位；`#103388`=119、`#103416`=66、`#103521`=50。

**3 个不可达（晚出乘员）accessor 的完整链**：

```text
accessor #114621 / #114627 / #114633
 → multiple #114622 / #114628 / #114634
 → leaf #114623 / #114629 / #114635   (2 键，Tireur_Debout)
 ← operator #114620 / #114626 / #114632   (OperatorId='biped', DefaultAnimationKey='STAND')
 ← TDepictionTemplate #114619 / #114625 / #114631
 ← TSubDepiction #114618 / #114624 / #114630   (Anchor='Tireur_Debout'，入度 0)
```

这 3 个 accessor 仍各被 1 个 operator 引用（所以**不是**零入边），但没有单位可达；它们对应的 TSubDepiction 入度为 0，整条链从单位出发不可达。

### 2.4 名字里的 “Fast” 不在这层

本类没有任何名字或键字段。真正的两类键在更下游：

- `TResourceAnimationMapHolder.ResourceAnimations` 的 MapList 键：`t_<state>` / `b_<state>`（TableString，上半身/下半身）。
- `TGfxDescriptorAnimation.FastAccesKey` → `TGdcFastAccessKey`：`Key` / `Mask` / `Variant` / `Version`。

本类只是把「Behaviour / operator」接到「multiple 容器」的中间句柄；`FastAccessor` 与 `TGdcFastAccessKey` 的 `Gdc` 前缀相同但不是同一个东西。

## 3. 唯一字段逐条

| 字段 | 含义 | 典型值 | 怎么改 |
|---|---|---|---|
| `ResourceAnimationHolder` | **本类唯一字段**：指向该 Behaviour / 外观 operator 的动画映射容器 `TMultipleResourceAnimationMapHolder`，即唯一出边。不是叶表，不是 gfx，不是字符串键。 | 399/399 填写；0 空、0 missing；399 个不同目标，100% `TMultipleResourceAnimationMapHolder`（id 81337–114634）。样本：#61446→#82687；#103129→#108710；#103138→#108717；#106209→#109386。 | **只能换整包**：改这个指针 = 把该 accessor 所有者的整组动画表换掉，不能在这里改单个状态。要改状态请到 leaf 的 MapList 的 value；要改 gfx 字段先 clone gfx。372 个 behaviour accessor 对象级独占（1:1 到 1 个单位），仍建议 clone accessor；#103129/#103138 和乘员 accessor 必须先按共享边界 clone 上游 operator/template 整链。不要指向 #114362；跨 4↔1 项布局未测。 |

## 4. 典型样本

### 4.1 步兵班（Behaviour 侧，3 叶）— CHI_85_Riflemen

```text
Unit_CHI_85_Riflemen #18880
 → Modules['GroupeCombat'] → TModuleSelector #22496
 → Default #35973 (TGroupeCombatModuleDescriptor)
 → BehaviourDescriptor #48544 (TUniteBehaviourDescriptor; NbSoldatInGroupeCombat=10)
 → AnimationFastAccessor #61446   ← 本类，只有 1 个属性
 → ResourceAnimationHolder #82687 (TMultipleResourceAnimationMapHolder)
 → ResourceAnimationsList = [NULL, #95221 (62键), #95222 (110键), #95223 (16键)]
```

`#95221` 的 `t_stand`→#102977（Fusilier_stand.Ase2NdfBin，TOP，Mask #108520）、`b_stand`→#102978（BOTTOM）；`#95223` 的 `t_stand_vise_special`→#103109（Fusilier_bazooka_vise.Ase2NdfBin）。完整键/值与 gfx 字段见 TResourceAnimationMapHolder 档案。

### 4.2 同单位 cosmetic 侧（共享 operator，2/3 叶）

```text
#18880 → TWeaponModelHolder #48545
 ├ GfxWeaponModel → carrier #61447 → template #82688 → Operators[#94255]
 │   → accessor #103129 → multiple #108710 → [NULL, #111227(62), #111228(110), NULL]
 └ GfxSecondaryWeaponModel → carrier #61448 → template #82689 → Operators[#94263]
     → accessor #103138 → multiple #108717 → [NULL, #111240(62), #111241(110), #111242(16)]
```

两个 operator 是全库仅有的“共享 cosmetic operator”（372/370 个模板）；`#103129/#103138` 本身虽各入度 1，却透过 operator 被大量模板共用。**要改单个模板的动画，必须从 TDepictionTemplate→operator→accessor→multiple→leaf→gfx 整链 clone。**

### 4.3 乘员 2 键叶（G3）

```text
TDepictionTemplate #81681 → Operators[#94634] → accessor #103331
 → TMultiple #108768 → [#111301]
 → TResourceAnimationMapHolder #111301: { t_stand→#111976, b_stand→#111977 }
   （Driver_Stand.Ase2NdfBin，STAND/TOP 与 STAND/BOTTOM，Mask #112363 全身，PlayInLoop=True）
```

25 个乘员叶分 Driver_Stand 17 / Tireur_Debout 7 / Pilot_Stand 1；22 个有单位可达（962 单位），3 个晚出叶不可达。它们只有 `t_stand`/`b_stand` 两个键。

### 4.4 唯一没有 accessor 的 multiple（#114362）

```text
TMultipleResourceAnimationMapHolder #114362   （无 accessor）
 → [#114363(80键), #114364(62键), #114365(110键), NULL]
#114363: 64 个 *_replace（FastAccesKey.Version=2） + 8 个 *_special；0 个单位可达
```

不要把 #114362 / #114363–#114365 当模板或可用数据；只有 T-ANIMFA-01 这类诊断实验才会尝试把它接给 accessor。

## 5. 相近类，别混淆

| 类 | 数量 | 关系 / 区别 |
|---|---:|---|
| **TUnite_Gdc_AnimationFastAccessor** | 399 | 本类；1 个字段指向 multiple |
| `TMultipleResourceAnimationMapHolder` | 400 | 本类唯一直接目标，字段 `ResourceAnimationsList`；399 被本类用，#114362 未用 |
| `TResourceAnimationMapHolder` | 1,149 | 叶子表（MapList t_/b_ 键 → `TGfxDescriptorAnimation`）；与 399 条链间隔着 multiple |
| `TUniteBehaviourDescriptor` | 372 | 步兵班行为，46 字段；`AnimationFastAccessor` 是其中一个字段，与 372 accessor 1:1 |
| `TCosmeticSkeletalAnimationOperatorDesc` | 27 | 外观 operator（biped/STAND）；`AnimationFastAccessor` 是其 5 字段之一；2 个共享 + 25 个乘员 |
| `TGfxDescriptorAnimation` | 309 | 片段叶子，6 字段（FileName/FastAccesKey/Mask/UsefulnessMask/PlayInLoop/ForceDuree） |
| `TGdcFastAccessKey` | 254 | 真正的快速键（Key/Mask/Variant/Version）；不要与本类混名 |
| `TDepictionAnimationTreeNode` | 39 | 另一条孤立动画树（root #114509 无入边），与本类链无关 |

## 6. 怎么用 / 怎么改

1. **定位 Behaviour 侧**：单位页 → `Modules['GroupeCombat']` → selector → 模块 → `BehaviourDescriptor` → `AnimationFastAccessor`；点进本类后只有 `ResourceAnimationHolder` 可点，继续到 multiple → 叶。
2. **定位 operator 侧**：单位 → `ApparenceModel` 链 → `GfxWeaponModels` / `GfxSecondaryWeaponModel` → `TDepictionTemplate.Operators` → `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor`。乘员经 `TDepictionTemplate.SubDepictions` → `TSubDepiction`。
3. **只是查看**：本类无名字、无键；用 id 定位（`#61446` 等），不要按名称找。`TUniteBehaviourDescriptor.AnimationFastAccessor` 与 `TCosmetic...AnimationFastAccessor` 是同名字段，别当成同一个对象。
4. **改一个状态**：不要改本类指针，去叶表 `TResourceAnimationMapHolder.ResourceAnimations` 改对应 `t_`/`b_` 键的 value（最好先换成已有 gfx）。若要改 gfx 字段（FileName / PlayInLoop / ForceDuree / Mask / FastAccesKey），先 clone gfx（及其 FastAccesKey / Mask）。
5. **隔离单单位 / 单模板**：先克隆单位。Behaviour 侧 372 链对象级独占，通常只影响该班；但任何共享 operator（★#103129/#103138）都必须从 template→operator→accessor→multiple→leaf→gfx **整链克隆**。25 个乘员模板也按模板级共享处理（最多 506 单位）。
6. **整个动画表换掉**（少用、未测）：clone accessor → 把 `ResourceAnimationHolder` 指向另一个已有/克隆的 multiple → 接回 owner。注意 4 项↔1 项布局、#114362 都未经验证；不要直接作为内容改法。

## 7. 坑（改前必读）

1. **不是名字→动画的 map**：全类只有 1 个指针，不能加 `t_stand`/`FileName`；所谓 “Fast” 键在 `TGdcFastAccessKey`。
2. **accessor 数字 ≠ 单位数**：399 个 accessor，但只有 396/399 个有单位可达；1,122 个单位可达（2,204 中）。3 个晚出乘员 accessor 不可达；1,122 是去重值，不是各 accessor 单位数之和。
3. **对象级不共享 ≠ 整条链不共享**：2 个共享 operator（#94255/#94263）各被 372/370 个模板引用；它们的 accessor #103129/#103138 以及 multiple/leaf 都是共享边界。25 个乘员模板并集 962 单位（最大单 accessor 506）。没有看上游就别原地改。
4. **399 个 accessor 全都入度 1，没有两个 accessor 指向同一 multiple**；但旧的审计把它标 `share_optional`。不要把“accessor 不共享”当成“可以随便改它后面的 leaf/gfx”。
5. **#114362 是唯一未接线的 multiple**（3 个叶、80 键 _replace、Version=2、0 单位可达）；本类 399 个目标不包括它。不要擅自补第 400 个 accessor 或指向它。
6. **3 个不可达 accessor 仍然“被引用”**（被 operator 114620/114626/114632），只是从单位不可达；不等于它们可以安全使用。
7. **同名混淆**：`TUniteBehaviourDescriptor.AnimationFastAccessor`（372 个，每班 1 个）与 `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor`（27 个，2 共享 + 25 乘员）都指本类；`TGfxDescriptorAnimation.FastAccesKey`/`TGdcFastAccessKey` 是另一回事。
8. **本类 399 个实例没有 `ClassNameForDebug`**，只有 1 个属性；对象页不显示名称，只能按 id/对象号定位。
9. **Behaviour 侧和 operator 侧并存**：同一步兵单位有 #61446 和 #103129/#103138，双边谁驱动身体/谁优先未知；只改一边可能无感。先看 T-ANIMFA-05。
10. **T-34 / 载具不用本类**：不要因为载具没有这个对象就以为是缺数据；车辆由程序化骨骼驱动。

## 8. 未知项 / open questions

1. **“GDC” 的正式展开**：未找到；最可能 `Groupe de Combat`（372 个 behaviour 唯一上游是 `TGroupeCombatModuleDescriptor`），但不是确证。
2. **本类在运行时的真实作用**：是否被引擎读取、何时读、是否所有 399 个都真的被消费？目前只有静态入边和 RTTI 类型/refptr traits，没有函数级 xref 或实测；需 T-ANIMFA-01/03。
3. **Behaviour 路径 vs cosmetic operator 路径的分工**：同一单位两者并存；主武器 operator multiple 少 16 键 special 叶（2 叶），Behaviour 与副武器 operator 有 3 叶。谁驱动身体、武器、special？谁优先？数据不能回答。
4. **为何两个共享 operator 不共用一个 accessor/multiple**（#103129 2 叶 vs #103138 3 叶）：主/副武器分工还是历史遗留？
5. **3 条晚出乘员链**为何无单位可达（TSubDepiction 114618/114624/114630 入度均为 0）；是否可接线（T-ANIMFA-04）？
6. **#114362（80 键 _replace 组）为何没有 accessor**：是留给本类的“第 400 个”未生成，还是废弃旧格式？把它接到 accessor 是什么语义（高风险，T-ANIMFA-01）？
7. **指针跨 list 布局（4 项 ↔ 1 项）是否安全**；编号槽位 0..3 的语义与缺叶回退（与 `TResourceAnimationMapHolder` 的 open questions 同一问题）。
8. **缺失/清空 `ResourceAnimationHolder` 的后果**：数据中 0 空值、0 共享；没有任何原版先例。
9. **整个 accessor 共享是否可能/安全**：原版 399 个全部独占；理论上一份 multiple 可以被多个 accessor 指向，但没有先例。
10. **本类是否可由 id 之外的名称/哈希被运行时索引**：静态图只看得到两个 `AnimationFastAccessor` 字段的入边。

## 9. 实验规格（status 全为 not_run；由 lead 的统一测试通道执行）

| # | 实验 | 做法 / 预期 |
|---|---|---|
| **T-ANIMFA-01** | 指针是否被运行时读取 | 克隆 #18880 的 accessor #61446 → 只改 `ResourceAnimationHolder` 到乘员 2 键 multiple #108768（或孤儿 #114362），Behaviour #48544 指向克隆 accessor；看该班站/跑/瞄/射/换弹。预期：若指针被读，状态表严重残缺或换组，外观大改（可能 T-pose/崩）；若完全不变，说明 Behaviour accessor 未被消费或被覆盖/缓存。**高风险诊断。** |
| **T-ANIMFA-02** | 共享 operator 的克隆边界 | 克隆 #18880 主武器整链 #82688→#94255→#103129→#108710→#111227。只把克隆 leaf 的 `t_stand` value 改为 #102937（t_course TOP），接回克隆 carrier。预期只有该单位该模型上半身站立变跑，另一引用 #94255 的班不变；证明要整链克隆。 |
| **T-ANIMFA-03** | 字段必需性 | 克隆 #61446 并删掉 `ResourceAnimationHolder`（或置空引用），Behaviour #48544 指向它。预期：若必需则加载失败/缺动画/T-pose；若无影响，说明此字段可缺省或 Behaviour 侧不被读。**只做诊断。** |
| **T-ANIMFA-04** | 3 个不可达乘员链是否可用 | 克隆带 TSubDepiction 的步兵模板（如 #47706），把克隆 #59727 的 Depiction 从 #81681 改到 #114618（Tireur_Debout 链 → #114621 → #114623），或把 #114618 追加到 SubDepictions；观察 Tireur_Debout 锚点。预期若出现 Tireur 动画即可用；无变化/崩则可能是无用遗留或锚点不对。 |
| **T-ANIMFA-05** | Behaviour 侧 vs operator 侧谁驱动身体 | 两份 CHI_85_Riflemen 克隆：A 克隆 Behaviour 链 #48544→#61446→#82687→#95221，只改克隆 leaf 的 t_stand 上半身为 #102937，Behaviour 接回克隆 GC 模块；B 只克隆主武器 operator 链 #82688→#94255→#103129→#108710→#111227，改克隆 leaf 的 t_stand，接回克隆 carrier。预期 A 改站立上半身（若 Behaviour 为主表）、B 只影响武器/附加模型；若两边都变则是叠加/优先级问题。 |

## 10. 来源与检索记录

- **主数据**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）。本轮用 `core/ndf.py` 只读加载，重算：399 个实例的 1 属性/目标；全库 385,763 条 ObjectReference 入边；399 条 accessor→multiple→leaf 唯一性；2,204 个 `TUniteAuSolDescriptor` 的可达性 BFS；T-34 #19914 的 295 对象 BFS。脚本在 `%TEMP%`，未入仓库。
- `data/reports/schema_reference.json`：本类条目（399、1 个属性、fill 1.0、类型 ObjectReference、sample 目标类型）；以及 TUniteBehaviourDescriptor / TCosmeticSkeletalAnimationOperatorDesc / TMultipleResourceAnimationMapHolder / TResourceAnimationMapHolder 的对照条目。
- `docs/modules/DEEP_PLAN.md` §2；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（ObjectReference 8 字节、MapList/TableString 的值模型）；`docs/UNIT_SCHEMA.md` 第 300/303/362 行；`docs/UNIT_AUTHORING_GUIDE.md` §3.3（GroupeCombat 372）、§3.7（外观 operator 链）、§4.5（先 clone）。
- `docs/modules/deep/TResourceAnimationMapHolder.json` / `.md`：下游叶表、MapList 键→gfx、gfx 六字段、TGdcFastAccessKey、Mask、NULL 槽、7 种内容、共享边界与 7 条实验；`docs/modules/deep/TGroupeCombatModuleDescriptor.json` / `.md`：372 个步兵班、BehaviourDescriptor、两套 accessor 的上游说明（399 = 372 + 27；accessor 自身入度 1，不共享）。
- `docs/modules/03-visual.md`：grep `Animation|FastAccessor` → 0 命中（旧浅层 14+ 类没覆盖本类）；`docs/modules/00-overview.md` 仅全局背景。
- **社区**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` §Animation（L37–41）：*Animation binding (`FileName`) selects the clip asset for that entry.*；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L267：27 个 `TCosmeticSkeletalAnimationOperatorDesc`（`DefaultAnimationKey "STAND"` + `AnimationFastAccessor` + `Torso`）。
- **旧调查**：`archive/shelved/docs/archive/research/ANIMATION_STATUS.md` §12（L603–621，accessor→multiple→holder 的 NDF 接线）；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md` L254、`COMPONENT_AUDIT.md` L167/L180（399 / units 1122 / 1 property / share_optional；TGdcFastAccessKey 254）；`archive/shelved/reverse_engineering/re_rtti.txt` L5536–5539、5668、7911（类名与 `refptr<TUnite_Gdc_AnimationFastAccessor>` 属性 traits）。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`（399 objects / 1 property / occurrence 399）、`editor_property_map.json`（`control: ref`、`clone_policy: share_optional`、`units_using: 1122`）、`component_audit.json`、`all_units_property_stats.json`（1122）。
- **web_search 2026-12-21**：`"TUnite_Gdc_AnimationFastAccessor"`、`"AnimationFastAccessor" Wargame Red Dragon`、`wargame red dragon NDF animation fast accessor ResourceAnimationHolder` → 无相关命中（返回无关的 Sandbox.Animation.AnimationAccessor API、PCGamingWiki、MobyGames 等，未采用）。旧浅层文档 03-visual 也未覆盖本类；所以本档案的社区依据只有上面两条泛用动画说明。
