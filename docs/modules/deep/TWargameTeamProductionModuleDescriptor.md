# TWargameTeamProductionModuleDescriptor — 经典 Wargame 队伍的 TeamProduction 模块（1 实例 · 只有 ControllerName）

> **状态**：`needs_test` · **置信度**：`推测`（结构 / 计数 / 引用 / 序列化 / 世界注册 / EXE 类证据 = 确定；运行期职责 = 推测）
> **档案**：[TWargameTeamProductionModuleDescriptor.json](../../../data/modules/deep/TWargameTeamProductionModuleDescriptor.json) · 2026-12-22 · `deep-teamproduction`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top-level）全量只读复核；`pc/ndf/patchable/gameplay/world.ndfbin`（VFS 内 4,728 B；SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`；5 类 / 137 对象 / 234 STRG / 242 props / 13 top-level）；`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）只读字节串 / RTTI / capstone 反汇编。**本轮不启动游戏、不写 NDF/EXE，`tests` 全部 `not_run`。**
> **Timeline**：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`（goal 保持 paused，未调 update_goal）

## 0. 一句话

**名字是“队伍生产模块”，NDF 对象里却没有任何生产参数。** `TWargameTeamProductionModuleDescriptor` 是 `TModuleDescriptor` 家族的 **controller-only** 队伍模块：全类只声明 `ControllerName='TeamProductionController'`。唯一实例 `#114250` 直接被经典 Wargame 队伍模板 `TModularUnitDescriptor #114244`（`WargameTeamUnitDescriptor`，`WorldIndex=2`）以 `Modules[3]{TeamProductionModule}` 直挂；0 条 ObjectReference 出边，闭包就是自身。world.ndfbin 把它接到 `WorldIndex=2` 世界 `TGameWorldDescriptor #63` 的控制器表 `Controllers[5]→#69`；EXE 里同名描述符工厂会创建持 `vector<TVirtualFactory*>` 的 `TWargameTeamProductionModule`（另创建 `TWargameInGameTeamProductionIATo3D`）。因此可把它读作 **经典 Wargame 队伍“生产/增援（虚拟工厂）队列”运行时逻辑的 NDF 接线壳**；真正的生产时间/价格在单位描述符上，不在这里。

| 项目 | 全库复算结果 |
|---|---:|
| 类 / class_id | `TWargameTeamProductionModuleDescriptor` / **282**（`0x11a`） |
| 实例 | **1**：`#114250`（top=False，OBJE offset `17,336,301`，20 B） |
| 类计数排名 | 并列 **232 / 375**（单实例类共 144 个） |
| 声明属性 | **1**：`ControllerName`（prop **1600**，TableString） |
| 填充 | 1/1（100%）；未知 prop 0 |
| ControllerName | STRG 索引 **29592** → `TeamProductionController` |
| 入边 | **1**：`#114244.Modules[3]{TeamProductionModule}` → `#114250` |
| 出边 | 0 条 ObjectReference；闭包 = 自身（1 对象／1 类） |
| 共享 | **无对象共享**；但宿主 `#114244` 是经典队伍全局模板 |
| 世界注册 | `world.ndfbin` `TControllerNamesManager #0`、`TModuleNamesManager #2`、`TGameWorldDescriptor #63`（WorldIndex=2）→ 控制器描述符 **#69** |
| T-34-85M `#19914` 可达 | **0**（闭包 295 对象／107 类，交集 0） |

## 1. 它做什么 / 它在哪

`TModuleDescriptor` 家族里的一个 **controller-only 模块**：对象没有 `DescriptorId`、`_ShortDatabaseName`、`ClassNameForDebug`、`Modules` 等宿主字段，也没有任何数字、布尔、ObjectReference 参数。它的全部 NDF 数据只有：

| 属性 | 类型 | 值 | 说明 |
|---|---|---|---|
| `ControllerName` | TableString（4 B STRG 索引） | `29592` → `TeamProductionController` | 控制器实现/分派名；被 world.ndfbin 的 `TeamProductionControllerName` 与 `#69.Name` 同名呼应 |

**唯一一条链**（全部，无第二处）：

```text
TUniteDescriptorConstantes #114243 (唯一实例, top=True, 0 条 NDF 入边; 3 字段)
└─ TeamUnitDescriptor → TModularUnitDescriptor #114244  "WargameTeamUnitDescriptor"  WorldIndex=2  top=True
     ├─ Modules[0] {TeamAirportModule                 → TModernWarfareTeamAirportModuleDescriptor #114247} "TeamAirportController"
     ├─ Modules[1] {TeamCurrencyManagerModule         → TTeamCurrencyManagerModuleDescriptor #114248}      "TeamCurrencyManagerController"
     ├─ Modules[2] {TeamDeckModule                    → TTeamDeckModuleDescriptor #114249}                 "TeamDeckController"
     ├─ Modules[3] {TeamProductionModule              → TWargameTeamProductionModuleDescriptor #114250}   "TeamProductionController"  ← 本类
     │                                                      └─ ControllerName = "TeamProductionController" (STRG 29592)
     │                                                      └─ 0 条 ObjectReference 出边；闭包 = 自身
     ├─ Modules[4] {ModernWarfareTechnologieManager   → TModernWarfareTechnologieManagerDescriptor #114251}"ModernWarfareTechnologieManagerController"
     ├─ Modules[5] {EventInfoManager                  → TWargameEventInfoManagerDescriptor #114252}        "EventInfoManagerController"
     ├─ Modules[6] {TeamDescription                   → TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253} "TeamDescriptionController"
     └─ Modules[7] {LinkAlliance                      → TLinkAllianceModuleDescriptor #114254}              "LinkAllianceController"（与 #114262 共享）
```

