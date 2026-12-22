# TApparenceModelModuleDescriptor · 外观模型模块表

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-apparence` · 状态 **needs_test** · 置信度 **确定**（结构/计数；部分字段语义只有社区释义，未见游戏内实测）
>
> 机器可读版：`data/modules/deep/TApparenceModelModuleDescriptor.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读解析）+ `data/reports/schema_reference.json`；本次用只读 Python 重算全部计数、交叉表与目标类。未启动游戏。

## 0. 一句话

**单位外观的总入口**：`ControllerName` 选引擎外观控制器，`Depiction` 经 `TTimelyReceiverFactoryCarrier → TDepictionTemplate → TDepictionDescriptor → TResourceMultiMaterialMesh` 给出整套 LOD/残骸/骨骼算子/开火动作；另有 `PickableObject` / `GameplayBBoxBoneName` / `DefaultVisibility` 几个 gameplay 小开关，以及 47 条**不经 Depiction** 的 `GfxDescriptor` 支路（46 个 FOB 关卡建造预览 + 1 个 UnitBarycentre）。

**2,263 个实例 / 7 个声明属性 / 2,240 个去重父对象**：1832 个 `TUniteAuSolDescriptor` 主单位、384 个 `TUniteDescriptor` 特效实体（360 导弹 + 24 烟雾/火焰）、23 座 FOB（每座 2 个模块，经 `TModuleSelector`）、1 个 `TUniteDescriptorBarycentre`。全部实例都恰好被引用一次（无共享入引用、无孤立实例）。

## 1. 在对象图里的位置

```text
单位.Modules["ApparenceModel"] --TApparenceModelModuleDescriptor #28611
  ├ ControllerName "MainApparenceController"
  ├ Depiction → TTimelyReceiverFactoryCarrier #41578
  │    └ DepictionTemplate → TDepictionTemplate #53658
  │         ├ DepictionAlternatives[6] → TDepictionDescriptor #70657..#70662
  │         │      └ MeshDescriptor → TResourceMultiMaterialMesh #87908..#87910
  │         ├ Selector → TWreckageAndLodSelector #58999（全库 1832 模板共用）
  │         ├ Operators[8]（SetToPose / Turret×2 / StateDBWriter / ChassisPorting / CaterpillarTrack / MovementFX / MovementSound）
  │         └ Actions[11]（[weapon_effet_tag1,tir,1] → …；残骸/烟尘/移动…）
  ├ PickableObject true
  ├ GameplayBBoxBoneName "Chassis"
  └ DefaultMultiRenderTypeMaterialPack → TRAN[90] CommonTexture_MotherCountryFlag_CHI
```

- **模块如何被挂上**：`TUniteAuSolDescriptor.Modules`、`TUniteDescriptor.Modules`、`TUniteDescriptorBarycentre.Modules` 的 key 全部是 `ApparenceModel`（1832 + 384 + 1）；23 座 FOB 的该槽是一个 `TModuleSelector`，其 `Default`（23）和 `Selection[0].Descriptor`（23）各指向一个本类模块。合计 2263 条入引用，**每个实例恰好 1 条**。
- **`Modules` key 与 `ControllerName` 是两套名字**：所有直挂模块（包括 24 个 Smoke/Fire 模块）的 key 都是 `ApparenceModel`；`ControllerName` 才是 `MainApparenceController` / `SmokeApparenceController` / `FireApparenceController`。编者的 `link` 命令用 controller（`MainApparenceController`）。
- **谁不用它**：2204 个 `TUniteAuSolDescriptor` 中 1832 个用本模块；其余 372 个（全部有 `GroupeCombat` 槽，是步兵班）不用本类，模型走 `TGroupeCombatModuleDescriptor → GfxWeaponModels (TWeaponModelHolder) → carrier/DepictionTemplate`（`docs/NDF_DATA_GRAMMAR.md` §5.1）。`THeliApparenceModuleDescriptor` 是另一个类，见 §6。

## 2. 全库数据画像

### 2.1 声明属性与填充

| 属性 | 类型 | 填充（/2263） | 取值分布 |
|---|---|---:|---|
| `ControllerName` | TableString | 2263 | `MainApparenceController` 2239 / `SmokeApparenceController` 15 / `FireApparenceController` 9 |
| `Depiction` | ObjectReference | 2216 | 全部 → `TTimelyReceiverFactoryCarrier`；2216 个目标全不同 |
| `DefaultMultiRenderTypeMaterialPack` | TransTableReference | 2216 | 全部 TRAN[90] `CommonTexture_MotherCountryFlag_CHI` |
| `PickableObject` | Bool | 1878 | 全部 `True`；无 `False` |
| `GameplayBBoxBoneName` | TableString | 1553 | 全部 `"Chassis"` |
| `GfxDescriptor` | ObjectReference | 47 | 46 `TGfxDescriptorModifyLevelBuild` + 1 `TGfxDescriptor`；47 个目标全不同 |
| `DefaultVisibility` | Bool | 24 | 全部 `True`；无 `False` |

