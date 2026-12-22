# TActionCall · 动作调用表（深度档案）

> 状态：`needs_test`（静态数据/文档研究完成，未进游戏） · 置信度：**确定（结构）** · 作者：`deep-actioncall` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + 仓库文档 + 社区文档。
> **没有启动游戏；下文 tests 全部是待执行规格（not_run）。**

---

## 0. 一句话

**一次带具名实参的动作调用**：`Action`（TRAN 动作/效果库项）+ `NamedParams`（参数名 → 常量或 `TPinnableValue` 局部变量）+ 可选 `LocalVariables` / `MaxDuration`。它是 `TDepictionTemplate.Actions` 动作树里真正执行动作的叶子。

- 实例 **329**（与 `schema_reference.json` 一致）；5 个声明属性：`Action / NamedParams / LocalVariables / MaxDuration / _ShortDatabaseName`。
- 329 个全部有 `Action`；84 个不同 TRAN 名；319 个有 `NamedParams`（共 **2,766** 对）；90 个有 `LocalVariables`（482 条引用）；8 个有 `MaxDuration`（全 3.0）；1 个有 `_ShortDatabaseName`。
- 4 个父字段共 **550** 条入引用；全部 329 个对象都被引用，无孤儿；65 个对象被共享（最多 26 条）。

---

## 1. 它做什么：引擎里的位置

`TActionCall` 在 Eugen::Sequencing 命名空间（RTTI：`TActionCall@Sequencing@Eugen`，`archive/shelved/reverse_engineering/re_rtti.txt` 3733 行）。它出现在外观/动作图的最末端：

```text
TDepictionTemplate.Actions  (MapList；键 [EffectTag, tir/tir_c, idx] 或 [Fx_Cadavre_*]/[fx_deplacement]…)
  └─ TCompositeHappening / TSequencingActionHappening / TSoundHappening …
       └─ TSequencingActionHappening.ActionDescriptor
            ├─ TActionDescriptorLaunchEffetOnSousMobile #94119
            │     ├─ SousMobile = "Fx_tourelle1_tir_01"      ← 模型挂点
            │     ├─ LocalVariables [9 个 TPinnableValue]     ← 变量声明
            │     ├─ MaxDuration 3.0
            │     └─ EffetToLaunch ────────────────┐
            └─ 或直接指向 TActionCall（57 条）        ▼
                                        TActionCall #102835
                                          ├─ Action = TRAN FX_Dest01_Batiment_Base_33_100_Call
                                          ├─ NamedParams = { parPower→#103460(2.0), parShotOnGround→#102817, … 13 项 }
                                          ├─ LocalVariables（可选；T-34 此层没有，用 #94119 的）
                                          └─ MaxDuration（可选；T-34 此层没有）
```

- 引擎按 `Action`（TRAN 表项，`.wsd` 里写作 `$/GFX/Everything/<名字>`）调用一个 GFX 动作/效果定义，把 `NamedParams` 求值后作为形参传进去。RTTI 里 `TActionCall` 有 `TProperty<evector<refptr<TEvaluable>>, TActionCall>`（求值器列表）、并有 `TActionCallStackFrame` / `TActionLocalStackFrame` / `TDataForActionParameters` 等类型，佐证「调用 + 参数 + 局部变量」模型。
- 它**不发声**：声音由兄弟 `TSoundHappening` 负责（如 T-34 的 #81412）。
- 它**不是只做开火特效**：84 个 TRAN 里 60 个只用一次；既有 `FX_*`/`SFX_*`，也有材质（`MultiRenderTypeMaterialPack_*`、`MaterialVisionCircle`）、关卡代理（`LevelBuildStateGeoDatabaseProxy`）、以及 **21 个主菜单/展示场景调用**（`Typeface3D_*`、`Zoom1/34/3ForWG/2ForWGandUpper`、`Scene_3D_Principale`、`LayerArray_Labels`、`WorldImpact_*` 等，在 `TMimeticWorldDescriptor #113619 → TImpactHappening #113623 → TCompositeHappening #113622 → TSequencingActionHappening #113630` 链下）。

---

## 2. 声明属性（全部 5 个）

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `Action` | TransTableReference | 329/329 | 调用哪个 TRAN 动作/效果；84 个不同名字 |
| `NamedParams` | MapList | 319/329 | 参数名 → 值源；共 2,766 对、31 个键 |
| `LocalVariables` | List | 90/329 | 本调用自有的 `TPinnableValue` 声明；482 条引用、55 个不同对象 |
| `MaxDuration` | Float32 | 8/329 | 可选最大时长，全 3.0；**T-34 主链在描述符上，不在这里** |
| `_ShortDatabaseName` | TableString | 1/329 | 可选内部短名，仅 #18566 `FxFumigeneWithParams` |

