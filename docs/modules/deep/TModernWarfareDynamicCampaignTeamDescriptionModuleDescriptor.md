# TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor — Army General 战略队伍的 TeamDescription 控制器模块

> **状态**：`needs_test` · **置信度**：`推测`（结构／计数／引用 = 确定；运行期语义 = 推测）
> **档案**：[TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.json](../../../data/modules/deep/TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.json) · 2026-12-22 · `deep-dyncampaignteamdesc`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；另对 `data/orig/WarGame3.exe.orig`（30,103,040 B）做只读字节串/RTTI 检查。**本轮不启动游戏，`tests` 全部 `not_run`。**

## 0. 一句话

**名字叫“队伍描述”，对象里却没有任何描述文字。** 这是 Army General（ModernWarfare）战略队伍模板 `TModularUnitDescriptor #114262`（`WargameStrategicTeamUnitDescriptor`）的 `Modules[2]{TeamDescription}` 直挂的唯一模块：全类只声明 `ControllerName='TeamDescriptionController'`。它的作用是把这个战略队伍接到运行时的 TeamDescription 子系统（RTTI：`TModernWarfareDynamicCampaignTeamDescriptionModule` / `...Logic` / `...IATo3D`）；队伍名称／描述／旗帜等若有，不在这个 NDF 对象里。

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **1**：`#114272`（class_id 292，top=False，OBJE offset `0x1088d81`） |
| 类计数排名 | 232 / 375（与另外 143 个单实例类并列） |
| 声明属性 | **1**：`ControllerName`（prop 1621，TableString，1/1） |
| 填充 | 1/1（100%）；未知 prop 0 |
| ControllerName | 索引 **29595** → `TeamDescriptionController` |
| 入边 | **1**：`#114262.Modules[2]{TeamDescription}` → `#114272` |
| 出边 | 0 条 ObjectReference；闭包 = 自身（1 对象／1 类） |
| 共享 | **无对象共享**（1 对象、1 入边）；仅字符串与 `#114253` 共用 |
| T-34-85M `#19914` 可达 | **0** |

## 1. 它做什么 / 它在哪

`TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` 是 `TModuleDescriptor` 家族里的 **controller-only 模块描述符**：NDF 对象没有 DescriptorId／短名，只有类身份 + 唯一一个 `ControllerName`，没有任何数字、文本、引用或子模块参数。

它位于 **Army General 战略队伍**这条链上（不是普通可部署单位，也不是经典 Wargame 联盟）：

```text
TModernWarfareUniteDescriptorConstantes #114259 (唯一实例, top-level, 0 条 NDF 入边)
└─ ModernWarfareStrategicTeamDescriptor → TModularUnitDescriptor #114262  "WargameStrategicTeamUnitDescriptor"  WorldIndex=4
     ├─ Modules[0] {TeamStrategicActionModule  → TTeamStrategicActionModuleDescriptor #114270}  "TeamStrategicActionController"
     ├─ Modules[1] {TeamCurrencyManagerModule → TTeamCurrencyManagerModuleDescriptor #114271}  "StrategicTeamCurrencyManagerController"
     │                                                         └─ PiggyBanks [TPiggyBankDescriptor #114275, #114276]
     ├─ Modules[2] {TeamDescription            → TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272}  ← 本类
     │                                                         └─ ControllerName = "TeamDescriptionController"（字符串 29595）
     │                                                              └─ 0 条 ObjectReference 出边；闭包 = 自身
     ├─ Modules[3] {ModernWarfareStrategicTeamInviteMode → TModernWarfareStrategicTeamInviteModeModuleDescriptor #114273}  "ModernWarfareStrategicTeamInviteModeController"
     └─ Modules[4] {LinkAlliance               → TLinkAllianceModuleDescriptor #114254}  "LinkAllianceController"（与 #114244 共享）

对照（不是本类）：
TUniteDescriptorConstantes #114243 (唯一实例, top-level, 0 条 NDF 入边)
├─ TeamUnitDescriptor    → TModularUnitDescriptor #114244  "WargameTeamUnitDescriptor"        WorldIndex=2, 8 个模块
│     └─ Modules[6] {TeamDescription → TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253}  ← 同 ControllerName 29595，不同类
└─ AllianceUnitDescriptor → TModularUnitDescriptor #114245  "WargameAllianceUnitDescriptor"    WorldIndex=3
      └─ Modules[0] {AllianceDescription → TAllianceDescriptionModuleDescriptor #114255}  "AllianceDescriptionController"

TModernWarfareUniteDescriptorConstantes #114259
└─ ModernWarfareStrategicAllianceDescriptor → TModularUnitDescriptor #114263  "WargameStrategicAllianceUnitDescriptor"  WorldIndex=3
      └─ Modules[0] {StrategicAllianceDescription → TStrategicAllianceDescriptionModuleDescriptor #114274}  "AllianceDescriptionController"
```

