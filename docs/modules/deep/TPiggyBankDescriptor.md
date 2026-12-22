# TPiggyBankDescriptor — 队伍货币池的“存钱罐”配置（不是开发用）

> **状态**：`needs_test` · **置信度**：`推测`（结构/计数/引用/序列化 = 确定；`CurrencyType` 的货币种类、缺省值、运行期效果 = 强推断/未实测）
> **档案**：[TPiggyBankDescriptor.json](../../../data/modules/deep/TPiggyBankDescriptor.json) · 2026-12-22 · `deep-piggybank`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level）全量只读复核；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；对全部 12,093 个 VFS `.ndfbin` 做了只读扫描；另读 `data/orig/WarGame3.exe.orig` 与 `archive/shelved/reverse_engineering/re_rtti.txt` 的字符串/RTTI。**本轮不启动游戏，`tests` 全部 `not_run`，也没有改任何其他文件。**

## 0. 一句话

`TPiggyBankDescriptor` 是挂在 **`TTeamCurrencyManagerModuleDescriptor.PiggyBanks`** 里的“队伍货币池”配置卡：**只声明一个 `CurrencyType`（UInt32）**，没有金额/上限/速率/名字，也没有任何出边。全库 **3 个实例**全部 `top=False`、全部且仅被两个队伍货币管理器引用：**经典 Wargame 队伍**的 `#114258` **不写** `CurrencyType`（0 属性）；**Army General 战略队伍**的 `#114275=1`、`#114276=2`。按同库资源枚举强推断：**0=CommandPoints、1=PoliticPoints、2=MoralPoints** —— 战略队就是“政治点池 + 士气点池”。

> 旧题“**开发用**”不是数据事实：它只来自 `core/class_gloss.py:99` 的 `HAND` 手写显示标题。三个实例都有真实入边，挂在真实队伍管理器上；数据/DLL 中没有“仅调试”的标记。详见 §1.2。

| 项目 | 全库复核结果 |
|---|---:|
| 实例 | **3**：`#114258`、`#114275`、`#114276`（class_id **289**） |
| 类计数排名 | 按计数降序 **188 / 375**（20 个类恰有 3 个实例） |
| 声明属性 | **1**：`CurrencyType`（prop_id **1624**） |
| 填充 | 2/3 = **66.7%**；`#114258` 是 0 属性对象（不是显式 0） |
| 值分布 | `1`×1（`#114275`）、`2`×1（`#114276`）、未写×1（`#114258`） |
| top-level | **0 / 3**（全为 `top=False`） |
| 入边 / 出边 | **3** 条入边（全来自 `TTeamCurrencyManagerModuleDescriptor.PiggyBanks`）/ **0** 条出边 |
| 共享 | **无对象级共享**：每个恰好入度 1；但父模板是全局 Team 描述符（见 §4.3） |
| 全 VFS | 12,093 个 `.ndfbin` 全解析，只有 `everything.ndfbin` 声明本类（3 实例） |
| T-34-85M `#19914` 可达 | **0**（不在任何单位对象图上） |

## 1. 它做什么 / 它在哪

### 1.1 角色：不是数值，是“这是哪一种货币的池”

`TPiggyBankDescriptor` 的对象体只有 `CurrencyType` 一个数；它不存钱。真正的钱库是运行期对象 `TPiggyBank`（EXE 的 Lua/反射串里有 `AddCurrencyValue`、`SetCurrencyValue`、`niveau_reel`、`GetCurrencyPiggyBank`、`ConnectPiggyBankChanged` 等，见 §7），本类只是它的 NDF 配置。

消费它的链条是固定的（两条，全部从 top-level 常量出发）：

```text
经典 Wargame：
TUniteDescriptorConstantes #114243 (top)
└─ TeamUnitDescriptor → TModularUnitDescriptor #114244 (WargameTeamUnitDescriptor, top)
   └─ Modules[1] {TeamCurrencyManagerModule} → TTeamCurrencyManagerModuleDescriptor #114248
        ControllerName = TeamCurrencyManagerController
        PiggyBanks = [ #114258 TPiggyBankDescriptor ]        ← CurrencyType 未写（0 属性）

Army General（ModernWarfare 战略）：
TModernWarfareUniteDescriptorConstantes #114259 (top)
└─ ModernWarfareStrategicTeamDescriptor → TModularUnitDescriptor #114262 (WargameStrategicTeamUnitDescriptor, top)
   └─ Modules[1] {TeamCurrencyManagerModule} → TTeamCurrencyManagerModuleDescriptor #114271
        ControllerName = StrategicTeamCurrencyManagerController
        PiggyBanks = [ #114275 CurrencyType=1, #114276 CurrencyType=2 ]
```

- `#114248` 的 `PiggyBanks` 长度 **1**；`#114271` 的长度 **2**。两者都是 `T_LIST` of `T_OBJECTREF`，元素 `(id, classId)` 的 classId = **289**（与目标类一致）。
- 两个上层 `TModularUnitDescriptor`（`#114244`、`#114262`）是 4 个“模块化单位”里的 **经典队伍 / 战略队伍** 模板，不是任何一辆车/一个单位；被各自常量单例引用 1 次（详见 [TModularUnitDescriptor.md](TModularUnitDescriptor.md)）。
- `TTeamCurrencyManagerModuleDescriptor` 只有 2 个声明属性：`ControllerName`(1597) + `PiggyBanks`(1598)；两个实例都写满，没有初始金额、收入速率、上限。

### 1.2 “开发用”从哪来？为什么不采用

`core/class_gloss.py:99`：

```python
HAND = {
    ...
    "TPiggyBankDescriptor": "存钱罐描述符（开发用）",
```

