# TGroupeCombatModuleDescriptor · 战斗班组表（深度档案）

| 项 | 值 |
|---|---|
| 类名 | `TGroupeCombatModuleDescriptor`（战斗班组模块 / 步兵班“总成”） |
| 规模 | **372** 个实例（id 34545–43142；class_id 115；prop id 650–658）；**9** 个声明属性，无未声明属性 |
| 状态 | `needs_test`（档案完成；10 条实验规格全部 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（结构 / 引用 / 取值全部由 data 重算）；引擎运行时语义 = 推测/未测，逐处标注 |
| 档案 JSON | [TGroupeCombatModuleDescriptor.json](../../../data/modules/deep/TGroupeCombatModuleDescriptor.json) |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-groupecombat` · 2026-12-21 |

## 0. 一句话

**步兵班的“总成”**：372/372 都是没有 `ApparenceModel` 的步兵单位（`UnitMovingType=1`、`Category=3`），T-34 不用。它一面握住**行为/兵员数**（`BehaviourDescriptor`→`TUniteBehaviourDescriptor`）和**模型与开火动作**（`GfxWeaponModels`→`TWeaponModelHolder`），一面用 `GfxPorteur`/`GfxPorteurGhost` 接贴地/物理配置，用四个字符串把 **Position / WeaponManager / Cadavre / Damage** 四个单位模块槽缝起来。

## 1. 它是什么、引擎何时用它

**入口是 selector，不是直挂。** `TUniteAuSolDescriptor.Modules["GroupeCombat"]` 的值是一个 `TModuleSelector`：`ControllerName = "GroupeCombatController"`、`Selection = [#34407]`（共享 filter，`Condition #47302` = `ParamEquals_Integer(ParamId=11, ParamValue=1)`，无 Descriptor）、`Default` → 本类。372 个步兵单位各有一个私有 selector（372 个不同）与一个私有 GC（372 个不同），**selector 的入边 372 条全部来自各自单位的 `Modules` 表项，互不共享**。全库没有其它类用 ObjectReference 指向本类。

**它是为什么服务的（数据能证明的部分）。**

- `BehaviourDescriptor` → `TUniteBehaviourDescriptor`：步兵班的程序化战斗行为（兵员数、散布/开火概率、噪声、跳伞/落下、动画访问器等 46 个字段）。
- `GfxPorteur` / `GfxPorteurGhost` → `TGfxDescriptorPorteur`：**不是模型**，是只有 5 个 Bool/短名字段的贴地/物理/声音槽配置（详见 §2.3、§6）。
- `GfxWeaponModels` → **单个** `TWeaponModelHolder`：步兵没有 `ApparenceModel`，所以身体模型、组长模型、LOD、骨骼动画 operator、开火动作 `Actions` 全从这个 holder 进。
- 四个 `TableString`（`PositionModule`/`WeaponManagerModule`/`CadavreModule`/`DamageModule`）：372/372 恒为 `Position`、`WeaponManager`、`Cadavre`、`Damage`，是**同单位 `Modules` 表的键名**，把班里剩下的四个槽接到 GC 上。
- `ControllerName`：与 selector 同名的控制器分派名，372/372 = `GroupeCombatController`。

样本链（`Unit_CHI_85_Riflemen #18880`，全部数字为本轮从 `everything.ndfbin` 重算）：

```text
Unit_CHI_85_Riflemen #18880  (TUniteAuSolDescriptor; 24 modules; Factory 6, Category 3, UnitMovingType 1)
└─ Modules["GroupeCombat"] → TModuleSelector #22496
   │  ControllerName="GroupeCombatController"; Selection=[#34407]; Default=#35973
   └─ TGroupeCombatModuleDescriptor #35973   (9 字段全填)
      ├─ BehaviourDescriptor #48544  → TUniteBehaviourDescriptor  (NbSoldatInGroupeCombat=10)
      ├─ GfxPorteur #47437           → TGfxDescriptorPorteur GfxPorteurUniteTerrestreInfanterie   (372 全共享)
      ├─ GfxPorteurGhost #18532      → TGfxDescriptorPorteur GfxPorteurUniteTerrestreGhost        (372 + 全局常量)
      ├─ GfxWeaponModels #48545      → TWeaponModelHolder
      │   ├─ GfxWeaponModel #61447            → carrier → TDepictionTemplate #82688 → Zhanshi_75.Ase2NdfBin
      │   │                                     Actions: [weapon,1..4] → #94301/#94319/#94303/#94304
      │   ├─ GfxSecondaryWeaponModel #61448   → carrier → TDepictionTemplate #82689 → Zhanshi_90_bazooka.Ase2NdfBin
      │   │                                     Actions: [weapon,1..4] 同上
      │   ├─ GroupDepiction #59219            → carrier #59219 → #81340 → Rien.Ase2NdfBin (无 Actions; 372 全共享)
      │   └─ DefaultMultiRenderTypeMaterialPack = TRAN 91 CommonTexture_MotherCountryFlag_FIN
      ├─ PositionModule "Position"            → Modules["Position"] #21010 → Default #34553; Selection #34538(P11=1)→#47429
      ├─ WeaponManagerModule "WeaponManager"  → #22495 → manager #35972 → TTI #48542/#48543 → 挂载 #61442..#61445
      ├─ CadavreModule "Cadavre"              → #21003（无 Default）→ filter #34549(P11=1) → #47439 TModernWarfareCadavreModuleDescriptor
      └─ DamageModule "Damage"                → #21024 → TModernWarfareDamageModuleDescriptor #34567 (MaxDamages 10)
```

### 不是“战斗群”，也不属于 T-34

- **GroupeCombat = 步兵班（squad）**，不是 `TCompanyUnitModuleDescriptor` 的公司/战斗群编成（后者管 Max/初始公司规模、合并半径、公司模块表）。本类没有编成/合并相关字段。
- **T-34 不用它**：`Unit_T34_85M #19914` 的 25 个模块里有 `ApparenceModel`、`WeaponManager`、`Cadavre` 等，**没有 `GroupeCombat`**；它的两座炮塔是 `TTurretTwoAxisDescriptor #53659/#53660`。本类 372 个对象全在步兵链上，与 T-34 子图无交集。
- 372 个 GC 单位 == `UnitMovingType=1` 的 372 个 == 无 `ApparenceModel` 的 372 个 == `WeaponManager.TurretDescriptorList` 含 `TTurretInfanterieDescriptor` 的 372 个（四集合完全相等）；23 国、`Category=3` 全同；`Factory` 6:294（步兵）/ 10:55（侦察）/ 3:23（后勤；23 个指挥班，正好=带 `CommandManager` 的 23 个、模块数 25 的 23 个）。其余 349 个单位 24 个模块。全库 2,204 个 `TUniteAuSolDescriptor` 中只有这 372 个用本类。

### 与 `TTurretInfanterieDescriptor` 的分工（两张表在同一个单位里但不相交）

| 方面 | `TGroupeCombatModuleDescriptor`（本类） | `TTurretInfanterieDescriptor` |
|---|---|---|
| 所在链 | `Modules["GroupeCombat"]` → selector → Default | `Modules["WeaponManager"]` → manager → `TurretDescriptorList[]` |
| 实例 | 372（每步兵 1 个，互不共享） | 744（368×2 座、2×1 座、2×3 座；1326 条挂载） |
| 管什么 | 行为/兵员数、班模型+动作、GfxPorteur*、四个槽键名 | 武器组容器：`MountedWeaponDescriptorList`；不管模型/行为/兵员 |
| 对象引用 | **不引用**任何 manager/TTI/mount/ammo；只有 4 个 ObjectRef 字段 | 只引用 `TMountedWeaponDescriptor` |
| 数据扣合 | `WeaponManagerModule="WeaponManager"` 槽键；`EffectTag` 的数字后缀 N ↔ 本类 holder 模板 Actions 的 `[weapon,N]` | `TMountedWeaponDescriptor.EffectTag` 的来源；`Ammunition`、`SalvoStockIndex`、`Salves[29]` 也在这一侧 |
| 数字 | `NbSoldatInGroupeCombat` 在 `BehaviourDescriptor` 上 | 座数 1/2/3 与挂载数、兵员数无固定对应（见 §2.2） |

> 结论：**武器侧看不出模型，模型侧不存武器**。把一条挂载挂上去不会自动多出拿枪模型/枪口动作；把模型换掉也不会改变伤害/射程。唯一让两边“对上”的是 `EffectTag` 后缀 → `[weapon,N]` 的键（§2.5）。

## 2. 字段全表（9 个声明属性）

> 填充数、去重数、id、取值均按 `core/ndf.py` 解析 `data/ndf/everything.ndfbin` 重算；与 `schema_reference.json`（372 对象、9 props、全部 372/372）一致。prop id：ControllerName 650、BehaviourDescriptor 651、GfxPorteur 652、GfxPorteurGhost 653、GfxWeaponModels 654、PositionModule 655、WeaponManagerModule 656、CadavreModule 657、DamageModule 658。

| # | 属性 | 类型 | 填充 | 含义 | 典型值 / 数据 |
|---:|---|---|---:|---|---|
| 1 | **`ControllerName`** | TableString | 372/372 | 控制器分派名；selector 与描述符各写一份同名 | 全 = `GroupeCombatController`（唯一取值） |
| 2 | **`BehaviourDescriptor`** | ObjectRef → `TUniteBehaviourDescriptor` | 372/372 | 班行为 46 字段；**`NbSoldatInGroupeCombat` 在这里** | 372 个不同（id 47436–55058，各 1 入边）；44/46 字段全班同值，只有兵员数与 `AnimationFastAccessor` 变；兵员 2:79 / 5:85 / 10:172 / 15:36 |
| 3 | `GfxPorteur` | ObjectRef → `TGfxDescriptorPorteur` | 372/372 | 地面载体（贴地/物理/声音槽）配置，**不是模型** | 全 → `#47437 GfxPorteurUniteTerrestreInfanterie`（仅 CreeSoundSlot=True） |
| 4 | `GfxPorteurGhost` | ObjectRef → `TGfxDescriptorPorteur` | 372/372 | 幽灵用的同款地面载体配置 | 全 → `#18532 GfxPorteurUniteTerrestreGhost`（4 个 Bool 全 True）；全库入边 373（另 1 条来自 `TBaseUniteConstantes`） |
| 5 | **`GfxWeaponModels`** | ObjectRef → `TWeaponModelHolder`（单个，不是 List） | 372/372 | 步兵唯一外观入口：普通兵/组长模型、LOD、operator、Actions | 372 个不同 holder（id 47438–55059）；GfxWeaponModel 372 套、GfxSecondaryWeaponModel 370 套；GroupDepiction 372 个全共享；见 §2.4 |
| 6 | `PositionModule` | TableString | 372/372 | 单位 `Modules` 的槽键名（不是引用） | 全 = `Position`；2 个 selector（#21010/#20993；Default #34553 / #34539）；两者 Selection=#34538（P11=1）→ 覆盖件 `#47429`（全 372 共用） |
| 7 | `WeaponManagerModule` | TableString | 372/372 | 单位 `Modules` 的槽键名；指到武器管理器 | 全 = `WeaponManager`；372 个单位各有私有 selector → 372 个 manager → 744 TTI / 1326 挂载 |
| 8 | `CadavreModule` | TableString | 372/372 | 单位 `Modules` 的槽键名；指到尸体/残骸模块 | 全 = `Cadavre`；372 个共用 selector `#21003`（**无 Default**）→ filter `#34549` → `#47439`；`ModulesToSteal` 含 `GroupeCombat` |
| 9 | `DamageModule` | TableString | 372/372 | 单位 `Modules` 的槽键名；指到伤害/血量模块 | 全 = `Damage`；4 个共享 selector → 4 个 descriptor；`MaxDamages` 恰=人数（2/5/10/15） |

### 2.1 实例、唯一性、入边（逐对象重算）

- **372 个实例**：class_id=115，id 34545–43142；每个对象恰好 9 个属性，全部 372/372 有值；**没有未声明属性，也没有 `_ShortDatabaseName` / `ClassNameForDebug`**（所以对象页/面包屑只能用单位名，如 `Unit_CHI_85_Riflemen`）。
- **入边唯一**：递归扫描全库 126,019 个对象的所有 ObjectReference（含 List/Map/MapList 内嵌）→ 指向本类的共 **372 条，全部是 `TModuleSelector.Default`**；372 个 selector 各 1 条、互不重复。没有其它类/字段指过来（字符串 `GroupeCombat` 另见 `#47439.ModulesToSteal` 与 unit Modules 键，不是 ObjectReference 边）。
- **372 个 selector**：全部只有 `ControllerName` / `Selection` / `Default` 3 个属性；`ControllerName` 全 `GroupeCombatController`；`Selection` 全 `[ #34407 ]`；**无 `InitStage`**。`#34407` 是共享 `TModuleSelectorFilter`（`Condition=#47302`；无 Descriptor），`#47302` = `TModuleSelectorCondition_ParamEquals_Integer(ParamId=11, ParamValue=1)`。`#34407` 被全库 4,927 个 selector 共用，**不要改**。
- **selector → 单位**：这 372 个 selector 各自只被一个 `TUniteAuSolDescriptor.Modules["GroupeCombat"]` 引用（372 条）；有 GC 的 372 个单位（id 18648–20211）各恰好 1 个 GroupeCombat 槽、1 个 GC。没有 selector 共享，也没有未用的 GC。
- **没有直挂**：372/372 都经 selector；原版没有把 GC 直接作为 `Modules` 值的先例。
- **`Selection` 的条件**：`ParamId=11` 是共享 filter 的条件轴（1/2 的语义全库未解释，旧文档只说“场景/上下文”）。GC 的 `Selection=[#34407]` 是 `Condition #47302 = P11=1`、无 Descriptor 的共享 filter；按原版“无 Descriptor 的 filter 未命中就落回 Default”的惯例，它可能只是上下文门控，是否“只在 P11=1 生效”数据不能区分。同一 `#34407` 也用于 TypeUnit/CompanyUnit 等 4,927 个 selector，动它会全局波及。

### 2.2 `BehaviourDescriptor`：372 个对象，但 46 个字段里只有 2 个在变

- 372 个 `TUniteBehaviourDescriptor`（id 47436–55058）各只有 1 条入边（来自 GC），每个 46 个字段都填满（372/372）。
- 逐字段比较 372 个实例：**44 个字段只有 1 个取值**（完整表见附录 A）；例如 `Dispersion=150.0`、`DispersionMax=187.5`、`NbBullet=7`、`FiringUnitRatio=0.6`、`OnHitProbaNormalWeapon=0.06`、`OnHitProbaOtherWeapon=0.01`、`TirEmptyFrames=4`、`GrenadeFXDelay=1.8`、`SoldatsDistanceMin=500`、`ProbaTirUp=0.7`、`ProbaTirDown=0.2`、`ProbaTireDeplacement=0.1`、`RegroupSpeed=400`、`UpProba=0.4`。
- **只有 2 个字段变化**：
  - `NbSoldatInGroupeCombat`：**2:79、5:85、10:172、15:36**（总和 372）。
  - `AnimationFastAccessor`：372 个不同 → `TUnite_Gdc_AnimationFastAccessor` → `ResourceAnimationHolder` → `TMultipleResourceAnimationMapHolder`（372 个不同；列表内是 `t_course/b_course/...` 等资源剪辑）。该类全库 399 个 accessor = 被 Behaviour 引用的 372 个 + 被 `TCosmeticSkeletalAnimationOperatorDesc` 引用的 27 个（两类不交；后者含模板 operator 用的 `#103129/#103138`）；每个 accessor 有唯一 holder（全库 `TMultipleResourceAnimationMapHolder` 400 个）。

**兵员数与 Damage、TTI、挂载数的交叉表**（数据事实；不表示因果）：

| NbSoldat | 单位数 | Damage selector → descriptor（MaxDamages） | TTI 座数分布 | 挂载数分布 |
|---:|---:|---|---|---|
| 2 | 79 | `#21321` → `#34848`（2.0） | 2 座 ×79 | 3:71、4:8 |
| 5 | 85 | `#20997` → `#34543`（5.0） | 2 座 ×85 | 3:54、4:31 |
| 10 | 172 | `#21024` → `#34567`（10.0） | 1 座 ×2、2 座 ×168、3 座 ×2 | 1:2、3:26、4:144 |
| 15 | 36 | `#22308` → `#35801`（15.0） | 2 座 ×36 | 3:5、4:31 |

- 4 个 Damage descriptor 的 `CommonDamageDescriptor` 全是 `#47434`；`MaxDamages` 与 `MaxHPForHUD` 成对同值（2/5/10/15）。**只改 `NbSoldatInGroupeCombat` 不会改 Damage**。
- TTI 座数 1/2/3 与兵员数无固定对应：10 人班既有 1 座（2 个 SOLO）也有 3 座（2 个 US 单位）；2 人班都是 2 座。兵员数也不等于挂载数。

**动画 operator 的另一套 accessor（别混淆）**：742 个步兵武器模板（372 主 + 370 副）各有 1 个 `TCosmeticSkeletalAnimationOperatorDesc`（`OperatorId="biped"`、`DefaultAnimationKey="STAND"`、Torso 等），**全部**引用 2 个共享 `TUnite_Gdc_AnimationFastAccessor`：`#103129`（主模板 372 次）/ `#103138`（副模板 370 次）。它们与 `BehaviourDescriptor.AnimationFastAccessor` 的 372 个不是同一批对象（GC-T1 只需改 Behaviour 侧；改模板 operator 的共享 accessor 会影响 372/370 个模板）。

### 2.3 `GfxPorteur` / `GfxPorteurGhost`：不是 3D 外观

`TGfxDescriptorPorteur` 全库 **14 个 / 5 个声明字段**：`PlaqueSurLeSol`（4）、`AligneSurLeSol`（3）、`CreeSoundSlot`（13）、`AlwaysTeleportASAP`（4）、`_ShortDatabaseName`（14）。**这个类没有任何 mesh/template 引用**。同名字段在 `TPositionModuleDescriptor` 里也出现（`GfxDescriptorPorteur` → 地面/贴地/物理配置；`TPositionModuleDescriptor` 档案 §6.6 把它归为“表现/相机”组，并引 ResidentMario 手册“links to a module containing information of interest to the physics engine”。旧 `06-misc`/`UNIT_SCHEMA` 的“步兵载体名称 / 幽灵载体外观”是直译，别读成模型）。

| 字段 | 指向 | 目标对象字段 | 入边 |
|---|---|---|---|
| `GfxPorteur` | `#47437` `GfxPorteurUniteTerrestreInfanterie` | `CreeSoundSlot=True`（其余 3 个 Bool 未写） | 372，全来自 GC.GfxPorteur（唯一来源） |
| `GfxPorteurGhost` | `#18532` `GfxPorteurUniteTerrestreGhost` | `PlaqueSurLeSol=True`、`AligneSurLeSol=True`、`CreeSoundSlot=True`、`AlwaysTeleportASAP=True` | 373 = 372 个 GC.GfxPorteurGhost + 1 个 `TBaseUniteConstantes.GfxPorteur_Ghost_UniteTerrestre` |

- `#47437` 不在 `TBaseUniteConstantes` 里；`#18532` 同时是全局“地面单位幽灵载体”常量。**两者被 372 个单位共用，原地改就是改全部步兵**。
- `GfxPorteurGhost` 与 `GhostManager`（0 Default、P11=2 → `TGhostManagerDescriptor #47334`，2,227 个单位共用一个 selector）**没有对象引用关系**；是否只为同一上下文服务未测。

### 2.4 `GfxWeaponModels` → `TWeaponModelHolder`：模型、LOD 与动作

`GfxWeaponModels` 是**单个 ObjectReference**（名字复数但类型不是 List）。372 个 `TWeaponModelHolder`（id 47438–55059）全不同，每个只被 1 个 GC 引用。holder 4 个字段：

| holder 字段 | 有值 | 去重 / 共享 | 样本（CHI_85_Riflemen #48545） | 样本（2eme_REP #47438） |
|---|---:|---|---|---|
| `GfxWeaponModel` | 372/372 | 372 carrier → 372 个不同 `TDepictionTemplate` | carrier #61447 → 模板 #82688 → `GameData:/Assets/3D/Units/CHI/Infanterie/Zhanshi/Zhanshi_75.Ase2NdfBin` | carrier #59217 → 模板 #81338 → `.../FR/Infanterie/2emeREP/2emeREP.Ase2NdfBin` |
| `GfxSecondaryWeaponModel` | **370/372** | 370 carrier → 370 个不同模板 | carrier #61448 → 模板 #82689 → `.../CHI/Infanterie/Zhanshi/Zhanshi_90_bazooka.Ase2NdfBin` | carrier #59218 → 模板 #81339 → `.../FR/Infanterie/2emeREP/Command_Squad.Ase2NdfBin` |
| `GroupDepiction` | 372/372 | **372 个全指同一 carrier #59219 → 模板 #81340** | `CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin`（`TDebugDepictionSelector #18562`，无 Actions） | 同左 |
| `DefaultMultiRenderTypeMaterialPack` | 372/372 | **372 个全 = TRAN 91** `CommonTexture_MotherCountryFlag_FIN` | 同左（与国籍无关） | 同左 |

- **缺 `GfxSecondaryWeaponModel` 的 2 个**：holder `#53386`（`Unit_Soldat_Allemand_Leger_SOLO #19862`）与 `#53410`（`Unit_Soldat_US_Leger_SOLO #19866`）。
- **主模型 372 个 carrier 只用到 261 个不同 `.Ase2NdfBin`，副模型 370 个用 326 个**：模板对象各不相同，但网格文件被大量复用（`Zhanshi_75` 只是 372 个主模板之一）。改共享网格文件会波及多个单位；只改某一个模板的 `MeshDescriptor.FileName` 才会只影响该模板。
- 每个主/副模板：`Selector = TLodSelector #94256`；`DepictionAlternatives` 4 项：`high`/`mid`/`low` 都指**同一个**网格文件，`none` 项无 Mesh、`RequireOthersSkeleton=True`（样本 `#82688`：alt #95224/#95225/#95226 都指 `Zhanshi_75.Ase2NdfBin`，alt #94254 为 none）。
- 每个主/副模板 1 个 `Operators` 元素：`TCosmeticSkeletalAnimationOperatorDesc`（`OperatorId="biped"`、`DefaultAnimationKey="STAND"`；`AnimationFastAccessor` 是上面 §2.2 的 2 个共享 accessor `#103129/#103138`；`Torso` 等另有引用）。
- 每个模板 `Actions` 是 MapList：键 `["weapon", N]`（**两段**），值是 `TCompositeHappening`（106 个不同）或 `TSequencingActionHappening`（1 个，`#99034`），**共 107 个不同 action 对象、2302 条键引用**——动作对象高度共享（`#94301` 270 次、`#94303` 270、`#94281` 198、`#94283` 186、`#94304` 106、`#94522` 94、`#94510` 80）。改 action 子树前先 clone。
- **Actions 规模**：`GfxWeaponModel` 372 模板共 1152 条（0 键:1 个模板、1 键:11、2 键:103、3 键:93、4 键:164）；`GfxSecondaryWeaponModel` 370 模板共 1150 条（0:1、1:9、2:103、3:93、4:164）；**370/370 有副模板的 holder 主副键集完全相同**。按键的 N 计：1→650、2→484、3→732、4→434、5→2。按单位合并后 action N 集分布：`{1,2,3,4}` 163、`{1,3}` 80、`{1,2,3}` 46、`{1,3,4}` 33、`{2,3}` 17、`{2,3,4}` 13、`{3}` 9、`{3,4}` 4、`{2,4}` 2、`{1}` 2、`{}` 1、`{1,2,4}` 1、`{1,3,4,5}` 1。

### 2.5 武器侧 ↔ 外观侧的唯一扣合点：`EffectTag` 后缀 N → `Actions[weapon,N]`

- 1326 条步兵挂载的 `EffectTag` 值全形如 `weapon_effet_tagN`：N=1 有 372 条、2 有 344、3 有 370、4 有 239、5 有 1。
- 逐单位比较“挂载 EffectTag 的后缀 N 集”与“两个模板 Actions 的 N 集”：**230/372 完全相等、142/372 action 集是严格子集、0/372 有 action 而无对应后缀**。按单位计 action 覆盖：N1 326 个单位、N2 242、N3 366、N4 217、N5 1。
- 缺失 action 的挂载（见 TTI 档）：N1 缺 46、N2 缺 102（其中 96 条是 `MissileDescriptor` + `NeedModelChange`，4 条仅 Missile；2 条非导弹）、N3 缺 4、N4 缺 22（8 导弹、14 非导弹）。**缺 action 不等于坏数据**（`Unit_Riflemen #19752` 两个模板 Actions 全空仍是 ShowInMenu=True 的数据）。
- 社区速查表给出的角色：`1 = primary rifle`、`2 = AT`、`3 = CQC primary`、`4 = MG`；N=5 全库只有 `Unit_Senke #19846` 一处。这是社区说法 + 数据相关（例如 N2 多为导弹/OneSoldier，N4 多为 `TirContinu`），**不是实机因果证明**。
- 关键坑：**`EffectTag` 不是挂载序号，也不等于 `TurretDescriptorList` 下标**。例如 `Unit_CHI_85_Riflemen` 的两座 TTI 挂载顺序是 `1,3,2,4`（第 1 座 tag1/tag3，第 2 座 tag2/tag4）；`Unit_2eme_REP` 挂载顺序是 `1,3,4`，模板 Actions 键是 `1,3,4`（无 `[weapon,2]`，也没有 tag2）。

## 3. 引用关系（全库扫描）

**出边（ObjectReference）**

| 字段 | 条数 | 目标 | 去重/共享 |
|---|---:|---|---|
| `BehaviourDescriptor` | 372 | `TUniteBehaviourDescriptor` | 372 个不同，各 1 入边 |
| `GfxPorteur` | 372 | `TGfxDescriptorPorteur #47437` | 1 个共享目标（372:1） |
| `GfxPorteurGhost` | 372 | `TGfxDescriptorPorteur #18532` | 1 个共享目标（372:1；全库入边 373） |
| `GfxWeaponModels` | 372 | `TWeaponModelHolder` | 372 个不同，各 1 入边 |

四个 `TableString` 不是 ObjectReference，故不入边表；其语义链：`PositionModule→unit.Modules["Position"]→selector→TPositionModuleDescriptor`；`WeaponManagerModule→…→TWeaponManagerModuleDescriptor`；`CadavreModule→…→#21003(无 Default)→filter #34549→#47439`；`DamageModule→…→TModernWarfareDamageModuleDescriptor`。

**入边（ObjectReference）**

- `TModuleSelector.Default`：**372 条** → 372 个不同 selector（各 1 次）。
- selector 自身：每个只被一个 `TUniteAuSolDescriptor.Modules["GroupeCombat"]` 引用 → **372 条**。
- 上溯到单位：**372** 个 `TUniteAuSolDescriptor`（id 18648–20211）；与 `UnitMovingType=1`（372）、无 `ApparenceModel`（372）、含 TTI（372）三集合完全相等。全部 `Category=3`，`Factory` 6:294 / 10:55 / 3:23，23 国。
- **没有其它类引用本类**。唯一的“字符串引用”是 `TModernWarfareCadavreModuleDescriptor #47439.ModulesToSteal` 里的 `"GroupeCombat"`（给尸体继承的模块键名）。

**共享图（一句话版）**

- 共享：`GfxPorteur #47437`（372）、`GfxPorteurGhost #18532`（372+1 全局常量）、`GroupDepiction` carrier `#59219` / 模板 `#81340`（372）、TRAN 91（372）、Damage 4 档 selector/descriptor、Position 2 个 selector、Cadavre selector `#21003`、2 个 operator accessor、107 个 action 目标（2302 条键）。
- 不共享：372 个 GC、372 个 BehaviourDescriptor、372 个 TWeaponModelHolder、372 个主 carrier/模板、370 个副 carrier/模板（各对象 1:1）。
- 网格资源另算：主 `.Ase2NdfBin` 261 个不同、副 326 个不同（对象不同但文件复用）。

## 4. 样本链（全部来自 `everything.ndfbin` 原始对象）

### 4.1 `Unit_CHI_85_Riflemen #18880`（4 挂载 / 10 人；推荐主模板）

| 层 | id | 值 / 说明 |
|---|---:|---|
| 单位 | 18880 | `TUniteAuSolDescriptor`；`ClassNameForDebug=Unit_CHI_85_Riflemen`；Factory 6；Category 3；UnitMovingType 1；MotherCountry CHI；ProductionYear 1983；24 模块 |
| GC selector | 22496 | ControllerName `GroupeCombatController`；Selection `[#34407]`；Default `#35973` |
| **GC** | **35973** | 9 字段：Behaviour `#48544`、GfxPorteur `#47437`、GfxPorteurGhost `#18532`、GfxWeaponModels `#48545`、PositionModule `Position`、WeaponManagerModule `WeaponManager`、CadavreModule `Cadavre`、DamageModule `Damage`、ControllerName `GroupeCombatController` |
| Behaviour | 48544 | 10 人；Dispersion 150、DispersionMax 187.5、NbBullet 7、FiringUnitRatio 0.6、TirEmptyFrames 4、GrenadeFXDelay 1.8；AnimationFastAccessor `#61446` → `TMultipleResourceAnimationMapHolder #82687` |
| Holder | 48545 | GfxWeaponModel `#61447`→模板 `#82688`；GfxSecondaryWeaponModel `#61448`→模板 `#82689`；GroupDepiction `#59219`→`#81340`；TRAN 91 |
| 主模型 | 82688 | `Zhanshi_75.Ase2NdfBin`（high/mid/low 同文件）；TLodSelector `#94256`；operator：biped/STAND，accessor `#103129` |
| 副模型 | 82689 | `Zhanshi_90_bazooka.Ase2NdfBin`；operator：biped/STAND，accessor `#103138` |
| Actions（两模板同） | 82688/82689 | `[weapon,1]→#94301`、`[weapon,2]→#94319`、`[weapon,3]→#94303`、`[weapon,4]→#94304`（全 TCompositeHappening） |
| 槽：Position | 21010 | selector Default → `#34553`；但 Selection=[#34538]（P11=1）→ 覆盖件 **`#47429`**（Radius 130.0、GfxDescriptorPorteur `#18536`、RelativeScanningPosition (0,0,520)、ClampInWorld/PorteurMustBeVisible=True；缺 InGeoDb/AddToHexagonMap/CameraFollower）。命中 P11=1 条件时用 #47429 |
| 槽：WeaponManager | 22495 | selector → manager `#35972`（Salves 前 3 位 `[20,6,10]`、其余 −1；SalvoIsMainSalvo 全 False）→ TTI `#48542`=`[#61442(tag1),#61443(tag3)]`、`#48543`=`[#61444(tag2),#61445(tag4)]`；挂载 SalvoStockIndex 0/0/1/2（缺省=0） |
| 槽：Cadavre | 21003 | 无 Default → filter `#34549`（P11=1）→ `#47439`（CadavreDuration 10.0、FadingDuration 1.0、KillAsInfanterie=True、ExplodeAtEnd=True、ModulesToSteal `[GroupeCombat, MouvementHandler, Transporter]`） |
| 槽：Damage | 21024 | selector → `#34567`（MaxDamages 10.0、MaxHPForHUD 10、CommonDamageDescriptor `#47434`） |

### 4.2 `Unit_2eme_REP #18648`（3 挂载 / 5 人；tags 1,3,4，无 tag2 / 无 `[weapon,2]`）

| 层 | id | 值 / 说明 |
|---|---:|---|
| 单位 | 18648 | Factory **3**（后勤页签的指挥班）；Category 3；MotherCountry FR；ProductionYear 1975；**25 模块**（多 `CommandManager`） |
| GC selector | 20999 | Default → GC `#34545` |
| **GC** | **34545** | 与样本 1 同 9 个键名；Behaviour `#47436`、holder `#47438`、GfxPorteur `#47437`、GfxPorteurGhost `#18532` |
| Behaviour | 47436 | **NbSoldatInGroupeCombat=5**；AnimationFastAccessor `#59216` → `TMultipleResourceAnimationMapHolder #81337`；其余 44 个字段与 CHI_85 完全相同 |
| Holder | 47438 | GfxWeaponModel `#59217`→`#81338`；GfxSecondaryWeaponModel `#59218`→`#81339`；GroupDepiction `#59219`→`#81340`；TRAN 91 |
| 模型 | 81338 / 81339 | 主 `2emeREP.Ase2NdfBin` / 副 `Command_Squad.Ase2NdfBin`；Actions 均 `[weapon,1]→#94257`、`[weapon,3]→#94258`、`[weapon,4]→#94259` |
| 槽：Position | 20993 | Default → `#34539`（比 #34553 多 `MustUpdateZoneIndice=True`）；**Selection 同样是 [#34538]（P11=1）→ 覆盖件 `#47429`**，命中 P11=1 条件时与其它班一样用 #47429 |
| 槽：WeaponManager | 20996 | → manager `#34542`（Salves `[10,−1,5,−1,…]`）→ TTI `#47432`=`[#59210(tag1),#59211(tag3)]`、`#47433`=`[#59212(tag4, SalvoStockIndex 2, TirContinu, AnimateOnlyOneSoldier)]` |
| 槽：Cadavre | 21003 | 同 CHI_85（全 372 单位共用） |
| 槽：Damage | 20997 | → `#34543`（MaxDamages 5.0、MaxHPForHUD 5） |

### 4.3 边角样本 / 反例（原版数据）

| 单位 | 异常点 | 数据 |
|---|---|---|
| `Unit_Riflemen #19752` | 两个模板的 Actions 全空（0 条键） | 10 人；holder `#52883`、主模板 `#87160`；`ShowInMenu` 全 True、`MaxDeployableAmount=[0,20,16,0,0]`；不是“被删掉”的选项 |
| `Unit_Senke #19846` | 唯一有 N=5 | 2 人；Factory 10；`IsPrototype=True`；tags/actions 都是 1,3,4,5（`[weapon,5]` 2 条键：主+副） |
| `Unit_Soldat_Allemand_Leger_SOLO #19862` / `Unit_Soldat_US_Leger_SOLO #19866` | 没有 `GfxSecondaryWeaponModel` | **NbSoldat 都是 10**（不是 1 人班）；各 1 座 TTI、1 挂载；holder `#53386` / `#53410`；主模板 Actions 只有 `[weapon,1]` |
| `Unit_ANZ_MILAN #18691` | tag 序列 1,3,2 但 Actions 只有 1,3 | 2 人；3 挂载（tags 1,3,2）；缺 `[weapon,2]` 的是 Milan 导弹挂载（`MissileDescriptor=True`）；详见 TTI 档 §2.1 C |
| 23 个指挥班（`Unit_ANZ_CMD_Squad`、`Unit_CAN_CMD_squad`、…、`Unit_US_CMD_squad`） | 25 模块；含 CommandManager；Position selector 用 `#20993`（Default #34539） | `#20993` 与 `CommandManager` 的 23 个集合相同；其它 349 个 GC 单位用 `#21010`（Default #34553）。两者 P11=1 都覆盖成 #47429 |

## 5. 在 `/unit` 对象页与拼装里怎么用

**首选模板**：`Unit_CHI_85_Riflemen #18880`（4 挂载、4 个 `[weapon,N]`，NB 主/副模板都有键；适合做“模型+武器”对照），或 `Unit_2eme_REP #18648`（5 人、3 挂载、无 N2；适合测人数/少武器）。只有 1 座 1 挂载的 `Unit_Soldat_Allemand_Leger_SOLO #19862` / `Unit_Soldat_US_Leger_SOLO #19866` 适合当极简样本，但注意它们没有副模板。

**面包屑路线（对象页）**：`Unit_CHI_85_Riflemen #18880 › Modules["GroupeCombat"] TModuleSelector #22496 › Default TGroupeCombatModuleDescriptor #35973`，然后：

1. 点 `BehaviourDescriptor` → `#48544` → 改 `NbSoldatInGroupeCombat`（先 clone）；点 `AnimationFastAccessor` 可看动画 holder（一般别动）。
2. 点 `GfxWeaponModels` → `#48545` → `GfxWeaponModel`/`GfxSecondaryWeaponModel`/`GroupDepiction` 三个 carrier → 模板 → `DepictionAlternatives` → `MeshDescriptor.FileName`。要换模型：clone holder/carrier/模板后再改，别改共享网格。
3. 点 `PositionModule`/`WeaponManagerModule`/`CadavreModule`/`DamageModule` 的字符串只是键名；实际模块要回单位页 `Modules["Position"]` 等去点（见 TTI 档的武器链）。
4. 改武器：`WeaponManagerModule` 槽 → selector → manager → `TurretDescriptorList` → TTI → `MountedWeaponDescriptorList` → `TMountedWeaponDescriptor` → `TAmmunition`；同步 `manager.Salves[29]` 的克隆与 `EffectTag` 后缀（§2.5）。
5. 改 HP：`DamageModule` 槽 → clone selector → clone descriptor，`MaxDamages` + `MaxHPForHUD` 一起改；别直接改 `#34567` 等共享对象。
6. `GfxPorteur`/`GfxPorteurGhost`：clone `#47437`/`#18532` 后再改；预计只影响贴地/声音/幽灵表现，不改模型。

**要 clone 什么（速查）**

| 要改的 | 改哪个对象 | 必须 clone 的链 |
|---|---|---|
| 兵员数 | `TUniteBehaviourDescriptor.NbSoldatInGroupeCombat` | GC → BehaviourDescriptor（若需要 HP 同变，再 clone Damage selector+descriptor） |
| 班长/普通兵外观 | holder 的 `GfxWeaponModel` / `GfxSecondaryWeaponModel` | holder → carrier → TDepictionTemplate（→ MeshDescriptor） |
| 开火动作/枪口 | 模板 `Actions[weapon,N]` | 模板 → TCompositeHappening 子树（值大量共享） |
| 贴地/幽灵配置 | `GfxPorteur` / `GfxPorteurGhost` | clone `#47437` / `#18532` 后重接单个 GC |
| 位置/血量/残骸规则 | Position/Damage/Cadavre 槽的目标 | 对应 selector → filter（若有）→ descriptor，全套 clone |
| 槽键名 | 四个 TableString | 只改字符串；同时保证单位 `Modules` 有同名键 |
| 新增/改武器 | manager → TTI → mount → ammo | 逐层 clone；改 `Salves` 池与 `EffectTag`（别忘 `[weapon,N]`） |

**别做的事**

- 不要用 `core/deep_clone.py` 直接当“独立步兵班”：`CLONE_CLASSES` 不含本类、`TWeaponModelHolder`、`TUniteBehaviourDescriptor`、`TTimelyReceiverFactoryCarrier`、`TDepictionTemplate`；克隆出的单位 selector.Default 仍指原 GC（GC-T9）。
- 不要为了“加模型”挂 `ApparenceModel` 到步兵；372/372 原版都没有。
- 不要改共享 `#47437` / `#18532` / `#59219` / `#81340` / `#34567` 等对象；要改先 clone。
- 不要给 `#21003` 补 Default 消警（Cadavre 的条件存在是原版正常态）。

## 6. 坑（Pitfalls）

1. **不是公司/战斗群**：`GroupeCombat` 是步兵班，不是 `TCompanyUnitModuleDescriptor`（后者管编成、最大/初始公司规模、合并半径、公司模块表）。本类没有编成/合并字段。
2. **只用于步兵**：372/372 `UnitMovingType=1`、`Category=3`、无 `ApparenceModel`。别拿 T-34（无 GC）或车队/空军硬套；把 GC 加给非步兵的效果未测。
3. **`GfxPorteur`/`GfxPorteurGhost` 不是模型**：`TGfxDescriptorPorteur` 只有 5 个 Bool/短名字段、零 mesh 引用；schema_reference 的“载体名称/幽灵载体外观”是直译误读。真正模型只在 `GfxWeaponModels`。
4. **`GfxWeaponModels` 是单个 ObjectReference** 指向 `TWeaponModelHolder`，不是 List；372 个 holder 全不同。
5. **共享件很多**：`GfxPorteur #47437`（372 入边）、`GfxPorteurGhost #18532`（372+全局常量 1）、GroupDepiction carrier `#59219`/模板 `#81340`（372）、TRAN 91、2 个 operator accessor（`#103129/#103138`）、107 个 action 目标、Damage 4 档、Position 2 个、Cadavre `#21003`。改之前先 clone。
6. **BehaviourDescriptor 的 372 个“不同对象”几乎同值**：46 字段里 44 个完全同值，只有 `NbSoldatInGroupeCombat` 与 `AnimationFastAccessor` 变；不要以为每个班有独立行为模板。
7. **兵员数不在本类**：在 `BehaviourDescriptor.NbSoldatInGroupeCombat`（2/5/10/15 → 79/85/172/36）。`Damage` 的 `MaxDamages` 恰同值（4 个共享 descriptor `#34848/#34543/#34567/#35801` = 2/5/10/15 HP）但**改 NbSoldat 不会自动改 HP**。
8. **改 NbSoldat 要同步 HP**：必须 clone 对应 Damage selector（`#21321/#20997/#21024/#22308`）与 descriptor，不能改共享对象。
9. **Cadavre 无 Default 是正常的**：selector `#21003` 没有 Default，只靠 `P11=1` 的 filter `#34549` → `#47439`；别补 Default。`#47439.ModulesToSteal` 含字符串 `GroupeCombat`，所以尸体仍带班模型。
10. **Position 是两层**：所有 372 个单位的 Position selector 的 Selection 都是共享 filter `#34538`（P11=1）→ 覆盖件 `#47429`（Radius 130 等；无 InGeoDb/AddToHexagonMap/CameraFollower/MustUpdateZoneIndice）——这一层全 **372** 共享；Default 层是 `#21010→#34553`（349 单位）与 `#20993→#34539`（23 个 `CommandManager` 班，多 `MustUpdateZoneIndice=True`）。改 Position 会波及 372 或 349 或 23 个单位，先 clone selector+filter+descriptor。
11. **四个槽键字符串** 372/372 恒为 `Position/WeaponManager/Cadavre/Damage`，不是对象引用；改单位模块键名/自定义槽时 4 个字符串要一起改。是否严格按名查找未实测（GC-T4）。
12. **步兵没有 ApparenceModel（372/372）**：不要把 T-34 的 `TDepictionTemplate.Actions` 三键 `[weapon_effet_tagN, "tir"|"tir_c", 槽号]` 规则搬来。步兵键是 `[weapon,N]`，N = EffectTag 的数字后缀。
13. **EffectTag 的后缀不是挂载号/炮塔号**：N ↔ `[weapon,N]`；230 单位相等、142 单位 action 是严格子集、0 单位有多余 action；N2 缺得最多（344 条 tag2 中仅 242 单位有 N2 action，多为导弹）。N=5 仅 `Unit_Senke #19846`。
14. **模板对象不同 ≠ 网格文件不同**：主 `.Ase2NdfBin` 只有 261 个不同（372 引用），副 326（370 引用）；改共享网格文件会连带多个变体。要单独改先 clone 到新文件/模板→mesh。
15. **`GfxWeaponModel`=普通兵/克隆兵，`GfxSecondaryWeaponModel`=组长（Sergeant）**（社区；2eme_REP 主=2emeREP、副=Command_Squad 也印证）。别按“副武器”理解；2 个 SOLO 单位没有副模板，回退行为未测。
16. **GroupDepiction 是空占位**：372 个全指 `#81340`（`Rien.Ase2NdfBin`，无 Actions，TDebugDepictionSelector）；`DefaultMultiRenderTypeMaterialPack` 372 个全 = TRAN 91 `CommonTexture_MotherCountryFlag_FIN`（与国籍无关）。都不是可调外观。
17. **`deep_clone.py` 不克隆本类链**：`CLONE_CLASSES` 不含 GC/TWeaponModelHolder/TUniteBehaviourDescriptor/TTimelyReceiverFactoryCarrier/TDepictionTemplate；深克隆步兵单位时 selector 虽克隆，Default 仍指原 GC，两单位共用行为/模型。
18. **本类没有自己的名字**：9 字段里没有 `ClassNameForDebug` / `_ShortDatabaseName`；/unit 面包屑只能用单位名（如 `Unit_CHI_85_Riflemen`）或对象 id。
19. **“SOLO”不是 1 人班**：`Unit_Soldat_Allemand_Leger_SOLO #19862` / `Unit_Soldat_US_Leger_SOLO #19866` 的 `NbSoldat=10`、TTI 1 座 1 挂载、无副模板；`Unit_Riflemen #19752` 两模板 Actions 全空却 `ShowInMenu` 全 True。别拿名字/动作数推人数。
20. **`NbBullet=7` 不是人数**：372/372 常值，与 2/5/10/15 无关；旧 `NDF_WEAPONS.md` L204 “= 班人数”不成立。
21. **Ghost 只是名字上的对应**：`GfxPorteurGhost #18532` 与 `GhostManager`（P11=2）之间没有对象引用；在哪个上下文/时机被消费未测。

## 7. 证据（可复核）

1. `schema_reference.json`：`TGroupeCombatModuleDescriptor` objects=372，9 props used=372/372；`TUniteBehaviourDescriptor` 372/46、`TWeaponModelHolder` 372/4、`TGfxDescriptorPorteur` 14/5、`TModuleSelector` 10,918。
2. 本轮 `core/ndf.py` 重算：class_id=115；372 个实例 id 34545–43142；prop id 650–658；每个恰好 9 属性、无未声明属性、无 `_ShortDatabaseName`/`ClassNameForDebug`。
3. 全库 126,019 个对象递归扫描 ObjectReference（含 list/map 内嵌）：指向 372 个 GC 的 372 条**全是** `TModuleSelector.Default`；372 个 selector 各 1 条；没有其它类引用。
4. 372 个 selector 全部 `ControllerName=GroupeCombatController`、`Selection=[34407]`、无 InitStage、只有 3 个属性；372 条各自被一个 `TUniteAuSolDescriptor.Modules["GroupeCombat"]` 引用。`#34407` = filter `Condition #47302 = ParamEquals_Integer(ParamId=11, ParamValue=1)`，无 Descriptor。
5. 372 个单位（18648–20211；23 国）全部 `UnitMovingType=1`、`Category=3`、无 `ApparenceModel`、含 TTI；Factory 6:294 / 10:55 / 3:23；模块数 24:349、25:23（25 的 23 个=有 `CommandManager` 的指挥班）。四集合（GC / moving1 / 无 Apparence / 有 TTI）相等。
6. 取值：ControllerName 372/372=`GroupeCombatController`；四字符串 372/372=`Position`/`WeaponManager`/`Cadavre`/`Damage`；GfxPorteur 372→`#47437`；GfxPorteurGhost 372→`#18532`；BehaviourDescriptor 372 不同；GfxWeaponModels 372 不同。
7. `#47437`：`TGfxDescriptorPorteur` `GfxPorteurUniteTerrestreInfanterie`，仅 `_ShortDatabaseName`+`CreeSoundSlot=True`；372 条入边全来自 GC.GfxPorteur。`#18532`：`GfxPorteurUniteTerrestreGhost`，`PlaqueSurLeSol/AligneSurLeSol/CreeSoundSlot/AlwaysTeleportASAP` 全 True；372 GC + 1 `TBaseUniteConstantes.GfxPorteur_Ghost_UniteTerrestre` = 373 条入边。全库 14 个 TGfxDescriptorPorteur、5 个字段。
8. BehaviourDescriptor：372 个（47436–55058）×46 字段全部填满；44 字段仅 1 值（Dispersion 150、DispersionMax 187.5、NbBullet 7、FiringUnitRatio 0.6、OnHitProbaNormalWeapon 0.06、OnHitProbaOtherWeapon 0.01、TirEmptyFrames 4、GrenadeFXDelay 1.8、SoldatsDistanceMin 500、ProbaTirUp 0.7、ProbaTirDown 0.2、ProbaTireDeplacement 0.1、RegroupSpeed 400…）；仅 `NbSoldatInGroupeCombat`（10:172、5:85、2:79、15:36）与 `AnimationFastAccessor`（372 不同）变化。
9. `AnimationFastAccessor` → 372 个 `TUnite_Gdc_AnimationFastAccessor` → 372 个 `TMultipleResourceAnimationMapHolder`；该类 accessor 全库 399 = 被 Behaviour 引用的 372 + 被 `TCosmeticSkeletalAnimationOperatorDesc` 引用的 27（两类不交；后者含 GC 主/副模板 operator 用的 `#103129/#103138`），每个 accessor 唯一 holder（holder 共 400 个，399 被引用）。
10. 372 个 `TWeaponModelHolder`（47438–55059）：GfxWeaponModel 372、GfxSecondaryWeaponModel 370（缺 `#53386`/`#53410`）、GroupDepiction 372、material pack 372 全 TRAN 91；372 个主 carrier/372 模板，370 个副 carrier/370 模板；GroupDepiction 372→同一 carrier `#59219`→模板 `#81340`（Rien，无 Actions）。主/副模板用 `TLodSelector #94256`、4 alternatives；各 1 个 `TCosmeticSkeletalAnimationOperatorDesc`（biped/STAND），742 条 operator 只引用 `#103129`（主 372）/`#103138`（副 370）两个共享 accessor。
11. 网格文件：主 261 个不同（372 引），副 326（370 引）。示例：CHI `#48545→#61447→#82688→Zhanshi_75` / `#48545→#61448→#82689→Zhanshi_90_bazooka`；2eme_REP `#47438→#59217→#81338→2emeREP` / `#59218→#81339→Command_Squad`。
12. Actions：主模板 1152 条键（0:1、1:11、2:103、3:93、4:164），副 1150 条（0:1、1:9、2:103、3:93、4:164）；合计 2302；N 计数 1:650、2:484、3:732、4:434、5:2；107 个不同目标（TCompositeHappening 106 + TSequencingActionHappening 1 `#99034`）；`#94301` 270 次、`#94303` 270、`#94281` 198、`#94283` 186、`#94304` 106。370/370 有副模板的 holder 主副键集相同。
13. EffectTag：1326 条挂载全有；tag1 372 / tag2 344 / tag3 370 / tag4 239 / tag5 1；逐单位后缀集 vs action N 集：230 相等、142 action 严格子集、0 多余。单位 action 覆盖 N1 326 / N2 242 / N3 366 / N4 217 / N5 1。
14. 四槽：Position 两个 selector 分别是 `#21010`（349 单位，Default `#34553`）、`#20993`（23 个 CommandManager 班，Default `#34539`，多 `MustUpdateZoneIndice=True`）；两者 Selection 都=[`#34538`]（Condition `#47302` P11=1，Descriptor `#47429`）→ P11=1 时 372 个单位都用同一覆盖件 `#47429`（无 InGeoDb/AddToHexagonMap/CameraFollower/MustUpdateZoneIndice）。WeaponManager 372 个不同 selector → 372 manager。Cadavre `#21003`（372 单位、无 Default）→ filter `#34549`（Condition `#47302` P11=1；Descriptor `#47439`，CadavreDuration 10.0、FadingDuration 1.0、KillAsInfanterie=True、ExplodeAtEnd=True、ModulesToSteal `[GroupeCombat, MouvementHandler, Transporter]`）；`#21003` 只被 372 GC 单位使用。Damage：10→`#21024→#34567`（172）；5→`#20997→#34543`（85）；2→`#21321→#34848`（79）；15→`#22308→#35801`（36），MaxDamages/MaxHPForHUD=人数，CommonDamageDescriptor 全 `#47434`。
15. T-34 `#19914` 的 25 个模块（含 ApparenceModel、WeaponManager）无 GroupeCombat；TurretDescriptorList 两座都是 TTurretTwoAxisDescriptor `#53659/#53660`。
16. `core/deep_clone.py` 第 19–31 行 CLONE_CLASSES：不含 GC / TWeaponModelHolder / TUniteBehaviourDescriptor / TTimelyReceiverFactoryCarrier / TDepictionTemplate（静态代码 + 遍历逻辑检查）。
17. 旧文校正：`NDF_WEAPONS.md` L204 说 NbBullet “= 班人数”→ 实际 372/372=7；`06-misc`/`UNIT_SCHEMA` 的 GfxPorteur“载体外观”应读作 TGfxDescriptorPorteur 物理/贴地配置。

## 8. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行；子 Agent 不启动游戏）

| id | 状态 | 做什么 | 预期 / 要回答什么 |
|---|---|---|---|
| **GC-T1**（旧 E12） | `not_run` | 复制 `Unit_2eme_REP #18648`；克隆 selector `#20999`、GC `#34545`、Behaviour `#47436`、holder `#47438`；`NbSoldatInGroupeCombat 5→2`，Damage 保持 `#34543`（MaxDamages 5） | 模型/开火人数是否变 2；HP 是否仍 5（原版 2 人班是 MaxDamages 2）。验证兵员数与伤害槽独立、旧 E12 |
| **GC-T2** | `not_run` | 复制 `Unit_CHI_85_Riflemen`，克隆 holder `#48545`；分别把 `GfxWeaponModel` 指向 2eme_REP carrier `#59217`、`GfxSecondaryWeaponModel` 指向 `#59218`，以及两者都换 | 普通兵 vs 组长模型分别跟哪个字段走；验证“克隆兵 / Sergeant”分工 |
| **GC-T3** | `not_run` | 复制 CHI_85_Riflemen，克隆 holder `#48545`，删除 `GfxSecondaryWeaponModel`（或不接）；另克隆 SOLO holder `#53386` 补上 `#61448` | 删掉后是否回退/无组长模型/报错；SOLO 补上会不会出现组长。判定 370/372 缺失的性质 |
| **GC-T4** | `not_run` | 复制 CHI_85_Riflemen，四个变体分别改 GC 的 `PositionModule`→`Position_X`、`WeaponManagerModule`→`WeaponManager_X`、`CadavreModule`→`Cadavre_X`、`DamageModule`→`Damage_X`（unit `Modules` 键不动） | 哪个模块失效/报什么错；验证四字符串是 unit Modules 的查找键 |
| **GC-T5** | `not_run` | 复制 CHI_85_Riflemen；克隆 Damage selector `#21024` 与 descriptor `#34567`；`MaxDamages`/`MaxHPForHUD` 10→2，NbSoldat 保持 10 | HP/血条变 2 但 10 人仍显示/开火 → Damage 与 NbSoldat 独立；验证 MaxDamages 是承伤量 |
| **GC-T6** | `not_run` | 复制 CHI_85_Riflemen；克隆 Cadavre selector `#21003` → filter `#34549` → descriptor `#47439`；克隆的 `#47439.ModulesToSteal` 去掉 `GroupeCombat`，接回单位 Cadavre 槽；击毙，观察 10 秒尸体 | 原版尸体保留步兵模型；去掉后是否失去班模型/回退。验证 `ModulesToSteal` 的 `GroupeCombat` 字符串 |
| **GC-T7** | `not_run` | 复制 CHI_85_Riflemen；克隆 `GfxPorteur #47437` 接回 GC；A `CreeSoundSlot True→False`，B 加 `PlaqueSurLeSol/AligneSurLeSol/AlwaysTeleportASAP=True`，C 换成 `#18536`；另测克隆 `GfxPorteurGhost #18532` | 是否只影响贴地/贴花/声音槽/幽灵表现而不改模型；给 TGfxDescriptorPorteur 4 个 Bool 定语义 |
| **GC-T8** | `not_run` | A：CHI_85_Riflemen 删 `WeaponManager` 槽（保留 GC）；B：复制 T-34 `#19914`，加 `GroupeCombat` 槽（selector #22496 克隆 → GC #35973 克隆），保留 ApparenceModel/双轴炮塔；进游戏看 | A 是否仍显示模型/有行为但无武器（GC 不提供武器）；B 是否模型/动作冲突或可用（GC 有步兵前提？） |
| **GC-T9** | `not_run` | 静态/读回（非游戏）：`core/deep_clone.py` 深克隆 CHI_85_Riflemen，看新单位 `GroupeCombat` selector.Default 仍=原 `#35973` 还是新 id；再把 GC/holder/Behaviour/carrier/模板/operator 类加进 `CLONE_CLASSES` 重复对比 | 按代码阅读预期：不加白名单 Default 仍指原 #35973（共享）；扩白名单才能独立。决定是否扩 `deep_clone` 或改逐层克隆 |
| **GC-T10** | `not_run` | 复制 CHI_85_Riflemen/selector `#22496`/GC `#35973`：A 只改 selector.ControllerName→`GroupeCombatControllerX`；B 只改 GC.ControllerName；C 两处都改 | 是否报 selector 与描述符同名不匹配/模块丢失；验证 ControllerName 是双向键 |

## 9. 未决问题

1. 四个槽键字符串在运行时是严格按名查 `Modules`，还是有回退/默认槽？缺键/改名到底怎样（GC-T4）。
2. `GfxPorteur` / `GfxPorteurGhost` 在 `GroupeCombatController` 中具体被谁读、影响什么（贴花？贴地？声音槽？幽灵时机），是否与 `TPositionModuleDescriptor.GfxDescriptorPorteur` 共用路径？“幽灵”是否对应 `P11=2` 的 `GhostManager`？无对象引用证据（GC-T7）。
3. `NbSoldatInGroupeCombat` 与两个模型模板的分配关系：普通兵（GfxWeaponModel）与组长（GfxSecondaryWeaponModel）各几个？组长固定 1 个吗？2 个 SOLO 单位为何 NbSoldat=10、1 座 TTI、无副模板？需 GC-T1/T2/T3。
4. `TUniteBehaviourDescriptor` 没有独立深档：44 个全班同值字段（Dispersion/DispersionMax、FiringUnitRatio、ProbaTirUp/Down/Deplacement、Noise*、Falling/Droping、FreeFall*、ViseMenace*、ProbaViolentDeath…）的真实运行时语义、是否仍被引擎读取；372 份对象是否只是导出时各克隆一份。
5. `NbBullet=7` 恒定的真实含义（旧文“子弹起点数=班人数”与数据矛盾）；是每轮子弹数、枪口起点数还是旧字段？
6. `BehaviourDescriptor.AnimationFastAccessor`（372 个、各带唯一 `TMultipleResourceAnimationMapHolder`，内容 t_course/b_course 等）与模板 operator 的 2 个共享 accessor（`#103129/#103138`，biped/STAND）各管什么？两者都叫 AnimationFastAccessor 但对象不同。
7. `EffectTag` 后缀 N→`[weapon,N]` 是强数据相关（230/372 相等、142 子集、0 反例）但未实机证明；缺 action 的挂载开火时是静默/回退/无动画？N 的 1/2/3/4 角色（primary rifle/AT/CQC/MG）只有社区说法；N=5 何义？
8. 为什么 4 个 Damage selector 共享并让 `MaxDamages` 恰好=NbSoldat？改 NbSoldat 后引擎/卡面是否期望伤害槽同步？是“兵员数=HP”的设计吗？
9. 23 个带 `CommandManager` 的指挥班（=Factory 3 的 23 个单位）的 Position selector Default 是 `#20993→#34539`（含 `MustUpdateZoneIndice=True`）；但它们的 Selection 同样是 `#34538→` P11=1 覆盖 `#47429`（无该布尔）。它到底在哪个上下文生效、与“指挥区”有何关系未知。
10. `GroupDepiction` 372 个全指 Rien 空模板 `#81340`（无 Actions）、material pack 全 TRAN 91 FIN（与国籍无关）：是遗留/占位吗？被引擎读吗？
11. 把 GC 挂到非步兵（带 `ApparenceModel` 的坦克/车辆）是否可行？步兵删掉 `WeaponManager`/TTI 后 GC 的行为/模型是否仍工作（GC-T8）？
12. GC 是否只能经 `TModuleSelector` 间接挂（372/372 如此），还是可像 `ApparenceModel` 一样直挂 `Modules`？直挂是否被 `GroupeCombatController` 接受未测。
13. `ControllerName` 是否必须与 selector 同名（GC-T10）；只改一处结果未知。
14. SOLO 两单位缺 `GfxSecondaryWeaponModel`（holder `#53386/#53410`）：引擎是缩回主模板/只用普通兵模型，还是当作缺数据？

## 10. 来源

**仓内文档 / 数据**

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案规格）、§3（子 Agent 只读/只写本类）
- [00-overview.md](../00-overview.md)（总览：06-misc 分组；GroupeCombatController / 372 个 selector）
- [schema_reference.json](../../../data/reports/schema_reference.json) → `TGroupeCombatModuleDescriptor`（372 objects、9 props、used 372/372）、`TUniteBehaviourDescriptor`（372；46）、`TWeaponModelHolder`（372；4）、`TGfxDescriptorPorteur`（14；5）、`TModuleSelector`（10,918）
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L109–121（本类 9 字段）、L303–304（Behaviour 46 / holder 4）
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) L513–522（步兵无 `MainApparenceController`；`GroupeCombat→GfxWeaponModels→TWeaponModelHolder→GfxWeaponModel/GfxSecondaryWeaponModel→…/Infanterie/…Ase2NdfBin`）
- [UNIT_DATABASE.md](../../UNIT_DATABASE.md) L143–147（步兵走另一条链；370 副武器变体；覆盖 372/372）
- [NDF_WEAPONS.md](../../NDF_WEAPONS.md) L204–205、L244–248（NbBullet/TirEmptyFrames/GrenadeFXDelay；旧 NbBullet 说法）
- [UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) L205–232（25 个模块槽键表）、L250（GroupeCombat 372）、§3.4（武器链）
- [06-misc.md](../06-misc.md) L137–156（旧浅层节 §TGroupeCombatModuleDescriptor）、L32（GroupeCombat 的 selector 形态）
- [TTurretInfanterieDescriptor.md](TTurretInfanterieDescriptor.md) / [JSON](../../../data/modules/deep/TTurretInfanterieDescriptor.json)（744 TTI、1326 挂载、EffectTag↔[weapon,N]、NbSoldat 分布、GfxSecondary 2 缺失、TTI-T1..T8）
- [TApparenceModelModuleDescriptor.md](TApparenceModelModuleDescriptor.md) / [JSON](../../../data/modules/deep/TApparenceModelModuleDescriptor.json)（372 个步兵无 ApparenceModel；模型走 GroupeCombat→GfxWeaponModels）
- [TTimelyReceiverFactoryCarrier.md](TTimelyReceiverFactoryCarrier.md)（carrier 372/370/372 指向；#59219 372 共享；GroupDepiction #81340 Rien）
- [TDepictionTemplate.md](TDepictionTemplate.md)（Actions 键；TDepictionTemplate 5,175；TLodSelector #94256；TDebugDepictionSelector #18562）
- [TPositionModuleDescriptor.md](TPositionModuleDescriptor.md) §6.6（GfxDescriptorPorteur 不是模型；TGfxDescriptorPorteur 14 个/5 字段；ResidentMario 手册 quote）
- [TModernWarfareDamageModuleDescriptor.json](../../../data/modules/deep/TModernWarfareDamageModuleDescriptor.json)（MaxDamages 真实 HP、MaxHPForHUD 显示）；[TModuleSelector.md](TModuleSelector.md)（#34407/#34410、P11=1/2、6 个无 Default 的 selector）
- [TWeaponManagerModuleDescriptor.md](TWeaponManagerModuleDescriptor.md)（2,008 manager；372 纯步兵）
- [UNIT_PROPERTY_SCHEMA.md](../../../archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md) L176/L195（372 GroupeCombat / 372 Behaviour 标记 clone）

**社区 / 第三方**

- WGRD Mod Toolkit parameters：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`（健康、TypeUnitValue/Training、维修/补给公式等）、`visuals.md`（模型/材质）、`weapons.md`、`mounts-loadouts.md`、`values-and-ownership.md`（Unset≠False）。**查过，没有本类字段的专门条目。**
- rd_mod：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §3/§4（372 GroupeCombat、744 TTI；TUniteBehaviourDescriptor 372 散布/开火概率/倒地/跳车）、L325（步兵开火是概率抽象：`NbBullet 7`、`FiringUnitRatio 0.6`、`OnHitProbaNormalWeapon 0.06`）
- rd_mod：`.../docs/DATALINK.md` L30（GroupeCombat=步兵分类）；`archive/research/rd_mod-src/missile.md` L1116（首次捕获按目标是否有原生 GroupeCombat 模块判步兵）；`.../docs/WRECKAGE_CLEARANCE.md`（步兵死亡配置 ModulesToSteal 含 GroupeCombat、寿命 10 秒）
- rd_mod FPV：`.../docs/FPV.md`、`FPV_VARIANTS.md`（查过：只提到发射单位是中国侦察步兵 `Unit_CHI_Rangers #18889`；没有 GroupeCombat 字段/外观说明）
- [TK3600's cheat sheets — Wargame Red Dragon modding wiki](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（2021-09-23，2026-12-21 抓全文）：“where is infantry firing effect? GroupeCombat > TGroupeCombatModuleDescriptor > GfxWeaponModels. GfxWeaponModel is for the clones, GfxSecondaryWeaponModel is for the Sergeant. Actions > (4 effects) 1 is for primary rifle, 2 is for AT, 3 is for CQC primary, 4 is for MG” — 原 wiki：[TK3600/Wargame-Red-Dragon-modding-wiki](https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki)
- [dreamfarer/WARNO-DATA Data Dictionary](https://github-wiki-see.page/m/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)（WARNO，仅类比）：“int NbSoldatInGroupeCombat — The squad's size in number of soldiers”；“MaxDamages (Strength) … increasing strength does not automatically increase the squad's size. You would need to adjust NbSoldatInGroupeCombat and Depiction aswell.”
- Modding guide wargame red dragon（Google Docs，搜索摘要列出 “Infantry squad size” 一节；正文 2026-12-21 抓取超时）— [链接](https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic)
- 搜过但未找到针对性资料的关键词：`TGroupeCombatModuleDescriptor`、`GroupeCombat modding`、`GfxPorteur`、`GfxPorteurGhost`、`TUniteBehaviourDescriptor`、`TWeaponModelHolder`、`BehaviourDescriptor`、`GfxWeaponModel`。

**本轮重算**：只读解析 `data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 props）；只读脚本放 `%TEMP%`，未入仓库。所有测试均为 `not_run`。

## 附录 A：`TUniteBehaviourDescriptor` 46 字段（372 个实例）

> 类型 / 填充：372/372 全部填满。除标出者外，372 个实例的取值完全相同；“含义”栏为字段名直译/推测（除 NbSoldat 有社区证据外，不作实机断言）。

| # | 字段 | 类型 | 372 实例上的值 | 字面含义（推测） |
|---:|---|---|---|---|
| 1 | `NoiseMin` | Float32 | 35.0 | 噪声下限 |
| 2 | `NoiseMax` | Float32 | 45.0 | 噪声上限 |
| 3 | `NoiseTimeMin` | Float32 | 2.5 | 噪声周期最短时间 |
| 4 | `NoiseTimeMax` | Float32 | 5.0 | 噪声周期最长时间 |
| 5 | `NoiseMinOscillations` | Float32 | 0.5 | 噪声振荡下限 |
| 6 | `NoiseMaxOscillations` | Float32 | 1.5 | 噪声振荡上限 |
| 7 | `HorizontalNoiseAmplitude` | Float32 | 2000.0 | 水平噪声幅度 |
| 8 | `OrientationNoiseAmplitude` | Float32 | 1.5 | 朝向噪声幅度 |
| 9 | `Dispersion` | Float32 | 150.0 | 散布基数 |
| 10 | `DispersionMax` | Float32 | 187.5 | 散布上限 |
| 11 | `SoldatsDistanceMin` | Float32 | 500.0 | 士兵最小间距 |
| 12 | `MinDistance` | Float32 | 10.0 | 最小距离 |
| 13 | `DeltaDistance` | Float32 | 90.0 | 距离差/步长 |
| 14 | `CoeffRepositionement` | Float32 | 0.02 | 重新站位系数 |
| 15 | `RegroupSpeed` | Float32 | 400.0 | 重整速度 |
| 16 | `MargeAnimation` | Float32 | 0.05 | 动画余量 |
| 17 | **`NbSoldatInGroupeCombat`** | Int32 | **2:79、5:85、10:172、15:36** | **班内士兵数（社区：squad size）** |
| 18 | `UpTimeMin` | Float32 | 6.0 | 站立/起身最短时长 |
| 19 | `UpTimeMax` | Float32 | 12.0 | 站立/起身最长时长 |
| 20 | `UpProba` | Float32 | 0.4 | 起身概率 |
| 21 | `ProbaTirUp` | Float32 | 0.7 | 站立射击概率 |
| 22 | `ProbaTirDown` | Float32 | 0.2 | 卧倒射击概率 |
| 23 | `ProbaTireDeplacement` | Float32 | 0.1 | 移动中射击概率 |
| 24 | `ViseMenaceTimeMin` | Float32 | 1.0 | 瞄准威胁最短时长 |
| 25 | `ViseMenaceTimeMax` | Float32 | 7.0 | 瞄准威胁最长时长 |
| 26 | `ProbaViseMenace` | Float32 | 0.015 | 瞄准威胁概率 |
| 27 | `FiringUnitRatio` | Float32 | 0.6 | 开火单位比例（rd_mod：概率抽象） |
| 28 | `OnHitProbaNormalWeapon` | Float32 | 0.06 | 普通武器命中概率（rd_mod：概率抽象） |
| 29 | `OnHitProbaOtherWeapon` | Float32 | 0.01 | 其它武器命中概率 |
| 30 | `DecalageSeFire` | Float32 | 0.25 | 开火时间错位 |
| 31 | `TirEmptyFrames` | Int32 | 4 | 射击空帧 |
| 32 | `GrenadeFXDelay` | Float32 | 1.8 | 手雷特效延迟 |
| 33 | `DeathOnExplosionDuration` | Float32 | 0.5 | 被爆炸炸死时长 |
| 34 | `ProbaViolentDeath` | Float32 | 0.65 | 暴力死亡概率 |
| 35 | `IdleLookProba` | Float32 | 0.03 | 待机张望概率 |
| 36 | `FadeInTime` | Float32 | 0.5 | 淡入时间 |
| 37 | `MarginApparitionDistance` | Float32 | 26.0 | 出现边缘距离 |
| 38 | `FallingSpeed` | Float32 | 3000.0 | 下落速度 |
| 39 | `DropingSpeed` | Float32 | 9000.0 | 投送/伞降速度 |
| 40 | `DropingDistance` | Float32 | 10000.0 | 投送距离 |
| 41 | `TimeToLeaveWorldAfterDroping` | Float32 | 2.0 | 投送后离场时间 |
| 42 | `FreeFallRatio` | Float32 | 0.02 | 自由落体比例 |
| 43 | `FreeFallSpeedRatio` | Float32 | 4.0 | 自由落体速度比例 |
| 44 | `OnGroundWaitingTime` | Float32 | 2.0 | 落地等待时间 |
| 45 | `NbBullet` | Int32 | **7**（372/372 常值） | 每轮子弹/枪口起点数？不等于班人数 |
| 46 | `AnimationFastAccessor` | ObjectRef → `TUnite_Gdc_AnimationFastAccessor` | **372 个不同**；各带唯一 `TMultipleResourceAnimationMapHolder` | 行为动画访问器（与模板 operator 的 2 个共享 accessor 不同） |

> 注：旧 `NDF_WEAPONS.md` L204 写 `NbBullet` “步兵班的子弹起点数 = 班人数，全部 7”；实测兵员数只有 2/5/10/15，`NbBullet` 恒 7，二者无关。
