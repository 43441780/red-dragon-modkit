# TModernWarfareTechnologieManagerDescriptor — 现代战争技术管理器（队伍级科技/解锁 controller-only 模块）

> **状态**：`needs_test` · **置信度**：`推测`（结构、计数、引用 = 确定；运行期语义 = 强推断，未实测）
> **档案**：[TModernWarfareTechnologieManagerDescriptor.json](../../../data/modules/deep/TModernWarfareTechnologieManagerDescriptor.json) · 2026-12-22 · `deep-techmanager`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top-level）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。另从 `data/orig/_ndfL_131544.orig` 只读抽出 `pc/ndf/patchable/gameplay/world.ndfbin`（4,728 B；SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`；137 对象 / 5 类 / 242 属性 / 234 STRG / 13 top-level / 9 EXPR），并对 `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）做只读 ASCII / RTTI / xref / capstone 反汇编。**本轮未启动游戏、未改 NDF/EXE；`tests` 全部 `not_run`。**

## 0. 一句话

**`TModernWarfareTechnologieManagerDescriptor` 是挂在经典 Wargame 队伍模板上的 controller-only 小模块：全类只声明一个 `ControllerName = 'ModernWarfareTechnologieManagerController'`，唯一实例 `#114251` 被 `TModularUnitDescriptor #114244.Modules[4]` 以 `'ModernWarfareTechnologieManager'` 槽直挂。它本身没有科技树、成本或解锁表；跨文件的 `world.ndfbin` 注册与 EXE 脚本 API / 枚举指向一个队伍级「科技/解锁条目」管理器（`InitTechnoTree`、`CreateTechnoFromDescriptorIFN`、`SetUnitBlockedStatus`、`TTechnologie.IsKnown/GetStatus` 等），但真实行为与是否在零售版启用未实测。**

| 项目 | 全库复算结果 |
|---|---|
| 类 / class_id | `TModernWarfareTechnologieManagerDescriptor` / **283** |
| 实例 | **1**：`#114251`（top=False；offset 17,336,321） |
| 类计数排名 | 232 / 375（单实例类共 144 个，与另外 143 个并列） |
| 声明属性 | **1**：`ControllerName`（prop 1601，TableString） |
| 填充 | 1/1（100%）；实际 prop 也 1 个 |
| 唯一值 | `ModernWarfareTechnologieManagerController`（STRG 29593） |
| 入边 | **1**：`#114244.Modules[4]{ModernWarfareTechnologieManager}` |
| 出边 | 0 条 ObjectReference；闭包 = 自身（1 对象 / 1 类） |
| TModuleSelector | 0 个（全库无这个 controller 的 selector；Default→#114251 也 0） |
| top-level / EXPR | False / 无导出名（#114244 有 `$/GFX/Everything/WargameTeamUnitDescriptor`） |
| world.ndfbin 名字级注册 | `TControllerNamesManager #0`、`TModuleNamesManager #2`、`TGameWorldDescriptor #63`（`ModernWarfareTeamWorldDescriptor`，WorldIndex=2）Controllers[6]→`#70` |
| T-34-85M `#19914` 可达 | **否**（0 条路径） |

## 1. 它做什么 / 它在哪

`TModuleDescriptor` 家族的 **controller-only** 队伍模块描述符：全类只声明一个 `ControllerName`。NDF 里它只回答“运行时由哪个 controller 实现”，没有科技点、成本、前置条件、解锁列表或本地化文本。必须分两层读：

- **NDF 数据层**：唯一实例 `#114251 = {ControllerName: TableString "ModernWarfareTechnologieManagerController"}`；只有 1 条入边（Team 模板 `#114244.Modules[4]`），0 条 ObjectReference 出边，闭包=自身。
- **运行时层（推断）**：EXE 的脚本 API + 枚举 + `world.ndfbin` 的注册表说明它属于**队伍级 tech / unlock 管理器**；`everything.ndfbin` 没有任何科技定义表，真实行为、触发时机与是否在零售版启用未实测。

```text
TUniteDescriptorConstantes #114243  (class 277；top=True；0 NDF 入边)
└─ TeamUnitDescriptor → TModularUnitDescriptor #114244  WargameTeamUnitDescriptor  WorldIndex=2
     EXPR $/GFX/Everything/WargameTeamUnitDescriptor ；Modules[8]（全部直挂）
     [0] TeamAirportModule               → TModernWarfareTeamAirportModuleDescriptor #114247
     [1] TeamCurrencyManagerModule       → TTeamCurrencyManagerModuleDescriptor #114248
     [2] TeamDeckModule                  → TTeamDeckModuleDescriptor #114249
     [3] TeamProductionModule            → TWargameTeamProductionModuleDescriptor #114250
     [4] ModernWarfareTechnologieManager → TModernWarfareTechnologieManagerDescriptor #114251  ★本类
     │       ControllerName（TableString idx 29593）="ModernWarfareTechnologieManagerController"
     │       └─ 0 条 ObjectReference 出边；闭包 = 自身
     [5] EventInfoManager                → TWargameEventInfoManagerDescriptor #114252
     [6] TeamDescription                 → TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253
     [7] LinkAlliance                    → TLinkAllianceModuleDescriptor #114254

TModernWarfareUniteDescriptorConstantes #114259 → ModernWarfareStrategicTeamDescriptor → TModularUnitDescriptor #114262
     WargameStrategicTeamUnitDescriptor；WorldIndex=4；Modules[5]（全部直挂）
     [0] TeamStrategicActionModule → #114270
     [1] TeamCurrencyManagerModule → #114271（PiggyBanks #114275/#114276）
     [2] TeamDescription → #114272
     [3] ModernWarfareStrategicTeamInviteMode → #114273
     [4] LinkAlliance → #114254
     （没有 ModernWarfareTechnologieManager 槽）
```

> 同族对照：[TLinkAllianceModuleDescriptor.md](TLinkAllianceModuleDescriptor.md) 的 `#114254` 同时被经典/战略 Team 共享；本类 **不共享**，只在经典 Team `#114244`。`#114245`（经典 Alliance）、`#114262`（战略 Team）、`#114263`（战略 Alliance）都没有本槽。4 个宿主/15 条 Modules 边/14 个模块对象/13 个模块类/12 个 ControllerName 与 batch26 深档一致。

### 1.1 `world.ndfbin` 的名字级接线（非 ObjectReference）

本类唯一的值不是随便的字符串：`world.ndfbin`（从 `_ndfL_131544.orig` 只读抽出）把它登记进 3 张世界表。

```text
world.ndfbin（data/orig/_ndfL_131544.orig → pc/ndf/patchable/gameplay/world.ndfbin）
TControllerNamesManager #0  EXPR $/Gameplay/World/ModernWarfareControllerNamesDescriptor
   .ModernWarfareTechnologieManagerControllerName = "ModernWarfareTechnologieManagerController"
TModuleNamesManager #2（无 EXPR）
   .ModernWarfareTechnologieManagerModuleName     = "ModernWarfareTechnologieManager"
TGameWorldDescriptor #63  EXPR $/Gameplay/World/ModernWarfareTeamWorldDescriptor  WorldIndex=2
   .Controllers[6] → #70 TEugGameModuleInstanceWorldControllerDescriptor
        Name = "ModernWarfareTechnologieManagerController"
        NeedIndexedModules = True
        NeedUnitIds       = （未写）
```

