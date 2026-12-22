# TVisionCircle3Renderer · 视野圆 3D 渲染器（VisionCircle3 圆环渲染后端）

> 深度档案（DEEP_PLAN §2）· batch46 · 作者 `deep-visioncircle3` · 2026-12-22 · 状态 **needs_test** · 置信度 **确定（结构/引用/数值）**
> 机器可读版：[TVisionCircle3Renderer.json](../../../data/modules/deep/TVisionCircle3Renderer.json)
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 328 IMPR slot）
> 复核：把 VFS overlay 的 **12,093 个 `.ndfbin`** 逐个用 `core/ndf.py` 解析；另从 `pc/ndf/nonpatchable/system3d/` 读 `scene.ndfbin`（21,943 B）与 `shaders.ndfbin`（40,243 B）；对 `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；imagebase `0x400000`）做只读 PE/capstone 复核。**本轮未启动游戏、未改 NDF/EXE；所有 tests 都是 `not_run`。下面凡是“视觉/运行效果”都是数据与静态推断，不是实机结论。**

## 先看这里：本档最要紧的 5 个结论

1. **只有一个 NDF 对象**：全 VFS 12,093 个 `ndfbin` 解析后，`TVisionCircle3Renderer` 只在 `everything.ndfbin`，只有 **#18552**（`class_id` 52、`top=True`、6/6 字段、无 `_ShortDatabaseName`、无 EXPR 名）。
2. **它被 4 个全局圈共享**：`TGfxDescriptorPathZonePortee.VisionCircleRenderer` 的 4/4 都是 #18552——#18539 视野圈、#18540 最大射程圈、#18541 带 RayTrace 的最大射程圈、#18546 散布圈。再上溯只到唯一 `TBaseUniteConstantes` #18529 的 4 个 `GfxCercle*` 字段；**T-34/单位链不直接引用它**。
3. **E-001 重大更正**：它的 4 个 `TransTableReference` 全是 `0x09+0xAAAAAAAA` 的 **IMPR import**，不是 TRAN 下标。正确值：
   - `Camera` raw 3 → `IMPR[3]` = `$/M3D/Scene/CameraPrincipale` → scene **#1 TCameraWithMover**
   - `MeshMaterial` raw 51 → `IMPR[51]` = `$/M3D/Shader/MaterialVisionCircle` → shaders **#980 TMeshMaterial**（→ #979 `VisionCircle.cg`）
   - `World` raw 0 → `IMPR[0]` = `$/M3D/Scene/DefaultWorld` → scene **#142 TWorld3D**
   - `WorldFloorProxy` raw 52 → `IMPR[52]` = `$/M3D/Scene/WorldFloorForIAProxy` → scene **#488 TWorldFloorProxy**
   旧 `schema_reference` 的 `TRAN DefaultWorld / MaterialBezierLine_Bichrome / $ / UserInterface` 与 batch26 ZonePortee 档对 #18552 的引用全是 `n.trans[slot]` 的误读。
4. **真实绘制器确有代码读取这 6 个字段**：EXE 字段注册 `0xf9ccd0` 把 6 字段精确绑到 `+0x120..+0x134`（Camera +0x120、MeshMaterial +0x124、ViewVariantDescriptor +0x128、World +0x12c、WorldFloorProxy +0x130、MinRadiusToBeVisible +0x134）；vtable 槽 7 `0xf9a3a0` 读 VVD/World/MeshMaterial 构造绘制；`0xf984c0` 读 Camera 位置和 WorldFloorProxy，并按 `if (x < [this+0x134]) skip` 过滤样本。构造器 `0xf9bb10` 还创建 `VisionCircle3::TRenderQuerySyncExecutor`（挂 `this+0x24`），带 `TVisionCircle3SyncHandler` 单例/延迟查询 RTTI。
5. **它自己的 VVD 是 `Calque_VisionCircle`**：#18552 → `TViewVariantDescriptor` **#18560**（`RenderLayerName='Calque_VisionCircle'`，STRG 5908；唯一入边=#18552）。`scene.ndfbin` 的 `TRenderLayer` **#140** 同名，在 `TScene3D #42.RenderLayers` 的 78 层里排 **第 77 位**（1-based）。四个 ZonePortee 各自的 VVD 则是 `Calque_Chemins`（#18549/#18553/#18554/#18558）——**两套 VVD 不要混**；EXE 明确读的是 renderer 的 +0x128。

---

## 0. 一句话

**TVisionCircle3Renderer 是四个全局范围圈共用的 3D 圆环渲染后端：它只保存主相机、世界、地面代理、网格材质、渲染层和最小可见半径；不含半径、颜色、线宽、透明度、精度或射线开关（这些都在上游 `TGfxDescriptorPathZonePortee` 的 35 个字段里）。**

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TVisionCircle3Renderer` / everything 的 class index **52** |
| 实例 | **1**：#18552 |
| top / 名称 | `top=True`（在 TOPO 中；全库 30,258 个 top）；**没有** `_ShortDatabaseName`、`ClassNameForDebug`、EXPR 名 |
| 声明属性 | **6**：prop_id **319–324**；**6/6** 填充（fill=1.0） |
| 出边 | **1 条 ObjectReference**（#18560）+ **4 条 IMPR import**（slot 0/3/51/52） |
| 入边 | **4 条**，全部 `TGfxDescriptorPathZonePortee.VisionCircleRenderer` → #18552（#18539/#18540/#18541/#18546；各 1） |
| 上游 | 唯一 `TBaseUniteConstantes` #18529（top=True，0 入边，19 字段）的 4 个 `GfxCercle*` 字段 |
| 闭包 | 前向 OREF：**2 对象**（#18552、#18560）；反向 OREF：**6 对象 / 3 类**（#18552 + 4 个 ZonePortee + #18529） |
| T-34 | 不在 `Unit_T34_85M #19914` 的 295 对象闭包；4,846 个单位根（2,641 `TUniteDescriptor` + 2,204 `TUniteAuSolDescriptor` + 1 `TUniteDescriptorBarycentre`）全部到不了 |
| 编辑器/克隆工具 | `data/editor/project.json` 对 18552/TVisionCircle3Renderer/18560/Calque_VisionCircle **0 命中**；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类 |
| 全 VFS | 12,093 个 `.ndfbin` 解析后，类只在 `pc/ndf/patchable/gfx/everything.ndfbin`，对象只有 #18552；属性名 `VisionCircleRenderer` 也只在该文件的 PROP 出现 |
| EXE | 类大小 **0x150**；字段偏移 **+0x120..+0x134**；主 vtable **0x19f043c**；构造器 **0xf9bb10**；字段注册 **0xf9ccd0**；RTTI TD 0x1f5d1c8 / COL 0x1c09874 |

