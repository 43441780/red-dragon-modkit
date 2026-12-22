# TTeamStrategicActionModuleDescriptor — 队伍战略动作模块描述符（1 实例，Army General 战略队伍）

> **状态**：`needs_test` · **置信度**：`推测`（结构 / 计数 / 引用 / 注册 = 确定；运行期语义 = 推测）
> **档案**：[TTeamStrategicActionModuleDescriptor.json](../../../data/modules/deep/TTeamStrategicActionModuleDescriptor.json) · 2026-12-22 · `deep-teamstrategicaction`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,258 top-level / 30,362 strings）全量只读复核；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；全 VFS 12,093 个 `.ndfbin` 只读扫描；`world.ndfbin` 名字注册表；11 个历史层；`data/orig/WarGame3.exe.orig` 只读字符串 / RTTI / 少量反汇编。**本轮不启动游戏、不写 NDF；`tests` 全部 `not_run`。**
> **Timeline**：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`（goal 保持 paused，未调 update_goal）

## 0. 一句话

**全库唯一实例 `#114270`，挂在 Army General 战略队伍模板 `TModularUnitDescriptor #114262` 的 `Modules[0]{TeamStrategicActionModule}` 上；只声明一个 `ControllerName` = `TeamStrategicActionController`。它没有任何参数、状态或出边（闭包=自身），只是把队伍级『战略行动』模块接到战略队伍并指定控制器实现。11 种战略行动的时长 / 惩罚 / 效果不在这里，而在没有 NDF 引用边的全局单例 `TStrategicActionConstantsDescriptor #23` 里。**

| 项 | 全库复算结果 |
|---|---:|
| 实例 | **1**：`#114270`（class_id 291 / 0x123，top=False，record @17337645） |
| 类计数排名 | 232 / 375（144 个类同为 1 实例） |
| 声明属性 | **1**：`ControllerName`（prop 1620，TableString，1/1） |
| 值 | STRG[29618] = `TeamStrategicActionController` |
| 入边 | **1**：`#114262.Modules[0]{TeamStrategicActionModule}` |
| 出边 | **0**；闭包 = 自身（1 对象 / 1 类） |
| 宿主闭包 | 8 对象 / 7 类（含 #114254、#114275、#114276） |
| 对象级共享 | 无（入度 1） |
| T-34-85M `#19914` 可达 | **0** |
| 全 VFS | 只有 `everything.ndfbin` 有本类（1 实例）；名字另见 `world.ndfbin` |
| 历史层 | 11 层全在，class_idx 291 一致，ControllerName 值一致 |

## 1. 它做什么 / 它在哪

### 1.1 角色：controller-only 的『队伍战略行动』模块钩子

`TTeamStrategicActionModuleDescriptor` 是 Army General（内部名 ModernWarfare）**战略队伍模板**上的一个直挂（controller-only）模块描述符：NDF 对象只有类身份 + 一个 `ControllerName`，没有参数、状态或子对象。

- 它唯一的接线是 `TModularUnitDescriptor #114262` 的 `Modules[0]`：单键 `T_MAP` 的 key 是 `TeamStrategicActionModule`（STRG 29609），value 是 `ObjectReference(114270, 291)`。
- `#114262` 是 `WargameStrategicTeamUnitDescriptor`（`WorldIndex=4`、top=True、`_ShortDatabaseName` 29611、`DescriptorId` 16 B `...33000000`），由 top-level 唯一常量 `TModernWarfareUniteDescriptorConstantes #114259.ModernWarfareStrategicTeamDescriptor` 引用。
- 运行期 RTTI：`TTeamStrategicActionModule` / `TTeamStrategicActionModuleDescriptor`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L9108–9109）。
- 推断的职责：给 Army General 的**战略队伍**安装『战略行动 / 战略打击』这一层（让队伍能发起 / 接收战略行动）。`StrategicAction` 命名、只在 WorldIndex=4 出现、`TStrategicActionConstantsDescriptor #23` 定义了 11 种 Army General 战略行动（AERIAL RECON、AIR RAID、NAVAL BOMBARDMENT、CHEMICAL WEAPONS、TACTICAL NUCLEAR WEAPON、Commando Raid、SUBMARINES、AERIAL COVER、Security Troops、CAMOUFLAGE、MINELAYER）——三者相互支持这个读法。
- **未证实**：这个模块是否管理战略卡、行动点（AP）、行动库存 / 冷却；它的运行时方法、触发时机、是否读取 #23、是否每队一份实例。见 §10。

### 1.2 完整链（全库唯一）

```text
TModernWarfareUniteDescriptorConstantes #114259  (top-level 唯一, 6 字段, 0 入边)
└─ ModernWarfareStrategicTeamDescriptor → TModularUnitDescriptor #114262
     "WargameStrategicTeamUnitDescriptor"  WorldIndex=4  top=True  DescriptorId ...33000000
     ├─ Modules[0] {TeamStrategicActionModule → TTeamStrategicActionModuleDescriptor #114270}   ← 本类
     │      ControllerName = "TeamStrategicActionController" (STRG 29618)
     ├─ Modules[1] {TeamCurrencyManagerModule → TTeamCurrencyManagerModuleDescriptor #114271}
     │      → PiggyBanks[0] TPiggyBankDescriptor #114275 (CurrencyType=1)
     │      → PiggyBanks[1] TPiggyBankDescriptor #114276 (CurrencyType=2)
     ├─ Modules[2] {TeamDescription → TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272}
     ├─ Modules[3] {ModernWarfareStrategicTeamInviteMode → TModernWarfareStrategicTeamInviteModeModuleDescriptor #114273}
     └─ Modules[4] {LinkAlliance → TLinkAllianceModuleDescriptor #114254}   ★与经典队伍 #114244 共享

（对照）经典 Wargame 队伍 TModularUnitDescriptor #114244（WorldIndex=2）有 8 个模块，没有 TeamStrategicActionModule 槽。
```

