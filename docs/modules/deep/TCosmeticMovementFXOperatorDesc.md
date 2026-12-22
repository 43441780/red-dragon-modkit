# TCosmeticMovementFXOperatorDesc — 外观移动特效算子（MovementFX：履带/车轮扬尘 与 两栖水花）

> **状态**：`needs_test`（深度静态分析 2026-12-22；全部 tests `not_run`） · **置信度**：确定（数据/引用层） · **2 实例**（#58997、#59084）
> 作者：deep-movementfxop-b · 数据源：`data/ndf/everything.ndfbin` 只读全量重算 + `data/reports/schema_reference.json` + 社区/仓库文档 + `WarGame3.exe` 只读 RTTI/字符串
> 对应 JSON：[data/modules/deep/TCosmeticMovementFXOperatorDesc.json](../../../data/modules/deep/TCosmeticMovementFXOperatorDesc.json)

## 0. 一句话

`TDepictionTemplate.Operators` 里的纯外观「移动特效」算子——**不是 Modules 模块**：只有 3 个标量（`OperatorId` / `FXName` / `OnWater`）、0 条 ObjectReference 出边。

- `#58997`：`OperatorId=FXName='fx_deplacement'`，挂在**全部 1,259 个地面载具**（`UnitMovingType` 2/3/5/7/8）模板，1,259 个单位 1:1。
- `#59084`：`OperatorId=FXName='fx_deplacement_Amphibious'`、`OnWater=True`，挂在 433 个模板：401 个两栖车（与 #58997 同模板，两者之间固定隔一个 MovementSound）＋ 32 艘舰船独用。
- 覆盖 **1,291/2,204 个单位** = 全部 1,259 个地面载具 + 全部 32 艘舰船；541 架飞机/直升机和 372 个步兵（含 GroupeCombat 链）**没有**本类。
- 两根字符串绑定：`OperatorId` = `TDepictionDescriptor.DisabledOperators` 的 token（low/wrecked 档禁）；`FXName` = `TDepictionTemplate.Actions` 的单元素字符串键（动作分发）。
- 陆上：`fx_deplacement` → 履带 `#59046`（776 模板）/ 轮式 `#59010`（483）→ 两股骨骼挂点尘土。两栖：`#59089`（两栖车，`Fx_Eau`）/ `#73875`（32 艘船）。另有一个 `fx_Amphibious_Splash` 键（404 模板）没有对应算子。

## 1. 它做什么 / 引擎何时用它

T-34-85M 的入口：

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor, UnitMovingType=5)
└─ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28611
   └─ Depiction → TTimelyReceiverFactoryCarrier #41578
      └─ DepictionTemplate → TDepictionTemplate #53658（6 条 LOD，8 个 Operators）
         ├ Operators[0] SetToPose #58991
         ├ Operators[1] Turret #59082   [2] Turret #58993
         ├ Operators[3] StateDBWriter #59334
         ├ Operators[4] ChassisPorting #59083
         ├ Operators[5] CaterpillarTrack #59042
         ├ Operators[6] TCosmeticMovementFXOperatorDesc #58997  ← 本类
         ├ Operators[7] TCosmeticMovementSoundOperatorDesc #59203
         ├ DepictionAlternatives[6] #70657..#70662
         │    high 无 DisabledOperators；mid 11 名；low/wrecked* 14 名（含两个 fx token）
         └ Actions
              ['fx_deplacement'] → TSequencingActionHappening #59046
                    → TSimultaneousAction #81221
                    → Actions[0] TActionDescriptorLaunchEffetOnSousMobile #94149 {SousMobile 'FX_Fumee_Chenille_G1'}
                    → Actions[1] TActionDescriptorLaunchEffetOnSousMobile #94150 {SousMobile 'FX_Fumee_Chenille_D1'}
                    两者 EffetToLaunch → TActionCall #102863 {Action: TRAN[172] FX_Prod_Batiment_Base_Smoke_66_Call}
```

静态事实（**没有引擎源码/反编译/实测**，以下“触发”是数据语义推断）：

1. 本类在 `TDepictionTemplate.Operators` 列表里被实例化。它不存模型、骨骼、粒子、速度或阈值，只写“名字”。
2. `OperatorId` 与本类所在模板的 `TDepictionDescriptor.DisabledOperators` token 同名：low / wreckedhigh / wreckedmid / wreckedlow 档会写 `fx_deplacement` 与 `fx_deplacement_Amphibious`，high / mid 不写。**最自然的解释**：在这些 LOD/残骸档把该算子压掉（省性能）。全库这两个 token 总是成对同现。
3. `FXName` 与同模板 `Actions` 的单元素 `List<TableString>` 键同名。命中率不是抽样而是 **1,259/1,259 + 433/433** 全对账；推断引擎在“移动时”按 `FXName` 找到该键并启动值（一个 `TSequencingActionHappening`）。
4. 动作链（全为共享对象，不经过本类 ObjectReference）：陆上履带/轮式分别启动两股左右挂点烟；两栖车/船只启动 `Fx_Eau` 等水效（401 个车是 `TRAN[107] LevelBuildSymbolDatabaseProxy`，32 艘船是 `FX_Binder_Degats_Bateaux` + `FX_Binder_Degats`）。有一个重要反例见 §4.4：同样 `#59084` 在车/船上因为模板 `Actions` 不同而走完全不同的链。
5. `OnWater=True` 只在 #59084 出现；#58997 缺省。按字段名，这是**水陆闸门**：True 的实例用于水上移动，缺省用于陆地。没有显式 False 样本，也没有实测。
6. 它与 `TCosmeticMovementSoundOperatorDesc` 并列、同批模板（1,290/1,291 个同模板有 MovementSound），但前者管粒子、后者管声音；本类不改玩法。
7. 全库另有 404 个模板有 `['fx_Amphibious_Splash']` → `#59088`，但**没有任何 Operator 叫这个名字**（字符串只作为 Actions 键出现）。它可能是引擎在下水瞬间触发的另一条水花链，不属于本类的直接绑定。

