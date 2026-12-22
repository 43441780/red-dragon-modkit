# TGfxDescriptorAnimation · 图形描述符动画（GDC 步兵动画片段描述符）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-gfxanim` · 状态 **needs_test** · 置信度 **确定**
> （类结构、309 个实例、6 个声明属性、全量引用/共享/可达性、键与字段一致性均为本轮只读重算；运行时查找算法、`ForceDuree` 单位与 Mask 混合公式是推断，见 §9）
> 机器可读版：[`data/modules/deep/TGfxDescriptorAnimation.json`](../../../data/modules/deep/TGfxDescriptorAnimation.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 条 ObjectReference）+ `data/reports/schema_reference.json` + 只读 APK 核验。未启动游戏、未改 NDF。

## 0. 一句话

**步兵/乘员 GDC 动画链最底层的“片段描述符”**：309 个对象，每个只有 6 个字段（`FileName`、`FastAccesKey`、`Mask`、`UsefulnessMask`、`PlayInLoop`、`ForceDuree`），把一个动画状态绑定到一条步兵剪辑名、一套骨骼 Mask、一个快速查找键以及循环/强制时长。它们是 `TResourceAnimationMapHolder.ResourceAnimations`（`t_`/`b_` 状态键 → gfx 的 MapList）的值（70,598 条、273 个 gfx）；另外 36 个只被**未接线**的 `TDepictionAnimationTreeNode` 用、2 个两边共用。单位可达 194/309 个 gfx、1,122/2,204 个单位；**T-34 等载具完全不用**。

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | 6 字段的纯数据叶子；无 `ClassNameForDebug`/`_ShortDatabaseName`，无名、无逻辑字段 |
| 谁引用它 | 只有 `TResourceAnimationMapHolder.ResourceAnimations`（70,598 条 / 1,149 holder）与 `TDepictionAnimationTreeNode.Animations`（49 条 / 30 节点）；无第三类 |
| 它引用谁 | `FastAccesKey` → `TGdcFastAccessKey`（309→254 个）；`Mask` → `THierarchicalASEModelSkeletonMask`（309→3 个）；`FileName` 是字符串路径（46 个 `.Ase2NdfBin` → APK 内 46 个 `.baf`） |
| 共享 | 172 个 gfx 各被 375 个 holder 用（64,500/70,598 = 91.4%）；15 个 ×373；#103112 ×374；其余见 §6 |
| 单位可达 | **194/309** gfx（G0–G3），**1,122/2,204** 个单位；115 个 gfx 不可达 = 36 tree-only + 79 orphan |
| T-34 | Unit_T34_85M #19914 的 295 个可达对象里，本类及整条动画链均 **0** |
| 最大坑 | gfx 是“值级大共享”；改 `#102977` 的任一字段会波及 372 个单位。**改前必 clone**（§7、§8） |

## 1. 对象图里的位置

```text
Unit_CHI_85_Riflemen #18880
 └ Modules['GroupeCombat'] → TModuleSelector #22496 → TGroupeCombatModuleDescriptor #35973
      └ BehaviourDescriptor #48544  (TUniteBehaviourDescriptor)
           └ AnimationFastAccessor #61446 → TUnite_Gdc_AnimationFastAccessor
                └ ResourceAnimationHolder #82687 (TMultipleResourceAnimationMapHolder)
                     └ ResourceAnimationsList = [NULL, #95221(62键), #95222(110键), #95223(16键)]
                          └ TResourceAnimationMapHolder.ResourceAnimations (MapList)
                               t_stand → #102977  ← 本类的一个实例
                               b_stand → #102978
                                   ├ FileName         "GameData:/Assets/3D/Units/Common/Fusilier_stand.Ase2NdfBin"
                                   ├ FastAccesKey     → #108562 TGdcFastAccessKey (Key=STAND, Mask=TOP)
                                   ├ Mask             → #108520 THierarchicalASEModelSkeletonMask (上半身)
                                   ├ UsefulnessMask   = 81920  (0x14000)
                                   ├ PlayInLoop       = True
                                   └ ForceDuree       缺省
```

- **另一入口（外观 operator，同一种值）**：`Unit → … → GfxWeaponModel` / `GfxSecondaryWeaponModel` → `TDepictionTemplate.Operators` → `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor` → 同一个 accessor/multiple/leaf 链 → 本类。2 个共享 operator（#94255/#94263）的 multiple 是 #108710 [NULL,62,110,NULL] 与 #108717 [NULL,62,110,16]。
- **乘员（G3）**：`TDepictionTemplate → TSubDepiction → operator → accessor → multiple → leaf #111301 → t_stand/b_stand → #111976/#111977`（Driver_Stand，#112363 全身 mask，PlayInLoop=True）。
- **未接线的 tree（只用 36 个 KEY gfx + 2 个 STAND gfx）**：`TDepictionAnimationTreeNode #114509`（无外部入边）→ Childs → Animations → gfx。整个树 0 单位可达。
- **T-34**：Unit_T34_85M #19914 的 295 个可达对象中，`TGfxDescriptorAnimation`、`TGdcFastAccessKey`、`THierarchicalASEModelSkeletonMask`、`TResourceAnimationMapHolder`、`TMultipleResourceAnimationMapHolder`、`TUnite_Gdc_AnimationFastAccessor`、`TDepictionAnimationTreeNode` 全为 0；T-34B #19913、T-34_85M1 #19915 同。

## 2. 全库数据画像

### 2.1 类声明与 309 个实例

`data/reports/schema_reference.json` 的 `TGfxDescriptorAnimation`：`objects=309`，6 个 prop 与本轮从 `data/ndf/everything.ndfbin` 重算逐条一致。类索引 229；声明属性 id 1398–1403；**无 `ClassNameForDebug`、无 `_ShortDatabaseName`**。id 范围 **102937–114585（不连续，共 309）**。

| 属性 | 类型（schema_reference） | 填充 | 分布 / 典型值 |
|---|---|---|---:|---|
| `UsefulnessMask` | `UInt32` | 309/309 | **全 = 81920**（0x14000） |
| `FileName` | `TableStringFile` | 309/309 | 46 个 distinct `.Ase2NdfBin` 路径 |
| `PlayInLoop` | `Bool` | 177/309（57.3%） | 177 个 `True`；132 个缺省；**无显式 False** |
| `Mask` | `ObjectReference` | 309/309 | 3 个 distinct → `THierarchicalASEModelSkeletonMask` |
| `FastAccesKey` | `ObjectReference` | 309/309 | 254 个 distinct → `TGdcFastAccessKey` |
| `ForceDuree` | `Float32` | 8/309（2.6%） | **全 = 1.0** |

- 实例属性数：**4 个字段 ×124**（既无 PlayInLoop 也无 ForceDuree）、**5 个字段 ×185**（177 PlayInLoop + 8 ForceDuree，二者**没有实例同时出现**）。
- 值的原始类型：UsefulnessMask=UInt32、FileName=TableStringFile、Mask/FastAccesKey=ObjectReference、PlayInLoop=Bool、ForceDuree=Float32。
- 309 个实例**全部至少有一条入边**（最小 1，无完全孤立对象）；“不可达”指从单位 BFS 不到，而非没人引用（见 §3.3）。

### 2.2 309 个 gfx = 6 组（不重不漏）

| 组 | gfx id | 数 | holder 引用数 | 单位可达 | 内容 |
|---|---|---:|---|---:|---|
| **G0 base** | 102937–102998 | 62 | 375 个/个 | 372 单位/个 | 基础姿态：stand/course/accroupi/deroute/tir/hit/mort/grenade/… |
| **G1 condition** | 102999–103108 | 110 | 375 个/个 | 372 单位/个 | `_suppressed`/`_pinned`/`_cowering`/`_stunned` 等压制/姿态变体 |
| **G2 special** | 103109–103124 | 16 | 15 个×373 + #103112×374 | 372 单位/个 | 反坦克火箭（bazooka）8 个状态的 `_special`（含 4 个 transition） |
| **G3 crew** | 111976, 111977（Driver）；112042, 112043（Tireur）；112160, 112161（Pilot） | 6 | Driver 2×17、Tireur 2×7、Pilot 2×1 | Driver 511 / Tireur 9 / Pilot 506 | 3 个乘员的 `t_stand`/`b_stand`；Mask 全是全身 #112363 |
| **G4 orphan** | 114366–114444 | 79 | 1 个/个（全在 #114363） | 0 | 114366–114429 = 64 个 `_replace`（全 Version=2）；114430–114444 = 15 个 `_special` |
| **tree-only** | 114517,114518,114521,114522,114530–114533,114540,114542–114549,114552–114558,114564,114569–114572,114575–114577,114582–114585 | 36 | 0 | 0 | 全 `Key=KEY`（19 TOP/17 BOTTOM）；27 不循环/9 循环；只被 tree 引用 |
| **合计** |  | **309** | 70,598 条 | 194 个 gfx |  |

- 375 个 holder 的构成：**372 个 Behaviour 叶 + 2 个共享 cosmetic operator 叶 + 1 个未接线 multiple #114362 的叶**（G0 的 #114364、G1 的 #114365）。
- G2 的 373 = 372 Behaviour + 1 共享 operator 叶（#108717 的 16 键叶）；#103112 多出的 1 次来自 #114363 的 `b_course_vise_special`（374）。
- G4 的 80 键孤叶 #114363 里除了 79 个新 gfx，还复用了 #103112（`b_course_vise_special`）→ 80 条；该叶挂在无 accessor 的 multiple #114362 上。

### 2.3 全量引用 / 入边 / 可达性

| 事实 | 数字 |
|---|---:|
| 全库 ObjectReference 边（递归 List/MapList/Map） | 385,763 |
| **指向本类的入边** | **70,647 条 / 1,179 个源对象** |
| — `TResourceAnimationMapHolder.ResourceAnimations` | 70,598 条 / 1,149 个 holder（占 99.93%） |
| — `TDepictionAnimationTreeNode.Animations` | 49 条 / 30 个节点 |
| 其它类/字段的入边 | 0 |
| distinct 目标 | 309/309（0 个落空） |
| 被 holder 用 / 被 tree 用 / 只 tree / 两边都用 | 273 / 38 / 36 / 2（#102977、#102978；tree 节点 #114513） |
| 本类出边 | 618 = FastAccesKey 309 + Mask 309（无其它 ObjectReference） |
| 单位可达 gfx | 194/309：188×372 单位、2×9（Tireur）、2×506（Pilot）、2×511（Driver） |
| 有本类动画的单位 | **1,122 / 2,204** |
| 不可达 gfx | 115 = 36 tree-only + 79 G4 |
| 不可达 holder / multiple / accessor | 6（114363/4/5、114623/114629/114635）/ 4（114362、114622/8/34）/ 3（114621/7/33） |
| 可达 key / mask / tree 节点 | 188/254、3/6、0/39 |

- **入边只有两个字段**：`TResourceAnimationMapHolder.ResourceAnimations`（MapList 值）与 `TDepictionAnimationTreeNode.Animations`（evector<refptr<…>>，RTTI L5546–5548）。全库没有第三种引用路径。
- **反查 key / mask**：254 个 `TGdcFastAccessKey` 的全部 309 条入边都只来自本类 `FastAccesKey`；6 个 `THierarchicalASEModelSkeletonMask` 的 309 条入边只来自本类 `Mask`（其中 3 个 mask 从未被用）。没有别的类拿它们做别的用途。

## 3. 六个声明属性逐条

### 3.1 `FastAccesKey` → `TGdcFastAccessKey`（309/309；254 distinct）

**含义**：快速访问键对象。字段名拼写就是 **`FastAccesKey`（一个 s）**，目标类名是 `TGdcFastAccessKey`（Access 两个 s）。指向的 key 对象有 4 个声明属性：

| key 字段 | 类型 | 填充/分布 | 读法 |
|---|---|---|---:|
| `Key` | `TableString` | 254/254；**89 种**（88 个真实状态名 + 1 个 `KEY` 占位） | 如 STAND、COURSE、TIR_SECONDAIRE、ACCROUPI_VISE、TRANSITION_TO_SPECIAL、KEY |
| `Mask` | `TableString` | 254/254；**TOP 127 / BOTTOM 127** | 上半身 / 下半身；与 MapList 的 `t_`/`b_` 前缀 70,598/70,598 一致 |
| `Variant` | `Int32` | 仅 12 个：1×6、2×6 | `course2/3`、`deroute2/3`、`tir_secondaire2/3`（3 stem × 2 mask × 2 值） |
| `Version` | `Int32` | 仅 64 个：全 = 2 | 只出现在 64 个 `_replace` 键的 gfx 上；其余缺省（按 0 读） |

- **254 个 key 对象全部被用**；按 gfx 引用次数：235×1、15×2、2×4、1×19、1×17。`#108562/#108563`（STAND/TOP、BOTTOM）各被 4 个 gfx 用（Fusilier + Driver + Tireur + Pilot）；`#114534/#114535`（KEY/TOP、BOTTOM）各 19/17，只配 36 个 tree-only gfx。254 个 `(Key,Mask,Variant,Version)` 四元组互不相同。
- **键编码（本轮硬校验，0 例外）**：70,598 条 holder 地图键全部可由 key 复现——`t_`→TOP、`b_`→BOTTOM；结尾数字 `2/3`→`Variant=1/2`；`_replace`→`Version=2`；其余 stem 转大写即 `Key`（`_special` 等后缀保留在 Key 字符串内）。例如 `t_course2`↔COURSE/TOP/Variant 1；`t_accroupi_vise_replace`↔ACCROUPI_VISE/TOP/Version 2；`t_stand_vise_special`↔STAND_VISE_SPECIAL/TOP。
- 典型样本：#102977 → #108562（STAND/TOP）；#103121 → #108706（TRANSITION_TO_SPECIAL/TOP）；#103112 → #108697（COURSE_VISE_SPECIAL/BOTTOM）；#114517 → #114534（KEY/TOP）。
- **运行时用哪一个键**：MapList 的 `t_stand` 与 FastAccesKey 四元组数据上完全平行，静态不能判定主查找是哪个。见 §9 与 T-GFXA-05。

### 3.2 `FileName`（TableStringFile；46 distinct）

**含义**：逻辑动画 clip 文件名。`GameData:/Assets/3D/Units/Common/<name>.Ase2NdfBin`（3 个乘员在 `Common/Driver/`）。**实际资源不是 `.Ase2NdfBin` 网格，而是 `pc\animation\pack\gfxdescriptor_common.apk` 里的 46 个 `.baf`**——本轮把 APK 当 edat 容器列出、逐条读 header，46 个 NDF FileName 与 46 个 `.baf` 的小写 basename/子目录 **46/46 对应**（`.Ase2NdfBin`→`.baf`）。`mesh_all`/`skeleton_all` spk 中搜不到这些 clip 名。

| FileName（basename） | gfx 数 | | FileName（basename） | gfx 数 |
|---|---:|---|---|---:|
| Fusilier_accroupi | 24 | | Fusilier_course | 8 |
| Fusilier_stand_vise | 20 | | Fusilier_course_droite/gauche/arriere | 8 each |
| Fusilier_stand_pinned | 18 | | Fusilier_stand | 8 |
| Fusilier_deroute | 14 | | Fusilier_stand_cowering | 8 |
| Fusilier_grenade / hit / hit_dos / marche | 12 each | | Fusilier_tir | 6 |
| Fusilier_course_vise | 11 | | Fusilier_tir_accroupi | 5 |
| Fusilier_course_droite_vise / gauche_vise / arriere_vise | 10 each | | Fusilier_mort_balle / mort_balle_dos / mort_balle_violente / mort_explosion_dos | 4 each |
| Fusilier_recharge / hit_explosion / look_around | 10 each | | Driver_Stand / Tireur_Debout / Pilot_Stand | 2 each |
| Fusilier_bazooka_vise | 3 | | 其余 Fusilier_*（含 course2/3、deroute2/3、bazooka_*、stunned、tir_allonge 等） | 2–3 each |

- **46 = 43 个 `Fusilier_*` + `Driver_Stand` + `Tireur_Debout` + `Pilot_Stand`**（都在 `GameData:/Assets/3D/Units/Common/`；后 3 个在 `Common/Driver/`）。全部 309 条都是 `.Ase2NdfBin`（大小写一致）。
- APK 内 46 个 `.baf` 的 header（只读核验）：version 全 15；`n2` = 41（步兵）/37（乘员）根骨骼；`n1` 帧数 25–152；**f4 时长 0.8–5.033 秒**（fusilier_course 0.8、fusilier_stand 2.0、fusilier_stand_vise 2.0、Driver_Stand 2.5、bazooka_transition1/2 2.1、fusilier_marche 1.067、fusilier_accroupi 3.0）。**46/46 满足 `f4 = (n1−1)/30`**（25 帧→0.8 秒、91→3.0、64→2.1），即 30 fps 帧间隔 → 进一步支持 f4 是“时长（秒）”；此读法来自 header 规律，不是官方文档。
- 46 个文件全被 holder 用到；其中 20 个也被 tree 用到（tree-only gfx 的 FileName）。
- 社区工具书一句：*Animation binding (`FileName`) selects the clip asset for that entry*（`archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md`）。

### 3.3 `Mask` → `THierarchicalASEModelSkeletonMask`（309/309；3 distinct）

| mask | 角色 | 被多少 gfx 用 | Weights | MaskUnionCode | AnimationSlot | DefaultWeight |
|---|---|---:|---|---:|---:|---:|
| **#108520** | TOP 上半身 | **153** | 31 对：Pelvis/Spine/Spine1/Neck/Head/Clavicle/UpperArm/Forearm/Hand/Finger(s)/Arme_1/2/FX_Tir_01/02=1，Bip01=0，Xtra01=0.5；腿骨不在 | **65280 = 0xFF00** | **1** | 缺省 |
| **#108522** | BOTTOM 下半身 | **150** | 14 对：Bip01/Footsteps/Thigh/Calf/Foot/Toe0=1，Pelvis/Spine/Spine1=0，Xtra01=0.5；上半身不在 | **255 = 0x00FF** | 缺省 | 缺省 |
| **#112363** | 全身（仅乘员） | **6** | 无 Weights | **65535 = 0xFFFF** | 缺省 | **1.0** |
| #114614 / #114615 / #114616 | 无引用 | 0 | #114614 有 40 对全 1 权重；另两个无 Weights | 65535 | 缺省 | #114615/16 = 1.0 |

- **Mask ≠ KeyMask**：6 个乘员 gfx（Driver/Tireur/Pilot 的 `t_stand`/`b_stand`）的 `FastAccesKey.Mask` 分别是 TOP/BOTTOM，但 `Mask` 一律是全身 **#112363**。**不要按 KeyMask 推导 Mask**。其余 303 个 gfx：KeyMask=TOP 的都用 #108520、BOTTOM 的都用 #108522。
- 权重数据证明两套半身 mask 的分工：TOP 含骨盆→头、双臂、手指、武器挂点、枪口 FX；BOTTOM 含根、腿、脚、脚趾、脚步声。`MaskUnionCode` 位与 `AnimationSlot=1` 的精确混合算法未见源码（见 §9）。
- 全库 6 个 mask 中，3 个被本类用；3 个零入边（#114614/#114615/#114616）不要当备用模板直接改。

### 3.4 `UsefulnessMask`（UInt32；309/309 = 81920）

- **全 = 81920 = 0x14000 = bit14 + bit16**，无空、无 0。
- 同名字段是跨资源类型的全引擎“资源用途位”：`TResourceMultiMaterialMesh`（10 种值；81920 组多为弹药/挂架/空模型等低位为 0 的资产）、`TUIResourceTexture`、`TResourceTexture`、`TResourceDescriptorTextureAnimation`（10/10 = 4210688）都有。`TResourceMultiMaterialMesh` 档有运行时对象 +0x10 拷贝该值的证据（C++ `TResourceDescriptorWithUsefulnessMask`）。**官方无位名，不是 LOD/质量/权重**。
- 本类 309 个全部同一值；原样抄，不要当调质量或选 LOD 的旋钮。

### 3.5 `PlayInLoop`（Bool；177 个 True，132 个缺省）

- 字段存在实例全部是 `True`（**无显式 False**）；132 个实例没有该字段。按 Bool 缺省 = false 读。holder 用的 273 个：168 True / 105 缺省；tree-only 36 个：9 True / 27 缺省。
- **循环**：站/蹲/移动/瞄准/受压制姿态等姿态类（`t_stand`、`t_course*`、`t_accroupi*`、`t_deroute*`、`*_suppressed/pinned/cowering/stunned` 多数、`t_stand_vise_special` 等）；**不循环**：`TIR`、`RECHARGE`、`HIT*`、`MORT_*`、`GRENADE*`、`LOOK_AROUND`、`TRANSITION_*`、`TIR_SPECIAL` 与 `KEY` 占位。
- 没有实例同时有 PlayInLoop 和 ForceDuree。缺省与显式 False 是否等价未测（T-GFXA-02）。

### 3.6 `ForceDuree`（Float32；8 个，全 1.0）

- **8 = 2 组 × 4**：G2 的 `#103121–#103124`（`TRANSITION_TO_SPECIAL` / `TRANSITION_FROM_SPECIAL` × TOP / BOTTOM；文件名 `Fusilier_bazooka_transition1.Ase2NdfBin`、`…transition2…`）与 G4 孤叶里的 `#114441–#114444`（同名 4 个字段；FileName 是 `Fusilier_stand_vise.Ase2NdfBin`）。全部 **1.0**；其余 301 个缺省。
- 对应过渡 clip 的 BAF 头 f4 = **2.1 秒**。因此 1.0 很可能是“覆盖播放时长”（秒），不是 clip 原时长；名字 Force+Durée = 强制时长。**单位与覆盖范围未实测**（T-GFXA-03）。
- 只出现在 special 过渡：不要给普通循环或一次性动作批量加。

## 4. 典型样本（全字段）

| gfx | 组 | 从哪来（MapList 键） | FileName | FastAccesKey | Mask | PlayInLoop | ForceDuree | 入边 |
|---:|---|---|---|---|---:|---|---|---:|
| **#102977** | G0 | #95221 `t_stand`（b_stand→#102978） | `…/Fusilier_stand.Ase2NdfBin` | #108562 STAND/TOP | #108520 | True | — | 375 holder + tree #114513 = 376 |
| **#103112** | G2 | #95223 `t_course_vise_special` | `…/Fusilier_course_vise.Ase2NdfBin` | #108697 COURSE_VISE_SPECIAL/BOTTOM | #108522 | True | — | 374（含 orphan #114363） |
| **#103121** | G2 | #95223 `t_transition_to_special` | `…/Fusilier_bazooka_transition1.Ase2NdfBin` | #108706 TRANSITION_TO_SPECIAL/TOP | #108520 | 缺省 | **1.0** | 373 |
| **#111976** | G3 | #111301 `t_stand`（b_stand→#111977） | `…/Common/Driver/Driver_Stand.Ase2NdfBin` | #108562 STAND/TOP | **#112363** | True | — | 17 |
| **#114366** | G4 | #114363 `t_accroupi_vise_replace` | `…/Fusilier_accroupi.Ase2NdfBin` | ACCROUPI_VISE/TOP **Version 2** | #108520 | True | — | 1（orphan） |
| **#114430** | G4 | #114363 `t_stand_vise_special` | `…/Fusilier_stand_vise.Ase2NdfBin` | #108694 STAND_VISE_SPECIAL/TOP | #108520 | True | — | 1（orphan） |
| **#114441** | G4 | #114363 `t_transition_to_special` | `…/Fusilier_stand_vise.Ase2NdfBin` | #108706 TRANSITION_TO_SPECIAL/TOP | #108520 | 缺省 | **1.0** | 1（orphan） |
| **#114517** | tree-only | tree #114510 `Animations[0]` | `…/Fusilier_mort_balle.Ase2NdfBin` | #114534 **KEY**/TOP | #108520 | 缺省 | — | 1（tree） |

- 完整链：`#18880 → … → #95221.t_stand → #102977`（见 §1）。同单位 `#95222` 的 `t_stand_vise_suppressed` → #103001；`#95223` 的 `t_stand_vise_special` → #103109（`Fusilier_bazooka_vise`，PlayInLoop=True）。
- 乘员链样本：`#111301.t_stand → #111976`；`b_stand → #111977`；两者同 `Driver_Stand` 文件，靠 TOP/BOTTOM 键分项但 Mask 都是 #112363。
- G4 的 `_replace` 组与 G2 的 special 键同名；它用 `Version=2` 与 `_replace` 后缀标记，只在 orphan 80 键叶 #114363 中。

## 5. 引用谁 / 被谁引用（结构图）

```text
TResourceAnimationMapHolder (1,149) ── ResourceAnimations: MapList ── 70,598 edges ─┐
                                                                                     ├─→ TGfxDescriptorAnimation (309)
TDepictionAnimationTreeNode (39; 30 有 Animations) ── Animations: List ───── 49 ────┘
                                                                                     ├─ FastAccesKey ─→ TGdcFastAccessKey (254; 309 edges)
                                                                                     ├─ Mask ─→ THierarchicalASEModelSkeletonMask (6; 309 edges)
                                                                                     ├─ FileName ─→ 46 个 .Ase2NdfBin 名 → gfxdescriptor_common.apk 46 .baf
                                                                                     └─ UsefulnessMask / PlayInLoop / ForceDuree（标量）
```

- 入边分布：**70,647 = 70,598 + 49**；源对象 **1,179 = 1,149 holder + 30 tree 节点**。0 个其它字段、0 个 missing 的 gfx 引用。
- 出边：仅 `FastAccesKey` 与 `Mask` 两个对象引用（各 309）。`FileName` 是 `TableStringFile` 字符串，不是对象边。
- **所有 309 个 gfx 都有人用**；273 个在单位可达的 holder 链，36 个仅在树，2 个两边都出现。不存在“完全没人引用的 gfx”。

## 6. 共享、影响半径、可达性

| 指标 | 分布 |
|---|---|
| holder 引用数（273 个被 holder 用的 gfx） | 375×172（G0+G1，64,500 条 = 91.4%）、373×15、374×1（#103112）、17×2、7×2、1×2（Pilot）、1×79（G4） |
| 总入度（holder+tree，309 个） | 1×108、2×8、4×1、7×2、17×2、373×15、374×1、375×170、376×2 |
| tree 引用数 | 0×271、1×29、2×8、4×1 |
| key 引用数（254 个） | 1×235、2×15、4×2、19×1、17×1 |
| mask 引用数（6 个） | 153 / 150 / 6 / 0 / 0 / 0 |

- **gfx 是值级大共享**：172 个 gfx 各被 375 个 holder 引用；`#102977`/`#102978` 还各被 tree 节点 #114513 引用一次。改 `#102977` 一字段 → 375 个 holder（372 个 Behaviour + 2 个共享 operator 叶 + 1 个 orphan 叶）全部变，其中 372 个单位可达。**“只影响一个单位”必须 clone。**
- **角色级共享**：key #108562/#108563 各 4 gfx（Fusilier + Driver + Tireur + Pilot 的 STAND）；key #114534/#114535 各 19/17 个 KEY gfx；mask #108520 153 gfx、#108522 150、#112363 6。要改 key/mask 字段也先 clone 它们。
- **可达性分层**：
  - G0/G1/G2 的 188 个 gfx：各被 372 个单位可达（走 Behaviour 链；同时 2 个共享 cosmetic operator 也让同样 372 单位可达）。G2 亦 372。
  - G3 的 6 个乘员 gfx：Driver 2 个×511 单位、Tireur 2 个×9、Pilot 2 个×506（全部 25 个乘员叶里 22 个有单位可达，3 个晚出 #114623/#114629/#114635 不可达）。
  - G4 的 79 个和 tree-only 36 个：0 单位可达。
- **T-34**：0（见 §1）。
- 这些 gfx 都不带 `ClassNameForDebug`/`_ShortDatabaseName`，编辑时按 id 或所在 holder 的 `t_`/`b_` 键定位。

## 7. 怎么用 / 怎么改

1. **读现有链**（步兵班）：`Unit_CHI_85_Riflemen #18880 → selector #22496 → GC #35973 → Behaviour #48544 → accessor #61446 → multiple #82687 → leaves [NULL,#95221,#95222,#95223]`；`#95221['t_stand'] = #102977`、`['b_stand'] = #102978`。`#95223['t_transition_to_special'] = #103121`。
2. **只换状态对应的 gfx（最安全）**：clone 叶子 `TResourceAnimationMapHolder`（要只影响一个单位，需 clone Behaviour→accessor→multiple→leaf 整链或 clone 单位），把 MapList 的某个 value 改成库中已有的 `TGfxDescriptorAnimation`；不改 gfx 的任何字段。不要直接把共享 holder 的 value 改掉。
3. **改片段字段**：`FileName` / `UsefulnessMask` / `PlayInLoop` / `ForceDuree`，或换 `Mask`/`FastAccesKey` 指针：先 clone 这个 gfx（309 中 172 个被 375 个 holder 用）；改副本后再让克隆叶指向它。要改 `TGdcFastAccessKey` 的字段或 `THierarchicalASEModelSkeletonMask` 的 Weights/MaskUnionCode/AnimationSlot：先 clone 对应对象。
4. **保持键/字段一致**：`t_`↔TOP、`b_`↔BOTTOM、数字 `2/3`↔`Variant=1/2`、`_replace`↔`Version=2`、`_special` 保留在 Key 内。数据 70,598/70,598 零例外。只改一边就可能查不到动画。
5. **换 FileName**：只能从 46 个既有 `.Ase2NdfBin` 逻辑名中选，保持原大小写；实际资源在 `gfxdescriptor_common.apk`（46 个 `.baf`，不是 mesh/skeleton spk）。要换/新增 clip 必须改 APK（未验证）；改完要重新评估循环/时长与该 clip 是否匹配。
6. **隔离单位**：`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类、`TGdcFastAccessKey`、`THierarchicalASEModelSkeletonMask` 与动画链容器（`TResourceAnimationMapHolder`/`TMultipleResourceAnimationMapHolder`/`TUnite_Gdc_AnimationFastAccessor`/`TUniteBehaviourDescriptor`）。用它克隆单位后仍需手动逐层 clone 并重接。
7. **不要动**：G4 orphan（#114362/#114363）、3 个晚出乘员叶、TDepictionAnimationTreeNode 整棵树、3 个无引用 mask——除非走 §10 的测试。

## 8. 坑（改前必读）

1. **硬共享**：172 个 gfx 各被 375 个 holder 引用（64,500/70,598 条）；`#102977/#102978` 还被 tree #114513 引用（总入度 376）。直接改 `#102977` 的 `FileName/PlayInLoop` 会波及 372 个单位的 stand 动画。**任何字段修改先 clone**。
2. **拼写**：字段是 `FastAccesKey`（一个 s）；类名是 `TGdcFastAccessKey`（Access 两个 s）。`THierarchicalASEModelSkeletonMask` 别拼错。
3. **无名**：309 个对象没有 `ClassNameForDebug`/`_ShortDatabaseName`；只能按 id 或 holder 的 `t_`/`b_` 键定位；`ndf_explore.py object <名字>` 搜不到它。
4. **键必须同步**：`FastAccesKey` 与 MapList 键、`Mask` 与 KeyMask 的关系要分清（见下条）。`Key=KEY` 的 #114534/#114535 是 tree 占位，不是真状态。
5. **Mask ≠ KeyMask**：6 个乘员 gfx 的 KeyMask 是 TOP/BOTTOM，Mask 却都用全身 #112363；不要按 KeyMask 推导 Mask 或把乘员换成 #108520/#108522。
6. **FileName 的扩展名陷阱**：NDF 写 `.Ase2NdfBin`，实际是 `gfxdescriptor_common.apk` 内的 `.baf`（不是 `.Ase2NdfBin` 网格）。只 46 个合法名；不能写 `.baf` 路径，也不能靠换 `mesh_all`/`skeleton_all` spk 条目来换动画。
7. **PlayInLoop/ForceDuree 的缺省**：无显式 False；ForceDuree 只 8 个过渡有、均 1.0，且与 PlayInLoop 互斥。缺省/覆盖语义未实测，别批量加/删。
8. **UsefulnessMask 全 81920**（0x14000），不是 LOD/质量/权重；不要把它和骨骼 Mask 或 3D 网格的 LOD 位混淆；原样保留。
9. **Tree 是死的**：`TDepictionAnimationTreeNode` 39 个节点、根 #114509、0 外部入边、0 单位可达；36 个 KEY gfx 只被它引用。不要改它来影响单位动画，也不要当模板；只有 #102977/#102978 是它和 holder 表共用的。
10. **G4 / 晚出乘员不可达**：G4 的 79 个新 gfx 全在 80 键孤叶 #114363（挂在无 accessor 的 #114362），其中 64 个 `_replace`（Version=2）+ 15 个 special；3 个晚出乘员叶 #114623/#114629/#114635 也不可达。没有单位/accessor 使用，不要接进正式表。
11. **共享 key/mask 也要 clone**：mask #108520 153 gfx、#108522 150、#112363 6；key #108562/#108563 各 4 gfx、#114534/#114535 19/17。
12. **deep_clone 白名单**：不含任何动画类；见 §7 第 6 点。

## 9. 未知项 / 需要实验

1. **运行时主查找键**：MapList 的 TableString 键（`t_stand` 等）还是 `FastAccesKey`？70,598/70,598 条完全平行，静态无法判定；需 T-GFXA-05 或引擎反汇编。
2. **Version=2 / `_replace` 语义**：64 个 `_replace` 键全在孤叶 #114363；是否是“替换/备用/新版本”动画、是否为被裁内容，为什么 special 用 `Fusilier_*` 而非 bazooka 文件，未知。
3. **ForceDuree 单位与范围**：1.0 是秒还是帧？是否覆盖 BAF 的 2.1 秒？为何只有 8 个 special transition 有。
4. **UsefulnessMask**：81920（bit14+bit16）的位义；与 mesh 的 81920 组是否同一套预载/分类位；改位会否导致 clip 不加载。
5. **Mask 混合公式**：`MaskUnionCode`（0xFF00/0x00FF/0xFFFF）、`AnimationSlot=1` 与 `Weights` 如何合成；为何乘员 6 个 gfx 的 Mask 是全身 #112363；为何还有 3 个无引用 mask。
6. **TDepictionAnimationTreeNode**：根 #114509 无入边、全树 0 单位可达、没有类声明引用它——是旧版 AI 状态动画、被裁内容，还是靠硬编码名/资源 id 加载？`IAStates` 的 17 个 2 的幂位各代表什么？为何 36 个 gfx 用 `Key=KEY` 占位而节点 #114513 用真实 #102977/#102978？
7. **G4 孤叶**：multiple #114362（[#114363(80),#114364(62),#114365(110),NULL]）无 accessor；79 个新 gfx + 3 个晚出乘员叶均不可达。是未接完的 DLC/改版残留还是应有用途？
8. **`.Ase2NdfBin` → `.baf` 的解析机制**：46 个 basename/子目录小写后 46/46 匹配，但 NDF 路径没有 `pc\animation\15\...` 这一层；中间是资源表/哈希还是按名字，找不到 clip 时会静默用什么，未知。
9. **GDC / Fast 的缩写**：GDC 可能是 Groupe de Combat，FastAccesKey 是否真的用于内存缓存/哈希表，未证。
10. **缺省语义**：PlayInLoop 缺省是否等价显式 False；ForceDuree 与 PlayInLoop 从不同时出现是引擎约束还是内容巧合。
11. **无名的副作用**：309 个 gfx 没有 `ClassNameForDebug`；是否由生成器按固定顺序产生 id（id 与状态顺序相关），引擎里是否有按索引/固定 id 的硬编码入口。

## 10. 实验规格（status 全为 `not_run`；由 lead 统一测试通道执行）

| id | 做什么 | 预期 / 判定 |
|---|---|---|
| **T-GFXA-01** | 克隆 #18880 的 Behaviour→accessor #61446→multiple #82687→叶 #95221 与 gfx #102977；把克隆 gfx 的 **FileName** 改 `Fusilier_course.Ase2NdfBin`（key #108562 STAND/TOP、Mask #108520、PlayInLoop=True 原样），克隆叶 `t_stand` 指它。看站立上半身。 | 上半身变跑步 clip 且循环，下半身 b_stand 仍 #102978；证明 FileName 直通 clip asset。无变化→资源解析另有映射。 |
| **T-GFXA-02** | 克隆 #102977/#102978，做三组：保留 PlayInLoop=True / 删除字段 / 写 False；让克隆单位的 `t_stand`/`b_stand` 指克隆 gfx；看站立 idle。 | True 循环；删除与 False 都 ~2.0s 停住 → 若删除仍循环，则缺省不是 false；记录 True/False/缺省差异。 |
| **T-GFXA-03** | 克隆 #103121（`Fusilier_bazooka_transition1`；BAF f4=2.1s；ForceDuree=1.0）为三份：ForceDuree=0.2 / 1.0 / 删除；让克隆叶 `t_transition_to_special` 指它，测切换瞄准时过渡时长。 | 约 0.2s / 1.0s / 2.1s → 成立则 ForceDuree 是秒级覆盖；否则是别单位/仅预览。 |
| **T-GFXA-04** | 克隆 #102977，Mask 改 #108522（另一份保留 #108520）；另克隆 #108520 改 AnimationSlot 1→0；另克隆乘员 #111976（#112363）把 Mask 改 #108520。看站立上半身/腿、Driver 全身。 | 半身 Mask 互换 → 只影响对应骨骼（或错位）；乘员换半身 mask 后腿停/上身异常；AnimationSlot 改动破坏分层。无变化→Mask 只在缓存加载时读。 |
| **T-GFXA-05** | 两臂：(A) 克隆 #102977 + key #108562，只把 key `Key` 从 STAND 改为 COURSE，MapList 键仍 `t_stand`；(B) 克隆 #95221，只把 MapList 键 `t_stand` 改 `t_zz_test`，gfx/key 不动。 | 判定主查找：若 B 坏 A 好→用 MapList 键；A 坏 B 好→用 FastAccesKey；都坏→两边都要；都好→另有缓存。 |
| **T-GFXA-06** | 克隆 #102977：UsefulnessMask 81920→0（另一份→262146）。看 stand 是否缺动画/报错/被跳过。 | 低优先；若无变化说明不走此 mask；若缺 clip 则位控加载。不要用于正式内容。 |
| **T-GFXA-07** | 不 clone，直接把 #102977 FileName 改 `Fusilier_course.Ase2NdfBin`（实验副本、不要保留）；看两个国家步兵班站立上半身，并检查 tree #114513 仍指它。 | 预期 372 个可达单位（375 holder = 372 Behaviour + 2 共享 operator 叶 + 1 orphan 叶；tree 也引用）一起变；若部分变→缓存/另路。确认必须 clone。 |
| **T-GFXA-08** | 克隆 Behaviour→accessor（#61446），让 ResourceAnimationHolder 指克隆 multiple，其 list 用 #114362 的布局 [#114363(80键),#114364(62),#114365(110),NULL]（或克隆 #114362）；接回克隆单位，观察 normal 与 suppressed/pinned/cowering。参考 T-RAMH-05。 | 高风险：无变化（不读此布局）/ 某些状态改用 Version=2 的 `_replace` clip / 崩溃。只验证 Version=2 与 G4 是否死数据，不合入正式内容。 |

## 11. 来源与检索记录

- `data/ndf/everything.ndfbin` + `core/ndf.py`、`core/ndf_explore.py`：本轮全量只读重算（126,019 对象 / 375 类 / 385,763 条 ObjectReference 边；类索引 229；统计脚本在 `%TEMP%`，未入仓库）。
- `data/reports/schema_reference.json` → `TGfxDescriptorAnimation`（objects 309；6 个 prop 的 used/total 逐条一致）。
- `docs/modules/DEEP_PLAN.md` §2（深度档案键；key_fields 覆盖全部声明属性）。
- `docs/modules/03-visual.md`（旧浅层底稿；grep Animation/GfxDescriptorAnimation 未覆盖本类，仅 TDepictionTemplate.Operators 的动画 operator）。
- 同批档案：[`TResourceAnimationMapHolder.md`](TResourceAnimationMapHolder.md) / [`.json`](../../../data/modules/deep/TResourceAnimationMapHolder.json)、[`TMultipleResourceAnimationMapHolder.md`](TMultipleResourceAnimationMapHolder.md)、[`TUnite_Gdc_AnimationFastAccessor.md`](TUnite_Gdc_AnimationFastAccessor.md)、[`TUniteBehaviourDescriptor.json`](../../../data/modules/deep/TUniteBehaviourDescriptor.json)（值对象、375/373、400/399、1122 单位、clone_policy 旁证）。
- [`TResourceMultiMaterialMesh.md`](TResourceMultiMaterialMesh.md) §3.2（UsefulnessMask 同字段、运行时 +0x10、全引擎位制证据）。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7、§4.5（GroupeCombat 链与“先 clone 再改”）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（TableStringFile/ObjectReference/MapList 值模型）；`docs/UNIT_SCHEMA.md`（本类 309/6 行、key 254/4、mask 6/4、tree 39/3）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` §Animation（L37–41，*Animation binding (FileName) selects the clip asset for that entry*）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L266–274（27 个 cosmetic operator / 1149 holder / 状态键）。
- 格式/资源：`docs/MODEL_FORMAT_REFERENCE.md` §6（L224–241，46 个 `.baf` 在 gfxdescriptor_common.apk）；`docs/SKELETON_SKINNING.md` §9（L161–184，`.apk` 是 edat 容器、BAF 头 version 15）；`archive/shelved/docs/archive/research/ANIMATION_STATUS.md` §1/§12（L586–621，46 个 `.baf`、NDF 状态机接线）；`archive/shelved/docs/archive/handover/HANDOVER.md` §9.2.34（L1976+，旧调查“路径缺失不崩”）。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L5540–5568（evector<refptr<TDepictionAnimationTreeNode>>、TGfxDescriptorAnimation refptr/evector traits、THierarchicalASEModelSkeletonMask、TGfxDescriptorAnimationFastAccesKey traits）、L7910（TGdcFastAccessKey@IA@Eugen）、L15353（THierarchicalASEModelSkeletonMask@Eugen）。
- 本轮 APK 只读核验：`data/reports/vfs_index.json` → `pc\animation\pack\gfxdescriptor_common.apk`（48574\ZZ_1.dat 层）→ `core/game_data.py` → `core/edat.py` 列出 46 个 `.baf` 并逐条读 header；46/46 与 NDF `FileName` basename/子目录小写一致；`mesh_all`/`skeleton_all` spk 搜不到这些名字。
- 社区搜索（2026-12-21）：web_search 关键词 `TGfxDescriptorAnimation`、`TGdcFastAccessKey`、`FastAccesKey`、`PlayInLoop`+`ForceDuree` → 无相关命中（仅无关的 TouchGFX/通用动画文档）；本类只见仓库内文档与数据。
