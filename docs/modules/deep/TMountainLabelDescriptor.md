# TMountainLabelDescriptor · 山地标签描述符（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/数量/全部取值/引用共享/闭包/全 VFS 唯一性 + IMPR 真目标 + EXE 类工厂、构造器、字段注册、vtable、update 字段读点、外框 helper 关键读点均已只读复算；画面、距离单位、FadeTime 单位、顶层发现机制、克隆效果未实机）
> 作者 `deep-mountainlabel` ｜ 更新 2026-12-22
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN）＋ `data/reports/schema_reference.json` ＋ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；imagebase `0x400000`）只读静态分析；另扫 VFS 2,664 个 NDF。
> 机器可读版：[`data/modules/deep/TMountainLabelDescriptor.json`](../../../data/modules/deep/TMountainLabelDescriptor.json)
> **未启动游戏、未改 NDF、未改 EXE。** 机器复算脚本在 `%TEMP%\mountain_*.py`；本档只写了 JSON 与本文。
> ⚠️ 本档所有 “TRAN[n]” 旧显示名均按 **E-001** 作废并用 **IMPR 路径**重写（见 §3 与 `DEEP_ERRATA.md`）。

---

## 0. 一句话与速查表

**TMountainLabelDescriptor 是战略地图“山名”3D 标签的唯一全局描述符 `#113604`**：top-level、0 条 ObjectReference 入边、13 个字段全部填满。它共用 City 的 `LabelManager #113595`、`LabelDrawer #113596`、`ParagraphStyle #113598`、`Camera`（`IMPR[3]` → `$/M3D/Scene/CameraPrincipale`）以及两个变换节点 `#113591/#113592`、`#113494`；自己独有 `TextStyle #113606`（16 号青灰→灰 + 描边）、`MountainLabelReferentiel #113602`（`FaceCam→PixelConstant→PostTranslate z=100→ScaleAsInterface`）、`MinDistance=6000`、`MaxDistance=270000`、`SymbolSize=(15,13,0)`、`SymbolBorderSize=1.0`、`TUICadreDrawer #113605` 与 `TextTypeface`（`IMPR[202]` → `$/M3D/Typefaces/Typeface3D_Default_CompensatePostProcess`）。它只决定文字外观、变换、可见距离带（`6000 ≤ dist ≤ 270000`）与外框；不含文本/坐标，不是单位模块。

| 问题 | 结论 |
|---|---|
| 它是什么 | 旧 TText3D 3D 标签系统的**山名**全局描述符：管理/绘制器、变换参照系、字体+文字+段落样式、相机、淡入淡出时间、最小/最大距离、符号/外框尺寸、UI 外框绘制器 |
| 实例 / 声明属性 | **1**（#113604） / **13**（prop id 1480–1492，按声明顺序） |
| 填充 | **13/13 = 100%**（每个字段 1/1） |
| 名字 / 顶层 | **0/1** 有 `ClassNameForDebug`、**0/1** 有 `_ShortDatabaseName`；`top=True`；EXPR 无路径 |
| 谁引用它 | **0 条 ObjectReference 入边**；0 条 import；不在 List/Map 容器 |
| 它引用谁 | 6 个 ObjectReference + 2 个 IMPR import；闭包 12 个对象 / 12 条 OREF 边 |
| 全对象闭包 | **12 个对象 / 12 条 OREF 边**（含自己）；另有 11 条 import 字段引用、7 个不同 slot |
| 共享面 | #113595×3、#113596×3、#113598×7、#113591×2、#113592×2、#113494×3、#113599×2；#113602/#113603/#113605/#113606 各 1 |
| 单位可达 | **不在** Unit_T34_85M #19914 的 295 对象前向闭包（420 条 OREF 边）里，交集 0 |
| 全 VFS | 2,664 个 ndfbin 中**只有 everything.ndfbin** 有本类/本实例 |
| 引擎怎么用它 | descriptor vtable[10] `0xe7ed90` → `TMountainLabelInstance`（`0x100` B，ctor `0xe7cbb0`）；instance vtable[3] update `0xe7f9e0`：Camera 位置→距离→`MinDistance/MaxDistance` 可见带→淡入淡出→变换→RLM 绘制→`UICadreDrawer` 外框 `0xf83b60` |
| 最大坑 | **E-001**：所有 import 旧名都是误显示；**MinDistance=6000 下限**（太近也隐藏）；#113598 共享 7 入边；`SymbolSize` 是 Vector 占 3 个 dword；`UICadreDrawer` 是外框不是文字；顶层 0 入边不可当僵尸 |

---

## 1. 它做什么 / 不是什么

### 1.1 在 3D 标签系统中的位置

| 类 | 实例数 | 标签对象/参照系 | 与 TMountainLabelDescriptor 的差别 |
|---|---:|---|---|
| **TMountainLabelDescriptor** | **1**（#113604） | `LabelReferentiel → TLabelTransformationComposition #113602`（`MountainLabelReferentiel`） | 本类：13 字段；多 `UICadreDrawer`、`MinDistance`、`SymbolSize`、`SymbolBorderSize`；与 City 共享 manager/drawer/段落样式/部分 transform |
| `TCityLabelDescriptor` | 2（#113594/#113600） | → `TLabelTransformationComposition #113590`（`CityLabelReferentiel`） | 9 字段；无 MinDistance/Symbol*/UICadreDrawer；2 套 TextStyle（16 白 / 20 灰渐变+描边）、MaxDistance 340000 / 2^31 |
| `TFeedbackLabelDescriptor` | 5 | → `TModernWarfareLabelTransformation #113607` | 11 字段；屏幕反馈浮字；有 TotalTime/FadeIn/OutTime/InitialOffset/FinalOffset/UseInputColor；**无** Camera/MaxDistance/FadeTime |
| `TDebugLabelDescriptor` | 4 | 3 个 TModernWarfare + 1 个 composition #113489 | top=False；10 字段；`Typeface`（不是 TextTypeface）；无 Camera/FadeTime/MaxDistance |
| `TRuseChronoLabelDescriptor` | 4 | → composition #18604 / #18609 | 计时标签；有 `FadeDuration`（不是 FadeTime）、`VisibilityRange`、`OpacityControlByFloat`；无 Camera/MaxDistance |

C++ 侧（RTTI 实测）：descriptor 基链 8 项 `TMountainLabelDescriptor → TText3DDescriptorAbstract → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`；实例 5 项 `TMountainLabelInstance → TText3DInstanceAbstract → TDeprecatedLabelInstance → TWeakAndRefCountable → TSafeCountable`。`TDeprecatedLabelInstance` 的 “Deprecated” 提示这是旧标签系统，**是否仍启用未实测**。

### 1.2 不是什么

- **不是单位模块**：T-34 `#19914` 的 OREF 前向闭包 295 对象 ∩ 本类 12 对象闭包 = 0；全库没有 `TUnite*`/`TModule*` 字段指向本类或闭包。不要从 `/unit` 的 Modules 表找它。
- **不是 TGfxDescriptor**：基链是 `TText3DDescriptorAbstract`；没有 UI3DLayer/TextureDrawer 等字段。闭包里也没有 `TGfxDescriptor`。
- **不是文字/坐标数据**：13 个字段无 `WideString` / `TableString` / `LocalisationHash` / 坐标；无法在这里改“山名”文字或位置。
- **不是 `TLabelTransformationComposition` 本身**：本类只有 `LabelReferentiel` 指针；4 步参数在 `#113602` 的 `Transformations` 子对象里。
- **不是 City 的那套**：共享 Manager/Drawer/ParagraphStyle/Camera token/部分 transform，但 `TextStyle`、composite、`PostTranslate`、`UICadreDrawer`、距离带、外框都是山独有的。
- **不是 TFeedback / TDebug / TRuseChrono**：它们走 `TModernWarfareLabelTransformation` 或其它 composition，不使用本类这份 `#113602`；不要混字段（FadeInTime/FadeOutTime、TotalTime、FadeDuration、VisibilityRange 等都不在本类）。
- **不是“唯一实例 = 只有一个对象”之外的含义**：全 VFS 也真的只有 everything 的 1 个 `TMountainLabelDescriptor`；但 `TUICadreDrawer` 类在 `userinterface.ndfbin` 另有 2 个局部实例，与本类无关。

