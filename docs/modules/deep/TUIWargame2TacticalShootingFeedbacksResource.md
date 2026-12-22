# TUIWargame2TacticalShootingFeedbacksResource · UI战争游戏2战术射击反馈资源

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-shootingfeedbacks` · 状态 **needs_test** · 置信度 **推测**（结构/计数/引用/EXE 地址为只读重算或静态反汇编，确定；游戏内运行效果未实测）
>
> 机器可读版：[`data/modules/deep/TUIWargame2TacticalShootingFeedbacksResource.json`](../../../data/modules/deep/TUIWargame2TacticalShootingFeedbacksResource.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65…dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top）；`data/reports/schema_reference.json`；`data/schema/unit_schema/class_schema_all.json`；`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`；只读 RTTI/反汇编）；`scene.ndfbin` / `shaders.ndfbin` / `userinterface.ndfbin` / `typefaces.ndfbin` / `components.ndfbin`。**本次没有启动游戏、没有改 NDF、没有改游戏文件。**

## 0. 一句话

**全库唯一的「战术射击反馈」总资源 #115040（class_id 307，top=True，2/2 字段）**：本身不存任何颜色、时长或尺寸，只把 **CursorResource → TUITacticalShootingCursorResource #115047**（29 字段：12 槽硬件光标、8 槽武器光标、6 个光标色、6 个文字样式槽、精度指示/闪烁/订单校验等）和 **LoSResource → TUITacticalShootingLoSResource #113876**（8 字段：5 个视线状态色、DashedLineSize=5000.0、RenderLayerLine、MeshMaterialLine）绑在一起。选择管理器 #115034 与生产管理器 #115035 共用同一个 #115040（2 条入边）；EXE 的 vtable slot10 会为它创建 `TUIWargame2TacticalShootingFeedbackProxy`，后者用这两枚子资源分别创建 cursor renderer 和 LoS renderer。不是单位模块，T-34 #19914 的前向闭包与它交集 0。

## 1. 在对象图里的位置（唯一实例）

```text
TWorldInterface #115030 (top=True；0 入边；17 属性；TWorldInterface class_id 297)
 ├─ SelectionFeedbackManager   (prop 1650) → TCurrentSelectionFeedbackManager #115034 (class 301)
 │      └─ TacticalFeedbackResource (prop 1659) ─┐
 └─ ProductionFeedbackManager  (prop 1651) → TCurrentProductionFeedbackManager #115035 (class 302)
        └─ TacticalFeedbackResource (prop 1662) ─┴─→ TUIWargame2TacticalShootingFeedbacksResource #115040  ★ 本类
                                                         ├─ CursorResource (prop 1695, +0x0C) → TUITacticalShootingCursorResource #115047 (class 309, 29 属性)
                                                         │    ├─ CursorList        MapList 键0–11 → 12×TUICursorDefinition #115049–#115060
                                                         │    ├─ WeaponCursorList  MapList 键1–8  → 8×TUIWeaponCursorDefinition #115061–#115068
                                                         │    ├─ 6×CursorColor_*、6×TextStyle_*（3 个 TTextStyle #115070/#115071/#115072）
                                                         │    ├─ ParagraphStyle → TParagraphStyle #115069；BlankHardwareCursor → TMouseCursorAnimation #113826
                                                         │    ├─ BlinkInterval、PrecisionIndicator*、OrderValidation*、BonusDisplay*
                                                         │    └─ 5 条 IMPR：Camera(3)、UILayer(282)、TextureDrawer(193)、TypeFace(194)、DefaultHardwareCursor(283)
                                                         └─ LoSResource (prop 1696, +0x10) → TUITacticalShootingLoSResource #113876 (class 270, 8 属性, top=True)
                                                              ├─ 5×VisionLine*Color（三个=(255,255,117,32)、Inefficient=(249,255,117,8)、VisibleAndShootable=(255,255,117,128)）
                                                              ├─ DashedLineSize = 5000.0
                                                              ├─ RenderLayerLine  raw 264 → IMPR $/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line → scene #14 TRenderLayer
                                                              └─ MeshMaterialLine raw 265 → IMPR $/M3D/Shader/MeshMaterialLoS → shaders #1470 TMeshMaterial
```

- **类 / 实例**：class_id **307**（class list 下标 307），全库恰 **1** 个实例 `#115040`，`top=True`，无 `ClassNameForDebug` / `_ShortDatabaseName` / EXPR 名。对象记录在偏移 `17383766`，48 B（运行时 0x14 = 20 B）。
- **入边**：全库递归扫描（含 List / MapList / Map 内的 ObjectReference）只有 **2** 条，均指向 `#115040`：`TCurrentSelectionFeedbackManager #115034.TacticalFeedbackResource`（prop 1659）与 `TCurrentProductionFeedbackManager #115035.TacticalFeedbackResource`（prop 1662）。
- **出边**：2 条 ObjectReference（`CursorResource → #115047`、`LoSResource → #113876`）；无 List/Map 容器字段。两个目标 pair 分别为 `(115047,309)`、`(113876,270)`。
- **闭包**：从 #115040 前向 **45** 个对象；反向 **4** 个：`{#115030, #115034, #115035, #115040}`。`#115047` 前向 43；`#115034` 前向 52。`#113876` 无 ObjectReference 出边（前向仅自身）。
- **T-34 #19914**：前向闭包 **295** 个对象，与本类交集 **0**；反向 4 对象里也没有 TUnite*/TModuleSelector。`/unit` 页找不到它，入口只有 `TWorldInterface → SelectionFeedbackManager / ProductionFeedbackManager → TacticalFeedbackResource`（或表编辑器按 id 115040）。
- **top 标记**：#115040、#113876、#115034、#115035、#115030 为 top=True；#115047 为 top=False（top 不是「无入边根」的同义词）。

