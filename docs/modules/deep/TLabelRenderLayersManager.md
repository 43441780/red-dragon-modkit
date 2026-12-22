# TLabelRenderLayersManager · 标签渲染层级管理器（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（everything 的结构/数量/全部取值/入边/共享 + EXE 的 RTTI、类工厂、构造器、字段注册、vtable、标签 update 调用链已只读复算；TRAN 名字→TRenderLayerArray 的运行时解析、显示效果与 46 个地图局部实例的作用未实机）
> 作者 `deep-labelrenderlayers` ｜ 更新 2026-12-22
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 30,258 top-level / 16,219 TRAN）＋ `data/reports/schema_reference.json` ＋ `data/orig/NDF_Win_131544.orig`（解包 2,664 个 `.ndfbin`：`scene.ndfbin`、`gamefx.ndfbin`、`userinterface.ndfbin`、46 个 `mapconstante.ndfbin` 等）＋ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；imagebase `0x400000`）只读静态分析。
> 机器可读版：[`data/modules/deep/TLabelRenderLayersManager.json`](../../../data/modules/deep/TLabelRenderLayersManager.json)
> **未启动游戏、未改 NDF、未改 EXE。** 复算脚本 `%TEMP%\tlrm_*.py`；只写本档案与同名 JSON。

---

## 0. 一句话 + 速览

**TLabelRenderLayersManager 是旧 TText3D 地图标签系统共用的“渲染层 + 投影相机”上下文**：everything 里只有 1 个 top 实例 `#113599`（top=True、无名字、无短名），只有 2 个声明属性且都是 TransTableReference——`RenderLayerArray=TRAN[201] PropulsionOff_Missile_Selector`、`Camera=TRAN[3] DefaultWorld`。它被 `TLabelDrawer #113596` 与 `TUICadreDrawer #113605` 的 `RenderLayersManager` 字段共用（全库恰 2 条入边，0 条 ObjectReference 出边，闭包只有自己）。EXE 里它派生自 `TUIRenderLayersManager_Deprecated`（native 大小 0x70，+0x28 RenderLayerArray、+0x6c Camera）：旧标签实例 update 用 **Camera 的 4×4 矩阵**做投影，按索引从 **RenderLayerArray** 取/建渲染层并把每个标签文本的三角形袋挂上去。它不存文字/坐标/颜色，不是单位模块，不在 T-34 闭包。

> **与“1 实例”有关的更正**：everything.ndfbin 里确实只有 `#113599` 这 1 个；但本安装的 46 个 `mapconstante.ndfbin` 各有 1 个 **top=False 的地图局部实例**（41 个 `RenderLayerArray=LevelBuildStateGeoDatabaseProxy`、5 个 campdyn 图 `=MapDustColor`），全部被该图的 `TCursorDrawerForStereo`（top=True）→ `TLabelDrawer` → `RenderLayersManager` 链使用。全安装共 **47 个实例 / 47 个文件**（`schema_reference` 的 `objects=1` 只统计 everything）。

| 问题 | 结论 |
|---|---|
| 它是什么 | 旧 TText3D 地图标签（2 套城市名 + 山名）共用的**渲染层/相机上下文**：持有 RenderLayerArray 与投影 Camera |
| 实例 / 声明属性 | everything **1**（#113599，top=True）/ **2**（prop 1477 RenderLayerArray、1478 Camera） |
| 填充 | **2/2 = 100%**（每字段 1/1） |
| 名字 / 顶层 | 无 ClassNameForDebug、无 _ShortDatabaseName；top=True |
| 谁引用它 | **2 条 ObjectReference 入边**：TLabelDrawer #113596、TUICadreDrawer #113605 |
| 它引用谁 | **0 条 ObjectReference 出边**；2 个 TRAN（201 `PropulsionOff_Missile_Selector`、3 `DefaultWorld`）；C++ 期望类型分别是 refptr<TRenderLayerArray> / refptr<TCamera> |
| 全对象闭包 | **1 对象 / 0 边**（只有自身） |
| 共享 | #113599 被 #113596（3 条入边的 drawer）与 #113605（1 条入边）共用；#113596 又被 3 个 descriptor 共用 |
| 单位可达 | **不在** Unit_T34_85M #19914 的 295 对象前向闭包（420 条 OR 边）里，交集 0 |
| 引擎怎么用它 | update → `[LabelDrawer+0x14]` → `0xe63130` 读 `[manager+0x6c]` 的相机矩阵投影；`0xf7ef20→0xf7edf0` 用 `[manager+0x28]` 调 TRenderLayerArray 方法 0x6abb30 取层并懒建文本三角形袋 |
| 最大坑 | RenderLayerArray 的现值（及地图实例的两种值）在全部 2,664 个 NDF 里**找不到同名 TRenderLayerArray**（唯一同名是 gamefx 的 FX 动作模板）——可能是遗留/失效字段；另有 46 个地图局部实例 |

---

## 1. 它做什么 / 不是什么

### 1.1 在旧 3D 标签系统中的位置

`TLabelRenderLayersManager` 属于旧 `TText3DDescriptorAbstract` → `TDeprecatedLabelInstance` 那条 3D 地图标签线（C++ 类名里的 `Deprecated` 是引擎自带的）。它的上下游：

| 角色 | 数据对象 | 说明 |
|---|---|---|
| 风格描述符 | `TCityLabelDescriptor` #113594、#113600（2 套城市）；`TMountainLabelDescriptor` #113604（山） | 9 / 9 / 13 个字段；都有 `LabelDrawer → #113596` |
| 标签管理器 | `TLabelManager` #113595（唯一） | 维护标签数组、排序、逐标签 update；**不引用本类**（同级字段） |
| 标签绘制器 | `TLabelDrawer` #113596（唯一，top） | `RenderLayersManager → #113599`，`ShaderDescriptorTextureColorOverlay=TRAN[200]` |
| UI 边框/符号绘制器 | `TUICadreDrawer` #113605（top=False，只山标签用） | `RenderLayersManager → #113599`、`CartoucheMaterial=TRAN[203]` |
| **渲染层管理器** | **`TLabelRenderLayersManager` #113599（本类，唯一 top）** | 2 个 TRAN 字段；`RenderLayerArray` + `Camera` |
| 变换参照系 | `TLabelTransformationComposition` #113590 / #113602（城市/山） | 与 #113599 无直接引用；见 TCityLabelDescriptor 深档 |

**EXE 看到的角色（只读静态）**：`TCityLabelInstance::update`（vtable[3] `0xdee630`）在 LabelReferentiel 的 apply 之后，从 `LabelDrawer=[desc+0x10]` → `manager=[drawer+0x14]` 取本对象，先调 `0xe63130`（读 `[manager+0x6c]` 的相机 4×4 矩阵，投出标签四角），再把返回的 index 交给 `0xe63520` → `0xf7ef20` → `0xf7edf0`，用 `[manager+0x28]` 的 RenderLayerArray 获得/创建 index 对应的渲染层，并为它懒建一个 0x1c 字节的文本三角形袋（`TUITriangleBagDicoForText`）。也就是说它连接了 **标签几何的投影（Camera）** 与 **标签文字挂哪个渲染层（RenderLayerArray）**。

### 1.2 不是什么（容易混淆的邻居）

