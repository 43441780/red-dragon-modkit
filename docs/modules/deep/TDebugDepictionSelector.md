# TDebugDepictionSelector · 调试外观选择器（零字段 / 单档 high）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-debugdepictionsel` · 状态 **needs_test** · 置信度 **确定**（结构/计数）/ 运行时选择键为高置信推断
> 数据：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65…9dc2c8`，375 类 / 1,996 属性 / 126,019 对象）+ 全包复核 `data/orig/_ndfL_131544.orig`（2,664 个 ndfbin）+ 只读 EXE/RTTI。**未启动游戏、未改 NDF。**
> 机器可读版：[`data/modules/deep/TDebugDepictionSelector.json`](../../../data/modules/deep/TDebugDepictionSelector.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`

## 0. 一句话 + 速览

**`TDebugDepictionSelector` 是“没有字段的外观选择器”**：它是 `TDepictionTemplate.Selector` 的五种选择器之一，NDF 声明 **0 个属性**，`everything.ndfbin` 里只有 **#18562** 一个对象，却被 **390 个模板**共用。这 390 个模板清一色只有 **1 条 `SelectorId='high'`** 的 `TDepictionDescriptor`；所以无论引擎是硬编码返回 high 还是取第一条，结果都只会是这唯一的 high 外观。名字叫 Debug，但官方 360 个导弹弹体、14 个烟雾、8 个火焰、2 个测试特效实体、2 架直升机、HEMTT_E3、5 个 Halo 模板、空 GroupDepiction 和 GfxFumigene 都在用它。

| 问题 | 结论 |
|---|---|
| 它是什么 | `TDepictionTemplate.Selector` 的**零字段、单档 high** 选择器；RTTI 类名 `TDebugDepictionSelector@Eugen`（`re_rtti.txt:15552`） |
| 实例 / 声明属性 | everything 中 **1 个对象 #18562**（class_id 56）；**0 个声明属性**（PROP 表 class_id=56 0 行，#18562 `props=[]`） |
| 出边 / 入边 | 出边 **0**；入边 **390**，全部来自 `TDepictionTemplate.Selector`（prop 326） |
| 390 个模板的形态 | 全部 **1 条** `DepictionAlternative`，`SelectorId='high'`；字段只有 DA+Selector（390）、Actions（384）、Operators（9） |
| 描述符 / 网格 | 390 DA → **365** 个不同 descriptor（#81200 被 26 个模板共享）；390 mesh → **365** 个不同 mesh（#94137 被 26 个共享）；88 个不同 FileName |
| 特殊标记 | `AdditionalMaterialTags`：#18565（空）388；#89821（`['HasReflection']`）2（AH1 #55675 / MI24 #56177）；**无 DisabledOperators、无 RequireOthersSkeleton** |
| 谁用（模板口径） | AppModel **383** 模板、Halo **5**、GroupDepiction **1**、GfxFumigene **1** |
| 谁用（单位口径） | App 387 单位（384 `TUniteDescriptor` + 3 `TUniteAuSolDescriptor`）；Halo 2,227 单位；Group 372 单位；**直接单位并集 2,611**；另 1 个全局 GfxFumigene（无单位） |
| 3 个 AuSol 例外 | `Unit_AH1_Cobra_Sidewinder #20305` → #55675、`Unit_MI24_Hind #20417` → #56177、`Unit_HEMTT_E3 #113400` → #113414（**各 1 条 high，无 DisabledOperators**） |
| T-34 | 主外观 #53658 → `TWreckageAndLodSelector #58999`（6 档），**不是本类**；仅 Halo：#19914 → #20871 → #34422 → #47332 → #59025 → **#18562**（1 条 high，3 个 `TCosmeticHaloDesc`） |
| ⚠ Schema 坑 | `schema_reference.json`（365 键）**无本类条目**、`UNIT_SCHEMA.md` 也没有：0 属性类不入；375−365 = 10 个缺类之一。类真实存在（CLAS[56]、#18562） |
| 全包 | 2,664 个 ndfbin 中有 **543 层 / 543 个**同名类对象：1 个 #18562 + 542 个场景层局部副本（536 个 0 入边；6 个 campdyn 层各 1 条 `TDepictionTemplate.Selector` 入边） |

## 1. Schema 与唯一实例

### 1.1 为什么 schema_reference 里搜不到它（重要）

