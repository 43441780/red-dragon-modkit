# TCosmeticMovementSoundOperatorDesc — 外观移动声音操作符表（cosmetic movement sound operator）

> **状态**：`needs_test`（深度静态分析 2026-12-21；全部 tests `not_run`） · **置信度**：确定（静态数据层） · **16 实例**（id 58998–114586）
> 作者：deep-movesoundop · 数据源：`data/ndf/everything.ndfbin` 只读全量重算（126,019 对象 / 375 类）+ `data/reports/schema_reference.json` + `data/reports/vfs_index.json`
> 格式：`docs/modules/DEEP_PLAN.md` §2。逐字段全量改法/坑见 JSON 的 `key_fields`。

## 0. 一句话

`TDepictionTemplate.Operators` 里的**外观移动声音算子**：`RunSound` 指向移动循环声（14 种 `TSoundDescriptor`）、`IdleAndStopSound` 指向待机/停止声（8 种），6 个 Float32 控制淡入淡出/收尾音高/停止时间；**只有 #77136（279 个固定翼喷气机模板）另有 `FakeDoppler=True` + `Camera=TRAN[3] DefaultWorld`**。16 个对象被 **1,833 个模板各引用 1 次**（1,832 个模板可达单位 + 1 个无主模板 #114918），直接覆盖 **2,203/2,204 个单位**（唯一例外 `Unit_Strop_2 #19900`）；**#114586 零入边**。

- 覆盖率：1,833 / 5,175 模板 = **35.42%**；1,833 / 14,168 个 Operators 项 = **12.94%**；16 / 196 个 operator 对象 = **8.16%**。
- 共享（被模板引用次数）：#59043 **365**、#77136 **279**、#74517 **263**（含孤儿模板 #114918）、#59137 **226**、#59385 **206**、#59726 **126**、#61397 **75**、#58998 **74**、#59317 **59**、#59203 **51**、#59491 **38**、#73859 **32**、#62922 **25**、#62682 **13**、#94264 **1**（模板经共享 carrier 被 372 个步兵用）、#114586 **0**。
- 下游：本类 15 条 `RunSound` + 12 条 `IdleAndStopSound` = 27 条边 → **22 个不同 TSoundDescriptor**（14 run + 8 idle）→ **20 个 TSoundStream / 20 个 FileName**（`#18459 engine_shutdown_0.wav` 被 3 个描述符共用）；22/22 的 `.ess` 在 VFS 命中。22 个描述符的全部入边**只来自本类**。
- **T-34-85M 用本类**：`#19914 → #28611 → #41578 → #53658 → Operators[7] #59203`（中履带循环声 `vehicle_loop_move_medium_track.wav`）。

## 1. 它做什么 / 引擎何时用它

1. 它是 `TDepictionTemplate.Operators` 列表里的对象（**不是 Modules 模块**），和 `TCosmeticMovementFXOperatorDesc`（移动烟尘/特效）并列：FX 管粒子，本类管**引擎/脚步声音**。`TDepictionTemplate.Selector` 按距离选 LOD/档位，`DepictionAlternatives` 给网格，本类挂在 `Operators` 上随模板实例化。
2. 字段层面的用途（字段名 + 取值结构 + WSD 实例 + RTTI 推得；**未实机**）：
   - `RunSound` → 单位移动时的循环引擎声（履带轻/中/重、轮式轻/中/重、Jeep、Abrams/Bradley/AAV、Apache、喷气机、步兵脚步等 14 种）；
   - `IdleAndStopSound` → 待机/停止声（8 种，多为 `engine_shutdown_*`；#18476 是 `vehicle_loop_engine_idle.wav`）；
   - `RunInFadeVelocity` / `RunOutFadeVelocity` → 运行声淡入/淡出“速度”；
   - `RunOutPitchToGo` / `RunOutPitchVelocity` → 运行声收尾时音高趋向 `0.8`、变化速率 `0.4`（推测为播放速率）；
   - `IdleAndStopOutFadeVelocity` → 待机/停止声淡出速度；`IdleAndStopTime` → 停止/待机时间（单位未知）；
   - `FakeDoppler` + `Camera` → 仅 #77136 的喷气机：人工多普勒开关 + 相机 TRAN 引用（推测是音高多普勒所用的相机上下文）。
3. 入口链（实测数据）：
   - 车辆/飞行器/舰船：`Unit → Modules['ApparenceModel'] → TApparenceModelModuleDescriptor.Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Operators[i] → 本类`；
   - 步兵：`Unit → Modules['GroupeCombat'] → TModuleSelector.Default → TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder.GroupDepiction → carrier #59219 → TDepictionTemplate #81340 → Operators[0] → #94264`（372 个 holder 共用这一条链）；
   - 更深：本类 → `TSoundDescriptor.RunSound/TheSoundStream`、`TSoundDescriptor.IdleAndStopSound` → `TSoundStream.FileName`（`.wav` 逻辑路径 → VFS 的 `.ess`）。
4. RTTI 有 `TCosmeticMovementSoundOperatorDesc`（L9794）与运行时类 `TCosmeticMovementSoundOperator`（L9795）；无属性偏移/反编译证据。它不是 `TSoundHappening`：运动声无需 `TCompositeHappening/TActionCall`，也不进 `TSoundDescriptorList`。
5. 它**不存**速度、载具类型、伤害、转速、武器或 AI 条件。`TUniteBehaviourDescriptor` 没有 Sound 字段，`TMouvementHandlerLandVehicleDescriptor` 也没有 Sound 字段；对 16 个 id 的全库入边只有 `TDepictionTemplate.Operators`——**移动处理器只管运动学，音频完全由外观模板决定**。
6. 声音覆盖类别（由文件/单元样本核对）：履带轻/中/重、轮式轻/中/重、Jeep、Abrams（#59491 与 #61397 共用）、Bradley、AAV、Apache、喷气机、步兵；另有 32 艘船用 #73859 但**没有任何声音字段**（`IdleAndStopTime=-1.0`，疑似静音占位）和 1 个无主的螺旋桨飞机声 #114586。

## 2. 全量实例图景

### 2.1 声明属性与真实取值（16/16 重算，与 schema_reference 一致）

| 属性 | 类型 | 填充（对象） | 全库取值 | 说明 |
|---|---|---:|---|---|
| `RunInFadeVelocity` | Float32 | 16/16 | `2.0` ×16 | 运行声淡入速度；全类唯一值 |
| `RunOutFadeVelocity` | Float32 | 16/16 | `4.0` ×14、`5.0` ×2 | 运行声淡出速度；5.0 只在 #77136 与 #114586（两个飞机类） |
| `RunOutPitchToGo` | Float32 | 16/16 | `0.8` ×16 | 运行声收尾音高目标 |
| `RunOutPitchVelocity` | Float32 | 16/16 | `0.4` ×16 | 运行声收尾音高变化速率 |
| `IdleAndStopOutFadeVelocity` | Float32 | 16/16 | `2.0` ×16 | 待机/停止声淡出速度（没有 idle 声的对象也填） |
| `RunSound` | ObjectReference → TSoundDescriptor | **15/16** | **14 个不同**（仅 #73859 缺） | 运行循环声；#18466 被 #59491/#61397 共用 |
| `IdleAndStopSound` | ObjectReference → TSoundDescriptor | **12/16** | **8 个不同**（#73859/#77136/#114586/#94264 缺） | 待机/停止声；#18476/#18462/#18458 各被 2–3 个算子共用 |
| `IdleAndStopTime` | Float32 | 14/16 | `1.0` ×13、`-1.0` ×1（#73859）；2 缺省 | 待机/停止时间；#94264 无 idle 声却有 1.0 |
| `FakeDoppler` | Bool | **1/16** | `True` ×1（仅 #77136） | 其余 15 个字段缺省（没有显式 False）；全库只本类声明该字段名 |
| `Camera` | TransTableReference | **1/16** | `TRAN[3] DefaultWorld` ×1（仅 #77136） | 不是 ObjectReference；WSD 文本写 `$/M3D/Scene/CameraPrincipale` |

