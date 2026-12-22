# TWeaponModelHolder · 武器模型持有者（深度档案）

| 项 | 值 |
|---|---|
| 类名 | `TWeaponModelHolder`（schema 中文名：武器模型持有者；旧编辑器标签：武器模型持有器） |
| 规模 | **372** 个实例（id **47438–55059**）；**4** 个声明属性；class_id=147，prop id 873–876；无 `ClassNameForDebug` / `_ShortDatabaseName` |
| 状态 | `needs_test`（档案完成；9 条实验规格 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（结构 / 引用 / 取值 / 分布均为全量重算；引擎怎样分配主副模型、GroupDepiction / material pack 的运行时语义 = 推测/待测） |
| 档案 JSON | [TWeaponModelHolder.json](../../../data/modules/deep/TWeaponModelHolder.json) |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-weaponmodelholder` · 2026-12-21 |

## 0. 一句话

**步兵班的外观根记录**：挂在 `TGroupeCombatModuleDescriptor.GfxWeaponModels` 上，用 `GfxWeaponModel`（普通兵/克隆兵）与 `GfxSecondaryWeaponModel`（军士/第二兵员模型）两条 `carrier → TDepictionTemplate` 链决定整班的外观、LOD、骨骼动画和 `[weapon,N]` 开火动作；另有两个疑似占位字段——372 个全共享的 `GroupDepiction`（`Rien.Ase2NdfBin` 空模板）和 372 个全同值 `DefaultMultiRenderTypeMaterialPack`（TRAN 91 `CommonTexture_MotherCountryFlag_FIN`）。**它不存武器数值，也不放弹药**。

## 1. 它做什么、引擎何时用它

- **步兵为什么用本类**：372 个有 `GroupeCombat` 模块的步兵单位 **0/372 有 `ApparenceModel`**；它们的外观入口只有 `TGroupeCombatModuleDescriptor.GfxWeaponModels`（单个 ObjectReference，名字复数但不是 List）→ 本类。载体/模板结构（`TTimelyReceiverFactoryCarrier → TDepictionTemplate`）与车辆外观同型，但步兵模板只用 `TLodSelector`，且多了按武器序号触发的 `[weapon,N]` 动作。
- **一个实例只属于一个班**：372 个 holder ↔ 372 个 GC ↔ 372 个 `TUniteAuSolDescriptor`（id 18648–20211）**一一对应**；全库递归扫描 `ObjectReference`，指向本类的入边**恰好 372 条**，全部来自 `TGroupeCombatModuleDescriptor.GfxWeaponModels`，每个 holder 1 条。没有其它类、selector 或单位直接引用本类。
- **字段分工（数据层）**：
  - `GfxWeaponModel` → 普通兵（社区：*clones*）的 `carrier → TDepictionTemplate`（372/372）。
  - `GfxSecondaryWeaponModel` → 第二兵员/军士（社区：*Sergeant*）的 `carrier → TDepictionTemplate`（370/372；缺 2 个 SOLO 单位）。
  - `GroupDepiction` → 372 个全指同一个空模板 `#81340`（`Rien`，无 Actions，只有移动声音 operator）。
  - `DefaultMultiRenderTypeMaterialPack` → 全 372 个 TRAN 91（`CommonTexture_MotherCountryFlag_FIN`）。
- **模板怎样变成画面（结构推断，未实机）**：`TDepictionTemplate.Selector`（共享 `TLodSelector #94256`）按距离/镜头给出 `high/mid/low/none` 档 → `DepictionAlternatives` 的 `TDepictionDescriptor.SelectorId` → `MeshDescriptor`（`TResourceMultiMaterialMesh.FileName = *.Ase2NdfBin`）；`Operators` 的 `TCosmeticSkeletalAnimationOperatorDesc`（`OperatorId="biped"`，默认 `STAND`）挂骨骼动画；`Actions` 以 `["weapon","N"]` 派发 `TCompositeHappening`，N 来自挂载 `EffectTag="weapon_effet_tagN"` 的数字后缀。59 个主/副模板还用 `SubDepictions` 把枪/MG/反坦克发射器网格挂到 `Arme_1`/`Arme_2` 骨骼上。
- **运行时旁证**：`re_rtti.txt` 有 `?AVTWeaponModelHolder@IA@Eugen@@`、`TSoldierGroupeCombat`、`TGroupeCombatModuleDescriptor`；`WRG-Patcher` 的 `RenderRules.h` / `GraphEquivalence.h` 有 `TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder → {GfxWeaponModel, GfxSecondaryWeaponModel, GroupDepiction} → TTimelyReceiverFactoryCarrier → TDepictionTemplate` 的路线。

### 1.1 样本链（Unit_CHI_85_Riflemen #18880）

```text
Unit_CHI_85_Riflemen #18880 (TUniteAuSolDescriptor; 24 modules; Factory 6; CHI)
└─ Modules["GroupeCombat"] TModuleSelector #22496 → Default TGroupeCombatModuleDescriptor #35973
   ├─ BehaviourDescriptor #48544 (NbSoldatInGroupeCombat=10; AnimationFastAccessor #61446→#82687)
   ├─ GfxPorteur #47437 / GfxPorteurGhost #18532（全 372 共享；另见 GC 档）
   └─ GfxWeaponModels #48545 (TWeaponModelHolder)
      ├─ GfxWeaponModel          #61447 → carrier → TDepictionTemplate #82688 → Zhanshi_75.Ase2NdfBin
      │    TLodSelector #94256 · operator #94255→accessor #103129 · Actions 1/2/3/4→94301/94319/94303/94304
      ├─ GfxSecondaryWeaponModel #61448 → carrier → TDepictionTemplate #82689 → Zhanshi_90_bazooka.Ase2NdfBin
      │    TLodSelector #94256 · operator #94263→accessor #103138 · Actions 1/2/3/4 同上
      ├─ GroupDepiction          #59219 → carrier → TDepictionTemplate #81340 → Rien.Ase2NdfBin
      │    TDebugDepictionSelector #18562 · operator #94264 (MovementSound) · 无 Actions（372 个班共享）
      └─ DefaultMultiRenderTypeMaterialPack = TRAN[91] CommonTexture_MotherCountryFlag_FIN
```

## 2. 372 个实例的分布

| 维度 | 数值（全量重算） |
|---|---|
| holder id | 47438–55059，372 个，互不连续；**无 debug 名** |
| 声明属性数 | 4 属性 **370** 个；3 属性 **2** 个（只缺 `GfxSecondaryWeaponModel`：holder #53386、#53410） |
| 所属单位 | 372 个 `TUniteAuSolDescriptor`（18648–20211）；全部 `UnitMovingType=1`、`Category=3`、无 `ApparenceModel` |
| 国家（23） | URSS 25、ITA 23、SA 22、US 20、FR 18、UK 18、TCH 17、POL 17、RDA 17、FIN 16、CAN 15、ISR 15、YUG 15、CHI 15、RFA 14、NOR 14、NK 14、ROK 14、ANZ 13、DAN 13、HOL 13、SWE 12、JAP 12 |
| Factory | 6（步兵）294 / 10（侦察）55 / 3（后勤）23 |
| NbSoldatInGroupeCombat | 10:172 / 5:85 / 2:79 / 15:36（在 BehaviourDescriptor，不在本类） |
| 模块数 | 24:349 / 25:23（25 个=有 CommandManager 的 23 个指挥班） |
| 地形/定位 | 全部 `Category=3`，`UnitMovingType=1`；GC 单位集合 = 无 ApparenceModel 的 372 个单位 = 含 TTI 的 372 个单位（三集合完全相等） |