- 宿主 `#114262`：`_ShortDatabaseName='WargameStrategicTeamUnitDescriptor'`、`WorldIndex=4`、`DescriptorId` 16 B = `00000000000000000000000033000000`（4×LE u32 `[0,0,0,51]`），4 个属性全填，top-level。`TModularUnitDescriptor` 深档把它定位为**战略／Army General（ModernWarfare）的 Team 层**。这一层级判读来自命名 + 常数单例字段 + WorldIndex 分布，是强推断。
- 上游 `#114259` 是 **`TModernWarfareUniteDescriptorConstantes` 唯一实例**，top-level、0 条 NDF 入边（引擎按类读常量单例，不是孤儿）；6 个字段：`UnitGhostDescriptor→#114236`、`BatimentGhostDescriptor→#114233`、`FakeTargetInGeoDBDescriptor→#114260`、`ModernWarfareVictoryPointDescriptor→#114261`、`ModernWarfareStrategicTeamDescriptor→#114262`、`ModernWarfareStrategicAllianceDescriptor→#114263`。前四个都指向 `TUniteDescriptor`。
- 从 `#114262` 出发的闭包 = **8 对象 / 7 类**：`#114262`（TModularUnitDescriptor）、`#114270`（TTeamStrategicActionModuleDescriptor）、`#114271`（TTeamCurrencyManagerModuleDescriptor）、`#114272`（本类）、`#114273`（TModernWarfareStrategicTeamInviteModeModuleDescriptor）、`#114254`（TLinkAllianceModuleDescriptor）、`#114275`/`#114276`（TPiggyBankDescriptor）。这 5 个模块里只有 `#114254` 被两个宿主共享（`#114244`、`#114262`）；本类不共享。
- 从 `#114259` 出发的闭包 = **30 对象 / 21 类**（含战略联盟一侧）。

### 1.1 名字能说明什么、不能说明什么

EXE RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）给出了一整族 TeamDescription 运行期类：

- **本类（NDF 类名）**：`TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor`（L8686）及其运行期 `TModernWarfareDynamicCampaignTeamDescriptionModule`（L8687）、`TModernWarfareDynamicCampaignTeamDescriptionIATo3D`（L14060）、`TModernWarfareDynamicCampaignTeamDescriptionLogic`（L14061）。
- **父辈／通用名**：`TDynamicCampaignTeamDescriptionModuleDescriptor`（L6919）、`TTeamDescriptionModuleDescriptor`（L6920）、`TDynamicCampaignTeamDescriptionModule`（L6921）、`TTeamDescriptionModule`（L6922）、`TDynamicCampaignTeamDescriptionIATo3D`（L6923）、`TTeamDescriptionIATo3D`（L6924）；逻辑侧 `TCommonGameplayTeamDescriptionLogic`（L13865）、`TDynamicCampaignTeamDescriptionLogic`（L13866）。
- **战术战变体**：`TWargameTacticalBattleTeamDescriptionModuleDescriptor`（L8291，NDF 有对象 `#114253`）、`TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor`（L8292，**仅 EXE，NDF 375 类里没有**）、对应的 Module / `...ModuleData` / `...IATo3D`（L8293–8294、L13993–13996）。
- **名字管理器**：`TControllerNamesManager`（L6820–6821）、`TModuleNamesManager`（L7311–7312）；EXE 的字段名 `TeamDescriptionControllerName`（0x15a54e0）、`TeamDescriptionModuleName`（0x15ac500）带 `Name` 后缀，NDF 值是去掉后缀的 `TeamDescriptionController` 和槽名 `TeamDescription`（同其它 controller 的惯例）。

由类名（`ModernWarfare`＝红龙数据里 Army General 内容的类名前缀、`DynamicCampaign`、`TeamDescription`）、宿主世界层（WorldIndex=4）、常数链和这个 RTTI 族，**推断**它承担 Army General／动态战役中战略队伍的“队伍描述”功能（把队伍描述数据或逻辑挂到队伍实例，供 UI／会话读取）。`TeamDescription` 是“团队描述”子系统在红龙里的统一命名：除本类外还有经典战术战版 `#114253` 与只在 EXE 的 ModernWarfare 战术战版。**但本类没有 Description 文本、名字、旗帜、颜色、localisation token 或图标字段；具体展示什么、在哪个界面、何时实例化，数据没有直接证据，未实测**（见 §10）。

## 2. 唯一实例与接线

### 2.1 对象本身

| 项 | 值 |
|---|---|
| 对象 id / 类 / class_id | `#114272` / `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` / **292** |
| top-level | **False**（不在 TOPO；嵌在 `#114262.Modules` 里） |
| OBJE offset | `0x1088d81` = 17,337,729 |
| 声明属性（全部） | **1 个**：`ControllerName`（prop **1621**） |
| 物理值 | TableString（类型 0x07，4 B），值偏移 17,337,741：索引 **29595** → `TeamDescriptionController` |
| 填充 | 1/1（100%）；未知 prop 0 |
| ObjectReference 出边 | 0 条；BFS 闭包 = `{#114272}`（1 对象／1 类） |
| 入边 | 1 条，仅来自 `#114262.Modules[2]` 的 map 键 `TeamDescription`（字符串索引 29580） |

原始对象只有一条属性——典型样本就是它本身：

```text
#114272  TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor  class_id=292  top=False  OBJE offset 0x1088d81
  ControllerName  TableString  idx 29595  "TeamDescriptionController"
```

### 2.2 宿主与上游

