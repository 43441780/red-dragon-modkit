# TModernWarfareStrategicTeamInviteModeModuleDescriptor — Army General 战略队伍的 InviteMode 控制器模块

> **状态**：`needs_test` · **置信度**：`推测`（结构／计数／引用／世界注册 = 确定；运行期语义 = 推测）
> **档案**：[TModernWarfareStrategicTeamInviteModeModuleDescriptor.json](../../../data/modules/deep/TModernWarfareStrategicTeamInviteModeModuleDescriptor.json) · 2026-12-22 · `deep-invitemode`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；另对 VFS 的 12,093 个 `.ndfbin` 全量解析、逐对象核对 `world.ndfbin`，并对 `data/orig/WarGame3.exe.orig`（30,103,040 B）做只读字节串 / RTTI / xref / capstone 检查。**本轮不启动游戏、不改 NDF/EXE，`tests` 全部 `not_run`。**

## 0. 一句话

**名字叫“战略队伍邀请模式”，对象里却没有任何邀请相关字段。** 这是 Army General（ModernWarfare）战略队伍模板 `TModularUnitDescriptor #114262`（`WargameStrategicTeamUnitDescriptor`）的 `Modules[3]{ModernWarfareStrategicTeamInviteMode}` 直挂的唯一模块：全类只声明 `ControllerName='ModernWarfareStrategicTeamInviteModeController'`。它把这支战略队伍接到 `world.ndfbin` 的 **WorldIndex=4 世界（TGameWorldDescriptor #131）** 控制器表里的 InviteMode 运行时模块（RTTI：`TModernWarfareStrategicTeamInviteModeModule` / `...ModuleData` / `TCommonGameplayUnitModuleIATo3D<...ModuleData>`）；“邀请模式”具体邀请什么、何时触发，NDF 没有证据，未实测。

| 项目 | 全库复算结果 |
|---|---:|
| 类 / class_id | `TModernWarfareStrategicTeamInviteModeModuleDescriptor` / **293** |
| 实例 | **1**：`#114273`（top=False，OBJE offset `0x1088d95`） |
| 类计数排名 | 232 / 375（单实例类共 144 个，与另外 143 个并列） |
| 声明属性 | **1**：`ControllerName`（prop 1622，TableString） |
| 填充 | 1/1（100%）；未知 prop 0 |
| ControllerName | 索引 **29620** → `ModernWarfareStrategicTeamInviteModeController` |
| 入边 | **1**：`#114262.Modules[3]{ModernWarfareStrategicTeamInviteMode}` → `#114273` |
| 出边 | 0 条 ObjectReference；闭包 = 自身（1 对象／1 类） |
| 共享 | **无对象共享**；槽名与 controller 字符串在全库各只出现 1 次 |
| 世界注册 | `world.ndfbin` TControllerNamesManager #0、TModuleNamesManager #2、TGameWorldDescriptor #131（WorldIndex=4）→ 控制器描述符 **#133** |
| T-34-85M `#19914` 可达 | **0** |

## 1. 它做什么 / 它在哪

`TModernWarfareStrategicTeamInviteModeModuleDescriptor` 是 `TModuleDescriptor` 家族里的 **controller-only 模块描述符**：NDF 对象没有 DescriptorId／短名，只有类身份 + 唯一一个 `ControllerName`，没有任何数字、文本、引用或子模块参数。

它位于 **Army General 战略队伍**这条链上（不是普通可部署单位，也不是经典 Wargame 队伍/联盟，更不是 Alliance 层）：

```text
TModernWarfareUniteDescriptorConstantes #114259 (唯一实例, top-level, 0 条 NDF 入边)
└─ ModernWarfareStrategicTeamDescriptor → TModularUnitDescriptor #114262  "WargameStrategicTeamUnitDescriptor"  WorldIndex=4
     ├─ Modules[0] {TeamStrategicActionModule  → TTeamStrategicActionModuleDescriptor #114270}  "TeamStrategicActionController"
     ├─ Modules[1] {TeamCurrencyManagerModule → TTeamCurrencyManagerModuleDescriptor #114271}  "StrategicTeamCurrencyManagerController"
     │                                                         └─ PiggyBanks [TPiggyBankDescriptor #114275, #114276]
     ├─ Modules[2] {TeamDescription            → TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272}  "TeamDescriptionController"
     ├─ Modules[3] {ModernWarfareStrategicTeamInviteMode → TModernWarfareStrategicTeamInviteModeModuleDescriptor #114273}  ← 本类
     │                                                         └─ ControllerName = "ModernWarfareStrategicTeamInviteModeController"（字符串 29620）
     │                                                              └─ 0 条 ObjectReference 出边；闭包 = 自身
     └─ Modules[4] {LinkAlliance               → TLinkAllianceModuleDescriptor #114254}  "LinkAllianceController"（与 #114244 共享）

对照（不是本类）：
TUniteDescriptorConstantes #114243 (唯一实例, top-level, 0 条 NDF 入边)
├─ TeamUnitDescriptor    → TModularUnitDescriptor #114244  "WargameTeamUnitDescriptor"        WorldIndex=2, 8 个模块（没有 InviteMode）
└─ AllianceUnitDescriptor → TModularUnitDescriptor #114245  "WargameAllianceUnitDescriptor"    WorldIndex=3
      └─ Modules[0] {AllianceDescription → TAllianceDescriptionModuleDescriptor #114255}  "AllianceDescriptionController"

TModernWarfareUniteDescriptorConstantes #114259
└─ ModernWarfareStrategicAllianceDescriptor → TModularUnitDescriptor #114263  "WargameStrategicAllianceUnitDescriptor"  WorldIndex=3
      └─ Modules[0] {StrategicAllianceDescription → TStrategicAllianceDescriptionModuleDescriptor #114274}  "AllianceDescriptionController"
```

- 宿主 `#114262`：`_ShortDatabaseName='WargameStrategicTeamUnitDescriptor'`、`WorldIndex=4`、`DescriptorId` 16 B = `00000000000000000000000033000000`（4×LE u32 `[0,0,0,51]`），4 个属性全填，top-level。`TModularUnitDescriptor` 深档把它定位为**战略／Army General（ModernWarfare）的 Team 层**。这一层级判读来自命名 + 常数单例字段 + WorldIndex 分布，是强推断；本轮 world.ndfbin 的控制器表给出了额外的直接对应（见 §1.2）。
- 上游 `#114259` 是 **`TModernWarfareUniteDescriptorConstantes` 唯一实例**，top-level、0 条 NDF 入边（引擎按类读常量单例，不是孤儿）；6 个字段：`UnitGhostDescriptor→#114236`、`BatimentGhostDescriptor→#114233`、`FakeTargetInGeoDBDescriptor→#114260`、`ModernWarfareVictoryPointDescriptor→#114261`、`ModernWarfareStrategicTeamDescriptor→#114262`、`ModernWarfareStrategicAllianceDescriptor→#114263`。前四个都指向 `TUniteDescriptor`。
- 从 `#114262` 出发的闭包 = **8 对象 / 7 类**：`#114262`（TModularUnitDescriptor）、`#114270`（TTeamStrategicActionModuleDescriptor）、`#114271`（TTeamCurrencyManagerModuleDescriptor）、`#114272`（TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor）、`#114273`（本类）、`#114254`（TLinkAllianceModuleDescriptor）、`#114275`/`#114276`（TPiggyBankDescriptor）。这 5 个模块里只有 `#114254` 被两个宿主共享（`#114244`、`#114262`）；本类不共享。
- 从 `#114259` 出发的闭包 = **30 对象 / 21 类**（含战略联盟一侧）。

