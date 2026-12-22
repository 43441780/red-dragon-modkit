# TTacticalMapScreenShotGenerationHelper — 战术地图截图生成辅助

> 深度档案 · DEEP_PLAN §2 · `status: needs_test` · `confidence: 推测` · updated 2026-12-22 · author `deep-tacticalmapshot`
>
> 数据：[`data/ndf/everything.ndfbin`](../../../data/ndf/everything.ndfbin)（1,578,004 B，SHA-256 `6b829a65…9dc2c8`）
> 　EXE：[`data/orig/WarGame3.exe.orig`](../../../data/orig/WarGame3.exe.orig)（30,103,040 B，SHA-256 `fe70e785…82ecde`）
> 　配套 JSON：[`data/modules/deep/TTacticalMapScreenShotGenerationHelper.json`](../../../data/modules/deep/TTacticalMapScreenShotGenerationHelper.json)

---

## 0. 一句话

**它是全局 TSingleton「战术地图截图生成辅助」：只存配置，不挂单位。** 唯一实例 **#113869**（class_id **269**）——主相机 + 一张「overview 截图专用」相机移动目标客户端 + `Scene_PostProcess` 场景 + 分辨率 `(1024,1024)` + zone 像素偏移 `(0,10)`，外加 **27 个渲染层、10 个渲染层数组、1 个可变浮点** 的「截图时要隐藏」清单。它的 1024 像素空间正好对上战役 `TTacticalScreenshotZone.PosOnScreenshot`（5 个有数据的战役共 136 个截图定义、689 个 zone，x≤926、y≤969）。

> ⚠️ **最重要口径（E-001）**：除两个 `EugInt2` 外，本类字段全是 `0x09 + 0xAAAAAAAA` 的 **IMPR import 引用**，不是 `n.trans[下标]`。
> `schema_reference.json` 里那些 `TRAN DefaultWorld` / `TRAN WorldImpact_Bomb_NearGround_MissCollider` / `TRAN Fx_ImpactMissileOnAirUnit` / `TRAN MultiRenderTypeMaterialPack_Forest_Stealth` **全部是旧工具的误读**，真实值见 §2/§3。

---

## 1. 它是什么 / 在系统里扮演什么

- **唯一实例**：`everything.ndfbin` 里 375 类 / 126,019 对象中只有 `#113869` 一个本类对象（class_id 269，top=True，8/8 字段填满）。
- **不是模块**：没有 `ControllerName`、`_ShortDatabaseName`、`ClassNameForDebug`、`Modules` 槽；全库 **0 条 ObjectReference 出边、0 条入边**。`Unit_T34_85M #19914` 的 ObjectReference 闭包（295 对象 / 107 类）不含它；`/unit` 从 T-34 点不到。
- **是 TSingleton**：EXE 的 RTTI 有 `TTacticalMapScreenShotGenerationHelper` 与 `TSingleton<...>::Meta`（`re_rtti.txt` L8218–8219）；类注册 **0xBF6AD0** 用工厂 **0xBF7AB0** 调 `0x54F140` 建 0xAC 字节类元数据（存 `0x0204C2C0`），工厂 `new 0x74` 字节（116 B）实例、装主 vtable `0x19BC618` 与 `+0x0C` 的 TSingleton 子对象 vtable `0x19BC644`，把实例指针写到 **`0x0204C424`**；`0x5179F0` 把它挂进 `0x1FDE6FC` 的 TSingletonBase 链表。
- **字段注册（关键）**：`0xBF7EC0` 按 native 偏移 **0x1C / 0x20 / 0x24 / 0x28 / 0x30 / 0x38 / 0x4C / 0x60** 依次注册 `CameraMoverClient, Camera, Scene3D, WantedResolution, ZonePosPixelShift, InterfaceLayersToHide, InterfaceLayerArraysToHide, InterfaceValuesToHide`（见 §3 表）。
- **它做什么（静态推断）**：给「把游戏场景拍成 1024×1024 战术地图缩略图」这条链提供：相机/场景、专用 overview 相机控制器、输出尺寸与区域像素平移、以及截图时要隐藏的渲染层/层数组/可变浮点。数值、类型、命名与战役截图定义数据全部吻合。
- **但**：当前 EXE 除构造/析构外，**没有找到读单例指针 `0x0204C424` 的消费者**；触发时机/是否真正生效未测（见 §11）。不要把它说成已证实的运行时行为。

---

## 2. 唯一实例与身份

