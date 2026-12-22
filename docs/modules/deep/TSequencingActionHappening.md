# TSequencingActionHappening · 序列动作壳（单 ActionDescriptor 的 Sequencing happening）

> 状态：**needs_test**　·　置信度：**确定**（结构/计数/引用/典型链已全量重算；运行时语义未进游戏）
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性）全库只读重算，2026-12-21。
> 旧档：`docs/modules/03-visual.md` §TSequencingActionHappening、§TCompositeHappening、§T-34 实测链。\
> 配套 JSON：[`data/modules/deep/TSequencingActionHappening.json`](../../../data/modules/deep/TSequencingActionHappening.json)（完整证据、来源、实验规格）。

## 一句话

**它不是“把多个动作按顺序执行的序列列表”，而是一个只含 `ActionDescriptor` 一个 ObjectReference 的 happening 适配壳**：365 个实例全部只有这一个字段（365/365 填充），把 **1 个** Eugen `Sequencing` 子系统的动作描述符包成能放进 `TDepictionTemplate.Actions` / `TCompositeHappening.SubHappenings` / `TImpactHappening.Happenings` / `TSelectHappening.SubHappenings` 的值。类名里的 **Sequencing 是引擎动作子系统的命名空间**（RTTI：`TActionDescriptor@Sequencing`、`TActionCall@Sequencing`、`TSimultaneousAction@Sequencing`、`TActionDescriptorLaunchEffetOnSousMobile@Sequencing`），不是“顺序”语义。

## 1. 数据速览

| 项 | 实测值 |
|---|---|
| 类 / class_id | `TSequencingActionHappening`，class_id **57** |
| 实例 | **365** 个（`schema_reference.json` 一致）；**27 个 top=True**，无 `ClassNameForDebug` / `_ShortDatabaseName` |
| 声明属性 | **1 个**：PROP id 334 `ActionDescriptor`；365/365 都有值，365/365 类型 `ObjectReference`，fill=1.0；实例属性签名全部 `('ActionDescriptor',)` |
| 出引用 | **365 条** → 365 个不同目标：`TActionDescriptorLaunchEffetOnSousMobile` **300** / `TActionCall` **57** / `TSimultaneousAction` **8**；目标缺失 0 |
| 目标共享 | **365/365 目标全库总入引用 = 1**（只被自己的壳指）；目标互不相同、无共享；每个目标只被 1 个 `TSequencingActionHappening` 拥有（1:1） |
| 直接入引用 | **18,625 条 / 2,636 个不同父对象 / 364 个不同 seq 被引用**（仅 1 个无入边 orphan #113870） |
| 入边来源 | `TDepictionTemplate.Actions` 18,131（2,224 模板 / 144 目标）；`TCompositeHappening.SubHappenings` 416（407 复合 / 199）；`TImpactHappening.Happenings` 66（1 冲击 / 14）；`TSelectHappening.SubHappenings` 12（4 选择 / 7） |
| 跨类共享 | **0**：没有一个 seq 同时被两类父对象引用 |
| 模板可达性 | **330/365** 可从 `TDepictionTemplate` 到达；3,019/5,175 个模板（58.3%）可到达至少一个本类；2,224 个模板直接引用本类 |
| `top=True` | 本类 27/365；`TCompositeHappening` 741/742、`TImpactHappening` 2/2、`TSelectHappening` 16/16 几乎全 True；`TDepictionTemplate` 0/5,175，三个 ActionDescriptor 目标类全 False。**top 不是“有效/被引用”开关**（唯一孤儿 #113870 也是 top=True） |

### 旧浅层说法的核对

