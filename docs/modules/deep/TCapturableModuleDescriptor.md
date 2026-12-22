# TCapturableModuleDescriptor · 可占领模块描述符（Capturable 槽：补给单位/FOB 的占领半径；另有 VictoryPoint 专用件）（深度档案）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-capturable` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用为只读全量重算；占领语义有社区 + EXE 旁证，精确规则未实机）
>
> 机器可读版：[TCapturableModuleDescriptor.json](../../../data/modules/deep/TCapturableModuleDescriptor.json)
>
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + 旧浅层 `06-misc.md` + 已有 deep 档 + WGRD Mod Toolkit / rd_mod 文档 + `WarGame3.exe`（30,103,040 B，SHA-256 `FE70E785…2ECDE`）只读字符串/xref 扫描 + 社区指南。**本次没有启动游戏、没有改 NDF；tests 全部 not_run。**

## 0. 一句话

**全库只有 2 个实例的“可被占领”标记描述符。** `#34816`（`CapturableController`，`_ShortDatabaseName=CapturableModule`，`RadiusCapture=52000≈700 m`）经唯一 selector `#21279` 覆盖 **92 个补给单位＝全部 92 个带 `Supply` 槽的单位**（69 个 `TUniteAuSolDescriptor` + 23 个 FOB）；`#114269`（`VictoryCapturableController`，没有半径字段）只被 `TUniteDescriptor` 的 **VictoryPoint #114261** 直挂。社区指南说补给车/FOB 是仅有的可被敌军俘获的单位，EXE 的 6 条 AlertMsg 紧邻 `RadiusCapture`——数据 + 文档 + EXE 三条线索都指向“敌方靠近就俘获无护航补给”，但精确规则未实机。

## 1. 对象图：它在哪

```text
Unit_AMX_PRVR_NL #18685  (TUniteAuSolDescriptor；Factory 3；UnitMovingType 8；25 槽；0 基第 15 条)
 └ Modules["Capturable"] → TModuleSelector #21279        ControllerName = CapturableController
      ├ Selection = [TModuleSelectorFilter #34410]
      │    Condition → #47305 TModuleSelectorCondition_OR { A:#47302, B:#47303 }
      │       #47302 ParamEquals_Integer { ParamId=11, ParamValue=1 }
      │       #47303 ParamEquals_Integer { ParamId=11, ParamValue=2 }
      │    （#34410 无 Descriptor；全库 3,741 个 selector 共用）
      └ Default → TCapturableModuleDescriptor #34816
           _ShortDatabaseName = CapturableModule
           ControllerName     = CapturableController
           RadiusCapture      = 52000.0   (Float32；×7/520 ≈ 700 m)

Building_FOB_ANZ #20835  (TUniteDescriptor；Factory 3；无 UnitMovingType；23 槽；0 基第 8 条)
 └ Modules["Capturable"] → TModuleSelector #21279 → Default #34816（同一对象）

TUniteDescriptor "VictoryPoint" #114261   (WorldIndex 9；top-level；_ShortDatabaseName = WargameVictoryPointUnitDescriptor)
 ├ Modules["Flags"]             → TFlagsModuleDescriptor #114267      ControllerName=VictoryFlagsController; InitialFlagSet=[102]
 ├ Modules["VictoryPosition"]   → TPositionModuleDescriptor #114268   ControllerName=VictoryPositionController（仅此字段）
 └ Modules["VictoryCapturable"] → TCapturableModuleDescriptor #114269  ControllerName=VictoryCapturableController（仅此字段，直挂无 selector）
```

- 本类**只声明 3 个属性**（prop id 671 `_ShortDatabaseName`、672 `ControllerName`、673 `RadiusCapture`）；2 个实例，0 个 ObjectReference 出边。
- 两个实例都**没有 `ClassNameForDebug`**，`#114269` 也没有 `_ShortDatabaseName`——不能按 debug 名找，要按对象 id 或 `class-objs TCapturableModuleDescriptor`。
- 92 条 `Modules['Capturable']` 的值**全部**是 `TModuleSelector #21279`，没有单位直接指向 `#34816`；`#21279` 的唯一入边来源就是这 92 个单位。
- `#114269` 只有 1 条入边：`#114261.Modules[2]['VictoryCapturable']`，**没有 selector**。
- `Unit_T34_85M #19914`（25 槽）**没有** `Capturable` / `Supply` / `VictoryCapturable`。

## 2. 两个实例 = 两套模板（全部字段）

| 实例 | `_ShortDatabaseName` | `ControllerName` | `RadiusCapture` | 入边 | 覆盖 |
|---|---|---|---|---|---:|
| **#34816** | `CapturableModule` | `CapturableController` | `52000.0` | `TModuleSelector #21279.Default` | **92** 个单位 |
| **#114269** | **未写** | `VictoryCapturableController` | **未写** | `VictoryPoint #114261` 的 `Modules[2]['VictoryCapturable']` 直挂 | **1**（VictoryPoint） |

- 填充：#34816 写满 3 个声明属性；#114269 只写 1 个（`ControllerName`）。没有第 4 个属性、没有 `ClassNameForDebug`。
- 两个实例**不同控制器名、不同接线方式、不同持有者**：`#34816` 是 92 个补给资产共用的常规模板，`#114269` 是唯一 VictoryPoint 的专用件。不能互换（详见 §8）。
- 92 个持有者里，69 个是 `TUniteAuSolDescriptor`（26 架直升机 + `UnitMovingType` 2/3/7/8/9 共 43 个），23 个是 FOB 的 `TUniteDescriptor`。`#34816` 由全部 92 个共享，所以**原版只有一个半径值**可观察。

## 3. 声明属性（3 个，全部）

