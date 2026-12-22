# TTeamDeckModuleDescriptor — 经典 Wargame 队伍的 TeamDeck 模块（1 实例 · 只有 ControllerName）

> **状态**：`needs_test` · **置信度**：`推测`（结构 / 计数 / 引用 / 序列化 / 世界注册 / EXE 类证据 = 确定；运行期职责 = 推测）
> **档案**：[TTeamDeckModuleDescriptor.json](../../../data/modules/deep/TTeamDeckModuleDescriptor.json) · 2026-12-22 · `deep-teamdeck`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 strings / 30,258 top-level）全量只读复核；另对 VFS 的 12,093 个 `.ndfbin` 全量解析（0 异常）、逐对象核对 `world.ndfbin`，并对 `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…B50482ECDE`）做只读字节串 / RTTI / xref / capstone 检查。**本轮不启动游戏、不写 NDF/EXE，`tests` 全部 `not_run`。**
> **Timeline**：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`（goal 保持 paused，未调 update_goal）

## 0. 一句话

**名字是“队伍牌组模块”，对象里却没有任何牌组数据。** `TTeamDeckModuleDescriptor` 是 `TModuleDescriptor` 家族的 **controller-only** 队伍模块描述符：全类只声明 `ControllerName='TeamDeckController'`。唯一实例 `#114249` 直接被经典 Wargame 队伍模板 `TModularUnitDescriptor #114244`（`WargameTeamUnitDescriptor`，`WorldIndex=2`）以 `Modules[2]{TeamDeckModule}` 直挂；0 条 ObjectReference 出边，闭包就是自身。world.ndfbin 的名字级注册把它接到 **WorldIndex=2 世界（`TGameWorldDescriptor #63`）的控制器表 `Controllers[4]` → `#68`**；RTTI 另有运行期类 `TTeamDeckModule` / `TWargameLogicTeamDeckModuleData` / `TWargameLogicTeamDeckModuleIATo3D`。因此可把它读作“经典队伍装配一个 team-deck 运行时逻辑的 NDF 插头”；具体怎么用 deck、是否校验/缓存/按玩家，NDF 没有答案。

| 项目 | 全库复算结果 |
|---|---:|
| 类 / class_id | `TTeamDeckModuleDescriptor` / **281**（`0x119`） |
| 实例 | **1**：`#114249`（top=False，OBJE offset `17,336,281`，20 B） |
| 类计数排名 | **232 / 375**（单实例类共 144 个，与另外 143 个并列） |
| 声明属性 | **1**：`ControllerName`（prop **1599**，TableString） |
| 填充 | 1/1（100%）；未知 prop 0 |
| ControllerName | STRG 索引 **29591** → `TeamDeckController` |
| 入边 | **1**：`#114244.Modules[2]{TeamDeckModule}` → `#114249` |
| 出边 | 0 条 ObjectReference；闭包 = 自身（1 对象／1 类） |
| 共享 | **无对象共享**；`TeamDeckController` 与 `TeamDeckModule` 在 everything 各只用 1 次 |
| 世界注册 | `world.ndfbin` `TControllerNamesManager #0`、`TModuleNamesManager #2`、`TGameWorldDescriptor #63`（WorldIndex=2）→ 控制器描述符 **#68** |
| T-34-85M `#19914` 可达 | **0**（闭包 295 对象／107 类，交集 0） |

## 1. 它做什么 / 它在哪

`TTeamDeckModuleDescriptor` 是 `TModuleDescriptor` 家族里的一个 **controller-only 模块**：对象没有 `DescriptorId`、`_ShortDatabaseName`、`ClassNameForDebug`，只有一个 `ControllerName`，没有任何数字、布尔、文本或 ObjectReference 参数。它的全部数据只有：

| 属性 | 类型 | 值 | 说明 |
|---|---|---|---|
| `ControllerName` | TableString（4 B STRG 索引） | `29591` → `TeamDeckController` | 控制器实现名；被 world.ndfbin 的 `TeamDeckControllerName` / `#68.Name` 同名呼应 |

**唯一一条链**（全部，无第二处）：