## 2. 全量实例图景

### 2.1 两个对象的全值

| 对象 | OperatorId | FXName | OnWater | 被多少模板引用 | 被多少单位用 |
|---:|---|---|---|---:|---:|
| **#58997** | `fx_deplacement` | `fx_deplacement` | 缺省 | 1,259 个模板（1,263 条边，4 个模板重复） | 1,259 |
| **#59084** | `fx_deplacement_Amphibious` | `fx_deplacement_Amphibious` | `True` | 433 个模板 | 433 |

- 声明属性 **3 个**：`OperatorId` TableString（id 995）、`FXName` TableString（id 996）、`OnWater` Bool（id 1093）；class_id 162。
- 填充：OperatorId 2/2、FXName 2/2、OnWater 1/2；无额外属性，0 个 `ClassNameForDebug`。
- `top` 标记：#58997 True、#59084 False（只作记录，不解读为语义）。
- 0 条 ObjectReference 出边（两个对象都是纯标量叶子）；全库入边 **1,696 条**，100% 来自 `TDepictionTemplate.Operators`。
- 即：`schema_reference` 的 samples `['15232','15261']` 是字符串表下标 → `strings[15232]='fx_deplacement'`、`strings[15261]='fx_deplacement_Amphibious'`。

### 2.2 覆盖（2,204 个 `TUniteAuSolDescriptor`）

| 集合 | 单位数 | UnitMovingType |
|---|---:|---|
| 有 #58997 | 1,259 | 2:49 / 3:293 / 5:516 / 7:143 / 8:258 = 全部地面载具 |
| 有 #59084 | 433 | 2:5 / 3:8 / 5:19 / 7:123 / 8:246 / 9:32（401 地面 + 32 船） |
| 两者都有 | 401 | — |
| 只有 #58997 | 858 | 没有 #59084 的地面载具（其中 20 个 type7、12 个 type8） |
| 只有 #59084 | 32 | **全部 32 艘 UnitMovingType=9 舰船** |
| 都没有 | 913 | 6（飞机/直升机）:541 + 1（步兵）:372 |

- 有任意本类 = **1,291/2,204 = 58.58%**；`ApparenceModel` 口径 1,291/1,832 = 70.47%；`GroupeCombat` 口径 0/372。
- 模板↔单位 **严格 1:1**：1,291 个模板各被 1 个 carrier、1 个 app module、1 个单位引用；无共享模板、无孤儿；0 个步兵经 GroupeCombat 到达本类。
- `UnitMovingType` 的 7/8 并非全有 #59084：258 个 8 里 246 有（12 没有），143 个 7 里 123 有（20 没有）；反过来 **32 个非两栖型（5:19、3:8、2:5）却有 #59084**。
- 没有本类的类型只有 6（空中）与 1（步兵）——恰好全部。

### 2.3 模板/共享/位置

| 口径 | 数值 |
|---|---:|
| 入边 / 模板 | **1,696** 条 / **1,291** 个（#58997 1,263 边 / 1,259 模板；#59084 433 / 433） |
| 仅 58997 / 两者 / 仅 59084 | 858 / 401 / 32 模板 |
| 模板↔单位 | 1:1（1,291 单位）；模板:carrier:app module:unit = 1:1:1:1 |
| 58997 下标 | 4:128、5:681、6:423、7:27、8:4（合计 1,263，含 4 个重复） |
| 59084 下标 | 2:2、4:2、5:5、6:24、7:290、8:96、9:10、10:2、12:1、16:1（433） |
| 两者共存时 | 59084 总在 58997 后 **2** 位；中间固定 1 个 `TCosmeticMovementSoundOperatorDesc`：(5,7)283、(6,8)90、(4,6)21、(7,9)7 |
| Operators 长度（1,291 模板） | 5:2、6:107、7:366、8:387、9:307、10:102、11:13、12:3、13:2、15:1、19:1（总项 10,332，均长 8.00） |
| 模板共现类 | SetToPose 1,291、MovementSound 1,290、ChassisPorting 1,260、StateDBWriter 1,259、Turret 1,161、CaterpillarTrack 776、Wheels 487、PointCloudProvider 433、MvtCarousel 38、DegatFX 32 |
| 占比 | 1,291/5,175 模板 24.95%（含 Operators 的 2,606 中占 49.54%）；1,696/14,168 个 Operators 项 11.97%；2/196 operator 对象 1.02% |
| 共享 | #58997 → 1,259 模板；#59084 → 433 模板。**两者都不是私有对象** |

- 1,290/1,291 个本类模板也有 MovementSound（`TCosmeticMovementSoundOperatorDesc`）；唯一例外是 `Unit_Strop_2 #19900` → 模板 `#53586`（7 个 Operators，`#58997` 在 `[6]`，无 MovementSound）。
- 58997 后面是 MovementSound 的有 1,258/1,263 条边；前面是 CaterpillarTrack 776 或 Wheels 483。
- 本类模板的 low + 3 个 wrecked 档都有 `DisabledOperators`；high/mid 无。