| 对象 / 类 | 关系 |
|---|---|
| **`TLabelDrawer` #113596** | 引用本类（`RenderLayersManager`，+0x14）。它才是 descriptor 的 `LabelDrawer` 字段目标；本类是它的子字段。 |
| **`TLabelManager` #113595** | 同级、无引用；它负责排序/驱动 update。**不要**把本类当排序管理器（Camera 也不同）。 |
| **`TUICadreDrawer` #113605** | 只被 `TMountainLabelDescriptor #113604.UICadreDrawer` 引用；和 #113596 共用本类。 |
| **`TLabelTransformationComposition` / `TLabelTransform*`** | 标签变换管线（挂在 descriptor 的 `LabelReferentiel` 上），与本类无直接字段关系。 |
| **`TLabelDrawer.ShaderDescriptorTextureColorOverlay`** | 另一个字段（TRAN[200] `PropulsionOn_Missile_Selector`），不是本类的 `RenderLayerArray`。 |
| **`TUIRenderLayersManager` / `…_Deprecated` / `…ForScene3D`** | `userinterface.ndfbin` 的旧 UI 渲染层管理器族；C++ 的 `TUIRenderLayersManager_Deprecated` 是**本类的 C++ 基类**，但它们是别的 NDF 类（有各自的 `RenderLayerArray`，值多是 UI 层名/材质名）。 |
| **`TRenderLayerArray`** | C++ 里 `RenderLayerArray` 字段的**目标类型**（`refptr<TRenderLayerArray>`）；它的对象只在 `scene.ndfbin`（27 个 / 25 个名字），不在 everything。 |
| **`TWargameLabelModuleDescriptor`** | 2,196 个实例、15 字段，单位 UI 标签/牌组模块（`ControllerName`/`DisplayDescriptor`/`CompanyName`/`HintToken`/`RTSTexture`…），完全无关。 |
| **`TFeedbackLabelDescriptor`（5）/ `TDebugLabelDescriptor`（4）/ `TRuseChronoLabelDescriptor`（4）** | 另 3D 标签族，用 `TModernWarfareLabelTransformation` / `TLabelTransformationComposition`，**没有** `LabelDrawer`/`RenderLayersManager` 字段，不走本类。 |
| **单位模块 / `TUnite*` / `Modules`** | 完全无关：T-34 #19914 前向闭包 295 对象 ∩ 本类闭包 = 0；全库没有任何 `TUnite*`/`TModule*` 指向 #113599。 |
| **文字/坐标/颜色** | 本类没有这些字段；文本、字号、颜色在 `TCityLabelDescriptor.TextStyle`、`TextTypeface` 等子对象（见 TCityLabelDescriptor 深档）。 |

### 1.3 引用图（对象页面式）

```text
everything.ndfbin
TCityLabelDescriptor #113594 (top)                     TCityLabelDescriptor #113600 (top)
  LabelDrawer ───────────────┐                            LabelDrawer ───────────────┐
  LabelManager → TLabelManager #113595 (3 入边)          LabelManager → TLabelManager #113595
                             ▼                                                        ▼
                    TLabelDrawer #113596 (top, 3 入边) ◄──────── TMountainLabelDescriptor #113604 (top)
                      ├ RenderLayersManager ──────────────→ TLabelRenderLayersManager #113599 ◄──── RenderLayersManager ── TUICadreDrawer #113605 (top=False, 1 入边)
                      │                                      ├ RenderLayerArray = TRAN[201] PropulsionOff_Missile_Selector
                      │                                      └ Camera          = TRAN[3]   DefaultWorld
                      └ ShaderDescriptorTextureColorOverlay = TRAN[200] PropulsionOn_Missile_Selector

TUICadreDrawer #113605 (top=False)
  ├ CartoucheMaterial = TRAN[203] SFX_Tir_CanonAP_1_Instant_01
  └ RenderLayersManager → #113599
```

```text
mapconstante.ndfbin（例：_2x2_port_wonsan，全部 top=False，除 #61）
TCursorDrawerForStereo #61 (top=True)
  ├ Drawer         → TLabelDrawer #62
  │                    ├ RenderLayersManager → TLabelRenderLayersManager #64
  │                    │                         ├ RenderLayerArray = TRAN[16] LevelBuildStateGeoDatabaseProxy
  │                    │                         └ Camera          = TRAN[3]  DefaultWorld
  │                    └ ShaderDescriptorTextureColorOverlay = TRAN[15] LevelBuildGeoDatabaseProxy
  └ Transformation → TLabelTransformationComposition #63 → [TLabelTransformVerticalFollowView #65, TLabelTransformFakePerspective #66]
```

---

## 2. 数据画像

### 2.1 类声明

- 类索引 **258**（`everything.ndfbin`）；**1 个实例**；**2 个声明属性**（NDF 声明顺序）：
  - prop **1477** `RenderLayerArray` — `TransTableReference`
  - prop **1478** `Camera` — `TransTableReference`
- 2 个属性都 1/1 填充 → 合计 2/2 次使用；与 `data/reports/schema_reference.json` 的 `objects=1`、两个 prop `used=1,total=1,fill=1.0` 及 samples 完全一致。
- `schema_reference` 的行按属性名字母序（Camera 在前），不是 NDF 声明顺序。
- #113599：**top=True**；没有 `ClassNameForDebug`、没有 `_ShortDatabaseName`；类内无共享（只有 1 个实例）。
- `docs/UNIT_SCHEMA.md` L561 的简表行：“`TLabelRenderLayersManager | 1 | 2 | Camera, RenderLayerArray`”——列的是字母序的 key 字段。

### 2.2 唯一实例全值（everything #113599）

| # | prop | 字段 | NDF 类型 | 值（渲染后） | 原始意义上 |
|---:|---|---|---|---|---|
| 1 | 1477 | `RenderLayerArray` | TransTableReference | `TRAN[201] PropulsionOff_Missile_Selector` | 渲染层数组引用（期望 TRenderLayerArray） |
| 2 | 1478 | `Camera` | TransTableReference | `TRAN[3] DefaultWorld` | 投影相机（期望 TCamera） |

- 值分布：两个字段各 1 个值（1/1），无缺省、无越界属性、无字符串/本地化/坐标/颜色字段。
- **全库 token 使用**：`TRAN[201] PropulsionOff_Missile_Selector` 全库仅此 1 次；`TRAN[3] DefaultWorld` 全库 114 次，全部是名为 `Camera` 的字段（24 个类：TDepictionMissileSelector 55、TCosmeticSkeletalAnimationOperatorDesc 27、TMetaCircleDrawer 7、TModernWarfareLabelTransformation 4、TCityLabelDescriptor 2、TLabelTransform*、TLodSelector…）。
- `PropulsionOn_Missile_Selector`（TLabelDrawer 的那个字段）同样是全库唯一 1 次。

### 2.3 入边 / 出边 / 闭包 / 共享

**入边（everything 全库 126,019 个对象递归扫 ObjectReference / List / MapList / Map，恰 2 条）**：

| 来源 id | 类 | 字段 | prop id | native 偏移 | top |
|---:|---|---|---:|---:|---|
| 113596 | `TLabelDrawer` | `RenderLayersManager` | 1475 | +0x14 | True |
| 113605 | `TUICadreDrawer` | `RenderLayersManager` | 1494 | +0x10 | False |

**出边**：0 条 ObjectReference；2 条 TRAN（201、3）；0 个标量。**闭包**：只有 `#113599` 自己（1 对象 / 0 条 OR 边）。

**共享表（改前先 clone）**：

