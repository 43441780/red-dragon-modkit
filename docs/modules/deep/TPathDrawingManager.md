# TPathDrawingManager · 路径绘制管理器（PathDrawerBank 命名绘图模板注册表）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-pathdrawingmgr` · 状态 **needs_test** · 置信度 **确定**
> （类/实例/属性/引用/闭包/字段注册/RTTI/函数边界均为只读重算与反汇编；「改后画面如何」「哪个界面触发」未实测。）
>
> 机器可读版：[TPathDrawingManager.json](../../../data/modules/deep/TPathDrawingManager.json)。
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类）+ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，PE32，ImageBase 0x400000）。本轮只读解析，未改 NDF，未启动游戏。

## 0. 一句话

**TPathDrawingManager 是「命名路径模板」的全局注册表（不是单位模块）**：全库唯一实例 `#115032`，只有一个字段 `PathDrawerBank`——一张从名字（`TableString`）到 `TPathDrawerDescriptor` 的 `MapList`。全库只有一条：`'direct_path_order'` → `TDynamicPathDrawerDescriptor #115039`（直连命令校验路径）。引擎的创建入口 `0xb48a10` 先按名字查这张表，再调用描述符的虚方法造出运行时 `TDynamicPathDrawer`，并把句柄登记进 manager 的活跃数组。`#115032` 由 `TWorldInterface #115030` 与 `TPathGroupManager #115102` 两个根共享。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TPathDrawingManager`，`everything.ndfbin` 里 class_id **299** |
| 实例 | **1**（`#115032`，全库唯一） |
| 声明属性 | **1** 个（prop_id 1657 `PathDrawerBank`，`MapList`；与 `schema_reference.json` 完全一致） |
| 填充 | 1/1（100%） |
| 属性数分布 | 1 属性 ×1（无其它形态；`duplicate_configs=[]`、`unique_config_count=1`） |
| 出边 | **1** 条 ObjectReference（在 MapList 的 value 里）/ 1 个 distinct 目标 `#115039`；out_degree=1 |
| 入边 | **2** 条：`TWorldInterface #115030.PathDrawingManager` + `TPathGroupManager #115102.PathDrawingManager`；in_degree=2 |
| 正向闭包（含自身） | **9** 个对象 / 9 个类（每类 1 个） |
| 反向闭包（含自身） | **3** 个对象：`#115032`、`#115030`、`#115102` |
| `top` | **True**（TOPO 成员）；但**有 2 条入边**，别用 top 当“无引用” |
| 名字 | 无 `ClassNameForDebug`、无 `_ShortDatabaseName`；只能按 id 找，或从两个根的字段进 |
| 单位 / T-34 | **0**：T-34-85M `#19914` 的 BFS 295 个对象不含它；反向闭包也无单位/模块类 |
| `/unit` / 工程导入 | `data/editor/project.json` 不含 `#115032/#115039/#115045/#115046`；`core/deep_clone.py` 的 CLONE_CLASSES 无路径类 |
| 定位 | 全局界面/视觉描述符，非模块、不进 `Modules`、不承载玩法数值 |

## 2. 它做什么：数据里的位置 → 运行时 → 画面

### 2.1 在数据里的位置

```text
TWorldInterface #115030 (top=True, 0 入边, 17 字段)
  └─ PathDrawingManager → TPathDrawingManager #115032        （NDF prop id 1648；EXE 字段 +0x58）
       └─ PathDrawerBank: MapList { 'direct_path_order' (TableString) → TDynamicPathDrawerDescriptor #115039 }

TPathGroupManager #115102 (top=True, 0 入边, 4 字段)
  └─ PathDrawingManager → TPathDrawingManager #115032        （NDF prop id 1743；EXE 字段 +0x14）
       （同一个 #115032，不是第二份）
```

- `#115032` 只有 1 个字段，`PathDrawerBank` 只有 1 个 entry。全库 126,019 个对象里，只有 `#115032` 用 `PathDrawerBank`，只有 1 个 MapList 的 key 是 `direct_path_order`。
- `#115039` 的 9 个字段（详见 [TDynamicPathDrawerDescriptor.md](TDynamicPathDrawerDescriptor.md)）：`PathStateDescriptor→#115045`、`GfxPath→#115046`、`HelperVisibility→#18559`、`NearClipOffset=2250`、`FarClipOffset=4000`、`Opacity=0.5`、`GrowingDuration=0.1`、`WaitingDuration=0.5`、`FadingOffDuration=0.1`。**它本身没有坐标/路径点**，坐标由运行时调用方传入。

### 2.2 运行时怎么被用（本 EXE 的只读反汇编）

地址均为本 EXE 的 VA（ImageBase 0x400000）。rd_mod 文档是另一个 EXE hash，其 B44C40 等地址不能直接当本 EXE 的地址（见 §7.8）。

