# TUnitLevelBuildViewDescriptor（单位关卡建造视图描述符）

> 深档 · 2026-12-22 · status **needs_test** · 静态 confidence **确定**（结构/路径/计数确定，运行时语义未测）
> 唯一实例 **`#94082`** · class_id **215** · top=True · **18 个声明属性全填** · EXPR **`$/GFX/Everything/DefaultUnitLevelBuildViewDescriptor`**
> 配套 JSON：`data/modules/deep/TUnitLevelBuildViewDescriptor.json`（18 字段全覆盖、46 条入边、7 条 IMPR import、23 组 FOB 分支表、10 条实验规格）

## 0. 一句话

`TUnitLevelBuildViewDescriptor #94082` 是全库唯一的**单位关卡建造（UnitLevelBuild）视图描述符**：被 46 个 `TGfxLevelBuildGeoDatabaseModification.Descriptor`（23 座 FOB × 2 分支）共享；18 个字段把 LevelBuild 符号/状态数据库代理、impostor 系统、主相机/世界、7 个状态属性 token、3 档距离、若干数值/掩码以及 Default/Fake 两张 FX 重映射表绑成一份所有 FOB 共用的视图配置。旧 schema 标的 6 个 `TransTableReference` **按 DEEP_ERRATA E-001 实为 IMPR import**（不是 TRAN 下标）；`MultiRenderTypeMaterialPackToFxRemapper` 的 key 也是 import（`MultiRenderTypeMaterialPack_Fake`，不是 `GraphicOption`）。

## 1. 身份与实例

| 项 | 值 |
|---|---|
| 类名 / 中文 | `TUnitLevelBuildViewDescriptor` / 单位关卡建造视图描述符 |
| class_id / class index | 215 |
| 实例数 | **1**（全 126,019 对象、375 类中） |
| 对象 | **`#94082`**，top=True，offset 14,280,618，记录 396 B（下一对象 `#94083` offset 14,281,014） |
| 声明属性 / 填充 | 18 / 18（prop_id 1280–1297，全部 used=1、fill=1.0，无缺省） |
| EXPR 导出 | `$/GFX/Everything/DefaultUnitLevelBuildViewDescriptor`（全 15,874 导出槽中唯一含 LevelBuildView 的路径） |
| 邻居 | `#94080` TArmorDescriptor → `#94081` TGfxLevelBuildGeoDatabaseModification → **`#94082`** → `#94083` TCosmeticHaloDesc |
| 有没有名字 | 无 ClassNameForDebug / `_ShortDatabaseName` / ControllerName；不是模块 |
| 备份核对 | `archive/builds/pre-restore/everything_live.ndfbin` 同 `#94082`、同 offset、396 B 原始位相同 |

**身份上的关键新事实**（旧档没写）：`#94082` 的 EXPR 导出路径正是 `DefaultUnitLevelBuildViewDescriptor`。旧档说的 “`TRAN[9833] DefaultUnitLevelBuildViewDescriptor` 全库 0 引用” 实际是 `n.trans[9833]` 里恰好同名的末段字符串；**不是另一个默认对象**，也不是未被引用的兜底 token。`#94082` 就是这个 Default 单例。

**对象原始字节**（396 B，见 JSON `instance_record.raw_hex`）：

```
d7000000 00050000 09000000 aaaaaaaa 60000000 ... abababab
```

开头 `d7 00 00 00`=class 215，随后 18 条属性，最后 `0xABABABAB`；6 个 import 是 `09 00 00 00 aa aa aa aa` + u32 slot，2 个 OREF 是 `09 00 00 00 bb bb bb bb` + id + class_id，List 元素分别 0x03/0x05/0x07。精确字段偏移在 JSON `instance_record.field_value_offsets`、`import_slot_offsets`。

**11 个累积层稳定**：`data/orig/_ndfL_*` 的 48574→131544 每层都恰有 1 个本类、top=True、18 字段值完全相同；只有对象 id / import slot 数字随层平移（见 §8）。

## 2. 它做什么

EXE / RTTI 里同时存在 `TAbstractUnitLevelBuildViewDescriptor`、`TUnitLevelBuildViewDescriptor`、`TUnitLevelBuildViewInstance`、`TUnitLevelBuildInstanceManager`、`TUnitLevelBuildAsynchronousTicketCalcul{Selection,Geometry,FX}Content`。结合这些名字：它是**UnitLevelBuild 视图系统**的描述符；引擎为单位的 LevelBuild 视图建立 `TUnitLevelBuildViewInstance`，按描述符给出的代理、相机、状态 token、范围/掩码与 FX 表异步计算选择/几何/FX（作业有 `GraphicJobSubSet` / `OtherJobSubSet`、`Update`、`ResetOptions`）。**这是从类名、字段、EXPR 名和 RTTI 得到的用途判断，不是反编译或实机证据。**

NDF 数据侧的硬事实：

- 不是单位模块（没有 ControllerName，不在 Modules 槽）。**全库仅 `#94082` 一个**，被 **46 条** `TGfxLevelBuildGeoDatabaseModification.Descriptor` 直接指向；这 46 个 Geo 全部来自 **23 座 TUniteDescriptor 型 FOB**（`Building_FOB_ANZ #20835` … `Building_FOB_YUG #20857`）的 `ApparenceModel` selector 两条分支。
- 两条分支的链（ANZ 样本）：`Building_FOB_ANZ #20835 → Modules[15]{"ApparenceModel"} → TModuleSelector #34313 → .Default TApparenceModelModuleDescriptor #47209 → GfxDescriptor TGfxDescriptorModifyLevelBuild #58909 → LevelBuildGeoDatabaseModification TGfxLevelBuildGeoDatabaseModification #81097 → Descriptor #94082`；同 selector 的 `.Selection[0] = TModuleSelectorFilter #47208`（Condition `#47303`，ParamId 11==2）→ `.Descriptor #58908 → GfxDescriptor #81095 → Geo #94081 → Descriptor #94082`。
- 它自身上下只有 2 条 OREF 出边（两个 `TLevelBuildFXEntryRemapper`，`#102814` / `#102815`）；其余 7 个跨文件关系全部是 **IMPR import**（§4）。前向 OREF 闭包就 3 个对象：`{#94082, #102814, #102815}`。
- 它**不是**普通单位的外观：T-34 `#19914` 的 OREF 闭包 295 个对象里三者全 0；T-34 走 `TApparenceModelModuleDescriptor #28611 → Depiction` 链。全库 2,204 个 TUniteAuSolDescriptor 都无入边。
- 「LevelBuild」是游戏的关卡环境/静态建筑系统（地图 ndfbin 里有 `TLevelBuildGeoDatabase` / `TLevelBuildStateGeoDatabase` / `TLevelBuildSymbolDatabase`），**不是升级等级**；本类是 per-unit（FOB）view descriptor，不是地图级数据本体。

