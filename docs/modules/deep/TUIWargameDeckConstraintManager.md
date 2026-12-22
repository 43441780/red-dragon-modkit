# TUIWargameDeckConstraintManager · UI 战争游戏牌组约束管理器

> 状态 **needs_test**（结构、唯一实例、4 属性、IMPR→UI 资源→文案/图标链路全部只读重算确定；界面消费点未反编译/未实机） · 置信度 **确定**（结构）／**推测**（展示语义）
> 数据基准：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top），辅以 UI 层 `pc/ndf/patchable/ui/components.ndfbin`（48,651 B，SHA-256 `a03392ed…dd9e0`）与 4,230 个 `.dic`。本轮只读，未改数据、未启动游戏。
> 机器可读版：[TUIWargameDeckConstraintManager.json](../../../data/modules/deep/TUIWargameDeckConstraintManager.json) · 作者 deep-uideckconstraintmgr · 2026-12-22

## 1. 一句话 & 全貌

**它是组牌界面「约束四轴」的文案/图标资源索引，不是约束校验器。** 唯一实例 #122190 只有 4 个跨文件 import 字段，分别指向 UI 层 components.ndfbin 的 4 个 `TUIWargameDeckConstraintUIResources`（#2371–#2374）；每个资源对象再通过 LocalisationHash 提供 BonusToken / MalusToken 文字，通过 ObjectReference 提供 Icon 贴图。它不引用 `TDeckConstraints`、`TShowRoomDeckRuleManager`、`TDeckRulesModifier`，也不改任何牌组数值或合法性。

```text
everything.ndfbin
TUIWargameDeckConstraintManager #122190  (class 358, top=True, TSingleton, 4 fields)
├─ ResourcesForCountry    import 322 → $/UI/Components/CountryResource   → components #2371
├─ ResourcesForCoalition  import 323 → $/UI/Components/CoalitionResource → components #2372
├─ ResourcesForUnitType   import 324 → $/UI/Components/UnitTypeResource  → components #2373
└─ ResourcesForCategory   import 325 → $/UI/Components/CategoryResource  → components #2374

components.ndfbin（class 90 TUIWargameDeckConstraintUIResources）
#2371 CountryResource   BonusToken 4000399436334621 "Prototype units unlocked"
                        MalusToken 4000392861505374 "You are restrained to selected nationality"
                        Icon → #2366 TUIResourceTexture  DeckBonusFlag.png
#2372 CoalitionResource BonusToken 4000399436334621 "Prototype units unlocked"
                        MalusToken 256024401938011998 "You are restricted to the selected coalition"
                        Icon → #2366（与 Country 共用）
#2373 UnitTypeResource  （无 BonusToken）
                        MalusToken 4000399705560926 "You are restrained to selected type of units"
                        Icon → #2368 TUIResourceTexture  DeckBonusWeapon.png
#2374 CategoryResource  （无 BonusToken）
                        MalusToken 4000399436339038 "You are restrained to selected period"
                        Icon → #2370 TUIResourceTexture  DeckBonusYear.png
```

| 关键事实 | 值 |
|---|---|
| 实例数 | **1**（class index 358）；唯一 `#122190` |
| 位置 | `top=True`；object offset 18,082,015；无 `ClassNameForDebug` / `_ShortDatabaseName` |
| 声明属性 | **4**，prop id 1952–1955（声明序：Country、Coalition、UnitType、Category） |
| 落盘类型 | 4 × `0x09+0xAAAAAAAA` **IMPR import slot（4 字节）**；`ndf.py` 旧称 TransTableReference（**不是 TRAN 下标**） |
| 填充 | 4/4（1/1 each）；0 未声明属性；每个字段是**单个引用**，不是 List |
| OREF 边 | manager 自身 **0 出、0 入**（全库 385,812 条 OREF 扫描） |
| import 边 | **4** 条 → components 的 4 个 UI 资源对象；4 条路径在全 VFS 各自也只有这 1 个 importer |
| 二级引用 | 4 个 UI 资源各 1 条 OREF → 共 3 个 TUIResourceTexture（#2366、#2368、#2370），其中 #2366 被 Country/Coalition 共用 |
| 跨文件闭包 | 8 对象 = 1 manager + 4 UI resources + 3 textures（另 3 个无引用 Example 资源不计） |
| EXPR / 入边 | EXPR 15,874 条中无 #122190 导出；无 import 指向 manager；不在 T-34 的 295 对象/107 类闭包 |
| 原生类型 | RTTI `TUIWargameDeckConstraintManager` + `TSingleton<TUIWargameDeckConstraintManager>::Meta`（re_rtti L12676–12677）；字段 trait `refptr<TUIWargameDeckConstraintUIResources>`（L12693） |
| 运行期消费 | 未定位；最可能是原生 C++ 通过 TSingleton 读取（EXE 只有类名/字段名/RTTI，没有 NDF 内引用） |