### 1.3 对象图（全部对象 id 与共享面）

```text
TMountainLabelDescriptor #113604 (class 259, top=True, 0 入边, 13 fields)
 ├─ LabelManager      → TLabelManager #113595 (top=True)        入边 3: #113594,#113600,#113604
 │    ├─ SceneForCallbacks raw1  → IMPR[1] $/M3D/Scene/JustAfterShadingScene → scene.ndfbin #11 TScene3D
 │    ├─ Camera           raw3  → IMPR[3] $/M3D/Scene/CameraPrincipale → scene.ndfbin #1 TCameraWithMover
 │    └─ SortLabelsMode = 1
 ├─ LabelDrawer       → TLabelDrawer #113596 (top=True)         入边 3: #113594,#113600,#113604
 │    ├─ RenderLayersManager → TLabelRenderLayersManager #113599 (top=True)   入边 2: #113596,#113605
 │    │    ├─ RenderLayerArray raw201 → IMPR[201] $/M3D/Scene/Scene_3D_Principale/LayerArray_Labels
 │    │    │                          → scene.ndfbin #137 TRenderLayerArray {_ShortDatabaseName='LayerArray_Labels'}
 │    │    └─ Camera           raw3  → IMPR[3] $/M3D/Scene/CameraPrincipale → scene.ndfbin #1
 │    └─ ShaderDescriptorTextureColorOverlay raw200 → IMPR[200]
 │         $/M3D/Shader/MaterialInterface2D_BlendOverlay_CompensatePostprocess → shaders.ndfbin #416 TShaderDescriptor
 ├─ LabelReferentiel  → TLabelTransformationComposition #113602 (top=True; _ShortDatabaseName='MountainLabelReferentiel') 入边 1
 │    ├─ [0] TLabelTransformFaceCam #113591 {Camera raw3}                         入边 2: #113590,#113602
 │    ├─ [1] TLabelTransformPixelConstant #113592 {Camera raw3, Scene2D raw192}  入边 2: #113590,#113602
 │    │       Scene2D raw192 → IMPR[192] $/M3D/Scene/Scene_2D_Interface → scene.ndfbin #776 TSceneInterface2D
 │    ├─ [2] TLabelTransformPostTranslate #113603 {Translation=(0,0,100)}         入边 1: #113602
 │    └─ [3] TLabelTransformScaleAsInterface #113494 {}                         入边 3: #113489,#113590,#113602
 ├─ UICadreDrawer      → TUICadreDrawer #113605 (top=False)       入边 1: #113604
 │    ├─ CartoucheMaterial raw203 → IMPR[203]
 │    │    $/M3D/Shader/MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess
 │    │    → shaders.ndfbin #960 TMeshMaterial (MaterialPasses→#958 TShaderDescriptor
 │    │         _ShortDatabaseName='ShaderDescriptor_CartoucheText3DBordureDefined')
 │    └─ RenderLayersManager → #113599
 ├─ TextTypeface       raw202 → IMPR[202] $/M3D/Typefaces/Typeface3D_Default_CompensatePostProcess
 │                             → typefaces.ndfbin #28 TTypefaceProxy → #15 TFreeType3DSimulatedTypeface
 ├─ TextStyle          → TTextStyle #113606 (top=False)           入边 1: #113604
 │                        {FontSize=16, ColorUp=(170,200,200,255), ColorBottom=(128,128,128,255),
 │                         ColorStroke=(0,0,0,255), Stroke=True}   # AllowSmallFont 缺省
 ├─ ParagraphStyle     → TParagraphStyle #113598 (top=False)      入边 7: #113594,#113600,#113604,#113611,#113613,#113615,#113617
 │                        {Alignment=1}                           # VerticalAlignment 缺省
 ├─ Camera             raw3 → IMPR[3] $/M3D/Scene/CameraPrincipale → scene #1 TCameraWithMover
 ├─ FadeTime           = 0.5
 ├─ MinDistance        = 6000.0
 ├─ MaxDistance        = 270000.0
 ├─ SymbolSize         = (15.0, 13.0, 0.0)
 └─ SymbolBorderSize   = 1.0
```

> 闭包 = 12 个对象 / 12 条 OREF 边（含自身）。直接 OREF 6 条 + `#113602` 的 4 条 + `#113596→#113599` + `#113605→#113599`。另有 11 个 import 字段引用、7 个不同 raw slot（1/3/192/200/201/202/203）。

### 1.4 native 生命周期（静态）

1. **描述符类**：`TMountainLabelDescriptor` class 索引 259；类名串 `0x19dfc14`；类描述符全局 `0x20545e4`；lazy-init `0xe7f190` 分配 `0xac` B class descriptor → `0x54f140`（name `0x19dfc14`、ctor `0xe80c00`、size `0x48`、base `[0x2057de8]`）；注册 wrapper `0xe81240` → 字段注册 `0xe81620`（13 条）。descriptor vtable `0x19dfbe8`（11 项，末项 `vtable[10]=0xe7ed90`）。ctor `0xe80c00` 设 vtable 并清零 `+0x0c..+0x44` 共 15 dword（13 字段，其中 `SymbolSize` 占 3 dword）。
2. **实例工厂**：`vtable[10] 0xe7ed90` 用 `0x529070` 分配 `0x100` 字节 → 调 ctor `0xe7cbb0` 建 **TMountainLabelInstance**（instance vtable `0x19dfbbc`，10 项）。构造函数把 descriptor 指针存 `[inst+0x70]`；把 `desc+0x0c` 的 LabelManager 交基类 `0xe5e7e0`；读 `desc+0x2c FadeTime` 调 `0x7c5640` 初始化 `inst+0xe0` 计时器；把 `desc+0x1c/+0x20/+0x24` 三个文字指针交 `0xe3d940`；拷贝 4×4 矩阵到 `inst+0x20..0x5f`；末尾 `0xe660e0(1)` SetActive(true) 并注册进 #113595。
3. **update**：instance `vtable[3] = 0xe7f9e0`（每帧由 TLabelManager 的 IExecutor 列表调用）。其流程见 §4.3。

---

## 2. 数据画像

### 2.1 类声明（13 个声明属性，按 NDF 声明顺序）

