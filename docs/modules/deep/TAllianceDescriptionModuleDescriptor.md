# TAllianceDescriptionModuleDescriptor — 经典 Wargame 联盟层的“联盟描述”控制器模块

> **状态**：`needs_test` · **置信度**：`推测`（结构、计数、引用 = 确定；运行期语义 = 推测）
> **档案**：[TAllianceDescriptionModuleDescriptor.json](../../../data/modules/deep/TAllianceDescriptionModuleDescriptor.json) · 2026-12-22 · `deep-alliancedesc`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；另对 `data/orig/WarGame3.exe.orig`（30,103,040 B）做了只读字节串扫描。**本轮不启动游戏，`tests` 全部 `not_run`。**

## 0. 一句话

**名字叫“联盟描述”，对象里却没有任何描述文字。** 这是 `TModularUnitDescriptor #114245`（经典 Wargame 联盟宿主）的 `Modules[0]{AllianceDescription}` 所直挂的唯一控制器型小模块：全类只声明一个 `ControllerName`，值为 `AllianceDescriptionController`。它的作用是把联盟级模块化单位接到对应的运行时实现（`TAllianceDescriptionModule`）；姓名/说明/旗帜等文本与美术数据不在这个 NDF 对象里。

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **1**：`#114255`（class_id 287，top=False） |
| 类计数排名 | 232 / 375（与另外 143 个单实例类并列） |
| 声明属性 | **1**：`ControllerName`（1608，TableString） |
| 填充 | 1/1（100%）；未知 prop 0 |
| ControllerName | 索引 29597 → `AllianceDescriptionController` |
| 入边 | **1**：`#114245.Modules[0]{AllianceDescription}` → `#114255` |
| 出边 | 0 条 ObjectReference；闭包 = 自身（1 对象） |
| 共享 | **无**（1 对象、1 入边） |
| T-34-85M `#19914` 可达 | **0** |

## 1. 它做什么 / 它在哪

`TAllianceDescriptionModuleDescriptor` 位于 `TModuleDescriptor` 家族，是一个 **controller-only** 模块描述符。EXE 的 RTTI 给出同一套运行期家族：`TAllianceDescriptionModuleDescriptor`（RTTI 紧邻 `TModuleDescriptor`，推断为基类）、`TAllianceDescriptionModule`（RTTI 紧邻 `TModuleInstance`）、`TCommonGameplayUnitModuleIATo3D<TUnitAllianceDescriptionModuleData>`，以及数据类 `TUnitAllianceDescriptionModuleData`。这说明 NDF 对象只是“描述符/配置壳”，真正的联盟描述功能由匹配 `ControllerName` 的运行期模块按数据类创建（只证明类存在，行为未实测）。

全库只有 1 个实例 `#114255`，被唯一 `TModularUnitDescriptor #114245` 的 `Modules[0]` 以键 `AllianceDescription` 直挂：

```text
TUniteDescriptorConstantes #114243 (top-level, 0 NDF 入边)
└─ AllianceUnitDescriptor → TModularUnitDescriptor #114245  WargameAllianceUnitDescriptor  WorldIndex=3
     └─ Modules[0] {AllianceDescription → TAllianceDescriptionModuleDescriptor #114255}
          └─ ControllerName (TableString idx 29597) = "AllianceDescriptionController"
               └─ （无 ObjectReference 出边；闭包=自身）

对照（不是本类）：
TModernWarfareUniteDescriptorConstantes #114259
└─ ModernWarfareStrategicAllianceDescriptor → TModularUnitDescriptor #114263  WargameStrategicAllianceUnitDescriptor
     └─ Modules[0] {StrategicAllianceDescription → TStrategicAllianceDescriptionModuleDescriptor #114274}
          └─ ControllerName = "AllianceDescriptionController"（同一字符串，另一个对象）

#114244.Modules[7]{LinkAlliance → TLinkAllianceModuleDescriptor #114254} 被 #114244 与 #114262 两宿主共享（本类不共享）
```