> **命名陷阱**：类名里的 "DeckConstraint" 指牌组选择的限制（nationality / coalition / type / era），不是 `ValidCombinations` 那种规则校验。真正的规则 manager 是 [TShowRoomDeckRuleManager](TShowRoomDeckRuleManager.md) #121517。

## 2. 4 个声明属性（与 JSON `key_fields` 一一对应）

| pid | 属性 | raw | IMPR 目标（components 对象） | BonusToken | MalusToken | Icon |
|---:|---|---:|---|---|---|---|
| 1952 | `ResourcesForCountry` | 322 | `$/UI/Components/CountryResource` → **#2371** | 4000399436334621「Prototype units unlocked」 | 4000392861505374「You are restrained to selected nationality」 | #2366 flag |
| 1953 | `ResourcesForCoalition` | 323 | `$/UI/Components/CoalitionResource` → **#2372** | 4000399436334621「Prototype units unlocked」 | 256024401938011998「You are restricted to the selected coalition」 | #2366 flag |
| 1954 | `ResourcesForUnitType` | 324 | `$/UI/Components/UnitTypeResource` → **#2373** | —（无该字段） | 4000399705560926「You are restrained to selected type of units」 | #2368 weapon |
| 1955 | `ResourcesForCategory` | 325 | `$/UI/Components/CategoryResource` → **#2374** | —（无该字段） | 4000399436339038「You are restrained to selected period」 | #2370 year |

- **声明顺序**：按 PROP id 是 Country → Coalition → UnitType → Category；`schema_reference.json` 的 props 是字母序（Category/Coalition/Country/UnitType），不要照它推声明序。EXE 字段名块（0x16098bc–0x1609974）与 NDF 声明序一致。
- **类型更正**：NDF 里看到的 `0xAAAAAAAA` 曾让工具写成 `TransTableReference`；按 [DEEP_ERRATA E-001](../DEEP_ERRATA.md) 它是 import 引用（ReferenceKind::IMPORT，4 字节 slot）。RTTI 的 `TPropertyFastAndDumbReadWriteField<refptr<TUIWargameDeckConstraintUIResources>>` 证明 C++ 字段语义是**指向 UI 资源对象的指针**，不是字符串表下标。
- 字段名是复数 `ResourcesFor*`，但每个字段只有**一个**引用（1/1）；没有 List/数组。4 个轴各只有一份「通用」资源，不是每个国家/联盟/特化/年代各一份。

## 3. 解析链：IMPR → UI resource → 文案/图标

### 3.1 旧读法为什么错（E-001）

| raw | `n.trans[raw]`（旧显示，**错**） | IMPR 真实路径 | 目标 |
|---:|---|---|---|
| 322 | `ShowRoomTexture_IconRankTrained` | `$/UI/Components/CountryResource` | #2371 CountryResource |
| 323 | `ShowRoomTexture_IconRankTrainedTired` | `$/UI/Components/CoalitionResource` | #2372 CoalitionResource |
| 324 | `ShowRoomTexture_IconRankHardened` | `$/UI/Components/UnitTypeResource` | #2373 UnitTypeResource |
| 325 | `ShowRoomTexture_IconRankHardenedTired` | `$/UI/Components/CategoryResource` | #2374 CategoryResource |

- `everything` 的 IMPR 段共 **328 个 slot**；322–325 连续，路径都在 `$/UI/Components/`。相邻 313–321 是 `OutgameTexture_DeckBonus*`（TDeckRulesModifier 的奖励贴图），326–327 是 StrategicDefeat/StrategicMajorVictoryTexture，同属一个 UI 路径父区。
- 4 个 slot 在整个 everything 的 126,019 个对象中**各被使用 1 次**，就是本 manager 的 4 个字段。
- 旧 `TRAN[322–325]` 名字是 `ShowRoomTexture_IconRank*`（军衔图标），与 IMPR 路径完全无关，**schema_reference 的 samples 也是这个误读**，不要用。

### 3.2 components.ndfbin 中的 `TUIWargameDeckConstraintUIResources`

`pc/ndf/patchable/ui/components.ndfbin`：115 类 / 730 属性 / 2,816 对象 / 841 top。class 90 `TUIWargameDeckConstraintUIResources` 共 **7** 个对象：4 个 live（manager 的 import 目标）+ 3 个 Example（无引用）。

