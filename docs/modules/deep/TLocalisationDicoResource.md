# TLocalisationDicoResource · 本地化词典资源（深度档案）

> 状态 `needs_test` · 置信度：结构/计数/映射 **确定**；运行时装载语义 **推测** · 作者 `deep-locdico` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65…9dc2c8`；375 类 / 126,019 对象 / 30,258 top-level / 15,874 EXPR）、`data/reports/schema_reference.json`、VFS（`core/game_data.py`，31,263 文件 / 12,093 个 `.ndfbin`）、`WarGame3.exe`（SHA-256 `fe70e785…82ecde`）只读静态分析；**没有启动游戏、没有改 NDF**。`tests` 全部是 `not_run` 的实验规格。
> 同源 JSON：`data/modules/deep/TLocalisationDicoResource.json`（含 28 实例全值、8 个其它全局实例、40 种 token、EXE/RTTI 地址）。

---

## 0. 一句话

**它是本地化词典的“资源登记表”，不是文本表：`DicoToken` 是 64 位词典种类 ID、`FileName` 是源 CSV 逻辑路径；everything 中有 28 条，全 VFS 有 1,120 条、276 个 NDF、40 种词典。实际译文在 11 个语言目录的 `.dic`（TRAD）里。**

| 指标 | 值 |
|---|---:|
| `everything.ndfbin` 中实例 | **28**（6 通用词典 + 22 国家单位名表） |
| 全 VFS 实例 / 所在 NDF | **1,120 / 276**（36 全局 + 271 场景 clustermap × 4） |
| 声明属性 | **2**：`DicoToken`（prop 1749，0x1D u64）、`FileName`（prop 1750，0x1C STRG 索引）；28/28 全填 |
| EXE 运行时注册属性 | **7**（NDF 只序列化 2 个；见 §5） |
| ObjectReference 入 / 出 | **0 / 0**（全 1,120 实例） |
| top-level / EXPR 导出 | 1,120 / 1,120 是 top；1,084 个场景实例有 EXPR，36 个全局没有 |
| 不同 `DicoToken` | 40（↔ 40 个 CSV basename，严格 1:1）；everything 内 28/28 唯一 |
| 不同 `FileName` | 850（37 个全局 + 813 个场景路径） |
| 对应 .dic | 11 语言 × 325 = **3,575**；FileName 映射**精确覆盖全部** us 325 个 .dic；场景声明中 525 个路径没有 .dic |
| T-34 引用闭包 | **0** 个本类对象（显示名 32280711575 走 `unites.dic` → 由 #115142 登记） |

---

## 1. 它是什么、做什么

`TLocalisationDicoResource` 是本地化子系统的**词典资源声明**。每条只有两项：64 位 `DicoToken` 和 `FileName`（一个 `.csv` 逻辑路径）；不存译文、语言、编码、字体、触发条件，也没有 `ObjectReference`、`DescriptorId`、`ClassNameForDebug` 或 `_ShortDatabaseName`。它不挂在任何单位、模块或公司上：**是顶层对象，且 NDF 引用图中完全孤立**（全 1120 个实例入/出边均为 0，全部 top-level）。

`everything.ndfbin` 的 28 个：

- **#115142–#115147**：6 个全局词典：`UNITES.csv`、`INTERFACE_INGAME.csv`、`BATTLEGROUP.csv`、`EVENT_POPUP.csv`、`TUTOS.csv`、`BRIEFING.csv`；
- **#115192–#115213**：22 个国家单位名表：`UNITNAMES_CZ/FR/GER/POL/UK/US/USSR/CAN/DAN/SWE/NOR/NK/ROK/CHI/JAP/ANZ/HOL/ISR/FIN/YUG/SA/ITA.csv`。
- 22 个 `UNITNAMES_XX` 的 XX 是**国家/阵营代码**（FR=France 等），不是语言；表内容随 `pc\localisation\<lang>\` 目录的界面语言变化。

但 **everything 不是全部**：把 VFS 的 12,093 个 `.ndfbin` 逐个用 `core/ndf.py` 加载后，本类共 **1,120 个实例 / 276 个 NDF**：

- everything.ndfbin：28；
- `localisation.ndfbin` 2（LANG、INPUT）；`localisationpatchable.ndfbin` 4（INTERFACE_OUTGAME、MAPS、TROPHIES、OPTIONS）；`profileloggingobjects.ndfbin` 1（LOADSAVE）；`visualdebuginfohandler.ndfbin` 1（CREDITS）→ 全局资源合计 **36**，对应 37 个全局 `.dic` 名字（`VILLES` 只出现在场景 clustermap 中）；
- 271 个 scenario `clustermap.ndfbin`，每个 4 个：`VILLES` + 每图的 `Localization` / `Dialog` / `LevelDesignLocalisation`（本图 4 个 token 在 271 张图里共用，FileName 随图目录不同）。

**全 VFS 的 40 个不同 DicoToken ↔ 40 个 CSV basename 严格 1:1**（没有 token 对应两个 basename，也没有 basename 对应两个 token）。`DicoToken` 不是显示文本键：40 个值在 11 个语言的 `.dic`（每语言 11,992 个键）里 **全部查不到**；28 个 everything token 在 everything 的全部 LocalisationHash 值里只命中自己的字段，字节扫描各只出现 1 次。它只是词典种类/查找 ID（可能由引擎名管理器分配）。

**场景 1,084 个实例有 EXPR 路径**（各 1 条，全树解析验证）：`$/ClusterMap/MapVillesDico`、`$/ClusterMap/MapInstance/MapDico`、`$/ClusterMap/MapInstance/MapDialogDico`、`$/ClusterMap/MapInstance/MapLevelDesignDico` 各 271 条。这说明场景词典可以被引擎按固定路径取到。**36 个全局实例没有 EXPR 导出**（只在 TOPO）；它们更可能由本地化子系统按类扫描登记，具体加载函数未追到（见 §11）。

**与 .dic 文件的关系**：`FileName` 的 `GameData:/…/X.csv` 是源路径，VFS 中 **0 个 `.csv` 文件**；实际文本在每个语言的 `pc\localisation\<lang>\…\x.dic`（TRAD）。映射规则（实测 1:1 对上 us 全部 325 个 .dic）：去掉 `GameData:`/`CommonData:` scheme，全部小写，`.csv`→`.dic`，前置 `pc\localisation\<lang>\`，其余相对目录保持不变。

- `GameData:/Localisation/UNITES.csv` → `pc\localisation\us\localisation\unites.dic`
- `GameData:/Gameplay/Unit/Names/UNITNAMES_CAN.csv` → `pc\localisation\us\gameplay\unit\names\unitnames_can.dic`
- `CommonData:/Localisation/INPUT.csv` → `pc\localisation\us\localisation\input.dic`
- `GameData:/Map/Scenario/_2x2_port_Wonsan/scripting/Dialog.csv` → `pc\localisation\us\map\scenario\_2x2_port_wonsan\scripting\dialog.dic`

**语言也不在对象里**：由目录和 `TLocalisationManager.SupportedLanguages`（`localisation.ndfbin` 内，11 项）决定：**US、FR、ITA、GER、SPA、POL、RU、JPN、TC、KOR、UKR**。每个语言目录有 325 个 `.dic` → **3,575**，再加 `dev`、`deprecated` 各 325（不在 SupportedLanguages 里）。`lang.dic` 里的语言 Hash 是 2013=English 等，与 40 个 DicoToken 无关。

> **口径提醒**：旧档 `TIAGeneralStrategy` 说“21 个语言 / 3,575 个 .dic / 131,912 键”。本轮 VFS 实测 **3,575 = 11 语言 × 325 .dic**，131,912 = 11 × 11,992 唯一键；`SupportedLanguages` 也正好 11 项。21 个名单（chi/da/fin/swe/hol/anz/can/rfa/isr…）疑混入了 `UNITNAMES` 国家/文件名，不是语言目录。建议 lead 更正那处语言口径（本档只写自己的两个文件）。

---

## 2. `everything.ndfbin` 28 实例全表

字段：`#id`（NDF 对象号）｜`DicoToken`（十进制，JSON 里为防 JS 精度用字符串）｜hex｜`FileName`（TableStringFile 原文）｜us `.dic` 的条目数（`schema_audit.read_dic` 原生长度）。