## 2. 全库数据画像

### 2.1 声明属性（正好 2 个，全部填充）

| # | 属性 | prop_id | NDF 类型 | 运行时偏移 | 填充 | 唯一实例值 |
|---:|---|---:|---|---:|---:|---|
| 1 | `CursorResource` | 1695 | ObjectReference | +0x0C | 1 / 1 | → `TUITacticalShootingCursorResource #115047` |
| 2 | `LoSResource` | 1696 | ObjectReference | +0x10 | 1 / 1 | → `TUITacticalShootingLoSResource #113876` |

- 这与 `data/reports/schema_reference.json` L25545–25577 的 `TUIWargame2TacticalShootingFeedbacksResource` 条目逐项一致（objects=1；2 props；各 used=1/total=1/fill=1.0；samples `-> TUITacticalShootingCursorResource`、`-> TUITacticalShootingLoSResource`）。schema 的 meaning 只是 auto 直译（`loS资源` 来自未确认词 `lo`），勿当语义引用证据。
- 实例恰有这 2 个 prop（2/2），**没有** `ClassNameForDebug`、`_ShortDatabaseName`、第 3 个属性，也不是空的 DTO。`docs/UNIT_SCHEMA.md` L598 的汇总行（1 / 2 / CursorResource, LoSResource）与此一致。

### 2.2 唯一实例原样 dump

```text
TUIWargame2TacticalShootingFeedbacksResource #115040  (2 properties set)
    CursorResource                             ObjectReference -> TUITacticalShootingCursorResource #115047
    LoSResource                                ObjectReference -> TUITacticalShootingLoSResource #113876
```

原始记录（48 B，小端）：

```text
33 01 00 00 9f 06 00 00 09 00 00 00 bb bb bb bb 67 c1 01 00 35 01 00 00
a0 06 00 00 09 00 00 00 bb bb bb bb d4 bc 01 00 0e 01 00 00 ab ab ab ab
```

即 class=307(0x133)；prop 0x69F=1695，type 0x09+0xBBBBBBBB（ObjectReference），值 `(115047,309)`；prop 0x6A0=1696，值 `(113876,270)`；末尾 `0xABABABAB`。

### 2.3 入边 / 出边 / 共享 / 闭包

| 项目 | 结果 |
|---|---|
| 入边总数 | **2**：#115034.TacticalFeedbackResource (1659)、#115035.TacticalFeedbackResource (1662) |
| 上层 | `TWorldInterface #115030.SelectionFeedbackManager(1650)→#115034`；`ProductionFeedbackManager(1651)→#115035`；#115030 入边 0 |
| 本类对象被共享？ | **是**：#115034 与 #115035 共用同一 #115040 |
| 出边 | 2 条 ObjectReference（#115047、#113876）；distinct 目标 2 个；无 List/Map |
| 直接下游入度 | #115047 入边 1（仅 #115040.CursorResource）；#113876 入边 1（仅 #115040.LoSResource） |
| 下游共享叶 | #113826 入度 2（BlankHardwareCursor + CursorList{0}）；TTextStyle #115070 入度 2；#115071 入度 3；#115072 入度 1；#115069 入度 1 |
| 反向闭包 | `{#115030, #115034, #115035, #115040}`（4 个） |
| 正向闭包（#115040，含自身） | **45**：12 TUICursorDefinition + 8 TUIWeaponCursorDefinition + 8 TMouseCursorAnimationSoftware + 8 TUIResourceTexture + 3 TTextStyle + 6 个 singleton（TMouseCursorAnimation #113826、TResourceDescriptorTextureAnimation #113827、TUIWargame2TacticalShootingFeedbacksResource #115040、TUITacticalShootingCursorResource #115047、TUITacticalShootingLoSResource #113876、TParagraphStyle #115069） |
| T-34 #19914 可达性 | 不可达（T-34 前向 295 ∩ 本类 = 0） |
| 全 VFS 唯一性 | 12,093 个 .ndfbin 全读：本类只在 `pc\ndf\patchable\gfx\everything.ndfbin` 出现，1 个对象 #115040；`TUITacticalShootingLoSResource` 也只在那里，1 个 #113876 |

### 2.4 与相邻 Feedback 类的关系

