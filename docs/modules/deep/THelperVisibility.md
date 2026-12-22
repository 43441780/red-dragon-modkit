# THelperVisibility 深度档案（batch36）

> 2026-12-22 · 子 Agent `deep-helpervisibility` · 数据为 `data/ndf/everything.ndfbin` 全量只读重算，EXE 为 `data/orig/WarGame3.exe.orig` 只读静态反汇编 · 所有 tests 均为 `not_run`。
> 任务：tree `tree-e9f89db125b1e7f9` · task `deep-375`。

**一句话**：THelperVisibility（辅助可见性）是全库唯一实例 `#18559` 的 **3 字段可见性上下文**：`World → TWorld3D($)`、`Camera → TCamera(DefaultWorld)`、`RangeList → TVisibilityRangeContainer(UILayer_3D_Label)`。它本身不画东西、没有坐标/距离阈值、不在单位链；被 5 个辅助显示/路径系统共享，其中 `#18551` 再覆盖 13 个 `TGfxDescriptorPath` + 4 个 `TGfxDescriptorPathZonePortee`。

| 项 | 值 |
|---|---|
| class | `THelperVisibility`（NDF classes 索引 **54**） |
| title_zh | 辅助可见性 |
| status / confidence | `needs_test` / `推测`（结构与类型=确定；用途=推断，未实机） |
| NDF 实例 | **1**：`#18559`，`top=True`，object offset `1255811` |
| 声明字段 / 填充 | **3 / 3**（100%） |
| 直接入边 / 出边 | **5 / 0**（5 个源类） |
| 正向闭包 | 1 个对象（只有自身；没有 ObjectReference 出边） |
| 反向闭包 | **33 个对象 / 18 个类**，最大深度 5，内部边 52，入度-0 根 8 个 |
| 在 T-34-85M `#19914` 里？ | **否**（BFS 295 对象）；任何单位根都到不了 |
| ClassNameForDebug / `_ShortDatabaseName` | 无 / 无 |
| EXE 运行时对象大小 | **0x48 B**（NDF 只序列化其中 3 个 refptr） |

## 1. 它是什么（schema 为准）

THelperVisibility 是辅助绘制共用的 **“在哪个世界、用哪台相机、按哪组可见范围”三件套引用容器**。

- NDF 侧三个字段（`World`、`Camera`、`RangeList`）的 schema 类型都只是 `TransTableReference`，值分别是 `TRAN[0] $`、`TRAN[3] DefaultWorld`、`TRAN[53] UILayer_3D_Label`。
- EXE 侧它们不是裸整数：字段属性 vtable 的 RTTI 分别是
  - `TPropertyFastAndDumbReadWriteField<refptr<TWorld3D>>`（World，原生偏移 **+0x34**）
  - `TPropertyFastAndDumbReadWriteField<refptr<TCamera>>`（Camera，**+0x28**）
  - `TPropertyFastAndDumbReadWriteField<refptr<TVisibilityRangeContainer>>`（RangeList，**+0x38**）
- 它是**数据对象**，不负责绘制；所有运行时几何、阈值、颜色仍在下游对象（`TGfxDescriptorPath` 等）和渲染代码里。它也没有 `ControllerName`/`InitStage`/模块表字段，不是单位模块。
- 5 个直接引用者（见 §3）都是路径、箭头/圈样式、3D 标签、路径分组之类“辅助显示/反馈”系统。

### 1.1 用途推断与唯一已定位的读取点

可以确认的结构：

1. 类名 `THelperVisibility`、字段 `World/Camera/RangeList`，5 个引用者全都是路径/箭头/3D 标签/反馈系统。
2. 唯一静态可见的读取点：`TWorldConstantes #115029.HelperVisibility`（EXE 偏移 +0x1c）在 `0xA98E54`（取 singleton）`0xA98E5E`（取 `[eax+0x1c]`）被读出，`0xA98E61` 调用 `0x71D190`。
3. `0x71D190` 只做 `mov ecx,[ecx+0x2c]; jmp 0x5a3860`：取 helper 的运行时缓存对象，再调用 `0x5A3860`。
4. `0x5A3860` 先调 `0x5A77B0`（把入参三维点用 `ecx` 对象 0x10..0x50 处的 4×4 矩阵变换，检查 w / 做齐次除法），然后对 4 个浮点值与常量边界做比较，返回一个布尔。**这不是“画线/改色”，而是“一个三维点经投影后是否在视野/屏幕边界内”的谓词形态。**
5. 该布尔为 0 时，`0xA98E00` 走 `0xA99370(tag=0x17)` 分支；非 0 时继续 `0xBB6430`。

因此本档把用途概括为：**辅助对象/标签的可见性（投影/屏幕范围）判定上下文**。但另 4 个消费者的直接读点没有定位，所有视觉结果未实测；不要把它当成已证的“可见性总开关”。

### 1.2 它不是什么（近名/近形陷阱）

| 近名对象 | 区别 |
|---|---|
| `TVisibilityModuleDescriptor`、`TModernWarfareVisibilityRollRule(Descriptor)` | 战斗侦察/隐形/视野规则，和本类没有引用关系。 |
| `TVisionCircle3Renderer #18552` | 3D 视野圈渲染器，自己内嵌 `World=TRAN[0] $`、`Camera=TRAN[3] DefaultWorld`、`MeshMaterial`、`MinRadiusToBeVisible`、`ViewVariantDescriptor`、`WorldFloorProxy`，**不指向** THelperVisibility；4 个 ZonePortee 引用它。 |
| `TVisibilityRangeContainer #115031` | `TWorldInterface.VisibilityRangeZooms` 指向的 1 字段容器（`ItemList=[TRAN198,274,275,276]`）；是本类 `RangeList` 的原生目标类型在 NDF 中的唯一实例，但**不叫** `UILayer_3D_Label`。 |
| `TGfxDescriptorPath` / `TGfxDescriptorPathZonePortee` | 它们**没有** `HelperVisibility` 字段；只有 `SizeMultiplierHelper → #18551 → HelperVisibility → #18559` 两跳。 |
| `VisibilityRange` 字段（多种 GFx 描述符） | 是一个单独的 TRAN pass/层 token（如 `TRAN[4] JustAfterShadingScene`），不是本类的 `RangeList` 容器。 |