- `data/reports/schema_reference.json` 是 365 个键的 dict，**没有** `TDebugDepictionSelector` 条目；`docs/UNIT_SCHEMA.md` 也没有。
- 原因：`core/schema_reference.py:526–572` 的 `collect()` 只遍历 `props_by_class`（PROP 表里有属性声明的类）。**375 类 − 365 条 = 10 个 0 属性类**，恰好就是 schema_reference 缺失的这 10 个：
  `FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`TBaseClass`、`TCosmeticSetToPoseOperatorDesc`、`TDebugDepictionSelector`、`TLabelTransformScaleAsInterface`、`TMissileCarriageConnoisseurHandler`、`TSequenceCondition_CmdInDeck`、`TUnitIdleManagerArtillerieAutoMoteurDescriptor`、`TWargameResourcesAccesser`。
- 但类真实存在：`data/reports/schema_classes.json` 的 375 名单含它；直接解析 `data/ndf/everything.ndfbin`：`n.classes[56] == 'TDebugDepictionSelector'`，相邻 `TDepictionDescriptor=55`、`TSequencingActionHappening=57`、`TResourceMultiMaterialMesh=58`。
- 同型先例：`docs/modules/deep/TBaseClass.md`、`docs/modules/deep/FxEvent_OnAddToWorld.md` 也记录过“0 属性类缺席 schema_reference”。
- EXE 的类名/字段名字符串块（`data/orig/WarGame3.exe.orig` 0x1631c7c）里：`TDepictionDistanceToCameraBasedSelector` → `TAbstractDepictionSelector` → `TDebugDepictionSelector` → `TDepictionTemplate` → 字段名 `DepictionAlternatives`…；`TDebugDepictionSelector` 与下一个类之间没有属性名，且搜索 `TDebugDepictionSelector.` 0 次——与 0 字段一致。

### 1.2 唯一实例 #18562（everything）

| 项 | 值 |
|---|---|
| 对象 id | **18562** |
| class_id / CLAS 索引 | **56** |
| 声明属性 | **0**（PROP 表 class_id=56 行数 0） |
| 实例属性 | `props=[]`（无 `_ShortDatabaseName` / `ClassNameForDebug`） |
| top 标志 | **True**（在 TOPO 集合） |
| 对象偏移 | 1255947 |
| OBJE 原始记录 | **8 字节**：`38000000abababab`（class_id 56 + END_MARK） |
| 入边 / 出边 | 390 / 0 |
| 入边来源 | 390 × `TDepictionTemplate.Selector`（prop 326，ObjectReference，owner class 53） |

- 全量 ObjectReference 递归扫描（List / MapList / Map 展开；385,763 条引用 / 120,561 个不同目标对象）：**只有这 390 条入边**，没有其它类或字段指向 #18562；它没有出边，前向闭包仅自身。
- 它没有调试名、没有短名；只能按 id 或所属模板定位。

### 1.3 全包扫描：543 个同名对象 = 1 个 #18562 + 542 个场景副本

用 `core/edat.py` 读 `data/orig/_ndfL_131544.orig`，逐层 `ndf.Ndf`：**2,664 / 2,664 个 ndfbin 解析成功（0 失败）**。

- **543 层**含 `TDebugDepictionSelector`，**共 543 个对象**（每层恰好 1 个，全部 `top=True`、0 属性）。
  - 1 个是 `pc\ndf\patchable\gfx\everything.ndfbin` 的 **#18562**；
  - 另外 **542 个是场景层局部副本**：271 个 `ndfscripting.ndfbin` + 265 个 `ndfscriptingadditionalinfos.ndfbin` + 6 个 `ndfscriptingforalternative1.ndfbin`。这些对象使用各自层的局部 class_id（0–44 不等）/局部 object_id，**不是对 #18562 的引用**。
  - 536 个副本 **0 入边**；**6 个 campdyn 层**（`campdyn_2nd_korean_war`、`campdyn_climbnarodnaia`、`campdyn_crown_jewel`、`campdyn_debug`、`campdyn_proto1`、`campdyn_pusan_pocket`）各有 **1 个 TDepictionTemplate.Selector** 指向本层对象；这 6 个模板均为 1 条 high DA + 2 个 `TCosmeticHaloDesc`（与 everything 的 #59215 型 Halo 模板同构）。含 `TDepictionTemplate` 的层共 7 个 = everything + 这 6 个。
- 所以“**1 个实例 #18562、入度 390**”是 `everything.ndfbin` 口径；引用它的模板是 390 个，不是 396 个（场景层不算 #18562 的引用）。

### 1.4 它不是什么

- 不是模块：没有 `ControllerName` / `Selection` / `Fields` / `Default`，不能放进单位 `Modules`；唯一入口是 `TDepictionTemplate.Selector`。
- 不是 `TDebugModuleDescriptor #20881`（单位 Debug 槽）、不是 `TGfxDescriptorDebugLabel`（4 个）、不是 `TDebugLabelDescriptor`（4 个）：它们只是名字里都有 Debug，无引用关系（`TDebugModuleDescriptor.md:153`）。
- 不是 `TDepictionDescriptor`（5 字段）、不是 `TDepictionMissileSelector`（5 字段）、不是 `TLodSelector` / `TWreckageAndLodSelector` / `TDepictionPylonSelector`；后四类都有阈值/键/相机/物理状态等字段。本类 **0 字段**。

## 2. 它做什么：没有字段的“单档 high”选择器

### 2.1 在五类选择器中的位置

| Selector 类 | 对象数 | 模板数 | 字段（阈值/键） | DAs |
|---|---:|---:|---|---|
| `TWreckageAndLodSelector` | 1（#58999） | 1,832 | HighMid/MidLow/Wrecked 阈值 + 6 Key + Camera 等 | 6 档 |
| `TLodSelector` | 1（#94256） | 828 | 3 阈值 + 4 Key | 4 档 |
| `TDepictionMissileSelector` | 55 | 2,103 | HighLimit/HighLimitFar/PhysicalProperty/Camera×2 | high/none |
| `TDebugDepictionSelector` | **1（#18562）** | **390** | **无字段** | **1 条 high** |
| `TDepictionPylonSelector` | 1（#102871） | 22 | HighLimit/HighLimitFar | high/none |

（上表按 `docs/modules/deep/TDepictionTemplate.md` §5 / `TDepictionDescriptor.md` §6；本档只复核 TDebug 一行。）

### 2.2 数据能证明到哪一步

- `TDebugDepictionSelector` 没有任何声明属性（PROP 0 行），`#18562 props=[]`、出边 0。**它不携带任何阈值、Key、相机、物理属性名**。
- 引用它的 390 个模板 **全部**只有 1 条 `DepictionAlternatives`，而该 descriptor 的 `SelectorId` **全部是 high**（390/390）。所以：
  - 如果引擎让 TDebug 返回 `'high'` → 显示唯一 high；
  - 如果引擎取“第一条” → 同一个 descriptor；
  - 如果引擎完全不拿它做 LOD 区分 → 仍是同一个 descriptor。
  三种解释在现有数据上**不可区分**；“恒 high” 是推断，未实测（DBG-T1/T2）。
- 名字带 Debug，但数据上它服务 **2,611 个直接命名单位**（含全部 360 个 Missile_* 弹体与 5 个 Halo 模板等）；若它真只在调试模式生效，这些官方内容会没有外观。故“**不是纯调试物**”是可靠的语义结论；但“为什么叫 Debug”仍是开放问题。
- RTTI 同名类 `.?AVTDebugDepictionSelector@Eugen@@` 存在（`re_rtti.txt:15552`）；同一 RTTI 块还有 `TAbstractDepictionSelector`、`TDepictionDistanceToCameraBasedSelector`、`TDepictionTemplate` 等。没有源码，不据此判断继承。

## 3. 引用拓扑：390 个模板 → 394 carrier 边 → 2,611 个单位

### 3.1 直接入边

全库 ObjectReference 递归扫描：

- **390 条入边 → #18562**，owner 全部为 `TDepictionTemplate`（class 53），prop 326 `Selector`；
- **无其它入边**（不是 Halo 模块字段、不是 carrier 字段、不是单位字段）；
- **0 条出边**。

### 3.2 三类宿主 + 一个全局常量（模板口径 383 / 5 / 1 / 1）

| 入口字段 | 模板数 | owner 对象数 | 载体/模块 | 直接单位数 | 说明 |
|---|---:|---:|---:|---:|---|
| `TApparenceModelModuleDescriptor.Depiction` | **383** | 387 模块 | 387 carrier | **387**（384 `TUniteDescriptor` + 3 `TUniteAuSolDescriptor`） | 387 模块→383 模板：4 个模板各由 2 个 app 模块共享 |
| `THaloModuleDescriptor.Depiction` | **5** | 5 模块 | 5 carrier；5 个 `TModuleSelector` | **2,227**（2,204 AuSol + 23 FOB） | 5 个模板的单位集合两两不交 |
| `TWeaponModelHolder.GroupDepiction` | **1**（#81340） | 372 holder | 1 carrier #59219 | **372**（AuSol） | 372 个 holder→372 个 `TGroupeCombatModuleDescriptor`→372 个 selector→372 单位 |
| `TBaseUniteConstantes.GfxFumigene` | **1**（#18557） | 1 个全局常量 #18529 | 1 carrier #18544 | 0 | 全局烟雾云模板，不挂单位 |