| 对象 | 类 | 入边数 | 引用者（#id） | 在本类里的角色 |
|---:|---|---:|---|---|
| 113599 | `TLabelRenderLayersManager` | **2** | #113596、#113605 | 本类唯一 top 实例（everything） |
| 113596 | `TLabelDrawer` | **3** | #113594、#113600、#113604 | 用它当 RenderLayersManager（+0x14）；带 shader overlay 字段 |
| 113605 | `TUICadreDrawer` | **1** | #113604 | 用它当 RenderLayersManager（+0x10）；只山标签 |

> 改 #113599 的一点 = 同时改 **2 套城市标签（经 #113594/#113600→#113596）+ 山标签（#113604→#113596 与 #113604→#113605）**。只想隔离一条链：clone #113599 与 #113596（及必要时的 #113605）再重指（见 §5.2）。

**单位可达**：`Unit_T34_85M #19914` 前向闭包 **295 对象 / 420 条 OR 边**，与本类及闭包交集 **0**；无 unit/module 入边。

### 2.4 近亲对比（同名/相似渲染层管理器）

`userinterface.ndfbin` 里有一族旧 UI 渲染层管理器，与本类共享 C++ 基类/字段名，但字段值同样“奇怪”：

| 类（文件） | 实例 | 字段 | RenderLayerArray 样本 | Camera 样本 |
|---|---:|---|---|---|
| **TLabelRenderLayersManager**（everything） | 1（+46 地图局部） | RenderLayerArray, Camera | `PropulsionOff_Missile_Selector`（+地图 `LevelBuildStateGeoDatabaseProxy` / `MapDustColor`） | `DefaultWorld` 全部 |
| `TUIRenderLayersManager`（userinterface） | 8 | RenderLayerArray | `$`、`M3D`、`Scene`、`Scene_2D_AlwaysOnTopInterface`、`CalqueArray_2DInterface_debug`、`Scene_2D_Interface`、`InputLayer_2DInterface_InGame`、`InputLayer_InGameMapZoneLevel` | — |
| `TUIRenderLayersManager_Deprecated`（userinterface） | 4 | RenderLayerArray | `InputLayer_2DInterface_InGame`、`MaterialInterface2D_Blend`、`MaterialInterface2D_Additive`、`MaterialInterface2D_Grayscale` | — |
| `TUIRenderLayersManagerForScene3D`（userinterface） | 3 | RenderLayerArray, Camera | `ShaderDescriptorClockOnTexture`、`Array_UIHintAndSubtitles`、`Material_Cadre_Additif` | **`ArrayTopUINoScale`（全是图层名！）** |
| `TUIDrawer_Deprecated`（userinterface） | 1 | MeshMaterialUniform, ShaderDescriptorTexture, ShaderDescriptorTextureColorOverlay, ShaderDescriptorTextureColorBWMultiply, RenderLayersManager | MeshMaterialUniform=`InputLayer_Labels`；ShaderDescriptorTexture=`CalqueArray_ModalBehindBlur`；… | — |

**这组“字段名与 TRAN 名字明显错配”是重要背景**：`TUIRenderLayersManagerForScene3D.Camera = ArrayTopUINoScale`、`TUIDrawer_Deprecated.MeshMaterialUniform = InputLayer_Labels` 这类值不可能是按字段语义填的。可能说明旧 UI/标签渲染层子系统整体是遗留数据/按另一种未反出的索引机制解析，也可能这些字段根本不被读取。**本类的 `PropulsionOff_Missile_Selector` 同样不属于场景里任何 TRenderLayerArray 的名字。**

### 2.5 全 NDF 扩展：47 个实例（地图局部实例）

把 `data/orig/NDF_Win_131544.orig` 用 `core/edat.py extract-all` 解包为 2,664 个 `.ndfbin`，逐个 `ndf.load` 扫描：

| 来源 | 文件数 | 实例数 | top | RenderLayerArray | Camera |
|---|---:|---:|---|---|---|
| `pc/ndf/patchable/gfx/everything.ndfbin`（class_id 258） | 1 | 1（#113599） | True | `PropulsionOff_Missile_Selector` | `DefaultWorld` |
| `pc/ndf/patchable/map/<41 张普通图>/mapconstante.ndfbin`（class_id 30） | 41 | 41 | False | `LevelBuildStateGeoDatabaseProxy` | `DefaultWorld` |
| `pc/ndf/patchable/map/campdyn_*/mapconstante.ndfbin`（5 张战役图，class_id 29） | 5 | 5 | False | `MapDustColor` | `DefaultWorld` |
| **合计** | **47** | **47** | | | |

5 张 campdyn：`campdyn_2nd_korean_war`、`campdyn_climbnarodnaia`、`campdyn_crown_jewel`、`campdyn_proto1`、`campdyn_pusan_pocket`。

- 每个 mapconstante 都**恰好 1 个**本类实例、2 个字段全填；该图里只有 1 个 `TLabelDrawer` 指向它（`RenderLayersManager`）。
- 示例（`_2x2_port_wonsan/mapconstante.ndfbin`，本图 manager id **#64**、drawer **#62**、top **#61**）：
  - `#61 TCursorDrawerForStereo`（**top=True**）字段：`Drawer → #62`、`Transformation → #63`、`WorldFloor → #23`、`InputLayer=Camera`、`Color=(220,220,220,255)`、`ZBiasIfVertical=2500.0`…
  - `#62 TLabelDrawer`（top=False）：`RenderLayersManager → #64`、`ShaderDescriptorTextureColorOverlay = LevelBuildGeoDatabaseProxy`
  - `#63 TLabelTransformationComposition`（top=False）：`Transformations=[#65 TLabelTransformVerticalFollowView, #66 TLabelTransformFakePerspective]`
  - `#64 TLabelRenderLayersManager`（top=False）：`RenderLayerArray=LevelBuildStateGeoDatabaseProxy`、`Camera=DefaultWorld`
- 这些是**文件局部**的对象：class_id（29/30）与属性 id 跟 everything 的不同，TRAN 下标也不同；不能把 everything 的 #113599 或 its TRAN 下标塞进 map 文件。地图的 TRAN 表里也有 `LayerArray_Labels`（`_2x2_port_wonsan` TRAN[29]、`campdyn_2nd_korean_war` TRAN[25]），可作为改值实验候选（T-TLRM-04）。
- 本类在 map 文件里 top=False 仍被引用（`TCursorDrawerForStereo` top → drawer → manager）；它们不进入 everything 的 schema 统计，也不影响 §2.2/2.3 的数字。

---

## 3. 声明字段逐项（全部 2 个）

> 类型以 NDF/schema 为准。native 偏移来自 EXE 字段注册；属性类型来自 EXE 属性对象 vtable 的 RTTI。两个字段都 1/1 填充。

### 3.1 `RenderLayerArray`（TransTableReference；prop 1477；native +0x28；1/1）