## 2. 六个声明字段（全量）

### 2.1 字段总表

| # | 属性（prop_id） | NDF 类型 | raw → IMPR 解析 → 跨文件目标 | 一句话 |
|---:|---|---|---|---|
| 1 | `Camera` (322) | TransTableReference（IMPR） | raw **3** → `IMPR[3]` `$/M3D/Scene/CameraPrincipale` → scene EXPORT #1 `TCameraWithMover` | 主 3D 相机（未拿它当 TRAN） |
| 2 | `MeshMaterial` (321) | TransTableReference（IMPR） | raw **51** → `IMPR[51]` `$/M3D/Shader/MaterialVisionCircle` → shaders #980 `TMeshMaterial` / #979 `TShaderDescriptor`（`VisionCircle.cg`） | 圆环网格材质；**不是** MaterialBezierLine_Bichrome |
| 3 | `ViewVariantDescriptor` (319) | ObjectReference → `TViewVariantDescriptor` | **#18560** → `RenderLayerName='Calque_VisionCircle'`（STRG 5908） | 本渲染器的渲染层 |
| 4 | `World` (320) | TransTableReference（IMPR） | raw **0** → `IMPR[0]` `$/M3D/Scene/DefaultWorld` → scene #142 `TWorld3D` | 世界/场景根；**不是** TRAN “$” |
| 5 | `WorldFloorProxy` (323) | TransTableReference（IMPR） | raw **52** → `IMPR[52]` `$/M3D/Scene/WorldFloorForIAProxy` → scene #488 `TWorldFloorProxy` | 地面/地板查询代理；**不是** UserInterface |
| 6 | `MinRadiusToBeVisible` (324) | Float32 | **250.0** | 可见性最小半径阈值（单位未定） |

> 对象里的存储顺序是 `ViewVariantDescriptor, World, MeshMaterial, Camera, WorldFloorProxy, MinRadiusToBeVisible`；
> EXE 字段注册顺序是 World(+0x12c)、ViewVariantDescriptor(+0x128)、MeshMaterial(+0x124)、Camera(+0x120)、WorldFloorProxy(+0x130)、MinRadiusToBeVisible(+0x134)。两处字段集合完全一致（6/6）。

### 2.2 `Camera` — 主 3D 相机

- 类型：`TransTableReference`；原始值 u32=**3**；`IMPR[3] = $/M3D/Scene/CameraPrincipale`。
- 目标：`scene.ndfbin` 的 EXPORT[1] → **#1 `TCameraWithMover`**（top=True，3 字段：`InitialDataRecord`→#2、`LockMoveCommandName`、`UnlockMoveCommandName`）。
  - #2 `TCameraDataRecordRTTI`：Position=(-1.01,-1.01,200000)、Direction=(0.70710677,0.70710677,0)、Up=(0,0,1)、Fov=0.7853982448577881、FrontClipping=1000、BackClipping=5000000、Aspect=1。
- 共享：全 everything 的 `Camera` 字段 **114 次 / 24 类，全部 raw 3**。所以 slot 3 不能当作本类的独立开关。
- 代码：`0xf984c0` 读 `[this+0x120]` 后取 `[camera+0x188 / +0x18c / +0x190]` 三个 float → 相机世界位置；它用于给后续采样/阈值计算提供相机位置。
- 旧读法：`schema_reference` 的 `TRAN DefaultWorld` 是 `n.trans[3]`；**不是**相机。不要写 `tran:DefaultWorld`。

### 2.3 `MeshMaterial` — 视觉圆材质（→ VisionCircle.cg）

- 类型：`TransTableReference`；raw **51**；`IMPR[51] = $/M3D/Shader/MaterialVisionCircle`；everything 的 slot 51 **只有本字段使用**。
- `shaders.ndfbin` 的 EXPORT[980] → **#980 `TMeshMaterial`**（top=True，2 字段）：
  - `MaterialName`: TableString **'MaterialVisionCircle'**（shaders 的 STRG 917）
  - `MaterialPasses` → **#979 `TShaderDescriptor`**（top=True）
    - `FileName`: TableStringFile **`CommonData:/Shader/Cg/VisionCircle.cg`**
    - `_ShortDatabaseName`: **'ShaderDescriptorVisionCircle'**
    - `RenderState` → **#8 `TObjectEvaluable`**
    - `AllowedVertexTypes`: 1 项（本档未继续挖）
- 代码：`0xf9a3a0` 把 `[this+0x124]` 的地址传给 `0x7b4080`（绘制的材质参数之一）。这是 Material 被实际消费的静态证据。
- 旧读法：`TRAN MaterialBezierLine_Bichrome` 是 `n.trans[51]` 的巧合。验证材质是否生效可换 everything 内其它 MeshMaterial import 槽（候选 48/49/60/265；均未验证兼容）。

### 2.4 `ViewVariantDescriptor` — 渲染层选择（Calque_VisionCircle）

- 类型：`ObjectReference` → **`TViewVariantDescriptor` #18560**（class index 5；top=False；1 字段）。
  - `RenderLayerName` = TableString index **5908** = **`Calque_VisionCircle`**
  - #18560 的入边 **只有 1 条**：来自 #18552 的 `ViewVariantDescriptor`。
- `scene.ndfbin` 里同名 `TRenderLayer` **#140**（top=True，`_ShortDatabaseName` STRG 114 = `Calque_VisionCircle`）；在 `TScene3D #42.RenderLayers`（78 项）中 **1-based 第 77 位**（0-based index 76）。`#42.Camera`→#1、`#42.WorldToObserve`→#142 与前面两个 import 路径互相呼应。
- 代码：vtable 第 7 槽 `0xf9a3a0` 把 `[this+0x128]` 与 `[this+0x12c]` 压栈传给 `0x792550`；因此 **renderer 自己的 VVD 至少参与了绘制参数构造**。
- 对照：四个 `TGfxDescriptorPathZonePortee` 自己的 VVD 是 #18549/#18553/#18554/#18558，层名全 `Calque_Chemins`（每个入度 1）。**不要因为 ZonePortee.VVD 写 Calque_Chemins 就以为 3D 圆的层是它**——旧 T-ZP-06 的两个 VVD 分工问题现已拿到一半静态证据（renderer VVD 被读），最终实机生效层仍需 T-VC3-02。
- 改法：clone #18560 → 改 `RenderLayerName` 为 scene 里已存在的层名（如 Calque_Chemins / Calque_Opaque / Calque_Fleche_GD）→ 重指 clone #18552.ViewVariantDescriptor。TableString 写层名原文，**不是** STRG 下标。自造层名不行。

