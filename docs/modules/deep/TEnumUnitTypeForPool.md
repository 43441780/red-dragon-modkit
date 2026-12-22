# TEnumUnitTypeForPool · 池用单位类型枚举（战略 AI 兵种池词表）

> 状态 **needs_test** · 置信度 **推测**（值表/计数/引用/索引使用=确定；引擎消费函数、标签可改性未测）
> 作者 `deep-enumunittypepool` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65…dc2c8`；126,019 对象 / 375 类）全量只读重算 + `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig` 字符串。
> **未启动游戏、未改 NDF；`tests` 全部 `not_run`。** 同源 JSON：[TEnumUnitTypeForPool.json](../../../data/modules/deep/TEnumUnitTypeForPool.json)（70 项逐行计数、样本、引用证据）。

## 0. 一句话

**`TEnumUnitTypeForPool` 是战略 AI 的 70 项兵种池词表：唯一实例 `#125806` 只有一个 `Values`（70 个唯一 `TableString`，0 基，0 条 ObjectReference 入/出边）。`TIAStratModuleDescriptor.TypeForPoolSelection`、`TPoolElement.TypePriority` 和 `TransportTypePriority` 用 0..69 下标共用它（`21=CavTank`、`51=MBT_lourd`、`62=Supply`、`41=IFV`、`67=TranspHeli`）；不是单位角色枚举 `TypeUnitValue`，也不是 `TPoolModel.PoolType`。**

| 项 | 值 |
|---|---|
| 类号 / 命名空间 | **373** / RTTI `TEnumUnitTypeForPool@IA@Eugen`（`TSingleton<…>@Meta@Eugen`） |
| 实例 | **1**：`#125806`（无 `ClassNameForDebug`；按实例数稠密排名 232/375，144 个单例类并列） |
| 声明属性（全部） | **1**：`Values`（prop_id **1994**；NDF List；**70** 个唯一 `TableString`；**0 基**） |
| 对象引用 | 入边 **0** / 出边 **0**；不是单位模块（无 ControllerName / Selection / _ShortDatabaseName） |
| 三处整数消费者 | `TIAStratModuleDescriptor.TypeForPoolSelection` 78/78（61 值，2..68）· `TPoolElement.TypePriority` 335/335（1,559 槽，62 值，1..68）· `TPoolElement.TransportTypePriority` 155/335（429 槽，仅 3/41/67） |
| 值域 / 使用面 | 70 项；三处并集用 **65** 项；从未用 `[0,22,28,42,69]`；`0=DEFAULT` |
| T-34 样本 | `Unit_T34_85M #19914` → selector `#21184` → `TIAStratModuleDescriptor #34723`：`TypeForPoolSelection=21` = `CavTank` |
| EXPR | 在 `top_objects`；唯一导出路径 `Char/NotDefined/SecondBattalionCohesion/WeaponDescriptor_Unit_T62_obr_1975`（**误导性注册名**，见 §6） |

## 1. 它是什么

### 1.1 类身份：IA 命名空间的代码单例枚举

`n.classes.index('TEnumUnitTypeForPool') = 373`；唯一实例 `#125806`（class_id 373），属性集恰好只有 `Values`（prop_id 1994）。它不在单位/模块链里：没有 `ClassNameForDebug`、ControllerName、_ShortDatabaseName、Selection。同号段夹着另外两个枚举单例：`TEnumResourceList`（class 368 / `#123124`）、`TEnumAlertMessageType`（class 372 / `#125790`），各 1 个对象；366–374 其余是 TEugB* 家族（见 [TEugBInteger.md](TEugBInteger.md):38）。

RTTI（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt):11979–11980）：`.?AVTEnumUnitTypeForPool@IA@Eugen@@` 与 `.?AV?$TSingleton@VTEnumUnitTypeForPool@IA@Eugen@@$0A@@Meta@Eugen@@`。`TSingleton` 说明引擎代码通过单例访问它；这不是 NDF ObjectReference，所以对象图里看不到任何入边。

按实例数排序的 375 类里，144 个类只有 1 个实例；本类稠密名次 232（并列 232–375 位）。这里的“唯一实例”就是整个类在 `everything.ndfbin` 中的全部数据，不是某类单位只有一个实例。

### 1.2 唯一属性 `Values` 的物理形态

- `schema_reference.json`：`objects=1`、`Values` `used=1/total=1/fill=1.0`、`samples=['List[70]']`；运行时类型 `T_LIST`，70 个元素均为 `T_TABLESTRING`（0x07），不是 ObjectReference。
- **70 个元素全部可解码、70 个名称互不相同**；没有空列表/空字符串/重复项。0=`DEFAULT`；1..69 恰好按 ASCII 升序（`ADATSveh` … `squadAT`），说明它是一张自动排序的枚举名表。
- 全部使用方都是 **0 基**：`Values[21]` 才是 `CavTank`，不是 1 基的第 21 项；`Values[0]` 是 `DEFAULT`。
- 这些字符串是原样枚举名（有 `CostalSupport`、`Aavehicl`、`infEngi`、`squadAT` 等拼写/大小写怪点），不是可自由替换的本地化文本。

### 1.3 数据层怎么与它相连

**全库没有任何字段把类型声明为 `TEnumUnitTypeForPool`，也没有任何对象引用 `#125806`。** 连接是整数约定：下面三处字段的整数直接当作 `Values` 的 0 基下标。

| 消费者字段 | 声明类型 | 有值 / 总数 | 整数分布 | 说明 |
|---|---|---|---|---|
| `TIAStratModuleDescriptor.TypeForPoolSelection` | UInt32 | 78/78 | 61 个不同索引，2..68 | 单位/公司/FOB 侧 AI 兵种标签；78 个描述符被 78 个 selector.Default 一一选中（共 4,454 条模块引用）。 |
| `TPoolElement.TypePriority` | List<Int32> | 335/335 | 62 个索引，1,559 槽，1..68 | 宏动作生产池内**有序**的兵种偏好；一个元素可列 1–25 个类型。 |
| `TPoolElement.TransportTypePriority` | List<Int32> | 155/335 | 429 槽，仅 3/41/67 | 运输工具偏好；3=APC，41=IFV，67=TranspHeli（140/140/149 次）。 |