- 槽键 `TeamStrategicActionModule` 是**模块名**（不是 controller 名）；controller 名是 `TeamStrategicActionController`，两者差一个 `Module` / `Controller` 词尾。见 §7 的坑。
- 本类不是 `TModuleSelector`：宿主 map 的值直接就是对象引用，没有 `Selection` / `Default` 条件层（全库 10,918 个 `TModuleSelector` 无一指向 #114270）。
- 它没有 EXPR 名（15,874 条 EXPR 导出里没有 #114270）；宿主持有 `$/GFX/Everything/WargameStrategicTeamUnitDescriptor`。

### 1.3 它不管什么（去找这些时别在本类翻）

| 你可能会想找 | 实际在哪里 |
|---|---|
| 11 种战略行动的时长 / 惩罚 / 效果 / 颜色 | `TStrategicActionConstantsDescriptor #23`（43 字段；top-level；EXPR `$/GFX/Everything/StrategicActionConstants`；见 [TStrategicActionConstantsDescriptor.md](TStrategicActionConstantsDescriptor.md)） |
| 初始行动次数 | 场景脚本 `campdyn_*/ndfscriptingforalternative1.ndfbin` 的 `TStrategicMapInitialisationParameters.*_NbActionInitialInShop`（6 个 campdyn 文件 ×3 = 18 个对象） |
| 行动点 / AP、战略卡 | EXE 的 `TStrategicShotEffect_AddActionPoints`、`TStrategicNoMoreApMessage`、`TStrategicMapCard / TStrategicMapDeck / TStrategicMapCardDatabase`、`CardLaunchStrategicAction` 等；不在本类（`InitialActionPoints` / `MaxActionPoints` 注册在 `TDynamicCampaignPawnModuleDescriptor`，也不是本类） |
| 队伍的货币池 | 同宿主 `Modules[1]` → `TTeamCurrencyManagerModuleDescriptor #114271` → `PiggyBanks` → `#114275/#114276` |
| 队伍身份 / 世界层 | 宿主 `#114262`（`_ShortDatabaseName`、`WorldIndex`、`DescriptorId`、`Modules`） |
| 显示名 / 描述 / 图标 | 本类没有；全 VFS 4,230 个本地化 `.dic` 里没有 `TeamStrategic` 条目（只有 `Strategic Strikes menu` 和 11 个行动标签，属 #23 的命名空间） |
| `StrategicActionEvent` 串 | `TDynamicCampaignEventDescriptor #122361.StringForDebug`（STRG 29889）——不是本类 |
| `StrategicActionConfiguration` | campdyn 场景脚本里 `TIASTrategicActionLaunch #167` 的 EXPR 名 `$/GFX/Everything/StrategicActionConfiguration`——不是本类 |
| `StrategicActionConstants` | #23 的 EXPR 名（不是本类，也不是 TRAN 下标） |

### 1.4 world.ndfbin 的注册：把名字钉死

`pc/ndf/patchable/gameplay/world.ndfbin` 在**名字级**（不是 ObjectReference）登记了本类的两个字符串，并在世界层 controller 表中把 controller 放到 WorldIndex=4 的战略队伍组：

| 位置 | 字段 | 值 |
|---|---|---|
| `TControllerNamesManager #0`（top=True，126 字段） | `TeamStrategicActionControllerName`（字段 115） | `TeamStrategicActionController` |
| `TModuleNamesManager #2`（top=True，109 字段） | `TeamStrategicActionModuleName`（字段 223） | `TeamStrategicActionModule` |
| `TGameWorldDescriptor #131`（WorldIndex=4）`Controllers[2]` → `#134` | `Name` → world STRG[115] | `TeamStrategicActionController`（`NeedIndexedModules=True`，`NeedUnitIds=True`） |

WorldIndex=4 的 5 个 controller 是 `[TeamDescriptionController, ModernWarfareStrategicTeamInviteModeController, TeamStrategicActionController, StrategicTeamCurrencyManagerController, LinkAllianceController]`——与 `#114262` 的 5 个模块**集合相同、顺序不同**。WorldIndex=2 的经典队伍世界 `#63` 有 12 个 controller（含 `TeamCurrencyManagerController`），**没有** `TeamStrategicActionController`。

## 2. 唯一实例与接线

### 2.1 对象本身

