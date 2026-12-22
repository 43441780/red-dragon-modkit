# TStrategicAllianceDescriptionModuleDescriptor — Army General 战略联盟层的“联盟描述”控制器模块

> **状态**：`needs_test` · **置信度**：`推测`（结构、计数、引用 = 确定；运行期语义 = 推测）
> **档案**：[TStrategicAllianceDescriptionModuleDescriptor.json](../../../data/modules/deep/TStrategicAllianceDescriptionModuleDescriptor.json) · 2026-12-22 · `deep-stratalliancedesc`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；另解析了 `data/orig/_ndfL_131544.orig` 里的 `pc\ndf\patchable\gameplay\world.ndfbin`，并对 `data/orig/WarGame3.exe.orig`（30,103,040 B）做了只读字节串扫描。**本轮不启动游戏，`tests` 全部 `not_run`。**

## 0. 一句话

**名字叫“联盟描述”，对象里却没有任何描述文字。** 这是 Army General（ModernWarfare）战略联盟宿主 `TModularUnitDescriptor #114263` 的 `Modules[0]{StrategicAllianceDescription}` 所直挂的唯一 controller-only 小模块：全类只声明 `ControllerName='AllianceDescriptionController'`，没有 Description、名称、旗帜、图片或本地化 token 字段。它与经典 Wargame 联盟层的 `TAllianceDescriptionModuleDescriptor #114255` 是**不同类、不同对象、不同宿主、不同槽名**，但共用同一个 controller 字符串，而且两者所在的 `WorldIndex=3` 在 `world.ndfbin` 里只有唯一一个世界 `#76`、其唯一 controller 就是 `#77 AllianceDescriptionController`。

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **1**：`#114274`（class_id 294，top=False） |
| 类计数排名 | 232 / 375（与另外 143 个单实例类并列） |
| 声明属性 | **1**：`ControllerName`（prop 1623，TableString） |
| 填充 | 1/1（100%）；未知 prop 0 |
| ControllerName | 索引 29597 → `AllianceDescriptionController` |
| 入边 | **1**：`#114263.Modules[0]{StrategicAllianceDescription}` → `#114274` |
| 出边 | 0 条 ObjectReference；闭包 = 自身（1 对象） |
| 共享 | **无**（1 对象、1 入边）；仅 ControllerName 字符串与经典 `#114255` 共用 |
| T-34-85M `#19914` 可达 | **0** |
| world 注册 | `WorldIndex=3` 的 `#76` 唯一 controller `#77` = `AllianceDescriptionController` |

## 1. 它做什么 / 它在哪

`TStrategicAllianceDescriptionModuleDescriptor` 位于 `TModuleDescriptor` 家族，是一个 **controller-only** 模块描述符。EXE 的 RTTI 给出同一套运行期命名族：`TStrategicAllianceDescriptionModuleDescriptor`、`TStrategicAllianceDescriptionModule`、`TCommonGameplayUnitModuleIATo3D<TUnitStrategicAllianceDescriptionModuleData>`，以及数据类 `TUnitStrategicAllianceDescriptionModuleData`（在 RTTI 表另一处单列；其上的 `TUnitAllianceDescriptionModuleData` 是经典版）。NDF 对象只是“描述符/配置壳”（只有 `ControllerName`），真正的功能在 EXE 的运行期模块里；这些运行期类都不在 375 个 NDF 类中。

全库只有 1 个实例 `#114274`，被唯一 `TModularUnitDescriptor #114263` 的 `Modules[0]` 以键 `StrategicAllianceDescription` 直挂：

```text
TModernWarfareUniteDescriptorConstantes #114259 (top-level, 0 NDF 入边)
└─ ModernWarfareStrategicAllianceDescriptor → TModularUnitDescriptor #114263  WargameStrategicAllianceUnitDescriptor  WorldIndex=3
     └─ Modules[0] {StrategicAllianceDescription → TStrategicAllianceDescriptionModuleDescriptor #114274}
          └─ ControllerName (TableString idx 29597) = "AllianceDescriptionController"
               └─ （无 ObjectReference 出边；闭包=自身）

经典对照（不是本类）：
TUniteDescriptorConstantes #114243 (top-level, 0 NDF 入边)
└─ AllianceUnitDescriptor → TModularUnitDescriptor #114245  WargameAllianceUnitDescriptor  WorldIndex=3
     └─ Modules[0] {AllianceDescription → TAllianceDescriptionModuleDescriptor #114255}
          └─ ControllerName (TableString idx 29597) = "AllianceDescriptionController"（同一个 STRG 条目）

world.ndfbin（另一文件，注册表而非 ObjectReference 边）：
WorldIndex=3 的 TGameWorldDescriptor #76
└─ Controllers[0] → TEugGameModuleInstanceWorldControllerDescriptor #77 {Name='AllianceDescriptionController', NeedIndexedModules=True}
TModuleNamesManager #2：StrategicAllianceDescriptionModuleName → 'StrategicAllianceDescription'（= 本宿主槽键）
TControllerNamesManager #0：AllianceDescriptionControllerName → 'AllianceDescriptionController'（没有 Strategic 专名）
```