| NDF id | DicoToken（十进制） | DicoToken（hex） | FileName | us .dic 条目 |
|---|---|---|---|---|
| 115142 | 33693754333 | `0x7d84de3dd` | `GameData:/Localisation/UNITES.csv` | 3899 |
| 115143 | 20808250831 | `0x4d844b5cf` | `GameData:/Localisation/INTERFACE_INGAME.csv` | 909 |
| 115144 | 785 | `0x311` | `GameData:/Localisation/BATTLEGROUP.csv` | 1349 |
| 115145 | 68202376046554 | `0x3e079a65a7da` | `GameData:/Localisation/EVENT_POPUP.csv` | 1044 |
| 115146 | 7993241 | `0x79f799` | `GameData:/Localisation/TUTOS.csv` | 225 |
| 115147 | 54721360508433 | `0x31c4cf413611` | `GameData:/Localisation/BRIEFING.csv` | 54 |
| 115192 | 106333985985380 | `0x60b5cf765364` | `GameData:/Gameplay/Unit/Names/UNITNAMES_CZ.csv` | 597 |
| 115193 | 106333985985564 | `0x60b5cf76541c` | `GameData:/Gameplay/Unit/Names/UNITNAMES_FR.csv` | 644 |
| 115194 | 6805375103079388 | `0x182d73dd9513dc` | `GameData:/Gameplay/Unit/Names/UNITNAMES_GER.csv` | 657 |
| 115195 | 6805375103116886 | `0x182d73dd95a656` | `GameData:/Gameplay/Unit/Names/UNITNAMES_POL.csv` | 579 |
| 115196 | 106333985986517 | `0x60b5cf7657d5` | `GameData:/Gameplay/Unit/Names/UNITNAMES_UK.csv` | 675 |
| 115197 | 106333985986525 | `0x60b5cf7657dd` | `GameData:/Gameplay/Unit/Names/UNITNAMES_US.csv` | 761 |
| 115198 | 435544006600808284 | `0x60b5cf7657dd75c` | `GameData:/Gameplay/Unit/Names/UNITNAMES_USSR.csv` | 607 |
| 115199 | 6805375103062744 | `0x182d73dd94d2d8` | `GameData:/Gameplay/Unit/Names/UNITNAMES_CAN.csv` | 602 |
| 115200 | 6805375103066840 | `0x182d73dd94e2d8` | `GameData:/Gameplay/Unit/Names/UNITNAMES_DAN.csv` | 398 |
| 115201 | 6805375103129679 | `0x182d73dd95d84f` | `GameData:/Gameplay/Unit/Names/UNITNAMES_SWE.csv` | 665 |
| 115202 | 6805375103108700 | `0x182d73dd95865c` | `GameData:/Gameplay/Unit/Names/UNITNAMES_NOR.csv` | 516 |
| 115203 | 106333985986069 | `0x60b5cf765615` | `GameData:/Gameplay/Unit/Names/UNITNAMES_NK.csv` | 226 |
| 115204 | 6805375103125077 | `0x182d73dd95c655` | `GameData:/Gameplay/Unit/Names/UNITNAMES_ROK.csv` | 226 |
| 115205 | 6805375103063187 | `0x182d73dd94d493` | `GameData:/Gameplay/Unit/Names/UNITNAMES_CHI.csv` | 159 |
| 115206 | 6805375103091418 | `0x182d73dd9542da` | `GameData:/Gameplay/Unit/Names/UNITNAMES_JAP.csv` | 156 |
| 115207 | 6805375103055396 | `0x182d73dd94b624` | `GameData:/Gameplay/Unit/Names/UNITNAMES_ANZ.csv` | 276 |
| 115208 | 6805375103084118 | `0x182d73dd952656` | `GameData:/Gameplay/Unit/Names/UNITNAMES_HOL.csv` | 128 |
| 115209 | 6805375103088476 | `0x182d73dd95375c` | `GameData:/Gameplay/Unit/Names/UNITNAMES_ISR.csv` | 295 |
| 115210 | 6805375103075544 | `0x182d73dd9504d8` | `GameData:/Gameplay/Unit/Names/UNITNAMES_FIN.csv` | 117 |
| 115211 | 6805375103154129 | `0x182d73dd9637d1` | `GameData:/Gameplay/Unit/Names/UNITNAMES_YUG.csv` | 283 |
| 115212 | 106333985986379 | `0x60b5cf76574b` | `GameData:/Gameplay/Unit/Names/UNITNAMES_SA.csv` | 252 |
| 115213 | 6805375103088523 | `0x182d73dd95378b` | `GameData:/Gameplay/Unit/Names/UNITNAMES_ITA.csv` | 613 |

- 全部 28 个都是恰好 2 个属性（DicoToken、FileName）、类型 0x1D / 0x1C、28/28 填充；无重复 id、无未知属性、无 DescriptorId / ClassNameForDebug。
- 对象号分两段：`#115142–#115147`（6 个通用）与 `#115192–#115213`（22 个单位名表）；中间 `#115148–#115191` 是 44 个别的类（TMouseCursorAnimation、TUniteDescriptor、…），不是连续 28 个。
- STRG 的 FileName 索引：第一段 29788–29793，第二段 29826–29847；这 28 个索引在全库各只被自己的 FileName 用 1 次，STRG 里也没有同文本的第二份。
- 28 个 us `.dic` 合计 **16,912** 条（最小 BRIEFING.csv 54，最大 UNITES.csv 3,899）。
- 28 个 token 的 8 字节 LE 串在解压后的 everything NDF 中各只出现 1 次（就是自己的字段）。

---

## 3. 全 VFS 版图（不要只看 everything）

### 3.1 1,120 个实例怎么分

| 来源 NDF | 实例数 | 说明 |
|---|---:|---|
| `everything.ndfbin` | 28 | 见 §2；无 EXPR |
| `localisation.ndfbin` | 2 | LANG.csv、INPUT.csv；无 EXPR |
| `localisationpatchable.ndfbin` | 4 | INTERFACE_OUTGAME / MAPS / TROPHIES / OPTIONS；无 EXPR |
| `profileloggingobjects.ndfbin` | 1 | LOADSAVE.csv；无 EXPR |
| `visualdebuginfohandler.ndfbin` | 1 | CREDITS.csv；无 EXPR |
| 271 个 scenario `clustermap.ndfbin` | 1,084（4/文件） | VILLES + 每图 Localization/Dialog/LevelDesignLocalisation；**有 EXPR** |
| **合计** | **1,120 / 276 NDF** | 计数分布：28×1、4×272、2×1、1×2 |

实例数按 NDF 计：1,120；全 VFS 只有 40 个不同 token、40 个不同 CSV basename、850 个不同 FileName。所有 1,120 个都是 top-level；0 条 ObjectReference 入/出边；`everything` 内 28 个 token 互异。

### 3.2 其它 8 个全局实例