```text
TUniteDescriptorConstantes #114243 (唯一实例, top=True, 0 条 NDF 入边)
└─ TeamUnitDescriptor → TModularUnitDescriptor #114244  "WargameTeamUnitDescriptor"  WorldIndex=2  top=True
     ├─ Modules[0] {TeamAirportModule                 → TModernWarfareTeamAirportModuleDescriptor #114247} "TeamAirportController"
     ├─ Modules[1] {TeamCurrencyManagerModule         → TTeamCurrencyManagerModuleDescriptor #114248}      "TeamCurrencyManagerController"
     ├─ Modules[2] {TeamDeckModule                    → TTeamDeckModuleDescriptor #114249}                 "TeamDeckController"  ← 本类
     │                                                      └─ ControllerName = "TeamDeckController" (STRG 29591)
     │                                                      └─ 0 条 ObjectReference 出边；闭包 = 自身
     ├─ Modules[3] {TeamProductionModule              → TWargameTeamProductionModuleDescriptor #114250}   "TeamProductionController"
     ├─ Modules[4] {ModernWarfareTechnologieManager   → TModernWarfareTechnologieManagerDescriptor #114251}"ModernWarfareTechnologieManagerController"
     ├─ Modules[5] {EventInfoManager                  → TWargameEventInfoManagerDescriptor #114252}        "EventInfoManagerController"
     ├─ Modules[6] {TeamDescription                   → TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253} "TeamDescriptionController"
     └─ Modules[7] {LinkAlliance                      → TLinkAllianceModuleDescriptor #114254}              "LinkAllianceController"（与 #114262 共享）
```

- 宿主 `#114244`：`_ShortDatabaseName='WargameTeamUnitDescriptor'`（idx 29582）、`WorldIndex=2`、`DescriptorId` 16 B = `00000000000000000000000032000000`（4×LE u32 `[0,0,0,50]`），4 个属性全填，top-level；**唯一入边**来自 `#114243.TeamUnitDescriptor`。其余 3 个 `TModularUnitDescriptor`（`#114245`/`#114262`/`#114263`）都没有 `TeamDeckModule` 槽。
- 从 `#114249` 出发的闭包 = **1 对象 / 1 类**（只有自身；`ControllerName` 是内联字符串，不是引用）。
- 从 `#114244` 出发 = **31 对象 / 15 类**；从 `#114243` 出发 = **37 对象 / 20 类**；都在本链上包含 `#114249`。
- 从 `#114262` 出发 = **8 对象 / 7 类**（不含本类）；从 `#114259` 出发 = **30 对象 / 21 类**。经典与战略两套队伍模板只在共享的 `#114254` 等少数对象上相交。
- 4 个宿主共 15 条 `Modules` 边 → 14 个模块对象；唯一多入边对象是 `#114254`（2 条）。`#114249` 入度 1，**不共享**。

### 1.1 四个 TModularUnitDescriptor 里只有 #114244 有牌组槽

| 宿主 | `_ShortDatabaseName` | WorldIndex | 模块数 | 槽 / 说明 |
|---|---|---:|---:|---|
| **#114244** | `WargameTeamUnitDescriptor` | 2 | 8 | **有 `TeamDeckModule → #114249`**（索引 2）；经典 Wargame Team |
| #114245 | `WargameAllianceUnitDescriptor` | 3 | 1 | 仅 `AllianceDescription → #114255`；经典 Alliance |
| #114262 | `WargameStrategicTeamUnitDescriptor` | 4 | 5 | `TeamStrategicActionModule`、`TeamCurrencyManagerModule`、`TeamDescription`、`ModernWarfareStrategicTeamInviteMode`、`LinkAlliance`；Army General 战略 Team，**没有牌组槽** |
| #114263 | `WargameStrategicAllianceUnitDescriptor` | 3 | 1 | 仅 `StrategicAllianceDescription → #114274`；战略 Alliance |

> 结论：按原版数据，**“队伍牌组模块”只装在经典 Wargame 的 Team 模板上**；不是每个单位都有的模块，也不是 Army General 战略队伍的一部分，更不在 Alliance 层。Army General 的 deck/作战群数据是否走另一条路不在本档证明范围。

### 1.2 world.ndfbin 的名字级注册（本轮直接对应）

`everything.ndfbin` 里没有 `TControllerNamesManager` / `TModuleNamesManager` / `TGameWorldDescriptor`；它们在 **`pc/ndf/patchable/gameplay/world.ndfbin`**（VFS 内 4,728 B；SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`；5 类 / 137 对象 / 234 STRG / 242 props / 13 top-level）。逐对象解析得到：

| world.ndfbin 对象 | 关键字段 / 值 |
|---|---|
| `TControllerNamesManager #0`（126 props） | `TeamDeckControllerName = STRG[125] = 'TeamDeckController'` |
| `TModuleNamesManager #2`（109 props） | `TeamDeckModuleName = STRG[232] = 'TeamDeckModule'` |
| `TEugGameModuleInstanceWorldControllerDescriptor #68` | `{Name='TeamDeckController', NeedIndexedModules=True, NeedUnitIds=True}` |
| `TGameWorldDescriptor #63` | `WorldIndex=2`；`Controllers=[64,65,66,67,68,69,70,71,72,73,74,75]`；**#68 在 index 4** |

