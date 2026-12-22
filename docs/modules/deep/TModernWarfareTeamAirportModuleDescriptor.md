# TModernWarfareTeamAirportModuleDescriptor — 队伍级 TeamAirport / 固定翼整备规则入口

> **状态**：`needs_test` · **置信度**：`推测`（结构、计数、引用 = 确定；运行期语义 = 推测）
> **档案**：[TModernWarfareTeamAirportModuleDescriptor.json](../../../data/modules/deep/TModernWarfareTeamAirportModuleDescriptor.json) · 2026-12-22 · `deep-teamairport`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,258 top-level）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)、[class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json)。另对 `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）做了只读 ASCII 串 / RTTI / PE 交叉引用扫描。**本轮不启动游戏、不改 NDF；`tests` 全部 `not_run`。**

## 0. 一句话

全库只有 **1 个** `TModernWarfareTeamAirportModuleDescriptor` 实例 **#114247**。它挂在经典 Wargame 队伍模板 `TModularUnitDescriptor #114244` 的 `Modules[0]{TeamAirportModule}` 上，只声明两个字段：`ControllerName='TeamAirportController'`（运行时控制器名）与 `SupplyDescriptor→TModernWarfareSupplyDescriptor #22`（固定翼整备速率规则）。**它不是参数表**：没有机场容量、机位/架数、飞机清单、整备计时、库存、射程等字段；要改整备速度只能去改 #22。

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **1**：`#114247`（class_id **279**，top=False） |
| 类计数排名 | 232 / 375（与另外 143 个单实例类并列；单实例类共 144 个） |
| 声明属性 | **2**：`ControllerName`（prop **1595**，TableString）、`SupplyDescriptor`（prop **1596**，ObjectReference） |
| 填充 | 2/2（100%）；未知 prop 0；无 `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug` |
| ControllerName | 索引 **29589** → `TeamAirportController` |
| 入边 | **1**：`#114244.Modules[0]{TeamAirportModule}` → `#114247` |
| 出边 | **1**：`SupplyDescriptor` → `TModernWarfareSupplyDescriptor #22`（#22 自身 0 出边） |
| 前向闭包 | 2 个对象 / 2 个类：`{#114247, #22}` |
| 共享 | 对象级无（入度均 1）；但链是全局队伍模板（NDF 只 1 份） |
| T-34-85M `#19914` 可达 | **0**（闭包交集 0） |
| EXPR | 无（宿主 #114244 有 `$/GFX/Everything/WargameTeamUnitDescriptor`） |

## 1. 它做什么 / 它在哪

`TModernWarfareTeamAirportModuleDescriptor` 属于 `TModuleDescriptor` 家族的一个 **controller + 引用** 型队伍模块描述符：它不是数字表，也不走 `TModuleSelector`；NDF 里能写的就是「用哪个运行时控制器（字符串）」与「哪一个补给规则叶对象」。

数据链（全库唯一）：

```text
TUniteDescriptorConstantes #114243  (class_id 277, top=True, 0 条 NDF 入边, 无 EXPR；RTTI: TSingleton<TUniteDescriptorConstantes>)
└─ TeamUnitDescriptor → TModularUnitDescriptor #114244  (_ShortDatabaseName='WargameTeamUnitDescriptor'，WorldIndex=2，top=True；
   │                                                  EXPR $/GFX/Everything/WargameTeamUnitDescriptor；Modules 8 项)
   └─ Modules[0] { 'TeamAirportModule' (TableString 29574) → TModernWarfareTeamAirportModuleDescriptor #114247 (class_id 279, top=False) }
        ├─ ControllerName (TableString 29589) = "TeamAirportController"
        └─ SupplyDescriptor → TModernWarfareSupplyDescriptor #22 (class_id 9, top=True; 7/10 fields; 0 出边)
             ├─ Fuel 80/s（成本 9.999999747378752e-06/s）
             ├─ Health 0.03/s（成本 5/s）
             ├─ Ammo 35/s（成本 35/s，UInt32）
             └─ SupplyPointCostInCommandPoints 0.01
```

**推断的行为（证据链较强但未实机/未反汇编）**：这是队伍航空/机场面板的固定翼整备服务入口。

- RTTI 里紧邻存在 `TModernWarfareTeamAirportModule`（运行期模块）、`TModernWarfareLogicTeamAirportModuleData`（数据类）与 `TCommonGameplayUnitModuleIATo3D<TModernWarfareLogicTeamAirportModuleData>`（模板特化），见 [re_rtti.txt L8750–8755](../../../archive/shelved/reverse_engineering/re_rtti.txt)。
- EXE 的 `TControllerNamesManager` 串区有 `TeamAirportControllerName`、`TModuleNamesManager` 串区有 `TeamAirportModuleName`；UI 有 `TUIWargame2InGameHUDAirportMenu` 以及 `AirportMenu_PlaneBloc_%1`、`AirportMenu_TogglagleButton`、`AirportTexture`。
- #22 只被本类 #114247 引用；其值 **35/s 弹、0.03 HP/s（1 HP≈33.3 s）、80/s 油** 与 Pijove《Logistics》的固定翼实测（**35 L/s**、**1 HP≈33 s**；EVAC 后整备，时间由打掉的弹药/油/HP 决定）吻合。TK3600 速查表和 WARNO 论坛帖都记 WGRD 的 `TModernWarfareSupplyDescriptor` **21=normal units、22=planes**。
- rd_mod [DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) L240–246：游戏本体没有地图内的机场/航母；**279 架固定翼全部靠 `AttacheAeroport` 从地图外起飞/返场，不占用地图机场**。因此 “TeamAirport” 不是地图建筑，而是队伍层的虚拟机场/整备服务。
- 验证边界：`TModernWarfareTeamAirportModule` 到底管理机场记录列表、整备计时还是机体可用性，只知名字与周边 RTTI/UI/社区行为，**没有反汇编到函数级**。本类在 NDF 没有机场容量、飞机列表、整备计时等字段。air_command 实验证明的“每组 9 架”是 EXE 硬限制（0xCC638C 等），**不在本描述符**。