- 宿主 `#114263` 的 `_ShortDatabaseName='WargameStrategicAllianceUnitDescriptor'`（idx 29613）、`WorldIndex=3`；深档 `TModularUnitDescriptor` 把它定位为 **Army General 的战略联盟层**。这一层级判读来自命名 + 常量字段 + 同表分布，是强推断。
- 经典对应 `#114255`（class 287，prop 1608）挂在经典 Wargame 联盟 `#114245.Modules[0]{AllianceDescription}`；`#114245` 的 `DescriptorId` 是 `00000000000000000000000034000000`，而本宿主 `#114263` 的 `DescriptorId` 是 `01234000000000000000000034000000`（首 u32 非 0）。两者是不同对象，只是共享 `ControllerName` 字符串与 `WorldIndex`。
- **直接旁证（本轮新读）**：`world.ndfbin` 的 `TControllerNamesManager #0` 只有 `AllianceDescriptionControllerName`（0x15a4f28 的 EXE 反射字段名），`TModuleNamesManager #2` 同时登记 `AllianceDescriptionModuleName`（→`AllianceDescription`）与 `StrategicAllianceDescriptionModuleName`（→`StrategicAllianceDescription`）；`WorldIndex=3` 的唯一 `TGameWorldDescriptor #76` 的 `Controllers` 恰为 `[#77]`，`#77.Name='AllianceDescriptionController'`、`NeedIndexedModules=True`。也就是说，**两套 alliance 模板共用世界 3 和同一个 controller，但模块槽名不同**。这解释了为什么两个 Descriptor 类可以只共用 controller 字符串。
- 由类名、槽名 `StrategicAllianceDescription`、controller 名、RTTI 的 `TStrategicAllianceDescriptionModule` / `TUnitStrategicAllianceDescriptionModuleData` 与同构的经典类，可以**推断**它负责 Army General 战略联盟层的“联盟描述/信息”功能；但本类没有文本字段，**具体展示联盟名称、旗帜还是说明正文、出现在哪个界面（战略地图/外交面板/载入/结算），数据与 EXE 字符串都没有直接证据**，未实测。

### 1.1 world.ndfbin 的注册表细节（只读）

来源：`data/orig/_ndfL_131544.orig` 内 `pc\ndf\patchable\gameplay\world.ndfbin`，4,728 B，SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`，5 类 / 137 对象 / 234 STRG。

| 对象 | 类 | 字段 / 值 |
|---|---|---|
| `#0` | `TControllerNamesManager`（top=True，126 字段） | 字段 #0 `AllianceDescriptionControllerName` → STRG 0 `'AllianceDescriptionController'`；全表没有任何含 `StrategicAlliance` 的 controller 名，没有 `StrategicAllianceDescriptionControllerName` |
| `#2` | `TModuleNamesManager`（top=True，109 字段） | 字段 #0 `AllianceDescriptionModuleName` → STRG 126 `'AllianceDescription'`；字段 #90 `StrategicAllianceDescriptionModuleName` → STRG 214 `'StrategicAllianceDescription'` |
| `#76` | `TGameWorldDescriptor`（top=True） | `WorldIndex=3`；`Controllers=[#77]`（长度 1）。全部 `TGameWorldDescriptor` 中 `WorldIndex=3` 只有它一个 |
| `#77` | `TEugGameModuleInstanceWorldControllerDescriptor`（top=False，2 属性） | `Name='AllianceDescriptionController'`；`NeedIndexedModules=True`（未写 `NeedUnitIds`） |

- `AllianceDescriptionController` 字面量在整个 `world.ndfbin` 中只有两处：`#0` 的字段名登记与 `#77.Name`；没有其他世界引用它。
- 其他世界（对照）：`WorldIndex=1` `#60` 2 个 controller；`WorldIndex=2` `#63` 12 个；`WorldIndex=4` `#131` 5 个（`TeamDescription`、`ModernWarfareStrategicTeamInviteMode`、`TeamStrategicAction`、`StrategicTeamCurrencyManager`、`LinkAlliance`）；`WorldIndex=5` `#97` 33 个；`WorldIndex=7` `#79` 6 个；`WorldIndex=8` `#86` 6 个；`WorldIndex=9` `#93` 3 个；`WorldIndex=6` `#78` 无 Controllers；`#3` 无 WorldIndex 字段（56 个 controller）。这些集合都不含 `AllianceDescriptionController`。
- `world.ndfbin` 与 `everything.ndfbin` **不是 NDF 引用关系**（没有 ObjectReference 边）；两者的对应是 `WorldIndex` + controller 名字字符串的运行时/加载期匹配（推断）。本类 `ControllerName` 与 `#77.Name` 字面量完全一致。

## 2. 唯一实例与接线

### 2.1 对象本身

| 项 | 值 |
|---|---|
| 对象 id / 类 / class_id | `#114274` / `TStrategicAllianceDescriptionModuleDescriptor` / **294** |
| top-level | **False**（不在 TOPO；嵌套在 #114263.Modules 里） |
| 声明属性（全部） | **1 个**：`ControllerName`（prop **1623**） |
| 物理值 | TableString（类型 0x07，4 B）：索引 **29597** → `AllianceDescriptionController` |
| 填充 | 1/1（100%）；未知 prop 0 |
| ObjectReference 出边 | 0 条；BFS 闭包 = `{#114274}`（1 对象） |
| 入边 | 1 条，仅来自 `#114263.Modules[0]` 的 map 键 `StrategicAllianceDescription`（字符串索引 29612） |
| OBJE 偏移 | `n.objects[114274].offset = 17,337,769`（`0x1088da9`）；prop_value_offset 17,337,781 |
| 类计数排名 | 232 / 375（与另外 143 个单实例类并列；单实例类共 144 个） |

**典型样本（全库唯一）**：`#114274` — class 294，`ControllerName='AllianceDescriptionController'`，被 `#114263.Modules[0]{StrategicAllianceDescription}` 引用；克隆它就得到同款模块（保持 top=False，`ControllerName` 保持 `AllianceDescriptionController`）。

### 2.2 宿主与上游

