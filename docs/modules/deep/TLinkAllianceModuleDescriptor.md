# TLinkAllianceModuleDescriptor — 队伍→联盟链接（LinkAlliance）模块

> **状态**：`needs_test` · **置信度**：`推测`（结构、计数、引用 = 确定；运行期语义 = 强推断，未实测）
> **档案**：[TLinkAllianceModuleDescriptor.json](../../../data/modules/deep/TLinkAllianceModuleDescriptor.json) · 2026-12-22 · `deep-linkalliance`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top-level）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；另对 `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785…ecde`）做只读字符串 / xref / capstone 反汇编。**本轮未启动游戏、未改 NDF/EXE；`tests` 全部 `not_run`。**

## 0. 一句话

**`TLinkAllianceModuleDescriptor` 是挂在“队伍”上的 controller-only 小模块：全类只声明一个 `ControllerName = 'LinkAllianceController'`，唯一实例 `#114254` 同时被经典 Wargame 队伍 `#114244.Modules[7]` 与 Army General 战略队伍 `#114262.Modules[4]` 的 `'LinkAlliance'` 槽直挂（共享同一对象）。它本身没有联盟编号、目标引用或数值；最合理的读法是“队伍→联盟（alliance）归属”的运行时链接占位（与 `TLinkTeamModule` 的单位→team 链接同构），真实行为未实测。**

| 项目 | 全库复算结果 |
|---|---|
| 类 / class_id | `TLinkAllianceModuleDescriptor` / **286** |
| 实例 | **1**：`#114254`（top=False） |
| 类计数排名 | 232 / 375（单实例类共 144 个，与另外 143 个并列） |
| 声明属性 | **1**：`ControllerName`（prop 1607，TableString） |
| 填充 | 1/1（100%）；实际 prop 也 1 个 |
| 唯一值 | `LinkAllianceController`（STRG 29596） |
| 入边 | **2**：`#114244.Modules[7]{LinkAlliance}`、`#114262.Modules[4]{LinkAlliance}`（共享同一对象） |
| 出边 | 0 条 ObjectReference；闭包 = 自身（1 对象） |
| TModuleSelector | 0 个（全库无 `LinkAllianceController` selector；Default→#114254 也是 0） |
| top-level / EXPR | False / 无导出名 |
| T-34-85M `#19914` 可达 | **否**（0 条路径） |

## 1. 它做什么 / 它在哪

`TModuleDescriptor` 家族的 **controller-only** 模块描述符。EXE RTTI 给出同一套运行时家族：`TLinkAllianceModuleDescriptor`（L7202）、`TLinkAllianceModule`（L7203）、`TCommonGameplayUnitModuleIATo3D<TUnitAllianceModuleData>`（L7204）、数据类 `TUnitAllianceModuleData`（L13876）；同族数据类还有 `TUnitTeamModuleData`（L13873）与 `TCommonGameplayUnitModuleIATo3D<TUnitTeamModuleData>`（L6932）。这说明 NDF 对象只是“描述符壳”，真正行为由匹配 `ControllerName` 的运行时模块按数据类创建（只证明类型存在，行为未实测）。

```text
TUniteDescriptorConstantes #114243   (class 277；top=True；0 NDF 入边；无 EXPR)
├─ TeamUnitDescriptor → TModularUnitDescriptor #114244  WargameTeamUnitDescriptor  WorldIndex=2
│    EXPR $/GFX/Everything/WargameTeamUnitDescriptor ；Modules[8]（全部直挂）
│    [0] TeamAirportModule             → TModernWarfareTeamAirportModuleDescriptor #114247
│    [1] TeamCurrencyManagerModule     → TTeamCurrencyManagerModuleDescriptor #114248
│    [2] TeamDeckModule                → TTeamDeckModuleDescriptor #114249
│    [3] TeamProductionModule          → TWargameTeamProductionModuleDescriptor #114250
│    [4] ModernWarfareTechnologieManager → TModernWarfareTechnologieManagerDescriptor #114251
│    [5] EventInfoManager              → TWargameEventInfoManagerDescriptor #114252
│    [6] TeamDescription               → TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253
│    [7] LinkAlliance                  → TLinkAllianceModuleDescriptor #114254   ★本类 / 共享
│          └─ ControllerName（TableString idx 29596）= "LinkAllianceController"
│               └─ 0 条 ObjectReference 出边；闭包 = 自身
└─ AllianceUnitDescriptor → TModularUnitDescriptor #114245  WargameAllianceUnitDescriptor  WorldIndex=3
     Modules[1]：[0] AllianceDescription → TAllianceDescriptionModuleDescriptor #114255
                  （联盟宿主里没有 LinkAlliance；本类不在联盟宿主里）

TModernWarfareUniteDescriptorConstantes #114259   (class 290；top=True；0 NDF 入边；无 EXPR)
├─ ModernWarfareStrategicTeamDescriptor → TModularUnitDescriptor #114262  WargameStrategicTeamUnitDescriptor  WorldIndex=4
│    EXPR $/GFX/Everything/WargameStrategicTeamUnitDescriptor ；Modules[5]（全部直挂）
│    [0] TeamStrategicActionModule          → TTeamStrategicActionModuleDescriptor #114270
│    [1] TeamCurrencyManagerModule          → TTeamCurrencyManagerModuleDescriptor #114271
│    [2] TeamDescription                    → TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272
│    [3] ModernWarfareStrategicTeamInviteMode → TModernWarfareStrategicTeamInviteModeModuleDescriptor #114273
│    [4] LinkAlliance                       → TLinkAllianceModuleDescriptor #114254   ★同一对象
└─ ModernWarfareStrategicAllianceDescriptor → TModularUnitDescriptor #114263  WargameStrategicAllianceUnitDescriptor  WorldIndex=3
     Modules[1]：[0] StrategicAllianceDescription → TStrategicAllianceDescriptionModuleDescriptor #114274
```

（两个宿主还有其它子链：经典侧 `#114252 → HudSoundManager → TSoundManager #18436`、`#114248 → #114258`；战略侧 `#114271 → #114275/#114276` 等，见 [TModularUnitDescriptor.md](TModularUnitDescriptor.md)；本图只画本类相关接线并列出全部槽位名。）

### 1.1 为什么读成“队伍→联盟归属链接”