## 3. 18 个声明字段（全部覆盖）

> 顺序按 NDF PROP id（1280–1297）。详细 `meaning`/`typical`/`edit_tip` 在 JSON `key_fields`。

| # | 字段（prop_id） | 类型 / 当前值 | 含义（确定 / 推测） | 改法要点 |
|---:|---|---|---|---|
| 1 | `SymbolDatabaseProxy` (1280) | IMPR import，raw slot 96 → `$/M3D/Scene/LevelBuildSymbolDatabaseProxy` → scenerydatabaseproxies `#2 TLevelBuildSymbolDatabaseProxy` (0 props) | LevelBuild 符号数据库代理。everything 里 slot 96 共用 24 次 = 23 个 State mod + 本字段；VFS 322 个文件 import 同路径（495 次字段使用：407×`TClusterLoadSaveDescriptorBinaryOrNdf.SymbolDatabaseProxy`、46×`TClusterInitialisationUpdateLevelBuildSymbolDatabase.LevelBuildSymbolDatabaseProxy`、23×State mod 等）。推测：按 `SymbolName`（如 `ANZ_BatimentDepot`）解析符号库。 | 不能按 `$tran` 改；slot 在对象内偏移 **14,280,634**。先 clone，同文件另 6 个同类是 PathFind/LevelDesign/… 专用，别盲换。 |
| 2 | `StateDatabaseProxy` (1281) | IMPR slot 92 → `$/M3D/Scene/LevelBuildStateGeoDatabaseProxy` → `#0 TLevelBuildStateGeoDatabaseProxy` | LevelBuild 状态地理库代理。everything 里共用 27 次 = 23 State mod + 3 个 `TCosmeticStateDBWriterOperatorDesc` + 本字段；VFS 49 文件（82 次字段使用：46×`TLevelBuildStateGeoDatabase.Proxy`、23×State mod、8×`TActionDescriptorModifyGeoStateDatabaseRandom`、3×`TCosmeticStateDBWriterOperatorDesc` 等）。推测对应 PropertyToken 的 7 个状态属性。 | slot 偏移 **14,280,650**；先 clone；旧 TRAN 名 YUG 是误读。 |
| 3 | `ImposteurSystemProxy` (1282) | IMPR slot 102 → `$/M3D/Scene/ImposteurSystemProxy` → scene `#883 TImposteurSystemProxy` (0 props) | 全局 imposteur 系统代理。全 everything 只有它用 slot 102；全 VFS 另一 importer 是 scenery/database 的 `TImposteurSystem.Proxy`（#5 有 ImposteurManagers/Camera/VisionRangeMin/EyeDirectionMinPitch=-35.0/WorldFloorProxy/Proxy/LightingEnvironment）。推测：FOB 远景 impostor 表现。 | slot 偏移 **14,280,666**；旧名 `CameraMoverManager` 是误读；无第二个可换。 |
| 4 | `DefaultFxRemapper` (1283) | OREF `(102814, 224)` → **`#102814 TLevelBuildFXEntryRemapper`**，EXPR=`$/GFX/Everything/DefaultFxRemapper` | 默认 FX 条目重映射器；`#102814.ActionDescriptorMap` 15 对（key=TableString → value=IMPR `$/GFX/Everything/FX_*`）。15/15 value 按名匹配 key（§6）。推测：默认 set 的「状态/事件名→FX Action」表。 | 改映射要 clone `#102814` 并重接 `v'.DefaultFxRemapper`；不要原地改（被全部 FOB 经 #94082 共用）。 |
| 5 | `MultiRenderTypeMaterialPackToFxRemapper` (1284) | MapList 1 对：key IMPR slot 103 → `$/M3D/Shader/MultiRenderTypeMaterialPack_Fake`（shaders `#1472`）；value OREF `#102815`，EXPR=`$/GFX/Everything/FakeFxRemapper` | 「Fake 材质包 → FakeFxRemapper」映射。`#1472 TMultiRenderTypeMaterialPack` 的 Dico 仅 1 对：`#1184 TRenderType{Name=Normal} → #1181 TMaterialPack_Static → #281 TShaderDescriptor`。全 VFS 仅本字段 import 它。旧 key `GraphicOption` 是 n.trans[103] 误读。 | key 是 import 不是 `$tran`；value 是 OREF。clone `#94082`+`#102815` 再重接；没有其它真实材质包可照抄。 |
| 6 | `JobPriority` (1285) | Float32 `500.0` (0x43fa0000) | 推测异步视图计算作业优先级；有 `TUnitLevelBuildAsynchronousTicketCalcul*`、`GraphicJobSubSet/OtherJobSubSet` 作旁证；方向/单位未知。 | clone 后设 0/1/10000/100000 测生成延迟（T-ULBVD-09）。 |
| 7 | `LevelBuildHierarchyTag` (1286) | UInt32 `1` | 与 23 个 `TGfxLevelBuildStateGeoDatabaseModification.LevelBuildHierarchyTag=1` 同值。推测 LevelBuild 层级/层号 tag；不是 Modes、不是 State.Mode。 | 保留 1；clone 上试 0/2/3（T-ULBVD-10）。 |
| 8 | `Camera` (1287) | IMPR slot 3 → `$/M3D/Scene/CameraPrincipale` → scene `#1 TCameraWithMover` → `#2 TCameraDataRecordRTTI` | 主相机上下文（everything 114 字段/24 类共用；VFS 466 文件）。推测用于距离/视锥/LOD。 | 旧显示 `DefaultWorld` 是误读；slot 偏移 **14,280,766**（对象内 14,280,766，4 B）；everything 无第二个相机 import 路径。 |
| 9 | `World` (1288) | IMPR slot 0 → `$/M3D/Scene/DefaultWorld` → scene `#142 TWorld3D` → `#24 TLightingEnvironment` | 默认世界/场景根（everything 13 字段/7 类；VFS 786 文件）。推测光照/环境/可见性上下文。 | 旧显示 `$` 只是路径末段；slot 偏移 **14,280,782**（对象内 14,280,782，4 B）；无第二个 world。 |
| 10 | `Modes` (1289) | List&lt;UInt32&gt; `[19, 20, 24]` | 唯一值。推测本 view 启用的 mode/aspect 编号（RTTI 有 Selection/Geometry/FX 三个异步 ticket），但只是猜测；**不是位掩码**（也≠State.Mode=2048 / FxMode=32768）。 | clone 上试 `[19]`/`[20]`/`[24]`/`[]`/`[19,20,24,25]`（T-ULBVD-04）。 |
| 11 | `FxMode` (1290) | UInt32 `32768` = 0x8000 | 推测 FX 位模式/开关（bit15）；与 FXContent 异步 ticket 呼应；位义未知。 | clone 上试 0 / 0x4000 / 0x10000 / 0xFFFFFFFF（T-ULBVD-05）。 |
| 12 | `Ranges` (1291) | List&lt;Float32&gt; `[15000.0, 100000.0, 5000000.0]` | 3 档 float（跨 300 倍）。推测相机距离/可见范围分档或 LOD 阈值；单位未知（cm/m/世界单位?）。 | clone 上缩小/放大（T-ULBVD-02）；别直接当米。 |
| 13 | `PropertyToken` (1292) | List&lt;TableString&gt; 7 项：`NiveauDegat`, `NiveauProduction`, `NiveauCapture`, `NiveauCaptured`, `NiveauConstruction`, `NiveauDestruction`, `BatimentDestroyed`（STRG 24914–24920，连续） | 7 个状态属性名（受损/生产/占领/已占领/施工/摧毁/建筑已毁）。每个字符串全库只在本字段出现 1 次。EXE 字面能看到前 5 个中的 5 个（NiveauCaptured / NiveauConstruction 0 次）。推测 StateGeoDatabase 状态键，逐项驱动外观未测。 | clone 上删 `NiveauConstruction`/`BatimentDestroyed`/`NiveauDegat` 做 A/B（T-ULBVD-03）；改 List 不要改共享 STRG。 |
| 14 | `ZToken` (1293) | TableString `ZMobile`（STRG 24921） | 唯一用例；EXE 字面 0 次。推测 Z 轴/深度排序的 layer token（mobile 组），无证据。 | clone 上改成已有 TableString 观察 z 排序/遮挡（T-ULBVD-10）。 |
| 15 | `MaskDestroyed` (1294) | UInt32 `2` (0x2) | 推测状态/几何掩码（bit1），与 KeepGeometryMask=4 成对出现；它与 `TGeoDatabaseDependantActionLauncher.MaskDestroyed` 只是同名异类。 | clone 上试 0/1/4/8，观察被毁残骸（T-ULBVD-05）。 |
| 16 | `CaseInfoKey` (1295) | IMPR slot 104 → `$/M3D/Shader/ShaderForLevelBuild_CaseInfoKey` → shaders `#323 TBaseClass` (0 props) | LevelBuild/装饰 Case 的 Info shader 键。VFS 47 文件 / 323 次字段使用：322×map/mapterrain 的 `TDecorsHabilleurCaseLevelConfig.CaseInfoKey` + 1×#94082；everything 只有本字段用 slot 104。旧显示 `ModelQuality` 是误读。 | slot 偏移 **14,280,974**；无第二个同语义路径。 |
| 17 | `QuantizationRange` (1296) | Vector `(100000.0, 100000.0, 100000.0)` | 推测几何/空间索引量化范围（RTTI 有 `TProperty<EugVector<float,3>>` 对应 Vector）；与 map 的 `MaxResolution=100` 不是同一个数（只是数值形似）。 | clone 上试 1,000 或 1,000,000（T-ULBVD-08）；别当米。 |
| 18 | `KeepGeometryMask` (1297) | UInt32 `4` (0x4) | 推测「保留哪些几何分类」的位掩码（bit2）；无文档。 | clone 上单独试 0/1/2/8，勿与 MaskDestroyed 同时改。 |

