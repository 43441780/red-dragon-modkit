# TTeamCurrencyManagerModuleDescriptor — 队伍货币管理器模块（2 实例：经典 1 池 / 战略 2 池）

> **状态**：`needs_test` · **置信度**：`推测`（结构 / 计数 / 引用 / 序列化 = 确定；`ControllerName` 如何被分派、`PiggyBanks` 如何被寻址、`CurrencyType` 语义 = 强推断 / 未实测）
> **档案**：[TTeamCurrencyManagerModuleDescriptor.json](../../../data/modules/deep/TTeamCurrencyManagerModuleDescriptor.json) · 2026-12-22 · `deep-teamcurrency`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,258 top-level / 30,362 strings）全量只读复核；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；全 VFS 12,093 个 `.ndfbin` 只读扫描；另读 `data/orig/WarGame3.exe.orig`、`archive/shelved/reverse_engineering/re_rtti.txt` 的只读字符串 / RTTI。**本轮不启动游戏、不写 NDF；`tests` 全部 `not_run`。**
> **Timeline**：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`（goal 保持 paused，未调 update_goal）

## 0. 一句话

`TTeamCurrencyManagerModuleDescriptor` 是挂在 **`TModularUnitDescriptor.Modules` 槽 `TeamCurrencyManagerModule`** 上的“队伍货币管理器”模块描述符，**只有两个声明属性**：

| 属性 | 内容 | 经典队伍 `#114248` | 战略队伍 `#114271` |
|---|---|---|---|
| `ControllerName` | 控制器实现名（STRG 索引） | `TeamCurrencyManagerController` (29590) | `StrategicTeamCurrencyManagerController` (29619) |
| `PiggyBanks` | 这个队伍管理的货币池列表 → `TPiggyBankDescriptor` | `[#114258]`（该池 0 属性，**没写** CurrencyType） | `[#114275 (CurrencyType=1), #114276 (CurrencyType=2)]` |

它是**配置不是钱**：没有金额、收入速率、上限、初始值、显示名。全库仅 **2 个实例**，各自只被一个队伍模板引用（1 条入边），总共只引用 3 个 `TPiggyBankDescriptor`（3 条出边）。**没有对象级共享**；但两份都是全局队伍模板（不是每队一份）。T-34-85M `#19914` 的引用闭包与本类 **0 交集**。

## 1. 它做什么 / 它在哪

### 1.1 角色

`TTeamCurrencyManagerModuleDescriptor` 是一个轻量“模块记录”：把 **用哪个控制器**（`ControllerName`）和 **管理哪些货币池**（`PiggyBanks` → `TPiggyBankDescriptor`）绑定在一起，挂在 `TModularUnitDescriptor` 的模块表里。

- 全库只有 `#114248`、`#114271` 两个实例（class index **280**，`0x118`），都 `top=False`，各自 **1 条入边**（来自 `TModularUnitDescriptor` 的 `Modules[1]{TeamCurrencyManagerModule}`）和 **1 个 / 2 个**`PiggyBanks` 子对象。
- 运行期对应的 C++ 类名在 EXE / RTTI 中可见：`TTeamCurrencyManagerModule`（`0x01EC4464`）、`TTeamCurrencyManagerModuleDescriptor`（`0x01EC44C4`）、`TCommonGameplayTeamCurrencyManagerLogic` / `…IATo3D`（`0x01FA5C54` / `0x01FA5C90`）。更外层的 TPiggyBank 有 `AddCurrencyValue`、`SetCurrencyValue`、`niveau_reel`、`ConnectPiggyBanksChanged`、`DisconnectPiggyBanksChanged`、`GetCurrencyPiggyBank` 等运行时字符串。
- 本类**没有** 初始金额 / 收入速率 / 上限 / 显示名 / `_ShortDatabaseName`；不要按别的模块描述符的经验去找这些字段。政治点 / 士气点的初始值与阈值在战役场景的 `TStrategicMapInitialisationParameters`（如 `InitialPoliticalPoints`、`MoralPointsToReach`）等别处。

### 1.2 两条链（全部，无第三处）