硬证据不是“名字像”：78 个 `TypeForPoolSelection` **全部**落在 0..69；335 个元素的全部 1,559 个 `TypePriority` 槽也落在 1..68；`TransportTypePriority` 只出现 3 个值，按本表读正好是 APC/IFV/TranspHeli。例：T-34 的 `#34723.TypeForPoolSelection=21` → `CavTank`；主攻击池 `#120565` 的 `#120692` 写 `[50,52,51,21,66,1,38,...]` → `MBT_leger, MBT_moyen, MBT_lourd, CavTank, TankDestr, ADATSveh, Flamethr,...`；补给池写 `[62,13]` = Supply/ArmSupply。

### 1.4 它不是什么（防误挂）

- **不是 `TTypeUnitModuleDescriptor.TypeUnitValue` / `UnitTypeTokens` / `TypeUnitTag`**：那是 33 个角色/特化标签/旧标签体系；社区文档 [WEAPON_TARGET_SYSTEM.md](../../../archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md):212 特别指出本类“不能当成上述角色枚举注册表”。不要拿这里的索引填 `TypeUnitValue` 或 `AcknowUnitType`。
- **不是 `PoolType`**：`TPoolModel.PoolType`（Int32，28/84 有值，全为 2）和 `TMacroActionDescriptor_*.PoolType`（6 个宏类共 39/193，值 1/11–13/31–34/61/81–82）是其他字段；本类没有 `PoolType` 属性，两套值不要互填。
- **不是 `TEnumResourceList` / `TEnumAlertMessageType`**：同号段的兄弟枚举单例（各只有 1 个 Values），无引用关系。
- **不是可挂载模块**：没有 ControllerName/Selection/Default；克隆或把它挂到 ObjectReference 属性不会让消费者改读它。

## 2. 70 项全表（0 基）

口径：**IAStrat** = 78 个 `TIAStratModuleDescriptor` 中 `TypeForPoolSelection` 等于该索引的描述符数；**TP** = 335 个 `TPoolElement.TypePriority` 的槽位出现次数（含列表内重复）；**TTP** = 155 个有 `TransportTypePriority` 的元素的槽位出现次数。读法由“名称 + TIAStrat 单位样本”推断（括号里给出了样本提示），**不是官方枚举定义**。