- 宿主 `#114244`：`_ShortDatabaseName='WargameTeamUnitDescriptor'`、`WorldIndex=2`、`DescriptorId` 16 B = `00000000000000000000000032000000`（4×LE u32 `[0,0,0,50]`），4 个属性全填，top-level；**唯一入边**来自 `#114243.TeamUnitDescriptor`。
- 从 `#114250` 出发的闭包 = **1 对象 / 1 类**（只有自身；`ControllerName` 是内联字符串，不是引用）。
- 从 `#114244` 出发 = **31 对象 / 15 类**；从 `#114243` 出发 = **37 对象 / 20 类**；都包含 `#114250`。
- 从 `#114262`（战略 Team）= **8 对象 / 7 类**（不含本类）；4 个宿主共 15 条 `Modules` 边 → 14 个模块对象，唯一多入边对象是共享的 `#114254`（2 条）。`#114250` 入度 1，**不共享**。

### 1.1 四个 TModularUnitDescriptor 里只有 #114244 有 TeamProductionModule 槽

| 宿主 | `_ShortDatabaseName` | WorldIndex | 模块数 | 槽 / 说明 |
|---|---|---:|---:|---|
| **#114244** | `WargameTeamUnitDescriptor` | 2 | 8 | **有 `TeamProductionModule → #114250`**（索引 3）；经典 Wargame Team |
| #114245 | `WargameAllianceUnitDescriptor` | 3 | 1 | 仅 `AllianceDescription → #114255`；经典 Alliance |
| #114262 | `WargameStrategicTeamUnitDescriptor` | 4 | 5 | `TeamStrategicActionModule`、`TeamCurrencyManagerModule`、`TeamDescription`、`ModernWarfareStrategicTeamInviteMode`、`LinkAlliance`；Army General 战略 Team，**没有生产槽** |
| #114263 | `WargameStrategicAllianceUnitDescriptor` | 3 | 1 | 仅 `StrategicAllianceDescription → #114274`；战略 Alliance |

> 结论：按原版数据，**“队伍生产模块”只装在经典 Wargame 的 Team 模板上**；不是每个单位都有的模块，不在 Alliance 层，也不在 Army General 战略队伍里。

### 1.2 world.ndfbin 的名字级注册

`everything.ndfbin` 里没有 `TControllerNamesManager` / `TModuleNamesManager` / `TGameWorldDescriptor`；它们在 `pc/ndf/patchable/gameplay/world.ndfbin`（4,728 B；SHA-256 `22ff6498…ebec7e`；5 类 / 137 对象 / 234 STRG / 242 props / 13 top-level）。逐对象解析得到：

| world.ndfbin 对象 | 关键字段 / 值 |
|---|---|
| `TControllerNamesManager #0`（126 props） | `TeamProductionControllerName = STRG[49] = 'TeamProductionController'`（还有 **`ProductionControllerName = STRG[37] = 'ProductionController'`**，是另一条生产名字） |
| `TModuleNamesManager #2`（109 props） | `TeamProductionModuleName = STRG[169] = 'TeamProductionModule'`（还有 **`ProductionModuleName = STRG[157] = 'Production'`**） |
| `TEugGameModuleInstanceWorldControllerDescriptor #69` | `{Name='TeamProductionController', NeedIndexedModules=True, NeedUnitIds=True}` |
| `TGameWorldDescriptor #63` | `WorldIndex=2`；`Controllers=[64,65,66,67,68,69,70,71,72,73,74,75]`；**#69 在 index 5** |

`#63` 的 12 个 world controller 依次为：`TeamAirportController→#64`、`TeamCurrencyManagerController→#65`、`TechnogieController→#66`、`LockableContentTeamController→#67`、`TeamDeckController→#68`、**`TeamProductionController→#69`**、`ModernWarfareTechnologieManagerController→#70`、`EventInfoManagerController→#71`、`TeamUnitEffectController→#72`、`TeamDescriptionController→#73`、`TechnoRegistrarController→#74`、`LinkAllianceController→#75`。

- world.ndfbin 的其它 `TGameWorldDescriptor` 的 `Controllers` 都不含 `TeamProductionController` / `#69`；`#63` 是唯一包含它的世界表。
- `#63` 的 12 个 controller 都是 `NeedIndexedModules=True`；只有 `#67`、`#70`、`#71` 没写 `NeedUnitIds`，`#69` **同时写 `NeedUnitIds=True`**。
- 字符串 `STRG[49]='TeamProductionController'` 在 world 只被 `#0.TeamProductionControllerName` 与 `#69.Name` 使用（2 处）。
- 这是**名字级注册**，不是 ObjectReference：world 不指向 `#114250`；它与 everything 的 `ControllerName` 仅字符串同名。

