# TPoolModel · AI 生产池模型（战略 AI 宏动作的兵种池容器）

> 状态 **needs_test** · 置信度 **推测**
> 结构 / 计数 / 引用 / EXPR 命名 / EXE 注册：**确定**（2026-12-21 对 `data/ndf/everything.ndfbin` 只读全量重算）；运行时语义（`PoolType` 的枚举名与是否门控、列表顺序、多池如何合并）：**未测**，只在 `tests` 写规格。
> 上游/平行深档：[TPoolElement](TPoolElement.md)（槽位内容）、[TEugBListPBaseClass](TEugBListPBaseClass.md)（62 个 pool wrapper）、[TIAStratModuleDescriptor](TIAStratModuleDescriptor.md)（`TypeForPoolSelection` 70 项）、[TIAGeneralStrategyTransition](TIAGeneralStrategyTransition.md)（generator 可达性）。

## 一句话

**TPoolModel 是战略 AI 宏动作引用的「兵种池容器」：84 个池，每个池的 `ModelList` 挂 1–11 个 `TPoolElement`（共 335 个，每个元素恰 1 个父池），`PoolType` 只在 28 个海上池写 2；它不引用任何具体单位，也没有 `ControllerName`/数值字段，不是单位模块——T-34 的 295 对象闭包里 0 命中。**

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / 位置 | `TPoolModel`，class index **346**（375 类之一）；按实例数排 **73/375** |
| 声明属性（全部） | **2 个**：`ModelList`（prop id 1892，List，**84/84**）、`PoolType`（prop id 1893，Int32，**28/84**） |
| 实例 | **84**；id **120563–121275**（39 段连续、中间缺 629 个 id）；**84/84 TOPO 顶层** |
| 名字 | 无 `ClassNameForDebug` / `_ShortDatabaseName` / 普通字符串；**84/84 有唯一 EXPR 导出名** `$/GFX/Everything/PoolModel_*`（82 个 `PoolModel_` + 2 个 `PoolModelList_` 前缀） |
| 出边 | `ModelList` → **335** 条 ObjectReference → **335 个 TPoolElement**（class index 350），335 个互不相同，每元素恰 **1** 个父；无其它出边 |
| 入边 | **356** 条 = **249** 条 8 个 `TMacroActionDescriptor_*.PoolModelList`（108 宏 / 67 池 / 52 tuple）+ **107** 条 `TEugBListPBaseClass.Value`（62 wrapper / 78 池） |
| 覆盖 | 78/84 个池被宏或 wrapper 引用；**6 个池完全无入边**（34 个元素）；**17 个池没有宏引用**（= 6 无入边 + 11 只被 wrapper 包，共 72 个元素） |
| `PoolType` | 仅值 **2**（28 个池 / 91 个元素：83 条宏引用 + 40 条 wrapper 引用）；**56 个缺省**（67%）/ 244 个元素；无 0/1/3 |
| 二跳 | 152 个 `TSequenceGeneratorDescriptor_Wargame` / 1,054 条 `GeneratorList` / 163 个不同宏；**86/108** 带池宏在 generator 里（141/152 个 generator 含带池宏）；按「任意 generator 引用」**64/67** 个宏池可达 |
| T-34 | 闭包 **295** 对象 / 107 类，**TPoolModel=0、TPoolElement=0**；只按整数 `TypeForPoolSelection=21` 与 28 个元素（21 个池）的 `TypePriority` 相交 |
| EXE | 属性注册 VA **0x1074480**；`WarGame3.exe` SHA-256 `FE70…ECDE`；只读 strings+capstone，未启动游戏 |
| 数据指纹 | `everything.ndfbin` 1,578,004 B；SHA-256 `6b829a65…9dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 15,874 条 EXPR 路径 |

**最容易记错的数**：**84** 是池数、**335** 是元素数、**249** 是宏 `PoolModelList` 引用数（**108** 个宏里）、**107** 是 wrapper `Value` 引用数（**62** 个 wrapper）、**356** 是总入边但只覆盖 **78** 个池（**6** 个全无入边）；**67** 是被宏用的池、**52** 是宏 tuple 种数、**60** 是 wrapper tuple 种数；**86** 是「带池且在 generator 里」的宏数（不是池数，池是 **64**）；**152** 是 generator 数、**1,054** 是 `GeneratorList` 引用、**163** 是被它引到的宏。

## 2. 它做什么（机制 + 证据链）

```text
TSequenceGeneratorDescriptor_Wargame.GeneratorList   152 个 / 1,054 条 → 163 个不同宏
  └─ TMacroActionDescriptor_*.PoolModelList            108 个宏 / 249 条 → 67 个池 / 52 种 tuple
       └─ TPoolModel (84; ModelList 1–11; PoolType = 缺省或 2)
            └─ TPoolElement (335; 共 6 个字段)           TypePriority / Price / Nb / Required / FixedNb / TransportTypePriority
                 └─ 整数索引对齐 TEnumUnitTypeForPool #125806（70 项）↔ TIAStratModuleDescriptor.TypeForPoolSelection
```

- **不是单位模块**：没有 `ControllerName`、`Selection`、`InitialFlagSet`、`_ShortDatabaseName` 或任何单位字段。`Unit_T34_85M #19914` 的 ObjectReference BFS 闭包（295 对象 / 107 类）里没有本类也没有 TPoolElement；`data/editor/project.json` 同样 0 命中。它只能从 AI 宏的 `PoolModelList` 或 `TEugBListPBaseClass.Value` 走到，属于**战略 AI（IAStrat）表**，不是 `/unit` 的模块。
- **数据链（已核实）**：`TSequenceGeneratorDescriptor_Wargame.GeneratorList` → `TMacroActionDescriptor_*.PoolModelList` → `TPoolModel` → `ModelList` → `TPoolElement`。`TMacroActionDescriptor_*` 是 10 个类的 193 个对象，其中 8 个类（Attack/Capture/Defense/AirStrike/Deploy/Supply/Harass/Reco）共 108 个对象写了 `PoolModelList`；`PoolModelList` 是**内联的 `List<ObjectReference→TPoolModel>`**（不是指向 wrapper 的列表）。
- **推断的引擎用途（推测，无源码/未实测）**：AI 执行一个宏动作时，把该宏 `PoolModelList` 中每个池的 `ModelList` 当成要凑的「兵种成分表」——每个 `TPoolElement` 给类型优先级、价格档、件数、必选/固定数量、运输偏好；AI 再按自己 deck 里 `TIAStratModuleDescriptor.TypeForPoolSelection` 的分类去选单位。一个宏可带 **1–6 个池**（1 项 41、2 项 44、3 项 2、4 项 6、6 项 15），最典型是「陆池 + 海上池」成对：主防御 `[120565 defense_blindee, 120566 Defense_Marine]`、主 Capture `[120563,120564]`、Supply `[120567,120568]`、Deploy `[120575,120576]`；主 Attack 的 13 宏 tuple 是 5 个陆战池 `ATK01–05` + 1 个海攻池 `Attaque_Marine`（`[120586..120591]`）。这些名字、成对结构、以及 `PoolType=2` 的舰船类含量是主要依据。
- **弱旁证（EXE 名串，非消费者）**：EXE 有 `TEnumUnitTypeForPool`、`RatioMargeForUnitSelectionInPool`、`TProductionChooser`、`TTransportAssigner` 等 RTTI/字符串；`TEnumUnitTypeForPool #125806` 的 70 项 Values 与 `TPoolElement.TypePriority` 同值同域（由 [TPoolElement](TPoolElement.md) 档与本次重算互证）。这支持「池 → 生产/运输选择」的解释，但没有函数级证据。
- **置信度说明**：类结构、84 实例、335 边、249/107 入边、覆盖/共享、EXPR 名、EXE 注册全部是**确定**；「用于给 AI 凑某宏的兵种成分」「2≈海军」是**推测**；确切算法/枚举名在 `open_questions`。

## 3. 两个 NDF 声明属性

`PROP` 里 class index 346 只声明两条：1892 `ModelList`、1893 `PoolType`。实例属性签名：`{ModelList}` ×56 + `{ModelList, PoolType}` ×28；没有其它 prop，没有 Bool 隐藏属性，没有字符串。

### 3.1 `ModelList`（List<ObjectReference→TPoolElement>；prop 1892；84/84）

- 值类型：NDF `T_LIST (0x11)`，每项是 `T_OBJECTREF (0xBBBBBBBB)`，`value = (target object id, target class index)`；335/335 的 class index = **350**（`TPoolElement`）。
- 84 个池全有、全部非空；总 **335** 条、**335** 个不同元素，等价于**全库 335 个 TPoolElement 全部覆盖**；每个元素父数 = 1；无重复 id。
- 长度 1–11，平均 **3.99**、中位 **3**：

| 长度 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 池数 | 17 | 17 | 13 | 2 | 8 | 9 | 7 | 8 | 1 | 1 | 1 |

- 最长 11：#120623 `PoolModel_ATK01_2KW`。主攻 #120586=8、主防 #120565=6、#120566=7、空袭 #120722=2、#120967 ATK06=8。
- **含义**：池的槽位表。每个元素才带 `TypePriority`（0 基 `TEnumUnitTypeForPool` 索引的有序类型偏好表）、`Price`/`Nb`/`Required`/`FixedNb`/`TransportTypePriority`；本类自身没有数值逻辑，全部委托给 `TPoolElement`。
- **改法**：增/删槽位 = 改这个内联列表；每项第二 u32 必须写 350。克隆池时若沿用原元素引用，池是新的但元素还共享；要独占改元素字段必须同时克隆 `TPoolElement`。原版无重复/无空表；`ModelList` 顺序是否有语义未测（TPM-T2）。84/84 个池是 TOPO 顶层；335 个元素全不是顶层。

### 3.2 `PoolType`（Int32；prop 1893；28/84）

- 值类型 `T_INT32 (0x02)`；全库有值的 **28/84** 全是 **2**，其余 **56/84 完全不写**（fill 33.3%）。**从未出现 0/1/3**。
- **含义（推断，证据强）**：≈ **Marine / 海上（海军）池**。
  - 28 个有值池中 **26 个**的 EXPR 导出名含 `Marine`（另有 2 个无 Marine 名的 `120638`/`120827` 内容全是舰船）；
  - PoolType=2 的 91 个元素的 `TypePriority` 共 **179** 次出现，其中 **174 次（97.2%）** 是舰船类枚举（FlagShip/EscortBoat/…），而 56 个缺省池的 1,380 次里只有 **80 次（5.8%）** 是舰船类；
  - 它们和缺省陆池成对出现在同一宏的 `PoolModelList`（陆 + 海）。
  - 更细表见 §6。
- 例外（证明它**不是硬性海军过滤**）：`120615 Reco_Marine_Skirmish`、`120907 Airstrike_Marine_Skirmish` 名字带 Marine 却**没有** PoolType；`120638 Raid_defensecote_2KW1`、`120827 attaque_Attaque_fat_2KW1` 没 Marine 名却有 2；2 池内还夹 `ATG_AAhe`（4 元素）与 `Supply`（1 元素）。
- **不要与同名 `TMacroActionDescriptor_*.PoolType` 混**——那个是另一字段，值域 1/11–13/31–34/61/81–82，分布在 39 个**没有** PoolModelList 的宏上：