`Depiction` 与 `GfxDescriptor` **严格互斥**：2216 个有 Depiction 的模块没有 GfxDescriptor；47 个有 GfxDescriptor 的模块没有 Depiction。

### 2.2 父来源 × 属性

| 父对象 / 字段 | 实例 | Depiction | GfxDescriptor | Pickable | BBox | DefaultVisibility |
|---|---:|---:|---:|---:|---:|---:|
| `TUniteAuSolDescriptor.Modules["ApparenceModel"]` | 1832 | 1832 | 0 | 1832 | 1553 | 0 |
| `TUniteDescriptor.Modules["ApparenceModel"]` | 384 | 384 | 0 | 0 | 0 | 24 |
| `TModuleSelector.Default`（FOB） | 23 | 0 | 23 | 23 | 0 | 0 |
| `TModuleSelectorFilter.Descriptor`（FOB） | 23 | 0 | 23 | 23 | 0 | 0 |
| `TUniteDescriptorBarycentre.Modules["ApparenceModel"]` | 1 | 0 | 1 | 0 | 0 | 0 |
| **合计** | **2263** | **2216** | **47** | **1878** | **1553** | **24** |

- **384 个 `TUniteDescriptor` 直挂者** = 360 个 `Missile_*` 投影物/弹药实体 + 14 个 `Smoke_*` + 8 个 `Fire_*` + `WargameSmokeForTestIA` / `WargameFireForTestIA` 各 1；无 `Factory`（不进军械库）。24 个 Smoke/Fire 的 `ControllerName` 分别 15 / 9，`DefaultVisibility=True` 全在这 24 个上，且全部没有 PickableObject / GameplayBBoxBoneName。
- **BBox 缺的 710 个** = 384 个 TUniteDescriptor + 46 个 FOB 的 GfxDescriptor 模块 + 1 个 Barycentre + **279 架固定翼飞机**（264 个 `Factory=7` 陆基机 + 15 个 `Factory=12` 舰载机）。262 架直升机全部有 `Chassis`；地面/舰船单位全部有。
- **没有 Depiction 的 47 个**：46 个 FOB 的 `GfxDescriptorModifyLevelBuild`（23 座 × 2）+ 1 个 UnitBarycentre 的 `GfxDescriptor`。

## 3. 七个声明属性逐条

### 3.1 `ControllerName`（TableString，2263/2263）

向引擎注册/路由的控制器名。`MainApparenceController` 2239 个（98.9%）；`SmokeApparenceController` 15 个、`FireApparenceController` 9 个——只有烟雾/火焰特效实体用后两个。另有 23 个 FOB 的 `TModuleSelector` 也写 `MainApparenceController`（不是本类实例）。`HeliApparenceController` 属于 `THeliApparenceModuleDescriptor`，不属于本类。无空值。

**怎么改**：普通单位保持 `MainApparenceController`。别把 `Modules` 的 key `ApparenceModel` 写到这里，也别把 smoke/fire 的 controller 套给普通单位（未测，但名字与分布都指向专用控制器）。写错预期模块不注册/无外观。

### 3.2 `Depiction`（ObjectReference，2216/2263）

主外观链入口 → `TTimelyReceiverFactoryCarrier`。2216 个目标 carrier 全不同；继续走 `DepictionTemplate` 得到 **2212 个**不同模板——只有 4 个模板各被 2 个 app 模块共享，**全部是烟雾特效**（见 §11 证据）。这 2216 个 carrier 的入引用**只有**本字段（没有 TWeaponModelHolder/Halo/GfxFumigene 用它们）；app 模板也不被 carrier 之外的对象直接引用。

**怎么改**：换整套外观必须逐层克隆 module → carrier → template → 6 个 `TDepictionDescriptor` → 3 个 `TResourceMultiMaterialMesh`（见 §7）。只改 module 的指针 = 换用供体的整条链；只改 high 的 MeshDescriptor 时 mid/low/wrecked* 还是旧模型。T-34：`#28611.Depiction → #41578 → Template #53658`。

### 3.3 `DefaultMultiRenderTypeMaterialPack`（TransTableReference，2216/2263）

多渲染类型材质包（TRAN 表项），只出现在有 Depiction 的 2216 个模块上。**2216 个全是同一个 TRAN[90] `CommonTexture_MotherCountryFlag_CHI`**；全库引用 TRAN 90 的只有这 2216 条。同名字段在 `TWeaponModelHolder` 全 `FIN`（372/372）、在 `TGfxLevelBuildGeoDatabaseModification` 全 `JAP`（46/46）→ 每个类固定一个与单位/阵营无关的值，**高度疑似占位/默认值**；RDA 的 T-34 也是 CHI。

