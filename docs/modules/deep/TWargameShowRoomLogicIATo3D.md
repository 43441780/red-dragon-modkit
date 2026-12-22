# TWargameShowRoomLogicIATo3D — 战争游戏·展示厅逻辑 AI→3D（Wargame ShowRoom IA→3D 逻辑根 → UI ShowRoomLogicManagerHandler）

> **状态**：`needs_test` · **置信度**：`推测`（结构/计数/字节/唯一实例/唯一入边/IMPR 解析/VFS 唯一性/RTTI/类注册/工厂/vtable/字段注册/选择函数读点 **确定**；语义与运行时效果 **推断/未测**）
> **档案**：[TWargameShowRoomLogicIATo3D.json](../../../data/modules/deep/TWargameShowRoomLogicIATo3D.json) · 2026-12-22 · `deep-showroomlogicia3d`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 STRG / 16,219 TRAN / 328 IMPR / 13,043 import 引用 / 385,812 OREF 槽）只读全量复核；`data/reports/schema_reference.json`；全 VFS 12,093 个 `.ndfbin` 只读解析（0 错误）；`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；Build 131544）只读字符串/xref/RTTI/反汇编；11 个 `_ndfL_*.orig` 历史包逐包复核。**本轮不启动游戏、不改 NDF；`tests` 全部 `not_run`。只写了本档案对应的 JSON + MD 两个文件。**
> **勘误口径**：`0x09 + 0xAAAAAAAA + u32` 是 **IMPR import**（尾随 4 字节 slot），不是 TRAN 下标（DEEP_ERRATA E-001/E-004）。本类唯一字段正属于这一类；旧显示 `TRAN[301] MouseCursorAnimationPointerSelectionYellow` 作废。

## 0. 一句话

**`TWargameShowRoomLogicIATo3D` 是 Wargame 命名空间里三个「逻辑 IA→3D 根」（InGame / Strategic / ShowRoom）中的 ShowRoom（军械库/组牌界面）一支；全库只有 `#115159` 一个对象（class_id 322，非 top-level，1 个声明字段）。唯一字段 `LogicManagerHandler` 是**类型化 IMPORT 引用**（slot 301 → `$/UI/LogicManagers/ShowRoomLogicManagerHandler` → UI 层 `logicmanagers.ndfbin` 的 `#3 TWargameShowRoomLogicManagerHandler`），不是 TRAN、不是 ObjectReference。它的唯一 NDF 入边来自顶层 `TSingleton` 访问器 `TWargameIALogicAccesser #115156`（C++ 全局 `[0x204BA1C]`）；选择函数 0x1315750 只在「无 TLaunchMapHelper 上下文 / 枚举越界」的 fallback 且 `0xE6D610()==11` 时选到它，选中指针存入 `[0x20327A8]+0x10`。它本身不存行为参数，只是 ShowRoom 逻辑根 ↔ UI 逻辑管理器处理器的一条接线。**

| 项目 | 全量复核结果 |
|---|---:|
| 实例 | **1**：`#115159`（class_id **322**） |
| 类计数排名 | **232 / 375**（231 个类更多；**144** 个类同为 1 实例） |
| 声明属性 | **1**：`LogicManagerHandler`（prop_id **1758**） |
| 填充 | **1 / 1**（100%）；无空对象、无其它属性 |
| 物理类型 | `0x09` Reference → `0xAAAAAAAA`（IMPR）+ u32 slot **301**；**不是** OREF/TRAN |
| 标识特征 | 唯一实例、非 top、无 EXPR、无 ControllerName/_ShortDatabaseName/ClassNameForDebug |
| top-level | **0 / 1**（不在 TOPO；父 #115156 在 TOPO 0 基第 **24,644**） |
| 入边 / 出边 | OREF 入 **1**（`#115156.ShowRoomLogicIATo3D`）/ OREF 出 **0**；import 出 **1** |
| 对象字节 / 偏移 | **24 B** @ 解压数据 **17,391,287**（0x1095EB7）；slot 值在 17,391,303（0x1095EC7） |
| 全 VFS | 12,093 个 `.ndfbin` 中仅 `everything.ndfbin` 含本类（1 实例）；全 VFS 只有 2 条 IMPR import 指向 `$/UI/LogicManagers/ShowRoomLogicManagerHandler`（本类 + managers #2） |
| T-34-85M `#19914` 可达 | **0**（前向闭包 295 对象 / 107 类不含） |
| 是否单位模块 | **否**（不在 Modules、`/unit` 不可达、`data/editor/project.json` 0 命中） |

---

## 1. 它是什么：唯一实例、全部字节、父对象

### 1.1 类与唯一实例

- CLAS index **322**；唯一声明 PROP **1758** 名为 `LogicManagerHandler`（class_id 322；schema 类型 `TransTableReference`——工具旧称，实为 import）。
- 全类只有 `#115159` 一个对象：`top=False`、恰好 1 个属性；无 `_ShortDatabaseName`、`ClassNameForDebug`、`ControllerName` 等名字/控制器字段。
- 它是 `TWargameIALogicAccesser` 的 **3 个 OREF 子对象之一**（另两个是 `TWargameInGameLogicIATo3D #115157`、`TWargameStrategicLogicIATo3D #115158`）。三兄弟同构：class 320/321/322，各 1 实例、各 1 属性 `LogicManagerHandler`（prop 1756/1757/1758）、各 1 条 import（slot 299/300/301）。
- 不是 `TEnumFromNDF`；没有 `Values`、没有 List<TableString>、没有 EXPR 导出名。也不是 top-level 词表；它非 top、有 1 条 OREF 入边、实际参与运行时 accesser 链路。

### 1.2 唯一字段 `LogicManagerHandler`

| 项 | 值 |
|---|---|
| prop_id | **1758**（class_id 322） |
| 原始字节 | `09 00 00 00 aa aa aa aa 2d 01 00 00`（0x09 T_REFERENCE → 0xAAAAAAAA IMPORT → slot 301） |
| schema 标注 | `TransTableReference`（`schema_reference.json` L26437–26454；`class_schema_all.json` L13834–13845） |
| schema 直译 | 逻辑管理器处理器（`meaning_source: auto-full`）——**不是语义证据** |
| 实际含义 | 指向 UI 层 `$/UI/LogicManagers/ShowRoomLogicManagerHandler` 的**类型化 refptr**（EXE RTTI：`TPropertyTraits<refptr<TWargameShowRoomLogicManagerHandler>>`，re_rtti L13517–13520；`TPropertyFastAndDumbReadWriteField<refptr<...>>` L13553） |
| 唯一值 | raw u32 **301**（0x12D）；该 IMPR slot 在 everything 全库**只被本字段用 1 次** |
| 旧误读 | `n.trans[301] = MouseCursorAnimationPointerSelectionYellow`。**作废**（E-001）；299/300/302 分别是 Green/Red/White 的游标动画名，纯属同下标巧合 |
| 修改 | 只改解压数据 **17391303（0x1095EC7）** 的 4 字节 u32 slot；保留 `09 00 00 00 aa aa aa aa` 前缀 |

### 1.3 原始字节与偏移（#115159，24 B，解压偏移 0x1095EB7）

```text
42 01 00 00   class_id = 322 (TWargameShowRoomLogicIATo3D)
de 06 00 00   prop_id  = 1758 (LogicManagerHandler)
09 00 00 00   value type = 0x09 T_REFERENCE
aa aa aa aa   IMPORT kind marker（不是 TRAN）
2d 01 00 00   import slot = 301（0x12D）
ab ab ab ab   END_MARK
```

