# TEnumAlertMessageType — HUD 警报消息类型枚举（`AlertMessage_Enum` · 17 项）

> **状态**：`needs_test` · **置信度**：`确定`（结构/计数/值/顺序/UI 对应/本地化文案/EXE 静态为确定；运行期消费者与改值效果未测）
> **档案**：[TEnumAlertMessageType.json](../../../data/modules/deep/TEnumAlertMessageType.json) · 2026-12-22 · `deep-enumalert`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 STRG / 16,219 TRAN）只读全量复核；`data/reports/schema_reference.json`；全 VFS 12,093 个 `.ndfbin` 只读扫描；UI 层 `pc\ndf\patchable\ui\components.ndfbin`（经 `core/game_data.py`）；`data/orig/WarGame3.exe.orig` 只读字符串/xref；`archive/shelved/reverse_engineering/re_rtti.txt`、`re_xrefs.pkl`。**未启动游戏、未改 NDF；`tests` 全部 `not_run`；只写了本档 JSON + MD 两个文件。**

## 0. 一句话

**`TEnumAlertMessageType` 是 17 个 HUD 警报消息类型的有序枚举词表：唯一实例 `#125790` 只有 `Values` = 17 个 `AlertMsg_*` TableString；这 17 项的数组下标与 UI 层 `components.ndfbin` 的 `TUIWargame2InGameAlertMessagesResource #2183.MessageList[0..16]` 逐位同序，后者再给出每条的本地化 hash（`.dic` 文案）、BGRA 颜色、可选 `LockDuration` 与可选 `HUDSound`。枚举本身 0 条 ObjectReference 入/出边，不是单位模块，T-34 闭包不含它；全 VFS 只有 `everything.ndfbin` 有这个类。**

| 项目 | 全库复核结果 |
|---|---:|
| 实例 | **1**：`#125790`（class_id **372**），top-level |
| 类计数排名 | **232 / 375**（231 个类更多；**144** 个类同为 1 实例） |
| 声明属性 | **1**：`Values`（prop_id **1993**） |
| 填充 | **1 / 1**（100%）；无空对象、无其它属性 |
| 物理类型 | `T_LIST`(0x11)，长度 **17**；元素 `T_TABLESTRING`(0x07) + STRG 下标 30277–30293 |
| 值分布 | 17 个互异 token；无重复、无空值 |
| top-level | **1 / 1**（True） |
| EXPR 导出 | **1**：`$/GFX/Everything/AlertMessage_Enum` |
| 入边 / 出边 | **0 / 0**（ObjectReference） |
| 对象字节 / 偏移 | **156 B** @ 解压数据 **18,609,316** |
| 全 VFS | 12,093 个 `.ndfbin` 仅 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类（1 实例）与 17 个 AlertMsg 字符串 |
| T-34-85M `#19914` 可达 | **0**（闭包 295 对象 / 107 类，不含本类） |
| UI 层对应 | `components.ndfbin`：1× `TUIWargame2InGameAlertMessagesResource #2183` + 17× `TUIWargame2AlertMessageResource #2184–#2200`；17/17 同序 |

## 1. 它是什么、唯一实例与全部字节

### 1.1 TEnumFromNDF 家族的一个「名字词表」

- CLAS index **372**；唯一 PROP **1993** 名为 `Values`（class_id 372；schema 类型 `List`）。
- 全类只有 `#125790` 一个对象：`top=True`、恰好 1 个属性，无 `_ShortDatabaseName` / `ClassNameForDebug` / `ControllerName` 等名字/控制器字段，无 0 属性空对象。
- RTTI（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6901–6907）：`TEnumFromNDF@IA@Eugen` → `TEnumResourceList` / `TEnumAlertMessageType` / `TEnumMovementType` + 各自的 `TSingleton<...>::Meta`。本类是**由 NDF 提供 Values 的 C++ 单例枚举**。
- `Values` 是 17 个 `T_TABLESTRING`（TableString，→ STRG），不是数字列表、不是 `LocalisationHash` 列表、不是 ObjectReference 列表。
- 表编辑器的类列表能看到 TEnumAlertMessageType（唯一行）；`data/editor/project.json` 对 `TEnumAlertMessageType` / `125790` / `AlertMsg` 均 0 命中；`/unit` 对象页不可达（不是单位模块）。

### 1.2 原始字节 X 光（#125790，156 B，解压偏移 18,609,316）

```text
74 01 00 00   class_id = 372 (TEnumAlertMessageType)
c9 07 00 00   prop_id  = 1993 (Values)
11 00 00 00   value type = 0x11 T_LIST
11 00 00 00   list length = 17
07 00 00 00   item[0] type = 0x07 T_TABLESTRING
45 76 00 00   item[0] value = 30277 → "AlertMsg_Rens_AllyLaunchBeacon"
07 00 00 00   item[1] type = 0x07
46 76 00 00   item[1] value = 30278 → "AlertMsg_Par_ResteMoitieBataille"
...                                 (item[2..15] 同样形式：30279..30292)
07 00 00 00   item[16] type = 0x07
55 76 00 00   item[16] value = 30293 → "AlertMsg_Unit_SupplyBoatLost"
ab ab ab ab   END_MARK
```

- 偏移关系：对象起点 **18,609,316**；列表头在 +8；item0 的类型在 **+16**、STRG 索引在 **+20**；item i 的 STRG 索引在 **18,609,336 + 8i**；END 在 **18,609,468**。
- STRG 索引 30277–30293 连续，对应 `n.strings`；全部 17 个字符串在全库只被这个对象各引 1 次（无共享）。
- 解压数据里 u32 `125790` 只出现 **2 次**：`TOPO @0x11DFFE2`、`EXPR @0x142CA56`（OBJE 的 id 是顺序隐式，不在记录里）。
- 前邻 `#125789 TPositionModuleDescriptor`，后邻 `#125791 TEugBInteger`。

### 1.3 `Values` 17 项全表（数组下标 = 枚举序号）

> 表里的 UI 对象、StringToken、颜色、LockDuration、HUDSound 都是 UI 层 `components.ndfbin` 的数据（见 §2）。颜色按 **BGRA** 读法（依据 [TAreaColor.md](TAreaColor.md) §2.3）：白 = (255,255,255,255)，蓝 = (255,0,0,255)，红 = (0,0,255,255)。