### 2.5 `World` — 世界/场景根

- 类型：`TransTableReference`；raw **0**；`IMPR[0] = $/M3D/Scene/DefaultWorld`。
- 目标：scene EXPORT #142 → **#142 `TWorld3D`**（top=True，1 字段 `LightingEnvironment`→#24 `TLightingEnvironment`）。
- 共享：全 everything 的 slot 0 有 **13 字段 / 7 类**：`TMetaCircleDrawer` 7、本类 1、`THelperVisibility` 1、`TUnitLevelBuildViewDescriptor` 1、`TGfxProperties` 1、`TMimeticWorldDescriptor` 1、`TWorldInterface.World3D` 1。全部是 raw 0。
- 代码：`0xf9a3a0` 把 `[this+0x12c]` 压栈传给 `0x792550`（与 VVD 同次调用）。
- 旧读法：`TRAN $` 是 `n.trans[0]`；唯一 raw 0 不代表指向“对象 #0”。不要写 `tran:$` / `@142`。

### 2.6 `WorldFloorProxy` — 地面/地板查询代理

- 类型：`TransTableReference`；raw **52**；`IMPR[52] = $/M3D/Scene/WorldFloorForIAProxy`；everything 的 slot 52 **只有本字段使用**。
- 目标：scene EXPORT #488 → **#488 `TWorldFloorProxy`**（top=True，**0 字段**）。scene 内还看到 **#321 `TCameraPlanarReflection.WorldFloorProxy` → #488**（即地板代理也被平面反射共用）。
- 代码：`0xf984c0` 读 `[this+0x130]` → 取 `[proxy+0xc]` 作为参数传给 `0xf974f0`（与 Camera 位置一起用于采样/阈值过滤）。0 字段不代表没运行期状态（可能由构造/初始化填内部指针）。
- 不要混：`$/M3D/Scene/WorldFloorForIAProxy` 不是 `TAreaManagerProxy`，与本档无关的 ZoneManagerDescriptor.AreaManagerProxy 旧误读不要混用；`TCommandementZoneManagerDescriptor` 等旧档该字段的正确 IMPR 是 `IMPR[55] CommandZoneManagerProxy`（E-001c）。
- 旧读法：`TRAN UserInterface` 是 `n.trans[52]`；不是 UI 资源。不要写 `tran:UserInterface` / `@488`。

### 2.7 `MinRadiusToBeVisible` — 可见性最小半径阈值

- 类型：Float32；唯一值 **250.0**（`0x437A0000`）。无其它样本，无法看取值范围。
- 代码（`0xf984c0`）：
  - 读取 Camera 的位置、WorldFloorProxy 的 `[+0xc]` → 调用 `0xf974f0` 生成一个样本结构（含 float 结果）；
  - 把该结果与 `[this+0x134]` 做 `comiss xmm0, dword ptr [esi+0x134]` → `jb 0xf98598`（若 xmm0 < 250.0 就跳过）；
  - 未跳过的样本写入 `+0x13c / +0x144 / +0x148` 的运行时数组（start/data/count）。
  - 整段入口（调用 `0xf984c0`）在 `0x97e1aa`（`re_xrefs.pkl` 一条）。
- 名字与结构支持“低于最小半径的圈/样本不显示”的推断，但**比较量究竟是世界半径、相机距离还是投影尺度，静态证据没定**；单位也未知。不要在未测前把 250 当米、像素或固定玩法值。
- 最安全实验：clone #18552 → 只改 `MinRadiusToBeVisible=2000`（下一轮 50）→ 把 #18539.VisionCircleRenderer 临时指过去 → 看视野圈（T-VC3-01）。若 clone 无效，则在备份后就地改原 #18552 并还原。

## 3. 引用关系

### 3.1 4 个直接消费者 = 4 个全局圈

| 上游 `TBaseUniteConstantes #18529` 字段 | `TGfxDescriptorPathZonePortee` | `_ShortDatabaseName` | Color | Width | 字段数 | 自己的 VVD（层） | `VisionCircleRenderer` |
|---|---:|---|---|---:|---:|---|---:|
| `GfxCercleZoneVision` | **#18539** | `GfxCercleZoneVision`（STRG 5898） | (255,255,255,255) | 360.0 | 31 | #18549（Calque_Chemins） | **#18552** |
| `GfxCercleCheminPorteeMax` | **#18540** | `GfxCercleCheminPorteeMax`（5899） | (255,66,0,255) | 2159.999755859375 | 31 | #18553（Calque_Chemins） | **#18552** |
| `GfxCercleCheminPorteeMaxRaytrace` | **#18541** | `GfxCercleCheminPorteeMaxRaytrace`（5900） | (255,66,0,255) | 1440.0 | 33 | #18554（Calque_Chemins） | **#18552** |
| `GfxCercleDispersion` | **#18546** | `GfxCercleDispersion`（5904） | (255,255,117,255) | 2159.999755859375 | 30 | #18558（Calque_Chemins） | **#18552** |

补充（来自四圈的上游数据，本轮只读复核了关键字）：四圈的 `VisibilityRange` 都是 IMPR raw 4（`$/GFX/Visibility/AllRanges/Zoom1234`）；`Material` 都是 IMPR raw 48（`$/M3D/Shader/MaterialBezierLine_Vision`；旧 ZonePortee 深档写的 `MultiRenderTypeMaterialPack_OnWater_Damage` 是 `n.trans[48]` 误读，也应按 E-001/本档勘误）；`Texture` 全 → #18550；`SizeMultiplierHelper` 全 → #18551；`GFxInstanceDirectRenderHandler` 全 → #18548。#18539 有 `ZoneVision=True`、`ConsiderObstacles=True`、无 `RayTrace`；#18541 有 `RayTrace=True`、`ConsiderObstacles=True`（详细见 ZonePortee 深档；本类只负责 4 个圈共享的那 6 个字段）。

### 3.2 入边与上游

