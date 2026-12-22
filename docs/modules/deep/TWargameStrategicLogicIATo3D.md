# TWargameStrategicLogicIATo3D — 战争游戏·战略逻辑 AI→3D（Wargame 战略模式 IA→3D 逻辑根 → UI LogicManagerHandler）

> **状态**：`needs_test` · **置信度**：`推测`（结构/计数/字节/唯一实例/唯一入边/IMPR 解析/全 VFS 唯一性/11 个历史层/EXE 类注册/工厂/vtable/字段注册/4 个战略读点/消费者类名 **确定**；运行时语义与改动后果 **推断/未测**）
> **机器可读版**：[TWargameStrategicLogicIATo3D.json](../../../data/modules/deep/TWargameStrategicLogicIATo3D.json) · 2026-12-22 · `deep-strategiclogicia3d`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 STRG / 16,219 TRAN / 328 IMPR / 13,043 import 引用 / 385,812 OREF 槽 / 15,874 EXPR）只读全量复核；全 VFS 12,093 个 `.ndfbin` 只读解析（0 错误）；11 个 `data/orig/_ndfL_*.orig` 历史层逐层复核；`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；Build 131544）只读 pefile + capstone + RTTI/xref。**本轮不启动游戏、不改 NDF；`tests` 全部 `not_run`。只写了本档案对应的 JSON + MD 两个文件。**
> **勘误口径**：`0x09 + 0xAAAAAAAA + u32` 是 **IMPR import**（尾随 4 字节 slot），不是 TRAN 下标（DEEP_ERRATA E-001/E-004）。本类唯一字段正属于这一类；旧显示 `TRAN[300] MouseCursorAnimationPointerSelectionRed` 作废。

## 0. 一句话

**`TWargameStrategicLogicIATo3D` 是 Wargame 命名空间里三个「逻辑 IA→3D 根」（InGame / Strategic / ShowRoom）中的战略（Strategic）实例，全库唯一：`#115158`（class_id 321，非 top-level，1 个声明字段）。唯一字段 `LogicManagerHandler` 是**类型化 IMPORT 引用**（slot 300 → `$/UI/LogicManagers/StrategicLogicManagerHandler` → UI 层 `logicmanagers.ndfbin` 的 `#5 TWargameStrategicLogicManagerHandler`），不是 TRAN、不是 ObjectReference。它的唯一 NDF 入边来自顶层 `TSingleton` 访问器 `TWargameIALogicAccesser #115156`（C++ 全局 `[0x204BA1C]` 的 `+0x20`）；静态 4 处读点把它接到**战略模式退出/转场的 IA→3D 同步项 `TQuitCampaignAndLaunchOutGame`**、退出菜单/OutGameScene 的谓词、以及模式分派工厂。它的目标 handler 比 InGame/ShowRoom 多一个 NDF 字段 `WorldLogicResources` → `#4 TUIModernWarfareStrategicWorldLogicResources`（`StartDateAsString='11/09/2001 06:00'` + 3 个 CampagneDynamique 代理 import）。对象本身不存行为参数，只是战略逻辑根 ↔ UI 逻辑管理器处理器的一条接线。**

| 项目 | 全量复核结果 |
|---|---:|
| 实例 | **1**：`#115158`（class_id **321**） |
| 类计数排名 | **232 / 375**（231 个类更多；**144** 个类同为 1 实例） |
| 声明属性 | **1**：`LogicManagerHandler`（prop_id **1757**） |
| 填充 | **1 / 1**（100%）；无空对象、无其它属性 |
| 物理类型 | `0x09` Reference → `0xAAAAAAAA`（IMPR）+ u32 slot **300**；**不是** OREF/TRAN |
| 标识特征 | 唯一实例、非 top、无 EXPR、无 ControllerName/_ShortDatabaseName/ClassNameForDebug |
| top-level | **0 / 1**（不在 TOPO；父 #115156 在 TOPO 0 基第 24,688） |
| 入边 / 出边 | OREF 入 **1**（`#115156.StrategicLogicIATo3D`）/ OREF 出 **0**；import 出 **1** |
| 对象字节 / 偏移 | **24 B** @ 解压数据 **17,391,263**（0x1095E9F）；slot 值在 17,391,279（0x1095EAF） |
| 全 VFS | 12,093 个 `.ndfbin` 中仅 `everything.ndfbin` 含本类（1 实例） |
| T-34-85M `#19914` 可达 | **0**（前向闭包 295 对象 / 107 类不含） |
| 是否单位模块 | **否**（不在 Modules、`/unit` 不可达、`data/editor/project.json` 0 命中） |
| 历史层 | 11 个 `_ndfL_*.orig` 全部：class_index 321、1 实例、非 top、1 字段、1 条 import（路径恒同）；id/slot/prop_id 随版本变 |

---

## 1. 它是什么：唯一实例、全部字节、父对象

### 1.1 类与唯一实例

- CLAS index **321**；唯一声明 PROP **1757** 名为 `LogicManagerHandler`（class_id 321；schema 类型 `TransTableReference`——工具旧称，实为 import）。
- 全类只有 `#115158` 一个对象：`top=False`、恰好 1 个属性；无 `_ShortDatabaseName`、`ClassNameForDebug`、`ControllerName` 等名字/控制器字段。
- 它是 `TWargameIALogicAccesser` 的 **3 个 OREF 子对象之一**（另两个是 `TWargameInGameLogicIATo3D #115157`、`TWargameShowRoomLogicIATo3D #115159`）。三兄弟同构：class 320/321/322，各 1 实例、各 1 属性 `LogicManagerHandler`（prop 1756/1757/1758）、各 1 条 import（slot 299/300/301）。
- **区别在 import 目标**：战略指向的 `TWargameStrategicLogicManagerHandler`（logicmanagers #5）比 InGame/ShowRoom 的目标多一个 NDF 字段 `WorldLogicResources`（+0x14）→ #4 `TUIModernWarfareStrategicWorldLogicResources`。所以「三兄弟对象同构」不等于「整条目标链同构」。
- 不是模块、不是枚举、没有 `Values`/`List<TableString>`、没有 EXPR 导出名。

### 1.2 唯一字段 `LogicManagerHandler`

| 项 | 值 |
|---|---|
| prop_id | **1757**（class_id 321） |
| 原始字节 | `09 00 00 00 aa aa aa aa 2c 01 00 00`（0x09 T_REFERENCE → 0xAAAAAAAA IMPORT → slot 300） |
| schema 标注 | `TransTableReference`（`schema_reference.json`；`class_schema_all.json` objects 1 / property_count 1） |
| schema 直译 | 逻辑管理器处理器（`meaning_source: auto-full`）——**不是语义证据** |
| 实际含义 | 指向 UI 层 `$/UI/LogicManagers/StrategicLogicManagerHandler` 的**类型化 refptr**（EXE RTTI：`TPropertyTraits<refptr<TWargameStrategicLogicManagerHandler>>`，re_rtti L13731–13734；`TPropertyFastAndDumbReadWriteField<refptr<...>>` L13811） |
| 唯一值 | raw u32 **300**（0x12C）；该 IMPR slot 在 everything 全库**只被本字段用 1 次** |
| 旧误读 | `n.trans[300] = MouseCursorAnimationPointerSelectionRed`。**作废**（E-001）；299/300/301/302 分别是 Green/Red/Yellow/White 游标动画名，纯属同下标巧合 |
| 修改 | 只改解压数据 **17391279（0x1095EAF）** 的 4 字节 u32 slot；保留 `09 00 00 00 aa aa aa aa` 前缀 |

### 1.3 原始字节与偏移（#115158，24 B，解压偏移 0x1095E9F）

