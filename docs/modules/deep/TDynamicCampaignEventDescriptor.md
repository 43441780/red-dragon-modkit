# TDynamicCampaignEventDescriptor · 动态战役事件描述符

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-dyncampaign` · 状态 **needs_test** · 置信度 **推测**
> （5 条计数 / 类型 / 填充 / 引用 / TOPO / EXPR / 场景扫描都是只读重算 = 确定；**“给动态战役事件序列器的 5 类事件客户端做调试名/色注册表”是 RTTI + 命名推断，未实测**）
>
> 机器可读版：[`data/modules/deep/TDynamicCampaignEventDescriptor.json`](../../../data/modules/deep/TDynamicCampaignEventDescriptor.json)
>
> 数据源：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象，只读解析）；`data/reports/schema_reference.json`；`core/game_data.py` 只读 overlay 扫描 17,751 个 `.ndfbin/.xyz/.kdt/.scenario/.dic`；`data/orig/WarGame3.exe.orig` 只读字符串 / PE / capstone；`archive/shelved/reverse_engineering/re_rtti.txt`。**本次未启动游戏、未改 NDF、未改游戏文件。**

## 0. 一句话

**只有 5 行的顶层枚举元数据表**：把动态战役“事件客户端”类型 `ClientType` 1–5 映射为调试名 `StringForDebug` + 调试色 `ColorForDebug`，并各带一个 16 字节 `DescriptorId`。**它不是事件内容定义**——没有标题/正文、`LocalisationHash`、条件、触发、动作、时间、坐标或任何 `ObjectReference`；不是弹窗表；全库 0 条入边、0 条出边。

| ClientType | StringForDebug | ColorForDebug（按 RGBA 读，通道序未验证） | 对象 | DescriptorId（4×LE u32） |
|---:|---|---|---|---|
| 1 | `BattleGroupOrder` | (28,28,192,255) | #122359 | (0,0,7,1) |
| 2 | `Capture Pawn` | (128,192,128,255) | #122360 | (0,0,7,2) |
| 3 | `StrategicActionEvent` | (28,128,128,255) | #122361 | (0,0,7,3) |
| 4 | `TacticalBattle` | (192,28,28,255) | #122362 | (0,0,7,4) |
| 5 | `Postponed Card Action` | (192,128,128,255) | #122363 | (0,0,7,5) |

## 1. 在对象图里的位置

```text
（无入边：全库 126,019 个对象 / 385,812 条 ObjectReference 无一条指向本类）
（5/5 是 TOPO 顶层对象 = 30,258 个 top 之一；5/5 没有 EXPR 导出路径）
#122359  TDynamicCampaignEventDescriptor  ClientType=1  "BattleGroupOrder"        (28,28,192,255)   DescriptorId=(0,0,7,1)
#122360  TDynamicCampaignEventDescriptor  ClientType=2  "Capture Pawn"           (128,192,128,255) DescriptorId=(0,0,7,2)
#122361  TDynamicCampaignEventDescriptor  ClientType=3  "StrategicActionEvent"    (28,128,128,255)  DescriptorId=(0,0,7,3)
#122362  TDynamicCampaignEventDescriptor  ClientType=4  "TacticalBattle"         (192,28,28,255)   DescriptorId=(0,0,7,4)
#122363  TDynamicCampaignEventDescriptor  ClientType=5  "Postponed Card Action"  (192,128,128,255) DescriptorId=(0,0,7,5)

id 邻域（同一顶层序列，彼此无引用）：
  122357 TShowRoomNdfDeckManager｜122358 TShowRoomDeckSerializer
  → 122359–122363 本类 ×5
  → 122364 起 TStrategicMapEventPopupDescriptor ×365（另一个类，弹窗模板）
```

- **它引用谁**：没有对象引用。4 个属性全是值型（16 B `DescriptorId`、Int32、TableString、Color32）；没有 `LocalisationHash`、没有 TRAN、没有 ObjectReference，出边 0。
- **谁引用它**：NDF 内 **0**（全库 ObjectReference 递归扫描，含 Map key）；**0 条 EXPR 路径**；17,751 个场景/脚本/字典文件中 **0 命中**（详见 §2.4）。5/5 顶层。
- **不在 T-34 链里**：`Unit_T34_85M #19914` 的 25 个模块及可达对象都不引用它；`/unit` 看不到，只能走表编辑器（class index 363）。
- **共享**：无。5 条各自独占自己的字符串 / 颜色 / DescriptorId；不指向任何公共对象，也没有对象指向它们。

### 1.1 与相邻/相似概念划清界限