**怎么改**：别当真实国旗/涂装。要验证在克隆体上换 TRAN 88（RDA）或 FIN 看画面变不变；预期很可能无变化。不要就地改——全库共用一个值。

### 3.4 `PickableObject`（Bool，1878/2263）

社区字段释义（field_docs）：『是否可被鼠标拾取』。现有数据**只有 True**：1832 个 TUniteAuSolDescriptor 主单位全写 True，46 个 FOB 的 GfxDescriptor 模块也写 True；**385 个缺省** = 384 个 TUniteDescriptor 特效实体 + 1 个 UnitBarycentre。无 False。

**怎么改**：普通战斗单位保留 True。改成 False / 删字段预期 3D 点选失效（是否还能从 UI 列表选未测）；缺省究竟等价 False 还是引擎默认值，数据没有反例。

### 3.5 `GameplayBBoxBoneName`（TableString，1553/2263）

社区释义：『用于选中/碰撞的骨骼名』——gameplay 包围盒/点选体采用的骨骼名。有值者 **1553/1553 全是 `Chassis`**。缺省 710：384 个 TUniteDescriptor + 46 个 FOB GfxDescriptor 模块 + 1 个 Barycentre + 279 架固定翼飞机（264 个 Factory=7 + 15 个 Factory=12 舰载机）。262 架直升机全部有；全部地面/舰船单位也有。T-34 骨架文档把 `chassis` 列为 #0 根骨（`docs/T34_BONE_HIERARCHY.md`，全小写）——数据里写 `Chassis`（首字母大写），大小写敏感性未验证。

**怎么改**：只能写模型骨架里存在的骨名。换新模型若没有 `Chassis`：删字段/换骨名的后果未知（未测）。想验证语义可用 `tourelle_01` 做实验。固定翼本来就不写，不要乱补。

### 3.6 `GfxDescriptor`（ObjectReference，47/2263）

另一条**不走网格 LOD** 的图形描述符入口，只给 47 个无 Depiction 的模块：

- **46 个 → `TGfxDescriptorModifyLevelBuild`**：FOB 的关卡建造/放置预览。23 座 FOB 的 `Modules["ApparenceModel"]` 都是一个 `TModuleSelector`（ControllerName=`MainApparenceController`）：`Default` → 同时有 `LevelBuildStateGeoDatabaseModification` + `LevelBuildGeoDatabaseModification` 的模块（23 个）；`Selection` 唯一过滤器（Condition `TModuleSelectorCondition_ParamEquals_Integer{ParamId:11, ParamValue:2}`，23 个共用对象 #47303）→ 只有 `LevelBuildGeoDatabaseModification` 的模块（23 个）。Geo 目标形如 `SymbolName="ANZ_BatimentDepot"`、`Descriptor → TUnitLevelBuildViewDescriptor #94082`、`DefaultMultiRenderTypeMaterialPack`。
- **1 个 → `TGfxDescriptor`**：`_ShortDatabaseName = GfxFeedbackPrincipal_Batiment`，给 `UnitBarycentre #114238`（TUniteDescriptorBarycentre，只有 4 个模块：Flags / Position / ApparenceModel #114241 / MouvementHandler_BarycentreModuleDescriptor）。其 `GfxDescriptorPorteur = #18535`（`GfxPorteurBatiment`）。

**怎么改**：普通单位不要用！它不指向 `TResourceMultiMaterialMesh`。FOB 改建造预览要同时看 Default 与 ParamId 11==2 分支；参数 11 的精确含义未知（rd_mod 的 WEAPON_TARGET_SYSTEM.md 也只记录了它有 1/2 两阶段、未定名）。

### 3.7 `DefaultVisibility`（Bool，24/2263）

社区释义：『模型默认可见性』。**只有 24 个 Smoke/Fire 模块上出现，全为 True**（15 + 9）；其余 2239 个全部缺省。无 False。

**怎么改**：别给普通单位乱加（可能默认隐藏模型，未测）；给烟雾/火焰改 False 预期让效果默认不可见（未测）。数据里没有 False，不要把『缺省』当作『False』的实证。

## 4. Depiction 链每一环的分工（T-34 实测）

