# TWargameDecks — 战争游戏牌组（按任务 / 按阵营取预置牌组的索引单例）

> 深档 JSON：`data/modules/deep/TWargameDecks.json` ｜ batch46 · 2026-12-22 ｜ `status: needs_test`（静态全部复核；未启动游戏）
> 负责：deep-wargamedecks ｜ tree=tree-e9f89db125b1e7f9 · task=deep-375

## 0. 最重要的 10 条

1. **单例，不是表**：`everything.ndfbin` 里只有 1 个 `TWargameDecks` 实例 **#121471**（class index **354**，top=True），EXPR 导出名 **`$/GFX/Everything/WargameDecks`**。RTTI 有 `TWargameDecks@IA@Eugen` 与 `TSingleton<TWargameDecks>`。
2. **只有 2 个属性、2/2 填满**：`DefaultDeckByNation` = MapList[2]（key Int32），`DecksByMission` = MapList[12]（key 16 字节 TGUID）。没有 import、没有 TRAN 字段、没有 unset。
3. **14 条 ObjectReference → 13 个不同 `TWargameNationDeck`**（class 325）：`DefaultDeckByNation` 2 条 + `DecksByMission` 12 条；`Deck_challenge_01` #121332 被两个 GUID 各指一次。全库 **0 条** ObjectReference 入边（RTTI 类型是 TSingleton，按类型取用）。
4. **默认牌组（按阵营）**：`0 → #121447 Deck_US_DEV_TestAuto`（TitleToken→ “Start NATO Deck”，20 行 UL），`1 → #121467 Deck_Allemagne_DEV_TestAuto`（→ “Start Pact Deck”，3 行 UL，含 `[999,999,999,999,999]` 哨兵）。key 是 `TWargameNationalite::Type`（0=BLUFOR/NATO，1=REDFOR/PACT），**不是 23 国国家码**。
5. **任务牌组（按 GUID）**：5 个 O1M（带 `EndOfMissionRules`；UL 9/15/32/56/65）、5 个 Apprentissage（“Tuto 1..5”；UL 1/3/4/5/5）、`challenge_01` ×2（UL 21）。12 个键全是 RFC 4122 **v4** 随机 UUID。
6. **EXE 有真正的运行期消费**：`0xbc7330` 在 `this+0x24`（DecksByMission）按 **16 字节 key** 查表；`0xbc7380` 在 `this+0x1c`（DefaultDeckByNation）按 **32 位 key** 查表。唯一调用链 `0xbb28c0` **先查任务表，返回 0 时按阵营回退默认表**，再用命中的 deck 构造 0x34 字节的 **`TCurrentWargameNationDeck`**（`0xbc1ec0` / `0xbc1f70`，vtable 0x19ba68c → RTTI 0x1ed5a24）。
7. **12 个 GUID 只解出 1 个**：`e0277202-8f3d-4146-b545-3e53b10d9b02` = `mapinfo.ndfbin` #892 `TMapLoadInfo.GUID`（`WG3_CampDyn_TestObjectifTactique`，Root `_2x3_Hwaseong`） = `globals.ndfbin` #50 `TModernWarfareChapterMapInfo.GUID`（TUTO 章包 #49 的唯一章节 **“Reconnaissance training”**） → `Deck_challenge_01 #121332`。
8. **其余 11 个 GUID 当前查无**：在 11 个历史层的全部 NDF（mapinfo / globals / multimap 等）里都没有命中。5 个 O1M deck 的名字可由 `sound/resourcedialogues.ndfbin` 的 DataDir 串还原为 **O1M1_Rideau_de_Fer / O1M2a·O1M2b_Hanovre / O1M3_Allstedt / O1M4_Borna**——这是 **Wargame: European Escalation 的 Operation 1**；因此这 5 个（很可能连同 Tuto 5 个与多余的 challenge 键）是前作沿用的历史数据，而 RD 当前只有 e027 章节能对上。**未用 EE 数据最终证明。**
9. **只是 13/936**：全库 936 个 `TWargameNationDeck` 里只有 13 个被本类引用，正好是全部 13 个有 `TitleToken` 的 deck。914 个 Army General 战斗群（有 `BGTitleToken`）与 9 个 `Deck_IA_*` **不在**这两张表里。与 ShowRoom 的 `TShowRoomNdfDeck` / `TShowRoomDeckRuleManager` / `TDeckConstraints` / `TDeckRulesModifier` 等 **0 条 ObjectReference 边**。
10. **改这里 = 改“进任务时选哪副预置牌组”**，不是改牌组内容（内容在 `TWargameNationDeck.UnitLimitations`）。给某任务挂专用牌组：把该任务的 map GUID（或 chapter GUID）作为 `DecksByMission` 的 16 字节 key，值指向 `TWargameNationDeck`。没有命中就走 `DefaultDeckByNation`。未实机，先备份并走一次性副本。

---

## 1. 类、实例与原始数据

### 1.1 文件/对象