| 层级 | 对象 | 关键字段 |
|---|---|---|
| 顶层常量 | `TModernWarfareUniteDescriptorConstantes #114259` | 全库唯一实例（class_id 290），top-level，**0 条 NDF 入边**，6 个字段全填；`ModernWarfareStrategicAllianceDescriptor→#114263`；另 5 个：`UnitGhostDescriptor→#114236`、`BatimentGhostDescriptor→#114233`、`FakeTargetInGeoDBDescriptor→#114260`、`ModernWarfareVictoryPointDescriptor→#114261`、`ModernWarfareStrategicTeamDescriptor→#114262`（均 TUniteDescriptor/TModularUnitDescriptor） |
| 战略联盟宿主 | `TModularUnitDescriptor #114263` | top-level（class_id 278）；`_ShortDatabaseName='WargameStrategicAllianceUnitDescriptor'`（idx 29613）；`DescriptorId=01234000000000000000000034000000`（4×LE u32 `[4203265,0,0,52]`）；`WorldIndex=3`；`Modules` 长度 1 |
| 槽 | `Modules[0]` | 单键 map：`{'StrategicAllianceDescription'（idx 29612）→ ObjectReference(114274, 294)}` |
| 本模块 | `TStrategicAllianceDescriptionModuleDescriptor #114274` | `ControllerName='AllianceDescriptionController'`（idx 29597） |

- 宿主 `Modules` 的物理类型是 `T_LIST (17)`，每个元素是恰含 1 对的 `T_MAP (34)`（TableString → ObjectReference）；口语称 MapList。**本类的入边值是模块对象引用本身，不是 `TModuleSelector`**（全库 10,918 个 selector 没有 1 条指向本类）。
- `#114263` 的 4 个声明属性（按序列化顺序）：`DescriptorId`(1591)、`Modules`(1592)、`WorldIndex`(1593)、`_ShortDatabaseName`(1594)，4/4 填充；详见 [TModularUnitDescriptor.md](TModularUnitDescriptor.md)。
- `#114259` 的静态读点（batch40）：0xD7CB73 读单例 +0x30（`ModernWarfareStrategicAllianceDescriptor`）；`#114259` 的闭包 = **30 对象 / 21 类**。从 `#114263` 出发的闭包 = **2 对象 / 2 类**（#114263、#114274）。`#114259` 本身 0 条 NDF 入边、top-level，是常量单例（不要当孤儿删）。

## 3. 全部声明属性（1 个）

### 3.1 `ControllerName`（prop 1623，TableString，1/1）

- **含义**：模块控制器名（运行时实现的分派键）。它决定这个 `StrategicAllianceDescription` 槽由哪个运行时 controller 实现来实例化 `TStrategicAllianceDescriptionModule`；不是显示文本，也不是槽名（槽名是父级 `Modules` map 的键）。
- **全库值分布**：仅 1 个实例、1 个值，TableString 索引 **29597** → `AllianceDescriptionController`。
- **同串复用**：同一 STRG 条目 29597 还被经典联盟的独立对象 `TAllianceDescriptionModuleDescriptor #114255` 的 `ControllerName` 使用（全部对象 TableString 属性中共出现 2 次）；本类只出现 1 次。两个对象不是“共享对象”，只是共用字符串表条目。
- **不是对象引用**：`ControllerName` 是内联 4 B 索引，不产生引用边；对象没有子模块/出边。也不是 0x09+0xAAAAAAAA 的 IMPR import……**DEEP_ERRATA E-001/E-004 的 TRAN/IMPR 误读不适用于本类**（本字段是 TableString 0x07）。
- **没有别的字段**：schema_reference、class_schema_all、真实对象三者一致——本类 **没有** `Description`、`Name`、`Flag`、`FlagTexture`、`Icon`、`LocalisationToken`，也没有 `_ShortDatabaseName`、`DescriptorId`、`ClassNameForDebug`、`WorldIndex`。

**编辑注意**：

1. 编辑器显示/写入的应是字符串 `AllianceDescriptionController`，**不要写 `29597`**（`schema_reference.json` 的 `samples: ["29597"]` 是 TableString 的字符串表索引，不是值）。字符串索引是文件内表示，跨版本/重建会变。
2. **不要照抄 EXE 反射字段名**：`AllianceDescriptionControllerName`（0x15a4f28）、`AllianceDescriptionModuleName`（0x15ac0b4）、`StrategicAllianceDescriptionModuleName`（0x15aca28）都是名字管理器里的字段名；NDF 的值不带 `Name`，槽名也不带 `ModuleName`。也不要写类名或运行期类名。
3. 没有第二个原版值可换；改 `ControllerName` 前先克隆，并按 §8 的 SAD-T1/SAD-T2 验证。
4. 该字符串表条目与经典 `#114255` 共用：**只改本对象时改本字段的索引指向新串**；原地改 STRG 29597 的文本会同时影响两个对象。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（正好 1 条）

| 来源对象 | 来源类 | 字段 / 槽 | → 目标 |
|---|---|---|---:|
| `#114263` | `TModularUnitDescriptor` | `Modules[0]`，键 `StrategicAllianceDescription`（字符串 29612） | `#114274` |

- 2026-12-22 对全部 126,019 个对象的属性（含 List/Map/MapList 递归）扫描：**指向 #114274 的 ObjectReference 仅此 1 条**。0 条来自 `TModuleSelector.Default` / `TModuleSelectorFilter.Descriptor` 或其它类。
- 上游：`TModernWarfareUniteDescriptorConstantes #114259.ModernWarfareStrategicAllianceDescriptor → #114263`（#114259 唯一实例、top-level、0 条 NDF 入边）。再往上没有 NDF 边（引擎按常量单例读取；不要因为入边 0 就当 #114259 是垃圾）。
- 本类只有 1 个实例，没有别的入边。

### 4.2 出边 / 共享

