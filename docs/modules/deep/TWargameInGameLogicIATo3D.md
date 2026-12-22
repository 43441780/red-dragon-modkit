# TWargameInGameLogicIATo3D — 战争游戏·局内逻辑 AI→3D（Wargame 局内 IA→3D 逻辑根 → UI LogicManagerHandler）

> **状态**：`needs_test` · **置信度**：`推测`（结构/计数/字节/唯一实例/唯一入边/IMPR 解析/VFS 唯一性/RTTI/类注册/工厂/vtable/字段注册/单例读点 **确定**；语义与运行时效果 **推断/未测**）
> **档案**：[TWargameInGameLogicIATo3D.json](../../../data/modules/deep/TWargameInGameLogicIATo3D.json) · 2026-12-22 · `deep-ingamelogicia3d`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 STRG / 16,219 TRAN / 328 IMPR / 13,043 import 引用 / 385,812 OREF 槽）只读全量复核；`data/reports/schema_reference.json`；全 VFS 12,093 个 `.ndfbin` 只读解析（0 错误）；`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；Build 131544）只读字符串/xref/RTTI/反汇编。**本轮不启动游戏、不改 NDF；`tests` 全部 `not_run`。只写了本档案对应的 JSON + MD 两个文件。**
> **勘误口径**：`0x09 + 0xAAAAAAAA + u32` 是 **IMPR import**（尾随 4 字节 slot），不是 TRAN 下标（DEEP_ERRATA E-001/E-004）。本类唯一字段正属于这一类；旧显示 `TRAN[299] MouseCursorAnimationPointerSelectionGreen` 作废。

## 0. 一句话

**`TWargameInGameLogicIATo3D` 是 Wargame 命名空间里三个「逻辑 IA→3D 根」（InGame / Strategic / ShowRoom）中的局内一个；全库只有 `#115157` 一个对象（class_id 320，非 top-level，1 个声明字段）。唯一字段 `LogicManagerHandler` 是**类型化 IMPORT 引用**（slot 299 → `$/UI/LogicManagers/InGameLogicManagerHandler` → UI 层 `logicmanagers.ndfbin` 的 `#0 TWargameInGameLogicManagerHandler`），不是 TRAN、不是 ObjectReference。它的唯一 NDF 入边来自顶层 `TSingleton` 访问器 `TWargameIALogicAccesser #115156`（C++ 全局 `[0x204BA1C]`）；运行时消费者从 accesser 的 `+0x1c` 取到本对象，用 vtable+0x28 的 getter `0x56C140`（`mov eax,[ecx+0xc]; ret`）读出该字段。它本身不存行为参数，只是局内逻辑根 ↔ UI 逻辑管理器处理器的一条接线。**

| 项目 | 全量复核结果 |
|---|---:|
| 实例 | **1**：`#115157`（class_id **320**） |
| 类计数排名 | **232 / 375**（231 个类更多；**144** 个类同为 1 实例） |
| 声明属性 | **1**：`LogicManagerHandler`（prop_id **1756**） |
| 填充 | **1 / 1**（100%）；无空对象、无其它属性 |
| 物理类型 | `0x09` Reference → `0xAAAAAAAA`（IMPR）+ u32 slot **299**；**不是** OREF/TRAN |
| 标识特征 | 唯一实例、非 top、无 EXPR、无 ControllerName/_ShortDatabaseName/ClassNameForDebug |
| top-level | **0 / 1**（不在 TOPO；父 #115156 在 TOPO 0 基第 24,688） |
| 入边 / 出边 | OREF 入 **1**（`#115156.InGameLogicIATo3D`）/ OREF 出 **0**；import 出 **1** |
| 对象字节 / 偏移 | **24 B** @ 解压数据 **17,391,239**（0x1095E87）；slot 值在 17,391,255（0x1095E97） |
| 全 VFS | 12,093 个 `.ndfbin` 中仅 `everything.ndfbin` 含本类（1 实例） |
| T-34-85M `#19914` 可达 | **0**（前向闭包 295 对象 / 107 类不含） |
| 是否单位模块 | **否**（不在 Modules、`/unit` 不可达、`data/editor/project.json` 0 命中） |

---

## 1. 它是什么：唯一实例、全部字节、父对象

### 1.1 类与唯一实例

- CLAS index **320**；唯一声明 PROP **1756** 名为 `LogicManagerHandler`（class_id 320；schema 类型 `TransTableReference`——工具旧称，实为 import）。
- 全类只有 `#115157` 一个对象：`top=False`、恰好 1 个属性；无 `_ShortDatabaseName`、`ClassNameForDebug`、`ControllerName` 等名字/控制器字段。
- 它是 `TWargameIALogicAccesser` 的 **3 个 OREF 子对象之一**（另两个是 `TWargameStrategicLogicIATo3D #115158`、`TWargameShowRoomLogicIATo3D #115159`）。三兄弟同构：class 320/321/322，各 1 实例、各 1 属性 `LogicManagerHandler`（prop 1756/1757/1758）、各 1 条 import（slot 299/300/301）。
- 不是 `TEnumFromNDF`；没有 `Values`、没有 List<TableString>、没有 EXPR 导出名。它和 `TTypeListForPlane #115155`（前邻）那种「top-level 无引用词表」完全不同：本类**非 top、有 1 条 OREF 入边、实际参与运行时 accesser 链路**。

### 1.2 唯一字段 `LogicManagerHandler`

| 项 | 值 |
|---|---|
| prop_id | **1756**（class_id 320） |
| 原始字节 | `09 00 00 00 aa aa aa aa 2b 01 00 00`（0x09 T_REFERENCE → 0xAAAAAAAA IMPORT → slot 299） |
| schema 标注 | `TransTableReference`（`schema_reference.json` L26401–26417；`class_schema_all.json` L13685–13696） |
| schema 直译 | 逻辑管理器处理器（`meaning_source: auto-full`）——**不是语义证据** |
| 实际含义 | 指向 UI 层 `$/UI/LogicManagers/InGameLogicManagerHandler` 的**类型化 refptr**（EXE RTTI：`TPropertyTraits<refptr<TWargameInGameLogicManagerHandler>>`，re_rtti L12983–12986；`TPropertyFastAndDumbReadWriteField<refptr<...>>` L13072） |
| 唯一值 | raw u32 **299**（0x12B）；该 IMPR slot 在 everything 全库**只被本字段用 1 次** |
| 旧误读 | `n.trans[299] = MouseCursorAnimationPointerSelectionGreen`。**作废**（E-001）；300/301/302 分别是 Red/Yellow/White 的游标动画名，纯属同下标巧合 |
| 修改 | 只改解压数据 **17391255（0x1095E97）** 的 4 字节 u32 slot；保留 `09 00 00 00 aa aa aa aa` 前缀 |