- 16 个对象的所有实际属性都是这 10 个声明属性的子集（**无未知属性**）；**0 个** 有 `ClassNameForDebug`（全是匿名对象）。
- 属性个数有 6 / 7 / 8 三种（#73859 六个 Float32；#77136 五个 Float32 + RunSound + FakeDoppler + Camera；一般车 8 个字段；#114586 6 个；#94264 7 个）。
- 5 个淡入淡出/音高 Float32 是常量级取值（第 6 个 Float32 是 IdleAndStopTime，见上）；真正按车型/用途变化的只有两个指针、IdleAndStopTime 的缺省组合和 #77136 的 2 个附加字段。

### 2.2 16 个实例分布

| operator | 模板数 | 直接单位 | 全图可达 | Operators 位置（模板数） | RunSound | IdleAndStopSound | Time | 直接单位的主要 UnitMovingType |
|---|---:|---:|---:|---|---|---|---|---|
| 58998 | 74 | 74 | 106 | 5×4, 6×43, 7×27 | 18482 | 18476 | 1.0 | 轮式轻51、两栖轮23 |
| 59043 | 365 | 365 | 486 | 5×2, 6×151, 7×209, 8×3 | 18463 | 18465 | 1.0 | 履带285、两栖履80 |
| 59137 | 226 | 226 | 546 | 5×63, 6×142, 7×20, 8×1 | 18480 | 18476 | 1.0 | 轮式轻95、两栖轮80、轮式重45、两栖履5、履带1 |
| 59203 | 51 | 51 | 102 | 6×34, 7×17 | 18460 | 18462 | 1.0 | 履带34、两栖履17（含 T-34 家族） |
| 59317 | 59 | 59 | 152 | 5×12, 6×42, 7×5 | 18478 | 18476 | 1.0 | 轮式轻31、两栖轮24、轮式重4 |
| 59385 | 206 | 206 | 416 | 5×11, 6×142, 7×46, 8×7 | 18456 | 18458 | 1.0 | 两栖履145、履带61 |
| 59491 | 38 | 38 | 40 | 7×22, 8×16 | 18466 | 18468 | 1.0 | 履带38（Abrams/Leclerc/Merkava…） |
| 59726 | 126 | 126 | 181 | 5×36, 6×87, 7×3 | 18484 | 18486 | 1.0 | 轮式轻112、两栖轮14（UAZ/Humvee/Jeep 声） |
| 61397 | 75 | 75 | 87 | 6×2, 7×73 | 18466 | 18470 | 1.0 | 履带74、两栖履1（Chieftain/Challenger/Leopard 1…） |
| 62682 | 13 | 13 | 26 | 6×13 | 18472 | 18458 | 1.0 | 履带9、两栖轮2、两栖履2（Bradley、Marder 2、Warrior） |
| 62922 | 25 | 25 | 38 | 6×25 | 18474 | 18462 | 1.0 | 履带14、两栖履8、轮式轻3（Shilka/Tunguska/OTOMATIC…） |
| 73859 | 32 | 32 | 1084 | 1×32 | — | — | -1.0 | 舰船32（LCM-8、Type 068、Kongo、Perry…） |
| 74517 | 263 | **262** | 561 | 1×159, 2×103, 3×1 | 18488 | 18490 | 1.0 | 空中/直升机262（OH-58、AH-1/AH-64、UH-1、Mi-8…） |
| 77136 | 279 | 279 | 279 | 6×235, 7×44 | 18496 | — | — | 空中/固定翼279（A-10、CF-18、AV-8B、MiG…）+ FakeDoppler/Camera |
| 94264 | 1 | **372** | 372 | 0×1 | 18500 | — | 1.0 | 步兵372（全部 MT1；共享模板 #81340） |
| 114586 | 0 | 0 | 0 | — | 18492 | — | — | 无（孤儿对象） |

- 对象 id 全集：`58998, 59043, 59137, 59203, 59317, 59385, 59491, 59726, 61397, 62682, 62922, 73859, 74517, 77136, 94264, 114586`。
- 位置合计：`[0]×1, [1]×191, [2]×103, [3]×1, [5]×128, [6]×916, [7]×466, [8]×27` = 1,833。**没有 [4]**；不要硬编码 T-34 的 [7]。
- 每模板恰好 1 个本类算子（`operator_count_per_template {1: 1833}`）；模板 `Operators` 长度分布 `{1:1, 3:98, 4:95, 5:40, 6:138, 7:601, 8:431, 9:307, 10:102, 11:13, 12:3, 13:2, 15:1, 19:1}`，这些模板合计 13,380 个 Operators 项（全库 14,168）。
- 模板选择器：`TWreckageAndLodSelector` 1,829 + `TDebugDepictionSelector` 4（#113414→#59726、#55675/#56177→#74517、#81340→#94264）；唯一无 `Actions` 的模板是 #81340；`SubDepictions` 678、`Constants` 41、`SubDepictionGenerators` 389。
- 1,833 模板的 `DepictionAlternatives`：1,828 个各 6 档 + 5 个单档（4 个 Debug 模板 + #114918），共 10,973 个 `TDepictionDescriptor`；其中 9,140 个（1,828×5，非 high 的五档）带 `DisabledOperators`，共 123,056 条 token（20 个不同：physic_impact_effect、weapon_effet_tag1..4_physic_fire_effect、Chassis、Tracks、Wheels、chaleur1..3、radar、fx_deplacement、fx_deplacement_Amphibious、tourelle1..3/axe）。**没有 sound 相关 token**。
- **#74517 的 263 模板只对应 262 个直接单位**，差在孤儿模板 #114918（见 §2.5）。其余 14 个有模板的对象：模板数 = 直接单位数（1:1）。

### 2.3 单位可达性：direct 与 all-reachable 要分开

