# TDynamicPathDrawerDescriptor · 动态路径绘制器描述符

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-dynpathdrawer` · 状态 **needs_test** · 置信度 **确定**
> （类/实例/属性/引用/闭包/字段注册/RTTI 均为只读重算与反汇编；字段的视觉语义有 EXE 与 rd_mod 旁证，但本实例从未实机验证。）
>
> 机器可读版：[TDynamicPathDrawerDescriptor.json](../../../data/modules/deep/TDynamicPathDrawerDescriptor.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类）+ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）。本轮只读解析，未改 NDF，未启动游戏。

## 0. 一句话

**TDynamicPathDrawerDescriptor 是「动态绘线」的时序 / 透明度 / 裁剪 / 风格引用描述符**：全库唯一实例 `#115039` 挂在 `TWorldInterface #115030 → TPathDrawingManager #115032.PathDrawerBank['direct_path_order']` 上，为一条直连命令校验路径提供生长 0.1 s、等待 0.5 s、淡出 0.1 s、整体 `Opacity=0.5`、近/远裁剪 2250/4000、渐变状态 `#115045` 与样式路径 `#115046`。**它本身没有坐标 / 路径点 / 几何**；运行时由 `TPathDrawingManager` 按名字取出，实例化为 `TDynamicPathDrawer`。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TDynamicPathDrawerDescriptor`，class_id **306** |
| 实例 | **1**（`#115039`） |
| 声明属性 | **9** 个（NDF PROP id 1686–1694；与 `schema_reference.json` 完全一致） |
| 填充 | 9/9（100%） |
| 属性数分布 | 9 属性 ×1（无其它形态） |
| 出边 | **3** 条 ObjectReference / 3 个 distinct 目标（`#115045`、`#115046`、`#18559`）；无 List/Map/Vector |
| 入边 | **1** 条：`TPathDrawingManager #115032.PathDrawerBank['direct_path_order']` |
| 正向闭包（含自身） | **8** 个对象 / 8 类 |
| 反向闭包（含自身） | **4** 个对象：`#115039`、`#115032`、`#115030`、`#115102` |
| `top` | **False**（TOPO 成员与否） |
| 名字 | 无 `ClassNameForDebug`、无 `_ShortDatabaseName`；只能按 id 找 |
| 单位 / T-34 | **0**：T-34 #19914 BFS 295 对象不含；反向闭包无单位类，全部单位链到不了 |
| `/unit` / 工程导入 | `data/editor/project.json` 不含 `#115039/#115045/#115046/#115032/#115030/#115102`；`core/deep_clone.py` 的 13 个 CLONE_CLASSES 无路径类 |
| 定位 | 全局视觉 / UI 描述符，非模块、不进 Modules、不承载玩法数值 |

## 2. 它做什么：描述符 → 运行时 → 画面

### 2.1 在数据里的位置

```text
TWorldInterface #115030 (top=True, 0 入边, 17 字段)
  └─ PathDrawingManager → TPathDrawingManager #115032
       └─ PathDrawerBank: MapList { 'direct_path_order' (TableString) → TDynamicPathDrawerDescriptor #115039 }

TPathGroupManager #115102 (top=True, 0 入边, 4 字段)
  └─ PathDrawingManager → TPathDrawingManager #115032      （同一个 manager 的第 2 条入边）

TDynamicPathDrawerDescriptor #115039 (top=False, 9 字段)
  ├─ PathStateDescriptor → TPathStateDescriptorStraight #115045 { GradientLength=1000.0 }
  ├─ GfxPath             → TGfxDescriptorPath #115046
  ├─ HelperVisibility    → THelperVisibility #18559
  ├─ NearClipOffset = 2250.0
  ├─ FarClipOffset  = 4000.0
  ├─ Opacity        = 0.5
  ├─ GrowingDuration    = 0.10000000149011612
  ├─ WaitingDuration    = 0.5
  └─ FadingOffDuration  = 0.10000000149011612
```

`TPathDrawingManager #115032` 只有这一个字段，`PathDrawerBank` 只有一个 entry。全部 NDF 数据里没有第二条指向 `#115039` 的引用，也没有第二个 `<类, 实例>`。

### 2.2 运行时怎么被用

EXE 的只读反汇编给出如下链路（地址为本 EXE 的 VA；与 rd_mod 文档的另一个 EXE hash 不同，见 §7.6）：

1. `TPathDrawingManager` 的路径创建 wrapper 按名字查 `PathDrawerBank`（`0xb48a10`：先 `0xb494d0` 找 entry → 再 `0xb48a40`）。**EXE 里的 `direct_path_order` 字符串只出现 1 次**（文件偏移 `0x15a288c` / VA `0x19a348c`），在 VA `0xa598b0` 的函数内被立即数引用；该函数组装一个 Params（两个 Float3、颜色、计时参数、`scale=-1.0`、`end=-1.0`、`start/owned=0x0101`）并调用上述 wrapper，因此 `direct_path_order` 是被硬编码名查找的（推断）。
2. wrapper 对拿到的描述符做一次虚调用：**descriptor vtable+0x28**（本类 vtable `0x19af228` 的 slot 10 = `0xb48990`）。`0xb48990` 分配 0x5c 字节并调用运行时构造函数 `0xb46230`，得到运行时 **TDynamicPathDrawer**（RTTI 有 `TDynamicPathDrawer → TPathDrawer`）。
3. `0xb46230` 从描述符读取 **`Opacity`（+0x20）** 乘到颜色字节上（rd_mod 按其二进制说明乘的是 alpha），读取 **`PathStateDescriptor`（+0x0c）** 存到运行时 +0x10；其余计时 / 端点 / 颜色来自调用方 Params。
4. 运行时绘制 `0xb493f0` 调 PathStateDescriptor 的 vtable+0x28（Straight 是 `0xb48ce0`）。`0xb48ce0` 读 `[this+0xc]` = **GradientLength**，用两端 Float3 + 这个标量构造 0x24 字节的几何 / 渐变对象。
5. 阶段计时器在调用方参数为负时回落到描述符字段：
   - `0xb4cbc0`：运行时 +0x54 <0 → 读 **descriptor+0x24 = GrowingDuration**；
   - `0xb4ae40`：运行时 +0x50 == **-2.0** → 直接返回、不排计时器（**无限等待**）；否则 <0 → 读 **descriptor+0x28 = WaitingDuration**；
   - `0xb4af00`：运行时 +0x58 <0 → 读 **descriptor+0x2c = FadingOffDuration**。