```text
41 01 00 00   class_id = 321 (TWargameStrategicLogicIATo3D)
dd 06 00 00   prop_id  = 1757 (LogicManagerHandler)
09 00 00 00   value type = 0x09 T_REFERENCE
aa aa aa aa   IMPORT kind marker（不是 TRAN）
2c 01 00 00   import slot = 300（0x12C）
ab ab ab ab   END_MARK
```

- 对象起点 **0x1095E9F**（17,391,263）；slot 在 **0x1095EAF**（17,391,279）；记录 24 B，改 slot 不改长度、不用移动其它对象。
- 前邻 `#115157 TWargameInGameLogicIATo3D`（0x1095E87）；后邻 `#115159 TWargameShowRoomLogicIATo3D`（0x1095EB7）、再后 `#115160 TModernWarfareUnitRatioDescriptor`（0x1095ECF）。对象按 id 顺序连续存放，id 是隐式序号（不在记录里）。
- 解压数据中 u32 `115158` **只出现 1 次**：偏移 **0x1095E67**，正好是 `#115156.StrategicLogicIATo3D` 的 OREF 值；没有 TOPO 条目、没有 EXPR 条目。

### 1.4 父对象：顶层 `TWargameIALogicAccesser #115156`

| 父字段 | prop_id | OREF 值 (oid, class) | 值偏移 |
|---|---:|---|---|
| `InGameLogicIATo3D` | 1753 | (115157, 320) | 0x1095E53 |
| `StrategicLogicIATo3D` | **1754** | **(115158, 321)** | **0x1095E67** |
| `ShowRoomLogicIATo3D` | 1755 | (115159, 322) | 0x1095E7B |

- `#115156`：class 319，**top=True**（TOPO 0 基第 24,688 / 30,258），**无 EXPR**；68 B @ 0x1095E43；声明 3 属性全填（3/3）。是 Wargame 命名空间的 `TSingleton`（EXE RTTI：`TSingleton<TWargameIALogicAccesser>::Meta`，L13985）。
- EXE：类注册 **0x1328880** → class desc `[0x2060D98]`；工厂 **0x1333BD0**（0x28 B）在 **0x1333C40** 把 `[0x204BA1C]` 写成 this；字段注册 **0x1340F50** 的偏移依次是 **0x1c / 0x20 / 0x24**（InGame / Strategic / ShowRoom）。0x28 B 的实例里 `+0x0c` 是 TSingleton 子对象，真正的 mode 字段在 `+0x1c..+0x24`。
- 三个子对象 **非 top、无 EXPR**：只能从 `#115156` 的 OREF 关联到；全库唯一 `TWargameIALogicAccesser` 实例就是 #115156。
- `#115156` 无 `_ShortDatabaseName`、无名字串；STRG/TRAN 中也没有 `TWargameStrategicLogicIATo3D` / `TWargameIALogicAccesser` 类名（类名只在 EXE 里）。

---

## 2. 它接向谁：IMPR 解析 → UI 层战略逻辑管理器链

### 2.1 `IMPR[300]` 解析

`0x09` 后跟 `0xAAAAAAAA`：按 WRG-Patcher `NativeValueLayout.h` L94–99 这是 **import**（4 字节 slot；不是 OREF/TRAN）。用 everything 的 `IMPR` 段 ReferenceTree（节点 = u32 token + u32 slot + u32 childCount + childCount×u32 相对偏移；相对 node+12；`ReferenceTree.h` L88–117）解析：

```text
IMPR[299] = $/UI/LogicManagers/InGameLogicManagerHandler
IMPR[300] = $/UI/LogicManagers/StrategicLogicManagerHandler
IMPR[301] = $/UI/LogicManagers/ShowRoomLogicManagerHandler
```

- everything 的 IMPR：**328 个 slot 全被使用**，共 **13,043 条** import 引用（递归含 List/Map 内）；slot 299/300/301 各恰用 1 次（分别被 #115157/#115158/#115159）。
- 目标不是对象号，而是 **跨文件导出路径**。在 VFS 的 `pc/ndf/patchable/ui/logicmanagers.ndfbin` 的 EXPR 里：

| EXPR slot | 路径 | 对应对象 |
|---:|---|---|
| 0 | `$/UI/LogicManagers/InGameLogicManagerHandler` | #0 `TWargameInGameLogicManagerHandler` |
| 1 | `$/UI/LogicManagers/OutGameLogicManagerHandler` | #1 `TWargameOutGameLogicManagerHandler` |
| 3 | `$/UI/LogicManagers/ShowRoomLogicManagerHandler` | #3 `TWargameShowRoomLogicManagerHandler` |
| **5** | **`$/UI/LogicManagers/StrategicLogicManagerHandler`** | **#5 `TWargameStrategicLogicManagerHandler`** |

- 全 VFS 解析：只有 `everything.ndfbin` 含 `TWargameStrategicLogicIATo3D`（1 实例）；`TWargameStrategicLogicManagerHandler` 只在 `logicmanagers.ndfbin`（1 实例，class 5，#5）。对 `$/UI/LogicManagers/StrategicLogicManagerHandler` 的 **import 使用全 VFS 共 2 处**：everything #115158 的 slot 300（1 次）与 `managers.ndfbin` #3 `TUIWargameStrategicManagerHandler.StrategicLogicManagerHandler` 的 IMPR[8]（1 次）；EXPR 导出只在 logicmanagers 的 slot 5。
- 原始字节 grep（不解压）全 VFS 为 0——`.ndfbin` 是压缩的，必须 `core/ndf.py` 解析后才是 1 文件 1 实例。

### 2.2 UI 层目标：`logicmanagers.ndfbin`（587 B；sha256 `995ee2c7…4231`）

6 类 / 6 对象，全部 top=True；IMPR 3 slot（0/1/2 → 3 个 CampagneDynamique 代理）。与本类相关的链：

```text
everything #115158.TWargameStrategicLogicIATo3D
  LogicManagerHandler  IMPORT 300  →  $/UI/LogicManagers/StrategicLogicManagerHandler
        ↓
logicmanagers.ndfbin #5 TWargameStrategicLogicManagerHandler   (class 5; top; EXPR5; 0xC8; 0x18 B 类对象)
  ├─ OutGameLogicManagerHandler   OREF → #1                    (继承字段，+0xC，prop 7；值 @0xD8)
  │       ↓
  │   #1 TWargameOutGameLogicManagerHandler                     (class 1; top; EXPR1; 0x44)
  │       OutGameLogicResources  OREF → #2                      (+0x10，prop 1；值 @0x54)
  │             ↓
  │         #2 TWargameOutGameLogicResources                    (class 2; top; 0 属性空对象)
  │
  └─ WorldLogicResources          OREF → #4                    (战略专属，+0x14，prop 8；值 @0xEC)
          ↓
      #4 TUIModernWarfareStrategicWorldLogicResources           (class 4; top; 0x84)
          ├─ StartDateAsString                  STRG[0] = '11/09/2001 06:00'  (prop 3)
          ├─ AreaManagerProxy                   IMPR[0] → $/M3D/Scene/CampagneDynamiqueZoneManagerProxy
          ├─ MoveOrderManagerProxy              IMPR[1] → $/M3D/Scene/CampagneDynamiqueMoveOrderManagerProxy
          └─ ReinforcementArrowManagerProxy     IMPR[2] → $/M3D/Scene/CampagneDynamiqueReinforcementArrowManagerProxy
```