| # | prop id | 属性 | NDF 类型 | native offset | 填充 | 唯一实例值 |
|---:|---:|---|---|---|---|---|
| 1 | 1480 | `LabelManager` | ObjectReference | 0x0c | 1/1 | → TLabelManager #113595 |
| 2 | 1481 | `LabelDrawer` | ObjectReference | 0x10 | 1/1 | → TLabelDrawer #113596 |
| 3 | 1482 | `LabelReferentiel` | ObjectReference | 0x14 | 1/1 | → TLabelTransformationComposition #113602 |
| 4 | 1483 | `UICadreDrawer` | ObjectReference | 0x18 | 1/1 | → TUICadreDrawer #113605 |
| 5 | 1484 | `TextTypeface` | TransTableReference（旧名；实为 **IMPR import**） | 0x1c | 1/1 | raw u32 202 → `IMPR[202]` `$/M3D/Typefaces/Typeface3D_Default_CompensatePostProcess` |
| 6 | 1485 | `TextStyle` | ObjectReference | 0x20 | 1/1 | → TTextStyle #113606 |
| 7 | 1486 | `ParagraphStyle` | ObjectReference | 0x24 | 1/1 | → TParagraphStyle #113598 |
| 8 | 1487 | `Camera` | TransTableReference（旧名；实为 **IMPR import**） | 0x28 | 1/1 | raw u32 3 → `IMPR[3]` `$/M3D/Scene/CameraPrincipale` |
| 9 | 1488 | `FadeTime` | Float32 | 0x2c | 1/1 | 0.5 |
| 10 | 1489 | `MinDistance` | Float32 | 0x30 | 1/1 | 6000.0 |
| 11 | 1490 | `MaxDistance` | Float32 | 0x34 | 1/1 | 270000.0 |
| 12 | 1491 | `SymbolSize` | Vector (3 float) | 0x38（+0x3c, +0x40） | 1/1 | (15.0, 13.0, 0.0) |
| 13 | 1492 | `SymbolBorderSize` | Float32 | 0x44 | 1/1 | 1.0 |

- 类索引 **259**（0-based）；**1 个实例 #113604**，`top=True`，对象偏移 `0x107b73c`；**0 个** `ClassNameForDebug`、**0 个** `_ShortDatabaseName`；EXPR 15,874 项里也没有 #113604 路径。
- 唯一实例恰有 13 个属性、无缺省、无越界 → **13/13 fill=1.0**。与 `data/reports/schema_reference.json` 的 `objects=1`、13 个 prop 的 `used=1,total=1,fill=1.0` 一致。
- `schema_reference` 的 13 行按属性名字排序（Camera、FadeTime、…），不是声明顺序；**`docs/UNIT_SCHEMA.md` L563 只列了 6 个 key 字段（缩写，不是完整清单）**：Camera, FadeTime, LabelDrawer, LabelManager, LabelReferentiel, MaxDistance（缺 UICadreDrawer、TextTypeface、TextStyle、ParagraphStyle、MinDistance、SymbolSize、SymbolBorderSize）。
- 严格 schema：本类只能写这 13 个属性，不能加 Translation/Camera(孩子)/Transformations 等别的类字段。

### 2.2 唯一实例 #113604 全值

| 字段 | 值 |
|---|---|
| class / top / props | TMountainLabelDescriptor / top=True / 13 |
| LabelManager | → TLabelManager #113595 |
| LabelDrawer | → TLabelDrawer #113596 |
| LabelReferentiel | → TLabelTransformationComposition #113602（`MountainLabelReferentiel`） |
| UICadreDrawer | → TUICadreDrawer #113605 |
| TextTypeface | raw u32 202 → `IMPR[202]` `$/M3D/Typefaces/Typeface3D_Default_CompensatePostProcess` |
| TextStyle | → TTextStyle #113606 |
| ParagraphStyle | → TParagraphStyle #113598 |
| Camera | raw u32 3 → `IMPR[3]` `$/M3D/Scene/CameraPrincipale` |
| FadeTime | 0.5 |
| MinDistance | 6000.0 |
| MaxDistance | 270000.0 |
| SymbolSize | (15.0, 13.0, 0.0) |
| SymbolBorderSize | 1.0 |

### 2.3 闭包内其它对象的全值

| id | 类 | top | 属性 |
|---:|---|---|---|
| 113602 | TLabelTransformationComposition | True | `_ShortDatabaseName='MountainLabelReferentiel'`；`Transformations=[#113591,#113592,#113603,#113494]` |
| 113591 | TLabelTransformFaceCam | False | `Camera` raw 3 → IMPR[3] CameraPrincipale |
| 113592 | TLabelTransformPixelConstant | False | `Camera` raw 3 → CameraPrincipale；`Scene2D` raw 192 → IMPR[192] `$/M3D/Scene/Scene_2D_Interface` |
| 113603 | TLabelTransformPostTranslate | False | `Translation` = (0.0, 0.0, 100.0) |
| 113494 | TLabelTransformScaleAsInterface | False | 0 属性 |
| 113595 | TLabelManager | True | `SceneForCallbacks` raw 1 → IMPR[1] `$/M3D/Scene/JustAfterShadingScene`；`Camera` raw 3 → CameraPrincipale；`SortLabelsMode=1` |
| 113596 | TLabelDrawer | True | `RenderLayersManager→#113599`；`ShaderDescriptorTextureColorOverlay` raw 200 → IMPR[200] `$/M3D/Shader/MaterialInterface2D_BlendOverlay_CompensatePostprocess` |
| 113599 | TLabelRenderLayersManager | True | `RenderLayerArray` raw 201 → IMPR[201] `$/M3D/Scene/Scene_3D_Principale/LayerArray_Labels`；`Camera` raw 3 → CameraPrincipale |
| 113605 | TUICadreDrawer | False | `CartoucheMaterial` raw 203 → IMPR[203] `$/M3D/Shader/MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess`；`RenderLayersManager→#113599` |
| 113606 | TTextStyle | False | `FontSize=16.0`；`ColorUp=(170,200,200,255)`；`ColorBottom=(128,128,128,255)`；`ColorStroke=(0,0,0,255)`；`Stroke=True`；**`AllowSmallFont` 缺省** |
| 113598 | TParagraphStyle | False | `Alignment=1`；**`VerticalAlignment` 缺省** |

### 2.4 值分布 / 共享

- **唯一实例值分布**：13 个字段各 1 个值（见 §2.2）；`TextStyle`、`UICadreDrawer`、`#113602`、`#113603`、`#113606` 都只有本实例使用（入边 1）。
- **共享对象（入边数）**：

| 对象 | 类 | 入边 | 引用者 |
|---|---|---:|---|
| #113595 | TLabelManager | 3 | #113594、#113600、#113604 |
| #113596 | TLabelDrawer | 3 | #113594、#113600、#113604 |
| #113598 | TParagraphStyle | 7 | #113594、#113600、#113604、#113611、#113613、#113615、#113617 |
| #113591 | TLabelTransformFaceCam | 2 | #113590、#113602 |
| #113592 | TLabelTransformPixelConstant | 2 | #113590、#113602 |
| #113494 | TLabelTransformScaleAsInterface | 3 | #113489、#113590、#113602 |
| #113599 | TLabelRenderLayersManager | 2 | #113596、#113605 |
| #113602 | TLabelTransformationComposition | 1 | #113604 |
| #113603 | TLabelTransformPostTranslate | 1 | #113602 |
| #113605 | TUICadreDrawer | 1 | #113604 |
| #113606 | TTextStyle | 1 | #113604 |

- 全库计数旁证：`name=FadeTime` 3 个（#113594/#113600/#113604 均 0.5）；`name=MaxDistance` 3 个（#113594=340000、#113600=2147483648、#113604=270000）；`SymbolSize`/`SymbolBorderSize`/`UICadreDrawer`/`CartoucheMaterial` 各只有 1 个；`name=MinDistance` 除本类 6000 外，还在 **TUniteBehaviourDescriptor 372 个（都是 10.0）**，属单位行为参数，**无关**。
- 全库 `Camera` 字段（24 类 114 个）全部 raw 3；`TextTypeface` raw 202 全库用 2 次（本实例 + City #113600）。
- **入边 = 0**：对 126,019 对象全部属性值（含 List/MapList/Map 的 key+value）递归扫 ObjectReference，命中 #113604 的边 0；也不在 List/Map 容器中；0 条 import 路径指向它。
- **T-34 不可达**：Unit_T34_85M #19914（TUniteAuSolDescriptor）的 OREF 前向闭包 295 对象 / 420 边，与本类 12 对象闭包交集 0。
- **全 VFS**：2,664 个 `.ndfbin` 全扫（0 解析失败，约 8.4s）→ 含 `TMountainLabelDescriptor` 类的只有 `pc\ndf\patchable\gfx\everything.ndfbin`（1 实例 #113604）。无地图局部实例。`TUICadreDrawer` 在 `userinterface.ndfbin` 另有 #33/#34 两个局部实例（不属本链）；`TLabelTransformationComposition` 分布 48 个文件（everything 有 5 个）。