| # | 枚举值 | IAStrat | TP | TTP | 读法 / 样本（推测） |
|---:|---|---:|---:|---:|---|
| 0 | `DEFAULT` | — | — | — | 缺省占位（三处消费字段均未用） |
| 1 | `ADATSveh` | — | 49 | — | ADATS 防空车；仅 TypePriority 使用，无 IAStrat 赋值 |
| 2 | `AGM` | 2 | 15 | — | 对地攻击机/AGM 载机（A-10、A-4、Buccaneer 等） |
| 3 | `APC` | 2 | 6 | 140 | 装甲输送车（APC） |
| 4 | `ATGMheli` | 1 | 33 | — | 反坦克导弹直升机 |
| 5 | `ATG_AAhe` | 1 | 69 | — | 反坦克/空空两用武装直升机 |
| 6 | `Aamiss` | 2 | 33 | — | 地对空导弹（SAM）系统（Kub、Romb、Lvrbv 等） |
| 7 | `Aavehicl` | 1 | 33 | — | 防空车辆（Tunguska 等） |
| 8 | `AirSup` | 3 | 9 | — | 制空战斗机 |
| 9 | `AntishipAircraft` | 2 | 13 | — | 反舰飞机 |
| 10 | `AntishipHelicopter` | 1 | 9 | — | 反舰直升机 |
| 11 | `AntishipVehicle` | 1 | — | — | 车载/岸基反舰导弹（有 IAStrat 赋值，TypePriority 0 次） |
| 12 | `ArmCmd` | 1 | 14 | — | 装甲指挥车 |
| 13 | `ArmSupply` | 2 | 5 | — | 装甲/重型补给车 |
| 14 | `ArmTk` | 1 | 14 | — | 指挥坦克（样本多为 CMD_/Cmd/KOPA 等指挥型命名，如 CMD_AMX30B；28 个单位） |
| 15 | `ArmoReco` | 1 | 18 | — | 装甲侦察车 |
| 16 | `ArtHowit` | 2 | 20 | — | 榴弹炮/自行火炮 |
| 17 | `AtvehRR` | — | 30 | — | 反坦克无后坐力炮车（照缩写；仅 TypePriority 使用） |
| 18 | `Atvehicl` | — | 19 | — | 反坦克导弹/火炮车（照缩写；仅 TypePriority 使用） |
| 19 | `Barge` | 1 | — | — | 登陆驳船/登陆艇（TypePriority 0 次） |
| 20 | `Bomber` | 1 | 15 | — | 轰炸机/攻击机（A-4、A-6 等） |
| 21 | `CavTank` | 1 | 28 | — | 骑兵坦克；T-34 的 TypeForPoolSelection（26 个单位共用该描述符） |
| 22 | `Cluster` | — | — | — | 未用（词义/机制未证） |
| 23 | `ComaHeli` | 1 | 14 | — | 指挥直升机 |
| 24 | `Command` | 1 | 14 | — | 指挥/参谋车辆 |
| 25 | `Commando` | 1 | 38 | — | 突击队步兵 |
| 26 | `CostalSupport` | 1 | 15 | — | 近岸支援艇 |
| 27 | `CostalSupport_artillerie` | 1 | 8 | — | 岸防火炮/火力支援类别（样本 Howitzer、PC Chong ju、Shmel） |
| 28 | `DEPR` | — | — | — | 未用（缩写不明） |
| 29 | `ElInfRec` | 1 | 54 | — | 精锐侦察步兵 |
| 30 | `ElitInf` | — | 4 | — | 精锐步兵（仅 TypePriority 使用） |
| 31 | `EscortBoat` | 2 | 28 | — | 护航艇/导弹快艇（样本含登陆舰、Nanuchka、Tarantul 等） |
| 32 | `EscortBoat_AA` | 1 | 27 | — | 防空型护航艇（Paek Ku 52） |
| 33 | `EscortBoat_CWIS` | 1 | 23 | — | 近防（标作 CWIS）型护航艇（Chamsuri） |
| 34 | `EscortBoat_antiship` | 1 | 17 | — | 反舰导弹快艇（Komar、Osa、Pegasus） |
| 35 | `FIST` | 1 | 53 | — | 反装甲/火力支援小组（MRAAW、B10 等） |
| 36 | `FlagShip` | 1 | 32 | — | 主力舰/驱逐舰（Kongo、Sovremenny、Udaloy II 等） |
| 37 | `FlagShip_light` | 1 | 8 | — | 轻护卫舰（Fremantle） |
| 38 | `Flamethr` | 1 | 16 | — | 喷火兵/喷火装甲车 |
| 39 | `GUN_AAsh` | 1 | 42 | — | 有空空能力的武装直升机（14 个单位：AH-1W、Ka-50、Tiger HAP 等） |
| 40 | `GUN_ship` | 1 | 28 | — | 武装直升机/gunship（51 个 IAStrat 单位全是直升机，UnitMovingType=6；不是军舰） |
| 41 | `IFV` | 1 | 10 | 140 | 步兵战车（IFV） |
| 42 | `InSupSqd` | — | — | — | 未用（按名：步兵支援班？） |
| 43 | `Inf` | 1 | 43 | — | 普通步兵 |
| 44 | `InfAA` | 1 | 41 | — | 便携防空步兵 |
| 45 | `InfAT` | 1 | 55 | — | 反坦克步兵 |
| 46 | `InfCmd` | 2 | 14 | — | 步兵指挥组 |
| 47 | `InfReco` | 1 | 53 | — | 侦察步兵 |
| 48 | `Interceptor` | 1 | 9 | — | 截击机（F-14 等） |
| 49 | `LightInf` | 1 | 60 | — | 轻步兵 |
| 50 | `MBT_leger` | 1 | 26 | — | 轻型主战坦克 |
| 51 | `MBT_lourd` | 1 | 28 | — | 重型主战坦克 |
| 52 | `MBT_moyen` | 1 | 26 | — | 中型主战坦克 |
| 53 | `MLRS` | 3 | 20 | — | 多管火箭炮（MLRS） |
| 54 | `Milice` | 1 | 32 | — | 民兵/预备役 |
| 55 | `MortarUni` | 2 | 16 | — | 迫击炮/自行迫击炮 |
| 56 | `MultFigh` | 3 | 24 | — | 多用途战斗机 |
| 57 | `NavalSupply` | 1 | 4 | — | 补给舰（LCU1610、Muna） |
| 58 | `RECOheli` | 1 | 22 | — | 侦察直升机 |
| 59 | `Recon` | 1 | 18 | — | 侦察步兵 |
| 60 | `SEAD` | 2 | 15 | — | 反辐射/野鼬鼠飞机（SEAD） |
| 61 | `SpecOp` | 1 | 56 | — | 特种部队 |
| 62 | `Supply` | 2 | 6 | — | 补给车 |
| 63 | `SupplyDep` | 1 | 3 | — | 补给站/FOB（1 个 IAStrat 描述符 → 46 个 Building_FOB_* TUniteDescriptor） |
| 64 | `SupplyHeli` | 1 | 1 | — | 补给直升机 |
| 65 | `Support` | 1 | 48 | — | 火力支援步兵（机枪/迫击炮组等） |
| 66 | `TankDestr` | 1 | 45 | — | 反坦克歼击车 |
| 67 | `TranspHeli` | 1 | — | 149 | 运输直升机（只在 IAStrat 与 TransportTypePriority，TypePriority 0 次） |
| 68 | `infEngi` | 1 | 31 | — | 工兵 |
| 69 | `squadAT` | — | — | — | 未用（按名：反坦克班？） |

- `TypePriority` 用到 62 个索引，未用 `[0,11,19,22,28,42,67,69]`；`TIAStrat` 用到 61 个，未用 `[0,1,17,18,22,28,30,42,69]`；`TTP` 只用 3/41/67。三处并集 **65/70**，从未出现 `[0,22,28,42,69]`。
- 只被 `TypePriority` 使用、**没有任何 IAStrat 描述符赋值**的 4 项：`1 ADATSveh`、`17 AtvehRR`、`18 Atvehicl`、`30 ElitInf`（合计 102/1,559 槽位）。它们可能是旧兵种/孤儿；是否永远匹配不到，未经测试（见 TUTP-T3）。
- 只被 IAStrat 使用、不在 `TypePriority` 的：`11 AntishipVehicle`、`19 Barge`、`67 TranspHeli`（67 同时只在 TTP 大量使用）。
- 读法列里几个容易误会的：**40 `GUN_ship`、39 `GUN_AAsh` 都是直升机类别**（不是舰船；详见 §4/§6）；**14 `ArmTk` 的 28 个 IAStrat 单位多为带 CMD_/Cmd/KOPA 等指挥型命名的坦克（按样本推断）**；**63 `SupplyDep` 是 FOB**（46 个 Building_FOB_*），不是补给车。

## 3. 引用与真实消费者

### 3.1 直接引用图：0 入边 / 0 出边