### 2.1 `Action`

- **含义**：TRAN 动作/效果库名，不是数值枚举。二进制里存 TRAN 下标；`n.trans` 只有裸名。例：`#102835` → `n.trans[166] = FX_Dest01_Batiment_Base_33_100_Call`；`#103352` → 174；`#81186` → 99；`#113662` → 206；`#94125` → 105；`#18566` → 54。`.wsd` 源码导出写成 `Action : t09 = $/GFX/Everything/FX_Tir_ObusAP`（见 ztz99a 源）。
- **典型**（84 名，60 名单次使用）：

| Action | 次数 |
|---|---:|
| `SFX_Tir_CanonAP_3_Instant_02_LR` | 57 |
| `FX_Prod_Batiment_Base_Smoke_100_Call` | 40 |
| `FX_Dest01_Batiment_Base_33_100_Call` | 30 |
| `FX_Prod_Batiment_Base_Gyro_Call` | 28 |
| `FX_Dest01_Batiment_Base_00_100_Call` | 23 |
| `FX_Dest01_Batiment_Base_66_100_Call` | 11 |
| `FX_Tir_ObusHE` | 11 |
| `SFX_Tir_CanonAP_3_Instant_04_LR` | 10 |
| `FX_Prod_Batiment_Base_Smoke_33_Call` | 9 |
| `FX_Capture_Batiment_Base_Gyro_Call` | 7 |

  前缀统计：`FX_` 219、`SFX_` 78，其余 32（21 个 MimeticWorld 场景 + 10 个材质/LevelBuild/Value/PointCloud + `Fx_Flare` 1）。
- **T-34 用到**：#102835=`FX_Dest01_Batiment_Base_33_100_Call`、#103352=`FX_Prod_Batiment_Base_Gyro_Call`、#102842=`FX_Dest01_Batiment_Base_66_100_Call`、#81186=`MultiRenderTypeMaterialPack_CampWithDistAttenuation`、#94125=`Value`、#81188=`LevelBuildStateGeoDatabaseProxy`、#102856=`FX_Prod_Batiment_Base_Smoke_33_Call`、#111217=`FX_Tir_ObusHE`。
- **改法/坑**：换效果库就改它，但只选已知存在的 TRAN（本库 84 个是安全池；如 `FX_Tir_ObusAP` 有 13 个调用，代表 #104752）。换 Action 必须同时检查 `NamedParams` 的参数签名。**Action 名不代表语义**：T-34 的主炮/并列主炮调用的名字是「建筑摧毁」「建筑生产 Gyro」，却被 136 个模板共用；不要凭名字改回“更像开火”的项。写不存在的 TRAN 预期静默无效果或报错（未测）。

### 2.2 `NamedParams`

- **含义**：具名实参表（MapList，有序 key→value）。键 = 目标 Action 的形参名（TableString）；值 = 值源对象指针，共 5 种：`TPinnableValue`、`TConstantFloat`、`TConstantBool`、`TConstantInteger`、`TIntrinsicCall_2Param`。引擎调用前求值。
- **典型**：319/329 有；**2,766 对、31 个键**。每条长度分布：13→154、12→34、5→27、3→27、2→63、1→14、0→10。

| 键 | 次数 | 键 | 次数 |
|---|---:|---|---:|
| parPower | 230 | parFlyDuration | 188 |
| parTerrain | 214 | parImpactOnGround | 188 |
| parShotCount | 201 | parInitialShotDelay | 154 |
| parWaitBetweenShot | 201 | parPaleLength | 57 |
| parShotOnGround | 193 | parPaleCount | 57 |
| parInitialSpeed | 189 | parRadius | 41 |
| parDestination | 188 | parPosition / parDirection | 21 / 21 |
| parTirPhysic | 188 | parHeight / parDensity | 20 / 20 |
| parTirTendu | 188 | parVehicleWidth / parVehicleLength | 4 / 4 |
| parFluidFriction | 188 | parScaleFactor / parScale | 2 / 2 |

  其余 7 个键各 1：`Par_Fumigene_Color`、`Par_Fumigene_Alpha`、`Par_Fumigene_KillSprayParticles`、`parIntensite`、`parTaille`、`parSweepAngle`、`parTimeBetweenFlare`。
- **值源**：`TPinnableValue` 1,875（67.8%，111 个不同对象）／`TConstantFloat` 389／`TConstantBool` 376／`TConstantInteger` 117／`TIntrinsicCall_2Param` 9。
- **T-34 #102835 的 13 项**（键 → 对象，值）：