| 名字 | 它是什么 | 与本类的关系 |
|---|---|---|
| `TDynamicCampaignEventDescriptor`（本类） | 5 条，只含 `ClientType` / `StringForDebug` / `ColorForDebug` / `DescriptorId` | 动态战役事件**客户端类型**的调试元数据；不是事件内容 |
| `TStrategicMapEventPopupDescriptor` | 365 条，`TitleToken` / `DescriptionToken` / `ButtonListToken` / `Texture`；`event_popup.dic` + 154 张 TUI | **是弹窗模板**；id 紧跟在本类后面（122364 起），但 0 条引用、0 条被引用；见 deep 档案 |
| `.xyz` 的 `DynamicCampaignPostEventPopup_WithLocalizedContent` | 2 个内联弹窗动作（Title/MainText/SecondaryText/Button1Text/Button1Hint/Button2Text/Button2Hint/Image/TypeModale/…） | 第三条路线，`.xyz` 脚本描述符，不引用本类，也不引用那 365 条弹窗 |
| `TDynamicCampaignEventSequencer` / `..._MW`、`TDynamicCampaignEventClientParameters`、`TDynamicCampaignEventFilter*` | 只在 EXE RTTI/字符串，不在 NDF 375 类表 | 原生侧消费/管理“事件客户端”的线索（§3），不是 NDF 引用 |
| `TDynamicCampaignEventFilterEventType` / `...EventUid` 等 | native 事件过滤器 | 名字里带 Event，但与本类无静态数据边 |

> 旧浅层资料（`PLAN_MAP_EDITOR.md` L279–294）把这 5 条列进“任务/区域管理器 11 个对象”清单——那只是按“非单位顶层对象”归类，**不是 manager**。

## 2. 全库数据画像（只读重算）

### 2.1 声明属性：恰好 4 个，无继承

| # | prop id | 属性 | NDF 线型 | 填充 | 一句话 |
|---:|---:|---|---|---:|---|
| 1 | 1978 | `DescriptorId` | `0x1A`，16 字节 | 5/5 | 引擎内部唯一键（schema 标 `DescriptorId(u64)` 是误标） |
| 2 | 1979 | `ClientType` | `0x02` Int32 | 5/5 | `TDynamicCampaignEventClient::Type` 枚举值 1–5 |
| 3 | 1980 | `StringForDebug` | `0x07` TableString（STRG 下标） | 5/5 | 调试显示名，不是本地化 hash |
| 4 | 1981 | `ColorForDebug` | `0x0D` Color32（4 B；本档按 RGBA 读） | 5/5 | 调试类别色，第 4 字节全 255（按 RGBA 即 alpha） |

- **class index 363**（共 375 类）；属性声明顺序 `DescriptorId, ClientType, StringForDebug, ColorForDebug`。
- **5 个对象**：#122359–#122363（连续）。每个恰好写满 4 属性；**没有第 5 属性**，没有 `ClassNameForDebug` / `_ShortDatabaseName` / `GUID`，也没有 `Title` / `Condition` / `Trigger` / `Action` 之类。
- `data/reports/schema_reference.json` **L29667–29733** 独立给出 `objects: 5` + 这 4 个 props（全部 used=total=5、fill=1.0）；`docs/UNIT_SCHEMA.md` **L436** 同（`5 | 4 | ClientType, ColorForDebug, DescriptorId, StringForDebug`）。
- 全库属性声明中，`ClientType` / `StringForDebug` / `ColorForDebug` 这三个名字**都只有这一个类声明**。即这不是通用命名，是本类专用的调试元数据。

### 2.2 五行全表（精确值）

| 对象 | ClientType | StringForDebug（STRG idx） | ColorForDebug（按 RGBA 读 / 字节 hex） | DescriptorId（16 B hex） | DescriptorId 解 4×LE u32 |
|---:|---:|---|---|---|---|
| #122359 | 1 | `BattleGroupOrder`（29887） | (28,28,192,255) / `#1C1CC0` | `0000000000000000 07000000 01000000` | (0,0,7,1) |
| #122360 | 2 | `Capture Pawn`（29888） | (128,192,128,255) / `#80C080` | `0000000000000000 07000000 02000000` | (0,0,7,2) |
| #122361 | 3 | `StrategicActionEvent`（29889） | (28,128,128,255) / `#1C8080` | `0000000000000000 07000000 03000000` | (0,0,7,3) |
| #122362 | 4 | `TacticalBattle`（29890） | (192,28,28,255) / `#C01C1C` | `0000000000000000 07000000 04000000` | (0,0,7,4) |
| #122363 | 5 | `Postponed Card Action`（29891） | (192,128,128,255) / `#C08080` | `0000000000000000 07000000 05000000` | (0,0,7,5) |

- 值型计数（逐属性实测）：`DescriptorId` 5×`0x1A`（每 16 B）、`ClientType` 5×`0x02`、`StringForDebug` 5×`0x07`、`ColorForDebug` 5×`0x0D`；其它类型 **0** 次。填充 20/20 = 100%。
- `StringForDebug` 的 5 个 STRG 下标 29887–29891 是连续块；值就是上表 5 串（`Capture Pawn` / `Postponed Card Action` 的空格是原样）。
- `ColorForDebug` 的 5 个值**第 4 字节全为 255**；按 RGBA 读是蓝 / 浅绿 / 青 / 红 / 粉的类别色（**通道序 RGBA vs BGRA 未反编译验证**）；全库 `Color32` 属性共 65 个不同值，这 5 个值各只出现 1 次（只在本字段）。
- 5 个 TableString 每个在全库**只被自己那条的 `StringForDebug` 引用 1 次**：没有第二个用户；也不被任何 LocalisationHash / .dic / 其它字段共享。
- `CLIENTTYPE` 没有 0、没有 6；和 = 15；**与 DescriptorId 的第 4 个 u32 一一相等**。