那是 `core/class_gloss.py` 手写的**编辑器显示标题**（53/55 行还有 `piggy→存钱罐`、`bank→银行`、`currency→货币` 的机械词根表），不是 schema、不是开发方说明、不是社区资料。相反：

- 3 个实例 **全部有真实入边**，路径都是两个真实队伍模块的 `PiggyBanks`；
- 战略队恰好 2 个池，`CurrencyType` 恰为 **1/2**，与同库资源枚举的政治点/士气点、以及 Army General 战役的 `InitialPoliticalPoints` / `MoralPointsToReach` 对得上（§3.2）；
- EXE 里的 `TCommonGameplayTeamCurrencyManagerLogic`、`TPackSignaux_PiggyBank_*`（信号）、`AddCurrencyValue/SetCurrencyValue` 都是正常玩法/UI 会用的路径；法语串只是一条内部断言（见 §7），不能证明“开发用”。

**结论**：本档不沿用“开发用”；更合理的定位是**队伍级货币池的真实配置对象**。是否“运行期真按这个描述符读”仍待 PGB-01/02 实测（所以 status = `needs_test`，不是 `deep_done`）。

## 2. 三个实例全表

| #id | CurrencyType | 原始记录（hex） | 父对象 → 字段 | 父 ControllerName | top | 解释 |
|---:|---|---|---|---|---:|---|
| **114258** | **未写**（0 属性） | `21010000abababab`（8 B） | `#114248.PiggyBanks[0]` | `TeamCurrencyManagerController` | False | 经典队伍唯一池；缺省最可能=0 → CommandPoints（未测） |
| **114275** | **1** | `21010000580600000300000001000000abababab`（20 B） | `#114271.PiggyBanks[0]` | `StrategicTeamCurrencyManagerController` | False | 强推断=PoliticPoints（政治点） |
| **114276** | **2** | `21010000580600000300000002000000abababab`（20 B） | `#114271.PiggyBanks[1]` | `StrategicTeamCurrencyManagerController` | False | 强推断=MoralPoints（士气点） |

- 三条链的上游见 §1.1；三个父/宿主（`#114248`、`#114271`、`#114244`、`#114262`）在 `TModularUnitDescriptor.md` §2.1 已逐一列过，本档复算一致。
- `#114258` 位于 `#114257 TStateEngineModuleDescriptor` 之后、`#114259 TModernWarfareUniteDescriptorConstantes` 之前（经典队伍块的末尾）；`#114275`/`#114276` 位于 `#114274 TStrategicAllianceDescriptionModuleDescriptor` 之后、`#114277 TAirplanePhysicsConfiguration` 之前（战略队伍块的最后两项）。对象表里 `#114258` 前后没有别的人引用它。
- 三者的对象 id 与 `everything.ndfbin` 解压后偏移：`#114258` @17336541（8 B）、`#114275` @17337789（20 B）、`#114276` @17337809（20 B）；`CurrencyType` 值分别在 @17337801、@17337821（4 B 小端）。全部 `top=False`。

### 2.1 序列化形状（实测字节）

```text
#114258: 21 01 00 00 | ab ab ab ab
          class=0x121(289)  END（无属性）

#114275: 21 01 00 00 | 58 06 00 00 | 03 00 00 00 | 01 00 00 00 | ab ab ab ab
          class=289    prop=0x658(1624) type=0x03(UInt32) value=1       END

#114276: ... 同 #114275，value=02 00 00 00
```

- 属性声明：`prop_id=1624`，`CurrencyType`；Prop 表本身不存值类型，实例值类型是 **0x03 = UInt32**（4 B），schema_reference 也标 `UInt32`。
- 类 id 289 在 375 类中；`TPiggyBankDescriptor` 是**无继承、无 `_ShortDatabaseName`、无 `ClassNameForDebug`、无 `ControllerName`** 的纯配置类——不要照其他 descriptor 的惯例去找名字或 controller。
- 因为 #114258 是 0 属性对象，**“缺字段”与“显式写 0”在字节层不同**（8 B vs 20 B）；引擎是否把它们读成同一个值见 PGB-01。

## 3. 唯一声明属性：`CurrencyType`

| 项 | 值 |
|---|---|
| 属性名 / prop_id | `CurrencyType` / **1624** |
| 声明类型 | `UInt32`；实例类型 0x03（4 B 小端） |
| 填充 | 2/3（66.7%）：`#114275=1`、`#114276=2`；`#114258` 没有该属性 |
| schema 释义 | 「currency类型（直译，含未确认词：currency）」`meaning_source: auto-partial`，`unknown_tokens: [currency]` |
| 全库出现值 | 只有 `1`、`2`；无显式 0/3/更大值可参照 |
| 是否引用 | 否。3/3 对象 0 出边、无 List/MapList/Map；它是标量 |

### 3.1 它是什么：资源种类序号（强推断）

**推断**：`CurrencyType` 是资源枚举的序号，0/1/2 = CommandPoints / PoliticPoints / MoralPoints。证据全部是**同值/同序/同数量旁证**，没有任何 `CurrencyType → TEnumResourceList` 的 NDF 引用边：

| 值 | 资源常量名 | 玩家界面词 | 依据 |
|---:|---|---|---|
| **0** | `Resource_CommandPoints` | Command points（经典模式界面也叫 deployment points，术语对应未实测） | `TEnumResourceList #123124.Values[0]`；`TEugBInteger #123121` 是该资源的命名导出但 **Value 缺失**（深档强推断读 0）；`TModernWarfareResourcesAccesser #19` 没有 Command 字段 |
| **1** | `Resource_PoliticPoints` | Political points | `Values[1]`；`TEugBInteger #123122=1` 导出 `Resource_PoliticPoints`；`ResourcesAccesser #19.PoliticalPointResource=1`；`interface_ingame.dic` hash 133218517214430 = `Political points` |
| **2** | `Resource_MoralPoints` | Morale Points | `Values[2]`；`TEugBInteger #123123=2` 导出 `Resource_MoralPoints`；`ResourcesAccesser #19.MoralPointResource=2`；`interface_ingame.dic` hash 8244040867103446 = `Morale Points` |