| 层级 | 对象 | 关键字段 |
|---|---|---|
| 顶层常量 | `TModernWarfareUniteDescriptorConstantes #114259` | 全库唯一实例；top-level；**0 条 NDF 入边**；6 字段全填；`ModernWarfareStrategicTeamDescriptor→#114262`（同表另有 4 个 `TUniteDescriptor` 与 `ModernWarfareStrategicAllianceDescriptor→#114263`） |
| 战略队伍宿主 | `TModularUnitDescriptor #114262` | top-level；`_ShortDatabaseName='WargameStrategicTeamUnitDescriptor'`（idx 29611）；`DescriptorId` 16 B `00000000000000000000000033000000`（u32 `[0,0,0,51]`）；`WorldIndex=4`；`Modules` 长度 **5** |
| 槽 | `Modules[2]` | 单键 map：`{'TeamDescription'（字符串 29580）→ ObjectReference(114272, 292)}` |
| 本模块 | `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272` | `ControllerName='TeamDescriptionController'`（字符串 29595） |

- 宿主 `Modules` 物理类型是 `T_LIST (17)`，每个元素是恰含 1 对的 `T_MAP (34)`（TableString → ObjectReference）；口语称 MapList。本类入边值就是模块对象引用本身，**不是 `TModuleSelector`**（全库 0 条 selector 指向本类；本类也不是 selector 的 Default/Filter）。
- `#114262` 的 4 个属性（按序列化顺序）：`DescriptorId`(1591，物理 16 B 类型 0x1a)、`Modules`(1592)、`WorldIndex`(1593)、`_ShortDatabaseName`(1594)；4/4 填充。详见 [TModularUnitDescriptor.md](TModularUnitDescriptor.md) 与同名 JSON（batch26）。
- `#114262` 只有 1 条入边（`#114259.ModernWarfareStrategicTeamDescriptor`）；`TUniteDescriptorConstantes #114243` 则是经典链的另一条常量（Team→#114244、Alliance→#114245、Group→#114246），与 `#114259` 互不引用。

### 2.3 同宿主另 4 个模块（避免只盯着 TeamDescription）

| 索引 | 槽（字符串 idx） | 对象／类 | ControllerName |
|---:|---|---|---|
| 0 | `TeamStrategicActionModule` (29609) | `TTeamStrategicActionModuleDescriptor #114270`（class 291，prop 1620） | `TeamStrategicActionController` (29618) |
| 1 | `TeamCurrencyManagerModule` (29575) | `TTeamCurrencyManagerModuleDescriptor #114271`（class 280，prop 1597）→ PiggyBanks `[#114275, #114276]` | `StrategicTeamCurrencyManagerController` (29619) |
| **2** | **`TeamDescription` (29580)** | **本类 `#114272`（class 292，prop 1621）** | **`TeamDescriptionController` (29595)** |
| 3 | `ModernWarfareStrategicTeamInviteMode` (29610) | `TModernWarfareStrategicTeamInviteModeModuleDescriptor #114273`（class 293，prop 1622） | `ModernWarfareStrategicTeamInviteModeController` (29620) |
| 4 | `LinkAlliance` (29581) | `TLinkAllianceModuleDescriptor #114254`（class 286，prop 1607；与 `#114244` 共享） | `LinkAllianceController` (29596) |

## 3. 全部声明属性（1 个）

### 3.1 `ControllerName`（prop 1621，TableString，1/1）

- **含义**：模块控制器名／**分派键**。引擎按这个名字找到运行时的 TeamDescription 模块实现；它决定 `TeamDescription` 槽由哪个 controller 的实现创建。**不是显示文本，也不是槽名**（槽名在父级 `Modules` map 的键，值为 `TeamDescription`）。
- **全库值分布**：仅 1 个实例、1 个值：TableString 索引 **29595** → **`TeamDescriptionController`**。
- **同串复用**：同一字符串（29595）还被经典战术战队伍模块 `TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253` 的 `ControllerName` 使用（全部 TableString 字段中共出现 2 次）；本类 1 次。两对象不共享，只是字符串表复用。
- **不是对象引用**：ControllerName 是内联 4 B 索引，不产生引用边；对象没有子模块／出边。
- **没有别的字段**：schema_reference、class_schema_all、真实对象三者一致——本类**没有** `Description`、`Name`、`Flag`、`FlagTexture`、`Icon`、`LocalisationToken`，也没有 `_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug`。

**编辑注意：**

1. 编辑器显示／写入的应是字符串 `TeamDescriptionController`，**不要写 `29595`**（`schema_reference.json` 的 `samples: ["29595"]` 是字符串表索引，不是值）。字符串索引是文件内表示，跨版本／重建会变。
2. **不要照抄 EXE 反射字段名**：EXE 里是 `TeamDescriptionControllerName`（0x15a54e0）／`TeamDescriptionModuleName`（0x15ac500），NDF 实际值不带 `Name` 后缀，也不带 `Module` 后缀；不要写成运行期类名 `TeamDescriptionModule` 或 `TModernWarfareDynamicCampaignTeamDescriptionModule`。
3. 没有第二个原版值可换；改 `ControllerName` 前先克隆，按 §9 的 TMWD-T2 验证。未知 controller 的容错（忽略／报错／崩溃）未测。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（恰好 1 条）

| 来源对象 | 来源类 | 字段 / 槽 | → 目标 |
|---|---|---|---:|
| `#114262` | `TModularUnitDescriptor` | `Modules[2]`，键 `TeamDescription`（字符串 29580）→ `ObjectReference(114272, 292)` | `#114272` |