## 2. 唯一实例与全部声明属性

`THelperVisibility` 在 NDF 中只声明 3 个属性（property id 328/329/330，按对象原始顺序 = World, Camera, RangeList），恰好 1 个对象、3/3 全填、无额外字段：

| # | 字段 | NDF 类型 | 实例值 | 原生类型 / 偏移 | 说明 |
|---:|---|---|---|---|---|
| 1 | `World` | `TransTableReference` | `TRAN[0] $` | `refptr<TWorld3D>` / **+0x34** | 世界/3D 场景引用；`$` 是全局 World token。 |
| 2 | `Camera` | `TransTableReference` | `TRAN[3] DefaultWorld` | `refptr<TCamera>` / **+0x28** | 默认相机；名字带 World 但类型是 Camera。 |
| 3 | `RangeList` | `TransTableReference` | `TRAN[53] UILayer_3D_Label` | `refptr<TVisibilityRangeContainer>` / **+0x38** | 可见范围容器名；全库只此一次使用。 |

### 2.1 World — 世界/3D 场景

- 唯一值：`TRAN[0] $`。NDF 中 World 字段共 **13 次 / 7 个类**，全部都是 `$`：`THelperVisibility` 1、`TVisionCircle3Renderer` 1、`TMetaCircleDrawer` 7、`TGfxProperties` 1、`TMimeticWorldDescriptor` 1、`TUnitLevelBuildViewDescriptor` 1、`TWorldInterface.World3D` 1。
- EXE `TPropertyFastAndDumbReadWriteField<refptr<TWorld3D>>`；注册 0x71FC20 中通过 `0x6DD1F0("World", 0, 0x34)`，属性 vtable 0x1968270；原生字段偏移 **+0x34**。
- 改法：NDF/编辑器写 `tran:$`，不要写 `@id` 或路径。全库没有第二个已知 TWorld3D token；失配/空引用后果未测（T-HV-03）。
- 坑：不要与 `Camera` 的 `DefaultWorld` 混。`DefaultWorld` 是相机 token，尽管名字像世界。

### 2.2 Camera — 相机

- 唯一值：`TRAN[3] DefaultWorld`。Camera 字段共 **114 次 / 24 个类**，全部是 `DefaultWorld`（例：`TDepictionMissileSelector` 55、`TCosmeticSkeletalAnimationOperatorDesc` 27、`TMetaCircleDrawer` 7、`TModernWarfareLabelTransformation` 4、`TVisionCircle3Renderer` 1、`TGfxDescriptorTexte` 1 …）。
- EXE `TPropertyFastAndDumbReadWriteField<refptr<TCamera>>`；`0x6E7EC0("Camera", 0, 0x28)`，属性 vtable 0x1968F54；偏移 **+0x28**。
- EXE 方法 `0x71A4C0`（主 vtable slot 7）会读 `[this+0x28]` 相机，经 `0x59DF50` 刷新对象 `+0x2C` 与 `+0x30` 两个内部缓存（不是 NDF 字段）。
- 改法：`tran:DefaultWorld`。NDF 中无第二个已验证 TCamera token；T-HV-03 用 `$` 做失配对照。

### 2.3 RangeList — 可见范围容器

- 唯一值：`TRAN[53] UILayer_3D_Label`。**全库 602,046 次属性使用中只出现这 1 次**；本对象以外没有对象用这个 token。
- EXE `TPropertyFastAndDumbReadWriteField<refptr<TVisibilityRangeContainer>>`；`0x7147B0("RangeList", 0, 0x38)`，属性 vtable 0x196CA28；偏移 **+0x38**。析构路径 `0x71E550` 会释放它。
- 同类型（`TVisibilityRangeContainer`）在 NDF 中仅有 `#115031`，被 `TWorldInterface.VisibilityRangeZooms` 独占引用，唯一字段 `ItemList` = `[TRAN[198] FX_Binder_Smoke_Screen, TRAN[274] CalqueArray_2DInterface_debug, TRAN[275] DebugInfo_Scene, TRAN[276] LayerArray_UIDebug3D]`。`#115031` 无名字/无 `_ShortDatabaseName`，且不含 `UILayer_3D_Label` —— 所以本字段指向的容器对象不在 `everything.ndfbin` 内，很可能由引擎或其它资源包注册。
- 语义推断：给 helper 指定一组可见范围/层（`UILayer_3D_Label` 这一组，名字像是 3D 标签层）。**没有静态证据显示它具体怎样过滤**；`0x71D190` 读的是 +0x2C 缓存、不直接读 +0x38，`+0x38` 在本次扫描中只在赋值/析构路径出现。列为 open question。
- 改法：`tran:UILayer_3D_Label`。不要拿 `VisibilityRange` pass token 或 `#115031.ItemList` 中的层 token 直接来填（它们不是已验证的容器名）。候选实验见 T-HV-02。

### 2.4 运行时字段（NDF 不可写）

唯一实例 `#18559` 只有 3 个 NDF 属性；但 EXE 类 `THelperVisibility` 运行时对象为 **0x48 B**，构造 `0x71D780` 清零/初始化了更多不序列化的东西：