| 项 | 值 |
|---|---|
| 文件 | `data/ndf/everything.ndfbin`（sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`） |
| 全库规模 | 126,019 对象 / 375 类 / 30,258 TOPO |
| 类索引 | **354** = `TWargameDecks` |
| 实例 | **#121471**（唯一），class_id 354，top=True |
| 导出名 | **`$/GFX/Everything/WargameDecks`**（EXPR 有；TOPO 有） |
| 声明属性 | 2：`DecksByMission`（PROP 1931）、`DefaultDeckByNation`（PROP 1930）——原始写入顺序是先 Default 后 ByMission |
| 填充 | 2/2，fill=1.0 |
| import（0x09） | 0 个 —— **E-001 不适用于本类** |

`ndf.py` 原始 dump（Value.text() 对 0x1A key 只显示 bytes）：

```
OBJECT 121471 top True class TWargameDecks
  PROP DefaultDeckByNation type 0x12 (MapList) len 2
     0 KEY 0x02 0  -> (121447, 325)   # Deck_US_DEV_TestAuto
     1 KEY 0x02 1  -> (121467, 325)   # Deck_Allemagne_DEV_TestAuto
  PROP DecksByMission type 0x12 (MapList) len 12
     0 KEY 0x1A 0c835a9607b248f79adffbb3f65bd2d9 -> (121357, 325)
     1 KEY 0x1A 9589e2c3e8464ce28327f8fa0600fa57 -> (121368, 325)
     2 KEY 0x1A dbd71bc3a025413382a559b26b0c713a -> (121383, 325)
     3 KEY 0x1A 1d7d04ebcc974659844eb41c52fd4eae -> (121403, 325)
     4 KEY 0x1A e668548a57c24667a122a215957c3893 -> (121435, 325)
     5 KEY 0x1A ffaccbc28b154aafa375ff0bd68dd79a -> (121342, 325)
     6 KEY 0x1A 6b23760b04f14dc8bb23c4fe926e7351 -> (121343, 325)
     7 KEY 0x1A a9cd4c002b66459e988f24d5a0e46d8c -> (121346, 325)
     8 KEY 0x1A 38030a1dd25d4b42a9c887a713e92821 -> (121349, 325)
     9 KEY 0x1A 0b2f9be382cf4d9880a2cd9cecaf0502 -> (121352, 325)
    10 KEY 0x1A 8ac3012ccfa4414aab19224327eb09ea -> (121332, 325)
    11 KEY 0x1A e02772028f3d4146b5453e53b10d9b02 -> (121332, 325)