### 1.1 名字能说明什么、不能说明什么

EXE RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）给出了一族与本类同名的运行期类：

- **本类（NDF 类名）**：`TModernWarfareStrategicTeamInviteModeModuleDescriptor`（L8688，`@IA@Eugen`）。
- **运行期模块**：`TModernWarfareStrategicTeamInviteModeModule`（L8689）、`TCommonGameplayUnitModuleIATo3D<TModernWarfareStrategicTeamInviteModeModuleData>`（L8690）、`TModernWarfareStrategicTeamInviteModeModuleData`（L14062）。
- 这个族**只有这 4 个名字**：没有找到 `...Logic`、`...IATo3D` 的专属非模板名，也没有 `...ModuleDescriptor` 父类名（对比 TeamDescription 有 `TDynamicCampaignTeamDescriptionModuleDescriptor` 等一长串）。
- **名字管理器**：`TControllerNamesManager`（L6820–6821）、`TModuleNamesManager`（L7311–7312）；EXE 的字段名 `ModernWarfareStrategicTeamInviteModeControllerName`（0x15a5bac）、`ModernWarfareStrategicTeamInviteModeModuleName`（0x15acbcc）带 `Name` 后缀，NDF 值是去掉后缀的 `ModernWarfareStrategicTeamInviteModeController` 和槽名 `ModernWarfareStrategicTeamInviteMode`（同其它 controller 的惯例）。

由类名（`ModernWarfare`＝红龙数据里 Army General 内容的类名前缀、`StrategicTeam`、`InviteMode`）、宿主层级（WorldIndex=4）、常数链、世界控制器表与这组 RTTI，**推断**它承担 Army General／动态战役中战略队伍的“邀请模式”功能（把某个邀请逻辑挂到队伍实例）。**但“邀请谁 / 邀请什么 / 在哪个界面”没有直接证据**：NDF 里没有任何 `Invite*`、`Enable*`、`TeamId`、名单、文本、token；EXE 全量串里也没有独立的 `InviteMode` 本地化文本；公开资料还普遍说红龙的 Army General 没有 co-op／多人。“邀请模式”目前只是类名的直译，不能据此写成“邀请好友加入战役”。见 §10。

### 1.2 world.ndfbin 的控制器注册（本轮新增的直接对应）

`everything.ndfbin` 里没有 `TControllerNamesManager`、`TModuleNamesManager`、`TGameWorldDescriptor`、`TEugGameModuleInstanceWorldControllerDescriptor` 这几个类；它们在 **`pc/ndf/patchable/gameplay/world.ndfbin`**（4,728 B；SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`；5 类 / 137 对象 / 234 STRG）。逐对象解析得到：

| world.ndfbin 对象 | 关键字段 / 值 |
|---|---|
| `TControllerNamesManager #0` | `ModernWarfareStrategicTeamInviteModeControllerName = 'ModernWarfareStrategicTeamInviteModeController'`（STRG idx 102） |
| `TModuleNamesManager #2` | `ModernWarfareStrategicTeamInviteModeModuleName = 'ModernWarfareStrategicTeamInviteMode'`（idx 229） |
| `TEugGameModuleInstanceWorldControllerDescriptor #133` | `{Name='ModernWarfareStrategicTeamInviteModeController', NeedIndexedModules=True}`（**未写 NeedUnitIds**） |
| `TGameWorldDescriptor #131` | `WorldIndex=4`；`Controllers=[132,133,134,135,136]`；**#133 在 index 1** |

**这五个控制器与 #114262 的五个模块 ControllerName 集合完全相等**：

| Controllers 下标 | 世界控制器描述符 | Name | #114262 里对应槽 / 对象 |
|---:|---|---|---|
| 0 | `#132` | `TeamDescriptionController` | Modules[2] TeamDescription → `#114272` |
| **1** | **`#133`** | **`ModernWarfareStrategicTeamInviteModeController`** | **Modules[3] ModernWarfareStrategicTeamInviteMode → `#114273`** |
| 2 | `#134` | `TeamStrategicActionController` | Modules[0] TeamStrategicActionModule → `#114270` |
| 3 | `#135` | `StrategicTeamCurrencyManagerController` | Modules[1] TeamCurrencyManagerModule → `#114271` |
| 4 | `#136` | `LinkAllianceController` | Modules[4] LinkAlliance → `#114254` |

再把四个 `TModularUnitDescriptor` 的 `WorldIndex` 与 `TGameWorldDescriptor` 对表：

| WorldIndex | 世界对象 | 控制器数量 | 与 TModularUnitDescriptor.Modules 的关系 |
|---:|---|---:|---|
| 2 | `TGameWorldDescriptor #63` | 12（`#64`–`#75`） | **包含** `#114244` 的 8 个 controller；另多 4 个（`TechnogieController`、`LockableContentTeamController`、`TeamUnitEffectController`、`TechnoRegistrarController`） |
| 3 | `TGameWorldDescriptor #76` | 1（`#77` `AllianceDescriptionController`） | 与 `#114245` / `#114263` 唯一的 controller 完全一致 |
| 4 | `TGameWorldDescriptor #131` | 5（`#132`–`#136`） | 与 `#114262` 的 5 个 controller 完全一致（含本类 #133） |
| — | `#3`（无 WorldIndex，56 controller）、WorldIndex=1 的 `#60`（2 controller）、WorldIndex=6 的 `#78`（0）、WorldIndex=7 的 `#79`（6）、WorldIndex=8 的 `#86`（6）、WorldIndex=9 的 `#93`（3）、WorldIndex=5 的 `#97`（33） | — | 都没有 `ModernWarfareStrategicTeamInviteModeController` |

- 这是“`WorldIndex` 指向 `TGameWorldDescriptor` 那张表”的强证据：三个能对上号的 WorldIndex 都精确匹配（4 完全相等，3 完全相等，2 为超集）。
- `TEugGameModuleInstanceWorldControllerDescriptor #133` 的 `NeedIndexedModules=True`、**没有** `NeedUnitIds`；同世界其它 4 个 controller 两个标志都有。`TLinkToDistrictModuleDescriptor` 档用同样的字段（该档的对象也有 `NeedIndexedModules` + `NeedUnitIds`）。含义未在数据层定义，只能说“本 controller 注册为需要一个 indexed-modules 的世界模块，且不要求 unit ids”。不要过度解读。
- `TControllerNamesManager #0` 有 126 个 controller 字段（`…ControllerName`）；`TModuleNamesManager #2` 有 109 个 module 字段（`…ModuleName`）。#0 里的值 102 与 #133.Name 指向同一字符串表；#2 里的值 229 就是 `#114262.Modules[3]` 的槽键。**两处经理的名字与 NDF 用值一致（去后缀），证明我们的读法不是索引巧合**。
- 全 VFS 扫描（12,093 个 `.ndfbin`）：含 `ModernWarfareStrategicTeamInviteMode` 字样的只有 `everything.ndfbin` 与 `world.ndfbin`。**只有 `everything.ndfbin` 含本类**（1 对象 #114273）。`world.ndfbin` 没有本类，只有上面这些注册/字符串。