- 全 everything 递归（含 List/MapList/Map 内的 ObjectReference）入边 = **4 条**，均为 `TGfxDescriptorPathZonePortee.VisionCircleRenderer` → #18552。**无其它类/字段/嵌套容器**引用它。
- 4 个 ZonePortee 自身各只有 1 条入边，来自唯一 `TBaseUniteConstantes` **#18529**（top=True，0 入边，19 字段）：
  - `GfxCercleZoneVision` → #18539
  - `GfxCercleCheminPorteeMax` → #18540
  - `GfxCercleCheminPorteeMaxRaytrace` → #18541
  - `GfxCercleDispersion` → #18546
- 反向 OREF 闭包：**6 个对象 / 3 个类**（#18552 + 4 个 ZonePortee + #18529）。没有别的根。
- #18529 的 EXPR 名是 `$/GFX/Everything/Base_Unite_Constante`（top 全局单例）；四圈本身各有 EXPR 名（`$/GFX/Everything/GfxCercle*`）；**#18552 没有 EXPR 名、没有短名**，只能按 id / class 找。

### 3.3 出边（1 条 OREF + 4 条 IMPR）

- OREF：`ViewVariantDescriptor` → **TViewVariantDescriptor #18560**（class 5；`Calque_VisionCircle`）。#18560 入度=1（仅 #18552）。前向 OREF 闭包 = {#18552,#18560} 2 对象。
- IMPR（不进入 OREF 闭包，但属于真实引用，E-001）：
  - `World` raw 0 → `$/M3D/Scene/DefaultWorld` → scene #142 `TWorld3D`
  - `Camera` raw 3 → `$/M3D/Scene/CameraPrincipale` → scene #1 `TCameraWithMover`
  - `MeshMaterial` raw 51 → `$/M3D/Shader/MaterialVisionCircle` → shaders #980 `TMeshMaterial` → #979 `TShaderDescriptor`（`CommonData:/Shader/Cg/VisionCircle.cg`）
  - `WorldFloorProxy` raw 52 → `$/M3D/Scene/WorldFloorForIAProxy` → scene #488 `TWorldFloorProxy`
- 无 List/MapList/Map/Blob/字符串字段；无 `_ShortDatabaseName`/`ClassNameForDebug`；无 EXPR 名。

### 3.4 全 VFS 唯一性 / 项目可达性

- 12,093 个 VFS `.ndfbin` 逐个解析：`TVisionCircle3Renderer` 只在 **everything.ndfbin**，且只有 **#18552**（6 字段、top=True）。`VisionCircleRenderer` 属性名也只在 everything 的 PROP 出现。
- `Unit_T34_85M #19914` 的 295 对象闭包：**不含 #18552/#18560**。全部 **4,846** 个单位根都到不了（按类普查：2,641 `TUniteDescriptor` + 2,204 `TUniteAuSolDescriptor` + 1 `TUniteDescriptorBarycentre`）。
- `data/editor/project.json` 对 18552 / TVisionCircle3Renderer / 18560 / Calque_VisionCircle **全 0 命中**；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类（也不含 TViewVariantDescriptor）。`/unit` 对象页面不可达。
- 因此改它 **只能走全局数据/实验 NDF 通道**，不能从某个单位的对象页改；对单位做深克隆也不会复制这一段共享视觉链。

## 4. EXE 只读证据（`data/orig/WarGame3.exe.orig`，Build 131544）

> 地址均为 32-bit VA（imagebase `0x400000`）；只读，未运行游戏，未改 EXE。

### 4.1 RTTI、基类和 vtable

- 类型名 TD **0x1f5d1c8**（名串 `.?AVTVisionCircle3Renderer@Eugen@@` 在 0x1f5d1d0）；COL **0x1c09874**；CHD **0x1c09888**。
- CHD 的 7 个基类（从派生到根）：
  1. `TVisionCircle3Renderer`
  2. `TBaseClass`（RTTI@Eugen）
  3. `TAbstractBaseClass`
  4. `TWeakAndRefCountableWithVirtualDestructor`
  5. `TWeakAndRefCountable`
  6. `TSafeCountable`
  7. `TClassWithVirtualDestructor`
- 主 vtable **0x19f043c**，10 个函数指针：
  `0xf98130, 0x5690b0, 0x9640a0, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0xf9a3a0, 0x55d5d0, 0x563b90`
- 它不是 `TGfxDescriptor` 链上的描述符类——这解释了为什么它能被 4 个 ZonePortee 当作独立 refptr 对象持有，而 NDF 里仍只有 6 个自己的字段。
- 另有与 `VisionCircle3` 查询子系统配套的 RTTI：`VisionCircle3::TRenderQuerySyncExecutor`（TD 0x1f5d1f4 / COL 0x1c098d4，vtable 0x19f0434）、`TVisionCircle3SyncHandler`、`TSingleton<TVisionCircle3SyncHandler>::Meta`、`TDeferredFunctionCallWithParams<...VisionCircle3::TParameters, TWorldFloor, TTriangleBag, ...>`。

### 4.2 类注册、字段注册与偏移

- **类注册**：`0xf997f6` 处 push 类名串 `0x19f04a8`（`TVisionCircle3Renderer`）；包装 `0xf99790` 引出 size **0x150**、构造函数/工厂 **0xf9bb10**。类名串后面紧跟 `0x19f04c0 'MinRadiusToBeVisible'`。
- **字段注册 0xf9ccd0**（注册包装 0xf9cb90；xref `push 0xf9ccd0` 在 0xf9cbbd）把以下 6 个字段绑到同一个类：

| NDF 字段 | prop_id | EXE 偏移 | 注册时用的名字串 VA | 与 NDF 类型对应的运行期类型 |
|---|---:|---:|---|---|
| `Camera` | 322 | **+0x120** | 0x193b5cc | `refptr<TCamera>` 类（另有 TPropertyFastAndDumbReadWriteField…） |
| `MeshMaterial` | 321 | **+0x124** | 0x196aa48 | `refptr<TMeshMaterial>` |
| `ViewVariantDescriptor` | 319 | **+0x128** | 0x196ad7c | `refptr<TViewVariantDescriptor>` |
| `World` | 320 | **+0x12c** | 0x193e77c | `refptr<TWorld3D>` |
| `WorldFloorProxy` | 323 | **+0x130** | 0x1964aa8 | `refptr<TWorldFloorProxy>` |
| `MinRadiusToBeVisible` | 324 | **+0x134** | 0x19f04c0 | Float32 |