### 1.3 原始字节与偏移（#115157，24 B，解压偏移 0x1095E87）

```text
40 01 00 00   class_id = 320 (TWargameInGameLogicIATo3D)
dc 06 00 00   prop_id  = 1756 (LogicManagerHandler)
09 00 00 00   value type = 0x09 T_REFERENCE
aa aa aa aa   IMPORT kind marker（不是 TRAN）
2b 01 00 00   import slot = 299（0x12B）
ab ab ab ab   END_MARK
```

- 对象起点 **0x1095E87**（17,391,239）；slot 在 **0x1095E97**（17,391,255）；记录 24 B，改 slot 不改长度、不用移动其它对象。
- 前邻 `#115156 TWargameIALogicAccesser`（0x1095E43，68 B）；后邻 `#115158 TWargameStrategicLogicIATo3D`（0x1095E9F，24 B）、`#115159 TWargameShowRoomLogicIATo3D`（0x1095EB7）、`#115160 TModernWarfareUnitRatioDescriptor`（0x1095ECF）。对象按 id 顺序连续存放，id 是隐式序号（不在记录里）。
- 解压数据中 u32 `115157` **只出现 1 次**：偏移 **0x1095E53**，正好是 `#115156.InGameLogicIATo3D` 的 OREF 值；没有 TOPO 条目、没有 EXPR 条目。

### 1.4 父对象：顶层 `TWargameIALogicAccesser #115156`

| 父字段 | prop_id | OREF 值 (oid, class) | 值偏移 |
|---|---:|---|---|
| `InGameLogicIATo3D` | 1753 | **(115157, 320)** | 0x1095E53 |
| `StrategicLogicIATo3D` | 1754 | (115158, 321) | 0x1095E67 |
| `ShowRoomLogicIATo3D` | 1755 | (115159, 322) | 0x1095E7B |

- `#115156`：class 319，**top=True**（TOPO 0 基第 24,688 / 30,258），**无 EXPR**；68 B @ 0x1095E43；声明 3 属性全填（3/3）。是 Wargame 命名空间的 `TSingleton`（EXE RTTI：`TSingleton<TWargameIALogicAccesser>::Meta`，L13985）。
- EXE：类注册 **0x1328880** → class desc `[0x2060D98]`；工厂 **0x1333BD0**（0x28 B）在 **0x1333C40** 把 `[0x204BA1C]` 写成 this；字段注册 **0x1340F50** 的偏移依次是 **0x1c / 0x20 / 0x24**（InGame / Strategic / ShowRoom）。0x28 B 的实例里 `+0x0c` 是 TSingleton 子对象，真正的 mode 字段在 `+0x1c..+0x24`。
- 三个子对象 **非 top、无 EXPR**：只能从 `#115156` 的 OREF 关联到；全库唯一 `TWargameIALogicAccesser` 实例就是 #115156。
- `#115156` 无 `_ShortDatabaseName`、无名字串；STRG/TRAN 中也没有 `TWargameInGameLogicIATo3D` / `TWargameIALogicAccesser` 类名（类名只在 EXE 里）。

---

## 2. 它接向谁：IMPR 解析 → UI 层逻辑管理器链

### 2.1 `IMPR[299]` 解析

`0x09` 后跟 `0xAAAAAAAA`：按 WRG-Patcher `NativeValueLayout.h` L94–99 这是 **import**（4 字节 slot；不是 OREF/TRAN）。用 everything 的 `IMPR` 段 ReferenceTree（节点 = u32 token + u32 slot + u32 childCount + childCount×u32 相对偏移；相对 node+12；`ReferenceTree.h` L88–117）解析：

```text
IMPR[299] = $/UI/LogicManagers/InGameLogicManagerHandler
IMPR[300] = $/UI/LogicManagers/StrategicLogicManagerHandler
IMPR[301] = $/UI/LogicManagers/ShowRoomLogicManagerHandler
```

- everything 的 IMPR：**328 个 slot 全被使用**，共 **13,043 条** import 引用（递归含 List/Map 内）；slot 299 用 1 次。
- 目标不是对象号，而是 **跨文件导出路径**。在 VFS 的 `pc/ndf/patchable/ui/logicmanagers.ndfbin` 的 EXPR 里：

| EXPR slot | 路径 | 对应对象 |
|---:|---|---|
| 0 | `$/UI/LogicManagers/InGameLogicManagerHandler` | **#0 `TWargameInGameLogicManagerHandler`** |
| 1 | `$/UI/LogicManagers/OutGameLogicManagerHandler` | #1 `TWargameOutGameLogicManagerHandler` |
| 3 | `$/UI/LogicManagers/ShowRoomLogicManagerHandler` | #3 `TWargameShowRoomLogicManagerHandler` |
| 5 | `$/UI/LogicManagers/StrategicLogicManagerHandler` | #5 `TWargameStrategicLogicManagerHandler` |

- 全 VFS 解析：只有 `everything.ndfbin` 含 `TWargameInGameLogicIATo3D`（1 实例）；`TWargameInGameLogicManagerHandler` 只在 `logicmanagers.ndfbin`（1 实例，class 0，#0）。路径名 `InGameLogicManagerHandler` 出现在 everything、logicmanagers、managers 三个 ndfbin 的 TRAN/STRG 中（即路径 token）。
- 原始字节 grep（不解压）全 VFS 为 0——`.ndfbin` 是压缩的，必须 `core/ndf.py` 解析后才是 1 文件 1 实例。别因 raw grep 0 命中就说没有。

### 2.2 UI 层目标：`logicmanagers.ndfbin`（587 B；sha256 `995ee2c7…4231`）

6 类 / 6 对象，全部 top=True。与本类相关的链：