| 项 | 值 |
|---|---|
| 类 / class_id | `TTacticalMapScreenShotGenerationHelper` / **269**（`classes[269]`） |
| 实例 | **#113869**，`top=True`，TOPO 0 基第 **24,087**（共 30,258） |
| 对象解压偏移 | **17,308,486**（记录长 580 B，下一个 `#113870` 在 17,309,066） |
| EXPR 导出 | `$/GFX/Everything/TacticalMapScreenShotGenerationHelper`（唯一指向 #113869 的导出） |
| 声明属性 / 填充 | **8 / 8**（prop id 1528–1535；`schema_reference` 每项 used=1/total=1/fill=1.0） |
| ObjectReference | 出 **0** / 入 **0**（126,019 对象递归扫描） |
| import 引用 | **41 条**（3 单值 + 27 + 10 + 1），**37 个唯一 slot**（3,45,228,229,230–262） |
| 原版 native 大小 | **0x74 = 116 B**；类元数据 0xAC=172 B |
| vtable | 主 `0x19BC618`（10 个函数指针）；`+0x0C` TSingleton 子对象 `0x19BC644`（1 个 adjustor thunk `0xBF563F`） |
| 历史层 | 11 个生产层（48574…131544）每层 1 实例、class_id 269、top、路径一致；对象 id 有变化（103272→…→113869） |

**native 布局（字段注册代码逐项压栈确认）：**

```text
+0x00  vptr (0x19BC618)
+0x0C  vptr2 / TSingleton 子对象 (0x19BC644)
+0x1C  CameraMoverClient        (IMPR slot 228)
+0x20  Camera                   (IMPR slot 3)
+0x24  Scene3D                  (IMPR slot 229)
+0x28  WantedResolution         (EugInt2 = 2×int32)
+0x30  ZonePosPixelShift        (EugInt2 = 2×int32)
+0x38  InterfaceLayersToHide    (evector, 20 B 段)
+0x4C  InterfaceLayerArraysToHide (evector, 20 B 段)
+0x60  InterfaceValuesToHide    (evector, 20 B 段)
+0x74  --- object end ---
```

---

## 3. 8 个字段全表

类型均为 NDF 声明的 `TransTableReference` / `EugInt2` / `List`；「解压偏移」为 `ndf.Value.off`，便于直接核字节。

| prop id | 字段 | 类型 | native 偏移 | 原版值（IMPR 正确解析） |
|---:|---|---|---|---|
| 1528 | `CameraMoverClient` | TransTableReference→IMPR | 0x1C | slot **228** → `$/Camera/CameraMoverTargetClientForOverviewScreenshot` |
| 1529 | `Camera` | TransTableReference→IMPR | 0x20 | slot **3** → `$/M3D/Scene/CameraPrincipale` |
| 1530 | `Scene3D` | TransTableReference→IMPR | 0x24 | slot **229** → `$/M3D/Scene/Scene_PostProcess` |
| 1531 | `WantedResolution` | EugInt2 | 0x28 | **(1024, 1024)** |
| 1532 | `ZonePosPixelShift` | EugInt2 | 0x30 | **(0, 10)** |
| 1533 | `InterfaceLayersToHide` | List<IMPR> | 0x38 | 27 项 → 23 个唯一 `TRenderLayer` |
| 1534 | `InterfaceLayerArraysToHide` | List<IMPR> | 0x4C | 10 项 → 10 个 `TRenderLayerArray` |
| 1535 | `InterfaceValuesToHide` | List<IMPR> | 0x60 | 1 项 → slot 45 → `$/M3D/Scene/ShootVideoModeDisabled` |

### 3.1 相机 trio

#### `CameraMoverClient` — overview 截图**专用**的 target client（slot 228）

- `IMPR[228] = $/Camera/CameraMoverTargetClientForOverviewScreenshot` → `pc/ndf/patchable/misc/basecamera.ndfbin` 的 **#62 `TCameraMoverTargetClient`**。
- `basecamera.ndfbin` 只有 2 个 `TCameraMoverTargetClient`：
  - **#53** `$/Camera/CameraMoverTargetClient`（通用）；
  - **#62** `$/Camera/CameraMoverTargetClientForOverviewScreenshot`（本字段）。
- **#62 与 #53 的差别**（本档逐字段对比）：#62 多 `AreaManagerProxy`（IMPR[28] → `$/M3D/Scene/CommandZoneManagerProxy`）与 `ZonesMarginForOrthoView = 1.1`；**没有** `SmartActivateCallbackName` / `SmartActivateGunCamCallbackName` / `InputLayer`；其余 22 个字段逐值相同（`DistanceToTargetFromCameraOverview=32250`、`DistanceToGroundFromCameraOverview=623500`、`OverviewCamSite=-55.0`、`Camera` 也指 `CameraPrincipale` 等）。
- 读法：这是「按 zone 包围盒 + 1.1 倍 margin 取正交 overview」的客户端；所以本类更像「整张战术地图框图的相机控制」，不是玩家在局内用的通用相机。
- slot 228 全库只被本对象用 1 次；11 个老层 raw slot 是 226（不能硬编码）。