| 键 | 值对象 | 值 |
|---|---|---|
| parPower | #103460 TConstantFloat | 2.0（全库 74 条入引用） |
| parShotOnGround | #102817 TPinnableValue | bool；初值 #103335=True |
| parDestination | #102818 TPinnableValue | float3；无初值（运行时） |
| parTirPhysic | #103335 TConstantBool | True |
| parTirTendu | #103335（同一个） | True |
| parFluidFriction | #103336 TConstantFloat | 0.01（浮点 0.009999999776482582；155 条入引用） |
| parInitialSpeed | #102834 TPinnableValue | float；初值 #108466=180000.0 |
| parFlyDuration | #102819 TPinnableValue | **变量名 parTravelDuration**；float；无初值 |
| parShotCount | #102820 TPinnableValue | float；初值 #180 TConstantFloat=1.0 |
| parWaitBetweenShot | #102833 TPinnableValue | float；初值 #180=1.0（与上一个共用） |
| parInitialShotDelay | #102822 TPinnableValue | float；初值 #160 TConstantInteger（**空对象**，可能默认 0） |
| parImpactOnGround | #102823 TPinnableValue | bool；初值 #103335=True |
| parTerrain | #102825 TPinnableValue | int；初值 #102 TConstantInteger=1 |

- **改法/坑**：
  - **键 ≠ 变量名**。`NamedParams` 的键对应 Action 形参；值可以指向任意 `TPinnableValue`，变量名不要求同键。数据有 5 组、309 次错位：`parFlyDuration→parTravelDuration` 188、`parHeight→Height` 20、`parDensity→Density` 20、`parRadius→Radius` 11、`parScaleFactor→parScale` 2。不要“顺手改名”。
  - MapList 全库无重复键；改它要整表写回。当前 `unit_editor set` 的 `parse_value` 支持 `json:{...}`（`{"$map":[[key, value],...]}`，引用写 `@id`）与 `tran:...` 等，不是逐键 set。
  - 改常量前先克隆共享值对象：#103460(2.0) 74 次、#103335(True) 297 次、#103336(0.01) 155 次、#180(1.0) 20 次。T-34 一个调用里 parTirPhysic/parTirTendu 共用 #103335，parShotCount 与 parWaitBetweenShot 的初值共用 #180。
  - 同名键在不同 Action 下类型可能不同：`parTerrain` int 193 / float 21；`parShotCount` float 196 / int 5；`parInitialSpeed` float 188 / float3 1；`parRadius` float 11 / float3 21；`parPosition/parDirection` 无 ExpectedType 各 21。跨 Action 搬参数必须先对照该 Action 现有调用。
  - 缺键、多键、类型不符的后果未测（可能默认/忽略/报错）。
  - 10 个对象没有 `NamedParams`（无参动作，别硬加）：#81188、#100022、#100750、#100776、#100784、#101277、#102754、#102849、#102863、#106996。
  - 9 个 `TIntrinsicCall_2Param` 全用于 `parRadius`：#108478、#112727、#112729、#112733、#113280、#113292（`_ShortDatabaseName='BinopCall"*"'`、`Intrinsic` 31、Param1=#109094 等），是表达式不是常量，别用常量替换。

### 2.3 `LocalVariables`

- **含义**：本 TActionCall 自有的局部变量声明（`List<TPinnableValue>`），供自己的 `NamedParams` 通过引用取值。典型用于 TActionCall 直接作 happening 的 ActionDescriptor、外层没有 `TActionDescriptorLaunchEffetOnSousMobile` 托管变量的情形。
- **典型**：90/329；482 条引用、**55 个不同** TPinnableValue；长度分布 8→34、5→26、3→21、2→8、1→1。共享最多：#103332(37 次)、#102817/#102818/#102819/#102823/#102825 各 34、#102841 31、#106673 21、#113703..#113707 各 21。
  - T-34 主链 #102835 **没有**（9 个变量在 #94119.LocalVariables）。
  - #81186 1 个（#94124 parScale）；#94641 8 个；#113662 5 个；#18566 3 个（#18567/#18568/#18569 都无初值）。
- **作用域是跨层的**：1,875 次 `TPinnableValue` 绑定 = **473** 次来自自己的 LocalVariables + **1,396** 次来自直接父描述符的 LocalVariables + **6** 次来自祖父层（#102847/#102848 的 parScale→#94124 经 TSimultaneousAction #94126/#94127、由描述符 #81189/#81190 声明；#106159/#106160 的 parVehicleWidth/Length 来自 TSimultaneousAction #89561 的 LocalVariables 里的 #94191/#94192）。**0 个解析不到**。
- **改法**：沿用父描述符变量时本字段保持缺省；搬出父级或需要自有变量时，克隆 TPinnableValue（改名/类型/初值）写入本字段，再把 NamedParams 对应值改指 @新变量。全库 114 个 TPinnableValue 中 111 个被 TActionCall.NamedParams 引用；3 个声明了未用（#112731 Radius、#99989 parColor、#113278 Radius，在 TActionCall 结构内）。不要就地改 55 个共享变量。

