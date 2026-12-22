# TSelectionDisplayOrderWargame · 选择显示顺序（Wargame）—— 全局 NATO 兵种图标排序表

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-selectiondisplayorder` · 状态 **needs_test** · 置信度 **推测**
> （类/实例/属性/边/历史层/RTTI/字段注册是只读全量重算；「选择界面按它排序」是推断，游戏内未测。）
>
> 机器可读版：[TSelectionDisplayOrderWargame.json](../../../data/modules/deep/TSelectionDisplayOrderWargame.json)
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，375 类 / 126,019 对象）+ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，PE32，ImageBase 0x400000）+ `data/orig/_ndfL_*.orig` 的 11 个历史层。本轮只读解析，未改 NDF、未启动游戏。
>
> 相关深档：[TWargameLabelModuleDescriptor](TWargameLabelModuleDescriptor.md)（同词表的 `NATOTextureName` 与贴图）、[TSelectionModuleDescriptor](TSelectionModuleDescriptor.md)（单位可选/高亮，不是本类）、[TCurrentSelectionFeedbackManager](TCurrentSelectionFeedbackManager.md) / [TCurrentProductionFeedbackManager](TCurrentProductionFeedbackManager.md)（选择/生产反馈，不是本类）。

## 0. 一句话

**`TSelectionDisplayOrderWargame` 是全库唯一的顶层单例 `#115154`（class_id 317，EXE RTTI 里是 `TSingleton<…>`），只有一个字段 `NATOIconOrder`：55 个 `TableString` 的有序列表，给出北约兵种图标类别（`NATO_Command_Helico` … `NATO_Supply_FOB`）的全局显示顺序。** 这 55 个字符串与公司兵牌标签 `TWargameLabelModuleDescriptor.NATOTextureName` 同词表（47 个在用、8 个未用；另有旧名 `CorvetAA`×3 在表外），整体排列从「指挥/空中」到「补给」；最合理的解释是**选择界面/多选 HUD 按兵种图标类别排序的全局表**（推测，未测）。它不是单位模块、不是可选性开关，也没有任何 ObjectReference 指向它。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TSelectionDisplayOrderWargame`，`everything.ndfbin` 里 class_id **317** |
| 实例 | **1**（`#115154`，全库唯一；`top=True`） |
| 声明属性 | **1** 个：prop_id **1751** `NATOIconOrder`，`List`（元素 `0x07 TableString`，55 项）；与 schema_reference 完全一致 |
| 填充 | 1/1（100%）；55 个值互不重复 |
| 值 | 55 个北约兵种图标类别名；47 个被 2,191 个公司标签的 `NATOTextureName` 使用；8 个 0 使用 |
| 出边 | **0** 条 ObjectReference（55 项全是 `TableString`） |
| 入边 | **0** 条 ObjectReference；0 条 import；无 EXPR 导出 |
| 正向闭包（含自身） | **1** 个对象（只有它自己，无任何 OREF 出边） |
| 反向闭包（含自身） | **1** 个对象（无任何 OREF 入边） |
| `top` | **True**（TOPO 0 基第 24,642 位 / 共 30,258） |
| 名字 | 无 `ClassNameForDebug`、无 `_ShortDatabaseName`；**无 EXPR 导出名** |
| 对象记录 | 解压偏移 **0x1095C19**（17,390,617），**460 B**（0x1CC）；前项 #115153、后项 #115155 `TTypeListForPlane` |
| 单位 / T-34 | 对象级不可达（T-34 #19914 闭包 295 个对象不含它）；词表级：T-34 的 Label `NATOTextureName='NATO_Armored'` = 本表下标 23 |
| 历史层 | 11 个 `_ndfL_*.orig` 都：class_id 317、1 实例、top=True、1 字段、**55 项逐项相同**；对象 id 104561→…→115154 |
| EXE | RTTI `TSingleton<TSelectionDisplayOrderWargame>`；类注册 0x9b6f70、实例工厂 0x9b7810（0x30 B）、字段注册 0x9b81c0（`TPropertyFastAndDumbReadWriteField<evector<TEugString>>`，+0x1c）；**没找到读它的运行时函数** |
| 定位 | 全局「选择显示顺序」数据对象 / 单例；不是单位模块、不承载玩法数值、不进 `Modules`、不进 `/unit` 引用链 |

对象记录（`core/ndf.py` 解压后，偏移 0x1095C19 起 460 B）结构：

```text
class_id=317 (3d010000) | prop_id=1751 (d7060000) | type=List 0x11 | count=55 (0x37)
[0] 07 00 00 00 28 5d 00 00   -> TableString idx 23848 = NATO_Command_Helico
[1] 07 00 00 00 b9 4f 00 00   -> 20409 = NATO_Command_Vehicle
...
[54] 07 00 00 00 98 5c 00 00  -> 23704 = NATO_Supply_FOB
AB AB AB AB                   -> 对象结束标记
```