1. **命名同构**：`TLinkTeamModuleDescriptor` 是“单位 → gameplay team”的链接（`Modules['LinkTeam']` 直挂，控制器 `LinkTeamController` 等）。rd_mod FPV 已用运行期证据证明 `TLinkTeamModule +0x10` 是 gameplay team 实体 UID（见 [TLinkTeamModuleDescriptor.md](TLinkTeamModuleDescriptor.md) L24）。`TLinkAllianceModuleDescriptor` 的命名、controller-only 形态、直挂槽位与它完全平行，只是层级从 unit→team 升到 team→alliance；而本类的宿主恰好都是 **Team** 模板（#114244 经典 Wargame 队、#114262 战略队）。
2. **宿主位置**：两个 **Alliance** 宿主（#114245 经典联盟、#114263 战略联盟）的 `Modules` 里只有联盟描述模块（`AllianceDescription` / `StrategicAllianceDescription`），**没有** `LinkAlliance`；`LinkAlliance` 只在 **team** 宿主的 Modules 里。因此 NDF 侧的链接方向是 team →（运行时）alliance，而不是挂在 alliance 上。
3. **运行期家族**：EXE RTTI 有 `TLinkAllianceModule`、`TCommonGameplayUnitModuleIATo3D<TUnitAllianceModuleData>`、`TUnitAllianceModuleData`，并与 `TUnitTeamModuleData` 相邻；同时有 `TAlliancesManager`、`TCommonInGameAlliancesRelationsLogic`、`AllianceNum` / `AlliancePriority` 与 `InitAllianceAndTeams` / `JoinOtherTeamAlliance` / `SetAllianceNum` / `IsAllie` / `IsEnnemi` / `IsNeutre` 等名字。说明联盟编号、联盟关系与共享金钱等确实由运行期 / 场景数据管理。
4. **反面限制**：NDF 里 **没有任何** 从 `#114254` 或 team 宿主指向 `#114245` / `#114263` 的边；本类也 **没有** alliance id 字段。因此“链接目标是谁、放在哪”只能在运行时存在；本 controller 是否直接调用 `TAlliancesManager` 未证明。另一种较弱读法（“只是把 team 注册到联盟关系逻辑的占位”）不能被现有静态证据排除。

| 能确定（数据 / 静态） | 推断（未实测） |
|---|---|
| 类 286、唯一实例 #114254、`top=False`、无导出名、只有 prop 1607 `ControllerName='LinkAllianceController'` | 该 controller 的真实行为、触发时机 |
| 被 #114244.Modules[7] 与 #114262.Modules[4] 的 `'LinkAlliance'` 槽共享（2 条入边） | 是否赋给 team 一个 alliance UID / 指针，或只是关系逻辑的启用标记 |
| 0 条 ObjectReference 出边；无 selector；不在联盟宿主中；不在 T-34 闭包里 | 两个模式是否每队实例化一份；改动的实际可见效果 |
| EXE 存在 native 工厂/ctor/vtable 与该 controller/module 名注册；RTTI 有 `TLinkAllianceModule`+`TUnitAllianceModuleData` | 与 `TAlliancesManager` / `TCommonInGameAlliancesRelationsLogic` / Lua 方法的直接调用关系 |

## 2. 唯一实例与接线

### 2.1 对象本身

| 项 | 值 |
|---|---|
| 对象 id / 类 / class_id | `#114254` / `TLinkAllianceModuleDescriptor` / **286** |
| top-level | **False**（不在 TOPO；嵌套在 #114244 / #114262 的 Modules 里） |
| 声明属性（全部） | **1 个**：`ControllerName`（prop **1607**） |
| 物理值 | TableString（类型 0x07，4 B）：索引 **29596** → `LinkAllianceController` |
| 填充 | 1/1（100%）；未知 prop 0 |
| ObjectReference 出边 | 0 条；BFS 闭包 = `{#114254}`（1 对象） |
| 入边 | 2 条：`#114244.Modules[7]` 与 `#114262.Modules[4]`，key 都是 `LinkAlliance`（STRG 29581） |
| 原始 OBJE 位置 | `n.objects[114254].offset = 17,336,425`；只读 20 B：`1e 01 00 00 | 47 06 00 00 | 07 00 00 00 9c 73 00 00 | ab ab ab ab` → class 286、prop 1607、T_TABLESTRING、STRG 29596、END_MARK |
| 别名 / 短名 | **没有** `_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug` |

### 2.2 两个宿主与上游

| 层级 | 对象 | 关键字段 |
|---|---|---|
| 顶层常量（经典） | `TUniteDescriptorConstantes #114243` | 全库唯一实例；top=True；**0 入边**；`TeamUnitDescriptor→#114244`、`AllianceUnitDescriptor→#114245`、`GroupUnitDescriptor→#114246`；无 EXPR |
| 经典队伍宿主 | `TModularUnitDescriptor #114244` | `_ShortDatabaseName='WargameTeamUnitDescriptor'`（idx 29582）；`DescriptorId=00000000000000000000000032000000`（4×LE u32=[0,0,0,50]）；`WorldIndex=2`；Modules 长 8；top=True；EXPR `$/GFX/Everything/WargameTeamUnitDescriptor` |
| 经典队伍 LinkAlliance 槽 | `#114244.Modules[7]`（0 基，第 8 项） | 单键 map `{'LinkAlliance'（idx 29581）→ ObjectReference(114254, 286)}` |
| 本模块 | `TLinkAllianceModuleDescriptor #114254` | `ControllerName='LinkAllianceController'`（idx 29596） |
| 顶层常量（战略） | `TModernWarfareUniteDescriptorConstantes #114259` | 全库唯一实例；top=True；**0 入边**；`ModernWarfareStrategicTeamDescriptor→#114262`、`ModernWarfareStrategicAllianceDescriptor→#114263`（另有 4 个 ghost/victory 字段）；无 EXPR |
| 战略队伍宿主 | `TModularUnitDescriptor #114262` | `_ShortDatabaseName='WargameStrategicTeamUnitDescriptor'`（idx 29611）；`DescriptorId=00000000000000000000000033000000`（=[0,0,0,51]）；`WorldIndex=4`；Modules 长 5；top=True；EXPR `$/GFX/Everything/WargameStrategicTeamUnitDescriptor` |
| 战略队伍 LinkAlliance 槽 | `#114262.Modules[4]`（0 基，第 5 项） | 单键 map `{'LinkAlliance'（idx 29581）→ ObjectReference(114254, 286)}` |

- 两个宿主的 `Modules` 物理类型都是 `T_LIST (17)`，每项是恰含 1 对的 `T_MAP (34)`（TableString 键 → ObjectReference 值）；口语称 MapList。**值就是模块对象引用本身，不是 `TModuleSelector`**。
- `#114254` 在两个宿主的 `Modules` 里都是 `top=False` 的嵌套对象（14 个模块对象全部 top=False）；它出现在两个 `Modules` 列表中的位置分别是 `[7]` 与 `[4]`，名字来自宿主的 map 键 `LinkAlliance`（TableString 29581）。
- 上游常量 0 条 NDF 入边，是 `TSingleton`（引擎按类 / 常量单例读取；见 TModularUnitDescriptor 深档），不要因为“0 入边”当孤儿。
- 两个 `DescriptorId` 的字节已用只读解析核对；本类自身没有 DescriptorId。