```text
经典 Wargame 队伍：
TUniteDescriptorConstantes #114243 (top, 0 入边)
└─ TeamUnitDescriptor → TModularUnitDescriptor #114244 (WargameTeamUnitDescriptor, top, 8 槽)
   └─ Modules[1] {TeamCurrencyManagerModule} → TTeamCurrencyManagerModuleDescriptor #114248
        ControllerName = TeamCurrencyManagerController           (STRG 29590)
        PiggyBanks = [ #114258 TPiggyBankDescriptor ]            ← 0 属性（没写 CurrencyType）

Army General / ModernWarfare 战略队伍：
TModernWarfareUniteDescriptorConstantes #114259 (top, 0 入边)
└─ ModernWarfareStrategicTeamDescriptor → TModularUnitDescriptor #114262 (WargameStrategicTeamUnitDescriptor, top, 5 槽)
   └─ Modules[1] {TeamCurrencyManagerModule} → TTeamCurrencyManagerModuleDescriptor #114271
        ControllerName = StrategicTeamCurrencyManagerController (STRG 29619)
        PiggyBanks = [ #114275 CurrencyType=1, #114276 CurrencyType=2 ]   ← 2 个池
```

- 两条链的槽键都是 `TeamCurrencyManagerModule`（同一个 TableString `STRG[29575]`），槽值是 `ObjectReference`，classId 都=**280**（本类）。
- `#114248` 与 `#114271` 是**同一类的两个独立对象**（不是同一个对象被两处引用），`PiggyBanks` 也不共享。
- 上层两个 `TModularUnitDescriptor` 不是可部署单位（无 `ApparenceModel` / `Position` / 武器等）；它们分别被两个常量单例的对应字段唯一引用（详见 [TModularUnitDescriptor.md](TModularUnitDescriptor.md)）。

### 1.3 它不管什么

| 你可能会想找 | 实际在哪里 |
|---|---|
| 这是哪种货币 | 子对象 `TPiggyBankDescriptor.CurrencyType`（`#114275`=1、`#114276`=2；`#114258` 没写） |
| 货币当前余额 / 增加 / 设值 | 运行期 `TPiggyBank`（`niveau_reel` 只读；`AddCurrencyValue`/`SetCurrencyValue`） |
| 政治点 / 士气点初始值 | 战役场景 `TStrategicMapInitialisationParameters`（`InitialPoliticalPoints`、`MoralPointsToReach` 等） |
| “这是哪支队伍 / 在哪个世界层” | 上层 `TModularUnitDescriptor`（`_ShortDatabaseName`、`DescriptorId`、`WorldIndex`、`Modules`） |
| 显示名字 / 图标 | 本类没有；HUD 名字来自本地化（如 `Political points`、`Morale Points`） |

## 2. 两个实例全表

| #id | top | class idx | 记录偏移 (doc.data) | 记录字节 | ControllerName (STRG idx → 值) | PiggyBanks (len → 子对象) | 宿主 | 入边 |
|---:|---:|---:|---:|---:|---|---|---|---|----|
| **114248** | False | 280 | 17336233 | 48 | 29590 → `TeamCurrencyManagerController` | 1 → `#114258`（0 属性，CurrencyType 未写） | 经典队伍 `TModularUnitDescriptor #114244` | `#114244.Modules[1]{TeamCurrencyManagerModule}` |
| **114271** | False | 280 | 17337665 | 64 | 29619 → `StrategicTeamCurrencyManagerController` | 2 → `#114275(1)`、`#114276(2)` | 战略队伍 `TModularUnitDescriptor #114262` | `#114262.Modules[1]{TeamCurrencyManagerModule}` |

分布统计：class 计数 2；并列计数排名 **208 / 375**（24 个类同为 2 个实例；231 个类 ≥2）；2 个声明属性均 **2/2 填充（100%）**、无未知属性；**top-level 0/2**；入边 **2**、出边 **3**、闭包 **5 对象 / 2 类**；对象级共享 **0**。

### 2.1 序列化 X 光（实测字节，`doc.data` 偏移，含 40 B 文件头）

NDF 对象记录 = `class_id u32` + 每个属性 `(prop_id u32, typed value)` + `END_MARK 0xABABABAB`。

**`#114248`（@17336233，48 B）**