## 2. 唯一实例与接线

### 2.1 对象本身

| 项 | 值 |
|---|---|
| 对象 id / 类 / class_id | `#114247` / `TModernWarfareTeamAirportModuleDescriptor` / **279** |
| top-level | **False**（不在 TOPO；嵌在 #114244.Modules 里） |
| 对象记录 | 解压后 `n.objects[114247].offset = 0x1088781`（十进制 17,336,193）；**40 B** |
| 声明属性（全部） | **2 个**：`ControllerName`（prop **1595**）、`SupplyDescriptor`（prop **1596**）；无未知 prop |
| 物理值 | ControllerName：TableString（0x07，4 B）→ 索引 **29589** = `TeamAirportController`；SupplyDescriptor：0x09 Reference 包装 → 0xBBBBBBBB ObjectReference → `(objectId=22, classId=9)` |
| 入边 | **1** 条：`#114244.Modules[0]` 的单键 map（键 TableString 29574 `TeamAirportModule`，值 `ObjectReference(114247,279)`） |
| 出边 | **1** 条：`SupplyDescriptor → (22,9)`；#22 的入边只有本对象这 1 条，出边 0 |
| 共享 | 无对象级共享（入度均 1）；但宿主是全局模板（见 §4.2） |

原始记录（解压后的字节流，偏移相对对象起点；不是压缩 `.ndfbin` 文件的绝对磁盘偏移）：

```text
+0   u32 0x00000117 = 279            # class_id → TModernWarfareTeamAirportModuleDescriptor
+4   u32 0x0000063B = 1595           # prop: ControllerName
+8   u32 0x00000007                  # TableString
+12  u32 0x00007395 = 29589          # STRG index → "TeamAirportController"
+16  u32 0x0000063C = 1596           # prop: SupplyDescriptor
+20  u32 0x00000009                  # Reference 包装
+24  u32 0xBBBBBBBB                  # ObjectReference
+28  u32 22                          # target object id
+32  u32 9                           # target class_id → TModernWarfareSupplyDescriptor
+36  u32 0xABABABAB                  # END_MARK
```

### 2.2 宿主与上游

| 层级 | 对象 | 关键字段 |
|---|---|---|
| 顶层常量 | `TUniteDescriptorConstantes #114243`（class_id 277，top=True，0 条 NDF 入边，无 EXPR） | `TeamUnitDescriptor→(114244,278)`；`AllianceUnitDescriptor→(114245,278)`；`GroupUnitDescriptor→(114246,82)`。RTTI 为 `TSingleton<TUniteDescriptorConstantes>` |
| 队伍宿主 | `TModularUnitDescriptor #114244`（top=True，class_id 278） | `_ShortDatabaseName='WargameTeamUnitDescriptor'`（STRG 29582）；`DescriptorId` 16 B = `00000000000000000000000032000000`（4×LE u32 `[0,0,0,50]`）；`WorldIndex=2`；`Modules` 长 8；EXPR `$/GFX/Everything/WargameTeamUnitDescriptor` |
| 槽 | `Modules[0]` | 单键 T_MAP：`'TeamAirportModule'`（TableString 29574）→ `ObjectReference(114247,279)` |
| 本模块 | `#114247` | `ControllerName='TeamAirportController'`（29589）；`SupplyDescriptor→#22` |
| 规则叶 | `TModernWarfareSupplyDescriptor #22` | class_id 9，top=True，7/10 字段，0 出边，入边仅 #114247 |

#114244 的 8 个模块（槽名 ≠ ControllerName，均为单键 map 直挂）：

| idx | 槽名 | 模块 id / 类 | ControllerName | 备注 |
|---:|---|---|---|---|
| 0 | `TeamAirportModule` | **114247** / `TModernWarfareTeamAirportModuleDescriptor` | `TeamAirportController` | SupplyDescriptor→#22（本类） |
| 1 | `TeamCurrencyManagerModule` | 114248 / `TTeamCurrencyManagerModuleDescriptor` | `TeamCurrencyManagerController` | PiggyBanks→#114258 |
| 2 | `TeamDeckModule` | 114249 / `TTeamDeckModuleDescriptor` | `TeamDeckController` | — |
| 3 | `TeamProductionModule` | 114250 / `TWargameTeamProductionModuleDescriptor` | `TeamProductionController` | — |
| 4 | `ModernWarfareTechnologieManager` | 114251 / `TModernWarfareTechnologieManagerDescriptor` | `ModernWarfareTechnologieManagerController` | — |
| 5 | `EventInfoManager` | 114252 / `TWargameEventInfoManagerDescriptor` | `EventInfoManagerController` | HudSoundManager→#18436 等 |
| 6 | `TeamDescription` | 114253 / `TWargameTacticalBattleTeamDescriptionModuleDescriptor` | `TeamDescriptionController` | — |
| 7 | `LinkAlliance` | 114254 / `TLinkAllianceModuleDescriptor` | `LinkAllianceController` | 与战略队伍 #114262 共享 |

