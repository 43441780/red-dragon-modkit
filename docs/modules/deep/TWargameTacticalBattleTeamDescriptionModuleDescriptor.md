# TWargameTacticalBattleTeamDescriptionModuleDescriptor — 经典 Wargame 队伍的 TeamDescription 控制器模块

> **状态**：`needs_test` · **置信度**：`推测`（结构／计数／引用／world 注册／历史层 = 确定；运行期语义 = 推测）
> **档案**：[TWargameTacticalBattleTeamDescriptionModuleDescriptor.json](../../../data/modules/deep/TWargameTacticalBattleTeamDescriptionModuleDescriptor.json) · 2026-12-22 · `deep-tacticalteamdesc`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；VFS 全量 12,093 个 `.ndfbin` 解析 + 19,170 个非 ndfbin 文件只读扫描；解析 `world.ndfbin` 注册表；11 个历史 `NDF_Win.dat` 层复核；自写 EXPR 树解析；`data/orig/WarGame3.exe.orig` 只读字符串 / RTTI / 少量反汇编。**本轮不启动游戏，`tests` 全部 `not_run`。**

## 0. 一句话

**名字叫“队伍描述”，对象里却没有任何描述文字。** 这是经典 Wargame（战术战斗）队伍模板 `TModularUnitDescriptor #114244`（`WargameTeamUnitDescriptor`，WorldIndex=2）的 `Modules[6]{TeamDescription}` 直挂的唯一模块：全类只声明 `ControllerName='TeamDescriptionController'`。它在 `world.ndfbin` 的 controller 表里有名（WorldIndex=2 的世界 `#63` 与 WorldIndex=4 的世界 `#131` 都登记），RTTI 里对应 `TWargameTacticalBattleTeamDescriptionModule` / `…IATo3D` / `…ModuleData`；队伍名称／描述／旗帜等若有，不在这个 NDF 对象里。

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **1**：`#114253`（class_id 285，top=False，OBJE offset `0x1088855` = 17,336,405） |
| 类计数排名 | 232 / 375（与另外 143 个单实例类并列；全库 144 个单实例类） |
| 声明属性 | **1**：`ControllerName`（prop 1606，TableString，1/1） |
| 填充 | 1/1（100%）；未知 prop 0 |
| ControllerName | 索引 **29595** → `TeamDescriptionController` |
| 入边 | **1**：#114244.Modules[6]{TeamDescription} → #114253 |
| 出边 | 0 条 ObjectReference；闭包 = 自身（1 对象／1 类） |
| 共享 | **无对象共享**（1 对象、1 入边）；仅 controller 字符串、槽名与 #114272/#114262 复用 |
| T-34-85M #19914 可达 | **0** |
| world 注册 | `TControllerNamesManager #0.TeamDescriptionControllerName`、`TModuleNamesManager #2.TeamDescriptionModuleName`、`TGameWorldDescriptor #63.Controllers[9]→#73`、`#131.Controllers[0]→#132` |
| 历史层 | 11/11 一致（class_idx 285、1 实例、ControllerName 同值） |
| VFS | 12,093 个 `.ndfbin` 中只有 `everything.ndfbin` 声明本类 |
| EXPR 导出名 | 无（宿主 #114244 的导出名是 `$/GFX/Everything/WargameTeamUnitDescriptor`） |

## 1. 它做什么 / 它在哪

`TWargameTacticalBattleTeamDescriptionModuleDescriptor` 是 `TModuleDescriptor` 家族里的 **controller-only 模块描述符**：NDF 对象没有 DescriptorId／短名，只有类身份 + 唯一一个 `ControllerName`，没有任何数字、文本、引用或子模块参数。

它位于 **经典 Wargame 队伍**这条链上（不是普通可部署单位，也不是 Army General 战略队伍、不是联盟）：

```text
TUniteDescriptorConstantes #114243 (唯一实例, top-level, 0 条 NDF 入边, 无 EXPR)
├─ TeamUnitDescriptor    → TModularUnitDescriptor #114244  "WargameTeamUnitDescriptor"  WorldIndex=2, 8 个模块
│                          EXPR $/GFX/Everything/WargameTeamUnitDescriptor
│   ├─ Modules[0] TeamAirportModule        → TModernWarfareTeamAirportModuleDescriptor #114247  "TeamAirportController"
│   ├─ Modules[1] TeamCurrencyManagerModule → TTeamCurrencyManagerModuleDescriptor #114248  "TeamCurrencyManagerController"
│   ├─ Modules[2] TeamDeckModule           → TTeamDeckModuleDescriptor #114249  "TeamDeckController"
│   ├─ Modules[3] TeamProductionModule     → TWargameTeamProductionModuleDescriptor #114250  "TeamProductionController"
│   ├─ Modules[4] ModernWarfareTechnologieManager → TModernWarfareTechnologieManagerDescriptor #114251  "ModernWarfareTechnologieManagerController"
│   ├─ Modules[5] EventInfoManager         → TWargameEventInfoManagerDescriptor #114252  "EventInfoManagerController"
│   ├─ Modules[6] TeamDescription          → TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253  ← 本类
│   │                                        └─ ControllerName = "TeamDescriptionController"（STRING 29595）
│   │                                           └─ 0 条 ObjectReference 出边；闭包 = 自身
│   └─ Modules[7] LinkAlliance             → TLinkAllianceModuleDescriptor #114254  "LinkAllianceController"（与 #114262 共享）
├─ AllianceUnitDescriptor → TModularUnitDescriptor #114245  "WargameAllianceUnitDescriptor"  WorldIndex=3
│     └─ Modules[0] AllianceDescription → TAllianceDescriptionModuleDescriptor #114255  "AllianceDescriptionController"
└─ GroupUnitDescriptor    → TUniteDescriptor #114246（ClassNameForDebug='WargameGroup'；GroupModule → TGroupModuleDescriptor #114256）

对照（不是本类）：
TModernWarfareUniteDescriptorConstantes #114259
└─ ModernWarfareStrategicTeamDescriptor → TModularUnitDescriptor #114262  "WargameStrategicTeamUnitDescriptor"  WorldIndex=4
      └─ Modules[2] TeamDescription → TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272
                                      └─ ControllerName = "TeamDescriptionController"（同一字符串 29595），不同类
```

- 宿主 `#114244`：`_ShortDatabaseName='WargameTeamUnitDescriptor'`、`WorldIndex=2`、`DescriptorId` 16 B = `00000000000000000000000032000000`（4×LE u32 `[0,0,0,50]`），4 个属性全填，top-level，EXPR 名 `$/GFX/Everything/WargameTeamUnitDescriptor`。`TModularUnitDescriptor` 深档把它定位为**经典 Wargame 的 Team 层**。
- 上游 `#114243` 是 **`TUniteDescriptorConstantes` 唯一实例**，top-level、0 条 NDF 入边、无 EXPR（引擎按类读常量单例，不是孤儿）；3 个字段 `TeamUnitDescriptor→#114244`、`AllianceUnitDescriptor→#114245`、`GroupUnitDescriptor→#114246`（`TUniteDescriptor`）。
- 从 `#114244` 出发的闭包 = **31 对象 / 15 类**（`#114244`、8 个模块、`#114258` piggy bank、`#22` supply、`#18436–#18455` sound 链；见 §2.3）。从 `#114243` 出发 = **37 对象 / 20 类**。
- 全库仅 1 个实例，被 1 条 ObjectReference 引用；没有 selector 包它，也没有任何子对象。

### 1.1 world.ndfbin 的控制器/模块注册（不在 everything 图里）