- **含义**：渲染层数组引用。这个 native 偏移来自 C++ **基类** `TUIRenderLayersManager_Deprecated` 的字段注册（函数 `0xf80520`：`mov esi,[0x2058308]; push 0x28; push 0; push 0x19ee7d0("RenderLayerArray"); call 0xf7ac60; … call 0x5658a0`）。NDF 类 `TLabelRenderLayersManager` 仍把继承字段重复声明（NDF 无继承）。
- **C++ 期望类型**：属性对象 vtable `0x19ee96c` 的 RTTI 是 `TPropertyFastAndDumbReadWriteField<refptr<TRenderLayerArray>>` ⇒ 装载后应为 `TRenderLayerArray*` 指针（不是 4 字节整数）。
- **运行时哪里读**：
  - `0xf7edf0`（manager 的 per-index 文本袋）在 index ≥ 当前 count 时：`mov ecx,[esi+0x28]; push edi; call 0x6abb30` → 从 `TRenderLayerArray` 获得/创建对应层的对象；随后 `push eax; call 0x10e0d80`（分配 0x1c）→ `call 0x10e0290(obj, layer)`（把层指针写入 obj+4）→ 存进 `[manager+0x1c]` 数组（count=[manager+0x20]++）。
  - `0xf7e770`：若 `[manager+0x24]==0`，`push [esi+0x28]` 并 `call 0x10e0290` 建**单个** 0x1c 袋并存入 +0x24；之后 `call 0x10e7470(bag, …)`。
  - `0xf7eeb0`（帧戳重置后）也经 `0xf7edf0` 走 `[this+0x28]`。
- **典型值**：everything **1/1 → `TRAN[201] PropulsionOff_Missile_Selector`**（全库 1 次）。地图局部实例 41 个 `LevelBuildStateGeoDatabaseProxy`、5 个 `MapDustColor`。
- **它应该是什么**：`TRenderLayerArray`（`scene.ndfbin` 的 27 个实例 / 25 个名字；字段 `_ShortDatabaseName`、`NextDependentRenderLayer`、`InitialCount`、`InternalEnabled`）。名字样本：`LayerArray_Labels`（#137 在 TScene3D #42 主场景；#201 在 TScene3D #46 动态战役场景）、`LayerArray_LabelsCity`（#172，只 #46）、`CalqueArray_Labels`（#797，TSceneInterface2D #776）、`CalqueArray_PointChaud` #791、`ArrayUI` #805、`ArrayTopUINoScale` #807 等。
- **坑（最重要）**：按名字在 2,664 个解包 NDF 里搜 `PropulsionOff_Missile_Selector`，**没有同一个 TRenderLayerArray**；唯一同名对象是 `gamefx.ndfbin #5902 TSimultaneousActionForActionCallTemplate`（FX 动作模板）。地图值 `MapDustColor` 的同名对象是 `vfx_bank.ndfbin #3939 TParenthesis`，`LevelBuildStateGeoDatabaseProxy` 无同名对象。**所以这个字段的现值可能无效/是遗留快照**；别拿“看起来像名字”去推行为。
- **改法**：先备份。要试就换成 everything TRAN 表里有、且 scene 里确有同名 TRenderLayerArray 的名字：`TRAN[214] LayerArray_Labels` 或 `TRAN[267] CalqueArray_Labels`（T-TLRM-01）。只改 #113599 会一起影响所有共享者；要隔离先 clone（§5.2）。在 scene 里新建层要同时改 `TRenderLayerArray` 与 `TScene3D.RenderLayers`（层序由场景数组位置决定；见 TViewVariantDescriptor 深档 §5），everything-only 补丁不够。

### 3.2 `Camera`（TransTableReference；prop 1478；native +0x6c；1/1）

- **含义**：投影相机引用。派生类新增字段：`0xe65700`：`mov esi,[0x2053ebc]; push 0x6c; push 0; push 0x193b5cc("Camera"); call 0x6e7ec0; … call 0x5658a0`。属性对象 vtable `0x1968f54` 的 RTTI 是 `TPropertyFastAndDumbReadWriteField<refptr<TCamera>>`。
- **运行时读法**：`TCityLabelInstance::update 0xdee630`：
  1. `0xdee79d..0xdee7a3`：`eax=[desc+0x10]`（TLabelDrawer）→ `eax=[eax+0x14]`（manager）→ 存局部。
  2. `0xdee7c3 call 0xe63130(ecx=manager, &local, &worldMatrix, 1)`。
  3. `0xe63152 mov eax,[ecx+0x6c]`（Camera）；`0xe6315e..0xe6316a` 把 `eax+0x10, +0x20, +0x30, +0x40` 四行 xmm 读出（4×4 矩阵）；随后与标签矩阵相乘（`0xe6317a..` 起）、投四角、算包围框（`0xe634...`），最后 `0xe634f8 call 0xf7e770`（返回 index）→ 给后面的 0xe63520 使用。
- **典型值**：**1/1 → `TRAN[3] DefaultWorld`**。全库 114 个 `Camera` 字段（24 个类）全部同值；46 个地图实例的 Camera 也是 DefaultWorld。**没有第二个数据样本**。
- **它不是**：`TCityLabelDescriptor.Camera`（+0x24，用来和 `MaxDistance` 比较的可见距离）；`TLabelManager.Camera`（`SortLabelsMode` 排序用）。别混。
- **改法/坑**：全库唯一值，不要动原对象；要试只在 clone 的 manager 上试名字候选 `TRAN[7] CameraPrincipale`（存在但从未被任何 Camera 字段用过；T-TLRM-02）。错值会在 `0xe63130` 解引用（崩溃或标签消失）。调可见距离请改 descriptor 的 `Camera`/`MaxDistance`。

---

## 4. 运行时证据（`WarGame3.exe.orig` 只读静态）

> 地址均为 **VA**（imagebase `0x400000`）；pefile + capstone 读出，未运行、未 patch。辅助：`archive/shelved/reverse_engineering/re_xrefs.pkl`。

### 4.1 类工厂 / 构造器 / RTTI

- 类名字符串 `TLabelRenderLayersManager` @ **0x19dd90c**（push 在 `0xe612b3`）；get-or-create 工厂 **0xe61250**：
  `... push [0x1d7b084]; push 1; push 0xac; push 1; call 0x529250`（0xac 类描述对象）→ `push 0; push 0x70; push 0x19dd90c; push 0xe63a10; push [0x2058308]; call 0x54f140`；结果存 **[0x2053ebc]**。`0x70` 是 native 对象大小。`push [0x2058308]` 是**基类描述符**（`TUIRenderLayersManager_Deprecated`）。
- **构造器 0xe63a10**：`mov ecx,[0x2053ebc]; push 0x70; call 0x556f90` 分配 0x70 → `call 0xf7bae0`（基类初始化）→ `[esi]=0x19dd8a0`、`[esi+0xc]=0x19dd8cc`（主/副 vftable）→ `[esi+0x6c]=0`。
- **RTTI**：TD `0x1f23d30`；COL primary `0x1be9244`；COL secondary `0x1be92fc`；CHD `0x1be9258`；**9 个基类**：
  1. `TLabelRenderLayersManager`
  2. `TUIRenderLayersManager_Deprecated`
  3. `TBaseClass`
  4. `TAbstractBaseClass`
  5. `TWeakAndRefCountableWithVirtualDestructor`
  6. `TWeakAndRefCountable`
  7. `TSafeCountable`
  8. `TClassWithVirtualDestructor`
  9. `TTextTextureCleanUpListener`（mdisp **0xc**，副 vtable）
- **vtable 主 `0x19dd8a0`**（10 项）：`0xe5fa60, 0x5690b0, 0xdd2810, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0xa74da0, 0x55d5d0, 0x563b90`。
  - `[0]=0xe5fa60` deleting destructor；`[2]=0xdd2810` = 类描述符 getter（`mov eax,[0x2053ebc]; ret`）；`[7]=0xa74da0` = `jmp 0x5a0f10`（与 `TCityLabelDescriptor` 的 vtable[7] 相同）；第 10 项之后紧跟副 vtable 的 COL（`0x1be92fc` @ `0x19dd8c8`），不能把后面的数据当方法。