| # | 枚举 token `Values[i]` | UI 对象 | StringToken → `.dic` 短键 | US 文案（`interface_ingame.dic`） | 颜色(BGRA) | LockDuration | HUDSound | EXE push |
|---:|---|---:|---|---|---|---:|---|---|
| **0** | `AlertMsg_Rens_AllyLaunchBeacon` | #2184 | `508789534806557645` → `RE_LAU_BEC` | %1 launched a beacon | 白 | 10.0 | — | `0xa987bf` |
| **1** | `AlertMsg_Par_ResteMoitieBataille` | #2185 | `471596293431036254` → `PAR_HALF_T` | One half of battle time elapsed | 白 | 10.0 | — | `0xa98a11` |
| **2** | `AlertMsg_Par_ResteQuartBataille` | #2186 | `471596303427430750` → `PAR_QUAT_T` | One quarter of battle time remaining | 白 | 10.0 | — | `0xa98cb1` |
| **3** | `AlertMsg_Per_UniteDetruite` | #2187 | `7386284492404623` → `PER_UNITE` | ALERT! %1 destroyed! | 红 | — | — | `0xa99016` |
| **4** | `AlertMsg_Zone_SecuredByPlayer` | #2188 | `655661844886509532` → `ZONE_SECUR` | Objective %1 secured. | 蓝 | — | — | `0xc02e5c` |
| **5** | `AlertMsg_Zone_Lost` | #2189 | `10244716324558686` → `ZONE_LOST` | Objective %1 lost. | 红 | — | — | `0xc02fbc` |
| **6** | `AlertMsg_Zone_SecuredByEnemy` | #2190 | `655661844653995491` → `ZONE_ENEMY` | Objective %1 secured by an enemy. | 红 | — | — | `0xc0312e` |
| **7** | `AlertMsg_Att_FOBPrise` | #2191 | `206737134524192661` → `ATT_FOB_TK` | Enemy Forward Operating Base captured. | 蓝 | — | — | `0xc42931` |
| **8** | `AlertMsg_Per_FOBPerdue` | #2192 | `472722191422739865` → `PER_FOB_LO` | Forward Operating Base captured by the enemy! | 红 | — | `acknow_supply_captured_by_enemy` | `0xc42977` |
| **9** | `AlertMsg_Att_SupplyPrise` | #2193 | `206737148587169685` → `ATT_SUP_TK` | Enemy supply truck captured. | 蓝 | — | — | `0xc42a1f` |
| **10** | `AlertMsg_Per_SupplyPerdu` | #2194 | `472722205485716889` → `PER_SUP_LO` | Supply truck captured by the enemy! | 红 | — | `acknow_supply_captured_by_enemy` | `0xc42a65` |
| **11** | `AlertMsg_Aeri_AerialCorridorSecured` | #2195 | `202506210563479445` → `AER_COR_TK` | Aerial Corridor secured ! | 蓝 | — | — | `0xc02ec1` |
| **12** | `AlertMsg_Aeri_AerialCorridorLost` | #2196 | `202506210563478937` → `AER_COR_LO` | Aerial Corridor lost ! | 红 | — | — | `0xc03002` |
| **13** | `AlertMsg_Mari_MaritimeCorridorSecured` | #2197 | `417553092770420629` → `MAR_COR_TK` | Naval Corridor secured ! | 蓝 | — | — | `0xc02f26` |
| **14** | `AlertMsg_Mari_MaritimeCorridorLost` | #2198 | `417553092770420121` → `MAR_COR_LO` | Naval Corridor lost ! | 红 | — | — | `0xc03069` |
| **15** | `AlertMsg_Unit_SupplyBoatTaken` | #2199 | `565336268916545429` → `UNT_SUP_TK` | Enemy supplies boat captured. | 蓝 | — | — | `0xc429c6` |
| **16** | `AlertMsg_Unit_SupplyBoatLost` | #2200 | `565336268916544921` → `UNT_SUP_LO` | Supplies boat captured by the enemy! | 红 | — | `acknow_supply_captured_by_enemy` | `0xc42a0c` |

- **前缀语意**（法语式命名）：`Rens_` 侦察/信标（Renseignement），`Par_` 战斗时间（Partie），`Per_` 损失（Perte/Perdu），`Zone_` 控制区，`Att_` 缴获（Attaque/Prise），`Aeri_` 空中，`Mari_` 海上，`Unit_` 补给船。token 名不是英文直译：例如 `AlertMsg_Par_ResteMoitieBataille` 的 US 文案是 “One half of battle time elapsed”，`AlertMsg_Par_ResteQuartBataille` 是 “One quarter of battle time remaining”。
- **分组**：idx0 信标；idx1–2 战斗时间；idx3 单位被毁；idx4–6 控制区；idx7–8 FOB；idx9–10 补给车；idx11–12 空中走廊；idx13–14 海上走廊；idx15–16 补给船。
- **全值**：17/17 distinct、全 ASCII；无空、无重复。`n.strings[30277..30293]` 各只被这一个对象引用。

## 2. 关键发现：UI 层 17 条警报记录与枚举逐位同序

### 2.1 文件与根对象

- 文件：**`pc\ndf\patchable\ui\components.ndfbin`**（经 `core.game_data.GameData` 从 `131544\NDF_Win.dat` 层读出；提取后 48,651 B，SHA-256 `a03392ed0f4a515e1a2d18b653dae8d2d36e3e79f192361565259223d19dd9e0`；115 类 / 730 属性 / 2,816 对象 / 1,036 STRG / 712 TRAN / 841 top-level / 542 EXPR 导出）。**全 VFS 只有这个文件含这两个 UI 类。**
- 类：`TUIWargame2InGameAlertMessagesResource`（class_id **63**，1 个实例 **#2183**，top=True，EXPR 导出 `$/UI/Components/UIWargame2InGameAlertMessagesResource`）；`TUIWargame2AlertMessageResource`（class_id **64**，17 个实例 **#2184–#2200**，全部 top=False，无 EXPR 名）。
- `#2183` 只有两个属性：`MessageList`（prop **377**，List，17 个 OREF，按序 `[2184, 2185, …, 2200]`）与 `Alignement`（prop **378**，EugFloat2 = `(0.5, 0.1599999964237213)`，推测是归一化屏幕锚点）。
- 每个子对象字段（prop id）：`StringToken` **379**（LocalisationHash 0x1D，u64）、`LockDuration` **380**（Float32）、`Color` **381**（Color32 0x0D）、`HUDSound` **382**（TableString）。
- **17/17 同序**：`Values[i]` ↔ `MessageList[i]` ↔ `#(2184+i)`。这不是 ObjectReference（跨文件、无字段边），也不是字符串相等（token 与 `.dic` 短键是两套 id）；它是数组位置对应，最自然的解释是「按 0 基枚举序号取 MessageList」。

### 2.2 StringToken → `.dic` 文案