| 层 | T-34 对象 | 关键数据 / 作用 |
|---|---|---|
| 模块 | `TApparenceModelModuleDescriptor #28611` | MainApparenceController；Depiction #41578；Pickable True；BBox Chassis；MaterialPack TRAN90 |
| 载体 | `TTimelyReceiverFactoryCarrier #41578` | 只有 `DepictionTemplate → #53658`；入引用仅 #28611。社区/旧档称『延迟加载壳（外观入口）』，作用是让模块、武器、光环、烟雾共用同一种指向模板的壳 |
| 模板 | `TDepictionTemplate #53658` | `DepictionAlternatives[6]` + `Selector #58999` + `Operators[8]` + `Actions[11]`；入引用仅 #41578 |
| 选择器 | `TWreckageAndLodSelector #58999` | HighMidLimit 20000 / MidLowLimit 45000 / WreckedHighMidLimit 10000 / WreckedMidLowLimit 25000；keys high/mid/low/wreckedhigh/wreckedmid/wreckedlow。**全库 1832 个模板共用** |
| 描述符 | `TDepictionDescriptor #70657…#70662` | high/mid/low/wreckedhigh/wreckedmid/wreckedlow；各只被 #53658 引用 1 次；AdditionalMaterialTags #18565（空标签） |
| 网格 | `TResourceMultiMaterialMesh #87908/#87909/#87910` | `#87908 …/RDA/T-34/T-34.Ase2NdfBin`；`#87909 …/T-34_MID/T-34_MID…`；`#87910 …/LODS/T-34_LOW…`；UsefulnessMask 全 262146；各 refcount=2（live+wrecked 共用） |

- **`TTimelyReceiverFactoryCarrier`**：只包 1 个 `DepictionTemplate`。全库 2968 个 carrier 中 2216 个被本类用；另分别有 372/372/370 次引用来自 `TWeaponModelHolder.GfxWeaponModel/GroupDepiction/GfxSecondaryWeaponModel`、5 次来自 `THaloModuleDescriptor.Depiction`、1 次来自 `TBaseUniteConstantes.GfxFumigene`（次数不是去重 carrier 数）。**本类的 2216 个 carrier 只被本类引用，互不共享**。
- **`TDepictionTemplate`**：LOD 备选 + Selector + 骨骼 Operators + 字符串键 Actions + 可选 SubDepictions/SubDepictionGenerators/Constants。T-34 的 6 个 selectorId 与 6 条 `DepictionAlternatives` 一一对应。
- **`TDepictionDescriptor`**：`SelectorId`（与 Selector key 匹配）+ `MeshDescriptor` + `DisabledOperators` + `AdditionalMaterialTags` + `RequireOthersSkeleton`。T-34 high 不 disable；mid 11 个；low 14 个；wrecked 各 14 个；6 条 high/mid/low 与 wrecked 分别复用同一 mesh。
- **`TResourceMultiMaterialMesh`**：`FileName`（`.ase2ndfbin`）+ `UsefulnessMask`（数据上 262146）。**改 FileName 只是指针；网格本体须另行进 `mesh_all.spk`**。
- **Operators / Actions**：不在本类字段里，但在 `Depiction` 的 template 上，决定『会不会动 / 会不会开火冒烟』。T-34：8 个 Operators（`TCosmeticSetToPoseOperatorDesc #58991`、`TCosmeticTurretOperatorDesc #59082/#58993`、`TCosmeticStateDBWriterOperatorDesc #59334`、`TCosmeticChassisPortingDesc #59083`、`TCosmeticCaterpillarTrackOperatorDesc #59042`、`TCosmeticMovementFXOperatorDesc #58997`、`TCosmeticMovementSoundOperatorDesc #59203`）；11 条 Actions 键为 `weapon_effet_tag1/tir/1`、`weapon_effet_tag2/tir/1`、`weapon_effet_tag3/tir_c/1`、`Fx_Cadavre_OnCrash|Fire|Sticker`、`Stress_1|2 × fumee_bateau|noire`、`fx_deplacement`。

### 4.1 47 个其他外观：GfxDescriptor 支路

```text
Building_FOB_ANZ #20835
└ Modules["ApparenceModel"] → TModuleSelector #34313 (ControllerName MainApparenceController)
   ├ Default → TApparenceModelModuleDescriptor #47209 → GfxDescriptor #58909
   │             └ TGfxDescriptorModifyLevelBuild {LevelBuildStateGeoDatabaseModification #81096, LevelBuildGeoDatabaseModification #81097}
   └ Selection[0] = TModuleSelectorFilter #47208 {Condition #47303: ParamId 11 == 2}
         → Descriptor → TApparenceModelModuleDescriptor #58908 → GfxDescriptor #81095
             └ TGfxDescriptorModifyLevelBuild {LevelBuildGeoDatabaseModification #94081}
```

- 23 座 FOB：`Building_FOB_ANZ/CAN/CHINE/CZ/DK/FIN/FR/HOL/ISR/ITA/JAP/NK/NOR/OTAN/POL/RDA/RFA/ROK/SA/SWE/UK/Varsovie/YUG`。均 1 个 Selection、同一条件对象 #47303。
- 23 个 Default 的 Gfx 目标都有 State+Geo 两份；23 个 filter 目标只有 Geo。这是数据上的阶段差异（含义未测）。
- `UnitBarycentre #114238`：4 个模块（Flags / Position / ApparenceModel #114241 / MouvementHandler_BarycentreModuleDescriptor）；ApparenceModel 只有 ControllerName + GfxDescriptor=#113507（`TGfxDescriptor._ShortDatabaseName=GfxFeedbackPrincipal_Batiment`）。它没有 ClassNameForDebug；GfxDescriptorPorteur=#18535。