| 项 | 值 |
|---|---|
| 对象 id / 类 / class_id | `#114270` / `TTeamStrategicActionModuleDescriptor` / **291**（`0x123`） |
| top-level | **False**（不在 TOPO） |
| 记录 offset | `17337645`（`0x1088D2D`；解压后 `doc.data` 绝对偏移，含 40 B 头） |
| 记录长度 / 原始字节 | 20 B：`23 01 00 00 54 06 00 00 07 00 00 00 b2 73 00 00 ab ab ab ab` |
| 解码 | class=291(0x123) \| prop 1620(0x654)=`ControllerName` \| type 7（TableString）\| STRG[29618=0x73b2]=`TeamStrategicActionController` \| END_MARK |
| 值偏移 | `17337657`（4 B） |
| 声明属性（全部） | **1**：`ControllerName`（prop **1620**） |
| 填充 | 1/1（100%）；未知 prop 0 |
| 出边 | **0**；闭包 = `{#114270}`（1 对象 / 1 类） |
| 入边 | **1**：`#114262.Modules[0]` |
| 邻接 | 前 `#114269` `TCapturableModuleDescriptor`，后 `#114271` `TTeamCurrencyManagerModuleDescriptor`（同属 #114233–#114276 的 ghost/常量/模块化单位/队伍模块整块） |

### 2.2 宿主与上游

| 层级 | 对象 | 关键字段 |
|---|---|---|
| 顶层常量 | `TModernWarfareUniteDescriptorConstantes #114259` | 唯一实例；top=True；**0 条 NDF 入边**；6 字段；`ModernWarfareStrategicTeamDescriptor→#114262` |
| 战略队伍宿主 | `TModularUnitDescriptor #114262` | top=True；`_ShortDatabaseName='WargameStrategicTeamUnitDescriptor'`（29611）；`DescriptorId` 16 B `00000000000000000000000033000000`（u32 `[0,0,0,51]`）；`WorldIndex=4`；`Modules` 长度 5；EXPR `$/GFX/Everything/WargameStrategicTeamUnitDescriptor` |
| 本模块槽 | `Modules[0]` | 单键 T_MAP，key `TeamStrategicActionModule`（29609）→ ObjectReference(114270, 291)；key 偏移 17337106、value 偏移 17337118 |
| 本模块 | `TTeamStrategicActionModuleDescriptor #114270` | `ControllerName='TeamStrategicActionController'`（29618） |

- `Modules` 的物理类型是 `T_LIST (17)`，每项是恰含 1 对的 `T_MAP (34)`（TableString → ObjectReference）；不是 `T_MAPLIST`。入口是 `#114262.Modules[0]`，**按槽键取，别按 index 写死**。
- 宿主 `#114262` 只有 1 条入边（`#114259.ModernWarfareStrategicTeamDescriptor`）；`#114259` 是 0 入边的 top-level 常量。

### 2.3 同宿主 5 个模块

| index | 槽（字符串 idx） | 对象 / 类 | ControllerName |
|---:|---|---|---|
| **0** | `TeamStrategicActionModule` (29609) | **本类 `#114270`**（class 291 / prop 1620） | **`TeamStrategicActionController`** (29618) |
| 1 | `TeamCurrencyManagerModule` (29575) | `TTeamCurrencyManagerModuleDescriptor #114271` → #114275/#114276 | `StrategicTeamCurrencyManagerController` (29619) |
| 2 | `TeamDescription` (29580) | `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272` | `TeamDescriptionController` (29595) |
| 3 | `ModernWarfareStrategicTeamInviteMode` (29610) | `TModernWarfareStrategicTeamInviteModeModuleDescriptor #114273` | `ModernWarfareStrategicTeamInviteModeController` (29620) |
| 4 | `LinkAlliance` (29581) | `TLinkAllianceModuleDescriptor #114254` | `LinkAllianceController` (29596) |

- 这 5 个槽/5 个对象里只有 `#114254` 被两个宿主共享（`#114244`、`#114262`）；本类不共享。
- 同宿主≠同族：`#114273` 有 `TModernWarfareStrategicTeamInviteModeModuleData`，本类没有 `…ModuleData` RTTI；`#114254` 有 `TUnitAllianceModuleData`。别因为同宿主编出相同行为。

### 2.4 历史层（11 个 NDF_Win.dat → everything.ndfbin）

| 层 | class_idx | 实例 id | ControllerName STRG idx | top | 宿主（已验证最早/最新） |
|---|---:|---:|---:|---|---|
| 48574 / 49125 / 49964 | 291 | 103680 | 26936 | False | TModularUnitDescriptor，WorldIndex=4，WargameStrategicTeamUnitDescriptor |
| 58710 | 291 | 108752 | 28206 | False | 同上（未逐层验证宿主，结构一致） |
| 59095 | 291 | 108953 | 28273 | False | 同上 |
| 59638 / 68335 / 72352 / 116084 | 291 | 108955 | 28273 | False | 同上 |
| 130278 / 131544 | 291 | 114270 | 29618 | False | TModularUnitDescriptor #114262，WorldIndex=4（最新） |

- **class_idx 11 层都 =291**；`ControllerName` 值 11 层都 =`TeamStrategicActionController`；恰好 1 实例、top=False。
- **对象 id 与 STRG 索引随构建变**：48574 是 `#103680` / 26936，131544 是 `#114270` / 29618。补丁/脚本不要写死 id 或字符串索引。
- 11 层的 `world.ndfbin` 都含 `TeamStrategicActionController` 与 `TeamStrategicActionModule` 两个字符串。

## 3. 唯一声明属性

`schema_reference.json` 的一致结果：`objects=1`；`ControllerName`（prop 1620，TableString，used 1/1，fill 1.0，samples `["29618"]`，meaning “模块控制器名”，`meaning_source=curated`，`unknown_tokens=[]`）。磁盘实测 1/1 存在、无未知属性。