```text
18 01 00 00   class = 280 (0x118)
3d 06 00 00   prop 1597 (ControllerName)
07 00 00 00   type 7 (TableString)
96 73 00 00   STRG[29590] = "TeamCurrencyManagerController"
3e 06 00 00   prop 1598 (PiggyBanks)
11 00 00 00   type 0x11 (List)
01 00 00 00   count = 1
09 00 00 00   T_REFERENCE 包装
bb bb bb bb   T_OBJECTREF
52 be 01 00   object id = 114258
21 01 00 00   class id = 289 (TPiggyBankDescriptor)
ab ab ab ab   END
```

**`#114271`（@17337665，64 B）**

```text
18 01 00 00   class = 280
3d 06 00 00   prop 1597 (ControllerName)
07 00 00 00   type 7 (TableString)
b3 73 00 00   STRG[29619] = "StrategicTeamCurrencyManagerController"
3e 06 00 00   prop 1598 (PiggyBanks)
11 00 00 00   type 0x11 (List)
02 00 00 00   count = 2
09 00 00 00 bb bb bb bb 63 be 01 00 21 01 00 00    → (114275, 289)
09 00 00 00 bb bb bb bb 64 be 01 00 21 01 00 00    → (114276, 289)
ab ab ab ab   END
```

要点：

- `PiggyBanks` 每项在物理上是 **16 B**：`0x09`（Reference 包装）→ `0xBBBBBBBB`（ObjectReference）→ `u32 id` + `u32 classId(=289)`。`ndf.py` 解析后的元素 `type=ObjectReference`，`value=(id, class_id)`，`length=8`。
- 常用补丁位置（`doc.data` 绝对偏移）：`#114248.ControllerName` 值 **17336245**；`#114271.ControllerName` 值 **17337677**；`#114248.PiggyBanks` count **17336257**；`#114271.PiggyBanks` count **17337689**；`#114271` 两个项块起于 **17337693**（各 16 B）；`#114275.CurrencyType` 值 **17337801**；`#114276.CurrencyType` 值 **17337821**。
- 宿主槽：`#114244.Modules[1]` 与 `#114262.Modules[1]` 都是单键 `T_MAP`：key `TableString STRG[29575]`=`TeamCurrencyManagerModule`，value `ObjectReference classId=280`，分别→`114248`/`114271`（值里 8 B raw 的起点在 `doc.data` 17335757 / 17337146）。

## 3. 两个声明属性（全部）

schema_reference 的一致结果：`objects=2`；`ControllerName`（prop 1597，TableString，used 2/2，fill 1.0，samples 29590/29619，meaning “模块控制器名”，`meaning_source=curated`）；`PiggyBanks`（prop 1598，List，used 2/2，fill 1.0，samples `List[1]`/`List[2]`，`meaning_source=auto-partial`）。两属性在磁盘上都是 2/2 存在。

### 3.1 `ControllerName`（prop 1597，TableString，4 B STRG 索引）

- **含义**：模块控制器名。引擎按这个字符串找到/装配实现；本类两个实例恰好用两个不同控制器名，所以推断这是 **经典 vs 战略** 行为差异的来源（未实测）。
- **典型值**：
  - `#114248` → STRG[**29590**] = `TeamCurrencyManagerController`
  - `#114271` → STRG[**29619**] = `StrategicTeamCurrencyManagerController`
  - EXE 的**注册名表**同时有 `StrategicTeamCurrencyManagerControllerName`（`0x15a5490`）和 `TeamCurrencyManagerControllerName`（`0x15a54bc`）；另有 `TeamCurrencyManagerModuleName`（`0x15ac4e0`）。`TModularUnitDescriptor` 那条链上的 12 个不同 `ControllerName` 都能在 EXE 命中（见 TModularUnitDescriptor 深档），这只能证明名字被登记，不能证明任意新名字会被接受。
- **改法**：`ControllerName` 是 **4 B 的 STRG 索引**，不是字面量。
  - 两个已有名字互换：直接原地写 4 B（例：把 `#114248` 的 17336245 处 `96 73 00 00` 改成 `b3 73 00 00` 即 29590→29619）。
  - 新名字：先 `core/ndf_build.add_string(cont, "YourController")` 得新索引，再把它写进该 4 B；`add_string` 会改 STRG 并 `rebuild`。
  - `NdfEditor.set_scalar` **不支持 TableString**（只支持 Bool / Int / Float），不能用它改这里。
- **不要**：自造未注册 controller；把经典队改成战略控制器或反之（除非在做 `TCM-01/02`）；认为它决定池数或金额。