| 类 | 有 PoolType 的对象 / 总对象 | 值分布 | 同时有 PoolModelList |
|---|---:|---|---:|
| `TMacroActionDescriptor_Capture` | 14 / 50 | 31:5, 32:4, 33:4, 34:1 | 0 |
| `TMacroActionDescriptor_Attack` | 12 / 43 | 11:4, 12:5, 13:3 | 0 |
| `TMacroActionDescriptor_Defense` | 6 / 22 | 11:2, 12:2, 13:2 | 0 |
| `TMacroActionDescriptor_Deploy` | 3 / 13 | 1:3 | 0 |
| `TMacroActionDescriptor_Supply` | 2 / 10 | 61:2 | 0 |
| `TMacroActionDescriptor_AirStrike` | 2 / 19 | 81:1, 82:1 | 0 |
| **`TPoolModel`** | **28 / 84** | **2:28** | — |

  `Reco`、`Harass`、`Wait`、`Test` 没有这个字段。两边从未同时出现，说明不是同一枚举的两个层次。
- **改法**：要新「海池」时照有 2 的 donor 写 2（如 `120591 Attaque_Marine`、`120573 NeutralCaptureMarine`、`120566 Defense_Marine`）；陆/通用池按原版省略，别写 0/1。缺省的官方语义（推测 0 或 1=通用/陆地）、2 是否被引擎当地图门控，都需 TPM-T1。

### 3.3 EXE 里的注册（只读，确定）

- `WarGame3.exe`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）。RTTI：`re_rtti.txt:11982` `TPoolModel@IAStrat@IA@Eugen`；`:11918–11929` `evector<refptr<TPoolModel>>` 的 `TPropertyTraits`/`TTypedPropertyTraitsList`；`:12105–12106` `TPropertyFastAndDumbReadWriteField<evector<refptr<TPoolModel>>>`（与 `PoolModelList` 的 vector 语义一致）。
- 用 capstone 反汇编 **VA 0x1074480**（TPoolModel 的属性注册）：`mov esi,[0x2058d00]`；`push 0xc / push 0 / push 0x19f53ec("ModelList") → call 0xff9eb0`（list 属性 traits）→ add；`push 0x1c / push 0 / push 0x19f5198("PoolType") → call 0xffa430`（enum 属性 traits）→ add。与 NDF 的 2 个属性一一对应；`PoolType` 是以 enum 字段注册的。
- **没有**找到消费者函数/枚举名：EXE 里 `PoolType` ASCII 仅 1 次；`TPoolType`/`EPoolType`/`PoolType@`/`TEnumPool`/`MarinePool` 均 0 命中。`TPoolModel` 16 次、`TPoolElement` 16 次、`PoolModelList` 1 次、`ModelList` 2 次、`RatioMargeForUnitSelectionInPool` 1 次。`PoolType=2` 的官方名字查不到。
- **没有**别的运行时注册字段（只注册了 2 个属性）；是否有基类/vtable 运行时字段未知（未做函数级数据流）。

### 3.4 本类没有的字段

无 `ControllerName` / `InitStage` / `Selection` / `Default` / `_ShortDatabaseName` / `ClassNameForDebug` / 单位引用 / 字符串。`TPoolElement` 的 EXE-only `IgnoredInRating` **不属于** TPoolModel，别往这里加。

## 4. 84 个实例：id、命名、大小、重复

### 4.1 id / TOPO / EXPR

- 84 个 id：**120563–121275**；连续段 **39** 个，段内跨 713 个 id，**缺 629** 个（中间是 TPoolElement 335、宏、generator、condition、transition 等）。**不要按 id 区间遍历**，用 `class_id==346` 过滤。
- **84/84 是 TOPO 顶层对象**（与 TPoolElement 0/335 相反）。克隆工具若把新的 TPoolElement 放进 TOPO 就错了。
- **EXPR 名**：84/84 各有一条唯一导出路径 `$/GFX/Everything/<name>`（全树 15,874 条路径，全部唯一）。82 个 `PoolModel_*`，2 个 `PoolModelList_*`（#120638 `PoolModelList_Raid_defensecote_2KW1`、#120827 `PoolModelList_attaque_Attaque_fat_2KW1`）。名字是当前认池的最好入口（完整见附录 A）。`TPoolElement` 则是 0 条导出。

### 4.2 大小与 Σ Price×Nb

- 长度直方图见 §3.1；均值 3.99、中位 3。PoolType=2 的 28 池均值 3.25（91 元素；1:9,2:2,3:9,4:2,6:1,7:3,8:2），缺省 56 池均值 4.36（244 元素）。
- 逐池 `Σ Price×Nb`（仅对元素求和，非本类字段）：**30–2010，中位 325**。#120565=625、#120566=1180、#120586=680、#120590=875、#120591=1180、#120967=2010、#120623=1050。`#120661 LightCapture Σ=100` 恰等于引用它的 `Capture #120521.CaptureMinPoolValue=100.0`（相关，不代表算法，TPM-T7）。
- 宏引用次数直方图：0:17, 1:27, 2:9, 3:10, 4:5, 5:7, 9:1, 11:2, 13:1, 15:5；wrapper 次数：0:6,1:56,2:16,3:5,4:1；总入边：0:6,1:10,2:27,3:5,4:12,5:4,6:6,7:2,8:3,12:3,14:1,17:5。
- 最热：`#120586–120590` 各被 15 个宏用（+2 wrapper=17 条入边，5 个池都是 17）；`#120591` 13；`#120565/#120566` 11；`#120573` 9。wrapper 最多的是 `#120568`（4 个）、`#120573`（3 个）。

### 4.3 内容重复（84 池 → 71 种内容签名）

按「元素顺序 + 六字段（Required/Price/Nb/FixedNb/TypePriority/TransportTypePriority）」做签名：**71 种、13 个冗余副本、10 个重复组、23 个池参与**。原版对内容相同的池**不合并**（宏/wrapper 各自引用不同 id）。

| 份数 | 完全同内容的池（导出名） |
|---:|---|
| 4 | 120567 `NeutralSupply`, 120602 `NeutralSupply_T_BvD`, 120976 `DefSupply`, 121251 `NeutralSupply_T_2KW` |
| 3 | 120568 `Ravitaillement_Marine`, 120603 `Ravitaillement_Marine_T_BvD`, 121253 `Ravitaillement_Marine_T_2KW` |
| 2 | 120596 `Attaque_Marine_BvD`, 121239 `Attaque_Marine_2KW` |
| 2 | 120600 `NeutralCapture_T_BvD`, 121208 `NeutralCapture_T_2KW` |
| 2 | 120601 `Deployment_BvD`, 121248 `Deployment_2KW` |
| 2 | 120626 `ATK04_2KW`, 120805 `ATK04_BvD` |
| 2 | 120627 `NeutralReco`, 120629 `BackupReco` |
| 2 | 120800 `ATKCapture_T_BvD`, 121222 `ATKCapture_T_2KW` |
| 2 | 121191 `ATKAirstrike_M_2KW`, 121194 `AirStrikeDef_M_2KW` |
| 2 | 121228 `Capture_Marine_T_2KW`, 121268 `Capture_Marine_T_BvD` |

改其中一个不影响其它；选模板时可互相当 donor（注意变体名后缀 `_BvD`、`_2KW`、`_T_`、`_Marine`、`_CN` 等是场景/阵营变体）。

### 4.4 命名族（认池用）

- **陆战主攻**：`PoolModel_ATK01..05`（120586–120590）+ 变体 `ATK01..04_2KW`（120623–120626）、`ATK01..05_BvD`（120802–120805、121259 无入边）；`ATK06`（120967 无入边）、`ATK05_2KW`（121197 无入边）。
- **海攻/海防**：`Attaque_Marine`（120591）、`Defense_Marine`（120566）、`Attaque_Marine_BvD`（120596）、`Attaque_Marine_CN1`（120612）、`attaque_marine_CN1` 等；名字带 `Marine` 的共 28 个池（26 个写 2）。
- **Capture**：`Capture_Statique_Infanterie_export`（120563）、`Capture_Marine`（120564）、`DefCapture`/`DefCapture_T_BvD`、`NeutralCapture`、`ATKCapture`、`LightCapture` 等；海版 `NeutralCaptureMarine`（120573）、`Capture_Marine_CN1`（120611）等。
- **空袭**：`ATKAirstrike`（120592）、`DefAirstrike`（120653）、`NeutralAirstrike`（120722）、`ATKAirstrike_M_BvD`、`ATKAirstrike_T_BvD/T_2KW`、`AirStrikeDef_T_2KW`、`Airstrike_Marine_Skirmish`（120907）等。
- **补给/回收/展开**：`NeutralSupply`（120567）、`Ravitaillement_Marine`（120568）、`DefSupply`/`ATKSupply`、`NeutralReco`（120627）、`MarineReco`（120628）、`BackupReco`（120629）、`Deployment`（120575）、`Deployment_Marine`（120576）等。

## 5. 引用与入边

### 5.1 出边：只有 `ModelList → TPoolElement`

递归展开全库 126,019 个对象、**385,812 条** ObjectReference（含 T_LIST/T_MAPLIST/T_MAP 内），TPoolModel 的入边恰 **356** 条，覆盖 **78** 个不同池（有 10 个池 1 条、68 个池 >1 条入边）。来源只有两类：

```
TMacroActionDescriptor_*.PoolModelList → TPoolModel   249 条（8 类、108 宏、67 池、52 tuple）
TEugBListPBaseClass.Value              → TPoolModel   107 条（62 wrapper、78 池、60 tuple）
```

出边只有 `ModelList` 335 条（全部 target_class_index=350）；没有字符串、单位或别的引用。`TPoolModel` 的其它类/属性入边 = 0。

### 5.2 宏 `PoolModelList`（249 条）

193 个 `TMacroActionDescriptor_*` 对象（10 类）中 **108** 个有 `PoolModelList`（其余 85 个没有：39 个只有另一个 `PoolType`、46 个两者都没有）。列表总长 249：**67** 个不同池、**52** 种 tuple；长度 1:41, 2:44, 3:2, 4:6, 6:15；无空表、无重复项。

| 宏类 | 对象 | 带 PoolModelList | 引用 | 不同池 | 不同 tuple | 列表长度分布 |
|---|---:|---:|---:|---:|---:|---|
| Capture | 50 | 33 | 55 | 17 | 16 | 1:11, 2:22 |
| Attack | 43 | 29 | 107 | 26 | 14 | 1:9, 2:4, 4:3, 6:13 |
| Defense | 22 | 12 | 29 | 14 | 5 | 1:1, 2:9, 4:1, 6:1 |
| AirStrike | 19 | 14 | 20 | 9 | 10 | 1:12, 4:2 |
| Deploy | 13 | 10 | 15 | 9 | 6 | 1:5, 2:5 |
| Supply | 10 | 6 | 12 | 7 | 6 | 1:1, 2:4, 3:1 |
| Reco | 4 | 3 | 5 | 4 | 3 | 1:2, 3:1 |
| Harass | 1 | 1 | 6 | 6 | 1 | 6:1 |
| Wait | 17 | 0 | 0 | – | – | – |
| Test | 14 | 0 | 0 | – | – | – |
| **合计** | **193** | **108** | **249** | **67** | **52** | – |

