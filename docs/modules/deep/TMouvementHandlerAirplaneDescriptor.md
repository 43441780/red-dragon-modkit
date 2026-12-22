# TMouvementHandlerAirplaneDescriptor — 固定翼飞机移动处理器（深度档案）

> 状态 **needs_test** · 置信度 **确定**（实例/引用/分布/共享已全库回算；字段语义与高度换算尚有未定项，见 §4、§11）
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），以下计数全部为 2026-12-21 本轮回库重算。
> 机器可读版：[TMouvementHandlerAirplaneDescriptor.json](../../../data/modules/deep/TMouvementHandlerAirplaneDescriptor.json) · 作者 deep-moveair · 2026-12-21
> 未启动游戏、未改 NDF；§12 全部是 **not_run** 实验规格。

## 1. 一句话 & 数据速览

**固定翼专属移动处理器**：279 个实例经 279 个 `TModuleSelector.Default` 一对一覆盖 279 个 `TUniteAuSolDescriptor` 固定翼；存 6 档速度（500–1100 km/h）、5 档飞行高度、6 档最低高度、4 个起落架字符串，并各自引用 1 个 `TAirplanePhysicsConfiguration`（1:1）与全机共享的飞机暴击表 `#45192`。与直升机同为 `UnitMovingType=6`，但走本类。**结构/数值确定；运行时公式未实测。**

| 项 | 实测值（everything.ndfbin 回算） |
|---|---|
| 类 | `TMouvementHandlerAirplaneDescriptor`，class_id 121；声明 **12** 个属性（无缺省、无可选） |
| 实例 | **279** 个，id 45200–113430（278 个 45200–47200，另 1 个 113430）；无 `_ShortDatabaseName` / `ClassNameForDebug` |
| 填充 | **12/12 属性 × 279/279 实例**（全部 fill=1.0） |
| 出引用 | `PhysicsConfiguration`→`TAirplanePhysicsConfiguration`（279 个不同目标，1:1）；`CriticalEffectModule`→`#45192`（279 全共享）。此外只有字符串名，无别的 ObjectReference |
| 直接入边 | 仅 `TModuleSelector.Default` **279** 条（每个 handler 恰 1 条 = 1:1；无其它类、无单位直挂） |
| selector | 279 个全被使用；ControllerName 全 `MouvementHandlerController`；Selection 全 `[#34410]`；无 InitStage |
| 覆盖单位 | **279** 个 `TUniteAuSolDescriptor`，每个恰 1 条 `Modules['MouvementHandler']`；279/279 `UnitMovingType=6`、有 `AttacheAeroport`、ScannerConfiguration 默认 `UnitType=4` |
| 全库 “空中” | 541 个 AuSol `UnitMovingType=6` = 279 固定翼 + 262 直升机（6 不是固定翼专属） |
| 共享 | 原版 handler、selector、physics 均 1:1（无跨单位共享）；`#45192` 全 279 共享；Position 仅 5 个共享对象；filter `#34410` 全库共享 |
| T-34 | **不在链上**：T-34 → selector `#22640` → `TMouvementHandlerLandVehicleDescriptor #36088`；T-34 的 CE 是 `#34437` 不是飞机的 `#45192` |

## 2. 它做什么：挂接链与引擎线索

```text
Unit_A10_Thunderbolt_II #20557  (TUniteAuSolDescriptor)
├─ Modules["MouvementHandler"] → TModuleSelector #32303
│    ControllerName = "MouvementHandlerController"
│    Selection      = [#34410]        （共享 filter；OR: ParamId 11 = 1 或 2）
│    Default        → TMouvementHandlerAirplaneDescriptor #45200
│         ├ Maxspeed 26000 / FlyingAltitude 26000 / MinimalAltitude 5200
│         ├ PhysicsConfiguration → TAirplanePhysicsConfiguration #56843 （53 个字段有值）
│         └ CriticalEffectModule → TCriticalEffectModuleDescriptor #45192
├─ Modules["CriticModule"] → TModuleSelector #32296 → Default #45192   （同一张表）
├─ Modules["Position"]     → TModuleSelector #32297 → Default TPositionModuleDescriptor #45194
│    LowAltitudeFlyingAltitude = 26000（= handler.FlyingAltitude）; Radius = 1560
├─ Modules["AttacheAeroport"] → TModuleSelector #32309 → Default #45206
└─ Modules["ApparenceModel"] #32299 → Depiction → TSubDepiction #77137 (IdName = "Landing Gear")
```

- **是什么**：`MouvementHandlerController` 槽的实现类，只存“怎么飞、飞多快、飞多高、起落架资源名、用哪份物理配置、受击用哪张表”。它不存模型、武器、燃油、观瞄；也不存气动几何/舵面/发动机（在 `TAirplanePhysicsConfiguration`），更不存可变爬升速度/加减速/转弯（固定翼没有这些字段）。
- **实际的“飞多高”有第二份**：单位 `TPositionModuleDescriptor.LowAltitudeFlyingAltitude`。279 架中 278 架的 handler.FlyingAltitude 与它严格相等；唯一例外 `Unit_JH7_CHI #20693`（handler #46208=65000，Position #45224=52000）。279 架只共享 5 个 Position 对象（45194×63、45212×36、45224×77、45250×95、45348×8）。
- **与物理配置是一对一**：279 个 handler 指向 279 个不同 `TAirplanePhysicsConfiguration`；该类全库 284 个对象，另 5 个 `#114277–#114281` 无任何入边（孤儿）。在用配置按 59 字段去掉 4 个 `*TuningDone` bool 后只有 45 种不同数值 tuple（大量克隆同档）。
- **与暴击表是全共享**：279/279 → `#45192 CriticalEffectModule_Airplane`；279 个单位 `Modules['CriticModule']` 的 selector `#32296` 也 → 同一 `#45192`。这是“全库 2,204/2,204 单位的两条路同指一张 CE”规律的飞机分支。
- **native 线索（不是行为证明）**：`WarGame3.exe` 只读字符串扫描有 `TMouvementHandlerAirplaneDescriptor`（0x15c7f30）及 7 个字段名、`TAirplanePhysicsConfiguration`（0x15bd868）等；`archive/shelved/reverse_engineering/re_rtti.txt:8808-8815` 有 `TMouvementHandlerAirplaneDescriptor` / `TMouvementHandlerAirplane` / `TMethodCallbackHolder<TMouvementHandlerAirplane>`，`:8339-8340` 有 `TAirplanePhysicsConfigurationProxy` / `TAirplanePhysicsConfiguration`。→ 存在 native 飞机运动处理器与物理配置类；未做函数级反汇编，字段公式未证。
- **覆盖单位的判别组合**：`UnitMovingType=6` + `Modules['MouvementHandler']` 的 Default 为本类 + `Modules['AttacheAeroport']`（全库只有 279 个 AuSol 有）+ ScannerConfiguration 默认 `UnitType=4`（279/279）。仅凭 6 会混入 262 架直升机。