### 2.3 DescriptorId：不是 u64，是 16 字节；kind=7 是本类专属

把 16 B 解成 4 个 little-endian u32：

| 对象 | u32[0] | u32[1] | u32[2]（kind） | u32[3]（seq） |
|---:|---:|---:|---:|---:|
| #122359 | 0 | 0 | **7** | 1 |
| #122360 | 0 | 0 | **7** | 2 |
| #122361 | 0 | 0 | **7** | 3 |
| #122362 | 0 | 0 | **7** | 4 |
| #122363 | 0 | 0 | **7** | 5 |

- **全库 DescriptorId**：6,958 个属性 / **6,958 个互不相同的 16 B 值**。kind（第 3 个 u32）直方图：

| kind | 0 | 1 | 2 | 3 | 4 | 5 | 6 | **7** | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 数量 | 2218 | 23 | 360 | 2227 | 14 | 8 | 2092 | **5** | 11 |
| 归属 | TUniteAuSol 2204 + TModularUnit 4 + TUnite OTHER 9 + TUniteDescriptorBarycentre 1 | TUnite FOB | TUnite Missile | TUnite Company | TUnite Smoke | TUnite Fire | TAmmunition | **本类（唯一）** | TTypeUnitTag |

- 本类 5 条的 kind 恒为 **7**，seq 恒 **等于 ClientType**（1–5）。这说明它是**一类一编号的枚举式身份**，不是随机 GUID（对照 `TAmmunition` kind=6、`TTypeUnitTag` kind=10）。schema 的 `DescriptorId(u64)` 标注错误，`core/ndf.py` 按 `0x1A` 读 16 字节原值。
- 第 2 个 u32 全为 0；第 4 个 u32 不做独立主键（它 == ClientType）。两个 id 空间（object id / DescriptorId）不同：#122359 的 DescriptorId 末 u32 = 1，不是 object id。

### 2.4 注册位置：TOPO 顶层有 5/5，EXPR 0/5

- **TOPO**：`top_objects` 共 30,258 个；5 个 id 全部在，且各出现恰好 1 次。
- **EXPR（导出树）**：自行解析（节点是 token/oid/count 三元组，`token` 下标取 TRAN 表，子节点用相对偏移递归）得到 **15,874 条唯一导出路径 / 15,874 个不同 oid**；**0 条**指向 #122359–#122363。全库有 1,781 个“TOP 但无 EXPR 路径”的对象，本类 5 条都在其中（同类的还有 `TShowRoomDeckSerializer`、`TDebugModuleDescriptor` 之类顶层单例数据）——所以“无 EXPR”是许多全局数据表的正常形态，不等于未被加载。
- **ObjectReference**：126,019 个对象的全部属性（递归 List / MapList / Map，**含 Map key**）共 385,812 条 ObjectReference，指向这 5 个 id 的 **0 条**；本类属性也没有 ObjectReference。压缩全文 raw 字节复核：5 个 object id 各只命中 **1** 次（就在 TOPO 表里；object id 是隐式数组下标，OBJE 不另存）；5 个 16 B DescriptorId 各只在自身字段命中 1 次。
- **场景/脚本扫描**：`core/game_data.py` overlay 里 17,751 个 `.ndfbin/.xyz/.kdt/.scenario/.dic`（其中非 `.dic` 13,521 个）逐字节查：`TDynamicCampaignEventDescriptor`、`DynamicCampaignEventDescriptor`、`ClientType`、`StringForDebug`、`ColorForDebug`、5 个 4-byte object id、5 个完整 16 B DescriptorId → **全部 0 命中**（唯一噪声：4 字节 122360 在两个本地化 `.dic` 各偶然出现 1 次，无类/字段上下文，不是引用）。
- **结论**：它只靠 “TOPO 顶层类表枚举” 暴露给引擎；无任何静态对象边或脚本边。若真有运行时消费，只能是按类遍历 / 按 ClientType 查表（反射、数据表），不是 NDF 引用或脚本按名查找。

## 3. 它到底做什么：`ClientType` 的语义链

### 3.1 RTTI 里的“事件客户端”家族（`archive/shelved/reverse_engineering/re_rtti.txt`）