- **carrier 边**：390 个模板 → **394** 条 `TTimelyReceiverFactoryCarrier.DepictionTemplate` 边（4 个模板各 2 条）；**394** 个不同 carrier。
- **模板→carrier→模块**的 owner 字段总边数 = 387 + 372 + 5 + 1 = **765 条边 / 765 个 owner 对象**（与 `TDepictionDescriptor.md:71` 一致）。
- 按模板去重：383 App + 5 Halo + 1 Group + 1 Gfx = **390**。

### 3.3 4 个被两个 AppModel 模块共享的模板

| 模板 | 共享它的两个单位 | 备注 |
|---:|---|---|
| **111212** | `Smoke_Fumi152mm`、`Smoke_Fumi155mm` | 烟雾对 |
| **111225** | `Smoke_Fumi120mm`、`Smoke_Fumi122mm` | 烟雾对 |
| **111269** | `Smoke_Fumi105mm`、`Smoke_Fumi107mm` | 烟雾对 |
| **111366** | `Smoke_Fumi81mm`、`WargameSmokeForTestIA` | 烟雾对（含测试实体） |

（与 `TApparenceModelModuleDescriptor.md:240` 一致；4 个共享模板都是 `TDebug` 单 high + `Rien` 空网格 + `fx_smoke`/`fx_smoke_sound`。）

### 3.4 5 个 Halo 模板（各 2–3 个 `TCosmeticHaloDesc`）

| 模板 | 单位数 | THaloModuleDescriptor | TModuleSelector | carrier | operators |
|---:|---:|---:|---:|---:|---|
| **59025** | 1,291（AuSol，含 T-34_85M #19914） | 34422 | 20871 | 47332 | 81201、81202、81203 |
| **59215** | 372（AuSol） | 34544 | 20998 | 47435 | 81335、81336 |
| **74525** | 262（AuSol） | 43701 | 30800 | 55622 | 89829、89830、89831 |
| **77148** | 279（AuSol） | 45199 | 32302 | 56842 | 91320、91321、89831 |
| **81098** | 23（`Building_FOB_*`，`TUniteDescriptor`） | 47210 | 34314 | 58910 | 94083、94084、81203 |

- 单位集合两两不交，合计 **2,227** = 2,204 `TUniteAuSolDescriptor` + 23 `TUniteDescriptor`。
- 5 个模板全部 DA = **#81200**（→ mesh **#94137** `Rien.Ase2NdfBin`，空网格）、tag #18565（空）、无 Actions、2–3 个 `TCosmeticHaloDesc`。**它们的外观只是光环/圈，网格是占位**；改圈要看 `TCosmeticHaloDesc.DefaultRadius` / `CircleDrawer`，不是 mesh。
- 共享的 halo 算子：`#89831` 同时给 74525/77148；`#81203` 同时给 59025/81098。

### 3.5 Unit 并集 2,611

- 并集 = **2,611** = **2,204 `TUniteAuSolDescriptor`** + **407 `TUniteDescriptor`**
  - 407 = 360 `Missile_*` + 14 `Smoke_*` + 8 `Fire_*` + 23 `Building_FOB_*` + 2 `Wargame*ForTestIA`
- App 387 ∪ Halo 2,227，交集恰 **3** 个 AuSol（AH1 #20305、MI24 #20417、HEMTT #113400）；Group 372 **完全等于** Halo #59215 的 372 个单位（⊂ Halo）。
- 与 `TAdditionalMaterialTags.md:142–145` 的“**2,611 个直接命名对象**（2,204 AuSol + 407 TUniteDescriptor）”完全一致；旧浅档 `units_using=2612` = 2,611 + 1 个 GfxFumigene 模板。**不是 2,612 个单位**。

### 3.6 390 个模板本身

- 字段只有 4 种：`DepictionAlternatives` 390、`Selector` 390、`Actions` 384、`Operators` 9。
  - 组合：`DA+Selector+Actions` **381**；`DA+Selector+Operators` **6**（5 Halo + #81340）；`DA+Selector+Actions+Operators` **3**（#55675、#56177、#113414）。
  - 无 `SubDepictions` / `SubDepictionGenerators` / `Constants`。
- Actions 共 **1,151** 对（26 种 key×目标类）：
  - `fx_fire` 369、`fx_propulsion_on` / `fx_propulsion_off` 各 360、`fx_smoke` / `fx_smoke_sound` 各 11；
  - `Fx_Cadavre_OnCrash` / `_Fire` / `_Sticker` 各 3；`Stress_1/2 × fumee_bateau/noire` 各 3；
  - `weapon_effet_tag*` 共 13（AH1 4 + MI24 9）；`FX_Helice_1/2` 各 2；`fx_deplacement` 1（HEMTT）；`fumigene` 1（GfxFumigene）。
  - 组成：360 missile 模板 ×3 = 1,080；11 smoke 模板 ×2 = 22；9 fire 模板 ×1 = 9；3 AuSol = 39（13+18+8）；GfxFumigene = 1；合计 1,151。
- Operators：**9 个模板、30 个条目、25 个不同对象**。
  - `TCosmeticHaloDesc` 14、`TCosmeticMovementSoundOperatorDesc` 4、`TCosmeticHingeOperatorDesc` 3、`TCosmeticRotorPortingDesc` 2、`TCosmeticSetToPoseOperatorDesc` 2、`TCosmeticTurretOperatorDesc` 1、`TCosmeticStateDBWriterOperatorDesc` 1、`TCosmeticChassisPortingDesc` 1、`TCosmeticWheelsOperatorDesc` 1、`TCosmeticMovementFXOperatorDesc` 1。
  - 逐模板：55675 `[74641,74642,74643,74517,74534]`；56177 `[58991,74559,74517,74534]`；59025 `[81201,81202,81203]`；59215 `[81335,81336]`；74525 `[89829,89830,89831]`；77148 `[91320,91321,89831]`；81098 `[94083,94084,81203]`；81340 `[94264]`；113414 `[58991,59316,59060,58996,58997,59726]`。