- 对象起点 **0x1095EB7**（17,391,287）；slot 在 **0x1095EC7**（17,391,303）；记录 24 B，改 slot 不改长度、不用移动其它对象。
- 前邻 `#115158 TWargameStrategicLogicIATo3D`（0x1095E9F，24 B）、`#115157 TWargameInGameLogicIATo3D`（0x1095E87，24 B）、`#115156 TWargameIALogicAccesser`（0x1095E43，68 B）；后邻 `#115160 TModernWarfareUnitRatioDescriptor`（0x1095ECF，516 B）。对象按 id 顺序连续存放，id 是隐式序号（不在记录里）。
- 解压数据中 u32 `115159` **只出现 1 次**：偏移 **0x1095E7B**，正好是 `#115156.ShowRoomLogicIATo3D` 的 OREF 值；没有 TOPO 条目、没有 EXPR 条目。

### 1.4 父对象：顶层 `TWargameIALogicAccesser #115156`

| 父字段 | prop_id | OREF 值 (oid, class) | 值偏移 |
|---|---:|---|---|
| `InGameLogicIATo3D` | 1753 | (115157, 320) | 0x1095E53 |
| `StrategicLogicIATo3D` | 1754 | (115158, 321) | 0x1095E67 |
| `ShowRoomLogicIATo3D` | 1755 | **(115159, 322)** | **0x1095E7B** |

- `#115156`：class 319，**top=True**（TOPO 0 基第 **24,644** / 30,258；1 基 24,645），**无 EXPR**；68 B @ 0x1095E43；声明 3 属性全填（3/3）。是 Wargame 命名空间的 `TSingleton`（EXE RTTI：`TSingleton<TWargameIALogicAccesser>::Meta`，L13985）。
- EXE：类注册 **0x1328880** → class desc `[0x2060D98]`；工厂 **0x1333BD0**（0x28 B）在 **0x1333C40** 把 `[0x204BA1C]` 写成 this；字段注册 **0x1340F50** 的偏移依次是 **0x1c / 0x20 / 0x24**（InGame / Strategic / ShowRoom）。0x28 B 的实例里 `+0x0c` 是 TSingleton 子对象，真正的 mode 字段在 `+0x1c..+0x24`。
- 三个子对象 **非 top、无 EXPR**：只能从 `#115156` 的 OREF 关联到；全库唯一 `TWargameIALogicAccesser` 实例就是 #115156。
- **TOPO 索引订正**：本轮直接解 TOPO 数列复核，`topos.index(115156) == 24644`（不是前档写的 24,688；`topos[24688] = #20881 TDebugModuleDescriptor`）。`#115157–#115159` 均非 top，所以 TOPO 在 #115156 的下一条直接跳到 #115160。见 §12。

---

## 2. 它接向谁：IMPR 301 → UI 层 ShowRoom 逻辑管理器处理器

### 2.1 `IMPR[301]` 解析

`0x09` 后跟 `0xAAAAAAAA`：按 WRG-Patcher `NativeValueLayout.h` L94–99 这是 **import**（4 字节 slot；不是 OREF/TRAN）。用 everything 的 `IMPR` 段 ReferenceTree（节点 = u32 token + u32 slot + u32 childCount + childCount×u32 相对偏移；相对 node+12；`ReferenceTree.h` L11–117）解析：

```text
IMPR[299] = $/UI/LogicManagers/InGameLogicManagerHandler
IMPR[300] = $/UI/LogicManagers/StrategicLogicManagerHandler
IMPR[301] = $/UI/LogicManagers/ShowRoomLogicManagerHandler     ← 本类
```

- everything 的 IMPR：**328 个 slot 全被使用**（368 个节点），共 **13,043 条** import 引用（递归含 List/Map 内）；slot 301 用 1 次。
- 目标不是对象号，而是 **跨文件导出路径**。在 VFS 的 `pc/ndf/patchable/ui/logicmanagers.ndfbin` 的 EXPR 里：

| EXPR slot | 路径 | 对应对象 |
|---:|---|---|
| 0 | `$/UI/LogicManagers/InGameLogicManagerHandler` | #0 `TWargameInGameLogicManagerHandler` |
| 1 | `$/UI/LogicManagers/OutGameLogicManagerHandler` | #1 `TWargameOutGameLogicManagerHandler` |
| **3** | **`$/UI/LogicManagers/ShowRoomLogicManagerHandler`** | **#3 `TWargameShowRoomLogicManagerHandler`** |
| 5 | `$/UI/LogicManagers/StrategicLogicManagerHandler` | #5 `TWargameStrategicLogicManagerHandler` |

- 全 VFS 解析：只有 `everything.ndfbin` 含 `TWargameShowRoomLogicIATo3D`（1 实例）；`TWargameShowRoomLogicManagerHandler` 只在 `logicmanagers.ndfbin`（1 实例，class 3，#3）。
- 全 VFS 的 IMPR 扫描：恰好 **2 条** import 指向 `$/UI/LogicManagers/ShowRoomLogicManagerHandler`——everything slot 301（本类）与 **managers.ndfbin slot 5（#2 TUIWargame2ShowRoomManagerHandler）**；两条各只被 1 个字段用。`logicmanagers.ndfbin` 只有 EXPR 3 这个导出路径，没有对它的 import。
- 原始字节 grep（不解压）全 VFS 为 0——`.ndfbin` 是压缩的，必须 `core/ndf.py` 解析后才是 1 文件 1 实例。别因 raw grep 0 命中就说没有。

### 2.2 UI 层目标：`logicmanagers.ndfbin`（587 B；sha256 `995ee2c7…4231`）

6 类 / 6 对象，全部 top=True。与本类相关的链：

```text
everything #115159.TWargameShowRoomLogicIATo3D
  LogicManagerHandler  IMPORT 301  →  $/UI/LogicManagers/ShowRoomLogicManagerHandler
        ↓
logicmanagers.ndfbin #3 TWargameShowRoomLogicManagerHandler   (class 3; top; EXPR3; offset 104)
  OutGameLogicManagerHandler   OREF (1,1) → #1                (prop 2; 继承字段 @ +0xC)
        ↓
#1 TWargameOutGameLogicManagerHandler                       (class 1; top; EXPR1; offset 68)
  OutGameLogicResources        OREF (2,2) → #2                (prop 1; +0x10)
        ↓
#2 TWargameOutGameLogicResources                            (class 2; top; 0 属性空对象; offset 96)
```

- **#3 的记录**：`03000000 02000000 09000000 bbbbbbbb 01000000 01000000 abababab`（class 3；prop 2；OREF→(1,1)；END）。
- **#1 共享**：OREF 入边 3 条——来自 #0（InGame）、#3（ShowRoom）、#5（Strategic）三个 mode handler。**不要原地改 #1**。
- **#2 只被 #1 引用 1 次**；0 属性空对象，本身没有可改字段。
- #0 InGame → `OutGameLogicManagerHandler`（prop 0）→ #1；#5 Strategic → `OutGameLogicManagerHandler`（prop 7）→ #1，且另有 `WorldLogicResources`（prop 8）→ **#4 `TUIModernWarfareStrategicWorldLogicResources`**（StartDateAsString `'11/09/2001 06:00'`；AreaManagerProxy/MoveOrderManagerProxy/ReinforcementArrowManagerProxy = IMPR 0/1/2 → `$/M3D/Scene/CampagneDynamique*Proxy`）。
- **ShowRoom handler 没有战略 #4 那样的专属资源对象**：在 NDF 上 ShowRoom 与 InGame 的 handler 都只有共享的 OutGame 链（1 个 OREF）；ShowRoom 的资源在 managers.ndfbin #2（见 §2.3）。

### 2.3 并行的 UI 入口：`managers.ndfbin #2 TUIWargame2ShowRoomManagerHandler`

`pc/ndf/patchable/ui/managers.ndfbin`（568 B；sha256 `1e3129eb…d569`）4 类 4 对象全 top；EXPR {0 InGameManagerHandler, 1 OutGameManagerHandler, 2 ShowRoomManagerHandler, 3 StrategicManagerHandler}。其中 **#2（offset 140）有 4 个字段**：