### 2.3 下游：SupplyDescriptor → #22（7/10 字段）

| prop id | 字段 | 类型 | #22 写入值 |
|---:|---|---|---|
| 45 | `FuelSupplyCostBySecond` | Float32 | `9.999999747378752e-06` |
| 46 | `FuelSupplyBySecond` | Float32 | `80.0` |
| 47 | `HealthSupplyCostBySecond` | Float32 | `5.0` |
| 48 | `HealthSupplyBySecond` | Float32 | `0.029999999329447746` |
| 49 | `AmmunitionSupplyBySecond` | UInt32 | `35` |
| 50 | `AmmunitionSupplyCostBySecond` | UInt32 | `35` |
| 51 | `SupplySupplyBySecond` | Float32 | **未写** |
| 52 | `SupplySupplyCostBySecond` | Float32 | **未写** |
| 53 | `DefaultSupplyRange` | Float32 | **未写** |
| 54 | `SupplyPointCostInCommandPoints` | Float32 | `0.009999999776482582` |

- 按 WGRD-Mod-Toolkit `units.md` L123–128 的 0.2 s 公式（`maximum=deliveryRate*0.2*mult`、`cost=costRate*0.2*mult*delivered/maximum`；mult 未实测）：若 mult=1，满额每 tick 上限 16 Fuel / 0.006 HP / 7 弹，满额成本 2e-6 / 1 / 7。
- **#21 不是这个规则**：#21 是 18 个 `TModuleModernWarfareSupplyDescriptor` / 92 个普通补给单位共用的规则（Fuel 30/5、Health 0.1/5、Ammo 25/25、Supply 50/50、DefaultSupplyRange 52000≈700 m；不写 CP 成本）。#22 只被本类引用；不要互换。
- `SupplyPointCostInCommandPoints=0.01` 只有 #22 写，语义/单位未解（每补给点？每秒？每次整备？）——见 §9。

## 3. 全部声明属性（2 个）

### 3.1 `ControllerName`（prop 1595，TableString，1/1）

| 项 | 内容 |
|---|---|
| 原始类型 | 0x07 TableString（4 B STRG 索引） |
| 值 | **29589 → `TeamAirportController`**；该 String 值在全库只出现 1 次（就是 #114247.ControllerName） |
| 含义 | 队伍机场模块的 controller 名；引擎按名字装配运行时实现（RTTI: `TModernWarfareTeamAirportModule` / `TModernWarfareLogicTeamAirportModuleData` / `TCommonGameplayUnitModuleIATo3D<…>`）。它**不是**宿主槽名 `TeamAirportModule`，**不是**模块类名，**不是**显示文本。 |
| 典型值 | 唯一值；同家族 4 个 TModularUnitDescriptor 的 15 条 Modules 边共 12 个不同 ControllerName，全部在 EXE 命中（见 [TModularUnitDescriptor.md](TModularUnitDescriptor.md) L190）。 |
| 改法 | 只能写 4 B STRG 索引；`core/ndf_edit.py` 的 `NdfEditor.set_scalar` 不支持 TableString。需要新字符串先用 `core/ndf_build.add_string` 追加，再写索引。**不要**照抄 EXE 字段名 `TeamAirportControllerName` 或模块名 `TeamAirportModuleName`；只确认了原版值，未知值/换 controller 的后果未测（MWTA-04）。 |

### 3.2 `SupplyDescriptor`（prop 1596，ObjectReference→TModernWarfareSupplyDescriptor，1/1）

| 项 | 内容 |
|---|---|
| 原始编码 | `0x09`（Reference）→ `0xBBBBBBBB`（ObjectReference）→ u32 objectId **22** → u32 classId **9**；对象内偏移 +28/+32（解压后） |
| 值 | **#22**（TModernWarfareSupplyDescriptor，#22 top=True、class_id 9、7/10 字段、0 出边；入边仅 #114247） |
| 含义 | 队伍机场/固定翼的补给规则叶对象：Fuel 80/s、Health 0.03/s、Ammo 35/s、Fuel/Health/Ammo 各自成本、CP 成本 0.01。全库只有两个类声明 `SupplyDescriptor`：`TModuleModernWarfareSupplyDescriptor`（18 个，全→#21，普通单位）与本类（1 个，#22）。 |
| 典型值 | 唯一值 #22；缺 `SupplySupplyBySecond`、`SupplySupplyCostBySecond`、`DefaultSupplyRange`。 |
| 改法 | **改整备速度 = 改 #22 的标量**，本字段不用动。要换规则对象：写新 OREF 的 id + classId=9（#22 同类的其它对象；例如 clone 的 R'）。不要把 id 改成 21 当作复制规则——#21 是普通单位规则，会改变固定翼行为（MWTA-03）。`NdfEditor.set_scalar` 不支持 ObjectReference。不要给 #22 盲补缺字段（缺失≠0）。 |

## 4. 引用 / 入边 / 共享 / T-34 / 家族

### 4.1 入边（正好 1 条）