### 2.4 `MaxDuration`

- **含义**：本次调用的最大持续时间（推测为秒；单位/截断语义未实测）。可选，仅 8 个对象有，**全部直接挂在 `TSequencingActionHappening.ActionDescriptor` 下**（没有描述符的 MaxDuration 可借用）。
- **典型**：8/329 全 **3.0**：
  - `FX_Vehicule_Dest02_Fire` ×6：#94788、#99531、#100176、#101636、#108786、#108943
  - `FX_Binder_Deplacement_Chenilles` ×2：#108995、#113871
- **对照**：`TActionDescriptorLaunchEffetOnSousMobile` 477 个实例中 358 个有同名 `MaxDuration`（全 3.0）；T-34 的 #94119、#94674 都是 3.0。
- **改法**：T-34 开火链改描述符克隆体上的值，别在 #102835 上也加一份。可用 #94788/#108995 的克隆做 3.0→0.2 截断实验。缺省含义、0/负值含义未知。

### 2.5 `_ShortDatabaseName`

- **典型**：仅 **#18566 = `FxFumigeneWithParams`**。该对象：`Action=MaterialVisionCircle`；`NamedParams` 3 项 `Par_Fumigene_Color→#18567`（float3）、`Par_Fumigene_Alpha→#18568`（float）、`Par_Fumigene_KillSprayParticles→#18569`（bool）；`LocalVariables` 同为这 3 个变量，全无 InitialValue（运行时填）；父级是 `TSequencingActionHappening #18563`，上游可到 1 个 `TDepictionTemplate`、1 个 carrier、1 个 `TBaseUniteConstantes`。全库字符串里该短名仅 STRG index 5911 一处，没有按名字引用它的对象。
- **改法**：纯可选调试标识；克隆 #18566 可保留/改名；别用它推断调用语义，也别拿改名代替改 Action/NamedParams。

---

## 3. 引用关系（真实对象图统计）

### 3.1 出引用