对 126,019 个对象的全部属性递归扫描（包含 `List`、`MapList`、`Map` 内的值和 key，遇到 `T_OBJECTREF` 计边）：**没有任何对象指向 `#125806`**。`#125806` 本身只有 `Values` 的 70 个 `TableString`，**出向 ObjectReference = 0**。所以它在 NDF 引用图里是一个孤立节点。

它没有 `ClassNameForDebug`，不能按名字定位；在 `top_objects` 中（有 1 条 EXPR 注册路径，见 §7）。

### 3.2 三个整数消费者（唯一的数据层连接）

| 对象类.字段 | 覆盖 | 使用统计 | 举例 |
|---|---|---|---|
| `TIAStratModuleDescriptor.TypeForPoolSelection` | 78/78 | 61 个不同值（2..68）；最高频 `53 MLRS`、`56 MultFigh`、`8 AirSup` 各 3 个描述符；未用 `[0,1,17,18,22,28,30,42,69]` | T-34 → `21 CavTank`；ZTZ99A 社区 wsd 写 `51u`（`MBT_lourd`）；Type 85-IIA 写 `52u`（`MBT_moyen`）。 |
| `TPoolElement.TypePriority` | 335/335 | 1,559 槽，62 个不同值（1..68）；长度 1..25（均值 4.65、中位 3，众数 2 占 68 个）；未用 `[0,11,19,22,28,42,67,69]` | 主攻击池 `#120565` 的 `#120692` 以 `[50,52,51,21,66,1,38,...]` 开头；补给池 `[62,13]`。 |
| `TPoolElement.TransportTypePriority` | 155/335 | 429 槽，仅 `3 APC`（140）、`41 IFV`（140）、`67 TranspHeli`（149）；未用其余 67 项 | `#120692` 的 `[41,3,67]`；`#120731` 等约 155 元素携带。 |

### 3.3 间接链：宏 → 池 → 元素 → 索引 ← IAStrat

```text
TSequenceGeneratorDescriptor_Wargame (152 个；GeneratorList 1,054 条 → 163 个不同宏)
  → TMacroActionDescriptor_* (10 类 / 193 个；108 个有非空 PoolModelList；249 条 → 67 个不同 TPoolModel，52 种 tuple)
      → TPoolModel (84 个；ModelList)
          → TPoolElement (335 个；TypePriority 1,559 槽 / TransportTypePriority 429 槽)
              → 整数 0..69  ==  TEnumUnitTypeForPool #125806.Values[70]
                                                   ▲
TUniteAuSolDescriptor / TUniteDescriptor → selector → TIAStratModuleDescriptor (78 个；TypeForPoolSelection)
```

注意：从 `TSequenceGeneratorDescriptor_Wargame` 到 `TPoolElement` 的每一步引用都只到对象（宏/池/元素），**不会到达枚举对象**；`TIAStratModuleDescriptor` 与 `TPoolElement` 也只是共享数字语义。

### 3.4 容易误挂的候选对象（逐项核过）

- **`TPoolModel`**：84 个，只声明 `ModelList`、`PoolType`；没有本类字段/边。`PoolType` 值 2 在 28/84 个池出现（独立谜题，与 0..69 无关）。
- **`TSequenceGeneratorDescriptor_Wargame`**：152 个，只声明 `GeneratorList`、`ForcedFrontlineRatio`、`FrontLineType`；`GeneratorList` 指向宏，三步上游才有池。
- **`TMacroActionDescriptor_*`**：10 类 193 个（Capture 50、Attack 43、Defense 22、AirStrike 19、Wait 17、Test 14、Deploy 13、Supply 10、Reco 4、Harass 1）；108 个有非空 `PoolModelList`；无本类字段。
- **`TStrategicMap*`**：375 类中没有名为 `TStrategicMap` 的类，只有 `TStrategicMapAutoResolveCalculatorDescriptor`、`TStrategicMapZoneManagerDescriptor_MW`、`TStrategicMapEventPopupDescriptor`；都无本类字段，也无 `#125806` 入边。`TypeValueEvaluable` 指向 `TFunctionCall`，不是本枚举。
- **`TIAStratModuleDescriptor` / `TPoolElement`**：没有指向 `#125806` 的引用，只有整数下标（不要把整数等价误写成对象引用）。
- **`TEnumResourceList` #123124 / `TEnumAlertMessageType` #125790**：兄弟枚举单例，各 1 个 Values（3/17 项），不是消费者。

### 3.5 T-34 链（样本）

`Unit_T34_85M #19914` → `IAStratModule` selector `#21184` → `TIAStratModuleDescriptor #34723`：`ComportementIAStrat=3`、`Fuite_IAStrat=-26.0`、`TypeForPoolSelection=21`；`Values[21]="CavTank"`。同一描述符被 **26 个 Unit** 共用（含 AMX-10 RC、BMP-1、Charioteer 等）。全库 **28 个 TPoolElement** 的 `TypePriority` 含 21，分布在 **21 个池**（如 `#120565` 的 `#120692` 第 4 位、`#120586` 的 `#120723` 第 4 位）。T-34 的对象引用闭包是 295 对象/107 类，**不含 `#125806`，也不含 TPoolModel/TPoolElement**。

## 4. 真实取值分布与语义校验

| 消费者 | 有值数 | 槽位数 | 不同索引 | 范围 | 未用索引 |
|---|---:|---:|---:|---|---|
| `TIAStratModuleDescriptor.TypeForPoolSelection` | 78/78 | 78 个描述符 | 61 | 2..68 | 0,1,17,18,22,28,30,42,69 |
| `TPoolElement.TypePriority` | 335/335 | 1,559 | 62 | 1..68 | 0,11,19,22,28,42,67,69 |
| `TPoolElement.TransportTypePriority` | 155/335 | 429 | 3 | 3,41,67 | 除 3/41/67 外全部 |