| 偏移 | 含义（证据） | NDF 可写？ |
|---|---|---|
| +0x00 / +0x0C | 主、次 vtable 指针（0x196BB5C / 0x196BB88，各有 COL） | 否 |
| +0x10 | 内嵌容器（构造 `0x52AB30`，入参 0xFA0；用途未解析） | 否 |
| **+0x28** | **Camera**（`refptr<TCamera>`） | 是（字段） |
| +0x2C | 引用计数缓存 A；`0x71A4C0` 从 Camera 经 `0x59DF50` 写入，`0x71D190` 读它，`0x71E550` 释放 | 否 |
| +0x30 | 引用计数缓存 B；`0x71A4C0` 也从 Camera 写入，`0x71E4E0` 使用，`0x71E550` 释放 | 否 |
| **+0x34** | **World**（`refptr<TWorld3D>`） | 是（字段） |
| **+0x38** | **RangeList**（`refptr<TVisibilityRangeContainer>`） | 是（字段） |
| +0x40 / +0x44 | byte 标志 / 指针（构造函数清零；用途未解析） | 否 |

> 严格 schema 下不能往 NDF 对象写 +0x2C/+0x30 等字段（NDF_DATA_GRAMMAR §1.3 严格 schema；对象只带本类声明属性）。EXE 多出来的只有**运行时状态**，不是“隐藏声明属性”。

### 2.5 三个 token 的共享

| token | 全局使用 | 说明 |
|---|---:|---|
| `TRAN[0] $` (World) | 13 次 / 7 类 | 全部用于 World/World3D 字段。 |
| `TRAN[3] DefaultWorld` (Camera) | 114 次 / 24 类 | 全部用于 Camera 字段。 |
| `TRAN[53] UILayer_3D_Label` (RangeList) | **1 次 / 1 类** | 只有本对象的 RangeList。 |

## 3. 引用关系（5 条入边 / 0 条出边）

### 3.1 直接引用者（全部是 `HelperVisibility: ObjectReference → THelperVisibility #18559`）

| 源 id | 源类 | 源对象 top / 入度 | 字段名 | 来源背景（已读/待读） |
|---:|---|---|---|---|
| **18551** | `TPathAndArrowSizeMultiplierHelper` | True / 17 | `HelperVisibility` | 2 字段：`LineSizeMultiplierParam=(0.30000001192092896, 7.0, 16000.0)`、`HelperVisibility`。17 个入边 = 13 个 `TGfxDescriptorPath` + 4 个 `TGfxDescriptorPathZonePortee`，全部经 `SizeMultiplierHelper` 引用。 |
| **115029** | `TWorldConstantes` | True / 0 | `HelperVisibility` | 5 字段：`HelperVisibility` + 4 个 `GfxText*`（→ `TGfxDescriptorDebugLabel #113479/#113485/#113495/#113499`）。EXE singleton（构造写 `[0x2036854]`）；**0xA98E54→0x71D190 的读取点已定位**。 |
| **115030** | `TWorldInterface` | True / 0 | `HelperVisibility` | 17 字段的全局界面根：`World3D→TRAN[0] $`、`PathDrawingManager→#115032`、`VisibilityRangeZooms→#115031`、`SelectionFeedbackManager→#115034`、`ProductionFeedbackManager→#115035`、`ScriptZoneManagerDescriptor→#115036` 等。 |
| **115039** | `TDynamicPathDrawerDescriptor` | False / 1 | `HelperVisibility` | 9 字段直接命令路径 drawer；唯一入边是 `TPathDrawingManager #115032.PathDrawerBank` 的 MapList entry `key='direct_path_order'`。EXE 派生类字段表 +0x30 注册；但路径创建/计时函数中未找到直接读取（TDynamicPathDrawerDescriptor 深档）。 |
| **115102** | `TPathGroupManager` | True / 0 | `HelperVisibility` | 4 字段：`HelperVisibility`、`PathDrawingManager→#115032`、`DistanceScreenSpaceSplitCeil=0.07500000298023224`、`AngleScreenSpaceInDegreesSplitCeil=36.0`。 |

- **无 List / MapList / Map / Vector / Blob 中的引用**；5 条都是直接 ObjectReference 字段，且 5 个字段都叫 `HelperVisibility`。
- `#18559` 自身 **0 条 ObjectReference 出边**；三个 TRAN 只是 token，不算对象边。正向闭包（含自身）大小 = 1。
- `#18559` 是 `top=True` 但**不是入度 0 根**；有 5 条入边。

### 3.2 反向闭包、根与上游链

反向可达（沿入边）共有 **33 个对象 / 18 个类**，深度 0→5 直方图 `{0:1, 1:5, 2:18, 3:6, 4:2, 5:1}`，内部边 52。按类计数：

`TGfxDescriptorPath` 13、`TGfxDescriptorPathZonePortee` 4、`TPathAndArrowSizeMultiplierHelper` 1、`TBaseUniteConstantes` 1、`TGamePhaseManagerDescriptor` 1、`TWargameGamePhaseDescriptor` 1、`TDeploiementGamePhaseDescriptor` 1、`TCommandementZoneManagerDescriptor` 1、`TDeploiementZoneManagerDescriptor` 1、`TCurrentSelectionFeedbackManager` 1、`TCurrentProductionFeedbackManager` 1、`TScriptZoneManagerDescriptor` 1、`TWorldConstantes` 1、`TWorldInterface` 1、`TPathDrawingManager` 1、`TDynamicPathDrawerDescriptor` 1、`TPathGroupManager` 1、`THelperVisibility` 1（自身）。

**入度 0 的根（8 个）** 及其 BFS 大小（含自身）：