- `TModularUnitDescriptor #114244.Modules[0]` 的单键 map：键 `TeamAirportModule`（TableString **29574**），值 `ObjectReference(114247, 279)`。
- 全库对 126,019 个对象递归扫描所有 `T_LIST` / `T_MAPLIST` / `T_MAP` / `ObjectReference`：**没有第二条入边**；**0 个 TModuleSelector** 指向它；没有普通单位模块指向它。

### 4.2 出边 / 共享

- 出边正好 1 条 → `TModernWarfareSupplyDescriptor #22`。
- 对象级无共享：#114247 入度 1、#22 入度 1（都只来自这条链）。
- 但宿主链是 **全局队伍模板**：NDF 只有一份 `#114243 → #114244 → #114247 → #22`，不是每队/每玩家一份的数据。改 #114247 或 #22 影响该模式下所有经典 Wargame 队伍（运行期是否会复制成 per-team 实例未测）。
- 同宿主的 8 个模块里，唯一被两个宿主共享的是 `#114254 TLinkAllianceModuleDescriptor`（#114244 与 #114262 共用），**不是本类**。
- EXPR：#114244 有 `$/GFX/Everything/WargameTeamUnitDescriptor`；#114243、#114247、#22 均**没有** EXPR 路径。

### 4.3 T-34 可达性

- `Unit_T34_85M #19914` 的 BFS 闭包 295 对象，与本类反向闭包 `{#114243,#114244,#114247}` **交集 0**；其 25 条 Modules 没有 `TeamAirportModule` 槽。
- 本类不是普通单位模块，不在单位页可达引用里；也不在 `data/editor/project.json`、`core/deep_clone.CLONE_CLASSES`（两处 `TeamAirport` 0 命中）。

### 4.4 家族对照（别混）

| 对象 / 类 | 层级与位置 | 字段 | 角色（推测/已证） | 与本类 NDF 引用 |
|---|---|---|---|---|
| **`#114247 TModernWarfareTeamAirportModuleDescriptor`** | 队伍层；#114244.Modules[0] | ControllerName、SupplyDescriptor | 队伍机场模块；controller + 补给规则入口 | 本体 |
| `#22 TModernWarfareSupplyDescriptor` | 规则叶；top=True | 10 声明 / 7 写（#22） | 固定翼整备速率规则；Pijove 实测吻合 | **本类→#22（1）** |
| `#21 TModernWarfareSupplyDescriptor` | 规则叶；top=True | 9/10 写 | 普通补给单位规则；18 模块 / 92 单位 | 无引用（同类的另一实例） |
| `#45206 TAttacheAeroportModuleDescriptor` | 单位层；279 架固定翼经 selector #32309 | ControllerName='AttacheAeroportController' | 每机“归场”占位控制器，无参数 | **0 互引** |
| `#77121 TAirplaneModuleDescriptor` | 公司层；279 家公司直挂 | ControllerName='AirplaneController'、EvacuationTime=8.0 | 公司级撤离/离场时长（字段名/旁证） | **0 互引** |
| `#114248 TTeamCurrencyManagerModuleDescriptor` | 队伍层；#114244.Modules[1] | ControllerName、PiggyBanks | 队伍货币管理器（兄弟） | 无引用 |
| `#114255 TAllianceDescriptionModuleDescriptor` | 联盟层；#114245.Modules[0] | ControllerName | 经典联盟描述（兄弟家族） | 无引用 |
| WARNO `TTeamAirportModuleDescriptor` | WARNO 引擎（另一游戏） | — | WARNO 的对应类名 | WGRD 375 类中**没有**此类名 |

### 4.5 全库分布

- 实例：**仅 #114247**；126,019 对象中 1 个；按对象数降序并列首排名 **232/375**（单实例类 144 个）。
- class_id **279**；property id 连续 **1595、1596**，与 #114243–#114276 的 team / ghost 常量、模块对象同属一个 id 邻域。
- TableString 使用：`TeamAirportModule`（29574）全库只 1 次（#114244.Modules 键）；`TeamAirportController`（29589）全库只 1 次（#114247.ControllerName）；ControllerName=29589 的对象只有 #114247。
- 无 EXPR；无 TModuleSelector；非 top-level；`#22` 是 top-level。

## 5. EXE / RTTI 静态证据（只读，未执行）