- **核实无误的数字**：365 个实例；只 1 个 `ActionDescriptor`；300 LaunchEffet / 57 TActionCall / 8 TSimultaneousAction；入边 18,131 / 416 / 66 / 12；T-34 `#81182 → #94119`、`#59003 → #81186`、`#59046 → #81221` 均对得上。
- **需要改口的措辞**：“顺序动作壳 / 序列动作表”来自类名直译。数据上它没有列表、没有顺序字段，只有一个单动作描述符；RTTI 显示 `Sequencing` 是子系统的命名空间。多动作并行在目标 `TSimultaneousAction.Actions`（8 个样本每个 2 条），多 happening 的容器是父 `TCompositeHappening.SubHappenings`。
- **旧档没写透的**：目标 1:1 独占（365/365 入度=1）；35/365 不在任何模板下（13 顶层复合 + 21 全局冲击世界 + 1 orphan）；27 个 top=True 及 15 个无父 `TCompositeHappening` 根；T-34 的 tag2 seq 是 `#81760`；深层子对象共享比“壳”本身更广（#102835 被 3 个 LaunchEffet 共享、可达 136 个模板）。
- 旧档“从 #81182 克隆；同时克隆它指向的 descriptor 与 LocalVariables，否则改一个动全库”方向正确，但要按层级理解：**壳和壳的目标都可能被多模板到达；目标 1:1 仅表示它只被一个壳指，不表示它只服务一个模板**。

## 2. 它做什么：数据证据 + 引擎线索

### 2.1 数据能确定的

- 它是 **happening 叶子**：父容器选到一个本类对象后，引擎按它唯一的 `ActionDescriptor` 找一个 Sequencing 动作描述符并执行。它自己不是动作库、没有参数。
- 它把“表现层的事件表”与“引擎的动作系统”接起来：`TDepictionTemplate.Actions`（键是 `[EffectTag, tir|tir_c, 槽]` 或 `[fx_*]` / `[Stress_n, fumee_*]` / `[weapon,N]` 等字符串 List）的值是 happening；happening 可以再套 `TCompositeHappening.SubHappenings`。本类就是带 `ActionDescriptor` 的那一种 happening。
- 三个目标子类都在 stock 数据里大量出现，说明引擎接受这三种 payload：
  - **TActionDescriptorLaunchEffetOnSousMobile**（300）：在某个模型挂点 `SousMobile` 上启动 `EffetToLaunch`（TActionCall 或 TSimultaneousAction），可带 `MaxDuration` / `LocalVariables`。
  - **TActionCall**（57）：直接调用一个 TRAN `Action` + `NamedParams`（可带自己的 `LocalVariables`）。
  - **TSimultaneousAction**（8）：`Actions` 里并行放 2 个 LaunchEffet（8/8 都是 2 条，共 16 条 → 16 个 LaunchEffet）。

### 2.2 EXE/RTTI 线索（只读，未运行游戏）

`archive/shelved/reverse_engineering/re_rtti.txt`：

- L6146 `.?AVTSequencingActionHappening@Eugen@@`、L6173 `.?AVTSequencingActionHappeningInstance@Eugen@@` → 引擎有描述符类与**运行时实例类**（名字里有 Instance）。
- L2279 `.?AVTActionDescriptor@Sequencing@Eugen@@`；L3733 `TActionCall@Sequencing@Eugen`；L3874 `TSimultaneousAction@Sequencing@Eugen`；L9263 `TActionDescriptorLaunchEffetOnSousMobile@Sequencing@Eugen` → 目标三子类都在 `Eugen::Sequencing` 命名空间，基类 `TActionDescriptor` 也在这里。
- 结论：**“Sequencing”是子系统名，本类是把它接进 happening 层的壳**；不能据此认为它负责“顺序”。运行时是否按父容器顺序、是否每次触发重新实例化、是否阻塞，均未测（见 §7 实验与 open_questions）。

### 2.3 文本 NDF 交叉证据

`archive/research/rd_mod-src/development/mod/model_sources/ztz85iia_model_probe/source/units/Type_85_IIA_CHI.unit.wsd`（反编译 NDF，L372、L505 等）里本类形态就是：

```text
@object_55 TSequencingActionHappening (
    ActionDescriptor : t09 = @object_56 TActionDescriptorLaunchEffetOnSousMobile ( ... )
)
```

`archive/research/WRG-Patcher-src/src/ndf/classification/GraphEquivalence.h` L89 把它列进“无 DescriptorId、可安全按引用拷贝”的 CopySafe 类，旁证它只有一个引用、没有自身状态字段。

## 3. 声明属性（全部：只有 1 个）