- **vtable 副 `0x19dd8cc`**（2 项）：`0xe5f3f7, 0xf7ff30`。
  - `0xe5f3f7` = `sub ecx,0xc; jmp 0xe5fa60`（adjustor thunk）；`0xf7ff30` = 调 `0xf81440(this+0x10)` 并释放 `[this+0x18]`（TTextTextureCleanUpListener 的清理入口，推测）。
- **基类 `TUIRenderLayersManager_Deprecated`**：工厂 **0xf7d2f0**，类描述符全局 **[0x2058308]**，native 大小 `0x6c`，构造器 `0xf7f5a0`；字段注册函数 **0xf80520** 把 `RenderLayerArray` 注册到 `+0x28`（helper `0xf7ac60`）。派生 ctor 调的基类初始化 **0xf7bae0** 会清 `[this+0x14/+0x1c/+0x20/+0x24/+0x28]=0`，构造 `+0x2c` 子对象（`0x10dfb00`），清 `[this+0x68]=0`。

### 4.2 字段注册 ↔ native 偏移 ↔ 属性的 C++ 类型

| native | 字段 | prop id | 在哪个类注册 | 注册函数 | helper | 属性 vtable → RTTI 类型 |
|---:|---|---:|---|---|---|---|
| `+0x28` | RenderLayerArray | 1477 | 基类 `TUIRenderLayersManager_Deprecated` | `0xf80520` | `0xf7ac60` | `0x19ee96c` → `TPropertyFastAndDumbReadWriteField<refptr<TRenderLayerArray>>` |
| `+0x6c` | Camera | 1478 | 本类 `TLabelRenderLayersManager` | `0xe65700` | `0x6e7ec0` | `0x1968f54` → `TPropertyFastAndDumbReadWriteField<refptr<TCamera>>` |

- 字段名字符串：`RenderLayerArray` @ `0x19ee7d0`（被 3 个注册函数引用：本基类 `0xf80520` 和另外两个 UI 类）；`Camera` @ `0x193b5cc`（75 个引用，共用）。
- 对象里 `+0x28` 与 `+0x6c` 两个 dword 间的其余位置是基类内部状态（见下）；本类并没有新增除 Camera 之外的字段。
- 属性 vtable 结构（`RenderLayerArray` 0x19ee96c / `Camera` 0x1968f54）只在 slot 9（0xf81160 → `mov eax,0x204c428` / 0x6f0810 → `mov eax,0x2022778`）不同——都是“类描述符 getter”型，不是逐类型的解析函数；这暗示 `TRAN→对象` 的解析在别处（未定位）。

### 4.3 `TCityLabelInstance::update` 的渲染路径（用到两个字段）

`TCityLabelInstance::update`（vtable[3] **0xdee630**，见 TCityLabelDescriptor 深档 §4.4）里，与本类相关的指令：

1. `0xdee78d`：`ecx=[desc+0x14]`（LabelReferentiel #113590）→ `call [eax+0x28]`（apply 标签矩阵）。
2. `0xdee79d..0xdee7a3`：`eax=[desc+0x10]`（TLabelDrawer #113596）→ `eax=[eax+0x14]`（**manager #113599**）→ 存 `[ebp-0x18]`。
3. `0xdee7bc..0xdee7c3`：`push 1; push &[ebp-0x60](标签矩阵); lea eax,[esi+0xa0]; push eax; call 0xe63130`（ecx=manager）。
   - `0xe63130`：开头 `mov eax,[ecx+0x6c]` → 读`[eax+0x10/0x20/0x30/0x40]` 的 4×4 矩阵；对标签四角做投影；`0xe634f8 push 1; push eax(角点/包围框 ptr); mov ecx,[esp+0x10]（=manager）; call 0xf7e770`。返回 eax = index。
4. `0xdee7c8..0xdee7d9`：`ecx=[desc+0x10]→[+0x14]`（manager）→ `push eax(index)`、`lea eax,[ebp-0xe0]`、`push eax`、`call 0xe63520`（ecx=manager）。
   - `0xe63520`：`push [esp+8]; push [esp+8]; call 0xf7ef20`（原样转发）；返回 `[esp+4]`。
   - `0xf7ef20`：`push [esp+8]（index）; call 0xf7edf0`（ecx=manager）；把返回 bag 指针写进 out 结构：`[out]=0x19dae48`（`TUITriangleBagDicoForText` vtable）、`[out+4]=0`、`[out+8]=bag`。
5. **`0xf7edf0(manager, index)`**（per-index 袋；本类 RenderLayerArray 的实际读取点）：
   - `edi=[this+0x20]`（count）；若 `index ≥ count`：循环 `mov ecx,[this+0x28]; push edi; call 0x6abb30`（**TRenderLayerArray 的方法**，取/建第 edi 层）→ `push eax; mov [ebp+8], eax` → `push 0x1c; call 0x10e0d80`（分配）→ `call 0x10e0290(obj, layer)`（ctor：`[obj]=0; [obj+4]=layer; [obj+8]=2; [obj+0xc]=0; [obj+0x10]=0; [obj+0x18]=0`）→ 写入 `[[this+0x1c]+count*4]`；count++。
   - 返回 `[[this+0x1c]+index*4]`，即 `TUITriangleBagDicoForText` 的袋。
6. **`0xf7e770`（另一个袋入口）**：若 `[this+0x24]==0` → `push [this+0x28]（RenderLayerArray）; call 0x10e0290` 创建 0x1c 袋并写 `[this+0x24]`；然后 `call 0x10e7470(this=bag, arg1, arg2, arg3=1)` 并返回其 eax（就是上一步的 index）。
7. **帧戳**：`0xf7e770` / `0xf7eeb0` 开头比较 `[0x1fddd68]`（帧号）与 `[this+0x68]`；不等则 `call 0x10eaed0([this+0x2c])`、逐个 `call 0x10e9850` 释放 `[this+0x1c]` 数组里的袋、写 `[this+0x68]=帧号`。

> 读点汇总：2 个字段都在运行期被读过——`Camera` 在 `0xe63130`（投影矩阵），`RenderLayerArray` 在 `0xf7edf0` / `0xf7e770` / `0xf7eeb0`（TRenderLayerArray 取层/建袋）。

### 4.4 隐藏字段（NDF 不暴露的基类状态）

| 偏移 | 观测到的用途 |
|---|---|
| `+0x10` | `0xf7e770`/`0xf7edf0` 的 `lea ecx,[esi+0x10]` 容器起点（扩容 helper `0xf7ef80` 以 ecx 调用）；结构未完整解码 |
| `+0x14` | 构造清 0；`0xf7edf0` 扩容判断用 `[ecx+4]`（= `[this+0x14]`，capacity 候选） |
| `+0x1c` | per-index 文本袋指针数组（`[this+0x1c]`） |
| `+0x20` | per-index 袋计数 |
| `+0x24` | 单个文本袋（`0xf7e770` 懒建） |
| `+0x28` | **RenderLayerArray**（唯一 NDF 可写 base 字段） |
| `+0x2c` | 子对象（ctor `0x10dfb00`；每帧 `0x10eaed0`/`0x10e6960` 操作） |
| `+0x68` | 帧号（与 `[0x1fddd68]` 比较后清缓存） |
| `+0x6c` | **Camera**（派生类字段） |