---

## 3. IMPR 引用重解（E-001）——本档最关键的更正

`0x09 + 0xAAAAAAAA + u32` 是 **import 引用（IMPR）**，不是 TRAN 下标；旧 `core/ndf.py`/`ndf_explore.py`/`schema_reference.json` 把 `n.trans[slot]` 当值显示，导致本类与邻居出现大量“名字像 FX/导弹特效”的荒谬名。按 `WRG-Patcher` 源码（`NativeValueLayout.h` L94–99、`DocumentReader.h` L35–36、`ReferenceTree.h` L88–117），IMPR 是 ReferenceTree：

```text
节点：u32 token, u32 slot, u32 childCount, childCount × u32 relative offsets（相对 node+12）
tok = n.trans[token] → 拼路径；slot 非 0xFFFFFFFF → 该 import slot 的路径
```

### 3.1 闭包内 7 个 import slot 的真实目标

| slot | 路径（IMPR） | 目标文件 / 对象 | 出现在（本闭包） | 旧 `n.trans[slot]` 误名 |
|---:|---|---|---|---|
| 1 | `$/M3D/Scene/JustAfterShadingScene` | scene.ndfbin #11 `TScene3D` | #113595.SceneForCallbacks | `M3D` ❌ |
| 3 | `$/M3D/Scene/CameraPrincipale` | scene.ndfbin #1 `TCameraWithMover` → #2 `TCameraDataRecordRTTI` | #113604、#113595、#113599、#113591、#113592 的 Camera | `DefaultWorld` ❌ |
| 192 | `$/M3D/Scene/Scene_2D_Interface` | scene.ndfbin #776 `TSceneInterface2D` | #113592.Scene2D | `Fx_Deplacement_Boat_Front` ❌ |
| 200 | `$/M3D/Shader/MaterialInterface2D_BlendOverlay_CompensatePostprocess` | shaders.ndfbin #416 `TShaderDescriptor` | #113596.ShaderDescriptorTextureColorOverlay | `PropulsionOn_Missile_Selector` ❌ |
| 201 | `$/M3D/Scene/Scene_3D_Principale/LayerArray_Labels` | scene.ndfbin #137 `TRenderLayerArray`（_ShortDatabaseName=`LayerArray_Labels`） | #113599.RenderLayerArray | `PropulsionOff_Missile_Selector` ❌ |
| 202 | `$/M3D/Typefaces/Typeface3D_Default_CompensatePostProcess` | typefaces.ndfbin #28 `TTypefaceProxy` → #15 `TFreeType3DSimulatedTypeface` | #113604.TextTypeface（另 City #113600） | `FX_Tir_bombe` ❌ |
| 203 | `$/M3D/Shader/MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess` | shaders.ndfbin #960 `TMeshMaterial` → #958 `TShaderDescriptor`（_ShortDatabaseName=`ShaderDescriptor_CartoucheText3DBordureDefined`） | #113605.CartoucheMaterial | `SFX_Tir_CanonAP_1_Instant_01` ❌ |

> 全部 7 条都跨文件落到**类型/名字语义完全自洽**的对象：CameraPrincipale、Scene_2D_Interface、LayerArray_Labels、Font3D、Material…CartoucheText3DBordureDefined、MaterialInterface2D_BlendOverlay。这本身就是 E-001 正确、旧显示错误的强证据。**不要再引用旧 TRAN 名来做语义推理或写回。**

### 3.2 跨文件目标的内容抽样

- **scene #1 TCameraWithMover**（3 字段）→ `InitialDataRecord` #2 `TCameraDataRecordRTTI`：`Position=(-1.01,-1.01,200000)`、`Direction=(0.70710677,0.70710677,0)`、`Up=(0,0,1)`、`Fov=0.78539824`、`FrontClipping=1000`、`BackClipping=5000000`、`Aspect=1`；`LockMoveCommandName='Camera::Stop'`、`UnlockMoveCommandName='Camera::Unlock'`。
- **scene #776 TSceneInterface2D**（6 字段）：`SceneFournisseurList=[#779]`、`RenderLayers` 29 项、`_ShortDatabaseName='Scene_2D_Interface'`、`WorldToObserve→#10 TWorld3D`、`RenderType` raw 1、`PreserveRatioForViewPort2D=True`。
- **scene #137 TRenderLayerArray**（1 字段）：`_ShortDatabaseName='LayerArray_Labels'`。
- **scene #11 TScene3D**（3 字段）：`SceneFournisseurList=[#25 TSceneChooser]`、`_ShortDatabaseName='JustAfterShadingScene'`、`RenderType` raw 1。
- **shaders #960 TMeshMaterial**（2 字段）：`MaterialPasses→#958 TShaderDescriptor`（`_ShortDatabaseName='ShaderDescriptor_CartoucheText3DBordureDefined'`）、`AutoSubstitutions=None`。
- **shaders #416 TShaderDescriptor**（7 字段）：`VSFileName=364`、`FSFileName=365`、`GenericFunctionSubstitutions` 2 项、`RenderState→#77`、`ShaderSortValueWithinRenderLayer=3.0`、`AllowedVertexTypes` 2 项，短名 = `MaterialInterface2D_BlendOverlay_CompensatePostprocess`。
- **typefaces #28 TTypefaceProxy** → `DefaultTypeface→#15 TFreeType3DSimulatedTypeface`：`Material` raw 7 → `$/M3D/Shader/MaterialText_Text3D_CompensatePostProcess`；`MaterialStroke` raw 8 → `…MaterialText_Text3D_Stroke_CompensatePostProcess`；`GlyphSlotsHandler→#2 TGlyphSlotsHandler`（`Techno=1`，`FreeTypeGenerator` raw → `$/M3D/Fonts/MainFont`）；`SecondaryGlyphSlotsHandlers=[#3, #4]`（`$/M3D/Fonts/AsiaFont`、`$/M3D/Fonts/KoreanFont`）。

### 3.3 旧档的错句撤销

- `TCityLabelDescriptor`、`TLabelDrawer`、`TLabelManager`、`TLabelRenderLayersManager`、`TLabelTransformFaceCam`、`TLabelTransformPixelConstant`（已改）、`TLabelTransformPostTranslate` 等深档里凡是把上述 slot 写成 `TRAN[n] <名字>` 并据此说“名字对不上/可能失效/跨用途”的句子：**按 E-001 与 §3.1 重读**。其中 `TLabelRenderLayersManager.RenderLayerArray` 的旧名 `PropulsionOff_Missile_Selector` 曾被怀疑“可能遗留/失效”，实际 IMPR[201]=`LayerArray_Labels`→scene `TRenderLayerArray #137`，**怀疑撤销**。
- `TLabelTransformPixelConstant` 深档已按 E-001 改成 Camera=`$/M3D/Scene/CameraPrincipale`、Scene2D=`$/M3D/Scene/Scene_2D_Interface`；本档沿用其结论。
- `docs/NDF_DATA_GRAMMAR.md` L58/L80 的 “TransTableReference（TRAN 下标）” 也是旧工具口径；严格 schema/稀疏/弱类型引用部分仍成立。

---

## 4. EXE 静态证据

数据：`data/orig/WarGame3.exe.orig`（SHA-256 `FE70…ECDE`），pefile + capstone 只读；无游戏启动。

