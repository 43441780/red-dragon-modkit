# TTimelyReceiverFactoryCarrier · 外观载体表（单字段 `DepictionTemplate` 中转壳）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-carrier` · 状态 **needs_test** · 置信度 **确定**（字段结构 / 计数 / 引用图）；“TimelyReceiver / 延迟加载”的运行时语义 **推测**
>
> 机器可读版：`data/modules/deep/TTimelyReceiverFactoryCarrier.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读解析）+ `data/reports/schema_reference.json`；本次用只读 Python 全部重算。**未启动游戏**。

## 0. 一句话

**外观链上的单字段中转壳**：整类只有 `DepictionTemplate` 一个 ObjectReference，**2968/2968 有值**并**全部**指向 `TDepictionTemplate`；它自己不含模型、开关或参数，作用是让外观模块、步兵武器持有者、光环和全局烟雾特效共用同一种“指向模板的把手”。

- **2968 个实例 / 1 个声明属性 / 2964 个不同模板**：2960 个模板各被 1 个 carrier 指，4 个模板各被 2 个 carrier 指（全是烟雾）。
- **入边 3336 次 / 2594 个不同父对象 / 2965 个不同 carrier**：`TApparenceModelModuleDescriptor.Depiction` 2216、`TWeaponModelHolder` 三个字段 372 + 370 + 372、`THaloModuleDescriptor.Depiction` 5、`TBaseUniteConstantes.GfxFumigene` 1。**没有别的父类或字段**。
- **入度**：2964 个 carrier 恰好被 1 个父引用；**唯一共享 carrier #59219** 被 372 个 `TWeaponModelHolder.GroupDepiction` 引用；**3 个 carrier 零入边**（#114917 / #114996 / #115007）。
- **T-34**：`#19914 → ApparenceModel #28611 → Depiction #41578 → DepictionTemplate #53658`；#41578 与 #53658 各只有 1 条入引用，严格 1:1。T-34 的 Halo 也走本类：`… #34422 → #47332 → #59025`。

## 1. 在对象图里的位置

```text
Unit_T34_85M #19914（TUniteAuSolDescriptor）
└ Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #28611
   │  ControllerName "MainApparenceController" / PickableObject True / GameplayBBoxBoneName "Chassis"
   └ Depiction → TTimelyReceiverFactoryCarrier #41578   ★ 本类，唯一字段：
        └ DepictionTemplate → TDepictionTemplate #53658
             ├ DepictionAlternatives[6] → TDepictionDescriptor #70657..#70662
             │      └ MeshDescriptor → TResourceMultiMaterialMesh #87908 / #87909 / #87910
             ├ Selector → TWreckageAndLodSelector #58999（全库 1832 模板共用）
             ├ Operators[8]（SetToPose / Turret×2 / StateDBWriter / ChassisPorting / CaterpillarTrack / MovementFX / MovementSound）
             └ Actions[11]（[weapon_effet_tag1,tir,1] → …；残骸/烟尘/移动…）

另：Unit_T34_85M.Modules["Halo"] → TModuleSelector #20871 → Default THaloModuleDescriptor #34422
    → Depiction → TTimelyReceiverFactoryCarrier #47332 → TDepictionTemplate #59025
```

- **它指向谁**：只有 `DepictionTemplate → TDepictionTemplate`。没有第二个出字段。
- **谁指向它**（直接用字段，不把 `TModuleSelector` 包壳展开）：`TApparenceModelModuleDescriptor.Depiction`、`TWeaponModelHolder.GfxWeaponModel / GfxSecondaryWeaponModel / GroupDepiction`、`THaloModuleDescriptor.Depiction`、`TBaseUniteConstantes.GfxFumigene`。四个类的 carrier 集合**两两不交**。
- 本类在 `TModuleSelector` 里面吗？**不在**。T-34 的主外观是 `Modules["ApparenceModel"] → TApparenceModelModuleDescriptor` 直挂；只有 Halo 是 `TModuleSelector.Default → THaloModuleDescriptor → carrier`。`Depiction` 是**模块对象自己的字段**，不是 Modules 槽键。

## 2. 全库数据画像

### 2.1 声明属性与填充

`data/reports/schema_reference.json` 的 `TTimelyReceiverFactoryCarrier` 条目：`objects=2968`，`props` 仅 1 条 `DepictionTemplate`（`ObjectReference`，`used=2968 / total=2968`，`fill=1.0`，`meaning=指向 depiction 模板`，`meaning_source=curated`）。

| 属性 | 类型 | 填充（/2968） | 取值分布 |
|---|---|---:|---|
| `DepictionTemplate` | ObjectReference | **2968** | 100% → `TDepictionTemplate`（目标 class_id=53，缺失 0）；去重 2964 个：2960×1 carrier + 4×2 carrier |