## 5. 24 个 Smoke/Fire 与 384 个特效实体

`TUniteDescriptor` 直挂的 384 个模块 = 360 `Missile_*` + 14 `Smoke_*` + 8 `Fire_*` + 2 `Wargame*TestIA`。它们都有 Depiction；都 **没有** PickableObject / GameplayBBoxBoneName；没有 Factory。24 个 Smoke/Fire 额外 `DefaultVisibility=True`，ControllerName 分别 15 / 9。例：`Smoke_Fumi152mm #94132 → ApparenceModel #102853（SmokeApparenceController，Depiction #108468）`；`Fire_Incendie #34434 → #47340（FireApparenceController，Depiction #59030）`。

这类实体的 `Depiction` 一般链到特效模型/粒子网格；与普通单位外观的差别主要在 controller 与访问开关，结构相同。导弹示例：`Missile_MILAN #94405 → ApparenceModel #103217 → Depiction #108483`（MainApparenceController）。

## 6. THeliApparenceModuleDescriptor 关系

- 1 个实例 **#30805**，仅 1 个字段 `ControllerName = HeliApparenceController`；无出引用、无其它字段、无 ClassNameForDebug。
- 被 **262 个 `TUniteAuSolDescriptor.Modules["HeliApparence"]`** 引用（Factory 11→167、10→45、3→42、12→8）。这 262 架**同时都有普通 ApparenceModel**（MainApparenceController，有 Depiction；例 `Unit_A109_CM_ITOW_ITA #20295 → ApparenceModel #30797 → carrier #43698 → template #55619`，Operators 含 `TCosmeticRotorPortingDesc`）。
- 262/262 个直升机模板都含 `TCosmeticRotorPortingDesc`；非直升机 AuSol 0/1570。也就是说**旋翼动画本就在普通 Depiction 模板里**，HeliApparence 的独立作用完全未知。

**旧浅层档**称它是『直升机专用外观的单实例标记』，只是单字段 + 262 家共用 + 全部另有 ApparenceModel 的推断；是否管旋翼/起落架/某类音效，未实测（见 §10 实验 T-APP-09）。不要把它当本类的替代/父类；若给新直升机抄模块，保留原 #30805 的共享引用（或原样带过去）即可，别就地改名它。

## 7. 拼装：什么可以共享、什么必须克隆

**核心原则**：`unit_editor.py clone-module` 只深拷贝对象自己的 props，**引用仍指向原对象**（`core/unit_model.py` 注释明说）。`core/deep_clone.py` 的 `CLONE_CLASSES` 虽然列了 `TApparenceModelModuleDescriptor`，却**没有** `TTimelyReceiverFactoryCarrier / TDepictionTemplate / TDepictionDescriptor / TResourceMultiMaterialMesh` 等，所以用它深克隆单位也会保留整条原外观链。要让新单位独立换外观，必须逐层克隆。

| 对象（T-34 例） | T-34 数据上的共享 | 处理 |
|---|---|---|
| app 模块 `#28611` | 仅被 #19914 引用 1 次 | 要新单位/新外观就 clone 本模块 |
| carrier `#41578` | 入引用仅 #28611 | 想让外观独立，clone carrier 并把 `Depiction` 指向它 |
| template `#53658` | 入引用仅 #41578 | 要改 DepictionAlternatives/Selector/Operators/Actions，clone template |
| selector `#58999` | **1832 个模板共用** | 不要改；要改阈值/ key 先 clone |
| 6 个 `TDepictionDescriptor` `#70657..#70662` | 各只被 #53658 引用 1 次 | 改 selectorId/禁用算子/mesh 指针前 clone（6 条全改/重接） |
| mesh `#87908/#87909/#87910` | 各被 2 个 descriptor 共用（live+wrecked 同一档） | 改 FileName 前 clone；同时改 high+wreckedhigh 两条指针 |
| Operators（8 个） | 全部被多个模板共享（51～1832 个引用） | 必须 clone 目标对象后再改；不能就地把 operatorId/bone 改掉 |
| Actions（11 个 happening） | 全部被多个模板共享（70～1833 个引用） | 同上；连目标 happening/TActionCall/LocalVariables 一起 clone |
| `AdditionalMaterialTags #18565` | 全库仅 4 个 tag 对象之一，共享 | 不要改；要不同 tag 就 clone |
| MaterialPack TRAN[90] `CHI` | 2216 个模块共用 | 只是引用常量，不能 clone“TRAN”；换值仅在克隆模块上试 |

**T-34 共享实测计数**（总引用数，含 T-34 本身）：