- **构造器 0xf9bb10**：以 0x150 分配；先把 `this` 的 vptr=0x19f043c、`this+0x10` 的 vptr=0x19f0434；随后把 +0x120..+0x134 清 0；还调用 0x4f8280 创建查询同步对象（见 4.4）。
- **析构 0xf97ad0**：依次释放 +0x130 → +0x12c → +0x128 → +0x124 → +0x120（调用 0x54e370，带引用计数操作）——这确认 5 个 NDF 引用字段（Camera/MeshMaterial/VVD/World/WorldFloorProxy）都是 refptr 语义。
- 类大小 0x150；已用字段区 0x120..0x134（最后 0x138 仍为运行时状态预留）。

### 4.3 字段读取点（代码级证据）

- **vtable 第 7 槽 = 0xf9a3a0**：
  - `push dword ptr [esi+0x12c]`（★ World）
  - `push dword ptr [esi+0x128]`（★ ViewVariantDescriptor）
  - `call 0x792550`（与 VVD/World 相关的查询/渲染上下文构建）
  - 之后 `lea eax, [esi+0x124]`（★ MeshMaterial 的地址）压栈，`call 0x7b4080`（构造带材质的绘制对象）
  - 末尾缓存 `[esi+0x138]` 的当前绘制对象。
- **0xf984c0**（被 0x97e1aa 调用）：
  - `mov eax, [esi+0x120]`（★ Camera）→ 读 `[eax+0x188]/+0x18c/+0x190` 三 float（相机世界位置）
  - `mov eax, [esi+0x130]`（★ WorldFloorProxy）→ `push dword ptr [eax+0xc]`
  - `call 0xf974f0`（采样/几何辅助）→ `movss xmm0, [esp+0x18]`
  - `comiss xmm0, dword ptr [esi+0x134]`（★ MinRadiusToBeVisible）→ `jb 0xf98598`（小于阈值则跳过）
  - 通过阈值的样本写入 `[esi+0x144]` 数组（长度 `[esi+0x148]`，容量 `[esi+0x13c]`）。
- 这就把 6 个字段的语义分组坐实为：**相机 + 世界/层 + 材质 + 地面代理 + 最小半径**；本类没有任何半径/颜色/线宽字段，和 NDF schema 一致。

### 4.4 它自带的 QuerySync 子系统（重要但未全逆完）

- 构造器在 `0xf9bb10` 的 `0xf9bbf6` 处调用 `0x4f8280` 分配 0x78 字节，参数含字符串 `0x19f0480`（`VisionCircle3::TRenderQuerySyncExecutor`）、`0x7530`（30000）；返回指针在 `0xf9bc42` 写入 `[this+0x24]`（旧值按引用计数释放）。
- `this+0x10` 的 vtable（0x19f0434）的 RTTI 是 `VisionCircle3::TRenderQuerySyncExecutor`；另外 `TVisionCircle3SyncHandler` 继承 `TSingletonBase` / `IExecutor`，`TSingleton<TVisionCircle3SyncHandler>::Meta` 也可见。RTTI 还有 `TDeferredFunctionCallWithParams<...VisionCircle3::TParameters, TWorldFloor, TTriangleBag, ...>`。
- 含义推断（**未实机、未完全反编译**）：`VisionCircle3` 的圆环不是用纯 GFx 2D 画，而是有一套异步“渲染查询同步”管线，可能拿 `TWorldFloor`+`TTriangleBag`/AABB 做地形遮挡或采样点筛选，再交给 `TVisionCircle3SyncHandler` 单例处理。它解释了为什么本类有 `Camera`/`WorldFloorProxy`/`MinRadiusToBeVisible`，也解释了 ZonePortee 上 `RayTrace`/`ConsiderObstacles` 的配套存在（但两者的精确联动未追）。
- 已证：RTTI 名、构造器设置/分配、单例类型存在。**未证**：`0x4f8280` 具体行为、`+0x24` 指针的调用流程、三角形包是用于地形遮挡还是圆采样、以及 `0x7530` 参数的含义。

### 4.5 已证 vs 推断

| 结论 | 等级 |
|---|---|
| 6 字段偏移、类型、refptr 语义、构造/析构、vtable 读取 VVD/World/Material、阈值比较 | **确定**（静态反汇编+数据） |
| 4 个 IMPR 路径与跨文件目标、#18539/#18540/#18541/#18546 的共享关系、T-34 不可达、全 VFS 唯一 | **确定**（只读全量） |
| VVD 的 Calque_VisionCircle → scene #140 第 77 位；renderer 自己 VVD 被代码读取 | **确定**（数据+静态） |
| MinRadiusToBeVisible 的“最小可见半径”字面语义、单位、与地形/射线的联动 | **推测 / 未测** |
| “VisionCircle3 的查询同步执行器用于地形遮挡/射线” | **推测**（RTTI 存在，未逆完） |
| clone #18552 能否被引擎当普通对象消费、换材质/换层后的画面效果 | **未测**（见 T-VC3-01..05） |

## 5. 四个圈与典型样本

- 只有 **一个** `TVisionCircle3Renderer` 实例；所以“典型值”全部是同一个 #18552 的值（Camera=3、MeshMaterial=51、VVD=#18560、World=0、WorldFloorProxy=52、MinRadiusToBeVisible=250.0）。没有 A/B 样本。
- **典型链**（以视野圈为例）：

```text
TBaseUniteConstantes #18529 (top, 0 in, 19 fields)
  └─ GfxCercleZoneVision ───────────────► TGfxDescriptorPathZonePortee #18539  (GfxCercleZoneVision)
                                              ├─ Color=(255,255,255,255) Width=360.0 (#18539 的圈样式)
                                              ├─ ViewVariantDescriptor → #18549 (Calque_Chemins)
                                              └─ VisionCircleRenderer ─────► TVisionCircle3Renderer #18552
                                                                               ├─ ViewVariantDescriptor → #18560 (Calque_VisionCircle)
                                                                               ├─ Camera       IMPR[3]  → scene #1 TCameraWithMover
                                                                               ├─ World        IMPR[0]  → scene #142 TWorld3D
                                                                               ├─ MeshMaterial IMPR[51] → shaders #980 → #979 VisionCircle.cg
                                                                               ├─ WorldFloorProxy IMPR[52] → scene #488 TWorldFloorProxy
                                                                               └─ MinRadiusToBeVisible = 250.0
```