```text
everything #115157.TWargameInGameLogicIATo3D
  LogicManagerHandler  IMPORT 299  →  $/UI/LogicManagers/InGameLogicManagerHandler
        ↓
logicmanagers.ndfbin #0 TWargameInGameLogicManagerHandler   (class 0; top; EXPR0)
  OutGameLogicManagerHandler   OREF → #1                    (base class TWargameGameplayLogicManagerHandler 的字段，+0xC)
        ↓
#1 TWargameOutGameLogicManagerHandler                       (class 1; top; EXPR1)
  OutGameLogicResources        OREF → #2                    (+0x10 字段)
        ↓
#2 TWargameOutGameLogicResources                            (class 2; top; 无 EXPR；0 属性空对象)
```

- **#1 共享**：Refcount（OREF 入边）3 条——来自 #0（InGame）、#3（ShowRoom）、#5（Strategic）三个 handler。**不要原地改 #1**。
- **#2 只被 #1 引用 1 次**；它是 0 属性空对象，本身没有可改字段（要加字段需重写 NDF）。
- #3 ShowRoom handler → `OutGameLogicManagerHandler` → #1。
- #5 Strategic handler → `OutGameLogicManagerHandler` → #1，且另有 `WorldLogicResources` → **#4 `TUIModernWarfareStrategicWorldLogicResources`**：`StartDateAsString` + 3 个 proxy import（`$/M3D/Scene/CampagneDynamiqueZoneManagerProxy` 等，见 `TStrategicMapZoneManagerDescriptor_MW` 深档）。**局内 handler 没有这样的专属资源对象**——局内模式在 NDF 数据上只体现为入口接线 + handler 类型。
- UI 层的并行入口：`pc/ndf/patchable/ui/managers.ndfbin`（568 B；sha256 `1e3129eb…d569`）的 `#0 TUIWargame2InGameManagerHandler.InGameLogicManagerHandler` 是 IMPORT 1 → **同一路径** → logicmanagers #0。即 **#0 被两条入口共享**（everything #115157 的字段 + managers #0 的字段）。改 #0 会同时影响。
- 由 TInterfaceInGameResources 深档 L114–115 记录的「Managers → InGameLogicManagerHandler」链在本轮已从 `managers.ndfbin` 数据本身复核。

### 2.3 旧 TRAN 名是误读（E-001）

| 下标 | 旧显示（错） | 真实含义 |
|---:|---|---|
| 296 | MaterialBezierLine_BichromeNoShadow | `$/UI/Managers/InGameManagerHandler`（TInterfaceInGameResources 的 import） |
| 297 | UILayer_2DInterface_InGame | `$/UI/Components/Wargame2InGameHUDResource` |
| 298 | MouseCursorAnimationDefault | `$/UI/Components/UIWargame2InGameAlertMessagesResource` |
| **299** | **MouseCursorAnimationPointerSelectionGreen** | **`$/UI/LogicManagers/InGameLogicManagerHandler`（本类）** |
| 300 | MouseCursorAnimationPointerSelectionRed | `$/UI/LogicManagers/StrategicLogicManagerHandler` |
| 301 | MouseCursorAnimationPointerSelectionYellow | `$/UI/LogicManagers/ShowRoomLogicManagerHandler` |
| 302 | MouseCursorAnimationPointerSelectionWhite | （另一 TRAN token；非本类） |

`schema_reference` 的 sample 名字正是 `TRAN MouseCursorAnimationPointerSelectionGreen`。`python core\ndf_explore.py object 115157` 输出 `LogicManagerHandler TransTableReference TRAN[299] MouseCursorAnimationPointerSelectionGreen`。这是把 import slot 当 TRAN 下标造成的假象，不是本类的值，也不是「逻辑管理器处理器与原版游标动画同名」之类语义。

---

## 3. 运行时：EXE 静态证据（类 / vtable / 单例 / 消费者）

### 3.1 类、基类、工厂、vtable

- **RTTI**：`re_rtti.txt` L13981 `.?AVTWargameInGameLogicIATo3D@Wargame@Eugen@@`。另外两兄弟 L13982/13983；accesser L13984/13985；property traits L13883–13886（refptr<IATo3D>）与 L14007（`TPropertyFastAndDumbReadWriteField<...>`）。
- **类名**：plain 字符串 VA **0x1A21514**（file 0x1620914），唯一 xref `0x1328993 push 0x1A21514`，在类注册函数 **0x1328930** 里。全 EXE 该类名共 9 次（1 plain + 8 个 RTTI/mangled）。
- **类注册 0x1328930**：分配 0xAC 的类描述符；push 0、**0x10**（实例大小）、类名、**factory 0x1333CA0**、**基类 [0x2060370]** → call 0x54F140 → 存 **`[0x2060D9C]`**（类描述符全局；.text 8 处 immediate 引用，都是注册/工厂/字段注册/类 getter/析构等）。
- **基类**：[0x2060370] = **`TCommonGameplayLogicIATo3D`**（0x1315470 创建；name VA 0x1A1FE48；工厂 0x4DE3B0 直接 `xor eax,eax; ret`，基类 [0x2011CD4]）。→ 本类是通用「IATo3D」逻辑根在 Wargame 局内的特化；三兄弟都用此基类。
- **工厂 0x1333CA0**：`mov ecx,[0x2060D9C]` → `push 0x10` → call 0x556F90（分配）→ call 0x1315200（基类 ctor）→ `mov [esi],0x1A2137C`（vtable）→ `mov dword ptr [esi+0xc],0` → 返回。对象仅 16 B。
- **vtable 0x1A2137C**（本类 `[0]`）：index0=`0x13245F0`（析构，会 decref `[esi+0xc]` 的 refptr）、index2=`0x131AC60`（`mov eax,[0x2060D9C]; ret` 类描述符 getter）、**index10 / +0x28 = `0x56C140`**（`mov eax,[ecx+0xc]; ret` → 返回 `LogicManagerHandler`），其余槽为 TBaseClass 通用方法（0x5690B0 等）。
- 字段注册 **0x1340FB0**：`mov esi,[0x2060D9C]; push 0xc; push 0; push 0x1A21530('LogicManagerHandler'); call 0x11FB2D0; call 0x5658A0`；偏移 **0xC** 与 factory 的 `[esi+0xc]=0`、getter 的 `[ecx+0xc]` 三处吻合。
- 字段名串 VA **0x1A21530**；它被本类/siblings 三处字段注册共用（xref 0x1340FBB / 0x13410BB / 0x13410EB），但构造器分别 0x11FB2D0（InGame）/0x12C36B0（ShowRoom）/0x131B0E0（Strategic）——**目标 handler 的 C++ 类型不同**。