| 字段 | 类型 | 值 / 去向 |
|---|---|---|
| `OutGameManagerHandler` | OREF | → #1 `TUIWargame2OutGameManagerHandler`（被 #0/#2/#3 共享，3 条入边） |
| `ShowRoomResource` | IMPORT 4 | `$/UI/Components/ShowRoomResourceWargame2` → components.ndfbin **#2400 `TUIWargame2ShowRoomResources`**（top，15 props） |
| **`ShowRoomLogicManagerHandler`** | **IMPORT 5** | **`$/UI/LogicManagers/ShowRoomLogicManagerHandler` → logicmanagers #3（与本类同 target）** |
| `CameraMoverManager` | IMPORT 6 | `$/Camera/CameraMoverManager` → misc/basecamera.ndfbin **#54 `TCameraMoverManagerModernWarfare`** |

即：**ShowRoom 在 UI 管理器层还有一个并行入口**，它 import 同一个 logicmanagers #3。逻辑侧的 `TWargameShowRoomLogicIATo3D` 与 UI 侧的 `TUIWargame2ShowRoomManagerHandler` 是两条独立路径指向同一个 handler。managers.ndfbin 的另外 3 个对象： #0 InGame 有 `InGameResource` IMPORT 0、`InGameLogicManagerHandler` IMPORT 1；#1 OutGame 有 `OutGameResource` IMPORT 2、`OutGameLogicManagerHandler` IMPORT 3；#3 Strategic 有 `Resources` IMPORT 7、`StrategicLogicManagerHandler` IMPORT 8。本轮只对 ShowRoom 这条做了逐字段复核。

### 2.4 旧 TRAN 名是误读（E-001）

| 下标 | 旧显示（错） | 真实含义 |
|---:|---|---|
| 299 | MouseCursorAnimationPointerSelectionGreen | `$/UI/LogicManagers/InGameLogicManagerHandler`（InGame 子对象） |
| 300 | MouseCursorAnimationPointerSelectionRed | `$/UI/LogicManagers/StrategicLogicManagerHandler`（Strategic 子对象） |
| **301** | **MouseCursorAnimationPointerSelectionYellow** | **`$/UI/LogicManagers/ShowRoomLogicManagerHandler`（本类）** |
| 302 | MouseCursorAnimationPointerSelectionWhite | （另一 TRAN token；非本类） |

`schema_reference` 的 sample 名字正是 `TRAN MouseCursorAnimationPointerSelectionYellow`。`python core\ndf_explore.py object 115159` 输出 `LogicManagerHandler TransTableReference TRAN[301] MouseCursorAnimationPointerSelectionYellow`。这是把 import slot 当 TRAN 下标造成的假象，不是本类的值。

---

## 3. 运行时：EXE 静态证据（类 / vtable / 单例 / 选择函数）

### 3.1 类、基类、工厂、vtable

- **RTTI**：`re_rtti.txt` L13982 `.?AVTWargameShowRoomLogicIATo3D@Wargame@Eugen@@`；siblings L13981/13983；accesser L13984/13985；property traits L13891–13894（refptr<ShowRoom IATo3D>）与 L14009（`TPropertyFastAndDumbReadWriteField<...>`）。
- **类名**：plain 字符串 VA **0x1A21CBC**（file 0x16210BC），唯一 xref `0x1328DB3 push 0x1A21CBC`，在类注册函数 **0x1328D50** 里。
- **类注册 0x1328D50**：若 [0x2060370]（TCommonGameplayLogicIATo3D 基类描述符）==0 先 call 0x1315470；分配 **0xAC** 类描述符；push 0、**0x10**（实例大小）、类名、**factory 0x1334000**、**基类 [0x2060370]** → call 0x54F140 → 存 **`[0x2060DA8]`**（类描述符全局）。
- **`[0x2060DA8]` 的 8 个 imm32 命中**：0x131AC21（类描述符 getter 0x131AC20：`mov eax,[0x2060DA8]; ret`）、0x1323247 / 0x13253A6（析构/清理）、0x1328D82（注册读）、0x1328DCB（注册写）、0x1328DE1（失败清 0）、0x1334026（工厂读）、0x13410B3（字段注册读）。
- **基类**：[0x2060370] = **`TCommonGameplayLogicIATo3D`**（0x1315470 创建；name VA 0x1A1FE48；工厂 0x4DE3B0 直接 `ret 0`；基类 ctor 0x1315200 写基 vtable 0x1A1FDFC）。三兄弟都用此基类；类 319（accesser）与 320/321/322 是并列不同类。
- **工厂 0x1334000**：`mov ecx,[0x2060DA8]` → `push 0x10` → call 0x556F90（分配）→ call 0x1315200（基类 ctor）→ `mov [esi],0x1A21438`（vtable）→ `mov dword ptr [esi+0xc],0` → 返回。对象仅 16 B。
- **vtable 0x1A21438**：index0=`0x1325340`（析构；会 decref `[esi+0xc]` 的 refptr）、index2=`0x131AC20`（类描述符 getter）、**index10 / +0x28 = `0x56C140`**（`mov eax,[ecx+0xc]; ret` → 返回 `LogicManagerHandler`），其余槽为 TBaseClass 通用方法（0x5690B0 等）。vtable 直接 xref 2 处：0x1325365（dtor 写 vtable）、0x1334048（factory 写 vtable）。
- **字段注册 0x13410B0**：`mov esi,[0x2060DA8]; push 0xc; push 0; push 0x1A21530('LogicManagerHandler'); call 0x12C36B0; call 0x5658A0`；偏移 **0xC** 与 factory 的 `[esi+0xc]=0`、getter 的 `[ecx+0xc]` 三处吻合。
- **typed 字段构造器**：ShowRoom **0x12C36B0**、InGame 0x11FB2D0、Strategic 0x131B0E0 —— 同名同偏移但 C++ 类型不同（`refptr<TWargameShowRoomLogicManagerHandler>` vs 各自 handler），不能互换。
- **字段名串 VA 0x1A21530**：三个字段注册共用（xref 0x1340FBB InGame / 0x13410BB ShowRoom / 0x13410EB Strategic）。

### 3.2 `TWargameIALogicAccesser` 单例与 [0x204BA1C]

- 类注册 **0x1328880**（name 0x1A21474；class desc `[0x2060D98]`；大小 **0x28**；factory **0x1333BD0**；base [0x2011CD4]）。
- 工厂 0x1333BD0：分配 0x28；call 0x54EC90 基类 ctor；建 TSingleton 子对象（vtable 0x1A21340→0x1A21374）；**`[0x204BA1C] = this`（0x1333C40）**；`[edi+0x1c] / [edi+0x20] / [edi+0x24] = 0`。字段注册 0x1340F50：`+0x1c InGameLogicIATo3D`、`+0x20 StrategicLogicIATo3D`、`+0x24 ShowRoomLogicIATo3D`（field ctor 0x131B2E0）。
- **`[0x204BA1C]` 的 16 个 .text immediate 命中**（本轮 `find_imm` 复核）：
  - 写：`0x1333C40`（赋 this）；清 0：`0x13239DD`、`0x1324550`。
  - 8 个直接字段读：`0xBBA8C7` (+0x1c)、`0xBBA9ED` (+0x1c)、`0xC12032` (+0x20)、`0xC13AB1` (+0x20)、`0xC1CCCF` (+0x1c)、`0x11C5767` (+0x1c)、`0x121A1AE` (+0x1c)、`0x12A3000` (+0x20)。
  - 3 个选择函数读：`0x1315818` (+0x20 → `0x131581C`)、**`0x1315849` (+0x24 → `0x131584D` push)**、`0x131585F` (+0x1c → `0x1315863`)。
  - 2 个生命周期读：`0x13239BC`、`0x132452F`（读 +0xc 的 TSingleton 子对象，析构类）。