| 属性 | 类型（prop id） | 填充 | 实测取值 | 含义 / 证据 |
|---|---|---:|---|---|
| `_ShortDatabaseName` | TableString（671） | 1/2 | #34816=`CapturableModule`；#114269 **未写** | 内部短名/调试名。`CapturableModule` 在全库字符串表只被 #34816 用一次，与 EXE 的 `CapturableModuleName` 注册串同形。**没有** schema_reference 通用注释里说的 `Descriptor_` 前缀（那是单位等对象的命名习惯）。 |
| `ControllerName` | TableString（672） | 2/2 | #34816=`CapturableController`；#114269=`VictoryCapturableController` | 模块控制器名/分派键，不是槽名也不是类名。`CapturableController` 与 selector #21279 逐字相同；全库没有 `VictoryCapturableController` 的 selector。EXE 有两条 `*ControllerName` 注册串与 `TCapturableModuleDescriptor` / `TCapturableModuleInstance` RTTI。 |
| `RadiusCapture` | Float32（673） | 1/2 | 仅 #34816=`52000.0`（全库唯一取值）；#114269 **未写** | 占领/交互半径（raw）。Toolkit `units.md` L109 把 `LoadRadius`、`RadiusCapture` 同列为 “Interaction distance”，未给本字段专属换算。按全库距离换算 `米 = raw × 7/520 = raw ÷ 74.285714` → **52000 = 700 m**（推断，未实机）。 |

### 3.1 逐项怎么改

- **`_ShortDatabaseName`**：没有证据表明是玩法开关；保持原值即可。克隆时改不改都不影响引用（引用走对象 id）。#114269 不写它是原版常态，不用补。
- **`ControllerName`**：常规模板必须保持 `CapturableController`，selector 与 descriptor 同名；不要填 `VictoryCapturableController`。改错/拼错的后果未测（CAP-T5）。槽 key 是 `Capturable` / `VictoryCapturable`，**不是**这个值。
- **`RadiusCapture`**：raw = 米 × 74.285714（700 m→52000，175 m→13000）。想改就 clone selector + descriptor 再改（否则 92 个单位一起变）；不确定换算时只按 raw 档位调（如 52000→26000 减半）也能做对照。未写/删字段的缺省值未知（Unset≠0，CAP-T7）。不要拿 `LoadRadius`（5720/11440≈77/154 m）来类推。

## 4. 全库数据画像（只读重算）

### 4.1 selector #21279 / filter #34410

- `TModuleSelector #21279` 只有 3 个属性：`ControllerName='CapturableController'`、`Selection=[TModuleSelectorFilter #34410]`、`Default=TCapturableModuleDescriptor #34816`；没有 `InitStage`、没有 `_ShortDatabaseName`。
- `TModuleSelectorFilter #34410` 只有 `Condition=#47305`，**没有 Descriptor** → 走 Default。`#47305` 是 `TModuleSelectorCondition_OR`：`A=#47302`（ParamId=11, ParamValue=1）、`B=#47303`（ParamId=11, ParamValue=2）。
- `#34410` 被 **3,741** 个 TModuleSelector 引用（含本 selector 与 18 个 Supply selector）；`#47305` 只被 `#34410.Condition` 引用 1 次。`ParamId=11` 的 1/2 语义全库未解（见 TModuleSelector / TModuleSelectorFilter 深档），但 OR 两支覆盖两个值。
- 全库 `TModuleSelector` 的 `ControllerName` 含 capture 的只有 1 个（`CapturableController`=#21279）；`VictoryCapturableController` **没有 selector**。

### 4.2 覆盖：92 个 `TUniteAuSolDescriptor` + FOB，且恰好是全部 Supply 单位

| 分组 | 数量 | 代表 / 备注 |
|---|---:|---|
| 补给直升机（UnitMovingType=6，Factory 3） | 26 | `Unit_AS332_NOR`、`Unit_CH47_Super_Chinook`、`Unit_MI26` |
| 轮式重（UnitMovingType=2，Factory 3） | 20 | `Unit_DAF4440_Cargo_NL`、`Unit_M35_Cargo`、`Unit_Ural_375D_cargo` |
| 轮式轻（UnitMovingType=3，Factory 3） | 15 | `Unit_HEMTT`、`Unit_Oshkosh`、`Unit_Trabant01` |
| 轮式轻（UnitMovingType=3，**Factory 9**） | 1 | `Unit_HEMTT_E3 #113400`（Factory 9 唯一例外） |
| 两栖轮（UnitMovingType=7，Factory 3） | 3 | `Unit_Alvis_Stalwart`、`Unit_Amfibiebil_101`、`Unit_Terra_865BM_KPI` |
| 两栖履带（UnitMovingType=8，Factory 3） | 2 | `Unit_AMX_PRVR_NL`、`Unit_MTLBVM` |
| 补给船（UnitMovingType=9，Factory 12） | 2 | `Unit_LCU1610 #20270`、`Unit_Muna #20272` |
| **FOB**（`TUniteDescriptor`，无 UnitMovingType；Category=8，Factory 3，带 `Building` 槽） | 23 | `Building_FOB_ANZ` … `Building_FOB_YUG`（=全库全部 `Building_FOB_*`） |
| **合计** | **92** | 92 个不同 id / 名称，23 个母国 |