### 2.3 它 **不** 在联盟宿主里

| 联盟宿主 | `_ShortDatabaseName` / WorldIndex / EXPR | Modules（全部） |
|---|---|---|
| `TModularUnitDescriptor #114245` | `WargameAllianceUnitDescriptor` / 3 / `$/GFX/Everything/WargameAllianceUnitDescriptor` | `[0] AllianceDescription → TAllianceDescriptionModuleDescriptor #114255` |
| `TModularUnitDescriptor #114263` | `WargameStrategicAllianceUnitDescriptor` / 3 / `$/GFX/Everything/WargameStrategicAllianceUnitDescriptor` | `[0] StrategicAllianceDescription → TStrategicAllianceDescriptionModuleDescriptor #114274` |

- 两个联盟宿主各自只有 1 个槽、都是描述模块；**没有 `LinkAlliance` 槽**。不要到联盟宿主里找本类。

### 2.4 TOPO / EXPR：谁是命名入口

自行解析 `EXPR` 段（15,877 节点 / 15,874 个绑定；全唯一）：

| 对象 | 类型 | top | EXPR 路径 |
|---|---|---:|---|
| `#114243` | TUniteDescriptorConstantes | True | 无 |
| `#114244` | TModularUnitDescriptor | True | `$/GFX/Everything/WargameTeamUnitDescriptor` |
| `#114245` | TModularUnitDescriptor | True | `$/GFX/Everything/WargameAllianceUnitDescriptor` |
| `#114246` | TUniteDescriptor（WargameGroup） | True | `$/GFX/Everything/WargameModularUnitGroupDescriptor` |
| `#114254` | **TLinkAllianceModuleDescriptor** | **False** | **无** |
| `#114255` | TAllianceDescriptionModuleDescriptor | False | 无 |
| `#114256` | TGroupModuleDescriptor | False | 无 |
| `#114257` | TStateEngineModuleDescriptor | False | 无 |
| `#114259` | TModernWarfareUniteDescriptorConstantes | True | 无 |
| `#114262` | TModularUnitDescriptor | True | `$/GFX/Everything/WargameStrategicTeamUnitDescriptor` |
| `#114263` | TModularUnitDescriptor | True | `$/GFX/Everything/WargameStrategicAllianceUnitDescriptor` |
| `#114274` | TStrategicAllianceDescriptionModuleDescriptor | False | 无 |

- **有 EXPR 名的是宿主 / 模板，不是本类**：按名字拿队伍模板用 `WargameTeamUnitDescriptor` / `WargameStrategicTeamUnitDescriptor` 路径；拿本类从 `Modules['LinkAlliance']` 进，或按类枚举（唯一 #114254）。
- 本类 `top=False` 且 0 导出；不要因为没有 EXPR 名就以为它没用，它是两个队伍模板的 Modules 项。

## 3. 全部声明属性（1 个）

### 3.1 `ControllerName`（prop 1607，TableString，1/1）

- **含义**：模块控制器名 / 分派键。它决定 `LinkAlliance` 槽由哪个运行时 controller 实现来实例化 `TLinkAllianceModule`（RTTI），数据类为 `TUnitAllianceModuleData`（RTTI）；**不是**显示文本，**不是**槽名（槽名是父级 `Modules` map 键 `LinkAlliance`）。
- **全库值分布**：仅 1 个实例、1 个值；TableString 索引 **29596** → `LinkAllianceController`。
- **字符串复用**：`LinkAllianceController`（29596）全库只出现 **1 次**（就是本对象）；槽名 `LinkAlliance`（29581）全库只出现 **2 次**（正是两个宿主的 Modules 键）。本类的 controller 字符串不像 `AllianceDescriptionController` 那样在经典/战略各有一个独立对象复用。
- **不是对象引用**：`ControllerName` 是内联 4 B 索引，不产生引用边；对象没有子模块 / 出边。
- **没有别的字段**：`schema_reference`、`class_schema_all` 与真实对象三者一致 —— 本类**没有** `Description`、`Name`、`Flag`、`AllianceNum`、`AlliancePriority`、`TeamList`、`_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug` 等字段。

| 来源 | 结果 |
|---|---|
| `data/reports/schema_reference.json` | objects=1；仅 `ControllerName`（used=1/total=1/fill=1.0/samples=['29596']；meaning='模块控制器名'，curated） |
| `data/schema/unit_schema/class_schema_all.json` | objects=1；property_count=1；ControllerName occurrences=1 |
| `docs/UNIT_SCHEMA.md` L579 | 1 实例 / 1 属性 ControllerName |
| `archive/shelved/bigmek_data/schema/component_audit.json` | count=1；sample_ids=[114254]；prop_count=1；missing_count=0（zh_class 只是自动直译“模块描述符”） |
| 真实对象 `#114254` | props 只有 `[1607]`；值类型 TableString（0x07），idx 29596 |

**编辑注意**：

1. 编辑器显示 / 写入的应是字符串 `LinkAllianceController`；**不要写 `29596`**（`schema_reference.json` 的 `samples: ["29596"]` 是 TableString 的字符串表索引，不是值）。
2. **不要照抄 EXE 反射 / 注册常量名**：`LinkAllianceControllerName`（file 0x15a52d4 / VA 0x19a5ed4）、`LinkAllianceModuleName`（file 0x15ac384 / VA 0x19acf84）是 C++ 注册名；NDF 值不带 `Name`/`ModuleName` 后缀。
3. 没有第二个原版值可换；改 `ControllerName` 前先克隆并按 §8 的 LKA-T3 验证。改名字 / 联盟关系不在这里，见 §9。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（正好 2 条）

| 来源对象 | 来源类 | 字段 / 槽 | 键（STRG） | → 目标 |
|---|---|---|---|---:|
| `#114244` | `TModularUnitDescriptor` | `Modules[7]`（0 基） | `LinkAlliance`（29581） | `#114254` |
| `#114262` | `TModularUnitDescriptor` | `Modules[4]`（0 基） | `LinkAlliance`（29581） | `#114254` |