6. RTTI 里有四个回调：`TTaskIARealtimeCallbackItem<TDynamicPathDrawer>` 的 **`OnEndDelaying` / `OnEndGrowing` / `OnEndWaiting` / `OnEndFadingOff`**。即运行时存在 4 阶段状态机：Delaying → Growing → Waiting → FadingOff。本类 NDF 没有进 Delaying 的字段（初始延时由别处控制 / 固定，未知）。
7. `0xb48a40` 对 auto-owned（`params+0x31 != 0`）路径有保护：若 start 标志 `params+0x30` 为 0，或计时参数 `params+0x1c` != `-2.0`，则**已注册但返回空句柄**。rd_mod 在另一个 EXE 构建上把这一现象记在 `grow` 参数名下；本 EXE 中 `0xb48a7e` 比较的是 `params+0x1c`，按运行时字段映射它是等待参数。两者的 `Params` 都是 `grow`、`wait` 同时为默认 `-2`，所以现象一致；不要过度外推某个槽位的名字。

> **它画的是什么？** `PathDrawerBank` 的 key 是 `direct_path_order`；`GfxPath` 的 `_ShortDatabaseName` 是 `GfxCheminDirectValidationOrdre_PathDescriptor`（法文直译：直连校验命令路径）。两者相互印证：这是**直连命令校验路径**的动态绘线模板。它在哪个界面、哪种订单（移动/攻击）出现，静态数据看不出，未实测（T-DPD-01 的场景可验证）。

### 2.3 阶段 / 字段对照

| 阶段 / 作用 | 本类字段 | EXE 证据 | 实测? |
|---|---|---|---|
| Delaying（初始延迟） | **无字段** | RTTI 有 `OnEndDelaying` 回调 | 否；时长来源未知 |
| Growing（生长） | `GrowingDuration` | `0xb4cbc0` 回落到 descriptor+0x24 | 否（rd_mod 用 `0.0` 立即） |
| Waiting（等待） | `WaitingDuration` | `0xb4ae40` 回落到 descriptor+0x28；等待参数 `-2.0` 不排计时器 | 否（rd_mod 用 `-2`） |
| FadingOff（淡出） | `FadingOffDuration` | `0xb4af00` 回落到 descriptor+0x2c | 否（rd_mod 用 `0.0`） |
| 整体透明 | `Opacity` | 构造 0xb46230 读 descriptor+0x20，乘颜色字节 | 否（rd_mod 用 `0.22` 目视可见） |
| 渐变 / 几何 | `PathStateDescriptor` → `GradientLength` | 绘制 0xb493f0 经 vtable+0x28 → 0xb48ce0 读 `[state+0xc]` | 否 |
| 路径外观 | `GfxPath` → `TGfxDescriptorPath` | 纯数据引用；#115046 的全部值已重算 | 否（T-GFXPATH 系列） |
| 近 / 远裁剪 | `NearClipOffset` / `FarClipOffset` | EXE 注册了字段；路径绘制 / 计时函数中**未定位到读取处** | 否 |
| 辅助可见性 | `HelperVisibility` → `THelperVisibility #18559` | EXE 注册 `+0x30`；上述函数中**未定位到读取处** | 否 |

## 3. 声明属性逐项（9 个；schema 为准）

| # | 属性 | 类型 | EXE 偏移 | 唯一值 | 含义 / 改法 |
|---:|---|---|---|---|---|
| 1 | `PathStateDescriptor` | ObjectReference → `TPathStateDescriptorStraight` | +0x0c | `#115045` | 状态 / 渐变描述符；其唯一字段 `GradientLength=1000.0`。运行时绘制读 `GradientLength` 造几何 / 渐变。改前 clone `#115045`。 |
| 2 | `GfxPath` | ObjectReference → `TGfxDescriptorPath` | +0x10 | `#115046` | 整条路径的外观（见 §3.2）。**18 个字段**：线宽 1250、颜色 (66,120,107,50)、箭头 2200/3200、曲率开、材质 TRAN[281]、贴图 #18550、层 `Calque_Chemins`。改外观去这里，不在本类。 |
| 3 | `NearClipOffset` | Float32 | +0x18 | `2250.0` | 近裁剪偏移（字面）；单位 / 语义未证，rd_mod clone 设 0。 |
| 4 | `FarClipOffset` | Float32 | +0x1c | `4000.0` | 远裁剪偏移（字面）；与近成对。rd_mod clone 设 0。 |
| 5 | `Opacity` | Float32 | +0x20 | `0.5` | 整体不透明度乘数（推定 0..1）；EXE 构造时乘颜色 alpha；与 `Color.A=50` 是两层。rd_mod 用 0.22（FPV）/ 0.65（datalink）。 |
| 6 | `GrowingDuration` | Float32 | +0x24 | `0.10000000149011612`（0.1） | 生长阶段时长（秒，推定）；rd_mod clone 设 0.0（立即）。 |
| 7 | `WaitingDuration` | Float32 | +0x28 | `0.5` | 等待保持时长（秒，推定）；`-2` = 原生无限等待（rd_mod 实测旁证）。 |
| 8 | `FadingOffDuration` | Float32 | +0x2c | `0.10000000149011612`（0.1） | 淡出阶段时长（秒，推定）；rd_mod clone 设 0.0（立即消失）。 |
| 9 | `HelperVisibility` | ObjectReference → `THelperVisibility` | +0x30 | `#18559` | 辅助可见性（World/Camera/RangeList 三个 TRAN）。#18559 是 5 个使用者共享的，改前 clone。 |