- **direct = 2,203 / 2,204**（99.95%）：= 1,831 个走 `ApparenceModel` 的单位（14 个算子/1,831 模板）+ 372 个走 `GroupeCombat` 的步兵（1 个模板 #81340/#94264）；两路 **0 重叠**，每个单位恰好 1 个本类算子。**唯一缺 direct 的是 `Unit_Strop_2 #19900`**（`IsPrototype=True`、UnitMovingType 3；`ApparenceModel #28527→carrier #41500→template #53586`，7 个 Operators：SetToPose/Turret×2/StateDBWriter/ChassisPorting/Wheels/MovementFX，无 MovementSound）。
- **all-reachable = 2,204 / 2,204**（旧 `all_units_property_stats.json` 的 2204 类是此口径）：对全部 ObjectReference BFS 会把 `TTransportableModuleDescriptor` 的运输链也算进去。例：`Unit_2eme_REP #18648 → TTransportableModuleDescriptor #21001 → Unit_VLRA_Transport #20139 → #21121 → Unit_LCM_8 #20269 → #55385 → #73859`，使 #73859 从 32 艘船放大到 1,084；#74517 262→561（直升机可载步兵）；#59137 226→546；#59043 365→486；#59385 206→416。
- **上游 carrier**：1,833 个模板 ↔ 1,833 个 `TTimelyReceiverFactoryCarrier`；carrier 入引用 2,203 条 = `TApparenceModelModuleDescriptor.Depiction` **1,831** + `TWeaponModelHolder.GroupDepiction` **372**（372 个 holder 全指同一个 carrier **#59219** → template **#81340**）。另有 1 个无入引用的 carrier **#114917** → 孤儿模板 **#114918**。
- 每个 carrier 只接 1 个模板（1,833 对 1,833，1:1）；模板则按 operator 的对象级共享被多个模板引用（§2.2 的模板数）。
- 所有 16 个算子对象中 **15 个有入边**；#114586 0 入边。

### 2.4 声音层全量（TSoundDescriptor → TSoundStream → VFS）

**声音描述符全表（22 个，全部只被本类引用）**

| SD | 使用算子·字段 | Settings_Identifier | FileName（均 `GameData:/Assets/Sons/` 开头） | VFS `.ess` |
|---:|---|---|---|---|
| 18456 | 59385 Run | MOTOR_CHAR_LEGER_RUN | SFX_Deplacement/vehicle_loop_move_light_track.wav | ✅ |
| 18458 | 59385、62682 Idle | MOTOR_CHAR_LEGER_IDDLE | SFX_Deplacement/engine_shutdown_0.wav | ✅ |
| 18460 | 59203 Run（T-34-85M） | MOTOR_CHAR_MOYEN_RUN | SFX_Deplacement/vehicle_loop_move_medium_track.wav | ✅ |
| 18462 | 59203、62922 Idle | MOTOR_CHAR_MOYEN_IDDLE | SFX_Deplacement/engine_shutdown_0.wav | ✅ |
| 18463 | 59043 Run | MOTOR_CHAR_LOURD_RUN | SFX_Deplacement/vehicle_loop_move_heavy_track.wav | ✅ |
| 18465 | 59043 Idle | MOTOR_CHAR_LOURD_IDDLE | SFX_Deplacement/engine_shutdown_0.wav | ✅ |
| 18466 | 59491、61397 Run | MOTOR_CHAR_LOURD_RUN | SFX_Deplacement/vehicle_loop_move_abrams.wav | ✅ |
| 18468 | 59491 Idle | MOTOR_CHAR_LOURD_IDDLE | SFX_Deplacement/engine_shutdown_m1_abrams.wav | ✅ |
| 18470 | 61397 Idle | MOTOR_CHAR_LOURD_IDDLE | SFX_Deplacement/engine_shutdown_challenger2.wav | ✅ |
| 18472 | 62682 Run | MOTOR_CHAR_LOURD_RUN | SFX_Deplacement/vehicle_loop_move_bradley.wav | ✅ |
| 18474 | 62922 Run | MOTOR_CHAR_LOURD_RUN | SFX_Deplacement/vehicle_loop_move_aav.wav | ✅ |
| 18476 | 58998、59137、59317 Idle | MOTOR_CHAR_MOYEN_IDDLE | SFX_Deplacement/vehicle_loop_engine_idle.wav | ✅ |
| 18478 | 59317 Run | MOTOR_CHAR_MOYEN_RUN | SFX_Deplacement/vehicle_loop_move_wheeled_medium.wav | ✅ |
| 18480 | 59137 Run | MOTOR_CHAR_MOYEN_RUN | SFX_Deplacement/vehicle_loop_move_wheeled_light.wav | ✅ |
| 18482 | 58998 Run | MOTOR_CHAR_MOYEN_RUN | SFX_Deplacement/vehicle_loop_move_wheeled_heavy.wav | ✅ |
| 18484 | 59726 Run | MOTOR_JEEP_RUN | SFX_Moteur/GE_Jeep_Run.wav | ✅ |
| 18486 | 59726 Idle | MOTOR_JEEP_IDDLE | SFX_Moteur/GE_Jeep_IdleAndStop.wav | ✅ |
| 18488 | 74517 Run | MOTOR_JEEP_RUN | SFX_Deplacement/AOW_SFX_Us_Apache_Moteur_Loop_03.wav | ✅ |
| 18490 | 74517 Idle | MOTOR_JEEP_IDDLE | SFX_Deplacement/AOW_SFX_Us_Apache_Moteur_a.wav | ✅ |
| 18492 | 114586 Run（无主） | MOTOR_PLANE_RUN | SFX_Moteur/Avion_Run.wav | ✅ |
| 18496 | 77136 Run | MOTOR_PLANEREACTOR_RUN | SFX_Moteur/Avion_Reaction_Run_Loud_2.wav | ✅ |
| 18500 | 94264 Run | MOTOR_INFANTERIE_RUN | SFX_Moteur/Infanterie_Run.wav | ✅ |

- **22 个描述符 → 20 个不同 TSoundStream / 20 个不同 FileName**：`#18459`（engine_shutdown_0.wav）被 #18458/#18462/#18465 三个 idle 描述符共用；其余 19 个 stream 各 1。三描述符又分别被 2/2/1 个算子用 → 改 #18459 的 FileName 会一次影响 #59385、#62682、#59203、#62922、#59043 共 5 个算子、**660 个模板**。
- 22 个描述符**全部没有 `SoundSettingsForLoading`、没有 `UseSpecialLoop`**；只有 `Settings_Identifier` + `TheSoundStream`。**没有 Volume / 衰减 / 3D 开关**可从这里改；是否由本类 6 个 Float32 充当全部播放设置未知。
- 描述符入边共 **27 条**（Run 15 + Idle 12），owner **全部是 TCosmeticMovementSoundOperatorDesc**，没有第二个类引用它们。不是 `TSoundHappening`、不进 `TSoundDescriptorList`。
- `Settings_Identifier` 11 种（按描述符数）：MOTOR_CHAR_LOURD_RUN 4、LOURD_IDDLE 3、MOYEN_RUN 4、MOYEN_IDDLE 2、LEGER_RUN 1、LEGER_IDDLE 1、JEEP_RUN 2、JEEP_IDDLE 2、PLANE_RUN 1、PLANEREACTOR_RUN 1、INFANTERIE_RUN 1。标签与资产不总对应（#74517 用 MOTOR_JEEP_* 播 Apache；#62922 用 LOURD_RUN 播 aav；#61397 复用 abrams 循环声）——**只是标签，是否参与运行时查表未知**。
- 资源路径：22 条 `.wav` 逻辑路径的 `.ess` 在 `vfs_index.json['files']` 中 **22/22** 命中（`allplatforms\sound\assets\sons\sfx_deplacement|sfx_moteur\...`）。按描述符链接：17 条指向 `SFX_Deplacement` 的 15 个不同文件，5 条指向 `SFX_Moteur` 的 5 个不同文件（合计 20 个文件）。

### 2.5 共享、孤儿与边界情况