### 4.1 类、注册、vtable、RTTI

| 项 | 值 |
|---|---|
| 类名串 VA | `0x19dfc14` |
| 类描述符全局 | `0x20545e4`（10 个引用点：0xe7d3a7、0xe7df37、0xe7f1c2、0xe7f20b、0xe7f221、0xe80c26、0xe81623、0xe829c1 等） |
| lazy-init | `0xe7f190`（若 base `[0x2057de8]` 为空先 `0xf6f030`；分配 `0xac` 类描述符；`0x54f140(name 0x19dfc14, ctor 0xe80c00, size 0x48, base [0x2057de8], 0)`） |
| 注册 wrapper / 表 | `0xe81240`；注册表项 `0x1dbb944`（`0,0,1,0xe7f190,0xe81240`） |
| 字段注册 | `0xe81620`（由 wrapper 以 `0x56d3c0` 注册；13 条） |
| descriptor ctor / size | `0xe80c00` / `0x48` B |
| descriptor vtable | `0x19dfbe8`：`0xe7df00, 0x5690b0, 0xe829c0, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0x5a0f10, 0x55d5d0, 0x563b90, 0xe7ed90` |
| base | `[0x2057de8]`（`TText3DDescriptorAbstract`） |
| descriptor RTTI | TD `0x1f2a040`；COL `0x1bec634`；CHD `0x1bec648`；8 基类（见 §1.1） |
| instance RTTI | TD `0x1f2a070`；COL `0x1bec698`；CHD `0x1bec6ac`；5 基类（见 §1.1） |
| instance vtable | `0x19dfbbc`：`0xe7df80, 0x671b00, 0xddadd0, 0xe7f9e0, 0xddcfe0, 0xddcc10, 0xdf0810, 0x4d7ea0, 0xdf0c30, 0x4de3b0` |
| instance ctor / factory | `0xe7cbb0` / descriptor `vtable[10] 0xe7ed90`（alloc `0x100` B via `0x529070`；call ctor） |
| instance update | `0xe7f9e0` = vtable[3] |

### 4.2 字段注册表（13 条，覆盖全部声明属性）

| offset | 字段 | prop_id | 注册 helper | 字段名串 VA | 代码读点（live read） |
|---|---:|---:|---|---|---|
| 0x0c | LabelManager | 1480 | 0xdd2b20 | 0x19d1560 | ctor 0xe7cbb0 → 基类 0xe5e7e0；末尾 0xe660e0(1) 注册进 #113595 |
| 0x10 | LabelDrawer | 1481 | 0xdd2aa0 | 0x19d1570 | update 0xe7fc56：[desc+0x10]→[eax+0x14] RLM→0xe63130 / 0xe63520 |
| 0x14 | LabelReferentiel | 1482 | 0x94ec80 | 0x19903bc | update 0xe7fc41 [desc+0x14]→0xe7fc47 call [vtable+0x28] |
| 0x18 | UICadreDrawer | 1483 | 0xe51000 | 0x19dd1c8 | update 0xe7fd6f [desc+0x18]→this，0xe7fd7d call 0xf83b60 |
| 0x1c | TextTypeface | 1484 | 0x94ed80 | 0x19d157c | ctor 0xe7cc8e/0xe7cc96 与 +0x20/+0x24 一起 → 0xe3d940 |
| 0x20 | TextStyle | 1485 | 0x794300 | 0x19903dc | ctor → 0xe3d940；update 0xe7fd11 [desc+0x20]→[eax+0x28]→0xf83b60 |
| 0x24 | ParagraphStyle | 1486 | 0x94ed00 | 0x19903e8 | ctor 0xe7cc91 → 0xe3d940 |
| 0x28 | Camera | 1487 | 0x6e7ec0 | 0x193b5cc | update 0xe7fa34 [desc+0x28]；0xe7fa37/3f/47 读 [eax+0x188]/[0x18c]/[0x190] |
| 0x2c | FadeTime | 1488 | 0x544860 | 0x19d15a4 | ctor 0xe7cc0f [desc+0x2c] → 0xe7cc1d call 0x7c5640（inst+0xe0 timer） |
| 0x30 | MinDistance | 1489 | 0x544860 | 0x19b77d0 | update 0xe7faa7；0xe7faac comiss → ja 0xe7fac7 |
| 0x34 | MaxDistance | 1490 | 0x544860 | 0x19d3038 | update 0xe7faa1 comiss → ja 0xe7fac7 |
| 0x38 | SymbolSize | 1491 | 0x544c60 | 0x19dfc30 | update 0xe7fb27 取指针；0xe7fb36 读 y；0xe7fd77 作为 arg 传 0xf83b60 |
| 0x44 | SymbolBorderSize | 1492 | 0x544860 | 0x19dfc3c | update 0xe7fd5b；0xe7fd77 作为 float arg 传 0xf83b60 |

ctor `0xe80c00` 把 `+0x0c..+0x44` 15 个 dword 全清零；`SymbolSize` 在 0x38/0x3c/0x40 占 3 个 dword，故 15 dword = 13 属性，无隐藏字段。

### 4.3 update `0xe7f9e0` 的完整字段读点（静态）

```text
0xe7fa29 ecx = [esi+0x70]                    ; descriptor
0xe7fa34 eax = [desc+0x28]                   ; Camera
0xe7fa37 / 3f / 47 读 [eax+0x188],[+0x18c],[+0x190]   ; 相机位置
0xe7fa52..0xe7fa9d : label 矩阵平移 [esi+0x50..0x58] 与相机位置作差 → 平方和 → sqrtss  ; dist
0xe7faa1 comiss xmm1,[ecx+0x34] ; 0xe7faa5 ja 0xe7fac7          ; dist > MaxDistance → 外
0xe7faa7 movss xmm0,[ecx+0x30]  ; 0xe7faac comiss xmm0,xmm1     ; MinDistance vs dist
0xe7faaf ja 0xe7fac7                                            ; dist < MinDistance → 外
0xe7fab1 cmp byte [esi+0xf8],0 ; 0xe7faba.. call 0x7cbe30       ; 带内且非某标志 → 内方向
0xe7fac7 call 0x7cd5b0                                          ; 外方向
0xe7fad2 call 0x7ca390                                          ; 计时器值（alpha 0..1 候选）
0xe7fb1a comiss xmm1,[0x194be7c] ; jbe 0xe7fd82                  ; ≤ 1/255 → 整段绘制跳过
--- 以下只在 alpha > 1/255 时 ---
0xe7fb27 lea eax,[esi+0x70] ; add eax,0x38                    ; &SymbolSize
0xe7fb36 movss xmm0,[eax+4]                                   ; y = 13.0
0xe7fb3b addss xmm0,[0x19c9268]=7.0 ; 0xe7fb46 xorps [0x194b0b0]=-0.0   ; → -(13+7)
0xe7fb63..0xe7fc38 用该值调整 [edi+0x2c..0x38]（edi=esi+0x74）4-float 矩形并 clamp
0xe7fc41 ecx = [desc+0x14] ; 0xe7fc47 call [eax+0x28]           ; LabelReferentiel.apply(&matrix)
0xe7fc56 eax = [desc+0x10] ; 0xe7fc5a ecx=[eax+0x14]             ; LabelDrawer → RLM
0xe7fc5d call 0xe63130 ; 0xe7fc72..0xe7fc7b 再取 RLM → 0xe63520   ; 组绘制数据
0xe7fd11 eax=[desc+0x20] ; 0xe7fd14 eax=[eax+0x28]              ; TextStyle → 某个指针 → 存 [ebp-0xf4]
0xe7fd5b movss xmm0,[ecx+0x44]                                  ; SymbolBorderSize
0xe7fd6f ecx = [desc+0x18]                                      ; UICadreDrawer（this）
0xe7fd77 push [ebp-0xf8]=&SymbolSize ; 0xe7fd7d call 0xf83b60    ; 外框 helper
0xe7fd82..0xe7fd9f 收尾
```