> 覆盖核对：9 个 name 与 `schema_reference.json` 的 `TDynamicPathDrawerDescriptor.props` 一一对应，无多无少。EXE 比 NDF 多一个 `HeightOffset`（见 §7.2，**不可写入 NDF**）。

### 3.1 PathStateDescriptor → #115045（TPathStateDescriptorStraight）

- `#115045`：`TPathStateDescriptorStraight`，`top=False`，**1 个字段 `GradientLength=1000.0`**，入度 1（仅本字段）。
- 运行时：drawer 构造把 `[descriptor+0x0c]` 存到 runtime +0x10；绘制 `0xb493f0` 取这个指针并调用 `vtable+0x28`（Straight 的 vtable `0x19af150` → `0xb48ce0`），`0xb48ce0` 读 `[this+0xc]`（GradientLength）并连同两端 Float3 构造几何 / 渐变对象。
- EXE RTTI 还存在 **`TPathStateDescriptorParabolic`**（字段 `ParabolicCurvature` +0x10）与 **`TPathStateDescriptorAutoAirFloor`**（`TakeOffTransition` +0x10、`TransitionAltitudeStartRatio` +0x14），以及基类 `TPathStateDescriptor`（本身注册 GradientLength +0xc）。**NDF 375 类里只有 `TPathStateDescriptorStraight`**，没有另两个子类、没有实例；不要手写不存在的类名。
- 改法：clone #115045 → set `GradientLength`（例如 100 / 5000）→ 重接 `drawer.PathStateDescriptor`。单位与视觉效果未测（T-DPD-04）。

### 3.2 GfxPath → #115046（TGfxDescriptorPath，直连校验曲率路径）

`#115046`：top=True、18 字段、入度 1（仅本字段）。主要值（完整 20 个声明属性 / 18 个已填的说明见 [TGfxDescriptorPath.md](TGfxDescriptorPath.md)）：

| 字段 | 值 |
|---|---|
| `VisibilityRange` | `TRAN[4] JustAfterShadingScene` |
| `_ShortDatabaseName` | `GfxCheminDirectValidationOrdre_PathDescriptor` |
| `UseCurvature` | `True` |
| `Color` | `(66, 120, 107, 50)`（RGBA，A=50 不是强度） |
| `AngularPrecision` | `20.0` |
| `VertexCountPerSection` | `4` |
| `ViewVariantDescriptor` | `#115048` → `RenderLayerName=Calque_Chemins` |
| `Material` | `TRAN[281] IntrinsicOperatorGreaterEqual`（疑似坏材质 / 占位，见 TGfxDescriptorPath 档） |
| `Texture` | `#18550` = `VirtualData:/ToutBlanc`（15 入边共享） |
| `Width` | `1250.0`（世界单位，条带线宽） |
| `ArrowLength` / `ArrowWidth` | `2200.0` / `3200.0` |
| `EndPathShapeMode` | `1` |
| `SizeMultiplierHelper` | `#18551`（17 入边共享） |
| `GFxInstanceDirectRenderHandler` | `#18548`（47 入边共享） |
| `CurvatureRatio` / `CurvatureCutOffRatio` | `1.0` / `1.0` |
| `AutoScaleArrowPathRatio` | `0.33000001311302185` |

- 它是 4 条 *direct-validation* 曲率路径里**唯一被接线的**；另 3 条 `#115093`（Attack）、`#115095`（MoveAvion）、`#115097`（AttackAvion）入度 0、top=True、没有入边，样式与本条几乎同值（层名 `Calque_Chemins_Avion`）。
- 「改外观」去 #115046：Width / Color / ArrowLength / ArrowWidth / EndPathShapeMode / UseCurvature / Material / Texture / VVD / SizeMultiplierHelper。改 #115046 本身只影响这条直连路径（入度 1），但它内部指向的 #18548/#18550/#18551 是共享件，改前 clone。参见 [TGfxDescriptorPath.md](TGfxDescriptorPath.md) §7、T-GFXPATH-02/03/05/06。

### 3.3 Opacity 与 alpha

- 唯一值 0.5。EXE 构造 `0xb46230` 读 `[descriptor+0x20]` 乘一个颜色字节（0xb46324–0xb46349），rd_mod 按其构建说明被乘的是 **alpha**，并记录运行时 `Move` 是**直接拷贝**颜色、不再乘 Opacity，所以它们更新前手工 `alpha *= 0.22`。
- #115046 的 `Color.A=50` 是路径自己的 alpha；本类 `Opacity=0.5` 是另一层（推测相乘 → 有效 A≈25/255≈9.8%，未测）。
- 改：`Opacity` 0.5 → 0.22 / 0.1 / 1.0 看变淡或变实（T-DPD-02）。0 是否全透明、>1 是否截断未知。

### 3.4 三个时长与 `-2`