## 3. 全部 12 个声明属性（全表）

> 类型取自类声明；填充 = 279 实例回算。括号内为换算值（高度两说见 §4.2）。**粗体是常用改动项。**

| # | 属性 | 类型 | 填充 | 含义 / 单位 | 典型值（279 实例） | 改法 / 坑 |
|---:|---|---|---:|---|---|---|
| 1 | **`ControllerName`** | TableString | 279/279 | 分派键：`MouvementHandlerController`；必须与 selector 同名字段一致。不是槽键 `MouvementHandler`，也不是类名。 | 恒 `MouvementHandlerController` | 保持原值；写错 / 改类不修改会让 selector 与模块不配对（未测报错） |
| 2 | **`Maxspeed`** | Float32 | 279/279 | 固定翼最大/巡航飞行速度（raw）。km/h = raw ÷ 52；数据全为 52 的整数倍。ResidentMario：planes always move at the same speed。 | 6 档（见 §4.1）：52000=1000 ×108、46800=900 ×75、39000=750 ×70、31200=600 ×23、57200=1100 ×2、26000=500 ×1。A-10=26000=500（最慢）；MiG-31=57200=1100（最快） | 目标 km/h × 52。别拿 unit.VitesseCombat（279 全 16900=325 km/h）推速度；只改 Maxspeed 是否被别处限速未测（MA-T1） |
| 3 | **`UnitMovingType`** | Int32 | 279/279 | 移动类别枚举；6=空中。必须等于单位同名字段；6 同时含固定翼 279 + 直升机 262。 | 279/279 = 6；279 单位也全 6 | 固定翼保持 6；不要改成陆上/海军，也不要用 6 区分机种 |
| 4 | **`FlyingAltitude`** | Float32 | 279/279 | 巡航/默认飞行高度（raw）。与 Position.`LowAltitudeFlyingAltitude` 278/279 相等。换算未定：÷74.2857（本档案主表）或 ÷52（ResidentMario）。见 §4.2。 | 5 档：65000×96、52000×76、26000×63、39000×36、78000×8 → ÷74.2857 = 875/700/350/525/1050 m（另一说 ÷52 = 1250/1000/500/750/1500） | 改它须同步 unit Position 的 `LowAltitudeFlyingAltitude`（5 个共享对象，先 clone）；并保证 MinimalAltitude 更小；MA-T2 |
| 5 | **`MinimalAltitude`** | Float32 | 279/279 | 最低飞行高度（raw）。ResidentMario：飞机拒绝低于此高度（防误炸自己）；WARNO 同义 AltitudeMin 还说会让某些攻击在此中断。只在本类出现。 | 6 档：13000×95、10400×77、5200×58、7800×36、15600×8、2600×5 → ÷74.2857 = 175/140/70/105/210/35 m（÷52 = 250/200/100/150/300/50） | 原版 279/279 严格 < FlyingAltitude；默认 ÷5 只是 273/279，6 个例外（§4.3）。调大可能中止对地攻击，调小可能自伤；MA-T3 |
| 6 | **`PhysicsConfiguration`** | ObjectReference → `TAirplanePhysicsConfiguration` | 279/279 | 每架固定翼专属的飞行物理配置引用（目标类 59 个声明字段：几何、质量、翼面积、舵面、升降副翼、发动机、气动增益、调参 bool）。本类只存引用。 | 279 个不同目标 → 1:1；总数 284，5 个孤儿 #114277–#114281。A-10→#56843；rfa Tornado IDS→#58896；F-16C→#57424；MiG-31→#58311 | 气动调整都去目标类 clone（AgilityRadiusInMeter、MaxG、RollStrength、MassInTons、WingSizeInM2…）；只 clone handler 仍共用 physics；MA-T5 |
| 7 | **`CriticalEffectModule`** | ObjectReference → `TCriticalEffectModuleDescriptor` | 279/279 | 受击/暴击后果表。全 279 → `#45192 CriticalEffectModule_Airplane`；不是 unit 槽键 CriticModule。 | 279/279 → #45192。该表 Front 4 / Sides 3 / Rear 4 条效果，Bounds `{1:10}`，TerrainCriticalEffectTimer 5.0，无地形表（§5.3） | 要改须 clone #45192 + 具体 TCriticalEffect_*，并同时改 unit CriticModule（#32296→Default）与 handler 字段；不要原地改 #45192 / #32296；MA-T7 |
| 8 | **`GunMuzzleSpeed`** | Float32 | 279/279 | 机炮炮口速度（raw，疑似 speed 口径）。279 全 300000；与弹药 `FX_vitesse_de_depart` 的 300000 同值（43 个弹药对象；234/279 架至少有一个 300000 弹药）。无引用关系。 | 279/279 = 300000（÷52 = 5769.23 km/h ≈ 1602.6 m/s） | 不要当伤害/射程/备弹；多数改机不用动。疑似飞机机炮通用枪口/曳光初速；作用未证（MA-T4） |
| 9 | `LandingGearOutPhysicalPropertyName` | TableString | 279/279 | 起落架放下条件名；不是引用。全 `InShowRoom`。rd_mod：InShowRoom 条件使起落架军械库显示、实战飞行隐藏。 | 279/279 = `InShowRoom`（全库该串 280 次：279 本字段 + 1 个 TDepictionMissileSelector.PhysicalProperty） | 保持原值；没有别的物理属性就别改。写错大小写/名字可能让军械库起落架不显示；MA-T6 |
| 10 | `LandingGearSubDepictionName` | TableString | 279/279 | 起落架子外观的 `IdName`；全库正好 279 个 `TSubDepiction.IdName = "Landing Gear"`（每架一个）。 | 279/279 = `Landing Gear`；例 A-10 的 TSubDepiction #77137 | 只在模型有对应 IdName 时改；带空格、大小写敏感；改错起落架不显示；MA-T6 |
| 11 | `FrontLandingGearMeshNodeName` | TableString | 279/279 | 前起落架网格/骨骼节点名。 | 279/279 = `Train_Avant` | 骨骼硬约束（rd_mod）；模型骨骼不叫这个才改；拼错前起落架绑定/动画失败；别与后互换 |
| 12 | `BackLandingGearMeshNodeName` | TableString | 279/279 | 后起落架网格/骨骼节点名。 | 279/279 = `Train_Arriere` | 同 Front；注意拼写，模型改名时前后一起核（MA-T6） |