| RTTI | 行 | 含义（从类名直读） |
|---|---:|---|
| `TPropertyTraits<W4Type@TDynamicCampaignEventClient>`、`TAbstractTypedPropertyTraits<HHW4Type@...>` | 6850–6851 | `ClientType` 的真实 C++ 类型是枚举 `TDynamicCampaignEventClient::Type`（underlying int） |
| `TDynamicCampaignEventClientParameters` | 6852 | 事件客户端参数基类 |
| `TDynamicCampaignEventSequencer` + `TSingleton<...>` | 6853, 6863 | 事件序列器单例（“sequencer”） |
| `TDynamicCampaignEventDescriptor` | 6856 | 本类（还有 RTTI L27962780 的 .?AV 串） |
| `TDynamicCampaignUnitOrderEventClientParameters` | 6857 | **ClientType 1 的候选**（BattleGroupOrder / unit order） |
| `TStrategicMapEventCapturePawnClientParameters` | 6858 | **ClientType 2 的候选**（Capture Pawn） |
| `TStrategicMapEventStrategicActionClientParameters` | 8475 | **ClientType 3 的候选**（StrategicActionEvent） |
| `TStrategicMapEventTacticalBattleClientParameters` | 8476 | **ClientType 4 的候选**（TacticalBattle） |
| `TStrategicCardPostponedActionEventClientParameters` | 8477 | **ClientType 5 的候选**（Postponed Card Action） |
| `TDynamicCampaignEventSequencer_MW` | 8478 | 现代战争（MW）变体序列器 |
| `TDynamicCampaignEventFilter`（基类）＋ `...EventType` / `...UnitOrders` / `...CapturePawn` / `...UnitOrderSpecific` / `...TacticalBattleWithBattleGroupAndZone` / `...ForOrders` / `...SpecialForOverlappingOrders` / `...TacticalBattle` / `...EventUid` / `...TacticalBattleWithBattleGroup` / `...AllBattleGroupEvents` | 6862, 6864–6865, 6894, 8408–8412, 8997–8998, 9066 | 12 个事件过滤器（含基类），按事件类型、命令、俘获、战术战斗、事件 UID、战斗群事件等过滤 |
| `TStrategicMapEventFilterStrategicAction@StrategicAction`、`TBattleNotStartedForUnitEventFilter` | 9004, 8999 | 相邻过滤器类（非 DC 前缀但同一片代码） |
| `TProperty<TEugString, TDynamicCampaignEventDescriptor>`、`TProperty<ColorRGBA, TDynamicCampaignEventDescriptor>` | 6859–6860 | 该类两个字段的反射属性类型（String / Color），佐证 4 个字段的数据布局 |
| `TPropertyFastAndDumbReadWriteField<W4Type@TDynamicCampaignEventClient>` | 6866 | ClientType 的反射字段实现（另一处还有相同模板） |

**5 个 `*ClientParameters` 子类正好对应 5 条数据行**；其中 4 个的名称与 `StringForDebug` 几乎逐字相同（CapturePawn、StrategicAction、TacticalBattle、PostponedAction），剩下一个 `TDynamicCampaignUnitOrderEventClientParameters` 对应 `BattleGroupOrder`（unit order 过滤器存在）。因此 `ClientType` 的 1–5 映射为：

| ClientType | 调试名 | 对应的事件客户端参数类（推断，按类名） | 旁证（过滤器 / 脚本导出名） |
|---:|---|---|---|
| 1 | BattleGroupOrder | `TDynamicCampaignUnitOrderEventClientParameters` | `TDynamicCampaignEventFilterUnitOrders` / `...UnitOrderSpecific` / `...ForOrders` |
| 2 | Capture Pawn | `TStrategicMapEventCapturePawnClientParameters` | `TDynamicCampaignEventFilterCapturePawn` |
| 3 | StrategicActionEvent | `TStrategicMapEventStrategicActionClientParameters` | `TStrategicMapEventFilterStrategicAction` |
| 4 | TacticalBattle | `TStrategicMapEventTacticalBattleClientParameters` | `TDynamicCampaignEventFilterTacticalBattle` / `...WithBattleGroup` / `...WithBattleGroupAndZone` |
| 5 | Postponed Card Action | `TStrategicCardPostponedActionEventClientParameters` | EXE 导出 `SetStrategicCardPostponedActionEventCallback`（26814220）、`PostStrategicCardPostponedActionEventInSequencer`（26814268） |

> **“Client” 不是网络客户端**：上下文是 `TDynamicCampaignEventClientParameters` / `EventSequencer`，即动态战役事件系统里一类“事件客户端/事件来源”。把它说成“5 种事件客户端类型”比“客户端”直译准确。**这个对应关系是按类名匹配的推断**——数据里没有引用能把某条 descriptor 连到某个参数类；RTTI 也没有给出枚举名的数值定义。

### 3.2 从 schema 能推出、不能推出什么

- **能**：这个类只有 4 个字段，唯一的“内容”是 1 个 int、1 个 debug 字符串、1 个 debug 颜色、1 个 16 B 身份。它**没有数值/引用/脚本/本地化**，所以它不是事件实例、不是条件、不是动作、不是弹窗文本。
- **最合理的用途推断**：动态战役事件序列器捕获 5 类事件（战斗群命令、俘获、战略行动、战术战斗、延迟卡牌行动）。本表为这 5 类提供 **调试标签 + 类别色**（字段名 `*ForDebug`；5 色是互不相同的类别色；与其它 Color32 值不共享）。最可能出现在开发者日志、调试事件流/时间线/覆盖层或序列器状态面板。**没有证据说它影响玩法；也没有实测证明它只影响调试。**
- **不能证明**：谁读它、在哪个 build 读、`StringForDebug` 是否就是显示文本还是日志 key、`ColorForDebug` 是文字色还是图例色、颜色是否带动画/透明度。全在 §9 open questions。
- **不是**“5 种可配置事件模板”：没有任何事件 ID、`Condition`、`Action`、`Campaign` 字段；动态战役的事件逻辑在 `.xyz` 脚本与 `ndfscripting` 动作图里（`DynamicCampaignPostEventPopup_WithLocalizedContent`、`DynamicCampaignDialogLine`、`DescriptorLaunchEffetMap` 等），与这张表无静态引用边。