#### `Camera` — 主相机（slot 3）

- `IMPR[3] = $/M3D/Scene/CameraPrincipale` → `pc/ndf/nonpatchable/system3d/scene.ndfbin` 的 **#1 `TCameraWithMover`**。
  - `#1.InitialDataRecord → #2 TCameraDataRecordRTTI`：`Fov=0.785398 rad (45°)`、`FrontClipping=1000`、`BackClipping=5,000,000`、`Position=(-1.01,-1.01,200000)`、`Direction=(0.7071,0.7071,0)`、`Up=(0,0,1)`、`Aspect=1.0`。
- **全库共用**：重新统计 everything.ndfbin，raw slot 3 共出现在 **114 个 `Camera` 字段 / 24 个类**（`TMetaCircleDrawer`、本类等）。改它全局换相机；**绝不是截图专属旋钮**。
- `$/Camera/` 下 everything 的 IMPR 只有 93=`CameraMoverManager` 与 228=`…ForOverviewScreenshot`；**没有**别的可用 Camera target client 路径。

#### `Scene3D` — `Scene_PostProcess`（slot 229）

- `IMPR[229] = $/M3D/Scene/Scene_PostProcess` → `scene.ndfbin` **#632 `TScene3D`**（top=True）：9 个 RenderLayers（8× `TRenderLayerIfThenElse` + 1× `TRenderLayerRenderGeometry`）；`SceneFournisseurList → #635 $/M3D/Scene/Scene3D_ScreenSpeedObjectUpdate`；`FrameIndex → #645 TEugBMutableInteger`；`RenderType` 也是 import。
- **同路径的按键线索**：`pc/ndf/patchable/misc/keyboardshortcutsfinal.ndfbin` 中
  - `TKeySceneScreenShoot #3`：`SNAPSHOT` → `Scene3D = $/M3D/Scene/Scene_PostProcess`，`DirectoryName = LocalShotDir:/Screenshots`，`BaseName = Scene_PostProcess`；
  - `TKeySceneScreenShoot #2`：`Shift+SNAPSHOT` → `$/M3D/Scene/Scene_2D_TopInterface`，`BaseName = Scene_2D_VideoAndDialog`。
  - **它和 helper 没有 NDF 边**；只是同一场景名/同一截图概念，属于强线索而非证明。
- 不要和 `Scene_3D_Principale`（主 3D 场景，/M3D/Scene/Scene_3D_Principale）、`Scene_2D_Interface` 混淆。

### 3.2 两个整数

| 字段 | 原版 | 读法 | 坑 |
|---|---|---|---|
| `WantedResolution` | (1024, 1024) | 期望截图分辨率，2×int32（不是 float/vector） | 改它会让 `PosOnScreenshot`（按 1024 网格写死）错位；要同步缩放 5 个战役 ndfscripting 的坐标并重出 PNG。 |
| `ZonePosPixelShift` | (0, 10) | 区域像素坐标的平移量；本类唯一非零整型常量 | 符号（+/-）、是否只 y、与哪个坐标空间相乘，均未证；先做 TMSH-T03，不要假设是「y+10」。 |

**坐标空间旁证**：5 个有截图定义的战役（`ndfscripting.ndfbin`）合计 **136 个 `TTacticalScreenshotDefinition` / 689 个 `TTacticalScreenshotZone`**，`PosOnScreenshot` 全在 1024 内：x∈[64,926]、y∈[98,969]。这与 `(1024,1024)` + `(0,10)` 正好同一尺寸体系。

### 3.3 `InterfaceLayersToHide`（27 项 → 23 个唯一 `TRenderLayer`）

字段名叫「Interface…」，实际横跨 **3 个场景/4 类 UI**（目标全部在 `scene.ndfbin`，都是 `TRenderLayer`）：

| 组 | 个数 | 槽位（原始） | 例子 |
|---|---:|---|---|
| `Scene_2D_Interface` | 11 | 230–240 | `Calque_FxLoupe`、`Calque_Feedback2D`、`Calque_Opaque`、`Calque_Interface`、`Calque_Interface_Text`、`Calque_FX_First`、`Calque_FX_Billboard`、`Calque_FX`、`Calque_Behind_Objective`、`Calque_Objective_0/1` |
| `Scene_3D_Principale` | 9 唯一 | 241–249 | `Calque_Hexagon`、`Calque_SelectionCircles`、`Calque_SelectionCirclesAvion`、`Calque_HighlightCircles`、`Calque_HighlightCirclesAvion`、`Calque_LabelShadow`、`Calque_LabelCartouche`、`Calque_LabelText`、`Calque_HighlightText` |
| `DynamicCampaignShadingScene` | 3 | 250–252 | `Calque_LabelShadow`、`Calque_LabelCartouche`、`Calque_LabelText` |

