# TUniteDescriptorConstantes 深度档案 — 单位描述符常量

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-22 · 作者 `deep-unitedescconst` · 状态 **needs_test** · 置信度 **推测**（数据 / EXE 静态确定；字段的运行时效果未实测）
>
> 机器可读版：[`data/modules/deep/TUniteDescriptorConstantes.json`](../../../data/modules/deep/TUniteDescriptorConstantes.json)。
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR）。EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，imagebase `0x400000`）。**本轮只读；没有启动游戏，也没有改 NDF 或任何游戏文件。**

## 0. 一句话

**`TUniteDescriptorConstantes` 是经典 Wargame（非 Army General）的全局“模板索引”单例**：全库唯一对象 **#114243** 只有 **3 个 ObjectReference**，分别指向经典队伍模板 #114244（TModularUnitDescriptor，WorldIndex=2）、联盟模板 #114245（TModularUnitDescriptor，WorldIndex=3）、编组/队伍群模板 #114246（WargameGroup，TUniteDescriptor，WorldIndex=1）。它不是模块：0 条 NDF 入边、没有 EXPR 名，靠 `TSingleton<TUniteDescriptorConstantes>`（EXE 实例指针 **0x20349D0**）取用；EXE 里三个字段都有静态读点（Team +0x1C @0xA507B8、Alliance +0x20 @0xBBBD62、Group +0x24 经 getter 0xB9FFD0 @0xAC0420）。

```text
TUniteDescriptorConstantes #114243   class 277 · top=True · 3/3 字段 · 0 in / 3 out · 无 EXPR · TSingleton 0x20349D0 · classinfo 0x204B198
├─ TeamUnitDescriptor     → #114244 TModularUnitDescriptor  WargameTeamUnitDescriptor     (WorldIndex=2, DescriptorId [0,0,0,50])
│    ├─ [0] TeamAirportModule             → #114247 → SupplyDescriptor → #22 TModernWarfareSupplyDescriptor
│    ├─ [1] TeamCurrencyManagerModule     → #114248 → PiggyBanks[0] → #114258 TPiggyBankDescriptor (0 属性)
│    ├─ [2] TeamDeckModule                → #114249
│    ├─ [3] TeamProductionModule          → #114250
│    ├─ [4] ModernWarfareTechnologieManager → #114251
│    ├─ [5] EventInfoManager              → #114252 → HudSoundManager → #18436 TSoundManager → 9×THudSoundDescriptor → 5×TSoundDescriptor → 5×TSoundStream
│    ├─ [6] TeamDescription               → #114253
│    └─ [7] LinkAlliance                  → #114254  ← 与战略 Team #114262 共享（in=2）
├─ AllianceUnitDescriptor → #114245 TModularUnitDescriptor  WargameAllianceUnitDescriptor (WorldIndex=3, DescriptorId [0,0,0,52])
│    └─ [0] AllianceDescription           → #114255
└─ GroupUnitDescriptor    → #114246 TUniteDescriptor  WargameGroup (WorldIndex=1, DescriptorId [0,0,0,18])
     ├─ [0] GroupModule                   → #114256
     └─ [1] StateEngineGroup              → #114257 (InitialStateId='GroupIdle')
```

## 1. 数据事实速览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TUniteDescriptorConstantes`（单位描述符常量） | schema_reference、`class_schema_all.json`、[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L572 |
| class 索引 | **277**（0-based） | `core/ndf.py` 只读重算 |
| 声明属性 | **3**，prop_id **1588–1590**；全部 `ObjectReference`（NDF type `0xBBBBBBBB`） | PROP 段；schema_reference `objects=1`，3 props 均 `used=1/total=1/fill=1.0` |
| 实例 | **1**：#114243；OBJE offset **17,335,601**（`0x1088531`，解压 data） | `n.objects[114243]` |
| 填充 | **3/3**（100%）；没有别的字段 | `n.objects[114243].props` |
| 名字字段 | **无** `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId` / `ControllerName` / `WorldIndex` | `n.objects[114243].props` |
| top-level | **True**（TOPO 索引 11,396（0-based），共 30,258 项） | TOPO |
| EXPR 导出 | **0 条**（15,874 条唯一路径中没有指向 #114243 的） | 自写 EXPR 树遍历 |
| ObjectReference | **出 3 / 入 0**（126,019 对象、385,763 条 OREF 递归扫描） | 自写全量扫描 |
| 闭包 | **37 对象 / 20 类**（内部 40 条边；17 top=True / 20 top=False；外入 2 条） | BFS |
| T-34 | **不可达**：T-34-85M #19914 闭包 295 对象 / 107 类，交集 0 | BFS |
| 全 VFS | 12,093 个 ndfbin 全解析（0 失败，19.5 s）→ 仅 `pc/ndf/patchable/gfx/everything.ndfbin` | 自写扫描 |
| 历史层 | 11 个 `_ndfL_*.orig` 全部：1 实例、3 字段同顺序、同目标类；id 随层迁移 | §7 |
| 原生 | **TSingleton**；工厂 0xBA2640（0x28 B 对象），实例指针 0x20349D0，classinfo 0x204B198 | §4 |

对照 schema_reference 的 3 个自动中文直译（仅线索）：AllianceUnitDescriptor「联盟单位描述符（直译）」、GroupUnitDescriptor「组单位描述符（直译）」、TeamUnitDescriptor「队伍单位描述符（直译）」。这些直译不能替代下文语义。

> 旧资料：`archive/shelved/bigmek_data/schema/component_audit.json` 记 `count=1`、`sample_ids=[114243]`、`prop_count=3`、`documented_props=0`、`missing_props` 为全部 3 个字段；`class_schema_all.json` 记 `objects=1, property_count=3`。旧 `docs/modules/05-identity-logic.md` **没有收录本类**（grep 本类/字段名 0 命中）。

## 2. 唯一实例的字段全表