- 2026-12-22 对全部 126,019 个对象的属性（含 List/Map/MapList 递归）扫描：**指向 `#114272` 的 ObjectReference 仅此 1 条**。0 条来自 `TModuleSelector.Default`／`TModuleSelectorFilter.Descriptor` 或其他类。
- 上游：`TModernWarfareUniteDescriptorConstantes #114259.ModernWarfareStrategicTeamDescriptor → #114262`（`#114259` unique、top-level、0 NDF 入边）。再往上没有 NDF 边（引擎按常量类单例读取；与 `TModularUnitDescriptor`、`TAllianceDescriptionModuleDescriptor` 深档同结论；不要因 0 入边删它）。
- 同类的其他对象没有——本类只有 1 个实例。

### 4.2 出边 / 共享

- **出边 0 条**：唯一属性 `ControllerName` 是内联 TableString；无 ObjectReference、无子模块、无 selector。闭包只有 `#114272` 自己。
- **不共享**：`#114272` 只有 1 个宿主（`#114262`）、1 条入边。与 `TLinkAllianceModuleDescriptor #114254`（被 `#114244`、`#114262` 两宿主共享）不同。改 `#114272` 只影响 Army General 战略队伍模板；仍建议先 clone 保留原版。
- **字符串表使用**：`#29595 'TeamDescriptionController'` 出现 2 次（`#114272.ControllerName`、`#114253.ControllerName`）；`#29580 'TeamDescription'` 出现 2 次（`#114244.Modules` 第 6 项键、`#114262.Modules` 第 2 项键）；`#29611 'WargameStrategicTeamUnitDescriptor'` 只出现 1 次（`#114262._ShortDatabaseName`）。类名本身在 CLAS，不在 STRG。

### 4.3 T-34 可达性

**不可达（0 条路径）。** `T-34-85M #19914` 的 BFS 闭包 = 295 对象，与本类闭包（1 对象）交集 0，与宿主 `#114262` 的闭包（8 对象／7 类）交集也 0。`T-34` 的 `Modules` 没有 `TeamDescription` 槽，也没有任何 `TModularUnitDescriptor` 祖先。不要把这 4 个 `TModularUnitDescriptor` 挂进 `TUniteAuSolDescriptor`／`TUniteDescriptor`。

## 5. 同族与易混类

| 类 | class_id / prop | 对象 | 宿主·槽 | ControllerName |
|---|---|---|---|---|
| **本类** `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` | 292 / 1621 | `#114272` | `#114262.Modules[2]` `TeamDescription` | `TeamDescriptionController` (29595) |
| `TWargameTacticalBattleTeamDescriptionModuleDescriptor` | 285 / 1606 | `#114253` | `#114244.Modules[6]` `TeamDescription` | `TeamDescriptionController` (29595) |
| `TAllianceDescriptionModuleDescriptor` | 287 / 1608 | `#114255` | `#114245.Modules[0]` `AllianceDescription` | `AllianceDescriptionController` (29597) |
| `TStrategicAllianceDescriptionModuleDescriptor` | 294 / 1623 | `#114274` | `#114263.Modules[0]` `StrategicAllianceDescription` | `AllianceDescriptionController` (29597) |
| `TLinkAllianceModuleDescriptor` | 286 / 1607 | `#114254` | `#114244.Modules[7]` + `#114262.Modules[4]`（共享） | `LinkAllianceController` (29596) |
| `TModernWarfareStrategicTeamInviteModeModuleDescriptor` | 293 / 1622 | `#114273` | `#114262.Modules[3]` | `ModernWarfareStrategicTeamInviteModeController` (29620) |
| `TTeamStrategicActionModuleDescriptor` | 291 / 1620 | `#114270` | `#114262.Modules[0]` | `TeamStrategicActionController` (29618) |
| `TTeamCurrencyManagerModuleDescriptor` | 280 / 1597 | `#114248`、`#114271` | `#114244.Modules[1]`、`#114262.Modules[1]` | 分别 `TeamCurrencyManagerController` / `StrategicTeamCurrencyManagerController` (29619) |

- **同 controller 不同类**：本类 `#114272` 与经典战术战 `#114253` 的 `ControllerName` 都是 `TeamDescriptionController`；`#114253` 宿主 `#114244`（`WargameTeamUnitDescriptor`，WorldIndex=2，DescriptorId `...32000000` = `[0,0,0,50]`，8 槽，来自 `#114243.TeamUnitDescriptor`）。两者只是 controller 字符串相同，类／宿主／模式不同。
- **同槽名不同类**：`TeamDescription`（字符串 29580）在 `#114244` 是 `#114253`（285），在 `#114262` 是 `#114272`（292）。按宿主判，不要按槽名判。
- **EXE 有而 NDF 没有**：`TDynamicCampaignTeamDescriptionModuleDescriptor`、`TTeamDescriptionModuleDescriptor`（基类名）、`TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor`、`TTeamDescriptionModule` 等只是 EXE RTTI／运行期名；NDF CLAS 375 类中**没有**这些类。不要在 NDF 里引用未声明类，也不要照抄它们当 ControllerName。
- 经典／战略对照：`#114243`（`TUniteDescriptorConstantes`，3 字段，闭包 37 对象／20 类）→ `#114244`／`#114245`；`#114259`（`TModernWarfareUniteDescriptorConstantes`，6 字段，闭包 30 对象／21 类）→ `#114262`／`#114263`。**本类只出现在后者的 Team 分支**。

## 6. 怎么用 / 怎么改

