# TUITacticalShootingCursorResource — 战术射击光标资源（瞄准准星总资源）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-shootingcursor` · 状态 **needs_test** · 置信度 **确定**（结构/计数/引用/IMPR 直接重算；字段在游戏内的视觉/时序语义多为按名字推断，见 §8）。
> 机器可读版：[`data/modules/deep/TUITacticalShootingCursorResource.json`](../../../data/modules/deep/TUITacticalShootingCursorResource.json)。
> 数据源：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象，1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；与 VFS `pc/ndf/patchable/gfx/everything.ndfbin` 逐字节相同）、VFS 全部 12,093 个 `.ndfbin`（只读）、`data/orig/WarGame3.exe.orig`（只读）。**本轮没有启动游戏、没有改 NDF、没有改其它文件。**
>
> **E-001 勘误适用**：本类 5 个 NDF 类型为 `TransTableReference` 的字段实际是 **IMPR import**，不是 TRAN 下标。旧 `schema_reference`/`ndf_dictionary` 的 `TRAN[3] DefaultWorld`、`TRAN[282] IntrinsicOperatorOr`、`TRAN[193] Fx_Deplacement_Boat_Center`、`TRAN[194] ToVector`、`TRAN[283] FX_FeedbackSS_Degats_OffScreen_Call` 均作废。另：`TUICursorDefinition` 的 slot 283–291 也是 import（见 §2.3），旧 `TUICursorDefinition` 深档的 TRAN 名称与“键2–11 无名”需重读。

## 0. 一句话

**全库唯一的战术瞄准/光标总资源 #115047（class_id 309，29 个属性、29/29 全填）**：它把 **12 槽硬件光标**（`CursorList`→`TUICursorDefinition`）、**8 槽软件武器光标**（`WeaponCursorList`→`TUIWeaponCursorDefinition`→`TMouseCursorAnimationSoftware`→`TUIResourceTexture`）、**6 个 `CursorColor_*`**、**6 个 `TextStyle_*` 槽（3 个 `TTextStyle`）**、`ParagraphStyle`、`TypeFace`、`Camera`、`UILayer`、`TextureDrawer` 以及 `BlinkInterval`、`PrecisionIndicator*`、`OrderValidation*`、`BonusDisplay*` 集中在一处。它不在单位/模块链上，只由 `TUIWargame2TacticalShootingFeedbacksResource #115040.CursorResource` 引用；#115040 又被选择、生产两个反馈管理器共用。

## 1. 对象图位置

```text
TWorldInterface #115030 (top, 0 入边, 17 属性)
 ├─ SelectionFeedbackManager  → TCurrentSelectionFeedbackManager #115034 (top, 3 属性)
 └─ ProductionFeedbackManager → TCurrentProductionFeedbackManager #115035 (top, 3 属性)
        │ 两个 manager 的 TacticalFeedbackResource 都指向同一个 #115040
        ▼
TUIWargame2TacticalShootingFeedbacksResource #115040 (top, 2 属性, 入边 2)
 ├─ CursorResource → TUITacticalShootingCursorResource #115047  ← 本类（全库 1 个；非 top；29 属性；入边 1）
 │    ├─ Camera                IMPR[3]   → $/M3D/Scene/CameraPrincipale            → scene #1 TCameraWithMover
 │    ├─ UILayer               IMPR[282] → $/UserInterface/UILayer_2DInterface_InGame → userinterface #9 TUILayer
 │    ├─ BlankHardwareCursor   ObjectRef → TMouseCursorAnimation #113826 (Curseur_Blank_01.tga)
 │    ├─ DefaultHardwareCursor IMPR[283] → $/UI/Components/MouseCursorAnimationDefault → components #606
 │    ├─ TextureDrawer         IMPR[193] → $/UserInterface/UITextureDrawer_ColorMultiply → userinterface #21
 │    ├─ CursorList            MapList<UInt32,TUICursorDefinition> {0..11} → #115049..#115060
 │    ├─ WeaponCursorList      MapList<UInt32,TUIWeaponCursorDefinition> {1..8} → #115061..#115068
 │    ├─ 6 × CursorColor_*     Color32 (Default/Inefficient/OutOfRange/Unseen/Blocked/Invalid)
 │    ├─ ParagraphStyle        → TParagraphStyle #115069
 │    ├─ TypeFace              IMPR[194] → $/M3D/Typefaces/Typeface3D_Default → typefaces #20 TTypefaceProxy
 │    ├─ 6 × TextStyle_*       → TTextStyle #115070 (WithinRange,Bonus) / #115071 (OutOfRange,Unseen,Invalid) / #115072 (Blocked)
 │    └─ BlinkInterval / PrecisionIndicator* / OrderValidation* / BonusDisplay*
 └─ LoSResource → TUITacticalShootingLoSResource #113876 (top, 8 属性；本档不展开)
```

要点：
- **入边只有 1 条**：`#115040.CursorResource`（全 126,019 对象递归扫 ObjectReference/List/MapList/Map 的 ObjectReference 边）。
- **但事实上是两侧共享**：#115040 的入边有 2 条（#115034 与 #115035 的 `TacticalFeedbackResource`），所以选择侧/生产侧用同一个 #115040 → 同一个 #115047。
- **反向闭包 5 个对象**：`115047 ← 115040 ← {115034,115035} ← 115030`；#115030 0 入边，是 TOPO 根。
- **正向闭包 43 个对象**（计数见 §2.6）；其中 top 只有 `TMouseCursorAnimation #113826` 与 8 个 `TUIResourceTexture #115081–#115088`。
- **不是单位资源**：`Unit_T34_85M #19914` 的 295 对象前向闭包与 #115047 交集 0；反向 5 对象里没有 TUnite*/TModuleSelector。

## 2. 全库数据画像

### 2.1 声明与实例

`data/reports/schema_reference.json`：objects=1；props 29；每项 used=1、total=1、fill=1.0。`data/schema/unit_schema/class_schema_all.json`：objects=1、property_count=29。`docs/UNIT_SCHEMA.md` L600：1 / 29。本轮重算：class index 309；实例 1 个 **#115047**；class 声明属性 29 个，prop_id 连续 **1702–1730**；对象记录在 OBJE 偏移 **17384207**、长 **940 B**（下一对象 @17385147）；`top=False`、EXPR 名 None、无 `ClassNameForDebug`/`_ShortDatabaseName`。

29 个字段全部填充（29/29 = 100%）。下表按 NDF 声明顺序（= prop_id 顺序）列：

| 属性 | NDF 类型 | prop_id | EXE 运行时偏移 | 唯一实例 #115047 的值 |
|---|---|---:|---:|---|
| `Camera` | TransTableReference | 1702 | 0x0C | IMPR[3] → `$/M3D/Scene/CameraPrincipale` → scene #1 TCameraWithMover |
| `UILayer` | TransTableReference | 1703 | 0x10 | IMPR[282] → `$/UserInterface/UILayer_2DInterface_InGame` → userinterface #9 TUILayer |
| `BlankHardwareCursor` | ObjectReference | 1704 | 0x14 | → #113826 TMouseCursorAnimation (Curseur_Blank) |
| `DefaultHardwareCursor` | TransTableReference | 1705 | 0x18 | IMPR[283] → `$/UI/Components/MouseCursorAnimationDefault` → components #606 |
| `TextureDrawer` | TransTableReference | 1706 | 0x1C | IMPR[193] → `$/UserInterface/UITextureDrawer_ColorMultiply` → userinterface #21 |
| `CursorList` | MapList<UInt32,TUICursorDefinition> | 1707 | 0x20 | 12 项，键 0–11 → #115049–#115060（每值入度 1） |
| `WeaponCursorList` | MapList<UInt32,TUIWeaponCursorDefinition> | 1708 | 0x28 | 8 项，键 1–8 → #115061–#115068 |
| `CursorColor_Default` | Color32 | 1709 | 0x30 | (255,255,117,255) |
| `CursorColor_Inefficient` | Color32 | 1710 | 0x34 | (0,0,255,255) |
| `CursorColor_OutOfRange` | Color32 | 1711 | 0x38 | (0,0,255,255) |
| `CursorColor_Unseen` | Color32 | 1712 | 0x3C | (0,0,255,255) |
| `CursorColor_Blocked` | Color32 | 1713 | 0x40 | (0,0,255,255) |
| `CursorColor_Invalid` | Color32 | 1714 | 0x44 | (128,128,128,255) |
| `ParagraphStyle` | ObjectReference | 1715 | 0x4C | → TParagraphStyle #115069 (Alignment=1, VerticalAlignment=2) |
| `TypeFace` | TransTableReference | 1716 | 0x48 | IMPR[194] → `$/M3D/Typefaces/Typeface3D_Default` → typefaces #20 TTypefaceProxy |
| `TextStyle_WithinRange` | ObjectReference | 1717 | 0x54 | → TTextStyle #115070（与 Bonus 共享） |
| `TextStyle_Bonus` | ObjectReference | 1718 | 0x50 | → TTextStyle #115070 |
| `TextStyle_OutOfRange` | ObjectReference | 1719 | 0x58 | → TTextStyle #115071（与 Unseen、Invalid 共享） |
| `TextStyle_Unseen` | ObjectReference | 1720 | 0x5C | → TTextStyle #115071 |
| `TextStyle_Blocked` | ObjectReference | 1721 | 0x60 | → TTextStyle #115072（只有字体大小/AllowSmallFont） |
| `TextStyle_Invalid` | ObjectReference | 1722 | 0x64 | → TTextStyle #115071 |
| `BlinkInterval` | Float32 | 1723 | 0x68 | 0.5 |
| `PrecisionIndicatorWithinRange` | WideString | 1724 | 0x6C | "+++++" |
| `PrecisionIndicatorOutOfRange` | WideString | 1725 | 0x70 | "-----" |
| `OrderValidationDuration` | Float32 | 1726 | 0x74 | 1.0 |
| `OrderValidationFadeDuration` | Float32 | 1727 | 0x78 | 1.0 |
| `OrderValidationFadeFromColor` | Color32 | 1728 | 0x7C | (255,255,255,255) |
| `BonusDisplayWaitDuration` | Float32 | 1729 | 0x80 | 0.5 |
| `BonusDisplayWriteDuration` | Float32 | 1730 | 0x84 | 2.0 |