- **对象级共享**：#59043 365、#77136 279、#74517 263、#59137 226、#59385 206、#59726 126、#61397 75、#58998 74、#59317 59、#59203 51、#59491 38、#73859 32、#62922 25、#62682 13；这些对象的任何字段改动都会改变相应数量的模板/直接单位（模板与直接单位 1:1 时）。
- **模板级共享只有 #81340**（carrier #59219 被 372 个 `TWeaponModelHolder.GroupDepiction` 引用 → #94264 覆盖 372 个步兵单位）。其余 1,831 个 app 模板与 1,831 个直接单位 1:1。
- **孤儿模板 #114918**：carrier #114917 无入引用；template `Operators = [58991 SetToPose, 74559 Turret, 74517 MovementSound, 74534 RotorPorting]`、`Operators[2]` 是 #74517。1,833 个模板数包含它；0 个单位可达。**这是 #74517 的 263 个模板 vs 262 个直接单位的差**。
- **孤儿算子 #114586**：0 入边；6 字段（5 个 Float32 + RunSound #18492 / MOTOR_PLANE_RUN / `Avion_Run.wav`）；它和它的声音描述符都没有任何其它引用。可能是删剩/预留，不能直接生效。
- **静音船算子 #73859**：32 个舰船模板（全部 `TWreckageAndLodSelector`、`Operators[1]`）用它；无 `RunSound`、无 `IdleAndStopSound`、`IdleAndStopTime=-1.0`，其余 5 个 Float32 照写。它是 16 个里唯一缺 RunSound 的，看起来是“有算子但不发声”的合法占位（是否真的静音未实测）。
- **步兵 #94264**：模板 #81340 只有 1 个 DA（#81200，TDebugDepictionSelector #18562，无 Actions）、Operators 只有 #94264 一项（[0]），carrier #59219 被 372 个 holder 引用。RunSound #18500 `Infanterie_Run.wav`、无 idle 声、IdleAndStopTime=1.0。
- **固定翼 #77136**：279 个模板/279 个直接单位（全部 MT6，A-10、CF-18、AV-8B 等），#18496 `Avion_Reaction_Run_Loud_2.wav`、`RunOutFadeVelocity=5.0`、`FakeDoppler=True`、`Camera=TRAN[3] DefaultWorld`、无 idle/Time。**唯一**同时带这两个字段的对象。
- **直升机 #74517**：262 个直接单位（OH-58、AH-1、AH-64、UH-1、Mi-8、A129 等）+ 孤儿模板 #114918；Run #18488 Apache 循环、Idle #18490 Apache；没有 FakeDoppler/Camera。它的 RunOutFadeVelocity 是 4.0（与固定翼不同）。

## 3. 字段速查（全量版见 JSON `key_fields`）

| 字段 | 含义 / 典型值 | 改法 / 坑 |
|---|---|---|
| `RunInFadeVelocity` | 运行声淡入速度；16/16=2.0 | 推测改大淡入更快；单位未知；共享算子先 clone |
| `RunOutFadeVelocity` | 运行声淡出速度；4.0×14、5.0×2（仅 #77136/#114586） | 5.0 只给飞机类照抄；地面 4.0；仅停步尾音 |
| `RunOutPitchToGo` | 运行声收尾音高目标；16/16=0.8 | 推测是播放速率倍率；不一定是 0.8 秒/dB；配 Velocity 改 |
| `RunOutPitchVelocity` | 收尾音高变化速率；16/16=0.4 | 单位未知；0 是否=不变化未测 |
| `IdleAndStopOutFadeVelocity` | 待机/停止声淡出速度；16/16=2.0 | 即使没有 Idle 声也填；先 clone |
| `RunSound` | → TSoundDescriptor；15/16 填、14 个不同；缺失仅 #73859；#18466 共享（113 模板） | 必须 TSoundDescriptor；要换文件 clone descriptor + TSoundStream；标签≠文件；别改共享原件 |
| `IdleAndStopSound` | → TSoundDescriptor；12/16 填、8 个不同；#18476/#18462/#18458 共享；缺失 #73859/#77136/#114586/#94264 | 多数文件是 engine_shutdown_*，别被名字限制；三描述符共用 stream #18459；缺省=静音/回退未测 |
| `IdleAndStopTime` | 待机/停止时间；1.0×13、-1.0×1（#73859）、缺 2 | #94264 有 time 无 idle 声；-1 疑似关/无限哨兵；单位未测 |
| `FakeDoppler` | Bool；仅 #77136=True（其余缺省，无 False） | 全库只本类有该字段名；高度疑似喷气机多普勒开关；别照给坦克/直升机；与 Camera 成对 |
| `Camera` | TransTableReference；仅 #77136=TRAN[3] DefaultWorld | 不是 ObjectReference；WSD 文本 `$/M3D/Scene/CameraPrincipale`；与多普勒是否有关未测 |

## 4. 关系与对账

### 4.1 引用图（全库只读重算）

```text
TDepictionTemplate (1,833 模板, 各 1 个本类算子)
  └ Operators[i] → TCosmeticMovementSoundOperatorDesc (16 对象/15 被引)
       ├ RunSound (15 条) ──→ 14 个 TSoundDescriptor ──→ TSoundStream (20)
       ├ IdleAndStopSound (12 条) ──→ 8 个 TSoundDescriptor ──→ chain (19+1)
       └ Camera (1) → TRAN[3] DefaultWorld

单位侧：
TUniteAuSolDescriptor
  ├ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor → carrier → TDepictionTemplate → Operators[i] → 本类   （1,831 单位 / 14 对象）
  └ Modules['GroupeCombat'] → TModuleSelector → TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder.GroupDepiction
        → carrier #59219 → TDepictionTemplate #81340 → Operators[0] → #94264                                    （372 步兵 / 1 对象）
TTimelyReceiverFactoryCarrier.DepictionTemplate  ← 本类模板的上游（1,833 carrier；1831 Apparence + 372 GroupDepiction）
孤儿：carrier #114917（无入边）→ template #114918（Operators[2]=#74517）；#114586 0 入边
```

- **入边**：1,833 条，**100% 来自 `TDepictionTemplate.Operators`**，位置 [0]–[8]；无其它类/字段。1,833 个模板、每模板 1 条。
- **出边**：`RunSound` 15 + `IdleAndStopSound` 12（ObjectReference），`Camera` 1（TransTableReference）。无其它 ObjectReference。
- **下游**：22 个 TSoundDescriptor 的全部入边只有本类 27 条；22 个描述符 → 20 个 stream/文件；22/22 `.ess` 存在。
- **覆盖率**：模板 35.42%、Operators 项 12.94%、对象 8.16%、直接单位 99.95%（2,203/2,204）。

### 4.2 与行为/移动处理器的边界（易误接）

- `TUniteBehaviourDescriptor`：**无 Sound 字段**，全库对 16 个 id 0 入边。它的 `AnimationFastAccessor` 是行为侧动画链（见 `TCosmeticSkeletalAnimationOperatorDesc`），与本类无关。
- `TMouvementHandlerLandVehicleDescriptor`：**无 Sound 字段**，全库 0 入边。它只管 Maxspeed / 加减速 / TempsDemiTour / UnitMovingType / CriticalEffectModule；改它不会改移动音，改本类也不会改速度。**“移动 handler 的音效”在 NDF 里不存在**；音频入口是外观模板。
- 与 `TCosmeticTurretOperatorDesc` 对比：炮塔类靠 `OperatorId` 字符串 ↔ `TTurretTwoAxisDescriptor.Tag` 匹配；本类**没有 OperatorId**，不参与 Tag 匹配，也不会在 `DisabledOperators` 里被点名。
- `TSoundHappening`（开火/命中声）走 `TCompositeHappening → TSoundHappening → SoundDesc`；运动声**不经** happening。`TSoundDescriptor` 的 22 个运动桶描述符全部只被本类引用。