- `world.ndfbin` 统计：137 对象 / 5 类（`TControllerNamesManager`×1、`TModuleNamesManager`×1、`TModularUnitIdAllocatorBankDescriptor`×1、`TGameWorldDescriptor`×10、`TEugGameModuleInstanceWorldControllerDescriptor`×124）/ 242 属性 / 234 STRG / 13 top-level / 9 EXPR。
- `TControllerNamesManager #0`：126 个字段（126 个唯一值）；目标字段 `ModernWarfareTechnologieManagerControllerName='ModernWarfareTechnologieManagerController'`。
- `TModuleNamesManager #2`：109 个字段（108 个唯一值）；目标字段 `ModernWarfareTechnologieManagerModuleName='ModernWarfareTechnologieManager'`。
- `TGameWorldDescriptor #63`：12 个 controller（`[64..75]`），`Controllers[6]` → **#70**；同组含 `#66 TechnogieController`（旧拼写）、`#74 TechnoRegistrarController` 两个遗留 controller。
- `#70` 的 flags 只有 `NeedIndexedModules=True`；`NeedUnitIds` 缺省（124 个 world controller 中 81 个有 `NeedUnitIds=True`、43 个只有 `NeedIndexedModules`）。
- **WorldIndex 对齐**（10 个 TGameWorldDescriptor；括号内为 controller 数）：
  - 无 WorldIndex → `#3` `ModernWarfareUnitsWorldDescriptor`（56）
  - 1 → `#60` `ModernWarfareGroupsWorldDescriptor`（2）；2 → `#63` `ModernWarfareTeamWorldDescriptor`（12）；3 → `#76` `ModernWarfareAllianceWorldDescriptor`（1）
  - 4 → `#131`（5，战略队伍组：TeamDescription / StrategicTeamInviteMode / TeamStrategicAction / StrategicTeamCurrencyManager / LinkAlliance）；5 → `#97`（33，动态战役/battle group）；6 → `#78` `ModernWarfareFormationWorldDescriptor`（0）；7 → `#79` Fires（6）；8 → `#86` Smokes（6）；9 → `#93`（3，Victory）
  - 与 TModularUnitDescriptor 的 WorldIndex 分布 `1=Group(#114246)`、`2=Team(#114244)`、`3=Alliance(#114245/#114263)`、`4=StrategicTeam(#114262)` 逐项对齐（深档以前只有分布推断，本轮得到 world.ndfbin 的独立佐证）。
  - 本 controller **只在 #63 TeamWorld（WorldIndex=2）**；#131 战略队伍组没有它。
- 注册表/世界表是**名字级**（TableString 比较 / 字段名）而不是 NDF ObjectReference：没有边从 `#114251` 指向 `world.ndfbin`。

### 1.2 为什么读成“队伍级科技/解锁管理器”

1. **命名**：`TModernWarfareTechnologieManagerDescriptor` / `ModernWarfareTechnologieManagerController` / `TModernWarfareTechnologieManager`（法语 Technologie = 技术/科技）；`TTeam.GetTechnologieManager` 是 TTeam 的方法名。
2. **脚本 API（EXE 0x9F1000–0x9F2100 注册段）**：`TModernWarfareTechnologieManager` 的方法有 `InitTechnoTree`、`CreateTechnoFromDescriptorIFN`、`DescriptorToTechno`、`SetUnitBlockedStatus`、`SetAllUnitBlockedStatus`、`GetTeam`；配套 `TTechnologie`（`IsKnown`/`GetStatus`/`IsShownInMenu`/`GetDescriptor`）、`TTechnologieStatus`（`Enabled`/`Availability`）、`TTechnologieListener.OnStatusChanged`；全局 `_front_technologie_manager.LoadTechno`。这些名字的组合像一个“从描述符建 tech 树 → 设置单位是否 blocked → 给菜单/监听者状态”的队伍管理系统。
3. **枚举**（EXE 类型枚举表）：`TechnoAvailability = {NeedsTechno:0, Available:1, Known:2, Obsolete:3}`；`TechnoBlockedStatus = {Grayed:0, Hidden:1, Enabled:2}`。明确有“解锁可用性 / 阻塞显示状态”的域。
4. **世界层位置**：只在 `TGameWorldDescriptor #63`（TeamWorld，WorldIndex=2）的 controller 名单里，与 Team 级模块同组；不在战略队伍组 #131。
5. **反证/边界**：`everything.ndfbin` 没有科技定义、成本、条件、树或表；全 NDF 含 Techno 的 STRG 只有槽名与 controller 名两条。`TTechnoLevelDescriptor` / `TTechnoTree` / `TTechnoManagerModuleDescriptor` / `TTechnoRegistrarModuleDescriptor` 等“研究树/注册器”类只在 EXE RTTI 中，不在 375 NDF 类。

| 能确定（NDF / 静态） | 推断（未实测） |
|---|---|
| class 283、唯一 #114251、top=False、无 EXPR、只有 prop 1601 `ControllerName='ModernWarfareTechnologieManagerController'` | 它是“队伍→科技/解锁”管理器的 controller 描述符 |
| 唯一入边 #114244.Modules[4]（槽名 `ModernWarfareTechnologieManager`）；0 出边；T-34 不可达 | 每支经典 Wargame 队伍各实例化一份 / 或全队共用一个模板；触发时机未知 |
| `world.ndfbin` 的 ControllerName/ModuleName 注册表 + TeamWorld #63 的 #70 + 标志 NeedIndexedModules | 名字注册是硬性白名单？ControllerName 换错的后果未知 |
| EXE 脚本 API 名 + 枚举 + `TTechno*`/`TUpgrade*` RTTI | 具体“科技”是 per-unit 解锁还是独立科技树；当前零售版是否启用 |

## 2. 唯一实例与接线

### 2.1 对象本身

| 项 | 值 |
|---|---|
| id / class_id | `#114251` / 283 |
| top-level | `False`（不在 TOPO） |
| EXPR 导出 | 无（ReferenceTree 15,874 个绑定，无 114251） |
| `n.objects[114251].offset` | 17,336,321（解压后 `n.data`） |
| 序列化（20 B） | `1b 01 00 00 | 41 06 00 00 | 07 00 00 00 99 73 00 00 | ab ab ab ab` |
| 解析 | class_id=0x11b(283)；prop=0x641(1601)；type=T_TABLESTRING(7)；STRG idx=0x7399(29593)；END_MARK |
| props | 只有 `[1601]`；无其它隐藏属性 |
| `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug` | **都没有**；不要补 |
| 值 | `STRG[29593] = "ModernWarfareTechnologieManagerController"` |

### 2.2 宿主与上游

| 项 | 值 |
|---|---|
| 直接宿主 | `TModularUnitDescriptor #114244`（class 278，`_ShortDatabaseName='WargameTeamUnitDescriptor'`，top=True，`WorldIndex=2`） |
| 宿主 Modules | 8 项（0 基）：`[0] TeamAirportModule`、`[1] TeamCurrencyManagerModule`、`[2] TeamDeckModule`、`[3] TeamProductionModule`、**`[4] ModernWarfareTechnologieManager`**、`[5] EventInfoManager`、`[6] TeamDescription`、`[7] LinkAlliance` |
| 槽键 / 值 | map 键 `'ModernWarfareTechnologieManager'`（STRG 29578）→ ObjectReference `(114251, 283)` |
| 上游常量 | `TUniteDescriptorConstantes #114243`（class 277，唯一，top=True，0 NDF 入边）的 `TeamUnitDescriptor → #114244`（该字段在 #114243 中唯一引用 #114244） |
| 宿主 EXPR | `$/GFX/Everything/WargameTeamUnitDescriptor` |
| 宿主 DescriptorId | 16 B = `00000000000000000000000032000000`（4×LE u32 = (0,0,0,50)） |
| 宿主闭包 | 31 对象 / 15 类；#114243 闭包 37 对象 / 20 类 |

