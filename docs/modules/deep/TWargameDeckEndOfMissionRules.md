# TWargameDeckEndOfMissionRules · 战争游戏牌组结束的任务规则

> 数据：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象 / 1,996 属性）全量只读重算；本类 **5** 个实例、**2** 个声明属性。
> 状态：**`needs_test`**；置信度：**确定**（结构/计数/取值/引用/全库扫描 = 本轮实测；运行时语义见 §9，tests 全 `not_run`，本子 Agent 未启动游戏）。
> 配套：[JSON 档案](../../../data/modules/deep/TWargameDeckEndOfMissionRules.json)（2 个 `key_fields` 覆盖全部声明属性；另含 `stats.per_rule` / `stats.eom_vs_deck` / `stats.target_units`）。
> 记号：`#数字` = NDF object id；`→` = ObjectReference；`UL` = UnitLimitations；`EOM` = EndOfMissionRules。

## 0. 一句话结论

**`TWargameDeckEndOfMissionRules` 是只挂在 5 个 O1M 任务牌组上的小型「任务结束规则」对象**：`TransportsNotToSave` 是 1–6 个不保存运输的清单（去重 6 种），`ComboToRebuild` 是 2–9 条 **步兵→其运输** 的 MapList（去重 8 种配对）。5 个对象与 5 个 O1M 牌组一一对应、互不共享；其中 3 个（#121402/#121434/#121446）内容逐项相同。全类引用 85 条（21 条运输列表 + 32 对/64 条端点）全部指向 `TUniteAuSolDescriptor`，去重只涉及 14 个单位。**字段名 + 数据强推断：任务结束时这些运输不存入存续名单，再按 `ComboToRebuild` 的步兵→运输配对重建；不是单位升级表。运行时未实测。**

**最重要的 10 条**

1. **5 个实例 / 2 个声明属性**，与 `schema_reference.json` 完全一致：`ComboToRebuild` 5/5 有值、`TransportsNotToSave` 5/5 有值（`fill=1.0`）。class index 353，属性 id 1928/1929。
2. **没有名字**：5 个对象全部 `top=False`、EXPR 命中 0、没有 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId` / 导出名。唯一身份是对象 id；唯一入口是 `TWargameNationDeck.EndOfMissionRules`（5 条，入边各 1）。
3. **1:1 独占**：`Deck_O1M1 #121357→#121367`、`O1M2a #121368→#121382`、`O1M2b #121383→#121402`、`O1M3 #121403→#121434`、`O1M4 #121435→#121446`。5 个对象互不共享；内容相同的三个也是不同对象。
4. **`TransportsNotToSave`**：List，长度 1/2/6/6/6（总 21，6 个不同）。6 个目标全是运输：M113A1G #19356、FV603 SARACEN #19018、MARDER 1 #19521、MARDER 1A1 #19522、Dornier 205 #20366、Lynx AH.1 #20400；全部带 `TTransporterModuleDescriptor.Categories=['infanterie']`。
5. **`ComboToRebuild`**：MapList，2/3/9/9/9 条（总 32 对 = 64 条端点）。**key = 步兵（8 个），value = 运输（5 个）**，如 `JAGER #19164→M113A1G #19356`、`SAS #19788→Lynx AH.1 #20400`；不是“旧单位→新单位”。8 个 key 全是 `UnitMovingType=1` 且可运输（infanterie+barge）；5 个 value 全是 `TTransporterModuleDescriptor`（infanterie）。
6. **语义的最强数据证据**：大规则 9/9 条 pair 都能在 `Deck_O1M2b` 的 `TLimitationPerUnit` 里找到同一 `(Descriptor, Transporter)` 行；O1M2b / O1M3 的 **distinct Transporter 集合（6 个）= EOM 的 TransportsNotToSave 集合（6/6）**。但反过来不完全吻合（见第 7 条）。
7. **规则 ≠ 当前牌组运输表的机械镜像**：O1M1 牌组 0 个 Transporter 行而规则已有 M113A1G；O1M2a 牌组只有 M113A1G，规则多出 FV603 SARACEN；O1M4 牌组有 7 种运输（多 AMX-10P #18666）而规则只有 6 种；O1M2b/O1M3 的 `PANZERGRENADIERE→MARDER 1A1` 行不在这两个规则里。
8. **内容递增 + 三份重复**：`121367 ⊂ 121382 ⊂ 121402`（运输列表与 pair 列表都是下一对象的严格前缀）；`121402 = 121434 = 121446`（逐项、含顺序相同）。大规则第 3 与第 7 条都是 `GREEN JACKET #19070→FV603 SARACEN #19018`（32 对中去重只有 8 种配对）。
9. **没有别的引用**：全库 126,019 对象 / 385,812 个 ObjectReference 递归扫描，命中目标 id 的只有这 5 条（全是 `TWargameNationDeck.EndOfMissionRules`）；游戏 VFS 的 12,093 个 `.ndfbin`（含 542 个 `ndfscripting*.ndfbin`）解析后，类名/属性名与这 5 个 id 的对象引用只在 `everything.ndfbin` 出现。没有任何 `TDeckConstraints` / `TShowRoom*` / 场景 NDF 的直接引用。
10. **修正上游一个数字**：`TWargameNationDeck` 档案写“ComboToRebuild 32 对（50 个不同端点单位）”。本轮复算：64 个端点去重 **13 个**（8 key + 5 value），并入 TransportsNotToSave 的 6 个后 **14 个**；不是 50。32 对 / 64 端点本身正确。另：本类与 T-34 完全无关（14 个目标里没有 T-34；5 个 O1M 牌组也没有 T-34）。

## 1. 它是什么：字段名 + 可验证的语义链