- 类：`TUniteAuSolDescriptor` **69**（69/2,204 = 3.1%）+ `TUniteDescriptor` **23**（23 个 FOB；另有 1 个 VictoryPoint 直挂不算常规模板）。全库 2,641 个 exact `TUniteDescriptor` 里 Capturable 持有者 24 个（23 FOB + 1 VP；2,641 中 2,227 是 `Company_*`）。
- `Factory`：3→89、9→1、12→2。`Category`：6→33、2→30、8→23、3→5、1→1。`MotherCountry` 23 个（US 8、URSS 7、HOL 5，其余 3–4 个）。
- **槽位不固定**：Modules[15] 68 个、Modules[8] 23 个（全是 FOB）、Modules[16] 1 个（`Unit_Trabant01 #20015`，26 槽、比常规多一个 Fuel）。请按 key `Capturable` 找。
- FOB 的模块数 23、无 `UnitMovingType`；`Unit_HEMTT_E3` 不在正常 Factory 3 里，是 Factory 9（坦克页）的补给车；不要用 Factory/移动类型推“可占领”。

### 4.3 Capturable 集合 == Supply 集合（92/92）

- 全库 `Modules` 含 key=`Supply` 的单位也是 **92** 个，与 `Modules` 含 key=`Capturable` 的 92 个 **id 双向差集为 0**（交集 92）。
- 92 条 `Capturable` 值全是 selector `#21279`；92 条 `Supply` 值也全是 selector，去重后 **18 个** selector（21278, 21562, 22437, 23157, 23163, 24148, 26151, 27865, 29158, 30587, 30607, 30850, 31003, 31185, 31229, 31557, 31998, 34308）→ 18 个 `TModuleModernWarfareSupplyDescriptor`（全部 `SupplyDescriptor`→公用规则对象 #21）。
- 18 个 Supply selector 与 #21279 的 `Selection` 全部用 `#34410`（19/19）。
- 所有 23 个 FOB 都同时有 `Building`（23/23）；Capturable 持有者中只有这 23 个有 Building。
- **这是数据等价，不是因果**：本类没有 SupplyCapacity/速率/射程字段；删除/新增一方是否影响另一方见 CAP-T2/T3/T4。原版也没有“有 Supply 没 Capturable”或“有 Capturable 没 Supply”的单位可做天然对照。

### 4.4 不是 T-34，也不是普通战斗单位

`Unit_T34_85M #19914` 的 25 个 Modules key：`TypeUnit, Flags, CriticModule, TargetCoordinatorModule, Position, Inflammable, LinkTeam, Experience, CompanyUnit, Visibility, ApparenceModel, WeaponManager, Damage, Halo, MouvementHandler, Fuel, ScannerConfiguration, Scanner, Transportable, GhostManager, Cadavre, IAStratModule, StateEngine, Debug, Selection`——无 Capturable/Supply/VictoryCapturable。全库 2,204 个 `TUniteAuSolDescriptor` 只有 69 个有 Capturable。

### 4.5 VictoryPoint 直挂（不是 selector）

| 对象 | 类 | 关键字段 |
|---|---|---|
| `#114261` VictoryPoint | `TUniteDescriptor` | `ClassNameForDebug='VictoryPoint'`；`_ShortDatabaseName='WargameVictoryPointUnitDescriptor'`；`DescriptorId` hex `00000000020000000000000001000000`；`WorldIndex=9`（TUniteDescriptor 唯一值 9）；**top-level** |
| `#114267` | `TFlagsModuleDescriptor` | `ControllerName='VictoryFlagsController'`；`InitialFlagSet=[102]` |
| `#114268` | `TPositionModuleDescriptor` | 只有 `ControllerName='VictoryPositionController'`（无 Radius / 任何 Bool） |
| `#114269` | `TCapturableModuleDescriptor` | 只有 `ControllerName='VictoryCapturableController'`（无 RadiusCapture / 无 short name） |
| `#114259` | `TModernWarfareUniteDescriptorConstantes` | 1 个实例，6 个字段：`ModernWarfareVictoryPointDescriptor→#114261` 等（ghost×2、FakeTargetInGeoDB、StrategicTeam、StrategicAlliance）；0 条 NDF 入边，**top-level** |

- `#114261` 的 Modules 只有 3 项：`Flags`、`VictoryPosition`、`VictoryCapturable`（无 StateEngine / Selection / LinkTeam / WeaponManager；深档 TStateEngine L160、TSelection L104、TLinkTeam L112 已列）。
- `#114261` 的唯一入边来自 `#114259.ModernWarfareVictoryPointDescriptor`；`#114259` 无 NDF 入边（引擎按常量单例读）。`#114269` 的唯一入边来自 `#114261`。
- EXE 里还有 `VictoryPointWorld` 字符串、`TIASetTeamUnitMessageInVictoryPointWorld` 消息类型与对应 RTTI（见 §10）；提示胜利点可能在单独 world，但本档没有定位规则。

## 5. 它做什么：三条证据链

1. **数据（确定）**：`#34816` 由唯一 selector `#21279` 路由，覆盖 92 个 = 全部 `Supply` 单位（69 AuSol + 23 FOB），`RadiusCapture=52000` 全库唯一；另一件 `#114269` 只挂 VictoryPoint。类本身只有 3 个字段，没有任何逻辑数值，只是“描述符/标记”形态。
2. **社区（强文字证据，未读全文）**：Steam Community《200-Page Guide to Wargame: Red Dragon》Supply 节：*“Supply vehicles are unique in one other way, and that is that logistics units can be captured by the enemy. Any un-escorted supply vehicle or FOB will be captured if enemy units get within a few hundred meters of them without friendly units nearby.”* 日文 wiki 也写 FOB *“補給トラックなどと同様に敵に鹵獲される恐れがあります。”*（两句都来自搜索结果摘要；Steam 直连 fetch 超时、wikiwiki 403）。这与“补给车/FOB 可被敌方俘获”的语义、以及“几百米”的半径量级直接对应。
3. **EXE（强旁证）**：`RadiusCapture` 字符串（文件 0x15BFC8C；xref 0xC4571B，属性 getter 注册）之后紧邻 6 条 AlertMsg 键：`AlertMsg_Att_FOBPrise`、`AlertMsg_Per_FOBPerdue`、`AlertMsg_Unit_SupplyBoatTaken`、`AlertMsg_Unit_SupplyBoatLost`、`AlertMsg_Att_SupplyPrise`、`AlertMsg_Per_SupplyPerdu`（连续 6 个 push xref，位于 0xC428xx–0xC42A9x 的同一函数）。`TCapturableModuleDescriptor` / `TCapturableModuleInstance` RTTI、`CapturableControllerName` / `CapturableModuleName` / `VictoryCapturableControllerName` / `VictoryCapturableModuleName` 注册串都存在。**但**该警报函数没有直接 call `RadiusCapture` getter（后者唯一 xref 是注册用 0x12865069 的 push），所以 EXE 不能单独证明 field→behavior。