**字段分型汇总**：OREF ×2（#102814/#102815）；IMPR import ×7（6 个标量字段 + MapList key）；UInt32 ×4（LevelBuildHierarchyTag/FxMode/MaskDestroyed/KeepGeometryMask）；Float32 ×1；List&lt;UInt32&gt; ×1；List&lt;Float32&gt; ×1；List&lt;TableString&gt; ×1；TableString ×1；Vector ×1。合计 18。无 Bool、无 Double。

**EXE / RTTI 字段名旁证**：`data/orig/WarGame3.exe.orig` 有两个字段名块——`@22862668 TAbstractUnitLevelBuildViewDescriptor`（`SymbolDatabaseProxy`, `StateDatabaseProxy`, `ImposteurSystemProxy`, `DefaultFxRemapper`, `MultiRenderTypeMaterialPackToFxRemapper`, `JobPriority`）与 `@22996588 TUnitLevelBuildViewDescriptor`（`Modes`, `FxMode`, `MaxMidSize`, `SortPrecision`, `PropertyToken`, `ZToken`, `QuantizationRange`, `KeepGeometryMask`, `Sliders`, `UseSliders`）。EXE 多出的 4 个名字不在 NDF 18 属性里；NDF 的 `Camera`/`World`/`Ranges`/`MaskDestroyed`/`CaseInfoKey`/`LevelBuildHierarchyTag` 不在两个块里（在别的类块出现）。这是继承/模板基类/版本差的待解点，**不要按 EXE 往 NDF 加字段，也不要据此否定 NDF 字段**。RTTI 里 `TUnitLevelBuildViewDescriptor` 的 4 个属性类型：`TProperty<EugVector<float,3>>`（∈QuantizationRange）、`TProperty<float>`（∈JobPriority）、`TProperty<evector<refptr<TEvaluable>>>`、`TProperty<bool>`（后两个对应的 NDF 字段未定）。

## 4. IMPR 解析（E-001 重点；全部 7 条）

`0x09+0xAAAAAAAA` 是 **IMPR import**：`off,size=n.section("IMPR"); node=(u32 token,u32 slot,u32 childCount); 子偏移相对 node+12；slot→'/' 拼出的路径`。不是 `n.trans[slot]` 的 TRAN 下标。旧 schema/sample 的 “TRAN …” 名一律作废。

| 字段 | raw slot | IMPR 路径 | 目标（跨文件） | everything 里 slot 用数 | VFS IMPR 条目 / 文件 |
|---|---:|---|---|---:|---:|
| `SymbolDatabaseProxy` | 96 | `$/M3D/Scene/LevelBuildSymbolDatabaseProxy` | scenerydatabaseproxies `#2 TLevelBuildSymbolDatabaseProxy`（0 props, top） | 24 | 322 / 322 |
| `StateDatabaseProxy` | 92 | `$/M3D/Scene/LevelBuildStateGeoDatabaseProxy` | scenerydatabaseproxies `#0 TLevelBuildStateGeoDatabaseProxy`（0 props, top） | 27 | 49 / 49 |
| `ImposteurSystemProxy` | 102 | `$/M3D/Scene/ImposteurSystemProxy` | scene `#883 TImposteurSystemProxy`（0 props, top） | 1 | 2 / 2 |
| `Camera` | 3 | `$/M3D/Scene/CameraPrincipale` | scene `#1 TCameraWithMover`（top；→`#2 TCameraDataRecordRTTI`） | 114 | 466 / 466 |
| `World` | 0 | `$/M3D/Scene/DefaultWorld` | scene `#142 TWorld3D`（top；→`#24 TLightingEnvironment`） | 13 | 786 / 786 |
| `CaseInfoKey` | 104 | `$/M3D/Shader/ShaderForLevelBuild_CaseInfoKey` | shaders `#323 TBaseClass`（0 props, top） | 1 | 47 / 47 |
| `MultiRenderTypeMaterialPackToFxRemapper` 的 **key** | 103 | `$/M3D/Shader/MultiRenderTypeMaterialPack_Fake` | shaders `#1472 TMultiRenderTypeMaterialPack`（top） | 1 | 1 / 1 |