### 3.2 `TWargameIALogicAccesser` 单例与 [0x204BA1C]

- 类注册 **0x1328880**（name 0x1A21474；class desc `[0x2060D98]`；大小 **0x28**；factory **0x1333BD0**；base [0x2011CD4]）。
- 工厂 0x1333BD0：分配 0x28；call 0x54EC90 基类 ctor；建 TSingleton 子对象（vtable 0x1A21340→0x1A21374）；**`[0x204BA1C] = this`（0x1333C40）**；`[edi+0x1c] / [edi+0x20] / [edi+0x24] = 0`。字段注册 0x1340F50：`+0x1c InGameLogicIATo3D`、`+0x20 StrategicLogicIATo3D`、`+0x24 ShowRoomLogicIATo3D`。
- **`[0x204BA1C]` 的 16 个 .text immediate xref**：13 读、3 写（写：0x1333C40 赋 this；0x13239DD 与 0x1324550 在析构/清理时清 0）。读点：`0xBBA8C7`、`0xBBA9ED`（+0x1c ×2）、`0xC12032`（+0x20）、`0xC13AB1`（+0x20）、`0xC1CCCF`（+0x1c）、`0x11C5767`（+0x1c）、`0x121A1AE`（+0x1c）、`0x12A3000`（+0x20）、`0x1315818`（+0x20）、`0x1315849`（+0x24）、`0x131585F`（+0x1c）、`0x13239BC` / `0x132452F`（读 +0xc 子对象，析构类）。
- xref 表是 `.text` 绝对立即数索引；有的 xref 地址落在 `mov` 指令立即数的中间（如 0xC12032 对应 0xC12031 开始的 `a1 1c ba 04 02`）。查 xref 时不要拿该地址直接起反汇编。
- `re_xrefs.pkl` 不覆盖 `.data` 全局（>0x2000000）的间接引用；本轮用 .text immediate 扫描补全。因此「16 个」是**命中**数，不是完整动态引用计数。

### 3.3 getter 链与消费者（静态可见）

```text
global [0x204BA1C]  (TWargameIALogicAccesser*, TSingleton)
    +0x1c → #115157 TWargameInGameLogicIATo3D
             [vtbl 0x1A2137C] +0x28 → 0x56C140:  mov eax,[ecx+0xc]; ret   ; = LogicManagerHandler
                 → logicmanagers #0 TWargameInGameLogicManagerHandler
                 [vtbl 0x1A214E8] +0x28 → 0x5146F0:  mov eax,[ecx+0x10]; ret  ; 非 NDF 字段 (+0x10)
                 → 继续调用（返回值不为空时）
```

- 主要读点（按模式）：
  - **InGame (+0x1c)**：`0xBBA8D4`、`0xBBA9F8`（函数 0xBBA890）、`0xC1CCD9`、`0x11C5775`（函数 0x11C5720）、`0x121A1BE`（函数 0x1219CD0）、`0x1315863`（工厂 0x1315750 分支）。
  - **Strategic (+0x20)**：`0xC1203C`、`0xC13AB9`、`0x12A3004`（函数 0x12A2FD0）、`0x131581C`。
  - **ShowRoom (+0x24)**：`0x131584D`。
- 消费者观察（按指令/字符串，**函数未符号化**）：
  - `0x11C5720` 函数含 `AB_SURREND` / `AH_SURREND` / `AB_RETREAT` / `AH_RETREAT` / `AB_QUITGAM` / `AH_QUITGAM` 等字符串 → 局内菜单 / 投降、撤退、退出一类路径；先 `IATo3D.vtable+0x28` 拿 handler，再 `handler.vtable+0x28`。
  - `0x1219CD0` 函数含 `CHAT_CONN` / `CHAT_DISC` / `CHAT_FAIL` / `OC_SYS` → 聊天/连接消息路径；某分支（消息类型 1）会走 InGame IATo3D。
  - `0x12A2FD0`：小函数，按消息 `+0x14` 的值判断；当值 = 9 时走 `[accesser+0x20]`（Strategic）→ IATo3D getter → handler getter。
  - `0xBBA890`：从 `[0x202A8F0]+0x54` 取得对象、比较类型 6/7，然后分配 0x14 B 对象 `call 0xBFF710`（对象 +0x10 存 IATo3D 指针、+0xc 存 2 字节 pair），是 IATo3D 参与的另一个构造点。
  - `0xC12032` / `0xC1CCCF` 所在函数：另两个按模式取 Strategic / InGame 指针的构造/分发点（含分配 0x14 B + `call 0xBFF710`）。
- `0x1315750` **模式分派工厂**（另见 §3.4）：按 0..3 的 switch 选 `[accesser+0x1c]` / `[accesser+0x20]` / `[accesser+0x24]` 之一，装进一个 0x14 B 对象（vtable 0x1A1FE44）的 `+0x10`，并写全局 `[0x20327A8]`。RTTI 有 `TCurrentGameplayLogicIATo3DManager`（L13852）与 `TSingleton<...>`（L13853），**极可能**就是该对象——按名字/形态推断，未见独立类名注册证据。
  - jump table 0x1315880：case **0/1/3** → 0x13157D4 → 取 **+0x1c（InGame）**；case **2** → 0x13157F4 → 取 **+0x20（Strategic）**；`cmp eax,3; ja` 越界/对象为空 → 0x1315821 分支：`bl`（来自 0xe6dce0）为 1 → **+0x24（ShowRoom）**，为 0 → **+0x1c（InGame）**。
- **未解的下一个 hop**：`TWargameInGameLogicManagerHandler` 的 vtable+0x28（0x5146F0）读的是 `[handler+0x10]`，**不是**它的 NDF 字段 `OutGameLogicManagerHandler`（在 `+0xc`，继承自基类 `TWargameGameplayLogicManagerHandler`）。`+0x10` 在 factory 0x1333D20 里被置 0、不是注册字段；谁运行期填它、它是什么对象，本轮**没有定位**（重要 open question）。不要把它和 `+0xc` 混。
- 未做动态验证：不知道上面几个函数是否真的在正常对局走到；也可能只是菜单/聊天/退出类边角路径。