- `GrowingDuration=0.1`：`0xb4cbc0` 读取，RD 的 FPV clone 设 0.0（立即出现）。
- `WaitingDuration=0.5`：`0xb4ae40` 在等待参数 == **-2.0** 时直接返回（**无限等待**，不排计时器）；其它负值时才回落到 descriptor 的该字段。rd_mod 的 FPV clone 把 `WaitingDuration` 设 `-2`，目视路径能持续存在（实机确认了线的存在与颜色、宽、纹理；无限期尚未量化验证）。
- `FadingOffDuration=0.1`：`0xb4af00` 读取；rd_mod clone 设 0.0。
- 秒是**推定**（字段名 + 计时回调）；0 是否「立即」、负值除 -2 外的行为未测。
- 注意：在本 EXE 中 `-2` 比较先发生在**运行时参数**上；descriptor 的 `WaitingDuration=-2` 只有在参数为另一个负值、触发回落时才作为普通 float 进计时器。rd_mod 把参数和字段都设为 -2，所以不能据其文档判断是哪一个在起作用（见 §7.3）。

### 3.5 裁剪偏移与 HelperVisibility

- `NearClipOffset=2250.0`、`FarClipOffset=4000.0` 是 EXE 基类 `TPathDrawerDescriptor` 注册的 Float32（+0x18 / +0x1c），字段名直译如此。当前 EXE 的路径创建 / 计时 / 绘制函数里**没定位到读取指令**；它们可能由更外层渲染或别的使用者读取。rd_mod 在 FPV 连线里把两者都设为 0，并观察到正常细线，说明 0 是可工作值。
- `HelperVisibility → THelperVisibility #18559`：`World=TRAN[0] $`、`Camera=TRAN[3] DefaultWorld`、`RangeList=TRAN[53] UILayer_3D_Label`。全库唯一实例、**入度 5**：`#18551`、`#115029 TWorldConstantes`、`#115030 TWorldInterface`、`#115039`、`#115102 TPathGroupManager`。EXE 注册了 +0x30，但上述函数未直接读它（可能是可见性系统的通用字段）。改前必须 clone #18559（T-DPD-05）。

## 4. 唯一实例 #115039 全值

`python core\ndf_explore.py object 115039 --depth 2` 的输出（float32 原值）：

```text
TDynamicPathDrawerDescriptor #115039  (9 properties set)
    PathStateDescriptor     ObjectReference -> TPathStateDescriptorStraight #115045
    GfxPath                 ObjectReference -> TGfxDescriptorPath #115046
    NearClipOffset          Float32        2250.0
    FarClipOffset           Float32        4000.0
    Opacity                 Float32        0.5
    GrowingDuration         Float32        0.10000000149011612
    WaitingDuration         Float32        0.5
    FadingOffDuration       Float32        0.10000000149011612
    HelperVisibility        ObjectReference -> THelperVisibility #18559
```

- 无 `ClassNameForDebug`、无 `_ShortDatabaseName`；`top=False`；`in_degree=1`、`out_degree=3`。不存在第二个实例或第二套配置（`duplicate_configs=[]`、`unique_config_count=1`）。
- 全库 `NDF` 9 个声明属性只有这 1 个样本；`value_counts` 每项都是 1。Float32 下 `0.1` 打印为 `0.10000000149011612` 属正常。

## 5. 引用关系

### 5.1 出边（3 条 / 3 个目标）

| 字段 | 目标 | 目标类 | 目标字段数 | 目标入度（全库） | 说明 |
|---|---|---|---:|---:|---|
| `PathStateDescriptor` | `#115045` | `TPathStateDescriptorStraight` | 1 | 1 | `GradientLength=1000.0`；top=False |
| `GfxPath` | `#115046` | `TGfxDescriptorPath` | 18 | 1 | 直连校验曲率路径；top=True |
| `HelperVisibility` | `#18559` | `THelperVisibility` | 3 | **5** | 共享：World/Camera/RangeList |

没有其它 ObjectReference；没有 List / Map / MapList / Vector / Blob 字段。

### 5.2 入边（1 条）与上游链

| 目标 | 入边数 | 源对象.字段 |
|---|---:|---|
| `#115039` | **1** | `TPathDrawingManager #115032.PathDrawerBank` 中的 key `direct_path_order`（`TableString`）→ `#115039` |

- `TPathDrawingManager #115032`：top=True，**只有 `PathDrawerBank` 1 个字段、1 个 entry**；入度 2 = `TWorldInterface #115030.PathDrawingManager` + `TPathGroupManager #115102.PathDrawingManager`。
- `TWorldInterface #115030`：top=True、0 入边、17 字段；`TPathGroupManager #115102`：top=True、0 入边、4 字段（`HelperVisibility→#18559`、`PathDrawingManager→#115032`、`DistanceScreenSpaceSplitCeil=0.07500000298023224`、`AngleScreenSpaceInDegreesSplitCeil=36.0`）。
- 无其它类/字段/Map 键指向 #115039。**全库唯一入口就是 PathDrawerBank 的 key。**

### 5.3 闭包与可达性

- **正向闭包（含自身）= 8 个对象 / 8 类**：
  `TDynamicPathDrawerDescriptor` 1（自身）、`TPathStateDescriptorStraight` 1（#115045）、`TGfxDescriptorPath` 1（#115046）、`TViewVariantDescriptor` 1（#115048）、`TGFxInstanceDirectRenderHandler` 1（#18548）、`TResourceTexture` 1（#18550）、`TPathAndArrowSizeMultiplierHelper` 1（#18551）、`THelperVisibility` 1（#18559）。`#18551` 同样指向 #18559（已计入）。
- **反向闭包（含自身）= 4 个对象**：`TDynamicPathDrawerDescriptor #115039` ← `TPathDrawingManager #115032` ← {`TWorldInterface #115030`, `TPathGroupManager #115102`}。**没有单位 / 模块类**。
- 只读 BFS：从 `TWorldInterface #115030` 可达 18,364 个对象，含 #115039；从 `TPathGroupManager #115102` 可达 10 个，含；从 `TBaseUniteConstantes #18529` 41 个、`TGamePhaseManagerDescriptor #18571` 61 个、`Unit_T34_85M #19914` 295 个，均不含。