### 2.1 整条链的计数

| 层 | 去重数 | 说明 |
|---|---:|---|
| `TWeaponModelHolder` | **372** | 全部唯一，1 个 GC 用 1 个 |
| carrier（3 个字段合计） | **743** | 372 主 + 370 副 + 1 个 Group 共享 `#59219`；id 59217–73430 |
| TDepictionTemplate（main/sec/group） | **743** | 372 主 + 370 副 + `#81340`；id 81338–89340；742 主/副 + 1 Group |
| TLod 模板（含 SubDepiction） | **803** | 742 顶层 + 61 子模板；**全部用同一个 `TLodSelector #94256`** |
| 4 档 descriptor（主/副/子） | 3,212 条引用 / **2,410** distinct | 742×4 + 61×4；2,409 个唯一 alt + 共享 none `#94254` |
| `TResourceMultiMaterialMesh`（本链） | **2,409** | 742×3 + 61×3，全部唯一、入边=1（Group 另有 `#94137`） |
| 顶层 operator | 742 条 → **2 个对象** | `#94255`×372（主）、`#94263`×370（副）；Group `#94264` |
| 顶层 Actions | **2,302** 条 → **107** 目标 | 主 1,152 + 副 1,150；+ 子模板 61 条 → **2,363** 条 / **108** 目标 |
| 主/副不同 FileName | 主 **261**、副 **326**、子 **16** | 对象唯一 ≠ 文件唯一；Group `Rien` 1 个 |
| SubDepictions | 59 模板 / **61** 条 / **61** 子模板 | main 46 + sec 13；46 个单位（ITA 23、SA 21、US 2） |

## 3. 四个声明属性全表

> 属性 id：873 GfxWeaponModel、874 GfxSecondaryWeaponModel、875 GroupDepiction、876 DefaultMultiRenderTypeMaterialPack。
> 本类没有其它字段：无 `_ShortDatabaseName`、无 `ClassNameForDebug`、无计数/数量/索引字段；`GfxWeaponModel` 等 3 个都是 `ObjectReference`（type 0xBBBBBBBB），material pack 是 `TransTableReference`（0xAAAAAAAA）。

| # | 属性 | 类型 | 填充 | 含义（数据 + 社区） | 典型值 / 范围 |
|---:|---|---|---:|---|---|
| 1 | **`GfxWeaponModel`** | ObjectReference → `TTimelyReceiverFactoryCarrier` | **372/372** | 普通兵/克隆兵的外观入口（社区：*for the clones*）。carrier 单字段 `DepictionTemplate` → `TDepictionTemplate`：`TLodSelector #94256` 四档 + 1 个 biped operator + Actions `[weapon,N]`。**不是枪模型/武器数值** | 372 carrier→372 模板，1:1；模板 id 81338–89340；主模板 261 个不同 `.Ase2NdfBin`。CHI #48545→carrier #61447→#82688→`Zhanshi_75.Ase2NdfBin`；FR #47438→#59217→#81338→`2emeREP.Ase2NdfBin` |
| 2 | **`GfxSecondaryWeaponModel`** | ObjectReference → `TTimelyReceiverFactoryCarrier` | **370/372**（fill 0.995） | 第二兵员模型/军士入口（社区：*for the Sergeant*）；另一套完整模板（TLod #94256、4 档、1 biped operator、Actions），**不是“副武器枪械”**。副模板 accessor #103138 比主模板多 16 个 `*_special` 键 | 370 carrier/370 模板，全不同；缺 holder #53386（`Unit_Soldat_Allemand_Leger_SOLO #19862`）与 #53410（`Unit_Soldat_US_Leger_SOLO #19866`）。CHI #61448→#82689→`Zhanshi_90_bazooka`；FR #59218→#81339→`Command_Squad`；YUG #70078→#87577→`Senke_sniper`；6 个单位主副同 FileName |
| 3 | **`GroupDepiction`** | ObjectReference → `TTimelyReceiverFactoryCarrier` | **372/372** | “组外观”字段；372 个**全指同一** carrier `#59219` → 模板 `#81340`：`TDebugDepictionSelector #18562`（0 属性）+ 1 个 high 替代 `#81200` → mesh `#94137` → `CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin`；无 Actions；仅 1 个移动声音 operator `#94264` → `TSoundDescriptor #18500`。疑似空占位 | carrier #59219 全库入边 372（全来自 GroupDepiction）；模板 #81340 只有 1 条入边；模板仅 3 属性。**不是第三个兵员模型** |
| 4 | **`DefaultMultiRenderTypeMaterialPack`** | TransTableReference | **372/372** | 多渲染类型材质包；全 372 个 = **TRAN[91] `CommonTexture_MotherCountryFlag_FIN`**。全库 16,219 条 TRAN 里只有这 372 个 holder 引用 91。与国籍无关；与 TApparenceModel 同名字段（全 TRAN 90 `..._CHI`）一样疑似占位/遗留 | CHI_85_Riflemen（CHI）也是 FIN，2eme_REP（FR）同。全库无其它字段使用 TRAN 91 |

### 3.1 字段补充

- `GfxWeaponModel` 的 372 个 carrier 和 372 个模板**互不共享**；`GfxSecondaryWeaponModel` 的 370 个同样 1:1。`GroupDepiction` 是唯一共享的 carrier 链（372:1）。三个字段合计 1,114 条引用 → 743 个 carrier、743 个模板。
- `GfxWeaponModel` 的 3 个 LOD 替代（high/mid/low）各有一个独立 `TDepictionDescriptor` 与独立 `TResourceMultiMaterialMesh`，但三者 `FileName` 相同、`UsefulnessMask` 相同；high 带 `AdditionalMaterialTags #103126`（`Tags=["dualquaternion"]`），mid/low 是 `#18565`（`Tags=[]`）；第 4 条 `none` 是共享 `#94254`（`RequireOthersSkeleton=True`，无 mesh）。副模板与子模板在 alternatives 层是同一结构；子模板没有 Operators/SubDepictions。
- 本链 2,409 个 mesh 对象全库入边都是 1（独享）；但 `.Ase2NdfBin` **文件路径**在主/副/子之间大量复用（主 261、副 326、子 16 个不同名）。改文件本体或替换共享资源会波及多个班；只改一个模板的 `MeshDescriptor.FileName` 才只影响该模板。
- `UsefulnessMask` 本链只出现两种值：524289（1,596 个 alt）与 524290（813 个 alt）；同一模板三档一致。位义未解。
- 没有任何字段记录“几个兵用主模板、几个用副模板”、军士是谁、或哪条模板对应哪个 `N`；也**没有第三兵员模型**（没有 `GfxTertiary*` 之类）。