```

* 所有 value 的第二 word 都是 **325**（`TWargameNationDeck` 的 class index）。
* `0x1A` 是 16 字节通用值。本类的 key RTTI 是 **`TGUID`**（`TFastHashMap<TGUID, refptr<TWargameNationDeck>>`）；`core/schema_reference.py` 把它泛称为 “DescriptorId(u64)” 是误导（那个标签对本类的键不适用）。
* 12 个 key 的 16 字节与字符串 UUID 同序（`uuid.UUID(bytes=...)` 直接可格式化；**未**做微软 GUID 混合端序）。
* `TWargameDecks` 无 ObjectReference 入边：遍历 126,019 个对象所有属性（含 List/MapList/Map 递归）为 **0**。
* 本对象无任何引用者，必须通过类/导出名在编辑器中定位；在 `/unit` 的 T-34 对象页不可达（T-34 #19914 的 OREF 闭包不含本类，也不含这 13 个 deck）。

### 1.2 RTTI / EXE 结构证型

| 证据 | 内容 |
|---|---|
| `re_rtti.txt` L8058–8059 | `TWargameDecks@IA@Eugen`；`TSingleton<TWargameDecks>` |
| `re_rtti.txt` L8047–8050 | `TFastHashMap<TWargameNationalite::Type, refptr<TWargameNationDeck>>` 与 `TFastHashMap<TGUID, refptr<TWargameNationDeck>>` 的 property traits |
| `re_rtti.txt` L8092–8093 | 两个 `TPropertyFastAndDumbReadWriteField<...>` 字段 trait（分别对应两张 map） |
| 字段名串 | `TWargameDecks` VA `0x19baf90`；`DefaultDeckByNation` VA `0x19bafd8`；`DecksByMission` VA `0x19bafec`（file = VA − 0x400C00） |
| 注册 `0xbca740` | `mov esi,[0x204bb04]`（单例全局）；`push 0x1c`（+字段名 DefaultDeckByNation）→ 工厂 `0xbbebf0`；`push 0x24`（+DecksByMission）→ 工厂 `0xbbe9f0`；每个再 `push eax; call 0x5658a0` 挂到对象 → 字段偏移 **+0x1c**、**+0x24** |
| 构造 `0xbc9400` | `new(0x2c)`；`[0x204bb04]=obj`、`[0x204ba14]=obj`；`[+0x1c..+0x28]=0`；vtable `0x19ba658`（COL→类名 `0x1ed59b4` = TWargameDecks） |
| getter `0xbcd700` | `mov eax,[0x204bb04]; ret`；函数指针在 `.rdata` 0x15b9a60 的 singleton 表里（唯一引用） |

---

## 2. 字段详解（全部 2 个）

### 2.1 `DefaultDeckByNation` — 默认牌组（按阵营回退）

| 项 | 内容 |
|---|---|
| 类型 | `MapList[2]`（NDF 0x12）；key = Int32（NDF 0x02，`TWargameNationalite::Type`），value = ObjectReference（`(id, 325)`） |
| 含义 | `DecksByMission` 未命中时的**回退**：按阵营（0=BLUFOR/NATO、1=REDFOR/PACT）给出默认 `TWargameNationDeck` |
| 典型值 | 0 → **#121447** `Deck_US_DEV_TestAuto`，TitleToken 62489180365528 → maps.dic **“Start NATO Deck”**，20 行 UL（FOB_OTAN、ATGM_Dragon、Leopard 1A4、M1_Abrams、M3_Bradley、A-10 等）<br>1 → **#121467** `Deck_Allemagne_DEV_TestAuto`，TitleToken 62489180549982 → **“Start Pact Deck”**，3 行 UL（#121468 PZRK_Strela_2 `[999,999,999,999,999]`，Transporter #18750；Su-25 `[6,0,0,0,0]`；Su-27 `[6,0,0,0,0]`） |
| 证据 | NDF 原值；RTTI `W4Type<TWargameNationalite>`；EXE `0xbc7380` 与回退调用 `0xbb2a4c` |
| 改法 | 改 value 的目标 id（第二 word 保持 325）；不要写国家码/字符串；要换内容先按 TWargameNationDeck §F 克隆并 EXPORT |

> 两个 deck 都叫 `*_DEV_TestAuto`（DEV 测试），且 `[1]` 有一行 999 哨兵——**不要把这两个当“标准初始牌组”的规范样板**；但它们是原版默认回退值。
> `schema_reference.json` 的自动释义 “默认牌组国家” 不准确：key 是 side 枚举（0/1），不是 23 国国家表。

### 2.2 `DecksByMission` — 任务专用牌组（按 TGUID 覆盖）

| 项 | 内容 |
|---|---|
| 类型 | `MapList[12]`；key = **16 字节 TGUID**（NDF 0x1A；RTTI `TGUID`），value = ObjectReference（`(id, 325)`） |
| 含义 | 任务 GUID → 该任务使用的预置牌组；EXE `0xbc7330` 在 `this+0x24` 按 16 字节 key 查表，命中就用，未命中回退到 `DefaultDeckByNation[阵营]` |
| 典型值 | 12 键 → 11 个不同 deck（见 §3 表）；全部为 class 325；全部 top+EXPR；全部 RFC4122 v4 |
| 改法 | 见 §6：key 写任务 GUID 的 16 字节（不要写字符串），value 写 TWargameNationDeck id + 325；不要按 value 去重（challenge_01 两次） |

---

## 3. 12 个任务 GUID 与对应 deck

| # | GUID（字符串） | 目标 id / 导出名 | 标题（TitleToken→dic） | UL | EOM | 备注 |
|---:|---|---|---|---:|---|---|
| 0 | `0c835a96-07b2-48f7-9adf-fbb3f65bd2d9` | 121357 `/Deck_O1M1` | ?（419808747316056214，全 .dic 无） | 9 | 121367 | O1M1_Rideau_de_Fer（EE Operation 1） |
| 1 | `9589e2c3-e846-4ce2-8327-f8fa0600fa57` | 121368 `/Deck_O1M2a` | ?（419808747316056278） | 15 | 121382 | O1M2a_Hanovre |
| 2 | `dbd71bc3-a025-4133-82a5-59b26b0c713a` | 121383 `/Deck_O1M2b` | ?（419808747316056342） | 32 | 121402 | O1M2b_Hanovre |
| 3 | `1d7d04eb-cc97-4659-844e-b41c52fd4eae` | 121403 `/Deck_O1M3` | ?（419808747316056406） | 56 | 121434 | O1M3_Allstedt |
| 4 | `e668548a-57c2-4667-a122-a215957c3893` | 121435 `/Deck_O1M4` | ?（419808747316056470） | 65 | 121446 | O1M4_Borna |
| 5 | `ffaccbc2-8b15-4aaf-a375-ff0bd68dd79a` | 121342 `/Deck_Apprentissage_01` | Tuto 1（99684979724354） | 1 | — | 仅 M1A1_Abrams [16,0,0,0,0] |
| 6 | `6b23760b-04f1-4dc8-bb23-c4fe926e7351` | 121343 `/Deck_Apprentissage_02` | Tuto 2（99684979724355） | 3 | — | |
| 7 | `a9cd4c00-2b66-459e-988f-24d5a0e46d8c` | 121346 `/Deck_Apprentissage_03` | Tuto 3（99684979724356） | 4 | — | |
| 8 | `38030a1d-d25d-4b42-a9c8-87a713e92821` | 121349 `/Deck_Apprentissage_04` | Tuto 4（99684979724357） | 5 | — | |
| 9 | `0b2f9be3-82cf-4d98-80a2-cd9cecaf0502` | 121352 `/Deck_Apprentissage_05` | Tuto 5（99684979724358） | 5 | — | |
| 10 | `8ac3012c-cfa4-414a-ab19-224327eb09ea` | 121332 `/Deck_challenge_01` | Challenge 01（60308618367042） | 21 | — | **未解**；当前数据查不到 |
| 11 | `e0277202-8f3d-4146-b545-3e53b10d9b02` | 121332 `/Deck_challenge_01` | 同上 | 21 | — | **解出**：mapinfo TMapLoadInfo / globals TModernWarfareChapterMapInfo，见 §4 |

> 注：表里 Apprentissage 05 的 GUID 用连字符写为 `0b2f9be3-82cf-4d98-80a2-cd9cecaf0502`（原始 hex `0b2f9be382cf4d9880a2cd9cecaf0502`）。上表只需按原始 16 字节理解。

**v4 检查**：12 个 key 的第三组首字符都是 `4`，第四组首字符都在 `8/9/a/b`（variant 10xx）——是随机 UUID，不是名字 hash。对 `Deck_*`、`Tuto`、`O1M` 等做 MD5 均不匹配。

### 3.1 解出的那一个：`e027…`

```
DecksByMission[11]
  key  e0277202-8f3d-4146-b545-3e53b10d9b02   (16 B, TGUID)
  val  (121332, 325)  -> TWargameNationDeck /Deck_challenge_01  “Challenge 01”