- **结论：accesser+0x24 的唯一读点就是选择函数的 0x1315849/0x131584D；8 个直接字段读点全部只读 +0x1c/+0x20。** ShowRoom 桥没有像 InGame/Strategic 那样的直接字段消费者。
- xref 表是 `.text` 绝对立即数索引；有的地址落在 `mov` 指令立即数中间（如 0xC12032 对应 0xC12031 起 `a1 1c ba 04 02`），不要拿该地址直接起反汇编；`re_xrefs.pkl` 不覆盖 `.data` 全局，本轮用 `.text` immediate 扫描补全。

### 3.3 选择函数 `0x1315750`：ShowRoom 只在 fallback + 状态 11 时被选

```
0x1315750:
  eax = [0x202A8F0]                  ; TLaunchMapHelper 单例
  esi = [eax+0x54]                   ; 上下文对象
  bl  = (0xE6DCE0() != 0)            ; = (0xE6D610() == 0xB)
  if esi == 0: goto 0x1315821         ; fallback
  key = 0x4E6E60(...); obj = 0x90C460(esi,key)
  if obj == 0: goto fallback
  e = 0x90C250(obj); if e > 3: goto fallback
  jump [0x1315880 + e*4]:
      0 → 0x13157D4 → push [accesser+0x1c]   ; InGame
      1 → 0x13157D4 → push [accesser+0x1c]   ; InGame
      2 → 0x13157F4 → push [accesser+0x20]   ; Strategic
      3 → 0x13157D4 → push [accesser+0x1c]   ; InGame
fallback 0x1315821:
  alloc 0x14 B   ; via 0x529250
  if bl != 0: 0x131583C → 0x1315847 mov ecx,[0x204BA1C] → 0x131584D push [ecx+0x24]  ; ← ShowRoom
  else:       0x1315852 → 0x131585F mov ecx,[0x204BA1C] → 0x1315863 push [ecx+0x1c]  ; InGame
  call 0x1315220 (ecx = 新对象, arg = 选中的 IATo3D*)
```

- `0x1315750` 在 .text 的**唯一静态 call 是 0xAAF3F4**，在 `TGameplayServices` ctor **0xAaf170** 内（TGameplayServices 同时 mov `[0x202CFA8]=this`）。是否每次切模式/进军械库时重新构造 `TGameplayServices`、0x1315750 会跑几次，静态不能定。
- 被选中的指针交给 **0x1315220**（0x14 B 对象 ctor）：`[0x20327A8] = this`（0x1315269），`[this+0x10] = arg`（0x1315280），vtable 0x1A1FE44。RTTI 有 `TCurrentGameplayLogicIATo3DManager`（L13852）与 `TSingleton<...>`（L13853），**极可能**就是这个对象（按名字/形态推断，未见独立类名注册证据）。
- `[0x20327A8]` 在 .text 有 **44 个 imm32 命中**，被大量 IA→3D 同步/显示对象引用；例如 batch46 IALogicAccesser 深档按 RTTI/ctor 对应的 `0x1319640 TCommonInGameAlliancesRelationsLogicIATo3D`、`0x1354230 TModernWarfareInGameMinimapFlareIATo3D`、`0x1314AB0 TCommonGamePhaseManagerLogicIATo3D`、`0x1314BB0 TCommonGameplayGameplayServicesLogicIATo3D`、`0x1317DC0 TNotifyCreateDestroyMainThreadUnitLogic`、`0x1317F30 TUnitIsInWorldMainThreadUnitLogic`、`0x1315E90 TCommonGameplayNetworkActionManagerLogicIATo3D`、`0x1315F60 TCommonGameplayReplayLogicIATo3D`。本档没有逐个反编译这些消费者。
- **ShowRoom 分支的语义仍是代码分支反推**：静态只知「fallback 且 `0xE6D610()==11`」会 push accesser+0x24；没有任何字符串/符号证明 11 就是 ShowRoom 界面态。

### 3.4 状态 getter `0xE6D610` 与 `0xE6DCE0`

- `0xE6DCE0` = `call 0xE6D610; cmp eax,0xB; sete al; ret`。
- `0xE6D610`：`esi=[0x202A8F0]`；空→0；否则 `call 0xE6C4A0(esi,&var)`，取返回对象 `[eax+0x14]`，`dec eax; cmp eax,5; ja → 0`；6 项跳表 0xE6D710：
  - (=0) → 1；(=1) → 子分支；(=2) → 7 或 8（取决于 `[esi+0x54]` 是否非空）；(=3) → 9；(=4) → 10；(=5) → 0xE6D6EB `mov eax,0xB` → **11**。
  - 子分支：`esi=[esi+0x54]`；空→3；否则 `0x90C250` 的 0..3 跳表 0xE6D728 → 3/2/9/4。
- **11 只在 `0xE6C4A0` 返回对象 +0x14 == 6 的外层状态分支出现**；该对象是什么类、枚举 6 的语义未知（open question）。0xE6D610 的其它返回值（1/2/3/4/7/8/9/10）也未命名。

### 3.5 UI handler 类 `TWargameShowRoomLogicManagerHandler`

- **RTTI** L13987；类名 VA **0x1A21CF0**，xref 0x1328E63，在注册函数 **0x1328E00** 内；分配 0xAC 描述符，push 0x14 / 0x1A21CF0 / factory 0x1334080 / 基类 [0x2060D80] → descriptor **[0x2060DA4]**。
- **基类 [0x2060D80]**（名串 0x1A21144，注册 0x13287D0，工厂 0x4DE3B0，字段注册 0x1340F20 `OutGameLogicManagerHandler`）——由 RTTI 名为 `TWargameGameplayLogicManagerHandler`；与 InGame handler 同父。
- **工厂 0x1334080**：alloc **0x14**；call 0x13109A0（基类 ctor）；`[esi+0xc]=0`；`mov [esi],0x1A21408`（vtable）；`[esi+0x10]=0`。
- **vtable 0x1A21408**：slot0=0x1325410（析构）、slot2=0x12C32C0（`mov eax,[0x2060DA4]; ret` 类描述符 getter）、**slot10 / +0x28 = 0x5146F0**（`mov eax,[ecx+0x10]; ret`）。0x5146F0 有 **64 个 call xref**，但它是 InGame 与 ShowRoom 两个 handler 的 vtable 共用地址（不能凭 xref 分 mode）。
- **重要**：handler 的 vtable+0x28 getter 返回的是 `[handler+0x10]`，**不是** NDF 字段 `OutGameLogicManagerHandler`（在 `+0xC`）；`+0x10` 在 factory 0x1334080 里被置 0、不是 NDF 字段，谁在运行期写它未定位（与 InGame handler 相同的问题）。不要混 +0xC 与 +0x10。
- ShowRoom handler 的 NDF 字段只有继承来的 `OutGameLogicManagerHandler`（+0xC）→ #1；没有战略 #4 那样的 `WorldLogicResources`。

---

## 4. 历史层（11 个 `_ndfL_*.orig`，逐包复核）

| 构建 | accesser id | 本类 object id | slot | 解压偏移 | 备注 |
|---|---:|---:|---:|---:|---|
| 48574, 49125, 49964 | 104563 | 104566 | 298 | 15,791,746 | 同字节除 slot |
| 58710 | 109635 | 109638 | 299 | 16,567,660 | 同 |
| 59095 | 109836 | 109839 | 299 | 16,580,268 | 同 |
| 59638, 68335, 72352, 116084 | 109838 | 109841 | 299 | 16,580,488 | 同 |
| 130278, 131544 | 115156 | **115159** | **301** | 17,391,287 | 当前 |

- 11 个包全部：每个版本有且仅有 1 个 `TWargameShowRoomLogicIATo3D`（class 322）、恰 1 个字段 `LogicManagerHandler`（prop 1758）、1 条 OREF 入边（同版 accesser 的 `ShowRoomLogicIATo3D`）、1 条 import 且该 slot 的 IMPR 解析都等于 `$/UI/LogicManagers/ShowRoomLogicManagerHandler`。
- slot 随版本变（298 → 299 → 301），对象 id 也变；**一切按 IMPR 路径解析，别硬编码 301**。对象 id 变小/大与 slot 变化无关。
- 旧版里 `#104566` 等也是 `top=False`、24 B、无 EXPR；只有当前 Build 的 EXE 地址分析适用于 131544。