- 其余三个圈只是把上游的 #18539 换成 #18540/#18541/#18546（见 §3.1 表），共用同一 #18552。四个圈的半径分别来自游戏内视野/射程/散布数值，不是 #18552 的字段。
- 如果你要改“视野圈变成更大/更细/带地形遮挡”，改的是 ZonePortee 的 `Width`/`NombrePointPrecision`/`RayTrace`/`ConsiderObstacles` 等，不是本类；本类只影响所有四圈共用的相机/世界/材质/层/最小半径。

## 6. 怎么用 / 怎么改

### 6.1 只读定位

```powershell
python core\ndf_explore.py object 18552 --depth 1
python core\ndf_explore.py class-objs TVisionCircle3Renderer
python core\ndf_explore.py refs 18552
```

（`ndf_explore` 会把 4 个 IMPR 字段显示成旧 `TRAN[...]` 名——**不要照抄**，对照 §2.1 的 IMPR 路径。）

### 6.2 先分清“改谁”

| 想改的东西 | 改哪个对象 | 备注 |
|---|---|---|
| 圈的半径 / 显示触发 | 不是本类：#19914 单位的 ScannerConfiguration.PorteeVision 等、武器/弹药射程；圈描边只是视觉 | 本类不含半径 |
| 颜色、线宽、alpha、动画、精度、RayTrace/ConsiderObstacles | 对应 `TGfxDescriptorPathZonePortee`（#18539/#18540/#18541/#18546） | 先 clone ZonePortee 再改 #18529 的 `GfxCercle*` 指向 clone；本档不涉及 |
| 主相机（Camera） | #18552.Camera（IMPR 3） | 全局 114 字段共用 → 不要乱换 |
| 世界（World） | #18552.World（IMPR 0） | 全局 13 字段共用 → 不要乱换 |
| 材质（MeshMaterial） | #18552.MeshMaterial（IMPR 51） | 唯一本字段使用；目标 #980/#979 在 shaders；clone #18552 后换 slot 试 |
| 地面代理（WorldFloorProxy） | #18552.WorldFloorProxy（IMPR 52） | 唯一本字段使用；目标 #488 在 scene，且别动 #321 的共享 |
| 绘制层（VVD） | #18560.RenderLayerName（TableString） | #18560 仅 #18552 使用；换层也可 clone |
| 最小可见半径（MinRadiusToBeVisible） | #18552.MinRadiusToBeVisible = 250.0 | 纯 Float32，最安全的单变量入口 |

### 6.3 隔离克隆流程（建议先做 T-VC3-04）

1. 备份 `everything.ndfbin`（以及若动材质/层的 `shaders.ndfbin` / `scene.ndfbin`）。
2. `clone #18552 → g_vc`（只复制 6 字段；不要递归/不要复制下游）。
3. 若只改 VVD 层：`clone #18560 → g_vvd`，改 `RenderLayerName` 为已有层名；让 `g_vc.ViewVariantDescriptor = @g_vvd`。
4. 把目标 ZonePortee（例如 #18539）的 `VisionCircleRenderer` 改为 `@g_vc`——只这一个圈会换渲染器；其余三圈继续指向原 #18552。
5. 校验（只读）：入边/出边不变、g_vc 6/6、g_vvd 1/1、IMPR slot 仍为 0/3/51/52、`#18560` 入度 1（含新 clone 后为 2）。
6. 若要连颜色/宽度一起改：clone 对应 ZonePortee（如 #18539 → g_zp）并改其样式，再把 #18529.GfxCercleZoneVision → @g_zp；g_zp.VisionCircleRenderer → @g_vc。不要 clone #18529。
7. 进游戏对 baseline 比较；如进不去/崩溃立即还原三件套备份。

### 6.4 写值注意

- **IMPR 字段**（Camera/MeshMaterial/World/WorldFloorProxy）：值是 u32 import slot，不是字符串/TRAN 名/@id。需要保留 `0x09+0xAAAAAAAA` 的 8 字节 Reference 形态，并维持 `IMPR` ReferenceTree：改 slot 要保证树里有对应路径且不破坏别的 slot。`core/ndf_edit.py` 的 `NdfEditor.set_scalar` 不支持 `T_TRANSTABLE`（旧读法下也不该这样用），请走 `core/ndf_build.py` / lead 的统一测试写回通道。
- **ObjectReference** `ViewVariantDescriptor`：是 8 字节 `(object id, class id)`，可写 `@id`（class id 需配对 TViewVariantDescriptor）。
- **TableString** `RenderLayerName`：写 **`str:Calque_...` 原文**，不是数字；层名须存在于当前场景 `TRenderLayer`。
- **Float32** `MinRadiusToBeVisible`：写 250.0 / 2000.0 等数值，保持 IEEE float32。

## 7. 坑（浓缩版；完整 15 条见 JSON `pitfalls`）