- `TypePriority` 的高频索引：`5 ATG_AAhe` 69、`49 LightInf` 60、`61 SpecOp` 56、`45 InfAT` 55、`29 ElInfRec` 54、`35 FIST` 53、`47 InfReco` 53、`65 Support` 48、`66 TankDestr` 45、`43 Inf` 43、`39 GUN_AAsh` 42、`44 InfAA` 41。
- `TypePriority` 长度分布：`1:46, 2:68, 3:65, 4:18, 5:37, 6:38, 7:16, 8:3, 9:7, 10:17, 11:8, 13:1, 15:1, 17:4, 23:3, 25:3`；均值 4.65，中位 3。
- **重复索引**（列表是多槽数组不是集合）：`#120770` 中 `49` 重复、`35` 重复；`#121204`、`#121264` 中 `66` 重复。槽位 1,559 比去重后的数多 4。
- **语义校验 1（直升机）**：索引 40 的 IAStrat 描述符 `#43741` 对应 **51 个 TUniteAuSolDescriptor，全部 `UnitMovingType=6`（空中）**：AH-64 Apache、AH-1 Cobra、Mi-24/28、Tiger HAD、A129、UH-1 等；索引 39 的 `#43733` 对应 **14 个，也全部 6**（AH-1W Super Cobra、Ka-50、Tiger HAP 等）。→ `40 GUN_ship` / `39 GUN_AAsh` 是**直升机（gunship）类别，不是舰船**。
- **语义校验 2（ArmTk/FOB/ADATS）**：`14 ArmTk` = 28 个多为 CMD_/Cmd/KOPA 等指挥型命名的坦克样本；`63 SupplyDep` 的描述符 `#47212` 被 **46 个 `Building_FOB_*` 的 TUniteDescriptor** 引用（不是 TUniteAuSolDescriptor，单扫地面单位会误算 0）；`1 ADATSveh` 无任何 IAStrat 描述符赋值，而 `Unit_M113_ADATS #19359` 实际在 `6 Aamiss`。
- 语义上的“池类别”不等于精确车型：`21 CavTank` 覆盖 T-34、AMX-10 RC、BMP-1、Charioteer 等 26 个单位；`6 Aamiss` 是地空导弹（不是空空导弹）；`40/39` 是直升机。用 IAStrat 单位样本理解，而不是只按英文缩写。

## 5. 怎么用 / 怎么改

**把它当只读词表，不要改 `Values`。** 定位方式：class index 373 / object id `#125806` / `core.ndf_explore.py class-objs TEnumUnitTypeForPool`。没有 `ClassNameForDebug`，不能按名字搜到，也不是模块，不能挂进任何模块槽。

读 70 项名称的最小代码：

```python
import sys; sys.path.insert(0, "core")
from ndf_explore import Model
m = Model(); n = m.n
e = m.by_id[125806]
pid, val = e.props[0]                  # prop_id 1994, Values
vals = [n.strings[v.value] for v in val.items]
assert len(vals) == 70 and len(set(vals)) == 70
```

要改 AI 行为，改**消费端的整数**（不是本单例）：

1. **单位侧**：克隆目标单位的 IAStrat selector + `TIAStratModuleDescriptor`，把 `TypeForPoolSelection` 改成同兵种 donor 的索引（0..69，例 21=CavTank、51=MBT_lourd、43=Inf）。共享描述符先克隆：`#34723` 被 26 个单位共用。
2. **池侧**：克隆 `TPoolElement.TypePriority`（及 TPoolElement 所在的 TPoolModel、宏的 PoolModelList），换索引/顺序；`TransportTypePriority` 只填 3/41/67，并按 3 项顺序语义写。共享池先克隆（有的池被 4+ 个宏共用）。
3. **选择值**：本表的 65 个已用索引可优先参考；避开 `[0,22,28,42,69]` 与 4 个无 IAStrat 赋值的 `[1,17,18,30]`（除非在测试里故意探）。按 0 基下标写，不是名称。
4. **校验**：写后检查整数都在 0..69；`TPoolElement.TypePriority` 可非空、长度多数 1–25，`TTP` 只 3/41/67；保存前跑 `check`。
5. **UI**：显示 `idx → Values[idx]`；不要显示成引用边；若工具读不到 NDF 就退化显示数字。
6. **新增类别**：只给 Values 追加/重命名/重排不是可靠扩展方式（运行时是否读取未测，且位置下标会漂移）；新单位先用最近的既有索引/角色，需做实验（TUTP-T1/T5）。

## 6. 坑、误读与纠偏