| 来源 NDF | id | DicoToken（十进制） | hex | FileName | us 条目 |
|---|---|---|---|---|---|
| localisation.ndfbin | 2 | 5813777 | `0x58b611` | `GameData:/Localisation/LANG.csv` | 25 |
| localisation.ndfbin | 3 | 325167070 | `0x1361a7de` | `CommonData:/Localisation/INPUT.csv` | 40 |
| localisationpatchable.ndfbin | 0 | 1751780734415 | `0x197de44b5cf` | `GameData:/Localisation/INTERFACE_OUTGAME.csv` | 1110 |
| localisationpatchable.ndfbin | 1 | 6076061 | `0x5cb69d` | `GameData:/Localisation/MAPS.csv` | 286 |
| localisationpatchable.ndfbin | 2 | 133892825232349 | `0x79c65a4933dd` | `GameData:/Localisation/TROPHIES.csv` | 1 |
| localisationpatchable.ndfbin | 3 | 1746412607005 | `0x1969e4d961d` | `GameData:/Localisation/OPTIONS.csv` | 357 |
| profileloggingobjects.ndfbin | 2 | 98487063853071 | `0x5992ce74b80f` | `CommonData:/Localisation/LOADSAVE.csv` | 1 |
| visualdebuginfohandler.ndfbin | 28 | 923673376669 | `0xd70f39379d` | `GameData:/Localisation/CREDITS.csv` | 60 |

`LANG.csv` 25 条/24 个唯一键（最后一条 key=`0x8000000000000000` 是字形哨兵）；`TROPHIES.csv` 只有 1 条；`LOADSAVE.csv` 1 条；`CREDITS.csv` 60 条。这些是 everything 之外 8 个全局资源的登记（lang、input、interface_outgame、maps、trophies、options、loadsave、credits 对应的 .dic）。

### 3.3 271 个场景 × 4 种（全有 EXPR）

| DicoToken | CSV basename | 实例数 | 不同 FileName | us 存在的 .dic | us 缺失 | EXPR 路径 |
|---|---|---|---|---|---|---|
| 34684363741 | VILLES.csv | 271 | 1 | 1 | 0 | `$/ClusterMap/MapVillesDico` |
| 94938 | Localization.csv | 271 | 271 | 9 | 262 | `$/ClusterMap/MapInstance/MapDico` |
| 6524105036490321 | Dialog.csv | 271 | 271 | 9 | 262 | `$/ClusterMap/MapInstance/MapDialogDico` |
| 6334714096202840 | LevelDesignLocalisation.csv | 271 | 271 | 270 | 1 | `$/ClusterMap/MapInstance/MapLevelDesignDico` |

- 每个 scenario clustermap 的 4 个对象 id 固定为 `#6`（VILLES）、`#176`（Localization）、`#177`（Dialog）、`#178`（LevelDesignLocalisation）；**id 是每个 NDF 内的编号**，271 个文件都重复这些小数。
- 四个 token 在 271 个文件中相同；每个文件四类各 1 个。四个 EXPR 路径各 271 次，无其它场景 token 的 EXPR 变体。
- 场景 813 个不同 FileName 中，us 只有 288 个存在 `.dic`：Localization 9/271、Dialog 9/271、LevelDesign 270/271；**525 个缺**。`VILLES` 指向全局 `villes.dic`，1 个路径 271 次。
- 缺文件的自然例子：`WG3_CampDyn_2KW_Marine_13` 的 `LevelDesignLocalisation.csv` 没有对应 leveldesignlocalisation.dic（其余 270 张图都有）。

### 3.4 40 种词典一览（28 表 + ↑8 + ↑4）

- everything 的 6 个全局：UNITES、INTERFACE_INGAME、BATTLEGROUP、EVENT_POPUP、TUTOS、BRIEFING；
- 22 个国家单位名表；8 个其它全局（LANG、INPUT、INTERFACE_OUTGAME、MAPS、TROPHIES、OPTIONS、LOADSAVE、CREDITS）；
- 4 个场景种类（VILLES、Localization、Dialog、LevelDesignLocalisation）。
- 6+22+8+4 = **40**，与 VFS 每个语言目录的 40 个 `.dic` basename 完全一致（唯一 40 个不同 basename；但 `leveldesignlocalisation.dic`/`dialog.dic`/`localization.dic` 有 271/9/9 个按图路径，所以文件数是 325/语言）。

---

## 4. `.dic`、语言与可改的文本

- VFS（`core/game_data.GameData()`）31,263 条；`.dic` 总 4,230：`pc\localisation\…` 下 4,225 = 13 目录×325（11 受支持语言 + `dev` + `deprecated`），另 5 个 `pc\video\…` 的 `.dic` 与本地化无关。
- 11 个语言目录：`us fr ger spa ita pol ru ukr jpn kor tc`。**每个 325** = 37 全局 + 270 `map\scenario\<map>\leveldesignlocalisation.dic` + 9 `…\scripting\dialog.dic` + 9 `…\scripting\localization.dic`。`dev`/`deprecated` 同样 325，但不在 SupportedLanguages 列表。
- 每语言 `.dic` 共 20,455 条 TRAD 原始记录、**11,992 个唯一键**（11 语言合计 131,912 个键）。`read_dic` 会读入字形哨兵；`lang.dic` 25 条但 24 键，最后一条 key=9223372036854775808。统计“键数”请去重或排哨兵。
- TRAD 格式：`TRAD` magic、u32 条数、每条 `{u64 hash, u32 offset, u32 length}`，text=offset 处 UTF-16LE 的 length 个码元。引用者的 `LocalisationHash`（0x1D，u64）就是这里的 hash。
- 40 个 DicoToken 在全部 11 语言 `.dic` 键中 **0 命中** → DicoToken 不能用于查文本；`unites.dic` 的 32280711575 才是 T-34 的显示名键（us：`KPz T-34/85M`；11 个语言都有该键）。
- 覆盖等式（us）：850 个不同 FileName → 按 §1 规则转 325 个存在的 `.dic`；VFS 的 us `.dic` 正好 325 个 → **所有 `.dic` 都被某个 TLocalisationDicoResource.FileName 覆盖**。但反向不成立（场景 525 个 FileName 无 .dic）。
- 修改文本要在 11 个语言（+ 需要 dev 时 `dev`）的 `.dic` 里改/加；rd_mod 的 README 描述 TRAD 写入（保留文本池、追加、按 token 小端排序、字形表 `0x8000000000000000`）；`TWargameLabelModuleDescriptor` 深档 §7.2 给出新 token 的 sha256 生成法 + `extend_dictionary`。本类对象自身不读不写译文。

---

## 5. 字段：NDF 声明的 2 个 + EXE 运行时的 5 个

### 5.1 两个声明属性（key_fields）

| 名称 | 类型 | 含义 / 典型值 / 改法 |
|---|---|---|
| `DicoToken` | LocalisationHash 0x1D（u64）；运行时 `TLocalisationToken` | **词典种类 ID**。28/28 unique（everything）；全 VFS 40 个，与 40 个 basename 1:1。范围 785–435,544,006,600,808,284；无生成公式（常见哈希算法对明显名字串不匹配）；不是显示文本键、不是语言 ID。改它不能换译文；新增时不要与 40 个重复；后果未测（LDR-T3）。 |
| `FileName` | TableStringFile 0x1C（4 字节 STRG 索引）；运行时 `TFileName` | **源 `.csv` 逻辑路径**；28/28 distinct，索引 29788–29793、29826–29847，各只用 1 次。6 全局 `GameData:/Localisation/…`，22 国家表 `GameData:/Gameplay/Unit/Names/UNITNAMES_XX.csv`；全 VFS 另有 `CommonData:/Localisation/INPUT.csv`、`LOADSAVE.csv` 和场景 `GameData:/Map/Scenario/…`。真实文件是 `pc\localisation\<lang>\…*.dic`；改它要同步放好 .dic（LDR-T2）。 |

