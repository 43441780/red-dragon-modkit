# TSequenceCondition_CmdInDeck · 序列条件·命令在牌组中（深度档案）

| 项 | 值 |
|---|---|
| 类 | `TSequenceCondition_CmdInDeck`（class index **349**） |
| 中文名 | 序列条件·命令在牌组中 |
| 状态 / 置信度 | `needs_test` / **推测**（结构·计数·引用=确定；语义=推测） |
| 实例 | **1 个**：`#120665`（top=True；0 声明属性；EXPR=`$/GFX/Everything/Condition_cmd_left`） |
| 直接入边 / 出边 | 入 **1**（`#120533.Condition2`）/ 出 **0** |
| 条件树出现 | **4** 条 transition、**3** 个策略、**5** 个 (strategy,slot) 位置 |
| 作者 / 日期 | deep-seq-cmdindeck / 2026-12-22 |

> 只读分析。未启动游戏；所有 tests 均为 `not_run`（实验规格见 §8）。数据基线：
> `data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；
> 126,019 对象 / 375 类 / 1,996 属性 / 30,258 TOPO / 15,874 条唯一 EXPR 路径 / 385,812 个 ObjectReference 值。

## 0. 一句话

**`TSequenceCondition_CmdInDeck` 是 AI 通用策略（`TIAGeneralStrategy`）转移条件树里的一个“零字段叶条件”：全库只有 `#120665` 一个对象，EXPR 导出名是 `Condition_cmd_left`，只作为共享 And `#120533` 的 `Condition2` 出现，经 4 条在用 transition / 3 个策略展开 5 个槽位。类名 + 父条件导出名（`Condition_money_and_zone_left_capture_and_cmd_in_deck`）强烈指向“AI 当前的牌组里还有指挥单位（Command，社区常称 CV）”，但没有任何可调字段、没有官方说明、没有定位到求值代码，也没有实测；语义只能算推测。**

## 1. 它做什么

### 1.1 它在条件树里的位置

它是 `TSequenceConditionDescriptor` 条件树的**叶子**：父级位于 `TIAGeneralStrategyTransition.Condition` 的布尔树里（`And` / `Or` / `Not` 的内部节点之下）。本类自身 **0 个声明属性**，所以只表达一个由引擎内置求值的布尔值；它不能指定单位、数量、阈值、比较符或卡名。

全库唯一的父链：

```text
TIAGeneralStrategy (#119946 / #119947 / #119951)
  └─ TransitionList[i] → TIAGeneralStrategyTransition
        └─ Condition
             ├─ #120494 And  (EXPR: Condition_loop_capture)
             │     ├─ Condition1 → #120635 Wait{Time=30} (timer_boucle_capture)
             │     └─ Condition2 → #120533 And (EXPR: Condition_money_and_zone_left_capture_and_cmd_in_deck)
             │                         ├─ Condition1 → #120664 And (Condition_money_and_zone_left_capture)
             │                         │                    ├─ Condition1 → #120894 Compare{Value1=[2], Operator=4, Multiplicator=1.0, AddToValue2=300.0}
             │                         │                    └─ Condition2 → #120662 Compare{Value1=[10], Operator=4, Multiplicator=1.0}
             │                         └─ Condition2 → **#120665 TSequenceCondition_CmdInDeck**  ← 本类
             └─ (或直接) Condition = #120533（#120281 / #120282 两条 transition）
```

- `#120665` 的**唯一直接入边**是 `#120533 (TSequenceCondition_And).Condition2`。
- `#120665` **出边 0**（0 字段，前向闭包 = `{#120665}`）。
- `#120533` 有 4 条直接入边：`#120281.Condition`、`#120282.Condition`（两条 transition）、`#120494.Condition2`、`#121189.Condition2`（And）。其中 `#121189`（`Condition_loop_capture_2KW`）**自身 0 入边**，是死祖先；活路径只经 `#120281`、`#120282`、`#120494`。
- `#120494` 又被 `#120106.Condition` 与 `#120285.Condition` 引用。

### 1.2 条件类家族（同批 7 个具体类）

| 类 | 对象数 | 角色（本例相关） |
|---|---:|---|
| `TSequenceCondition_Compare` | 103 | 叶：`#120894`（money_production_capture）、`#120662`（zone_left） |
| `TSequenceCondition_Phase` | 38 | 叶（本次 4 棵树内无） |
| `TSequenceCondition_And` | 34 | 内部：`#120494` / `#120533` / `#120664` / `#121189` |
| `TSequenceCondition_Wait` | 16 | 叶：`#120635` {30}、`#121188` {120}（后者只在死树） |
| `TSequenceCondition_Not` | 2 | 内部（本次树无） |
| `TSequenceCondition_Or` | 1 | 内部（本次树无） |
| **`TSequenceCondition_CmdInDeck`** | **1** | **本类；0 属性叶** |
| **合计** | **195** | 7 个具体类；`TSequenceConditionDescriptor` 是 RTTI 基类名，不在 NDF 375 类名单 |

本类占条件对象 1/195 = 0.51%。

### 1.3 它不在单位 / T-34 链里