支撑细节：

- **`TEnumResourceList #123124`**（class 368，top-level 单例，0 入边，唯一属性 `Values`）的 List 顺序就是 `[Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints]`。
- **TEugBInteger 导出**（见 [TEugBInteger.md](TEugBInteger.md) §2.2 的「资源枚举 0/1/2」）：`#123121` 缺 Value → `Resource_CommandPoints`（深档强推断读 0）；`#123122`=1 → `Resource_PoliticPoints`；`#123123`=2 → `Resource_MoralPoints`。这是另一份独立深档的结论，本档复核了三个值。
- **`TModernWarfareResourcesAccesser #19`**（top-level）只写 `PoliticalPointResource=1`、`MoralPointResource=2`，没有 `CommandPointResource`。注意字段名是 `MoralPointResource`（不是 Morale）。
- **战略队正好两个池、值正好 1/2**：`#114271.PiggyBanks=[#114275(1), #114276(2)]`。Army General 战役场景的 `TStrategicMapInitialisationParameters` 恰有 `InitialPoliticalPoints` 与 `MoralPointsToReach` 两个量（campdyn_* 多份；例：`campdyn_crown_jewel/dfscriptingforalternative1.ndfbin` 的 `#1 InitialPoliticalPoints=50`，`#0/#1 MoralPointsToReach=300`；`campdyn_pusan_pocket` 的 `#0 InitialPoliticalPoints=30`、`#1=100`）。本地化也有 `Political points`、`Morale Points` 的玩法说明。
- **经典队唯一一个池不写字段**：如果缺省=0，就正好落到剩下的 `CommandPoints`；与“经典只有一种队伍货币（部署/指挥点）”一致。

### 3.2 这张推断不能证明什么

- `CurrencyType` 与 `TEnumResourceList`、`TEugBInteger`、`ResourcesAccesser` 之间 **没有 ObjectReference**；也没有任何 schema `enum` 注释。以上只是按值/顺序/场景的交叉推断。
- **缺省=0 未实测**。#114258 不写字段既可能读 0（C++ 零初始化/字段默认），也可能是“唯一池/首项”的特殊默认。TEugBInteger 的 `#123121`（CommandPoints 资源 0）同样缺 Value，说明“省略代表 0”在这个 NDF 里至少出现过一次，但仍非明证。
- **1/2 的运行时效果未实测**。枚举也可能 1-based、或与 `ResourcesAccesser` 的索引不是同一套；能证伪/证实的实验是 **PGB-01 / PGB-02 / PGB-05**。
- 经典模式的界面词是 **deployment points（部署点）**（本地化有多次 “Cost in deployment points…”），而 `TEnumResourceList` 写的是 `Resource_CommandPoints`，Army General 战斗界面才有 “command points（每 4 秒按 cohesion 增长）”。**“CommandPoints”内部名 ↔ 经典“Deployment points”显示词的对应关系未确认**；不要因为名称不同就否定 0 号池，也不要直接断言二者就是同一个东西。

### 3.3 典型样本（逐字节 X 光）

```text
#114258 file offset 17336541  size 8
  21 01 00 00   class_id = 289 (TPiggyBankDescriptor)
  ab ab ab ab   END_MARK → 属性 0 个

#114275 file offset 17337789  size 20
  21 01 00 00   class_id = 289
  58 06 00 00   prop_id = 1624 (CurrencyType)
  03 00 00 00   value type = UInt32
  01 00 00 00   value = 1
  ab ab ab ab   END_MARK

#114276 file offset 17337809  size 20
  ...           同上，value = 2
```

父列表 `#114271` 的 `PiggyBanks` 开头（前 40 B 实测）：

```text
18 01 00 00 | 3d 06 00 00 | 07 00 00 00 | b3 73 00 00 | 3e 06 00 00 | 11 00 00 00 | 02 00 00 00 | 09 00 00 00 | bb bb bb bb | 63 be 01 00 ...
class=280    ControllerName=1597 TableString  "29619"    PiggyBanks=1598  List         len=2     elem=REFERENCE  OREF       #114275 ...
```

（`0x01be63 = 114275`；第二项同理是 `#114276`，classId=289。）

## 4. 引用关系、图与共享

### 4.1 入边/出边全表

| 方向 | 边 | 计数 |
|---|---|---:|
| 入 → #114258 | `#114248 TTeamCurrencyManagerModuleDescriptor.PiggyBanks[0]` | 1 |
| 入 → #114275 | `#114271 TTeamCurrencyManagerModuleDescriptor.PiggyBanks[0]` | 1 |
| 入 → #114276 | `#114271 TTeamCurrencyManagerModuleDescriptor.PiggyBanks[1]` | 1 |
| 出 → 任何 | **无** | 0 |

- 对全部 126,019 个对象递归扫 `ObjectReference`（含 List / MapList / Map 的 key+value）只有这 **3 条入边**；每个 piggybank 入度恰好 **1**。
- 上游 `#114248`、`#114271` 各只有 1 条入边（分别来自 `#114244.Modules`、`#114262.Modules`）；两宿主各被一个 top-level 常量字段引用 1 次。`TModularUnitDescriptor.md` 的 BFS（4 个目标）称闭包 42 个对象 / 20 个类，其中含这 3 个 piggybank。
- 全库 375 类里**只有 `TPiggyBankDescriptor` 声明 `CurrencyType`**。全 NDF 的字符串里 `Piggy`/`Currency` 只命中 `everything`（29575/29590/29619）与 `world.ndfbin`（46/47/167 三个 controller/module 名），没有别的隐藏类。