1. **注册表**：字段注册 `0xb4ba00` 把 `PathDrawerBank` 作为 `TPropertyFastAndDumbReadWriteField<TStringFastHashMap<TEugString, refptr<TPathDrawerDescriptor>>>` 加到类描述符（字段偏移 **+0x1c**，属性 vtable `0x19af7b8`）。构造函数 `0xb4a8b0` 先把 `+0xc/+0x14/+0x18/+0x1c/+0x20` 与 byte `+0x24` 清零 → 初始 bank 为空、活跃数组为空，NDF 加载后才填入 `#115039`。
2. **按名查表**：路径创建 wrapper **`0xb48a10`**（`__thiscall`，this=manager，参数 `name`、`Params*`）→ 调 **`0xb494d0`**。`0xb494d0` 直接操作 `[ecx+0x1c]`：`test dword [ecx+0x1c], 0x7ffffff`（计数为 0 就空）→ 对 name 调 `0x510010`（hash/转换）→ `0x4dce10`（哈希表 find）→ 命中则 `mov eax,[eax+4]` 取 value（`refptr` 指针）。找不到 → `0xb48a10` 直接返回 0，不建任何 drawer。
3. **建 drawer + 登记**：命中后 `0xb48a10` 调 **`0xb48a40`**。`0xb48a40` 用 `[descriptor]` 的 vtable **+0x28** 槽（`call [eax+0x28]`；本库 `#115039` 的 vtable `0x19af228` 槽 10 = `0xb48990`）实例化 `TDynamicPathDrawer`（`0xb48990` 分配 0x5c 字节调 `0xb46230`）。然后它把返回的句柄 push 进 manager 从 `+0xc` 起始的自定义 vector：`+0xc` 容量、`+0x14` 数据指针、`+0x18` 数量（`+0x10` 是内联区/未定名的一个字段）；不足时 `0x571cb0` 增长（`0x504c70` 分配 + `0x526da0` 搬迁，小 vector 阈值 8）。
4. **auto-owned 保护（manager 上唯一的“逻辑”）**：登记完之后 `0xb48a40` 检查 `Params+0x31`（owned）：非 0 时，若 `Params+0x30`（start）== 0，或 `Params+0x1c`（wait）!= **-2.0**（常量在 `0x194b7f0`），就 `xor eax,eax` 返回 0。**注意句柄已经写进活跃数组，只是调用方拿不到返回值**。`Params` 的槽位命名按 rd_mod `native_link.h:8-16`（`from/to/color/grow/wait/fade/scale/end/start/owned`）。
5. **唯一的消费者**：全 .text 的 `E8` 目标扫描显示 `0xb48a10` 只有 **1 个直接 call 点 `0xa59a35`**（`0xb494d0` 只被 `0xb48a17` 调、`0xb48a40` 只被 `0xb48a27` 调）。该调用在 **`0xa598b0`** 里：它从 `0x1543e70` 求值上下文对象，得到 manager 指针放在 `[ebp-0x84]`；把 `0x0101`（start=1, owned=1）写到 `Params+0x30`；用 `0x4e6e60` 从字面量 **`0x19a348c` = `'direct_path_order'`** 造 name；然后 `push Params; push name; call 0xb48a10`。字符串 `'direct_path_order'` 全 EXE 只出现 1 次（文件偏移 `0x15a288c` → VA `0x19a348c`），唯一 dword 引用是 `0xa599fe`（指令 `0xa599fd` 的 `push` 立即数），就在这个函数内。
6. **脚本接口（按行为可分组）**：数据区 `0x1db2be0` 起是一张 16 字节一项的 Python 方法表（namePtr/fnPtr/1/0）：
   - **manager 方法**：`AddToDraw → 0xa59ab0` → call `0xb47d70`（manager 的活跃 vector 追加：count 与容量比较→必要时 `0x571cb0`；`data[count]=ptr; count++`；唯一 caller `0xa59b1f`）；`RemoveFromDraw → 0xa59b80` → call `0xb4bd60`（在 `[manager+0x14]` 指针数组里线性找该句柄，找到后与末尾交换、count--，即**换尾删除、无序**；唯一 caller `0xa59bef`）；`CreateDirectPathOrderPathEffectWithCustomParameters → 0xa598b0`（唯一 CreatePath 调用者，见上）。
   - **TPathDrawer 侧**（不是 manager）：`Kill → 0xa59e60` 调反射对象的 vtable `[eax+4]`（0x19af258 的 slot1 = `0xb49ef0`）；`EndThenKill → 0xa59f20` 调 `[eax+8]`（slot2 = `0xb49490` → jmp `0xb4af00`）；`UpdateDirectPathOrderPath → 0xa59ce0` 调 `[eax+0xc]`（slot3 = `0xb4cf10`）。这些 vtable 槽都属于运行时 `TPathDrawer`（`0x19af258`）。
   - 字符串区另有 `_world.TPathDrawingManager`（VA `0x19a350c`）、`_world.TPathDrawer`（`0x19a3528`）、`WorldInterfacePathDrawingManager`（`0x1db3994`），说明脚本层确实暴露了本类/相关 drawer。
7. **析构**：`0xb47540` 把 vtable 写回 `0x19af270`，对 `+0x1c` 调 `0x5dd1e0`（map 析构），`[esi+0x18]=0`；若 `[esi+0xc]` 非 0，free `[esi+0x14]` 并清 `[esi+0xc]`；再走基类析构 `0x550380`，按 flag 决定 `operator delete`（`0x55dcc0`）。**不遍历析构活跃数组里的 drawer**。本档未在 manager 附近定位到它自己的 tick 方法；每个 drawer 的生长/等待/淡出/绘制在 `TDynamicPathDrawer` 上（见 TDynamicPathDrawerDescriptor.md）。
8. **活跃列表的显式增删**：`AddToDraw`（0xa59ab0→0xb47d70）与 `RemoveFromDraw`（0xa59b80→0xb4bd60）是两条脚本可调的 manager 方法，可以给活跃数组加/删已有 drawer 句柄；`0xb4bd60` 用「找到后与最后一个 swap、count--」的 O(n) 删除，说明这张列表**不保证顺序**。这也是 +0x14 数据指针 / +0x18 数量 / +0xc 容量三字段语义的独立交叉证据（除了 `0xb48a40` 的写入和 `0xb47540` 的释放）。

> 另有同区域（数据区）Python 绑定名 `WorldInterfacePathDrawingManager` —— 值是给脚本用的名字；本轮没有把它对应的 EXE 读点定位出来（见 §11）。

## 3. 声明属性逐项（1 个；schema 为准）

| # | 属性 | 类型 | EXE 偏移 | 唯一值 | 含义 / 改法 |
|---:|---|---|---|---|---|
| 1 | `PathDrawerBank` | `MapList`（TableString → ObjectReference → `TPathDrawerDescriptor`） | +0x1c | 1 entry：`'direct_path_order'` → `#115039` | 路径模板 bank：名字→描述符；`0xb494d0` 按名查它，`0xb48a10`→`0xb48a40` 用查到的描述符造 `TDynamicPathDrawer`。改法：见 §8。 |

### 3.1 `PathDrawerBank` 的结构与值

```text
PathDrawerBank : MapList  (1 entry)
  key   (TableString, STRG idx 29732) : "direct_path_order"
  value (ObjectReference)             : -> TDynamicPathDrawerDescriptor #115039
```

- **key 类型**：`TableString`（窄 `TEugString`）。EXE 侧是 `TStringFastHashMap<TEugString,...>`，rd_mod 用共享窄字符串构造器 `0x4E6B00` 构造 key（`native_link.h:82-86`；不能用 `0x4F7420` 的紧凑 UI token 构造器，rd_mod 踩过这个坑，见 `fpv.md:323`）。NDF 里它就是普通 TableString。
- **value 类型**：`TPathDrawerDescriptor` 的 `refptr`（基类！RTTI：`TPropertyFastAndDumbReadWriteField<TStringFastHashMap<TEugString, refptr<TPathDrawerDescriptor>>>`，`re_rtti.txt:7486`）。理论上任何子类都行；**NDF 的 375 类里只有 `TDynamicPathDrawerDescriptor` 这个有实例的子类**（没有 `TPathDrawerDescriptor` 基类对象，也没有 Parabolic/AutoAirFloor 等 PathState 类）。
- **唯一 key 的消费**：见 §2.2 的第 5 点。`'direct_path_order'` 字面量在 EXE 只 1 次；全库也只有这一个 key。
- **order**：运行时是哈希表（TStringFastHashMap）；不要依赖 MapList 的排列顺序。