- 最常复用的 tuple：`(120586,120587,120588,120589,120590,120591)` ×13（Attack/Harass，5 陆池+海攻）；`(120565,120566)` ×11（Attack/Defense/Deploy）；`(120563,120564)` ×5、`(120595,120596)` ×5；52 种里 30 种只用 1 次。**全部 52 种见附录 B**。
- 列表长度分布集中在 1–2 项（85/108），但 Attack 有 13 个宏用 6 项主 tuple；`Harass` 唯一宏 #120995 直接用完整 6 项陆+海 tuple（但不在 generator 里）。

### 5.3 `TEugBListPBaseClass` wrapper（107 条）

62 个 `TEugBListPBaseClass` 顶层列表的 `Value` 指向 **107** 条 TPoolModel（**78** 个不同池）；长度 1:33, 2:22, 3:2, 4:3, 6:2；tuple 60 种（`(120653,)` 与 `(120575,120576)` 各重复 2 次）。**60 种覆盖全部 52 种宏 tuple，另多 8 种**，全部带 `_2KW` 名：`(121191)`, `(121194)`, `(121208,121214)`, `(121218,121214)`, `(121222,121214)`, `(121232,121239)`, `(121248)`, `(121251,121253)`。62 个 wrapper 本身**入边为 0**、全部顶层，只有 EXPR 名可读（59 个 `PoolModelList_*` + 3 个 `PoolModel_Capture_*`，完整见附录 C）。
**关键：宏的 `PoolModelList` 是宏对象的内联 list，不引用这 62 个 wrapper**；值相同只是复制/并集关系。wrapper 可能是按 EXPR 名查找的默认/测试池注册表（未证），不要以为改它一定会改 AI。

### 5.4 generator 二跳（只按「任意 generator 引用」）

152 个 `TSequenceGeneratorDescriptor_Wargame` 全有 `GeneratorList`（1,054 条 → 163 个不同宏）。带池的 108 宏中 **86** 个被 generator 引用（**22** 个没有）；**141/152** 个 generator 含至少一个带池宏；带池宏里 **53** 个被 >1 generator 引用——最多 `#120346`（AirStrike）66 个、`#120345`（Attack）30 个、`#120584`（AirStrike）31 个、`#120313`（Attack）10 个、`#120323`（Defense）7 个。按这个弱可达口径，**64/67** 个被宏用的池可达，余 **3** 个宏池不可达：`120976 DefSupply`、`120978 ATKSupply`、`121275 Deployment_Marine_Skirmish`。
（注意：这里没再过滤 generator 是否被 `TIAGeneralStrategy.FirstGenerator`/`TransitionList` 选到；「不可达」只表示没有任何 generator 的 GeneratorList 引用它，运行时是否还有别的入口未知。）

### 5.5 覆盖：17 个宏未用、6 个全无入边

- **17 个池没有任何宏引用**（= 11 个只被 wrapper 包 + 6 个全无入边；共 72 个元素）：
  - 只被 wrapper 包（11）：`121191, 121194, 121208, 121214, 121218, 121222, 121232, 121239, 121248, 121251, 121253`；
  - 完全无入边（6）：`120967, 121197, 121228, 121256, 121259, 121268`（共 **34** 个元素）。
- **5/28 的 PoolType=2 池在「宏未用」里**（121214、121228、121239、121253、121268），其中 121228、121268 是完全无入边；「宏未用」的 17 中其余 12 个是缺省池（120967、121191、121194、121197、121208、121218、121222、121232、121248、121251、121256、121259）。
- 改这些池可能没有效果；先看 `pool_models[*].macro_ref_count/total_refs/generator_reachable`。

### 5.6 T-34 链

`Unit_T34_85M #19914` → selector `#21184` → `TIAStratModuleDescriptor #34723`：`ComportementIAStrat=3`、`Fuite_IAStrat=−26.0`、`TypeForPoolSelection=21`，21 = `TEnumUnitTypeForPool.Values[21]` = `CavTank`。T-34 的 ObjectReference 闭包 = **295 对象 / 107 类**（含 #34723），**没有 TPoolModel、没有 TPoolElement**。全库 **28 个 TPoolElement** 的 `TypePriority` 含 21（分布在 **21 个池**；其中 22 个元素的父池被宏用）：例 #120565 的 #120692 第 4 位（23 项），#120590 的 #120753 第 1 位；`#21184` 被 26 个 Unit + 26 个 Company 共用（CavTank 类共 26 个单位）。所以改池里的 21 影响的是整个 CavTank 类，不是只 T-34；想只动 T-34 更局限的做法是克隆它的 TIAStrat 并换 `TypeForPoolSelection`（见 [TPoolElement](TPoolElement.md)）。

## 6. `PoolType=2` 深入：为什么说是「海军池」

- 28 个池（列表见 §1 / `pool_type_2_analysis.ids`）：**91** 个元素、均值 3.25；83 条宏引用 + 40 条 wrapper 引用；**22/28** 经 generator 可达；5 个宏未用（121214、121228、121239、121253、121268）；2 个完全无入边（121228、121268）。
- 舰船类枚举出现次数对比（本档 15 个标签：FlagShip、FlagShip_light、EscortBoat、EscortBoat_AA、EscortBoat_CWIS、EscortBoat_antiship、CostalSupport、CostalSupport_artillerie、AntishipHelicopter、AntishipAircraft、AntishipVehicle、NavalSupply、Barge、GUN_ship、GUN_AAsh——主观归类，见 `pool_type_2_analysis.navy_label_set`）：

| TEnumUnitTypeForPool 名 | PoolType=2（91 元素 / 179 次） | 缺省（244 元素 / 1,380 次） |
|---|---:|---:|
| FlagShip | 32 | 0 |
| EscortBoat | 28 | 0 |
| EscortBoat_AA | 27 | 0 |
| EscortBoat_CWIS | 23 | 0 |
| EscortBoat_antiship | 17 | 0 |
| CostalSupport | 15 | 0 |
| FlagShip_light | 8 | 0 |
| CostalSupport_artillerie | 8 | 0 |
| AntishipHelicopter | 7 | 2 |
| NavalSupply | 4 | 0 |
| ATG_AAhe | 4 | 65 |
| GUN_AAsh | 4 | 38 |
| GUN_ship | 1 | 27 |
| Supply | 1 | 5 |
| LightInf（对照） | 0 | 60 |
| SpecOp（对照） | 0 | 56 |
| InfAT（对照） | 0 | 55 |
| TankDestr（对照） | 0 | 45 |

- **合计 174/179 = 97.2%**（2 池）对 **80/1,380 = 5.8%**（缺省池）。
- **2026-12-22 勘误（TEnumUnitTypeForPool 深档）**：`GUN_ship`(40) 与 `GUN_AAsh`(39) 不是舰船枚举，而是**直升机**标签——索引 40 的 IAStrat 描述符 #43741 对应 51 个 `TUniteAuSolDescriptor`、索引 39 的 #43733 对应 14 个，全部 `UnitMovingType=6`。上面把它们计入 15 个 navy 标签的原表与 174/179 合计保留为旧口径；剔除两项后 `PoolType=2` 为 **169/174=97.1%**、缺省为 **15/1,315=1.1%**（旧 174/179、80/1,380 应据此更新；“2≈Marine”的方向不变）。
- 命名：28 个 Marine 名池中 26 个是 2；2 个不是（120615、120907，都是航空/直升机池）；2 个不是 Marine 名却是 2（120638、120827，内容全是舰船）。
- 结论：**2 极可能是「Marine/海上」分类标签，但不是硬性过滤**——PoolType=2 池里还含 4 个 `ATG_AAhe` 和 1 个 `Supply`；缺省池也含 `GUN_ship`（27 次）。用途（地图过滤/槽位/权重）待 TPM-T1。**`2` 的官方枚举名没有证据**（EXE 无该枚举名串）。

## 7. 典型样本

### 7.1 主防御对 `#120565` + `#120566`（各被 11 个宏共用、wrapper `#125968 PoolModelList_Defense`）

`#120565` = `$/GFX/Everything/PoolModel_defense_blindee`，`PoolType` 缺省，ModelList 6 项，Σ=625；`#120566` = `PoolModel_Defense_Marine`，`PoolType=2`，ModelList 7 项，Σ=1180。两者被**同一组** 11 个宏引用（Attack ×2、Defense ×8、Deploy ×1，#120313/#121107/#120314/#120323/#120336/#120594/#120659/#120663/#120982/#120983/#120986），也一起属于主 tuple `(120565,120566)`（11 次）。这是「同一宏要凑陆上+海上两份成分」的清晰样本。

**#120565 ModelList：**

| 元素 | Price | Nb | Required | FixedNb | TypePriority（TEnumUnitTypeForPool 名） | TransportTypePriority |
|---:|---:|---:|---|---|---|---|
| 120692 | 25 | 8 | – | – | MBT_leger, MBT_moyen, MBT_lourd, CavTank, TankDestr, ADATSveh, Flamethr, Atvehicl, AtvehRR, Support, ATGMheli, ATG_AAhe, GUN_ship, InfAT, FIST, Inf, Commando, Milice, SpecOp, LightInf, infEngi, InfReco, ElInfRec | [41,3,67] |
| 120693 | 120 | 1 | – | – | MBT_lourd | – |
| 120694 | 50 | 2 | – | – | TankDestr, Atvehicl, ADATSveh, ATGMheli, ATG_AAhe, InfAT, FIST, LightInf, AtvehRR | [41,3,67] |
| 120695 | 60 | 2 | – | – | MLRS, ArtHowit, MortarUni | – |
| 120696 | 40 | 2 | – | – | Aavehicl, InfAA, GUN_AAsh, ATG_AAhe, Aamiss, ADATSveh, Support | [41,3,67] |
| 120697 | 5 | 1 | – | **True** | RECOheli, Recon, ArmoReco, InfReco, ElInfRec, SpecOp, LightInf | [67,3,41] |

（「–」= 字段未写，`Required`/`FixedNb` 的缺省推断为 False；`TransportTypePriority` 是 3/41/67 的排列。）

**#120566 ModelList：**

| 元素 | Price | Nb | Required | FixedNb | TypePriority（名） | TransportTypePriority |
|---:|---:|---:|---|---|---|---|
| 120698 | 500 | 1 | – | **True** | FlagShip, EscortBoat | – |
| 120699 | 200 | 1 | – | – | EscortBoat, EscortBoat_antiship | – |
| 120700 | 100 | 2 | – | – | EscortBoat, EscortBoat_antiship | – |
| 120701 | 75 | 1 | – | **True** | EscortBoat_AA, EscortBoat_CWIS | – |
| 120702 | 75 | 1 | – | – | EscortBoat_CWIS, EscortBoat_AA | – |
| 120703 | 50 | 1 | – | – | CostalSupport_artillerie, CostalSupport | – |
| 120704 | 80 | 1 | – | **True** | AntishipHelicopter | – |