### 3.1 `ControllerName`（prop 1620，TableString，4 B STRG 索引）

- **含义**：模块控制器名。引擎按这个字符串找到/装配该模块的控制器实现；本类用它指向 `TeamStrategicActionController`。它是内联 4 B 字符串索引，**不是对象引用**，不产生 NDF 引用边。
- **典型值（全库唯一）**：`#114270` → STRG[**29618**] = `TeamStrategicActionController`。
  - `world.ndfbin` 的 `TControllerNamesManager #0` 有字段 `TeamStrategicActionControllerName = TeamStrategicActionController`；`TGameWorldDescriptor #131`（WorldIndex=4）的 `Controllers[2] → #134.Name = 该串`。
  - EXE 的字符串 `TeamStrategicActionControllerName`（VA 0x19A694C）与 `TeamStrategicActionModuleName`（VA 0x19AD6B0）是注册字段名；NDF 值本身不带 `Name` / `Module` 后缀。
  - **不要**把槽键 `TeamStrategicActionModule`（父级 map 的 key，29609）当作 ControllerName。
- **改法**：
  - 值在 `doc.data` 偏移 **17337657**，4 B `b2 73 00 00` = 29618。
  - 已有字符串互换/改索引：直接写这 4 B。新名字：先 `core/ndf_build.add_string(cont, "YourController")` 得新索引，再写回。
  - `NdfEditor.set_scalar` **不支持 TableString**（只支持 Bool / Int / Float 等）；改这里要按字节写索引。
  - 不要自造未注册名字；不要写 EXE 的字段名 `TeamStrategicActionControllerName`；不要写运行期类名 `TTeamStrategicActionModule`。
  - 改它不动引用图（对象仍由宿主指向），也不改槽键；未知 controller 的容错未测。
- **没有别的字段**：本类**没有** `StrategicActions`、`ActionPoints`、`Cooldown`、`Cost`、`_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug`，也没有任何 List / Map / ObjectReference。全类 1 个属性就是全部。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（全库恰好 1 条）

| 来源 | 路径 | 备注 |
|---|---|---|
| `TModularUnitDescriptor #114262` | `Modules[0]`：key `TeamStrategicActionModule`（29609）→ ObjectReference(114270, 291) | key 偏移 17337106、value 偏移 17337118 |

- 2026-12-22 对全部 126,019 个对象的属性（含 List / Map / MapList 递归）扫描：**指向 #114270 的引用仅此 1 条**。没有 `TModuleSelector.Default` / `Filter` 指向它。
- 上游再上一层：`#114259.ModernWarfareStrategicTeamDescriptor → #114262`；`#114259` 是 top-level 唯一常量，0 条 NDF 入边。

### 4.2 出边 / 闭包 / 共享

- **出边 0 条**：唯一属性 `ControllerName` 是 TableString；没有 ObjectReference、没有子模块、没有 selector。闭包 = 自身（1 对象 / 1 类）。
- **无对象级共享**：1 实例、1 入边。`#114262` 的 5 个模块里只有 `#114254` 共享（经典队伍 `#114244` 也在用），与本类无关。
- **字符串级**：`TeamStrategicActionController`（29618）只被本对象 `ControllerName` 用 1 次；`TeamStrategicActionModule`（29609）只被 `#114262.Modules[0]` 的 key 用 1 次。
- **但它是全局模板**：`#114259` 是唯一 top-level 常量，`#114262` 是 Army General 的全局战略队伍模板；改 `#114270` 会影响该模式的所有战略队伍/对局，不是每队一份独立配置。

### 4.3 T-34 可达性

**不可达（0 条路径）**。`T-34-85M #19914` 的 BFS 闭包 = 295 对象 / 107 类，与 `#114270`（1 对象）及宿主 `#114262` 闭包（8 对象 / 7 类）交集为 0。T-34 的 `Modules` 里没有 `TeamStrategicActionModule` 槽，也不是 `TModularUnitDescriptor`。不要把本类挂进 `TUniteAuSolDescriptor` / `TUniteDescriptor`。

### 4.4 宿主闭包（8 对象 / 7 类）

`{#114262 TModularUnitDescriptor, #114270 本类, #114271 TTeamCurrencyManagerModuleDescriptor, #114272 TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor, #114273 TModernWarfareStrategicTeamInviteModeModuleDescriptor, #114254 TLinkAllianceModuleDescriptor, #114275 TPiggyBankDescriptor, #114276 TPiggyBankDescriptor}`。

## 5. EXE / RTTI 静态证据（只读，未执行）

`data/orig/WarGame3.exe.orig`（30,103,040 B）只读字节串 / RTTI / 少量反汇编：