## 4. 模板层：TLOD、动画、Actions、SubDepictions

### 4.1 共享 `TLodSelector #94256`

- 本链 **803** 个 TLod 模板（742 主/副 + 61 子）**全部使用同一个 selector 对象 #94256**。字段值：
  `HighMidLimit=20000.0`、`MidLowLimit=125000.0`、`LowNoneLimit=250000.0`；`HighKey="high"`、`MidKey="mid"`、`LowKey="low"`、`NoneKey="none"`；`Camera = TRAN[3] DefaultWorld`；`CameraMoverManagerModernWarfare = TRAN[93] CommonTexture_MotherCountryFlag_RFA`。
- 各模板 `DepictionAlternatives` 恰 4 条：`high/mid/low/none`；`none` 共用 `#94254`。同一模板三档 `FileName`、`UsefulnessMask` 都相同（0 例外）；三档之间唯一有内容的差别是 high 的 `AdditionalMaterialTags`（加 `dualquaternion`）。**别原地改 #94256**（会影响 803 个模板；全库 TLod 828 个共用它）。
- GroupDepiction 走的是另一极端：`TDebugDepictionSelector #18562`（0 字段）只有 1 个 `high` 替代。

### 4.2 Operators → 骨骼动画 → TResourceAnimationMapHolder

742 个顶层模板各有 1 个 `Operators` 元素，全是 `TCosmeticSkeletalAnimationOperatorDesc`，**只有两个对象**：

| 模板侧 | operator | 引用数 | 字段 | AnimationFastAccessor |
|---|---|---:|---|---|
| 主模板（372） | `#94255` | 372 | `OperatorId="biped"`、`DefaultAnimationKey="STAND"`、`Torso → #103130`（`TCosmeticTorsoTwisterOperatorDesc`，`OperatorId="torso"`、`OperatedBone="Bip01 Spine"`）、`Camera=TRAN[3] DefaultWorld` | `#103129` |
| 副模板（370） | `#94263` | 370 | 同上，**唯一不同**是 accessor | `#103138` |

- `#103129` → `TMultipleResourceAnimationMapHolder #108710`，`ResourceAnimationsList` = `[NULL, #111227(62 项), #111228(110 项), NULL]`。
- `#103138` → `TMultipleResourceAnimationMapHolder #108717`，= `[NULL, #111240(62), #111241(110), #111242(16)]`。
- 每个 `TResourceAnimationMapHolder` 的 `ResourceAnimations` 是 `MapList<TableString → TGfxDescriptorAnimation>`（62 / 110 / 16 键）。`#111242` 的 16 个键全是 `*_special`：`t_/b_stand_vise_special`、`t_/b_course_vise_special`、左右后向 `vise_special`、`t_/b_tir_special`、`t_/b_transition_to_special`、`t_/b_transition_from_special`。
- **这是独立于 Behaviour 的第二条动画链**：372 个 `TUniteBehaviourDescriptor.AnimationFastAccessor` 各不相同（如 CHI #48544 → accessor #61446 → `TMultipleResourceAnimationMapHolder #82687`）；它们和 holder operator 链都挂到 `TResourceAnimationMapHolder` 家族，但对象不同。改 operator/accessor/map 会影响 372/370 个模板，要改必须 clone 全链。
- 61 个子模板**没有 Operators**（只有 3 属性）；枪/MG 挂在 Arme 骨上，随谁动未在数据中说明。

### 4.3 Actions：`[weapon,N]` 的完整口径

- 顶层 742 个主/副模板中 740 个有 `Actions`；**仅 2 个无 Actions 的模板是 `#87160`（主）和 `#87161`（副），都属于 Unit_Riflemen #19752 的 holder #52883**。59 个主/副模板有 `SubDepictions`。
- 键全为长度 2 的 `List<TableString>`：`["weapon", "N"]`（N 是 TableString 数字）。**没有**车辆的三段 `[weapon_effet_tagN, tir|tir_c, 槽]` 键。
- 顶层 2,302 条：N=1 650、2 484、3 732、4 434、5 2（5 只在 Unit_Senke 主、副各一条）。主模板 1,152 条（长度：4 键 164、2 键 103、3 键 93、1 键 11、0 键 1）；副模板 1,150 条（164/103/93/9/1）。**370 个有副模板的 holder：主副 Actions 键集 370/370 相同，且逐键目标也 370/370 相同**。
- 值：顶层 2,302 条 → **107 个目标**：`TCompositeHappening` 106 个（2,294 条）+ `TSequencingActionHappening #99034`（8 条）。高度共享：`#94301` 270、`#94303` 270、`#94281` 198、`#94283` 186、`#94304` 106、`#94522` 94、`#94510` 80、`#94302` 70、`#95083` 60、`#96247` 46、`#95054` 44、`#94781` 40、`#94468` 40、`#94258` 36、`#94257` 34、`#95240` 28、`#94282` 22、`#96540` 20、`#96541` 20、`#96102` 20 …
- `#99034` 只被 8 个模板用（键都是 `[weapon,3]`）：Unit_Soldat_Allemand_Leger #19861、`_Lourd` #19863、Unit_Soldat_US_Leger #19865、`_Lourd` #19867 四单位 × 主/副；其 `ActionDescriptor → TActionDescriptorLaunchEffetOnSousMobile #105679`。
- 子模板 Actions 61 条：N=1 46、4 13、2 1、3 1；目标 7 个（`#108942` 23、`#95084` 21、`#96314` 12、`#94281` 2、`#94283` 1、`#94522` 1、`#94616` 1）。合并后全部 **2,363 条 / 108 个目标**（新增 `#108942`，仅 23 个 ITA 子模板）；N 计数 1:696、2:485、3:733、4:447、5:2。
- **改 Actions 前先 clone 目标**：107 个顶层目标高度共享（如 #94301 被 270 个模板用）；`Actions` 是 MapList，值是 ObjectReference，改目标对象的子树会波及许多班。

### 4.4 SubDepictions：挂在骨骼上的枪 / MG / LAW

