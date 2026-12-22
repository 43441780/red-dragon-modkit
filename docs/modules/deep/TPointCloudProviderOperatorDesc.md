# TPointCloudProviderOperatorDesc · 点云提供者算子（ShadowPointCloudProvider）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-pointcloudop` · 状态 **needs_test** · 置信度 **确定**
> （数据/结构/引用/IMPR/scene/gamefx/RTTI 为只读重算；运行期视觉效果、OperatorId 消费者、Camera 用途未实测。tests 全部 `not_run`。）
> 机器可读版：[TPointCloudProviderOperatorDesc.json](../../../data/modules/deep/TPointCloudProviderOperatorDesc.json)。
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类 / 1,996 属性 / 30,362 strings / 16,219 trans）＋ 游戏安装内的 `pc/ndf/nonpatchable/system3d/scene.ndfbin`、`pc/ndf/patchable/gamefx.ndfbin`、`WarGame3.exe`（只读）。
> 任务：tree `tree-e9f89db125b1e7f9` · task `deep-375`（按 lead 消息派工）。

## 0. 一句话

**TPointCloudProviderOperatorDesc 是 `TDepictionTemplate.Operators` 里的「阴影点云提供者」外观算子（不是 Modules）**：全库唯一实例 `#59085`，3 个属性 = `OperatorId='ShadowPointCloudProvider'` ＋ 两个 IMPR import（`PointCloudProvider` → scene 的 `$/M3D/Scene/PointCloudProviderPrincipal` / `#229 TFromGroundPointCloudProvider`；`Camera` → `$/M3D/Scene/CameraPrincipale` / `#1 TCameraWithMover`）。它被 **433 个 `TDepictionTemplate.Operators`** 各引用 1 次（433 模板 = 433 carrier = 433 模块 = 433 单位，1:1:1:1），且 **433/433 都紧跟在 `TCosmeticMovementFXOperatorDesc #59084` 后一位**；其中 401 个模板另有 `['fx_Amphibious_Splash']→#59088`，32 艘舰船没有。它**没有 ObjectReference 出边**，与 splash 动作链没有指针关系——旧档 `#94193→TRAN[106] PointCloudProviderPrincipal` 是 E-001 误读，真实指向 `gamefx.ndfbin #3263` 的 `Fx_Amphibie_Splash` 粒子动作模板。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TPointCloudProviderOperatorDesc`，class_id **182** |
| 实例 | **1**：`#59085`（`top=False`，无 `ClassNameForDebug` / `_ShortDatabaseName`；parser offset 10,113,960） |
| 声明属性 | **3**：`OperatorId`（1094，TableString）、`PointCloudProvider`（1095，IMPR import raw95）、`Camera`（1096，IMPR import raw3） |
| 填充 | 3/3 = 100%；每字段 1/1 |
| 出向引用 | **2 条 IMPR import**；ObjectReference / List / Map 对象出边 **0** |
| 入边 | **433 条**，全部 `TDepictionTemplate.Operators`（433 个不同模板、每模板恰 1 次） |
| 1:1 链 | 433 模板 → 433 `TTimelyReceiverFactoryCarrier.DepictionTemplate` → 433 `TApparenceModelModuleDescriptor.Depiction` → 433 `TUniteAuSolDescriptor.Modules['ApparenceModel']`，严格 1:1 |
| 单位覆盖 | 433 / 2,204 = 19.65%；UnitMovingType = 8:246、7:123、9:32、5:19、3:8、2:5 |
| 与 #59084 | 同模板集合（433=433）；433/433 中 #59085 是 #59084 的下一项 |
| splash 键 | 433 个模板中 401 个有 `['fx_Amphibious_Splash']→#59088`，32 个没有（全为舰船） |
| T-34-85M | **没有**（#53658 的 8 个 Operators 不含本类；T-34 也无 #59084 / splash 键） |
| 同模板 Operator 共现 | SetToPose 433、MovementFX 433（834 项）、MovementSound 433、PointCloud 433（self）、Turret 410、ChassisPorting 402、StateDBWriter 401、CaterpillarTrack 265、Wheels 136、DegatFX 32、MvtCarousel 5（模板数） |
| 下标分布 | `{3:2, 5:2, 6:5, 7:24, 8:290, 9:96, 10:10, 11:2, 13:1, 17:1}`；不是总在末尾（396 结尾 / 32 后接 DegatFX / 5 后接 MvtCarousel） |
| LOD | 433 个模板都是 `TWreckageAndLodSelector`，每个 6 个 descriptor（2,598 个）；2,165 个有 `DisabledOperators`，**0 个**含 `ShadowPointCloudProvider` |
| EXE | RTTI 有 `TPointCloudProviderOperatorDesc`（11014）与 `TPointCloudProviderOperator`（11015）；字段类型 `safeptr<TFromGroundPointCloudProvider>` / `safeptr<const TCamera>`（11021–11022）；无 `ShadowPointCloudProvider` 硬编码串 |
| 旧表引用数 | `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:245` 记 1,271 references；本轮全量直读 **433**，以 433 为准 |

## 2. 它做什么：schema → IMPR → scene ⇒ 推测

### 2.1 数据里的位置

```text
Unit_2S15_Norov #18637
  └─ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #20920
       └─ Depiction → TTimelyReceiverFactoryCarrier #34467
            └─ DepictionTemplate → TDepictionTemplate #47379
                 └─ Operators[8] → TPointCloudProviderOperatorDesc #59085   ← 本类（唯一实例）
                      ├─ OperatorId         = 'ShadowPointCloudProvider'        (TableString, prop 1094)
                      ├─ PointCloudProvider --IMPR[95]--> $/M3D/Scene/PointCloudProviderPrincipal
                      │                                   --scene.EXPORT[229]--> scene #229 TFromGroundPointCloudProvider
                      └─ Camera             --IMPR[3] --> $/M3D/Scene/CameraPrincipale
                                                    --scene.EXPORT[1]--> scene #1 TCameraWithMover → #2 TCameraDataRecordRTTI
```

- `PointCloudProvider` 的 scene 侧目标 `#229 TFromGroundPointCloudProvider`：`top=True`，已写属性 **0** 条；该类在 scene 中只有 `#229` 这一个实例。
- scene 内指向 `#229` 的边只有一条：`TScene3DForShadow #59.PointCloudProvider`（`#59` 是 scene 唯一 `TScene3DForShadow`）。
  - `#59` 的 `_ShortDatabaseName = 'Scene_3D_Shadow_Principale_Sunlight'`；`ShadowedScene→#42 TScene3D`、`AssociatedLight→#37 TDirectionalLight`、`ShadowRange→#227 TEugBMutableFloat`、`ShadowVolumeIsEmpty→#228 TEugBMutableBoolean`、`PointCloudProvider→#229`、`MinShadowSandwichRange=-500.0`、`MaxShadowSandwichRange=4500.0`，另有 `RenderLayers` / `SceneFournisseurList`。