### 3.2 为什么这张表是“全局界面”而非“单位/玩法”

- `#115032` 的 2 个引用者都是全局根（`TWorldInterface` 17 字段里的一项、`TPathGroupManager` 4 字段里的一项），不是任何 `TUnite*` / `TModuleSelector` / `TUniteAuSolDescriptor.Modules` 的成员。
- 正向闭包 9 个对象全部落在 `#115029..#115102` 这一段全局界面描述符簇内（`#115029 TWorldConstantes`、`#115030 TWorldInterface`、`#115032` 本类、`#115039..#115046`、`#115102 TPathGroupManager` 等），没有单位/模块类。
- T-34-85M `#19914` 的正向 BFS=295，不含 `#115032/#115039`；反向闭包 3 个对象也不含任何单位。

## 4. 唯一实例 `#115032` 全值

`python core\ndf_explore.py object 115032 --depth 2`：

```text
TPathDrawingManager #115032  (1 properties set)
    PathDrawerBank                             MapList        {"direct_path_order": -> TDynamicPathDrawerDescriptor #115039}
```

- 无 `ClassNameForDebug`、无 `_ShortDatabaseName`；`top=True`；`in_degree=2`（`#115030`、`#115102` 的 `PathDrawingManager`）、`out_degree=1`（map 里的 `#115039`）。
- 唯一实例、唯一配置：`duplicate_configs=[]`、`unique_config_count=1`。
- 在对象 id 序列里它位于全局界面描述符簇：`#115029 TWorldConstantes → #115030 TWorldInterface → #115031 TVisibilityRangeContainer → #115032 本类 → #115033 TFeedbackTextManager → #115034..#115038 → #115039 TDynamicPathDrawerDescriptor → #115045 TPathStateDescriptorStraight → #115046 TGfxDescriptorPath → #115048 TViewVariantDescriptor → #115051 ... → #115102 TPathGroupManager`。
- 没有第二个 `TPathDrawingManager` 实例，也没有另一个字段叫 `PathDrawerBank`。

两个引用者的 NDF 值（`ndf_explore object --depth 1` 摘要）：

```text
TWorldInterface #115030 (top=True, 0 入边, 17 字段)
  PathDrawingManager -> TPathDrawingManager #115032      (EXE 字段 +0x58)
  （同对象：HelperVisibility→#18559, VisibilityRangeZooms→#115031, FeedbackTextManager→#115033,
    SelectionFeedbackManager→#115034, ProductionFeedbackManager→#115035,
    ScriptZoneManagerDescriptor→#115036, GfxAffichageInfoCurseur→#115038 等）

TPathGroupManager #115102 (top=True, 0 入边, 4 字段)
  HelperVisibility             -> THelperVisibility #18559
  PathDrawingManager           -> TPathDrawingManager #115032   (EXE 字段 +0x14)
  DistanceScreenSpaceSplitCeil Float32 0.07500000298023224
  AngleScreenSpaceInDegreesSplitCeil Float32 36.0
```

## 5. 引用关系

### 5.1 出边（1 条 / 1 个目标）

| 字段 | 路径 | 目标 | 目标类 | 目标字段数 | 目标入度（全库） |
|---|---|---|---|---:|---:|
| `PathDrawerBank` | `{'direct_path_order'}` | `#115039` | `TDynamicPathDrawerDescriptor` | 9 | 1 |

- 出边只有 map 里的这一条 ObjectReference；本类没有 List / Vector / Blob / TRAN 标量。
- `#115039` 再往下 3 条：`PathStateDescriptor→#115045`、`GfxPath→#115046`、`HelperVisibility→#18559`。这是 **TDynamicPathDrawerDescriptor** 的字段，不是本类的。
- `#115046` 再往下 4 条：`#115048`、`#18548`、`#18550`、`#18551`。

### 5.2 入边（2 条）与上游链

| 目标 | 入边数 | 源对象.字段 |
|---|---:|---|
| `#115032` | **2** | `TWorldInterface #115030.PathDrawingManager`（NDF prop 1648；EXE +0x58） |
|  |  | `TPathGroupManager #115102.PathDrawingManager`（NDF prop 1743；EXE +0x14） |

- 两个源对象的 `top=True`、**入度=0**：它们是这个全局界面的两个“根”。两者指向**同一个** `#115032`（对象 id 相同，不是两份拷贝）。
- 无其它类/字段/Map key 指向 `#115032`（全 126,019 对象扫描含 MapList 内层）。
- **反向闭包（含自身）= 3 个对象**：`#115032 TPathDrawingManager`、`#115030 TWorldInterface`、`#115102 TPathGroupManager`。

### 5.3 闭包与可达性

- **正向闭包（含自身，从 #115032 出发）= 9 个对象 / 9 类，每类 1 个**：

| id | 类 | 说明 |
|---:|---|---|
| 115032 | TPathDrawingManager | 自身 |
| 115039 | TDynamicPathDrawerDescriptor | 唯一 bank value |
| 115045 | TPathStateDescriptorStraight | GradientLength=1000.0 |
| 115046 | TGfxDescriptorPath | 直连校验曲率路径（GfxPath） |
| 115048 | TViewVariantDescriptor | RenderLayerName=Calque_Chemins |
| 18548 | TGFxInstanceDirectRenderHandler | 渲染处理器（共享） |
| 18550 | TResourceTexture | ToutBlanc（共享） |
| 18551 | TPathAndArrowSizeMultiplierHelper | 线宽/箭头系数（共享） |
| 18559 | THelperVisibility | World/Camera/RangeList（共享） |

- 从 `TWorldInterface #115030` 的 BFS = **18,364** 个对象（本轮重算），包含 `#115032`；从 `TPathGroupManager #115102` 的 BFS = 10 个（含 `#115032`）。
- 反向：T-34-85M `#19914` → 295 个对象，**不含** `#115032/#115039`；从 `TBaseUniteConstantes #18529`、`TGamePhaseManagerDescriptor #18571` 等也到不了。**没有任何单位根能到达本类**。