- `Unit_T34_85M #19914` 沿 `ObjectReference`（List/MapList 递归）BFS = **295 个对象 / 107 个类**，其中 **0 个 `TSequenceCondition_*`、0 个 `TIAGeneralStrategy*`**。
- `data/editor/project.json`（88,661 字符）里 `CmdInDeck` / `TSequenceCondition` / `GeneralStrategy` 均 0 次。
- T-34 的 IAStrat 槽是单位级 `TIAStratModuleDescriptor #34723`，与 `IAStrat` 全局策略/条件树没有引用边。**只能从表编辑器 → `TIAGeneralStrategy` 进入。**

## 2. 数据画像与 schema（只读全量重算）

### 2.1 先纠偏：`schema_reference.json` 里**没有**本类条目

派工口径说“schema_reference.json 的 TSequenceCondition_CmdInDeck 条目”，但实际文件中**没有**这个键：

- `data/reports/schema_reference.json` 是 **365 个顶层键**的 dict（629,317 B），全文 grep `CmdInDeck` = **0 命中**。
- 原因：`core/schema_reference.py:526–536` 的 `collect()` 只遍历 `props_by_class`（**有属性声明**的类）。375 − 365 = **10 个 0 属性类**全部不入 schema_reference，本类是其中之一。完整 10 个：
  `FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`TBaseClass`、`TCosmeticSetToPoseOperatorDesc`、`TDebugDepictionSelector`、`TLabelTransformScaleAsInterface`、`TMissileCarriageConnoisseurHandler`、`TSequenceCondition_CmdInDeck`、`TUnitIdleManagerArtillerieAutoMoteurDescriptor`、`TWargameResourcesAccesser`。
- 类/对象真实存在，可用四处核实：
  1. `data/reports/schema_classes.json:282` 的 375 类名单含 `TSequenceCondition_CmdInDeck`；
  2. `data/schema/unit_schema/class_schema_all.json:10306–10310`：`objects: 1 / property_count: 0 / properties: {}`；
  3. `everything.ndfbin` 的 `CLAS[349] = TSequenceCondition_CmdInDeck`；
  4. 唯一对象 `#120665` 存在，`props=[]`，原始记录头 `5d 01 00 00 ab ab ab ab`（class_id 349 + END_MARK）。
- `docs/UNIT_SCHEMA.md` 也没有本类行（它同样只列有属性的类），不是漏列定义。
- NDF 没有属性继承（`docs/NDF_DATA_GRAMMAR.md` §1.3），所以 RTTI 基类 `TSequenceConditionDescriptor` 不会带来“继承字段”；**0 属性是真实的 schema 事实，不是漏抓**。

> 结论：`key_fields = []` 是对 **0/0** 声明属性的完整覆盖。不要为了凑数把 Compare 的 `Value1/Operator`、Wait 的 `Time` 或名字里的 `Cmd` 当作本类字段。

### 2.2 唯一实例 `#120665`

| 项 | 值 |
|---|---|
| 对象 id | **120665**（class index 349；全类唯一） |
| top | **True**（TOPO 第 26,256 个，排序索引；TOPO 共 30,258 个） |
| 声明属性 | **0**（`PROP` 中 `class_id=349` 的声明数 = 0） |
| 实例 props | `[]` |
| 原始字节 | offset 17,947,579：`5d 01 00 00 ab ab ab ab` |
| EXPR 路径 | **`$/GFX/Everything/Condition_cmd_left`**（15,874 条唯一路径中的 1 条） |
| 出引用 | 0（无 ObjectReference / Import / 字符串 / List / Map） |
| 直接入边 | **1**：`#120533.Condition2` |

**没有可改的字段。** 所谓“改这个对象”只可能是：

1. 改它的**引用**（父 `#120533.Condition2` 指向谁）；
2. 改它所在的**树结构**（父 And 的其它孩子 / 换条件类）；
3. 改 **AI 牌组**或策略选择（若语义确实是“牌组里的指挥单位”）；
4. 改对象最外层 `class_id`（不推荐，等于换类，NDF 严格 schema 下不可轻试）。

### 2.3 直接引用图（全量 ObjectReference 扫描）

| 关系 | 数量 | 明细 |
|---|---:|---|
| `#120665` 出边 | **0** | 0 属性 |
| `#120665` 入边 | **1** | `#120533 (And).Condition2` |
| `#120533` 入边 | **4** | `#120281.Condition`、`#120282.Condition`、`#120494.Condition2`、`#121189.Condition2` |
| `#120494` 入边 | **2** | `#120106.Condition`、`#120285.Condition` |
| `#120664` 入边 | **1** | `#120533.Condition1` |
| `#120894` 入边 | **1** | `#120664.Condition1` |
| `#120662` 入边 | **2** | `#120530.Condition2`、`#120664.Condition2`（`#120530` 是另一条不含 CmdInDeck 的旁支） |
| `#120635` 入边 | **1** | `#120494.Condition1` |
| `#121189` 入边 | **0** | 死节点（`Condition_loop_capture_2KW`） |
| `#121188` 入边 | **1** | `#121189.Condition1` |

扫描口径：126,019 个对象的全部 props 中递归遍历 ObjectReference（含 List / MapList / Map 的 key 与 value），共 **385,812** 个 OREF 值；无其它 (class, prop) 指向 `#120665`。**无自环。**

### 2.4 在策略与 transition 中的展开