**可见带结论**：`dist > MaxDistance` 或 `MinDistance > dist` 都走向 `0x7cd5b0`；只有 `MinDistance ≤ dist ≤ MaxDistance` 才留在带内并走 `0x7cbe30`。两处比较都用 `ja`（大于才跳；相等不跳）→ **边界值算可见**。这就是为什么本类多出的 `MinDistance=6000` 不能忽略：**镜头贴近到低于 6000 时山名也会淡出**（与 City 只有上限不同；未实机）。

`0x7c5640` 计时器初始化：`[timer+4]=duration`，`[timer+8]=1.0/max(duration,0.001)`；所以 FadeTime=0.0 不会除零（被钳到 0.001）。
`0x1960538=255.0`、`0x194be7c=1/255`：`alphaByte = (int)(timer*255 + 0.5)` 与 `>1/255` 的绘制阈值一致。

### 4.4 外框 helper `0xf83b60`（以 UICadreDrawer 为 this）

- 调用来自 update `0xe7fd5b..0xe7fd7d`：`this=ecx=[desc+0x18] UICadreDrawer`；栈参数含 `&SymbolSize`、`float SymbolBorderSize`、`[TextStyle+0x28]` 的指针、`[inst+0x74]` 文本对象、`&matrix` 等。
- `0xf83b60` 开头 `0xf83be4` 调 `0xf7edd0` 时取 `[UICadreDrawer+0xc]`（CartoucheMaterial）与 `[UICadreDrawer+0x10]`（RenderLayersManager）→ 对应 `#113605.CartoucheMaterial` / `#113605.RenderLayersManager`。
- `0xf83ca1–0xf83cae`：`xmm0 = SymbolBorderSize`；`addss xmm0,[0x194b4d0]=2.0`；`divss xmm1,xmm0`；`0xf83cdb` `xmm2=[SymbolSize.x]`、`addss xmm2,xmm0`；`0xf83ceb` `xmm1=[SymbolSize.y]`、`addss xmm1,xmm0` → 用 `SymbolSize.x/y + (SymbolBorderSize + 2.0)` 扩框。
- 0xf83ca1 之前还读 `SymbolSize` 指针（`[ebx+8]`）的 x/y → **SymbolSize x、y 都用于外框**；z 未查到读取。
- 与 `TTextStyle.Stroke`/`ColorStroke`（文字描边）是两套：`SymbolBorderSize` 是**外框**参数，`UICadreDrawer.CartoucheMaterial` 是外框材质，不是文字材质。

### 4.5 构造器 `0xe7cbb0`（摘要）

- `0xe7cbdd call 0xe5e7e0`：以 caller 传入的 `&LabelManager`（源 desc+0x0c）调基类 ctor。
- `0xe7cbf7..0xe7cbf9`：`eax=[ebp+0xc]`; `eax=[eax]`; `[esi+0x70]=eax` → descriptor 指针。
- `0xe7cc0f movss xmm0,[eax+0x2c]`（FadeTime）→ `0xe7cc1d call 0x7c5640`（ecx=esi+0xe0，mode=2，arg3=0，arg1=FadeTime）。
- `0xe7cc33..0xe7cc7c`：把 16-float 矩阵拷到 `[esi+0x20..0x5f]`。
- `0xe7cc8b..0xe7cc99`：`desc+0x20/+0x1c/+0x24` 与一个局部槽 → `0xe3d940`（文字设置）。
- `0xe7ccf3 push 1; mov ecx,esi; call 0xe660e0` → SetActive(true) 并注册进 manager。
- 返回 `0xe7cd0a ret 0x10`。

---

## 5. 怎么用 / 怎么改

### 5.1 定位

1. **不是 `/unit` 可达**：T-34 的 295 对象闭包不等于本类闭包（交集 0）；不要在单位模块表/`TApparenceModelModuleDescriptor`/Depiction 链里找。
2. 在全局对象表按类 `TMountainLabelDescriptor` 或按 id `#113604` 打开；或从 `TCityLabelDescriptor` 的共享对象 `#113595/#113596/#113598/#113591/#113592/#113494` 点入再跳回 `#113602→#113604`（反向引用不存在，需手动 id）。
3. 唯一实例无名字、无 `ClassNameForDebug`、无 EXPR 路径 → 不能名字搜索。

### 5.2 安全、独立的改法（都属于本实例独享或本对象字段）

| 目的 | 改哪里 | 现值 → 建议实验值 | 说明 |
|---|---|---|---|
| 文字颜色/字号/描边 | `#113606` 的 5 个标量（1 入边，独占） | FontSize 16→24；ColorUp→品红；ColorBottom→青；Stroke True→False | **不用 clone**；`#113606` 只被本类用。想保留原值可 clone TTextStyle 再重指 `#113604.TextStyle` |
| 字体 | `#113604.TextTypeface` raw slot | 202 → 199（城市 #113594 的 typeface，需先核对 IMPR[199]） | 见 T-MOUNTAIN-08；写 raw u32/维护 IMPR，**不要**写 `FX_Tir_bombe` |
| 可见带 | `#113604.MinDistance` / `MaxDistance` | 6000→60000；270000→100000 | 两个并列条件，**太近/太远都不见**；单位未证 |
| 淡入淡出 | `#113604.FadeTime` | 0.5→3.0（再试 0.001/0） | 计时器时长，0 被 max(...,0.001) 钳制 |
| 外框大小/粗细 | `#113604.SymbolSize` / `SymbolBorderSize` | (15,13,0)→(30,26,0)；1.0→4.0/0.0 | SymbolSize.z 未查到读取；外框不是字体描边 |
| 外框材质 | `#113605.CartoucheMaterial` raw slot | 203 → 另一条有效 TMeshMaterial 路径 | #113605 只有本类用（1 入边）；先枚举 shaders.ndfbin 的 TMeshMaterial 导出 |
| 高度/变换 | `#113603.Translation` | z 100→0 / 1000 | #113603 与 #113602 都只有本类 1 入边；**不要重排** 4 步列表 |
| 段落对齐 | `#113604.ParagraphStyle` | 当前 #113598 Alignment=1 | #113598 共享 7 入边 → 必须 clone 再重指（§5.3） |
| 管理器/绘制器 | `#113604.LabelManager` / `LabelDrawer` | 当前 #113595 / #113596 | 共享 3 入边 → clone 再重指，且克隆后能否被注册未知（低优先） |

### 5.3 共享件 clone 配方

- **只改外观**：直接改 `#113606`；要保留原样式：clone `TTextStyle #113606`→`g_mtn_text`，改副本字段，`#113604.TextStyle=g_mtn_text`。
- **改外框**：`#113604.SymbolSize/SymbolBorderSize` 是本对象字段，直接改；`#113605` 唯一入边，可直接改 `CartoucheMaterial`；若要改 `#113605.RenderLayersManager`（→ 共享 `#113599`，2 入边），先 clone `#113599→g_rlm` 并重指 `#113605.RenderLayersManager`；或 clone `#113605→g_cadre` 并重指 `#113604.UICadreDrawer`。
- **改变换结构**：clone `#113602→g_mtn_ref`（复制 `_ShortDatabaseName='MountainLabelReferentiel'` 与 4 项 `Transformations`）；若改 `#113591/#113592/#113494` 任一，先 clone 它并替换 `g_mtn_ref.Transformations` 对应项；`#113604.LabelReferentiel=g_mtn_ref`。只改 `#113603.Translation.z` 可原地（它仅一条入边）；列表顺序不能重排。
- **改 ParagraphStyle**：clone `#113598→g_mtn_para`（只带 Alignment=1），改 Alignment，再把 `#113604.ParagraphStyle=g_mtn_para`。
- **改 LabelManager/LabelDrawer**：clone `#113595`/`#113596`，重指 `#113604` 的槽；克隆 manager 的 IExecutor 注册 / clone drawer 的自注册可能不会发生（未证，低优先）。
- **不要为了隔离 clone `#113604` 顶层描述符**（引擎是否按类枚举未知）；要测发现机制做 T-MOUNTAIN-07。
- 所有 import 字段（TextTypeface、Camera、CartoucheMaterial）写回 **raw u32 slot** 并维护 IMPR ReferenceTree；**不要写旧 TRAN 名、不要写 @id**。