| 属性 | 类型 | 填充 | 典型值 / 说明 |
|---|---|---|---|
| `ActionDescriptor` | `ObjectReference`（8 字节 id+class；NDF 弱类型） | **365/365** | 300 × `TActionDescriptorLaunchEffetOnSousMobile`，57 × `TActionCall`，8 × `TSimultaneousAction`；365 个目标各不相同、全库入度各 1。T-34 #81182 → #94119；#94119 的 `EffetToLaunch` → #102835 TActionCall。 |

- **没有别的属性**：没有 `_ShortDatabaseName`、`ClassNameForDebug`、`MaxDuration`、`LocalVariables`、`SousMobile`、`Action`、`NamedParams`、List。`MaxDuration`/`LocalVariables`/`SousMobile`/`EffetToLaunch` 在目标 LaunchEffet 上；`Action`/`NamedParams` 在目标 TActionCall 上。**改时长/挂点/参数必须进目标对象**。
- 365 条值类型全是 `ObjectReference`，不是 TRAN/字符串；目标缺失 0、空 0。
- RTTI 显示存在 `Sequencing::TActionDescriptor` 基类与三子类；但 NDF 字段弱类型，引擎最终是静态按基类解析还是运行时按具体类型强转，未解。

### 怎么改（概念）

1. **只换一个模板的这条动作**：先 clone 链（最少 clone TSequencingActionHappening 壳与目标 descriptor；若改更深再 clone TActionCall / LocalVariables / 常量），再改 clone 的 `ActionDescriptor` 指针；不要就地改共享壳。
2. **改开火参数**：从 #81182/#94119/#102835 的 clone 起手，改 `SousMobile`（要模型有同名挂点）、`MaxDuration`、目标 `Action` 的 TRAN，或改 9 个 `TPinnableValue` 的 `InitialValue`（先 clone 变量）。`TPinnableValue` 名字与 NamedParams 键的错位（`parTravelDuration` ↔ `parFlyDuration`）沿用旧档。 
3. **换成三类 payload**：三类都在 stock 出现；可直接把 clone 壳的 `ActionDescriptor` 指到三种目标之一的 clone 来观察结果。**不要**加第二字段或把字段写成 List；要并行两条就指 `TSimultaneousAction`，或在父 `TCompositeHappening.SubHappenings` 放两个壳。
4. 项目/对象页路径见 §4；`unit_editor.py check` 只能做离线 schema 校验，不能证明运行时正确。

## 4. 引用面（谁引用它 / 它引用谁）

### 4.1 直接入边（全库 ObjectReference 递归扫描）

| 来源类.字段 | 边数 | 不同父对象 | 不同 seq 目标 |
|---|---:|---:|---:|
| `TDepictionTemplate.Actions` | **18,131** | 2,224 | 144 |
| `TCompositeHappening.SubHappenings` | **416** | 407 | 199 |
| `TImpactHappening.Happenings` | **66** | 1（#113623） | 14 |
| `TSelectHappening.SubHappenings` | **12** | 4 | 7 |
| **合计** | **18,625** | **2,636**（无重叠） | **364** |

- 跨类共享目标 **0**（144/199/14/7 四个目标集合两两不交；并集 364 = 365−1 个孤儿）。
- 入度（按**引用条数**，不是不同父对象数）：0 条 1 个、1 条 172、2 条 45、3 条 32、4 条 13、5 条 6、6 条 2、7 条 2、8 条 4、9 条 4、10 条 1、11 条 3、13 条 4、14 条 13、15 条 6、16 条 3、17 条 1、19 条 2、20 条 2、22 条 1、23 条 6、26 条 1、27 条 1、30 条 2、32 条 2、40 条 1、41 条 1、44 条 3、47 条 3、49 条 1、54 条 1、65 条 1、66 条 3、73 条 1、82 条 1、88 条 3、115 条 3、281 条 2、300 条 1、404 条 2、483 条 1、776 条 1、1,833 条 7。按**不同父对象数**则不同（0:1、1:189、2:38、3:30、4:10、5:6、6:2、7:1、8:2、9:2、10:1…）：同一父可重复引用同一壳，如 `TImpactHappening #113623` 的 `Happenings` 一个对象贡献了 66 条边、却只有 1 个父；下面“被引用最多”按模板父数计。
- 被引用最多：**#59003–#59009 各 1,833 个模板**（T-34 的 7 个 Cadaver/Stress 键），#59046 776，#59010 483，#59088/#59089 404，#73876 300，#77139/#77140 281，#111941 等各 115；这些都远超“看着像 T-34 私有”的程度。
- `TDepictionTemplate.Actions` 中指向本类的 44 个不同键（合计 18,131 条）。常见键（每条直接 Actions → seq）：

