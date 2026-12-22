# TActionDescriptorLaunchEffetOnSousMobile · 挂点触发特效描述符（深度档案）

| 项 | 值 |
|---|---|
| 类名 | `TActionDescriptorLaunchEffetOnSousMobile`（挂点触发特效描述符；class_id **200**） |
| 规模 | **477** 个实例；**4** 个声明属性；无未声明属性 |
| 声明属性 | `EffetToLaunch`、`SousMobile`、`LocalVariables`、`MaxDuration` |
| 状态 | `needs_test`（静态深度完成；8 条实验规格 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（结构 / 引用 / 计数 / SousMobile↔模型骨骼的对应）；运行时语义=推测/待实测，逐条标注 |
| 档案 JSON | [TActionDescriptorLaunchEffetOnSousMobile.json](../../../data/modules/deep/TActionDescriptorLaunchEffetOnSousMobile.json) |
| 数据口径 | [data/ndf/everything.ndfbin](../../../data/ndf/everything.ndfbin) 126,019 对象 / 375 类，2026-12-21 用 `core/ndf.py` + `core/ndf_explore.Model` 只读重算 |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-launchfx` · 2026-12-21 |

## 0. 一句话

**一条 Sequencing 动作描述符：在模型 Skeleton 的某个节点（`SousMobile`）上，启动 `EffetToLaunch` 指向的特效/动作；可带一组 `TPinnableValue` 局部变量给参数用，以及一个 3.0 秒的 `MaxDuration`。** 它是 `TDepictionTemplate.Actions`/happening 动作树里「事件 → 具体模型挂点」的最后一跳；自己不存伤害、射速或粒子参数。

## 1. 它是什么 / 引擎何时用它

- RTTI（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L9263–9264）：
  `TActionDescriptorLaunchEffetOnSousMobile@Sequencing@Eugen` + 运行时的
  `TActionInstanceLaunchEffectOnSousMobile@Sequencing@Eugen`（实例名把 Effet 拼作 Effect）。
  属于 Eugen 的 Sequencing 动作描述符体系，不是数值/武器模块。
- 它只做三件事：① 把 `EffetToLaunch`（→ `TActionCall` 或 `TSimultaneousAction`）这个「动作」拿到手；
  ② 用 `SousMobile` 找模型骨骼节点（世界变换）；③ 带上 `LocalVariables` / `MaxDuration` 启动它。
  Action 的 TRAN 名、`NamedParams`（parPower、parShotCount…）都在 `EffetToLaunch` 的目标对象里。
- **何时走它**：单位 `TDepictionTemplate.Actions` 用键（如 `['weapon_effet_tag1','tir','1']`）选到
  happening 子树后：武器开火 = `TCompositeHappening` → `TSequencingActionHappening` 或 `TFiringHappening`
  → **本类** → `TActionCall`；受损烟、履带尘、尾焰等非武器事件也可以直接 `TSequencingActionHappening`
  → 本类。何时选哪个 Actions 键不在本类（看 `TMountedWeaponDescriptor.EffectTag` /
`TirContinu` / `TDepictionTemplate` 与 happening 类）。
- **同一类也用于地图 effect map**（不在 477 计数内）：[docs/SCRIPTING.md](../../SCRIPTING.md) §2.1 的
  `campdyn_debug/ndfscripting.ndfbin` 示例 `#51 TSequencingActionHappening → #63
  TActionDescriptorLaunchEffetOnSousMobile`（LocalVariables 7、MaxDuration 3.0、
  `SousMobile 'Fx_tourelle1_tir_01'`、EffetToLaunch → TActionCall、Action `VFX_Bank`）。
  它是一套通用的“sequencing descriptor”，单位外观只是最大宗的使用场景。

### 1.1 一图看懂（T-34 主炮 tag1）

```text
Unit_T34_85M #19914
└─ Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #28611
   └─ Depiction → TTimelyReceiverFactoryCarrier #41578
      └─ DepictionTemplate #53658
         └─ Actions["weapon_effet_tag1","tir","1"] → TCompositeHappening #59858
            ├─ [0] TSequencingActionHappening #81182
            │        └─ ActionDescriptor → TActionDescriptorLaunchEffetOnSousMobile #94119
            │             SousMobile  = "Fx_tourelle1_tir_01"
            │             MaxDuration = 3.0
            │             LocalVariables = 9 × TPinnableValue (#102817…#102825)
            │             EffetToLaunch → TActionCall #102835
            │                Action      = TRAN[166] FX_Dest01_Batiment_Base_33_100_Call
            │                NamedParams = 13 项
            └─ [1] TSoundHappening #81412 → SoundDesc #94350 / SoundDescLR #94351
```

模型侧（[archive/model3d/t34_85/model.json](../../../archive/model3d/t34_85/model.json)）对应：

```text
chassis(0) → tourelle_01(12) → axe_canon_01(13) → canon_01(14) → fx_tourelle1_tir_01(15)
T-34 的 46 根骨里共 7 个 fx 骨：fx_tourelle1_tir_01, fx_tourelle2_tir_01,
fx_fumee_chenille_d1/g1, fx_stress_01/02/03（fx_stress_03 没被本模板的 10 个描述符用）
```

## 2. 四个声明属性全表

> 477/477 有 `EffetToLaunch`、`SousMobile`；383/477 有 `LocalVariables`；358/477 有 `MaxDuration`。
> 字段组合只有 3 种：**4 字段 358**（= 13 参数 + 9 变量 + MaxDuration 3.0 的“开火组”）、
> **2 字段 94**（只有 EffetToLaunch+SousMobile）、**3 字段 25**（+LocalVariables）。0 个单边/未声明。

| # | 属性 | 类型 | 填充 | 一句话 | 典型 |
|---:|---|---|---:|---|---|
| 1 | **EffetToLaunch** | ObjectReference → `TActionCall` / `TSimultaneousAction` | 477 | 要启动的动作对象 | TActionCall 457（236 个不同对象）/ TSimultaneousAction 20（只有 #94126/#94127）|
| 2 | **SousMobile** | TableString | 477 | 模型骨骼/挂点节点名 | 83 个不同值；`Fx_tourelle1_tir_01` 120 次居首 |
| 3 | **LocalVariables** | List\<ObjectReference→`TPinnableValue`\> | 383 | 给 NamedParams 的局部变量声明 | 9 项 358、1 项 21、2 项 2、6 项 2；共 3,259 条→74 个 PV |
| 4 | **MaxDuration** | Float32 | 358 | 最长持续时间（rd_mod 笔记：特效生命周期）| **3.0 × 358**（唯一值）；119 个未写 |

按父 happening 类拆分：

| 父类 / 字段 | TSequencingActionHappening | TFiringHappening | TSimultaneousAction.Actions | 合计 |
|---|---:|---:|---:|---:|
| 4 字段（9 变量 + MaxDuration 3.0，EffetToLaunch→TActionCall） | 197 | **161** | 0 | 358 |
| 3 字段（有 LocalVariables，无 MaxDuration） | 25 | 0 | 0 | 25 |
| 2 字段（无 LocalVariables、无 MaxDuration） | 78 | 0 | **16** | 94 |
| **合计** | **300** | **161** | **16** | **477** |

- 全库 **161 个 `TFiringHappening` 全部**把 `ActionDescriptor` 指向本类，且全是 4 字段的炮口/枪口开火组。
- 300 个 TSequencing 绑定里 20 个是 `EffetToLaunch → TSimultaneousAction` 的 stress 描述符（见 §3.3）。
- 16 个被 `TSimultaneousAction.Actions` 引用的本类对象**全部是 2 字段**（只有 EffetToLaunch+SousMobile），
  它们自己不带变量；16 = 8 个顶层 TSimultaneousAction × 2 个子描述符。

### 2.1 EffetToLaunch（→ 动作对象；不是数值）

**目标类/数量（477 条边）**

| 目标类 | 边数 | 不同对象 | 说明 |
|---|---:|---:|---|
| `TActionCall` | 457 | 236 | 典型。最高共享 #103423 26 条、#103479 16、#103445 15、#104752 13、#103449 12、#105849 12；171 个只被 1 个描述符用 |
| `TSimultaneousAction` | 20 | 2（#94126、#94127）| 各 10 个描述符；二者 `Actions` **都只有 1 个** TActionCall：#102847 `FX_Batiment_Base_Dest_leger_Call` / #102848 `FX_Batiment_Base_Dest_Medium_Call` |
| 其它 / 空 | 0 | 0 | 无 |

**沿 EffetToLaunch 走到叶 TActionCall 后的 Action(TRAN)，按描述符计（477 条、33 种）**：
`FX_Prod_Batiment_Base_Smoke_100_Call` 117、`FX_Capture_Batiment_Base_Gyro_Call` 63、
`SFX_Tir_CanonAP_3_Instant_02_LR` 60、`FX_Dest01_Batiment_Base_66_100_Call` 50、
`FX_Prod_Batiment_Base_Gyro_Call` 36、`FX_Dest01_Batiment_Base_33_100_Call` 34、
`FX_Dest01_Batiment_Base_00_100_Call` 26、`FX_Tir_ObusAP` 13、`FX_Batiment_Base_Dest_leger_Call` 10、
`FX_Batiment_Base_Dest_Medium_Call` 10、`SFX_Tir_CanonAP_3_Instant_04_LR` 8、`FX_Tir_flammes` 5、
`FX_Tir_Rocket_ATACMS` 5、`FX_Capture_Batiment_Base_Circle_Call` 4、`FX_Tir_Rocket_MLRS` 4、
`SFX_Tir_CanonAP_4_Instant_01/02` 各 3、`FX_Tir_Rocket_Snakeye` 3、`FX_Tir_Rocket_FAB1000` 3，
`FX_Tir_Rocket_S5` 2、`SFX_Tir_CanonAP_3_Instant_01_LR` 2、`SFX_Tir_CanonAP_5_Instant_03_LR` 2、
`FX_Batiment_Base_Dest_Lourd_Call` 2、`FX_Prod_Batiment_Base_Smoke_66_Call` 2、`FX_Binder_Fire` 2，
其余 8 种各 1（含 3 个非 FX 名，见下）。

**一个容易误解的点**：`TActionCall.Action` 并不全是 `FX_*` 特效库名。本类的目标里就有：
`#94125 Action=Value`（对应 T-34 `Fx_Cadavre_Fire`）、`#94193 Action=PointCloudProviderPrincipal`
（`Fx_Eau` 的 #81248）、`#94194 Action=LevelBuildSymbolDatabaseProxy`（`Fx_Eau` 的 #81249）。
全库 329 个 TActionCall 的 84 个 Action 里还有字体、相机、材质等名字——TActionCall 是通用动作调用器。
不要把 `FX_` 前缀当合法性判断。

**目标 TActionCall 的参数签名（按描述符）**：

| 签名 | 描述符数 | 例子 |
|---|---:|---|
| 13 个标准 key：parPower, parShotOnGround, parDestination, parTirPhysic, parTirTendu, parFluidFriction, parInitialSpeed, parFlyDuration, parShotCount, parWaitBetweenShot, parInitialShotDelay, parImpactOnGround, parTerrain | 358 | #94119→#102835 |
| parPaleCount + parPaleLength（常量 int） | 60 | 直升机 Bloc_Moteur 族，#89826→#100166 |
| 无 NamedParams | 22 | #100751→#100784；#94149→#102863 |
| parScale（→ PV） | 20 | 20 个 stress → SA #94126/#94127 里的 TActionCall |
| parPower（常量 float） | 10 | FX_Fumee_Missile 族 #112326… |
| parVehicleWidth + parVehicleLength | 4 | #81248/#81249/#99984/#99985 |
| parIntensite, parTaille, parInitialSpeed, parColor, parTimeBetweenFlare, parSweepAngle | 2 | fx_leurre #89562/#91901 |
| parScaleFactor（→ PV parScale） | 1 | #81187（Fx_Cadavre_Fire） |

### 2.2 SousMobile（模型骨骼名；83 个值）

**Top 10**：`Fx_tourelle1_tir_01` 120、`Bloc_Moteur_2` 32、`Fx_tourelle1_tir_02` 29、
`Bloc_Moteur_1` 28、`Fx_tourelle2_tir_01` 24、`Fx_Tir_02` 20、`Fx_tourelle3_tir_01` 13、
`Fx_tourelle1_tir_03` 11、`Fx_tourelle1_tir_04` 11、`Fx_Tir_01` 11。

**全 83 值按族**（值后的 ×N = 描述符数）：

| 族 | 描述符数 | 不同值 | 全部取值（次数） |
|---|---:|---:|---|
| 炮口 `Fx_tourelleN_tir_NN` | 323 | 51 | `Fx_tourelle1_tir_01`×120, `Fx_tourelle1_tir_02`×29, `Fx_tourelle2_tir_01`×24, `Fx_tourelle3_tir_01`×13, `Fx_tourelle1_tir_03`×11, `Fx_tourelle1_tir_04`×11, `Fx_tourelle5_tir_01`×10, `Fx_tourelle6_tir_01`×8, `Fx_tourelle4_tir_01`×7, `Fx_tourelle2_tir_02`×6, `Fx_tourelle1_tir_05`×5, `Fx_tourelle1_tir_06`×5, `Fx_tourelle1_tir_07`×5, `Fx_tourelle1_tir_08`×5, `Fx_tourelle3_tir_02`×5, `Fx_tourelle7_tir_01`×5, `Fx_tourelle1_tir_09`×4, `Fx_tourelle1_tir_10`×4, `Fx_tourelle1_tir_11`×3, `Fx_tourelle1_tir_12`×3, `Fx_tourelle10_tir_01`×2, `Fx_tourelle2_tir_03`×2, `Fx_tourelle2_tir_04`×2, `Fx_tourelle2_tir_05`×2, `Fx_tourelle2_tir_06`×2, `Fx_tourelle2_tir_07`×2, `Fx_tourelle2_tir_08`×2, `Fx_tourelle8_tir_01`×2, `Fx_tourelle9_tir_01`×2, `Fx_tourelle11_tir_01`×1, `Fx_tourelle12_tir_01`×1, `Fx_tourelle13_tir_01`×1, `Fx_tourelle14_tir_01`×1, `Fx_tourelle1_tir_13`×1, `Fx_tourelle1_tir_14`×1, `Fx_tourelle1_tir_15`×1, `Fx_tourelle1_tir_16`×1, `Fx_tourelle1_tir_17`×1, `Fx_tourelle1_tir_18`×1, `Fx_tourelle1_tir_19`×1, `Fx_tourelle1_tir_20`×1, `Fx_tourelle1_tir_21`×1, `Fx_tourelle1_tir_22`×1, `Fx_tourelle1_tir_23`×1, `Fx_tourelle1_tir_24`×1, `Fx_tourelle2_tir_09`×1, `Fx_tourelle2_tir_10`×1, `Fx_tourelle2_tir_11`×1, `Fx_tourelle2_tir_12`×1, `Fx_tourelle3_tir_03`×1, `Fx_tourelle3_tir_04`×1 |
| 受损烟 `Fx_Stress_NN` | 21 | 11 | `Fx_Stress_01`×2 … `Fx_Stress_10`×2, `FX_Stress_01`×1 |
| 直升机 `Bloc_Moteur_*` | 60 | 2 | `Bloc_Moteur_2`×32, `Bloc_Moteur_1`×28 |
| 枪械 `Fx_Tir_0x` | 31 | 2 | `Fx_Tir_02`×20, `Fx_Tir_01`×11 |
| 喷气 `FX_Reacteur*` | 14 | 3 | `FX_Reacteur_1`×5, `FX_Reacteur_2`×5, `FX_Reacteur`×4 |
| 导弹烟 `FX_Fumee_Missile` | 10 | 1 | `FX_Fumee_Missile`×10 |
| 步兵骨骼 `Bip01 L Hand` | 4 | 1 | `Bip01 L Hand`×4 |
| 水面 `Fx_Eau` | 3 | 1 | `Fx_Eau`×3 |
| 干扰弹 `fx_leurre*` | 2 | 2 | `fx_leurre`×1, `fx_leurre_1`×1 |
| 热浪 `FX_Chaleur_*` | 2 | 2 | `FX_Chaleur_01`×1, `FX_Chaleur_02`×1 |
| 涡流 `FX_Vortex_*` | 2 | 2 | `FX_Vortex_D`×1, `FX_Vortex_G`×1 |
| 轮烟 `FX_Fumee_Roue_*` | 2 | 2 | `FX_Fumee_Roue_D1`×1, `FX_Fumee_Roue_G1`×1 |
| 履带烟 `FX_Fumee_Chenille_*` | 2 | 2 | `FX_Fumee_Chenille_D1`×1, `FX_Fumee_Chenille_G1`×1 |
| 船体 `Chassis` | 1 | 1 | `Chassis`×1 |

> 族是按字符串模式**归纳**的（不是数据字段）；合计 477/83。
> 唯一的“仅大小写不同”碰撞组：`FX_Stress_01`×1 与 `Fx_Stress_01`×2。

#### “SousMobile 是不是模型挂点名？”——数据证据（强）

- [archive/model3d/t34_85/model.json](../../../archive/model3d/t34_85/model.json)（rig.json 同）的
  46 根 `bones_list` 含 7 个 fx 骨：`fx_stress_01`、`fx_stress_02`、`fx_stress_03`、
  `fx_tourelle1_tir_01`、`fx_tourelle2_tir_01`、`fx_fumee_chenille_d1`、`fx_fumee_chenille_g1`。
- T-34 模板 `#53658` 可达的 **10 个**本类实例用了 **7 种写法**；大小写归一后 **7/7 命中 6 个骨骼**
  （`FX_Stress_01` 与 `Fx_Stress_01` 都指向同一个 `fx_stress_01`）：

| 本类实例 | 所在 action 键 | SousMobile | 对应模型骨（父） | MaxDuration / LV |
|---:|---|---|---|---|
| #94119 | weapon_effet_tag1,tir,1 | Fx_tourelle1_tir_01 | fx_tourelle1_tir_01（canon_01→axe_canon_01→tourelle_01）| 3.0 / 9 |
| #94674 | weapon_effet_tag2,tir,1 | Fx_tourelle1_tir_01 | 同上 | 3.0 / 9 |
| #94121 | weapon_effet_tag3,tir_c,1 | Fx_tourelle2_tir_01 | fx_tourelle2_tir_01（canon_02→axe_canon_02→tourelle_02）| 3.0 / 9 |
| #81187 | Fx_Cadavre_Fire | **FX**_Stress_01 | fx_stress_01（tourelle_01）| 无 / 1（parScale）|
| #81189 | Stress_1,fumee_bateau | **Fx**_Stress_01 | fx_stress_01（tourelle_01）| 无 / 1（parScale）|
| #81190 | Stress_1,fumee_noire | Fx_Stress_01 | 同上 | 无 / 1 |
| #81191 | Stress_2,fumee_bateau | Fx_Stress_02 | fx_stress_02（chassis）| 无 / 1 |
| #81192 | Stress_2,fumee_noire | Fx_Stress_02 | 同上 | 无 / 1 |
| #94149 | fx_deplacement | FX_Fumee_Chenille_G1 | fx_fumee_chenille_g1（chenille_gauche_01）| 无 / 0 |
| #94150 | fx_deplacement | FX_Fumee_Chenille_D1 | fx_fumee_chenille_d1（chenille_droite_01）| 无 / 0 |

  其中 `Fx_tourelle1_tir_01` 的 parent 索引链（[T34_BONE_HIERARCHY.md](../../../archive/releases/release_v3/docs/model/T34_BONE_HIERARCHY.md)）：
  15←14 `canon_01` ←13 `axe_canon_01` ←12 `tourelle_01`。炮口在炮管节点下，所以继承炮塔水平转动、俯仰和炮管位移。
- 同一模板同时用 `FX_Stress_01`（#81187）与 `Fx_Stress_01`（#81189/#81190），
  而模型只列出**一个小写** `fx_stress_01` → 很可能是**大小写不敏感**匹配（若模型侧没有大小写规范化）。
  未实机；见 Open Questions。
- 其它族的名字也对着模型命名体系：`Bip01 L Hand` 是 3DS Max Biped 骨（
  [SKELETON_SKINNING.md](../../../archive/releases/release_v3/docs/model/SKELETON_SKINNING.md) L679–686 的
  `bip01 l hand`）；T-72 骨架多一个 `fx_eau`（同文 L771）；炮口骨命名 `fx_tourelleX_tir_XX` 有
  [MODELING_GUIDE.md](../../../archive/releases/release_v3/docs/model/MODELING_GUIDE.md) 的 3,341 模型统计。
- rd_mod 的建模笔记 [tank_model_creation.md](../../../archive/research/rd_mod-src/tank_model_creation.md)
  L59–74 直接写：「weapon_effet_tag* 触发射击事件，**通过 SousMobile 引用炮口节点**」；并把
  `Fx_Tourelle1_Tir_01` 挂在 `Canon_01` 下使炮口继承炮塔/俯仰/炮管的位移。

### 2.3 LocalVariables（TPinnableValue 列表）

**清单**：383/477 有值 → 长度 **9:358、1:21、2:2、6:2**；合计 3,259 条引用、**74 个不同
TPinnableValue**（全库 114 个中的 65%）、**17 个不同 `_ShortDatabaseName`**。**共被引用 3,259 次**。

**四种长度**

| 长度 | 数量 | 内容 | 目标 |
|---:|---:|---|---|
| 9 | 358 | 固定 9 名（下表）| 13 参数开火 call；全部带 MaxDuration 3.0；197 TSequencing + 161 TFiring |
| 1 | 21 | `parScale` #94124（float，初值 TConstantInteger 1）| 20 个 stress 描述符 + #81187（Fx_Cadavre_Fire 用 parScaleFactor 键）|
| 2 | 2 | `parVehicleWidth` #94191、`parVehicleLength` #94192 | #81248/#81249（Fx_Eau）|
| 6 | 2 | fx_leurre：parIntensite #99986、parTaille #99987、parInitialSpeed #99988(float3)、parColor #99989(float3)、parTimeBetweenFlare #99990(0.5)、parSweepAngle #99991 | #89562/#91901（fx_leurre/fx_leurre_1）|

**9 项组（358 个描述符，名字组合全库唯一）**：

| `_ShortDatabaseName` | 共享对象 | 初值 | 引用数 |
|---|---:|---|---:|
| parShotOnGround | #102817 | TConstantBool True | 358 |
| parDestination | #102818 | **无**（运行时填）| 358 |
| parTravelDuration | #102819 | **无**（运行时填）| 358 |
| parShotCount | 3 个对象 | 1.0×190 / **TConstantInteger #160(空=0)**×161 / 5.0×7 | 358 |
| parWaitBetweenShot | 43 个对象 | 0.6×48、0.2×44、0.1667×35、0.1×26、0.4×26、0.05×24、2.0×19、1.0×17 … | 358 |
| parInitialShotDelay | #102822 | **TConstantInteger #160(空=0)**，ExpectedType 却写 float | 358 |
| parImpactOnGround | #102823 | TConstantBool True | 358 |
| parInitialSpeed | 14 个对象 | 180000×164、55000×96、140000×32、300000×18、40000×15、12000×7、43000×6、15000×6、36000×4、22000×4、2750×4、250×1、100000×1、TIntrinsicCall×2 | 358 |
| parTerrain | #102825 | TConstantInteger 1 | 358 |

- 6 个共享单例（parShotOnGround / parDestination / parTravelDuration / parInitialShotDelay /
  parImpactOnGround / parTerrain）**各被 358 个描述符引用** → 是同一批对象，不是 358 份。
- 74 个 PV 的 `ExpectedType`：float 68、float3 3、bool 2、int 1。
- 其余初值对象：TConstantFloat 59、TConstantInteger 9、TIntrinsicCall_NParam 2、TConstantBool 2、无初值 2（按 74 个 PV 对象统计）。

**绑定关系（全量复算）**：477 个描述符沿 EffetToLaunch 走到叶 TActionCall（经 SA 的算 SA 内 TActionCall），
共 **4,823 个 NamedParams 项** = **3,261 个 TPinnableValue 引用** + **1,562 个直接常量**
（TConstantFloat 726、TConstantBool 716、TConstantInteger 120）。

- 3,257 个 PV 引用可直接在**该描述符自己的 LocalVariables** 找到；另 **4 个**（#99984/#99985 的
  parVehicleWidth/Length）指向**父** TSimultaneousAction #89561 的 LocalVariables (#94191/#94192)。
  加上父作用域后，**0 条解析失败**。
- **名字错位只有两类**：`parFlyDuration → parTravelDuration` **358 次**、`parScaleFactor → parScale` **1 次**。
  → `NamedParams` 的 key 与变量名解耦；值直接是 TPinnableValue 的 ObjectReference，不是按名查表。
- **只声明没用到的变量**：`parColor`，#89562/#91901 各 1（唯一 2 条）。
- 20 个 `parPower`、`parTirPhysic`、`parTirTendu`、`parFluidFriction` 等在 358 个 13 参数 call 里是
  直接常量（不占 LocalVariables）：例如 parPower 分布 2.0×179、4.0×58、3.0×57、5.0×53、1.0×21；
  parTirPhysic True 340 / 空 18；parTirTendu True 236 / 空 122；parFluidFriction 0.01×340 / 空 13 / 0.001×5。
- **作用域双向**：① descriptor #81189 的 LocalVariables [parScale] 被它的 EffetToLaunch
  TSimultaneousAction #94126 里的 TActionCall #102847 用（向下）；② TSimultaneousAction #89561 的
  LocalVariables (#94191/#94192) 被它的子描述符 #99984/#99985 里的 TActionCall #106159/#106160 用
  （向上）。所以变量引用是对象图直连，并不受“本对象 LocalVariables 列表”边界限制。

**变量初始值不是严格类型**：#102822 (parInitialShotDelay)、#102840 (parShotCount 的 161 个)、#94124
(parScale) 都是 `ExpectedType=float` 却指向 `TConstantInteger`（#160 空对象=0 / 1）。原版如此；
`TConstantInteger #160` 没有属性（0 属性）——rd_mod [missile.md](../../../archive/research/rd_mod-src/missile.md)
L582 写它是「缺省 float 零」。

### 2.4 MaxDuration

- 358/477 有值（75.1%），**全部恰为 3.0**。有值的 358 个 == LocalVariables 长度 9 的 358 个 ==
  “13 参数 / 9 变量 / 3.0”的开火组：323 炮口 + 31 枪械 Fx_Tir + 4 Bip01 L Hand；按父类 197 TSequencing + 161 TFiring。
- 全部 119 个非开火族（Fx_Stress 21、Bloc_Moteur 60、FX_Reacteur 14、FX_Fumee_Missile 10、Fx_Eau 3、
  fx_leurre 2、FX_Chaleur 2、FX_Vortex 2、FX_Fumee_Roue 2、FX_Fumee_Chenille 2、Chassis 1）**无此字段**。
- rd_mod 笔记把 `MaxDuration=3` 解释为「**特效生命周期**，不是 3 秒发射前摇」——即预期它是秒；
  但 exe 行为未直接验证。
- **容易混**：`TActionCall` 也有 `MaxDuration`（8/329 个有值，也全 3.0，8 个全是 TSequencing 的 FX）。
  两者是不同对象的同名字段，改一个不会影响另一个。

## 3. 引用拓扑与共享

### 3.1 直接入边 = 477 条，且 477/477 恰 1 条

| 来源类.字段 | 条数 | 说明 |
|---|---:|---|
| TSequencingActionHappening.ActionDescriptor | **300** | 其中 20 个是 → TSimultaneousAction 的 stress 描述符 |
| TFiringHappening.ActionDescriptor | **161** | 全库 161 个 TFiringHappening 无一例外 |
| TSimultaneousAction.Actions[] | **16** | 8 个 TSimultaneousAction × 2 个子描述符（都是 2 字段）|
| 其它 | 0 | 无别的类引用，无多引、无漏引 |

### 3.2 模板层可达性（最能体现共享）

- 以 5,175 个 `TDepictionTemplate.Actions` 为根沿 happening 树递归：**2,996 个模板**可达至少一个本类；
  **464/477 个本类实例**可从模板到达；**13 个不能**。
- 每个实例可达的模板数分布：1 个 152、2–5 个 146、6–20 个 89、21–100 个 50、101–500 个 18、>500 个 9。
  也就是 152 个实例“看似独占”，但 246 个被 >20 个模板共享。
- 最共享的描述符（可达模板数）：

| 描述符 | SousMobile | 可达模板数 |
|---:|---|---:|
| #81187 / #81189 / #81190 / #81191 / #81192 | FX_Stress_01 / Fx_Stress_01/02 | **各 1,833** |
| #94149 / #94150 | FX_Fumee_Chenille_G1/D1 | 各 776 |
| #108711 | Fx_Tir_01 | 739 |
| #108714 | Bip01 L Hand | 725 |
| #94129 / #94128 | FX_Fumee_Roue_D1 / G1 | 各 483 |
| #81248 / #81249 | Fx_Eau | 各 404 |
| #89562 | fx_leurre | 300 |
| #91313 / #91314 | FX_Vortex_G / D | 各 281 |
| #94121 | Fx_tourelle2_tir_01 | 249 |
| #94406 | Fx_tourelle1_tir_01 | 180 |
| #94215 / #94407 | Fx_tourelle2_tir_01 / Fx_tourelle1_tir_01 | 各 159 |

- T-34 的 **#94119 被 134 个模板（134 个 ApparenceModel 单位）可达**；#94121 249 个。
- **13 个孤儿**：`#113317、#113323、#113329、#113333、#113337、#113342、#113347、#113351、
  #113354、#113358、#113362、#113366、#113370` 只在无父的 `TCompositeHappening` 根里
  （#113315/#113321/#113327/#113331/#113335/#113340/#113345/#113348/#113352/#113356/#113360/#113364/#113368）。
  这些根 top=True 却无任何入引用 → 无模板可达，别当有效例子。它们都是本类 + 一个 Sound 的 compose
  （SousMobile 分别是 Fx_Tir_02 ×6、Bip01 L Hand ×2、Fx_Tir_01 ×5）。

### 3.3 20 vs 16：别把“指向 SA 的 20 个”与“被 SA 指向的 16 个”搞混

- **20 个描述符 → EffetToLaunch → TSimultaneousAction**：是 20 个 stress 描述符
  （SousMobile `Fx_Stress_01..10` 各 2 个，1 个 parScale 变量，无 MaxDuration），它们自己被
  TSequencing 引用（不是被 SA 引用）。10 个指向 #94126（leger）、10 个指向 #94127（medium）。
- **16 个描述符被 TSimultaneousAction.Actions 引用**：是 8 个顶层 SA（#81193、#81221、#89561、
  #91315、#91391、#91537、#91866、#91900）的各 2 个子描述符。它们是 2 字段（只有 EffetToLaunch+SousMobile），
  EffetToLaunch 都是 TActionCall。代表族：Fx_Fumee_Roue（#94128/#94129）、Fx_Fumee_Chenille
  （#94149/#94150）、Fx_Eau+Chassis（#99984/#99985）、FX_Reacteur（#100751/#100752 等 5 对）。
- 两组对象**完全不相交**；所以“EffetToLaunch→SA 20 条”和“入边来自 SA.Actions 16 条”可以同时成立。

## 4. 典型实例

### 4.1 T-34：模板 #53658 可达 10 个本类实例

| action 键 | 父 happening → 本类 | SousMobile | MaxDuration | LV | EffetToLaunch → 叶 Action |
|---|---|---|---:|---:|---|
| weapon_effet_tag1,tir,1 | #81182 → **#94119** | Fx_tourelle1_tir_01 | 3.0 | 9 | #102835 → FX_Dest01_Batiment_Base_33_100_Call |
| weapon_effet_tag2,tir,1 | #81760 → **#94674** | Fx_tourelle1_tir_01 | 3.0 | 9 | #103352 → FX_Prod_Batiment_Base_Gyro_Call |
| weapon_effet_tag3,tir_c,1 | #81184 (Firing) → **#94121** | Fx_tourelle2_tir_01 | 3.0 | 9 | #102842 → FX_Dest01_Batiment_Base_66_100_Call |
| Fx_Cadavre_Fire | #59004 → **#81187** | FX_Stress_01 | — | 1 | #94125 → Action **Value**（NamedParams: parScaleFactor→parScale）|
| Stress_1,fumee_bateau | #59006 → **#81189** | Fx_Stress_01 | — | 1 | #94126(SA) → #102847 FX_Batiment_Base_Dest_leger_Call |
| Stress_1,fumee_noire | #59007 → **#81190** | Fx_Stress_01 | — | 1 | #94127(SA) → #102848 FX_Batiment_Base_Dest_Medium_Call |
| Stress_2,fumee_bateau | #59008 → **#81191** | Fx_Stress_02 | — | 1 | #94126(SA) → #102847 |
| Stress_2,fumee_noire | #59009 → **#81192** | Fx_Stress_02 | — | 1 | #94127(SA) → #102848 |
| fx_deplacement | #59046 → SA #81221 → **#94149** | FX_Fumee_Chenille_G1 | — | 0 | #102863 → FX_Prod_Batiment_Base_Smoke_66_Call |
| fx_deplacement | 同上 → **#94150** | FX_Fumee_Chenille_D1 | — | 0 | #102863（同上）|

- #94119 的 9 个 LocalVariables：#102817 parShotOnGround(True)、#102818 parDestination(无初值)、
  #102819 parTravelDuration(无初值)、#102820 parShotCount(→#180=1.0)、#102833 parWaitBetweenShot(→#180=1.0)、
  #102822 parInitialShotDelay(→#160=0)、#102823 parImpactOnGround(True)、#102834 parInitialSpeed(→#108466=180000)、
  #102825 parTerrain(1)。#102835 的 13 个 NamedParams 中 9 个指向这些 PV（`parFlyDuration`→#102819），
  4 个是直接常量（parPower→#103460=2.0、parTirPhysic/parTirTendu→#103335=True、parFluidFriction→#103336=0.01）。
- tag2 #94674 的 9 个 LocalVariables 与 tag1 的 **8 个共用同一对象**（#102834 换成 #102902→140000 除外）；
  #103352 的 NamedParams 与 #102835 的 13 个 key 相同；`parPower` 同样指 #103460、`parTirPhysic` 同指 #103335。
  改 #180/#103335/#103336/#103460 会同时影响 tag1 与 tag2。
- 补充：T-34 的 `Fx_Cadavre_OnCrash`→#81186 TActionCall、`Fx_Cadavre_Sticker`→#81188 TActionCall，
  它们**不是**本类（前者 `MultiRenderTypeMaterialPack_CampWithDistAttenuation` 等），别把 10 个本类当成
  模板全部 11 键。模板 11 键中，10 个本类实例来自 3 个武器 composite + 5 个 TSequencing 直连
  (#59004/#59006–#59009) + 1 个 TSequencing→SA (#59046，内含 #94149/#94150)；另有 2 键是纯 TActionCall。

### 4.2 A-10（Unit_A10_Thunderbolt_II #20557）

`ApparenceModel #32299 → template #56838`，可达 **11 个**本类实例（说明它不只干活于炮口）：

| 描述符 | 键 | SousMobile | LV / MaxDuration | → 叶 Action |
|---:|---|---|---|---|
| #100753 | weapon_effet_tag1/tir_c/1 **与** tag2/tir_c/1 共用 TComposite #77142→TFiring #91316 | Fx_tourelle1_tir_01 | 9 / 3.0 | #106663 FX_Prod_Batiment_Base_Smoke_100_Call（parShotCount #102840→#160=0、parInitialSpeed 300000、parWaitBetweenShot 0.005）|
| #100751/#100752 | reactor → SA #91315 | FX_Reacteur_1 / FX_Reacteur_2 | 0 / — | #100784 SFX_Tir_CanonAP_4_Instant_02 |
| #91313/#91314 | leftVortex / rightVortex | FX_Vortex_G / FX_Vortex_D | 0 / — | #100750 |
| #89562 | fx_flare | fx_leurre | 6 / — | #99992 FX_Tir_Rocket_S5 |
| #81187/#81189–#81192 | 同 T-34 的共享 cadaver/stress 描述符 | — | 1 / — | — |

要点：A-10 的 `weapon_effet_tag1` 与 `tag2` 共用同一个 composite #77142，其下 TFiring #91316
→#100753（3.0、9 变量），所以两条挂载共享一个炮口描述符；`reactor` 是一个 Simultaneous 包两喷口；
`left/rightVortex` 各 1 个；还有共享的 6 个 stress/cadaver 描述符。

### 4.3 步兵武器模型（`TWeaponModelHolder` 一侧）

`Unit_Mechbat_SA #19531 → GroupeCombat selector #26349 → TGroupeCombatModuleDescriptor #39553 →
GfxWeaponModels TWeaponModelHolder #51751 → GfxSecondaryWeaponModel #67365 → template #86016`
（Actions 只有 `['weapon','2'] / ['weapon','3'] / ['weapon','4']` 两段键）→ 本类 #108714（`Bip01 L Hand`）
和 #108720（`Fx_Tir_02`）。这些模板挂在 `GfxWeaponModel`/`GfxSecondaryWeaponModel` 上，**不经过
单位 ApparenceModel**，所以 `Fx_Tir_01` 的 739 个可达模板、`Bip01 L Hand` 的 725 个、`Fx_Tir_02` 的 48 个
不能按 ApparenceModel 单位数来理解。

## 5. 怎么用 / 怎么改

**标准流程（不改原版；先克隆）**

1. `/unit` 从单位 → `ApparenceModel` → `Depiction` → `TTimelyReceiverFactoryCarrier.DepictionTemplate`
   → `Actions[key]` → 目标 happening → 本类。
2. 若要改单个单位：从 `TDepictionTemplate` 复制起，沿该 Actions 键的 happening 链把
   `TCompositeHappening/TSimultaneousAction/TSequencingActionHappening/TFiringHappening`、本类、
   `EffetToLaunch`、`LocalVariables` 的 `TPinnableValue` 以及它们指向的常量/内建调用**逐层 clone**，
   再把模板里的 key 指到新链。只克隆本类会留下共享变量/常量/目标。
3. 只换挂点：clone 本类，把 `SousMobile` 写成目标模型 skeleton 的 node 名。先读模型 bones（T-34 的
   [model.json](../../../archive/model3d/t34_85/model.json)）；T-34 的可用名见 §2.2。不要只写一个“看起来像”的名字。
4. 改效果：clone `EffetToLaunch` 的 TActionCall → 改 `Action`(TRAN) 与 `NamedParams`；要改
   `parPower`/`parFluidFriction`/`parTirPhysic` 就 clone 对应常量；要改 `parShotCount`/`parWaitBetweenShot`/
   `parInitialSpeed` 等就 clone 对应的 `TPinnableValue`（和它的 InitialValue 常量）。
5. 新参数：新建 `TPinnableValue`（`_ShortDatabaseName`、`ExpectedType`、`InitialValue`）→ 加进本类
   `LocalVariables`（或父 `TSimultaneousAction.LocalVariables`）→ 在目标 TActionCall 的 `NamedParams`
   加 `key → 新 PV 的 ObjectReference`。key 名不用等于 `_ShortDatabaseName`（复刻原版错位也可以）。
6. 时长：clone 本类后把 `MaxDuration` 设 Float32（原版仅 3.0）。最后做引用检查：编辑器校验或
   `python core\unit_editor.py check`。

**三条最小配方（都未实机）**

- *主炮特效改到副炮塔口*：克隆 template #53658→#59858→#81182→#94119；只改 #94119 的
  `SousMobile` 为 `Fx_tourelle2_tir_01`；预期 tag1 的炮口特效跑到副炮塔枪口（LFX-T1）。
- *缩短炮口特效*：克隆 #94119 的链；`MaxDuration` 3.0→0.2；预期粒子被提前截断（LFX-T3）。
- *加强/改连发*：克隆 #103460（2.0）改 10.0，并把克隆的 TActionCall 的 `parPower` 指向它；或克隆
  #102820（1.0）把 `InitialValue` 改为 3.0 并让 `parShotCount` 指它（要连 #102835 或 #103352 的链一起克隆）。
  这是 `TActionCall`/`TPinnableValue` 的用法，本类只是承载它们的 `LocalVariables` 容器。

## 6. 坑（必须记住）

1. **别原地改 #94119**：它被 134 个模板/134 个 ApparenceModel 单位可达；#81189 等 5 个 stress 描述符
   各 1,833；#94149/#94150 各 776。直接入度=1 是幻觉，模板层的共享才是真共享。
2. **变量对象和常量也是共享的**：6 个 PV 各 358 次；#180 同时是 T-34 parShotCount 与 parWaitBetweenShot
   的初值；#103335 被若干 bool 参数共用；#103460 被许多 FX 的 parPower 共用。clone 要“连根拔”。
3. **key ≠ 变量名**：`parFlyDuration→parTravelDuration`（358）、`parScaleFactor→parScale`（1）。
   绑定是 `NamedParams` 值指向 PV 对象，不是按名字查。不要为了对齐改名。
4. **变量可在父 TSimultaneousAction 或子描述符之间共享**（#89561 → #99984/#99985；#81189 → #94126→#102847）；
   只查 descriptor.LocalVariables 会把 4 条合法引用判悬空。
5. **`LocalVariables` 不全被用**：parColor 在 2 个 fx_leurre 描述符里声明但 NamedParams 没用它；
   不要假定“列出即生效”。
6. **整数常量配 float ExpectedType 是原版写法**：#160（0 属性=0）被 358 个 parInitialShotDelay 与 161 个
   parShotCount 用；parScale 是 int 1。不要硬改成 TConstantFloat。
7. **parShotCount=0 不等于没效果**：161 个描述符（包括 A-10 #100753）原版就是 #160(0)，不能据此断言语义。
8. **MaxDuration 的两个同名陷阱**：本类 358/477 全 3.0；TActionCall 8/329 也全 3.0，是另一个字段。
   另 119 个本类没有此字段（stress/尾焰/烟尘/水花等），缺省是什么未知。
9. **SousMobile 大小写/缺失**：NDF 写 `FX_Stress_01` 与 `Fx_Stress_01`，模型只有 `fx_stress_01`；
   很可能是大小写不敏感，但别在未测时依赖；缺节点的回退未知（LFX-T2）。
10. **`EffetToLaunch` 不总是 TActionCall**：20 个 stress 描述符指向 TSimultaneousAction #94126/#94127；
    遍历器必须能递归 `Actions`。反过来，被 `TSimultaneousAction.Actions` 引用的 16 个本类是另一批对象。
11. **有 13 个本类实例是孤儿**（#113317…#113370，只在无父 TCompositeHappening 根里）；不要拿它当证据。
12. **动作类名字不是只有 FX_**：本类目标里存在 `Value`、`PointCloudProviderPrincipal`、
    `LevelBuildSymbolDatabaseProxy`。不能按 `FX_` 前缀校验。
13. **旧资料的修正**：旧 `03-visual.md` 的「NamedParams 必须按同名解析」与「parInitialShotDelay 是 int」不准确；
    其余 477/457/20、300/161/16、9:358 等计数全部复核一致。旧 03 列出的 Top SousMobile 数字与本次一致。

## 7. 实验规格（全部 `not_run`，待 lead 统一测试通道执行）

| ID | 实验 | 观察 / 预期 |
|---|---|---|
| **LFX-T1** | 深克隆 T-34 template #53658→#59858→#81182→#94119，只把 SousMobile `Fx_tourelle1_tir_01`改为 `Fx_tourelle2_tir_01` | tag1 炮口特效应出现在副炮塔枪口（canon_02 下）；弹道/数值/声音不变。若位置不变→SousMobile 非模型节点映射 |
| **LFX-T2** | 克隆 #94119，SousMobile 改成不存在的 `Fx_NoSuchNode_01`；另一组改 `Fx_TOURELLE1_TIR_01` | 缺节点：无特效/回退原点/报错？大小写组：是否忽略大小写 |
| **LFX-T3** | 克隆 #94119，MaxDuration 3.0→0.2 与 30.0，比较炮口粒子持续时间；再试给 #81189（无该字段）补 0.2 | 0.2 提前截断、30.0 更久 → 秒/特效寿命；若不变，另解 |
| **LFX-T4** | 克隆整条 tag1 链 + 9 PV + #102835，只把 #102819 parTravelDuration 的 `_ShortDatabaseName` 改 zz_renamed（NamedParams key parFlyDuration 与对象引用不动）| 开火飞行特效不变 → 验证按对象绑定、名可错位；若异常→还有按名查找 |
| **LFX-T5** | 克隆 #94119，parShotCount 初值分别改 0.0/3.0/5.0；对照把 A-10 #100753 的 parShotCount #102840(→#160=0) 换成 1.0/5.0 | parShotCount>1 时每发多簇/多拍效果；0 与 1 无差别→0=默认；0 时无炮口→A-10 另有分支 |
| **LFX-T6** | 克隆 Stress_1/fumee_bateau 链（#59006→#81189→#94126→#102847），把 parScale #94124 初值 1→3（clone PV+常量） | smoke 尺度是否明显 ×3；证明父 descriptor 变量可穿过 TSimultaneousAction |
| **LFX-T7** | 用 SA #89561 的 LocalVariables #94191/#94192（parVehicleWidth/Length），克隆整链后初值 ×2，触发 Fx_Eau/Chassis 水花 | 水花宽/长是否变化；验证“父 SA 声明、子 descriptor 空 LocalVariables 借用”方向 |
| **LFX-T8** | 克隆 #81189（无 MaxDuration 的 stress），新增 MaxDuration=0.2，与原件对照 | 若 smoke 被截断 → MaxDuration 是可选、秒级寿命；若不变 → 未写不等于无限，或该族不受它管 |

## 8. 未解 / 待实测

- SousMobile 与骨骼的匹配是否**大小写不敏感**？缺节点时的行为（无特效 / 根节点 / 报错）？
- MaxDuration 的单位、起算点，是截断粒子还是整个 action；119 个无此字段的默认含义；给无字段者补值是否生效。
- `parShotCount` 的 `TConstantInteger #160` 0 到底代表默认/自动还是字面 0（161 个描述符，含 A-10）。
- NamedParams 是否完全按对象引用（数据如此）、`_ShortDatabaseName` 的运行时作用、重命名是否安全。
- LocalVariables 的作用域：父→子/子 SA→父（数据两种都有）；是整棵运行时 action 树共享还是只在特定父类生效。
- `parColor` 声明未用是死声明还是 C++ 按名字/槽位读取。
- 13 个孤儿描述符为什么留下（废弃？未接线的新武器？数据构建残留？）。
- `Action=Value`、`PointCloudProviderPrincipal`、`LevelBuildSymbolDatabaseProxy` 是何种 Sequencing action。
- 为什么“13 参数 + 9 变量 + 3.0 + 4 字段”恰好是 358、且 TFiring 161/161 都是这种；引擎是否硬要求？
- parTerrain=1 等参数、parInitialSpeed 物理单位、FX_Binder_Deplacement_Roues intrinsic 为什么给
  parInitialSpeed/parColor 用（#106161/#106162）等运行时语义。
- 20 个 stress `EffetToLaunch→TSimultaneousAction` 的 1 个 TActionCall 为啥还要包 SA（而不是直接 TActionCall）。

## 9. 来源

- 数据：[schema_reference.json](../../../data/reports/schema_reference.json) 的
  `TActionDescriptorLaunchEffetOnSousMobile` 条目（477 objects；4 props）与
  [everything.ndfbin](../../../data/ndf/everything.ndfbin) 全量只读重算。
- 深档规范与旧参考：[DEEP_PLAN.md](../DEEP_PLAN.md) §2；
  [03-visual.md](../03-visual.md) 本类节与 T-34 实测链（L22–47、L215–230）；
  [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L298；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.7；
  [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.2；[SCRIPTING.md](../../SCRIPTING.md) §2.1/§2.3
  （地图 ndfscripting 的 #51→#63 例）；[SCRIPT_DSL.md](../../SCRIPT_DSL.md)。
- 同级深档交叉：[TSequencingActionHappening.md](TSequencingActionHappening.md)、
  [TActionCall.md](TActionCall.md)、[TCompositeHappening.md](TCompositeHappening.md)。
- 社区（仓库归档）：
  - [effects.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md)
    L53–61：parPower / parShotCount / parWaitBetweenShot / parInitialShotDelay / parFluidFriction /
    parTirPhysic / parTirTendu 的界面释义（无类名/SousMobile）。发布页
    https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/effects/
  - [visuals.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md)：
    模型/材质参数；查过，无 SousMobile/LaunchEffetOnSousMobile。
  - [tank_model_creation.md](../../../archive/research/rd_mod-src/tank_model_creation.md) L59–74：
    SousMobile 引用炮口节点、挂 `Canon_*` 下继承炮塔/俯仰/炮管位移。
  - [missile.md](../../../archive/research/rd_mod-src/missile.md) L582：MaxDuration=3 是特效生命周期；
    parInitialShotDelay 常数 #160 缺省 float 零。
  - [refine_j20_data.py](../../../archive/research/rd_mod-src/development/tools/model_probe/refine_j20_data.py)
    L119–132：clone descriptor 并改 SousMobile 为 FX_Reacteur_02 的代码先例。
  - [model.json](../../../archive/model3d/t34_85/model.json) / [rig.json](../../../archive/model3d/t34_85/rig.json)
    （T-34 46 骨、7 个 fx 骨与父索引）；
    [T34_BONE_HIERARCHY.md](../../../archive/releases/release_v3/docs/model/T34_BONE_HIERARCHY.md)；
    [SKELETON_SKINNING.md](../../../archive/releases/release_v3/docs/model/SKELETON_SKINNING.md) L679–686、L771；
    [MODELING_GUIDE.md](../../../archive/releases/release_v3/docs/model/MODELING_GUIDE.md) L18–30。
  - [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L9263–9264（描述符/实例 RTTI 名）。
  - 外网检索（2026-12-21）：`"SousMobile" "Wargame" Red Dragon`、`"TActionDescriptorLaunchEffetOnSousMobile"`、
    `"EffetToLaunch" wargame ndf`、`Wargame Red Dragon modding SousMobile effect attach node` 均无相关结果。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md — 模型/材质参数；查过，无 SousMobile/LaunchEffetOnSousMobile；发布页 https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/visuals/
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md、WEAPON_TARGET_SYSTEM.md；WGRD Mod Toolkit 社区：https://blacktearemos.github.io/WGRD-Mod-Toolkit/ （在本工作区归档内；未检索到专门解释 SousMobile 的公开页面）