### 5.2 EXE 注册但 NDF 没有的 5 个（只读静态）

EXE 的 `TLocalisationDicoResource` 类在注册时会创建并挂上 **7** 个属性；NDF 的 PROP 表与 28 个实例只有前 2 个。后 5 个不出现在任何 NDF 中，构造器给默认值：

| 运行时字段 | 类型（RTTI） | 偏移 | 构造器默认 | 含义（按名推测，未证） |
|---|---|---:|---|---|
| `IsMapDico` | `TPropertyFastAndDumbReadWriteField<bool>` | 0x20 | false | 是否 map 词典 |
| `DoNotTranslate` | 同上 bool | 0x21 | false | 是否不翻译 |
| `GlyphConservationLevel` | `…<int>` | 0x24 | 0 | 字形保留等级 |
| `MaxNGlyphsToGenerateByFont` | `…<evector<int,…>>` | 0x28 | 空向量 | 每字体最大生成字形数 |
| `DeprecatedFileNames` | `…<evector<TFileName,…>>` | 0x3c | 空向量 | 旧文件名/回退名列表 |

> 重要：不要因为这些字段没有出现在 `schema_reference` 就认为类只有两个 C++ 字段；也不要试图用 `NDF set` 写这 5 个属性（PROP 里没有）。它们的实际消费者/语义未知。

---

## 6. 引用、共享与 T-34

- **NDF 引用**：0 入、0 出；所有 1,120 个实例 top-level。28 个 everything 对象没有 `ClassNameForDebug`/DescriptorId，也不在任何 EXPR 路径；只能按 object id 或按类遍历找到。只有场景 1,084 个有固定 EXPR 名（§3.3）。
- **共享**：`DicoToken` 的“唯一”是 40 个词典种类；271 份场景资源复用同样 4 个 token，1,120 实例只有 40 个 token 值。多个 FileName 可归同一 token 但 basename 一致；全局 `VILLES.csv` 被 271 个场景实例共享。**没有**共享的 NDF 对象（互相不引用）。
- **T-34**：不在 T-34 引用闭包（0 个本类对象）；T-34 `NameInMenuToken=32280711575` 在 `unites.dic` = `KPz T-34/85M`，而该 `.dic` 由 #115142 的 `UNITES.csv` 登记。只通过 `.dic` 文本层相关，不是对象引用；改 T-34 名不要改本类。
- **旧浅层**：`00-overview.md` / `03-visual.md` 未列本类；`text-settings.md` 是 Toolkit 的 Translations UI（Pin/Withdraw 等），不描述 NDF 词典资源。TAcknowUnit/HQIntel 与本地化词典无引用；`TEugBWideString` 的 `LocalisationConstantes/dico_*` 是另一套符号名（值 `"UNITES"` 等，不是 DicoToken、也不是译文）。

---

## 7. 怎么用 / 怎么改（可操作建议）

1. **改显示文字**（最常见）：不要改 `TLocalisationDicoResource`。在 `pc\localisation\<lang>\…` 的目标 `.dic` 里写/改 TRAD 条目（u64 文本键 → UTF-16LE 文本）；11 个受支持语言都改（需要开发语言再改 `dev`），重打包。e.g. T-34：改 `pc\localisation\us\localisation\unites.dic` 的 key `32280711575` 文本；单位/TypeUnit 主瘦身/Company Label 同步同一 hash。新 token 做法见 `TWargameLabelModuleDescriptor` §7.2（token(name)=sha256 取 8 字节 & (1<<60)-1；追加到 unites.dic；保留字形 `0x8000000000000000`）。
2. **想改某词典的文件**：本类是 NDF 的唯一登记。改 FileName（`str:`）前，在所有语言放好按规则映射的新 `.dic`；并在测试确认。路径规则见 §1/§4；表路径与 .dic 大小写都按小写。不要把它写成 `.csv` 当实际文件打开。
3. **新增一种词典**：无已验证流程。需新建本类对象（唯一 DicoToken + FileName）、加 TOPO、11 语言放 .dic；场景资源可照 4 个 `$/ClusterMap/...` 名，但全局资源没有 EXPR。引擎是否按类扫到新对象、是否只改 token 就生效未测。
4. **编辑器显示**：放在“顶层词典登记”（不是单位/模块表）；只允许改 `DicoToken`/`FileName`，警告 5 个运行时字段不可编辑。平时可只读；改词表走 .dic 编辑。
5. **排错顺序**：目标文本键在所有语言 `.dic` 中是否存在 → 对应词典 `.dic` 文件是否存在（场景只 288/813 个有）→ 该 key 是否在正确的单位字段（unit/TypeUnit/Company）→ 最后才怀疑本类。不要先改 DicoToken。

---

## 8. 坑（踩过/易踩）