- DepictionAlternatives：**390 个模板均为 1 条**；390 条 DA 引用 **365 个不同** `TDepictionDescriptor`（364 个各 1 次 + **#81200 26 次**）；DA 只有 3 个字段：`SelectorId`、`MeshDescriptor`、`AdditionalMaterialTags`；**DisabledOperators 0/390、RequireOthersSkeleton 0/390**；Tags：**#18565**（空）388、**#89821**（`Tags=['HasReflection']`）2（只在 #55675、#56177）。
- 网格：**365 个不同** mesh（#94137 26 次），**88 个不同 FileName**；前 10：Strela 28、Rien 26、TOW 21、AIM_9_Sidewinder 21、Malyutka 17、Konkurs 12、QW_2 12、Bastion 11、Stinger 11、AGM_65_Maverick 9。

## 4. 典型样本（全链 id 可复查）

### 4.1 最大宗：导弹弹体（360 个 `Missile_*` 模板）

```
Missile_9M113_Konkurs #96976 (TUniteDescriptor)
  └ Modules[?]{ApparenceModel} → TApparenceModelModuleDescriptor #104597 (MainApparenceController)
      └ Depiction → TTimelyReceiverFactoryCarrier #109084
          └ DepictionTemplate → TDepictionTemplate #111555
              ├ DepictionAlternatives[0] → TDepictionDescriptor #112062 (SelectorId='high')
              │     └ MeshDescriptor → TResourceMultiMaterialMesh #112440
              │           FileName = GameData:/Assets/3D/Units/Ammo/Missiles/Konkurs.Ase2NdfBin
              ├ Selector → TDebugDepictionSelector #18562
              └ Actions: fx_propulsion_on / fx_propulsion_off / fx_fire
```

- 每个 missile 模板：1 条 high、3 个 actions、0 operators；无 `SubDepictions`/`Constants`。
- 所有 360 个 missile 模板合计 1,080 个 action 对（fx_fire 360、fx_propulsion_on/off 各 360）。
- 360 个 Missile_* 模板的 FileName 在 88 个不同路径中，常见：Strela / TOW / AIM_9_Sidewinder / Malyutka / Konkurs / QW_2 / Bastion / Stinger / Maverick。

### 4.2 烟雾/火焰（14 Smoke_* + 8 Fire_* + 2 Test = 24 个单位，20 个模板）

```
Smoke_Fumi152mm #94132 (TUniteDescriptor)
  └ ApparenceModel #102853 (SmokeApparenceController, DefaultVisibility=True)
      └ Depiction → carrier #108468 → TDepictionTemplate #111212
          ├ DepictionAlternatives[0] → #81200 (high, tag #18565) → mesh #94137 Rien.Ase2NdfBin
          ├ Selector → #18562
          └ Actions: fx_smoke → TSequencingActionHappening, fx_smoke_sound → TSoundHappening

Fire_Napalm #95915 → ApparenceModel #103998 (FireApparenceController) → carrier #108920
  → template #111409 → DA #81200 / mesh #94137 → Actions: fx_fire
```

- 20 个模板中 11 个 smoke（2 actions：fx_smoke + fx_smoke_sound）、9 个 fire（1 个 fx_fire）；4 个模板由 2 个 smoke 单位共享（§3.3）。
- `Smoke_Fumi152mm` 的模板 #111212 与 `Smoke_Fumi155mm` 共享；`WargameSmokeForTestIA #115176` 也通过 #111366 与 `Smoke_Fumi81mm` 共享；`WargameFireForTestIA #115171` → 模板 #115182。
- 这些 smoke/fire 模板的 ApparenceModel 都有 `DefaultVisibility=True`（24/24，TApparenceModel 深档）。

### 4.3 3 个 AuSol 例外（主外观，单 high）

| 单位 | 模板 | DA / mesh / FileName | 标签 | Operators | Actions |
|---|---|---|---|---|---:|
| `Unit_AH1_Cobra_Sidewinder #20305` → App #30889 → carrier #43788 | **#55675** | #74640 / #89902 / `GameData:/Assets/3D/Units/US/Helicos/AH-1E_Cobra/AH-1S_Cobra.Ase2NdfBin` | **#89821** `HasReflection` | 3 Hinge(#74641–74643) + MovementSound #74517 + RotorPorting #74534 | 13 |
| `Unit_MI24_Hind #20417` → App #31542 → carrier #44439 | **#56177** | #75738 / #90543 / `GameData:/Assets/3D/Units/URSS/Helicos/Mi-24_Hind/Mi-24_Hind.Ase2NdfBin` | **#89821** `HasReflection` | SetToPose #58991 + Turret #74559 + MovementSound #74517 + RotorPorting #74534 | 18 |
| `Unit_HEMTT_E3 #113400` → App #113403 → carrier #113410 | **#113414** | #113415 / #113416 / `GameData:/Assets/3D/Units/US/M978_HEMTT/M978_HEMTT.Ase2NdfBin` | #18565（空） | SetToPose #58991 + StateDBWriter #59316 + ChassisPorting #59060 + Wheels #58996 + MovementFX #58997 + MovementSound #59726 | 8 |

- **AH1 / MI24**：`TDebug` 是唯一主外观模板（1 条 high）。两台都还在 `TAllUnits.PlayableUnits`（下标 1672 / 1784）与 ShowRoom 名单里，但缺 `ProductionYear`/`UnitTypeTokens`（AH1 还缺 `Nationalite`）、`MaxDeployableAmount` 全 0，像测试/占位（`THeliApparenceModuleDescriptor.md:122,167`）。它们也是全 390 模板里仅有的 2 个使用 `#89821` 的。
- **HEMTT_E3**：不在 `TAllUnits.PlayableUnits`、不在 Otan/Pact 名单、`ShowInMenu` 全 False、缺 `ProductionYear`/`UnitTypeTokens`/`MaxPacks`/`CoutEtoile`/`IsPrototype`（`TUniteAuSolDescriptor.md:339–340`；`TUniteDescriptor.md:594`）。模板 `Actions` 8 个（3 个 Cadavre + 4 个 Stress + `fx_deplacement` → #59010 轮式），6 operators；**没有 `fx_propulsion_on/off`、`fx_fire`、`FX_Helice`**。它的 #113414 同时是 `TCosmeticChassisPortingDesc`、`TCosmeticMovementFXOperatorDesc`、`TCosmeticStateDBWriterOperatorDesc`、`TCosmeticHingeOperatorDesc` 等深档的“唯一单 high 例外”。
- 三者都没有 `DisabledOperators`（单档 high 无低档可禁）；这使 6 LOD 模板的“low/wrecked 禁用 token”统计少了它们（正常现象，不是丢失字段）。

### 4.4 T-34_85M：只在 Halo 分支