`everything.ndfbin` 的 375 类里没有 `TControllerNamesManager`、`TModuleNamesManager`、`TGameWorldDescriptor`、`TEugGameModuleInstanceWorldControllerDescriptor`。它们在 VFS 的 **`pc/ndf/patchable/gameplay/world.ndfbin`**（4,728 B；SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`；5 类 / 137 对象 / 242 属性 / 234 STRG / 12 TRAN / 13 top）：

| world 对象 | 字段 / 值 |
|---|---|
| `TControllerNamesManager #0`（top） | `TeamDescriptionControllerName`（prop 48）→ STRG[48] = `TeamDescriptionController` |
| `TModuleNamesManager #2`（top） | `TeamDescriptionModuleName`（prop 170）→ STRG[168] = `TeamDescription` |
| `TGameWorldDescriptor #63`（WorldIndex=2） | `Controllers` 长 12；`Controllers[9]` → `#73`；`#73.Name` = STRG[48]（本 controller）；`#73.NeedIndexedModules=True`、`#73.NeedUnitIds=True` |
| `TGameWorldDescriptor #131`（WorldIndex=4） | `Controllers` 长 5；`Controllers[0]` → `#132`；`#132.Name` = STRG[48]；`#132.NeedIndexedModules=True`、`#132.NeedUnitIds=True` |
| `TGameWorldDescriptor #76`（WorldIndex=3） | `Controllers` 长 1，只有 `AllianceDescriptionController #77`；**没有** TeamDescriptionController |

- **WorldIndex=2 的 #63（经典队伍世界）** 12 个 controller 顺序：`TeamAirportController`、`TeamCurrencyManagerController`、`TechnogieController`、`LockableContentTeamController`、`TeamDeckController`、`TeamProductionController`、`ModernWarfareTechnologieManagerController`、`EventInfoManagerController`、`TeamUnitEffectController`、**`TeamDescriptionController`（index 9）**、`TechnoRegistrarController`、`LinkAllianceController`。它包含 `#114244` 全部 8 个 controller，另多 4 个（Technogie、LockableContentTeam、TeamUnitEffect、TechnoRegistrar）。
- **WorldIndex=4 的 #131（战略队伍世界）** 5 个 controller：`TeamDescriptionController`、`ModernWarfareStrategicTeamInviteModeController`、`TeamStrategicActionController`、`StrategicTeamCurrencyManagerController`、`LinkAllianceController` —— 与 `#114262` 的 5 个 controller 集合相同、顺序不同。
- **WorldIndex=3 的 #76（联盟世界）** 只有 `AllianceDescriptionController`，与 `#114245`/`#114263` 一致。
- 这是名字级登记，不是指向 `#114253` 的 ObjectReference 入边；`#114253` 的全库唯一 ObjectReference 入边仍是 `#114244.Modules[6]`。三个世界的 controller 表能按 WorldIndex 与对应宿主精确对表，支持"WorldIndex→TGameWorldDescriptor→controller 白名单"的读法，但实际运行时分派机制未用调试器证实。
- 同 world 文件里的 `TEugGameModuleInstanceWorldControllerDescriptor` 共 124 个（每只 `Name`（TableString）+ `NeedIndexedModules`（Bool）+ `NeedUnitIds`（Bool）；后两个 Bool 有些缺失）。

### 1.2 历史层（11 个 NDF_Win.dat → everything.ndfbin）

| 层 | class_idx | 实例 id | 宿主 id | prop_id | ControllerName 字符串索引 |
|---|---:|---:|---:|---:|---:|
| 48574 / 49125 / 49964 | 285 | `#103663` | `#103654` | 1604 | 26913 |
| 58710 | 285 | `#108735` | `#108726` | 1606 | 28183 |
| 59095 | 285 | `#108936` | `#108927` | 1606 | 28250 |
| 59638 / 68335 / 72352 / 116084 | 285 | `#108938` | `#108929` | 1606 | 28250 |
| 130278 / 131544 | 285 | **`#114253`** | **`#114244`** | **1606** | **29595** |

- 方法：`edat.EdatContainer(archive/builds/pre-restore/Data/WarGame/PC/<层>/NDF_Win.dat)` → `everything.ndfbin` / `world.ndfbin` → `ndf.Ndf`，只读。
- 11 层的 `everything.ndfbin` 全都有本类：class_idx 全 **285**、恰好 **1 实例**、top=False、`ControllerName='TeamDescriptionController'`、唯一入边是 host 的 `Modules[6]{TeamDescription}`；host 全是 `TModularUnitDescriptor`（WorldIndex=2、`_ShortDatabaseName='WargameTeamUnitDescriptor'`、DescriptorId `...32000000`）。**实例/宿主 id、prop_id、STRG 索引随构建变**，不要写死。
- 11 层的 `world.ndfbin` 全含 `TeamDescriptionController`（STRG[48]），且 WorldIndex=2 与 WorldIndex=4 的 `TGameWorldDescriptor` 各含它 1 次。
- 旁证：`archive/builds/pre-restore/everything_live.ndfbin`（1,578,005 B；SHA-256 `e426b381…405d61`）同样 375 类 / 126,019 对象 / 1,996 属性，class 285 单实例 `#114253`、`#114244.Modules[6]→#114253`、STRG 29595 同值。

### 1.3 EXE RTTI / 命名：它能说明什么、不能说明什么

`data/orig/WarGame3.exe.orig`（30,103,040 B）只读 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）给出的 TeamDescription 族：

- **本类**：`TWargameTacticalBattleTeamDescriptionModuleDescriptor`（L8291）；运行期 `TWargameTacticalBattleTeamDescriptionModule`（L8293）、`TWargameTacticalBattleTeamDescriptionIATo3D`（L13993）、**`TWargameTacticalBattleTeamDescriptionModuleData`**（L13995）。
- **战术战变体（仅 EXE，NDF 无）**：`TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor`（L8292）、`…Module`（L8294）、`…IATo3D`（L13994）、`…ModuleData`（L13996）。
- **通用父辈／基名**：`TDynamicCampaignTeamDescriptionModuleDescriptor`（L6919）、`TTeamDescriptionModuleDescriptor`（L6920）、`TDynamicCampaignTeamDescriptionModule`（L6921）、`TTeamDescriptionModule`（L6922）、`TDynamicCampaignTeamDescriptionIATo3D`（L6923）、`TTeamDescriptionIATo3D`（L6924）；Logic 侧 `TCommonGameplayTeamDescriptionLogic`（L13865）、`TDynamicCampaignTeamDescriptionLogic`（L13866）。
- **战略动态战役变体**：`TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor`（L8686）、`…Module`（L8687）、`…IATo3D`（L14060）、`…Logic`（L14061）。NDF 有它的对象 `#114272`。
- **名字管理器**：`TControllerNamesManager`（L6820–6821）、`TModuleNamesManager`（L7311–7312）；EXE 字段 `TeamDescriptionControllerName`（0x15a54e0）、`TeamDescriptionModuleName`（0x15ac500）带 `Name` 后缀，NDF／world 的值是去后缀的 `TeamDescriptionController` 与槽名 `TeamDescription`。

由类名（`Wargame` + `TacticalBattle` + `TeamDescription`）、宿主 WorldIndex=2 的经典 Team 世界、world 注册、以及 RTTI 族，**推断**它承担经典 Wargame／战术战斗队伍层的"队伍描述"功能（运行时模块按 controller 实例化，可能有 ModuleData）。`TacticalBattle` 是"战术战斗"层，对应类名 `WargameTacticalGameRules*` 的同一命名域。**但本类没有 Description 文本、名字、旗帜、颜色、localisation token 或图标字段；具体展示什么、何时／在哪实例化，数据没有直接证据，未实测**（见 §10）。

> 注意 `TWargameTacticalBattleTeamDescriptionModuleData` 的存在：本类与 `TTeamStrategicActionModuleDescriptor` 等没有 ModuleData 的模块不同，运行期确实有一个数据类（可能承载模块实例化后的状态/内容）；它的成员、归属、是否读本地化文本，均未知。

### 1.4 VFS 唯一性与 EXPR