| 证据 | 值 |
|---|---|
| RTTI 运行期模块 | `re_rtti.txt L9108 01EFEF30 .?AVTTeamStrategicActionModule@IA@Eugen@@` |
| RTTI 描述符 | `re_rtti.txt L9109 01EFEF64 .?AVTTeamStrategicActionModuleDescriptor@IA@Eugen@@` |
| 类名字符串 | VA `0x19CCCF4` = `TTeamStrategicActionModuleDescriptor`；在 `0xD7D1D3` 被 `push` |
| 描述符注册 | 同处 `push 0xD826E0`（工厂）、`push [0x20494C4]`、`mov ecx,eax`、`call 0x54F140`、`mov [0x2050368],eax` |
| 工厂 | `0xD826E0`：分配 `0x18` B；调 `0xB05F30`；写 vtable `0x19CCCA8` |
| 控制器名串 | `TeamStrategicActionControllerName` @ VA `0x19A694C`（file 0x15A5D4C） |
| 模块名串 | `TeamStrategicActionModuleName` @ VA `0x19AD6B0`（file 0x15ACAB0） |
| 无 | **没有** `TTeamStrategicActionModuleData` RTTI（对比：同宿主的 InviteMode 模块有 `TModernWarfareStrategicTeamInviteModeModuleData`） |

相关但未绑定的 RTTI（战略行动子系统上下文）：

- `TStrategicActionConstantsDescriptor`（L8996）、`TStrategicActionManager`（L9000）、`TStrategicActionResolver`（L9002）、`TStrategicActionLauncher`（L11952）、`TIAStrategicAction`（L12016）、`TModernWarfareStrategicActionLogicIATo3D`（L14049）。
- `TStrategicMapCardDatabase / TStrategicMapCard / TStrategicMapDeck`；EXE 字符串 `CardAddStrategicAction`、`CardEnableStrategicAction`、`CardDisableStrategicAction`、`CardLaunchStrategicAction`、`CardRemoveStrategicAction`、`CardEnableStrategicActionCategory`、`CardDisableStrategicActionCategory`。
- `TStrategicShotEffect_AddActionPoints`、`TStrategicNoMoreApMessage`、`TUIWargameStrategicActionResources`、`TUIWargame2StrategicAPCostLabelResources`。

限制：这些只证明名字、实现类与部分注册代码存在于 EXE；**不能**证明 `ControllerName` 如何被分派、本模块是否消费 #23、是否管理战略卡/行动点。另：`InitialActionPoints` / `MaxActionPoints` 两个属性注册在 `TDynamicCampaignPawnModuleDescriptor`（类名串 0x19A74DC，注册回调 0xA922E0），**不是本类**。

## 6. 与 TStrategicActionConstantsDescriptor（#23）的关系

**同一 Army General 战略行动子系统的两块拼图，但两者之间 0 条 NDF 引用边。**

| | 本类 `TTeamStrategicActionModuleDescriptor` | `TStrategicActionConstantsDescriptor` |
|---|---|---|
| 实例 | 1：`#114270` | 1：`#23` |
| class idx | 291 | 10 |
| top-level | False | True |
| EXPR 名 | 无 | `$/GFX/Everything/StrategicActionConstants` |
| 声明属性 | 1（`ControllerName`） | 43（11 个 Float 时长 + 6 个 Int 惩罚 + 1 个 Float 情报时长 + 22 个 `TAreaEffect` 引用 + 2 个 Color32 + 1 个 Float 速度） |
| 入边 | 1（`#114262`） | **0** |
| 出边 | 0 | 22，全部 → `TAreaEffect #24–#45` |
| 与其他类的引用边 | 无 | 无 |
| 定位 | 战略队伍模板上的『战略行动』模块控制器接线 | 全局『战略行动参数表』（时长/惩罚/效果/颜色） |

- 改“战略行动多久、扣多少、显示什么区域效果” → 去 #23（或它指向的 `TAreaEffect`）。
- 改“战略队伍用哪个控制器来承载战略行动模块” → 改 #114270.ControllerName；改“这个模块是否存在” → 改宿主 `#114262.Modules`。
- 没有证据表明 #114270 的模块读取 #23；#23 自己是 top-level + EXPR 单例、0 入边（见 [TStrategicActionConstantsDescriptor.md](TStrategicActionConstantsDescriptor.md)）。此关系是**语义同属**，不是引用关系。

## 7. 怎么用 / 怎么改

### 7.1 定位入口

`TModernWarfareUniteDescriptorConstantes #114259` → `ModernWarfareStrategicTeamDescriptor` → `TModularUnitDescriptor #114262` → `Modules` 按槽键 `TeamStrategicActionModule` → `#114270`。`/unit` 从 T-34 走不到（闭包交集 0）；按 class 名或 id 查（全库 1 条）。

### 7.2 改 ControllerName

- 原值：`TeamStrategicActionController`（STRG 29618，4 B 在 `doc.data` 17337657）。
- 已有字符串可原地写 4 B 索引；新名字先 `core/ndf_build.add_string` 再写。
- `NdfEditor.set_scalar` 不支持 TableString；不要写 EXE 字段名（带 `Name`）。
- 改前先确认新名在 `world.ndfbin` 的 `TControllerNamesManager` 有登记（`TeamStrategicActionControllerName` 就是这样一条）；未登记名的结果未测（TTSA-01）。

### 7.3 克隆 / 换宿主 / 增删槽

- 克隆：`core/ndf_build.clone_object(cont, doc, 114270)` 复制 20 B 记录并追加 id。**它会把新 id 追加进 TOPO（top=True）**，而原对象 top=False——用前核对 TOPO 位并清理。
- 换宿主：把 `#114262.Modules[0]` 的单键 map 值 ObjectReference 的 id 改为克隆 id（classId 仍 291）；保持 key `TeamStrategicActionModule`。别改成 `TModuleSelector`。
- 增删模块：`Modules` 长度改变会使对象记录变长，需重写对象记录并 `core/ndf_build.rebuild` 重算 section/TOC；仓库没有现成的 list 增删 API。
- 目前没有第二个已证可用的 ControllerName 原版值；把模块加到经典队伍（WorldIndex=2）、删除槽、改槽名都只是待测实验（TTSA-02/06/07）。

