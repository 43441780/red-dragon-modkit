# TShowRoomNdfDeckManager · 展示厅 NDF 牌组管理器

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-showroomndfmanager` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用 / 全部取值 = 全量只读复算；运行语义未实机）
>
> 机器可读版：[data/modules/deep/TShowRoomNdfDeckManager.json](../../../data/modules/deep/TShowRoomNdfDeckManager.json)。数据源：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象）。只读分析：未启动游戏、未改 NDF、未改其它文件。

## 0. 一句话

**`TShowRoomNdfDeckManager` 是 ShowRoom（军械库／组牌界面）的静态预置牌组索引单例**：全库唯一对象 **#122357**（class_id 361，top-level），唯一字段 `DecksByNation` 是一张 **2 个阵营 key × 各 3 副 `TShowRoomNdfDeck`** 的 `MapList`——`0 → [US Battlegroup, BLUFOR Naval Deck, BLUFOR Starter Deck]`，`1 → [Soviet Battlegroup, REDFOR Naval Deck, REDFOR Starter Deck]`。它 **0 条对象入边**（RTTI 为 `TSingleton`；没有 NDF 对象引用它）、**6 条对象出边**，是 6 副内建牌组 → 160 个包 → 162 个单位引用的唯一索引入口。

```text
TShowRoomNdfDeckManager #122357  (top=True, class_id 361, TSingleton; 1 field; 0 in-edges, 6 out-edges)
  DecksByNation : MapList[2]   (TWargameNationalite::Type -> evector<refptr<TShowRoomNdfDeck>>)
    ├─ 0 (BLUFOR) → [ #122274 US Battlegroup (43 packs),
    │                  #122222 BLUFOR Naval Deck (9),
    │                  #122191 BLUFOR Starter Deck (30) ]
    └─ 1 (REDFOR) → [ #122318 Soviet Battlegroup (38),
                      #122264 REDFOR Naval Deck (9),
                      #122232 REDFOR Starter Deck (31)
                        UnitPacks[17] → #122250 → MainUnit #19915 Unit_T34_85M1 ]
```

## 1. 全貌、唯一实例、声明属性

| 项 | 值 |
|---|---|
| 类名 / class_id | `TShowRoomNdfDeckManager` / **361**（`n.classes[361]`；359=Deck、360=DeckPack、361=Manager、362=Serializer） |
| 实例数 | **1**（schema_reference `objects=1`） |
| 唯一对象 | **#122357**，top-level=True，object offset **18,091,735**，记录 **148 B**（到 #122358 offset 18,091,883） |
| 声明属性 | **1**：PROP **1966** `DecksByNation`（该 class_id 只有这一条 PROP） |
| 实例填充 | 1/1（100%）；0 个未声明属性 |
| 字段类型 | `MapList`（NDF 0x12）＝ `TFastHashMap<TWargameNationalite::Type, evector<refptr<TShowRoomNdfDeck>>>` |
| 取值 | `key 0 → [122274, 122222, 122191]`；`key 1 → [122318, 122264, 122232]`（2×3=6） |
| 入边 / 出边 | **0** / **6**（到 6 个不同 `TShowRoomNdfDeck`，class 359） |
| 名字类字段 | **无**：没有 NameToken / ClassNameForDebug / `_ShortDatabaseName` / DescriptorId |
| import / export | 0 个 import 字段；0 条 EXPR 导出（15,874 个导出里无 id 122357） |
| RTTI | `TShowRoomNdfDeckManager` + `TSingleton<TShowRoomNdfDeckManager>::Meta`（`re_rtti.txt` L8173–8174） |
| 原生属性 trait | `TPropertyFastAndDumbReadWriteField<TFastHashMap<W4Type<TWargameNationalite>, evector<refptr<TShowRoomNdfDeck>>>>`（L8190） |
| 全 VFS | 12,093 个 `.ndfbin` 中只有 `everything.ndfbin` 的类名/属性名/strings/trans 里出现本类或 `DecksByNation` |
| 一句话职责 | “按阵营给出 3 副预置 NDF 牌组”的一张有序查找表；不管规则、不管合法性、不是牌组内容 |

**对象块布局（不要和其它单例混淆）**

```text
#122190 TUIWargameDeckConstraintManager  (top, 4 个资源列表；无对象边)
#122191 … #122356  = 6 个 TShowRoomNdfDeck + 160 个 TShowRoomNdfDeckPack (交替；6 deck 都 top=True，160 pack 都 top=False)
#122357 TShowRoomNdfDeckManager           (top)   ← 本类
#122358 TShowRoomDeckSerializer           (top)   ← 词表/上限单例
#122359 …          TDynamicCampaignEventDescriptor …
```

- 122190–122358 共 169 个对象：`TUIWargameDeckConstraintManager` 1 + `TShowRoomNdfDeck` 6 + `TShowRoomNdfDeckPack` 160 + `TShowRoomNdfDeckManager` 1 + `TShowRoomDeckSerializer` 1。
- PROP id 也能看出边界：359 占 1956–1959 与 1964–1965（6 个），360 占 1960–1963（4 个），**361 只占 1966（1 个）**，362 占 1967–1977（11 个）。
- 全库 30,258 个 top-level 对象之一；`TOPO` 含 #122357。没有 `ClassNameForDebug` 可搜，按 id / class 查找。

## 2. 唯一字段 `DecksByNation`（PROP 1966）

**类型**：NDF 是 `MapList`（type id 0x12 / 18）；RTTI 的字段 trait 是 `TFastHashMap<W4Type<TWargameNationalite>, evector<refptr<TShowRoomNdfDeck>>>`。所以语义是：

```text
DecksByNation : Map< side -> List<ref TShowRoomNdfDeck> >
  key   = Int32 TWargameNationalite::Type ：0=BLUFOR(NATO/OTAN)，1=REDFOR(PACT)
  value = 有顺序的 TShowRoomNdfDeck 引用列表（每侧 3 副；顺序 Battlegroup → Naval → Starter）
```

- **key 是“阵营”，不是国家**：RTTI 的 `W4Type<TWargameNationalite>` 与 `TShowRoomDeckSerializer.Nationalities=[0,1]`、六副 deck 的 `Nationality`（REDFOR 三副=1、BLUFOR 三副缺省）互证。**不要写 "US"/"URSS" 这类国家码**——那属于 `TShowRoomNdfDeck.ConstraintCountry` 和 serializer 的 `CountriesNATO/CountriesPACT`。
- **MapList 的 NDF 结构**（本对象 raw）：`type 0x12`、`count 2`；每个 entry 是 `(Int32 key, List value)`；List 元素是 `ObjectReference`（`0x09` + `0xBBBBBBBB` + `(object_id, class_id)`）。读 `x.value` 得到 `(122274, 359)`：**id 是 `[0]`，class_id 是 `[1]`**；不要拿 `[1]` 当 id。
- 本对象 raw 开头可复核：`69 01 00 00 ae 07 00 00 12 00 00 00 02 00 00 00 02 00 00 00 00 00 00 00 11 00 00 00 03 00 00 00 09 00 00 00 bb bb bb bb a2 dd 01 00 67 01 00 00 …`（class 361 → prop 1966 → MapList → 2 → key 0 → List → 3 → OREF 122274,class 359 …）。
- 全库扫描：**没有** ObjectReference 指向 #122357；也**没有** import slot / EXPORT 名字指向它。UI 层（components/managers/logicmanagers.ndfbin）的所有 ShowRoom 对象、以及其它 12,092 个 `.ndfbin` 都不含本类/字段名字符串。它能被用只可能是原生代码通过 `TSingleton<TShowRoomNdfDeckManager>` 取（RTTI 证型；未反编译调用点）。

```text
DecksByNation =
  (0, [ #122274 US Battlegroup (43), #122222 BLUFOR Naval Deck (9), #122191 BLUFOR Starter Deck (30) ])
  (1, [ #122318 Soviet Battlegroup (38), #122264 REDFOR Naval Deck (9), #122232 REDFOR Starter Deck (31) ])
```

## 3. 六副预置牌组（按 manager 的 key / 列表顺序）

| key | idx | deck id | 显示名（NameToken hash，us .dic） | packs | Nationality | ConstraintUnitType | ConstraintCategory | ConstraintCountry | pack id 区间 |
|---:|---:|---:|---|---:|---|---|---|---|---|
| 0 | 0 | 122274 | US Battlegroup (`53985045533443`) | 43 | 缺（=0） | Armored | 1980 and less | US | 122275–122317 |
| 0 | 1 | 122222 | BLUFOR Naval Deck (`221122246063998367`) | 9 | 缺（=0） | Naval | 缺 | — | 122223–122231 |
| 0 | 2 | 122191 | BLUFOR Starter Deck (`221122185968010655`) | 30 | 缺（=0） | None | 1986 and later | — | 122192–122221 |
| 1 | 0 | 122318 | Soviet Battlegroup (`221122745301619459`) | 38 | 1 | Armored | 1980 and less | URSS | 122319–122356 |
| 1 | 1 | 122264 | REDFOR Naval Deck (`221122246064063438`) | 9 | 1 | Naval | 缺 | — | 122265–122273 |
| 1 | 2 | 122232 | REDFOR Starter Deck (`221122185968075726`) | 31 | 1 | None | 1986 and later | — | 122233–122263 |

- 两侧同序 **Battlegroup → Naval → Starter**；这既不是 id 序，也不是字母序。id 升序是 BLUFOR Starter → BLUFOR Naval → REDFOR Starter → REDFOR Naval → US Battlegroup → Soviet Battlegroup。**不要把 id 序当显示序**。
- 合计 43+9+30 = 82（key 0）+ 38+9+31 = 78（key 1）= **160** 个 pack。六个 deck 的 `UnitPacks` 区间互不重叠、每包入度=1。
- 六个 `TShowRoomNdfDeck` 全部 top-level；无 `ClassNameForDebug/_ShortDatabaseName/DescriptorId`；显示名只在 `NameToken`（LocalisationHash，6 个唯一 hash）。它们的 6 个字段明细见 [TShowRoomNdfDeck.md](TShowRoomNdfDeck.md) / [TShowRoomNdfDeckPack.md](TShowRoomNdfDeckPack.md)。
- **T-34 样本**：`#122357.DecksByNation{1}[2]` → `#122232 REDFOR Starter Deck` → `UnitPacks[17]` → `#122250 TShowRoomNdfDeckPack` → `MainUnit #19915 Unit_T34_85M1`（`ExperienceLevel=1`，无运输）。这是 T-34 家族在 160 包里的唯一入口。`Unit_T34_85M #19914` 不在预置包里。

## 4. 引用关系（谁引用它 / 它引用谁）

### 4.1 直接出边：6 → TShowRoomNdfDeck

- 2 个 key × 各 3 个元素 = **6 条** ObjectReference，目标 class_id 全 = 359。6 个目标互不相同（122274 / 122222 / 122191 / 122318 / 122264 / 122232），且全库入度各 = 1（唯一来源就是本对象）。
- 本类**没有别的出边**：不直接引用 `TShowRoomNdfDeckPack`（要经 deck.UnitPacks）、不引用单位/模块/选择器，也不引用 serializer / rule manager / constraints / deck attributes。
- 每个 deck 的后续：`UnitPacks` 的 160 个元素 → 160 个 `TShowRoomNdfDeckPack` → 190 条 OREF → 162 个不同单位（139 个主单位 + 21 个 OptionalTransport + 2 个 OptionalSuperTransport，三集合无交集；139 主单位 = 136 `TUniteAuSolDescriptor` + 3 `TUniteDescriptor` FOB）。完整 BFS（有效目标）：level1=6 deck，level2=160 pack，level3=162 units；含自身的全部可达对象 **13,211** 个 / 180 类 / 最大深度 18（level4 1,398 个，主要是 ModuleSelector 958、UI 资源纹理 185、外观模块 137 等）。

### 4.2 入边：**0**

- 全库 126,019 对象 / 385,812 个 ObjectReference 值（385,391 个有效目标 + 421 个 `0xFFFFFFFF` null 哨兵）递归扫描：**没有任何对象引用 #122357**，指向 class 361 的入边也是 0。
- **0 条 import**：本对象没有任何 `0x09+0xAAAAAAAA` 值；全库 328 个 IMPR 路径中也没有指向本类的路径。**0 条 EXPORT**：15,874 个导出的 object id 中无 122357，因此别的 NDF 层不能按 `$/GFX/Everything/…` 这种路径 import 它。
- 全 VFS 12,093 个 `.ndfbin`（`game_data.GameData` 的 21 层 overlay，0 解析失败）里只有 `everything.ndfbin` 含 `TShowRoomNdfDeckManager` / `DecksByNation` / `NdfDeck` 字样；UI 层 `components.ndfbin` 的 `TUIWargame2ShowRoomResources #2400`、`TUIWargame2ShowRoomMainContainerResource #2401`、`managers.ndfbin` 的 `TUIWargame2ShowRoomManagerHandler #2` 均没有字段/import 指向本类。
- **所以“谁引用它”只有两种可能：原生 C++ 通过 TSingleton 取；或者它根本没被读。** RTTI 证型 + 必填字段说明它被 NDF 系统读入，但调用点未反编译。不要因为入边=0 就把它当垃圾数据删掉。

### 4.3 入度 0、值共享 0 —— 明确“不相关”的邻表

| 邻表 / 对象 | 与 manager 的关系 |
|---|---|
| `TShowRoomNdfDeckPack` (160) | 非直接；要经 `TShowRoomNdfDeck.UnitPacks` 才到 |
| `TShowRoomDeckSerializer #122358` | 同块 top-level 邻居；**0 对象边**。值共享：`Nationalities=[0,1]` 与本类 key 同枚举；CountriesNATO 17 / CountriesPACT 9 / Coalitions 12 / UnitTypes 7 / Categories 3 / 3 个上限字段（MaxNbTransports 32、MaxNbSuperTransports 16、MaxExperienceLevel 5）均非本类字段 |
| `TShowRoomDeckRuleManager #121517` / `TDeckRulesModifier` | **0 对象边**；规则（激活点/卡位/经验）在那边，不在 pre-set 索引上 |
| `TDeckConstraints`（672 行） | **0 对象边**；不要用玩家牌组合法性去校验这 6 副牌（两副 Starter 的 None / 1986+ 在约束里 0 行） |
| `TDeckAttributes #121331` | **0 对象边**；只有 token 词表 |
| `TWargameDecks #121471.DefaultDeckByNation` | 同枚举 key（0/1）的**另一张** map：值是 `TWargameNationDeck #121447` 与 `#121467`（标题 “Start NATO Deck” / “Start Pact Deck”）。是战役/默认牌组，不是这 6 副 NDF 展示厅牌组。**名字很像，别改错对象。** |
| `TUIWargameDeckConstraintManager #122190` | 相邻 top-level，4 个资源列表；0 对象边 |
| `TWargamePlayerShowRoomDecks@ProfileWargame` | **EXE 里的玩家 profile 类型**（不在 everything.ndfbin）。字段串：FavouritePreMadeDeckIndex、FavouriteCustomDeckIndex、FavouriteRandomDeckIndex、FavouriteDeckType、MissionDeckList、CustomDeckList、CustomDeckIndex。另有 RTTI `TFastHashMap<unsigned, refptr<TShowRoomNdfDeck>>`。0 条 NDF 对象边。 |
| 单位 / 模块 / 选择器 | 不直接引用；T-34 的 295 对象闭包不含本类。manager 是与单位树并列的全局根。 |

## 5. 它到底在干嘛：ShowRoom 语境与“预置 / 起始牌组”线索

> 本节从“证据”到“语义推断”分开写：**下面的语义推断都未实机**。

**确定的语境（EXE / 数据）：**

- **ShowRoom = 军械库/组牌界面**（不是 Mod Toolkit 的 Showroom 标签页，也不是 showroom 3D 场景）。EXE 有一整套 `TShowRoom*` 类型：`TShowRoomArmory`、`TShowRoomDeckBuildingScreen`、`TShowRoomUnitSpawnManager`、`TUIWargame2ShowRoomManagerHandler`、`TUIWargame2ShowRoomDeckLine`、`TUIWargame2ShowRoomResources`、`TWargameShowRoomLogicManagerHandler` 等（`TShowRoomDeckRuleManager` 深档也把同族单例解释为“玩家军械库/展示厅 → 建立牌组”的规则层）。
- **us .dic 的界面文案**（325 文件 / 11,992 键）：`Starter Decks`（258524132264163102）、`Random PreMade Deck`（511222701369385813）、`Random Custom Deck`（511222687464743765）、`BLUFOR Decks`（4039439532024536）、`REDFOR Decks`（4039439532208990）、`Custom Decks`、`Saved decks`。帮助文本说：
  > “When the deck name appears in white, the deck is a starting deck and it cannot be deleted. However, you can duplicate it and edit it by using the Copy button.”
  >
  > “This deck is read-only. You may copy it from your deck list in order to edit its content at will.”
- **六副名字**全是 `… Starter Deck` / `… Naval Deck` / `… Battlegroup`。`TShowRoomNdfDeck` 自身没有任何“isStarter/isReadOnly”标志——只读/起始身份只能来自“它不是玩家 profile 列表里的对象，而是由 NDF manager 索引”这一点（或另外的代码规则）。
- **玩家侧配套**：`TWargamePlayerShowRoomDecks` 有 `FavouritePreMadeDeckIndex`（还有 FavouriteCustomDeckIndex / FavouriteRandomDeckIndex / FavouriteDeckType）、MissionDeckList / CustomDeckList / CustomDeckIndex，说明玩家会“收藏预置牌组”并把它作为索引。最自然的解释是这个 index 指向 manager 的预置牌组列表（按 side 各数还是全局 6 个摊平，未证）。
- **社区旁证**：Quarter To Three 的 WGRD 讨论帖（2014）说 AI 默认使用 “Random PreMade deck”，即 “one of the Starter decks at random (presently there is only 1)”；ModDB 的 Airland Dragon 截图里游戏设置出现 `Soviet Battlegroup` 名字；Steam 讨论有人称当前 “there are 4 default decks … pre-made decks”。（2014 年只有 1 副 starter，现在是 6 副数据；UI 到底显示 4 还是 6 待测。）

**推断（待 MGR-01/05）：** `DecksByNation` 最可能就是 Deck 菜单的 **Starter Decks 列表**（每侧 3 副，白名只读、Copy 可改）与 AI 的 **Random PreMade Deck** 的候选池。二者可能共用同一张表。没有反编译到调用点，不能当结论。

**“Ndf” 前缀：** 6 副预置牌组来自 `everything.ndfbin` 的静态数据，manager 是它们的根；玩家保存的 ShowRoom 牌组走 profile 的 `TWargamePlayerShowRoomDecks`（decks 类型仍是 `TShowRoomNdfDeck`）。这也是“为什么叫 Ndf…Manager”的最合理解释（未证）。

## 6. 怎么用 / 怎么改

1. **定位**：`core/ndf.py` 读 `data/ndf/everything.ndfbin`，`cid = n.classes.index('TShowRoomNdfDeckManager')` → **361**；该类只有一个对象 **#122357**，top-level。它不是模块，不挂在任何单位的 `Modules` 链里；`/unit` 从 T-34 也走不到它；无 debug 名可搜。用 class 或 id 直接取。
2. **读出六副牌**（本轮复核脚本）：

   ```python
   import sys; sys.path.insert(0, 'core'); import ndf
   n = ndf.load('data/ndf/everything.ndfbin')
   o = [x for x in n.objects if x.class_id == n.classes.index('TShowRoomNdfDeckManager')][0]
   pid, val = o.props[0]                      # (1966, MapList)
   for k, lst in val.items:                   # k=Value(Int32), lst=Value(List)
       print(k.value, [x.value[0] for x in lst.items])   # 0 [...] ; 1 [...]
   ```
   `x.value` 是 `(object_id, class_id)`，`[0]` 是对象 id。不要直接打印成 `TRAN[n]`；本字段类型是 MapList，没有 TRAN 参与。
3. **换顺序 / 换归属**：改这两个 list 的元素顺序，或把一个 deck id 的 ObjectReference 从 key0 的 list 挪到 key1。原版两 key 各 3 个、同序 Battlegroup → Naval → Starter；顺序是否被 UI 尊重未知（MGR-03）。
4. **加一副新牌组**：先 clone `TShowRoomNdfDeck`（新对象 id）+ **深克隆**它的 n 个 `TShowRoomNdfDeckPack`（新 id，别共享原 pack；单包的 MainUnit / ExperienceLevel / OptionalTransport / OptionalSuperTransport 见 [TShowRoomNdfDeckPack.md](TShowRoomNdfDeckPack.md)），改 `NameToken`（LocalisationHash，需 .dic 有词条或新词条）/`Nationality`/`Constraint*`；然后把**新 deck id** 追加进目标 key 的 list，保持 deck top=True。原版六个 deck 都不共享包、每包入度=1；只 clone deck 而共享原 packs 会破坏不变量（是否可运行未测，SND-06）。
5. **移动牌组到另一侧**：同时改 manager 列表归属与 `TShowRoomNdfDeck.Nationality`（原版 key1 三副写 1，key0 三副缺省=0）。两处冲突时谁权威未测（MGR-02）。
6. **删除牌组**：从 list 移除那个 ObjectReference 即可；deck 与 packs 对象仍在（top-level deck 可能仍被别的路径看到 / 或变孤儿）。**不要**为删一个 deck 去删对象——所有对象 id 是数组下标，牵一发动全身。若要彻底删，先 clone 到实验副本再做重排/重编号。
7. **改 key / 加 key**：原版只有 0 与 1。不要写 key=2 或国家字符串；serializer.Nationalities 目前 [0,1]。**缺 key、空 list、MapList[0]/只留一个 key 的行为都没测**（MGR-04）；最安全是保持两个 key 与每侧非空。
8. **不要克隆 manager、不要挂它**：`TSingleton<TShowRoomNdfDeckManager>` 按类型取单例；多出来的 clone 不会被消费者看到。修改原 #122357 自身是唯一有效的改法。
9. **写回注意**：`core/ndf_edit.py` 的 `NdfEditor.set_scalar` 只支持等大小标量，不能直接改 MapList/引用列表。改结构需要能改 List/OREF 的写回通道（对象式编辑器 / 专用 patch），并在写回后重新解析校验；本轮只读分析未做写回实验。**不要手工对 MapList 做同长度假设的裸 patch**。
10. **验证**：全库引用扫描确认（manager 6 条出边 → 6 个不同 TShowRoomNdfDeck；每个 deck 入度 1；160 包各入度 1；无悬空；manager 不在任何 unit 模块闭包）；然后走 §8 的 MGR 测试做 A/B。

**不要改错层**：牌组规则/预算/槽位在 `TShowRoomDeckRuleManager` + `TDeckRulesModifier` + `TDeckConstraints`；成员池/上限在 `TShowRoomDeckSerializer`；卡内容在 `TShowRoomNdfDeck.UnitPacks` / `TShowRoomNdfDeckPack`；单位数值在 `TUniteAuSolDescriptor` 本体。本类只管“六副牌怎么分阵营、以什么顺序被索引”。

## 7. 坑

1. **“Nation” 是阵营，不是国家。** `DecksByNation` 的 key 是 `TWargameNationalite`（0=BLUFOR／1=REDFOR）；不是 `MotherCountry`、不是 `ConstraintCountry`。写 `"US"` 或 `"URSS"` 到 key 会把 MapList 写坏。
2. **只有一个字段。** 不要臆造 `DefaultDecks`、`Selection` 等：“默认牌组” `TWargameDecks #121471.DefaultDeckByNation`（→ `TWargameNationDeck #121447/#121467`）是另一个类的另一张 map，同枚举 key ≠ 同一张表。
3. **入边 0 不是说没人用。** 它是 TSingleton；RTTI 证型，数据也在 TOPO 里。别删；别克隆当新 manager。
4. **manager 本身没有名字。** 无 NameToken/ClassNameForDebug/DescriptorId；想让界面显示名称要改 deck 的 `NameToken`。它自己也不是 `/unit` 能打开的对象。
5. **MapList 的旧审计是漏报。** `archive/shelved/bigmek_data/schema/component_audit.json` 把 `DecksByNation` 的 `refs` 记成 `[]`、sample 记成 `None`（旧分析器没展开 MapList）。本轮权威：6 条 ObjectReference、6 个目标、2 个 key。
6. **ObjectReference 的 tuple 是 `(object_id, class_id)`。** 先取 `[0]`；`[1]` 是 359 不是任何对象 id。
7. **顺序不是 id 序。** key0 = `[US Battlegroup, BLUFOR Naval Deck, BLUFOR Starter Deck]`；key1 = `[Soviet Battlegroup, REDFOR Naval Deck, REDFOR Starter Deck]`；id 升序是 Starter→Naval→Starter→Naval→Battlegroup→Battlegroup。重排可能改变 UI/收藏下标（未测，MGR-03）。
8. **六副互不共享。** 2×3 个 id 各不相同；每 deck 入度 1；每个 deck 的 160 个包也不重叠、每包入度 1。不要把一个 deck 挂两边或让两副 deck 共用一个 pack（均未测）。
9. **key 与 deck.Nationality 是两份阵营信息。** 原版一致（key1→1，key0→缺省）；冲突优先级未测。换侧同时改两处。
10. **不要用 TDeckConstraints / rule manager 校验预置牌组。** 0 对象边；两副 Starter 标 1986+ 但内容有 1955/1960 单位，US Battlegroup 标 USA 却有 ROK/FR/ANZ，两副 Naval 无 Category。它不遵守玩家牌组规则——别为了“一致”删卡。
11. **删引用 ≠ 删对象。** 从 list 移除后 deck/pack 仍在（top=True 的 deck 可能仍存在）；删对象会动 id 数组。加 deck 要 clone + 深克隆包 + top-level。
12. **不要碰 key 集合 / 空 list。** 没有“空列表=关一侧”或“缺 key=回退默认”的已知语义；新增 key 也未必认（serializer.Nationalities=[0,1]）。先测 MGR-04。
13. **ShowRoom 不是 Toolkit 的 Showroom tab，也不是地图里的 showroom 场景。** 本游戏的 ShowRoom=军械库/牌组编辑（`TShowRoomDeckBuildingScreen` 等）；`TShowRoomDeckRuleManager` 深档也是这个口径。
14. **别与玩家 profile 的 `TWargamePlayerShowRoomDecks` 混。** 那个类型有 `FavouritePreMadeDeckIndex` / `MissionDeckList` / `CustomDeckList` 等，存玩家的牌组/收藏；本类的 6 副是 NDF 里的只读起始/预置。`FavouritePreMadeDeckIndex` 是否按本表顺序下标未测。
15. **全 VFS 只有 everything 有这个类名，不等于没人用。** EXE 的 ShowRoom 界面 C++ 类很多；原生代码可能直接读 TSingleton。全 VFS 扫描排除了“别的 NDF 按名/import 引用”，不能排除 C++。
16. **旧实验（历史）**：2026-11-27 改 `TShowRoomNdfDeckPack.MainUnit`（M35→clone）后战斗界面卡组栏没有正常展开（只剩 MISIAI CP 一张）——当时判断可能是改到了 showroom 牌组而非战斗默认牌组，未复现。别把本表的 6 副预置当“战斗默认牌组”的唯一定义。

## 8. 证据（数字怎么来的）

- **数据库指纹**：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 30,258 top-level。
- **类/对象**：class_id **361**，类对象仅 `#122357`；top=True；offset 18,091,735；下一对象 #122358 offset 18,091,883 ⇒ 记录 148 B。无 debug/short/DescriptorId。
- **声明属性**：`class_id==361` 的 PROP 只有 **1966 DecksByNation**；fill 1/1；无未声明属性。邻近 PROP 边界：359→1956–1959,1964–1965；360→1960–1963；361→1966；362→1967–1977。
- **值**：MapList count 2：key0=0→List 3 → OREF `(122274,359),(122222,359),(122191,359)`；key1=1→List 3 → OREF `(122318,359),(122264,359),(122232,359)`；raw 记录可复核（`69 01 00 00 ae 07 00 00 12 00 00 00 02 00 00 00 …`）。
- **入/出边**：全库 126,019 对象、**385,812** 个 OREF 值递归扫描（385,391 有效目标 + 421 个 null 0xFFFFFFFF）；入边 **0**；出边 **6**（6 个不同 TShowRoomNdfDeck，class 359，全 top-level，全部入度 1）。EXPR 15,874 条无 122357；IMPR 328 路径无本类；manager 无 import 值。
- **下游**：1→6 deck→160 pack→162 单位（159 TUniteAuSolDescriptor + 3 TUniteDescriptor；139 主单位 + 21 OT + 2 OST，互不交；主单位=136 AuSol+3 FOB）；完整有效闭包 13,211 对象 / 180 类 / 最大深度 18；level4 1,398。
- **邻域**：122190–122358 共 169 个对象：`TUIWargameDeckConstraintManager`×1、`TShowRoomNdfDeck`×6、`TShowRoomNdfDeckPack`×160、`TShowRoomNdfDeckManager`×1、`TShowRoomDeckSerializer`×1。
- **EXE 字符串**：0x15bb3c4 `TShowRoomNdfDeckManager`（3 处总：0x15bb3c4, 0x1adb3e8, 0x1adb42a）、0x15bb3dc `DecksByNation`（全 EXE 1 次）；区块前后是 deck/pack 与 TDeckRulesModifier。`TWargamePlayerShowRoomDecks` 字段串在 0x15e5e30–0x15e5f50。TShowRoom* 界面类大量存在（见 §5）。
- **RTTI**：`re_rtti.txt` L8171–8177（Pack/Deck/Manager/TSingleton、RuleManager）、L8133–8140（map/list traits）、L8190（字段 trait）、L11031–11058 / L12085（profile 的 `TFastHashMap<unsigned,refptr<TShowRoomNdfDeck>>` 等）；`TSingleton<TShowRoomNdfDeckManager>::Meta` 证原生单例。
- **全 VFS**：`game_data.GameData` 21 层 overlay，12,093 `.ndfbin` 解析 0 失败；类名/strings/trans/属性名只命中 `everything.ndfbin`。UI 层 files 的 ShowRoom 资源对象（components #2400/#2401、managers #2、logicmanagers #3）无引用/import 到本类。
- **词典**：us .dic 325 文件 / 11,992 键：6 个 NameToken 解出（见 §3）；`Starter Decks`、`Random PreMade Deck`、`BLUFOR/REDFOR Decks`、`Read-only / starting deck` 帮助等是 UI 线索。
- **旧审计**：`archive/shelved/bigmek_data/schema/component_audit.json` 的 `refs=[]`/`samples=['None']` 是旧工具没展开 MapList 的漏报（本轮否决）。
- **schema_reference**：objects=1，props 仅 `DecksByNation`（MapList, used 1/total 1, sample Map[2]）；`class_schema_all.json` L10617 同。

## 9. 实验规格（全部 not_run，交 lead 统一测试通道）

| id | 验证什么（提要） | 结果 |
|---|---|---|
| **MGR-01-consumer-and-starter-list** | 谁读它：Deck 菜单 Starter Decks / 白名只读 / 数量（6 还是 4）/ AI Random PreMade Deck；追加 clone 新 deck 是否出现、移除 #122232 是否消失、改 NameToken 是否跟随。 | not_run |
| **MGR-02-key-vs-deck-nationality** | 把 #122232 在 key 间移动、只改 deck.Nationality、同一 deck 挂两个 key、给 BLUFOR deck 写 Nationality=1：看哪一侧出现/可否开战/重复或报错。 | not_run |
| **MGR-03-order-and-favourite-index** | 反转 key0 的 3 副 / 移到末尾 / append 新 deck；看菜单顺序；保存 FavouritePreMadeDeckIndex 后重排看收藏是否串到另一副。 | not_run |
| **MGR-04-missing-keys-empty-lists-duplicates** | 清空 key1、删 key1、MapList[0]、加 key 2/99：空列表/回退/忽略/崩溃；新增枚举 key 是否进 UI。 | not_run |
| **MGR-05-ai-random-premade-pool** | 遭遇战 AI = Random PreMade Deck；追加一个显著新 deck 后多次看 AI 是否抽到；只留一个/两侧数量不等时看分布。 | not_run |

完整 what（A/B/C… 臂与判据）在 JSON `tests`。

## 10. 未解问题

1. **谁在运行期读 `DecksByNation`**：Deck 菜单的 Starter Decks？军械库 ShowRoom 预置牌组页？AI 的 Random PreMade Deck？还是全部？RTTI/EXE 只证 TSingleton 与字段，未反编译；全 VFS 无其它 NDF 引用。→ MGR-01/05。
2. us .dic 的 white starting deck/只读帮助是否就是这 6 副 NDF 牌组的身份？Steam 玩家说只有 **4 副** default decks，而数据有 6 副——UI 实际显示几副？是否排除 US/Soviet Battlegroup？→ MGR-01。
3. `TWargameNationalite` 是否严格只有 0=BLUFOR / 1=REDFOR 两个值？0 蓝/1 红由 serializer.Nationalities、deck.Nationality 与名字互证，但未实机确认；还有其它枚举值吗？
4. 缺 key（只留 0 或 1）、空列表、MapList[0]、新增 key 2/99 的行为：空、回退、崩溃还是忽略？→ MGR-04。
5. 两个 key 内的列表顺序（Battlegroup→Naval→Starter）是否有显示意义？还是被 UI 的排序/筛选覆盖？→ MGR-03。
6. key 与 `TShowRoomNdfDeck.Nationality` 冲突时哪个权威？为何两处都存阵营？→ MGR-02。
7. `FavouritePreMadeDeckIndex` 是否按本表列表下标（每侧 0–2，还是 6 副摊平 0–5）？重排 manager 会让收藏指向别副/失效吗？→ MGR-03。
8. AI 的 Random PreMade Deck 是否就是这 6 副（或 4 副）？还是另一套表？→ MGR-05。
9. 为什么叫 “DecksBy**Nation**” 而 key 是阵营（TWargameNationalite / side）？是引擎里 Nation 的历史用法吗？
10. “Ndf” 是否指“来自 everything.ndfbin 的静态 NDF 预置牌组”（相对 profile 的 TWargamePlayerShowRoomDecks）？玩家 Copy 出来的牌组是否仍用 `TShowRoomNdfDeck` 类（RTTI 有 `TFastHashMap<unsigned, refptr<TShowRoomNdfDeck>>`）？
11. 为什么恰好 6 副（每侧 Battlegroup/Naval/Starter，Battlegroup 只有 US/USSR）？人工配置、构建脚本、还是版本累积？更新会覆盖吗？
12. 同 deck id 出现两次 / 同时挂两边 / 空列表是否合法？克隆时共享 packs 是否可接受？→ MGR-02/04、SND-06。
13. 改/删这 6 副预置，会影响玩家 Copy 出来的自定义牌组、旧存档的 FavouritePreMadeDeckIndex、导出牌组码、教程/成就引用吗？
14. 本类无 EXPR、无 import、无 NDF 其它层引用；EXE 是否还有按类名字符串/反射的查找？`re_xrefs.pkl` 没有 0x15bb3dc 的 xref，但该表也不覆盖数据引用，所以**不能**据此说代码没用它。
15. 与 `TShowRoomDeckSerializer.Nationalities`（当前 [0,1]）是否必须同步？新增 side 还要动哪些表（TDeckAttributes.MapFaction*、RuleManager.ModifiersForAlliance、TDeckConstraints 等）？

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准，L27–52）。
- `data/reports/schema_reference.json` → `TShowRoomNdfDeckManager`（objects=1；1 prop `DecksByNation` MapList）及邻表 `TShowRoomNdfDeck` / `TShowRoomNdfDeckPack` / `TShowRoomDeckSerializer`。
- `data/ndf/everything.ndfbin`（本轮全部数字只读复算；SHA-256 6b829a65…9dc2c8）；`data/reports/schema_classes.json` L293；`data/schema/unit_schema/class_schema_all.json` L10617；`data/reports/ndf_dictionary.json`（仅自动空释）。
- `docs/UNIT_SCHEMA.md` L618（1 对象 / 1 属性 DecksByNation）、L616–619 邻表；`docs/NDF_DATA_GRAMMAR.md` §2.1 L92–100（serializer 的 Nationalities [0,1] 与 Countries 词表）、§2.3、§4.6（7 特化）；`docs/SCRIPTING.md` L133（`WargameNationalite.NATO`）。
- `docs/modules/deep/TShowRoomNdfDeck.json` / `.md`（batch24）、`TShowRoomNdfDeckPack.json` / `.md`（batch15）、`TShowRoomDeckRuleManager.json` / `.md`（batch42）、`TDeckConstraints.json` / `.md`、`TWargameNationDeck.md` L34/L258、`TDeckRulesModifier.md` L119、`TUniteAuSolDescriptor.md`（T-34 闭包）。
- `data/orig/WarGame3.exe.orig`（只读：0x15bb3c4 类名块 / 0x15bb3dc 字段；0x15e5e30–0x15e5f50 player profile 字段；TShowRoom* / TSingleton / TFastHashMap 的 RTTI 串）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L8127–8140、L8171–8177、L8189–8190、L11031–11058、L12085；`re_xrefs.pkl`（查 0x15bb3dc/0x15bb3c4 等无键——只说明该表没覆盖这类数据引用）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md`、`guides/decks.md`、`guides/showroom.md`（查过；Showroom 是工具 tab，无 TShowRoomNdfDeckManager 专页；decks.md 给牌组码/预算旁证）。
- `archive/research/rd_mod-src/development/docs/DECK_AND_FACTIONS.md` L38–51/L91（Nationalite 0 蓝/1 红与牌组词表旁证）。
- `archive/shelved/bigmek_data/schema/component_audit.json`（旧 refs=[] 漏报，已否决）；`archive/shelved/docs/archive/BIGMEK_PLAN_rounds1-24.md` §24.2 L865–875（历史 MainUnit 改动实验）。
- `docs/modules/00-overview.md`、`05-identity-logic.md`、`06-misc.md`（grep `ShowRoomNdfDeckManager` / `DecksByNation` = 0 命中；旧浅档无本类专页）。
- **Web（社区线索，非本类专页）**：
  - Quarter To Three 论坛 Wargame: Red Dragon 帖（搜索摘要：AI 默认 “Random PreMade deck”=从 Starter decks 随机；2014 时只有 1 副）<https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089>
  - Steam 讨论《how to play against AI》（摘要：“there are 4 default decks … pre-made decks”，与数据 6 副不一致，待核对）<https://steamcommunity.com/app/251060/discussions/0/7336985412177814909>
  - ModDB Airland Dragon 截图（游戏设置出现 `Soviet Battlegroup`）<https://www.moddb.com/mods/airland-dragon/images/image-3>
  - 检索过但无本类专页：`TShowRoomNdfDeckManager` / `DecksByNation` / `ShowRoomNdfDeck` / `TShowRoomNdfDeck` / `ShowRoomDeckManager` / 展示厅 NDF 牌组管理器 / Random PreMade Deck。