### 3.2 `PiggyBanks`（prop 1598，List，2/2，长度 1 / 2）

- **含义**：该队伍管理的**货币池列表**，元素是指向 `TPiggyBankDescriptor`（class 289）的对象引用。每个池的 `CurrencyType` 标明“是哪种资源”。
  - 同库资源枚举旁证（详见 [TPiggyBankDescriptor.md](TPiggyBankDescriptor.md) §3.1）：`TEnumResourceList #123124` 的 `Values=[Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints]`；`TEugBInteger #123121/#123122/#123123`=0/1/2；`TModernWarfareResourcesAccesser #19` 的 `PoliticalPointResource=1`、`MoralPointResource=2`。→ **强推断 0=CommandPoints（经典部署点）、1=PoliticPoints、2=MoralPoints**；CurrencyType→资源没有直接 NDF 引用边。
- **典型值**：
  - `#114248` → `[#114258]`（`#114258` 是 **0 属性对象**，没有 `CurrencyType`；按“省略=0”的同类约定疑为默认 0，未实测）。
  - `#114271` → `[#114275 (CurrencyType=1), #114276 (CurrencyType=2)]`。
  - 全库 3 个 `TPiggyBankDescriptor` 全部且仅在这里出现，每个入度 1、top=False。
- **它是普通列表，不是 map**：没有槽名；每项 `(id, classId)` 的 classId 必须=289。不要套 `Modules` 的 MapList 形状。
- **改法**：
  - 改“池的种类”→ 改子对象 `CurrencyType`（`#114275` 在 17337801、`#114276` 在 17337821；UInt32，可用 `NdfEditor.set_scalar`）。
  - 换顺序 → 交换 16 B 项块（`#114271` 项块起于 17337693）。顺序是否参与寻址未测（见 `PGB-03`）。
  - 增 / 删项 → 要改 count 并重写整条对象记录（记录尺寸会变），再 `core/ndf_build.rebuild` 重算各 section 偏移/TOC；仓库**没有**现成的列表增删 API。删/加池会改变 HUD/玩法，先在一次性副本里测。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（全库恰好 2 条）

| 目标 | 来源 | 路径 | 备注 |
|---|---|---|---|
| `#114248` | `TModularUnitDescriptor #114244` | `Modules[1]{TeamCurrencyManagerModule}` | 单键 T_MAP；key STRG 29575；value classId 280 |
| `#114271` | `TModularUnitDescriptor #114262` | `Modules[1]{TeamCurrencyManagerModule}` | 同上 |

上一层：`#114243.TeamUnitDescriptor→#114244`；`#114259.ModernWarfareStrategicTeamDescriptor→#114262`（两个常量单例自身 0 入边、top-level）。全库遍历所有 `T_LIST / T_MAP / T_MAPLIST / ObjectReference` 后**没有其它入边**；没有任何 `TModuleSelector`。

### 4.2 出边（全库恰好 3 条）

| 来源 | 路径 | 目标 | 目标属性 |
|---|---|---|---|
| `#114248` | `PiggyBanks[0]` | `#114258 TPiggyBankDescriptor` | 0 属性（没写 CurrencyType） |
| `#114271` | `PiggyBanks[0]` | `#114275 TPiggyBankDescriptor` | `CurrencyType=1` |
| `#114271` | `PiggyBanks[1]` | `#114276 TPiggyBankDescriptor` | `CurrencyType=2` |

三个 piggybank 各只有这 1 条入边（详见 TPiggyBank 深档：入边 3 条全来自本类）。

### 4.3 共享

- **对象级：没有共享。** 5 个对象（2 manager + 3 piggybank）入度都=1；两个 manager 不共享 piggybank；两个 piggybank 也互不引用。
- **模板级：是全局的。** `#114248` 是经典 Wargame 队伍的**唯一**模板块，`#114271` 是 Army General 战略队伍的**唯一**模板块（各由常量单例唯一引用）。改一个字段会影响该模式的所有队伍 / 所有对局。
- 顺带：两个 `TModularUnitDescriptor` 之间共享的是 `LinkAlliance #114254`（与本类无关，见 TModularUnitDescriptor 深档）。

### 4.4 T-34 / 普通单位