1. **E-001 是本类第一坑**：4 个 `TransTableReference` 全是 IMPR import；旧 `schema_reference` 的四个 TRAN 名全部作废（见上）。`tran:` 写不进去，也不能当名称。
2. **不要照旧 ZonePortee 深档抄 #18552 字段值**：`MeshMaterial=MaterialBezierLine_Bichrome`、`WorldFloorProxy=UserInterface` 都是误读；正确是 `MaterialVisionCircle`、`WorldFloorForIAProxy`。
3. **同名干扰：“MaterialVisionCircle”** 在旧档里也以 `TActionCall.Action = TRAN[54] MaterialVisionCircle` 出现；那是 E-001 误读，raw 54 → `IMPR[54] $/GFX/Everything/FX_Fumigene`。不是本类这个材质。
4. **不是模块 / 不是单位链**：无 ControllerName/InitStage；没有 `_ShortDatabaseName`/EXPR；`/unit` 0 命中、project.json 0 命中、deep_clone 不含。不要试图把它挂 Modules。
5. **四圈共享 #18552**：原地改 250/VVD/材质会影响全部四个圈。只试一个圈：clone #18552（+要换的 #18560）并只改那个 ZonePortee 的 `VisionCircleRenderer`。
6. **只 clone ZonePortee 不够**：若不同时 clone #18552，四个 ZonePortee 仍指同一 renderer，改它四圈全中。
7. **跨文件目标不能只改 everything**：Camera/World/WorldFloorProxy 在 scene（#1/#142/#488）、MeshMaterial 在 shaders（#980/#979）。改它们的本体要动别的 ndfbin；尤其 #1（114 个字段）、#142（13 个字段）、#488（还服务 #321 TCameraPlanarReflection）共享面大。slot 51/52 本身只在 #18552 用，所以换 import 槽的爆炸半径小，但目标文件里的对象仍共享。
8. **两个 VVD**：ZonePortee 自己的是 `Calque_Chemins`（#18549 等）；renderer 自己的是 `Calque_VisionCircle`（#18560）。静态证据指向 renderer 的 VVD 被读；别改错对象。最终实机层仍需 T-VC3-02。
9. **层名是字符串**：`Calque_VisionCircle` 已在 scene #140（78 层中第 77）；写不存在的层名可能不画/报错（未测）。不能用 STRG 下标/数字。
10. **MinRadiusToBeVisible 的单位与几何含义未知**：250.0 只是唯一原值；别用它当米/像素的确定换算。首轮改 2000（或 50），并备份。
11. **不要用改 import slot 来试 Camera/World**：slot 3 被 114 字段/24 类共用、slot 0 被 13 字段/7 类共用；回滚范围大，且 everything 没有第二个同型槽。
12. **top=True 但无名字/EXPR 的 clone 接受度未知**：先做 T-VC3-04。也可能必须就地改 #18552（四圈共享）。
13. **写回工具**：NdfEditor.set_scalar 不支持 T_TRANSTABLE；所有 IMPR 改动要用保留 ReferenceTree 的写回；本档没改任何数据。
14. **看不到变化时先查上游**：颜色/透明/显示还受 ZonePortee 的 VisibilityRange（IMPR 4 → `$/GFX/Visibility/AllRanges/Zoom1234`）、Color/Alpha/Width、两套 VVD、PlaqueSurLeSol 等影响；改本类字段可能只是“没有明显变化”。
15. **别混淆运行时类**：`VisionCircle3::TRenderQuerySyncExecutor`、`TVisionCircle3SyncHandler` 是 EXE RTTI 类，不是 NDF 对象；NDF 对象只有 #18552 `TVisionCircle3Renderer`。

## 8. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | 做什么 | 判读 |
|---|---|---|
| **T-VC3-01-min-radius** | 备份；clone #18552→g_vc；先把 #18539.VisionCircleRenderer→g_vc（250 作 clone 对照），再改 g_vc.MinRadiusToBeVisible=2000（下一轮 50）；进遭遇战选中显示视野圈的单位（操作同 T-ZP-01），观察视野圈与其它三圈。 | 2000 时视野圈消失/被裁、50 时更完整 → 字段生效且 clone 路线可用；四圈都不变 → 字段未参与当前绘制或 clone 未被消费；四圈全变 → 有额外引用（查写入）。 |
| **T-VC3-02-renderer-vvd-layer** | clone #18552→g_vc、#18560→g_vvd；g_vvd.RenderLayerName 从 Calque_VisionCircle 改到 scene 已有层（Calque_Chemins / Calque_Opaque / Calque_Fleche_GD）；g_vc.ViewVariantDescriptor→g_vvd；#18539.VisionCircleRenderer→g_vc，其余三圈不动。对照臂：单改原 #18560 看四圈是否一起换层；单改 #18549（ZonePortee 的 VVD）看是否影响。 | 只改 renderer 的 #18560 后层叠变 → renderer VVD 生效（旧 T-ZP-06 的一半得答）；只改 #18549 才变 → ZonePortee.VVD 才生效；都不变 → 另有缓存/字段。层名必须存在。 |
| **T-VC3-03-material-slot** | clone #18552→g_vc；仅把 g_vc.MeshMaterial 的 raw slot 51 改为 everything 内另一 MeshMaterial slot（先 49 MaterialBezierLine_Bichrome，再 48 MaterialBezierLine_Vision / 60 MaterialBezierLine_BichromeStrided）；#18539.VisionCircleRenderer→g_vc；看圈是否变色/变样/消失/崩溃。 | 样式随 shader 变 → MeshMaterial 生效且可替换；不显示/崩溃 → 与 VisionCircle.cg 顶点/绘制契约不兼容，立即还原 51。 |
| **T-VC3-04-clone-acceptance** | 只 clone #18552→g_vc（6 字段同值，不递归），#18539.VisionCircleRenderer→g_vc，其余三圈仍指原 #18552；进游戏与 baseline 对照，看四圈是否正常、日志有无与 TVisionCircle3Renderer/top/导出名相关的报错或崩溃。 | 四圈正常 → clone 可被接受，可按圈隔离；视野圈消失/其余异常 → top=True 的 clone 不被接受，只能就地改 #18552（四圈全受影响）。 |
| **T-VC3-05-shared-four-inplace** | 若 clone 路线不可用（或作为共享性验证）：备份原 #18552，就地改 MinRadiusToBeVisible 250→2000（或 VVD 换层），分别触发视野圈、最大射程/带 Raytrace 最大射程圈、散布圈，看四种圈是否都变；改完还原。 | 四种圈同步变/消失 → 共享 #18552 成立；仅部分变 → 有一种圈不走该字段/该 renderer（回查数据链）。 |

## 9. 不确定项（`open_questions`，10 条完整版见 JSON）