### 4.3 LOD 与 DisabledOperators

- 1,833 模板共 10,973 个 `TDepictionDescriptor`（1,828 模板×6 档 + 5 个单档模板），其中 9,140 个描述符（非 high 五档）带 `DisabledOperators`，共 123,056 条 token、20 个不同名字；**没有一个与 sound 有关**。
- 由于本类无 OperatorId，无法像 tourelleN 那样在 DisabledOperators 里按名禁用。LOD 切档时移动声是否仍播放、怎样静音，是 open question（MS-T12）。
- 4 个 `TDebugDepictionSelector` 模板（#113414、#55675、#56177、#81340）是单档模板（除 #81340 外各 1 个 DA；#81340 也是唯一无 Actions 的）；#114918 是第 5 个单档模板（TWreckage 但只有 high）。

## 5. 典型样本

### 5.1 T-34-85M — 中履带声 `#59203`（主样本）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└ Modules['ApparenceModel'] #28611 TApparenceModelModuleDescriptor (ControllerName=MainApparenceController)
   └ Depiction → TTimelyReceiverFactoryCarrier #41578
      └ DepictionTemplate → TDepictionTemplate #53658 (TWreckageAndLodSelector #58999, 6 档 DA)
         └ Operators[8]: [0]58991 SetToPose, [1]59082 Turret, [2]58993 Turret, [3]59334 StateDBWriter,
                          [4]59083 ChassisPorting, [5]59042 CaterpillarTrack, [6]58997 MovementFX,
                          [7]59203 TCosmeticMovementSoundOperatorDesc
             RunInFadeVelocity=2.0 ; RunOutFadeVelocity=4.0 ; RunOutPitchToGo=0.8 ; RunOutPitchVelocity=0.4
             IdleAndStopOutFadeVelocity=2.0 ; IdleAndStopTime=1.0
             RunSound → #18460 (MOTOR_CHAR_MOYEN_RUN) → #18461 → SFX_Deplacement/vehicle_loop_move_medium_track.wav
             IdleAndStopSound → #18462 (MOTOR_CHAR_MOYEN_IDDLE) → #18459 → SFX_Deplacement/engine_shutdown_0.wav
```

- 模板 #53658 只被 T-34-85M 1 个直接单位使用；算子 #59203 被 **51 个模板**（51 个直接单位：T-34 家族、Scorpion、BTR-D、M113A1 FSV、Olifant Mk1B、FV432 系列、Strf 9040…）。所以「clone #59203 + 改 #53658.Operators[7]」只动 T-34-85M；直接改 #59203 会动 51 个。
- T-34 家族另外 4 个也走 `Operators[7] → #59203`：T-34B #19913→#53653；T-34-85M1 #19915→#53663；T-34 NK #19992→#54050；T-34 URSS #19993→#54055。
- 同套 id 链已在 `docs/UNIT_AUTHORING_GUIDE.md` §3.7 的 T-34 外观链和 `docs/modules/deep/TApparenceModelModuleDescriptor.md` 中核对（旧 03-visual 只列了 `Operators[8]` 的存在）。

### 5.2 步兵 — 共享的 `#94264`（唯一的组链）

```text
Unit_2eme_REP #18648
└ Modules['GroupeCombat'] → TModuleSelector #20999 → TGroupeCombatModuleDescriptor #34545
   └ GfxWeaponModels → TWeaponModelHolder #47438 (GroupDepiction → carrier #59219)
      → TDepictionTemplate #81340 (TDebugDepictionSelector #18562 ; 1 个 DA #81200 ; 无 Actions)
      → Operators[0] #94264 TCosmeticMovementSoundOperatorDesc
         RunInFadeVelocity=2.0, RunOutFadeVelocity=4.0, RunOutPitchToGo=0.8, RunOutPitchVelocity=0.4,
         IdleAndStopOutFadeVelocity=2.0, IdleAndStopTime=1.0
         RunSound → #18500 (MOTOR_INFANTERIE_RUN) → #18501 → SFX_Moteur/Infanterie_Run.wav
         IdleAndStopSound 缺省；FakeDoppler/Camera 缺省
```

- 同一个 carrier #59219 被 **372 个** `TWeaponModelHolder.GroupDepiction` 引用（372 个步兵班）。改 #94264、#81340 或 #59219 都会同时影响 372 个步兵单位；要只改一个班，必须 clone 算子模板 carrier 并改该单位的 holder 引用（MS-T10）。
- 这 372 个单位的 `ApparenceModel` 链没有本类算子；因此「#94264 的 372 单位」与「Apparence 的 1,831 单位」完全不重叠。

### 5.3 固定翼 — `#77136`（唯一 FakeDoppler + Camera）

```text
Unit_A10_Thunderbolt_II #20557
└ ApparenceModel #32299 → carrier #45196 → TDepictionTemplate #56838
  Operators[8]: [0]58991 SetToPose, [1..6] 77130..77135 Hinge ×6, [7] 77136 MovementSound
    RunInFadeVelocity=2.0 ; RunOutFadeVelocity=5.0 ; RunOutPitchToGo=0.8 ; RunOutPitchVelocity=0.4
    IdleAndStopOutFadeVelocity=2.0 ; (IdleAndStopSound 无 ; IdleAndStopTime 无)
    RunSound → #18496 (MOTOR_PLANEREACTOR_RUN) → #18497 → SFX_Moteur/Avion_Reaction_Run_Loud_2.wav
    FakeDoppler=True ; Camera=TRAN[3] DefaultWorld
```

- 279 个模板/279 个直接单位（A-10、A-37B、A-4 系列、A-6、AV-8B、CF-18、MiG 等）；同样没有 idle 声。
- 对比 #74517（直升机）：RunOutFadeVelocity=4.0、无 FakeDoppler/Camera、Apache 循环/怠速文件——说明这 3 个字段不是“所有航空器”都写。

### 5.4 孤儿与静音样本

```text
#114586 (TCosmeticMovementSoundOperatorDesc, 0 入边, 无模板)
  RunInFadeVelocity=2.0, RunOutFadeVelocity=5.0, RunOutPitchToGo=0.8, RunOutPitchVelocity=0.4,
  IdleAndStopOutFadeVelocity=2.0 ; RunSound → #18492 (MOTOR_PLANE_RUN) → #18493 → SFX_Moteur/Avion_Run.wav

carrier #114917 (无入引用) → TDepictionTemplate #114918
  Operators = [58991 SetToPose, 74559 Turret, 74517 MovementSound, 74534 RotorPorting]
  → 0 个单位可达；使 #74517 的 263 个模板只对应 262 个直接单位

#73859 (32 个舰船模板, Operators[1])
  RunInFadeVelocity=2.0, RunOutFadeVelocity=4.0, RunOutPitchToGo=0.8, RunOutPitchVelocity=0.4,
  IdleAndStopOutFadeVelocity=2.0, IdleAndStopTime=-1.0 ; 无 RunSound ; 无 IdleAndStopSound
  （32 个直接单位 = Chamsuri、Combat Boat、Kongo、Perry、Osa、LCM-8、Type_068_Yuqing…）
```