- 2026-12-22 对全部 126,019 个对象的属性（含 List / Map / MapList 递归）扫描：**指向 #114254 的 ObjectReference 仅此 2 条**。0 条来自 `TModuleSelector.Default` / `TModuleSelectorFilter.Descriptor` / 其他类。
- 全库 10,918 个 `TModuleSelector` 共 33 个不同 `ControllerName`：**没有** `LinkAllianceController`；`Default` 指向 `#114254` 的 selector 为 0。
- 上游：`#114243.TeamUnitDescriptor → #114244`（经典）；`#114259.ModernWarfareStrategicTeamDescriptor → #114262`（战略）。两个常量自身 top=True、0 条 NDF 入边（引擎按常量单例读取，见 §2.2）。
- 没有任何 NDF 边把 `#114254` 连到 `#114245` / `#114263`（联盟宿主）；“link”发生在运行时。

### 4.2 出边 / 共享

- **出边 0 条**：唯一属性 `ControllerName` 是内联 TableString；无 ObjectReference、无子模块、无 selector。闭包只有 `#114254` 自己。
- **对象级共享（全库唯一）**：4 个 `TModularUnitDescriptor` 的 15 条 `Modules` 边 → 14 个不同模块对象；**只有 `#114254` 入边=2**（`#114244.Modules[7]` 与 `#114262.Modules[4]`），其余 13 个模块各 1 条入边。它是这组 14 个模块里唯一的多入边对象。
- **模板级范围（推断）**：`#114244` 是经典 Wargame 队伍模板（由唯一常量 `#114243` 引用），`#114262` 是 Army General 战略队伍模板（由唯一常量 `#114259` 引用）；若引擎按模板为每支队伍实例化，则改共享的 `#114254` 会影响**该模式所有队伍 / 所有对局**，且同时影响两个模式。未实测，见 LKA-T2 / LKA-T4。
- 字符串表：`29581 'LinkAlliance'` 只出现 2 次（两宿主 Modules 键）；`29596 'LinkAllianceController'` 只出现 1 次（本对象）。

### 4.3 T-34 可达性

**不可达（0 条路径）**。T-34-85M `#19914` 的 BFS 闭包为 **295 对象 / 107 类**，其中**没有**任何 `TModularUnitDescriptor`；与 `#114254` 的闭包（1 对象）交集为 0，与 `#114243` 闭包（37 对象 / 20 类）交集也为 0。T-34 的 25 个 Modules 槽里没有 `LinkAlliance`。改这里不会改变 T-34、军械库或单位列表。

相关闭包复算（作为影响范围参考）：从 `#114243` 出发 37 对象 / 20 类；从 `#114259` 出发 30 / 21；从 `#114244` 出发 31 / 15；从 `#114262` 出发 8 / 7；从 `#114245` 或 `#114263` 出发各 2 / 2。两个常量闭包都经各自 Team 宿主到达 `#114254`。

### 4.4 家族对照 / 易混表

| 类（class_id） | 实例 | 宿主 / 槽 | ControllerName | 入边 / 共享 |
|---|---:|---|---|---|
| **`TLinkAllianceModuleDescriptor`（286）** | **#114254** | `#114244.Modules[7]`、`#114262.Modules[4]`，均 `LinkAlliance` | `LinkAllianceController` | **2 入边，共享** |
| `TLinkTeamModuleDescriptor`（85） | 3：`#20864` / `#47338` / `#81205` | 单位 / 火 / 烟的 `LinkTeam` 槽（2,587 / 8 / 14 处） | `LinkTeamController` / `FireLinkTeamController` / `SmokeLinkTeamController` | 3 个各共享大量用户 |
| `TAllianceDescriptionModuleDescriptor`（287） | #114255 | `#114245.Modules[0]` `AllianceDescription` | `AllianceDescriptionController` | 1 入边，不共享 |
| `TStrategicAllianceDescriptionModuleDescriptor`（294） | #114274 | `#114263.Modules[0]` `StrategicAllianceDescription` | `AllianceDescriptionController`（与上同一字符串） | 1 入边，不共享 |
| `TGroupModuleDescriptor`（288） | #114256 | WargameGroup `#114246.Modules[0]` `GroupModule` | `GroupController` | 1 入边，不共享 |
| `TModularUnitDescriptor`（278） | 4 | 四个 Team / Alliance 模板宿主（不是本类） | —（没有 ControllerName） | 4 条常量入边 |

- 与 `TLinkTeamModuleDescriptor` **没有引用边**：一个在 unit→team（T-34 第 7 槽是 `#20864`），一个在 team→alliance（不在 T-34）。不要因为名字都以 `TLink` 开头而互借字段。
- 与两个 `AllianceDescription` 类不同：那两个是“联盟描述”槽的独立 controller（只有 ControllerName）；本类是“队伍上的 LinkAlliance 槽”。三个类名字里都有 Alliance，但互相之间没有 ObjectReference。

## 5. EXE / RTTI 静态证据（只读；`data/orig/WarGame3.exe.orig`，Build 131544）

> 地址默认是 PE VA（imagebase `0x400000`）；文件偏移另标 `file`。仅静态证据，不是运行期验证。

### 5.1 字符串与 xref

| 字符串 | file offset | VA | push xref | 备注 |
|---|---:|---:|---:|---|
| `TLinkAllianceModuleDescriptor` | 0x15aa794 | 0x19ab394 | **0xAE4DF3** | 位于类工厂 0xAE4D90（见下） |
| `LinkAllianceControllerName` | 0x15a52d4 | 0x19a5ed4 | **0xA839DB** | 一批 `…ControllerName` 注册块（函数头 0xA83320），索引 0x94；前后是 `HarvesterControllerName` / `LinkTeamControllerName` |
| `LinkAllianceModuleName` | 0x15ac384 | 0x19acf84 | **0xB1D03B** | 一批 `…ModuleName` 注册块（函数头 0xB1BF60），索引 0x84；前后是 `GroupeCombatModuleName` / `LinkTeamModuleName` |

- `'LinkAllianceController'` 在 EXE 中**只作为** `'LinkAllianceControllerName'` 的前缀出现，无独立的 0 终止字面量；NDF 使用的是**去掉 `Name` 后缀**的值（与其余 controller 的命名惯例一致）。
- 0xA827E6 处 xref 使用 `TControllerNamesManager` 类型名（VA 0x19a5b10）；0xB15916 使用 `TModuleNamesManager`（VA 0x19acca0）。名字注册块说明这两个字符串会被引擎注册表识别（只证明存在，不能证明任意新值可用）。

### 5.2 类工厂 / ctor / vtable

- 0xAE4D90 是 `TLinkAllianceModuleDescriptor` 的 native factory：`push 0x19ab394` → `0x54f140` 参数含 size **0x18**、ctor **0xAE97D0**；结果缓存在 `0x2047690`。包装函数 0xAE9D90 调用 0xAE4D90。
- ctor 0xAE97D0：`push 0x18` 分配、`call 0xb05f30`（基类 ctor，推断为 TModuleDescriptor 构造路径）、写 vtable **0x19ab2f0**。
- 结论：这是有 factory / ctor / vtable 的 native descriptor 类（0x18 B 对象），不是残留字符串。方法名/具体 vfunc 行为未知。