### 1.3 EXE / RTTI：它是什么、不是什么

`archive/shelved/reverse_engineering/re_rtti.txt` 给出 4 个运行期/描述符 RTTI 类：

| RTTI 行 | 地址 | 类 | RTTI 继承 |
|---|---|---|---|
| L8301 | `01EE1134` | `TWargameTeamProductionModuleDescriptor` | `TModuleDescriptor → TBaseClass → … → TClassWithVirtualDestructor`（8 个 base，单链） |
| L8302 | `01EE1174` | `TWargameTeamProductionModule` | `TModuleInstance` + `ISaveLoadEndListener@SavingSystem`（第二基类 offset 16） |
| L13997 | `01FA8B4C` | `TWargameInGameTeamProductionIATo3D` | `TBasicUnitModuleIATo3D → TSynchronisationItem3DWithProperties → …`（10 个 base） |
| L13998 | `01FA8B84` | `TWargameInGameTeamProductionLogic` | `TCommonGameplayUnitModuleLogic → TSafeCountable` |

只读 EXE 里还能直接核到：

- **类注册**：bare 类名 `'TWargameTeamProductionModuleDescriptor'` @VA `0x19bdd7c`（file `0x15bd17c`）← `push` @`0xc19cd3`；注册参数 `size=0x18`、`factory=0xc1ca10`，随后 `call 0x54f140` 存到 `[0x204cbf0]`。factory `0xc1ca10` 分配 0x18 B、call base ctor `0xb05f30`、写 vtable **`0x19bdcd0`**（COL `0x1bbd3d4`，19 个条目）。
- **描述符 vtable**：`[0]=0xc183c0`（析构）、`[2]=0xc219b0`（返回 `[0x204cbf0]`）、**`[10]=0xc19a40`**、**`[12]=0xc19e50`**。
- **slot 10（`0xc19a40`，`ret 0xc`）**：malloc **0x34 B** → `0xb05f60` base ctor → 主 vtable **`0x19bdd20`** / 次 vtable **`0x19bdd78`**（写 at `this+0x10`）→ `[this+0x14]` 经 `0xc16bf0` 初始化 → `[this+0x28]=0`、`[this+0x2c]=0x10101`、word `[this+0x30]=0`。RTTI 证实这就是 `TWargameTeamProductionModule`。
- **slot 12（`0xc19e50`）**：malloc **0x74 B** → ctor `0x131fc80` → 主 vtable `0x1a21604` / 次 vtable `0x1a21634`；该类是 `TWargameInGameTeamProductionIATo3D`。所以描述符不仅造 team module，还造这个“队伍生产”同步/单位逻辑对象。
- **成员与序列化（`TWargameTeamProductionModule`，0x34 B）**：`[this+0x20]` 指针 / `[this+0x24]` 计数 = **`vector<TVirtualFactory*>`**；`[this+0x2c..0x31]` 是 **六个 byte 标志**（ctor 初值 `[1,1,1,0,0,0]`）。`0xc154d0`（读档）按元素数逐个 malloc 0x3c B、ctor `0xba7790`（写 vtable `0x19b9488`）、`0xbaca00` 初始化，再读 6 个 byte；`0xc15ab0`（存档）逐元素 `0xbacb00` 并写 6 个 byte；`0xc1f700`（`ISaveLoadEndListener`）遍历 vector；`0xc21930` 逐元素释放并清空。
- **vector 元素 = `TVirtualFactory`**：COL `0x1bb4bac` → TD `0x1ecf078` = `TVirtualFactory@IA`；RTTI 基类 `TPackSignaux_Team_Listener`。它被 Python 绑定 `_virtual_factory.TVirtualFactory / TProduction / TProductionListener / TVirtualFactoryListener / TPackSignaux_Production_*` 暴露；并有 `TProduction.signal_produced is read-only`、`TProduction.signal_production_finished is read-only`、`TVirtualFactoryProductionVisitor`、`TVirtualFactoryVisitorFindFirstUnitOutworld`、`TTokenConstructor<…ProductionFinishedVirtualFactory…>` 等字符串。**这是“虚拟工厂/生产”语义的最强旁证。**
- **名字注册 xref**：`'TeamProductionControllerName'` @VA `0x19a6100` ← `push` @`0xa83bef`；`'TeamProductionModuleName'` @VA `0x19ad11c` ← `push` @`0xb1d217`。

**三档结论**：