### 5.4 共享

| 对象 | 全库入度 | 源 |
|---|---:|---|
| `#115032` 本类 | **2** | `#115030`、`#115102`（2 个 root） |
| `#115039` | 1 | 仅 `#115032.PathDrawerBank['direct_path_order']` |
| `#115045` | 1 | 仅 `#115039.PathStateDescriptor` |
| `#115046` | 1 | 仅 `#115039.GfxPath` |
| `#115048` | 1 | 仅 `#115046.ViewVariantDescriptor` |
| `#18548` | **47** | 多处共享 |
| `#18550` | **15** | 多处共享 |
| `#18551` | **17** | 多处共享 |
| `#18559` | **5** | `#18551`、`#115029`、`#115030`、`#115039`、`#115102` |

- `#115032` 本身被两个 root 共享：改它的 `PathDrawerBank`（或它所指向的 `#115039`）会影响两个 root 的消费者。
- `#115039` 入度 1 不代表它的下游是私有的：`#18548/#18550/#18551/#18559` 都是共享件，改前要 clone。

## 6. 典型样本链（唯一）

```text
[direct_path_order 直连校验路径 · 唯一]

TWorldInterface #115030 (17 字段, top, 0 入边, EXE +0x58 字段)
  └─ PathDrawingManager → TPathDrawingManager #115032  (top, 1 字段, 2 入边)
       └─ PathDrawerBank: { 'direct_path_order' → TDynamicPathDrawerDescriptor #115039 }
            ├─ PathStateDescriptor → TPathStateDescriptorStraight #115045 { GradientLength=1000.0 }
            ├─ GfxPath → TGfxDescriptorPath #115046
            │     VisibilityRange=import, UseCurvature=True, Color=(66,120,107,50), Width=1250,
            │     ArrowLength=2200, ArrowWidth=3200, EndPathShapeMode=1,
            │     ViewVariantDescriptor=#115048 (Calque_Chemins), Material=import,
            │     Texture=#18550 (ToutBlanc), SizeMultiplierHelper=#18551,
            │     GFxInstanceDirectRenderHandler=#18548, CurvatureRatio=1.0,
            │     CurvatureCutOffRatio=1.0, AutoScaleArrowPathRatio≈0.33
            ├─ HelperVisibility → THelperVisibility #18559 (入度 5，共享)
            │     World/Camera/RangeList（旧显示 TRAN[n] 实为 IMPR import，见 DEEP_ERRATA E-001）
            ├─ NearClipOffset=2250.0; FarClipOffset=4000.0; Opacity=0.5
            └─ GrowingDuration=0.1; WaitingDuration=0.5; FadingOffDuration=0.1

root TPathGroupManager #115102 (top, 0 入边, 4 字段)
  └─ PathDrawingManager → #115032  （同一个 manager）
```

- 没有第二个样本。想新增一个“命名路径”只能自己 clone（rd_mod 做法，§8.3），NDF 原库没有。

## 7. EXE 证据（只读反汇编）

### 7.1 RTTI / vtable

```text
TPathDrawingManager
  → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor
      → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor
```

- COL `0x1baa724` / CHD `0x1baa738` / TypeDescriptor `0x1ea3c90`；`re_rtti.txt:6620` 起有该名。
- **vtable 起点 `0x19af270`**（前一个 dword `0x19af26c` = COL 指针），10 槽：`0=0xb47540`（析构）、`1=0x5690b0`、`2=0xb45380`（返回类单例 `[0x2049fa8]`）、`3=0x557690`、`4=0x55ab50`、`5=0x55ac80`、`6=0x530b30`、`7=0x55d190`、`8=0x55d5d0`、`9=0x563b90`。其中 1 与 3..9 是各描述符类共享的基类默认实现，0 与 2 是本类自有（析构、取类单例）。
- 对比：`TPathGroupManager` 还多继承 `IExecutor`（COL 0x1baab08 主表 + 0x1baab6c 副表），本类没有。

### 7.2 类工厂 / 构造函数

| 函数 | 证据 |
|---|---|
| 类工厂 `0xb48360` | 分配 0xac 的类对象（0x529250）；`0x54f140(ctor=0xb4a8b0, name=0x19af378 'TPathDrawingManager', size=0x28, 0)`；写单例 `[0x2049fa8]`。被 `0xb4b6a1` 一处调用（类注册初始化）。 |
| ctor `0xb4a8b0` | 调基类 ctor `0x54ec90`；写 vtable `0x19af270`；清零 `+0xc/+0x14/+0x18/+0x1c/+0x20` 与 byte `+0x24` → 活跃 vector 与 bank 初始为空。`0x28` 的大小参数与“最后一字节 +0x24、map 在 +0x1c..+0x27”吻合。 |
| 析构 `0xb47540` | 写回 vtable；`lea ecx,[esi+0x1c]` 调 `0x5dd1e0`（map 析构）；`[esi+0x18]=0`；`[esi+0xc] != 0` 时 `push [esi+0x14]; push 0; call 0x529190`（free）并清 `[esi+0xc]`；`0x550380` 基类析构；flag 走 `0x55dcc0` delete。**不逐个析构活跃句柄**。 |

### 7.3 字段注册（EXE 1 个 = NDF 1 个）

`0xb4ba00`：

```text
esi = [0x2049fa8]                       ; 本类的类对象单例
push 0x1c; push 0; push 0x19af38c       ; name='PathDrawerBank'
call 0xb45920                           ; 建属性对象（分配 0x10）：
                                        ;   0x54ec10(name)，[esi+0xc] = 0x1c-0 = 0x1c，
                                        ;   vtable = 0x19af7b8
add esp,0xc
mov ecx, esi; push eax; call 0x5658a0   ; 加入类对象的属性表
```

- 属性 vtable `0x19af7b8` 的 RTTI 名字：`TPropertyFastAndDumbReadWriteField<TStringFastHashMap<TEugString, ... refptr<TPathDrawerDescriptor> ...>>`（`0x1ebe308` 一带；`re_rtti.txt:7486`）。→ value 是 **基类 TPathDrawerDescriptor** 的 refptr，子类可放；本 NDF 只有 Dynamic 子类。
- **EXE 只注册这 1 个字段**，与 NDF schema 的 1 个 prop 完全一致。**本类没有 EXE-only 的隐藏字段**（别把 TDynamicPathDrawerDescriptor 的 `HeightOffset` 经验套过来）。

