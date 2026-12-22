# TStrategicMapZoneManagerDescriptor_MW · 战略地图区域管理器描述符·MW

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-stratmapzone` · 状态 **needs_test** · 置信度 **推测**
> 机器可读版：[`data/modules/deep/TStrategicMapZoneManagerDescriptor_MW.json`](../../../data/modules/deep/TStrategicMapZoneManagerDescriptor_MW.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375` · batch43
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / SHA-256 `6B829A65…9DC2C8` / 126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（只读）+ VFS 全量（12,093 个 ndfbin）。**未启动游戏、未改 NDF；tests 全部 not_run。**

## 0. 一句话与速查表

**`TStrategicMapZoneManagerDescriptor_MW` 是 Wargame 动态战役（Army General；内部 CampDyn / Modern Warfare）战略地图区域系统的第 4 套 ZoneManager 描述符**：全库只有 1 个实例 **#115089**（class idx 313），4 个字段 = 私有 `TAreaEffect` #115090（默认区域填充材质 `Material_DynamicCampaign_Area_Fill`）+ 3 个场景代理 import（动态战役区域 / 增援箭头 / 移动命令三个 `...ManagerProxy`）。它没有 NDF 入边、不在 `/unit`；引擎在 `TGameplayServices` 的 `mode==2` 初始化分支经 TSingleton 全局 `[0x204bfb4]` 取它，`CreateManager` 出 `TStrategicMapZoneManager_MW`。