| obj id | EXPR 导出路径 | 状态 | BonusToken | MalusToken | Icon |
|---:|---|---|---|---|---|
| 2365 | `$/UI/Components/ExampleCountryResource` | Example；0 refs | 4000380194435934（`+ %1 activation points`） | 4000392861505374 | →#2366 |
| 2367 | `$/UI/Components/ExampleUnitTypeResource` | Example；0 refs | 4000380194435934 | 4000399705560926 | →#2368 |
| 2369 | `$/UI/Components/ExampleCategoryResource` | Example；0 refs | **4000399436337131（无 .dic）** | 4000399436339038 | →#2370 |
| 2371 | `$/UI/Components/CountryResource` | **live**（import 322） | 4000399436334621 | 4000392861505374 | →#2366 |
| 2372 | `$/UI/Components/CoalitionResource` | **live**（import 323） | 4000399436334621 | 256024401938011998 | →#2366 |
| 2373 | `$/UI/Components/UnitTypeResource` | **live**（import 324） | —（字段缺省） | 4000399705560926 | →#2368 |
| 2374 | `$/UI/Components/CategoryResource` | **live**（import 325） | —（字段缺省） | 4000399436339038 | →#2370 |

- 类字段（components PROP 601/602/603）：`BonusToken` `LocalisationHash`、`MalusToken` `LocalisationHash`、`Icon` `ObjectReference → TUIResourceTexture`。
- 4 个 live 资源 top=True、offset 169974/170034/170094/170138；3 个 Example 也 top=True。
- manager 的 import 指向的是 **EXPR 导出路径**，不是 components 的 OREF 索引；在 components 里 7 个资源的 OREF 入度都是 0（live 只靠跨文件 import，Example 完全没引用）。Example 之间也没有 ExampleCoalitionResource。

### 3.3 本地化文本（`.dic`）

4,230 个 `.dic` 全扫（us 325 文件 / 11,992 键；已知 hash 在 12 个 `.dic` 文件各命中一次；未知 hash 0）：

| hash | us 原文 | 用在哪 |
|---:|---|---|
| 4000399436334621 | `Prototype units unlocked` | #2371 / #2372 的 BonusToken（live，两轴共用） |
| 4000392861505374 | `You are restrained to selected nationality` | #2371 MalusToken（+ ExampleCountry） |
| 256024401938011998 | `You are restricted to the selected coalition` | #2372 MalusToken |
| 4000399705560926 | `You are restrained to selected type of units` | #2373 MalusToken（+ ExampleUnitType） |
| 4000399436339038 | `You are restrained to selected period` | #2374 MalusToken（+ ExampleCategory） |
| 4000380194435934 | `+ %1 activation points` | #2365 / #2367 Example 的 BonusToken |
| 9686174736418781 | `No Bonus` | 候选替换值（无 live 使用） |
| 4000399436337131 | **无条目（0/4,230）** | #2369 ExampleCategory.BonusToken |

- 原文用词不完全平行：Country 是 `restrained to selected nationality`；Coalition 是 `restricted to the selected coalition`（有 the）；UnitType 是 `restrained to selected type of units`；Category 是 `restrained to selected period`。引用时抄数据。
- 用法侧：`.dic` 由 `core/game_data.py` + `core/schema_audit.py::read_dic/load_dic_index` 读取；us 文件是 `pc/localisation/us/localisation/interface_outgame.dic`。改词条是**全局**的，改资源对象里的 LocalisationHash 才是按轴。
- 未知 hash 说明 LocalisationHash 是 64 位键，不是可任意生成的文本；若要新增文案，需要已有 hash 或能写 `.dic`（哈希算法未研究）。
- 社区玩法互证（不是直接代码证据）：Steam 的 200-Page Guide 把牌组特化分为 Nationality/Coalition、Type、Category 三类，并说可用量会因 nationality/coalition deck 提高，high-end prototype 只能在受限牌组里用；Wargame Fandom 的 Coalitions 条目列出 "Prototype Units Unlocked"、"5+ Activation points"、"20% more availability"、"Your are restricted to the selected Coalition"。这与数据里 Country/Coalition 独有 `BonusToken='Prototype units unlocked'`、4 轴各有对应 MalusToken 完全同构。**因此它们很可能是新建牌组时「bonus/specialization」选择页的提示资源**；具体界面/调用点未证（open question）。

### 3.4 图标与共享