### 5.4 共享

- `#18559 THelperVisibility`：**入度 5**（#18551、#115029、#115030、#115039、#115102）——共享。
- `#115046` 本身入度 1（本 drawer 私有），但**下游**共享：`#18548` 47 入边、`#18550` 15、`#18551` 17；`#115048` 入度 1（仅 #115046）。
- `#115045` 入度 1（本 drawer 私有）。
- `#115039` 本身入度 1（仅 #115032），但它本身是唯一实例——**直接改 #115039 的字段影响范围就是 direct_path_order 这一条绘制**。

## 6. 典型样本链

```text
[direct_path_order 直连校验路径 · 唯一]
TWorldInterface #115030 (17 字段, top, 0 入边)
  └─ PathDrawingManager → TPathDrawingManager #115032
       └─ PathDrawerBank: { 'direct_path_order' → TDynamicPathDrawerDescriptor #115039 }
            ├─ PathStateDescriptor → TPathStateDescriptorStraight #115045 { GradientLength=1000.0 }
            ├─ GfxPath → TGfxDescriptorPath #115046
            │     VisibilityRange=TRAN[4] JustAfterShadingScene; UseCurvature=True;
            │     Color=(66,120,107,50); Width=1250; ArrowLength=2200; ArrowWidth=3200;
            │     EndPathShapeMode=1; VertexCountPerSection=4; AngularPrecision=20.0;
            │     Material=TRAN[281] IntrinsicOperatorGreaterEqual; Texture=#18550 (ToutBlanc);
            │     ViewVariantDescriptor=#115048 (Calque_Chemins); SizeMultiplierHelper=#18551;
            │     GFxInstanceDirectRenderHandler=#18548; CurvatureRatio=1.0;
            │     CurvatureCutOffRatio=1.0; AutoScaleArrowPathRatio≈0.33
            ├─ HelperVisibility → THelperVisibility #18559 (共享 5 入边)
            │     World=TRAN[0] $; Camera=TRAN[3] DefaultWorld; RangeList=TRAN[53] UILayer_3D_Label
            ├─ NearClipOffset=2250.0; FarClipOffset=4000.0; Opacity=0.5
            └─ GrowingDuration=0.1; WaitingDuration=0.5; FadingOffDuration=0.1
```

- 同一 path 类还有 3 条无入边的备用 / 孤儿（`#115093/#115095/#115097`，Calque_Chemins_Avion），可换给 `GfxPath` 做实验（T-DPD-07 / T-GFXPATH-06）。
- 另一条含 13 条 `TGfxDescriptorPath` 的全局样式网（GfxChemin/GfxCheminGhost、ZoneManager 的 5 个反馈、Spawn 路径等）**不经过**本 drawer；见 [TGfxDescriptorPath.md](TGfxDescriptorPath.md) §4。

## 7. EXE 证据

### 7.1 RTTI 继承（只读解析 TypeDescriptor/ClassHierarchyDescriptor）

```text
TDynamicPathDrawerDescriptor
  → TPathDrawerDescriptor
      → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor
          → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor
```

- 运行时 `TDynamicPathDrawer → TPathDrawer`；`TPathStateDescriptorStraight → TPathStateDescriptor → 同一基础链`；`TPathDrawingManager → TBaseClass…`；`TPathGroupManager → TBaseClass… → IExecutor`。
- RTTI 名与相关对象见 `archive/shelved/reverse_engineering/re_rtti.txt:7466-7497`（其中还列出 `TPathStateDescriptorParabolic`、`TPathStateDescriptorAutoAirFloor`、四个 `OnEnd…` 回调、`TStringFastHashMap<TEugString, refptr<TPathDrawerDescriptor const>>` 等）。

### 7.2 NDF 9 字段 vs EXE 10 字段（唯一差：HeightOffset）

| 类 | EXE 字段注册（偏移） |
|---|---|
| `TPathDrawerDescriptor`（0xb4b970） | `PathStateDescriptor` +0x0c、`GfxPath` +0x10、**`HeightOffset` +0x14**、`NearClipOffset` +0x18、`FarClipOffset` +0x1c |
| `TDynamicPathDrawerDescriptor`（0xb4b8e0） | `Opacity` +0x20、`GrowingDuration` +0x24、`WaitingDuration` +0x28、`FadingOffDuration` +0x2c、`HelperVisibility` +0x30 |

- 两类构造函数（`0xb4a810` / `0xb4a750`）把各自字段**全部清零** → 没有非零默认值；NDF 的唯一实例又把 9 个字段全部填满。
- **`HeightOffset`** 只在 EXE 基类注册表里；`schema_reference` 和 NDF 对象的 9 个属性都没有它。按 `docs/NDF_DATA_GRAMMAR.md` §1.3 严格 schema，不能往 NDF 对象写未声明属性，因此本档案以 **9 个为可写字段**。`HeightOffset` 是否被引擎读取、是什么单位未定位（推测是路径竖直高度偏移）；放入 JSON `runtime_fields`，错误写会非法。
- 类工厂：`TPathDrawerDescriptor` 0xb482b0（ctor 0xb4a810，名字 0x19af2d0）；`TDynamicPathDrawerDescriptor` 0xb48200（ctor 0xb4a750，名字 0x19af334）；`TPathDrawingManager` 0xb48360（ctor 0xb4a8b0，名字 0x19af378，字段 0xb4ba00）。三者都按 0xac 大小建类对象。

### 7.3 创建 / 计时 / 颜色 / 渐变