### 7.4 别在这里找参数

本类是 controller-only 的接线头，不含战略行动数据。要调行动参数去 `TStrategicActionConstantsDescriptor #23` / 其 `TAreaEffect` 子对象 / 场景脚本的 `*_NbActionInitialInShop`；别把 `InitialActionPoints` 之类别的类的字段写进本类。

### 7.5 改后核对

- class_id=291；`ControllerName='TeamStrategicActionController'`；`#114262.Modules[0]` 的 key `TeamStrategicActionModule` 指向 `#114270`；`#114270` top=False。
- 全量重读：对象数/类计数（本类仍 1）/各 section 无新错误；T-34 闭包无变化。
- 用 §9 的 `not_run` 实验规格在一次性副本上验证。

## 8. 坑（速查）

1. **唯一属性就是 ControllerName**：不要找 StrategicActions / ActionPoints / 次数 / 冷却 / 费用 / 战略卡；参数在 #23、`TStrategicMapInitialisationParameters` 等别处。
2. **STRG 索引不是字面量**：29618 是索引，`schema_reference.samples` 也是索引；`NdfEditor.set_scalar` 不支持 TableString。
3. **槽名 ≠ 控制器名**：key 是 `TeamStrategicActionModule`（29609），值对象里的 `ControllerName` 是 `TeamStrategicActionController`（29618）。不要写带 `Name` 的 EXE 字段名。
4. **不是 top-level、无 EXPR 名**：不能靠名字导出找它；从 `#114262.Modules[0]` 或按类/id 找。别把它加进 TOPO 指望生效。
5. **对象级无共享 ≠ 局部**：它属于全局 Army General 战略队伍模板，改一处影响该模式所有队伍/对局。
6. **同宿主唯一共享的是 `#114254`**（也与经典 #114244 相连）；改宿主前先克隆，别碰共享对象。
7. **T-34 不可达**：别把它挂进普通单位 `Modules`；`TUniteAuSolDescriptor` 上没有 `TeamStrategicActionModule` 槽。
8. **clone_object 置 top=True**：克隆非 top 对象时要清理 TOPO 位（原对象 top=False）。
9. **宿主 Modules 是单键 T_MAP 的 T_LIST**，不是 TModuleSelector；按 key 查，别按 index 写死；增删会改记录长度需 rebuild。
10. **别和 #23 混**：与 `TStrategicActionConstantsDescriptor #23` 0 条引用边；#23 是 top-level 全局常量（43 字段、22 个 TAreaEffect 出边）。
11. **id/索引随构建变**：class_idx 291 在 11 层稳定，但 #id 与 STRG 索引变（103680/26936 → 114270/29618），别写死。
12. **只在 WorldIndex=4 的世界 controller 表出现**：经典 WorldIndex=2 的 `#63` 没有 `TeamStrategicActionController`；挪到经典队伍是否有效未测。
13. **同宿主 5 个模块无引用关系**：不要串用 ControllerName / 槽名 / 字段（#114271 是货币，#114272 是描述，#114273 是邀请模式，#114254 是联盟）。
14. **EXE 的 InitialActionPoints / MaxActionPoints / CardLaunchStrategicAction 等不是本类**；`StrategicActionEvent` 只是 `TDynamicCampaignEventDescriptor #122361` 的调试串。
15. **无 TRAN / IMPR 字段**：`ControllerName` 是 TableString；DEEP_ERRATA E-001/E-004 不适用，不要用 `n.trans[...]` 读它。
16. **未知 ControllerName 的后果未测**（忽略、报错、崩溃都可能）；不要自造名字，先备份克隆做 TTSA-01。