- 2026-12-22 用 `core/game_data.GameData` + `ndf.Ndf` 只读解析 **12,093 个 `.ndfbin`**（全部成功）：**只有 `pc/ndf/patchable/gfx/everything.ndfbin` 声明本类**（1 对象 `#114253`）；其 SHA-256 与 `data/ndf/everything.ndfbin` 相同（`6b829a65…9dc2c8`）。类名含 `TeamDescription` 的 ndfbin 类表全 VFS 只有这个文件的 2 个类（本类 + `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor`）；字符串含 `TeamDescription` 的 ndfbin 只有 everything 与 world。
- 19,170 个非 ndfbin 文件（含 4,230 个 `.dic`；读出约 10.7 GB）只读扫描 `TeamDescription` / `TacticalBattleTeam` → **0 命中**（所以没有本轮能定位到的本地化文本）。
- EXPR 树自写解析（`n.section('EXPR')`：u32 token / oid / child_count + child_count×u32 相对偏移；15,874 路径、15,874 oid、无碰撞）：`#114244 → $/GFX/Everything/WargameTeamUnitDescriptor`；`#114253` **无导出**；`#114243` 无导出；`#114272` 无导出。
- 只读反汇编（capstone 5.0.7）：类名串 VA 0x19bdc94（文件偏移 0x15bd094；VA = 文件偏移 + 0x400c00）在文件偏移 0x818f74 被唯一代码指针引用；函数 VA 0xc19b10 是它的惰性注册函数（全局指针 `[0x204cbf8]`），先确保 `[0x204ded4]` 指向的 `TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor` 完成注册（call 0xcbcad0），再分配 0xac 字节、用 `call 0x54f140` 注册（参数含 0x18、类名 VA 0x19bdc94、工厂 VA 0xc1c910、[0x204ded4]），结果写回 `[0x204cbf8]`。工厂 VA 0xc1c910 分配 0x18 B 的对象、调 0xcb9170、写 vtable `0x19bda8c`。这说明它是真实编译进 EXE 的描述符类型（不是纯字符串），但**不能证明任意新 controller 都会被接受，也不能证明本对象的运行期行为**。

## 2. 唯一实例与接线

### 2.1 对象本身

| 项 | 值 |
|---|---|
| 对象 id / 类 / class_id | `#114253` / `TWargameTacticalBattleTeamDescriptionModuleDescriptor` / **285** |
| top-level | **False**（不在 TOPO；嵌在 `#114244.Modules` 里） |
| OBJE offset | `0x1088855` = 17,336,405 |
| 记录长度 | 20 B |
| 声明属性（全部） | **1 个**：`ControllerName`（prop **1606**） |
| 物理值 | TableString（类型 0x07，4 B），值偏移 17,336,417：索引 **29595** → `TeamDescriptionController` |
| 填充 | 1/1（100%）；未知 prop 0 |
| ObjectReference 出边 | 0 条；BFS 闭包 = `{#114253}`（1 对象／1 类） |
| EXPR | 无 |
| 入边 | 1 条，仅来自 `#114244.Modules[6]` 的 map 键 `TeamDescription`（字符串索引 29580） |
| world 注册 | `#63.Controllers[9]` → `#73`；`#131.Controllers[0]` → `#132`（都是 `Name='TeamDescriptionController'`） |

原始对象记录（20 B）：

```text
#114253  TWargameTacticalBattleTeamDescriptionModuleDescriptor  class_id=285  top=False  OBJE offset 0x1088855
  1d 01 00 00  46 06 00 00  07 00 00 00  9b 73 00 00  ab ab ab ab
  class=285    prop 1606     TableString  STRG[29595]     END_MARK
  ControllerName = "TeamDescriptionController"
```

典型样本就是它自己，全库没有第二个实例。

### 2.2 宿主与上游（8 个直挂模块）

| 层级 | 对象 | 关键字段 |
|---|---|---|
| 顶层常量 | `TUniteDescriptorConstantes #114243` | 全库唯一实例；top-level；**0 条 NDF 入边**；无 EXPR；3 字段全填 |
| 经典队伍宿主 | `TModularUnitDescriptor #114244` | top-level；`_ShortDatabaseName='WargameTeamUnitDescriptor'`（idx 29582）；`DescriptorId` 16 B `00000000000000000000000032000000`（u32 `[0,0,0,50]`）；`WorldIndex=2`；`Modules` 长度 **8**；EXPR `$/GFX/Everything/WargameTeamUnitDescriptor` |
| 槽 | `Modules[6]` | 单键 map：`{'TeamDescription'（字符串 29580）→ ObjectReference(114253, 285)}` |
| 本模块 | `TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253` | `ControllerName='TeamDescriptionController'`（字符串 29595） |

同宿主 8 槽（避免只盯着 TeamDescription）：

| 索引 | 槽（字符串 index） | 对象／类（class_id） | ControllerName |
|---:|---|---|---|
| 0 | `TeamAirportModule` (29574) | `TModernWarfareTeamAirportModuleDescriptor #114247` (279)；`SupplyDescriptor→TModernWarfareSupplyDescriptor #22` | `TeamAirportController` |
| 1 | `TeamCurrencyManagerModule` (29575) | `TTeamCurrencyManagerModuleDescriptor #114248` (280)；`PiggyBanks=[#114258]` | `TeamCurrencyManagerController` |
| 2 | `TeamDeckModule` (29576) | `TTeamDeckModuleDescriptor #114249` (281) | `TeamDeckController` |
| 3 | `TeamProductionModule` (29577) | `TWargameTeamProductionModuleDescriptor #114250` (282) | `TeamProductionController` |
| 4 | `ModernWarfareTechnologieManager` (29578) | `TModernWarfareTechnologieManagerDescriptor #114251` (283) | `ModernWarfareTechnologieManagerController` |
| 5 | `EventInfoManager` (29579) | `TWargameEventInfoManagerDescriptor #114252` (284)；`HudSoundManager→TSoundManager #18436`；`SoundAcknowUnitPriority=1`、`SoundAcknowUnitDuration=5` | `EventInfoManagerController` |
| **6** | **`TeamDescription` (29580)** | **本类 `#114253` (285)** | **`TeamDescriptionController` (29595)** |
| 7 | `LinkAlliance` (29581) | `TLinkAllianceModuleDescriptor #114254` (286)；**与 `#114262.Modules[4]` 共享** | `LinkAllianceController` (29596) |

- 宿主 `Modules` 物理类型是 `T_LIST (17)`，每个元素是恰含 1 对的 `T_MAP (34)`（TableString → ObjectReference）；口语称 MapList。本类入边值就是模块对象引用本身，**不是 `TModuleSelector`**（全库 0 条 selector 指向本类；本类也不是 selector 的 Default/Filter）。
- `#114244` 的 4 个属性（按序列化顺序）：`DescriptorId`(1591，物理 0x1a 16 B)、`Modules`(1592)、`WorldIndex`(1593)、`_ShortDatabaseName`(1594)；4/4 填充。详见 [TModularUnitDescriptor.md](TModularUnitDescriptor.md) 与同名 JSON（batch26）。
- `#114244` 只有 1 条入边（`#114243.TeamUnitDescriptor`）；`#114243` 是顶层常量单例，0 条 NDF 入边、无 EXPR，按类读（不是孤儿）。`#114243` 的另两个字段指向 `#114245`（经典联盟）与 `#114246`（`TUniteDescriptor`，WorldIndex=1）。
- 同宿主 `#114244` 的 8 个模块中，只有 `#114254`（LinkAlliance）被 2 个宿主共享（也有 `#114262.Modules[4]`）；本类不共享。

### 2.3 闭包与 T-34