| 目标 | 次数 | 说明 |
|---|---:|---|
| `TPinnableValue`（NamedParams`） | 1,875 | 111 个不同对象 |
| `TPinnableValue`（LocalVariables） | 482 | 55 个不同对象 |
| `TConstantFloat`（NamedParams） | 389 | 直接值 |
| `TConstantBool`（NamedParams） | 376 | 直接值 |
| `TConstantInteger`（NamedParams） | 117 | 直接值 |
| `TIntrinsicCall_2Param`（NamedParams） | 9 | 6 个对象；均用于 parRadius |
| TRAN 表（Action） | 329 | 84 个名字 |

### 3.2 入引用（全部 550 条，覆盖 329/329）

| 父类.字段 | 条数 | distinct TActionCall |
|---|---:|---:|
| `TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch` | 457 | 236 |
| `TSequencingActionHappening.ActionDescriptor` | 57 | 57 |
| `TBombHappening.ActionDescriptor` | 34 | 34 |
| `TSimultaneousAction.Actions[]` | 2 | 2 |
| **合计** | **550** | **329** |

- 入度分布：1 条 → 264 个；2 条 → 30 个；3 条 → 12 个；4 条 → 9 个；其余 5/6/7/8/9/10/12/13/15/16/26 各若干。**65 个（19.8%）共享**。
- 入度最高：#103423 26 条（`FX_Capture_Batiment_Base_Gyro_Call`）、#103479 16、#103445 15、#104752 13（`FX_Tir_ObusAP`）、#105849 12、#103449 12。
- 向上游：`TActionDescriptorLaunchEffetOnSousMobile` ← `TSequencingActionHappening` / `TFiringHappening` / `TSimultaneousAction`；happening ← `TCompositeHappening` / `TImpactHappening` / `TSelectHappening` / `TDepictionTemplate.Actions`；最终 ← `TDepictionTemplate.Actions` / `TMimeticWorldDescriptor.Happenings`。
- `TActionCall` 是「动作描述符」多态槽位之一：#94119 的 `EffetToLaunch` 也可接 `TSimultaneousAction`（20 次）；`TSequencingActionHappening.ActionDescriptor` 可接 `TActionDescriptorLaunchEffetOnSousMobile`（300）、`TActionCall`（57）、`TSimultaneousAction`（8）。

### 3.3 共享传播（反向 BFS，12 层）

| 起点 | 上游模板数 | 备注 |
|---|---:|---|
| #102835 | **136** 个 TDepictionTemplate | 直接父 3 个描述符：#94119、#97928、#97933；三者 LocalVariables 都是同一批 9 个变量；#97928/#97933 的 SousMobile=Fx_tourelle2_tir_01/02 |
| #103352 | 136 | 直接父 #94674、#97929、#97934 |
| #81186 | 1,833 | T-34 的 `Fx_Cadavre_OnCrash` 也是全库共享模板树 |
| #94125 | 1,833 | 同上链（`Value`） |
| #94193 | 404 | `PointCloudProviderPrincipal` |
| #94788 | 53 | `FX_Vehicule_Dest02_Fire` |
| #100022 | 82 | `SFX_Tir_CanonAP_3_Instant_01_LR` |
| #94641 | 9 | `MultiRenderTypeMaterialPack_Damage` |

T-34 模板 #53658 的 11 个 Actions 值也都被多模板共享：#59003..#59009 各约 1,833、#59858 73、#59859 70、#59002 219、#59046 776（见 `TDepictionTemplate` 深档）。**只克隆 TActionCall 不克隆父级等于没改/改到别人。**

---

## 4. T-34 实例链（逐 id）

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
└ Modules[10] Map{ApparenceModel → TApparenceModelModuleDescriptor #28611}
  └ Depiction → TTimelyReceiverFactoryCarrier #41578
    └ DepictionTemplate → TDepictionTemplate #53658
      ├ Actions['weapon_effet_tag1','tir','1'] → TCompositeHappening #59858
      │    ├ [0] TSequencingActionHappening #81182
      │    │      └ ActionDescriptor → TActionDescriptorLaunchEffetOnSousMobile #94119
      │    │            SousMobile "Fx_tourelle1_tir_01"  MaxDuration 3.0
      │    │            LocalVariables [ #102817, #102818, #102819, #102820,
      │    │                              #102833, #102822, #102823, #102834, #102825 ]
      │    │            EffetToLaunch → **TActionCall #102835**
      │    │                 Action = FX_Dest01_Batiment_Base_33_100_Call (TRAN[166])
      │    │                 NamedParams 13 项（见 §2.2 表）
      │    └ [1] TSoundHappening #81412（声音，不在本类）
      ├ Actions['weapon_effet_tag2','tir','1'] → #59859 → #81760 → #94674 → #103352
      │       Action = FX_Prod_Batiment_Base_Gyro_Call (TRAN[174])
      │       #94674 的 LocalVariables 8 个同 #94119、第 9 个换 #102902(parInitialSpeed, init #108506=140000.0)
      ├ Actions['weapon_effet_tag3','tir_c','1'] → #59002 → TFiringHappening #81184 → #94121 → TActionCall #102842
      │       Action = FX_Dest01_Batiment_Base_66_100_Call (TRAN[167])；13 参；变量用 #94121 的 9 个
      ├ Actions['Fx_Cadavre_OnCrash'] → #59003 TSequencingActionHappening → TActionCall #81186
      │       Action = MultiRenderTypeMaterialPack_CampWithDistAttenuation；自带 1 变量 #94124(parScale)，NamedParams 键 parScaleFactor
      ├ Actions['Fx_Cadavre_Sticker'] → #59005 → TActionCall #81188（Action=LevelBuildStateGeoDatabaseProxy，无参）
      └ 其它 7 个 Actions → … → #94125(Value)、#102847/#102848(FX_Batiment_Base_Dest_leger/Medium_Call)、
                        #102863(FX_Prod_Batiment_Base_Smoke_66_Call) 等
（另经 DeathExplosionAmmo.FireDescriptor 可达 #102856 FX_Prod_Batiment_Base_Smoke_33_Call、#111217 FX_Tir_ObusHE）
```

- T-34 单位可达对象共 295 个，其中 **TActionCall 11 个**：#81186、#81188、#94125、#102835、#103352、#102842、#102847、#102848、#102863、#102856、#111217。
- 当前 `data/editor/project.json`（206 模块）导入了其中 9 个 TActionCall，module id 为 `tactioncall_102835` 等（`unit_editor show tactioncall_102835` 可见 `NamedParams map[13]`，`Action TRAN:FX_Dest01_Batiment_Base_33_100_Call`）。
- 注意 tag1/tag2 的 Action 名分别叫「建筑摧毁」「建筑生产 Gyro」却由 136 个模板共享；tag3 也叫「建筑摧毁 66」。这是原版数据的真实值。
- #102902、#108506：tag2 的 parInitialSpeed 变量与 tag1 的 #102834 不同（#108506=140000.0 vs #108466=180000.0）。

---

## 5. 怎么用 / 怎么改（推荐顺序）