- **#1 共享**：OREF 入边 3 条——来自 #0（InGame）、#3（ShowRoom）、#5（Strategic）三个 handler 的 `OutGameLogicManagerHandler`。**不要原地改 #1**。
- **#2 只被 #1 引用 1 次**；它是 0 属性空对象，本身没有可改字段（要加字段需重写 NDF）。
- **#4 只被 #5 引用 1 次**（`WorldLogicResources`，@0xEC）。#5 在本文件 OREF 入边 0（由路径 import 进入）。#0/#3 在本文件 OREF 入边 0。
- `#5` 的 `OutGameLogicManagerHandler` 继承自基类 `TWargameGameplayLogicManagerHandler`（字段注册 0x1340F20，offset 0xC，name 0x1A17DE0，构造器 0x1288E90）；`WorldLogicResources` 由战略子类自己注册（0x1341110，offset 0x14，name 0x1A21E80，构造器 0x131B160）。
- UI 层的并行入口：`pc/ndf/patchable/ui/managers.ndfbin`（568 B；sha256 `1e3129eb…d569`）的 `#3 TUIWargameStrategicManagerHandler` 有 `StrategicLogicManagerHandler` = IMPORT 8 → **同一路径** → logicmanagers #5。即 **#5 由两条路径入口共享**（everything #115158 的字段 + managers #3 的字段）。`managers #3` 还有 `Resources` = IMPR[7] → `$/UI/Components/StrategicResources`，`OutGameManagerHandler` OREF → #1。
- 这些 proxy 路径与 `TStrategicMapZoneManagerDescriptor_MW` 深档（Army General 动态战役 / 战略地图，class 313 / #115089）的 3 个 descriptor 代理同路径；`logicmanagers #4` 是它们在 UI 层的一份镜像（StartDateAsString + 3 代理）。是否与 descriptor 同时生效、谁读它，未测得。

### 2.3 旧 TRAN 名是误读（E-001）

| 下标 | 旧显示（错） | 真实含义 |
|---:|---|---|
| 299 | MouseCursorAnimationPointerSelectionGreen | `$/UI/LogicManagers/InGameLogicManagerHandler` |
| **300** | **MouseCursorAnimationPointerSelectionRed** | **`$/UI/LogicManagers/StrategicLogicManagerHandler`（本类）** |
| 301 | MouseCursorAnimationPointerSelectionYellow | `$/UI/LogicManagers/ShowRoomLogicManagerHandler` |
| 302 | MouseCursorAnimationPointerSelectionWhite | 另一 TRAN token；非本类 |

`schema_reference` 的 sample 名字正是 `TRAN MouseCursorAnimationPointerSelectionRed`。`python core\ndf_explore.py object 115158` 会输出 `LogicManagerHandler TransTableReference TRAN[300] MouseCursorAnimationPointerSelectionRed`。这是把 import slot 当 TRAN 下标造成的假象，不是本类的值，也不是「逻辑管理器处理器与原版游标动画同名」之类语义。

---

## 3. 运行时：EXE 静态证据（类 / vtable / 单例 / 消费者）

### 3.1 类、基类、工厂、vtable、字段

- **RTTI**：`re_rtti.txt` L13983 `.?AVTWargameStrategicLogicIATo3D@Wargame@Eugen@@`（0x01FA87DC）。accesser L13984–13985（`TWargameIALogicAccesser` / `TSingleton<...>::Meta`）；本类属性 traits L13887–13890、`TPropertyFastAndDumbReadWriteField<...>` L14008。
- **类名**：plain 字符串 VA **0x1A21DFC**（file 0x16211FC），唯一 xref **0x1328F14**（`push 0x1A21DFC`，在类注册函数 **0x1328EB0** 里）。全 EXE 该类名 9 次（1 plain + 8 个 RTTI/mangled）。
- **类注册 0x1328EB0**：若 `[0x2060370]==0` 先 `0x1315470`（建基类）；分配 0xAC 的类描述符；依次 push 0、**0x10**（实例大小）、0x1A21DFC（类名）、**0x1334100**（factory）、`[0x2060370]`（基类）；`ecx=obj`，`call 0x54F140`；存 **`[0x2060DA0]`**（类描述符全局）。
- **基类**：`[0x2060370]` = **`TCommonGameplayLogicIATo3D`**（0x1315470 创建；三兄弟共用）。→ 本类是通用「IATo3D」逻辑根在 Wargame 战略模式的特殊化。
- **工厂 0x1334100**：`mov ecx,[0x2060DA0]` → `push 0x10` → `call 0x556F90` → `mov esi,eax` → `call 0x1315200`（基类 ctor）→ `mov [esi],0x1A213BC`（vtable）→ `mov dword ptr [esi+0xC],0` → 返回。对象仅 16 B。
- **vtable 0x1A213BC**（本类 `[0]`）：index0=`0x1325A20`（析构）、index1=`0x5690B0`、index2=`0x131AC10`（`mov eax,[0x2060DA0]; ret` 类描述符 getter）、index10 / **+0x28 = `0x56C140`**（`mov eax,[ecx+0xC]; ret` → 返回 `LogicManagerHandler`）；其余槽为 TBaseClass 通用方法（0x557690 / 0x55AB50 / 0x55AC80 / 0x530B30 / 0xA74DA0 / 0x55D5D0 / 0x563B90 / 0x4DC620）。与 InGame vtable `0x1A2137C` 同构，只有 idx0 / idx2 等少量不同。
- **字段注册 0x13410E0**：`mov esi,[0x2060DA0]; push 0xC; push 0; push 0x1A21530('LogicManagerHandler'); call 0x131B0E0（Strategic 字段构造器）; add esp,0xC; mov ecx,esi; push eax; call 0x5658A0`。偏移 **0xC** 与 factory 的 `[esi+0xC]=0`、getter 的 `[ecx+0xC]` 三处吻合。
- **字段名串 VA 0x1A21530**；它被三个 sibling 的字段注册共用（xref 0x1340FBC / 0x13410BC / 0x13410EC），但构造器分别 0x11FB2D0（InGame）/0x12C36B0（ShowRoom）/0x131B0E0（Strategic）——**目标 handler 的 C++ 类型不同**。

### 3.2 `TWargameIALogicAccesser` 单例与 [0x204BA1C]

- `TWargameIALogicAccesser` #115156：class 319，TSingleton；工厂 0x1333BD0 → `[0x204BA1C] = this`（0x1333C40）；字段注册 0x1340F50 的 +0x1c / +0x20 / +0x24 = InGame / **Strategic** / ShowRoom。
- `[0x204BA1C]` 的 16 个 `.text` 立即数 xref：13 读、3 写（写：0x1333C40 赋 this；0x13239DD 与 0x1324550 析构/清理清 0）。读点中取 `+0x20` 的正好 4 处：`0xC1203C`、`0xC13AB9`、`0x12A3004`、`0x131581C`。
- **模式分派工厂 `0x1315750`**（`.text` 中唯一静态 call 在 **0xAAF3F4**，属 TGameplayServices ctor 0xAaf170 路径）：`0x90C250` 结果 == **2** 的 case → `mov ecx,[0x204BA1C]; push [ecx+0x20]`（Strategic）；case 0/1/3 → 取 `+0x1c`（InGame）；越界（>3）时 `bl`（来自 `0xE6DCE0`）为 1 → `+0x24`（ShowRoom），否则 `+0x1c`（InGame）。之后 `call 0x1315220` 把所选指针装进 0x14 B 对象并写 `[0x20327A8]`（RTTI 有 `TCurrentGameplayLogicIATo3DManager` / `TSingleton<...>`，推断）。三兄弟的 OREF 都被 #115156 一次性持有，是否每次启动都实例化/是否按模式懒建未证。
- xref 表是 `.text` 绝对立即数索引；有的 xref 落在 `mov` 立即数中间（如 0x204BA1C 的 xref），查时要按指令边界对齐（例：0xC12031 的 `a1 1c ba 04 02`）。