### 7.4 CreatePath / 查表 / 造 drawer（本档新增的 manager 侧证据）

| 函数 | 行为 |
|---|---|
| `0xb48a10` | CreatePath wrapper：this=manager，参数 name (`const TEugString*`)、`Params*`。`call 0xb494d0`（查 bank）；结果为 0 → 直接返回 0；否则 `push Params; push descriptor; call 0xb48a40`。 |
| `0xb494d0` | 查 bank：`test dword [ecx+0x1c], 0x7ffffff`；`push name; call 0x510010`（hash）；`call 0x4dce10`（map find）；命中 → `mov eax,[eax+4]` 返回 refptr 指针（+4 是 entry 的 value 槽）；空桶判断后返回 0。 |
| `0xb48a40` | `ecx`=descriptor，栈上 Params；`push Params; mov eax,[ecx]; call [eax+0x28]` → drawer 指针 ebx。然后 `[esi+0x18]` count 与 `[esi+0xc]` 容量比较（`je` → `0x571cb0` 增长），`mov eax,[esi+0x14]; mov [eax+ebp*4], ebx; [esi+0x18]=ebp+1`。最后读 `Params+0x31`/`+0x30`/`+0x1c` 做 auto-owned 判空（见 §2.2）。 |
| `0xb48990` | TDynamicPathDrawerDescriptor 的 vtable+0x28 槽：分配 0x5c 字节 → ctor `0xb46230` → 运行时 `TDynamicPathDrawer`；由 `0xb48a40` 间接调用。 |
| `0xb47d70` | manager 活跃 vector 追加（this=manager；unique caller `0xa59b1f`，在 Python 方法 `AddToDraw` 0xa59ab0 内）：`edi=[esi+0xc]` count、`cmp edi,[esi]` capacity，相等 → `0x571cb0`；`eax=[esi+8]` data（= manager+0x14）；`[eax+edi*4]=arg`；count++。 |
| `0xb4bd60` | manager 活跃 vector 删除（this=manager；unique caller `0xa59bef`，在 Python 方法 `RemoveFromDraw` 0xa59b80 内）：在 `[edi+0x14]` 起 count 项中线性找 arg，找到后与末项 swap、`[edi+0x18]--`；O(n)、**换尾删除 → 无序**。 |

- **调用者计数**（全 .text 的 E8 直接调用扫描）：`0xb48a10` 1 个（`0xa59a35`）；`0xb494d0` 1 个（`0xb48a17`）；`0xb48a40` 1 个（`0xb48a27`）；`0xb48360` 1 个（`0xb4b6a1`）；`0xb47d70` 1 个（`0xa59b1f`）；`0xb4bd60` 1 个（`0xa59bef`）；`0xb4a8b0`/`0xb4ba00`/`0xb47540`/`0xb45380` 无直接 caller（走注册表/vtable）。
- **`0xa598b0`**：0xa599fd `push 0x19a348c`（'direct_path_order'）→ `0x4e6e60` 造 name；`0xa59a23 mov ecx,[ebp-0x84]`（manager）→ `0xa59a29 lea eax,[ebp-0x60]`（Params）→ `0xa59a2d lea eax,[ebp-0x64]`（name 对象）→ `0xa59a35 call 0xb48a10`。前面 `word [ebp-0x30]=0x0101`（Params+0x30 的 start/owned）。按 rd_mod `Params` 布局（`native_link.h:8-16`）：Params 基址 = ebp-0x60，`+0x1c` grow = [ebp-0x78]、`+0x20` wait = [ebp-0x7c]、`+0x24` fade = -1.0（[ebp-0x3c]）、`+0x28` scale = [ebp-0x80]、`+0x2c` end = -1.0（[ebp-0x34]）。`[ebp-0x84]` 由 `0x1543e70` 上下文求值得到。
- **STRING**：`'direct_path_order'` 全 EXE 1 次（文件偏移 `0x15a288c` → VA `0x19a348c`）；唯一 dword 引用 `0xa599fe`。

### 7.5 Python 绑定表 / 脚本名

- 数据区 `0x1db2be0` 起 16 字节项：`namePtr / fnPtr / 1 / 0`。
  - `0x1db2be0` `AddToDraw` → `0xa59ab0` → call `0xb47d70`（**manager 活跃 vector 追加**）
  - `0x1db2bf0` `CreateDirectPathOrderPathEffectWithCustomParameters` → **`0xa598b0`**（**manager 的 CreatePath 唯一 caller**）
  - `0x1db2c00` `RemoveFromDraw` → `0xa59b80` → call `0xb4bd60`（**manager 活跃 vector 换尾删除**）
  - `0x1db2c10` `EndThenKill` → `0xa59f20` → 反射对象 vtable `[eax+8]`（TPathDrawer slot2 = `0xb49490`）
  - `0x1db2c20` `Kill` → `0xa59e60` → 反射对象 vtable `[eax+4]`（TPathDrawer slot1 = `0xb49ef0`）
  - `0x1db2c30` `UpdateDirectPathOrderPath` → `0xa59ce0` → 反射对象 vtable `[eax+0xc]`（TPathDrawer slot3 = `0xb4cf10`）
- 邻近字符串：`TPathDrawingManager`（0x1db1db0）、`TPathDrawer`（0x1db1dec）、`_world.TPathDrawingManager`（0x19a350c）、`_world.TPathDrawer`（0x19a3528）、`WorldInterfacePathDrawingManager`（0x1db3994）。
- **按行为分组**：头 3 个（AddToDraw / CreateDirect... / RemoveFromDraw）是 TPathDrawingManager 脚本方法（前两者操作 manager 的 +0x14/+0x18 vector，后一者操作 bank→CreatePath）；`EndThenKill`/`Kill`/`UpdateDirectPathOrderPath` 调的是运行时 TPathDrawer 的 vtable，不是 manager 的。组名与字符串 `TPathDrawingManager`/`TPathDrawer` 对应；**是否还有别的 manager 方法不在这一小段内**见 §11。

### 7.6 两个根的字段注册（EXE）

| 根 | 注册点 | 字段（偏移） |
|---|---|---|
| `TWorldInterface #115030` | `0xbb9718` 起，`0xb45b20` builder | `PathDrawingManager` @ **+0x58**（属性 vtable 0x19af828 = `TPropertyFastAndDumbReadWriteField<refptr<TPathDrawingManager>>`） |
| `TPathGroupManager #115102` | `0xb4ba30` 内 `0xb4ba76` 起，`0xb45b20` builder | `PathDrawingManager` @ **+0x14**；同函数还注册 `HelperVisibility` @+0x18、`DistanceScreenSpaceSplitCeil` @+0x1c、`AngleScreenSpaceInDegreesSplitCeil` @+0x20 |