### 3.4 相关的 UI 类（EXE 复核）

| UI 类（logicmanagers.ndfbin） | class_id | 对象 | NDF 字段 | 类注册 / factory / vtable | 备注 |
|---|---:|---:|---|---|---|
| `TWargameInGameLogicManagerHandler` | 0 | #0 | `OutGameLogicManagerHandler` (+0xC, 继承) | 0x13289E0 / 0x1333D20 / 0x1A214E8；class desc `[0x2060D8C]`；size 0x14 | base `TWargameGameplayLogicManagerHandler` `[0x2060D80]`；该基类字段注册 0x1340F20 |
| `TWargameOutGameLogicManagerHandler` | 1 | #1 | `OutGameLogicResources` (+0x10) | 0x1328A90 / 0x1333DA0 / 0x1A210EC；class desc `[0x2060D84]`；size 0x14 | base `TCommonOutGameLogicManagerHandler` `[0x20600D0]`；字段注册 0x1340FE0 |
| `TWargameOutGameLogicResources` | 2 | #2 | （无） | 0x1328B40 / 0x1333E20 / 0x1A2111C；class desc `[0x2060D88]`；size 0xC | 空对象 |

- 三兄弟的 `LogicManagerHandler` 字段在 EXE 都注册在 **offset 0xc**、共用同一个 name 串 0x1A21530，但构造器不同；基类字段是 `OutGameLogicManagerHandler`，别和类名/字段名混。
- `TWargameInGameLogicManagerHandler` 的 vtable 0x1A214E8 index10 = 0x5146F0（读 `[ecx+0x10]`）；`TWargameOutGameLogicManagerHandler` 的 vtable 0x1A210EC index10 = 0x56C140（读 `[ecx+0xc]`）。

---

## 4. 怎么用 / 怎么改

### 4.1 只读定位

- 不在 `/unit`：非模块、无 ControllerName/`_ShortDatabaseName`/`ClassNameForDebug`、无 EXPR、非 top。`data/editor/project.json`（88,661 B）对 `115157` / `TWargameInGameLogicIATo3D` / `TWargameIALogicAccesser` 均 **0 命中**。
- 不在 T-34 链：Unit_T34_85M **#19914** 的前向 OREF 闭包 = **295 对象 / 107 类**，不含 `#115157` 或 `#115156`。
- 可以在**表编辑器**/只读工具里按类名看到唯一行，或：
  - `python core\ndf_explore.py class-objs TWargameInGameLogicIATo3D` → 仅 `#115157`
  - `python core\ndf_explore.py object 115157` → 但会误显示 `TRAN[299] MouseCursorAnimationPointerSelectionGreen`
  - `python core\ndf.py data\ndf\everything.ndfbin objects TWargameInGameLogicIATo3D`
- 看链路：先看 `#115156`（TOPO 0 基 24688 的 `TWargameIALogicAccesser`，3 个 OREF），再看 `#115157`；然后按 §2.1 解析 `IMPR[299]` 到 `logicmanagers.ndfbin` 的 `#0`。

### 4.2 想改「接线」：只有 4 字节可动

1. 备份 `everything.ndfbin`（以及下游 `logicmanagers.ndfbin`）。
2. 改解压数据 **0x1095E97（17391255）** 的 u32：`299 → ???`。**保留** `09 00 00 00 aa aa aa aa` 前缀；不要写 TRAN 名/下标，不要写成 OREF。
3. `core/ndf_edit.NdfEditor.set_scalar` 对 `0xAAAAAAAA` 会抛 `TypeError: unsupported scalar type 0xaaaaaaaa`——只能 raw patch（`core/ndf_container` / `core/ndf_build`）后 rebuild/重压；跑 `check`。
4. `everything.ndfbin` 的 IMPR 是**本文件**的 slot 表；不要拿别的文件 slot 号。可选的同族目标只有 300/301（见 §2.1），类型不匹配（字段是 typed refptr<TWargameInGameLogicManagerHandler>）→ 高风险实验，不推荐。
5. 这是全局单例链的一环，**不能按单位/卡组隔离**；改动影响整个游戏加载。

### 4.3 更值得改的下游

- 若想改局内 UI 逻辑表现：先改调用方（C++ 运行时逻辑）不现实；NDF 侧可改的是 `logicmanagers.ndfbin`：
  - `#0` 的 `OutGameLogicManagerHandler`（OREF→#1）在 `logicmanagers.ndfbin` 中，#0 是 **EXPR0**；但 #0 也可被 managers.ndfbin 经路径 import 访问。改 #0 需要改 OREF 目标，且影响两条入口。
  - `#1` 的 `OutGameLogicResources` → #2，#1 被 #0/#3/#5 共享 3 条 OREF；**不要原地改 #1**，要试就整份备份或 clone（但 clone 需重指多条 OREF 并注意 EXPORT）。
  - 局内 handler 没有像战略 #4 的 `TUIModernWarfareStrategicWorldLogicResources` 那样的专用资源对象；局内实际状态大概率走 C++ 运行时对象，不在这些 NDF 字段里。
- `TWargameIALogicAccesser` 三兄弟各自的 import 值分别 299/300/301；要改模式对应关系，需要**同时**改 accesser 的 OREF 或三个 IATo3D 的 import。但 Sibling 档案仍 pending，不建议先动这里。

### 4.4 克隆 / 共享 的注意

- **不要克隆 #115157**：全库只有 1 实例，非 top、无 EXPR、唯一 NDF 入边是 `#115156.InGameLogicIATo3D`；clone 出来没有入口。若要试验 clone，必须把 `#115156.InGameLogicIATo3D`（OREF 值在 **0x1095E53**：8 B = oid `115157` + class `320`）改为新 oid，并保证 accesser 仍是加载到的 TSingleton（其工厂把 `[0x204BA1C]` 写 this）——未验证。
- 当前对象本身**没有共享入边**（只有父 #115156 一条）；但它的 import **目标** #0 被 `managers.ndfbin` 的另一条 import 共享，其下游 #1 又被 3 个 handler 共享。编辑下游要更小心。
- 它不引用任何单位/公司/状态机模块/资源描述符；`ObjectReference` 出边 0。别想由此接到 TUniteDescriptor / StateEngine / TIAStratModuleDescriptor。