- 不要当成“文本表”：类只声明 `DicoToken` 与 `FileName`，不存译文、没有语言/编码字段；改字要去 `.dic`（TRAD）改文本键（`LocalisationHash`），不是改本类。
- schema 只有 2 个属性，但 EXE 的运行时类注册了 7 个：`DicoToken`、`FileName`、`IsMapDico`、`DoNotTranslate`、`MaxNGlyphsToGenerateByFont`、`GlyphConservationLevel`、`DeprecatedFileNames`。后 5 个不在 NDF PROP 里、在 28 个实例上也无值（构造器默认 false/0/空向量）；不要以为编辑器漏了字段，也不能用 NDF set 它们。
- `DicoToken` 不是显示文本 hash：40 个 token 在 11 个语言 325 个 `.dic` 的 11,992 个键里一个都查不到；不能拿它去 `.dic` 解码。也不要用它当语言 ID。
- `FileName` 写的是 `.csv`，但 VFS（31,263 文件）里 0 个 `.csv`；实际是每个语言目录下的 `.dic`。把 FileName 原样当实际文件路径打开会找不到。正确映射：去掉 `GameData:`/`CommonData:`、小写化、`.csv`→`.dic`、前置 `pc\localisation\<lang>\`。
- 22 个 `UNITNAMES_XX.csv` 的 XX 是国家/阵营代码（FR=France 等），不是语言。`pc\localisation\fr\...` 才是法语目录；`UNITNAMES_FR` 在 us 语言目录里是“美军界面下的法国单位名”。不要把 `unitnames_fr` 与语言 `fr` 混为一谈。
- “语言”不在本类：11 个受支持语言来自 `TLocalisationManager.SupportedLanguages`（US/FR/ITA/GER/SPA/POL/RU/JPN/TC/KOR/UKR）与 `pc\localisation\<lang>\` 目录。全 VFS 实测 11 语言 × 325 `.dic` = 3,575；另有 dev/deprecated 各 325（不在 SupportedLanguages 列表里）。旧档说的“21 语言”不能复现（3575 的数字对，21 的口径不对；21 个名单里疑混着 UNITNAMES 国家代码/文件名，不是语言目录）。
- 不要把 everything.ndfbin 的 28 个当作全部：全 VFS 有 1,120 个 / 40 种 token。另有 8 个全局在 localisation.ndfbin、localisationpatchable.ndfbin、profileloggingobjects.ndfbin、visualdebuginfohandler.ndfbin；还有 271 个 scenario `clustermap.ndfbin` × 4 个。只改/只查 everything 会漏掉 LANG/INPUT/OPTIONS/MAPS/LOADSAVE/CREDITS 与全部地图级词典。
- 28 个 everything 与 8 个其它全局实例没有 EXPR 导出（不可按名查）；但 1084 个场景实例有固定 EXPR 路径：`$/ClusterMap/MapVillesDico`（VILLES）、`$/ClusterMap/MapInstance/MapDico`（Localization）、`$/ClusterMap/MapInstance/MapDialogDico`（Dialog）、`$/ClusterMap/MapInstance/MapLevelDesignDico`（LevelDesignLocalisation），每个 271 条。别因为 everything 没 EXPR 就断言“引擎不用它”。
- `DicoToken` 不是全局唯一对象键：同一词典种类的 token 会在 271 个场景 NDF 里各出现 1 次（VILLES 也是 271 条），`DicoToken` 全 VFS 只有 40 个不同值而实例有 1,120 个。唯一性是“token ↔ CSV basename 1:1”；在单个 NDF 内才各自唯一（everything 28 个都不同、每个 clustermap 4 个都不同）。
- 场景声明不等于文件存在：850 个不同 FileName 映射到 us 只有 325 个 `.dic`；271 个场景的 Localization/Dialog 各只有 9 个 `.dic`（缺 262 个），LevelDesignLocalisation 有 270 个（缺 `WG3_CampDyn_2KW_Marine_13` 这个）；总共 525 个场景声明缺实际 `.dic`。别假设每个 FileName 都能打开，也别为了“补齐”乱造。
- 不能把它挂进单位 `Modules`：它没有 ObjectReference（入/出 0）、没有 DescriptorId、没有 ClassNameForDebug，也没有 `_ShortDatabaseName`。它不是任何模块 selector 的目标，也不是 TModuleSelector 的内容；这是顶层词典登记表。
- 没有 `ClassNameForDebug` / 导出名：在 everything 中无法用 `find(名字)` 定位这 28 个对象，只能按 object id 或按类遍历；`#115142–#115147` 与 `#115192–#115213` 两段，中间隔着 44 个别的对象（不是连续 28 个）。
- 不要把 `LocalisationConstantes/dico_*` 的 TEugBWideString 与 `DicoToken` 混：`dico_unites` 的 Value 是字符串 `"UNITES"`、`dico_lang` 是 `"LANG"` 等（`localisation.ndfbin` 与 `localisationpatchable.ndfbin` 各有一份，导出在 `$/Localisation/...` 和 `$/LocalisationPatchable/...`）；它们是符号名字，不是 64 位 token，也不含译文。
- 数值碰撞陷阱：everything 的 `LocalisationHash` 值扫描中 28 个 token 只命中自己的 `DicoToken`；`785` 还在 #122358 TShowRoomDeckSerializer 的 `OtanUnitIds`、`PactUnitIds` 两个 MapList 的**序号键**里各出现 1 次（键为 1..1499 的顺序编号），不是引用。
- `.dic` 的 `read_dic` 读数要留意 sentinel：例如 `lang.dic` 原始 25 条、唯一键 24 个，最后一条 key=`9223372036854775808`（0x8000000000000000，字形表）；不要把 sentinel 当文本/词典 token。
- 别用 `.csv` 逻辑路径去改包：游戏 VFS 里没有 CSV；要改 `.dic` 必须按 TRAD 写（u64 key + u32 offset + u32 字符数，UTF-16LE），并保持 token 排序/文本池（rd_mod README 有描述）。只改一个语言通常不够——受支持 11 个语言目录都要改，dev 另算。
- T-34 名字不在本对象上：`NameInMenuToken=32280711575` 在 `unites.dic` 里为 `KPz T-34/85M`（11 个语言都能找到该键）；#115142 的 UNITES.csv 正是描述 `unites.dic` 的“词典登记”，不是名字的载体。

---

## 9. 证据（数字与复算口径）