- 从 `#114253` BFS：1 对象／1 类（自身）。从 `#114244` BFS：**31 对象／15 类** = `#114244`；8 个模块 `#114247–#114254`；`#114258`（`TPiggyBankDescriptor`）；`#22`（`TModernWarfareSupplyDescriptor`）；`#18436–#18455`（`TSoundManager`、`THudSoundDescriptor`×8、`TSoundDescriptor`×5、`TSoundStream`×5）。从 `#114243` BFS：**37 对象／20 类**。
- **T-34-85M `#19914` 不可达（0 条路径）**：它的 BFS 闭包 = 295 对象／107 类，与本类闭包（1 对象）交集 0，与宿主 `#114244` 闭包（31 对象／15 类）交集也 0。T-34 的 `Modules` 没有 `TeamDescription` 槽，也没有 `TModularUnitDescriptor` 祖先。不要把本类挂进 `TUniteAuSolDescriptor`／`TUniteDescriptor`。

## 3. 全部声明属性（1 个）

### 3.1 `ControllerName`（prop 1606，TableString，1/1）

- **含义**：模块控制器名／**分派键**。引擎按这个名字找到运行时的 TeamDescription 模块实现；它决定 `TeamDescription` 槽由哪个 controller 的实现创建。**不是显示文本，也不是槽名**（槽名在父级 `Modules` map 的键，值为 `TeamDescription`）。
- **全库值分布**：仅 1 个实例、1 个值：TableString 索引 **29595** → **`TeamDescriptionController`**。
- **同串复用**：同一字符串（29595）还被 Army General 战略队伍模块 `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272` 的 `ControllerName` 使用（全部 TableString 字段中共出现 2 次）；本类 1 次。两对象不共享，只是字符串表复用。
- **world 中的对应**：`TControllerNamesManager #0.TeamDescriptionControllerName`（字段 48）= 同值；`TModuleNamesManager #2.TeamDescriptionModuleName`（字段 170）= `TeamDescription`；`TGameWorldDescriptor #63.Controllers[9]→#73.Name` = 同值（WorldIndex=2），`#131.Controllers[0]→#132.Name` = 同值（WorldIndex=4）。
- **不是对象引用**：ControllerName 是内联 4 B 索引，不产生引用边；对象没有子模块／出边。
- **不是 import**：物理类型 0x07 TableString，值偏移 17,336,417 的原始 4 B 是 `9b 73 00 00` = 29595，直接查 STRG；**不是** `0x09 + 0xAAAAAAAA` 的 IMPR import（见 DEEP_ERRATA E-001）。`n.trans[29595]` 越界（TRAN 只有 16,219 项）。
- **没有别的字段**：schema_reference、class_schema_all、真实对象三者一致——本类**没有** `Description`、`Name`、`Flag`、`FlagTexture`、`Icon`、`LocalisationToken`，也没有 `_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug`。

**编辑注意：**

1. 编辑器显示／写入的应是字符串 `TeamDescriptionController`，**不要写 `29595`**（`schema_reference.json` 的 `samples: ["29595"]` 是字符串表索引，不是值）。字符串索引是文件内表示，跨版本／重建会变（历史层 26913→28183→28250→29595）。
2. **不要照抄 EXE 反射字段名**：EXE 里是 `TeamDescriptionControllerName`（0x15a54e0）／`TeamDescriptionModuleName`（0x15ac500）；NDF 实际值不带 `Name` 后缀，也不带 `Module` 后缀；不要写成运行期类名 `TWargameTacticalBattleTeamDescriptionModule`。
3. 没有第二个原版值可换；改 `ControllerName` 前先克隆，按 §9 的 WTTD-T2 验证。未知 controller 的容错（忽略／报错／崩溃）未测。world #63 的 controller 表也未必等于白名单；如需换名，先看 `world.ndfbin` 的登记与 WTTD-T6。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（恰好 1 条）

| 来源对象 | 来源类 | 字段 / 槽 | → 目标 |
|---|---|---|---:|
| `#114244` | `TModularUnitDescriptor` | `Modules[6]`，键 `TeamDescription`（字符串 29580）→ `ObjectReference(114253, 285)` | `#114253` |

- 2026-12-22 对全部 126,019 个对象的属性（含 List/Map/MapList 递归，共 385,763 条 ObjectReference）扫描：**指向 `#114253` 的 ObjectReference 仅此 1 条**。0 条来自 `TModuleSelector.Default`／`TModuleSelectorFilter.Descriptor` 或其他类。
- 上游：`TUniteDescriptorConstantes #114243.TeamUnitDescriptor → #114244`（`#114243` unique、top-level、0 NDF 入边）。再往上没有 NDF 边（引擎按常量类单例读取）；不要因 0 入边删它。
- world.ndfbin 的注册是**名字级**的（见 §1.1），不是指向本对象的 ObjectReference 入边。

### 4.2 出边 / 共享 / 字符串

- **出边 0 条**：唯一属性 `ControllerName` 是内联 TableString；无 ObjectReference、无子模块、无 selector。闭包只有 `#114253` 自己。
- **不共享**：`#114253` 只有 1 个宿主（`#114244`）、1 条入边。与 `TLinkAllianceModuleDescriptor #114254`（被 `#114244`、`#114262` 两宿主共享）不同。但 **`#114244` 是整个经典 Wargame 队伍共用的模板**，所以改 `#114253` 会影响所有经典 Wargame 队伍（不是每队一份）。仍建议先 clone 保留原版。
- **字符串表使用**：`#29595 'TeamDescriptionController'` 出现 2 次（`#114253.ControllerName`、`#114272.ControllerName`）；`#29580 'TeamDescription'` 出现 2 次（`#114244.Modules` 第 6 项键、`#114262.Modules` 第 2 项键）；`#29582 'WargameTeamUnitDescriptor'` 只出现 1 次（`#114244._ShortDatabaseName`）。类名本身在 CLAS，不在 STRG。

## 5. 同族与易混类

| 类 | class_id / prop | 对象 | 宿主·槽 | ControllerName |
|---|---|---|---|---|
| **本类** `TWargameTacticalBattleTeamDescriptionModuleDescriptor` | 285 / 1606 | `#114253` | `#114244.Modules[6]` `TeamDescription` | `TeamDescriptionController` (29595) |
| `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` | 292 / 1621 | `#114272` | `#114262.Modules[2]` `TeamDescription` | `TeamDescriptionController` (29595) |
| `TAllianceDescriptionModuleDescriptor` | 287 / 1608 | `#114255` | `#114245.Modules[0]` `AllianceDescription` | `AllianceDescriptionController` (29597) |
| `TStrategicAllianceDescriptionModuleDescriptor` | 294 / 1623 | `#114274` | `#114263.Modules[0]` `StrategicAllianceDescription` | `AllianceDescriptionController` (29597) |
| `TLinkAllianceModuleDescriptor` | 286 / 1607 | `#114254` | `#114244.Modules[7]` + `#114262.Modules[4]`（共享） | `LinkAllianceController` (29596) |
| `TModernWarfareStrategicTeamInviteModeModuleDescriptor` | 293 / 1622 | `#114273` | `#114262.Modules[3]` | `ModernWarfareStrategicTeamInviteModeController` (29620) |
| `TTeamStrategicActionModuleDescriptor` | 291 / 1620 | `#114270` | `#114262.Modules[0]` | `TeamStrategicActionController` (29618) |
| `TTeamCurrencyManagerModuleDescriptor` | 280 / 1597 | `#114248`、`#114271` | `#114244.Modules[1]`、`#114262.Modules[1]` | 分别 `TeamCurrencyManagerController` / `StrategicTeamCurrencyManagerController` (29619) |