| 属性（声明） | 声明类型 | 实际元素 | 5 个对象合计 | 数据指向 |
|---|---|---|---|---:|---|
| `TransportsNotToSave` | `List` | `ObjectReference → TUniteAuSolDescriptor` | 1/2/6/6/6 = **21 条**，去重 6 个 | 6 个运输（全部 TTransporter / infanterie） |
| `ComboToRebuild` | `MapList` | `(ObjectReference → TUniteAuSolDescriptor, ObjectReference → TUniteAuSolDescriptor)` | 2/3/9/9/9 = **32 对**，端点 64 条，去重 8 种配对 / 13 个端点 | key=8 个步兵；value=5 个运输 |

**语义链（逐项可核）：**

1. **字段名**：类名 `TWargameDeckEndOfMissionRules` + 所属字段 `TWargameNationDeck.EndOfMissionRules`；两个子字段 `TransportsNotToSave`（直译：运输不保存）与 `ComboToRebuild`（直译：组合重建）。这是全库唯一的任务结束规则类。
2. **挂载位置**：只挂在 5 个 O1M 任务牌组上；这 5 个 deck 是 `TWargameDecks.DecksByMission` 的 11 个不同 deck 中的 5 个（`TWargameDecks` 另有 `DefaultDeckByNation` 的 2 个 DEV 牌组，共 13 个 deck）。`EndOfMissionRules` 是牌组的可选引用，只有这 5 个 deck 填。
3. **key=步兵**：8 个不同 key 全是 `UnitMovingType=1`，都带 `TTransportableModuleDescriptor.Categories=['infanterie','barge']`：JAGER #19164、HEIMATSCHUTZEN #19087、GREEN JACKET #19070、PANZERGRENADIERE #19653、FERNSPAHER #19027、LAAD BLOWPIPE #19236、PARATROOPERS #19661、SAS #19788。
4. **value=运输**：5 个不同 value 全是 `TTransportable` 的 `Transporter` 侧、带 `TTransporterModuleDescriptor.Categories=['infanterie']`：M113A1G #19356、FV603 SARACEN #19018、MARDER 1 #19521、Dornier 205 #20366、Lynx AH.1 #20400。全库中没有 value 是步兵/坦克；没有 key=value。
5. **配对不是编造**：`ComboToRebuild` 的 32 条中出现过的 8 种配对，全部能在 `Deck_O1M2b #121383` 的 `TLimitationPerUnit` 里找到同一对 `(Descriptor, Transporter)`。`TransportsNotToSave` 的 6 个集合则与 O1M2b/O1M3 的 distinct Transporter 集合相等。
6. **由此推断（未实测）**：任务结束时，引擎保存存续单位时把 `TransportsNotToSave` 中的运输排除（不随存档保存）；随后按 `ComboToRebuild` 的 步兵→运输 对应关系把运输重新配给该步兵，从而“重建 combo”。`TransportsNotToSave` 的“运输会被删”与 `ComboToRebuild` 的“按配对重建”正好互补；3 个 O1M 大规则的 6 个运输里有 5 个是 Combo 的 value，第 6 个 MARDER 1A1 不配对（是缺口/特例，未解）。
7. **不支持的说法**：这不是“旧装备升级成新装备”的表（key 是步兵、value 是运输，不是同级替换）；不是可调数量的限制表（无数量字段；数量在 `TLimitationPerUnit`）；不含文本、条件、触发开关或任务 GUID（类只有这两个声明属性）。

## 2. 5 个实例与载体

| Rule id | Owner deck | Owner id | `TWargameDecks.DecksByMission` GUID | Owner UL 数 | Transports 数 | Combo 条数 | 引用总数 | distinct 目标 |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| **121367** | `Deck_O1M1` | 121357 | `0c835a96-07b2-48f7-9adf-fbb3f65bd2d9` | 9 | 1 | 2 | 5 | 3 |
| **121382** | `Deck_O1M2a` | 121368 | `9589e2c3-e846-4ce2-8327-f8fa0600fa57` | 15 | 2 | 3 | 8 | 5 |
| **121402** | `Deck_O1M2b` | 121383 | `dbd71bc3-a025-4133-82a5-59b26b0c713a` | 32 | 6 | 9 | 24 | 14 |
| **121434** | `Deck_O1M3` | 121403 | `1d7d04eb-cc97-4659-844e-b41c52fd4eae` | 56 | 6 | 9 | 24 | 14 |
| **121446** | `Deck_O1M4` | 121435 | `e668548a-57c2-4667-a122-a215957c3893` | 65 | 6 | 9 | 24 | 14 |

```text
TWargameDecks #121471
  └─ DecksByMission[5 个 GUID]  →  TWargameNationDeck（O1M1 / O1M2a / O1M2b / O1M3 / O1M4）
        └─ EndOfMissionRules → TWargameDeckEndOfMissionRules（恰好 5 个，1 个 deck 用 1 个）
              ├─ TransportsNotToSave[]  → TUniteAuSolDescriptor ×21 条  / 6 个不同
              └─ ComboToRebuild[32 对]  → (TUniteAuSolDescriptor key, TUniteAuSolDescriptor value) ×64 端点 / 14 个不同
```

对象 id 落在 O1M 区段但不是等距/连续整数：`121367 → 121382 → 121402 → 121434 → 121446`。5 个对象全部 `top=False`；`n.top_objects` 里没有它们，EXPR 中也 0 次出现（owner deck 都在 EXPR/TOPO 中）。它们没有 `ClassNameForDebug` 等自述字段，所以**只能顺着 owner deck 的 `EndOfMissionRules` 进入**。5 个 owner deck 在 `TWargameDecks.DecksByMission` 中的键都是 16 字节 T_HASH/GUID（上表）。

## 3. 字段详解

### 3.1 `TransportsNotToSave`（List）