每项 8 B = u32 类型 0x07 + u32 STRG 下标；精确的 55 个下标见 §3。

## 2. 它做什么

### 2.1 数据中的位置与含义

```text
TSelectionDisplayOrderWargame #115154   (class_id 317, top=True, TSingleton)
  └─ NATOIconOrder : List<TableString>[55]
       [0]  NATO_Command_Helico        (STRG 23848; 16 labels)
       [1]  NATO_Command_Vehicle       (20409; 33)
       ...
       [23] NATO_Armored               (20329; 271)   ← T-34 的 Label #87907 用的就是它
       ...
       [54] NATO_Supply_FOB            (23704; 2)
```

- 对象没有名字、没有其它属性；`top=True`，无 ObjectReference 入/出边，也没有 EXPR 导出名（只能按类或 id 定位）。
- 值的含义不是「命令」而是「兵种图标类别名」：它们与公司兵牌标签 `TWargameLabelModuleDescriptor.NATOTextureName` 的 48 种取值高度重合（47/55），而不是与 `NATOTexture`/`RTSTexture` 的贴图对象直接相关（那两个是 ObjectReference）。
- **最合理的用途（推断）**：选择界面（尤其是多选 HUD 的图标/兵牌区）需要把多个单位的 NATO 兵种图标按类别排先后时，用 `TWargameLabelModuleDescriptor.NATOTextureName` 在本表中的下标作为排序键。依据：① 类名 `TSelectionDisplayOrderWargame` 直译「选择显示顺序」；② 字段名 `NATOIconOrder`；③ 词表与 `NATOTextureName` 精确重合；④ 数组本身就是「指挥(0–3)→空中任务(4–8)→侦察/特种(9–13)→防空/反舰(14–21)→攻击直升机/装甲/反坦克/喷火(22–28)→步兵(29–34)→炮兵(35–37)→运输(38–40)→两栖/海军(41–49)→补给(50–54)」的优先级式排列；⑤ EXE RTTI 里有 `TUIWargame2InGameHUDMultiSelectionPanel` / `TUIWargame2InGameHUDMultiSelectionLabel` / `TUIWargame2InGameHUDSelectionPanel` 等同族 UI 类。
- **但**：EXE 中除注册代码外没有找到读 `NATOIconOrder` 的指令，也没有游戏内实测；「多选 HUD 图标排序」只是候选，不能当既定结论（见 §5、§10）。

### 2.2 与 `NATOTextureName` 的匹配：47 在用 + 8 未用 + 1 表外旧名

- 全库 2,195 个 `TWargameLabelModuleDescriptor` 中 2,194 个填了 `NATOTextureName`，共 **48 种**名字。
- 本表 55 个名字中，**47 个**被 2,191 个标签使用（占 `NATOTextureName` 填值的 99.86%）；**8 个 0 使用**。
- 反过来，`NATOTextureName` 里还有 **1 个不在本表** 的旧名：`CorvetAA`（3 个标签 #89542/#89573/#89701；它们贴图是 `Corvette_AA.png`，#99974/#99973）。本表用的却是 `Corvette_AA`（下标 46，0 使用）。可见「名字」与「文件名」并不一一对得上（详见 TWargameLabel 深档 §3.3）。

**8 个未使用名字**（下标、候选贴图；除 `Corvette_AA` 复用已有被引用贴图外，其余 7 个的候选是 `top=True`、入边 0 的新增 TUIResourceTexture）：

| 下标 | 未用名 | 候选贴图 id（NATO / RTS） | 实际文件名（NATO / RTS） |
|---:|---|---|---|
| 14 | `NATO_AA_SAM_Helico` | #115105 / #115111 | `NATO_AA_SAM_Helico.png` / `NATO_AA_SAM_Helico.png` |
| 29 | `NATO_Ing_Support_Squad` | #115108 / #115114 | `NATO_Ing_Support_Squad.png` / 同名 |
| 30 | `NATO_Support_Squad` | #115106 / #115112 | `NATO_Support_Squad.png` / 同名 |
| 31 | `NATO_Assault_Squad` | #115107 / #115113 | `NATO_Assault_Squad.png` / 同名 |
| 32 | `NATO_Elite_Infantry` | #115110 / #115116 | **`NATO_Elite_Infantry_Squad.png`** / 同名 |
| 34 | `NATO_Regular_Infantry` | #115109 / #115115 | **`NATO_Regular_Infantry_Squad.png`** / 同名 |
| 41 | `Amphibious_Vehicle_RAD` | — / #115117 | （无 NATO 图）/ `Amphibious_Vehicle_RAD.png` |
| 46 | `Corvette_AA` | #99974 / #99973（已有，非新对象） | `Corvette_AA.png` / 同名 |