**其它 3 个 TModularUnitDescriptor 都没有本槽**：`#114245` `WargameAllianceUnitDescriptor`（WorldIndex=3，1 槽）、`#114262` `WargameStrategicTeamUnitDescriptor`（WorldIndex=4，5 槽）、`#114263` `WargameStrategicAllianceUnitDescriptor`（WorldIndex=3，1 槽）。#114251 不是 `#114262` 的模块。

### 2.3 TOPO / EXPR：没有自身名字入口

- `#114251` **top=False**、**0 个 EXPR 导出**。它不是按名字拿的对象；`m.find('...')` 之类按 `ClassNameForDebug` / 导出名查找都找不到它（本类也没有 `_ShortDatabaseName`）。
- 从宿主走：`$/GFX/Everything/WargameTeamUnitDescriptor` → `#114244` → `Modules[4]`；或按类枚举（`python core/ndf_explore.py class-objs TModernWarfareTechnologieManagerDescriptor` → `#114251`）。
- 只有 #114244 有 EXPR；#114243 没有 EXPR（按类/常量单例读）。#114251 的 top=False 与 TLinkAlliance 的 #114254 相同。

### 2.4 world.ndfbin 细节（只读抽出）

| 对象 | 关键字段 |
|---|---|
| `TControllerNamesManager #0`（EXPR `$/Gameplay/World/ModernWarfareControllerNamesDescriptor`） | 126 字段；`ModernWarfareTechnologieManagerControllerName = 'ModernWarfareTechnologieManagerController'`（同文件还有 `TechnogieControllerName='TechnogieController'`、`TechnoRegistrarControllerName='TechnoRegistrarController'` 等旧名） |
| `TModuleNamesManager #2`（无 EXPR） | 109 字段 / 108 唯一值；`ModernWarfareTechnologieManagerModuleName = 'ModernWarfareTechnologieManager'`。还有 `TeamTechnologieModuleName='TeamTechnologieModule'`、`TechnoManagerModuleName='TechnoManager'`、`TechnoRegistrarModuleName='TechnoRegistrar'` 等遗留名（everything 的 78,266 条 Modules 槽中 0 次使用） |
| `TGameWorldDescriptor #63`（EXPR `$/Gameplay/World/ModernWarfareTeamWorldDescriptor`，WorldIndex=2） | `Controllers` 12 项 = `[64,65,66,67,68,69,70,71,72,73,74,75]`；`[6]` → `#70` |
| `TEugGameModuleInstanceWorldControllerDescriptor #70` | `Name='ModernWarfareTechnologieManagerController'`；`NeedIndexedModules=True`；无 `NeedUnitIds` |

`TControllerNamesManager` / `TModuleNamesManager` 都 top=True，是全局注册表。world 文件里共有 124 个 `TEugGameModuleInstanceWorldControllerDescriptor`，其中 43 个只写 `NeedIndexedModules`（#70 是一个）；`NeedUnitIds` 未写不能当成显式 False，只能记为缺省。

**跨文件关系是名字级**：`#114251.ControllerName` 的字符串 = `TControllerNamesManager` 的字段值 = world controller #70 的 Name；`#114244.Modules[4]` 的槽键 = `TModuleNamesManager` 的字段值。这里没有 ObjectReference，不能做对象级“引用谁”的 BFS。

## 3. 全部声明属性（1 个）

| 来源 | 结果 |
|---|---|
| `data/reports/schema_reference.json` | `objects=1`；仅 `ControllerName`：TableString，used=1/total=1/fill=1.0，samples=`['29593']`，meaning=`模块控制器名`（curated） |
| `data/schema/unit_schema/class_schema_all.json` / `archive/shelved/bigmek_data/schema/class_schema_all.json` | objects=1；property_count=1；ControllerName TableString occurrences=1 |
| `docs/UNIT_SCHEMA.md` L576 | `| TModernWarfareTechnologieManagerDescriptor | 1 | 1 | ControllerName |` |
| 实际对象 `#114251` | props 只有 `[1601]`，TableString idx 29593 → `ModernWarfareTechnologieManagerController` |

### 3.1 `ControllerName`（prop 1601，TableString，1/1）

- **含义**：模块控制器分派名。引擎按这个字符串找运行时 controller；对 `#114251` 为 `'ModernWarfareTechnologieManagerController'`。它同时出现在 `world.ndfbin` 的 `TControllerNamesManager #0`（作为 `ModernWarfareTechnologieManagerControllerName` 字段值）和 `TGameWorldDescriptor #63.Controllers[6]→#70.Name`。
- **不是什么**：
  - 不是槽名：槽名是宿主 `#114244.Modules[4]` 的 map 键 `'ModernWarfareTechnologieManager'`（STRG 29578）。
  - 不是类名：类名是 `TModernWarfareTechnologieManagerDescriptor`（运行时脚本类名是 `TModernWarfareTechnologieManager`，不带 `Controller`）。
  - 不是 EXE 注册变量名：EXE 的是 `ModernWarfareTechnologieManagerControllerName` / `ModernWarfareTechnologieManagerModuleName`（多 `Name`/`ModuleName` 后缀，NDF 值不带）。
  - 不是玩家可见文本，无本地化 hash，**不是 ObjectReference**（内联 4 B STRG 索引，不产生图边）。
- **全库值分布**：1 实例 / 1 值；STRG 29593。该字符串在 everything 的属性值里出现 **1 次**（就是 #114251）；`ModernWarfareTechnologieManager`（29578）作为 map key 也出现 **1 次**（就是 #114244.Modules[4].k）。全 30,362 个 STRG 串中含 `techno`（不区分大小写）的只有这两条。
- **编辑注意**：编辑器/工具里显示和写入的应是字符串 `ModernWarfareTechnologieManagerController`；`samples: ["29593"]` 是 STRG 索引，不是值，不要写 `29593`。本类没有第二个原版值；未知 / 空串 / 换成其它已注册 controller 的后果都未测（TTM-T2）。
- **注册表核对**：全库 74 种 `ControllerName` 值有 73 种能在 `TControllerNamesManager #0` 找到（唯一例外 `TurretSkeletonController` 130 次；registry 缺它但 world controller #53 存在）；本类在表内。`everything` 的 64 种 Modules 槽键（78,266 条）全部在 `TModuleNamesManager #2` 的 108 个唯一值内。**在表内 ≠ 可任意替换**，未知值被忽略、报错或崩溃均属未测。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（全库恰 1 条）

| 来源对象 | 来源类 | 槽（0 基） | STRG | → 目标 |
|---|---|---|---:|---:|
| `#114244` | `TModularUnitDescriptor` | `Modules[4]` | `ModernWarfareTechnologieManager`（29578） | `#114251` |

- 12.6 万对象、所有 `T_LIST/T_MAP/T_MAPLIST/T_MAP` 递归扫描：指向 `#114251` 的 ObjectReference **恰 1 条**。
- 全库 10,918 个 `TModuleSelector` 里没有 `ModernWarfareTechnologieManagerController`，也没有 Default/Descriptor 指向 `#114251`。
- 上游：`#114243.TeamUnitDescriptor→#114244` 是 #114244 的唯一入边；#114243 自己 0 入边、top=True。