1. **找到它**：T-34 的入口是 `#53658.Actions['weapon_effet_tag1','tir','1']`；想改开火特效先看 #102835，别去动 `TSoundHappening #81412`。
2. **只改某个数值参数**：`clone-module tactioncall_102835 --id <call2>` → 克隆要改的值对象（如 `TConstantFloat #103460`）→ 把 call2 的 `NamedParams.parPower` 换成 @新常量 → 克隆 #94119 为 desc2（含 9 变量），desc2.EffetToLaunch=@call2 → 克隆 #81182 seq2、#59858 comp2 逐层改指针 → 让克隆模板的 Actions 键指 comp2。
3. **改变量初值（parShotCount/parInitialSpeed/parWaitBetweenShot 等）**：克隆 #94119（连 LocalVariables 9 个 TPinnableValue）→ 改克隆变量的 `InitialValue` 指向克隆 `TConstant*` → 克隆 #102835 的 NamedParams 中对应的 TPinnableValue 引用换成新变量。**不要直接改 #102817/#102834/#102820 等**（全库引用 223–580 次）。
4. **新增/替换一个调用**：找同签名现有调用克隆（13 参：#102835 或 #104752；3 参烟：#102856；12 参 TBomb：#94641；5 变量场景：#113662）。改 `Action` 为真实 TRAN，再按目标 Action 的键表对齐 NamedParams。挂接只有 4 个口：`TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch`（主）、`TSequencingActionHappening.ActionDescriptor`、`TBombHappening.ActionDescriptor`、`TSimultaneousAction.Actions[]`。
5. **什么时候给 `LocalVariables`**：TActionCall 自己就是 happening 的 ActionDescriptor（外层无描述符）时。T-34 #102835 不加，保留 #94119 的 9 个变量。若搬到无 LocalVariables 的父级，必须补声明并重接 NamedParams。
6. **防共享**：T-34 模板 #53658、#81182、#94119、#102835 一路到值对象都可能共享。整树深克隆要覆盖 TActionCall/TPinnableValue/TConstant*/描述符/happening/模板，并让每层父指针改到新对象。当前 `core/deep_clone.py` 的 `CLONE_CLASSES` 是否含这些类需用前确认（本档未改任何代码）。

> 工具备忘：`unit_editor.py` 命令有 `clone-module <module> [--id]`、`set <target> <prop> <value>`、`link/unlink`、`check`；值语法 `@module_id`、`tran:Name`、`json:{...}`、`str:` 等。MapList 的 NamedParams 需要整表 json 写回，不能只 set 一个键。

---

## 6. 坑（浓缩版）

1. **共享是常态**：#102835 有 3 个描述符父、136 个模板可达；#103352 136；#81186/#94125 各 1833；#94193 404；入度最高 #103423=26。clone 后改，且整层克隆。
2. **父级也共享**：T-34 的 #59858(73)、#59859(70)、#59002(219)、#59046(776)、#59003..#59009(~1833)。只改叶子没保护原版。
3. **键≠变量名**：5 组、309 次错位（parFlyDuration→parTravelDuration 等）。绑定按 NamedParams 键，不按 TPinnableValue 名。
4. **作用域跨层**：473 own + 1,396 直接父描述符 + 6 祖父层；#102835 自己没有 LocalVariables。只克隆一层会丢变量。
5. **共享常量**：#103460(2.0)=74 引用、#103335(True)=297、#103336(0.01)=155、#180(1.0)=20；同一调用内也有复用（parTirPhysic/parTirTendu 共用 #103335；parShotCount/parWaitBetweenShot 初值共用 #180）。
6. **Action 名骗人**：T-34 tag1 是「建筑摧毁」名，tag2 是「建筑生产 Gyro」名，都是开火调用；不要按名字改。
7. **同键不同类型**：parTerrain int/float、parShotCount float/int、parInitialSpeed float/float3、parRadius float/float3；跨 Action 搬参数必坏。
8. **10 个无参对象**（名单见 §2.2）缺 NamedParams 正常，不要补空表。
9. **空常量**：#160 TConstantInteger(38 引用)、#194 TConstantFloat(19)、#106674 TConstantBool(82) 无 Value 属性；大概率默认 0/0.0/False（#102822 的初值即 #160，而旧文档写 parInitialShotDelay=0 相符），未证实；#106674 被 81 个 TActionCall 直接当 parTirPhysic 等布尔值。
10. **21 个场景调用**（Typeface3D_*/Zoom*/Scene_3D_Principale/LayerArray_Labels/WorldImpact_*/…）属于 `TMimeticWorldDescriptor #113619` 链，不是武器特效；共用 5 个变量 #113703..#113707。
11. **`_ShortDatabaseName` 只 1 个**（#18566），别拿它当参数名或改名来“修绑定”。
12. **MapList 无重复键**；改它整表写回。
13. **不发声**；T-34 声音在 #81412 TSoundHappening。

---

## 7. 数据证据（关键计数）