**不可达（0 条路径）**。T-34-85M `#19914` 的引用闭包与 `{#114248,#114258,#114271,#114275,#114276}` 交集为 0。两个 manager 只从队伍模板来；不要把本类或 piggybank 挂进普通单位 `Modules`。

### 4.5 闭包

从 `{#114248,#114271}` BFS：**5 对象 / 2 类**（`TTeamCurrencyManagerModuleDescriptor`、`TPiggyBankDescriptor`），最大深度 1（manager → piggybank；piggybank 无出边）。

## 5. EXE / RTTI 静态证据（只读，未执行）

`data/orig/WarGame3.exe.orig`（30,103,040 B）字节串扫描：

| 偏移（十进制 / 十六进制） | 内容 |
|---:|---|
| 22697104 / 0x15a5490 | `StrategicTeamCurrencyManagerControllerName` |
| 22697148 / 0x15a54bc | `TeamCurrencyManagerControllerName` |
| 22725856 / 0x15ac4e0 | `TeamCurrencyManagerModuleName` |
| 22754264 / 0x15b33d8 | `CurrencyType` |
| 22756596 / 0x15b3cf4 | `TPiggyBankDescriptor` |
| 22756620 / 0x15b3d0c | `TTeamCurrencyManagerModuleDescriptor` |
| 22756660 / 0x15b3d34 | `PiggyBanks` |
| 26911928 / 0x19aa4b8 | `On_Signal_PiggyBank_Changed` |
| 26911988 | `DisconnectPiggyBankChanged` · 26912016 `ConnectPiggyBankChanged` |
| 26912040 | `AddCurrencyValue` · 26912060 `SetCurrencyValue` · 26912080 `niveau_reel` · 26912092 `TPiggyBank` |
| 26912576 | `DisconnectPiggyBanksChanged` · 26912604 `ConnectPiggyBanksChanged` · 26912632 `GetCurrencyPiggyBank` |
| 28038008 / 0x1abd378 | `TTokenConstructor<UTHiddenIdentifierFor_CurrencyType>` |
| 28038112 / 0x1abd3e0 | `TTokenConstructor<UTHiddenIdentifierFor_CurrencyValue>` |

RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：

| 行 | 地址 | 名字 |
|---|---:|---|
| L7694 | 01EC4464 | `.?AVTTeamCurrencyManagerModule@IA@Eugen@@` |
| L7696 | 01EC44C4 | `.?AVTTeamCurrencyManagerModuleDescriptor@IA@Eugen@@` |
| L7695 | 01EC4498 | `.?AVTPiggyBankDescriptor@IA@Eugen@@` |
| L13859 | 01FA5C54 | `.?AVTCommonGameplayTeamCurrencyManagerLogic@Eugen@@` |
| L13860 | 01FA5C90 | `.?AVTCommonGameplayTeamCurrencyManagerIATo3D@Eugen@@` |
| L7702 | 01EC4880 | `TPropertyFastAndDumbReadWriteField<evector<refptr<TPiggyBankDescriptor>>>` |
| L7664–7669 | 01EC3780… | `evector<refptr<TPiggyBankDescriptor>>` 的 property traits 家族 |

说明 / 限制：

- 这些只证明名字、实现类与 API 字符串存在于 EXE；**不能**证明 `ControllerName` 如何被分派、`PiggyBanks` 如何被遍历。
- `…ControllerName` 是可注册名表的一部分（同一区域还有 `TeamDescriptionControllerName`、`TeamProductionControllerName` 等）；本类两个 controller 名 + 模块名都在。
- `GetCurrencyPiggyBank`、`ConnectPiggyBanksChanged`、`DisconnectPiggyBanksChanged`（复数）与单数版 `ConnectPiggyBankChanged` 等并存，暗示**多个池**的查询/订阅 API；具体属于哪个类、Lua 是否可调未证。
- `CurrencyType`/`CurrencyValue` 的消息 token 名字提示货币类型和数值可能走同步消息；仅名称推断。
- 另有一个无关的 `TDynamicCampaignPawnEconomicModuleDescriptor`（`EconomicPoints`、`Currency` 字符串，当前 375 类里没有该类），不是本类字段。

## 6. 怎么用 / 怎么改

### 6.1 定位（两条链，从 top-level 常量进）