- `Camera` 的 scene 侧目标 `#1 TCameraWithMover`：`InitialDataRecord→#2 TCameraDataRecordRTTI`（Position `(-1.01,-1.01,200000)`、Direction `(0.70710677,0.70710677,0)`、Up `(0,0,1)`、Fov `0.78539824`、FrontClipping `1000`、BackClipping `5,000,000`、Aspect `1.0`）；`LockMoveCommandName='Camera::Stop'`、`UnlockMoveCommandName='Camera::Unlock'`。everything 中 raw import slot 3 被 **114 个字段 / 24 个类** 共用 → 就是默认主相机，不是为本类特设。

**可以确定的是数据形状**：这是放在 `TDepictionTemplate.Operators` 的每模板外观算子，持有一个 `TFromGroundPointCloudProvider` 指针与一个 `const TCamera` 指针，且它的 provider 正是唯一阴影场景 `#59` 用的那个「from ground 点云提供者」。**合理推测**：`TPointCloudProviderOperator`（EXE RTTI 里确有这个运行期类）会把这个点云 provider 与主相机交给该模板的阴影/点云渲染路径；名字 `ShadowPointCloudProvider` 与两个目标都指向「阴影点云」而非粒子水花。**不确定**：它具体画什么、何时画、对每个单位有何视觉差异；没有引擎函数级证据或实机验证，不能把「433 模板有它」当作「它一定生效」。

### 2.2 它不是水花链的一环：E-001 纠正（重要）

旧深档（batch29 `TCosmeticMovementFXOperatorDesc`、`TActionDescriptorLaunchEffetOnSousMobile`、`TActionCall`）把 splash 写成：

```text
TDepictionTemplate.Actions[('fx_Amphibious_Splash',)] → #59088 TSequencingActionHappening
  → #81248 TActionDescriptorLaunchEffetOnSousMobile { SousMobile='Fx_Eau', LocalVariables=[#94191,#94192] }
  → #94193 TActionCall { NamedParams={parVehicleWidth→#94191, parVehicleLength→#94192}, Action = raw 106 }
  → 旧显示：TRAN[106] PointCloudProviderPrincipal      ← 错（n.trans[106] 的巧合名）
```

按 `docs/modules/DEEP_ERRATA.md` E-001 重读 `#94193.Action = raw 106`：它是 everything 的 **IMPR import slot 106**，路径为 **`$/GFX/Everything/Fx_Amphibie_Splash`**。该路径不在 `gfx/everything.ndfbin` 的 EXPORT 表里，而在 **`pc/ndf/patchable/gamefx.ndfbin`** 的 EXPORT slot **3263**：

```text
#94193.Action --IMPR[106]--> $/GFX/Everything/Fx_Amphibie_Splash
  --gamefx.EXPORT[3263]--> #3263 TSimultaneousActionForActionCallTemplate  (_ShortDatabaseName='Fx_Amphibie_Splash')
       ├─ InputParameters = [TActionAlias #3017 'parVehicleWidth', TActionAlias #3018 'parVehicleLength']
       └─ Actions          = [TWaitInSec #3264 (Duration→#95 TConstantInteger=3),
                              TParticleSpawnerActionBomb #3265 (Spawner→#3266 TParticleSpawner 'FollowMobileSpawner',
                                                                 Count→#45 TConstantInteger=1,
                                                                 ParticleDescriptor→#3267)]
```

> `$/GFX/Everything/Fx_Amphibie_Splash` 的 `GFX/Everything` 前缀并不代表它位于 `gfx/everything.ndfbin` —— 它在 `gamefx.ndfbin`。同理 `PointCloudProviderPrincipal` 的 `$/M3D/Scene/` 在 `scene.ndfbin`。

因此：

- `#94193` 的 `Action` 指向的是 **gamefx 的粒子动作模板**，不是点云算子；本类也没有任何到 `#59088/#81248/#94193` 的引用。
- `fx_Amphibious_Splash` 键与本类只在**模板层共现**（见 §2.3、§4.5），不是对象图上的因果链。
- 旧档中 `#94193→TRAN[106] PointCloudProviderPrincipal`、`#94193 Action=PointCloudProviderPrincipal`、以及「splash 终点是点云提供者」的句子都应按本档改正；`TActionCall.Action` 的整体 `TRAN[n]` 读法也应按 E-001 用 IMPR 重解。

### 2.3 与 433 个模板的共现（不是指针）

| 关系 | 数量 | 证据 |
|---|---:|---|
| 引用 #59085 的 `TDepictionTemplate.Operators` 边 | **433** | 433 个不同模板、每模板恰 1 次；无其它类/字段入边 |
| 模板同时含 `TCosmeticMovementFXOperatorDesc #59084` | **433 / 433** | 集合相等；且 #59085 是 #59084 的**下一项** 433/433 |
| 模板含 `Actions['fx_Amphibious_Splash']→#59088` | **401 / 433** | 全部目标 #59088；401 = 两栖 369 + 非两栖车 32 |
| 模板**没有** splash 键 | **32 / 433** | 32 个全是 `UnitMovingType=9` 舰船 |
| 全库有 splash 键的模板 | **404** | 多出 3 个：`#51330/#50895/#50998`，既无 #59084 也无 #59085 |
| #59085 之后还有别的算子 | **37 / 433** | 32 个后接 `TCosmeticDegatFXOperatorDesc`、5 个后接 `TCosmeticMvtCarouselOperatorDesc`；其余 396 个是末尾 |

这说明本类在数据上是跟随 **#59084（水陆两栖移动特效算子）** 的伴生算子，而不是 splash 键的配套。401 个有 splash 键的模板里有 369 个两栖单位 + 32 个非两栖车（UnitMovingType 2:5、3:8、5:19）；32 个舰船有 #59084/#59085 却没有 splash 键；另有 3 个两栖车模板有 splash 键却没有 #59084/#59085。是否存在「引擎在下水时自行触发 splash 键、并依赖 #59085 的点云」这类逻辑，数据无法判定，见 §9。

### 2.4 它不是什么