- **重复**：slot **245–248** 在 index **15–18** 和 **20–23** 各出现一次（`HighlightCirclesAvion, LabelShadow, LabelCartouche, LabelText` 各 2 次）。27 项只对应 23 个唯一层；重复是有意/事故未知。
- 含义（按名+类型）：截图时临时隐藏这些层（不改场景对象本体）。只删 2D 层会留下 3D 标签/圈。
- 完整 27 条路径见 JSON `decoded_items.InterfaceLayersToHide`。

### 3.4 `InterfaceLayerArraysToHide`（10 项）

全是 `TRenderLayerArray`：

- `Scene_2D_Interface` 6：`CalqueArray_PointChaud`、`ArrayUI`、`CalqueArray_Objective`、`CalqueArray_Labels`、`CalqueArray_2DInterface_InGame`、`CalqueArray_2DInterface_OutGame`
- `Scene_2D_TopInterface` 1：`CalqueArray_TopUI`
- `Scene_2D_AlwaysOnTopInterface` 2：`LayerArray_UIDebug`、`CalqueArray_2DInterface_debug`
- `DebugInfo_Scene` 1：`LayerArray_UIDebug3D`

槽位 253–262 各只用 1 次。完整路径见 JSON。

### 3.5 `InterfaceValuesToHide`（1 项）

- 唯一项 slot **45** → `$/M3D/Scene/ShootVideoModeDisabled` → `scene.ndfbin` **#1040 `TEugBMutableFloat`**，唯一字段 `Value = 1.0`。
- **同 slot 的 3 条消费者**（全库重新统计）：
  1. `TBase_Apparence_Constante #18515.DeactivateAllMultiRenderTypeMaterialPack`
  2. `TParamShaderModifier_Constante #18517.DeactivateAllMultiRenderTypeMaterialPack`
  3. `TTacticalMapScreenShotGenerationHelper #113869.InterfaceValuesToHide[0]`
- 它不是 `MultiRenderTypeMaterialPack_Forest_Stealth` 材质包（那是 `n.trans[45]` 的误读）。`ShootVideoModeDisabled` 是全局可变浮点；`Value=1.0` 表示开还是关、列表是「设成某值」还是「toggle」都未知；改 #1040 会串到两个 shader 常量字段。

---

## 4. 引用关系（引用谁 / 被谁引用）

```text
                         (EXE TSingleton 类注册 0xBF6AD0 → 工厂 0xBF7AB0 → 实例 0x0204C424)
                                              │
                                              ▼
                             TTacticalMapScreenShotGenerationHelper #113869
                                              │  （全部为 IMPR import；无 OREF）
   ┌──────────────────────────────┬───────────┼────────────────────────────┬───────────────────────────┐
   │ CameraMoverClient [228]      │ Camera[3] │ Scene3D [229]              │ 27 层 + 10 数组 + 1 值       │
   ▼                              ▼           ▼                            ▼
 basecamera.ndfbin              scene.ndfbin scene.ndfbin                 scene.ndfbin
 #62 TCameraMoverTargetClient   #1 TCamera   #632 TScene3D               #TRenderLayer / TRenderLayerArray
   WithOverviewScreenshot       WithMover    Scene_PostProcess            / #1040 TEugBMutableFloat
```

- **出边**：只有 41 条 import（见 §3；跨文件 `$/Camera/…`→basecamera，`$/M3D/Scene/…`→scene）；0 条 OREF。
- **入边**：**0 条 OREF**（126,019 对象递归扫描）；**0 条 import 路径**指向 `$/GFX/Everything/TacticalMapScreenShotGenerationHelper`（全 VFS 12,093 个 .ndfbin 的 IMPR 全扫 + 11 个 `_ndfL` 层各 2,664 个文件逐层复核；只有 everything.ndfbin 有本类）；只有 1 条 EXPR 导出名指向它（TOPO top=True）。
- **不是这些的成员/字段**：`TWorldInterface #115030`（17 字段）、`TGamePhaseManagerDescriptor` / `TWargameGamePhaseDescriptor` / `TDeploiementGamePhaseDescriptor` / `TWargameStrategicGamePhaseDescriptor` 都没有任何 OREF/import 指向 #113869；T-34-85M 闭包也没有它。
- **无同层/跨层复用**：41 条 import 中除 3（Camera，114 个字段共用）、45（3 个消费者）、234（`TGfxDescriptorTexte #115038.Calque` 共用）外，其余 slot 都被本对象独用；245–248 只是本对象自己重复。
- **引擎怎么找到它**：TSingleton 类注册（`0xBF6AD0`）；受保护的不是 NDF 对象图；`0x5179F0` 把它插入 `0x1FDE6FC` 的 TSingletonBase 链表。**本轮没有找到直接读取单例指针 0x0204C424 的消费者**（5 处引用 = 工厂写 1 + 析构/清理 4）。