- 329 个实例；5 个声明属性（LocalVariables 337、_ShortDatabaseName 338、NamedParams 339、Action 340、MaxDuration 1359）；props 数分布 1→10、2→229、3→81、4→9。与 `schema_reference.json` 的 TActionCall 条目一致（329/319/90/8/1）。
- Action 329/329、84 distinct（60 个 1 次、69 个 ≤2 次）；前缀 FX_ 219、SFX_ 78、其余 32 个实例。
- NamedParams 319/329、2,766 对、31 键；长度 {13:154,12:34,5:27,3:27,2:63,1:14,0:10}。值源 TPinnableValue 1,875（111 distinct）、TConstantFloat 389、TConstantBool 376、TConstantInteger 117、TIntrinsicCall_2Param 9。1,875 个绑定全可解析（473 own + 1,396 direct parent descriptor + 2 grandparent descriptor + 4 grandparent TSimultaneousAction）；期望类型 float 1,042、bool 382、float3 211、int 198、缺 42。
- LocalVariables 90/329、482 引用、55 distinct；长度 {8:34,5:26,3:21,2:8,1:1}；#103332 37、#102817.. 各 34、#102841 31 等。114 个 TPinnableValue 中 111 个被 NamedParams 引用；3 个未用。
- MaxDuration 8/329 全 3.0（对象见 §2.4，父皆为 TSequencingActionHappening）；描述符侧 477 个里 358 个有 MaxDuration 全 3.0、383 个有 LocalVariables、477 个有 SousMobile；EffetToLaunch 目标 TActionCall 457 次、TSimultaneousAction 20 次。
- 入引用 550 条 = 457+57+34+2；distinct 236+57+34+2=329；入度 1 的 264、>1 的 65、最大 26（#103423）。
- `_ShortDatabaseName` 1/329 = #18566 `FxFumigeneWithParams`；父 #18563；3 变量 #18567..#18569；Action=MaterialVisionCircle（TRAN[54]）。
- T-34 链：见 §4；#102835 的 Action TRAN[166]；#103352 TRAN[174]；#102842 TRAN[167]；#81186 TRAN[99]；#94125 TRAN[105]；#113662 TRAN[206]。
- 全库仅 3 个空常量对象：#160 TConstantInteger 38 引用、#194 TConstantFloat 19、#106674 TConstantBool 82。
- RTTI 证据：`TActionCall@Sequencing@Eugen`（3733 行）、`TProperty<evector<refptr<TEvaluable>>,TActionCall>`（3737）、`TActionCallStackFrame@Evaluable`（3739）、`TActionDescriptor@Sequencing@Eugen`（2279）、`TActionSignature@Sequencing@Eugen`（3826）、`TSimultaneousActionForActionCallTemplate@Sequencing@Eugen`（3877）。

---

## 8. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2（档案格式）。
- `docs/modules/03-visual.md` §TActionCall（198–214 行，浅层底稿；本次逐项复算，修正了 parInitialShotDelay 等初值口径）与 T-34 链（22–46 行）。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7（355–391 行；EffectTag→Actions 键，`TActionCall`、`NamedParams`、`TPinnableValue` 链）。
- `docs/SCRIPTING.md` §2.1–2.3（178–246 行；动作图，campdyn_debug 的 `TActionCall #73` Action TRAN `VFX_Bank`）；`docs/SCRIPT_DSL.md`（grep 查过：无本类字段级条目）。
- `docs/NDF_DATA_GRAMMAR.md` §1.4（TransTableReference / TRAN）、§5.1（T-34 外观链）。
- `docs/UNIT_SCHEMA.md` 第 308 行；`docs/GENERALS_TO_RD.md` 第 93 行；`docs/modules/00-overview.md` §2–§3。
- **社区文档**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md` §Weapon firing-effect overrides（53–61 行：parPower/parShotCount/parWaitBetweenShot/parInitialShotDelay/parFluidFriction/parTirPhysic/parTirTendu 的编辑器语义）；同工具 `tutorials/weapons/weapon-editor.md` §3、§5（Happening Composite / Firing effect）。`parameters/visuals.md` 查过，无本类字段说明。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` 390–414 行：TActionCall 的源码序列化（`Action : t09 = $/GFX/Everything/FX_Tir_ObusAP`；`NamedParams : t12 = map[...]`；`&object_xx` 绑定 TPinnableValue）。
- `archive/research/rd_mod-src/development/docs/*.md` 全 grep 过：无 TActionCall/NamedParams/TPinnableValue 条目。
- `archive/shelved/reverse_engineering/re_rtti.txt` 2279 / 3698–3771 / 3826 / 3877 行（类名、属性模板、调用栈帧）。
- 只读数据：`data/ndf/everything.ndfbin`、`data/reports/schema_reference.json`、`data/editor/project.json`（206 模块；9 个 TActionCall）。
- 社区网络检索关键词：`Wargame Red Dragon TActionCall NamedParams NDF`、`Eugen NDF TransTableReference TActionCall`、`site:github.com TActionCall wargame`、`"TActionCall" "NamedParams"` —— **没有找到本类字段级的社区文档/代码**；只返回 wgrd-cons-tools、TK3600 wiki 等一般 modding 资源，不足引用。