- 新对象 #115105–#115117 共 13 个 `TUIResourceTexture`（`NATO_AA_SAM_Helico`、`NATO_Support_Squad`、`NATO_Assault_Squad`、`NATO_Ing_Support_Squad` 各一对；`NATO_Regular_Infantry`、`NATO_Elite_Infantry` 各一对；`Amphibious_Vehicle_RAD` 只有 RTS 一个）。它们恰好覆盖 8 个未用名字中的 7 个（余下 `Corvette_AA` 复用已有贴图）。看起来是**同批加入、尚未接到 label 的预留图**；是否为未启用内容未证。
- 注意名字并非文件名：`NATO_Elite_Infantry` 对应 `…_Squad.png`；`Corvette_AA` 与旧标签名 `CorvetAA` 不同；`GunboaAA`（在用，1 标签）对应 `Gunboat_AA.png`。不要按名字拼路径。
- 13 个新贴图均 `top=True`、OREF 入边 0。全库 5,063 个 `TUIResourceTexture` 中 266 个零入边，所以「零入边」本身不稀奇；可疑之处是它们的文件名/编号与本表未用名字的精确对应。

### 2.3 与标签、贴图的关系（谁能影响谁）

- **全局排序**：`#115154.NATOIconOrder`（本类，1 个对象，全局共用）。
- **每条公司标签**：`TWargameLabelModuleDescriptor.NATOTextureName`（`TableString`，每个公司 1 个）——本表就是拿这个字符串去匹配的（推断）。
- **贴图**：同一标签的 `NATOTexture` / `RTSTexture` 是 ObjectReference → `TUIResourceTexture`（NATO/ 或 RTS/ 目录 .png）；本类不直接引用任何贴图。
- 改这一条链的任一层是不同的事：改 `NATOTextureName` 是「这个公司的图标类别归到哪类」（同时应有匹配的贴图对）；改本表只是「类别的全局先后」；改 `TUIResourceTexture.FileName` 只是换图。

## 3. 全量 55 项（顺序即数据）

以下 `label_count` = 全库 `TWargameLabelModuleDescriptor.NATOTextureName` 等于该名字的对象数（合计 2,191）。

| idx | NATOIconOrder 值 | STRG idx | 使用数 |
|---:|---|---:|---:|
| 0 | `NATO_Command_Helico` | 23848 | 16 |
| 1 | `NATO_Command_Vehicle` | 20409 | 33 |
| 2 | `NATO_Command_Armored` | 20438 | 79 |
| 3 | `NATO_Command_Squad` | 20293 | 23 |
| 4 | `NATO_Air_Sup` | 24449 | 81 |
| 5 | `NATO_Multi` | 24421 | 74 |
| 6 | `NATO_SEAD` | 24431 | 19 |
| 7 | `NATO_CAS` | 24416 | 87 |
| 8 | `NATO_Antiship` | 24436 | 14 |
| 9 | `NATO_Recon_Helico` | 23768 | 43 |
| 10 | `NATO_Recon_Vehicle` | 20413 | 41 |
| 11 | `NATO_Recon_Armored` | 20325 | 107 |
| 12 | `NATO_Special_force` | 20402 | 56 |
| 13 | `NATO_Recon_Infantry` | 20295 | 32 |
| 14 | `NATO_AA_SAM_Helico` | 29797 | **0** |
| 15 | `NATO_Antiship_Helico` | 23825 | 8 |
| 16 | `NATO_SSM_Vehic` | 20500 | 6 |
| 17 | `NATO_AA_SAM_Vehicle_RAD` | 20244 | 50 |
| 18 | `NATO_AA_Flak_Vehicle_RAD` | 20249 | 33 |
| 19 | `NATO_AA_SAM_Vehicle` | 20300 | 44 |
| 20 | `NATO_AA_Flak_Vehicle` | 20607 | 37 |
| 21 | `NATO_AA_SAM_Infantry` | 20404 | 49 |
| 22 | `NATO_Attack_Helico` | 23761 | 95 |
| 23 | `NATO_Armored` | 20329 | 271 |
| 24 | `NATO_AT_Vehicle` | 20405 | 56 |
| 25 | `NATO_AT_Armored` | 20257 | 79 |
| 26 | `NATO_AT_Infantry` | 20401 | 58 |
| 27 | `NATO_Flame_Vehicle` | 21193 | 9 |
| 28 | `NATO_Flame_Infantry` | 20403 | 17 |
| 29 | `NATO_Ing_Support_Squad` | 29798 | **0** |
| 30 | `NATO_Support_Squad` | 29799 | **0** |
| 31 | `NATO_Assault_Squad` | 29800 | **0** |
| 32 | `NATO_Elite_Infantry` | 29801 | **0** |
| 33 | `NATO_Infantry` | 20296 | 137 |
| 34 | `NATO_Regular_Infantry` | 29802 | **0** |
| 35 | `NATO_Howitzer_Vehicle` | 20226 | 76 |
| 36 | `NATO_MLRS_Vehicle` | 20507 | 43 |
| 37 | `NATO_Mortar_Vehicle` | 20271 | 46 |
| 38 | `NATO_Transport_Helico` | 23782 | 71 |
| 39 | `NATO_Transport_IFV` | 20340 | 86 |
| 40 | `NATO_Transport_APC` | 20333 | 85 |
| 41 | `Amphibious_Vehicle_RAD` | 29803 | **0** |
| 42 | `Amphibious_Vehicle_RAD_armed` | 23663 | 3 |
| 43 | `Destroy` | 23688 | 5 |
| 44 | `Frigate` | 23684 | 6 |
| 45 | `Corvette` | 23715 | 6 |
| 46 | `Corvette_AA` | 29804 | **0** |
| 47 | `Gunboat` | 23673 | 7 |
| 48 | `GunboaAA` | 23752 | 1 |
| 49 | `Barge` | 23700 | 2 |
| 50 | `NATO_Camion` | 20475 | 31 |
| 51 | `NATO_Supply_Helico` | 23778 | 26 |
| 52 | `NATO_Supply_Vehicle` | 20397 | 33 |
| 53 | `NATO_Supply_Armored` | 21059 | 8 |
| 54 | `NATO_Supply_FOB` | 23704 | 2 |