## 9. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | what | 判读 |
|---|---|---|
| **TTSA-01-controller-unknown** | 一次性副本：`add_string` 新增 `NoSuchTeamStrategicActionController`，把 `#114270.ControllerName` 的 4 B 索引（doc.data 17337657）改成它；启动 Army General，记录加载、Strategic Strikes 菜单/发射、日志/崩溃；原版对照。 | 战略行动消失/报错 → ControllerName 是分派键且需已登记名；无变化 → 该名可能不参与分派（需 TTSA-03/05 对照）。 |
| **TTSA-02-slot-remove** | 一次性副本：删除 `#114262.Modules` 中 key=`TeamStrategicActionModule` 的项（或把此项值换成另一模块对象，只做一种），重写记录 + `rebuild`；启动 Army General。 | 战略行动不可用/报错 → 直挂模块是功能必需；无变化 → 可能另由全局/RTTI 装配。 |
| **TTSA-03-controller-swap** | 一次性副本：`#114270.ControllerName` 29618→29619（`StrategicTeamCurrencyManagerController`）或另一已登记 controller 名；启动 Army General。 | 行为跟 controller 名变 → ControllerName 决定实现；无变化 → 槽名/类/世界名可能是主键。 |
| **TTSA-04-clone-replace** | 一次性副本：clone `#114270`，清理/核对 TOPO，再把 `#114262.Modules[0]` 的值 id 改为克隆 id（classId 291）；启动 Army General。 | 照常 → 运行期按对象图引用；失败 → 可能按固定 id / TOPO 位置 / 另有登记。 |
| **TTSA-05-world-unregister** | 一次性副本（world.ndfbin）：删 `#131.Controllers[2]`，或把 `#134.Name` 改成未登记索引；写回后启动 Army General。 | 模块无法创建/报错 → 世界 controller 表是白名单；无变化 → 世界表不校验或仅索引。 |
| **TTSA-06-classic-team-add** | 一次性副本：把克隆 `#114270` 的槽 `TeamStrategicActionModule` 追加到经典队伍 `TModularUnitDescriptor #114244.Modules`（8→9 项，rebuild）；启动经典遭遇战。 | 无变化 → 模块只在 WorldIndex 4 生效；出现战略行动/异常 → 世界注册不是硬限制。 |
| **TTSA-07-slot-rename** | 一次性副本：把 `#114262.Modules[0]` 的 map key 从 `TeamStrategicActionModule` 改成 `TeamStrategicAction` 或 `TeamStrategicActionController`，value 不变；启动 Army General。 | 失效 → 槽名要与 `TModuleNamesManager` / 加载器期望一致；照常 → 槽名只是标签。 |
| **TTSA-08-constants-consumption** | 副本 A：只把 `#23.ReconnaissanceAerienne` 1.0→24.0；副本 B：A 再删 `#114262.Modules[0]`；进 Army General 对同一地格用空中侦察计时。 | A 生效而 B 失效 → 本模块依赖 #23；A/B 都变化 → #23 走独立全局单例（与现状一致）。 |
| **TTSA-09-worldindex-change** | 一次性副本：`#114262.WorldIndex` 4→3 或 4→2；启动 Army General，看战略队伍层/模块是否构建。 | 预期分层错配导致不创建/异常（见 TModularUnitDescriptor MOD-T1）；无影响 → WorldIndex 语义需重估。 |

## 10. 未知项 / 待验证

1. `TTeamStrategicActionModule` 运行期具体做什么：只是『允许/发起战略行动』的控制层，还是管理战略卡、行动点、库存/冷却？NDF 只有 ControllerName，数据面无法确认。
2. `ControllerName` 是否就是模块分派键？未知 controller 名的后果（忽略、报错、崩溃）未测。
3. `world.ndfbin` 的三重登记（控制器名表、模块名表、TGameWorldDescriptor #131 的 Controllers[2]）是否都是硬性要求？`NeedIndexedModules=True` / `NeedUnitIds=True` 的语义？
4. `TModuleNamesManager` 的 `TeamStrategicActionModuleName` 是否就是父级 Modules key 的合法值白名单来源？换成别的 slot 名会怎样（TTSA-07）？
5. 把本类挂到 WorldIndex=2 的经典队伍（TTSA-06）或删掉 `#114262.Modules[0]`（TTSA-02）会怎样？
6. 与 `TStrategicActionConstantsDescriptor #23` 的运行期关系：#23 被这个模块读取，还是由独立 `TStrategicActionManager / Resolver / Launcher` 全局单例消费？没有任何函数级绑定。
7. 战略行动点/行动卡是否属于本模块的职责？`TStrategicShotEffect_AddActionPoints`、`TStrategicNoMoreApMessage`、TStrategicMapCard/Deck、CardLaunchStrategicAction 等名字是上下文，关系未证；`InitialActionPoints`/`MaxActionPoints` 注册在 `TDynamicCampaignPawnModuleDescriptor`。
8. 为什么本类没有 `…ModuleData` RTTI（同宿主的 InviteMode 模块有）？是模块自身持有状态，还是只是空壳控制器？
9. 为什么没有 EXPR 名（宿主 `#114262` 有）？是否只按对象图可达即可？
10. 改/克隆 `#114270` 或 `#114262` 后，引擎是按模板给每队复制实例还是所有队共用？存档是否记录/重建这些对象？
11. 11 层 class_idx 291 都稳定而对象 id 随构建变：是否存在按 class_idx 的硬编码依赖（仅静态观察，未证）？
12. `TStrategicMapInitialisationParameters.*_NbActionInitialInShop`、`TIASTrategicActionLaunch.StrategicActionLaunchDescription`（#167，EXPR `$/GFX/Everything/StrategicActionConfiguration`）与本模块是否有运行时接线？NDF 无引用边。

## 11. 证据摘要与来源

### 11.1 数字证据