独立重算（`core/ndf.py`）：本类 `class_id=47`，2968 个对象；每个对象**恰好 1 个属性**（属性名集合 2968/2968 = `('DepictionTemplate',)`）；PROP id 304（class_id=47）类型为 `T_OBJECTREF`（0xBBBBBBBB）；2968 条目标全是 class_id=53 的 `TDepictionTemplate`。**没有其它声明属性**；carrier 也**没有** `ClassNameForDebug` / `_ShortDatabaseName` 等名字字段（所以 `/unit` 上它只能显示“类名 + #id”）。

**没有可选 / 缺省样本**：全库 2968 个 carrier 都填了这一项，0 个空值、0 个错类型、0 个悬空目标、0 个自环。

### 2.2 入边（谁指向它）

递推扫描全部 126,019 个对象的 ObjectReference：**3336 次，落到 2965 个不同 carrier、2594 个不同父对象**。

| 父类 · 字段 | 引用次数 | 去重父对象 | 去重 carrier | 备注 |
|---|---:|---:|---:|---|
| `TApparenceModelModuleDescriptor.Depiction` | 2216 | 2216 | 2216 | 全库 2263 个该类实例里，有 Depiction 的 2216 个全走本类；1:1 |
| `TWeaponModelHolder.GfxWeaponModel` | 372 | 372 | 372 | 372 个 holder 全有 |
| `TWeaponModelHolder.GfxSecondaryWeaponModel` | 370 | 370 | 370 | 2 个 SOLO 步兵 holder 没有 |
| `TWeaponModelHolder.GroupDepiction` | 372 | 372 | **1** | 372 个 holder **全指同一个 carrier #59219** |
| `THaloModuleDescriptor.Depiction` | 5 | 5 | 5 | 全库仅 5 个 Halo 模块 |
| `TBaseUniteConstantes.GfxFumigene` | 1 | 1 | 1 | 全局常量单例 |
| **合计** | **3336** | **2594** | **2965** | 无其它父类 / 字段 |

- 入度分布：**1 次 = 2964 个 carrier**；**372 次 = 1 个（#59219）**；**0 次 = 3 个（#114917 / #114996 / #115007）**。
- 四类父的 carrier 集不重叠：app∩holder=0、app∩halo=0、holder∩halo=0、gfx 与三者交集=0。因此**不存在一个 carrier 同时被“外观模块 + 武器/光环”混用**的样本；唯一多父的 #59219 只是 `GroupDepiction` 一个字段被 372 个 holder 共用。
- 入边的其他口径提醒：`TWeaponModelHolder` 的 1114 条边只是 **372 个 holder** 的三个字段（372+370+372）；`TApparenceModelModuleDescriptor` 的 2216 条边是 2216 个不同模块。

### 2.3 出边：2968 条 → 2964 个模板

- 2960 个模板被 1 个 carrier 指，4 个模板各被 2 个 carrier 指；**没有**被 3 个以上 carrier 共享的模板。
- 这 2964 个模板的入引用**只有** `TTimelyReceiverFactoryCarrier.DepictionTemplate`（没有 app 或 TSubDepiction 等别的父直接指它们）。
- 全库共有 5175 个 `TDepictionTemplate`：**只有 2964 个在 carrier 链上**；其余 **2211 个**不是通过本类，而是由 `TMissileCarriageSubDepictionMissileInfo.Depiction`（1824 次）、`TSubDepiction.Depiction`（382 次）、`TDepictionPylonSet.Pylons`（22 次）**直接引用**。所以 carrier 不是“所有模板的统一入口”，只覆盖 4 类主要外观来源。
- 4 个被两个 carrier 共享的模板（全是烟雾；两边的 carrier 不同，但模板是同一个）：

| 共享模板 | carrier A → 其父 | carrier B → 其父 |
|---|---|---|
| **111212** | 108468 → app 102853 → `Smoke_Fumi152mm` #94132 | 108751 → app 103235 → `Smoke_Fumi155mm` #94451 |
| **111225** | 108515 → app 102917 → `Smoke_Fumi122mm` #94209 | 108516 → app 102926 → `Smoke_Fumi120mm` #94220 |
| **111269** | 108743 → app 103211 → `Smoke_Fumi105mm` #94377 | 109079 → app 104541 → `Smoke_Fumi107mm` #96847 |
| **111366** | 108865 → app 103616 → `Smoke_Fumi81mm` #95156 | 115183 → app 115181 → `WargameSmokeForTestIA` #115176 |

## 3. T-34 #41578 链（逐项复核）