存盘顺序 = prop_id 顺序（**不是** schema_reference 的字母序）：

| # | prop_id | 属性 | native 偏移 | ObjectReference 值 | 目标类 | 目标短名 / EXPR | 静态字段读点 |
|---:|---:|---|---|---|---|---|---|
| 1 | 1588 | `TeamUnitDescriptor` | +0x1C | (114244, 278) | TModularUnitDescriptor | WargameTeamUnitDescriptor / `$/GFX/Everything/WargameTeamUnitDescriptor` | 0xA507B8 |
| 2 | 1589 | `AllianceUnitDescriptor` | +0x20 | (114245, 278) | TModularUnitDescriptor | WargameAllianceUnitDescriptor / `$/GFX/Everything/WargameAllianceUnitDescriptor` | 0xBBBD62 |
| 3 | 1590 | `GroupUnitDescriptor` | +0x24 | (114246, 82) | TUniteDescriptor | `_ShortDatabaseName`=WargameModularUnitGroupDescriptor / `ClassNameForDebug`=WargameGroup / `$/GFX/Everything/WargameModularUnitGroupDescriptor` | getter 0xB9FFD0（在 0xAC0420 调用） |

- 3 个 ObjectReference 是 NDF 的 `0xBBBBBBBB`（8 B：u32 object id + u32 classId），**不是** `0x09+0xAAAAAAAA` 的 IMPR import；DEEP_ERRATA E-001/E-004 的 import 误读不适用于本条目（闭包内也 0 个 `0xAAAAAAAA`）。
- OBJE 里每个值前有 `0x09`（T_REFERENCE）包装。原始 68 B 记录（class 277 + 3×20 B + END）：

```text
15 01 00 00  34 06 00 00  09 00 00 00  bb bb bb bb  44 be 01 00  16 01 00 00
35 06 00 00  09 00 00 00  bb bb bb bb  45 be 01 00  16 01 00 00
36 06 00 00  09 00 00 00  bb bb bb bb  46 be 01 00  52 00 00 00
ab ab ab ab
```

  - `0x1088535`=prop 1588，payload `0x1088541`=(114244, 278)
  - `0x1088549`=prop 1589，payload `0x1088555`=(114245, 278)
  - `0x108855D`=prop 1590，payload `0x1088569`=(114246, 82)
- 没有 `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId` / `WorldIndex`；本类不是 TUniteDescriptor 也不是 TModularUnitDescriptor。
- `schema_reference.json` 把属性按字母序列出（Alliance…、Group…、Team 末尾）；**写回按 prop_id 或字段名**。

### 2.1 ① TeamUnitDescriptor → #114244 `WargameTeamUnitDescriptor`

- 目标：`TModularUnitDescriptor`，class_id 278，top=True，`_ShortDatabaseName=29582 'WargameTeamUnitDescriptor'`，DescriptorId 16 B `00000000000000000000000032000000`（LE u32 `[0,0,0,50]`），**WorldIndex=2**，EXPR `$/GFX/Everything/WargameTeamUnitDescriptor`；无 ClassNameForDebug（该类只有 4 字段）。
- Modules 长 **8**（`T_LIST of 单键 T_MAP {TableString→ObjectReference}`，不是 TModuleSelector）：

  | # | 槽键（STRG idx） | 目标对象 / 类 | 关键内容 |
  |---:|---|---|---|
  | 0 | TeamAirportModule (29574) | #114247 TModernWarfareTeamAirportModuleDescriptor | ControllerName='TeamAirportController'；SupplyDescriptor→#22 TModernWarfareSupplyDescriptor |
  | 1 | TeamCurrencyManagerModule (29575) | #114248 TTeamCurrencyManagerModuleDescriptor | ControllerName='TeamCurrencyManagerController'；PiggyBanks[0]→#114258 TPiggyBankDescriptor（0 属性） |
  | 2 | TeamDeckModule (29576) | #114249 TTeamDeckModuleDescriptor | ControllerName='TeamDeckController' |
  | 3 | TeamProductionModule (29577) | #114250 TWargameTeamProductionModuleDescriptor | ControllerName='TeamProductionController' |
  | 4 | ModernWarfareTechnologieManager (29578) | #114251 TModernWarfareTechnologieManagerDescriptor | ControllerName='ModernWarfareTechnologieManagerController' |
  | 5 | EventInfoManager (29579) | #114252 TWargameEventInfoManagerDescriptor | EventInfoManagerController；HudSoundManager→#18436 TSoundManager；SoundAcknowUnitPriority=1；SoundAcknowUnitDuration=5 |
  | 6 | TeamDescription (29580) | #114253 TWargameTacticalBattleTeamDescriptionModuleDescriptor | ControllerName='TeamDescriptionController' |
  | 7 | LinkAlliance (29581) | #114254 TLinkAllianceModuleDescriptor | ControllerName='LinkAllianceController'；**共享**：也挂 #114262.Modules[4] |

- 语义：EXE 0xA507B8（函数 0xA504F0，EXE 命令表 0x1DAED70 条目 `CreateTeamFromPython` 的 handler）执行 `mov eax,[0x20349D0]; push 0; push 1; push dword ptr [eax+0x1C]; ... call 0xAFCED0`——把该模板传给“由描述符创建实体”的通用 helper。对照同表 `CreateTeamFromSave` 的 handler 0xA508B0 不读 Team 字段、也不直接调 0xAFCED0；按现有静态证据它是脚本/命令创建新队伍时用的模板。
- 改法：最小试验可改 #114244 内的叶子（例如 #114247.SupplyDescriptor 或 #114248.PiggyBanks）；换整套：克隆 #114244（及要改的模块）、给新的 DescriptorId/_ShortDatabaseName，再把本字段 payload 改指克隆（保持 classId 278）。`NdfEditor.set_scalar` 不支持 OREF，要直接改 8 B payload 或自写写入 helper。不要改 `WorldIndex=2` 除非配好 WorldIndex 2 的 world 控制器；不要只克隆而不改字段。全局影响经典 Wargame 所有队伍（推测）。