| texture | 类型 | UsefulnessMask | FileName（TableStringFile 索引） | components 内 OREF 入度 / 引用者 |
|---:|---|---:|---|---|
| #2366 | TUIResourceTexture | 16793600 | 127 → `GameData:/Assets/2D/Interface/UseOutGame/DeckBonusFlag.png` | 3：ExampleCountry #2365、Country #2371、Coalition #2372 |
| #2368 | TUIResourceTexture | 16793600 | 128 → `GameData:/Assets/2D/Interface/UseOutGame/DeckBonusWeapon.png` | 2：ExampleUnitType #2367、UnitType #2373 |
| #2370 | TUIResourceTexture | 16793600 | 680 → `GameData:/Assets/2D/Interface/UseOutGame/DeckBonusYear.png` | 2：ExampleCategory #2369、Category #2374 |

- 三个纹理都是 top=True、class 11；`UsefulnessMask=16793600`（0x01004000）在 components 的 TUIResourceTexture 中有 206 个同值，**语义未解码**。
- 三个 `DeckBonus*.png` 在 31,263 个 VFS overlay 内部路径里按名 **0 命中**；可能来自别处资产包/加载系统，不能只靠改 VFS 文件名替换。
- `Icon` 是 components 的 OREF（本文件对象索引），和 manager 的 import 不同；换图标只需改资源对象的 `Icon`，但**原地改共享 texture 会影响别的轴**（#2366 也含 Country & Coalition 两个 live 轴），要单改先克隆 TUIResourceTexture。

## 4. 引用、共享与对象图

```text
#122190 manager                （everything.ndfbin；0 OREF 出、0 OREF 入、4 import）
  ├─ import 322 → #2371 CountryResource ──┐
  ├─ import 323 → #2372 CoalitionResource ┴─→ #2366 DeckBonusFlag.png
  │                                             ↑ 还被 #2365 ExampleCountryResource 引用（3 入）
  ├─ import 324 → #2373 UnitTypeResource ───→ #2368 DeckBonusWeapon.png
  │                                             ↑ 还被 #2367 ExampleUnitTypeResource 引用（2 入）
  └─ import 325 → #2374 CategoryResource ───→ #2370 DeckBonusYear.png
                                                ↑ 还被 #2369 ExampleCategoryResource 引用（2 入）
```

- **出边**：manager 没有 OREF 出边；跨文件靠 4 条 import。4 个 UI 资源对象各有 1 条 OREF（Icon）→ 3 个 texture。跨文件闭包 8 对象。
- **入边**：全库 385,812 个 OREF 槽位中指向 #122190 的 **0**；EXPR 15,874 条无它；全 VFS 12,093 个 `.ndfbin` 中无 import 指向它/它的类。类名只在 `pc/ndf/patchable/gfx/everything.ndfbin` 出现 1 次。
- **VFS 扫描**：12,093 `.ndfbin`，0 解析失败；4 个 `$/UI/Components/{Country,Coalition,UnitType,Category}Resource` 的 import 各只来自 `everything.ndfbin` 的 322/323/324/325；3 个 Example* 路径 0 import。`TUIWargameDeckConstraintManager` 类名/字段名只在 everything；`BonusToken`/`MalusToken` 只在 components。
- **T-34**：从 #19914 按 OREF BFS 的 295 对象/107 类闭包不含它及 4 个资源，/unit 也到不了。没有 EXPR 导出名，engine 按 `TSingleton` 取。
- **与规则层 0 边**：

| 类 | 实例数/位置 | 角色 | 与本类关系 |
|---|---|---|---|
| `TShowRoomDeckRuleManager` #121517 | 1（everything） | 组牌规则总表（45 点、槽/价矩阵、672 ValidCombinations、45 Modifiers） | 0 OREF / 0 import；它才管合法性与数值 |
| `TDeckConstraints` #121518–#122189 | 672（everything） | 672 条 owner×Type×Category 白名单行 | 0 引用；本类 **不是** `ValidCombinations` 的入口 |
| `TDeckRulesModifier` #121472–#121516 | 45（everything） | 45 个激活点/可用量/槽位/费用/经验奖励对象 | 0 引用；UI 文案与它不自动同步 |
| `TDeckAttributes` #121331 | 1（everything） | 23 国 / 11 联盟 / 7 UnitType / 2 UnitCategory 词表 | 0 边；只概念同轴 |
| `TShowRoomDeckSerializer` #122358 | 1（everything） | 牌组码词表（UnitTypes/Categories/Coalitions 等） | 0 边 |
| `TUIWargame2OutGameResources` #635 | 1（components） | 26 字段外局 UI 总表 | 逐字段扫描 0 引用本 manager |
| `TUIWargameLobbyConstraintUIResources` #93 | 1（components） | 相近名的大厅约束资源（14 字段，Icon_/Token_/Text_） | 0 引用，不同结构 |
| `TShowRoomNdfDeck` ×6 / `TShowRoomNdfDeckPack` ×160 / `TShowRoomNdfDeckManager` #122357 | everything，#122191–#122357 | 预置牌组/包/管理器 | 0 边 |
| `TWargameDecks` #121471 | 1（everything） | 战役/默认牌组单例 | 0 边 |