| 环节 | 对象 | 关键事实 |
|---|---|---|
| 单位 | `Unit_T34_85M` #19914（`TUniteAuSolDescriptor`） | `Modules["ApparenceModel"]` 直挂 #28611；`Modules["Halo"]` 是 TModuleSelector #20871 |
| 模块 | `TApparenceModelModuleDescriptor` #28611 | 5 个属性：`ControllerName=MainApparenceController`、`Depiction=#41578`、`PickableObject=True`、`GameplayBBoxBoneName=Chassis`、`DefaultMultiRenderTypeMaterialPack=TRAN90`；唯一入边 #19914 |
| **载体** | **`TTimelyReceiverFactoryCarrier` #41578** | **只有 `DepictionTemplate → #53658`；入边仅 (28611, TApparenceModelModuleDescriptor, Depiction)；top=True** |
| 模板 | `TDepictionTemplate` #53658 | 入边仅 #41578；6 alternatives #70657..#70662（high / mid / low / wreckedhigh / wreckedmid / wreckedlow），mesh #87908 / #87909 / #87910；8 Operators；Selector #58999 `TWreckageAndLodSelector`；Actions 11 |
| 描述符 / 网格 | #70657…#70662 → #87908 / #87909 / #87910 | 三个 mesh 各被 2 条 descriptor 共用（high+wreckedhigh、mid+wreckedmid、low+wreckedlow）；Selector #58999 被 **1832 个模板**共用 |
| Halo 对照 | #19914 → TModuleSelector #20871 → Default `THaloModuleDescriptor` #34422 → carrier #47332 → template #59025 | #59025：1 条 high → mesh #94137 `Rien.Ase2NdfBin`，3 个 `TCosmeticHaloDesc`（#81201/#81202/#81203：haloSelect 780 / haloHighlight 780 / haloSupply 52000） |

**1:1 判定**：#41578 的入引用**唯一**是 #28611.Depiction；#53658 的入引用**唯一**是 #41578.DepictionTemplate；#28611 的入引用**唯一**是 #19914.Modules["ApparenceModel"]。所以 T-34 原版这一整节是自己独占的，但模板里的 Operator / Action / Selector 子对象是大量共享的（见 §7）。

## 4. 四条调用路线（谁在用本类）

### 4.1 主外观：`TApparenceModelModuleDescriptor.Depiction` — 2216

- 2216 个有 Depiction 的模块全指 `TTimelyReceiverFactoryCarrier`，**2216 个 carrier 全不同**，没有共享；与 47 个走 `GfxDescriptor` 的模块严格互斥。
- 2216 个 carrier 对应到 **2212 个不同模板**：中间的 4 个共享模板就是 §2.3 的四对烟雾。也就是说“T-34 的 carrier 只属于 T-34”不代表“模板一定唯一”。
- 2216 条边中：1832 个来自 `TUniteAuSolDescriptor` 主单位（占全部 2968 个 carrier 的 61.7%），384 个来自 `TUniteDescriptor`（360 导弹 + 24 烟雾/火焰）。

### 4.2 步兵：`TWeaponModelHolder` 三个字段 — 1114 条边 / 372 个 holder

- 全库 **372 个 `TWeaponModelHolder`**，全部挂在 **372 个 `TGroupeCombatModuleDescriptor.GfxWeaponModels`** 下（每个 GroupeCombat 1 个 holder，372 个 GroupeCombat ↔ 372 个单位）。
- 字段组合：**370 个** = `GfxWeaponModel` + `GfxSecondaryWeaponModel` + `GroupDepiction`；**2 个** = `GfxWeaponModel` + `GroupDepiction`（缺 secondary）。
- 缺 secondary 的两个：
  - holder 53386 → owner 41303 → `TModuleSelector` 28301 → **`Unit_Soldat_Allemand_Leger_SOLO` #19862**
  - holder 53410 → owner 41323 → selector 28322 → **`Unit_Soldat_US_Leger_SOLO` #19866**
- **`GroupDepiction` 是唯一共享边**：372 个 holder 全部 → carrier **#59219** → template **#81340**。
  - #81340 只有：1 条 high alternative → mesh #94137 `CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin`（mask 81920）；1 个 operator `TCosmeticMovementSoundOperatorDesc` #94264；Selector #18562 `TDebugDepictionSelector`；无 actions。
  - 即 GroupDepiction 当前是全库共用的一个近占位模板（空网格 + 移动音效）。
- 社区速查表（TK3600）摘要把 `GfxWeaponModel` / `GfxSecondaryWeaponModel` 说成“克隆兵 / Sergeant”的模型槽——可作为语义假设，未实测。

### 4.3 光环：`THaloModuleDescriptor.Depiction` — 5

全库 5 个 `THaloModuleDescriptor`（`ControllerName=HaloController`）各自独占一条 carrier → template（每个都是 1 个 carrier / 1 个模板）：

| `THaloModuleDescriptor`（入口 `TModuleSelector.Default`） | carrier | template | T-34? |
|---|---:|---:|---|
| #34422（selector #20871 `HaloModuleDescriptor`） | 47332 | 59025 | **是** |
| #34544（selector #20998 `InfantryHaloModuleDescriptor`） | 47435 | 59215 | |
| #43701（selector #30800 `HeliHaloModuleDescriptor`） | 55622 | 74525 | |
| #45199（selector #32302 `PlaneHaloModuleDescriptor`） | 56842 | 77148 | |
| #47210（selector #34314 `BuildingHaloModuleDescriptor`） | 58910 | 81098 | |