### 2.2 ② AllianceUnitDescriptor → #114245 `WargameAllianceUnitDescriptor`

- 目标：`TModularUnitDescriptor`，class_id 278，top=True，`_ShortDatabaseName=29584 'WargameAllianceUnitDescriptor'`，DescriptorId `00000000000000000000000034000000`（LE u32 `[0,0,0,52]`），**WorldIndex=3**，EXPR `$/GFX/Everything/WargameAllianceUnitDescriptor`；无 ClassNameForDebug。
- Modules 长 **1**：`[0] AllianceDescription (29583) → #114255 TAllianceDescriptionModuleDescriptor`（ControllerName='AllianceDescriptionController'，**只有**这一个属性；没有描述文本/名称/旗帜/本地化 token）。
- 语义：EXE 0xBBBD62（函数 0xBBBB30）`mov eax,[0x20349D0]; ... push dword ptr [eax+0x20]; ... call 0xAFCED0`。0xBBBB30 的**唯一**调用者 0xA62441 在函数 0xA623F0 内；该函数以 `0x1DB3AA4 ('WorldCreateAllAllianceUnits')` 调 0x1543E40 注册/查找（0xA62474）。所以目前静态上它只挂在一条名为“WorldCreateAllAllianceUnits”的脚本/世界命令路径上（是否玩家可达未证）。
- 改法：负载在 0x1088555；classId 必须 278；换成克隆 #114245（至少带 #114255）后改字段。直接改 #114255 只影响这一个联盟模板的唯一模块；#114255 入边 1。

### 2.3 ③ GroupUnitDescriptor → #114246 `WargameGroup`（TUniteDescriptor）

- 目标：`TUniteDescriptor`，**class_id 82**，top=True，`_ShortDatabaseName=29587 'WargameModularUnitGroupDescriptor'`，**ClassNameForDebug=29588 'WargameGroup'**，DescriptorId `00000000000000000000000012000000`（LE u32 `[0,0,0,18]`），**WorldIndex=1**，EXPR `$/GFX/Everything/WargameModularUnitGroupDescriptor`；是三个目标里**唯一不是 TModularUnitDescriptor** 的完整单位描述符。
- Modules 长 **2**：
  - `[0] GroupModule (29585) → #114256 TGroupModuleDescriptor`（`_ShortDatabaseName='WargameGroupModuleDescriptor'` 29598，ControllerName='GroupController' 29599；0 出边）
  - `[1] StateEngineGroup (29586) → #114257 TStateEngineModuleDescriptor`（`_ShortDatabaseName='WargameGroupStateEngineDescriptor'` 29600，ControllerName='StateEngineGroupController' 29601，InitialStateId='GroupIdle' 29602）
- 语义：EXE getter **0xB9FFD0** 就是 `mov eax,[ecx+0x24]; ret 4`；全 .text 唯一调用点 **0xAC0420**（函数 0xAC0340，先 `mov ecx,[0x20349d0]`）。0xAC0340 的 4 个调用者：0xB36BD6、0xBF6832（push 0x24）、0xBF6927（push 0x22）、0xC2C063（push 0x21）；0xAC0AA5 调 0xAFCED0。0x21/0x22/0x24 很像实体类型枚举，未解。最合理：它是经典对局内多公司/多单位编组（Group）的实体模板，由 `GroupController` 与 `StateEngineGroup` 驱动（与 TGroupModuleDescriptor / TStateEngineModuleDescriptor 深档一致，未实测）。
- 改法：负载在 0x1088569；classId 必须 **82**（不要拿 TUniteAuSolDescriptor）。克隆时新 16 B DescriptorId；`#114246/#114256/#114257` 三者都 top=True（后两者无 EXPR）。优先试 `#114257.InitialStateId` GroupIdle→GroupOrder；整链克隆后改字段（见 TGroupModuleDescriptor 深档 GRP-T4/T7、TStateEngineModuleDescriptor 深档 SE-T6）。

## 3. 引用关系、登记与可达性

### 3.1 0 入边，但绝不是孤儿

- 全库 126,019 对象递归扫描（ObjectReference / List / Map / MapList）→ 指向 **#114243 = 0**。
- 但 EXE 中 `[0x20349D0]`（单例实例指针）有 **8 处**立即数引用：
  - 工厂写：`0xBA26AE`；
  - 析构/清理 A：`0xB9C6AB`（读实例、`add eax,0xC` → call 0x514C30）、`0xB9C6CB`（写 0 清空）；
  - 析构/清理 B：`0xB9CC6E`、`0xB9CC8E`（同样读后清 0）；
  - 读：`0xA507B8`（Team +0x1C）、`0xAC0408`（把实例作 this 调 getter）、`0xBBBD62`（Alliance +0x20）。
- RTTI `re_rtti.txt` L7878 `.?AVTUniteDescriptorConstantes@IA@Eugen@@`、L7879 `.?AV?$TSingleton@VTUniteDescriptorConstantes@IA@Eugen@@$0A@@Meta@Eugen@@` → C++ 单例。
- 注册：0xB9E4E0，`push 0x28`（对象 40 B）、`push 0x19B7D24`（类名串）、`push 0xBA2640`（工厂），classinfo → **0x204B198**。工厂 0xBA2640：alloc 0x28 → `mov [0x20349D0],edi` → 写 vtable → 清 0 三个字段 → 返回。字段绑定器 0xBA3750：以 0x204B198 的 classinfo 依次绑定 +0x1C / +0x20 / +0x24（ObjectReference binder 0xA7E5F0）。

### 3.2 三个目标与它们的入边