### 4.2 在 T-34 / 普通单位上找不到

`#19914 T-34-85M`（以及任何 `TUniteAuSolDescriptor` 的 Modules 图）**到不了本类**：0 入边来自单位；`T-34-85M` 闭包与本类交集 = 0（TModularUnitDescriptor 深档已算，本档采信）。在 `/unit` 的单位页只能看到单位模块，不会出现 piggybank。要看它必须从 **表编辑器按类/按 id**，或走 §1.1 的两个 top-level 常量链。

### 4.3 共享：对象级没有，模板级要当心

- **对象级**：3 个 piggybank 各 1 条入边，**没有共享对象**；改 `#114275` 不会从引用图连带改 `#114276`。
- **模板级（推断）**：它们的父 `#114244` / `#114262` 是**全局 Team 级模板**（被 top-level 常量单例各 1 次引用），不是某张地图/某位玩家的实例。若引擎按模板为每支队伍实例化，则改一个 piggybank 会影响**该模式所有队伍/玩家**，而不是某一局某一队。机制未实测（PGB-06），但改前必须意识到这一点。
- 经典/战略之间**没有共享** piggybank 或 manager：`#114248` 与 `#114271` 是不同对象，controller 也不同。唯一跨两个 TModularUnitDescriptor 共享的是 `#114254 LinkAllianceModuleDescriptor`（与本类无关）。

## 5. 怎么用 / 怎么改

### 5.1 定位与读取

- 表编辑器：按类 **`TPiggyBankDescriptor`**（class_id 289，3 行）或按 id `#114258/#114275/#114276`；不要尝试按名字搜（没有 `_ShortDatabaseName`）。
- 命令行只读复核（已实际跑过）：

```powershell
$env:PYTHONIOENCODING='utf-8'
& 'C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe' core\ndf.py data\ndf\everything.ndfbin objects TPiggyBankDescriptor
# #114258 class=TPiggyBankDescriptor top=False
# #114275 ... CurrencyType UInt32 1
# #114276 ... CurrencyType UInt32 2
```

- 从常量链进：`#114243.TeamUnitDescriptor → #114244.Modules[1] → #114248.PiggyBanks[0] → #114258`；`#114259.ModernWarfareStrategicTeamDescriptor → #114262.Modules[1] → #114271.PiggyBanks[0]/[1] → #114275/#114276`。

### 5.2 改“这是哪种货币”

- 只有 `#114275` / `#114276` 有字段可改：把 `CurrencyType` 的 UInt32 在 **1 ↔ 2** 间改（或先做 PGB-02 的互换）。`NdfEditor.set_scalar` 支持 `T_UINT32`，现有字段直接可改。
- 不要写字符串、浮点、class id；不要写 3/0xFFFFFFFF 除非就是在做 PGB-05 的破坏实验。
- 改值只是改“池的货币种类”，**不改池里有多少**。若把战略队的 1/2 改乱，可能出现 HUD 找不到对应池、政治/士气显示异常或读档报错（未测）。

### 5.3 把 `#114258` 从“未写”改成“显式 0”

- 现有 `NdfEditor.set_scalar` 只能改**已存在**的标量，遇到 `#114258` 会 `KeyError`（0 属性对象）。需要：
  1. 重写该对象 OBJE 记录：`class_id=0x121(289) + prop_id=0x658(1624) + 0x03 + u32(0) + 0xABABABAB`（8 B → **20 B**）；
  2. 走 `core/ndf_build.rebuild` 重排 OBJE/CHNK/TOC（不能只原地覆盖，记录变长会挪后面所有 section）；
  3. 备份、只在副本做；先跑 PGB-01。
- 表编辑器的 `set_cell` 记录的是 overlay edits（`table_store.py:567`），对**缺失属性**能否最终落到 NDF 未验证；不要把它当作“已经能补属性”。

### 5.4 增 / 删“存钱罐”

- 父 `PiggyBanks` 是 `T_LIST`（count + 每项 8 B `(obj_id, class_id=289)` 的 REFERENCE/OREF 包装）。增删项必须重写 `#114248`/`#114271` 的对象记录并重建 CHNK/TOC；仓库**没有现成的列表增删序列化器**（`NdfEditor` 只支持标量；`ndf_build.clone_object` 只克隆单个对象并把它加进 TOPO）。
- 若克隆：`core.ndf_build.clone_object` 复制记录 → 新 id 等于当前对象数（本版 126,019；现有最大 id 为 126,018），会写 CHNK 并把它加入 TOPO（原 3 个都是 `top=False`，克隆出来却 top-level）。之后必须手工把父列表改指到新 id，并决定是否保留这个 top-level 副作用。先读 `core/ndf_build.py` 再动手。
- 不建议在没有实测的情况下追加 `CurrencyType=0/3` 或重复 `1/2`（PGB-04/05）。

### 5.5 想改数值去哪里

- 本类**没有**初始金额、上限、收入/消耗速率、胜负阈值。
- Army General：初始政治点/士气阈值在**战役场景**的 `TStrategicMapInitialisationParameters`（`InitialPoliticalPoints`、`MoralPointsToReach`，位于各 `campdyn_*/dfscriptingforalternative1.ndfbin`，如 `campdyn_crown_jewel`、`campdyn_pusan_pocket`），值因战役/阵营而异。本类只选池的种类。
- 经典模式的部署点/指挥点收入、上限等不在本类，需另找场景/规则/引擎常量（本档未定位，见 open_questions）。