- T-34 的 #59025 只含 1 条 high → `Rien` 空网格 #94137 + 3 个 `TCosmeticHaloDesc`（选中 / 高亮 / 补给光环半径）。5 个 halo 模板的 Selector 全部是 `TDebugDepictionSelector` #18562，且都只有 1 条 high。
- 注意：这些 `THaloModuleDescriptor` 都在 `TModuleSelector.Default` 里，不是单位直挂；carrier 只是其 `Depiction` 字段的目标。

### 4.4 全局烟雾：`TBaseUniteConstantes.GfxFumigene` — 1

`TBaseUniteConstantes` #18529（顶层单例，19 个字段，本身无入引用）`.GfxFumigene → carrier #18544 → template #18557`。该模板：1 条 high → mesh #18564 `CommonData:/Assets/3D/Editor/FxBatiment.Ase2NdfBin`、Selector #18562 `TDebugDepictionSelector`、1 条 action。**全库只有这 1 条 GfxFumigene 边**。

## 5. 共享 / 1:1 / 例外（本次重算要点）

| 关系 | 数据 | 含义 |
|---|---|---|
| carrier → 父 | 2964 个 carrier 入度 = 1；**#59219 入度 = 372**；3 个入度 = 0 | 绝大部分 carrier 是“某个 owner 私有”的；#59219 是全库唯一的共享 carrier |
| carrier → 模板 | 2964 个 carrier 用 2964 个模板；2960 个模板 1:1，4 个模板 2:1 | 4 对烟雾模板共享；carrier 不同不代表模板独立 |
| 模板 → 父 | 这 2964 个模板的入引用**只有** carrier | 模板是这条链的末端；非 carrier 引用去另一组 2211 个模板 |
| 入边集合 | app / holder / halo / gfx 四类两两不交 | 没有一个 carrier 同时被两类父混用的样本 |

**唯一共享 carrier #59219**：入边是 372 个 `TWeaponModelHolder.GroupDepiction`（372 个 holder 属 372 个 `TGroupeCombatModuleDescriptor`）。改它的模板指针会同时影响全部 372 个步兵组的 GroupDepiction。要单独改，必须 clone carrier 与/或 template。

**3 个无入边 carrier（孤儿）**：

| carrier | template | 模板内容摘要 |
|---:|---:|---|
| 114917 | 114918 | 1 条 high → mesh 114916 `GameData:/Assets/3D/Units/URSS/Helicos/Mi-24_Hind/Mi-24_Hind.Ase2NdfBin`；`TWreckageAndLodSelector #58999`；Operators 4（#58991 / #74559 / #74517 / #74534）；Actions 16 |
| 114996 | 114997 | 6 alternatives 全指 `…/US/Avions/Missiles/Video_Maverick.Ase2NdfBin`；Actions 3 |
| 115007 | 115008 | 6 alternatives 全指 `…/US/Avions/Missiles/Video_Sidewinder.Ase2NdfBin`；Actions 3 |

- 3 个模板的**唯一**入边就是这 3 个 carrier（彼此封闭）；3 个 carrier 都是 top=True，且在全库 126,019 个对象的 ObjectReference 里**没有任何入边**。
- 名字带 `Video_`、`Mi-24_Hind`，疑似过场/视频或旧版残留；是否被引擎按硬编码取用未知。**不能当已验证可用模板**。
- 对照：单位 `Unit_MI24_Hind` #20417、`Unit_AH1_Cobra_Sidewinder` #20305、`Unit_HEMTT_E3` #113400 各自有另外的 carrier/模板（`TDebugDepictionSelector`、1 条 LOD），并不是这三个孤儿 carrier 的父。

**顶层 / TOPO 标志**（只记录，不作语义结论）：`top=True` 1842 个 = 1832 个 AuSol 主外观 carrier + 5 Halo + 1 GfxFumigene + 1 GroupDepiction + 3 孤儿；`top=False` 1126 个 = 384 个 `TUniteDescriptor` 主外观 carrier + 742 个武器 holder carrier。两组都在使用，它**不是**“是否被引用”的开关；含义未验证。

## 6. 怎么用 / 怎么改（`/unit` 对象页 + CLI）

`data/editor/project.json` 已把 T-34 的整条链导入进 206 个模块，对象 id 为 `ttimelyreceiverfactorycarrier_41578`、`tdepictiontemplate_53658`、`tdepictiondescriptor_70657`…、`tresourcemultimaterialmesh_87908`…。

**标准换整套外观（保持隔离）**：

1. **clone carrier**：`unit_editor.py clone-module ttimelyreceiverfactorycarrier_41578 --id g_carrier`。它只复制 `DepictionTemplate` 指针（仍指 #53658）。
2. **决定要不要改模板内容**：
   - 只是换到现成模板（不改其内容）：`set g_carrier DepictionTemplate @tdepictiontemplate_<目标id>`，再接回父（下面第 4 步）。
   - 要改 LOD/Selector/Operators/Actions/SubDepictions：`clone-module tdepictiontemplate_53658 --id g_tpl` → 改 `g_carrier.DepictionTemplate` 为 `@g_tpl` → 继续 clone 要动的 descriptor / mesh（→ operator / action / selector），逐层重接。