- 描述符虚方法 slot +0x28 = `0xb48990` → 运行时构造 `0xb46230`；构造读 descriptor +0x20（Opacity，乘颜色字节）与 +0x0c（PathStateDescriptor）；运行时对象大小 0x5c。
- 计时回退：`0xb4cbc0` 读 runtime+0x54 <0 → descriptor+0x24；`0xb4ae40` 读 runtime+0x50 == -2.0 → 返回；<0 → descriptor+0x28；`0xb4af00` 读 runtime+0x58 <0 → descriptor+0x2c。等待的 -2.0 常量在 VA `0x194b7f0`。`0xb48a40` 的 auto-owned 空句柄保护：`params+0x31 !=0` 时，若 start 标志 `params+0x30 == 0` 或 `params+0x1c != -2.0` → 返回 0。
- 绘制 `0xb493f0` → PathState vtable+0x28（Straight 0xb48ce0）；`0xb48ce0` 读 `[state+0xc]` GradientLength 并造 0x24 字节对象。
- `TPathStateDescriptorStraight` 构造 0xb4ab90（vtable 0x19af150）；基类构造 0xb4aa00 注册 `GradientLength` +0xc（0xb4bb70）。Parabolic 构造 0xb4ab10（vtable 0x19af180，+0x10 `ParabolicCurvature`）；AutoAirFloor 构造 0xb4aa80（vtable 0x19af1b0，+0x10 `TakeOffTransition`、+0x14 `TransitionAltitudeStartRatio`）。
- 等待 `-2` 的含义：`0xb4ae40` 先比较运行时等待参数与 -2.0（相等则**不排计时器**、直接返回），负值才回落到 descriptor+0x28；所以 rd_mod 同时把 param 和 descriptor 设 -2 时，按本 EXE 是**参数**触发了无限等待。此差异只影响「-2 到底写在哪」的解释，不改变“-2 是特殊分支”的结论。

### 7.4 key 名与调用点

- EXE 中 `direct_path_order` 只出现 1 次：文件偏移 `0x15a288c`（VA `0x19a348c`）；唯一立即数引用在 VA `0xa599fe`，位于 0xa598b0 起始的函数。该函数组装 Params 后调 `0xb48a10`（wrapper）。`direct_path_order` 是被同名查找的（推断）。
- 没有发现第二个写死的 drawer key；`PathDrawerBank` 只有 1 项。新增项只有被代码按名 `CreatePath` 调用才会画（T-DPD-06）。

### 7.5 旧档案

`archive/shelved/bigmek_data/schema/component_audit.json:47960-48167`（及 7077-7098）旧审计：1 实例、9 prop、0 documented、5 translated；与本次一致，但没有解释字段语义。

### 7.6 与 rd_mod 的版本差异

- rd_mod 文档的 EXE SHA-256 是 `5eaa6d…`（见 `archive/research/rd_mod-src/development/docs/FPV.md:90`），本档的 `WarGame3.exe.orig` 是 `fe70e785…`，**非同一构建**。rd_mod 的地址（B44C40 等）在本 EXE 上不可直接复用；本档的地址是重新反汇编所得。
- rd_mod 的工程成果（原生连线克隆）是**行为旁证**：克隆 #115045/#115046/#115039 + append `rd_fpv_link` 后，TPathDrawingManager 能按名创建路径；目视确认纹理、粗细（Width=125）与透明度 0.22；`WaitingDuration=-2` 与 `-2` 参数能避免句柄为空；B49140 直接拷贝颜色、构造才乘 Opacity（见 `fpv.md:305,315,323,353,358`、`native_link.h`、`fpv/build_data.py:313-325`、`datalink/build_data.py:14-20`）。

## 8. 怎么用 / 怎么改

### 8.1 看

```powershell
python core\ndf_explore.py object 115039 --depth 2
python core\ndf_explore.py object 115032 --depth 2
python core\ndf_explore.py object 115045 --depth 2
```

- 只能按 **id**：无 `ClassNameForDebug`、无 `_ShortDatabaseName`。
- `/unit` / T-34 链到不了；`data/editor/project.json` 没有这些对象。要看只能 NDF 工具 / 全表编辑器。
- 从根找：`TWorldInterface #115030`（`PathDrawingManager`）或 `TPathGroupManager #115102`（同样 `PathDrawingManager`）。

### 8.2 改原实例（只影响这一条）

`#115039` 的入度 1 → 就地改它自己的 9 个字段只影响 `direct_path_order`。仍建议备份，且引用字段的变化可能牵动共享目标：

```text
# 改时序 / 透明度（不改引用，安全）
set #115039 GrowingDuration 0.5
set #115039 WaitingDuration 2.0
set #115039 FadingOffDuration 0.5
set #115039 Opacity 0.8

# 改渐变（先 clone #115045）
clone #115045 -> my_state ; set my_state GradientLength 500.0
set #115039 PathStateDescriptor @my_state

# 改外观（先 clone #115046；它入度 1，但内部资源共享）
clone #115046 -> my_gfx
set my_gfx Width 600.0
set my_gfx Color 255,0,255,255
set #115039 GfxPath @my_gfx
```

### 8.3 新增一条自己的动态路径（rd_mod 实际做法）

来源：`archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py:313-325`、`datalink/build_data.py:14-20`、`fpv/native_link.h`。

```text
clone #115045 -> link_state        # TPathStateDescriptorStraight, GradientLength=1000
clone #115046 -> link_gfx          # TGfxDescriptorPath（然后改样式）
   set link_gfx UseCurvature False, Width 125.0, ArrowLength 0.0, ArrowWidth 0.0, EndPathShapeMode 0
clone #115039 -> link_path         # TDynamicPathDrawerDescriptor
   set link_path PathStateDescriptor @link_state
   set link_path GfxPath @link_gfx
   set link_path NearClipOffset 0.0, FarClipOffset 0.0, Opacity 0.22
   set link_path GrowingDuration 0.0, WaitingDuration -2.0, FadingOffDuration 0.0
# append，不要覆盖原 direct_path_order
PathDrawerBank = 原 Bank + [ ['rd_fpv_link', @link_path] ]
# 再由原生/自有代码用 TPathDrawingManager CreatePath 按 'rd_fpv_link' 创建
```