### 5.4 改完回归

改山独享字段时：2 个城市标签、4 条反馈浮字、DebugIA 标签应无变化。若它们变了 → 说明改到了共享件（#113598/#113591/#113592/#113494/#113595/#113596/#113599）或同 token 的 Camera（但 Camera 值本身只是引用，改字段不会改别人；换 token 才是全局）。改动前备份 `everything.ndfbin`，一次只改一个字段。

---

## 6. 实验规格（全部 not_run；由 lead 统一测试通道执行）

| id | 内容 | 判读 |
|---|---|---|
| **T-MOUNTAIN-01** | 只改 `#113606` ColorUp/ColorBottom→品红（必要时 FontSize 16→24），进战略/3D 地图由近到远看哪些文字变色/变大；恢复后 Stroke True→False 或 TextTypeface 202→199。 | 只有山/地形文字变品红 → 标签可见且 #113606 独占；完全无变化 → 旧 TDeprecatedLabelInstance 系统未启用或 descriptor 未被枚举。 |
| **T-MOUNTAIN-02** | 只改 `MinDistance` 6000→60000（再 600000）；恢复后只改 `MaxDistance` 270000→100000；再设 Min=0、Max=1000000。固定镜头/画质/UI 缩放，记录何时出现/淡出。 | 预期：近于 Min 先消失、远于 Max 淡出；C 全距可见。若 Min 无效 → 与静态读点矛盾，要重查相机距离尺度/标签是否运行。 |
| **T-MOUNTAIN-03** | 只改 `#113604.FadeTime` 0.5→3.0（必要时把 MaxDistance 降到 100000 让阈值出现），跨阈值录屏/计时；再试 0.001/0.0 看瞬隐。 | 3.0 过渡应为 0.5 的约 6 倍；0 被 `max(v,0.001)` 钳制，不除零。无变化 → 计时器未用。 |
| **T-MOUNTAIN-04** | `SymbolSize (15,13,0)→(30,26,0)`；恢复后 `SymbolBorderSize 1.0→4.0`、再 0.0；可选 `#113605.CartoucheMaterial` raw 203→另一有效 TMeshMaterial 路径。固定镜头看外框。 | 框变大/变粗/材质变化 → 证明 UICadreDrawer+Symbol* 是外框；全无变化 → 外框未显示或字段不在该分支。 |
| **T-MOUNTAIN-05** | 共享 `#113598.Alignment 1→0`（或 2）看 2 city+山+4 feedback 是否一起动；恢复后 clone `#113598→g_mtn_para`，只把 `#113604.ParagraphStyle` 重指再改，验证隔离。 | 共享改全动；隔离后只有山名动；都不动 → Alignment 语义/在标签上的作用需重查。 |
| **T-MOUNTAIN-06** | 只改 `#113603.Translation.z 100→0`，再 →1000；看山名上下位移、city/debug 不动；可再 clone `#113602`/`#113603` 验证。 | 仅山名移位；若不动 → z 非屏幕位移或前序步骤另有作用。注意 E-002/E-003 的矩阵更正常式。 |
| **T-MOUNTAIN-07** | clone `#113604→g_mtn_extra`（13 字段原样或仅换 TextStyle 颜色），保留原实例，进战略地图看是否多出第二套山名/额外标签、崩溃或不生效。 | 多出→引擎按类枚举 top-level；无变化→按索引/固定入口/上限 1；加载失败→记录负结果并回滚。 |
| **T-MOUNTAIN-08** | 只改 `#113604.TextTypeface` raw 202→199（IMPR 先核对是 #113594 的 typeface），看字形；再试 194/204 或保留 202 改其 GlyphSlotsHandler。 | 字形/字重变 → 确认字体族；无变化但无崩溃 → 两字体相近或字段未生效。禁写旧 `FX_Tir_bombe`。 |

> 子 Agent 不启动游戏、不改 NDF；以上仅是实验规格。JSON 的 `tests` 字段有完整版。

---

## 7. 坑（Pitfalls）

1. **E-001**：本类 2 个 import + 闭包其余 9 个 import 全部不是 TRAN 下标。`schema_reference` 的 `samples` 旧名（`FX_Tir_bombe`、`DefaultWorld`、`PropulsionOn_Missile_Selector`、`PropulsionOff_Missile_Selector`、`M3D`、`Fx_Deplacement_Boat_Front`、`SFX_Tir_CanonAP_1_Instant_01`）全是误显示，不能据此做语义结论或写回。
2. **不是单位模块**：T-34 闭包交集 0；不要从 `/unit` Modules 找；全库无 unit/module 引用。
3. **0 入边/top-level/无名字**：不要当僵尸数据删；不要轻易 clone 顶层 descriptor；EXPR 也无路径。
4. **MinDistance 下限**：`dist < 6000` 也淡出，必须与 `MaxDistance` 一起构成 `[6000,270000]`；同名 `MinDistance` 在 TUniteBehaviourDescriptor（372×10.0）无关。
5. **共享面大**：`#113595`、`#113596` 各 3 入边，`#113598` 7 入边，`#113599` 2 入边，`#113591`/`#113592` 各 2 入边，`#113494` 3 入边。直接改会波及 City/Feedback/Debug。先 clone 再重指。
6. **`SymbolSize` 是 Vector（3 个 dword）**，不是 3 个字段；native ctor 清 15 dword 恰好覆盖 13 属性。x/y 用于外框（update 读 y；helper 读 x/y），z=0 未查到读取。
7. **`Symbol*`/`UICadreDrawer` 是外框**，不是文字描边；`TTextStyle.Stroke`/`ColorStroke` 是另一套（文字描边）。
8. **`TLabelDrawer.ShaderDescriptorTextureColorOverlay` raw 200** 解出为 `TShaderDescriptor`（不是贴图）；city/mountain update 都只读 `[drawer+0x14]` 的 RLM，没有找到 `[drawer+0x18]` 的读点 → 它的作用未证，不要期待改它必改山名外观。
9. **`RenderLayerArray` raw 201 不是“名字对不上”的遗留**：IMPR[201]=`LayerArray_Labels`→scene #137 `TRenderLayerArray`，旧怀疑撤销。
10. **FadeTime 是计时器时长**，不是 alpha/延迟；“秒”只是猜测；0 被 `max(v,0.001)` 限制；与 Feedback 的 FadeIn/OutTime 不同。
11. **距离单位未知**：raw÷74.2857=米只是从单位属性借来的候选（270000≈3.63km，6000≈80.8m）；标签相机可能不同尺度，未证。
12. **同一个 Camera slot 3 在 5 处用途不同**：descriptor（距离判定）、LabelManager（排序）、RLM（投影）、FaceCam（朝向）、PixelConstant（像素缩放）。别把“改 Camera 的效果”混为一谈；优先改 Min/MaxDistance。
13. **TextTypeface raw 202→`Typeface3D_Default_CompensatePostProcess`**，不是 `FX_Tir_bombe`；不是 .ttf；只是 import 路径引用；值同 City #113600 不等于改山影响城。
14. **import 写回必须保 raw slot/IMPR 树**；ObjectReference 才写 `@id`；Core `NdfEditor.set_scalar` 对 0xAAAAAAAA 没有正确语义。
15. **稀疏字段**：`#113606` 缺 `AllowSmallFont`、`#113598` 缺 `VerticalAlignment`；native 默认 0/False 候选，不是“没有样式”。Alignment=1 推测居中、VerticalAlignment=0 未证。
16. **全 VFS 唯一性只在 everything**：`TMountainLabelDescriptor` 无地图局部实例；`TUICadreDrawer` 在 userinterface #33/#34 另有类实例（别跨文件 id 互指）。
17. **`docs/UNIT_SCHEMA.md` L563 只有 6 个缩写 key 字段**，不是全部 13；以 NDF/schema_reference 为准。
18. **旧兄弟深档中 TRAN[n] 名句全部要重读**：见 §3.3 与 JSON `corrections_to_prior_dossiers`。