| 层级 | 结论 | 依据 |
|---|---|---|
| **确定（结构）** | controller-only 描述符；唯一实例 `#114250`；`ControllerName='TeamProductionController'`；只被 `#114244.Modules[3]` 引用；闭包=自身；world #63/#69 同名注册；RTTI 4 个 TeamProduction 类名；EXE 工厂/vtable/构造路径存在 | NDF 全量 + schema + world + EXE xref/RTTI/capstone |
| **强推断（语义）** | 它是经典 Wargame 队伍对局里“生产/增援（虚拟工厂）队列”运行时逻辑的 NDF 插头：描述符造 `TWargameTeamProductionModule`，后者持 `vector<TVirtualFactory*>`、6 个 byte flags，并实现存/读档；slot 12 还造 `TWargameInGameTeamProductionIATo3D` | 类名/ControllerName、唯一挂在经典 Team、WorldIndex=2 对应、RTTI 继承、TVirtualFactory 的 Team 信号/生产字符串/Python 绑定 |
| **未知** | vector 每项具体代表什么、6 个 flag 的含义、何时创建、是否影响增援倒计时/部署点/人口、是否影响 AI；ControllerName vs 槽名谁是分派键 | NDF 无字段；EXE 未完整反编译；未实测（TTP-T1…T8） |

### 1.4 它不管什么（别把生产参数硬塞给它）

| 你可能想在这里找/改 | 实际在哪 |
|---|---|
| 单位的生产时间（秒） | `TUniteAuSolDescriptor.ProductionTime`（prop 460；全库 1,925 条：10×1662、5×262、2×1） |
| 单位的生产价格（部署点） | `TUniteAuSolDescriptor.ProductionPrice`（prop 457，5 档）；`TUniteDescriptor.ProductionPrice`（prop 484） |
| 年代限制 | `TUniteAuSolDescriptor.ProductionYear`（prop 454）；牌组 `/` 时代规则在 deck 侧 |
| 兵种/工厂类别 | `TUniteAuSolDescriptor.Factory`；牌组 tab 等 |
| 生产反馈 UI | `TWorldInterface #115030.ProductionFeedbackManager`（prop 1651）→ `TCurrentProductionFeedbackManager #115035`（独立对象，3 字段：TacticalFeedbackResource→#115040、UnitsToken=LocalisationHash、SpawnLocationFeedback→#113502） |
| 队伍/联盟是哪一层 | 宿主 `TModularUnitDescriptor #114244`（`_ShortDatabaseName` / `DescriptorId` / `WorldIndex` / `Modules`） |
| 玩家当前牌组/生产队列状态 | 运行期对象与存档；NDF 静态数据里看不到 |
| 显示名字/图标/开关 | 本类没有；`ControllerName` 也不是显示文本 |

> `TWorldInterface #115030` **不引用**本对象：它的闭包 18,364 对象中不含 `#114250`、`#114244`。其 `ProductionFeedbackManager` 是另一条独立 UI 反馈链。

## 2. 唯一实例与序列化

| #id | top | class idx | 记录偏移 (doc.data) | 记录字节 | 属性 | 值 | 宿主 | 入边 |
|---:|---:|---:|---:|---:|---|---|---|---|
| **114250** | False | 282 | 17336301 | 20 | 1600 `ControllerName` | STRG 29592 → `TeamProductionController` | 经典 Team `TModularUnitDescriptor #114244` | `#114244.Modules[3]{TeamProductionModule}` |

分布：class 计数 **1**；按对象数并列排名 **232 / 375**（单实例类共 144 个）；1 个声明属性 **1/1 填充**、未知 prop 0；**top-level 0/1**；入边 1、ObjectReference 出边 0；闭包 **1 对象 / 1 类**；对象级共享 0。

### 2.1 序列化 X 光（实测字节，doc.data 偏移，含 40 B 文件头）

```text
1a 01 00 00   class = 282 (0x11a) TWargameTeamProductionModuleDescriptor
40 06 00 00   prop 1600 (ControllerName)
07 00 00 00   type 7 (TableString)
98 73 00 00   STRG[29592] = "TeamProductionController"
ab ab ab ab   END_MARK
```

记录 20 B，紧接下一对象 `#114251`（@17,336,321）。值字节偏移 **17,336,313**。**没有其它属性**。

### 2.2 引用 X 光

- **入边（1 条）**：`#114244` · `Modules[3]` 的 `T_MAP(34)` 键 `TableString STRG[29577]='TeamProductionModule'` → `ObjectReference(114250, 282)`。宿主 `Modules` 物理是 `T_LIST(17)`，8 项全是单键 `T_MAP`，**不是** `T_MAPLIST`、不是裸 ObjectReference、不是 `TModuleSelector`。
- **入边反查**：对全部 126,019 个对象的全部属性（含 List/Map 递归）扫描，指向 `#114250` 的 ObjectReference 只有这 1 条；指向它的 selector/filter 0 条，且全库 10,918 个 `TModuleSelector` 中没有 `ControllerName='TeamProductionController'` 的。
- **出边（0 条）**：唯一字段 `ControllerName` 是内联 `TableString`，不产生任何对象引用。
- **字符串使用**：`TeamProductionController`（29592）在 everything 的 TableString 属性值里只出现 1 次（本对象）；`TeamProductionModule`（29577）只出现 1 次（宿主 Modules[3] 的 key）。
- **上游**：`TUniteDescriptorConstantes #114243`（唯一实例，top=True，0 条 NDF 入边；3 字段：`TeamUnitDescriptor→#114244`、`AllianceUnitDescriptor→#114245`、`GroupUnitDescriptor→#114246`（TUniteDescriptor））。
- **共享**：`#114250` 入度=1，不在 14 个模块对象的共享名单里（唯一共享的是 `#114254`：`#114244.Modules[7]` 与 `#114262.Modules[4]`）。但宿主 `#114244` 是**经典队伍的全局模板**（不是每队一份），改它会影响该模式所有队伍（推断，未实测）。
- **T-34**：`#19914` 的 BFS 闭包 = 295 对象 / 107 类，与 `#114250` 闭包交集 0；T-34 的 25 槽里没有 `TeamProductionModule`。