`#63` 的 12 个 world controller 依次为：`TeamAirportController→#64`、`TeamCurrencyManagerController→#65`、`TechnogieController→#66`、`LockableContentTeamController→#67`、**`TeamDeckController→#68`**、`TeamProductionController→#69`、`ModernWarfareTechnologieManagerController→#70`、`EventInfoManagerController→#71`、`TeamUnitEffectController→#72`、`TeamDescriptionController→#73`、`TechnoRegistrarController→#74`、`LinkAllianceController→#75`。

world.ndfbin 的其余 `TGameWorldDescriptor` 都没有 `TeamDeckController`：

- `#60` WorldIndex=1（2 个 controller）、`#76` WorldIndex=3（仅 `AllianceDescriptionController #77`）、`#131` WorldIndex=4（5 个，是 Army General 战略队伍）、`#97` WorldIndex=5（33 个）、`#78` WorldIndex=6（未写 Controllers）、`#79` WorldIndex=7（6 个）、`#86` WorldIndex=8（6 个）、`#93` WorldIndex=9（3 个）、`#3` 无 WorldIndex（56 个）——**均无 TeamDeckController**。

所以：**`TeamDeckController` 只在 WorldIndex=2 的世界注册**，`TeamDeckModule` 槽名也只在世界 #63 的完整 controller 表中，与宿主 #114244 的 `WorldIndex=2` 对齐。`#68` 同时写 `NeedIndexedModules=True` 与 `NeedUnitIds=True`；这两个标志的运行时含义未验证（同世界 `#70` 只写 `NeedIndexedModules=True`、未写 `NeedUnitIds`）。

### 1.3 EXE / RTTI：它是什么、不是什么

`archive/shelved/reverse_engineering/re_rtti.txt` 给出同名的 4 个运行期/描述符 RTTI 类：

| RTTI 行 | 地址 | 类 |
|---|---|---|
| L8220 | `01EDE738` | `TTeamDeckModuleDescriptor`（`@IA@Eugen`；NDF 描述符类） |
| L8221 | `01EDE76C` | `TTeamDeckModule`（`@IA@Eugen`；运行期 module） |
| L13991 | `01FA89C0` | `TWargameLogicTeamDeckModuleData`（`@Eugen`） |
| L13992 | `01FA89F4` | `TWargameLogicTeamDeckModuleIATo3D`（`@Eugen`） |

只读 EXE 里还能找到：

- `'TTeamDeckModuleDescriptor'` @file `0x15bbba0`（VA `0x19bc7a0`）；xref 为 `push` @`0xbf6be3`，所在函数 `0xbf6b80` 分配 `0x18` B、传入 ctor `0xbf7be0`，ctor 调基类 `0xb05f30` 后写 vtable **`0x19bc6fc`**；工厂 `0xbf6b80` 又被 `0xbf7e81` 调用（注册路径）。vtable 被 `0xbf59c5`、`0xbf7c28` 两处写入（两个构造路径）。**这证明描述符是活跃的 native 类，而不是残留字符串。**
- `'TeamDeckControllerName'` @file `0x15a5e84`（VA `0x19a6a84`）← `push` @`0xa8443f`；`'TeamDeckModuleName'` @file `0x15acc3c`（VA `0x19ad83c`）← `push` @`0xb1d933`。
- **全 EXE 含 `TeamDeck` 的 ASCII 串只有 7 处**（file offsets 22699652、22727740、22789025、28171069、28171121、28999121、28999173），全部是注册字段名或类/RTTI 名；**没有** TeamDeck 专属 Lua/API 方法名、本地化/错误文本或独立字面量 `TeamDeckController`（只作为 `TeamDeckControllerName` 的前缀出现）。
- 运行期类名不是 375 个 NDF 类之一；不要按 `TTeamDeckModule` / `TWargameLogicTeamDeckModuleData` 到 schema 里找对象。注意 `ModernWarfare`/`Wargame` 前缀是历史命名（同属经典队伍的机场模块也叫 `TModernWarfareTeamAirportModuleDescriptor`），因此模式归属主要依据**唯一挂载位置 + WorldIndex=2 的 world 注册**，不是类名前缀。

**三档结论**：