1. **0 基**：Values[0]=`DEFAULT`、Values[21]=`CavTank`、Values[51]=`MBT_lourd`。三处整数字段都是同一 0 基下标；写 21 不是第 22 个兵种，别按 1 基抄表。
2. **不是单位角色枚举 `TypeUnitValue`**：`TTypeUnitModuleDescriptor.TypeUnitValue`（33 个角色）/ `UnitTypeTokens` / `TDeckConstraints.UnitType` 是另一套体系；社区文档 WEAPON_TARGET_SYSTEM.md:212 明确警告不能把本表当角色注册表。不要拿本类索引去填 TypeUnitValue/AcknowUnitType。
3. **不要跟 `PoolType` 混**：`TPoolModel.PoolType`（28/84 有值，全为 2）与 `TMacroActionDescriptor_*.PoolType`（39/193，值 1/11–13/31–34/61/81–82）是另外的独立整数字段，不是本枚举的下标；本类没有 PoolType 属性。
4. **没有 ObjectReference 入边/出边**：所有连接都是数值约定；克隆 #125806 或把它挂进 ObjectReference 字段不会让任何消费者改读它。编辑器里想“链接类型表”需在消费端 UI 里做整数映射，而不是加引用。
5. **没有 ClassNameForDebug / ControllerName / _ShortDatabaseName**：不能按名字搜索或当模块挂载；按 class index 373 / object id 125806 定位。`Core.ndf_explore.py class-objs TEnumUnitTypeForPool` 可得唯一 #125806。
6. **EXPR 导出名有误导性**：#125806 的唯一导出路径是 `Char/NotDefined/SecondBattalionCohesion/WeaponDescriptor_Unit_T62_obr_1975`，但它是枚举对象而非武器描述符（NDF 中没有 TWeaponDescriptor 类；兄弟枚举也有 ogg/武器名导出）。不要把该名字当作它与 T-62/武器相关的证据。
7. **语义纠偏（影响旧档）**：`GUN_ship`(40) 与 `GUN_AAsh`(39) 是直升机类别（40 的 51 个 IAStrat 单位、39 的 14 个全部 UnitMovingType=6，代表 AH-64/AH-1/A129/Mi-24/Mi-28/Tiger；缺省池出现 40 的 27 次、PoolType=2 池出现 1 次（39 的两侧是 38/4））。旧 `TPoolModel.md §6` 把它们计入 15 个“舰船类标签”，应按直升机类别修正后重算占比（按只移除 39/40 两列粗算：PoolType=2 169/174=97.1%，缺省 15/1,315=1.1%；2≈Marine 的结论不变，但旧 174/179 与 80/1380 两个数会变）。本档只写了自己的两个文件，请 lead 同步他档。
8. **4 个只被 TypePriority 使用的孤儿索引**：1 ADATSveh、17 AtvehRR、18 Atvehicl、30 ElitInf 在 78 个 TIAStrat 描述符里没有赋值（合计 102/1,559 槽）；ADATS 单位 #19359 实际是 6=Aamiss。若引擎只按此字段精确匹配，这些槽将选不到；机制未测，编辑时先避开或做 TUTP-T3。
9. **5 个从未使用的索引**：[0,22,28,42,69] = DEFAULT、Cluster、DEPR、InSupSqd、squadAT。0 很可能是哨兵/缺省；不要自由填这些值，除非明确做实验。
10. **TranspHeli 的特殊情况**：67 只出现在 `TransportTypePriority`（149 次）和 1 个 IAStrat 描述符，`TypePriority` 里 0 次；3 APC / 41 IFV 既有 140 次 TTP 也少量进 TypePriority。TTP 是运输偏好表，不等同于要采购的单位类型表，别把 67 塞进 TypePriority 期望买运输直升机。
11. **`SupplyDep`(63) 是 FOB**：其 1 个 IAStrat 描述符 #47212 被 46 个 `Building_FOB_*` 的 TUniteDescriptor 引用，不是 TUniteAuSolDescriptor；只扫单位会误报“0 个单位/未使用”。
12. **标签只负责“池类别”，不是精确车型**：`ArmTk`(14) 的 28 个样本多为带 CMD_/Cmd/KOPA 指挥后缀的坦克（CMD_AMX30B、Unit_T72M1K_CZ 等；按样本推断为指挥坦克类）；`Aamiss`(6) 是地空导弹（不是空空）；`CavTank`(21) 覆盖 T-34、AMX-10 RC、BMP-1 等 26 个单位；40/39 是直升机类别。用 IAStrat 样本理解，不要只看英文缩写。
13. **顺序有含义，别重排/删除/插入**：0 固定占位，1..69 按 ASCII 排；三处整数字段直接是位置下标，任何重排/删除会让所有计数语义错位；70 项全部唯一、无重复。
14. **TypePriority 不是集合**：3 个元素有重复索引（#120770 重复 49、35；#121204/#121264 重复 66），按槽位计数 1,559 比按去重计数多 4；改池时不要当作 set 去重导致布局变化（是否无害未测）。
15. **它是全局共享只读词表**：无上下文对象；跨所有宏/单位共享。改它（若可行）会波及 78 个 IAStrat 描述符→4,454 条模块引用、335 个 TPoolElement 的 1,559+429 个槽位，永远先克隆消费端整数对象，不要改单例 Values。

**重点纠偏摘要**：旧 [TPoolModel.md](TPoolModel.md) §6 把 `GUN_ship`(40) 与 `GUN_AAsh`(39) 计进 15 个“舰船类标签”。按 78 个 IAStrat 描述符的全量映射，40 的 51 个单位、39 的 14 个单位全部 `UnitMovingType=6`（直升机，型号见 §4）；`GUN_ship`=gunship，不是水面军舰。只移除 39/40 两列粗算后，`PoolType=2` 为 **169/174（97.1%）**、缺省为 **15/1,315（1.1%）**，旧 174/179 与 80/1380 应重算；“2≈Marine”的结论方向不变。本子 Agent 只写本类两文件，请 lead 同步修正 TPoolModel/相关汇总。另一条新发现是 §7 的 EXPR 误导路径（旧档未提）。

## 7. 证据、RTTI、EXE 与 EXPR