### 5.3 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）

| 行 | 类型名 |
|---:|---|
| L7202 | `TLinkAllianceModuleDescriptor` |
| L7203 | `TLinkAllianceModule` |
| L7204 | `TCommonGameplayUnitModuleIATo3D<TUnitAllianceModuleData>` |
| L13876 | `TUnitAllianceModuleData` |
| L13873 | `TUnitTeamModuleData` |
| L6932 | `TCommonGameplayUnitModuleIATo3D<TUnitTeamModuleData>` |
| L6669 / L6690 | `TAlliancesManager` / `TSingleton<TAlliancesManager>` |
| L13879–13880 | `TCommonInGameAlliancesRelationsLogicIATo3D` / `TCommonInGameAlliancesRelationsLogic` |
| L6689 / L9007 | `TCommonGameplayUnitModuleIATo3D<TUnitAllianceDescriptionModuleData>` / `…<TUnitStrategicAllianceDescriptionModuleData>` |
| L6820–6821 / L7311–7312 | `TControllerNamesManager` / `TModuleNamesManager`（及 TSingleton） |
| L6685 / L6687 / L9005–9006 | 联盟描述 descriptor / module 族（对照） |

`TModuleDescriptor`、`TModuleInstance`、`TCommonGameplayUnitModuleIATo3D`、`TLinkAllianceModule`、`TUnitAllianceModuleData` **都不在 375 个 NDF 类里**（`data/reports/schema_classes.json` 无这些名字）：它们只是 EXE RTTI 类，所以 NDF 侧可序列化数据只有 `ControllerName`。

### 5.4 EXE 里的 Alliance 运行期名簇

只读 ASCII 扫描（file offset）：`0x1992b98 InitAllianceAndTeams`；`0x19ad418 JoinOtherTeamAlliance`；`0x19ad3bc SetAllianceNum`；`0x19ad3cc GetAllianceNum`；`0x19ad4e0 alliancenum`；`0x19ad548 InitWithTeamNumAndAllianceNum`；`0x19963f8 SetAllianceMode` / `0x1996408 GetAllianceMode`；`0x199630c ShareMoneyAccordingToAlliance`；`0x19a3e24 ChangeAllianceName`；`0x19b19a4 GetAllianceAlliedWithAllNum` / `0x19b19c0 GetAllianceEnemyWithAllNum` / `0x19b19dc GetAllianceNeutreNum` / `0x19b19f4 GetAllianceSurrendedNum`；`0x19b2d80 AllianceIsDefeated`；`0x19b2e3c WorldKillAllAllianceUnits` / `0x19b2ea4 WorldCreateAllAllianceUnits`。另有 `PlayerAlliance`、`RelationAlliance`、`AllianceNum`、`AlliancePriority`、`NumAlliance`、`SomeAlliances`、`AllAlliances`、`NoAlliance`、`NewRuseAlliance` 等。

- 这些说明联盟编号、优先级、盟友 / 敌人 / 中立 / 投降关系、联盟模式与共享金钱是在运行期或场景 / GD 数据里管理的（也见 `archive/research/rd_mod-src/development/docs/combat_map_creation.md` L91 的 `NumAlliance`、`archive/research/rd_mod-src/development/tools/maps/shoreline_scenario.py` 的 `AllianceNum`）。
- 它们**不是**本类的 NDF 字段；也没有证据证明 `TLinkAllianceModule` 直接调用它们。只作侧证。

### 5.5 没找到的直接证据

- `LinkAllianceController` 的实现函数体、读取点、vtable 方法名；
- `TUnitAllianceModuleData` 的字段布局 / 是否含 alliance UID；
- 任何把 `#114254` 与 `#114245` / `#114263` 直接关联的 NDF 或 EXE 引用；
- “LinkAlliance”在本游戏中的官方文档 / 社区解释（见 §10）。

## 6. 怎么用 / 怎么改

### 6.1 读链与定位（编辑器视角）

- 表编辑器：`python core\ndf_explore.py class-objs TLinkAllianceModuleDescriptor` → 唯一 `#114254`；`python core\ndf_explore.py object 114254 --depth 2` 只看到 `ControllerName`。
- 或从常量走：`#114243` → `TeamUnitDescriptor` → `#114244` → `Modules[7]`（`LinkAlliance`）→ `#114254`；战略侧 `#114259` → `ModernWarfareStrategicTeamDescriptor` → `#114262` → `Modules[4]` → `#114254`。
- 对象页只有 1 个字符串字段、没有子模块 —— 这是符合数据的，不是导入器漏字段。#114254 没有 `_ShortDatabaseName`，`m.find(...)` 找不到它；请按类枚举或从宿主进入。
- 宿主 `#114244` / `#114262` 是 `TModularUnitDescriptor`（team / strategic team 层），不是可部署兵卡；没有装甲、武器、外观等字段。

### 6.2 普通拼装：不要用本类

- 给普通单位 / 公司加模块、改属性时，本类不参与；T-34 的 25 个槽和 T-34 公司的 8 个槽都没有它。要在**单位层**影响“能否编组 / 合并 / 拆分”，看 `TGroupableUnitModuleDescriptor #81175` 与 `TModernWarfareOrderableModuleDescriptor` 的 `CanMerge` 等布尔（见 TGroupModuleDescriptor 深档）。
- 不要往 `TUniteAuSolDescriptor` / `TUniteDescriptor` 的 `Modules` 里加 `LinkAlliance` 来“获得结盟能力”。原版没有 selector 使用这个 controller，只有两个 Team 宿主直挂；强加的后果未测（LKA-T5 D）。

### 6.3 改本模块（实验性；全部未测）