### 7.2 主陆攻 `#120586 ATK01`（8 项、15 宏、2 wrapper）

`PoolModel_ATK01`：`PoolType` 缺省，8 元素（120723–120730），Σ=680。被 15 个宏引用：Attack 13（#120345/#120354/…）、Defense 1（#120676）、Harass 1（#120995），其中 **7 个**在 generator 里；2 个 wrapper 是 #125960 `PoolModelList_Attaque_test`、#126012 `PoolModelList_Attaque_Mixte_Standard`。元素含 `#120723`（Required=True，Price 60，Nb 3，23 个 TypePriority）、`#120724`（Price 120 Nb 1，主战坦克类）、`#120725`（反坦）、`#120726`（火炮）、`#120727`（防空）、`#120728`（步兵 Nb 4）、`#120729`（FixedNb 侦察）、`#120730`（特种/工兵）。TTP：120723/120725/120727/120728=[41,3,67]，120729=[67,3,41]，120730=[67,41,3]；120724/120726 无 TTP。完整元素字段见 JSON `pool_models` 与 TPoolElement 档附录。

### 7.3 空袭 `#120722 NeutralAirstrike`（2 项、3 宏、wrapper `PoolModelList_AirStrikeNeut`）

`PoolType` 缺省，ModelList = [120914, 120915]，Σ=290：120914 `Req=True, Price=115, Nb=1, TypePriority=[AntishipAircraft, SEAD, Bomber, MultFigh, AGM]`；120915 `Price=175, Nb=1, [AirSup, MultFigh, Interceptor]`。被 AirStrike #120584/#120670/#120675 引用；wrapper #125957 `$/GFX/Everything/PoolModelList_AirStrikeNeut` 与 #126011 包着它。注意 wrapper #125957 是 TPM-T5 的实验对象。

### 7.4 无入边样本 `#120967 ATK06`

`PoolModel_ATK06`：`PoolType` 缺省，8 元素（120968–120975），**宏 0 / wrapper 0 / generator 不可达**，Σ=2010（8 个池里最大）。其元素看起来是完整的陆战组合（#120969 是 Required=True 的 5 件重装合成槽，#120971 6 件步兵等）。是「未接线模板/废弃」的候选（TPM-T4）。

### 7.5 只 wrapper 样本 `#121214 NeutralCaptureMarine_T_2KW`

`PoolType=2`，3 元素（121215 CostalSupport、121216 EscortBoat_CWIS/AA、121217 Required + FixedNb FlagShip_light/FlagShip），**宏 0 / wrapper 3**（#125984/#125985/#125986：CaptureNeut_T_2KW、CaptureDef_T_2KW、CaptureATK_T_2KW），Σ=625。只被 2KW 的 wrapper tuple 用到，没有宏引用 → 典型的「wrapper-only」。

## 8. 怎么用 / 怎么改

1. **定位**：按 `class_id==346` 过滤对象；84 个导出名（附录 A）可以当人读名（`$/GFX/Everything/` + 名字）；id 不连续，别按范围枚举。它不在 `data/editor/project.json`，`/unit` 从 T-34 也进不到它 → 用表编辑器/NDF 脚本。读元素字段用 `TPoolElement` 档（335 条 `instances`）。
2. **先读入边再克隆**：池内改 → 克隆 `TPoolModel`（要改元素字段 → 连 `TPoolElement` 一起克隆）；只让某个宏用新池 → 把该宏 `PoolModelList` 中对应项的 id 换成新池。**但宏本身也共享**（53/108 被 >1 generator 用，最多 #120346 66 个，108 个带池宏全是顶层），要隔离到单策略得继续克隆宏、generator、strategy。每级都可能有 `wrapper`/EXPR 名之外的共享（见 `pool_models[*].macro_refs`、`wrapper_refs`、`macro_pool_lists`）。
3. **编辑 ModelList**：84 个全非空、1–11 项、无重复；每项是 `(id,350)` 的 ObjectReference。增加槽位可用一个克隆的 TPoolElement（追加到列表）；删除只是去掉引用（元素对象留成孤儿）。不要把同一个元素挂到两个池（破坏 1 父）。原版 84/84 池 top-level、335/335 元素非 top-level。顺序是否有语义未测（TPM-T2）；别随意重排或引入空表/重复项（TPM-T6）。
4. **PoolType**：需要海池照有值 donor 写 2（120591/120573/120566 等）；陆/通用池原样缺省；不要写 0/1/3 或把宏类的 1/11–13… 混过来。缺省语义、是否门控待 TPM-T1。**默认别给池设 PoolType=2**：它可能改变 AI 按地图/海军槽位使用此池的方式。
5. **选模板**：主攻 `#120586–120590`（陆）+ `#120591`（海）；主防 `#120565`+`#120566`；主 Capture `#120563`+`#120564`；主 Supply `#120567`+`#120568`；Deploy `#120575`+`#120576`；空袭 `#120722`/`#120653`/`#120592`；Capture 轻量 `#120661`。完整 84 行在附录 A；内容重复组在 §4.3。
6. **改前/改后验证**：先看池是否 `macro_ref_count`、`total_refs`、`generator_reachable`；没入边的池（6 个）和一堆宏未用/不可达的池可能毫无效果。改后用固定种子 AI 对 AI ≥3 局观察采购；8 个实验规格在 §11 与 JSON `tests`（均未跑）。

## 9. 坑（Pitfalls）

1. **不是单位模块**：无 `ControllerName`/`_ShortDatabaseName`/字符串/单位引用；T-34 闭包 295 对象 0 个本类；`data/editor/project.json` 0 命中。`/unit` 操作不到，要走表编辑器/NDF。
2. **池共享极重**：单池最多 15 宏（120586–120590 各 15；120591 13；120565/120566 11；120573 9）。原地改会波及全部引用宏。先克隆池+元素，再改目标宏的 `PoolModelList`。
3. **克隆到池一级还不够**：53/108 带池宏被 >1 generator 引用（#120346 66 个、#120345 30、#120584 31、#120313 10、#120323 7）；改宏的 PoolModelList 会改动所有引用它的 generator/策略。必要时继续克隆宏、generator、strategy。
4. **同名 PoolType 是两个字段**：`TPoolModel.PoolType` 只有 2（28 个，偏海）；`TMacroActionDescriptor_*.PoolType` 在 6 类共 39 个宏上（值 31–34、11–13、1、61、81–82），这 39 个宏**全都没有** PoolModelList。两种值从未同时出现，别互填。
5. **PoolType=2 不是硬过滤**：91 个 2 池元素里 4 个含 `ATG_AAhe`（120762/120783/120904/121247）、120905 含 Supply；2 个 Marine 名池无 2（120615/120907）；2 个非 Marine 名池有 2（120638/120827，内容全是舰船）；缺省池里也能出现 `GUN_ship`。只观测到 2 与缺省。
6. **先确认可达**：6 个池完全无入边（120967/121197/121228/121256/121259/121268，共 34 元素）；17 个池宏未用（上列 6 + 只被 wrapper 包的 121191/121194/121208/121214/121218/121222/121232/121239/121248/121251/121253）；3 个宏池的宏不在任何 generator 里（120976/120978/121275）；108 个带池宏 22 个不在 generator。改到它们可能无效果。
7. **wrapper 不是宏的列表**：62 个 `TEugBListPBaseClass` 顶层列表（107 条 →78 池）与宏 `PoolModelList` 无字段边；60 种 wrapper tuple 含全部 52 种宏 tuple + 8 种 `_2KW`；wrapper 入边 0。别以为改 wrapper（如 #125957）会改 AI。
8. **「没名字」仅指没普通字符串**：84/84 都有 EXPR 导出（82 个 `PoolModel_`，2 个 `PoolModelList_`：#120638/#120827），全树 15874 路径唯一；`TPoolElement` 0 导出。两个 TPoolModel 加 59 个 wrapper 都以 `PoolModelList_` 开头——只是名字，不是同一类。
9. **id 不连续**：120563–121275 只有 39 段、缺 629 个 id，中间是 TPoolElement/宏/generator/condition/transition 等；按 `class_id==346` 过滤，别按 id 范围遍历。
10. **ModelList 有序但语义未测**：别当权重排序随意重排（TPM-T2）；原版无重复项、无空表；增删/空/重复是否可加载未测（TPM-T6）；它与 `TypePriority` 的「顺序=优先」是两码事。
11. **元素不共享、池共享**：335 个元素互不相同、1 父；克隆池沿用原元素 ref 仍是共享；要独占改元素就同时克隆元素；删池项不会删元素；把同一元素挂两池会破坏 1 父。
12. **TOPO**：84/84 池、108/108 带池宏（179/193 宏）是顶层；335/335 TPoolElement 非顶层。克隆工具若把元素也放进 TOPO 会错；克隆的新池没有 EXPR 名，是否可用未测（TPM-T8）。
13. **大量内容副本**：84 池 →71 签名（13 冗余、10 组、23 池参与；如 120567/120602/120976/121251 全同）。改一个不影响另一个；选模板可互当 donor。
14. **`Σ Price×Nb` 不是字段**：逐池求和 30..2010，中位 325；像池值（#120661=100 = #120521.CaptureMinPoolValue=100.0），但只是相关，不是声明/代码证明。
15. **别混淆数字**：84 池 /335 元素 /249 宏引用 /107 wrapper 引用 /356 总入边（78 池）/67 宏池 /78 wrapper 池 /52 宏 tuple /60 wrapper tuple /152 generator /1054 GeneratorList /163 宏 /86 带池宏在 generator（池 64）。
16. **EXE 只到注册+RTTI**：没有消费者定位；`PoolType` 的枚举类型名、官方 2 的名字、用在哪张地图/哪个 AI 分支都未证。EXE 里 `PoolType` 1 次、`TPoolType`/`EPoolType`/`PoolType@`/`TEnumPool`/`MarinePool` 全 0。
17. **`TPoolElement` 的 `IgnoredInRating` 不属于本类**；TPoolModel 的 NDF 声明属性只有 ModelList、PoolType 两个。
18. **本类无直接社区/手册资料**：Mod Toolkit units.md/decks.md、rd_mod docs、全 archive grep 对 PoolModel/PoolType 几乎 0 命中（只有生成 schema/RTTI/旧档）；`zh_labels.json` 的「模型」「类型」是自动直译，不能当语义。web 搜索只有通用工具与牌组码讨论。

## 10. 证据（怎么做出的结论）