| 键 | 条数 | 键 | 条数 |
|---|---:|---|---:|
| `[Fx_Cadavre_OnCrash]` | 1,833 | `[fx_propulsion_on]` / `[fx_propulsion_off]` | 各 360 |
| `[Fx_Cadavre_Fire]` | 1,833 | `[fx_flare]` | 307 |
| `[Fx_Cadavre_Sticker]` | 1,833 | `[leftVortex]` / `[rightVortex]` / `[reactor]` | 各 281 |
| `[Stress_1,fumee_bateau]` 等 6 个 Stress 键 | 各 1,833 | `[FX_Helice_1]` / `[FX_Helice_2]` | 各 262 |
| `[fx_deplacement]` | 1,259 | `[chaleur1]` / `[chaleur2]` | 82 / 54 |
| `[fx_deplacement_Amphibious]` | 436 | `[Stress_3..10, fumee_*]` | 成对 23/23/23/14/14/14/14/14 |
| `[fx_Amphibious_Splash]` | 404 | `[fx_smoke]` / `[weapon,3]` / `[fumigene]` | 11 / 8 / 1 |
| `[fx_fire]` | 369 | `[weapon_effet_tag3,tir,1..4]` | 各 1 |

（`[weapon_effet_tag3,tir,1..4]` 指 4 个不同键；合计 44 键。）

### 4.2 330/365 可达模板；35 个不在模板下

- 有 **3,019/5,175** 个 `TDepictionTemplate` 可经任意深度到达本类（直接 Actions 指向的 2,224 个，另 795 个经 Composite 才会到）。
- **330/365** 个 seq 从 `TDepictionTemplate` 可达；**35 个不能**：
  - **13 个 LaunchEffet**：在 **15 个无父、top=True 的 `TCompositeHappening` 根**下（根 #113315/#113321/#113327/#113331/#113335/#113339/#113340/#113344/#113345/#113348/#113352/#113356/#113360/#113364/#113368；每个根含 1 个本类 + 1 个 `TSoundHappening`，如 #113315→#113316 + #59045）。
  - **21 个 TActionCall**：在 **`TMimeticWorldDescriptor` #113619** 的 `Happenings` 子树下。#113619（top=True、无父）4 键：`[Bushmaster]`→#113620 `TContinuousSoundImpactHappening`、`[Mitrailleuse]`→#113621、`[impact]`→#113622 `TCompositeHappening`、`[impactWithoutSound]`→#113623 `TImpactHappening`；#113622.SubHappenings=[#113623,#113629]；#113623 的 `Happenings` 直接引 66 条→14 个 seq，4 个 `TSelectHappening` 的 `SubHappenings` 12 条→7 个 seq（Criteria 例如 `parTerrain`）。像是一套**全局弹着/冲击表现世界**，但未实测。
  - **1 个 orphan**：#113870（top=True，全库 0 入边）→ #113871 `TActionCall`（Action=`FX_Binder_Deplacement_Chenilles`，LocalVariables 2，NamedParams 2：parShotCount→#103332、parWaitBetweenShot→#105911）。是否被引擎按 top/id/其他系统加载，未知。
- 所以“365 个都挂在单位动作上”是错的；**改 #113870 / 15 个顶层复合 / TMimeticWorldDescriptor 子树不会自然影响任何单位**。

### 4.3 它的目标（payload）分布