```text
#114243.TeamUnitDescriptor → #114244.Modules[1]{TeamCurrencyManagerModule} → #114248 → PiggyBanks → #114258
#114259.ModernWarfareStrategicTeamDescriptor → #114262.Modules[1]{TeamCurrencyManagerModule} → #114271 → #114275 / #114276
```

`/unit` 单位页从 T-34 点不到这里（0 路径）；按对象 id 或表编辑器找 `TTeamCurrencyManagerModuleDescriptor`（2 条）。先备份 `everything.ndfbin`，只改一次性副本；改完的影响是**该模式全局**（所有队伍/对局）。

### 6.2 改控制器名

- 已有名字互换：原位写 4 B 索引（`#114248.ControllerName` @doc.data 17336245；`#114271` @17337677）。
- 新名字：`core/ndf_build.add_string` 追加后再写索引。
- `NdfEditor.set_scalar` 不支持 TableString；别用字符串字面量直接覆盖。
- 现有两个名字只是“已登记”的证据，不代表任意名字都会被引擎接受；见 `TCM-01/02/03`。

### 6.3 改“这个池是哪种货币”

去改**子对象** `TPiggyBankDescriptor.CurrencyType`（`#114275` 1、`#114276` 2；`#114258` 没写）。`#114258` 要从“未写”变“显式 0”：对象记录 8 B → 20 B，必须重写对象记录并 rebuild（`NdfEditor.set_scalar` 不能加属性；见 TPiggyBank 深档 PGB-01）。

### 6.4 换顺序 / 增 / 删池

- 换顺序：交换 `#114271` 的两个 16 B 项块（起于 doc.data 17337693）。
- 增 / 删：改 count 并重写对象记录，再 `core/ndf_build.rebuild`；没有现成 list 编辑器。若用 `clone_object` 造新 piggybank：它会把新 id 追加进 TOPO（top=True），要核对 / 必要时清理。
- 删/加池的后果未测：可能改 HUD、资源行为、读档；见 `TCM-05/06`。

### 6.5 克隆 manager / 换宿主引用

克隆 manager 对象＋其 piggybank 对象，再改宿主 `TModularUnitDescriptor.Modules[1]` 的 map 值（保持 key `TeamCurrencyManagerModule`）。别只克隆 manager 继续指向原 piggybank（否则改 piggybank 会影响两处）。见 `TCM-04`。

### 6.6 改后核对

- `ControllerName` 的 4 B 索引仍是已知字符串；`PiggyBanks` 每项 classId 仍=289；`#114248` 长度仍 1、`#114271` 仍 2（或你明确的测试改动）。
- `#114244.Modules[1]` 仍→`#114248`；`#114262.Modules[1]` 仍→`#114271`；槽键仍是 `TeamCurrencyManagerModule`。
- 对象记录 / 偏移 / top flag：全量重读后对象总数、类计数（本类仍 2）、引用的 classId 无变化。
- 用 `tests` 里的 `not_run` 实验（一次性副本）验证行为。

## 7. 坑（速查）

1. **不是钱**：本类无金额 / 上限 / 收入速率 / 初始值 / 显示名；余额在运行期 `TPiggyBank`（`niveau_reel` 只读、`AddCurrencyValue`、`SetCurrencyValue`），初始政治/士气在 `TStrategicMapInitialisationParameters`。
2. **别和 `TPiggyBankDescriptor` 混**：`CurrencyType` 在子对象上（`#114258`/`#114275`/`#114276`）；本类只是列表拥有者。
3. **`ControllerName` 是 STRG 索引**（29590 / 29619），不是字面量；`schema_reference.samples` 也是索引。
4. **`#114248` ↔ `#114271` 不可互换**：controller 不同（经典 vs 战略）、池数 1 vs 2、池的配置不同。别把战略的两个池塞给经典。
5. **`PiggyBanks` 是普通 T_LIST**（16 B 项块：`09 00 00 00` + `bb bb bb bb` + id + classId=289），不是 map，无槽名。
6. **`#114258` 是 0 属性对象**（未写 CurrencyType），不是显式 0；补属性要重写记录 8 B→20 B。
7. **增删列表项要 rebuild**（对象记录变长 → 改 OBJE / 后续偏移 / TOC）；仓库没有现成 list 编辑器；`assemble_model.add_ref` 是项目 JSON 模型，不是直接改 `everything.ndfbin`。
8. **`NdfEditor.set_scalar` 不支持 TableString**；改 ControllerName 要直接写 4 B 索引；新串要 `add_string`。
9. **不是 per-team 实例**：两条链的入口是两个 0 入边的常量单例；只有一份全局模板（每模式一份）。改动影响该模式所有队伍、所有对局。
10. **全 VFS 只有 `everything.ndfbin`** 有本类（2 实例）；其它文件里的副本是工具造出来的。
11. **两个实例 top=False**；`core/ndf_build.clone_object` 会把克隆 id 追加进 TOPO（top=True）——克隆非 top 对象时要意识到。
12. **改宿主 Modules 槽值**：值才是 ObjectReference；槽键 `TeamCurrencyManagerModule`（STRG 29575）；用键找，别只记 `[1]`。
13. **不要把这 2 个对象挂进普通单位** Modules（T-34 不可达）；也不要从 `TUniteDescriptor`/`TUniteAuSolDescriptor` 的字段找本类。