| 根 id | 类 | BFS 大小 | 到 #18559 的路线 |
|---:|---|---:|---|
| 18529 | `TBaseUniteConstantes` | 41 | `#18529 → #18542/#18543 → #18551 → #18559`；另有 4 个 ZonePortee `#18539/#18540/#18541/#18546 → #18551 → #18559`。 |
| 18571 | `TGamePhaseManagerDescriptor` | 61 | `#18571 → #18572/#18573 → #18574/#18575 → #18583..#18587 → #18551 → #18559`（最长链，深度 5）。 |
| 115029 | `TWorldConstantes` | 27 | **直接** `HelperVisibility → #18559`；另有 4 个 GfxText→DebugLabel 分支（不到 #18559）。 |
| 115030 | `TWorldInterface` | 18,365 | **直接**；且 `PathDrawingManager→#115032→#115039→#18559`、`SelectionFeedbackManager→#115034→#113505→#18551`、`ProductionFeedbackManager→#115035→#113502→#18551`、`ScriptZoneManagerDescriptor→#115036→#18583..#18587→#18551`。 |
| 115102 | `TPathGroupManager` | 10 | **直接**；`PathDrawingManager→#115032→#115039`。 |
| 115093 | `TGfxDescriptorPath` | 6 | 零入边孤儿；`SizeMultiplierHelper → #18551 → #18559`。 |
| 115095 | `TGfxDescriptorPath` | 6 | 同上。 |
| 115097 | `TGfxDescriptorPath` | 6 | 同上。 |

```
行号后对象关系（只列反向闭包内边，52 条；→ 代表 ObjectReference）

TBaseUniteConstantes #18529
  ├─ GfxCercleZoneVision        → #18539 ┐
  ├─ GfxCercleCheminPorteeMax   → #18540 ┤
  ├─ GfxCercleCheminPorteeMaxRaytrace → #18541 ┤
  ├─ GfxCercleDispersion        → #18546 ┤
  ├─ GfxChemin                  → #18542 ┤
  └─ GfxCheminGhost             → #18543 ┤
                                          └─ SizeMultiplierHelper → #18551 ─ HelperVisibility → #18559
TGamePhaseManagerDescriptor #18571
  └ GamePhaseDescriptorList[0/1] → #18572/#18573
      └ ZoneManagerDescriptor → #18574/#18575
          └ 5 个 feedback fields → #18583..#18587 ─ SizeMultiplierHelper → #18551 ─→ #18559
TScriptZoneManagerDescriptor #115036 ─ 5 feedback fields → #18583..#18587 ─→ #18551
TCurrentSelectionFeedbackManager #115034 ─SpawnLocationFeedback→ #113505 ─→ #18551
TCurrentProductionFeedbackManager #115035 ─SpawnLocationFeedback→ #113502 ─→ #18551
TWorldInterface #115030
  ├─ HelperVisibility ─────────────────────────────────────────→ #18559
  ├─ PathDrawingManager → TPathDrawingManager #115032
  │     └ PathDrawerBank['direct_path_order'] → TDynamicPathDrawerDescriptor #115039
  │           ├─ HelperVisibility ─────────────────────────────→ #18559
  │           └─ GfxPath → TGfxDescriptorPath #115046 ─ SizeMultiplierHelper → #18551
  ├─ SelectionFeedbackManager → #115034 → #113505 → #18551
  ├─ ProductionFeedbackManager → #115035 → #113502 → #18551
  └─ ScriptZoneManagerDescriptor → #115036 → #18583..#18587 → #18551
TPathGroupManager #115102
  ├─ HelperVisibility ─────────────────────────────────────────→ #18559
  └─ PathDrawingManager → #115032 → #115039
```

**3 个零入边孤儿路径** `#115093/#115095/#115097` 也在反向闭包里：它们不被任何对象引用，但都通过 `SizeMultiplierHelper→#18551→#18559` 到达本对象；不要误以为只有有入边的路径才共享。

### 3.3 不在单位链上 / 与 T-34 的关系

- `Unit_T34_85M #19914` 的 BFS（含自身）**295** 个对象，不含 `#18559`。
- 反向闭包（33 对象 / 18 类）中**没有** `TUniteAuSolDescriptor`、`TUniteDescriptor`、`TUniteDescriptorBarycentre` 或任何模块类。全库 4,846 个单位根（2,204 `TUniteAuSolDescriptor` + 2,641 `TUniteDescriptor` + 1 `TUniteDescriptorBarycentre`）都不可能沿 ObjectReference 到达它。
- 它不是 `TApparenceModelModuleDescriptor` 或任何外观模块的下游；`/unit` 对象页从 T-34 看不到它；`data/editor/project.json` 0 命中；`core/deep_clone.py` 的 `CLONE_CLASSES`（13 个模块类）也不含本类或 #18551。

## 4. EXE 只读反汇编证据

> `WarGame3.exe.orig` SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`（30,103,040 B）。以下为只读静态分析，未运行。

### 4.1 RTTI、类大小、vtable

- RTTI 名 `.?AVTHelperVisibility@Eugen@@`（`re_rtti.txt:2667`，VA `0x1E29F7C`）。
- ClassHierarchyDescriptor 解出的继承链：`THelperVisibility → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。`re_rtti.txt:5944-5946` 有 `TPropertyTraits<THelperVisibility*>` 等三条。
- 两个 COL：`0x1B3D108`（主 vtable `0x196BB5C`）、`0x1B3D188`（次 vtable `0x196BB88`，对象偏移 **+0xC**）。
- 构造/分配函数 `0x71D780`：`0x71D7AB push 0x48` → 分配并构造 0x48 B；`0x71D7E1` 写主 vtable，`0x71D7E7` 写次 vtable；`0x71D7F3` 起清零 `+0x28..+0x3C` 等。构造不填入三个字段值（值由 NDF 反序列化写入）。
- 主 vtable 0x196BB5C 的 slot 7 = 0x71A4C0；次 vtable 0x196BB88 的 `0x71E4E0/0x71E550` 与析构相关。