- **类名 / 字段**：`data/orig/WarGame3.exe.orig` 文件偏移 `0x15c5540` → VA `0x19c6140` 为 `TModernWarfareTeamAirportModuleDescriptor`，其后紧跟字段串 `SupplyDescriptor`。RTTI：`0x1af0fc0`→`0x1ef1bc0` `TModernWarfareTeamAirportModuleDescriptor@IA@Eugen`。
- **运行期类**：`0x1af1004` `TModernWarfareTeamAirportModule`；`0x1af103c` `TModernWarfareLogicTeamAirportModuleData`；`0x1af10f0` `TCommonGameplayUnitModuleIATo3D<TModernWarfareLogicTeamAirportModuleData>`。另有 `TModuleDescriptor@IA@Eugen`（[re_rtti.txt L6686](../../../archive/shelved/reverse_engineering/re_rtti.txt)）与 `TModuleInstance` 家族。见 [re_rtti.txt L8750–8755](../../../archive/shelved/reverse_engineering/re_rtti.txt)。
- **名字表**：文件偏移 `0x15a5d30`→VA `0x19a6930` 为 `TeamAirportControllerName`（`TControllerNamesManager` 串区，附近 `0x15a4f10`）；`0x15aca98`→VA `0x19ad698` 为 `TeamAirportModuleName`（`TModuleNamesManager`，附近 `0x15ac080`）。两者都只是**字段名样式**串；EXE 中找不到独立的 `'TeamAirportController'` 值字面量（只作为 `...Name` 前缀）。
- **代码交叉引用（VA）**：`0xA8430B–0xA84315` 附近 `push 0x1e4` → `push 0x19a6930 'TeamAirportControllerName'`（controller 名编号表，0x1e4=484）；`0xB1D7AB` 附近 `push 0x194` → `push 0x19ad698 'TeamAirportModuleName'`（module 名编号表，0x194=404）；`0xCBCBE3` 附近 `push 0x19c6140`（类名串）并调用 `0x54F140`，返回值写入 `[0x204DEC4]`。说明类名/字段名被代码实际引用，不只是字符串；这些编号的语义未解。
- **UI 串**：`0x1b86bbc` `TUIWargame2InGameHUDAirportMenu@Wargame@Eugen`；`0x160d050` `AirportMenu_PlaneBloc_%1`；`0x160d37c` `AirportMenu_TogglagleButton`；`0x161bcc0` `AirportTexture`。它们是“机场面板”界面的旁证，不是与本类的直接 NDF 引用。
- **没有找到**：本类专属的 Lua API、可直接读的 TeamAirport 逻辑函数、或可判定 `SupplyPointCostInCommandPoints` 语义的字段说明。`air_command` 的只读探针 `air_command_probe.py` L56–60 会读取所有本类字段，说明该工具把本类作为机场/航空数据的一部分，但没有行为细节。
- **不要误用**：WARNO 的 `TTeamAirportModuleDescriptor`（Steam 帖中的 `GameData/Gameplay/Unit/Tactic/Team.ndf`）是另一款游戏的类名/路径；WGRD 375 类只有 `TModernWarfareTeamAirportModuleDescriptor`，位于 `everything.ndfbin`。

## 6. 怎么用 / 怎么改

### 6.1 定位

`TUniteDescriptorConstantes #114243.TeamUnitDescriptor → TModularUnitDescriptor #114244 → Modules[0]{TeamAirportModule → #114247} → SupplyDescriptor → #22`。

- 不在 T-34 / 普通单位闭包；不在 `/unit` 的添加模块项目数据；用表编辑器/对象页按 id 或类名过滤，或 NDF 工具直接改。
- 本类不经过 `TModuleSelector`；原版是 #114244.Modules 单键 map 直挂，不要包 selector、不要挂到 `unit.Modules`。

### 6.2 改整备速度（最常见）

1. 改 **#22** 的标量：
   - `FuelSupplyBySecond` 80→X（`FuelSupplyCostBySecond` 仍是 9.999999747378752e-06）；
   - `HealthSupplyBySecond` 0.03→X（Cost 5）；
   - `AmmunitionSupplyBySecond` 35→X（Cost 35；两个都是 UInt32）；
   - 或改 `SupplyPointCostInCommandPoints` 0.01（语义未证）。
2. #22 全库只有 #114247 这一条入边：**不会**影响 18 个普通补给模块 / 92 个普通单位（它们全用 #21）。但这是全局队伍模板——所有经典 Wargame 队伍共用，改前备份，先 clone #22→R'，再把 #114247.SupplyDescriptor 改成 `(R', 9)`。
3. 若担心共享，先 clone 并重指；若直接改 #22，原有队伍的 TeamAirport 永远读同一 #22。不要拿 #21 覆盖 #22。

### 6.3 改 ControllerName

- 只能写 4 B STRG 索引（#114247 对象内 +12）；`core/ndf_edit.py` 的 `NdfEditor.set_scalar` 不支持 TableString。
- 要新名字：`core/ndf_build.add_string` 追加 → 记住返回索引 → 写 4 B。写入的应是 NDF 值（`TeamAirportController`，无 `Name` 后缀），不是 EXE 字段名 `TeamAirportControllerName`。
- 原版只有 `TeamAirportController`；换成另一已注册 controller（如 29590）或未知串的行为未测。先按 MWTA-04 在一次性副本验证。

### 6.4 换 SupplyDescriptor 目标

- 原始编码：`0x09` Reference → `0xBBBBBBBB` ObjectReference → u32 id → u32 classId。当前 `(22, 9)`；对象内 +28 为 id、+32 为 classId。
- 要换对象，写新 id 并保持 classId=9（TModernWarfareSupplyDescriptor）。`NdfEditor.set_scalar` 不支持 ObjectReference，需要 4 B/8 B 手动补丁或重建工具。
- 验证消费链的最短实验：改成 `(21,9)` 看固定翼整备是否变成 #21 的速率（MWTA-03）。

### 6.5 改槽 / 增删模块

- `#114244.Modules` 是 T_LIST，8 项都是单键 T_MAP；TeamAirport 在 index 0。
- 改槽键（TableString）或删项会改变对象记录 / 列表长度 → 需重建 OBJE 与各 section/TOC；仓库没有现成的 list 编辑器。`core/ndf_build.clone_object` 会把克隆对象追加进 **TOPO**（top=True），而原版模块对象 top=False；克隆 #114247 后要留意并手动修 TOPO 位（是否必需未测）。
- 原版槽键 `TeamAirportModule` 固定；改未知键/把模块移到别的 index 都属未测（MWTA-05/06）。