- 宿主 `#114245` 的 `_ShortDatabaseName='WargameAllianceUnitDescriptor'`、`WorldIndex=3`；深档 `TModularUnitDescriptor` 把它定位为**经典 Wargame 的联盟层**（与战略联盟 `#114263` 同为 WorldIndex=3）。这一层级判读来自命名 + 常量字段 + 同表分布，是强推断。
- 战略联盟侧是**另一个类** `TStrategicAllianceDescriptionModuleDescriptor #114274`（class_id 294），挂在 `#114263.Modules[0]{StrategicAllianceDescription}`，却使用**同一个 ControllerName 字符串** `29597`。经典/战略的 TeamDescription（`#114253`/`#114272`）也共用 `TeamDescriptionController`，属于同一设计套路。
- 由类名、槽名 `AllianceDescription`、controller 名、与 TeamDescription 的同构、以及 RTTI 的 `TAllianceDescriptionModule`/`TUnitAllianceDescriptionModuleData`，可以**推断**它是联盟层的“联盟描述/信息”功能；但本类没有文本字段，**具体展示联盟名称、旗帜还是描述正文、出现在哪个界面（大厅/载入/战局内/结算/战役），没有直接数据证据**，未实测。

## 2. 唯一实例与接线

### 2.1 对象本身

| 项 | 值 |
|---|---|
| 对象 id / 类 / class_id | `#114255` / `TAllianceDescriptionModuleDescriptor` / **287** |
| top-level | **False**（不在 TOPO；嵌套在 #114245.Modules 里） |
| 声明属性（全部） | **1 个**：`ControllerName`（prop **1608**） |
| 物理值 | TableString（类型 0x07，4 B）：索引 **29597** → `AllianceDescriptionController` |
| 填充 | 1/1（100%）；未知 prop 0 |
| ObjectReference 出边 | 0 条；BFS 闭包 = `{#114255}`（1 对象） |
| 入边 | 1 条，仅来自 `#114245.Modules[0]` 的 map 键 `AllianceDescription`（字符串索引 29583） |

原始 OBJE 位置：`n.objects[114255].offset = 17,336,445`（只读解析值）；属性序列化顺序只有 `[1608]`。

### 2.2 宿主与上游

| 层级 | 对象 | 关键字段 |
|---|---|---|
| 顶层常量 | `TUniteDescriptorConstantes #114243` | 全库唯一实例；top-level；**0 入边**；`AllianceUnitDescriptor→#114245`；另有 `TeamUnitDescriptor→#114244`、`GroupUnitDescriptor→TUniteDescriptor #114246` |
| 联盟宿主 | `TModularUnitDescriptor #114245` | top-level；`_ShortDatabaseName='WargameAllianceUnitDescriptor'`（索引 29584）；`DescriptorId=00000000000000000000000034000000`（4×LE u32 `[0,0,0,52]`）；`WorldIndex=3`；`Modules` 长度 1 |
| 槽 | `Modules[0]` | 单键 map：`{'AllianceDescription'（索引 29583）→ ObjectReference(114255, 287)}` |
| 本模块 | `TAllianceDescriptionModuleDescriptor #114255` | `ControllerName='AllianceDescriptionController'`（索引 29597） |

- 宿主的 `Modules` 物理类型是 `T_LIST (17)`，每个元素是恰含 1 对的 `T_MAP (34)`（TableString → ObjectReference）；口语称 MapList。**本类的入边值是模块对象引用本身，不是 `TModuleSelector`**（全库 0 条 selector 指向本类）。
- `#114245` 的 4 个声明属性（按序列化序）：`DescriptorId`(1591)、`Modules`(1592)、`WorldIndex`(1593)、`_ShortDatabaseName`(1594)，4/4 填充；详见 [TModularUnitDescriptor.md](TModularUnitDescriptor.md) L70–101。
- 从 `#114243` 出发的闭包 = **37 对象 / 20 类**（含本类）；`#114243` 本身 top-level、0 入边，是常量单例，不是孤儿。

## 3. 全部声明属性（1 个）

### 3.1 `ControllerName`（prop 1608，TableString，1/1）