## 8. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | what | 判读 |
|---|---|---|
| **TCM-01-controller-swap-classic** | 一次性副本只把 `#114248.ControllerName` 29590→29619（变 `StrategicTeamCurrencyManagerController`）；经典 Wargame 遭遇战开局，记录加载、部署点数 HUD/增长、部署/增援、日志 | 行为变战略风格或加载异常 → ControllerName 是分派键；无变化 → 行为或由槽名/类决定，需 TCM-02 对照 |
| **TCM-02-controller-swap-strategic** | 只把 `#114271.ControllerName` 29619→29590；进 Army General 战役看政治点/士气点 HUD、招募/Refit、报错 | 政治/士气点消失或异常 → ControllerName 决定战略控制器存在；无变化 → 该串非行为主键或有运行期副本 |
| **TCM-03-controller-unknown** | `add_string` 新增一个不存在的 controller 名，让 `#114248.ControllerName` 指向它（另做一份 0xFFFFFFFF 索引）；经典遭遇战开局 | 被拒/丢模块/报错 → 按注册名查找；全无效果 → 需重估 ControllerName 作用 |
| **TCM-04-manager-clone-replace** | `clone_object #114271`，只把 `#114262.Modules[1]` 的值改为新 id（key 不变）；进 Army General | 新 manager 生效 → 宿主通过 Modules 引用选 manager；无效/报错 → 可能需要 top-level/固定 id/其它注册 |
| **TCM-05-classic-add-pool** | 克隆 `#114258`，补 `CurrencyType=1`，追加进 `#114248.PiggyBanks`（1→2 项）并 rebuild；经典遭遇战 | 出现额外资源/HUD 变化 → 经典 controller 可管理多个池；被忽略/报错 → 固定池集或另有条件 |
| **TCM-06-strategic-remove-pool** | A 删 `#114276`（只留 1）；B 删 `#114275`（只留 2）；C 清空 `PiggyBanks`；分别进 Army General | 能玩但该资源消失/为 0 → 池可省略；崩溃/无法读档 → 两池硬性要求；清空即报错 → 至少一池必需 |

与既有档案的对应：`MOD-T6`（TModularUnitDescriptor，PiggyBank/CurrencyType 实验）、`PGB-01..07`（TPiggyBankDescriptor，CurrencyType 语义/换序/增删池/Lua 等）——本档的 TCM 侧重**模块这一层**（controller、宿主槽、manager 克隆）。

## 9. 未知项 / 待验证