- **出边 0 条**：唯一属性 `ControllerName` 是内联 TableString；无 ObjectReference、无子模块、无 selector。闭包只有 `#114274` 自己。
- **对象不共享**：`#114274` 只有 1 个宿主（`#114263`）、1 条入边。与 `TLinkAllianceModuleDescriptor #114254`（被 #114244 与 #114262 两宿主共享）不同。改 `#114274` 只影响战略联盟模板；仍建议先 clone 保留原版。
- **字符串表使用**：`#29612` `'StrategicAllianceDescription'` 全库只出现 1 次（#114263.Modules 键）；`#29613` `'WargameStrategicAllianceUnitDescriptor'` 只出现 1 次（#114263._ShortDatabaseName）；`#29597` `'AllianceDescriptionController'` 出现 2 次（#114255、#114274）；`#29583` `'AllianceDescription'` 出现 1 次（#114245.Modules 键）。
- **world 注册表**（§1.1）：`TModuleNamesManager` 的 `StrategicAllianceDescriptionModuleName` 值 = `'StrategicAllianceDescription'`（与槽键同字面量）；`TControllerNamesManager` 只登记 `AllianceDescriptionControllerName`。改这个对象本身不会改 world 的两张表（那是另一文件、另一层）。

### 4.3 T-34 可达性

**不可达（0 条路径）**。T-34-85M `#19914` 的 BFS 闭包 = **295 对象 / 107 类**；本类闭包（1 对象）与宿主 `#114263` 闭包（2 对象）均与其交集 **0**。T-34 的 Modules 没有 `StrategicAllianceDescription` 槽，也没有 `TModularUnitDescriptor` 祖先；没有任何从 `TUniteAuSolDescriptor` / `TUniteDescriptor` 普通单位指向本对象的边。

附注（订正 batch40 的一句话）：`#114259` 整棵 30 对象闭包与 T-34 闭包**实际有 2 个公共对象** `#59026` / `#59027`（共享的 visibility-rule 描述符），路径分别是 T-34 `Modules[17]→#20875→Default #34426→VisibilityRollRule #47333→#59026/#59027`、`#114259→FakeTargetInGeoDB #114260→Modules[4]→#113841→VisibilityRollRule #113842→#59026/#59027`。两条路径都不经过 `#114259/#114263/#114274`；三个对象均不在 T-34 闭包里。

### 4.4 家族对照（别混）

| 类（class_id） | 实例 | 宿主 / 槽 | ControllerName | 共享 |
|---|---:|---|---|---|
| `TStrategicAllianceDescriptionModuleDescriptor`（294） | #114274 | #114263.Modules[0] `StrategicAllianceDescription` | `AllianceDescriptionController` | 无，1 入边 |
| `TAllianceDescriptionModuleDescriptor`（287） | #114255 | #114245.Modules[0] `AllianceDescription` | `AllianceDescriptionController`（**同串**） | 无，1 入边 |
| `TLinkAllianceModuleDescriptor`（286） | #114254 | #114244.Modules[7] `LinkAlliance`；#114262.Modules[4] | `LinkAllianceController` | **2 宿主共享** |
| `TWargameTacticalBattleTeamDescriptionModuleDescriptor`（285） | #114253 | #114244.Modules[6] `TeamDescription` | `TeamDescriptionController` | 1 入边 |
| `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor`（292） | #114272 | #114262.Modules[2] `TeamDescription` | `TeamDescriptionController` | 1 入边 |

同宿主 `#114263` 的 `Modules` 只有本类 1 个模块；同源常量 `#114259` 的其余字段见 §2.2。EXE RTTI 中还有而 NDF 375 类里没有的名字：`TModuleDescriptor`、`TModuleInstance`、`TStrategicAllianceDescriptionModule`、`TUnitStrategicAllianceDescriptionModuleData`、`TCommonGameplayUnitModuleIATo3D<TUnitStrategicAllianceDescriptionModuleData>`、`TUnitAllianceDescriptionModuleData`、`TAllianceDescriptionModule` 等；不要照这些名字新建 NDF 类或当 ControllerName。

## 5. EXE / RTTI 静态证据（只读，未执行）

`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）ASCII 串扫描：

- `0x15ca418` `TStrategicAllianceDescriptionModuleDescriptor`；`0x1af9404` RTTI 修饰名 `.?AVTStrategicAllianceDescriptionModuleDescriptor@IA@Eugen@@`
- `0x15a4f28` `AllianceDescriptionControllerName`（`TControllerNamesManager` 列表；**全 EXE 没有** `StrategicAllianceDescriptionControllerName` 或独立的 `StrategicAllianceDescriptionController` 字面量）
- `0x15ac0b4` `AllianceDescriptionModuleName`；`0x15aca28` `StrategicAllianceDescriptionModuleName`（`TModuleNamesManager` 列表）
- `0x15c6c5d` `ModernWarfareStrategicAllianceDescriptor`（`TModernWarfareUniteDescriptorConstantes` 字段名，不是本类字段）
- 全 EXE 中 `AllianceDescription` 共 13 处、`StrategicAlliance` 共 7 处，均为类名/字段名/RTTI 名，没有本类的本地化 token、显示文本、图片资源名或数值字段名。

RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：

| 行 | 类型名 |
|---:|---|
| L9005 | `TStrategicAllianceDescriptionModuleDescriptor` |
| L9006 | `TStrategicAllianceDescriptionModule` |
| L9007 | `TCommonGameplayUnitModuleIATo3D<TUnitStrategicAllianceDescriptionModuleData>` |
| L13874 | `TUnitAllianceDescriptionModuleData`（经典版） |
| L13875 | `TUnitStrategicAllianceDescriptionModuleData` |
| L13876 | `TUnitAllianceModuleData`（LinkAlliance 用） |
| L6685–6690 | 经典族：`TAllianceDescriptionModuleDescriptor` / `TModuleDescriptor` / `TAllianceDescriptionModule` / `TModuleInstance` / `TCommonGameplayUnitModuleIATo3D<TUnitAllianceDescriptionModuleData>` / `TSingleton<TAlliancesManager>` |
| L6820 / L7311 | `TControllerNamesManager` / `TModuleNamesManager` |

- 上述 `TModuleDescriptor`、`TModuleInstance`、`TStrategicAllianceDescriptionModule`、`TUnitStrategicAllianceDescriptionModuleData`、`TCommonGameplayUnitModuleIATo3D<...>`、`TUnitAllianceDescriptionModuleData` **都不在 375 个 NDF 类里**（`n.classes` 查无）：它们只是 EXE RTTI 类，所以 NDF 可序列化的数据只有 `ControllerName`。
- 本类 `TUnitStrategicAllianceDescriptionModuleData` 只有 RTTI 名，没有 NDF 对象；未反汇编其字段/读取点。`TStrategicAllianceDescriptionModule` 的 vtable/函数体未定位。
- batch40 的静态结论（未重新反汇编，仅引用）：`TModernWarfareUniteDescriptorConstantes` 的读点 0xD7CB73（函数 0xD7C830）经单例 +0x30 取到 `#114263`，随后调用 0xAFCED0（通用“由描述符创建实体”helper）；说明 `#114259.ModernWarfareStrategicAllianceDescriptor` 会在 Army General 的模板实例化逻辑里被取用。