3. **重接指针**：`set g_carrier DepictionTemplate @g_tpl`；`TDepictionTemplate.DepictionAlternatives` 指回各自克隆的 descriptor；`TDepictionDescriptor.MeshDescriptor` 分别指向克隆 mesh（T-34 共 6 descriptor / 3 mesh，high+wreckedhigh 等各共用一条 mesh，别只改一条）。
4. **接回父**：主外观 `set g_app Depiction @g_carrier`；步兵则改 `TWeaponModelHolder` 的 `GfxWeaponModel` / `GfxSecondaryWeaponModel` / `GroupDepiction` 中对应的一条；Halo 是 `set <THaloModuleDescriptor> Depiction @g_carrier`。
5. **校验**：`unit_editor.py show ttimelyreceiverfactorycarrier_41578`、`check`。真正要确认外观是否切换必须进战斗（见坑 8）。

**在 `/unit` 页面上**：打开 T-34 → `ApparenceModel` 模块页 → `Depiction` 子对象（carrier 页只有一行 `DepictionTemplate`）→ 点 `TDepictionTemplate` 模板页（LOD 列表 / Selector / Operators / Actions / SubDepictions 才是实体）→ 点 descriptor / mesh。删除引用、接引用与改属性分别对应 `rm-prop` / `set ... @id` / `set`。

**只读确认**：`python core\ndf_explore.py class-objs TTimelyReceiverFactoryCarrier --limit 3` 可看实例；`python core\nest_graph.py Unit_T34_85M --depth 2` 会沿 Depiction 到 carrier / template。

## 7. 坑（务必读）

1. **它不是配置表，也不是模板**：全类只有 `DepictionTemplate` 一个声明属性，2968/2968 全填；无开关、无模型名、无 Selector、无 ID、无名字字段。`/unit` 页上就是“类名 #id + 一根线”，改内容要去 TDepictionTemplate 及以下。
2. **不要就地改共享 carrier**：#59219 被 372 个 `TWeaponModelHolder.GroupDepiction` 引用（template #81340）。改它会让 372 个步兵组的 GroupDepiction 一起变。要单独改先 clone。
3. **4 个模板各被 2 个 carrier 共享**：carrier 不同≠模板独立。111212 / 111225 / 111269 / 111366 分别是四对烟雾；直接改模板的 LOD / Operators / Actions 两型一起变。要分开先 clone template。
4. **克隆是浅的，deep_clone 也漏这一层**：`core/unit_model.py:95-102` 的 `clone_module` 只复制对象自己的 props，引用仍共享；`core/deep_clone.py:19-32` 的 `CLONE_CLASSES` 有 `TApparenceModelModuleDescriptor` 却**没有** `TTimelyReceiverFactoryCarrier` / `TDepictionTemplate` / `TDepictionDescriptor` / `TResourceMultiMaterialMesh`。只 clone 模块或用 `deep_clone.py` 克隆单位后，`Depiction` 仍指原 #41578；必须 clone carrier 并重接。
5. **换指针 ≠ 拥有链**：只把 `Depiction` 换成别人的 carrier 等于整套改用供体模板；此后改模板 / Selector / Operators / Actions 会连供体一起改。要换整套又不想影响供体：clone carrier → clone template → clone 要动的 descriptor / mesh / operator / action，再逐层重接。只想换到现成模板且完全不改其内容时，新 carrier 直指该模板即可。
6. **不是所有 TDepictionTemplate 都经过 carrier**：全库 5175 个模板，carrier 只触达 2964 个；其余 2211 个由 `TMissileCarriageSubDepictionMissileInfo.Depiction`（1824）、`TSubDepiction.Depiction`（382）、`TDepictionPylonSet.Pylons`（22）直接引用。`TSubDepiction` / 导弹挂载子外观不要硬套 carrier。
7. **3 个孤儿 carrier 无入边**：#114917→#114918、#114996→#114997、#115007→#115008。它们有完整模板（Mi-24_Hind / Video_Maverick / Video_Sidewinder）却无人引用；不是 T-34 的替代品，能否被引擎按名字/ID 取用未知，别当已验证模板。
8. **军械库 3D 预览的旧否证**：`archive/shelved/docs/archive/handover/HANDOVER.md` §12.14–12.16（2026-11-19，BJ212）记录：把 `ApparenceModel.Depiction` 改到 T-80 的 carrier #41896、6 个 descriptor 全改 T-80 资源，军械库预览**仍是吉普**；同批 `MaxDamages` 5→99 可见（证明 NDF 加载了）。随后认为军械库预览可能不走 Depiction 链、战斗内当时未测。所以“军械库预览没变”不能证 carrier 无效；验证以战斗内为准（本库未做）。
9. **目标必须是 TDepictionTemplate（class_id=53）**：2968 条全通过，缺失 0。错误目标类、缺失目标、删掉唯一字段，在数据里都没有样本；失败方式（check 报错 / 加载崩溃 / 静默无模型）未知。
10. **T-34 原版可原地改的只是入度 1 的节点**：#41578 / #53658 各只有 1 条入引用；但 #53658.Selector #58999 被 1832 个模板共用、8 个 Operators 与 11 个 Actions 也被多个模板共用。不要因为 carrier / 模板私有，就以为改里面的共享子对象只影响 T-34。
11. **步兵 holder 边数不是恒定 3**：372 个 holder 中 370 个有三字段、2 个 SOLO 步兵缺 `GfxSecondaryWeaponModel`（#53386→#19862；#53410→#19866）。克隆 holder 时按原对象字段来，别想当然补齐第三条。
12. **GroupDepiction 全库只有一条边值**：372 个 `GroupDepiction` 全是 #59219（→#81340，Rien 空网格 + 移动音效 + TDebug selector）。不要把它当“每班独立外观”的字段；它是全库共享占位。
13. **`TimelyReceiver / 及时接收` 是字面翻译**：旧 `editor_zh_labels` 作“及时接收工厂载体”，不代表游戏内有“及时接收 / 工厂”玩法。RTTI 确有 `TTimelyReceiver*` 类，但作用未证；KB 用“外观载体”。
14. **TOPO top 标志别当必填**：1842 top=True / 1126 False，两组都在用（True：AuSol 主外观 1832 + Halo 5 + GfxFumigene 1 + GroupDepiction 1 + 孤儿 3；False：TUniteDescriptor 主外观 384 + 武器 holder 742）。它不是“是否被引用”的开关；含义未知（见 T-CAR-09）。