### 2.4 异常与边界（都是真数据）

| 情况 | 模板 / 单位 | 说明 |
|---|---|---|
| 有 `fx_deplacement_Amphibious` 键却没有 #59084 | #51330 / `Unit_M577A1_ANZ #19442`；#50895 / `Unit_M113A1_LRV_ANZ #19347`；#50998 / `Unit_M132 #19370`（都 UnitMovingType=8） | 键 → #59089；也有 splash 键。像漏配算子 |
| UnitMovingType 7/8 却连键都没有 | 32 个（20 个 7 + 12 个 8）：`Unit_BTR60PB #18804`、`Unit_BVP1P #18832`、`Unit_Stridsvagn_103B #19895`、`XA180` 系列、`Barge_OTAN/PACT`、`ProtoBatal_OTAN/PACT` 等 | 无 #59084、无两个水效键；要补要同时补键+链 |
| #58997 出现 2 次 | #52100 `Unit_OT_810 #19597`、#52104 `Unit_OT_810_APC #19598`、#52108 `Unit_OT_M5_Internacional #19599`、#55018 `Unit_Zachlam #20203` | 都是 9 项 Operators，`[5]` 与 `[8]` 均为 #58997，`[6]`MovementSound、`[7]`Wheels。原因/效果未知 |
| Debug 单 high 模板 | #113414 / `Unit_HEMTT_E3 #113400`（`TDebugDepictionSelector #18562`） | 只有 1 条 high descriptor #113415、无 `DisabledOperators`；6 个 Operators，`#58997` 在 `[4]`，Actions `['fx_deplacement']` → #59010（轮式） |
| 没有 MovementSound | #53586 / `Unit_Strop_2 #19900` | 7 个 Operators 含 #58997 在 `[6]`；`fx_deplacement` → #59010 |
| type7 却走履带烟链 | #55253 `Unit_Barge_OTAN #20259`、#55482 `Unit_ProtoBatal_OTAN #20281` | Actions 指向 `FX_Prod_Batiment_Base_Smoke_66_Call`，不是轮式链 |
| 空中模板也写 fx token | 541 个模板（无本类算子）的 low+3 wrecked 共 2,164 个 descriptor 含这两个 token | DisabledOperators 有 token ≠ 模板有本类算子 |

## 3. 字段速查（完整版见 JSON `key_fields`）

| 字段 | 类型 | 含义 / 典型 | 改法 / 坑 |
|---|---|---|---|
| `OperatorId` | TableString | 算子字符串身份，**继承自 TAbstractCosmeticMvtOperatorDesc**；等于 `TDepictionDescriptor.DisabledOperators` 的 token。2/2：`fx_deplacement` / `fx_deplacement_Amphibious`。全库这两个串的出现：本类 OperatorId/FXName 4 次；DisabledOperators 每个 token 各 7,312 个描述符；Actions 键 1,259 / 436 个模板；没有其它字段引用。 | 要保留 LOD 禁用行为就保持原名。改名会让 5,148 个本类模板 descriptor 的 token 失配（推测低档不再禁，未测 MFX-T5）。两个对象高共享，先 clone。 |
| `FXName` | TableString | 触发用的 **Actions 键**（单元素 `List<TableString>`）。2/2 与 OperatorId 同文。1,259/1,259 #58997 模板有 `['fx_deplacement']`（776→#59046 履带 / 483→#59010 轮式）；433/433 #59084 模板有 `['fx_deplacement_Amphibious']`（401→#59089 / 32→#73875）；另有 3 个模板有该键无算子。 | 可指向模板里已有的键；新键要在模板 Actions 建 `[新FXName]→TSequencingActionHappening`（克隆链）。只改 FXName 不建键预期静默（未测）。拼写必须是 `fx_deplacement`（不是 deployment）。 |
| `OnWater` | Bool | 水面闸门；只有 #59084 写 `True`（1/2）。#58997 缺省（没有 False 样本）。推断 True 只在水中触发、缺省是陆地版。EXE 元数据邻近有 `OnRoad` 串但 NDF 无该属性。 | 两栖/舰船保留 True；别给 #58997 随便加 True（可能让陆地尘土只在水中触发，未测）。`OnWater` 不决定用哪条键（FXName 决定）。MFX-T3/T4。 |

## 4. 绑定机制与数据对账

### 4.1 OperatorId → `TDepictionDescriptor.DisabledOperators`

- 20 个禁用 token 里，`fx_deplacement` 与 `fx_deplacement_Amphibious` 各 **7,312** 个描述符；**同现同缺**（7,312 = 7,312）。
- selector 分布（全局）：low 1,827、wreckedhigh 1,831、wreckedmid 1,827、wreckedlow 1,827；**high 0、mid 0**。
- 属于本类 1,291 个模板的：**5,148 个不同描述符** = 1,290 个正常 6-LOD 模板 × 4 档 = 5,160 个模板引用位，其中 6 个 token 描述符被 2/4 个模板共享（18 owner 位 → 6 对象，去重少 12）；Debug #113414 的 1 个 high 无 token。
- 其余 **2,164** 个 = 541 个**没有本类算子**的空中模板 × 4 档（low、wreckedhigh、wreckedmid、wreckedlow 各 541）。
- `TDepictionDescriptor.DisabledOperators` 的名字词表（20 个）里常见的是 `physic_impact_effect`、`weapon_effet_tag1..4_physic_fire_effect`、`Chassis`、`Tracks`、`Wheels`、`chaleur1..3`、`radar`、`fx_deplacement`、`fx_deplacement_Amphibious`、`tourelleN/Naxe`。
- 推断：low/wrecked 档会按 `OperatorId` 把这个移动特效算子（以及 `FXName` 那个动作）压掉，high/mid 正常显示。**未实测**。