- **含义**：模块控制器名/分派键。它决定这个 `AllianceDescription` 槽由哪一个运行时 controller 实现来实例化 `TAllianceDescriptionModule`；不是显示文本，也不是槽名（槽名是父级 `Modules` map 的键）。
- **全库值分布**：仅 1 个实例、1 个值，TableString 索引 **29597** → `AllianceDescriptionController`。
- **同串复用**：同一字符串索引 29597 还被战略联盟的独立对象 `TStrategicAllianceDescriptionModuleDescriptor #114274` 的 `ControllerName` 使用（全库该 TableString 共出现 2 次）；本类只出现 1 次。两个对象不是共享，只是字符串表复用。
- **不是对象引用**：`ControllerName` 是内联 4 B 索引，不会产生引用边。对象没有子模块/出边。
- **没有别的字段**：schema_reference、class_schema_all、真实对象三者一致——本类**没有** `Description`、`Name`、`Flag`、`FlagTexture`、`Icon`、`LocalisationToken` 等字段；也没有 `_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug`。

**编辑注意**：

1. 编辑器显示/写入的应是字符串 `AllianceDescriptionController`；**不要写 `29597`**（`schema_reference.json` 的 `samples: ["29597"]` 是 TableString 的字符串表索引，不是值）。字符串索引是文件内表示，跨版本/重建会变，编辑器应使用名字。
2. **不要照抄 EXE 反射字段名**：EXE 有 `AllianceDescriptionControllerName`（0x15a4f28）、`AllianceDescriptionModuleName`（0x15ac0b4）、`StrategicAllianceDescriptionModuleName`（0x15aca28），NDF 实际值不带 `Name` 后缀，也不带 `Module` 后缀。
3. 没有第二个原版值可换；改 `ControllerName` 前先克隆，并按 §8 的 AD-T1/AD-T2 验证。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（正好 1 条）

| 来源对象 | 来源类 | 字段 / 槽 | → 目标 |
|---|---|---|---:|
| `#114245` | `TModularUnitDescriptor` | `Modules[0]`，键 `AllianceDescription`（字符串 29583） | `#114255` |

- 2026-12-22 对全部 126,019 个对象的属性（含 List/Map/MapList 递归）扫描：**指向 #114255 的 ObjectReference 仅此 1 条**。0 条来自 `TModuleSelector.Default` / `TModuleSelectorFilter.Descriptor` 或其他类。
- 上游：`TUniteDescriptorConstantes #114243.AllianceUnitDescriptor → #114245`（#114243 全库 1 个实例，top-level，0 入边）。再往上没有 NDF 边（引擎按常量单例读取，同类深档结论；不要因 0 入边删 #114243）。
- 同类的其他对象没有任何入边（本类只有 1 个实例）。

### 4.2 出边 / 共享

- **出边 0 条**：唯一属性 `ControllerName` 是内联 TableString；无 `ObjectReference`、无子模块、无 selector。闭包只有 `#114255` 自己。
- **不共享**：#114255 只有 1 个宿主（#114245）、1 条入边。与 `TLinkAllianceModuleDescriptor #114254`（被 #114244 与 #114262 两宿主共用）不同。改 #114255 只影响经典 Wargame 联盟层；仍建议先 clone 保留原版。
- 字符串表使用：#29583 `'AllianceDescription'` 全库只出现 1 次（#114245.Modules 键）；#29584 `'WargameAllianceUnitDescriptor'` 只出现 1 次（#114245._ShortDatabaseName）；#29597 `'AllianceDescriptionController'` 出现 2 次（#114255、#114274）。

### 4.3 T-34 可达性

**不可达（0 条路径）**。T-34-85M `#19914` 的 BFS 闭包为 295 对象，与 `#114243` 闭包（37 对象 / 20 类，含 `#114255`）交集为 **0**。T-34 的 `Modules` 没有 `AllianceDescription` 槽；也没有从 `TUniteAuSolDescriptor`/`TUniteDescriptor` 普通单位指向本对象的边。改这里不会改变 T-34、军械库或单位列表。

### 4.4 家族对照（别混）