### 6.6 改完核对

- 全库仍只 1 个本类对象 #114247；class_id=279，top=False；只有 prop 1595/1596。
- ControllerName=29589（或你改的索引）；SupplyDescriptor=(22,9)（或你的 R'）。
- #114244.Modules[0] 的键仍 29574，值=(114247,279)；#22 仍 7 属性，唯一入边来自 #114247；#21 与 18 个普通补给模块未被改动。

## 7. 坑（速查）

1. **唯一实例 #114247**，class_id 279，top=False；不要与 #114248（TTeamCurrencyManagerModuleDescriptor，同宿主 Modules[1]）或 #114255（TAllianceDescriptionModuleDescriptor）混。
2. **只有 2 个字段**：没有机场容量/机位/架数、飞机清单、整备计时、冷却、库存、射程。每组 9 架的限制在 EXE（air_command 的 0xCC638C 等），不在本类。
3. `ControllerName` 的 **29589 是 STRG 索引**，不是字面值；实际是 `TeamAirportController`（不是 `...ControllerName`，不是 `TeamAirportModuleName`，不是槽名 `TeamAirportModule`）。
4. 槽键 `TeamAirportModule`（29574）≠ ControllerName（29589）；槽键是 #114244.Modules 的 map 键，字段在描述符内。
5. `SupplyDescriptor` → **#22**，不是 #21：18 个普通补给模块全→#21；只有本类→#22。#21 的 30/0.1/25/50 + 52000 与 #22 的 80/0.03/35/35 + CP 0.01 不同，别覆盖。
6. 改 #22 会影响所有经典 Wargame 队伍（NDF 只 1 份全局模板）；不会影响 92 个普通补给单位。clone #22→R' 再重指可保留原版；#114247 本身仍旧只有一份。
7. 不是 `TAttacheAeroportModuleDescriptor #45206`（单位级、279 机、selector #32309、无参数），不是 `TAirplaneModuleDescriptor #77121`（公司级、EvacuationTime=8.0）；三者无 NDF 互引（归场 / 公司撤离 / 队伍整备）。
8. #114247 非 top-level、不在 TOPO、无 EXPR、无 `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug`；不要按 #114244 的 4 字段模板给它补。
9. 无 TModuleSelector 入边；不要包 selector，不要挂 unit.Modules。
10. 不要删 #114243：top=True、0 入边、无 EXPR，但 RTTI 是 `TSingleton<TUniteDescriptorConstantes>`，是 Team/Alliance/Group 的常量根；#114244 另有 EXPR。
11. #22 缺 SupplySupply×2、DefaultSupplyRange（7/10）：缺失≠0；不要盲补 0/52000。CP 成本 0.01 的语义未证。
12. `NdfEditor.set_scalar` 不支持 TableString / ObjectReference；改值需 4 B / 8 B 手动补丁。列表增删需重建；`clone_object` 会把新对象标 top=True，和原版 top=False 不同。
13. T-34-85M 不可达；不在 `data/editor/project.json`、`core/deep_clone.CLONE_CLASSES`、`/unit` 的添加模块里；从对象页/表编辑器或直接 NDF 编辑。
14. EXE 中 `TeamAirportControllerName`（编号 0x1e4=484）与 `TeamAirportModuleName`（0x194=404）只证明名字被登记；任意新名字/换 controller/删模块/换槽键都未测（MWTA-04/05/06）。
15. Army General 的 `#114262 WargameStrategicTeamUnitDescriptor` 5 个槽里没有 TeamAirport；不要假定跨模式/跨宿主自动生效（MWTA-08）。
16. WARNO 的 `TTeamAirportModuleDescriptor` 是另一游戏的类名；WGRD 只有 `TModernWarfare...`。

## 8. 实验规格（全部 `not_run`；交给统一测试通道）

- **MWTA-01-baseline-airport-rearm**（`not_run`）：原版，不改 NDF。经典 Wargame 遭遇战里取固定翼，分别打空弹 / 掉油 / 受伤 → EVAC，读机场面板整备时间并拟合每秒补给量；记 1 HP 整备时间。预期弹≈35/s、HP≈0.03/s（1 HP≈33.3 s）、油≈80/s，与 Pijove、Steam 帖相符；若不符，本类→#22 的消费假设需重估。
- **MWTA-02-rule22-rate-clones**（`not_run`）：一次性副本 clone #22→R22a（仅 Ammo 35→70）、R22b（仅 Fuel 80→160）、R22c（仅 Health 0.03→0.06），逐项把 #114247.SupplyDescriptor 指过去（classId 9）；测对应通道耗时是否≈减半、其它通道不动、普通单位用 #21 不受影响。
- **MWTA-03-swap-supply-to-21**（`not_run`）：一次性副本把 #114247.SupplyDescriptor 由 `(22,9)` 改为 `(21,9)`，看固定翼整备是否变成 #21 的 30/0.1/25/50。若完全不变，说明还有别的规则源。
- **MWTA-04-controller-key**（`not_run`）：一次性副本 clone #114247→M'，把 #114244.Modules[0] 的值改指 `(M',279)`；A 保持 29589 对照、B 改为 add_string 新串 `'XTeamAirportController'`、C 改为 29590。看加载/日志/机场面板/整备是否变化，判定 ControllerName 是否分派键。
- **MWTA-05-slot-key-and-order**（`not_run`）：A 改 #114244.Modules[0] 的键 29574→新串 `'TeamAirportModuleX'`；B 不改键只把 TeamAirport 项移到 Modules[1]。看槽键是否硬识别、顺序是否影响。
- **MWTA-06-remove-teamairport-module**（`not_run`）：一次性副本从 #114244.Modules 删去 `{TeamAirportModule→#114247}`（要重建 OBJE/CHNK/各 section），看加载、开局、航空面板、飞机整备是否失效；高风险。
- **MWTA-07-commandpoint-cost**（`not_run`）：一次性副本仅改 #22.SupplyPointCostInCommandPoints（0.01→0、0.01→1.0），让固定翼耗弹后 EVAC，记录前后指挥点/部署点与整备时间，判定是否真扣 CP 及计量。
- **MWTA-08-add-to-strategic-team**（`not_run`）：一次性副本 clone #114247→M' 并给 #114262.Modules 增 `{TeamAirportModule→M'}`；进 Army General 看是否报错/有效。用于判定是否只被经典 Team 层消费。