### 4.2 出边 / 共享

- **出边 0**（唯一字段是 TableString）；BFS 闭包 = `{#114251}`（1 对象 / 1 类）。无子模块。
- **无对象级共享**：只有 1 个宿主（#114244）、1 条入边；不像 #114254 那样跨宿主共享。
- **但它是模板级**：#114244 是 top-level 的 Team 模板（被 #114243 的字段唯一指向），所有经典 Wargame 队伍大概率共用同一模板/描述符 → 原地改 #114251 的 ControllerName 或删槽会影响所有经典 Team（推断，未实测）。需要单边隔离就 clone 整条链（见 §6）。
- #114251 在模板里是叶子：它不指向任何对象，也不被 selector/default 间接指向。

### 4.3 T-34 可达性

**不可达（0 条路径）**。T-34-85M `#19914` 的引用闭包是 295 对象 / 107 类，不含 `TModularUnitDescriptor` / `#114244` / `#114251`；它的公司链（`#19914→#28610→#41577→#53657`）也不连 Team 模板。改本类不会直接修改任何可部署单位、公司或军械库数据。

### 4.4 易混对象

| 名字 | 是什么 | 和本类关系 |
|---|---|---|
| `TModernWarfareTechnologieManager` | EXE RTTI/脚本类（L8753）；有 vtable/脚本 API | 运行时对象类，不是 NDF 类 |
| `TTechnoManagerModuleDescriptor` / `TTechnoRegistrarModuleDescriptor` | 只在 EXE RTTI（L7753/L7758），不在 375 NDF 类 | 旧技术管理器/注册器的遗留；无 NDF 对象 |
| `TTechnoLevelDescriptor` / `TTechnoTree` / `TTechnoList` / `TTechnoAction*` / `TTechnoCondition*` | 只在 EXE RTTI（L7743–7760） | 旧科技树的遗留，**不是**本类字段或子模块 |
| `TeamTechnologieModule` / `TechnoManager` / `TechnoRegistrar` | `world.ndfbin TModuleNamesManager` 中的名字（及 `TechnogieController` / `TechnoRegistrarController`） | 遗留名字；375 类没有对应 NDF 描述符，everything 无 Modules 槽使用 |
| `TModernWarfareExperienceModuleDescriptor` / `TModernWarfareExperienceLevelDescriptor` / `TModernWarfarePlayerXPCalculatorDescriptor` | 单位经验、经验等级、玩家 XP 计算 | NDF 与本类 0 引用；别把“Technologie”当“Experience” |

## 5. EXE / RTTI 静态证据（只读；`data/orig/WarGame3.exe.orig`，Build 131544）

> 地址默认是 PE VA（imagebase `0x400000`）；文件偏移另标 `file`。仅静态证据，不是运行期验证。

### 5.1 字符串与 xref

| 字符串 | file offset | VA | push xref | 备注 |
|---|---:|---:|---:|---|
| `TModernWarfareTechnologieManagerDescriptor` | 0x15c5758 | 0x19c6358 | **0xCBCC93** | 位于类注册/工厂 `0xCBCC30` |
| `ModernWarfareTechnologieManagerControllerName` | 0x15a5be0 | 0x19a67e0 | **0xA841D7** | `0xA83320` 起的 `…ControllerName` 注册块；前 `ModernWarfareSupplyControllerName` / 后 `ScannerDataControllerName` |
| `ModernWarfareTechnologieManagerModuleName` | 0x15acbfc | 0x19ad7fc | **0xB1D8FB** | `0xB1BF60` 起的 `…ModuleName` 注册块 |
| `TModernWarfareTechnologieManager` | 0x199752c | 0x1d9812c | 7 处（0x9F1032, 0x9F10FA, 0x9F11D4, 0x9F12A7, 0x9F1384, 0x9F1464, 0x9F1515） | 脚本类注册段 |
| `TechnoAvailability` | 0x159a84c | 0x199b44c | （枚举类型表） | 成员表 0x1d94e50 |
| `TechnoBlockedStatus` | 0x159a860 | 0x199b460 | （枚举类型表） | 成员表 0x1d94e78 |

- EXE 中 `ModernWarfareTechnologieManagerController` **只作为** `ModernWarfareTechnologieManagerControllerName` 的前缀出现（无独立 0 终止字面量）；NDF 使用去掉 `Name` 的值。`ModernWarfareTechnologieManager` 也作为类名 / 脚本名多处出现。
- 类名 / controller 名 / module 名的三块注册块分别说明：NDF 的三层名字都被 native 侧登记（只证明存在，不能证明任意新值可用）。

### 5.2 类工厂 / ctor / vtable

- `0xCBCC30` 是 `TModernWarfareTechnologieManagerDescriptor` 的 native 注册/工厂路径：参数含 size **0x18**、ctor **0xCC3B70**、名字串 `0x19c6358`，call `0x54F140`，结果缓存 `0x204DEE8`。
- ctor `0xCC3B70`：push `0x18` 分配 → `call 0xb05f30`（与 `TLinkAllianceModuleDescriptor` 相同的基类 ctor）→ 写 vtable **0x19C62B4**。
- RTTI：`TModernWarfareTechnologieManagerDescriptor@IA@Eugen` → `re_rtti.txt` L8756（name 0x1ef1d60，TD 0x1ef1d58，COL 0x1BC7884）；COL 指向的 vtable 也是 `0x19C62B4`（19 个 vtable 槽）。
- 结论：真实 native 描述符类（0x18 B 对象），不是残留字符串；具体 vfunc 未逐条分析。
- 运行时 `TModernWarfareTechnologieManager@IA@Eugen`（L8753）：COL 0x1BC771C、vtable 0x19C6304（21 槽）；其脚本 API 见下。

### 5.3 脚本 API（0x9F1000–0x9F2100 注册段）

| 类 / 命名空间 | 注册的方法名（按 push 串） |
|---|---|
| `TModernWarfareTechnologieManager` | `GetTeam`、`InitTechnoTree`、`SetUnitBlockedStatus`、`SetAllUnitBlockedStatus`、`DescriptorToTechno`、`CreateTechnoFromDescriptorIFN`（另有 7 次类名 push） |
| `TTechnologieListener` | `OnStatusChanged` |
| `TTechnologie` | `__reduce__`、`IsShownInMenu`、`GetDescriptor`、`GetStatus`、`IsKnown` |
| `TTechnologieStatus` | `Enabled`、`SetEnabled`、`Availability`、`SetAvailability` |
| 全局 `_front_technologie_manager` | `LoadTechno`（注册签名 `(N(NN))`）；同 namespace 另有 `TechnologieManager`、`TTechnologieListener`、`Technologie`、`TechnologieStatus` |
| TTeam（方法表） | `GetTechnologieManager`（file 0x19ad2b4） |

### 5.4 枚举（EXE 类型枚举表 0x1d95758 一带解析）

| 枚举 | 成员（名字: 数值） |
|---|---|
| `TechnoAvailability` | `NeedsTechno: 0`、`Available: 1`、`Known: 2`、`Obsolete: 3` |
| `TechnoBlockedStatus` | `Grayed: 0`、`Hidden: 1`、`Enabled: 2` |

- 该表每条记录约 12 B `{name_va, member_table_va, ...}`，成员表是 `{name_ptr, int_value}` 对；已实际解码，不是猜的。
- 同表附近还有 `TypeMenu` 等无关枚举。`NeedsTechno` 字符串也单独出现在 EXE 别处（0x…）。