### 4.2 FXName → `TDepictionTemplate.Actions`

| 键 | 模板数 | 值 |
|---|---:|---|
| `['fx_deplacement']` | 1,259 | #59046（776，履带链）/ #59010（483，轮式链），均 `TSequencingActionHappening` |
| `['fx_deplacement_Amphibious']` | **436**（433 有 #59084 + 3 有键无算子） | #59089（404，两栖车链）/ #73875（32，舰船链） |
| `['fx_Amphibious_Splash']` | 404（401 双算子 + 3 缺 #59084） | #59088（404）；**全库无任何 Operator 以此名为 OperatorId/FXName** |

- 含 #58997 的 1,259 个模板 **全部**有 `['fx_deplacement']`；含 #59084 的 433 个 **全部**有 `['fx_deplacement_Amphibious']`。没有反例。
- 键是 **单元素 List<TableString>** 而不是 TableString 标量；必须逐字符匹配，包括大小写和下划线。
- 全库 33 个不同 OperatorId 值（163 次；TDepictionTemplate.md 旧记 32）中只有 4 个同时是 Actions 首段 token（`fx_deplacement`、`fx_deplacement_Amphibious`、`chaleur1`、`chaleur2`）——所以不能假设“OperatorId 自动找同名键”，本类恰好两个字符串相同，但分工不同。

### 4.3 陆上动作链（共享对象；与算子对象不是引用关系）

**履带 776 个模板：**

```text
Actions['fx_deplacement'] = TSequencingActionHappening #59046   （被 776 个模板引用）
  └ ActionDescriptor → TSimultaneousAction #81221              （只被 #59046 引用 1 次）
      ├ Actions[0] TActionDescriptorLaunchEffetOnSousMobile #94149  SousMobile 'FX_Fumee_Chenille_G1'
      │    └ EffetToLaunch → TActionCall #102863
      └ Actions[1] TActionDescriptorLaunchEffetOnSousMobile #94150  SousMobile 'FX_Fumee_Chenille_D1'
           └ EffetToLaunch → TActionCall #102863
                Action: TRAN[172] FX_Prod_Batiment_Base_Smoke_66_Call（无 NamedParams/LocalVariables）
```

**轮式 483 个模板：**

```text
Actions['fx_deplacement'] = TSequencingActionHappening #59010
  └ TSimultaneousAction #81193
      ├ #94128 SousMobile 'FX_Fumee_Roue_G1'  → TActionCall #102849
      └ #94129 SousMobile 'FX_Fumee_Roue_D1'  → TActionCall #102849
           Action: TRAN[170] FX_Batiment_Base_Dest_Lourd_Call
```

这一层共享：`#59046` 776、`#59010` 483；`#81221/#81193/#94149/#94150/#94128/#94129` 各 1；`#102863` 2（两支 D1/G1 共用一个 TActionCall）、`#102849` 2。**改链要逐层 clone**。

### 4.4 两栖 / 舰船 / 下水水花

**401 个双算子两栖车模板（键合计 404 个）：**

```text
Actions['fx_deplacement_Amphibious'] = TSequencingActionHappening #59089   （404 个模板）
  └ TActionDescriptorLaunchEffetOnSousMobile #81249
      LocalVariables: #94191 parVehicleWidth (float), #94192 parVehicleLength (float)
                      （InitialValue 都是空 TConstantInteger #160）
      SousMobile: 'Fx_Eau'
      EffetToLaunch → TActionCall #94194
           NamedParams: parVehicleWidth→#94191, parVehicleLength→#94192
           Action: TRAN[107] LevelBuildSymbolDatabaseProxy
```

**32 艘舰船（UnitMovingType=9）：**

```text
Unit_Chamsuri #20261 → ApparenceModel #30487 → carrier #43392 → TDepictionTemplate #55278（10 Operators）
  Operators[7] = #59084 ; Operators[8] = PointCloudProvider #59085 ; [9] = DegatFX #73863
Actions['fx_deplacement_Amphibious'] = TSequencingActionHappening #73875   （仅 32 个模板；= 全部舰船）
  └ TSimultaneousAction #89561（LocalVariables #94191/#94192）
      ├ #99984 SousMobile 'Fx_Eau'  → TActionCall #106159 → TRAN[180] FX_Binder_Degats_Bateaux
      └ #99985 SousMobile 'Chassis' → TActionCall #106160 → TRAN[181] FX_Binder_Degats
```

**404 个模板的 `['fx_Amphibious_Splash']`（无算子同名）：**

```text
Actions['fx_Amphibious_Splash'] = TSequencingActionHappening #59088  （404 = 401 双算子 + 3 缺 #59084）
  └ TActionDescriptorLaunchEffetOnSousMobile #81248（LocalVariables #94191/#94192）
      SousMobile 'Fx_Eau'
      EffetToLaunch → TActionCall #94193
           NamedParams parVehicleWidth→#94191, parVehicleLength→#94192
           Action: TRAN[106] PointCloudProviderPrincipal
```

- 舰船链和两栖车链完全不同（同一个 #59084，两个不同 Actions 结果）——**动作由模板 Actions 决定，不由算子对象决定**。
- `#94191/#94192` 被 7 处引用：2 个 LaunchEffet 的 LocalVariables、#89561 的 LocalVariables、#94194/#106159/#106160/#94193 的 NamedParams。改它们会同时影响两栖车、船、splash。