### 4.5 类描述符 xref 一览（`[0x2053ebc]` 的 dword 引用）

`0xdd2811`（getter）、`0xe5ee50`（`ecx=[0x2053ebc]` → `call 0x55dcc0`，类描述/对象释放路径）、`0xe5fa60`（vtable[0] 析构；函内 `0xe5fa85` 写两个 vtable、`0xe5fa92` 取 +0x6c 的相机引用、`0xe5fabb` call 0xf7c0d0、`0xe5facd` 再取 [0x2053ebc] → 0x55dcc0）、`0xe61250`（工厂）、`0xe63a10`（ctor）、`0xe65700`（字段注册）。

---

## 5. 怎么用 / 怎么改（对象页面式）

### 5.1 入口

- **不是** `/unit` 的模块表项，也不在 `Unit_T34_85M #19914` 的 295 对象闭包里。请按类名或 id 在全局对象页打开 **`TLabelRenderLayersManager` #113599**。
- 更常见的到达方式（面包屑）：
  - `TCityLabelDescriptor #113594` › `LabelDrawer` → `TLabelDrawer #113596` › `RenderLayersManager` → **#113599**
  - `TCityLabelDescriptor #113600` › 同上
  - `TMountainLabelDescriptor #113604` › `LabelDrawer` → #113596 › **#113599**；或 `UICadreDrawer` → `TUICadreDrawer #113605` › **#113599**
- 对象页会显示 2 个直属属性（`RenderLayerArray`、`Camera`），值都是 TRAN 名。两个对象都没有名字，页面标题只能显示类名 + id。
- 地图局部对象（例：`_2x2_port_wonsan` › #64）：从 `TCursorDrawerForStereo #61` › `Drawer` → `TLabelDrawer #62` › `RenderLayersManager` → #64。

### 5.2 改法（由低风险到高风险）

1. **只调 RenderLayerArray（推荐先做对照实验）**：
   - `#113599.RenderLayerArray`：`TRAN[201] PropulsionOff_Missile_Selector` → `TRAN[214] LayerArray_Labels`（或 `TRAN[267] CalqueArray_Labels`）。
   - 只影响共享它的 2 套城市+山标签。判读见 T-TLRM-01。**先做 T-TLRM-05 确认旧 3D 标签是否还显示**，否则改了也看不出。
2. **隔离到一套城市标签（克隆链）**：
   - clone `#113599` → `g_lrm`；clone `#113596` → `g_drawer`；
   - `g_drawer.RenderLayersManager = g_lrm`；`g_lrm.RenderLayerArray = TRAN[214] LayerArray_Labels`；
   - 只把 `#113594.LabelDrawer` 重指 `g_drawer`（`#113600/#113604` 继续用原 `#113596→#113599`）。
   - 风险：克隆的 manager 是否会被引擎按原 top 对象初始化未知（T-TLRM-03）。
3. **隔离山标签**：同上，clone #113596 与 #113605（或只改 #113604 的两个字段），再重指 `#113604.LabelDrawer`/`UICadreDrawer`。
4. **只改某地图的局部标签**：改该图 `mapconstante.ndfbin` 的 #64 等（`RenderLayerArray` 换成 map TRAN 里的 `LayerArray_Labels`）；不要跨文件指到 everything。
5. **不要**为了“调投影/调可见”动 `Camera`：全库唯一 `DefaultWorld`；可见距离是 `TCityLabelDescriptor.Camera` + `MaxDistance` 的事（见 TCityLabelDescriptor 深档 §3.7/3.9）；排序是 `TLabelManager.Camera`/`SortLabelsMode` 的事（见 TLabelManager 深档）。

### 5.3 写回语法提醒

- `TransTableReference`：写 TRAN 名（读写器换算下标）或对应的 `TRAN[n]`；**不是** `#id`、不是裸整数。同一个名字在不同文件里的 TRAN 下标不同（例：`LayerArray_Labels` 在 everything=214，在 `_2x2_port_wonsan` map=29，在 `campdyn_2nd_korean_war` map=25）。
- 严格 schema：本类只能写 `RenderLayerArray`、`Camera` 两个字段；`ClassNameForDebug`/`_ShortDatabaseName` 不存在。C++ 的基类字段在 NDF 里被声明在本类上（无继承）。
- 低层手改时偏移：`RenderLayerArray` = native `+0x28`（基类），`Camera` = `+0x6c`（派生类）；对象大小 `0x70`。

---

## 6. 坑（Top pitfalls）

1. **“唯一实例”只在 everything 成立**：46 个 mapconstante 各有 1 个局部实例（共 47）；地图的 class_id/属性 id/TRAN 下标都不同于 everything。不要把 everything 的 #113599 或 TRAN 下标拿进 map 文件。
2. **不是单位模块**：T-34 闭包 295 对象/420 边交集 0；不在 `/unit` 的模块表。别把它加进单位 Modules。
3. **两个字段都是 TRAN 名字，不是 ObjectReference**：不要写 `@id`/裸数字；它们与 TLabelDrawer.RenderLayersManager（ObjectReference）是两回事。
4. **共享面**：#113599 被 #113596（3 条入边：#113594/#113600/#113604）与 #113605（1 条入边：#113604）共用。直接改 #113599 会同时影响 2 套城市标签和山标签。
5. **最大坑：RenderLayerArray 的现值对不上任何 TRenderLayerArray**。`PropulsionOff_Missile_Selector` 在 2,664 个 NDF 里唯一同名对象是 gamefx 的 FX 动作模板；scene 的 27 个 TRenderLayerArray 没有它。地图值 `LevelBuildStateGeoDatabaseProxy` / `MapDustColor` 也同样不是 TRenderLayerArray（后者同名是 vfx_bank 的 TParenthesis）。C++ 属性期望 `refptr<TRenderLayerArray>`，但运行期如何解析这个 TRAN 未反到 ⇒ 可能是遗留/失效字段。**不要根据“名字像”就推断行为**；改前备份，先做 T-TLRM-01/05。
6. **Camera 只有默认值**：全库 114 个 Camera 字段全部 `DefaultWorld`，没有第二个样本；错值会在 `0xe63130` 解引用（崩溃/标签消失）。
7. **Camera 用途是投影，不是淡出**：0xe63130 读 camera+0x10..0x4f 的 4×4 矩阵。可见距离是 descriptor 的 Camera + MaxDistance；排序是 TLabelManager.Camera。
8. **旧标签系统可能已不生效**：C++ 有 `TUIRenderLayersManager_Deprecated` / `TDeprecatedLabelInstance`；旧 UI 同类字段错配严重（`TUIRenderLayersManagerForScene3D.Camera=ArrayTopUINoScale`）。实机“改了没变化”时先怀疑路径未运行。
9. **`TRenderLayerArray` 在 scene.ndfbin，不在 everything**：新增层/层名要同时改 scene 的 `TRenderLayerArray` 与 `TScene3D.RenderLayers`；层序由数组位置决定（TViewVariantDescriptor 深档 §5）。
10. **别和邻居混**：TLabelDrawer #113596、TLabelManager #113595、TUICadreDrawer #113605、TLabelTransformationComposition/Transform*、TWargameLabelModuleDescriptor（2,196 个单位 UI 标签模块）都是别的对象/类；本类只有 2 字段。
11. **属性类型在 C++ 里是 refptr<TRenderLayerArray> / refptr<TCamera>，不是数值下标**：低层 dump 时 +0x28 是 32 位指针值，不是「TRAN 下标 201」；NDF 层看到 201 只是文件局部 TRAN 表的下标。
12. **top-level 克隆/实例化机制未证**：clone 出来的 manager 是否按原对象初始化未知（T-TLRM-03）。
13. **不要替旧标签的其它 TRAN 值“找同名资源”**：`TextTypeface=TIR_Missile`、`ShaderDescriptorTextureColorOverlay=PropulsionOn_Missile_Selector`、`CartoucheMaterial=SFX_Tir_CanonAP_1_Instant_01` 等也都像是 FX 名字；它们是否有效是别的类的事（TCityLabelDescriptor 深档有讨论）。
14. **`schema_reference` 的 prop 顺序是字母序**（Camera 在前，RenderLayerArray 在后），NDF 声明顺序相反；以 NDF 的两条为准。`UNIT_SCHEMA.md` L561 的 2 字段简表与之一致。