1. **定位入口**：`TModernWarfareUniteDescriptorConstantes #114259` → `ModernWarfareStrategicTeamDescriptor` → `TModularUnitDescriptor #114262` → `Modules[2] {TeamDescription}` → `#114272`。正常单位的 `TUniteAuSolDescriptor`／`TUniteDescriptor` 不走这条链；`T-34-85M #19914` 到不了。
2. **先认清对象边界**：本类只有 `ControllerName`，没有描述文字／名称／旗帜／图片字段。要改队伍描述文案、名称或旗帜，改这个对象没有可改项；这些若存在，应在运行期或其它表（未定位，§10）。
3. **唯一的可编辑字段**：`ControllerName`，原版值 `TeamDescriptionController`（字符串 29595）。要换实现就写**完整字符串名**；不要写索引 `29595`，不要写 EXE 字段名（带 `Name` 后缀），也不要写运行期类名。
4. **保持接线形状**：宿主 `Modules` 是单键 `T_MAP`；`#114262.Modules[2]` 的键是 `TeamDescription`（字符串 29580），值是 `ObjectReference(114272, 292)`。不要改成 `TModuleSelector`（本类没有 `Selection`/`Default`），不要把键改成 controller 名或类名——除非做槽名实验（TMWD-T4）。
5. **克隆／共享**：本类无对象共享（1 入边）。常规做法是先克隆 `#114272` 得新对象（保持 1 个 `ControllerName` 字段、top=False），再让宿主指向 clone；保留原版作对照。改原版只影响 Army General 战略队伍模板。
6. **给别的 `TModularUnitDescriptor` 加同款**：克隆 `#114272`，在宿主 `Modules` 追加 `{'TeamDescription'→clone}`。经典队伍 `#114244` 原版占用的是**另一个类** `#114253`（同一 controller 字符串）；跨宿主／跨模式能否互换未测（TMWD-T3），不要凭字符串相同就认定可用。
7. **克隆整个 `#114262` 链**：要同时保留 4 个宿主属性（`DescriptorId` 新 16 B 唯一值、`Modules`、`WorldIndex=4`、`_ShortDatabaseName` 新唯一名）、其余 4 个模块及其 piggy bank 子对象。**本类不是 top-level，也没有 `_ShortDatabaseName`/`DescriptorId`，不要给它补**。新的战略队伍描述符怎么让引擎实例化（改 `#114259` 常量字段／`_modular_unit.GetFromDescriptorId`）属 `TModularUnitDescriptor` 档的开放问题。
8. **核对**：`class_id=292`；`ControllerName='TeamDescriptionController'`；`#114262.Modules[2]` 的键 `TeamDescription` 指向 `#114272`；不在 TOPO；对象 0 出边。动 `#114262`/`#114259` 前备份，只改一次性副本。

## 7. 坑

1. **名不副实**：类名有 `TeamDescription`，但全部声明属性只有 `ControllerName`；没有 `Description`/`Name`/`Flag`/`Texture`/本地化 token。想改描述文本，这里无可改字段。
2. **两个 TeamDescription 类别混**：本类 `#114272`（class 292，prop 1621）挂 `#114262.Modules[2]`；`TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253`（class 285，prop 1606）挂 `#114244.Modules[6]`。两者 `ControllerName` 字符串相同（29595）但类／宿主／模式不同。
3. **同槽名不等于同对象／同类**：`TeamDescription`（29580）在 `#114244` 与 `#114262` 各出现 1 次；按宿主判。别把 `#114253`、`#114272` 或 `#114254`（LinkAlliance）混用。
4. **不是普通单位模块**：`T-34-85M #19914` 闭包 295 对象与本类／宿主闭包交集 0；`TUniteAuSolDescriptor`/`TUniteDescriptor` 都不引用它。不要挂进可部署单位的 `Modules` 期待生效。
5. **不是 top-level**：`#114272` 不在 TOPO；它是 `#114262` 的嵌套模块对象。克隆／导出不要把它变成 top-level，也不要为它补 `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug`。
6. **0 条 ObjectReference 出边、闭包=自身**：没有子模块、没有 `TModuleSelector` 包它、0 条 selector→本类。不要按 `TModuleSelector` 的 `Selection`/`Default` 结构克隆。
7. **`samples: ["29595"]` 是索引不是值**：编辑器应显示／写 `TeamDescriptionController`。不要把索引当字符串写进 NDF。
8. **EXE 反射字段带后缀**：`TeamDescriptionControllerName`（0x15a54e0）、`TeamDescriptionModuleName`（0x15ac500）；NDF 值不带 `Name`。不要改成 `TeamDescriptionControllerName`、`TeamDescriptionModule` 或运行期类名 `TModernWarfareDynamicCampaignTeamDescriptionModule`。
9. **对象不共享，字符串共用**：`#114272` 1 对象／1 入边，但字符串 29595 与 `#114253` 共用、槽名 29580 与 `#114244` 共用。改 `#114272` 只影响 Army General（战略）队伍模板；改 `#114262` 或 `#114259` 影响整条战略队伍链，先克隆。
10. **跨模式／跨宿主同类替换未测**：不能因为 controller 字符串相同就断定把 `#114272` 挂到经典 `#114244`（或反向）可用；引擎可能按 Descriptor 的具体类或 WorldIndex 选运行期模块。先按 TMWD-T3 实验。
11. **克隆 `#114262` 必须换身份**：`DescriptorId` 16 B 唯一、`_ShortDatabaseName` 唯一、`WorldIndex=4`；不要打乱 `#114259` 常量（6 字段，其中还有 4 个 `TUniteDescriptor` 及其子链）。
12. **仅 1 个实例、无回退样本**：删掉或清空 `ControllerName` 的后果未知；可能报错、被忽略或崩溃。先在一次性副本验证（TMWD-T1/T2）。
13. **不要把 EXE-only 的 `TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor` 当 NDF 类**：NDF CLAS 375 类中没有它；在对象里引用未声明类会破坏 schema／加载。
14. **编号会随构建变**：class_id（292）、prop_id（1621）、string index（29595／29580）都是本文件二进制内编号；工具应按类名／属性名／字符串名解析。