## 2. 唯一实例与接线

### 2.1 对象本身

| 项 | 值 |
|---|---|
| 对象 id / 类 / class_id | `#114273` / `TModernWarfareStrategicTeamInviteModeModuleDescriptor` / **293** |
| top-level | **False**（不在 TOPO；嵌在 `#114262.Modules` 里） |
| OBJE offset | `0x1088d95` = 17,337,749（20 B） |
| 声明属性（全部） | **1 个**：`ControllerName`（prop **1622**） |
| 物理值 | TableString（类型 0x07，4 B），值偏移 17,337,761：索引 **29620** → `ModernWarfareStrategicTeamInviteModeController` |
| 填充 | 1/1（100%）；未知 prop 0 |
| ObjectReference 出边 | 0 条；BFS 闭包 = `{#114273}`（1 对象／1 类） |
| 入边 | 1 条，仅来自 `#114262.Modules[3]` 的 map 键 `ModernWarfareStrategicTeamInviteMode`（字符串索引 29610） |

原始对象只有一条属性——典型样本就是它本身：

```text
#114273  TModernWarfareStrategicTeamInviteModeModuleDescriptor  class_id=293  top=False  OBJE offset 0x1088d95
  ControllerName  TableString  idx 29620  "ModernWarfareStrategicTeamInviteModeController"
```

20 个原始字节（只读，class 293 / prop 1622 / type 7 / STRG 29620 / END）：

```text
25 01 00 00 | 56 06 00 00 | 07 00 00 00 | b4 73 00 00 | ab ab ab ab
```

### 2.2 宿主与上游

| 层级 | 对象 | 关键字段 |
|---|---|---|
| 顶层常量 | `TModernWarfareUniteDescriptorConstantes #114259` | 全库唯一实例；top-level；**0 条 NDF 入边**；6 字段全填；`ModernWarfareStrategicTeamDescriptor→#114262`（同表另有 4 个 `TUniteDescriptor` 与 `ModernWarfareStrategicAllianceDescriptor→#114263`） |
| 战略队伍宿主 | `TModularUnitDescriptor #114262` | top-level；`_ShortDatabaseName='WargameStrategicTeamUnitDescriptor'`（idx 29611）；`DescriptorId` 16 B `00000000000000000000000033000000`（u32 `[0,0,0,51]`）；`WorldIndex=4`；`Modules` 长度 **5** |
| 槽 | `Modules[3]` | 单键 map：`{'ModernWarfareStrategicTeamInviteMode'（字符串 29610）→ ObjectReference(114273, 293)}` |
| 本模块 | `TModernWarfareStrategicTeamInviteModeModuleDescriptor #114273` | `ControllerName='ModernWarfareStrategicTeamInviteModeController'`（字符串 29620） |

- 宿主 `Modules` 物理类型是 `T_LIST (17)`，每个元素是恰含 1 对的 `T_MAP (34)`（TableString → ObjectReference）；口语称 MapList。本类入边值就是模块对象引用本身，**不是 `TModuleSelector`**（全库 0 条 selector 指向本类；本类也不是 selector 的 Default/Filter）。
- `#114262` 的 4 个属性（按序列化顺序）：`DescriptorId`(1591，物理 16 B 类型 0x1a)、`Modules`(1592)、`WorldIndex`(1593)、`_ShortDatabaseName`(1594)；4/4 填充。详见 [TModularUnitDescriptor.md](TModularUnitDescriptor.md) 与同名 JSON（batch26）。
- `#114262` 只有 1 条入边（`#114259.ModernWarfareStrategicTeamDescriptor`）；`TUniteDescriptorConstantes #114243` 则是经典链的另一条常量（Team→#114244、Alliance→#114245、Group→#114246），与 `#114259` 互不引用。

### 2.3 同宿主另 4 个模块（避免只盯着 InviteMode）

| 索引 | 槽（字符串 idx） | 对象／类 | ControllerName |
|---:|---|---|---|
| 0 | `TeamStrategicActionModule` (29609) | `TTeamStrategicActionModuleDescriptor #114270`（class 291，prop 1620） | `TeamStrategicActionController` (29618) |
| 1 | `TeamCurrencyManagerModule` (29575) | `TTeamCurrencyManagerModuleDescriptor #114271`（class 280，prop 1597）→ PiggyBanks `[#114275, #114276]` | `StrategicTeamCurrencyManagerController` (29619) |
| 2 | `TeamDescription` (29580) | `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272`（class 292，prop 1621） | `TeamDescriptionController` (29595) |
| **3** | **`ModernWarfareStrategicTeamInviteMode` (29610)** | **本类 `#114273`（class 293，prop 1622）** | **`ModernWarfareStrategicTeamInviteModeController` (29620)** |
| 4 | `LinkAlliance` (29581) | `TLinkAllianceModuleDescriptor #114254`（class 286，prop 1607；与 `#114244` 共享） | `LinkAllianceController` (29596) |

> 索引 3 是本轮数据的事实，但编辑后顺序可能变——按槽键取，不要写死 index。

## 3. 全部声明属性（1 个）

### 3.1 `ControllerName`（prop 1622，TableString，1/1）

- **含义**：模块控制器名／**分派键**。引擎按这个名字找到运行时的 InviteMode 模块实现；它决定 `ModernWarfareStrategicTeamInviteMode` 槽由哪个 controller 的实现创建。**不是显示文本，也不是槽名**（槽名在父级 `Modules` map 的键，值为 `ModernWarfareStrategicTeamInviteMode`）。
- **全库值分布**：仅 1 个实例、1 个值：TableString 索引 **29620** → **`ModernWarfareStrategicTeamInviteModeController`**。
- **同串复用**：无。该字符串在 everything.ndfbin 的 TableString 字段中只出现 1 次（本类）；world.ndfbin 的经理字段值与它同内容，但那是另一个文件的独立 STRG。
- **不是对象引用**：ControllerName 是内联 4 B 索引，不产生引用边；对象没有子模块／出边。
- **没有别的字段**：schema_reference、class_schema_all、真实对象三者一致——本类**没有** `InviteMode`、`EnableInvite`、`CanInvite`、`InviteList`、`TeamId`、`Description`、`Name`、`Flag`、`Icon`、`LocalisationToken`，也没有 `_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug`。
- **世界注册（不在本对象里，但相关）**：`world.ndfbin` 的 `TControllerNamesManager #0.ModernWarfareStrategicTeamInviteModeControllerName`、`TModuleNamesManager #2.ModernWarfareStrategicTeamInviteModeModuleName`、`TGameWorldDescriptor #131.Controllers[1]` → `#133`（详见 §1.2）。