- **不是模块**：没有 `ControllerName` / `InitStage`，不在 `Modules` 表；只在 `TDepictionTemplate.Operators`。
- **不是动作**：不引用 `TActionCall`；`OperatorId` 也不等于 `Actions` 键（Actions 键里没有它）。
- **不是 LOD 禁用词**：`DisabledOperators` 20 个 token 中没有 `ShadowPointCloudProvider`；本类 433 模板的 2,598 个 descriptor 中 0 命中。
- **不是可调粒子/点云参数表**：没有密度、尺寸、颜色、寿命、频率等字段；`#229` 在 NDF 中也 0 个已写属性，scene 无 schema 参考导出可查。
- **不是 T-34 的算子**：T-34-85M 无它；不要按「每单位都有」去用。

## 3. 声明属性逐项（3 个；schema 为准）

```text
#59085 TPointCloudProviderOperatorDesc  (top=False, 3 properties set)
    OperatorId          TableString        'ShadowPointCloudProvider'   prop 1094
    PointCloudProvider  TransTableReference  raw 95                    prop 1095  → IMPR import
    Camera              TransTableReference  raw 3                     prop 1096  → IMPR import
```

| # | 属性 | 类型（工具显示 / 实质） | prop id | 唯一值 | 含义 / 改法 |
|---:|---|---|---:|---|---|
| 1 | `OperatorId` | `TableString`（0x07） | 1094 | `'ShadowPointCloudProvider'` | 字符串身份。全库只出现在 `n.strings[19823]`，只被此字段引用；不在 `DisabledOperators` token 词表、不是 Actions 键、EXE 也无硬编码串。用途未知；clone 后可改，但可能让引擎找不到算子或完全无影响（PCP-T3）。 |
| 2 | `PointCloudProvider` | `TransTableReference`（0x09+0xAAAAAAAA **IMPR import**） | 1095 | raw **95** → `$/M3D/Scene/PointCloudProviderPrincipal` | → scene.ndfbin EXPORT[229] → **#229 `TFromGroundPointCloudProvider`**（top=True、0 已写属性）。该对象也是唯一 `TScene3DForShadow #59.PointCloudProvider`。见 §2.1/§4.1。 |
| 3 | `Camera` | `TransTableReference`（0x09+0xAAAAAAAA **IMPR import**） | 1096 | raw **3** → `$/M3D/Scene/CameraPrincipale` | → scene.ndfbin EXPORT[1] → **#1 `TCameraWithMover`**（→#2 `TCameraDataRecordRTTI`）。everything 的 slot 3 是 114 字段/24 类共用的默认主相机。见 §2.1/§4.1。 |

### 3.1 `OperatorId`（1094）

- 值 `'ShadowPointCloudProvider'`；`n.strings[19823]`；`schema_reference.samples=['19823']` 是**字符串下标**。
- 与 `TCosmeticMovementFXOperatorDesc.OperatorId`（prop 995）、`TCosmeticWheelsOperatorDesc`（994）、`TCosmeticCaterpillarTrackOperatorDesc`（1072）、`TCosmeticMvtCarouselOperatorDesc`（1089）等**同名不同 prop id**；每个 operator 类各有自己的声明。不要因此套用「OperatorId 对上 DisabledOperators / Actions」的结论——本类对两处都是 0 命中。
- 全库只有 1 个对象写入本属性（1/1）。EXE 中搜 `ShadowPointCloudProvider` 0 命中 → 不是硬编码的引擎 token。若引擎按此名查表，也是从 NDF 读字符串，无法从静态断言。

### 3.2 `PointCloudProvider`（1095）

- 工具显示类型 `TransTableReference`、`schema_reference.samples=['TRAN CommonTexture_MotherCountryFlag_ROK']` 都是旧的 `n.trans[95]` 名字（诱饵）。正确值按 IMPR：`$/M3D/Scene/PointCloudProviderPrincipal`。
- 目标 `#229 TFromGroundPointCloudProvider`（scene.ndfbin）：`top=True`、**0 条已写属性**、该类仅 1 实例。指向它的直接入边（scene 内）只有 `#59 TScene3DForShadow.PointCloudProvider`。
- scene 无 schema 参考导出；「实例 0 属性」只是数据现状，不能推出类没有声明字段。
- 无第二个可用目标：`TBoxPointCloudProvider` 只在 `WarGame3.exe` RTTI，NDF 无实例也无 export。要改指别的 provider，得在 `scene.ndfbin` 新增对象并新增 `$/M3D/Scene/...` export（见 PCP-T6）。

### 3.3 `Camera`（1096）

- 工具显示 `TransTableReference`、`samples=['TRAN DefaultWorld']` 同样是旧 `n.trans[3]` 名。正确值：`$/M3D/Scene/CameraPrincipale`。
- 目标 `#1 TCameraWithMover`：见 §2.1 的摄像参数（默认远景主相机）。everything 的 raw import slot 3 在 24 个类里 114 次出现（E-001 补充的既有实测），本字段是其中之一。
- 若它用于点云投影，把 camera 换为 `#618/#620/#622` 等已导出相机是可能的实验（PCP-T4），但需正确写 import；不可用 `$tran`。

## 4. 引用关系

### 4.1 出边：2 条 IMPR import（0 条 ObjectReference）

| 字段 | raw slot | IMPR 路径 | 目标文件 | EXPORT slot | 目标对象 / 类 | 目标数据 |
|---|---:|---|---|---:|---|---|
| `PointCloudProvider` | 95 | `$/M3D/Scene/PointCloudProviderPrincipal` | `pc/ndf/nonpatchable/system3d/scene.ndfbin` | 229 | `#229 TFromGroundPointCloudProvider` | top=True；0 属性；该类唯一实例 |
| `Camera` | 3 | `$/M3D/Scene/CameraPrincipale` | `pc/ndf/nonpatchable/system3d/scene.ndfbin` | 1 | `#1 TCameraWithMover` | → `#2 TCameraDataRecordRTTI`；主相机 |

- 本类无 `ObjectReference` 出边：没有 List/Map 字段，也无指向 TActionCall / TResourceMultiMaterialMesh / 模型的引用。
- `$/M3D/Scene/PointCloudProviderPrincipal` 在 everything 中只被 raw slot 95 使用，且只有 `#59085.PointCloudProvider` 一处；`$/M3D/Scene/CameraPrincipale` 的 raw slot 3 有 114 处 / 24 类使用者（默认主相机）。
- `scene.ndfbin`：1,061 对象 / 76 类 / 234 属性；EXPORT 397 条。`#229` 的 export 名唯一；整个 scene 中 `refs → 229` 递归扫描只有 `(59, TScene3DForShadow, PointCloudProvider)`；`#1` 的入边 13 条（如 `TScene3D` 多个对象的 `Camera` → #1）。