| 目标 | 类 | in | 来源 | EXPR | top |
|---|---|---:|---|---|---|
| #114244 | TModularUnitDescriptor | 1 | #114243.TeamUnitDescriptor | $/GFX/Everything/WargameTeamUnitDescriptor | True |
| #114245 | TModularUnitDescriptor | 1 | #114243.AllianceUnitDescriptor | $/GFX/Everything/WargameAllianceUnitDescriptor | True |
| #114246 | TUniteDescriptor | 1 | #114243.GroupUnitDescriptor | $/GFX/Everything/WargameModularUnitGroupDescriptor | True |

- 三个目标都没有 TModuleSelector 入边，也没有其它 NDF 持有者；它们的入边就是本类的 3 个字段。
- 目标模板的所有权全在 NDF 之外：0 入边的根 #114243 由 TSingleton 静态指针取用；三个目标同时有 EXPR 名（`m.find` 的命名入口），但谁是运行时权威入口未证（见 §9）。

### 3.3 闭包与共享

- 从 #114243 出发的 BFS 闭包 = **37 对象 / 20 类**。类直方图：THudSoundDescriptor 9、TSoundDescriptor 5、TSoundStream 5、TModularUnitDescriptor 2，其余 18 类各 1（含根和三个目标）。
- 闭包内部 40 条边，**无出闭包边**；闭包外入边 2 条：
  - **#18436 TSoundManager**（in=2，来源 #114252.HudSoundManager 与 TWorldInterface #115030.HudSoundManager）——改动会影响世界 HUD；
  - **#114254 TLinkAllianceModuleDescriptor**（in=2，来源 #114244.Modules[7] 与 #114262.Modules[4] 战略 Team）——改动会同时影响两种模式。
  - 内部共享（只影响闭包内）：#18446（in=3，来源 18437/18438/18442）、#18448（in=2）、#18450（in=2）。其余闭包对象各 in=1（根 in=0）。
- 只有 4 个闭包对象有 EXPR：三个目标 + #18436 `$/GFX/Everything/HudSoundManager`；#114243 无 EXPR。

### 3.4 与对称类 / 同类名区分

| 类 | 对象 | 字段 | 说明 |
|---|---|---|---|
| **TUniteDescriptorConstantes**（本类，277） | #114243 | 3 | 经典 Team / Alliance / Group |
| TModernWarfareUniteDescriptorConstantes（290） | #114259 | 6 | Army General：2 ghost + FakeTargetInGeoDB + VictoryPoint + 战略 Team #114262 + 战略 Alliance #114263；0 入边、无 EXPR、TSingleton 实例指针 0x204B40C；与本类互不引用，唯一共享对象是 #114254。 |
| TUniteDescriptorBarycentre | 1 实例 | 5 | 同名前缀的另一个类（`_ShortDatabaseName, ClassNameForDebug, DescriptorId, GfxDescriptorPorteur, Modules`）；不是常量单例。勿合并。 |
| TModularUnitDescriptor（278） | 4 实例 | 4 | #114244 / #114245（经典）/ #114262 / #114263（战略）。Team/Alliance 的类；没有 ClassNameForDebug。 |
| TUniteDescriptor（82） | 2,641 实例 | 22 | #114246 WargameGroup 的类（完整单位描述符，有 ClassNameForDebug、StateEngineGroup）。 |

### 3.5 T-34 可达性

**不可达（0 条路径）**。Unit_T34_85M #19914 是 `TUniteAuSolDescriptor`，闭包 **295 对象 / 107 类**；#114243 闭包 37 对象 / 20 类，交集 0。#114243、#114244/#114245/#114246、它们的模块、#22、#18436 都不在 T-34 闭包。本类也不在 `/unit` 从 T-34 钻取的层级里；请在表编辑器按类名/id 打开。

### 3.6 全库 / 历史分布

- 全 VFS（`core/game_data.py`）12,093 个 ndfbin 全解析 0 失败（19.5 s）→ 只有 `pc/ndf/patchable/gfx/everything.ndfbin`，只有 #114243 一个实例。
- 11 个历史层（`_ndfL_*.orig`，EDAT→everything.ndfbin）：每层 class 索引恒 277、1 实例、top=True、3 字段同顺序、目标类恒 2×TModularUnitDescriptor + 1×TUniteDescriptor。对象 id 随层迁移（§7 表）。
- 类实例规模：TUniteDescriptorConstantes 1；TModularUnitDescriptor 4；TUniteDescriptor 2,641；TModernWarfareSupplyDescriptor 2；TSoundManager 1；THudSoundDescriptor 9；TSoundDescriptor 6,117；TSoundStream 5,938；TStateEngineModuleDescriptor 5；TPiggyBankDescriptor 3。

## 4. EXE 静态证据

只读反汇编 / 字符串 / 立即数扫描，二进制 `data/orig/WarGame3.exe.orig`（30,103,040 B，imagebase 0x400000，sha256 `fe70e785…ecde`）。**未运行游戏。**

### 4.1 RTTI / 注册 / 工厂 / 字段绑定