**结论**：`#34816` 是补给资产（补给车/补给直升机/补给船/FOB）的“可被敌方俘获”模块，`RadiusCapture` 是俘获/交互半径（52000→700 m 按 7/520 的通用换算，推断）。`#114269` 是 VictoryPoint 实体的专用可占领件，规则未知。**没有实机验证**，不要把“谁触发/多久/护航怎么算”当定论。

## 6. 怎么用 / 怎么改

### 6.1 读链与选模板

- 普通补给（地面/直升机/船）：选 **`#21279` → `#34816`** 这条链。例：`Unit_AMX_PRVR_NL #18685`（Factory 3，UnitMovingType 8，Modules[15]）→ `TModuleSelector #21279` → `Default #34816`。
- FOB：`Building_FOB_ANZ #20835`（TUniteDescriptor，Modules[8]）→ 同一个 `#21279` → `#34816`。FOB 自带 `Building` 槽（对象 #34307，TBuildingModuleDescriptor，23/23 FOB 共用）。
- 只想要“原版可俘获”：继续复用共享的 `#21279`→`#34816` 即可，不用新建对象。
- 要给新单位**不同的半径**：克隆 `#21279`→S'、`#34816`→D'，改 D'.RadiusCapture，S'.Default=D'，S' 的 Selection 保持 `[#34410]`（或 deep-clone filter 链，但不要改公共 `#34410`），再把该单位 `Modules` 的 key=`Capturable` 值改为 S'。
- VictoryPoint：`#114261.Modules[2]['VictoryCapturable']` **直接**指向 `#114269`，不要在这一槽填 selector。

### 6.2 只调半径（未实测）

1. clone selector `#21279` → S'；clone descriptor `#34816` → D'（或使用项目里可用的 clone 功能；不要改原件）。
2. `D'.RadiusCapture = 新 raw`（米 × 74.285714；52000=700 m，13000=175 m），`S'.Default = D'`。S' 的 `ControllerName='CapturableController'`、`Selection=[#34410]` 保持。
3. 把目标单位的 `Modules` 中 key `Capturable` 的值从 `#21279` 改为 S'。
4. 验证：目标单位 `Modules['Capturable']`→S'→D'；其余 91 个单位仍指 `#21279`→`#34816`；`#34816.RadiusCapture` 未变；没有新增对 `#34410`/`#47305` 等的写引用。

### 6.3 加 / 删 Capturable（未实测）

- **删**：克隆单位，删 `Modules['Capturable']` 整条（保留 Supply）。是否真的变成不可俘获 = CAP-T2。
- **加**：原版中 Capturable 与 Supply 完全同现（92/92），没有任何例外（0 个非补给单位带它）。建议同时补齐/克隆 Supply 链（TModuleModernWarfareSupplyDescriptor；18 个 selector，Selection 同样 `[#34410]`；规则对象 `#21` 共用）。只加 Capturable 是否就够：CAP-T4。
- **槽位**：靠 key 找；`Capturable` 的 index 可以是 8（FOB）/15（多数）/16（Trabant01）。不要把新增槽的 index 固定写死。

### 6.4 VictoryPoint

- `#114269` 只服务 `#114261`；**不要**挂给普通补给单位，**不要**给 `#114269` 原地补 `RadiusCapture`（原版没有这个字段，缺省含义未知）。
- `#114261` 由 top-level 常量对象 `#114259` 的 `ModernWarfareVictoryPointDescriptor` 指向；`#114261` 也是 top-level。原版没有第二个 VictoryPoint 可抄；克隆它还要想好这条全局常量引用。不要直接改共享的 `#114267`/`#114268`/`#114269`。
- 测试 VictoryPoint 的半径只能进本地地图/测试副本（CAP-T9）。

### 6.5 当前 `/unit` 编辑器注意

`core/assemble_model.py:275–297` 的 `add_unit_module` 会 clone 模板模块并追加扁平 link `{controller, default:{$ref:克隆}, selection:[]}`：

- 若拿 `#21279` 当模板，clone 出来的 selector 的 `Default` 仍指向共享的 `#34816`；`Selection` 会被写成 **空列表**，而原版是 `[#34410]`。
- 要在 `/unit` 里 1:1 复原原版：需另 clone `#34816` 并把 selector.Default 重指；把 clone selector 的 `Selection` 接回 `#34410`（或复制 filter 链）。不要为了图省事改共享 `#34410`。
- 只读数据不能说“selection 留空就一定无效”；这是行为未测点。

### 6.6 验证清单

- `Modules['Capturable']` 的 key 是 `Capturable`；值 `#21279`（常规）或 clone S'；不是 ControllerName 字符串。
- 两处 ControllerName 匹配（`CapturableController`）；常见 FOB 的 `Building` 槽还在。
- `#34816` / `#21279` / `#34410` / `#47305` / `#47302` / `#47303` 原值没被意外改动。
- 目标单位是否有 Supply 槽（原版 92/92 同现）。
- 若改了半径：确认只影响目标单位；`RadiusCapture` 单位是 raw，不是米。