### 4.2 字段注册（0x71FC20，调用方 0x71F46E）

| NDF 字段 | 属性工厂 | 名字串 VA | 注册区间 | 原生偏移 | 属性 vtable | RTTI（属性类型） |
|---|---|---|---:|---:|---:|---|
| World | 0x6DD1F0 | 0x193E77C | 0 → 0x34 | **+0x34** | 0x1968270 | `TPropertyFastAndDumbReadWriteField<refptr<TWorld3D>>` |
| Camera | 0x6E7EC0 | 0x193B5CC | 0 → 0x28 | **+0x28** | 0x1968F54 | `TPropertyFastAndDumbReadWriteField<refptr<TCamera>>` |
| RangeList | 0x7147B0 | 0x196BBA8 | 0 → 0x38 | **+0x38** | 0x196CA28 | `TPropertyFastAndDumbReadWriteField<refptr<TVisibilityRangeContainer>>` |

> 与既有档案相同的验证方式：工厂把 `[prop+0xC]` 设为 `arg3−arg2`，即字段偏移；这三个值与构造清零区间、方法读写偏移互相印证。三个字段均为 **强类型 refptr** 属性，不是任意 TRAN 整数。

### 4.3 唯一已定位的可见性调用链

```
TWorldConstantes #115029  singleton [0x2036854]
  0xA98E54  mov eax,[0x2036854]
  0xA98E5E  mov ecx,[eax+0x1c]        ; HelperVisibility
  0xA98E61  call 0x71D190
              0x71D190: mov ecx,[ecx+0x2c] ; 运行时缓存 A（非 NDF 字段）
                        jmp 0x5A3860
  0x5A3860  call 0x5A77B0(ecx, pt, &…, &…)  ; 4×4 矩阵变换 3D 点；w 判断/除法
           然后比较 4 个浮点边界（andps/orps/cmpleps/movmskps/sete）→ 布尔
  al == 0 → 0xA99370(…, tag=0x17, …)
  al != 0 → 0xBBBE80/0xBB6430 一线
```

- `re_xrefs.pkl` 中 `0x71D190` 只有 `0xA98E61` 这一个调用者。
- `0xA98E00` 的调用者是 `0xA7C327`；这些地址在本 EXE 没有 PDB 符号，`0xA99370`/`0xBB6430` 的业务名未证。
- 同一 helper 的另一组方法：`0x71A4C0` 读 `[this+0x28]`（Camera）→ 两次 `0x59DF50` → 写 `+0x30` 与 `+0x2C` 两个引用计数缓存；`0x71E550` 析构释放 `+0x2C/+0x30/+0x38`。
- 尚未找到的读取点：`World`/`RangeList` 的直接使用；`TDynamicPathDrawerDescriptor #115039.HelperVisibility` 在路径创建/计时函数中的读取；`TPathAndArrowSizeMultiplierHelper #18551`、`TPathGroupManager #115102` 的运行时消费点。它们可能经虚函数、未扫描函数或只作数据持有；**不能据缺口断言字段未用**。

### 4.4 已证 vs 未证

| 已证（只读数据 + 静态反汇编） | 未证（需 T-HV-*） |
|---|---|
| class 54、1 实例 #18559、3 声明属性 3/3 填满；无 debug/短名。 | 三个字段对实际 3D helper/标签的视觉结果。 |
| 5 条直接入边均名为 HelperVisibility；无出边；反向闭包 33/18；T-34 不可达。 | 5 个消费者是否都在运行时读取该字段、何时读取（只有 #115029 有读点）。 |
| 三个属性为强类型 refptr<TWorld3D>/<TCamera>/<TVisibilityRangeContainer>，偏移 +0x34/+0x28/+0x38。 | `World`/`Camera` 可替换的 token 集合；失配时是空引用还是崩溃。 |
| 运行时对象 0x48 B，有 +0x2C/+0x30 缓存等 NDF 外状态。 | 缓存确切含义；为何两次从 Camera 取同一个 0x59DF50 结果。 |
| `0x71D190→0x5A3860→0x5A77B0` 的投影+4 边界谓词形态，及 `0xA98E54` 读取点。 | 投影矩阵/四个边界的确切来源；`RangeList` 在谓词中扮演什么。 |
| `$` 13 次/7 类，`DefaultWorld` 114 次/24 类，`UILayer_3D_Label` 1 次；#18551 入度 17。 | 容器 `UILayer_3D_Label` 定义位置与内容；`#115031` 与它的关系。 |

## 5. 怎么用 / 怎么改

### 5.1 定位

1. 按 id：`python core/ndf_explore.py object 18559 --depth 2`（按 id 而不是名字；无 ClassNameForDebug）。
2. 按类：`ndf_explore.py class-objs THelperVisibility`（唯一）。
3. 从根进入（面包屑示例）：
   - `TWorldInterface #115030 › HelperVisibility #18559`
   - `TWorldConstantes #115029 › HelperVisibility #18559`
   - `TPathGroupManager #115102 › HelperVisibility #18559`
   - `TBaseUniteConstantes #18529 › GfxChemin #18542 › SizeMultiplierHelper #18551 › HelperVisibility #18559`
   - `TWorldInterface #115030 › PathDrawingManager #115032 › PathDrawerBank[direct_path_order] #115039 › HelperVisibility #18559`
4. `data/editor/project.json` 未导入本链；`/unit` 看不到；需表编辑器/对象导入。

### 5.2 改哪里（目标 → 动作）