**编辑注意：**

1. 编辑器显示／写入的应是字符串 `ModernWarfareStrategicTeamInviteModeController`，**不要写 `29620`**（`schema_reference.json` 的 `samples: ["29620"]` 是字符串表索引，不是值）。字符串索引是文件内表示，跨版本／重建会变。
2. **不要照抄 EXE 反射字段名**：EXE 里是 `ModernWarfareStrategicTeamInviteModeControllerName`（0x15a5bac）／`ModernWarfareStrategicTeamInviteModeModuleName`（0x15acbcc），NDF 实际值不带 `Name` 后缀；槽名也不带 `Controller`/`Module` 后缀。不要写成运行期类名 `TModernWarfareStrategicTeamInviteModeModule`。
3. 没有第二个原版值可换；改 `ControllerName` 前先克隆，按 §9 的 MWSTI-T2 验证。未知 controller 的容错（忽略／报错／崩溃）未测。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（恰好 1 条）

| 来源对象 | 来源类 | 字段 / 槽 | → 目标 |
|---|---|---|---:|
| `#114262` | `TModularUnitDescriptor` | `Modules[3]`，键 `ModernWarfareStrategicTeamInviteMode`（字符串 29610）→ `ObjectReference(114273, 293)` | `#114273` |

- 2026-12-22 对全部 126,019 个对象的属性（含 List/Map/MapList 递归）扫描：**指向 `#114273` 的 ObjectReference 仅此 1 条**。0 条来自 `TModuleSelector.Default`／`TModuleSelectorFilter.Descriptor` 或其他类。
- 上游：`TModernWarfareUniteDescriptorConstantes #114259.ModernWarfareStrategicTeamDescriptor → #114262`（`#114259` unique、top-level、0 NDF 入边）。再往上没有 NDF 边（引擎按常量类单例读取；与 `TModularUnitDescriptor`、`TAllianceDescriptionModuleDescriptor` 深档同结论；不要因 0 入边删它）。
- 同类的其他对象没有——本类只有 1 个实例。

### 4.2 出边 / 共享

- **出边 0 条**：唯一属性 `ControllerName` 是内联 TableString；无 ObjectReference、无子模块、无 selector。闭包只有 `#114273` 自己。
- **不共享**：`#114273` 只有 1 个宿主（`#114262`）、1 条入边。与 `TLinkAllianceModuleDescriptor #114254`（被 `#114244`、`#114262` 两宿主共享）不同。改 `#114273` 只影响 Army General 战略队伍模板；仍建议先 clone 保留原版。
- **字符串表使用**：`#29620 'ModernWarfareStrategicTeamInviteModeController'` 在 everything 中只出现 1 次（`#114273.ControllerName`）；`#29610 'ModernWarfareStrategicTeamInviteMode'` 只出现 1 次（`#114262.Modules[3]` 键）；`#29611 'WargameStrategicTeamUnitDescriptor'` 只出现 1 次（`#114262._ShortDatabaseName`）。全库 STRG 中带 `invite`（不分大小写）的只有 29610 与 29620 两条；TRAN 里没有。类名本身在 CLAS，不在 STRG。
- **“模板级共享”**：`#114262` 是全局唯一模板，由 0 入边的常量单例 `#114259` 持有。所有 Army General 战略队伍实例都从这张模板来，所以在本对象上原地改动的影响面是该模式全部队伍（如果它确实被实例化/读取）。

### 4.3 T-34 可达性

**不可达（0 条路径）。** `T-34-85M #19914` 的 BFS 闭包 = 295 对象，与本类闭包（1 对象）交集 0，与宿主 `#114262` 的闭包（8 对象／7 类）交集也 0。`T-34` 的 `Modules` 没有 `ModernWarfareStrategicTeamInviteMode` 槽，也没有任何 `TModularUnitDescriptor` 祖先。不要把这 4 个 `TModularUnitDescriptor` 挂进 `TUniteAuSolDescriptor`／`TUniteDescriptor`，也不要把本类挂进经典 Team / Alliance 宿主。

## 5. 同族与易混类

| 类 | class_id / prop | 对象 | 宿主·槽 | ControllerName |
|---|---|---|---|---|
| **本类** `TModernWarfareStrategicTeamInviteModeModuleDescriptor` | 293 / 1622 | `#114273` | `#114262.Modules[3]` `ModernWarfareStrategicTeamInviteMode` | `ModernWarfareStrategicTeamInviteModeController` (29620) |
| `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` | 292 / 1621 | `#114272` | `#114262.Modules[2]` `TeamDescription` | `TeamDescriptionController` (29595) |
| `TTeamStrategicActionModuleDescriptor` | 291 / 1620 | `#114270` | `#114262.Modules[0]` `TeamStrategicActionModule` | `TeamStrategicActionController` (29618) |
| `TTeamCurrencyManagerModuleDescriptor` | 280 / 1597 | `#114248`、`#114271` | `#114244.Modules[1]`、`#114262.Modules[1]` | 分别 `TeamCurrencyManagerController` (29590) / `StrategicTeamCurrencyManagerController` (29619) |
| `TLinkAllianceModuleDescriptor` | 286 / 1607 | `#114254` | `#114244.Modules[7]` + `#114262.Modules[4]`（共享） | `LinkAllianceController` (29596) |
| `TWargameTacticalBattleTeamDescriptionModuleDescriptor` | 285 / 1606 | `#114253` | `#114244.Modules[6]` `TeamDescription` | `TeamDescriptionController` (29595) |
| `TAllianceDescriptionModuleDescriptor` | 287 / 1608 | `#114255` | `#114245.Modules[0]` `AllianceDescription` | `AllianceDescriptionController` (29597) |
| `TStrategicAllianceDescriptionModuleDescriptor` | 294 / 1623 | `#114274` | `#114263.Modules[0]` `StrategicAllianceDescription` | `AllianceDescriptionController` (29597) |

- **本类独一份**：全库 375 类里只有它名字带 `InviteMode`；没有任何其它类使用 `ModernWarfareStrategicTeamInviteModeController`。也没有 selector／filter／第二个同 controller 的对象作对照。
- **同宿主 ≠ 同族**：同宿主 5 个模块里，`TTeamStrategicActionModuleDescriptor` 的 RTTI 有 `TTeamStrategicActionModule`（无 IATo3D<ModuleData> 命名）、`TLinkAlliance` 有 `TUnitAllianceModuleData`，而本类有专属的 `TModernWarfareStrategicTeamInviteModeModuleData`。不要因为它们同挂在 #114262 就把行为混起来。
- **EXE 有而 NDF 没有**：`TModernWarfareStrategicTeamInviteModeModule`、`...ModuleData`、`TCommonGameplayUnitModuleIATo3D<...>` 只是 EXE RTTI／运行期名；NDF CLAS 375 类中**没有**这些类。不要在 NDF 里引用未声明类，也不要照抄它们当 ControllerName。
- 经典／战略对照：`#114243`（`TUniteDescriptorConstantes`，3 字段，闭包 37 对象／20 类）→ `#114244`／`#114245`；`#114259`（`TModernWarfareUniteDescriptorConstantes`，6 字段，闭包 30 对象／21 类）→ `#114262`／`#114263`。**本类只出现在后者的 Team 分支**；Alliance 的两个宿主都只有 1 个 Description 槽。