## 7. 实验规格（全部 not_run，待 lead 统一测试通道）

| id | 优先级 | 做什么 | 看什么 / 判据 |
|---|---|---|---|
| **CAP-T1-radius-shrink** | P0 | 克隆 `Unit_Alvis_Stalwart #18726`（或 AMX_PRVR_NL）做 A/B；B 克隆 S'/#34816→D'，D'.RadiusCapture 52000→13000（175 m），B 的 Capturable 指 S'；A 原样。敌方步兵（武器关）从 1 km 步行靠近；同时看补给圈是否变 | A 约 700 m、B 约 175 m 触发 ⇒ 半径=俘获半径、7/520 换算；B 仍 700 m ⇒ 字段不控制或另有默认；完全无俘获 ⇒ 排查接线 |
| **CAP-T2-remove-capturable-keep-supply** | P0 | 克隆 Unit_AMX_PRVR_NL #18685，只删 `Modules['Capturable']`（保留 Supply）；敌步兵到 10 m 停留 ≥60 s | 删后不再被俘获且 Supply 仍可用 ⇒ Capturable 是必要门；仍被俘获 ⇒ 另有 gate |
| **CAP-T3-remove-supply-keep-capturable** | P0 | 同上克隆，只删 `Modules['Supply']`（保留 Capturable→#21279）；敌步兵靠近 10 m 停留 | 仍可俘获 ⇒ Capturable 独立；不可 ⇒ 俘获还依赖 Supply/兵种 |
| **CAP-T4-add-capturable-to-non-supply** | P1 | 克隆 T-34 #19914；A 组只加 `Capturable`→#21279（或克隆链），B 组同时补 Supply 链；敌步兵靠近 10 m 停留 ≥60 s | A 可俘获 ⇒ 只 Capturable 就够；只有 B 可 ⇒ 需 Supply；同时确认 T-34 战斗功能正常 |
| **CAP-T5-controller-name-mismatch** | P1 | clone #21279→S'、#34816→D' 装车；A: 仅 S' 改 VictoryCapturableController；B: 仅 D' 改；C: 两处都改；D: 保持 CapturableController 对照 | 能否进图、Capturable 模块是否还在、是否可俘获；验证 selector/descriptor 必须同名 |
| **CAP-T6-who-and-timing** | P1 | 原样补给车：敌步兵 300 m 静止/移动的耗时；敌坦克/直升机各试；己方单位在 100 m 是否阻止；补给车移动 vs 静止；俘获后归属/补给量/能否再俘获 | 检验“任何敌方单位/几百米/无护航”的社区说法；记录耗时与护航半径 |
| **CAP-T7-unset-and-extreme-radius** | P1 | clone #34816→D'，分别：删 RadiusCapture / =0 / =1040000（14 km）/ =26000（350 m）；装车，敌步兵从 1 km 走近停留 | 区分 Unset vs 0 的缺省；半径是否单调；0 是否反而全图可俘获 |
| **CAP-T8-fob-and-supply-boat** | P2 | 可放 FOB（Building_FOB_HOL #20842）与补给船（LCU1610 #20270 / Muna #20272）的场景中做接近实验 | FOB/船是否同一 #34816 半径被俘获；FOB 无 UnitMovingType、有 Building 槽；2 艘船是否对应 SupplyBoat 警报 |
| **CAP-T9-victorypoint** | P2 | 含 VictoryPoint 的本地场景：先看原版是否占区/胜利点变化；克隆 #114261/#114269 与 #114259 依赖，给克隆 #114269 加 RadiusCapture=52000/13000，对照无半径 | #114269 缺省靠什么半径/规则、VictoryCapturable 是否等于占区；定位不到 VP 生成入口就保持 not_run |

（每条完整 what/expect/result 见 JSON `tests`；`result` 全为“未运行（not_run）”及原因。）

## 8. 坑