## 4. EXE 静态证据（只读）

### 4.1 字符串

`data/orig/WarGame3.exe.orig`（PE32，ImageBase 0x400000）文件偏移：

| 偏移 | 字符串 |
|---:|---|
| 22700676 | `TDynamicCampaignEventDescriptor` |
| 22700708 | `ClientType` |
| 22700720 | `StringForDebug` |
| 22700736 | `ColorForDebug` |
| 22742972 | `BattleGroupOrder`（同名独立串，位于 Order 名表一带；本类标签来自 NDF STRG，两者没有引用关系证据） |
| 26813412 | `TStrategicMapEventCallback` |
| 26813392 | `ExecuteEventAction` |
| 26814220 | `SetStrategicCardPostponedActionEventCallback` |
| 26814268 | `PostStrategicCardPostponedActionEventInSequencer` |
| 26814736 | `SetEventPopupCallback` |
| … | RTTI 区（27962376–27963584）里 `TPropertyTraits<W4Type@TDynamicCampaignEventClient>`、`TDynamicCampaignEventClientParameters`、`TDynamicCampaignEventSequencer`、`TDynamicCampaignEventDescriptor`、`TProperty<TEugString,...>`、`TProperty<ColorRGBA,...>`、`TDynamicCampaignEventFilter` 等 |

### 4.2 类注册 / 字段注册代码（capstone 反汇编，只读）

- **类注册**（函数 @`0xA899C0`）：`push 0x19A6E84`（= 类名串 VA）、`push 0x20`（类名长 32）、`push 0xA8A150`（factory）、`push dword ptr [0x204A3FC]`（类型注册表对象）→ `call 0x54F140`；返回的类描述符存入全局 `0x2036384`。也就是 NDF 数据系统确实注册了 `TDynamicCampaignEventDescriptor` 这个类，而不是死字符串。
- **字段注册**（函数 @`0xA8A560`，依次处理 3 个命名属性）：
  - `push 0x19A6EA4`（`ClientType`）@ `0xA8A591`（前面 `push 0x1c`，len=28）；
  - `push 0x19A6EB0`（`StringForDebug`）@ `0xA8A5C0`；
  - `push 0x19A6EC0`（`ColorForDebug`）@ `0xA8A65A`。
  - 这些字段对象各分配 0x30 字节；`DescriptorId` 不在这个 builder 的字段名串里（推测由通用层处理）。
- **构造**（@`0xA8A150`）：`push 0x20` → `call 0x556F90` 分配 **32 字节**；设 vtable `0x19A6E5C`、`[esi+0x1c]=0`，调基类构造并 `ret`。大小与 16 B id + 4 B enum + 4 B string + 4 B color + 4 B vtable 相符（具体字段偏移未逐一验证）。
- **xref**：全局类描述符指针 `0x2036384` 只有 **8 处** xref（初始化/析构/移除/属性注册/构造/getter 等基础设施）；getter `0xA8B7A0`（`mov eax,[0x2036384]; ret`）在 .text 里 **0 个直接 `call` 调用点**（可能经函数指针/虚表）。**没有找到**直接读取这 5 条数据行、或按 `ClientType` 查表的静态消费者函数。
- 这说明：EXE 认识这个类与 3 个字段名，但“拿这 5 条做什么”无法靠静态 xref 坐实。与 §1 的“0 条 NDF 引用”合起来看，若运行期有消费，只能是数据层遍历/反射/表查找，未见直接证据。

## 5. 怎么用 / 怎么改

**定位**：`/unit` 里看不到（0 入边，不在 T-34 链）。在表编辑器按类名 `TDynamicCampaignEventDescriptor`（class index 363，共 5 条）或 id #122359–#122363 打开；也可以按 `ClientType` 1–5 找对应行。不要按 `ClassNameForDebug` 找（没有这个字段）。

**如果只想改调试元数据（最安全）**：

1. 备份 `data/ndf/everything.ndfbin`。
2. 5 条都是独立的，无共享对象——可以直接改 `StringForDebug` / `ColorForDebug`，不会波及另 4 条；无需 clone。
3. 一次只改一条：如 #122360 的 `StringForDebug` → `Capture Pawn_X`（TableString 需 STRG 条目；用编辑器加 STRG 或选用已有串做对照）；或 #122362 的 `ColorForDebug` 红→绿。
4. 保留 `ClientType`、`DescriptorId` 不动（它们是身份/对照）。
5. 进动态战役触发对应动作（Capture Pawn 事件 / 战术战斗），看日志/调试显示有没有变。实验规格见 §7。

**如果想做事件内容**：改这里没用。去战役 `.xyz` 的 effect-map 描述符（`DynamicCampaignPostEventPopup_WithLocalizedContent` 是内联弹窗；`DynamicCampaignDialogLine` 是对话；`DescriptorLaunchEffetMap` 是入口）或 `ndfscripting` 的 NDF 动作图。本类没有文本/条件/触发/动作字段，也没有事件 id。