- 值级共享（≠对象边）：4 个 MalusToken hash 各被 1 个 live 资源使用；4000399436334621 被 Country/Coalition 两个 live 资源共用；4000380194435934 只在 3 个 Example 中；4000399436337131 只在 ExampleCategory。
- 邻居：`#122189 TDeckConstraints`（前一个对象）、`#122191 TShowRoomNdfDeck`（后一个，top）；同一段 id 122191–122358 是 6 deck + 160 pack + manager + serializer。

## 5. 怎么用 / 怎么改

1. **读**：不要从 `/unit` 或任何单位闭包找。用 `core/ndf.py` 按 class 358 或 object id #122190 取；用 IMPR 解析 slots 322–325，得到 UI 导出路径；再用 `game_data.GameData()` 读 `pc/ndf/patchable/ui/components.ndfbin`，按 EXPR 导出槽接到对象 #2371–#2374。
2. **改文字**：
   - 改 `components` 对象 #2371–#2374 的 `BonusToken` / `MalusToken`（LocalisationHash）。可复用的现成 hash：`4000399436334621` Prototype unlocked、`4000380194435934` "+ %1 activation points"、`9686174736418781` No Bonus。
   - 或改 `.dic` 中该 hash 的文本（`pc/localisation/us/localisation/interface_outgame.dic`）。**全局生效**，若别处同用此 hash 会一起变。
3. **改图标**：改 #2371–#2374 的 `Icon`（指向 TUIResourceTexture #2366/#2368/#2370）。要单改某轴，先克隆共用的 TUIResourceTexture（还需新的 EXPR 导出路径，候选做法见 UDC-03）；原地改 #2366 会同时影响 Country 与 Coalition。#2368/#2370 也与 Example 共享（Example 无引用，影响较小）。
4. **改规则不是改这里**：要改变点数/槽/价/经验/可用量/原型解锁/合法组合，去 `TShowRoomDeckRuleManager` #121517、`TDeckRulesModifier`、`TDeckConstraints`、`TDeckAttributes`、`TShowRoomDeckSerializer` 等。本类只是展示资源，不会传导到规则，修改规则也不会同步这里。
5. **写回口径**：4 个字段保持 4 字节 import slot + IMPR 树 + components 的 EXPR 导出；不要用 `n.trans[322..325]` 的旧显示值，不要写 8 字节 OREF，也不要把 raw 改成另一个 slot 而不改路径。旧 `ndf.py` 的 `TransTableReference` 标签 / `set_scalar` 的 tran 显示只是 display-only。
6. **工具路线**：目前没有针对该类的专用编辑脚本。可照 JSON `reproduction` 用 `core/ndf.py`、`core/game_data.py`、`core/schema_audit.load_dic_index` 只读复算；写回 NDF 需要 lead 的容器构建工具并备份两个 ndfbin。改前备份；改后静态回读（1 实例 / 4 字段 / IMPR 4 条唯一 / EXPR 可达）。

最小复算：

```python
import sys, struct
sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TUIWargameDeckConstraintManager')       # 358
o = [x for x in n.objects if x.class_id == cid][0]             # #122190
pm = {p.id: p for p in n.properties}
print(o.top, o.offset, [(pm[pid].name, v.value) for pid, v in o.props])
# 4 个 raw = 322/323/324/325；按节点(token,slot,childCount) 走 IMPR 得 $/UI/Components/...Resource
```

## 6. 坑（按危险度）