- 5/5 有值；长度：`1 / 2 / 6 / 6 / 6`，合计 **21 条**，去重 **6 个**，没有重复项。
- 5 个对象的运输列表（严格顺序）：
  - `#121367`: `[19356]`
  - `#121382`: `[19356, 19018]`
  - `#121402`: `[19356, 19018, 19521, 19522, 20366, 20400]`
  - `#121434`: `[19356, 19018, 19521, 19522, 20366, 20400]`
  - `#121446`: `[19356, 19018, 19521, 19522, 20366, 20400]`

| 运输 id | `ClassNameForDebug` / 显示名 | 国家 | UnitMovingType | 在 5 个清单中出现 |
|---:|---|---|---|---:|
| 19356 | `Unit_M113GA1` · M113A1G | RFA | 8（两栖履带） | 5（全部规则） |
| 19018 | `Unit_FV603_Saracen` · FV603 SARACEN | UK | 3（轮式轻） | 4（121382 + 3 个大规则） |
| 19521 | `Unit_Marder_1` · MARDER 1 | RFA | 5（履带） | 3（大规则） |
| 19522 | `Unit_Marder_1_A1` · MARDER 1A1 | RFA | 5（履带） | 3（大规则） |
| 20366 | `Unit_Dornier_205` · DORNIER 205（`AliasName` 缺，NameInMenuToken→unites.dic） | RFA | 6（空中） | 3（大规则） |
| 20400 | `Unit_Lynx_AH1` · LYNX AH.1（`AliasName` 缺，NameInMenuToken→unites.dic） | UK | 6（空中） | 3（大规则） |

这 6 个全部有 `TTransporterModuleDescriptor`，其 `Categories=['infanterie']`；其中 4 个地面运输（19356/19018/19521/19522）还带 `TTransportableModuleDescriptor.Categories=['barge']`，Dornier 205 与 Lynx AH.1 没有 Transportable 模块。其中 5 个是 `ComboToRebuild` 的 value；**MARDER 1A1 #19522 只在清单里、没有任何配对**。

### 3.2 `ComboToRebuild`（MapList）

- 5/5 有值；条数 `2 / 3 / 9 / 9 / 9`，合计 **32 对**（64 条端点引用）。
- 三条大规则逐项相同；它们和 121382 的关系是前缀关系（见 §3.3）。大规则的 9 条（0-based index，`MapList` 顺序）：

| idx | key id · 单位 | value id · 运输 | 备注 |
|---:|---|---|---|
| 0 | 19164 · JAGER | 19356 · M113A1G | 121367/121382 也有 |
| 1 | 19087 · HEIMATSCHUTZEN | 19356 · M113A1G | 121367/121382 也有 |
| 2 | 19070 · GREEN JACKET | 19018 · FV603 SARACEN | 121382 也有；**大规则重复项** |
| 3 | 19653 · PANZERGRENADIERE | 19521 · MARDER 1 | 只在 3 个大规则 |
| 4 | 19027 · FERNSPAHER | 20366 · DORNIER 205 | 只在 3 个大规则 |
| 5 | 19236 · LAAD BLOWPIPE | 19018 · FV603 SARACEN | 只在 3 个大规则 |
| 6 | 19070 · GREEN JACKET | 19018 · FV603 SARACEN | **与 idx 2 完全相同（重复 key）** |
| 7 | 19661 · PARATROOPERS | 20400 · LYNX AH.1 | 只在 3 个大规则 |
| 8 | 19788 · SAS | 20400 · LYNX AH.1 | 只在 3 个大规则 |

- 121367 的 2 条 = idx 0..1；121382 的 3 条 = idx 0..2。
- 全类去重后的 8 种配对：JAGER→M113A1G、HEIMATSCHUTZEN→M113A1G、GREEN JACKET→FV603 SARACEN、PANZERGRENADIERE→MARDER 1、FERNSPAHER→DORNIER 205、LAAD BLOWPIPE→FV603 SARACEN、PARATROOPERS→LYNX AH.1、SAS→LYNX AH.1。
- 32 对的 64 个端点 → 去重 **13 个**（8 key + 5 value；key 与 value 无交集）；再加 `TransportsNotToSave` 的 6 个 → 并集 **14 个**。
- **每个大规则里 `GREEN JACKET→FV603 SARACEN` 出现 2 次**（index 2 和 6）。每个大规则 9 条 = 8 种配对 + 1 条 GREEN JACKET 重复；deck 里有、本可对应的 `PANZERGRENADIERE→MARDER 1A1` 未出现在 Combo 中。引擎对重复 key 是逐条处理还是覆盖，未测（见 EOM-T2）。

### 3.3 递增 / 去重 / 等价

| 规则 | 运输清单 | 配对（出现序列） | 与前一对象的关系 |
|---|---|---|---|
| 121367 | `[19356]` | `[JAGER→M113, HEIM→M113]` (2) | 起点 |
| 121382 | `[19356, 19018]` | 前 2 条 + `GREEN→SARACEN` (3) | 121367 的严格前缀 |
| 121402 | 6 项 | 9 条（8 种 + GREEN 重复） | 121382 的严格前缀 |
| 121434 | 6 项，同 121402 | 9 条，同 121402 | **与 121402 完全相等** |
| 121446 | 6 项，同 121402 | 9 条，同 121402 | **与 121402 完全相等** |

- 内容等价类：`{121367}`、`{121382}`、`{121402, 121434, 121446}` → 3 种内容、5 个对象。
- 前缀链：121367 → 121382 → 121402 → 121434 → 121446（序列与集合都成立）。

### 3.4 和牌组 `TLimitationPerUnit` 的吻合度（重要，别机械推导）