**如果要克隆/新增行**：不要按普通模块的 clone 流程来想。需要：新 object id（数据导出器）、新 16 B DescriptorId、新 `ClientType` 值（但 C++ 枚举只有 5 个）、加入 TOPO 顶层（没有 EXPR 路径要补）。RTTI 没有第 6 个 `*ClientParameters` 子类/过滤器；**仅数据加行不会造出一个新事件类型**（DCD-T5）。

**如果要实现调试显示**：需要 native 侧（或工具）按类遍历这 5 条、按 `ClientType` 建表，然后读 `StringForDebug`/`ColorForDebug`；这一步当前未证实存在，也没有 API 文档。

## 6. 坑

1. **名字骗人**：`*EventDescriptor` 听起来像事件定义，但它没有文本/条件/触发/动作；只是“事件客户端类型 → 调试名/色”的 5 行枚举。
2. **不是弹窗表**：`TStrategicMapEventPopupDescriptor` 才是 365 条弹窗模板；本类只是 id 紧邻其前。`.xyz` 的 2 个内联弹窗是第三套，也不引用本类。
3. **`StringForDebug` 是 TableString，不是 LocalisationHash**：它不进 `.dic`；`Capture Pawn` 的空格不是拼写错误。不能用它改玩家可见文案。
4. **`ClientType` 是 `TDynamicCampaignEventClient::Type`（1–5）**，不是网络客户端/玩家人数；RTTI 里正好 5 个 `*ClientParameters` 子类，别扩成 6。
5. **`DescriptorId` 是 16 B，不是 u64 / object id**；`(0,0,7,1..5)`，第 4 个 u32 == ClientType，kind 7 只此 5 条。不要复制、手拼或当随机 GUID。
6. **0 引用 / 无 EXPR ≠ 死数据**：5/5 在 TOPO，EXE 有类/字段注册与反射；同类 TOPO-only 单例还有 `TShowRoomDeckSerializer` 等。
7. **但注册/有字段 ≠ 现版一定用**：没有消费者 xref，`ForDebug` 是否只在 debug build 生效未测。
8. **全表 4/4 填满**：没有稀疏缺省；不必补属性/补 `ClassNameForDebug`。
9. **id / class index 依赖 build**：`everything.ndfbin` build 131544（126,019 对象 / 375 类），别硬编码进 mod 逻辑。
10. **在 `/unit` 里找不到**：没有 T-34 引用、没有 EXPR 路径、无入边。只能表编辑器/按类枚举。
11. **颜色不是玩法数值**：5 个 Color32 在全库独一份、第 4 字节全 255（按 RGBA 即 alpha）；改色很可能只影响调试显示（未测）。
12. **无共享**：5 条各用各的字符串/颜色/ID；改一条不影响另 4 条。但每条是“全局唯一一行”，改了影响该 ClientType 的显示。
13. **旧资料误归类**：被旧页面列为“任务/区域管理器”之一；别据此当 manager 用。
14. **BattleGroupOrder 与 UnitOrder**：RTTI 对应类叫 `TDynamicCampaignUnitOrderEventClientParameters`，过滤器叫 `UnitOrders`/`UnitOrderSpecific`/`ForOrders`；不要拆成两个 ClientType。

## 7. 实验规格（tests，全部 `not_run`；本次未启动游戏）

| id | 状态 | 做什么 | 怎么判读 |
|---|---|---|---|
| **DCD-T1** | not_run | 隔离副本只把 #122360.`StringForDebug` 从 `Capture Pawn` 改成 `Capture Pawn_X`（需 STRG 条目）。启动 Army General 动态战役（如 campdyn_pusan_pocket / 2nd Korean War），触发一次 Capture Pawn 类事件，查开发者控制台、日志、事件调试面板/覆盖层。 | 若出现 `Capture Pawn_X` → 该字段被调试显示消费；若全无变化：不能证明没用（可能 debug-only、需开关、或无可见 UI）。 |
| **DCD-T2** | not_run | 只把 #122362（4 TacticalBattle）的 `ColorForDebug` (192,28,28,255) → (28,192,28,255)；另做一组把 #122361 与 #122362 的 `ColorForDebug` 互换（其它字段不动）。启动战役进入战术战斗，看事件日志/调试显示里 TacticalBattle 的颜色。 | 单改后 TacticalBattle 变绿 → 颜色被消费；互换后 TacticalBattle 变青、StrategicAction 变红 → 按 ClientType 所在行取色；都不变 → 未观察到消费。 |
| **DCD-T3** | not_run | (a) #122363.`ClientType` 5→4（重复）；(b) #122362 与 #122363 的 ClientType 互换 4↔5（Strings/Colors/DescriptorId 不动）；(c) #122359.`ClientType` 1→0 或 6（越界）。每次只加载一组，启动战役、触发 TacticalBattle / Postponed Card Action，记录加载报错、调试名/色跟谁走、事件是否丢失/崩溃。 | 若 ClientType 是注册/查表键：(a) 报错/覆盖/丢一类，(c) 越界报错或静默；若 (b) 名称/颜色/事件绑定都跟 ClientType 走而非 DescriptorId → 键是 ClientType；也可检验 5 类是否强制枚举。 |
| **DCD-T4** | not_run | 只把 #122360.`DescriptorId` 最后 u32 2→99（另一组复制 #122359 的 16 B 造成重复）。启动战役、触发 Capture Pawn，看是否仍正常、日志是否报 DescriptorId 不匹配/重复或丢描述符。 | 若 DescriptorId 只是注册身份，可能无感；若按它查表，会找不到调试描述符/校验失败/重复冲突。 |
| **DCD-T5** | not_run | 克隆 #122363 → 新 object id、新 16 B DescriptorId `(0,0,7,6)`、`ClientType=6`、`StringForDebug='TestSix'`、`ColorForDebug=(255,255,255,255)`；只加入 TOPO，不接引用（无 EXPR）。启动游戏进战役，看是否加载报错/日志/调试显示多出 `TestSix` 或第 6 类。 | 预期枚举封闭 → 被忽略或被校验拒绝；若出现/崩溃 → 有按数据行扩展的路径。需要可写 TOPO 的导出器，属后续工作。 |