### 5.5 WSD 文本样本（mod 源，非编译库）

- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:333–352`，`@object_48 TCosmeticMovementSoundOperatorDesc toplevel`：8 个字段、`RunInFadeVelocity=2.0`、`RunOutFadeVelocity=4.0`、`RunOutPitchToGo=0.8`、`RunOutPitchVelocity=0.4`、`IdleAndStopOutFadeVelocity=2.0`、RunSound（`MOTOR_CHAR_LOURD_RUN` / `vehicle_loop_move_heavy_track.wav`）、IdleAndStopSound（`MOTOR_CHAR_LOURD_IDDLE` / `engine_shutdown_0.wav`）、`IdleAndStopTime=1.0`——与编译库 #59043 同构。
- `.../XJU9_KJ2000_CHI.unit.wsd:327–341`，`@object_49`：`RunOutFadeVelocity=5.0`、RunSound（`MOTOR_PLANEREACTOR_RUN` / `Avion_Reaction_Run_Loud_2.wav`）、`FakeDoppler=True`、`Camera=$/M3D/Scene/CameraPrincipale`，无 Idle/Time；J-20 同文件同写法。与 #77136 同构；Camera 的文本写法与编译库 `TRAN[3] DefaultWorld` 是否等价未测。
- 这些 WSD 是 mod 作者手写/复制的源对象；它们也证明 `FakeDoppler/Camera` 只用于喷气机那一套、坦克那套 8 字段结尾是 `IdleAndStopTime`。

## 6. 怎么用 / 怎么改

1. **定位**：`Unit → ApparenceModel → carrier → TDepictionTemplate → Operators[i]`（按类找；T-34 是 [7]，#77136 是 [7]，#73859 是 [1]，#94264 是 [0]）；步兵走 `GroupeCombat → GfxWeaponModels → TWeaponModelHolder.GroupDepiction → carrier #59219 → template #81340 → Operators[0]`。不是 Modules 表，`/unit` 用对象页面包屑逐层下钻。
2. **看共享**：先在 §2.2 的模板数列查对象；改共享对象（#59043 365、#77136 279…）会同时改很多单位。模板本身在 app 链里 1:1，唯一共享模板是 #81340（372 个步兵）。
3. **最小克隆**：clone 算子 → 改 clone → 把该单位的 `TDepictionTemplate.Operators[i]` 指向 clone。T-34-85M 用私有模板 #53658，所以只动它；共享模板 #81340 要 clone 算子+template+carrier 并改一个单位的 `TWeaponModelHolder.GroupDepiction`。
4. **换循环声**：把 clone 的 `RunSound` 指向另一 TSoundDescriptor（例 #18466 Abrams → 试听）；要真改文件：clone TSoundDescriptor → clone `TheSoundStream` → 改 `FileName` 为已存在的 `GameData:/Assets/Sons/.../*.wav`（VFS 需有对应 `.ess`；22/22 原版均存在）。别改共享的 #18466/#18476/#18462/#18458/#18459。
5. **换待机/停止声**：同法改 `IdleAndStopSound`。注意许多实际文件是 `engine_shutdown_*` 而不是循环 idle；`#18476` 是循环 idle。缺失 4 个对象并非同一种情况（#73859 无两指针 + time=-1；#77136/#114586 无 idle/time；#94264 无 idle 但有 time=1.0）。
6. **改淡入淡出/音高**：5 个 Float32 只有常量值（2.0/4.0/0.8/0.4/2.0）；照抄同型车辆，改小/改大按 tests 看听感；具体单位未知（可能不是秒）。IdleAndStopTime 原版有 1.0 与 -1.0 两种，不要给有 idle 声的对象写 -1。
7. **固定翼多普勒**：clone #77136（或照 WSD 喷气机写）并保留 `FakeDoppler=True` + `Camera=TRAN[3] DefaultWorld`；这是 279 个固定翼模板的配置，直升机/车辆没有。
8. **加/删**：在 `TDepictionTemplate.Operators` 里替换现有条目的指针（推荐）或 append 一个（本类无绑定键、位置自由；同模板 2 个本类算子原版 0 先例）。原版 3,342 个模板（含 #53586）完全没有本类，加算子能否发声未测（MS-T9）。删条目预期静音（#73859 无指针仍有效）；是否回退未知（MS-T8）。
9. **校验**：① 模板 Operators 指向 clone；② 描述符→stream 的 `.ess` 存在；③ 没改共享描述符/stream；④ 不用无主对象做目标；⑤ `/unit` 校验与 backup NDF；⑥ 运行期见 tests，全部 not_run，由 lead 统一通道上机。

## 7. 主要坑（完整 21 条见 JSON）