| 类 | 实例 | 说明 |
|---|---|---|
| `TUIWargame2TacticalShootingFeedbacksResource` #115040 | 1 | 本类：**2 个引用**的 hub，无名字/无值字段 |
| `TCurrentSelectionFeedbackManager` #115034 | 1 | 选择侧 manager：`TacticalFeedbackResource→#115040`；另 `UnitsToken`、`SpawnLocationFeedback→TGfxDescriptorPath #113505` |
| `TCurrentProductionFeedbackManager` #115035 | 1 | 生产侧 manager：`TacticalFeedbackResource→#115040`（共享）；另 `UnitsToken`、`SpawnLocationFeedback→#113505` 的兄弟 #113502 |
| `TUITacticalShootingCursorResource` #115047 | 1 | 本类 `CursorResource` 的目标；29 字段 |
| `TUITacticalShootingLoSResource` #113876 | 1 | 本类 `LoSResource` 的目标；8 字段 |
| `TFeedbackTextManager` #115033 / `TFeedbackLabelDescriptor` | 1 / 5 | 屏幕浮字链；**无**对象引用边到本类，不要混淆 |

## 3. 两个声明属性逐条

### 3.1 `CursorResource`（ObjectReference；prop 1695；runtime +0x0C；1/1）

- **值**：`→ TUITacticalShootingCursorResource #115047`（class 309，29/29 字段，top=False，无调试名）。#115047 的唯一入边就是本字段。
- **它包含什么**：12 槽硬件光标（`CursorList` MapList<UInt32,TUICursorDefinition>，键 0–11 → #115049–#115060；键 0 同时共享 BlankHardwareCursor 的 #113826）、8 槽软件武器光标（`WeaponCursorList` MapList<UInt32,TUIWeaponCursorDefinition>，键 1–8 → #115061–#115068）、6 个 `CursorColor_*`、6 个 `TextStyle_*` 槽（3 个 TTextStyle #115070/#115071/#115072）、`ParagraphStyle→#115069`、`BlinkInterval=0.5`、`PrecisionIndicatorWithinRange='+++++'`、`PrecisionIndicatorOutOfRange='-----'`、`OrderValidationDuration=1.0`、`OrderValidationFadeDuration=1.0`、`OrderValidationFadeFromColor=(255,255,255,255)`、`BonusDisplayWaitDuration=0.5`、`BonusDisplayWriteDuration=2.0`，以及 5 个 IMPR import（Camera/UILayer/TextureDrawer/TypeFace/DefaultHardwareCursor）。
- **典型值**：6 个颜色原始元组：Default=(255,255,117,255)；Inefficient / OutOfRange / Unseen / Blocked=(0,0,255,255)；Invalid=(128,128,128,255)。TextStyle 槽：WithinRange 与 Bonus→#115070；OutOfRange、Unseen、Invalid→#115071；Blocked→#115072。
- **EXE 静态证据**：proxy 初始化路径 0x1305BA0 检查 `[proxy+0x9C]==0` 后看 `[resource+0x0C]!=0`，分配 0x114 B 并以 CursorResource 构造 cursor renderer（0x13020B0），随后读 `CursorResource+0x10`（UILayer）调用 0x10CF3D0 挂到 UI 层；proxy 析构 0x1303190 同样经 `[proxy+0x98]+0x0C` 取 CursorResource、再 `+0x10` 取 UILayer。
- **怎么改**：不要原地改 #115047；clone #115040→B、clone #115047→C，改 C 后 `B.CursorResource→C`，只改 `#115034.TacticalFeedbackResource→B`（选择侧单边）或同时改 #115035（两侧）。改 C 的直接字段可保留共享子对象；若改 TextStyle/ParagraphStyle/光标动画等共享叶，先 clone 它们再重接槽。详见 [TUITacticalShootingCursorResource.md](TUITacticalShootingCursorResource.md) 与 batch44 数据。

### 3.2 `LoSResource`（ObjectReference；prop 1696；runtime +0x10；1/1）

- **值**：`→ TUITacticalShootingLoSResource #113876`（class 270，8/8 字段，top=True，EXPR `$/GFX/Everything/UITacticalShootingLoSResource`，无 `_ShortDatabaseName`）。#113876 的唯一入边就是本字段，无 ObjectReference 出边。
- **它包含什么**：5 个 `VisionLine*Color`、`DashedLineSize=5000.0`、`RenderLayerLine`、`MeshMaterialLine`（见 §4 逐字段表）。
- **EXE 静态证据**：proxy 初始化路径 0x1305C52 要求 `[resource+0x10]!=0`，分配 0x34 B，把 LoSResource 写在该对象首 dword 并缓存于 proxy+0xA0；proxy 更新函数 0x1305810 从 `[resource+0x10]` 取 LoSResource，再按其 5 个颜色 offset 建立渲染项（§6.3）；LoSResource 自己的 vtable slot7（0x1304240）用 `+0x24`（RenderLayerLine）与 `+0x28`（MeshMaterialLine）建 0x64 B 的 task 并缓存于 +0x2C。
- **怎么改**：clone #115040→B、clone #113876→C（8 字段且无 OREF 子对象，最安全）；改 C 的五色/虚线尺寸；`B.LoSResource→C`；只把 #115034→B（选择侧）或同时改 #115035。`RenderLayerLine`/`MeshMaterialLine` 是 IMPR import，不是 TRAN 下标，也不是对象 id（§4.1）。保持 LoSResource 非空；缺了它 EXE 不创建 0x34 B 的 LoS renderer。

## 4. `TUITacticalShootingLoSResource #113876` 的 8 个字段（本类的真实样式所在）