- **同 controller 不同类**：本类 `#114253` 与 Army General 战略队伍 `#114272` 的 `ControllerName` 都是 `TeamDescriptionController`；`#114272` 宿主 `#114262`（`WargameStrategicTeamUnitDescriptor`，WorldIndex=4，DescriptorId `...33000000` = `[0,0,0,51]`，5 槽，来自 `#114259.ModernWarfareStrategicTeamDescriptor`）。两者只是 controller 字符串相同，类／宿主／世界不同。
- **同槽名不同类**：`TeamDescription`（字符串 29580）在 `#114244` 是 `#114253`（285），在 `#114262` 是 `#114272`（292）。按宿主判，不要按槽名判。
- **world 注册的对称**：WorldIndex=2 的 `#63` 与 WorldIndex=4 的 `#131` 都含 `TeamDescriptionController`（还有同一个 manager 字段）；但 `#131` 的另外 4 个 controller 与 `#63` 的另外 11 个完全不同（见 §1.1）。
- **EXE 有而 NDF 没有**：`TDynamicCampaignTeamDescriptionModuleDescriptor`、`TTeamDescriptionModuleDescriptor`（基类名）、`TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor`、`TTeamDescriptionModule` 等只是 EXE RTTI／运行期名；NDF CLAS 375 类（以及全 VFS 12,093 个 ndfbin 的类表）中**没有**这些类。不要在 NDF 里引用未声明类，也不要照抄它们当 ControllerName。
- 经典／战略对照：`#114243`（`TUniteDescriptorConstantes`，3 字段，闭包 37 对象／20 类）→ `#114244`／`#114245`；`#114259`（`TModernWarfareUniteDescriptorConstantes`，6 字段，闭包 30 对象／21 类）→ `#114262`／`#114263`。**本类只出现在前者的 Team 分支**。

## 6. 怎么用 / 怎么改

1. **定位入口**：`TUniteDescriptorConstantes #114243` → `TeamUnitDescriptor` → `TModularUnitDescriptor #114244` → `Modules[6] {TeamDescription}` → `#114253`。正常单位的 `TUniteAuSolDescriptor`／`TUniteDescriptor` 不走这条链；`T-34-85M #19914` 到不了本类。也可在 `world.ndfbin` 看到 `#63.Controllers[9]`→`#73` 的 `TeamDescriptionController` 登记。
2. **先认清对象边界**：本类只有 `ControllerName`，没有描述文字／名称／旗帜／图片字段。要改队伍描述文案、名称或旗帜，改这个对象没有可改项；这些若存在，应在运行期或其它表（未定位，§10）。
3. **唯一的可编辑字段**：`ControllerName`，原版值 `TeamDescriptionController`（字符串 29595）。要换实现就写**完整字符串名**；不要写索引 `29595`，不要写 EXE 字段名（带 `Name` 后缀），也不要写运行期类名。
4. **保持接线形状**：宿主 `Modules` 是单键 `T_MAP`；`#114244.Modules[6]` 的键是 `TeamDescription`（字符串 29580），值是 `ObjectReference(114253, 285)`。不要改成 `TModuleSelector`（本类没有 `Selection`/`Default`），不要把键改成 controller 名或类名——除非做槽名实验（WTTD-T4）。
5. **克隆／共享**：本类无对象共享（1 入边）。常规做法是先克隆 `#114253` 得新对象（保持 1 个 `ControllerName` 字段、top=False），再让宿主指向 clone；保留原版作对照。改原版会影响所有经典 Wargame 队伍（全局模板）。
6. **给别的 `TModularUnitDescriptor` 加同款**：克隆 `#114253`，在宿主 `Modules` 追加 `{'TeamDescription'→clone}`。先看 world 注册：WorldIndex=2 的 `#63`、WorldIndex=4 的 `#131` 有该 controller，WorldIndex=3 的 `#76` 没有；跨世界是否可行未测（WTTD-T3/T6）。战略队伍 `#114262` 已用另一个类 `#114272`，不要混。
7. **克隆整个 `#114244` 链**：要同时保留 4 个宿主属性（`DescriptorId` 新 16 B 唯一值、`Modules`、`WorldIndex=2`、`_ShortDatabaseName` 新唯一名）、其余 7 个模块及其子链（`#114254` 与战略队伍共享，改前 clone）。**本类不是 top-level，也没有 `_ShortDatabaseName`/`DescriptorId`/EXPR，不要给它补**。新的经典队伍描述符怎么让引擎实例化（改 `#114243.TeamUnitDescriptor` 常量字段／`_modular_unit.GetFromDescriptorId`）属 `TModularUnitDescriptor` 档的开放问题。
8. **核对**：`class_id=285`；`ControllerName='TeamDescriptionController'`；`#114244.Modules[6]` 的键 `TeamDescription` 指向 `#114253`；不在 TOPO；对象 0 出边；`#114244` 有 EXPR `$/GFX/Everything/WargameTeamUnitDescriptor` 而本类无 EXPR。动 `#114244`/`#114243` 前备份，只改一次性副本。

## 7. 坑

1. **名不副实**：类名有 `TeamDescription`，但全部声明属性只有 `ControllerName`；没有 `Description`/`Name`/`Flag`/`Texture`/本地化 token。想改队伍描述文本，这里无可改字段。
2. **两个 TeamDescription 类别混**：本类 `#114253`（class 285，prop 1606）挂 `#114244.Modules[6]`（经典 Wargame 队伍）；`TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272`（class 292，prop 1621）挂 `#114262.Modules[2]`（Army General 战略队伍）。两者 `ControllerName` 字符串相同（29595）但类／宿主／WorldIndex 不同。
3. **同槽名不等于同对象／同类**：`TeamDescription`（29580）在 `#114244` 与 `#114262` 各出现 1 次；按宿主判。别把 `#114253`、`#114272` 或 `#114254`（LinkAlliance）混用。
4. **不是普通单位模块**：`T-34-85M #19914` 闭包 295 对象与本类／宿主闭包交集 0；`TUniteAuSolDescriptor`/`TUniteDescriptor` 都不引用它。不要挂进可部署单位的 `Modules` 期待生效。
5. **不是 top-level**：`#114253` 不在 TOPO；它是 `#114244` 的嵌套模块对象。克隆／导出不要把它变成 top-level，也不要为它补 `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug`。它没有 EXPR；宿主的 EXPR 是 `$/GFX/Everything/WargameTeamUnitDescriptor`。
6. **0 条 ObjectReference 出边、闭包=自身**：没有子模块、没有 `TModuleSelector` 包它、0 条 selector→本类。不要按 `TModuleSelector` 的 `Selection`/`Default` 结构克隆。
7. **`samples: ["29595"]` 是索引不是值**：编辑器应显示／写 `TeamDescriptionController`。不要把索引当字符串写进 NDF。
8. **EXE 反射字段带后缀**：`TeamDescriptionControllerName`（0x15a54e0）、`TeamDescriptionModuleName`（0x15ac500）；NDF 值不带 `Name`。不要改成 `TeamDescriptionControllerName`、`TeamDescriptionModule` 或运行期类名 `TWargameTacticalBattleTeamDescriptionModule`。
9. **对象不共享，字符串和模板共用**：`#114253` 1 对象／1 入边，但字符串 29595 与 `#114272` 共用、槽名 29580 与 `#114262` 共用；`#114244`/`#114243` 还是全经典 Wargame 队伍共用模板。改 `#114253` 影响全部经典队伍；改 `#114244`、`#114243` 影响更大，先克隆。
10. **world.ndfbin 是独立的注册层，不在 everything 的图里**：只有 WorldIndex=2 的 `#63`（12 controllers，TeamDescriptionController 在 index 9→`#73`）和 WorldIndex=4 的 `#131`（5 controllers，index 0→`#132`）登记了它；WorldIndex=3 的 `#76` 只有 AllianceDescriptionController。只改 everything 的 ControllerName 为未登记字符串、或把模块挪到未登记的世界会怎样未知（WTTD-T6）。
11. **world 的三个登记与 Bool 是否是硬约束**：`TControllerNamesManager #0` 字段 48、`TModuleNamesManager #2` 字段 170、`TGameWorldDescriptor #63/#131` 的 controller 表，以及 `NeedIndexedModules=True` / `NeedUnitIds=True` 的语义，均未测。它们不影响 NDF 对象引用计数，别因 0 入边忽略 world 证据。
12. **跨模式／跨宿主同类替换未测**：不能因为 controller 字符串相同就断定把 `#114272` 挂到经典 `#114244`（替换 `#114253`）或反向可用；引擎可能按 Descriptor 的具体类或 WorldIndex 选运行期模块。先按 WTTD-T3 实验。
13. **仅 1 个实例、无回退样本**：删掉或清空 `ControllerName` 的后果未知；可能报错、被忽略或崩溃。先在一次性副本验证（WTTD-T1/T2）。
14. **不要把 EXE-only 的 `TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor` 当 NDF 类**：全 VFS 12,093 个 ndfbin 的类表里只有本类与 `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` 两个 TeamDescription 类；在对象里引用未声明类会破坏 schema／加载。
15. **编号会随构建变**：class_id（285）、prop_id（1606）、string index（29595／29580）都是本文件二进制内编号；历史层里实例 id/prop_id/字符串索引都变过（48574 是 prop 1604、实例 `#103663`、字符串 26913）。工具应按类名／属性名／字符串名解析。
16. **别因“没有文本字段”就断言运行期无行为**：RTTI 有专属 `...ModuleData`，world 注册与反汇编注册函数都存在，说明它可能是实际创建运行的模块；具体行为需 WTTD-T5。