## 5. 典型样本链

### 5.1 T-34-85M（履带，只有陆上特效）

`#19914 → #28611 → #41578 → #53658 → Operators[6] #58997`。`Actions['fx_deplacement'] → #59046 → #81221 → #94149/#94150 → #102863 → TRAN[172] FX_Prod_Batiment_Base_Smoke_66_Call`；SousMobile `FX_Fumee_Chenille_G1` / `_D1`。T-34 的 6 个 descriptor：high #70657 无禁用；mid #70658 11 名；low #70659 与 wrecked #70660–62 14 名（含这两个 fx token）。无 #59084、无两栖/splash 键。

### 5.2 FV601 Saladin（轮式）

`Unit_FV601_Saladin #19016 → TDepictionTemplate #49230`（7 个 Operators）：`[0] SetToPose #58991`、`[1] Turret #59082`、`[2] StateDBWriter #59316`、`[3] ChassisPorting #58995`、`[4] Wheels #58996`、**`[5] MovementFX #58997`**、`[6] MovementSound #59137`。`Actions['fx_deplacement'] → #59010 → #81193 → #94128/#94129 → #102849 → TRAN[170] FX_Batiment_Base_Dest_Lourd_Call`，SousMobile `FX_Fumee_Roue_G1` / `_D1`。

### 5.3 Unit_2S15_Norov（两栖，两者都有）

`Unit_2S15_Norov #18637 → 模板 #47379`（9 个 Operators）：`[5] #58997`、`[6] MovementSound #59043`、`[7] #59084`、`[8] PointCloudProvider #59085`。Actions：`['fx_deplacement']→#59046`（履带尘）、`['fx_deplacement_Amphibious']→#59089`（Fx_Eau→LevelBuildSymbolDatabaseProxy）、`['fx_Amphibious_Splash']→#59088`（Fx_Eau→PointCloudProviderPrincipal）。这是「同模板里 59084 = 58997 后 2 位、中间 MovementSound」的 283 个 `(5,7)` 样本之一。

### 5.4 Unit_Chamsuri（舰船）

`Unit_Chamsuri #20261 → 模板 #55278`（10 个 Operators）：`[0] SetToPose`、`[1] MovementSound #73859`（32 艘船的无声音占位）、`[2]–[6]` 5 个 Turret、**`[7] #59084`**、`[8] PointCloudProvider #59085`、`[9] DegatFX #73863`。`Actions['fx_deplacement_Amphibious']→#73875→#89561→#99984/#99985`（§4.4）；**没有** `['fx_deplacement']` 键，也没有陆上算子。

### 5.5 其它边界样本

- `Unit_HEMTT_E3 #113400 → 模板 #113414`：`TDebugDepictionSelector #18562`、1 条 high descriptor #113415（无 DisabledOperators）；6 个 Operators，`#58997` 在 `[4]`；`fx_deplacement → #59010`（轮式）。
- `Unit_Strop_2 #19900 → 模板 #53586`：7 个 Operators（`SetToPose / Turret×2 / StateDBWriter / ChassisPorting / Wheels / #58997`），没有 MovementSound；`fx_deplacement → #59010`。
- `Unit_OT_810 #19597 → 模板 #52100`：`[5]` 与 `[8]` 都是 #58997（另外 3 个相同结构见 §2.4）。
- `Unit_M577A1_ANZ #19442 → 模板 #51330`：有 `['fx_deplacement']→#59046`、`['fx_deplacement_Amphibious']→#59089`、`['fx_Amphibious_Splash']→#59088`，但 Operators 里只有 #58997（无 #59084）。

## 6. 怎么改（按场景）

**0）先定位**：在 /unit 里逐层点对象：`Unit → Modules['ApparenceModel'] → Depiction（carrier）→ DepictionTemplate → Operators[i]`。**按类找 operator**，不要硬编码下标。它是叶子，对象页不会显示子模块；动作要回到模板的 `Actions` 里按 `FXName` 找。T-34 的 `Operators[6]` 是标准例子。

**1）只替换一个单位的移动特效（不换链）**：

1. clone 本类对象（例 `#58997 → 新 id`）。
2. 改 clone 的 `FXName` 为一个**目标模板 Actions 已有**的单元素键（比如双算子模板里可以将 `fx_deplacement` 改成 `fx_deplacement_Amphibious`）。
3. 把该单位模板 `Operators[i]` 的 ObjectReference 从原对象改成 clone。
4. 因为 1,291 个本类模板与单位 1:1，这只会影响该单位；如果只是 clone 但不改任何字段，画面不变（需要换键或换链）。

**2）做一条新特效链（最常规）**：

- clone 整条链（履带：`#59046 → #81221 → #94149/#94150 → #102863`；轮式：`#59010 → #81193 → #94128/#94129 → #102849`）。
- 改 `SousMobile`（必须是模型实际存在骨骼；履带 `FX_Fumee_Chenille_G1/D1`、轮式 `FX_Fumee_Roue_G1/D1`），或改 `TActionCall.Action` 为已有 TRAN（例如 `FX_Prod_Batiment_Base_Smoke_66_Call`、`FX_Batiment_Base_Dest_Lourd_Call` 等）。
- 在**该单位的私有模板**的 `Actions` 里新增 `[新FXName] → 克隆的 TSequencingActionHappening`（键写成 1 段 List<TableString>）。
- 把 `clone.FXName` 设为新键；把 `Operators[i]` 指向 clone。
- 验证：不许直接改 `#59046`（776 模板）、`#59010`（483）、`#59089`（404）、`#73875`（32）——它们都是共享壳。