- **RTTI**：`re_rtti.txt` L7878–7879（见 §3.1）。
- **类名串**：VA **0x19B7D24** `'TUniteDescriptorConstantes'`，全 .text 只有 1 处引用（0xB9E543）。属性名串 VA 0x19B7D40 / 0x19B7D54 / 0x19B7D6C，分别被 0xBA375B / 0xBA3774 / 0xBA378D 的 push 引用（binder 0xBA3750 内）。
- **注册** 0xB9E4E0：`0xB9E503 cmp [0x2011CD4],0`；`0xB9E511 mov eax,[0x204B198]` 判空；`0xB9E53F–0xB9E555`：push 0 / push **0x28** / push 0x19B7D24 / push 0xBA2640 / push [0x2011CD4] / call 0x54F140；`0xB9E55A mov [0x204B198],eax`。→ classinfo = **0x204B198**。
- **工厂** 0xBA2640：push 0x28 → call 0x556F90 (alloc) → call 0x54EC90 (base ctor)；0xBA268B `lea esi,[edi+0xC]`；**0xBA26AE `mov [0x20349D0],edi`**（单例实例指针）；0xBA26B9/0xBA26C2 写 vtable（0x19B7CF4 / 0x19B7D20；子对象 0x19B7CEC）；0xBA26CA–0xBA26D8 把 `[edi+0x1C]` / `[edi+0x20]` / `[edi+0x24]` 清 0；返回 edi。
- **字段绑定器** 0xBA3750：`mov esi,[0x204B198]`；push **0x1C** / push 0 / push 0x19B7D40 → call **0xA7E5F0**（ObjectReference binder）→ push 结果 → call 0x5658A0；再 **0x20** + 0x19B7D54、**0x24** + 0x19B7D6C 同样。→ C++ 单例 +0x1C/+0x20/+0x24 = Team/Alliance/Group，均为 OREF 字段，**没有别的属性**。
- **EXE 里没有 EXPR 名**：`WargameTeamUnitDescriptor` / `WargameAllianceUnitDescriptor` / `WargameModularUnitGroupDescriptor` 在 EXE 的 ASCII 和 UTF-16LE 都 0 次；三个 EXPR 名只存在于 NDF（EXPR 段）。所以静态只能证 TSingleton 字段读点，不能证“按名字找模板”的运行时路径。

### 4.2 实例指针 `[0x20349D0]` 的 8 处引用

| 地址 | 作用 | 说明 |
|---|---|---|
| 0xBA26AE | 工厂写 | `mov [0x20349D0],edi` |
| 0xB9C6AB / 0xB9C6CB | 析构/清理 A | 读实例 → `add eax,0xC` → call 0x514C30；写 0 清空 |
| 0xB9CC6E / 0xB9CC8E | 析构/清理 B | 同上（另一条析构/清理路径） |
| **0xA507B8** | **读 Team (+0x1C)** | 函数 0xA504F0；push 0 / 1 / [eax+0x1C] → 0xAFCED0 |
| **0xAC0408** | **取 Group（交 getter）** | 先 `mov ecx,[0x20349d0]` → call 0xB9FFD0（`mov eax,[ecx+0x24]; ret 4`） |
| **0xBBBD62** | **读 Alliance (+0x20)** | 函数 0xBBBB30；push 0 / 1 / [eax+0x20] → 0xAFCED0 |

没有其它立即数引用，也没有把实例指针拷贝到别处的代码。

### 4.3 三个字段读点与触发线索

- **Team —— 0xA507B8（函数 0xA504F0）**
  - 字节：`mov eax,[0x20349D0] … push 0; push 1; push dword ptr [eax+0x1C]; lea …; call 0xAFCED0`（0xA507CC）。
  - **0xA504F0 = EXE 命令表条目 `CreateTeamFromPython` 的 handler**。命令表在 0x1DAED30 起，5×16 B：`OnAllTeamCreated`(0x1DAEABC)→0xA50A60、`ActivateIA`(0x1DAECE0)→0xA50340、`SetTeamNextFrame`(0x1DAECEC)→0xA50B10、`CreateTeamFromSave`(0x1DAED00)→0xA508B0、**`CreateTeamFromPython`(0x1DAED14)→0xA504F0**（条目在 0x1DAED70）。
  - 对照：`CreateTeamFromSave` 的 0xA508B0 不读 Team 字段，也不直接调 0xAFCED0 → “从存档重建”走另一条路。
- **Alliance —— 0xBBBD62（函数 0xBBBB30）**
  - 字节：`mov eax,[0x20349D0] … push dword ptr [eax+0x20] … call 0xAFCED0`（0xBBBD76）。
  - 0xBBBB30 的**唯一**调用者是 0xA62441；它在函数 0xA623F0 的“成功”分支。0xA623F0 先以 **0x1DB3AA4 `'WorldCreateAllAllianceUnits'`** 调 0x1543E40 注册/查找（0xA62474）；同区另有 `WorldKillAllAllianceUnits` / `WorldKillAllTeamUnits` / `WorldKillAllGroupUnits` 等名字。推测是脚本/世界命令绑定（未实测）。
- **Group —— 0xAC0420（函数 0xAC0340，经 getter 0xB9FFD0）**
  - 0xAC0408 `mov ecx,[0x20349d0]`；0xAC0420 `call 0xB9FFD0`；getter 0xB9FFD0 的字节 `8B 41 24 C2 04 00` = `mov eax,[ecx+0x24]; ret 4`；**唯一** call site。
  - 0xAC0340 的 4 个调用者：0xB36BD6；0xBF6832（push 0x24）；0xBF6927（push 0x22）；0xC2C063（push 0x21）。0x21/0x22/0x24 很像实体类型枚举，未解。0xAC0AA5 调 0xAFCED0。
- **共同 helper 0xAFCED0**：全库多处共用的“descriptor→entity 创建”helper（MW 批次也看到它被 ghost/假目标/胜利点/战略 Team/Alliance 的读点调用）。Team 的调用在 0xA507CC，Alliance 在 0xBBBD76，Group 在 0xAC0AA5；`push 0` / `push 1` 的参数语义未解。

### 4.4 社区 / 旧资料检索