- `TPathGroupManager` 的工厂 `0xb48410` 传 size 0x24（字段到 +0x20 正好），4 个 NDF 字段；另在 `0xb4ba30` 里还建了一个名为 `ShowDebug` 的 `TProperty<bool, TPathGroupManager>`（vtable 0x19af710）并加入类。但 NDF schema 没它、实例大小也没有 +0x30 的槽 —— 它更像脚本/调试属性而不是 NDF 字段。**这是 TPathGroupManager 的 pending 事项**，留给其专档。
- 旧 NDF 工具对 TWorldInterface 里 `World3D` 等显示的 `TRAN[n]` 是 0x09+0xAAAAAAAA 的 **IMPR import**（`DEEP_ERRATA E-001`）；本类没有这类字段。

### 7.7 未被本 EXE 证实的点

- `0xa598b0` 里 `0x1543e70` 的上下文对象是怎么拿到 manager 的（经 TWorldInterface 还是 TPathGroupManager，或别处缓存）未定位 → T-PDM-05。
- manager 是否参与每帧遍历/在哪个线程，本档没定位到 manager 自己的 tick（`TDynamicPathDrawer`/回调在别处）。rd_mod 的“绘制在绘制线程”只是行为旁证。
- `+0x10` 的字段名（活跃 vector 内部）未知；`ShowDebug` 是否脚本属性未知。

### 7.8 与 rd_mod 的关系（版本差异）

- rd_mod 文档的 EXE SHA-256 是 `5eaa6d…`，本档 `WarGame3.exe.orig` 是 `fe70e785…`，**不是同一构建**。其地址（`0xB44C40`、`0xB49140`、`0xB46120`、`0xB47330`）不能当本 EXE 的地址。本 EXE 的对应入口是 `0xb48a10` 等。
- rd_mod 的行为成果只作旁证：`fpv.md:305,315,323,328` 记录按名建路径、加 `rd_fpv_link` 后能拿到有效绘制句柄；`native_link.h:29-32` 在另一构建上用 `manager+0x14`/`+0x18` 读 list/count 做 contains()（与本 EXE `0xb48a40` 的写入布局一致）；`fpv/build_data.py:313-325` 克隆 `#115045/#115046/#115039` 并 `bank.append(['rd_fpv_link', ref(link_path)])`；`datalink/build_data.py:14-20` 同样追加 `'rd_datalink_drop'`。

## 8. 怎么用 / 怎么改

### 8.1 看

```powershell
python core\ndf_explore.py object 115032 --depth 2
python core\ndf_explore.py object 115039 --depth 2
python core\ndf_explore.py object 115030 --depth 1
python core\ndf_explore.py object 115102 --depth 1
```

- 只能按 id（`#115032`）找；无 debug 名、无短名。
- `/unit` 与 T-34 链到不了；`data/editor/project.json` 没有这些 id。要看只能 NDF 工具 / 全表编辑器。

### 8.2 改原实例（影响唯一这条直连校验路径）

`#115032` 的入度 2 是两个 root 共享，所以改它会影响两个 root。先备份；建议实验版先 clone 再改。

```text
# 只换 value（保留 key）
clone #115039 -> pd_copy
   （如需改样式：clone #115045/#115046 并重接；改 #115039 的 9 个字段）
set #115032 PathDrawerBank['direct_path_order'] @pd_copy

# 或：追加一条（不覆盖原 key）
PathDrawerBank = 原 Bank + [ ['rd_pdm_link', @pd_copy] ]
```

- 改 `#115039` 的字段属于 TDynamicPathDrawerDescriptor 的「怎么改」：时长/透明度/裁剪/HelperVisibility；改样式去 `#115046`（线宽、颜色、箭头、曲率、材质、VVD 等）。
- 只 append 不调用 = 无新线（§2.2 只有 1 个 caller、固定名 `direct_path_order`）。

### 8.3 新增一个自己的动态路径（rd_mod 的实际做法）

```text
clone #115045 -> link_state        # TPathStateDescriptorStraight, GradientLength=1000
clone #115046 -> link_gfx          # 改 UseCurvature=False, Width=125.0, ArrowLength=ArrowWidth=0, EndPathShapeMode=0
clone #115039 -> link_path         # PathStateDescriptor=@link_state, GfxPath=@link_gfx,
                                   # NearClipOffset=0, FarClipOffset=0, Opacity=0.22,
                                   # GrowingDuration=0, WaitingDuration=-2, FadingOffDuration=0
PathDrawerBank = 原 Bank + [ ['rd_fpv_link', @link_path] ]
# 然后由原生/脚本代码按 'rd_fpv_link' 调 TPathDrawingManager::CreatePath（rd_mod 是 DLL 调原生）
```

- 该流程只 clone + append，原 `direct_path_order` 不变（rd_mod 原话 `build_data.py:313-314`）。
- 名字要用共享窄字符串（`0x4E6B00`）构造，不能用 `0x4F7420` 的 UI token 构造器（`native_link.h:82-86`；`fpv.md:323`）。
- 新增 key 必须有人按名调用才能画（`CreatePath` 的 wrapper 是 `0xb48a10`；本 EXE 唯一 caller 只用 `direct_path_order`）。

### 8.4 「想改什么 → 动哪里」

| 想改 | 动哪里 | 备注 |
|---|---|---|
| 直连校验路径的样式/线宽/颜色/箭头/材质 | `#115032.PathDrawerBank['direct_path_order']` 的 value → `#115039` → `GfxPath` `#115046` | 不在 manager 的字段里；改前 clone #115046（其下游共享） |
| 生长/等待/淡出时长、透明度、裁剪、可见性 | `#115039` 的字段 | 见 TDynamicPathDrawerDescriptor.md |
| 给直连路径换/加一条新模板 | clone `#115039`（+子层）→ 换 value 或 append | 新 key 要代码调用才会画 |
| 直连校验线的名字 | **不要改** `'direct_path_order'` | 硬编码在 `0xa598b0`（`0x19a348c` 字面量） |
| 只让 TWorldInterface 或 TPathGroupManager 其中一个走另一套 bank | clone `#115032` → 只改那个根的 `PathDrawingManager` | 两个 root 共享同一个 manager；T-PDM-05 |
| 让 manager 的活跃列表/生命周期更好 | 需 native/DLL 侧处理，NDF 无字段 | 见 §9 |
| 新增字段 | 不行 | 严格 schema 只有 1 个字段；EXE 也只注册 1 个 |