- `Class_id` 309 在 375 个类的列表里，紧邻 TUIWeaponCursorDefinition(311)/TUICursorDefinition(310) 等。
- 29 个字段 = 5 个 import + 2 个 MapList + 8 个 ObjectReference + 7 个 Color32 + 5 个 Float32 + 2 个 WideString。
- EXE 运行时偏移是同一对象基址的成员偏移（0x88 字节对象）；下文 §4 说明哪些直接由注册函数证实、哪些由缺口推得。

### 2.2 五个 TransTableReference 字段的 IMPR 正确解析

`off,size = n.section('IMPR')`；节点为 `token, slot, childCount` 三个 u32；`slot != 0xffffffff` 时 `imp[slot] = '/'.join(path)`；子偏移相对 node+12。全文件 328 个 slot 全部解析。本类 5 个字段的 raw 及跨文件目标：

| 字段 | raw slot | IMPR 路径 | 跨文件目标（EXPR 命中） | 备注 |
|---|---:|---|---|---|
| `Camera` | 3 | `$/M3D/Scene/CameraPrincipale` | scene.ndfbin #1 TCameraWithMover（EXPR 同名；InitialDataRecord→#2 TCameraDataRecordRTTI；Fov 0.785398、FrontClipping 1000、Position z 200000） | 全 everything 用 114 次（24 个类）；旧显示 `TRAN[3] DefaultWorld` 错 |
| `UILayer` | 282 | `$/UserInterface/UILayer_2DInterface_InGame` | userinterface.ndfbin #9 TUILayer（EXPR 同名；_ShortDatabaseName=UILayer_2DInterface_InGame；Scene import→scene #776 TSceneInterface2D；UserInputLayer import；RenderLayersManager→#3） | 全 everything 仅本字段用 282；旧显示 `TRAN[282] IntrinsicOperatorOr` 错 |
| `TextureDrawer` | 193 | `$/UserInterface/UITextureDrawer_ColorMultiply` | userinterface.ndfbin #21 TUITextureDrawer（EXPR 同名；ShaderDescriptor→`$/M3D/Shader/MaterialInterface2D_Blend`） | 全 everything 用 5 次（本类 + 4 个 TDebugLabelDescriptor）；旧显示 `TRAN[193] Fx_Deplacement_Boat_Center` 错 |
| `TypeFace` | 194 | `$/M3D/Typefaces/Typeface3D_Default` | typefaces.ndfbin #20 TTypefaceProxy（EXPR 同名；DefaultTypeface→#1 TFreeType3DSimulatedTypeface） | 全 everything 用 5 次（本类 + 同样 4 个 debug 标签）；旧显示 `TRAN[194] ToVector` 错 |
| `DefaultHardwareCursor` | 283 | `$/UI/Components/MouseCursorAnimationDefault` | components.ndfbin #606 TMouseCursorAnimation（EXPR 同名；TextureList→#607；FileNameList[0]=GameData:/Assets/2D/Cursors/CurseurDefault.png；cycle 1.0；HotSpot (1,1)） | 全 everything 用 2 次（本类 + TUICursorDefinition #115050 的 HardwareMouseCursorAnimation）；旧显示 `TRAN[283] FX_FeedbackSS_Degats_OffScreen_Call` 错 |

- 这 5 个字段旧工具显示的名字（DefaultWorld / IntrinsicOperatorOr / Fx_Deplacement_Boat_Center / ToVector / FX_FeedbackSS_Degats_OffScreen_Call）全是把 slot 当下标查 `n.trans[]` 的误读；按 E-001 与 WRG-Patcher 的 `ReferenceKind::IMPORT` 规则**作废**。
- **slot 级共享**（全 everything 统计）：slot 3 用 114 次（24 个类）；slot 282 只本类；slot 283 用 2 次（本类 + TUICursorDefinition #115050）；slot 193 用 5 次（本类 + TDebugLabelDescriptor #113480/#113486/#113496/#113500）；slot 194 用 5 次（同 4 个 debug 标签）。改一个 import 表项会同时影响所有使用者，不能当字段私有值。
- 目标对象细节：
  - **Camera** → `scene.ndfbin #1 TCameraWithMover`（top；3 属性；InitialDataRecord→#2 TCameraDataRecordRTTI：Fov=0.785398、FrontClipping=1000、Position=(−1.01,−1.01,200000)、Direction=(0.707,0.707,0)、Up=(0,0,1)、BackClipping=5000000；LockMoveCommandName=`Camera::Stop`）。
  - **UILayer** → `userinterface.ndfbin #9 TUILayer`（top；4 属性；_ShortDatabaseName=`UILayer_2DInterface_InGame`；UserInputLayer→`$/M3D/Input/UserInputLayerHandler/InputLayer_2DInterface_InGame`；Scene→`$/M3D/Scene/Scene_2D_Interface` = scene #776 TSceneInterface2D；RenderLayersManager→#3 TUIRenderLayersManager）。
  - **TextureDrawer** → `userinterface.ndfbin #21 TUITextureDrawer`（top；ShaderDescriptor→`$/M3D/Shader/MaterialInterface2D_Blend`）。
  - **TypeFace** → `typefaces.ndfbin #20 TTypefaceProxy`（top；DefaultTypeface→#1 TFreeType3DSimulatedTypeface；#1 的 Material→`$/M3D/Shader/MaterialText_Text3D`、MaterialStroke→`...MaterialText_Text3D_Stroke`）。
  - **DefaultHardwareCursor** → `components.ndfbin #606 TMouseCursorAnimation`（top；AnimationCycleTime=1.0；TextureList→#607 TResourceDescriptorTextureAnimation：UsefulnessMask=4210688、FileNameList=[`GameData:/Assets/2D/Cursors/CurseurDefault.png`]；HotSpot (1,1)）。

### 2.3 CursorList 的 12 个槽（并修正旧 TUICursorDefinition 档）

`CursorList` = MapList<UInt32,TUICursorDefinition>，键 0–11 对应 `TUICursorDefinition #115049–#115060`（id = 115049+key；每值入度 1；12 个对象都无名字、非 top）。每个 TUICursorDefinition 的 `HardwareMouseCursorAnimation` raw 值序列为 `[#113826(ObjectRef), 283,284,284,285,286,287,288,288,289,290,291]`。按 E-001，后 11 个也是 IMPR：

| key | TUICursorDefinition | HardwareMouseCursorAnimation | 相对文字位置 | 修正后的动画（IMPR→components.ndfbin） |
|---:|---:|---|---|---|
| 0 | #115049 | ObjectReference → #113826 | — | blank / Curseur_Blank_01.tga（everything #113826） |
| 1 | #115050 | IMPR[283] | (0.9,0.9) | default / components #606 / CurseurDefault.png |
| 2 | #115051 | IMPR[284] | (0.5,1.5) | PointerSelectionGreen / components #610 / PointerSelectionGreen.png |
| 3 | #115052 | IMPR[284] | (0.5,1.5) | PointerSelectionGreen / components #610（同键2） |
| 4 | #115053 | IMPR[285] | (0.5,1.5) | PointerSelectionRed / components #618 / PointerSelectionRed.png |
| 5 | #115054 | IMPR[286] | (0.5,1.5) | PointerSelectionYellow / components #616 / PointerSelectionYellow.png |
| 6 | #115055 | IMPR[287] | (0.5,1.5) | PointerSelectionWhite / components #612 / PointerSelectionWhite.png |
| 7 | #115056 | IMPR[288] | (0.5,1.5) | OrderCursorGreen / components #622 / OrderCursorGreen.png |
| 8 | #115057 | IMPR[288] | (0.5,1.5) | OrderCursorGreen / components #622（同键7） |
| 9 | #115058 | IMPR[289] | (0.5,1.5) | OrderCursorRed / components #620 / OrderCursorRed.png |
| 10 | #115059 | IMPR[290] | (0.5,1.5) | OrderCursorYellow / components #624 / OrderCursorYellow.png |
| 11 | #115060 | IMPR[291] | (0.5,1.5) | OrderCursorWhite / components #626 / OrderCursorWhite.png |

→ 键语义（按 import 目标文件名；**触发条件未测**）：**0=blank、1=default、2/3=PointerSelectionGreen、4=PointerSelectionRed、5=PointerSelectionYellow、6=PointerSelectionWhite、7/8=OrderCursorGreen、9=OrderCursorRed、10=OrderCursorYellow、11=OrderCursorWhite**。旧 TUICursorDefinition 深档写的 `TRAN[284] FX_Feedback_Construct_Call`、`TRAN[288] Zoom2`、`TRAN[291] ScriptZoneManagerProxy` 等全部是误读；这些 slot 从来不是 FX/缩放名。

其中 9 个 components TMouseCursorAnimation（#606/#610/#618/#616/#612/#622/#620/#624/#626）都是 top=True、AnimationCycleTime=1.0；TextureList 指向对应 TResourceDescriptorTextureAnimation（UsefulnessMask=4210688）。文件名依次为 `CurseurDefault.png`、`PointerSelectionGreen.png`、`PointerSelectionRed.png`、`PointerSelectionYellow.png`、`PointerSelectionWhite.png`、`OrderCursorGreen.png`、`OrderCursorRed.png`、`OrderCursorYellow.png`、`OrderCursorWhite.png`，全部在 `GameData:/Assets/2D/Cursors/`。

### 2.4 WeaponCursorList 的 8 个槽