| 类（class_id） | 实例 | 宿主 / 槽 | ControllerName | 共享 |
|---|---:|---|---|---|
| `TAllianceDescriptionModuleDescriptor`（287） | #114255 | #114245.Modules[0] `AllianceDescription` | `AllianceDescriptionController` | 无，1 入边 |
| `TStrategicAllianceDescriptionModuleDescriptor`（294） | #114274 | #114263.Modules[0] `StrategicAllianceDescription` | `AllianceDescriptionController`（**同串**） | 无，1 入边 |
| `TLinkAllianceModuleDescriptor`（286） | #114254 | #114244.Modules[7] `LinkAlliance`；#114262.Modules[4] | `LinkAllianceController` | **2 宿主共享** |
| `TWargameTacticalBattleTeamDescriptionModuleDescriptor` | #114253 | #114244.Modules[6] `TeamDescription` | `TeamDescriptionController` | 1 入边 |
| `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` | #114272 | #114262.Modules[2] `TeamDescription` | `TeamDescriptionController` | 1 入边 |

## 5. EXE / RTTI 静态证据（只读，未执行）

`data/orig/WarGame3.exe.orig`（30,103,040 B）ASCII 串扫描：

- 0x15a30f8 `TAllianceDescriptionModuleDescriptor`
- 0x15a4f10 `TControllerNamesManager`，0x15a4f28 `AllianceDescriptionControllerName`
- 0x15ac0a0 `TModuleNamesManager`，0x15ac0b4 `AllianceDescriptionModuleName`，0x15aca28 `StrategicAllianceDescriptionModuleName`
- 0x15a52d4 `LinkAllianceControllerName`；0x15aa794 `TLinkAllianceModuleDescriptor`；0x15ca418 `TStrategicAllianceDescriptionModuleDescriptor`
- 0x19a3e24 `ChangeAllianceName`、0x1992b98 `InitAllianceAndTeams`（Lua 注册串，只作 alliance 名/关系属运行期管理的侧面旁证）
- EXE 中 `AllianceDescriptionController` **只作为** `AllianceDescriptionControllerName` 的前缀出现，无独立字面量；NDF 的 ControllerName 值是不带 `Name` 后缀的 `AllianceDescriptionController`。其余 controller 也遵守这一命名惯例。

RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：

| 行 | 类型名 |
|---:|---|
| L6685 | `TAllianceDescriptionModuleDescriptor` |
| L6686 | `TModuleDescriptor`（紧邻基类） |
| L6687 | `TAllianceDescriptionModule` |
| L6689 | `TCommonGameplayUnitModuleIATo3D<TUnitAllianceDescriptionModuleData>` |
| L6690 | `TSingleton<TAlliancesManager>` |
| L9005–9007 | 战略版 `TStrategicAllianceDescriptionModuleDescriptor` / `...Module` / 对应 IATo3D 特化 |
| L13874–13876 | `TUnitAllianceDescriptionModuleData`、`TUnitStrategicAllianceDescriptionModuleData`、`TUnitAllianceModuleData` |
| L6820 / L7311 | `TControllerNamesManager` / `TModuleNamesManager` |

上述 `TModuleDescriptor`、`TModuleInstance`、`TCommonGameplayUnitModuleIATo3D`、`TAllianceDescriptionModule`、`TUnitAllianceDescriptionModuleData` **都不在 375 个 NDF 类里**（`data/reports/schema_classes.json` 无这些名字）：它们只是 EXE RTTI 类，所以 NDF 侧可序列化的数据只有 `ControllerName`。

另有 `archive/shelved/docs/archive/handover/RE_FILEREAD_INVENTORY.md` L788：vtable 条目把 0x57E030（16 B，callers=84）标为 `TSceneryDescriptorMultiMode::vfunc[17], TCommonGameplayUnitModuleIATo3DVTUnitAllianceDescriptionModuleData::vfunc[7]`。这仅说明该模板特化出现在 vtable/函数表，**不能推出行为**。

**没有找到的直接证据**：本类的描述文本、本地化 token、Name/Flag/Texture 字段名；也没有找到 `AllianceDescriptionController` 的 C++ 实现体/读取点。`TAlliancesManager`、`TCommonInGameAlliancesRelationsLogic` 与 Lua 的 `ChangeAllianceName` 只是“联盟名称在运行期管理”的语境证据，NDF 中没有直接引用链把它和 `#114255` 连起来。