| Owner deck | UL 行数 | 带 `Transporter` 的行 | distinct Transporter | EOM 运输数 | EOM 配对条数 | EOM 配对在行中命中（出现） | 行有但 EOM 没有 | EOM 有但行没有 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| O1M1 #121357 | 9 | 0 | 0 | 1 | 2 | 0 | 0 | 2 |
| O1M2a #121368 | 15 | 2 | 1 | 2 | 3 | 2 | 0 | 1 |
| O1M2b #121383 | 32 | 9 | 6 | 6 | 9 | 9 | 1 | 0 |
| O1M3 #121403 | 56 | 9 | 6 | 6 | 9 | 9 | 1 | 0 |
| O1M4 #121435 | 65 | 11 | 7 | 6 | 9 | 9 | 3 | 0 |

- **吻合的部分**：O1M2b / O1M3 的 distinct Transporter 集合 = 各自 `TransportsNotToSave` 集合（6/6）；大规则 9/9 条 pair 都能在 O1M2b/O1M3/O1M4 的 `TLimitationPerUnit` 行里找到 `(Descriptor, Transporter)` 同一对（`121382` 的 3/3 在 O1M2b 行里；`121367` 的 2/2 在 O1M2a 行里）。
- **不吻合的部分**：
  - O1M2b / O1M3 均有 `PANZERGRENADIERE #19653 → MARDER 1A1 #19522` 这一行（也即 `#19522` 在 TransportsNotToSave 里），但 `ComboToRebuild` 没有这一对；大规则用重复的 `GREEN JACKET→FV603 SARACEN` 填满了第 9 条。
  - O1M4 有 `ATGM MILAN F1 #18714→AMX-10P #18666`、`LEGION #19270→AMX-10P #18666` 两行，且 O1M4 的 distinct Transporter 为 7 个；#121446 的 `TransportsNotToSave` 只有 6 个（无 AMX-10P），`ComboToRebuild` 也没有这两对。
  - O1M1 的 deck 无任何 Transporter 行，但 #121367 已列 `JAGER→M113A1G`、`HEIMATSCHUTZEN→M113A1G`（这 2 个正好出现在下一个任务 O1M2a 的 deck 行里）；O1M2a 的规则多列 `GREEN JACKET→FV603 SARACEN`（GREEN JACKET 首次出现在 O1M2b 的 deck，O1M2a 没有）。这看起来像“规则为下一/后续任务预先准备”，也可能是手写快照滞后（未测）。
- **结论**：`TLimitationPerUnit.Transporter` 是本类 pair 语义的最强旁证，但本类不是由 deck 自动生成，也不是其完整白名单；编辑时不要假设“改 deck 的运输行就够”或“改规则就够”，两边要一起核对。

### 3.5 14 个目标单位（`TUniteAuSolDescriptor`，class id 81）

| id | `ClassNameForDebug` | `AliasName` | EOM 角色 | 国家 | UnitMovingType | EOM 引用次数 |
|---:|---|---|---|---|---:|---:|
| 19356 | `Unit_M113GA1` | M113A1G | 运输 | RFA | 8 | 15 |
| 19018 | `Unit_FV603_Saracen` | FV603 SARACEN | 运输 | UK | 3 | 14 |
| 20400 | `Unit_Lynx_AH1` | （缺；dic: LYNX AH.1） | 运输 | UK | 6 | 9 |
| 19070 | `Unit_Green_Jacket` | GREEN JACKET | 步兵 key | UK | 1 | 7 |
| 19521 | `Unit_Marder_1` | MARDER 1 | 运输 | RFA | 5 | 6 |
| 20366 | `Unit_Dornier_205` | （缺；dic: DORNIER 205） | 运输 | RFA | 6 | 6 |
| 19087 | `Unit_Heimatschutzen` | HEIMATSCHUTZEN | 步兵 key | RFA | 1 | 5 |
| 19164 | `Unit_Jager` | JAGER | 步兵 key | RFA | 1 | 5 |
| 19027 | `Unit_Fernspaher` | FERNSPAHER | 步兵 key | RFA | 1 | 3 |
| 19236 | `Unit_LAAD_Blowpipe` | LAAD BLOWPIPE | 步兵 key | UK | 1 | 3 |
| 19522 | `Unit_Marder_1_A1` | MARDER 1A1 | 运输（只在清单，无配对） | RFA | 5 | 3 |
| 19653 | `Unit_Panzergrenadier` | PANZERGRENADIERE | 步兵 key | RFA | 1 | 3 |
| 19661 | `Unit_Paratroopers` | PARATROOPERS | 步兵 key | UK | 1 | 3 |
| 19788 | `Unit_SAS` | SAS | 步兵 key | UK | 1 | 3 |

- 引用次数合计 85（21 条列表 + 64 条 pair 端点），与 `TUniteAuSolDescriptor` 档案的入边拆分（64+21）一致。
- 14 个单位是**全局共享单位**：全库对它们的 ObjectReference 共 207 条，来源 7 个类 — 本类 85、`TLimitationPerUnit` 58、`TTransportableModuleDescriptor` 27、`TAllUnits` 14、`TShowRoomDeckSerializer` 14、`TShowRoomNdfDeckPack` 6、`TUniteAuSolDescriptor` 3。改规则只是改 id 引用，不会改这些单位的本体。

## 4. 引用关系

### 4.1 入边（谁引用本类）

| 来源类.属性 | 条数 | 明细 |
|---|---:|---|
| `TWargameNationDeck.EndOfMissionRules` | **5** | `121357→121367`、`121368→121382`、`121383→121402`、`121403→121434`、`121435→121446` |