---

## 5. 下游：战役「战术地图截图」数据（看懂它服务谁）

虽然本类与其他 NDF 对象没有边，**数据形状**把用途锁得很紧：

- 5 个动态战役的 `pc/ndf/patchable/scenario/campdyn_*/ndfscripting.ndfbin` 里有：
  - `TTacticalScreenshotDefinitionList`（1 个对象，top）→ `ScreenshotDefinitions`：**MapList `Int32` 键 → `TTacticalScreenshotDefinition`**（crown_jewel 为 #2259，36 对）。
  - `TTacticalScreenshotDefinition` → `Texture`（`TUIResourceTexture`，`FileName` 例 `GameData:/Assets/2D/Interface/UseStrategic/TacticalMapScreenshots/WG3_CampDynTactic_CJ_3.png`）＋ `ZoneList`（`TTacticalScreenshotZone`，例 crown_jewel #2260 → 6 个 #2291…）。
  - `TTacticalScreenshotZone` 的字段：`PosOnScreenshot`（EugInt2，如 (711,513)）、`Id`、`RoadLink`（如 Alamo/Link_204）、`AlamoPriority`、`GeneratedCommandPoints`、`HasReinforcementLocation`、`HasAerialCorridor`、`HasMaritimeCorridor`。
- 这些对象与 #113869 **0 条引用边**（全库 0 OREF 入边 + 0 import 路径的必然结果）；它们是 UUID 的「显示哪张图 / 点哪里」，本类像「怎么拍这张图」的全局设置。
- 按键侧：`TKeySceneScreenShoot`（`keyboardshortcutsfinal.ndfbin`，8 个对象的小文件）里 `SNAPSHOT` 命中 `Scene_PostProcess` 并写 `LocalShotDir:/Screenshots`；`Shift+SNAPSHOT` 是 `Scene_2D_TopInterface`。`SNAPSHOT` 的真实键位/是否读 helper 未证。
- EXE RTTI 另有 `TUIShowMapScreenshot` / `TUIShowMapTitle` / `TUIShowMapModalElementBackground`（Wargame 命名空间，**不是 NDF 类**）——名字上像弹窗显示地图截图的 UI；没找到和 helper 的边。

---

## 6. 怎么用 / 怎么改

### 6.1 只是想让战役地图换图 / 改点击框

**改本类没用**；应改对应的 `campdyn_*/ndfscripting.ndfbin`：

1. `TTacticalScreenshotDefinitionList.ScreenshotDefinitions`（int 键 → `TTacticalScreenshotDefinition`）；
2. `TTacticalScreenshotDefinition.Texture` → `TUIResourceTexture.FileName`（替换 PNG 逻辑路径）；
3. `TTacticalScreenshotDefinition.ZoneList` → 各 `TTacticalScreenshotZone.PosOnScreenshot`（1024 网格）/ `Id` / `RoadLink` 等。

这些都是 OREF（scenario 文件对象），与 helper 的 IMPR 清单无关。重打贴图包时按 `TUIResourceTexture` 的约定（FileName 是 `.png/.tga` 逻辑路径，实际落到 `.tgv` 包）。

### 6.2 真要改本对象（全局、高风险）

- **定位**：表编辑器「其他类表」→ `TTacticalMapScreenShotGenerationHelper` 唯一行 **#113869**；或 `core/ndf_explore.py` / `core/ndf.py` 按 class_id 269。
- **只能改副本 / 草稿叠加**；不要动 `data/orig` 或原版 `data/ndf`。
- **能还算安全地改的只有两个 EugInt2**：`WantedResolution`（+0x28）、`ZonePosPixelShift`（+0x30）。改分辨率要同步缩放所有 `PosOnScreenshot`。先做 TMSH-T02/T03。
- **import 字段别用 `tran:` / `refs:` 改**：那只是表编辑器显示语法；`core/ndf_edit.NdfEditor.set_scalar` 对 `0xAAAAAAAA` 不支持。写回要**保留 4 字节 raw slot + 重建 IMPR 树/NDF**（328 个 slot 已全被用，新路径必须扩 IMPR）。表编辑器当前也不支持增/删 List 长度（`docs/TABLE_EDITOR.md` L119）。
- **不要动的共享 slot**：3（114 个 Camera 字段 / 24 类）；45（另 2 个 shader 常量消费者）；234（`TGfxDescriptorTexte #115038.Calque`）。
- **不要硬编码**：对象 id / raw slot 随构建变化（11 层中 103272→113869、222/223→228/229）。始终按类名/当前 IMPR 路径解析。
- **不要克隆**：TSingleton 只认 `0x0204C424` 这一个实例；clone 出来的孤儿不生效。
- **可换目标很少**：`$/Camera/` 只有 manager（93）与 overview screenshot client（228）；`TScene3D` 场景候选 0/1/229 等要先核导出类型。换错大概率黑屏/崩溃。
- **验证优先级**：TMSH-T01（触发/基线）→ T02（分辨率）→ T03（像素偏移）→ T04/T05（隐藏层/数组）→ T06（#1040 浮值）→ 高风险 T07（换 import 目标）。全部 **not_run**，由 lead 的统一测试通道执行。

