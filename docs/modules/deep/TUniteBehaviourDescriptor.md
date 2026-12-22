# TUniteBehaviourDescriptor · 步兵班行为描述符（深度档案）

| 项 | 值 |
|---|---|
| 类名 | `TUniteBehaviourDescriptor`（步兵班行为描述符；旧浅层表名“单位行为描述符”） |
| 规模 | **372** 个实例（id 47436–55058；class_id 146；prop id 827–872）；**46** 个声明属性（42 Float32 + 3 Int32 + 1 ObjectReference），**无未声明属性** |
| 状态 | `needs_test`（结构 / 计数 / 引用 / 取值 100% 回库重算；语义未实测；16 条实验规格全部 `not_run`） |
| 置信度 | **确定**（结构 / 引用 / 计数）；字段**语义多为推测**（仅 `NbSoldatInGroupeCombat` 有社区文档） |
| 档案 JSON | [TUniteBehaviourDescriptor.json](../../../data/modules/deep/TUniteBehaviourDescriptor.json) |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-behaviour` · 2026-12-21 |

> 数据基准：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），本轮用 `core/ndf.py` 全量只读重算，并与 `data/reports/schema_reference.json` 交叉核对。只读脚本放 `%TEMP%`，未入仓库。距离换算 `raw ÷ 74.2857 = 距离/散布单位`（TK3600 与 TPosition 档一致）；步兵速度 `km/h = raw ÷ 78`（TMouvementHandler 档；通用总览是 `raw ÷ 52`）。**除另有说明，所有语义都是字段名 + 同库换算 + 邻近字段的推断。**

## 0. 一句话

**步兵班的“程序化行为参数袋”**：372 个对象各挂在 372 个步兵班的 `TGroupeCombatModuleDescriptor.BehaviourDescriptor` 上；46 个字段全是值（42 Float32 + 3 Int32 + 1 ObjectReference），管兵员数、散布/站位/重整、噪声抖动、站/卧/移动开火的概率、瞄准威胁、概率化开火（60% 开火、6% / 1% 命中、7 发子弹）、死亡/手雷时序、空降下落，以及一条 `AnimationFastAccessor` 动画表链。**44/46 字段 372 个实例完全同值**，真正变的只有 `NbSoldatInGroupeCombat`（2/5/10/15 → 79/85/172/36）和 `AnimationFastAccessor`（372 个不同入口，但动画内容 372 份全同）。**T-34 不用。**

## 1. 它是什么、谁在用它

**数据对象，不是模块。** 本类没有 `ControllerName`，不直接出现在单位的 `Modules` 表；372 个实例全部经 `TGroupeCombatModuleDescriptor.BehaviourDescriptor` 进入（全库唯一入边，372 条，每个 behaviour 入度 1）。RTTI 把它放在 `IA::Eugen` 命名空间（`TUniteBehaviourDescriptor@IA@Eugen`），与“AI/行为参数”的用途一致；但 RTTI 只能证明类存在，不能证明每个字段的算法。

```text
Unit_CHI_85_Riflemen #18880  (TUniteAuSolDescriptor; 24 modules; Factory 6; Category 3; UnitMovingType 1; CHI 1983)
└─ Modules["GroupeCombat"] → TModuleSelector #22496 (ControllerName="GroupeCombatController", Selection=[#34407], Default=#35973)
   └─ TGroupeCombatModuleDescriptor #35973
      ├─ BehaviourDescriptor → TUniteBehaviourDescriptor #48544   ← 本类
      │  ├─ NbSoldatInGroupeCombat = 10
      │  ├─ 44 个常量数值（Dispersion 150 / 187.5、NbBullet 7、FiringUnitRatio 0.6 …）
      │  └─ AnimationFastAccessor → TUnite_Gdc_AnimationFastAccessor #61446
      │     → ResourceAnimationHolder → TMultipleResourceAnimationMapHolder #82687
      │     → ResourceAnimationsList [NULL, #95221(62 键), #95222(110 键), #95223(16 键)]
      │     → TResourceAnimationMapHolder.ResourceAnimations: t_*/b_* → TGfxDescriptorAnimation
      ├─ GfxWeaponModels → TWeaponModelHolder #48545   （兵/组长模型与 Actions；不是本类）
      └─ GfxPorteur / GfxPorteurGhost / PositionModule / WeaponManagerModule / CadavreModule / DamageModule
```

- **它挂给谁**：372 个 `TGroupeCombatModuleDescriptor`（id 34545–43142）→ 372 个 `GroupeCombatController` selector → 372 个 `TUniteAuSolDescriptor`（id 18648–20211）。372 个单位**全部** `UnitMovingType=1`、`Category=3`、无 `ApparenceModel`，覆盖 23 国；与 `TGroupeCombatModuleDescriptor` 档的“372 步兵 == 有 GC == moving1 == 无 ApparenceModel == 有 TTI”四集合相等一致。
- **它不挂给谁**：没有任何单位把本类直挂 `Modules`；没有其它类引用；**T-34 #19914 没有 GroupeCombat**，也不可达本类。全库只有这一个 Behaviour 类（旧脚本里的 `TUnitBehaviourDescriptor` 不在本库）。
- **它控制什么（数据能证明的）**：只有这 46 个数值/引用本身；不引用武器、弹药、模型、音效、selector、模块。模型的指针在 GC.GfxWeaponModels，HP 在 Damage 槽，移动速度在 MouvementHandler，尸体在 Cadavre——本类都不碰。因此“改行为表就能改模型/速度/HP”是错误预期。
- **数据不能证明的**：引擎到底读哪些字段、公式是什么。372 个对象 44 字段完全同值，且 AnimationFastAccessor 内容全同，说明原版对全部步兵班用的是**同一套行为参数**；没有任何单位做个性化调参。除 `NbSoldatInGroupeCombat`（WARNO 数据字典 + 玩家社区）外，没有逐字段社区资料或引擎符号（本轮搜过，见 §12）。所以下文语义是**有结构的推测**，并逐组给实验。

## 2. 覆盖、唯一性与取值概览

### 2.1 372 个实例 = 372 个步兵班（一一对应）

- **实例**：class_id=146；prop id **827–872**（声明顺序，见 §3）；id 47436–55058。372 个对象**每个恰好 46 个已声明属性各一次**；没有未声明属性；没有 `_ShortDatabaseName`、没有 `ClassNameForDebug`；没有空值/None。类型计数：42 Float32（15,624 个值）+ 3 Int32（1,116）+ 1 ObjectReference（372）。3 个 Int32 = `NbSoldatInGroupeCombat`(#835)、`NbBullet`(#842)、`TirEmptyFrames`(#856)。
- **入边**：递归扫全库 ObjectReference（含 List/Map/MapList 内嵌）→ 指向 372 个 behaviour 的 **372 条**，全部是 `TGroupeCombatModuleDescriptor.BehaviourDescriptor`；每个 behaviour 入度=1；没有其它类/字段/List。
- **上溯**：GC 372 个（id 34545–43142）各被一个 `TModuleSelector.Default` 引用（372 个 selector、互不共享；`ControllerName` 全 `GroupeCombatController`、`Selection` 全 `[#34407]`）→ 每个 selector 各被一个 `TUniteAuSolDescriptor.Modules[13]{'GroupeCombat'}` 引用（372 条）。372 个单位：所有 23 国；`Factory` 6:294 / 10:55 / 3:23；模块数 24:349、25:23（25 模块的 23 个 = 带 `CommandManager` 的指挥班）。单位 id 18648–20211。
- **共享**：372 个 behaviour **不共享**（每对象入度 1）。共享发生在下游叶值（TGfxDescriptorAnimation 等，§4）和 27 个 operator 的 accessor 上（不属本类）。
- **没有“空模板/未用行为”**：372 个对象全被用，372 个 GC 全在单位上。

### 2.2 逐字段 distinct：44 恒定 + 2 变化

| 类别 | 字段 | 372 个实例上的取值 | 计数 |
|---|---|---|---:|
| **变** | `NbSoldatInGroupeCombat` | 2 / 5 / 10 / 15 | 79 / 85 / 172 / 36 |
| **变** | `AnimationFastAccessor` | 372 个不同 accessor id（59216–73428） | 各 1 |
| 恒定 | 其余 **44** 个字段 | 见 §3 全表 | 每值 372/372 |

**44 个常量一览（按 NDF 声明顺序）**：NoiseMin 35、NoiseMax 45、NoiseTimeMin 2.5、NoiseTimeMax 5、DispersionMax 187.5、SoldatsDistanceMin 500、MargeAnimation 0.05、MinDistance 10、CoeffRepositionement 0.02、UpTimeMax 12、UpTimeMin 6、UpProba 0.4、DeathOnExplosionDuration 0.5、ProbaTireDeplacement 0.1、NbBullet 7、ProbaViolentDeath 0.65、Dispersion 150、DeltaDistance 90、OnHitProbaNormalWeapon 0.06、OnHitProbaOtherWeapon 0.01、IdleLookProba 0.03、ProbaTirUp 0.7、ProbaTirDown 0.2、ViseMenaceTimeMin 1、ViseMenaceTimeMax 7、ProbaViseMenace 0.015、FiringUnitRatio 0.6、DecalageSeFire 0.25、TirEmptyFrames 4、GrenadeFXDelay 1.8、FallingSpeed 3000、DropingSpeed 9000、DropingDistance 10000、TimeToLeaveWorldAfterDroping 2、RegroupSpeed 400、FadeInTime 0.5、MarginApparitionDistance 26、FreeFallRatio 0.02、FreeFallSpeedRatio 4、NoiseMinOscillations 0.5、NoiseMaxOscillations 1.5、HorizontalNoiseAmplitude 2000、OrientationNoiseAmplitude 1.5、OnGroundWaitingTime 2。

### 2.3 兵员数 × 来源 / 样本（对照用）

| NbSoldat | 实例 | Factory 6 (Inf) | Factory 10 (Recon) | Factory 3 (Log) | 样本（unit id / selector / GC / Behaviour / accessor） |
|---:|---:|---:|---:|---:|---|
| 2 | 79 | 70 | 9 | 0 | `Unit_ANZ_MILAN` #18691 / #21322 / #34849 / **#47660** / #59664 |
| 5 | 85 | 41 | 21 | 23 | `Unit_2eme_REP` #18648 / #20999 / #34545 / **#47436** / #59216 |
| 10 | 172 | 147 | 25 | 0 | `Unit_CHI_85_Riflemen` #18880 / #22496 / #35973 / **#48544** / #61446 |
| 15 | 36 | 36 | 0 | 0 | `Unit_FR_CdoMarine` #18996 / #23231 / #36642 / **#49141** / #62518 |

- 5 与 10 人班覆盖全部 23 国；2 人班 22 国（缺 SWE）；15 人班 17 国（缺 ANZ、CAN、DAN、JAP、RFA、TCH）。5 人班包含全部 23 个 Factory 3 指挥班（也就是 25 模块/CommandManager 的 23 个单位）。15 人班全是 Factory 6。
- 原版 `Damage` 的 `MaxDamages`/`MaxHPForHUD` 与兵员数恰好四档同值：2→selector `#21321`/descriptor `#34848`，5→`#20997`/`#34543`，10→`#21024`/`#34567`，15→`#22308`/`#35801`；`CommonDamageDescriptor` 全 `#47434`。**只改 NbSoldat 不会自动改这些共享对象。**
- TTI 座数/挂载数与 NB 无固定对应（10 人班还有 1 座/3 座的；2 人班全 2 座）。`Unit_Soldat_Allemand_Leger_SOLO #19862` 等 SOLO 单位也是 10 人。不要把名字/座数当人数。

## 3. 全部 46 个声明属性（按组）

| # | 组 | 数量 | 字段 | 这一组大概管什么 |
|---:|---|---:|---|---|
| 1 | 兵员 | 1 | `NbSoldatInGroupeCombat` | 唯一按班变化的数值；社区有文档 |
| 2 | 动画接线 | 1 | `AnimationFastAccessor` | 唯一的对象引用；372 个入口、内容全同 |
| 3 | 开火抽象（核心） | 4 | `NbBullet`、`OnHitProbaNormalWeapon`、`OnHitProbaOtherWeapon`、`FiringUnitRatio` | 概率化开火：比例 / 命中 / 子弹数；若被读则直接改 DPS |
| 4 | 姿态 / 瞄准 | 9 | `UpTimeMax`、`UpTimeMin`、`UpProba`、`ProbaTireDeplacement`、`ProbaTirUp`、`ProbaTirDown`、`ViseMenaceTimeMin`、`ViseMenaceTimeMax`、`ProbaViseMenace` | 站起 / 站立-卧倒-移动开火 / 瞄准威胁的概率与时长 |
| 5 | 站位 / 散布 / 重整 | 8 | `DispersionMax`、`SoldatsDistanceMin`、`MargeAnimation`、`MinDistance`、`CoeffRepositionement`、`Dispersion`、`DeltaDistance`、`RegroupSpeed` | 班形散开、士兵间距、归位速度（推测） |
| 6 | 噪声 / 程序化抖动 | 8 | `NoiseMin`、`NoiseMax`、`NoiseTimeMin`、`NoiseTimeMax`、`NoiseMinOscillations`、`NoiseMaxOscillations`、`HorizontalNoiseAmplitude`、`OrientationNoiseAmplitude` | 位置/朝向的噪声区间与幅度；不是声学噪声（推测） |
| 7 | 开火时序 / 特效 | 3 | `DecalageSeFire`、`TirEmptyFrames`、`GrenadeFXDelay` | 开火错峰 / 空帧 / 手雷特效延迟（推测） |
| 8 | 死亡 / 待机 | 3 | `DeathOnExplosionDuration`、`ProbaViolentDeath`、`IdleLookProba` | 剧烈死亡概率、爆炸死亡时长、待机张望（推测） |
| 9 | 空降 / 下落（可能遗留） | 9 | `FallingSpeed`、`DropingSpeed`、`DropingDistance`、`TimeToLeaveWorldAfterDroping`、`FadeInTime`、`MarginApparitionDistance`、`FreeFallRatio`、`FreeFallSpeedRatio`、`OnGroundWaitingTime` | 下落/投放速度与距离、淡入时序；WGRD 未找到入口 |

> 类型 / 填充：372/372 全部填满；除标出者外 372 个实例取值完全相同。`confidence` 是“结构+数值确定、语义推测”的分级——**任何带“推测”的语义都没有实机/反编译证据**。
> 距离换算：74.2857 raw = 1 个距离/散布单位（TPosition 档 780=10.5 m、130=1.75 m、13000=175 m；TK3600 “74.28571429 = 1 spread / 13000=175 m”）。速度：步兵 movement handler `km/h = raw ÷ 78`（1170/1560/1950/2340 → 15/20/25/30 km/h）；总览通用 `raw ÷ 52`；空降速度用哪套未证。时间字段是否秒未证。

### 3.1 兵员（1 字段）

| 字段（prop id） | 类型 | 372 实例取值 | 含义 / 证据（置信） | 改法 / 测试 |
|---|---|---|---|---|
| **`NbSoldatInGroupeCombat`** (835) | Int32 | 2:79、5:85、10:172、15:36（共 372）。样本：#48544=10、#47436=5、#47660=2、#49141=15。 | 班内士兵数（squad size）。WARNO Data Dictionary 对 `NbSoldatInGroupeCombat` 的说明（按语义重述）：这是班内士兵数；Steam WARNO Modding 讨论也称配合 MaxDamages 等可改班人数。WGRD 数据有且仅有 2/5/10/15 四档，且恰等于本班 Damage 槽的 MaxDamages/MaxHPForHUD 四档。 〔确定（结构+社区文档）；WGRD 实机未测〕 | 只改它不会自动改 HP：Damage 的 4 个共享 descriptor 按人数档分（2/5/10/15），要同步 clone Damage selector→descriptor，改 MaxDamages 与 MaxHPForHUD；模型数/开火人数是否跟随未测（GC-T1/UB-T16）。372 个 behaviour 各属一个班，单改只影响该班。 |

### 3.2 动画接线（1 字段）

| 字段（prop id） | 类型 | 372 实例取值 | 含义 / 证据（置信） | 改法 / 测试 |
|---|---|---|---|---|
| **`AnimationFastAccessor`** (872) | ObjectReference → TUnite_Gdc_AnimationFastAccessor | 372/372 有值；372 个不同目标（id 59216–73428），每个 accessor 恰 1 条入边（来自本字段）→ 各 1 个 multiple（372 个不同）→ 各 3 个 leaf（[NULL,62,110,16]）；372 份叶内容完全相同、值共享同一批 TGfxDescriptorAnimation。 | 行为动画入口。指向该班专属 TUnite_Gdc_AnimationFastAccessor（只有 1 字段 ResourceAnimationHolder）→ TMultipleResourceAnimationMapHolder.ResourceAnimationsList（4 槽：[NULL, 62 键, 110 键, 16 键] 的 t_/b_ 状态→TGfxDescriptorAnimation 表）。真正的键与片段在叶子上，accessor 只是入口。它不是 27 个 TCosmeticSkeletalAnimationOperatorDesc 的 biped/STAND accessor（#103129/#103138）。 〔确定（引用链/计数）；运行语义推测〕 | 单个班直接换指针只影响该班（372 个对象不共享）；但换另一个班的 accessor 内容全同，预计没有可见变化（UB-T14）。要自定义动画：clone accessor→multiple→leaf；若要改 clip 的 FileName/PlayInLoop/ForceDuree/Mask/FastAccesKey 还要 clone TGfxDescriptorAnimation（其值被 375 个 leaf 共享）。不要原地改共享 clip；别换成 operator 的 #103129/#103138（槽位不同，未测）。 |

### 3.3 开火抽象（核心）（4 字段）

| 字段（prop id） | 类型 | 372 实例取值 | 含义 / 证据（置信） | 改法 / 测试 |
|---|---|---|---|---|
| **`NbBullet`** (842) | Int32 | 372/372 = 7（唯一值）。旧 NDF_WEAPONS.md L204 的“= 班人数”被数据否定。 | 子弹数 7。372/372 恒为 7，与班人数 2/5/10/15 无关。rd_mod DATA_MODEL L325 把 NbBullet 7、FiringUnitRatio 0.6、OnHitProbaNormalWeapon 0.06 并列为“步兵开火是概率抽象”。可能是每次抽象齐射的子弹数/射线数（不是士兵数）。 〔结构确定；语义强推测（rd_mod 称概率抽象）〕 | UB-T3：7→1 / 14 / 0，观察命中数、DPS、弹道/射速；0 可能无子弹或除零。不要为了改人数动它（改 NbSoldatInGroupeCombat）。 |
| **`OnHitProbaNormalWeapon`** (846) | Float32 | 372/372 = 0.05999999865889549（Float32 的 0.06）。 | “普通武器”命中概率 0.06（6%）。rd_mod 与 NbBullet、FiringUnitRatio 并列为概率抽象；推测步兵每次抽象射击以 6% 概率命中普通武器目标。'Normal' 与 'Other' 的分类标准未说明。 〔结构确定；语义强推测（rd_mod 概率抽象）〕 | UB-T2：0.06→0.30，配步枪与导弹分别测命中率；与 TAmmunition 的 HitRollRule 命中概率分开看（可能独立/相乘，未知）。 |
| **`OnHitProbaOtherWeapon`** (847) | Float32 | 372/372 = 0.009999999776482582（Float32 的 0.01）。 | “其它武器”命中概率 0.01（1%）。与 OnHitProbaNormalWeapon 0.06 成对，可能对应导弹/格斗/特殊武器等其它类别（未证）。 〔结构确定；语义强推测（rd_mod 概率抽象）〕 | UB-T2：0.01→0.05，用反坦克导弹等“Other 候选”测命中率变化；先确定哪些武器算 other。 |
| **`FiringUnitRatio`** (854) | Float32 | 372/372 = 0.6000000238418579（Float32 的 0.6）。 | 开火单位比例 0.6：推测每轮/每次更新只有 60% 的班成员真正开火（比例或概率抽象）。rd_mod DATA_MODEL L325 将它与 NbBullet 7、OnHitProbaNormalWeapon 0.06 并列为步兵开火的概率抽象。 〔结构确定；语义强推测（rd_mod 概率抽象）〕 | 核心平衡旋钮候选；UB-T1：0.6→1.0 / 0.2 / 0.0，记录每轮实际开火人数与 DPS。保留 [0,1]。 |

### 3.4 姿态 / 瞄准（9 字段）

| 字段（prop id） | 类型 | 372 实例取值 | 含义 / 证据（置信） | 改法 / 测试 |
|---|---|---|---|---|
| **`UpTimeMax`** (837) | Float32 | 372/372 = 12.0（唯一值）；UpTimeMin=6.0。 | “起身”状态/检查的最长时长 12（推测秒），与 UpTimeMin 6.0、UpProba 0.4 成对。推测为每次站起持续/等待的最长时间。 〔结构确定；语义推测〕 | 保持 UpTimeMin ≤ UpTimeMax。UB-T6：6/12→1/1 并配 UpProba=1.0 看是否更频繁起身。 |
| **`UpTimeMin`** (838) | Float32 | 372/372 = 6.0（唯一值）。 | “起身”状态/检查的最短时长 6（推测秒），与 UpTimeMax 12.0 成对。 〔结构确定；语义推测〕 | 同上。UB-T6。 |
| **`UpProba`** (839) | Float32 | 372/372 = 0.4000000059604645（Float32 的 0.4）。 | 起身概率 0.4（40%）：与 UpTimeMin/Max 成对，可能是每次计时到期/判定时士兵站起来的概率。 〔结构确定；语义推测〕 | 保持 0..1；UB-T6 设 1.0 / 0.0 对照，观察班在待机/隐蔽时自动起身频率。若 0 仍起身说明不是开关。 |
| **`ProbaTireDeplacement`** (841) | Float32 | 372/372 = 0.10000000149011612（Float32 的 0.1）；三项和=1.0。 | 移动中开火概率 0.1（10%）：与 ProbaTirUp 0.7、ProbaTirDown 0.2 合计恰好 1.0，像“站立开火 / 卧倒开火 / 移动开火”的三选一概率分布。 〔结构确定；语义推测〕 | 改一项必须同步另两项保持合计 1.0；UB-T5 分别设 (1,0,0)/(0,1,0)/(0,0,1) 验证。若被引擎当独立概率，则此假设不成立。 |
| **`ProbaTirUp`** (849) | Float32 | 372/372 = 0.699999988079071（Float32 的 0.7）；三项和=1.0。 | 站立射击概率 0.7（70%）：与 ProbaTirDown 0.2、ProbaTireDeplacement 0.1 合计 1.0，像开火姿态的三选一分布。 〔结构确定；语义推测〕 | 与另两项成组改并保持和为 1.0；UB-T5 单设为 1 看是否总站立开火。 |
| **`ProbaTirDown`** (850) | Float32 | 372/372 = 0.20000000298023224（Float32 的 0.2）。 | 卧倒/趴下射击概率 0.2（20%）；与 ProbaTirUp 0.7、ProbaTireDeplacement 0.1 合计 1.0。 〔结构确定；语义推测〕 | 同 ProbaTirUp：成组改，保持和=1.0；UB-T5。 |
| **`ViseMenaceTimeMin`** (851) | Float32 | 372/372 = 1.0（唯一值）。 | “瞄准威胁”最短时长 1.0（推测秒），与 ViseMenaceTimeMax 7.0、ProbaViseMenace 0.015 成对。推测为警戒瞄准/指向威胁的持续时长下限。 〔结构确定；语义推测〕 | UB-T7：1/7→0.2/0.2 且 ProbaViseMenace→1.0 看是否一直朝敌瞄准；注意与 Up*（起身）分开。 |
| **`ViseMenaceTimeMax`** (852) | Float32 | 372/372 = 7.0（唯一值）。 | “瞄准威胁”最长时长 7.0（推测秒），与 ViseMenaceTimeMin 1.0 成对。 〔结构确定；语义推测〕 | 同上保持 min ≤ max；UB-T7。 |
| **`ProbaViseMenace`** (853) | Float32 | 372/372 = 0.014999999664723873（Float32 的 0.015）。 | “瞄准威胁”概率 0.015（1.5%）：推测待机/无指令时触发警戒瞄准（盯住威胁方向）的概率。 〔结构确定；语义推测〕 | UB-T7 设 1.0 / 0.0。ViseMenace 的“Menace”所指（敌方单位？最近威胁？）与判定频率未知。 |

### 3.5 站位 / 散布 / 重整（8 字段）

| 字段（prop id） | 类型 | 372 实例取值 | 含义 / 证据（置信） | 改法 / 测试 |
|---|---|---|---|---|
| **`DispersionMax`** (831) | Float32 | 372/372 = 187.5；Dispersion = 150.0（187.5/150 = 1.25）。 | 散布上限 187.5（÷74.2857 ≈ 2.52 m）。与 Dispersion 150.0 成对（恰好 = 1.25×Dispersion）；推测为班形/站位散开的上限（或受压制/移动时允许增大的上界）。 〔结构确定；语义推测〕 | 保持 ≥ Dispersion。UB-T4：两个一起放大/归零，再单独只改 Dispersion 看上限是否限制效果。距离换算 74.2857 raw = 1（TK3600 与 TPosition 档一致）。 |
| **`SoldatsDistanceMin`** (832) | Float32 | 372/372 = 500.0（≈6.73 m）。 | 士兵最小间距 500（÷74.2857 ≈ 6.73 m）。名字直指士兵间的最小距离；推测为班成员站位/散开时的最小间隔。 〔结构确定；语义推测〕 | 与 Dispersion/DispersionMax、MinDistance、DeltaDistance、CoeffRepositionement 同簇但精确职责未证。UB-T11：500→2000 或 →0 看站位间距是否随之变化。 |
| **`MargeAnimation`** (833) | Float32 | 372/372 = 0.05000000074505806（Float32 的 0.05）。 | “动画余量” 0.05。可能为动画/归位的容差或切换混合量；单位不明（秒？归一化比例？距离？）。紧挨 SoldatsDistanceMin / MinDistance，属站位相关段。 〔结构确定；语义最不确定〕 | 全库唯一值，无任何社区/引擎说明。不要当距离或秒；改前先备份，尝试 0.5/0.0 观察动画是否跳变。UB-T14 可顺带观察；优先级低。 |
| **`MinDistance`** (834) | Float32 | 372/372 = 10.0（≈0.135 m）。 | 最小距离 10（÷74.2857 ≈ 0.13 m）。数值接近 0，可能是“已到位/停止重定位”的极近阈值，而非士兵间距（那是 SoldatsDistanceMin 500）。 〔结构确定；语义推测〕 | 与 SoldatsDistanceMin(500)、DeltaDistance(90) 同段但数值差 50 倍。UB-T11 单独把 10→500 看是否影响到位判定。不要与 500 的最小士兵间距混用。 |
| **`CoeffRepositionement`** (836) | Float32 | 372/372 = 0.019999999552965164（Float32 的 0.02）。 | 重新站位系数 0.02（repositionnement = 重新定位）。推测为士兵从旧位到站位点的插值/收敛系数或容差比例；归一小数。与 Dispersion/RegroupSpeed/DeltaDistance 同簇。 〔结构确定；语义推测〕 | 无原版对照。尝试 0→0.5 看归位速度/是否抖动（UB-T11）；0.02 可能故意很小以求平滑。不要当百分比整数 2 写。 |
| **`Dispersion`** (844) | Float32 | 372/372 = 150.0（≈2.02 m）；DispersionMax = 187.5（1.25×）。 | 行为级散布/散开 150（÷74.2857 ≈ 2.02 m）。很可能是班成员站位或开火时的散布基准值；不是 TAmmunition.AngleDispersion / DispersionAtMinRange / DispersionAtMaxRange（那是武器弹道散布，另一类）。 〔结构确定；语义推测〕 | UB-T4：150→750 与 →0 看士兵散开/命中散布是否跟着变。距离按 74.2857 raw/m；若你的效果像“枪更不准”，可能是本字段确实在影响开火，需与弹药角度散布分开。 |
| **`DeltaDistance`** (845) | Float32 | 372/372 = 90.0（≈1.21 m）。 | 距离差/步长 90（÷74.2857 ≈ 1.21 m）。邻近 MinDistance(10) 与 SoldatsDistanceMin(500)，可能是重定位/靠拢的距离步进或容差。 〔结构确定；语义推测〕 | UB-T11：90→0 / 900 看归位步长或到位判定。与 SoldatsDistanceMin(500) 一起构成 500 > 90 > 10 的顺序；改时别把含义弄反。 |
| **`RegroupSpeed`** (862) | Float32 | 372/372 = 400.0；对照步兵 Maxspeed 1170:97、1560:122、1950:80、2340:73（raw/78 → 15/20/25/30 km/h）。 | 重整/归位速度 400。同库步兵移动 Maxspeed 为 1170/1560/1950/2340（15/20/25/30 km/h，raw/78），400 明显更慢（≈5.1 km/h）；推测为士兵脱离站位后走回/收拢时的速度。 〔结构确定；语义推测〕 | UB-T10：400→4000 / 40，测停下后归位耗时。不要改它来代替 MouvementHandler.Maxspeed（正常行军速度不在这里）。 |

### 3.6 噪声 / 程序化抖动（8 字段）

| 字段（prop id） | 类型 | 372 实例取值 | 含义 / 证据（置信） | 改法 / 测试 |
|---|---|---|---|---|
| **`NoiseMin`** (827) | Float32 | 372/372 = 35.0（唯一值）；NoiseMin < NoiseMax。 | 噪声下限 35.0。与 NoiseMax 45.0 成对，同组还有 NoiseTimeMin/Max、NoiseMin/MaxOscillations、HorizontalNoiseAmplitude、OrientationNoiseAmplitude。字段簇更像“程序化/待机抖动”的取值区间，而不是声响或隐蔽噪声（本类无任何声音对象引用，且同组字段是 Oscillations/Amplitude/Time）。 〔结构确定；语义推测〕 | 保持 NoiseMin ≤ NoiseMax。含义/量纲（raw 噪声单位？）未知；单测 UB-T12 把整组归零看待机抖动是否消失。不要与 TAmmunition.NoiseDissimulationMalus、Puissance（武器噪声/隐蔽）混为一谈。 |
| **`NoiseMax`** (828) | Float32 | 372/372 = 45.0（唯一值）。 | 噪声上限 45.0，与 NoiseMin 35.0 成对；推测为噪声随机取值的上界。 〔结构确定；语义推测〕 | 与 NoiseMin 成对改；保持 min ≤ max。UB-T12 整组归零/放大对照。 |
| **`NoiseTimeMin`** (829) | Float32 | 372/372 = 2.5（唯一值）。 | 噪声周期/保持时间下限 2.5（推测单位秒），与 NoiseTimeMax 5.0 成对；可能是每次噪声取值/振荡周期的最短时长。 〔结构确定；语义推测〕 | 与 NoiseTimeMax 成对；值若为秒则 2.5–5.0s 一次随机噪声。无实测；UB-T12 可设 0.1/0.1 加速。 |
| **`NoiseTimeMax`** (830) | Float32 | 372/372 = 5.0（唯一值）。 | 噪声周期/保持时间上限 5.0（推测秒），与 NoiseTimeMin 2.5 成对。 〔结构确定；语义推测〕 | 同上；保持 NoiseTimeMin ≤ NoiseTimeMax。 |
| **`NoiseMinOscillations`** (867) | Float32 | 372/372 = 0.5（唯一值）；NoiseMaxOscillations=1.5。 | 噪声振荡下限 0.5，与 NoiseMaxOscillations 1.5 成对；“oscillations”是次数、频率还是幅度未定（数值 0.5–1.5，可能 Hz 或摆动幅度）。 〔结构确定；语义推测〕 | 与 NoiseMaxOscillations 成对；UB-T12 一起归零/放大。 |
| **`NoiseMaxOscillations`** (868) | Float32 | 372/372 = 1.5（唯一值）。 | 噪声振荡上限 1.5，与 NoiseMinOscillations 0.5 成对。 〔结构确定；语义推测〕 | 同上；保持 min ≤ max。 |
| **`HorizontalNoiseAmplitude`** (869) | Float32 | 372/372 = 2000.0（≈26.9 m @74.2857）。 | 水平噪声幅度 2000（÷74.2857 ≈26.9 m 若同一距离尺度）。“水平”与 OrientationNoiseAmplitude 的朝向相对，推测为程序化位置抖动幅度；26.9 m 很大，可能不是简单的位移幅度或并非米尺度。 〔结构确定；语义推测〕 | UB-T12：2000→0 看待机抖动是否消失；若没变化，可能此组不是可见运动噪声或字段未用。不要以米为单位直接改。 |
| **`OrientationNoiseAmplitude`** (870) | Float32 | 372/372 = 1.5（唯一值）。 | 朝向噪声幅度 1.5。若为弧度 ≈86°，若为度则 1.5°——单位未知；与 HorizontalNoiseAmplitude 成对，推测为抖动时的朝向摆幅。 〔结构确定；语义推测〕 | UB-T12 设 0 看士兵待机是否不再转头/摆向；单位未证，别按角度字面换算。 |

### 3.7 开火时序 / 特效（3 字段）

| 字段（prop id） | 类型 | 372 实例取值 | 含义 / 证据（置信） | 改法 / 测试 |
|---|---|---|---|---|
| **`DecalageSeFire`** (855) | Float32 | 372/372 = 0.25（唯一值）。 | “开火错位/偏移” 0.25（décalage = 偏移；se fire 疑为 tir/开火）。推测让士兵开火时刻互相错开 0.25（秒？）或开火前延迟；未见外部引用。 〔结构确定；语义推测〕 | UB-T8：0.25→0 / 1.0，录帧看士兵开火时间差。与 TirEmptyFrames/GrenadeFXDelay 分开改。单位未知，别直接当秒写死。 |
| **`TirEmptyFrames`** (856) | Int32 | 372/372 = 4（唯一值）。 | “空射帧” 4。推测开火循环中的空帧数或开火前摇（用于对齐动画/节奏）；“帧”的帧率与定义未知。与 DecalageSeFire、GrenadeFXDelay 同段。 〔结构确定；语义推测〕 | UB-T8：4→0 / 20，看齐射节奏、首发射击延迟或动画空等；过大可能像卡住。不是人数。 |
| **`GrenadeFXDelay`** (857) | Float32 | 372/372 = 1.7999999523162842（Float32 的 1.8）。 | 手雷特效延迟 1.8（推测秒）：可能为投雷动作到爆炸/特效的延迟。字段位于开火时序段末端。 〔结构确定；语义推测〕 | UB-T8：1.8→0 / 5.0，录掷雷与爆炸/烟雾出现帧。改变它是否影响伤害判定时刻未知。 |

### 3.8 死亡 / 待机（3 字段）

| 字段（prop id） | 类型 | 372 实例取值 | 含义 / 证据（置信） | 改法 / 测试 |
|---|---|---|---|---|
| **`DeathOnExplosionDuration`** (840) | Float32 | 372/372 = 0.5（唯一值）。 | 被爆炸杀死时的死亡时长 0.5（推测秒）：可能是爆炸击杀的倒地/消失过渡时长。与 ProbaViolentDeath 同属死亡表现段。 〔结构确定；语义推测〕 | UB-T13：0.5→0.0 / 2.0，用炮弹/手雷击杀观察死亡动画与尸体出现时间。与 Cadavre 模块的 CadavreDuration/FadingDuration 分开看。 |
| **`ProbaViolentDeath`** (843) | Float32 | 372/372 = 0.6499999761581421（Float32 的 0.65）。 | “剧烈死亡”概率 0.65（65%）：可能是被击杀时触发更夸张死亡表现（弹飞/布娃娃/血腥）的概率。 〔结构确定；语义推测〕 | UB-T13：0.65→0.0 / 1.0 对照，统计死亡动画种类。与 DeathOnExplosionDuration 一起但分开改。 |
| **`IdleLookProba`** (848) | Float32 | 372/372 = 0.029999999329447746（Float32 的 0.03）。 | 待机张望（look）概率 0.03（3%）：推测无敌人/无命令待机时，每次判定让士兵做转头张望 idle 动作的概率。 〔结构确定；语义推测〕 | UB-T9：0.03→1.0 / 0.0；若动画频率不变说明字段未用或判定单位不同。不要与 ProbaViseMenace（瞄准威胁）混。 |

### 3.9 空降 / 下落（可能遗留）（9 字段）

| 字段（prop id） | 类型 | 372 实例取值 | 含义 / 证据（置信） | 改法 / 测试 |
|---|---|---|---|---|
| **`FallingSpeed`** (858) | Float32 | 372/372 = 3000.0（≈38.5 km/h @raw/78；≈57.7 km/h @raw/52）。 | 下落速度 3000。若沿用步兵速度 scale（km/h = raw/78）≈38.5 km/h（10.7 m/s）；若用通用 raw/52 ≈57.7 km/h。与 DropingSpeed 9000 是不同档，可能自由落体/伞降两阶段。 〔结构确定；语义/触发均推测〕 | WGRD 正常玩法没有找到伞降/空投入口；可能是遗留字段（UB-T15）。不要把它当普通移动速度（普通移动在 MouvementHandler.Maxspeed）。 |
| **`DropingSpeed`** (859) | Float32 | 372/372 = 9000.0（≈115 km/h @raw/78）。 | 投放/下降速度 9000。按步兵 raw/78 ≈115.4 km/h（32.1 m/s）；按通用 raw/52 ≈173 km/h。与 FallingSpeed 3000 同属空降/下落段。 〔结构确定；语义/触发均推测〕 | 同 FallingSpeed；UB-T15。拼写是 Droping（一个 p），搜索资料时注意。 |
| **`DropingDistance`** (860) | Float32 | 372/372 = 10000.0（≈134.6 m）。 | 投放距离 10000。按距离换算 74.2857 raw/m ≈134.6 m。与 FallingSpeed/DropingSpeed/FreeFall*/OnGroundWaitingTime 同簇；可能为投放/开伞的高度或水平距离。 〔结构确定；语义/触发均推测〕 | 单位换算按距离档；无已证实触发入口，UB-T15。不要当视野/射程。 |
| **`TimeToLeaveWorldAfterDroping`** (861) | Float32 | 372/372 = 2.0（唯一值）。 | 投放后离开世界的等待时间 2.0（推测秒）：可能为落地/投送后在该状态停留多久再移出世界或切回正常状态。 〔结构确定；语义/触发均推测〕 | UB-T15；无入口时只能标为未用/遗留。 |
| **`FadeInTime`** (863) | Float32 | 372/372 = 0.5（唯一值）。 | 淡入时间 0.5（推测秒）。位于空降/下落段，可能用于投放/出现时的渐显；也与 MarginApparitionDistance 相邻。 〔结构确定；语义推测〕 | UB-T15；语义未证。不是所有单位的常规生成淡入（未测）。 |
| **`MarginApparitionDistance`** (864) | Float32 | 372/372 = 26.0（≈0.35 m @74.2857 raw/m）。 | “出现余量距离” 26。按 74.2857 raw/m ≈0.35 m（若同一距离尺度）。紧随 FadeInTime 之后，可能为出现/渐显的边界距离；量很小，也可能不是距离尺度。 〔结构确定；语义推测〕 | 最不确定的字段之一；UB-T15 或放弃。不要按名字当“可视距离”。 |
| **`FreeFallRatio`** (865) | Float32 | 372/372 = 0.019999999552965164（Float32 的 0.02）。 | 自由落体比例 0.02（2%）：可能为下落过程中自由落体段的占比/阈值。与 FreeFallSpeedRatio 4.0 成对。 〔结构确定；语义推测〕 | UB-T15；先找触发入口。若与 DropingDistance 相乘，0.02×134.6 m≈2.7 m，很小，说明语义未必是长度比例。 |
| **`FreeFallSpeedRatio`** (866) | Float32 | 372/372 = 4.0（唯一值）。 | 自由落体速度倍率 4.0：可能是自由落体阶段相对基础下落速度（FallingSpeed 3000）的倍率（×4=12000 速度 raw？）。 〔结构确定；语义推测〕 | UB-T15；与 FallingSpeed 一起改才可能看到效果。 |
| **`OnGroundWaitingTime`** (871) | Float32 | 372/372 = 2.0（唯一值）。 | 落地等待时间 2.0（推测秒）：“OnGroundWaitingTime”，可能为落地后等待多久再行动/离场。与空降/下落段相邻。 〔结构确定；语义推测〕 | UB-T15；无入口时只是未用/遗留候选。 |


## 4. 动画子图：AnimationFastAccessor → 62/110/16 键表

`AnimationFastAccessor` 是本类唯一的 ObjectReference，也是 46 字段里除 NbSoldat 外**唯一变化**的字段。但它不是“每班不同动画”：入口对象都不同，内容却全同。

```text
Unit_CHI_85_Riflemen #18880 → GroupeCombat selector #22496 → GC #35973
→ BehaviourDescriptor #48544
→ AnimationFastAccessor #61446            (TUnite_Gdc_AnimationFastAccessor; 仅 1 字段 ResourceAnimationHolder)
→ ResourceAnimationHolder #82687          (TMultipleResourceAnimationMapHolder; 仅 1 字段 ResourceAnimationsList)
→ ResourceAnimationsList [ NULL, #95221 (62 键), #95222 (110 键), #95223 (16 键) ]
   #95221 → TResourceAnimationMapHolder.ResourceAnimations: MapList { t_course→#102937, b_course→#102938, t_course2→#102939, … }
   #95222 → 110 键（_suppressed 等受压/受压制状态变体）
   #95223 → 16 键（_special 等 bazooka/特殊状态变体）
```

| 层 | 类 | 全库实例 | 与本类 372 的关系 |
|---|---|---:|---|
| accessor | `TUnite_Gdc_AnimationFastAccessor` | 399 | 372 个入边来自 `Behaviour.AnimationFastAccessor`；另 27 来自 `TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor`（两集合不交）；399 个入度全 1 |
| multiple | `TMultipleResourceAnimationMapHolder` | 400 | 399 个被 accessor 引用（399 不同）；372 个属于本类；唯一未用 #114362 |
| leaf | `TResourceAnimationMapHolder` | 1,149 | 本类 372×3 = 1,116；operator 链 30 + 未用 #114362 的 3 = 33；leaf 入度全 1 |
| clip | `TGfxDescriptorAnimation` | 309 | 1149 个 leaf 共用到 273 个；172 个各被 375 个 leaf 用（91.4% 条目）……叶值共享 |

**事实（本轮重算）**

- 372 个 behaviour accessor 互不重复（59216–73428）；372 个 multiple 互不重复；1,116 个 leaf 互不重复。**但** 372 个 multiple 的 `ResourceAnimationsList` 长度全 4、模式全是 `[NULL, 62键, 110键, 16键]`；372 组三叶的内容签名（key→gfx id 全序列）**只有 1 种**。
- 全库 leaf 的 key 数分布：62:375、110:375、16:373、2:25、80:1；内容 7 组（62/110/16 三主组 + 25 个 2 键乘员（3 种内容）+ 1 个 80 键未接 `_replace`）。本类 372 个班各取 62/110/16 三主组各 1 个。
- leaf 值共享：1149 个 leaf 共引用 273 个 distinct gfx（全库 309）；usage：375×172、373×15、374×1、17×2、7×2、1×81。例：62 键 leaf #95221 的 `t_course→#102937`、`b_course→#102938`；改 #102937 的 FileName 会同时改 375 个 leaf 的 t_course。
- 27 个 operator accessor 是**另一套**：2 个共享 operator #94255/#94263 分别被 372/370 个 TDepictionTemplate 引用，其 accessor `#103129`（→#108710，[NULL,62,110,NULL]）/`#103138`（→#108717，[NULL,62,110,16]）；另 25 个乘员 operator 各 1 个 2 键 leaf。**不要改、也不要和本类 372 个混**（operator 侧 396/399 可达、3 个晚出乘员不可达等详见 [TUnite_Gdc_AnimationFastAccessor.md](TUnite_Gdc_AnimationFastAccessor.md)）。

**怎么用**：单改一个班只换该 behaviour 的指针即可（其 372 个对象互不共享）；但把 A 班换成 B 班的 accessor 预计无变化（内容全同，UB-T14）。要自定义某班动画：clone accessor → multiple → 目标 leaf；只改 key 映射可把 value 换成已有 gfx；要改 clip 的 `FileName`/`PlayInLoop`/`ForceDuree`/`Mask`/`FastAccesKey` 则还要 clone `TGfxDescriptorAnimation`（以及 FastAccesKey/Mask），否则波及上百个 leaf。详见 [TResourceAnimationMapHolder.md](TResourceAnimationMapHolder.md)。

## 5. 引用关系（全库 ObjectReference 扫描）

**出边（本类 →）**

| 字段 | 条数 | 目标 | 去重 / 入边 |
|---|---:|---|---|
| `AnimationFastAccessor` | 372 | `TUnite_Gdc_AnimationFastAccessor` | 372 个不同（59216–73428）；每 target 入度 1，全部来自本字段 |

**入边（→ 本类）**

- `TGroupeCombatModuleDescriptor.BehaviourDescriptor`：**372 条 / 372 个对象**，每个 behaviour 恰 1 条；**全库没有其它类/字段**引用本类。
- 上溯：372 个 GC（各 1 个 selector.Default）→ 372 个 selector（各 1 个 unit Modules['GroupeCombat']）→ 372 个步兵单位（18648–20211）。无 unit 直挂、无 List 入边。

**共享图一句话版**：372 个 behaviour / accessor / multiple / leaf **对象**各自专属、互不共享；**共享在叶值**（TGfxDescriptorAnimation 172×375 等）与 27 个 operator accessor（不属于本类）。要改动画 clip 必须先 clone。

**T-34**：`Unit_T34_85M #19914` 的 25 个模块无 GroupeCombat，两座炮塔是 TTurretTwoAxisDescriptor #53659/#53660；T-34 子图不含本类。本类不用于坦克/车/机/舰。

**克隆策略**：每个 behaviour 只属一个班（入度 1），单改不必 clone；但 `core/deep_clone.py` 的 `CLONE_CLASSES`（L19–32）**不含** TUniteBehaviourDescriptor、TGroupeCombatModuleDescriptor、TUnite_Gdc_AnimationFastAccessor、TMultipleResourceAnimationMapHolder、TResourceAnimationMapHolder。虽然 TModuleSelector 在白名单，selector.Default 的 GC 不在，**深克隆出的单位 selector.Default 仍指原 GC**（即共享原 behaviour）。要在克隆单位里独立行为：手动 clone selector → GC → behaviour → accessor → multiple → leaf → 要改的 clip，并把 selector.Default 重接；或先扩 CLONE_CLASSES。

## 6. 样本全值

### 6.1 `Unit_CHI_85_Riflemen #18880` → `Behaviour #48544`（10 人，主样本）

```text
#18880 (TUniteAuSolDescriptor; 24 modules; Factory 6; Category 3; UnitMovingType 1; CHI; 1983)
→ Modules["GroupeCombat"] TModuleSelector #22496 (Default)
→ TGroupeCombatModuleDescriptor #35973
→ BehaviourDescriptor TUniteBehaviourDescriptor #48544
→ AnimationFastAccessor #61446 → TUnite_Gdc_AnimationFastAccessor
   → ResourceAnimationHolder #82687 → [NULL, #95221(62), #95222(110), #95223(16)]
```

`#48544` 的全部 46 个值（raw 值；ObjectReference 写目标 id；浮点是 Float32 精确表示）：

```json
{
  "AnimationFastAccessor": 61446,
  "CoeffRepositionement": 0.019999999552965164,
  "DeathOnExplosionDuration": 0.5,
  "DecalageSeFire": 0.25,
  "DeltaDistance": 90.0,
  "Dispersion": 150.0,
  "DispersionMax": 187.5,
  "DropingDistance": 10000.0,
  "DropingSpeed": 9000.0,
  "FadeInTime": 0.5,
  "FallingSpeed": 3000.0,
  "FiringUnitRatio": 0.6000000238418579,
  "FreeFallRatio": 0.019999999552965164,
  "FreeFallSpeedRatio": 4.0,
  "GrenadeFXDelay": 1.7999999523162842,
  "HorizontalNoiseAmplitude": 2000.0,
  "IdleLookProba": 0.029999999329447746,
  "MargeAnimation": 0.05000000074505806,
  "MarginApparitionDistance": 26.0,
  "MinDistance": 10.0,
  "NbBullet": 7,
  "NbSoldatInGroupeCombat": 10,
  "NoiseMax": 45.0,
  "NoiseMaxOscillations": 1.5,
  "NoiseMin": 35.0,
  "NoiseMinOscillations": 0.5,
  "NoiseTimeMax": 5.0,
  "NoiseTimeMin": 2.5,
  "OnGroundWaitingTime": 2.0,
  "OnHitProbaNormalWeapon": 0.05999999865889549,
  "OnHitProbaOtherWeapon": 0.009999999776482582,
  "OrientationNoiseAmplitude": 1.5,
  "ProbaTirDown": 0.20000000298023224,
  "ProbaTirUp": 0.699999988079071,
  "ProbaTireDeplacement": 0.10000000149011612,
  "ProbaViolentDeath": 0.6499999761581421,
  "ProbaViseMenace": 0.014999999664723873,
  "RegroupSpeed": 400.0,
  "SoldatsDistanceMin": 500.0,
  "TimeToLeaveWorldAfterDroping": 2.0,
  "TirEmptyFrames": 4,
  "UpProba": 0.4000000059604645,
  "UpTimeMax": 12.0,
  "UpTimeMin": 6.0,
  "ViseMenaceTimeMax": 7.0,
  "ViseMenaceTimeMin": 1.0
}
```

### 6.2 `Unit_2eme_REP #18648` → `Behaviour #47436`（5 人，指挥班）

`#18648`（25 modules，含 CommandManager，Factory 3，FR 1975）→ selector `#20999` → GC `#34545` → Behaviour `#47436` → accessor `#59216` → multiple `#81337` → [NULL, #94248, #94249, #94250]。

`#47436` 与 `#48544` 的 46 值**只差 2 个**：

| 字段 | #48544 (CHI_85_Riflemen, 10 人) | #47436 (2eme_REP, 5 人) |
|---|---:|---:|
| `NbSoldatInGroupeCombat` | 10 | **5** |
| `AnimationFastAccessor` | 61446 | **59216** |
| 其余 44 个字段 | 同 §6.1 | **完全相同** |

### 6.3 另两档（2 人 / 15 人）与 4 档对照

| NbSoldat | 单位 / id | selector → GC | Behaviour | accessor → multiple | leaves [1,2,3] |
|---:|---|---|---|---|---|
| 2 | `Unit_ANZ_MILAN` #18691 | #21322 → #34849 | **#47660** | #59664 → #81634 | #94528 / #94529 / #94530 |
| 5 | `Unit_2eme_REP` #18648 | #20999 → #34545 | **#47436** | #59216 → #81337 | #94248 / #94249 / #94250 |
| 10 | `Unit_CHI_85_Riflemen` #18880 | #22496 → #35973 | **#48544** | #61446 → #82687 | #95221 / #95222 / #95223 |
| 15 | `Unit_FR_CdoMarine` #18996 | #23231 → #36642 | **#49141** | #62518 → #83320 | #95742 / #95743 / #95744 |

- 四档 Behaviour 的 44 个数值字段完全相同；只有 `NbSoldatInGroupeCombat` 与 `AnimationFastAccessor`（含其下游 id）不同。
- 四档的 `Damage.MaxDamages/MaxHPForHUD` 恰为 2/5/10/15（§2.3）；但通过的是 4 个共享 Damage descriptor，与 behaviour 无对象引用关系。

## 7. 怎么用 / 怎么改

**面包屑（对象页）**：`Unit_CHI_85_Riflemen #18880` › `Modules["GroupeCombat"] TModuleSelector #22496` › `Default TGroupeCombatModuleDescriptor #35973` › `BehaviourDescriptor TUniteBehaviourDescriptor #48544`。此后 46 个字段就是全部直属属性；AnimationFastAccessor 可以再点进 accessor→multiple→leaf→gfx。

**选哪个班当模板**：10 人用 `Unit_CHI_85_Riflemen #18880`（#48544；4 挂载，动作键 1–4 齐全）；5 人用 `Unit_2eme_REP #18648`（#47436；指挥班）；2 人用 `Unit_ANZ_MILAN #18691`（#47660；3 挂载、只有 1/3 动作键）；15 人用 `Unit_FR_CdoMarine #18996`（#49141）。要改人数优先换到同人数的模板 + Damage，而不是只改一个 Int。

**改数值（单班）**：

1. 先备份 NDF；确认目标是哪个 unit → GC → behaviour（不要改错 #48544 等）。
2. 直接改该 behaviour 的 Float32/Int32。**372 个 behaviour 只被自己的 GC 引用，改一个只影响一个班**；不要为了“怕共享”重复 clone 出 372 套。若只用项目文件/编辑器，按 lead 的通道写回。
3. 一次只改一个字段，记录前后；对照 §3 的“改法/测试”。min/max 成对、三个 Tir 概率和为 1、概率保持 [0,1]。
4. 兵员数：`NbSoldatInGroupeCombat` 与 `Damage.MaxDamages/MaxHPForHUD` 分开；要同步就 clone 对应 Damage selector+descriptor，不能原地改 4 个共享件（#34848/#34543/#34567/#35801）。
5. 动画：一般别动。要自定义就 clone 整链（accessor→multiple→leaf）；改 clip 字段还要 clone TGfxDescriptorAnimation；不要碰共享 gfx（172×375）与 operator 的 #103129/#103138。

**要 clone 什么（速查）**

| 目的 | 改哪个 | 必须 clone 的链 |
|---|---|---|
| 单班调一个数值 | 该 unit 的 Behaviour 字段 | 无需 clone（该对象专属）；备份 NDF 即可 |
| 做“N 人班” | `NbSoldatInGroupeCombat` | Behaviour（本人）+ Damage selector→descriptor（若同步 HP；原 descriptor 共享） |
| 换动画/调动画 | `AnimationFastAccessor` 或下游 | accessor → multiple → leaf；改 clip 字段再 clone gfx（→FastAccesKey/Mask） |
| 复制整个单位仍要独立行为 | 行为链 | selector → GC → Behaviour → accessor → multiple → leaf；重接 selector.Default（deep_clone 不会自动做） |
| 只打补丁改 1 个班 | 直接改 #48544 等 | 无；但确认 372 个对象不是共享的（它们各 1 条入边） |

**别做的事**：不要把本类加到非步兵上试“通用行为”；不要原地改 27 个 operator accessor 或共享 gfx；不要把 `NbBullet` 当人数；不要只改 NbSoldat 就期待 HP/模型跟着变；不要给本类添加未声明属性；不要凭字段名把 MargeAnimation/DecalageSeFire 当秒或把 Noise 当声学。

## 8. 坑（Pitfalls）

1. 44/46 字段在 372 个实例上完全同值，只有 NbSoldatInGroupeCombat（2/5/10/15 → 79/85/172/36）与 AnimationFastAccessor（372 个不同目标）变。372 个对象不是 372 套行为模板，而是同一模板的 372 份拷贝。
2. 372 个 behaviour 对象不共享（每个 1 条入边），但动画链是“对象新、内容同”：372 个 accessor、372 个 multiple、1116 个 leaf 的 ID 全不同，叶内容却 372 份逐条一致（62/110/16 键；同指向那批 TGfxDescriptorAnimation）。把 A 班的 AnimationFastAccessor 换成 B 班的，预计看不到任何变化（未测，UB-T14）。
3. T-34 不用：Unit_T34_85M #19914 的 25 个模块无 GroupeCombat；本类唯一入边是 TGroupeCombatModuleDescriptor.BehaviourDescriptor，全库没有其它类指向本类。
4. 本类没有 ClassNameForDebug、没有 _ShortDatabaseName（46 个声明属性里没有）；/unit 面包屑只能用单位名或对象 id，不能像别的模块那样按类内短名命名。
5. NbSoldatInGroupeCombat 不是 HP。原版 2/5/10/15 与 4 个共享 Damage descriptor 的 MaxDamages/MaxHPForHUD 恰好同档，但改 behaviour 不会自动改 Damage；要同步需 clone Damage 的 selector → descriptor 再改 MaxDamages/MaxHPForHUD（2→#34848、5→#34543、10→#34567、15→#35801，selector #21321/#20997/#21024/#22308）。只改一个是否影响模型数/开火人数未测（GC-T1 / UB-T16）。
6. NbBullet 恒 7，不是班人数。旧 docs/NDF_WEAPONS.md L204 写“步兵班的子弹起点数 = 班人数，全部 7”，后句“全部 7”已与 2/5/10/15 四档矛盾；本轮重算 372 个实例 NbBullet 全是 7。
7. NbSoldatInGroupeCombat 也不一定等于可见模型数：模型走 GC.GfxWeaponModels→TWeaponModelHolder（GfxWeaponModel 普通兵 / GfxSecondaryWeaponModel 组长），本类没有模型引用。要改“看起来几个人”须同时看 holder/模板/动作；GC-T1 才测。
8. core/deep_clone.py 的 CLONE_CLASSES（L19–32）不含 TUniteBehaviourDescriptor、TGroupeCombatModuleDescriptor、TUnite_Gdc_AnimationFastAccessor、TMultipleResourceAnimationMapHolder、TResourceAnimationMapHolder；虽然 TModuleSelector 在白名单里，但它的 Default（GC）不在，克隆单位后 selector.Default 仍指原 GC（行为链共享）。要独立须自行扩白名单或逐层 clone 并重接。
9. 动画叶的 TGfxDescriptorAnimation 是共享值：1149 个 leaf 共引用 273 个 gfx；172 个各被 375 个 leaf 用（91.4% 条目）、15 个×373、1 个×374、2 个×17、2 个×7、81 个×1。在 leaf 上只换 value 到已有 gfx 可以；要改 gfx 的 FileName/PlayInLoop/ForceDuree/Mask/FastAccesKey 必须先 clone gfx（以及 FastAccesKey/Mask），否则波及大片步兵。
10. 别把 BehaviourDescriptor.AnimationFastAccessor 与 TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor 混：全库 399 个 accessor=372（本类）+27（operator），两类不交。operator 的 2 个共享对象 #94255/#94263 分别被 372/370 个武器模板引用，其 accessor #103129（→#108710，[NULL,62,110,NULL]）与 #103138（→#108717，[NULL,62,110,16]）；改它们影响全部步兵武器的 biped/STAND 动画。
11. 距离换算：74.2857 raw = 1 个距离/散布单位（TK3600：13000=175 m、74.28571429=1 spread；TPosition 档：780=10.5 m、130=1.75 m、13000=175 m）。于是 Dispersion 150≈2.02 m、DispersionMax 187.5≈2.52 m、SoldatsDistanceMin 500≈6.73 m、DeltaDistance 90≈1.21 m、MinDistance 10≈0.135 m、DropingDistance 10000≈134.6 m、HorizontalNoiseAmplitude 2000≈26.9 m、MarginApparitionDistance 26≈0.35 m。
12. 速度换算要小心：本库步兵移动 handler 的 km/h=raw/78（Maxspeed 1170/1560/1950/2340 → 15/20/25/30 km/h），通用总览给的是 km/h=raw/52。RegroupSpeed 400 按 raw/78 才≈5.1 km/h；FallingSpeed 3000≈38.5 km/h、DropingSpeed 9000≈115.4 km/h（按 raw/78）；空降速度是否也用同一尺度未证。不要拿“米/秒”硬套。
13. 这里的 Noise 不是声学噪声：本类没有任何声音引用，同组是 NoiseTime、Oscillations、HorizontalNoiseAmplitude、OrientationNoiseAmplitude（幅度/振荡/时间），更像程序化待机抖动的区间。不要与武器噪声 TAmmunition.Puissance / NoiseDissimulationMalus（隐蔽惩罚）混。
14. 这里的 Dispersion/DispersionMax 不是 TAmmunition.AngleDispersion / DispersionAtMinRange / DispersionAtMaxRange（后者是武器弹道散布）。本类没有弹药引用；它位于步兵行为表，更可能是班形/站位散开参数。
15. ProbaTirUp 0.7 + ProbaTirDown 0.2 + ProbaTireDeplacement 0.1 = 1.0，像三选一的姿态-开火分布；改一个必须同步另两个保持和 1.0。若想验证不是三选一，UB-T5 用 (1,0,0)/(0,1,0)/(0,0,1) 观察。
16. 成对 min/max 保持顺序：NoiseMin 35 < NoiseMax 45；NoiseTimeMin 2.5 < NoiseTimeMax 5；NoiseMinOscillations 0.5 < NoiseMaxOscillations 1.5；UpTimeMin 6 < UpTimeMax 12；ViseMenaceTimeMin 1 < ViseMenaceTimeMax 7；Dispersion 150 < DispersionMax 187.5。原版全部成立；反序会怎样未知。
17. 概率字段（UpProba、ProbaTirUp/Down/Deplacement、ProbaViseMenace、ProbaViolentDeath、IdleLookProba、FiringUnitRatio、OnHitProbaNormalWeapon、OnHitProbaOtherWeapon）原版都在 [0,1]。别写 6 代表 6%；写 0.06。0 不一定表示关闭（阈值/分支未知）。
18. Float32 存储会有二进制尾差：0.6→0.6000000238418579、0.05→0.05000000074505806、0.02→0.019999999552965164、0.03→0.029999999329447746、0.015→0.014999999664723873……比较时取容差；不要用十进制字符串精确相等判断。3 个 Int32 是 NbSoldatInGroupeCombat、NbBullet、TirEmptyFrames，写小数会类型错。
19. Air-drop/fall 9 字段（FallingSpeed、DropingSpeed、DropingDistance、TimeToLeaveWorldAfterDroping、FadeInTime、MarginApparitionDistance、FreeFallRatio、FreeFallSpeedRatio、OnGroundWaitingTime）在 WGRD 正常玩法没找到触发入口（无伞降机制；空降只是牌组特化 token）。可能是 R.U.S.E./前作遗留或引擎内部仍读；不要花太多时间盲改，UB-T15 也未必有入口。
20. 单位/含义最不确定的 5 个：MargeAnimation（0.05）、CoeffRepositionement（0.02）、DecalageSeFire（0.25）、TirEmptyFrames（4）、OrientationNoiseAmplitude（1.5）——别假设它们是秒/米/弧度；没有任何社区说明。
21. FiringUnitRatio / OnHitProbaNormalWeapon / OnHitProbaOtherWeapon / NbBullet 若真按 rd_mod 的“概率抽象”工作，改它们会直接改步兵 DPS，属平衡核心；一次只改一个并配对照（UB-T1/T2/T3），同步考虑 TAmmunition.HitRollRule（命中概率）与射速。
22. 本类不是“单位通用行为表”：372/372 挂在步兵 GC 上；T-34/坦克/车/机/舰都没有。它也不负责模型、尸体、移动速度、HP——那些在 GfxWeaponModels（GC 上）、Cadavre、MouvementHandler、Damage 槽里。
23. 不要往本类添加未声明的属性（例如 _ShortDatabaseName、ClassNameForDebug）并期待引擎读取；46 个声明属性之外的键没有先例。所有 372 个对象都填满 46 字段，无“缺省回落”可参考。
24. ObjectReference 存的是 (目标 id, 类 id 185)。AnimationFastAccessor 不要写 null/0/自造 id；若换，只能换成真实 TUnite_Gdc_AnimationFastAccessor。操作对象页时先备份 NDF；本档案所有实验都是 not_run。

## 9. 证据（可复核）

1. schema_reference.json：TUniteBehaviourDescriptor objects=372，46 个声明属性全部 used=372/372（fill=1.0），无 0 填充字段；与 core/ndf.py 回库重算一致。
2. 回库：everything.ndfbin 375 类 / 126,019 对象；本类 class_id=146，prop id 827–872；372 个实例 id 47436–55058；每个对象恰好 46 个已声明属性（各出现一次），无未声明属性、无 _ShortDatabaseName、无 ClassNameForDebug、无空值。类型计数：42 个 Float32（15,624 个值）+ 3 个 Int32（1,116）+ 1 个 ObjectReference（372）。3 个 Int32=NbSoldatInGroupeCombat(#835)、NbBullet(#842)、TirEmptyFrames(#856)。
3. 取值 distinct：44 个字段 distinct=1；NbSoldatInGroupeCombat 2:79 / 5:85 / 10:172 / 15:36；AnimationFastAccessor 372 个不同值（59216–73428，最小/最大）。
4. 入边（递归扫全部 ObjectReference，含 List/Map/MapList 内嵌）：指向 372 个 behaviour 的共 372 条，全部来自 TGroupeCombatModuleDescriptor.BehaviourDescriptor；每个 behaviour 入度恰 1；没有其它类/字段。
5. 上溯：372 个 TGroupeCombatModuleDescriptor（34545–43142）各被一个 TModuleSelector.Default 引用（372 个 selector、互不共享；ControllerName 全 GroupeCombatController）；每个 selector 各被一个 TUniteAuSolDescriptor 的 Modules[13]{'GroupeCombat'} 引用（372 条）。372 个单位 id 18648–20211；全部 UnitMovingType=1、Category=3；23 国；Factory 6:294 / 10:55 / 3:23；模块数 24:349、25:23。
6. NbSoldat × Factory：2 = 6:70 + 10:9（79）；5 = 6:41 + 10:21 + 3:23（85）；10 = 6:147 + 10:25（172）；15 = 6:36（36）。15 人班只在 Factory 6；5 人班含全部 23 个 Factory 3 指挥班（也是 25 模块/CommandManager 的 23 个）；5 与 10 人班覆盖全部 23 国；2 人班 22 国（缺 SWE）；15 人班 17 国（缺 ANZ、CAN、DAN、JAP、RFA、TCH）。
7. 动画：TUnite_Gdc_AnimationFastAccessor 全库 399 个 = 372（入边全来自 Behaviour.AnimationFastAccessor）+ 27（入边全来自 TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor）；399 个入度全=1；372 个 behaviour accessor 互不重复。
8. 399 个 accessor 各指向 399 个不同 TMultipleResourceAnimationMapHolder（全库 400；1 个未用 #114362）；372 个 behaviour 的 multiple 的 ResourceAnimationsList 长度都=4，模式全 [NULL, 62 键, 110 键, 16 键]，372 个 multiple id 互不重复。
9. 叶 TResourceAnimationMapHolder 全库 1149 个（各入度 1，全被引用）；key 数分布 62:375、110:375、16:373、2:25、80:1；内容 7 个 distinct 组。372 个 behaviour 的 3 个叶内容签名全部相同（62 内容组 375 份、110 内容组 375 份、16 内容组 373 份；372 个 behaviour 各取同一内容组各 1 个）。
10. 叶值共享：1149 个 leaf 共引用 273 个 distinct TGfxDescriptorAnimation（全库 309）；usage hist：375×172、373×15、374×1、17×2、7×2、1×81。例：62 键叶 #95221 的 t_course→#102937、b_course→#102938（#95221 有 62 个键、62 个不同目标）。
11. 样本链 CHI_85_Riflemen：unit #18880 → sel #22496 → GC #35973 → Behaviour #48544 → accessor #61446 → multiple #82687 → [NULL, #95221(62键), #95222(110键), #95223(16键)]；#95221 首三键 t_course→102937、b_course→102938、t_course2→102939。
12. 样本链 2eme_REP：unit #18648 → sel #20999 → GC #34545 → Behaviour #47436 → accessor #59216 → multiple #81337 → [NULL,#94248,#94249,#94250]。
13. 另两档：Unit_ANZ_MILAN #18691（2 人）→ sel #21322 → GC #34849 → Behaviour #47660 → accessor #59664 → multiple #81634 → [NULL,#94528,#94529,#94530]；Unit_FR_CdoMarine #18996（15 人）→ sel #23231 → GC #36642 → Behaviour #49141 → accessor #62518 → multiple #83320 → [NULL,#95742,#95743,#95744]。
14. T-34：Unit_T34_85M #19914 的 25 个模块里没有 GroupeCombat；全库 372 条入边全走 GC.BehaviourDescriptor，T-34 子图不含本类。
15. core/deep_clone.py L19–32 CLONE_CLASSES 不含 TUniteBehaviourDescriptor / TGroupeCombatModuleDescriptor / TUnite_Gdc_AnimationFastAccessor / TMultipleResourceAnimationMapHolder / TResourceAnimationMapHolder（有 TModuleSelector，但其 Default 的 GC 不在名单）→ 深克隆步兵单位时行为链仍共享原对象。
16. RTTI：archive/shelved/reverse_engineering/re_rtti.txt L7874 有 .?AVTUniteBehaviourDescriptor@IA@Eugen@@（IA 命名空间），另有 5 条 TPropertyTraits/属性 trait 符号（共 6 行 RTTI）；只证明类存在/属性注册，不含字段使用语义。全库类名含 Behaviour 的只有 TUniteBehaviourDescriptor。
17. 社区：WARNO Data Dictionary 仅给 NbSoldatInGroupeCombat='The squad's size in number of soldiers'，并说改 MaxDamages 不会自动改人数、须同时改 NbSoldatInGroupeCombat 与 Depiction；Steam WARNO Modding 讨论称改 NbSoldatInGroupeCombat/MaxDamages 等能改班人数。TK3600 cheat sheet 给 74.28571429=1 spread、13000=175 m 与步兵开火外观走 GroupeCombat→GfxWeaponModels→Actions；rd_mod DATA_MODEL L274 说本类='散布、开火概率、倒地、跳车'，L325 说'步兵开火是概率抽象（NbBullet 7、FiringUnitRatio 0.6、OnHitProbaNormalWeapon 0.06）'。
18. 旧文校正：docs/NDF_WEAPONS.md L204 'NbBullet = 步兵班的子弹起点数 = 班人数，全部 7' 自相矛盾；本轮全部 372 个实例 NbBullet=7，而 NbSoldat 仅 2/5/10/15，两者无关。
19. 搜过 TUniteBehaviourDescriptor / FiringUnitRatio / OnHitProbaNormalWeapon / ProbaTirUp / ViseMenaceTimeMin / NoiseMinOscillations / NbSoldatInGroupeCombat / SoldatsDistanceMin / DropingDistance / AnimationFastAccessor 等关键词：除 WARNO NbSoldat 条目、rd_mod 与 TK3600 上述泛述外，没有逐字段说明；Modding guide（Google Docs）正文 2026-12-21 抓取超时。

## 10. 实验规格（16 条，全部 `not_run`；由 lead 的统一测试通道执行；子 Agent 不启动游戏）

| id | 状态 | 做什么 | 预期 / 要回答什么 |
|---|---|---|---|
| **UB-T1** | `not_run` | 复制 Unit_CHI_85_Riflemen #18880（含 GroupeCombat 链），克隆 Behaviour #48544 并接回；A: FiringUnitRatio 0.6→1.0，B: →0.2，C: →0.0。对同一固定目标齐射，逐轮记录实际开火人数、射击次数、命中数与 DPS。 | 未执行。预期：开火人数比例随值近似线性（0.6≈6/10 人；1.0≈10/10）；若 0.0 仍能射击则它不是开关。回答 FiringUnitRatio 是否=同轮开火士兵比例。 |
| **UB-T2** | `not_run` | 同副本，A: OnHitProbaNormalWeapon 0.06→0.30；B: OnHitProbaOtherWeapon 0.01→0.05；分别用步枪（普通武器候选）与反坦克导弹（其它武器候选）射固定无装甲靶，比较单发命中率。 | 未执行。预期：只改 normal 时步枪命中率上升；只改 other 时导弹/特殊武器变。回答 normal/other 的分类边界，以及是否与 TAmmunition.HitRollRule 独立或相乘。 |
| **UB-T3** | `not_run` | 同副本，NbBullet 7→1 / 14 / 0 三变体；记录每次开火事件生成的弹丸或射线数、命中数、DPS、射速与是否报错；与 10 人班对照。 | 未执行。预期：命中/伤害大致随 NbBullet 线性（若=抽象齐射的子弹数）；0 可能无子弹/除零。回答 NbBullet 的真实含义，并再次核对“= 班人数”。 |
| **UB-T4** | `not_run` | 同副本，A: Dispersion 150→750 且 DispersionMax 187.5→937.5；B: 两者→0；C: 只把 Dispersion 150→0（DispersionMax 保持 187.5）。记录静止/移动/开火时士兵的站位间距、散开半径、命中散布、归位行为。 | 未执行。预期：A 更分散、B 挤成一团；C 可判断 DispersionMax 是否为上限/另一状态的混合。回答本类 Dispersion 是否为班形散布（而非武器弹道散布）以及换算 raw/74.2857 是否成立。 |
| **UB-T5** | `not_run` | 同副本，三变体分别设 (ProbaTirUp, ProbaTirDown, ProbaTireDeplacement) = (1,0,0)、(0,1,0)、(0,0,1)。让 10 人班与敌接触并开火，记录站/卧/移动的开火姿态动画与 DPS。 | 未执行。预期：三种姿态分别出现，验证三者是互斥分布（原版 0.7/0.2/0.1 和为 1）。若无效，可能是旧字段或还有其它修正项。 |
| **UB-T6** | `not_run` | 同副本，A: UpProba 0.4→1.0、UpTimeMin/Max 6/12→1/1；B: UpProba→0；C: UpTimeMin/Max 6/12→30/60。让班在待机/隐蔽状态 2 分钟，记录士兵自动起身的次数与时长。 | 未执行。预期：A 起身更频繁、B 不起身、C 间隔变长；据此确认 UpTime/UpProba 是起身计时/概率。 |
| **UB-T7** | `not_run` | 同副本，A: ProbaViseMenace 0.015→1.0、ViseMenaceTimeMin/Max 1/7→0.2/0.2；B: ProbaViseMenace→0。班组待机面向敌人但不交火，记录“瞄准/警戒指向威胁”的动作与持续时间。 | 未执行。预期：A 频繁朝敌瞄准（约 0.2 s）、B 不出现。回答 ViseMenace 是否为警戒瞄准与“威胁”的判定口径。 |
| **UB-T8** | `not_run` | 同副本，三组独立：A: DecalageSeFire 0.25→0 / 1.0；B: TirEmptyFrames 4→0 / 20；C: GrenadeFXDelay 1.8→0 / 5.0。录帧数每名士兵开火的先后差、第一发延迟/空帧、掷雷到爆炸/特效的时刻。 | 未执行。预期：A 改开火错峰、B 改空帧/前摇长度、C 只改手雷特效应期。若都无变化 → 这三字段可能未用或由别的系统读取。 |
| **UB-T9** | `not_run` | 同副本，A: IdleLookProba 0.03→1.0；B: →0。无敌人、无命令待机 60 s，统计士兵“张望/转头”idle 动画的次数与间隔。 | 未执行。预期：A 明显更频繁、B 不出现。回答 IdleLookProba 是每帧还是每秒的判定概率，以及 look 的具体动作。 |
| **UB-T10** | `not_run` | 同副本，RegroupSpeed 400→4000 和 →40 两变体。让 10 人班移动后停下/被击退，测量士兵回到站位或收拢的耗时与位移速度；与同班 MouvementHandler.Maxspeed（本样本 1560 → 20 km/h）对照。 | 未执行。预期：4000 归位更快、40 更慢；若不变则 RegroupSpeed 可能未被使用。回答归位速度是否独立于 Maxspeed，以及 raw/78 换算是否适用。 |
| **UB-T11** | `not_run` | 同副本，A: SoldatsDistanceMin 500→2000；B: →0；C: MinDistance 10→500；D: DeltaDistance 90→0 / 900；E: CoeffRepositionement 0.02→0.5。逐一观察待机站位的最小间距、移动/停下后的散开与归位轨迹。 | 未执行。预期：A 拉开间距、B 允许重叠；C/D/E 分别改变到位判定、步长与归位平滑（若被读）。回答各字段精确分工与 raw/74.2857 尺度。 |
| **UB-T12** | `not_run` | 同副本，A: 整组 Noise 归零（NoiseMin/Max、NoiseMin/MaxOscillations、HorizontalNoiseAmplitude、OrientationNoiseAmplitude 全 0）；B: NoiseTimeMin/Max 2.5/5→0.1/0.1、两个 Amplitude ×10；C: 只把 HorizontalNoiseAmplitude 2000→0。待机 60 s 逐帧记录士兵水平位移、朝向抖动。 | 未执行。预期：A/B 改变待机时的程序化位置/朝向抖动、C 只改水平分量；若完全无变化 → 不是可见的抖动或字段未用。回答这一组不是声音噪声。 |
| **UB-T13** | `not_run` | 同副本，A: ProbaViolentDeath 0.65→0.0；B: →1.0；C: DeathOnExplosionDuration 0.5→0.0 / 2.0。用炮弹/手雷击杀整个班，统计死亡动画种类（是否弹飞/夸张倒地）与尸体出现/消失时间。 | 未执行。预期：A/B 改变“剧烈死亡”表现比例；C 改变被爆炸击杀的表现时长。与 Cadavre 模块的 CadavreDuration/FadingDuration 分开看。 |
| **UB-T14** | `not_run` | 同副本，A: 只把 Behaviour #48544 的 AnimationFastAccessor #61446 换成另一班（如 #47660）的 #59664；B: 换成 operator 共享 accessor #103129；C: clone multiple #82687 与其 62 键 leaf #95221，把 t_stand 的 value 换成别的 clip 或无效 id，接回后观察加载与待机/移动动画。 | 未执行。预期：A 无可见差异（内容全同）；B 可能因缺 16 键槽回退/报错（未证）；C 可确认 4 槽/key 表的用途与坏值容错。回答 behaviour accessor 与 operator accessor 的分工。 |
| **UB-T15** | `not_run` | 同副本，把 FallingSpeed 3000→300、DropingSpeed 9000→900、DropingDistance 10000→1000、FreeFallRatio 0.02→0.5、FreeFallSpeedRatio 4→1、OnGroundWaitingTime 2→10、FadeInTime 0.5→5、MarginApparitionDistance 26→2600、TimeToLeaveWorldAfterDroping 2→10；尽力在 WGRD 找空降/投放入口（空降特化单位、运输机/直升机、部署边缘等）观察。 | 未执行。若找不到入口，只能记录“WGRD 正常玩法未用（疑似遗留）”；若有入口，预期改变下落/等待/淡入时序。回答这 9 个字段是否 legacy。 |
| **UB-T16** | `not_run` | 复制 Unit_CHI_85_Riflemen #18880，克隆 GC #35973 与 Behaviour #48544；A: 只把 NbSoldat 10→2；B: 同时 clone Damage selector #21024 → descriptor #34567，把 MaxDamages/MaxHPForHUD 10→2；C: 只改 Damage 10→2。对照可见模型数、开火人数、HP、DPS。（可与 GC-T1 合并执行） | 未执行。预期：A 模型/开火人数变 2 但 HP 仍 10；B 两者都变 2；C HP 变 2 但 10 人仍显示/开火。回答兵员数、模型数、HP 三者分别由 NbSoldatInGroupeCombat、GfxWeaponModels、Damage 中哪个驱动。 |

## 11. 未决问题（Open questions）

1. 44 个恒定字段是否真的都被引擎读取？372 份完全同值更像“一份模板拷贝 372 份”；没有反编译/符号证据，也没有社区逐字段文档。
2. 字段单位：距离 raw/74.2857 与步兵速度 raw/78 有同库依据，但 MargeAnimation、CoeffRepositionement、DecalageSeFire、TirEmptyFrames、OrientationNoiseAmplitude 的单位/含义未定；Up*/ViseMenace*/NoiseTime* 是否秒未证。
3. “Noise”组是声学数值还是程序化抖动？NoiseMin/Max 35/45 与 HorizontalNoiseAmplitude 2000、OrientationNoiseAmplitude 1.5 的量纲是什么？Oscillations 是次数、频率还是摆幅？
4. 概率化开火的公式：FiringUnitRatio、OnHitProbaNormalWeapon/OtherWeapon、NbBullet 与 TAmmunition 的 HitRollRule（命中概率）、射速/齐射数怎样组合？rd_mod 只说“概率抽象”，没有公式。
5. NbBullet=7 的真义：每次齐射的子弹数、射线数，还是内部计数？旧“= 班人数”已被数据否定。
6. “Normal weapon”与“Other weapon”的分类依据（步枪/机枪 vs 导弹/榴弹/格斗？）以及各类的命中判定在哪个函数。
7. ProbaTirUp/Down/Deplacement 是 3 选 1 的互斥分布，还是各自独立概率？三者和恰为 1.0 支持前者，但无实机证据；该和是否必须保持？
8. UpTimeMin/Max、UpProba 是自动起身的计时/概率吗？ViseMenace 的“威胁”指什么、何时判定、与普通瞄准/开火如何互斥？
9. 空降/下落 9 字段（FallingSpeed、DropingSpeed、DropingDistance、FreeFallRatio、FreeFallSpeedRatio、FadeInTime、MarginApparitionDistance、OnGroundWaitingTime、TimeToLeaveWorldAfterDroping）在 WGRD 是否有任何入口，还是 R.U.S.E./前作遗留？“Droping”拼写是否暗示旧代码？
10. Behaviour 的 AnimationFastAccessor 链与 27 个 TCosmeticSkeletalAnimationOperatorDesc 的 biped/STAND 链各管什么？为什么 372 个行为各建一份内容全同的 372 accessor/372 multiple/1116 leaf 而不共享？换 accessor 会怎样？
11. NbSoldatInGroupeCombat 是否驱动模型实例数、开火人数、选中框/UI 人数？要完整做一个“2 人班”还需同步哪些对象（Damage、GfxWeaponModels、Actions、MaxDeployableAmount…）？
12. 本类能否被非步兵（带 ApparenceModel 的坦克/车/机/舰）手动挂上？全库只有 GC.BehaviourDescriptor 一条入边，T-34 不用；非步兵的 GC 行为没有原版样本。
13. Dispersion/DispersionMax、SoldatsDistanceMin、MinDistance、DeltaDistance、CoeffRepositionement、RegroupSpeed 的精确分工：只影响站位表现，还是也影响命中/战斗？
14. 死亡表现：ProbaViolentDeath 与 DeathOnExplosionDuration 对应哪种动画、是否与 Cadavre/死亡模块交互？IdleLookProba 的 “look” 是转头还是换姿态？
15. 为何本类没有 _ShortDatabaseName/ClassNameForDebug，且 46 字段全同值：是导出时每单位复制一份便于 mod，还是游戏确实每班独立持有但只改这两个值？

## 12. 来源

- docs/modules/DEEP_PLAN.md §2（深度档案规格）、§3（子 Agent 规则）
- data/reports/schema_reference.json → TUniteBehaviourDescriptor（372 对象 / 46 props / 全 372 填充）、TUnite_Gdc_AnimationFastAccessor(399/1)、TMultipleResourceAnimationMapHolder(400/1)、TResourceAnimationMapHolder(1149/1)、TCosmeticSkeletalAnimationOperatorDesc(27/5)、TGroupeCombatModuleDescriptor(372/9)
- docs/modules/deep/TGroupeCombatModuleDescriptor.json / .md（§2.2 与附录 A：372 个 BehaviourDescriptor/GC/selector/unit、46 字段全表、GC-T1..T10；本类数据与它一致）
- docs/modules/deep/TResourceAnimationMapHolder.json / .md（399 accessor、400 multiple、1149 leaf、7 内容组、273 gfx、叶值共享统计；本类为它的上游）
- docs/modules/deep/TUnite_Gdc_AnimationFastAccessor.json / .md（399 个 accessor = 372 behaviour + 27 operator，入度全 1；396/399 单位可达、3 个晚出乘员不可达；T-34 不用；本类为它的上游）
- docs/modules/deep/TPositionModuleDescriptor.md（L19–45、L89–144 等：距离 raw 换算；780=10.5 m / 130=1.75 m / 13000=175 m）
- docs/modules/deep/TMouvementHandlerLandVehicleDescriptor.md（L36–44、L88–99：步兵 km/h=raw/78；Maxspeed 1170/1560/1950/2340 → 15/20/25/30 km/h）
- docs/UNIT_SCHEMA.md L300–304（TUniteBehaviourDescriptor 372/46；TUnite_Gdc_AnimationFastAccessor 399/1；47 类行为表）
- docs/NDF_WEAPONS.md L204–205、L244–248（旧 NbBullet/TirEmptyFrames/GrenadeFXDelay 说明；NbBullet '= 班人数' 已被本轮否定）
- docs/modules/06-misc.md L137–156（TGroupeCombatModuleDescriptor 旧浅层节；L146 提到 BehaviourDescriptor 46 字段与兵员数）
- docs/modules/00-overview.md（单位换算、总览）；docs/modules/03-visual.md（外观层；查过：无本类行为字段说明）
- docs/UNIT_AUTHORING_GUIDE.md（模块槽表；GroupeCombat 372）；docs/NDF_DATA_GRAMMAR.md L513–522（步兵无 MainApparenceController 的模型链）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md（健康/兵种/卡面；无本类逐字段说明）；同目录 visuals.md（仅 Animation binding FileName；无本类）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md L274（TUniteBehaviourDescriptor 372：散布、开火概率、倒地、跳车；TResourceAnimationMapHolder 1149 t_course/b_course）、L325（步兵开火概率抽象：NbBullet 7 / FiringUnitRatio 0.6 / OnHitProbaNormalWeapon 0.06）
- archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md L195（TUniteBehaviourDescriptor 372/372/46，clone 策略）；archive/shelved/bigmek_data/schema/property_classification.json（字段分类：mobility/visual_audio/gameplay/weapon；机器分类，仅参考）
- archive/shelved/reverse_engineering/re_rtti.txt L7874 等（.?AVTUniteBehaviourDescriptor@IA@Eugen@@ 及 TPropertyTraits 符号；仅类存在）
- TK3600, Wargame Red Dragon modding wiki — TK3600's cheat sheets（2021-09-23；2026-12-21 抓取）：'Dispersion conversion 74.28571429 = 1 spread'、'range conversion 13000=175m'、'where is infantry firing effect? GroupeCombat > TGroupeCombatModuleDescriptor > GfxWeaponModels ...' — https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets
- dreamfarer/WARNO-DATA Data Dictionary（WARNO，仅类比）：'int NbSoldatInGroupeCombat — The squad's size in number of soldiers'；'increasing strength does not automatically increase the squad's size. You would need to adjust NbSoldatInGroupeCombat and Depiction aswell.' — https://github-wiki-see.page/m/Dreamfarer/WARNO-DATA/wiki/Data-Dictionary
- Steam — 'Does anyone know how to change the infantry squad's men number? :: WARNO Modding'（搜索片段：改 NbSoldatInGroupeCombat/MaxDamages 等可以改人数）— https://steamcommunity.com/app/1611600/discussions/1/3278069673181326098/
- Modding guide wargame red dragon（Google Docs）：搜索摘要出现 'Infantry squad size'，正文 2026-12-21 抓取超时 — https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic
- 本轮只读重算 data/ndf/everything.ndfbin（core/ndf.py；126,019 对象 / 375 类 / 1,996 props）；只读脚本放 %TEMP%，未入仓库。