- 全库 126,019 个对象、递归 List/MapList/Map 的 385,812 个 ObjectReference 值（`T_REFERENCE` 值 0 个）里，命中这 5 个目标 id 的只有上表 5 条。每个目标对象入边 = 1，没有第二个引用者。
- **跨文件**：用 `core/game_data.py` 对游戏 VFS 的全部 12,093 个 `.ndfbin`（含 542 个 `ndfscripting*.ndfbin`）解析搜索：类名 `TWargameDeckEndOfMissionRules`、属性名 `TransportsNotToSave`/`ComboToRebuild` 只在 `pc/ndf/patchable/gfx/everything.ndfbin` 出现；这 5 个 id 的 ObjectReference 也只在该文件出现（同 5 条）。场景 NDF / `.xyz` / 战役脚本里没有它们的直接引用。
- **TOPO/EXPR**：5/5 `top=False`；5 个 id 在 EXPR 中 0 次出现；无 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId` / 导出名。
- **上游（不是本类入边）**：`TWargameDecks #121471.DecksByMission` 有 5 个 16 字节 GUID 键分别指向 5 个 owner deck（见 §2 表）。也就是说：`TWargameDecks → TWargameNationDeck → EndOfMissionRules → TWargameDeckEndOfMissionRules`。

### 4.2 出边（本类引用谁）

| 属性 | 条数 | 目标类 | 去重 |
|---|---:|---|---:|
| `TransportsNotToSave` | 21 | `TUniteAuSolDescriptor` | 6 |
| `ComboToRebuild` key | 32 | `TUniteAuSolDescriptor` | 8 |
| `ComboToRebuild` value | 32 | `TUniteAuSolDescriptor` | 5 |
| **合计** | **85** | 全部 `TUniteAuSolDescriptor`（class id 81） | **14** |

- 出边全部是 ObjectReference；没有字符串/导出名引用；本类不指向 `TWargameNationDeck`、deck、`TDeckConstraints`、`TShowRoom*`、`TTransportableModuleDescriptor`、`TTransporterModuleDescriptor` 等对象。
- 与 `TTransportableModuleDescriptor` / `TTransporterModuleDescriptor` 的关系是**通过单位属性旁证**的（单位 `Modules` 里的模块），不是本类直接引用。

### 4.3 与相关系统的关系（没有直接边）

- `TDeckConstraints`（672）、`TShowRoomDeckRuleManager`、`TShowRoomDeckSerializer`、`TShowRoomNdfDeck`：玩家军械库/组牌规则系统，与本类 0 ObjectReference 入/出边；不要改它们来改任务结束规则。
- `TLimitationPerUnit`：本类 pair 语义的旁证来源（`Transporter` 字段），但不被本类直接引用，也不被本类修改；O1M 牌组的 UL 行共 9/15/32/56/65 条。
- `TTransportableModuleDescriptor.TransportListAvailableForSpawn`：**不能拿来判定 pair 合法性**。GREEN JACKET→FV603 SARACEN、LAAD BLOWPIPE→FV603 SARACEN 不在其各自 `TransportListAvailableForSpawn` 列表中；MARDER 1A1 也不在 PANZERGRENADIERE 的列表中；但它们在 O1M2b 牌组的 `TLimitationPerUnit.Transporter` 行里。军械库/常规白名单 ≠ 战役 deck 的实际配给。
- T-34：本类 14 个目标里没有 T-34；5 个 O1M 牌组（含 Transporter 行）也没有 T-34。T-34/85M #19914 与本类无关。

### 4.4 EXE / RTTI 证据

- `data/orig/WarGame3.exe.orig` 文件偏移约 22,782,712 起有 `TWargameDeckEndOfMissionRules\0TransportsNotToSave\0ComboToRebuild\0`（约 22,782,744 / 22,782,764 分别是两个属性名串）。
- RTTI 有 `.?AVTWargameDeckEndOfMissionRules@IA@Eugen@@`（≈28,131,897）、`TPropertyTraits<refptr<TWargameDeckEndOfMissionRules>>`、以及 owner 侧的 `TPropertyFastAndDumbReadWriteField<refptr<TWargameDeckEndOfMissionRules>>`（≈28,142,404）；`archive/shelved/reverse_engineering/re_rtti.txt` L8043–8057 收录了 refptr/属性 traits。只证明类与 owner 字段的类型存在，**没有**证明运行时使用细节。

## 5. 怎么用 / 怎么改

### 5.1 看

- 从 O1M 牌组进：例如对象页打开 `Deck_O1M2b #121383` → `EndOfMissionRules` → `TWargameDeckEndOfMissionRules #121402`。页面上应是 2 个直属属性：`TransportsNotToSave`（每项点击进运输单位）与 `ComboToRebuild`（每项是 key→value，点 key/value 进各自单位）。
- 5 个可直接用的入口：`#121357→#121367`、`#121368→#121382`、`#121383→#121402`、`#121403→#121434`、`#121435→#121446`。
- 不能按名字搜到本类对象：没有导出路径、没有 debug 名、不在 TOPO/EXPR；只能顺着 deck 的引用或做引用扫描。

### 5.2 改（推荐顺序）

1. **clone 规则对象**（新对象 id）→ 把 owner deck 的 `EndOfMissionRules` 改为 clone。原对象 1:1 被一个 deck 用，不 clone 也能改，但 clone 留回滚、且不会意外影响其它任务。
2. **改 `TransportsNotToSave`**：List 中增/删/替换 `TUniteAuSolDescriptor` 的 id（例：删 `#19522` MARDER 1A1；加 `#18666` AMX-10P）。不要写字符串名，不要写 `TUniteDescriptor`（FOB）。
3. **改 `ComboToRebuild`**：MapList，每条 `(key_id, value_id)`；key 用步兵（`UnitMovingType=1`、Transportable 含 infanterie），value 用运输（有 TTransporter、Categories 含 infanterie）。例：`#19788 SAS → #20400 Lynx AH.1`。**方向不要写反**。
4. **同步 deck 的运输行**（若新增/替换配对或运输）：`TLimitationPerUnit` 的 `(Descriptor, Transporter)` 是 O1M 的实际配给表；需要先让 deck 有这个组合（行是共享的，clone 后再改）。反之，只改 deck 行不会自动改 EOM。
5. **考虑同步 `TransportsNotToSave`**：新运输若也应“不保存”就加入；但当前数据不完全一致（MARDER 1A1/AMX-10P 例外），所以先按 EOM-T1/EOM-T6 实测。
6. **在任务里验证**：改前改后对比任务结束→下一任务的运输与单位组合。本轮没有启动游戏，全部测试见 §9。