## 6. 怎么用 / 怎么改

1. **定位**：从 `TUniteDescriptorConstantes #114243` → `AllianceUnitDescriptor` → `TModularUnitDescriptor #114245` → `Modules[0]{AllianceDescription}` → `#114255`。T-34 等普通单位页到不了；它的对象页只有 `ControllerName` 一个字段，没有子模块。
2. **认清职责**：不要在这里找“联盟描述文本/名称/标志”。本类没有这些字段。要改文案/旗帜，应去运行时数据/UI/本地化方向找（当前未定位，见 §9）；改本对象不会改文本。
3. **唯一可编辑字段**：`ControllerName`，唯一原版值 `AllianceDescriptionController`（字符串表索引 29597）。编辑器写字符串名，不要写 29597，不要写带 `Name` 后缀的反射字段名。
4. **接线**：`Modules` 项保持单键 map：`{TableString 'AllianceDescription' → ObjectReference #114255}`，物理是 `T_LIST` of 单键 `T_MAP`。这是**直挂**（不是 `TModuleSelector`，没有 Selection/Default）。键的字符串索引是 29583；不要随意改键（除非做 AD-T3）。
5. **克隆 / 改写**：先克隆 `#114255`（无子链，只需这一个对象），把 `#114245.Modules[0]` 指向克隆，原对象留作对照。它不共享，但不要直接改唯一的原版对象。
6. **加给别的宿主**：克隆 `#114255` 后，在目标 `TModularUnitDescriptor.Modules` 追加 `{'AllianceDescription'→clone}`。战略联盟宿主用 `TStrategicAllianceDescriptionModuleDescriptor #114274` / `StrategicAllianceDescription` 槽，不要把两种类当同一对象。跨宿主/跨模式没有原版样本，先按 AD-T3 测。
7. **克隆整个联盟宿主**：若克隆 `#114245`，要带 4 个宿主属性（新的 16 B `DescriptorId`、唯一 `_ShortDatabaseName`、`Modules`、`WorldIndex=3`），模块对象保持嵌套（top=False）。本类没有 `_ShortDatabaseName`/`DescriptorId`，不要补；它不在 TOPO。
8. **核对**：`class_id=287`；`ControllerName` 解析为 `AllianceDescriptionController`；`#114245.Modules` 的 `AllianceDescription` 指向它；`#114243.AllianceUnitDescriptor` 仍指向 `#114245`；不要把本对象挂到 `TUniteAuSolDescriptor` 等普通单位。

## 7. 坑（速查）