```
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
  ├ Modules[10]{ApparenceModel} → TApparenceModelModuleDescriptor #28611
  │     └ Depiction → carrier #41578 → TDepictionTemplate #53658 → Selector #58999 (TWreckageAndLod)
  │       6 条 DA（high/mid/low/wreckedhigh/wreckedmid/wreckedlow）；不是本类
  └ Modules[13]{Halo} → TModuleSelector #20871 (HaloController)
        └ Default → THaloModuleDescriptor #34422
            └ Depiction → carrier #47332 → TDepictionTemplate #59025
                ├ DepictionAlternatives[0] → #81200 (high) → mesh #94137 Rien.Ase2NdfBin
                ├ Selector → **TDebugDepictionSelector #18562**
                └ Operators: #81201 (haloSelect, r=780), #81202 (haloHighlight, r=780),
                             #81203 (haloSupply, r=52000)
```

- #59025 被 **1,291** 个单位共享（含 T-34_85M #19914、T-34_85M1 #19915 等）。
- 若在 /unit 里“T-34 → Halo 模块”看到本类，这是正确的；若想改 T-34 的模型 LOD/残骸，去 #53658 的 #58999 分支（6 档）。

### 4.5 GroupDepiction：372 个步兵班的空占位

```
372 × TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder（372 个，一 holder 一个）
  └ GroupDepiction → TTimelyReceiverFactoryCarrier #59219（唯一）
      └ DepictionTemplate → TDepictionTemplate #81340
          ├ DepictionAlternatives[0] → #81200 (high) → #94137 Rien.Ase2NdfBin
          ├ Selector → #18562
          └ Operators[0] → #94264 TCosmeticMovementSoundOperatorDesc（Infanterie_Run.wav，无 Actions）
```

- 372 个 holder → 372 个 module → 372 个 `TModuleSelector` → **372 个 `TUniteAuSolDescriptor`**，恰好与 Halo #59215 的 372 个单位重合。
- 这不是“第三个兵员模型”；是空网格占位 + 移动声。原地改 #81340/#59219/#81200 会同时改 372 个班。

### 4.6 GfxFumigene：无单位的全局烟雾云模板

```
TBaseUniteConstantes #18529 (top, 0 入边; 19 字段).GfxFumigene
  → TTimelyReceiverFactoryCarrier #18544 → TDepictionTemplate #18557
      ├ DepictionAlternatives[0] → #18561 (high) → mesh #18564
      │     FileName = CommonData:/Assets/3D/Editor/FxBatiment.Ase2NdfBin
      ├ Selector → #18562
      └ Actions['fumigene'] → TSequencingActionHappening #18563 …
```

- #18557 无 Operators；它不在任何单位的可达链里（全局常量单例）；这是“2,612 = 2,611 + GfxFumigene”里的那个 1。
- 不是 `TSmokeModuleDescriptor` 的烟幕玩法参数；是全局烟雾命令/效果标记模板（`TBaseUniteConstantes.md:94–114`）。

## 5. 共享清单（改前必须 clone）

| 对象 | 类 | 被多少模板/用户引用（本类 390 模板口径） | 备注 |
|---:|---|---:|---|
| **18562** | TDebugDepictionSelector | **390 模板** | 0 字段；别动引用关系 |
| **81200** | TDepictionDescriptor（high） | **26 模板** | 5 Halo + #81340 + 20 smoke/fire/test；Rien 空网格、tag #18565 |
| **94137** | TResourceMultiMaterialMesh | 26 模板 | 经 #81200 |
| 18565 | TAdditionalMaterialTags | 388 模板 | 空 Tags |
| 89821 | TAdditionalMaterialTags | 2 模板 | `Tags=['HasReflection']`，仅 AH1/MI24 |
| 59025 | TDepictionTemplate | 1,291 单位 | Halo；T-34 在其中 |
| 59215 | TDepictionTemplate | 372 单位 | Halo（2 个 halo 算子） |
| 74525 | TDepictionTemplate | 262 单位 | Halo |
| 77148 | TDepictionTemplate | 279 单位 | Halo |
| 81098 | TDepictionTemplate | 23 单位 | Halo（FOB） |
| 81340 / 59219 | TDepictionTemplate / carrier | 372 holder | GroupDepiction 空占位 |
| 58991 | TCosmeticSetToPoseOperatorDesc | 2 模板（56177、113414） | 其他 1,830 个模板也用它 |
| 74517 | TCosmeticMovementSoundOperatorDesc | 2 模板（55675、56177） | 4 个 TDebug 模板有 MovementSound（另一个 #94264 / #59726） |
| 74534 | TCosmeticRotorPortingDesc | 2 模板（55675、56177） |  |
| 89831 / 81203 | TCosmeticHaloDesc | 2 模板各 | 89831: 74525/77148；81203: 59025/81098 |

- 模板→carrier：**394 条边 / 394 个不同 carrier**（4 个模板各被 2 个 AppModel 模块共享）；carrier 本身不再共享（除 #59219 被 372 holder 共享）。
- 上述表格只统计“本类 390 个模板内”的引用；这些对象在全库还有别的用户（例如 #58991 全库被 1,832 个模板用，含本子集的 56177、113414）。

## 6. 怎么用 / 怎么改（操作清单）

1. **在 /unit 对象页**：本类显示“**0 个声明属性**、不可编辑”。不要给它做字段表单。它不是模块，不能挂单位 `Modules`；它是 `TDepictionTemplate.Selector` 的引用目标。
2. **定位**：在模板页看 `Selector` 是否 → #18562；模板页应显示“1 个 DepictionAlternatives，全为 high”。
3. **换模型（单档）**：clone `TDepictionDescriptor` → clone `TResourceMultiMaterialMesh` → 改 `FileName`（.Ase2NdfBin，需入包）→ 把 clone 模板/描述符接回去。对 #111555 之类的独享链可直接改（但仍建议 clone）；对 #59025/#59215/#81340/#81200 这类共享链要 clone 到单位自己的分支。
4. **改模板行为**：在 `TDepictionTemplate.Actions`（MapList）里改/加键 → 目标 happening 链；在 `Operators` 里改算子顺序或 clone 算子。注意 390 模板中只有 9 个有 Operators、384 个有 Actions；无 Operators 的模板不能再删。
5. **升级成多 LOD**：TDebug 没阈值/Key，**不能原地加档**。clone `TWreckageAndLodSelector #58999` 或 `TLodSelector #94256`，配置阈值/Key，给 DA 匹配 SelectorId 并加 `DisabledOperators`/`RequireOthersSkeleton`。换 selector 类时同时改 alternatives 的 SelectorId 集合。未实测（DBG-T3）。
6. **新建单档模板**：`Selector=#18562`，`DepictionAlternatives` 放 1 条 `SelectorId='high'`。对普通可玩单位主外观，请复用 `TWreckageAndLodSelector #58999`（6 档）/`TLodSelector #94256`（4 档），不要滥用 TDebug。
7. **不要**：不要给 #18562 写属性；不要改 #18562 的引用关系来“换外观”（390 模板会一起变）；不要改共享描述符/模板；不要将 TDebug 指向不存在的 high DA（会没有外观，未测）；不要把 TDebug 误认为 `TDebugModuleDescriptor`。