1. **只改一边（推荐先做）**：克隆 `#114254` → 新对象（保持 `ControllerName='LinkAllianceController'`、`top=False`、不补其它字段），只把目标宿主的 `Modules` 槽 `ObjectReference` 指向 clone。例如只改战略侧：`#114262.Modules[4]` → clone；`#114244.Modules[7]` 仍指 `#114254`。反过来只改经典侧同理。原版留作对照。
2. **直接改共享对象**：只改 `#114254.ControllerName`（或删 / 换它的引用）会同时影响 `#114244` 与 `#114262`（推断：两模式全部队伍）。不建议在正式副本上这样做，除非就是要测共享假设（LKA-T2 B）。
3. **换 controller**：没有第二个原版值可参照。可试 `LinkAllianceControllerX`（未知名）、`LinkTeamController`、`AllianceDescriptionController` 或空串，观察加载 / 日志 / 行为（LKA-T3）。未知名字被忽略、报错或崩溃均未知。
4. **删槽 / 改槽名 / 重复槽 / 跨宿主加**：原版无样本，按 LKA-T1 / LKA-T5 在一次性副本做；不要直接动唯一原版。槽名是否参与分派未知（TModularUnitDescriptor 的 MOD-T3 也尚未测）。
5. **克隆整条队伍模板**：属于 TModularUnitDescriptor 的范围 —— 宿主 4 个属性（新的 16 B `DescriptorId`、唯一 `_ShortDatabaseName`、Modules、WorldIndex 按同类层号）、8 / 5 个模块及子链（`#114252 → #18436` 等）都要一起克隆；模块对象 top=False。只克隆 `#114254` 不会自动新建 Team 模板。
6. **不要为了改“联盟关系 / 联盟名字 / 联盟成员”改本类**：NDF 里本类没有这些字段；实际数据在运行期（`TAlliancesManager`、`TCommonInGameAlliancesRelationsLogic`、脚本 / GD / 地图）。本档未找到 UI 文本、旗帜等对应的 NDF 字段。

### 6.4 改完核对

`class_id=286`；`ControllerName` 解析为 `LinkAllianceController`；`#114254`（或 clone）仍只有 prop 1607；两宿主 `'LinkAlliance'` 槽仍指向期望对象；全库 ObjectReference 入边仍为期望的 2 条（修改引用后，应一边指 clone、一边指原版）；clone 不在 TOPO、无 EXPR。不要改其它文件 / 不要给 `#114254` 补 `_ShortDatabaseName`。

## 7. 坑（速查）

1. **不是可部署单位模块**：只挂在 `TModularUnitDescriptor` 队伍模板的 `LinkAlliance` 槽；T-34-85M `#19914` 闭包（295 对象 / 107 类）没有 `TModularUnitDescriptor`，与 `#114254` 闭包交集 0。别把它加进普通单位的 `Modules`。
2. **只有一个字段**：全类只有 `ControllerName`；没有 alliance 编号、目标引用、成员列表、关系、数值、本地化文本、Flag、`_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug`。不要补字段，不要当它是“联盟关系配置表”。
3. **共享陷阱**：`#114254` 同时被 `#114244.Modules[7]` 与 `#114262.Modules[4]` 引用，是 14 个模块对象里唯一 2 入边的。原地改 `ControllerName` = 经典队伍与战略队伍一起变（模板级或影响两模式所有队伍，推断）；只改一边要先 clone `#114254` 再改单边引用。
4. **不是 selector**：全库 10,918 个 `TModuleSelector`、33 个 ControllerName 里没有 `LinkAllianceController`，0 个 Default 指向 `#114254`；没有 Selection / Default 结构可克隆。
5. **对象里没有指向联盟的边**：0 条 ObjectReference 出边、闭包=自身。不要到 `#114254` 里找 `#114245` / `#114263` 的链接目标；“link”是运行期行为。反过来，联盟宿主 `#114245` / `#114263` 的 Modules 里只有描述模块，**没有** `LinkAlliance` 槽。
6. **索引陷阱**：`schema_reference.json` 的 `samples: ["29596"]` 是 STRG 索引不是字面值；实际是 `LinkAllianceController`。编辑时写名字。
7. **后缀陷阱**：EXE 的 `LinkAllianceControllerName` / `LinkAllianceModuleName` 是 C++ 注册常量名；NDF 值不带 `Name` / `ModuleName` 后缀 —— ControllerName 写 `LinkAllianceController`，槽名才是 `LinkAlliance`。
8. **top=False、无 EXPR**：不在 TOPO；按名字找用宿主导出 `$/GFX/Everything/WargameTeamUnitDescriptor` 与 `$/GFX/Everything/WargameStrategicTeamUnitDescriptor`，或按类枚举后再进 `Modules['LinkAlliance']`。
9. **没有第二个原版 controller 值**：换未知 ControllerName 的后果（忽略 / 报错 / 崩溃）未测；不要把改它当任意可调开关。
10. **别混 `TLinkTeamModuleDescriptor`**：单位→team 的链接是另一类（class 85）、别的槽 `LinkTeam`、3 个实例、3 个 ControllerName。它在 T-34 的 25 个槽里；本类不在。
11. **别混联盟描述**：`TAllianceDescriptionModuleDescriptor #114255`（经典联盟 #114245）与 `TStrategicAllianceDescriptionModuleDescriptor #114274`（战略联盟 #114263）是不同类、不同槽；名字里都有 Alliance，但都与本类无引用边。
12. **别混 `TGroupModuleDescriptor #114256`**（WargameGroup `#114246` 的 `GroupModule` 槽）、牌组/阵营的 Alliance / Coalition（`TDeckRulesModifier.ModifiersForAlliance` 的 BLUFOR/REDFOR；Mod SDK `decks.md` 的 `Alliance` UI 词）、以及地图 / 战役 GD 的 `AllianceNum` / `NumAlliance` / `AlliancePriority` 字段。
13. **槽名和值不是同一回事**：`Modules` 是 T_LIST of 单键 T_MAP `{TableString → ObjectReference}`；槽名 `LinkAlliance`（29581，全库 2 次）与 ControllerName `LinkAllianceController`（29596，全库 1 次）不同。
14. **跨模式不要想当然**：#114244 是经典 Wargame 队伍（WorldIndex=2，8 槽），#114262 是战略队伍（WorldIndex=4，5 槽）；同一 `#114254` 在两个宿主里都叫 `LinkAlliance`，但其它同槽名模块的类 / controller 有差异（TModularUnitDescriptor 深档 L230），不能照搬。
15. **范围**：本档只复核了 `everything.ndfbin`；`world.ndfbin` / 菜单 / UI 等其它 ndfbin 是否还有同名实例 / 注册表未知（见 §9）。
16. **E-001**：本类没有 `0x09+0xAAAAAAAA` import 字段；唯一字段是 `TableString (0x07)`，不要用“TRAN 名字”去解读它。

## 8. 实验规格（全部 `not_run`；交给统一测试通道）