| 层级 | 结论 | 依据 |
|---|---|---|
| **确定（结构）** | controller-only 描述符；唯一实例 `#114249`；`ControllerName='TeamDeckController'`；只被 `#114244.Modules[2]` 引用；闭包=自身；world #63/#68 同名注册；RTTI 4 个 TeamDeck 类名 | NDF 全量 + schema + world + EXE xref/RTTI |
| **强推断（语义）** | 它是经典 Wargame 队伍在运行期装配“牌组/Deck 逻辑”的 NDF 插头；`TTeamDeckModule` 持有某种 team-deck 运行期 state（`TWargameLogicTeamDeckModuleData` / `…IATo3D`） | 类名/ControllerName、唯一挂在经典 Team、WorldIndex=2 对应、RTTI 数据类名 |
| **未知** | 它到底持有哪些字段；是缓存当前 deck、按玩家收集 deck、校验 deck 合法性，还是别的队伍 deck 功能；何时调用；是否影响单人/AI 牌组 | NDF 无字段；EXE 无 TeamDeck 专属 API/本地化；未反编译、未实测（TTD-T6） |

### 1.4 它不管什么（别把牌组系统硬塞给它）

| 你可能想在这里找/改 | 实际在哪 |
|---|---|
| 牌组里有哪些单位、牌组内容 | `TShowRoomNdfDeck` / `TWargameDecks` / `TShowRoomNdfDeckManager` 等 ShowRoom 牌组数据（另有档案）；本类与它们 0 条 ObjectReference |
| 牌组合法性/约束（能不能选某国/某编成） | `TDeckConstraints` / `TShowRoomDeckRuleManager`（#121517 等） |
| 某类型/国家/年代的牌组奖励 | `TDeckRulesModifier`（45 实例，挂在 `TShowRoomDeckRuleManager` 下）等 |
| 这个队伍/联盟是哪一层 | 宿主 `TModularUnitDescriptor #114244`（`_ShortDatabaseName` / `DescriptorId` / `WorldIndex` / `Modules`） |
| 玩家当前所选牌组 | 运行期/大厅/存档/玩家 Profile；**NDF 静态数据里看不到** |
| 显示名字/图标/开关 | 本类没有；`ControllerName` 也不是显示文本 |

## 2. 唯一实例与序列化

| #id | top | class idx | 记录偏移 (doc.data) | 记录字节 | 属性 | 值 | 宿主 | 入边 |
|---:|---:|---:|---:|---:|---|---|---|---|
| **114249** | False | 281 | 17336281 | 20 | 1599 `ControllerName` | STRG 29591 → `TeamDeckController` | 经典 Team `TModularUnitDescriptor #114244` | `#114244.Modules[2]{TeamDeckModule}` |

分布：class 计数 **1**；按对象数并列排名 **232 / 375**（单实例类共 144 个）；1 个声明属性 **1/1 填充**、未知 prop 0；**top-level 0/1**；入边 1、ObjectReference 出边 0；闭包 **1 对象 / 1 类**；对象级共享 0。

### 2.1 序列化 X 光（实测字节，doc.data 偏移，含 40 B 文件头）

```text
19 01 00 00   class = 281 (0x119) TTeamDeckModuleDescriptor
3f 06 00 00   prop 1599 (ControllerName)
07 00 00 00   type 7 (TableString)
97 73 00 00   STRG[29591] = "TeamDeckController"
ab ab ab ab   END_MARK
```

记录 20 B，紧接下一对象 `#114250`（@17336301）。值字节偏移 17336293。**没有其它属性**。

### 2.2 引用 X 光

- **入边（1 条）**：`#114244` · `Modules[2]` 的 `T_MAP(34)` 键 `TableString STRG[29576]='TeamDeckModule'` → `ObjectReference(114249, 281)`。宿主 `Modules` 物理是 `T_LIST(17)`，8 项全是单键 `T_MAP`，**不是** `T_MAPLIST`、不是裸 ObjectReference、不是 `TModuleSelector`。
- **入边反查**：对全部 126,019 个对象的全部属性（含 List/Map 递归）扫描，指向 `#114249` 的 ObjectReference 只有这 1 条；指向它的 selector/filter 0 条，且全库 10,918 个 `TModuleSelector` 中没有 `ControllerName='TeamDeckController'` 的。
- **出边（0 条）**：唯一字段 `ControllerName` 是内联 `TableString`，不产生任何对象引用。
- **字符串使用**：`TeamDeckController`（29591）在 everything 的 TableString 属性值里只出现 1 次（本对象）；`TeamDeckModule`（29576）只出现 1 次（宿主 Modules[2] 的 key）；全库含 `TeamDeck` 的 STRG 只有这两条。
- **上游**：`TUniteDescriptorConstantes #114243`（唯一实例，top=True，0 条 NDF 入边；3 字段：`TeamUnitDescriptor→#114244`、`AllianceUnitDescriptor→#114245`、`GroupUnitDescriptor→#114246`）。常量单例自身 0 入边是“引擎按类/常量读取”，不是孤儿。
- **共享**：`#114249` 入度=1，不在 14 个模块对象的共享名单里（唯一共享的是 `#114254`：经典 `#114244.Modules[7]` 与战略 `#114262.Modules[4]`）。但宿主 `#114244` 是**经典队伍的全局模板**（不是每队一份），改它会影响该模式所有队伍（推断，未实测）。
- **T-34**：`#19914` 的 BFS 闭包 = 295 对象 / 107 类，与 `#114249` 闭包交集 0；T-34 的 25 槽里没有 `TeamDeckModule`。