pc/ndf/patchable/mapinfo.ndfbin  #892 TMapLoadInfo
  GUID              = e0277202-8f3d-4146-b545-3e53b10d9b02
  Name / Path       = WG3_CampDyn_TestObjectifTactique
  RootDatapackName  = _2x3_Hwaseong       (复用 Hwaseong 地图的数据包)
  MapTypeMask       = 1      BakeThisMap = True     ClusterLoads = MapList[2]

pc/ndf/patchable/misc/globals.ndfbin  #50 TModernWarfareChapterMapInfo
  GUID              = e0277202-8f3d-4146-b545-3e53b10d9b02
  Name              = 6559511676813514   -> us .dic “Script”
  Description       = 419808747316064910 -> “Test de script”
  MissionType       = 1   Difficulty = 3
  TitleToken        = 555281885137358915 -> us .dic “Reconnaissance training”
  MainTextToken     = 552524309974896707 -> 以 “Yakima Training Center, Fort Lewis, Washington / Date: February 22, 1985 …” 开头的英文任务简报
  ObjectivesToken   = 461546319846199363 -> “Your objective is to destroy all the command vehicles of the red force on BRAVO, ALPHA, CHARLIE.”
  （父）TChapterPack #49: Description=104071 -> us .dic “TUTO”; ChapterList=[#50]; PackGUID=6a8c0138b7f34555a964a9809e21fc3d
  （祖父）TChapterPackManager #48: ChapterPackList=[#49]; PackMode=1（TRAN）
```

也就是说：**当前数据里唯一的教程章包 TUTO → 唯一章节 “Reconnaissance training” → GUID e027… → DecksByMission → Deck_challenge_01 #121332**。这是本类在当前数据中唯一能被复算的“任务牌组”绑定。decks 名叫 “Challenge 01” 却挂在 TUTO 章，是否历史遗留，见 open questions。

### 3.2 其余 11 个 GUID 的现状

* 扫描范围：11 个历史层（`data/orig/_ndfL_*.orig` 与当前 overlay；每层 `NDF_Win.dat` 2,664 个文件）+ `pc/python` / `map/scenario` / `pc/localisation`，共 8,594 个文件，含 zlib 解压后的 NDF 正文。
* 12 个 GUID 的原始 16 字节、连字符文本、字节反转、GUID 混合端序、32 位分块——**除 e027 外 0 命中**。
* e027 在 everything 之外仅出现在：`pc/ndf/{nonpatchable,patchable}/mapinfo.ndfbin`、`pc/ndf/patchable/misc/globals.ndfbin`（以及 everything 自己）。
* 当前 `TMapLoadInfo` 共 **301** 条，名称含 5 个 `WG3_CampDyn_*` 战役 + 很多 `WG3_CampDynTactic_*` + 标准地图 + `Test_*`/`Tech:*` 等，**没有** O1M、Tuto、Apprentissage 的条目；`TModernWarfareChapterMapInfo` 全库只有 **1** 条（就是 e027 那个）。当前 `map/scenario` 271 个目录、`Maps/PC` 46 个 .dat 里也没有 O1M/Tuto 地图。
* 5 个 O1M deck 对应的任务名来自 `pc/ndf/patchable/sound/resourcedialogues.ndfbin` 的字符串：`O1M1_Rideau_de_Fer`、`O1M2_Hanovre`（其 `O1M2a_*` 音效）、`O1M2b_Hanovre`、`O1M3_Allstedt`、`O1M4_Borna`；同一文件还有 `O2M1_Gdansk` … `O4M4_Volkel` 的完整 4×4 序列。这与 **Wargame: European Escalation 的 4 个单人 “opérations”** 对得上（社区：SteamDB depot 58662 的 `Maps/PC/W_O1M1_Rideau_de_Fer_v11.dat` 等文件；法语维基：单人分四个 opérations；jeuxvideo 帖：第一关 Rideau de Fer 属 “opération Brüder Gegen Brüder”）。**推测：本类多数条目是 EE 时代的数据被 RD 沿用；5 个 O1M 与 5 个 Tuto 可能永不再命中，只有 e027 对应 RD 当前唯一 TUTO 章节。**
* 5 个 O1M 的 TitleToken（419808747316056214/278/342/406/470）在全部 4,230 个 .dic 都无条目——即便在 EE 里也别指望用 TitleToken 显示。

> 本轮的路径解析方法：NDF 的 `EXPR` 树按 `(token, oid, childCount)` 读；`0x07`/`0x1C` 的字符串从 `n.strings` 取；LocalisationHash 用 `TRAD` 表（`u64 hash, u32 off, u32 len(u16)` + utf-16le），见 `core/schema_audit.py`。`.dic` 并非 NDF，要 `game_data.GameData().read_path('pc\\localisation\\us\\localisation\\maps.dic')` 之类直接读。

---

## 4. EXE 运行期：两张表怎么被查

（全部为只读静态反汇编/capstone；未在游戏中验证调用时机。）

### 4.1 两个查表函数

* **`0xbc7380` — 默认表（`this+0x1c` = DefaultDeckByNation）**
  * 首指令 `test dword ptr [ecx+0x1c], 0x7ffffff`；空表直接返回 0。
  * 取 4 字节参数 `key`，做 32 位整数 hash（顺序见 `0xbc738f`–`0xbc73bb`）：
    `h = ((key ^ 0xdeadbeef) + (key << 4)); h ^= h >>> 10; h += h >>> 24; h *= 0x81; edi = h ^ (h >>> 13)`，然后 `call 0x4dc630` 查 `TFastHashMap`。
  * 命中后取 entry 的 value/refptr 返回（`mov eax,[esp+8]; … mov eax,[eax+4]`）；否则 0。`ret 4`。
* **`0xbc7330` — 任务表（`this+0x24` = DecksByMission）**
  * `test dword ptr [ecx+0x24], 0x7ffffff`；空表返回 0。
  * 参数 16 字节（`ret 0x10`）；先 `call 0x524e80` 做 GUID 的 hash，再 `call 0x948c30` 查表；成功取 `entry+0x10` 处的指针并解引用 → `TWargameNationDeck`，否则 0。

### 4.2 唯一调用链与优先级

`0xbb28c0` 函数（被 `0xbba120` 调用）：

```
lea eax,[ebp-0x2c]             ; 16 字节 GUID (当前任务的)
... copy to stack ...
mov ecx,[0x204ba14]            ; TWargameDecks 实例
call 0xbc7330                  ; = GetDeckByMission(guid)
mov [ebp-0x44],eax
test eax,eax
je  fallback
  ; hit：new 0x34 → call 0xbc1ec0(this, deck, guid…) → TCurrentWargameNationDeck