## 9. 坑

1. **不是模块 / 不是单位子对象**：没有 `ControllerName` / `InitStage`，不进 `Modules`；T-34 及全部单位根都到不了。
2. **唯一 key 按名硬编码**：`0xa598b0` 用字面量 `'direct_path_order'` 调 `0xb48a10` → `0xb494d0` 按名查。改名 = 查不到 → `0xb48a10` 返回 0、不建 drawer（T-PDM-01）。
3. **只 append 不调用 = 不画**：全 EXE 只有 1 个 `0xb48a10` caller（用固定名）。新 key 必须另有原生/脚本调用。
4. **value 类型必须是 `TPathDrawerDescriptor`**：不能填 `TGfxDescriptorPath #115046` / `TPathStateDescriptorStraight #115045`（它们在更深层）。NDF 375 类里没有基类 `TPathDrawerDescriptor` 对象；唯一可用子类是 `TDynamicPathDrawerDescriptor`。
5. **改样式去 #115039 / #115046**，不在本类；本类只是 bank。
6. **两个 root 共享同一实例**：`#115030` 与 `#115102` 的 `PathDrawingManager` 都是 `#115032`；改 bank 两个 root 都变。想隔离就 clone manager 后只改一个根（T-PDM-05，未测）。
7. **`top=True` ≠ 无入边**：`#115032` top=True 仍有 2 条入边；`#115039` top=False 却只有 1 条。别用 top 判断是否被引用。
8. **下游共享**：`#18559` 入度 5、`#18548` 47、`#18550` 15、`#18551` 17；虽然 `#115039` 入度 1，但其内部子引用都是共享件，就地改会波及多处。
9. **无 EXE-only 隐藏字段**：EXE 只注册 `PathDrawerBank`（+0x1c）一个字段，与 schema 一致；别往 NDF 对象加未声明属性。
10. **构造清零 → 缺字段/空 map 的后果**：`0xb4a8b0` 清零 +0xc/+0x14/+0x18/+0x1c/+0x20。删 `PathDrawerBank` 或写空 MapList，运行时多半是空 map、lookup 返回 0（T-PDM-04 未测）；若加载报错说明它是必需字段。
11. **hash map 不是有序数组**：`PathDrawerBank` 运行时是 `TStringFastHashMap`；别依赖 entry 顺序。重复 key 行为未知（T-PDM-07）。
12. **`direct_path_order` 的消费者是脚本方法入口**（`CreateDirectPathOrderPathEffectWithCustomParameters`，0xa598b0），不要只凭名字就断言它只在右键移动时出现；触发时机未实测。
13. **EXE hash 不同**：rd_mod 的地址是别的构建；用行为，不要用地址。本 EXE 对应 `0xb48a10` 等。
14. **旧 TRAN 显示是 import**（DEEP_ERRATA E-001）：`TWorldInterface` 里 `World3D` 等旧显示 `TRAN[n]` 是 0x09+0xAAAAAAAA 的 IMPR import，不是 TRAN 下标；本类字段不受影响，但别照抄旧显示。
15. **句柄生命周期**：manager 只存 raw 句柄（+0x14/+0x18），析构只释放容器与 map、不逐个析构 drawer；谁销毁 auto-owned drawer、旧句柄会不会悬挂未证（rd_mod 每次 `contains()` 检查）。`0xb48a40` 还先 append 后判空（owned 保护），句柄可能已登记而被调用方丢弃。
16. **未实机验证**：本档所有“改后画面如何”都是待测推断；status=needs_test。

## 10. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | 一句话 | 判读 |
|---|---|---|
| **T-PDM-01** | 仅把 `#115032.PathDrawerBank` 的唯一 key `'direct_path_order'` 改成 `'direct_path_order_x'`（value 仍 `#115039`）；触发直连校验线。 | 线消失 → 0xb494d0 真按名查找；线仍在 → 该画面不走此 bank；加载失败 → 键被脚本/加载器绑定。对照 T-DPD-06。 |
| **T-PDM-02** | clone `#115039`→`pd_copy`（改 WaitingDuration=-2 或 Opacity=1.0；改 GfxPath 前先 clone #115046），只把 bank 的 value 从 `#115039` 换成 `pd_copy`，触发直连线。 | 画面随 `pd_copy` 变 → 查表后真用该 value 造 drawer；不变 → 有缓存/别份 descriptor。与 T-DPD-01 互证。 |
| **T-PDM-03** | append 一条 `['rd_pdm_link', @link_path]`（link_path 的样式明显不同，原 `direct_path_order` 保留），先只改 NDF、不调任何代码，触发直连线；可选再由 harness 按新名 CreatePath。 | 只 append 无新线 → 符合「全 EXE 只有 1 个固定名 caller」；harness 能按新名 CreatePath 才可能出现新线（rd_mod 先例）。 |
| **T-PDM-04** | 两变体：A 删掉 `#115032.PathDrawerBank` 字段；B 保留但设为空 MapList。触发直连线。 | 线消失 → 空 map 查不到、0xb48a10 返回 0；加载失败/崩溃 → 字段必需。 |
| **T-PDM-05** | clone `#115032`→`mgr2`（bank 里 `'direct_path_order'` 指明显不同的 clone #115039），两轮：A 只改 `#115030.PathDrawingManager`→mgr2；B 只改 `#115102.PathDrawingManager`→mgr2。每轮触发直连线。 | 只改 A 变 → 0xa598b0 经 TWorldInterface 取 manager；只改 B 变 → 经 TPathGroupManager；都不变 → 另有缓存/入口；都变 → 判读需重看。确保 mgr2 的 bank 与原件不共享。 |
| **T-PDM-06** | 把 bank 的值故意改成错误类型（`#115046` TGfxDescriptorPath 或 `#115045` TPathStateDescriptorStraight）；加载并触发直连线。 | 加载报错/崩溃 → value 类型受 `TPathDrawerDescriptor` 约束；静默不画 → 弱检查或虚调用落到别的实现。仅实验版。 |
| **T-PDM-07** | 在 `#115032.PathDrawerBank` 追加第二个 key 同为 `'direct_path_order'` 的 entry（value 指向红色 clone），触发直连线。 | 用后者/前者 → 重复 key 的语义；加载报错 → hash map 建表拒绝重复。 |