### 5.6 改后核对

1. `TPiggyBankDescriptor` 仍 3 个实例；class id 289；CurrencyType 实例类型 0x03；被引用的 `(id, classId)` 第二 u32 仍是 289。
2. `#114248.PiggyBanks` 长度仍 1、`#114271.PiggyBanks` 长度仍 2（或你明确改后的长度）；两个 `#114244/#114262.Modules` 的 `[1]` 仍是 TeamCurrencyManagerModule。
3. 3 个目标仍 `top=False`（除非你明确要克隆并接受 top 变化）。
4. 加载日志/能否进模式；测试按 §10 的一次一个变量。

## 6. 运行期 / EXE / RTTI 证据（只读）

### 6.1 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）

| 位置 | 名称 | 说明 |
|---:|---|---|
| 01EC4498 | `.?AVTPiggyBankDescriptor@IA@Eugen@@` | 本类 RTTI；前后紧邻 `TTeamCurrencyManagerModule@01EC4464`、`TTeamCurrencyManagerModuleDescriptor@01EC44C4` |
| 01EC3780 / 01EC3980 / 01EC39E8 | `TPropertyTraits<evector<refptr<TPiggyBankDescriptor>>>` 等 | **evector<refptr<TPiggyBankDescriptor>>** 的成员 traits —— 与 `PiggyBanks` 是 refptr 容器的形状一致 |
| 01EC4880 | `TPropertyFastAndDumbReadWriteField<evector<refptr<TPiggyBankDescriptor>>>` | 同上，运行时字段读写 |
| 01EA346C / 01EBDB60 | `TPackSignaux_PiggyBank_Listener` / `..._Manager` | 货币池变化信号（On_Signal_PiggyBank_Changed 等） |
| 01EBDF78 / 01EBDFE0 | `TTokenConstructor<HiddenIdentifierFor_CurrencyType>` / `..._CurrencyValue` | 消息 token（CurrencyType/CurrencyValue） |
| 01FA5C54 / 01FA5C90 | `TCommonGameplayTeamCurrencyManagerLogic` / `...IATo3D` | 通用玩法逻辑：队伍货币管理器 |

### 6.2 EXE 字符串（`data/orig/WarGame3.exe.orig`，30,103,040 B）

| 偏移 | 串 | 备注 |
|---:|---|---|
| 0x15b3cf4 | `TPiggyBankDescriptor` | 类名；旁边 `TTeamCurrencyManagerModuleDescriptor` @0x15b3d0c、`PiggyBanks` @0x15b3d34 |
| 0x15b33d8 | `CurrencyType` | 属性名；同一片还有 `TAbstractStockedResourceDescription`、`IncomingRatePerSecond`、`OutgoingRatePerSecond` 等（见 open_questions） |
| 0x15a5490 / 0x15a54bc | `StrategicTeamCurrencyManagerControllerName` / `TeamCurrencyManagerControllerName` | 两 controller 名存在 |
| 0x15ac4e0 | `TeamCurrencyManagerModuleName` | 模块名 |
| 0x1596114 | `_piggybank` | Lua/反射全局名 |
| 0x15a10a0 | `TPiggyBank(%i)` | 运行期对象 tostring/构造 |
| 0x15a10b0 | `TPiggyBank.niveau_reel is read-only` | 运行期属性只读提示；`niveau_reel` 再出现于 0x19aa550 |
| 0x15a10d4 / 0x15a1100 / 0x15a1118 | `_piggybank.TPackSignaux_PiggyBank_Listener` / `_piggybank.PiggyBank` / `TPiggyBank` | 绑定名 |
| 0x19aa4b8 / 0x19aa4f4 / 0x19aa510 | `On_Signal_PiggyBank_Changed` / `DisconnectPiggyBankChanged` / `ConnectPiggyBankChanged` | 变化信号 |
| 0x19aa528 / 0x19aa53c | `AddCurrencyValue` / `SetCurrencyValue` | 运行期读写余额 |
| 0x19aa740 / 0x19aa75c / 0x19aa778 | `DisconnectPiggyBanksChanged` / `ConnectPiggyBanksChanged` / `GetCurrencyPiggyBank` | 多池；按货币取 piggybank |
| 0x19928a7 附近 | `AddMoralPoints` / `AddPoliticalPoints` 等 | 战役加点函数名，与政治点/士气点对应 |
| 0x15ae903 | ` de la PiggyBank: Si vous avez ce message sans avoir trich`（后接 `, reportez-le!`） | 法语内部断言/提示（OCR 式切片），不能证明“开发用” |

**解读**：NDF 的 `TPiggyBankDescriptor` 不是数值本身；运行期存在 `TPiggyBank` 对象、按 `CurrencyType` 取池（`GetCurrencyPiggyBank`）、可 `AddCurrencyValue/SetCurrencyValue`，并有变化信号。`_piggybank` 与 `niveau_reel` 表明游戏暴露了一个只读/调试风格的对象入口，但是否可在正常场景脚本使用未知（PGB-07）。

### 6.3 资源枚举旁证链（详见 §3.1）

`TEnumResourceList #123124.Values = [Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints]` → `TEugBInteger` 的命名导出（`#123121` 缺 Value=CommandPoints≈0、`#123122`=1、`#123123`=2）→ `TModernWarfareResourcesAccesser #19`（Political=1、Moral=2）→ 战略队 piggybank 1/2。**这是“按值对齐”，不是对象引用**。

## 7. 与相邻类的区分