- Operators：`#58991` 1832，`#59082` 479，`#58993` 409，`#59334` 384，`#59083` 500，`#59042` 776，`#58997` 1263，`#59203` 51。
- Actions：`#59003…#59009` 各 1833（7 个）；`#59858` 73，`#59859` 70，`#59002` 220，`#59046` 776（11 个全部多模板共享）。
- 另：`Selector #58999` 1832 个模板共享；`#18565` 空标签被绝大多数模板引用。

### 7.1 操作步骤（editor / 手工剧本）

1. 以 T-34 的 `tapparencemodelmoduledescriptor_28611` 为底克隆（`data/editor/project.json` 已导入整条链，对象 id 为 `tapparencemodelmoduledescriptor_28611`、`ttimelyreceiverfactorycarrier_41578`、`tdepictiontemplate_53658`、`tdepictiondescriptor_70657`…、`tresourcemultimaterialmesh_87908`…）。
2. 逐层 clone：module → carrier → template → 6 个 descriptor → 3 个 mesh（要改的 operator/action 目标也逐个 clone）。
3. 重接：`g_app.Depiction → g_carrier`；`g_carrier.DepictionTemplate → g_template`；`g_template.DepictionAlternatives → 6 个 g_desc`（保持 high/mid/low/wreckedhigh/wreckedmid/wreckedlow 的 SelectorId）；每个 g_desc.MeshDescriptor → 对应 g_mesh。简例：`unit_editor.py clone-module tapparencemodelmoduledescriptor_28611 --id g_app`、`clone-module ttimelyreceiverfactorycarrier_41578 --id g_carrier`、`set g_app Depiction '@g_carrier'`。
4. 接回单位：`unit_editor.py link Unit_GuideTank MainApparenceController g_app`（controller 用 `MainApparenceController`；不是 `ApparenceModel`）。同 controller 重复只触发 validate warning，不会阻止；先替换/删掉旧槽，别留两个。
5. 想换 LOD 阈值：clone `#58999`，改 `HighMidLimit` 等，再 `g_template.Selector → g_sel`。不要动原 selector。
6. 只改数值不动外观：不用碰本模块；`TResourceMultiMaterialMesh.FileName` 指向的 `.ase2ndfbin` 本体必须另行进 `mesh_all.spk`，否则只是纸面数据。

## 8. 坑（务必读）

1. **浅克隆/深克隆都不复制外观链**：只 clone 模块，`Depiction` 还是原 carrier；只 clone template 不 clone operator/action，改一处会波及几百～1832 个模板。必须按链逐层 clone。
2. **T-34 的 high+wreckedhigh 共用一个 mesh、mid/wreckedmid 共用一个、low/wreckedlow 共用一个**；只改 high 的 descriptor/mesh 会让 live 与 wrecked 不一致或一起变。先 clone mesh，再同时改两条 descriptor。
3. **Selector #58999 是全库 1832 个模板共用的单例**；`AdditionalMaterialTags #18565` 也共享；切勿就地改。
4. **47 个无 Depiction 不是坏数据**：46 个 FOB 的 `GfxDescriptorModifyLevelBuild`（State+Geo / 仅 Geo，ParamId 11==2 的 filter 选后者）+ 1 个 UnitBarycentre 的 `GfxFeedbackPrincipal_Batiment`。普通单位外观必须走 Depiction。
5. **`Modules` key 与 `ControllerName` 别混**：所有直挂模块的 key 都是 `ApparenceModel`（含 24 个 Smoke/Fire 模块），但 controller 有 Main/Smoke/Fire 三种；FOB 槽值是 TModuleSelector（ControllerName=Main）。
6. **DefaultMultiRenderTypeMaterialPack 全 2216 = TRAN90 CHI**，且同名字段在别的类全 FIN / 全 JAP → 疑为固定占位值。不要当真实旗/涂装，不要就地改。
7. **DefaultVisibility 只在 24 个 Smoke/Fire 模块出现且全 True**；其余 2239 缺省。不要拿缺省当 False 实证，也不要给普通单位乱加。
8. **同 controller 重复只 warning 不阻止**：加模块前替换/删除旧 ApparenceModel 槽，避免两个 MainApparenceController。
9. **372 个 TUniteAuSol 没有本模块**（都有 GroupeCombat 槽 = 步兵）：走 `TGroupeCombatModuleDescriptor → GfxWeaponModels / TWeaponModelHolder`，别用本类套。
10. **BBox 骨名只见过 `Chassis`**；新模型没有此骨时删字段/换骨名的后果未知；文档骨架写 `chassis` 小写、数据写 `Chassis`，大小写敏感性未知。
11. **mesh FileName 只是路径**：资源本体不进 `mesh_all.spk` 就没有模型；路径错通常静默无模型。
12. **`DefaultMultiRenderTypeMaterialPack` 是 TransTableReference，不是对象引用**；不能在编辑器里当 `@id` 改，只能写 TRAN 名/索引。

## 9. 未决问题（open_questions）