人工分组（只为便于阅读，不是官方语义）：0–3 指挥（151 标签）；4–8 空中任务（275）；9–13 侦察/特种（279）；14–21 防空/反舰（227，含 14 号未用）；22–28 攻击直升机/装甲/反坦克/喷火（585）；29–34 步兵（137，只有 #33 `NATO_Infantry` 有使用）；35–37 炮兵（165）；38–40 运输（242）；41–49 两栖/海军（30）；50–54 补给（100）。合计 2,191。

## 4. 实例、引用、共享、可达性

### 4.1 唯一实例与字节事实

- 全库 **1** 个实例 `#115154`（`top=True`）。它只有一个 prop：`NATOIconOrder`（prop_id 1751，`List`，55 项，每项 `TableString`）。
- 解压数据偏移 **0x1095C19 = 17,390,617**，对象记录 **460 B**（0x1CC）；第一项 type 在 17,390,633、第一项 STRG 下标在 17,390,637，第 k 项的下标在 `17,390,637 + 8k`（k=0..54），最后一项下标在 17,391,069，末 4 B `AB AB AB AB` 在 17,391,073，下一对象 `#115155` 起于 0x1095DE5（17,391,077，差 460）。全 55 个 STRG 下标见 §3。
- TOPO 0 基第 **24,642**（1 基 24,643 / 30,258）。无 `ClassNameForDebug`、无 `_ShortDatabaseName`、无别的 prop。
- 没有 EXPR 导出（15,874 条导出里无 115154）；15,874 条中 top 对象只占一部分，所以「top 但无导出名」正常，不要凭此说它是孤儿。

### 4.2 引用关系

- **出边 0**：55 项都是 `TableString`（0x07，STRG 下标），不是 ObjectReference。
- **入边 0**：全库 385,812 个 OREF 槽（含 List/MapList/Map 的 key 与 value 递归）没有任何字段以 `#115154` 为目标。
- **正向闭包 1（只有自身）、反向闭包 1（只有自身）**；无 import/IMPR 使用，无 EXPR 导出。
- **T-34**：`Unit_T34_85M #19914` 前向闭包 295 对象（本轮复算）不含 `#115154`。T-34 的链是 `Unit #19914 → CompanyUnit selector #28610 → TCompanyUnitModuleDescriptor #41577 → Company_T34_85M #53657 → Label selector #70656 → TWargameLabelModuleDescriptor #87907`。词表级：`#87907.NATOTextureName='NATO_Armored'` = 本表下标 23；`NATOTexture=#94391`（`NATO/NATO_Armored.png`）、`RTSTexture=#94390`（`RTS/NATO_Armored.png`）。
- **谁引用它**：NDF 层面没有；只能由引擎的 TSingleton/按类加载机制取用（推断）。没有可改指的指针。

### 4.3 共享与隔离