### 2.3 世界对照：只有 WorldIndex=2 注册了 TeamDeckController

`world.ndfbin` 中 `TControllerNamesManager #0` 的 `TeamDeckControllerName='TeamDeckController'` 与 `TModuleNamesManager #2` 的 `TeamDeckModuleName='TeamDeckModule'` 是仅有的两个 TeamDeck 名字登记；`TGameWorldDescriptor #63`（WorldIndex=2）`Controllers[4]→#68` 是唯一包含该 controller 的世界控制器表。

| WorldIndex | TGameWorldDescriptor | 是否含 TeamDeckController |
|---:|---:|---|
| 1 | #60 | 否 |
| **2** | **#63** | **是（index 4 → #68，NeedIndexedModules=True，NeedUnitIds=True）** |
| 3 | #76 | 否（仅 AllianceDescriptionController） |
| 4 | #131 | 否（Army General 战略队伍的 5 个 controller） |
| 5 | #97 | 否 |
| 6 | #78 | 否（未写 Controllers） |
| 7 | #79 | 否 |
| 8 | #86 | 否 |
| 9 | #93 | 否 |
| 无 | #3 | 否（56 个其它 controller） |

## 3. 怎么用 / 怎么改

1. **定位**：表编辑器按类枚举 `TTeamDeckModuleDescriptor` → 唯一 `#114249`；或从 `#114243.TeamUnitDescriptor` → `TModularUnitDescriptor #114244`（`WargameTeamUnitDescriptor`）→ `Modules[2]{TeamDeckModule}` → `#114249`。它不在 T-34 可达闭包里，`/unit` 的 T-34 页点不到。
2. **先认清自己改的是什么**：本类只有 `ControllerName`。不要尝试在它上面改牌组内容、单位列表、牌组数量或玩家名单——这些字段不存在。想改 deck 内容/规则去 ShowRoom/Deck 类（`TShowRoomNdfDeck`、`TDeckRulesModifier`、`TShowRoomDeckRuleManager`、`TWargameDecks` 等，另有深档）。
3. **改 ControllerName**：唯一值是 `'TeamDeckController'`，对应 STRG 索引 29591。编辑器写字符串，不写 29591；不要写 EXE 注册字段名 `TeamDeckControllerName` / `TeamDeckModuleName`（那是 C++ 字段名，不是 NDF 值）。`NdfEditor.set_scalar` 不支持 TableString；需原地改 4 B 索引（同长度名字可整 4 B 覆盖），或 `core/ndf_build.add_string` 后回写索引并 rebuild。换名字/空串的后果未知（TTD-T2）。
4. **保持接线形状**：`#114244.Modules[2]` 必须是单键 `T_MAP {TableString→ObjectReference}`；键 `TeamDeckModule`（29576）、值 `(114249, class_id 281)`。它没有 `TModuleSelector`、没有 Selection/Default；不要按 selector 的形态改。
5. **克隆本类**：克隆 `#114249`（保持只有一个 `ControllerName`、`top=False`），把 `#114244.Modules[2]` 的 ObjectReference 指到 clone。想克隆整个策略模板：按 `TModularUnitDescriptor` 深档一起克隆 `#114244` 的 4 个属性、8 个模块及 `#114247.SupplyDescriptor→#22` / `#114248.PiggyBanks→#114258` / `#114252.HudSoundManager→#18436` 等子链，写新 16 B `DescriptorId`、唯一 `_ShortDatabaseName`、`WorldIndex=2`；新模块保持单键 map。
6. **给别的宿主加槽**：原版只有经典 Team `#114244` 有它；`#114245`/`#114262`/`#114263` 都没有。给别处加槽要先看 world：`TeamDeckController` 只在 WorldIndex=2 的 `#63` 表里（`#68`），**跨世界/跨宿主大概率不会实例化**（未测，TTD-T4）。同时 `world.#68` 与 everything 的模块表是两份数据；只改 everything 的 ControllerName 不会自动改 world 的 `#68.Name`。
7. **删除/改槽**：不做无对照的破坏性尝试；先按 TTD-T1/T3/T4 的一次性副本实验。不要动同宿主其它 7 槽，也不要动共享 `#114254`（虽然它与本类无直接关系）。
8. **改完核对**：`class_id=281`；恰一个 prop 1599 `ControllerName` 解析为 `TeamDeckController`；`#114244.Modules[2]` 的 key 仍是 `TeamDeckModule`、ObjectReference=(114249,281)；`#114249` top=False、0 条出边、不在 TOPO；`#114244` 仍被 `#114243.TeamUnitDescriptor` 引用，`WorldIndex` 仍为 2。