1. **名不副实**：类名有 `Description`，但全部声明属性只有 `ControllerName`；无 `Description`/`Name`/`Flag`/`Texture`/本地化 token。想改联盟描述文字，这里无可改字段。
2. **两个“联盟描述”别混**：本类 `#114255`（class 287，prop 1608）挂经典联盟 `#114245` 的 `AllianceDescription` 槽；战略联盟 `#114263` 的 `StrategicAllianceDescription` 槽指向 **`TStrategicAllianceDescriptionModuleDescriptor #114274`**（class 294，prop 1623）。两者只有 ControllerName 字符串相同（29597）。
3. **别混 `TLinkAllianceModuleDescriptor #114254`**：class 286，`ControllerName=LinkAllianceController`；被经典团队 `#114244` 与战略团队 `#114262` 共享 2 条入边。本类只被 `#114245` 独享 1 条入边。
4. **别混 TeamDescription**：`#114253`（TWargameTacticalBattleTeamDescriptionModuleDescriptor）与 `#114272`（TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor）的 ControllerName 都是 `TeamDescriptionController`，挂在 team 宿主（#114244/#114262），与本类不同层。
5. **不是普通单位模块**：T-34-85M `#19914` 的闭包（295 对象）与本链（#114243 闭包 37 对象）交集 0；`TUniteAuSolDescriptor`/`TUniteDescriptor` 都不引用它。不要把它挂进可部署单位的 `Modules`。
6. **非 top-level**：`#114255` 不在 TOPO（top=False），是 #114245 的嵌套模块对象。克隆/导出不要把它改成 top-level；不要补 `_ShortDatabaseName`/`DescriptorId`/`ClassNameForDebug`。
7. **0 条出边、无子模块、无 selector**：闭包=自身；全库 0 条 `TModuleSelector` 指向本类。不要按 selector 的 `Selection`/`Default` 结构克隆。
8. **索引陷阱**：`schema_reference.json` 的 `samples: ["29597"]` 是 TableString 索引，不是值；实际为 `AllianceDescriptionController`。编辑时用字符串。
9. **后缀陷阱**：EXE 的 `AllianceDescriptionControllerName` / `AllianceDescriptionModuleName` / `StrategicAllianceDescriptionModuleName` 是反射/调试字段名；NDF 的 ControllerName 值不带 `Name`，也不要改成 `AllianceDescriptionModule`。
10. **别与牌组/阵营的 Alliance 混**：`TDeckRulesModifier.ModifiersForAlliance` 的 2 个空对象（#121506/#121507，key 0/1 = BLUFOR/REDFOR）在 `TShowRoomDeckRuleManager #121517` 链里，与 `#114255` 无引用关系。
11. **共享性不要类推**：`#114254`（LinkAlliance）被 2 宿主共享；本类是 1 对象/1 入边，不共享。但改 `#114245` 或 `#114243` 会影响整条链，先克隆。
12. **改本对象 ≠ 改文案**：NDF 无描述文本；换 ControllerName 最多是“换实现”，不是“换文案”。文案来源见 §9。

## 8. 实验规格（全部 `not_run`；交给统一测试通道）

| id | what | 预期 / 判读 |
|---|---|---|
| **AD-T1** 删模块 | 一次性副本中把 `#114245.Modules[0]`（`AllianceDescription→#114255`）删掉，其余不动；跑原版对照。分别进入经典 Wargame 多人/遭遇战和产生联盟描述 UI 的流程，观察加载、日志、联盟信息/描述区、开始/存档。 | 正常但描述区消失/为空 → 该模块是描述功能的可选 UI 装配；加载报错/联盟无法实例化/UI 崩溃 → 它是经典联盟层必需项。不要外推到战略联盟 #114263/#114274。 |
| **AD-T2** 换 controller | 克隆 `#114255`，仅改 ControllerName，三组：A→`TeamDescriptionController`；B→`LinkAllianceController`；C→`BogusAllianceDescriptionController`。各只让 `#114245.Modules[0]` 指 clone，启动经典遭遇战进入联盟界面。 | A/B 出现他功能行为或报错 → ControllerName 是实际分派键且只认特定实现；C 被忽略/日志报未知 controller/崩溃 → 可界定合法值域。 |
| **AD-T3** 槽名与跨模式 | A：把 `#114245.Modules` 的键 `AllianceDescription` 改成 `StrategicAllianceDescription`（值仍 #114255）或任意 `X`；B：把 #114255 clone 追加到战略 `#114263.Modules`（键 `AllianceDescription`）；C：把 #114274 clone 追加到经典 `#114245.Modules`（键 `StrategicAllianceDescription`）。分别启动经典 Wargame 与 Army General。 | 判断槽名是否参与分派（与 TModuleNamesManager 的 `AllianceDescriptionModuleName` 关系）、两类 Descriptor 能否跨模式互换，还是必须类/槽/宿主配套。观察日志、描述区与崩溃。 |
| **AD-T4** 运行期语义定位 | 在经典 Wargame 联机大厅/遭遇战与 Army General 战役里记录联盟名称/描述/旗帜/成员名单出现于哪些界面与时机；试 Lua `ChangeAllianceName`（EXE 0x19a3e24 附近有注册名）或运行时读 `TAlliancesManager` 的联盟字段，对照 UI 是否变化；再用只读内存/日志确认 `AllianceDescriptionController` 的实现是否被实例化。 | 若 ChangeAllianceName 只改 UI 而不涉及本 NDF 对象 → 联盟描述是运行期数据；若 `TAllianceDescriptionModule` 与某 UI 绑定，可定位显示的是名称、旗帜还是说明文字。 |
| **AD-T5** 字段边界 | 一次性副本对 `#114255`：A 把 ControllerName 改成空串/删该属性（若编辑器允许）；B 让宿主 `Modules` 含两个 `AllianceDescription` 键。观察加载/启动/联盟界面报错或回退。 | 确认 ControllerName 是否必填、重复槽/空键的容错；与 AD-T1（完全删槽）区分。预期未知，不用于生产改动。 |