1. **不是校验器**：`TUIWargameDeckConstraintManager` 管的是「约束提示 UI」，不是 `TDeckConstraints`/`ValidCombinations`/预算/合法组合；0 条 OREF 到规则层。改它不会开/关任何组合。
2. **E-001 误读**：raw 322–325 → IMPR → `$/UI/Components/{Country,Coalition,UnitType,Category}Resource`。`TRAN[322–325]` 的军衔图标名（Trained/TrainedTired/Hardened/HardenedTired）和 `schema_reference` 的 samples 都错。
3. **旧档「只有 4 个图标」不完整**：每个目标是带 `BonusToken`/`MalusToken`/`Icon` 的 `TUIWargameDeckConstraintUIResources`；文字才是主体。4 个 import 只有 4 个对象，不是 4 个 texture。
4. **资源名是复数，字段是单数**：每个字段 1 个引用、1/1；不是 List。4 轴只有轴级通用资源，不是 per-country / per-type。
5. **声明序 ≠ schema 字母序**：1952 Country、1953 Coalition、1954 UnitType、1955 Category（EXE 字段块同序）。改 NDF 用 prop id/名字，别按 `schema_reference.props` 顺序。
6. **共享纹理**：#2366 被 Country、Coalition、ExampleCountry 共用；#2368 被 UnitType、ExampleUnitType；#2370 被 Category、ExampleCategory 共用。原地改会连带改；要单改先克隆 texture（并处理 EXPR 导出/Icon 重指）。
7. **7 个 UI resource 对象不是 7 个目标**：4 个 live（#2371–#2374 被 import）+ 3 个 Example（#2365/#2367/#2369，0 refs/0 import）。没有 ExampleCoalitionResource。
8. **LocalisationHash 不是字符串**：必须查 `.dic`。未知 hash `4000399436337131`（ExampleCategory 的 BonusToken）在 4,230 个 `.dic` 里无条目；不能随便造 64 位数。改 `.dic` 文本是全局的。
9. **BonusToken 缺省不是 bug**：Country/Coalition 有 "Prototype units unlocked"；UnitType/Category 原版没有。它符合社区玩法（只有 nationality/coalition 解锁 prototype）——别机械补；要试看 UDC-04。且文案只是文案，不会改变真正的原型解锁。
10. **`.dic` 改错层/改错文件无效**：us 是 `pc/localisation/us/localisation/interface_outgame.dic`；`pc/localisation/dev/...` 也有词条，别只改 dev。VFS overlay 下同名文件取最新层。
11. **`UsefulnessMask=16793600` 未解码**，3 个 PNG 在 VFS 里按名 0 命中；不要以为改了 FileName 就必换图，先实验（UDC-03）。
12. **跨文件 import 不是 OREF**：只跟 OREF 的工具、闭包、`/unit` 看不到它；要用 IMPR+EXPR。别破坏 IMPR/EXPR 结构/路径。
13. **TSingleton 只有一个**：不要复制/删除/加第二个。删除它可能让原生单例取空（未测）；避免。
14. **不在 everything 的 375 类里找 components 的 UI 资源类**：`TUIWargameDeckConstraintUIResources` 只在 components.ndfbin；`TUIWargameDeckConstraintManager` 只在 everything.ndfbin。

## 7. 典型样本

```text
#122190 TUIWargameDeckConstraintManager  (top=True, class 358, offset 18082015)
  ResourcesForCountry   = IMPORT 322 → $/UI/Components/CountryResource   → components #2371
  ResourcesForCoalition = IMPORT 323 → $/UI/Components/CoalitionResource → components #2372
  ResourcesForUnitType  = IMPORT 324 → $/UI/Components/UnitTypeResource  → components #2373
  ResourcesForCategory  = IMPORT 325 → $/UI/Components/CategoryResource  → components #2374

components #2371 CountryResource:
  BonusToken=4000399436334621  MalusToken=4000392861505374  Icon=(2366, class 11)
components #2372 CoalitionResource:
  BonusToken=4000399436334621  MalusToken=256024401938011998 Icon=(2366, 11)
components #2373 UnitTypeResource:
  MalusToken=4000399705560926 Icon=(2368, 11)
components #2374 CategoryResource:
  MalusToken=4000399436339038 Icon=(2370, 11)
components #2366 TUIResourceTexture: UsefulnessMask=16793600; FileName string[127] = DeckBonusFlag.png
components #2368 TUIResourceTexture: UsefulnessMask=16793600; FileName string[128] = DeckBonusWeapon.png
components #2370 TUIResourceTexture: UsefulnessMask=16793600; FileName string[680] = DeckBonusYear.png
```

Example（unreferenced）：#2365 ExampleCountryResource、#2367 ExampleUnitTypeResource、#2369 ExampleCategoryResource；BonusToken 分别为 4000380194435934/4000380194435934/4000399436337131，MalusToken/Icon 与 Country/UnitType/Category 对应相同（**与 live 共用 Icon**）。

## 8. 证据与复算摘要