**没有找到的直接证据**：本类的描述文本、本地化 token、Name/Flag/Texture 字段名；也没有 `AllianceDescriptionController` 的 C++ 实现体/读取点。`TAlliancesManager`、`TCommonInGameAlliancesRelationsLogic` 仅是 RTTI 邻接与命名证据，没有 NDF 引用链把它们和 `#114274` 连起来。

## 6. 怎么用 / 怎么改

1. **定位**：`TModernWarfareUniteDescriptorConstantes #114259` → `ModernWarfareStrategicAllianceDescriptor` → `TModularUnitDescriptor #114263` → `Modules[0]{StrategicAllianceDescription}` → `#114274`。T-34 等普通单位页到不了；它的对象页只有 `ControllerName` 一个字段，没有子模块。
2. **认清职责**：不要在这里找“战略联盟描述文本/名称/标志”。本类没有这些字段；要改文案/旗帜，应去运行时数据/UI/本地化方向找（当前未定位，见 §9）。改本对象不会改文本。
3. **唯一可编辑字段**：`ControllerName`，唯一原版值 `AllianceDescriptionController`（字符串表索引 29597）。编辑器写字符串名，不要写 29597，不要写带 `Name` 后缀的反射字段名，不要写模块名 `StrategicAllianceDescriptionModuleName` 或类名。
4. **接线**：`Modules` 项保持单键 map：`{TableString 'StrategicAllianceDescription' → ObjectReference #114274}`，物理是 `T_LIST` of 单键 `T_MAP`。这是**直挂**（不是 `TModuleSelector`，没有 Selection/Default）。键的字符串索引是 29612；`world.ndfbin` 的 `TModuleNamesManager` 也登记了同字面量模块名。不要随意改键（除非做 SAD-T3）。
5. **克隆 / 改写**：先克隆 `#114274`（无子链，只需这一个对象），把 `#114263.Modules[0]` 指向克隆，原对象留作对照。它不共享对象，但 `ControllerName` 字符串与经典 `#114255` 共用（写回注意见 §3.1）。
6. **加给别的宿主**：克隆 `#114274` 后，在目标 `TModularUnitDescriptor.Modules` 追加 `{'StrategicAllianceDescription'→clone}`。只有 WorldIndex=3 的宿主落在 world #76（唯一 controller 是 AllianceDescriptionController）；`WorldIndex=4` 的战略 Team `#114262` 所在世界 `#131` 的 controller 表没有它，加进去很可能被忽略或报错。跨宿主/跨模式没有原版样本，先按 SAD-T4 测。
7. **克隆整个战略联盟宿主**：若克隆 `#114263`，要带 4 个宿主属性（新的 16 B `DescriptorId`、唯一 `_ShortDatabaseName`、`Modules`、`WorldIndex=3`），模块对象保持嵌套（top=False）；再把 `#114259.ModernWarfareStrategicAllianceDescriptor` 改指新宿主。本类没有 `_ShortDatabaseName`/`DescriptorId`/`WorldIndex`，不要补；它不在 TOPO。
8. **核对**：`class_id=294`；`ControllerName` 解析为 `AllianceDescriptionController`；`#114263.Modules` 的 `StrategicAllianceDescription` 指向它；`#114259.ModernWarfareStrategicAllianceDescriptor` 仍指向 `#114263`；不要把本对象挂到 `TUniteAuSolDescriptor` 等普通单位。

## 7. 坑（速查）