### 4.2 入边与 1:1 可达链

| 层 | 数量 | 说明 |
|---|---:|---|
| 直接入边 | **433** | 全为 `TDepictionTemplate.Operators`，433 个不同模板、每模板 1 次 |
| `TTimelyReceiverFactoryCarrier` | 433 | 每个模板 1 个（`DepictionTemplate`） |
| `TApparenceModelModuleDescriptor` | 433 | 每个 carrier 1 个（`Depiction`） |
| `TUniteAuSolDescriptor` | 433 | 每个 module 1 个（`Modules['ApparenceModel']`） |
| `TUniteAuSolDescriptor` 总数 | 2,204 | 覆盖 433 = 19.65%；有 ApparenceModel 的 1,832 中 23.64% |
| T-34-85M #19914 | 0 | 见 §5.4 |

- 全库 126,019 对象的 ObjectReference / List / MapList / Map 递归扫描 → 指向 `#59085` 的边只有这 433 条；**无其它类或字段**，也**无重复模板**。
- 433 个模板的 `UnitMovingType`：8=246、7=123、9=32、5=19、3=8、2=5（=433）。即两栖 369 + 舰船 32 + 其它车 32。例：`Unit_2S15_Norov #18637`（8）、`Unit_BOV_1_POLO #18773`（2）、`Unit_Rover_RBS70 #19775`（3）、`Unit_AMOS_SWE #18660`（5）、`Unit_Chamsuri #20261`（9）。
- 433/433 个模板同时有 `#59084`（集合相等）；`#59085` 紧邻 `#59084` 后一位 433/433。`#59084` 的 433 模板与 433 单位（可由本类的 1:1 链反推）恰好是同一批。
- 占比：433/5,175 模板 = 8.37%；433/2,606 个有 Operators 的模板 = 16.62%；433/2,204 单位 = 19.65%；433/1,832 个有 ApparenceModel 单位 = 23.64%。

### 4.3 模板内下标 / 长度（按类找，不要写死）

| Operators 下标 | 3 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 13 | 17 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 模板数 | 2 | 2 | 5 | 24 | 290 | 96 | 10 | 2 | 1 | 1 |

| Operators 列表长度 | 5 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 15 | 19 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 模板数 | 2 | 2 | 26 | 281 | 102 | 13 | 3 | 2 | 1 | 1 |

`#59085` 后面：结尾 396；`TCosmeticDegatFXOperatorDesc` 32；`TCosmeticMvtCarouselOperatorDesc` 5。其前面 433/433 是 `TCosmeticMovementFXOperatorDesc #59084`。

### 4.4 模板共现（模板数 / 算子项数）

| 类 | 模板数 | 项数 |
|---|---:|---:|
| `TCosmeticSetToPoseOperatorDesc` | 433 | 433 |
| `TCosmeticMovementFXOperatorDesc` | 433 | 834 |
| `TCosmeticMovementSoundOperatorDesc` | 433 | 433 |
| `TPointCloudProviderOperatorDesc` | 433 | 433 |
| `TCosmeticTurretOperatorDesc` | 410 | 646 |
| `TCosmeticChassisPortingDesc` | 402 | 402 |
| `TCosmeticStateDBWriterOperatorDesc` | 401 | 401 |
| `TCosmeticCaterpillarTrackOperatorDesc` | 265 | 265 |
| `TCosmeticWheelsOperatorDesc` | 136 | 136 |
| `TCosmeticDegatFXOperatorDesc` | 32 | 32 |
| `TCosmeticMvtCarouselOperatorDesc` | 5 | 5 |

注：这是本类 433 个模板子集的共现；与全库总数（如 CaterpillarTrack 776、Wheels 487）不同口径。

### 4.5 splash 键交叉（与对象图无关）

| 模板分类 | 数量 | 单位类型 |
|---|---:|---|
| 有 #59085 + `['fx_Amphibious_Splash']` 键 | 401 | 2:5、3:8、5:19、7:123、8:246 |
| 有 #59085 但**无** splash 键 | 32 | 全部 9（舰船）：Chamsuri、Combat_Boat、Donghae、Fremantle、Hatsuyuki、Howitzer、Komar、Kongo、LCM_8、LCU1610、Lafayette、Muna、Najin、Nanuchka_III、Oliver_Hazard_Perry、Osa、PC_Chong_ju、Paek_Ku_52、Pegasus、Pohang、Shantou、Shmel、Sovremenny、Tarantul_III、Type_037_II、Type_051_Luda、Type_053HT_Jianghu_III、Type_068_Yuqing、Type_21_Frigate、Type_62_Shangai、Udaloy_II、Zippo |
| 有 splash 键 + 有 #59084，但 #59085 不适用 | — | #59085 集合与 #59084 相同，故无 |
| 有 splash 键但无 #59084 / #59085 | 3 | `#51330` Unit_M577A1_ANZ #19442、`#50895` Unit_M113A1_LRV_ANZ #19347、`#50998` Unit_M132 #19370 |

- 全库 splash 键 404 个模板、目标全为 `#59088`。旧深档的 404 统计仍对。
- 32 个没有 splash 键的模板（全舰船）仍在 433 里；说明本类不是由 splash 键决定的。
- 3 个没有 #59085 的 splash 模板是判断「splash 键是否依赖本类」的自然对照（PCP-T1）。

### 4.6 LOD / DisabledOperators

- 433 个模板的 `Selector` 全是 `TWreckageAndLodSelector`；每个模板 6 个 `TDepictionDescriptor`（`high/mid/low/wreckedhigh/wreckedmid/wreckedlow` 的 `SelectorId` 各 433 个引用位），合计 2,598 个。
- 其中 2,165 个有 `DisabledOperators` 字段；全库 token 词表 20 个（`physic_impact_effect`、`weapon_effet_tag1_physic_fire_effect`、…、`Chassis`、`Tracks`、`Wheels`、`chaleur1`、`chaleur2`、`fx_deplacement`、`fx_deplacement_Amphibious` 等），**没有** `ShadowPointCloudProvider`；本类 2,598 个 descriptor 中也 0 次。
- 所以不通过 LOD token 禁用它。若要让低模不启用，只能改 Operators 引用（未测是否有视觉作用）；原版没有先例。