| prop_id | 字段 | NDF 类型 | 唯一值 | 说明 / 改法 |
|---:|---|---|---|---|
| 1536 | `VisionLineBlockedColor` | Color32 | (255,255,117,32) | 受阻/被阻挡状态的视线色 |
| 1537 | `VisionLineUnSeenColor` | Color32 | (255,255,117,32) | 未侦察/不可见状态色；与 Blocked 同值 |
| 1538 | `VisionLineOutOfRangeColor` | Color32 | (255,255,117,32) | 超出射程状态色；与上两个同值 |
| 1539 | `VisionLineInefficientColor` | Color32 | (249,255,117,8) | 低效（命中/穿甲等不足）状态色；与其它值不同（按 BGRA 其时首字节=249、A=8） |
| 1540 | `VisionLineVisibleAndShootableColor` | Color32 | (255,255,117,128) | 可见且可射状态色；alpha 128 |
| 1541 | `DashedLineSize` | Float32 | 5000.0 | 虚线尺寸（推测为一段的长度；单位/是不是间隔未证） |
| 1542 | `RenderLayerLine` | TransTableReference（IMPR raw 264） | `$/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line` → scene #14 `TRenderLayer` | 不是 TRAN 下标；见 §4.1 |
| 1543 | `MeshMaterialLine` | TransTableReference（IMPR raw 265） | `$/M3D/Shader/MeshMaterialLoS` → shaders #1470 `TMeshMaterial` | 不是 TRAN 下标；见 §4.1 |

### 4.1 E-001 更正：这两个字段是 IMPR，不是 TRAN

旧读数（`n.trans[raw]`）给的是 **TRAN[264] `CalqueArray_PointChaud`**、**TRAN[265] `ArrayUI`**，都与本字段的实际目标无关。按 `docs/modules/DEEP_ERRATA.md` E-001 的 IMPR ReferenceTree 解析：

| 字段 | raw slot | IMPR 路径 | 目标 |
|---|---:|---|---|
| `RenderLayerLine` | 264 | `$/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line` | `scene.ndfbin` → **#14 `TRenderLayer`**（top；`_ShortDatabaseName='Calque_DebugInfo_Line'`）；它是 `TScene3D #6`（`_ShortDatabaseName='DebugInfo_Scene'`）的 `RenderLayers=[12,13,14,15,16]` 之一（第 3 项）。#6 被 `TSceneShadowMapping #849` 引用。 |
| `MeshMaterialLine` | 265 | `$/M3D/Shader/MeshMaterialLoS` | `shaders.ndfbin` → **#1470 `TMeshMaterial`**（top；`MaterialName='MeshMaterialLoS'`；`MaterialPasses→TShaderDescriptor #1467`）。 |

- 在 `everything.ndfbin` 中，IMPR slot 264 与 265 各只被本对象的这两个字段使用 1 次（全库 1 次）。`n.trans[264]/[265]` 的同名巧合不要再引用。
- 更正影响：`TCurrentSelectionFeedbackManager` / `TCurrentProductionFeedbackManager` 的 JSON 与 MD 在描述 #113876 时仍写着旧 TRAN 名称，应改为上表。它们关于共享 #115040、入边/闭包和颜色的结论不受影响（见 JSON `corrections_to_prior_dossiers`）。
- 两个 import（`RenderLayerLine`/`MeshMaterialLine`）在 LoSResource vtable slot7 的建 task 路径中被消费（§6.4）；本轮没有定位 `DashedLineSize` 的直接读取指令（只在字段层确认值）。

### 4.2 颜色字段与状态映射（EXE 静态）

proxy 更新函数 `0x1305810` 从 `[resource+0x10]` 取 LoSResource；其 `0x1305B8C` 跳表的 5 个入口对应 LoSResource 的 offset：

| state index | 取色 offset | 字段 |
|---:|---:|---|
| 0 | +0x1C | `VisionLineVisibleAndShootableColor` |
| 1 | +0x14 | `VisionLineOutOfRangeColor` |
| 2 | +0x18 | `VisionLineInefficientColor` |
| 3 | +0x10 | `VisionLineUnSeenColor` |
| 4 | +0x0C | `VisionLineBlockedColor` |

这同时证明 5 个颜色字段被真实读取（是 switch 的 case 目标），但状态 index 的枚举名/用户可见触发条件仍未实机确认。另注意 `Color32` 通道顺序按 `TAreaColor.md` L104–109 的 BGRA 口径（如 `(0,0,255,255)` 读作红）；若按 RGBA 读则红蓝互换，所以改色实验先选对通道有序/对称的颜色（品红、绿等）。

## 5. `TUITacticalShootingCursorResource #115047` 的 29 字段速览

> 完整逐字段分析见 batch44 [TUITacticalShootingCursorResource.md](TUITacticalShootingCursorResource.md) / [`data/modules/deep/TUITacticalShootingCursorResource.json`](../../../data/modules/deep/TUITacticalShootingCursorResource.json)。这里只列与本类 CursorResource 入口相关的值。