## 8. 未决问题（open_questions）

1. **TimelyReceiver 的运行时语义**：RTTI 有 `TTimelyReceiver` / `TTimelyReceiverAbstractHolder` / `TTimelyReceiverDepictionHolder` / `TTimelyReceiverModifyLBHolder`，但没有引擎文档、方法名或实测。它究竟是延迟 / 异步加载、缓存，还是仅一层类型把手？何时解析模板？为什么 `TSubDepiction` 可以直接指 `TDepictionTemplate` 而这里要多一层 carrier？均未证。
2. **军械库预览 vs 战斗内渲染**：历史 §12.14–12.16 的 BJ212 否证至今没有战斗内复测结论；本类改链到底在战斗内是否生效、军械库预览是否永远不跟，未做。
3. **3 个无入边 carrier 的用途**：是引擎按 ID/名字硬编码取用（过场/视频/旧版模型残留），还是死数据？能否当模板复用？
4. **372 个 `GroupDepiction` 为什么全指 #59219 → #81340**（Rien 空网格 + 移动音效 + TDebugDepictionSelector）？它预期是何种“组外观”，是否有某处会替换它 / 为什么是占位？
5. **4 个烟雾模板共享是有意还是数据复用**：Smoke_Fumi152mm↔155mm、122mm↔120mm、105mm↔107mm、81mm↔WargameSmokeForTestIA；游戏内改其一会否两型一起变（未测）。
6. **缺省 / 错类型 / 悬空引用的行为**：删 `DepictionTemplate`（0 字段 carrier）、指向 `TDepictionDescriptor` 等非模板、指向不存在 ID，都没有样本；失败方式未知。
7. **TOPO 顶层标志的语义**：1842 True / 1126 False 的 carrier 都在用；它是序列化来源的痕迹还是引擎必需？未测。
8. **carrier 是否在某种 context 下必须存在**：data 里 app / weapon holder / halo / fumigene 都通过它，但 `TDepictionTemplate` 另外三处直接引用（1824 / 382 / 22）说明并非所有模板都需要壳；有没有场景可以直接换到 `TDepictionTemplate` 而不经 carrier（字段类型说不行）未验证。

## 9. 实验规格（全部 `not_run`，由 lead 统一通道执行；本次未启动游戏）