- `archive/research` 全目录 grep：`TUniteDescriptorConstantes`、`UniteDescriptorConstantes`、`TeamUnitDescriptor`、`AllianceUnitDescriptor`、`GroupUnitDescriptor`、`WargameGroup` → **0 命中**（WGRD-Mod-Toolkit-src、rd_mod-src、WGRD-Mod-Manager-src、WRG-Patcher-src 等全部）。
- 旧 `docs/modules/05-identity-logic.md` 无本类（它只覆盖 14 个 Identity/Logic 类）；bigmek 旧数据只有计数（count=1, sample_ids=[114243], prop_count=3, documented_props=0）。
- web_search（2026-12-22）多组查询（类名、三个字段名、Wargame Red Dragon NDF `TeamUnitDescriptor` / `UniteDescriptorConstantes` / `WargameTeamUnitDescriptor` / `WargameAllianceUnitDescriptor`、github）**没有**直接讲解本类的社区页面；只返回通用 NDF 编辑器资源与 modding 教程：
  - [TK3600 Wargame Red Dragon modding wiki cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（提到 `TModernWarfareSupplyDescriptor` 21 normal units / 22 planes、`TDeckRulesModifier`、`TUniteAuSolDescriptor` 等；无本类/无 Team/Alliance/Group 常量说明）
  - [moddingSuite](https://github.com/is-consulting/moddingSuite)、[3DM 教程](https://bbs.3dmgame.com/forum.php?mod=viewthread&tid=4922096)、[贴吧教程](https://tieba.baidu.com/p/5304514963)（只有通用 NDF 编辑流程）
- 结论：本档语义主要来自只读 NDF 全量 + EXE 静态；没有找到社区对 TUniteDescriptorConstantes 的权威说明。

## 5. 怎么用 / 怎么改（操作口径）

1. **定位**：表编辑器按类 `TUniteDescriptorConstantes`（class 277）或 id **114243**；对象页显示 3 个 ObjectReference。不要按名字找（无 EXPR、无短名，`m.find` 不命中）。`/unit` 的 T-34 页到不了；本类也不是单位模块。
2. **不要克隆 #114243 本身**：0 入边、无 EXPR、TSingleton 静态指针 0x20349D0；克隆件无消费者（推测但强，UC-T5）。要换模板就克隆目标，再改原对象的字段。
3. **换整套模板**：改 #114243 对应字段的 8 B OREF payload = `u32 new_id + u32 classId`；classId：Team/Alliance=**278**，Group=**82**。写前备份，一次一字段；NdfEditor.set_scalar 不支持 ObjectReference（会 TypeError），直接写 payload（0x1088541 / 0x1088555 / 0x1088569）并 rebuild，或自写 OREF setter；parse 回读 3/3。
4. **改模板内部**（更常见的需求）：
   - Team：#114244 的 Modules 8 槽（TeamAirport→#114247→#22、TeamCurrencyManager→#114248→#114258、TeamDeck #114249、TeamProduction #114250、TechnologieManager #114251、EventInfoManager #114252→#18436、TeamDescription #114253、LinkAlliance #114254）。改具体数值去叶子。
   - Alliance：#114245.Modules[0]→#114255（只有一个 ControllerName，无文本可改）。
   - Group：#114246.Modules[0]→#114256（GroupController）、[1]→#114257（StateEngineGroupController / GroupIdle）；改 `InitialStateId` 可试 GroupOrder/CompanyInit 等（见 TStateEngineModuleDescriptor 深档）。
5. **共享先克隆**：#114254 两处宿主（#114244、#114262）；#18436 两处（#114252、#115030）；#18446/#18448/#18450 在声音树内共享。原地改会波及别处；要隔离就 clone 后改引用。
6. **影响面**：全局单例，没有 per-unit / per-map 覆盖（推测）。改 #114244/#114245/#114246 会改经典 Wargame 的队伍/联盟/编组模板；先备份 `everything.ndfbin`，在隔离副本上做，按 §6 验证。
7. **顺手能改的可见叶子**：#22（团队机场补给：Fuel 80/s、Health 0.03/s、Ammo 35/s 等；常被旧档引用）、#18436 的 9 条 HUD 声音、#114258 piggybank（0 属性，CurrencyType 未写）、#114257 InitialStateId。#22 在经典链只被 #114247 引用，但它是 top=True、且 MW 链也用 #21 不是 #22（#22 属 TeamAirport 链）。改动前读各自深档。

## 6. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 改法 | 期望 / 判据 |
|---|---|---|
| **UC-T1** team-entry-clone-swap | clone #114244 得 X；删/改坏 X 的一个可观察槽（如 Modules[7] LinkAlliance 或 [6] TeamDescription）；#114243.TeamUnitDescriptor payload → (X,278)；原版对照。进经典 Wargame 遭遇战/剧本新建队伍（可试命令 `CreateTeamFromPython`）。 | 新队伍随 X 变化 → 字段被消费；完全同原版 → 该流程走 EXPR/未触发。 |
| **UC-T2** alliance-entry-clone-swap | clone #114245 得 Y；Y.Modules[0].ControllerName 改成不存在的名（或删槽）；AllianceUnitDescriptor → (Y,278)。尝试 `WorldCreateAllAllianceUnits` 或经典对局创建联盟。 | 联盟描述/报错变化 → 字段与入口被消费；无变化 → 入口未走到/按 EXPR 取原对象。 |
| **UC-T3** group-entry-clone-swap | clone #114246+#114256+#114257 得 G/Gm/Ge（新 DescriptorId）；删 G.Modules[1] 或 #114257.InitialStateId GroupIdle→GroupOrder；GroupUnitDescriptor → (G,82)。多公司编组后 Group Move/Attack/Stop/Merge/Regroup。 | 编组行为随克隆变化 → 字段被消费；不变 → 未走到/EXPR 优先。 |
| **UC-T4** field-vs-expr-authority | 只把 TeamUnitDescriptor 指向带可观察改动的 X（EXPR 仍指 #114244 原对象）。 | 随 X 变 → TSingleton 字段权威；不变 → EXPR 权威或另有入口。Alliance/Group 可重复。 |
| **UC-T5** clone-constant-no-effect | clone_object(#114243) 得 C，不改原对象；进经典对局并触发同操作。 | 预期与原版完全一致（C 0 入边、无 EXPR、TSingleton 仍指原对象）→ 证克隆常量无效。 |
| **UC-T6** wrong-classid-and-cross-type | A：TeamUnitDescriptor classId 278→82；B：TeamUnitDescriptor→(114246,82)；C：GroupUnitDescriptor→(114245,278)。启动/读档。 | 报错/崩溃 → classId 参与分派；静默则查是否没走该字段。破坏性，仅一次性副本。 |
| **UC-T7** noop-roundtrip | 不改字节，仅读取→写回→重新 parse；核对 375 类 / 126,019 对象、#114243 3 字段 / top / class 277 / 68 B / TOPO。 | 结构一致且能进经典对局 → 写回链路本身没问题。 |
| **UC-T8** shared-linkalliance | 只改 #114254.ControllerName（选库内合法值）或删 #114244.Modules[7]；对照 #114262.Modules[4] 与战略模式。 | 两边一起变 → 共享确认；只变一边 → 另有复制/缓存，需重查。 |

**不要**在没有备份的副本里改；不要同时改多个字段或共享子对象。

## 7. 历史层与全包分布

- `_ndfL_131544.orig` 的 everything.ndfbin：同当前 everything（#114243），class 277。
- VFS（`core/game_data.py`）：12,093 个 ndfbin 全解析 0 失败 → 仅 everything 的 #114243。
- 11 个历史层 all 一致（1 实例 / 3 字段 / 顺序与目标类一致）；对象 id 随层迁移：

| 层 | 常量对象 | Team | Alliance | Group |
|---|---:|---:|---:|---:|
| 48574 / 49125 / 49964 | 103653 | 103654 | 103655 | 103656 |
| 58710 | 108725 | 108726 | 108727 | 108728 |
| 59095 | 108926 | 108927 | 108928 | 108929 |
| 59638 / 68335 / 72352 / 116084 | 108928 | 108929 | 108930 | 108931 |
| 130278 / 131544 | 114243 | 114244 | 114245 | 114246 |

- 没有发现第二个实例；`TUniteDescriptorConstantes` 不在其它 ndfbin 文件里出现（全 VFS 扫描）。没有源 `.ndf` 可查（VFS 只有编译产物 ndfbin）。

## 8. 坑（务必先读）

1. **不是模块**：只有 3 个 ObjectReference，没有 ControllerName / Modules / DescriptorId / WorldIndex / _ShortDatabaseName。挂不进任何单位 Modules，不在 TModuleSelector 链上，T-34 引用树不可达。
2. **0 入边 + 无 EXPR ≠ 死数据**：TSingleton RTTI、类注册、工厂、实例指针 0x20349D0、3 个读点都在。不要删 #114243 / 三个模板。
3. **克隆 #114243 本身无效**（强推断）：引擎读 TSingleton 静态指针，不读 NDF 入边；克隆件 0 入边、无 EXPR。
4. **全局单例**：改一处影响所有经典 Wargame 对局/剧本（推测）；先备份、隔离、一次一字段。
5. **classId 必须匹配**：Team/Alliance=278（TModularUnitDescriptor），Group=82（TUniteDescriptor）。只改 id 不改 classId、或填 TUniteAuSolDescriptor 的 id 会被按错类型解释（未测）。
6. **Group 不是 TModularUnitDescriptor**：它是完整 TUniteDescriptor（WorldIndex=1、DescriptorId [0,0,0,18]、ClassNameForDebug='WargameGroup'）。三个目标里只有它有 ClassNameForDebug；不要给 #114244/#114245 补该字段，也不要按 TUniteDescriptor 的 `Descriptor_` 前缀命名。
7. **三个目标都有与 `_ShortDatabaseName` 逐字相同的 EXPR 名；#114243 没有**。引擎以 TSingleton 字段还是 EXPR 名找模板（或两者）未证——只改字段、不改 EXPR 可能仍解析到原对象。
8. **共享不能原地改**：#114254（战略 Team）、#18436（TWorldInterface #115030）、#18446/#18448/#18450（声音树内）。
9. **WorldIndex 不要乱动**：Team=2、Alliance=3、Group=1；要与 world.ndfbin 对应 WorldIndex 的控制器集合配套（见 TModularUnitDescriptor / TGroupModuleDescriptor 档）。
10. **DEEP_ERRATA E-001/E-004 不适用本类**：3 个字段是真正的 `0xBBBBBBBB` ObjectReference；闭包里也没有 0xAAAAAAAA。
11. **命令名是静态线索而非已证入口**：`CreateTeamFromPython` 是命令表条目；`WorldCreateAllAllianceUnits` 是字符串注册名；`CreateTeamFromSave` 的 handler 不读 Team 字段。普通遭遇战/战役是否走这些读点未测。
12. **别只改叶子而期望常量字段变化**：字段只指向整个模板对象；数值在叶子（#22、#18436 的 9 条 HUD 声音、#114257 InitialStateId 等）。
13. **17 个 top / 20 个非 top 在闭包里**：不要拿 top 当“有名字”的充分条件；#114243 自己 top 但无 EXPR，`m.find` 不命中。
14. **没有第二个实例，也不要把别的常量混进来**：TModernWarfareUniteDescriptorConstantes #114259 的 6 字段（ghost/FakeTarget/VictoryPoint/战略 Team/Alliance）≠ 本类的 3 字段；TUniteDescriptorBarycentre 也无关。
15. **偏移数字属于本版本**：0x1088531、payload 0x1088541/0x1088555/0x1088569、TOPO 索引 11,396、EXE 地址都以本 everything / WarGame3.exe.orig 为准；换版本/重打包要重算。
16. **运行时全部未实测**：本档 8 条 tests 全 not_run；真实玩法里哪个读点被触发、改字段是否生效需 lead 统一测试通道确认。

## 9. 未解问题（open_questions）

1. **入口优先级**：三个目标既有 TSingleton 字段（静态读点已证）又有 EXPR 名；引擎按字段读，还是也按 EXPR 查找（或两者并存）？只改字段/只改 EXPR 各自够不够？需要动态断点或改字段+改 EXPR 的对照实验。
2. **命令/触发来源**：`CreateTeamFromPython` / `WorldCreateAllAllianceUnits` 由谁触发（普通经典遭遇战/战役/联机/编辑器/剧本脚本）？0xA504F0 只有命令表一个引用；0xBBBB30 只有 0xA62441 一个调用者。Group 的 0xAC0340 有 4 个调用者（0xB36BD6、0xBF6832、0xBF6927、0xC2C063），三个传次参 0x24/0x22/0x21，这些整数是什么类型枚举？各调用者对应哪条流程（存档/截图/UI/网络）？
3. **运行时角色与形制差异**：为什么 Team/Alliance 是 TModularUnitDescriptor（WorldIndex 2/3）而 Group 是完整 TUniteDescriptor（WorldIndex 1，含 StateEngineGroup/GroupIdle）？WargameGroup 是不是对局内多公司/多单位编组的实体模板（与 TGroupModuleDescriptor 深档同一猜测）？创建/寿命/销毁路径？
4. **helper 与枚举**：0xAFCED0 的 `push 1 / push 0` 参数是什么？它对 TUniteDescriptor 与 TModularUnitDescriptor 分别做什么？Group 调用者的 0x21/0x22/0x24 是什么？
5. **0xAC0340 的完整语义**：取 Group 模板后，构造对象并比较 `dword [eax]==0x47` 与 `[eax+4]==0xb` 等，为何到 0xAC0AA5 才调 0xAFCED0；其真实用途未解码。
6. **TSingleton 装载时机**：NDF 的 #114243 如何被装进 0x20349D0？若删/复制 #114243 会怎样？classinfo 0x204B198 / vtable 0x19B7CF4/0x19B7D20 是否还有反射/脚本消费者？本轮只扫字段读点与 8 处实例指针立即数引用。
7. **克隆接受度**：新 16 B DescriptorId / 新 _ShortDatabaseName / WorldIndex 是否被校验？#114244/#114245（无 ClassNameForDebug）克隆时最小必填集？改 #114246 的泛型 TUniteDescriptor 时是否必须保留 StateEngineGroup？
8. **历史/命名**：为什么 #114244/#114245 有 EXPR 而 #114243 没有？为什么 Group 的短名是 `WargameModularUnitGroupDescriptor` 且 debug 名 `WargameGroup`（无 Descriptor_ 前缀）？是历史遗留还是另有用途？
9. **运行时效果全部未实测**（tests 全 not_run）：三个字段在真实经典 Wargame 对局中各自对队伍/联盟/编队的影响仍待 lead 的统一测试通道确认。

## 10. 来源

- `docs/modules/DEEP_PLAN.md` §2、§3；`docs/NDF_DATA_GRAMMAR.md`；`docs/UNIT_SCHEMA.md` L572（1 实例 / 3 属性）；`docs/UNIT_AUTHORING_GUIDE.md`。
- [schema_reference.json](../../../data/reports/schema_reference.json) → `TUniteDescriptorConstantes`（objects=1，3 props，used=1/total=1/fill=1.0）。
- [class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) → `TUniteDescriptorConstantes`（objects=1，property_count=3）。
- `data/reports/ndf_dictionary.json` → `TUniteDescriptorConstantes`（3 属性 auto-full 直译）。
- `archive/shelved/bigmek_data/schema/component_audit.json` → count=1，sample_ids=[114243]，prop_count=3，documented_props=0。
- `data/ndf/everything.ndfbin`（SHA-256 见页首）；`data/orig/WarGame3.exe.orig`（SHA-256 见页首）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L7878–7879（本类 + TSingleton）。
- `archive/shelved/reverse_engineering/re_xrefs.pkl`（调用关系辅助）；直接立即数扫描 `.text`（0x20349D0 / 0x19B7D24 / 属性名串）。
- 相关深档：[TModernWarfareUniteDescriptorConstantes.json](../../../data/modules/deep/TModernWarfareUniteDescriptorConstantes.json) / `.md`；[TModularUnitDescriptor.json](../../../data/modules/deep/TModularUnitDescriptor.json) / `.md`；[TGroupModuleDescriptor.json](../../../data/modules/deep/TGroupModuleDescriptor.json) / `.md`；[TAllianceDescriptionModuleDescriptor.json](../../../data/modules/deep/TAllianceDescriptionModuleDescriptor.json) / `.md`；[TTeamDeckModuleDescriptor.json](../../../data/modules/deep/TTeamDeckModuleDescriptor.json) / `.md`；[TTeamCurrencyManagerModuleDescriptor.json](../../../data/modules/deep/TTeamCurrencyManagerModuleDescriptor.json) / `.md`；[TModernWarfareTechnologieManagerDescriptor.json](../../../data/modules/deep/TModernWarfareTechnologieManagerDescriptor.json) / `.md`；[TModernWarfareTeamAirportModuleDescriptor.json](../../../data/modules/deep/TModernWarfareTeamAirportModuleDescriptor.json) / `.md`；[TLinkAllianceModuleDescriptor.json](../../../data/modules/deep/TLinkAllianceModuleDescriptor.json) / `.md`；[TUniteDescriptor.json](../../../data/modules/deep/TUniteDescriptor.json) / `.md`；[TSoundManager.json](../../../data/modules/deep/TSoundManager.json) / `.md`；[TStateEngineModuleDescriptor.json](../../../data/modules/deep/TStateEngineModuleDescriptor.json) / `.md`。
- 旧 `docs/modules/05-identity-logic.md` 未收录本类（grep 0 命中）；`archive/research` 全目录 grep 0 命中。
- web_search（2026-12-22）：`TUniteDescriptorConstantes`、`WargameTeamUnitDescriptor`、`WargameAllianceUnitDescriptor`、`Wargame Red Dragon NDF TeamUnitDescriptor modding`、`UniteDescriptorConstantes Eugen`、github → 无直接社区文档；只找到 [TK3600 cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets) 与 [moddingSuite](https://github.com/is-consulting/moddingSuite) 等通用资源（见 §4.4）。