1. **共享原件**：`#34816` + selector `#21279` 被 92 个补给单位共用；原地改 `RadiusCapture` 会同时改 92 个。改前 clone selector + descriptor（或整单位 clone 后重指）——不要把新单位指回原 `#21279` 还指望有独立半径。
2. **`#34410` 是共享 filter**（3,741 个 selector，18 个 Supply + #21279 都在用），`#47305`/`#47302`/`#47303` 也不要改。`Selection=[#34410]` 不是 Capturable 专属。
3. **槽 key ≠ ControllerName ≠ 类名**：92 个单位的 key 是 `Capturable`（字符串表 idx 6066）；ControllerName 是 `CapturableController`；VictoryPoint 的 key 是 `VictoryCapturable`、ControllerName 是 `VictoryCapturableController`。别把 ControllerName 当 Modules 的 key。
4. **两个实例不可互换**：`#114269` 只有 ControllerName（无 RadiusCapture/_ShortDatabaseName）；全库只被 `#114261` 直挂。不要把它挂普通补给单位，也不要给 `#114269` 原地补 RadiusCapture（原版没有，缺省未知）。
5. **不是补给数值表**：没有 SupplyCapacity/速率/射程/优先级/时长。92 个 Capturable == 92 个 Supply 只是数据等式；不能推出 Capturable 管补给。删除/新增一方是否影响另一方 = CAP-T2/T3/T4。
6. **700 m 是推断**：`52000 × 7/520`（=÷74.285714），Toolkit `units.md` 只写 “Interaction distance”，未专门给本字段的换算；不要直接写 700，raw 才写 52000。
7. **`LoadRadius` 不是它**：`TTransporterCompanyModuleDescriptor.LoadRadius`（#81457=5720、#89634=11440，约 77/154 m，2 实例、287 家公司）是公司侧装载/登车半径；只是被 Toolkit 排在同一行。也别把 `#21.DefaultSupplyRange=52000` 的同值当联动（无引用；CAP-T1 顺带看补给圈）。
8. **Unset ≠ 0/False**（Toolkit）：`#114269` 没写 RadiusCapture 与 _ShortDatabaseName，不要当 0 或空串；也不要为了“对齐”补字段。删除字段的缺省行为未测（CAP-T7）。
9. **`_ShortDatabaseName` 不是类名注册表**：本实例是 `CapturableModule`，没有通用注释的 `Descriptor_` 前缀；`#114269` 不写；两个实例都没有 `ClassNameForDebug`，不能按 debug 名找。
10. **92 个持有者不都是“卡车”**：26 补给直升机 + 20 轮式重 + 15 轮式轻 + 3 两栖轮 + 2 两栖履带 + 2 补给船（LCU1610/Muna）+ 1 台 Factory 9 的 `Unit_HEMTT_E3` + 23 FOB。别写“只有补给车/只有地面单位”。
11. **槽 index 不固定**：68 个在 Modules[15]，23 个 FOB 在 Modules[8]，`Unit_Trabant01 #20015` 在 Modules[16]（26 槽、多 Fuel）；按 key 找。FOB 23 槽、带 Building、无 UnitMovingType。
12. **VictoryPoint 是特殊实体**：TUniteDescriptor exact，3 个模块（Flags/VictoryPosition/VictoryCapturable），Flags `[102]`、WorldIndex=9、top-level、被全局常量 `#114259` 引用；无 StateEngine/Selection/LinkTeam/WeaponManager。别当普通可部署单位改。
13. **`TMacroActionDescriptor_Capture` 是另一套**（50 个对象；CaptureType / CaptureMinPoolValue / CaptureFearValue / ZoneCrossingFactor / CommandUnitStayStill / PoolType 等 10 个声明属性；属 TMacroActionDescriptor_* 的 macro action 家族，疑似战略/战役层，未深究），与本类无 NDF 引用边。EXE 的 `CanCapturePawn` / `IsCapturablePawn` / `TimeNeededToCapture` 和动态事件 #122360 “Capture Pawn” 也是另一套。
14. **`/unit` 的 add_unit_module** 只 clone 模板并追加扁平 link、selection=[]（`core/assemble_model.py:275–297`）。拿 `#21279` 当模板 → selection=[] 且 Default 仍指共享 `#34816`；要 1:1 原版需手接 `#34410` 并 clone descriptor 重指。
15. **同名资源不是直接证据**：`acknow_supply_captured_by_enemy`（字符串 idx 5834）在对象值中 0 引用；`HQ_Building_Captured_All_*.ol` 只挂 TSoundStream #841/#842；`FX_Capture_Batiment_Base_*` / `curseur_capture.tga` 是 UI/资源串。只能算语境。

## 9. 附：92 个覆盖单位完整名单（按 UnitMovingType 分组）

### 9.1 补给直升机（UnitMovingType=6，Factory 3，26）
`Unit_AB204B_Cargo_NL`、`Unit_AS332_NOR`、`Unit_AS532_Cougar_NL`、`Unit_CH147`、`Unit_CH47_Cargo_ANZ`、`Unit_CH47_Super_Chinook`、`Unit_CH53`、`Unit_CH_47C_Supply_ITA`、`Unit_Chinook_HC1`、`Unit_H47J_JAP`、`Unit_HT40_Teretni`、`Unit_Hkp_4A`、`Unit_KV_107IIA_JAP`、`Unit_MI26`、`Unit_MI_4_CZ_LOG`、`Unit_MI_4_HQ_NK`、`Unit_MI_8P_KPI`、`Unit_MI_8T`、`Unit_MI_8T_LSK`、`Unit_Mi_6`、`Unit_Mi_6_CHI`、`Unit_Mi_6_POL`、`Unit_RFA_CH53G`、`Unit_SA_321_Superfrelon_SA`、`Unit_SA_330L_Puma`、`Unit_Yasur`

### 9.2 轮式重（UnitMovingType=2，Factory 3，20）
`Unit_DAF4440_Cargo_NL`、`Unit_FAP_2026A`、`Unit_FAP_2832A`、`Unit_Iveco_ACM80_Cargo_ITA`、`Unit_KM250_cargo_ROK`、`Unit_M35_Cargo`、`Unit_M621_Cargo`、`Unit_MD_Jupiter_cargo`、`Unit_Rio`、`Unit_SA_150`、`Unit_SX250_cargo`、`Unit_Star_266`、`Unit_Toyota_Type_73`、`Unit_Unimog_Cargo_ANZ`、`Unit_Unimog_Cargo_DK`、`Unit_Ural_375D_cargo`、`Unit_VLRA_650`、`Unit_ZIL_130_NK`、`Unit_can_M35_Cargo`、`Unit_dan_MD_Jupiter_cargo`

### 9.3 轮式轻（UnitMovingType=3，Factory 3，15）
`Unit_CAN_HLVW`、`Unit_FIAT_6602_ITA`、`Unit_HEMTT`、`Unit_Kolos`、`Unit_MAN_Kat1_6x6`、`Unit_MC3_Cargo_ANZ`、`Unit_Oshkosh`、`Unit_P93_Scania`、`Unit_SAMIL_100_SA`、`Unit_SAMIL_50_supply_SA`、`Unit_T813`、`Unit_T815_Kolos`、`Unit_T815_RDA`、`Unit_Trabant01`、`Unit_Ural_4320`

### 9.4 轮式轻 · Factory 9 例外（1）
`Unit_HEMTT_E3`（#113400）