---

## 5. 语义：ShowRoom 是什么

- 同族深档把 ShowRoom 定作**军械库/组牌界面**（Armory / deck builder）：`TShowRoomDeckRuleManager`（组牌规则：45 点 / 9 分区等）、`TShowRoomNdfDeckManager`（6 副预置牌组）、`TShowRoomDeckSerializer`（牌组码）、`TUIWargame2ShowRoomManagerHandler`、`TUIWargame2ShowRoomResources`、`TShowRoomArmory`、`TShowRoomDeckBuildingScreen`、`TShowRoomUnitSpawnManager` 等。社区资料也把 Armory 描述成游戏内查看全部单位的地方。
- 这不是 Mod Toolkit 的 "Showroom" 标签页（那个是工具的工作区）；也不是战场里的 3D 展示场景。
- 推断链：类名 `TWargameShowRoomLogicIATo3D`、父 accesser 的同族三件套（InGame/Strategic/ShowRoom）、`TShowRoom*` UI 类命名、选择函数状态 11 的 fallback 分支、handler 的 `ShowRoomLogicManagerHandler`。**没有官方文字定义**；因此「11 = ShowRoom 状态」只是反向读法，未实测。
- 实际作用推断：作为 ShowRoom 模式的 IA→3D 逻辑根，把逻辑侧对 UI 层 `TWargameShowRoomLogicManagerHandler` 的访问接到一个字典型对象上；真正的逻辑/资源在 handler 类与其运行期指针，不在本 NDF 对象。是否在正常游戏流程中真的走到 ShowRoom 分支，见 open_questions。

---

## 6. 怎么用 / 怎么改

### 6.1 只读定位

- 不在 `/unit`：非模块、无 ControllerName/`_ShortDatabaseName`/`ClassNameForDebug`、无 EXPR、非 top。`data/editor/project.json` 对 115159 / 类名 / accesser 均 **0 命中**。
- 不在 T-34 链：Unit_T34_85M **#19914** 的前向 OREF 闭包 = **295 对象 / 107 类**，不含 `#115159` 或 `#115156`。
- 可在表编辑器/只读工具按类名看唯一行，或：
  - `python core\ndf_explore.py class-objs TWargameShowRoomLogicIATo3D` → 仅 `#115159`
  - `python core\ndf_explore.py object 115159` → 会误显示 `TRAN[301] MouseCursorAnimationPointerSelectionYellow`
  - `python core\ndf.py data\ndf\everything.ndfbin objects TWargameShowRoomLogicIATo3D`
- 看链路：先看 `#115156`（TOPO 0 基 24,644 的 `TWargameIALogicAccesser`，3 个 OREF），再看 `#115159`；然后按 §2.1 解析 `IMPR[301]` 到 `logicmanagers.ndfbin` 的 `#3`。

### 6.2 想改「接线」：只有 4 字节可动

1. 备份 `everything.ndfbin`（以及下游 `logicmanagers.ndfbin`）。
2. 改解压数据 **0x1095EC7（17391303）** 的 u32：`301 → ???`。**保留** `09 00 00 00 aa aa aa aa` 前缀；不要写 TRAN 名/下标，不要写成 OREF。
3. `core/ndf_edit.NdfEditor.set_scalar` 对 `0xAAAAAAAA` 会抛 `TypeError: unsupported scalar type 0xaaaaaaaa`——只能 raw patch（`core/ndf_container` / `core/ndf_build`）后 rebuild/重压；跑 `check`。
4. `everything.ndfbin` 的 IMPR 是**本文件**的 slot 表；不要拿别的文件 slot 号。可选的同族目标只有 300/299（见 §2.1），类型不匹配（字段是 typed `refptr<TWargameShowRoomLogicManagerHandler>`）→ 高风险实验，不推荐当"正常改法"。
5. 这是全局单例链的一环，**不能按单位/卡组隔离**；改动影响整个游戏加载。

### 6.3 更值得看的运行时/下游

- 要验证本对象何时被选：断点在 **0x1315750**（在 0x131584D 看 push [ecx+0x24]）、**0x1315220**（ctor）、0x1315847；记录 `[0x202A8F0]+0x54`、`0xE6D610()` 返回、`0x90C250` 返回、最后 `[0x20327A8]+0x10`。见 tests SRLIA-T1/T4。
- 要改 ShowRoom UI 的逻辑表现：NDF 侧可改的是 `logicmanagers.ndfbin`：
  - `#3` 的唯一字段 `OutGameLogicManagerHandler`（prop 2，OREF→#1）是它的 NDF 字段；改它需改 OREF target。
  - `#1` 被 #0/#3/#5 共享 3 条 OREF；**不要原地改 #1/#2**，要试就整份备份（能 clone 但需重指多条 OREF 并注意 export）。
  - ShowRoom 没有专属 logicmanagers 资源对象；资源在 managers.ndfbin #2 的 `ShowRoomResource`（components #2400 `TUIWargame2ShowRoomResources`，15 props）和 `CameraMoverManager`（basecamera #54）处。
  - 若改 `managers.ndfbin #2.ShowRoomLogicManagerHandler` 的 import slot 5，可得到 UI 入口的 A/B（注意该文件 IMPR 的 5 是 ShowRoom 路径，1 是 InGame 路径、3 是 OutGameLogicManagerHandler）；见 SRLIA-T7。
- 要验证 handler 的 +0x10：对 0x5146F0 下断并区分 ShowRoom handler；对 handler+0x10 写 watch。见 SRLIA-T5。

### 6.4 克隆 / 共享 的注意

- **不要克隆 #115159**：全库只有 1 实例，非 top、无 EXPR，唯一 NDF 入边是 `#115156.ShowRoomLogicIATo3D`；clone 出来没有入口。若要试验 clone，必须把 `#115156.ShowRoomLogicIATo3D`（OREF 8 B：oid `115159` + class `322`，值 @0x1095E7B）改为新 oid，并保证 accesser 仍被加载成 TSingleton；未验证。
- 当前对象本身**没有共享入边**（只有父 #115156 一条）；但它的 import **目标** #3 被 `managers.ndfbin` 的另一条 import 共享，其下游 #1 又被 3 个 mode handler 共享。编辑下游要更小心。
- 它不引用任何单位/公司/状态机模块/资源描述符；`ObjectReference` 出边 0。别想由此接到 TUniteDescriptor / StateEngine / TIAStratModuleDescriptor。

---

## 7. 坑（易错点）