| id | what | 预期 / 判读 |
|---|---|---|
| **LKA-T1** 删模块（经典一侧） | 一次性副本只删 `#114244.Modules[7]{LinkAlliance→#114254}`（其余 7 槽与所有其它对象不动），保留 `#114262` 原样；跑原版对照。启动经典 Wargame 遭遇战/多人（能到队伍/联盟层）与 Army General。记录加载日志、队伍/联盟 UI、能否建立联盟、AI、存档/读档。 | 经典一侧异常而 Army General 正常 → 支持“队伍→联盟链接”；经典完全无变化 → 槽可能非必需或经典走另一条路径；两侧都异常 → 共享/模板级假设需复核。 |
| **LKA-T2** LinkAlliance 共享 | A：克隆 `#114254` 为 `#114254'`（仍只有 `ControllerName='LinkAllianceController'`、top=False），只把 `#114262.Modules[4]` 指 clone，`#114244` 仍指原版；分别启动经典与 Army General。B：另一份副本直接把共享 `#114254.ControllerName` 改成不存在的名字（如 `NoSuchLinkAllianceController`），两模式各看一次。 | A 两模式各自正常、互不牵连 → 支持对象级共享可单边解耦；B 若两模式同时异常 → 支持两宿主都实例化并消费同一 controller 名；只影响一边则需查哪边真正实例化该模块。 |
| **LKA-T3** 换 controller | 克隆 `#114254` 四组：A→`LinkTeamController`；B→`AllianceDescriptionController`；C→`LinkAllianceControllerX`；D→空串 / 删属性（若允许）。各只让 `#114244.Modules[7]` 指 clone；启动经典 Wargame 进入队伍/联盟界面。 | A/B 出现他功能或报错 → ControllerName 是实际分派键且可能按白名单/注册表匹配；C/D 被忽略、日志报错或崩溃 → 可界定合法值域；同时验证去掉 Name / Module 后缀的约定。 |
| **LKA-T4** 运行期语义（联盟状态） | 经典遭遇战建多队伍（≥2 队，可加 AI），尝试结盟/解盟；记录 Lua/日志中 alliance 编号、alliance mode、队友/敌人/中立关系（EXE 有 `JoinOtherTeamAlliance`、`SetAllianceNum`、`GetAllianceAlliedWithAllNum` 等名字）。再对 LKA-T1 删槽副本重复：是否仍有 alliance 编号、能否加入联盟、共享金钱/联盟 UI 是否异常。用只读调试器/日志查看 team 上 `TLinkAllianceModule` / `TUnitAllianceModuleData` 字段（是否含 alliance UID）。 | 删槽后 team 无 alliance 编号/无法结盟 → 支持 team→alliance 链接；编号照旧只 UI 不显示 → 只参与显示/关系缓存；运行时数据类里出现 alliance UID → 可钉字段偏移（类似 TLinkTeamModule +0x10 = team UID 的发现）。 |
| **LKA-T5** 槽名 / 跨宿主 | A：把 `#114244.Modules[7]` 的 map 键 `LinkAlliance` 改成 `LinkAllianceX`（值仍 `#114254`）；B：同一 Modules 再插一条 `{LinkAlliance→#114254}` 形成重复键；C：克隆 `#114254` 作为新槽加进联盟宿主 `#114245.Modules`（键 `LinkAlliance`）；D：把它加进普通 `TUniteAuSolDescriptor` / `TUniteDescriptor` 的 Modules。各单独副本，启动经典与 Army General。 | A 失效 → 槽名参与分派（与 `TModuleNamesManager` 注册名有关）；A 正常 → 槽名可能只是标签；B/C/D 成功、被忽略或崩溃分别界定额外槽 / 跨宿主 / 普通单位的容错。 |
| **LKA-T6** 运行期数据类探针 | 原版与 LKA-T1/T2 副本：只读调试器/日志在 team 实例化后定位 `TLinkAllianceModule` / `TUnitAllianceModuleData` 实例，记录大小、字段（整型 alliance id / UID / 指针？）、是否与 `TUnitTeamModuleData` 共存；经典多队与 Army General 各查一次；尝试找 `#114245` / `#114263` 的运行时对应。 | 有整型 alliance id → 记录偏移及与 GD `AllianceNum` 的关系，补 NDF 无字段空白；只有指针/容器 → LinkAlliance 只做运行时关联；无法定位 → 可能不是按常规 `TModularUnitInstance` 方式实例化。 |

## 9. 不确定项（open_questions）

1. **`LinkAllianceController` 到底做什么**：team 实体 → alliance 实体的归属链接、队伍间“结盟/解盟”开关，还是仅注册 / 初始化关系？绑定到 `#114245`（经典联盟）还是 `#114263`（战略联盟）？何时建立（对局开始 / 大厅 / 战役初始化）？未实测。
2. **`TUnitAllianceModuleData` 的字段**：alliance UID / num / 关系表 / 指针？`TLinkAllianceModule` 如何读写它？与 `TUnitTeamModuleData`、`TUnitAllianceDescriptionModuleData` 的关系？目前只有 RTTI 类型名。
3. **为什么同一 `#114254` 同时服务经典队伍 `#114244` 与战略队伍 `#114262`**？一个 controller 兼容两种模式，还是因为没有可配置字段而简单复用？给一边单独 clone（同 ControllerName）行为是否完全一致？
4. **这里的 Alliance 是哪一层**：`TAlliancesManager` / `TCommonInGameAlliancesRelationsLogic` 管理的会话层同盟（alliance num、allied/enemy/neutral/surrendered、共享金钱），还是别的队伍分组？与 `TAllianceDescriptionModule` / `TStrategicAllianceDescriptionModule` 是否同一实体？
5. **联盟成员 / 关系如何创建**：是否经由 Lua / 脚本的 `InitAllianceAndTeams`、`JoinOtherTeamAlliance`、`SetAllianceNum`、`ShareMoneyAccordingToAlliance`、`SetAllianceMode` 等（EXE 有这些名字），还是 GD 的 `AllianceNum` / `AlliancePriority` / `NumAlliance`？本 controller 是否直接调用它们未证明。
6. **ControllerName 匹配 / 注册**：`TControllerNamesManager` 槽 0x94 与 `TModuleNamesManager` 槽 0x84 是否硬编码枚举？未知 controller 名被忽略、报错还是崩溃？分派看类名、ControllerName 还是槽名？
7. **删掉 `LinkAlliance` 槽 / 改槽名 / 改 ControllerName / 加给其他宿主**（联盟 `#114245` / `#114263`、普通单位）后果未知；原版两个 Team 模板都含它，没有“缺槽”对照。
8. **别的 NDF 文件**：`world.ndfbin`、菜单 / UI ndfbin、DLC 的 ndf 是否也有 `TLinkAllianceModuleDescriptor` 实例或控制器注册表？本档只扫了 `everything.ndfbin`。
9. **NDF 层是否真的完全无 team→alliance 数据**：4 个 `TModularUnitDescriptor` 只有 `DescriptorId / Modules / WorldIndex / _ShortDatabaseName`；没有任何 alliance id 字段。是否真的只能由运行时（存档 / 对局设置）持有？
10. **`TAlliancesManager` / `TCommonInGameAlliancesRelationsLogic` 与本模块的调用关系**仅有 RTTI 邻接与命名证据，没有 NDF 引用链；需运行期 / 反汇编确认。
11. **EXE 中 `LinkAllianceController` 只作为 `…ControllerName` 的前缀**（无独立字面量）；引擎是否按“去掉 Name 后缀”匹配 controller 名？其他 11 个 controller 同一约定，未用调试器证实。
12. **为什么数据类名是 `TUnitAllianceModuleData`（Unit）而宿主是 Team 层**？是否所有 `TModularUnit`（team / alliance）统一按 unit 模块体系处理？
13. **实际 UI / 流程影响**：经典单人 / 遭遇战（非多人）与 Army General 里哪些界面、流程消费 LinkAlliance（联盟列表、关系图标、共享金钱面板等）未知。