### 9.5 两栖轮（UnitMovingType=7，Factory 3，3）
`Unit_Alvis_Stalwart`、`Unit_Amfibiebil_101`、`Unit_Terra_865BM_KPI`

### 9.6 两栖履带（UnitMovingType=8，Factory 3，2）
`Unit_AMX_PRVR_NL`、`Unit_MTLBVM`

### 9.7 补给船（UnitMovingType=9，Factory 12，2）
`Unit_LCU1610`、`Unit_Muna`

### 9.8 FOB（TUniteDescriptor，无 UnitMovingType，Factory 3，Category=8，23）
`Building_FOB_ANZ`、`Building_FOB_CAN`、`Building_FOB_CHINE`、`Building_FOB_CZ`、`Building_FOB_DK`、`Building_FOB_FIN`、`Building_FOB_FR`、`Building_FOB_HOL`、`Building_FOB_ISR`、`Building_FOB_ITA`、`Building_FOB_JAP`、`Building_FOB_NK`、`Building_FOB_NOR`、`Building_FOB_OTAN`、`Building_FOB_POL`、`Building_FOB_RDA`、`Building_FOB_RFA`、`Building_FOB_ROK`、`Building_FOB_SA`、`Building_FOB_SWE`、`Building_FOB_UK`、`Building_FOB_Varsovie`、`Building_FOB_YUG`

## 10. 证据与来源

**只读重算要点**

- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…9DC2C8`）：126,019 对象 / 375 类 / 1,996 属性；`TCapturableModuleDescriptor` class_id=119，2 对象 #34816、#114269；声明属性 3 个（671–673）。
- 对 #34816 的入边=1（`#21279.Default`）；对 #114269 的入边=1（`#114261.Modules[2]['VictoryCapturable']`）；出边=0；全库递归扫 126,019 对象。
- `#21279` 的入边=92（69 `TUniteAuSolDescriptor` + 23 `TUniteDescriptor`，每单位 1 条，全部在 `Modules` 内，全部值为 #21279）。`#34410` 入边=3,741 个 selector。`#21279` 是唯一 ControllerName 含 capture 的 selector；`#114269` 的 ControllerName 无 selector。
- 覆盖按移动类型：2→20、3→16、6→26、7→3、8→2、9→2、无→23；Factory：3→89、9→1、12→2；Category：6→33、2→30、8→23、3→5、1→1；slot index：15→68、8→23、16→1；23 国；92 个不同 id/名称。
- `{Capturable} = {Supply}`：各 92 个 id，双向差集 0；18 个 Supply selector（全部用 #34410）→ 18 个 Supply descriptor（全部 `SupplyDescriptor`→#21）。
- #114261：WorldIndex=9（TUniteDescriptor 唯一），top-level，被 #114259 引用；#114267 InitialFlagSet=[102]；#114268 只有 ControllerName；#114269 只有 ControllerName。#114259 0 NDF 入边，top-level。
- T-34 #19914 的 25 槽不含 Capturable/Supply。

**来源**（另见 JSON `sources` 24 条）