**目标对象数据**

- `scenerydatabaseproxies.ndfbin` 共 23 个对象：主 LevelBuild 组 `#0` state / `#1` geo / `#2` symbol proxy，及其它 6 组专用 proxy（PathFind/LevelDesign/ScriptZone/CampagneDynamique/CommandZone/DistrictZone 的 Geo+Symbol 对），再加 AreaManager/StrategyMap/CAD importers。本类选的是**主组** `#0/#2`。
- `scene.ndfbin`：`#883 TImposteurSystemProxy` 0 属性；`#1 TCameraWithMover` 3 属性（InitialDataRecord→`#2 TCameraDataRecordRTTI`，Lock/UnlockMoveCommandName）；`#142 TWorld3D` 1 属性（LightingEnvironment→`#24 TLightingEnvironment`）。
- `shaders.ndfbin`：`#323 TBaseClass` 0 属性（仅作 shader 路径标记）；`#1472 TMultiRenderTypeMaterialPack` 的 `MultiRenderTypeMaterialPackDico` 1 对：`#1184 TRenderType{Name=Normal}` → `#1181 TMaterialPack_Static{FallbackMaterial→#281 TShaderDescriptor}`。
- 同路径的其他证据：`scenery/database.ndfbin` 的 `TImposteurSystem` `#5`（8 属性，含 `Proxy`→此路径）；`mapconstante.ndfbin` 的 `TLevelBuildStateGeoDatabase.Proxy`；`mapterrain.ndfbin` 的 `TDecorsHabilleurCaseLevelConfig.CaseInfoKey`（47 文件 / 322 个字段）；`clustermap.ndfbin` 的 `TClusterInitialisationUpdateLevelBuildSymbolDatabase.LevelBuildSymbolDatabaseProxy` / `TClusterLoadSaveDescriptorBinaryOrNdf.SymbolDatabaseProxy`。
- 全 VFS 12,093 ndfbin 扫描：**没有任何 import 指向 `$/GFX/Everything/DefaultUnitLevelBuildViewDescriptor`**（0 条）。所以除 46 条 OREF 外没有其它文件的 import 消费者。

**编辑器 import-unit 的坑（已实测读取）**：`%TEMP%` 副本 `unit_editor.py import-unit Building_FOB_ANZ` 生成 `tunitlevelbuildviewdescriptor_94082` 等，但把上述 import 字段显示成 `$tran`：`CommonTexture_MotherCountryFlag_NOR`（Symbol）、`..._YUG`（State）、`CameraMoverManager`（Imposteur）、`DefaultWorld`（Camera）、`$`（World）、`ModelQuality`（CaseInfoKey）、`GraphicOption`（MapList key）；两个 remapper 的 15/8 个 value 显示成 `FX_Tir_Rocket_SAMP_T200` 等。**这些全是旧 `n.trans` 误读，不能照抄回写**。

## 5. 引用关系

### 5.1 出边（直接）

- **OREF ×2**：`DefaultFxRemapper` → `#102814`；`MultiRenderTypeMaterialPackToFxRemapper[0].value` → `#102815`。两个目标均为 `TLevelBuildFXEntryRemapper`（class 224，top=True），入度各 1（仅 `#94082`）。
- **IMPR ×7**：§4 表。
- 无其它 ObjectReference 出边；forward OREF closure = **3 个对象** `{#94082, #102814, #102815}`。

### 5.2 入边（46 条，全部来自 Geo.Descriptor）

- 直接入边 **46** 条，全部 `TGfxLevelBuildGeoDatabaseModification.Descriptor` → `#94082`，46 个不同来源、每源 1 条；全库该类 46 个对象全部指它。
- 23 个 Default 分支 Geo：`81097, 81104, 81107, 81110, 81113, 81116, 81119, 81122, 81125, 81128, 81131, 81134, 81137, 81140, 81143, 81146, 81149, 81152, 81155, 81158, 81161, 81164, 81167`。
- 23 个 filter（Selection[0]，Condition 全 `#47303`）分支 Geo：`94081, 94087–94108`。
- 23 座 FOB（全 TUniteDescriptor，全库 2,641 个中）：`20835 ANZ, 20836 CAN, 20837 CHINE, 20838 CZ, 20839 DK, 20840 FIN, 20841 FR, 20842 HOL, 20843 ISR, 20844 ITA, 20845 JAP, 20846 NK, 20847 NOR, 20848 OTAN, 20849 POL, 20850 RDA, 20851 RFA, 20852 ROK, 20853 SA, 20854 SWE, 20855 UK, 20856 Varsovie, 20857 YUG`。全库 `TUniteAuSolDescriptor` 2,204 个无入边。
- 反向 OREF 闭包 **574**（含自身）：TWargameNationDeck 288、TLimitationPerUnit 56、TApparenceModelModuleDescriptor 46、TGfxDescriptorModifyLevelBuild 46、TGfxLevelBuildGeoDatabaseModification 46、TModuleSelectorFilter 23、TUniteDescriptor 23、TModuleSelector 23、TUnitSpawnInfos 5、TEugBListPBaseClass 4、TShowRoomNdfDeck 3、TShowRoomNdfDeckPack 3、TAllUnits 1、TWargameDecks 1、TEugBDicoPBaseClass 1、TIASkirmishList 1、TIASkirmishDescriptor 1、TShowRoomNdfDeckManager 1、TShowRoomDeckSerializer 1、TUnitLevelBuildViewDescriptor 1（自身）。
- T-34：`Unit_T34_85M #19914`（TUniteAuSolDescriptor）OREF 闭包 295 个对象 0 命中；没有 GfxDescriptor/LevelBuild 支路，只有 Depiction。

### 5.3 23 座 FOB 的两条分支（快速定位表）