| 目标类 | 个数 | 目标自己的字段统计 |
|---|---:|---|
| `TActionDescriptorLaunchEffetOnSousMobile` | 300 | `EffetToLaunch`：TActionCall 280 + TSimultaneousAction 20；`LocalVariables` 222/300（长度 9:197、1:21、2:2、6:2）；`MaxDuration` 197/300（全 3.0）；`SousMobile` 83 种（Fx_tourelle1_tir_01 75、Bloc_Moteur_2 32、Bloc_Moteur_1 28、Fx_Tir_02 20、Fx_tourelle2_tir_01 11、Fx_Tir_01 11、FX_Fumee_Missile 10…） |
| `TActionCall` | 57 | `Action` 29 种 TRAN：FX_Tir_ObusHE 11、FX_Prod_Batiment_Base_Smoke_33_Call 9、FX_Vehicule_Dest02_Fire 6、FX_Tir_Rocket_Katyusha 5、FX_Binder_Deplacement_Chenilles 2，其余 24 种各 1；含大量非 FX 名（Typeface3D_Default、Zoom34、Zoom3ForWG、Zoom2ForWGandUpper、Zoom1、Typeface3D_Bold、Scene_3D_Principale、LayerArray_Labels、MaterialVisionCircle、MultiRenderTypeMaterialPack_CampWithDistAttenuation、LevelBuildStateGeoDatabaseProxy、IngameCameraMoverHelperProxy…） |
| `TSimultaneousAction` | 8 | 8/8 都是 `Actions` 长度 2，共 16 条 → 16 个 LaunchEffet；全库 10 个 TSimultaneousAction = 8 被本类 + 2 被 LaunchEffet.EffetToLaunch 指 |

**1:1 目标独占性（必须记住）**：365 个目标去重 = 365，逐目标统计其**全库所有** ObjectReference 入边=1，365/365；无共享、无多处引用。按目标类入边也互相排斥：LaunchEffet 477 = 本类 300 + TFiringHappening 161 + TSimultaneousAction.Actions 16；TActionCall 329 = LaunchEffet 侧的 236 个不同目标 + 本类 57 + TBombHappening 34 + TSimultaneousAction.Actions 2（236+57+34+2=329）；TSimultaneousAction 10 = 本类 8 + LaunchEffet 2。

## 5. T-34 链（#81182 等，全部核对）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28611
  └ Depiction → TTimelyReceiverFactoryCarrier #41578
    └ DepictionTemplate → TDepictionTemplate #53658   (Actions[11], 3 个开火复合 + 8 个直接本类)
      └ Actions['weapon_effet_tag1','tir','1'] → TCompositeHappening #59858 (73 模板)
          ├ SubHappenings[0] → TSequencingActionHappening #81182
          │   └ ActionDescriptor → #94119 TActionDescriptorLaunchEffetOnSousMobile
          │       ├ SousMobile = "Fx_tourelle1_tir_01"
          │       ├ MaxDuration = 3.0
          │       ├ LocalVariables [9] = #102817,#102818,#102819,#102820,#102833,#102822,#102823,#102834,#102825
          │       └ EffetToLaunch → #102835 TActionCall
          │           ├ Action = TRAN[166] FX_Dest01_Batiment_Base_33_100_Call
          │           └ NamedParams [13]
          └ SubHappenings[1] → TSoundHappening #81412 (SoundDesc #94350, SoundDescLR #94351)
```

`#81182` 的直接父是 **13 个 TCompositeHappening**、模板可达 **134**；`#94119` 的全库入引用只有 `#81182` 的 1 条；但 `#102835` 被 **3 个 LaunchEffet**（#94119/#97928/#97933）共享、可达 **136 个模板**。`#94119` 的 9 个 LocalVariables：`parShotOnGround` #102817、`parDestination` #102818、`parTravelDuration` #102819、`parShotCount` #102820、`parWaitBetweenShot` #102833、`parInitialShotDelay` #102822、`parImpactOnGround` #102823、`parInitialSpeed` #102834、`parTerrain` #102825。

### 5.1 T-34 的 8 个直接 seq 值（Actions → 本类）