## 8. 证据

- **全量复算**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象／375 类／1,996 属性／30,258 top／30,362 strings／16,219 TRAN），2026-12-22 用 `core/ndf.py` 只读重算。本类 class_id=285；对象 1 个（`#114253`，top=False，OBJE offset 0x1088855=17,336,405，记录 20 B）；声明属性 1 个 `ControllerName`（prop 1606，TableString，4 B，值偏移 17,336,417，索引 29595）；填充 1/1；无未知 prop。
- **原始记录**：`1d 01 00 00 46 06 00 00 07 00 00 00 9b 73 00 00 ab ab ab ab` → class 285、prop 1606 ControllerName、type 7、STRG[29595]='TeamDescriptionController'、END_MARK。宿主槽 `#114244.Modules[6]`：键 `TeamDescription` 的 string index 在 17,335,885，值 ObjectReference 在 17,335,897 = (114253,285)。
- **字符串**：`#29595='TeamDescriptionController'`（TableString 共 2 次：`#114253.ControllerName`、`#114272.ControllerName`）；`#29580='TeamDescription'`（map 键 2 次：`#114244.Modules[6]`、`#114262.Modules[2]`）；`#29582='WargameTeamUnitDescriptor'` 1 次（`#114244.ShortDatabaseName`）。类名在 CLAS 不在 STRG。
- **入边**：全部 126,019 对象的所有属性（含 List/Map/MapList 递归）扫描 385,763 条 ObjectReference → 指向 `#114253` 的只有 1 条：`TModularUnitDescriptor #114244.Modules[6]` 的 `{'TeamDescription'→ObjectReference(114253,285)}`。0 条来自 selector／其他类。
- **出边／闭包**：0 条出边；`#114253` 闭包 = 1 对象／1 类。宿主 `#114244` 闭包 = 31 对象／15 类（`#114244`、`#114247–#114254`、`#114258`、`#22`、`#18436–#18455`）；`#114243` 闭包 = 37 对象／20 类；`#114254` 是唯一被共享的模块（`#114244`/`#114262`）；T-34-85M `#19914` 闭包 = 295 对象／107 类，与本类／宿主闭包交集 0。
- **宿主 `#114244`**：TModularUnitDescriptor，top=True，offset 0x1088575=17,335,669，EXPR `$/GFX/Everything/WargameTeamUnitDescriptor`；4 属性全填（DescriptorId 16 B `00000000000000000000000032000000`／u32 `[0,0,0,50]`；Modules len=8；WorldIndex=2；`_ShortDatabaseName='WargameTeamUnitDescriptor'`）。入边仅 `#114243.TeamUnitDescriptor` 1 条。8 槽见 §2.2。
- **上游 `#114243`**：TUniteDescriptorConstantes 唯一实例（class 277），top=True，0 条 NDF 入边，3 字段全填（`TeamUnitDescriptor→#114244`、`AllianceUnitDescriptor→#114245`、`GroupUnitDescriptor→#114246`）；无 EXPR。
- **world.ndfbin**：4,728 B；SHA-256 `22FF6498787C15616B2D59C097BCFACE7515133DE64F8E81921E05CF92EBEC7E`；5 类／137 对象／242 属性／234 STRG／12 TRAN／13 top。`TControllerNamesManager #0.TeamDescriptionControllerName`（prop 48，STRG[48]）='TeamDescriptionController'；`TModuleNamesManager #2.TeamDescriptionModuleName`（prop 170，STRG[168]）='TeamDescription'；`TGameWorldDescriptor #63`（WorldIndex=2）Controllers[9]→`#73`、`#131`（WorldIndex=4）Controllers[0]→`#132`，两者 `Name=STRG[48]`、`NeedIndexedModules=True`、`NeedUnitIds=True`；`#76`（WorldIndex=3）只有 `#77 AllianceDescriptionController`。`#63` 的 12 个 controller 见 §1.1（含 `#114244` 8 个 + 4 个额外）；`#131` 的 5 个与 `#114262` 集合一致。
- **历史层**：11 个 `archive/builds/pre-restore/Data/WarGame/PC/<层>/NDF_Win.dat`（48574、49125、49964、58710、59095、59638、68335、72352、116084、130278、131544）→ everything.ndfbin 全部有本类（class_idx 285、1 实例、top=False、ControllerName 同值）；实例/宿主 id 与 prop_id 随层变（见 §1.2）；world.ndfbin 11 层均含 TeamDescriptionController（STRG[48]）且 WorldIndex=2、4 两表都有。
- **VFS 全量**：2026-12-22 `core/game_data.GameData` + `ndf.Ndf` 解析 **12,093 个 .ndfbin**（全部成功，约 11 s）；只有 `pc/ndf/patchable/gfx/everything.ndfbin`（与 data/ndf/everything.ndfbin 同 SHA-256）声明本类、1 实例 `#114253`；类名含 TeamDescription 的 ndfbin 类表全 VFS 只有该文件的 2 个 TeamDescription 类；字符串含 TeamDescription 的 ndfbin 只有 everything 与 world。19,170 个非 ndfbin 文件（含 4,230 个 .dic；读出约 10.7 GB）扫描 `TeamDescription` / `TacticalBattleTeam` 0 命中。
- **EXPR**：自写 EXPR 树解析（15,874 路径／15,874 oid，无碰撞）：`#114244 → $/GFX/Everything/WargameTeamUnitDescriptor`；`#114253` 无导出；`#114243` 无导出；`#114272` 无导出。
- **schema 交叉**：`schema_reference.json` 条目 objects=1、ControllerName used=1/total=1/fill=1.0/samples `['29595']`、meaning `模块控制器名`；`class_schema_all.json` objects=1/property_count=1/ControllerName `['TableString']` occurrences=1；`docs/UNIT_SCHEMA.md` L578 本类 1 实例／1 属性 ControllerName；`archive/shelved/bigmek_data/schema/component_audit.json` details 条目 count=1/sample_ids=[114253]/prop_count=1/missing_count=0（samples 为 `['TeamDescriptionController']`）。
- **EXE/RTTI/反汇编**：见 §1.3 与同名 JSON 的 `exe_evidence`（RTTI 族、字段名 0x15a54e0/0x15ac500、惰性注册函数 0xc19b10、工厂 0xc1c910、vtable 0x19bda8c、类名串唯一指针 0x818f74）。全 EXE 中精确串 `TeamDescriptionController` 只在 0x15a54e0 出现（是 `TeamDescriptionControllerName` 的前缀），不是独立字面量。
- **对称性**：`#114272`（class 292，prop 1621）ControllerName=29595 同值，宿主 `#114262.Modules[2]{TeamDescription}`；`#114255`/`#114274` 的 controller 都是 29597；`#114254` 被 2 个宿主共享。
- **旁证**：`archive/builds/pre-restore/everything_live.ndfbin`（1,578,005 B；SHA-256 E426B381…405D61）仍是 375 类／126,019 对象／1,996 属性，class 285 单实例 `#114253`、`#114244.Modules[6]→#114253`、STRG 29595 同值。
- **运行期**：仅命名 + 宿主/世界层/常数 + world 注册 + RTTI 族 + 注册代码推断；**本轮未启动游戏、未执行任何实验；`tests` 全部 `not_run`**。
- **社区/旧档**：`archive/research` 下 grep `TeamDescription`、`TModularUnitDescriptor`、`WargameTeamUnitDescriptor` 全 0 命中；旧浅层 `docs/modules/00-overview.md`、`05-identity-logic.md`、`06-misc.md`、`docs/UNIT_AUTHORING_GUIDE.md` grep `TeamDescription` 0 命中；只有 `docs/UNIT_SCHEMA.md` L578 计数行与 `DEEP_COVERAGE.md` 队列行。Web（2026-12-22）检索无相关公开资料；TK3600 的 Wargame Red Dragon modding wiki cheat sheet 只提到 `world.ndfbin` 有 124 个 controller 类型，无 TeamDescription 说明；未采信任何外部断言。