| FOB (id) | Default Geo / filter Geo | selector | Default app / filter app |
|---|---|---|---|
| Building_FOB_ANZ `#20835` | `#81097` / `#94081` | `#34313` | `#47209` / `#58908` |
| Building_FOB_CAN `#20836` | `#81104` / `#94087` | `#34320` | `#47216` / `#58913` |
| Building_FOB_CHINE `#20837` | `#81107` / `#94088` | `#34324` | `#47220` / `#58916` |
| Building_FOB_CZ `#20838` | `#81110` / `#94089` | `#34328` | `#47224` / `#58919` |
| Building_FOB_DK `#20839` | `#81113` / `#94090` | `#34332` | `#47228` / `#58922` |
| Building_FOB_FIN `#20840` | `#81116` / `#94091` | `#34336` | `#47232` / `#58925` |
| Building_FOB_FR `#20841` | `#81119` / `#94092` | `#34340` | `#47236` / `#58928` |
| Building_FOB_HOL `#20842` | `#81122` / `#94093` | `#34344` | `#47240` / `#58931` |
| Building_FOB_ISR `#20843` | `#81125` / `#94094` | `#34348` | `#47244` / `#58934` |
| Building_FOB_ITA `#20844` | `#81128` / `#94095` | `#34352` | `#47248` / `#58937` |
| Building_FOB_JAP `#20845` | `#81131` / `#94096` | `#34356` | `#47252` / `#58940` |
| Building_FOB_NK `#20846` | `#81134` / `#94097` | `#34360` | `#47256` / `#58943` |
| Building_FOB_NOR `#20847` | `#81137` / `#94098` | `#34364` | `#47260` / `#58946` |
| Building_FOB_OTAN `#20848` | `#81140` / `#94099` | `#34368` | `#47264` / `#58949` |
| Building_FOB_POL `#20849` | `#81143` / `#94100` | `#34372` | `#47268` / `#58952` |
| Building_FOB_RDA `#20850` | `#81146` / `#94101` | `#34376` | `#47272` / `#58955` |
| Building_FOB_RFA `#20851` | `#81149` / `#94102` | `#34380` | `#47276` / `#58958` |
| Building_FOB_ROK `#20852` | `#81152` / `#94103` | `#34384` | `#47280` / `#58961` |
| Building_FOB_SA `#20853` | `#81155` / `#94104` | `#34388` | `#47284` / `#58964` |
| Building_FOB_SWE `#20854` | `#81158` / `#94105` | `#34392` | `#47288` / `#58967` |
| Building_FOB_UK `#20855` | `#81161` / `#94106` | `#34396` | `#47292` / `#58970` |
| Building_FOB_Varsovie `#20856` | `#81164` / `#94107` | `#34400` | `#47296` / `#58973` |
| Building_FOB_YUG `#20857` | `#81167` / `#94108` | `#34404` | `#47300` / `#58976` |

> 完整字段（默认分支 app/gfx、filter 分支 app/gfx 全部 id）见 JSON `fob_consumer_map`。每座 FOB 的 `ApparenceModel` 都是 `Modules[15]`；`Default` 的 GfxDescriptor 同时有 State+Geo，`Selection[0]` 的 GfxDescriptor 只有 Geo。

## 6. 两张 FX 重映射表（与旧档纠错）

- `DefaultFxRemapper` → **`#102814`**，EXPR `$/GFX/Everything/DefaultFxRemapper`，15 对；`MultiRenderTypeMaterialPackToFxRemapper` 的 value → **`#102815`**，EXPR `$/GFX/Everything/FakeFxRemapper`，8 对（`#102814` 的子集：缺 `Construction_SFX` 与 6 个毁伤键）。
- key 是 `$/M3D/Shader/MultiRenderTypeMaterialPack_Fake`（shaders `#1472`，`TRenderType Normal → TMaterialPack_Static → FallbackMaterial #281 TShaderDescriptor`）。**不是 `GraphicOption`**。
- **重要纠错**：旧 `TLevelBuildFXEntryRemapper` 深档把 `ActionDescriptorMap` 的 value 当 `TRAN[150..164]`，于是得出「15 个值整体错位、与同名 `*_Call` 恒差 −12」的假说。按 E-001 IMPR 重解后，15 个 value 都是 `$/GFX/Everything/FX_*` 的 import 路径，**15/15 与 key 按名对应**，且全在 `pc/ndf/patchable/gamefx.ndfbin` 的 EXPORT 命中（14 个 `TActionCall` + 1 个 `TSimultaneousAction`，见下表）。旧「错位」应撤回；value 也不是 OREF。

| key（`#102814` 的 15 对；`#102815` 取其中 8 个） | 解出的 import path | gamefx 导出 |
|---|---|---|
| `FX_Batiment_Base_Construction` | `$/GFX/Everything/FX_Batiment_Base_Construction_Call` | `TActionCall` #6983 |
| `FX_Batiment_Base_Construction_SFX` | `$/GFX/Everything/FX_Batiment_Base_Construction_SFX` | `TSimultaneousAction` #6989 |
| `FX_Batiment_Base_Construction_Palissade` | `$/GFX/Everything/FX_Batiment_Base_Construction_Palissade_Call` | `TActionCall` #6986 |
| `FX_Dest01_Batiment_Base_00_100` | `$/GFX/Everything/FX_Dest01_Batiment_Base_00_100_Call` | `TActionCall` #7006 |
| `FX_Dest01_Batiment_Base_33_100` | `$/GFX/Everything/FX_Dest01_Batiment_Base_33_100_Call` | `TActionCall` #7010 |
| `FX_Dest01_Batiment_Base_66_100` | `$/GFX/Everything/FX_Dest01_Batiment_Base_66_100_Call` | `TActionCall` #7013 |
| `FX_Batiment_Base_Dest_Leger` | `$/GFX/Everything/FX_Batiment_Base_Dest_leger_Call` | `TActionCall` #6992 |
| `FX_Batiment_Base_Dest_Medium` | `$/GFX/Everything/FX_Batiment_Base_Dest_Medium_Call` | `TActionCall` #6995 |
| `FX_Batiment_Base_Dest_Lourd` | `$/GFX/Everything/FX_Batiment_Base_Dest_Lourd_Call` | `TActionCall` #6994 |
| `FX_Prod_Batiment_Base_Smoke_33` | `$/GFX/Everything/FX_Prod_Batiment_Base_Smoke_33_Call` | `TActionCall` #7020 |
| `FX_Prod_Batiment_Base_Smoke_66` | `$/GFX/Everything/FX_Prod_Batiment_Base_Smoke_66_Call` | `TActionCall` #7023 |
| `FX_Prod_Batiment_Base_Smoke_100` | `$/GFX/Everything/FX_Prod_Batiment_Base_Smoke_100_Call` | `TActionCall` #7017 |
| `FX_Prod_Batiment_Base_Gyro` | `$/GFX/Everything/FX_Prod_Batiment_Base_Gyro_Call` | `TActionCall` #7016 |
| `FX_Capture_Batiment_Base_Gyro` | `$/GFX/Everything/FX_Capture_Batiment_Base_Gyro_Call` | `TActionCall` #7000 |
| `FX_Capture_Batiment_Base_Circle` | `$/GFX/Everything/FX_Capture_Batiment_Base_Circle_Call` | `TActionCall` #6996 |