- 59 个顶层模板有 `SubDepictions`（主 46 个、副 13 个），共 **61 条** `TSubDepiction` → **61 个不同子模板**（id 103410–106035）。`TSubDepiction` 只有 `Anchor` + `Depiction` 两个字段；Anchor：`Arme_1` 60 条、`Arme_2` 1 条（Unit_Riflemen #19752 的 M72_LAW）。
- 子模板属性只有 3 个：`DepictionAlternatives`(4 条，high/mid/low + 共享 none #94254)、`Selector`（`#94256`）、`Actions`（**恰好 1 条** `[weapon,N]`）。无 Operators、无 SubDepictions、无其它字段。
- 61 条子 Actions 的键：N=1 46、4 13、2 1、3 1（见上）。网格 **16 个不同文件**：AK47、AR70、AR70_90、AR70_90_SCP、BM59、BM59_TA、Beretta_M38、G3A2、M16、M60、M72_LAW、MG42_59、Vektor_R1、Vektor_R2、Vektor_R4、Vektor_R5。
- 46 个带 SubDepiction 的单位：**ITA 23、SA 21、US 2**（`Unit_Riflemen #19752`、`Unit_US_85_Riflemen #20107`）；NbSoldat 10:23 / 5:9 / 2:8 / 15:6。46 个单位顶层都缺 `[weapon,1]`（由主模板的子外观补）；13 个带子外观的副模板全部在顶层缺 `[weapon,4]`。
- **例外 #19752**：主 #87160、副 #87161 都没有 `Actions`；4 个 `TSubDepiction` #98730/#98731/#98735/#98736 → 子模板 #105514/#105515/#105519/#105520，各带 `[weapon,1]`/`[weapon,3]`（主）与 `[weapon,2]`/`[weapon,4]`（副）。**所以“顶层 Actions 为空”≠该班无开火动作**；查动作必须把 SubDepictions 一起扫。
- 子外观的编辑坑：ITA/SA/US 这 46 个班的主网格（如意大利步兵）常不含枪，枪/MG 是子模板网格；只替换主模板而不处理 SubDepictions 可能空手或叠枪。若给新班照抄 SubDepiction 结构，Anchor 骨骼名必须存在（未测无效 Anchor 的表现）。

### 4.5 GroupDepiction 与 material pack（疑似占位）

- **GroupDepiction**：372 个全指 `carrier #59219`（只被这 372 个 GroupDepiction 引用）→ `TDepictionTemplate #81340`，仅 3 属性：
  - `Selector → TDebugDepictionSelector #18562`（0 属性，390 个模板共用），
  - `DepictionAlternatives[1] = #81200`（`SelectorId="high"`）→ `TDepictionDescriptor` → `TResourceMultiMaterialMesh #94137`：`FileName="CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin"`、`UsefulnessMask=81920`、`AdditionalMaterialTags #18565`；
  - `Operators[1] = #94264 TCosmeticMovementSoundOperatorDesc`：`RunInFadeVelocity=2.0`、`RunOutFadeVelocity=4.0`、`RunOutPitchToGo=0.8`、`RunOutPitchVelocity=0.4`、`IdleAndStopOutFadeVelocity=2.0`、`IdleAndStopTime=1.0`、`RunSound → TSoundDescriptor #18500`。
  - 无 Actions、无 SubDepictions、无骨骼动画 operator。**不是第三模型**。`Rien` 是法语“什么都没有”。为什么带移动声音 operator、引擎读不读它，未知。
- **DefaultMultiRenderTypeMaterialPack**：全 372 = `TRAN[91] CommonTexture_MotherCountryFlag_FIN`；全库唯一使用 TRAN 91 的地方。同类字段在 `TApparenceModelModuleDescriptor` 2,216 个全为 TRAN 90 `..._CHI`（T-34/RDA 也是 CHI）；`TGfxLevelBuildGeoDatabaseModification` 全 JAP。高度疑似各表固定占位值，与国籍无关。不要当国旗/涂装改。

## 5. 关系图与边界

| 关系 | 方向 / 字段 | 数量 / 说明 |
|---|---|---|
| `TGroupeCombatModuleDescriptor.GfxWeaponModels` | ← 唯一入边 | 372 条 / 372 holder；全库无其它类引用本类。GC→selector→unit 每个 1:1 |
| `TGroupeCombatModuleDescriptor` 其它字段 | 兄弟字段 | `BehaviourDescriptor`（372 个，NbSoldat 2/5/10/15 与 AnimationFastAccessor 每单位不同）、`GfxPorteur #47437`、`GfxPorteurGhost #18532`、四个模块槽 TableString（Position/WeaponManager/Cadavre/Damage）——**都不经本类** |
| `TTimelyReceiverFactoryCarrier` | → 3 字段 | 372+370+372=1,114 条；743 distinct carrier；carrier 只含 `DepictionTemplate` 一个字段 |
| `TDepictionTemplate` | → 经 carrier | 372 主 + 370 副 + 1 Group；742 主/副模板互不共享、1 入边 |
| `TDepictionDescriptor` | → DepictionAlternatives | 本链 3,212 条引用 / 2,410 distinct；none `#94254` 共享 803 模板；descriptor 集合 `high/mid/low/none` |
| `TResourceMultiMaterialMesh` | → MeshDescriptor | 2,409 个全唯一、入边=1（Group 另 #94137）；`FileName`、`UsefulnessMask` 两字段 |
| `TAdditionalMaterialTags` | → AdditionalMaterialTags | `#103126`（`Tags=["dualquaternion"]`，803 high 次）+ `#18565`（空，1,606 mid/low 次 + Group） |
| `TLodSelector #94256` / `TDebugDepictionSelector #18562` | → Selector | 803 模板 / 1 Group 模板；selector 值见 §4.1 |
| `TCosmeticSkeletalAnimationOperatorDesc` | → Operators | #94255×372（主）、#94263×370（副）；+ `TCosmeticTorsoTwisterOperatorDesc #103130`；Group 的 `TCosmeticMovementSoundOperatorDesc #94264` |
| `TUnite_Gdc_AnimationFastAccessor` → `TMultipleResourceAnimationMapHolder` → `TResourceAnimationMapHolder` | → operator 的 `AnimationFastAccessor` | #103129→#108710→[NULL,#111227(62),#111228(110),NULL]；#103138→#108717→[NULL,#111240(62),#111241(110),#111242(16)]。与 372 个 Behaviour accessor 链分开 |
| `TSubDepiction` | → SubDepictions | 59 模板、61 条、61 子模板；Anchor Arme_1×60、Arme_2×1；16 个不同枪/MG 文件 |
| `TCompositeHappening` / `TSequencingActionHappening` | → Actions 值 | 顶层 107 目标、总 108；顶层 TComposite 106（2,294 条）+ #99034（8 条） |
| `TTurretInfanterieDescriptor` / `TMountedWeaponDescriptor` | 字符串耦合（非引用） | EffectTag=`weapon_effet_tagN` 的后缀 N ↔ Actions `["weapon","N"]`；1,326 个步兵挂载；**不是**对象级引用 |
| `TApparenceModelModuleDescriptor` | 对比入口 | 2,216 个有 Depiction 的外观模块（车辆等）走 `Modules['ApparenceModel']`，本类 372 个单位均无该模块 |
| `TResourceAnimationMapHolder` | 下游 | 见 animation 链；`TResourceAnimationMapHolder` 在每个 `TMultiple` 的 `ResourceAnimationsList` 槽里被引用（不是本类直接出边） |

### 5.1 `EffectTag` 后缀 ↔ `[weapon,N]`：全量核对

- 1,326 个步兵挂载的 `TMountedWeaponDescriptor.EffectTag` 全形如 `weapon_effet_tagN`：N=1 372、2 344、3 370、4 239、5 1（挂载数 4:214 / 3:156 / 1:2；TTI 数 2:368 / 1:2 / 3:2）。
- 只看主+副顶层模板：**230/372** 单位的 action 后缀集合 = EffectTag 后缀集合，**142/372** 严格子集（action ⊂ tag），0 个单位 action 多于 tag。
- **加上 SubDepiction Actions 后：265/372 相等，107/372 严格子集**（95 只缺 N2、6 缺 N2+N4、3 只缺 N4、3 只缺 N3）；0 个 action 多于 tag。按 N 覆盖：N1 372/372、N2 243/344、N3 367/370、N4 230/239、N5 1/1。缺少动作的原版单位不少（如导弹/反坦克班的 N2 通常无 `[weapon,2]`），是否只是无开火特效/动画，还是引擎有回退，未知。
- 社区速查表：`1 = primary rifle`、`2 = AT`、`3 = CQC primary`、`4 = MG`；N=5 全库只有 Unit_Senke #19846 一处（tag5）。数据相关性：`AnimateOnlyOneSoldier=True` 的 584 个步兵挂载几乎全是 N2/N4（N2 344/344、N4 236/239、N3 3/370、N5 1/1、N1 0/372）——重武器通常只让一名士兵开火动画。
- **N 不是挂载序号，也不是 TTI 下标**。CHI_85_Riflemen 两座 TTI：`#48542=[#61442(tag1),#61443(tag3)]`、`#48543=[#61444(tag2),#61445(tag4)]`；模板 Actions 键是 1/2/3/4。2eme_REP 只有 tag1/3/4，模板也没有 `[weapon,2]`。
- 新增挂载：EffectTag 用新 N 时，主模板与副模板（以及该单位的 SubDepiction 子模板）都要补 `[weapon,N]`；单改挂载只会没动作/没 FX（作者指南 §3.7）。

### 5.2 与 TResourceAnimationMapHolder 的分工（一句话）

主/副模板的两个共享 operator 各自引一个共享 `TUnite_Gdc_AnimationFastAccessor` → `TMultipleResourceAnimationMapHolder` → `TResourceAnimationMapHolder`（62/110 或 62/110/16 项的 `TableString→TGfxDescriptorAnimation` 表）；这是 **operator 的 biped 动画状态查找**。班的 `BehaviourDescriptor.AnimationFastAccessor` 是另一条、372 个不同的链（例如 #61446→#82687）。两条链的数据类相同但对象不同，不要拿 Behaviour 的 accessor 去改 operator 的动画（反之亦然）；`#111242` 的 16 个 `*_special` 只挂在副模板 accessor 链上。

## 6. 典型样本全值

### 6.1 `Unit_CHI_85_Riflemen #18880` → holder **#48545**（主/副各 4 个 Actions，推荐模板）

| 层 | 值 |
|---|---|
| 单位 | #18880；CHI；Factory 6；Category 3；UnitMovingType 1；24 模块；ProductionYear 1983（GC 档） |
| GC | selector #22496（GroupeCombatController；Selection [#34407]）→ Default GC #35973；Behaviour #48544（NbSoldat=10） |
| **Holder #48545** | `GfxWeaponModel→carrier #61447`；`GfxSecondaryWeaponModel→carrier #61448`；`GroupDepiction→carrier #59219`；`DefaultMultiRenderTypeMaterialPack=TRAN[91]` |
| 主模板 #82688 | carrier 的 `DepictionTemplate`；`Selector→TLodSelector #94256`；`Operators=[#94255]`；`Actions` 4 条；`DepictionAlternatives` 4 条 |
| 主 high | descriptor **#95224**（`high`）→ mesh **#103652**（`UsefulnessMask 524290`，`GameData:/Assets/3D/Units/CHI/Infanterie/Zhanshi/Zhanshi_75.Ase2NdfBin`）；`AdditionalMaterialTags #103126` |
| 主 mid / low | descriptor **#95225**（`mid`）→ mesh **#103653**；**#95226**（`low`）→ mesh **#103654**；同 `FileName`/mask；`AdditionalMaterialTags #18565` |
| 主 none | descriptor **#94254**（共享；`RequireOthersSkeleton=True`，无 Mesh） |
| 主 operator | **#94255** `TCosmeticSkeletalAnimationOperatorDesc`：biped / STAND / accessor **#103129** / Torso **#103130** / Camera `TRAN[3] DefaultWorld` |
| 主 Actions | `[weapon,1]→TCompositeHappening #94301`；`[weapon,2]→#94319`；`[weapon,3]→#94303`；`[weapon,4]→#94304` |
| 副模板 #82689 | `Selector #94256`；`Operators=[#94263]`；同样 4 条 Actions（1→#94301、2→#94319、3→#94303、4→#94304） |
| 副 high/mid/low | descriptor **#95227**（high）→ mesh **#103655**；**#95228**（mid）→**#103656**；**#95229**（low）→**#103657**；`FileName=.../CHI/Infanterie/Zhanshi/Zhanshi_90_bazooka.Ase2NdfBin`（三档同文件、mask 524290；tags #103126/#18565/#18565） |
| 副 none / operator | none #94254；operator **#94263**（biped/STAND，accessor **#103138**，Torso #103130，Camera TRAN[3]） |
| 武器侧 | manager #35972（Salves 前 3 位 [20,6,10]、其余 −1）；TTI **#48542**=[#61442(tag1), #61443(tag3)]、**#48543**=[#61444(tag2), #61445(tag4)]；所以 tags 1/3/2/4 与模板 4 个键完全对上 |

### 6.2 `Unit_2eme_REP #18648` → holder **#47438**（无 tag2/`[weapon,2]`；副模型 Command_Squad）

- 单位 #18648；FR；Factory 3；25 模块（有新 CommandManager）；GC #34545；Behaviour #47436（NbSoldat=5）；主 carrier `#59217`→模板 `#81338`→`.../FR/Infanterie/2emeREP/2emeREP.Ase2NdfBin`；副 carrier `#59218`→`#81339`→`.../2emeREP/Command_Squad.Ase2NdfBin`；Group `#59219`→`#81340`；material TRAN 91。
- 主 #81338 / 副 #81339 的 Actions 都是 `[weapon,1]→#94257`、`[weapon,3]→#94258`、`[weapon,4]→#94259`（没有 `[weapon,2]`）；TTI 挂载 tags 1/3/4（3 条），一致。
- 两个模板的 operator 分别是 #94255→#103129、#94263→#103138；4 档 same file 等结构与 §6.1 相同。

### 6.3 `Unit_Riflemen #19752` → holder **#52883**（顶层 Actions 全空，4 个 SubDepiction 补全）

- US；NbSoldat=10；Factory 6；GC #40734。holder #52883：主 carrier `#69282`→模板 **#87160**；副 carrier `#69283`→模板 **#87161**；Group #59219→#81340；TRAN 91。
- 主 #87160、副 #87161：TLodSelector #94256、4 alternatives、1 operator（#94255/#94263）、各自 2 个 SubDepictions、**无 Actions 属性**（仅两个无 Actions 的 weapon 模板）。主/副 FileName 都是 `.../US/Infanterie/Riflemen/Riflemen.Ase2NdfBin`，`UsefulnessMask 524289`。
- 主 SubDepictions：**#98730**（Anchor `Arme_1`）→ #105514（M16，Actions `[weapon,1]→#94281`）；**#98731**（Anchor `Arme_1`）→ #105515（M16，`[weapon,3]→#94283`）。
- 副 SubDepictions：**#98735**（Anchor `Arme_2`）→ #105519（M72_LAW，`[weapon,2]→#94522`）；**#98736**（Anchor `Arme_1`）→ #105520（M60，`[weapon,4]→#94616`）。
- 4 个 SubDepiction 模板各只有 DepictionAlternatives(4)、Selector(#94256)、Actions(1 条)；TTI 挂载 tags 1/3/2/4 与上述四键完全对上。

### 6.4 `Unit_ITA_Alpini #19097` → holder **#49635**（主/副各带 1 个 SubDepiction；ITA 典型）

- NbSoldat=15；holder #49635：主 carrier `#63380`→模板 **#83838**；副 `#63381`→**#83839**；Group #59219→#81340。
- 顶层 #83838/#83839 的 Actions：`[weapon,2]→#96246`、`[weapon,3]→#96247`（主、副相同）。
- 主 SubDepiction `#96245`（Anchor Arme_1）→ 子模板 **#104180**（`BM59_TA.Ase2NdfBin`；`[weapon,1]→#108942`）；副 SubDepiction `#96251`（Anchor Arme_1）→ **#104185**（`MG42_59.Ase2NdfBin`；`[weapon,4]→#96314`）。
- 顶层+子合并正好是 {1,2,3,4}，对应 TTI 的 tags 1/2/3/4。#108942 是 23 个 ITA 子模板统一使用的“新”目标（不在顶层 107 个目标里）。

### 6.5 `Unit_Soldat_Allemand_Leger_SOLO #19862` → holder **#53386**（缺 `GfxSecondaryWeaponModel`）

- holder #53386 只有 3 个字段：`GfxWeaponModel→carrier #70223`→模板 **#87659**（`.../URSS/Infanterie/MotorStrelki/MotorStrelki.Ase2NdfBin`，Actions 仅 `[weapon,1]→#94281`）；`GroupDepiction→#59219`；`DefaultMultiRenderTypeMaterialPack=TRAN[91]`。**没有 GfxSecondaryWeaponModel**。
- 同型：Unit_Soldat_US_Leger_SOLO #19866 → holder #53410 → carrier #70248 → 模板 #87677 → `.../US/Infanterie/Riflemen/Riflemen.Ase2NdfBin`，Actions 仅 `[weapon,1]→#94281`。
- 两单位都只有 1 座 TTI / 1 条 tag1 挂载，但 `Behaviour.NbSoldatInGroupeCombat=10`；名称带 SOLO 是否意味着单模型外观、缺副字段是否由引擎回退，未知（TWMH-T3）。

### 6.6 `Unit_Senke #19846` → holder **#53305**（唯一 `[weapon,5]`）

- YUG；NbSoldat=2；Factory 10；GC #41213。holder #53305：主 carrier #70077→模板 **#87576**→`.../YUG/Infanterie/Senke.Ase2NdfBin`；副 #70078→**#87577**→`Senke_sniper.Ase2NdfBin`；Group #59219→#81340。
- 主、副 Actions 都是 `[weapon,1]→#94281`、`[weapon,3]→#94283`、`[weapon,4]→#98984`、`[weapon,5]→#98985`；tags 1/3/4/5（4 条挂载）。`[weapon,5]` 全库只在主、副这两张表里各 1 条。

## 7. 怎么用 / 怎么改（给编辑器的操作顺序）

1. **进入**：`单位 → Modules['GroupeCombat'] 的 TModuleSelector → Default 的 TGroupeCombatModuleDescriptor → GfxWeaponModels → TWeaponModelHolder → {GfxWeaponModel | GfxSecondaryWeaponModel | GroupDepiction} carrier → DepictionTemplate → DepictionAlternatives → TDepictionDescriptor → MeshDescriptor → TResourceMultiMaterialMesh.FileName`。若模板有 `SubDepictions`，同时展开 `TSubDepiction.Anchor/Depiction`。
2. **换整套兵员造型**：克隆 holder（可只克隆要改的那条 carrier/模板链）→ 克隆模板 → 再克隆它的 descriptor/mesh（或至少在高/中/低三档的 mesh 上改 `FileName`）。只把 carrier 的 `DepictionTemplate` 改指另一已有模板也能换，但从此共享另一模板。要把新 `.Ase2NdfBin` 放进资源包才看得到。
3. **只换主模型**：改 `GfxWeaponModel` 所指模板的 high/mid/low 三个 `FileName`（一样不能漏档）；带 SubDepictions 的班要同时确认枪/MG 子外观是否还匹配。
4. **只换军士/第二模型**：改 `GfxSecondaryWeaponModel` 链；不要为了“多一把枪”改这里。改副模型的 `SubDepictions` 会影响其挂枪。
5. **换外观动画**：`TDepictionTemplate.Operators → TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor`；必须连 operator→accessor→multiple→resource map holders 克隆。若只改 `DefaultAnimationKey`，它只是 TableString（STAND），可以克隆 operator 单试。不要混用 `BehaviourDescriptor.AnimationFastAccessor`（那是班行为状态动画，另一个对象）。
6. **加/改武器表现**：先在 `WeaponManager → TTI → TMountedWeaponDescriptor.EffectTag` 找到 `weapon_effet_tagN`（N 必须 1..），再到本班主、副模板（以及 SubDepiction 子模板）的 Actions 中保持 `["weapon","N"]`。新增 N 时两个顶层模板都要加；若该班有子外观，还要考虑子模板/子网格。别改成车辆的 `[weapon_effet_tagN,tir,槽]` 三键。
7. **改兵员数**：不在本类；`BehaviourDescriptor.NbSoldatInGroupeCombat`（2/5/10/15）+ 相应 Damage 的 `MaxDamages`。本类只有两条兵员模板，没“数量”字段。
8. **不要用的修改**：不要原地改 GroupDepiction 的共享链、TRAN 91、TLodSelector #94256、operator #94255/#94263、actions #94301 等共享目标、#94254、#103126/#18565；不要认为 holder 有 debug 名；不要用 `core/deep_clone.py` 期待独立外观（`CLONE_CLASSES` 不含本类/GC/TTI）。

## 8. 坑（按重要性）

1. **名字误导**：不放武器数值、不是枪模型；步兵 `GfxWeaponModels` 才是入口，GC 里是**单个** ObjectReference。全库入边只有 GC 的 372 条。
2. **`GfxSecondaryWeaponModel` 不是副武器**：是第二兵员/军士模型（社区说法）。主副是两套完整外观模板；武器在 manager/TTI/挂载。6 个单位主副 FileName 相同（包括 US Riflemen）；不要根据字段名去配第二把枪。
3. **缺副模板**：holder #53386/#53410 只有 3 个属性（SOLO 单位 #19862/#19866）；属性数 370×4 + 2×3。不要以为 4 个字段全填。
4. **无 debug 名**：372 个 holder 都没有 `ClassNameForDebug`/`_ShortDatabaseName`；只能按 id 或从 GC 进。
5. **共享清单**：TLodSelector #94256（本链 803 模板）、descriptor #94254（803）、tags #103126/#18565、operator #94255/#94263、Torso #103130、accessors #103129/#103138、multiple #108710/#108717、resource maps #111227/#111228/#111240/#111241/#111242、108 个 action 目标（#94301 270 次…）、GroupDepiction 链（#59219/#81340/#18562/#81200/#94137/#94264）、TRAN 91、#103126。改前 clone。
6. **独享对象**：holder、主/副 carrier/模板、2,409 个 alt descriptor/mesh 都是本链 1:1；但共享子对象仍多。别因为“模板独享”就原地改 operator/action/selector。
7. **TLodSelector #94256**：阈值 20000/125000/250000，键 high/mid/low/none，全链 803 模板共用；单位/口径未证实。改它前 clone（`#94256` 全库 828 模板共用）。
8. **三档同文件**：high/mid/low 的 `FileName` 全都一样（0 例外），只靠 descriptor/mesh 对象和 high 的 `dualquaternion` 标签区分；只改 high 的 FileName 会造成中/低档还是旧模型。一个 TLod 模板的 3 个子外观 descriptor/mesh 对象唯一（入边 1），但与别的模板会共享同一 `.Ase2NdfBin` **文件路径**（主 261/副 326/子 16 个不同名）。
9. **none 共享**：每模板第 4 个 descriptor 是 `#94254`（`RequireOthersSkeleton=True`，无 mesh），被本链 803 模板共享；不能按模板改它。
10. **Actions 键格式**：`List<TableString> ["weapon","N"]`，N 是数字字符串且**仅 1..5**；不是 `weapon_effet_tagN`、不是 int、不是车辆三键。全 2,363 条键都是这个格式。
11. **动作目标共享**：顶层 107 目标、加子模板 108；#94301/#94303 各 270 次引用；#99034 被 4 个 Soldat 单位的 8 个模板用 `[weapon,3]`（TSequencingActionHappening→TActionDescriptorLaunchEffetOnSousMobile #105679）。改 action 子树先 clone 目标及子树。
12. **EffectTag↔N 不是序号**：CHI 两座 TTI 挂载 tag1/tag3 后 tag2/tag4；2eme_REP 无 tag2/无 action2。加挂载/改 tag 不改 Actions 只会没表现；补动作必须在主、副（及 SubDepiction）都补。
13. **230/142 只是顶层口径**：加上 SubDepiction Actions 才是 **265 相等 / 107 子集**（缺 N2 101、N4 9、N3 3；0 反例）。缺动作原版不少（N2 导弹班常见），不一定是坏数据；是否引擎回退待测。
14. **别漏 SubDepictions**：59 个顶层模板（main 46/副 13）→61 子模板；只在 ITA/SA/US 的 46 个班。子模板只有 3 属性（无 Operators/无 SubDepictions），是 Arme_1（60）/Arme_2（1）骨骼上的枪/MG/LAW。**Unit_Riflemen #19752 的主副顶层 Actions 为空，四键全在 4 个子模板里**（#105514/#105515/#105519/#105520）。判断“有没有动作”必须把子模板扫进来。
15. **ITA/SA 的主网格常不带枪**：只换主模板不处理子外观可能空手/叠枪；删 SubDepiction 可能让枪消失；Anchor 骨骼名写错的表现未知。
16. **GroupDepiction**：不是第三模型，是 372 个共享的空 `Rien.Ase2NdfBin` 模板 + `TDebugDepictionSelector` + 移动声音 operator #94264；无 Actions。全链共享；语义未知，别原地改。
17. **material pack**：全 372 = TRAN 91 FIN（唯一使用 TRAN 91 的地方），与 CHI/FR/US 等国籍无关；同名字段在 TApparenceModel 全 TRAN 90 CHI。疑似占位，不要当实际国旗/涂装，别改。
18. **动画双链**：holder 的 operator accessor（主 #103129 副 #103138，共享）与每班 Behaviour.AnimationFastAccessor 是两套。改 operator/accessor/multiple/map 影响 372/370 个模板；副模板多 16 个 `*_special` 键在 #111242（主链无）。
19. **`AnimateOnlyOneSoldier`**：不是本类字段；584/1,326 个步兵挂载为 True，N2 344/344、N4 236/239——重武器一般只让 1 人播开火动画。不要把它当成“副模板=Sergeant”的硬证据/映射。
20. **deep_clone 不包含外观**：`core/deep_clone.py` 的 `CLONE_CLASSES` 没有 `TWeaponModelHolder`、`TGroupeCombatModuleDescriptor`、`TTurretInfanterieDescriptor`，克隆单位后 `GC.GfxWeaponModels` 仍指原 holder → 原模板/网格。要独立外观必须手工 clone 整链。
21. **资源路径**：`MeshDescriptor.FileName` 只是路径；新网格不在 mesh_all.spk/纹理包中会静默无模型。改对象级 mesh 的 FileName 可只影响一模板，改共享 `.Ase2NdfBin` 文件本身会波及所有引用该路径的模板/单位。

## 9. 未知项与实验规格

**open_questions（详见 JSON）**

- 主/副模板如何分配兵员？社区说主=clones、副=Sergeant；数据无计数/角色字段。实际 1 名军士 + N−1 名普通兵，还是重武器手各 1？`AnimateOnlyOneSoldier` 与副模型的关联也未证。
- 6 个单位主副 FileName 相同（US Riflemen #19752、Fernspaher #49289、RBS_70_Mk2_NO #52567、Soldat ×3）；副模板此时还有何独立作用（16 个 `*_special` 键）？
- GroupDepiction 及 372 共享的 Rien 空模板为什么存在？移动声音 operator 是否被读？material pack 全 FIN 是否占位？两者是否真的有任何运行时效果？
- 引擎如何合并顶层模板与 SubDepiction 的 Actions？原版无重复键，优先级/回退未知。
- 107 个单位的 EffectTag 后缀没有对应 `[weapon,N]`（N2 101、N4 9、N3 3）时，是“只缺特效/动画”还是另有回退？
- TLodSelector 阈值 20000/125000/250000 的单位/口径；三档同模型路径时画面到底差什么（`dualquaternion` 是否改变渲染）？
- 缺副字段的 2 个 SOLO 单位是否由引擎回退到主模型？补回会怎样？
- SubDepictions 仅 46 个班（ITA/SA/US）；是历史建模（主网格无枪）还是功能需要？为什么 ITA 用新目标 #108942 而 SA 用 #95084？
- 副模板多出的 16 个 `*_special` 键是否真被 Sergeant/重武器手用？两条动画链的覆盖关系？
- 对象级 mesh 唯一 ≠ 文件路径唯一：改 `FileName` 后缓存/资源打包是否有隐藏联动（未测）。

**实验规格（全部 `not_run`，交 lead 统一测试通道）**

| id | 内容 |
|---|---|
| TWMH-T1 | 克隆 #18880 主模型全链（holder/carrier/#82688/3 descriptors/3 meshes），把 high/mid/low 的 FileName 一起换成 2emeREP 模型；验证只改该班普通兵、副/组/动作不变 |
| TWMH-T2 | 主/副模型换成可区分网格，数 10 名兵员中主副各几人、确认是否有 1 名 Sergeant；记录开火模型与 N1/3 vs N2/4 |
| TWMH-T3 | #19862（#53386 只有 3 字段）补 GfxSecondaryWeaponModel（克隆 carrier/模板），或普通班删该字段；看回退/报错/模型数 |
| TWMH-T4 | #19752 子模板 #105515 的 `[weapon,3]` 删/改；看 N3 特效是否只缺这一个，其余三键仍正常（验证 SubDepiction Actions 生效） |
| TWMH-T5 | Unit_ANZ_MILAN #18691（#47661；缺 `[weapon,2]`）分别给主/副/两边加 `[weapon,2]`→已有目标；看开火表现是否需要两边 |
| TWMH-T6 | 克隆 holder 改 GroupDepiction 到可见 carrier；另把 material pack 从 TRAN 91 换 90/92；看是否出现额外模型/材质变化 |
| TWMH-T7 | 克隆 #94256 改阈值（2000/5000/10000），并把 mid/low FileName 换成另一模型；看距离切换与 LOD |
| TWMH-T8 | 克隆 #94255 operator + #103129/#108710 链，换 accessor 为 #103138 或改 DefaultAnimationKey；验证动画分工与 16 个 `*_special` |
| TWMH-T9 | 克隆 #82688 与 #94301（270 个模板共用），只改克隆目标的 SubHappenings；验证只影响该班 N1，必须连子树 clone |

## 10. 证据与来源（摘要）

**数据重算（只读 `data/ndf/everything.ndfbin`，core/ndf.py + core/ndf_explore.Model，126,019 对象 / 375 类）**

- 372 个实例、class_id 147、prop id 873–876；属性数 4:370 + 3:2；无 debug 名；`GfxSecondaryWeaponModel` 370/372（fill 0.995）与 `schema_reference.json` 一致。
- 入边 372 条全来自 GC.GfxWeaponModels、每 holder 1 条；372 个 GC ↔ 372 个无 ApparenceModel 的步兵单位（18648–20211，UnitMovingType 1，Category 3）1:1；23 国、Factory 6:294/10:55/3:23、NbSoldat 2:79/5:85/10:172/15:36、24/25 模块 349/23。
- 1,114 条出边 → 743 distinct carrier → 743 distinct 模板；主/副 742 模板；Group 1。
- 742 主/副模板：4 alternatives、TLodSelector #94256、1 operator、2 个 operator 对象（#94255×372 / #94263×370）、Actions 顶层 2,302 条/107 目标（TComposite 2,294 条+ #99034 8 条）；主/副 370/370 键集与目标相同。
- 61 个子模板（59 父模板、46 单位）：只有 3 属性、各 1 条 `[weapon,N]`、16 个枪/MG 网格文件；合并后 Actions 2,363 条/108 目标，N=1:696、2:485、3:733、4:447、5:2。
- EffectTag：1,326 个步兵挂载，后缀 N 1:372、2:344、3:370、4:239、5:1；顶层 230 相等/142 子集，合并子模板 265/107；0 个 action-only。
- 2,409 个 TResourceMultiMaterialMesh 全部唯一（入边 1）；主 261/副 326/子 16 个不同 FileName；descriptor 2,410 distinct，none #94254 共享 803 模板；high tags #103126（`dualquaternion`）803 次 / #18565 1606 次。
- 动画链：#103129→#108710=[NULL,#111227(62),#111228(110),NULL]；#103138→#108717=[NULL,#111240(62),#111241(110),#111242(16 个 `*_special`)]；与 Behaviour accessor 链分开。
- GroupDepiction → #59219→#81340（Rien，3 属性，无 Actions，#94264 MovementSound，#18500 sound）；material pack 全 TRAN 91 FIN（全库唯一消费者）。
- 特殊：#53386/#53410 缺副；Unit_Riflemen #19752 主副无 Actions、4 子模板补 1/2/3/4；Unit_Senke #19846 唯一 `[weapon,5]`；6 单位主副同文件。

**来源**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` 的 TWeaponModelHolder；`data/reports/schema_classes.json`。
- 旧浅层：[03-visual.md](../03-visual.md)（carrier / TDepictionTemplate / GroupDepiction Rien / material pack 对照）、[06-misc.md](../06-misc.md) §TGroupeCombatModuleDescriptor、[00-overview.md](../00-overview.md)。
- 深档交叉：[TGroupeCombatModuleDescriptor.md](TGroupeCombatModuleDescriptor.md) §2.4–2.5/§4（本档补 61 条 SubDepiction Actions，更新 265/107 口径）、[TTurretInfanterieDescriptor.md](TTurretInfanterieDescriptor.md)、[TDepictionTemplate.md](TDepictionTemplate.md)、[TTimelyReceiverFactoryCarrier.md](TTimelyReceiverFactoryCarrier.md)、[TResourceAnimationMapHolder.md](TResourceAnimationMapHolder.md)、[TApparenceModelModuleDescriptor.md](TApparenceModelModuleDescriptor.md)、[TDepictionDescriptor.md](TDepictionDescriptor.md)、[TMountedWeaponDescriptor.md](TMountedWeaponDescriptor.md)。
- 指南：[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.7/§4.4–4.5/§8；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.2、§5.1；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md)。
- 社区：[TK3600's cheat sheets（镜像）](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets) — “GroupeCombat > GfxWeaponModels；GfxWeaponModel is for the clones；GfxSecondaryWeaponModel is for the Sergeant；Actions 4 effects: 1 primary rifle, 2 AT, 3 CQC primary, 4 MG”（2026-12-21 抓取）。
- 社区检出但无本类字段：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`、`units.md`；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md`；web_search 关键词未找到 GroupDepiction / DefaultMultiRenderTypeMaterialPack 的其它说明。
- 旁证：`archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h`、`GraphEquivalence.h`；`archive/shelved/reverse_engineering/re_rtti.txt`；`archive/shelved/projects/editor/zh_labels.json`（中文标签）。
- 全文 24 条来源与 17 条 evidence 在 [JSON 档案](../../../data/modules/deep/TWeaponModelHolder.json) 中。