## 8. 证据

- **全量复算**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象／375 类／1,996 属性），2026-12-22 用 `core/ndf.py` 只读重算。本类 class_id=292；对象 1 个（`#114272`，top=False，OBJE offset 0x1088d81=17,337,729）；声明属性 1 个 `ControllerName`（prop 1621，TableString，4 B，值偏移 17,337,741，索引 29595）；填充 1/1；无未知 prop。
- **字符串**：`#29595='TeamDescriptionController'`（TableString 共 2 次：`#114272.ControllerName`、`#114253.ControllerName`）；`#29580='TeamDescription'` 2 次（`#114244.Modules[6]` 键、`#114262.Modules[2]` 键）；`#29611='WargameStrategicTeamUnitDescriptor'` 1 次（`#114262._ShortDatabaseName`）。类名不在 STRG（在 CLAS）。
- **入边**：全部 126,019 对象的所有属性（含 List/Map/MapList 递归）扫描 → 指向 `#114272` 的 ObjectReference 只有 1 条：`TModularUnitDescriptor #114262.Modules[2]` 的 `{'TeamDescription'→ObjectReference(114272,292)}`。0 条来自 selector／其他类。
- **出边／闭包**：0 条出边；`#114272` 闭包 = 1 对象／1 类。宿主 `#114262` 闭包 = 8 对象／7 类（`#114262`,`#114270`,`#114271`,`#114275`,`#114276`,`#114272`,`#114273`,`#114254`）；`#114259` 闭包 = 30 对象／21 类；`#114243` 闭包 = 37 对象／20 类。T-34-85M `#19914` 闭包 = 295 对象；与本类／宿主闭包交集 0。
- **宿主 `#114262`**：TModularUnitDescriptor，top=True，offset 0x1088ae2=17,337,058；4 属性全填（DescriptorId 16 B `00000000000000000000000033000000`／u32 `[0,0,0,51]`；Modules len=5；WorldIndex=4；`_ShortDatabaseName='WargameStrategicTeamUnitDescriptor'`）。入边仅 `#114259.ModernWarfareStrategicTeamDescriptor` 1 条。
- **上游 `#114259`**：TModernWarfareUniteDescriptorConstantes 唯一实例（class 290），top=True，0 条 NDF 入边，6 字段全填（见 §2.2）；4 个 `TUniteDescriptor` 字段之外还有 `#114262` 与 `#114263`。
- **对称性**：`#114253`（class 285，prop 1606）同 `ControllerName`，宿主 `#114244.Modules[6]`（`#114244` 来自 `#114243.TeamUnitDescriptor`，WorldIndex=2，DescriptorId `...[0,0,0,50]`，8 槽）；`#114255`/`#114274` 的 controller 都是 29597；`#114254` 被 2 宿主共享。
- **schema 交叉**：`schema_reference.json` 条目 objects=1、ControllerName used=1/total=1/fill=1.0/samples `['29595']`；`class_schema_all.json` objects=1/property_count=1/ControllerName `['TableString']` occurrences=1；`archive/shelved/bigmek_data/schema/component_audit.json` details 条目 count=1/sample_ids=[114272]/prop_count=1/missing_count=0；`docs/UNIT_SCHEMA.md` L584 同上。
- **EXE/RTTI**：见 §1.1 与 [JSON](../../../data/modules/deep/TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.json) 的 `exe_evidence`（类名、RTTI 族、名字管理器）；未找到文本载荷或描述 token 字段。
- **社区/旧档**：`archive/research` 下 207 个 md/txt/json grep `TeamDescription`、`TModularUnitDescriptor`、`ModularUnit`、`DynamicCampaignTeam`、`TeamDescriptionController` 全 0 命中；旧浅层 `00-overview.md`、`05-identity-logic.md`、`06-misc.md`、`UNIT_AUTHORING_GUIDE.md` 0 命中；只有 `DEEP_COVERAGE.md` L8/L325/L342 的队列行与 `UNIT_SCHEMA.md` L584 的计数行。Web 检索（2026-12-22）无相关公开资料，未采信任何外部断言。
- **运行期**：仅命名 + 宿主/世界层/常数 + RTTI 族推断；**本轮未启动游戏、未执行任何实验；`tests` 全部 `not_run`**。

## 9. 实验规格（全部 `not_run`，待 lead 统一测试通道执行）