| Actions 键 | seq id | ActionDescriptor（目标类/id） | 目标摘要 |
|---|---:|---|---|
| `[Fx_Cadavre_OnCrash]` | #59003 | `TActionCall` #81186 | Action `MultiRenderTypeMaterialPack_CampWithDistAttenuation`；LocalVariables[1] #94124；NamedParams {parScaleFactor→#94124} |
| `[Fx_Cadavre_Fire]` | #59004 | `LaunchEffet` #81187 | SousMobile `FX_Stress_01`；EffetToLaunch #94125 TActionCall；LocalVariables[1]；无 MaxDuration |
| `[Fx_Cadavre_Sticker]` | #59005 | `TActionCall` #81188 | Action `LevelBuildStateGeoDatabaseProxy`；无 NamedParams / LocalVariables |
| `[Stress_1,fumee_bateau]` | #59006 | `LaunchEffet` #81189 | SousMobile `FX_Stress_01`；EffetToLaunch TSimultaneousAction #94126；LocalVariables[1] |
| `[Stress_1,fumee_noire]` | #59007 | `LaunchEffet` #81190 | SousMobile `FX_Stress_01`；EffetToLaunch TSimultaneousAction #94127；LocalVariables[1] |
| `[Stress_2,fumee_bateau]` | #59008 | `LaunchEffet` #81191 | SousMobile `FX_Stress_02`；EffetToLaunch TSimultaneousAction #94126；LocalVariables[1] |
| `[Stress_2,fumee_noire]` | #59009 | `LaunchEffet` #81192 | SousMobile `FX_Stress_02`；EffetToLaunch TSimultaneousAction #94127；LocalVariables[1] |
| `[fx_deplacement]` | #59046 | `TSimultaneousAction` #81221 | Actions=[#94149 LaunchEffet→TActionCall #102863 @ `FX_Fumee_Chenille_G1`, #94150 LaunchEffet→同一 #102863 @ `FX_Fumee_Chenille_D1`]；776 模板 |

这些直接 seq 的共享：#59003–#59009 **各 1,833 个模板**；#59046 **776**。

### 5.2 T-34 的 3 个开火复合键（其中 2 个内含本类）

- `[weapon_effet_tag1,tir,1]` → `TCompositeHappening #59858`（73 模板）→ [0] 本类 #81182 + [1] `TSoundHappening #81412`。
- `[weapon_effet_tag2,tir,1]` → `TCompositeHappening #59859`（70 模板）→ [0] 本类 **#81760** + [1] `TSoundHappening #81412`；#81760 → #94674 LaunchEffet（SousMobile `Fx_tourelle1_tir_01`、MaxDuration 3.0、LocalVariables[9]）→ #103352 TActionCall（Action TRAN[174] `FX_Prod_Batiment_Base_Gyro_Call`）。#81760 直接父 11 个复合、模板可达 134。
- `[weapon_effet_tag3,tir_c,1]` → `TCompositeHappening #59002`（219 个模板 / 220 条引用）→ `TFiringHappening #81184` + `TSoundHappening #81185`，**不含本类**。

> 所以 T-34 链上一共有 **10 个** `TSequencingActionHappening`（8 个直接 Actions + #59858 里的 #81182 + #59859 里的 #81760）。`#59858`/`#59859`/`#59002` 的模板数来自本轮反向 BFS（#59002 为 219 个不同模板；TDepictionTemplate 深档按引用条数记为 220）。

## 6. 共享 / 坑（按影响排序）