`WeaponCursorList` = MapList<UInt32,TUIWeaponCursorDefinition>，键 1–8 → #115061–#115068（每值入度 1）。每槽只有 `SoftwareMouseCursorAnimation`（→TMouseCursorAnimationSoftware）与 `OverrideRelativeTextPlacement`（键1–7=(0.5,1.1)，键8=(0.5,0.95)）。键 1–7 的名称与 `TAmmunition.WeaponCursorType` 的 1–7 分布吻合（推断）；键8 没有 WeaponCursorType=8 的数据对应。

| key | TUIWeaponCursorDefinition | SoftwareMouseCursorAnimation | TUIResourceTexture | 贴图（TacticalCursors/） |
|---:|---:|---:|---:|---|
| 1 | #115061 | #115073 | #115081 | UnguidedMissile.png |
| 2 | #115062 | #115074 | #115082 | GroundMissile.png |
| 3 | #115063 | #115075 | #115083 | AirMissile.png |
| 4 | #115064 | #115076 | #115084 | Canon.png |
| 5 | #115065 | #115077 | #115085 | FastCanon.png |
| 6 | #115066 | #115078 | #115086 | MG.png |
| 7 | #115067 | #115079 | #115087 | artillery.png |
| 8 | #115068 | #115080 | #115088 | SuppressFire.png |

8 张图均 146×146、A8R8G8B8_LIN、1 mip、UsefulnessMask=4210688；路径前缀 `GameData:/Assets/2D/Interface/Common/TacticalCursors/`。这 8 条链（TUIWeaponCursorDefinition→Software→TUIResourceTexture）互不共享。

### 2.5 颜色 / 文字样式 / 其它标量

| 字段 | 值 | 对应 TTextStyle（对照） |
|---|---|---|
| `CursorColor_Default` | (255,255,117,255) #FFFF75FF 浅黄 | #115070 ColorUp/Bottom 同色（WithinRange、Bonus） |
| `CursorColor_Inefficient` | (0,0,255,255) #0000FFFF 蓝 | **没有** TextStyle_Inefficient |
| `CursorColor_OutOfRange` | (0,0,255,255) 蓝 | #115071 同色（OutOfRange、Unseen、Invalid） |
| `CursorColor_Unseen` | (0,0,255,255) 蓝 | #115071 同色 |
| `CursorColor_Blocked` | (0,0,255,255) 蓝 | #115072（Blocked）无任何颜色字段 |
| `CursorColor_Invalid` | (128,128,128,255) #808080FF 灰 | #115071（蓝）——**不一致** |
| `OrderValidationFadeFromColor` | (255,255,255,255) 白 | — |

| TTextStyle | 被哪些 TextStyle_* 槽使用 | 字段值 |
|---|---|---|
| #115070 | `TextStyle_WithinRange`、`TextStyle_Bonus`（2 边） | FontSize=24、ColorUp=ColorBottom=(255,255,117,255)、ColorStroke=(0,0,0,255)、AllowSmallFont=True（无 Stroke） |
| #115071 | `TextStyle_OutOfRange`、`TextStyle_Unseen`、`TextStyle_Invalid`（3 边） | FontSize=24、ColorUp=ColorBottom=(0,0,255,255)、ColorStroke=(0,0,0,255)、AllowSmallFont=True（无 Stroke） |
| #115072 | `TextStyle_Blocked`（1 边） | FontSize=24、AllowSmallFont=True；无 ColorUp/ColorBottom/ColorStroke/Stroke（缺省色未知） |

- `ParagraphStyle` → `TParagraphStyle #115069`（top=False，入度 1）：Alignment=1、VerticalAlignment=2；6 个状态文字共用。
- 标量：`BlinkInterval=0.5`；`PrecisionIndicatorWithinRange='+++++'`、`OutOfRange='-----'`；`OrderValidationDuration=1.0`、`OrderValidationFadeDuration=1.0`；`BonusDisplayWaitDuration=0.5`、`BonusDisplayWriteDuration=2.0`。

### 2.6 入边 / 出边 / 共享 / 闭包

| 项目 | 结果 |
|---|---|
| 入边总数 | **1**：`TUIWargame2TacticalShootingFeedbacksResource #115040.CursorResource` |
| 出边（对象引用） | 8 个字段 28 条 → 25 个不同目标：12 TUICursorDefinition、8 TUIWeaponCursorDefinition、1 TMouseCursorAnimation #113826、1 TParagraphStyle #115069、3 TTextStyle #115070/#115071/#115072 |
| 出边（import） | 5 条（Camera/UILayer/TextureDrawer/TypeFace/DefaultHardwareCursor） |
| 反向闭包（含自身） | **5**：115047 ← 115040 ← {115034,115035} ← 115030 |
| 正向闭包（含自身） | **43**：12 TUICursorDefinition、8 TUIWeaponCursorDefinition、8 TMouseCursorAnimationSoftware、8 TUIResourceTexture、3 TTextStyle、1 TMouseCursorAnimation、1 TResourceDescriptorTextureAnimation、1 TParagraphStyle、1 本类 |
| 正向闭包 top | 1 TMouseCursorAnimation #113826 + 8 TUIResourceTexture #115081–#115088（9 个） |
| T-34_85M #19914 闭包 | 295 对象；与 #115047 前向闭包交集 **0**；#115047 不在 T-34 闭包 |
| 共享对象 | #115040 入度2（选择/生产 manager）；#113826 入度2（BlankHardwareCursor + CursorList{0}）；#115070 入度2；#115071 入度3；#115072 入度1 |
| 共享 import slot | 3（114 处/24 类）、282（1）、283（2：本类+ #115050）、193（5：本类+4 debug）、194（5：本类+4 debug） |
| 正向闭包内 top | #113826 与 8 个 TUIResourceTexture #115081–#115088 |

## 3. 29 个声明属性逐条

`key_fields` 的 JSON 版本是同内容的机器可读格式（含 group/prop_id/exe_offset/confidence）。下面按 NDF 声明顺序逐条列；每条开头括号内是分组标签。

**`Camera`**（A · 渲染环境 import；TransTableReference（IMPR raw 3）；prop_id 1702；runtime +0x0C）

含义：主 3D 相机 import。旧工具显示 `TRAN[3] DefaultWorld` 是 E-001 误读；正确 IMPR[3]=`$/M3D/Scene/CameraPrincipale` → scene.ndfbin `TCameraWithMover #1`（EXPR 同名；InitialDataRecord→#2 TCameraDataRecordRTTI：Fov=0.785398、FrontClipping=1000、Position z=200000）。全库 114 个 Camera 字段（24 个类）都引用同一个 slot 3，本类只是其一。推测供准星渲染/拾取在 3D 主相机下投影或取景；未定位读取代码。

典型：1/1：raw slot 3 → `$/M3D/Scene/CameraPrincipale` → scene.ndfbin #1 TCameraWithMover（top=True，3 个属性） 改法：必须按 import 处理：只读显示其解析路径；写回要改 ReferenceTree/import 表并保留 raw slot，不能把 3 当 TRAN 下标。不要为改颜色/文字动它。换相机须确认目标路径存在于对应 ndfbin；同一 slot 3 被 24 类共用，改导入表会连带很多系统。

**`UILayer`**（A · 渲染环境 import；TransTableReference（IMPR raw 282）；prop_id 1703；runtime +0x10）

含义：战斗内 2D UI 图层 import。旧显示 `TRAN[282] IntrinsicOperatorOr` 是误读；IMPR[282]=`$/UserInterface/UILayer_2DInterface_InGame` → userinterface.ndfbin #9 `TUILayer`（EXPR 同名；_ShortDatabaseName=`UILayer_2DInterface_InGame`；UserInputLayer import → `$/M3D/Input/UserInputLayerHandler/InputLayer_2DInterface_InGame`；Scene import → `$/M3D/Scene/Scene_2D_Interface` = scene #776 TSceneInterface2D，PreserveRatioForViewPort2D=True；RenderLayersManager→#3 TUIRenderLayersManager）。全 everything 只有本字段用 slot 282。推测准星/状态文字/贴图被提交到该 2D UI 层绘制。

典型：1/1：raw slot 282 → `$/UserInterface/UILayer_2DInterface_InGame` → userinterface.ndfbin #9 TUILayer（top=True，4 个属性） 改法：不要写 282 为 TRAN 下标。换 UI 层必须保证路径存在且带对应 RenderLayersManager/2D 场景；写 import 要同步 IMPR。颜色/排版调整不需要动它。

**`BlankHardwareCursor`**（B · 硬件光标；ObjectReference；prop_id 1704；runtime +0x14）

含义：空白（隐藏）硬件光标动画的对象引用。→ everything.ndfbin `TMouseCursorAnimation #113826`（top=True，EXPR `$/GFX/Everything/Curseur_Blank`）：AnimationCycleTime=1.0、HotSpotX=1、HotSpotY=1、IgnoreContent=True、TextureList→TResourceDescriptorTextureAnimation #113827（UsefulnessMask=4210688；FileNameList=[GameData:/Assets/2D/Curseur/Curseur_Blank_01.tga]）。同一个 #113826 又是 CursorList{0}（#115049.HardwareMouseCursorAnimation）的目标，所以全库入度=2。用途应为把系统/硬件光标隐藏为空白。

典型：1/1：→ TMouseCursorAnimation #113826（Curseur_Blank_01.tga，1 帧，cycle 1.0，HotSpot (1,1)，IgnoreContent=True） 改法：改 #113826 的 HotSpot/纹理/AnimationCycleTime/IgnoreContent 会同时影响 CursorList{0}；先 clone #113826 与纹理动画 #113827，再把两个引用槽都指向克隆。只换本字段可指向另一个现成 TMouseCursorAnimation 做实验（未测）。

**`DefaultHardwareCursor`**（B · 硬件光标；TransTableReference（IMPR raw 283）；prop_id 1705；runtime +0x18）