| 目标 | 操作 | 注意 |
|---|---|---|
| 只想让 **一条路径或一个射程圈** 用不同 helper | ① clone `#18551`→`g_size`；② clone `#18559`→`g_hv` 并改其 token；③ 把该 `TGfxDescriptorPath`/`TGfxDescriptorPathZonePortee.SizeMultiplierHelper` 由 `#18551` 指 `g_size`；④ `g_size.HelperVisibility → g_hv`。 | 不要只 clone #18559 后改共享 #18551；`#18551` 有 17 个入边。目标 path 是否真被当前 UI 使用另说（T-GFXPATH/T-ZP open questions）。 |
| 只改 **直连命令路径**（direct_path_order） | 直接 `#115039.HelperVisibility` 重接到 clone #18559（对应 TDynamicPathDrawerDescriptor 的 T-DPD-05）。 | #115039 是 top=False，唯一入边是 PathDrawerBank 的 key；不需要改 #18551。 |
| 只改 **TWorldConstantes 的 3D 文字/标签** | `#115029.HelperVisibility` 重接到 clone #18559。 | 这是唯一已定位读取点；4 个 GfxText→TGfxDescriptorDebugLabel 是否都显示/各是哪类标签未证。 |
| 只改 **路径分组** | `#115102.HelperVisibility` 重接到 clone #18559。 | #115102 是 top=True、0 入边全局根，影响面未知；与 Distance/Angle split 字段的联动未证。 |
| 改 **全部** | 就地改 #18559 的 token，或把 5 个消费者都重接。 | 会影响 17 路径/圈 + 直连路径 + 路径分组 + 界面 + 3D 标签；改前备份。 |

### 5.3 编辑/写值注意

- NDF 编辑器/`set` 的值语法：`tran:UILayer_3D_Label` 等（UNIT_AUTHORING_GUIDE.md:452；UNIT_EDITOR.md:111）；不是 `@对象id`，也不是 `str:`/文件路径。
- 严格 schema：只能写 `World`/`Camera`/`RangeList` 三个字段；不能加 `Distance`/`Enable`/`VisibilityRange`/`MaxDist` 等想象字段。无继承，属性按类声明。
- 三字段全部填满；不要在没测试前删字段（删一个=稀疏实例，运行时为空/默认；见 T-HV-05）。
- clone 本类仅需复制 3 个 TRAN，无 ObjectReference 子对象；但它 `top=True`，引擎是否接受克隆待 T-HV-01。

## 6. 坑（浓缩版）

1. **不是单位模块，也不是描述符**：没 ControllerName/InitStage，不进 Modules；T-34 #19914 的 295 对象 BFS 无它；反向闭包无任何单位/模块类。别在 /unit 里找。
2. **只有 3 个字段**：`World/Camera/RangeList`，全部 `TransTableReference`，3/3 填充。没有坐标、阈值、颜色、开关、时长。EXE 更多字段是运行时缓存（+0x2C/+0x30 等），不属 NDF schema。
3. **纠正误记**：`TGfxDescriptorPath` 和 `TGfxDescriptorPathZonePortee` **没有** `HelperVisibility` 字段；它们经 `SizeMultiplierHelper → #18551 → HelperVisibility → #18559` 两跳到本对象。直接入边只有 5 条：`#18551/#115029/#115030/#115039/#115102`。
4. **5 家共享**：直接入边 5；经 #18551 再覆盖 13 Path + 4 ZonePortee。就地改任一字段会同时改变这 17 个样式以及直连路径/路径分组/界面/3D 文字。改前 clone。
5. **NDF TRAN 有三种不同原生目标**：`refptr<TWorld3D>` / `refptr<TCamera>` / `refptr<TVisibilityRangeContainer>`。不要把 `DefaultWorld`（Camera）填入 World，或把 `$`（World）填入 Camera；类型失配后果未测（T-HV-03）。
6. **`RangeList` 不是 `VisibilityRange`**：它是 `TVisibilityRangeContainer` 的单个容器名 `UILayer_3D_Label`，不是 GFx 描述符上的单 pass `TRAN[4] JustAfterShadingScene` 等。
7. **`UILayer_3D_Label` 只出现 1 次**，本库无同名 TVisibilityRangeContainer；唯一同型对象 #115031 无名字、ItemList 是 [198,274,275,276]，被 TWorldInterface.VisibilityRangeZooms 独占。不要假设 #115031 就是它，也不要直接抄 #115031 的层 token。
8. **唯一已定位读点在 TWorldConstantes 标签路径**，不是路径绘制函数。TDynamicPathDrawerDescriptor.#115039.HelperVisibility 在已分析的路径函数里没被读到；改了看不见变化可能只是该支路未消费或未触发。
9. **EXE 运行时是 0x48 B 状态**：3 个 NDF 字段 ≠ 全部；+0x2C/+0x30 缓存由 Camera 刷新、析构释放；这些不能经 NDF 写。
10. **没有 debug/短名**：按 id 18559 或按类筛。`top=True` 不等于入度 0；8 个根是 `#18529/#18571/#115029/#115030/#115102/#115093/#115095/#115097`。
11. **别与近名类混**：`TVisibilityModuleDescriptor` / `TModernWarfareVisibilityRollRule`（战斗可见性规则）、`TVisionCircle3Renderer`（3D 圈渲染器）、`TVisibilityRangeContainer`（容器）都与本类不同。
12. **编辑器/克隆工具没预置**：`data/editor/project.json` 0 命中；`core/deep_clone.py` CLONE_CLASSES 13 类不含本类与 #18551。只能实验 NDF 直改或另外导入。
13. **未实机**：tests 全部 `not_run`；所有运行效果都是静态推断。别按本档直接在正式数据上改。

## 7. 测试规格（全部 `not_run`；lead 统一测试通道执行）