## 7. 坑（必读）

1. **schema_reference 搜不到 ≠ 不存在**：365 键里没有本类；它是 10 个 0 属性缺类之一。用 `schema_classes.json` / CLAS[56] / #18562 验证。
2. **0 字段**：不要造 `HighMidLimit` / `HighKey` / `PhysicalProperty` / `Camera`。`ndf_edit.set_scalar` 对未声明属性会 KeyError；不要二进制强加。
3. **不是模块**：无 `ControllerName`/`Selection`/`Default`；不能进 `Modules`。唯一落点 `TDepictionTemplate.Selector`（prop 326）。
4. **Debug 家族混淆**：`TDebugModuleDescriptor #20881`、`TGfxDescriptorDebugLabel`（4 个）、`TDebugLabelDescriptor`（4 个）都与本类无关。
5. **Debug ≠ 调试专用**：390 模板 / 2,611 个单位在用（360 个 Missile_* 等）。
6. **390 模板 ≠ 390 单位**：394 carrier 边；383 AppModel→387 单位；5 Halo→2,227；1 Group→372；并集 2,611；3 个 AuSol 同时在 App 与 Halo。别混“模板数”“carrier 边数”“单位数”。
7. **共享重**：#18562（390 模板）、#81200（26 模板）、#94137（26）、#59025（1,291 单位）、#59215（372）、#74525（262）、#77148（279）、#81098（23）、#81340（372 holder）。改前 clone。
8. **不要给 TDebug 模板加 LOD**：全部 1 条 high，且无 DisabledOperators / RequireOthersSkeleton / SubDepictions / Generators / Constants；多档要换 selector 类并重建 Key。
9. **“恒 high”未测**：数据上三种解释不可区分；不要把推断写成事实（DBG-T1/T2）。
10. **3 个 AuSol 例外别当典型**：AH1/MI24 缺元数据；HEMTT 在 PlayableUnits/Otan/Pact 全无、ShowInMenu 全 False。不要拿它们推“普通可玩车辆=单档”。
11. **T-34 主外观不是 TDebug**：仅 Halo 模板 #59025；主模板 #53658→#58999。
12. **Halo/Group 的网格是空的**：`Rien.Ase2NdfBin`；改圈用 `TCosmeticHaloDesc.DefaultRadius`/`CircleDrawer`，不是 mesh。
13. **旧 units_using 2612** = 2,611 直接命名对象 + 1 个 GfxFumigene，不是 2,612 单位；旧浅档 1/2612/0/readonly 是旧口径。
14. **全包 542 个场景副本**：每层 1 个局部 TDebug（局部 id，不是 #18562 的引用）；536 个 0 入边；6 个 campdyn 层各 1 条本地模板入边。不要把它们计入 #18562 入度。
15. **top 标志**：#18562 top=True；场景副本全 True；很多 `TUniteDescriptor` carrier top=False。不要用 top 推断是否被引用。
16. **大小写/键名**：全部 `high`（小写）；换 selector 后 key 由新类自行定义。

## 8. 测试规格（全部 `not_run`，由 lead 的统一通道执行；子 Agent 未启动游戏）

| id | 状态 | 实验 | 预期/判读 |
|---|---|---|---|
| **DBG-T1** | not_run | clone T-34 链（#53658 模板+#41578 carrier，保持 6 条 DA），把 `Selector` 从 #58999 换成 **#18562**；近/中/远 + 击毁后观察。A=原版基线。 | 若恒返回 high → 所有距离/残骸只显示 high（#70657 网格），mid/low/wrecked 永不出现；某档消失/报错 → 找不到 key 或无回退；仍按距离切 → 选择器不只按自身字段（可能性低）。 |
| **DBG-T2** | not_run | clone AH1 单 high 模板+链，把唯一 DA #74640′ 的 `SelectorId` 从 `high` 改为 `mid`（B）或 `high2`（C）；Selector 仍 #18562；A=原 high。观察渲染。 | 若 A/B/C 都渲染 → TDebug 不按 SelectorId 匹配（取第 1 条或忽略 key）；若仅 A 渲染 → TDebug 返回字面量 `high`。注意 AH1 #20305 缺元数据，可能需先补齐（THeliApparence 深档）。 |
| **DBG-T3** | not_run | clone AH1 模板 + clone #58999 为 `sel′`（配阈值/Key），给模板加 high/low 两条匹配 DA + Operators；看是否切换。再试仅 high DA 的缺 key 回退。 | 预期只有换成有阈值/Key 的 selector 才能多档显示；SelectorId 必须与 Key 对上。缺 key 时若仍显示 high → 回退；若消失 → 必须补全候选 DA。 |
| **DBG-T4** | not_run | 静态：`core.ndf_build.clone_object(18562)` → X（预期 0 props、8 字节、top=True）。运行时：clone AH1 模板′ Selector 指 X，另一个指原 #18562；对比显示；也测 X 被两个模板共享。 | 预期 X 与 #18562 等价；若只有原对象能显示 → 按对象身份缓存/注册（clone 不可行）；若都正常 → 可 clone/共享。top 是否影响未测。 |
| **DBG-T5** | not_run | 静态负试验：对 #18562 调 `ndf_edit.set_scalar(18562,'HighMidLimit',1)` 或 `'HighKey'`；再试二进制加未声明属性 / 给 #81200 的 DA 加 `DisabledOperators`；记录报错。 | 预期 set_scalar KeyError；未声明属性违反 NDF 严格 schema（全库越界 0）；解析/加载应拒绝。是设计限制不是 bug。 |

## 9. 未知项（open questions）