---

## 5. 坑（易错点）

1. **`0x09+0xAAAAAAAA+299` 是 IMPR import，不是 TRAN[299]。** `n.trans[299]='MouseCursorAnimationPointerSelectionGreen'`、schema sample、`ndf_explore` 输出全是 E-001 的旧工具误读。真实路径 `$/UI/LogicManagers/InGameLogicManagerHandler`。
2. **不是 ObjectReference**：没有 (oid,class) 的 8 B、不能进 OREF 列表；只有 4 B slot。也不能写成普通字符串/TRAN。
3. **不是模块**：无 ControllerName、无 `_ShortDatabaseName` / `ClassNameForDebug` / EXPR；非 top；T-34 闭包不含；`/unit`、`project.json` 不可达；不能挂 `Modules`。
4. **别把 schema 直译当语义**：`逻辑管理器处理器` 只是 auto-full 直译；它是 UI 层 `TWargameInGameLogicManagerHandler` 的 typed refptr，不是某个可配置「逻辑管理器」参数。
5. **别把 #115157 与 #115156 混**：只有 #115156 是 top-level、`TSingleton`；#115157 非 top、无 EXPR，其 id 只在 #115156 的 OREF 值里出现 1 次（0x1095E53）。
6. **别与 UI 同名类混**：本类是 everything 的 class 320；UI 目标在 `logicmanagers.ndfbin`，class 0 `TWargameInGameLogicManagerHandler`，有（继承的）`OutGameLogicManagerHandler` 字段。
7. **共享**：logicmanagers #0 还被 `managers.ndfbin #0.InGameLogicManagerHandler`（IMPORT 1 同路径）共享；#1 被 #0/#3/#5 共享 3 条 OREF；#2 只被 #1。改前先看是不是共享节点。
8. **换 slot 到 300/301 是错型实验**：目标 handler 的 C++ 类型不同（`refptr<TWargameInGameLogicManagerHandler>` 对 `...Strategic...`/`...ShowRoom...`），很可能崩溃/错读。296–298 更不匹配。
9. **+0xC 与 +0x10 别混**：`TWargameInGameLogicManagerHandler` 的 NDF 字段 `OutGameLogicManagerHandler` 在 `+0xc`（基类），但它的 vtable+0x28 getter（0x5146F0）读 `[handler+0x10]`——后者非 NDF 字段、factory 置 0。二者不是同一项。
10. **属性名串是三兄弟共用的**（0x1A21530 ×3 处字段注册）；字段构造器不同（0x11FB2D0 / 0x12C36B0 / 0x131B0E0），目标类型不同；不能因为同名就互换 handler。
11. **`[0x204BA1C]` 可被清零**：析构/清理路径 0x13239DD / 0x1324550 把它写 0；消费函数未必都判空。别把「静态有读点」当作「运行期一定非空」。
12. **xref 地址可能在指令中间**：`re_xrefs.pkl` 是 immediate 值扫描，例如 0xC12032 落在 `mov eax,0x204BA1c` 立即数中点。反汇编要用指令起点。
13. **改数据要 raw u32 + rebuild**：`NdfEditor.set_scalar` 不支持 0xAAAAAAAA；无 TRAN 名可写。改完要 `check`；不要只改压缩包里的字节。
14. **不要 clone**：无 EXPR、非 top、单一入边；clone 无入口（要配套改 #115156 的 OREF，未验证）。
15. **raw 字节 grep 全 VFS 为 0 不代表没有**：`.ndfbin` 压缩，需解析。本轮解析后才确认 only everything；`logicmanagers` 只是目标 UI 类所在。
16. **VFS 唯一性**：12,093 个 .ndfbin 中只有 everything 含本类（1）；同名目标 UI 类只在 logicmanagers（1）。
17. **『IA』无官方展开**：本档按 T*IATo3D 家族与 rd_mod-src 笔记读作 IA(逻辑/模拟)→3D(显示/UI)，不是定义性引文；rd_mod-src 的笔记只证明这词义，不证明本 NDF 对象被哪个路径用。
18. **Build 131544 特定**：EXE SHA FE70…ECDE；地址仅对该 Build。

---

## 6. 全量复核证据（编号同 JSON `evidence`）