| id | 内容 | 判读 |
|---|---|---|
| **TMWD-T1** | 一次性副本中删除 `#114262.Modules[2]`（`TeamDescription→#114272`），其余 4 模块与字段不动；跑原版对照。进入 Army General 的战役选择/开局/进行流程，观察日志、队伍信息 UI、开局/存档。 | 战役正常但队伍描述区缺失/为空 → 可选 UI 装配；加载报错/队伍无法实例化/崩溃 → 必需项。不外推到经典 `#114244/#114253`。 |
| **TMWD-T2** | 克隆 `#114272`，仅改 `ControllerName`：A→`AllianceDescriptionController`（29597）；B→`LinkAllianceController`（29596）；C→`BogusTeamDescriptionController`；另测清空/删除 ControllerName（若编辑器允许）。只让 `#114262.Modules[2]` 指 clone。启动 Army General。 | A/B 出现他功能行为或报错 → ControllerName 是实际分派键且只认特定实现；C 被忽略/日志报未知/崩溃 → 界定合法值域；空值验证是否必填。 |
| **TMWD-T3** | A：`#114244.Modules[6]` 的值 `#114253` 换成 `#114272` clone；B：`#114262.Modules[2]` 的值 `#114272` 换成 `#114253` clone；C：把 `#114272` clone 追加到 `#114245` 或 `#114263` 的 `Modules` 新槽。分别启动经典 Wargame（大厅/遭遇战）与 Army General。 | 判断引擎按 Descriptor 具体类、WorldIndex 还是只按 `TeamDescriptionController` 选运行期模块；两类是否可互换；挂到联盟层是否安全。 |
| **TMWD-T4** | A：`#114262.Modules[2]` 的键 `TeamDescription` 改成 `X` 或 `DynamicCampaignTeamDescription`（值仍 `#114272`）；B：删该键后用另一个键追加同一引用；C：保留两个都指向 `#114272` 的槽。启动 Army General。 | 确认 map 键是否参与分派（`TModuleNamesManager.TeamDescriptionModuleName` 对应值是否为 `TeamDescription`）、重复槽是否报错/覆盖。 |
| **TMWD-T5** | 在 Army General 动态战役里记录出现“队伍/阵营描述”的界面与时机（战役选择、开局简报、回合界面、聊天/载入/结算）；只用只读调试器/日志/内存确认 `TModernWarfareDynamicCampaignTeamDescriptionModule`、`...Logic`、`...IATo3D` 是否实例化及读哪些运行期数据（队名、阵营、颜色、成员/AI 状态、描述文本）。 | 若队伍实例化时创建并读某 UI 数据 → 定位为队伍信息功能；若构造即完成 → 可能占位/兼容模块。无 NDF 字段，文本来源需另找。 |
| **TMWD-T6** | 克隆 `#114272` 做 `#114272'`，以单键 map 追加到别的 `TModularUnitDescriptor` 的 Modules（如 `#114244` 换键或 `#114245/#114263`）；再克隆整个 `#114262`（新 16 B DescriptorId、新 `_ShortDatabaseName`、WorldIndex=4），把常量 `ModernWarfareStrategicTeamDescriptor` 字段指向 clone（或试用 `_modular_unit.GetFromDescriptorId`），看是否出现第二支战略队伍。 | 验证模块是否可复用/扩展、是否只能由 `#114259` 常量链进入；确认新 DescriptorId 与 MOD 模板机制。成功与否未知；先备份、只动一次性副本。 |

## 10. 未决问题