| id | 做什么 | 判读 |
|---|---|---|
| **T-HV-01** | clone `#18559`→`hv1`（三值原样）；只把 `#115039.HelperVisibility` 指它；触发 `direct_path_order` 直连校验路径，与基线比对。另逐个只把 `#115029/#115030/#115102` 的 HelperVisibility 指 hv1（每次一个恢复）。 | 路径/行为不变→ top=True clone 可被引用；路径消失/报错/崩→ 对 top/注册有要求，clone 隔离失败，只能就地改并共享。 |
| **T-HV-02** | 在 hv1 上逐个改 `RangeList`：`TRAN[214] LayerArray_Labels`、`TRAN[267] CalqueArray_Labels`、`TRAN[276] LayerArray_UIDebug3D`、`TRAN[297] UILayer_2DInterface_InGame`；只接 `#115039.HelperVisibility`，触发直连路径并观察 TWorldConstantes 的 4 个 GfxText 标签。 | 某候选导致路径/标签消失或层叠变化→ RangeList 是过滤输入；全无变化→ 候选可能非法或该支路未消费 RangeList；加载失败/崩→ token 类型失配，记非法并回退。 |
| **T-HV-03** | 克隆两份：#18559→`hv_cam`（Camera 改 `$`，World 值）与 `hv_world`（World 改 `DefaultWorld`，Camera 值）。分别只接 #115039，触发直连路径；另只接 #115029 触发标签。 | 失配后静默消失→ 强类型解析 fail closed；完全无变化→ 该消费路径没读这些字段或名不按类型校验；崩溃→ 引擎不校验。 |
| **T-HV-04** | clone #18559→`hv_x`；用 T-HV-02 中可观察的候选（或删 RangeList 变体）。逐次只改 5 个消费者之一的 HelperVisibility 指 hv_x 并恢复：A #115039；B #115029；C #115030；D #115102；E #18551（先 clone #18551，只替换某一个路径/圈样式的 SizeMultiplierHelper，避免 17 个全动）。 | 哪个消费者的画面随对应字段变化，就证该边被读取；全不变→ 可能只是数据占位/当前触发未消费。E 只单条变→双层 clone 隔离成立；全变→ clone 未生效或仍改共享原件。 |
| **T-HV-05** | clone 三份分别删 `RangeList`/`Camera`/`World`，只接 `#115039.HelperVisibility`，触发直连路径；再以 `#115029.HelperVisibility` 重复观察标签。 | 缺字段仍显示→ 字段可缺省/有空保护（缺省≠原值）；消失/崩→ 三字段全填必需，不要删。 |
| **T-HV-06** | clone #18551→`g_size`（LineSizeMultiplierParam 原值）、clone #18559→`g_hv`；`g_size.HelperVisibility→g_hv`，只把 `#115046.SizeMultiplierHelper`（或只把 `#18539.SizeMultiplierHelper`）指向 g_size，其余 16 个样式不动；触发直连路径/视野圈并恢复。 | 只有目标 path/圈变→ 双层 clone 可做单样式隔离；17 个全变→ clone 被忽略/仍走共享 #18551；目标本身不显示→ 该样式可能不是当前 UI 用的（另见 T-GFXPATH/T-ZP open questions）。 |

## 8. 不确定项（open_questions）

1. **确切谓词**：`0x71D190→0x5A3860→0x5A77B0` 的 4×4 投影、w 判断、四个边界比较具体是什么（NDC/屏幕比例/可视矩形）；是否还叠加了 VisibilityRange 过滤，未测。
2. **RangeList 的作用**：`+0x38` 本次只在赋值/析构路径见到；`0x71D190` 读的是 +0x2C 缓存（由 Camera 生成）。`UILayer_3D_Label` 在哪定义、包含哪些范围、是否真参与可见性判定，未知。
3. **TVisibilityRangeContainer 语义**：唯一 NDF 实例 `#115031.ItemList` 含 `TRAN[198,274,275,276]`，本类却用 `UILayer_3D_Label`（本库无同名对象）；到底是层过滤、距离过滤还是别的？未知。
4. **5 个消费者的实际读取**：除 `TWorldConstantes #115029` 的 `0xA98E54/0xA98E5E` 读点外，#18551/#115039/#115030/#115102 的 HelperVisibility 运行时读点没有定位；特别是 #115039 的 +0x30 在路径创建/计时函数中无读取。
5. **TWorldConstantes 读取点的业务语义**：0xA98E00 属于哪一系统、`0xA99370(tag=0x17)` 和 `0xBB6430` 做什么、对应 4 个 GfxText 中哪一个标签，均未有符号证明。
6. **+0x2C/+0x30 缓存**：为何从同一个 Camera 连续调用两次 `0x59DF50` 填两个缓存；各是什么对象（视图矩阵？缩放范围？渲染上下文？），与 World/RangeList 如何连接，未知。
7. **top=True clone 是否被运行时接受**：可能只用 5 个消费者持有的指针，也可能按 top 列表/类型枚举。T-HV-01 未跑。
8. **`$` / `DefaultWorld` 的解析**：NDF 无第二组 token；是否只能是全局单例、是否受场景/地图影响、失配是空引用还是崩，未知。
9. **消费范围**：#115030.HelperVisibility 是否只供 3D 标签，是否也影响选择/生产/脚本区反馈；#115102.HelperVisibility 与 `DistanceScreenSpaceSplitCeil`/`AngleScreenSpaceInDegreesSplitCeil` 的精确关系；#18551 的 helper 与其 `LineSizeMultiplierParam` 的缩放公式；均未知。
10. **稀疏/缺省**：只有 1 个实例且 3/3 全填；没有对照组。删任一字段后的默认行为、不同消费者用不同 clone 是否可行，需 T-HV-01/04/05。
11. **扫描范围**：仅 `data/ndf/everything.ndfbin`（并对照 `archive/builds/pre-restore/everything_live.ndfbin` 的 #18559 同值）与 `data/orig/WarGame3.exe.orig`；其它 NDF 包、热更层、运行时新建对象、其它 EXE 版本（rd_mod 的 hash 不同）未扫。
12. **无外部社区旁证**：WGRD-Mod-Toolkit `visuals.md`/`interface.md`、rd_mod docs/code 的 grep 0 命中；web_search 无相关结果；字段语义全部来自本地数据 + EXE 静态推断。