- 只有 1 个对象、全局共用，**没有 per-unit / per-player 隔离**。改它就是全局改。
- **clone 无效**：0 条入边、没有 EXPR 名、没有 `_ShortDatabaseName`；克隆出来不会接到任何引用或导出名，引擎仍读原 `#115154`。要做隔离实验只能另造并替换整个加载/取用路径——数据层没有这条路径。
- 本类不拥有任何贴图对象；它只在词表上「借」`TWargameLabelModuleDescriptor.NATOTextureName` 的字符串。`TUIResourceTexture` 的共享（47/48 个被 2,195 个标签引用）不属于本类。

## 5. EXE 静态佐证（只读）

地址均为 `data/orig/WarGame3.exe.orig` 的 VA（ImageBase 0x400000）。

| 项 | 证据 |
|---|---|
| 字符串 | `TSelectionDisplayOrderWargame` 出现 3 次：plain 名 0x1595b30→VA 0x1996730，RTTI 名 0x1a9d344 / 0x1a9d38a。`NATOIconOrder` 只 1 次：0x1595b50→VA 0x1996750 |
| xref | plain 类名的 dword xref 仅 0x9b6fd3（`push 0x1996730`）；字段名仅 0x9b81cb（`push 0x1996750`）——都在注册代码内，没有运行时读 |
| RTTI | TD 0x1e9df38；COL 0x1b8e008；vtable 0x1996700；基类 9 项：`TSelectionDisplayOrderWargame → TBaseClass@RTTI → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor → TSingleton<TSelectionDisplayOrderWargame>（TD 0x1e9df70）→ TSingletonBase@Meta` |
| 类注册 | 0x9b6f70：用类名 0x1996730 建 0xac B 类描述符（写 [0x202e620]）；实例工厂 0x9b7810：用 `push 0x30` 分配 0x30 B 对象并写 vtable 0x1996700；vtable 首项 0x9b6c70（析构/清理路径）对 this+0x1c 调用 0x688230 清理 vector → 字段位于 +0x1c |
| 字段注册 | 0x9b81c0：`mov ecx,[0x202e620]` → `push 0x1c; push 0; push 0x1996750 ('NATOIconOrder'); call 0x9b4f60` → 返回对象 vtable 0x1996844，RTTI = `TPropertyFastAndDumbReadWriteField<evector<TEugString>>` → `call 0x5658a0` 注册。字段偏移 +0x1c 与 NDF 的 List 一致 |
| 运行时读者 | **没找到**。除 0x9b81cb 的注册 push 外，没有 `NATOIconOrder` 字符串 xref；没有找到读该单例 +0x1c 的明确代码。RTTI 里的候选消费者：`TUIWargame2InGameHUDMultiSelectionLabel`（re_rtti L12910）、`TUIWargame2InGameHUDMultiSelectionPanel`（L12911）、`TUIWargame2InGameHUDSelectionPanel`（L12960）、`TSelectionHandlerInGame_Wargame`（L6226）——未证读本表 |
| 未做 | 未启动游戏、未做断点/内存观测；未定位 TSingleton 的运行时实例定位函数 |

re_rtti L6225 的 `.?AV?$TSingleton@VTSelectionDisplayOrderWargame@Eugen@@$0A@@Meta@Eugen@@` 与上表的 9 项基类数组一起说明：这是一个由引擎单例机制承载的类，不是普通挂模块的数据对象。

## 6. 怎么用 / 怎么改

### 6.1 入口

- 不在 `/unit` 的对象链里：`T-34 #19914` 的 295 对象闭包不含它；也没有 `Modules` 槽或 `ControllerName`。只能按 class_id **317**（类名）或当前 id **#115154** 打开；打开后就是这一张 55 项列表。
- 若用 `/unit` 面包屑，没有它的一层；要新做一个只读「全局设置」入口才能显示它（不是本档范围）。

### 6.2 只换顺序（等长，可原地改）

1. 备份 `everything.ndfbin` 副本。
2. 第 k 项的 8 字节记录：`07 00 00 00 <idx u32>`；type@`17,390,633 + 8k`，STRG 下标@`17,390,637 + 8k`（k=0..54）。例：下标 2 的 `NATO_Command_Armored` 在 17,390,649 起；下标 54 的 `NATO_Supply_FOB` 在 17,391,065 起。
3. 交换两个 8 字节项（或写回同一集合里的其它 STRG 下标）。重打包后取回文件，重新用 `core/ndf.py` 读 `#115154` 核对 55 项；`core/ndf_edit.py` 的 `set_scalar` 不支持 List，不要用它。
4. 这是**全局改**：所有单位、所有玩家、所有对局。不可按单位隔离。

### 6.3 增加 / 删除条目（改长度，需重建）

- 记录现在是 460 B；增删 1 项会变 8 B，后面所有对象偏移与后续段偏移都要重排，要用能重建 OBJE 的 List 编辑器（不是 `ndf_edit.py`）。TOPO 是对象 id 表：只改列表长度时它不变，删对象才要改 TOPO。如果确实要增加新类别，先确认同类工具能保持 STRG/索引与对象表一致。
- 删除整个 `#115154` 或删字段是更激进的实验（T-SDO-05），先只在副本上做。