| 策略 | EXPR 名 | 选择入口 | FirstGenerator | transition 数 | 含 CmdInDeck 的槽/transition |
|---|---|---|---|---:|---|
| **119946** | `Strategie_IA_Attaque_2KW` | `IAStrategyListForSoloCampaign[20]` | 120103 | 4 | **slot 2** → #120106（与 119947 共享） |
| **119947** | `Strategie_IA_defensecote_2KW` | `IAStrategyListForSoloCampaign[21]` | 120108 | 4 | **slot 2** → #120106（与 119946 共享） |
| **119951** | `Strategie_IA_mode_conquete2` | `IAStrategyConfiguration{outer=0}{inner=4}[0]` | 120275 | 14 | **slot 5 / 6 / 9** → #120281 / #120282 / #120285 |

- 三者都来自 `TIASkirmishList #119925`；各只有这一条选择引用。
- **3 个策略 / 5 个 (strategy,slot) 位置 / 4 条不同 transition**。
- 4 条 transition 全部是**在用**（均进入至少一个策略的 TransitionList）；没有孤儿。
- 4/260 条 transition（1.5%）、4/210 条在用 transition（1.9%）、3/41 个策略（7.3%）、5/221 个策略槽（2.3%）。
- **FirstGenerator 可达性**（不带条件真值）：119946 / 119947 的可达节点闭包 = `{120103, 120492, 120495}` / `{120108, 120492, 120495}`；119951 的闭包 = `{120275, 120525, 120526, 120528, 120532}`。四条含 CmdInDeck 的边都在这三个闭包之内（图可达 ≠ 条件为真）。

### 2.5 条件树：4 条 transition（全展开）

**（a）#120106**（119946 与 119947 共享；EXPR `Transition_Phase_1_Vers_Phase_2_Attaque_2KW_Terrestre`）

```text
And #120494 (Condition_loop_capture)
├─ Condition1 → Wait #120635 {Time=30}          timer_boucle_capture
└─ Condition2 → And #120533                     condition_money_and_zone_left_capture_and_cmd_in_deck
     ├─ Condition1 → And #120664                Condition_money_and_zone_left_capture
     │    ├─ Condition1 → Compare #120894 {Value1=[2],  Operator=4, Multiplicator=1.0, AddToValue2=300.0}  Condition_money_production_capture
     │    └─ Condition2 → Compare #120662 {Value1=[10], Operator=4, Multiplicator=1.0}                         Condition_zone_left
     └─ Condition2 → **CmdInDeck #120665**        Condition_cmd_left
```

`Origine #120492 = Phase_1_attaque_2KW_terrestre` → `Destination #120495 = Phase_2_attaque_2KW_terrestre`。

**（b）#120281**（119951 slot 5；`Transition_attaque_to_capture`）

```text
And #120533
├─ Condition1 → And #120664 → (#120894, #120662)   （同上）
└─ Condition2 → CmdInDeck #120665
```

`Origine #120528 = Phase_attaque_conquete2` → `Destination #120526 = Phase_capture_conquete2`。**没有 Wait(30)**。

**（c）#120282**（119951 slot 6；`Transition_defense_to_capture`）

```text
And #120533
├─ Condition1 → And #120664 → (#120894, #120662)
└─ Condition2 → CmdInDeck #120665
```

`Origine #120532 = Phase_defense_conquete2` → `Destination #120526 = Phase_capture_conquete2`。**没有 Wait(30)**。

**（d）#120285**（119951 slot 9；`Transition_loop_capture`）

```text
And #120494
├─ Condition1 → Wait #120635 {Time=30}
└─ Condition2 → And #120533 → (And #120664 → (#120894,#120662), CmdInDeck #120665)
```

`Origine #120526` → `Destination #120526`：**自环**（capture 状态内部循环）。

**死路径（不计入 4 条树）**：`#121189`（`Condition_loop_capture_2KW`）= `And(Wait #121188 {Time=120}, #120533)`，自身 0 入边，整棵子树不进任何 transition 树；不要把它当成第 5 个在用样本。

**旁支（不含 CmdInDeck）**：`#120530`（`condition_observation_to_capture`）= `And(Wait #120634 {Time=60}, #120662)`，被 `#120279`（119951 slot 3，`Transition_neutre_to_capture`）引用；它证明 `#120662 Condition_zone_left` 不是 CmdInDeck 的专属叶子。

## 3. EXPR 名：语义的最强静态线索

本轮自写 ReferenceTree 解析 `EXPR`（节点 = `(token, slot, childCount)` 三个 u32；`token` 索引 `TRAN`；`slot` 是对象 id；子偏移相对 `node+12`）：**15,874 条唯一路径 / 15,874 个不同 oid；无重复**。本类相关的名字如下（这是开发者的导出命名，**不是**官方字段文档）：