- **数据**：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 /375 类 /1,996 属性 /30,362 字符串 /16,219 TRAN /30,258 TOPO。本轮只读重算（脚本 `%TEMP%/wgr_pm_audit1..6.py`、`wgr_pm_builddata.py`、`wgr_pm_buildjson.py`；未入库、未改 NDF、未启动游戏）。
- **类身份**：class index 346，84 实例，实例数排 73/375；`PROP` class 346 只有 pid 1892 ModelList、1893 PoolType；实例签名 56×`{ModelList}` + 28×`{ModelList,PoolType}`。`schema_reference.json:28550`（objects=84、ModelList 84/84、PoolType 28/84）与重算一致。
- **实例**：ids 120563–121275、84 个、39 段、缺 629；84/84 `top`；84/84 有唯一 EXPR 导出（全树 15,874 路径唯一）；导出名 82 个 `PoolModel_`、2 个 `PoolModelList_`（120638/120827）；无 `ClassNameForDebug`/`_ShortDatabaseName`。
- **ModelList**：84/84；`T_LIST(0x11)` 元素全 `T_OBJECTREF`，第二 u32=350 ×335/335；335 条=335 distinct=全库 TPoolElement 总数；每元素父数 Counter={1:335}；长度 1:17,2:17,3:13,4:2,5:8,6:9,7:7,8:8,9:1,10:1,11:1；均值 3.988、中位 3。
- **全库引用**：126,019 对象递归展开得 385,812 条 ObjectReference；TPoolModel 入边 356 条→78 个不同池（10 个池 1 条、68 个 >1 条）。来源恰为 8 个 `TMacroActionDescriptor_*` 的 `PoolModelList` 249 条 + `TEugBListPBaseClass.Value` 107 条；target class index 0 不匹配；其它类/属性入边 0。
- **宏**：10 类 193 对象；8 个带池类共 162 对象、108 个写 PoolModelList（Capture 33/50、Attack 29/43、Deploy 10/13、Supply 6/10、Defense 12/22、AirStrike 14/19、Reco 3/4、Harass 1/1、Wait 0/17、Test 0/14）；249 条→67 池/52 tuple；长度 1:41,2:44,3:2,4:6,6:15；无空/无重复；最多 tuple 13 次、11 次。
- **generator**：152 个全有 GeneratorList（1,054 条、163 个不同宏）；86/108 带池宏被引用；141/152 generator 含带池宏；53/108 带池宏被 >1 generator 引用（最大 #120346=66 个）；64/67 个宏池可达（不可达 120976/120978/121275）。
- **wrapper**：62 个顶层 `TEugBListPBaseClass`，Value 107 条→78 个不同池；长度 1:33,2:22,3:2,4:3,6:2；60 种 tuple（(120653,) 与 (120575,120576) 各重复 2 次）；覆盖全部 52 种宏 tuple + 8 种 `_2KW`；wrapper 入边 0、全顶层；EXPR 名 59 个 `PoolModelList_*` + 3 个 `PoolModel_Capture_*`。
- **PoolType**：28/84 有值且全为 `T_INT32(2)`；56 缺省（无 0/1/3 等）；2 池 91 元素（均值 3.25；长度 1:9,2:2,3:9,4:2,6:1,7:3,8:2）、83 条宏引用+40 条 wrapper 引用、22/28 generator 可达、5 个宏未用、2 个全无入边；26/28 导出名含 marine；舰船标签 174/179=97.2% vs 缺省 80/1380=5.8%（15 标签集合见 §6）。
- **命名/内容**：84 个导出名可读；按元素内容签名 84→71 种（13 冗余/10 组/23 池）；逐池 ΣPrice×Nb 30..2010（中位 325）；#120661=100 与 #120521.CaptureMinPoolValue=100.0 相等（仅旁证）。
- **T-34**：Unit #19914 的 BFS 闭包 295 对象/107 类（含 #21184、#34723），TPoolModel=0、TPoolElement=0；#34723.TypeForPoolSelection=21 只在整数语义上对应 28 个 TPoolElement 的 TypePriority（分布在 21 个池，其中 22 个元素的父池被宏用）；不是对象引用。
- **EXE**：WarGame3.exe 30,103,040 B、SHA-256 FE70…ECDE；`re_rtti.txt` 11918–11929/11982/12105–12106；VA 0x1074480 的反汇编确认 `ModelList`（0x19f53ec；0xc；list traits）+ `PoolType`（0x19f5198；0x1c；enum traits）两个属性；`TPoolType`/`EPoolType`/`PoolType@`/`TEnumPool`/`MarinePool` 0 命中。未做函数级数据流。
- **交叉检查**：`docs/UNIT_SCHEMA.md:335`（84/2）；旧 bigmek `class_schema_all.json` 的 TPoolModel 84/2、ModelList 84 / PoolType 28（旧档 PoolType 也记 Int32，一致）；`TPoolElement.json` 的 `pool_model_stats`/`relations`（84/335/28/249/107/6）逐项一致；T-34 闭包 295 一致。
- **社区/文档**：archive 中仅 deep 档、re_rtti、生成 schema 提到 PoolModel/PoolType；Mod Toolkit units.md/decks.md 0 命中（units.md:112 的 ammunition pools 与此无关）；rd_mod docs 0 命中；rd_mod `unit.wsd` 有 35 处 `TypeForPoolSelection`（如 ZTQ15=21、ZTZ99A=51）——社区保留 TIAStrat 字段但没有池内容；web_search 4 查询无直接资料（Steam 牌组码讨论、moddingSuite、wgrd-cons-tools 均未提池）。

## 11. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | 目的 | 关键设计 / 判读 |
|---|---|---|
| **TPM-T1-pooltype2-marine-gate** | `PoolType=2` 是否=海上/海军子池；缺省、1 是什么 | 主防御对 (120565 缺省, 120566=2)：A 原版；B 克隆 120566 删 PoolType；C 克隆 120566 2→1；D 克隆 120565 缺省→2；E 克隆 120566 2→3/0。隔离：克隆 Attack #120313（原 10 generator）或只含该池的测试宏；普通图+海军图各 ≥3 局固定种子，记录舰船/陆战采购、是否把船塞陆池、报错。B 后该宏不买船/异常→2 是海上门控；C≈B→1 不海；E 无差异→只是弱标签 |
| **TPM-T2-modellist-order** | `ModelList` 顺序是否有语义 | 克隆 120565 只接克隆 Attack #120313.PoolModelList[0]：A 原序 [120692..120697]；B 交换 120692/120693；C 把 120697 移到首。≥3 局，记录各槽位采购变化。无差→池级顺序无语义；有差→有顺序 |
| **TPM-T3-shared-pool-clone-isolation** | 共享池只改一个宏的克隆隔离 | A 直接删 120565 的 120697（原 11 宏共用）；B 克隆 120565+120697、删克隆池的 120697，只把 Attack #120313.PoolModelList[0] 指向克隆池；C 不改。看 Attack/Defense/Deploy 是否仍买侦察类。A 都变、B 只目标变→隔离法有效 |
| **TPM-T4-unused-pool-plug-in** | 无入边池能否接上 | #120967 ATK06（8 元素、0 宏/0 wrapper/不可达）：A 原主攻 tuple；B 克隆 tuple 并把 120967 加到末尾；只让克隆宏生效。是否加载、是否按 120967 的 8 槽采购。有偏移→只是未接线模板；无变化→别处过滤/不可用 |
| **TPM-T5-wrapper-vs-macro-link** | wrapper 是否另一条 AI 池链路 | #125957 `PoolModelList_AirStrikeNeut` Value=[120722]：A 原版；B 只改 wrapper.Value→[120653]；C 改 AirStrike #120584.PoolModelList 的 120722→120653 对照。空袭场景 ≥3 局。B 不变 C 变→wrapper 无静态链路；B 也变→按 EXPR 名读 wrapper 的另一路径。对齐 TEugB EBL-T5 |
| **TPM-T6-modellist-add-remove-empty** | 增删/空/重复是否合法及效果 | 克隆 120565：A 原 6 项；B 克隆 120697 append（7 项，新元素）；C 只留 1 项；D 把 120692 重复两项；E 空 ModelList。加载+AI 对 AI，看崩溃/跳过/采购变化。B 翻倍→每项计一份；C 可跑→1 项最小值；D/E 异常→列表约束 |
| **TPM-T7-poolvalue-capture-threshold** | Σ Price×Nb 是否池价值（CaptureMinPoolValue 联动） | Capture #120521（PoolModelList=[120661]，CaptureMinPoolValue=100.0；120661 Σ=100）：克隆 120661+120521；B 降到 Σ=50；C 升到 Σ=200；保持阈值。多次固定种子，看该 Capture 是否触发/派队。B 不触发、C 照常→Σ 是池值、阈值有效；无变化→另有算法 |
| **TPM-T8-clone-topology-and-export** | 克隆的 TOPO/导出名/加载 | 克隆 120565：A 只克隆不接线；B 把 #120313.PoolModelList[0] 指向新池（元素仍共享 6 个）；C=B 且克隆 6 元素后接入。检查新池是否 TOPO（原 84/84 在）、新元素是否非 TOPO（原 0/335）、新池是否有 EXPR 名（原 84/84 有，clone 不会自动有）、加载与 AI 对 AI。B/C 可加载→流程可行；无 EXPR 失败→名字是引擎必需 |

（JSON `tests` 里有每条更完整的 what/result；`result` 全部 `not_run（未启动游戏；本子 Agent 只写规格）`。）

## 12. 开放问题（Open Questions）

1. **`TPoolModel.PoolType` 的官方枚举名/取值域**：只有 2 或完全不写；0/1 从未出现；EXE 无 `TPoolType/EPoolType` 名串。2≈Marine 是统计+命名推断，不是官方定义。
2. **PoolType 引擎用法**：按地图有海/无海过滤池？接入海军 AI 槽位？只是 deck 选兵权重标签？只用于编辑器分组？缺省=0 还是 1？→ TPM-T1。
3. **例外池**：120615/120907 名带 Marine 却无 2；120638/120827 名无 Marine 却有 2（内容都是舰船）——漏写/遗留还是 2 语义不同？
4. **多池如何合并**：union（陆池+海池都填）？按顺序先后填？按地图/阵营选其一？为什么主 Attack 是 5 个陆池 + 1 个海池——是波次/梯队还是 5 个互斥候选？TPoolModel.ModelList 与宏 PoolModelList 是否有序/有优先，未测（TPM-T2）。
5. **wrapper 谁读**：62 个（107 Value、78 池、52 宏 tuple + 8 额外、0 入边）是按 EXPR 名（`PoolModelList_AirStrikeNeut` 等）查的全局默认/测试池表，还是只调试/其它模式？→ TPM-T5。
6. **死池为何存在**：6 个全无入边（120967/121197/121228/121256/121259/121268，34 元素）是废弃/未启用/待用模板，还是硬编码按 id 读？108 带池宏里 22 个不在 generator、3 个宏池的宏不在 generator（120976/120978/121275）——死数据还是战役/transition/其它 NDF 消费路径？
7. **39 个宏 PoolType 的语义**（1/11–13/31–34/61/81–82）与 TPoolModel.PoolType 是否同一套枚举设计？两字段从不共存（39 个有值宏都无 PoolModelList），为什么？
8. **EXPR 名用途**：84 个池全有唯一导出名但无字段引用——是引擎按名查找、脚本/调试/编辑器用，还是序列化副产品？克隆的新池拿不到导出名是否影响使用（TPM-T8）？
9. **内容副本**（71 签名 / 10 组 / 23 池）是给 BvD/2KW/不同场景复制的模板还是遗留？共用/删除副本会不会影响别处？
10. **Σ Price×Nb 与 CaptureMinPoolValue / RatioMargeForUnitSelectionInPool 的联动**：#120661=100 = #120521 阈值 100.0 只是相关（TPM-T7）。
11. **何时读取池**：开战前一次、每次宏动作生成时，还是动态；改池是否要新开遭遇战/重启；是否影响已生成部队（未测）。
12. **适用模式**：只用于遭遇战 macro AI，还是 Army General 战役/其它 NDF 也用（`TSequenceGeneratorDescriptor_Wargame` 出现在 everything）？
13. **非法数据的容错**：ModelList 空/重复/错 class index、PoolType 越界、新克隆缺 EXPR 名 → 加载失败还是忽略？TPM-T6/T8。
14. **运行时隐藏字段**：只反汇编了注册 0x1074480 + RTTI，没有函数级数据流；TPoolModel 除 2 属性外是否有 vtable/基类运行时缓存未知。
15. **`TypeForPoolSelection=21` 与 28 个含 21 的 TPoolElement 的真实调用关系**：`TPoolElement` 档的 TPE-T1/T2/T3 已写顺序/价格/件数测试；本档只给池层的 2 门控、顺序、份额、wrapper 等 8 条。