> `#102815` 的 8 个 key：`Construction`、`Construction_Palissade`、`Prod Smoke_100/66/33`、`Prod Gyro`、`Capture_Gyro`、`Capture_Circle`（同键同值）。`#102814` 与 `#102815` 相互独立，各 1 条入边（来自 #94082）。

## 7. 怎么用 / 怎么改

1. **定位**：见 §2/§5。`/unit`：FOB 单位页 → `ApparenceModel`（TModuleSelector）→ Default/Selection[0] 两条分支 → `GfxDescriptorModifyLevelBuild` → Geo → `Descriptor #94082`。表编辑器按类打开 1 行 × 18 列。它不是模块，别塞进 Modules。
2. **克隆（最重要）**：`#94082` 被 46 条入边共享；直接改任一字段 = 改 23 座 FOB 的两条分支。只改某座 FOB 的视图：clone `#94082` → `v'`，把它**两条分支 Geo** 的 `Descriptor` 改指 `v'`（Geo 各入度 1，改动只影响该 FOB、可逆；也可按 `TGfxDescriptorModifyLevelBuild` 深档整链克隆）。要改 FX 映射：再 clone `#102814`/`#102815` 并重接 `v'.DefaultFxRemapper` / `v'.MultiRenderTypeMaterialPackToFxRemapper[0].value`。不要原地改 `#94082` 或两个 remapper。
3. **工程入口**：`data/editor/project.json` 原档没有 FOB / #94082。在 `%TEMP%` 副本上跑 `unit_editor.py --project <tmp> import-unit Building_FOB_ANZ` → +75 modules；得到 `tunitlevelbuildviewdescriptor_94082`、`tlevelbuildfxentryremapper_102814`、`tlevelbuildfxentryremapper_102815`。`clone-module` 只浅拷贝自身 props；引用对象要逐层 clone 并 set 指回去。
4. **标量/列表怎么改**：`set_prop` 的值用 JSON：`Modes=[19,20,24]`；`Ranges=[15000.0,100000.0,5000000.0]`；`PropertyToken=[{"$str":"NiveauDegat"},…]`；`QuantizationRange={"$vec":[100000.0,100000.0,100000.0]}`；`JobPriority=500.0` 等直接数字。`ZToken` 用 `str:ZMobile`。
5. **import 字段怎么改**：**不能**按 `$tran` 名写。需要保留 `0x09+0xAAAAAAAA` 头 + u32 slot（对象内偏移见 §4/JSON），或改 IMPR 树路径；更安全的是只改 clone 上的对应字段，且每次只改一个。改 `IMPR` 的全局路径会影响同 slot 的其它用户（slot 96 还有 23 个 State mod 等）。
6. **先跑实验**：T-ULBVD-01（clone 基线）→ 02（Ranges）→ 03（PropertyToken）→ 04（Modes）→ 05（FxMode/masks）→ 06（FX remapper）。全部只在测试副本。

## 8. 版本稳定性（11 个累积层）

| 层 id | 本类 id | DefaultFxRemapper | symbol/state/imposteur/MRT-key/CaseInfoKey slot | Camera / World |
|---|---|---|---:|---:|
| 48574, 49125, 49964 | 85406 | 93281 | 94 / 90 / 99 / 100 / 101 | 3 / 0 |
| 58710 | 89553 | 97876 | 95 / 91 / 101 / 102 / 103 | 3 / 0 |
| 59095 | 89754 | 98077 | 95 / 91 / 101 / 102 / 103 | 3 / 0 |
| 59638, 68335, 72352, 116084 | 89756 | 98079 | 95 / 91 / 101 / 102 / 103 | 3 / 0 |
| 130278, 131544 | **94082** | **102814** | 96 / 92 / 102 / 103 / 104 | 3 / 0 |

18 字段值 + IMPR 解析路径 **11 层逐一相同**；对象 id 与 slot 数字随层平移。**不要写死 slot 做跨层补丁；按路径语义定位**。`#102815` 的 id 随层对应 `98080` 系（详细不是本档重点）。

## 9. 坑（必读摘要）

- **0x09+0xAAAAAAAA 是 import，不是 TRAN**。旧 sample 的 `CommonTexture_MotherCountryFlag_*`、`CameraMoverManager`、`DefaultWorld`、`$`、`ModelQuality`、`GraphicOption` 名字全作废；详见 §4。写回用 `$tran` 会坏。
- **46 条入边共享**：`#94082` 只 1 个、46 入边；原地改 = 23 座 FOB 全变。两个 remapper 入度各 1 但经 #94082 同样全共享。改前 clone；只改一座时接它两条分支的 Geo.Descriptor。
- **不是模块 / 无名字 / 不在普通单位**：无 ControllerName、无 `ClassNameForDebug`/`_ShortDatabaseName`；不是 Modules；T-34 与全部 TUniteAuSolDescriptor 不用；只 23 座 FOB 可达。
- **Default 与 filter 是两个不同 Geo**：两分支都指向同一个 #94082；只改一个 Geo 只换一条分支。State（Default 分支才有）的 `LevelBuildHierarchyTag` 与 proxy 也同值但不同对象。
- **NDF 里两个 remapper 的 value 是 import**（不是 TRAN 下标）；旧「−12 错位」是读错表；15/15 路径同名匹配。游戏 FX 值显示成 `FX_Tir_Rocket_*` 是错名，别照抄。
- **EXE 多出 MaxMidSize / SortPrecision / Sliders / UseSliders，NDF 没这 4 属性**；NDF 的 Camera/World/Ranges/MaskDestroyed/CaseInfoKey/LevelBuildHierarchyTag 又不在 EXE 两个块里。不要按 EXE 加字段，也别否掉 NDF。
- **语义/单位未知**：`Modes [19,20,24]`（List，不是位掩码）、`FxMode 32768`、`Ranges [15000,100000,5000000]`、`MaskDestroyed 2`、`KeepGeometryMask 4`、`QuantizationRange (100000×3)`、`ZToken ZMobile`、`JobPriority 500.0`、`LevelBuildHierarchyTag 1`。别当已证米/秒；别与 `State.Mode=2048` 混。
- **PropertyToken 是 TableString 列表**（不是 tag/import，不是属性 id）；改 List 或新增 STRG；不要改共享 STRG。`NiveauConstruction`/`NiveauCaptured` 在 EXE 字面 0 次不代表写错。
- **`DefaultUnitLevelBuildViewDescriptor` 是 #94082 的 EXPR 路径**，不是另一个兜底对象；VFS 无 import 指向它；删 Descriptor 的回退只能测。
- **“LevelBuild” 不是升级等级**：它是关卡环境/建筑系统；本类是 per-unit view descriptor，别与地图级 LevelBuildGeoDatabase/StateGeoDatabase/SymbolDatabase 混。
- **编辑器 import-unit 的 `$tran` 显示是错的**（旧 n.trans 名）；在临时工程里拿它做实验可以，但不要把这些名字回写进 NDF。
- **slot 随版本变**（§8）：跨层写死数字会错；按路径解析。