## 6. 怎么用 / 怎么改

1. **定位入口**：`TModernWarfareUniteDescriptorConstantes #114259` → `ModernWarfareStrategicTeamDescriptor` → `TModularUnitDescriptor #114262` → `Modules[3] {ModernWarfareStrategicTeamInviteMode}` → `#114273`。正常单位的 `TUniteAuSolDescriptor`／`TUniteDescriptor` 不走这条链；`T-34-85M #19914` 到不了。
2. **先认清对象边界**：本类只有 `ControllerName`，没有邀请开关／名单／文本字段。想开关“邀请模式”，改这个对象没有可改的布尔项；只能结构性地删槽／留槽／换 controller（后果未测）。
3. **唯一的可编辑字段**：`ControllerName`，原版值 `ModernWarfareStrategicTeamInviteModeController`（字符串 29620）。要换实现就写**完整字符串名**；不要写索引 `29620`，不要写 EXE 字段名（带 `Name` 后缀），也不要写运行期类名。
4. **保持接线形状**：宿主 `Modules` 是单键 `T_MAP`；`#114262.Modules[3]` 的键是 `ModernWarfareStrategicTeamInviteMode`（字符串 29610），值是 `ObjectReference(114273, 293)`。不要改成 `TModuleSelector`（本类没有 `Selection`/`Default`），不要把键改成 controller 名或类名——除非做槽名实验（MWSTI-T3）。
5. **克隆／共享**：本类无对象共享（1 入边）。常规做法是先克隆 `#114273` 得新对象（保持 1 个 `ControllerName` 字段、top=False），再让宿主指向 clone；保留原版作对照。改原版影响 Army General 战略队伍模板（所有队伍）。
6. **给别的 `TModularUnitDescriptor` 加同款**：克隆 `#114273`，在宿主 `Modules` 追加 `{'ModernWarfareStrategicTeamInviteMode'→clone}`。但**先看 world 注册**：`world.ndfbin` 的 WorldIndex=4 世界 #131 的控制器表里才有这个 controller；经典 Team 的 WorldIndex=2 世界 #63、Alliance 的 WorldIndex=3 世界 #76 没有它。跨宿主／跨世界能否生效未测（MWSTI-T4）；若真要跨世界，需要同时改 world.ndfbin（不在本轮文件范围）。
7. **克隆整个 `#114262` 链**：要同时保留 4 个宿主属性（`DescriptorId` 新 16 B 唯一值、`Modules`、`WorldIndex=4`、`_ShortDatabaseName` 新唯一名）、其余 4 个模块及其 piggy bank 子对象。**本类不是 top-level，也没有 `_ShortDatabaseName`/`DescriptorId`，不要给它补**。新的战略队伍描述符怎么让引擎实例化（改 `#114259` 常量字段／`_modular_unit.GetFromDescriptorId`）属 `TModularUnitDescriptor` 档的开放问题。
8. **核对**：`class_id=293`；`ControllerName='ModernWarfareStrategicTeamInviteModeController'`；`#114262.Modules[3]` 的键 `ModernWarfareStrategicTeamInviteMode` 指向 `#114273`；不在 TOPO；对象 0 出边。动 `#114262`/`#114259` 前备份，只改一次性副本。

## 7. 坑

1. **名不副实**：类名有 `InviteMode`，但全部声明属性只有 `ControllerName`；没有 `InviteMode`/`EnableInvite`/`CanInvite`/`InviteList`/`TeamId`/文本/token。不要凭空给对象补这些属性。
2. **同宿主 5 个模块别混**：`Modules[0]` TeamStrategicAction→`#114270`；`[1]` TeamCurrencyManagerModule→`#114271`；`[2]` TeamDescription→`#114272`；`[3]` 本类 `#114273`；`[4]` LinkAlliance→`#114254`（与 `#114244` 共享）。按槽键取，不要写死 index。
3. **四种写法不能互写**：槽名/模块名 `ModernWarfareStrategicTeamInviteMode`；ControllerName 值 `ModernWarfareStrategicTeamInviteModeController`；EXE 字段名 `ModernWarfareStrategicTeamInviteModeControllerName` / `ModernWarfareStrategicTeamInviteModeModuleName`。
4. **`samples: ["29620"]` 是索引不是值**：编辑器应显示／写 `ModernWarfareStrategicTeamInviteModeController`。不要把索引当字符串写进 NDF。
5. **不是 top-level**：`#114273` 不在 TOPO；它是 `#114262` 的嵌套模块对象。克隆／导出不要把它变成 top-level，也不要为它补 `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug`。
6. **不是普通单位模块**：`T-34-85M #19914` 闭包 295 对象与本类／宿主闭包交集 0；`TUniteAuSolDescriptor`/`TUniteDescriptor` 都不引用它。不要挂进可部署单位的 `Modules` 期待生效。
7. **不在 Alliance 宿主里**：`#114245`/`#114263` 的 Modules 只有 AllianceDescription 一条；本类不是“联盟级邀请”。
8. **0 条 ObjectReference 出边、闭包=自身**：没有子模块、没有 `TModuleSelector` 包它、0 条 selector→本类。不要按 `TModuleSelector` 的 `Selection`/`Default` 结构克隆。
9. **对象不共享，但会影响全局模板**：1 对象/1 入边；然而 `#114262` 是 Army General 战略队伍的全局唯一模板（常量单例引用），改 `#114273` 会影响该模式所有队伍；先克隆。
10. **控制器注册在 `world.ndfbin`，不在 everything**：世界 `#131`（WorldIndex=4）才有 `ModernWarfareStrategicTeamInviteModeController`；world `#63`/`#76` 等其它世界没有。只改 everything 的 ControllerName 而不动 world 注册可能被忽略/报错；跨世界复制前先看注册。
11. **EXE 反射字段带后缀**：`ModernWarfareStrategicTeamInviteModeControllerName`（0x15a5bac）、`ModernWarfareStrategicTeamInviteModeModuleName`（0x15acbcc）；NDF 值不带 `Name`。不要写成 `...ControllerName`、`...Module` 或运行期类名 `TModernWarfareStrategicTeamInviteModeModule`。
12. **`NeedUnitIds` 缺失**：世界描述符 `#133` 只有 `NeedIndexedModules=True`，是 WorldIndex=4 的 5 个 controller 中唯一没有 `NeedUnitIds` 的；这两个标志的含义未在数据层定义，不能据此断言它“更轻”或“不需要单位”。
13. **别把 UI 的 Invite 当证据**：本地化/EXE 里大量 `Invite` 串属于好友/在线 Team 邀请（`TInviteTeamWindow`、`TUIWargame2CheckerModuleInviteTeam`、`TNetworkMessageOnInviteReceived` 等）；没有一条能证明它们与本模块相关。`STRATEGIC LOBBY`/host 文案也没有被 NDF 引用。
14. **`WorldIndex=4` 不是唯一键/序号**：全库只有 `#114262` 一个对象写 4；别把它和 WorldIndex=3 的联盟或 WorldIndex=2 的经典队伍套错。`#114262` 的 `_ShortDatabaseName` 叫 `WargameStrategicTeamUnitDescriptor`（不是 controller 那套 ModernWarfare 前缀）。
15. **仅 1 个实例、无回退样本**：删掉或清空 `ControllerName`、改槽名的后果未知；可能被判为“无模块”、报未知 controller、报错或崩溃。先在一次性副本验证（MWSTI-T1/T2/T3）。
16. **编号会随构建变**：class_id（293）、prop_id（1622）、string index（29620／29610／29611）都是本文文件二进制内编号；工具应按类名／属性名／字符串名解析。