1. `ControllerName` 是否就是运行时模块分派键？宿主槽名 `TeamCurrencyManagerModule` 与它哪个真正参与分派？需 TCM-01/02 或反编译。
2. `TTeamCurrencyManagerModule`（运行期模块）与 `TCommonGameplayTeamCurrencyManagerLogic` 的分工（是否后者读 `PiggyBanks`/`CurrencyType`、推动资金流）未反编译。
3. `PiggyBanks` 寻址：按 `CurrencyType` 查（`GetCurrencyPiggyBank` 字面支持）还是按 index？换序是否变（PGB-03）？空列表 / 重复 CurrencyType 怎样？
4. `CurrencyType` 的 0/1/2 语义只是同库资源枚举旁证的强推断（0=CommandPoints、1=PoliticPoints、2=MoralPoints）。
5. `#114258` 未写 CurrencyType 是否等价于显式 0（PGB-01）？
6. 为何经典只有 1 池、Army General 要 2 池？是设计约束还是只是当前数据？
7. 未知 / 查找失败的 ControllerName 后果（忽略、报错、崩溃）未测。
8. 改这两条 manager 是否直接全局影响该模式所有队伍/所有对局？运行期是否为每 team 复制 descriptor / 新建 TPiggyBank？队伍间是否共享 TPiggyBank 状态？
9. `clone_object` 把克隆追加进 TOPO（top=True）；克隆 manager/piggybank 后 TOPO 位是否要清？
10. `TTokenConstructor<…CurrencyType/CurrencyValue>` 是否就是这套货币的同步消息 token？`TDynamicCampaignPawnEconomicModuleDescriptor` 的 `EconomicPoints`/`Currency` 是否与本类无关？
11. 存档 / 战役文件是否会动态创建 / 覆盖本类或 PiggyBanks？静态 VFS 扫描没有，运行时不可见。
12. `PiggyBanks` 元素 classId=289 是否硬校验？写错 classId 会拒绝还是崩溃？

## 10. 证据摘要与来源

- **NDF 全量复核**：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6b829a65…9dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,258 top / 30,362 strings。本类 class index 280，2 实例（#114248/#114271）；按对象数并列排名 208/375（24 类同为 2；231 类 ≥2）；2 属性均 2/2 填充、无未知；top-level 0/2；入边 2（仅两个 TModularUnitDescriptor 的 Modules[1] 槽）；出边 3（仅三个 TPiggyBankDescriptor）；闭包 5 对象 / 2 类；对象级共享 0；T-34 #19914 交集 0。
- **schema_reference.json**：objects=2；ControllerName（1597，TableString，2/2）；PiggyBanks（1598，List，2/2）；samples 分别 29590/29619 与 `List[1]`/`List[2]`。
- **全 VFS 扫描**：12,093 个 `.ndfbin` 全解析（0 错误，约 12 s），只有 `pc/ndf/patchable/gfx/everything.ndfbin` 命中（2 实例）。
- **EXE**：`data/orig/WarGame3.exe.orig`（30,103,040 B）只读字符串；控制器名表、类名/属性名、runtime API 串、消息 token 名（见 §5）。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L7664–7669、L7694–7696、L7702、L13859–13860。
- **旧工具**：`archive/shelved/bigmek_data/schema/component_audit.json`（count=2，sample_ids=[114248,114271]，prop_count=2，missing_props=[PiggyBanks]——旧审计未译）；`archive/shelved/bigmek_data/schema/class_schema_all.json`（objects 2、property_count 2，ControllerName TableString×2、PiggyBanks List×2）；`archive/shelved/projects/editor/zh_labels.json` L1765 自动译名“管理器模块描述符”（只是直译）。
- **文档**：[DEEP_PLAN.md](../DEEP_PLAN.md) §2、§3；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L464、L488；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §4.2 L229–250；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.2 L201–234、§4.2 L420–426；[TModularUnitDescriptor.md](TModularUnitDescriptor.md)；[TPiggyBankDescriptor.md](TPiggyBankDescriptor.md)；[TGetFromContext_U32.md](TGetFromContext_U32.md)（已查，无 CurrencyManager 关联）。
- **旧浅层**：`docs/modules/00-overview.md`、`05-identity-logic.md`、`03-visual.md` grep Currency/PiggyBank **0 命中**。
- **社区 / 外部检索**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（12 篇）与 `archive/research/rd_mod-src` 全仓 grep Currency/PiggyBank/TeamCurrency **0 命中**；`archive/research` 四仓合计 0。`web_search`（2026-12-22，查询 `TTeamCurrencyManagerModuleDescriptor`、`TeamCurrencyManagerController` Wargame Red Dragon、`PiggyBanks` `CurrencyType` Wargame）只返回无关的通用 Currency Manager / PiggyBank API 页面，**无 WGRD 社区资料**。
- **编辑工具**：`core/ndf_build.py`（`add_string` / `clone_object` / `rebuild`）；`core/ndf_edit.py`（`NdfEditor.set_scalar` 仅数值/Bool，不支持 TableString、不能增删属性/列表）。