1. **它不是列表**：365/365 只有 `ActionDescriptor` 一个 ObjectReference；没有 List、时间、顺序字段。别加 `SubHappenings` / `Actions` / `MaxDuration` 之类的属性（check 会报未声明属性）。并行用目标 `TSimultaneousAction`，多 happening 用父 `TCompositeHappening`。
2. **壳共享极重**：#59003–#59009 各被 1,833 个模板 Actions 直接引用；#59046 776、#59010 483、#59088/#59089 404、#73876 300；#81182 被 13 个复合 → 134 个模板，#81760 被 11 个复合 → 134 个模板。改 #81182 的指针或任何共享壳都会改动一片模板。
3. **目标 1:1 ≠ 子树私有**：#94119 只有 #81182 一个入引用，但 #94119.EffetToLaunch #102835 被 #94119/#97928/#97933 三个 LaunchEffet 共享、可达 136 个模板；#94119 的 9 个 LocalVariables 也在其它 descriptor 复用；`#102820 parShotCount` 等 TPinnableValue 高度共享。clone 壳不够，凡要改的下级对象都要 clone。
4. **不要造共享目标**：原版 365 个目标全部只被自己的壳引用（总入度 1）；没有两个壳共用一个 ActionDescriptor 的样本。共享是否已被引擎支持、会不会造成 ActionInstance 状态/计时冲突，未测（TSAH-T2）。
5. **不要找错改值对象**：`MaxDuration`、`LocalVariables`、`SousMobile`、`EffetToLaunch` 在目标 LaunchEffet 上；`Action`、`NamedParams` 在 TActionCall 上；`Actions`、`LocalVariables` 在 TSimultaneousAction 上。`MaxDuration` 在 300 个 LaunchEffet 中只有 197 个有（全 3.0），另 103 个没有。
6. **35 个不在模板下**：13 个顶层无父 `TCompositeHappening` 根（#113315 等 15 个根）内的 LaunchEffet；21 个在 `TMimeticWorldDescriptor #113619` 的 impact 世界（TImpactHappening #113623/#113629 → TSelectHappening）内；1 个完全孤儿 #113870（top=True）→ #113871 TActionCall。只有 330/365 可从模板到达。
7. **top=True 不可靠**：27/365 本类 top=True（含孤儿 #113870、14 个 impact 壳 #113630–#113647；7 个 TSelectHappening 子树下的 seq 是 top=False）；`TCompositeHappening` 741/742 top=True，但 `TDepictionTemplate` 0/5,175 top=True。TOPO 标志含义未解，不要用它判断“是否被引用/能不能删”。
8. **Action 不全是 FX**：57 个直接 TActionCall 的 29 种 TRAN 中 24 种各 1 次，含字体/相机/场景/代理（Typeface3D_Default、Zoom34/3/2/1、Scene_3D_Principale、LayerArray_Labels、IngameCameraMoverHelperProxy、MaterialVisionCircle、LevelBuildStateGeoDatabaseProxy…）。这些名可能在别的全局上下文才有意义；做单位开火/残骸特效优先从 T-34 链 clone，不要随便替换成陌生 TRAN。
9. **没有负样本**：原版不存在 ActionDescriptor 缺省/空/悬空/指向非 ActionDescriptor 的对象（365/365 有效且类正确）。删字段/错类/坏 id 的失败形态（加载报错、崩溃、静默 no-op）未知（TSAH-T3）。
10. **克隆工具不覆盖**：`core/deep_clone.py` 的 `CLONE_CLASSES`（12 类）没有 `TSequencingActionHappening`、`TCompositeHappening`、`TDepictionTemplate`、`TActionCall` 或 LaunchEffet；`Project.clone_module` 只深拷贝 JSON props，引用仍共享。用 deep_clone/unit_editor 克隆 T-34 时，这条动作链仍指原版；必须手动逐层 clone（当前 project.json 中已有 `tsequencingactionhappening_81182` 等 206 个模块）。
11. **本类的 365 只是 gfx everything.ndfbin 口径**：`docs/SCRIPTING.md` §2 里 `pc/ndf/patchable/scenario/<地图>/ndfscripting.ndfbin` 也有同名类作顶层动作根（如 #51→#63→#73 链，Action=`VFX_Bank`）；那批地图对象不在本库也不在这 365 个内，本次未重算。
12. **中文名别误导**：旧 labels 有“序列动作事件 / 序列动作表 / 顺序动作壳”。按数据与 RTTI，KB 建议用“**序列动作壳（Sequencing 单动作 happening）**”，并明确它不是顺序列表。

## 7. 实验规格（全部 not_run，详见 JSON）

| id | 改法 | 预期 / 目的 |
|---|---|---|
| TSAH-T1 | clone T-34 tag1 链（#59858/#81182/#94119/#102835 + 9 LV）；把 clone 壳的 ActionDescriptor 换成带自身 LocalVariables 的 clone TActionCall（如 clone #102835 并把 TPinnableValue 也复制到 TActionCall.LocalVariables） | 验证壳对 LaunchEffet / ActionCall 是否一视同仁；若开火仍出 FX，动作语义全在目标类 |
| TSAH-T2 | clone 新壳/新模板，但 ActionDescriptor 仍指原 #94119（两壳共用一个目标） | 验证 1:1 是否运行时约束；两模板是否都能开火、计时/状态是否互相污染 |
| TSAH-T3 | 只在实验草稿：A 删 ActionDescriptor；B 改指 TCompositeHappening/悬空 id；C 改指 TPinnableValue | 求失败形态（schema 报错/崩溃/静默 no-op）；原版无样本 |
| TSAH-T4 | clone #81182→#94119：A MaxDuration 3.0→0.2；B 给本类加 MaxDuration（应报未声明）；C 把 #81221 TSimultaneousAction 拆成两个壳放父 Composite | 证明时长/变量在目标、自定义壳无时序；顺便看父 Composite 的顺序是否有语义 |
| TSAH-T5 | clone #59003→#81186 链到新键 [weapon_effet_tag9,tir,1]，把 Action 换成 FX_Tir_ObusHE，挂克隆 T-34 | 直接 TActionCall 能否当开火特效；是否必须有 LaunchEffet 的 SousMobile/MaxDuration |