### 4.7 字符串层

- `'ShadowPointCloudProvider'` 只在 `n.strings[19823]`；`n.trans` 中 0 命中。全库只有 `#59085.OperatorId` 一个字段引用它（`strref` 扫描）。
- `'PointCloudProviderPrincipal'` 出现在 `n.trans`（因为它是路径末段，`IMPR` 路径用 trans 词拼）；`n.trans[95]` 是 `CommonTexture_MotherCountryFlag_ROK`，**不是**它。`'PointCloudProviderPrincipal'` 在 `n.trans[106]` 也有（诱饵），这正是旧档把 `#94193` 的 import106 误读成它的原因。

## 5. 典型样本链

### 5.1 `Unit_2S15_Norov #18637`（两栖履带；有 #59085、有 splash 键）

```text
Unit_2S15_Norov #18637  (TUniteAuSolDescriptor, UnitMovingType=8)
  → Modules['ApparenceModel'] → #20920 TApparenceModelModuleDescriptor
  → Depiction → #34467 TTimelyReceiverFactoryCarrier
  → DepictionTemplate → #47379 TDepictionTemplate
  → Operators[9] 全部:
      [0] #58991 SetToPose     [1] #59082 Turret        [2] #58994 StateDBWriter
      [3] #59083 ChassisPorting [4] #59042 CaterpillarTrack [5] #58997 MovementFX (fx_deplacement)
      [6] #59043 MovementSound  [7] #59084 MovementFX (fx_deplacement_Amphibious)
      [8] #59085 TPointCloudProviderOperatorDesc  ← 本类（唯一实例；紧接 #59084）
  → Actions 12 键，含 ['fx_deplacement']→#59046、['fx_deplacement_Amphibious']→#59089、
    ['fx_Amphibious_Splash']→#59088
```

- `#59085.OperatorId='ShadowPointCloudProvider'`；`PointCloudProvider`→`$/M3D/Scene/PointCloudProviderPrincipal`；`Camera`→`$/M3D/Scene/CameraPrincipale`。
- 旧深档同模板 §5.3 记 `[5] #58997 / [6] #59043 / [7] #59084 / [8] #59085`，一致。
- 与 `#59084` 的 `fx_deplacement_Amphibious` 键 → #59089（TActionCall #94194，Action import 107 → `$/GFX/Everything/Fx_Deplacement_Amphibie_NoPropulsion`，也不是旧名 LevelBuildSymbolDatabaseProxy）无本类指针。

### 5.2 `Unit_Chamsuri #20261`（舰船；有 #59085、无 splash 键）

```text
Unit_Chamsuri #20261  (UnitMovingType=9)
  → Modules['ApparenceModel'] → #30487 → Depiction #43392 TTimelyReceiverFactoryCarrier
  → DepictionTemplate #55278 TDepictionTemplate
  → Operators[10]:
      [0] #58991 SetToPose   [1] #73859 MovementSound   [2] #73860 Turret
      [3] #60294 Turret      [4] #60955 Turret          [5] #73861 Turret
      [6] #73862 Turret      [7] #59084 MovementFX      [8] #59085 TPointCloudProviderOperatorDesc
      [9] #73863 TCosmeticDegatFXOperatorDesc
  → Actions 20 键，无 ['fx_Amphibious_Splash']；有 ['fx_deplacement_Amphibious']→#73875
```

- 这是「有本类但没有 splash 键」的 32 个舰船样本之一；并且 #59085 后面还有 DegatFX（说明它不在 Operators 末尾，不能用「最后一项」找）。

### 5.3 三个「有 splash 键、无 #59084/#59085」例外

`#51330` Unit_M577A1_ANZ #19442、`#50895` Unit_M113A1_LRV_ANZ #19347、`#50998` Unit_M132 #19370：有 `['fx_deplacement']`, `['fx_deplacement_Amphibious']`, `['fx_Amphibious_Splash']`，但 Operators 中没有 #59084（也自然没有 #59085）。详见旧深档 `TCosmeticMovementFXOperatorDesc` §5.5。用来检验 splash 是否需本类（PCP-T1）。

### 5.4 T-34-85M：没有本类

`Unit_T34_85M #19914` → `Modules['ApparenceModel'] #28611` → carrier `#41578` → template `#53658` → Operators[8] = `#58991 SetToPose`、`#59082/#58993 Turret`、`#59334 StateDBWriter`、`#59083 ChassisPorting`、`#59042 CaterpillarTrack`、`#58997 MovementFX`、`#59203 MovementSound`。**没有 #59084、没有 #59085、没有 splash 键**；T-34 是纯陆战履带（UnitMovingType=5）。/unit 的 T-34 页面不应出现本类，不要按「每个单位都加」去补。

## 6. EXE 证据（只读）