1. `data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65…dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 STRG / 16,219 TRAN / 328 IMPR / 13,043 import 引用 / 385,812 OREF 槽 / 15,874 EXPR 导出。本轮 core/ndf.py 只读重算。
2. `schema_reference.json` L26401–26417：objects=1；唯一 prop `LogicManagerHandler`，type=`TransTableReference`，used=1/total=1/fill=1.0，samples=[`TRAN MouseCursorAnimationPointerSelectionGreen`]，meaning=「逻辑管理器处理器（直译）」，meaning_source=auto-full。`class_schema_all.json` L13685–13696 同。
3. class_id=320；唯一声明 prop 1756（class_id 320）；全库仅 #115157（top=False），1/1 填；无 ClassNameForDebug/`_ShortDatabaseName`/ControllerName。类排名 **232/375**（231 更多；144 同为 1）。
4. 实例字节：偏移 17391239（0x1095E87），24 B：`40 01 00 00 dc 06 00 00 09 00 00 00 aa aa aa aa 2b 01 00 00 ab ab ab ab`；slot 在 17391255（0x1095E97）。邻接见 §1.3。
5. IMPR 树（328 slot / 368 节点）：299/300/301 = 3 条 LogicManagers 路径；299 用 1 次；328 全被用；13,043 import refs。EXPR 15,874 条无本类名。**slot 不是 TRAN 下标**。
6. 边：385,812 OREF 槽中 target=115157 仅 1 条 = `#115156.InGameLogicIATo3D`（值 (115157,320) @0x1095E53）；出边 0 OREF + 1 import。解压数据中 u32 115157 只出现 1 次。不在 TOPO；父 #115156 在 TOPO 0 基 24688（1 基 24689 / 30,258）；#115156 无 EXPR。
7. 家族：class 319 `TWargameIALogicAccesser` #115156 top=True；prop 1753/1754/1755 → (115157,320)/(115158,321)/(115159,322)；class 320/321/322 各 1 个非 top 对象、各 1 个 `LogicManagerHandler`（1756/1757/1758）→ slot 299/300/301。
8. T-34-85M #19914 前向 OREF 闭包 = 295 对象 / 107 类，不含 #115157/#115156；`data/editor/project.json` 88,661 B，对 115157/类名/accesser 命中均 0。
9. 全 VFS：core/game_data.py 的 12,093 个 `.ndfbin` 全部解析成功（0 错误；读入 20,802,078 B）；只有 `everything.ndfbin` 含本类（1 实例）与 `TWargameIALogicAccesser`（1 实例）。raw 字节 grep 0（压缩）；解析后 1。
10. `logicmanagers.ndfbin` 587 B sha256 `995ee2c7…4231`；6 类 6 对象全 top；EXPR slots 0/1/3/5；#0→#1→#2（空）；#3→#1；#5→#1 与 #4（StartDateAsString + 3 proxy import）。#1 OREF 入边 3（#0/#3/#5），#2 入边 1。
11. UI 共享入口：`managers.ndfbin` 568 B sha256 `1e3129eb…d569`；#0 `TUIWargame2InGameManagerHandler.InGameLogicManagerHandler` = IMPORT 1 → `$/UI/LogicManagers/InGameLogicManagerHandler`（同目标）。路径字符串在 everything/logicmanagers/managers 中可见。
12. EXE 字符串：类名 9 次（1 plain 0x1A21514 + 8 RTTI）；plain xref 仅 0x1328993；accesser 3 次（plain 0x1A21474，xref 0x13288E3）；`LogicManagerHandler` 55 次（含本类/siblings/其他类；0x1A21530 三 xref 都是字段注册）。
13. EXE 类注册 0x1328930 → [0x2060D9C]；实例 0x10、factory 0x1333CA0、base [0x2060370]=TCommonGameplayLogicIATo3D（名串 0x1A1FE48）；factory 0x1333CA0 设 vtable 0x1A2137C、[esi+0xc]=0；字段注册 0x1340FB0：偏移 0xc / name 0x1A21530 / 构造器 0x11FB2D0。
14. vtable 0x1A2137C：idx0 0x13245F0（析构）、idx2 0x131AC60（类 getter）、idx10 0x56C140（`mov eax,[ecx+0xc]; ret`）。
15. EXE 单例 [0x204BA1C]：16 immediate xref（13 读 3 写）；工厂 0x1333BD0 (0x1333C40) 写 this；读点见 §3.2；消费者链见 §3.3。
16. 模式分派工厂 0x1315750（jump table 0x1315880）：case 0/1/3 → InGame(+0x1c)；case 2 → Strategic(+0x20)；越界/空 → bl? ShowRoom(+0x24) : InGame(+0x1c)；new 0x14 B 对象存 [0x20327A8]；RTTI TCurrentGameplayLogicIATo3DManager L13852 / TSingleton L13853（推断）。
17. RTTI：本类 L13981；base L13850；TPropertyTraits<refptr<TWargameInGameLogicIATo3D>> L13883–13886；FastAndDumb L14007；accesser L13984–13985；`TPropertyTraits<refptr<TWargameInGameLogicManagerHandler>>` L12983–12986；L13072。
18. rd_mod-src 笔记（IATo3D 语义；不直接证明本 NDF 对象）：`archive/research/rd_mod-src/fpv.md` L153「company 的 UI ID 为零 | IA 与 IATo3D 异步注册」、L445「B53E90 只更新 IA…B54590…提交 XYZ/旋转…（IATo3D）」；`development/docs/FPV.md` L28；`live.h` L164/L227 注释；`native_factory.h` L272。
19. 旧标签：`core/class_gloss.py:139`「战争游戏·局内逻辑 AI→3D」；`docs/UNIT_SCHEMA.md` L606–609；`DEEP_COVERAGE.md` L382 本类 researching。
20. 搜过无直接命中：web_search `"TWargameInGameLogicIATo3D"` / `"TWargameIALogicAccesser"` / `"LogicIATo3D" Wargame Red Dragon` / `"InGameLogicManagerHandler" Wargame` / `Wargame Red Dragon NDF IATo3D logic handler` → 无本类文档；`archive/research` 的 WGRD-Mod-Toolkit / WRG-Patcher / rd_mod-src 代码文档对两个类名 0 命中（IATo3D 仅 rd_mod-src 的 fpv 笔记出现）。
21. 工具误读对照：`python core\ndf_explore.py object 115157` 输出 `LogicManagerHandler TransTableReference TRAN[299] MouseCursorAnimationPointerSelectionGreen`；`n.trans[299..302]` 是 Green/Red/Yellow/White 游标动画名。

---