### 5.5 旧 Techno* 研究树家族的 RTTI（都不是 375 NDF 类）

`re_rtti.txt`：L6430–6431 `TTechnologieListener`；L7384–7385 `TNetworkActionSetTechnoResearch` / `TNetworkActionStopTechnoResearch`；L7743–7760 `TTechnoLevelDescriptor`、`TTechnoAbstractAction`、`TTechnoAbstractCondition`、`TTechnoActionLaunchUnitEffectInTeam`、`TTechnoActionRaiseTag`、`TTechnoConditionTagRaised`、`TTechnoConditionUnitTypePresent`、`TTechnoList`、`TTechnoManagerModuleDescriptor`、`TTechnoManagerModule`、`TTechnoTree`、`TTechnoRegistrarModuleDescriptor`、`TTechnoRegistrarModule`；L7912–7913 `TUpgradeModuleDescriptor` / `TUpgradeModule`；L8753 `TModernWarfareTechnologieManager`；L8756 `TModernWarfareTechnologieManagerDescriptor`。

- 这些类的属性/字段名（RTTI 邻近串）有 `Effect`、`FilterUnitTag`、`TechnoTag`、`Tag`、`Cost`、`TechnosForAlliance`、`NationaliteToTechnoTree`；像是“按国家的科技树 + 成本 + 条件/动作”的更早设计。但它们**没有 NDF 类/对象**；本 build 的 `everything.ndfbin` 没有任何 Tech 定义数据。
- `world.ndfbin` 同组还留 `#66 TechnogieController`（拼写 Technogie）、`#74 TechnoRegistrarController`；`TModuleNamesManager` 留有 `TeamTechnologieModule` / `TechnoManager` / `TechnoRegistrar`。这些都是名字/旧 controller；它们没有对应的 375 类描述符、everything Modules 槽里 0 次使用。
- 其它邻近串：`_front_technologie_manager`（file 0x1595f4c）、`dont_add_in_techno_manager`（file 0x159b0dc）、UI 页名列表里的 `TECHNO`（file offset 22462732）、`TNetworkActionSetTechnoResearch` / `StopTechnoResearch`。
- `TTechno*` / `TUpgrade*` 的 native 工厂仍存在于 EXE（例如其类名有 push xref）；但在此 NDF 构建里无数据实例。它们可能是未清理的旧代码，**不能证明当前玩法使用**；也不能直接拿来当本类的参数表。

### 5.6 没找到的直接证据

- `ModernWarfareTechnologieManagerController` 的实现函数体、触发点、调用点；
- 任何 NDF 中的科技定义 / 成本 / 条件 / 科技树 / 解锁列表；
- 任何直接调用 `CreateTechnoFromDescriptorIFN` / `InitTechnoTree` 的 .xyz 或脚本（全安装 PC 层下 9,260 个 .xyz/脚本文件 grep `techno` = 0）；
- 本类与 `TModernWarfareExperienceModuleDescriptor` / `TModernWarfareExperienceLevelDescriptor` / `TModernWarfarePlayerXPCalculatorDescriptor` 的引用关系；
- 社区对本类或 `TechnologieManager` 的权威说明（见 §10）。

## 6. 怎么用 / 怎么改

### 6.1 读链与定位（编辑器视角）

- 表编辑器：`python core/ndf_explore.py class-objs TModernWarfareTechnologieManagerDescriptor` → 唯一 `#114251`；`python core/ndf_explore.py object 114251 --depth 2` 只看到 `ControllerName`。
- 或从常量走：`#114243` → `TeamUnitDescriptor` → `#114244` → `Modules[4]`（`ModernWarfareTechnologieManager`）→ `#114251`。
- 对象页只有 1 个字符串字段，没有子模块；#114251 没有 `_ShortDatabaseName`，`m.find(...)` 找不到它。请按类枚举或从宿主的 Modules 进入。
- 宿主 #114244 是 `TModularUnitDescriptor`（WorldIndex=2 的 Team 模板），不是可部署兵卡。

### 6.2 普通拼装：不要用本类

- 给普通单位 / 公司加模块、改属性时本类不参与；T-34 的 25 个槽和 T-34 公司的 8 个槽都没有它。要在单位层改“经验、士气、编组、可编队”等，去看相应模块（Experience / GroupableUnit / ModernWarfareOrderable 等）。
- 不要往 `TUniteAuSolDescriptor` / `TUniteDescriptor` 的 Modules 里加 `ModernWarfareTechnologieManager` 来“获得科技能力”；原版没有这类 selector / 直挂，强加后果未测。
- 不要把它加给 `#114262`（战略 Team）除非你特意做 TTM-T3：world #131 组没有这个 controller。

### 6.3 改本模块（实验性；全部未测）

1. **只克隆 #114251**：对象只有 ControllerName 一个 prop，top=False；clone 后保持 `ControllerName='ModernWarfareTechnologieManagerController'`，不补 `_ShortDatabaseName`/`DescriptorId`/`ClassNameForDebug`。把它作为某个 `Modules` 槽的值使用。
2. **独立 Team 模板**：按 `TModularUnitDescriptor` 深档克隆 `#114244` 整链（新的 16 B `DescriptorId`、唯一 `_ShortDatabaseName`、`WorldIndex=2`；Modules 8 槽按 T_LIST of 单键 T_MAP 照抄，逐项 clone 模块）；并用新克隆的 `{ModernWarfareTechnologieManager→<clone #114251>}` 替换第 4 条；最后让 `#114243.TeamUnitDescriptor` 指新模板。只 clone #114251 不会自动生成第 2 个 Team 模板。
3. **删槽**：只删 `#114244.Modules[4]` 的 `{ModernWarfareTechnologieManager→#114251}` 这一条（保留余 7 条及顺序）；#114251 将没有入边。是否报错 / 是否有功能变化未测（TTM-T1）。
4. **改 ControllerName**：在 TableString 中写完整字符串；不要写 `29593`；不要仿 EXE 的 `...ControllerName` 变量名。可试未知值 `ModernWarfareTechnologieManagerControllerX`、空串、旧名 `TechnogieController`、另一个已注册 team controller（TTM-T2）。没有原版第二值可作安全参照。
5. **world 表**：不要改 NDF 的 controller 名而指望 world.ndfbin 自动更新；它们只是字符串匹配。若你要新建 controller 名，需要同步 3 处世界表字段（以及对应的 native 实现 / 注册）——本轮不修改 NDF/EXE，也不建议手改 world.ndfbin 索引。
6. **不要改其它无关文件**：`world.ndfbin` 抽出只在 `%TEMP%` 做只读核对。所有改动留在一次性副本中，原版备份。

### 6.4 改完核对

`class_id=283`；`#114244.Modules` 仍 8 条单键 map，索引 4 的键是 `'ModernWarfareTechnologieManager'`（STRG 29578）、值是指定期望的 `#114251` / clone；clone 只有 prop 1601 ControllerName，值等于 `'ModernWarfareTechnologieManagerController'`；全库 ObjectReference 入边仍为 1（若改了宿主引用，对应替换）；0 ObjectReference 出边；clone top=False、无 EXPR；不要给对象补 `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug`。

## 7. 坑（速查）