- 只 clone / append 不会自己画；必须有人按新 key 调用创建（rd_mod 是 DLL 调原生 CreatePath）。
- 不要覆盖原 `direct_path_order` 的 key 或值（会改变直连校验路径）。
- 若还要改 `#18548/#18550/#18551/#18559`，先 clone 再重接（入度 47/15/17/5）。

### 8.4 「想改什么 → 动哪里」

| 想改 | 字段 / 做法 | 备注 |
|---|---|---|
| 生长速度 | `GrowingDuration` | 推测秒；rd_mod 0 = 立即 |
| 停留多久 | `WaitingDuration` | `-2` 无限等待（rd_mod）；0 待测 |
| 淡出速度 | `FadingOffDuration` | rd_mod 0 = 立即 |
| 整线透明 | `Opacity` | 与 `GfxPath.Color.A` 两层；先测 T-DPD-02 |
| 渐变 / 带状几何 | `PathStateDescriptor` → clone #115045 改 `GradientLength` | 单位未证；T-DPD-04 |
| 线宽 / 颜色 / 箭头 / 曲率 / 材质 | 改 `GfxPath` 的目标 #115046（或 clone 它） | 不在本类字段里 |
| 换一条曲率路径（含备用 avion 层） | 把 `GfxPath` 指 `#115093/#115095/#115097` | 3 条孤儿；T-DPD-07 / T-GFXPATH-06 |
| 裁剪 | `NearClipOffset` / `FarClipOffset` | 语义未证；rd_mod 设 0；T-DPD-03 |
| 可见性 / 层 | `HelperVisibility` → clone #18559 改 World/Camera/RangeList | 共享，先 clone；T-DPD-05 |
| 边界框 / 名字 / 坐标 | **不存在**；坐标与路径点由运行时给 | 不要找 waypoint 字段 |

## 9. 坑

1. **不是模块 / 不是单位子对象**：没有 `ControllerName` / `InitStage`；不能进 Modules；所有单位链都到不了。
2. **schema 为准**：NDF 只有 9 个字段。EXE 的 `HeightOffset`（+0x14）不在 schema，**不能写**；不要把 EXE 的 10 字段当可写清单。
3. **没有几何**：9 个字段没有 List/Vector；没有路径点/Bezier/时间轴。坐标来自运行时调用；只是样式 + 动画 + 裁剪。
4. **唯一入边是 MapList 的 key**：`PathDrawerBank['direct_path_order']`，不是普通属性；改 key 会按名查不到（T-DPD-06 验证），新增条目也只能 append（rd_mod）。
5. **共享下游**：`#18559` 5 入边；`#18548` 47、`#18550` 15、`#18551` 17。改它们会让多处同时变；必须先 clone 再重接。
6. **#115046 入度 1 ≠ 可以乱改**：它下面引用的贴图/材质层/缩放助手/渲染处理器是共享的。
7. **没有默认值可依赖**：`schema_reference` 只记 uses；全部 9 个字段都填了。删字段会使构造默认 0 / 空引用；不要删。
8. **Opacity ≠ Color.A**：原 Color.A=50，Opacity=0.5，二者如何合成未测；rd_mod 证明运行时颜色更新可覆盖构造时的 opacity 效果，改色时要自己算 alpha。
9. **`WaitingDuration=-2`**：本 EXE 的 -2 特判在运行时等待参数上（先比较、再回落 descriptor）；字段写 -2 的实际效果依赖调用方传参，不能简单地说「把字段设 -2 就一定无限」。rd_mod 的表观成功可能是参数 -2 触发的。
10. **3 条 orphan 路径不是本类实例**：它们是 TGfxDescriptorPath（`#115093/#115095/#115097`），不要与本类 9 字段混淆。
11. **NDF 没有 Parabolic / AutoAirFloor**：EXE RTTI 有类名，NDF 只有 Straight。手写不存在的类名不行。
12. **没有调试名**：`ClassNameForDebug` / `_ShortDatabaseName` 都没有；`ndf_explore object` 只能按 id 115039。
13. **本档案未实测**：所有判读来自只读数据/EXE 反汇编 + rd_mod 在不同 EXE 构建上的行为旁证。实验版 NDF 之前请备份，**不要直接在正式数据上按推断改**。