### 2.3 世界对照：只有 WorldIndex=2 注册了 TeamProductionController

| WorldIndex | TGameWorldDescriptor | 是否含 TeamProductionController |
|---:|---:|---|
| 1 | #60 | 否 |
| **2** | **#63** | **是（index 5 → #69，NeedIndexedModules=True，NeedUnitIds=True）** |
| 3 | #76 | 否（仅 AllianceDescriptionController） |
| 4 | #131 | 否（Army General 战略队伍的 5 个 controller） |
| 5 | #97 | 否 |
| 6 | #78 | 否（未写 Controllers） |
| 7 | #79 | 否 |
| 8 | #86 | 否 |
| 9 | #93 | 否 |
| 无 | #3 | 否（56 个其它 controller） |

同时 `TControllerNamesManager` 里还有 `ProductionControllerName='ProductionController'`，`TModuleNamesManager` 里还有 `ProductionModuleName='Production'`——它们是**另一条**“生产”名字，不要和 `TeamProduction*` 混淆。

## 3. 怎么用 / 怎么改

1. **定位**：表编辑器按类枚举 `TWargameTeamProductionModuleDescriptor` → 唯一 `#114250`；或从 `#114243.TeamUnitDescriptor` → `TModularUnitDescriptor #114244`（`WargameTeamUnitDescriptor`）→ `Modules[3]{TeamProductionModule}` → `#114250`。它不在 T-34 可达闭包里，`/unit` 的 T-34 页点不到。
2. **先认清自己改的是什么**：本类只有 `ControllerName`。不要尝试在它上面改生产时间、价格、队列、槽数或玩家名单——这些字段不存在。想改单位报价/生产时间，去 `TUniteAuSolDescriptor`（`ProductionTime` / `ProductionPrice` / `ProductionYear` / `Factory`）；想改生产反馈 UI 去 `TWorldInterface.ProductionFeedbackManager → TCurrentProductionFeedbackManager #115035`。
3. **改 ControllerName**：唯一值是 `'TeamProductionController'`，对应 STRG 索引 29592。编辑器写字符串，不写 29592；不要写 EXE 字段名 `TeamProductionControllerName` / `TeamProductionModuleName`（那是 C++ 字段名，不是 NDF 值）。`NdfEditor.set_scalar` 不支持 TableString；需原地改 4 B 索引（`doc.data` 17,336,313），或 `core/ndf_build.add_string` 后回写索引并 rebuild。换名字/空串的后果未知（TTP-T2）。
4. **保持接线形状**：`#114244.Modules[3]` 必须是单键 `T_MAP {TableString→ObjectReference}`；键 `TeamProductionModule`（29577）、值 `(114250, class_id 282)`。它没有 `TModuleSelector`、没有 Selection/Default；不要按 selector 的形态改。
5. **克隆本类**：克隆 `#114250`（保持只有一个 `ControllerName`、`top=False`、20 B），把 `#114244.Modules[3]` 的 ObjectReference 指到 clone。想克隆整个队伍模板：按 `TModularUnitDescriptor` 深档一起克隆 `#114244` 的 4 个属性、8 个模块及子链（`#114247.SupplyDescriptor→#22`、`#114248.PiggyBanks→#114258`、`#114252.HudSoundManager→#18436` 等），写新 16 B `DescriptorId`、唯一 `_ShortDatabaseName`、`WorldIndex=2`；新模块保持单键 map。
6. **给别的宿主加槽**：原版只有经典 Team `#114244` 有它；`#114245`/`#114262`/`#114263` 都没有。给别处加槽要先看 world：`TeamProductionController` 只在 WorldIndex=2 的 `#63` 表里（`#69`），**跨世界/跨宿主大概率不会实例化**（未测，TTP-T4）。同时 `world.#69` 与 everything 的模块表是两份数据；只改 everything 的 ControllerName 不会自动改 world 的 `#69.Name`。
7. **删除/改槽**：不做无对照的破坏性尝试；先按 TTP-T1/T3 的一次性副本实验。不要动同宿主其它 7 槽，也不要动共享 `#114254`（虽然它与本类无直接关系）。
8. **改完核对**：`class_id=282`；恰一个 prop 1600 `ControllerName` 解析为 `TeamProductionController`；`#114244.Modules[3]` 的 key 仍是 `TeamProductionModule`、ObjectReference=(114250,282)；`#114250` top=False、0 条出边、不在 TOPO；`#114244` 仍被 `#114243.TeamUnitDescriptor` 引用，`WorldIndex` 仍为 2。