> 所有实验都要先备份原版 `everything.ndfbin`，在隔离 mod 副本里做；不要改共享原档。修改 STRG/对象/TOPO 不是同尺寸 scalar 补丁，需导出器。

## 8. 证据清单（可复算）

- `schema_reference.json` L29667–29733：`objects: 5`；4 props（ClientType / ColorForDebug / DescriptorId / StringForDebug）全部 used=total=5、fill=1.0。`schema_classes.json` L92 有类名；`UNIT_SCHEMA.md` L436 同（5 / 4）。
- 重算：class index **363**；prop id **1978–1981**；对象 id **122359–122363**（连续）；每对象恰 4 属性；无第 5 属性/无 ClassNameForDebug/_ShortDatabaseName。
- 值型：DescriptorId 5×0x1A（16 B），ClientType 5×0x02，StringForDebug 5×0x07，ColorForDebug 5×0x0D；其它 0 次；填充 20/20 = 100%。
- DescriptorId：5 个 = (0,0,7,1)…(0,0,7,5)；全库 6,958 个字段 / 6,958 个不同 16 B；kind 直方图 0:2218,1:23,2:360,3:2227,4:14,5:8,6:2092,**7:5**,10:11；kind 7 只属于本类；seq == ClientType。
- TOPO 5/5（30,258 top；每个 id 1 次）；EXPR 0/5（15,874 条唯一导出路径 / 15,874 个不同 oid 无一命中；1,781 个 top 无 EXPR，本类在列）。
- ObjectReference 全库 385,812 条（126,019 对象，递归含 Map key）→ 指向本类 **0**；本类出边 **0**。解压全文 raw：5 个 object id 各只在 TOPO 命中 1 次；5 个 16 B DescriptorId 各只自身字段 1 次。
- 场景扫描：17,751 个 `.ndfbin/.xyz/.kdt/.scenario/.dic`（非 .dic 13,521）里类名/字段名/5 个 id/5 个完整 DescriptorId 全 0；`.dic` 里 122360 四字节偶中 2 次，无上下文。
- STRG 29887–29891：`BattleGroupOrder` / `Capture Pawn` / `StrategicActionEvent` / `TacticalBattle` / `Postponed Card Action`；每个串在全库所有 TableString 里只被自身 StringForDebug 使用 1 次。
- ColorForDebug：5 个 Color32 值（第 4 字节全 255；按 RGBA 读，通道序未验证），全库 65 个不同 Color32 值里各只出现 1 次。
- 邻域：122357 TShowRoomNdfDeckManager、122358 TShowRoomDeckSerializer、122359–122363 本类、122364+ TStrategicMapEventPopupDescriptor；无引用边。
- RTTI：`re_rtti.txt` L6850–6866、6894、8408–8412、8475–8478、8997–8998、9004、9066（5 个 *ClientParameters 子类、EventSequencer 单例、`_MW` 变体、12 个 TDynamicCampaignEventFilter*、2 个 TProperty 反射类型）。
- EXE 字符串偏移：22700676 / 22700708 / 22700720 / 22700736；26813412 / 26813392 / 26814220 / 26814268 / 26814736；RTTI 27962376–27963584。
- EXE 反汇编：类注册 @0xA899C0（push 0x19A6E84 @0xA89A23；len 0x20；factory 0xA8A150）；字段注册 @0xA8A560（ClientType @0xA8A591、StringForDebug @0xA8A5C0、ColorForDebug @0xA8A65A）；构造 alloc 0x20 @0xA8A150；getter 0xA8B7A0；全局 0x2036384 的 8 处 xref 全是基础设施；无直接消费者 xref。
- 社区：web_search 对 `TDynamicCampaignEventDescriptor` / `TDynamicCampaignEventSequencer` / `TDynamicCampaignEventClient` / `BattleGroupOrder Capture Pawn` / `Postponed Card Action` 无专门结果；WGRD-Mod-Toolkit parameters、rd_mod docs、WRG-Patcher、WGRD-Mod-Manager 均 0 命中；NexusMods Airland Dragon 帖只讲 Modding Suite 改 ndfscripting。
- 只读脚本（`%TEMP%`）：`dync_analysis1.py`、`dync_extra.py`、`dync_scan_vfs.py`、`dync_xrefs.py`、`dync_xrefs2.py`、`dync_disasm.py`。