| 对象 | EXPR 路径 | 说明 |
|---|---|---|
| `#120665` | `$/GFX/Everything/Condition_cmd_left` | **本类**；类名 `CmdInDeck` 的短名是 `cmd_left` |
| `#120533` | `$/GFX/Everything/Condition_money_and_zone_left_capture_and_cmd_in_deck` | 父 And；名字尾部明确 `cmd_in_deck` |
| `#120664` | `$/GFX/Everything/Condition_money_and_zone_left_capture` | money + zone_left 的 And |
| `#120894` | `$/GFX/Everything/Condition_money_production_capture` | `Value1=[2]`，op4，add2=300 |
| `#120662` | `$/GFX/Everything/Condition_zone_left` | `Value1=[10]`，op4；`left` = 剩余 |
| `#120494` | `$/GFX/Everything/Condition_loop_capture` | Wait(30) + #120533 |
| `#121189` | `$/GFX/Everything/Condition_loop_capture_2KW` | 死树（0 入边） |
| `#120635` | `$/GFX/Everything/timer_boucle_capture` | Wait{30} |
| `#121188` | `$/GFX/Everything/timer_120` | Wait{120}（只在死树） |
| `#120530` | `$/GFX/Everything/condition_observation_to_capture` | And(Wait60, #120662)，旁支 |
| `#120634` | `$/GFX/Everything/observation_tempo` | Wait{60} |
| `#120106` | `$/GFX/Everything/Transition_Phase_1_Vers_Phase_2_Attaque_2KW_Terrestre` | 策略 119946/119947 |
| `#120281` | `$/GFX/Everything/Transition_attaque_to_capture` | 119951 |
| `#120282` | `$/GFX/Everything/Transition_defense_to_capture` | 119951 |
| `#120285` | `$/GFX/Everything/Transition_loop_capture` | 119951（自环） |
| `#119946` | `$/GFX/Everything/Strategie_IA_Attaque_2KW` | AI Attack 2KW（StrategyName hash 788632811471） |
| `#119947` | `$/GFX/Everything/Strategie_IA_defensecote_2KW` | AI defense-side 2KW（同 hash 788632811471） |
| `#119951` | `$/GFX/Everything/Strategie_IA_mode_conquete2` | hash 58918822541199（前档未在 .dic 找到） |

同族名里出现 2 次 `cmd`：只有 `#120665` 与 `#120533`。**`Condition_cmd_left` 与 `..._cmd_in_deck` 共同把 “CmdInDeck” 解释成“牌组里还留有指挥单位（Command/CMD/CV）”**；`Condition_zone_left` 的 `left` 是“剩余”，而不是“左翼”。

> 重要限制：以上都是**名字**。EXE 字面串里没有 `Condition_cmd_left`（EXPR 名是 TRAN/EXPR 树里的 token，不是 EXE 字符串）；没有函数级证据证明引擎怎样读取它。

## 4. 语义：能说到哪、不能说到哪

### 4.1 支持“牌组里还有指挥单位（CV）”的证据

1. **类名** `TSequenceCondition_CmdInDeck`：`Cmd` + `InDeck`。
2. **本对象 EXPR 名** `Condition_cmd_left`：短名“剩余 CMD”。
3. **直接父 And 的 EXPR 名** `Condition_money_and_zone_left_capture_and_cmd_in_deck`：明确 `cmd_in_deck`；该 And 的正好两个孩子是 `#120664 (money_and_zone_left_capture)` 与 `#120665`。
4. **使用场景**：4 条树通往 `attaque_to_capture` / `defense_to_capture` / `loop_capture` / `Phase 1→2 Attaque 2KW`；策略名是 `Strategie_IA_Attaque_2KW`、`Strategie_IA_defensecote_2KW`、`Strategie_IA_mode_conquete2`。这类“选择 capture / 攻击阶段”的 AI 门看自己的部队/牌组余量是合理的。
5. **外部旁证（`Cmd` = 指挥单位）**：Wargame 社区指南把 Command units 称为 CVs，放进牌组，在占点/增援/指挥点机制中使用；数据里也有大量 `Unit_CMD_*`、`Descriptor_Unit_CMD_*`（如 `CMD M60A1`、`Command Squad`）。本条件没有字段，最自然地解释为“存在任意指挥单位”，而非指定哪一张。

### 4.2 关键的不确定

| 问题 | 目前证据 | 要测 |
|---|---|---|
| 是“还剩（未部署/可部署）”还是“开局牌组曾含”？ | EXPR 名是 `cmd_left` 而非 `cmd_in_deck`；父名又是 `cmd_in_deck` | CMD-T2 |
| “Cmd”是任意 Command 单位（步兵 CV / 坦克 CV / 车 CV / 直升机 CV）吗？ | 只有类名 + 社区 CV 语境，无字段可指定 | CMD-T6 |
| 是每 tick 重算、开局快照，还是树建立时缓存？ | 无代码/文档 | CMD-T2 |
| 是看“卡牌还在”还是“剩余可用份数>0”？ | 无字段；可能硬编码 ≥1 | CMD-T2 |
| 会不会是 **command points** 资源（而非指挥单位）？ | 数据有独立对象 `Resource_CommandPoints #123121`（EXE 资源常量的 EXPR 名）；若是它，`cmd_in_deck` 的命名会不自然。**不能完全排除** | CMD-T6 |
| 是“至少一张 CV 还在牌组”还是“某个特定 CV 类型/指挥官单位的槽位”？ | 0 属性 → 无法选特定单位；原版只有一个对象 | CMD-T6 |

### 4.3 它不是什么

- **不是** `Resource_CommandPoints`（#123121）或 command points 字段；本类 0 属性。
- **不是** `TMacroActionDescriptor_*`、`TSequenceGeneratorDescriptor_Wargame` 或生成器属性；它是条件叶。
- **不是** 单位级 `TIAStratModuleDescriptor`（`ComportementIAStrat` / `Fuite_IAStrat` / `TypeForPoolSelection`）；那是另一个层级的 AI。
- **不是** `TSequenceCondition_Compare` 的别名：它没有 Value/Operator/Multiplicator。树里紧挨它的 `#120894/#120662` 是兄弟 Compare，不是它的字段。
- **不是** `TSequenceCondition_Wait`：树里的 Wait(30) 是外层 `#120494` 的另一个孩子（`#120635`）；#120281/#120282 根本没有 Wait。
- **不是** T-34/单位链的一部分；在 295 个对象的 T-34 闭包内 0 命中。

## 5. 共享与影响半径（改之前必读）

- **唯一对象被共享使用**：#120665 只有一个直接 owner `#120533`，但 #120533 是 4 条在用 transition 的公共节点（`#120281`、`#120282`、`#120494.Condition2`，以及死 `#121189.Condition2`）。因此改 `#120533.Condition2` 或改 `#120665` 的出/入边，**实际影响 4 条 transition、3 个策略、5 个策略槽**。
- 具体是谁：
  - `#119946`（`Strategie_IA_Attaque_2KW`，solo[20]）：slot 2 `#120106`；
  - `#119947`（`Strategie_IA_defensecote_2KW`，solo[21]）：slot 2 `#120106`（与 119946 共享同一条 transition）；
  - `#119951`（`Strategie_IA_mode_conquete2`，IAStrategyConfiguration{0}{4}[0]）：slot 5 `#120281`、slot 6 `#120282`、slot 9 `#120285`。
- `#121189` 的 `#120533` 引用是死路径；不要把它算成第 5 条在用边。
- **同值 ≠ 共享**：全类只有 1 个对象，没有“字段相同的另一个副本”；你不能改字段，只能改引用。
- **克隆策略**：想只改其中一个策略，必须克隆整条链（见 §6）。如果只克隆 `#120665`（0 属性），不会改变任何已有树，除非你把父节点的 `Condition2` 指过去。
- **克隆件无 EXPR 名**：`ndf_build.clone_object` 不会自动建 EXPR 路径；原 `#120665` 的 top+EXPR 是原始数据带的。克隆后是否仍被加载/求值，未知（CMD-T5）。

## 6. 怎么用 / 怎么改

### 6.1 定位

1. 表编辑器 / NDF 对象层 → `TIAGeneralStrategy`：`#119946`、`#119947`、`#119951`。
2. `TransitionList` → `#120106`（slot 2）/`#120281`（5）/`#120282`（6）/`#120285`（9）。
3. `Condition`：
   - `#120106` / `#120285` → `#120494` → `Condition2` → `#120533` → `Condition2` → **`#120665`**；
   - `#120281` / `#120282` → `#120533` → `Condition2` → **`#120665`**。
4. 也可按 EXPR 路径 `$/GFX/Everything/Condition_cmd_left` 找到 `#120665`；按 `Condition_money_and_zone_left_capture_and_cmd_in_deck` 找到 `#120533`。

### 6.2 没有字段可填

- `#120665` 的 0 属性页应当显示“0 个声明属性 + EXPR 路径 + 父引用”，而不是一个属性表单。
- 不要写 `Condition`、`CommandId`、`Type`、`Value`、`Count` 等未声明属性（NDF 严格 schema；`ndf_edit.set_scalar` 对未声明属性会失败）。
- 若你想调的是 Compare 的 `Value1/Operator/Multiplicator` 或 Wait 的 `Time`，去改 `#120894/#120662/#120635`；那是别的类，且同样有共享（改前读各自的深档）。

### 6.3 改行为（只能改图 / 牌组）

1. **去掉 CmdInDeck 门**：在克隆树里把 `#120533` 的 `Condition2` 换成一个已知真/假的条件（如克隆一份 `Compare` 或 `Wait`）；或把父级 `#120281/#120282/#120494′.Condition2` 改指 `#120664` 的克隆（对 `#120494` 需保留 `#120635` 的 Wait30）。实验 CMD-T3。
2. **反转**：克隆 `#120533`，把 `Condition2` 指到一个新的 `TSequenceCondition_Not`（它的 `Condition` → `#120665`）。原版 Not 只包过 `Or`/`Compare`；类型上可包 `TSequenceConditionDescriptor`，但未测（CMD-T4）。
3. **只让某策略用**：克隆 strategy → 目标 transition → 整棵条件树（`#120494/#120533/#120664/#120894/#120662/#120635/...`）→ `#120665`（或克隆一个相同的空对象）。把克隆 strategy 的 `TransitionList` 中对应位置指向克隆 transition，别动原版。
4. **把 CmdInDeck 接进别的树**：把某个 And/Or/Not 的相应槽或 transition.Condition 指向 `#120665`（原版唯一用法是 And.Condition2；别的槽未测）。它没有参数，所以不同树里语义完全相同。
5. **改牌组**：若要让 AI 有/无指挥单位，改 AI 选择的牌组（或测试局面），不是改 `#120665`；它的行为取决于运行期读到的当前牌组（CMD-T1/T2）。
6. **不建议**改对象的 `class_id` 来“换成 Boolean 常量”；NDF 严格 schema，替换指针或整树更可控。

### 6.4 最小克隆清单（按依赖）

- 目标 `TIAGeneralStrategy`（或只改独立槽/克隆一个策略）；
- `TIAGeneralStrategyTransition`（`#120106` 或 `#120281/#120282/#120285`）；
- `#120494`（若经它）→ `#120533` → `#120664` → `#120894`、`#120662`；若经 `#120494` 还需 `#120635`；
- 若要让 `#120665` 仍被引用，克隆它（0 属性）或直接复用（只读共享）；
- 不要忘 `#120106` 被两个策略共享；`#120533` 的 `#120662` 又被 `#120530` 共享；`#120634` 也被多个 `And` 共享。

## 7. 常见坑（TL;DR）

1. **schema_reference 搜不到 ≠ 类不存在**：它是 10 个 0 属性类之一；看 `class_schema_all.json:10306–10310` / `schema_classes.json:282` / `CLAS[349]` / `#120665`。派工 prompt 说“有 schema_reference 条目”是误述，不要据它补字段。
2. **0 字段 → key_fields=[]**：不要造 `CommandId/Count/Value1/Time`；不要借用 Compare/Wait 的字段。
3. **唯一对象≠单用**：`#120665` 只有 1 个 owner，但 `#120533` 是 4 条 transition 的公共节点；改它影响 3 个策略。改前克隆。
4. **死节点 `#121189`**：`Condition_loop_capture_2KW` 0 入边，别当第 5 条活树，也别删。
5. **`Cmd` 不是 `command points` 资源（很可能）**：`Condition_cmd_left` / `cmd_in_deck` 指向 CV 余量；资源 `Resource_CommandPoints` 是另一个 `TEugB*` 常量 #123121。要测（CMD-T6）。
6. **`Condition_cmd_left` ≠ 类名**：按类名搜索到 1 个对象，按 EXPR 名搜索也能找到；EXE 字符串没有它；不要把 EXE 字符串当唯一索引。
7. **不要在 /unit 找**：T-34 闭包 295 个对象全无命中；入口是 #119925 → 3 个 `TIAGeneralStrategy`。
8. **不要用 `Instance_*` 缺失判死**：RTTI 没有 `TSequenceConditionInstance_CmdInDeck`，但也没有 `Instance_Compare` / `Instance_Phase`；它们都在用。只能说“实现路径未知”。
9. **不要断言恒真/恒假**：它只出现在 4 条树里；若在无 CV 牌组也触发，可能说明它无效/恒真，或 Compare 条件本身不满足；用 CMD-T3 的去门对照分辨。
10. **EXPR 名是命名线索，不是代码**：不能把“名字像”写成“已验证”；本档所有语义结论都需要 CMD-T1/T2 实测。
11. **用顶层/EXPR 登记**：`#120665` 是 top=True 且有 EXPR 名；克隆件默认无 EXPR（CMD-T5）。
12. **不要套用 Not/Or 的原版假设**：原版 Not 只包 Or/Compare，Or 的 Condition1/2 也只指 Compare/And；把 CmdInDeck 移到这些槽没有原版样本。

## 8. 实验规格（全部 `not_run`，交 lead 统一测试通道）

> 前提：先备份/克隆 `everything.ndfbin`；不启动游戏；同一地图、难度、种子、AI 方；每个变体独立；每档≥3 局。基线：
> **119946**（solo[20]）`FirstGenerator #120103` 的 slot 0：`#120104` Phase(2) → `#120492`；slot 2 `#120106`。**119947**（solo[21]）同理，FirstGenerator #120108。**119951**（IAStrategyConfiguration{0}{4}）`FirstGenerator #120275`，slot 0 #120276 → #120525，slot 5/6/9 为 #120281/#120282/#120285。

### CMD-T1 `deploy-presence`（P0）
用 119946 / 119951 的克隆/选择槽，准备两张除 CV 外尽量相同且合法、同总价的 AI 牌组：
A 含 ≥1 张 CMD/CV（如 `CMD M60A1` / `Command Squad`）；B 把 CV 换成同价非 CV。
记录：119946 的 #120492→#120495（#120106）是否触发；119951 的 #120281/#120282/#120285 是否触发（含 #120285 自环时间略）。
判读：A 触发、B 不触发 → 条件读牌组 CV 存在；B 也触发 → 可能恒真/被忽略/看 command points；A/B 都不触发 → 先做 CMD-T3 的“去掉 CmdInDeck”变体，确认其它门是否把条件卡死。

### CMD-T2 `remaining-vs-startup`（P0）
同一含 ≥2 张 CV 的牌组，AI 跑 119951（或 119946 克隆），记录 CV 部署时刻与 #120281/#120282/#120285（或 #120106）触发时刻。
A 尽量不部署 CV（牌组里还有）；B 等所有 CV 部署后继续观察；C 部署后让 CV 被击杀。
判读：A 触发、B 起停止 → 看“仍有可部署 CV 余量”（支持 `cmd_left` 的 remaining 读法）；B/C 照常触发 → 更像“开局牌组曾含 CV”或无关；A 也不触发，先排查 money/zone/Wait。

### CMD-T3 `remove-gate`（P0）
克隆 119951 为基线 A。
B：把三处条件根（#120281/#120282.Condition、#120494.Condition2）改指克隆的 `#120664`（或 #120494′.Condition2 改指 #120664 克隆并保留 Wait30 #120635）——去掉 CmdInDeck。
C：`#120533′.Condition2` 改指新 `TSequenceCondition_Not`（Condition→#120665 克隆）——反转。
在（i）无 CV、（ii）有 CV 牌组各跑。判读：B 在无 CV 也触发 → CmdInDeck 是差别所在；C 在无 CV 触发/有 CV 不触发 → Not 包裹有效且布尔取反；B 仍不触发 → 其它门未满足或结构改坏，先换已知真/假叶排查。

### CMD-T4 `root-and-not`（P1）
A：克隆 119951 的 #120285（自环），原样。
B：克隆 #120494′ 的 Condition 直接改指 `#120665`（去掉 Wait30 与 money/zone；transition.Condition = #120665）——叶作 root。
C：克隆 #120533′ 的 Condition2 → `Not(Condition→#120665 克隆)`。
无 CV / 有 CV 各跑。判读：B 能加载且只在 CmdInDeck 真时触发 → 叶可根用；B 报错或恒假 → 只允许 And 子节点或有前置；C 正确反向 → Not 可接本类。若 C 不反向，先按 CMD-T1 确认原条件真值。

### CMD-T5 `clone-no-expr`（P2）
克隆 `#120665` 得 clone（0 属性、top=True；预期无 EXPR 路径），将 119951 克隆的 `#120533′.Condition2` 指向 clone；再做一个把 clone 接到原本不含 CmdInDeck 的 transition（如 119946 的 #120107）的变体。
判读：clone 可用且行为一致 → 0 属性克隆可独立使用（无需 EXPR）；加载失败/恒假 → 新 clone 可能需要 TOPO/EXPR 登记或只能用原对象。

### CMD-T6 `command-type-and-points`（P2）
用只有 infantry Command Squad、只有 vehicle CV（如 CMD M60A1）、只有 helicopter CV（若合法）的牌组；并构造“command points 高但无 CV 牌”/“有 CV 但 command points 低”的局面。先用 CMD-T3 的去门变体作对照，看 #120665 跟随哪一种。
判读：所有 CV 类型都生效 → 只管“有指挥单位”；只有某类 CV 生效 → 有隐藏类型口径；跟随 command points → Cmd 其实是指挥点资源，需改读法。

## 9. 未决问题

1. **精确谓词**：至少还有 1 个可用指挥单位？开局牌组曾含？未部署 CV 剩余量 > 0？command points？——名字指向 CV 余量，但无字段/文档/代码，未测试。
2. **Cmd 口径**：任意 Command 单位（infantry Command Squad、jeep/tank/APC/heli CV）还是只算某种特定标记？0 属性无法指定，需 CMD-T6。
3. **left 的含义**：remaining 还是其它？父名 `cmd_in_deck` 排除了“左翼”，但“还剩”与“曾含”未分（CMD-T2）。
4. **求值时机/动态性**：每 tick 重算、树构建时缓存、还是开局快照？最后一个 CV 部署/死亡后是否翻转？
5. **availability 计数**：一张 CV 卡有多份时，是“卡还在（bool）”还是“剩余份数 > 0”？0 字段无法表达，可能硬编码 ≥1。
6. **为何只有这 3 个策略**：119946 `Attaque_2KW`、119947 `defensecote_2KW`、119951 `mode_conquete2`；“2KW”是否 Second Korean War？外层 key 0 / 内层 key 4 的枚举名未知；119951 的 StrategyName 58918822541199 前档在 .dic 未找到。
7. **119946/119947 同一个 StrategyName hash 788632811471（前档表记 AI Attack）**，但 EXPR 名不同（Attaque_2KW vs defensecote_2KW）：本地化/排序遗留还是刻意共用？
8. **`#121189`（Condition_loop_capture_2KW）0 入边**：是未接线的 2KW 变体还是遗留？接到某个策略会成第 5 条活路径吗？
9. **无专用 Instance 类**：RTTI 没有 `TSequenceConditionInstance_CmdInDeck`（Compare/Phase 也没有）；实现是基类内联、专用函数还是别的方式？未定位读它的代码路径（EXE 只有类名注册 xref 0x1047683）。
10. **槽兼容性**：能否把 #120665 换到 transition.Condition 直根、Or.Condition1/2、Not.Condition、And.Condition1？类型上 `refptr<TSequenceConditionDescriptor>` 允许，但原版只出现 And.Condition2。
11. **克隆件**：新 clone 无 EXPR 路径，是否仍加载/求值？是否需要 top/TOPO？CMD-T5。
12. **设计意图**：去掉 CmdInDeck 门后，无 CV 牌组的 AI 更早切 capture/Phase2 是否符合预期？还是保守门？只能运行时 A/B 对照。

## 10. 证据与来源

### 10.1 关键证据（本轮只读重算，2026-12-22）

- 数据：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6B829A65…9DC2C8`；126,019 对象 / 375 类 / 1,996 属性 / 30,258 TOPO / 15,874 唯一 EXPR 路径 / 328 IMPR slots / 385,812 OREF 值。
- `CLAS[349] = TSequenceCondition_CmdInDeck`；PROP 中 class_id=349 声明数 = 0；仅 1 个对象 `#120665`（top=True、offset 17,947,579、原始 `5d 01 00 00 ab ab ab ab`、props=[]）。
- `#120665` 出 0 入 1（`#120533.Condition2`）；#120533 入 4（#120281/#120282 transition + #120494/#121189 And）；#120494 入 2（#120106/#120285）；#121189 入 0（死）。全库无其它入边。
- 4 条 transition：`#120106`（119946 slot2 + 119947 slot2）、`#120281`（119951 slot5）、`#120282`（119951 slot6）、`#120285`（119951 slot9）；4 条都在用；3 个策略；5 个 strategy-slot。
- EXPR：`#120665 = $/GFX/Everything/Condition_cmd_left`；`#120533 = …/Condition_money_and_zone_left_capture_and_cmd_in_deck`；`#120662 = …/Condition_zone_left`；`#120664 = …/Condition_money_and_zone_left_capture`；`#120894 = …/Condition_money_production_capture`；`#120494 = …/Condition_loop_capture`；`#121189 = …/Condition_loop_capture_2KW`；`#120635 = …/timer_boucle_capture`；`#121188 = …/timer_120`；`#120530 = …/condition_observation_to_capture`；`#120634 = …/observation_tempo`。
- 选择：`119946 = IAStrategyListForSoloCampaign[20]`；`119947 = [21]`；`119951 = IAStrategyConfiguration{outer=0}{inner=4}[0]`。
- `schema_reference.json` 365 键无本类；`core/schema_reference.py:526–536` 只遍历 props_by_class；10 个 0 属性类全不入；`class_schema_all.json:10306–10310` 明记 1 对象 0 属性。
- RTTI：`re_rtti.txt:12053` 本类；`:12054` 基类；`:12118–12121` `refptr<TSequenceConditionDescriptor>`；`:12140–12154` 只有 Instance_And/Not/Or/Wait。
- EXE：`WarGame3.exe.orig` 30,103,040 B，SHA-256 `FE70E785…ECDE`；类名注册串 0x15f482c / RTTI `.?AV` 名 0x1b6e58c；唯一直接 xref `0x1047683 push 0x19f542c`（re_xrefs.pkl）；无本类属性名字符串；`Condition_cmd_left` 不在 EXE 字面串。
- T-34 BFS：295 对象 / 107 类，0 个 TSequence* / GeneralStrategy*；`data/editor/project.json` 0 命中。

### 10.2 来源清单

- `docs/modules/DEEP_PLAN.md` §2–§3；`docs/modules/DEEP_ERRATA.md` E-001/E-004；`docs/modules/DEEP_QA.md`。
- `data/reports/schema_reference.json`（365 键，无本类）；`core/schema_reference.py:526–536`；`data/schema/unit_schema/class_schema_all.json:10306–10310`；`data/reports/schema_classes.json:282`；`docs/UNIT_SCHEMA.md`（无本类行）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.3（L39–69）；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4（L75–91）；`docs/modules/05-identity-logic.md:181–196`（单位级 TIAStratModuleDescriptor）。
- 旧深档：`data/modules/deep/TIAGeneralStrategyTransition.json/.md`（batch14）、`TSequenceCondition_Compare.json`（batch15）、`TSequenceCondition_And.json`（batch17）、`TSequenceCondition_Wait.json`（batch20）、`TSequenceCondition_Not.json`（batch26）、`TSequenceCondition_Phase.json`（用于交叉核对；本档数字均独立重算）。
- `archive/shelved/reverse_engineering/re_rtti.txt:12053–12057,12118–12154`；`archive/shelved/reverse_engineering/re_xrefs.pkl`（0x19f542c → 0x1047683）。
- 社区：Steel Division: Normandy 44 官方 Modding Manual（AI 节，仅搜索索引摘要，未能取得 PDF 正文）：按索引摘要的说明，AI 会依据 `TIAGeneralStrategyTransition` 在不同的 `TSequenceGeneratorDescriptor` 之间切换；https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf 原链接 2026-12-22 抓取 404，仅搜索索引）。Steam 社区指南 `[2024 Meta and Beyond] An Updated Guide to Unspec Deckbuilding`（https://steamcommunity.com/sharedfiles/filedetails/?id=2984093849；镜像 https://steamsolo.com/guide/2024-meta-and-beyond-an-updated-guide-to-unspec-deckbuilding-wargame-red-dragon/）；其 SECTION 3 Logistics：Command units（CVs）在牌组中、占点/增援/指挥点；用于“Cmd=指挥单位”旁证。
- Web 搜索 `"TSequenceCondition_CmdInDeck"`、`"CmdInDeck"`、`"TSequenceCondition_Compare"`、`"TIAGeneralStrategyTransition"`、`"TSequenceConditionValues"`、`"TIAStratEngine_Strategic"` → 社区直接文档 0 命中。

## 11. 复核方法

只读脚本（本轮在 `%TEMP%\seqcmd\`，不入库）：

```python
import sys, struct
sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
print(len(n.objects), len(n.classes), len(n.properties), len(n.top_objects))
print([o.id for o in n.objects if n.classes[o.class_id] == 'TSequenceCondition_CmdInDeck'])  # [120665]
print(n.objects[120665].props)  # []
# 还做：全量 OREF 递归（List/MapList/Map key+value）→ #120665 入 1/出 0；
#      260 transition 条件树递归 → 4 条含 #120665；3 个策略/5 槽；
#      EXPR/IMPR ReferenceTree：token,slot,count 三元组，子偏移=node+12；
#      EXPR slot 是 oid（15874 路径）；IMPR slot 是 import index（328）；
#      T-34 #19914 OREF BFS = 295 对象；schema_reference 365 键对照。
```

`re_rtti.txt:12053` 直接给了本类 RTTI 名；`re_xrefs.pkl` 查询 `0x19f542c` 得 `0x1047683 push 0x19f542c`（即类名字符串）唯一的类注册引用。`schema_reference.json` 里查不到本类并不是错误——原因与全部 10 个 0 属性类一样（见 §2.1）。