### 5.3 编辑时的机械检查（建议）

- 所有引用 id 存在、目标类为 `TUniteAuSolDescriptor`（class id 81）；不是 `TUniteDescriptor`；
- `ComboToRebuild` 的 key 是 `UnitMovingType=1` 的步兵、value 是 `TTransporterModuleDescriptor.Categories=['infanterie']` 的运输；不要出现 key=value；
- 每条 `(key,value)` 能在 owner deck 的 `TLimitationPerUnit` 行集合中找到（除有意新增先补行的情况）；
- 记住 `TransportsNotToSave` 长度/顺序目前是 1/2/6/6/6，`ComboToRebuild` 是 2/3/9/9/9；重复 key 是现存异常，不要拿它当规范；
- 新增/修改后看对象页是否仍显示 2 个直属属性、引用能否解析（若删除了被引用的单位要确认不是共享对象）。

## 6. 坑（不要踩）

1. **没有名字 / 不可导出**：5 个对象都没有 debug 名、短名、DescriptorId、导出名，不在 TOPO；不要用“按名查对象”的方法，也不要尝试在 EXPR 里找它们。要从 owner `TWargameNationDeck.EndOfMissionRules` 进。
2. **1:1 不共享 ≠ 可随便改**：5 个对象各被 1 个 deck 引用；`#121402/#121434/#121446` 内容完全相同却是三个对象，改其中一个不会同步其余两个。若 clone 后共享同一个新对象，则改一处会同时影响多个任务（未测）。
3. **`ComboToRebuild` 方向**：key 是步兵、value 是运输。不是“旧单位→新单位”，不要写坦克升级链或等级变化。
4. **重复 key**：`#121402/#121434/#121446` 的 `GREEN JACKET #19070→FV603 SARACEN #19018` 各出现两次（index 2、6）。32 对 → 去重 8 种配对；不要静默去重，也别照抄成模板。它可能本应是 `PANZERGRENADIERE #19653→MARDER 1A1 #19522`（后者是 deck 里实际存在、而 Combo 里缺的那一对），但这是猜测。
5. **`TransportsNotToSave` 和当前 deck 不完全相等**：O1M1 的 deck 0 个 Transporter 行但规则有 M113A1G；O1M2a 的规则多 FV603 SARACEN；O1M4 有 AMX-10P 行却不在规则；MARDER 1A1 在清单里却无配对。别用当前 deck 自动推导，也别把规则当完整白名单。
6. **别用 `TransportListAvailableForSpawn` 判合法**：GREEN JACKET→FV603 SARACEN、LAAD BLOWPIPE→FV603 SARACEN、PANZERGRENADIERE→MARDER 1A1 都不在各自的可选运输列表里，却在 O1M 牌组的 `TLimitationPerUnit.Transporter` 行里。战役牌组的实际配给看 `TLimitationPerUnit.Transporter`。
7. **只有两个字段**：没有数量/概率/等级/条件/开关/任务 GUID。严格 schema 下别加别的属性；数量归 `TLimitationPerUnit.NbUnitByLevel`，不是这里。
8. **“删除字段 = 禁用”？** 未测：5 个对象 2 字段全填且非空；字段缺失/空列表/删 `EndOfMissionRules` 的引擎行为未知。不要假设删了就没效果或一定有效。
9. **不要挂到任意 deck**：只有 5 个 O1M 任务牌组有它；没有证据表明挂到军械库/教程/挑战牌组会生效。EOM-T4 才测这个。
10. **O1M 身份未解**：`O1M1/O1M2a/O1M2b/O1M3/O1M4` 的 `TitleToken` 在全部 4,230 个 `.dic` 中无条目（见 `TWargameNationDeck` 档案）；O1M 的全称、属于哪段任务链/模式未知。别把它当已证实是“教程”或“Army General”的通用规则。
11. **场景/脚本层 0 命中**：全 VFS 12,093 个 ndfbin 解析后，类名/属性名/id 引用只在 `everything.ndfbin`；不要在 campdyn `ndfscripting` 里找它的消费代码——它由 C++ 逻辑使用（若有）。
12. **规则对象 5 个全 1:1，但目标单位是共享对象**：85 条引用指向 14 个被 7 个类共 207 条引用里的全局单位；改规则不会改单位本体；同样，改单位本体（如把运输改没）会影响大量系统。
13. **T-34 无关**：不要为了 T-34 样本翻这里；14 个目标/5 个 O1M 牌组均无 T-34。

## 7. 本轮复核的数字与证据