## 8. 证据

- **全量复算**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象／375 类／1,996 属性／30,362 STRG／16,219 TRAN／30,258 top-level），2026-12-22 用 `core/ndf.py` 只读重算。本类 class_id=293；对象 1 个（`#114273`，top=False，OBJE offset 0x1088d95=17,337,749，20 B）；声明属性 1 个 `ControllerName`（prop 1622，TableString，4 B，值偏移 17,337,761，索引 29620）；填充 1/1；无未知 prop。
- **原始字节**：`25 01 00 00 | 56 06 00 00 | 07 00 00 00 | b4 73 00 00 | ab ab ab ab`（class 293、prop 1622、type 7、STRG 29620、END）；下一对象 `#114274` 从 17,337,769 开始（class 294 / prop 1623 / STRG 29597）。
- **字符串**：`#29620='ModernWarfareStrategicTeamInviteModeController'` 1 次（`#114273.ControllerName`）；`#29610='ModernWarfareStrategicTeamInviteMode'` 1 次（`#114262.Modules[3]` 键）；`#29611='WargameStrategicTeamUnitDescriptor'` 1 次（`#114262._ShortDatabaseName`）。全库 STRG 中含 `invite`（不分大小写）的只有 29610/29620 两条，TRAN 中无。类名不在 STRG（在 CLAS）。
- **入边**：全部 126,019 对象的所有属性（含 List/Map/MapList 递归）扫描 → 指向 `#114273` 的 ObjectReference 只有 1 条：`TModularUnitDescriptor #114262.Modules[3]` 的 `{'ModernWarfareStrategicTeamInviteMode'→ObjectReference(114273,293)}`。0 条来自 selector／其他类。
- **出边／闭包**：0 条出边；`#114273` 闭包 = 1 对象／1 类。宿主 `#114262` 闭包 = 8 对象／7 类（`#114262`,`#114270`,`#114271`,`#114275`,`#114276`,`#114272`,`#114273`,`#114254`）；`#114259` 闭包 = 30 对象／21 类；`#114243` 闭包 = 37 对象／20 类。T-34-85M `#19914` 闭包 = 295 对象；与本类／宿主闭包交集 0。
- **宿主 `#114262`**：TModularUnitDescriptor，top=True，offset 0x1088ae2=17,337,058；4 属性全填（DescriptorId 16 B `00000000000000000000000033000000`／u32 `[0,0,0,51]`；Modules len=5；WorldIndex=4；`_ShortDatabaseName='WargameStrategicTeamUnitDescriptor'`）。入边仅 `#114259.ModernWarfareStrategicTeamDescriptor` 1 条。
- **上游 `#114259`**：TModernWarfareUniteDescriptorConstantes 唯一实例（class 290），top=True，0 条 NDF 入边，6 字段全填（见 §2.2）；4 个 `TUniteDescriptor` 字段之外还有 `#114262` 与 `#114263`。
- **VFS 全量扫描**：2026-12-22 用 `core/game_data.GameData` 读 VFS、`ndf.Ndf(raw)` 解析 **12,093 个 `.ndfbin`**（全部成功、0 异常、9.8 s）。含本类定义/实例的只有 `pc/ndf/patchable/gfx/everything.ndfbin`（1 对象 `#114273`）。含 `ModernWarfareStrategicTeamInviteMode` 字样的只有 `everything.ndfbin` 与 `world.ndfbin`。
- **world.ndfbin**：`pc/ndf/patchable/gameplay/world.ndfbin`（4,728 B；SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`；5 类 / 137 对象 / 234 STRG / 242 props / 13 top）。`TControllerNamesManager #0` 的 `ModernWarfareStrategicTeamInviteModeControllerName=STRG[102]='ModernWarfareStrategicTeamInviteModeController'`；`TModuleNamesManager #2` 的 `ModernWarfareStrategicTeamInviteModeModuleName=STRG[229]='ModernWarfareStrategicTeamInviteMode'`；`TEugGameModuleInstanceWorldControllerDescriptor #133={Name='ModernWarfareStrategicTeamInviteModeController', NeedIndexedModules=True}`；`TGameWorldDescriptor #131={WorldIndex=4, Controllers=[132,133,134,135,136]}`，`#133` 在 index 1。
- **世界-控制器对照**：`#63`（WorldIndex=2）12 个 controller 覆盖 `#114244` 的 8 个 ControllerName（另 4 个：TechnogieController、LockableContentTeamController、TeamUnitEffectController、TechnoRegistrarController）；`#76`（WorldIndex=3）只有 AllianceDescriptionController（`#77`），对应 `#114245`/`#114263`；`#131`（WorldIndex=4）的 5 个 controller 与 `#114262` 的 5 个模块 ControllerName 集合完全相等。其它世界 `#3/#60/#78/#79/#86/#93/#97` 无本 controller。`#133` 是 WorldIndex 4 的 5 个里面唯一没有 `NeedUnitIds` 的。
- **schema 交叉**：`schema_reference.json` 条目 objects=1、ControllerName used=1/total=1/fill=1.0/samples `['29620']`/meaning `'模块控制器名'`/meaning_source `'curated'`；`class_schema_all.json` objects=1/property_count=1/ControllerName `['TableString']` occurrences=1；`archive/shelved/bigmek_data/schema/component_audit.json` details 条目 count=1/sample_ids=[114273]/prop_count=1/missing_count=0（zh_class=“现代战争模式模块描述符”仅自动直译）；`docs/UNIT_SCHEMA.md` L585 同上。
- **EXE/RTTI**：见 §1.1 与 [JSON](../../../data/modules/deep/TModernWarfareStrategicTeamInviteModeModuleDescriptor.json) 的 `exe_evidence`：类名 file 0x15c4f30；controller 字段串 0x15a5bac；module 字段串 0x15acbcc；xref `0xcad403` / `0xa841bb` / `0xb1d8df`；factory `0xcad3a0`→ctor `0xcaefb0`→vtable `0x19c5a84`（0x18 B）；RTTI L8688–8690、L14062；运行期 module vtable `0x19c5ad4`（ctor `0xcaa180`）。
- **社区/旧档**：`archive/research` 下 207 个 md/txt/json grep `InviteMode`、`StrategicTeamInvite`、`TModularUnitDescriptor`、`StrategicTeam`、`ModularUnit` → 0 命中；旧浅层 `00-overview.md`、`05-identity-logic.md`、`06-misc.md`、`UNIT_AUTHORING_GUIDE.md` 0 命中；只有 `DEEP_COVERAGE.md` L8/L328/L350 的队列行与 `UNIT_SCHEMA.md` L585 的计数行。Web 检索（2026-12-22）无相关公开资料，未采信任何外部断言。
- **本地化**：`schema_audit.load_dic_index(g,'us')`（11992 条）里存在 `STRATEGIC LOBBY`（454183890626110243）、`Only the host player can validate orders at the strategical level.`（527648358143157463）、`You have received an invitation to join team [%1]`（107493828653783）等串；这些 hash 在 12,093 个 ndfbin 的对象里**没有被 LocalisationHash 引用**（扫描 0 命中）。只是背景，不作结论。
- **运行期**：仅命名 + 结构化世界注册 + RTTI（Module/ModuleData/IATo3D）推断；**本轮未启动游戏、未执行任何实验；`tests` 全部 `not_run`**。