### 3.3 战略 (+0x20) 的 4 个读点与消费者（静态可见）

| 读点 | 所在函数 | 所属类 / 结构 | 做什么 |
|---|---|---|---|
| **0xC1203C** | 0xC11F30 | vtable **0x19BD608 槽 14** → `TQuitCampaignAndLaunchOutGame@IA@Eugen` | `mov eax,[0x204BA1C]` → `mov esi,[eax+0x20]`；随后 `push [ebp-0x18] / mov ecx,eax / push ebx / push esi / call 0xBFF710`，构造 0x14 B 对象（+0x10 存 IATo3D 指针）。同函数还读 `[0x202A8F0]+0x54`、用 0x90C250/0x90CA10/0x910050 比较，`sete [ebp-0x18]`。 |
| **0xC13AB9** | 0xC13AB0 | vtable **0x19BD608 槽 5** → 同类 | `mov eax,[0x204BA1C]`（0xC13AB0）→ `mov ecx,[eax+0x20]` → `call [vtable+0x28]`（IATo3D getter）→ `call 0x56C140`（读 handler+0xC = OutGameLogicManagerHandler）→ `call [vtable+0x28]` → … → OutGameLogicResources 虚调用链；末尾 `jmp 0x58BEE0`。此处沿的正是 **#5→#1→#2** 的 NDF 链。 |
| **0x12A3004** | 0x12A2FD0（谓词） | 被 0x11BF5BE（**TUIWargame2EscapeMenuScreenMenu** 0x11BF1B0）、0x12A478A / 0x12A4AF5（**TUIWargame2OutGameSceneResource** 0x12A3180）三处调用 | 先经 `[0x202A8F0]` 调 0xE6DE00（`[helper+0x58]!=0` 的布尔）；对入参对象 `vtable+4` 得对象读 `+0x14`（枚举：3/8 → bl=1；9 → 还查战略链；其它 → bl=0）；**当类型==9** 时 `mov eax,[0x204BA1C]` → `mov ecx,[eax+0x20]` → IATo3D vtable+0x28 → handler vtable+0x28 → 测结果是否非空。返回 `((bl) || (type==9 且战略二级 getter 非空)) && bh==0`。 |
| **0x131581C** | 0x1315750 | TGameplayServices ctor 路径（唯一 call 0xAAF3F4） | 0x90C250 结果 ==2 的 case `push [accesser+0x20]`；即模式分派。 |

**消费者类名（RTTI 解码自 vtable[-1] 的 COL）**：

| vtable | TypeDescriptor 名 | 关键点 |
|---|---|---|
| **0x19BD608**（COL 0x1BBCB8C） | **`TQuitCampaignAndLaunchOutGame@IA@Eugen`**（RTTI L8279 / 0x01EE04D0） | 基类链：`TSynchronisationItem3D`（0x1DEFF80）→ `TSynchronisationItemImpl<ListForIA,ListFor3D>`（0x1DEFFB0）→ `TSynchronisationItem`（0x1DEFEC4）→ `TClassWithVirtualDestructor`（0x1DE184C）；继承数 5。是 IA 命名空间的 **TSynchronisationItem3D（IA→3D 同步项）**。槽 5 = 0xC13AB0，槽 14 = 0xC11F30。 |
| **0x1A0DAD0** | **`TUIWargame2EscapeMenuScreenMenu@Wargame@Eugen`**（RTTI L12868） | 函数 0x11BF1B0 设 `[ebx]=0x1A0DAD0`，在 0x11BF5BE 调谓词 0x12A2FD0。 |
| **0x1A18C98** | **`TUIWargame2OutGameSceneResource@Wargame@Eugen`**（RTTI L13439 / 0x01F984CC） | 函数 0x12A3180 设 `[esi]=0x1A18C98`，在 0x12A478A / 0x12A4AF5 调谓词 0x12A2FD0。 |

- `TQuitCampaignAndLaunchOutGame` 的名字直译「退出战役并启动 OutGame」；它继承 TSynchronisationItem3D。**静态推断**：战略 IATo3D 主要服务于**离开战略战役、转场回 outgame（主菜单）**时的 IA→3D 同步；退出菜单与 OutGameScene 资源中的谓词判断也读它。是否在正常流程命中、改动后的效果，未实测。
- 未解的下一个 hop：`TWargameStrategicLogicManagerHandler` 的 vtable 槽 10（+0x28）`0x5146F0` 读 `[handler+0x10]`——**非 NDF 字段**，factory 0x1334180 置 0；谁运行期写它未定位（InGame 深档同样 open）。NDF 的 `OutGameLogicManagerHandler` 在 +0xC，由 `call 0x56C140` 直接读取（不是经 vtable）。`WorldLogicResources` 在 +0x14，只见到析构 0x1325AF0 对 +0x14 有访问，未见 getter。

### 3.4 目标 handler `TWargameStrategicLogicManagerHandler`（UI，logicmanagers #5）