- **everything 指纹**：1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 1,996 属性 / 30,362 strings / 16,219 trans / 126,019 对象 / 30,258 top / 15,874 EXPR / 385,812 OREF（421 个 null 目标）。
- **实例**：classes[358]=`TUIWargameDeckConstraintManager`；`[o for o in n.objects if o.class_id==358]` 恰 [#122190]，top=True，offset 18082015；props pid 1952–1955，值 322/323/324/325，4/4 填充，0 多余。
- **IMPR**：328 slots；322=`$/UI/Components/CountryResource`、323=`CoalitionResource`、324=`UnitTypeResource`、325=`CategoryResource`；每 slot 全 everything 只用 1 次。`n.trans[322..325]` 显示的是军衔图标名（误读证据）。
- **UI 层**：components 48,651 B，SHA-256 `a03392ed…dd9e0`；115 类 / 730 属性 / 2,816 对象 / 841 top；EXPR 导出 → #2371–#2374；class 90 `TUIWargameDeckConstraintUIResources` 共 7 对象（4 live + 3 Example）；4 live 资源字段与 3 texture（见 §3）；components 的 OREF 入度：统计 #2366=3、#2368=2、#2370=2；4 live 资源=0。
- **本地化**：4,230 个 `.dic`（us 325 文件/11,992 键）全扫；已知 hash 各在 12 个 `.dic` 文件命中；#2369 的 4000399436337131 0 命中。
- **全 VFS**：12,093 `.ndfbin` 21 层 overlay，0 解析失败；`TUIWargameDeckConstraintManager` 类名仅 everything 出现 1 次；4 个 UI 路径的 import 仅 everything 的 322–325；Example* 0 import；31,263 内部路径无 DeckBonus*.png 文件名。
- **EXE**：`data/orig/WarGame3.exe.orig` 0x16098bc–0x1609974 字段名块（`TUIWargameDeckConstraintUIResources`, `BonusToken`, `MalusToken`, `TUIWargameDeckConstraintManager`, `ResourcesForCountry/Coalition/UnitType/Category`）；类名 0x16098f8、RTTI 名 0x1b81bf4/0x1b81c42；紧接 `%1\n%2`、`DC_FRMCOM/DC_FRMAND/DC_NAVDECK/…` 等牌组码/外局字符串。
- **RTTI**（re_rtti.txt）：L12660–12663 refptr<TUIWargameDeckConstraintUIResources> traits；L12675 class UIResources；L12676 class Manager；L12677 TSingleton<…>::Meta；L12693 field trait。
- **社区**：Steam 200-Page Guide（section 16）：三类特化 Nationality/Coalition、Type、Category；availability 与 prototype 仅限 nationality/coalition deck；Wargame Fandom Coalitions：Prototype Units Unlocked / 5+ Activation points / 20% more availability / restricted to selected coalition。仅作玩法语义旁证。
- **旧档更正**：[TDeckConstraints.md](TDeckConstraints.md) L265/L315、[TShowRoomNdfDeck.md](TShowRoomNdfDeck.md) L210、[TDeckAttributes.md](TDeckAttributes.md) L163 的「4 个 TRAN 图标 / 4 个 TransTableReference」应为「4 个 import → 4 个 TUIWargameDeckConstraintUIResources（Bonus/Malus/Icon）→ 3 texture」。其余命名陷阱（不是校验器）仍成立。

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 做法（摘要） | 期望 / 判断 |
|---|---|---|
| **UDC-01-locate-display-and-axis-mapping** | 把 us `.dic` 4 个 MalusToken 文本与 Prototype 文本改成唯一标记，进新建牌组界面依次选 国家/联盟/类型/年代 并截图；逐项回滚 | 4 条文案分别出现在对应轴；Prototype 仅国家/联盟出现。找不到则本类当前 build 未被消费或走别处 |
| **UDC-02-resource-field-read-and-swap** | 把 #2373.MalusToken 改 4000392861505374、Icon 改 #2366；看单位类型轴 UI 文字/图标；恢复后对 #2374 重复 | 轴级文案/图标随资源对象字段变化，证明 import→资源字段被消费、且轴级共享 |
| **UDC-03-shared-texture-and-clone** | 原地改 #2366.FileName 看 Country 与 Coalition 是否同时变；再克隆 #2366、建新 EXPR 导出、只改 #2371.Icon 指克隆体并改克隆体 | 原地改同时影响两轴（+Example）；克隆后解耦。验证共享与克隆路线 |
| **UDC-04-bonus-token-absence-and-prototype-unlock** | 删除/替换 #2371/#2372.BonusToken；给 #2373 加 BonusToken；建牌核对可选原型/可用量 | Bonus 文案随之变化；原型解锁与可用量不变（规则侧决定）；缺省=无奖励文案 |
| **UDC-05-localisation-hash-fallback** | 把 #2373.MalusToken 改成 4000399436337131（无 .dic）；记录显示；如可写入则加词条重试 | 记录未收录 hash 的 fallback；判断 ExampleCategory 的未知 hash 是历史遗留/运行时错误 |
| **UDC-06-rule-isolation** | 只改 UI 资源文字/图标，导出牌组比对点数/可用量/槽/价/经验；反向只改 ValidCombinations/TDeckConstraints | UI 资源与规则无耦合；ValidCombinations 仍 672、Modifiers 45 不变 |

细节和前置备份步骤见 JSON `tests`。本子 Agent **未运行**任何游戏内测试、**未改** NDF。

## 10. 未解问题（open questions）

1. **原生消费点未定位**：RTTI 只证 TSingleton + 字段 trait，EXE 只证类名/字段名块；哪个界面/函数读这 4 个字段，未反编译。是新建牌组的 bonus/specialization 选择页、牌组概览还是多人房限制？→ UDC-01。
2. **All / no bonus 选项没有对应资源**：本类只有 4 个固定轴；当选择 "All nations / All (no bonus) / 1986+ / No specialization" 时 UI 用什么（不显示还是别处资源）？具体到每个国家/联盟/特化/年代值是否另有资源？
3. **BonusToken 缺省语义**：Country/Coalition 有 'Prototype units unlocked'，UnitType/Category 没有；给它们加 BonusToken 会只是显示还是会被 UI 当作解锁提示？→ UDC-04。数据不证明玩法。
4. **ExampleCategory 未知 hash 4000399436337131**：4,230 个 `.dic` 无条目；是旧文案被删、占位还是漏本地化？ExampleCountry/ExampleUnitType 的 BonusToken 用 '+ %1 activation points' 与 live 不同，为什么？
5. **Example* 的用途**：3 个对象只有 EXPR 导出、无 NDF 引用；是模板/历史遗留/运行时按名字 fallback？为何没有 ExampleCoalitionResource？→ 无法从 NDF 证明。
6. **UsefulnessMask / PNG 真实资产**：`16793600`（0x01004000）语义未解码；3 个 `GameData:/Assets/2D/Interface/UseOutGame/DeckBonus*.png` 不在 VFS 内部路径中（按名 0 命中），实际怎样加载/替换未证。
7. **与大厅约束资源的关系**：`TUIWargameLobbyConstraintUIResources #93` 是另一套 14 字段的 `Icon_/Token_/Text_`；两者是否分别用于大厅和组牌 UI？`.dic` 中有 'National restrictions/Theme restrictions/Date restrictions/Select bonus' 等词，但 components/everything 的 NDF 字段中未找到这些 hash 的归属对象。
8. **是否仍然启用**：TSingleton/RTTI 只证可加载，不证当前 build 真的展示；若 UDC-01 全部找不到文案，可能为遗留资源。
9. **LocalisationHash 算法/新增词条方法**未研究；新增 UI 文案需 lead 提供字典工具。
10. **副作用/热更新**：同时改多轴、改全局 `.dic`、改后是否需重启游戏（或进不同菜单）未验。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2/§3；`docs/modules/DEEP_ERRATA.md` E-001；`docs/UNIT_SCHEMA.md` L617；`docs/NDF_DATA_GRAMMAR.md` §4.6 L372–413；`docs/modules/00-overview.md`、`03-visual.md`（UIResourceTexture 视觉层）、`05-identity-logic.md`。
- 数据只读：`data/ndf/everything.ndfbin`（SHA-256 6b829a65…9dc2c8）；`pc/ndf/patchable/ui/components.ndfbin`（SHA-256 a03392ed…dd9e0）；`pc/localisation/us/localisation/interface_outgame.dic` 等 4,230 个 `.dic`；`data/reports/schema_reference.json`（entry objects=1, props=4；TRAN samples 按 E-001 更正）、`data/schema/unit_schema/class_schema_all.json`。
- 逆向只读：`archive/shelved/reverse_engineering/re_rtti.txt` L12660–12693；`data/orig/WarGame3.exe.orig` 0x16098bc–0x1609974（字段名块）、0x16098f8 与 0x1b81bf4/0x1b81c42 的类名/RTTI 名称。
- 深档互证：`TShowRoomDeckRuleManager`（batch42，[md](TShowRoomDeckRuleManager.md)）、`TDeckConstraints`、`TDeckRulesModifier`、`TDeckAttributes`、`TShowRoomDeckSerializer`、`TShowRoomNdfDeckManager`、`TShowRoomNdfDeck`（各 `.md` / `.json`）。
- 社区：Steam Community, *200-Page Guide to Wargame: Red Dragon — Now what* (section 16) — https://steamcommunity.com/sharedfiles/filedetails/?id=247884292 ；Wargame Fandom, *Coalitions* — https://wargame.fandom.com/wiki/Coalitions （2026-12-22 经 web_search 摘录；web_fetch 超时，仅作玩法语义旁证）。
- 本轮复算脚本临时放在 `%TEMP%`（全量 OREF 入度/IMPR/VFS/字典扫描），未写入仓库其它文件。