- **schema**：`schema_reference.json` → `objects=5`；`ComboToRebuild`: MapList used=5/total=5/fill=1.0，samples `Map[2]`、`Map[3]`、`MapList[9]`；`TransportsNotToSave`: List used=5/total=5/fill=1.0，samples `List[1]`、`List[2]`、`List[6]`。`class_schema_all.json` 同：`property_count=2`，occurrences 各 5。`docs/UNIT_SCHEMA.md` L435 同。
- **对象**：5 个 = 121367、121382、121402、121434、121446；class index 353；property id = 1928 (`TransportsNotToSave`)、1929 (`ComboToRebuild`)；5/5 恰有两个声明属性；5/5 top=False；EXPR 0；无 debug/short/DescriptorId/导出名。
- **长度/计数**：`TransportsNotToSave` 1/2/6/6/6（21，6 个不同）；`ComboToRebuild` 2/3/9/9/9（32 对，64 端点，8 种配对，13 个端点）；引用 5/8/24/24/24 = 85；distinct 3/5/14/14/14。总和：21+64=85。
- **值**：8 个 key（全是 UnitMovingType=1 / Transportable infanterie+barge）、5 个 value（全是 TTransporter infanterie）、第 6 个运输 MARDER 1A1（只在 TransportsNotToSave，没有配对）；`TransportsNotToSave` 共 21 槽 / 6 个不同，`ComboToRebuild` 共 32 条 / 8 种配对。
- **等价**：`121402 = 121434 = 121446` 逐项同名、同序；`121367 ⊂ 121382 ⊂ 121402`；重复 pair `19070→19018` 位于大规则 `[2]` 与 `[6]`。
- **全库扫描**：126,019 对象 / 385,812 ObjectReference（递归 List/MapList/Map；T_REFERENCE=0）；目标 5 id 命中 5 条且全来源 `TWargameNationDeck.EndOfMissionRules`。无任何别类引用。
- **跨文件**：12,093 个 `.ndfbin`（含 542 个 `ndfscripting*.ndfbin`）解析；类名/属性名/目标 id 只在 `pc/ndf/patchable/gfx/everything.ndfbin`；其它 0。
- **共享**：14 个目标全库 207 条入边、7 个来源类（本类 85、TLimitationPerUnit 58、TTransportableModuleDescriptor 27、TAllUnits 14、TShowRoomDeckSerializer 14、TShowRoomNdfDeckPack 6、TUniteAuSolDescriptor 3）。
- **T-34**：T-34 家族 #19913/#19914/#19915 均不在 14 个目标中；5 个 O1M deck 的 UnitLimitations/Transporter 也没有 T-34。
- **EXE**：`TWargameDeckEndOfMissionRules`、`TransportsNotToSave`、`ComboToRebuild` 的名字串（≈22,782,712/744/764）；RTTI ≈28,131,897；owner 的 refptr 属性 traits ≈28,142,404；`re_rtti.txt` L8043–8057。
- **对 `TWargameNationDeck` 档案的修正**：该档案 `docs` L65 / JSON `relations.references[1]` 的“ComboToRebuild 32 对（50 个不同端点单位）”应改为“32 对 / 64 端点；去重 13 个端点（8 key + 5 value），并入 TransportsNotToSave 后 14 个”。32 对/64 端点本身正确。建议 lead 抽验后修订该档案。

**复核方式（本轮脚本都在 `%TEMP%`，未改数据文件）**：`core/ndf.py` 读 `data/ndf/everything.ndfbin` → 按 class id 353 取 5 个对象 → 递归遍历所有 List/MapList/Map/ObjectReference 做入边；`core/game_data.py` + `core/ndf.py` 解析 VFS 全部 ndfbin；`core/schema_audit.load_dic_index` 解析单位 `NameInMenuToken`（DORNIER 205、LYNX AH.1 的 AliasName 缺）。未启动游戏，未改 NDF/游戏文件。

## 8. 资料查过什么（社区 / 仓库）

- `docs/modules/00-overview.md`、`docs/modules/05-identity-logic.md`：grep `TWargameDeckEndOfMissionRules` / `EndOfMissionRules` / `TransportsNotToSave` / `ComboToRebuild` / `TWargameNationDeck` 均 0 命中；旧浅层 84 类没有本类。
- `docs/UNIT_SCHEMA.md` L435 只有“5 | 2 | ComboToRebuild, TransportsNotToSave”一行；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4 讲 List/MapList/ObjectReference/严格 schema；二者都不解释本类语义。
- **WGRD Mod Toolkit**（`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/`）：`parameters/decks.md`、`guides/decks.md` 只讲玩家组牌（DefaultActivationPoints/ActivationCost/Slots/ValidCombinations）；整个 `parameters/` 与 `tutorials/decks/` 中 `EndOfMission` / `TransportsNotToSave` / `ComboToRebuild` grep **0 命中**。它不覆盖本类。
- **rd_mod docs**（`archive/research/rd_mod-src/development/docs/*.md`）：`EndOfMission` / `TransportsNotToSave` / `ComboToRebuild` grep **0 命中**；`DECK_AND_FACTIONS.md` 只讲 `TShowRoomDeckRuleManager` / `TDeckRulesModifier` 等玩家牌组规则。
- **web_search**（2026-12-22，精确引号搜 `TWargameDeckEndOfMissionRules`、`TransportsNotToSave`、`ComboToRebuild`、`Wargame Red Dragon O1M1` 等）：无相关社区结果（返回规则书/无关页面）。因此本类的语义没有公开社区权威来源，只能靠字段名 + 数据。
- `docs/modules/deep/TWargameNationDeck.md` §3.5、§4.1、§10 与 `.json`：本类的 owner / 5 个 EOM / 32 对 / 64 端点的既有记录；本轮数据与其 5 个 owner 对应一致，但“50 个端点”数字已修正。
- `docs/modules/deep/TLimitationPerUnit.md` L36/L157–159；`docs/modules/deep/TUniteAuSolDescriptor.md` §4.2/§4.3（L322–323，64+21）；`docs/modules/deep/TTransportableModuleDescriptor.md` L351（TransportsNotToSave 一句话）。
- `docs/SCRIPTING.md`、`docs/SCRIPT_DSL.md`：grep 本类/字段 0 命中（脚本层没有直接命名）。
- EXE / RTTI：`data/orig/WarGame3.exe.orig`；`archive/shelved/reverse_engineering/re_rtti.txt` L8043–8057。
- 数据：`data/reports/schema_reference.json`、`data/schema/unit_schema/class_schema_all.json`、`data/ndf/everything.ndfbin`、`data/reports/vfs_index.json`、游戏安装 VFS（只读）。