1. **TeamDescription 到底做什么**：Army General 的哪一个 UI/逻辑（战役选择、阵营/队伍信息、开局简报、载入、回合界面）？读/写队伍名字、阵营、颜色、成员/AI 状态还是描述正文？NDF 无文本字段，公开资料也查不到，需 TMWD-T5。
2. **运行时数据/实现**：RTTI 只有 `TModernWarfareDynamicCampaignTeamDescriptionModule` / `...Logic` / `...IATo3D` 的名字；成员、如何得到队伍描述数据、是否读写本地化文本，未反汇编/实测。没有 `TModernWarfareDynamicCampaignTeamDescriptionModuleData` 这个 RTTI 名（战术战变体才有 `...ModuleData`）；动态战役的数据载体是什么？
3. **一个 controller 服务多个类**：`TeamDescriptionController` 同时服务 `#114253`（经典战术战）、`#114272`（战略动态战役）以及 EXE 的 4+ 个 Module 类（`TTeamDescriptionModule`、`TDynamicCampaignTeamDescriptionModule`、`TModernWarfareDynamicCampaignTeamDescriptionModule`、`TModernWarfareTacticalBattleTeamDescriptionModule`）。运行期模块类型按 Descriptor 的类、宿主 WorldIndex（2/4）还是 controller 名称查表？未测。
4. **必需性**：删除 `#114272` 或清空 `ControllerName` 会让 Army General 队伍实例化失败、UI 空白、被忽略还是崩溃？原版 1 个实例、无回退样本，未测（TMWD-T1/T2）。
5. **EXE-only 类**：NDF 只有本类与 `TWargameTacticalBattleTeamDescriptionModuleDescriptor` 两个 TeamDescription 类；EXE 的 `TDynamicCampaignTeamDescriptionModuleDescriptor`、`TTeamDescriptionModuleDescriptor`、`TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor` 是纯 C++ 基类/未用类，还是存在于本库未收录的 world/menu 等 NDF？只有 `data/ndf/everything.ndfbin` 一份，无法判断。
6. **ModernWarfare 与 DynamicCampaign 的区别**：ModernWarfare 是 Army General 内容的类名前缀（见 `TModularUnitDescriptor` 深档），DynamicCampaign 是战略战役系统；但 `#114262` 的 `_ShortDatabaseName` 叫 `WargameStrategicTeamUnitDescriptor`。两者是否同义/同一模式，无公开文档确认。
7. **描述文本/名字/旗帜/颜色的数据源**：玩家输入、场景/GD 配置（如 `TStrategicMapInitialisationParameters`、`TDynamicCampaignProducerModuleDescriptor` 的 DivisionName/Name hash）、`TAlliancesManager` 之类运行时管理器，还是 UI 硬编码？本类无字段，未定位。
8. **槽名是否参与分派**：`TeamDescription` 与 `TModuleNamesManager.TeamDescriptionModuleName` 是否硬绑定？引擎按槽键、模块类还是 ControllerName 分派？换键/加未知槽/重复槽的容错未知（TMWD-T4）。
9. **跨模式／跨宿主可用性**：把 `#114272` 挂到经典 `#114244`（替换 `#114253`）或反向会怎样？controller 字符串相同但类不同；未测（TMWD-T3）。
10. **未收录实例**：world/menu/其他 NDF、补丁版本、战役场景内联/参数化对象中是否还有本类实例？本库只有 `everything.ndfbin`；EXE 里也只有类名与名字管理器字段。
11. **与其他动态战役类的关系**：本类与 `TDynamicCampaignEventDescriptor` 等没有 NDF 引用关系；`TeamDescription` 与动态战役的事件/回合/派系系统如何交互（是否在战役开始/结束/换边时调用）无数据。
12. **ControllerName 的运行时解析**：EXE 只有带 `Name` 后缀的反射字段 `TeamDescriptionControllerName`（0x15a54e0），没有独立 `TeamDescriptionController` 字面量；是否由字段名去后缀生成，未用调试器证实。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（L27–51，深度档案字段标准）
- `data/reports/schema_reference.json` → `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor`（objects=1；ControllerName TableString, used=1/total=1, fill=1.0, samples=['29595']）
- `data/schema/unit_schema/class_schema_all.json` → 本类（objects=1, property_count=1, ControllerName types=['TableString'], occurrences=1）
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 6B829A65…9DC2C8；126,019 对象／375 类／1,996 属性）：`core/ndf.py` 只读全量复算
- `docs/UNIT_SCHEMA.md` L584（本类 1 实例／1 属性 ControllerName）；L578（`TWargameTacticalBattleTeamDescriptionModuleDescriptor`）；L447（TModularUnitDescriptor 4 实例 4 属性）；L586（TStrategicAllianceDescriptionModuleDescriptor）
- `docs/NDF_DATA_GRAMMAR.md` L229–248（Modules 的 MapList 键→值与直挂模块描述符两种形态）
- `docs/modules/deep/TModularUnitDescriptor.md` L61、L98、L133、L224（`#114262.Modules[2]` TeamDescription→`#114272`；同槽名不同类）；L190（12/12 controller 命中的 TeamDescriptionController）；L249（真实行为未测）；`TModularUnitDescriptor.json`（batch26）
- `docs/modules/deep/TAllianceDescriptionModuleDescriptor.md` L46、L124、L172（`#114272`/`TeamDescriptionController` 的对称提及）；`TAllianceDescriptionModuleDescriptor.json`（batch32）
- `archive/shelved/reverse_engineering/re_rtti.txt` L8686–8687、L14060–14061（本类 Descriptor/Module/Logic/IATo3D）；L6919–6924（TDynamicCampaignTeamDescription* / TTeamDescription* 基族）；L13865–13866（TCommonGameplayTeamDescriptionLogic / TDynamicCampaignTeamDescriptionLogic）；L13993–13996、L8291–8294（战术战变体）；L6820–6821、L7311–7312（TControllerNamesManager / TModuleNamesManager）
- `data/orig/WarGame3.exe.orig`（30,103,040 B）只读字节串：0x15c4e40 本类名；0x15a6ca0 TDynamicCampaignTeamDescriptionModuleDescriptor；0x15b3d40 TTeamDescriptionModuleDescriptor；0x15c5668 TModernWarfareTacticalBattleTeamDescriptionModuleDescriptor；0x15bd094 TWargameTacticalBattleTeamDescriptionModuleDescriptor；0x15a54e0 TeamDescriptionControllerName；0x15ac500 TeamDescriptionModuleName
- `archive/shelved/bigmek_data/schema/component_audit.json` → details 条目（count=1, sample_ids=[114272], prop_count=1, documented_props=1, missing_count=0）；zh_class 仅作自动直译
- `docs/modules/DEEP_COVERAGE.md` L8/L325/L342（本类 queue/researching 行，无论文）；`docs/modules/00-overview.md`、`05-identity-logic.md`、`06-misc.md`、`docs/UNIT_AUTHORING_GUIDE.md` grep 'TeamDescription' → 0 命中
- 社区检索：`archive/research`（WGRD-Mod-Toolkit-src、rd_mod-src、WGRD-Mod-Manager-src、WRG-Patcher-src 等，207 个 md/txt/json）grep 'TeamDescription'、'TModularUnitDescriptor'、'ModularUnit'、'DynamicCampaignTeam'、'TeamDescriptionController' → 0 命中；`archive/shelved/docs/PLAN_MAP_EDITOR.md` L288 只有本类名计数×1，无论文
- Web（2026-12-22）检索 “TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor”、“TeamDescriptionController” Wargame、“TeamDescriptionModuleDescriptor” wargame、Wargame Red Dragon Army General team description、“TModularUnitDescriptor” wargame：无相关公开资料（返回无关页面或泛泛的 Wargame 页面），未采信任何外部断言