fallback:
  mov ecx,[edi+0x64]
  call 0xb7ef40                ; 取一个 int（按字段类型推断是阵营枚举）
  push eax
  mov ecx,[0x204ba14]
  call 0xbc7380                ; = GetDefaultDeckByNation(nation)
  ; new 0x34 → call 0xbc1f70(this, deck, int, -2) → TCurrentWargameNationDeck
```

* 命中分支构造的 `TCurrentWargameNationDeck`（0x34 字节；vtable 0x19ba68c 的 RTTI 指向 0x1ed5a24 = `TCurrentWargameNationDeck`）携带 GUID 参数。
* 回退分支构造的同类对象携带 `nation` int 与 `-2`（两个构造 `0xbc1ec0` / `0xbc1f70`）。
* 这给出**语义顺序**的硬证据：**`DecksByMission` 是任务级覆盖，`DefaultDeckByNation` 是未命中时的阵营默认**。两者都不是“可选奖励/规则”，也不是 ShowRoom 合法性表。
* 触发时机（主菜单/教程开始/战役加载）没有断点验证；只说“存在这个调用方”。调用链上层：`0xbb28c0 ← 0xbba120 ← 0xa5d220`（`0xa5d220` 的地址出现在 .rdata 0x19b2634 的表中），未再往上层追、未下断点。

### 4.3 字段偏移总览

| 偏移 | 字段 | 读法 |
|---|---|---|
| this+0x1c | DefaultDeckByNation | `0xbc7380` 32 位 key 查表，`ret 4` |
| this+0x24 | DecksByMission | `0xbc7330` 16 字节 key 查表，`ret 0x10` |

对象大小 0x2c（构造 `new(0x2c)`）。两字段在构造里被清零（`[edi+0x1c..0x28]=0`）。

---

## 5. 与其它 “Deck” 类的关系、边界

| 类 | 关系 | 说明 |
|---|---|---|
| **TWargameNationDeck**（936） | 本类**唯一**出边 | 14 条 OREF → 13 个；详见其深档（UnitLimitations、TitleToken、EOM） |
| TWargameDeckEndOfMissionRules | 2 跳（经 5 个 O1M deck.EndOfMissionRules） | 不是本类直接出边 |
| TLimitationPerUnit / TUniteAuSolDescriptor / TUniteDescriptor | 2–3 跳 | 牌组内容；本类不管 |
| **TCurrentWargameNationDeck** | 运行时桥 | 0x34 字节；由本类查表结果构造；未深析 |
| TShowRoomNdfDeck / TShowRoomNdfDeckPack / TShowRoomNdfDeckManager | **0 条对象边** | 6 副 ShowRoom 预置牌组系统，另一套 |
| TShowRoomDeckRuleManager / TDeckConstraints / TDeckRulesModifier / TDeckAttributes / TShowRoomDeckSerializer / TUIWargameDeckConstraintManager | **0 条对象边** | 玩家军械库合法性/奖励/编码表，另一套 |
| TTeamDeckModuleDescriptor | 0 条对象边 | 经典对战 team 模板 |
| **TMapLoadInfo** | 无 OREF；GUID 相同 | `.GUID` 字段 16 字节；当前 301 条中 e027 命中 |
| **TModernWarfareChapterMapInfo** | 无 OREF；GUID 相同 | 当前只有 #50（e027）；属于 TChapterPack #49 “TUTO” |
| TChapterPackManager / TChapterPack | 无 OREF | 仅包含 #49 → #50；与 GUID 链间接相关 |
| TChallengePackManager / TChallengePack | 无 OREF | PackGUID=be5e…；该类没有 ChapterList，和 12 键无直接关系 |

> **场景字符串 vs 本类**：`TBattleGroupUnitListWargameModuleDescriptor.Deck` 等场景字段以字符串 `Deck_<name>` 引用 936 个 `TWargameNationDeck`（6 个 campdyn ndfscripting 里 685 个不同名），与本类的 13 个对象引用是两套入口。`TWargameDecks` 不是 Army General 战斗群的总表。

---

## 6. 怎么用 / 怎么改

### 6.1 先确认你改的是哪一层

| 目标 | 应改 |
|---|---|
| 某任务的**开局预置牌组**换成另一副 | 本类 `DecksByMission[任务 GUID] = TWargameNationDeck id`（或 `DefaultDeckByNation[阵营]`） |
| 某副预置牌组的**单位/数量/运输** | `TWargameNationDeck.UnitLimitations → TLimitationPerUnit`（不要改这里） |
| 玩家军械库组牌的**规则/槽位/奖励** | `TShowRoomDeckRuleManager` / `TDeckRulesModifier`；`TDeckConstraints`（不要改这里） |
| 展示厅 6 副预置牌组的列表 | `TShowRoomNdfDeckManager.DecksByNation`（不要改这里） |
| Army General 中的**战斗群按名查找** | 场景 NDF 的 `Deck_*` 字符串 + 936 个 `TWargameNationDeck` 的 EXPR（不要改这里） |

### 6.2 改法（数据级）

1. **备份** `everything.ndfbin`（及 `data/orig`、层级 overlay 依项目流程）。
2. 打开对象 **#121471**（类 `TWargameDecks`，唯一实例；导出名 `$/GFX/Everything/WargameDecks`）。
3. **默认牌组**：编辑 `DefaultDeckByNation` 的 value：
   * key 必须保持 Int32 `0`（BLUFOR/NATO）或 `1`（REDFOR/PACT）；
   * value 改为目标 `TWargameNationDeck` 的 `(id, 325)`。
4. **任务牌组**：编辑 `DecksByMission`：
   * 已有任务：改该 16 字节 key 对应的 value 即可；
   * 新任务：从 `pc/ndf/patchable/mapinfo.ndfbin` 的 `TMapLoadInfo.GUID`（或 `pc/ndf/patchable/misc/globals.ndfbin` 的 `TModernWarfareChapterMapInfo.GUID`）读 16 字节 GUID 作为 key；value=(TWargameNationDeck id, 325)；
   * 删 key：删掉该键值对，并把 MapList 的 count 从 12 改小；引擎会走 Default。
5. **新增/克隆 deck**：按 `TWargameNationDeck` 深档 §F：
   * clone 一个 `TWargameNationDeck` → 新对象 id（没有 DescriptorId 要换）；
   * 给它新的 EXPR 导出 `$/GFX/Everything/Deck_<new>`，并放入 TOPO；
   * 把本类 value 指过去；
   * 改单位：在克隆的 `UnitLimitations` 里增删 `TLimitationPerUnit`（共享行先 clone）。
6. **不要**直接改 `TShowRoom*`/`TDeckConstraints` 来达到以上目的——它们与本类无关。
7. **校验**：重新读 everything：`TWargameDecks` 仍 1 个实例；`DefaultDeckByNation` 2 项；`DecksByMission` 项数符合预期；所有 value 第二 word=325；目标 deck 存在且 top/EXPR 正常。
8. 实机验证（见 §8）。未实机前不要把改动称为“生效”。

### 6.3 伪代码：给任务挂一个已存在 deck

```
n = ndf.load(everything.ndfbin)
decks = n.objects[121471]  # TWargameDecks
# 假定目标 deck_id = 121357 (TWargameNationDeck)
# 小改 MapList：在 n 的 MapList 值里 append (TGUID(bytes), OREF(deck_id, 325))
# 然后重序列化整个 everything（或用项目现有 ndf_edit/table_editor 的 set/add 路径）
```

**注意**：`ndf.py` 的 reader 是只读的；写回请用项目的 `core/ndf_edit.py` / `ndf_build.py` 或表编辑器；直接改字节需要处理 `MapList` 的长度、值类型与 OREF 第二 word=325。`0x1A` 的 16 字节 key 在 UI 工具里可能没有专用编辑器（未验证）；必要时写一次性脚本在一次性副本上做。**不要**用 `set_scalar` 硬写 16 字节。

---

## 7. 坑

1. **只有 1 个实例**（#121471），别把它当 936 个 deck 的“表”；只有 13 个 deck 被它引用，正好是 13 个有 TitleToken 的 deck。
2. **两种 key 类型不能互换**：`DefaultDeckByNation` 是 Int32 0/1（`TWargameNationalite`，side），`DecksByMission` 是 16 字节 TGUID；不要填国家码或字符串。
3. **0x1A ≠ DescriptorId(u64)**：core 工具把它标成 `DescriptorId(u64)`，但占 16 字节；本类键 RTTI 是 `TGUID`，且原始字节是标准 UUID 字节序。别当 8 字节 hash 截断/解析。
4. **11/12 GUID 当前查无**：不要假设 12 个都能在当前 RD 里命中；只有 e027（Reconnaissance training / TUTO）当前能扯上。O1M/Tuto 的 5+5 个键很可能是 EE 遗留。
5. **challenge_01 被两个 GUID 引用**（8ac3… 与 e027…），入度 2；别去重。
6. **DefaultDeckByNation 的 deck 是 DEV 测试牌组**：`Deck_US_DEV_TestAuto`/`Deck_Allemagne_DEV_TestAuto`，其中一个有 999×5 哨兵。改它们会影响无任务覆盖时的默认开局（如果回退逻辑实机生效）。
7. **内容与选择分离**：本类只有两张 map；不要在这里找单位/经验/运输字段；去 TWargameNationDeck / TLimitationPerUnit。
8. **与 ShowRoom 零边**：不要用 TShowRoomDeckRuleManager、TDeckConstraints、TDeckRulesModifier、TShowRoomNdfDeck* 来改本类。
9. **EXPR 导出名不是对象引用**：本类靠 TSingleton / 类型取用；但 13 个 deck 的身份是 `$/GFX/Everything/Deck_*`，克隆 deck 要补 EXPR；本类 #121471 自身也有 EXPR `$/GFX/Everything/WargameDecks`（是否被按名使用未知）。
10. **无 import**：0 个 0x09/0xAAAAAAAA 字段；E-001 的 TRAN/IMPR 误读不适用于本类。
11. **写回工具**：`ndf.py` 只读；`schema_reference` 的 `DescriptorId` 标签可能误导；`0x1A` MapList key 的编辑器未验证；动前备份。
12. **T-34 不在任何 deck**：不要把 T-34 当样本；对象页也到不了本类（直接按类/导出名打开）。
13. **O1M 5 个 TitleToken 全是悬空**：在 4,230 个 .dic 都查不到；不要以为它们会在 UI 显示名字。
14. **不要拿 `DefaultDeckByNation` 当 `TDeckAttributes.MapFactionToCountry` 一类的国家表**：它是 `TWargameNationalite` side 枚举（0/1）。

---

## 8. 实验规格（全部 not_run，由 lead 统一测试通道执行）

| id | 实验 | 判读 |
|---|---|---|
| WGD-T1 | 改 `DefaultDeckByNation[1]` 指到可辨识 deck；进一个无任务覆盖的模式 | 初始 deck 变化 → 回退链路实机生效；不变 → 可能另有缓存/入口 |
| WGD-T2 | 把 e027→#121332 的 value 改指另一 deck；进教程 “Reconnaissance training” | 初始 deck 改变 → GUID 查找在教程生效 |
| WGD-T3 | 选一个 mapinfo 的非 e027 GUID 加入 `DecksByMission`；进该图遭遇战 | 变 → key=TMapLoadInfo GUID；不变 → 可能键是 chapter GUID 或仅特定模式 |
| WGD-T4 | 删除 `DefaultDeckByNation[1]` 后进 PACT 无覆盖模式 | 崩溃/无牌组 → 硬依赖；仍出 → 另有兜底 |
| WGD-T5 | 删 e027 条目 / 删一个未解旧 GUID | 前者回退默认→ e027 生效；后者无变化→旧 GUID 不被读 |
| WGD-T6 | 找 O1M 地图（RD 或 EE）能否进入并验证 5 个旧 GUID | 当前 RD 无 O1M 文件/mapinfo → 先验不可达 |
| WGD-T7 | 改/删 #121471 的 EXPR 名 | 单例按类型取用 → 应不影响；若失败则按名依赖被证实 |
| WGD-T8 | 改 ShowRoom/TDeckConstraints 字段看本类是否受影响 | 应无影响（0 边） |

> 另有静态回归（不属于 tests，已执行）：JSON 里的 12 条 GUID→target、2 条默认→target、14 条边→13 targets、0 入边，均可由 §12 脚本复算。

---

## 9. 未知项

1. 11 个未解 GUID 的 mission/章节名（是否只存在 EE 数据；EE 的 mapinfo/globals 未取）。
2. `DecksByMission` 键到底是 map GUID 还是 chapter GUID（e027 两者同时相等；需只改其中一个做实验）。
3. 触发 `0xbb28c0` 的真实时机/模式（未下断点/未实机）。
4. `TCurrentWargameNationDeck` 的 0x34 布局与它是否缓存/拷贝 deck。
5. `challenge_01` 双 GUID 的由来；TUTO 章为何指向 “Challenge 01”。
6. 5 个 O1M TitleToken 无 .dic 条目；O1M 的显示名。
7. `0xbb2a4c` 的 int 是否必为 0/1 side 枚举（来自 0xb7ef40，读 [edi+0x64]）。
8. 本类是否也影响 Army General / 联机，还是只服务单人教程/旧模式。
9. `$/GFX/Everything/WargameDecks` 导出名是否被运行期按名使用。
10. EE 原始 `TWargameDecks` 是否键更多、能否补全 11 个 GUID。

---

## 10. 来源 / 证据索引

* **数据**：`data/ndf/everything.ndfbin`（#121471）；`pc/ndf/patchable/mapinfo.ndfbin`（#892）；`pc/ndf/patchable/misc/globals.ndfbin`（#48/#49/#50）；`pc/ndf/patchable/sound/resourcedialogues.ndfbin`；`data/reports/schema_reference.json`（TWargameDecks: objects 1，2 props）；`data/schema/unit_schema/class_schema_all.json`；`docs/UNIT_SCHEMA.md` L616。
* **前序深档**：`docs/modules/deep/TWargameNationDeck.md`、`TWargameDeckEndOfMissionRules.md`、`TShowRoomNdfDeck*.md`、`TShowRoomDeckRuleManager.md`、`TShowRoomDeckSerializer.md`、`TDeckConstraints.md`、`TDeckRulesModifier.md`、`TShowRoomNdfDeckManager.md` L117/L169。
* **RTTI/反汇编**：`archive/shelved/reverse_engineering/re_rtti.txt` L8047–8050/8058–8059/8092–8093；`re_xrefs.pkl`（字段名 VA 0x19bafd8/0x19bafec 的 push 引用 12363595/12363620）；`data/orig/WarGame3.exe.orig`（0xbca740 注册、0xbc9400 构造、0xbc7330/0xbc7380 查表、0xbb28c0 调用链；capstone 5.0.7 复核）。
* **格式**：`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`core/ndf.py`；`core/schema_audit.py` 的 `read_dic`/`load_dic_index`（TRAD）。
* **社区/网络**：

  * SteamDB（Wargame: European Escalation depot 58662 文件列表，`Maps/PC/W_O1M1_Rideau_de_Fer_v11.dat` 等）：<https://steamdb.info/depot/58662/history/?changeid=2221203>、<https://steamdb.info/depot/58662/manifests/>
  * 法语维基 Wargame: European Escalation（单人四个 opérations）：<https://fr.wikipedia.org/wiki/Wargame_:_European_Escalation>
  * jeuxvideo 论坛（第一关 Rideau de Fer，opération Brüder gegen Brüder）：<https://www.jeuxvideo.com/forums/42-26418-65678871-1-0-1-0-wargame-european-escalation-yt.htm>
  * 以 12 个 GUID 文本、O1M、TWargameDecks/DecksByMission 关键词做 web 检索：未找到公开的 GUID→mission 数据表（只有 EE 地图/战役旁证）。