含义：默认/普通硬件光标 import（不是对象引用）。旧显示 `TRAN[283] FX_FeedbackSS_Degats_OffScreen_Call` 是 E-001 误读；IMPR[283]=`$/UI/Components/MouseCursorAnimationDefault` → components.ndfbin #606 `TMouseCursorAnimation`（top=True，EXPR 同名）：AnimationCycleTime=1.0、HotSpotX=1、HotSpotY=1、TextureList→#607 TResourceDescriptorTextureAnimation（UsefulnessMask=4210688；FileNameList=[GameData:/Assets/2D/Cursors/CurseurDefault.png]）。同一 slot 283 也用于 TUICursorDefinition #115050（CursorList{1}）的 HardwareMouseCursorAnimation。推测为不瞄准时的默认鼠标指针。

典型：1/1：raw slot 283 → `$/UI/Components/MouseCursorAnimationDefault` → components.ndfbin #606（CurseurDefault.png，cycle 1.0，HotSpot (1,1)）；同一 slot 也被 #115050 使用（全库 slot 283 共 2 次） 改法：写回只能改 import slot/ReferenceTree（或换一个存在的导出路径），不能按旧 TRAN 名写。只读展示应显示路径与 components #606。想改默认指针外观：改 components 的 #606/#607 会同时影响 key1，先 clone 两者或改用 CursorList{1} 的克隆。

**`TextureDrawer`**（A · 渲染环境 import；TransTableReference（IMPR raw 193）；prop_id 1706；runtime +0x1C）

含义：2D 贴图绘制器 import。旧显示 `TRAN[193] Fx_Deplacement_Boat_Center` 是误读；IMPR[193]=`$/UserInterface/UITextureDrawer_ColorMultiply` → userinterface.ndfbin #21 `TUITextureDrawer`（top，EXPR 同名；ShaderDescriptor → `$/M3D/Shader/MaterialInterface2D_Blend`）。名字说明它以 ColorMultiply 方式画 2D 贴图；与 CursorColor_* 的颜色乘绘用途相符（推测）。全 everything 里 slot 193 共 5 次：本类 + 4 个 TDebugLabelDescriptor.TextureDrawer（#113480/#113486/#113496/#113500）。

典型：1/1：raw slot 193 → `$/UserInterface/UITextureDrawer_ColorMultiply` → userinterface.ndfbin #21 TUITextureDrawer；全库同 slot 另 4 个调试标签共用 改法：不要改 raw 当 TRAN；要换绘制模式需改 import path/ReferenceTree，并会连带 4 个 debug 标签。调色优先改 CursorColor_*，不要先动这个共享 drawer。

**`CursorList`**（B · 硬件光标；MapList<UInt32,TUICursorDefinition>；prop_id 1707；runtime +0x20）

含义：12 槽硬件光标定义表：键 0–11 一一对应 TUICursorDefinition #115049–#115060（每值入度 1）。每个 TUICursorDefinition 再通过自己的 HardwareMouseCursorAnimation（混合 ObjectReference / IMPR）指到动画。按 E-001 解析 slot 283–291 后映射为：0=blank、1=default、2/3=PointerSelectionGreen、4=PointerSelectionRed、5=PointerSelectionYellow、6=PointerSelectionWhite、7/8=OrderCursorGreen、9=OrderCursorRed、10=OrderCursorYellow、11=OrderCursorWhite（旧 TUICursorDefinition 深档的 TRAN 名作废）。相对文字位置：key1=(0.9,0.9)，key2–11=(0.5,1.5)，key0 缺省。哪个游戏状态触发哪个 key 仍无代码/实测证据。

典型：MapList[12]：0→#115049，1→#115050，2→#115051，3→#115052，4→#115053，5→#115054，6→#115055，7→#115056，8→#115057，9→#115058，10→#115059，11→#115060。逐槽动画：0→#113826；1→IMPR283→components #606；2/3→IMPR284→#610；4→IMPR285→#618；5→IMPR286→#616；6→IMPR287→#612；7/8→IMPR288→#622；9→IMPR289→#620；10→IMPR290→#624；11→IMPR291→#626。 改法：不要增删/重排键。改一个槽：clone TUICursorDefinition→D，把 #115047.CursorList{key} 的 value 改指 D（原对象保留），再改 D。keys1–11 的 HardwareMouseCursorAnimation 是 import 而非 TRAN 名；要把它换成直接 ObjectReference→现成 TMouseCursorAnimation 属于未测实验（旧 T-UICURSOR-01 思路仍可，但须按本档修正说明）。改 slot 283 会同时影响 DefaultHardwareCursor 和 key1。

**`WeaponCursorList`**（C · 软件武器光标；MapList<UInt32,TUIWeaponCursorDefinition>；prop_id 1708；runtime +0x28）

含义：8 槽软件武器光标表：键 1–8 → TUIWeaponCursorDefinition #115061–#115068。每槽仅 SoftwareMouseCursorAnimation→TMouseCursorAnimationSoftware（#115073–#115080，各自唯一）和 OverrideRelativeTextPlacement（键1–7=(0.5,1.1)，键8=(0.5,0.95)）。按贴图文件名及 TAmmunition.WeaponCursorType（1–7 有值）推断：1=UnguidedMissile、2=GroundMissile、3=AirMissile、4=Canon、5=FastCanon、6=MG、7=artillery；8=SuppressFire（没有弹药 WeaponCursorType=8 的实证）。它是游戏自绘的武器准星，不是硬件鼠标箭头；与 CursorList 是两套独立键域。

典型：MapList[8]，键1–8→#115061–#115068；软件动画 #115073–#115080；TUIResourceTexture #115081–#115088，路径 GameData:/Assets/2D/Interface/Common/TacticalCursors/{UnguidedMissile,GroundMissile,AirMissile,Canon,FastCanon,MG,artillery,SuppressFire}.png（146×146，UsefulnessMask=4210688） 改法：改武器类型准星（如 T-34 主炮 Canon 槽=键4）：clone TUIWeaponCursorDefinition→D、clone 目标 TMouseCursorAnimationSoftware→A（必要时再 clone 其 TUIResourceTexture 改 FileName），D.SoftwareMouseCursorAnimation→A；再把 #115047.WeaponCursorList{n}→D。或改该弹种 TAmmunition.WeaponCursorType（注意 clone 弹药，否则影响所有用这弹的单位）。不要与 CursorList 的 0–11 键混。

**`CursorColor_Default`**（D · 光标状态颜色；Color32；prop_id 1709；runtime +0x30）

含义：光标状态颜色（Color32，按 RGBA 字节读）：Default。值 (255,255,117,255)（#FFFF75FF 浅黄），与 #115070 TTextStyle 的 ColorUp/ColorBottom 相同。可能用于准星主体/瞄准状态文字；配合名为 ColorMultiply 的 TextureDrawer 也像是乘色。到底作用于软件武器光标、硬件光标还是文字未定位。

典型：(255,255,117,255)，1/1 改法：直接改 Color32；建议 clone #115047→C 后改 C 并重接链（见 §5），不要原地改共享单例。做状态对照实验用 T-SHOOTINGCURSOR-01，一次把 6 个颜色改成互不相同最易辨识。

**`CursorColor_Inefficient`**（D · 光标状态颜色；Color32；prop_id 1710；runtime +0x34）

含义：光标状态颜色：Inefficient（低效）。值 (0,0,255,255)（#0000FFFF 纯蓝）。可能对应目标低效（如穿深受限、伤害效率差）的瞄准状态。注意没有 TextStyle_Inefficient，低效时文字样式会落到哪里未知。

典型：(0,0,255,255)，1/1 改法：同上；改色后用能造成低效命中的武器/目标触发观看。与 OutOfRange/Unseen/Blocked 当前都同为一个蓝，若想区分可把这 4 个分别改成不同色。

**`CursorColor_OutOfRange`**（D · 光标状态颜色；Color32；prop_id 1711；runtime +0x38）

含义：光标状态颜色：OutOfRange（超射程）。值 (0,0,255,255) 蓝，与 TTextStyle_OutOfRange #115071 的蓝一致。可能用于超射程时的准星/文字颜色。

典型：(0,0,255,255)，1/1（与 #115071 的 ColorUp/ColorBottom 同） 改法：同上；可先改这一个验证超射程状态（T-SHOOTINGCURSOR-01）。

**`CursorColor_Unseen`**（D · 光标状态颜色；Color32；prop_id 1712；runtime +0x3C）

含义：光标状态颜色：Unseen（看不见/未侦察/无 LOS）。值 (0,0,255,255) 蓝，与 TTextStyle_Unseen #115071 一致。

典型：(0,0,255,255)，1/1 改法：同上。Community 的屏幕准星/LOS 讨论只能说明游戏确用蓝色表示可见但不可射/不可见等状态，不能直接证明本字段。

**`CursorColor_Blocked`**（D · 光标状态颜色；Color32；prop_id 1713；runtime +0x40）

含义：光标状态颜色：Blocked（被阻挡，可能指视线被地形/障碍阻挡）。值 (0,0,255,255) 蓝。对应的 TTextStyle_Blocked #115072 只有 FontSize=24、AllowSmallFont=True，没有任何颜色字段，故文字颜色若需要可能从本字段或默认来（未证）。

典型：(0,0,255,255)，1/1 改法：同上；可与 T-SHOOTINGCURSOR-02 一起确认 #115072 缺省时是否采用 CursorColor_Blocked。

**`CursorColor_Invalid`**（D · 光标状态颜色；Color32；prop_id 1714；runtime +0x44）

含义：光标状态颜色：Invalid（无效，如无可用武器或不合法目标）。值 (128,128,128,255)（#808080FF 灰）。注意：TextStyle_Invalid 指向 #115071（蓝），两者颜色不一致——它们不是同一色值表，是否联动未知。

典型：(128,128,128,255)，1/1 改法：同上；这个灰与其余 TextStyle 的蓝不同，测试时不要预设状态颜色会与文字一致。

**`ParagraphStyle`**（E · 准星文字样式；ObjectReference；prop_id 1715；runtime +0x4C）