1. **`0x09+0xAAAAAAAA+301` 是 IMPR import，不是 TRAN[301]。** `n.trans[301]='MouseCursorAnimationPointerSelectionYellow'`、schema sample、`ndf_explore` 输出全是 E-001 的旧工具误读。真实路径 `$/UI/LogicManagers/ShowRoomLogicManagerHandler`。
2. **不是 ObjectReference**：没有 (oid,class) 的 8 B、不能进 OREF 列表；只有 4 B slot。也不能写成普通字符串/TRAN。
3. **不是模块**：无 ControllerName、无 `_ShortDatabaseName` / `ClassNameForDebug` / EXPR；非 top；T-34 闭包不含；`/unit`、`project.json` 不可达；不能挂 `Modules`。
4. **别把 schema 直译当语义**：`逻辑管理器处理器` 只是 auto-full 直译；它是 UI 层 `TWargameShowRoomLogicManagerHandler` 的 typed refptr，不是可配置的数值参数。
5. **别把 #115159 与 #115156 混**：只有 #115156 是 top-level、`TSingleton`；#115159 非 top、无 EXPR，其 id 只在 #115156 的 OREF 值里出现 1 次（0x1095E7B）。
6. **别与 UI 同名类混**：本类是 everything 的 class 322；UI 目标在 `logicmanagers.ndfbin`，class 3 `TWargameShowRoomLogicManagerHandler`，有（继承的）`OutGameLogicManagerHandler` 字段；`TWargameShowRoomLogicManager`（仅 EXE RTTI）、`TUIWargame2ShowRoomManagerHandler`（managers #2）都不是本类。
7. **共享**：logicmanagers #3 还被 `managers.ndfbin #2.ShowRoomLogicManagerHandler`（IMPORT 5 同路径）共享；#1 被 #0/#3/#5 共享 3 条 OREF；#2 只被 #1。改前先看是不是共享节点。
8. **换 slot 到 299/300 是错型实验**：目标 handler 的 C++ 类型不同（`refptr<TWargameShowRoomLogicManagerHandler>` 对 `...InGame...`/`...Strategic...`），很可能崩溃/错读。296–298 更不匹配。
9. **+0xC 与 +0x10 别混**：`TWargameShowRoomLogicManagerHandler` 的 NDF 字段 `OutGameLogicManagerHandler` 在 `+0xc`（基类），但它的 vtable+0x28 getter（0x5146F0）读 `[handler+0x10]`——后者非 NDF 字段、factory 置 0。二者不是同一项。
10. **属性名串是三兄弟共用的**（0x1A21530 ×3 处字段注册）；字段构造器不同（0x11FB2D0 / 0x12C36B0 / 0x131B0E0），目标类型不同；不能因为同名就互换 handler。
11. **accesser+0x24 的唯一读点只是选择函数**（0x1315849/0x131584D）；8 个直接读点全部是 +0x1c/+0x20。所以「在 ShowRoom 模式里肯定用 ShowRoom 桥」是错的直觉：只有 fallback + 状态 11 才选。
12. **selection 不是常驻 ShowRoom**：只有 (TLaunchMapHelper [0x202A8F0]+0x54 为空 或 0x90C460 返回空 或 0x90C250>3) 且 `0xE6D610()==11` 才选；有 map 上下文时 0/1/3→InGame、2→Strategic。别以为打开军械库一定走到本对象。
13. **0xE6D610()==11 是否就是 ShowRoom 未证**；它只在 `0xE6C4A0` 返回对象 +0x14==6 的外层分支出现。0x1315750 只有 TGameplayServices ctor 的 0xAAF3F4 一处静态 call；是否每次切模式重新选择未证。
14. **`[0x204BA1C]` 可被清零**：析构/清理 0x13239DD / 0x1324550 把它写 0；消费函数未必都判空。别把「静态有读点」当「运行期一定非空」。
15. **xref 地址可能在指令中间**：`re_xrefs.pkl` 是 immediate 值扫描，例如 0xC12032 落在 `mov eax,0x204BA1c` 立即数中点。反汇编要用指令起点。
16. **改数据要 raw u32 + rebuild**：`NdfEditor.set_scalar` 不支持 0xAAAAAAAA；无 TRAN 名可写。改完要 `check`；不要只改压缩包里的字节。
17. **不要 clone**：无 EXPR、非 top、单一入边；clone 无入口（要配套改 #115156 的 OREF，未验证）。
18. **历史版本 / 移植坑**：import slot 随 build 变（298 → 299 → 301），对象 id 也变；一切按 IMPR 路径解析，别硬编码 301。EXE 地址都是 Build 131544（SHA FE70…ECDE）的。
19. **raw 字节 grep 全 VFS 为 0 不代表没有**：`.ndfbin` 压缩，需解析。本轮解析后才确认 only everything；`logicmanagers` 只是目标 UI 类所在。
20. **旧 `TDeckRulesModifier` 深档里 `TRAN[318] ShowRoomLogicManagerHandler` 是同字面诱饵**：那是另一个 import（E-001d；纹理类），不是对本类的引用；本类 301 的旧 TRAN 名是 Yellow 鼠标光标。
21. **『IA』无官方展开**：本档按 T*IATo3D 家族与 rd_mod-src 笔记读作 IA(逻辑/模拟)→3D(显示/UI)，不是定义性引文。
22. **只读口径**：本轮未启动游戏、未改 NDF；tests 全 `not_run`；子 Agent 不启动游戏。

---

## 8. 全量复核证据（编号同 JSON `evidence`）

1. `data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65…dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 STRG / 16,219 TRAN / 328 IMPR（368 nodes）/ 13,043 import 引用 / 385,812 OREF 槽 / 15,874 EXPR 导出。core/ndf.py 只读重算。
2. `schema_reference.json` L26437–26454：objects=1；唯一 prop `LogicManagerHandler`，type=`TransTableReference`，used=1/total=1/fill=1.0，samples=[`TRAN MouseCursorAnimationPointerSelectionYellow`]，meaning=「逻辑管理器处理器（直译）」，meaning_source=auto-full。`class_schema_all.json` L13834–13845 同。
3. class_id=322；唯一声明 prop 1758（class_id 322）；全库仅 #115159（top=False），1/1 填；无 ClassNameForDebug/`_ShortDatabaseName`/ControllerName。类排名 **232/375**（231 更多；144 同为 1）。
4. 实例字节：偏移 17391287（0x1095EB7），24 B：`42 01 00 00 de 06 00 00 09 00 00 00 aa aa aa aa 2d 01 00 00 ab ab ab ab`；slot 在 17391303（0x1095EC7）。邻接见 §1.3。
5. TOPO：115159 不在 TOPO；accesser #115156 的 TOPO 0 基索引 **24,644**（1 基 24,645 / 30,258；topos[24644]=115156；下一条 topos[24645]=115160）；前档 24,688 实为 #20881 TDebugModuleDescriptor。
6. IMPR 树（328 slot / 368 节点）：299/300/301 = 3 条 LogicManagers 路径；**301 用 1 次**；328 全被用；13,043 import refs。EXPR 15,874 条无本类名。**slot 不是 TRAN 下标**。
7. 边：385,812 OREF 槽中 target=115159 仅 1 条 = `#115156.ShowRoomLogicIATo3D`（值 (115159,322) @0x1095E7B）；出边 0 OREF + 1 import。解压数据中 u32 115159 只出现 1 次。
8. 家族：class 319 `TWargameIALogicAccesser` #115156 top=True；prop 1753/1754/1755 → (115157,320)/(115158,321)/(115159,322)；class 320/321/322 各 1 个非 top 对象、各 1 个 `LogicManagerHandler`（1756/1757/1758）→ slot 299/300/301。
9. T-34-85M #19914 前向 OREF 闭包 = 295 对象 / 107 类，不含 #115159/#115156；`data/editor/project.json` 对 115159/类名/accesser 命中均 0。
10. 全 VFS：core/game_data.py 的 12,093 个 `.ndfbin` 全部解析成功（0 错误）；只有 `everything.ndfbin` 含本类（1 实例，class 322）。全 VFS 的 IMPR 扫描只 2 条指向 ShowRoomLogicManagerHandler：everything slot 301（1 次使用）与 managers.ndfbin slot 5（1 次使用）。
11. `logicmanagers.ndfbin` 587 B sha256 `995ee2c7…4231`；6 类 6 对象全 top；EXPR slots 0/1/3/5；IMPR 0/1/2（CampagneDynamique*Proxy）；#0→#1（prop0）→#2（prop1，空）；#3→#1（prop2）；#5→#1（prop7）与 #4（prop8；StartDateAsString='11/09/2001 06:00' + 3 import）。#1 OREF 入边 3（#0/#3/#5），#2 入边 1，#4 入边 1。
12. UI 共享入口：`managers.ndfbin` 568 B sha256 `1e3129eb…d569`；#2 `TUIWargame2ShowRoomManagerHandler`（offset 140）4 字段：OutGameManagerHandler OREF→#1（prop5）、ShowRoomResource IMPORT 4→components #2400 `TUIWargame2ShowRoomResources`（top，15 props）、ShowRoomLogicManagerHandler IMPORT 5→logicmanagers #3、CameraMoverManager IMPORT 6→basecamera #54 `TCameraMoverManagerModernWarfare`。
13. EXE RTTI：本类 L13982；字段/属性 traits L13891–13894 / L14009；handler traits L13517–13520 / L13553；基类 L13850；ShowRoom handler L13987；TWargameShowRoomLogicManager L13986。
14. EXE 类：类名 0x1A21CBC xref 0x1328DB3；注册 0x1328D50 → [0x2060DA8]；size 0x10、factory 0x1334000、基类 [0x2060370]=TCommonGameplayLogicIATo3D；factory alloc 0x10、call 0x1315200、vtable 0x1A21438、[esi+0xc]=0。vtable idx0=0x1325340、idx2=0x131AC20、idx10=+0x28=0x56C140。
15. EXE 字段：0x13410B0：`0xc / 0 / 0x1A21530('LogicManagerHandler') / call 0x12C36B0 / call 0x5658A0`，descriptor [0x2060DA8]；名字串 0x1A21530 亦用于 InGame 0x1340FBB / Strategic 0x13410EB；typed ctor 各不相同。
16. EXE accesser：工厂 0x1333BD0 写 [0x204BA1C]=this；字段注册 0x1340F50 → +0x1c/+0x20/+0x24；[0x204BA1C] 16 imm32 命中（1 写、2 清、8 直接读、3 选择读、2 生命周期读）；选择函数 0x1315750 在 fallback 且 bl=(0xE6D610()==0xB) 时 push [accesser+0x24]（0x131584D）→ 0x1315220 写 [0x20327A8]+0x10；[0x20327A8] 44 命中。
17. EXE 状态 getter：0xE6DCE0=(0xE6D610()==0xB)；0xE6D610 外层第 6 分支（0xE6C4A0 返回对象 +0x14==6）在 0xE6D6EB 返回 0xB；详见 §3.4。
18. EXE handler：注册 0x1328E00 → [0x2060DA4]；name 0x1A21CF0；factory 0x1334080（size 0x14，基类 ctor 0x13109A0，vtable 0x1A21408，+0xC=0，+0x10=0）；vtable idx10=0x5146F0（`mov eax,[ecx+0x10]; ret`；64 call xref，InGame/ShowRoom 共用）。
19. 历史：11 个 `_ndfL` 层均 1 实例/1 字段；对象 id/slot 表见 §4；逐层 IMPR 解析均为同一路径。
20. 检索：全仓库 grep ShowRoomLogicIATo3D / ShowRoomLogicManagerHandler 仅本类、前档（IALogicAccesser、InGame、TShowRoom*、DEEP_COVERAGE）与旧 TRAN 诱饵；archive/research 的 Toolkit / rd_mod 文档无本类专页（IATo3D 仅在 rd_mod fpv 笔记出现）；web_search 三组关键词无直接命中（只返回一般 Wargame/armory/Mod 资料）。