## 4. 坑（速查）

- **名不副实**：类名含 `Deck`，但只有 `ControllerName`；无 deck id/引用、牌组列表、单位/玩家/队伍号、数量、开关、本地化文本、`_ShortDatabaseName`、`DescriptorId`。不要补 schema 外的字段。
- **不是普通单位模块**：只挂在 `TModularUnitDescriptor #114244.Modules[2]`；T-34 `#19914` 不可达。不要加进 `TUniteAuSolDescriptor` / `TUniteDescriptor` 的 `Modules`。
- **不是 TModuleSelector**：全库 10,918 个 selector 中没有 `TeamDeckController`，指向 `#114249` 的 selector 为 0。它是直接挂载的 module descriptor。
- **四种名字别混**：槽名 `TeamDeckModule`（29576）／ControllerName `TeamDeckController`（29591）／类名 `TTeamDeckModuleDescriptor`／EXE 字段名 `TeamDeckControllerName`、`TeamDeckModuleName`。
- **schema 的 `samples=['29591']` 是 STRG 索引**，不是字面值；编辑写 `TeamDeckController`。
- **全局模板风险**：`#114249` 本身不共享，但宿主 `#114244` 是经典 Wargame 队伍的唯一全局模板（`#114243.TeamUnitDescriptor` 唯一引用）；改模板影响该模式所有队伍（推断）。先备份、一次性副本。
- **world 世界门控**：`TeamDeckController` 只在 `world.ndfbin` 的 `TGameWorldDescriptor #63`（WorldIndex=2）里，`#68` 的 `NeedIndexedModules=True`、`NeedUnitIds=True`；其它世界 no。不要把 `#114249` 直接加到 `#114262`（WorldIndex=4）期望同效。
- **`NeedIndexedModules`/`NeedUnitIds` 含义未验证**：同世界 `#70` 未写 `NeedUnitIds`；不能由此断言“本模块一定按单位 id 建索引”。
- **没有第二个原版 ControllerName**；换成未知/空串会如何未知。
- **没有 `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug` / top-level / EXPR**；这些只在宿主上。克隆本类不要补，保持 `top=False`。
- **别与牌组规则/内容混淆**：`TDeckRulesModifier`、`TShowRoomNdfDeck`、`TWargameDecks` 等是 deck 侧数据；本类对它们 0 条引用。`#114249` 与它们只有“名字里都有 Deck”的关系。
- **E-001**：本类没有 `0x09+0xAAAAAAAA` import 字段，唯一字段是 TableString（0x07）；不要用旧工具的 TRAN 名字替代索引解析。
- **VFS 只有 1 个实例**：全 VFS 12,093 个 ndfbin 仅 `pc/ndf/patchable/gfx/everything.ndfbin` 有本类；`TeamDeck` 字样只在 everything 与 `world.ndfbin`。不要认为有别的原版副本。
- **RTTI 里的 `TTeamDeckModule` / `TWargameLogicTeamDeckModuleData` / `…IATo3D` 不是 NDF 类**；不要在 375 类 schema 里找它们。

## 5. 实验规格（`tests` 全部 `not_run`；详见 JSON）