- 17 个 `StringToken` 去重 17 个；全 VFS 每个只在 components.ndfbin 这一行出现 1 次（无共享）。
- 用 moddingSuite 的 `Util.CreateLocalisationHash`（6-bit 打包，[Utils.cs](../../../archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Util/Utils.cs) L112 起）反解为短键（上表 `RE_LAU_BEC` 等 17 个），再在 `interface_ingame.dic` 查 US 文案。
- 17 个短键在 **12 个语言目录**（us、fr、ger、ita、jpn、kor、pol、ru、spa、tc、ukr + dev）全部命中；例：`RE_LAU_BEC` = `%1 launched a beacon`，`PER_UNITE` = `ALERT! %1 destroyed!`，`ZONE_SECUR` = `Objective %1 secured.`，`PER_FOB_LO` = `Forward Operating Base captured by the enemy!`。
- 映射链：`Values[i]`（token） → UI `MessageList[i]` → `StringToken`（u64 hash） → 6-bit 解码的短键 → `.dic` 文案。**没有任何一处存 token→短键 的直接边**；索引是桥。

### 2.3 Color / LockDuration / HUDSound 数据形态

- **Color32（BGRA）**：idx0–2 白（中性）；idx4/7/9/11/13/15 蓝（对玩家有利：确保/缴获）；idx3/5/6/8/10/12/14/16 红（对玩家不利：被毁/丢失/敌方确保）。按 `TAreaColor.md:104–109` 的 BGRA 口径；(255,0,0,255) 是蓝、(0,0,255,255) 是红。若按 RGBA 读会红蓝互换。
- **LockDuration**：仅 idx0–2 有值 `10.0`（Float32）；其余 14 项缺省。语义/单位/缺省行为未知（可能是锁定/显示时长）。
- **HUDSound**：仅 idx8（`#2192` Per_FOBPerdue）、idx10（`#2194` Per_SupplyPerdu）、idx16（`#2200` Unit_SupplyBoatLost）有值 **STRG 591 = `acknow_supply_captured_by_enemy`** → TSoundManager #18436.SoundDescriptors 的 key → THudSoundDescriptor **#18442**。

## 3. 运行期线索：EXE 的 17 个字面量 + 懒构造 getter

- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`；VA = file offset + 0x400C00）。
- **17 个 token 各在 EXE 出现 1 次，每个字符串 VA 各有 1 条 `push` xref（共 17 条）**。xref 地址见上表最后一列；文件偏移/VA/处理函数在 JSON `values_table`。
- 6 个函数/回调：

| 处理函数 | 如何被调用/注册 | 对应的 Values 下标 | 同函数的 HUD 音效闸门 0xA99180 调用 |
|---|---|---|---|
| `0xA98790` | call xref `0xAAA65E` | 0 | — |
| `0xA989A0` | call xref `0xC21352`（0xC21320 循环 `esi==0`） | 1 | — |
| `0xA98C40` | call xref `0xC21349`（同循环 `esi==1`） | 2 | — |
| `0xA98F30` | 回调指针在 `0xA97780` 写 `[edi+0x24]` | 3 | `0xA990B9`（同函数 0xA98F0D 是 damaged） |
| `0xC02CF0` | `0xC00E7C` push 作回调 | 4,5,6,11,12,13,14 | `0xC02E43`、`0xC03057`、`0xC030BE`、`0xC030DF`、`0xC03115` |
| `0xC41E10` | call xrefs `0xC42138`、`0xC49B5A` | 7,8,9,10,15,16 | —（这 6 条里有 3 条用 UI 的 HUDSound 字段） |

- 0xA99180 的 8 个 call xref：0xA98F0D、0xA990B9（均在 0xA98F30）；0xC02E43、0xC03057、0xC030BE、0xC030DF、0xC03115（均在 0xC02CF0）；0xC008D4（另一个动态入口）。这说明 **AlertMsg 文本 key 与部分 HUD `akcnow_*` 音效 key 在同一事件分支成对 push**；`acknow_supply_captured_by_enemy` 不在这 8 个字面量里。
- push 后紧跟 `0x4e6e60`（字符串实例化）→ `0x4de4e0`（取字符串 id/哈希）→ `0x5cf990`（映射查找）的模式（区域/走廊分支用 `0xc07d80` 包装，再入 `0x5cf990`）。这支持「token 被当字符串 key 用」，但**没证明**它读的是 TEnum 的 `Values` 还是硬编码字面量。
- **TEnumAlertMessageType 的懒构造 getter `0xA8F7A0`**：`push 0x34; push 类名 VA 0x19A7CB4 (0xA8F803); push 0xA91740; push [0x2036518]; call 0x54F140`，构造结果写 `[0x2036530]`。唯一直接 caller 是 `0xA920C1`（包装 0xA920C0 随后 `call 0x56D3C0`）；同模式包装还用于 0xA8F6F0/0xA8F850/0xA8F900 和 TEnumResourceList getter 0xA8F9B0（caller 0xA92181）。**证明了 C++ 单例被构造/注册；不证明 AlertMessage 的 Values 被读取。**
- RTTI 相关：`TEnumAlertMessageType@IA@Eugen` / `TSingleton<...>::Meta`（re_rtti.txt L6904–6905）；UI 相关 `TUIWargame2InGameAlertMessagesResource` / `TUIWargame2AlertMessageResource` / `TUIWargame2InGameAlertMessage` / `TUIWargame2InGameAlertMessagesList`（L12815–12819）、`IAlertMessagesReference`（L6388）。

## 4. 关系：引用 / 被引用 / 共享 / 可达性

- **outbound OREF = 0**：`Values` 是 17 个 `T_TABLESTRING` 索引，不指向对象；无其它属性。
- **inbound OREF = 0**：遍历 126,019 对象（递归 T_LIST/T_MAPLIST/T_MAP，key+value）共 385,812 个 OREF 槽位，无目标 #125790。
- **EXPR 名**：`$/GFX/Everything/AlertMessage_Enum` → oid 125790（1 条；全树 15,874 条导出中唯一含 Alert 的）。
- **T-34 不可达**：Unit_T34_85M #19914 的 OREF 闭包 295 对象 / 107 类，不含本类。
- **全 VFS 唯一**：12,093 个 `.ndfbin`（0 解析失败）只有 `everything.ndfbin` 含本类/17 个 AlertMsg 字符串；`data/orig/_ndfL_131544.orig` 的 2,664 个 `.ndfbin` 也复核一致。
- **无 `TAlertMessage*` 的 NDF 类**：375 类里只有 `TEnumAlertMessageType` 名字带 Alert；实际提示数据在 UI 层 `TUIWargame2InGameAlertMessagesResource` / `TUIWargame2AlertMessageResource`（`components.ndfbin`）。
- **同名干扰**：`everything.ndfbin` 的 `TInterfaceInGameResources #115141` 有字段名 `UIWargame2InGameAlertMessagesResource`（prop 1748），但其值是 TRANSTABLE **298** → `n.trans[298] = MouseCursorAnimationDefault`（不是本枚举/本对象的 OREF）；另 `TDeckRulesModifier #121509.Texture` 是 TRAN **314** = `UIWargame2InGameAlertMessagesResource`。名字相同但没有引用。

### 4.1 TEnumFromNDF 家族（3 个 NDF 成员）