## 10. 证据与来源

- `data/ndf/everything.ndfbin`（SHA-256 同文首）：2026-12-22 `core/ndf.py` 只读全量复算（1 实例 #114254、class_id 286、prop 1607 唯一、1/1、idx 29596→`LinkAllianceController`、2 条入边 #114244.Modules[7] / #114262.Modules[4]、0 出边、闭包 1、无 selector、T-34 闭包交集 0、各闭包计数、EXPR 自解析 15,877 节点 / 15,874 绑定）。
- `data/reports/schema_reference.json`（本类 objects=1，ControllerName used=1/total=1/fill=1.0/samples=['29596']）；`data/schema/unit_schema/class_schema_all.json`（objects=1 / property_count=1 / occurrences=1）；`archive/shelved/bigmek_data/schema/component_audit.json`（count=1, sample_ids=[114254], missing_count=0）；`archive/shelved/projects/editor/zh_labels.json` 仅自动直译“模块描述符”，未当语义证据。
- `docs/UNIT_SCHEMA.md` L579（本类 1 实例 / 1 属性 ControllerName）；L572、L580、L582–L586（同家族对照）；`docs/NDF_DATA_GRAMMAR.md` L229–248（Modules 的 MapList 键→值与直挂形态）；`docs/modules/DEEP_PLAN.md` §2 L27–51；`docs/modules/DEEP_ERRATA.md` L6–45（E-001：本类无 import 字段，不受影响）。
- `docs/modules/deep/TModularUnitDescriptor.md` L48、L63、L94、L100、L130、L173、L190、L211、L222、L230、L237（共享 #114254 / MOD-T2）；同名 `.json`（batch26 深档）：4 个宿主、14 个模块、#114254 两入边。
- `docs/modules/deep/TAllianceDescriptionModuleDescriptor.md` L42、L109、L122、L133、L171、L179（对照 + 同一字符串线索）；同名 `.json`（batch32 深档）。
- `docs/modules/deep/TLinkTeamModuleDescriptor.md` L11、L24、L31、L72、L194、L202、L204（`TLinkTeamModule +0x10 = gameplay team UID` 与“别混 TLinkAllianceModuleDescriptor”）；同名 `.json`（batch26 同类档案）。
- `docs/modules/deep/TGroupModuleDescriptor.md` L31–50、L72–87（同构 controller-only 模块与 EXPR / top 的解析口径）；`docs/modules/05-identity-logic.md` L99–112（旧的 TLinkTeamModuleDescriptor 浅析，供对照；不含本类）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L7202–7204、L13873、L13876、L6689、L9007、L6669、L6690、L13879–13880、L6820–6821、L7311–7312、L6932；`archive/shelved/reverse_engineering/re_xrefs.pkl`（绝对地址 xref 索引）；`archive/shelved/reverse_engineering/re_hits.txt`（grep 本类地址 / LinkAlliance 0 命中）。
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）：只读 ASCII 扫描；capstone 反汇编 0xAE4D90 / 0xAE97D0 / 0xAE9D90 与注册块；xref 索引查询。
- 社区（查过、无本类直接资料）：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（12 篇）与 rd_mod-src 的 docs/tools、各研究仓 grep `LinkAlliance` / `TLinkAllianceModuleDescriptor` / `LinkAllianceController` / `TUnitAllianceModuleData` → **0 命中**；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/guides/decks.md` L16 的 “Alliance lists the countries offered by a side” 是牌组 UI 词；`archive/research/rd_mod-src/development/docs/combat_map_creation.md` L91 的 `NumAlliance` 是地图字段；均与本类无关。
- Web（2026-12-22）：检索 `"TLinkAllianceModuleDescriptor"`、`"LinkAllianceController"`、`"LinkAllianceModule" Wargame`、`"TUnitAllianceModuleData"`、`Wargame Red Dragon alliance team descriptor` 等 → 无相关公开页；核对 [TK3600 Wargame Red Dragon modding wiki cheat-sheet](https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets) —— 无 LinkAlliance 条目。未采信外部断言。
- `docs/modules/DEEP_COVERAGE.md` L318（队列条目：链接联盟模块描述符 · other）。
- 自检：126,019 个对象的全属性递归引用扫描；`schema_reference.json` 与 `class_schema_all.json` 计数一致；无任何 NDF 写入、无游戏启动。

## 11. 订正 / 与其他档案的一致性

- 任务线索里的 **`#114254` 正确**：本类唯一实例就是 `#114254`（class_id 286，top=False）；不是 `#114244`（队伍宿主）、`#114255`（联盟描述）、`#114256`（组模块）。
- 核对 batch26 `TModularUnitDescriptor` 深档：`#114244.Modules[7]{LinkAlliance}→#114254` 与 `#114262.Modules[4]{LinkAlliance}→#114254` 两条记录均正确；4 个 `TModularUnitDescriptor` 的 15 条 `Modules` 边 / 14 个模块对象 / 唯一共享 `#114254` 复核一致。
- 核对 `TLinkTeamModuleDescriptor.md` L202 与 `TAllianceDescriptionModuleDescriptor.md` L42 / L109 / L122 / L171：对 `#114254` class_id=286、`ControllerName='LinkAllianceController'`、2 宿主共享的描述一致。
- `schema_reference.json` 的 `samples` 是字符串表索引不是字面值；实际值是 `LinkAllianceController`。`docs/UNIT_SCHEMA.md` L579（1 实例 / 1 属性）与真实数据一致，无需改。
- 旧浅层 `docs/modules/05-identity-logic.md` 未收录本类；其 `TLinkTeamModuleDescriptor` 的“编队链接”读法已被 TLinkTeam 深档纠正（不影响本类）。`TGroupModuleDescriptor` 的 `GroupModule` 与本类无关，别混。