- **全量重算（只读）**：`data/ndf/everything.ndfbin` 1,578,004 B / SHA-256 `6b829a65…dc2c8` / 126,019 对象、375 类、1,996 声明属性、30,362 字符串；`TEnumUnitTypeForPool` class_id 373、1 个实例 `#125806`、仅 1 个属性 `Values`（prop 1994，List[T_TABLESTRING]×70，70 唯一）。
- **引用**：126,019 对象递归扫描 0 条入边；`#125806` 出向 0；无任何 ObjectReference 字段类型为本类。
- **计数**：三处消费者与 `TPoolElement.json › type_priority_enum_table`、`TIAStratModuleDescriptor.json › type_for_pool_enum` 逐项完全一致；旧 bigmek `class_schema_all.json` 记 `objects=1 / property_count=1 / Values List`；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md):623 和 [05-identity-logic.md](../05-identity-logic.md):182–196 交叉一致。
- **RTTI**：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt):11979–11980 是 `TEnumUnitTypeForPool@IA@Eugen` 与 `TSingleton<…>@Meta@Eugen`；11981–11982 是 TPoolElement/TPoolModel；12105–12106 是 evector traits。
- **EXE 字符串**：`data/orig/WarGame3.exe.orig`（30,103,040 B）中 `TEnumUnitTypeForPool` 3 次（普通名串 + 两条 RTTI）；`TypeForPoolSelection` 1 次、`TypePriority` 2 次。NUL 整词统计下，70 个表值有 66 个 0 命中；`Commando`/`MLRS`/`SEAD`/`Support` 各 1 次但在别处上下文（战术/地图/弹药/牌组），不能当本枚举名证据；特征名 `GUN_AAsh`/`GUN_ship`/`ADATSveh` 均 0。EXE 里没有可定位的消费者函数。
- **EXPR 意外发现**：`#125806` 在 `top_objects`；`EXPR` 树 15,874 条路径/15,874 个不同 oid，全在 `Char/NotDefined/SecondBattalionCohesion/` 下；唯一命中 `oid=125806` 的路径是 `Char/NotDefined/SecondBattalionCohesion/WeaponDescriptor_Unit_T62_obr_1975`。同子树大量 AI 对象也以 `WeaponDescriptor_Unit_*` 命名（如 `TSequenceGeneratorDescriptor_Wargame #121039` → `MI_8T_Fin`），而 NDF 里没有 `TWeaponDescriptor` 类；兄弟枚举 123124→ogg 路径、125790→武器名路径，同样类型不符。**EXPR 是注册路径，不是类型声明/语义关系/对象引用证据。**
- **交叉检查**：schema_reference 的 objects=1；T-34 链（`#19914→#21184→#34723`）、28 元素/21 池含 21、152/1054/163、193/108/249/67/52、84/335 均为本轮重算或与已验收深档一致。

## 8. 来源与查过的社区资料