---

## 7. 坑（必须记住的）

1. **0x09+0xAAAAAAAA 是 IMPORT**，不是 TRAN 下标；`schema_reference` 的 4 个样本名全是误读（`DefaultWorld`、`WorldImpact_Bomb_NearGround_MissCollider`、`Fx_ImpactMissileOnAirUnit`、`MultiRenderTypeMaterialPack_Forest_Stealth`）。
2. `Camera` 的 slot 3 是 **114 个 Camera 字段 / 24 类** 的共用值，不能为截图改。
3. slot 45 有 3 个消费者（#18515、#18517、本对象）；目标是 scene `#1040 TEugBMutableFloat(Value=1.0)`，不是材质包；改 #1040 会串到两个 shader 常量字段。
4. `InterfaceLayersToHide` 27 项只有 23 个唯一层：245–248 在 index 15–18 与 20–23 重复 4 项；别当 27 个不同层。
5. 名字带 `Interface`，实际覆盖 2D UI 11 层 + `Scene_3D_Principale` 9 个唯一层 + `DynamicCampaignShadingScene` 3 层；只删 2D 层仍留下 3D 标签/圈。
6. **0 OREF 入/出**：OREF 图、模块树、`/unit`、T-34 闭包、TWorldInterface、GamePhase 描述符都碰不到它；只能用 IMPR/类表/对象 id 定位。
7. TSingleton 唯一：clone 无效；改一处全局共变，没有 per-map / per-unit 隔离。
8. `WantedResolution`/`ZonePosPixelShift` 是 **EugInt2（2×int32）**，不是 float/vector；改分辨率不同步缩放 `PosOnScreenshot` 就错位（1024 空间，x≤926/y≤969）。
9. `ZonePosPixelShift=(0,10)` 的符号/分量未证；不要写成「y+10」。
10. 当前 EXE 没有读到 `0x0204C424` 的消费者（只 工厂写 + 析构/清理 4 处）；只注册了 TSingleton。不要宣称改后一定会看见截图变化。
11. `table_editor` 的 `tran:` 只显示；`NdfEditor.set_scalar` 不支持 import；新 import 需扩 IMPR（328 slot 已满）。
12. 11 生产层路径一致但对象 id/raw slot 会变；脚本不能硬编码 id/slot。
13. `Scene3D` 是 `Scene_PostProcess`，不是 `Scene_3D_Principale`；`CameraMoverClient` 是专用 overview 变体，不是通用 #53。
14. `TKeySceneScreenShoot` 的 SNAPSHOT 按键也是拍 `Scene_PostProcess` 到 `LocalShotDir:/Screenshots`，但和本类无数据边——线索不是证据。

---

## 8. 证据（可复算的硬事实）