## 9. 不确定项（open_questions）

1. `ControllerName` 是否真正参与运行期分派（按字符串/按类/按宿主槽）？未知 controller 是报错、忽略还是崩溃？（MWTA-04）
2. `TModernWarfareTeamAirportModule` / `TModernWarfareLogicTeamAirportModuleData` 的职责与字段：是否管理机场记录列表、EVAC 整备计时、航空面板备勤卡？只有 RTTI 与外部 UI 观察，未反汇编到函数级。
3. `SupplyDescriptor #22` 是否真的被 TeamAirport 读取？与 `TAttacheAeroportModuleDescriptor #45206`（每机归场）、`TAirplaneModuleDescriptor #77121`（公司层 EvacuationTime=8.0）如何协同？三者 NDF 无互引。
4. 固定翼整备公式是否就是 Toolkit 的 0.2 s × rate 模型？Pijove 只直接测到弹药 35 L/s 与 1 HP≈33 s；Fuel 80/s 没有找到实测。
5. #22 缺 3 个字段：缺省是“通道不适用/0”还是回退到某个默认（如 52000）？给 #22 补值有无副作用？
6. `SupplyPointCostInCommandPoints=0.01` 的语义/单位/是否扣 CP？（MWTA-07）
7. 全局模板 vs 每队：NDF 只有一份 #114247/#22，运行期是否每队复制实例？多队/联机里修改一份是否对双方同时生效？
8. 入口是 #114243.TeamUnitDescriptor、#114244 的 EXPR 名，还是两者兼需？#114243 0 入边、无 EXPR 但是 TSingleton。
9. `TeamAirportModule` 槽键（29574）与 `TeamAirportModuleName`（0x194）如何对应？`TeamAirportControllerName`（0x1e4）的编号 484 是谁的枚举？
10. `Modules` 顺序（TeamAirport 是 index 0）是否影响初始化/顺序？
11. 为什么 Army General 的 #114262 没有 TeamAirport？其固定翼是否另有整备规则？给 #114262 加上会怎样？（MWTA-08）
12. 机场面板的每组 9 架限制（EXE 硬编码）与本类是否有关？本类无字段，但 TeamAirport 运行时是否会读取该限制？
13. TeamAirport 是否只在有航空走廊/航空资格的地图/模式里实例化或生效？（AIR_COMMAND：原生空军走廊丢失会收起机场 UI）
14. 自造第二个实例（clone #114247 挂到别处/别的槽）会被接受吗？clone_object 的 top=True 嵌套模块是否需手改 TOPO？
15. 全 VFS 其余 12,092 个 ndfbin、存档/战役文件是否还有本类副本？邻类深档记载全 VFS 仅 everything 一处；本轮只重扫 everything.ndfbin 与 VFS 路径索引，未重新解包全量扫描。

## 10. 证据与来源

### 10.1 关键复核数字

- 文件：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,258 top-level / 30,362 STRG / 16,219 TRAN。
- 类：`TModernWarfareTeamAirportModuleDescriptor`，class_id 279，对象 **1** 个：`#114247`（top=False；解压后 OBJE 偏移 `0x1088781`；40 B）。
- 属性：prop **1595** `ControllerName`（TableString，29589）；prop **1596** `SupplyDescriptor`（0x09→0xBBBBBBBB，objectId=22，classId=9）；2/2 填充、0 未知。
- 入边 1（#114244.Modules[0] 键 29574）；出边 1（#22）；#22 入边 1、出边 0；#114247 前向闭包 2；反向 3。
- #114244：top=True，class_id 278，DescriptorId `[0,0,0,50]`（16 B = `00…0032000000`），`_ShortDatabaseName='WargameTeamUnitDescriptor'`（29582），WorldIndex=2，Modules 8 项，EXPR `$/GFX/Everything/WargameTeamUnitDescriptor`。
- #114243：class_id 277，top=True，0 入边，无 EXPR；`TeamUnitDescriptor→#114244`、`AllianceUnitDescriptor→#114245`、`GroupUnitDescriptor→#114246`。
- #22：class_id 9，top=True；7/10 字段（Fuel 80/9.999999747378752e-06、Health 0.029999999329447746/5、Ammo 35/35、CP 0.009999999776482582；缺 SupplySupply×2、DefaultSupplyRange）。
- 字符串：`TeamAirportModule`（29574）1 次、`TeamAirportController`（29589）1 次；ControllerName=29589 的只有 #114247。
- 分布：1/126,019 对象；并列首排名 232/375（单实例类 144 个）。
- T-34-85M #19914：闭包 295 对象，与本类交集 0；25 条 Modules 无 TeamAirportModule。
- 工具现状：`data/editor/project.json` 无 TeamAirport；`core/deep_clone.CLONE_CLASSES` 无本类；`NdfEditor.set_scalar` 不支持 TableString/ObjectReference；`clone_object` 会追加 TOPO（top=True）。