1. **名不副实**：类名有 `Description`，但全部声明属性只有 `ControllerName`；无 `Description`/`Name`/`Flag`/`Texture`/`Icon`/本地化 token。想改战略联盟描述文字，这里无可改字段。
2. **两个“联盟描述”别混**：本类 `#114274`（class 294，prop 1623）挂 `#114263.Modules[0]` 的 `StrategicAllianceDescription` 槽；经典 `#114255`（class 287，prop 1608）挂 `#114245.Modules[0]` 的 `AllianceDescription` 槽。两者只有 `ControllerName` 字符串相同（29597）。
3. **别混 `TLinkAllianceModuleDescriptor #114254`**：class 286，`LinkAllianceController`；被经典团队 `#114244` 与战略团队 `#114262` 共享 2 条入边。本类只被 `#114263` 独享 1 条入边。
4. **别混 TeamDescription**：`#114253` 与 `#114272` 都是 `TeamDescriptionController`，挂在 team 宿主（#114244/#114262），与本类不同层；同宿主 `#114262` 的其它战略模块（#114270/#114271/#114273 等）也不要混。
5. **不是普通单位模块**：T-34-85M `#19914` 的闭包（295 对象 / 107 类）不含 `#114274/#114263/#114259`；`TUniteAuSolDescriptor`/`TUniteDescriptor` 都不引用它。不要把它挂进可部署单位的 `Modules`。
6. **非 top-level**：`#114274` 不在 TOPO（top=False），是 `#114263` 的嵌套模块对象。克隆/导出不要把它改成 top-level；不要补 `_ShortDatabaseName`/`DescriptorId`/`WorldIndex`/`ClassNameForDebug`（那些在宿主 `#114263` 上）。
7. **0 条出边、无子模块、无 selector**：闭包=自身；全库 10,918 个 `TModuleSelector` 没有一个指向本类。不要按 selector 的 `Selection`/`Default` 结构克隆。
8. **索引陷阱**：`schema_reference.json` 的 `samples: ["29597"]` 是 TableString 索引，不是值；实际为 `AllianceDescriptionController`。编辑时用字符串。
9. **后缀陷阱**：EXE 的 `AllianceDescriptionControllerName` / `AllianceDescriptionModuleName` / `StrategicAllianceDescriptionModuleName` 是反射/调试字段名；NDF 的 ControllerName 值不带 `Name`，槽名不带 `ModuleName`，也不要改成 `TStrategicAllianceDescriptionModule`。
10. **共享 controller**：经典/战略联盟共用 `AllianceDescriptionController`，且 `world.ndfbin` 的 `WorldIndex=3` 世界 `#76` 只有唯一 controller `#77`；`TControllerNamesManager` 没有 `StrategicAllianceDescriptionController` 专名。不要臆造新 controller 名。
11. **字符串级共享的写回陷阱**：两个对象各有独立 `ControllerName` 属性（各自的索引 29597）；改一个属性的索引只影响一个对象，原地改 STRG 29597 的文本会同时影响 `#114255/#114274`。
12. **world 的 controller 表是另一文件**（`world.ndfbin`）的注册，不是 NDF 引用边；不要试图通过改 `everything.ndfbin` 来改它。想新增 controller 还要动 `TControllerNamesManager` 与 `TGameWorldDescriptor`（另行测试）。
13. **别与牌组/阵营的 Alliance 混**：`TDeckRulesModifier.ModifiersForAlliance` 的 2 个空对象（#121506/#121507，key 0/1 = BLUFOR/REDFOR）在 `TShowRoomDeckRuleManager #121517` 链里，与本类无引用关系。
14. **改本对象 ≠ 改文案**：NDF 无描述文本；换 ControllerName 最多是“换实现”，不是“换文案”。文案/数据来源见 §9。
15. **E-001/E-004 不适用**：`ControllerName` 是 TableString(0x07)，不是 0x09+0xAAAAAAAA import，也不是 ObjectReference；不要把 samples 的索引当 import slot。

## 8. 实验规格（全部 `not_run`；交给统一测试通道）

| id | what | 预期 / 判读 |
|---|---|---|
| **SAD-T1** 删槽 / 必需性 | 一次性副本删 `#114263.Modules[0]`（`StrategicAllianceDescription→#114274`），其余 3 属性不动；原版对照。启动 Army General 任一战役，记录加载、选战役、开局、回合结算、战略地图界面、存档/读档。 | 正常但某联盟信息/描述区消失 → 可选 UI 装配；加载报错/无法开局/崩溃 → 战略联盟层必需项。不要外推到经典 `#114255` 或其它模块。 |
| **SAD-T2** 换 controller | 克隆 `#114274`，仅改 ControllerName，三组：A→`TeamDescriptionController`（29595）；B→`LinkAllianceController`（29596）；C→`BogusAllianceDescriptionController`（新串）。各只让 `#114263.Modules[0]` 指 clone，启动 Army General；另试删/置空 ControllerName。 | A/B 出现他功能或报错 → ControllerName 是实际分派键且按名查实现；C 被忽略/报未知 controller/崩溃 → 界定合法值域；空值验证是否必填。注意 world #76 只登记一个 controller，换名可能直接不被创建。 |
| **SAD-T3** 槽名与模块名 | 一次性副本 A：只把 `#114263.Modules[0]` 的键 `StrategicAllianceDescription` 改成 `X`（值仍 #114274）；B：改成 `AllianceDescription` 或 `StrategicAllianceDescriptionModuleName`；C：克隆并追加第二个同键槽。分别启动 Army General。 | A 被忽略 → 槽名参与分派/需匹配 `TModuleNamesManager` 的 `StrategicAllianceDescriptionModuleName`；A 正常 → 槽名仅为组织标签。C 测重复槽容错。 |
| **SAD-T4** 跨宿主 / 跨模式 | A：克隆 `#114274` 追加到经典联盟 `#114245.Modules`（键 `AllianceDescription` 或 `StrategicAllianceDescription`）；B：把 `#114255` clone 追加到 `#114263.Modules`；C：把 `#114274` clone 追加到 `WorldIndex=4` 的战略 Team `#114262.Modules`（世界 #131 无该 controller）；D：把 `#114263.Modules[0]` 指向 `#114255`（同 controller、不同类）。分别在经典 Wargame 与 Army General 中观察。 | 预期 world 的 controller 表按 WorldIndex 过滤，C 大概不会实例化或被忽略（也可能报错）；A/B/D 检验是否只要 ControllerName 相同就可互换、还是 Descriptor 类也参与分派。 |
| **SAD-T5** 运行期语义定位 | 在 Army General 战役里记录出现联盟名称/描述/旗帜/成员/分数的界面与时机；用只读调试器/日志在 `TStrategicAllianceDescriptionModule` 构造或 `TUnitStrategicAllianceDescriptionModuleData` 初始化处设断点，读该数据对象字段、调用栈与随后访问的 UI/资源；与经典 Wargame 联盟层 `#114255` 对照。 | 有 UI/数据字段 → 定位“描述”具体是名称、说明还是标志；若模块实例化但无可观察效果 → 可能占位/历史遗留；若从未实例化 → 类/world 注册存在但当前模式未用。 |
| **SAD-T6** 克隆替换与字符串共享 | A：克隆 `#114274`（同 class/同 ControllerName，top=False），把 `#114263.Modules[0]` 从原对象改指 clone；启动 Army General，核对行为一致、clone 被使用、原对象不再被引用。B：只把 `#114274.ControllerName` 的索引指向一个新字符串（保留 29597 给 #114255），确认 #114255 不受影响。C：暂改 STRG 29597 的文本（一次性副本），观察两个模块是否同时变化。 | 验证模块完全由 `#114263` 的引用驱动、可按对象克隆；并验证字符串索引共享的危害（属性级改 vs 字符串表级改）。若 clone 无效，说明还有按对象 id 的隐藏注册。 |
| **SAD-T7** world 注册表白名单 | 一次性副本修改 `world.ndfbin`：A：把 `TGameWorldDescriptor #76.Controllers[0]`（`#77.Name`）从 `AllianceDescriptionController` 改为 `BogusController`；B：在 `#76.Controllers` 追加第二个 controller（如 `TeamDescriptionController`）。启动 Army General 并对照原版，观察 `#114274` 的模块是否还创建/是否落日志。 | 验证 world #76 的 controller 表是白名单、按 ControllerName 匹配（而不是按槽名或类名）；若 A 导致本模块不创建 → 支持推断；若 B 无影响 → controller 表可能只是声明。 |