### 6.4 改「哪个公司用哪类图标」而不是改排序

- 在 `TWargameLabelModuleDescriptor`（公司 `Modules['Label']` 的 Default）里改 `NATOTextureName` 为表内精确字符串，并把 `NATOTexture` / `RTSTexture` 指向对应那一对 `TUIResourceTexture`（如新名字用 #115105–#115117）。
- 公司标签往往私有（T-34 的 #87907 私有），但也存在共享（10 个 ×2 公司 + FOB #94085 ×23 公司，见 TWargameLabel 深档 §5）；改前查清。
- `NATOTextureName` 不是路径、也不一定等于文件名：`Elite/Regular` 的 png 带 `_Squad`；`CorvetAA` 的贴图是 `Corvette_AA.png`；`GunboaAA` 的贴图是 `Gunboat_AA.png`。只用本表里存在的字符串才可能在本表里有位置（表外名的行为未测）。

### 6.5 一个最小手工实验（对应 T-SDO-01）

交换下标 2 与 54 → 进一局 → 混选指挥装甲车 + 普通装甲 + 补给 FOB + 步兵 → 看多选面板的图标顺序是否变成 FOB 提前、Command_Armored 落到末尾。若不变，转 T-SDO-06 换界面/风格再找。

## 7. 坑

1. **不是单位模块**：0 ObjectReference 入/出边，T-34 闭包 0 交集。没有可改指的指针；clone 无意义（无入边、无 EXPR 导出名），要改只能改原单例。
2. **`Order` 是显示顺序，不是命令**：schema_reference 的「北约图标命令（直译）」和 zh_labels 的「选择显示战争游戏」都是把 `order` 误作「命令」；值是 55 个兵种图标类别名，不是作战命令。
3. **三样东西别混**：`NATOIconOrder`（全局 55 名排序）/ `TWargameLabelModuleDescriptor.NATOTextureName`（每公司一个类别字符串）/ `NATOTexture`、`RTSTexture`（ObjectReference → `TUIResourceTexture`）。本类只有第一样；改贴图/改 label 名都不会自动改变本表排序。
4. **`TableString` 不是 OREF，也不是 import**：列表元素 0x07 → STRG 下标。本类没有 `0x09+0xAAAAAAAA` 字段（DEEP_ERRATA E-001/E-004 的 IMPR 误读不适用），也没有 TRAN 值；别把 55 个下标当对象 id/贴图 id。
5. **顺序即数据**：55 项互不重复，别按字母排序/去重。0 号是不是「最先/最高优先级」未实测，先假设从小到大（T-SDO-01）。
6. **只有 47/55 在用**（2,191 个标签）；8 个 0 使用；另有 `CorvetAA`×3 表外旧名。既不能假定每个表项都有人用，也不能假定所有 label 名都在表内。表外名的回落未知。
7. **8 个未用名字疑似预留**：对应 #115105–#115117 的 13 个零入边新 `TUIResourceTexture`；`NATO_Elite_Infantry` / `NATO_Regular_Infantry` 对应带 `_Squad` 的文件名；`Amphibious_Vehicle_RAD` 只有 RTS 图；`Corvette_AA` 复用已有 #99974/#99973。名字 ≠ 文件路径。
8. **没有 `_ShortDatabaseName` / `ClassNameForDebug` / EXPR 名**；只能按类/ id 定位。对象 id 跨版本变：104561→109633→109834→109836→115154（11 个历史层），class_id 317 稳定；别硬编码 #115154。
9. **全局改**：1 个对象、0 入边，影响所有单位/玩家/对局；备份后只在副本改。
10. **List 不是标量**：`core/ndf_edit.py` 只支持标量；偏移是当前文件 SHA 的解压后偏移，照抄别的 SHA 会写坏。增删项还要重建 OBJE 并重排后续偏移（TOPO 只在删对象时变）。
11. **schema_reference 的 auto meaning 是直译，不是语义**；旧浅层 docs（00-overview / 03-visual / 05-identity-logic）都没写本类。别把「找到 1 个实例」当已懂用途。
12. **同名/近名别混**：`TSelectionModuleDescriptor`（单位可选/高亮，#34432，#34407 等 4,454 槽共享）、`TCurrentSelectionFeedbackManager`（TWorldInterface.SelectionFeedbackManager→#115034）、`TCurrentProductionFeedbackManager` #115035、`TSelectionHandlerInGame` / `TUIWargame2InGameHUDMultiSelectionPanel`（EXE 运行时类，非 NDF 对象）。TWorldInterface #115030 的 17 字段里没有它。
13. **别把 8 个未用名字当成「新兵种已上线」**：`NATOTextureName` 挂在公司 `TWargameLabelModuleDescriptor` 上（不是单位字段），2,195 个 label 只有 48 种值、8 个新名字没有任何 label 指向；要用得先改 label，且要处理共享 label / selector。
14. **「零入边」本身不稀奇**：5,063 个 `TUIResourceTexture` 有 266 个零入边；#115105–#115117 可疑是因为文件名/编号与 8 个未用名字精确对应。
15. **旧缩写名**：TWargameLabel 深档列过 12 个旧名（`Amphibious_Vehicle_RAD_armed`、`CorvetAA`、`Destroy`、`GunboaAA` 等）与文件名不一致。本表用 `GunboaAA`（1 标签）与 `Amphibious_Vehicle_RAD_armed`（3 标签），而 `CorvetAA` 是表外旧名。不要顺手「纠正」这些字符串。