- `WarGame3.exe`（`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）。
- `archive/shelved/reverse_engineering/re_rtti.txt`：
  - **11014** `.?AVTPointCloudProviderOperatorDesc@Eugen@@`
  - **11015** `.?AVTPointCloudProviderOperator@Eugen@@` → 存在运行期算子类（Desc 描述 → Operator 实例）
  - **11021** `TPropertyFastAndDumbReadWriteField<safeptr<TFromGroundPointCloudProvider>>`
  - **11022** `TPropertyFastAndDumbReadWriteField<safeptr<const TCamera>>`
  - 这两条字段注册 RTTI 紧跟本类，和 NDF 的 `PointCloudProvider` / `Camera` 类型对应（只有字段类型证据，未解析 vtable/函数）。
  - **2957–2958** `TFromGroundPointCloudProvider` / `TBoxPointCloudProvider`；`TAbstractPointCloudProvider` 在 RTTI 中也有。
- 字符串扫描：`'ShadowPointCloudProvider'` 0 命中；`'Fx_Amphibie_Splash'` 0 命中（均为数据串）。`'TPointCloudProviderOperatorDesc'` 2 处（0x15E5824 类元数据串区、0x1B45EB0 RTTI 型名）。
- 旁证字串（不能当行为证据）：0x156AE38 附近有 `'PointCloudProviderForShadow'`（`TGroundDepthMapInfoManager` 一带的元数据），`'PointCloudForShadow'` 在 `TDecorsHabilleur` 附近，TScene3DForShadow 的字段表含 `'PointCloudProvider'`（0x15713E0 附近）。这些只说明引擎里确有「阴影用点云」概念，和本类的语义方向一致。
- **未做**：`TPointCloudProviderOperator` 的 vtable / 函数级反汇编；不写「读哪个字段、调用哪个函数、输出什么」的断言。

## 7. 怎么用 / 怎么改

### 7.1 看（对象页路径）

1. `/unit` 打开 `Unit_2S15_Norov`（或 `Unit_Chamsuri`）。T-34 看不到它。
2. `Modules['ApparenceModel']` → `TApparenceModelModuleDescriptor` → `Depiction` → `TTimelyReceiverFactoryCarrier` → `DepictionTemplate` → `Operators[i]`。
3. **按类找** `TPointCloudProviderOperatorDesc`，不要按固定下标（3–17 都可能）。点进去是 3 个直属属性；**没有子模块**（0 条 ObjectReference 出边）；两个 import 目标若是 UI 支持 import 解析则显示为目标对象，否则只显示 raw。
4. 可用 `core/ndf_explore.py object ...`、`/unit` 或自写只读脚本；`OperatorId` 唯一值显示 `ShadowPointCloudProvider`。

### 7.2 改一个单位 / 克隆本类

```text
选单位 → 它的模板（433 个本类模板各只被 1 个单位用）
# 1) clone #59085 → pcp_clone（别改原对象，原对象 433 模板共享）
# 2) 只改 pcp_clone 的字段（见 7.3）
# 3) 把该单位模板 Operators[i] 从 #59085 改指 pcp_clone
# 4) 其他 Operators（#59084、splash 的 Actions 等）不要动
```

- 模板和单位 1:1，所以只换模板里的 Operators 引用就只影响该单位；如果直接改 `#59085` 的字段，433 个单位一起变。
- 若要完全复制某单位外观再改，按既有 `TDepictionTemplate` 深档的做法克隆 carrier/template/descriptors；但本类算子的 clone 只要换一个 `Operators[i]` 即可。
- 若想「对所有两栖车统一换」——仍推荐在公共的 `#59085` 克隆后替换所有 433 个 Operators 引用，而不是覆盖原对象（避免不可回退）。

### 7.3 改字段与 import 写回

| 字段 | 安全改法 | 注意 |
|---|---|---|
| `OperatorId` | clone 后改 TableString（新值字符串表自动添加） | 改后是否算子失效未知；不属于任何禁用/动作词表。 |
| `PointCloudProvider` | 只能保持 `$/M3D/Scene/PointCloudProviderPrincipal`（或另造 scene export） | 不能把 raw 95 写成别的数字当 TRAN；无第二个现成 provider。 |
| `Camera` | 可 clone 后改 import 路径到 `$/M3D/Scene/CameraPrincipaleWithFarZRange` 等（需 scene EXPORT 里存在） | 保留 0x09+0xAAAAAAAA 的 import slot 结构；不要用 `$tran` / n.trans 名（E-001）。 |

**怎么判断一个路径存在**：读 scene.ndfbin 的 `EXPR` tree（同 IMPR walk 法：三 u32 token/slot/childCount），键是 slot、值是路径。已知要用的：`229 → $/M3D/Scene/PointCloudProviderPrincipal`、`1 → $/M3D/Scene/CameraPrincipale`；备选相机 export `618 → $/M3D/Scene/CameraPrincipaleWithCloseZRange`、`620 → $/M3D/Scene/CameraPrincipaleForScreenSpeed`、`622 → $/M3D/Scene/CameraPrincipaleWithFarZRange`（先核对目标类/兼容性）。

### 7.4 「想改什么 → 动哪里」

| 想改 | 动哪里 | 可行性/风险 |
|---|---|---|
| 换点云提供者 | 本类 `PointCloudProvider` import 路径（clone 后） | 需 scene 新 export/新 provider 对象；当前无第二目标，NDF 无 `#229` 可调字段 |
| 换投影/取景相机 | 本类 `Camera` import（clone 后） | scene 有其它相机 export；是否被本类运行期读取未测（PCP-T4） |
| 去掉点云算子 | 从该单位模板 `Operators` 删除本类项 | 只影响该模板/单位；是否画面变化未测（PCP-T2） |
| 给单位加 | 对模板 `Operators` append `#59085`（clone 更安全） | 不建议给无 #59084/#59085 的 T-34 加；3 个 splash-only 模板是自然对照（PCP-T5） |
| 改点云密度/形状/颜色/生命周期 | **无 NDF 字段** | 需引擎 C++ 类 `TFromGroundPointCloudProvider`/`TBoxPointCloudProvider`，NDF 无旋钮 |
| 改 low LOD 是否显示 | `DisabledOperators` 加 token **无效**（原版 0 命中）；只能改 Operators 列表 | 无原版先例，未测 |
| 改水花/水位 | 不属于本类：走 `fx_Amphibious_Splash` 键 → #59088 → #81248 → #94193 → gamefx #3263 粒子链 | 本类与该链只是共现 |

### 7.5 不要做什么

- 不要原地改 `#59085`（433 模板/单位共享）、`#229`（阴影场景共用）、`#1`（全局主相机）。
- 不要把 `n.trans[95]='CommonTexture_MotherCountryFlag_ROK'` / `n.trans[3]='DefaultWorld'` / `n.trans[106]='PointCloudProviderPrincipal'` 当成字段语义去写。
- 不要把 splash 的 `fx_Amphibious_Splash` 算作本类的引用或产物；本类 0 条 ObjectReference 出边。
- 不要假设「有 #59085 就有 splash」或「有 splash 就有 #59085」（401 / 32 / 3 的拆分见 §4.5）。

## 8. 坑

