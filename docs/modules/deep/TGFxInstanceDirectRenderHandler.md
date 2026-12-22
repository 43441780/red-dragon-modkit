# TGFxInstanceDirectRenderHandler · GFX 实例直接渲染处理器（3 实例的 GFx 3D 标签/路径 Scene 句柄）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-directrender` · 状态 **needs_test** · 置信度 **确定**（结构/计数/取值/引用/共享/可达性为只读全量重算；类工厂、构造器、字段注册 @0x14、RTTI 基链为只读 EXE 静态；**未启动游戏**，Scene 语义、换 handler 效果、克隆接受度未实测）
> 机器可读版：[`data/modules/deep/TGFxInstanceDirectRenderHandler.json`](../../../data/modules/deep/TGFxInstanceDirectRenderHandler.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · 任务编号 `deep-375`（团队任务板当前为空，查无此条；按 lead 消息编号记录）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…D2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`）只读。**未启动游戏、未改 NDF。**
> 机器复算：`%TEMP%\gfxhandler_*.py`（只读加载 everything.ndfbin / WarGame3.exe.orig / re_rtti.txt / re_xrefs.pkl）；本轮只写本档与同名 JSON。
> **名字提醒**：本类 = `TGFxInstanceDirectRenderHandler`，不是 `TGfxDescriptorWithGFxInstanceDirectRenderHandler`（C++ 中间基类）、不是 `TGfxDescriptor*` 系列、也不是运行时 `TGfxInstanceDirectRender`。

## 0. 一句话

**TGFxInstanceDirectRenderHandler 是 GFx 3D 标签/路径描述符引用的『直接渲染处理器』小对象**：全库只有 **3** 个实例（`#18548 / #115099 / #115100`）、只有 **1** 个字段 `Scene`（TransTableReference，**没有任何 ObjectReference 出边**）。其中 **#18548 正是被 47 个描述符 / 5 个类共享的那一个**（InfoPanel 25 + Path 13 + PathZonePortee 4 + DebugLabel 4 + Texte 1），它的 Scene=TRAN[1] M3D；另两个入度 0 的备用件 `#115099`（同为 M3D）与 `#115100`（TRAN[192] Fx_Deplacement_Boat_Front）是现成的替换候选。

| 问题 | 结论 |
|---|---|
| 它是什么 | GFx 3D 世界标签/路径的**直接渲染处理器**记录（Scene 句柄）；RTTI：`TGFxInstanceDirectRenderHandler → IExecutor → TBaseClass → …`，类名串 VA 0x19922a0、类描述符 `[0x202d460]`、类索引 49 |
| 实例 / 属性 | **3** 个（#18548 / #115099 / #115100）；**1** 个声明属性 `Scene`（TransTableReference）；**3/3 填充（100%）**；0/3 `ClassNameForDebug`；3/3 `top=True` |
| **#18548 是否本类** | **是（已核实）**。`#18548` 是 `TGFxInstanceDirectRenderHandler` 3 个实例之一（类索引 49；`class-objs` 恰为 18548,115099,115100），不是别的类 |
| 谁引用它 | **47 条入边全部 → #18548**：TGfxDescriptorInfoPanelEtiquette3D 25 + TGfxDescriptorPath 13 + TGfxDescriptorPathZonePortee 4 + TGfxDescriptorDebugLabel 4 + TGfxDescriptorTexte 1；全来自字段 `GFxInstanceDirectRenderHandler`。字段由 C++ 中间基类 `TGfxDescriptorWithGFxInstanceDirectRenderHandler` 引入（EXE @0x2c）。`#115099`/`#115100` 入度 0 |
| 它引用谁 | **ObjectReference 0 条**。唯一字段 Scene 是 TransTableReference：`TRAN[1] M3D ×2`（#18548,#115099）+ `TRAN[192] Fx_Deplacement_Boat_Front ×1`（#115100）。前向闭包（含自身）= **1**（只有自己） |
| 3 个怎么分 | `#18548`（47 入边，5 类共用）与 `#115099`（0 入边）Scene 同为 **TRAN[1] M3D**；`#115100`（0 入边）是唯一 Scene 不同者：**TRAN[192] Fx_Deplacement_Boat_Front** |
| 共享面 | #18548 47 条入边 / 5 类；TRAN[1] M3D 全库 11 次字段用法（本类 2 + SceneForCallbacks 9）；TRAN[192] 7 次（本类 1 + Scene2D 6）。无其它共享对象（0 出边） |
| 单位可达 | **不可达**。T-34 #19914 前向闭包 295 ∩ 本类 = 0；TWorldInterface #115030 前向闭包 18,365（含自身）**含 #18548**（只含这 1 个 handler） |
| 最大坑 | ① 名字三连混（WithGFx 是基类、InstanceDirectRender 是运行时类）；② #18548 是 47 入边共享，**绝不要原地改**；③ Scene 是 TRAN 不是 @id；④ token 名别硬读（Fx_Deplacement_Boat_Front 也是 Scene2D）；⑤ 没有追到 Scene 的消费点，渲染语义未证；⑥ tests 全部 not_run |

## 1. 全量数据画像

### 1.1 类声明与唯一属性

- `TGFxInstanceDirectRenderHandler`：**CLAS 索引 49**（0-based）。**3 个实例**：`#18548`（offset 0x1327d7）、`#115099`（0x1095205）、`#115100`（0x109521d）。**0/3 `ClassNameForDebug`**；**3/3 top=True**。
- **1 个声明属性**（pid **314**；`schema_reference.json` L4734–4752、`class_schema_all.json` L4032–4043 一致），3/3 全填，**无稀疏、无额外属性**：

| # | 属性 | prop id | 类型 | NDF 值类型 | EXE offset | 填充 | 一句话 |
|---:|---|---:|---|---|---|---:|---|
| 1 | `Scene` | 314 | TransTableReference | 全局 TRAN 下标 | 0x14 | 3/3 | 2×TRAN[1] M3D（#18548,#115099）；1×TRAN[192] Fx_Deplacement_Boat_Front（#115100） |

- **NDF schema 是 used-only**：本类只列这 1 条属性；EXE 该类也只注册 1 条字段（0x96f9e0 的 `Scene` @0x14）。没有继承字段可写，没有 `Layer`、`VisibilityRange`、`ViewVariantDescriptor`、`ClassNameForDebug`。
- 全库 **名字恰为 `Scene` 的属性只有本类这 1 条**（class 49，pid 314）；别类的 `Scene2D` / `Scene3D` / `SceneForCallbacks` 是不同字段名，不能写到本类（严格 schema）。
- `schema_reference.json` 的 `meaning` 是自动直译「场景（直译）」；本档在下文给出从取值/用法/EXE 推断的更具体语义，但**不能当已验证**。
- 没有 `List`/`Map`/`Blob`，没有 `ClassNameForDebug`。

### 1.2 三个实例全表

| id | top | Scene | 入度 | 前向闭包（含自身） | 反向闭包（含自身） | 角色 |
|---:|---|---|---:|---:|---:|---|
| **#18548** | True | **TRAN[1] M3D** | **47** | 1 | **110** | 唯一被引用的 handler：5 个类、47 个描述符共享 |
| #115099 | True | TRAN[1] M3D | 0 | 1 | 1 | 零入边备用；与 #18548 同 Scene、不同对象 → 换 handler 身份候选（T-GFXIDRH-01） |
| #115100 | True | **TRAN[192] Fx_Deplacement_Boat_Front** | 0 | 1 | 1 | 零入边备用；全库唯一 Scene 不同 → 换 Scene 候选（T-GFXIDRH-02） |

- 逐值：`#18548.Scene=TRAN[1]`（n.trans[1]='M3D'）；`#115099.Scene=TRAN[1]`；`#115100.Scene=TRAN[192]`（n.trans[192]='Fx_Deplacement_Boat_Front'）。没有空值/未填。
- 三个对象都是 top-Level，都没有名字；**top=True 不等于被引用**（#115099/#115100 就是反例）。

### 1.3 引用图（全量）

```text
     TGfxDescriptorInfoPanelEtiquette3D  ×25 ─┐
     TGfxDescriptorPath                  ×13 ─┤  GFxInstanceDirectRenderHandler
     TGfxDescriptorPathZonePortee         ×4 ─┼─► TGFxInstanceDirectRenderHandler #18548
     TGfxDescriptorDebugLabel             ×4 ─┤        └─ Scene = TRAN[1] M3D
     TGfxDescriptorTexte                  ×1 ─┘        (top=True, 47 入边, 0 出边)

     TGFxInstanceDirectRenderHandler #115099  {Scene: TRAN[1] M3D}              (top, 0 入边)
     TGFxInstanceDirectRenderHandler #115100  {Scene: TRAN[192] Fx_Deployment…} (top, 0 入边)
```

**47 条入边的来源（全部字段 = `GFxInstanceDirectRenderHandler`，47 个互不相同的对象）：**

| 来源类 | 条数 | 字段 pid | 对象 id |
|---|---:|---:|---|
| TGfxDescriptorInfoPanelEtiquette3D | 25 | 307 | #18545, #113510, #113514, #113517, #113520, #113523, #113526, #113529, #113532, #113535, #113538, #113541, #113544, #113547, #113550, #113553, #113556, #113559, #113562, #113565, #113568, #113571, #113574, #113577, #113580 |
| TGfxDescriptorPath | 13 | 291 | #18542, #18543, #18583, #18584, #18585, #18586, #18587, #113502, #113505, #115046, #115093, #115095, #115097 |
| TGfxDescriptorPathZonePortee | 4 | 257 | #18539, #18540, #18541, #18546 |
| TGfxDescriptorDebugLabel | 4 | 1432 | #113479, #113485, #113495, #113499 |
| TGfxDescriptorTexte | 1 | 1679 | #115038 |

- **入边扫描**：全库 126,019 对象的所有属性值递归扫（List/MapList/Map 的值与键，共 385,812 条 ObjectReference 边）→ #18548 恰 **47** 条、来自 **47** 个不同对象；#115099=0；#115100=0。没有 List/Map/嵌套路径的入边，也没有其它类/字段。
- **出边**：ObjectReference **0**；TransTableReference 3 条（Scene）。前向闭包（含自身）三个都是 1。
- **反向闭包（含自身）**：#18548=**110**，组成 = 47 个直接来源 + 63 个上游（或按类）：TGfxDescriptorInfoPanelEtiquette3D 25、TGfxBuilder 24、TGfxDescriptor 24、TGfxDescriptorPath 13、TGfxDescriptorPathZonePortee 4、TGfxDescriptorDebugLabel 4、TGfxDescriptorTexte 1、TGFxInstanceDirectRenderHandler 1（自身）、TBaseUniteConstantes 1、TWorldConstantes 1、TWorldInterface 1、TCommandementZoneManagerDescriptor 1、TDeploiementZoneManagerDescriptor 1、TGamePhaseManagerDescriptor 1、TWargameGamePhaseDescriptor 1、TDeploiementGamePhaseDescriptor 1、TScriptZoneManagerDescriptor 1、TPathDrawingManager 1、TPathGroupManager 1、TDynamicPathDrawerDescriptor 1、TCurrentSelectionFeedbackManager 1、TCurrentProductionFeedbackManager 1。#115099/#115100 各自反向闭包 = 1（只有自己）。
- **上一层（父对象）**：47 个来源再往上共有 **33 个不同父对象 / 50 条边**：TGfxDescriptor 24 个对象（24 条，SousElements['info_panel']→24 个 InfoPanel）、TBaseUniteConstantes #18529 7 条（GfxCercleZoneVision→#18539、GfxCercleCheminPorteeMax→#18540、GfxCercleCheminPorteeMaxRaytrace→#18541、GfxChemin→#18542、GfxCheminGhost→#18543、GfxFumigeneEtiquette→#18545、GfxCercleDispersion→#18546）、TCommandementZoneManagerDescriptor #18574 5 条（ReinforcementLocationFeedbackDescriptor→#18583、AerialCorridorLocationFeedbackDescriptor→#18584、EnemyAerialCorridorLocationFeedbackDescriptor→#18585、MaritimeCorridorLocationFeedbackDescriptor→#18586、EnemyMaritimeCorridorLocationFeedbackDescriptor→#18587）、TDeploiementZoneManagerDescriptor #18575 5 条（同 5 字段）、TWorldConstantes #115029 4 条（GfxTextDebugIA/GfxTextStun/GfxTextCritic/GfxTextAdjustedArtilleryShot）、TScriptZoneManagerDescriptor #115036 1 条（ReinforcementLocationFeedbackDescriptor→#18583）、TCurrentProductionFeedbackManager #115035 1、TCurrentSelectionFeedbackManager #115034 1、TWorldInterface #115030 1（GfxAffichageInfoCurseur→#115038）、TDynamicPathDrawerDescriptor #115039 1。数据面可见：#18548 挂在**全局** GFx 标签/路径族，不是单位。

**可达性：**

- `Unit_T34_85M #19914` 前向闭包 **295** 个对象 ∩ 本类 3 个 = **0**（#18548/#115099/#115100 都不在）。本类不是模块，没有 ControllerName/Modules/InitStage；`/unit` 里找不到它。
- `TWorldInterface #115030` 前向闭包 **18,365**（含自身）包含 #18548（只含这 1 个 handler；不含 #115099/#115100）。
- `data/editor/project.json` 对 18548/115099/115100 精确数字匹配 **0** 次。
- `core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类；单位 deep_clone 不会复制它。

### 1.4 共享面（改前必看）

| 目标 | 类 | 入度 | 谁引用 | 改它影响 |
|---|---|---:|---|---|
| **#18548** | TGFxInstanceDirectRenderHandler | **47** | InfoPanelEtiquette3D 25 + Path 13 + PathZonePortee 4 + DebugLabel 4 + Texte 1 | 5 类 47 个描述符的 GFx 3D 直接渲染；**Scene=TRAN[1] M3D**。改 Scene 会让五族一起变 |
| #115099 | TGFxInstanceDirectRenderHandler | 0 | 无（Scene=TRAN[1] M3D） | 同 Scene 的现成替换候选（T-GFXIDRH-01） |
| #115100 | TGFxInstanceDirectRenderHandler | 0 | 无（Scene=TRAN[192] Fx_Deplacement_Boat_Front） | 唯一 Scene 不同的候选（T-GFXIDRH-02） |
| TRAN[1] M3D | TRAN token（非对象） | 11 次字段用法 | 本类 Scene 2 + TMetaCircleDrawer.SceneForCallbacks 7 + TNewObjectiveManager.SceneForCallbacks 1 + TLabelManager.SceneForCallbacks 1 | token 只是字面共享；改本类字段只影响该字段。不要把 TRAN 当对象改 |
| TRAN[192] Fx_Deplacement_Boat_Front | TRAN token（非对象） | 7 次字段用法 | 本类 Scene 1 + TModernWarfareLabelTransformation.Scene2D 4 + TLabelTransformFakePerspective.Scene2D 1 + TLabelTransformPixelConstant.Scene2D 1 | 同上；同 token 被 6 个 label-transform 用作 Scene2D |

- 本类**没有**要 clone 的共享 ObjectReference 目标：**出边 0**。
- 共享只发生在「47 条入边 → #18548」这一件事上。其它两个实例是零引用，不代表它们现在是模板。

### 1.5 命名、历史译名与相近类

- 旧译名（`archive/shelved/projects/editor/zh_labels.json` L1564）是「**特效直接处理器**」，`component_audit.json` 的 zh_class 同；旧标题偏「特效」，不如 `deep_state` 的「GFX 实例直接渲染处理器」准确。本档标题用后者。
- **不是** `TGfxDescriptorWithGFxInstanceDirectRenderHandler`：后者是 **C++ 中间基类**（NDF 0 实例、不在 375 类里），它注册字段 `GFxInstanceDirectRenderHandler` @0x2c，是 5 个消费者类继承来的那一层。本类只是该字段指向的对象。
- **不是** `TGfxInstanceDirectRender`（运行时 C++ 实例基类，NDF 无实例）；**不是** `TGfxInstanceDebugLabel` / `TGfxInstanceInfoPanelEtiquette3D` 等实例类。
- **不是** `TGfxDescriptor`、`TGfxDescriptorInfoPanelEtiquette3D`、`TGfxDescriptorPath` 等任何 `TGfxDescriptor*` 类（那些是消费者，不是本类）。
- **不是** `TViewVariantDescriptor`：本类没有 ViewVariantDescriptor/Layer 字段，前向闭包 0 个 VVD；层选择器是 Path/PathZonePortee 那一档次的事。
- 与 `TNewObjectiveManager #113511` / `TLabelManager #113595` / `TMetaCircleDrawer` 都用 `SceneForCallbacks=TRAN[1] M3D`，但字段名/类都不同，不是本类实例。
- 5 个消费者类的继承链（RTTI）：`TGfxDescriptorInfoPanelEtiquette3D` / `TGfxDescriptorTexte` → `TGfxDescriptorWithGFxInstanceDirectRenderHandler` → `TGfxDescriptor`；`TGfxDescriptorPath` / `TGfxDescriptorPathZonePortee` → `TGfxDescriptorPathBase` → `TGfxDescriptorWithGFxInstanceDirectRenderHandler` → `TGfxDescriptor`；`TGfxDescriptorDebugLabel` → `TGfxDescriptorWithGFxInstanceDirectRenderHandler` → `TGfxDescriptor`。**五类都从同一中间基类继承这个字段**，这就是为什么全库只有这 5 类引用本类。

## 2. `Scene` 字段专题（本类唯一属性）

### 2.1 取值与分布

| 值 | 实例 | 条数 | 备注 |
|---|---|---:|---|
| `TRAN[1] M3D` | #18548, #115099 | 2 | #18548 被 47 个消费者共用；#115099 零入边 |
| `TRAN[192] Fx_Deplacement_Boat_Front` | #115100 | 1 | 唯一 Scene 不同的 handler；零入边 |

- 全库同名 `Scene` 字段仅本类（1 属性 / 3 用）。可对照的相邻字段名：`Scene2D`、`Scene3D`、`SceneForCallbacks`。
- `TRAN[1]` 全库 **11** 次字段用法：本类 2（#18548,#115099）+ `TMetaCircleDrawer.SceneForCallbacks` 7（#4,#6,#8,#10,#12,#14,#16）+ `TNewObjectiveManager #113511.SceneForCallbacks` 1 + `TLabelManager #113595.SceneForCallbacks` 1。
- `TRAN[192]` 全库 **7** 次：本类 1（#115100）+ `TModernWarfareLabelTransformation.Scene2D` 4（#113478,#113484,#113498,#113607）+ `TLabelTransformFakePerspective #113491.Scene2D` 1 + `TLabelTransformPixelConstant #113592.Scene2D` 1。

### 2.2 语义（推断，未实测）

- 名字与上下文（类名 DirectRender**Handler**、字段名 Scene、RTTI 的 `TGfxInstanceRegistrationHelper<…, TGfxInstanceDirectRender, TGfxDescriptor>`）支持的合理推断：它是 GFx **直接渲染路径的 scene 标识**——告诉某个 GFx 3D 标签/路径实例「登记/绘制到哪个场景」。
- **M3D** 与 WSD 文本中的 `$/M3D/Scene/...` 前缀一致（例如 Camera 在 WSD 写 `$/M3D/Scene/CameraPrincipale`，编译库是 TRAN[3] DefaultWorld）；很可能对应主 3D 场景。但 **TRAN 是分段 token，不是完整路径**（参见 `THaloModuleDescriptor` 档的提醒），不能把 `M3D` 当作可拼的完整场景名。
- **Fx_Deplacement_Boat_Front** 这个名字像「船体前部移动特效」，可它同时是 6 个 label-transform 的 `Scene2D` 值（全库 7 次，其中本类 1 次）。这提示 token 名与「场景/2D 层」的用法可能解耦，**不要按字面把 #115100 解释成船特效**。
- 关键限制：本轮**没有**在 TGfxInstanceDebugLabel 的创建/更新代码里找到直接读取消费者字段 +0x2c 并取 `[handler+0x14]` 的指令（详见 §3.3）。所以「Scene 决定渲染场景/pass」只是基于命名与结构的最合理推断，**不是已验证结论**。它也可能只在注册/初始化时经属性反射读到，或部分未启用。

### 2.3 编辑语法

- 只能写 TRAN：文本写法 `tran:M3D` / `tran:Fx_Deplacement_Boat_Front`，或直接写 TRAN 下标；JSON 形态是 `{"$tran":"M3D"}`。**不是 `@id`，不是字符串路径**。
- 例：`set <对象> Scene tran:M3D`（在 clone 的 handler 上试；**不要**直接对 #18548 做）。`python core\ndf_explore.py object 18548 --depth 2` 读回 `Scene TransTableReference TRAN[1] M3D`。
- 改名无效：本类没有 `_ShortDatabaseName`/`ClassNameForDebug`；值只是 TRAN token 的引用，不会影响别的字段。

## 3. 引擎里怎么起作用（EXE 静态证据）

### 3.1 类工厂、构造器、字段注册（VA，imagebase 0x400000）

| 项 | VA / 值 | 证据 |
|---|---|---|
| 类名串 | **0x19922a0** `TGFxInstanceDirectRenderHandler` | 唯一 xref 0x969f83（类工厂） |
| 类工厂 | **0x969f20–0x969fc3** | 先确保 `[0x2011cd4]`=TBaseClass 类描述符（0x557e30 建立）；分配 0xAC 字节类描述符；`push 0 / push 0x28 / push 0x19922a0 / push 0x96d710 / push [0x2011cd4]` → `0x54f140` → 存 `[0x202d460]` |
| 类描述符全局 / getter | `[0x202d460]`；getter **0x964080** | `mov eax,[0x202d460]; ret` |
| 实例大小 / 构造器 | **0x28 字节**；ctor **0x96d710–0x96d7ab** | 分配 0x28 → `call 0x5821e0`（基类构造）→ `lea ecx,[edi+8]; call 0x54ec90` → `[edi]=0x1990d84`、`[edi+8]=0x1990d90` → 清 `[edi+0x14] / [0x18] / [0x1c] / [0x24]` → 返回 `edi+8`（非空时）否则 0 |
| 字段注册 | **0x96f9e0–0x96fa01**：`Scene` @ **0x14** | `esi=[0x202d460]`；`push 0x14 / push 8 / push 0x193fcec('Scene') / call 0x6a7990` → `0x5658a0` 注册（只此 1 条） |
| 字段名串 | **0x193fcec** `Scene` | 17 条 xref（多类 Scene/SceneForCallbacks 字段共用这个字符串） |
| 字段构造器 | `0x6a7990` | 构造 name（0x54ec10）、设 `[esi+0xc]=arg3-arg2`、type vtable 0x19641bc；其它 Scene/SceneForCallbacks 字段也走它（本处参数是 `0x14` 与 `8`，其余多为 `offset` 与 `0`，第二参差异未解） |
| 中间基类 | `TGfxDescriptorWithGFxInstanceDirectRenderHandler` 工厂 **0x96aad0**，name 0x19922c0，size 0x30，基 TGfxDescriptor `[0x202cdec]`，ctor 0x4de3b0；字段 `GFxInstanceDirectRenderHandler`@0x2c 注册 **0x970c60–0x970c81**（`push 0x2c / push 0 / push 0x19922f4` → 0x9645d0 → 0x5658a0） | 这是 5 个消费者的字段来源（继承来的）；本类自己的字段只有 Scene |

- 对象布局：`0x28` 字节；Scene 在 **+0x14**（构造器清零）。ctor 还清 +0x18 / +0x1c / +0x24（NDF 无对应字段），并在 `[edi]` 与 `[edi+8]` 各装一个 vtable（0x1990d84 / 0x1990d90）。ctor **返回 edi+8**（不是 edi）——对象内部有两个子对象/vptr，NDF 字段偏移是相对哪个基址、以及 +8 调整的精确含义，未逐指令确认。
- 字段注册只一条 `Scene`：EXE 没有别的字段注册；NDF used-only 的 1 属性与它一致。

### 3.2 RTTI 基链与相关类型

```text
TGFxInstanceDirectRenderHandler
  → IExecutor
  → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor
    → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor
```

- 自解 CHD `0x1b83b3c`（`re_rtti.txt` L5758 类型名）。**IExecutor** 是接口/可执行基类——它是 `IExecutor` 的实现者，暗示这个 handler 是可被调度的；但 IExecutor 的虚方法/调用点本轮没解。
- 5 个消费者的 RTTI 层级（全部经 `TGfxDescriptorWithGFxInstanceDirectRenderHandler`）已在 §1.5；对照 `re_rtti.txt` L5766/L5631–5632 等。
- 相关 RTTI（`re_rtti.txt`）：L5748–5751 `TPropertyTraits<refptr<TGFxInstanceDirectRenderHandler>>` 系列；L5820 `TPropertyFastAndDumbReadWriteField<refptr<TGFxInstanceDirectRenderHandler>>`；L5768 `TGfxInstanceRegistrationHelper<TGfxInstanceInfoPanelEtiquette3D,TGfxInstanceDirectRender,TGfxDescriptor>`；L5802 同类 DebugLabel；L5632 WithGFx 描述符基类。这些说明它是一个 TBaseClass 派生的、以 refptr 持有并被 NDF ObjectReference 引用的对象。
- 其它 0x202d460 引用：0x964080（getter）、0x9676d0–0x96770e（以类描述符调 0x55dcc0 的转发/复制辅助）、0x9682c1 附近（复制/序列化路径）等；都可读但没直接给出 Scene 消费。

### 3.3 没追到的部分（诚实边界）

- **没有找到读 `[消费者描述符+0x2c]`（GFxInstanceDirectRenderHandler）再取 `[handler+0x14]`（Scene）的指令**。TGfxInstanceDebugLabel 创建器 0x961FF0 只把描述符传给 ctor 0x966B90；ctor 读 `[desc+0x30]`（DebugLabelDescriptor），不读 +0x2c。可能是属性/反射路径、注册阶段，或部分未用——留作 open question（T-GFXIDRH-01/02）。
- **IExecutor 的方法/调用点没解**。
- **Scene 的 scene 解析逻辑没解**（M3D 这个 token 被谁解析？是否就是主 3D 场景？Fx_Deplacement_Boat_Front 为什么被用于 Scene2D？）。
- 本轮只扫描了 `data/ndf/everything.ndfbin` 与 `data/orig/WarGame3.exe.orig`；别的 ndfbin/版本未查。

## 4. 怎么用 / 怎么改

### 4.1 定位（看）

- 本类**不在 `/unit` 单位页**（不可从任何单位到达）。从 5 个消费者类反查：`TWorldConstantes #115029` → `GfxTextAdjustedArtilleryShot/GfxTextCritic/GfxTextDebugIA/GfxTextStun` → 4 个 `TGfxDescriptorDebugLabel` → `GFxInstanceDirectRenderHandler` → **#18548**；或 `TWorldInterface #115030.GfxAffichageInfoCurseur` → `TGfxDescriptorTexte #115038` → #18548；或 `TBaseUniteConstantes #18529`（7 条）→ 4 个 PathZonePortee + 3 个 Path → #18548。
- 按 id 看：`python core\ndf_explore.py object 18548 --depth 2`；列出 3 个：`python core\ndf_explore.py class-objs TGFxInstanceDirectRenderHandler`（输出应为 #18548、#115099、#115100）。表编辑器按类过滤也只能看到这 3 个。
- 3 个对象**都没有 ClassNameForDebug**，不能按名字搜；按 id 或 TRAN 值（2×M3D、1×Fx_Deplacement_Boat_Front）认。

### 4.2 改 Scene / 换 handler

- **只读看**：`object 18548` 会显示 `Scene TransTableReference TRAN[1] M3D`。
- **要改某一条（推荐）**：clone 它的**消费者描述符**，再把 clone 的 `GFxInstanceDirectRenderHandler` 从 #18548 改指：
  - 想测「换 handler 身份、Scene 不变」→ **#115099**（零入边、Scene=TRAN[1] M3D，与 #18548 只差对象身份）。见 T-GFXIDRH-01。
  - 想测「Scene 不同」→ **#115100**（零入边、Scene=TRAN[192] Fx_Deplacement_Boat_Front）。见 T-GFXIDRH-02。
  - 想保留 #18548 的值但另改 Scene → clone #18548 得到 g_h，改 g_h.Scene，再把消费者的字段指 g_h（T-GFXIDRH-02/04）。
- **不要原地改 #18548.Scene**：47 条入边 / 5 类（InfoPanel 25、Path 13、PathZonePortee 4、DebugLabel 4、Texte 1）会一起受影响。这正是 T-GFXIDRH-06 要验证的共享事实，只能在备份后由统一通道做。
- 不要改 #18548 之外的其他 46 个消费者来「减少影响」——那会破坏 5 个类的其他标签；要隔离就 clone 消费者。

### 4.3 克隆 / 新增（伪代码，实际走 lead 的统一编辑通道）

```text
# A) 换 handler 身份，Scene 不变（T-GFXIDRH-01）
clone TGfxDescriptorDebugLabel #113479 → g_dbgdesc
set g_dbgdesc GFxInstanceDirectRenderHandler @115099
set <TWorldConstantes #115029> GfxTextAdjustedArtilleryShot @g_dbgdesc
# 触发 AdjustedArtilleryShot 观察

# B) 换 Scene（T-GFXIDRH-02）
clone TGFxInstanceDirectRenderHandler #18548 → g_handler
set g_handler Scene tran:Fx_Deplacement_Boat_Front
clone TGfxDescriptorDebugLabel #113479 → g_dbgdesc
set g_dbgdesc GFxInstanceDirectRenderHandler @g_handler
set <TWorldConstantes #115029> GfxTextAdjustedArtilleryShot @g_dbgdesc
```

- clone 消费者时只 clone 它这一层通常够（只改 handler 指向时）；若要改颜色/文字等，按各消费者深档 clone 自己的子对象。
- 本类**不在** `core/deep_clone.py` 的 `CLONE_CLASSES`：单位深克隆不会复制它（单位也到不了它）。本类 3 个实例都是 top=True 顶层对象；新增/克隆的 top 语义与引擎接受度未测（T-GFXIDRH-04）。
- 不能加字段：严格 schema 只声明 Scene（EXE 也只注册 Scene）。要加 `VisibilityRange`、`Layer`、`ViewVariantDescriptor` 等 → 会被拒；这些在消费者/别的类。

### 4.4 该做 / 不该做

- 该做：改前备份 `everything.ndfbin`；一次只改一个变量；保留原对象作对照；按 T-GFXIDRH-01..07 交 lead 统一测试通道；把 `Scene` 当 TRAN 写；先 clone 再改。
- 不该做：原地改 #18548（47 入边 / 5 类）；把 Scene 写成 `@id`、字符串路径或不存在的 TRAN；给本类加字段/继承字段；把 #115099/#115100 当「已被使用」；把 Scene 的 token 名当字面语义（尤其 Fx_Deplacement_Boat_Front）；把静态推断写成「已验证渲染」。

## 5. 坑（改前必读）

1. **名字三连混**：本类 `TGFxInstanceDirectRenderHandler`（3 个 NDF 实例，只有 Scene）≠ `TGfxDescriptorWithGFxInstanceDirectRenderHandler`（C++ 中间基类、NDF 0 实例）≠ `TGfxInstanceDirectRender`（运行时实例基类）。本类不是 TGfxDescriptor 本体。
2. **#18548 是 47 条入边 / 5 类共享**（InfoPanel 25 + Path 13 + PathZonePortee 4 + DebugLabel 4 + Texte 1）。**绝不要原地改 #18548.Scene**；五族 GFx 3D 标签/路径会一起受影响。
3. **#115099 / #115100 入度 0，但不是自动模板**；它们 top=True 却没人引用。别因为 top=True 就以为在用。
4. **Scene 是 TRAN 下标，不是 ObjectReference**：不能写 `@id`，不指向对象，不是字符串路径。写 `tran:名` 或下标；JSON 写 `{"$tran":"M3D"}`。
5. **token 名别硬读**：`M3D` 与 `$/M3D/Scene/...` 前缀相符，但 `Fx_Deplacement_Boat_Front` 同时是 6 个 label-transform 的 `Scene2D` 值（全库 7 次用法），名字像船特效却用于 2D；TRAN 是分段标识。
6. **全库叫 Scene 的属性只有本类**；别类的 `Scene2D` / `Scene3D` / `SceneForCallbacks` 不同字段，不能写到本类（严格 schema 只声明 Scene 1 个属性）。
7. **严格 schema + EXE 也只注册一条**：不要加 Layer、VisibilityRange、ViewVariantDescriptor、Handler、SceneName、Model 等；本类 EXE 只有 Scene @0x14。
8. **3 个对象都没有 ClassNameForDebug**：只能按 #18548/#115099/#115100 找。
9. **无 ObjectReference 出边**（前向闭包=自身 1 个）：Scene 不是对象边；别把它接进对象图/当引用图叶子。
10. **不是单位模块**：无 ControllerName、无 Modules/InitStage；T-34 前向闭包 295 ∩ 本类 = 0；/unit 找不到它；deep_clone 不复制它。
11. **47 个来源都是 5 个消费者类的 GFxInstanceDirectRenderHandler 字段**（同一 C++ 中间基类继承而来，NDF 在各子类扁平声明）。字段 pid 因类而异（InfoPanel 307 / Path 291 / PathZonePortee 257 / DebugLabel 1432 / Texte 1679）；不要只认一个 pid。
12. **静态只证到字段注册、47 条入边、类工厂/构造器/RTTI**：没追到谁读 handler 的 Scene，也没证它控制渲染 pass/可见性；别写成已验证效果。
13. **不是 TViewVariantDescriptor / TDepictionDescriptor / TDebugLabelDescriptor / TGfxDescriptorDebugLabel**；没有网格、LOD、材质、字体、颜色字段。
14. **top=True 对 clone/新对象的要求未测**；本档所有 tests 都 not_run。
15. **Scene 缺失/为 0/写无效 TRAN** 可能崩或回退（未测，T-GFXIDRH-07）；改前备份 `everything.ndfbin`。

## 6. 实验规格（tests，全部 not_run，交 lead 统一通道）

| id | 实验 | 判读 |
|---|---|---|
| **T-GFXIDRH-01** | 换 handler 身份、Scene 不变：#18548→#115099（同 M3D、零入边）。clone #113479→g_d，g_d.GFxInstanceDirectRenderHandler=@#115099；#115029.GfxTextAdjustedArtilleryShot=@g_d；触发 AdjustedArtilleryShot（对照 g_d 指回 #18548）。 | 照常显示→handler 身份/注册无关，Scene 值足够；不显示/报错→#18548 的对象身份或某种注册绑定必须。 |
| **T-GFXIDRH-02** | Scene 语义：clone #18548→g_h，g_h.Scene=TRAN[192] Fx_Deplacement_Boat_Front；clone #113479→g_d，g_d.GFxInstanceDirectRenderHandler=@g_h；GfxTextAdjustedArtilleryShot=@g_d；触发。另做 g_d→现成 #115100（同 192）的互证；对照 g_h.Scene=TRAN[1]。 | 仅 M3D 正常、192 消失/异常→Scene 决定场景；192 仍显示→Scene 是另一种层/阶段或死字段；M3D 也失败→实验接线/clone 问题。 |
| **T-GFXIDRH-03** | 跨 5 类的消费者各取一个（InfoPanel #113510 或 #18545、Path #18542、PathZonePortee #18539、DebugLabel #113479、Texte #115038），各自 clone 后把 handler 改指 #115100/g_h（Scene=192），接回原上游触发/观察。 | 五族对换 Scene 反应一致→共享渲染路径参数；某族无变化→另有来源；一换就崩→共享深度/初始化差异。 |
| **T-GFXIDRH-04** | 新/克隆 handler 接受度：clone #115099→g_h2（或新建）只写 Scene=TRAN[1] M3D；clone #113479→g_d，GFxInstanceDirectRenderHandler=@g_h2；GfxTextAdjustedArtilleryShot=@g_d 触发；另做 clone #18548→g_h3 的对照。 | 能显示→NDF 克隆/新顶层对象可用、top/注册非门槛；不显示→需 TOPO/注册表或按实例 id 认。 |
| **T-GFXIDRH-05** | 严格 schema：在 clone 的 handler 上写 Scene 以外字段（Layer/VisibilityRange/ViewVariantDescriptor/Handler/SceneName/Model…），并尝试省略/清空 Scene（离线先验）。 | 预期多余字段被拒（只声明 Scene，pid 314）；清空/省略 Scene 的接受度与效果留 T-GFXIDRH-07。 |
| **T-GFXIDRH-06** | 共享面确认（风险最高，最后）：备份后原地改 #18548.Scene 由 M3D→Fx_Deplacement_Boat_Front（或无效值），进入有五族标签/路径的场景逐族观察 47 个消费者；还原复测。 | 五族同时受影响→证实 #18548 是 47 入边共享全局 Scene；只部分受影响→读取有条件；全无变化→Scene 可能死字段或另有来源。只在统一通道做。 |
| **T-GFXIDRH-07** | 缺字段/无效指针风险（实验版单独备份）：#18548.Scene 删除或写不存在 TRAN；某消费者 GFxInstanceDirectRenderHandler 删除/置空；用 #115100（Scene=192）观察。 | 缺失/非法可能 0→不注册/不渲染/崩；用于确认必填性与默认值。只在统一通道做。 |

> 上游消费者类自己的实验（TGfxDescriptor* / TGfxDescriptorDebugLabel 等）见各自深档（T-GFXDDL-01..07、T-ETIQ3D-06 等），很多都以本类 handler 的替换为对象；本档的 T-GFXIDRH 是**针对 handler 实例本身**的增量。

## 7. 未知项（open questions）

1. **Scene 的语义**：是 GFx/Scaleform 的 scene 名、渲染 pass、层，还是通往场景管理器的 token？M3D 与 WSD `$/M3D/Scene/...` 前缀一致；Fx_Deplacement_Boat_Front 却是 6 个 label-transform 的 Scene2D 值（全库 7 次）。#115100 为什么用这个 token 也未知（T-GFXIDRH-02/03）。
2. **运行时谁、何时读 handler 的 Scene？** 只确认字段注册 @0x14 和 47 条入边；没有在 TGfxInstanceDebugLabel 的构造/更新代码里找到读消费者 +0x2c 的指令（0x966B90 只读 +0x30；0x961FF0 只传描述符）。可能经属性/反射在注册时取、也可能部分未用；需要动态或更细静态追踪。
3. **IExecutor**：RTTI CHD 第 2 项；它的执行方法/调用点没解。不是 NDF 可配字段。
4. **top=True 的 clone/新对象**是否被引擎接受？NDF used-only 下新对象能否被引用/装载未知（T-GFXIDRH-04）。
5. **为什么有两个零入边实例** #115099（M3D）与 #115100（Fx_Deplacement_Boat_Front）？历史遗留、模板、编辑器占位还是为未实现内容预留？为什么 #115100 选择与标签 Scene2D 相同的 token？无数据可判。
6. **可接受的 TRAN 值**：目前实例只有 2 种（M3D / Fx_Deplacement_Boat_Front）；其它 token 是否通用未知，不要把 TRAN[3] DefaultWorld 等猜成 scene。
7. **对象布局**：ctor 分配 0x28、清零 +0x18/+0x1c/+0x24，返回 edi+8，两 vtable（0x1990d84/0x1990d90）——+0x14 相对哪个基址、返回 +8 的含义、运行期字段用途未解。
8. **47 个消费者共用 #18548 是设计还是遗留**？是否存在「每 scene 一个 handler」的注册机制（#115100 的 192 或许就是另一个 scene 的 handler）？未解。
9. **Scene 与 VisibilityRange/Layer 的关系**：是否同一渲染阶段体系？未解。
10. 只扫 `everything.ndfbin` 与 `WarGame3.exe.orig`；其它 ndfbin / 补丁版本 / 原始资源是否还有本类实例或引用未查。

## 8. 证据与来源

### 8.1 关键证据（详见 JSON `evidence` / `exe_evidence`）

- 只读重算 `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…D2C8`）：126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top；602,046 次属性使用 / 385,812 条 ObjectReference 边（含 List/MapList/Map 键）。**类索引 49；3 实例 #18548/#115099/#115100；1 属性 pid 314 `Scene`；3/3 填充；3/3 top；0/3 ClassNameForDebug。**
- 取值：2×`TRAN[1] M3D`（#18548,#115099）+ 1×`TRAN[192] Fx_Deplacement_Boat_Front`（#115100）。
- 入边：47 条全→#18548，来自 47 个对象：InfoPanel 25 + Path 13 + PathZonePortee 4 + DebugLabel 4 + Texte 1；全为字段 `GFxInstanceDirectRenderHandler`；#115099/#115100=0。出边 ObjectReference=0；前向闭包=1。反向闭包 #18548=110（47 来源 + 63 上游；类分布见 JSON）。
- 上一层：33 个父对象 / 50 条边（TGfxDescriptor 24 个对象、TBaseUniteConstantes #18529 7 条、TWorldConstantes #115029 4 条 GfxText* 等）。
- TRAN 用法：TRAN[1] 11 次（本类 2、MetaCircleDrawer 7、NewObjectiveManager 1、LabelManager 1）；TRAN[192] 7 次（本类 1、ModernWarfareLabelTransformation 4、FakePerspective 1、PixelConstant 1）。全库叫 Scene 的属性只本类。
- 可达性：T-34 #19914 闭包 295 ∩ 0；TWorldInterface #115030 闭包 18,365 含 #18548；project.json 0 命中。
- EXE：类名串 0x19922a0；工厂 0x969f20（name 0x19922a0 / ctor 0x96d710 / size 0x28 / base TBaseClass [0x2011cd4] / class desc [0x202d460]）；ctor 0x96d710（两个 vtable 0x1990d84/0x1990d90；清零 +0x14/+0x18/+0x1c/+0x24）；字段注册 0x96f9e0 `Scene` @0x14（0x6a7990 构造器，name 串 0x193fcec）；WithGFx 中间基类字段 @0x2c 注册 0x970c60。
- RTTI：`TGFxInstanceDirectRenderHandler → IExecutor → TBaseClass → …`（CHD 0x1b83b3c；re_rtti L5758）；5 个消费者的层级都经 `TGfxDescriptorWithGFxInstanceDirectRenderHandler`；L5748–5751/L5820 pointer traits，L5768/L5802 RegistrationHelper。
- 旁证：zh_labels.json L1564「特效直接处理器」；component_audit count 3 / sample_ids [18548,115099,115100] / prop 1 / missing ['Scene']；旧浅层文档 grep 0；社区 md 0 命中。

### 8.2 来源

- `docs/modules/DEEP_PLAN.md` §2（深档字段规格）、§3（子 Agent 只读规则）
- `data/reports/schema_reference.json` L4734–4752（objects=3、1 prop、used=total=3、fill=1.0）；`data/schema/unit_schema/class_schema_all.json` L4032–4043
- `docs/UNIT_SCHEMA.md` L449；`docs/NDF_DATA_GRAMMAR.md` L58–63/L80；`docs/UNIT_AUTHORING_GUIDE.md` L91/L452–453；`docs/UNIT_EDITOR.md` L57/L111/L116/L127
- [TGfxDescriptor.json](../../../data/modules/deep/TGfxDescriptor.json) / [TGfxDescriptor.md](TGfxDescriptor.md)（#18548 47 入边/5 类、25 个 TGfxDescriptor 实例）
- [TGfxDescriptorDebugLabel.json](../../../data/modules/deep/TGfxDescriptorDebugLabel.json) / [.md](TGfxDescriptorDebugLabel.md)（4 个 DebugLabel 消费者、T-GFXDDL-02）
- [TGfxDescriptorPath.md](TGfxDescriptorPath.md) L35/L157/L273–301（13 个 Path 消费者、RTTI 链、0x970c60）
- [TGfxDescriptorPathZonePortee.md](TGfxDescriptorPathZonePortee.md) L41/L133/L169（4 个消费者）
- [TGfxDescriptorInfoPanelEtiquette3D.md](TGfxDescriptorInfoPanelEtiquette3D.md) L167–170/L235–239（25 个消费者、#115099/#115100 未用、T-ETIQ3D-06）
- `archive/shelved/reverse_engineering/re_rtti.txt` L5748–5751、L5758、L5632、L5766–5768、L5802、L5820；`re_xrefs.pkl`
- `archive/shelved/projects/editor/zh_labels.json` L1564；`archive/shelved/bigmek_data/schema/component_audit.json`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（29 行，无本类）与全套 docs；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（未点名本类）
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`；只读 pefile+capstone；地址见 §3）
- web_search 2026-12-22：`TGFxInstanceDirectRenderHandler`、`GFxInstanceDirectRenderHandler Wargame Red Dragon`、`Fx_Deplacement_Boat_Front`、`TGfxInstanceDirectRender` —— 无本类字段级命中（只返回无关/通用页，未采信）
- 只读脚本 `%TEMP%\gfxhandler_*.py`；未启动游戏、未改 NDF、只写本档与同名 JSON