- [DEEP_PLAN §2](../DEEP_PLAN.md)、[旧浅层 06-misc L219–235](../06-misc.md)、[00-overview L60–66](../00-overview.md)
- [NDF_DATA_GRAMMAR §4.2–4.4](../../NDF_DATA_GRAMMAR.md)、[UNIT_SCHEMA L17/L284/L474](../../UNIT_SCHEMA.md)、[UNIT_AUTHORING_GUIDE §3.2 / L311–312](../../UNIT_AUTHORING_GUIDE.md)
- [TModuleSelector 深档](TModuleSelector.md)、[TModuleSelectorFilter 深档](TModuleSelectorFilter.md)、[TFlagsModuleDescriptor 深档](TFlagsModuleDescriptor.md)、[TPositionModuleDescriptor 深档](TPositionModuleDescriptor.md)、[TStateEngineModuleDescriptor 深档](TStateEngineModuleDescriptor.md)、[TSelectionModuleDescriptor 深档](TSelectionModuleDescriptor.md)、[TLinkTeamModuleDescriptor 深档](TLinkTeamModuleDescriptor.md)、[TCompanyUnitModuleDescriptor 深档](TCompanyUnitModuleDescriptor.md)
- [WGRD Mod Toolkit `units.md` L109](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md)、[`values-and-ownership.md`](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)（距离 ÷74.285714、Unset ≠ 0）；`movement-sensors.md` 查过：capture/RadiusCapture 0 命中
- [`rd_mod DATA_MODEL.md` L110](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md)（`Capturable` | `TCapturableModuleDescriptor` | 92 | 可占领）
- [`re_rtti.txt` L8429–8430, L7154/7178](../../../archive/shelved/reverse_engineering/re_rtti.txt)；`re_xrefs.pkl` 查询；`WarGame3.exe` 只读字符串/xref（见 JSON `exe_evidence`）
- 社区：[Steam Community · 200-Page Guide to Wargame: Red Dragon](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292)（Supply 节；“logistics units can be captured by the enemy… within a few hundred meters… without friendly units nearby”；搜索结果摘要，直连 fetch 超时）；[wikiwiki.jp · ユニット解説](https://wikiwiki.jp/wargame-rd/%E3%83%A6%E3%83%8B%E3%83%83%E3%83%88%E8%A7%A3%E8%AA%AC)（FOB 也会被鹵獲；搜索结果摘要，HTTP 403）；[namu wiki · Campaign](https://en.namu.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84:%20%EB%A0%88%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4/%EC%BA%A0%ED%8E%98%EC%9D%B8)（战役中俘获补给车归己方，语境不同）

**EXE 地址（文件偏移 / VA / xref）**

- `TCapturableModuleDescriptor` 0x15BFC70 → VA 0x19C0870；xref 0xC3F513（类注册函数 0xC3F4B0）。
- `RadiusCapture` 0x15BFC8C → VA 0x19C088C；xref 0xC4571B（getter 0xC45710）。
- 六条 AlertMsg（紧跟 `RadiusCapture`）：0x15BFC9C（`Att_FOBPrise`，xref 0xC42931）、0x15BFCB4（`Per_FOBPerdue`，0xC42977）、0x15BFCCC（`Unit_SupplyBoatTaken`，0xC429C6）、0x15BFCEC（`Unit_SupplyBoatLost`，0xC42A0C）、0x15BFD0C（`Att_SupplyPrise`，0xC42A1F）、0x15BFD28（`Per_SupplyPerdu`，0xC42A65）。
- `CapturableControllerName` 0x15A584C→0x19A644C（xref 0xA83EAB）；`CapturableModuleName` 0x15AC808→0x19AD408（0xB1D4EF）；`VictoryCapturableControllerName` 0x15A5DF3→0x19A69F3；`VictoryCapturableModuleName` 0x15ACB77→0x19AD777。
- `VictoryPointWorld` 0x15A9BA3、`TIASetTeamUnitMessageInVictoryPointWorld` 0x15A9B8C、`ModernWarfareVictoryPointDescriptor` 0x15C6C04。
- 说明：EXE 仅证明类/属性/实例 RTTI 与 ControllerName/ModuleName 注册存在；AlertMsg 与 RadiusCapture 同区排列是强语境，但未反汇编出读取 RadiusCapture 的消费者（getter 的唯一 xref 是注册）。未启动游戏。

## 11. 不确定项（详见 JSON `open_questions`）

1. **精确俘获规则**：谁有资格（任何敌方单位？步兵？侦察/指挥？）、单位中心还是边缘量距、是否需要视线/停留/静止、耗时多少、附近友军护航如何判定/是否同半径、多方同时在圈内如何算。社区只给“enemy units get within a few hundred meters … without friendly units nearby”。
2. **半径换算**：52000→700 m 用通用 7/520 推断，Toolkit 未专门给本字段的换算；引擎是否用 7/520、是否平方/球形、FOB 与移动单位是否同阈值未实机（CAP-T1/T7）。为什么全部常规单位恰为 52000、无分档？
3. **`#114269` 缺省**：不写 RadiusCapture 时缺省是什么（0/类默认/引擎另设）？`VictoryCapturableController` 无 selector，直挂是否走另一条引擎路径？
4. **VictoryPoint 是什么**：TUniteDescriptor（WorldIndex=9 唯一、top-level、被 #114259 引用）、只有 3 个模块、无 StateEngine/Selection/LinkTeam；EXE 有 VictoryPointWorld 与 TIASetTeamUnitMessageInVictoryPointWorld。它在哪些模式生成、如何定位与设队、是否参与占区/胜利、#114269 的作用都未知。
5. **Capturable 与 Supply 的依赖**：`{Capturable}={Supply}` 是设计约定还是引擎强制？只加 Capturable 是否就可俘获？只加 Supply 的资产是否不可俘获？删除任一方如何？（CAP-T2/T3/T4）
6. **删除 Capturable 是否真的不可俘获**：是否有按 Supply/兵种硬编码的第二条俘获路径？
7. **俘获后效果**：单位整体换队还是只转补给池？补给/弹药/HP/经验/兵员保留？能否再被俘获？被俘获的 FOB/补给船怎么算？人类与 AI 是否不同？namu wiki 说战役中俘获补给车下局归你，遭遇战细节未知。
8. **`_ShortDatabaseName` 用途**：只有 #34816 写 `CapturableModule`（与 EXE `CapturableModuleName` 同形）；#114269 不写；为什么不是通用 `Descriptor_` 命名？是否参与按短名查表？
9. **ControllerName 是否必须同名**：`#114269` 没有 selector 靠什么识别？改错/换名是否加载失败或静默失效？（CAP-T5）
10. **EXE 到行为的链**：0xC428xx–0xC42A9x 的警报函数连续 push 6 条 AlertMsg_*，但未定位到读取 `RadiusCapture` 做距离比较的函数；6 条 AlertMsg（FOB/SupplyBoat/Supply）是否正对应 23 FOB / 2 船 / 其余 67 个补给单位，也未证。
11. **52000 同值**：`TModernWarfareSupplyDescriptor #21.DefaultSupplyRange` 也是 52000.0（18 个 Supply 模块共享）。是巧合、共用距离尺度，还是联动？无引用边；CAP-T1 顺带看补给圈。
12. **其它 capture 概念**：`TMacroActionDescriptor_Capture`（50 个对象；CaptureType 38×1 / 9×2）与 EXE `CanCapturePawn`/`IsCapturablePawn`/`TimeNeededToCapture`、动态事件 “Capture Pawn” #122360 属 macro action / 动态战役概念（疑似战略层）；会否复用本类规则无数据边。
13. **P11 1/2 语义**：`#34410` 的 OR(P11=1, P11=2) 共用 3,741 个 selector；Capturable 是否只在某个场景阶段生效、是否有只对某一 P11 生效的变体无样本。
14. **WorldIndex=9 的语义**与 `#114261.DescriptorId` 末 4 字节 `01000000` 是否用于胜利点寻址未知。

---

## 审计补录 · 数据依据（2026-12-22）

- 数据依据（本地从正版游戏提取的 data/ndf/everything.ndfbin，SHA-256 6b829a65…9dc2c8；2026-12-22 来源审计补录）：data/ndf/everything.ndfbin：1,578,004 B，SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8；126,019 对象 / 375 类 / 1,996 属性。TCapturableModuleDescriptor class_id=119，2 个对象：#34816、#114269。