含义：6 个准星状态文字共用的段落样式对象引用 → everything.ndfbin `TParagraphStyle #115069`（top=False，入度 1）：Alignment=1、VerticalAlignment=2（仅这 2 个 NDF 可见字段；EXE 另声明了 5 个 NDF 不导出的字段）。全类只有这 1 个 ParagraphStyle 槽，所以 6 个 TextStyle_* 状态共用同一对齐。

典型：1/1 → TParagraphStyle #115069（Alignment=1，VerticalAlignment=2） 改法：入度 1，可直接改 #115069 的 Alignment/VerticalAlignment；但会同时影响 6 个状态。NDF 层没有按状态分别指定 ParagraphStyle 的槽（TTextStyle 没有该引用字段），若要按状态分对齐只能改共享对象或改渲染代码，不能靠本类的六个 TextStyle_* 槽实现。

**`TypeFace`**（A · 渲染环境 import；TransTableReference（IMPR raw 194）；prop_id 1716；runtime +0x48）

含义：准星文字字体 import。旧显示 `TRAN[194] ToVector` 是误读；IMPR[194]=`$/M3D/Typefaces/Typeface3D_Default` → typefaces.ndfbin #20 `TTypefaceProxy`（EXPR 同名；DefaultTypeface→#1 TFreeType3DSimulatedTypeface；#1 的 Material→`$/M3D/Shader/MaterialText_Text3D`、MaterialStroke→`$/M3D/Shader/MaterialText_Text3D_Stroke`、GlyphSlotsHandler→#2 等）。全 everything 里 slot 194 共 5 次：本类 + 4 个 TDebugLabelDescriptor.Typeface。

典型：1/1：raw slot 194 → `$/M3D/Typefaces/Typeface3D_Default` → typefaces.ndfbin #20 TTypefaceProxy → #1 TFreeType3DSimulatedTypeface 改法：写回要改 import/ReferenceTree；不要按旧 TRAN 写。改字体族应换另一条 `$/M3D/Typefaces/...` 导出路径（需确认存在），会连带 4 个 debug 标签（同 slot）。

**`TextStyle_WithinRange`**（E · 准星文字样式；ObjectReference；prop_id 1717；runtime +0x54）

含义：射程内/有效状态的文字样式 → `TTextStyle #115070`（top=False，入度 2，另一个用户是 TextStyle_Bonus）：FontSize=24、ColorUp=ColorBottom=(255,255,117,255) 浅黄、ColorStroke=(0,0,0,255)、AllowSmallFont=True（无 Stroke 字段）。

典型：1/1 → #115070（24 号黄字黑描边；与 Bonus 共享） 改法：要只改这一状态：clone #115070→S，改 S，把 C.TextStyle_WithinRange 指向 S；不要原地改 #115070（同影响 Bonus）。

**`TextStyle_Bonus`**（E · 准星文字样式；ObjectReference；prop_id 1718；runtime +0x50）

含义：加成（Bonus）状态的文字样式 → 与 TextStyle_WithinRange 同一个 `TTextStyle #115070`。因为共享同一对象，NDF 下无法单独给 Bonus 换颜色，除非 clone。

典型：1/1 → #115070（共享） 改法：同上：clone #115070 后再只重指 Bonus。推测 Bonus 与 WithinRange 共用黄字是为了“好目标/有加成”同色。

**`TextStyle_OutOfRange`**（E · 准星文字样式；ObjectReference；prop_id 1719；runtime +0x58）

含义：超射程状态的文字样式 → `TTextStyle #115071`（top=False，入度 3，另两个用户 TextStyle_Unseen、TextStyle_Invalid）：FontSize=24、ColorUp=ColorBottom=(0,0,255,255) 蓝、ColorStroke=(0,0,0,255)、AllowSmallFont=True（无 Stroke）。

典型：1/1 → #115071（24 号蓝字黑描边；与 Unseen、Invalid 共享） 改法：要单独改 OutOfRange：clone #115071→S，改 S，再把 C.TextStyle_OutOfRange 指向 S。

**`TextStyle_Unseen`**（E · 准星文字样式；ObjectReference；prop_id 1720；runtime +0x5C）

含义：未侦察/看不见状态的文字样式 → 与 OutOfRange 共用 `TTextStyle #115071`（蓝）。

典型：1/1 → #115071（共享） 改法：同上：clone 共享样式后再单独重指。

**`TextStyle_Blocked`**（E · 准星文字样式；ObjectReference；prop_id 1721；runtime +0x60）

含义：受阻状态的文字样式 → `TTextStyle #115072`（top=False，入度 1）：只有 FontSize=24、AllowSmallFont=True；没有 ColorUp/ColorBottom/ColorStroke/Stroke。它是否回落到 CursorColor_Blocked 的蓝、采用引擎默认色还是透明，未知（旧 TTextStyle 深档也把这一条列为 open question）。

典型：1/1 → #115072（24 号、AllowSmallFont=True，无显式颜色/描边） 改法：要试验：clone #115072→S，给 S 加 ColorUp/ColorBottom=(0,255,0,255)、ColorStroke=(0,0,0,255)、Stroke=True，把 C.TextStyle_Blocked→S。不要直接往原对象加属性（未测是否严格 schema 拒绝——写入器只允许声明过的属性，而这些属性都在 TTextStyle 声明中，克隆后加应可）。

**`TextStyle_Invalid`**（E · 准星文字样式；ObjectReference；prop_id 1722；runtime +0x64）

含义：无效状态的文字样式 → 与 OutOfRange/Unseen 共用 `TTextStyle #115071`（蓝）。注意 CursorColor_Invalid 是灰色 (128,128,128)，两者颜色不一致。

典型：1/1 → #115071（共享） 改法：要单独改 Invalid：clone #115071 并重指本槽（同时若想与灰色 CursorColor_Invalid 对齐可改 clone 的颜色为灰）。

**`BlinkInterval`**（F · 节奏 / 精度 / 反馈参数；Float32；prop_id 1723；runtime +0x68）

含义：闪烁间隔。唯一值 0.5。按名直译；究竟是准星、文字、精度指示还是某状态颜色在闪、0.5 的单位（秒/其它）、是周期还是间隔，均未实测。

典型：0.5（1/1） 改法：直接改 float（如 2.0 慢闪、0.1 快闪）并用 T-SHOOTINGCURSOR-03 录屏；不要与 OrderValidationDuration 等其它时长混用。

**`PrecisionIndicatorWithinRange`**（F · 节奏 / 精度 / 反馈参数；WideString；prop_id 1724；runtime +0x6C）

含义：射程内的精度指示字符串，WideString 内联值“+++++”（5 个 U+002B）。按名直译“射程内的精度指示”；可能显示在准星旁用作命中/精度等级标识。是否真的由本字段画出、位置、字号、是否只读显示都未定位。社区只间接提到游戏里用 + 号串标精度/射程，不能证明与本字段同一 UI。

典型："+++++"（5 个 +，1/1） 改法：改 WideString（如“WWWWW”）做显形测试（T-SHOOTINGCURSOR-03）；不要在字符串里加引号/换行。若想改变长度需另测是否有布局限制。

**`PrecisionIndicatorOutOfRange`**（F · 节奏 / 精度 / 反馈参数；WideString；prop_id 1725；runtime +0x70）

含义：射程外的精度指示字符串，WideString 内联值“-----”（5 个 U+002D）。与 WithinRange 成对，可能是同一精度指示的“射程外”文本。

典型："-----"（5 个 -，1/1） 改法：同上一并改；分别制造射程内/射程外状态看哪个字符串出现。

**`OrderValidationDuration`**（F · 节奏 / 精度 / 反馈参数；Float32；prop_id 1726；runtime +0x74）

含义：订单/指令校验时长。唯一值 1.0。按名直译；到底对应下单确认的准星/标记/文字反馈，持续几秒，还是命令合法性提示，未实测。

典型：1.0（1/1） 改法：可改成明显值（如 5.0、0.2）配合 T-SHOOTINGCURSOR-04 录屏比较；单位与作用对象先测再下结论。

**`OrderValidationFadeDuration`**（F · 节奏 / 精度 / 反馈参数；Float32；prop_id 1727；runtime +0x78）

含义：订单校验淡出时长。唯一值 1.0。与 OrderValidationDuration 成对；是同一淡出过程总长还是其中渐变阶段未测。

典型：1.0（1/1） 改法：同上；同时改 Duration/FadeDuration 做对照。

**`OrderValidationFadeFromColor`**（F · 节奏 / 精度 / 反馈参数；Color32；prop_id 1728；runtime +0x7C）

含义：订单校验淡出的起始颜色，Color32 RGBA=(255,255,255,255) 纯白。可能是下单确认反馈从白色淡出到透明/其它色的起点；未测。

典型：(255,255,255,255)，1/1 改法：改 (255,0,255,255) 洋红看是否出现对应颜色的淡出（T-SHOOTINGCURSOR-04）；不要动别的颜色字段混在一起。

**`BonusDisplayWaitDuration`**（F · 节奏 / 精度 / 反馈参数；Float32；prop_id 1729；runtime +0x80）

含义：加成显示等待时长。唯一值 0.5。按名直译；可能与准星旁“bonus/加成”文字的出现延迟有关，但“bonus”的内容、触发条件、单位均未证。

典型：0.5（1/1） 改法：改成 3.0 与基线比较（T-SHOOTINGCURSOR-05）；先找到会显示加成提示的场景。

**`BonusDisplayWriteDuration`**（F · 节奏 / 精度 / 反馈参数；Float32；prop_id 1730；runtime +0x84）

含义：加成显示“写入”时长。唯一值 2.0。按名直译；可能是加成文字的逐字写出/出现动画时长，也可能是显示总时长；未测。

典型：2.0（1/1） 改法：改成 6.0/0.2 比较；与 WaitDuration 分别只改一个，以确定各自起止点。

## 4. EXE 证据（字段布局 / 注册 / 构造 / RTTI）