| ID | 改法 | 预期 / 判断 |
|---|---|---|
| **T-CAR-01** | 克隆 T-34 #28611 / #41578；新 carrier 把 `DepictionTemplate` 指到另一辆坦克的模板，接回 T-34 克隆体的 Depiction。分别看军械库预览、进遭遇战部署。 | 战斗内整套 LOD/动作切换 = carrier 是战斗外观入口；军械库可能仍旧模型（旧否证）。两者分叉即复现“预览另走一条路”。 |
| **T-CAR-02** | clone #41578 并 `rm-prop DepictionTemplate`（0 字段 carrier）接回；另试指向不存在的 ID。 | 无模型 / 占位或静默失败；若崩溃 = 唯一字段必填且须可解析。 |
| **T-CAR-03** | carrier 的 `DepictionTemplate` 指到 `TDepictionDescriptor` #70657（或 mesh #87908），`set … @tdepictiondescriptor_70657` 后 check / 启动。 | check 报类型错或加载类型校验失败；验证 class_id=53 约束。 |
| **T-CAR-04** | 取 `Unit_2eme_REP` 的 holder。A 组 clone holder+#59219+#81340，只改 clone 的 GroupDepiction；B 组在测试副本把原 #59219 指到 T-34 模板 #53658。比较它与其他 371 个步兵组。 | B 组 372 个 holder 一起变；A 组只克隆单位变。#81340 是 Rien 空网格+移动音效，改指向后看组外观是否出现模型 / 仅音效变。 |
| **T-CAR-05** | Smoke_Fumi152mm（108468→111212）↔ Smoke_Fumi155mm（108751→同 111212）。clone carrier 108468 / template 111212 后只换 Fumi152mm；两者分别发烟。 | 只换 clone carrier 指针可把对偶解耦；不 clone 直接改 111212，两型一起变。 |
| **T-CAR-06** | 克隆一个 GroupeCombat 单位，分别只改 holder 的 GfxWeaponModel、GfxSecondaryWeaponModel、GroupDepiction；再给两个 2 字段 SOLO（#19862 / #19866）补 GfxSecondaryWeaponModel。 | 三字段各管一块视觉；社区称 GfxWeaponModel 给克隆兵、GfxSecondaryWeaponModel 给 Sergeant（未验）。 |
| **T-CAR-07** | T-34 克隆体的 Depiction 分别指到孤儿 114917 / 114996 / 115007（原链留对照），看渲染 / 报错。 | 可见 = 合法残留/硬编码（Video 暗示过场）；无效 = 遗留。决定能否当模板候选。 |
| **T-CAR-08** | 测试副本只改 template 111212 的一条 mesh FileName，触发 Fumi152mm / Fumi155mm；另改 #58999 或 T-34 Operators/Actions 对照。 | 111212 两个使用者一起变；“carrier 不同 ≠ 模板不共享”。 |
| **T-CAR-09** | 新造 T-34 clone 的 carrier（新 id）：A 组保留 TOPO 表项、B 组去掉，接回 Depiction 看识别。 | 解释 1842 top=True / 1126 False 的分布是否影响解析。 |
| **T-CAR-10** | 离线：`clone-module ttimelyreceiverfactorycarrier_41578 --id g_carrier`、`clone-module tdepictiontemplate_53658 --id g_tpl`、`set g_carrier DepictionTemplate @g_tpl`，show/check 并回读原对象；再 `deep_clone.py` 克隆 Unit_T34_85M 回读 carrier。 | 编辑器浅克隆引用留原对象；deep_clone 的 CLONE_CLASSES 不含 carrier → 克隆单位仍共享 #41578 → 只 clone 模块不能独立换外观。 |

## 10. 证据与来源

### 10.1 关键可核查证据（只读重算 `data/ndf/everything.ndfbin`）

