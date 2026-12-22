# TMultipleResourceAnimationMapHolder · 多资源动画映射持有者（动画叶表 List 容器）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-multianim` · 状态 **needs_test** · 置信度 **确定**（400 实例、声明、引用、分布、共享为全量只读重算；运行时槽位/展平语义待测）
>
> 机器可读版：`data/modules/deep/TMultipleResourceAnimationMapHolder.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性，只读解析）+ `data/reports/schema_reference.json`。本轮用只读 Python 全量重算，未启动游戏、未改 NDF。
>
> 姊妹档案：`docs/modules/deep/TResourceAnimationMapHolder.md`（1,149 个叶表的 MapList / gfx / FastAccesKey / Mask 全量分析）。本档案只讲上一层容器，不重复叶层细节。

## 0. 一句话

**动画叶表的 List 容器**：唯一字段 `ResourceAnimationsList` 指向 1–4 个 `TResourceAnimationMapHolder`（叶表），每个叶表把 `t_`/`b_` 状态键映射到 `TGfxDescriptorAnimation`。400 个实例 = 372 个步兵 Behaviour 各 1 个 + 2 个共享外观武器 operator 各 1 个 + 25 个乘员 operator 各 1 个 + 1 个未接线 #114362；全库只有 `TUnite_Gdc_AnimationFastAccessor.ResourceAnimationHolder` 指向它（399 个 accessor → 399 个不同 multiple）。**T-34 等载具不接这条链。**

## 1. 对象图里的位置

```text
Unit_CHI_85_Riflemen #18880
 ├ Modules[13] → TModuleSelector #22496 → Default
 │   → TGroupeCombatModuleDescriptor #35973
 │       └ BehaviourDescriptor → TUniteBehaviourDescriptor #48544
 │           └ AnimationFastAccessor → TUnite_Gdc_AnimationFastAccessor #61446
 │               └ ResourceAnimationHolder → TMultipleResourceAnimationMapHolder #82687   ← 本类
 │                   └ ResourceAnimationsList = [NULL, #95221(62键), #95222(110键), #95223(16键)]
 │                        └ 每个 TResourceAnimationMapHolder（叶表）
 │                            └ ResourceAnimations : MapList<TableString, ObjectReference>
 │                                 t_stand→#102977 / b_stand→#102978 / … → TGfxDescriptorAnimation
 ├ GfxWeaponModels → TWeaponModelHolder #48545
 │   ├ GfxWeaponModel → carrier #61447 → TDepictionTemplate #82688 → Operators[0] #94255
 │   │    → accessor #103129 → TMultipleResourceAnimationMapHolder #108710（本类）
 │   │    → [NULL, #111227(62), #111228(110), NULL]
 │   └ GfxSecondaryWeaponModel → carrier #61448 → TDepictionTemplate #82689 → Operators[0] #94263
 │        → accessor #103138 → TMultipleResourceAnimationMapHolder #108717（本类）
 │        → [NULL, #111240(62), #111241(110), #111242(16)]
 └ （乘员外观走 TApparenceModelModuleDescriptor → TSubDepiction，见 §4.3）

乘员样本 Unit_AR59_M40A1_ITA #18699
 → Modules[10] TApparenceModelModuleDescriptor #21385 → Depiction #34902
 → TDepictionTemplate #47706 → SubDepictions[0] #59727 → Depiction #81681
 → Operators[0] #94634 → AnimationFastAccessor #103331
 → ResourceAnimationHolder #108768（本类）→ [ #111301 ]（1 个 2 键叶）→ t_stand→#111976 / b_stand→#111977
```

- **本类引用谁**：只有 `ResourceAnimationsList` 的 1,149 个有效值（全部 `TResourceAnimationMapHolder`）+ 376 个 NULL 槽；0 悬空。本类**没有**其它声明属性。
- **谁引用本类**：全库只有 `TUnite_Gdc_AnimationFastAccessor.ResourceAnimationHolder`：399 条边 / 399 个不同 accessor / 399 个不同 multiple；唯一无入边的 multiple 是 #114362。
- **上溯**：399 个 accessor = `TUniteBehaviourDescriptor.AnimationFastAccessor` 372（372 个 Behaviour）+ `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor` 27；27 个 operator 被 767 个 `TDepictionTemplate.Operators` 引用（372 + 370 + 25）。
- **单位可达**：2,204 个 `TUniteAuSolDescriptor` 中 **1,122 个**可达至少一个 multiple；396/400 个 multiple 可达（不可达的 4 个：114362、114622、114628、114634）。T-34 不接。

## 2. 全库数据画像

### 2.1 声明属性（全类只有 1 个）

| 属性 | 类型 | 填充 | 说明 |
|---|---|---:|---|
| `ResourceAnimationsList` | List（`T_LIST`；元素 100% ObjectReference → `TResourceAnimationMapHolder`，可为 NULL 槽） | **400 / 400** | 非空；400 个 List 共 1,525 个槽 = 1,149 有效 + 376 NULL |

- 类 id **209**；400 个对象，id 范围 **81337–114634**。
- 400 个实例都恰好只有这 1 个 prop；**没有** `ClassNameForDebug`、`_ShortDatabaseName` 或其它属性。
- `schema_reference.json` 一致：`objects 400`, `ResourceAnimationsList List used 400 / total 400 / fill 1.0`, samples `List[4]`, `List[1]`。
- 声明里只有 `List`，没有元素子类型；实际数据 1,149/1,149 个非 NULL 元素都是 ObjectReference → `TResourceAnimationMapHolder`。RTTI 类型是 `evector<refptr<TResourceAnimationMapHolder>>`（re_rtti L5953），与数据的 List 一致。

### 2.2 400 个实例 = 4 组 / 4 种布局

| 组 | multiple 数 | id | `ResourceAnimationsList` 内容 | 每实例逻辑键数 | 上游 accessor ← | 单位可达 |
|---|---:|---|---|---:|---|---:|
| **步兵 Behaviour** | **372** | 81337–89338 | `[NULL, 62键, 110键, 16键]` | 188 | 每个 Behaviour 1 个（共 372，1:1） | 372（每个 1 个） |
| **共享外观 operator** | **2** | 108710；108717 | 108710 = `[NULL, 62, 110, NULL]`；108717 = `[NULL, 62, 110, 16]` | 172；188 | #94255（372 模板）→#103129→108710；#94263（370 模板）→#103138→108717 | 372；370 |
| **乘员 operator** | **25** | 108768–109386（22 个）+ 114622/114628/114634（3 个晚出） | `[2键]`（1 项 List） | 2 | 25 个单模板 operator，各 1 个 accessor | 22 个可达（1–506 单位）；3 个 0 |
| **未接线的 G4** | **1** | **114362** | `[80键, 62键, 110键, NULL]`（index0 是 80 键叶 #114363） | 252 | 无 accessor | **0** |
| **合计** | **400** | 81337–114634 | 375 个 List[4] + 25 个 List[1] | — | 399 个 accessor（1 个 multiple 空置） | 396 个 multiple 可达 |

- **373 个标准 4 槽** = 372 个 Behaviour multiple + #108717；**#108710** 是唯一 2 叶的 4 项 List；**#114362** 是唯一 index0 非 NULL 的 4 项 List。
- 25 个乘员 multiple 按内容分：**17 个 Driver_Stand、7 个 Tireur_Debout、1 个 Pilot_Stand**（Pilot 只有 #109386）。
- 4 项 List 不等于「4 张叶表」：标准 Layout 只有 3 个非 NULL 叶（共 188 键）；2 叶的 #108710 只有 172 键；1 项乘员只有 2 键。
- content 去重后 **6 种完整内容**：373×188 键（标准）、17×2（Driver）、7×2（Tireur）、1×2（Pilot）、1×172（#108710）、1×252（#114362）——400 个对象，内容只有 6 种。

### 2.3 槽位逐 index 视图

| index | 有效对象引用 | NULL | 说明 |
|---:|---:|---:|---|
| 0 | **26** | **374** | 25 个乘员 2 键叶（它们的唯一项就在 index0）+ #114363（80 键，未接线 #114362 的第 0 槽） |
| 1 | **375** | 0 | 全部 62 键叶（基础状态：stand/course/tir/…） |
| 2 | **375** | 0 | 全部 110 键叶（`*_suppressed` / `*_pinned` / `*_cowering` / `*_stunned`） |
| 3 | **373** | **2** | 全部 16 键叶（`*_special`）；NULL 在 #108710 与 #114362 |
| **合计** | **1,149** | **376** | 400 个 List 的 1,525 个槽 |

- 1,149 个有效目标是 **1,149 个不同的 `TResourceAnimationMapHolder`**；每个被引用恰好 1 次；0 个其它类、0 个 missing。
- NULL 的编码是 `(0xFFFFFFFF, 0xFFFFFFFF)` 的 ObjectReference 槽，不是丢失对象。
- 注意 index0 不是固定空槽：标准 4 槽里它是 NULL，但 25 个乘员 multiple 的唯一一项在 index0，#114362 的 index0 也是有效 80 键叶。

### 2.4 内容 / 值共享（400 multiple 视角）

| 事实 | 数字 |
|---|---:|
| 400 个 multiple 的完整内容种数 | **6**（373 / 17 / 7 / 1 / 1 / 1） |
| 所有叶表合计 key→gfx 对 | **70,598**（= 1,149 个叶表全部 MapList 总条目） |
| distinct TableString 键 | **252**（126 对 t_/b_） |
| distinct TGfxDescriptorAnimation | **273** |
| distinct (key, gfx) 对 | **273** |
| 每个 multiple 内重复 map key | **0**（400/400） |
| 每个 multiple 内重复 FastAccesKey 四元组签名 | **0**（400/400） |
| 逻辑合并后的键数 | 188（373 个标准）/ 172（#108710）/ 252（#114362）/ 2（25 个乘员） |

- **同 multiple 内所有叶表互不重叠**：400/400 个 multiple 的叶表 map key 集合两两不交；把 `TGdcFastAccessKey` 的 `(Key, Mask, Variant, Version)` 拼成签名也 0 重复。因此逻辑上可以把各叶表当一张无歧义的大表；但**引擎到底展平还是按槽位取表，数据不能证明**（§8、§9）。
- **gfx 的共享（按 multiple 计）**：273 个 gfx 里 **172 个各被 375 个 multiple 使用**（64,500/70,598 = 91.4%），15 个×373，1 个×374（#103112 `b_course_vise_special`，同时出现在 G2 special 与 #114362 的 G4 里），2 个×17（Driver），2 个×7（Tireur），**81 个×1**（79 个只在 #114362 + 2 个只在 Pilot）。
- **叶表对象本身不共享**：1,149 个叶对象入度全为 1；400 个 multiple 对象里 399 个入度为 1、#114362 为 0。**共享发生在下游 gfx 与上游 operator/template**：2 个共享 operator #94255/#94263 被 372/370 个模板引用，2 个共享 multiple #108710/#108717 被 372/370 个单位可达；25 个乘员 multiple 可达 1–506 个单位。
- 373 个标准 multiple 内容全同但**不是同一对象**：各 multiple 的叶对象独立（各自入度 1）。改某叶表的 MapList value 只影响该 multiple 可达的单位；改它指向的 gfx 才跨 375 个 multiple 生效。
- 原版 4 槽内有 376 个 NULL；**删除/填满/重排/追加** 都未验证。

### 2.5 单位可达（2,204 个 `TUniteAuSolDescriptor` 全图 BFS / 位集）

| 集合 | 数量 |
|---|---:|
| 可达 ≥1 个 multiple 的单位 | **1,122 / 2,204** |
| 其中 Behaviour multiple 可达 | 372 |
| cosmetic multiple 可达 | 372（⊆ Behaviour） |
| 乘员 multiple 可达 | 962 |
| Behaviour ∩ 乘员 | 212 |
| unit→multiple membership 总数 | **2,152** |
| 每单位 multiple 数：1 / 2 / 3 / 4 / 5 / 6 | 734 / 17 / 159 / 157 / 51 / 4 |
| 可达 multiple | **396 / 400** |
| 不可达 multiple | #114362, #114622, #114628, #114634 |

- 由 372 + 962 − 212 = 1,122；cosmetic 的 372 全是 Behaviour 单位。
- 乘员 multiple 的可达单位数（多的在前）：#109386（Pilot）= **506**、#108777=119、#108787=66、#108835=50、#108819=36、#108924=30、#108923=27、#108778=26、#109064=25、#108768=23、#108841=20、#108905=20、#108781=18、#108873=18、#108898=17、#108895=16、#109078=9、#109344=5、#109192=3、#108930=2、#109091=1、#109098=1；#114622/#114628/#114634=0。
- 样本：`Unit_CHI_85_Riflemen #18880` 的 BFS 1,330 个对象、**3 个 multiple**（#82687、#108710、#108717）、3 个 accessor、**8 个叶表**。
- `Unit_T34_85M #19914` 的 BFS 295 个对象、**0 个** multiple / 叶表 / accessor。

## 3. 声明属性逐条

### 3.1 `ResourceAnimationsList`（List；400/400）

**含义**：按位置排列的**叶表指针数组**。每个非 NULL 元素是 ObjectReference → `TResourceAnimationMapHolder`（叶表，只有一个 `ResourceAnimations` MapList：`t_<state>`/`b_<state>` → `TGfxDescriptorAnimation`）。不是 MapList、不是 gfx 列表、不是叶表的 MapList；本类没有自己的动画字段。

**典型值**：

| multiple | 实例内容 | 说明 |
|---|---|---|
| #82687（CHI_85_Riflemen，Behaviour） | `[NULL, #95221(62), #95222(110), #95223(16)]` | 372 个 Behaviour 的标准形态，全部同构 |
| #108710（共享主武器 operator，accessor #103129） | `[NULL, #111227(62), #111228(110), NULL]` | 没有 16 键 special 叶（为什么？未知） |
| #108717（共享副武器 operator，accessor #103138） | `[NULL, #111240(62), #111241(110), #111242(16)]` | 3 叶的标准布局 |
| #108768（Driver 乘员，accessor #103331） | `[#111301]` | 1 个 2 键叶：`t_stand`→#111976、`b_stand`→#111977（Driver_Stand） |
| #114362（未接线，无 accessor） | `[#114363(80), #114364(62), #114365(110), NULL]` | #114363 含 64 个 `*_replace`（Version=2）+ 16 个 `*_special`；#114364/#114365 的内容分别与 #95221/#95222 相同 |

**叶表的代表值（只做速查，完整见同名档案）**：
- `#95221`：62 键；`t_stand`→#102977 `Fusilier_stand.Ase2NdfBin`（FastAccesKey STAND/TOP、Mask #108520、PlayInLoop=True）；`b_stand`→#102978（STAND/BOTTOM、Mask #108522）；`t_course`→#102937 `Fusilier_course`。
- `#95222`：110 键；`t_stand_vise_suppressed`→#103001 等（`*_suppressed/_pinned/_cowering/_stunned`）。
- `#95223`：16 键；`t_stand_vise_special`→#103109 `Fusilier_bazooka_vise`；`t_transition_to_special`→#103121（ForceDuree=1.0）。
- `#111301`：2 键；`t_stand`→#111976、`b_stand`→#111977，两者都是 `Driver_Stand.Ase2NdfBin`、Mask #112363（全身）。

**怎么改**：

1. **改一个状态的动画（最常用、最安全）**：不进本类，点进对应叶表的 `ResourceAnimations`，把目标 key 的 value 换成已有的 `TGfxDescriptorAnimation`。例：#82687 → 叶 #95221 → `t_stand` 的 #102977 换成 #102937（`Fusilier_course` 上半身），下半身 `b_stand` 不动，其它键不动。
2. **改 gfx 自身字段**（FileName / PlayInLoop / ForceDuree / Mask / FastAccesKey）：先 clone `TGfxDescriptorAnimation`（要改 Key/Mask/Variant/Version 还要 clone `TGdcFastAccessKey`；要改权重还要 clone `THierarchicalASEModelSkeletonMask`），让（克隆的）叶表指过去。**不要原地改共享 gfx**。
3. **换整张叶表 / 增删叶表**：先 clone `accessor` → 本类 multiple（克隆 `ResourceAnimationsList`）→ 目标叶表 →（必要时 gfx），再把克隆 accessor 接回 Behaviour / operator。不要在共享 multiple 上改。
4. **不要**：填/删/重排 376 个 NULL、改变 4 槽 [NULL,62,110,16] 顺序、把 25 个乘员 [2键] 硬改成 4 槽、把别的单位的叶表直接塞进共享 multiple、把 `ResourceAnimationsList` 当 MapList 改键。任何这种改动先看 §9。
5. **源文本（WSD）写法**：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L392–428 有真实例子（Pilot 乘员、1 项 List）：`TCosmeticSkeletalAnimationOperatorDesc → AnimationFastAccessor = @object_66 TUnite_Gdc_AnimationFastAccessor ( ResourceAnimationHolder : t09 = @object_67 TMultipleResourceAnimationMapHolder ( ResourceAnimationsList : t11 = [ @object_68 TResourceAnimationMapHolder ( ResourceAnimations : t12 = map[ ('t_stand', @object_69 TGfxDescriptorAnimation(...)) ... ] ) ] ) )`。

### 3.2 为什么说「多个叶表能拼成一张表」

- 400/400 个 multiple 内：各叶表的 map key **两两不重复**；`TGdcFastAccessKey` 的 `(Key,Mask,Variant,Version)` 签名也 0 重复。
- 所以每个 multiple 的有序叶表，逻辑上分别合并为 **188 / 172 / 252 / 2** 个唯一键。全库 70,598 条 key→gfx 出现、252 个 distinct key、273 个 distinct gfx、273 个 distinct (key,gfx) 对。
- 这是**数据层的可合并性**，不是「引擎一定 flatten」的证据。引擎可能 (a) 展平成 map-key 查找、(b) 用 FastAccesKey 查找、(c) 按 state/槽位选一张叶表——都需要实测（§9）。

### 3.3 RTTI 旁证（不是运行时证明）

- `re_rtti.txt` L5953：`TPropertyTraits<evector<refptr<TResourceAnimationMapHolder>>>` —— 正是本类 List 的属性类型；L6032–6033 有 `TResourceAnimationMapHolder` / `TMultipleResourceAnimationMapHolder` 类名。
- L7933：`TPropertyFastAndDumbReadWriteField<refptr<TMultipleResourceAnimationMapHolder>>` —— accessor 字段的类型（对应 `ResourceAnimationHolder`）。
- L8885–8894 有状态模板：`TTemplateStateFire<UAnimationList_FireSuppressed>`、`…FireCowering`、`…FirePinned`、`TTemplateStateIdle<UAnimationList_IdleSuppressed>`、`…IdlePinned`、`…IdleCowering`、`TTemplateStateFlee<UAnimationList_Stunned>`、`TStateUnite_Gdc`。与叶表 key 的 suppressed/pinned/cowering/stunned 分组**语言上对应**；但这些模板如何选到本类某个槽位/某张叶表，源码未见，不能当已证事实。
- L7895–7898 / L7931–7935：`TBaseUniteGdcAnimation`、`TBaseUniteGdcMask` 是 string-streamable 的枚举，和 `TGdcFastAccessKey` 同区；枚举值/用法未找到。

## 4. 典型样本链（全值）

### 4.1 `Unit_CHI_85_Riflemen #18880`（Behaviour 侧 3 叶 + 外观 2 multiple）

```text
#18880
 → Modules[13] → TModuleSelector #22496
   → Default → TGroupeCombatModuleDescriptor #35973
     → BehaviourDescriptor → TUniteBehaviourDescriptor #48544
       → AnimationFastAccessor → TUnite_Gdc_AnimationFastAccessor #61446
         → ResourceAnimationHolder → TMultipleResourceAnimationMapHolder #82687  ← 本类
           → ResourceAnimationsList = [NULL, #95221(62键), #95222(110键), #95223(16键)]
```

- #95221 = 基础 62 键（`t_stand`→#102977 `Fusilier_stand.Ase2NdfBin`，`b_stand`→#102978，`t_course`→#102937，…）。
- #95222 = 110 键（`t_stand_vise_suppressed`→#103001，…）。
- #95223 = 16 键（`t_stand_vise_special`→#103109 `Fusilier_bazooka_vise`，`t_transition_to_special`→#103121 ForceDuree=1.0，…）。

### 4.2 同一单位的外观链（共享 operator）

```text
#18880 → Modules[13] → TModuleSelector #22496 → TGroupeCombatModuleDescriptor #35973
 → GfxWeaponModels → TWeaponModelHolder #48545
   ├ GfxWeaponModel → carrier #61447 → TDepictionTemplate #82688
   │   → Operators[0] #94255 TCosmeticSkeletalAnimationOperatorDesc
   │   → AnimationFastAccessor #103129 → ResourceAnimationHolder #108710  ← 本类
   │   → ResourceAnimationsList = [NULL, #111227(62), #111228(110), NULL]
   └ GfxSecondaryWeaponModel → carrier #61448 → TDepictionTemplate #82689
       → Operators[0] #94263 → AnimationFastAccessor #103138
       → ResourceAnimationHolder #108717  ← 本类
       → ResourceAnimationsList = [NULL, #111240(62), #111241(110), #111242(16)]
```

- `#94255` 被 **372** 个 `TDepictionTemplate.Operators` 引用（主武器模板）；`#94263` 被 **370** 个模板引用（副武器模板）；25 个乘员 operator 各被 1 个模板引用。合计 767 个模板、767 条 operator 入边。
- 27 个 operator 均 `OperatorId='biped'`、`DefaultAnimationKey='STAND'`、`AnimationFastAccessor` 已填；仅 #94255/#94263 有 `Torso`→#103130。
- 因此 #108710 / #108717 是**全库共享范围最大的两个 multiple**（372 / 370 个单位可达）；改它必须 clone 完整外观链。

### 4.3 乘员样本（1 项 List）

```text
Unit_AR59_M40A1_ITA #18699
 → Modules[10] TApparenceModelModuleDescriptor #21385
 → Depiction #34902 TTimelyReceiverFactoryCarrier
 → TDepictionTemplate #47706 → SubDepictions[0] #59727 → Depiction #81681
 → Operators[0] #94634 TCosmeticSkeletalAnimationOperatorDesc
 → AnimationFastAccessor #103331 → ResourceAnimationHolder #108768  ← 本类
 → ResourceAnimationsList = [ #111301 ] → t_stand→#111976 / b_stand→#111977 (Driver_Stand)
```

- 25 个乘员 multiple：17 个 Driver_Stand、7 个 Tireur_Debout（含 3 个晚出 0 单位可达的 #114622/#114628/#114634）、1 个 Pilot_Stand（#109386，506 单位可达）。
- 单位可达数相差很大（1–506），不要以为每个乘员 multiple 都单用或都全共享。
- #18699 的 BFS 到达这个 multiple 的路径是本节这条；#18699 是 Apparence 侧（TSubDepiction 81681 → operator 94634）。

### 4.4 未接线的 #114362（G4 / Version=2）

```text
TMultipleResourceAnimationMapHolder #114362（无 accessor，0 单位可达）
 → ResourceAnimationsList = [ #114363(80键), #114364(62键), #114365(110键), NULL ]
   #114363 = 64 个 *_replace（FastAccesKey.Version=2）+ 16 个 *_special（Version=0）
      例：t_stand_vise_replace→#114368（Fusilier_stand，FK STAND_VISE/TOP/Version 2）
   #114364 内容 == #95221（62键 G0）；#114365 内容 == #95222（110键 G1）
```

- 全库唯一没有 accessor 的 multiple；不要当模板。它的 index0 与 4 项布局都异于标准组；为何存在未知。
- 它里面与标准组 G2 唯一共享的 gfx 是 #103112（`b_course_vise_special`，374 个 multiple 使用）。

## 5. 相近类关系（别混淆）

| 类 | 对象数 | 字段 | 与本类的关系 |
|---|---:|---|---|
| **TMultipleResourceAnimationMapHolder** | **400** | `ResourceAnimationsList`（List） | **本类**：1–4 个叶表的指针 List |
| `TResourceAnimationMapHolder` | 1,149 | `ResourceAnimations`（MapList） | 本类的直接元素/叶表；t_/b_ 状态键→gfx |
| `TUnite_Gdc_AnimationFastAccessor` | 399 | `ResourceAnimationHolder`（ObjectRef→本类） | 本类**唯一**上游入口；每个 accessor 入度 1 |
| `TUniteBehaviourDescriptor` | 372 | 46 字段，含 `AnimationFastAccessor` | 372 个步兵班 Behaviour；各 1 accessor→1 multiple |
| `TCosmeticSkeletalAnimationOperatorDesc` | 27 | OperatorId / DefaultAnimationKey / AnimationFastAccessor / Camera / Torso | 27 个 biped operator：2 个共享（372/370 模板）+ 25 个单模板乘员 |
| `TGfxDescriptorAnimation` | 309 | FastAccesKey / FileName / Mask / UsefulnessMask / PlayInLoop / ForceDuree | 叶表 MapList 的值；273 个被用 |
| `TGdcFastAccessKey` | 254 | Key / Mask / Variant / Version | gfx 的快速查找键；254 个签名全库不重复 |
| `THierarchicalASEModelSkeletonMask` | 6 | Weights / MaskUnionCode / AnimationSlot / DefaultWeight | 3 个被用（TOP #108520、BOTTOM #108522、全身 #112363） |
| `TDepictionAnimationTreeNode` | 39 | IAStates / Animations / Childs | **另一条孤立动画树**（36 个 gfx 本链不用）；别混 |

- 名字的 Multiple 是「多个 `TResourceAnimationMapHolder` 叶表」的容器，不是「一个资源多个动画」。
- `TMultipleResourceAnimationMapHolder` 与 `TResourceAnimationMapHolder` 是两级 holder；不要拿 `ResourceAnimationsList` 当 `ResourceAnimations` 用。

## 6. 怎么用 / 怎么改（建议工作流）

> 基于全量数据关系 + 原版「先 clone 再改」原则。**没有一条经过游戏实测**，实验见 §9。

1. **从单位定位**：`Unit → Modules['GroupeCombat'] → TModuleSelector.Default → TGroupeCombatModuleDescriptor → BehaviourDescriptor → AnimationFastAccessor → ResourceAnimationHolder → 本类 → ResourceAnimationsList[i] → 叶表 → ResourceAnimations[key] → TGfxDescriptorAnimation`。
2. **从外观定位**：`TWeaponModelHolder → GfxWeaponModel/GfxSecondaryWeaponModel → carrier → TDepictionTemplate → Operators[i] → AnimationFastAccessor → ResourceAnimationHolder → 本类 → …`；乘员走 `TApparenceModelModuleDescriptor → Depiction → TDepictionTemplate → SubDepictions[i] → Depiction → TDepictionTemplate → Operators[i] → …`。
3. **看值**：先看本类 List 长度与每项叶表的键数（62/110/16/2/80），确认是哪组；再看叶表 MapList。不要只看 `FileName`：同一个文件可以被多个 key 复用；t_/b_ 成对看。
4. **改一个状态**：只在克隆的叶表上改对应 key 的 value（优先换到已有 gfx，不 clone gfx）；如果要改 gfx 字段，先 clone gfx（及 FastAccesKey/Mask）。
5. **换整张/增删叶表**：clone `accessor → 本类 → 叶表 → gfx` 整链（或 clone 单位）后再改副本的 `ResourceAnimationsList`；改完把克隆 accessor 接回克隆的 Behaviour 或 operator。不要原地改共享 operator 的 multiple（#108710/#108717）或乘员 multiple（最高 506 单位）。
6. **保留布局**：375 个 4 槽标准布局 `[NULL, 62, 110, 16]` 的槽位顺序/NULL 保持原样；25 个乘员 1 槽 `[2]` 不要补成 4 槽；不要删 NULL / 重排 / 追加第 5 叶，除非做 §9 的对照实验。
7. **不碰**：#114362（未接线 G4）、3 个晚出乘员 multiple（#114622/#114628/#114634）、376 个 NULL、共享 gfx/mask/FastAccesKey（除非 clone）、`TDepictionAnimationTreeNode`（另一条孤立树）。不要为了「补齐」#108710 的 special 而原地改共享 operator（先做 T-MRAMH-06）。
8. **T-34/载具**：不接这条链；不要给载具硬塞 multiple（T-34 BFS 295 对象里 0 个动画类）。

## 7. 坑（改前必读）

1. **400 个对象 ≠ 400 种动画**：完整内容只有 6 种；373 个标准 multiple 是内容全同的独立对象。373 个标准 multiple 的叶对象各自独立（入度 1）；改某个叶表的 value 只改该 multiple 可达的单位（共享 multiple 时是全部可达单位），改 gfx 才跨 375 个 multiple 生效。
2. **变长 List**：375 个 `List[4]` + 25 个 `List[1]`；不要假设所有 multiple 都是 4 项。
3. **index0 不固定**：标准 4 项里 index0 是 NULL，但 25 个乘员的唯一项就在 index0；#114362 的 index0 是 80 键叶。别把 index0 当空槽/保留槽。
4. **NULL 是哨兵**：`(0xFFFFFFFF,0xFFFFFFFF)`，376 个（index0 374、index3 2）。不是丢失对象；不要删/补/重排（未测）。
5. **槽位语义未证**：数据上 index1=62 键基础、index2=110 键压制系、index3=16 键 special；但索引是否对应状态/优先级，源码/文档都没说。不要照字面改顺序或以为 4 槽固定对应 4 种状态。
6. **共享入口**：#94255/#94263 被 372/370 个模板引用 → #108710/#108717 可达 372/370 个单位；25 个乘员 multiple 中 #109386 达 506 单位、#108777 119。别原地改这些 multiple/叶表。
7. **gfx 共享更大**：172 个 gfx 各在 375 个 multiple 里；15 个×373；1 个×374；2×17；2×7；81×1。改 FileName/PlayInLoop/ForceDuree/Mask/FastAccesKey 必须先 clone gfx 以及它引用的 key/mask。
8. **同一 multiple 内 0 重 key / 0 重 FastAccesKey 签名**（400/400）是原版可合并的前提。人为塞入重复 key（如填 NULL 槽用已有叶）→ 谁覆盖谁未测，可能不确定或报错。
9. **未接线别当模板**：#114362（80 键 G4，`_replace` Version=2）无 accessor、0 单位；#114622/#114628/#114634（Tireur 乘员）也无单位。它们可能是旧版/备用/被裁数据，未知。
10. **乘员可达范围是 1–506，不是都单用/都共享**：22 个可达（1–506），3 个 0。改乘员要 clone `TDepictionTemplate/TSubDepiction → operator → accessor → 本类 → 叶 → gfx` 整链。
11. **T-34 等载具不用这条链**：Unit_T34_85M #19914 BFS 295 对象里 0 个本类/叶/accessor；T-34 无 GroupeCombat。缺它不是坏数据。
12. **本类对象没有名字**：400 个实例都没有 `ClassNameForDebug`/`_ShortDatabaseName`，只有 `ResourceAnimationsList`；只能靠 id 或从 accessor/Behaviour/operator 钻下来。schema 也只声明 1 个属性。
13. **别混层**：TMultipleResourceAnimationMapHolder（List）≠ TResourceAnimationMapHolder（MapList）≠ TUnite_Gdc_AnimationFastAccessor（入口指针）≠ TDepictionAnimationTreeNode（另一条孤立状态树）。
14. **不要「顺手」给 #108710 补 special 叶**：#108710 只有 2 叶、#108717 有 3 叶，原因未知；先按 T-MRAMH-06 设计、clone 共享 operator/模板链再试。也别把 25 个乘员 1 项 List 硬补成 4 项。

## 8. 未知项 / open questions

1. **槽位语义**：List 4 个位置是否有固定含义（某 GDC state 槽）？原版：标准 `[NULL,62,110,16]`、#108710 `[NULL,62,110,NULL]`、#114362 `[80,62,110,NULL]`、乘员 `[2]`。没有文档/源码说明 index 对应什么；可能只是 evector 的顺序。
2. **引擎是否展平**：同一 multiple 内 map key 0 重复、FastAccesKey 签名 0 重复，可合并为一张表；但不知道是 (a) 展平成 map-key 查找、(b) 展平成 FastAccesKey 查找，还是 (c) 按 state 选其中一张叶表。
3. **NULL 槽必需吗**？可填/删/重排吗？4 项 vs 1 项两种长度是版本/generator 差异，还是 kind marker？
4. **重复 key 优先级**：人为让两叶含同 key 或同 FastAccesKey 签名时谁胜（先/后/报错/忽略）？未测。
5. **#114362 的身世**：G4 80 键（64 个 `*_replace` Version=2 + 16 个 special）为什么无 accessor / 无单位可达？旧版？保留数据？待接模板？它 index0 的叶与标准叶几乎不共享（仅 #103112 与 G2 共享），真能当替换组用吗？
6. **#108710 为什么没有 special 叶**（#108717 有）？主武器 operator 故意不需要，还是漏配？（T-MRAMH-06）
7. **3 个晚出 Tireur 乘员链** #114622/#114628/#114634（accessor 114621/114627/114633、operator 114620/114626/114632、模板 114619/114625/114631）为什么没有单位可达？
8. **为什么 373 个内容完全相同的 multiple 逐单位复制**而不是共享叶对象？是否运行时每个角色需要独立 state/cache？还是生成器产物？（可用 T-MRAMH-04 验证共享是否可行）
9. **RTTI 枚举/状态模板的对应关系**：`TBaseUniteGdcAnimation` / `TBaseUniteGdcMask`（string-streamable）和 `UAnimationList_*`（FireSuppressed/FireCowering/FirePinned、IdleSuppressed/IdlePinned/IdleCowering、Stunned）与叶表 key 分组的关系；本类槽位是否与这些 state 一一对应？是编译期枚举查找还是字符串 key？
10. **多个 Behaviour 共用一个 multiple/accessor** 是否合法？accessor/multiple 是否有运行期缓存或引用计数？未测（T-MRAMH-04）。
11. **与 `TUnite_Gdc_AnimationFastAccessor` 的关系**目前只由数据/命名确认；其独立深度档案在本文写作时（2026-12-21）**尚未出现在 `data/modules/deep/`**，待交付后交叉校验。
12. **运行时修改** NDF 的 multiple/list 后是否要重载/重进游戏/重载资源包？测试通道需记录。
13. 本轮只扫 `data/ndf/everything.ndfbin`；DLC 包或其它文件里是否还有别的 multiple 实例未验证。
14. 叶层未知项（t_/b_、键集语义、gfx 共享、PlayInLoop/ForceDuree 等）见 `TResourceAnimationMapHolder` 档案 §8，此处不重复。

## 9. 实验规格（status 全为 not_run；由 lead 统一测试通道执行）

| # | 实验 | 做法 / 预期 |
|---|---|---|
| **T-MRAMH-01** | 槽位顺序 / 四槽假设 | clone CHI_85_Riflemen #18880 的 Behaviour #48544→accessor #61446→multiple #82687 整条；把克隆 multiple 的 List 从 `[NULL,#95221,#95222,#95223]` 改成 `[#95221,#95222,#95223]`（删 NULL）或 `[NULL,#95222,#95221,#95223]`（换序），接回克隆 accessor。若遍历查表则无影响；若固定 index 选表则错位/失效。 |
| **T-MRAMH-02** | 追加第 5 个叶（G4） | clone #82687，在 List 末尾追加 clone 自 #114363 的 80 键叶（含 `*_replace` Version=2 与 `*_special`），接回克隆 accessor。若整表合并则 `_replace` 键生效；若只认前 4 槽则被忽略。 |
| **T-MRAMH-03** | 重复 key / 填 NULL 槽 | clone #82687，把 index0 的 NULL 换成 #95221（或 clone #95221 并把 `t_stand` 上半身改指 #102937 course），形成与 index1 同 key 的重复。看 t_stand 取哪个值、index0 是否被纳入、重复键优先级（先到/后到/报错）。 |
| **T-MRAMH-04** | 两个 Behaviour 共享 multiple | clone 两个步兵班的 accessor，把 A 的 ResourceAnimationHolder 改成 B 的 multiple id（不 clone）；再只改 B 叶表的 `t_stand` → course gfx，看 A/B 是否同时受影响。若只是指针每次查表则立即生效；若有缓存则无变化/半生效。 |
| **T-MRAMH-05** | 空 multiple 指针 | clone 一个步兵班的 accessor，把 ResourceAnimationHolder 置 NULL 或改指空 List 的克隆 multiple，再挂回单位；看 T-pose / 动画冻结 / 可动无动画，还是崩溃。诊断性高风险。 |
| **T-MRAMH-06** | 给 #108710 补 special 叶 | clone 单位 #18880 的外观链（模板 #82688→operator #94255→accessor #103129→multiple #108710），在克隆 multiple 的 `[NULL,#111227,#111228,NULL]` 中把 NULL 槽换成 #111242（16 键 special，来自 #108717 第 3 叶），挂回克隆单位；看主武器单位是否出现 bazooka special。必须 clone 整条链。 |
| **T-MRAMH-07** | 乘员 1 项 List 的位置 | clone #108768 的 accessor→multiple→leaf 链（Driver 乘员），把 List 从 `[#111301]` 改成 `[NULL,#111301,NULL,NULL]`（index1）或 `[NULL,NULL,NULL,#111301]`（index3），挂回克隆 operator；看 Driver 是否仍播 stand。若遍历则无关；若固定 slot0 则失效。 |

> 实验结果写回本 JSON 的 `tests[].status/result` 或 lead 的 `EXPERIMENT_LOG.md`；在未测之前本档案保持 `needs_test`。

## 10. 来源与检索记录

- **数据（本轮只读重算）**：`data/ndf/everything.ndfbin` + `core/ndf_explore.py` / `core/ndf.py`。%TEMP% 脚本复核：400 个实例全属性、1,525 槽、1,149 叶引用、全库 385,763 ObjectReference 扫描入边、全图 BFS / 位集可达性、gfx 共享分布。未启动游戏、未改 NDF。
- **schema**：`data/reports/schema_reference.json` → `TMultipleResourceAnimationMapHolder`（objects 400；`ResourceAnimationsList` List used 400/total 400/fill 1.0；samples List[4]/List[1]）、`TResourceAnimationMapHolder`、`TUnite_Gdc_AnimationFastAccessor`。
- **规格**：`docs/modules/DEEP_PLAN.md` §2（档案格式）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（List/MapList/ObjectReference/TableString 值模型与硬规则）；`docs/UNIT_SCHEMA.md` L290/L299/L300（1149 / 400 / 399）；`docs/UNIT_AUTHORING_GUIDE.md` §3.7、§4.5（外观与克隆原则，原文未直接写本类）。
- **旧浅层**：`docs/modules/03-visual.md`（grep Animation 只命中 L102 Operators 2606/14168 一行，未覆盖本类）；`docs/modules/00-overview.md`（无相关条目）。
- **姊妹深度档案**：`docs/modules/deep/TResourceAnimationMapHolder.md` + `data/modules/deep/TResourceAnimationMapHolder.json`（叶表 MapList、252 键、273 gfx、FastAccesKey/Mask 全量）；`docs/modules/deep/TGroupeCombatModuleDescriptor.md/.json`（TMultiple 上游链）。`TUnite_Gdc_AnimationFastAccessor` 档案写作时尚未出现。
- **社区工具书**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` §Animation L37–41：*Animation binding (`FileName`) selects the clip asset for that entry.*（无本类条目）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L267/L274（27 个 `TCosmeticSkeletalAnimationOperatorDesc`、`TResourceAnimationMapHolder` 键值动画）。
- **真实 WSD 源文本**：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L392–428（本轮唯一见到的本类手写样本：1 项 List 的 Pilot 乘员）。
- **旧调查**：`archive/shelved/docs/archive/research/ANIMATION_STATUS.md` §12 L603–615（accessor→TMultiple→ResourceAnimationsList[3]→叶表）；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md` L242、`COMPONENT_AUDIT.md` L166（400 / units 1122 / 1 / share_optional）。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L5953–5958（`evector<refptr<TResourceAnimationMapHolder>>`）、L6032–6033（类名）、L7899–7933（TMultiple 属性 traits；L7933 accessor 字段 traits）、L8885–8894（`UAnimationList_*` 状态模板）。
- **bigmek 旧数据**：`archive/shelved/bigmek_data/schema/editor_property_map.json`（objects 400、units_using 1122、clone_policy share_optional、control=list）、`class_schema_all.json`、`property_classification.json`、`component_audit.json`（400/1/1122 对照）。
- **旁证**：`archive/research/WRG-Patcher-src/src/ndf/classification/GraphEquivalence.h` L80–83（把三个 holder 类列入图等价分类）。
- **web_search 2026-12-21**：`TMultipleResourceAnimationMapHolder`、`ResourceAnimationsList TResourceAnimationMapHolder`、`TUnite_Gdc_AnimationFastAccessor Wargame Red Dragon`、`Wargame Red Dragon animation modding Ase2NdfBin t_stand b_stand` → 无本类社区文档命中。另 web_fetch [TK3600 的 WGRD modding wiki cheat sheet](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets) → 通读无动画 holder 内容（只提到 GroupeCombat / GfxWeaponModels / 模型）。未找到更具体资料。