* **E-001**：本类无 0x09+0xAAAAAAAA 字段、无 TRAN 引用；不受影响。

---

## 11. 对旧档的更正

1. `TWargameNationDeck` 深档 open_questions 的 “12 GUID 各对应哪个任务” → 本轮解出 1 个：**e027… = mapinfo TMapLoadInfo `WG3_CampDyn_TestObjectifTactique` / globals TModernWarfareChapterMapInfo #50 “Reconnaissance training”（TUTO 章包）→ Deck_challenge_01**；并提供了 5 个 O1M deck 的 EE 任务名来源。
2. 旧档未列 #121471 自身的 EXPR 名；本轮补：`$/GFX/Everything/WargameDecks`（在 EXPR + TOPO）。
3. 旧档把 16 字节键称 “T_HASH”；RTTI 证为 `TGUID`。`0x1A` 只是通用 16 字节值类型（同类型也用于 `TMapLoadInfo.GUID`、`TModernWarfareChapterMapInfo.GUID`，以及 `TModularUnitDescriptor.DescriptorId` 等）。
4. 旧档 “TWargameDecks 是唯一 NDF 入边、14 条→13 个 deck” 本轮复核一致。
5. 新增 EXE 证据：本类不是“只有形状像”的字段，而有专门查表函数与“任务优先→阵营回退”的调用链（§4）。