- **schema_reference**：`objects=2968`；props 仅 `DepictionTemplate`（ObjectReference，2968/2968，fill=1.0，curated 释义“指向 depiction 模板”）。
- **声明属性**：class_id=47；2968 个实例属性名集合全是 `('DepictionTemplate',)`；PROP id 304（class 47）类型 T_OBJECTREF；目标 class_id 全 53=`TDepictionTemplate`；无缺失、无自环、无其它声明属性；无名字字段。
- **出边**：2968 → 2964 个模板（2960×1 + 4×2）；4 个共享模板及父见 §2.3；这 2964 个模板入引用**只有** carrier。全库 5175 模板；其余 2211 个只由 `TMissileCarriageSubDepictionMissileInfo.Depiction` 1824 / `TSubDepiction.Depiction` 382 / `TDepictionPylonSet.Pylons` 22 直接引用。
- **入边**：3336 次 / 2965 carrier / 2594 父；六组字段计数 2216 / 372 / 370 / 372 / 5 / 1（app / holder 三字段 / halo / gfx）；四类父的 carrier 集两两不交；入度 2964×1 + 1×372 + 3×0。
- **唯一共享 carrier** #59219 → #81340，372 个 `TWeaponModelHolder.GroupDepiction`（372 个 GroupeCombat holder）；#81340 = Rien #94137 + TCosmeticMovementSoundOperatorDesc #94264 + TDebugDepictionSelector #18562。
- **holder**：372 个，全挂在 372 个 GroupeCombat.GfxWeaponModels 下；370 个三字段、2 个缺 secondary（holder 53386→#19862 SOLO_DE；53410→#19866 SOLO_US）。
- **Halo**：5 个 THaloModuleDescriptor（HaloController）→ 5 个 carrier（47332 / 47435 / 55622 / 56842 / 58910）→ 5 个模板（59025 / 59215 / 74525 / 77148 / 81098）；T-34 是 #34422→#47332→#59025。
- **GfxFumigene**：#18529（TBaseUniteConstantes，top=True，无入边）→ #18544 → #18557（mesh #18564 FxBatiment；TDebug selector #18562；1 action）。
- **孤儿**：114917→114918（Mi-24_Hind，4 ops，16 actions）、114996→114997（Video_Maverick）、115007→115008（Video_Sidewinder）；均无入边、top=True，模板入边只来自自己。
- **T-34**：#19914 → #28611 → #41578 → #53658；#41578 / #53658 / #28611 入引用各 1；#53658：6 alternatives #70657..#70662、8 operators、Selector #58999、Actions 11；mesh #87908/#87909/#87910。
- **TOPO**：top=True 1842 / False 1126（组成见 §5）。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` 5612（`TTimelyReceiverFactoryCarrier`）、9968–9970（`TTimelyReceiverAbstractHolder` / `TTimelyReceiverDepictionHolder` / `TTimelyReceiverModifyLBHolder`）、11499（`TTimelyReceiver`）；另有 refptr/evector 以本类为元素的模板符号（6710–6781、8501–8598）。
- **第三方解析器**：`WRG-Patcher-src … RenderRules.h:218–237` 把 `TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder → {3 字段} → TTimelyReceiverFactoryCarrier → DepictionTemplate → TDepictionTemplate → …` 列为外观路线；`GraphEquivalence.h:74–94` 的 CopySafe 含本类。
- **历史实测**：`HANDOVER.md` §12.14–12.16 记“只有 DepictionTemplate 一个字段”与 BJ212 军械库预览改链无效的否证（详见 §7 坑 8）。
- **编辑器**：`data/editor/project.json` 已导入 T-34 206 个模块（含 `ttimelyreceiverfactorycarrier_41578`、`tdepictiontemplate_53658`）；`core/unit_model.py:95-102` 浅克隆；`core/deep_clone.py:19-32` CLONE_CLASSES 不含本类链；WSD 源 `Type_85_IIA_CHI.unit.wsd:171–175` 也把 carrier 写在 `ApparenceModel.Depiction` 下并内嵌 `DepictionTemplate`。

### 10.2 参考 / 查过的资料

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/03-visual.md`（本类节 + T-34 链）；`docs/modules/deep/TApparenceModelModuleDescriptor.json`；`docs/modules/deep/TDepictionDescriptor.json`（侧证 TDebug selector / carrier 计数）；`docs/UNIT_AUTHORING_GUIDE.md` §3.7 / §4.5；`docs/NDF_DATA_GRAMMAR.md` §5.1；`docs/UNIT_SCHEMA.md`；`docs/modules/00-overview.md`。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §3、§10（`2968 | TTimelyReceiverFactoryCarrier | 延迟加载壳（外观入口）`；line 253 链图）；`archive/research/rd_mod-src/model.md` §3（42397 → 54387 的 Depiction 链，并提醒不要改共享外观）；`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd:171–175`。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（**查过，无本类或字段级说明**；只有材质 / LOD / 动画编辑器语义）；同目录 `effects.md` / `units.md` 同样无本类字段。
- `archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h:218–237`；`GraphEquivalence.h:74–94`。
- `archive/shelved/reverse_engineering/re_rtti.txt`（行号见上）；`archive/shelved/docs/archive/handover/HANDOVER.md` §12.14–12.16；`archive/shelved/tools_legacy/add_new_model.py:37`（TPL_CARRIER=41896）；`archive/shelved/docs/COMPONENT_AUDIT.md` / `UNIT_PROPERTY_SCHEMA.md` / `UNIT_PROPERTY_RESEARCH.md`（旧统计 2968 / 1 字段）。
- `core/unit_model.py:95-102`；`core/deep_clone.py:19-32`。
- Steam 社区：<https://steamcommunity.com/app/251060/discussions/0/558752450924292432> —— 搜索摘要给改模型路线 `Modules > ApparenceModel > Depiction > DepictionTemplate > SubDepictionGenerators`（本次 web_fetch 超时，仅拿到搜索摘要）。
- TK3600 Wargame Red Dragon modding wiki 速查：<https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets> —— 搜索摘要记 `GroupeCombat > TGroupeCombatModuleDescriptor > GfxWeaponModels` 下 `GfxWeaponModel` / `GfxSecondaryWeaponModel` 的用途说法（本次 web_fetch 超时）。
- Modding guide wargame red dragon（Google Docs）：<https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic> —— 入门总览（本次 web_fetch 超时）。
- web_search 关键词：`TTimelyReceiverFactoryCarrier`、`TimelyReceiver Wargame`、`DepictionTemplate ApparenceModel carrier`、`Wargame Red Dragon modding wiki ApparenceModel Depiction` —— **没有公开字段级文档**；`TimelyReceiver` 家族只有本地 RTTI 符号可证。
- 旧浅层 `docs/modules/03-visual.md` 曾写“2,968 实例；2,964 个不同模板，4 个模板各被 2 个载体共用；入边 2216/372/372/370/5/1”——本次逐项复核一致；**新增旧档未写的两个结构点：唯一共享 carrier #59219（372 次入边）与 3 个无入边 carrier**。

> 备注：完整机器可读档案（含全部 key_fields、18 条 evidence、14 条 pitfalls、8 条 open_questions、10 条全部 `not_run` 的 tests）在 `data/modules/deep/TTimelyReceiverFactoryCarrier.json`；本文与之一致。