- **文件**：everything.ndfbin 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 15,874 EXPR / 328 IMPR slot（全部被用）/ 13,043 import 引用。
- **对象**：#113869，class_id 269，top；解压偏移 17,308,486，记录长 580 B；8 个 prop id 1528–1535 全 1/1；EXPR `$/GFX/Everything/TacticalMapScreenShotGenerationHelper`；TOPO 24,087（0 基）。
- **值/偏移**：228 @17308502；3 @17308518；229 @17308534；EugInt2(1024,1024) @17308546；EugInt2(0,10) @17308562；List[27] @17308906；List[10] @17309038；List[1] @17309062（项 @17309058 = slot 45）。
- **IMPR 复核**：可看到 328 slot；`IMPR[3/228/229/45]` 和 230–262 的路径见 §3；本对象 41 条 / 37 唯一 slot；`Camera` slot 3 使用 114 次 / 24 类；slot 45 使用 3 次；slot 234 使用 2 次；245–248 各 2 次（都在本对象）。
- **跨文件**：`scene.ndfbin`（21,943 B）EXPR #1 → `TCameraWithMover`、#632 → `TScene3D`、#1040 → `TEugBMutableFloat`；`basecamera.ndfbin`（5,198 B）EXPR #62 → `TCameraMoverTargetClient`、#53 为通用对照。IMPR 用的 ReferenceTree 与 EXPR 同格式（WRG-Patcher：`ReferenceTree.h` L88–117，`DocumentReader.h` L35–52，`NativeValueLayout.h` L94–99）。
- **EXE**：PE32 imagebase 0x400000；RTTI TD 0x1EDE68C，主 COL 0x1BBB5B0，+0xC COL 0x1BBB66C，CHD 9 个 base；类注册 0xBF6AD0 → 工厂 0xBF7AB0（new 0x74）→ 实例指针 0x0204C424；字段注册 0xBF7EC0 偏移 0x1C/0x20/0x24/0x28/0x30/0x38/0x4C/0x60；vtable 0x19BC618 / 0x19BC644。全文件对 0x0204C424 仅 5 处引用（4 析构/清理 + 1 工厂写）。
- **VFS / 历史**：全 VFS 12,093 个 .ndfbin 全扫（0 失败；IMPR 路径 0 命中本对象）；11 个生产层各 2,664 个 .ndfbin 逐层复核，每层 1 实例、8 字段路径完全一致（对象 id/raw slot 变）；类只在 `pc/ndf/patchable/gfx/everything.ndfbin`。0 OREF 入边（126,019 对象全属性递归）。
- **T-34**：Unit_T34_85M #19914 BFS = 295 对象 / 107 类，不含 #113869。TWorldInterface #115030 与 GamePhase 描述符类无入边。
- **下游**：5 个 campdyn 场景共 136 `TTacticalScreenshotDefinition` / 689 `TTacticalScreenshotZone`（无数据战役的是 0/0）；zone 坐标 x∈[64,926]、y∈[98,969]；Textures 为 `GameData:/Assets/2D/Interface/UseStrategic/TacticalMapScreenshots/WG3_CampDynTactic_*.png`。
- **按键**：`keyboardshortcutsfinal.ndfbin` 的 `TKeySceneScreenShoot #3`（SNAPSHOT）→ `$/M3D/Scene/Scene_PostProcess`、`LocalShotDir:/Screenshots`；#2（Shift+SNAPSHOT）→ `Scene_2D_TopInterface`。

---