## 9. 来源与复核

| 来源 | 用途 / 结论 |
|---|---|
| [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2–§3 | 深度档案字段与验收标准；本档 tests 只写规格。 |
| `data/reports/schema_reference.json` → `THelperVisibility` | objects=1；3 props（Camera/RangeList/World），均 used=total=1、fill=1.0、samples DefaultWorld/UILayer_3D_Label/$。 |
| `data/schema/unit_schema/class_schema_all.json:5550-5576` | THelperVisibility：objects 1 / property_count 3；Camera/RangeList/World 各 1。 |
| `docs/UNIT_SCHEMA.md:512-514,587,597,602` | 汇总行：TPathAndArrowSizeMultiplierHelper、TVisionCircle3Renderer、THelperVisibility、TWorldConstantes、TDynamicPathDrawerDescriptor、TPathGroupManager。 |
| `docs/NDF_DATA_GRAMMAR.md:58-80`；`docs/UNIT_AUTHORING_GUIDE.md:452`；`docs/UNIT_EDITOR.md:111` | TransTableReference/ObjectReference 两种类型；严格 schema/无继承/稀疏；`tran:` 编辑语法。 |
| [TDynamicPathDrawerDescriptor.json](../../../data/modules/deep/TDynamicPathDrawerDescriptor.json) / [.md](TDynamicPathDrawerDescriptor.md):154,184,207,392 | #115039.HelperVisibility→#18559；5 入边；EXE +0x30 注册但未定位读取；T-DPD-05。 |
| [TGfxDescriptorPath.json](../../../data/modules/deep/TGfxDescriptorPath.json) / [.md](TGfxDescriptorPath.md):47,96,158,163 | 13 个 Path 经 SizeMultiplierHelper→#18551→#18559；不是直接字段；#18551 入度 17。 |
| [TGfxDescriptorPathZonePortee.json](../../../data/modules/deep/TGfxDescriptorPathZonePortee.json) / [.md](TGfxDescriptorPathZonePortee.md):48,135,171-172,184-185,200 | 4 个 ZonePortee 同走 #18551；#18559 5 入边。 |
| [TBaseUniteConstantes.md](TBaseUniteConstantes.md):144,158,210 | #18529 正向闭包 41 个含 #18559；5 个使用类；圈链。 |
| [TDebugLabelDescriptor.md](TDebugLabelDescriptor.md):320-328 | TWorldConstantes singleton `[0x2036854]`、+0x1c HelperVisibility、0xA98E55 读取；4 个 GfxText 标签上下文。 |
| `docs/modules/deep/TCurrentSelectionFeedbackManager.md:116`、`TCurrentProductionFeedbackManager.md:120`、`TDeploiementZoneManagerDescriptor.md:168` | 闭包含 THelperVisibility 的旧旁证；本档反向闭包重算一致。 |
| `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`、`interface.md` | 通读：只讲材质/贴图/模型/动画、UI 布局/颜色/可见性；grep `HelperVisibility|THelperVisibility|RangeList|TVisibilityRangeContainer` 0 命中。 |
| `archive/research/rd_mod-src/development/docs/*.md` 与源码 | 全目录 grep 同上 0 命中；FPV 文档只讲路径创建/克隆，不涉及本类。 |
| `archive/shelved/reverse_engineering/re_rtti.txt:2667,5944-5946` | ?AVTHelperVisibility@Eugen@@ 与 TPropertyTraits<THelperVisibility*> 等。 |
| `archive/shelved/reverse_engineering/re_xrefs.pkl` | 0x71D190 唯一调用者 0xA98E61；字段注册 0x71FC20 被 0x71F46E 调用等。 |
| `data/orig/WarGame3.exe.orig`（只读 PE + capstone）与 `data/ndf/everything.ndfbin`（全量重算） | SHA-256 与地址见 §4 / JSON `exe_evidence`。 |
| `archive/shelved/bigmek_data/schema/component_audit.json:5557`；`archive/shelved/docs/COMPONENT_AUDIT.md:81` | 旧审计：count 1 / sample 18559 / prop_count 3；HelperVisibility 5 条。 |
| `data/editor/project.json`；`core/deep_clone.py:19-32` | project 0 命中；CLONE_CLASSES 13 类不含本类/#18551。 |
| web_search 2026-12-22 | `"THelperVisibility" Wargame`、`"HelperVisibility" "Wargame Red Dragon"`、`"TVisibilityRangeContainer" "UILayer_3D_Label"`、`Wargame Red Dragon NDF "RangeList" HelperVisibility` —— 无相关/字段级命中，不采信。 |

---

**复核数字（本档引用）**：class_id 54 · 1 实例 #18559（top=True，3 字段，3/3 填充，无名字）· 直接入边 5 / 出边 0 · 正向闭包 1 · 反向闭包 33 对象 / 18 类 / 52 内部边 / 深度 0–5 / 根 8 个 · T-34 BFS 295（0 命中）· #18551 入度 17 = 13 Path + 4 ZonePortee · `$` 13 次/7 类 · `DefaultWorld` 114 次/24 类 · `UILayer_3D_Label` 1 次 · EXE 对象 0x48 B · 字段原生类型 refptr<TWorld3D>/<TCamera>/<TVisibilityRangeContainer>，偏移 +0x34/+0x28/+0x38 · 唯一已定位读点 0xA98E5E→0x71D190→0x5A3860。