1. **不是可部署单位模块**：只挂在 `TModularUnitDescriptor #114244` 的队伍模板；T-34-85M `#19914` 闭包（295 对象 / 107 类）不含 TModularUnitDescriptor / #114244 / #114251。别加进普通单位的 `Modules`。
2. **只有一个字段**：全类只有 `ControllerName`；没有科技点、成本、前置条件、解锁表、本地化文本、Flag、`_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug`。不要补字段，不要把它当科技树数据表。
3. **三层名字**：类 `TModernWarfareTechnologieManagerDescriptor`；ControllerName 值 `ModernWarfareTechnologieManagerController`（带 `Controller`）；槽键 `ModernWarfareTechnologieManager`（`#114244.Modules[4]` map 键，STRG 29578）；运行时脚本类 `TModernWarfareTechnologieManager`（不带 `Controller`）。
4. **索引陷阱**：`schema_reference.samples ['29593']` 是 STRG 索引；#114251 raw 里 0x7399=29593 是 TableString 值表索引，不是字面量。编辑写完整字符串。
5. **没有第二个合法 ControllerName 值**：换成未知名 / 其它已注册 team controller 的后果未知；world 注册表（126 项）和 TeamWorld #63 的 #70 只是名字级登记，不是任意替换的保证。
6. **不是对象共享，但模板级**：全库仅 1 条入边，可它挂在全局 top-level 的 `#114244` 上；原地改会影响所有经典 Wargame 队伍（推断）。要隔离先 clone 整链并改 `#114243.TeamUnitDescriptor`；只 clone `#114251` 不会新建 Team 模板。
7. **top=False / 0 EXPR**：不要按名字找 #114251；从 `$/GFX/Everything/WargameTeamUnitDescriptor` 的 `#114244.Modules` 进入，或按类枚举。
8. **只在 TeamWorld**：TGameWorldDescriptor #63（WorldIndex=2）的 Controllers[6]→#70 有 `ModernWarfareTechnologieManagerController`；WorldIndex=4 的 #131（战略队伍组）没有。把本类加进 #114262 的 Modules 很可能无 controller / 未验证（TTM-T3）。
9. **别补身份字段**：不要给 #114251 补 `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug`。克隆整条 Team 模板时新 16 B DescriptorId 与唯一短名是 #114244 自己的要求（见 TModularUnitDescriptor 深档）；不要把 `TUniteDescriptor` 的 kind 规则套来，也不要在本类找身份字段。
10. **旧 Techno 名陷阱**：`TTechnoManagerModuleDescriptor` / `TTechnoRegistrarModuleDescriptor` / `TTechnoLevelDescriptor` / `TTechnoTree` / `TTechnoList` / `TTechnoAction*` 等只是 EXE RTTI 类（不在 375 NDF 类）；`TModuleNamesManager #2` 虽有 `TeamTechnologieModule` / `TechnoManager` / `TechnoRegistrar` 三个名字，但 375 类里没有对应描述符、everything 78,266 条 Modules 槽里 0 次使用。不要把旧名字塞进 Modules，也不必“修复”历史 controller 名 `TechnogieController` 的拼写。
11. **脚本类型不是 NDF 类**：`TTechnologie` / `TTechnologieStatus` / `TTechnologieListener` 只在 EXE 的脚本类型注册里（没有 NDF class），不能出现在 Modules 或 ObjectReference 中；只能通过脚本 API / 运行时对象访问。
12. **别和经验类混**：`TModernWarfareExperienceModuleDescriptor` / `TModernWarfareExperienceLevelDescriptor` / `TModernWarfarePlayerXPCalculatorDescriptor` 是单位经验/等级/玩家 XP 计算，NDF 与本类 0 条引用；`Technologie` ≠ `Experience`。
13. **Modules 物理形状**：#114244.Modules 是 T_LIST of 单键 T_MAP `{TableString→ObjectReference}`（不是 T_MAPLIST，不是 selector）；任何增删要保持单键 map 形状与顺序。全库 64 种槽键（78,266 条）都落在 TModuleNamesManager #2 的 108 个唯一值内；但这不证明槽名参与分派（TModularUnitDescriptor 的 MOD-T3 未测）。
14. **不要把旧技术线索当 NDF 字段**：`TECHNO` UI 页名、`dont_add_in_techno_manager`、`TNetworkActionSetTechnoResearch`、`TTechnoTag` 等都不在 375 NDF 属性里；它们只说明旧方案曾有“研究/科技树”。
15. **E-001**：本类没有 `0x09+0xAAAAAAAA` import 字段；唯一字段是 `TableString (0x07)`，不要按 TRAN 名字解读。`TControllerNamesManager` 等 world 表也不属于 everything.ndfbin 的图。

## 8. 实验规格（全部 `not_run`；交给统一测试通道）

| id | what | 预期 / 判读 |
|---|---|---|
| **TTM-T1** 删槽 / 禁模块 | 一次性副本 A 只删 `#114244.Modules[4]{ModernWarfareTechnologieManager→#114251}`（其余 7 槽及所有其它对象不动）；B 另做一份只把 `#114251.ControllerName` 改成未知的 `ModernWarfareTechnologieManagerControllerX`；C 原版对照。启动经典 Wargame 遭遇战 / 多人建房到 Team 层，打开军械库 / 牌组 / 队伍界面，记录加载日志、队伍初始化、解锁或科技 UI、是否报 controller 未找到 / 崩溃。 | 未运行。删除或改名若报错/队伍初始化异常 → 该模块是 Team 启动路径的一环；若完全无变化 → 功能在零售版可能未启用或被忽略（与社区“无多人单位解锁”的印象一致，但仅为语境）。 |
| **TTM-T2** ControllerName / 槽名分派 | A 把 `#114244.Modules[4]` 的 map 键改成 `XTechnologie`（值仍 #114251）；B 保留键，把值改为克隆 #114251' 且其 ControllerName 换成 #63 中另一个已注册 team controller（`EventInfoManagerController` 或 `TeamDeckController`）；C 只把 #114251.ControllerName 换成 `TechnogieController`（#63 旧 controller）。各单独副本，启动经典 Wargame，观察行为/日志。 | 未运行。A 失效 → 槽名/模块名参与分派；A 正常 → 槽名只是标签。B/C 出现他功能或报错/崩溃 → ControllerName 是实际分派键且受注册表限制；C 能工作 → 旧 TechnogieController 仍活着（当前只证明名字注册）。 |
| **TTM-T3** world 分组门控 | 克隆 #114251 得 #114251'（ControllerName 照抄）。在 `#114262`（WargameStrategicTeamUnitDescriptor，WorldIndex=4，5 槽）的 Modules 末尾追加单键 map `{'ModernWarfareTechnologieManager'→#114251'}`；分别启动 Army General 战役与经典 Wargame。另设对照：同法给 #114244 追加第二个同名槽（重复键）或改成其它 key。记录日志与是否实例化/报错。 | 未运行。world #63 TeamWorld（WorldIndex=2）有 controller #70 而 #131 战略队伍组（WorldIndex=4）没有 → 预期仅 TeamWorld 生效；若 Army General 也能创建/无报错，则 world 分组不是硬 gate，需重估。 |
| **TTM-T4** 脚本 API / 科技状态语义 | 若统一通道可加载场景脚本或控制台：从 TTeam 调 `GetTechnologieManager`，读 `_front_technologie_manager` / `LoadTechno`；尝试 `TModernWarfareTechnologieManager` 的 `InitTechnoTree`、`DescriptorToTechno`、`IsKnown`、`GetStatus`、`GetDescriptor`、`IsShownInMenu`（对真实单位 descriptor），记录返回对象类型/字段；如签名可定，再调 `SetUnitBlockedStatus` / `SetAllUnitBlockedStatus` 并读 `TTechnologieStatus.Enabled` / `Availability` 与枚举。 | 未运行。能拿到非空 manager / TTechnologie 且状态随单位或存档变化 → 支持队伍级科技/解锁状态管理器；若方法缺失/空返回/报错 → 静态名字可能属 legacy 或仅内部使用。 |