### 10.2 来源

- [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2（L27–52）、§3（L54–63）；[DEEP_ERRATA.md](../DEEP_ERRATA.md)（本类没有 import 字段；未把 TRAN 名字当值）。
- [schema_reference.json](../../../data/reports/schema_reference.json)、[ndf_dictionary.json](../../../data/reports/ndf_dictionary.json)、[schema_classes.json](../../../data/reports/schema_classes.json) L225；[class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json)；[component_audit.json](../../../archive/shelved/bigmek_data/schema/component_audit.json)（count=1，sample_ids=[114247]）。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L573、L447、L488、L572、L466。
- [TModularUnitDescriptor.md](TModularUnitDescriptor.md) L41、87、131、172–175、190、210、240、251；[TModernWarfareSupplyDescriptor.md](TModernWarfareSupplyDescriptor.md) L5、23、28、37–39、119、135；[TModuleModernWarfareSupplyDescriptor.md](TModuleModernWarfareSupplyDescriptor.md) L154、222、239；[TAttacheAeroportModuleDescriptor.md](TAttacheAeroportModuleDescriptor.md) L108–109、166、191；[TAirplaneModuleDescriptor.md](TAirplaneModuleDescriptor.md) L138、203；[TFuelModuleDescriptor.md](TFuelModuleDescriptor.md) L168；[TGroupModuleDescriptor.md](TGroupModuleDescriptor.md) L31。
- [TTeamCurrencyManagerModuleDescriptor.json](../../../data/modules/deep/TTeamCurrencyManagerModuleDescriptor.json)、[TAllianceDescriptionModuleDescriptor.json](../../../data/modules/deep/TAllianceDescriptionModuleDescriptor.json)（家族结构/EXE 方法对照）。
- [05-identity-logic.md](../05-identity-logic.md) — 旧浅层 14 类里没有 TeamAirport 条目（grep 0 命中）；未沿用旧 TRAN 名字。
- [rd_mod DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) L240–246；[AIR_COMMAND.md](../../../archive/research/rd_mod-src/development/docs/AIR_COMMAND.md) L9–23、43–48、54、64–77；[air_command_probe.py](../../../archive/research/rd_mod-src/development/tools/runtime/air_command_probe.py) L56–60。
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L8750–8755、L12870；`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785…ecde`）只读扫描（未执行/未改）。
- [units.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md) L114–129（Supply 速率/成本 0.2 s 公式）。
- [Pijove《Logistics》](https://intrepidtoad.com/pijove/articles/Logistics.html)（2021-05-17；固定翼 EVAC 整备 35 L/s、1 HP≈33 s；已 fetch）。
- [TK3600 速查表](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（"Tmodernwarfaresupplydescriptor 21: normal units 22: planes"；已 fetch）。
- [WARNO Modding「How to mod Airplane supply rate?」](https://steamcommunity.com/app/1611600/discussions/1/3812910027107183908/)（搜索摘要：WGRD 21=land、22=air；WARNO 类名/路径是另一游戏；页面 fetch 超时）。
- [WARNO Modding「Fighter Jet repair time」](https://steamcommunity.com/app/1611600/discussions/1/4132682727131979949/)（搜索摘要：WARNO 的 TTeamAirportModuleDescriptor 在 Tactic/Team.ndf；fetch 超时）。
- [WGRD「Planes - Redeployment time」](https://steamcommunity.com/app/251060/discussions/0/154641879461999348)（搜索摘要：整备时间由 ammo/fuel/hitpoints 消耗决定；fetch 超时）。
- web_search 2026-12-22：`TeamAirportController` / `TModernWarfareTeamAirportModuleDescriptor` / `TeamAirportModule` 无 WGRD 专属字段级结果；只命中上述 WARNO 帖、TK3600 速查表与无关页面。

## 11. 订正 / 口径

- 任务线索中的 `#114247` **确为本类唯一实例**（class_id 279），不是 TTeamCurrencyManagerModuleDescriptor 或 TAllianceDescriptionModuleDescriptor；#114244.Modules[0] 的值 `(114247,279)`，键 `TeamAirportModule`。
- schema_reference 的 `samples ['29589']` 是 TableString 索引，真实值 `TeamAirportController`；`['-> TModernWarfareSupplyDescriptor']` 的实指 id=22。
- 本轮未发现既有深档有错：#114243→#114244→#114247→#22 与 TModernWarfareSupplyDescriptor / TModularUnitDescriptor / TTeamCurrencyManagerModuleDescriptor / TAllianceDescriptionModuleDescriptor / TAirplaneModuleDescriptor / TAttacheAeroportModuleDescriptor 的既有记录一致。
- 新增确认：无 EXPR、无 TModuleSelector 入边、#114247 入边 1、#22 入边仅 #114247、T-34-85M 不可达、#114247 top=False 而 #22 top=True、全库只 1 个本类实例。