| id | 做什么 | 判读 |
|---|---|---|
| **TTD-T1** | 一次性副本只删 `#114244.Modules[2]{TeamDeckModule→#114249}`，保留其余 7 槽；启动经典 Wargame，走牌组选择→选 deck→开局→部署/增援，记录日志 | 牌组相关异常→经典队伍 deck 运行时入口；全正常→可能只是旧残留或走别的路径；不能开局/崩溃→该槽必需 |
| **TTD-T2** | 克隆 `#114249` 仅改 ControllerName：A→`TeamProductionController`；B→`TeamDescriptionController`；C→`NoSuchTeamDeckController`；D→空/删属性；各自只让宿主指向 clone | 出现他功能/报错→ControllerName 是分派键；被忽略/报错/崩溃→合法值域；空值是否必填 |
| **TTD-T3** | 改槽键：`TeamDeckModuleX` / `TeamDeckController` / 追加重复 `TeamDeckModule` / 改任意键仍指 `#114249`；各单独副本 | 失效→槽名参与分派（与 `TeamDeckModuleName` 绑定）；正常→只是标签；重复键容错 |
| **TTD-T4** | 克隆 `#114249` 追加到战略队伍 `#114262`、经典联盟 `#114245`、战略联盟 `#114263` 的 Modules；不动 world。可选：再把 `world #131` 追加 `#68` | world 控制器表是否硬门槛；预期跨世界无效（可能忽略/报错） |
| **TTD-T5** | 克隆 `#114249`，只把 `#114244.Modules[2]` 指到 clone，保留原对象；启动经典遭遇战 | clone 生效→由宿主引用驱动；无效→可能有按对象 id 的隐藏注册；核对 top=False |
| **TTD-T6** | 只读调试器/日志定位 classic team 上 `TTeamDeckModule` 与 `TWargameLogicTeamDeckModuleData` 实例，记录大小/字段/vtable；牌组选择前后、不同玩家/队伍比较；查它是否读 `TShowRoomNdfDeck`/`TDeckRulesModifier`/`TWargameDecks` | 字段有 deck id/指针/玩家映射→确认队伍牌组语义；只有计数器/未实例化→需重估 |
| **TTD-T7** | world 一次性副本：克隆 `#68` 得 `#68'` 并把 `#63.Controllers[4]` 指向它；分别只改 `NeedIndexedModules=False` 或 `NeedUnitIds=False`；启动经典 Wargame | 判断两个 flag 是否影响模块创建/索引；无变化→只对别的 controller 有意义 |

## 6. 未知 / 待测（open questions 节选）

1. **TeamDeckController / TTeamDeckModule / TWargameLogicTeamDeckModuleData 到底做什么**：持有本队所选 deck id/指针？按玩家收集 deck？校验 deck 合法性？还是别的队伍 deck 功能？NDF 无字段、EXE 无 TeamDeck 专属方法串；需 TTD-T6。
2. **为什么只有经典 Team `#114244` 有**，而 Army General 战略队伍 `#114262` 的 5 槽没有？Army General 的 deck（`TStrategicMapDeck` 等）是不是走另一条路径？
3. **哪个是真正的分派键**：ControllerName、槽名、模块类、world controller 名四者谁决定装配？（TTD-T2/T3）
4. **删槽后果**：仅丢某个 deck 功能/UI，还是无法开局/读档/崩溃？
5. **`#68` 的 `NeedIndexedModules=True`、`NeedUnitIds=True` 是什么含义**；为何同世界 `#70` 没写 `NeedUnitIds`？是否暗示本模块按单位 id 建索引（追踪牌组内单位）？
6. **静态 NDF 无 deck 内容引用**：当前所选 deck 从 `TShowRoomNdfDeck` / `TWargameDecks` / Profile / 房间设置哪里传入？`…TeamDeckModuleData` 是否缓存 deck 对象或 deck code？
7. **是否存在第二个合法 ControllerName 或模式切换实现**（Army General 用另一个 controller）？原版数据只有 `TeamDeckController` 一个值。
8. **未知/空 ControllerName、未知/重复槽名**：忽略、报错还是崩溃？
9. **版本差异**：本档只验证当前安装版（数据 131544）的 everything/world 与给定 EXE；其它版本/平台/DLC 是否有额外实例/注册未知。
10. **与同宿主其它 7 模块的顺序/依赖**：deck 选择是否必须先于 TeamProduction/TeamCurrency 等？静态 0 条引用，未测。
11. **`TeamDeck` 只有 4 个 RTTI 名，没有专属 `…Logic` 类/API 串**：逻辑在通用 TeamModule 层，还是旧版残留？`TTeamDeckModule` 的存在支持前者，但未反编译确认。

## 7. 证据 / 来源（节选）