- **名称块**：`data/orig/WarGame3.exe.orig` 文件偏移 **0x161D764**（VA 0x1A1E364）起是 `TUITacticalShootingCursorResource`；紧随其后的字段名字符串直到 0x161D990。块内只列了 **24 个**字段名（`BlankHardwareCursor / DefaultHardwareCursor / CursorList / WeaponCursorList / 6×CursorColor_* / 6×TextStyle_* / BlinkInterval / PrecisionIndicator* / OrderValidation* / BonusDisplay*`）；另外 5 个通用名（Camera、UILayer、TextureDrawer、ParagraphStyle、TypeFace）作为共享字符串在别处（如 0x198FE78=`TextureDrawer`、0x19903E8=`ParagraphStyle`、0x19B7054=`TypeFace`）。
- **类注册**：类名 `push 0x1A1E364` 的 xref 仅在 **0x1303AF6**；静态 class 描述符全局 **[0x205F928]**；工厂 **0x1304970** 分配 **0x88** 字节并调 **ctor 0x13023D0**（vtable **0x1A1E240**，ctor 清 +0xC..+0x84）。
- **字段注册**：函数 **0x1306010** 起用 `push 偏移; push 0; push 名字; call 类型构造器` 逐个注册。27 个字段的偏移直接由 push 证实；Camera/UILayer 未在该函数出现（它们用与别的类共享的通用名字符串），由 0xC/0x10 缺口 + NDF 顺序推定。
- **偏移对调**：NDF 顺序 ParagraphStyle(1715) → TypeFace(1716) 但运行期是 ParagraphStyle **0x4C**、TypeFace **0x48**；NDF 顺序 WithinRange(1717) → Bonus(1718) 但运行期 WithinRange **0x54**、Bonus **0x50**。
- **RTTI**（`archive/shelved/reverse_engineering/re_rtti.txt` L13677–13720）：CursorList 运行期类型 `TFastHashMap<UInt, refptr<const TUICursorDefinition>>`；WeaponCursorList 同理；UILayer 是 `TUILayer*`；TextureDrawer `TUITextureDrawer*`；TypeFace `TTypeface*`。L13704 是 `TUITacticalShootingCursorRenderer`。
- **未找到消费者**：`TUITacticalShootingCursorRenderer` 在整个 exe 只出现 1 次（文件偏移 0x1B9F944，RTTI 名单），没有字符串 xref；无法把 29 个字段的读取归到某段代码。运行时对象本身只有通用 vtable 方法。

## 5. 共享、改法与克隆边界

- **不要原地改 #115047**：`#115034`/`#115035` 的 `TacticalFeedbackResource` 都指向 `#115040`（同一 #115040），#115040 的 `CursorResource` 又只指向这一个 #115047。直接改它 → 选择侧与生产侧同时变。
- **最小隔离改法**：clone `#115040`→B → clone `#115047`→C → 改 C → B.`CursorResource`→C（B.`LoSResource` 保留 #113876）→ 只把想改的一侧 manager（`#115034.TacticalFeedbackResource` 或 `#115035.TacticalFeedbackResource`）→B。另一侧仍指向原 #115040。
- **只改颜色**也可以只 clone #115047 并把 #115040.CursorResource→C；但 #115040 是两侧共享的，所以这仍会同时影响两侧；要分侧必须 clone #115040 并改对应 manager。（T-CSFM-02 / T-CPFM-02 提供模板设置。）
- **子对象隔离**：
  - 改 #113826（Blank）会同时影响 BlankHardwareCursor 与 CursorList{0}：clone #113826→A、clone #113827→B，A.TextureList→B，改 A/B 再把两处引用指向 A。
  - 改 #115070/#115071 会同时影响多状态；clone 后只重指目标 `TextStyle_*` 槽（如 WithinRange 或 Bonus）。
  - 改 `ParagraphStyle` #115069 会影响 6 个状态（只有 1 个对象）；如果 NDF 层要单状态分开，做不到。
  - CursorList 值对象本身各入度 1，可逐个 clone；但其 `HardwareMouseCursorAnimation` 的 keys1–11 是共享 import slot 的索引，改 slot 会同时影响别的 key。
  - `DefaultHardwareCursor` 与 `CursorList{1}` 共 slot 283/#606：改任一目标对象会同时影响两处。
- **改 import 字段需谨慎**：全库 slot 共享（§2.2），错改 Camera slot3 会连带 114 个 Camera 字段/24 类；改 193/194 会连带 4 个 debug 标签；改 283 会连带 key1。只读展示可能用旧 TRAN 字符串，但写入不能用它。
- **不要**改 CursorList 键域 / 不测就删字段 / 把 #115047 当单位模块或从 T-34 链找。

## 6. 坑（另见 JSON pitfalls）

1. E-001：本类 5 个 `TransTableReference` 字段（Camera/UILayer/TextureDrawer/TypeFace/DefaultHardwareCursor）都是 IMPR import，不是 TRAN 下标。旧 `schema_reference`/`ndf_dictionary`/旧深档里的 `TRAN[3] DefaultWorld`、`TRAN[282] IntrinsicOperatorOr`、`TRAN[193] Fx_Deplacement_Boat_Center`、`TRAN[194] ToVector`、`TRAN[283] FX_FeedbackSS_Degats_OffScreen_Call` 全部作废。用 `n.trans[raw]` 会得出完全不相干的 FX/缩放名。
2. TUICursorDefinition（CursorList 的 12 个值）的 HardwareMouseCursorAnimation 的 11 个 slot 283–291 也是 IMPR，不是 TRAN 名；旧 TUICursorDefinition 深档与旧 T-UICURSOR-04/06 的“改 TRAN 名”方案都建立在误读上。正确对象：283 default / 284 PointerSelectionGreen / 285 Red / 286 Yellow / 287 White / 288 OrderCursorGreen / 289 OrderCursorRed / 290 OrderCursorYellow / 291 OrderCursorWhite。
3. 不要把这 5 个 import 当普通标量写：raw u32 是 IMPR slot 的索引；改值要维护 IMPR ReferenceTree（以及路径目标）。全 everything 只有 328 个 slot；同一 slot 被多个字段/类共享（Camera slot 3=114 处，193/194=5 处，283=2 处）。改错会全库乱掉。
4. 单位页找不到本类：T-34_85M #19914 前向闭包 295 对象与 #115047 闭包交集 0，没有 TUnite*/TModuleSelector 路径。它是 TWorldInterface 下的全局 UI 资源；对象编辑器入口是按 class/id 或 TWorldInterface→…→#115040→CursorResource。
5. #115040 被 TCurrentSelectionFeedbackManager #115034 与 TCurrentProductionFeedbackManager #115035 两个 manager 共用，二者 TacticalFeedbackResource 都指同一 #115040；#115047 又只被 #115040 引用。原地改 #115047（颜色/文字/时长）会同时影响选择侧与生产侧；要单侧改必须 clone #115040→B、clone #115047→C，B.CursorResource→C，再把对应 manager 的 TacticalFeedbackResource→B（T-CSFM-02/T-CPFM-02 思路）。
6. CursorList 是 `MapList<UInt32,TUICursorDefinition>` 键 0–11；WeaponCursorList 是 `MapList<UInt32,TUIWeaponCursorDefinition>` 键 1–8。两套表的键域/对象类型/下游完全不同，不能互相套、互换 key 或重排。
7. CursorColor_*（Default/Inefficient/OutOfRange/Unseen/Blocked/Invalid）与 TextStyle_*（WithinRange/Bonus/OutOfRange/Unseen/Blocked/Invalid）名字并不一一对应：没有 TextStyle_Inefficient，也没有 CursorColor_Bonus；CursorColor_Invalid 是灰 (128,128,128,255) 而 TextStyle_Invalid 指蓝 #115071。不要假定它们按状态成对、也不要假定 CursorColor 就是文字颜色（可能作用于硬件/软件光标或其它 UI）。
8. 文字样式共享：#115070 被 TextStyle_WithinRange+Bonus 共用；#115071 被 OutOfRange+Unseen+Invalid 共用；#115072 只给 Blocked 且没有任何颜色/描边字段（回落未知）。不 clone 就改会波及多个状态；NDF 下不能按状态单独改 #115070/#115071 的文字颜色。
9. #113826（TMouseCursorAnimation，Curseur_Blank_01.tga）同时是 #115047.BlankHardwareCursor 与 TUICursorDefinition #115049（CursorList{0}）的目标（入度 2）。改其 HotSpot/TextureList/AnimationCycleTime/IgnoreContent 会同时影响两处；先 clone #113826 与它的 TResourceDescriptorTextureAnimation #113827。
10. DefaultHardwareCursor 和 CursorList{1} 都指向同一个 import slot 283（components #606 TMouseCursorAnimation，CurseurDefault.png）。调它会同时影响两处；要分清是改 slot 的 import 路径还是改 components 的目标对象（两者都会连带）。
11. TTextStyle 的颜色/字号只在对象上；#115072（Blocked）只有 FontSize=24 与 AllowSmallFont=True，缺 ColorUp/ColorBottom/ColorStroke/Stroke——Blocked 文字的颜色可能由 CursorColor_Blocked=(0,0,255,255) 或引擎默认决定，未证。
12. 本类不是 top-level（top=False）、无 EXPR 名、无 ClassNameForDebug/_ShortDatabaseName；不能用 debug 名或导出名搜到。对象 id 115047 只是本构建的序号，别写死到代码里代替引用。
13. 29/29 字段全填（100%），没有缺省样例；缺失/置空行为未知，尤其 Camera/UILayer/TypeFace/ParagraphStyle 可能影响整段准星绘制，不是“没设置就回默认”。删字段前先做 T-SHOOTINGCURSOR-07 的隔离测试。
14. TUITacticalShootingCursorRenderer 只在 EXE 的 RTTI 名单里出现（整个 exe 1 次字符串、无 xref），没有定位到实际读取这 29 个字段的代码。不要仅凭类名断定运行时渲染链、也不要把字段语义当已实测（这些在 key_fields 中标注为猜测）。
15. 不要与相邻类混：TUIWargame2TacticalShootingFeedbacksResource #115040（上级资源，2 字段 CursorResource/LoSResource）、TUITacticalShootingLoSResource #113876（兄弟，8 字段）、TCurrentSelectionFeedbackManager #115034 / TCurrentProductionFeedbackManager #115035（上层管理器）、TFeedbackTextManager #115033（另一条浮字链，无引用边）、TUITacticalShootingCursorRenderer / TTacticalShootingFeedbacksResource（仅 EXE RTTI，无 NDF 对象）。
16. TUICursorDefinition 的 RelativeTextPlacement 与 TUIWeaponCursorDefinition.OverrideRelativeTextPlacement、TMouseCursorAnimationSoftware.RelativeTargetPointerPlacement 是三套不同字段，不要混用（本类只持有后两者的容器，不在本类上直接定义）。
17. 文字/颜色实际渲染是 E-001 修正后的 import：TypeFace 到 typefaces #20 TTypefaceProxy（DefaultTypeface→#1 TFreeType3DSimulatedTypeface），不是 TRAN 'ToVector'；Camera 是 scene #1 TCameraWithMover，不是 DefaultWorld。旧档里“TRAN[193]/[194] 被 TDebugLabelDescriptor 与本类共用”是事实，但共享的是 import slot/对象，不是 TRAN 名。