1. `PickableObject` / `GameplayBBoxBoneName` / `DefaultVisibility` 的引擎语义只有社区整理字段名与分布旁证（`archive/shelved/bigmek_data/schema/field_docs.json`，非官方）；False/缺省是否等价、BBox 缺省怎么生成、去骨后的兜底行为均未知。
2. `DefaultMultiRenderTypeMaterialPack` 全 CHI 的原因与是否影响渲染未测；同名字段全 FIN / 全 JAP 的对照只是旁证。
3. FOB `GfxDescriptorModifyLevelBuild` 的 `LevelBuildStateGeoDatabaseModification` / `LevelBuildGeoDatabaseModification` 精确用途、`TModuleSelectorCondition_ParamEquals_Integer` 的 `ParamId 11` 语义未知（rd_mod 文档也记未定名）。
4. `THeliApparenceModuleDescriptor` 为何单独存在：262 架直升机普通模板里已经有 rotor operator；它只有 ControllerName 且无出引用，删掉/改坏会怎样完全未知。
5. 缺省字段（PickableObject 缺 385 个、BBox 缺 710 个、DefaultVisibility 缺 2239 个）的引擎默认行为无对照样本。
6. `Chassis` 与骨架 `chassis` 的大小写匹配、写不存在骨名时的回退行为未知。
7. FOB 的正式建成分支最终用哪个模型链 / 是否靠 `TUnitLevelBuildViewDescriptor` 的 proxy 解析，未追到底（超出本类）。

## 10. 实验规格（全部 `not_run`，由 lead 统一通道执行；本次未启动游戏）

| ID | 改法 | 预期 / 判断 |
|---|---|---|
| T-APP-01 | 只把 high 的 MeshDescriptor 指向 T-34 的 mid mesh；另一组全克隆 6 个 descriptor 与 3 个 mesh 后只改 high。 | 前者验证 live/wrecked 牵连；后者验证完整克隆生效、mesh 本体需进包。 |
| T-APP-02 | 克隆 #28611 后只把 Depiction 换成另一辆坦克的 carrier。 | 整套 LOD/动作随 carrier 切换 = Depiction 是唯一入口；供体不变。 |
| T-APP-03 | 克隆体 `PickableObject=True→False`；另一组删字段。 | 3D 点选失效（是否仍可从 UI 列表选待看）；False 与缺省是否等价。 |
| T-APP-04 | `GameplayBBoxBoneName`：`Chassis→tourelle_01`；再试不存在骨名 / 删字段。 | 点选命中盒/包围盒随骨骼变或静默回退；顺便验证大小写。 |
| T-APP-05 | `DefaultMultiRenderTypeMaterialPack`：TRAN 90 CHI → TRAN 88 RDA / FIN。 | 画面有变→字段有效；无变→支持占位值。 |
| T-APP-06 | T-34 克隆加 `DefaultVisibility=False`；Smoke/Fire 克隆改 False 后触发。 | 普通模型默认隐藏 / 特效初始不可见；确认字段语义。 |
| T-APP-07 | 克隆体 `ControllerName` 改错名；或把 Smoke/Fire 的改成 Main；Modules key 保持 ApparenceModel。 | 错误 controller 使模块不注册/无外观；验证按字面匹配。 |
| T-APP-08 | FOB 的 Selection 条件 `ParamValue 2→1`（或改 ParamId），对比 Default(State+Geo) 与 filter(仅 Geo)；交换两模块。 | 验证 ParamId 11 是阶段/状态；精确含义仍未知。 |
| T-APP-09 | 克隆直升机 Unit_A109_CM_ITOW_ITA #20295：删/改名 HeliApparence #30805 保留 ApparenceModel #30797；反向给 T-34 加 HeliApparence。 | 判断 THeliApparence 是否管旋翼/起落架/悬停表现或纯标记。 |
| T-APP-10 | 只 clone module/carrier/template（不 clone Operators/Actions），改 #59858 或任一 Operator。 | 消费者一起变（#58991 1832 模板、#59858 73 模板…）→ 必须逐层 clone 的实证。 |
| T-APP-11 | 单位里保留原模块再追加第二个 ApparenceModel（同 controller）。 | validate() 只 warning 不拦；游戏取哪个/是否冲突未知。 |

## 11. 证据与来源

**关键可核查证据（只读重算 `data/ndf/everything.ndfbin`）**