| 组 | 字段 / 值 |
|---|---|
| 硬件光标 | `CursorList` MapList<UInt32,TUICursorDefinition> 键 0–11 → #115049–#115060（每值入度 1）；`BlankHardwareCursor→TMouseCursorAnimation #113826`（入度 2）；`DefaultHardwareCursor` = IMPR slot 283 → components #606 `TMouseCursorAnimation` |
| 软件武器光标 | `WeaponCursorList` MapList<UInt32,TUIWeaponCursorDefinition> 键 1–8 → #115061–#115068 |
| 颜色 | `CursorColor_Default=(255,255,117,255)`；`CursorColor_Inefficient` / `OutOfRange` / `Unseen` / `Blocked`=(0,0,255,255)；`CursorColor_Invalid=(128,128,128,255)` |
| 文字样式 | `TextStyle_WithinRange`、`TextStyle_Bonus`→TTextStyle #115070；`TextStyle_OutOfRange`、`TextStyle_Unseen`、`TextStyle_Invalid`→#115071；`TextStyle_Blocked`→#115072；`ParagraphStyle→TParagraphStyle #115069`。3 个 TTextStyle 被 6 个槽共享（#115070 in=2，#115071 in=3，#115072 in=1） |
| 时长/开关 | `BlinkInterval=0.5`；`PrecisionIndicatorWithinRange='+++++'`；`PrecisionIndicatorOutOfRange='-----'`；`OrderValidationDuration=1.0`；`OrderValidationFadeDuration=1.0`；`OrderValidationFadeFromColor=(255,255,255,255)`；`BonusDisplayWaitDuration=0.5`；`BonusDisplayWriteDuration=2.0` |
| IMPR imports | Camera(3)→`$/M3D/Scene/CameraPrincipale`→scene #1 TCameraWithMover；UILayer(282)→`$/UserInterface/UILayer_2DInterface_InGame`→userinterface #9 TUILayer；TextureDrawer(193)→`$/UserInterface/UITextureDrawer_ColorMultiply`→userinterface #21 TUITextureDrawer；TypeFace(194)→`$/M3D/Typefaces/Typeface3D_Default`→typefaces #20 TTypefaceProxy；DefaultHardwareCursor(283)→`$/UI/Components/MouseCursorAnimationDefault`→components #606 TMouseCursorAnimation |

- 直接 OREF 出边 28 条 → 25 个不同对象（含 12+8 光标槽、#113826、#115069、#115070/#115071/#115072）。
- 全库关于本类最容易被误改的共享叶是 `#113826` 与 3 个 `TTextStyle`；改它们之前先 clone 并在 CursorResource 或 CursorList 槽里重接。

## 6. EXE 静态证据（Build 131544，只读）