1. **MinRadiusToBeVisible 比较的标量**：世界半径？相机距离？屏幕投影尺度？`0xf984c0` 只看到 `comiss+jb` 阈值；`0xf974f0` 的复杂公式（约 0x160 字节）未完全解码，也无社区字段文档。**已试**：全库数据/EXE 静态/搜索；**未试**：实机 + 真动态调试。
2. **材质联动**：MaterialVisionCircle / VisionCircle.cg 与 ZonePortee 的 RayTrace/ConsiderObstacles/MultiplicateurWidthObstacle 等如何联动；换 48/49/60/265 能不能画（T-VC3-03）。
3. **两套 VVD 谁生效**：renderer 的 #18560（Calque_VisionCircle） vs ZonePortee 的 Calque_Chemins（#18549 等）。EXE 明确读 renderer 的 +0x128，但 ZonePortee.VVD 的消费者未定位；T-VC3-02 未跑。
4. **clone #18552 是否被引擎接受**（top=True、无短名/EXPR）：T-VC3-04 未跑；若不能只能全局原位改。
5. **top=True 的语义**：为什么有 4 条入边还进 TOPO 根集（全库 30,258 个 top）且没有 EXPR 名？是否资源预载/类型注册/历史遗留？对 clone/加载的影响未知。
6. **scene #488 TWorldFloorProxy**（0 字段、top=True）的运行时内部状态、`+0xc` 读的是什么；它还给 #321 TCameraPlanarReflection 用，everything 内无第二个同名槽可 A/B。
7. **World/Camera 字段为何由 renderer 自己持有**，不走 ZonePortee 的 `GFxInstanceDirectRenderHandler`（#18548）？`0xf9a3a0` 把 VVD+World 传给 `0x792550`，Camera 在 `0xf984c0` 单独读；完整调用顺序/上下文未追完。
8. **两套材质分工**：ZonePortee.Material（IMPR 48 `$/M3D/Shader/MaterialBezierLine_Vision`，四圈同）与 renderer.MeshMaterial（IMPR 51 `MaterialVisionCircle`）谁决定线型/颜色/透明度哪个阶段用哪套，数据层未定。
9. **VisionCircle3 查询管线**：`TVisionCircle3SyncHandler`（TSingleton）与 `TRenderQuerySyncExecutor`（ctor 0x4f8280 / 0x7530）的职责；`TDeferredFunctionCallWithParams<...TWorldFloor, TTriangleBag,...>` 是用于地形遮挡、圆采样还是两者；RTTI 只证明存在，未全逆完。
10. **其它 ndfbin 的 `Calque_VisionCircle` 字符串**：很多 scenario/.../mapia.ndfbin 也有该字符串（12,093 文件扫描中的字符串命中之一），是否只是同名层名的场景局部引用、是否与本类 VVD 的 scene #140 有任何运行期关联未追。
11. **主 vtable 其他 9 个槽**（0x5690b0/0x557690/0x55ab50/0x55ac80/0x530b30/0x55d5d0/0x563b90 等）未逐个逆完；全部运行期行为未实机验证。

## 10. 来源与复核（也含旧档勘误）

### 10.1 本档勘误（E-001 落实）

- `data/reports/schema_reference.json:4816–4901`（TVisionCircle3Renderer）的 `samples`：`Camera=TRAN DefaultWorld`、`MeshMaterial=TRAN MaterialBezierLine_Bichrome`、`World=TRAN $`、`WorldFloorProxy=TRAN UserInterface` 全是 `n.trans[3]/[51]/[0]/[52]` 的旧显示，**不是值**。正确 → §2.1。
- `data/modules/deep/TGfxDescriptorPathZonePortee.json` / `.md`：`VisionCircleRenderer` 条目沿用了上述 4 个旧 TRAN 名；其 `Material=TRAN[48] MultiRenderTypeMaterialPack_OnWater_Damage` 也应按 E-001 重解为 `IMPR[48] $/M3D/Shader/MaterialBezierLine_Vision`（四圈 raw 都是 48）。#18539/#18540/#18541/#18546 的拓扑/颜色/宽度/其他字段不受影响。
- `docs/modules/deep/THelperVisibility.md` 近名类段：`TVisionCircle3Renderer ... World=TRAN[0] $, Camera=TRAN[3] DefaultWorld ...` 同属旧读法；应按 `IMPR[0] DefaultWorld` / `IMPR[3] CameraPrincipale` 重读。
- 旧档（TBaseUniteConstantes / TActionCall / TSequencingActionHappening 等）`TActionCall.Action=TRAN[54] MaterialVisionCircle`：raw 54 的 IMPR 是 `$/GFX/Everything/FX_Fumigene`（TActionCall.Action 是 slot 54 在 everything 的唯一使用者）；与本类 MeshMaterial 的 `MaterialVisionCircle` 只是旧显示名相同，不是同一对象。
- `TViewVariantDescriptor` 深档关于 #18560/Calque_VisionCircle/scene #140 第 77 位的事实正确；本档补上 EXE `0xf9a3a0` 读取 renderer.VVD 的证据。

### 10.2 来源

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_ERRATA.md` E-001、E-001c、E-001d。
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…D2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 328 IMPR slot）；`core/game_data.py` VFS overlay（12,093 个 `.ndfbin` 全量解析）。
- `data/reports/schema_reference.json:4816–4901`、`:4059–4070`；`data/schema/unit_schema/class_schema_all.json:13535–13576`；`docs/UNIT_SCHEMA.md:513`、`:437`。
- `pc/ndf/nonpatchable/system3d/scene.ndfbin`（21,943 B：`#1 TCameraWithMover`、`#2 TCameraDataRecordRTTI`、`#142 TWorld3D`、`#488 TWorldFloorProxy`、`#42 TScene3D`、`#140 TRenderLayer`、`#321 TCameraPlanarReflection`）。
- `pc/ndf/nonpatchable/system3d/shaders.ndfbin`（40,243 B：`#980 TMeshMaterial`、`#979 TShaderDescriptor`、`#8 TObjectEvaluable`）。
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`；imagebase 0x400000）只读 PE + capstone；`archive/shelved/reverse_engineering/re_rtti.txt:5730–5733、5814、11662–11672`；`re_xrefs.pkl`（0x19f04a8 / 0x19f04c0 / 0x1964aa8 等 xref；0xf9ccd0 / 0xf9a3a0 / 0xf984c0）。
- 既有深档：`data/modules/deep/TGfxDescriptorPathZonePortee.json/.md`、`TViewVariantDescriptor.json/.md`、`TBaseUniteConstantes.json/.md`、`THelperVisibility.json/.md`、`TGfxDescriptorPath.json/.md`（其 #18552 旧 TRAN 名按本档修正）。
- 通用文档：`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4、§2.3；`docs/UNIT_AUTHORING_GUIDE.md` 第2/5章；`docs/modules/00-overview.md`；`docs/modules/03-visual.md`（grep VisionCircle / PathZonePortee 无专节）。
- 社区/研究检索：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（材质/贴图泛论，无本类）；`archive/research/rd_mod-src/development/docs/*.md`（grep `VisionCircle3` / `MinRadiusToBeVisible` / `MaterialVisionCircle` / `WorldFloorForIAProxy` = 0 命中）；`archive/research` 全目录同样 0 命中。
- Web 搜索 2026-12-22：`"TVisionCircle3Renderer"`、`"VisionCircle3Renderer" Wargame`、`"MinRadiusToBeVisible"`、`"MaterialVisionCircle" Wargame Red Dragon`、`"Calque_VisionCircle"`、`"WorldFloorForIAProxy"` → 无类名/字段级命中；结果只有无关的机器视觉 DrawCircles、War Thunder 瞄准具和 Wargame 一般页面。