## 4. 坑（速查）

- **名不副实**：类名含 `Production`，但只有 `ControllerName`；无价格/时间/队列/槽数/玩家/开关/本地化文本/`_ShortDatabaseName`/`DescriptorId`。不要补 schema 外的字段。
- **不是普通单位模块**：只挂在 `TModularUnitDescriptor #114244.Modules[3]`；T-34 `#19914` 不可达。不要加进 `TUniteAuSolDescriptor` / `TUniteDescriptor` 的 `Modules`。
- **不是 TModuleSelector**：全库 10,918 个 selector 中没有 `TeamProductionController`，指向 `#114250` 的 selector 为 0。它是直接挂载的 module descriptor。
- **四种名字别混**：槽名 `TeamProductionModule`（29577）／ControllerName `TeamProductionController`（29592）／类名 `TWargameTeamProductionModuleDescriptor`／EXE 字段名 `TeamProductionControllerName`、`TeamProductionModuleName`。
- **还有通用 Production 名字**：world 的 `ProductionController`（STRG 37）与 `Production`（STRG 157）**不是**本类的；`TProductionModuleDescriptor` 等只出现在 EXE RTTI，不在 375 NDF 类里。
- **schema 的 `samples=['29592']` 是 STRG 索引**，不是字面值；编辑写 `TeamProductionController`。
- **全局模板风险**：`#114250` 本身不共享，但宿主 `#114244` 是经典 Wargame 队伍的唯一全局模板（`#114243.TeamUnitDescriptor` 唯一引用）；改模板影响该模式所有队伍（推断）。先备份、一次性副本。
- **world 世界门控**：`TeamProductionController` 只在 `world.ndfbin` 的 `TGameWorldDescriptor #63`（WorldIndex=2）里，`#69` 的 `NeedIndexedModules=True`、`NeedUnitIds=True`；其它世界 no。不要把 `#114250` 直接加到 `#114262`（WorldIndex=4）期望同效。
- **world 名字级 vs everything 对象**：`world.#69.Name` 与 `everything.#114250.ControllerName` 是两份字符串；只改一边的后果未知（TTP-T8）。
- **`NeedIndexedModules`/`NeedUnitIds` 含义未验证**：同世界 `#67/#70/#71` 未写 `NeedUnitIds`，其余 9 个（含 `#69`）写 True。
- **没有第二个原版 ControllerName**；换成未知/空串会如何未知。
- **没有 `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug` / top-level / EXPR**；这些只在宿主上。克隆本类不要补，保持 `top=False`。
- **运行时字段不是 NDF 字段**：`TWargameTeamProductionModule` 的 `vector<TVirtualFactory*>` 与 6 个 byte flags 是 EXE 静态推断；不要按内存布局改 NDF。
- **RTTI 里的 `TWargameTeamProductionModule` / `TWargameInGameTeamProductionLogic` / `TWargameInGameTeamProductionIATo3D` / `TVirtualFactory` 不是 NDF 类**；不要在 375 类 schema 里找它们。
- **E-001**：本类没有 `0x09+0xAAAAAAAA` import 字段，唯一字段是 TableString（0x07）；不要用旧工具的 TRAN 名字替代索引解析。
- **VFS 只有 1 个实例**：12,093 个 `.ndfbin` 解压后只有 `pc/ndf/patchable/gfx/everything.ndfbin` 含本类；`TeamProduction` 字串只在 everything 与 `world.ndfbin`。不要认为有别的原版副本。
- **只服务经典 Wargame**：Army General 战略队伍 `#114262` 的 5 槽里没有它；AG 的生产走另一条 `TProduction`/战略生产系统（EXE RTTI 有，不在 375 NDF 类里）。

## 5. 实验规格（`tests` 全部 `not_run`；详见 JSON）