1. **运行时选择语义**：返回字面量 `high`、取 `DepictionAlternatives[0]`，还是不参与 LOD 切换？数据只知 390/390 模板只有 high，三种解释不可区分（DBG-T1/T2）。
2. **为什么叫 Debug**：RTTI 有同名类，与 `TAbstractDepictionSelector` / `TDepictionDistanceToCameraBasedSelector` 相邻；无源码/官方文档说明调试专用还是早期默认 selector。
3. 是否允许非 high 的 SelectorId，或给 TDebug 模板加 low 会不会显示？无阈值字段，推测恒 high；未测（DBG-T1/T2）。
4. SelectorId 比较是否区分大小写、是否允许空格/其它键？本族全部 high，无对照样本。
5. 3 个 AuSol 例外为何用 TDebug：AH1/MI24 缺元数据、MaxDeployableAmount=0；HEMTT 不在 PlayableUnits、ShowInMenu 全 False。是开发残留还是有意单档？无说明。
6. 为什么这 390 模板都没有 `DisabledOperators`/`RequireOthersSkeleton`/`SubDepictions`/`Generators`/`Constants`？是单档简化还是模板基线不同？加 LOD 应补什么未验证。
7. AH1/MI24 的 `AdditionalMaterialTags #89821=['HasReflection']` 渲染效果未知（其余 388 为空 #18565）。
8. top 标志含义：#18562 top=True；542 场景副本也全 True；TOPO 是否参与运行时/导出未做存盘测试。
9. 场景层 542 个 TDebug 局部副本的来源/用途：536 个无入边；6 个 campdyn 各被 1 个 2-Halo 模板引用。为什么每层都打包一个空选择器？是否导出器按引用闭包生成？未查。
10. `TAbstractDepictionSelector` 的类层次/虚函数实现：RTTI 有该类名与 `TDepictionDistanceToCameraBasedSelector` 等，但 NDF 没有抽象基类对象；TDebug 的继承与 C++ 消费点未反汇编。
11. 只检查本工作区 `data/ndf/everything.ndfbin` 与 `data/orig/_ndfL_131544.orig`；其它补丁版本是否仍是 390 模板/1 对象？旧 units_using=2612 来自别的口径还是版本？
12. 把 #18562 赋给新模板 / clone selector 是否 100% 可行（DBG-T4）？存档/读档后仍可用吗？

## 10. 证据与复算