| 问题 | 结论 |
|---|---|
| 它是什么 | Modern Warfare / Campagne Dynamique 的**战略地图**区域管理器描述符（不是 #18574 指挥 / #18575 部署 / #115036 脚本区那三套战术对局 zone 管理器） |
| 实例 / 属性 | **1** 个实例 #115089 / **4** 个声明属性（prop id 1738–1741，4/4 填充）；class idx 313，offset 17,387,054，top=True；EXPR `$/GFX/Everything/StrategicMapZoneManagerDescriptor` |
| 谁引用它 | **NDF ObjectReference 入边 0**；运行期 `TGameplayServices`（[0x202cfa8]，mode==2）经 TSingleton `[0x204bfb4]` 调 CreateManager；不是 NDF 字段引用 |
| 它引用谁 | **1 条 ObjectReference**：AreaDefaultEffect → TAreaEffect **#115090**；**3 条 IMPR import**：区域 / 增援箭头 / 移动命令代理 → `scenerydatabaseproxies.ndfbin` #18 / #19 / #20 |
| 闭包 | 前向闭包 **2** 对象 {#115089, #115090}（2 类）；#115090 入度 1（只被本类）；反向闭包 1（自身）；与 #18574/#18575/#115036/#115030/#18571/#18628/#19914 闭包交集全 0 |
| 共享 | #115090 是**本类私有**（不是三套战术区共用的 #18580）；但 3 条 proxy import **路径**全局共享：271 个 mapia + `ui/logicmanagers.ndfbin` #4 + EXE 侧 `TStrategicTimeLogicIATo3DMessage` |
| 最大坑 | ① E-001：三个 Proxy 的 raw 292/293/294 与 #115090.MeshMaterial 的 raw 295 都是 IMPR，不是旧 `n.trans` 名（Zoom234 / MaterialText_Stroke / Fonts / GlobalFreeTypeGenerator）；② TSingleton 全局 `[0x204bfb4]` 由 ctor 写，clone+重指不可靠、要改就改 #115089；③ 无入边、`/unit` 不可达 |

## 1. 全量数据画像

### 1.1 类声明

- `TStrategicMapZoneManagerDescriptor_MW`：class index **313**，**1** 个实例 **#115089**，**4** 个声明属性（prop id **1738–1741**，连续；全部 used=1/total=1/fill=1.0）。
- `data/reports/schema_reference.json:26109–26165`：objects 1、4 个 prop；`data/schema/unit_schema/class_schema_all.json`：objects 1 / property_count 4；`docs/UNIT_SCHEMA.md:601`：1 实例 / 4 属性。
- 唯一对象 **无** `ClassNameForDebug`、**无** `_ShortDatabaseName`；**有** EXPR 名 `$/GFX/Everything/StrategicMapZoneManagerDescriptor`（不含 `_MW`）。
- 对象位置：offset **17,387,054**（解压后 NDF body 的起始），top=True；无第 5 个属性（严格 schema）。
- ⚠ `schema_reference.json` 的 `props` 数组按**字母序**（AreaDefaultEffect, AreaManagerProxy, MoveOrderManagerProxy, ReinforcementArrowManagerProxy），不是声明顺序；声明顺序以 `n.properties`（1738→1741）与 EXE offset 0x0C→0x28 为准。
- ⚠ 旧译名『映射管理器描述符现代战争』（[`archive/shelved/projects/editor/zh_labels.json`](../../../archive/shelved/projects/editor/zh_labels.json) 第 1757 行）是机翻；本档不采用。

### 1.2 4 个声明属性（按声明顺序）

| # | 属性（prop id） | 类型 | NDF 声明 | EXE offset | #115089 的值 / 目标（按 IMPR 解） | 一句话 |
|---:|---|---|---|---:|---|---|
| 1 | `AreaDefaultEffect` (1738) | ObjectReference | ObjectReference | 0x0C（TZoneManagerDescriptor 基类） | → TAreaEffect **#115090** {MeshMaterial = IMPR[295] `$/M3D/Shader/Material_DynamicCampaign_Area_Fill`} | 战略地图区域默认填充效果（私有） |
| 2 | `AreaManagerProxy` (1739) | TransTableReference（**实为 IMPR**） | TransTableReference | 0x10（基类） | raw 292 → **IMPR[292] `$/M3D/Scene/CampagneDynamiqueZoneManagerProxy`** → `scenerydatabaseproxies` #18 `TAreaManagerProxy` | 动态战役区域管理器代理 |
| 3 | `ReinforcementArrowManagerProxy` (1740) | TransTableReference（**IMPR**） | TransTableReference | 0x24 | raw 293 → **IMPR[293] `$/M3D/Scene/CampagneDynamiqueReinforcementArrowManagerProxy`** → #19 `TStrategicMapReinforcementArrowManagerProxy` | 增援箭头代理 |
| 4 | `MoveOrderManagerProxy` (1741) | TransTableReference（**IMPR**） | TransTableReference | 0x28 | raw 294 → **IMPR[294] `$/M3D/Scene/CampagneDynamiqueMoveOrderManagerProxy`** → #20 `TStrategicMapMoveOrderManagerProxy` | 移动命令代理 |

- 合计：**1 ObjectReference + 3 IMPR = 4**；0 个空值、0 个 List/Map/标量。
- 3 条 IMPR 的 raw 值在 `everything.ndfbin` 的 IMPR 表里各只被本对象 1 个字段使用；#115090 的 IMPR[295] 也只被它 1 个字段使用（见 §2.3）。
- 对象原始字节（起点 17387054）：`139 0 0 0`（class 313）+ `1738 → 0xBBBBBBBB → (115090, 11)` + `1739 → 09 00 00 00 AA AA AA AA 24 01 00 00` + `1740 → … 25 01 00 00` + `1741 → … 26 01 00 00` + END `AB AB AB AB`。

### 1.3 实例、导出与分布

- **全库唯一**：#115089（`everything.ndfbin`，class idx 313，offset 17387054，top=True，4 props）；无短名，EXPR 名 `$/GFX/Everything/StrategicMapZoneManagerDescriptor`。
- 全 VFS 扫 **12,093 个 ndfbin**（`core/game_data.py` 读 VFS + zlib 解压 + 字节搜索）：类名 `TStrategicMapZoneManagerDescriptor_MW` **只在 everything.ndfbin** 1 个文件出现；EXPR 名 `StrategicMapZoneManagerDescriptor` 也只在 everything → 全库唯一实例。
- **不在 `/unit`**：`data/editor/project.json` 0 命中（类名、115089、StrategicMapZoneManager 全 0）；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类；T-34-85M #19914 的 295 对象闭包 ∩ 本类闭包 = **0**。
- **不在任何 NDF 父对象下**：in-degree 0（全 126,019 对象、递归 List/MapList/Map 扫 ObjectReference）。它不挂在 `TWorldInterface #115030`（那下面只有 ScriptZoneManagerDescriptor→#115036），也不挂在 `TGamePhaseManagerDescriptor #18571` / `#18628`（那两棵是战术/战略阶段机）。
- `top=True` 但它是有用的：**引擎经 TSingleton 全局 `[0x204bfb4]` 使用**（见 §5）。

### 1.4 闭包、入边、共享（都是本轮全量重算）

- **入边**：`#115089` = **0**；`#115090` = **1**（只有 `#115089.AreaDefaultEffect`）。
- **前向闭包**（含自身、递归 ObjectReference/List/MapList/Map）：`{#115089, #115090}` = **2 对象 / 2 类**（`TStrategicMapZoneManagerDescriptor_MW`、`TAreaEffect`）。`#115090` 没有对象出边（它的 MeshMaterial 是 IMPR，不算对象边）。
- **反向闭包**：`{#115089}` = **1**（无入边）。
- **交集**：与 `#18574` 闭包(49)、`#18575`(48)、`#115036`(40)、`#115030`(18,364)、`#18571`(61)、`#18628`(4)、`#19914`(295) 均为 **0**。它不与指挥/部署/脚本三套共享任何对象——特别是**不共享 #18580**（那是三套共用的 `Material_AreaFill_Deploiement` TAreaEffect），本类有自己的 `#115090`。
- **共享的只是 3 条 import 路径**（不是对象边；详见 §4）：271 个 mapia 各 3 个 Proxy 字段 + `ui/logicmanagers.ndfbin` #4 的 3 个字段 + EXE 侧 `TStrategicTimeLogicIATo3DMessage` 的同 3 字段。
- **符号**：`TStrategicMapZoneManagerDescriptor_MW` 是 `TSingleton<TStrategicMapZoneManagerDescriptor_MW>`；运行期类 `TStrategicMapZoneManager_MW`（vtable 0x19cb8a4）继承 `TStrategicMapZoneManager`（vtable 0x19b41f4）。不要把它和 `TZoneManagerDescriptor`（C++ 基类，不在 375 类里）或 `TStrategicMapZoneManager_MW` 运行期 manager 混为一谈。

## 2. ⚠ E-001 校正：IMPR 路径全表与落地

### 2.1 本类 4 条 IMPR

`core/ndf.py` 把 `0x09 + 0xAAAAAAAA` 显示成 `TransTableReference` 并直接 `n.trans[raw]`；按 `DEEP_ERRATA E-001` 这是 **IMPR import 引用**。本轮统计：everything 的 **12,963 条** T_TRANSTABLE 属性**全部**是 `09 00 00 00 AA AA AA AA + slot` 的形态（0 条 plain）——所以本类（以及 everything 里所有此类字段）的 `TRAN[n]` 名字都不能用。

| 对象.字段 | raw slot | 旧 `n.trans[slot]`（**错**） | 正确 IMPR 路径 | 路径落地（EXPR 导出） |
|---|---:|---|---|---|
| `#115089.AreaManagerProxy` | 292 | `Zoom234` | `$/M3D/Scene/CampagneDynamiqueZoneManagerProxy` | `scenerydatabaseproxies.ndfbin` **#18** `TAreaManagerProxy` |
| `#115089.ReinforcementArrowManagerProxy` | 293 | `MaterialText_Stroke` | `$/M3D/Scene/CampagneDynamiqueReinforcementArrowManagerProxy` | `scenerydatabaseproxies.ndfbin` **#19** `TStrategicMapReinforcementArrowManagerProxy` |
| `#115089.MoveOrderManagerProxy` | 294 | `Fonts` | `$/M3D/Scene/CampagneDynamiqueMoveOrderManagerProxy` | `scenerydatabaseproxies.ndfbin` **#20** `TStrategicMapMoveOrderManagerProxy` |
| `#115090.MeshMaterial` | 295 | `GlobalFreeTypeGenerator` | `$/M3D/Shader/Material_DynamicCampaign_Area_Fill` | `shaders.ndfbin` **#159** `TMeshMaterial`（`MaterialType='Material_DynamicCampaign_Area_Fill'`；`MaterialPasses`→#153 `TShaderDescriptor`，短名 `Shader_DynamicCampaign_Area_Fill`） |

> 读法：`IMPR` 段是 ReferenceTree（每个节点 `token, slot, childCount` 三个 u32；slot!=0xFFFFFFFF 时把当前路径存进 `imp[slot]`；子节点偏移相对 node+12）。`everything.ndfbin` 有 328 个 IMPR slot。

### 2.2 路径落地核对（VFS）

- `pc\ndf\patchable\scenerydatabaseproxies.ndfbin`（682 B；7 类 / 23 对象 / 23 EXPR，全部 top）：EXPR 导出 **#18** `$/M3D/Scene/CampagneDynamiqueZoneManagerProxy`（类 `TAreaManagerProxy`）、**#19** `…ReinforcementArrowManagerProxy`、**#20** `…MoveOrderManagerProxy`。同文件还有 #15 `ScriptZoneManagerProxy`、#16 `CommandZoneManagerProxy`、#17 `DistrictZoneManagerProxy`（都 `TAreaManagerProxy`）；#21/#22 `TLevelBuildCadImporterProxy`。#18/#19/#20 都是 **0 字段 top 对象**（`TAreaManagerProxy` / `TStrategicMapReinforcementArrowManagerProxy` / `TStrategicMapMoveOrderManagerProxy` 在 NDF 里没有字段，是运行期对象的壳）。
- `pc\ndf\nonpatchable\system3d\shaders.ndfbin` **#159** `TMeshMaterial` 的 EXPR = `$/M3D/Shader/Material_DynamicCampaign_Area_Fill`；`MaterialType` 的 TableString = 同名；`MaterialPasses` → #153 `TShaderDescriptor`（`_ShortDatabaseName='Shader_DynamicCampaign_Area_Fill'`）。
- `pc\ndf\nonpatchable\system3d\scene.ndfbin` 里有 `$/M3D/Scene/...` 的 397 个 EXPR，但**没有**这 3 个 CampaignDynamique proxy 的 export——所以它们不是 scene.ndfbin 的对象，是在 `scenerydatabaseproxies.ndfbin` 里。本轮按 EXPR 全 VFS 匹配确认唯一。
- 反证：`$/M3D/Scene/ScriptZoneManagerProxy` / `CommandZoneManagerProxy` 等是另外的 TAreaManagerProxy（#15/#16），不是本类的字段值。

### 2.3 IMPR slot 使用计数（everything）

| slot | 路径 | 用它的字段数 | 字段 |
|---:|---|---:|---|
| 292 | $/M3D/Scene/CampagneDynamiqueZoneManagerProxy | **1** | #115089.AreaManagerProxy |
| 293 | $/M3D/Scene/CampagneDynamiqueReinforcementArrowManagerProxy | **1** | #115089.ReinforcementArrowManagerProxy |
| 294 | $/M3D/Scene/CampagneDynamiqueMoveOrderManagerProxy | **1** | #115089.MoveOrderManagerProxy |
| 295 | $/M3D/Shader/Material_DynamicCampaign_Area_Fill | **1** | #115090.MeshMaterial |

→ 只改 #115089 某字段的 raw slot，不会连带改 everything 里其它字段（每个 slot 只此一处）。同文件的 `IMPR[55] CommandZoneManagerProxy` 有 2 个使用者、`[59] AreaFillOpacity` 有 11 个使用者……但 292–295 都是干净的。

## 3. 字段逐项

### 3.1 `AreaDefaultEffect`（prop 1738，基类 0x0C，ObjectReference）

- 值：→ **TAreaEffect #115090**（class_id 11，offset 17387130，top=False，1 个属性 `MeshMaterial`=IMPR[295]）。
- 语义：战略地图区域的“默认覆盖效果”。通过 `#115090.MeshMaterial` → `$/M3D/Shader/Material_DynamicCampaign_Area_Fill` → `shaders.ndfbin #159 TMeshMaterial` → `MaterialPasses → #153 TShaderDescriptor`（`Shader_DynamicCampaign_Area_Fill`）看，它是**动态战役区域填充的材质**，不是 AoE、没有半径/伤害/时长。
- **#115090 是私有对象**：入边只有 #115089 一条（全库扫）；与 #18580（`Material_AreaFill_Deploiement`，被 #18574/#18575/#115036 三套共用、入边 3）不同。
- 消费者：在 `TStrategicMapZoneManager_MW` 的 CreateManager + 20 个 vtable 槽里**没有找到**读 `[desc+0x0c]` 的指令。命令/部署 manager 的同类字段在各自清理/显示代码里有读点（见 batch32/38 档的 `0xBC6A80` 等）；MW 的消费者可能在其它的战略层代码或动态流程里，未证。
- 改法：可直接改 #115090.MeshMaterial 的 raw slot（295→227 conflit / 56 部署填充 / 57 zonebloquee 等）；或 clone #115090 后改 MeshMaterial，再把 #115089.AreaDefaultEffect 指过去。写 Material 引用必须保留 IMPR 形态。

### 3.2 `AreaManagerProxy`（prop 1739，基类 0x10，IMPR）

- 值：IMPR[292] `$/M3D/Scene/CampagneDynamiqueZoneManagerProxy` → `scenerydatabaseproxies` #18 `TAreaManagerProxy`。
- C++：`refptr<TAreaManagerProxy>`；属性 trait = `TPropertyFastAndDumbReadWriteField<refptr<TAreaManagerProxy>>`（同 #115036 的 `AreaManagerProxy` 共用一个 helper 0x9a50f0）。
- 消费证据：`CreateManager` 的基类 ctor **0xb6cbf0** 通过 getter **0x5146f0**（就是 `mov eax,[ecx+0x10]; ret`）读 [desc+0x10]，作为参数传给 `TAreaManagerClient` ctor **0x953750**（0x70 字节），client 存 `manager+8`。client 方法以 `TAreaManagerProxy*` 使用它（同 #115036 档的 0x962070 等）。
- 改法：只能按 IMPR 改（保留 `0x09+0xAAAAAAAA`）。everything 里现成的同类 `TAreaManagerProxy` 槽：**55**（CommandZoneManagerProxy → #16）、**277**（ScriptZoneManagerProxy → #15）；**52** `WorldFloorForIAProxy` 不是 TAreaManagerProxy，别填。改后预期 TAreaManagerClient 绑到其它区域 proxy（可能不显示/崩溃，未测）。

### 3.3 `ReinforcementArrowManagerProxy`（prop 1740，自有 0x24，IMPR）

- 值：IMPR[293] `$/M3D/Scene/CampagneDynamiqueReinforcementArrowManagerProxy` → `scenerydatabaseproxies` #19 `TStrategicMapReinforcementArrowManagerProxy`。
- C++：`refptr<TStrategicMapReinforcementArrowManagerProxy>`；trait RTTI `TPropertyFastAndDumbReadWriteField<refptr<TStrategicMapReinforcementArrowManagerProxy>>`（0x1efead0）；字段注册 helper 0xd595c0。
- **有直接读取证据**：
  - `0xd70f20`（manager vtable 槽 16）开头：`mov eax,[ecx+0x2c]`（=descriptor）→ `mov edi,[eax+0x24]` → 非 0 时 `mov edi,[edi+0xc]`，之后对 edi+0x44 的对象做清理/置位。
  - `0xd70fd0`（槽 18）在 `0xd710a1`：`mov eax,[ecx+0x2c]; mov edi,[eax+0x24]`，非 0 时取 `[edi+0xc]` 并大量使用（读 `[edi+0x19]`、`[edi+0x20]` 等）。
  - 0xb727a0（槽 12）`cmp byte ptr [ebp+8],0` → 为 0（TGameplayServices 的 `push 0`）时 `call [eax+0x40]`（槽 16 0xd70f20）；非 0 时叫槽 15 0xd6ffd0。
- 场景侧：271 个 mapia 的 `TStrategicMapReinforcementArrowManager.Proxy` 也是同一路径；那个类在场景文件里有 8 个字段（ArrowColor、ArrowSize、FadeDuration、MeshMaterial、Scene、World、ViewVariantDescriptor、Proxy），样本值见 §4.2。**要调箭头外观先改场景对象，不是改 descriptor。**
- 改法/坑：everything 没有第二个同类型 proxy 出口；换成 292 等不同类的路径预期类型错误/崩溃（未测）。先做 T-MWZM-05 的读断点。

### 3.4 `MoveOrderManagerProxy`（prop 1741，自有 0x28，IMPR）

- 值：IMPR[294] `$/M3D/Scene/CampagneDynamiqueMoveOrderManagerProxy` → `scenerydatabaseproxies` #20 `TStrategicMapMoveOrderManagerProxy`。
- C++：`refptr<TStrategicMapMoveOrderManagerProxy>`；trait RTTI `TPropertyFastAndDumbReadWriteField<refptr<TStrategicMapMoveOrderManagerProxy>>`（0x1efea50）；字段注册 helper 0xd59540。
- **消费者未定位**：`CreateManager` 0xd65720 与 manager vtable 的 20 个槽里没有 `[desc+0x28]` 的读指令（逐函数 capstone 检查）。不排除其它代码/Lua/反射或 `TStrategicMapMoveOrderManager` 侧读它。别把“没找到”当“没用”。
- 场景侧：271 个 mapia 的 `TStrategicMapMoveOrderManager.Proxy` 是同一路径；那个类 14 个字段（ArrowColor、ArrowWidth、MinLength、ZFalloff、ZScale、ZBias、FadeDuration、AnimDuration、MeshMaterial、Scene、World、WorldFloor、ViewVariantDescriptor、Proxy）。样本值见 §4.2。
- 改法：见 §6；先做 T-MWZM-06。

## 4. 跨文件引用网（同路径的其它使用者）

### 4.1 三个 proxy + 材质的汇总

| 路径（IMPR） | everything 中的槽 | 落地 | 同样引用此路径的 NDF 文件 / 字段 |
|---|---:|---|---|
| CampaignDynamiqueZoneManagerProxy | 292 | `scenerydatabaseproxies` #18 `TAreaManagerProxy` | 271 mapia × `TAreaManager.Proxy`；`ui/logicmanagers` #4.`AreaManagerProxy`；EXE `TStrategicTimeLogicIATo3DMessage` |
| CampaignDynamiqueReinforcementArrowManagerProxy | 293 | #19 `TStrategicMapReinforcementArrowManagerProxy` | 271 mapia × `TStrategicMapReinforcementArrowManager.Proxy`；logicmanagers #4；同上 message |
| CampaignDynamiqueMoveOrderManagerProxy | 294 | #20 `TStrategicMapMoveOrderManagerProxy` | 271 mapia × `TStrategicMapMoveOrderManager.Proxy`；logicmanagers #4；同上 message |
| Material_DynamicCampaign_Area_Fill | 295（#115090） | `shaders.ndfbin` #159 `TMeshMaterial` | everything IMPR[295] 只有 #115090（1 次）；其它文件未统计入度（不是对象引用） |

- **271 个 mapia.ndfbin** = 265 `scenario\…\mapia.ndfbin` + 6 `scenarioalternative1\…\mapia.ndfbin`；**全部 271 个**逐文件解析，每个都各 1 条这三个字段（共 271×3 = 813 条字段引用）。
- **`pc\ndf\patchable\ui\logicmanagers.ndfbin`**（587 B，6 类 6 对象 4 EXPR）：#4 `TUIModernWarfareStrategicWorldLogicResources` 有 4 字段：`StartDateAsString`（TableString 0）、`AreaManagerProxy`（IMPR[0] → CampaignDynamiqueZoneManagerProxy）、`MoveOrderManagerProxy`（IMPR[1] → …MoveOrderManagerProxy）、`ReinforcementArrowManagerProxy`（IMPR[2] → …ReinforcementArrowManagerProxy）；#5 `TWargameStrategicLogicManagerHandler.WorldLogicResources` → #4；#5 的 EXPR 是 `$/UI/LogicManagers/StrategicLogicManagerHandler`。
- **EXE 侧 `TStrategicTimeLogicIATo3DMessage`**（0x135cf00 ctor，vtable 0x1a225e4，size 0x34）：字段注册 @0x135d1f0 注册 `StartDateAsString`(0x0c)、`AreaManagerProxy`(0x18)、`MoveOrderManagerProxy`(0x1c)、`ReinforcementArrowManagerProxy`(0x20)，trait 同型。ctor 从全局 `[0x202e924]` 相关字段拷贝并填 StartDateAsString。说明这三个代理是**战略层 IA→3D 同步**里的一束全局引用（不只是本 descriptor 的私有数据）。
- 全 VFS 字节搜索：三个 proxy 路径名出现在 **274 个文件** = everything(1) + 271 mapia + scenerydatabaseproxies(1) + ui/logicmanagers(1)。没有其它文件。

### 4.2 样本：`_2x2_port_wonsan\scenario\mapia.ndfbin`（46 对象，28 类，96 属性）

| 对象 | 关键字段（按本文件 IMPR 解） |
|---|---|
| `TAreaManager` #9（21 字段） | `Proxy`=IMPR[15] `$/M3D/Scene/CampagneDynamiqueZoneManagerProxy`；另有 WorldFloor、World、Camera、StreamedMeshKdTreeFileName、BorderMeshMaterial、AlphaBorder、AlphaFill、ViewVariantDescriptorBorder/Internal、ActivableState、LabelTransformPostTranslateForArea 等 |
| `TStrategicMapReinforcementArrowManager` #26（8 字段，top） | `ArrowColor`=(255,255,255,255)、`ArrowSize`=(16000.0, 6000.0)、`FadeDuration`=800.0、`MeshMaterial`=IMPR[18] `$/M3D/Shader/MeshMaterial_DynamicCampaign_Arrow_Reinforcement`、`Scene`=IMPR[6] `$/M3D/Scene/JustAfterShadingScene`、`World`=IMPR[3] `DefaultWorld`、`ViewVariantDescriptor`→#27、`Proxy`=IMPR[19] `…ReinforcementArrowManagerProxy` |
| `TStrategicMapMoveOrderManager` #28（14 字段，top） | `ArrowColor`=(214,214,214,255)、`ArrowWidth`=10000、`MinLength`=20000、`ZFalloff`=0.45、`ZScale`=20000、`ZBias`=200、`FadeDuration`=800、`AnimDuration`=400、`MeshMaterial`=IMPR[20] `…/MeshMaterial_DynamicCampaign_Arrow_Road`、`Scene`=IMPR[6]、`World`=IMPR[3]、`WorldFloor`=IMPR[0] `$/MapConstante/MapInstance/WorldFloor`、`ViewVariantDescriptor`→#29、`Proxy`=IMPR[21] `…MoveOrderManagerProxy` |
| `TWorldDistrictModernWarfare` #30（5 字段） | `AreaManagerProxy`=IMPR[13] `$/M3D/Scene/DistrictZoneManagerProxy`、`DefaultEffect`→TAreaEffect #31（MeshMaterial=IMPR[22] `$/M3D/Shader/Material_AreaFill_Deploiement`）、`GameDesignDatabase`→#4、`WorldFloor`=IMPR[0]、`GameDesignPointSubType`=1 |
| `TAreaEffect` #31（1 字段） | `MeshMaterial`=IMPR[22] `$/M3D/Shader/Material_AreaFill_Deploiement`（不是 DistrictZoneManagerProxy，也不是 #115090） |

> 上面 2 个 `MeshMaterial` 的路径是 `_2x2_port_wonsan` 的样本；不同地图可能有不同值，但 271 个 mapia 的 3 个 Proxy 字段计数已全量验证。

## 5. 运行期静态分析（`WarGame3.exe.orig` 只读反汇编）

> 二进制 `data/orig/WarGame3.exe.orig`（30,103,040 B，imagebase 0x400000，SHA-256 `FE70E785…82ECDE`）。以下全为静态；**未启动游戏、未动态验证**。

### 5.1 RTTI / COL / vtable

| 类 | RTTI name VA | COL（offset） | vtable | 槽数 |
|---|---:|---|---|---:|
| `TStrategicMapZoneManagerDescriptor_MW` | 0x1efd4dc | 0x1bcdf9c（0x00） | **0x19cc05c** | 11（→ CreateManager 槽 10 = 0xd65720） |
| `TSingleton<TStrategicMapZoneManagerDescriptor_MW>`（子对象 +0x14） | 0x1efd520 | 0x1bce05c（0x14） | 0x19cc08c | — |
| `TStrategicMapZoneManager_MW` | 0x1efd57c | 0x1bce084（0x00） | **0x19cb8a4** | **20**（槽 12–19 为新派生） |
| `TSingleton<TStrategicMapZoneManager_MW>`（子对象 +0x0c） | （同 0x1efd57c 的 COL） | 0x1bce0dc（0x0c） | 0x19cb8f8 | — |
| `TStrategicMapZoneManager`（基类） | 0x1ec34a8 | 0x1bae9e0（0x00） | 0x19b41f4 | 12 |
| `TStrategicMapZoneManager` TSingleton（+0x0c） | — | 0x1baeabc（0x0c） | 0x19b4248 | — |

- RTTI 行：`archive/shelved/reverse_engineering/re_rtti.txt` L7658–7660（TStrategicMapZoneManager / TSingleton）、L9063–9065（TStrategicMapZoneManagerDescriptor_MW / TSingleton / TStrategicMapZoneManager_MW）、L9033–9040、L9089–9090（三个 Proxy 的 trait）。
- 另外本轮识别出：`TModernWarfareStrategicZoneLogicIATo3D`（vtable 0x1a22604）、`TStrategicTimeLogicIATo3DMessage`（0x1a225e4）、`TStrategicToTacticalAndTacticalToStrategicMemoryForSaveLoad`（0x19cb758）。

### 5.2 类注册、构造、字段布局

- **类注册 0xd64e80**：`if [0x2050130]==0` → `0x529250` 分配 0xac → `0x54f140(base meta [0x204b814]=TZoneManagerDescriptor meta, ctor 0xd6a460, name 0x19cc090 'TStrategicMapZoneManagerDescriptor_MW', size 0x2c, flags 0)`；类 meta 存 `[0x2050130]`。
- **ctor 0xd6a460**：分配 0x2c → `call 0xbb04f0`（TZoneManagerDescriptor 基类 ctor，铺 0x0c/0x10 清零）→ 在 +0x14 建 TSingleton 子对象（先写 vtable 0x19cc054，`call 0x5179f0`，再写 0x19cc08c）→ 写 `[0x204bfb4]=this` → 写主 vtable 0x19cc05c → `[this+0x24]=[this+0x28]=0`。无其它默认值。
- **字段注册**：
  - 基类 `TZoneManagerDescriptor` @0xbb97f0–0xbb982a：0x0C `AreaDefaultEffect` helper 0xbaf080；0x10 `AreaManagerProxy` helper 0x9a50f0。
  - 本类 @0xd6ba70：`0x24 ReinforcementArrowManagerProxy` helper **0xd595c0**（push @0xd6ba7b）；`0x28 MoveOrderManagerProxy` helper **0xd59540**（push @0xd6ba94）。
  - 合计 4 字段覆盖 0x0C–0x28，size 0x2c 正好排满（0x14–0x23 是 16 字节 TSingleton 子对象）。
- **trait 类型（RTTI）**：0x1efea50 = `TPropertyFastAndDumbReadWriteField<refptr<TStrategicMapMoveOrderManagerProxy>>`；0x1efead0 = `TPropertyFastAndDumbReadWriteField<refptr<TStrategicMapReinforcementArrowManagerProxy>>`；(AreaManagerProxy 用 0x9a50f0，在 #115036 档里是同型 TAreaManagerProxy trait)。

### 5.3 `CreateManager` 0xd65720（descriptor vtable +0x28，槽 10）

```text
0xd65720(ecx = descriptor):
  esi = new(0x40)                          ; TStrategicMapZoneManager_MW
  call 0xb6cbf0(esi, 4, descriptor)         ; 基类 TStrategicMapZoneManager ctor
  [esi]     = 0x19cb8a4                     ; 派生主 vtable
  [esi+0xc] = 0x19cb8f8                     ; TSingleton 子对象 vtable
  [esi+0x2c]=0; [esi+0x30]=0; [esi+0x34]=0; [esi+0x3c]=0
  eax = new(0x30); call 0x135b960(eax)      ; TModernWarfareStrategicZoneLogicIATo3D
  [esi+0x3c] = eax
  [esi+0x2c] = descriptor
  return esi
```

**基类 ctor 0xb6cbf0**（也调用于 TStrategicMapZoneManager 基类）：

```text
0xb6cbf0(ecx=this, arg1=4, arg2=descriptor):
  call 0xbafdb0(4)                    ; IZoneManager ctor：type=4（指挥=2/部署=1/脚本=3/战略=4）
  setup TSingleton at +0xc (0x19b41ec→0x19b4248); [0x202e930] = this
  [this] = 0x19b41f4                  ; 基类 vtable（随后被派生覆盖）
  [this+0x1c] = descriptor            ; 基类保存的 descriptor
  [this+0x20] = [this+0x24] = 0
  tmp = 0x5146f0(descriptor)          ; getter: mov eax,[ecx+0x10]; ret → AreaManagerProxy
  client = new(0x70); call 0x953750(client, tmp)   ; TAreaManagerClient
  [this+8] = client
```

- 基类在 `+0x1c` 存 descriptor，派生在 `+0x2c` 又存一份；两处用途的差异未完全厘清（见 open_questions）。
- `TModernWarfareStrategicZoneLogicIATo3D`（0x135b960 ctor，vtable 0x1a22604，0x30 字节）；名字表明它是战略层 IA→3D 的 zone 逻辑桥。

### 5.4 调用时机：`TGameplayServices` 的 `mode==2` 分支（0xbe4b10）

`TGameplayServices`（全局 **`[0x202cfa8]`**；不是 NDF 类/对象）的 ctor 把参数写到 `[this+0x14]`（见 #115036 档的 0xaaf170 分析）。`0xbe4b10` 读它：

```text
0xbe4b10: eax = [0x202cfa8]; eax = [eax+0x14]
          cmp eax, 2 ; jne 0xbe4c8f
  ; mode == 2 分支（战略/动态战役）
  0xbe4b2f: call 0xb59830
  0xbe4b34: call 0xb754e0
  0xbe4b39: ecx=[0x204bfac]; if ecx: call 0xd0ed30
  0xbe4b48: call 0xc086e0
  0xbe4b4e: call 0xc13bb0
  0xbe4b53: call 0xd65690          ; new 0x14、vtable 0x19cb758 = TStrategicToTacticalAndTacticalToStrategicMemoryForSaveLoad，→ [0x204bf90]
  0xbe4b58: call 0xa8f020
  0xbe4b5d: ecx = [0x204bfb4]; eax = [ecx]; call [eax+0x28]   ; ← 本类 CreateManager 0xd65720
  0xbe4b68: ecx = [0x202e930]; push 0; eax=[ecx]; call [eax+0x30]  ; ← manager vtable 槽 12 = 0xb727a0
  0xbe4b75..: call 0xd651b0 / 0xb70a70 / 0xc55610 / 0xd4b830 / 0xd0cec0 / 0xc3c700 / 0x135cd50 / 0xd4b6c0 / 0xd4ff30 / 0xc88a40 … 0xd65280; ret
0xbe4c8f: cmp eax, 1 ; jne end
          call 0xbe4cb0            ; mode==1：TScriptZoneManagerDescriptor path
```

- 所以 **本类只在 `mode==2` 的 TGameplayServices 初始化分支被用**；`mode==1` 走 #115036 的脚本区 manager。
- `mode` 的枚举含义（Army General 动态战役？）没有符号名，需实测（T-MWZM-01）。
- 0xbe4b5d 的 `[0x204bfb4]` 是 descriptor ctor 0xd6a4ce 写的 TSingleton 全局；0xbe4b68 的 `[0x202e930]` 是基类 ctor 0xb6cc50 写的 manager 全局。

### 5.5 `TStrategicMapZoneManager_MW` vtable 0x19cb8a4（20 槽）与字段读点

| 槽 | 地址 | 备注 |
|---:|---|---|
| 0 | 0xd62300 | dtor（读 [esi+0x3c] 释 TModernWarfareStrategicZoneLogicIATo3D，清 +0x30 容器，调 0xb6d270 基类 dtor；`test [ebp+8],1` → `operator delete`） |
| 1 | 0xbb60d0 | 基类 IZoneManager 方法 |
| 2 | 0xb70e30 | 基类 |
| 3 | 0xb6f290 | 基类 |
| 4 | 0xd6cf50 | `jmp 0xb74da0`（基类方法） |
| 5 | 0xd6ce70 | 基类方法包装 |
| 6 | 0xd6cee0 | 基类方法包装 |
| 7 | 0xd6cf60 | 基类方法包装 |
| 8 | 0xd6cee0 | 同上 |
| 9 | 0xd6cfd0 | 基类方法包装 |
| 10 | 0xd6cee0 | 同上 |
| 11 | 0x4dc620 | `ret`（空） |
| **12** | **0xb727a0** | 新派生主入口：`cmp byte [ebp+8],0` → 非 0 调槽 15（0xd6ffd0），为 0 调槽 16（0xd70f20）；之后做 client/全局更新；TGameplayServices 0xbe4b68 用 `push 0` 调它 |
| 13 | 0xd69960 | `lea ecx,[esi+0x30]; call 0x608610; jmp 0xb72eb0` |
| 14 | 0xb73f60 | 遍历 [ecx+0x20]/[+0x24] 列表，逐项虚调 [item.vtbl+0x38] |
| **15** | **0xd6ffd0** | 大函数：使用 manager+0x3c 的 TModernWarfareStrategicZoneLogicIATo3D、manager+0x30/+0x34 容器等 |
| **16** | **0xd70f20** | 读 descriptor+0x24（ReinforcementArrowManagerProxy） → 见下 |
| 17 | 0xd70a30 | 入参事件处理（cmp eax,0xe…），new 0x1b0 调 0xd5ed00，并把 manager+0x2c（descriptor）作为参数之一；事件/系统 |
| **18** | **0xd70fd0** | 读 descriptor+0x24（ReinforcementArrowManagerProxy） → 见下 |
| 19 | 0xd70ca0 | 遍历 manager+0x30/+0x34 容器，操作 [0x20502bc]+0x44 等 |

**直接读 +0x24 的两条指令序列**（capstone 对齐反汇编）：

```text
0xd70f20: ... 0xd70f45 mov eax, dword ptr [ecx + 0x2c]   ; manager+0x2c = descriptor
           0xd70f48 mov edi, dword ptr [eax + 0x24]       ; descriptor+0x24 = ReinforcementArrowManagerProxy
           0xd70f4b test edi, edi ; je 0xd70f54
           0xd70f4f mov edi, dword ptr [edi + 0xc]       ; 把 proxy+0xc 当对象用
0xd70fd0: ... 0xd710a1 mov eax, dword ptr [ecx + 0x2c]
           0xd710a4 mov edi, dword ptr [eax + 0x24]
           0xd710b2 ...; 0xd710e4 读 [edi+0x28](float); 0xd710e1 用 [edi+0x19] 等
```

- manager 的 vtable 方法里 **没有** 找到 `[desc+0x0c]`（AreaDefaultEffect）或 `[desc+0x28]`（MoveOrderManagerProxy）的读取指令：逐函数检查了 0xd65720 与 20 个槽（含调用深度的 0xd6ffd0 等）。这**不是**“无消费者”的证明；只是本轮静态搜索的范围。
- 基类 ctor 读 +0x10 用的是 getter 0x5146f0（`mov eax,[ecx+0x10]; ret`），不是直接从 manager 方法里读。

### 5.6 同源结构与辅助对象

- **`TModernWarfareStrategicZoneLogicIATo3D`**（0x30 字节，ctor 0x135b960，vtable 0x1a22604，vtable 名在 RTTI `.?AVTModernWarfareStrategicZoneLogicIATo3D@Eugen@@`）：在 CreateManager 末尾 `new 0x30` 后挂到 manager+0x3c。名字/用法表明它把战略层 IA 的 zone 逻辑同步到 3D（具体谁调用它未完全追）。
- **`TStrategicTimeLogicIATo3DMessage`**（size 0x34，ctor 0x135cf00，vtable 0x1a225e4；字段注册 @0x135d1f0）：字段 `StartDateAsString`(0x0c)、`AreaManagerProxy`(0x18)、`MoveOrderManagerProxy`(0x1c)、`ReinforcementArrowManagerProxy`(0x20)，三个 trait 与 descriptor 的 field 完全同型。ctor 里从 `[0x202e924]` 相关字段拷贝；它说明三代理是战略层 IA↔3D 同步消息的一部分。
- **`TStrategicToTacticalAndTacticalToStrategicMemoryForSaveLoad`**（vtable 0x19cb758，0x14 字节，单例 `[0x204bf90]`）：TGameplayServices mode==2 分支在 CreateManager 之前 `call 0xd65690` 建它（存档/读档的战术↔战略内存），进一步佐证该分支是战略层（动态战役）路径。
- **UI 侧**：`TUIModernWarfareStrategicWorldLogicResources`（logicmanagers #4）持同一组 3 个代理 + StartDateAsString；由 `TWargameStrategicLogicManagerHandler`（#5）.WorldLogicResources 指向；EXPR `$/UI/LogicManagers/StrategicLogicManagerHandler`。它在 UI 里保留了一份同路径引用——是否与 descriptor 同时生效未测。

## 6. 怎么用 / 怎么改

1. **入口**：本类不在 `/unit`。`python core\ndf_explore.py class-objs TStrategicMapZoneManagerDescriptor_MW` → 唯一 #115089；`python core\ndf_explore.py object 115089 --depth 2` 可看对象（工具会显示旧的 `TRAN[...]` 名，**不要信**，用本档 §2 的 IMPR 路径）。也可以按 EXPR 名 `$/GFX/Everything/StrategicMapZoneManagerDescriptor` 搜。
2. **改本对象**：先备份 `data/ndf/everything.ndfbin`。因为它 0 入边，没有可重指的父字段：直接改 #115089（或它的私有子对象 #115090）。不建议 clone+重指——ctor 把 `[0x204bfb4]` 写成 this，多实例时单例归属由构造顺序决定（T-MWZM-08）。
3. **改默认填充**（最小影响面）：
   - 直接改 `#115090.MeshMaterial` 的 raw slot 295 → 现有 IMPR 槽（227 conflit / 56 部署填充 / 57 zonebloquee / 7–28 的 22 个行动材质）。#115090 只被 #115089 引用，独立。
   - 或 clone #115090 后改它的 MeshMaterial，再把 `#115089.AreaDefaultEffect` 指到 clone。
   - 保持 `0x09+0xAAAAAAAA` 结构，不能写 `tran:` 名字。
4. **改代理**（高影响，先备份）：
   - 3 个字段都是 IMPR，改 raw slot / IMPR 路径，不写字符串。
   - `AreaManagerProxy` 可用 55（CommandZoneManagerProxy）或 277（ScriptZoneManagerProxy）试改绑；别用 52。
   - `ReinforcementArrowManagerProxy` / `MoveOrderManagerProxy` 没有第二个同型 proxy 出口；外观参数在场景 mapia 的 `TStrategicMapReinforcementArrowManager` / `TStrategicMapMoveOrderManager` 里（见 §4.2），不要先硬改本类。
   - 改 `scenerydatabaseproxies` 的导出名或 #18–#20 会同时影响 271 个 mapia 与 UI，别在单点 A/B 里做。
5. **先测再改**：所有字段都是静态推断；先做 §8 的读断点实验，确认 `AreaDefaultEffect` 与 `MoveOrderManagerProxy` 的真正消费者。
6. **共享面**：3 条 proxy 路径是全局共享；如果只改 #115089 的 slot（在 everything 里各只用 1 次），不会连带改 mapia/UI 的字段。若改的是路径导出的对象本身 / EXPR 名，则会影响全部引用者。
7. **验证**：只能去 Army General 动态战役里看战略地图（区域填充 / 增援箭头 / 移动箭头）；标准遭遇战不会创建它。本轮未启动游戏、未改 NDF。

## 7. 坑（优先看）

1. **E-001 是全类第一坑**：三个 Proxy 的 raw 292/293/294 不是 `Zoom234` / `MaterialText_Stroke` / `Fonts`；#115090.MeshMaterial 的 raw 295 不是 `GlobalFreeTypeGenerator`。整个 everything 的 12,963 条 T_TRANSTABLE 全是 IMPR；不可用 `n.trans[]` 读名字/定材质。
2. **不在对象图里**：0 NDF 入边，不在 TWorldInterface / TGamePhaseManager / TStrategicActionConstants；`top=True` 不代表没用。引擎用 TSingleton 全局 `[0x204bfb4]`。
3. **TSingleton**：ctor 0xd6a460 写 `[0x204bfb4]=this`；clone 出第二个实例会按构造顺序抢单例，且 NDF 没有父字段可重指。改就改 #115089 本身。
4. **共享混淆**：#115090 是私有（入边 1），不是三套战术区共享的 #18580。若把 #115089.AreaDefaultEffect 指到 #18580 再改 #18580，会改到 #18574/#18575/#115036。
5. **路径全局共享**：3 条路径在 271 个 mapia × 3 字段 + ui/logicmanagers #4 + EXE message 中复用。单点 A/B 只改 #115089 的 slot（292–294 各 1 次使用），别改导出/对象。
6. **AreaManagerProxy 必须是 TAreaManagerProxy**：55/277 是同类；52 `WorldFloorForIAProxy` 不是，别填。三个 proxy trait 类型各不相同，不能互换。
7. **+0x0c / +0x28 无静态读点**：已定位的是 +0x10（CreateManager）与 +0x24（槽 16/18）；AreaDefaultEffect 与 MoveOrderManagerProxy 的消费者未知。不要把它们当“无效字段”，也不要盲目改。
8. **只有 4 个字段**：没有 AreaBlockedZoneEffect、空中/海上/敌方 corridor、Size、Offset、label；别按指挥/部署兄弟（20/19 字段）往本类加第 5 字段。
9. **要调箭头外观去 mapia**：`TStrategicMapReinforcementArrowManager`（8 字段）/ `TStrategicMapMoveOrderManager`（14 字段）才有颜色、尺寸、FadeDuration、MeshMaterial 等。
10. **旧 TAreaEffect 深档需要勘误**：MeshMaterial 的旧 TRAN 读法（#115090=GlobalFreeTypeGenerator 等）都不对；按 IMPR 重读后 #24–#45 的顺序与 `*_Effect_*` 语义一致，旧档“按声明顺序机械填充、名实错位”的结论应撤销（详见 JSON `corrections_to_prior_dossiers`）。
11. **场景的 district 代理不是本类代理**：mapia 的 `TWorldDistrictModernWarfare.AreaManagerProxy`=IMPR[13] DistrictZoneManagerProxy；DefaultEffect 的 MeshMaterial=Material_AreaFill_Deploiement（IMPR[22]）。不要与 CampaignDynamique / #115090 互套。
12. **旧中文名**“映射管理器描述符现代战争”是机翻；EXPR 名 `StrategicMapZoneManagerDescriptor` 没有 `_MW` 后缀，类名才有。
13. **271 不是 265**：mapia 共 271 = 265 scenario + 6 scenarioalternative1；只看 scenario 会漏 6 个。
14. **未实机**：`status=needs_test`，8 个 tests 全是 not_run；静态地址不等于已验证行为。

## 8. 实验规格（全部 not_run）

| id | 状态 | 实验 | 预期 / 判据 |
|---|---|---|---|
| T-MWZM-01 | not_run | 断 0xbe4b10 / 0xd65720 / 0xb727a0 / 0xd6a460，分别进 Army General 动态战役、标准遭遇战、教程；记 `[0x202cfa8]+0x14`、命中与次数 | 静态预期只有 mode==2 分支 0xbe4b5d 经 `[0x204bfb4]` 调 CreateManager，再 0xbe4b68 调 manager 槽 12 0xb727a0；mode==1 走 0xbe4cb0 脚本区。确认 mode 枚举/是否只调一次 |
| T-MWZM-02 | not_run | 动态战役加载后取 `descriptor=[0x204bfb4]`；对 +0x0c/+0x10/+0x24/+0x28 设硬件读断点，正常过回合记录读指令与调用栈 | +0x10 命中 CreateManager 的 getter 0x5146f0；+0x24 命中 0xd70f20/0xd70fd0；+0x0c/+0x28 待观察（若 0 次 → 再区分死字段/Lua/反射） |
| T-MWZM-03 | not_run | clone #115090 → g_eff；改 g_eff.MeshMaterial slot 295→227（conflit，仍是 IMPR）；#115089.AreaDefaultEffect=@g_eff；进战略地图对比区域填充；再试 56/57、7–28 | 看默认区域填充材质是否随 #115090 变化；若不变先验 mode 与显示路径；不要改 #18580 |
| T-MWZM-04 | not_run | 备份后 #115089.AreaManagerProxy slot 292→277（ScriptZoneManagerProxy）→ 看区域叠层是否改绑/崩溃；再试 55（CommandZoneManagerProxy） | 静态预期 CreateManager 的 getter 读 +0x10，换代理=换 TAreaManagerClient 绑定的 TAreaManagerProxy；记录崩溃/消失/影响范围 |
| T-MWZM-05 | not_run | 战略地图触发增援箭头；断 0xd70f20/0xd70fd0，看 [desc+0x24]/[proxy+0xc]；再反证：293→292（类型错）或坏值 | 正常应指向 #19 的运行期对象；[proxy+0xc] 被当对象指针用；类型错可能崩；顺便识别 proxy+0xc 的真实类 |
| T-MWZM-06 | not_run | 在战略地图下移动命令时，对 #115089+0x28 设硬件读断点并记调用栈；再试 294→292/277 | 当前静态未找到 +0x28 读点；本实验找真正消费者（可能在 TStrategicMapMoveOrderManager 或上层逻辑） |
| T-MWZM-07 | not_run | 只改 #115090.MeshMaterial（295→227），加载 3 张不同动态战役地图；同时检查 271 mapia 的 3 个 Proxy 与 logicmanagers #4 仍指同一组代理 | 单例 descriptor 应让所有地图一起变；没有 per-map 的 descriptor 字段 |
| T-MWZM-08 | not_run | 备份后复制 #115089 成第二个 `TStrategicMapZoneManagerDescriptor_MW` 实例（AreaDefaultEffect 不同）；进战役读 `[0x204bfb4]` 与 manager+0x2c | 静态预期两个 ctor 都写 `[0x204bfb4]=this`，最后构造者胜（不可控）；用来证实 clone+重指不可靠 |

## 9. 未决问题

1. `TGameplayServices` 的 ctor 参数 `mode==2` 到底是哪种模式（Army General 动态战役 / 标准对局 / 教程）？何时触发 0xbe4b10？是否每局重建 manager？mode==1 与 2 的枚举没有符号名。
2. `AreaDefaultEffect`（+0x0c）在本 manager 之外由谁读？是否只是遗留值/由其它战略层代码或 Lua 读取？
3. `MoveOrderManagerProxy`（+0x28）由谁读？是否由 `TStrategicMapMoveOrderManager` / proxy 自己 / `TStrategicTimeLogicIATo3DMessage` 或其它 IA→3D 逻辑消费？
4. `scenerydatabaseproxies` #18/#19/#20 是 0 字段 top 对象；运行期如何变成 C++ 类实例（谁注册、`[proxy+0xc]` 是什么）？
5. `TStrategicMapZoneManager_MW` 为什么继承 `TStrategicMapZoneManager`（vtable 0x19b41f4）而不是像 script 那样继承 IZoneManager？基类 `[manager+0x1c]` 与派生 `[manager+0x2c]` 两份 descriptor 指针的用途差异？
6. `TModernWarfareStrategicZoneLogicIATo3D`（manager+0x3c）在生命周期里做什么？是否间接读 AreaDefaultEffect / MoveOrderManagerProxy？
7. 271 个 mapia 的 `TAreaManager`/`TStrategicMapReinforcementArrowManager`/`TStrategicMapMoveOrderManager` 与本 descriptor 同时引用三个 proxy：运行时是同一对象吗？改 descriptor 侧是否真的改到地图正在用的代理？
8. `#115090.MeshMaterial = Material_DynamicCampaign_Area_Fill` 是“动态战役所有区域默认填充”还是有按 district/zone 的选择逻辑？TAreaEffect 只有 1 个字段，无法区分。
9. EXPR 名 `$/GFX/Everything/StrategicMapZoneManagerDescriptor` 无 `_MW` 后缀，类名却有 `_MW`：是否有旧的非 MW 同名路径残留/为何用这个名字？
10. 插入第 2 个 descriptor 时 `[0x204bfb4]` 与 `[0x202e930]` 的构造顺序谁保证？
11. `TStrategicTimeLogicIATo3DMessage` 从哪实例化、发给谁？是否与 descriptor 读取同源（`[0x202e924]`）？
12. 旧 `TAreaEffect` 深档的 26 个 MeshMaterial 是否应按 E-001 整体回改（本轮只写本类两个文件，未改其它）。
13. 旧档（TCommandement/TDeploiement/TScriptZoneManager/TAreaEffect…）里凡 `TRAN[...]` 读法是否由 lead 统一回改或标注 E-001？本档只更正与本类有关的。

## 10. 证据 / 来源

### 10.1 关键证据（简）

- **schema**：`data/reports/schema_reference.json:26109–26165` → objects=1；4 props 全 used=1/total=1/fill=1.0；samples 旧 `TRAN Zoom234` / `TRAN Fonts` / `TRAN MaterialText_Stroke`。`class_schema_all.json` → objects 1 / property_count 4；`UNIT_SCHEMA.md:601`（1 实例 / 4 属性）。
- **全量数据**：`core/ndf.py` 读 `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）：375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 30,362 strings / 16,219 TRAN。class idx **313**；唯一实例 **#115089**（offset 17387054，top=True，4 props，无 debug/short 名）；prop id **1738–1741**，全部填满。字节核对：1738 是 `BB BB BB BB` → (115090, class 11)；1739–1741 都是 `09 00 00 00 AA AA AA AA` + slot 292/293/294。
- **IMPR**：328 slots；292=`$/M3D/Scene/CampagneDynamiqueZoneManagerProxy`；293=`…ReinforcementArrowManagerProxy`；294=`…MoveOrderManagerProxy`；295=`$/M3D/Shader/Material_DynamicCampaign_Area_Fill`。旧 `n.trans[292..295]` = Zoom234 / MaterialText_Stroke / Fonts / GlobalFreeTypeGenerator（全错）。12,963/12,963 T_TRANSTABLE 全为 wrapped。
- **落点**：`scenerydatabaseproxies.ndfbin`（682 B；7 类 23 对象 23 EXPR）：#18 / #19 / #20 的 EXPR 正好是上述三个 scene 路径；`shaders.ndfbin` #159 `TMeshMaterial` 的 EXPR 是 `Material_DynamicCampaign_Area_Fill`（#153 `Shader_DynamicCampaign_Area_Fill`）。`scene.ndfbin` 没有这三个 export。
- **图**：in-degree(#115089)=0；out-degree OREF=1；前向闭包=2；#115090 入度=1；与 #18574(49)/#18575(48)/#115036(40)/#115030(18364)/#18571(61)/#18628(4)/#19914(295) 闭包交集全 **0**；EXPR = `$/GFX/Everything/StrategicMapZoneManagerDescriptor`。
- **全 VFS**：12,093 个 ndfbin；类名只在 everything 1 文件。三个 proxy 路径名在 274 文件 = everything 1 + mapia 271（265+6 全部各 3 字段）+ scenerydatabaseproxies 1 + logicmanagers 1。
- **UI**：`ui/logicmanagers.ndfbin` #4 `TUIModernWarfareStrategicWorldLogicResources` = StartDateAsString + 3 个同路径 proxy；#5 `TWargameStrategicLogicManagerHandler.WorldLogicResources`→#4；EXPR `$/UI/LogicManagers/StrategicLogicManagerHandler`。
- **EXE**：RTTI L7658–7660 / L9063–9065；vtable 0x19cc05c（descriptor 11 槽）/ 0x19cb8a4（manager 20 槽）/ 0x19b41f4（基类 12 槽）；类注册 0xd64e80；ctor 0xd6a460（`[0x204bfb4]=this`）；字段注册 0xbb97f0 + 0xd6ba70；CreateManager 0xd65720；基类 ctor 0xb6cbf0（type 4、`[0x202e930]`、AreaManagerProxy→TAreaManagerClient）；TGameplayServices mode==2 0xbe4b10 → 0xbe4b5d/0xbe4b68；manager 槽 16 0xd70f20 与槽 18 0xd70fd0 读 +0x24；`TModernWarfareStrategicZoneLogicIATo3D` 0x135b960；`TStrategicTimeLogicIATo3DMessage` 0x135cf00/0x135d1f0。
- **未测试**：未启动游戏、未改 NDF / EXE；tests 全部 not_run。

### 10.2 来源

- `docs/modules/DEEP_PLAN.md` §2–§3；`docs/modules/DEEP_ERRATA.md` §E-001 / §E-001c / §E-001d。
- `data/reports/schema_reference.json:26109–26165`；`data/schema/unit_schema/class_schema_all.json`；`docs/UNIT_SCHEMA.md:601`；`data/reports/schema_classes.json`。
- `docs/NDF_DATA_GRAMMAR.md:43,53,57–59`（旧 TransTableReference 读法以 E-001 为准）；`docs/modules/00-overview.md`、`03-visual.md`、`05-identity-logic.md`（无本类专节）。
- 深档：`data/modules/deep/TScriptZoneManagerDescriptor.json`/`.md`（batch42；E-001c 来源、§2/§4.1 旁注 #115089）、`TCommandementZoneManagerDescriptor.*`（batch32）、`TDeploiementZoneManagerDescriptor.*`（batch38）、`TAreaEffect.*`、`TWargameStrategicGamePhaseDescriptor.*`（batch28）。
- 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）；本轮只读脚本 `%TEMP%\smz_*.py`（smz_scan1 / smz_impr_impl / smz_data1 / smz_vfs_scan3 / smz_mapia_tally / smz_alt_tally / smz_logicmgr / smz_proxyfiles / smz_matfill / smz_rtti / smz_vtname2 / smz_dis* 等）。
- VFS：`core/game_data.py` + `data/reports/vfs_index.json`（31,263 文件 / 12,093 ndfbin）→ `pc\ndf\patchable\scenerydatabaseproxies.ndfbin`（682 B；7 类 23 对象）、`pc\ndf\patchable\ui\logicmanagers.ndfbin`（587 B）、271 个 `mapia.ndfbin`、`pc\ndf\nonpatchable\system3d\shaders.ndfbin` #159/#153、`pc\ndf\nonpatchable\system3d\scene.ndfbin`。
- EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，imagebase 0x400000）；`archive/shelved/reverse_engineering/re_rtti.txt`；capstone 只读反汇编。
- 社区/网络：2026-12-22 `web_search` 查 `TStrategicMapZoneManagerDescriptor_MW`、`CampagneDynamiqueZoneManagerProxy`、`CampagneDynamiqueMoveOrderManagerProxy`、`Wargame Red Dragon Army General strategic map zones reinforcement arrows move order` 等，无类名/字段级命中（仅一般 Wargame 背景：[Wikipedia](https://en.wikipedia.org/wiki/Wargame:_Red_Dragon)）。`archive/research` 的 WGRD-Mod-Toolkit / rd_mod 文档无本类命中。
- 旧中文名：`archive/shelved/projects/editor/zh_labels.json:1757`（机翻）。