| 类 / 对象 | 与本类的关系 | 不要混淆 |
|---|---|---|
| `TTeamCurrencyManagerModuleDescriptor`（2 实例 `#114248/#114271`） | **直接消费者**：`PiggyBanks` 列表的拥有者；只有 `ControllerName`+`PiggyBanks` | 不要把它当 piggybank；它没有金额/速率字段。两实例 controller 不同（经典 vs 战略） |
| `TModularUnitDescriptor`（`#114244/#114262`） | 队伍级宿主：`Modules[1]{TeamCurrencyManagerModule}` 指向上面两个 manager | 不是可部署单位，不在 T-34 图；其 deep 档见本目录 |
| `TUniteDescriptorConstantes #114243`、`TModernWarfareUniteDescriptorConstantes #114259` | 上游 top-level 常量；字段 → `TModularUnitDescriptor` | 不要改错常量（还含 ghost/airport 等） |
| `TEnumResourceList #123124`、`TEugBInteger #123121–#123123` | 资源枚举的**旁证**：0/1/2 → Command/Politic/Moral | 0 条 NDF 边连到 piggybank；`#123122=1` 同时被 dico/曲线共享，改它会连锁（见 TEugBInteger.md） |
| `TModernWarfareResourcesAccesser #19` | Political=1、Moral=2 的旁证 | 它没有 Command 字段；不是 piggybank；0 入边 |
| `TStrategicMapInitialisationParameters`（战役场景） | Army General 的初始政治点/士气阈值 | 字段不是 piggybank；只在 scenario 的 ndfscripting |
| `TModernWarfareSupplyDescriptor` / `TModuleModernWarfareSupplyDescriptor` | 名字都像“补给/资源”，但那是补给速率/成本 | 与本类无引用、无同族关系；本类不管补给 |
| `TResourceTexture` / `TResourceMultiMaterialMesh` / `TResourceAnimationMapHolder` 等 | 只是名字带 Resource | 资源图/网格/动画，与货币无关 |
| `TTeamDeckModuleDescriptor`、`TWargameTeamProductionModuleDescriptor`、`TTeamStrategicActionModuleDescriptor` | 同属队伍模块，但不是货币 | 没有 PiggyBanks |

## 8. 坑（改前必读）

1. **“开发用”是手写显示标题**（`core/class_gloss.py:99`），不是事实。别因此跳过它，也别用它证明测试专用。
2. **它不是数值**：没有初始金额、收入、上限、名字。改 `CurrencyType` 只改“哪种货币”，不改数值；数值在别处（Army General 的初始值在战役场景）。
3. **#114258 是 0 属性对象**，不是 `CurrencyType=0`。缺省是否读 0 未测；`NdfEditor.set_scalar` 不能补缺失字段，需要重写 20 B 记录 + `ndf_build.rebuild`。
4. **不要把 0/1/2 说成已证**：0/1/2 映射来自 TEnumResourceList/TEugBInteger/ResourcesAccesser 的同值旁证；没有任何 `CurrencyType → 资源枚举` 引用边。写入 3/0xFFFFFFFF 非法性未知。
5. **不要跨模式借用**：经典 `#114248` 1 个（未写）；战略 `#114271` 2 个（1、2）。两个 controller 不同；不要把战略的两个 piggybank 配给经典 TeamCurrencyManagerController。
6. **静态不共享 ≠ 改一个只影响一队**：3 个对象各 1 条入边；父链是全局 Team 模板（top-level 常量单例各引用 1 次）。若按模板实例化，所有该模式队伍/玩家都受影响（PGB-06）。
7. **没有名字**：类里没有 `_ShortDatabaseName`/`ClassNameForDebug`；仅能按 id 或类表行找。
8. **PiggyBanks 的元素是 OREF（classId 必须 289）**，不是字符串键/槽名，不是 MapList。列表是内联 `T_LIST`，增删长度要重建对象记录。
9. **不要从 T-34/普通单位链找**：0 个入边来自单位；入口是常量 → TModularUnitDescriptor → module → PiggyBanks。
10. **列表顺序**：`[0]=#114275(1)、[1]=#114276(2)`。按 CurrencyType 找还是按 index 取未测（PGB-03）；换顺序 ≠ 换值。
11. **克隆有 top-level 副作用**：`ndf_build.clone_object` 会把新对象加进 TOPO（原 3 个 top=False）；父列表不会自动改指。仓库无现成 list 序列化器。
12. **不要把 `TModernWarfareResourcesAccesser #19` / `TEnumResourceList #123124` 当本类字段或引用**：它们只是同值旁证。
13. **资源/补给类名字混淆**：`TResourceTexture`、`TResourceMultiMaterialMesh`、`TModernWarfareSupplyDescriptor` 都与本类无关；`CurrencyType` 全库只有本类声明。
14. **运行期 `_piggybank`/`TPiggyBank`/信号不是 NDF 类**：NDF 只有 `TPiggyBankDescriptor` + 两个 `TTeamCurrencyManagerModuleDescriptor`；别把运行期行为当 NDF 字段。
15. **执行 `core/ndf.py` 时用 `objects TPiggyBankDescriptor`**（本档实际输出三行）；若用 `ndf_explore.py` 的 `class-objs` 只能看到 id，不显示属性。

## 9. 证据摘要（所有数字可复算）