## 4. 换算口径与数值分布

### 4.1 速度：`Maxspeed` ÷ 52 = km/h

| raw | 实例数 | km/h | 典型单位 |
|---:|---:|---:|---|
| 26000 | 1 | 500 | `Unit_A10_Thunderbolt_II`（全库最慢） |
| 31200 | 23 | 600 | A-4 / Harrier GR1 / Alpha Jet / Buccaneer 等 |
| 39000 | 70 | 750 | A-6 / A-7 / Su-25 / F-117 / AV-8B 等 |
| 46800 | 75 | 900 | F-4 / Mirage F1 / MiG-23 / Su-27 系列等 |
| 52000 | 108 | 1000 | F-16 / F-14 / Tornado / Mirage 2000 等（最大档） |
| 57200 | 2 | 1100 | `Unit_Mig31_Foxhound`、`Unit_Mig31M_Foxhound`（最快） |

证据：Toolkit `values-and-ownership.md`（converted speed = raw / 52）、ResidentMario notebooks/05（Maxspeed / 52）、TK3600 速查表（all speed are ×52）三处一致。**279 个单位对象的 `VitesseCombat` 全部 = 16900（325 km/h）**，与 279 个 Maxspeed 无一相等；不能用它推速度（MA-T1）。

### 4.2 高度：两种社区口径冲突（本档案主表 ÷74.2857）

| raw | 实例数 | ÷74.2857（本档案主表口径） | ÷52（ResidentMario） |
|---:|---:|---:|---:|
| 26000 | 63 | 350 m | 500 m |
| 39000 | 36 | 525 m | 750 m |
| 52000 | 76 | 700 m | 1000 m |
| 65000 | 96 | 875 m | 1250 m |
| 78000 | 8 | 1050 m | 1500 m |

- **÷74.2857 一方**：Toolkit 的 converted distance = raw / 74.2857142857；旧 04-move-sense / 00-overview（“高度 52000=700m”）沿用；rd_mod FPV 将 `TPositionModuleDescriptor.LowAltitudeFlyingAltitude` 设为 `80 × 520/7` 并实测到约 80 m AGL（`fpv.md:475`、`build_data.py:224-225`）——说明 Position 高度字段用 `520/7` raw/米（距离尺度），支持与它 278/279 相等的 handler.FlyingAltitude 也用该尺度。
- **÷52 一方**：ResidentMario/wargame-data 的 notebooks/05 明确把 FlyingAltitude、MinimalAltitude、LowAltitudeFlyingAltitude 都 ÷52，结果刚好整除：26000→500、39000→750、52000→1000、65000→1250、78000→1500；MinimalAltitude 得 50–300 的整档。数值整齐度支持这一说。
- **Toolkit 没有直接背书**：`movement-sensors.md` §Aircraft and helicopters 没有列 FlyingAltitude / MinimalAltitude / GunMuzzleSpeed（0 命中）；`values-and-ownership.md` 还特别提醒“换算只适用于使用该换算的字段，不是所有相近名字”。所以两说都只是间接证据。**未实测前，改高度请按 raw 档位选，不要按“米”互乘。**（MA-T2）
- Position 侧按单位的低空高度分布与 handler 略有差别：65000:95、52000:77（因为 JH7_CHI 的 65000/52000 不一致），其余 26000:63、39000:36、78000:8 相同。279 个单位只用 5 个共享 Position 对象（45194/45212/45224/45250/45348），全部 Radius=1560、RelativeScanningPosition=(0,0,520)、都没有 NearGroundFlyingAltitude / MinAltitudeWhileMovingTowardTarget。

### 4.3 最低高度：六档与 5 倍默认关系

| raw | 实例数 | ÷74.2857 | ÷52 | 与 FlyingAltitude 的关系 |
|---:|---:|---:|---:|---|
| 2600 | 5 | 35 m | 50 m | 仅 5 个 J35/Draken：FlyingAltitude 26000 → ÷10 |
| 5200 | 58 | 70 m | 100 m | 默认：FlyingAltitude 26000 或 39000 → ÷5 |
| 7800 | 36 | 105 m | 150 m | FlyingAltitude 39000 → ÷5 |
| 10400 | 77 | 140 m | 200 m | FlyingAltitude 52000 → ÷5（JH7_CHI 例外：65000/10400=6.25×） |
| 13000 | 95 | 175 m | 250 m | FlyingAltitude 65000 → ÷5 |
| 15600 | 8 | 210 m | 300 m | FlyingAltitude 78000 → ÷5 |

- **273/279 恰为 FlyingAltitude ÷ 5**；6 个例外：`Unit_J35F #20685`、`Unit_J35FS #20686`、`Unit_J35S #20687`、`Unit_Saab_Draken #20783`、`Unit_Saab_Draken_J35F #20784`（均 26000/2600 = ÷10）与 `Unit_JH7_CHI #20693`（65000/10400 = 6.25×）。
- 原版 279/279 `MinimalAltitude < FlyingAltitude`。它不是位置模块的一部分（Position 没有对应字段），只在本类。
- 语义：ResidentMario 数据字典“Airplanes refuse to go below this altitude（为防早期单位误炸自己的 bug 而加）”；WARNO 后继 `AltitudeMin` 的词典“Minimum flying altitude; will break off from certain attacks if they involve going deeper”。这两条支持“飞行下限/攻击中断”，但 WGRD 运行时公式未证（MA-T3）。

### 4.4 其它字段

- `UnitMovingType` 279/279 = 6；`GunMuzzleSpeed` 279/279 = 300000（÷52 = 5769.23 km/h ≈ 1602.6 m/s）；`ControllerName` 279/279 = `MouvementHandlerController`；`LandingGearOutPhysicalPropertyName` 279/279 = `InShowRoom`；`LandingGearSubDepictionName` 279/279 = `Landing Gear`；`FrontLandingGearMeshNodeName` 279/279 = `Train_Avant`；`BackLandingGearMeshNodeName` 279/279 = `Train_Arriere`。
- **档位化**：279 个 `(Maxspeed, FlyingAltitude, MinimalAltitude)` 只有 **22 种** tuple，最多的是 (52000,65000,13000)×51、(52000,52000,10400)×35、(46800,65000,13000)×32、(39000,26000,5200)×29、(46800,52000,10400)×23、(52000,26000,5200)×15、(39000,52000,10400)×14、(39000,39000,7800)×13、(31200,39000,7800)×11、(39000,65000,13000)×11。说明数据是档位模板不是逐机微调。
- 角色分布：Ground Attack Aircraft 93、Air Superiority fighter 84、Multirole combat aircraft 83、SEAD 19。SEAD 18/19、Air Superiority 76/84 在 65000；Ground Attack 54/93 在 26000。Factory 7 有 264、12 有 15；23 国（US 28、URSS 27、SA 15、CHI 15、ISR 14、NK 13、UK 13、ITA 12、TCH 12、FR 12、YUG 12、POL 12…）。