1. **不是模块、没有 OperatorId**：本类在 `TDepictionTemplate.Operators` 里，不是 Modules；无 Tag/字符串绑定，不能按名在 `DisabledOperators` 禁用。
2. **共享极重**：#59043 365 模板、#77136 279、#74517 263、#59137 226、#59385 206、#59726 126、#61397 75、#58998 74、#59317 59、#59203 51、#59491 38、#73859 32、#62922 25、#62682 13；#94264 的 1 个模板经 carrier #59219 覆盖 372 个步兵。
3. **模板 1:1 不等于算子 1:1**：模板（app 链）基本单位私有，但 operator 对象被很多模板共用；clone operator 后不指模板不生效。
4. **#81340 例外**：1 模板/372 单位（通过 372 个 GroupDepiction）——只 clone #94264 不会只影响一个单位。
5. **all-reachable 是放大口径**：BFS 会把运输链算进去，#73859 32→1,084、#74517 262→561、#59137 226→546；直接覆盖是 2,203/2,204（唯一缺 `Unit_Strop_2 #19900`）。
6. **声音共享**：#18466（113 模板）、#18476（359）、#18462（76）、#18458（219）；还有 stream #18459 被 3 个 idle 描述符共用（影响 5 算子/660 模板）。改前 clone。
7. **必须是指针不是类型错**：RunSound/IdleAndStopSound 期望 TSoundDescriptor；不是 TSoundHappening、TSoundDescriptorList、TSoundStream。
8. **22 个描述符没有 SoundSettingsForLoading / UseSpecialLoop**：不能从这里改 Volume/3D 衰减；“音量/3D 设置”这块运动声是空的，只能由本类 Float32 或引擎默认处理（未知）。
9. **Settings_Identifier 只是标签**：文件名与标签经常不对应（MOTOR_JEEP_RUN→Apache、LOURD_RUN→aav、LOURD_RUN→abrams）；换听感要改 stream.FileName 或指针，不是改标签。
10. **文件是逻辑 .wav、实际 .ess**：22/22 VFS 命中；写错路径/未打包 .ess 预期无声；SFX_Moteur 的是 #59726（Jeep）、#114586、#77136、#94264；#74517 的 Apache 仍在 SFX_Deplacement，其余多数 SFX_Deplacement。
11. **FakeDoppler + Camera 只 #77136**：其余 15 个缺省（没有显式 False）；直升机 #74517 没有。Camera 是 TRANS，WSD 文本写法不同。
12. **IdleAndStopTime 的四种组合**：有 idle 声的 12 个全 1.0；#94264 无 idle 声但 1.0；#73859 无两个声且 -1.0；#77136/#114586 无 idle/time；不要混为一谈。
13. **#73859 是静音船占位**：32 艘船无 RunSound/Idle、time=-1.0；别以为每船都有引擎声；删字段/删条目是否静音或回退未知。
14. **#114586 是唯一 0 入边对象**：RunSound #18492 也只被它引用；改它/克隆它不会影响原版。
15. **#114918 是孤儿模板**：carrier #114917 无入引用；4 个 Operators [#74517 在 Operators[2]]；计入 1,833 模板但 0 单位；它造成 #74517 的 263 vs 262 差 1。
16. **下标与选择器不能假设**：Operators 位置 0–8（没有 4），T-34 是 7、#73859 是 1、#94264 是 0；4 个 Debug 模板（#113414/#55675/#56177/#81340）不是 TWreckage，且 #81340 唯一无 Actions。
17. **DisabledOperators 没有 sound token**：20 个 token 都是物理/炮塔/烟尘/履带等；本类无 OperatorId → 不能按名禁用；低 LOD 是否仍响未测。
18. **外观与玩法解耦**：改本类不改 Maxspeed/UnitMovingType/TempsDemiTour；改移动 handler 也不改声。别指望“更快自动更重音”。
19. **3,342 个模板没有本类**（含 #53586），没有原版回退声；往空模板加算子或加第二个本类算子都未验证。
20. **#59043 不是“T-34 声”**：T-34-85M 用 #59203（中履带）；重型 #59043（365 模板）是另一批；照抄 #59043 的 WSD 值到 T-34 只会换错声（clone 后按 MS-T2 验证）。
21. **本档全是静态结论**：淡入淡出单位、pitch 0.8、IdleAndStopTime=-1、FakeDoppler/Camera 是否被读、低 LOD 静音，全部未实机；改动前备份 NDF，优先 clone 私有模板上的算子。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | 测什么 | 做法（摘要） | 预期 / 记录 |
|---|---|---|---|
| MS-T1 | 淡入/淡出速度值 | clone #59203，RunInFadeVelocity 2.0→0.05、RunOutFadeVelocity 4.0→0.05；#53658.Operators[7]→clone；T-34-85M 起步/停步收音 | 变快→Velocity 是渐变速率；无差别→不读/不是时长。记录起步、停步、再起步 |
| MS-T2 | RunSound 指针是唯一循环源 | clone #59203，RunSound #18460→#18466（Abrams，只改 clone 指针）→ #53658.Operators[7] | 播 abrams 声→指针生效；仍 medium_track→另有来源/条件 |
| MS-T3 | IdleAndStopSound 指针 | clone #59203，IdleAndStopSound #18462→#18486（Jeep）→ #53658.Operators[7]；停步/待机听 | Jeep 声→指针生效；无声/仍是 shutdown→另有条件 |
| MS-T4 | IdleAndStopTime | clone #59203 分别设 0.0、5.0、删字段；接 #53658.Operators[7]；对照 #73859=-1.0 与 #94264 有 time 无 idle | 0→立即停、5→拖长→确认过渡时间；否则另一定时器/仅存在性；记录 -1 行为 |
| MS-T5 | RunOutPitchToGo/Velocity | clone #59203：A 组 ToGo 1.0+Vel 0.0；B 组只 Vel 5.0；接模板看停步尾音 | A 无降调、B 加快→音高目标/速率；无变化→未读或不是 pitch |
| MS-T6 | FakeDoppler/Camera | #77136 是 A-10 的 #56838.Operators[7]（该模板仅 1 直接单位）。clone #77136：A 组 FakeDoppler=False/删字段，B 组 Camera 改/删→#56838 指向 clone；再试给 #74517 clone 加 True+Camera | 喷气机掠过音高变化消失→FakeDoppler 被读；Camera 改值若有变化→真实用途；给直升机加若有变化→通用；全无变化→死数据或引擎真多普勒 |
| MS-T7 | 共享 RunSound 描述符 | 备份：改 #18466.TheSoundStream.FileName 为 light_track；让 #59491 与 #61397 的单位各一个起步 | 113 模板/113 直接单位同时变→证明共享与档案源；恢复备份 |
| MS-T8 | 缺省/删声音字段 | clone #59203 删 RunSound（保留 Idle）；另 clone 删 IdleAndStopSound（保留 time 1.0）；接 #53658.Operators[7]；与 #73859 对照 | 删后对应阶段静音→无回退；有全局声→记录内容；回答 #73859 静音与 #94264 有 time 无 idle |
| MS-T9 | 给无本类模板加算子 | #19900 的 #53586 只有 7 ops；clone #62922（或 #59203）append 到 #53586.Operators→STROP 2 移动 | 出现声→有/无算子即唯一有无条件；仍无声→查 selector/模板/类型 |
| MS-T10 | 步兵 #94264 共享链 | clone #94264+#81340+#59219；改 #18648 的 TWeaponModelHolder #47438.GroupDepiction 指 clone carrier；该班移动 | 只该班换声、其余 371 不变→证明步兵入口与共享边界；全变→还有共享层 |
| MS-T11 | 共享 TSoundStream #18459 | 备份：改 #18459.FileName 或 #18458.TheSoundStream→#18485；让 #59385/#62682、#59203/#62922、#59043 停步 | 改 #18459 → 5 算子/660 模板全变；只改 #18458 → 仅 59385/62682 变；证明 stream 共享 |
| MS-T12 | 低 LOD / DisabledOperators | 对 #53658 各档（high/mid/low/wrecked*）移动观察是否响；在某个 DisabledOperators 加 'MovementSound'/'RunSound' 等候选 token | 全档都响 + token 无效→本类不被按名禁用；有效→记录隐藏 token 约定 |
| MS-T13 | 共享算子本体 | 备份：直接改 #59043.RunOutFadeVelocity 4.0→0.05 不 clone；让 2–3 个重履带单位起步/停步 | 365 模板/365 直接单位全变→对象级共享；同时验证 RunOutFadeVelocity 被读；恢复备份 |
| MS-T14 | 孤儿 #114586/#114918 | 把 #53658.Operators[7] 临时指 #114586（Avion_Run 声）→ T-34 移动；另可尝试接通 #114918 的 carrier 给直升机 | 前者换声→#114586 只是被遗忘的孤儿算子；#114918 可实例化→只是没接 carrier；无效/崩→孤儿数据不完整 |

## 9. 未确认项（14 条，完整见 JSON `open_questions`）