> 二进制：`data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，imagebase 0x400000。全部是静态反汇编/字节检查，**未运行游戏**。

### 6.1 类、字段与类工厂

- RTTI：class TypeDescriptor 0x1FA05B8，name 字符串 0x1FA05C0 = `.?AVTUIWargame2TacticalShootingFeedbacksResource@Wargame@Eugen@@`；COL 0x1C3CBC0；vtable **0x1A1E5E0**。RTTI 基类链含 `IA::TTacticalShootingFeedbacksResource`（0x1ED8460 附近的 property-traits 也出现 `refptr<TTacticalShootingFeedbacksResource>`），其后是 RTTI/TWeak 等通用基类。
- 类注册块在 0x1303C4F–0x1303C65：size 0x14，class name 0x1A1E688，factory 0x1304AA0；结果写入 class descriptor 全局 `[0x205F930]`。
- 对象工厂 0x1304AA0：设置 vtable 0x1A1E5E0，清零 `+0x0C` 与 `+0x10`（正好是本类两个 refptr 字段）。
- 字段注册 0x13063E0：`push 0x0C` + 字段名 0x1A1E6B8 (`CursorResource`) → 属性 trait 构造 0x13019B0；`push 0x10` + 字段名 0x1A1E6C8 (`LoSResource`) → 0x1301A30。名字与 NDF schema 的 2 个属性逐字一致，并给出 EXE 字段偏移。

### 6.2 vtable slot10 → `TUIWargame2TacticalShootingFeedbackProxy`

- vtable 0x1A1E5E0 有 11 个方法（slot0–10）；slot10 位于 0x1A1E608，值为 **0x1303870**。
- 0x1303870 分配 0xB4 B（调用 0x529250），设置 vtable **0x1A1E5B0**（COL 0x1C3CC24 → `TUIWargame2TacticalShootingFeedbackProxy`），把 resource 指针写入 **proxy+0x98**，并把 `+0x9C..+0xB0` 清零。
- batch33 的 `TCurrentProductionFeedbackManager` 深档记录：native 基类 `TCurrentElementFeedbackManager` 的字段 `+0x68` 读 `TacticalFeedbackResource`，经 0x629440 调 `[resource vtable+0x28]`（即本类 slot10）创建 proxy 并缓存到 manager `+0x6C`。选择管理器 #115034 是同一基类的兄弟（两份 batch33 档的 RTTI 都确认），同一逻辑推测适用，但未单独反到。

### 6.3 proxy 用两枚子资源建 renderer

- 初始化代码 0x1305BA0：若 `[proxy+0x9C]==0` 且 `[resource+0x0C]!=0`（CursorResource），分配 0x114 B、以 CursorResource 构造 cursor renderer（0x13020B0），存 proxy+0x9C；随后读 `CursorResource+0x10`（UILayer）调用 0x10CF3D0 挂到 UI 层。
- 接着 0x1305C52：若 `[resource+0x10]!=0`（LoSResource），分配 0x34 B，把 LoSResource 写在该对象首 dword，存 proxy+0xA0。**这两条 if 都以对应子资源非空为前提。**
- proxy 析构 0x1303190：经 `[proxy+0x98]` 取 resource、再 `+0x0C` 取 CursorResource、`+0x10` 取 UILayer，做释放/反注册（0x10D4720）。
- 更新路径：0x1305D2B 调 0x1305810；0x1305810 开头 `mov eax,[ebx+0x98]; … mov eax,[eax+0x10]` → LoSResource；再用 §4.2 跳表取五色生成渲染项。0x1305CE3 起用 proxy+0xA0 的 LoS renderer、0x1305D2B 调 0x1305810。

### 6.4 LoS 资源 vtable slot7 与 LoS renderer

- `TUITacticalShootingLoSResource` 的 vtable 是 **0x1A1E610**（COL 0x1C3CC88；name 0x1FA0650），共 10 个方法；slot7 = **0x1304240**。
- 0x1304240：分配 0x64 B（0x7B5850），把 `[esi+0x24]`（RenderLayerLine）与 `&[esi+0x28]`（MeshMaterialLine）等参数传给 0x7B4280，结果存入 `LoSResource+0x2C`。0x7B4280 的调用参数与 `re_rtti.txt` L13721 的 `TSpecializedTaskCallbackItem<TUITacticalShootingLoSRenderer::Render>` 相符，**推断**这是创建 LoS renderer task（未定位其完整类型名/实现）。
- LoSResource 构造时 `+0x0C..+0x28` 是 8 个字段；`+0x2C` 是 EXE-only 缓存，不在 NDF schema 里（不要写进 NDF）。

## 7. 怎么用 / 怎么改（编辑器 & 拼装）

1. **定位**：全局 UI 资源，`/unit` 不可达。走 `TWorldInterface #115030 → SelectionFeedbackManager #115034 / ProductionFeedbackManager #115035 → TacticalFeedbackResource → #115040`，或表编辑器按 class/id 打开。不要试图在 T-34 的 modules 里接它。
2. **先分清层级**：本类只是 2 枚引用；要调准星/光标/文字就改 #115047 的字段；要调 LoS 线就改 #113876 的字段。本类没有颜色、字号、线宽或数值。
3. **只改选择侧（推荐先做）**：clone #115040→B；clone 目标子资源（#115047→C 或 #113876→D）；改 C/D；`B.CursorResource→C` 和/或 `B.LoSResource→D`；只把 `#115034.TacticalFeedbackResource→B`；#115035 仍指原 #115040（做成左右对照）。两侧都要改时，把 #115035 也指向 B 或原地改原对象。
4. **只改 LoS**：clone #113876→D；改 D 的 5 色、DashedLineSize，保留其 import；clone #115040→B，令 `B.LoSResource→D`，`B.CursorResource` 保留 #115047；只把 #115034→B 就只影响选择侧。LoS 子对象没有 OREF 子节点，是最容易整体克隆的。
5. **只改光标**：clone #115047→C 后改其 29 个字段里的直接字段；如果改 TextStyle/ParagraphStyle/光标动画等共享叶，先 clone 叶再重接相应槽。注意 `CursorList` 是 `MapList<UInt32,TUICursorDefinition>`（键 0–11），`WeaponCursorList` 是 `MapList<UInt32,TUIWeaponCursorDefinition>`（键 1–8），两套别互套。
6. **不要加第 3 个属性**：NDF 严格 schema（`docs/NDF_DATA_GRAMMAR.md §1.3` 全库越界 0 次），类只声明 CursorResource/LoSResource；两属性虽允许空指针（EXE 有 null 分支），但会跳过对应 renderer，不建议。
7. **导入表**：`#113876` 的 raw 264/265、`#115047` 的 raw 3/282/193/194/283 都是 IMPR import。写回要维护 IMPR ReferenceTree 的路径/slot，不要把它们当 TRAN 下标或对象 id。换 LoS 层/材质需要新增或改 import 路径并保留 slot 占用；不建议为了换色动它们。
8. **保存后验证**：生产管理器在 +0x6C 缓存 proxy（batch33；选择侧同一 native 基类，推测同构），LoSResource 在 +0x2C 缓存 task（本档 0x1304240）；改完先重进战斗/读档再对照。若同场即变说明没有缓存，否则是缓存。
9. **武器光标只是间接相关**：`TAmmunition.WeaponCursorType` 是数值，指向 `#115047.WeaponCursorList` 的键（1–8）——要改某弹种的武器光标，先看弹药的值，不要改本类。

## 8. 陷阱