## 9. 不确定项（open_questions）

1. **AllianceDescriptionController 到底做什么**：是联盟名/描述/旗帜/成员面板，还是大厅/载入/战局内/结算/战役中的某一个或哪几个 UI？无本地化 token、无文本字段、社区无资料；需 AD-T4。
2. **运行时数据类**：`TUnitAllianceDescriptionModuleData`（及战略版）有哪些字段？`TCommonGameplayUnitModuleIATo3D<>` 如何创建/绑定？当前仅从 RTTI 知道类名，没有 NDF 对象或反汇编证据。
3. **文本/名称/标志的数据源**：玩家在游戏内输入、`TAlliancesManager` 的运行时状态、场景/GD 的 `AllianceTokenName1..4` / `AllianceNum`，还是 UI 代码硬编码？本类无字段，EXE 无独立 `AllianceDescription` 字面量；未定位。
4. **“Alliance”的层级**：是 BLUFOR/REDFOR 两大阵营（牌组系统 `ModifiersForAlliance` 的 0/1），还是 `TAlliancesManager` 管理的会话层分组？`#114245` 名为 `WargameAllianceUnitDescriptor`、WorldIndex=3，与 `#114263` 同层；成员数/生命周期未知。
5. **两套 Descriptor/Data 类却共用一个 ControllerName**：为何经典与战略各有一个描述符类（#114255/#114274）和各自的数据类，却共用 `AllianceDescriptionController`？同一 controller 读不同数据类，还是同名不同实现？未测。
6. **槽名绑定**：槽键 `AllianceDescription` 与 EXE `TModuleNamesManager.AllianceDescriptionModuleName` 是否硬绑定？引擎按槽键、模块类还是 ControllerName 分派？换键/加未知槽/未知 controller 的容错（AD-T3）未知。
7. **跨宿主/跨模式添加**本类（或把 #114274 用到经典联盟）是否可行？原版只有各自 1 个样本，0 个交叉样本。
8. **删 #114255 / 清空 ControllerName / 重复槽**的后果未知（AD-T1/T5）；原版只有这一条链。
9. **TAlliancesManager / TCommonInGameAlliancesRelationsLogic 与本模块的调用关系**仅有 RTTI 邻接与命名证据，没有 NDF 引用链；未反汇编验证。
10. **ControllerName 值匹配**：EXE 只有反射字段名 `AllianceDescriptionControllerName`（0x15a4f28），没有独立字面量 `AllianceDescriptionController`；NDF 值不带 Name。是否运行期由字段名去后缀生成/匹配？其他 11 个 controller 同一约定，未用调试器证实。
11. **其他 NDF 文件**：本库只有一份 `everything.ndfbin`；world/menu 等其他 NDF 是否还有额外的 `TAllianceDescriptionModuleDescriptor` 或 controller 表？当前无法验证。

## 10. 证据与来源