1. **不是 Modules**：入口只在 `TDepictionTemplate.Operators`；/unit 的模块表里没有它。
2. **共享极重**：#59085 被 433 模板/433 单位引用；模板↔carrier↔module↔unit 1:1。改原对象或 `#229`/`#1` 会波及全局。要单改：clone + 换该单位模板 Operators[i]。
3. **E-001**：`PointCloudProvider`、`Camera` 是 `0x09+0xAAAAAAAA` 的 **IMPR import**，不是 TRAN 下标。`schema_reference` 的 `'TRAN DefaultWorld'` / `'TRAN CommonTexture_MotherCountryFlag_ROK'` 作废；`n.trans[95]` / `n.trans[3]` 只是同名巧合（诱饵）。写回不可用 `$tran`。
4. **raw 95 是 everything 的 import slot，不是对象 id**；`#229` 在 **scene.ndfbin**（EXPORT slot 229）。everything 也有 `#229`，但那是另一个对象。
5. **`$/GFX/Everything/Fx_Amphibie_Splash` 实际在 gamefx.ndfbin**，不是 gfx/everything.ndfbin；`$/M3D/Scene/...` 在 scene.ndfbin。路径前缀≠所在文件名。
6. **旧说 #94193.Action = TRAN[106] PointCloudProviderPrincipal 是 E-001 误读**；实际 import106 → `$/GFX/Everything/Fx_Amphibie_Splash` → gamefx #3263 `TSimultaneousActionForActionCallTemplate`（`#3264 TWaitInSec`、`#3265 TParticleSpawnerActionBomb`→`#3266 TParticleSpawner 'FollowMobileSpawner'`）。别把 splash 和点云算子连成因果链。
7. **#59085 与 splash 键不是一一对应**：433 有本类，只有 401 有 splash 键；32 舰船有本类/#59084 无 splash 键；3 个有 splash 键却无 #59084/#59085（#51330/#50895/#50998）。
8. **#59085 总在 #59084 后一位（433/433），但不总在末尾**：396 末尾、32 后接 DegatFX、5 后接 MvtCarousel；下标 3–17。按类查找。
9. **OperatorId 不是 DisabledOperators token**：全库 20 个 token 无它；2,598 个 descriptor 中 0 次。不要加 token 去禁 low 档。
10. **OperatorId prop id（1094）与 TCosmetic* 的 OperatorId 不同**（995/994/981…）；不要套用它们的语义。
11. **`schema_reference` 的 OperatorId sample `'19823'` 是字符串下标**，字面值是 `ShadowPointCloudProvider`。
12. **没有 ObjectReference 出边**：只扫 OREF 会认为它是叶子；它的 2 条引用是 IMPR import，必须走路径解析。
13. **T-34-85M 没有本类**（也无 #59084 / splash 键）；样本用 2S15 Norov `#18637` 或 Chamsuri `#20261`。
14. **`#229` 写了 0 属性 ≠ 类无字段**；scene 无 schema 参考导出，只能从 RTTI 知道 `TAbstractPointCloudProvider`/`TFromGroundPointCloudProvider`/`TBoxPointCloudProvider` 的存在。
15. **tests 全 not_run**：本类是否真被运行期消费、OperatorId/Camera 是否有读者、删了是否无画面变化均未验证。不要把「433 模板有它」当成「它一定生效」。

## 9. 实验规格（全部 `not_run`；由 lead 统一测试通道执行）

| ID | 操作 | 观察 / 判读 |
|---|---|---|
| **PCP-T1** | **不改 NDF 的自然对照**：2S15 Norov #18637（有 #59085 + splash 键）、Chamsuri #20261（有 #59085 无 splash 键）、M577A1_ANZ #19442（#51330，有 splash 键无 #59084/#59085）、M132 #19370（#50998，同前）从陆地入水/水面移动，比较水花与阴影/点云。 | 若 M577/M132 也有水花 → splash 不依赖本类；若 2S15 与 Chamsuri 的阴影/点云表现有差异、而水花一样 → 本类偏阴影点云。 |
| **PCP-T2** | **删除算子**：clone template #47379 → `tpl_no_pc`，删 Operators[8]（#59085），其余 8 项与 12 Actions 保留；Unit_2S15_Norov 的 carrier #34467.DepictionTemplate 改指 `tpl_no_pc`。对照基线让 2S15 陆/水移动、开火、被毁。 | 若水面/阴影/点云类视觉消失或改变 → 被运行期消费；若完全无变化 → 可能占位/遗留或只在特定角度/光照可见。 |
| **PCP-T3** | **OperatorId 是否被读**：clone #59085 → `pc_rename`，只把 OperatorId 改成 `ShadowPointCloudProvider_Test`，替换 #47379.Operators[8]；观察 2S15。 | 若引擎按此字符串查表/工厂，表现应同删除；若不变，OperatorId 无运行期读者（或只用于日志）。 |
| **PCP-T4** | **Camera 作用**：clone #59085 → `pc_cam`，把 Camera 的 import 从 `$/M3D/Scene/CameraPrincipale` 改指 scene 另一已导出相机（先验证 EXPORT：#618 CameraPrincipaleWithCloseZRange / #620 CameraPrincipaleForScreenSpeed / #622 CameraPrincipaleWithFarZRange），替换 #47379.Operators[8]；比较水面点云/阴影。 | 若投影/可见范围随相机变化 → Camera 被用；若完全不变 → 该字段可能未被本运行期读取。写回须保留 import slot（不可 `$tran`）。 |
| **PCP-T5** | **给 splash-only 模板加算子**：clone template #51330（M577A1_ANZ）→ append #59085（原无 #59084），carrier 改指新模板；与 PCP-T1 的原版 #51330 比较。可用 T-34 #53658 作「既无 #59084 也无 splash」的阴性对照。 | 若水花消失 → #59085 不是可独立添加的件；若只有阴影/点云变化 → 不接水花；若完全无变化 → 本类对这两类模板都无可见作用。 |
| **PCP-T6** | **换 PointCloudProvider**：在 scene.ndfbin 新增 `TFromGroundPointCloudProvider`（或未来可用的 `TBoxPointCloudProvider`）并新增 `$/M3D/Scene/PointCloudProviderTest` EXPORT；clone #59085 的 provider import 改指它，替换 #47379.Operators[8]，比较点云/阴影。 | 若观感随 provider 变 → 「点云提供者」语义成立；原版 scene 仅一个 `#229`、0 已写属性，没可直接调的参数。 |

## 10. 不确定项