- `schema_reference.json` → `TPiggyBankDescriptor`：objects=3；CurrencyType UInt32，used 2/total 3，fill 0.667，samples `1`,`2`，meaning “currency类型（直译……）”。
- `everything.ndfbin`：SHA-256 `6b829a65…dc2c8`，1,578,004 B；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top；class_id 289；prop_id 1624；3 实例 #114258/#114275/#114276（均 top=False）。
- 3 实例偏移/大小/字面字节：见 §2.1、§3.3。
- 入边恰好 3 条：#114248.PiggyBanks[0]→#114258；#114271.PiggyBanks[0]→#114275；#114271.PiggyBanks[1]→#114276；出边 0；每个入度 1。
- 父模块声明仅 `ControllerName`(1597)、`PiggyBanks`(1598)；`#114248.ControllerName` → STRG 29590 = `TeamCurrencyManagerController`，`#114271.ControllerName` → STRG 29619 = `StrategicTeamCurrencyManagerController`。
- 上游：#114244.Modules[1]→#114248（#114244 由 #114243.TeamUnitDescriptor 指向）；#114262.Modules[1]→#114271（#114262 由 #114259.ModernWarfareStrategicTeamDescriptor 指向）；四宿主 top=True。
- 全 VFS：12,093 个 `.ndfbin` 全解析；唯一含类文件 `pc/ndf/patchable/gfx/everything.ndfbin`（3 实例）；其它 0。字符串扫描：`world.ndfbin` 仅 3 个 controller/module 名。
- RTTI：见 §6.1（01EC4498 等）；EXE 串：见 §6.2（0x15b3cf4 等）。
- 枚举旁证：`TEnumResourceList #123124` 三项；`TEugBInteger #123121（缺）/ #123122=1 / #123123=2`；`ResourcesAccesser #19` Political=1、Moral=2；场景 `TStrategicMapInitialisationParameters.InitialPoliticalPoints/MoralPointsToReach`；`.dic` 的 Political points / Morale Points / Command points。
- 旧浅层 docs（00-overview、03-visual、05-identity-logic） grep Piggy/Currency 0 命中；社区仓库（WGRD-Mod-Toolkit-src 的 parameters、rd_mod-src 全仓等）0 命中；web_search 无相关结果。

## 10. 测试规格（全部 `not_run`，由 lead 统一测试通道执行）

> 共同前提：**备份 `everything.ndfbin`，每实验用独立副本；不碰原版；每次只改一个变量**。本子 Agent 不启动游戏。

| ID | 要验证什么 | 操作 | 判读 |
|---|---|---|---|
| **PGB-01** `missing-currencytype-default` | #114258 缺字段是否=显式 0 | 三副本：A 原样；B 给 #114258 补 `CurrencyType=0`；C 补 `=2`（重写 20 B OBJE + rebuild）。进经典 Wargame 遭遇战，读开局/增长/部署扣减/HUD 与加载日志 | B≡A 而 C 变 → 缺失=0；B 报错而 A 正常 → 缺失非 0；三者同 → 字段未被经典 manager 按值消费 |
| **PGB-02** `swap-strategic-currencytypes` | 1/2 的运行时语义 | 只把 #114275 1→2、#114276 2→1（顺序不变）。进 Army General 战役（2nd Korean War / Busan Pocket / campdyn_crown_jewel），看政治点/士气点 HUD、买兵/Refit、阈值 | 两栏对调 → 1=Political、2=Moral 实证；只一项异常 → 精确匹配；全无非变化 → 可能按位置而非 CurrencyType |
| **PGB-03** `piggybanks-order-only-swap` | 列表顺序是否参与寻址 | 只交换 #114271.PiggyBanks 两元素（[0]=#114276、[1]=#114275），值不动。进战役读 HUD | 无变化 → 按 CurrencyType 查；对调 → 按 index；异常 → 顺序有约束 |
| **PGB-04** `remove-or-add-strategic-pool` | 两个池是否都必须 / 0 号池能否被战略队识别 | A：删 #114271.PiggyBanks 的 #114276；B：clone 一个 piggybank 改成 CurrencyType=0 并追加进 #114271 列表（2→3 项）。分别进战役 | 删后可玩但无士气点 → 池可缺省；崩溃/读档失败 → 必须都有；追加 type0 被用 → 0 也受 team manager 管 |
| **PGB-05** `invalid-currencytype` | 枚举封闭性 | #114276.CurrencyType 依次改 0、3、0xFFFFFFFF（独立副本）；也试 #114275 1→0 | 2→0 后士气点消失/数值异动 → 0 合法；3/无限报错或忽略 → 封闭；全无变化 → 未被消费 |
| **PGB-06** `global-template-two-teams` | 全局模板 vs per-team 拷贝 | 改 #114275 1→2，开 2 人热座/双队 Army General，比较双方 HUD（可选 `_piggybank` 读两队） | 双方同时变 → 全局模板；仅一方 → per-team 拷贝；无法分辨 → 配合 PGB-07 |
| **PGB-07** `lua-piggybank-api` | `_piggybank` / TPiggyBank 是否可在场景脚本用 | 在一次性副本/新档尝试取 `_piggybank`、调用 `AddCurrencyValue/SetCurrencyValue`、读 `niveau_reel`、`GetCurrencyPiggyBank`；先做无害存在性检查 | 能按 1/2 读写不同池并改 HUD → 映射与读写接口实证；不可访问/只读 → 仅开发/控制台；`niveau_reel` 只读符合 EXE 串 |

## 11. 未知项 / 待验证