---

## 7. 未知 / Open questions

1. **RenderLayerArray 的 TRAN→TRenderLayerArray 解析**：`PropulsionOff_Missile_Selector` / `LevelBuildStateGeoDatabaseProxy` / `MapDustColor` 都找不到同名 TRenderLayerArray；同名的分别是 gamefx 的 FX 动作模板 / 无 / vfx_bank 的 TParenthesis。是名字解析、类型过滤、全局注册表还是旧字段失效？未启动游戏验证。
2. **旧 TText3D 地图标签系统在 Wargame RD 当前版本是否还启用**：`TDeprecatedLabelInstance` 命名 + 大量错配的 TRAN 值让人怀疑是遗留；若原版就没有 3D 城市/山名标签（T-TLRM-05），本类字段改动无视觉意义。
3. **按名选中的到底是哪一个 TRenderLayerArray**：若改成 `LayerArray_Labels`，scene.ndfbin 有两个同名（#137→TScene3D #42 主场景，#201→TScene3D #46 动态战役场景）；运行时按哪个 scene？
4. **Camera=DefaultWorld 的 TCamera 对象从哪来**：NDF 里没有任何 `_ShortDatabaseName=DefaultWorld` 的对象（运行时/代码注册候选）；替代 token（CameraPrincipale 等）是否有效未知。
5. **TUICadreDrawer 分支**：只逆了 TCityLabelInstance update 的 manager 调用（0xe63130/0xf7e770/0xf7ef20/0xf7edf0）；TUICadreDrawer（山标签符号框）是否也读 +0x10→manager、是否走同一绘制函数，未追。
6. **0xf7edf0 的 index 语义 / 0x6abb30 的准确语义**：静态看是“按 index 从 RenderLayerArray 取/建层，缓存到 [this+0x1c] 数组”；是 GetLayer 还是 CreateLayer、index 是文本批次号还是层号，未完全逆透。
7. **隐藏字段**：+0x10 区域、+0x14、+0x1c、+0x20、+0x24、+0x2c 子对象、+0x68 帧戳的精确类型/完整语义（本轮只从 ctor 与 0xf7edf0/0xf7e770/0xf7eeb0 的部分反汇编确认）。
8. **主 vtable[7] 0xa74da0（jmp 0x5a0f10）** 的作用/调用时机（与 TCityLabelDescriptor vtable[7] 同一目标）；副 vtable 0xf7ff30 只知清 [this+0x10] 子结构并释放 [this+0x18]。
9. **46 个地图局部实例的用途**：它们都挂在 `TCursorDrawerForStereo.Drawer → TLabelDrawer → RenderLayersManager` 上（还有 `TLabelTransformationComposition` + VerticalFollowView/FakePerspective），像“立体/3D 光标标签”；是否只在立体 3D 模式用、是否真渲染未测。
10. **clone 行为**：clone #113599 成 g_lrm 后，引擎会不会对它调用构造/vtable[7] 等初始化（T-TLRM-03 才能回答）。
11. **为什么旧 UI 同类字段会有 `Camera=ArrayTopUINoScale` 这种错配**：旧序列化/工具 bug（TRAN 下标错位）还是这些类不读取字段？若是后者，本类字段也可能只是历史快照。
12. **NDF 写入等价性**：C++ 的 RenderLayerArray 注册在 base，却由 NDF 类重复声明；经 NDF 编辑器改它应等同改 native +0x28（推断），未改 NDF 验证。

---

## 8. 实验规格（只写规格；均由 lead 统一测试通道执行，本子 Agent 未跑）

| id | status | 做什么 / 判读 |
|---|---|---|
| **T-TLRM-01** | not_run | 备份 everything；只改 `#113599.RenderLayerArray` → `TRAN[214] LayerArray_Labels`（或 267 `CalqueArray_Labels`）；进有旧 3D 城市/山标签的地图看标签是否仍显示、遮挡层级是否变化。变化→字段生效且名字按名解析到 TRenderLayerArray；无变化→旧标签路径可能未跑/字段不读；崩溃/消失→空/错类型。先做 T-TLRM-05。 |
| **T-TLRM-02** | not_run | clone `#113599`→`g_lrm`、`#113596`→`g_drawer`；`g_drawer.RenderLayersManager=g_lrm`；`g_lrm.Camera` 从 `TRAN[3] DefaultWorld` → `TRAN[7] CameraPrincipale`；只把 `#113594.LabelDrawer` 指 g_drawer。看那套白字城市名是否位置偏移/消失/崩溃。→ 0xe63130 的 Camera 矩阵确实用于投影；无变化→路径未跑或 token 无效。 |
| **T-TLRM-03** | not_run | 共享隔离：clone #113599→g_lrm、#113596→g_drawer；g_drawer.RenderLayersManager=g_lrm；g_lrm.RenderLayerArray=TRAN[214] LayerArray_Labels；只把 `#113594.LabelDrawer` 指 g_drawer。看 #113594 的城市名是否单独变化/消失（其余两套仍原样）。→ clone manager 能否被正常初始化并可隔离。 |
| **T-TLRM-04** | not_run | 地图局部：改 `_2x2_port_wonsan/mapconstante.ndfbin` 的 `#64.RenderLayerArray` 为 map TRAN[29] `LayerArray_Labels`（或 `#64.Camera`→map TRAN[6] `CameraPrincipale`）；进该图开立体/3D 光标看光标标签是否变化。也可换 campdyn 图（TRAN[25]）。→ 地图局部 manager 与 TCursorDrawerForStereo 的标签是否真的使用这组字段。 |
| **T-TLRM-05** | not_run | 先确认旧标签是否还显示：进战略战役地图/任意 3D 地图，看有没有城市名（#113594/#113600 的两套 TextStyle：16 号白字 vs 20 号灰渐变描边）和山名。若原版完全没有这些旧式 3D 标签 → 把 #113599 当遗留数据；有 → 才按 01/02 继续。 |

---

## 9. 复核方法与证据索引

### 9.1 本轮只读复算（`%TEMP%\tlrm_*.py`）