- **运行期做什么**：`TPointCloudProviderOperator` 如何用 provider + camera、画什么（逐物体阴影/点云体积/水下提示/完全无可见效果）没有函数级或实机证据。
- **OperatorId 被谁读**：全库无 DisabledOperators/Actions 引用，EXE 无此字串；可能只是标识或无人读。
- **为何与 #59084 严格同集合同位**：固定配套？两栖移动的阴影配套？制作模板惯例？3 个有 splash 键的模板缺两者、32 个舰船有两者却无 splash 键、32 个非两栖车也有两者——都未解。
- **Camera 用途**：投影用主相机？特定渲染路径/画质下才用？换相机是否影响？
- **`#229` 的类内部**：scene 无 schema 导出、实例 0 属性；`TAbstractPointCloudProvider`/`TBoxPointCloudProvider` 只在 RTTI。点云密度/范围/几何从何而来未知。
- **是否是遗留/未接线类**：1 实例、无 token、无 Actions 键、EXE 无硬编码名；删除是否真无效果待测。
- **继承关系**：NDF 无继承信息、RTTI 未做类层次解析；OperatorId prop id 1094 与 TCosmetic 系各自独立。
- **E-001 全量影响**：`TActionCall.Action` 的 329 个 raw 值都应按 IMPR 重解（本档只实测 #94193→Fx_Amphibie_Splash）；旧档中的 TRAN 名需要 lead 统一勘误。
- **低 LOD / wrecked**：`DisabledOperators` 无本类 token；若它是阴影贡献者，低模是否仍启用、是否该禁，未测。
- **PCP-T4 的目标相机兼容性**：#618/#620/#622 是否属于同一类/能被 TPointCloudProviderOperator 接受，只看了 EXPORT 存在，未确认。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_ERRATA.md` E-001 / E-004。
- `data/reports/schema_reference.json:17339` → `TPointCloudProviderOperatorDesc`（objects=1、3 props、旧 samples）；`data/schema/unit_schema/class_schema_all.json` 同条目（objects=1、property_count=3）。
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65…dc2c8`，126,019 对象/375 类/1,996 属性/30,362 strings/16,219 trans）；`core/ndf.py`/`core/ndf_explore.py` 只读重算；`%TEMP%` 一次性脚本。
- `docs/NDF_DATA_GRAMMAR.md:58`（wire 类型表）；`docs/UNIT_SCHEMA.md:540`（1 实例/3 属性）。
- 深档：`data/modules/deep/TCosmeticMovementFXOperatorDesc.json` / `.md`（batch29，§5.3/5.4 的样本、433 共现、splash 404；其 `#94193→TRAN[106]` 句已纠正）；`TDepictionTemplate.json`/`.md`（Operators 类型、433）；`TActionCall.json`/`.md` 与 `TActionDescriptorLaunchEffetOnSousMobile.json`/`.md`（旧的 `PointCloudProviderPrincipal` 说法，用于纠错）；`TSequencingActionHappening.json`/`.md`；`TDepictionDescriptor.json`/`.md`。
- 游戏安装只读：`pc/ndf/nonpatchable/system3d/scene.ndfbin`（21,943 B，SHA-256 `f5af52be…86a51`，1,061 对象/76 类；EXPORT 229/1；`#229`、`#59`、`#1`、`#2`、`#42`、`#37`、`#227`、`#228`）；`pc/ndf/patchable/gamefx.ndfbin`（91,507 B，SHA-256 `5630ca00…c68b0`，7,411 对象/95 类；EXPORT 3263；`#3263`–`#3267`、`#3378`）。
- `WarGame3.exe` 30,103,040 B，SHA-256 `FE70E7…ECDE`；`archive/shelved/reverse_engineering/re_rtti.txt:2957–2958, 11014–11022`；只读 RTTI/字符串扫描。
- 旧资料：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:245`（1,271 references，旧）；`archive/shelved/bigmek_data/schema/{component_audit.json,Unit_BTR_60PB_NK_full.json,Unit_M1_Abrams_Tuto_full.json,Unit_Shilka_full.json}`（旧样本里 #59085 的 path/计数）。
- 社区/文档检索：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`、`effects.md`、`movement-sensors.md` 等；`archive/research/rd_mod-src/development/docs/*` 与 `.wsd` 源；全树文本 grep `PointCloud`/`ShadowPointCloud`/`Fx_Amphibie_Splash`/`fx_Amphibious_Splash`/`Amphibious_Splash` → 0 有效命中。`web_search` 2026-12-22（`TPointCloudProviderOperatorDesc`、`ShadowPointCloudProvider` Wargame、`TPointCloudProviderOperator` Eugen、Eugen NDF `FromGroundPointCloudProvider`、Wargame Red Dragon `PointCloudProvider` shadow）无有效公开技术说明；grep.app API 429。

## 12. 本轮复核修正（相对旧档）

1. **`TCosmeticMovementFXOperatorDesc`**（.json/.md：summary、what_it_does、`instance_stats.action_layer.splash_404`、pitfalls、evidence；MD 行 206/224/308 等）：`#94193 → TRAN[106] PointCloudProviderPrincipal` 是 E-001 误读；应改为 import106 → `$/GFX/Everything/Fx_Amphibie_Splash` → `gamefx.ndfbin` EXPORT 3263 → `TSimultaneousActionForActionCallTemplate #3263` → `#3264 TWaitInSec` + `#3265 TParticleSpawnerActionBomb` → `#3266 TParticleSpawner 'FollowMobileSpawner'`。该深档 MD line 224 正确记了 `[8] PointCloudProvider #59085`。
2. **`TActionDescriptorLaunchEffetOnSousMobile`**（MD 115/420/447 与 .json）：`#94193 Action=PointCloudProviderPrincipal` 应改为 `$/GFX/Everything/Fx_Amphibie_Splash`；「Action 不是 FX_* 前缀的三条（Value / PointCloudProviderPrincipal / LevelBuildSymbolDatabaseProxy）」应整体改写：三个旧名均来自 n.trans 的巧合（raw105→`$/GFX/Everything/FX_Vehicule_Dest02_Fire`、raw106→`$/GFX/Everything/Fx_Amphibie_Splash`、raw107→`$/GFX/Everything/Fx_Deplacement_Amphibie_NoPropulsion`），都是 `$/GFX/Everything/...` 路径。该档对 `Action` = `TransTableReference` 的一般表述也应按 E-001 重读为 import。
3. **`TActionCall`**（.json）：`Action` 的 84 个名字 / 329 个 raw 值都按 TRAN 下标展示；按 E-001，`TActionCall.Action` 全部是 IMPR import，需用 ReferenceTree 重解（至少 #94193/#94194/#94125 已核对）；`Value`/`PointCloudProviderPrincipal`/`LevelBuildSymbolDatabaseProxy` 三个旧名分别是 `n.trans[105]/[106]/[107]` 的巧合。
4. **旧计数**：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:245` 的 1,271 references → 本轮 433；`schema_reference` 的 Camera/PointCloudProvider `'TRAN …'` samples 与 OperatorId `'19823'` 的展示需按 E-001/字符串下标修正（字面值为 `ShadowPointCloudProvider`）。
5. **本档新增的确定关系**：`#59085` 的 433 模板集合 = `#59084` 的模板集合；433/433 紧邻其后；401:32 的 splash 键拆分；3 个 splash-only 模板；`scene #229` 唯一入边来自 `TScene3DForShadow #59`；`#229` 是该阴影场景的 PointCloudProvider。