## 9. 实验规格（全部 `not_run`，待 lead 统一测试通道执行）

| id | 内容 | 判读 |
|---|---|---|
| **MWSTI-T1** | 一次性副本中删除 `#114262.Modules[3]`（`ModernWarfareStrategicTeamInviteMode→#114273`），其余 4 模块与字段不动；跑原版对照。进入 Army General 任一战役（如 Busan Pocket / Second Korean War），观察日志、选战役/开局/回合结算/存档、所有与 invitation/team 相关的界面。 | 一切正常但某邀请入口/行为消失 → 可选 UI/邀请装配；无法开局/报错/崩溃 → 必需项。不外推到其它 4 个模块。 |
| **MWSTI-T2** | 克隆 `#114273`，仅改 `ControllerName`：A→`TeamDescriptionController`（29595）；B→`LinkAllianceController`（29596）；C→`BogusInviteModeController`（新串）；另测清空/删除 ControllerName（若编辑器允许）。只让 `#114262.Modules[3]` 指 clone。启动 Army General。 | A/B 出现他功能行为或报错 → ControllerName 是实际分派键且按名查实现；C 被忽略/日志报未知/崩溃 → 界定合法值域；空值验证是否必填。 |
| **MWSTI-T3** | A：只改 `#114262.Modules[3]` 的 map 键 `ModernWarfareStrategicTeamInviteMode` 为 `X`（值仍 `#114273`）；B：改成 `ModernWarfareStrategicTeamInviteModeController`（误把 controller 当槽名）；C：克隆并追加第二个同键槽。分别启动 Army General。 | A 若被忽略 → 槽名参与分派/按 module name 查表（`TModuleNamesManager` 确有 `ModernWarfareStrategicTeamInviteModeModuleName`）；A 正常 → 槽名只是组织标签；C 测重复槽容错。 |
| **MWSTI-T4** | A：把 `#114273` clone 追加到经典队伍 `#114244`（WorldIndex=2）或联盟 `#114263`（WorldIndex=3）的 Modules（键 `ModernWarfareStrategicTeamInviteMode`），world.ndfbin 不动；B：只在 `#114262` 上把槽值换成 `#114272`（TeamDescription）的 clone 或 `#114254` 的 clone。分别启动经典 Wargame 遭遇战与 Army General。 | 预期 world #63/#76 的控制器表没有该 controller，A 大概不会被实例化或被忽略（也可能报错）→ 反证“world controller 表是白名单”；B 判读是否可按 controller 任意换实现。 |
| **MWSTI-T5** | 在 Army General 战役里记录是否有 Invite/邀请界面、按钮、提示；用只读调试器/日志确认进入战役时是否实例化 `TModernWarfareStrategicTeamInviteModeModule`、是否读取 `TModernWarfareStrategicTeamInviteModeModuleData`；记录其字段与读取的全局/会话状态。可结合本地化 `STRATEGIC LOBBY`（hash 454183890626110243）与 host 文案（527648358143157463）看是否在任何 UI 出现。 | 若有 invite 逻辑/UI → 定位功能；若实例化但无可观察效果 → 可能是残留/占位/预留模块；若无实例 → 类描述符存在但运行期未用。 |
| **MWSTI-T6** | 克隆 `#114273` 得新对象（同 class/同 ControllerName），把 `#114262.Modules[3]` 的 ObjectReference 改指 clone；启动 Army General，核对行为与原版一致、原版对象不再被引用；检查 clone 的 top 标志（应保持 false，勿进 TOPO）；核对 world #131 是按 controller 名而非对象 id 注册（预期 clone 可用）。 | 验证模块完全由 `#114262` 的引用驱动、可复制；若 clone 无效则说明还有按对象 id 的隐藏注册（需重估）。 |

## 10. 未决问题