1. **E-001**：`TUITacticalShootingLoSResource #113876` 的 `RenderLayerLine` raw 264 / `MeshMaterialLine` raw 265 是 IMPR，不是 `n.trans` 的 `CalqueArray_PointChaud`/`ArrayUI`。旧 manager 档的这句话必须更正；对象图/共享/闭包数字不变。
2. **两侧共用**：#115034 与 #115035 的 `TacticalFeedbackResource` 都指 #115040（入边 2）。原地改 #115040 或直接改 #115047/#113876 会同时影响选择侧与生产侧；clone #115040 并只重接一个 manager 才能单边。
3. **本类没有可调数值**：别在 #115040 上找颜色/字体/线宽；它只有两枚指针。
4. **不是单位模块**：T-34 闭包 295 ∩ 本类 = 0；/unit 不可达。
5. **共享叶**：#113826（入度 2）、#115070（2）、#115071（3）等被多处引用；改前 clone 叶子。`CursorList` 的键 0 与 `BlankHardwareCursor` 都共享 #113826。
6. **两个子资源都别设空**：null 时 EXE 不建对应的 0x114 B / 0x34 B renderer，还跳过 UILayer 挂接；不要把 null 当作禁用开关。
7. **RenderLayerLine 是 DebugInfo_Scene 的层**：scene #6 的 `RenderLayers=[12,13,14,15,16]` 里 #14 就是 `Calque_DebugInfo_Line`；它不在主场景的 RenderLayers 里——是否 debug-only/常驻未证，别因此断言无效。
8. **DashedLineSize 单位/语义未证**：5000.0 不是射程；可能是虚线长度/间隔，单位为世界单位还是像素未知。
9. **缓存**：生产管理器 +0x6C（batch33；同类基推断选择侧亦然）、LoSResource +0x2C 有运行时缓存；改指针后可能需要重进战斗。
10. **别混类**：`TUIWargame2TacticalShootingFeedbacksResource` #115040 ≠ `TFeedbackTextManager` #115033 ≠ `TCurrentSelectionFeedbackManager` #115034 ≠ `TCurrentProductionFeedbackManager` #115035；`TUIWargame2TacticalShootingFeedbackProxy` / `TTacticalShootingFeedbacksResource` / `TUITacticalShootingCursorRenderer` / `TUITacticalShootingLoSRenderer` 只在 EXE RTTI，不是 NDF 375 类。
11. **按名字搜不到**：本对象 top=True 但无 `_ShortDatabaseName`/`ClassNameForDebug`/EXPR 名，只能按 class_id 307 或 id 115040 定位。
12. **写回 import 的坑**：不要用 `n.trans[raw]` 的旧名，也不要把 import slot 写为对象 id；CursorResource 的 5 个 import 同理。

## 9. 实验规格（全部 not_run；由 lead 统一测试通道执行）

| id | 状态 | 做什么 | 如何判读 |
|---|---|---|---|
| **T-W2TSF-01** | not_run | 共享边界：clone #115040→B、#115047→C；把 C 的 6 个 CursorColor_* 改成高对比色、PrecisionIndicatorWithinRange='WWWWW'/OutOfRange='QQQQQ'；B.CursorResource→C，B.LoSResource→#113876；只把 #115034.TacticalFeedbackResource→B（#115035 仍指 #115040）。进战术战斗，用有武器单位在 可射/低效/超射程/未见/受阻/无效 状态瞄准，并看生产/增援 UI。再做一臂把 #115035 也→B。 | 选择变、生产不变 → 两 manager 各持资源且可单拆；两侧都变 → 共享资源/缓存；全不变 → 字段未被这条路径消费或缓存要重进。指标串若变而颜色没变，说明 PrecisionIndicator* 更直接。 |
| **T-W2TSF-02** | not_run | LoS 五色 + 虚线：clone #115040→B、#113876→C；按 BGRA 口径把 C 的 Blocked/UnSeen/OutOfRange/Inefficient/VisibleAndShootable 设为五种高对比不透明色；另臂把 C.DashedLineSize 5000→1000→20000。B.LoSResource→C；#115034→B。用有直接射界/被地形挡住/超射程/无侦察的武器逐状态截图/录屏。 | 颜色变 → 五色被消费；对照映射假设：0→VisibleAndShootable(+0x1C)、1→OutOfRange(+0x14)、2→Inefficient(+0x18)、3→UnSeen(+0x10)、4→Blocked(+0x0C)。虚线变 → DashedLineSize 生效并得到单位线索；全无 LoS 线 → 记录模式/场景（可能 debug/相机条件）。 |
| **T-W2TSF-03** | not_run | 运行期缓存：clone #115040→B、#115047→C、#113876→D；只改 C/D 直接字段（鲜色）；B.CursorResource→C、B.LoSResource→D；#115034 与 #115035 的 TacticalFeedbackResource 都→B。先在战斗内直接看，若不生效再重进战斗/读档；最后只把 #115035 改回原 #115040 做左右对照。 | 同场即变 → 无缓存；重进才变 → manager +0x6C / LoS +0x2C 的 proxy/task 缓存；重进后 Cursor 与 LoS 不同步 → 二者创建时机不同。 |

## 10. 未知 / 未测（也可看 JSON `open_questions`）