| 类 | class_id | 对象 | prop_id | Values 长度 | EXPR 导出名 | OREF 入边 |
|---|---:|---:|---:|---:|---|---:|
| **TEnumAlertMessageType** | 372 | #125790 | 1993 | **17** | `$/GFX/Everything/AlertMessage_Enum` | 0 |
| TEnumResourceList | 368 | #123124 | 1988 | 3 | `$/GFX/Everything/ResourceList_Enum` | 0 |
| TEnumUnitTypeForPool | 373 | #125806 | 1994 | 70 | `$/GFX/Everything/Generated_TypeUnitForIAPool_Enum` | 0 |

- 三者同形：1 个 top-level 单例、唯一属性 `Values`（List<TableString>）、0 条 OREF 入/出边、RTTI 有 `TSingleton`；RTTI 另有 NDF 无实例的 `TEnumMovementType` / `TEnumTransformerType` / `TEnumStrategicRoadType`。
- 同族先例：`TEnumUnitTypeForPool` 的 70 项被 `TPoolElement.TypePriority` / `TIAStratModuleDescriptor.TypeForPoolSelection` 按 **0 基整数下标**用（见 [TEnumResourceList.md](TEnumResourceList.md) L70–80、88–89 与 [TEnumUnitTypeForPool.json](../../../data/modules/deep/TEnumUnitTypeForPool.json)）；说明 TEnumFromNDF 的常见消费就是下标而非 OREF。

## 5. 与 HUD 声音（THudSoundDescriptor）的边界

- `TSoundManager #18436.SoundDescriptors` 有 9 个 key：`akcnow_destroyed_unit`、`akcnow_damaged_unit`、`akcnow_zone_secured_by_player`、`akcnow_zone_lost`、`akcnow_zone_secured_by_enemy`、`acknow_supply_captured_by_enemy`、`fumigene`、`acknow_aerialcorridor_lost`、`acknow_maritimecorridor_lost`。**它们不在本枚举的 Values 里**，不是同一张表。
- 但两者有关联：EXE 的同一事件函数会同时 push 本枚举的 AlertMsg 文本 key 和部分 HUD 音效 key（上表 §3）。
- **重要修正**：[THudSoundDescriptor.md](THudSoundDescriptor.md)（L224/280/289）说 `acknow_supply_captured_by_enemy` 在 EXE 字符串 0 命中、可能是旧数据遗留/死键。本档发现它被 UI 层 `#2192`（Per_FOBPerdue）、`#2194`（Per_SupplyPerdu）、`#2200`（Unit_SupplyBoatLost）的 `HUDSound` 字段引用（3 条丢失警报共用），很可能是通过 NDF 数据字段触发的音效，而不是 EXE 字面量；这条旧 open question 现在应改写为「待 EAM-T5 确认实际播放」。

## 6. 怎么用 / 怎么改

1. **定位**：`python core\ndf_explore.py class-objs TEnumAlertMessageType` 或直接 `class_id=372`、对象 `#125790`；EXPR 解析得 `$/GFX/Everything/AlertMessage_Enum`。不能挂进单位 Modules，也不能从 `/unit` 打开。
2. **只读查看**：`Values` 列表在 `n.objects[125790].props[0]`（prop 1993），17 个 `TableString` 的 `n.strings` 值见 §1.3。表编辑器可看到一个 17 项列表的单元（`json:[{"$str":…},…]` 形态）。
3. **改玩家看到的文字/颜色/音效**：目标应是 `components.ndfbin` 的 `#2184–#2200`，不是本类。`StringToken` 换另一个 `.dic` 的 u64 key → 改文案；`Color` 改 Color32 的 BGRA 四字节；`LockDuration` 改 Float32；`HUDSound` 改 TableString 索引。
4. **改文案本身**：改 `interface_ingame.dic` 中对应 hash 的 UTF-16 文本（会作用于所有引用该 hash 的对象；17 个 hash 目前各只被 #2184–#2200 引用 1 次）。
5. **改枚举本身**：必须重写 `#125790` 的 OBJE 记录（156 B）：对象的 `Values` 是 0x11 List，item i 是 `0x07 + u32 STRG 索引`；item i 的索引在 **18,609,336+8i**。等长换值只 patch 这 4 字节；增删项要重建 List、更新后续 section 偏移（`core/ndf_build.rebuild` 可帮忙；`add_string` 可加新 STRG；没有 List helper）。`core/ndf_edit.NdfEditor.set_scalar` **不支持** List/TableString。
6. **顺序敏感**：`Values[i]` 与 `MessageList[i]` 按序对应；不要排序/插入/删除，除非你同步重排 UI 并做测试。
7. **新增枚举项不产生新事件**：EXE 硬编码 17 个事件分支；新值最多进数据层，不会自动获得触发条件。
8. **改完校验**：回读 class_id=372、prop_id=1993、length=17、STRG 索引 30277–30293 / 各值；若改 UI 层，回读 `#2183.MessageList` 17 个 OREF 与子字段长度。只做备份副本的实验。

## 7. 坑