## 9. 不确定项 / 开放问题

1. **运行期消费者**：谁读这 5 条？是事件序列器调试日志、事件调试面板/时间线/地图覆盖层，还是只有编辑器/工具？无直接 xref；需反编译/运行期调试。
2. **`StringForDebug` / `ColorForDebug` 的可见性**：shipping build 里是否用？名字是显示文本还是日志 key？颜色是文字色、标记色还是图例色？是否有 alpha 用途？
3. **枚举数值**：`TDynamicCampaignEventClient::Type` 是否就是 1..5，数值是否逐一对上，只有按类名推断；未见枚举定义本体。
4. **BattleGroupOrder ↔ UnitOrder**：标签 `BattleGroupOrder` 与 RTTI 类 `TDynamicCampaignUnitOrderEventClientParameters` 不是逐字同名；是否是同一类需反编译证实。
5. **数据表如何被取用**：TOPO-only、无 EXPR、无引用、无直接调用点；是否是 native 数据层按类遍历/按 `ClientType` 建表，还是仅遗留数据？
6. **`DescriptorId`**：kind=7 由谁生成/什么语义？只改第 4 个 u32（不再 == ClientType）会怎样？
7. **`_MW` 变体**：`TDynamicCampaignEventSequencer_MW` 是否共用本表，还是 MW 另有一套 descriptor？
8. **脚本层入口**：`.xyz` 反编译未见类名、字节扫描 0 命中；是否存在按数值 `ClientType` 注册/触发事件的隐藏入口？
9. **为什么只有 5 条、且排在 TShowRoomDeckSerializer 和弹窗表之间**：是作者/编辑器自动排序，还是同一批动态战役数据一起导出？对用途无证据。
10. **Color32 通道顺序**：RGBA 还是 BGRA 未反编译/显色验证；本档一律按 RGBA 解读，若反了颜色的叫法要修正（字节值/唯一性不受影响）。

## 10. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式）
- `data/reports/schema_reference.json` L29667–29733（TDynamicCampaignEventDescriptor：5 objects / 4 props）
- `docs/UNIT_SCHEMA.md` L436（5 实例 / 4 属性）
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（类型码 / 0x1A 16 B DescriptorId / 顶层对象 30,258 / EXPR 未完全解析）
- `docs/modules/deep/TStrategicMapEventPopupDescriptor.json`、`docs/modules/deep/TStrategicMapEventPopupDescriptor.md` L36–42（相邻类；不是弹窗表；`.xyz` 2 个内联动作）
- `docs/SCRIPT_DSL.md` L1–60、L466–481（.xyz 26 个；`DynamicCampaignPostEventPopup_WithLocalizedContent` 12 个参数）
- `docs/SCRIPTING.md` L15–114、L201–214（`.xyz` 战役脚本；campdyn `ndfscripting` 的另一条路）
- `archive/shelved/reverse_engineering/re_rtti.txt` L6850–6866、L6894、L8408–8412、L8475–8478、L8997–8998、L9004、L9066
- `data/orig/WarGame3.exe.orig` 只读字符串偏移 22700676 / 22700708 / 22700720 / 22700736 / 26813412 / 26813392 / 26814220 / 26814268 / 26814736，以及 RTTI 区 27962376–27963584
- `data/orig/WarGame3.exe.orig` 只读 PE/capstone：类/字段注册、构造、getter `0xA8B7A0`、全局 `0x2036384` xref
- `archive/shelved/bigmek_data/schema/component_audit.json` 的类项（count 5 / prop_count 4 / sample_ids 122359–122362）
- `archive/shelved/docs/PLAN_MAP_EDITOR.md` L279–294、`archive/shelved/docs/PROJECT_STATUS_old.md` L70–74（旧清单，仅历史）
- `archive/shelved/projects/editor/zh_labels.json` L1540（旧译名“事件描述符”）
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/*.md`：grep DynamicCampaignEvent / ClientType / BattleGroupOrder / StrategicActionEvent / Postponed Card Action = 0 命中
- `archive/research/rd_mod-src/development/docs`、`WRG-Patcher-src`、`WGRD-Mod-Manager-src`：同关键词 0 命中（rd_mod 只有 `local-artifacts.csv` 里 descriptorDynamicCampaign.xyz 等 Python 元数据，与本类无关）
- [TK3600's cheat sheets（社区 Wiki）](https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（本次未见本类条目）
- [NexusMods · Airland Dragon 帖](https://www.nexusmods.com/wargamereddragon/mods/1?tab=posts#1)（仅讲 Modding Suite 改战役 ndfscripting，无本类资料）
- Web search 2026-12-21：`"TDynamicCampaignEventDescriptor"` / `"TDynamicCampaignEventSequencer"` / `"TDynamicCampaignEventClient"` / `"BattleGroupOrder" "Capture Pawn"` / `"Postponed Card Action" Wargame` 无专门结果
- 只读重算脚本（`%TEMP%`）：`dync_analysis1.py`、`dync_extra.py`、`dync_scan_vfs.py`、`dync_xrefs.py`、`dync_xrefs2.py`、`dync_disasm.py`