| 项 | 值 |
|---|---|
| 类注册 | **0x1328F60**（分配 0xAC；push 0、**0x18** 实例大小、0x1A21E58 类名、**0x1334180** factory、`[0x2060D80]` 基类）；class desc **`[0x2060DAC]`** |
| 基类 | `[0x2060D80]` = **`TWargameGameplayLogicManagerHandler`**（三兄弟共享）；其字段 `OutGameLogicManagerHandler` 注册 0x1340F20（+0xC，name 0x1A17DE0，构造器 0x1288E90） |
| 工厂 | **0x1334180**：push 0x18；call 0x13109A0（基类 ctor）；`mov [esi],0x1A21E2C`（vtable）；`[esi+0xC]=0`、`[esi+0x10]=0`、`[esi+0x14]=0` |
| vtable | **0x1A21E2C**：idx0=0x1325AF0（析构，释放 +0x14 与 +0x10 两个 refptr）、idx2=0x1309270（返回 [0x2060DAC]）、**idx10/+0x28=0x5146F0**（`mov eax,[ecx+0x10]; ret`）；只有 11 个真实槽（0..10，之后是类名字符串数据） |
| NDF 字段 | 继承 `OutGameLogicManagerHandler` (+0xC, OREF→#1)；自加 `WorldLogicResources` (+0x14, OREF→#4，注册 0x1341110，name 0x1A21E80，构造器 0x131B160) |
| 专属资源 | `TUIModernWarfareStrategicWorldLogicResources` #4（RTTI L14069；TPropertyTraits L13911–13914；FastAndDumb L14027）：`StartDateAsString='11/09/2001 06:00'`；3 条 IMPR → `$/M3D/Scene/CampagneDynamiqueZoneManagerProxy`、`…MoveOrderManagerProxy`、`…ReinforcementArrowManagerProxy` |

- 注意：`TWargameStrategicLogicManagerHandler` 的 vtable 只有 11 槽（0..10）。槽 10 的 getter 读 +0x10（非 NDF、factory 置 0），不是 +0xC 的 OutGame 字段，也不是 +0x14 的 WorldLogicResources。
- `logicmanagers #4` 是 `TUIModernWarfareStrategicWorldLogicResources` 的**唯一实例**；#5 的 `WorldLogicResources` 是它唯一的 OREF 入边。`#4` 的 3 个 proxy import 与 `TStrategicMapZoneManagerDescriptor_MW #115089` 的 3 个 descriptor 代理同路径，但不是同一引用。
- 历史（`_ndfL_*.orig` 的 everything）见 §3.5；UI 层 `logicmanagers.ndfbin` 的历史层未逐层对比。

### 3.5 11 个历史层（`data/orig/_ndfL_*.orig`）

逐层用 `core/edat.py` 打开、取 `pc\ndf\patchable\gfx\everything.ndfbin`、`ndf.Ndf` 解析并重新解析 IMPR：

| builds | class_index | 实例 # | prop_id | slot | 偏移 | 父 id | 对象总数 |
|---|---:|---:|---:|---:|---|---:|---:|
| 48574, 49125, 49964 | 321 | 104565 | **1755** | **297** | 0xF0F66A | 104563 | 115,093 |
| 58710 | 321 | 109637 | 1757 | 298 | 0xFCCD54 | 109635 | 120,313 |
| 59095 | 321 | 109838 | 1757 | 298 | 0xFCFE94 | 109836 | 120,514 |
| 59638, 68335, 72352, 116084 | 321 | 109840 | 1757 | 298 | 0xFCFF70 | 109838 | 120,516 |
| 130278, 131544 | 321 | **115158** | 1757 | **300** | 0x1095E9F | 115156 | 126,019 |

- 每层都：`class_index 321`、恰 1 实例、`top=False`、唯一 `LogicManagerHandler`、1 条 import；**IMPR 解析出的路径每层都是 `$/UI/LogicManagers/StrategicLogicManagerHandler`**。
- 变化的只有 object id、offset、prop_id、slot。→ **slot 300 / 偏移 0x1095EAF 只是当前 Build 131544 的值；不要硬编码。**
- 对应 `TWargameIALogicAccesser` 的历史层 children（batch46 深档）：48574–49964 → 104564/104565/104566；58710 → 109636/109637/109638；59095 → 109837/109838/109839；59638–116084 → 109839/109840/109841；130278/131544 → 115157/115158/115159；import slots 随版本为 296–298 → 297–299 → 299–301。

---

## 4. 怎么用 / 怎么改

### 4.1 只读定位

- 不在 `/unit`：非模块、无 ControllerName/`_ShortDatabaseName`/`ClassNameForDebug`、无 EXPR、非 top。`data/editor/project.json`（88,661 B）对 `115158` / `TWargameStrategicLogicIATo3D` / `115156` / `TWargameIALogicAccesser` 均 **0 命中**。
- 不在 T-34 链：Unit_T34_85M **#19914** 的前向 OREF 闭包 = **295 对象 / 107 类**，不含 `#115158` 或 `#115156`。
- 可以在**表编辑器**/只读工具里按类名看到唯一行，或：
  - `python core\ndf_explore.py class-objs TWargameStrategicLogicIATo3D` → 仅 `#115158`
  - `python core\ndf_explore.py object 115158` → 但会误显示 `TRAN[300] MouseCursorAnimationPointerSelectionRed`
  - `python core\ndf.py data\ndf\everything.ndfbin objects TWargameStrategicLogicIATo3D`
- 看链路：先看 `#115156`（TOPO 0 基 24688 的 `TWargameIALogicAccesser`，3 个 OREF；`StrategicLogicIATo3D` 在 0x1095E67），再看 `#115158`；然后按 §2.1 解析 `IMPR[300]` 到 `logicmanagers.ndfbin` 的 `#5`。

### 4.2 想改「接线」：只有 4 字节可动

1. 备份 `everything.ndfbin`（以及下游 `logicmanagers.ndfbin`、`managers.ndfbin`）。
2. 改解压数据 **0x1095EAF（17391279）** 的 u32：`300 → ???`。**保留** `09 00 00 00 aa aa aa aa` 前缀；不要写 TRAN 名/下标，不要写成 OREF。
3. `core/ndf_edit.NdfEditor.set_scalar` 对 `0xAAAAAAAA` 会抛 `TypeError: unsupported scalar type 0xaaaaaaaa`——只能 raw patch（`core/ndf_container` / `core/ndf_build`）后 rebuild/重压；跑 `check`。
4. `everything.ndfbin` 的 IMPR 是**本文件**的 slot 表；不要拿别的文件 slot 号。可选的同族目标只有 299（InGame handler #0）/ 301（ShowRoom handler #3），类型不匹配（字段是 typed `refptr<TWargameStrategicLogicManagerHandler>`）→ 高风险实验，不推荐。296–298 更不匹配。改前备份。
5. 这是全局单例链的一环，**不能按单位/卡组隔离**；改动影响整个游戏加载。
6. 也可改父对象 OREF（`#115156.StrategicLogicIATo3D`，8 B 值 @0x1095E67）：oid 115158→115157 且 class 321→320，可让战略槽指向 InGame 的 0x10 B 同构对象（绕过 typed 检查；未验证）。

### 4.3 更值得改的下游

- 若想改战略模式 UI / 3D 表现：先改调用方（C++ 运行时逻辑）不现实；NDF 侧可改的是 `logicmanagers.ndfbin`：
  - `#5` 的 `OutGameLogicManagerHandler`（OREF→#1，@0xD8）与 `WorldLogicResources`（OREF→#4，@0xEC）。`#5` 是 EXPR5，也被 managers #3 经路径 import 访问；改 #5 影响两个入口。
  - `#1` 的 `OutGameLogicResources` → #2；**#1 被 #0/#3/#5 共享 3 条 OREF 入边，不要原地改**；要试就整份备份或 clone（clone 需重指多条 OREF 并注意 EXPORT）。
  - `#4` 是战略专属（只被 #5 引用）：`StartDateAsString`（STRG[0]='11/09/2001 06:00'）与 3 个 proxy import（IMPR 0/1/2）可改/可试；它们是否真的驱动战略地图/增援箭头显示未验证。
  - `managers.ndfbin #3.StrategicLogicManagerHandler` 是同一路径的另一个入口；`#3.Resources` 指 `$/UI/Components/StrategicResources`。
- `TWargameIALogicAccesser` 三兄弟各自的 import 值分别 299/300/301；要改模式对应关系，需要**同时**改 accesser 的 OREF 或三个 IATo3D 的 import。Sibling 档案（InGame 已有；ShowRoom 将交）可参考。

### 4.4 克隆 / 共享 的注意

- **不要克隆 #115158**：全库只有 1 实例，非 top、无 EXPR、唯一 NDF 入边是 `#115156.StrategicLogicIATo3D`；clone 出来没有入口。若要试验 clone，必须把 `#115156.StrategicLogicIATo3D` 的 OREF 值（**0x1095E67**：8 B = oid `115158` + class `321`）改为新 oid，并保证 accesser 仍是加载到的 TSingleton（工厂把 [0x204BA1C] 写 this）——未验证。
- 当前对象本身**没有共享入边**（只有父 #115156 一条）；但它的 import **目标路径**被 managers.ndfbin 的另一条 import 共享（同路径、非同一对象边），其下游 #1 又被 3 个 handler 共享（3 条 OREF）。编辑下游要更小心。
- 它不引用任何单位/公司/状态机模块/资源描述符；`ObjectReference` 出边 0。别想由此接到 TUniteDescriptor / StateEngine / TIAStratModuleDescriptor。

---

## 5. 坑（易错点）

1. **`0x09+0xAAAAAAAA+300` 是 IMPR import，不是 TRAN[300]。** `n.trans[300]='MouseCursorAnimationPointerSelectionRed'`、schema sample、`ndf_explore` 输出全是 E-001 的旧工具误读。真实路径 `$/UI/LogicManagers/StrategicLogicManagerHandler`。
2. **不是 ObjectReference**：没有 (oid,class) 的 8 B、不能进 OREF 列表；只有 4 B slot。也不能写成普通字符串/TRAN。
3. **不是模块**：无 ControllerName、无 `_ShortDatabaseName` / `ClassNameForDebug` / EXPR；非 top；T-34 闭包不含；`/unit`、`project.json` 不可达；不能挂 `Modules`。
4. **别把 schema 直译当语义**：`逻辑管理器处理器` 只是 auto-full 直译；它是 UI 层 `TWargameStrategicLogicManagerHandler` 的 typed refptr，不是某个可配置「逻辑管理器」参数。
5. **别把 #115158 与 #115156 混**：只有 #115156 是 top-level、`TSingleton`；#115158 非 top、无 EXPR，其 id 只在 #115156 的 OREF 值里出现 1 次（0x1095E67）。
6. **别与 UI 同名类混**：本类是 everything 的 class 321；UI 目标在 `logicmanagers.ndfbin`，class 5 `TWargameStrategicLogicManagerHandler`，有（继承的）`OutGameLogicManagerHandler` 字段与专属 `WorldLogicResources`。
7. **战略独有 `WorldLogicResources`**：目标 handler #5 的 +0x14 字段 → #4 `TUIModernWarfareStrategicWorldLogicResources`（StartDateAsString='11/09/2001 06:00' + 3 个 CampagneDynamique 代理）。三兄弟对象同构，但目标链**不全同**。
8. **共享**：本对象 OREF 入边只有父 #115156；但 import 路径 `$/UI/LogicManagers/StrategicLogicManagerHandler` 还被 `managers.ndfbin #3`（IMPR[8]）使用。目标 #5 被两条路径导入；#5 的 `OutGameLogicManagerHandler`→#1 被 #0/#3/#5 共享（3 条 OREF 入边）；#2 只被 #1；#4 只被 #5。改 #1 危险，改 #4 局部。
9. **换 slot 到 299/301 是错型实验**：目标 handler 的 C++ 类型不同（`refptr<TWargameStrategicLogicManagerHandler>` 对 `...InGame...`/`...ShowRoom...`），很可能崩溃/错读。296–298 更不匹配。
10. **+0xC 与 +0x10 与 +0x14 别混**：`TWargameStrategicLogicManagerHandler` 的 NDF 字段 `OutGameLogicManagerHandler` 在 +0xC（基类），`WorldLogicResources` 在 +0x14；但它的 vtable+0x28 getter（0x5146F0）读 `[handler+0x10]`——后者非 NDF 字段、factory 置 0。谁运行期写 +0x10 未定位（InGame 深档同样 open）。
11. **WorldLogicResources 的读者未定位**：0x1341110 注册、0x1325AF0 析构对 +0x14 有访问；vtable 槽 10 读 +0x10。不要想当然把 `$...Proxy` 当成「改它就改战略地图」——要测试确认。
12. **属性名串是三兄弟共用的**（0x1A21530 ×3 处字段注册）；字段构造器不同（0x11FB2D0 / 0x12C36B0 / 0x131B0E0），目标类型不同；不能因为同名就互换 handler。
13. **slot / id / prop_id 随版本变**：48574–49964 slot 297 + prop 1755；58710–116084 slot 298 + prop 1757；130278/131544 slot 300 + prop 1757；object id 104565→…→115158。先按 IMPR 路径/类名定位，别硬编码。
14. **[0x204BA1C] 可被清零**：析构/清理路径 0x13239DD / 0x1324550 把它写 0；消费函数未必都判空。别把「静态有读点」当作「运行期一定非空」。
15. **xref 地址可能在指令中间**：re_xrefs 是 immediate 值扫描；查 [0x204BA1C] 的 16 处要按指令边界对齐（对应指令 0xC12031 等的 mov 操作数）。
16. **改数据要 raw u32 + rebuild**：`NdfEditor.set_scalar` 不支持 0xAAAAAAAA；无 TRAN 名可写。改完要 `check`；不要只改压缩包里的字节。
17. **不要 clone**：无 EXPR、非 top、单一入边；clone 无入口（要配套改 #115156 的 OREF，未验证）。
18. **raw 字节 grep 全 VFS 为 0 不代表没有**：`.ndfbin` 压缩，需解析。本轮解析 12,093 个 `.ndfbin` 才确认 only everything；`logicmanagers` 是目标 UI 类所在。
19. **VFS 唯一性**：12,093 个 .ndfbin 中只有 everything 含本类（1）；同名目标 UI 类只在 logicmanagers（1）；导出路径只在 logicmanagers EXPR 5；路径 import 使用：everything 1 + managers 1。
20. **『IA』无官方展开**：本档按 T*IATo3D 家族与 rd_mod-src 笔记读作 IA(逻辑/模拟)→3D(显示/UI)，不是定义性引文；rd_mod-src 的笔记只证明这词义，不证明本 NDF 对象被哪个路径用。
21. **Build 131544 特定**：EXE SHA FE70…ECDE；地址仅对该 Build。

---

## 6. 全量复核证据（编号同 JSON `evidence`）

1. `data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65…dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 STRG / 16,219 TRAN / 328 IMPR / 13,043 import 引用 / 385,812 OREF 槽 / 15,874 EXPR 导出。本轮 core/ndf.py 只读重算。
2. `schema_reference.json` → objects=1；唯一 prop `LogicManagerHandler`，type=`TransTableReference`，used=1/total=1/fill=1.0，samples=[`TRAN MouseCursorAnimationPointerSelectionRed`]，meaning=「逻辑管理器处理器（直译）」，meaning_source=auto-full。`class_schema_all.json` 同（objects 1 / property_count 1 / TransTableReference）。
3. class_id=321；唯一声明 prop 1757（class_id 321）；全库仅 #115158（top=False），1/1 填；无 ClassNameForDebug/`_ShortDatabaseName`/ControllerName。类排名 **232/375**（231 更多；144 同为 1）。
4. 实例字节：偏移 17391263（0x1095E9F），24 B：`41 01 00 00 dd 06 00 00 09 00 00 00 aa aa aa aa 2c 01 00 00 ab ab ab ab`；slot 在 17391279（0x1095EAF）。邻接见 §1.3。
5. IMPR 树（328 slot / 全被用）：299/300/301 = 3 条 LogicManagers 路径；300 用 1 次；13,043 import refs。EXPR 15,874 条无本类名。**slot 不是 TRAN 下标**。
6. 边：385,812 OREF 槽中 target=115158 仅 1 条 = `#115156.StrategicLogicIATo3D`（值 (115158,321) @0x1095E67）；出边 0 OREF + 1 import。解压数据中 u32 115158 只出现 1 次。不在 TOPO；父 #115156 在 TOPO 0 基 24688（1 基 24689 / 30,258）；#115156 无 EXPR。
7. 家族：class 319 `TWargameIALogicAccesser` #115156 top=True；prop 1753/1754/1755 → (115157,320)/(115158,321)/(115159,322)；class 320/321/322 各 1 个非 top 对象、各 1 个 `LogicManagerHandler`（1756/1757/1758）→ slot 299/300/301。
8. T-34-85M #19914 前向 OREF 闭包 = 295 对象 / 107 类，不含 #115158/#115156；`data/editor/project.json` 88,661 B，对 115158/115156/类名/accesser 命中均 0。
9. 全 VFS：core/game_data.py 的 12,093 个 `.ndfbin` 全部解析成功（0 错误；读入 20,802,078 B）；只有 `everything.ndfbin` 含本类（1 实例）；只有 `logicmanagers.ndfbin` 含 `TWargameStrategicLogicManagerHandler`（1 实例）；`$/UI/LogicManagers/StrategicLogicManagerHandler` 仅 logicmanagers EXPR 5 导出；对该路径 import 使用 2 处（everything 1、managers 1）。
10. `logicmanagers.ndfbin` 587 B sha256 `995ee2c7…4231`；6 类 6 对象全 top；IMPR 3 slot（0/1/2 → CampagneDynamique…Proxy）；EXPR slots 0/1/3/5；#0→#1→#2（空）；#3→#1；#5→#1 与 #4；#4 = StartDateAsString + 3 proxy。OREF 入边：#1 三条（#0/#3/#5）、#2 一条（#1）、#4 一条（#5）、#0/#3/#5 零。
11. `managers.ndfbin` 568 B sha256 `1e3129eb…d569`；4 类 4 对象；#3 `TUIWargameStrategicManagerHandler.StrategicLogicManagerHandler` = IMPR[8] → 同一路径（路径共享证据）；#3.Resources → `$/UI/Components/StrategicResources`。
12. 11 个历史层 `_ndfL_*.orig`：每层 everything 恰 1 个本类、top=False、class_index 321、唯一字段、路径恒同；id 104565→109637→109838→109840→115158；slot 297→298→300；prop_id 1755→1757（§3.5）。
13. EXE：类名 VA 0x1A21DFC（唯一 plain xref 0x1328F14，在类注册 0x1328EB0 内）；class desc [0x2060DA0]；factory 0x1334100（size 0x10；vtable 0x1A213BC；[esi+0xC]=0）；vtable 0x1A213BC idx0=0x1325A20 / idx2=0x131AC10 / idx10=0x56C140；字段注册 0x13410E0（offset 0xC / name 0x1A21530 / ctor 0x131B0E0）；基类 [0x2060370]=TCommonGameplayLogicIATo3D。
14. EXE 目标 handler：TWargameStrategicLogicManagerHandler 注册 0x1328F60（size 0x18、factory 0x1334180、vtable 0x1A21E2C、class desc [0x2060DAC]、基类 [0x2060D80]）；字段 0x1341110 注册 WorldLogicResources（offset 0x14 / name 0x1A21E80 / ctor 0x131B160）；0x1340F20 是共享基类字段 OutGameLogicManagerHandler（offset 0xC / name 0x1A17DE0 / ctor 0x1288E90）。
15. EXE 读点（[0x204BA1C]+0x20 共 4 处）：0xC1203C（0xC11F30 槽 14 → 传 0xBFF710）、0xC13AB9（0xC13AB0 槽 5 → getter 链）、0x12A3004（0x12A2FD0 谓词，由 0x11BF5BE / 0x12A478A / 0x12A4AF5 调）、0x131581C（0x1315750 case 2）。0x1315750 唯一 call 在 0xAAF3F4。
16. 消费者类（RTTI 解码自 vtable[-1] COL）：vtable 0x19BD608 → TQuitCampaignAndLaunchOutGame@IA@Eugen（基类链 TSynchronisationItem3D → TSynchronisationItemImpl<ListForIA,ListFor3D> → TSynchronisationItem → TClassWithVirtualDestructor）；vtable 0x1A0DAD0 → TUIWargame2EscapeMenuScreenMenu；vtable 0x1A18C98 → TUIWargame2OutGameSceneResource。
17. RTTI：本类 L13983；accesser L13984–13985；TPropertyTraits<refptr<TWargameStrategicLogicIATo3D>> L13887–13890；FastAndDumb L14008；handler L14006 / property traits L13731–13734 / FastAndDumb L13811；resources L14069 / traits L13911–13914 / FastAndDumb L14027；TCommonGameplayLogicIATo3D L13850。
18. rd_mod-src 笔记（IATo3D 语义；不直接证明本 NDF 对象）：`archive/research/rd_mod-src/fpv.md` L153 / L445；`development/docs/FPV.md` L28；`live.h` L164/L227；`native_factory.h` L272。
19. 搜过无直接命中：web_search `"TWargameStrategicLogicIATo3D"` / `"StrategicLogicManagerHandler" Wargame Red Dragon` / `"TQuitCampaignAndLaunchOutGame" Eugen` / `Wargame Red Dragon NDF IATo3D LogicManagerHandler` → 无本类文档；`archive/research` 的 WGRD-Mod-Toolkit / WRG-Patcher / rd_mod-src 代码文档对两个类名 0 命中（IATo3D 仅 rd_mod-src 的 FPV 笔记出现）。
20. 工具误读对照：`python core\ndf_explore.py object 115158` 输出 `LogicManagerHandler TransTableReference TRAN[300] MouseCursorAnimationPointerSelectionRed`；`n.trans[299..302]` 是 Green/Red/Yellow/White 游标动画名。

---

## 7. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2（深度档案规格）、§3（子 Agent 只读规则）
- `docs/modules/DEEP_ERRATA.md` **E-001**（`0x09+0xAAAAAAAA` 是 IMPR import，不是 TRAN 下标）、E-004（相关口径）
- `data/reports/schema_reference.json` → `TWargameStrategicLogicIATo3D`；`data/schema/unit_schema/class_schema_all.json` 同；`docs/UNIT_SCHEMA.md` L606–609
- `docs/modules/deep/TWargameIALogicAccesser.json` / `.md`（batch46；accesser 三个 OREF、IMPR/目标、Mode 分派、逻辑管理器链）
- `docs/modules/deep/TWargameInGameLogicIATo3D.json` / `.md`（batch46；同族 InGame 字节、EXE 注册、getter 链、open questions）
- `docs/modules/deep/TStrategicMapZoneManagerDescriptor_MW.json` / `.md`（Army General 动态战役 / 战略地图；logicmanagers #4 的 3 个 proxy 与 StartDateAsString）
- `docs/NDF_DATA_GRAMMAR.md` L46–L60（值类型；旧 0xAAAAAAAA 口径以 E-001 为准）、L61–L80（四条硬规则/标识）；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4、§3.2
- `archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99；`ReferenceTree.h` L88–117；`DocumentReader.h` L35–36
- `archive/research/rd_mod-src/fpv.md` L153 / L445；`development/docs/FPV.md` L28；`development/tools/runtime/fpv/live.h` L164/L227；`native_factory.h` L272
- `archive/shelved/reverse_engineering/re_rtti.txt` L8279、12868、13439、13731–13734、13811、13850、13852–13853、13887–13890、13911–13914、13983–13985、14006、14008、14027、14069；`re_xrefs.pkl`
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 FE70…ECDE；imagebase 0x400000）只读 PE 字符串/xref/RTTI/反汇编；未运行、未改
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 6b829a65…dc2c8）只读全量解析（core/ndf.py / ndf_explore.py / 自写 IMPR、EXPR、RTTI 解码）
- 全 VFS 只读：`core/game_data.py`（12,093 个 .ndfbin，0 错误）；`pc/ndf/patchable/ui/logicmanagers.ndfbin`（587 B）、`managers.ndfbin`（568 B）
- `data/orig/_ndfL_*.orig` ×11（`core/edat.py` + `core/ndf.py`；每层 everything 的 class/id/slot/prop 与 IMPR 路径）
- `archive/shelved/projects/editor/zh_labels.json` / `core/class_gloss.py`（旧中文名；本类旧 gloss 只有 InGame 条目，本档标题按同族命名 + DEEP_COVERAGE 行名）
- 其它核心工具：`core/ndf_edit.py`（set_scalar 不支持 0xAAAAAAAA）；本轮只读脚本在 `%TEMP%`，未写入仓库其它位置
- Web 搜索（2026-12-22，无直接命中，仅泛 Wargame/NDF 资料）：[Wargame: Red Dragon – Wikipedia](https://en.wikipedia.org/wiki/Wargame:_Red_Dragon)、[PCGamingWiki](https://www.pcgamingwiki.com/wiki/Wargame%3A_Red_Dragon)、[TK3600 Wargame wiki cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)、[moddingSuite](https://github.com/is-consulting/moddingSuite)
- `data/modules/deep_state.json` / `docs/modules/DEEP_COVERAGE.md`（batch47 派工；本类 researching）

---

## 8. 实验规格（全部 `not_run`；子 Agent 不启动游戏）

| id | 做什么 | 判读 |
|---|---|---|
| **SGLIA-T1-breakpoints-strategic-read-sites** | 只读调试：断 [0x204BA1C]+0x20 的 4 个消费点 0xC1203C（TQuitCampaignAndLaunchOutGame 槽 14）、0xC13AB9（同类槽 5）、0x12A3004（谓词 0x12A2FD0）、0x131581C（模式分派）；并断 getter 0x56C140、handler getter 0x5146F0、0x1315750。进入 Army General 动态战役 → 打开退出菜单 → 退出战役回主菜单/OutGame → 标准遭遇战对照；记命中、栈、模式、0x90C250/0xE6DE00 返回值。 | 战略模式命中 TQuitCampaignAndLaunchOutGame/谓词 → 真实用途；只在退出战役时命中 → 退出转场用途；从不命中 → 菜单/转场边角接线。 |
| **SGLIA-T2-slot300-to-299-or-301** | 备份 everything + logicmanagers；把 #115158 的 slot 0x1095EAF 从 300 改为 299（InGame → #0）或 301（ShowRoom → #3），保留前缀并 rebuild；进战略战役并退出到主菜单，A/B 原版。 | 崩/加载失败/错型 → 被读且 typed handler 类型检查有效；看似正常但行为变 → 同构错型被接受；无变化 → 该字段在本次路径未真正被解引用。 |
| **SGLIA-T3-accesser-oref-swap** | 备份 everything；把 #115156.StrategicLogicIATo3D 的 OREF（0x1095E67，8 B = oid 115158 + class 321）改为 (115157, 320)（InGame 同构对象）。进战略战役 + 菜单/退出。 | 若运行而不崩 → accesser 只把 +0x20 当指针、不检查目标类；可验证 +0x20 是否真在战略模式被读。 |
| **SGLIA-T4-worldlogicresources-edit** | 备份 logicmanagers；对 #5.WorldLogicResources（@0xEC，值 (4,4)）置空或指向别的对象；或改 #4 的 StartDateAsString（STRG[0]）与 3 个 IMPR（0/1/2）。进入 Army General 战略地图（区域、移动命令箭头、增援箭头）并与原版 A/B。 | 战略地图代理/日期变化或崩 → WorldLogicResources 被用；无变化 → 可能未被读取/遗留字段。改 #4 不影响 InGame/ShowRoom 路径。 |
| **SGLIA-T5-mode-dispatch-log** | 断 0x1315750 / 0x1315220 / 0x90C250；依次启动→主菜单→军械库→展示厅→标准遭遇战→Army General 动态战役→回放（若有），记录 0x90C250 返回值、0xE6DCE0 返回值、最终 push 的 +0x1c/+0x20/+0x24、[0x20327A8] 赋值。 | 确认 0x90C250 的 0..3 枚举含义与「==2 → Strategic」是否真对应 Army General 动态战役；静态只证明分支。 |
| **SGLIA-T6-handler-0x10-null-watch** | 断 handler 0x5146F0 getter，战略链消费时看 [handler+0x10] 是否为 0；在 factory 0x1334180 之后对 [handler+0x10] 设写 watchpoint 找写者。 | 若一直为 0 而消费点不判空 → 0xC13AB0 等路径可能崩溃（该路径未常态执行）；若被填充，可定位写者。 |

---

## 9. 不确定项（open_questions）

1. 运行时到底哪些流程会真的读 [0x204BA1C]+0x20？静态 4 个读点（TQuitCampaignAndLaunchOutGame 两处、谓词 0x12A2FD0、模式分派 0x1315750），是否在 Army General 正常对局/退出/菜单中命中，还是旧路径/边角路径，未测。
2. `WorldLogicResources`（logicmanagers #4，StartDateAsString + 3 个 CampagneDynamique 代理）的运行时读取者是谁？字段注册 0x1341110、析构 0x1325AF0 对 +0x14 有访问，但没定位到 vtable 方法里直接读 +0x14 的 getter（槽 10 读 +0x10）。是引擎直接用还是遗留字段？
3. `StartDateAsString='11/09/2001 06:00'` 如何使用？默认开局时间还是展示字符串？格式（DD/MM/YYYY HH:MM）是否被解析？
4. 3 个 CampagneDynamique*Proxy import 在 logicmanagers #4 与 `TStrategicMapZoneManagerDescriptor_MW` 的 3 个同路径代理是两份引用；UI 层这一份的实际用途（是否与 descriptor 同时生效）未知。
5. handler 槽 10 getter 0x5146F0 读非 NDF 的 [handler+0x10]（factory 置 0），谁运行期写它、写什么？若为 0，未判空的消费者（0xC13AB0 内 `call [edx+0x28]`）会空指针崩溃——这条路径是否真的走到？
6. 谓词 0x12A2FD0：入参对象 vtable+4→+0x14 的类型枚举 3/8/9 具体是什么（哪类消息/事件）？为何 3/8 直接为真、9 还要看战略 handler 非空？0xE6DE00 读 `[TLaunchMapHelper+0x58]!=0` 的语义是什么？
7. 0x1315750 的 switch 0..3 分别对应什么游戏模式？「case 2 → Strategic」目前只有分支证据，是否等于 Army General/动态战役未证实；0x90C250 本身是复杂转换不是简单读字段。
8. 0x1315750 新建的 0x14 B 对象（vtable 0x1A1FE44、[0x20327A8]）是否就是 RTTI 里的 `TCurrentGameplayLogicIATo3DManager`？命名/形态推断，未见独立注册证据（沿用 InGame 深档）。
9. `TQuitCampaignAndLaunchOutGame` 槽 5 / 槽 14 这两个虚函数的语义名是什么？它们分别把 IATo3D 用来读 handler 链、或存进 0xBFF710 对象；具体是列表写入、序列化、渲染同步哪个阶段？
10. 这两个方法在 0xC11F30 里还调 0x90C250/0x90CA10/0x910050 并与 0x604320 的结果比较，`sete [ebp-0x18]` 后传进 0xBFF710；这些 2 字节 pair/布尔代表什么？
11. TUIWargame2EscapeMenuScreenMenu 与 TUIWargame2OutGameSceneResource 的谓词为什么会依赖战略 IATo3D？是通用「相关 UI 可显示」判断，还是战略模式专属分支？
12. EXE 只有 1 个类注册 0x1328EB0 / factory 0x1334100；是否存在按类名/反射的动态消费者（NDF 加载器按 class 查对象）之外的新建实例路径？未做完整反编译。
13. slot 300 改 299/301 的真实后果（错型/别的 handler/崩溃）？→ SGLIA-T2。
14. 目标文件缺 export 或类型不对时，引擎加载失败还是静默跳过？
15. 为什么战略 handler 独有 WorldLogicResources，而 InGame/ShowRoom 没有？是否意味着 Army General 的 3D 世界/增援箭头逻辑全由这个资源对象驱动，而其它模式走 C++ 运行时？
16. 历史层（48574–116084）的 ui/logicmanagers.ndfbin 中 #5 是否也已有 WorldLogicResources/#4？本轮只复核了 everything 的历史层。
17. 历史三层 prop_id 为 1755（48574–49964），之后为 1757；slot 297/298/300。prop id 跳变原因未核。
18. 「IA」的官方展开？本档读作 IA(逻辑/模拟)→3D(显示/UI)，rd_mod-src 笔记只证明术语用法，不证明本 NDF 对象语义。
19. 是不是旧版 Wargame（EE/ALB）遗留的 Wargame 命名空间单例？无更早版本对照。