## 9. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_ERRATA.md` E-001/E-001d；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_SCHEMA.md` L567；`docs/modules/DEEP_COVERAGE.md`。
- `data/reports/schema_reference.json` 的本类条目（objects=1 / 8 props；**旧样本名作废**）；`data/reports/schema_classes.json`。
- 深档：`TParamShaderModifier_Constante.{md,json}`（slot 45 更正）、`TBase_Apparence_Constante.{md,json}`（slot 45 第 3 消费者）、`TLabelTransformVerticalFollowView.md`（Camera IMPR slot 列表含 228）、`TModernWarfareTacticalGameRulesHelper.{md,json}`（TSingleton 方法论）、`TUIResourceTexture.json`。
- `docs/TABLE_EDITOR.md`（L62–70、L119、L122–136）；`docs/modules/05-identity-logic.md`（查过无本类）。
- 源码依据：`archive/research/WRG-Patcher-src/.../{NativeValueLayout.h L94–99, DocumentReader.h L35–52, ReferenceTree.h L88–117}`；`archive/shelved/reverse_engineering/re_rtti.txt` L8218–8219；`re_xrefs.pkl`（无本类新地址，本轮以 pefile+capstone 自扫补足）。
- 原始数据：`data/orig/_ndfL_*.orig` ×11；从 `_ndfL_131544.orig` 抽出 `scene.ndfbin`、`basecamera.ndfbin`、`keyboardshortcutsfinal.ndfbin`、`ui/components.ndfbin`、5 个 `campdyn_*/ndfscripting.ndfbin` 只读解析。
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/*.md`、`archive/research/rd_mod-src/development/docs/*`：grep `TacticalMapScreenShotGenerationHelper` / `ScreenShot` / `TacticalMap` / `TacticalScreenshot` → **0 命中**。
- **web_search**（`TacticalMapScreenShotGenerationHelper`、`TacticalMapScreenshots`、`TTacticalScreenshotDefinition`、`CameraMoverTargetClientForOverviewScreenshot`、`TTacticalScreenshotZone`、`WG3_CampDynTactic`、`ShootVideoModeDisabled`）→ **没有相关权威文档**；只有泛泛的 Wargame wiki / moddingSuite / 攻略。社区背景：<https://github.com/is-consulting/moddingSuite>、<https://wargame.fandom.com/wiki/User_talk:Trineroks?oldid=20552#1>。**没有任何社区字段说明，本档语义全部来自数据与静态反汇编。**

---

## 10. 实验规格（全部 not_run）

> 按子 Agent 规程：不启动游戏、不改 NDF。以下只写规格，由 lead 统一测试通道执行；先在副本上做。

| id | 状态 | 内容 | 判读 |
|---|---|---|---|
| TMSH-T01 | not_run | 触发/基线：SNAPSHOT（`TKeySceneScreenShoot #3`）或任一 campdyn 战役触发地图截图；记录 `LocalShotDir:/Screenshots` 是否有 1024×1024 文件、哪些 UI 层被隐藏。 | 产生 1024×1024 且 UI 被隐 → 方向成立；无输出 → 可能只是开发残留/离线工具。 |
| TMSH-T02 | not_run | 只改 `WantedResolution` 1024→512（另轮 2048），触发；量输出尺寸 + 看 `PosOnScreenshot` 叠框是否错位。 | 尺寸随之变 → 被读作输出分辨率；不变 → 非该链或别处固定。 |
| TMSH-T03 | not_run | 只改 `ZonePosPixelShift` (0,10)→(0,0)/(0,40)；比较 zone 叠框/热区的整体位移。 | 整体移动 → 字段生效并得方向；不动 → 未消费/另处消费。 |
| TMSH-T04 | not_run | 去掉 `Scene_3D_Principale/Calque_LabelText`（或 `LabelShadow`）与 `Scene_2D_Interface/Calque_Interface`，看 3D 标签 / 2D UI 是否重新出现；再删 index 20–23 重复 4 项。 | 层重现 → 隐藏语义成立；删重复无差异 → 冗余；有差异 → 有顺序语义。 |
| TMSH-T05 | not_run | 去掉 `InterfaceLayerArraysToHide` 的 `CalqueArray_PointChaud` / `ArrayUI`，看 2D 标签数组/界面是否重现。 | 重现 → TRenderLayerArray 隐藏语义成立；不变 → 未消费/被覆盖。 |
| TMSH-T06 | not_run | 把 scene #1040 `TEugBMutableFloat.Value` 1.0→0.0（另轮 2.0），或清空本列表；在会触发 shoot video/cinematic 的场景比较截图/镜头。注意共享 #18515/#18517。 | 变化 → 值被读；不变 → 未消费或 0/1 方向无关；异常先还原。 |
| TMSH-T07 | not_run | （高风险，可选）副本改 `CameraMoverClient` 228→93（manager，类型不同）或 `Scene3D` 229→1（JustAfterShadingScene，类型待核）；看是否加载/截图崩溃。 | 仅确认运行时是否读这两个 import 目标；不应在原版数据上做。 |

---

## 11. 不确定 / 开放问题

1. **谁消费它？** 全 EXE 对单例指针 `0x0204C424` 只有工厂写 + 析构/清理 4 处；没有读到 8 字段的截图函数。TSingletonBase 链表（`0x1FDE6FC`，69 处引用）的通用遍历 / 控制台命令 / 开发键是否间接调用，未追。
2. **截图是运行时还是开发期离线生成？** 截图 PNG（如 `WG3_CampDynTactic_CJ_3.png`）如何被 `TUIResourceTexture`/打包资源消费未追；`vfs_index` 里没有 `.png` 条目（只有 `.tgv`、`.ndfbin` 等）。
3. **字段是否真的生效**：`WantedResolution` 是否等于输出像素、`ZonePosPixelShift` 的符号/分量、两个隐藏清单是临时隐藏还是改渲染状态，均未测（TMSH-T01..T05）。
4. **4 个重复项**（slot 245–248 各出现两次）：事故、按集合语义无害、还是占位/顺序作用？未知。
5. **`InterfaceValuesToHide` 语义**：只有 `scene #1040 TEugBMutableFloat(Value=1.0)`；组件是设 0/1、toggle，还是做临时覆盖？1.0 对 `ShootVideoModeDisabled` 是开还是关？#1040 同时被 #18515/#18517 引用，改它全局副作用未知。
6. **`ShootVideoModeDisabled` 的含义**：EXE 字符串查不到该名；似乎与射击视频/过场/后处理有关，具体不明。
7. **与战役截图定义的关系**：只有命名与 1024 坐标空间吻合；0 条 NDF 引用边。1024×1024 PNG 是否真由本类生成、`PosOnScreenshot` 是否再吃 `ZonePosPixelShift`，未证。
8. **SNAPSHOT 键**：`TKeySceneScreenShoot` 用同一 `Scene_PostProcess`，但没有边；实际键位与是否读 helper 未追。
9. **TSingleton/类注册如何调用它**：10 个主 vtable 函数的语义未逐一识别（很可能都是 TBaseClass 继承的反射/析构方法）；是否有通用初始化/销毁循环调用，未知。
10. **`TUIShowMapScreenshot` 等**只在 EXE RTTI（NDF 无类），是否消费 `TTacticalScreenshotDefinitionList` 并显示、是否与本类供图有关，未证。
11. **更广的版本**：11 个生产层路径一致，但对象 id/raw slot 变；更早/其它平台版本是否仍有本类、字段是否不同，未查。

---

*配套 JSON 含：`decoded_items`（27+10+1 条完整路径）、`layout`、`native_bindings`、`instance_stats`、`historical_layers`、`exe_static_evidence`、`reproduction`、全部 7 条实验规格原文。*