---

## 9. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2（深度档案规格）、§3（子 Agent 只读规则）
- `docs/modules/DEEP_ERRATA.md` **E-001**（`0x09+0xAAAAAAAA` 是 IMPR import，不是 TRAN 下标）、E-001d、E-004
- `data/reports/schema_reference.json` L26437–26454（本类）、L26350–26436（accesser 与邻表）
- `data/schema/unit_schema/class_schema_all.json` L13834–13845；`data/reports/schema_classes.json`；`docs/UNIT_SCHEMA.md` L606–609
- `docs/modules/deep/TWargameIALogicAccesser.json` / `.md`（batch46：三 OREF→#115157/#115158/#115159；#115159 → slot 301；选择函数；[0x204BA1C] 16 xref）
- `docs/modules/deep/TWargameInGameLogicIATo3D.json` / `.md`（batch46：三兄弟同构；UI logicmanagers 链；handler vtable；0x5146F0）
- `docs/modules/deep/TShowRoomNdfDeckManager.md` §5（ShowRoom = 军械库/组牌界面；TShowRoom* 族命名）；`TShowRoomDeckRuleManager.md` L9（同口径）
- `docs/modules/deep/TModernWarfareUnitRatioDescriptor.md` L34（邻接 #115159 ↔ #115160）；`TTypeListForPlane.md` L103（邻接 #115155 ↔ #115156）
- `docs/modules/deep/TDeckRulesModifier.json/.md` 与 `TShowRoomDeckRuleManager.json` 的 E-001d 注记（旧 TRAN 318 ShowRoomLogicManagerHandler 是纹理 import 诱饵）
- `docs/NDF_DATA_GRAMMAR.md` L36 / L57–59 / L79–80（值类型旧口径，以 E-001 为准）；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4 / §3.2
- `archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99；`ReferenceTree.h` L11–117
- `archive/research/rd_mod-src/fpv.md` L153 / L445；`development/docs/FPV.md` L28
- `archive/shelved/reverse_engineering/re_rtti.txt` L13517–13520、L13553、L13850、L13891–13894、L13982、L13986–13987、L14009；`re_xrefs.pkl`
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 FE70…ECDE）只读 PE 字符串/xref/RTTI/反汇编；未运行、未改
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 6b829a65…dc2c8）只读全量解析（core/ndf.py / ndf_explore.py）
- 全 VFS 只读：core/game_data.py（12,093 个 .ndfbin，0 错误）；`logicmanagers.ndfbin`（587 B）、`managers.ndfbin`（568 B）、`components.ndfbin #2400`、`misc/basecamera.ndfbin #54`
- `data/orig/_ndfL_*.orig`（11 个历史 edat v2 包）逐包读 everything.ndfbin
- 社区网页（查过，无本类专页）：[Wargame: Red Dragon Steam 讨论](https://steamcommunity.com/app/251060/discussions/0/530645446320643926/)、[Quarter To Three 论坛](https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/629)（Armory 是游戏内查看单位的界面）；web_search `"TWargameShowRoomLogicIATo3D"`、`"ShowRoomLogicManagerHandler" Wargame`、`Wargame Red Dragon "LogicIATo3D" "ShowRoom"` 无直接命中。Mod Toolkit `guides/showroom.md` 是工具自己的 Showroom 标签页，与本类无关。
- `docs/modules/05-identity-logic.md` / `00-overview.md` / `06-misc.md`：grep ShowRoomLogicIATo3D / ShowRoomLogicManagerHandler = 0 命中

---

## 10. 实验规格（全部 `not_run`；子 Agent 不启动游戏）

| id | 做什么 | 判读 |
|---|---|---|
| **SRLIA-T1-mode-selector-trace** | 不改 NDF：在 0x1315750、0x131584D（fallback push ShowRoom）、0x1315220、0x13157D4/0x13157F4 设断点；记 [0x202A8F0]+0x54、0x90C250 返回、0xE6D610() 返回（尤其 11）、最后 push 的 +0x1c/+0x20/+0x24 与 [0x20327A8]+0x10。走主菜单→军械库/ShowRoom→局内→战略地图→回主菜单。 | 若军械库进门时 0xE6D610()==11 且 push [accesser+0x24] → 确认 ShowRoom 分支真用本对象；若全程 +0x1c/+0x20/没构造 → ShowRoom 桥可能永不选。 |
| **SRLIA-T2-slot301-to-299** | 备份 everything；#115159 slot 0x1095EC7: 301→299（InGameLogicManagerHandler→logicmanagers #0，C++ 类型 TWargameInGameLogicManagerHandler）；rebuild。A/B：启动→军械库/ShowRoom→进一局。 | 若 ShowRoom 错型崩/UI 异常 → 字段被读且类型敏感；无变化 → ShowRoom 桥没被用或错误被吞。 |
| **SRLIA-T3-slot301-to-300-or-296** | 301→300（StrategicLogicManagerHandler→#5）与 301→296（$/UI/Managers/InGameManagerHandler，完全无关）对照。 | 越不匹配越可能加载失败/崩；若仍无变化 → 字段未被解引用/加载器不查类型。 |
| **SRLIA-T4-read-watchpoint** | 不对 NDF：对 accesser 的 +0x24（[0x204BA1C]+0x24）下硬件读断点、watch [0x20327A8]+0x10；对 0x56C140 条件断（ecx == #115159 的 C++ 对象）。走主菜单→军械库→组牌→局内→退出→回主菜单。 | 命中 → ShowRoom 桥被选并被消费者取 handler；只有选择函数读一次、后续无 getter → 选中也没人用。 |
| **SRLIA-T5-handler-plus10-writer** | 对 0x5146F0 下断（区分返回的是否 ShowRoom handler），记录 [handler+0x10]；对 handler+0x10 下写 watch；在 0x1334080 后记录 #3 创建。 | +0x10 若由 0 变有效指针 → 那是 handler 运行期逻辑对象，继续追其类/方法；始终 0 → 消费者可能判空跳过，或只在某模式填。 |
| **SRLIA-T6-logicmanagers-shared-outgame** | 备份 logicmanagers；把 #3 的 OutGameLogicManagerHandler OREF (1,1) 改 null（或 #1 的 OutGameLogicResources→#2 改 null）；先只进 ShowRoom/军械库，再进局内/战略。注意 #1 被 #0/#3/#5 共享。 | 只坏 ShowRoom → #3 真用这链；三模式都坏 → #1/#2 是公共链；无变化 → 该 OREF 链可能是遗留/弱依赖。 |
| **SRLIA-T7-ui-managers-import** | 备份 managers；把 #2 的 ShowRoomLogicManagerHandler IMPORT 5 改成 1（InGameLogicManagerHandler→logicmanagers #0）；进 ShowRoom 看 UI/3D。 | 若 ShowRoom UI 受影响 → UI 管理器层的独立 import 被使用；不变 → 该 import 未读/走别路。 |
| **SRLIA-T8-remove-field** | 把 #115159 记录重写为仅 class_id(322)+END（24 B→8 B，需重算后续偏移/重建）或改 slot 为无关值；进 ShowRoom/军械库与局内。 | 加载失败/空指针 → 字段/路径被用；完全正常 → 当前入口不依赖它。 |

---

## 11. 不确定项（open_questions）

1. `0xE6D610()==11` 是否就是「ShowRoom（军械库/组牌界面）」态？11 只在「0xE6C4A0 返回对象 +0x14==6」的外层分支出现（0xE6D6EB: mov eax,0xB），无符号/字符串可证；0xE6C4A0 返回什么对象、+0x14 的枚举是什么未知。
2. TLaunchMapHelper（[0x202A8F0]）的 +0x54 上下文对象与 0x90C460/0x90C250 的 0..3 枚举含义未知；Gameplay 正常上下文是否会走 fallback 未证。
3. 0x1315750 的唯一静态 call 是 TGameplayServices ctor 0xAaf170 的 0xAAF3F4；TGameplayServices 是否每次切模式/进军械库重新构造？若只在启动构造一次，ShowRoom 分支何时被选（或永不选）？→ SRLIA-T1。
4. 本类被选中后，44 处 [0x20327A8] 消费者中哪些真的在 ShowRoom 场景运行、会通过 vtable+0x28 读 LogicManagerHandler？未反编译/未动态。
5. TWargameShowRoomLogicManagerHandler 的运行期职责是什么？它的 vtable 方法（除 slot10 getter 0x5146F0）与 [handler+0x10] 字段是什么？谁写 +0x10（factory 0x1334080 只置 0，不是 NDF 字段）？
6. 为什么 ShowRoom handler（#3）像 InGame（#0）一样只有继承字段 OutGameLogicManagerHandler→共享 #1，而没有像 Strategic（#5）的 WorldLogicResources→#4？ShowRoom 资源在 managers.ndfbin #2 的 ShowRoomResource(#2400 TUIWargame2ShowRoomResources) 与 CameraMoverManager(#54)，是否据此替代？
7. 为何 IATo3D ShowRoom 桥和 UI 层 TUIWargame2ShowRoomManagerHandler 都 import 同一个 ShowRoomLogicManagerHandler？两条入口各自何时被用、是否重复/冗余？
8. 「ShowRoom = 军械库/组牌界面」由 TShowRoom*/TUIWargame2ShowRoom* 命名与社区资料推，官方无名词条定义；是否存在其它 ShowRoom（回放/展示场景）？
9. 0x5146F0 是 InGame 与 ShowRoom 两个 handler 的 vtable 共用 getter（64 个 xref），无法按 xref 分 mode；能否用对象/栈识别 ShowRoom 调用者？
10. 字段是 refptr<TWargameShowRoomLogicManagerHandler>（RTTI trait）；NDF loader 是否在加载时做类型检查？slot 换到 299/300 会在加载失败还是运行期错型崩溃？
11. TWargameShowRoomLogicManager（RTTI L13986）是什么？它与 TWargameShowRoomLogicManagerHandler 与 NDF class TWargameShowRoomLogicManagerHandler 的关系（handler 持 manager？）未证；EXE 无 TWargameShowRoomLogicManager 的 plain 类名串注册（只有 RTTI）。
12. TCommonGameplayLogicIATo3D 基类除 TBaseClass 通用 vtable 外没有别的虚函数吗？三兄弟各自只加一个 LogicManagerHandler getter；是否另走非虚接口？
13. 字段名 `LogicManagerHandler` 是三个 sibling 共用的同一字符串（0x1A21530），typed ctor 不同；NDF schema 层不显示类型区别，是否可能通过名字反射把三个当同一种字段？未证。
14. 历史 11 层 slot 从 298→299→301 变化；其它 UI 文件（logicmanagers/managers）在旧层的 slot 是否同变？本轮只查了 everything 的 ShowRoom slot；全 VFS 只查了当前 Build。
15. 有没有按类名反射/按 NDF 属性名查找该对象的间接读取者（不通过 [0x204BA1C]）？本轮只扫 .text imm32/xref 与 NDF 边；未做全反编译。
16. 「IA」官方展开是什么？本档沿用同族深档：从 T*LogicIATo3D / TAbstractIATo3DMessage / rd_mod 笔记读作 IA(逻辑/模拟)→3D(显示/UI)，没有官方文本。
17. 本对象是否在 Wargame Red Dragon 的真实 UI 流程中被用到（还是为别的 Wargame 产品/旧模式保留）？静态只能证有选择分支与 handler 接线；tests 全 not_run。
18. 改这个 slot 或换 selector 条件是否只影响 ShowRoom 而不影响 InGame/Strategic？由共享下游 #1/#2 看很可能有交叉影响；未测。

---

## 12. 与既有深档的勘误

1. **TOPO 索引**：`TWargameIALogicAccesser.json/.md` 与 `TWargameInGameLogicIATo3D.json/.md` 写「#115156 在 TOPO 0 基第 24,688（1 基 24,689）」有误。本轮直接解 TOPO 数列：`topos.index(115156) == 24644`（1 基 24,645 / 30,258）；`topos[24688] = #20881 TDebugModuleDescriptor`。请 lead 顺手订正（`TWargameIALogicAccesser.json` 的 `topo_index0: 24688` 与两档证据行）。
2. **`TransTableReference` / `TRAN[301] Yellow`**：schema_reference、class_schema_all、ndf_explore 的旧读法按 DEEP_ERRATA E-001 作废；真实是 IMPR[301] → `$/UI/LogicManagers/ShowRoomLogicManagerHandler`。本档为同类第一份深档。
3. **旧 `TDeckRulesModifier` 的 `TRAN[318] ShowRoomLogicManagerHandler`** 不是对本类的引用（是 texture import 的旧误读，E-001d）；本类 slot 301 旧 TRAN 名是 Yellow 鼠标光标。旧档里的同类句请按 E-001d 重读。