| id | 做什么 | 判读 |
|---|---|---|
| **TTP-T1** | 一次性副本只删 `#114244.Modules[3]{TeamProductionModule→#114250}`，保留其余 7 槽；启动经典 Wargame，走部署/增援，记录日志 | 生产/增援异常 → 经典队伍生产入口；无变化 → 旧残留或另路；崩溃/无法开局 → 必需 |
| **TTP-T2** | 克隆 `#114250` 仅改 ControllerName：A→`TeamDeckController`；B→`TeamDescriptionController`；C→`NoSuchTeamProductionController`（新字符串）；D→空串/删属性；各自只让宿主指向 clone | 出现他功能/报错 → ControllerName 是分派键；被忽略/报错/崩溃 → 合法值域；空值是否必填 |
| **TTP-T3** | 改槽键：`TeamProductionModuleX` / `TeamProductionController` / 追加重复 `TeamProductionModule` / 任意键仍指 `#114250`；各单独副本 | 失效 → 槽名参与分派；正常 → 只是标签；重复键容错 |
| **TTP-T4** | 克隆 `#114250` 追加到战略队伍 `#114262`、经典联盟 `#114245`、战略联盟 `#114263` 的 Modules；不动 world。可选：把 world `#131` 追加 `#69` | world 控制器表是否硬门槛；预期跨世界无效（可能忽略/报错） |
| **TTP-T5** | 克隆 `#114250`，只把 `#114244.Modules[3]` 指到 clone，保留原对象；启动经典遭遇战 | clone 生效 → 由宿主引用驱动；无效 → 可能有按对象 id 的隐藏注册；核对 top=False |
| **TTP-T6** | 只读调试器：定位 `TWargameTeamProductionModule` 实例（vtable 0x19bdd20 / 0x34 B），在 0xc19a40 与 0x131fc80 下断点；转储 vector（TVirtualFactory, 0x3c B）与 6 个 flag；比较开局/部署/增援前后、读档前后、不同玩家/队伍、经典 vs AG | 字段有生产队列/工厂指针、flag 随状态变化 → 确认生产队列语义；不实例化 → 需重估 |
| **TTP-T7** | world 一次性副本：克隆 `#69` 得 `#69'`，`#63.Controllers[5]` 指向它；分别只改 `NeedIndexedModules=False` 或 `NeedUnitIds=False`；启动经典 Wargame | 判断两个 flag 是否影响模块创建/索引；无变化 → 可能只对别的 controller 有意义 |
| **TTP-T8** | 只改 world `#69.Name`，或只改 `TControllerNamesManager #0.TeamProductionControllerName`，或只改 everything 的 `#114250.ControllerName`；启动经典 Wargame | 单改任一方即失效 → 两份字符串必须精确相等；若无效 → 可能按类/槽分派或另有查表 |

## 6. 未知 / 待测（open questions 节选）

1. `vector<TVirtualFactory*>` 每项代表什么（一个 team 一个工厂？按生产类别/机场/玩家各一份？）；6 个 byte flag `[1,1,1,0,0,0]` 分别是什么，读档是否复原？
2. `TWargameInGameTeamProductionLogic` / `TWargameInGameTeamProductionIATo3D` 的职责与挂载对象：为何描述符 slot 12 构造 IATo3D？是 UI 侧同步还是生产中的单位逻辑？
3. 哪个/哪些是实际分派键：ControllerName、槽名、模块类、world controller 名？（TTP-T2/T3/T8）
4. 删除槽、未知/空 ControllerName、改槽名的后果：忽略、报错还是崩溃？（TTP-T1/T2/T3）
5. 为什么只在 WorldIndex=2 注册 `TeamProductionController`？其它世界/战略队伍是否需要/可以不注册？（TTP-T4）
6. `NeedIndexedModules=True`、`NeedUnitIds=True` 对 TeamProduction 具体意味着什么？（TTP-T7）
7. `world.#69.Name` 与 everything 的 `ControllerName` 是否必须逐字相等？只改一边会怎样？（TTP-T8）
8. `TVirtualFactory` 数组与 `TUniteAuSolDescriptor.ProductionTime`（秒）/ `ProductionPrice` / `ProductionYear` 如何联动：是否决定增援倒计时、可部署数、队列位置？
9. `TVirtualFactory` 是否对应地图上的机场 / FOB / 海上出生点等生产源？是否影响 AI 增援？与 `TWorldInterface.ProductionFeedbackManager`（#115035）这条独立 UI 反馈链有无运行时连接？
10. 经典 Wargame 的“增援/部署”和 Army General 的生产（`TProduction` / `TProductionManager` / `TGDConditionDynamicCampaignProductionSlot` 等）是两套逻辑；本类是否只属于前者？
11. 本类只有 1 个实例且没有 `_ShortDatabaseName`；引擎如何把 `#114250` 与 world `#69` 对应——纯字符串 ControllerName 还是还按类/槽？
12. 是否存在未写入 NDF 的全局生产规则/配置，或 DLC/旧版本留下的其它 ControllerName 变体？
13. 版本差异：本档只验证当前安装 build 131544 的 everything / world 与给定 EXE；其它版本、平台是否还有额外实例/注册未知。
14. 类名前缀 `Wargame` 与 `TeamProduction` 命名是否暗示旧版遗留/重命名史？RTTI 邻居（`TWargameTunableConstante` 等）与本类无引用。
15. `TProductionModuleDescriptor` / `TProductionModule` / `ProductionController` / `Production` 这套只存在于 EXE/world 名字表、却不在 375 NDF 类里；它们与本类的经典/战略分工是什么？

## 7. 证据 / 来源（节选）