- [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2（本档字段规范）
- [data/reports/schema_reference.json](../../../data/reports/schema_reference.json) › `TEnumUnitTypeForPool`（line 29932）；[schema_classes.json](../../../data/reports/schema_classes.json):96
- [docs/modules/deep/TPoolElement.md](TPoolElement.md) §4（126–209 行：70 项全表与口径）；[TPoolElement.json](../../../data/modules/deep/TPoolElement.json) › `type_priority_enum_table`
- [docs/modules/deep/TIAStratModuleDescriptor.md](TIAStratModuleDescriptor.md) §5（141–241 行）；[TIAStratModuleDescriptor.json](../../../data/modules/deep/TIAStratModuleDescriptor.json) › `type_for_pool_enum`
- [docs/modules/deep/TPoolModel.md](TPoolModel.md) §1–§2、§6；[TMacroActionDescriptor_Attack.md](TMacroActionDescriptor_Attack.md)、[AirStrike.md](TMacroActionDescriptor_AirStrike.md)、[Supply.md](TMacroActionDescriptor_Supply.md)、[Reco.md](TMacroActionDescriptor_Reco.md)、[Capture.md](TMacroActionDescriptor_Capture.md)
- [docs/NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §4.4（296–339 行：`TypeUnitValue` 角色枚举不是本类）；[docs/UNIT_SCHEMA.md](../../UNIT_SCHEMA.md):623；[docs/modules/05-identity-logic.md](../05-identity-logic.md):182–196（旧浅档只在 TIAStrat 处出现 TypeForPoolSelection）
- [archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md](../../../archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md):212（唯一提到本类的社区文档：“另一个用于 Pool 语境的列表”）
- rd_mod 单位源保留字段数值：[XJU9_ZTQ15_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTQ15_CHI.unit.wsd)（21u）、[XJU9_ZTZ_99A_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd)（51u）、[Type_85_IIA_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd)（52u）、[XJU9_KJ2000_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_KJ2000_CHI.unit.wsd)（56u）；这些源没有枚举表
- [archive/shelved/reverse_engineering/re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt):11979–11982；[archive/shelved/bigmek_data/schema/class_schema_all.json](../../../archive/shelved/bigmek_data/schema/class_schema_all.json) › `TEnumUnitTypeForPool`
- 查过但无结果：`archive/research/WGRD-Mod-Toolkit-src`（parameters）对 `TEnumUnitTypeForPool` / `TypeForPoolSelection` / `TypePriority` / `PoolModel` 均 0 命中；rd_mod docs 只有上面 1 处；`web_search` 2026-12-22 的三条查询（`"TEnumUnitTypeForPool"`、`"TypeForPoolSelection" Wargame Red Dragon`、`Wargame Red Dragon AI pool TypePriority TypeForPoolSelection`）没有直接资料（只返回一般页面/无关结果）。

## 9. 实验规格（全部 `not_run`）

### `TUTP-T1-values-label-rename` — `not_run`

- **怎么做**：在备份/临时副本中只改 Values[21] 的字符串 `CavTank` → `ZZ_CavTank`（不动任何整数）；载入并跑同一 AI 遭遇战场景，观察能否只读加载/存档、AI 采购是否变化、日志/工具显示哪个名称。
- **状态/判读**：not_run —— 子 Agent 不启动游戏。判读：若只改显示名且行为完全不变，Values 主要供显示/调试；若加载/存档失败或玩法改变，则引擎在运行期按字符串读取该表。

### `TUTP-T2-t34-pool-index-swap` — `not_run`

- **怎么做**：克隆 T-34 的 selector #21184 与 TIAStratModuleDescriptor #34723，把克隆的 TypeForPoolSelection 从 21(CavTank) 改为 43(Inf) 或 59(Recon)（用对应 donor 校验），只让原版 T-34 使用克隆；比较 AI 是否把它当步兵/侦察采购。对照：原版 21。
- **状态/判读**：not_run —— 子 Agent 不启动游戏。判读：若采购/角色随 21→43 改变，证实 0 基索引与 TypePriority 同一词表；若完全不变，说明此字段不是直接判定键或另有约束。

### `TUTP-T3-orphan-index-1-vs-6` — `not_run`

- **怎么做**：克隆一个 Attack 主池元素（如 #120692），分别写 TypePriority=[1]（ADATSveh，无 IAStrat 描述符赋值）、[6]（Aamiss，有赋值）与 [1,6]；用同一 Attack 宏的克隆跑固定种子遭遇战，记录是否采购 M113 ADATS（#19359，现属 6=Aamiss）。
- **状态/判读**：not_run —— 子 Agent 不启动游戏。判读：若 [6] 能选到 ADATS 而 [1] 永远不选，则只按该字段精确匹配时 1/17/18/30 是“孤儿请求”；若 [1] 也能选，则引擎另有回退/宽匹配规则。

### `TUTP-T4-gunship-index-40` — `not_run`

- **怎么做**：克隆一个空军/陆战池，令某元素 TypePriority 只含 40（GUN_ship）；另一份只含 10（AntishipHelicopter）；选 AirStrike/Attack 宏各一，观察被采购的机型。对照：40 的 IAStrat 描述符 #43741 的 51 个单位全部直升机且 UnitMovingType=6；10 的描述符 #43896 是反舰直升机。
- **状态/判读**：not_run —— 子 Agent 不启动游戏。判读：若 40 只买到 AH-64/AH-1/Mi-24 等武装直升机且不买舰船，证实 40=gunship 直升机类别；若买到舰船或什么都不买，则可能还有地图/池类型门控或并非如此解释。

### `TUTP-T5-append-index-70` — `not_run`

- **怎么做**：在临时副本给 Values 追加第 71 项 `TEST_NewType`（index 70）；克隆一个 TIAStrat 描述符把 TypeForPoolSelection 写 70、克隆一个池元素把 TypePriority 写 [70]，跑载入+遭遇战；对照组只做 Values 追加、不引用 70。
- **状态/判读**：not_run —— 子 Agent 不启动游戏。判读：若载入/存档拒绝或崩溃，枚举成员是编译期封闭集合；若可跑且能匹配克隆单位，说明可由数据开新类别（还需进一步验证）。

### `TUTP-T6-transport-index-crosscheck` — `not_run`

- **怎么做**：克隆一个带 TransportTypePriority 的元素（如 #120731 原 [41,3,67]），改三份克隆为 [3,41,67]、[67,41,3] 与 [40,41,3]；观察运输载具的分配顺序与非法 40 的行为。
- **状态/判读**：not_run —— 子 Agent 不启动游戏。判读：若顺序改变运输分配，则 TTP 与 TypePriority 共用同一枚举索引且有顺序语义；若 40 在 TTP 被忽略/回退，则 TransportTypePriority 只接受 3/41/67。

## 10. 不确定项（open_questions）

- 引擎里哪个函数真正消费 `TEnumUnitTypeForPool`？RTTI 只有 TProductionChooser/TTransportAssigner/TIAStratEngine 等邻近符号，没有函数级证据说明它按 Values 的哪一项匹配、是否只做调试显示。
- `Values` 的字符串在运行时是否被读取？只改标签（TUTP-T1）会不会影响加载、显示或匹配？如果是纯显示，它是否只作为 NDF 调试名。
- 枚举是否可扩展：给 Values 追加第 71 项并写索引 70（TUTP-T5）能否被引擎/存档接受，还是编译期枚举封闭、忽略或崩溃？
- 为什么 `1 ADATSveh`、`17 AtvehRR`、`18 Atvehicl`、`30 ElitInf` 只出现在 TypePriority（102/1,559 槽），没有任何 TIAStrat 描述符赋值？它们是旧版本遗留、AI 运行时另行分类，还是这些请求永远匹配不到（TUTP-T3）？
- 从未使用的 `22 Cluster`、`28 DEPR`、`42 InSupSqd`、`69 squadAT` 的原始含义/保留原因是什么？0 DEFAULT 的正式语义是什么？
- `ArmTk`、`AtvehRR`、`Atvehicl`、`FIST`、`GUN_AAsh`、`CostalSupport_artillerie`、`ComaHeli` 等缩写的官方展开/精确定义是什么？本档的读法只基于字面+IAStrat 样本。
- `GUN_ship`(40) 在官方原始枚举里是 gunship（武装直升机）吗？数据强烈支持（51 个全部 UnitMovingType=6 直升机），但“gunship vs gun ship”的词源只能猜；需 TUTP-T4 运行时确认并同步修正旧档 navy_label_set。
- EXPR 路径 `.../WeaponDescriptor_Unit_T62_obr_1975` 为何指向枚举 #125806？是导出注册表的遗留/打包错位，还是与 T-62 有任何隐藏联系？所有 15,874 条 EXPR 都在 `Char/NotDefined/SecondBattalionCohesion` 下且很多名不副实，暂时不能当语义。
- TypePriority 的“顺序=优先级”、Price/Nb、Required/FixedNb 的精确匹配/购买算法不属于本类，但本类的索引语义依赖它；见 TPoolElement TPE-T1…T8 实验（同样未运行）。
- 本表索引是否与 `TTypeUnitModuleDescriptor.TypeUnitValue`、`TScannerConfigurationDescriptor.UnitType`、`AcknowUnitType` 的数值/分组有稳定映射？目前只看到数值巧合，社区文档明确叫不要混；若要做 UI 中文名，是否能建立一份受审的交叉表？
- TPoolModel.PoolType=2 是否与 Marine 分类相关（TPM-T1）与本类无关；但 28 个 2 池的 91 个元素里仍出现 40 GUN_ship ×1、39 GUN_AAsh ×4，它们不是海军类别——旧统计如何处理？

---

本档只写 `data/modules/deep/TEnumUnitTypeForPool.json` 与 `docs/modules/deep/TEnumUnitTypeForPool.md`；未改其它文件、未启动游戏、未改 NDF。