## 10. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 做什么 | 判读（未执行） |
|---|---|---|
| **T-ULBVD-01** clone 基线 | temp 工程 clone `#94082`→`v'`（18 字段不动）；只把 ANZ 两个 Geo（#81097/#94081）的 Descriptor 改指 `v'`，进部署/战斗比较施工/受损/摧毁/生产/占领外观与 RDA 原版；有无报错 | 一致 → clone 隔离可用；消失/异常 → Descriptor 可能只认原 id/导出路径 |
| **T-ULBVD-02** Ranges 扫值 | clone；Ranges 改 `[1500,10000,50000]`（组 A）或 `[150000,1000000,50000000]`（组 B）；接 ANZ 两分支；看可见距离/LOD 切换/选择轮廓 | 随三档变化 → 距离阈值（量实际距离→单位）；不变 → 未消费/条件不符 |
| **T-ULBVD-03** PropertyToken | clone 分别删 `NiveauConstruction`、`BatimentDestroyed`、或全部清空；接 ANZ Default，在施工/生产/受损/被占阶段看外观 | 某状态不更新 → 该 token 被消费；无变化 → 不是 key 或未消费 |
| **T-ULBVD-04** Modes | clone 分别 `[19]` `[20]` `[24]` `[]` `[19,20,24,25]`；看 FOB 的选区/几何/FX 哪类消失 | 三者各关一类 → 19/20/24 对应三类 async ticket；无差异 → 别的枚举/未用 |
| **T-ULBVD-05** FxMode/masks | clone 每次只改一个：FxMode 0 / 65536；MaskDestroyed 0；KeepGeometryMask 0；或 FxMode=0+MaskDestroyed=0；看 FX/残骸几何 | 有变化 → 位掩码参与；无变化 → 未消费/需配合 |
| **T-ULBVD-06** FX remapper 路由 | clone #94082 + r1' + r2'；A) DefaultFxRemapper→r2'（8 条）；B) 把 r1' 的 Smoke_100 值 import slot 换另一个已导出 FX path；C) Multi… value→r1'；看施工/生产烟/占领/毁伤 | A/B 有变化 → 表被消费；C vs A 可判 Default/Fake 分工；**不要以修旧 −12 偏移为目标** |
| **T-ULBVD-07** import 字段 | clone 删 `ImposteurSystemProxy`/`World`/`Camera` 各一组；或把 Camera slot 改 0/93（类型不符）看报错；或在测试副本改 scene #1 Fov/FrontClipping（全局相机） | 删后报错/视图消失 → 必填且被消费；Camera 改动影响 → Camera 被读（但全局影响多处） |
| **T-ULBVD-08** QuantizationRange | clone 改 `(1000,1000,1000)` 再 `(1000000×3)`，接 ANZ；看几何错位/抖动/分块/消失 | 有变化 → 量化范围被几何用；崩坏 → 有有效域 |
| **T-ULBVD-09** JobPriority | clone 设 0 / 1 / 100000，计时 FOB LevelBuild 视图出现/加载/帧时间；与 RDA 原版对照 | 高值更快/低值更慢 → 作业优先级；不变 → 不参与调度或瓶颈别处 |
| **T-ULBVD-10** HierarchyTag / ZToken / CaseInfoKey | clone：A) LevelBuildHierarchyTag 0/2；B) ZToken 改已有 TableString；C) CaseInfoKey slot 改到别处或删字段；D) 同时改/不改 State 的 HierarchyTag 做对照；看层级/遮挡/报错 | 错层/消失/遮挡变化/报错 → 相应字段被消费；否则另处/未用 |

详细 `what`/`result` 在 JSON `tests`（10 条，全部 `not_run`）。

## 11. 未知项（open questions 摘要）

- 运行时到底如何消费、何时建 `TUnitLevelBuildViewInstance`（部署/建造预览还是战斗也读）；无源码/反编译/实机。
- 18 字段中多数语义/单位未知（尤其 Modes 19/20/24、FxMode 32768、Ranges 三档、MaskDestroyed 2、KeepGeometryMask 4、QuantizationRange、ZToken、JobPriority、HierarchyTag）。
- PropertyToken 7 项与 StateGeoDatabase / SceneryDescriptorFXAspect（Production/Capture/Captured/Construction/Destruction）的关系；为何 NiveauConstruction/NiveauCaptured 在 EXE 字面为 0。
- Modes 的 19/20/24 是否就是 Selection/Geometry/FX 三类异步 ticket。
- Ranges 的单位/阈值类型；RTTI `evector<refptr<TEvaluable>>` 是否与 Ranges 相关（NDF 是 3 个 float）。
- RTTI 4 个属性类型与 NDF 字段的精确对应（后两个：Evaluable 列表、bool）。
- EXE 的 MaxMidSize/SortPrecision/Sliders/UseSliders 与 NDF 缺的 6 个字段（Camera/World/Ranges/MaskDestroyed/CaseInfoKey/LevelBuildHierarchyTag）的版本/继承解释。
- ImposteurSystemProxy 是否就是 FOB 远距 impostor；CaseInfoKey 的 “Case” 指什么；Fake 材质包为何被用；DefaultFxRemapper 与 Fake 表的触发条件；8 键缺 Construction_SFX/毁伤键时的回退。
- `$/GFX/Everything/DefaultUnitLevelBuildViewDescriptor` 是否做缺省回退；删 Geo.Descriptor 的行为。
- 为什么 23 座 FOB 全共用一份、无国家/型号变体；11 层长期不变是统一设计还是遗留/dead data。
- 直接改 #94082（不 clone）对各 FOB 的实际效果与缓存行为。
- **附带待 lead 核对**：`TLevelBuildFXEntryRemapper` 旧档的 −12 假说应撤回；`TGfxDescriptorModifyLevelBuild.md §4` 的 6 个 TRAN 名应按本档 §4 改 IMPR 路径（本子 Agent 未改其它文件）。