---

## 8. 未知 / 待验证

1. **山标签到底是什么、当前是否启用**：native 基链有 `TDeprecatedLabelInstance`；无文本/坐标/本地化字段；0 入边 top=True。需要 T-MOUNTAIN-01 实机确认是否显示、显示在战略地图还是别的 3D 视图。
2. **顶层发现/实例化机制**：按类枚举 top-level？固定 id/索引？clone 第 2 个 descriptor 会怎样（T-MOUNTAIN-07）。
3. **Min/MaxDistance 的单位**：6000 / 270000 是啥尺度；候选 raw÷74.2857=米（80.8m / 3.63km）未证。
4. **MinDistance 的精确视觉**：静态代码在 dist<Min 时走与 dist>Max 同一 0x7cd5b0 分支，应“太近也隐藏”；等号、淡入淡出曲线和方向未实机。
5. **FadeTime 是否秒**、0.5→3.0 的视觉比例、0 的钳制效果。
6. **SymbolSize/SymbolBorderSize 的最终几何**：完整 helper 公式（x/y 加 border+2.0 等）只逆到关键读点；z 是否永不参与；是否像素。
7. **UICadreDrawer 外框视觉**：CartoucheMaterial（#960 TMeshMaterial → #958 TShaderDescriptor 短名 `ShaderDescriptor_CartoucheText3DBordureDefined`）如何影响框；能否用 `SymbolBorderSize=0` 隐藏；helper 0xf83b60 全部几何未逆完。
8. **TLabelDrawer.ShaderDescriptorTextureColorOverlay（#416 TShaderDescriptor）** 的消费点：update 没读 `[drawer+0x18]`；是预载、遗留还是别处使用未知。
9. **文字内容**：山名从哪来（地形特征/本地化 hash/运行时字符串）？本类没有文本字段。
10. **字体多语言**：TextTypeface → TFreeType3DSimulatedTypeface 的 Main/Asia/Korean glyph handler 如何按字符选择；换 199/194/204 的效果。
11. **稀疏默认**：AllowSmallFont、VerticalAlignment 缺失=0/False 的加载语义与实际效果；Alignment=1 是否居中。
12. **TUICadreDrawer 的 userinterface 实例 #33/#34** 是否被别的 UI 使用，与 #113605 是否只有同名类关系。
13. **共享克隆效果**：克隆 #113595/#113596/#113598/#113591/#113592/#113494 后引擎是否正常初始化/注册（IExecutor、自注册）；T-MOUNTAIN-05/06 的隔离方案未实机。
14. **排序/遮挡**：TLabelManager.SortLabelsMode=1 的相机向量点积排序（#113595.Camera 是排序用，非距离阈值用）；LabelDrawer 的 IExecutor 字典 tick；已有其他深档，本档未实测。

---

## 9. 来源与复算

**数据/文档**

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_ERRATA.md` E-001（另 E-002/E-003 的数学更正）。
- `data/reports/schema_reference.json` → `TMountainLabelDescriptor`（objects=1，13 props，used=1/total=1/fill=1.0）。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…DC2C8`）只读全量复算；`data/orig/WarGame3.exe.orig`（SHA-256 `FE70…ECDE`）pefile+capstone 只读静态。
- `data/reports/vfs_index.json` + `NDF_Win_131544.orig` 解包 2,664 个 ndfbin 全扫（0 失败）。
- `docs/NDF_DATA_GRAMMAR.md` §1（严格 schema / 稀疏 / 弱类型引用；旧 TransTableReference 口径按 E-001 更正）。
- `docs/UNIT_SCHEMA.md` L563（6 个 key 字段缩写）；`docs/modules/00-overview.md` L66（raw÷74.2857=米候选）；`docs/UNIT_AUTHORING_GUIDE.md`（无标签条目）；`docs/modules/03-visual.md`（0 命中）。
- 兄弟深档：`TCityLabelDescriptor`、`TLabelTransformationComposition`、`TLabelTransformPostTranslate`、`TLabelTransformFaceCam`、`TLabelTransformPixelConstant`（已按 E-001 改）、`TLabelTransformScaleAsInterface`、`TLabelDrawer`、`TLabelManager`、`TLabelRenderLayersManager`、`TTextStyle`、`TParagraphStyle`、`TFeedbackLabelDescriptor`、`TDebugLabelDescriptor`、`TLabelTransformPreTranslate`、`TLabelTransformVerticalFollowView`、`TLabelTransformPostTranslateForArea`、`TLabelTransformFakePerspective`（对照）。
- 社区源码：`archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99、`DocumentReader.h` L35–36/L52、`ReferenceTree.h` L88–117（IMPR/EXPR）。
- 社区文档搜索：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md` 搜 MountainLabel/TMountainLabel/UICadreDrawer/SymbolBorderSize/TText3DDescriptor → **0 命中**；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285 只列现代 3D 浮标，未列 City/Mountain；全库 grep MountainLabel → 0。
- web_search 2026-12-22（`"TMountainLabelDescriptor" Wargame Red Dragon`、`Wargame Red Dragon "MountainLabelReferentiel"`、`Wargame Red Dragon NDF "UICadreDrawer" label`、`Eugen NDF "SymbolBorderSize" label`）→ **无直接命中**，仅通用 Wargame/NDF 页面。

**复算脚本（只读，`%TEMP%`）**

- `mountain_probe.py`：类/字段/全实例、IMPR/EXPR ReferenceTree、闭包/入边、slot 使用统计。
- `mountain_impr_targets.py` / `mountain_targets_dump.py`：用 `game_data.GameData()` 读 scene/typefaces/shaders.ndfbin、EXPR 反查、目标对象字段。
- `mountain_typeface.py`：typefaces.ndfbin IMPR（Material/MaterialStroke/GlyphSlotsHandler）。
- `mountain_rtti1..4.py` / `mountain_reg*.py` / `mountain_field*.py`：EXE RTTI / 类注册 / 字段注册反汇编。
- `mountain_inst1.py` / `mountain_upd.py` / `mountain_cadre.py`：ctor / update / 0xf83b60 反汇编。
- `mountain_check.py`：T-34 闭包 295/420 与交集 0；同名 MinDistance/FadeTime 分布。
- `mountain_scanall.py`：2,664 个 ndfbin 全扫（`%TEMP%\tlrm_ndf_all`，8.4s，0 errors）。
- `build_mountain_dossier.py`：生成本 JSON。

**核心数字**：everything 375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN；本类 1 实例 / 13 属性 / 13 fill / 12 对象闭包 / 12 OREF 边 / 11 import 引用 / 7 import slots / 0 入边；T-34 295 / 420 / 交集 0；全 VFS 2,664 文件。