> 与 TDynamicPathDrawerDescriptor 的 T-DPD-01..07 互相补：T-DPD-* 测 `#115039` 字段的视觉语义；T-PDM-* 测 manager 的 bank 键控/值/根/类型。

## 11. 不确定项

- `0xa598b0` 的 manager 指针来自 `0x1543e70` 的上下文求值（`[ebp-0x84]`）；具体经 `TWorldInterface #115030` 还是 `TPathGroupManager #115102`（或别处缓存），未定位 → T-PDM-05。
- `TPathGroupManager #115102` 的 `PathDrawingManager`（+0x14）谁在读？其 vtable 方法未看到读 +0x14；该 pending 档要补。
- `direct_path_order` 的准确业务时机/界面（哪种右键命令、是否只在多人/回放）未实测；名字 + 调用者名是线索，不是证据。
- Python 方法表头 3 项（AddToDraw / CreateDirect... / RemoveFromDraw）已按行为归 manager（前两者操活跃 vector `0xb47d70`/`0xb4bd60`；后者唯一调 `0xb48a10`）；`Kill`/`EndThenKill`/`UpdateDirectPathOrderPath` 调 TPathDrawer vtable（不是 manager）。是否还有其它 manager 方法在表的别处未逐一确认。
- 是否还有其它硬编码 drawer key / 其它构建 / 其它 NDF 包引用 `PathDrawerBank`：本轮只扫 `everything.ndfbin` 和本 EXE；`'direct_path_order'` 字面量全 EXE 1 次，但脚本/其它包未穷举。
- 空/缺 `PathDrawerBank`、重复 key、value 类型错误时的加载/运行行为未测（T-PDM-04/06/07）。
- 运行时 `+0x10`（活跃 vector 内部）的字段名与作用；小 vector 阈值 8 只在 `0x526da0` 看到比较，完整容量策略未逐项验证。
- `0xb48a40` 先 append 句柄再因 owned 保护返回 0：被丢弃的句柄谁持有/何时销毁？manager 析构 `0xb47540` 不遍历析构 drawer；悬挂句柄风险未证。
- manager 是否参与每帧遍历/线程（rd_mod 说绘制在绘制线程）未验证；本类没看到自己的 tick 方法。
- `TPathGroupManager` 注册函数里 `ShowDebug`（`TProperty<bool, TPathGroupManager>`，vtable 0x19af710）是脚本/调试属性还是别的；它不在 NDF schema 的 4 字段、实例大小 0x24 也没有 +0x30 槽 → 留给 TPathGroupManager pending 档。
- 直接改 `#115032.PathDrawerBank` 对多人同步/存档的影响；本档只读，未测。
- `TStringFastHashMap` 迭代顺序是否被任何地方依赖：只在 0xb494d0 看到按名 lookup，没找到遍历 bank 的代码。

## 12. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）。
- `data/reports/schema_reference.json` → `TPathDrawingManager`（objects=1；1 prop `PathDrawerBank` MapList，used 1/1、fill 1.0、sample `Map[1]`、meaning_source auto-partial、unknown_tokens `['bank']`）。
- `data/schema/unit_schema/class_schema_all.json:9640-9651`（objects=1、property_count=1、PathDrawerBank MapList occurrences=1）。
- `docs/UNIT_SCHEMA.md:590`（`TPathDrawingManager | 1 | 1 | PathDrawerBank`）。
- `docs/NDF_DATA_GRAMMAR.md` §0/§1.2/§1.3（126,019 对象 / 375 类 / MapList / TableString / ObjectReference / 严格 schema）。
- `docs/modules/DEEP_ERRATA.md` E-001/E-004（0x09+0xAAAAAAAA = IMPR import；本类无 import 字段）。
- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`（旧浅层文档 grep `PathDrawingManager` / `PathDrawerBank` / `direct_path_order` 0 命中；无本类条目）。
- `docs/modules/deep/TDynamicPathDrawerDescriptor.md:10,36-55,61-69,188-197,270-274` 与 `data/modules/deep/TDynamicPathDrawerDescriptor.json`（batch34；#115032.PathDrawerBank['direct_path_order']→#115039；EXE wrapper 链与字段）。
- `docs/modules/deep/TGfxDescriptorPath.md:10,142,178-182,210-216,251-252`（#115046 直连校验曲率路径与闭包）。
- `docs/modules/deep/THelperVisibility.md:121-123,142-143,168-177,228`（#115030/#115102 两 root、#18559 五入边）。
- `docs/modules/deep/TViewVariantDescriptor.md:107`（#115046→#115048→Calque_Chemins）。
- `archive/research/rd_mod-src/fpv.md:305,315,323,328`（原生 TPathDrawingManager 按名创建 TDynamicPathDrawer；追加 rd_fpv_link；有效句柄）。
- `archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py:313-325`（clone #115045/#115046/#115039；bank.append(['rd_fpv_link', ref(link_path)])）。
- `archive/research/rd_mod-src/development/tools/runtime/fpv/native_link.h:29-32,79-88`（manager+0x14/+0x18；共享窄字符串 4E6B00；CreatePath 0xB44C40）。
- `archive/research/rd_mod-src/development/tools/runtime/datalink/build_data.py:14-20`（追加 `'rd_datalink_drop'`）。
- `archive/research/rd_mod-src/development/docs/FPV.md:90`（另一 EXE hash；地址不可直接移植）。
- `archive/shelved/reverse_engineering/re_rtti.txt:6620,7466-7497`（TPathDrawingManager RTTI、TPropertyFastAndDumbReadWriteField<TStringFastHashMap<TEugString, refptr<TPathDrawerDescriptor>>>、`TProperty<bool,TPathGroupManager>` 等）。
- `archive/shelved/bigmek_data/schema/component_audit.json:6946` 一带（count=1、sample 115032、prop_count=1、documented_props=0、missing `PathDrawerBank`）。
- `data/orig/WarGame3.exe.orig` 只读反汇编（SHA-256 fe70e785…；0xb48360 工厂、0xb4a8b0 ctor、0xb4ba00 字段注册、vtable 0x19af270、0xb494d0 查表、0xb48a10/0xb48a40 创建、0xa598b0 调用者、0x1db2be0 Python 绑定表）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` 等（grep path / drawer / PathDrawerBank / direct_path_order 0 命中；查过但无）。
- web_search 2026-12-22：`TPathDrawingManager` / `PathDrawerBank` / `direct_path_order` — 无相关技术命中。