- 不是单位模块：无 ControllerName/_ShortDatabaseName/槽，不能挂进 TUniteAuSolDescriptor.Modules；T-34-85M #19914 的 295 对象/107 类 OREF 闭包中本类=0；data/editor/project.json、/unit 都不到它。
- 0 入边/0 出边 ≠ 没人用：本类完全靠 EXPR 名与 0 基下标被消费（同族 TEnumUnitTypeForPool 已有整数下标先例）；但它也没有任何 OREF 可供隔离，改它就是改全局单例。
- 不要把本类与 TEnumResourceList（#123124，3 项资源）、TEnumUnitTypeForPool（#125806，70 项 Pool 类型）或 TEnumMovementType（仅 RTTI）混为一谈；也不存在任何 TAlertMessage* 的 NDF 类——最接近的是 UI 层 TUIWargame2AlertMessageResource / TUIWargame2InGameAlertMessagesResource。
- AlertMsg_* token 不是显示文案，也不是 LocalisationHash：它们是 TableString（→STRG）。文案键是 UI #2184–#2200 的 StringToken（LocalisationHash），经 6-bit 打包反解为 .dic 短键（RE_LAU_BEC…）后查 interface_ingame.dic。不要把 n.trans 下标（如 13384='AlertMessage_Enum'）写进 Values 的 STRG 索引。
- Values 的顺序与 UI MessageList 的顺序 17/17 相同——这不是排序巧合而是唯一的连接（无 OREF/无字符串相等）。不要排序、插入、删除或重排；若按序号映射，文案/颜色/音效会整体错位。
- 『无 OREF』意味着改 #125790 不会有引用失败报错，但 UI/脚本是否读到它未知；要改显示，最直接证据是改 components.ndfbin #2184–#2200 的 StringToken/Color/LockDuration/HUDSound，不是改 Values。
- 跨文件对象 id 不可混：components.ndfbin 的 #2183–#2200 属于另一个 NDF 对象表；everything.ndfbin 的 #125790 才是本类；两者不在同一 id 空间。
- 不要漏掉 T_LIST/T_MAPLIST/T_MAP 内的引用（本档扫描 385,812 个 OREF 槽位得到 0 入边）；同时 TableString 索引不算 OREF——因此单纯 ObjectReference 图看不到它与 UI/本地化的关系。
- Color32 的字节序是 BGRA（沿用 TAreaColor.md:104–109 的证据，未做显色实测）：(255,0,0,255) 是蓝、(0,0,255,255) 是红；按 RGBA 读会红蓝颠倒。LockDuration 只在前 3 项出现（缺失≠0，缺省语义未知）；HUDSound 只在 3 个丢失记录出现。
- `TInterfaceInGameResources #115141`（everything.ndfbin）有一字段名 UIWargame2InGameAlertMessagesResource（prop 1748），但其值是 TRANSTABLE 298 → n.trans[298]='MouseCursorAnimationDefault'（同一 everything 的 TRAN），既不是 #125790 的 OREF，也不是本枚举的值；不要因名字相同就把它当引用。（另 TDeckRulesModifier.Texture 在 121509 用 TRAN 314='UIWargame2InGameAlertMessagesResource'，同样是同名干扰。）
- THudSoundDescriptor 旧档说 'acknow_supply_captured_by_enemy' 在 EXE 0 命中、疑为旧数据；本档发现它被 UI #2192/#2194/#2200 的 HUDSound 字段引用（3 条丢失警报共用），极可能是数据驱动音效路径。不要把它当死键，也不要以为 9 个 HUD 音效 key 与 17 个 AlertMsg 一一对应。
- EXE 的 17 个字面量 push 说明引擎代码里也写死了这 17 个 token，所以改枚举 token 不保证打断/改变 EXE 的调用；反过来也不能因 0 OREF/0 入边就断言枚举没被脚本/UI 使用（已有 TEnum getter 0xA8F7A0 与包装 0xA920C1）。
- 同一 TEnumFromNDF 家族也有 RTTI-only 的成员（TEnumMovementType 等）；RTTI 存在不等于 NDF 有类/实例。
- NdfEditor 只能改标量；要改 List 长度或新增 TableString 需要手写/重建 OBJE 记录并调整后续偏移（ndf_build 可 add_string/clone_object/rebuild，但无 list 变长 helper）。只改备份副本，切勿直接改 data/ndf/everything.ndfbin。

## 8. 证据（复算）