## 9. 不确定项（open_questions）

1. **`Technologie` 的粒度**：`CreateTechnoFromDescriptorIFN` / `DescriptorToTechno` 暗示每个科技由某个 NDF 描述符生成（很可能是单位），但 everything.ndfbin 没有任何科技定义表（全 NDF 只 2 条含 Techno 的字符串）。是 per-unit 解锁状态，还是独立科技树？
2. **零售版是否启用**：一切只在 Team 模板与 EXE 里；无科技定义、无数据表；`TECHNO` 只是 UI 页名列表的一处。可能是 European Escalation / 早期设计的遗留——需 TTM-T1/T4。
3. **枚举语义**：`TechnoAvailability{NeedsTechno=0,Available=1,Known=2,Obsolete=3}` 与 `TechnoBlockedStatus{Grayed=0,Hidden=1,Enabled=2}` 的精确映射（哪个对应卡面灰置/隐藏/可选？`IsShownInMenu` 与 `Enabled/Availability` 怎样联动？）。
4. **旧 `TTechno*` 家族的关系**：`TTechnoLevelDescriptor` / `TTechnoAbstractAction` / `TTechnoCondition*` / `TTechnoList` / `TTechnoTree` / `TTechnoManagerModule` / `TTechnoRegistrarModule` / `TUpgradeModule` / `TNetworkActionSetTechnoResearch` 与 `TModernWarfareTechnologieManager` 是什么关系？旧 world controller（`TechnogieController #66` / `TechnoRegistrarController #74`）与 TModuleNamesManager 里的 TeamTechnologieModule / TechnoManager / TechnoRegistrar 都是遗留吗？
5. **状态存哪里**：`_front_technologie_manager.LoadTechno` 是否从玩家存档 / profile 读科技？`TTechnologie` 列表由什么初始化（`TTechnoList.TechnosForAlliance`、`TTechnoTree.NationaliteToTechnoTree` 在 RTTI 有字段名，当前 NDF 无数据）；保存/重载是否持久化？
6. **何时/每队实例化**：原版把模块挂在 TModularUnitDescriptor（Team 模板）而非具体 team；`TTeam.GetTechnologieManager` 的 manager 何时创建？`NeedIndexedModules=True` 且没有 `NeedUnitIds` 是否意味着只挂团队级模块、不按单位 ID 初始化？
7. **脚本方法签名/语义**：`CreateTechnoFromDescriptorIFN`（IFN 含义？）、`DescriptorToTechno`、`InitTechnoTree`、`SetUnitBlockedStatus` / `SetAllUnitBlockedStatus`、`GetTeam` 的参数/返回；`TTechnologie.__reduce__`、`TTechnologieStatus` 的 Enable 数值域。
8. **`dont_add_in_techno_manager`**：是单位标记还是旧 tech manager 字段？它不在 375 NDF 属性里；`TECHNO` 页名与哪些菜单/场景绑定？
9. **ControllerName 实际如何解析**：按 world.ndfbin 的 TControllerNamesManager 查表、按字符串固定枚举，还是静态分发？未知/空/已注册但语义不同的名字会被忽略、报错还是崩溃（TTM-T2）？
10. **world 分组是否硬 gate**：TGameWorldDescriptor #63（WorldIndex=2）有该 controller 而 #131（WorldIndex=4）没有；在战略队伍 / 单位 Modules 上加该槽是否会因世界组没有注册而不生效（TTM-T3）。
11. **与经验系统的边界**：`TModernWarfareExperienceModuleDescriptor`、`TModernWarfareExperienceLevelDescriptor`、`TModernWarfarePlayerXPCalculatorDescriptor` 都是“经验”，和“Technologie”在 NDF 中 0 引用；是否运行时经脚本 / Team 交互？
12. **flags 的语义**：world.ndfbin 124 个 controller 的 `NeedIndexedModules` / `NeedUnitIds` 精确含义未知；本 controller `NeedIndexedModules=True, NeedUnitIds 未写` 与 Team 模块实例化/索引方式的关系待解。

## 10. 证据与来源

### 10.1 数据复算

- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）：`core/ndf.py` 只读全量复算。126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top-level；本类 class_id **283**、恰 1 个对象 **#114251**、top=False、`n.objects[114251].offset=17,336,321`、20 B 序列化见 §2.1，仅 prop 1601 (`ControllerName`) = TableString STRG 29593。
- 入边全扫：所有对象的属性递归 `T_LIST/T_MAP/T_MAPLIST/T_MAP` → 只有 `TModularUnitDescriptor #114244.Modules[4]{ModernWarfareTechnologieManager}` → `#114251`。出边 0；闭包 1 对象 / 1 类；#114244 闭包 31 / 15；#114243 闭包 37 / 20；T-34 #19914 闭包 295 / 107，不含 #114244/#114251；#114251 不在 TOPO、不在 EXPR（自解析 15,874 个 EXPR 绑定；#114244 的 EXPR `$/GFX/Everything/WargameTeamUnitDescriptor`）。
- schema 交叉：`data/reports/schema_reference.json` → 本类 objects=1、ControllerName used=1/total=1/fill=1.0/samples=['29593']/meaning='模块控制器名'；`data/schema/unit_schema/class_schema_all.json` 与 `archive/shelved/bigmek_data/schema/class_schema_all.json` → objects=1/property_count=1/occurrences=1；`archive/shelved/bigmek_data/schema/component_audit.json` → count=1/sample_ids=[114251]/prop_count=1/missing_count=0；`docs/UNIT_SCHEMA.md` L576。
- 全库 18 个“只声明 ControllerName”的类（17 个各 1 实例 + TLinkTeamModuleDescriptor 3 实例；本类为其一）；全库 74 种 ControllerName 值 73 种在 TControllerNamesManager #0 内；全库 64 种 Modules 槽键（78,266 条）全部在 TModuleNamesManager #2 的 108 个唯一值内。

### 10.2 `world.ndfbin`（只读抽出）

- 来源：`data/orig/_ndfL_131544.orig` 条目 `pc/ndf/patchable/gameplay/world.ndfbin` → 抽出到 `%TEMP%`（未写回）。4,728 B；SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`；137 对象 / 5 类 / 242 属性 / 234 STRG / 13 top-level / 9 EXPR；124 个 world controller、10 个 TGameWorldDescriptor。
- #0 `TControllerNamesManager` 126 字段（`ModernWarfareTechnologieManagerControllerName='ModernWarfareTechnologieManagerController'`）；#2 `TModuleNamesManager` 109 字段 / 108 唯一值（`ModernWarfareTechnologieManagerModuleName='ModernWarfareTechnologieManager'`）；#63 `TGameWorldDescriptor`（EXPR `$/Gameplay/World/ModernWarfareTeamWorldDescriptor`，WorldIndex=2）12 个 Controllers `[64..75]`、`[6]→#70`；#70 `Name='ModernWarfareTechnologieManagerController'`、`NeedIndexedModules=True`、无 `NeedUnitIds`。
- WorldIndex 映射：`#3` 无 WorldIndex（56 controller）、`#60`1（2）、`#63`2（12）、`#76`3（1）、`#131`4（5）、`#97`5（33）、`#78`6（0）、`#79`7（6）、`#86`8（6）、`#93`9（3）；与 TModularUnitDescriptor 的 1/2/3/4 对齐。
- 同组旧 controller `#66 TechnogieController`、`#74 TechnoRegistrarController`。

