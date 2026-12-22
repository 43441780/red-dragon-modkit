# TWargameIALogicAccesser — 战争游戏 AI 逻辑访问器（InGame / Strategic / ShowRoom 三模式）

> **状态**：`needs_test` · **置信度**：`推测`（结构、计数、引用、IMPR 解析、RTTI、类注册、字段偏移、单例与消费者链 **确定**；模式枚举的命名、运行时可见效果、修改后果 **未实测**）
> **档案**：[TWargameIALogicAccesser.json](../../../data/modules/deep/TWargameIALogicAccesser.json) · 2026-12-22 · `deep-ialogicaccesser`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top）全量只读复核；VFS 12,093 个 `.ndfbin` 全解压扫描（0 错误）；11 个历史 `data/orig/_ndfL_*.orig` 包；`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；imagebase `0x400000`）只读 pefile + capstone 5.0.7 + `re_xrefs.pkl`。**未启动游戏、未改 NDF；`tests` 全部 `not_run`；只写了本档案 JSON + MD 两个文件。**
> **勘误口径**：`0x09+0xAAAAAAAA` 是 **IMPR import**，不是 TRAN 下标（[DEEP_ERRATA](../DEEP_ERRATA.md) E-001/E-004）。本类自身没有这类字段，但三个子对象各有一条 `LogicManagerHandler` import，必须按 IMPR 读。旧工具显示的 `TRAN[299/300/301]` 分别为 `MouseCursorAnimationPointerSelectionGreen/Red/Yellow`，全是误读。

## 0. 一句话

**`TWargameIALogicAccesser`（class_id 319，唯一 top-level 单例 `#115156`）是 Wargame 侧「IA 逻辑→3D」三套桥（InGame / Strategic / ShowRoom）的访问器：只声明 3 个 ObjectReference，分别指向三个各只持一条 IMPR import 的 `TWargame*LogicIATo3D`；EXE 中它是 `TSingleton`（全局 `0x204BA1C`），`TGameplayServices` 构造时调 `0x1315750` 按当前模式三选一，写入 `TCurrentGameplayLogicIATo3DManager`（全局 `0x20327A8` 的 `+0x10`），再由 44 处引用分发给各族 IA→3D 同步项 / 结算显示对象；NDF 里 0 入边、无 EXPR、不在 T-34 闭包。**

| 项目 | 全库复核结果 |
|---|---:|
| 实例 | **1**：`#115156`（class_id **319**，top=True） |
| 类计数 | 与 144 个类并列 1 实例；231 个类实例更多 → **并列第 232 / 375** |
| 声明属性 | **3**：`InGameLogicIATo3D`(1753)、`StrategicLogicIATo3D`(1754)、`ShowRoomLogicIATo3D`(1755) |
| 填充 | **3 / 3**（100%），全部 ObjectReference，无其它属性 |
| 出边 / 入边 | **3 / 0**（ObjectReference；全库 126,019 对象递归扫描） |
| EXPR 导出 | **0**（15,874 条 EXPR 无本类 / 三个子对象） |
| top-level | **1 / 1**（True；TOPO 0 基第 24,688 / 1 基 24,689 / 30,258） |
| 对象字节 / 偏移 | **68 B** @ 解压数据 **17,391,171**（`0x1095E43`），至 17,391,238 |
| 全 VFS | 12,093 个 `.ndfbin` → 仅 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类 |
| T-34-85M `#19914` 可达 | **0**（闭包 295 对象 / 107 类，不含本类及三个子对象） |
| EXE 运行时 | `TSingleton` 单例 `0x204BA1C`；`TGameplayServices` ctor → `0x1315750` 三选一 → `TCurrentGameplayLogicIATo3DManager` (`0x20327A8`+0x10) |

---

## 1. 数据面：唯一实例与全部字节

### 1.1 类与唯一实例

- CLAS index **319**；唯一实例 `#115156`，`top=True`，无名称字段（没有 `_ShortDatabaseName` / `ClassNameForDebug` / `ControllerName`），不是模块描述符。
- RTTI（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L13981–L13985）：`TWargameIALogicAccesser@Wargame@Eugen` 与 `TSingleton<TWargameIALogicAccesser>::Meta`；类层级解析为
  `TWargameIALogicAccesser : TBaseClass : TAbstractBaseClass : … : TSingleton<TWargameIALogicAccesser>::Meta : TSingletonBase`。
- 它不是 `TModuleDescriptor`、不在任何单位的 `Modules` 里；不在 `data/editor/project.json`、不在 `/unit`。
- 唯一声明属性共 3 个，全部 1/1 填充，全部是 `ObjectReference`；对象内没有任何数字、文字、布尔、List、TableString。

### 1.2 字段、偏移与原始字节

三个字段在 native 中的偏移由 EXE 字段注册 `0x1340F50` 给出：`0x1C` InGame、`0x20` Strategic、`0x24` ShowRoom。**注意顺序**：`data/reports/schema_reference.json` 的 `props` 数组按字母排成 InGame → ShowRoom → Strategic，而 NDF 数据 / EXE 字段注册是 InGame → Strategic → ShowRoom。写字节不要按 schema 列表下标。