**3）只改一个单位的动作而不换键**：clone 链上的每一层（到 `TActionCall`），用**同一** `FXName` 保留键名，把模板 Actions 里的键改指克隆链（或把 clone 插进 Operators 并保持键名相同）。若只 clone TActionCall 但 #59046 仍指向旧链，新对象不会生效。

**4）两栖/舰船**：

- 两栖车：`#59084` 的 `FXName='fx_deplacement_Amphibious'` + `OnWater=True`；模板必须有 `['fx_deplacement_Amphibious']` 键。
- 船：同样 #59084 + OnWater True，但模板键的链为 #73875（不是 #59089）。
- 缺 #59084 但有键的 3 个模板（§2.4 表）：把现成 #59084（或 clone）append 到 Operators 即可（键已有）。缺两个键的 32 个两栖型单位：需要同时补键+链（没有原版样本，属改造，未测）。
- `fx_Amphibious_Splash` 没有算子对应：不要靠改 `FXName` 来“制造”它，除非先做实验（MFX-T12）。

**5）低 LOD / 残骸**：

- 原版 low / wreckedhigh / wreckedmid / wreckedlow 都会禁用本类（`DisabledOperators` 里有两个 token）。
- 想低模也保留尘土：clone 该档的 `TDepictionDescriptor`，从 `DisabledOperators` 删 `fx_deplacement`（若要保留两栖也保留水效再删 `fx_deplacement_Amphibious`），接回模板。T-34 的 low `#70659` 只被 #53658 引用 1 次，可放心 clone。
- 想彻底让某个单位没有移动特效：从 `Operators` 删本类项（是否报错未知）；或改 `OperatorId` 使 token 失配（推测低档不再禁用，等于低档反而恢复，未测）。
- high/mid 没有任何 fx token；想把低模恢复只做 low 即可，wrecked 各档也可以同样做。

**6）自检**：

1. `Operators` 里对应 slot 已换、没动别的项（4 个重复模板有 2 个 #58997）。
2. `clone.FXName` 与模板 `Actions` 键逐字符一致（大小写、下划线、`deplacement` 不是 `deployment`）。
3. 若换了链，目标键仍指向 `TSequencingActionHappening`；`SousMobile` 骨骼存在于模型。
4. low/wrecked descriptor 的 token 与 OperatorId 一致（要禁用时）；`OnWater` 保持 True。
5. 没给无本类的模板（尤其 541 个空中模板）误加算子或删错东西。
6. 离线 `unit_editor.py check`；写回/进游戏未验。

## 7. 坑 / 常见错误