## 7. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2（深度档案规格）、§3（子 Agent 只读规则）
- `docs/modules/DEEP_ERRATA.md` **E-001**（`0x09+0xAAAAAAAA` 是 IMPR import，不是 TRAN 下标）、E-004（相关口径）
- `data/reports/schema_reference.json` L26401–26417（本类）、L26355–26400（accesser）、L26419–26454（siblings）
- `data/schema/unit_schema/class_schema_all.json` L13661–13696；`data/reports/schema_classes.json`；`docs/UNIT_SCHEMA.md` L606–609
- `docs/modules/DEEP_COVERAGE.md` L8/L382/L398；`docs/modules/deep/TTypeListForPlane.md`（前邻 #115155 深档；格式参照）
- `docs/modules/deep/TInterfaceInGameResources.md` L114–115/L183/L190（Managers → `InGameLogicManagerHandler` → logicmanagers #0）
- `docs/NDF_DATA_GRAMMAR.md` L46–60（值类型；0xAAAAAAAA 旧口径以 E-001 为准）、L61–80（四条硬规则/标识）；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4（L75–94）、§3.2（L201）
- `archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99；`ReferenceTree.h` L88–117（IMPR/EXPR 读法）
- `archive/research/rd_mod-src/fpv.md` L153、L445；`development/docs/FPV.md` L28；`development/tools/runtime/fpv/live.h` L164/L227；`native_factory.h` L272
- `archive/shelved/reverse_engineering/re_rtti.txt` L12983–12986、L13072、L13850、L13883–13894、L13947、L13979、L13981–13985、L14007–14009；`re_xrefs.pkl`
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 FE70…ECDE）只读 PE 字符串/xref/RTTI/反汇编；未运行、未改
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 6b829a65…dc2c8）只读全量解析（core/ndf.py / ndf_explore.py / schema_audit.py）
- 全 VFS 只读：core/game_data.py（12,093 个 .ndfbin，0 错误）；`pc/ndf/patchable/ui/logicmanagers.ndfbin`（587 B）、`managers.ndfbin`（568 B）
- `archive/shelved/projects/editor/zh_labels.json` L1391/L1811；`core/class_gloss.py:139`
- web_search（查过但无本类文档；非直接证据）：[TK3600 Wargame wiki cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（仅泛泛 IA 说明）、[moddingSuite](https://github.com/is-consulting/moddingSuite)（NDF 工具）
- `data/modules/deep_state.json`：本类 researching（batch46）；siblings pending

---

## 8. 实验规格（全部 `not_run`；子 Agent 不启动游戏）

| id | 做什么 | 判读 |
|---|---|---|
| **TIGLIA-T1-slot299-to-300** | 备份 everything + logicmanagers；把 #115157 的 slot 0x1095E97 299→300（StrategicLogicManagerHandler，logicmanagers #5），rebuild；进局内、开菜单。A/B。 | 崩/UI 缺 → 被读且 typed handler 错型暴露；无变化 → 该字段可能只被边角路径用/没被读。 |
| **TIGLIA-T2-slot299-to-301-or-296** | 299→301（ShowRoom，logicmanagers #3）或 299→296（$/UI/Managers/InGameManagerHandler，完全不搭的类型）。看启动、进局内、投降/退出菜单、聊天。 | 越不相关越可能加载失败/崩；仍无变化 → 这些 UI 路径没真读/错误被吞。 |
| **TIGLIA-T3-remove-handler-prop** | 把 #115157 记录重写为仅 class_id(320)+END（24 B→8 B，rebuild）或删该属性；进局内+菜单+聊天。 | 加载失败/空指针/缺按钮 → 被用；无变化 → 当前入口不依赖它。 |
| **TIGLIA-T4-breakpoint-getter-and-singleton** | 断点 0x56C140（IATo3D getter）与 [0x204BA1C] 读点（0x11C5775 / 0x121A1BE / 0x12A3004 等）；主菜单→军械库→进局内（放单位/触发 company UI ID）→暂停/退出菜单→聊天→退出。记命中、栈、模式。 | 哪个动作命中、哪条栈读 → 真实消费者；0 命中则本次路径不用（可能别的模式/回放用）。 |
| **TIGLIA-T5-logicmanagers-chain-share** | 备份 logicmanagers；改 #0 的 OutGameLogicManagerHandler OREF（→null/删属性）分别进局内/展示厅/战略；再改 #1 的 OutGameLogicResources（共享）测试。 | 只局内坏 → #0 与局内相关；多模式坏 → #1 共享；无影响 → 链是遗留/弱依赖。 |
| **TIGLIA-T6-mode-switch-factory** | 断 0x1315750/0x1315220：记 call 0x90C250 返回（0..3）、bl（0xe6dce0）、最终 push 的 +0x1c/+0x20/+0x24 与 [0x20327A8]；覆盖战斗/展示厅/战略（若可进）/回放/退出。 | 可验证静态分支读法与各模式下该根激活时机。 |
| **TIGLIA-T7-accesser-singleton-null-dtor** | 断 0x1333C40（写 [0x204BA1C]）与 0x13239DD/0x1324550（清零）；记加载/退出/场景切换顺序与当时值；看 accesser 为空时消费函数是否判空。 | 若空时崩 → 生命周期要求顺序；可验证 TSingleton 装载时机。 |

## 9. 不确定项（open_questions）

1. 正常对局是否真的读本字段？静态有 13 读点+多条链，但未实测；是否只在菜单/退出/聊天等边角路径，还是每帧用？
2. `TWargameInGameLogicManagerHandler` 的 vtable+0x28（0x5146F0）返回 `[handler+0x10]`；+0x10 在 factory 0x1333D20 置 0、不是 NDF 字段。谁在运行期写它？是什么对象？一直是 0 会跳过还是崩？
3. 为什么局内 handler 只有继承的 `OutGameLogicManagerHandler`（+0xc）→共享 #1，而没有像战略的 `WorldLogicResources` 专属对象？局内状态是否全走 C++ 运行时，不在 NDF 资源？
4. 父 accesser 的 TSingleton 全局 `[0x204BA1C]` 何时设置/清空？消费函数是否判空（析构会清 0）？
5. 0x1315750 的 switch 值 0..3 分别对应什么游戏模式/界面状态？为什么 2→Strategic，0/1/3→InGame，越界又按 bl 选 ShowRoom/InGame？
6. 0x1315750 新建的 0x14 B 对象（vtable 0x1A1FE44、[0x20327A8]）是否就是 RTTI 的 `TCurrentGameplayLogicIATo3DManager`？未见独立类名注册证据，只是形态推断。
7. 「IA」官方展开是什么？本档按 IATo3D 家族与 rd_mod-src 笔记读作 IA(逻辑/AI)→3D(显示)，缺官方文本。
8. 三兄弟是否每次启动都同时实例化（#115156 一次性 OREF）、还是按模式懒建？是否都是 0x10 B 的接线单例？
9. OREF 入边只有 #115156；会不会有按类名的反射/工厂在运行期另建实例？EXE 只有 1 个类注册 + 1 个 factory，未发现其它构造 call。
10. 把 slot 改 300/301 的真实效果（错型/别 handler/空指针）？→ T1/T2。
11. 目标文件缺 export 或类型不对时，引擎加载失败还是静默跳过？
12. siblings（Strategic/ShowRoom）的档案（pending）应共享本节；它们是否结构全同？
13. 为什么 0x1A21D00（ShowRoom）/0x1A21E69（Strategic）的 `LogicManagerHandler` 同名串在 EXE 无 xref，而三个字段注册都用 0x1A21530？
14. logicmanagers #4（战略的 StartDateAsString + 3 个 proxy）说明战略有专属资源；局内是否本应有却没做/已废弃？
15. 这是不是旧版 Wargame（EE/ALB）遗留的 Wargame 命名空间单例？无历史版本对比，未证。