### 10.3 EXE（只读）

- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）：105 条含 `techno` 的 ASCII 串；`TModernWarfareTechnologieManagerDescriptor` file 0x15c5758 / VA 0x19c6358，xref 0xCBCC93；工厂 0xCBCC30 → ctor 0xCC3B70 → vtable 0x19C62B4（size 0x18，基类 ctor 0xb05f30）；COL 0x1BC7884；`TModernWarfareTechnologieManager` L8753 / COL 0x1BC771C / vtable 0x19C6304。
- 注册：`ModernWarfareTechnologieManagerControllerName` file 0x15a5be0 / VA 0x19a67e0 / xref 0xA841D7（0xA83320 块）；`ModernWarfareTechnologieManagerModuleName` file 0x15acbfc / VA 0x19ad7fc / xref 0xB1D8FB（0xB1BF60 块）。
- 脚本 API：`0x9F1000–0x9F2100`：`TModernWarfareTechnologieManager`（GetTeam/InitTechnoTree/SetUnitBlockedStatus/SetAllUnitBlockedStatus/DescriptorToTechno/CreateTechnoFromDescriptorIFN）、`TTechnologieListener.OnStatusChanged`、`TTechnologie`（__reduce__/IsShownInMenu/GetDescriptor/GetStatus/IsKnown）、`TTechnologieStatus`（Enabled/SetEnabled/Availability/SetAvailability）、`_front_technologie_manager.LoadTechno`（签名 `(N(NN))`）；TTeam 方法表 `GetTechnologieManager`。
- 枚举：0x1d95758 类型表 → `TechnoAvailability{Obsolete:3,Known:2,Available:1,NeedsTechno:0}`、`TechnoBlockedStatus{Enabled:2,Hidden:1,Grayed:0}`。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L6430–6431、L7384–7385、L7743–7760、L7912–7913、L8753、L8756；旧 TTechno* / TUpgrade* 类不在 375 NDF 类中。
- 邻近串：`_front_technologie_manager`（file 0x1595f4c）、`dont_add_in_techno_manager`（file 0x159b0dc）、`TechnoTag` / `TechnosForAlliance` / `NationaliteToTechnoTree`、`TECHNO` UI 页名（file offset 22462732）、`TNetworkActionSetTechnoResearch` / `StopTechnoResearch`。

### 10.4 全层扫描与来源列表

- 131544 层 2,664 个 ndfbin 只读解析：含 Techno 的 class/prop/string 仅在 `typefaces.ndfbin`（字体材质字段 `Techno`，无关）、`world.ndfbin`（注册名）、`everything.ndfbin`（本类）；全安装 PC 层下 9,260 个 .xyz/脚本文件 grep `techno` 0 命中；archive/research 四仓 grep techno 0 命中（仅 WGRD-Mod-Manager LICENSE 许可证词）。
- 必读/引用文档：`docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json`；`docs/UNIT_SCHEMA.md` L576；`docs/NDF_DATA_GRAMMAR.md` L51–55 / L75 / L229–248；`docs/modules/DEEP_ERRATA.md` L6–45 / L74–83；`docs/modules/deep/TModularUnitDescriptor.md` L45/L91/L100/L130–132/L190 及同名 .json（batch26）；`docs/modules/deep/TLinkAllianceModuleDescriptor.md` §2.4/§5/§6 及 .json；`docs/modules/deep/TLinkToDistrictModuleDescriptor.md` L13–14/L175–179；`docs/modules/deep/TTypeUnitTag.md` L135/L191；`docs/modules/DEEP_COVERAGE.md` L8/L331/L350。
- 代码/证据工具：`archive/shelved/reverse_engineering/re_rtti.txt`；`archive/shelved/reverse_engineering/re_xrefs.pkl`；`archive/shelved/tools_legacy/re_pe.py`；`archive/research/WRG-Patcher-src/src/ndf/composition/wire/ReferenceTree.h` L15–117 与 `DocumentReader.h` L35–56（EXPR 解析）；capstone 5.0.7；`core/ndf.py`。
- 社区（查过）：[TK3600's cheat sheets](https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（镜像：<https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets>）只提 world.ndfbin 的 124 种 controller 列表，无 Techno 语义；[Steam『Level of player』](https://steamcommunity.com/app/251060/discussions/0/558751813235251132)、[Steam『Advice on getting (Expert or above Units)』](https://steamcommunity.com/app/251060/discussions/0/135512291865232137) 是“Red Dragon 无多人单位解锁 / 单位经验不持久”的语境（非数据证据）。
- 检索记录（2026-12-22）：`web_search` 关键词 `TModernWarfareTechnologieManager`、`TechnologieManager` Wargame、`SetUnitBlockedStatus`、`CreateTechnoFromDescriptorIFN`、`TechnoAvailability`、`TechnoBlockedStatus`、`Wargame Red Dragon technology unlock` → 无直接命中；`docs/modules/05-identity-logic.md` 未收录本类。
- 全部档案证据另有：`data/reports/schema_classes.json`、`data/schema/unit_schema/class_schema_all.json`、`archive/shelved/bigmek_data/schema/class_schema_all.json` / `component_audit.json`。本轮只写此 MD 与同名 JSON；没有改其他文件、没有启动游戏。

## 11. 订正 / 与其他档案的一致性

- **任务线索**：TModularUnitDescriptor `#114244` / `#114262` / `#114263` 的 15 条 Modules 边中含科技管理器？→ 是，但只有 1 条：`#114244.Modules[4]{ModernWarfareTechnologieManager}→#114251`。`#114262`（战略队伍，5 槽）与 `#114263`（战略联盟，1 槽）都没有；`#114245` 也没有。
- **batch26**：`TModularUnitDescriptor` 深档的 `#114244.Modules[4]` 行（类、ControllerName、role_guess 科技/解锁管理）与本轮全量复算一致；4 对象 / 15 条 Modules 边 / 14 个不同模块对象 / 13 个模块类 / 12 个 ControllerName 复核通过。深档称 controller 名“在 EXE 命中”也复核为真（而且在 world.ndfbin 有注册表与 TeamWorld 世界控制器 #70）。
- **world.ndfbin 补证**：深档把 WorldIndex 2/3/4 读作 Team/Alliance/StrategicTeam 当时是分布推断；本轮 TGameWorldDescriptor #63（EXPR `$/Gameplay/World/ModernWarfareTeamWorldDescriptor`）WorldIndex=2 的 12 个 controller 正是队伍级，`#131`（WorldIndex=4）5 个正是战略队伍级，得独立佐证；#114244 的 WorldIndex=2 与 world TeamWorld 对应。
- `schema_reference.json` 的 `samples` 是 STRG 索引不是字面值；实际值 `ModernWarfareTechnologieManagerController`。`UNIT_SCHEMA.md` L576 的 1 实例 / 1 属性与真值一致。
- 旧浅层 `docs/modules/05-identity-logic.md` 未收录本类，无冲突；旧 `TTypeUnitTag.md` 提到 `TTechno*` 不在 375 类中，与本轮一致。
- 本类没有任何 `0x09+0xAAAAAAAA` import 字段（`ControllerName` 是 TableString 0x07），E-001/E-004 不适用。