## 9. 不确定项（open_questions）

1. **TStrategicAllianceDescriptionModule 运行时究竟做什么**：是 Army General 战略地图上的联盟/阵营名称、说明文字、旗帜、成员/分数面板，还是纯逻辑（例如把 alliance 关系同步给 AI/存档）？NDF 没有文本字段，EXE 也没有直接的 UI 文案；需 SAD-T5。
2. **运行时数据类**：`TUnitStrategicAllianceDescriptionModuleData`（及经典 `TUnitAllianceDescriptionModuleData`）有哪些字段？`TCommonGameplayUnitModuleIATo3D<>` 怎样创建/绑定？当前仅从 RTTI 知道类名（0x1FA6020 / 0x1FA5FE4），没有 NDF 对象或反汇编证据。
3. **为什么两套 Descriptor/Module/ModuleData 却共用同一个 ControllerName 和同一个 WorldIndex=3/world #76 controller #77**？是同一实现处理两套数据类，还是按 Descriptor 类分派？未测（SAD-T4）。
4. **“StrategicAlliance” 指哪个游戏实体**：Army General（战役/Theater）里的双方联盟、BLUFOR/REDFOR 式阵营，还是战略地图的国与国同盟？它与 `TAlliancesManager`、`TCommonInGameAlliancesRelationsLogic` 的调用关系没有直接静态证据。
5. **槽名绑定**：槽键 `StrategicAllianceDescription` 是否就是 `TModuleNamesManager` 里 `StrategicAllianceDescriptionModuleName` 所指的模块名？引擎按槽名、模块类还是 ControllerName 分派？world 的 controllers 列表按 ControllerName 组织，但未直接证明。
6. **跨类/跨槽互换**：同 ControllerName 的 `#114255` 与 `#114274` 能否互相替换？把 `#114274` 挂到 `#114245` 的 `AllianceDescription` 槽，或把 `#114255` 挂到 `#114263` 的 `StrategicAllianceDescription` 槽，是否能工作？原版没有交叉样本。
7. **删 `#114263.Modules[0]`、清空 ControllerName、换未知 controller 或重复槽**会报错、被忽略还是崩溃？world #76 的 controller 白名单是否会先过滤掉？未知（SAD-T1/T2/T3/T7）。
8. **`#114259` 的静态读点 0xD7CB73** 是否真的会为每场 Army General 战役实例化 `#114263`，进而创建 `#114274`？哪些战役/模式实际走到这里？只引用了 batch40 的静态证据，未动态确认。
9. **本类是不是被保留的旧“战略”实验代码**？它出现在当前模板链与 world 注册表中（不是死数据），但运行期是否产生可见效果未知。
10. **命名配对规则**：`TControllerNamesManager` 有 `AllianceDescriptionControllerName`，`TModuleNamesManager` 同时有 `AllianceDescriptionModuleName` 与 `StrategicAllianceDescriptionModuleName`——是否所有模块名都注册而 controller 名可复用？未在引擎代码中证实。
11. **其他 NDF 文件**：本轮只覆盖当前 VFS（12,093 个 ndfbin）、131544 包（2,664 个 ndfbin）与 11 个历史层的 everything；其他语言/平台/DLC/mod 或未来补丁是否还有同类对象或 world 定义，未检查。
12. **显示文本**：us 本地化（11,992 条）里没有与“战略联盟描述”直接对应的文本；真正的显示文字是否在别的 `.dic` 或 UI 资源，未见。

## 10. 证据与来源