---

## 9. 实验规格（全部 not_run，交 lead 的统一测试通道）

| id | 改法（先克隆，再改） | 预期观察 |
|---|---|---|
| T-AC-01 | 克隆 #102835→call2；克隆 #103460(2.0)→pow2 改 20.0，call2.NamedParams.parPower→pow2；克隆 #94119→desc2（连 9 变量）、#81182→seq2、#59858→comp2，逐层接回 T-34 克隆模板的 `weapon_effet_tag1,tir,1` | 按 effects.md「parPower = effect-specific visual power」炮口特效变强/变大；不变则怀疑签名占位 |
| T-AC-02 | 在独立 T-34 克隆链上，只把 Action 从 `FX_Dest01_Batiment_Base_33_100_Call` 换 `FX_Tir_ObusAP`（TRAN 178，已有 13 参 #104752），保留 13 键 | 开火特效切换；若无效/无特效，说明 Action 换法或签名/上下文不匹配；同时验证建筑名 TRAN 确实是开火表现 |
| T-AC-03 | 克隆 #94119+9 变量+#102835。A：把 #102819 的 `_ShortDatabaseName` 改 `parTravelDuration_X`（键仍 parFlyDuration）。B：把键 parFlyDuration 改 parTravelDuration（变量名不改） | A 应无变化（键绑定，变量名可任意）；B 应坏/报错。反证 309 次错位不是 bug |
| T-AC-04 | 克隆 #81186→call2，删 call2.LocalVariables（#94124），挂回克隆 #59003 链；反向：从描述符 #81187 的 LocalVariables 删 #94124 但 #81186 仍引用 | 前者应仍可解析（#94124 也在父描述符 #81187 里），后者可能丢 parScale；验证继承/own 优先级 |
| T-AC-05 | 克隆 #94788（FX_Vehicule_Dest02_Fire）或 #108995（FX_Binder_Deplacement_Chenilles）链，MaxDuration 3.0→0.2，接回父 TSequencingActionHappening | 燃烧/履带扬尘粒子被提前截断；若不变，单位不是秒或字段不生效 |
| T-AC-06 | 克隆 #102835 的独立 T-34 整链，删 NamedParams.parFlyDuration（或 parInitialSpeed）；另一克隆把 parPower 改名 parPowerX | 缺键→默认/0/异常；未知键→忽略或调用失败；判断 Action 形参是否按名严格校验 |
| T-AC-07 | 克隆 #18566 FxFumigeneWithParams 及其父 #18563 链，`_ShortDatabaseName` 改 `FxFumigeneWithParams_v2`，触发对应烟雾 | 预期无变化（纯调试名）；若异常，说明短名参与按名解析（线索） |

---

## 10. 未决问题

1. 引擎侧执行语义没有源码：按 RTTI/字段推断「求值 NamedParams → 按 Action 调 GFX 动作」；TActionSignature 只有 RTTI，键是否必填/类型约束未证。
2. 为什么 T-34 主炮与并列主炮调用的 Action 名是「建筑摧毁」「建筑生产 Gyro」、136 个模板共用？是数据复用还是原名如此？需要 TRAN 定义/实测。
3. MaxDuration 单位与语义（整个调用 or 粒子寿命）、缺省值未知；空常量 #160/#194/#106674 是否默认 0/0.0/False 未证实。
4. NamedParams 键对形参的校验规则（缺/多/类型不符/顺序）未知。
5. LocalVariables 的查找/继承规则（最近作用域/同名遮蔽/一维扁平）未知；自己与父描述符同名时谁优先（#81186 的 #94124 同时在 own 与父 #81187 里）未测。
6. 21 个 MimeticWorld 场景调用的触发时机、与武器调用是否同一求值器未知；本类也出现在 scenario 的 ndfscripting.ndfbin（`SCRIPTING.md` 的 VFX_Bank #73），不在本库 84 个 Action 里。
7. TActionCall 与 TActionDescriptorLaunchEffetOnSousMobile 的继承/组合关系在 NDF schema 中没有 parent 字段可证；`EffetToLaunch` 可接 TActionCall 与 TSimultaneousAction 的接口约束未知。
8. 84 个 Action 能否换成其它 NDF 文件（如 scenario 的 VFX_Bank）里的 TRAN 而不崩，未知。
9. 9 个 TIntrinsicCall_2Param（parRadius）表达式的真实计算值与 `Intrinsic=31`/`ifte` 语义未知；只确认不是常量。
10. 空常量 #160 被 6 个 TPinnableValue（含 parInitialShotDelay、parVehicleWidth/Length、parSweepAngle 等）当初值；当 0 还是未设置，未测。
