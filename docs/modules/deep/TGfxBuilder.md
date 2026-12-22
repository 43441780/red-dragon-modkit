# TGfxBuilder · 图形构建器（3D 浮动信息面板预设的顶层构建入口）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-gfxbuilder` · 状态 **needs_test** · 置信度 **推测**
> （24 个实例、1 个声明属性、0 入边、24 条出边、闭包 74、T-34 不可达等**数据事实确定**（本轮只读重算）；运行时用途由 RTTI、EXE 字符串、Lua 绑定与只读反汇编旁证**推断**，见 §4、§9）
> 机器可读版：[`data/modules/deep/TGfxBuilder.json`](../../../data/modules/deep/TGfxBuilder.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性声明 / 30,362 字符串 / 16,219 TRAN / 30,258 顶层对象）+ `data/reports/schema_reference.json` + 只读 EXE/RTTI。**未启动游戏、未改 NDF。**

## 0. 一句话

**`TGfxBuilder` 是 24 个匿名 3D 浮动信息面板（`info_panel`）预设的顶层「包装 / 构建入口」**：24 个实例全部 top-level、**0 入边**、没有名字，每个只有 **1 个属性 `GfxDescriptor`**，1:1 指向 24 个只含 `SousElements['info_panel']` 的 `TGfxDescriptor`，再各自指向 24 个配色/渲染层不同的 `TGfxDescriptorInfoPanelEtiquette3D` 样式。它**不是**网格/LOD 描述符、不挂任何单位（T-34 的 295 个可达对象中 0 个）。EXE 里 `Eugen::TGfxBuilder` 还暴露为 Lua `_gfx.TGfxBuilder`（`GfxDescriptor` 只读、有 `Create` 方法），`Create` 转发到所持 descriptor 的虚 `Create`；据此**推测**它是运行时创建 3D GFx 标签实例的工厂句柄，但静态数据中没有选择键/调用点说明 24 个预设如何被取用。

| 问题 | 结论 |
|---|---|
| 它是什么 | 24 个匿名 3D info-panel 预设的**顶层构建入口/轻包装**（一个对象引用字段）；**不是**网格构建器、不是单位模块 |
| 实例 / 声明属性 | **24 个对象**；**1 个声明属性** `GfxDescriptor`（24/24 填、fill 1.0）；无其它属性、无名字 |
| 谁引用它 | **0 条**（全库 126,019 对象递归扫所有属性值）；24/24 在 TOPO 顶层列表，没有别的入口 |
| 它引用谁 | `GfxDescriptor` → **24 个不同 `TGfxDescriptor`**（24 条，1:1；目标入度均 1）；目标再经 `SousElements['info_panel']` → 24 个不同 `TGfxDescriptorInfoPanelEtiquette3D` |
| 24 个怎么分 | 24 组 `(builder, descriptor, panel)` 连续 id：#113508–#113510、#113512–#113514，之后每 +3 到 #113578–#113580（#113511 是夹在中间的共享 `TNewObjectiveManager`） |
| 共享 | **本类 / 24 条链没有共享**；共享只在下游：`TNewObjectiveManager #113511`（24 入边）、`TGFxInstanceDirectRenderHandler #18548`（47 入边 / 5 类）、`Layer` = `TRAN[50]` |
| 单位可达 | **0**：T-34 #19914 闭包 295 个；2,204 个 `TUniteAuSolDescriptor` 闭包 93,866 个；2,641 个 `TUniteDescriptor` 闭包 9,977 个——三者里 `TGfxBuilder` 都 0 |
| 运行时旁证 | RTTI `.?AVTGfxBuilder@Eugen@@`；EXE `_gfx.TGfxBuilder`、`TGfxBuilder.GfxDescriptor is read-only`；Lua 有 `TGfxBuilder.Create`（转发 descriptor 的虚 Create）、`_gfx.TGfxInstance` 的 kill/set_visible/visible/__getitem__、`_gfx_instance.TGfxInstanceInfoPanelEtiquette3D` |
| 最大坑 | 无名字、0 入边、只能从顶层/按 id 找；**BFS 永远到不了它**；新增/删除 builder 是否被引擎接受未知；下游共享 `#113511`/`#18548`/`TRAN[50]` 不可就地改；`core/deep_clone.py` 白名单不含本类族 |

## 1. 全量数据画像

### 1.1 类声明

- 类索引 **249**（`n.classes`）；24 个实例。没有 `ClassNameForDebug`，也没有 `_ShortDatabaseName`——本类只有下面这 1 个声明属性（没有名字字段可填）。
- `data/reports/schema_reference.json` 的 `TGfxBuilder` 条目原文结构：

```text
objects: 24
props: [ { prop: "GfxDescriptor", type: "ObjectReference", used: 24, total: 24,
           fill: 1.0, samples: ["-> TGfxDescriptor"],
           meaning: "图形描述符（直译）", meaning_source: "auto-full", unknown_tokens: [] } ]
```

| # | 属性 | 类型 | NDF 属性 id | 填充 | 说明 |
|---:|---|---|---:|---:|---|
| 1 | `GfxDescriptor` | `ObjectReference` → `TGfxDescriptor` | 1453 | **24/24**（fill 1.0） | 目标 class id **248**；24 个值全不同；值类型码 `0xBBBBBBBB`，存 `(target id, 248)` |

- `n.properties` 中 `class_id=249` 只有 1453 `GfxDescriptor` 这一行；`schema_reference.json` 的 `objects=24` 与之一致；`data/schema/unit_schema/class_schema_all.json` 也是 `objects 24 / property_count 1 / GfxDescriptor occurrences 24`。
- 本 NDF 的 PROP 表是 **used-only**：1,996 个 `(class, prop)` 对正好等于全部实例实际用到的字段对，所以「schema 只有 1 个属性」同时也是「全部对象只写了 1 个属性」；EXE 的类字段名块也只列 `TGfxBuilder` 后紧跟 `GfxDescriptor`（§4.1）。
- 24 个对象**全部只有 1 个属性**（合计 24 次属性使用），没有空对象、没有例外。

### 1.2 24 个实例与三连链

24 个 builder id（升序）：

```text
113508 113512 113515 113518 113521 113524 113527 113530
113533 113536 113539 113542 113545 113548 113551 113554
113557 113560 113563 113566 113569 113572 113575 113578
```

每个 builder 的 `GfxDescriptor` → 一个 `TGfxDescriptor`，后者唯一属性 `SousElements` 是长度 1 的 MapList，唯一 key **`'info_panel'`**，值 → 一个 `TGfxDescriptorInfoPanelEtiquette3D`。下表末两列取自链末 panel（仅作分组速览；完整配色表见 `TGfxDescriptorInfoPanelEtiquette3D` 深档）：

| # | TGfxBuilder | TGfxDescriptor | SousElements['info_panel'] → panel | VisibilityRange | 分组 / 备注 |
|---:|---:|---:|---:|---|---|
| 1 | 113508 | 113509 | 113510 | 4 JustAfterShadingScene | 棕·黄题 |
| 2 | 113512 | 113513 | 113514 | 4 JustAfterShadingScene | 棕·黄题 |
| 3 | 113515 | 113516 | 113517 | 4 JustAfterShadingScene | 棕·灰题 |
| 4 | 113518 | 113519 | 113520 | 4 JustAfterShadingScene | 棕·灰题 |
| 5 | 113521 | 113522 | 113523 | 4 JustAfterShadingScene | 棕·白题 |
| 6 | 113524 | 113525 | 113526 | 196 FX_Tir_LanceFlammes_SFX | 棕·白题·白字 |
| 7 | 113527 | 113528 | 113529 | 4 JustAfterShadingScene | 棕·白题 |
| 8 | 113530 | 113531 | 113532 | 196 FX_Tir_LanceFlammes_SFX | 棕·白题·白字 |
| 9 | 113533 | 113534 | 113535 | 64 UI3DLayer_Wargame | 四色·深蓝 |
| 10 | 113536 | 113537 | 113538 | 64 UI3DLayer_Wargame | 四色·浅蓝 |
| 11 | 113539 | 113540 | 113541 | 64 UI3DLayer_Wargame | 四色·深绿 |
| 12 | 113542 | 113543 | 113544 | 64 UI3DLayer_Wargame | 四色·深红 |
| 13 | 113545 | 113546 | 113547 | 4 JustAfterShadingScene | 四色·深蓝 |
| 14 | 113548 | 113549 | 113550 | 4 JustAfterShadingScene | 四色·浅蓝 |
| 15 | 113551 | 113552 | 113553 | 4 JustAfterShadingScene | 四色·深绿 |
| 16 | 113554 | 113555 | 113556 | 4 JustAfterShadingScene | 四色·深红 |
| 17 | 113557 | 113558 | 113559 | 197 FX_Tir_grenade | 深蓝（仅此） |
| 18 | 113560 | 113561 | 113562 | 198 FX_Binder_Smoke_Screen | 深蓝 |
| 19 | 113563 | 113564 | 113565 | 198 FX_Binder_Smoke_Screen | 浅蓝 |
| 20 | 113566 | 113567 | 113568 | 198 FX_Binder_Smoke_Screen | 深绿 |
| 21 | 113569 | 113570 | 113571 | 198 FX_Binder_Smoke_Screen | 深红 |
| 22 | 113572 | 113573 | 113574 | 4 JustAfterShadingScene | 黑底·白字 |
| 23 | 113575 | 113576 | 113577 | 4 JustAfterShadingScene | 黑底·绿字 |
| 24 | 113578 | 113579 | 113580 | 4 JustAfterShadingScene | 黑底·蓝字 |

> 第 3 列是 `GfxDescriptor` 指向的 `TGfxDescriptor` id；第 4 列是它 `SousElements['info_panel']` 的 `TGfxDescriptorInfoPanelEtiquette3D` id；末两列取自链末 panel。颜色分组只用来说明 24 条样式确实不同；**没有任何名字字段**，这些「棕/四色/黑底」是本轮按颜色取的描述名，不是游戏内名称。`VisibilityRange` 是 TRAN 下标，不是射程（见 InfoPanel 深档）。

- **id 排法**：24 组 `(builder, descriptor, panel)` 连续占 **#113508–#113580** 共 73 个 id = 72 个链对象 + 1 个插在首组后的 `TNewObjectiveManager #113511`。
  - 首组 `113508 / 113509 / 113510`，第二组 `113512 / 113513 / 113514`（跳过 113511），以后每 +3：`113515 / 113516 / 113517` … `113578 / 113579 / 113580`。
  - 113511 **不属于任何一组**：它是 24 个 panel 共用的 `TNewObjectiveManager`（`SceneForCallbacks=TRAN[1] M3D`），只是在 id 上夹在首组后、第二组前。
- 24 个目标 `TGfxDescriptor` 都是**只有 `SousElements`** 的匿名对象（`SousElements` 24 条全长度 1、key 全 `'info_panel'`、值 24 个不同 `TGfxDescriptorInfoPanelEtiquette3D`）。
- 24 个 panel 全部 distinct、每个入度 1；24 个 `TGfxDescriptor` 也全部 distinct、每个入度 1；24 个 builder 互不相同。**本类与整条 24 链没有共享对象**。
- 24 个 builder 都**没有** `_ShortDatabaseName` 或 `ClassNameForDebug`（属性数=1 已证明没有别的字段）；NDF 的 30,362 条字符串里也不存在 `TGfxBuilder` 子串。

### 1.3 风格分组与闭包（速览）

- **24 个 panel 的 `VisibilityRange`**：`4 JustAfterShadingScene` **13**、`64 UI3DLayer_Wargame` **4**、`196 FX_Tir_LanceFlammes_SFX` **2**、`197 FX_Tir_grenade` **1**、`198 FX_Binder_Smoke_Screen` **4**。
- **配色**：8 个棕色（#113510…#113532）、13 个四色（深蓝 `(10,10,128,128)` ×4 / 浅蓝 `(51,133,215,192)` ×3 / 深绿 `(50,110,50,192)` ×3 / 深红 `(128,0,0,128)` ×3）、3 个黑底（#113574/#113577/#113580）。24 个的 `TextColor` 白 15 / 奶白 7 / 绿 1 / 蓝 1；`TitleColor` 白 20 / 黄 2 / 灰 2；`LineColor` 只有前 8 个棕色预设填了 `(255,255,255,179)`。
- **共同下游**：24/24 panel 的 `ObjectiveManager` → `#113511`；24/24 的 `GFxInstanceDirectRenderHandler` → `#18548`；24/24 的 `Layer` = `TRAN[50] MaterialBezierLine_Vision`。
- **逐字段相等**：24 个 panel 只有 **21 种配置**；3 对完全相同：`#113510 ≡ #113514`、`#113517 ≡ #113520`、`#113523 ≡ #113529`（对应 descriptor `#113509≡#113513`、`#113516≡#113519`、`#113522≡#113528`）。
- **从 24 个 builder 出发的前向闭包 = 74 个唯一对象**：24 `TGfxBuilder` + 24 `TGfxDescriptor` + 24 `TGfxDescriptorInfoPanelEtiquette3D` + `#113511 TNewObjectiveManager` + `#18548 TGFxInstanceDirectRenderHandler`。

### 1.4 TOPO / 名字

- 24/24 builder 的 `top=True`：在 `n.top_objects`（全库 **30,258** 个顶层对象）中。
- 它们在 TOPO 表里的位置：`#113508` = 23955，其余 23 个 = **23957–23979**（连续）；23956 是 `#113511 TNewObjectiveManager`。TOPO 相对顺序与 id 升序一致（不代表游戏内语义顺序，见 §9）。
- 全部无 `ClassNameForDebug` / `_ShortDatabaseName`；无法按名字搜索，只能按类索引 249 + id，或从「顶层对象」列表看。

## 2. 唯一声明属性 `GfxDescriptor`

| 项目 | 内容 |
|---|---|
| 名字 / 类型 | `GfxDescriptor` / `ObjectReference`（值类型码 `0xBBBBBBBB`；存 `(object id, class id)`；NDF prop id **1453**） |
| 目标 | `TGfxDescriptor`，类索引 **248**；24/24 的目标 class id 都是 248 |
| 填充 / 典型 | **24/24**（fill 1.0）；24 个值互不相同，从 #113509 到 #113579 的所有 24 个匿名 `TGfxDescriptor`；**每个目标恰好入度 1**（只被它那个 builder 指） |
| 含义 | 此预设的「图形描述符根」：经它才能到 `SousElements['info_panel']` 的样式。语义单位是一套 3D 浮动信息面板样式。`schema_reference` 的 meaning「图形描述符（直译）」只是自动直译，不是功能定义。 |
| 改法 | 想换样式：clone 目标 `TGfxDescriptor` + clone 其 `SousElements['info_panel']` 的 `TGfxDescriptorInfoPanelEtiquette3D`（键保持 `'info_panel'`）→ 把本字段指到 clone 的 descriptor。想只换一条链的颜色：直接改链末 panel 的 Color32 字段即可（panel 不共享）。 |
| 不要 | 不要指到 `#113507`（`TGfxDescriptor` 但只有 `_ShortDatabaseName='GfxFeedbackPrincipal_Batiment'`、**没有** `SousElements`）；不要指到 `TGfxDescriptorModifyLevelBuild` / `TDepictionDescriptor` / 网格资源类 / panel 对象本身；不要把本类当单位外观入口（单位外观走 `TApparenceModelModuleDescriptor.Depiction`）。 |

- 24 个 builder 的这条引用是**本类全部出边**：24 条 / 24 个 distinct 目标 / 目标入度均 1；没有 missing 目标。
- 本类**没有其它声明属性**：无 `_ShortDatabaseName`、无 `ClassNameForDebug`、无任何文本/资源/变换字段。严格 schema 下不能给 builder 加未声明属性。
- 在 Lua 里 `TGfxBuilder.GfxDescriptor` 是**只读**的（EXE 错误串与 setter 路径见 §4.2）；要改只能改 NDF 或用引擎内部接口。

## 3. 引用、共享、可达性

### 3.1 出边与链

- 本类出边：`GfxDescriptor` **24 条** → 24 个不同 `TGfxDescriptor`（1:1）。这些目标 = 全库 25 个 `TGfxDescriptor` 中除 **#113507**（被 `TApparenceModelModuleDescriptor #114241` 引用的建筑主反馈根）外的全部。
- 24 个目标各自只有 `SousElements`（MapList，长度 1，key `'info_panel'`）→ 24 个不同 `TGfxDescriptorInfoPanelEtiquette3D`（#113510,#113514,#113517,…,#113580；24 distinct、入度 1）。
- 前向闭包 **74 个对象**（见 §1.3）。之后没有更深层对象引用，除了下方共享的 `#113511`（只有 `SceneForCallbacks`）和 `#18548`（只有 `Scene`）。
- 全库 `TGfxDescriptor` 入边共 **25 条**：`TGfxBuilder.GfxDescriptor` 24 条 + `TApparenceModelModuleDescriptor.GfxDescriptor` 1 条（`#114241→#113507`）。没有第三种来源；否则本类 builder 的目标入度就不会是 1。

### 3.2 入边（谁引用 TGfxBuilder？）

- **0 条**。全库 126,019 对象、602,046 次属性使用、385,765 个 ObjectReference 值（递归 `List`/`MapList`/`Map`，含 Map 的 key+value）里，**没有任何 ObjectReference 指向 24 个 TGfxBuilder 中的任何一个**；24 个 id 的入度全 0。
- 也没有名字可被按名引用：没有 `_ShortDatabaseName` / `ClassNameForDebug`；NDF 字符串表 30,362 条里 `TGfxBuilder` 子串 0 条。
- 唯一的「入口」是 NDF 的 **TOPO 顶层对象表**（24/24 `top=True`，见 §1.4）；对象编辑器里必须从「顶层对象/按类列表」或直接按 id 进入，单位 BFS 到不了。
- EXE 侧有对 `TGfxBuilder` 类名/绑定的使用，但那不是 NDF 引用（§4）。

### 3.3 共享对象（不要就地改）

| 对象 | 类 | 入边 | 说明 |
|---|---|---:|---|
| **#113511** | `TNewObjectiveManager` | **24** | 24 个匿名 panel 的 `ObjectiveManager` 都指它；全库唯一；`SceneForCallbacks=TRAN[1] M3D`；top-level |
| **#18548** | `TGFxInstanceDirectRenderHandler` | **47** | 25 个 InfoPanel（24 本组 + #18545 烟雾）+ 13 `TGfxDescriptorPath` + 4 `TGfxDescriptorPathZonePortee` + 4 `TGfxDescriptorDebugLabel` + 1 `TGfxDescriptorTexte`；`Scene=TRAN[1] M3D`；top-level |
| `TRAN[50]` | TRAN token | — | 24/24 本组 panel 的 `Layer` = `MaterialBezierLine_Vision`（全类共用该 token） |

- **24 个 builder、24 个 descriptor、24 个 panel 彼此不共享**（入度都为 1 / builder 入度 0）。共享只发生在下游这三个地方。
- 24 个 panel 的 3 对完全重复配置（`#113510≡#113514` 等）并不是共享对象——是不同 id 的独立对象，改一个不会联动另一个。
- 全库另一条 `TGFxInstanceDirectRenderHandler #18548` 的 47 条入边明细：InfoPanel 25、Path 13、PathZonePortee 4、DebugLabel 4、Texte 1。

### 3.4 单位可达性 / T-34

- **Unit_T34_85M #19914** 为根的 ObjectReference 闭包 **295** 个对象：`TGfxBuilder` 0、`TGfxDescriptor` 0、`TGfxDescriptorInfoPanelEtiquette3D` 0。
- 2,204 个 `TUniteAuSolDescriptor` 为根的闭包 **93,866** 个；2,641 个 `TUniteDescriptor` 为根的闭包 **9,977** 个；其中 `TGfxBuilder` 都是 **0**。
- 因为本类入度 0，任何单位/模块都不可能沿 ObjectReference 到达它；`core/deep_clone.py` 的 `CLONE_CLASSES` 也没有本类族（见 §6/§7）。
- 唯一含 `GfxDescriptor` 的非 builder 入口是 `UnitBarycentre #114238 → TApparenceModelModuleDescriptor #114241 → TGfxDescriptor #113507`（建筑反馈根），它不是 `TGfxBuilder`，也没有 `SousElements`。

### 3.5 易混类

- `TGfxDescriptor`（25）：本类唯一属性的目标类；24 个被 builder 指（仅 `SousElements`）+ #113507 建筑反馈根。
- `TGfxDescriptorInfoPanelEtiquette3D`（25）：24 个匿名预设（本类链末）+ #18545 烟雾样式（`TBaseUniteConstantes.GfxFumigeneEtiquette`）。
- `TGfxDescriptorPath`(13)、`TGfxDescriptorPathZonePortee`(4)、`TGfxDescriptorDebugLabel`(4)、`TGfxDescriptorTexte`(1)、`TGfxDescriptorRuseChrono`(12)、`TGfxDescriptorPorteur`(14)、`TGfxDescriptorCameraFollower`(12)、`TGfxDescriptorChassis`(4)、`TGfxDescriptorRotor`(10)、`TGfxDescriptorRotorPack`(5)、`TGfxDescriptorModifyLevelBuild`(46)、`TGfxDescriptorAnimation`(309)：同名前缀族，**都不是** TGfxBuilder 的目标/来源，也无引用关系。
- `TDepictionDescriptor`(15,909)、`TResourceMultiMaterialMesh`(10,871)、`TTimelyReceiverFactoryCarrier`、`TDepictionTemplate` 等网格/LOD 链与 `TGfxBuilder` 无关；不要把「Builder」误当 MeshBuilder。
- 运行期/脚本类（NDF 无实例）：`TGfxInstance`、`TGfxInstanceWithMobile`、`TGfxInstancePorteur`、`TGfxInstanceInfoPanelEtiquette3D`、`TGfxInstancePath` 等 `_gfx_instance` 派生物；与 `_gfx.TAreaEffect` / `_gfx.TAreaManagerClient` / `_gfx.TGfxDescriptor` 同属 `_gfx` 脚本命名区，但 NDF 无数据引用关系。

## 4. 运行时 / EXE / Lua 证据（非 NDF）

### 4.1 类名块与 RTTI

- **EXE 反射类/字段名块**（`data/orig/WarGame3.exe.orig` @file `0x158ef74`）：`TGfxBuilder` 后紧跟 `GfxDescriptor`；到下一个类名 `TGfxDescriptor`（@file `0x158eff4`）之间没有别的字段名。NDF 也只有一个 `GfxDescriptor`——两处一致。
- **注册代码**（VA `0x9580f3`）：`push 0x198fb74`（`TGfxBuilder` 串），前面 `push 0x10`（疑似对象大小）；附近用 `0x95d9e0` 作为构造/回调；类元数据结构 @VA `0x1b81304`/`0x1b81310` 含 RTTI 名描述符指针 `0x1e8a5f8`。类型名在 `0x1e8a600`。
- **RTTI**（`archive/shelved/reverse_engineering/re_rtti.txt` L5642）：`01E8A600 .?AVTGfxBuilder@Eugen@@`。邻域是 GFx 表现层类（L5640–5650：`TGfxVisibleObjectItem` 容器、`TFxWrapperManager`、`TGfxControllerVisibleObject`、`TGfxControllerManager` 等）；`TGfxDescriptor` 在 L5611，`TGfxInstance` 在 L5754–5755，`TGfxDescriptorInfoPanelEtiquette3D` 在 L5766–5768。
- 动态 cast 辅助函数（VA `0xa21d50–0xa21d80`）在 `0xa21d58` `push 0x1e8a5f8`（`TGfxBuilder` 的 RTTI 描述符）——说明这个 C++ 类型确实在运行期被当作 Lua userdata 的类型判定目标。

### 4.2 Lua 绑定与只读反汇编

EXE 字符串里的 `_gfx` 族（@file）：

```text
0x159f3ac  "TGfxBuilder.GfxDescriptor is read-only"
0x159f418  "_gfx.TGfxBuilder"
0x159f3d4  "_gfx.TAreaManagerClient"   0x159f3ec  "_gfx.TAreaEffect"
0x159f400  "_gfx.TAreaManagerProxy"    0x159f42c  "_gfx.TGfxInstance"
0x159f440  "_gfx.TGfxInstanceWithMobile"  0x159f45c "_gfx.TGfxInstancePorteur"
0x159f478  "_gfx.TGfxDescriptor"       0x159f48c  "_gfx.TGfxDescriptorPathZonePortee"
0x159f574  "_gfx_instance.TGfxInstancePath"
0x159f5c0  "_gfx_instance.TGfxInstanceInfoPanelEtiquette3D"
```

Lua 绑定字符串块（@file）：`0x19a18bc "GfxDescriptor"`、`0x19a18cc "TGfxBuilder"`、`0x19a1974 "Create"`、`0x19a197c "TGfxDescriptor"`、`0x19a1938 "TGfxInstance"`、`0x19a1968 "__getitem__"`。查 `archive/shelved/reverse_engineering/re_xrefs.pkl` 的引用：

- `TGfxBuilder` 串（VA `0x1da24cc`）被 `0xa22249`（与 `Create` 成对）和 `0xa22325`（类型检查）引用；`Create` 串（VA `0x1da2574`）被 `0xa22244`（与 `TGfxBuilder`）和 `0xa22bb4`（与 `TGfxDescriptor`）引用。`0xa22244` / `0xa22bb4` 调用 `0x1543e60` 时都是 `Create` 串与类名串成对 → **`TGfxBuilder` 有 `Create` 方法，`TGfxDescriptor` 也有 `Create` 方法**。
- `GfxDescriptor` setter 路径（`0xa2229f` 起）：当赋非空值时在 `0xa222d6` `push 0x199ffac`，即错误串 `TGfxBuilder.GfxDescriptor is read-only` → **Lua 的 `TGfxBuilder.GfxDescriptor` 是只读属性**。
- getter 路径调用 `0x56c140`，其机器码是 `mov eax,[ecx+0xc]; ret` → 读的是 TGfxBuilder 对象 **+0xc** 的字段（与 NDF 里只有一个 `GfxDescriptor` 的形态一致）。
- **`TGfxBuilder.Create` 实现**（VA `0x957a50`）：

```asm
0x957a50  mov ecx, dword ptr [ecx+0xc]   ; this->[+0xc]（GfxDescriptor）
0x957a53  mov eax, dword ptr [ecx]        ; vtable
0x957a55  jmp dword ptr [eax+0x28]        ; 虚调用 descriptor 的 Create
```

- **`TGfxDescriptor.Create` 实现**（VA `0x629440`）：`mov eax,[ecx]; jmp dword ptr [eax+0x28]`（同样走 vtable+0x28 的虚方法）。
- `_gfx.TGfxInstance`（`0xa22770`→`kill`、`0xa2283c`→`set_visible`、`0xa22947`→`__getitem__`）以及 `_gfx.TGfxInstanceInfoPanelEtiquette3D`（`0x159f5c0`）与 `_gfx_instance.TGfxInstancePath` 等，说明这一族是**运行期 3D 标签实例**；`_gfx.TGfxBuilder` 是它们上游的构造入口。
- 这些都只是 EXE 字符串/绑定/反汇编的只读旁证，**没有找到实际调用这 24 个 builder 的脚本或调用点**；NDF 也无脚本字段。

### 4.3 能下的结论 / 不能下的结论

**较有把握（旁证强）**：TGfxBuilder 是 C++ 运行时类，Lua 可直接看到 `_gfx.TGfxBuilder`；它持有 descriptor（+0xc 的 `GfxDescriptor`，只读）并有 `Create`，其 `Create` 只是把调用转给 descriptor 的虚 `Create`；`TGfxDescriptor` 自己也有 `Create` 与 `__getitem__`；同一 `_gfx`/`_gfx_instance` 命名区里有 `TGfxInstance`、`TGfxInstanceInfoPanelEtiquette3D`。因此「TGfxBuilder = 一个持有 3D 标签样式 descriptor 的轻包装/建造入口；Create → 某个 TGfxInstance（很可能是可渲染的 3D 标签）」是高置信推测。

**未证（不能当事实）**：24 个 builder 哪个在什么 UI 状态被使用；引擎是按类枚举、按 TOPO 顺序、按固定 24 个槽，还是由 Lua 按索引/id 取；`Create` 的参数/返回值类型；新增/删除 builder 是否被接受；`GfxDescriptor` 能否挂在非 `TGfxDescriptor` 的派生类上；`__getitem__` 是否按 `SousElements` 名取子描述符；24 个 builder 是否全部被使用。→ §9。

## 5. 典型样本

**#113508（第一组，棕·黄题）**

```text
TGfxBuilder #113508  (top-level；唯 1 字段 GfxDescriptor)
  └ GfxDescriptor → TGfxDescriptor #113509  (top=False；唯 1 字段 SousElements)
       └ SousElements: MapList { 'info_panel' → TGfxDescriptorInfoPanelEtiquette3D #113510 }
            ├ VisibilityRange=TRAN[4] JustAfterShadingScene
            ├ GFxInstanceDirectRenderHandler → #18548 (TGFxInstanceDirectRenderHandler)
            ├ TextColor=(255,255,250,255)
            ├ BackgroundColor=(88,63,41,179)
            ├ TitleColor=(255,255,117,255)
            ├ TitleBackgroundColor=(88,63,41,179)
            ├ LineColor=(255,255,255,179)
            ├ ObjectiveManager → #113511 (TNewObjectiveManager)
            └ Layer=TRAN[50] MaterialBezierLine_Vision
```

**#113535（四色·深蓝，UI3DLayer_Wargame）**：`TGfxBuilder #113533 → TGfxDescriptor #113534 → info_panel #113535`。
`VisibilityRange=TRAN[64] UI3DLayer_Wargame`；`TextColor=(255,255,255,255)`；`BackgroundColor=(10,10,128,128)`；`TitleColor=(255,255,255,255)`；`TitleBackgroundColor=(96,96,96,255)`；无 `LineColor`；`ObjectiveManager→#113511`；`GFxInstanceDirectRenderHandler→#18548`；`Layer=TRAN[50]`。

**#113580（最后一组，黑底·蓝字）**：`TGfxBuilder #113578 → TGfxDescriptor #113579 → info_panel #113580`。
`VisibilityRange=TRAN[4]`；`TextColor=(0,0,255,255)`；`BackgroundColor=(0,0,0,128)`；`TitleColor=(255,255,255,255)`；`TitleBackgroundColor=(96,96,96,255)`；无 `LineColor`；`ObjectiveManager→#113511`；`GFxInstanceDirectRenderHandler→#18548`；`Layer=TRAN[50]`。

> 注意 #113511 是共享的 `TNewObjectiveManager`，不是任何一组 `(builder, descriptor, panel)` 的成员；#113507 是 25 个 `TGfxDescriptor` 里的建筑反馈根，也不是 builder 目标。

## 6. 怎么用、怎么改

1. **先认类**：`TGfxBuilder` 类索引 249，全库只有 24 个；没有 `ClassNameForDebug` / `_ShortDatabaseName`，也 **0 入边**。不要按名字搜，不要从单位 BFS 找——用类列表 / 顶层对象表 / 直接 id（#113508 起）。
2. **读一条链**：`TGfxBuilder #113508 → GfxDescriptor #113509 → SousElements['info_panel'] → TGfxDescriptorInfoPanelEtiquette3D #113510`；24 组逐条见 §1.2。组内只有 `(builder, descriptor, panel)` 三层；不再有第 4 层。
3. **改样式**：真正可调的是链末 `TGfxDescriptorInfoPanelEtiquette3D` 的 5 个 Color32、2 个 TRAN 与 2 个 ObjectReference（见其深档）。每个 panel 只有自己那条 descriptor 的 1 条入边，**24 个互不共享**；直接改某一 panel 只影响该预设（重复的 3 对相同配置除外，它们是不同对象）。
4. **换预设内容（不动根数）**：clone 要换的 `TGfxDescriptor` 与其 `SousElements['info_panel']` 的 `TGfxDescriptorInfoPanelEtiquette3D`（键保持 `'info_panel'`），把 clone `GfxDescriptor` 的 `SousElements['info_panel']` 指到 clone panel，再把对应 builder 的 `GfxDescriptor` 指到 clone descriptor。这样 24 个顶层 builder 的数量/身份不变，风险最小。
5. **新增第 25 个**：clone builder + descriptor + panel，重接 3 层引用，并把 clone builder 写进 `top_objects`/TOPO（top 标记）。若引擎按类枚举或按 TOPO 根枚举，它才「存在」；若按固定 24 槽/索引或按 id 取，可能无效/报错/崩溃。先做 T-GFXB-02。
6. **删除 builder**：未测；可能只是少一个预设，也可能被打包/索引假设炸掉（T-GFXB-03）。不在正式档里删。
7. **不要挂到单位**：`TApparenceModelModuleDescriptor.GfxDescriptor` 的 47 条是另一条路（46 `TGfxDescriptorModifyLevelBuild` + 1 `TGfxDescriptor #113507`）；普通单位外观走 `Depiction`，不需要也不能用 `TGfxBuilder`。`TGfxBuilder` 是全局顶层预设，不是模块，不能作为 `Modules` 项。
8. **不要就地改共享**：`TNewObjectiveManager #113511`（24 入边）、`TGFxInstanceDirectRenderHandler #18548`（47 入边 / 5 类）、`Layer TRAN[50]` 是共享件；要改 Scene/回调先 clone 目标再把自己的指针指过去。
9. **克隆工具/白名单**：`core/deep_clone.py` 的 `CLONE_CLASSES` 只有 12 个类，不含 `TGfxBuilder`、`TGfxDescriptor`、`TGfxDescriptorInfoPanelEtiquette3D`；深克隆单位后这些指针仍指原对象（本来也不可达）。要改就逐层手工 clone（用 `ndf_build` / `ndf_edit` 或通用对象写入；保持 `top` 标记）。
10. **运行时/Lua**：`_gfx.TGfxBuilder` 有只读的 `GfxDescriptor` 与 `Create`；`_gfx.TGfxDescriptor` 有 `Create` / `__getitem__`；`_gfx.TGfxInstance` 有 `kill` / `set_visible` / `visible` / `__getitem__`。如果脚本能取到 builder，可试着读 `builder.GfxDescriptor`、调 `Create()`（API 细节未验证，T-GFXB-05/06）。Lua 赋值 `builder.GfxDescriptor = ...` 会得到只读错误，不能做修改入口。
11. **改完自检**：仍 24 个 builder、每个 1 属性、全 top；24 个不同目标、均 class 248；24 个目标仍经 `'info_panel'` 到 24 个不同 panel；前向闭包仍 74 个。若新增对象，再核 TOPO 与对象数。
12. **对象页**：这不是 `/unit` 里点得到的模块；从顶层对象列表/按 id 打开。`Unit_T34_85M`、所有普通地面/通用单位都不引用它。

## 7. 坑

1. **不是网格构建器**：没有 `FileName`、`MeshDescriptor`、`DepictionTemplate`、资源/变换/坐标/文本字段；唯一字段是一个对象引用。名字里的「图形」指 3D GFx 浮签，不是模型。
2. **24 个 builder 全无名字**、0 入边、top-only；按名字、从单位页、从模块表都找不到。必须按类索引 249 + id 或顶层对象列表定位。
3. **别把 id/TOPO 顺序当语义顺序**：24 个都是匿名、无选择键/索引字段；哪个 builder 对应哪个 UI 状态未知（T-GFXB-08）。
4. **真正的样式字段都在下游**：builder/descriptor 本身几乎只是指针；样式在 `TGfxDescriptorInfoPanelEtiquette3D`（10 个属性），文字/字体/坐标/时长在运行时。不要在这两个类上找颜色或文本。
5. **共享件**：`#113511`（24 入边）、`#18548`（47 入边 / 5 类）、`TRAN[50]` Layer。改它们会同时动别的 3D 标签/路径/烟雾/调试标签。
6. **3 对 panel 逐字段相同**（#113510≡#113514、#113517≡#113520、#113523≡#113529）且四色副本分散在 4/64/198 三类 VR——别用「颜色唯一」来认 builder 序号。
7. **`GfxDescriptor` 只能指向合适的 TGfxDescriptor 链**：指到 #113507（无 SousElements）、`TGfxDescriptorModifyLevelBuild`、`TDepictionDescriptor`/网格资源、或 panel 本身，都会断链（未测，可能不显示/报错）。
8. **新增/删除 TGfxBuilder 未测**：可能按类枚举/按 TOPO 根/固定 24 槽/硬编码；不要假设多一个少一个没事。改现存 builder 指针、改 panel 颜色是更小风险。
9. **clone builder 必须写 top 标记/TOPO**：只新增对象但不进 `top_objects` 可能引擎永远看不到；TOPO 顺序是否影响语义也未测（T-GFXB-04）。
10. **`deep_clone` 不覆盖**：`CLONE_CLASSES` 不含本类族；单位深克隆不会复制这条全局链（也不影响单位）。
11. **Lua 只读**：`TGfxBuilder.GfxDescriptor` 不能写；24 个 builder 也没有可见的枚举/名字 API；不要写脚本去改它，改 NDF。
12. **不要与建筑反馈根 #113507 混**：它被 `UnitBarycentre #114238 → TApparenceModelModuleDescriptor #114241` 引用，不是 builder 目标；它没有 `SousElements`。
13. **属性表是 used-only**：不要给 `TGfxBuilder` 补 `_ShortDatabaseName` 等未声明字段（严格 schema 会拒绝）；schema 只有 `GfxDescriptor`。
14. **`/unit` 的模块添加/删除不适用**：`TGfxBuilder` 是顶层全局根，不是模块，不是 `Modules` 项；从单位 BFS 永远找不到。
15. **不要拿「#113507 有名字」推断 builder 也有名字**：24 个 builder 的目标描述符全匿名；名字只在 #113507 上，且不是给 builder 用的。
16. **静态数据只证明 24 个是独立顶层根**：不保证 24 个都被引擎实际使用；可能有预留/旧数据。
17. **`schema_reference.meaning` 只是自动直译**（「图形描述符（直译）」），不能当语义依据；功能名要读本档和 EXE/Lua 证据。

## 8. 试验规格（`tests[].status = not_run`；由 lead 统一测试通道执行，本 Agent 不启动游戏）

| id | 目的 | 做法（独立测试副本） | 预期 / 判定 |
|---|---|---|---|
| **T-GFXB-01** | `builder.GfxDescriptor` 是否实时决定样式 | clone `#113535` 的 panel 为 Pnew（BackgroundColor→洋红）与 `#113534` 为 Dnew，`Dnew.SousElements['info_panel']→Pnew`；把 `#113508.GfxDescriptor→Dnew`，其余 23 个不动；进有 3D 标签的战役/战斗 | 出现洋红且对应状态变色→字段实时生效；24 状态都没变→builder 未用/另取 handle |
| **T-GFXB-02** | 是否按类/顶层根枚举、能否有第 25 个 | 克隆整条 `#113508→#113509→#113510` 为 B25/D25/P25，P25 改独有洋红；把 B25 设为 top 并加入 TOPO；对照：同对象不进 TOPO/top=False | A 出现额外洋红→按 top 根；B 也出现→按类；都不出现→固定 24/索引；异常→数量硬编码 |
| **T-GFXB-03** | 删除 builder 的后果 | 先备份；删 `#113578` 整个对象；另试只删其 `GfxDescriptor`；进原场景 | 某状态消失/报错/崩→按固定数量/索引读；无变化→该 builder 未用/容错 |
| **T-GFXB-04** | TOPO 顺序是否语义索引 | 只交换 TOPO 列表中 `#113508` 与 `#113533` 的位置（保留两者 top 与各自 GfxDescriptor；二者本为棕 / 深蓝）；看两状态颜色是否随位置互换 | 互换→按 TOPO 顺序取；不变→顺序无意义 |
| **T-GFXB-05** | `_gfx.TGfxBuilder.Create` 是否工厂 | 若可加载脚本/调试控制台：取 `_gfx.TGfxBuilder` 对象（方式待查），读 `.GfxDescriptor` 对照 NDF id；调 `Create`，记录返回类型（是否 `_gfx_instance.TGfxInstanceInfoPanelEtiquette3D`）与是否出现 3D 标签 | 返回标签实例且可见→工厂语义坐实；否则需另找调用点 |
| **T-GFXB-06** | Lua 只读 + getter | 脚本里给某 TGfxBuilder 的 `GfxDescriptor` 赋值（nil/同对象都试），看是否得到 `TGfxBuilder.GfxDescriptor is read-only`；再读回验证为 TGfxDescriptor | 预期抛只读错误、读取成功（与 EXE setter 路径一致） |
| **T-GFXB-07** | 字段缺失/目标不匹配 | 克隆 builder：A 删 `GfxDescriptor` 或指 `#113507`（无 SousElements）；B 指 `SousElements` 无 `info_panel` 的 TGfxDescriptor 或 `#113502 TGfxDescriptorPath`；进游戏看忽略/回退/报错/崩溃 | 预期不显示 info_panel 或报错；正常忽略→容错。必须用 clone，别动原 24 链 |
| **T-GFXB-08** | 24 个匿名预设 → UI 的总映射 | 把 24 个 panel 的 `BackgroundColor` 改成 24 个唯一色（或每 4 条一组分色），其余字段不动；在 Army General 战役图与战斗里逐屏记录颜色→builder id/VR | 全部出现可为每个 builder 命名；只部分出现→有些预设特定模式/未使用。与 T-ETIQ3D-01 / T-GFXD-09 同向，可合并执行 |

## 9. 未知 / 待验证（open_questions）

1. **引擎如何取到 24 个 TGfxBuilder**：按类枚举所有 TGfxBuilder（会包括第 25 个）？按 TOPO 顶层顺序？按固定 id/硬编码 24 槽？还是只被 Lua 脚本按需按 id 取用？NDF 没有 ObjectReference/索引/名字指向它们（0 入边、无名字）。
2. **24 个 builder 分别对应哪些 UI 状态/用途**：只有目的 panel 的颜色/VR 分组可数（8 棕、13 四色、3 黑底；VR 4/64/196/197/198）。4 色（深蓝/浅蓝/绿/红）很像玩家/队伍色，棕与黑底含义未知；需 T-GFXB-08 逐一显色。
3. **`_gfx.TGfxBuilder.Create` 的参数、返回值、调用约定**：反汇编显示它取 +0xc 的 descriptor 并虚调用 `[vtable+0x28]`，但没有脚本样例；是否实例化 `TGfxInstanceInfoPanelEtiquette3D`、`_gfx.TGfxDescriptor.Create` 与它是否等价、`__getitem__` 是否按 `SousElements` 名取子描述符，都未验证。
4. **24 个 builder 在运行时是否是同一模板的 24 个实例**（Lua 通过索引/全局表拿到），以及脚本是否能枚举它们；当前没找到绑定里的枚举方法/名字（0x1da24cc 附近只有 `Create` / `GfxDescriptor`）。
5. **新增第 25 个/删除一个 TGfxBuilder 是否被接受**；clone builder 是否必须同时在 TOPO（top=True）；写入器能否改 TOPO；引擎是否预分配 24 槽（T-GFXB-02/03）。
6. **`GfxDescriptor` 能否指到 `TGfxDescriptor` 的其它运行时派生类**（如 `TGfxDescriptorDebugLabel` / `TGfxDescriptorPath`）而仍被 `builder.Create` 正确解释？NDF 声明类型只是 `TGfxDescriptor`；当前 24/24 都是通用 `TGfxDescriptor` + `SousElements['info_panel']`。
7. **为什么 24 个 builder 无 `_ShortDatabaseName`/`ClassNameForDebug`、24 个目标描述符全匿名**：是生成器批量造无名预设，还是故意不允许按名引用？（#113507 有名字，是建筑根、不是 builder 目标。）
8. **是否还有 NDF/EXE 未发现的字段**：NDF PROP 是 used-only，EXE 反射块只列 `GfxDescriptor`；不能完全排除运行时只读/未被内容使用的属性（目前无证据）。
9. **24 个 builder 的 id/TOPO 顺序是否等于生成顺序**、是否与 UI 展示顺序或状态机枚举一致？无数据支持。
10. **是否存在其它 NDF 包/模式独有的 TGfxBuilder**：本档只统计 `data/ndf/everything.ndfbin` 的 24 个，未查其它包。
11. **C++ 对象布局细节**：`+0xc` 是否就是 `GfxDescriptor`、`+0x0` 是否 vtable（推断）；`0x10` 注册参数是否对象大小仅结构旁证；没有反编译构造/析构，未确认是否有其它成员（如缓存/句柄）。
12. **T-34/普通单位为何不用它**：是否只有 Army General 动态战役 sector objective 标签/Lua 自定义标签才用，而非所有战斗标签？需实测。

## 10. 来源与复算

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式/完成标准）。
- `data/reports/schema_reference.json` → `TGfxBuilder`（objects 24；`GfxDescriptor` used 24/24、fill 1.0、samples `["-> TGfxDescriptor"]`、meaning `图形描述符（直译）`）。
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py` / `core/deep_clone.py`（只读重算；临时脚本 `%TEMP%\tgfxb_*.py`）；`data/reports/schema_classes.json`（375 类名单）；`data/schema/unit_schema/class_schema_all.json` L4392（TGfxBuilder 24 / 1 / GfxDescriptor）。
- `docs/UNIT_SCHEMA.md` L368（`TGfxBuilder | 24 | 1 | GfxDescriptor`）；`docs/NDF_DATA_GRAMMAR.md` §1.3（严格 schema、无继承、稀疏实例）、§1.4（ObjectReference 存储）、§6（30,258 顶层对象）。
- `docs/modules/03-visual.md` L60–63（`TApparenceModelModuleDescriptor.GfxDescriptor` 47 = 46 `TGfxDescriptorModifyLevelBuild` + 1 `TGfxDescriptor`；无 TGfxBuilder）；`docs/modules/00-overview.md`（无本类）。
- 同级深档：`docs/modules/deep/TGfxDescriptor.md` / `.json`（TGfxDescriptor 25 / 2；24 条 builder 链、0 入边、无名字），`docs/modules/deep/TGfxDescriptorInfoPanelEtiquette3D.md` / `.json`（链末样式、颜色/VisibilityRange/共享件），`docs/modules/deep/TAreaEffect.md` L80（EXE `_gfx.TGfxBuilder` 邻接 `_gfx.TAreaEffect` 等）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L5611、L5642、L5754–5768、L5821（TGfxBuilder / TGfxDescriptor / TGfxInstance 系列）。
- `data/orig/WarGame3.exe.orig` 字符串 @file 0x158ef74 / 0x158ef80（类/字段名块）、0x159f3ac（只读错误）、0x159f418（`_gfx.TGfxBuilder`）、0x19a18bc / 0x19a18cc / 0x19a1974 / 0x19a197c（Lua 绑定字符串）、0x159f5c0（`_gfx_instance.TGfxInstanceInfoPanelEtiquette3D`）。
- `archive/shelved/reverse_engineering/re_xrefs.pkl` + `archive/shelved/tools_legacy/` 的 `re_xref.py` / `re_query.py` / `re_pe.py`（只读 xref/反汇编，capstone 5.0.7）：0xa22244、0xa222d6、0x957a50、0xa22bb4、0x629440、0x56c140、0xa21d58。
- `archive/shelved/bigmek_data/schema/component_audit.json`（TGfxBuilder count 24 / prop_count 1 / sample_ids [113508,113512,113515,113518]）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（41 行通读；TGfxBuilder/GfxBuilder/GfxDescriptor/InfoPanel 0 命中）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（只列 3D 浮动标签族，不含 TGfxBuilder 字段级说明）。
- `web_search` 2026-12-21：`TGfxBuilder`、`TGfxBuilder Wargame`、`TGfxDescriptor Wargame Red Dragon Lua`、`_gfx TGfxInstance Create`、`TGfxBuilder.GfxDescriptor`、`Eugen TGfxInstanceInfoPanelEtiquette3D` —— 未找到相关社区/官方文档；grep.app 尝试返回 HTTP 429。
- `docs/SCRIPTING.md`、`docs/SCRIPT_DSL.md`、`data/reports/script_dsl.json`：grep `TGfxBuilder`/`GfxBuilder`/`GfxDescriptor` 0 命中。
- 只读：未启动游戏、未改 NDF。