## 10. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | 一句话 | 判读 |
|---|---|---|
| **T-DPD-01** | 实验版 clone #115039，接回 #115032.PathDrawerBank['direct_path_order']；单变量：GrowingDuration 0→0.5→1.0；WaitingDuration 0→2.0→-2.0；FadingOffDuration 0→0.5→1.0；下右键直连命令看变化。 | 各时段是否仅改对应阶段；-2 是否无限等待；全无变化则可能不是该 UI 路径。 |
| **T-DPD-02** | Opacity 单变量 1.0→0.5→0.22→0.1→0.0；再做 Opacity=0.22 + Color.A=50/255 对照。 | 变淡 = 整体 alpha 乘数；无变化 = 被运行时颜色更新覆盖或未消费。 |
| **T-DPD-03** | NearClipOffset 2250→0/4000/-2250；FarClipOffset 4000→0/2250/20000；看直连线消失 / 端点截断 / 无变化。 | 是否相机 / 距离裁剪偏移；无变化则字段未被这条路径消费。 |
| **T-DPD-04** | clone #115045，GradientLength 1000→100/5000/0；接回 #115039.PathStateDescriptor。 | 渐变段长度或带状几何是否变化；不变则可能是其它 state 类型/调用方使用。 |
| **T-DPD-05** | clone #18559（World/Camera/RangeList），只让 #115039.HelperVisibility 指 clone；逐项换 RangeList / World / Camera 的真实 TRAN。 | layer / 遮挡 / 可见性改变 → 字段参与可见性控制；否则用途另在别处。 |
| **T-DPD-06** | 把 PathDrawerBank 的唯一 key `direct_path_order` 改名；另版在原 key append ['rd_test', clone #115039] 但不调用 CreatePath。 | 改名后线消失 → key 按名硬编码；只 append 不调用无新线 → 必须代码创建。 |
| **T-DPD-07** | #115039.GfxPath 改指 #115093 / #115095 / #115097；其它字段不变，看直连线样式/层是否改变。 | 变 → GfxPath 是运行时样式指针且 orphan 可互换；不变 → 直连路径可能仍用 #115046 或界面不走该 bank。 |

## 11. 不确定项

- `NearClipOffset` / `FarClipOffset` 的单位和真实语义；当前 EXE 路径函数未定位到读取处。
- `HeightOffset`（EXE 基类 +0x14）未在 NDF，是否有运行时消费者、默认 0 是否等无偏移。
- `Opacity` 与 `GfxPath.Color.A` 的合成公式；构造时一次还是每帧；rd_mod 的 Move 直拷能否代表原路径行为。
- 三个 Duration 的单位（推定秒）、0/负值语义；Delaying 阶段的时长与来源（无 NDF 字段）。
- `WaitingDuration=-2` 在 descriptor 字段与运行时参数两层之间的关系（见 §7.3）。
- `HelperVisibility` / #18559 三个 TRAN 的精确作用点。
- `GradientLength` 的单位与视觉（渐变长度 / 带状几何）；Parabolic/AutoAirFloor 为何没有 NDF 实例。
- `direct_path_order` 对应的准确界面 / 指令时机；是否只在右键移动/攻击时出现。
- 两个根（TWorldInterface、TPathGroupManager）都指向 #115032，运行时各自何时使用；哪个控制 HelperVisibility/Distance/Angle。
- EXE 中 -2 特判 / 空句柄保护的语义与 rd_mod 构建的差异。
- 直接改 #115039 是否影响全部直连校验场景、多人同步、存档/反作弊。
- 其它 NDF 包 / 脚本是否也按名引用 `direct_path_order`（本轮只扫 everything.ndfbin）。

## 12. 来源

- `docs/modules/DEEP_PLAN.md` §2。
- `data/reports/schema_reference.json` → `TDynamicPathDrawerDescriptor`（objects=1；9 props）。
- `docs/UNIT_SCHEMA.md:590-602`（590 TPathDrawingManager、597 本类、599 TPathStateDescriptorStraight、602 TPathGroupManager）。
- `docs/NDF_DATA_GRAMMAR.md:42-69`（对象/值类型、严格 schema、无继承、稀疏实例）。
- `docs/modules/03-visual.md`（旧浅层视觉文档；grep `DynamicPathDrawer|PathDrawer|PathState|GradientLength` 0 命中）；`docs/modules/00-overview.md`（0 命中）。
- `docs/modules/deep/TGfxDescriptorPath.md:142,178,210-216,251-261,336-354,370,404` 与 `TGfxDescriptorPath.json`（#115046 全值、PathDrawerBank['direct_path_order']、rd_mod 克隆改法、T-GFXPATH-02/06）。
- `docs/modules/deep/TViewVariantDescriptor.md:107`（#115046→#115048→Calque_Chemins ←本 drawer）。
- `docs/modules/deep/TResourceTexture.md:53,94,162,223`；`docs/modules/deep/TGFxInstanceDirectRenderHandler.md:78`；`docs/modules/deep/TBaseUniteConstantes.md:158`。
- `archive/research/rd_mod-src/fpv.md:305,315,323,353,358,455`（原生按名创建、clone #115039/#115046/#115045、Width=125 世界单位、Opacity=0.22、WaitingDuration=-2、颜色/目视可见）。
- `archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py:313-325`；`.../datalink/build_data.py:14-20`；`.../fpv/native_link.h:7-16,34-41,56-96`；`.../fpv/verify_data.py:28-30`；`.../datalink_revision/verify_data.py:48`。
- `archive/research/rd_mod-src/development/docs/FPV.md:90`（另一 EXE hash，版本差异）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（社区视觉参数文档；grep path/drawer/PathState/GradientLength 0 命中）。
- `archive/shelved/reverse_engineering/re_rtti.txt:7466-7497`（TPathState 家族、TPathDrawerDescriptor、TDynamicPathDrawerDescriptor、TDynamicPathDrawer、TPathGroupManager、OnEnd… 回调、TStringFastHashMap 类型）。
- `data/orig/WarGame3.exe.orig` 只读扫描 + capstone：类工厂 0xb48200/0xb482b0/0xb48360/0xb48410；字段注册 0xb4b8e0/0xb4b970/0xb4ba00；构造 0xb4a750/0xb4a810；创建 0xb48990→0xb46230；计时 0xb4cbc0/0xb4ae40/0xb4af00；PathState 0xb48ce0；direct_path_order 函数 0xa598b0 / 引用 0xa599fe / 字符串文件偏移 0x15a288c。
- `archive/shelved/bigmek_data/schema/component_audit.json:47960-48167,7077-7098`（旧审计 1/9，无解释）。
- `data/editor/project.json`（无这些 id）；`core/deep_clone.py:19-32`（CLONE_CLASSES 13 类无路径类）。
- web_search 2026-12-22：`"TDynamicPathDrawerDescriptor"`、`"PathDrawerBank" Wargame`、`"TPathStateDescriptorStraight" GradientLength` —— 无相关命中（仅同名无关代码）。
