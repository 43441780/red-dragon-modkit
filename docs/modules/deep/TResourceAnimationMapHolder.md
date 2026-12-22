# TResourceAnimationMapHolder · 资源动画映射持有者（步兵动画状态 → 片段叶子表）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-animmapholder` · 状态 **needs_test** · 置信度 **确定**（类/计数/引用/值分布为全量只读重算；运行时具体用 map 键还是 FastAccesKey 仍是推断，见 §8）
>
> 机器可读版：`data/modules/deep/TResourceAnimationMapHolder.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读解析）+ `data/reports/schema_reference.json`。本轮用只读 Python 全量重算，未启动游戏、未改 NDF。

## 0. 一句话

**步兵动画状态查找表的叶子对象**：唯一字段 `ResourceAnimations` 是 MapList，把 `t_`/`b_`（**TOP 上半身 / BOTTOM 下半身**）状态键映射到 `TGfxDescriptorAnimation` 片段；1,149 个对象全部由 `TMultipleResourceAnimationMapHolder.ResourceAnimationsList` **唯一引用一次**，并沿 `TUnite_Gdc_AnimationFastAccessor` 上接 372 个步兵班的 `TUniteBehaviourDescriptor` 与 27 个外观 operator。**T-34 等载具不走这条链。**

## 1. 对象图里的位置

```text
Unit_CHI_85_Riflemen #18880
 └ Modules['GroupeCombat'] → TModuleSelector #22496 → TGroupeCombatModuleDescriptor #35973
    ├ BehaviourDescriptor → TUniteBehaviourDescriptor #48544
    │   └ AnimationFastAccessor → TUnite_Gdc_AnimationFastAccessor #61446
    │       └ ResourceAnimationHolder → TMultipleResourceAnimationMapHolder #82687
    │           └ ResourceAnimationsList = [NULL, #95221, #95222, #95223]
    │                ├ #95221  (62 键)
    │                ├ #95222  (110 键)   TResourceAnimationMapHolder（3 个叶子）
    │                └ #95223  (16 键)
    │                     └ ResourceAnimations: MapList<TableString, ObjectReference>
    │                          key   = t_stand / b_stand / t_course / …    ← 状态键
    │                          value = TGfxDescriptorAnimation
    │                                  ├ FileName       → *.Ase2NdfBin 动画文件
    │                                  ├ FastAccesKey   → TGdcFastAccessKey
    │                                  │                   (Key, Mask=TOP/BOTTOM, Variant, Version)
    │                                  ├ Mask           → THierarchicalASEModelSkeletonMask
    │                                  ├ UsefulnessMask  = 81920
    │                                  ├ PlayInLoop      = True（缺省即 false）
    │                                  └ ForceDuree      = 1.0（只 special 过渡有）
    ├ GfxWeaponModels → TWeaponModelHolder #48545
    │   ├ GfxWeaponModel        → carrier #61447 → TDepictionTemplate #82688 → Operators[#94255]
    │   │    → accessor #103129 → TMultiple #108710 → [#111227(62), #111228(110)]
    │   └ GfxSecondaryWeaponModel → carrier #61448 → TDepictionTemplate #82689 → Operators[#94263]
    │        → accessor #103138 → TMultiple #108717 → [#111240(62), #111241(110), #111242(16)]
```

- **本类引用谁**：只有 `ResourceAnimations` 的 70,598 个值（全部 `TGfxDescriptorAnimation`）+ 252 个 TableString 键（不是对象）；0 悬空。
- **谁引用本类**：全库只有 `TMultipleResourceAnimationMapHolder.ResourceAnimationsList`：1,149 条 / 1,149 个不同 holder。每个 holder 入度 **1**；没有其他类/字段引用。
- **上溯**：本类 ← TMultiple 400 ← TUnite_Gdc_AnimationFastAccessor 399 ← `TUniteBehaviourDescriptor.AnimationFastAccessor` 372 + `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor` 27。400 个 multiple 里只有 **#114362** 没被任何 accessor 引用。

## 2. 全库数据画像

### 2.1 声明属性（全类只有 1 个）

| 属性 | 类型 | 填充 | 说明 |
|---|---|---|---:|
| `ResourceAnimations` | MapList（键 TableString，值 ObjectReference → TGfxDescriptorAnimation） | **1,149 / 1,149** | 非空；0 个重复键；0 悬空；总 70,598 对 |

- 实例 1,149；id 范围 **94248–114635**；全类**没有** `ClassNameForDebug`、`_ShortDatabaseName` 或其它属性。
- 与 `schema_reference.json` 一致：`objects 1149`, `ResourceAnimations MapList used 1149 / total 1149 / fill 1.0`。
- `data/reports/schema_reference.json` 把类型记成 `MapList`；编译 schema 没存子类型。实际数据：70,598 个键 **100% TableString**，70,598 个值 **100% ObjectReference→TGfxDescriptorAnimation**。

### 2.2 1,149 个实例 = 5 个键集 / 7 份内容

| 组 | 每实例键数 | holder 数 | 完整内容种数 | 键集 | 消费/接线 | 单位可达 |
|---|---:|---:|---:|---|---|---:|
| **G0 基础** | 62 | **375** | 1 | 31 个 stem ×（t_/b_） | 372 步兵 behaviour（multiple index1）+ 2 个共享 cosmetic（index1）+ 1 orphan | 374 |
| **G1 压制态** | 110 | **375** | 1 | 55 个 stem ×（t_/b_） | 同 G0 | 374 |
| **G2 _special** | 16 | **373** | 1 | 8 个 stem ×（t_/b_） | 372 步兵 behaviour（index3）+ #108717（index3） | 373 |
| **G3 乘员 stand** | 2 | **25** | 3 | `stand` 一对 | 25 个乘员 operator（各一个 1 项 multiple） | 22（962 单位） |
| **G4 _replace** | 80 | **1** | 1 | 40 个 stem ×（t_/b_） | 未接线 #114362（index0） | 0 |
| **合计** | | **1,149** | **7** | 126 个 stem | | **1,143** |

- 长度：**62×375、110×375、16×373、2×25、80×1**；70,598 条；mean 61.44、median 62、min 2、max 110。
- 252 个 distinct 键 = **126 对 t_/b_**（252/252 都有配对，无落单）。273 个 distinct `TGfxDescriptorAnimation`。
- id 范围：G0 94248–114364；G1 94249–114365；G2 94250–111242；G3 111301–114635；G4 114363。
- **G3 的 3 种内容**：`Driver_Stand.Ase2NdfBin` 17 个、`Tireur_Debout.Ase2NdfBin` 7 个、`Pilot_Stand.Ase2NdfBin` 1 个。**G4** = 8 个核心 stem 的 32 个 `_replace` 键 + 8 个 `_special` 键。
- **只有 7 份不同的完整 (key→gfx) 内容**（G0/G1/G2/G4 各 1 种，G3 3 种）。G0/G1/G2 的 375/375/373 个 holder 是**内容完全相同的独立对象**。

#### 键空间分类

- **G0（31 stem）**：`course, course2, course3, course_droite, course_gauche, course_arriere, deroute, deroute2, deroute3, mort_balle, mort_balle_violente, mort_explosion, mort_balle_dos, mort_explosion_dos, stand_vise, accroupi_vise, course_vise, course_droite_vise, course_gauche_vise, course_arriere_vise, stand, accroupi, tir, tir_secondaire, tir_secondaire2, tir_secondaire3, recharge, hit, hit_dos, hit_explosion, look_around`。
- **G1（55 stem）**：16 个基础 stem（`accroupi_vise, stand_vise, course_vise, course_droite_vise, course_gauche_vise, course_arriere_vise, recharge, tir, hit, hit_dos, hit_explosion, tir_secondaire, accroupi, stand, course, look_around`）各加 `_suppressed` / `_pinned` / `_cowering`（16×3=48）；加 7 个 `_stunned`（`accroupi, stand, deroute, hit, hit_dos, hit_explosion, tir_secondaire`）。合 55。
- **G2（8 stem，`_special`）**：`stand_vise, course_vise, course_droite_vise, course_gauche_vise, course_arriere_vise, tir, transition_to, transition_from`。文件是 `Fusilier_bazooka_*`（反坦克火箭）；两个 transition 的 `ForceDuree=1.0`。
- **G4（40 stem）**：8 个核心 stem（`accroupi_vise, stand_vise, course_vise, course_droite_vise, course_gauche_vise, course_arriere_vise, recharge, tir`）的 `_replace`，再加它们的 suppressed/pinned/cowering `_replace`（8×4=32）；加 G2 的 8 个 `_special`（**这 8 个不带 `_replace`**）。
- 键的名字是**动画状态代码**（法语/拼音式缩写）：`vise`=瞄准、`tir`=射击、`recharge`=换弹、`mort_*`=死亡、`hit`=受击、`deroute`=溃退、`accroupi`=蹲、`stand`=站、`course`=跑；`tir_secondaire` 指向 `Fusilier_grenade*`（副武器=手雷）。不是本地化文本。

#### G0 键 → 文件（示例）

| stem | FileName（GameData:/Assets/3D/Units/Common/…） | FastAccesKey | Variant | PlayInLoop |
|---|---|---|---|---:|
| stand | Fusilier_stand.Ase2NdfBin | STAND | 0 | True |
| stand_vise | Fusilier_stand_vise.Ase2NdfBin | STAND_VISE | 0 | True |
| accroupi | Fusilier_accroupi.Ase2NdfBin | ACCROUPI | 0 | True |
| accroupi_vise | **上半身** Fusilier_stand_vise / **下半身** Fusilier_accroupi | ACCROUPI_VISE | 0 | True |
| course | Fusilier_course.Ase2NdfBin | COURSE | 0 | True |
| course2 / course3 | Fusilier_course2 / Fusilier_course3 | COURSE | 1 / 2 | True |
| deroute2 / deroute3 | Fusilier_deroute2 / 3 | DEROUTE | 1 / 2 | True |
| tir | Fusilier_tir.Ase2NdfBin | TIR | 0 | 缺省(false) |
| tir_secondaire / 2 / 3 | Fusilier_grenade / grenade2 / grenade3 | TIR_SECONDAIRE | 0 / 1 / 2 | 缺省(false) |
| recharge | Fusilier_recharge.Ase2NdfBin | RECHARGE | 0 | 缺省(false) |
| mort_balle | Fusilier_mort_balle.Ase2NdfBin | MORT_BALLE | 0 | 缺省(false) |
| look_around | Fusilier_look_around.Ase2NdfBin | LOOK_AROUND | 0 | 缺省(false) |

（表中 stem 省略 `t_`/`b_` 前缀；完整 70,598 条是 252 个键，不逐条展开。`t_` 与 `b_` 几乎都指同一文件，由不同 `Mask` 分上半/下半身，见 §3.4。）

### 2.3 TMultiple 的槽位 / 上游布局（400 + 399）

| 拥有者 | multiple 数 | list 布局（index0→3） | 有效叶 | 说明 |
|---|---:|---|---:|---|
| 372 个步兵 `TUniteBehaviourDescriptor` | 372 | `[NULL, G0(62), G1(110), G2(16)]` | 3 | 每班一个专用 multiple（372 个不同；对应 372 个步兵班单位） |
| `TCosmeticSkeletalAnimationOperatorDesc` #94255 | 1 → #108710 | `[NULL, G0(62), G1(110), NULL]` | 2 | 被 372 个 `TDepictionTemplate.Operators`（主武器模板）引用；accessor #103129 |
| #94263 | 1 → #108717 | `[NULL, G0(62), G1(110), G2(16)]` | 3 | 被 370 个模板（副武器模板）引用；accessor #103138 |
| 25 个乘员 operator | 25 | `[G3(2)]` | 1 | 每个 operator 被 1 个 `TDepictionTemplate.Operators` 引用，该模板再由 `TSubDepiction.Depiction` 引用；乘员文件 Driver/Tireur/Pilot |
| 未接线 | 1 → #114362 | `[G4(80), G0(62), G1(110), NULL]` | 3 | **无 accessor**；#114363/#114364/#114365 |
| **合计** | **400** | 375×4 + 25×1 | **1,149 有效** | 另 376 个 NULL 槽 |

- **TMultiple 400** 的 `ResourceAnimationsList` 共 1,525 项 = **1,149 有效引用 + 376 个 `(0xFFFFFFFF,0xFFFFFFFF)` 空槽**。空槽分布：index0 374 个、index3 2 个（#108710 有 index0+index3 两个空槽；#114362 空槽在 index3）。**这是原版常态，不是数据损坏**。
- **accessor 399 = 372 + 27，全部被引用且入度=1**；每个 accessor 的 1 个 `ResourceAnimationHolder` 指向一个互不重复的 multiple（399 distinct，余下 1 个 multiple 是 #114362）。`TUniteBehaviourDescriptor` 的 372 个 accessor 互不共享，`TCosmetic...` 的 27 个 accessor 也互不共享；**共享的是 operator 对象**（#94255 引用 372 次、#94263 引用 370 次、25 个各 1 次 → 767 个不同 `TDepictionTemplate`）。
- 767 个模板 = 372 个 `GfxWeaponModel` + 370 个 `GfxSecondaryWeaponModel` + 25 个乘员 `TSubDepiction.Depiction`。

### 2.4 引用、共享、覆盖率（全量重算）

| 事实 | 数字 |
|---|---:|
| 本类实例 | 1,149 |
| 本类入边 / 入度为 1 的 holder | 1,149 / 1,149 |
| `ResourceAnimations` 总条目 | 70,598 |
| distinct 键 / distinct TGfxDescriptorAnimation | 252 / 273 |
| 全部 TGfxDescriptorAnimation | 309（273 被 holder 用，其中 2 个也被树用；36 个只被 TDepictionAnimationTreeNode 用） |
| 从 2,204 个 `TUniteAuSolDescriptor` 出发可达的 | **1,122** 单位（372 步兵 + 962 乘员/模板 − 212 重叠） |
| 从单位出发可达的 holder | **1,143 / 1,149**（不可达：114363,114364,114365,114623,114629,114635） |
| 从单位出发可达的 multiple / accessor | 396 / 400；396 / 399 |
| 无入边的 multiple | #114362（及其 3 个叶） |
| 无单位可达的晚出乘员链 | #114623/#114629/#114635 ← multiple 114622/114628/114634 ← accessor 114621/114627/114633 ← operator 114620/114626/114632 ← template 114619/114625/114631 ← TSubDepiction 114618/114624/114630 |

**共享复用（重点）**

- **holder 对象不共享**（每个入度 1），但**值的目标共享**：273 个被 holder 用到的 gfx 中，**172 个各被 375 个 holder 引用（64,500 / 70,598 = 91.4%）**、15 个×373、1 个×374、2 个×17、2 个×7、81 个×1。
  例：`t_stand` 的 TOP gfx **#102977** 被 375 个 holder 用；`#102937/#102938`（t_course 的 TOP/BOTTOM）各被 375 个；`#102965/#102966`（t_stand_vise）各被 375 个。
- **TGdcFastAccessKey 254 个**（309 次引用）：235 个只被 1 个 gfx 用、15 个×2、2 个×4（#108562 STAND/TOP 与 #108563 STAND/BOTTOM 各被 Fusilier/Driver/Tireur/Pilot 4 个 gfx 用）、1 个×19（#114534 KEY/TOP）、1 个×17（#114535 KEY/BOTTOM）。254 个 (Key,Mask,Variant,Version) 签名全部互不相同。
- **THierarchicalASEModelSkeletonMask 3 个被用**：TOP **#108520**（153 个 gfx）、BOTTOM **#108522**（150）、全身 **#112363**（6）。（153/150 包含孤儿动画树的引用；只算 holder 用到的 273 个 gfx 则是 134/133/6。）
- **TGfxDescriptorAnimation** 309 个中 273 个 holder 用；共享分布见上；改任何一个共享 gfx 的字段都会大范围生效。

## 3. 声明属性逐条 + 值对象

### 3.1 `ResourceAnimations`（MapList；1,149/1,149）

**含义**：动画状态 → 动画片段描述符的 MapList。**键**是 TableString 状态代码：`t_<state>` = TOP（上半身）、`b_<state>` = BOTTOM（下半身）；**值**是 ObjectReference→`TGfxDescriptorAnimation`（不是 holder、不是网格、不是 List 的下标）。

**典型值**：

| 样本 holder | 键 | → gfx | FileName | FastAccesKey (Key / Mask / Variant / Version) | Mask | PlayInLoop | ForceDuree |
|---|---|---|---|---|---:|---:|---:|
| #95221（62） | t_stand | #102977 | Fusilier_stand.Ase2NdfBin | STAND / TOP / 0 / 0 | #108520 | True | — |
| #95221 | b_stand | #102978 | Fusilier_stand.Ase2NdfBin | STAND / BOTTOM / 0 / 0 | #108522 | True | — |
| #95221 | t_course | #102937 | Fusilier_course.Ase2NdfBin | COURSE / TOP / 0 / 0 | #108520 | True | — |
| #95221 | t_tir | #102981 | Fusilier_tir.Ase2NdfBin | TIR / TOP / 0 / 0 | #108520 | 缺省 | — |
| #95221 | t_tir_secondaire | #102983 | Fusilier_grenade.Ase2NdfBin | TIR_SECONDAIRE / TOP / 0 / 0 | #108520 | 缺省 | — |
| #95221 | t_accroupi_vise | #102967 | Fusilier_stand_vise.Ase2NdfBin | ACCROUPI_VISE / TOP / 0 / 0 | #108520 | True | — |
| #95221 | b_accroupi_vise | #102968 | **Fusilier_accroupi.Ase2NdfBin** | ACCROUPI_VISE / BOTTOM / 0 / 0 | #108522 | True | — |
| #95222（110） | t_stand_vise_suppressed | #103001 | Fusilier_stand_vise.Ase2NdfBin | STAND_VISE_SUPPRESSED / TOP / 0 / 0 | #108520 | True | — |
| #95222 | t_tir_suppressed | #103013 | Fusilier_tir_accroupi.Ase2NdfBin | TIR_SUPPRESSED / TOP / 0 / 0 | #108520 | 缺省 | — |
| #95223（16） | t_stand_vise_special | #103109 | Fusilier_bazooka_vise.Ase2NdfBin | STAND_VISE_SPECIAL / TOP / 0 / 0 | #108520 | True | — |
| #95223 | t_tir_special | #103119 | Fusilier_bazooka_tir.Ase2NdfBin | TIR_SPECIAL / TOP / 0 / 0 | #108520 | 缺省 | — |
| #95223 | t_transition_to_special | #103121 | Fusilier_bazooka_transition1.Ase2NdfBin | TRANSITION_TO_SPECIAL / TOP / 0 / 0 | #108520 | 缺省 | **1.0** |
| #95223 | b_transition_from_special | #103124 | Fusilier_bazooka_transition2.Ase2NdfBin | TRANSITION_FROM_SPECIAL / BOTTOM / 0 / 0 | #108522 | 缺省 | **1.0** |
| #111301（2） | t_stand | #111976 | Driver_Stand.Ase2NdfBin | STAND / TOP / 0 / 0 | **#112363** | True | — |
| #111301 | b_stand | #111977 | Driver_Stand.Ase2NdfBin | STAND / BOTTOM / 0 / 0 | #112363 | True | — |
| #114363（80） | t_stand_vise_replace | #114368 | Fusilier_stand.Ase2NdfBin | STAND_VISE / TOP / 0 / **2** | #108520 | True | — |
| #114363 | t_stand_vise_special | #114430 | Fusilier_stand_vise.Ase2NdfBin | STAND_VISE_SPECIAL / TOP / 0 / 0 | #108520 | True | — |

**怎么改**：

1. **换已有片段（不碰 gfx 字段）**：只把克隆叶子的 MapList 某个 value 改指另一已有 `TGfxDescriptorAnimation`（如把 t_stand 指向 #102937 的 course 片段）。key、其它键、共享描述符都不动。**这是最安全的验证型改法**。
2. **改片段内容（FileName / PlayInLoop / ForceDuree / Mask / FastAccesKey）**：先 clone `TGfxDescriptorAnimation`，改克隆体，再把叶子 MapList 的值指向克隆体；如果要改 Key/Mask/Variant/Version，还要 clone `TGdcFastAccessKey`；要改权重就 clone `THierarchicalASEModelSkeletonMask`。**不要原地改**（共享范围见 §2.4、§7）。
3. **单单位隔离**：clone 单位→（或只 clone）Behaviour→Accessor→TMultiple→leaf→gfx 的整条链，再把克隆链挂回克隆单位。只 clone 叶 holder、却改共享 gfx，会波及所有引用该 gfx 的单位。
4. **新增/删除键**：数据层可做（MapList 是普通 pair 列表）；但引擎是否按这个键去查、是否允许缺失回退，未验证。不要随便造名字；想增状态先看 FastAccesKey 体系（Key/Mask/Variant/Version）并在测试通道验证。
5. **保持键/值编码一致**：`t_`↔`FastAccesKey.Mask=TOP`、`b_`↔`BOTTOM`；`n` 变体后缀（2/3）↔ `Variant=1/2`；`_replace` ↔ `Version=2`；`_special` 同时出现在键和 `Key` 字符串。不要把 `t_`/`b_` 改前缀，不要给已存在 key 补另一个大小写版本。

### 3.2 值对象 `TGfxDescriptorAnimation` 的 6 个字段（309 个；273 被 holder 用）

| 字段 | 类型 | 填充/分布 | 含义与典型值 |
|---|---|---:|---|
| `FastAccesKey` | ObjectReference→TGdcFastAccessKey | 309/309；254 distinct | 快速查找键；`Key` 89 种、`Mask`=TOP/BOTTOM、`Variant`/`Version`，见 §3.3 |
| `FileName` | TableStringFile | 309/309；**46 distinct** | 动画资源路径：`GameData:/Assets/3D/Units/Common/<name>.Ase2NdfBin`；43 个 `Fusilier_*` + `Driver_Stand` + `Pilot_Stand` + `Tireur_Debout`；全部 `.Ase2NdfBin`。社区工具书：*Animation binding (`FileName`) selects the clip asset for that entry.* |
| `Mask` | ObjectReference→THierarchicalASEModelSkeletonMask | 309/309；3 distinct | 上半身 #108520（153）、下半身 #108522（150）、全身 #112363（6）；见 §3.4 |
| `UsefulnessMask` | UInt32 | 309/309；**全 = 81920**（0x14000） | 资源用途位；位义未解；原样抄，不要改 |
| `PlayInLoop` | Bool | 177/309 写了 `True`；132 缺省（=false） | holder 用到的 273 个：168 True / 105 缺省。只有写了 True 才循环；普通 `tir/hit/recharge/mort_*` 与 `_special` 过渡都是缺省/不循环 |
| `ForceDuree` | Float32 | 8/309，**全 1.0** | 只出现在 8 个 special transition（G2：t/b × to/from =4；G4 同 4 个）。单位“秒”未确认。其余 301 个缺省 |

- 309 个全部可达：**273** 个在 holder 用到；**36** 个只被 `TDepictionAnimationTreeNode` 引用；**2** 个（special 组）两边都用。309 个 FileName 的 46 个文件里，20 个也被孤儿动画树用到，46 个都至少被 holder 用到。
- 46 条路径不在 mesh_all/skeleton 包里（旧调查；`HANDOVER.md` §9.2.34），但引擎“引用存在却找不到也不崩”。它们与 `pc/animation/pack/gfxdescriptor_common.apk` 的 46 个步兵 `.baf` 数量一致、家族名相近（旧调查称 46 个，但其子项 43 fusilier + driver 3 + pilot 1 + tireur 1 相加为 48，自相矛盾，且没有逐条清单；本 NDF 是 43 个 `Fusilier_*` + Driver_Stand/Pilot_Stand/Tireur_Debout，basename 一一对应未证）。**NDF 字符串却是 `.Ase2NdfBin`**，映射机制未在 NDF 里找到（见 §8）。

### 3.3 `TGdcFastAccessKey`（254 个；309 次引用）

| 字段 | 类型 | 分布 | 含义/典型 |
|---|---|---:|---|
| `Key` | TableString | 254/254；89 种 | 如 STAND、COURSE、TIR_SECONDAIRE、ACCROUPI_VISE…；与地图键 stem 的关系见下 |
| `Mask` | TableString | 254/254；TOP 127 / BOTTOM 127 | 对应地图键的 `t_`/`b_`；70598/70598 一致 |
| `Variant` | Int32 | 仅 12 个：1×6、2×6 | 对应 `course2/3`、`deroute2/3`、`tir_secondaire2/3`（3 stem × 2 mask × Variant 1/2） |
| `Version` | Int32 | 仅 64 个：全 = 2 | 只出现在 64 个 `_replace` 键（G4 #114363 的 gfx）；其余缺省 0 |

- 254 个 `(Key,Mask,Variant,Version)` 组合**无重复**；被 309 个 gfx 引用：235×1、15×2、2×4、1×19、1×17。
- 最高的 2 个（#114534 `KEY/TOP` ×19、#114535 `KEY/BOTTOM` ×17）是 **`Key="KEY"` 的占位对象**，只给 `TDepictionAnimationTreeNode` 独用的 36 个 gfx，与步兵状态表无关。
- **键与 FK 对照**：70,598/70,598 条 `t_`→TOP、`b_`→BOTTOM；按字面 `stem == upper(Key)` 的有 70,522 条；例外 76 条 = 12 条变体后缀（Variant=1/2）+ 64 条 `_replace`（Version=2，仅 #114363）。
- 与其它对象共享：`#108562` STAND/TOP、`#108563` STAND/BOTTOM 各被 4 个 gfx（Fusilier/Driver/Tireur/Pilot）引；改它们要 clone；普通单用者 235 个也不是不可能共享到别的 gfx。

### 3.4 `THierarchicalASEModelSkeletonMask`（全库 6 个，3 个被 gfx 用）

| mask | 谁用 | Weights 摘要 | MaskUnionCode | AnimationSlot | DefaultWeight |
|---|---|---|---:|---:|---:|
| **#108520 TOP** | t_ 侧；153 个 gfx（holder 用 134） | 31 对：`Bip01`=0、Pelvis/Spine/Spine1/Neck/Head/Clavicle/UpperArm/Forearm/Hand/Fingers…=1、`Bip01 Xtra01`=0.5、`Arme_1/2`=1、`FX_Tir_01/02`=1（腿骨不在）；无 DefaultWeight | **65280 = 0xFF00** | **1** | 缺省 |
| **#108522 BOTTOM** | b_ 侧；150 个 gfx（holder 用 133） | 14 对：`Bip01`=1、Pelvis/Spine/Spine1=0、Xtra01=0.5、Footsteps=1、L/R Thigh/Calf/Foot/Toe0=1（上半身不在） | **255 = 0x00FF** | 缺省 | 缺省 |
| **#112363 全身** | 乘员 Driver/Pilot/Tireur 的 t_ 和 b_ 都用它；6 个 gfx | 无 Weights | **65535 = 0xFFFF** | 缺省 | **1.0** |
| #114614 / #114615 / #114616 | **0 入边** | #114614 有 40 对全 1 的 Weights；#114615/#114616 无 Weights | 65535 | 缺省 | #114615/16=1.0 |

- **上/下半身分层的证据**：`t_`/`b_` 与 FastAccesKey.Mask 完全一致，TOP 的 mask 权重只覆盖上半身、BOTTOM 只覆盖腿和脚。全库只有 **5 对** t_/b_ 的 FileName 不同：`accroupi_vise` 及其 `_suppressed/_pinned/_cowering`（t→`Fusilier_stand_vise`, b→`Fusilier_accroupi`），`course_vise_special`（t→`Fusilier_bazooka_vise`, b→`Fusilier_course_vise`）。其余 61 对同一文件、靠两个 mask 分上下半身。
- 这些 `MaskUnionCode` 位（0xFF00 / 0x00FF / 0xFFFF）和 `AnimationSlot=1` 的精确混合算法没有源码/文档确认；见 §8。

## 4. 典型样本链（完整全值路径）

### 4.1 步兵班 CHI_85_Riflemen（Behaviour 侧，3 叶）

```text
Unit_CHI_85_Riflemen #18880
 → Modules['GroupeCombat'] = TModuleSelector #22496
 → Default = TGroupeCombatModuleDescriptor #35973
 → BehaviourDescriptor = TUniteBehaviourDescriptor #48544
 → AnimationFastAccessor = TUnite_Gdc_AnimationFastAccessor #61446
 → ResourceAnimationHolder = TMultipleResourceAnimationMapHolder #82687
 → ResourceAnimationsList = [NULL, #95221, #95222, #95223]
```

- #95221（62 键）`t_stand`→#102977 `Fusilier_stand`；#95222（110 键）`t_stand_vise_suppressed`→#103001；#95223（16 键）`t_stand_vise_special`→#103109 `Fusilier_bazooka_vise`。
- 该 `BehaviourDescriptor` 的 `AnimationFastAccessor` 是 372 个不同 accessor 之一（不共享）。

### 4.2 同一单位的 cosmetic 侧（共享 operator，2/3 叶）

```text
Unit #18880 → GC #35973 → GfxWeaponModels = TWeaponModelHolder #48545
 ├ GfxWeaponModel: carrier #61447 → TDepictionTemplate #82688 → Operators[#94255]
 │    → AnimationFastAccessor #103129 → ResourceAnimationHolder #108710
 │    → ResourceAnimationsList [NULL, #111227(62), #111228(110), NULL]
 └ GfxSecondaryWeaponModel: carrier #61448 → TDepictionTemplate #82689 → Operators[#94263]
      → AnimationFastAccessor #103138 → ResourceAnimationHolder #108717
      → ResourceAnimationsList [NULL, #111240(62), #111241(110), #111242(16)]
```

- 这两个 operator 是**全库 2 个共享 cosmetic operator**：分别被 372 / 370 个 `TDepictionTemplate` 引用；改它们要 clone 整条链（或至少 clone operator/accessor/multiple/leaf）。
- #108710 只有 2 叶（没有 16 键 special 叶），#108717 有 3 叶。原因未明（见 §8）。

### 4.3 乘员 2 键叶（G3）

```text
TDepictionTemplate #81681 → Operators[#94634] → accessor #103331
 → TMultiple #108768 → TResourceAnimationMapHolder #111301
 → {t_stand→#111976 Driver_Stand / STAND-TOP / Mask #112363 / PlayInLoop=True,
    b_stand→#111977 Driver_Stand / STAND-BOTTOM / Mask #112363 / PlayInLoop=True}
```

- #94634 被一个 TSubDepiction 模板（#81681，父 TSubDepiction #59727/#68684 等）引用；其祖先单位 23 个（同类 22 个可用的乘员 operator 合计 962 个单位）。
- 25 个乘员叶内容：Driver_Stand ×17、Tireur_Debout ×7、Pilot_Stand ×1；其中 22 个可达单位，3 个晚出叶（#114623/#114629/#114635）不可达。
- 语义：Driver/Pilot/Tireur 只有 `stand` 一个状态，用 `#112363` 全身 mask（0xFFFF、DefaultWeight=1.0）同时填 TOP/BOTTOM。

### 4.4 未接线的 80 键 `_replace` 组（G4，#114362）

```text
TMultipleResourceAnimationMapHolder #114362（无 accessor）
 → [#114363(80), #114364(62), #114365(110), NULL]
#114363: 64 个 *_replace（FastAccesKey.Version=2） + 8 个 *_special（Version=0）
         例：t_stand_vise_replace→#114368 Fusilier_stand（FK STAND_VISE / TOP / Version 2）
             t_tir_special→#114439 Fusilier_tir（FK TIR_SPECIAL / TOP；PlayInLoop=True）
```

- 全库 **唯一** 的 `_replace` 键和唯一 `Version=2` 都在 #114363；无 accessor、0 个单位可达。
- 不要把它当作可用模板；它的 special 甚至指向普通 `Fusilier_*`（非 bazooka），`tir_special` 还带 PlayInLoop。可能是旧版/备用动画组。

## 5. 相近类关系（别混淆）

| 类 | 对象数 | 字段 | 与 TResourceAnimationMapHolder 的关系 |
|---|---:|---|---|
| **TResourceAnimationMapHolder** | 1,149 | `ResourceAnimations` (MapList) | 本类；状态键→TGfxDescriptorAnimation 的叶子表 |
| `TMultipleResourceAnimationMapHolder` | 400 | `ResourceAnimationsList` (List) | 本类的直接容器；375 个 4 项 + 25 个 1 项；含 376 个 NULL 槽；#114362 未用 |
| `TUnite_Gdc_AnimationFastAccessor` | 399 | `ResourceAnimationHolder` (ObjectRef→TMultiple) | 每个 Behaviour/operator 的单一入口；所有 399 个各被引用 1 次 |
| `TUniteBehaviourDescriptor` | 372 | …46 字段，`AnimationFastAccessor` 是其一 | 372 个步兵班的程序化行为（372 单位）；每班 1 个唯一 accessor→multiple→3 叶 |
| `TCosmeticSkeletalAnimationOperatorDesc` | 27 | `OperatorId`, `DefaultAnimationKey`, `AnimationFastAccessor`, `Camera`, `Torso`(2 个) | 步兵武器/乘员外观的 operator；2 个共享(372/370 模板)+25 个单模板；27 个 accessor 各属于 1 个 operator |
| `TGfxDescriptorAnimation` | 309 | `FastAccesKey`, `FileName`, `Mask`, `UsefulnessMask`, `PlayInLoop`, `ForceDuree` | 本类值的类型（片段叶子）；273 个 holder 用、36 个只给树用、2 个共享 |
| `TGdcFastAccessKey` | 254 | `Key`, `Mask`, `Variant`, `Version` | gfx 的快速查找键；与地图键并行编码，254 个签名无重复 |
| `THierarchicalASEModelSkeletonMask` | 6 | `Weights`, `MaskUnionCode`, `AnimationSlot`, `DefaultWeight` | 上/下半身权重；3 个被用、3 个无入边 |
| `TDepictionAnimationTreeNode` | 39 | `IAStates`, `Animations`, `Childs` | **另一条、数据上孤立的动画状态树**（root #114509 无入边）；30 节点有 Animations（49 引用→38 gfx，36 个 holder 不用），20 个文件名。与本类 ResourceAnimations 链无关，别去改它 |
| `TMultipleResourceAnimationMapHolder` 的 NULL | — | — | 空引用是 `(0xFFFFFFFF,0xFFFFFFFF)`；不是丢失对象 |

## 6. 怎么用 / 怎么改（建议工作流）

> 以下基于数据关系 + 原版克隆原则；**没有一条经过游戏实测**，实验见 §9。

1. **定位**：从单位页钻 `Modules['GroupeCombat']` → `BehaviourDescriptor` → `AnimationFastAccessor` → `ResourceAnimationHolder` → `ResourceAnimationsList`，或从外观 `GfxWeaponModels` → template `Operators` → 同一条链。
2. **看键**：进到叶子 `TResourceAnimationMapHolder`，按 key 找 `TGfxDescriptorAnimation`；不要只看 `FileName`——同一个文件可由多个 key 以不同 FastAccesKey / mask 复用（如 `tir_secondaire` 是手雷）。`t_`/`b_` 成对看（上半身/下半身）。
3. **改单个单位的一个状态**：克隆目标单位（或克隆 Behaviour→accessor→multiple→leaf 链），只改克隆 leaf 的 `ResourceAnimations` 中目标 key 的 value（优先换到另一个已有 gfx，不用 clone gfx）；若必须改 gfx 自身字段（FileName/PlayInLoop/ForceDuree/Mask/FastAccesKey），先 clone gfx 及它引用的 key/mask，再让 leaf 指过去。**不要原地改共享 gfx**。
4. **改整个单位的所有动画**：clone 单位的 `GfxWeaponModel/GfxSecondaryWeaponModel` 两条 cosmetic 链（它们走共享 operator #94255/#94263）或者 clone Behaviour 侧的 3 个叶 holder；两边是不同入口，改一边不会同步另一边。
5. **改乘员（Driver/Tireur/Pilot）**：定位 25 个乘员 operator 的 2 键叶（`t_stand/b_stand`，mask #112363 全身），它们的 TSubDepiction 模板被 962 个单位共享 → 必须先 clone TDepictionTemplate/SubDepiction→operator→accessor→multiple→leaf→gfx 整链。
6. **改片段选择**：保留 map key；只把 `FileName` 换为 46 个原版已有文件之一（保持大小写与 `GameData:/Assets/3D/Units/Common/...Ase2NdfBin` 形式），不要把 `.Ase2NdfBin` 改成 `.baf` 或网格路径。新文件路径能否加载未验证。
7. **不要动**：376 个 NULL 槽、未接线的 #114362/#114623/#114629/#114635、`UsefulnessMask=81920`、共享 mask/weights（除非 clone）、`TDepictionAnimationTreeNode`。任何「新增键 / 重排 list / 改 Version/Variant」都先走实验。

## 7. 坑（改前必读）

1. **1,149 个对象 ≠ 1,149 种动画**：完整内容只有 7 种；G0/G1/G2 的 375/375/373 份是独立对象的同值副本；G3 3 种；G4 1 种。以为「clone 了 leaf 就自由了」是错的——value 指向的 gfx 仍共享。
2. **共享边界在 gfx / FastAccesKey / Mask**：holder 入度全 1，但 172 个 gfx 各被 375 个 holder 引用（91.4% 条）；#102977（t_stand）改 FileName 会改 375 个 holder / 整批步兵；#108562（STAND/TOP）4 个 gfx 共用；#108520 Mask 153 个 gfx 共用。
3. **共享入口**：2 个 cosmetic operator #94255/#94263 被 372/370 个模板共用；25 个乘员 operator 被 962 个单位可达。不要原地改它们后面的 multiple/leaf。
4. **NULL 是哨兵不是损坏**：376 个 `(4294967295,4294967295)`；375 个 4-list 里只有 #114362 的 index0 不是 NULL。不要补/删/重排。
5. **未接线**：#114362+G4（80 键、Version=2）0 个 accessor、0 个单位；3 个晚出乘员链 #114623/#114629/#114635 也 0 个单位。不要当模板。
6. **别用字面“纠正”**：`t_tir_secondaire`→Fusilier_grenade、`tir_suppressed`→Fusilier_tir_accroupi、`tir_cowering`→Fusilier_tir_allonge、`course_cowering`→Fusilier_deroute、`stand_suppressed/stunned`→Fusilier_stand_pinned 都是 375 份完全一致的原版设计。
7. **上下半身故意不同文件**：只有 5 对（accroupi_vise ×4 种状态 + course_vise_special）；其余 61 对同文件用 mask 分上下半身。别“统一文件”。
8. **键与 FK 需同步**：t↔TOP、b↔BOTTOM；76 条例外=12 变体后缀（Variant）+64 `_replace`（Version=2）；键是 TableString 状态码，不是本地化 key。
9. **PlayInLoop 缺席=false**：要关循环就不写/删掉，别假设显式 False 有效；ForceDuree 只有 8 个 special transition（1.0），别给普通状态加。
10. **FileName 是 `.Ase2NdfBin` 逻辑动画路径**（46 条=43 Fusilier+3 crew），不是网格、不是 `.baf`；46 条在 mesh/skeleton 包里不存在；`.baf` 数量 46、家族名相近，但逐条 basename 对应未在 NDF/旧清单中证实；不要去 mesh_all 里找。
11. **UsefulnessMask 全 81920**；位义未知；不要当 LOD/权重。
12. **TDepictionAnimationTreeNode 是另一条孤立树**（39 节点，root 无入边；36 个 gfx 本类不用），改它不会影响步兵 ResourceAnimations。
13. **T-34 / 载具没有这条链**（#19914 BFS 295 个对象、0 个动画类）；不要以为是坏了：车辆骨骼是程序化驱动。

## 8. 未知项 / open questions

1. **运行时主键**：引擎是查 MapList 的字符串 key（t_stand…）还是用 gfx 里的 `FastAccesKey`（Key/Mask/Variant/Version）建表？数据上二者 70,598 条完全一致。需要 T-RAMH-01/07 或反汇编。
2. **TMultiple 槽位语义**：步兵 = [NULL,62,110,16]、#108710 = [NULL,62,110,NULL]、#114362 = [80,62,110,NULL]、乘员 = [2]；是 4 个固定槽（默认/压制/特殊/替换）还是仅一个引用集合？NULL 必要吗？删/移会怎样？
3. **Mask 语义**：0xFF00/0x00FF/0xFFFF 与 AnimationSlot=1、DefaultWeight 的精确混合/归一化；3 个无引用 mask 的用途。
4. **UsefulnessMask=81920（0x14000）** 位义；为什么全部相同。
5. **Version=2 / `_replace`**：是否备用/替换动画；为何只在一个未接线叶组；为何 special 又指回普通 Fusilier 文件且 TIR_SPECIAL 循环。
6. **为什么 375 份内容相同的 holder 要逐单位复制**（能否共享 leaf）？原版没共享 leaf，是否有必要/是否只是生成器产物。
7. **#108710 只有 2 叶（少 16 键 special）**，而 #108717 有 3 叶：设计还是遗漏？主武器模板是否因此没有 bazooka special 动画？
8. **3 个晚出乘员链**（#114619/114625/114631 → TSubDepiction 114618/114624/114630）无单位可达；新 DLC/被裁内容/待接模板？
9. **FileName `.Ase2NdfBin` → `.baf` 的解析**：数量同为 46、家族名相近，但旧调查子项相加为 48 且无逐条清单，basename 一一对应未证；NDF 是 Ase2NdfBin，包内 .baf 在 `pc/animation/pack/gfxdescriptor_common.apk`；不在 mesh/skeleton 包中但引用不崩。如何对应/改名/是否旧路径残留？
10. **ForceDuree 单位**（秒？）与来源；缺省时长从哪里来？
11. **TDepictionAnimationTreeNode 是否废弃**（root #114509 无入边）或由运行时按名字/哈希加载（静态看不到）？
12. **键名/文件复用规则**：例如 course_cowering→deroute 是复用设计还是历史复制错误？未找到官方/社区说明。
13. **TCosmetic… 的 `DefaultAnimationKey='STAND'`、`OperatorId='biped'`、`Torso`（仅 2 个共享 operator 有）** 与 ResourceAnimations 里 `t_stand/b_stand` 的运行时交互。

## 9. 实验规格（status 全为 not_run；由 lead 统一测试通道执行）

| # | 实验 | 做法 / 预期 |
|---|---|---|
| **T-RAMH-01** | 单单位状态换片 | clone Unit_CHI_85_Riflemen 的链 Behaviour→#61446→multiple #82687→叶 #95221；只把克隆叶的 `t_stand` value 从 #102977 换成 #102937（course 上半身），替换原槽。预期只有该班站立上半身变跑，b_stand 不变；其它 374 个不变。没变化→可能引擎只认 FastAccesKey。 |
| **T-RAMH-02** | 共享爆炸半径 | 副本里只改 #102977（t_stand TOP，被 375 holder 用）的 FileName→Fusilier_stand_pinned / course，不动 holder。预期多个步兵单位站立的 t_ 一起变；证明共享。 |
| **T-RAMH-03** | t_/b_ 分层 | 克隆 #95221：把 t_accroupi_vise 的 #102967→ 改指 #102968（b_accroupi_vise，Fusilier_accroupi），或把克隆 gfx 的 Mask 改 #108522；另一组改 #108520 AnimationSlot 1→0。预期上半身或从 stand_vise 变 accroupi，或 TOP 失效；验证 mask/AnimationSlot 语义。 |
| **T-RAMH-04** | PlayInLoop / ForceDuree | 删 #111976（Driver_Stand）的 PlayInLoop；另克隆 #103121（bazooka_transition1，ForceDuree=1.0）改 0.2。预期 Driver 不再循环、过渡变 0.2s（若秒）；无变化说明缺省不是 false/仅预览。 |
| **T-RAMH-05** | 未接线 _replace 组 | clone accessor/multiple，把 [G4(80),G0,G1,NULL] 接给一个步兵单位（或用 #114362 的克隆）；看压缩/普通状态是否优先用 Version=2。高风险；只做诊断。 |
| **T-RAMH-06** | NULL 槽/顺序 | 克隆 #82687，删 index0 NULL（变 3 项）或重排 [62,110,16,NULL]，接回克隆 accessor。预期按集合遍历则不影响；按固定索引则错位/崩。 |
| **T-RAMH-07** | MapList 键 vs FastAccesKey | 克隆 #95221：① 只把 t_stand 改 t_foo（gfx 仍 STAND）；② 只把克隆 #102977 的 FastAccesKey 换成 COURSE（key 仍 t_stand）。观察站立；判断哪套是运行时主键。 |

## 10. 来源与检索记录

- `data/ndf/everything.ndfbin` + `core/ndf_explore.py`：本轮只读重算（1149 实例全量 MapList、全库 ObjectReference 入/出边、单位 BFS、TGfxDescriptorAnimation/TGdcFastAccessKey/Mask 全量分布、T-34 #19914 检查）。
- `data/reports/schema_reference.json`（TResourceAnimationMapHolder / TMultipleResourceAnimationMapHolder / TUnite_Gdc_AnimationFastAccessor / TGfxDescriptorAnimation / TGdcFastAccessKey / THierarchicalASEModelSkeletonMask / TDepictionAnimationTreeNode）。
- `docs/modules/DEEP_PLAN.md` §2（档案格式）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（MapList/ObjectReference/TableString）；`docs/UNIT_SCHEMA.md`（1,149/1；400；399；309/6；27/5 等行）；`docs/UNIT_AUTHORING_GUIDE.md` §3.7/§4.5（步兵链、克隆原则）。
- `docs/modules/deep/TGroupeCombatModuleDescriptor.json` / `.md`：372 个步兵班 `BehaviourDescriptor.AnimationFastAccessor` 与 27 个 cosmetic operator 的上游描述；**本轮订正**：399 个 accessor 是 372 behaviour + 27 operator 各 1 个（1:1），2 个共享的是 operator 对象而非 accessor。
- `docs/modules/03-visual.md`（旧浅层底稿，没有覆盖本类；仅 Operators 2606/14168 一行）；`docs/SKELETON_SKINNING.md` §9、`docs/MODEL_FORMAT_REFERENCE.md` §5–6（.baf 与步兵骨骼，46 个动画背景）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` §Animation（L37–41）：*Animation binding (`FileName`) selects the clip asset for that entry.*
- 社区：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L267/L274（27 个 `TCosmeticSkeletalAnimationOperatorDesc`；`TResourceAnimationMapHolder`（1,149）以键值挂载 `t_course/b_course/...` 剪辑）。
- 旧调查：`archive/shelved/docs/archive/research/ANIMATION_STATUS.md` §12（L603–621 的 NDF 接线状态键）与 §1（46 个 .baf：43 fusilier + driver/pilot/tireur）；`archive/shelved/docs/archive/handover/HANDOVER.md` §9.2.34（46 条 NDF 步兵动画路径不在 mesh/skeleton 包中）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L5953–5958 / L6032–6033 / L7910–7911 / L15353：引擎 RTTI 有 TResourceAnimationMapHolder、`evector<refptr<TResourceAnimationMapHolder>>`、TMultipleResourceAnimationMapHolder、TUnite_Gdc_AnimationFastAccessor、TGdcFastAccessKey、THierarchicalASEModelSkeletonMask。
- `archive/shelved/bigmek_data/schema/editor_property_map.json`、`component_audit.json`（相关动画类 `units_using=1122`；counts 对照）；`archive/research/WRG-Patcher-src/src/ndf/classification/GraphEquivalence.h` L80–83（三个 holder 类的旁证）。
- `web_search` 2026-12-21：`"TResourceAnimationMapHolder"`、`"TUnite_Gdc_AnimationFastAccessor"`、`"TMultipleResourceAnimationMapHolder"`、`"TGfxDescriptorAnimation"`、`"TGdcFastAccessKey"`、`"t_course b_course wargame"` → 无针对本类的社区文档命中；只出现 TK3600 Wargame Red Dragon modding wiki 的搜索摘要（无本类条目）及无关结果；对该 wiki 的 web_fetch 超时。