## 5. 引用 / 被引用 / 共享

### 5.1 它引用谁（出引用）

| 字段 | 目标 | 数量 / 关系 | 备注 |
|---|---|---:|---|
| `PhysicsConfiguration` | `TAirplanePhysicsConfiguration` | 279/279，279 个不同目标（双射） | 该类共 284 个：279 在用、5 个孤儿 `#114277–#114281` 无入边；在用对象的所有入边只有本字段 279 条 |
| `CriticalEffectModule` | `TCriticalEffectModuleDescriptor #45192` | 279/279 → 1 个目标 | `_ShortDatabaseName='CriticalEffectModule_Airplane'`；279 全共享 |
| 字符串名（**不是 ObjectReference**） | `TSubDepiction.IdName` / 条件名 / 骨骼名 | `Landing Gear` 对应 279 个 TSubDepiction；`InShowRoom` 全库 280 次；`Train_Avant`/`Train_Arriere` 是骨骼名 | 不做引用图边统计 |

- `TAirplanePhysicsConfiguration`：59 个声明字段；279 个在用配置（去掉 4 个 TuningDone bool）只有 45 种不同数值 tuple；例：AgilityRadiusInMeter 400×112、300×56、350×41、320×24、500×20…；MaxG 20×259、9×9、17.1×8、16×3；MinG 恒 -3。**本类不存这些值。**
- `#45192` 的入边共 **280** 条 = 279 个 `TMouvementHandlerAirplaneDescriptor.CriticalEffectModule` + 1 个 `TModuleSelector #32296.Default`；`#32296` 被 279 个飞机的 `Modules['CriticModule']` 引用（全库只有这 279 个用它）。`#32296` 的 ControllerName='CriticalEffectController'、Selection=[#34410]。

### 5.2 谁引用它（入边）

| 指针 | 数量 | 备注 |
|---|---:|---|
| `TModuleSelector.Default` → 本类 | **279** | **唯一入边类型**；279 个 selector 与 279 个 handler 一一对应；每个 selector 的 ControllerName=`MouvementHandlerController`，Selection=[#34410]（共享 filter；OR: ParamId 11∈{1,2}；全库 3,741 条 Selection 边），均无 InitStage |
| 上述 selector 的单位 `Modules['MouvementHandler']` | **279** | 每个 selector / 每个单位都恰 1 条；槽名固定 `MouvementHandler`；279 个单位全部 UnitMovingType=6，全部有 AttacheAeroport，ScannerConfiguration.UnitType=4 |
| 其它类 / 直挂单位 | 0 | 递归扫全库 ObjectReference/List/MapList/Map 后无其它引用 |

### 5.3 `#45192 CriticalEffectModule_Airplane` 内容（279 个 handler 与 279 个单位共用）

- `_ShortDatabaseName='CriticalEffectModule_Airplane'`；`ControllerName='CriticalEffectController'`；`Bounds Map{1:10}`；`TerrainCriticalEffectTimer=5.0`；无 `EffectsFromTerrain`。
- **EffectsOnFront（4）**：#56824 `ReduceIdentification`（10 s）；#56825 `LimitVision`（MaxRange 6000，10 s）；#56826 `LoseFuel`（LossRatio 0.5，10 s）；#56827 `LimitPrecision`（Limitation 0.05，20 s）。
- **EffectsOnSides（3）**：#56828 `LoseFuel`（0.5，10 s）；#56829 `EvacuateAirplane`；#56830 `AddDamages`（2.0）。
- **EffectsOnRear（4）**：#56831 `ReduceIdentification`（10 s）；#56832 `LoseFuel`（0.5，10 s）；#56833 `EvacuateAirplane`；#56834 `AddDamages`（2.0）。
- “哪条路驱动战斗暴击”（handler 字段 vs unit.CriticModule）未证，详见 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) 的 CM-T1 与本档 MA-T7。

### 5.4 共享统计

- **零共享（原版）**：279 个 handler 各被 1 个 selector、1 个单位使用；279 个 selector 也各 1 个单位；279 个 `PhysicsConfiguration` 各 1 个 handler。原版没有任何两个单位共享一个 handler / selector / physics（与直升机 1–23 共享形成鲜明对比）。
- **但**整机复制/KJ-2000 那样的 wsd 照抄会把这些 1:1 引用一起复制成共享；编辑前仍应 clone handler + selector（要改的 physics / CE 一起 clone）。公共共享件是 filter `#34410`、`#45192`、279 个 `TSubDepiction "Landing Gear"` 和 5 个 Position 对象。
- 原版 279 个单位仅用 **5 个** `TPositionModuleDescriptor`（45194 63 单位、45212 36、45224 77、45250 95、45348 8）；它们全部 Radius=1560、RelativeScanningPosition=(0,0,520)。改高度时如果直接改 Position 会连带几十架。

## 6. 典型实例（16 个；全值在 JSON `sample_instances`）

> 每个样本的 `values` 都含 **12 个 handler 字段全值**，另有 `selector`、`physics_configuration`、`position_module`、`position_low_altitude`、`unit_vitesse_combat`、`physics_key_values`；A-10 样本还有 `physics_full_values`（53 字段）。本表只列便于比较的几项；`units=1`（全部）。

| handler | 代表单位（unit id） | selector | physics | km/h | FlyingAltitude raw | MinimalAltitude raw | Mass t | Agility | MaxG |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **#45200** | **`Unit_A10_Thunderbolt_II` (#20557)** | 32303 | 56843 | 500 | 26000 | 5200 | 10.0 | 150 | 16 |
| #47193 | `Unit_rfa_Tornado_IDS` (#20833) | 34294 | 58896 | 1000 | 52000 | 10400 | 28.0 | 400 | 20 |
| #45796 | `Unit_F16C_Block_50_52_US` (#20635) | 32897 | 57424 | 1000 | 65000 | 13000 | 7.81 | 300 | 20 |
| #46990 | `Unit_Su25_Frogfoot` (#20804) | 34091 | 58681 | 750 | 26000 | 5200 | 13.31 | 200 | 20 |
| #45645 | `Unit_F14_Tomcat` (#20614) | 32746 | 57256 | 1000 | 78000 | 15600 | 35.0 | 400 | 20 |
| #45639 | `Unit_F117_Nighthawk` (#20613) | 32740 | 57249 | 750 | 78000 | 15600 | 10.66 | 350 | 20 |
| #46645 | `Unit_Mig31_Foxhound` (#20755) | 33746 | 58311 | 1100 | 78000 | 15600 | 30.0 | 500 | 20 |
| #46652 | `Unit_Mirage_2000` (#20756) | 33753 | 58319 | 1000 | 65000 | 13000 | 7.81 | 300 | 20 |
| #47123 | `Unit_Tornado_IDS` (#20823) | 34224 | 58823 | 1000 | 52000 | 10400 | 28.0 | 400 | 20 |
| #46208 | `Unit_JH7_CHI` (#20693) ⚠ | 33309 | 57862 | 900 | 65000 | 10400 | 35.0 | 400 | 20 |
| #46151 | `Unit_J35F` (#20685) ⚠ | 33252 | 57800 | 900 | 26000 | 2600 | 7.81 | 320 | 20 |
| #46067 | `Unit_Harrier_GR1` (#20673) | 33168 | 57707 | 600 | 26000 | 5200 | 7.76 | 300 | 9 |
| #113430 | `Unit_Mirage_IIIE2Z_SA` (#113417) | 113422 | 113437 | 900 | 52000 | 10400 | 7.81 | 320 | 20 |
| #47004 | `Unit_Su27M_Flanker` (#20806) | 34105 | 58697 | 1000 | 52000 | 10400 | 7.81 | 300 | 20 |
| #45541 | `Unit_Eurofighter_Typhoon_UK` (#20599) | 32642 | 57154 | 1000 | 65000 | 13000 | 7.81 | 300 | 20 |
| #46546 | `Unit_Mig25PD` (#20741) | 33647 | 58210 | 1000 | 78000 | 15600 | 28.0 | 400 | 20 |

⚠ = 两个原版数据例外：JH7_CHI 的 handler.FlyingAltitude=65000 但单位 Position=52000；J35F 的 MinimalAltitude=2600（÷10 而非 ÷5）。所有 16 个样本的 `GunMuzzleSpeed` 都是 300000、`CriticalEffectModule` 都是 45192、4 个起落架字符串都同 §4.4。

## 7. A-10A 全链（样本的全部值）

**对象链**：`Unit_A10_Thunderbolt_II #20557` → `Modules['MouvementHandler']` → selector `#32303` → Default `#45200` → `PhysicsConfiguration #56843`；`Modules['CriticModule']` → selector `#32296` → Default `#45192`；`Modules['Position']` → selector `#32297` → Default `#45194`；`Modules['ApparenceModel'] #32299` 里有 TSubDepiction `#77137`（IdName='Landing Gear'）。

**单位关键字段（非本类，仅作上下文）**：`_ShortDatabaseName='Descriptor_Unit_A10_Thunderbolt_II'`、`ClassNameForDebug='Unit_A10_Thunderbolt_II'`、`MotherCountry='US'`、`ProductionYear=1978`、`Factory=7`、`Category=2`、`MaxPacks=1`、`CoutEtoile=5`、`ProductionPrice=[155,200,200,200,200]`、`MaxDeployableAmount=[0,2,0,0,1]`、`ShowInMenu=[True,False,False,False,False]`、`HitRollECMModifier=-0.2`、`UnitMovingType=6`、`VitesseCombat=16900`、`Key=98`；27 个 Modules 槽（TypeUnit、Flags、CriticModule、TargetCoordinatorModule、Position、Inflammable、LinkTeam、Experience、CompanyUnit、Visibility、ApparenceModel、WeaponManager、Damage、Halo、MouvementHandler、Fuel、ScannerConfiguration、Scanner、GhostManager、MissileCarriage、Cadavre、AttacheAeroport、IAStratModule、StateEngine、Debug、Selection、FlareModule；仅 MissileCarriage 在 279 架里 276 架有）。

**handler #45200 全 12 字段（raw）**：

| 字段 | 值 | 备注 |
|---|---|---|
| ControllerName | `MouvementHandlerController` | = selector #32303.ControllerName |
| Maxspeed | 26000.0 | 500 km/h；全库最慢档 |
| UnitMovingType | 6 | 单位 #20557 同值 |
| FlyingAltitude | 26000.0 | 350 m（÷74.2857）或 500 m（÷52）；= Position #45194.LowAltitudeFlyingAltitude=26000 |
| MinimalAltitude | 5200.0 | 70 m（÷74.2857）或 100 m（÷52）；= FlyingAltitude ÷5 |
| PhysicsConfiguration | 56843 | TAirplanePhysicsConfiguration |
| CriticalEffectModule | 45192 | CriticalEffectModule_Airplane（279 全共享） |
| GunMuzzleSpeed | 300000.0 | 279 全常量 |
| LandingGearOutPhysicalPropertyName | `InShowRoom` | |
| LandingGearSubDepictionName | `Landing Gear` | |
| FrontLandingGearMeshNodeName | `Train_Avant` | |
| BackLandingGearMeshNodeName | `Train_Arriere` | |

**selector #32303**：ControllerName `MouvementHandlerController`、Selection `[#34410]`（共享 filter，Condition #47305=OR(#47302 11=1,#47303 11=2)）、Default `#45200`。

**physics #56843（TAirplanePhysicsConfiguration，53 个字段有值；全部值在 JSON `sample_instances[0].physics_full_values`）重点**：AirplaneLength 13.7、HeightOverLength 0.06、WidthOverLength 0.14、MassInTons 10.0、WingSizeInM2 47.77、AileronSizePercent 33.0、ElevatorSizePercent 13.4、EnginePowerInTons 8.0、VerticalStabilizerPercent 8.0、RudderSizePercent 7.2、Aileron/Elevator/RudderAngularRangeInDeg 15/15/20、LiftQuality 5.0、DragQuality 3.89、AgilityRadiusInMeter 150.0（全库最紧）、AltitudeStrength 0.4、AltitudeSoft 2.52、MaxDiveAngleInDegree 20、MaxG 16（少数非 20）、MinG -3、RollStrength 1.5、RollSoft 0.1、RollAdjust 2500、RadialStrength 0.2、RadialSoft 1.33、PitchSoft 0.545、PitchStrength 0.0035、YawStrength 0.2、YawSoft 1.0、SpeedStrength 0.4、SpeedIntegralCoefficient 0.23、SpeedMaxFactor 10、SpeedMaxDistance 100、WingPositionY 1.68、AnticipationTime 0.94、VerticalAnticipationTime 1.5；`GeometryTuningDone/GameplayTuningDone/ServoControl_Pitch_TuningDone=True`（未写 ServoControl_Final_TuningDone）。其余字段全值同 JSON。

**#45192 的入边**：279 个 handler.CriticalEffectModule + selector #32296.Default；`#32296` 被 279 个单位 Modules['CriticModule'] 引用。A-10 的 `Modules['WeaponManager'] #32300` → Default #45197 → 其子树里弹药 91317（Arme 40）与 91318（Arme 3）的 `FX_vitesse_de_depart` 均为 300000，91319（Arme 60）为 104000（与 GunMuzzleSpeed 同值的线索，不是引用）。

## 8. 证据：社区 / rd_mod / EXE

- **全库重算**：类 121，279 对象，12 声明属性全部 279/279 填充；279 个 selector/Default/单位一对一；279 个不同 physics；`#45192` 入边 280 = 279 + 1；279 个单位的 VitesseCombat 全 16900；`AttacheAeroport` 279/279；Scanner UnitType=4 279/279；`UnitMovingType=6` 541=279+262。
- **Toolkit**：`values-and-ownership.md`（速度 ÷52、距离 ÷74.2857；并警告换算不适用所有相似字段）；`movement-sensors.md` §Aircraft and helicopters 没给本类三个高度/炮口字段的换算（未找到）。TK3600 速查表：速度 ×52；range 78000=1050 m；movement types 6 = flying。
- **ResidentMario/wargame-data**：README 定义 `AirplaneFlyingAltitude`（Airplanes fly at this altitude）、`AirplaneMinimalAltitude`（refuse to go below this altitude，早期防自炸 bug）；notebooks/05 把 `FlyingAltitude` 与 `MinimalAltitude` 都 ÷52（→ 500–1500 m、50–300 m），并明确把 `LowAltitudeFlyingAltitude` 映射为 HelicopterFlyingAltitude、`NearGroundFlyingAltitude` 映射为 HelicopterHoverAltitude 也 ÷52。与 Toolkit 的 /74.2857 说法冲突（见 §4.2 与 §11）。
- **rd_mod**：`model.md:12`/`AGENTS.md:7`（起落架保留原版独立子外观 + InShowRoom 条件，军械库显示、实战飞行隐藏）；`DATA_MODEL.md:273`（Train_Avant/Train_Arriere 骨骼命名硬约束）；`DATA_MODEL.md:216`（固定翼行速/高/最低高度）；`DATALINK.md:11`（F-14 的 78000/15600 继承）；`fpv.md:475` 与 `build_data.py:224-225`（LowAltitudeFlyingAltitude 设为 80×520/7 → 实测约 80 m AGL）；`XJU9_KJ2000_CHI.unit.wsd:1322-1385` / `XJU9_J20_CHI.unit.wsd:1372-1435`（本类 12 字段全值照抄）。
- **EXE / RTTI**：`WarGame3.exe` 只读字符串中 TMouvementHandlerAirplaneDescriptor@0x15c7f30、MinimalAltitude@0x15c7f64、GunMuzzleSpeed@0x15c7f8c、LandingGearOutPhysicalPropertyName@0x15c7f9c、LandingGearSubDepictionName@0x15c7fc0、FrontLandingGearMeshNodeName@0x15c7fdc、BackLandingGearMeshNodeName@0x15c7ffc、FlyingAltitude@0x15aefeb、PhysicsConfiguration@0x15bd55d、TAirplanePhysicsConfiguration@0x15bd868、InShowRoom@0x1b8fc88；RTTI `re_rtti.txt:8808-8815`（TMouvementHandlerAirplane/Descriptor 及 TProperty<M/I…>）、`:8339-8340`（TAirplanePhysicsConfiguration(Proxy)）。仅证明类存在，未反汇编。
- **旧档校正**：旧 04-move-sense 的 279 / 279 selector / 279 单位 / 1:1 / CriticalEffectModule 全 #45192 / GunMuzzleSpeed 全 300000 / 4 个起落架串 / 速度 6 档 / 高度 5+6 档 / `Train_Avant` 等均复现。本轮新增/校正：unit.VitesseCombat 全 16900 且不等于 Maxspeed；handler.FlyingAltitude 与 Position 278/279 相等（JH7_CHI 例外）；FA/MA 非统一 ÷5（6 例外）；Physics 1:1 + 5 孤儿 + 45 种数值 tuple；GunMuzzleSpeed 与弹药 FX 300000 同值；Landing Gear 279 个 TSubDepiction；高度换算 /52 与 /74.2857 的社区冲突。

## 9. 怎么用 / 改法清单

1. **选模板**：从同档位/同角色的原版飞机开始。最慢低空攻击：`#45200` A-10A（500 km/h、FlyingAltitude 26000、MinimalAltitude 5200、physics 56843、Agility 150、MaxG 16）。通用 1000 km/h 打击：`#47193` rfa Tornado IDS（52000/52000/10400、physics 58896）或 `#45796` F-16C Block 50/52（52000/65000/13000、physics 57424）。高速截击：`#46645` MiG-31（57200/78000/15600、physics 58311）。隐身/对地：`#45639` F-117（39000/78000/15600、physics 57249）。完整 279 条索引：JSON `all_instances`。
2. **克隆链**：clone 该单位 `Modules['MouvementHandler']` 的 selector（如 #32303）→ clone 其 Default handler（如 #45200）→ 若改气动，clone `PhysicsConfiguration`（如 #56843）并让新 handler 指它 → 新 handler 指回新 selector → 该 unit 的 `Modules['MouvementHandler']` 改指新 selector。selector 保持 `ControllerName='MouvementHandlerController'`、`Selection=[#34410]`（不要改 #34410）。
3. **改数值**：`Maxspeed = 目标 km/h × 52`；`FlyingAltitude`/`MinimalAltitude` 用 raw 档位（换算见 §4.2；保持 MinimalAltitude < FlyingAltitude；原版默认 ÷5 但有 6 例外）。**改 FlyingAltitude 时同步 unit `Position` 的 `LowAltitudeFlyingAltitude`**（278/279 相等；Position 仅 5 个共享对象，必须 clone）。`UnitMovingType=6`、`ControllerName` 不改。`GunMuzzleSpeed` 一般留 300000。
4. **改气动**：`AgilityRadiusInMeter`、`MaxG`、`MaxDiveAngleInDegree`、`RollStrength`、`MassInTons`、`WingSizeInM2` 等都在 `TAirplanePhysicsConfiguration`（clone 后改）。1:1 只是原版；不要直接改原件。
5. **改暴击表**：clone `#45192` 与涉及的 `TCriticalEffect_*`；同时改 unit `Modules['CriticModule']` 的 selector（#32296）Default 与 handler.CriticalEffectModule 两路。
6. **起落架**：默认 4 个字符串不变。换模型/骨骼必须同时改 `FrontLandingGearMeshNodeName`、`BackLandingGearMeshNodeName`，并确保子外观 IdName 与 `LandingGearSubDepictionName` 一致、`InShowRoom` 条件仍被模型定义；否则军械库显示/实战隐藏会坏（MA-T6）。
7. **验证**：unit.UnitMovingType == handler.UnitMovingType == 6；selector.ControllerName 一致；unit Position 高度 == handler.FlyingAltitude（原版除 JH7 外）；handler.PhysicsConfiguration 指新克隆；CriticalEffectModule 与 unit.CriticModule 两路同指；单位有 AttacheAeroport、Scanner UnitType=4（确保没挂错到直升机/陆上）。
8. **不要**：不要把本类挂到直升机（也 6）或陆上；不要照搬 Land 的 MaxAcceleration / SpeedBonusOnRoad / TempsDemiTour 字段（本类没有）；不要把 unit.VitesseCombat 当速度；不要只 clone handler 不处理 selector/physics 的共享；不要原地改共享的 #45192、#32296、#34410、5 个 Position 对象或任一对原件。

## 10. 坑（精简清单）

- 原版 279 handler/selector/physics 都是 1:1，但**整机克隆会共享**；编辑前 clone handler + selector（+ physics / CE）。不要因 1:1 就原地改。
- `Maxspeed` 与 `unit.VitesseCombat`：279 个单位 VC 全 = 16900（325 km/h），无一等于 handler.Maxspeed；别用 VC 推飞机速度（MA-T1）。
- 高度换算两说：÷74.2857（350–1050 m）vs ÷52（500–1500 m），Toolkit 未直接背书；改高度按 raw 档位，MA-T2 实测前别按米互乘。
- `FlyingAltitude` 与 Position 278/279 相等，唯一 `Unit_JH7_CHI #20693`（handler 65000 / Position #45224 52000）；Position 仅 5 个对象，共享 63/36/77/95/8 个单位，改它要 clone。
- `MinimalAltitude` 非统一 20%：5 个 J35/Draken 为 ÷10（2600），`JH7_CHI` 为 6.25×（10400）；279/279 都 < FlyingAltitude。语义是“不降到此高度以下 / 攻击中断”，别当射程（MA-T3）。
- `PhysicsConfiguration` 是另一类（59 字段）；机动/气动/质量都在那边。279 用配置只有 45 种数值 tuple，5 个孤儿 #114277–#114281 无入边，别当模板。
- `CriticalEffectModule` 全 279 → #45192；279 个单位的 CriticModule（#32296）也 → #45192；改要 clone 并同时改两路；别改 #45192/#32296。
- `GunMuzzleSpeed` 全 300000，疑似机炮枪口/曳光初速，和弹药 FX_vitesse_de_depart 同值但无引用；不是伤害/射程；作用未证（MA-T4）。
- 起落架 4 字符串全同：`InShowRoom` / `Landing Gear` / `Train_Avant` / `Train_Arriere`；`Landing Gear` 是 279 个 TSubDepiction.IdName，`Train_*` 是骨骼硬约束；拼错就不显示/绑定失败；InShowRoom 让起落架只在军械库显示。
- `UnitMovingType=6` 也含 262 架直升机（541=279+262）；按 handler 类 + AttacheAeroport + Scanner UnitType=4 认固定翼，不要按 6。
- 四名字别混：槽键 `MouvementHandler`、controller `MouvementHandlerController`、类 `TMouvementHandlerAirplaneDescriptor`、字段 `CriticalEffectModule`（不是 CriticModule）；字段是 `Maxspeed`（小写 s）。
- filter `#34410` 是共享公共件（全库 3,741 条 Selection 边）；不要原地改；279 个本类 selector 均无 InitStage / _ShortDatabaseName。
- 279 个 handler 无 `_ShortDatabaseName` / `ClassNameForDebug`；只能靠 id/单位认（A-10 #45200、rfa Tornado IDS #47193、F-14 #45645、MiG-31 #46645、F-117 #45639）。
- 值档位化：只有 22 种 (Maxspeed,FlyingAltitude,MinimalAltitude) tuple；不要逐架按真实性能“修正”后再套档。
- 本类没有加速度/减速/转弯/爬升/侧移字段；不要照搬 Land/Heli 的字段。

## 11. 未知 / open questions

1. **高度换算**：`FlyingAltitude`/`MinimalAltitude` raw 到底 ÷52 还是 ÷74.2857？Toolkit 只有通用 converted distance 且自带“不适用于所有字段”警告；ResidentMario ÷52，rd_mod FPV 的 520/7 实测在 Position 高度字段（支持 ÷74.2857 一派）但不是 handler 字段的直接实测。MA-T2。
2. **MinimalAltitude 的精确语义**：AGL 还是绝对海拔？持续下限、对地攻击中止阈值，还是仅防自伤？默认 ÷5 是设计习惯还是巧合？六个例外是刻意/笔误？MA-T3。
3. **FlyingAltitude vs Position**：哪个是权威？JH7_CHI（65000 vs 52000）哪个生效/是否数据错误？改高度是否两边必须同步、或有一边会被运行时覆盖？MA-T2。
4. **GunMuzzleSpeed**：279 全 300000，是同弹药 FX_vitesse_de_depart 的机炮初速/曳光速度、全局倍率还是遗留？为何包括没有 300000 弹药的 45 架也统一写？编辑是否只影响视觉？MA-T4。
5. **VitesseCombat 全 16900**：是占位/被忽略，还是隐藏的速度上限/AI 用值？279 个单位完全同值很可疑。MA-T1。
6. **起落架机制**：TSubDepiction 的声明只有 Anchor/Depiction/IdName（279 个 "Landing Gear" 实际只有 Depiction+IdName），没有 Selector 字段；`InShowRoom` 与 `LandingGearSubDepictionName` 如何被引擎匹配？是硬编码字符串？改名后果未测。MA-T6。
7. **TAirplanePhysicsConfiguration 59 字段**：运行时作用和单位大多按名推断（MassInTons 吨？WingSizeInM2 m²？AgilityRadiusInMeter 米？角度字段 deg？）；`MaxG` 20 占绝大多数、`AirplaneType` 仅 46 个对象有、`*TuningDone` 是编辑状态；只有本档案 MA-T5 的 4 个字段有实验设计，需该类独立档案。
8. **45 种数值 tuple / 5 个孤儿 physics**：为什么 279 配置只有 45 种值？#114277–#114281 从哪来、能否安全当模板？
9. **FlyingAltitude 的游戏效果**：是否影响防空射程/被发现/AI 规避，而不只是视觉高度？未测。
10. **例外**：5 个 J35/Draken（26000/2600）与 JH7_CHI（65000/10400）是刻意还是数据错误？JH7A（65000/13000）与 JH7_Xian（52000/10400）的差异未测。
11. **#113430**（Mirage IIIE2Z_SA）远离 45200–47200 的 id 群，应为后加内容；是否与旧对象在 physics/外观/CE 上有差异未逐个比对。
12. **native 求解**：EXE/RTTI 有 `TMouvementHandlerAirplane` / Descriptor / `TAirplanePhysicsConfiguration`，但无函数级逆向；“说明”为数据 + 文档推断，公式未证。

## 12. 实验规格（全部 not_run；未启动游戏）

| id | 目的 / 做法（摘要） | 判据（详 JSON） |
|---|---|---|
| **MA-T1** `maxspeed-vs-vitessecombat` | clone A-10 #20557 的 selector #32303 + handler #45200；A 只改 Maxspeed 26000→52000；B 再加 VC 16900→52000；C 只改 VC→52000；D 原样。看卡面与直线用时。 | A 更快→Maxspeed 驱动；A 卡 500 而 B 到 1000→VC 是上限；C 变→VC 参与；都不变→VC 是占位/仅 AI。 |
| **MA-T2** `flying-altitude-position-and-scale` | 复制 A-10 全链：A 只改 handler.FlyingAltitude 26000→78000；B 只改 clone 的 Position LowAltitudeFlyingAltitude→78000；C 两者；D 原样。另用天然不一致的 JH7_CHI（65000 vs 52000）观察实际高度。 | 哪边改会变实际高度→权威字段；JH7 实际高度定夺；量测 26000 档对应 350m 还是 500m 可判高度换算。 |
| **MA-T3** `minimal-altitude-floor` | 复制 A-10 handler #45200：A MinimalAltitude 5200→13000；B →2600；C →39000（> FlyingAltitude）；D 原样。对地攻击/飞越山地，记录最低高度、是否中止俯冲、是否自伤。 | A 更高处中止→攻击下限；B 可更低→最低飞行下限；C 被夹紧/异常→有校验；也看与 Position 的关系。 |
| **MA-T4** `gunmuzzle-speed-and-ammo-fx` | A-10 的 handler #45200：GunMuzzleSpeed 300000→0 / 150000 / 600000；用 GAU-8 点射，录屏量测曳光到达时间/弹道下坠；可对照改弹药 91318 的 FX_vitesse_de_depart。 | 改变弹迹/命中时刻→是机炮初速；全无变化→遗留/仅视觉或由弹药 FX 控制；报错→范围受限。 |
| **MA-T5** `physicsconfiguration-tuning` | clone A-10 handler #45200 + physics #56843：A AgilityRadiusInMeter 150→600；B MaxG 16→9；C RollStrength 1.5→0.3；D MassInTons 10→20；E 原样。测盘旋半径/滚转/掉速。 | 各自生效→对应字段被 native 读取；“只编辑期参数”的假设要靠不生效来识别。 |
| **MA-T6** `landing-gear-strings` | 克隆 A-10 全链（含 TSubDepiction #77137）：A 改 InShowRoom→InFlight；B 改 Landing Gear→Landing Gear X；C 改 Train_Avant→NoSuchBone；D 原样。看军械库与实战起落架显示/绑定/报错。 | A 影响显示 → 是条件名；B 不显示 → 按 IdName 匹配；C 动画丢失/绑定异常 → 骨骼硬约束。 |
| **MA-T7** `critical-effect-dual-path` | clone A-10：A 只把 handler.CriticalEffectModule 改到 CE'（clone #45192，尾后 AddDamages 2→10 或 EvacuateAirplane 改可区分）；B 只改 unit CriticModule #32296→同一 CE'；C 两者；D 原样。尾后攻击看撤离/加伤。 | A 出新效果→handler 路被读；B 出新效果→unit CriticModule 路被读；都出→两路；都不出→另因。 |

## 13. 来源（本轮查过）

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → 本类（279/12/填充）；`docs/modules/04-move-sense.md` §TMouvementHandlerAirplaneDescriptor；`docs/modules/00-overview.md` §1/§3（含“高度 52000=700m”旧口径）。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.2/§3.3（MouvementHandler 槽、AttacheAeroport=279）；`docs/NDF_DATA_GRAMMAR.md` §4.2–4.4（MapList/selector/Selection、UnitMovingType=6 共 541）；`docs/UNIT_SCHEMA.md`（279/12）。
- 深档：[TModuleSelector.md](TModuleSelector.md)（selector/filter #34410、ControllerName 一致性）、[TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md)（#45192、两条入边、CM-T1）、[TMouvementHandlerHelicopterDescriptor.md](TMouvementHandlerHelicopterDescriptor.md)（同为 6 的姊妹类；共享/换算/1:1 差异）。
- Toolkit：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md`（速度 ÷52、距离 ÷74.2857）；`.../movement-sensors.md` §Aircraft and helicopters（未列本类字段）；GitHub https://github.com/BlackTeaRemos/WGRD-Mod-Toolkit 。
- rd_mod：`archive/research/rd_mod-src/model.md:12`、`AGENTS.md:7`、`development/docs/DATA_MODEL.md:216,273`、`development/docs/DATALINK.md:11,57`、`development/docs/AWACS.md:39`、`AIRBORNE_EW.md:21`、`fpv.md:475`、`development/tools/runtime/fpv/build_data.py:224-225`、`development/mod/model_sources/ztz99a_chi/source/units/XJU9_KJ2000_CHI.unit.wsd:1322-1385` / `XJU9_J20_CHI.unit.wsd:1372-1435`。
- 旧档/旧字段：`archive/shelved/docs/FIELD_GLOSSARY.md`；`archive/shelved/reverse_engineering/re_rtti.txt:8808-8815,8339-8340`；`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe` 只读字符串扫描（未改）。
- 网络：https://github.com/ResidentMario/wargame-data （README 的数据字典 + notebooks/01,02,05）；https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets ；https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary （后继 AltitudeMin 语义）。

完整结构化证据（18 条）、279 条 handler↔unit↔selector↔physics 索引、16 个 sample 全值（含 A-10 的 53 个 physics 全值）在 [JSON](../../../data/modules/deep/TMouvementHandlerAirplaneDescriptor.json)。