- **不是 Modules**：不在 Modules 里，不是 `TApparenceModelModuleDescriptor` 字段，不能放进 controller；只作为 `TDepictionTemplate.Operators` 的列表项。它 0 个 ObjectReference 出边，不存在“子模块”可点。
- **两个对象都高度共享**：改原 `#58997` 影响 1,259 个模板/单位，改原 `#59084` 影响 433 个。`clone` 后一定要把所属模板 `Operators[i]` 指到 clone。**只 clone 并改，不改指针 = 白改**。
- **只 clone 算子不够**：动作链是共享的（#59046 776、#59010 483、#59089 404、#59088 404、#73875 32、#94191/#94192 7 处）。要换效果必须 clone 链；只改链不 clone 会波及整批。
- **OperatorId 与 FXName 是两根弦**：恰好 2/2 同值，但用途不同。`OperatorId` 对应 DisabledOperators token，`FXName` 对应 Actions 键。只改 FXName 时 low 档仍按旧 OperatorId 禁用；只改 OperatorId 时 low 档 token 失配（推测不再禁用）。不要以为 OperatorId 会自动去 Actions 找键（全库只有 4 个 OperatorId 同时是 Actions 首段）。
- **键是 List，不是字符串**：`['fx_deplacement']`，不是 `'fx_deplacement'`。拼错（`fx_deployment`）、大小写不同、改 FXName 不建键，都预期不触发（未测；原版 100% 有键，无缺键反例）。
- **别动 OnWater 的缺省**：只有 #59084 写 `True`；#58997 是缺省，没有显式 False 样本。`OnWater=False` 与缺省是否等价、`OnWater=True` 加到陆上算子会怎样，都未测。EXE 里另有 `OnRoad` 串而 NDF 没有此属性。
- **`DisabledOperators` 的 token 总是成对**：high/mid 从不出现，low/wrecked 4 档总同时写 `fx_deplacement` 与 `fx_deplacement_Amphibious`。想恢复低模陆上尘土，删 `fx_deplacement` 即可（若两栖也要留再删另一）；**没有单独删一个 token 的原版样本**。另外 541 个无本类算子的空中模板也写这两个 token（2,164 个描述符）——**token 存在不能证明算子存在**。
- **3 个明显漏配**：`#51330/#50895/#50998`（M577A1_ANZ / M113A1_LRV_ANZ / M132）有键无 #59084；**32 个两栖型单位**连键都没有。不要把 UnitMovingType=7/8 当作一定有水效。
- **4 个重复算子模板**：`#52100/#52104/#52108/#55018` 的 `Operators[5]` 与 `[8]` 都是 #58997（各 9 项：`[6]`MovementSound、`[7]`Wheels）。不知道是否双倍尘土；替换时注意两个位置。
- **Debug / 无音效边界**：`#113414`（HEMTT_E3）是单 high 的 Debug 模板（无 DisabledOperators）；`#53586`（Strop_2）没有 MovementSound。不要拿 1,291 里的所有模板都当「6 LOD + MovementSound」。
- **舰船与两栖车不是一条链**：32 艘船用 #73875 → Fx_Eau + Chassis → FX_Binder_Degats_Bateaux / FX_Binder_Degats；401 个两栖车用 #59089 → Fx_Eau → TRAN[107] LevelBuildSymbolDatabaseProxy。同一个 #59084 会因模板 Actions 不同而完全不同。**舰船没有陆上算子/键**。
- **`fx_Amphibious_Splash` 无算子**：404 个模板的 Actions 键，全库没有 OperatorId/FXName 叫它。临时把某算子 FXName 指过去是否可用，没样本。
- **`fx_` 命名空间不只本类**：`fx_fire`、`fx_propulsion_on/off`、`fx_flare`、`leftVortex/rightVortex`、`reactor`、`FX_Helice_1/2`、`chaleur1..3` 等都不是本类；`fx_deployment` 不存在。`chaleurN` 是 `TCosmeticLaunchActionDesc`。
- **本类不碰玩法**：不存速度/伤害/压制/命中/模型/声音/阈值。粒子强度/大小/时长在 `TActionCall.NamedParams` 与效果资源里；触发频率与速度阈值连字段都没有（引擎逻辑）。
- **参数不是自己的**：两栖/船的 `parVehicleWidth`/`parVehicleLength` 是 `#94191/#94192`（InitialValue = 空 `TConstantInteger #160`），7 处共享；改它们会影响两栖车、船、splash 三条链。
- **旧文档数字**：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:209` 旧记 1,652 条引用，本轮全量 = 1,696（TDepictionTemplate 深档也 1,696）。以 1,696 为准。
- **别把数据推断说成实测**：所有运行语义都是字段名/拓扑/计数上的推断，tests 全部 `not_run`。

## 8. 未解 / 待测

- 触发时机与频率：引擎何时、多久调用一次本类算子？速度阈值/定时器是否存在？本类没有字段，纯数据无法回答（MFX-T7）。
- `OnWater` 的确切语义与缺省：True=只在水面？缺省=陆地？显式 False 与缺省同义吗？EXE 邻近的 `OnRoad` 串是什么（未声明属性）？
- `FXName` 是否真是引擎的查表键：数据 100% 对上 ≠ 代码证明；`OperatorId` 是否也被用于触发？二者改到不相同会怎样？
- 为什么 OperatorId 与 FXName 2/2 同值？是否历史遗留/冗余？无样本可判二者不一致时谁生效。
- 引擎对“移动时持续触发动效”的实现（每帧/间隔/一次性）及多条共享链并发（#102863 被两支共用等）是否有互斥或性能问题。
- 两栖车的 `TRAN[107] LevelBuildSymbolDatabaseProxy`、splash 的 `TRAN[106] PointCloudProviderPrincipal` 具体生成什么效果（名字像引擎代理而非粒子名）；为何两栖车与舰船用完全不同的链。
- 3 个有键无 #59084 的模板是数据缺陷还是服务端逻辑；补 #59084 是否就能生效（MFX-T10）。
- 32 个 UnitMovingType=7/8 却完全无两栖水效的单位（BTR60PB 等）是“不能浮渡”还是漏配；19 个非两栖型却有 #59084 是为何。
- 4 个重复 #58997 的模板：运行时是否双倍扬尘，或引擎按对象去重（MFX-T9）。
- 541 个无本类算子的空中模板为什么还写 fx tokens（2,164 描述符）。
- `['fx_Amphibious_Splash']` 谁触发（可能是引擎下水瞬间；若真，是否受本类 OnWater 影响 / 与 #59084 的两栖循环如何协作）。
- `#94191/#94192` 共享 7 处，cloning 边界/同步引用是隐藏坑；`parVehicleWidth/Length` 的初值 #160 是空整数常量，实际单位/数值未知。
- EXE 侧未能可靠地定位运行时代码（候选 vtable 的地址有落在函数中段的，未据以做行为断言）；没有反编译/动态验证。
- 旧 `UNIT_PROPERTY_SCHEMA.md` 的 1,652 计数如何得出（旧解析是否漏 4 个重复/不同过滤），未回改旧档。

## 9. 测试规格（全部 `not_run`）