- **只读重算** `data/ndf/everything.ndfbin`（SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）：classes=375、properties=1,996、objects=126,019；`n.classes.index('TDebugDepictionSelector')=56`；class_id=56 的 PROP 行 0；唯一对象 **#18562**（class 56、props=[]、offset 1255947、top=True、`38000000abababab`）。
- **全量引用扫描**：385,763 条 ObjectReference、120,561 个不同目标；指向 #18562 的 390 条全部来自 `TDepictionTemplate.Selector`（prop 326，class 53）；出边 0。
- **390 模板**：均 DA=1、SelectorId=high（390/390）；字段：DA+Selector 390、Actions 384、Operators 9；组合 381/6/3；无 SubDepictions/子生成器/Constants。
- **390 DA → 365 descriptor**（#81200 26 次）；**390 mesh → 365 mesh**（#94137 26 次）；88 个 FileName；DA 只 3 字段；DisabledOperators 0/390；RequireOthersSkeleton 0/390；tag #18565 388 / #89821 2。
- **Host**：390 模板 → 394 carrier 边 / 394 不同 carrier → 387 AppModel、5 Halo、1 Group（#59219 372 条边）、1 GfxFumigene；owner 字段 765 条边。模板去重 383/5/1/1。
- **单位**：App 387（384 TUniteDescriptor + 3 AuSol）；Halo 2,227（2,204 AuSol + 23 FOB）；Group 372；并集 **2,611** = 2,204 AuSol + 407 TUniteDescriptor（360 Missile + 14 Smoke + 8 Fire + 23 FOB + 2 测试）；交集 3；Group=Halo #59215。
- **Actions 1,151 对 / Operators 9 模板 30 项 25 个对象**（见 §3.6 明细）；5 个 halo 模板 #81200 空网格。
- **样本链**：Missile_9M113_Konkurs #96976→…→#111555；Smoke_Fumi152mm #94132→…→#111212；AH1 #20305→#55675；MI24 #20417→#56177；HEMTT #113400→#113414；T-34 #19914 Halo→#59025、主外观 #53658→#58999；Group #81340→#59219；GfxFumigene #18529→#18557；全链 id 见 §4 与 JSON samples。
- **全包**：`data/orig/_ndfL_131544.orig` 2,664 个 ndfbin，0 失败；543 层 / 543 个对象；everything 1 个 + 场景层 542 个（536 无入边；6 campdyn 各有 1 个本地 TDepictionTemplate.Selector 入边，模板均 1 high DA + 2 Halo）；含 TDepictionTemplate 的层 7 个。
- **EXE/RTTI**：re_rtti.txt:15552；WarGame3.exe.orig 0x1631c7c、0x1bd9568；0 条属性反射串；邻接 TAbstractDepictionSelector / TDepictionDistanceToCameraBasedSelector / TDepictionTemplate。
- **社区**：11 个 rd_mod `.unit.wsd` 各 1 次，均在 Halo 模板（XJU9_ZTZ_99A_CHI.unit.wsd:1028、ztz99a-toolkit-original.unit.wsd:1031 等）；Toolkit visuals.md/其它 md 与 rd_mod docs 无 selector 字段说明；web_search 2026-12-22 无直接命中。
- **旧浅档**：UNIT_PROPERTY_SCHEMA.md:285 `TDebugDepictionSelector | 1 | 2612 | 0 | readonly`（units_using 2612 = 2,611 + GfxFumigene）；TBaseClass.md:340 / FxEvent_OnAddToWorld.md 记录 10 个零属性 class 的 schema_reference 缺条先例。
- **跨档对照**：TDepictionTemplate.md:69/99/211/217/257；TDepictionDescriptor.md:71/75/153/242；TAdditionalMaterialTags.md:94/100；TCosmeticChassisPortingDesc.md:49/212；TCosmeticMovementFXOperatorDesc.md:110/232；THeliApparenceModuleDescriptor.md:122/167；TUniteAuSolDescriptor.md:339–340；TUniteDescriptor.md:594 —— 数字/结论均一致（个别旧文写 384 AppModel/383 时，本档按 383 模板 / 387 模块 / 387 单位校正）。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式/验收标准）
- `docs/modules/00-overview.md`；`docs/modules/03-visual.md:100,167,169`；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.3；`docs/UNIT_SCHEMA.md`；`docs/UNIT_AUTHORING_GUIDE.md`（grep 过 TDebugDepictionSelector/ Debug，无本类专条）
- `data/reports/schema_reference.json`（365 键，**无本类**）；`core/schema_reference.py:526–572`（collect 只遍历有属性声明的类）；`data/reports/schema_classes.json`（375 名单含本类）
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65…9dc2c8`；375 类 / 1,996 属性 / 126,019 对象）；只读复算脚本 `%TEMP%\dbgsel_*.py`
- `data/orig/_ndfL_131544.orig`（`core/edat.py` 全包 2,664 个 ndfbin，0 失败）
- `docs/modules/deep/TDepictionTemplate.md` / `.json`（§2.2、§5、§7；390 模板、0 字段、1 条 high）
- `docs/modules/deep/TDepictionDescriptor.md` / `.json`（394 carrier 引用；387+5+1+372；#81200 26 个；名字叫 debug 实际并非纯调试）
- `docs/modules/deep/TDepictionMissileSelector.md`（五类 selector 对照；TAbstractDepictionSelector RTTI）
- `docs/modules/deep/TApparenceModelModuleDescriptor.md:75,145–147,240`（2216 carrier / 2212 模板；4 个共享模板 111212/111225/111269/111366）
- `docs/modules/deep/TUniteAuSolDescriptor.md:19,23,339–340`；`docs/modules/deep/TUniteDescriptor.md:487,594`（HEMTT_E3 不可玩/缺字段；AH1/MI24 缺元数据）
- `docs/modules/deep/THaloModuleDescriptor.md:87`；`TTimelyReceiverFactoryCarrier.md:113,129,134`；`TWeaponModelHolder.md:82,100,139`；`TGroupeCombatModuleDescriptor.md:137`；`TBaseUniteConstantes.md:46–47,94–114,212`；`TSmokeModuleDescriptor.md:316,320`
- `docs/modules/deep/TCosmeticChassisPortingDesc.md:49,212,266`；`TCosmeticMovementFXOperatorDesc.md:110,232`；`TCosmeticHingeOperatorDesc.md:77,145`；`TCosmeticStateDBWriterOperatorDesc.md:46,97`；`TCosmeticMovementSoundOperatorDesc.md:79,133,188,218`
- `docs/modules/deep/TAdditionalMaterialTags.md:70,94,100,116,142–145`；`TBaseClass.md:340`；`FxEvent_OnAddToWorld.md`
- `archive/shelved/reverse_engineering/re_rtti.txt:15552`（`.?AVTDebugDepictionSelector@Eugen@@`）；`6167–6169` 附近有抽象 selector / missile / pylon
- `data/orig/WarGame3.exe.orig` 0x1631c7c、0x1bd9568（类名字符串块 / RTTI 名）
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:285`（旧浅层 1 / 2612 / 0 / readonly）；`UNIT_PROPERTY_RESEARCH.md:174`（debug_internal 待确认）；`archive/shelved/bigmek_data/schema/class_schema*.json`
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:253–261`；11 个 `.unit.wsd`（`XJU9_ZTZ_99A_CHI.unit.wsd:1028`、`ztz99a-toolkit-original.unit.wsd:1031` 等，均在 Halo 模板）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（通读；仅 Models and LODs 一句）；其它参数/rd_mod 文档无命中
- `web_search` 2026-12-22 四组查询无直接命中
- `core/ndf.py`、`core/ndf_explore.py`、`core/ndf_edit.py`、`core/ndf_build.py`、`core/edat.py`

## 附录 A：390 个模板 id

```
18557, 55675, 56177, 59025, 59215, 74525, 77148, 81098, 81209, 81340, 102855, 111212, 111222, 111223, 111224, 111225, 111226, 111262, 111263, 111264, 111265, 111266, 111267, 111268, 111269, 111270, 111271, 111272, 111273, 111274, 111275, 111293, 111295, 111296, 111302, 111303, 111304, 111305, 111306, 111307, 111317, 111319, 111320, 111321, 111322, 111323, 111324, 111328, 111329, 111330, 111331, 111332, 111333, 111334, 111335, 111337, 111338, 111339, 111340, 111341, 111346, 111366, 111367, 111368, 111369, 111371, 111375, 111376, 111377, 111381, 111382, 111383, 111384, 111385, 111387, 111388, 111390, 111391, 111392, 111402, 111403, 111404, 111405, 111406, 111407, 111408, 111409, 111410, 111414, 111415, 111416, 111426, 111427, 111428, 111429, 111430, 111431, 111537, 111538, 111539, 111540, 111541, 111547, 111548, 111549, 111550, 111551, 111553, 111554, 111555, 111556, 111557, 111558, 111560, 111561, 111562, 111563, 111564, 111566, 111568, 111569, 111570, 111571, 111572, 111573, 111574, 111575, 111576, 111577, 111578, 111579, 111580, 111584, 111585, 111586, 111587, 111594, 111601, 111602, 111604, 111605, 111606, 111616, 111617, 111619, 111620, 111621, 111622, 111624, 111625, 111626, 111627, 111628, 111629, 111630, 111649, 111650, 111651, 111655, 111660, 111665, 111666, 111670, 111671, 111678, 111679, 111680, 111681, 111682, 111683, 111684, 111685, 111689, 111690, 111691, 111692, 111693, 111694, 111698, 111700, 111701, 111702, 111703, 111704, 111705, 111706, 111707, 111708, 111709, 111710, 111711, 111712, 111713, 111714, 111715, 111716, 111717, 111718, 111719, 111720, 111721, 111722, 111723, 111724, 111725, 111726, 111727, 111729, 111730, 111731, 111732, 111733, 111734, 111735, 111736, 111737, 111738, 111739, 111740, 111741, 111742, 111743, 111744, 111745, 111746, 111747, 111748, 111749, 111750, 111751, 111752, 111753, 111754, 111755, 111756, 111757, 111758, 111759, 111760, 111761, 111762, 111763, 111764, 111765, 111766, 111767, 111768, 111769, 111770, 111771, 111772, 111773, 111774, 111775, 111776, 111777, 111778, 111779, 111780, 111785, 111786, 111787, 111788, 111789, 111790, 111791, 111792, 111793, 111794, 111795, 111796, 111797, 111798, 111799, 111800, 111801, 111802, 111803, 111804, 111805, 111806, 111807, 111808, 111809, 111810, 111811, 111812, 111813, 111814, 111815, 111816, 111817, 111818, 111819, 111820, 111821, 111822, 111823, 111824, 111825, 111826, 111827, 111828, 111829, 111830, 111831, 111832, 111833, 111834, 111835, 111836, 111837, 111838, 111839, 111840, 111841, 111842, 111843, 111844, 111845, 111846, 111847, 111848, 111849, 111850, 111851, 111852, 111853, 111854, 111855, 111856, 111857, 111858, 111859, 111860, 111861, 111862, 111863, 111864, 111865, 111866, 111867, 111868, 111869, 111870, 111871, 111872, 111873, 111874, 111875, 111876, 111877, 111878, 111879, 111880, 111881, 111882, 111883, 111884, 111885, 111886, 111887, 111888, 111889, 111890, 111891, 111892, 112356, 112377, 112590, 113137, 113145, 113153, 113161, 113169, 113177, 113185, 113193, 113201, 113209, 113217, 113225, 113233, 113241, 113266, 113275, 113289, 113384, 113414, 115182
```

- Halo 5：`59025, 59215, 74525, 77148, 81098`；Group 1：`81340`；GfxFumigene 1：`18557`；其余 383 个为 AppModel 模板（含 AH1 #55675、MI24 #56177、HEMTT #113414）。