- 2,263 实例、7 属性；填充数：Controller 2263 / Depiction 2216 / MaterialPack 2216 / Pickable 1878 / BBox 1553 / Gfx 47 / Visibility 24。
- 入引用 2263 = 1832 TUniteAuSol + 384 TUniteDescriptor + 23 TModuleSelector.Default + 23 TModuleSelectorFilter.Descriptor + 1 Barycentre；每个实例 refcount=1、无孤立；去重父对象 2240。
- Pickable：1878 True = 1832 AuSol + 46 FOB Gfx；缺省 385 = 384 TUniteDescriptor + 1 Barycentre；无 False。
- BBox：1553 全 Chassis；缺 710 = 384 TUniteDescriptor + 46 FOB GfxDescriptor + 1 Barycentre + 279 固定翼（264 Factory7 + 15 Factory12）；262 直升机全有。
- Depiction：2216→TTimelyReceiverFactoryCarrier 全不同；2212 模板，4 个共享（111366 / 111212 / 111225 / 111269，全为烟雾特效对：Fumi81mm↔WargameSmokeForTestIA、Fumi152mm↔Fumi155mm、Fumi122mm↔Fumi120mm、Fumi105mm↔Fumi107mm）。
- MaterialPack：2216 个全 TRAN90 CHI，全库只有这 2216 条引用 TRAN90；对照 TWeaponModelHolder 全 FIN、TGfxLevelBuildGeoDatabaseModification 全 JAP。
- Gfx：46 ModifyLevelBuild + 1 GfxDescriptor；46 = 23 FOB × 2；Default 都含 State+Geo，filter 仅 Geo；23 个 FOB selector 的 Condition 都是同一个 #47303（ParamId 11==2）。
- T-34：`#19914 → #28611 → #41578 → #53658 → #70657..#70662 → #87908..#87910`；6 条 SelectorId 与 3 个 mesh（#87908 T-34 / #87909 T-34_MID / #87910 T-34_LOW，mask 262146）；Selector #58999 阈值 20000/45000/10000/25000；Operators 8、Actions 11。
- THeliApparence #30805：1 实例、262 引用（Factory 11/10/3/12 = 167/45/42/8）；262 架同时有普通 ApparenceModel，262/262 模板含 TCosmeticRotorPortingDesc，非直升 0/1570。
- 结构旁证：`docs/modules/03-visual.md`（旧 T-34 链）、`docs/UNIT_AUTHORING_GUIDE.md §3.7`、`docs/NDF_DATA_GRAMMAR.md §5.1`、`archive/research/rd_mod-src/development/docs/DATA_MODEL.md §10`、`docs/T34_BONE_HIERARCHY.md`（chassis 根骨）。

**参考 / 查过的资料**

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/03-visual.md`；`docs/UNIT_AUTHORING_GUIDE.md` §3.7/§4.4–4.5；`docs/UNIT_SCHEMA.md`；`docs/NDF_DATA_GRAMMAR.md` §5.1；`docs/SCRIPTING.md` §2；`docs/MODEL_NAMING_GUIDE.md`；`docs/T34_BONE_HIERARCHY.md`。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（LOD/材质/动画编辑器语义；**未覆盖本类字段名**）、`effects.md`、`values-and-ownership.md`、`units.md`（同样查过；没有 ApparenceModel 字段级说明）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §10、§3；`WEAPON_TARGET_SYSTEM.md`（ParamId 11 未定名）。
- `archive/shelved/bigmek_data/schema/field_docs.json`（社区整理的字段名/释义；PickableObject、GameplayBBoxBoneName、DefaultVisibility 的释义来自这里，非官方）。
- Steam 社区讨论：<https://steamcommunity.com/app/251060/discussions/0/558752450924292432>（改模型走 Modules > ApparenceModel > Depiction > DepictionTemplate → SubDepictionGenerators）。
- Wargame Red Dragon modding wiki 速查：<https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets>（移动类型表；『missile types don't have TCompositeHappening in the appearancemodel>action section』；『dont attempt to copy the appearance module directly』）。
- 贴吧反向 mod 帖：<https://tiebac.baidu.com/p/7205857306>（Depiction 下 325 栏目的 6 项全替换——旁证 6 条 DepictionAlternatives）。
- web_search 关键词 `"GameplayBBoxBoneName"`、`"PickableObject" "ApparenceModel"`、`"TApparenceModelModuleDescriptor"`、`"HeliApparenceController"`、`"MultiRenderTypeMaterialPack"`：**无游戏字段级权威说明**；结果多为无关或仅泛述 Depiction 路线。

> 备注：完整机器可读档案（含全部 key_fields、18 条 evidence、14 条 pitfalls、7 条 open_questions、11 条 tests）在 `data/modules/deep/TApparenceModelModuleDescriptor.json`；本文与之一致。

---

## 审计补录 · 数据依据（2026-12-22）

- 数据依据（本地从正版游戏提取的 data/ndf/everything.ndfbin，SHA-256 6b829a65…9dc2c8；2026-12-22 来源审计补录）：解析 data/ndf/everything.ndfbin（126,019 对象 / 375 类）：TApparenceModelModuleDescriptor 2,263 个实例、7 个声明属性（ControllerName, Depiction, PickableObject, GameplayBBoxBoneName, DefaultMultiRenderTypeMaterialPack, GfxDescriptor, DefaultVisibility），与 data/reports/schema_reference.json 条目完全一致。