- **数据**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG；SHA-256 `6b829a65…9dc2c8`）全量只读：本类 class_id **281**，1 实例 `#114249`（top=False，@17,336,281，20 B），1 个 prop 1599 `ControllerName`=STRG 29591→`TeamDeckController`；1/1 填充、未知 prop 0；入边 1（`#114244.Modules[2]{TeamDeckModule}`）、出边 0、闭包自身。
- **schema 交叉**：[schema_reference.json](../../../data/reports/schema_reference.json) objects=1 / ControllerName used=1 total=1 fill=1.0 samples `['29591']`；`class_schema_all.json` objects=1 property_count=1；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L574（1 实例 / 1 属性 ControllerName）；`component_audit.json` count=1、sample_ids `[114249]`、props.ControllerName.samples `['TeamDeckController']`。
- **宿主/上游**：`#114244` `_ShortDatabaseName='WargameTeamUnitDescriptor'`、`WorldIndex=2`、`DescriptorId` 16 B `…32…`、Modules 8 槽；`#114243` TUniteDescriptorConstantes 3 字段 → `#114244`；其余 3 个 TModularUnitDescriptor 无此槽；4 宿主共 15 槽边 → 14 模块对象，唯一共享 `#114254`。
- **world**：`pc/ndf/patchable/gameplay/world.ndfbin`（4,728 B；SHA-256 `22ff6498…ebec7e`）→ `TControllerNamesManager #0.TeamDeckControllerName='TeamDeckController'`（STRG 125）、`TModuleNamesManager #2.TeamDeckModuleName='TeamDeckModule'`（STRG 232）、`TGameWorldDescriptor #63`（WorldIndex=2）`Controllers[4]→#68 {Name='TeamDeckController', NeedIndexedModules=True, NeedUnitIds=True}`；其它 world 无。
- **VFS**：12,093 个 `.ndfbin` 全部解析成功（0 异常，约 13.5 s）；本类只在 `pc/ndf/patchable/gfx/everything.ndfbin`（1 个）。
- **EXE**：`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…B50482ECDE`）→ 类名 `0x15bbba0`（VA `0x19bc7a0`，xref @`0xbf6be3`，工厂 `0xbf6b80`，ctor `0xbf7be0`，vtable `0x19bc6fc`）；`TeamDeckControllerName` @`0x15a5e84`（xref @`0xa8443f`）、`TeamDeckModuleName` @`0x15acc3c`（xref @`0xb1d933`）；全 EXE 含 `TeamDeck` 的串仅 7 处，无专属 API/本地化。
- **RTTI**：`re_rtti.txt` L8220 `TTeamDeckModuleDescriptor`、L8221 `TTeamDeckModule`、L13991 `TWargameLogicTeamDeckModuleData`、L13992 `TWargameLogicTeamDeckModuleIATo3D`。
- **文档/社区**：[DEEP_PLAN.md](../DEEP_PLAN.md) §2；[DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001（本类无 import 字段，不受影响）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §4.2（Modules 的 MapList 与直挂形态）；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.2 / §4.2；[TModularUnitDescriptor.md](TModularUnitDescriptor.md)（4 宿主/15 槽/14 模块）；[TTeamCurrencyManagerModuleDescriptor.md](TTeamCurrencyManagerModuleDescriptor.md)、[TModernWarfareTechnologieManagerDescriptor.md](TModernWarfareTechnologieManagerDescriptor.md)、[TLinkAllianceModuleDescriptor.md](TLinkAllianceModuleDescriptor.md)、[TModernWarfareStrategicTeamInviteModeModuleDescriptor.md](TModernWarfareStrategicTeamInviteModeModuleDescriptor.md)（同族/世界注册口径）。
- **查过、无本类专条**：`archive/research` 四个研究仓 1,470 个 md/txt/json/py/h/cpp 等文件 grep `TeamDeck`/`TTeamDeck` 0 命中；旧 `docs/modules/00-overview.md`、`03-visual.md`、`05-identity-logic.md` 0 命中；`WGRD-Mod-Toolkit` 的 `guides/decks.md` 只讲 ShowRoom deck 规则；web_search `TTeamDeckModuleDescriptor` / `TeamDeckController` / `TWargameLogicTeamDeckModuleData` 无 WGRD 权威页；[TK3600's cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets) 只记 `world.ndfbin` 的 `TEugGameModuleInstanceWorldControllerDescriptor` 控制器列表（124）与 `TDeckRulesModifier`，未提本类。

---

*结构 / 计数 / 引用 / 序列化 / 世界注册 / EXE 类证据：对 `data/ndf/everything.ndfbin` 等只读复算，确定；运行期语义：推测。所有实验 `not_run`。*