## 8. 历史层：11 个 NDF 层逐项相同

`data/orig/_ndfL_*.orig`（edat v2）里的 `pc/ndf/patchable/gfx/everything.ndfbin` 共 11 层，均解析成功：

| 层文件（后段） | 对象数 | 本类 class_id | 实例数 | 对象 id | 列表 |
|---|---:|---:|---:|---:|---|
| 48574 / 49125 / 49964 | 115,093 | 317 | 1 | 104561 | 55 项，相同 |
| 58710 | 120,313 | 317 | 1 | 109633 | 相同 |
| 59095 | 120,514 | 317 | 1 | 109834 | 相同 |
| 59638 / 68335 / 72352 / 116084 | 120,516 | 317 | 1 | 109836 | 相同 |
| 130278 / 131544 | 126,019 | 317 | 1 | 115154 | 相同 |

- 列表值（换行连接）SHA-256 = `1c2e6a6c33de5afa461241a1d06cd3f5c90defd4ee956ca9baa3679c52ce5d93`，11 层完全一致；长度 55、名字与顺序逐项相同。
- 对象 **id 跨层变化**（104561→109633→109834→109836→115154），所以按 id 写死的脚本/文档跨版本会失效；按 class_id / 类名查最稳。
- 本轮只查了这 11 个层（48574→131544）；更早的版本没有查（`_ndfL_` 最早只到 48574）。列表至少在 48574 就已是 55 项。

## 9. 实验规格（全部 `not_run`，待 lead 统一测试通道）

| id | 做法 | 判读 |
|---|---|---|
| **T-SDO-01** 换位探针 | 副本里只交换 `#115154.NATOIconOrder` 下标 2 `NATO_Command_Armored`（20438）与下标 54 `NATO_Supply_FOB`（23704）的 8 字节项；进局混选指挥装甲/普通装甲/补给 FOB/步兵，看多选面板图标顺序 | 只有两者相对顺序变、FOB 提前 → 表=选择显示排序键且 0 号先；完全不变 → 换 T-SDO-06 找界面/认为无消费者 |
| **T-SDO-02** 表外名/重复 | 副本把下标 33 `NATO_Infantry` 改成下标 0 的 `NATO_Command_Helico`（重名、长度仍 55）；混选步兵+指挥/装甲 | 步兵仍显示在某一端 → 有默认回落；消失 → 未列名不显示；无变化 → 非本表或未生效 |
| **T-SDO-03** 启用未用名 | 选私有 Label（如 T-34 #87907），只改 3 字段：`NATOTextureName='NATO_AA_SAM_Helico'`、`NATOTexture=#115105`、`RTSTexture=#115111`；混选 T-34 与防空直升机，看图标/位置 | 图标换新且排到下标 14 附近 → 预留名字可用、按精确字符串匹配；仅换图不换序 → 排序用贴图/其它键 |
| **T-SDO-04** `CorvetAA` 回落 | 现有 3 个标签 `NATOTextureName='CorvetAA'` 不在表：混选其单位看默认位；副本再把一个私有标签的 `NATOTextureName` 改成表内 `Corvette_AA`（贴图不动）重看 | A 有明显默认位、B 改字后移到 46 → 排序键是精确 `NATOTextureName`；B 无变化 → 排序键不是它或表未读 |
| **T-SDO-05** 空表/缺字段 | 副本 (a) 空 List；(b) 删 #115154 或字段；(c) 1 项；进局混选，看日志/崩溃 | 可进入并出现某默认顺序 → 可缺省/有回退；崩溃 → 强依赖；空表顺序可反推默认逻辑 |
| **T-SDO-06** 界面/图标风格 | 在换位/逆序副本里查：多选 HUD 面板、单选信息面板 NATO 图标、底部单位栏、军械库/牌组、部署界面；切换 NATO vs RTS 图标风格重复 | 只某界面变 → 锁定消费者；NATO/RTS 都变 → 同管两套；只一侧 → 另一侧另有排序键 |