## 9. 实验规格（全部 `not_run`，待 lead 统一测试通道执行）

| id | 内容 | 判读 |
|---|---|---|
| **WTTD-T1** | 一次性副本中删除 `#114244.Modules[6]`（`TeamDescription→#114253`），其余 7 模块与字段不动；跑原版对照。进入经典 Wargame 遭遇战/多人（非 Army General）的队伍/房间流程，观察日志、队伍信息 UI、开局/存档。 | 游戏正常但队伍描述相关 UI 缺失/为空 → 可选 UI 装配；加载报错/队伍无法实例化/崩溃 → 必需项。不外推到战略 `#114262/#114272`。 |
| **WTTD-T2** | 克隆 `#114253`，仅改 `ControllerName`：A→`AllianceDescriptionController`（29597）；B→`LinkAllianceController`（29596）；C→`BogusTeamDescriptionController`（新串）；另测清空/删除 ControllerName（若编辑器允许）。只让 `#114244.Modules[6]` 指 clone，启动经典 Wargame。 | A/B 出现他功能行为或报错 → ControllerName 是实际分派键且只认特定实现；C 被忽略/日志报未知/崩溃 → 界定合法值域；空值验证是否必填。world 只登记 TeamDescriptionController，未登记值的结果未知。 |
| **WTTD-T3** | A：`#114244.Modules[6]` 的值 `#114253` 换成 `#114272` clone（同槽名、同 controller）；B：`#114262.Modules[2]` 的值 `#114272` 换成 `#114253` clone；C：把 `#114253` clone 追加到联盟 `#114245`（WorldIndex=3，world #76 无该 controller）或 `#114263`。分别启动经典 Wargame（大厅/遭遇战）与 Army General。 | 判断引擎按 Descriptor 具体类、WorldIndex 还是只按 `TeamDescriptionController` 选运行期模块；两类是否可互换；world 注册是否必要条件（#63/#131 有，#76 无）。 |
| **WTTD-T4** | A：`#114244.Modules[6]` 的键 `TeamDescription` 改成 `X` 或 `TeamDescriptionX`（值仍 `#114253`）；B：删该键后用另一个键追加同一引用；C：保留两个都指向 `#114253` 的槽。启动经典 Wargame。 | 确认 map 键是否参与分派（`TModuleNamesManager.TeamDescriptionModuleName` 是否对应值 `TeamDescription`）、重复槽是否报错/覆盖。 |
| **WTTD-T5** | 在经典 Wargame 的多人队伍/房间、载入、局内队伍列表/计分板、结算等界面记录出现“队伍/描述”的时机；用只读调试器/日志/内存确认 `TWargameTacticalBattleTeamDescriptionModule`、`...IATo3D`、`...ModuleData` 是否实例化及读哪些运行期数据（队名、颜色、玩家列表、阵营、成员/AI 状态、描述正文）。 | 若队伍实例化时创建并读某 UI 数据 → 定位为队伍信息功能；若构造即完成 → 可能占位/兼容模块。无 NDF 字段，文本来源需另找。 |
| **WTTD-T6** | world.ndfbin 副本：A 删 `#63.Controllers[9]`（`#73 TeamDescriptionController`）；B 把 `#73.Name` 改成未登记名字（或改 `#63` controller 顺序）；C 让 `#114253`.ControllerName 改成只在 WorldIndex=4 的 `#131` 表里有的 `TeamStrategicActionController`；分别启动经典 Wargame。 | 若 A/B 报错/缺失 → world #63 的 controller 表是硬白名单、world 注册是实际约束；若无变化 → 世界表不参与分派或仅索引。 |
| **WTTD-T7** | 克隆 `#114253` 得 `#114253'`，以单键 map `{'TeamDescription'→#114253'}` 追加到别的 `TModularUnitDescriptor`（如 `#114245`、`#114262`，可改新键）；再克隆整个 `#114244`（新 16 B DescriptorId、新 `_ShortDatabaseName`、WorldIndex=2），把 `#114243.TeamUnitDescriptor` 指向 clone（或试用 `_modular_unit.GetFromDescriptorId`），看是否出现第二支经典队伍。 | 验证模块是否可复用/扩展、是否只能由 `#114243` 常量链进入；确认新 DescriptorId 与模板机制。先备份、只动一次性副本。 |

## 10. 未决问题