## 7. 实验规格（全部 not_run；子 Agent 不启动游戏）

与既有测试的关系：T-CSFM-02/T-CPFM-02 已给“clone #115047 改颜色/字符串”的模板；本档的 01–05 把它们展开为**状态→字段**的映射实验（颜色、文字样式、精度串/闪烁、OrderValidation、Bonus）。T-SHOOTINGCURSOR-06/08 取代旧 T-UICURSOR-04/06 的“改 TRAN 名”方案。

### T-SHOOTINGCURSOR-01 — `not_run`

**做什么**：解码 6 个 CursorColor_*。备份后 clone #115040→B、clone #115047→C；把 C 的 6 个颜色改成互不相同显眼色：Default=(255,0,0,255)、Inefficient=(0,255,0,255)、OutOfRange=(0,255,255,255)、Unseen=(255,255,0,255)、Blocked=(255,0,255,255)、Invalid=(255,255,255,255)；B.CursorResource→C，B.LoSResource 保留 #113876；只把 #115034.TacticalFeedbackResource→B（#115035 仍指原 #115040，做左右对照）。进战术战斗，用有多种武器的单位分别造成：正常可射、低效目标、超射程、无视线/未侦察、被遮挡/阻挡、无效目标；逐帧截图。

**结果/期望**：未执行。若某状态出现对应新色，即得到该 CursorColor_* 的语义与作用对象；若全不变，则或颜色不用于该场景、或运行期缓存了 #115047；若选择/生产两侧同时变，需重估共享边界或缓存。

### T-SHOOTINGCURSOR-02 — `not_run`

**做什么**：解码 6 个 TextStyle_* 与共享样式/缺省：clone #115047→C；clone #115070→A（ColorUp/ColorBottom 改洋红 (255,0,255,255)）、clone #115071→D（改青 (0,255,255,255)）；clone #115072→E，并给 E 加 ColorUp/ColorBottom=(0,255,0,255)、ColorStroke=(0,0,0,255)、Stroke=True（原只有 FontSize=24、AllowSmallFont=True）。把 C.TextStyle_WithinRange/Bonus→A；OutOfRange/Unseen/Invalid→D；Blocked→E。clone #115040→B，B.CursorResource→C；只把 #115034.TacticalFeedbackResource→B。逐状态截图看字色，尤其看 Blocked 的缺省是否变绿。

**结果/期望**：未执行。状态文字变色即验证对应槽/共享关系；Blocked 若变绿说明 #115072 的新增颜色生效，若保持原样则其缺省不是从 CursorColor_* 直接读。

### T-SHOOTINGCURSOR-03 — `not_run`

**做什么**：验证 BlinkInterval 与 PrecisionIndicator*：clone #115040→B、#115047→C；C.PrecisionIndicatorWithinRange='WWWWW'、C.PrecisionIndicatorOutOfRange='QQQQQ'、C.BlinkInterval=2.0（另一臂 0.05）；B.CursorResource→C；只改 #115034→B。进瞄准流程，对有效目标、超射程目标和无目标悬停分别截图/录屏，观察 + 号/减号串是否变为新串、显示在准星哪里、是否闪烁，以及 0.5→2.0 后周期的变化（推断单位）。保留原值基线。

**结果/期望**：未执行。若字符串被替换并可见，即确定字段用途/位置；若完全无变化，检查它们是否只在某些武器/控制器状态下使用。

### T-SHOOTINGCURSOR-04 — `not_run`

**做什么**：验证 OrderValidation*：clone #115040→B、#115047→C；C.OrderValidationDuration=5.0、OrderValidationFadeDuration=3.0、OrderValidationFadeFromColor=(255,0,255,255)；B.CursorResource→C；只改 #115034→B。进战斗依次下达移动/攻击/无效目标命令，60 fps 录屏看下单瞬间是否出现从白（或洋红）淡出的准星/标记，量持续与淡出时长；对照原 1.0/1.0/白。

**结果/期望**：未执行。可确定 OrderValidation 的视觉/触发与单位（秒或帧），以及 Duration 与 FadeDuration 的各自起止。

### T-SHOOTINGCURSOR-05 — `not_run`

**做什么**：验证 BonusDisplayWaitDuration / BonusDisplayWriteDuration：clone #115040→B、#115047→C；C.BonusDisplayWaitDuration=3.0、C.BonusDisplayWriteDuration=6.0；B.CursorResource→C；只改 #115034→B。在能触发目标“bonus/加成”的场景持续瞄准并录屏，测从瞄准到加成显示出现/消失/逐字写出的时间；对照基线 0.5/2.0。若找不到“加成”场景，据实记录无变化。

**结果/期望**：未执行。用于确定 BonusDisplay 的触发条件、Wait/Write 的起止与单位，以及是文字、数值还是进度条。

### T-SHOOTINGCURSOR-06 — `not_run`

**做什么**：验证 DefaultHardwareCursor 与 CursorList{1} 的关系/优先级（按 E-001 正确读法，替代旧 T-UICURSOR-04/06 的 TRAN 改法）：如写回工具能在保持 ReferenceTree 的前提下把 #115047.DefaultHardwareCursor raw import slot 由 283 改为其它现有 slot（如 284 PointerSelectionGreen 或 289 OrderCursorRed），做单臂；另一臂 clone #115050→D，把 D.HardwareMouseCursorAnimation 从 import 改成直接 ObjectReference→现成 TMouseCursorAnimation（如 #113828 Pointeur，32 帧），再把 CursorList{1}→D。进战术战斗观察普通指针、瞄准准星、选择/下单光标哪一处变化。

**结果/期望**：未执行。若改 DefaultHardwareCursor 影响非瞄准时的全局指针，它是默认回落；若只影响某状态，则与 key1 分工；同时验证混合字段写回方式。

### T-SHOOTINGCURSOR-07 — `not_run`

**做什么**：验证字段缺失/置空回落：每臂单独备份，clone #115047→C 并 clone #115040→B，B.CursorResource→C、只改 #115034→B；每臂删 C 的一个字段：A) ParagraphStyle；B) UILayer；C) Camera；D) TextStyle_Blocked；E) PrecisionIndicatorWithinRange；F) CursorColor_Invalid。启动战斗/瞄准/下单，记录加载报错、黑屏/无光标、缺省样式/颜色。先做 A/D/E 较安全，B/C 可能影响整段 UI。

**结果/期望**：未执行。29/29 全填→缺字段行为未知；可判定哪些是硬必填、哪些有默认（尤其 D 的 Blocked 缺省色）。

### T-SHOOTINGCURSOR-08 — `not_run`

**做什么**：验证 CursorList 的 import 语义与重复槽（修正旧 T-UICURSOR-03/04 的 TRAN 假设）：按修正映射，key2/3 同指 PointerSelectionGreen（slot 284），key7/8 同指 OrderCursorGreen（slot 288）。逐臂 clone TUICursorDefinition；把 clone 的 HardwareMouseCursorAnimation 改为直接 ObjectReference 指向不同现成动画（#113828 Pointeur / #113830 Select / #113832 capture 等）并把 #115047.CursorList{key}→clone；在战斗中触发选择目标（pointer selection）、下达命令（order cursor）等状态，一次只改 key 2、3、7、8 中的一个，看哪个状态出现新光标。

**结果/期望**：未执行。可确定各 key 与 UI 状态的对应；同一动画的两个 key 可能代表两个子状态（有效/无效或可射/不可射），看它们何时分别出现。

## 8. 未决问题