| 字段 | prop_id | native 偏移 | 数据值（object_id, class_id） | OREF object-id 偏移 | 类型 |
|---|---:|---:|---|---:|---|
| `InGameLogicIATo3D` | 1753 | `0x1C` | (#115157, 320) → `TWargameInGameLogicIATo3D` | 17,391,187 (`0x1095E53`) | ObjectReference |
| `StrategicLogicIATo3D` | 1754 | `0x20` | (#115158, 321) → `TWargameStrategicLogicIATo3D` | 17,391,207 (`0x1095E67`) | ObjectReference |
| `ShowRoomLogicIATo3D` | 1755 | `0x24` | (#115159, 322) → `TWargameShowRoomLogicIATo3D` | 17,391,227 (`0x1095E7B`) | ObjectReference |

`#115156` 的 68 B（解压偏移 `0x1095E43`）：

```text
3f 01 00 00   class_id = 319 (TWargameIALogicAccesser)
d9 06 00 00   prop 1753 InGameLogicIATo3D
09 00 00 00   value type = 0x09 Reference
bb bb bb bb   ObjectReference marker
d5 c1 01 00   object_id = 115157
40 01 00 00   class_id  = 320 (TWargameInGameLogicIATo3D)
da 06 00 00   prop 1754 StrategicLogicIATo3D
09 00 00 00   bb bb bb bb  d6 c1 01 00 (115158)  41 01 00 00 (321)
db 06 00 00   prop 1755 ShowRoomLogicIATo3D
09 00 00 00   bb bb bb bb  d7 c1 01 00 (115159)  42 01 00 00 (322)
ab ab ab ab   END_MARK
```

三个子对象紧接其后、`top=False`，各 24 B：

| id | class | 偏移 | 24 B 十六进制 |
|---:|---|---:|---|
| 115157 | `TWargameInGameLogicIATo3D` (320) | 17,391,239 (`0x1095E87`) | `40 01 00 00 dc 06 00 00 09 00 00 00 aa aa aa aa 2b 01 00 00 ab ab ab ab` |
| 115158 | `TWargameStrategicLogicIATo3D` (321) | 17,391,263 (`0x1095E9F`) | `41 01 00 00 dd 06 00 00 09 00 00 00 aa aa aa aa 2c 01 00 00 ab ab ab ab` |
| 115159 | `TWargameShowRoomLogicIATo3D` (322) | 17,391,287 (`0x1095EB7`) | `42 01 00 00 de 06 00 00 09 00 00 00 aa aa aa aa 2d 01 00 00 ab ab ab ab` |

每个子对象只有 1 个属性：`LogicManagerHandler`（prop 1756/1757/1758），raw import slot 299/300/301，u32 值分别位于 17,391,255 (`0x1095E97`) / 17,391,279 (`0x1095EAF`) / 17,391,303 (`0x1095EC7`)。后面的 `#115160 TModernWarfareUnitRatioDescriptor` 从 17,391,311 开始。

邻接（[TTypeListForPlane.md](TTypeListForPlane.md) L84）：前邻 `#115155 TTypeListForPlane`（94 B）、`#115154 TSelectionDisplayOrderWargame`（460 B）；后邻 `#115160 TModernWarfareUnitRatioDescriptor`。`#115155` 的闭包不含本类，两者无引用边。

### 1.3 三个子对象与 IMPR（E-001）

**这三个 `LogicManagerHandler` 都不是 TRAN 下标。** 原始字节是 `09 00 00 00 aa aa aa aa 2b 01 00 00`（例 `#115157` 的 `0x2b010000 = 299`）。用 `everything.ndfbin` 的 IMPR ReferenceTree 解析（节点 `token,slot,childCount` 三个 u32；`slot != 0xFFFFFFFF` 时记 `imp[slot]`）得到：

| 子对象 | 属性 / prop_id | import slot | IMPR 路径 | 落点（`pc\ndf\patchable\ui\logicmanagers.ndfbin`） |
|---|---|---:|---|---|
| `#115157 TWargameInGameLogicIATo3D` | `LogicManagerHandler` / 1756 | **299** | `$/UI/LogicManagers/InGameLogicManagerHandler` | EXPR 0 → **#0 `TWargameInGameLogicManagerHandler`** |
| `#115158 TWargameStrategicLogicIATo3D` | `LogicManagerHandler` / 1757 | **300** | `$/UI/LogicManagers/StrategicLogicManagerHandler` | EXPR 5 → **#5 `TWargameStrategicLogicManagerHandler`** |
| `#115159 TWargameShowRoomLogicIATo3D` | `LogicManagerHandler` / 1758 | **301** | `$/UI/LogicManagers/ShowRoomLogicManagerHandler` | EXPR 3 → **#3 `TWargameShowRoomLogicManagerHandler`** |

- 三个 slot 在 `everything.ndfbin` 的全部 `0x09+0xAAAAAAAA` 字段中各只用 **1 次**（就是这三个子对象）；旧工具把它当 `n.trans[slot]` 读出来的名字是 `MouseCursorAnimationPointerSelectionGreen` / `…Red` / `…Yellow`，与语义无关，不能据此写回。
- `resolved` 的落点可用 `logicmanagers.ndfbin` 的 EXPR 自证：EXPR 0/1/3/5 分别为 `$/UI/LogicManagers/InGameLogicManagerHandler`、`OutGameLogicManagerHandler`、`ShowRoomLogicManagerHandler`、`StrategicLogicManagerHandler`，对象 id 依次 0/1/3/5。
- 文件名 `logicmanagers.ndfbin`（587 B，6 类 / 6 对象 / 6 top / 4 EXPR）是 UI 层的。不要只搜 everything.ndfbin 就以为 import 没落点。

### 1.4 引用图、EXPR、闭包、VFS、共享

- **入边 0**：对 126,019 个对象全部属性（含 `T_LIST` / `T_MAPLIST` / `T_MAP` 的 key+value 递归）扫描，无对象指向 `#115156`；三个子对象 `#115157/#115158/#115159` 的入边各 1 条、唯一来源都是 `#115156`（无其他 NDF 持有者）。
- **出边 3**：就是上表三个 OREF；没有任何标量或其它引用。
- **EXPR 0**：`#115156` 及 3 个子对象都不在 15,874 条 EXPR 中。没有 `_ShortDatabaseName`、没有 `ClassNameForDebug`。
- **T-34**：从 `#19914 Unit_T34_85M` 起 OREF BFS（含所有容器）得 295 对象 / 107 类，不含 `#115156` 及三个子对象；`/unit` 不可达。
- **全 VFS**：12,093 个 `.ndfbin` 全部解压解析 0 错误，仅 `pc\ndf\patchable\gfx\everything.ndfbin` 的 `classes` 含本类（1 实例）；解压数据里 `TWargameIALogicAccesser` 字节串出现 1 次。
- **共享**：本类唯一实例；子对象在 NDF 层不被共享。共享的是 **import 路径目标**——同一批 `$/UI/LogicManagers/*ManagerHandler` 路径也被 `managers.ndfbin` 的三个 UI 管理器入口导入（见 §2.2）。`logicmanagers.ndfbin` 内 `#1` (`OutGameLogicManagerHandler`) 被 `#0/#3/#5` 共享（入边 3）、`#1 → #2`、`#5 → #4`。

### 1.5 11 个历史 NDF 层

把 `data/orig/_ndfL_*.orig`（edat v2）逐个打开、读其中 `everything.ndfbin`：**11 个版本全部有本类 1 实例 / 3 字段**（InGame/Strategic/ShowRoom → 三个连续 id 的 `TWargame*LogicIATo3D`），无缺字段。object id 与 import slot 随版本变：

| build | accesser id | 三个子 id | import slots |
|---|---:|---|---|
| 48574 / 49125 / 49964 | 104563 | 104564–104566 | 296 / 297 / 298 |
| 58710 | 109635 | 109636–109638 | 297 / 298 / 299 |
| 59095 | 109836 | 109837–109839 | 297 / 298 / 299 |
| 59638 / 68335 / 72352 / 116084 | 109838 | 109839–109841 | 297 / 298 / 299 |
| 130278 / 131544 | 115156 | 115157–115159 | 299 / 300 / 301 |

抽查 48574 的 IMPR 296/297/298 → 仍是同样的三条 `$/UI/LogicManagers/*LogicManagerHandler` 路径。**slot 数字不是稳定语义**；写工具时按 IMPR 路径解析，切勿硬编码 299–301。

---

## 2. 跨文件链：UI `logicmanagers` 与 `managers`

### 2.1 `logicmanagers.ndfbin`（587 B；6 类 6 对象）

| 对象 | 类 | 字段（raw） |
|---:|---|---|
| #0 | `TWargameInGameLogicManagerHandler` | `OutGameLogicManagerHandler` OREF → #1 |
| #1 | `TWargameOutGameLogicManagerHandler` | `OutGameLogicResources` OREF → #2 |
| #2 | `TWargameOutGameLogicResources` | 0 属性 |
| #3 | `TWargameShowRoomLogicManagerHandler` | `OutGameLogicManagerHandler` OREF → #1 |
| #4 | `TUIModernWarfareStrategicWorldLogicResources` | `StartDateAsString` TableString[0] = `11/09/2001 06:00`；`AreaManagerProxy` IMPR[0]；`MoveOrderManagerProxy` IMPR[1]；`ReinforcementArrowManagerProxy` IMPR[2] |
| #5 | `TWargameStrategicLogicManagerHandler` | `OutGameLogicManagerHandler` OREF → #1；`WorldLogicResources` OREF → #4 |

- 该文件 IMPR 0/1/2 = `$/M3D/Scene/CampagneDynamiqueZoneManagerProxy`、`…MoveOrderManagerProxy`、`…ReinforcementArrowManagerProxy`（三个战略代理，详细落点见 [TStrategicMapZoneManagerDescriptor_MW.md](TStrategicMapZoneManagerDescriptor_MW.md) §4）。
- 该文件 OREF 入边：`#1 ← #0/#3/#5`（3 条），`#2 ← #1`，`#4 ← #5`。
- 文件内 EXPR：0→#0、1→#1、3→#3、5→#5（#2/#4 无 EXPR）。我们三个 import 正是落到 0/5/3。

### 2.2 `managers.ndfbin` 的并行入口（同路径，不是 OREF）

`pc\ndf\patchable\ui\managers.ndfbin`（568 B，4 类 / 4 对象）里，UI 管理器也 import 同一批 handler 路径：

| UI 管理器对象 | 字段 | import slot → 路径 |
|---|---|---:|
| #0 `TUIWargame2InGameManagerHandler` | `InGameLogicManagerHandler` | IMPR[1] → `$/UI/LogicManagers/InGameLogicManagerHandler` |
| #2 `TUIWargame2ShowRoomManagerHandler` | `ShowRoomLogicManagerHandler` | IMPR[5] → `$/UI/LogicManagers/ShowRoomLogicManagerHandler` |
| #3 `TUIWargameStrategicManagerHandler` | `StrategicLogicManagerHandler` | IMPR[8] → `$/UI/LogicManagers/StrategicLogicManagerHandler` |

所以同一条 UI handler 路径有两条入口：① 我们的 `TWargameIALogicAccesser → TWargame*LogicIATo3D → LogicManagerHandler`；② `TUIWargame2*ManagerHandler → *LogicManagerHandler`。这与 [TInterfaceInGameResources.md](TInterfaceInGameResources.md) L114–L115、L183 记录的 InGame 链一致（`/UI/Managers/InGameManagerHandler` 的 `InGameLogicManagerHandler` 也到 `logicmanagers #0`）。

```text
#115141 TInterfaceInGameResources            #115156 TWargameIALogicAccesser
  └─ UIWargame2InGameManagerHandler (IMPR 296)   ├─ InGameLogicIATo3D → #115157 ─ LogicManagerHandler (IMPR 299) ┐
       └─ managers.ndfbin #0                       ├─ StrategicLogicIATo3D → #115158 ─ (IMPR 300) ┐             │
            └─ InGameLogicManagerHandler (IMPR 1) ─┴───────────────────────────────┐              │             ├→ logicmanagers.ndfbin
                                                                                    ├→ #5 StrategicLogicManagerHandler
                                       managers.ndfbin #0/#2/#3 也直接 import ─────┴→ #0/#5/#3（同一个 handler 路径）
```

### 2.3 运行时怎么用三座桥（EXE 静态，先给结论）

EXE 里的 `TWargameIALogicAccesser` 是一个 `TSingleton`（`0x204BA1C`）。`TGameplayServices@IA@Eugen` 的构造函数（`0xAaf170`，vtable `0x19A95A0`，同时写 `[0x202CFA8]=this`）在 `0xAaf3F4` 调用选择函数 **`0x1315750`**；它从访问器单例的三字段中选一个，传进 `TCurrentGameplayLogicIATo3DManager` 的构造函数 **`0x1315220`**。该 manager 是单例（`0x20327A8`，`0x14` 字节，vtable `0x1A1FE44`），把选中的 `TCommonGameplayLogicIATo3D*` 存在 **`+0x10`**。此后 `.text` 里 **44 处** 读取 `0x20327A8`，多数把 `[0x20327A8+0x10]` 传进各类 IA→3D 同步项 / 显示对象的构造函数。

选择函数（`0x1315750`）的静态控制流：

```text
esi = [0x202A8F0] + 0x54          ; TLaunchMapHelper 单例的当前上下文指针（可能为 0）
bl  = 0xE6DCE0()                  ; = (0xE6D610() == 11)
if esi != 0:
    enum = 0x90C250(0x90C460(esi, key))     ; 0..3 的枚举
    enum == 2        → push [0x204BA1C + 0x20]   ; StrategicLogicIATo3D
    enum ∈ {0,1,3}   → push [0x204BA1C + 0x1C]   ; InGameLogicIATo3D
    enum > 3         → fallback
fallback:
    bl != 0          → push [0x204BA1C + 0x24]   ; ShowRoomLogicIATo3D
    bl == 0          → push [0x204BA1C + 0x1C]   ; InGameLogicIATo3D
then: new 0x14 → 0x1315220(selected) ; [0x20327A8] = this ; [+0x10] = selected
```

- 三选一的三条读取指令：`0x1315816`（+0x20）、`0x1315847`（+0x24）、`0x131585D`（+0x1C）。
- 跳表 `0x1315880` = `[0x13157D4, 0x13157D4, 0x13157F4, 0x13157D4]`（下标 2 → `0x13157F4` = Strategic）。
- `TLaunchMapHelper` 单例 `0x202A8F0` 由 ctor `0xE698B0` 写（vtable `0x19DE830`）。
- `0xE6D610()` 是另一套状态枚举（`0xE6DCE0()` 只判是否 ==11）。
- **这整套只有 1 个静态调用点**（`re_xrefs.pkl` 中 `0x1315750` 唯一 caller 是 `0xAaf3F4`）。`TGameplayServices` 是否每局重建，是 open question。

### 2.4 下游消费者（直接字段读 + 44 处全局引用）

**直接读访问器三字段的 8 个点**（不经 `0x20327A8`，`re_xrefs` + `0x204BA1C` imm32 扫描）：

| 指令 | 读 | 去向 |
|---|---|---|
| `0xBBA8C6` | +0x1C InGame | push 给 `0xBFF710` = `TWargameEndGameScreenStrategicDisconnectDisplayer` ctor |
| `0xBBA9EC` | +0x1C InGame | push 给 `0xBFF2E0` = `TWargameEndGameScreenSoloDisplayer` ctor |
| `0xC12031` | +0x20 Strategic | push 给 `0xBFF710`；bool = (`0x90C250` 返回枚举 == edi) |
| `0xC13AB0` | +0x20 Strategic | → IATo3D vtable+0x28 取 handler → `call 0x56C140` 取 handler+0xC → 再虚调用链 |
| `0xC1CCCE` | +0x1C InGame | push 给 `0xBFF710`；bool = (`0x90C250` 返回 == edi) |
| `0x11C5765` | +0x1C InGame | → handler → handler vtable+0x28 → +8 → +4 链（函数 0x11C5720） |
| `0x121A1AD` | +0x1C InGame | → handler 链；前置 `cmp [obj+0x14],5` |
| `0x12A2FFF` | +0x20 Strategic | → handler 链；前置状态 ==9 的条件（函数 0x12A2EA0） |

**`0x20327A8` 的 44 处引用**里，可见的消费者（ctor 传 `[global+0x10]`，vtable 用于定名）：

| 调用点 | 构造的类 | vtable |
|---|---|---|
| `0xA65B54` → `0x1319640` | `TCommonInGameAlliancesRelationsLogicIATo3D` | `0x1A2027C` |
| `0xAA0B06` → `0x1354230` | `TModernWarfareInGameMinimapFlareIATo3D` | `0x1A22294` |
| `0xAA0C6E` / `0xAA0D10` → `0x1314AB0` | `TCommonGamePhaseManagerLogicIATo3D` | `0x1A1FD2C` |
| `0xAB264E` → `0x1314BB0` | `TCommonGameplayGameplayServicesLogicIATo3D` | `0x1A1FD4C` |
| `0xAFEB1E` → `0x1317DC0` | `TNotifyCreateDestroyMainThreadUnitLogic` | `0x1A200D8` |
| `0xB0702E` → `0x1317F30` | `TUnitIsInWorldMainThreadUnitLogic` | `0x1A200F8` |
| `0xB2DE09` → `0x1315E90` | `TCommonGameplayNetworkActionManagerLogicIATo3D` | `0x1A1FEF4` |
| `0xB54658` → `0x1315F60` | `TCommonGameplayReplayLogicIATo3D` | `0x1A1FF3C` |

这些 ctor 的前缀相同：`call 0x5891F0`（`TSynchronisationItem` 基座）→ vtable `0x1950AFC`（`TSynchronisationItemImpl<…ListForIA…>`）→ 各自派生 vtable。也就是说：**取出的 `TCommonGameplayLogicIATo3D*` 被注入 IA→3D 同步队列的各个 item / 结算显示对象**。这就是「LogicIATo3D」名字的实义：IA（Eugen 的 gameplay 逻辑命名空间 `@IA@Eugen`）→ 3D 的桥对象。

---

## 3. EXE 静态细节：类、单例、字段、vtables

### 3.1 RTTI 与类注册

- RTTI 名：`TWargameIALogicAccesser@Wargame@Eugen`（`re_rtti.txt` L13984）＋ `TSingleton<TWargameIALogicAccesser>::Meta`（L13985）。
- 三个子类：L13981 `TWargameInGameLogicIATo3D`、L13982 `TWargameShowRoomLogicIATo3D`、L13983 `TWargameStrategicLogicIATo3D`；基类 L13850 `TCommonGameplayLogicIATo3D`；`TCurrentGameplayLogicIATo3DManager` L13852。
- 类注册（`0x1328880`）：`push 0; push 0x28; push 0x1A21474 ('TWargameIALogicAccesser'); push 0x1333BD0 (factory); push [0x2011CD4] (TBaseClass); mov ecx,eax; call 0x54F140`。`[0x2060D98]` 存类描述对象。类名串 VA `0x1A21474`，xref 唯一 `0x13288E3`。
- 工厂 `0x1333BD0`：`alloc 0x28` → `call 0x54EC90`（基类构造）→ `[+0xC]=0x1A21340`、`[+0x10..+0x18]=0` → **`mov [0x204BA1C], edi`（单例）** → `call 0x5179F0` → `[+0]=0x1A21348`、`[+0xC]=0x1A21374` → `[+0x1C/+0x20/+0x24]=0`。
- vtable：`0x1A21348` + 副表 `0x1A21374`（`TSingleton` meta 多继承）；两表的 RTTI 都是 `TWargameIALogicAccesser`。
- 三个子类：各自 `alloc 0x10`，factory 分别为 `0x1333CA0` (InGame)、`0x1334100` (Strategic)、`0x1334000` (ShowRoom)；构造后 `[obj]=0x1A2137C / 0x1A213BC / 0x1A21438`，`[obj+0xC]=0`。三个 vtable 的 **slot 10（vtable+0x28）都是 `0x56C140`（`mov eax,[ecx+0xC]; ret`，即 `LogicManagerHandler` 的 getter）**。

| 子类 | class desc global | 注册函数 | factory | vtable | 字段注册 |
|---|---:|---|---:|---|---|
| `TWargameInGameLogicIATo3D` | `0x2060D9C` | `0x1328930` | `0x1333CA0` | `0x1A2137C` | `0x1340FB0`（offset 0xC, name 0x1A21530） |
| `TWargameStrategicLogicIATo3D` | `0x2060DA0` | `0x1328EB0` | `0x1334100` | `0x1A213BC` | `0x13410E0`（offset 0xC, name 0x1A21530） |
| `TWargameShowRoomLogicIATo3D` | `0x2060DA8` | `0x1328D50` | `0x1334000` | `0x1A21438` | `0x13410B0`（offset 0xC, name 0x1A21530） |

### 3.2 字段注册

`0x1340F50`：

```text
p = dword [0x2060D98]                       ; TWargameIALogicAccesser 类描述
build 0x131B1E0(0x1A2148C 'InGameLogicIATo3D', 0x1C, 0)   → 0x5658A0(p, prop)
build 0x131B360(0x1A214A0 'StrategicLogicIATo3D', 0x20, 0) → 0x5658A0(p, prop)
build 0x131B2E0(0x1A214B8 'ShowRoomLogicIATo3D', 0x24, 0) → 0x5658A0(p, prop)
```

- 字段类型 trait：`TPropertyFastAndDumbReadWriteField<refptr<TWargame*LogicIATo3D>>`（RTTI：`0x1FA8DC8` InGame / `0x1FA8E48` Strategic / `0x1FA8EC8` ShowRoom）。
- 字段名 xref：`0x1340F5B`（InGame）/ `0x1340F74`（Strategic）/ `0x1340F8D`（ShowRoom），全部落在 `0x1340F50`。
- 因此 3 个 native 偏移 0x1C/0x20/0x24 是**确定**的，不是仅按属性顺序猜的。

### 3.3 `LogicManagerHandler` 的 import 及 UI handler 名

- 三个子类的 `LogicManagerHandler` 字段 offset `+0xC`、schema 类型显示 `TransTableReference`（旧读法），真实物理结构是 `09 00 00 00 aa aa aa aa <slot>`；IMPR 解析见 §1.3。所有三个子类的 `+0x0C` slot 10 都是 `0x56C140`（getter）。
- `logicmanagers.ndfbin` 的 EXPR 0/5/3 对象 id = 0/5/3，与 IMPR 路径对得上（见 §2.1）。
- RTTI 层级：`TWargameInGameLogicManagerHandler : TWargameGameplayLogicManagerHandler : TCommonGameplayLogicManagerHandler : TBaseClass`；`TWargameShowRoomLogicManagerHandler` 与 `TWargameStrategicLogicManagerHandler` 同父；`TWargameOutGameLogicManagerHandler : TCommonOutGameLogicManagerHandler : TBaseClass`。vtable：InGame handler `0x1A214E8`、OutGame `0x1A210EC`、ShowRoom `0x1A21408`、Gameplay `0x1A210AC`。InGame/ShowRoom handler 的 slot 10 = `0x5146F0`（`mov eax,[ecx+0x10]; ret`）；OutGame handler 的 slot 10 = `0x56C140`（`[ecx+0xC]`）。
- 这些 UI manager 的完整行为不在本类里（只有名称/字段/类型）；见 open_questions。

### 3.4 别的数字（证据备查）

- 类名串 xref 只有 1 条（类注册，`0x13288E3`）；字段名 xref 各 1 条（InGame `0x1340F5B`、Strategic `0x1340F74`、ShowRoom `0x1340F8D`）；三个子类名串 xref 各 1 条（注册）。
- `TWargameIALogicAccesser` 单例 `[0x204BA1C]` 的 imm32 命中 **16 条**：1 ctor 写、4 单例生命周期/清理（`0x13239BC`、`0x13239DD`、`0x132452F`、`0x1324550`）、11 字段读（选择函数 3 + 直接 8）。
- `TCurrentGameplayLogicIATo3DManager` 单例 `[0x20327A8]` 的 imm32 命中 **44 条**（含 ctor 与消费者）。

---

## 4. 它不是什么

- **不是单位模块**：没有 `ControllerName`、不是 `TModuleDescriptor`、不在 `Modules`、不在 `/unit`、不在 `data/editor/project.json`、不在 T-34 闭包。
- **不是枚举词表**：无 `Values`、无 TableString、无 EXPR 名。
- **不是资源访问器**：不要和 `TWargameResourcesAccesser`（class_id 8，0 属性，对象 #20，`TModernWarfareResourcesAccesser` 也无关）混；两者名字里都有 Accesser，但本类全是 ObjectReference 到 IA→3D 桥。
- **不是 UI handler 本体**：`TWargameInGameLogicManagerHandler` 等是 UI 层 `logicmanagers.ndfbin` 对象，由 import 路径指向；本类是 Wargame 层的访问器。
- **不是三个子类**：`TWargameInGameLogicIATo3D` 等各只有 1 个 `LogicManagerHandler`；本类是持有三个子对象引用的唯一 accesser。
- **不是 TInterfaceInGameResources**：后者是独立的 3 import 的 UI 资源接线对象（`#115141`），只是共享同样的 InGameLogicManagerHandler 路径。

---

## 5. 怎么用 / 怎么改

### 5.1 只读

```powershell
python core\ndf_explore.py class-objs TWargameIALogicAccesser
python core\ndf_explore.py object 115156 --depth 1
python core\ndf_explore.py object 115157 --depth 1
```

- `object 115156` 显示三条 OREF。
- `object 115157` 会把 `LogicManagerHandler` 显示成 `TransTableReference TRAN[299] MouseCursorAnimationPointerSelectionGreen` —— 这是 E-001 的旧显示。正确读法是 §1.3 的 IMPR 表（299=InGameLogicManagerHandler）。
- `schema_reference.json` 的 3 个属性名与 type/fill 可直接用；注意其 props 数组顺序是 InGame/ShowRoom/Strategic，而 native 是 InGame/Strategic/ShowRoom。

### 5.2 做实验的最小改动（均在备份后进行）

| 动作 | 位置 / 字节 | 说明 |
|---|---|---|
| 改 InGame 的 handler | `#115157` 解压偏移 **17,391,255**（`0x1095E97`）u32 299 → 300/301 | 保持 `09 00 00 00 aa aa aa aa` 结构；300=StrategicLogicManagerHandler、301=ShowRoomLogicManagerHandler；slot 300/301 在 everything 已被其它对象用，没关系（IMPR 是共享的） |
| 改 Strategic 的 handler | `#115158` 解压偏移 **17,391,279**（`0x1095EAF`）u32 300 | 同上 |
| 改 ShowRoom 的 handler | `#115159` 解压偏移 **17,391,303**（`0x1095EC7`）u32 301 | 同上 |
| 改 InGame 的 OREF | `#115156` 解压偏移 **17,391,187**（`0x1095E53`）u32 oid；+4 字节 class_id | 建议只做错配实验（如 115157→115158，class 也相应 320→321?）；同 class 同模式的第二目标不存在 |
| 改 Strategic 的 OREF | 17,391,207（`0x1095E67`） | 同上 |
| 改 ShowRoom 的 OREF | 17,391,227（`0x1095E7B`） | 同上 |

- **不要**改 `logicmanagers.ndfbin` 里共享的 `#1`（OutGame handler）/ `#2`（资源），也不要改 `managers.ndfbin` 的 3 条并行 import —— 那会影响 UI 管理器入口或三种模式。
- **不要** clone 本类。它是 `TSingleton`，ctor 把 `[0x204BA1C]` 写成 this；多实例时谁生效取决于构造顺序。唯一实例是 top-level，直接改它。
- **不要**把 slot 当成 TRAN 下标；也不要在 NDF 里找 `$/GFX/Everything/TWargameIALogicAccesser`（不存在）。

### 5.3 原生层的“怎么用”

这些字段不是给 Lua / NDF 脚本直接读的公开接口；它们在 C++ 里通过 `[0x204BA1C]` 单例直接取。若你想确认当前模式选的是哪套桥，**只读调试** `[0x20327A8]+0x10`（当前 `TCommonGameplayLogicIATo3D*`）；它在 `TGameplayServices` 构造后的值来自 `0x1315750`。选择发生只有静态一个调用点，所以“改字段后要重新进哪个场景”取决于 `TGameplayServices` 的生命周期（见 open_questions / IALA-T1）。

---

## 6. 坑

1. **IMPR ≠ TRAN**：`0x09+0xAAAAAAAA` 是 import；`n.trans[299..301]` 的鼠标光标名是错觉。改 import 必须保留 `u32 0x09 + u32 0xAAAAAAAA + u32 slot`。
2. **slot / 对象 id 随 build 变**：48574–49964 是 296–298，58710–116084 是 297–299，130278/131544 是 299–301；对象 id 也变（104563 → 109635 → 109836 → 109838 → 115156）。写工具要按类名/IMPR 路径解析。
3. **schema 属性顺序 ≠ 数据顺序**：`schema_reference.json` 的 props 是 InGame → ShowRoom → Strategic（字母序）；native 偏移是 InGame 0x1C → Strategic 0x20 → ShowRoom 0x24；不要用数组下标推偏移。
4. **唯一 singleton**：`TSingleton` 的 ctor 写 `[0x204BA1C]=this`；clone 无意义、还可能影响构造顺序。
5. **没有名称/EXPR**：无 `_ShortDatabaseName`、无 `ClassNameForDebug`、不在 EXPR；按类名 319 / object 115156 找，不要按 `$/...` 路径找。
6. **不在单位图**：0 入边/0 出到单位；不要试图挂进 Modules 或单位字段；`/unit` 看不到它。
7. **别改共享下游**：`logicmanagers.ndfbin` 的 `#1` / `#2` 共享、`managers.ndfbin` 同路径；改这些不是只影响本类。
8. **别混类**：`TWargameResourcesAccesser`、`TModernWarfareResourcesAccesser`、`TInterfaceInGameResources`；以及三个 `TWargame*LogicIATo3D` 子类本身。
9. **运行时 3D 消费是异步的**：IATo3D 被塞进 `TSynchronisationItemImpl<…ListForIA…>` 派生对象；不能只看构造瞬间的字段，要看同步队列（open question）。
10. **地址是 Build 131544 的**：用 `re_xrefs.pkl` 的 VA 口径；imagebase `0x400000`、`.text` file offset→VA 差 `0x400C00`。历史 build 不同。

---

## 7. 测试规格（全部 `not_run`）

### IALA-T1-mode-selection-trace — 不改 NDF，只读调试

在 `0x1315750`、`0x1315220`、`0x1333CA0/0x1334100/0x1334000` 设断点，读 `[0x204BA1C+0x1c/0x20/0x24]` 与 `[0x20327A8+0x10]`，并记录 `0xE6D610()`、`0x90C250()` 的返回值。依次进入 (a) 主菜单→军械库 ShowRoom、(b) 局内遭遇战/战术战、(c) Army General 战略战役（若有）。
判读：ShowRoom→+0x24、InGame→+0x1C、枚举==2→+0x20 且每次 [0x20327A8+0x10] 跟着变，则确认三模式绑定；若只写一次或始终同一指针，则当前桥只在 TGameplayServices ctor 时定一次。

### IALA-T2-ingame-import-swap — 改 `#115157.LogicManagerHandler` slot 299→300

备份 everything.ndfbin；解压偏移 17,391,255（`0x1095E97`）写 u32 300（保留 `0x09+0xAAAAAAAA`）。A/B 进局内遭遇战/战术战 + 军械库，看日志/断言/崩溃、HUD 与 3D 同步、`[0x20327A8+0x10]`。
判读：局部异常/崩溃 → import 被实际消费；完全不变 → InGame handler 可能没在该场景解引用或读取未生效。

### IALA-T3-showroom-import-swap — 改 `#115159.LogicManagerHandler` slot 301→299

备份；解压偏移 17,391,303（`0x1095EC7`）写 u32 299。A/B 进军械库/ShowRoom（组牌、预览、军械库贴图）再切回局内。
判读：ShowRoom 的 UI/3D 异常或崩溃 → ShowRoom 桥被使用；与 T2 对照可区分三者。

### IALA-T4-oref-retarget — 改 `#115156.InGameLogicIATo3D` 的 OREF

备份；解压偏移 17,391,187（`0x1095E53`）把 oid 115157 改成 115158（class 320→321 不匹配；原 (oid,class) 位于 +16/+20）。进局内；另做 ShowRoom 字段→115158 的版本；看 NDF 加载/校验是否报错。
判读：加载错误/崩溃 → 字段 trait 检查具体类；仍能运行 → 运行期按 `TCommonGameplayLogicIATo3D` 基类指针接收，可跨模式互串。

### IALA-T5-ui-handler-rewire — 改 `logicmanagers.ndfbin` 的共享 handler

备份 `pc\ndf\patchable\ui\logicmanagers.ndfbin`；把 `#0 TWargameInGameLogicManagerHandler.OutGameLogicManagerHandler` 的 OREF 从 `#1` 改为 `#5`（或 `#3`），或改 `#5.WorldLogicResources` 指别的对象；进局内/战略模式观察。
判读：只影响 InGame 还是三模式一起变，可验证 `#0/#3/#5 → #1` 共享链及 mode 分支之外的引用。

---

## 8. 未决问题 / open questions

1. **枚举命名**：`0x90C250` 返回的 0..3 是什么（游戏类型？地图类型？）。目前只有跳表事实：`==2 → Strategic`、`0/1/3 → InGame`；`TLaunchMapHelper` 的 +0x54 上下文对象与 `0x90C460` 的 key 含义也未证。
2. **`0xE6D610()==11` 是否就是 ShowRoom**？`0xE6DCE0()==1 → ShowRoom` 是从被选字段反推；其余 1..10 的枚举语义未知。
3. **调用时机/生命周期**：`0x1315750` 在 `.text` 唯一静态 caller 是 `TGameplayServices` ctor（`0xAaf3F4`）。`TGameplayServices` 是每局新建还是全局一次？若只构造一次，切模式如何重新选桥？需 IALA-T1。
4. **其它读取者**：静态只统计直接 imm32 + vtable 调用；是否还有反射 / 动态按名 / 别的 helper（如 `TSingleton::Get` 路径）读它？未全反编译。
5. **UI handler 的职责**：`TWargame{InGame,Strategic,ShowRoom}LogicManagerHandler`、`OutGameLogicManagerHandler`、`WorldLogicResources` 到底在运行时干什么、谁消费？本轮只到 NDF 字段 + RTTI + 名称层。
6. **三个 IATo3D 的完整接口**：除 `+0x28` 的 LogicManagerHandler getter 外的虚函数行为未知；是否只是 `TCommonGameplayLogicIATo3D` 的 refptr 壳。
7. **奇怪的字段名**：为什么 InGame handler 里有 `OutGameLogicManagerHandler` 且 #0/#3/#5 都共享 #1？命名遗留还是刻意（进入局内前共享 outgame 资源）？
8. **NDF → TSingleton 的绑定**：本类没有 name；引擎靠通用的 top-level / class_id loader 把 `#115156` 与 RTTI 的 `TSingleton<TWargameIALogicAccesser>` 关联吗？未证。
9. **是否还有未声明的运行时字段**：EXE 字段注册只看到 3 个属性（`0x1340F50`）；是否另有非 NDF 成员？从 ctor 的 0x28 B 布局看 +0x4..+0x18 是基类/TSingleton 成员，3 个 ref 字段覆盖 +0x1C..+0x24。
10. **IA 的拼写**：`@IA@Eugen` 的 IA 是否就是 AI（Intelligence Artificielle）？本档沿用社区 IA→3D 用法，未获官方缩写说明。
11. **历史版三路径**：只抽查 48574 的 IMPR 296/297/298 → 同三路径；其余 10 层未逐条解析 IMPR（假设同构）。
12. **改动的可见效果**：三桥分别支撑什么 3D 信息（如 alliances relations、minimap flare、game phase、end game 显示）只能测试；tests 全部 not_run。

---

## 9. 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深档字段规范）。
- [DEEP_ERRATA.md](../DEEP_ERRATA.md) §E-001 / E-004（`0x09+0xAAAAAAAA` 是 IMPR import）。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L606–L609（本类 1 实例 3 属性；三个 `TWargame*LogicIATo3D` 各 1 属性 `LogicManagerHandler`）。
- [schema_reference.json](../../../data/reports/schema_reference.json) → `TWargameIALogicAccesser`（objects 1；3 个 ObjectReference 1/1；samples → 三个子类）。
- [class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) → classes.TWargameIALogicAccesser（objects 1、property_count 3）。
- [TTypeListForPlane.md](TTypeListForPlane.md) L84、L103（邻居 #115155 / #115156）。
- [TInterfaceInGameResources.md](TInterfaceInGameResources.md) L114–L115、L183（InGameLogicManagerHandler 的同路径）。
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L13981–L13985、L13850–L13853、L13099、L14006；[re_xrefs.pkl](../../../archive/shelved/reverse_engineering/re_xrefs.pkl)；`data/orig/WarGame3.exe.orig` 只读 pefile + capstone 5.0.7。
- 社区研究（只证 IA→3D 的异步注册语境，不是本类直接文档）：[rd_mod-src/fpv.md](../../../archive/research/rd_mod-src/fpv.md) L153；[rd_mod-src/development/docs/FPV.md](../../../archive/research/rd_mod-src/development/docs/FPV.md) L28。
- 全文检索 `archive/research/WGRD-Mod-Toolkit-src/.../docs/parameters/*.md` 与 `rd_mod-src` docs 的 `TWargameIALogicAccesser` / `IALogicAccesser` / `LogicManagerHandler` / `LogicIATo3D`：无本类直接资料。
- Web 搜索（2026-12-22）`"TWargameIALogicAccesser"`、`"LogicIATo3D" Wargame Red Dragon`、`Wargame Red Dragon NDF IATo3D LogicManagerHandler`：无直接命中，只返回通用 Wargame 页面。
- `data/orig/_ndfL_*.orig` 11 个历史包（逐个 `everything.ndfbin`）；见 §1.5。