- `CurrencyType` 的 0/1/2 是否就是 TEnumResourceList 的 0=CommandPoints、1=PoliticPoints、2=MoralPoints（无引用边、无 schema enum；也可能 1-based 或另一枚枚举）。**PGB-02/05**。
- #114258 缺失是否读 0，还是“默认/首项”的特殊语义；显式 0 与缺失是否等价（**PGB-01**）。
- 经典队唯一池到底是 deployment points（部署点）还是 command points（命令点）？界面术语与内部 `Resource_CommandPoints` 的对应未定；Army General 战场指挥点与经典部署点是否共用 0 号池。
- 战略队没有 CommandPoints 池：Army General 战场内指挥点是否由 per-battlegroup / 别的机制管理，而非这两个 piggybank。
- PiggyBanks 顺序是否参与寻址（**PGB-03**）；是否允许重复 CurrencyType / 多池（**PGB-04**）。
- 两个 ControllerName 的具体实现、`GetCurrencyPiggyBank` 是枚举查还是遍历、`TCommonGameplayTeamCurrencyManagerLogic` 的哪条分支消费这些描述符——需反编译。
- 运行期 `niveau_reel` 的含义（“实际水位/当前余额”？）与专为只读的原因；`_piggybank` 是否正常场景可见，还是仅开发控制台。
- 法语断言（0x15ae903）是防作弊断言还是开发日志；“开发用”标签的真实来源（本档只确认它是 `class_gloss.py` 手写标题）。
- EXE 的 `TAbstractStockedResourceDescription`（CurrencyType / IncomingRatePerSecond / OutgoingRatePerSecond）是一个运行期类还是残留结构；它与 TPiggyBankDescriptor 是否共用“货币/资源”概念。
- 是否有战役脚本/存档/运行期动态新建其它 TPiggyBankDescriptor（静态 VFS 扫描只有 3 个）。
- 真实数值（初始政治点、士气阈值、点数收支）在哪些数据里，以及本类消费者是否只读完 CurrencyType 后把余额放在运行期对象（**PGB-02/07** 与反编译）。
- 是否有更晚版本/其它 Eugen 作品仍保留本类、修改本类；当前只有这一版 VFS 与 3 个实例，社区无资料。

## 12. 来源与检索记录

- `data/reports/schema_reference.json` → `TPiggyBankDescriptor`、`TTeamCurrencyManagerModuleDescriptor`；`data/reports/schema_classes.json`；`data/schema/unit_schema/class_schema_all.json`；`docs/UNIT_SCHEMA.md` L464、L488、L572–586。
- `data/ndf/everything.ndfbin` 只读解析（`core/ndf.py`）：sha256、class_id 289、prop_id 1624、3 实例原始字节/偏移；`core/ndf_explore.py` / `core/nest_graph.py` 对象与引用模型。
- 全 VFS 扫描（`core/game_data.py` + `core/ndf.py`；12,093 个 `.ndfbin` 全解析；`data/reports/vfs_index.json`）；另全 NDF 字符串扫 `Piggy`/`Currency`（`world.ndfbin` 46/47/167）。
- [TModularUnitDescriptor.md](TModularUnitDescriptor.md)（§1、§2.1、§3–§4、MOD-T6）；[TEugBInteger.md](TEugBInteger.md) §1.2/§2.2（资源 0/1/2）、§7.1；[TEugBListPBaseClass.md](TEugBListPBaseClass.md) §3.5；[TEugBFloat.md](TEugBFloat.md)。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（对象/值、T_UINT32、T_LIST、OBJECTREF 8 B、稀疏实例）；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4；`docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_QA.md`。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6581–6582、L7461–7462、L7664–7669、L7694–7702、L13859–13860。
- `data/orig/WarGame3.exe.orig` 只读字符串（偏移见 §6.2；30,103,040 B）。
- `TEnumResourceList #123124`、`TEugBInteger #123121/#123122/#123123`、`TModernWarfareResourcesAccesser #19` 的只读复核；战役场景 `pc/ndf/patchable/scenario/campdyn_*/dfscriptingforalternative1.ndfbin` 的 `TStrategicMapInitialisationParameters`（campdyn_crown_jewel、campdyn_pusan_pocket 等）。
- 本地化 `pc/localisation/us/localisation/interface_ingame.dic`（Political points hash 133218517214430、Morale Points hash 8244040867103446）、`interface_outgame.dic`（Command points hash 4299448410285981）；`data/reports/schema_audit.json`（us 325 dic / 11,992 keys）。
- `core/class_gloss.py` L53/55/99（“开发用”只是 HAND 手写标题）；`archive/shelved/projects/editor/zh_labels.json`、`archive/shelved/bigmek_data/schema/component_audit.json`（旧计数 3/1、samples [1,2]）。
- **检索无结果**：`docs/modules/00-overview.md`、`03-visual.md`、`05-identity-logic.md` grep PiggyBank/Currency 0 命中；`archive/research/WGRD-Mod-Toolkit-src/.../parameters/*.md`（12 篇）与 `archive/research/rd_mod-src` 全仓（*.md/*.py/*.json）grep 本类关键词 0 命中；`WGRD-Mod-Manager-src`、`WRG-Patcher-src` 同类 0；web_search（2026-12-22，查询 `TPiggyBankDescriptor`、`TTeamCurrencyManagerModuleDescriptor`、`PiggyBanks CurrencyType Wargame`、`TeamCurrencyManagerController`、`StrategicTeamCurrencyManagerController` 等）只返回无关的通用 PiggyBank API/财务页面，**未找到任何 WGRD 社区对本类的字段级说明**。
- 旧浅层 `docs/modules/DEEP_COVERAGE.md` L235 用了“存钱罐描述符（开发用）”；那是本档要去掉的口径，不是资料。

---

**本档增量（相对旧资料）**：首次把 3 个实例的完整字节/偏移、唯一属性 `CurrencyType` 的物理类型与填充、0 出边/3 入边、父子链与 top 标志全部复核；明确“开发用”仅为 `class_gloss.py` 手写标题；给出 0/1/2 资源枚举的强推断与全部旁证；把 Army General 的 Political/Moral 点、经典队伍的缺失字段联系起来；给出 7 个可执行实验规格（均 `not_run`）与剩余未知。**未改任何其它文件。**