## 9. 实验规格（全部 `not_run`；本子 Agent 未启动游戏）

| id | 实验 | 想钉死 / 预期观察 |
|---|---|---|
| **EOM-T1** | 基线 + 字段必要性：在有 O1M 任务入口的模式里（先试 O1M2b→O1M3），记录任务结束/下一任务的可保留单位与运输。对照 A 原样；B 删除 `Deck_O1M2b #121383.EndOfMissionRules`；C clone #121402 后只清空 `TransportsNotToSave`。 | 两字段是否被引擎消费；字段缺失/空列表是否等于“无规则”。 |
| **EOM-T2** | 重复 key / 漏配对：clone #121402 并改指 O1M2b；把 `ComboToRebuild[6]` 的 GREEN JACKET→FV603 SARACEN 改成 PANZERGRENADIERE→MARDER 1A1（或追加该对），打完 O1M2b 看带 MARDER 1A1 的装甲掷弹兵与 GREEN JACKET 的行为。 | 重复是否笔误、缺失 MARDER 1A1 对是否有意、引擎如何逐条处理 pair。 |
| **EOM-T3** | 方向/类型：clone #121402，把一对反向（#19356→#19164）、value 换非运输（如 #19274 LEOPARD 1A1）、key 换坦克；跑任务结束看是否忽略/报错/乱配。 | 确认 key 必须步兵、value 必须运输；非法引用时引擎行为。 |
| **EOM-T4** | 共享/挂接范围：把 #121402 同时接到 O1M4 #121435 与非 O1M deck（如 Deck_challenge_01 #121332）的 EndOfMissionRules；只改 #121402 一对看哪些任务跟着变。另把 O1M3 #121403 的 EndOfMissionRules 换成 #121402 看是否等价。 | 引用按对象 id 还是按内容副本；跨 deck 共享是否生效；三个同内容对象是否只是历史副本。 |
| **EOM-T5** | 先前于牌组的单位：O1M1 规则已列 JAGER→M113A1G 而 O1M1 牌组无此步兵/运输；O1M2a 规则多 GREEN JACKET→FV603 SARACEN 而 O1M2b 牌组才有（O1M2a 没有）。在 O1M1→O1M2a→O1M2b 转场记录这两个组合；clone 规则删掉这些对做对照。 | 规则是“下一任务预置”、立即生效，还是被忽略；作用时点。 |
| **EOM-T6** | O1M4 的 AMX-10P 缺口：Deck_O1M4 #121435 有 ATGM MILAN F1→AMX-10P #18666、LEGION→AMX-10P 两行，但 #121446 两字段都不含 AMX-10P。clone #121446 加上两对并把 #18666 加进 TransportsNotToSave，打完 O1M4 对比法国步兵的运输保留/重建。 | O1M4 缺项是 bug 还是不重建；扩充 TransportsNotToSave 是否必要。 |

每条测试的 `status` 在 JSON 中均为 `not_run`；没有启动游戏、没有改 NDF。推荐由 lead 的统一测试通道执行（关卡入口先确认 O1M 在哪个模式）；若 O1M 入口不可达，可先做 EOM-T4 的“把 #121402 挂到可达的牌组”观察是否生效（结果可能为无效果，不足以否定原语义）。

## 10. 未解 / open questions

1. 运行时如何消费这两个字段？是任务结束剔除 `TransportsNotToSave` 后用 `ComboToRebuild` 重建，还是别的时序？“保存”的作用域（战役档/下一任务/仅存档）未实测。
2. `ComboToRebuild` 的准确动作：补回被删运输、重置乘员，还是仅允许选择？本轮只证明 key=步兵/value=运输与配对关系，未证动作。
3. 重复 key `#19070→#19018` 在三个大规则各出现 2 次：有意还是复制错误？是否本应是缺失的 `#19653→#19522`？`MapList` 重复 key 是两条都处理还是后者覆盖？
4. 为什么 `#121402/#121434/#121446` 内容完全相同却分 3 个对象？为什么 O1M3/O1M4 不再增长，O1M4 新增 AMX-10P 两对却不写进规则？
5. 为什么规则与当前牌组 Transporter 集合并不总相等（O1M1/O1M2a 提前列、O1M4 漏 AMX-10P、MARDER 1A1 无配对）？是手写快照滞后/笔误还是运行时另有来源？
6. O1M 全称/所属任务链/模式是什么？5 个 `TitleToken` 在全部 4,230 个 `.dic` 无条目；`TWargameDecks.DecksByMission` 的 5 个 GUID 如何被运行时使用？
7. 引擎是否校验 key 必须步兵、value 必须是 TTransporter？非法引用/不存在 id/把 FOB 的 `TUniteDescriptor` 写进来会怎样？
8. 字段缺失/空列表是否合法？删 `deck.EndOfMissionRules` 是否等于禁用？只删 `TransportsNotToSave` 中某项是否让该运输照常保存，还是仍受 Combo 重建影响？
9. List/MapList 顺序是否有意义？能在中间插入/重排吗？当前观察只是前缀追加。
10. 是否存在运行时/存档层（非 ndfbin）额外读取？本轮跨文件只扫了 12,093 个 `.ndfbin` 的类名/属性名与引用，未反汇编 C++ 消费代码。
11. 对 `TWargameNationDeck` 档案“50 个不同端点单位”的修正需 lead 复核并以本轮 13/14 为准（已在 §0、§7 说明）。