## 13. 来源（Sources）

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段/验收标准）
- `data/reports/schema_reference.json:28550`（TPoolModel：objects=84、ModelList 84/84、PoolType 28/84）
- `docs/UNIT_SCHEMA.md:335`（TPoolModel 84 / 2 属性）；`docs/NDF_DATA_GRAMMAR.md:229–259`（Modules vs 非模块对象）；`docs/UNIT_AUTHORING_GUIDE.md:229,244`（T-34 第 22 槽 IAStrat）
- `docs/modules/05-identity-logic.md:181–196`（旧浅层 TIAStrat 上下文，无 TPoolModel 条目）；`docs/modules/00-overview.md`（grep PoolModel 0 命中）
- `docs/modules/deep/TPoolElement.md` §6–§7；`docs/modules/deep/TPoolElement.json` › `pool_model_stats` / `pool_models` / `relations`
- `docs/modules/deep/TEugBListPBaseClass.md` §2.2 / §4；`TEugBListPBaseClass.json` › `expr_exports`
- `docs/modules/deep/TEugBWideString.md` §4.5（:241–244，wrapper 与池 tuple）
- `docs/modules/deep/TIAStratModuleDescriptor.md:46,51,229–241`；`TIAStratModuleDescriptor.json` › `type_for_pool_enum`（70 项 TEnumUnitTypeForPool）
- `docs/modules/deep/TIAGeneralStrategyTransition.json`（generator 可达性背景）
- `archive/shelved/reverse_engineering/re_rtti.txt:11918–11929,11981–11982,12105–12106`（TPoolModel 与 evector<refptr<TPoolModel>> RTTI）
- `WarGame3.exe`（`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`；30,103,040 B；SHA-256 `FE70…ECDE`）只读 strings + capstone 反汇编：TPoolModel 属性注册 VA 0x1074480；未启动游戏
- `archive/shelved/bigmek_data/schema/class_schema_all.json`（旧统计：TPoolModel 84 objects、ModelList 84 / PoolType 28）；`archive/shelved/projects/editor/zh_labels.json`（自动标签「模型」/「类型」——不是语义）
- 社区手册：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`、`decks.md`、`mounts-loadouts.md`（grep PoolModel/PoolType/TPoolElement/ModelList 0 命中；units.md:112 只提无关的 mount ammunition pools）
- rd_mod：`archive/research/rd_mod-src/development/docs/*`（`DATA_MODEL.md:78` 仅提 IAStratModule 4,454；其它 0）；`development/mod/model_sources/*/source/units/*.unit.wsd` 共 35 处 `TypeForPoolSelection`（XJU9_ZTQ15_CHI=21、XJU9_ZTZ_99A_CHI=51 等），无 TPoolModel/PoolType
- web_search 2026-12-21：`Wargame AI pool PoolModelList`、`TPoolElement TypePriority`、`TypeForPoolSelection`、`PoolModel` 等 → 无直接资料（Steam 牌组码讨论、moddingSuite、wgrd-cons-tools 等通用工具页，未采用为语义依据）

## 附录 A：84 个 `TPoolModel` 逐项

`PoolType` 列 `—` 表示字段缺省；`generator 可达` 指其宏被任意 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 引用；`宏类` 来自宏对象的类名（去掉 `TMacroActionDescriptor_`）。完整宏/wrapper id 见 JSON `pool_models` / `macro_pool_lists`。

| 池 id | 导出名（$/GFX/Everything/ 之后） | PoolType | 元素数 | Σ Price×Nb | 宏引用 | wrapper | generator 可达 | 宏类 |
|---:|---|---:|---:|---:|---:|---:|---|---|
| 120563 | `PoolModel_Capture_Statique_Infanterie_export` | — | 6 | 400 | 5 | 1 | 是 | Capture |
| 120564 | `PoolModel_Capture_Marine` | 2 | 2 | 250 | 5 | 1 | 是 | Capture |
| 120565 | `PoolModel_defense_blindee` | — | 6 | 625 | 11 | 1 | 是 | Attack,Defense,Deploy |
| 120566 | `PoolModel_Defense_Marine` | 2 | 7 | 1180 | 11 | 1 | 是 | Attack,Defense,Deploy |
| 120567 | `PoolModel_NeutralSupply` | — | 1 | 40 | 2 | 2 | 是 | Supply |
| 120568 | `PoolModel_Ravitaillement_Marine` | 2 | 1 | 200 | 4 | 4 | 是 | Supply |
| 120572 | `PoolModel_DefCapture` | — | 3 | 170 | 3 | 1 | 是 | Capture |
| 120573 | `PoolModel_NeutralCaptureMarine` | 2 | 2 | 175 | 9 | 3 | 是 | Capture |
| 120574 | `PoolModel_NeutralCapture` | — | 5 | 300 | 4 | 2 | 是 | Capture |
| 120575 | `PoolModel_Deployment` | — | 2 | 175 | 2 | 2 | 是 | Deploy |
| 120576 | `PoolModel_Deployment_Marine` | 2 | 3 | 225 | 2 | 2 | 是 | Deploy |
| 120586 | `PoolModel_ATK01` | — | 8 | 680 | 15 | 2 | 是 | Attack,Defense,Harass |
| 120587 | `PoolModel_ATK02` | — | 5 | 635 | 15 | 2 | 是 | Attack,Defense,Harass |
| 120588 | `PoolModel_ATK03` | — | 7 | 800 | 15 | 2 | 是 | Attack,Defense,Harass |
| 120589 | `PoolModel_ATK04` | — | 6 | 420 | 15 | 2 | 是 | Attack,Defense,Harass |
| 120590 | `PoolModel_ATK05` | — | 8 | 875 | 15 | 2 | 是 | Attack,Defense,Harass |
| 120591 | `PoolModel_Attaque_Marine` | 2 | 6 | 1180 | 13 | 1 | 是 | Attack,Harass |
| 120592 | `PoolModel_ATKAirstrike` | — | 2 | 225 | 3 | 2 | 是 | AirStrike |
| 120593 | `PoolModel_ATKCapture` | — | 5 | 525 | 3 | 1 | 是 | Capture |
| 120595 | `PoolModel_defense_blindee_BvD` | — | 6 | 625 | 5 | 1 | 是 | Attack,Defense,Deploy |
| 120596 | `PoolModel_Attaque_Marine_BvD` | 2 | 8 | 1270 | 5 | 1 | 是 | Attack,Defense,Deploy |
| 120598 | `PoolModel_DefCapture_T_BvD` | — | 3 | 170 | 1 | 1 | 是 | Capture |
| 120599 | `PoolModel_NeutralCaptureMarine_T_BvD` | 2 | 3 | 225 | 5 | 3 | 是 | Capture |
| 120600 | `PoolModel_NeutralCapture_T_BvD` | — | 5 | 300 | 2 | 1 | 是 | Capture |
| 120601 | `PoolModel_Deployment_BvD` | — | 2 | 175 | 1 | 1 | 是 | Deploy |
| 120602 | `PoolModel_NeutralSupply_T_BvD` | — | 1 | 40 | 1 | 1 | 是 | Supply |
| 120603 | `PoolModel_Ravitaillement_Marine_T_BvD` | 2 | 1 | 200 | 1 | 1 | 是 | Supply |
| 120610 | `PoolModel_Capture_Statique_Infanterie_T_BvD` | — | 6 | 400 | 1 | 1 | 是 | Capture |
| 120611 | `PoolModel_Capture_Marine_CN1` | 2 | 3 | 325 | 3 | 1 | 是 | Capture |
| 120612 | `PoolModel_attaque_marine_CN1` | 2 | 7 | 1075 | 4 | 1 | 是 | Attack,Deploy |
| 120614 | `PoolModel_Capture_Marine_light_2KW1` | 2 | 3 | 690 | 1 | 1 | 是 | Capture |
| 120615 | `PoolModel_Reco_Marine_Skirmish` | — | 1 | 30 | 1 | 1 | 是 | Reco |
| 120622 | `PoolModel_Capture_Statique_Infanterie_T_2KW` | — | 7 | 420 | 2 | 1 | 是 | Capture |
| 120623 | `PoolModel_ATK01_2KW` | — | 11 | 1050 | 3 | 1 | 是 | Attack,Defense |
| 120624 | `PoolModel_ATK02_2KW` | — | 8 | 720 | 3 | 1 | 是 | Attack,Defense |
| 120625 | `PoolModel_ATK03_2KW` | — | 9 | 1095 | 3 | 1 | 是 | Attack,Defense |
| 120626 | `PoolModel_ATK04_2KW` | — | 6 | 420 | 3 | 1 | 是 | Attack,Defense |
| 120627 | `PoolModel_NeutralReco` | — | 1 | 30 | 2 | 2 | 是 | Reco |
| 120628 | `PoolModel_MarineReco` | 2 | 1 | 300 | 1 | 1 | 是 | Reco |
| 120629 | `PoolModel_BackupReco` | — | 1 | 30 | 1 | 1 | 是 | Reco |
| 120637 | `PoolModel_Capture_Statique_Infanterie_defense_T_2KW` | — | 7 | 620 | 1 | 1 | 是 | Capture |
| 120638 | `PoolModelList_Raid_defensecote_2KW1` | 2 | 3 | 760 | 1 | 1 | 是 | Attack |
| 120653 | `PoolModel_DefAirstrike` | — | 2 | 265 | 4 | 3 | 是 | AirStrike |
| 120661 | `PoolModel_LightCapture` | — | 3 | 100 | 3 | 2 | 是 | Capture |
| 120666 | `PoolModel_Capture_Marine_Skirmish01` | 2 | 3 | 325 | 5 | 3 | 是 | Capture |
| 120667 | `PoolModel_Attaque_Marine_Skirmish00` | 2 | 7 | 1385 | 5 | 2 | 是 | Attack,Defense |
| 120668 | `PoolModel_Ravitaillement_Marine_Skirmish` | 2 | 1 | 200 | 2 | 2 | 是 | Supply |
| 120722 | `PoolModel_NeutralAirstrike` | — | 2 | 290 | 3 | 2 | 是 | AirStrike |
| 120784 | `PoolModel_ATKAirstrike_M_BvD` | — | 2 | 225 | 1 | 1 | 是 | AirStrike |
| 120800 | `PoolModel_ATKCapture_T_BvD` | — | 5 | 525 | 2 | 1 | 是 | Capture |
| 120801 | `PoolModel_ATKAirstrike_T_BvD` | — | 2 | 225 | 1 | 1 | 是 | AirStrike |
| 120802 | `PoolModel_ATK01_BvD` | — | 8 | 680 | 1 | 1 | 是 | Attack |
| 120803 | `PoolModel_ATK02_BvD` | — | 5 | 635 | 1 | 1 | 是 | Attack |
| 120804 | `PoolModel_ATK03_BvD` | — | 7 | 800 | 1 | 1 | 是 | Attack |
| 120805 | `PoolModel_ATK04_BvD` | — | 6 | 420 | 1 | 1 | 是 | Attack |
| 120822 | `PoolModel_AirStrikeATK_M_CN1` | — | 2 | 455 | 2 | 1 | 是 | AirStrike |
| 120827 | `PoolModelList_attaque_Attaque_fat_2KW1` | 2 | 1 | 500 | 1 | 1 | 是 | Attack |
| 120828 | `PoolModel_attaque_marine_medium_flag_2KW1` | 2 | 1 | 120 | 1 | 1 | 是 | Attack |
| 120829 | `PoolModel_attaque_marine_medium_2KW1` | 2 | 1 | 290 | 1 | 1 | 是 | Attack |
| 120830 | `PoolModel_attaque_marine_Light_2KW1` | 2 | 1 | 120 | 1 | 1 | 是 | Attack |
| 120875 | `PoolModel_ATKAirstrike_T_2KW` | — | 2 | 270 | 1 | 1 | 是 | AirStrike |
| 120876 | `PoolModel_AirStrikeDef_T_2KW` | — | 2 | 235 | 1 | 1 | 是 | AirStrike |
| 120906 | `PoolModel_Attaque_Marine_presence_skirmish` | 2 | 4 | 320 | 1 | 1 | 是 | Attack |
| 120907 | `PoolModel_Airstrike_Marine_Skirmish` | — | 2 | 455 | 4 | 2 | 是 | AirStrike |
| 120967 | `PoolModel_ATK06` | — | 8 | 2010 | 0 | 0 | 否 | — |
| 120976 | `PoolModel_DefSupply` | — | 1 | 40 | 1 | 1 | 否 | Supply |
| 120978 | `PoolModel_ATKSupply` | — | 1 | 150 | 1 | 1 | 否 | Supply |
| 121191 | `PoolModel_ATKAirstrike_M_2KW` | — | 2 | 270 | 0 | 1 | 否 | — |
| 121194 | `PoolModel_AirStrikeDef_M_2KW` | — | 2 | 270 | 0 | 1 | 否 | — |
| 121197 | `PoolModel_ATK05_2KW` | — | 10 | 925 | 0 | 0 | 否 | — |
| 121208 | `PoolModel_NeutralCapture_T_2KW` | — | 5 | 300 | 0 | 1 | 否 | — |
| 121214 | `PoolModel_NeutralCaptureMarine_T_2KW` | 2 | 3 | 625 | 0 | 3 | 否 | — |
| 121218 | `PoolModel_DefCapture_T_2KW` | — | 3 | 170 | 0 | 1 | 否 | — |
| 121222 | `PoolModel_ATKCapture_T_2KW` | — | 5 | 525 | 0 | 1 | 否 | — |
| 121228 | `PoolModel_Capture_Marine_T_2KW` | 2 | 3 | 735 | 0 | 0 | 否 | — |
| 121232 | `PoolModel_defense_blindee_2KW` | — | 6 | 625 | 0 | 1 | 否 | — |
| 121239 | `PoolModel_Attaque_Marine_2KW` | 2 | 8 | 1270 | 0 | 1 | 否 | — |
| 121248 | `PoolModel_Deployment_2KW` | — | 2 | 175 | 0 | 1 | 否 | — |
| 121251 | `PoolModel_NeutralSupply_T_2KW` | — | 1 | 40 | 0 | 1 | 否 | — |
| 121253 | `PoolModel_Ravitaillement_Marine_T_2KW` | 2 | 1 | 200 | 0 | 1 | 否 | — |
| 121256 | `PoolModel_DefAirstrike_T_BvD` | — | 2 | 265 | 0 | 0 | 否 | — |
| 121259 | `PoolModel_ATK05_BvD` | — | 8 | 875 | 0 | 0 | 否 | — |
| 121268 | `PoolModel_Capture_Marine_T_BvD` | 2 | 3 | 735 | 0 | 0 | 否 | — |
| 121275 | `PoolModel_Deployment_Marine_Skirmish` | 2 | 4 | 1250 | 1 | 1 | 否 | Deploy |

## 附录 B：52 种宏 `PoolModelList` tuple（按复用次数降序）

| 复用宏数 | PoolModelList（id 顺序） | 宏类 | 池导出名（去前缀） |
|---:|---|---|---|
| 13 | 120586, 120587, 120588, 120589, 120590, 120591 | Attack,Harass | PoolModel_ATK01; PoolModel_ATK02; PoolModel_ATK03; PoolModel_ATK04; PoolModel_ATK05; PoolModel_Attaque_Marine |
| 11 | 120565, 120566 | Attack,Defense,Deploy | PoolModel_defense_blindee; PoolModel_Defense_Marine |
| 5 | 120563, 120564 | Capture | PoolModel_Capture_Statique_Infanterie_export; PoolModel_Capture_Marine |
| 5 | 120595, 120596 | Attack,Defense,Deploy | PoolModel_defense_blindee_BvD; PoolModel_Attaque_Marine_BvD |
| 4 | 120612 | Attack,Deploy | PoolModel_attaque_marine_CN1 |
| 3 | 120572, 120573 | Capture | PoolModel_DefCapture; PoolModel_NeutralCaptureMarine |
| 3 | 120574, 120573 | Capture | PoolModel_NeutralCapture; PoolModel_NeutralCaptureMarine |
| 3 | 120593, 120573 | Capture | PoolModel_ATKCapture; PoolModel_NeutralCaptureMarine |
| 3 | 120611 | Capture | PoolModel_Capture_Marine_CN1 |
| 3 | 120623, 120624, 120625, 120626 | Attack,Defense | PoolModel_ATK01_2KW; PoolModel_ATK02_2KW; PoolModel_ATK03_2KW; PoolModel_ATK04_2KW |
| 3 | 120667 | Attack,Defense | PoolModel_Attaque_Marine_Skirmish00 |
| 2 | 120575, 120576 | Deploy | PoolModel_Deployment; PoolModel_Deployment_Marine |
| 2 | 120586, 120587, 120588, 120589, 120590, 120667 | Attack,Defense | PoolModel_ATK01; PoolModel_ATK02; PoolModel_ATK03; PoolModel_ATK04; PoolModel_ATK05; PoolModel_Attaque_Marine_Skirmish00 |
| 2 | 120600, 120599 | Capture | PoolModel_NeutralCapture_T_BvD; PoolModel_NeutralCaptureMarine_T_BvD |
| 2 | 120622 | Capture | PoolModel_Capture_Statique_Infanterie_T_2KW |
| 2 | 120653 | AirStrike | PoolModel_DefAirstrike |
| 2 | 120661, 120666 | Capture | PoolModel_LightCapture; PoolModel_Capture_Marine_Skirmish01 |
| 2 | 120666 | Capture | PoolModel_Capture_Marine_Skirmish01 |
| 2 | 120722, 120653, 120592, 120907 | AirStrike | PoolModel_NeutralAirstrike; PoolModel_DefAirstrike; PoolModel_ATKAirstrike; PoolModel_Airstrike_Marine_Skirmish |
| 2 | 120800, 120599 | Capture | PoolModel_ATKCapture_T_BvD; PoolModel_NeutralCaptureMarine_T_BvD |
| 2 | 120822 | AirStrike | PoolModel_AirStrikeATK_M_CN1 |
| 2 | 120907 | AirStrike | PoolModel_Airstrike_Marine_Skirmish |
| 1 | 120567, 120568 | Supply | PoolModel_NeutralSupply; PoolModel_Ravitaillement_Marine |
| 1 | 120567, 120568, 120668 | Supply | PoolModel_NeutralSupply; PoolModel_Ravitaillement_Marine; PoolModel_Ravitaillement_Marine_Skirmish |
| 1 | 120574, 120666 | Capture | PoolModel_NeutralCapture; PoolModel_Capture_Marine_Skirmish01 |
| 1 | 120592 | AirStrike | PoolModel_ATKAirstrike |
| 1 | 120598, 120599 | Capture | PoolModel_DefCapture_T_BvD; PoolModel_NeutralCaptureMarine_T_BvD |
| 1 | 120601 | Deploy | PoolModel_Deployment_BvD |
| 1 | 120602, 120603 | Supply | PoolModel_NeutralSupply_T_BvD; PoolModel_Ravitaillement_Marine_T_BvD |
| 1 | 120610 | Capture | PoolModel_Capture_Statique_Infanterie_T_BvD |
| 1 | 120614 | Capture | PoolModel_Capture_Marine_light_2KW1 |
| 1 | 120615 | Reco | PoolModel_Reco_Marine_Skirmish |
| 1 | 120627 | Reco | PoolModel_NeutralReco |
| 1 | 120627, 120628, 120629 | Reco | PoolModel_NeutralReco; PoolModel_MarineReco; PoolModel_BackupReco |
| 1 | 120637 | Capture | PoolModel_Capture_Statique_Infanterie_defense_T_2KW |
| 1 | 120638 | Attack | PoolModelList_Raid_defensecote_2KW1 |
| 1 | 120661 | Capture | PoolModel_LightCapture |
| 1 | 120668 | Supply | PoolModel_Ravitaillement_Marine_Skirmish |
| 1 | 120722 | AirStrike | PoolModel_NeutralAirstrike |
| 1 | 120784 | AirStrike | PoolModel_ATKAirstrike_M_BvD |
| 1 | 120801 | AirStrike | PoolModel_ATKAirstrike_T_BvD |
| 1 | 120802, 120803, 120804, 120805 | Attack | PoolModel_ATK01_BvD; PoolModel_ATK02_BvD; PoolModel_ATK03_BvD; PoolModel_ATK04_BvD |
| 1 | 120827 | Attack | PoolModelList_attaque_Attaque_fat_2KW1 |
| 1 | 120828 | Attack | PoolModel_attaque_marine_medium_flag_2KW1 |
| 1 | 120829 | Attack | PoolModel_attaque_marine_medium_2KW1 |
| 1 | 120830 | Attack | PoolModel_attaque_marine_Light_2KW1 |
| 1 | 120875 | AirStrike | PoolModel_ATKAirstrike_T_2KW |
| 1 | 120876 | AirStrike | PoolModel_AirStrikeDef_T_2KW |
| 1 | 120906 | Attack | PoolModel_Attaque_Marine_presence_skirmish |
| 1 | 120976, 120568 | Supply | PoolModel_DefSupply; PoolModel_Ravitaillement_Marine |
| 1 | 120978, 120568 | Supply | PoolModel_ATKSupply; PoolModel_Ravitaillement_Marine |
| 1 | 121275 | Deploy | PoolModel_Deployment_Marine_Skirmish |

## 附录 C：62 个 `TEugBListPBaseClass` pool wrapper

| wrapper id | EXPR 名（去前缀） | Value → TPoolModel | 池导出名 |
|---:|---|---|---|
| 125957 | `PoolModelList_AirStrikeNeut` | 120722 | PoolModel_NeutralAirstrike |
| 125958 | `PoolModelList_AirStrikeDef` | 120653 | PoolModel_DefAirstrike |
| 125959 | `PoolModelList_AirStrikeATK` | 120592 | PoolModel_ATKAirstrike |
| 125960 | `PoolModelList_Attaque_test` | 120586, 120587, 120588, 120589, 120590, 120591 | PoolModel_ATK01; PoolModel_ATK02; PoolModel_ATK03; PoolModel_ATK04; PoolModel_ATK05; PoolModel_Attaque_Marine |
| 125961 | `PoolModelList_CaptureNeut` | 120574, 120573 | PoolModel_NeutralCapture; PoolModel_NeutralCaptureMarine |
| 125962 | `PoolModelList_Capture_Legere` | 120661 | PoolModel_LightCapture |
| 125963 | `PoolModelList_CaptureDef` | 120572, 120573 | PoolModel_DefCapture; PoolModel_NeutralCaptureMarine |
| 125964 | `PoolModelList_CaptureATK` | 120593, 120573 | PoolModel_ATKCapture; PoolModel_NeutralCaptureMarine |
| 125965 | `PoolModel_Capture_Marine_CN` | 120611 | PoolModel_Capture_Marine_CN1 |
| 125966 | `PoolModel_Capture_Marine_light_2KW` | 120614 | PoolModel_Capture_Marine_light_2KW1 |
| 125967 | `PoolModel_Capture_Statique_Infanterie` | 120563, 120564 | PoolModel_Capture_Statique_Infanterie_export; PoolModel_Capture_Marine |
| 125968 | `PoolModelList_Defense` | 120565, 120566 | PoolModel_defense_blindee; PoolModel_Defense_Marine |
| 125969 | `PoolModelList_Deploy_test` | 120575, 120576 | PoolModel_Deployment; PoolModel_Deployment_Marine |
| 125970 | `PoolModelList_RecoNeut` | 120627, 120628, 120629 | PoolModel_NeutralReco; PoolModel_MarineReco; PoolModel_BackupReco |
| 125971 | `PoolModelList_SupplyATK` | 120978, 120568 | PoolModel_ATKSupply; PoolModel_Ravitaillement_Marine |
| 125972 | `PoolModelList_SupplyNeut` | 120567, 120568 | PoolModel_NeutralSupply; PoolModel_Ravitaillement_Marine |
| 125973 | `PoolModelList_SupplyDef` | 120976, 120568 | PoolModel_DefSupply; PoolModel_Ravitaillement_Marine |
| 125974 | `PoolModelList_AirStrikeATK_T_2KW` | 120875 | PoolModel_ATKAirstrike_T_2KW |
| 125975 | `PoolModelList_AirStrikeATK_M_2KW` | 121191 | PoolModel_ATKAirstrike_M_2KW |
| 125976 | `PoolModelList_AirStrikeDef_T_2KW` | 120876 | PoolModel_AirStrikeDef_T_2KW |
| 125977 | `PoolModelList_AirStrikeDef_M_2KW` | 121194 | PoolModel_AirStrikeDef_M_2KW |
| 125978 | `PoolModelList_Attaque_2KW` | 120623, 120624, 120625, 120626 | PoolModel_ATK01_2KW; PoolModel_ATK02_2KW; PoolModel_ATK03_2KW; PoolModel_ATK04_2KW |
| 125979 | `PoolModelList_attaque_marine_medium_flag_2KW` | 120828 | PoolModel_attaque_marine_medium_flag_2KW1 |
| 125980 | `PoolModelList_attaque_marine_medium_2KW` | 120829 | PoolModel_attaque_marine_medium_2KW1 |
| 125981 | `PoolModelList_attaque_marine_Light_2KW` | 120830 | PoolModel_attaque_marine_Light_2KW1 |
| 125982 | `PoolModelList_attaque_Attaque_fat_2KW` | 120827 | PoolModelList_attaque_Attaque_fat_2KW1 |
| 125983 | `PoolModelList_Raid_defensecote_2KW` | 120638 | PoolModelList_Raid_defensecote_2KW1 |
| 125984 | `PoolModelList_CaptureNeut_T_2KW` | 121208, 121214 | PoolModel_NeutralCapture_T_2KW; PoolModel_NeutralCaptureMarine_T_2KW |
| 125985 | `PoolModelList_CaptureDef_T_2KW` | 121218, 121214 | PoolModel_DefCapture_T_2KW; PoolModel_NeutralCaptureMarine_T_2KW |
| 125986 | `PoolModelList_CaptureATK_T_2KW` | 121222, 121214 | PoolModel_ATKCapture_T_2KW; PoolModel_NeutralCaptureMarine_T_2KW |
| 125987 | `PoolModelList_Capture_Statique_Infanterie_T_2KW` | 120622 | PoolModel_Capture_Statique_Infanterie_T_2KW |
| 125988 | `PoolModelList_Capture_Statique_Infanterie_defense_T_2KW` | 120637 | PoolModel_Capture_Statique_Infanterie_defense_T_2KW |
| 125989 | `PoolModelList_Defense_2KW` | 121232, 121239 | PoolModel_defense_blindee_2KW; PoolModel_Attaque_Marine_2KW |
| 125990 | `PoolModelList_Deploy_2KW` | 121248 | PoolModel_Deployment_2KW |
| 125991 | `PoolModelList_SupplyNeutre_T_2KW` | 121251, 121253 | PoolModel_NeutralSupply_T_2KW; PoolModel_Ravitaillement_Marine_T_2KW |
| 125992 | `PoolModelList_AirStrikeATK_T_BvD` | 120801 | PoolModel_ATKAirstrike_T_BvD |
| 125993 | `PoolModelList_AirStrikeATK_M_BvD` | 120784 | PoolModel_ATKAirstrike_M_BvD |
| 125994 | `PoolModelList_AirStrikeDef_T_BvD` | 120653 | PoolModel_DefAirstrike |
| 125995 | `PoolModelList_Attaque_BvD` | 120802, 120803, 120804, 120805 | PoolModel_ATK01_BvD; PoolModel_ATK02_BvD; PoolModel_ATK03_BvD; PoolModel_ATK04_BvD |
| 125996 | `PoolModelList_CaptureNeut_T_BvD` | 120600, 120599 | PoolModel_NeutralCapture_T_BvD; PoolModel_NeutralCaptureMarine_T_BvD |
| 125997 | `PoolModelList_CaptureDef_T_BvD` | 120598, 120599 | PoolModel_DefCapture_T_BvD; PoolModel_NeutralCaptureMarine_T_BvD |
| 125998 | `PoolModelList_CaptureATK_T_BvD` | 120800, 120599 | PoolModel_ATKCapture_T_BvD; PoolModel_NeutralCaptureMarine_T_BvD |
| 125999 | `PoolModelList_Capture_Statique_Infanterie_T_BvD` | 120610 | PoolModel_Capture_Statique_Infanterie_T_BvD |
| 126000 | `PoolModelList_Defense_BvD` | 120595, 120596 | PoolModel_defense_blindee_BvD; PoolModel_Attaque_Marine_BvD |
| 126001 | `PoolModelList_Deploy_BvD` | 120601 | PoolModel_Deployment_BvD |
| 126002 | `PoolModelList_SupplyNeutre_T_BvD` | 120602, 120603 | PoolModel_NeutralSupply_T_BvD; PoolModel_Ravitaillement_Marine_T_BvD |
| 126003 | `PoolModelList_AirStrikeATK_M_CN` | 120822 | PoolModel_AirStrikeATK_M_CN1 |
| 126004 | `PoolModelList_attaque_marine_CN` | 120612 | PoolModel_attaque_marine_CN1 |
| 126005 | `PoolModelList_AirStrike_Marine_Skirmish` | 120907 | PoolModel_Airstrike_Marine_Skirmish |
| 126006 | `PoolModelList_Attaque_Marine_Standard` | 120667 | PoolModel_Attaque_Marine_Skirmish00 |
| 126007 | `PoolModelList_Capture_Marine_Standard` | 120666 | PoolModel_Capture_Marine_Skirmish01 |
| 126008 | `PoolModelList_Deploy_Marine` | 121275 | PoolModel_Deployment_Marine_Skirmish |
| 126009 | `PoolModelList_Recon_Marine_Standard` | 120615 | PoolModel_Reco_Marine_Skirmish |
| 126010 | `PoolModelList_Supply_Marine_Skirmish` | 120668 | PoolModel_Ravitaillement_Marine_Skirmish |
| 126011 | `PoolModelList_AirStrike_Mixte_Skirmish` | 120722, 120653, 120592, 120907 | PoolModel_NeutralAirstrike; PoolModel_DefAirstrike; PoolModel_ATKAirstrike; PoolModel_Airstrike_Marine_Skirmish |
| 126012 | `PoolModelList_Attaque_Mixte_Standard` | 120586, 120587, 120588, 120589, 120590, 120667 | PoolModel_ATK01; PoolModel_ATK02; PoolModel_ATK03; PoolModel_ATK04; PoolModel_ATK05; PoolModel_Attaque_Marine_Skirmish00 |
| 126013 | `PoolModelList_Attaque_presence_navale_Mixte_Standard` | 120906 | PoolModel_Attaque_Marine_presence_skirmish |
| 126014 | `PoolModelList_Capture_Mixte_Standard` | 120574, 120666 | PoolModel_NeutralCapture; PoolModel_Capture_Marine_Skirmish01 |
| 126015 | `PoolModelList_Capture_Mixte_leger` | 120661, 120666 | PoolModel_LightCapture; PoolModel_Capture_Marine_Skirmish01 |
| 126016 | `PoolModelList_Deploy_Mixte` | 120575, 120576 | PoolModel_Deployment; PoolModel_Deployment_Marine |
| 126017 | `PoolModelList_Recon_Mixte_Standard` | 120627 | PoolModel_NeutralReco |
| 126018 | `PoolModelList_Supply_Mixte_Skirmish` | 120567, 120568, 120668 | PoolModel_NeutralSupply; PoolModel_Ravitaillement_Marine; PoolModel_Ravitaillement_Marine_Skirmish |

---

**档案**：`data/modules/deep/TPoolModel.json`（同内容的结构化版；含 84 个 `pool_models`、108 个 `macro_pool_lists`、62 个 `wrapper_pool_lists`、52 个 `tuples`、`pool_type_2_analysis`、`content_duplicates`、`macro_class_stats`、`exe_evidence`、`community_claims`、`reproduction`、8 条 `tests`、15 条 `open_questions`）。作者 `deep-poolmodel`，2026-12-21。