## 8. 证据与来源（摘要；完整版在 JSON）

- `data/reports/schema_reference.json`：objects=365，唯一 prop `ActionDescriptor` ObjectReference，used/total=365/365，fill=1.0。
- 独立只读重算 `core/ndf.py` + `core/ndf_explore.Model`：126,019 对象 / 375 类；class_id 57；PROP id 334；365/365 签名 `('ActionDescriptor',)`；目标 300/57/8；365 个目标去重 365、全库入度各 1；入边 18,131/416/66/12，2,636 父，364 目标；330/365 模板可达；3,019/5,175 模板含本类；27 top=True；RTTI 与文本 WSD 佐证。
- `docs/modules/03-visual.md` §TSequencingActionHappening / §TCompositeHappening / T-34 链；`docs/SCRIPTING.md` §2.1、§2.3；`docs/UNIT_AUTHORING_GUIDE.md` §3.7 / 附录 B；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/GENERALS_TO_RD.md` L93。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/effects.md` 与 `visuals.md` **查过但不含本类名**，只给 `parPower`/`parShotCount`/`FluidFriction` 等特效参数语义；`.../tutorials/weapons/weapon-editor.md` 只有 UI 词 *Happening Composite / Firing sound / Firing effect*。`web_search` 对 `TSequencingActionHappening` 无命中；SAGE（EA 引擎）无关。`archive/research/rd_mod-src/.../Type_85_IIA_CHI.unit.wsd` L372/L505 及 `.../weapons/.../aps.py` 有实际文本/工程用法。`archive/shelved/reverse_engineering/re_rtti.txt` L2279/L3733/L3874/L6146/L6173/L9263 证明 `Sequencing` 子系统与实例类存在。
- 社区链接（仅背景，无本类）：[TK3600 cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)。

## 9. 未决（open_questions）

- **运行语义**：“Sequencing” 是 RTTI 命名空间确定；单 ActionDescriptor 是一次性执行、延迟、每帧 tick、按父节拍？未测。它自身无时间/顺序字段，是否与父 Composite 的某个子 happening 等价，未知。
- **1:1 目标独占性**是引擎硬约束还是数据/导出约定？共享目标会不会状态冲突（TSAH-T2）未知。
- **孤立/顶层子树**：#113870（top=True，无父）→ #113871 TActionCall（`FX_Binder_Deplacement_Chenilles`）用途？15 个无父顶层 TCompositeHappening 根（13 个壳 + 声音）和 TMimeticWorldDescriptor #113619 的 4 键冲击世界如何被加载/触发？未知。
- **top 标志语义**：27/365 本类 top=True；`TDepictionTemplate` 0/5,175 top=True，`TCompositeHappening` 741/742 top=True；原因未解，不能当有效/引用标志。
- **MaxDuration 默认值**：103/300 个 LaunchEffet 没有 MaxDuration；默认生命周期/单位（秒?）未知。
- **负样本失败形态**：缺 ActionDescriptor、悬空 id、错类的加载期/运行时表现未知（TSAH-T3）。
- **非 FX Action 的含义**：57 个直接 TActionCall 的 24 个一次性 TRAN（字体、Zoom、Scene、LayerArray、代理等）在单位模板里做什么，未逐个解。
- **地图脚本同源语义**：`ndfscripting.ndfbin` 的 32 对象样例中本类作顶层动作根，是否与单位 happening 同语义未测（这批不在 365 内）。
- **挂点与并行**：SousMobile 83 种名字由骨架提供，缺挂点/拼错失败形态未知；TSimultaneousAction 的 2 条 Actions 是否严格同时、是否受 LocalVariables 影响，未测。