1. **InviteMode 到底做什么**：邀请玩家、邀请队伍/联盟、邀请某国参战，还是 Army General 的某个 UI 模式？没有任何参数/文本字段，本地化也没有 `InviteMode` 相关串；需 MWSTI-T5。
2. **运行时类的内容**：`TModernWarfareStrategicTeamInviteModeModule` / `TCommonGameplayUnitModuleIATo3D<TModernWarfareStrategicTeamInviteModeModuleData>` / `TModernWarfareStrategicTeamInviteModeModuleData` 各有哪些字段与方法？目前只有 RTTI 名字，没有反汇编/实测；它们是否读某个全局邀请状态？
3. **战略 lobby 的本地化**：为什么有 `STRATEGIC LOBBY`（454183890626110243）与 `Only the host player can validate orders at the strategical level.`（527648358143157463）这种暗示多人/主机战略层的文本，但公开资料（Steam 讨论等）说 Red Dragon 的 Army General 不能多人/co-op？是不是被砍掉的功能残留？与本模块的 InviteMode 有关吗？这些 hash 没有被任何 NDF 对象引用（全 VFS 扫描 0 命中）。
4. **与在线 Team 邀请的关系**：Wargame Red Dragon 在线系统的 Team 邀请（`You have received an invitation to join team [%1]`、队长/成员串、`TInviteTeamWindow` 等）与战略队伍的 InviteMode 是否同一套？从命名看并不相同（一个在 online UI，一个是 strategic team 模块），未证明。
5. **必需性**：删除 `#114273` 槽或清空 `ControllerName` 会不会导致 Army General 无法开局/存档/报错，还是被静默忽略？原版只有 1 个实例、无回退样本（MWSTI-T1/T2）。
6. **ControllerName 的解析顺序**：引擎按名字、按类、按槽名还是按 WorldIndex 分派？换成另一个已注册 controller（如 `TeamDescriptionController`）会复用它的实现吗？未知（MWSTI-T2）。
7. **槽名是否硬绑定**：`ModernWarfareStrategicTeamInviteMode` 与 `TModuleNamesManager #2.ModernWarfareStrategicTeamInviteModeModuleName` 是否硬绑定？换槽名/加未知槽的容错未知（MWSTI-T3）。
8. **World 控制器描述符标志**：`#133` 只有 `NeedIndexedModules=True`、没有 `NeedUnitIds`（同世界其它 4 个 controller 都有 `NeedUnitIds`）；这两个标志到底控制什么？是否说明 InviteMode 模块不按 unit id 建索引？
9. **跨世界可用性**：能否把本模块挂到经典队伍 `#114244`（WorldIndex=2）或联盟 `#114245`/`#114263`（WorldIndex=3）？world #63/#76 的控制器表没有这个 controller；是否必须同时改 world.ndfbin 才能生效？未测（MWSTI-T4）。
10. **WorldIndex→世界表 的机制**：WorldIndex=4 只有 `#114262` 一个对象写，且其 5 个 controller 与 `TGameWorldDescriptor #131` 完全对应——这是强证据，但运行时是否真按 WorldIndex 查表尚未用调试器证实；`#3`（无 WorldIndex、56 controller）与其它世界的用途也未明。
11. **用例范围**：本模块是不是 Army General 战役必选项 / 是否只在某个战役/剧本里用到？全库只有这一条模板（无 per-campaign 变体），看不出用例。
12. **命名差异**：`ModernWarfare` 前缀与宿主短名 `WargameStrategicTeamUnitDescriptor` 的差异（host 用 Wargame、controller 用 ModernWarfare）是否只是历史命名？不影响数据，但可能说明这两套 team 模板分属不同代码时代。
13. **其它版本/文件**：已扫安装版 VFS 12,093 个 ndfbin：只有 everything.ndfbin 1 个实例；`data/orig` 的 EXE 也可能对应不同版本，未比对各版本；world/menu 等已含在 VFS 扫描内。
14. **运行期动态途径**：是否有 Lua / 存档 / 场景动态创建或修改该模块的途径？静态 NDF 中没有；未查运行期。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（L27–51，深度档案字段标准）
- `data/reports/schema_reference.json` → `TModernWarfareStrategicTeamInviteModeModuleDescriptor`（objects=1；ControllerName TableString, used=1/total=1, fill=1.0, samples=['29620']）；相邻 TModularUnitDescriptor / TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor 条目
- `data/schema/unit_schema/class_schema_all.json` → 本类（objects=1, property_count=1, ControllerName types=['TableString'], occurrences=1）
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 6B829A65…9DC2C8；126,019 对象／375 类／1,996 属性）：`core/ndf.py` 只读全量复算
- `pc/ndf/patchable/gameplay/world.ndfbin`（VFS，4,728 B；SHA-256 22FF6498…EBEC7E）：2026-12-22 `core/game_data.GameData` + `ndf.Ndf(raw)` 只读解析（TControllerNamesManager #0、TModuleNamesManager #2、TEugGameModuleInstanceWorldControllerDescriptor #133、TGameWorldDescriptor #131/#63/#76）
- `docs/UNIT_SCHEMA.md` L585（本类 1 实例／1 属性 ControllerName）；L447（TModularUnitDescriptor 4 实例 4 属性）；L582（TModernWarfareUniteDescriptorConstantes 6 字段）；L584（TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor）
- `docs/NDF_DATA_GRAMMAR.md` L229–248（Modules 的 MapList 键→值与直挂模块描述符两种形态）
- `docs/modules/deep/TModularUnitDescriptor.md` L62、L99（`#114262.Modules[3]` → `#114273`）、L190（12/12 controller 命中的 `ModernWarfareStrategicTeamInviteModeController`）、L249（真实行为未测）；`TModularUnitDescriptor.json`（batch26）
- `docs/modules/deep/TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.md` L38、L55、L111、L161；同名 JSON（batch39）
- `docs/modules/deep/TAllianceDescriptionModuleDescriptor.md` / `.json`（batch32，同构 controller-only 深档；含 `#114274` 的对比）
- `docs/modules/deep/TLinkAllianceModuleDescriptor.md` L53–54、L61（`#114262` 的模块图与 WorldIndex=4 宿主）；同名 JSON
- `docs/modules/deep/TTeamCurrencyManagerModuleDescriptor.json`（同宿主 `#114262` 的 `#114271`；VFS 全量扫描先例）
- `docs/modules/deep/TLinkToDistrictModuleDescriptor.md` L80、L179（world.ndfbin 的 TGameWorldDescriptor / TEugGameModuleInstanceWorldControllerDescriptor 先例）
- `archive/shelved/reverse_engineering/re_rtti.txt` L8688–8690、L14062（本类 RTTI 族）；L6820–6821、L7311–7312（TControllerNamesManager / TModuleNamesManager）
- `archive/shelved/reverse_engineering/re_xrefs.pkl`（VA→xref 索引：`0x19c5b30←0xcad403`、`0x19a67ac←0xa841bb`、`0x19ad7cc←0xb1d8df`）
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 FE70E785…B50482ECDE）：只读 ASCII 串扫描 + capstone 反汇编（0xcad3a0 / 0xcaefb0 / 0xcaa180 / 0xa841bb / 0xb1d8df 等）
- `archive/shelved/bigmek_data/schema/component_audit.json` → details 条目（count=1, sample_ids=[114273], prop_count=1, documented_props=1, missing_count=0；zh_class 仅自动直译）
- `docs/modules/DEEP_COVERAGE.md` L8/L328/L350（本类 queue/researching 行，无论文）；`docs/modules/00-overview.md`、`05-identity-logic.md`、`06-misc.md`、`docs/UNIT_AUTHORING_GUIDE.md` grep `InviteMode` / `StrategicTeam` → 0 命中
- 社区检索：`archive/research`（207 个 md/txt/json）grep `InviteMode`、`StrategicTeamInvite`、`TModularUnitDescriptor`、`StrategicTeam`、`ModularUnit` → 0 命中
- Web（2026-12-22）检索 “Wargame Red Dragon Army General multiplayer invite team”、“Wargame Red Dragon Army General co-op”、“TModernWarfareStrategicTeamInviteModeModuleDescriptor” 等 → 无直接资料；只有 Steam/论坛关于 Red Dragon Army General 无多人/co-op 的讨论，未作为语义断言
- 本地化：`core/schema_audit.load_dic_index(g,'us')`（11992 条）中的 `STRATEGIC LOBBY`（454183890626110243）、`Only the host player can validate orders at the strategical level.`（527648358143157463）、`You have received an invitation to join team [%1]`（107493828653783）；这些 hash 在 12,093 个 ndfbin 的对象里无 LocalisationHash 引用（扫描 0 命中）