1. 5 个淡入淡出/音高 Float32（另 IdleAndStopTime）的精确语义与单位：淡入/淡出“速度”是每秒比例、倒数时长还是曲线索引；RunOutPitchToGo=0.8 是倍率还是偏移；Velocity=0.4 的每单位时间是什么。
2. IdleAndStopTime 语义/单位、-1.0 是否关闭/无限哨兵；为什么 #94264 有 time=1.0 无 idle 声、#77136/#114586 完全无该字段。
3. 声音状态机：RunSound 是否按 UnitMovingType 自动循环；IdleAndStopSound 是停步瞬间一次性还是静止持续循环；pitch 参数作用在哪个声；#73859 的 32 艘船是不是真的无声或另有默认声。
4. FakeDoppler 与 Camera 的真正算法、是否真被读取；为何仅 #77136、直升机 #74517 没有；给其它对象加是否安全/生效；Camera 的 TRAN vs WSD 文本等价性。
5. 低 LOD 与 DisabledOperators：本类无 OperatorId、20 个 token 无 sound；高/中/低/残骸档是否都响、怎样才静音（是否引擎按类处理或另有逻辑）。
6. 缺省字段行为：RunSound 缺（#73859）、IdleAndStopSound 缺 4 个、IdleAndStopTime 缺 2 个、FakeDoppler 无显式 False——缺失=无声/回退/继承默认？往 3,342 个无本类模板加算子、同模板加第二个本类算子会怎样（原版无先例）。
7. 22 个运动声全无 SoundSettingsForLoading/UseSpecialLoop：是引擎默认 3D/循环设置，还是由本类 6 个 Float32 充当全部播放设置？Settings_Identifier 参与运行时查表吗？标签与资产不匹配（Apache=MOTOR_JEEP_*、aav=LOURD_RUN、Challenger=Abrams run）只是遗留吗？改 stream 而不改 label 足够吗？
8. 唯一无本类算子的 `Unit_Strop_2 #19900`（原型车，模板 #53586 缺少 MovementSound）是故意静音、漏配还是测试遗留？加声是否就补全（MS-T9）？
9. 孤儿 #114586（Run #18492 / Avion_Run.wav）与 #114918（carrier #114917 无入边）是删剩/预留还是未来内容；引擎加载时是否仍实例化。
10. 共享描述符/stream 的并发：多个单位同时用同一 TSoundDescriptor（#18466、#18476、#18458、#18462）时是独立声源还是复用；改共享文件是否所有引用者一起变（可测）。
11. 精确播放边界：RunInFadeVelocity 是音量还是音高；停步时 RunSound 是否先淡出再切 Idle；RunOutFadeVelocity 4.0 vs 5.0 是否有可感知差异。
12. 是否还有引擎/代码层的同发移动声（环境声、音频管理器默认）；若改 TSoundDescriptor 听感无变化，要先排除这一层。
13. 1,831 个 app 模板是否全部在运行时真被实例化/播放；T-34 等车型的移动声最终是否按模板直接引用生效，还是引擎另按 UnitMovingType/重量选。数据只支持“模板引用即生效”这一层。
14. 为什么 #59203 被 51 个不同用途车型复用（T-34、Scorpion、BTR-D、M113 FSV、Olifant、FV432…）：是按“中履带”统配还是引擎另有选择逻辑？若按类型自动选，改模板之外的对象是否也会影响 T-34？

## 10. 来源与复核

**数据（全部只读 `data/ndf/everything.ndfbin` + `data/reports/schema_reference.json` + `data/reports/vfs_index.json`）**

- schema_reference：**objects=16**；10 props：RunInFadeVelocity (16/16)、RunOutFadeVelocity (16/16)、RunOutPitchToGo (16/16)、RunOutPitchVelocity (16/16)、IdleAndStopOutFadeVelocity (16/16)、RunSound (15/16)、IdleAndStopSound (12/16)、IdleAndStopTime (14/16)、FakeDoppler (1/16)、Camera (1/16)。本次重算值与填充：**一致**。
- 16 对象 id、属性集合、10 个声明属性全覆盖、无未知属性、0 个 ClassNameForDebug；入边 1,833 条全为 TDepictionTemplate.Operators、1,833 模板、每模板 1 条、下标 0–8。
- 计数：1,831 个 app 直接单位 + 372 个步兵 = 2,203/2,204；all-graph 2,204/2,204；唯一缺 direct = #19900。carrier 1,833；app 引用 1,831 + GroupDepiction 372 = 2,203；orphan carrier #114917/template #114918。
- sound：22 个描述符（14 run + 8 idle）、27 条入边（全为本类）、20 streams/文件、22/22 `.ess` 在 VFS；#18459 共用；22/22 无 settings/specialloop。
- 模板上下文：1,829 TWreckage + 4 Debug；Operators 长度分布；10,973 DA；9,140 DA 有 DisabledOperators、20 token/123,056 次；仅 #81340 无 Actions。
- 复算脚本（%TEMP% 只读，非交付）：`wm_main.py`（16 对象全字段）、`wm_refs.py`（全库入边）、`wm_units.py`/`wm_routes.py`（单位 lane/direct vs graph）、`wm_sounds.py`（22 描述符→stream/file/owner）、`wm_final.py`/`wm_vfs2.py`（carrier、VFS）、`wm_stats2.py`（分布）。

**文档 / 深档 / 社区**

- `docs/modules/DEEP_PLAN.md` §2；`docs/UNIT_SCHEMA.md:381`（16 / 10 props）；`docs/UNIT_AUTHORING_GUIDE.md:355–378`（T-34 外观链、Operators 8 个）；`docs/NDF_DATA_GRAMMAR.md:58–80`（ObjectReference / TransTableReference）。
- 旧浅层：`docs/modules/03-visual.md:34,102`（Operators 14,168 项 / 16 类：MovementSound 1,833）；`docs/modules/00-overview.md:55`（外观链概述，本类字段未展开）。
- 深档对照：`TDepictionTemplate`（1,833 / 16 类 / Operators）、`TSoundDescriptor`（运动 22 = 14+8；无 SoundSettingsForLoading）、`TSoundHappening`（运动不走它）、`TSoundStream`、`TWeaponModelHolder`（#59219→#81340→#94264；372 班）、`TApparenceModelModuleDescriptor`（T-34 的 8 operators）、`TMouvementHandlerLandVehicleDescriptor`（无 Sound 字段/无入边）、`TCosmeticTurretOperatorDesc`、`TCosmeticSkeletalAnimationOperatorDesc`（Camera=TRAN[3] DefaultWorld 对照）。
- **社区已查**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`、`effects.md`——只有 Animation FileName 选 clip 与粒子参数，**没有移动音效/本类字段**；`archive/research/rd_mod-src/development/docs/*` grep `MovementSound`/`RunSound`/`IdleAndStop`/`FakeDoppler` **0 命中**；只有 WSD 实参：`XJU9_ZTZ_99A_CHI.unit.wsd:333–352`（坦克 @object_48）、`XJU9_KJ2000_CHI.unit.wsd:327–341`（喷气机 @object_49）、`XJU9_J20_CHI.unit.wsd`（同型）、`ztz99a-toolkit-original.unit.wsd:336+`（历史 WSD）。`archive/shelved/reverse_engineering/re_rtti.txt:9794–9795`；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:210`；`bigmek_data/schema/class_schema.json:202–214`。
- **web_search**（2026-12-21；`"TCosmeticMovementSoundOperatorDesc"`、`"RunOutPitchToGo" "Wargame Red Dragon"`、`"FakeDoppler" "TCosmetic"`、`"RunInFadeVelocity" Wargame Red Dragon`）：无有效公开技术说明命中。

**没找到 / 未验证**：没有社区文档或引擎反编译能说明 5 个淡入淡出/音高 Float32 的单位、IdleAndStopTime=-1、FakeDoppler/Camera 的算法；没有实机测试（子 Agent 不启动游戏）；以上运行期说法均按 open_questions / tests 标为待验。