1. schema_reference.json → TLocalisationDicoResource：objects=28；props 仅 2 个：DicoToken（LocalisationHash，28/28，fill 1.0）、FileName（TableStringFile，28/28，fill 1.0）。本档复核：375 类 / 126,019 对象；类 id 316；prop id 1749=DicoToken、1750=FileName；28 个对象恰好各 2 个属性，无未声明属性、无缺值。
2. data/ndf/everything.ndfbin：1,578,004 B，SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；30,258 个 top-level；EXPR 15,874 条、无重复。28 个对象的 id：115142–115147、115192–115213；28/28 top=True；0/28 有 EXPR 导出。
3. 引用：对 everything 全部 126,019 个对象递归 List/MapList/Map 扫 ObjectReference，指向这 28 个 id 的 0 条；这 28 个的 ObjectReference 出边也是 0（两个字段都是标量）。全 VFS 1,120 个本类实例也全部 top=True、0 入边、0 出边（逐 NDF 扫描）。
4. 字节/标量复核：28 个 DicoToken 的 8 字节小端串在解压后的 everything NDF 里各只出现 1 次（自己的字段）；全部 LocalisationHash 值扫描 28 个命中=自己的 DicoToken（无第二个引用）。另有 785 在 #122358 TShowRoomDeckSerializer 的 OtanUnitIds、PactUnitIds 两个 MapList 的**顺序键**各出现 1 次（key 值 785；键 1..1499），纯数值巧合。28 个 FileName 的 STRG 索引（29788–29793、29826–29847）全库各只用 1 次；STRG 中同文本也无第二份。
5. 与 .dic 的键不相交：11 个语言目录（us/fr/ger/spa/ita/pol/ru/ukr/jpn/kor/tc）每个 325 个 .dic，每语言 20,455 条原始 TRAD 记录、11,992 个唯一键；40 个 DicoToken 在全部 11×11,992 个键中 0 命中。T-34 的名字键 32280711575 在 11 个语言都有，us 解为 `KPz T-34/85M`（`unites.dic` us 3,899 条）。
6. 全 VFS（GameData 31,263 条文件记录）共 12,093 个 .ndfbin；逐个 ndf.load 成功 12,093/12,093，其中 276 个含 TLocalisationDicoResource，合计 1,120 个实例：everything 28；localisation.ndfbin 2；localisationpatchable.ndfbin 4；profileloggingobjects.ndfbin 1；visualdebuginfohandler.ndfbin 1；271 个 scenario clustermap.ndfbin 各 4 = 1,084。实例数按文件分布：28×1、4×272、2×1、1×2。
7. 全 VFS 40 个不同 DicoToken ↔ 40 个 CSV basename 严格 1:1；1,120 个实例里 850 个不同 FileName。36 个全局资源（everything 28 + 其他 8）+ 4 种场景 token = 40。271 个场景每类 4 个：VILLES 271 次/1 路径；Localization 271 次/271 路径；Dialog 271/271；LevelDesignLocalisation 271/271。
8. FileName→.dic 映射（去掉 scheme、小写、.csv→.dic、加 `pc\localisation\us\`）：850 个唯一路径中 us 存在 325 个，恰好等于 VFS 的 325 个 us .dic，即所有 .dic 都被某个 TLocalisationDicoResource 的 FileName 覆盖。325 的构成：37 个全局（36 个全局资源 + VILLES 一个文件）+ 270 个 map leveldesignlocalisation.dic + 9 个 map dialog.dic + 9 个 map localization.dic。场景 813 个不同路径中只有 288 个存在，525 个缺（Dialog 262、Localization 262、LevelDesign 1：`WG3_CampDyn_2KW_Marine_13`）。11 个语言的结构相同（每个 37 全局+270+9+9）；每个 11 语言都有 325 个 .dic；dev/deprecated 各 325；另有 5 个 pc\video 的 .dic，所以全 VFS .dic 总数 4,230。
9. 场景 EXPR（全 VFS 解析）：仅 1,084 个场景实例出现在 EXPR，各 1 条路径；28 个 everything 与 8 个其它全局实例无 EXPR。四条固定路径各 271 次：`$/ClusterMap/MapVillesDico`→34684363741；`$/ClusterMap/MapInstance/MapDico`→94938；`$/ClusterMap/MapInstance/MapDialogDico`→6524105036490321；`$/ClusterMap/MapInstance/MapLevelDesignDico`→6334714096202840。
10. 附加 8 个全局资源：localisation.ndfbin #2 LANG.csv token 5813777、#3 INPUT.csv token 325167070；localisationpatchable.ndfbin #0 INTERFACE_OUTGAME.csv token 1751780734415、#1 MAPS.csv 6076061、#2 TROPHIES.csv 133892825232349、#3 OPTIONS.csv 1746412607005；profileloggingobjects.ndfbin #2 LOADSAVE.csv 98487063853071；visualdebuginfohandler.ndfbin #28 CREDITS.csv 923673376669。其 us .dic 条目依次 25/40/1110/286/1/357/1/60（lang.dic 原始 25 条、唯一 24 键，末尾 0x8000000000000000 是字形哨兵）。
11. everything 28 个的 us .dic 条目合计 16,912；最小 BRIEFING.csv 54、最大 UNITES.csv 3,899。6 个全局资源占：UNITES 3,899 + INTERFACE_INGAME 909 + BATTLEGROUP 1,349 + EVENT_POPUP 1,044 + TUTOS 225 + BRIEFING 54 = 7,480。
12. EXE 静态（详见 exe_evidence）：TLocalisationDicoResource 是已注册类，注册 7 个属性，NDF 只给其中 2 个（DicoToken/FileName）；另 5 个为 IsMapDico(bool)、DoNotTranslate(bool)、MaxNGlyphsToGenerateByFont(evector<int>)、GlyphConservationLevel(int)、DeprecatedFileNames(evector<TFileName>)，构造器默认 false/false/empty/0/empty；NDF PROP 没有这 5 个，28/28 实例也没写它们。
13. 本地化语言列表不是本类：localisation.ndfbin 的 TLocalisationManager.SupportedLanguages 是 11 项 {LocalisationHash→名字}：US 2013 / FR 1052 / ITA 79755 / GER 70620 / SPA 120459 / POL 108118 / RU 1823 / JPN 83608 / TC 1933 / KOR 87644 / UKR 128348；DefaultLanguage=2013，DevLanguage=58336；SupportedDevLanguages 有 3 项（dev）。
14. 口径纠正：TIAGeneralStrategy 档说“21 个语言 / 3,575 个 .dic / 131,912 个索引键”。本轮 VFS 实测 3,575 = 11 个语言目录 × 325 .dic；131,912 = 11 × 11,992 唯一键；SupportedLanguages 表也正好 11 项。21 个名单（含 chi/da/fin/nor/swe/hol/anz/can/rfa/isr）与语言目录不一致，疑为把 UNITNAMES 国家/文件名当成语言；本档以 VFS + SupportedLanguages 为准。

### 9.1 EXE 静态证据补充

- 二进制：D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe，30,103,040 B，SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE。只读静态分析，未启动游戏。
- RTTI：archive/shelved/reverse_engineering/re_rtti.txt L2745 `.?AVTLocalisationDicoResource@Eugen@@`；附近 L2746–2753 是 TPropertyFastAndDumbReadWriteField 的多种 traits，L2803 为 TLocalisationManager。
- 类名字符串（VA，不是文件偏移）`TLocalisationDicoResource` @0x196d27c（.rdata；等价文件偏移 0x156c67c）；re_xrefs 里唯一 xref：0x727383 `push 0x196d27c`。
- 类注册函数 0x727320–0x7273c3：若全局 [0x202305c]==0，分配 0xac 字节类元数据、push 0x50（实例大小）、push 0x196d27c（类名）、push 0x729c10（构造器）、push [0x2011cd4]（注册表）、call 0x54f140，结果存 [0x202305c]。
- 属性注册函数 0x72a490–0x72a547：mov esi,[0x202305c] 后连续创建并注册 7 个属性（push 0x5658a0）：DicoToken、FileName、IsMapDico、DoNotTranslate、MaxNGlyphsToGenerateByFont、GlyphConservationLevel、DeprecatedFileNames；对应成员偏移 0x10、0x18、0x20、0x21、0x28、0x24、0x3c。
- 这 7 个属性创建器的 vtable 与 RTTI 类型名（静态读 RTTI）：DicoToken→`TPropertyFastAndDumbReadWriteField<TLocalisationToken>`（0x196d3f8）；FileName→`…<TFileName>`（0x194f4b4）；IsMapDico/DoNotTranslate→`…<_N>`（bool，0x194f364）；MaxNGlyphsToGenerateByFont→`…<evector<int,…>>`（0x196d468）；GlyphConservationLevel→`…<int>`（0x194f2bc）；DeprecatedFileNames→`…<evector<TFileName,…>>`（0x196d4a0）。
- 构造器 0x729c10：分配 0x50 字节；base ctor 0x54ec90，vptr 设为 0x196d254；+0x10 默认构造 DicoToken（call 0x4f77c0）、+0x18 默认构造 FileName（call 0x4f67a0）；`mov word ptr [esi+0x20],0`（两个 bool=false）、`mov byte ptr [esi+0x22],0`、`mov dword ptr [esi+0x24],0`（int=0），并把 0x2c/0x34/0x38/0x40/0x48/0x4c 等向量指针槽清零。
- EXE 还含字符串 `Localisation.NdfBin`、`LocalisationPatchable.NdfBin`、`TRAD`、`TLocalisationManager`、`SupportedLanguages`、`DefaultLanguage`、`ConfigLanguage` 等；说明本地化子系统独立于 everything。
- VFS 的两个独立本地化 NDF（`pc\ndf\nonpatchable\misc\localisation.ndfbin`、`pc\ndf\patchable\localisationpatchable.ndfbin`）各自有 `TLocalisationManager` 本体和 10 个名为 `dico_*` 的 TEugBWideString 常量；`localisation.ndfbin` 的 SupportedLanguages 是 11 个语言 Hash+名字映射（US 2013、FR 1052、ITA 79755、GER 70620、SPA 120459、POL 108118、RU 1823、JPN 83608、TC 1933、KOR 87644、UKR 128348），DefaultLanguage=2013，DevLanguage=58336。

### 9.2 复算方法（关键代码路径）

- `core.ndf.load('data/ndf/everything.ndfbin')`：类、PROP、对象、STRG、TOPO；`n.top_objects` 查 top；按 `class_id == n.classes.index('TLocalisationDicoResource')` 过滤 28。
- EXPR：`n.section('EXPR')` 原始树，`(u32 token, u32 oid, u32 child_count, child_count×u32 rel_off)`；路径 token 在 `TRAN`；全树 15,874 条无重复。需要 `top=True` 与 EXPR 分开看。
- VFS：`core.game_data.GameData()` → `g.files`（`key.innerpath` -> `(dat_rel, EdatFile)`）；`g.read(dat_rel, f)`；`.dic` 用 `core.schema_audit.read_dic`。
- 全 12,093 个 `.ndfbin` 逐个 `ndf.Ndf(g.read(...))`：276 个含本类，1,120 个实例；0 入/出边、全 top=True；EXPR 命中 1,084（全为 clustermap）。
- `.dic` 映射：`fn.split(':/',1)[1].lower().replace('/','\\')[:-4]+'.dic'` 前加 `pc\\localisation\\us\\`；850 个 FileName 中 us 存在 325 个 = VFS us `.dic` 总数。
- EXE：PE 段映射把 RVA 转 VA；在 `.rdata` 找到类名 0x196d27c、`DicoToken` 0x196d298；`re_xrefs.pkl` 得 0x727383 / 0x72a49b；Capstone 32 位反汇编 0x727320–0x72a547 的注册器与 0x729c10 构造器；RTTI 读属性创建器 vtable 得类型名。
- 复算环境：`C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`，`$env:PYTHONIOENCODING='utf-8'`；只读脚本在 `%TEMP%`。

---

## 10. 实验规格（全部 `not_run`，由统一测试通道执行）

| id | 状态 | 做什么 | 判读 |
|---|---|---|---|
| LDR-T1 | not_run | 阳性对照（改文本不改本类）：备份后，只在 `pc\localisation\us\localisation\unites.dic` 把 key 32280711575 的文本从 `KPz T-34/85M` 改为一个可辨标记（如 `KPz T-34/85M_LDR1`），NDF 与 TLocalisationDicoResource 不动；另做一份只改 `tc` 的同键对照。启动进军械库/单位详情/公司标签，观察 T-34 显示。 | not_run（未启动游戏；仅实验规格）。判读：文字变→文本确由 .dic 供给、本类不读文本；若不变→该显示路径不读此键或另有缓存/覆盖。 |
| LDR-T2 | not_run | FileName 是否决定加载：仅把 everything 中 #115142 的 FileName 从 `GameData:/Localisation/UNITES.csv` 改为不存在的路径（如 `GameData:/Localisation/__LDR_MISSING__.csv`），DicoToken 保持；对照把 FileName 改成实际存在的 `GameData:/Localisation/UNITES.dic`（扩展名变 .dic）。启动并查看 T-34/单位名、界面是否缺失、日志。 | not_run（未启动游戏）。判读：改坏后名称缺失/日志报加载失败 → 运行时按 FileName 找文件；若无影响 → 全局词典可能按固定名字/其他入口加载，FileName 只给编辑器/打包器。 |
| LDR-T3 | not_run | DicoToken 的运行时作用：A 把 #115142 的 DicoToken 改为一个未用 64 位值（如 `0x7d84de3de`），其余不变；B 把 #115142 的 DicoToken 改成与 #115143 相同（重复）。两次都启动、检查 unites/interface_ingame 文本与语言切换、加载日志。 | not_run（未启动游戏）。判读：A 若 unites 文本消失/报错 → token 参与查找；B 若两本词典互换/冲突 → token 必须是类内唯一。若都无影响 → 运行时可能只按 FileName 或固定名。 |
| LDR-T4 | not_run | 场景四路径是否被消费：以 `_2x2_port_wonsan` 的 `clustermap.ndfbin` 为例，仅把 #178（`$/ClusterMap/MapInstance/MapLevelDesignDico`，token 6334714096202840）的 FileName 从本图的 `GameData:/Map/Scenario/_2x2_port_Wonsan/LevelDesignLocalisation.csv` 改成 `WG3_CampDyn_2KW_1` 的路径；另一次改成本不存在的 `.../__LDR_MISSING__.csv`。启动该剧本，观察地图标签/关卡文字。 | not_run（未启动游戏）。判读：本图文字变成 WG3 的/消失 → 该 EXPR 路径指向的资源被剧本加载消费；若无变化 → 这四个场景资源可能是模板/后备，不读本图路径。可再拿天然缺 .dic 的 `WG3_CampDyn_2KW_Marine_13` 对照。 |
| LDR-T5 | not_run | 语言目录与 11 支持语言的边界：同一 key（如 32280711575）只改 us 不改 fr/tc，再改为 us 与 tc 都改，分别在设置里切 English/中文对比；另检查 `pc\localisation\dev` 的文本是否仅在开发模式（DevLanguage=58336）才被读。 | not_run（未启动游戏）。判读：切语言变化与对应目录 .dic 一致 → 语言由目录选择、与 TLocalisationDicoResource 无关；dev 仅在开发语言有效 → SupportedDevLanguages 不是受支持语言。 |
| LDR-T6 | not_run | 运行时专属 5 字段（不能通过 NDF 序列化，仅能由实验/内存侧确认）：在调试器/运行时内存里把某词典对象的 DoNotTranslate 置 true、IsMapDico 置 true、GlyphConservationLevel 改非 0、DeprecatedFileNames 加旧路径，分别观察该词典是否不翻译、是否作映射表、字形生成/回退名是否变化；或先定位构造后写入这些字段的代码。 | not_run（当前无内存注入/调试通道；仅规格）。判读：任何可观察差异才能给这 5 个字段定语义；当前语义只能按字段名推测。 |

---

## 11. 未知 / 待证

- 运行时加载/消费点没有定位到：EXE 中可见本类注册、场景 EXPR 路径（证明场景资源能按名取到），但没反汇编到“按 top-level 类遍历 36 个全局实例”或“按 DicoToken 建索引”的具体函数；全局词典是否真由这些对象驱动，仍需静态追调用或实测 LDR-T2/T3。
- FileName 的 `.csv`→`.dic` 规则是路径对应（全 325 个 us .dic 精确覆盖）+ 推断（打包/加载器去掉扩展名并改路径）；没有在 EXE 里追到字符串转换代码。改扩展名/大小写/缺文件的行为见 LDR-T2。
- DicoToken 的生成/分配方式未解：40 个值与 40 个 basename 1:1，但 FNV1a/FNV1/CRC64/CRC32/md5/sha* 对明显候选串都不匹配；它是名称管理器分配的小整数/哈希、是否跨版本稳定、如何避免碰撞都未知。
- 5 个运行时专属属性（IsMapDico、DoNotTranslate、MaxNGlyphsToGenerateByFont、GlyphConservationLevel、DeprecatedFileNames）的语义/消费者未知；它们不在 NDF 中，构造器默认 false/0/空向量。名字只是按字面推断，不能当结论。
- 为什么 36 个全局资源没有 EXPR 而所有 1084 个场景资源有固定 EXPR 路径：全局是否靠类扫描/另一个硬编码名加载、场景四个路径是否被 ClusterMap 脚本直接按名取用，未逐调用追完。
- 271 个场景 clustermap 都声明 4 个资源，但语言目录只有 270 个 leveldesignlocalisation.dic、9 个 dialog.dic、9 个 localization.dic、1 个 villes.dic；共 525 个场景 FileName 缺实际 .dic（含 WG3_CampDyn_2KW_Marine_13）。缺文件是占位模板、回退共享文件还是静默忽略，未知。
- 重复 token 的合并语义：相同 DicoToken 在 271 个 clustermap 中重复出现（各自在不同 NDF/不同文件）；运行时是把当前场景的覆盖全局、取最后加载、还是每个 NDF 独立字典表？未知。
- 11 个 SupportedLanguages 的 Hash（2013/1052/…）与 DicoToken 40 个值毫无交集；TLocalisationManager 如何把语言 Hash 与字典资源组合（是否按 token 找、是否按 CSV 名找）未证。
- `LocalisationConstantes/dico_*`（TEugBWideString 的 10 个符号名，在 localisation.ndfbin 与 localisationpatchable.ndfbin 各有一份/导出路径不同）和本类 40 个 DicoToken 的关系（只是命名空间，还是 dev/editor 的旧名字引用）未知。
- 28 个 everything 实例分成 #115142–#115147 与 #115192–#115213 两段（中间 44 个别的对象）的原因未知（可能两次合并/导出批次）。
- 旧档 TIAGeneralStrategy 称“21 语言 / 3,575 .dic”。VFS 与 SupportedLanguages 均只支持 11 个语言目录（3,575=11×325）；建议 lead 统一更正该语言口径（不在本档修改别的文件）。
- 运行期是否所有 1,120 个实例同时被实例化（各场景 clustermap 可能只加载当前剧本）以及是否只对当前语言读 .dic，未直接观测。

---

## 12. 来源

- docs/modules/DEEP_PLAN.md §2（深度档案键）、§3（只读范围）
- data/reports/schema_reference.json → TLocalisationDicoResource（objects=28；props=DicoToken, FileName）
- docs/UNIT_SCHEMA.md L359（TLocalisationDicoResource | 28 | 2 | DicoToken, FileName）
- docs/NDF_DATA_GRAMMAR.md L55/76/82/547（LocalisationHash 0x1D、TableStringFile 0x1C、.dic 解码示例）
- docs/UNIT_AUTHORING_GUIDE.md L84–91、L395–401、L600（资源路径表；LocalisationHash→.dic；顶层对象）
- docs/modules/00-overview.md（旧浅层总览；未列本类）
- docs/modules/03-visual.md（旧浅层视觉层；未列本类；FileName 资源路径惯例）
- docs/modules/deep/TWargameLabelModuleDescriptor.json 与 .md §7.2（LocalisationHash→unites.dic；token(name) sha256、extend_dictionary、11/12 语言改法）
- docs/modules/deep/TEugBWideString.json 与 .md（LocalisationConstantes/dico_* 是符号名字，不是译文；dico_* 值 LANG/INPUT/…/BRIEFING）
- docs/modules/deep/TAcknowUnitDescriptor.json、TAcknowHQIntelDescriptor.json（交叉核对：与本类无引用、无 DicoToken；TAcknowUnit 无 LocalisationHash）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/text-settings.md（仅 Toolkit 的 Translations UI 偏好：Language text/Pin/Withdraw；未提 NDF 类）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/guides/translations.md、tutorials/units/rename-unit.md（翻译行/单位重命名 UI 做法）
- archive/research/rd_mod-src/development/README.md L224–232（TRAD .dic 格式、当前 12 份含 dev、token 排序、0x8000000000000000 字形表）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md L17–31、L37–39、L282（容器路径、NDF 对象/属性、unites.dic 可改）
- archive/research/rd_mod-src/README.md L74–80（实际发布改 12 份 unites.dic 的记录）
- archive/research/rd_mod-src/development/docs/DECK_AND_FACTIONS.md L45、L83、L106–108（interface_outgame/ingame.dic 的 UI 用途）
- archive/research/rd_mod-src/fpv.md L65（给所有语言 unites.dic 加新 token 的例子）
- archive/shelved/reverse_engineering/re_rtti.txt L2745（TLocalisationDicoResource）、L2803（TLocalisationManager）、L2757–2760/2805（TLocalisationToken 容器 traits）
- data/ndf/everything.ndfbin（SHA-256 6b829a65…9dc2c8；375 类/126,019 对象/30,258 top/15,874 EXPR）；core/ndf.py、core/ndf_explore.py、core/nest_graph.py
- core/game_data.py + data/reports/vfs_index.json（31,263 条 VFS 文件记录；12,093 个 .ndfbin 全量只读遍历）
- core/schema_audit.py read_dic / load_dic_index（TRAD：u64→offset/length→UTF-16LE；含哨兵/重复键注意）
- VFS：pc\ndf\patchable\gfx\everything.ndfbin；pc\ndf\nonpatchable\misc\localisation.ndfbin；pc\ndf\patchable\localisationpatchable.ndfbin；pc\ndf\nonpatchable\misc\profileloggingobjects.ndfbin；pc\ndf\nonpatchable\system3d\visualdebuginfohandler.ndfbin；271 个 scenario\…\clustermap.ndfbin
- WarGame3.exe 本机安装（D:\Program Files\Epic Games\WargameRedDragon，30,103,040 B，SHA-256 fe70e785…82ecde）只读静态分析：类串 0x196d27c / xref 0x727383 / 属性注册 0x72a490 / 构造器 0x729c10 / RTTI 类型名
- web_search 关键词：TLocalisationDicoResource、DicoToken、LocalisationDicoResource Eugen、IsMapDico DoNotTranslate、Wargame .dic UNITES.csv；未找到本类的社区专文。仅检索到 WARNO 的 LocalisationConstantes/REFTEXT 讨论（不同作品，https://steamcommunity.com/app/1611600/discussions/1/4361243264666828529）与 WGRD 中文汉化项目（https://github.com/NORTHTOWERiota/Wargame-RedDragon-Chinese-Localisation，仅见说明）

---

### 附：28 个完整值（便于复制）

| # | id | DicoToken | FileName |
|---|---|---|---|
| 1 | 115142 | 33693754333 | `GameData:/Localisation/UNITES.csv` |
| 2 | 115143 | 20808250831 | `GameData:/Localisation/INTERFACE_INGAME.csv` |
| 3 | 115144 | 785 | `GameData:/Localisation/BATTLEGROUP.csv` |
| 4 | 115145 | 68202376046554 | `GameData:/Localisation/EVENT_POPUP.csv` |
| 5 | 115146 | 7993241 | `GameData:/Localisation/TUTOS.csv` |
| 6 | 115147 | 54721360508433 | `GameData:/Localisation/BRIEFING.csv` |
| 7 | 115192 | 106333985985380 | `GameData:/Gameplay/Unit/Names/UNITNAMES_CZ.csv` |
| 8 | 115193 | 106333985985564 | `GameData:/Gameplay/Unit/Names/UNITNAMES_FR.csv` |
| 9 | 115194 | 6805375103079388 | `GameData:/Gameplay/Unit/Names/UNITNAMES_GER.csv` |
| 10 | 115195 | 6805375103116886 | `GameData:/Gameplay/Unit/Names/UNITNAMES_POL.csv` |
| 11 | 115196 | 106333985986517 | `GameData:/Gameplay/Unit/Names/UNITNAMES_UK.csv` |
| 12 | 115197 | 106333985986525 | `GameData:/Gameplay/Unit/Names/UNITNAMES_US.csv` |
| 13 | 115198 | 435544006600808284 | `GameData:/Gameplay/Unit/Names/UNITNAMES_USSR.csv` |
| 14 | 115199 | 6805375103062744 | `GameData:/Gameplay/Unit/Names/UNITNAMES_CAN.csv` |
| 15 | 115200 | 6805375103066840 | `GameData:/Gameplay/Unit/Names/UNITNAMES_DAN.csv` |
| 16 | 115201 | 6805375103129679 | `GameData:/Gameplay/Unit/Names/UNITNAMES_SWE.csv` |
| 17 | 115202 | 6805375103108700 | `GameData:/Gameplay/Unit/Names/UNITNAMES_NOR.csv` |
| 18 | 115203 | 106333985986069 | `GameData:/Gameplay/Unit/Names/UNITNAMES_NK.csv` |
| 19 | 115204 | 6805375103125077 | `GameData:/Gameplay/Unit/Names/UNITNAMES_ROK.csv` |
| 20 | 115205 | 6805375103063187 | `GameData:/Gameplay/Unit/Names/UNITNAMES_CHI.csv` |
| 21 | 115206 | 6805375103091418 | `GameData:/Gameplay/Unit/Names/UNITNAMES_JAP.csv` |
| 22 | 115207 | 6805375103055396 | `GameData:/Gameplay/Unit/Names/UNITNAMES_ANZ.csv` |
| 23 | 115208 | 6805375103084118 | `GameData:/Gameplay/Unit/Names/UNITNAMES_HOL.csv` |
| 24 | 115209 | 6805375103088476 | `GameData:/Gameplay/Unit/Names/UNITNAMES_ISR.csv` |
| 25 | 115210 | 6805375103075544 | `GameData:/Gameplay/Unit/Names/UNITNAMES_FIN.csv` |
| 26 | 115211 | 6805375103154129 | `GameData:/Gameplay/Unit/Names/UNITNAMES_YUG.csv` |
| 27 | 115212 | 106333985986379 | `GameData:/Gameplay/Unit/Names/UNITNAMES_SA.csv` |
| 28 | 115213 | 6805375103088523 | `GameData:/Gameplay/Unit/Names/UNITNAMES_ITA.csv` |