完整 `what` 与详细判读见 JSON `tests`（T-SDO-01 … T-SDO-06，全部 `not_run`）。改后重新打包并确认能正常读回 55 项，再进游戏。

## 10. 未知项（open questions）

1. **消费者**：运行时谁读 `NATOIconOrder`？多选面板、单选 HUD、军械库/牌组？EXE 没找到字段读取指令；TUI 类只是 RTTI 候选。
2. **方向**：下标 0 是最先/最高优先级吗？升序还是降序？只能从分组顺序猜。
3. **表外名/重复**：现有 `CorvetAA`×3 或新写 `TEST` 怎么排/是否显示；重复项如何处理。
4. **8 个未用名字的来历**：是未启用的新兵种分类还是别处用？为何有对应新 TUIResourceTexture（#115105–#115117，零入边）却无 label 使用；为什么 `Elite/Regular` 的 png 带 `_Squad`。
5. **是否同管 RTS 图标**：值词表 NATOTextureName 同时用于 NATO/RTS 两套贴图；本表字段名只说 NATO。
6. **定位机制**：无 EXPR、0 入边、无导出名的 TSingleton 怎么被运行时取到（按类/首实例）？克隆/替换有效吗？
7. **缺失健壮性**：空表/删字段/删对象会怎样；加载时是否校验字符串存在。
8. **历史**：48574 以前是否也如此；曾否改过（这 11 层相同）；为何 8 个名字没有 label 接入。
9. **更细的排序**：同类型内二级排序、稳定排序、排序到底用 `NATOTextureName` 还是贴图对象。
10. **多上下文**：Command_* / 步兵子类是否各自对应不同的 UI 逻辑或不同「选择显示」上下文；未证。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段规格）、§3（子 Agent 只读规则）
- `data/reports/schema_reference.json` L26319–26336（本类：objects 1 / prop NATOIconOrder / List / List[55] / meaning 为 auto 直译）；`data/reports/schema_classes.json`；`data/schema/unit_schema/class_schema_all.json`（types:`List`）
- `docs/UNIT_SCHEMA.md` L604（本类 1 实例 1 属性行）
- `docs/modules/deep/TWargameLabelModuleDescriptor.md` §3.3 + 附录 B（NATOTextureName 48 种、各名计数、12 个旧缩写、贴图对）；`data/modules/deep/TWargameLabelModuleDescriptor.json`
- `docs/modules/deep/TSelectionModuleDescriptor.md` L186（`TSelectionDisplayOrderWargame #115154` 只有 NATOIconOrder，全局图标排序，不是每单位开关）
- `docs/modules/deep/TCurrentSelectionFeedbackManager.md` L260；`TCurrentProductionFeedbackManager.md` L288（同名/近名对比）
- `docs/modules/DEEP_ERRATA.md` E-001/E-004（IMPR 不是 TRAN；本类没有这种字段）
- `docs/NDF_DATA_GRAMMAR.md` L43–55、L75（0x07 TableString → STRG 下标；0x11 List；0xBB ObjectReference）
- `archive/shelved/reverse_engineering/re_rtti.txt` L6224–6226、L12910–12911、L12960（RTTI 名/候选 UI 类）
- `archive/shelved/projects/editor/zh_labels.json` L1032、L1727（NATOIconOrder 未译；旧中文名『选择显示战争游戏』）
- `archive/shelved/bigmek_data/schema/component_audit.json` L7234–7255、L49362–49393（count 1 / sample_ids [115154] / prop_count 1 / missing_props ['NATOIconOrder']）
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65…`；本轮只读重算）
- `data/orig/_ndfL_48574.orig` … `_ndfL_131544.orig`（11 个 edat 历史层，用 `core/edat.py` + `core/ndf.py` 只读；列表跨层相同）
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785…`；只读 pefile/capstone：RTTI/注册/xref）
- `docs/modules/00-overview.md`、`03-visual.md`、`05-identity-logic.md`（查过；无本类）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（12 篇查过；NATOIconOrder / SelectionDisplay / NATOTextureName / NATO icon 0 命中）
- `archive/research/rd_mod-src/development/docs/*.md`（查过；NATOTexture / WargameLabel / icon order / selection order / SelectionDisplay 0 命中）
- Web 2026-12-22：web_search `TSelectionDisplayOrderWargame`、`NATOIconOrder`、`TSelectionDisplayOrderWargame NATOIconOrder`、`Wargame Red Dragon NATOIconOrder selection display order modding`、`github NATOIconOrder` 等 —— 无本类/字段级命中（只返回同名的泛义页，未采信）