## 12. 关键证据与复现

- **数据**：`data/ndf/everything.ndfbin`（1,578,004 B，sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 15,874 EXPR / 328 IMPR / 30,258 TOPO）。
- **schema**：`data/reports/schema_reference.json` → TUnitLevelBuildViewDescriptor：objects=1；18 props，used=1、total=1、fill=1.0（samples 是旧 TRAN 名/字符串索引，不能当值）。`docs/UNIT_SCHEMA.md` L545：1 | 18 |（前 6 列名）。
- **全量重算**：class_id 215；唯一 `#94082` top=True offset 14,280,618；396 B；18 属性 id 1280–1297；raw hex 在 JSON `instance_record`。`#94080 TArmorDescriptor > #94081 Geo > #94082 > #94083 TCosmeticHaloDesc`。
- **入/出边与闭包**：385,812 条 OREF 扫描；入 46（全 Geo.Descriptor，46 源）；出 2（#102814、#102815）；正闭包 3；反闭包 574；T-34 闭包 295 不含。
- **IMPR/EXPR**：§4/§6 表；EXPR `[94082]`、`[102814]`、`[102815]` 三路径；全 VFS 12,093 ndfbin 的 IMPR/EXPR 扫描已验证。
- **跨文件目标**：`scenerydatabaseproxies.ndfbin`（#0/#2 等 23 对象）、`scene.ndfbin`（#883/#1/#142）、`shaders.ndfbin`（#323/#1472/#1184/#1181/#281）、`gamefx.ndfbin`（15 个 FX_* 导出）、`scenery/database.ndfbin`（TImposteurSystem #5）、`mapconstante/clustermap/mapterrain` 的同路径。
- **版本**：`data/orig/_ndfL_*.orig` 11 层，见 §8。
- **EXE / RTTI**：EXE 字段块 @22862668（base）/ @22996588（derived），TImposteurSystem @22921769，TDecorsHabilleur @22903864，TGfxLevelBuildStateGeoDatabaseModification @22611152，Niveau* 块 @22692148；RTTI L5706–5709 / 9238–9239 / 9266–9268 / 11577–11584 / 11590–11594。
- **编辑器**：temp 工程 import-unit 得到 `tunitlevelbuildviewdescriptor_94082`；`$tran` 显示错名（§4/§7）。
- **复现骨架**（详见 JSON `reproduction`）：

```python
import sys, struct; sys.path.insert(0, "core"); import ndf
n = ndf.load("data/ndf/everything.ndfbin")
o = n.objects[94082]
# IMPR ReferenceTree: node=(token,slot,count); children at pos+12+rel
off, size = n.section("IMPR"); blob = n.data[off:off+size]; imp = {}
def w(pos, path, vis):
    if pos in vis: return
    vis.add(pos); tok, slot, cnt = struct.unpack_from("<III", blob, pos)
    if tok != 0xFFFFFFFF: path = path + [n.trans[tok]]
    if slot != 0xFFFFFFFF: imp[slot] = "/".join(path)
    for k in range(cnt): w(pos + 12 + struct.unpack_from("<I", blob, pos + 12 + 4*k)[0], path, vis)
w(0, [], set())
# {96: $/M3D/Scene/LevelBuildSymbolDatabaseProxy, 92: ...StateGeoDatabaseProxy, 102: ...ImposteurSystemProxy, 3: ...CameraPrincipale, 0: ...DefaultWorld, 104: ...ShaderForLevelBuild_CaseInfoKey, 103: ...MultiRenderTypeMaterialPack_Fake}
```

## 13. 来源（详见 JSON `sources`）

- `docs/modules/DEEP_PLAN.md §2`；`docs/modules/DEEP_ERRATA.md` E-001/E-004。
- `data/reports/schema_reference.json` / `schema_classes.json` / `ndf_dictionary.json`；`data/ndf/everything.ndfbin` 只读全量重算（核心 `core/ndf.py` + 自写脚本）。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（0xAA 那行按 E-001 作废）；`docs/UNIT_SCHEMA.md` L545；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4/§3.2/§6；`docs/modules/03-visual.md`（无本类条目，只有 GfxDescriptor 旁证）。
- 深档：`TGfxDescriptorModifyLevelBuild.md` §4/§4.1、`TGfxLevelBuildGeoDatabaseModification.json`、`TGfxLevelBuildStateGeoDatabaseModification.md`、`TLevelBuildFXEntryRemapper.json/.md`（旧 −12 待撤）、`TDepictionTemplate.json`、`TApparenceModelModuleDescriptor.md`、`TCosmeticStateDBWriterOperatorDesc.json`、`TUniteDescriptor.md`、`TPointCloudProviderOperatorDesc.json`、`TLodSelector.json`、`TInterfaceInGameResources.json`（IMPR 方法）。
- `archive/shelved/reverse_engineering/re_rtti.txt` 上述行；`data/orig/WarGame3.exe.orig` 上述偏移。
- `data/orig/_ndfL_*.orig` 11 层；`core/game_data.GameData()` 只读 VFS 的 scenerydatabaseproxies/scene/shaders/gamefx/scenery.database/map 样本；全 VFS 12,093 ndfbin 的 IMPR/EXPR 扫描。
- 临时工程 `unit_editor.py import-unit Building_FOB_ANZ`（只读检查）。
- 社区：`archive/research/rd_mod-src/development/docs/combat_map_creation.md:213`（LevelBuild 是地图数据）；`archive/research/WGRD-Mod-Toolkit-src/.../visuals.md`（warp 无本类字段）；`archive/shelved/bigmek_data/schema/*`（旧统计 `units_using=23`、category=gameplay、clone_policy=clone，仅参考）。
- Web：2026-12-21/22 检索 `TUnitLevelBuildViewDescriptor`、`UnitLevelBuildViewDescriptor` Wargame、`DefaultUnitLevelBuildViewDescriptor`、`TLevelBuildFXEntryRemapper`、`FX_Batiment_Base_Construction_Call`、`MultiRenderTypeMaterialPackToFxRemapper`、`KeepGeometryMask` Wargame、`NiveauConstruction` Wargame、Wargame Red Dragon LevelBuild FOB modding — **无字段级社区/官方文档命中**。

---

*档案作者：deep-unitlevelbuildview（子 Agent）· 2026-12-22 · 本档只写 `data/modules/deep/TUnitLevelBuildViewDescriptor.json` 与 `docs/modules/deep/TUnitLevelBuildViewDescriptor.md`，未改其它文件，未启动游戏。*
