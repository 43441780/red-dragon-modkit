# TNewObjectiveManager · 新目标管理器（任务目标通知标签的 IExecutor 队列管理器）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-newobjectivemgr` · 状态 **needs_test** · 置信度 **确定**（NDF 结构/取值/引用/全 VFS 导入 + EXE RTTI/构造器/字段注册/vtable/调用链为只读复算；**未启动游戏**，运行时状态机语义为静态反汇编推断）
> 机器可读版：[data/modules/deep/TNewObjectiveManager.json](../../../data/modules/deep/TNewObjectiveManager.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · 任务编号 `deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…C2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`，只读）+ 全 VFS 12,093 个 `.ndfbin`。
> **未启动游戏、未改 NDF/EXE。** 复核脚本均在 `%TEMP%`（只读）。

> **⚠️ E-001 纠错（最重要）**：本类唯一字段 `SceneForCallbacks` 的 raw 是 `09 00 00 00 AA AA AA AA 01 00 00 00` —— 这是 **`0x09 + 0xAAAAAAAA` 的 IMPR import 引用（slot 1）**，不是 `TRAN[1]`。旧工具/schema_reference 的 sample `TRAN M3D`、旧深档（TGfxDescriptorInfoPanelEtiquette3D、TGfxDescriptor、TGfxBuilder、TGFxInstanceDirectRenderHandler、TLabelManager、TMetaCircleDrawer 等）把 `n.trans[1]='M3D'` 当成语义，均按 `docs/modules/DEEP_ERRATA.md` E-001 废弃。**正确语义：`$/M3D/Scene/JustAfterShadingScene` → `scene.ndfbin` 的 `TScene3D #11`（`_ShortDatabaseName='JustAfterShadingScene'`）。** 全 `everything.ndfbin` 对象字段中 12,963 个 `T_TRANSTABLE` 值**全部**带 0x09 前缀，即 import；没有裸 TRAN 下标可作反例。

> **命名提醒**：本类 `TNewObjectiveManager` ≠ `TObjectiveManagerLifeTimeManager`（mapia 里的 ref 持有者）≠ `TFreeScreenSpaceForObjective` ≠ `TUIWargame2InGameObjectiveLabel`（运行时 2D 目标标签类）≠ `TObjectivesTracker` / `TObjectiveIA`（IA 脚本侧）。`ObjectiveManager` 是 `TGfxDescriptorInfoPanelEtiquette3D` 的字段（pid 1456）；`NewObjectiveManager` 是 `TObjectiveManagerLifeTimeManager` 的字段/导出路径名；`SceneForCallbacks` 才是本类字段。

## 0. 一句话

**TNewObjectiveManager 是任务目标通知 UI 的全局「新目标」队列/执行器管理器**：全库唯一 NDF 实例 `#113511`（top-level，无名字；导出路径 `$/GFX/Everything/NewObjectiveManager`）。C++ 里它继承 `TBaseClass` 并实现 `IExecutor`；加载时把 `+0xc` 的 IExecutor 子对象注册进 `SceneForCallbacks` 指向的场景（`$/M3D/Scene/JustAfterShadingScene`，scene.ndfbin `TScene3D #11`）的执行器容器；执行器回调 `0xE98FE0` 消费内部队列，把 **新目标 / 目标失败 / 目标成功**（`OBJ_NEW` / `OBJ_FAIL` / `OBJ_OK`）推给运行时目标标签。它不是单位模块，NDF 里只有 1 个 `SceneForCallbacks` 引用，被 **24 个 3D info-panel 描述符**与 **271 张地图的 `TObjectiveManagerLifeTimeManager.NewObjectiveManager`** 共用。

| 问题 | 结论 |
|---|---|
| 它是什么 | 任务目标通知标签的全局队列管理器（IExecutor，C++ 运行期对象；NDF 只提供场景引用） |
| 实例 / 属性 | **1** 个（#113511）/ **1** 个声明属性 `SceneForCallbacks`（pid 1457），1/1 填充 |
| 它引用谁 | ObjectReference **0 条**；唯一 import：slot 1 → `$/M3D/Scene/JustAfterShadingScene` → scene.ndfbin `TScene3D #11` |
| 谁引用它 | ① everything 内 24 条 OR 入边：24 个匿名 `TGfxDescriptorInfoPanelEtiquette3D.ObjectiveManager`（#113510… #113580）；② 271/271 张地图 `mapia.ndfbin` 的 `TObjectiveManagerLifeTimeManager #33.NewObjectiveManager` import `$/GFX/Everything/NewObjectiveManager`；③ EXE RTTI 的 `TProperty<refptr<TNewObjectiveManager>>` 字段类型 |
| 单位可达？ | **否**。T-34 #19914 前向闭包 295 对象，不含；非模块；`/unit` 不可见 |
| 改它影响谁 | 全地图目标通知（24 个 3D info panel + 271 张地图）；没有单位级隔离 |
| 本类可调参数 | **无**（没有颜色/文本/时长/队列字段；NDF 只有场景 import） |
| 最大坑 | E-001：`SceneForCallbacks` 是 import 不是 `TRAN[1] M3D`；共享全局；状态机/颜色硬编码在 EXE |

## 1. 全量数据画像
### 1.1 类声明与唯一属性
- `TNewObjectiveManager`：**CLAS 索引 250**（0-based）；相邻：249 `TGfxBuilder`、251 `TAreaColor`（252 `TGfxProperties`）。
- 全 VFS 12,093 个 `.ndfbin` 扫描：**只有 `everything.ndfbin` 含本类**；**1 个对象**。
- **1 个声明属性**（pid 1457；`PROP.class_id=250`）：`SceneForCallbacks`。`schema_reference.json`：objects=1；props 只有这一条，used=1 total=1 fill=1.0，type=`TransTableReference`，meaning=回调场景（auto-exact），samples=`["TRAN M3D"]`（E-001 旧误读）。
- 无 `ClassNameForDebug`、无 `_ShortDatabaseName`、无其它字段；无 `List`/`Map`/`Blob`；无 ObjectReference 出边。

| # | 属性 | prop id | NDF 显示类型 | EXE native offset | 填充 | 真实值 |
|---:|---|---:|---|---:|---:|---|
| 1 | `SceneForCallbacks` | 1457 | TransTableReference（实际是 Reference→IMPR） | 0x2c | 1/1 | raw `09 00 00 00 AA AA AA AA 01 00 00 00` → import slot 1 → `$/M3D/Scene/JustAfterShadingScene` |

### 1.2 唯一实例 #113511
| id | top | class(CLAS idx) | 名字 | 声明属性 | 填充 | 导出路径 | 位置 |
|---:|---|---|---|---:|---:|---|---|
| **#113511** | True | TNewObjectiveManager (250) | 无 | 1 | 1/1 | `$/GFX/Everything/NewObjectiveManager` | object offset `0x107a05e`；TOPO raw index **11066/30258**；按 top-id 排序 rank **23956** |

- id 邻居：`#113510` 是 `TGfxDescriptorInfoPanelEtiquette3D`（24 个 info panel 的首个），`#113512` 是 `TGfxBuilder`（第二组）；它插在 24 组 `(TGfxBuilder, TGfxDescriptor, InfoPanel)` 三连对象的首组之后，本身不属于任何一组。
- 原始属性值：`Value.type=0xAAAAAAAA`, `value=1`；字节位于 value.off=`0x107a06e`，前缀 `0x09 00 00 00`（E-001 import 包裹）。E-001 的解析：`IMPR[1] = $/M3D/Scene/JustAfterShadingScene`。
- 其 EXPR 导出：`everything.ndfbin` 的 `#113511 → $/GFX/Everything/NewObjectiveManager`；全 VFS **仅此一条**该路径导出。
- 注意：`TOPO` 原始数组 index 11066 与旧档使用的「top-id 排序 rank 23956」不同，旧档（如 TGfxBuilder.md）把后者写成 TOPO 位置；两数都有用，引用时请注明口径。

### 1.3 引用图（全量；含全 VFS import）
```text
[TNewObjectiveManager #113511]  (everything.ndfbin; top-level; export $/GFX/Everything/NewObjectiveManager)
    ├─ SceneForCallbacks --IMPR slot 1--> $/M3D/Scene/JustAfterShadingScene
    │                                         └─ scene.ndfbin TScene3D #11 (_ShortDatabaseName='JustAfterShadingScene')
    ├─ NDF ObjectReference 出边：0
    ├─ 入边（everything ObjectReference ×24）
    │     TGfxBuilder ×24 → TGfxDescriptor ×24 → TGfxDescriptorInfoPanelEtiquette3D.ObjectiveManager (pid 1456) → #113511
    │     （#113510,#113514,#113517,…,#113580；#18545 烟雾样式没有该字段）
    └─ 跨文件 import ×271（全部 mapia.ndfbin）
          TObjectiveManagerLifeTimeManager #33 (top-level, 1 prop) .NewObjectiveManager
            --IMPR slot 23--> $/GFX/Everything/NewObjectiveManager --> #113511
```
- **everything 内入边恰 24 条**：对 126,019 对象全部属性递归（ObjectReference/List/MapList/Map）扫描；全部来自 `TGfxDescriptorInfoPanelEtiquette3D.ObjectiveManager`（prop id 1456），来源 24 个对象：
`#113510, #113514, #113517, #113520, #113523, #113526, #113529, #113532, #113535, #113538, #113541, #113544, #113547, #113550, #113553, #113556, #113559, #113562, #113565, #113568, #113571, #113574, #113577, #113580`。
- **跨文件 import**：对全部 12,093 个 `.ndfbin` 解析 IMPR/EXPR；路径 `$/GFX/Everything/NewObjectiveManager` **只被 271 个 `mapia.ndfbin` 导入**（恰好是所有 271 个 mapia 文件；每个文件 1 个 `TObjectiveManagerLifeTimeManager`，id 恒为 `#33`，top-level，恰 1 个属性 `NewObjectiveManager`，raw `09 00 00 00 AA AA AA AA 17 00 00 00` → slot 23）。没有任何其它文件/字段 import 该路径。
- **前向闭包**（everything ObjectReference，含自身）= **1**（#113511 自己；0 条 OR 边）。
- **反向闭包**（能通过 ObjectReference 到达 #113511，everything）= **73** = 24 `TGfxBuilder` + 24 `TGfxDescriptor` + 24 `TGfxDescriptorInfoPanelEtiquette3D` + 1 `TNewObjectiveManager`。
- **不可达校验**：`Unit_T34_85M #19914` 前向闭包 295 对象，不含 #113511；`TWorldInterface #115030` 闭包 18,364 不含；`TGamePhaseManagerDescriptor #18571/#18628` 闭包 61/4 不含；`TCommandementZoneManagerDescriptor #18574` 49、`TDeploiementZoneManagerDescriptor #18575` 48 均不含。

### 1.4 共享面（改前必看）
| 共享对象/路径 | 共享给谁 | 入度/引用数 | 改它影响 |
|---|---|---:|---|
| **TNewObjectiveManager #113511** | 24 个匿名 info panel preset 的 `ObjectiveManager` + 271 张地图的 lifetime manager import | 24 OR + 271 import | 所有地图的目标通知（新目标/完成/失败/隐藏）都走这一个 manager |
| 导出路径 `$/GFX/Everything/NewObjectiveManager` | 271 个 mapia 的 `TObjectiveManagerLifeTimeManager.NewObjectiveManager` | 271 import | 改路径/删导出 → 271 张地图全部失联（预期加载报错/目标通知失效；未测） |
| 场景 import slot 1 (`$/M3D/Scene/JustAfterShadingScene`) | everything 里 11 个字段（9 个 SceneForCallbacks + 2 个 Scene） | 11 字段用；320 个 .ndfbin 导入此路径 | 改 slot 路径会影响所有引用该路径的文件/字段；不要为一个 manager 改它 |
| 24 个 info panel preset 的 `ObjectiveManager` 字段 | 各自 1 个 preset（互相不共享别的） | 每个 1 条；全指 #113511 | 单改某一个字段可做隔离试验；但 manager 本身共享 |

### 1.5 命名、历史译名与邻近类
- `deep_state` 标题：**新目标管理器**。本档标题加限定「任务目标通知标签的 IExecutor 队列管理器」。
- 英文/内部名：`TNewObjectiveManager`（Eugen 命名空间；RTTI `.?AVTNewObjectiveManager@Eugen@@`）；导出/字段名为 `NewObjectiveManager`；info panel 字段为 `ObjectiveManager`。
- **不是** `TObjectiveManagerLifeTimeManager`：RTTI 独立类（`@Eugen@@`，type_info 0x1F38158），存在于 271 个 `mapia.ndfbin`（每图 1 个 `#33`，1 属性，top-level），**不在 everything 的 375 类里**；它没有方法逻辑，只有一个 `refptr<TNewObjectiveManager>` 字段 `NewObjectiveManager`（+0xc）并 import 本类。它是「生命周期持有者」，不是目标管理器本体。
- **不是** `TUIWargame2InGameObjectiveLabel@Wargame@Eugen`：运行时 2D 目标标签类（RTTI 0x1F8A434；vtable 0x1A0FF90）；本类的 tick 会调用它的 OBJ_* 显示方法。它没有 NDF 实例/类（全 VFS 扫描 0）。
- **不是** `TGfxInstanceInfoPanelEtiquette3D`：运行时 3D info panel 标签实例类（RTTI 0x1E8EBCC；vtable 0x1990EF8）；从 descriptor+0x44 取本类，调用入队方法。
- **不是** `TGfxDescriptorInfoPanelEtiquette3D`（24 个调用方之一）；**不是** `TLabelManager #113595`（同为 IExecutor 的旧 3D 标签管理器，但它是另一类、另有 3 个字段；同用 `$/M3D/Scene/JustAfterShadingScene` import）；**不是** `TMetaCircleDrawer`（同用 SceneForCallbacks import 但字段/类不同）。
- RTTI 邻域还出现 `TFreeScreenSpaceForObjective` / `TSingleton<TFreeScreenSpaceForObjective>` / `TObjectivesTracker` / `TObjectiveIA`。这仅是 RTTI 名字邻接：本轮没有找到它们与本类的直接 ObjectReference/import/调用关系（列 open question）。
- 本类不是 `TObjectiveManager`（没这个类）、不是 `TNewObjective`（没这个 NDF 类）、不是 `TObjectiveManagerLifeTimeManager`（见上）。

## 2. `SceneForCallbacks` 字段专题（本类唯一属性）
### 2.1 取值、raw 编码与 import 解析
- 全类 1/1 取值：`Value.type=0xAAAAAAAA`, `Value.value=1`（旧工具把 `value` 当 TRAN 下标 → 打印 `n.trans[1]='M3D'`，schema_reference sample `TRAN M3D`）。
- 实际 raw 字节（对象 `0x107a05e`，value.off `0x107a06e`）：`09 00 00 00 aa aa aa aa 01 00 00 00`。按 E-001：`0x09` 后跟 `0xAAAAAAAA` 是 **ReferenceKind::IMPORT**；`slot=1`，用 IMPR ReferenceTree 展开 → `$/M3D/Scene/JustAfterShadingScene`。
- 全 VFS `EXPR` 导出：`scene.ndfbin` 的 `#11` 是唯一导出该路径的对象：`TScene3D`，`_ShortDatabaseName='JustAfterShadingScene'`，3 个属性，top=True；所在文件 `pc\ndf\nonpatchable\system3d\scene.ndfbin`（21,943 B）。该路径被 **320** 个 `.ndfbin` import（含 everything 的 11 个字段与 271 个 mapia 的 import）。
- slot 1 在 everything 的字段用法（共 11）：`SceneForCallbacks` 9 = `TMetaCircleDrawer`×7 + `TNewObjectiveManager`×1 + `TLabelManager`×1；`Scene` 2 = `TGFxInstanceDirectRenderHandler`×2。
- **全库口径**：everything 的 126,019 对象里，值为 `T_TRANSTABLE` 的字段共 **12,963** 条，全部是 `0x09` 包裹的 import；**0 条**裸 TRAN 下标。因此旧档任何「按 n.trans 名推断语义」的结论都可能错（E-001）。

| raw（hex） | 解释 | 解析后 | 指向对象 |
|---|---|---|---|
| `09 00 00 00 AA AA AA AA 01 00 00 00` | Reference wrapper + type 0xAAAAAAAA + slot 1 | `$/M3D/Scene/JustAfterShadingScene` | `scene.ndfbin` `TScene3D #11`（`_ShortDatabaseName='JustAfterShadingScene'`） |
| （对照，错误读法） | `n.trans[1]` | `'M3D'` | 无对象；只是 trans 字符串表 token，不是目标 |

### 2.2 在引擎里做什么
- **加载/注册**：native `+0x2c` 存的是加载后的场景对象指针。主 vtable[7] = `0xE98C10`：先 `call 0x55D190`（基类加载标志），再读 `[this+0x2c]`，`+0x38` 得执行器容器，`lea this+0xc`（IExecutor 子对象）为参数，`call 0x584ED0` 注册。
- **析构/注销**：`0xE929B0`（primary vtable[0]）：设回 vtable，销毁 `+0x14` 容器，然后 `mov ecx,[this+0x2c]; add ecx,0x38; push this+0xc; call 0x586790` 注销执行器；之后销毁容器内存。和 `TLabelManager`（旧标签管理器）的注册/注销调用是同一对 `0x584ED0` / `0x586790`。
- **执行器回调**：`this+0xc` 的 IExecutor 子对象 vtable（`0x19E0DD4`）只有 2 项：`[0]=0xE98FE0`（回调/消费队列）、`[1]=0xE8F450`（`sub ecx,0xc; jmp 0xE929B0` 的析构 thunk）。
- **语义**：`SceneForCallbacks` = “我把 IExecutor 注册到哪个场景的回调/执行器容器”。它不是渲染场景 token、不是数值、不是 ObjectReference。改它 = 改注册目标。

### 2.3 编辑器里怎么读写（真实限制）
- **读**：`n.data[v.off-8]` 为 `0x09` 时，用 IMPR 树（节点 token,slot,childCount；子偏移相对 node+12）解析 slot；不要用 `n.trans[value]`。本轮 reproduction 可参考 JSON `reproduction` / `exe_evidence`。
- **写**：现有编辑器对 `TransTableReference` 的 `tran:` 值按 E-001 是 display-only，**对 import 无效/不安全**；写回需要改 raw slot 或重写 IMPR 引用树并保持引用树结构。不要把它当普通 scalar 改。
- 在 `/unit`：本类不出现在任何单位页；只能从表编辑器/对象查看器按类或 id 打开。需要改的话应走 lead 的统一编辑通道并备份。
- **没有有效替代值可抄**：everything 中 slot 1 的 11 个字段全是同一个路径；想找“另一个场景值”只能自己选定并承担注册目标改变。scene.ndfbin 里只有一个导出的 `$/M3D/Scene/JustAfterShadingScene`（另有 `$/M3D/Scene/DefaultWorld` 等，未验证能否注册）。

## 3. 引擎里怎么起作用（EXE 静态证据）
### 3.1 类工厂、构造器、字段注册（VA；imagebase 0x400000）
- 类名串 `"TNewObjectiveManager"` @ **0x19E0E24**；唯一 xref `0xE96B23`（类描述符工厂）。
- 类描述符全局 **[0x2054864]**；工厂 `0xE96AC0`（不存在则建）；vtable[2] `0x964090` 为类描述符 getter（`mov eax,[0x2054864]; ret`）；工厂分配 `0xAC`（class descriptor），以 `ctor=0xE9E860`、`size=0x30` 建描述符；`[0x2011CD4]` 是 TBaseClass 描述符基。
- 实例构造器 **0xE9E860**（大小 `0x30` = 48 B）：`0x556F90` 分配；`0x54EC90` 基类构造；`0x5821E0` (IExecutor 子对象构造)；写 `[edi]=0x19E0DA8`、`[edi+0xc]=0x19E0DD4`；清零 `+0x18..+0x28`，在 `+0x18` 放入一块 8 字节的自引用头（供内部表遍历）；`[edi+0x2c]=0`。
- 字段注册 **0xEA1AF0**（唯一字段）：`push 0x2c / push 0 / push 0x196D01C（"SceneForCallbacks"）/ call 0x722AF0`，再 `0x5658A0` 注册进 `[0x2054864]`；只注册这 1 个字段。

| 对象布局 | 含义 | NDF 可见？ |
|---|---|---|
| `+0x00` | 主 vtable `0x19E0DA8` | 否 |
| `+0x0c` | IExecutor 子对象 vtable `0x19E0DD4`（IExecutor 是虚基，pdisp 0xc） | 否 |
| `+0x14` 起 | 内部队列/表容器（构造器清零 +0x18..+0x28，并在 +0x18 分配 8 字节头）；入队 helper 对 `this+0x14` 调用 `0xEAB040` | 否（运行时） |
| `+0x2c` | `SceneForCallbacks` 加载后的场景指针 | **是**（pid 1457） |
| 0x30 | 对象大小 | — |

### 3.2 RTTI 基链
- TD = `0x1F3812C`（`.?AVTNewObjectiveManager@Eugen@@`，名字在 +8）；COL primary `0x1BF10A0`；COL secondary（offset 0xc）`0x1BF1104`；CHD `0x1BF10B4`（numBaseClasses=8）。
- 基链（CHD 0x1BF10B4）：`TNewObjectiveManager → TBaseClass(RTTI::Eugen) → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor → IExecutor`（IExecutor：mdisp 0, pdisp 0xc）。与 `TLabelManager` 同型：NDF 可加载对象 + IExecutor。
- Primary vtable `0x19E0DA8`（10 项；其后紧跟 IExecutor 的 COL/副 vtable，不能把后续数据当方法）：`[0]=0xE929B0` 析构；`[1]=0x5690B0`；`[2]=0x964090` 类描述符 getter；`[3]=0x557690`；`[4]=0x55AB50`；`[5]=0x55AC80`；`[6]=0x530B30`；**`[7]=0xE98C10` 加载时注册场景执行器**；`[8]=0x55D5D0`；`[9]=0x563B90`。
- Secondary vtable `0x19E0DD4`：`[0]=0xE98FE0`（IExecutor 回调），`[1]=0xE8F450`（析构 thunk）。

### 3.3 IExecutor 回调 `0xE98FE0`：目标通知状态机（静态推断）
它检查 `[esi+0x1c]`（队列 count）非 0 后，通过内部表取 entry；entry 结构（由入队 helper `0xEAB040` 压入）含 `{label_ptr, state, arg, byte}`，tick 按 `state` 分派：

| state | tick 行为（VA） | 推断语义 | 证据 |
|---:|---|---|---|
| 0 | `call 0x11F2F50(label, arg, byte)`；置 state=5 | 新目标 `OBJ_NEW` | 0x11F2F50 用字符串 `0x1A100D4` = `"OBJ_NEW"`；调用链 |
| 1 | `call 0x11F3110(label)`；置 state=5 | 目标失败 `OBJ_FAIL` | 0x11F3110 用 `"OBJ_FAIL"`（0x1A100DC）；设色 `0xFF0000FF`、`0xFF000000` |
| 2 | `call 0x11F3060(label)`；置 state=5 | 目标完成 `OBJ_OK` | 0x11F3060 用 `"OBJ_OK"`（0x1A100E8）；设色 `0xFF00FF00` |
| 3 | 置 `[label+0xc8]=1`；从表移除 entry | 直接移除/隐藏 | 代码 0xE99019–0xE99058 |
| 4 | 置 `[label+0xc8]=1`；state=5 | 请求隐藏/结束 | 0xE990BE–0xE990C5 |
| 5 | 调 `0x11F27A0(label)`（活动检查）；返回 0 时移除，否则等待 | 等动画/生命周期结束再清理 | 0xE9905A–0xE9906D |

- 颜色常量是 EXE 立即数，不是 NDF 字段：`0xFF00FF00`（OBJ_OK）、`0xFF0000FF` 与 `0xFF000000`（OBJ_FAIL）。
- 表容器从 `this+0x14` 起（`add ecx,0x14`），`0xEAB040` 插入；`0xEAAFA0`（被 tick 尾部调用）用于清理。容器内部类型（hash/vector）未完全反推。

### 3.4 入队 API（本类被外部调用的 4 个入口）
四个都是把 entry 插入 `this+0x14` 的 helper 封装（都先给 label 指针 `inc [ptr+4]`，再 `0xEAB040`）：

| VA | 参数（stdcall/fastcall） | 写入 entry state | 推断语义 | 直接调用者（EXE） |
|---:|---|---:|---|---|
| **0xE936A0** | ecx=manager; `label`, `byte`, `int` | **0** | 新目标通知 `OBJ_NEW` | `0x96EB01`（GFx 3D label 方法内；读 `[desc+0x44]`） |
| **0xEA2880** | ecx=manager; `label`, `int` | **2** | 目标完成 `OBJ_OK` | `0x972EFD`（0x972830 函数内） |
| **0xEA2900** | ecx=manager; `label`, `int` | **1** | 目标失败 `OBJ_FAIL` | `0x972F24`（0x972830 函数内） |
| **0xEA2980** | ecx=manager; `label` | **4** | 隐藏/移除通知 | `0x9692CD`（GFx 实例析构）、`0x973B0B`（0x973AD0 函数内） |

- 调用现场：`0x96EAFE: mov ecx,[eax+0x44]`（`eax=[instance+0x28]` descriptor）→ `0x96EB01 call 0xE936A0`，压 `[edi+0x98]`、`[edi+0xa4]byte`、`[edi+0xc8]`。即 **3D info panel 实例通过 descriptor+0x44 取到 #113511 的 ObjectiveManager 指针**。
- 析构现场：`0x9692C6: mov eax,[edi+0x28]` (descriptor) → `mov ecx,[eax+0x44]` → `push [edi+0xc8]` → `call 0xEA2980`。
- `0xE936A0` 被 `0x96E340` 函数调用；`0xEA2880/0xEA2900` 被 `0x972830` 同时调用（成功/失败是相邻分支）；`0xEA2980` 被析构与 `0x973AD0` 的 false 分支调用。都是直接 `call`，不是 vtable。
- 这些入口不是 NDF 方法索引；是编译进 EXE 的代码。C++ 方法名未符号化，state/语义为我们根据字符串与调用关系命名。

### 3.5 运行时标签类与 GFx 3D label（证据边界）
- 据 RTTI/vtable 与代码邻近推断，被 tick 调用的目标对象是 **`TUIWargame2InGameObjectiveLabel@Wargame@Eugen`**（RTTI TD `0x1F8A434`；primary vtable `0x1A0FF90`；其方法区 `0x11F2E80` 之后紧邻 `0x11F2F50`/`0x11F3060`/`0x11F3110`/`0x11F27A0`，与本类 tick 调用一致）。字段偏移显示它含动画/颜色/状态位；本轮未追完它的所有字段。
- `TGfxInstanceInfoPanelEtiquette3D`：RTTI TD `0x1E8EBCC`；vtable `0x1990EF8`；实例存 descriptor 于 `+0x28`；构造函数（`0x966D80` 附近）建立多个子对象。其 Lua 绑定表 `0x1DA3120` 暴露方法名：`FoldedText, ObjectiveAnimStart, ObjectiveOnMap, ObjectiveScore, ObjectiveFailed, ObjectiveCompleted, IsObjective, Yaw, Position, Name, color, ChangeStateTexture`（class 名串 `TGfxInstanceInfoPanelEtiquette3D` 紧随其后；这一组方法驱动 3D 目标标签的状态，而真正控制器是本类）。
- 以上说明：**本类不是存储目标内容的数据表**；NDF 里只有场景引用，状态与颜色在运行时标签/EXE 里。

### 3.6 `TObjectiveManagerLifeTimeManager` 与地图侧 import
- 仅存在于 271 个 `mapia.ndfbin`（全部地图）：每文件 1 个对象，**id 恒为 `#33`**、top=True、1 个属性；`TObjectiveManagerLifeTimeManager` 不在 everything 的 375 类里（`class_schema_all.json` 无）。
- EXE 侧：类名 VA `0x19E0DEC`（工厂 0xE96B70；类描述符 `[0x2054850]`；大小 `0x10`，ctor `0xE9E950`；字段注册 `0xEA1B20`：offset `0xc`, name VA `0x19E0E10` `"NewObjectiveManager"`, 类型 helper `0x964750`）。vtable `0x19E0D7C`；析构 `0xE92A90` 递减 `[this+0xc]` 的 refcount（`refptr<TNewObjectiveManager>`）。RTTI traits：`TPropertyTraits<refptr<TNewObjectiveManager>>` / `TBasePropertyTraitsOfPointerLikeTypes<...>` / `TPropertyFastAndDumbReadWriteField<refptr<TNewObjectiveManager>>`。
- 数据：`mapia.ndfbin` 的 `#33.NewObjectiveManager` raw `09 00 00 00 AA AA AA AA 17 00 00 00` → slot **23** → `$/GFX/Everything/NewObjectiveManager` → everything `#113511`。全 271 张地图一致（271/271）。
- 即：**地图加载时通过这个顶层 lifetime holder 持有全局 manager 的引用**；这解释了为何 manager 必须在 everything 导出、且是所有地图共用的单例。它不负责 NDF 字段以外的初始化/销毁逻辑（除 refptr 释放）。

### 3.7 没追到 / 不声称的部分
- 没追到：队列 entry 的 key/hash 规则、各 state 的精确时间顺序、`0x11F27A0` 的活动判据、`0xEAAFA0` 的清理细节；这些只影响运行时状态机说明，不影响 NDF 结构。
- 没追到：`TObjectiveManagerLifeTimeManager` 在 `mapia` 被谁实例化（MapIA loader？）；`TFreeScreenSpaceForObjective` / `TObjectivesTracker` / `TObjectiveIA` 与本类是否有运行期调用关系。
- 没启动游戏，所有行为结论均可被实验推翻（见 §6）。

## 4. 怎么用 / 怎么改
### 4.1 定位（看）
```powershell
python core\ndf_explore.py class-objs TNewObjectiveManager
# 或直接打开对象 #113511 / 导出 $/GFX/Everything/NewObjectiveManager
```
- `/unit` 页面：**找不到**（不在任何单位闭包；不是模块）。
- 表编辑器/对象查看器：按 class/id 打开，字段只有 `SceneForCallbacks`。
- 看关系：24 个 info panel 描述符的 `ObjectiveManager`；271 个 mapia 的 `TObjectiveManagerLifeTimeManager.NewObjectiveManager`；两者都不在 `/unit`。
- 在 everything 的 schema_reference 中：objects=1、props=[SceneForCallbacks]；不要指望在这里看到颜色/标签字段。

### 4.2 改（不建议原地改）
- **绝对不要写 `tran:1`**：它会把 import 当 TRAN 下标写坏（E-001：`tran:` 对 import display-only/无效）。要改 SceneForCallbacks 只能在 raw 字节/IMPR 树上改 slot 并更新引用树（高风险，需要 lead 统一通道和备份）。
- **不要改 #113511 本身**：它被 24 个 info panel 与 271 张地图共用。改 `SceneForCallbacks` 会让所有目标通知的 IExecutor 注册目标改变；改导出路径会让 271 个 import 失效；删除对象会让 24 条 OR 悬空 + 271 import 失效。
- **想改 3D 目标标签外观**：改对应 `TGfxDescriptorInfoPanelEtiquette3D` 的 5 个 Color32 字段（TextColor/BackgroundColor/TitleColor/TitleBackgroundColor/LineColor，注意 `LineColor` 只有 8/25 对象有）；那是通过克隆 descriptor→panel 等层级的常规路线，与本类无关。想改 2D HUD 的 OBJ_* 颜色/动画需要 EXE patch（常量硬编码），NDF 没有。
- **想隔离试验**：先整份备份；用 `core/deep_clone.py`/lead 的编辑通道复制 `#113511`（注：`CLONE_CLASSES` 当前不含本类，需手工/扩展支持），给新 id；只把**一个** panel（例 #113510）的 `ObjectiveManager` 重指 clone；其它 23 个保持原。观察该 preset 的 3D 目标标签是否变/失效，以及 2D HUD 是否仍正常（HUD 走地图 import，仍指原路径 → 若仅 3D 变，说明 clone 只影响该 panel；若全挂，说明 manager 是全局单例不可复制）。
- **不要改 lifetime manager 的 import 来测试**：除非你接受整张地图的目标通知失效；改 path 只能指向另一份 export。
- 记住克隆的对象若没有 export 路径，mapia 的 import 仍指原路径；panel 的 OR 才指 clone。两套引用互不替代。

### 4.3 克隆/新增（仅供测试设计）
- 测试 A（panel 侧）：clone #113510 的 `TGfxDescriptorInfoPanelEtiquette3D`，把它 `ObjectiveManager` 指向 clone manager（或删掉字段），按 info panel 的链维持 `TGfxBuilder→TGfxDescriptor→SousElements['info_panel']` 指向 clone；触发目标通知。
- 测试 B（scene 侧）：clone #113511，`SceneForCallbacks` 在 clone 上改 import slot（如 0→`$/M3D/Scene/DefaultWorld`），只让一个 panel 指 clone；触发后看是否不再注册到 JustAfterShadingScene。
- 测试 C（地图侧）：clone 一个 `mapia.ndfbin` 的 `#33`，其 `NewObjectiveManager` import 改到另一个导出路径（或改成 null/删对象）；进入该地图查看目标通知是否失效/加载是否报错。
- 测试 D（全局）：在副本中把 everything 的 `$/GFX/Everything/NewObjectiveManager` 导出路径改名，并同步改 mapia import；或把 #113511 去掉 top-level 标记；看引擎是否仍实例化。
- 上述全部 **未执行**（not_run）；可能崩溃，独立副本 + 可恢复 hash 校验。

### 4.4 该做 / 不该做
- 该做：只读时按 IMPR 解析；改前备份；用 clone 做隔离；验证时同时记录 `everything` 的 24 条 OR、271 个 mapia import、scene #11 的 hash。
- 不该做：原地改 `#113511`、写 `tran:1`、加不存在的字段、在 `/unit` 里找它、把 `TObjectiveManagerLifeTimeManager` 当本类实例、把 2D HUD 颜色当 info panel 颜色改。

## 5. 坑（改前必读）
1. **E-001 读法坑**：`SceneForCallbacks` = import slot 1 → `$/M3D/Scene/JustAfterShadingScene`，不是 `TRAN[1] M3D`。旧档/工具里的一切 `TRAN[n]` 名都不能作语义依据；本字段 raw 是 `0x09+0xAAAAAAAA`。
2. **共享坑**：24 个 info panel + 271 张地图共用 #113511；原地改影响全游戏所有目标通知。没有按单位/按地图的独立 manager。
3. **不是模块**：0 条 OR 出边，无 ControllerName/InitStage；T-34 闭包与 `/unit` 均无；不要往 `Modules` 里加它。
4. **严格 schema**：只有 1 个字段 `SceneForCallbacks`；没有颜色、文本、目标列表、时长、回调名。不要从 `TLabelManager`（有 3 字段）或 `TMetaCircleDrawer`（有 20 字段）抄字段名。
5. **导入不可当 token**：`tran:`/`n.trans[1]` 都不对；写回 import 需要保留 `0x09` 包装与 IMPR slot/ReferenceTree；`NdfEditor.set_scalar` 对 import 不可用（E-001）。
6. **换场景风险**：把场景 import 改到别的路径 → `SceneForCallbacks` 载入的指针不再指向 JustAfterShadingScene；`this+0x2c`+0x38 可能不是执行器容器/为别的对象 → 注册失败、标签不更新或崩溃；没有第二个已用值可对照。
7. **删除/改导出路径风险**：删除 #113511 → 24 条 OR 和 271 条 import 指向空；预期加载报错或目标通知全挂；未测。改 `$/GFX/Everything/NewObjectiveManager` 路径需同步改 271 个 mapia import。
8. **克隆单例风险**：`deep_clone.CLONE_CLASSES` 不含本类；手工 clone 后是否被引擎当成第二个 manager（双 IExecutor、双 tick）未知。先 clone 一个 panel 指 clone，别把 24 个都指过去。
9. **别把三个名字混了**：类 `TNewObjectiveManager`；导出路径/字段 `NewObjectiveManager`（mapia 的 `TObjectiveManagerLifeTimeManager` 字段）；panel 字段 `ObjectiveManager`（`TGfxDescriptorInfoPanelEtiquette3D`）。`TObjectiveManagerLifeTimeManager` 是另一个类（不在 375 类），不是本类实例。
10. **状态机/颜色是 EXE**：state 0/1/2 的 `OBJ_NEW`/`OBJ_FAIL`/`OBJ_OK` 映射与颜色 `0xFF00FF00` / `0xFF0000FF` / `0xFF000000` 来自 EXE 字符串/常量，不是 NDF；不要试图改本类字段来改颜色。NDF 的 info panel 五个 Color32 是 3D 标签样式层；2D HUD 通知与 3D 标签是两套类。
11. **两套标签**：`TUIWargame2InGameObjectiveLabel`（2D，HUD）与 `TGfxInstanceInfoPanelEtiquette3D`（3D info panel 实例）通过此 manager 协作；别假设改 GFx descriptor 的字段一定能改 HUD 通知。
12. **VFS 类集合 ≠ everything 的 375 类**：`TObjectiveManagerLifeTimeManager` 只在 mapia 中有（271 实例），`everything` 的 `class_schema_all.json` 不含它；按 schema 分析时要分开。
13. **空 ObjectReference**：全量扫描时 `ObjectReference` 可能是 `0xFFFFFFFF` 空值，要跳过（否则 KeyError）。
14. **`TFreeScreenSpaceForObjective`/`TObjectivesTracker` 等只是 RTTI 邻接**：未发现与本类直接引用；不要据此推断它们会自动处理目标通知。

## 6. 实验规格（tests，全部 not_run，交 lead 统一通道）
| id | 规格（what） | 判读 |
|---|---|---|
| **T-NEWOBJ-01** | 备份后在 mod 副本 clone info panel #113510，沿 builder→descriptor→panel 链指 clone；在 clone 上删除 `ObjectiveManager`（或置空）。进一张有目标通知的地图（2x2_port_wonsan skirmish），触发新目标/完成/失败，分别看 3D info panel 提示与 2D HUD 目标条。 | 若只该 preset 的 3D 目标提示不出现/不更新而 HUD 正常 → ObjectiveManager 是该 3D label 的 manager 上下文；若两者都正常 → 该字段在 3D 路径非必需；若加载崩溃 → 空值被强解引用。 |
| **T-NEWOBJ-02** | 复制 #113511 → g_obj（新 id；不改字段、不改导出路径）；把 #113510.ObjectiveManager 重指 g_obj，其余 23 个仍指 #113511；进同一张地图触发通知。 | 若该 panel 的 3D 目标提示正常 → 引擎允许第二个 manager 且按 descriptor 指针分派；若该 panel 失效/全部崩溃 → manager 是单例/需固定导出路径。 |
| **T-NEWOBJ-03** | 复制 #113511 → g_obj；在 g_obj 的 SceneForCallbacks 把 import slot 1 改成 slot 0（`$/M3D/Scene/DefaultWorld`）或无效 slot；只让 #113510 指 g_obj；触发目标通知。 | 若该 panel 的 3D 目标提示不显示/不更新/崩溃而其它 panel 正常 → SceneForCallbacks 是执行器注册场景，改错即失效；若完全无差异 → 该指针会别处重赋或 slot 0 也可用。 |
| **T-NEWOBJ-04** | 复制一张 mapia（如 _2x2_port_wonsan）→把副本 #33.NewObjectiveManager 的 import slot 23 改指不存在路径（或删字段/删对象）；启动该地图，观察日志与目标通知。 | 目标通知消失/该地图报未解析 import → 地图确实通过 TObjectiveManagerLifeTimeManager.NewObjectiveManager 持有全局 manager；仍正常 → 还有另一条实例化/持有路径。 |
| **T-NEWOBJ-05** | everything 副本中去掉 #113511 的 top-level 标记（或同时改导出路径）；仅保留 panel.ObjectiveManager 指针；启动地图。 | 进入地图即崩溃/报错或所有目标通知失效 → #113511 是启动必需单例；可加载但目标通知不变 → 别处持有/重建；仅 3D panel 失效 → 地图 import 另有承载。 |
| **T-NEWOBJ-06** | everything 副本中把 EXPORT 路径 `$/GFX/Everything/NewObjectiveManager` 改名为 `…_Test`；把一张 mapia 副本的 slot 23 同步改成新路径，另一张 mapia 副本不改作对照；分别启动两张地图。 | 未同步改的 mapia 若报错/目标通知失效，同步改的恢复 → 271 条 mapia import 是真实消费链；同步改也失败 → 还有其它地方硬编码旧路径。 |
| **T-NEWOBJ-07** | 在可运行的任务/测试图中，通过引擎脚本对 TGfxInstanceInfoPanelEtiquette3D 调用 `ObjectiveAnimStart / ObjectiveOnMap / ObjectiveScore / ObjectiveCompleted / ObjectiveFailed / IsObjective`（Lua 绑定表 0x1DA3120），分别触发新目标/成功/失败；记录 3D 提示与 2D HUD 目标条。 | 若完成/失败分别给出对应颜色通知且 HUD 同步 → 证实 state 0/1/2 ↔ OBJ_* 映射与本类队列角色；若 GFx 属性只改自身缓存、HUD 无变化 → 2D 标签另走脚本 API（如 TObjectivesTracker）。 |
| **T-NEWOBJ-08** | 只读调试：加载后断在 0xE98C10 / 0x584ED0，确认 ecx=[this+0x2c] 是 scene.ndfbin #11 TScene3D 且 0x584ED0 收到 this+0xc；析构断在 0xE929B0 / 0x586790 确认注销；在 0xE98FE0 断点观察目标通知时 state 0/1/2 的顺序。 | 若 [this+0x2c] 指 TScene3D #11 且 helper 参数是 this+0xc → 证实注册语义；断点不命中 → vtable[7] 不是加载路径，需重查。 |

## 7. 未知项（open questions）
1. state 0–5 的精确时间语义与 entry 的 key/hash 规则：本轮只从 0xE98FE0 的静态分派与 `OBJ_NEW`/`OBJ_FAIL`/`OBJ_OK` 字符串/颜色推断；0xE99001–0xE9900C 的内部表查找（`[esi+0x18] & (n-1)`）具体键是什么，未证。
2. 4 个入队入口（0xE936A0/0xEA2880/0xEA2900/0xEA2980）与 Lua 属性（ObjectiveAnimStart / ObjectiveOnMap / ObjectiveScore / ObjectiveCompleted / ObjectiveFailed / IsObjective）的精确一一对应；例如 0xE936A0 的 byte/int 参数究竟是动画时长、分数还是状态 id。
3. `OBJ_NEW` / `OBJ_OK` / `OBJ_FAIL` 是本地化 token 还是内部名；目标通知的最终文本/本地化资源在哪里（.dic/本地化表）？本轮未定位。
4. `TObjectiveManagerLifeTimeManager` 的实例化者（MapIA loader？）以及它是否在地图切换/重载时重建；为何 271 张地图对象 id 恒为 #33（模板生成？）。
5. `TObjectiveManagerLifeTimeManager.NewObjectiveManager` 改指别的导出路径是否合法（是否可让一张地图用独立 manager）、是否还有其它初始化/校验依赖 `$/GFX/Everything/NewObjectiveManager` 这个路径字面量。
6. 除 4 个已知入队入口外，本类是否还有别的非虚方法入口（0xEA2980 的调用点还有 0x973B0B；0xE936A0 仅 0x96EB01；未穷尽所有间接调用）；C++ 方法符号名未知。
7. 为何 24 个 info panel 共享一个 manager，而 #18545 烟雾样式没有 ObjectiveManager：是否说明只有 24 个匿名 preset 参与任务目标提示，烟雾文本永不是目标。
8. `TFreeScreenSpaceForObjective` / `TSingleton<TFreeScreenSpaceForObjective>`、`TObjectivesTracker` / `TObjectiveIA` 与本类是否有运行期调用关系？RTTI 邻接不是引用证据，本轮未找到直接引用。
9. `SceneForCallbacks` 改到别的场景/移除后的确切行为（注册失败、IExecutor 不执行、还是崩溃）；全库没有第二个已用值可对照。
10. 多个 TNewObjectiveManager（clone）是否被引擎接受？两个 top-level 同类的选取规则（先注册/最后一个/全部执行）未知；panel 指向 clone 与 mapia import 原路径并存时行为未知。
11. 3D info panel 的 3D 目标标签何时创建、由谁触发第一帧（GFx 实例注册/descriptor 驱动）；本轮只追到实例读取 descriptor+0x44 并调用入队入口，未追创建链。
12. `TNewObjectiveManager` 的运行期对象是否必须由 top-level 标记 load，还是 mapia import 就足以实例化？#113511 同时 top-level 且被 import，二者贡献未分。
13. `TUIWargame2InGameObjectiveLabel` 的完整字段布局与 0x11F2F50/0x11F3060/0x11F3110/0x11F27A0 的官方命名；本轮按字符串/调用关系/邻近方法归到该类，未见符号表。

## 8. 证据与来源
### 8.1 关键证据（数字/地址）
- everything.ndfbin：1,578,004 B；SHA-256 `6b829a65…c2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,362 字符串 / 16,219 TRAN / 30,258 top。
- 全 VFS 12,093 个 `.ndfbin`：只有 `everything.ndfbin` 有 `TNewObjectiveManager`，1 个对象 `#113511`；271 个 `mapia.ndfbin` 各 1 个 `TObjectiveManagerLifeTimeManager #33`；271 个 mapia 的 `NewObjectiveManager` 都 import `$/GFX/Everything/NewObjectiveManager`（slot 23）；320 个 `.ndfbin` import `$/M3D/Scene/JustAfterShadingScene`。
- `#113511` 入边 24（TGfxDescriptorInfoPanelEtiquette3D.ObjectiveManager，pid 1456，24 个 id 见 §1.3）；相对反向闭包 73；T-34 闭包 295 不含；TWorldInterface #115030 闭包 18,364 不含；TGamePhaseManagerDescriptor #18571/#18628 61/4 不含。
- 类 idx 250；属性 pid 1457；对象 offset 0x107a05e；raw `09 00 00 00 AA AA AA AA 01 00 00 00`；TOPO raw index 11066/30258；top-id rank 23956。
- EXE：类名 VA 0x19E0E24；类描述符 `[0x2054864]`；工厂 0xE96AC0；对象大小 0x30；ctor 0xE9E860；字段注册 0xEA1AF0；vtable 0x19E0DA8 / 副 vtable 0x19E0DD4；析构 0xE929B0；注册 0xE98C10；tick 0xE98FE0；入队 0xE936A0/0xEA2880/0xEA2900/0xEA2980；`OBJ_NEW`@0x1A100D4、`OBJ_FAIL`@0x1A100DC、`OBJ_OK`@0x1A100E8；颜色 0xFF00FF00 / 0xFF0000FF / 0xFF000000；TObjectiveManagerLifeTimeManager 描述符 `[0x2054850]`、ctor 0xE9E950、字段注册 0xEA1B20、vtable 0x19E0D7C、析构 0xE92A90。
- 未见：TWorldInterface / TGamePhase / TFreeScreenSpaceForObjective / TObjectivesTracker 与本类的直接引用（后者仅 RTTI 名字邻接）。

### 8.2 来源
- [DEEP_PLAN §2](DEEP_PLAN.md)；[DEEP_ERRATA E-001](DEEP_ERRATA.md)。
- `data/reports/schema_reference.json` → TNewObjectiveManager（objects=1；props=[SceneForCallbacks used=1 total=1 fill=1.0 samples=['TRAN M3D']，E-001 重读]）；`data/schema/unit_schema/class_schema_all.json` → TNewObjectiveManager（1 属性）；`docs/UNIT_SCHEMA.md` L556（1 | 1 | SceneForCallbacks）。
- `docs/modules/deep/TGfxDescriptorInfoPanelEtiquette3D.json/.md`（25 个 info panel；24 个有 ObjectiveManager 全指 #113511；#18545 无）；`TGfxBuilder.json/.md`、`TGfxDescriptor.json/.md`（24 组链；闭包含 #113511）；`TGFxInstanceDirectRenderHandler.md`、`TLabelManager.md`、`TMetaCircleDrawer.md`（同用 SceneForCallbacks/Scene 字段的旧读法，需按 E-001 重核；TLabelManager 的 IExecutor 注册 helper 0x584ED0/0x586790 可对照）。
- `docs/NDF_DATA_GRAMMAR.md`（TransTableReference 的旧说明；以 DEEP_ERRATA E-001 为准）；`docs/modules/05-identity-logic.md`、`docs/modules/03-visual.md`（查过，无本类内容）。
- `archive/shelved/reverse_engineering/re_rtti.txt`（L5698–5701、L5805、L10588；TObjectiveManagerLifeTimeManager/TFreeScreenSpaceForObjective/TUIWargame2InGameObjectiveLabel 的 RTTI 名字）；`re_xrefs.pkl`（类名/字段名 xref）；`re_hits.txt`（无 ObjectiveManager 符号命中）。
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 FE70E785…ECDE）只读 pefile + capstone；`data/orig` 的 `game_data.GameData()` 只读 VFS（scene.ndfbin / 271 个 mapia.ndfbin / 12,093 个 ndfbin 统计）。
- 社区检索：web_search `"TNewObjectiveManager" Wargame Red Dragon`、`"TNewObjectiveManager" Eugen`、`"TObjectiveManagerLifeTimeManager"`、`"NewObjectiveManager" Wargame Red Dragon NDF`、`"TGfxDescriptorInfoPanelEtiquette3D" ObjectiveManager` → 无相关公开文档（仅 Wargame 维基/通用页面）；`archive/research/WGRD-Mod-Toolkit-src`、`archive/research/rd_mod-src` grep Objective/NewObjectiveManager/ObjectiveManager → 无（仅 shoreline_scenario.py 的 'sea objectives' 注释）。查过但没找到社区资料。

---

*本档由 `deep-newobjectivemgr` 于 2026-12-22 写入；未启动游戏、未改 NDF/EXE；所有实验均为 not_run。*