1. 选择侧 vs 生产侧的**精确使用面**：生产侧哪些 UI 状态会消费 CursorResource / LoSResource，还是只继承 native 基类默认值？需要 T-W2TSF-01 实机。
2. `DashedLineSize` 的单位/语义：线长 vs 间隔、世界单位 vs 像素、由谁读取（本轮只确认 proxy 0x1305810 直接读五色；LoS renderer 本体未反到该字段）。
3. `RenderLayerLine` 在 `DebugInfo_Scene #6` 的层 #14 上——是否 debug-only、是否常驻叠加？为什么 LoS 线用 debug scene 的层，未证。
4. 改指针/子资源后的生效时机：生产管理器 +0x6C 缓存 proxy（选择侧同一基类，推测同构）、LoSResource +0x2C 缓存 task；是否需重进战斗；T-W2TSF-03 未跑。
5. proxy+0x9C 的 0x114 B cursor renderer 是否就是 RTTI 里的 `TUITacticalShootingCursorRenderer`（只是推测）；proxy+0xA0 的 0x34 B LoS renderer 与 `TUITacticalShootingLoSRenderer` 的对应也未完全证实。
6. LoS renderer 的 Render 实现是否还读 DashedLineSize、如何用 MeshMaterialLine/RenderLayerLine，未反到。
7. 五色 state index 到 UX 状态名的映射（从 switch offset 推出）以及 Color32 的 BGRA 口径，需显色实测。
8. 是否有其它 ndfbin 的 NDF 对象/Lua/引擎代码按名或 EXPR 引用本对象：全 VFS 12,093 个 ndfbin 只发现 everything 一份；脚本/引擎直引未全扫。

## 11. 来源与复算

**硬数据（只读复算）**

```text
# 只读复算，使用 DSH 内置 Python（core/ndf.py）
import sys; sys.path.insert(0,'core'); import ndf
n=ndf.load('data/ndf/everything.ndfbin')
# 126,019 objects / 375 classes / 1,996 props / 30,362 strings / 16,219 trans / 30,258 top / 602,046 uses / 385,812 OREF edges
cid=n.classes.index('TUIWargame2TacticalShootingFeedbacksResource')  # 307
# [o.id for o in n.objects if o.class_id==cid]  # [115040]
# o.props -> [(1695,'CursorResource',(115047,309)), (1696,'LoSResource',(113876,270))]
# inbound 2 (from #115034 prop 1659, #115035 prop 1662); outbound 2; forward 45; reverse 4; T-34 295 ∩ 0
```

- **IMPR**：`off,size=n.section('IMPR'); blob=n.data[off:off+size]`，节点 `token,slot,childCount` 三 u32；`slot` 不是 0xFFFFFFFF 时路径为从根到该节点的 TRAN 字符串 `/` 拼接（E-001 口径）。结果：`imp[264]='$/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line'`，`imp[265]='$/M3D/Shader/MeshMaterialLoS'`；`imp[3]`、`imp[282]` 等 5 条亦复核。
- **跨文件**：`core/game_data.py` 读 `scene.ndfbin` / `shaders.ndfbin`，按 EXPR 路径验证：`$/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line` → #14 TRenderLayer（#6 RenderLayers 含 12,13,14,15,16）；`$/M3D/Shader/MeshMaterialLoS` → #1470 TMeshMaterial（MaterialName=MeshMaterialLoS，MaterialPasses→#1467）。
- **全 VFS**：装载全部 12,093 个 .ndfbin（351,940 对象 / 62,558 类表条目），两个类都只在 `everything.ndfbin` 出现一次。
- **EXE**：`data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`，30,103,040 B，imagebase 0x400000）只读 pefile + capstone：vtable 0x1A1E5E0 slot10→0x1303870；0x13063E0 字段注册（+0x0C/+0x10）；0x1305810 读 LoSResource；LoS vtable 0x1A1E610 slot7→0x1304240。
- **来源**：`docs/modules/DEEP_PLAN.md §2`；`docs/modules/DEEP_ERRATA.md E-001`；`data/reports/schema_reference.json`（TUIWargame2TacticalShootingFeedbacksResource L25545–25577、TUITacticalShootingLoSResource、TUITacticalShootingCursorResource、两位 manager）；`data/schema/unit_schema/class_schema_all.json`；`docs/UNIT_SCHEMA.md L568/L598`；`docs/NDF_DATA_GRAMMAR.md §1.2–1.4`；`docs/modules/03-visual.md`（查过无本类）；`docs/modules/deep/TCurrentSelectionFeedbackManager.*`、`TCurrentProductionFeedbackManager.*`（batch33；旧 TRAN 句按本档更正）；`data/modules/deep/TUITacticalShootingCursorResource.json` 与同名 MD（batch44）；`TTextStyle`/`TParagraphStyle`/`TUICursorDefinition`/`TUIWeaponCursorDefinition`/`TMouseCursorAnimationSoftware`/`TResourceDescriptorTextureAnimation` 深档；`docs/modules/deep/TAreaColor.md L104–109`（BGRA 口径）；`archive/shelved/reverse_engineering/re_rtti.txt L8110–8113/L9101/L13703–13721`；`archive/research/WRG-Patcher-src/.../NativeValueLayout.h`、`DocumentReader.h`、`ReferenceTree.h`；`archive/research/WGRD-Mod-Toolkit-src/.../parameters/weapons.md`（只提通用 WeaponCursorType）、`interface.md`/`visuals.md`（无本类）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（查无本类）。
- **Web 2026-12-22**：`"TUIWargame2TacticalShootingFeedbacksResource"`、`"TUITacticalShootingLoSResource" "VisionLineBlockedColor"`、`"CursorResource" "LoSResource" "Wargame Red Dragon"`、`"TacticalFeedbackResource" Wargame Red Dragon NDF` —— 无字段级命中（只有通用/无关页，未采信）。

> TUITacticalShootingLoSResource 的 batch45 深档在写本档时尚未落盘；这里关于 #113876 的字段、IMPR 与 EXE 结论均为本轮的独立只读复核。