- **NDF 全量**：`data/ndf/everything.ndfbin` 1,578,004 B / SHA-256 `6b829a65…9dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,258 top-level / 30,362 strings / 16,219 TRAN。本类 class_idx 291，**1 实例 #114270**，并列计数排名 232/375（144 个类同为 1 实例；231 个类 ≥2），1 个属性 1/1 填充，top=False。
- **记录**：#114270 @17337645，20 B，`23 01 00 00 54 06 00 00 07 00 00 00 b2 73 00 00 ab ab ab ab`；值 @17337657 = STRG[29618] `TeamStrategicActionController`。
- **图**：入边 1（`#114262.Modules[0]` key 29609 / value offset 17337118）；出边 0；闭包 1 对象/1 类；宿主闭包 8 对象/7 类；T-34 `#19914` 闭包 295 对象/107 类、交集 0；全库 10,918 个 TModuleSelector 无一指向本对象。
- **world.ndfbin**：4,728 B，SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`；137 对象 / 5 类 / 242 属性 / 234 STRG / 12 TRAN / 13 top。`TControllerNamesManager #0` 字段 115、`TModuleNamesManager #2` 字段 223、`TGameWorldDescriptor #131`（WorldIndex=4）Controllers[2]→#134（NeedIndexedModules=True / NeedUnitIds=True）。WorldIndex=2 `#63` 的 12 个 controller 无 TeamStrategicActionController。
- **全 VFS**：12,093 个 `.ndfbin` 全部解析（0 错误，约 13.4 s）：只有 `pc/ndf/patchable/gfx/everything.ndfbin` 声明本类（1 实例）；两个名字串另见 `pc/ndf/patchable/gameplay/world.ndfbin`；其余文件无（`InputLayer_StrategicActionHotkeys`、`StrategicActionConfiguration`、`StrategicActions.ndf` 均无关）。
- **11 层**：48574 / 49125 / 49964 / 58710 / 59095 / 59638 / 68335 / 72352 / 116084 / 130278 / 131544：class_idx 291、1 实例、top=False、ControllerName 不变；id/STRG 索引随层变；world 名字 11 层全有。
- **EXE**：类名串 0x19CCCF4 被 push @0xD7D1D3；注册 0x54F140 / 工厂 0xD826E0（0x18 B，vtable 0x19CCCA8）；RTTI L9108–9109；无 `TTeamStrategicActionModuleData`。
- **schema**：`schema_reference.json` → objects=1；ControllerName 1620 TableString used 1/1 fill 1.0 sample 29618 meaning “模块控制器名” curated；`UNIT_SCHEMA.md` L583 一致。
- **旧工具**：`class_schema_all.json` objects=1 / property_count=1 / ControllerName TableString×1；`component_audit.json` count=1 sample_ids=[114270] missing_props=[]；`zh_labels.json` 自动直译“动作模块描述符”（不作语义依据）。
- **E-001/E-004**：本类无 TransTableReference / IMPR 字段（ControllerName 是 type 7 TableString，值 29618），不适用。

### 11.2 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2、§3。
- [DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001、E-004（口径检查）。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L583、L447、L488；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §4.2 L229–248；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.2 L201–236、§4.2 L420–433。
- [TModularUnitDescriptor.md](TModularUnitDescriptor.md) / `.json`（batch26）；[TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.md](TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.md) L104–113；[TModernWarfareTechnologieManagerDescriptor.md](TModernWarfareTechnologieManagerDescriptor.md) §1.1 L60–88；[TStrategicActionConstantsDescriptor.md](TStrategicActionConstantsDescriptor.md) / `.json`（batch43）；[TTeamCurrencyManagerModuleDescriptor.md](TTeamCurrencyManagerModuleDescriptor.md) / `.json`（batch31）；[TModernWarfareUniteDescriptorConstantes.md](TModernWarfareUniteDescriptorConstantes.md) L119/L125/L210；[TModernWarfareStrategicTeamInviteModeModuleDescriptor.md](TModernWarfareStrategicTeamInviteModeModuleDescriptor.md) L150/L204/L212。
- [schema_reference.json](../../../data/reports/schema_reference.json)、`schema_classes.json`、`vfs_index.json`、`data/ndf/everything.ndfbin`。
- `data/orig/WarGame3.exe.orig`、[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L9108–9109、L8996–9003、L11952、L12016、L14049、`re_xrefs.pkl`。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`、`component_audit.json`、`archive/shelved/projects/editor/zh_labels.json`。
- **社区/检索**：`archive/research`（WGRD-Mod-Toolkit-src、rd_mod-src 等）全仓 grep `StrategicAction` / `TeamStrategicAction` / `StrategicActionController` **0 命中**；`web_search`（2026-12-22，`"TeamStrategicActionController" Wargame Red Dragon`、`"TeamStrategicActionModule" Wargame`、`"TTeamStrategicActionModuleDescriptor"`、`Wargame Red Dragon Army General strategic actions` 等）**无 WGRD 专属命中**。本地化：全 VFS 4,230 个 `.dic` 字节/UTF-16 扫描 `TeamStrategic` 0 命中。
- [05-identity-logic.md](../05-identity-logic.md)：查过，无本类条目（L215–232 是 TModuleSelector 背景）。

### 11.3 工具口径

- `core/ndf.py`（只读解析）、`core/game_data.py`（VFS 12,093 个 ndfbin）、`core/schema_audit.py`、`core/ndf_build.py` / `core/ndf_edit.py`（编辑能力核对）。
- EXPR：自写 ReferenceTree（节点 `(u32 token, u32 oid, u32 count)`，子偏移 = node+12+rel）解析 15,874 条导出；#114270 无导出名，#114262 为 `$/GFX/Everything/WargameStrategicTeamUnitDescriptor`。
- 历史层：`edat.EdatContainer(<层>/NDF_Win.dat)` → everything.ndfbin → `ndf.Ndf`。
- EXE：pefile 段映射 + capstone 32 位只读；RTTI / 字符串 xref 来自 `re_rtti.txt` / `re_xrefs.pkl`。
- 本轮**未启动游戏、未改 NDF、未改 EXE**；只写本档 JSON + MD。