1. 运行时到底由哪段代码读取这 29 个字段？EXE 里 TUITacticalShootingCursorRenderer 只在 RTTI 名单出现（整 exe 仅 1 次字符串，无 xref）；没定位到读取 CursorColor_TextStyle 等的代码，也没法确认该 renderer 是否真的被实例化。是否存在无类名的函数直接按 +0x30/+0x54 等偏移访问，或本类其实部分字段已废弃？
2. 6 个 CursorColor_* 的准确状态语义与作用对象：是硬件光标染色、软件武器光标（TacticalCursors 的 146×146 贴图）染色、状态文字染色，还是准星旁指示条？Inefficient/OutOfRange/Unseen/Blocked 为什么同为 (0,0,255,255)？Invalid 是灰 (128,128,128) 而 TextStyle_Invalid 却是蓝 #115071，是有意区分还是历史遗留？
3. CursorColor_* 的 6 个名字（Default/Inefficient/OutOfRange/Unseen/Blocked/Invalid）与 TextStyle_* 的 6 个名字（WithinRange/Bonus/OutOfRange/Unseen/Blocked/Invalid）不是一一对应：没有 TextStyle_Inefficient，也没有 CursorColor_Bonus。它们是否两套独立状态机？是否隐式配对（例如 Default≈WithinRange、Inefficient≈Bonus）？
4. CursorList 的 key 触发条件：按 import 名字可知 0=blank、1=default、2/3=PointerSelectionGreen、4=PointerSelectionRed、5=PointerSelectionYellow、6=PointerSelectionWhite、7/8=OrderCursorGreen、9=OrderCursorRed、10=OrderCursorYellow、11=OrderCursorWhite；但什么情况下选 2 而不是 3、选 7 而不是 8？这些颜色是否就是单位选择/命令时的有效-无效-警告-普通状态？与 CursorColor_* 有何关系？
5. CursorList 与 WeaponCursorList 的优先级/组合：同时命中“武器类型槽（1–8）”和“硬件光标槽（0–11）”时是叠加（硬件光标 + 软件武器准星 + 文字）还是互相替换？状态不合法时（如无 LOS）还画不画武器软件准星？均未测。
6. “PointerSelection*”“OrderCursor*”这些硬件光标是只用于战术射击瞄准，还是复用于全局指针（选中单位、下达移动/攻击指令、放置增援）？若是后者，本资源可能是整个战斗 UI 的光标资源，而不仅“瞄准准星”。
7. OrderValidationDuration / OrderValidationFadeDuration / OrderValidationFadeFromColor 对应的具体事件和视觉：下单确认闪一下？无效订单提示？淡出从白到透明还是到其它色？数值单位是秒、帧还是归一化；为什么 Duration=FadeDuration=1.0？
8. BonusDisplayWaitDuration / BonusDisplayWriteDuration：什么算“bonus”（武器对目标有加成？命中率加成？视野/侦察加成？；“Bonus”字样只在 TextStyle_Bonus 出现）？Wait 与 Write 各管什么阶段？2.0 是秒、帧还是别的时间单位？
9. BlinkInterval 的闪烁对象、相位、单位：只有准星文字闪、还是 CursorColor 对应元素闪？0.5 是周期、间隔还是半周期？
10. PrecisionIndicatorWithinRange='+++++' / OutOfRange='-----' 的显示位置/含义：准星旁还是屏幕某处？是表示“精度评级”还是“射程内外”？是否还有无值/中性状态？为什么固定 5 个字符，会否随真实命中率动态计算而非直接显示本字符串？社区只泛称游戏用 + 号串标精度/射程（Steam “Unit Range?”），未证明对应本字段。
11. 5 个 import 字段对画面是否真的生效：Camera=主相机、UILayer=2D 界面层、TextureDrawer=ColorMultiply、TypeFace=3D 默认字体；替换后准星会否消失/错位/换字体？是否只是历史冗余（比如准星其实绘制在另一条全局 UI 路径上）？
12. DefaultHardwareCursor 与 CursorList{1} 都解析到同一个 components #606 TMouseCursorAnimation（CurseurDefault.png）：为何保留两处？DefaultHardwareCursor 是不是在所有瞄准槽都没有命中时的兜底，或用于非战斗 UI？它会不会被 CursorColor_* 染色？
13. 29/29 字段全填是否表示全部必填？删掉/清空某个字段（尤其 Camera/UILayer/TypeFace/ParagraphStyle）会崩、黑屏、不显示还是回落默认？旧值行里没有出现过缺省样例，无法从数据推默认。
14. 选择/生产两个 manager 共用 #115040 与 #115047 的运行时后果：替换 #115034.TacticalFeedbackResource 为克隆的 #115040 后，是否即时生效还是系统在启动时缓存了 #115047/#115040 指针？T-CSFM-02/06 的变体需要回答这点。
15. 为什么 #115047 不是 top-level（而 #115040/#113876 是）且没有 EXPR 名？是否完全靠 #115040 的 ObjectReference 加载？若在别的文件里按名字加载资源（存档/回放/导出）是否受限制？
16. TUITacticalShootingCursorRenderer（仅有 RTTI 名）与 TUITacticalShootingLoSRenderer（有多个名字引用）是什么关系？后者负责画 LoS，前者是否本来负责画本资源，还是已被合并/移除（死类）？

## 9. 来源 / 复现

- docs/modules/DEEP_PLAN.md §2（深度档案字段规格）、§3（子 Agent 只读规则）
- docs/modules/DEEP_ERRATA.md E-001（0x09+0xAAAAAAAA=IMPR import）、E-004（import 读写口径）；E-001b 关于 Camera/Scene2D 的 IMPR 路径
- archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h L94–99（0x09 后 0xaaaaaaaa → ReferenceKind::IMPORT）；DocumentReader.h L35–36（IMPR/EXPR ReferenceTree）；ReferenceTree.h L88–117
- data/reports/schema_reference.json → TUITacticalShootingCursorResource（objects 1；29 props；all used=1/total=1/fill=1.0；旧 TRAN 样本需按 E-001 重读）；TUIWargame2TacticalShootingFeedbacksResource / TUITacticalShootingLoSResource / TCurrentSelectionFeedbackManager / TCurrentProductionFeedbackManager / TUICursorDefinition / TUIWeaponCursorDefinition / TTextStyle / TParagraphStyle / TMouseCursorAnimation / TMouseCursorAnimationSoftware / TResourceDescriptorTextureAnimation 条目
- data/schema/unit_schema/class_schema_all.json → TUITacticalShootingCursorResource（objects 1，property_count 29）；docs/UNIT_SCHEMA.md L600（1 / 29）；docs/UNIT_SCHEMA.md L568/L598（相邻资源/LoS）
- docs/NDF_DATA_GRAMMAR.md §1.2 值类型、§1.4 五种标识（ObjectReference vs TransTableReference 的原说明）；docs/UNIT_AUTHORING_GUIDE.md（单位/模块规则，本类不在单位链）
- docs/modules/deep/TCurrentSelectionFeedbackManager.md + .json（#115034 → #115040 → #115047 的入口、共享、T-CSFM-02/06）
- docs/modules/deep/TCurrentProductionFeedbackManager.md + .json（#115035 → #115040 → #115047 的入口、共享、T-CPFM-02/06）
- docs/modules/deep/TUICursorDefinition.md + .json（CursorList 12 槽、#115049–#115060、#113826 共享、T-UICURSOR-01..07；其中 TRAN 名/键2–11无名的部分按本档 §2.3 更正）
- docs/modules/deep/TUIWeaponCursorDefinition.md + .json、TMouseCursorAnimationSoftware.md + .json、TResourceDescriptorTextureAnimation.md + .json（WeaponCursorList 8 槽、TacticalCursors 8 张 146×146 TUIResourceTexture、#115081–#115088）
- docs/modules/deep/TTextStyle.md + .json、TParagraphStyle.md + .json（#115070/#115071/#115072 的共享与值、#115069 的 Alignment/VerticalAlignment）
- data/reports/ndf_dictionary.json → TUITacticalShootingCursorResource（旧自动直译，5 个 import 样本是误读）；data/reports/schema_classes.json（375 类清单，含本类）
- archive/shelved/reverse_engineering/re_rtti.txt L13677–13720（本类及 Cursor/CursorWeapon 的 RTTI traits；L13704 TUITacticalShootingCursorRenderer）
- data/orig/WarGame3.exe.orig（只读：字段名块 0x161D764–0x161D990、xref 0x1303AF6、运行时注册 0x1306010、ctor/factory/vtable 见 §4）
- Web（2026-12-22）：`TUITacticalShootingCursorResource`、`PrecisionIndicatorWithinRange`、`OrderValidationDuration` Wargame、`Wargame Red Dragon tactical shooting cursor colors`、`Wargame Red Dragon cursor cover` 等搜索——无字段级命中。仅命中泛化/相关页：Steam 讨论 [Unit Range?](https://steamcommunity.com/app/251060/discussions/0/558752450617624173)（“+ symbols bracketing the number indicating range…”）；Steam “I'm completely lost” 讨论（fire-pos 线颜色表示可见/可射/不可见）；Quarter to Three 论坛帖（Wargame 指针颜色指示 cover）；PCGamingWiki。均未给出字段/对象级证据，仅作玩法语境，不作为结论依据。
- 数据源：data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；与 VFS pc/ndf/patchable/gfx/everything.ndfbin 相同）；VFS 只读扫全部 12,093 个 ndfbin（2,935 压缩体）

**复现（本轮实际命令骨架）**：

```python
import sys, struct
sys.path.insert(0, 'core')
import ndf, game_data
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TUITacticalShootingCursorResource')       # 309
o = [x for x in n.objects if x.class_id == cid][0]                # id=115047 top=False
# IMPR ReferenceTree: node = token, slot, childCount (3 x u32); child offsets relative to node+12
off, size = n.section('IMPR'); blob = n.data[off:off+size]; imp = {}
def walk(p, path, vis):
    if p in vis: return
    vis.add(p)
    tok, slot, cnt = struct.unpack_from('<III', blob, p)
    if tok != 0xFFFFFFFF: path = path + [n.trans[tok]]
    if slot != 0xFFFFFFFF: imp[slot] = '/'.join(path)
    for k in range(cnt):
        walk(p + 12 + struct.unpack_from('<I', blob, p + 12 + 4*k)[0], path, vis)
walk(0, [], set())
for pid, v in o.props:
    if v.type == ndf.T_TRANSTABLE:
        print(n.properties[pid].name, v.value, imp[v.value])
```

另外：跨文件目标用 `game_data.GameData().read_path(...)` 读对应 ndfbin，按同一 EXPR ReferenceTree 走法把路径解析到对象 id（EXPR 的第二个 u32 是对象 id）。VFS 全文扫描 12,093 个 `.ndfbin`（2,935 个压缩体解压后）中对 `TUITacticalShootingCursorResource` 只命中 `pc\ndf\patchable\gfx\everything.ndfbin` 一个文件。

---

档案作者：`deep-shootingcursor` · 更新：2026-12-22 · Timeline：tree=`tree-e9f89db125b1e7f9` / task=`deep-375`。