- **数据**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG；SHA-256 `6b829a65…9dc2c8`）全量只读：本类 class_id **282**，1 实例 `#114250`（top=False，@17,336,301，20 B），1 个 prop 1600 `ControllerName`=STRG 29592→`TeamProductionController`；1/1 填充、未知 prop 0；入边 1（`#114244.Modules[3]{TeamProductionModule}`）、出边 0、闭包自身。
- **schema 交叉**：[schema_reference.json](../../../data/reports/schema_reference.json) objects=1 / ControllerName used=1 total=1 fill=1.0 samples `['29592']`；`class_schema_all.json` objects=1 property_count=1；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L575（1 实例 / 1 属性 ControllerName）；`component_audit.json` count=1、sample_ids `[114250]`、props.ControllerName、zh_class 直译。
- **宿主/上游**：`#114244` `_ShortDatabaseName='WargameTeamUnitDescriptor'`、`WorldIndex=2`、`DescriptorId` 16 B `…32…`、Modules 8 槽；`#114243` TUniteDescriptorConstantes 3 字段 → `#114244`；其余 3 个 TModularUnitDescriptor 无此槽；4 宿主共 15 槽边 → 14 模块对象，唯一共享 `#114254`。
- **world**：`pc/ndf/patchable/gameplay/world.ndfbin`（4,728 B；SHA-256 `22ff6498…ebec7e`）→ `TControllerNamesManager #0.TeamProductionControllerName='TeamProductionController'`（STRG 49）、`TModuleNamesManager #2.TeamProductionModuleName='TeamProductionModule'`（STRG 169）、`TGameWorldDescriptor #63`（WorldIndex=2）`Controllers[5]→#69 {Name='TeamProductionController', NeedIndexedModules=True, NeedUnitIds=True}`；其它 world 无。
- **VFS**：12,093 个 `.ndfbin`（20,802,078 B）解压后字节搜索 0 异常；本类只在 `pc/ndf/patchable/gfx/everything.ndfbin`；`TeamProduction` 字串只在 everything 与 `world.ndfbin`。
- **EXE**：`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785…b50482ecde`）→ 类名 @VA `0x19bdd7c` ← `push` @`0xc19cd3`（size 0x18 / factory `0xc1ca10` / call `0x54f140`）；factory `0xc1ca10` → vtable `0x19bdcd0`；slot 10 `0xc19a40` → `TWargameTeamProductionModule`（0x34 B，vtables `0x19bdd20`/`0x19bdd78`，vector<TVirtualFactory*>，6 byte flags）；slot 12 `0xc19e50` → `TWargameInGameTeamProductionIATo3D`（0x74 B，vtables `0x1a21604`/`0x1a21634`）；`TeamProductionControllerName` @`0x19a6100` ← `0xa83bef`；`TeamProductionModuleName` @`0x19ad11c` ← `0xb1d217`。
- **RTTI**：`re_rtti.txt` L8301 `TWargameTeamProductionModuleDescriptor`、L8302 `TWargameTeamProductionModule`、L13997 `TWargameInGameTeamProductionIATo3D`、L13998 `TWargameInGameTeamProductionLogic`。描述符继承 `TModuleDescriptor`；运行时 module 继承 `TModuleInstance` + `ISaveLoadEndListener`；TVirtualFactory 继承 `TPackSignaux_Team_Listener`。
- **TVirtualFactory / 生产字样**：Python 绑定 `_virtual_factory.TVirtualFactory / TProduction / TProductionListener / TVirtualFactoryListener / TPackSignaux_Production_*`；`TProduction.signal_produced is read-only`、`signal_production_finished is read-only`；`TVirtualFactoryProductionVisitor`、`TVirtualFactoryVisitorFindFirstUnitOutworld`、`TTokenConstructor<…ProductionFinishedVirtualFactory…>`。**没有** TeamProduction 专属 API 方法串（除类/注册名之外）。
- **TWorldInterface 核验**：`#115030` 17 属性，`ProductionFeedbackManager`（prop 1651）→ `TCurrentProductionFeedbackManager #115035`（3 字段）；`#115030` 闭包 18,364 对象不含 `#114250`/`#114244`。
- **生产参数所在**：`TUniteAuSolDescriptor.ProductionTime`（prop 460，1,925 条）、`ProductionPrice`（prop 457）、`ProductionYear`（prop 454）、`TUniteDescriptor.ProductionPrice`（prop 484）；`rd_mod-src/development/docs/FPV.md` L26 记录 `ProductionTime` 是 `TUniteAuSolDescriptor` 的整数秒字段（偏移 +BC，默认 0）。
- **检索**：`archive/research` 四个研究仓 + `archive/shelved` 的 md/txt/json/py/h/cpp 等 grep `TeamProduction` / `InGameTeamProduction` / `TeamProductionModule` / `TeamProductionController` 只命中旧工具 schema 与 `re_rtti.txt`，无社区专条；WGRD-Mod-Toolkit 的 units/decks 文档只讲通用 `ProductionTime`/`ProductionPrice`；web_search（2026-12-22）无 WGRD 权威页，只有通用 Wargame 增援/部署机制描述。

---

*结构 / 计数 / 引用 / 序列化 / 世界注册 / EXE 类证据：对 `data/ndf/everything.ndfbin`、`world.ndfbin`、`WarGame3.exe.orig` 只读复算，确定；运行期语义：推测。所有实验 `not_run`。*