- 数据指纹：data/ndf/everything.ndfbin 1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top-level / 15,874 条唯一 EXPR 导出 / 385,812 个 ObjectReference 槽位（含 List/MapList/Map 递归）。本轮只读重算。
- Schema：schema_reference.json:29914–29931 的 TEnumAlertMessageType = objects 1；唯一 prop Values / List / used 1 / total 1 / fill 1.0 / samples ['List[17]'] / meaning 取值列表。data/reports/schema_classes.json:94；ndf_dictionary.json 中 o=1、p=[[Values,List,100,...,'取值列表',['List[17]'],'auto-exact','List[17]']]；docs/UNIT_SCHEMA.md:622。
- 类与实例：class_id=372（n.classes.index('TEnumAlertMessageType')），唯一声明属性 prop_id=1993 Values；唯一实例 #125790，top=True，无 ClassNameForDebug/名字字段，无第二个实例；实例数排名 232/375（231 类更多，144 类同为 1）。
- 物理布局：#125790 的对象记录在解压数据偏移 18,609,316，156 B：class_id 4 B + prop_id 4 B + T_LIST(0x11) 4 B + count 17 (0x11) 4 B + 17×(0x07 TableString 4 B + STRG 索引 4 B) + END_MARK 4 B；item0 的 STRG 索引字段在偏移 18,609,336，item i 在 18,609,336+8i；STRG 索引 30277–30293 连续。解压数据里 u32 125790 只出现 2 次：TOPO @0x11DFFE2、EXPR @0x142CA56（OBJE 的 id 为隐式顺序）。
- 全部值见 values_table（17 项）。17/17 distinct；无空值、无重复；全库 TableString 命中 17 次且全在本类 Values（n.strings 30277–30293 各只被这一个对象引用）。
- EXPR：唯一导出 $/GFX/Everything/AlertMessage_Enum → oid 125790（1 节点）。全树 15,874 个导出（15,877 个节点，3 个无 oid 的内部节点）；含 Alert 的导出仅此 1 条。
- 入/出边：对全部 126,019 对象递归扫描（T_LIST/T_MAPLIST/T_MAP，含 key+value）得 385,812 个 OREF 槽位；指向 #125790 的 0 条；本类对象无 OREF 出边（Values 全是 TableString）。T-34 闭包从 Unit_T34_85M #19914 重算 295 对象/107 类，本类 0；data/editor/project.json 0 命中。
- 全 VFS 扫描：通过 core.game_data.GameData 读全部 12,093 个 .ndfbin（0 解析失败）；仅 pc\ndf\patchable\gfx\everything.ndfbin（=data/ndf/everything.ndfbin）含 TEnumAlertMessageType（1 实例）与任一 AlertMsg_* 字符串。另扫 data/orig/_ndfL_131544.orig 的 2,664 个 .ndfbin 结果相同（0 错误）。
- UI 层（跨文件）: pc\ndf\patchable\ui\components.ndfbin（读取自 NDF_Win.dat 层，经 GameData；提取后 48,651 B，SHA-256 a03392ed0f4a515e1a2d18b653dae8d2d36e3e79f192361565259223d19dd9e0；115 类/730 属性/2,816 对象/1,036 STRG/712 TRAN/841 top-level/542 EXPR 导出）含 class TUIWargame2InGameAlertMessagesResource（cid 63，1 个 #2183，top，EXPR $/UI/Components/UIWargame2InGameAlertMessagesResource）与 class TUIWargame2AlertMessageResource（cid 64，17 个 #2184–#2200）。全 VFS 其余层 0 命中。
- #2183.MessageList（prop 377）是 17 个 OREF，按序 [2184…2200]；每个子对象字段 StringToken(379, LocalisationHash 0x1D)、Color(381, Color32)、可选 LockDuration(380, Float32)、可选 HUDSound(382, TableString)。#2183.Alignement(378, EugFloat2)=(0.5, 0.1599999964237213)。逐个 idx i 的 UI 对象=2184+i，且 17/17 与枚举 Values[i] 同序。
- StringToken 的 17 个 u64 各在 components.ndfbin 恰使用 1 次（全 VFS 亦仅此文件命中 17 次；无共享）；用 moddingSuite Util.CreateLocalisationHash（6-bit 打包，Utils.cs:112 起）反解为短键（RE_LAU_BEC、PAR_HALF_T、PAR_QUAT_T、PER_UNITE、ZONE_SECUR、ZONE_LOST、ZONE_ENEMY、ATT_FOB_TK、PER_FOB_LO、ATT_SUP_TK、PER_SUP_LO、AER_COR_TK、AER_COR_LO、MAR_COR_TK、MAR_COR_LO、UNT_SUP_TK、UNT_SUP_LO），并在 interface_ingame.dic（us/dev/fr/ger/ita/jpn/kor/pol/ru/spa/tc/ukr 共 12 个目录）17/17 命中，US 文案见 values_table。注意：枚举 token 与 .dic 短键是两套 id，无直接字段连接；映射依据是索引→UI StringToken。
- Color32（BGRA 读法，依 TAreaColor.md:104–109）：idx0–2 白(255,255,255,255)，其余是蓝(255,0,0,255)或红(0,0,255,255)；蓝=获得/确保/缴获，红=丢失/被毁/敌方确保，与 US 文案一致。LockDuration 仅 idx0–2 有=10.0（Float32）；HUDSound 仅 idx8/#2192、idx10/#2194、idx16/#2200 有=STRG 591 'acknow_supply_captured_by_enemy'。
- EXE：data/orig/WarGame3.exe.orig 30,103,040 B SHA-256 fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde；17 个 AlertMsg_* 字符串各出现 1 次（file offsets 见 values_table）；re_xrefs.pkl 中 17 个字符串 VA 各有 1 条 push xref（共 17 条；按 idx 顺序见 values_table，不是地址顺序）。
- EXE handlers：0xA98790（call 0xAAA65E）、0xA989A0（0xC21352）、0xA98C40（0xC21349）、0xA98F30（回调指针存于 0xA97780）、0xC02CF0（0xC00E7C push 注册）、0xC41E10（calls 0xC42138/0xC49B5A）。HUD 音效闸门 0xA99180 的 8 个 call xrefs 中 2 个在 0xA98F30（0xA98F0D、0xA990B9）、5 个在 0xC02CF0（0xC02E43/0xC03057/0xC030BE/0xC030DF/0xC03115），另有 0xC008D4。
- TEnumAlertMessageType 运行时钩子：EXE 有 TEnumFromNDF/TSingleton RTTI（re_rtti.txt:6901–6907），并存在懒构造 getter 0xA8F7A0（0xA8F803 push 类名 VA 0x19A7CB4；构造结果写 [0x2036530]）；唯一直接 caller 是包装 0xA920C1（随后 call 0x56D3C0）；同模式包装还用于 0xA8F6F0/0xA8F850/0xA8F900 与 TEnumResourceList getter 0xA8F9B0（caller 0xA92181）。这证明 C++ 单例被构造/注册，未证明 AlertMessage 值被本类读取。
- RTTI 相关类型：TEnumFromNDF@IA@Eugen（L6901）、TEnumResourceList（L6902–6903）、TEnumAlertMessageType（L6904–6905）、TEnumMovementType（L6906–6907，NDF 无类/无实例）；TEnumUnitTypeForPool L11979–11980；UI 相关 TUIWargame2InGameAlertMessagesResource / TUIWargame2AlertMessageResource / TUIWargame2InGameAlertMessage / TUIWargame2InGameAlertMessagesList（L12815–12819）、IAlertMessagesReference（L6388）。
- 和 THudSoundDescriptor 的关系：TSoundManager #18436 的 SoundDescriptors 9 个 key 里 'acknow_supply_captured_by_enemy' → #18442 THudSoundDescriptor；该串在 EXE 的字面量 0 命中（THudSoundDescriptor.md:289/JSON evidence），但 UI #2192/#2194/#2200 的 HUDSound 字段给了这个 key。最合理的解释是这 3 个丢失警报在 UI 层按 NDF 的 HUDSound 字段找声音，而不是 EXE 直调 0xA99180；这修正了旧档『死键/旧数据遗留』的猜测方向（还需实验确认实际播放）。
- 社区/旧文档：docs/modules/03-visual.md、00-overview.md grep AlertMessage/EnumAlert → 0；WGRD-Mod-Toolkit parameters/*.md、rd_mod-src docs、WRG-Patcher、WGRD-Mod-Manager 对 AlertMsg/TEnumAlert/AlertMessage 全 0；rd_mod 仅 WEAPON_TARGET_SYSTEM.md:212 提 TEnumUnitTypeForPool（非本类）；web_search 无相关。
- 旧深档关联：THudSoundDescriptor.md:224,280,289 及 JSON（9 个 HUD key、17 个 AlertMsg 文本 key、0xC02E2x–0xC030xx 分发函数）；TCapturableModuleDescriptor.md:126,261,277（RadiusCapture 附近 6 条 AlertMsg，0xC42931..0xC42A65）；TEnumResourceList.md:70–80,88–89 与 .json（TEnumFromNDF 家族 3 类 0 入边；TEnumResourceList getter 先例）；TEnumUnitTypeForPool.json（0 基枚举消费证据）。

### 8.1 复算片段

```python
import sys,struct,hashlib; sys.path.insert(0,'core'); import ndf, game_data, schema_audit as SA
n=ndf.load('data/ndf/everything.ndfbin'); C=n.classes.index('TEnumAlertMessageType'); L=[o for o in n.objects if o.class_id==C]; print(C,len(L),[o.id for o in L],L[0].top)  # 372 1 [125790] True
o=L[0]; pid,v=o.props[0]; print(pid,n.properties[pid].name,v.type,v.length,[n.strings[x.value] for x in v.items])  # 1993 Values 17 17 AlertMsg_*
print(hex(o.offset),[x.off for x in v.items][:2])  # 18609316 = 0x11BF4A4; item offsets 18609336 ...
# EXPR: off,size=n.sections['EXPR']; tree=n.data[off:off+size]; visit(0,[]) -> exp[125790]=='$/GFX/Everything/AlertMessage_Enum'
# inbound: recursively walk T_OBJECTREF/T_LIST/T_MAPLIST/T_MAP across all 126019 objects -> 385812 slots, 0 target 125790; T34 closure 295 objects/107 classes, 0 hit
g=game_data.GameData(); ui=[ndf.Ndf(g.read(rel,f),f.path) for rel,f in g.files.values() if f.path.lower()=='pc\\ndf\\patchable\\ui\\components.ndfbin'][0]
q=ui.objects[2183]; print(ui.classes[q.class_id],[x.value[0] for x in dict(q.props)[377].items])  # TUIWargame2InGameAlertMessagesResource [2184..2200]
for i,oid in enumerate(range(2184,2201)): p=dict(ui.objects[oid].props); print(i,n.strings[30277+i],p[379].value,p[381].value,p.get(380).value,p.get(382).value if 382 in p else None)
# localisation: decode hashes via 6-bit packing (Utils.cs CreateLocalisationHash) and look up interface_ingame.dic (us); e.g. 508789534806557645 -> RE_LAU_BEC -> '%1 launched a beacon'
# EXE xrefs: pickle.load(open('archive/shelved/reverse_engineering/re_xrefs.pkl','rb')); for each token va=exe.find(token)+0x400C00, xrefs[va] -> one push; handlers via prologue scan
```

## 9. 实验规格（`tests`，全部 `not_run`）

> 子 Agent 不启动游戏；下面是交给 lead 统一测试通道的规格。所有实验都必须用克隆/备份 NDF，不得改原文件。

### EAM-T1-reorder-values

- **what**：只读实验（克隆备份）：交换 everything.ndfbin #125790.Values[4]（AlertMsg_Zone_SecuredByPlayer）与 [5]（AlertMsg_Zone_Lost）的 4 字节 STRG 索引（偏移 18,609,368 与 18,609,376 的 u32），不动 UI components。固定地图/种子，分别触发“己方确保目标区”和“目标区丢失”，逐帧截屏记录显示文案/颜色。
- **status**：`not_run`
- **result / 判读**：未执行（本轮不启动游戏）。预期：若运行期按 0 基序号把 enum Values 映射到 UI MessageList，则两条提示文案/颜色对调；若完全不变，说明枚举顺序不被运行期消费（而是按名字或纯 UI 数据）。这是验证“同序=序号映射”的关键实验。

### EAM-T2-rename-token

- **what**：克隆备份：将 #125790.Values[3] 的索引改成一个新/不同字符串（例如复用 30282 'AlertMsg_Zone_Lost'，或 add_string 写入等长新串 'AlertMsg_Per_UniteDetruitX' 并改 index）；触发己方单位被毁。必要时再同时改 UI #2187 的 StringToken 做对照。
- **status**：`not_run`
- **result / 判读**：未执行。预期：若 EXE 用字面量 'AlertMsg_Per_UniteDetruite' 在运行时按字符串查 UI 记录，而该名字依赖枚举表，则重命名会使提示缺失/写日志；若 EXE 直接用硬编码字符串而不读枚举，则无变化；若游戏仍显示原 'ALERT! %1 destroyed!' 则枚举值不是该路径的 key。

### EAM-T3-append-remove-value

- **what**：克隆备份并重建 #125790 的 OBJE 记录：a) 在 Values 末尾追加一个假 token（新 STRG 串 'AlertMsg_Test_Extra'）；b) 删除最后一项（长度 17→16）。加载游戏并触发已知警报；观察是否报错、是否导致 UI MessageList 索引错位、是否影响前面条目。
- **status**：`not_run`
- **result / 判读**：未执行。判读：若追加/删除被引擎接受且不影响旧的 17 条，说明仅数据表；若加载出错或触发异常，说明运行时要求 17 项（或枚举数固定）；若删除末项导致前 16 条仍正常，可佐证按序号映射只用到前 16。

### EAM-T4-ui-stringtoken

- **what**：克隆备份 ui/components.ndfbin：把 #2188（idx4 Zone_SecuredByPlayer）的 StringToken 655661844886509532（ZONE_SECUR）改成 #2189 的 10244716324558686（ZONE_LOST，'Objective %1 lost.'）；同时可把 #2188.Color 改为 (0,0,255,255) 或 (255,0,0,255) 做颜色对照。触发己方确保目标区。
- **status**：`not_run`
- **result / 判读**：未执行。预期：文字变成 'Objective %1 lost.' → UI 确实按 TUIWargame2AlertMessageResource.StringToken 显示文本，索引 ↔ MessageList 的对应得到确认；文字不变 → 文本另有来源。也可把 #2195 的 StringToken 改为其他，验证非破坏性与缓存。

### EAM-T5-hudsound-field

- **what**：克隆备份 components.ndfbin：把 #2192（idx8 Per_FOBPerdue）或 #2194（idx10 Per_SupplyPerdu）的 HUDSound（TableString 591 → 'acknow_supply_captured_by_enemy'）改为另一个已在 components STRG 的 TSoundManager key（或删除该字段），触发己方 FOB/补给车被夺；同时与原版对照。
- **status**：`not_run`
- **result / 判读**：未执行。预期：原版会播放 'acknow_supply_captured_by_enemy' 对应 HUD 音频；改后声音变化/消失 → 证明 UI 的 HUDSound 数据字段驱动声音，也解释该 key 在 EXE 字符串 0 命中的原因。同时可测试三个记录是否共用同一 key（#2192/#2194/#2200）。

### EAM-T6-lockduration

- **what**：克隆备份 components.ndfbin：把 #2184/#2185/#2186 的 LockDuration 从 10.0 改为 1.0（或删除），记录信标/半场/四分之一场提示的出现时机、是否被其它提示替换/叠放以及锁定时间；与 10.0 原版对照。
- **status**：`not_run`
- **result / 判读**：未执行。判读：若显示/阻止替换窗口随 LockDuration 变化，则它是提示锁定/显示时长；单位可由计时推（若 1.0→约1秒则秒）。若不变，则仅为屏幕锁定/别的用途。注意原版只有这 3 项有该字段，缺省语义未知。

### EAM-T7-expr-rename

- **what**：克隆备份 everything.ndfbin：把 EXPR 树里 $/GFX/Everything/AlertMessage_Enum 的最后 token（TRAN 索引 13384）改成等长新名 'AlertMessage_Enux'，或把 #125790 从 TOPO/EXPR 摘除（同时保持 UI components 不变）；启动游戏并按正常流程触发大量警报。
- **status**：`not_run`
- **result / 判读**：未执行（需 EXPR/TRAN 变更，仓库无现成写 helper）。若加载/UI/日志异常，说明有按 EXPR 名或 TOPO 查找本枚举的消费者；若无任何变化，说明枚举可能只用于编辑器/工具导出（或消费者按 C++ 单例读取时也没有改名）。

## 10. 不确定项

- 运行期谁读 TEnumAlertMessageType.Values？唯一线索：EXE 有 TEnumFromNDF 懒构造 getter 0xA8F7A0（caller 0xA920C1 包装）与 RTTI/TSingleton；但 EXE 同时硬编码 17 个字面量，UI 也有自己的 MessageList。没有找到把 enum 序号→MessageList 或 enum token→UI 记录的直接代码证据；是引擎按枚举下标取 UI 记录、还是脚本/编辑器使用、或仅旧版遗留，未知。
- 『Values[i] ↔ MessageList[i] 同序』是索引关系还是只是同一来源的排序巧合？可用 EAM-T1（交换两项）判定。当前没有 OREF/字段/字符串相等可作为硬链接。
- AlertMsg_* token 与 .dic 短键（RE_LAU_BEC 等）的对应：本档通过 MessageList 序号→StringToken→.dic 建立映射；是否存在另一张『token→short key』表、或代码直接按 token 查 .dic，未证实。
- LockDuration 的语义/单位/缺省：为什么只有前 3 项（信标、半场、四分之一场）有 10.0？是显示锁定、最短停留、优先级窗口，还是秒/帧？其它 14 项缺省时行为是什么？
- Color32 的读法按 BGRA（依 TAreaColor.md）解释为蓝=有利、红=不利、白=中性；未做显色实测。若引擎其实按 RGBA 读，红蓝会互换；需 EAM-T4/截图验证。
- HUDSound: 为什么 3 条丢失警报共用 'acknow_supply_captured_by_enemy'？这条 key 在 EXE 字面量 0 命中，是否由 TUIWargame2AlertMessageResource.HUDSound 驱动 TSoundManager 播放？其它 6 个 HUD key 与其它 14 个 AlertMsg 的配对关系是什么？
- 为什么 17 个 AlertMsg 里没有 damaged、fumigene 等 HUD 音效 key 对应的文本？它们是只用声音、另有界面元素，还是已废弃？
- EXE 中 0xC02CF0 的 7 个 token 与 5 个 HUD key、0xC41E10 的 6 个 token（无 HUD key）和 3 个 UI HUDSound 的调用顺序与触发条件（哪些模式/地图会触发）未实测；Capturable 条件与这 6 条 AlertMsg 的连系仅有同在 0xC41E10 与 RadiusCapture 附近的静态证据（TCapturableModuleDescriptor 档也指出没找到读 RadiusCapture 的消费者）。
- TInterfaceInGameResources #115141 的 UIWargame2InGameAlertMessagesResource（prop 1748）值为 TRAN 298='MouseCursorAnimationDefault'（everything 表），与同名 UI 导出 $/UI/Components/UIWargame2InGameAlertMessagesResource 之间的真实连线是什么？是否只是数据/TRAN 索引重排的残留，或确实通过别的映射加载？
- TEnumFromNDF 家族把值暴露给哪里：脚本模块 _enum_for_game_play、GFX $/GFX/Everything 路径查找、还是 C++ API？26 个 .xyz 脚本与现有 SCRIPT_DSL.md 里没有直接引用 AlertMessage_Enum；UI 层是 C++ TUIWargame2...，不清楚它如何取枚举。

## 11. 来源

- docs/modules/DEEP_PLAN.md §2（深度档案字段与验收标准）、§3（只读范围）
- data/reports/schema_reference.json:29914–29931（TEnumAlertMessageType）；data/reports/schema_classes.json:94；data/reports/ndf_dictionary.json（TEnumAlertMessageType 条目）；docs/UNIT_SCHEMA.md:603,622
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类）只读全量解析（core/ndf.py）
- core/ndf.py（T_LIST 0x11、T_TABLESTRING 0x07、T_LOCALISATIONHASH 0x1D、T_COLOR32 0x0D 的解析）；core/ndf_edit.py（只支持标量）；core/ndf_build.py（add_string/clone_object/rebuild；无 list 变长 helper）
- core/game_data.py + data/reports/vfs_index.json：读取 NDF_Win.dat 各层；全 VFS 12,093 个 .ndfbin 扫类/字符串/17 个 StringToken hash（0 解析失败，仅 everything.ndfbin 含类与 AlertMsg；only ui/components.ndfbin 含 UI alert 类与 hashes）
- pc\ndf\patchable\ui\components.ndfbin（通过 GameData 读；提取后 48,651 B；SHA-256 a03392ed0f4a515e1a2d18b653dae8d2d36e3e79f192361565259223d19dd9e0）：#2183–#2200 全字段；全 VFS 仅此文件含 UI alert 类
- data/orig/_ndfL_131544.orig：2,664 个 .ndfbin 逐层扫描（0 错误）；仅 gfx\everything.ndfbin 含本类与 17 个 AlertMsg 字符串
- interface_ingame.dic（pc\localisation\<lang>\localisation\interface_ingame.dic；us/dev/fr/ger/ita/jpn/kor/pol/ru/spa/tc/ukr 12 目录 17/17 命中）；读取 core/schema_audit.py 的 read_dic；短键反解依 archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Util/Utils.cs:112 起 CreateLocalisationHash（6-bit 打包）
- data/orig/WarGame3.exe.orig（30,103,040 B；SHA-256 fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde）+ archive/shelved/reverse_engineering/re_xrefs.pkl（17 个 push xref、函数 callers、0xA99180 xrefs）+ re_rtti.txt（L6901–6907、11979–11980、12815–12819、6388）
- docs/modules/deep/THudSoundDescriptor.md:224,280,289 与 THudSoundDescriptor.json（9 个 HUD 声音 key、17 个 AlertMsg 文本 key、0xA99180 闸门、'acknow_supply_captured_by_enemy'）
- docs/modules/deep/TCapturableModuleDescriptor.md:126,261,277（RadiusCapture / 0xC428xx–0xC42A9x / 6 条 AlertMsg）
- docs/modules/deep/TAreaColor.md:104–109（Color32 = BGRA 字节序的依据）
- docs/modules/deep/TEnumResourceList.md:70–80,88–89 与 TEnumResourceList.json；TEnumUnitTypeForPool.json（TEnumFromNDF 家族形状、0 基下标消费、getter 先例）
- docs/modules/03-visual.md、docs/modules/00-overview.md（grep AlertMessage/EnumAlert：0 命中）
- docs/NDF_DATA_GRAMMAR.md:33,54–55,75–84,590（TableString/TRAN/LocalisationHash/枚举口径）；docs/UNIT_AUTHORING_GUIDE.md:75–91,116–146
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md 与 rd_mod-src/development/docs（grep AlertMsg/AlertMessage/TEnumAlert：0 命中；仅 WEAPON_TARGET_SYSTEM.md:212 提 TEnumUnitTypeForPool）
- web_search："AlertMsg_Per_UniteDetruite"、"AlertMsg_Par_ResteMoitieBataille"、"AlertMessage_Enum"、"TEnumAlertMessageType" 等查询无相关结果（2026-12-22）
- data/reports/schema_audit.json（localisation: us .dic 索引，仅用于验证 .dic 可取）；data/editor/project.json（0 命中）

---

*作者 `deep-enumalert` · 2026-12-22 · 对应 [TEnumAlertMessageType.json](../../../data/modules/deep/TEnumAlertMessageType.json)；同批/同族：[TEnumResourceList.md](TEnumResourceList.md)、[TEnumUnitTypeForPool.json](../../../data/modules/deep/TEnumUnitTypeForPool.json)；相关：[THudSoundDescriptor.md](THudSoundDescriptor.md)、[TCapturableModuleDescriptor.md](TCapturableModuleDescriptor.md)、[TAreaColor.md](TAreaColor.md)。*