- `data/ndf/everything.ndfbin`（SHA-256 同文首）：2026-12-22 `core/ndf.py` 只读全量复算（1 实例 #114255、class_id 287、prop 1608 唯一、1/1、索引 29597→`AllianceDescriptionController`、唯一入边 #114245.Modules[0] `AllianceDescription`、0 出边、闭包 1、T-34 闭包交集 0、#114243 闭包 37 对象/20 类）。
- `data/reports/schema_reference.json`（本类 objects=1，ControllerName used=1/total=1/fill=1.0/samples=['29597']；并核对战略版、LinkAlliance 条目）；`data/schema/unit_schema/class_schema_all.json`（objects=1/property_count=1/occurrences=1）；`archive/shelved/bigmek_data/schema/component_audit.json`（count=1, sample_ids=[114255], missing_count=0；zh_class 仅自动直译）。
- `docs/UNIT_SCHEMA.md` L580（本类 1 实例 / 1 属性 ControllerName）；L572、L579、L586（常量、LinkAlliance、战略版）；`docs/NDF_DATA_GRAMMAR.md` L229–248（Modules 的 MapList 键→值与直挂形态）；`docs/modules/DEEP_PLAN.md` §2 L27–51（档案标准）。
- `docs/modules/deep/TModularUnitDescriptor.md` L50、L95（#114245 `AllianceDescription`→#114255）、L65/L101（战略联盟→#114274）、L190（12 个 controller 命中）、L205–206（社区检索 0 命中）、L249（真实行为未测）；同名 `.json`（batch26 深档）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6685–6689、L6690、L9005–9007、L13874–13876、L6820 / L7311（见 §5 表）。
- `archive/shelved/docs/archive/handover/RE_FILEREAD_INVENTORY.md` L788（`TCommonGameplayUnitModuleIATo3D<TUnitAllianceDescriptionModuleData>::vfunc[7]` vtable 条目，存在性证据）。
- `data/orig/WarGame3.exe.orig` 只读字节串：0x15a30f8、0x15a4f10、0x15a4f28、0x15ac0a0、0x15ac0b4、0x15aca28、0x15a52d4、0x15aa794、0x15ca418、0x19a3e24、0x1992b98（见 §5）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md` 12 篇 grep `AllianceDescription`/`TAllianceDescription`/`ControllerName`/`ModularUnit` → **0 命中**（仅 `guides/decks.md` L16 的 “Alliance lists the countries offered by a side” 是牌组 UI 词，无关）；`archive/research/rd_mod-src` 的 `AllianceDescription`/`TAllianceDescription`/`ModularUnit` **0 命中**（仅 `development/docs/combat_map_creation.md` L91 `NumAlliance` 是地图字段，无关）；其余 `archive/research` 仓同关键词 0 命中。
- Web（2026-12-22）关键词：`"TAllianceDescriptionModuleDescriptor"`、`"AllianceDescriptionController" Wargame`、`Wargame Red Dragon "AllianceDescription" module`、`"TUnitAllianceDescriptionModuleData"`、`"AllianceDescriptionControllerName"` → 无相关公开资料（返回均为无关页面），未采信外部断言。
- 旧浅层：`docs/modules/00-overview.md`、`05-identity-logic.md` grep `AllianceDescription`/`Alliance` → 0 命中；`docs/modules/DEEP_COVERAGE.md` L264 仅列“联盟描述模块描述符 · other · 研究中”。
- 自检：`data/ndf/everything.ndfbin` 文件内 126,019 个对象的全属性递归引用扫描；`data/reports/schema_reference.json` 与 `class_schema_all.json` 计数一致；无任何 NDF 写入、无游戏启动。

## 11. 订正

- 任务线索里的“Description/名称/标志等，以 schema 为准”：**本类没有这些字段**；schema 与真实对象一致，只有 1 个 `ControllerName`（1/1）。类名中的 “Description” 不是数据载荷。
- 核对 batch26 `TModularUnitDescriptor` 深档：`#114245.Modules[0]{AllianceDescription}` → `TAllianceDescriptionModuleDescriptor #114255`、`#114263.Modules[0]{StrategicAllianceDescription}` → `TStrategicAllianceDescriptionModuleDescriptor #114274` 两条记录均正确。4 个 `TModularUnitDescriptor` 合计 15 条 `Modules` 边中确有 1 条 `AllianceDescription`，但它在经典联盟 `#114245` 下；`#114263` 只有 1 条 `StrategicAllianceDescription`（`#114274`），**不是本类**。
- `schema_reference.json` 的 `samples:["29597"]` 是字符串表索引不是字面值；实际值是 `AllianceDescriptionController`。`docs/UNIT_SCHEMA.md` L580 的行（1 实例 / 1 属性）与真实数据一致，无需改。