- `tlrm_probe1.py`：class 258 声明 2 属性（1477/1478）、1 实例 #113599（top=True、2 属性、2/2）、全库入边 2、TRAN 201/3/1 的使用统计、全库 114 个 Camera 字段统计。
- `tlrm_lit1.py` / `tlrm_rtti1.py` / `tlrm_classes.py`：RTTI 基类（9 个，CHD 0x1be9258）、class 名串 0x19dd90c、工厂 0xe61250、本类/基类的 class descriptor 全局与大小、`TTextTextureCleanUpListener` 副 vtable。
- `tlrm_vt.py` / `tlrm_dis2.py` / `tlrm_bag.py` / `tlrm_basector.py` / `tlrm_dtor.py`：vtable 0x19dd8a0/0x19dd8cc、析构、adjustor thunk、基类 ctor 0xf7bae0/0xf7f5a0、袋对象 0x10e0290、0x10e7470。
- `tlrm_fieldreg.py` / `tlrm_fieldreg2.py`：字段注册 0xe65700（Camera@0x6c）、0xf80520（RenderLayerArray@0x28，基类）、TLabelDrawer 的 `RenderLayersManager`@0x14 与 TUICadreDrawer 的 @0x10 的注册（用于确认共享链）。
- `tlrm_helpers.py` / `tlrm_proptype.py` / `tlrm_propvt.py`：属性 helper（0x6e7ec0、0xf7ac60）与 vtable RTTI → `refptr<TRenderLayerArray>` / `refptr<TCamera>`。
- `tlrm_drawprepare.py` / `tlrm_resolvers.py` / `tlrm_helper770.py`：0xe63130、0xe63520、0xf7ef20、0xf7edf0、0xf7e770、0xf7eeb0 的调用链与 Camera 矩阵/袋 index。
- `tlrm_scanall.py` / `tlrm_scan_maps.py` / `tlrm_map_detail.py` / `tlrm_owners.py` / `tlrm_scan_terms.py` / `tlrm_scene_stat.py`：2,664 个 NDF 中本类/TRenderLayerArray/token 的扫描；47 文件/47 实例；scene 的 27 TRenderLayerArray/25 名字。
- `tlrm_family.py` / `tlrm_cursor.py` / `tlrm_scene3.py` / `tlrm_ui.py` / `tlrm_t34d.py`：共享链、地图 TCursorDrawerForStereo 链、T-34 闭包（295 对象 / 420 边）、userinterface 近亲对比。
- `tlrm_validate.py`：JSON 字段完整性校验（DEEP_PLAN §2 全部键；key_fields 覆盖声明属性）。

### 9.2 证据摘要

- 数量：class 258；1 实例；2 属性；2/2 填充；top=True；0 个 debug name/短名；`schema_reference` 的 objects=1 相符。
- 值：#113599.RenderLayerArray=`TRAN[201] PropulsionOff_Missile_Selector`；Camera=`TRAN[3] DefaultWorld`。全库 Camera 114 个字段全为 DefaultWorld。
- 入边 2 条（#113596、#113605）；闭包 1 对象/0 边；T-34 #19914 闭包 295/420 交集 0。
- 共享：#113596 入边 3（#113594、#113600、#113604）；#113605 入边 1（#113604）。
- 全 NDF：47 文件/47 实例；everything 1（top）+ 46 地图（top=False；41 LevelBuildStateGeoDatabaseProxy、5 MapDustColor）。
- EXE：类名字串 0x19dd90c；工厂 0xe61250（0xac 类描述 / 0x70 对象）；构造器 0xe63a10；字段注册 0xe65700（Camera@+0x6c），基类字段 0xf80520（RenderLayerArray@+0x28）；RTTI CHD 0x1be9258（9 基类）；vtable 0x19dd8a0 + 副 0x19dd8cc；基类工厂 0xf7d2f0 / ctor 0xf7f5a0 / 大小 0x6c。
- 运行链：TCityLabelInstance update 0xdee630 → [desc+0x10]→[drawer+0x14] manager → 0xe63130（Camera 矩阵）→ 0xe63520→0xf7ef20→0xf7edf0（RenderLayerArray@0x28 → 0x6abb30）→ TUITriangleBagDicoForText（vtable 0x19dae48）。
- 文档对照：`TCityLabelDescriptor.md` §2.4/§2.5（#113599 值、2 入边）、`TLabelManager.md` §1.1/§2.3（同族角色）、`TViewVariantDescriptor.md` §5（scene TRenderLayer/TRenderLayerArray 与层序）。

### 9.3 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）。
- `data/reports/schema_reference.json` → TLabelRenderLayersManager（objects=1；两个 prop fill=1.0）。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…DC2C8`）+ 本轮 `%TEMP%\tlrm_*.py` 只读复算。
- `data/orig/NDF_Win_131544.orig` 解包 2,664 个 `.ndfbin`（`core/edat.py extract-all`）——包括 `pc/ndf/patchable/gfx/everything.ndfbin`、`pc/ndf/patchable/gamefx.ndfbin`（91,507 B）、`pc/ndf/nonpatchable/system3d/scene.ndfbin`（21,943 B）、`pc/ndf/nonpatchable/misc/userinterface.ndfbin`、`pc/ndf/patchable/vfx_bank.ndfbin`、46 个 `mapconstante.ndfbin`。
- `docs/NDF_DATA_GRAMMAR.md` §1.3–1.4（严格 schema、无继承、稀疏实例、TRAN vs ObjectReference）。
- `docs/UNIT_SCHEMA.md` L561（`TLabelRenderLayersManager | 1 | 2 | Camera, RenderLayerArray`）。
- `docs/modules/00-overview.md`（TRAN=标识符表；`raw÷74.2857=米` 仅单位属性候选换算，本档不用于标签）。
- `docs/modules/03-visual.md` — 全文/grep `Label`/`RenderLayer`：没有本类条目（旧浅层参考未覆盖）。
- `docs/modules/deep/TCityLabelDescriptor.md` §2.4/§2.5；`docs/modules/deep/TLabelManager.md` §1.1/§2.3；`docs/modules/deep/TViewVariantDescriptor.md` §5。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` — 通读+grep：只有材质/贴图/透明度，无本类。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` — 3D 浮动标签只列 TGfxDescriptorInfoPanelEtiquette3D / TFeedbackLabelDescriptor / TRuseChronoLabelDescriptor / TModernWarfareLabelTransformation；未列本类。
- `web_search` 2026-12-22（`"TLabelRenderLayersManager"`、`"RenderLayerArray" Eugen NDF`、`Wargame Red Dragon "TransTableReference"`）：无直接命中。
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）+ `archive/shelved/reverse_engineering/re_xrefs.pkl` — 只读 pefile+capstone。

---

## 10. 交叉链接

- 标签风格描述符（城市/山）：[TCityLabelDescriptor.md](TCityLabelDescriptor.md)
- 标签管理器（排序/update）：[TLabelManager.md](TLabelManager.md)
- 变换组合：[TLabelTransformationComposition.md](TLabelTransformationComposition.md)
- 面相机变换：[TLabelTransformFaceCam.md](TLabelTransformFaceCam.md)
- 假透视变换：[TLabelTransformFakePerspective.md](TLabelTransformFakePerspective.md)
- 后平移：[TLabelTransformPostTranslate.md](TLabelTransformPostTranslate.md)
- 场景渲染层（TRenderLayer/TRenderLayerArray 的背景）：[TViewVariantDescriptor.md](TViewVariantDescriptor.md)
- 总览：[docs/modules/00-overview.md](../00-overview.md)
- 机器可读版：[data/modules/deep/TLabelRenderLayersManager.json](../../../data/modules/deep/TLabelRenderLayersManager.json)

> 同族待交：`TLabelDrawer`（本档写时尚未入库）。