---

## 12. 复现

```python
import sys, struct, uuid, json
sys.path.insert(0, r'core')
import ndf
n = ndf.load(r'data\ndf\everything.ndfbin')
pn = {p.id: p.name for p in n.properties}
obj = n.objects[121471]
d = {pn[p]: v for p, v in obj.props}
print(obj.class_id, n.classes[obj.class_id], obj.top, n.classes)      # 354 TWargameDecks True
for k, v in d['DefaultDeckByNation'].items:
    print(k.value, v.value)
for k, v in d['DecksByMission'].items:
    print(str(uuid.UUID(bytes=bytes.fromhex(k.value.hex()))), v.value)
# 全库入边：遍历 props 递归 List/MapList/Map，统计 0xBBBBBBBB 的 value[0]
```

EXE 地址换算：`.text` / `.rdata` 均 **VA = file + 0x400C00**。`re_rtti.txt` 的地址是字符串 VA（+8 即 MSVC TypeDescriptor 名）。`0xbca740`（注册）、`0xbc9400`（构造）、`0xbc7330`/`0xbc7380`（查表）、`0xbb28c0`（调用）可逐条在 capstone 里复算；本轮所有数字（#121471、14/13、12/2、13/936、301/1 等）均来自上述脚本与文件。

---

**档案作者**：deep-wargamedecks ｜ **最后更新**：2026-12-22 ｜ **状态**：needs_test（未实机）