- `data/ndf/everything.ndfbin`（SHA-256 同文首）：2026-12-22 `core/ndf.py` 只读全量复算（1 实例 `#114274`、class_id 294、prop 1623 唯一、1/1、索引 29597→`AllianceDescriptionController`、唯一入边 `#114263.Modules[0]` `StrategicAllianceDescription`、0 出边、闭包 1、T-34 闭包交集 0；宿主 `#114263` 4 属性全填，闭包 2；`#114259` 闭包 30 对象/21 类）。
- `data/reports/schema_reference.json`（本类 objects=1，ControllerName used=1/total=1/fill=1.0/samples=['29597']；并核对经典版与 `TLinkAllianceModuleDescriptor` 条目）；`data/schema/unit_schema/class_schema_all.json`（objects=1/property_count=1/occurrences=1）；`archive/shelved/bigmek_data/schema/component_audit.json`（count=1, sample_ids=[114274], prop_count=1, missing_count=0；zh_class 仅自动直译）。
- `docs/UNIT_SCHEMA.md` L586（本类 1 实例 / 1 属性 ControllerName）；L572、L584（常量/TeamDescription 邻行）；`docs/NDF_DATA_GRAMMAR.md` L229–248（Modules 的 MapList 键→值与直挂形态）；`docs/modules/DEEP_PLAN.md` §2 L27–51（档案标准）。
- `data/orig/_ndfL_131544.orig` → `pc\ndf\patchable\gameplay\world.ndfbin`（4,728 B；SHA-256 `22ff64…ebec7e`；5 类/137 对象/234 STRG）：`TControllerNamesManager #0`、`TModuleNamesManager #2`、`TGameWorldDescriptor #76`、`TEugGameModuleInstanceWorldControllerDescriptor #77`，见 §1.1。
- `docs/modules/deep/TModularUnitDescriptor.json/.md`（batch26）：`#114263`（WargameStrategicAllianceUnitDescriptor，WorldIndex=3）1 槽 `StrategicAllianceDescription→#114274`；4 个模块化单位。`TAllianceDescriptionModuleDescriptor.json/.md`（batch32）：同 controller 的经典对应类 `#114255`。
- `docs/modules/deep/TModernWarfareUniteDescriptorConstantes.json/.md`（batch40）：`#114259` 六字段、`ModernWarfareStrategicAllianceDescriptor→#114263`、读点 0xD7CB73。`TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.json`（batch39）与 `TModernWarfareStrategicTeamInviteModeModuleDescriptor.json`（world.ndfbin 注册表法）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L9005–9007、L13874–13876、L6685–6690、L6820 / L7311（见 §5 表）。
- `data/orig/WarGame3.exe.orig` 只读字节串：0x15ca418 / 0x1af9404、0x15a4f28、0x15ac0b4、0x15aca28、0x15c6c5d（见 §5）。
- 社区：`archive/research`（WGRD-Mod-Toolkit-src/Mod-SDK-Public、rd_mod-src、WGRD-Mod-Manager-src、WRG-Patcher-src）全文搜 `AllianceDescription` / `StrategicAlliance` → **0 命中**；`archive/shelved` 只有 `re_rtti.txt` 与 `RE_FILEREAD_INVENTORY.md` L788（经典 `TUnitAllianceDescriptionModuleData` 的 vtable 条目，无战略版）。Web（2026-12-22）关键词 `"TStrategicAllianceDescriptionModuleDescriptor"`、`"StrategicAllianceDescriptionModuleName"`、`"AllianceDescriptionController" Wargame Red Dragon`、`"StrategicAllianceDescription" Wargame` → 无相关公开资料，未采信任何外部断言。
- 旧浅层：`docs/modules/00-overview.md`、`05-identity-logic.md` grep `AllianceDescription`/`StrategicAlliance` → 0 命中；`docs/modules/DEEP_COVERAGE.md` L357 仅列“战略联盟描述模块描述符 · other · 研究中（batch43）”。
- 自检：`data/ndf/everything.ndfbin` 126,019 个对象全属性递归引用扫描；11 个历史 `_ndfL_*.orig` 的 everything、131544 包 2,664 个 ndfbin、VFS 12,093 个 ndfbin 全扫类名（0 失败，仅 everything 1 个实例）；无任何 NDF 写入、无游戏启动。

## 11. 订正

- **batch40 的“T-34 闭包 ∩ #114259 闭包 = 0”不准确**：重算结果为 `{#59026, #59027}`（2 个共享 visibility-rule 描述符），路径见 §4.3。这不影响“`#114259/#114263/#114274` 均不在 T-34 闭包里”的结论，只是不应写成整棵闭包交集 0。
- **补该档的 world 证据**：batch32 的 `TAllianceDescriptionModuleDescriptor` 深档 open_questions 提到 world/menu 等其他 NDF 未查。本轮解析了 `world.ndfbin`：`WorldIndex=3` 世界 `#76` 的唯一 controller 是 `#77 AllianceDescriptionController`，`TControllerNamesManager` 只有 `AllianceDescriptionControllerName`，`TModuleNamesManager` 有 `AllianceDescriptionModuleName` 与 `StrategicAllianceDescriptionModuleName`；补强“经典/战略联盟共用 controller”的判断。不改动该档的计数结论。
- 任务线索里的“Description/名称/标志等，以 schema 为准”：**本类没有这些字段**；schema 与真实对象一致，只有 1 个 `ControllerName`（1/1）。类名中的 "Description" 不是数据载荷。
- 核对 batch26/32/40：`#114263.Modules[0]{StrategicAllianceDescription}`→`#114274`、`#114259`→`#114263`、1 实例 / 1 属性 / 1 入边 / controller 字符串复用 2 次，均与重算一致。
- `schema_reference.json` 的 `samples:["29597"]` 是字符串表索引不是字面值；实际值是 `AllianceDescriptionController`。

## 12. 复现

```python
import sys; sys.path.insert(0, 'core')
import ndf, edat
n = ndf.load('data/ndf/everything.ndfbin')
ci = n.classes.index('TStrategicAllianceDescriptionModuleDescriptor')   # 294
o = [x for x in n.objects if x.class_id == ci][0]                       # id 114274
[(n.properties[pid].name, v.type, v.text()) for pid, v in o.props]     # ControllerName TableString 29597
o.top                                                                   # False
# 递归扫所有 T_OBJECTREF（含 List/Map/MapList）→ 唯一入边 #114263.Modules[0].val
# 从 #114263/#114259/#19914 分别 BFS → 2 / 30 / 295 对象
c = edat.EdatContainer('data/orig/_ndfL_131544.orig')
w = ndf.Ndf(c.read([f for f in c.files if f.path.lower().endswith('world.ndfbin')][0]), 'world')
w.objects[76].props   # WorldIndex=3, Controllers=[77]
w.objects[77].props   # Name='AllianceDescriptionController', NeedIndexedModules=True
```