| ID | 做什么 | 预期/判读 |
|---|---|---|
| MFX-T1 | clone #58997，FXName 改 `fx_deplacement_missing`（OperatorId 保留），接 #53658.Operators[6]；T-34 平地移动；对照只改指针 | FXName 是查 Actions 的键 → 无烟；若仍有烟→按 OperatorId/类触发 |
| MFX-T2 | 双算子模板 #47379：clone #58997，FXName 改 `fx_deplacement_Amphibious`，接 land 槽；陆地移动；反方向同理 | 陆地也播两栖链 → 键只由 FXName 决定；不播 → OnWater/另外闸门 |
| MFX-T3 | clone #59084，OnWater=False / 删字段；接 #47379.Operators[7]；陆地/水面分别移动；船 #55278 同款 | 水上水效消失→OnWater 是闸门；不变→未读/另有条件 |
| MFX-T4 | clone #58997 加 OnWater=True，接 T-34 #53658.[6]；陆地移动 | 尘土消失→OnWater=只在水面触发；不变→非闸门/另有 OnRoad |
| MFX-T5 | clone #58997，OperatorId 改 `fx_deployment_test`（FXName 不变），接 T-34；拉远 low/wrecked | low 恢复尘土→按 OperatorId 字符串禁用；仍禁→按类/FXName |
| MFX-T6 | clone low #70659，删 DisabledOperators 的 fx 两 token，接回 #53658；low 档移动 | low 重现尘土→token 是 LOD 开关；仍无→另有 LOD 逻辑 |
| MFX-T7 | 不改：T-34 静止 / 原地转 / 起步 1m / 持续 10s 观察尘土时机 | 仅位移移动中连续→引擎逻辑；其余规律记录 |
| MFX-T8 | clone 履带整链（5 个对象），改克隆 #102863.Action 为明显 TRAN，在 #53658.Actions 新键 `['fx_deplacement_test']` → 克隆 #59046；clone #58997 FXName 改新键，接 [6] | T-34 播新效果 → FXName→Actions→链端到端成立；别的模板不变 |
| MFX-T9 | 观察 4 个重复模板（OT_810 等）尘土是否双倍；clone #52100 把 [8] 的 #58997 删掉对比 | 双倍/减半→重复是缺陷；无差→引擎去重/只跑一次 |
| MFX-T10 | 3 个有键无 #59084 模板（#51330 等）把 #59084 append 到 Operators，入水移动 | 出现两栖水效→只是漏算子；仍无→需另状态/骨骼 |
| MFX-T11 | Unit_BTR60PB #18804 / #48179：clone #59084 + #59089（+ #94191/#94192），模板加 `['fx_deplacement_Amphibious']` 与 splash 键，append 算子，入水 | 出水效→模板缺配置；无→不游泳/无水面外观 |
| MFX-T12 | 不改：M577A1_ANZ #19442（#51330 有 splash 键无 #59084）下水观察；2S15 Norov 对照 | M577 也出水花→splash 由引擎触发，不属本类 |
| MFX-T13 | Chamsuri #55278：clone #59084 OnWater=False 接 [7]，看 Fx_Eau/Chassis 是否消失；另把 #59084 接到无 amph 键的 T-34 | 船水效随 OnWater 失效→OnWater 有效；缺键静默→键必需 |
| MFX-T14 | 选一个无本类的空中模板：clone 模板 + 加 #58997 + 新 `['fx_deplacement']` 键（克隆链），让飞机飞 | 有烟/报错/无 → 本类是否与模型/类型解耦 |

详细步骤（含每个对象 id、预期现象与边界）见 JSON `tests` 的 `what` / `result`。

## 10. 证据与来源

- `data/reports/schema_reference.json → TCosmeticMovementFXOperatorDesc`：objects=2；3 props（OperatorId/FXName TableString 2/2；OnWater Bool 1/2）；与本轮重算一致。
- `data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读全量：objects #58997/#59084；入边 1,696（1,263 + 433），100% `TDepictionTemplate.Operators`；1,291 模板 / 1,291 单位 1:1；1,291 = 1,259 地面 + 32 船；UnitMovingType 明细见 §2.2。
- 动作对账：`['fx_deplacement']` 1,259 → #59046 776 / #59010 483；`['fx_deplacement_Amphibious']` 436 → #59089 404 / #73875 32；`['fx_Amphibious_Splash']` 404 → #59088。
- 禁用：全库 `fx_deplacement` / `fx_deplacement_Amphibious` 各 7,312 个 descriptor（low 1,827 / wreckedhigh 1,831 / wreckedmid 1,827 / wreckedlow 1,827；high/mid 0）；本类模板 5,148 个不同 descriptor；541 个空中模板 2,164 个。
- T-34-85M 链：见 §1/§5.1。WSD 样本：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:329–332`（@object_47 仅 OperatorId/FXName），L703 `[fx_deplacement]`；全部 WSD 无 `OnWater`。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt:9792–9793` 有 `TCosmeticMovementFXOperator` 与 `TCosmeticMovementFXOperatorDesc`。WarGame3.exe（SHA256 `FE70E785…ECDE`）只读：.rdata 0x19D6D38 类名后紧跟 `OnRoad`、`OnWater` 字串（NDF 只有 OnWater）；exe 里 `fx_deplacement` 字节 0 次（纯数据字符串）。
- 社区文档：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/{visuals,effects,movement-sensors}.md` 与 `rd_mod-src/development/docs` 的 fx_deplacement/MovementFX/OnWater/dust/poussi 检索 0 条；`web_search` 2026-12-22 四组关键词无有效命中。
- 深档交叉：`TDepictionTemplate`（Actions 单键数 1,259/436/404，T-34 模板）、`TDepictionDescriptor`（DisabledOperators 词表/T-34 六条）、`TCosmeticMovementSoundOperatorDesc`（并行算子，T-34 [7] #59203）、`TCosmeticDegatFXOperatorDesc` / `TCosmeticLaunchActionDesc` / `TCosmeticChassisPortingDesc`（同类范式）、`TActionDescriptorLaunchEffetOnSousMobile`、`TSimultaneousAction`、`TSequencingActionHappening`、`TActionCall`、`TPinnableValue`。
- 旧档：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:209`（旧 1,652，与现读 1,696 不一致）、`archive/shelved/bigmek_data/schema/class_schema.json:193`（3 属性）、`docs/modules/03-visual.md:34,43,121,123,193`、`docs/UNIT_AUTHORING_GUIDE.md:370–378`、`docs/UNIT_SCHEMA.md:479`。

> 所有 tests 均为实验规格（`not_run`）；本档的运行语义结论都是静态推断，不是实测。