1. **TeamDescription 到底做什么**：经典 Wargame 的哪一个 UI／逻辑（多人房间队伍列表、局内队伍/计分板、载入/结算、聊天/成员状态）？读/写队名、颜色、玩家列表、阵营、成员/AI 状态还是描述正文？NDF 无文本字段，公开资料也查不到，需 WTTD-T5。
2. **运行时数据/实现**：RTTI 有 `TWargameTacticalBattleTeamDescriptionModule` / `...IATo3D` / `...ModuleData`，以及通用 `TTeamDescriptionModule` / `TTeamDescriptionIATo3D` / `TCommonGameplayTeamDescriptionLogic`；它们有哪些成员、ModuleData 里有什么、如何得到队伍描述数据、是否读写本地化文本，未反汇编/实测。
3. **一个 controller 服务多个类**：`TeamDescriptionController` 同时服务 `#114253`（经典战术战）、`#114272`（战略动态战役）以及 EXE 的 4 个 Module 类（`TTeamDescriptionModule`、`TDynamicCampaignTeamDescriptionModule`、`TModernWarfareDynamicCampaignTeamDescriptionModule`、`TModernWarfareTacticalBattleTeamDescriptionModule`）。运行期模块类型按 Descriptor 的类、宿主 WorldIndex（2/4）还是 controller 名称查表？未测。
4. **world 两处登记的含义**：WorldIndex=2 的 `#63` 与 WorldIndex=4 的 `#131` 都登记了 `TeamDescriptionController`（各有自己的 `TEugGameModuleInstanceWorldControllerDescriptor #73/#132`），而 `#114253` 与 `#114272` 分属两世界。是否世界决定实现（例如 WorldIndex=2 用 `TWargameTacticalBattleTeamDescriptionModule[Data]`，WorldIndex=4 用 `TModernWarfareDynamicCampaignTeamDescriptionModule`）？未测。
5. **`TacticalBattle` 的准确含义**：是局内实时战术战斗（与战略地图相对）的 Team 层，还是泛指经典 Wargame 模式？`#114244` 的宿主是 WorldIndex=2 的 Wargame Team 世界 `#63`，这里只能确认归属。
6. **必需性**：删除 `#114253` 或清空 `ControllerName` 会让经典队伍实例化失败、UI 空白、被忽略还是崩溃？原版 1 个实例、无回退样本，未测（WTTD-T1/T2）。
7. **world 注册是否硬约束**：`#63` 的 controller 表（`#73 Name='TeamDescriptionController'`）是否是白名单？`NeedIndexedModules=True` / `NeedUnitIds=True` 是否约束模块创建？修改/删除它们会怎样（WTTD-T6）？
8. **槽名是否参与分派**：`TeamDescription` 与 `TModuleNamesManager #2.TeamDescriptionModuleName` 是否硬绑定？引擎按槽键、模块类还是 ControllerName 分派？换键/加未知槽/重复槽的容错未知（WTTD-T4）。
9. **跨模式／跨宿主可用性**：把 `#114253` 挂到 `#114262`（战略队，替换 `#114272`）或 `#114245`（联盟）会怎样？controller 字符串相同但类不同，且 world `#76/#63` 注册状况不同；未测（WTTD-T3）。
10. **描述文本/名字/旗帜/颜色的数据源**：玩家输入、运行期 `TAlliancesManager` 之类、UI 硬编码？本类无字段；全 VFS 4,230 个 `.dic` 和其他 19,170 个非 ndfbin 文件扫描 `TeamDescription` 0 命中，未定位。
11. **EXE-only 类**：`TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor` / Module / IATo3D / ModuleData 在 VFS 12,093 个 ndfbin 中没有类、没有对象（连类名都不在任何 ndfbin 类表里）。是编译进 EXE 的未用/未来内容，还是由代码直接构造（无 NDF 描述符）？另外反汇编显示本类的惰性注册函数会先调用它的注册函数（0xcbcad0），再把 `[0x204ded4]` 作为注册参数；两者有何运行时继承/共享关系，未进一步反汇编。
12. **`ModernWarfare` 与 `DynamicCampaign` 的区别 + 战术战变体为什么在 EXE 里有两个**（`TWargameTacticalBattle…` / `TModernWarfareTacticalBattle…`）：是否分别供经典 Wargame 与 Army General 使用？只有 RTTI 名。
13. **未收录实例**：world/menu/其他 NDF、补丁版本、战役场景内联/参数化对象中是否还有本类实例？全 VFS 12,093 个 ndfbin 只有 everything.ndfbin 1 个；11 个历史层各 1 个。当前没有反例。
14. **ControllerName 的运行时解析**：EXE 没有独立 `TeamDescriptionController` 字面量，只有带 `Name` 后缀的字段名（0x15a54e0）；world.ndfbin 中该字符串是 manager 字段值与两个 world controller `#73/#132.Name`；是否由字段名去后缀生成，未用调试器证实。
15. **RTTI 名与 world 注册是否真的被运行期消费**：本次只读数据与 EXE 静态证据；未启动游戏，没有任何日志/内存证明 `TeamDescriptionController` 的模块实例被创建。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（L27–51，深度档案字段标准）
- `data/reports/schema_reference.json` → `TWargameTacticalBattleTeamDescriptionModuleDescriptor`（objects=1；ControllerName TableString, used=1/total=1, fill=1.0, samples=['29595']）
- `data/schema/unit_schema/class_schema_all.json` → 本类（objects=1, property_count=1, ControllerName types=['TableString'], occurrences=1）
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 6B829A65…9DC2C8；126,019 对象／375 类／1,996 属性）：`core/ndf.py` 只读全量复算
- `pc/ndf/patchable/gameplay/world.ndfbin`（VFS；4,728 B；SHA-256 22FF6498…EBEC7E；5 类／137 对象／242 属性／234 STRG／12 TRAN／13 top）：`core/game_data.GameData` + `ndf.Ndf` 只读解析；`data/reports/vfs_index.json` 为 overlay 索引
- 全 VFS：`core/game_data.GameData` 读出 12,093 个 `.ndfbin`（`ndf.Ndf` 全部解析）+ 19,170 个非 ndfbin 文件（含 4,230 个 `.dic`）只读扫描
- `archive/builds/pre-restore/Data/WarGame/PC/<11 层>/NDF_Win.dat` → everything.ndfbin / world.ndfbin（`edat.EdatContainer` + `ndf.Ndf`；只读）；`archive/builds/pre-restore/everything_live.ndfbin`
- `docs/UNIT_SCHEMA.md` L578（本类 1 实例／1 属性 ControllerName）；L447（TModularUnitDescriptor 4 实例 4 属性）；L582（TModernWarfareUniteDescriptorConstantes）；L584（TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor）
- `docs/NDF_DATA_GRAMMAR.md` L229–248（Modules 的 MapList 键→值与直挂模块描述符两种形态）
- `docs/modules/deep/TModularUnitDescriptor.md` L47、L74、L93、L133、L190、L224；同名 JSON（batch26）
- `docs/modules/deep/TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.md` L44、L64、L67、L157、L165–166、L177；同名 JSON（batch39）
- `docs/modules/deep/TAllianceDescriptionModuleDescriptor.json` / `.md` L46、L123–124
- `docs/modules/deep/TTeamStrategicActionModuleDescriptor.md` L74–84、L129–140、L316–317；同名 JSON（world.ndfbin 注册、11 历史层方法、0x54F140 注册调用形态）
- `docs/modules/deep/TModernWarfareStrategicTeamInviteModeModuleDescriptor.md` L70–103、L255–257；同名 JSON（world.ndfbin 4,728 B；#63/#131 controller 列表）
- `archive/shelved/reverse_engineering/re_rtti.txt` L8291–8294、L13993–13996、L6919–6924、L13865–13866、L8686–8687、L14060–14061、L6820–6821、L7311–7312
- `data/orig/WarGame3.exe.orig`（30,103,040 B）只读字节串：0x15bd094 本类名；0x15c5668 TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor；0x15a6ca0 TDynamicCampaignTeamDescriptionModuleDescriptor；0x15b3d40 TTeamDescriptionModuleDescriptor；0x15c4e40 TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor；0x15a54e0 TeamDescriptionControllerName；0x15ac500 TeamDescriptionModuleName；0x15a4f10 TControllerNamesManager；0x15ac0a0 TModuleNamesManager
- `data/orig/WarGame3.exe.orig` 只读反汇编（capstone 5.0.7）：VA 0xc19b10 惰性注册函数、VA 0xc1c910 工厂（vtable 0x19bda8c）、VA 0xcbcad0 的 ModernWarfare 战术战变体注册、VA 0x54f140 注册调用；类名串 VA 0x19bdc94 的唯一指针在文件偏移 0x818f74
- `archive/shelved/bigmek_data/schema/component_audit.json` details 条目（L46243 起；count=1, sample_ids=[114253], prop_count=1, missing_count=0，samples=['TeamDescriptionController']）；摘要条目 L6745 起
- `docs/modules/DEEP_COVERAGE.md` L8/L386（本类 queue/researching 行，无论文）；`docs/modules/00-overview.md`、`05-identity-logic.md`、`06-misc.md`、`docs/UNIT_AUTHORING_GUIDE.md` grep 'TeamDescription' → 0 命中
- 社区仓检索：`archive/research`（WGRD-Mod-Toolkit-src、rd_mod-src、WGRD-Mod-Manager-src、WRG-Patcher-src 等）grep 'TeamDescription'、'TModularUnitDescriptor'、'WargameTeamUnitDescriptor' → 0 命中
- Web（2026-12-22）检索 "TWargameTacticalBattleTeamDescriptionModuleDescriptor"、"TeamDescriptionController" Wargame Red Dragon、"TacticalBattleTeamDescription"、"TWargameTacticalBattleTeamDescriptionModuleData"、Wargame Red Dragon "WargameTeamUnitDescriptor"、Wargame Red Dragon modding modular unit team descriptor：无相关公开资料；TK3600 Wargame-Red-Dragon-modding-wiki cheat sheets（https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets）仅提到 `world.ndfbin` 的 controller 表（124 个 controller），无 TeamDescription 说明，未采信任何外部断言
