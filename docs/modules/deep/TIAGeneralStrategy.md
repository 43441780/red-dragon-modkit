# TIAGeneralStrategy · AI 通用策略（战略 AI 状态机根对象）

> 状态：`needs_test`（结构 / 计数 / 引用已全量复核；运行时语义未测） · 置信度：**推测**（结构=确定，运行时=推测） · 作者：`deep-iageneral` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性）只读重算；`data/reports/schema_reference.json:27199–27250`；`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读字符串；`archive/shelved/reverse_engineering/re_rtti.txt`；仓库文档；社区 / 网络检索。
> **没有启动游戏；tests 全部是待执行的实验规格（not_run）。**
> 机器可读版：[`data/modules/deep/TIAGeneralStrategy.json`](../../../data/modules/deep/TIAGeneralStrategy.json)

---

## 0. 一句话

`TIAGeneralStrategy` 是 IAStrat 全局「通用策略」的根对象：41 个实例（AI Attack / AI Defense Progressive / AI Defense Ultime / AI Rush / AI alamo / Neutral AI / Turtle AI / AI Tuto 1–3…，另有 6 个未解析名）。**每个对象只有 3 个属性**——`StrategyName`（本地化显示名 hash，41/41）、`FirstGenerator`（起始生成器 → `TSequenceGeneratorDescriptor_Wargame`，41 条 → 39 个不同生成器）和 `TransitionList`（状态转移边表 → `TIAGeneralStrategyTransition`，40/41 有，221 槽 → 210 条不同边）。它由 `TIASkirmishList #119925`（solo 列表 22 条 + `IAStrategyConfiguration` 18 槽）与 `TIASkirmishDescriptor #119948.GeneralStrategy`（1 条，测试策略 120254）选择：**41 槽 → 30 个不同策略，11 个 0 入边**。不挂任何单位，也不在 T-34 链里。

- 结构 / 计数 / 类型 / 引用：**确定**（2026-12-21 对 everything.ndfbin 全量只读重算，与 schema_reference、RTTI、EXE 字段名逐项一致）。
- 运行时（`IAStrategyListForSoloCampaign` / `IAStrategyConfiguration` 怎么被读、重复槽是不是权重、`FirstGenerator` 是否权威、`TransitionList` 的顺序与 `Origine` 门控、`StrategyName` 是否只用于显示、缺 `TransitionList` 的默认）：**全是推测**（无源码 / 文档 / 实测，见 §8、§9）。
- **不挂单位**：从 T-34-85M #19914 做 ObjectReference BFS = 295 个对象 / 420 条边，0 个本类；`data/editor/project.json` 里本类 0 个对象。单位级的 AI 模块是 `TIAStratModuleDescriptor`，与本类没有任何对象引用边。

---

## 1. 它做什么：状态机根对象

### 1.1 对象图里的位置（典型链）

```text
TIASkirmishList #119925（top、0 入边、无 EXPR）
  ├─ IAStrategyListForSoloCampaign [22] ───→ 119926 … 119947
  ├─ IAStrategyConfiguration
  │     0{1}=[119949×3,119927×3,119929]  0{2}=[119930]  0{3}=[119950]  0{4}=[119951]
  │     1{1,2,3}=[119952]  1{4}=[119953]  2{1,2,3}=[119954]  2{4}=[119955]
  └─ IATestAntiRegressionDescriptor ──→ TIASkirmishDescriptor #119948（EXPR IA_Test）
                                             └─ GeneralStrategy ──→ TIAGeneralStrategy #120254

TIAGeneralStrategy #119926「AI Attack」（solo[0]）
  ├─ StrategyName  → LocalisationHash 788632811471 → us "AI Attack"
  ├─ FirstGenerator → TSequenceGeneratorDescriptor_Wargame #119956
  │      └─ GeneratorList → [120312 Capture, 120313 Attack ×4, 120314 Deploy, 120315 Supply]（7 项）
  └─ TransitionList → [ #119957, #119958 ]
        #119957: Origine #119956 → Condition Phase(2) #120316 → Destination #120317
                 #120317.GeneratorList = [Capture, Attack, AirStrike, Supply]
        #119958: Origine #120317 → Condition Wait(240) #120318 → Destination #120319
                 #120319.GeneratorList = [Capture, Attack, Supply, AirStrike, Capture]
```

- **它做的事**：给 AI 一套宏观行为编排。`StrategyName` 是显示名；`FirstGenerator` 是这套编排的起始生成器 `TSequenceGeneratorDescriptor_Wargame`（生成器自身带 1–14 个 `TMacroActionDescriptor_*` 的 `GeneratorList`）；`TransitionList` 把 AI 从一个生成器切到下一个（每条 `TIAGeneralStrategyTransition` = `Origine` → `Condition` → `Destination`）。
- **置信依据**：字段名 + 类型；41 条 `FirstGenerator` 全指向生成器，221 条 `TransitionList` 全指向 transition；生成器深档（152 个）与 transition 深档（260 条）的图从两端闭合。Eugen 的 Steel Division: Normandy 44 官方 Modding Manual（同引擎）AI 节写「The AI navigates from one TSequenceGeneratorDescriptor to another depending on TIAGeneralStrategyTransition. A TSequenceGeneratorDescriptor describes the AI's priorities while it is active.」—— 但这**不是 WGRD 的文档，也没有描述本类的字段**；只作「AI 策略 = 生成器 + transition 图」的旁证。
- **运行时未测**：`FirstGenerator` 是否被引擎当作初始状态、`TransitionList` 是否按顺序短路 / 全部应用、`Origine` 是否为硬门控、选择入口怎么选，都没有代码 / 实测证据（§8 的实验 GS-T1…GS-T7）。

### 1.2 边界：它不是什么

| 邻居 | 是什么 | 与本类的关系 |
|---|---|---|
| `TSequenceGeneratorDescriptor_Wargame` | 生成器 / 状态（152 个） | 本类 `FirstGenerator` 指向它；transition 的 `Origine` / `Destination` 也指向它 |
| `TIAGeneralStrategyTransition` | 转移边（260 条） | 本类 `TransitionList` 的唯一元素类型 |
| `TSequenceCondition_*` | 条件树（195 个，7 类） | `transition.Condition` 指向；本类不直接引用 |
| `TMacroActionDescriptor_*` | 宏观行动宏（193 个 / 10 类） | 生成器 `GeneratorList` 指向；本类不直接引用 |
| `TIASkirmishList` / `TIASkirmishDescriptor` | 全局选择入口（各 1 个） | **仅有的两个直接入边拥有者**（22 + 18 + 1 槽） |
| `TIAStratModuleDescriptor` | **单位级** IAStrat 偏好（78 个） | 0 引用；是另一层，容易同名混淆 |

---

## 2. 全库数据画像（只读重算，2026-12-21）

### 2.1 规模与声明属性

| 项 | 值 |
|---|---|
| 类名 / 实例 | `TIAGeneralStrategy` / **41** |
| class index | 328 |
| 实例 id | 119926–121185（有空洞） |
| TOPO | 40 top；**唯一 non-top = 120254**（测试策略） |
| 声明的属性 | **3 个**（无第 4 个；无 ClassNameForDebug / _ShortDatabaseName / GUID 等） |

| 属性 | 类型 | 属性 id | 有值 | fill | 目标 / 备注 |
|---|---|---|---:|---:|---|
| `FirstGenerator` | ObjectReference | 1815 | 41/41 | 1.0 | → `TSequenceGeneratorDescriptor_Wargame`；41 条 → 39 个不同 |
| `StrategyName` | LocalisationHash | 1814 | 41/41 | 1.0 | 本地化 hash（u64）；16 个不同 hash |
| `TransitionList` | List<ObjectReference> | 1816 | 40/41 | 0.976 | → `TIAGeneralStrategyTransition`；221 槽 → 210 条；缺属性的是 120254 |

> 与 `data/reports/schema_reference.json:27199–27250` 完全一致：objects=41，props 3 条，used 41 / 41 / 40。

### 2.2 名称谱系（16 个 hash：11 个可解、5 个未解析）

`StrategyName` 是 `LocalisationHash`，不是对象引用。41 个值 → **16 个不同 hash**；`us` 可解 **11** 个名，但 10 个策略都叫 AI Attack、9 个都叫 AI Defense Progressive。**同名不等于同图**（见 TL 长度列）。

| 名称（us） | hash | 策略数 | 策略 id | TransitionList 长度 |
|---|---|---:|---|---|
| AI Attack | 788632811471 | 10 | 119926、119931、119936、119941、119943、119944、119945、119946、119947、119949 | 2, 8, 8, 2, 2, 2, 3, 4, 4, 8 |
| AI Defense Progressive | 1817195111376 | 9 | 119927、119932、119937、119942、119950、119952、119953、119954、119955 | 13, 13, 13, 13, 10, 10, 5, 6, 5 |
| AI Defense Ultime | 33663017936 | 3 | 119928、119933、119938 | 5, 5, 5 |
| AI Rush | 7468882 | 3 | 119929、119934、119939 | 3, 3, 3 |
| AI alamo | 190363097 | 3 | 119930、119935、119940 | 8, 8, 8 |
| ∅ 未解析 58918822541199 | 58918822541199 | 2 | 119951、121068 | 14, 3 |
| AI Defense | 978451269455 | 2 | 121036、121101 | 8, 1 |
| ∅ 未解析 511567429 | 511567429 | 1 | 121169 | 1 |
| ∅ 未解析 511567430 | 511567430 | 1 | 121185 | 1 |
| ∅ 未解析 776944135737 | 776944135737 | 1 | 120254 | 0 |
| ∅ 未解析 7948190870992734 | 7948190870992734 | 1 | 121070 | 2 |
| AI Tuto 1 | 511567426 | 1 | 121130 | 1 |
| AI Tuto 2 | 511567427 | 1 | 121143 | 1 |
| AI Tuto 3 | 511567428 | 1 | 121155 | 1 |
| Neutral AI | 1665901642454 | 1 | 121053 | 5 |
| Turtle AI | 32739812751 | 1 | 121121 | 4 |

- 未解析的 5 个 hash / 6 个策略：`58918822541199` → 119951、121068（两个不同图共用）；`776944135737` → 120254；`7948190870992734` → 121070；`511567429` → 121169；`511567430` → 121185。
- 用 `core/schema_audit.py` 的 `load_dic_index` 扫 **21 个语言 / 3,575 个 .dic / 131,912 个索引键**（us、fr、ger、spa、ita、pol、ru、ukr、jpn、kor、chi、tc、da、fin、nor、swe、hol、anz、can、rfa、isr），这 5 个 hash **全部没有条目**（不是只缺 us 翻译）。
- 推测：`511567429` / `511567430` 紧接 AI Tuto 3 的 `511567428`，疑为 AI Tuto 4 / 5 的名称缺失；`58918822541199` 被 119951 与 121068 共用，可能是同一个旧名。**没有证据**。

### 2.3 TransitionList 的长度与边结构

- 40/41 有属性（120254 **没有这个属性**，不是 `[]`）；**221 槽 → 210 条不同 transition**：199 条被 1 个策略引用、**11 条被 2 个策略共用**（§4.5）。同一列表内无重复。
- 长度直方图（40 个策略）：

| 长度 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 策略数 | 6 | 5 | 5 | 3 | 6 | 1 | 7 | 2 | 4 | 1 |

  min 1，max 14（#119951），均值 5.525，中位 5，众数 8。**1 条边**的 6 个：121101、121130、121143、121155、121169、121185。
- 全库 **260** 条 transition 中 **50 条 0 入边**（不在任何策略列表里）。38/40 有列表的策略，其 `TransitionList[0]` 是 `FirstGenerator` 的 Phase(2) 边；两个例外：**119950**（首条 120265 是 `And(Wait(1), CMP(v1=[2], op=4, add2=200.0))`，120267 才是 Phase(2)）与 **121070**（首条 Origine 是 119956，但它的 FirstGenerator 是 121071）。
- **15 条列表内边从 FirstGenerator 不可达**（若 Origine 门控；6 个策略：119929 2、119932 4、119937 4、119952 2、119954 1、121070 2）。全库 26 条自环（20 条在用）、12 对重复 (O,D)。这些都与 `TIAGeneralStrategyTransition` 深档一致。

### 2.4 41 个实例的分布

| 组 | 数量 | id | 说明 |
|---|---:|---|---|
| solo 块 | 22 | 119926–119947（连续） | `IAStrategyListForSoloCampaign` 逐项按 id 顺序；前 15 个 = 5 原型 × 3 轮（Attack / Defense Progressive / Defense Ultime / Rush / alamo），后 7 个 = Attack×6 + Defense Progressive×1 |
| 配置块 | 7 | 119949–119955 | 只通过 `IAStrategyConfiguration`；mapType 0 → 119949 / 119950 / 119951；mapType 1 → 119952 / 119953；mapType 2 → 119954 / 119955 |
| 测试策略 | 1 | 120254 | `TIASkirmishDescriptor #119948.GeneralStrategy`；non-top；无 TransitionList；FG 120500=14×Test |
| 0 入边组 | 11 | 121036, 121053, 121068, 121070, 121101, 121121, 121130, 121143, 121155, 121169, 121185 | 名字：AI Defense×2、Neutral AI、Turtle AI、AI Tuto 1–3、无名×4；疑教程 / 任务脚本按导出名引用，未证 |

- **按名族**：AI Attack 10、AI Defense Progressive 9、AI Defense Ultime 3、AI Rush 3、AI alamo 3、AI Defense 2、AI Tuto 1–3 各 1、Neutral AI 1、Turtle AI 1、未解析 6（5 个 hash）。
- **常见误读**：solo 前缀的 119926–119947 是「22 个策略」而不是 22 种名字；后 7 个（119941–119947）只有 Attack 与 Defense Progressive 两种名字，但对象 / 图不同。同名策略的 FirstGenerator 与 TransitionList 都不一样。
- 完整 41 行见 [附录 A](#附录-a41-个实例全表)。

### 2.5 边界对象

- 本类的唯一目标类 `TSequenceGeneratorDescriptor_Wargame` 152 个（152 个里 137 个出现在策略图，若 Origine 门控则 129 个可达）；`TIAGeneralStrategyTransition` 260 条；`TSequenceCondition_*` 195 个；`TMacroActionDescriptor_*` 193 个（163 个被 GeneratorList 引用）。
- **不是** `TIAStratModuleDescriptor`（单位级 IAStrat，78 个）；**不在** `TUniteAuSolDescriptor.Modules` / T-34 链 / `/unit` 编辑器数据里。

---

## 3. 三个声明属性（`key_fields` 摘要）

### 3.1 `FirstGenerator` — 起始生成器（ObjectReference → TSequenceGeneratorDescriptor_Wargame；属性 id 1815）

- **含义**：这套策略状态机的初始生成器 / 起始状态（字段名 + 图结构推断；运行时未证）。它自己不带动作；动作在生成器的 `GeneratorList`（1–14 个 `TMacroActionDescriptor_*`）。
- **典型值**：41/41 有值、41 槽 → **39 个不同生成器**；#120290 同时是 119952 / 119953 的，**#120305** 同时是 119954 / 119955 的。全部目标存在且类型正确、无 null / 悬空。
  - 119926 → 119956（`Capture,Attack×4,Deploy,Supply`）
  - 119932 → 120001（`Capture×3,Deploy,Defense,Supply×2`）
  - 120254 → 120500（`Test×14`，non-top）
  - 121070 → 121071（`Capture,Attack×4,Reco,Deploy,Supply`；**不是任何自身边的 Origine**）
- **怎么改**：只填 `TSequenceGeneratorDescriptor_Wargame`，不能填宏动作 / transition / 策略 / 单位。改生成器内容（GeneratorList / FrontLineType / ForcedFrontlineRatio）前先克隆生成器，再往下克隆要动的宏（→ TPoolModel → TPoolElement）。共享的 120290 / 120305 不要原地改。换 FirstGenerator 后：列表里要仍有一条从它的 Phase(2) 边（38/40 如此）；121070 反例见 §5.5。
- **RTTI**：`TPropertyFastAndDumbReadWriteField<refptr<TSequenceGeneratorDescriptor>>`（re_rtti L12130）。

### 3.2 `StrategyName` — 显示名 hash（LocalisationHash；属性 id 1814）

- **含义**：显示用本地化 hash；不是对象名、不是选择键。EXE 调试串明说脚本要传 `TIAGeneralStrategy` 的 NDF **对象名**（「PAS le StrategyName」）；TIAS 入口按对象 id 引用。
- **典型值**：41 个 → 16 个不同 hash；11 个 us 可解（见 §2.2）；5 个未解析 hash / 6 个策略在 21 语言 3,575 个 .dic 里无条目。同名策略多：AI Attack ×10、AI Defense Progressive ×9。
- **怎么改**：新名字 → 复用现有 hash 或在 .dic 里加 u64 条目；编辑器值用 `hash:<u64>`。**改名不会改变选择 / 行为**（推测；GS-T3）；要区分多个新策略不能靠 StrategyName。删掉是否可加载未测（41/41 都有，别删）。
- **注意**：它是 `LocalisationHash`，在 NDF 里是 8 字节 u64，不是字符串；NFD 唯一让策略「有名字」的字段就是这个。

### 3.3 `TransitionList` — 状态转移表（List<ObjectReference → TIAGeneralStrategyTransition>；属性 id 1816）

- **含义**：该策略可评估的边列表。每条 `TIAGeneralStrategyTransition` = `Origine`（当前生成器）→ `Condition`（Phase / Wait / Compare / And / Or / Not 条件树）→ `Destination`（下一个生成器）。列表有顺序；是否按顺序短路、是否所有成立都应用未知。
- **典型值**：40/41 有值（**唯一缺属性的是 120254**，不是 `[]`）。221 槽 → 210 条不同 transition（199×1 + 11×2），同一列表内无重复；长度 1–14（均值 5.525，§2.3）；13 条 / 14 条各 4 / 1 个；全库 260 条 transition 中 50 条 0 入边。
- **怎么改**：只填 `TIAGeneralStrategyTransition`。改一条边前先克隆它（以及 Condition 整棵树），再改克隆 strategy 的列表槽。**11 条被两个策略共用**：119957 / 119958 → 119926 + 121070；120105–120107 → 119946 + 119947；120291 → 119952 + 119953；120306–120310 → 119954 + 119955。新增边不一定生效（Origine 可达 + Condition 可成立）；不要排序 / 去重 / 删自环。
- **RTTI**：`TPropertyFastAndDumbReadWriteField<evector<refptr<TIAGeneralStrategyTransition>>>`（re_rtti L12132）。

---

## 4. 引用关系（全量）

### 4.1 出边（本类 → 别类）

| 属性 | 目标类 | 槽 | 不同目标 | 说明 |
|---|---|---:|---:|---|
| `FirstGenerator` | `TSequenceGeneratorDescriptor_Wargame` | 41 | 39 | 共享：120290→(119952,119953)、120305→(119954,119955) |
| `TransitionList` | `TIAGeneralStrategyTransition` | 221（40 个列表） | 210 | 199 条×1 + 11 条×2；全库 260 条中 50 条未被任何策略引用 |
| `StrategyName` | —（hash） | — | — | 非 ObjectReference |

41 + 221 = **262 个引用槽**，0 悬空、0 错类；无其它引用属性。

### 4.2 入边（别类 → 本类）

全库 126,019 个对象的所有属性（递归 List / Map / MapList）扫描：**只有 TIASkirmishList #119925 与 TIASkirmishDescriptor #119948 两个拥有者，合计 41 槽 → 30 个不同策略**。

| 拥有者 | 属性 | 槽 | 不同策略 |
|---|---|---:|---:|
| `TIASkirmishList #119925` | `IAStrategyListForSoloCampaign` | 22 | 22（119926–119947 顺序） |
| `TIASkirmishList #119925` | `IAStrategyConfiguration` | 18 | 10 |
| `TIASkirmishDescriptor #119948` | `GeneralStrategy` | 1 | 1（120254） |
| **合计** | | **41** | **30** |

- 入度直方图：**0×11、1×24、2×2、3×3、4×1**。重复引用：119927 4 槽（solo[1] + cfg[0][1][3..5]）、119949 / 119952 / 119954 各 3 槽、119929 / 119930 各 2 槽。
- **11 个 0 入边**：121036, 121053, 121068, 121070, 121101, 121121, 121130, 121143, 121155, 121169, 121185。
- 其它类 / 属性 → 0。`TIASkirmishList` 自己 top、0 入边、无 EXPR；`TIASkirmishDescriptor #119948` 有 EXPR `IA_Test`、`NeverMiss=True`、`NoCrit=True`。

### 4.3 选择入口细表

**IAStrategyListForSoloCampaign（22 槽，22 个不同，按 id 连续顺序）**

| 槽 | 策略 id | StrategyName（us） | FirstGenerator | TL 条数 |
|---:|---:|---|---|---:|
| 0 | 119926 | AI Attack | 119956 | 2 |
| 1 | 119927 | AI Defense Progressive | 119959 | 13 |
| 2 | 119928 | AI Defense Ultime | 119973 | 5 |
| 3 | 119929 | AI Rush | 119979 | 3 |
| 4 | 119930 | AI alamo | 119983 | 8 |
| 5 | 119931 | AI Attack | 119992 | 8 |
| 6 | 119932 | AI Defense Progressive | 120001 | 13 |
| 7 | 119933 | AI Defense Ultime | 120015 | 5 |
| 8 | 119934 | AI Rush | 120021 | 3 |
| 9 | 119935 | AI alamo | 120025 | 8 |
| 10 | 119936 | AI Attack | 120034 | 8 |
| 11 | 119937 | AI Defense Progressive | 120043 | 13 |
| 12 | 119938 | AI Defense Ultime | 120057 | 5 |
| 13 | 119939 | AI Rush | 120063 | 3 |
| 14 | 119940 | AI alamo | 120067 | 8 |
| 15 | 119941 | AI Attack | 120076 | 2 |
| 16 | 119942 | AI Defense Progressive | 120079 | 13 |
| 17 | 119943 | AI Attack | 120093 | 2 |
| 18 | 119944 | AI Attack | 120096 | 2 |
| 19 | 119945 | AI Attack | 120099 | 3 |
| 20 | 119946 | AI Attack | 120103 | 4 |
| 21 | 119947 | AI Attack | 120108 | 4 |

**IAStrategyConfiguration（外层 key 0/1/2 × 内层 key 1–4；18 槽 / 10 个不同）**

| mapType（外层 key） | victory key（内层 key） | 策略列表（id×次数） | 不同 |
|---:|---:|---|---:|
| 0 | 1 | 119949×3, 119927×3, 119929 | 3 |
| 0 | 2 | 119930 | 1 |
| 0 | 3 | 119950 | 1 |
| 0 | 4 | 119951 | 1 |
| 1 | 1 | 119952 | 1 |
| 1 | 2 | 119952 | 1 |
| 1 | 3 | 119952 | 1 |
| 1 | 4 | 119953 | 1 |
| 2 | 1 | 119954 | 1 |
| 2 | 2 | 119954 | 1 |
| 2 | 3 | 119954 | 1 |
| 2 | 4 | 119955 | 1 |

- RTTI 类型：`TFastHashMap<TMapTypeForSkirmishList::Type, TFastHashMap<ModernWarfareEndGameVictoryCondition::Type, evector<refptr<TIAGeneralStrategy>>>>`（re_rtti L11874–11883）。**只知类型名，不知枚举成员名**；0/1/2 与 1–4 的具体所指（哪种地图 / 哪种胜利条件）是推测。
- 41 槽 − 30 个不同 = 11 个额外槽：119927 4 槽、119949 / 119952 / 119954 各 3 槽、119929 / 119930 各 2 槽；其余 24 个各 1 槽。
- **EXE 佐证**：0x15f2ee0 `IAStrategyListForSoloCampaign`、0x15f2f20 `IAStrategyConfiguration`、0x15f2f38 `IAStrategyOverrideByMap`（**这个属性在当前 NDF 里不存在**）；0x15f2f50 起法文串说「Campagne Strategique : L'indice de strategie IA Strat demande n'est pas valide.」「… L'IA lancee sera la premiere de la liste, si celle-ci n'est pas vide.」；0x15f5c20 起说脚本必须传 `TIAGeneralStrategy` 的 **NDF 对象名（PAS le StrategyName）**、对象必须 **EXPORT**、示例 `export Strategie_IA_Attaque is TIAGeneralStrategy(...)`。→ 选择看起来既有「按列表索引」也有「按导出对象名」的入口；具体是谁调用、优先级如何，未查。

### 4.4 T-34 / 单位链：0 命中

- 从 `Unit_T34_85M #19914` 沿 ObjectReference 递归 BFS：**295 个对象 / 420 条引用边**；`TIAGeneralStrategy` / `TSequence*` / `TMacroAction*` 命中 **0**。
- T-34 的 `IAStratModule #21184 → #34723` 是 `TIAStratModuleDescriptor`，另一个类、无引用边。
- `data/editor/project.json` 中 `GeneralStrategy` / `FirstGenerator` / `TransitionList` / `StrategyName` 出现次数均 **0** → `/unit` 当前不导入本类。要编辑请走表编辑器或直接 NDF 对象层。

### 4.5 共享与影响半径（改之前必读）

| 共享对象 | 内容 |
|---|---|
| **FirstGenerator** | 120290 → 119952,119953；120305 → 119954,119955 |
| **Transition（11 条，各 2 策略）** | 119957,119958 → 119926+121070；120105,120106,120107 → 119946+119947；120291 → 119952+119953；120306–120310 → 119954+119955 |
| **完全相同的 TransitionList** | 119926 与 121070 都 = [119957,119958]，但 FirstGenerator 不同（119956 vs 121071） |
| **策略对象被多个 TIAS 槽引用** | 119927×4；119949 / 119952 / 119954 各×3；119929 / 119930 各×2 |
| **StrategyName hash 共用** | AI Attack ×10（788632811471）、AI Defense Progressive ×9（1817195111376）、AI Defense Ultime ×3、AI Rush ×3、AI alamo ×3、AI Defense ×2、58918822541199 ×2 |
| **下游生成器** | 120335 被 11 个策略用（52 条 transition 指向它）；120333 被 3 个；另 12 个生成器各被 2 个策略用；120290 / 120305 是 2 个策略的 FirstGenerator |
| **下游宏对象** | 163/193 个 `TMacroActionDescriptor_*` 被 GeneratorList 引用；单对象最多 108 次（#120569 Capture）；改宏字段（NumberOfMacro / PoolModelList / Duration…）不克隆会串改很多 AI |

**默认动作**：不要原地改 `#120290`、`#120305`、11 条共享 transition、119926 的列表、120335 或任何共享宏。先克隆 strategy → transition → 条件树 → 生成器 → 宏 / 池。

---

## 5. 典型样本（全值）

### 5.1 `#119926`「AI Attack」— 最短完整链（solo[0]）

- `StrategyName` 788632811471 → us `AI Attack`；`FirstGenerator` **119956**。
- 119956.GeneratorList：`[120312 Capture, 120313 Attack, 120313 Attack, 120313 Attack, 120313 Attack, 120314 Deploy, 120315 Supply]`（7 项）。
- `TransitionList` = `[119957, 119958]`：
  - 119957：Origine 119956 → **Condition `TSequenceCondition_Phase` #120316（PhaseType=2）** → Destination **120317**（GeneratorList `[Capture, Attack, AirStrike, Supply]`）
  - 119958：Origine 120317 → **Condition `TSequenceCondition_Wait` #120318（Time=240）** → Destination **120319**（`[Capture, Attack, Supply, AirStrike, Capture]`）
- 入边 1：solo[0]。与 **121070** 共享这两条 transition 和 FirstGenerator 119956（但 121070 的 FirstGenerator 是 121071）。

### 5.2 `#119932`「AI Defense Progressive」— 最全防守链（solo[6]）

- FirstGenerator **120001**：`[Capture, Capture, Capture, Deploy, Defense, Supply, Supply]`（7 项）。
- 13 条 transition：120002–120014。首条 120002：120001 → Phase(2) → **120373**（`[Defense, Capture, Supply, AirStrike, Capture]`）。
- 120003（Compare→120375，FL=1 / ratio=0.6 的进攻型清单）与 120004（Compare→120377）同出 120373；4 条不可达边（120008,120009,120010,120012）；自环 120008。
- 用到共享生成器 120333、120335。入边 1（solo[6]）。与 119927 / 119950 / 119952–119955 同属 Defense Progressive 名族但图不同。

### 5.3 `#119951` — 最长边表 / 未解析名（cfg[0][4][0]）

- `StrategyName` hash **58918822541199**（未解析；与 121068 共用）；FirstGenerator **120275**：`[Capture×5, Deploy, Supply, Attack, AirStrike, Attack]`（10 项）。
- `TransitionList` **14 条**（120276–120289，最长）；自环 120283 / 120284 / 120285；configuration 的 mapType 0 / victory key 4 槽。
- 同 hash 的 121068 只有 3 条边 / 6 项首清单 —— 再次说明「同名 ≠ 同图」。

### 5.4 `#120254` — anti-regression 测试策略（唯一 non-top，无 TransitionList）

- `StrategyName` **776944135737**（未解析）；非 top；**没有 `TransitionList` 属性**（不是空列表）。
- FirstGenerator **120500**（也 non-top）：GeneratorList = **14 × `TMacroActionDescriptor_Test`**（14 个 Test 宏对象全在这里）。
- 唯一入边：`TIASkirmishDescriptor #119948.GeneralStrategy`（`#119948` 来自 `TIASkirmishList.IATestAntiRegressionDescriptor`；EXPR `IA_Test`、NeverMiss=True、NoCrit=True）。
- 0 条 transition。不要拿它当普通模板；它也不在 solo 列表 / 配置表里。

### 5.5 `#121070` — FirstGenerator 不是任何边的 Origine（0 入边）

- `StrategyName` **7948190870992734**（未解析）；0 入边；FirstGenerator **121071**：`[Capture, Attack×4, Reco, Deploy, Supply]`（8 项）。
- `TransitionList` = `[119957, 119958]`，**与 119926 逐项相同**；但两条边 Origine 是 119956 / 120317，都不等于 121071。
- 判读（未测）：若引擎按 Origine 门控，它的整张边表是死数据（与 119929 等的 15 条不可达边同类）；若不门控，它只是「换了首清单的 Attack 变体」。这是 GS-T5 的直接样本。

### 5.6 `#121130`「AI Tuto 1」— 极简教程边（1 条 transition，0 入边）

- FirstGenerator **121126**：`[Capture, Defense]`；`TransitionList` = `[121129]`：121126 → **Phase(2)** → 121127。
- 同族：121143「AI Tuto 2」、121155「AI Tuto 3」（各 1 条边）；121169 / 121185 紧接 hash 511567429 / 511567430（疑 Tuto 4/5 名，未解析）。全部 0 入边。

### 5.7 `#119949` — 配置重复槽（cfg[0][1] 的 0..2 三个槽）

- AI Attack；FirstGenerator **120255**：`[Deploy, Capture×3, Supply×2]`（6 项，Deploy 开局）；8 条 transition。
- 在 `IAStrategyConfiguration[0][1]` 中与 119927×3、119929×1 一起出现：**119949×3**。重复槽是权重 / 占位 / 只是三份相同条目，未知（GS-T2 D）。

### 5.8 `#119952` — 共享 FirstGenerator（cfg[1][1..3]）

- FirstGenerator **120290**（与 **119953** 共用）：`[Capture×3, Deploy, Attack, Supply×2, Reco]`（8 项）。
- 10 条 transition；与 119953 共用 120291；在 119953 里只有 5 条不同的边。改 120290 会同时影响二者 → 先克隆。

---

## 6. 怎么用 / 怎么改（操作手册）

1. **定位**：表编辑器 → `TIAGeneralStrategy`（41 个；#119926 是 `AI Attack` 的典型）。或从 `TIASkirmishList #119925` 的列表槽 / `TIASkirmishDescriptor #119948.GeneralStrategy` 进入。**不要**从 `/unit` 的 T-34 找。
2. **选模板**：最短完整链用 `#119926`（2 条边）；要完整防守链用 `#119932`（13 条）；要最长边表用 `#119951`（14 条）；极简 1 条边用 `#121130`。不要用 `#120254`（测试）或 `#121070`（异常）当模板。
3. **克隆顺序**（共享很重，全部用新 id）：
   - `TIAGeneralStrategy`（主体）→
   - `TransitionList` 里要改的 `TIAGeneralStrategyTransition` → 它的 `Condition` 根与整棵条件树（And/Or/Not 的子节点也要克隆）→
   - 需要改 `GeneratorList` / `FrontLineType` / `ForcedFrontlineRatio` 时，克隆 `TSequenceGeneratorDescriptor_Wargame` 与其中要改的 `TMacroActionDescriptor_*`（→ `PoolModelList` → `TPoolModel` → `TPoolElement`）。
   - 把克隆 strategy 的 `TransitionList[i]` 改指克隆 transition；克隆 transition 的 `Origine` / `Destination` 改指克隆生成器。原版对象别动。
4. **字段约束**：
   - `StrategyName`：LocalisationHash（u64），41/41 有值；只是显示名。编辑器用 `hash:<u64>`；新名字在 .dic 加条目（21 语言）。
   - `FirstGenerator`：唯一合法目标 `TSequenceGeneratorDescriptor_Wargame`；原版 41/41 有值，0 悬空 / 错类。
   - `TransitionList`：唯一合法元素 `TIAGeneralStrategyTransition`；List<ObjectReference>；原版 40/41 有（120254 无属性），不要拿「空列表」替代缺属性（默认未知）。
   - 没有第 4 个属性；不能写 ClassNameForDebug / _ShortDatabaseName 等（严格 schema）。
5. **保持状态图规律**：38/40 的首条边 = FirstGenerator 的 Phase(2)；换 FirstGenerator 后要检查列表里有从它的 Phase(2) 边（例外 119950 / 121070）。不要排序、去重、删自环；15 条不可达边 / 50 条孤儿边 / 26 条自环是原版数据，别「修」。
6. **让它上场**：只在 `TIAGeneralStrategy` 新增对象不会被用。改 `TIASkirmishList #119925.IAStrategyListForSoloCampaign` 的槽（22 个）、`IAStrategyConfiguration[mapType][victoryKey]` 的列表（3×4），或 `TIASkirmishDescriptor #119948.GeneralStrategy`（测试）。`#119925` 是 top、0 入边、无 EXPR 的 singleton；克隆它 / 改它的列表是否被引擎采用未验证。EXE 说 solo campaign 脚本按导出的**对象名**或列表**索引**选（不是 StrategyName），索引非法退回第一项。
7. **静态校验**：3 个属性都在声明内；目标类正确、无悬空；`FirstGenerator` 是 `TSequenceGeneratorDescriptor_Wargame`；`TransitionList` 全是 `TIAGeneralStrategyTransition`；保留 38/40 的 Phase(2) 入口规律；检查是否碰了共享对象。
8. **动态验证**：按 §8 的 GS-T1…GS-T7，在 lead 的统一测试通道跑 AI 对 AI 对照。没有实测前，不要宣称某个名字 / 重复槽位 / 入口修改有确定行为。

---

## 7. 常见坑（TL;DR）

1. **`StrategyName` 不是选择键**（EXE 文案：要传 NDF 对象名，PAS le StrategyName）。改名 / 换名不会改变行为或让它可选 —— 推测，GS-T3。
2. **不是单位模块**：T-34 BFS 295 个对象 0 命中，`data/editor/project.json` 也不含本类。单位级是 `TIAStratModuleDescriptor`，别混。
3. **属性层级**：`FirstGenerator` 是 strategy 的字段，指向生成器；`TransitionList` 指向 transition；生成器里才是 `GeneratorList` → 宏；transition 里才是 `Condition`。别把宏 / 生成器填进 `TransitionList`。
4. **共享很重**：11 条 transition ×2 策略；120290 / 120305 各是两个策略的 FirstGenerator；41 个列表槽只有 30 个不同策略；119926 与 121070 的列表逐项相同；下游 120335 被 11 个策略用、宏对象最多被引用 108 次。**改前先克隆整条链**。
5. **不是每条 transition 都能触发**：260 条里 50 条不在任何策略列表；列表内 15 条从 FirstGenerator 不可达（6 个策略）；121070 的 FirstGenerator 不是任何边的 Origine；119950 首条不是 Phase(2)。只把 transition 加进列表 ≠ 生效。
6. **`#120254` 是测试策略**：唯一 non-top、唯一没有 `TransitionList` 属性（不是 `[]`）、FG 120500 = 14×Test 且也 non-top；入口是 `TIASkirmishDescriptor #119948.GeneralStrategy`。不要拿它当普通模板。
7. **同名不代表同图**：10 个 AI Attack、9 个 AI Defense Progressive、16 个 hash / 41 个策略。按 id 定位；6 个策略的 5 个 hash 在 21 语言 / 3,575 个 .dic 里都没有，游戏可能显示不出名字（未测）。
8. **11 个 0 入边策略**（121036,121053,121068,121070,121101,121121,121130,121143,121155,121169,121185）不在任何 TIAS 列表 / 配置；可能由教程 / 任务脚本按导出名使用，也可能就是未用数据。改它们未必影响遭遇战 AI。
9. **只新增 strategy 不生效**：要接进 `#119925` 的 solo 列表 / 配置或 `#119948.GeneralStrategy`；`#119925` 是 top、0 入边、无 EXPR 的 singleton（克隆是否被采用未测）。
10. **`IAStrategyConfiguration` 不要擅自去重**：`0{1}` 有 119949×3、119927×3；可能是权重 / 占位；key 的枚举名也只有 RTTI 类型名。`IAStrategyOverrideByMap` 是 EXE 字符串但本 NDF 类没有此属性。
11. **不要「修」原版奇怪数据**：38/40 首条 Phase(2) 但 119950 与 121070 例外；26 条自环、12 对重复 (O,D)、15 条不可达边、119951 的 14 条边。无实测前别排序 / 去重。
12. **`TransitionList` 缺属性 ≠ `[]`**（120254 是缺属性；40 个有属性者至少 1 条）。稀疏写法的运行默认未知（GS-T4）。
13. **`StrategyName` 类型是 LocalisationHash**：别写字符串；`hash:<u64>`。复用现有 hash 只能显示成已解出的 11 个名字之一。
14. **`FirstGenerator` / `TransitionList` 稀疏但都合法**：41/41 有 FirstGenerator、40/41 有 TransitionList；不要因为「没有默认值」就乱补；缺属性在 schema 上允许（实例稀疏规则），但行为未测。

---

## 8. 实验规格（全部 `not_run`，交 lead 统一测试通道）

> 基线：clone 整条链 + 同图 / 同难度 / 同种子 AI 对 AI，每档 ≥3 局。子 Agent 不启动游戏。

### GS-T1 `GS-T1-solo-list-selection` — solo 22 条列表是否控制选策略

A=原版；B=克隆 #119925 把 22 项全改为 #119926（AI Attack）；C=克隆 #119925 把 solo[0] 改为 #120254（14×Test / 0 transition）；D=克隆 #119925 只保留 [119926] 或倒序。记录开局 3 分钟的购买 / 占领 / 空袭 / 推进（Attack 特征 vs Test 停摆）。判读：B 变攻击 → 列表被消费；C 停摆 → 槽生效；D 回退第一项 → 对应 EXE「索引非法→第一项」；全无差异 → 该模式不用 solo 列表（转 GS-T2）。

### GS-T2 `GS-T2-config-map-victory-weights` — 3×4 配置表与重复槽

原表见 §4.3。变体：A=原版；B=把 0{1} 改成仅 [119926]；C=把 0{1} 改成 [120254]；D=把 0{1} 改成 [119927×10,119949,119929] 与原 [119927×3,119949×3,119929] 的出现频率比；E=0{1} 与 0{4} 对调。固定 mapType=0 地图，覆盖 victory key 1 与 4（若可设），每格 ≥15 局或记录前 10 次行为类别。判读：B/C 变化 → 配置被读；只 mapType 0 变 → 外层=地图类型；0{1} vs 0{4} → 内层=胜利条件；D 频率随重复变 → 重复=权重；无差异 → 配置未被该模式用或另有覆盖。

### GS-T3 `GS-T3-strategyname-is-label-only` — 名字是否只影响显示

A=#119926 原版；B=克隆 #119926 链，StrategyName 改为 1817195111376（AI Defense Progressive）；C=克隆后删除 StrategyName；D=改为未解析 511567429。分别放入 solo[0] 跑。判读：B/D 仍为 Attack 行为 → 名字不参与选择；B 变 Defense → 引擎按名匹配（与 EXE 文案矛盾）；C 可加载且行为同 → 该属性可选，否则必需；记录 UI / 日志显示名。

### GS-T4 `GS-T4-missing-transitionlist-and-test-strategy` — 缺 TransitionList / 非 TOPO

A=把 #120254 原样放 solo[0]；B=克隆 #119926 删除 TransitionList；C=克隆 #119926 把 TransitionList 设为 `[]`；D=克隆 #120254 补一条从 #120500 出发的 transition（克隆 #119957 改 Origine=#120500；Condition / Destination 保持），设 TransitionList=[该边]；可选 E=把 #120500 换成普通 top 生成器 #119956。判读：A 仅 Test 不动 → 缺省=无转移；B/C 停首清单 → 无 transition；D 可切 → 补边生效；加载失败 / 不动作 → 缺属性或非 TOPO 不可用。

### GS-T5 `GS-T5-firstgenerator-is-entry-and-121070` — FirstGenerator 权威 & 121070 异常

A=把 #121070 原版放 solo[0]；B=克隆 #121070 把 FirstGenerator 改 #119956；C=克隆 #119926 把 FirstGenerator 改 #121071；D=#119926 基线。记录开局清单（#121071 含 Reco，8 项；#119956 7 项）及 Phase(2) 后是否 119956→120317 切换。判读：A 永不切 → FirstGenerator 起始 + Origine 门控；A 仍切 → Origine 非门控；B/C 首清单随 FG 变 → FirstGenerator 是入口。

### GS-T6 `GS-T6-shared-generator-transition-clone-radius` — 共享半径与克隆纪律

A=基线 #119952 / #119953；B=克隆 #119952 + #120290，克隆生成器 GeneratorList 只留 Capture，克隆 strategy.FirstGenerator 指它；C=不克隆直接改 #120290.GeneratorList 只留 Capture；D=克隆 #119952 + 共享 transition #120291 改 Destination。同图同种子 ≥3 局。判读：B 只变 119952、119953 不变 → 必须克隆；C 两个都变 → 共享半径确认；D 只变 119952 → transition 也需克隆。

### GS-T7 `GS-T7-unreferenced-strategies-usable` — 11 个 0 入边策略可用吗

A=原版 solo；B=把 solo[0] 换成 #121130（AI Tuto 1：FG [Capture,Defense]，1 条 Phase(2)→121127）；C=#121121（Turtle AI）；D=#121036（AI Defense）；E=#121053（Neutral AI）。每档 ≥3 局。判读：能加载并按首清单行动 → 只是 TIAS 未引用（脚本引用未证）；加载失败 / 不行动 → 旧数据或需额外入口。同时看未解析名显示。

---

## 9. 未决问题（open_questions）

1. `IAStrategyListForSoloCampaign` 的 22 条怎么被消费：随机均匀、按索引（EXE 提到「策略索引」、非法回退第一项）、按难度 / 地图 / 阵营？谁调用？是否只用于 solo campaign 或也用于 skirmish？
2. `IAStrategyConfiguration` 外层 0/1/2（`TMapTypeForSkirmishList::Type`）与内层 1–4（`ModernWarfareEndGameVictoryCondition::Type`）的枚举成员名 / 实际地图、胜利条件映射；是否覆盖 solo 列表（119927/119929/119930 同时在两处）。
3. `0{1}` 里 119949×3、119927×3 的重复是权重、优先级、候选槽还是历史遗留？随机选槽是否让概率 = 3/7？未测。
4. 11 个 0 入边策略由谁使用（AI Tuto 1–3 是否教程？Neutral AI / Turtle AI / AI Defense 是否任务脚本？）—— NDF 无入边，脚本未验证。
5. 5 个未解析 StrategyName hash（21 语言 3,575 .dic 无条目）是删文本、开发中名称还是没本地化？511567429/511567430 是否 AI Tuto 4/5？游戏里怎么显示？
6. 为什么 10 个策略同名 AI Attack、9 个同名 AI Defense Progressive？是难度 / 地图变体共享 UI 名还是复制未改名？
7. FirstGenerator 的运行时权威性：引擎真从它开始吗？若它不是任何边 Origine（121070）或首条不是 Phase(2)（119950）会怎样？（GS-T5）
8. `TransitionList` 缺失（只有 120254）是否等价于空表 / 无转移？原版没有空列表；默认未知。（GS-T4）
9. 120254 唯一 non-top、其 FG 120500 也 non-top：TOPO 是导出标记还是加载集合？引擎 / 工具是否仍加载它（它被 #119948.GeneralStrategy 直接引用）？
10. Origine 是否硬门控：若不是，15 条不可达边和 121070 的整张列表仍可能触发；若是，它们全死。需要 GS-T5 + transition 深档实验。
11. 共享 FirstGenerator 120290 / 120305（两策略不同 TransitionList）：运行期按 (strategy, currentGenerator) 找边还是全局按 generator 找？若全局会不会把两个状态机混在一起？
12. StrategyName 是否只影响显示：改 / 删 / 未解析 hash 会不会影响加载、UI 排序或脚本按名搜索？EXE 的「PAS le StrategyName」只说明某条调试命令。
13. `IAStrategyOverrideByMap`（EXE 字符串 0x15f2f38）在当前 NDF 没有对应属性 —— 是脚本 / 旧版 / 外部覆盖？会否覆盖 `IAStrategyConfiguration`？
14. 同一策略对象被多个 TIAS 槽引用（119927×4、119949×3 等）时，是否只实例化一份状态？双方 / 多 AI 同时用同一策略有无共享状态问题？
15. 121036 / 121101 名为 AI Defense（不是 Progressive / Ultime）；是否旧版 / 未完成？6 个未解析名 / 未本地化的策略是测试残留吗？
16. 删除 StrategyName / FirstGenerator 会不会加载失败？（41/41 都有；稀疏规则上可缺，但运行时未测。）
17. 克隆 #119925 这种 top、0 入边、无 EXPR 的单例是否会被引擎采用，还是只能改原对象 / 由脚本注入？未验证。

---

## 10. 证据与来源

### 10.1 关键证据（只读，2026-12-21 全量重算）

- **数据基准**：`everything.ndfbin` 1,578,004 B / SHA-256 `6B829A65…9DC2C8`；126,019 对象 / 375 类 / 1,996 属性；本类 class index 328；属性 id 1814 StrategyName / 1815 FirstGenerator / 1816 TransitionList。
- **schema_reference**：`:27199–27250` → objects=41；FirstGenerator used 41 / fill 1.0；StrategyName used 41 / 1.0；TransitionList used 40 / 0.976。
- **实例**：41 个，id 119926–121185；40 top，唯一 non-top 120254；只写 3 个声明属性。
- **出边**：FirstGenerator 41 → 39 个生成器（共享 120290 / 120305）；TransitionList 221 槽 → 210 条（199×1 + 11×2）；目标类全对、无悬空；同一列表无重复。全库 260 条 transition 中 50 条 0 入边。
- **长度**：40 个有属性者 1×6、2×5、3×5、4×3、5×6、6×1、8×7、10×2、13×4、14×1；max 14（119951）；1 条边的 6 个（121101,121130,121143,121155,121169,121185）。
- **120254**：FG 120500 = 14×Test（14 个 Test 宏对象全在这里）；FG 与策略都 non-top；0 transition；入口 #119948.GeneralStrategy。
- **StrategyName**：16 个 hash，11 个 us 可解名；5 个 hash / 6 个策略在 21 语言 / 3,575 个 .dic / 131,912 键中全无条目。
- **入边**：全库仅 41 槽 → 30 个不同：TIASkirmishList #119925 solo 22 + config 18、TIASkirmishDescriptor #119948.GeneralStrategy 1；入度 0×11 / 1×24 / 2×2 / 3×3 / 4×1；11 个 0 入边（列表见 §4.2）。
- **solo / config 映射**：见 §4.3 与附录 B（22 项按顺序；config 0/1/2 × 1–4；18 槽 / 10 个不同）。
- **T-34**：BFS 295 对象 / 420 边；本类 / TSequence* / TMacroAction* 0 命中；`data/editor/project.json` 0 次出现。
- **共享**：11 条 transition 各 2 策略；119926 与 121070 列表相同；120290 / 120305 FirstGenerator 共用；119927×4、119949/119952/119954×3、119929/119930×2 槽；下游 120335 被 11 策略用。
- **RTTI**：re_rtti L12129 TIAGeneralStrategy；L12130 FirstGenerator refptr<TSequenceGeneratorDescriptor>；L12132 TransitionList evector<refptr<TIAGeneralStrategyTransition>>；L11864–11869 / L11874–11882 / L12084–12090 是 TIAS 列表 / 配置引用本类的 traits；L12122–12127 是 transition evector traits。
- **EXE**（30,103,040 B；SHA-256 `FE70E785…CECDE`）：0x15f58bc 类名，0x15f58d0 StrategyName，0x15f58e0 FirstGenerator，0x15f58f0 TransitionList；0x15f2ee0 / 20 / 38 三个 TIAS 属性；0x15f2f50 起「索引非法→第一项」法文串；0x15f5c20 起「传 NDF 对象名（PAS le StrategyName）、必须 EXPORT」法文串。
- **交叉深档**：TIAGeneralStrategyTransition（40 策略 / 221 槽 / 210 边 / 50 孤儿 / 38 首条 Phase2 / 15 不可达）；TSequenceGeneratorDescriptor_Wargame（152 生成器 / 1,054 项 / 137 在策略图 / 120335 被 11 策略用）；TSequenceCondition_Compare（260 条中 159 条根 Compare；29 策略间接用 Compare）。
- **文档**：UNIT_SCHEMA.md:348（41/3 行）、:313（transition）、:612（TIASkirmishDescriptor）；05-identity-logic.md / 00-overview.md grep 本类关键词 0 命中。

### 10.2 来源清单

- `docs/modules/DEEP_PLAN.md` §2（L27–L47）与 §3（L54–L63）；`docs/modules/DEEP_QA.md`（14 个必填键）。
- `data/reports/schema_reference.json:27199–27250`；`data/ndf/everything.ndfbin`（SHA-256 `6B829A65…9DC2C8`）。
- `docs/UNIT_SCHEMA.md:348` / `:313` / `:612`；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4（L75–90）、§4.2–4.4（L420–487）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（L39–86）。
- `docs/modules/deep/TIAGeneralStrategyTransition.json` / `.md`（§2.2、§2.4–2.5、§5、附录 A）；`TSequenceGeneratorDescriptor_Wargame.json` / `.md`；`TSequenceCondition_Compare.json` / `.md`。
- `data/orig/WarGame3.exe.orig`（只读字符串）；`archive/shelved/reverse_engineering/re_rtti.txt` L11864–11883、L12084–12090、L12114–12132、L12135–12137。
- `docs/modules/05-identity-logic.md`（L181–196 仅 TIAStratModuleDescriptor；grep 0）；`docs/modules/00-overview.md`（grep 0）；`data/editor/project.json`（本类 0）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`：上述 7 个词 grep 0 命中。
- `archive/research/rd_mod-src/development/docs/*.md`：grep 0 命中（DATA_MODEL.md:78 只有单位级 IAStratModule）。
- https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf （Eugen · Steel Division: Normandy 44 Modding Manual · AI 节；2026-12-21 web_search 索引摘录；直接 web_fetch 404；SD44 不是 WGRD，只作同引擎旁证）。
- 2026-12-21 web_search：`TIAGeneralStrategy` / `IAStrategyListForSoloCampaign` / `TSequenceGeneratorDescriptor` / `Wargame Red Dragon FirstGenerator` 等无本类专页（只有 SD44 手册摘录与通用 AI 讨论）。

### 10.3 方法与边界

- 只读 `core/ndf.py` 全量解析；重算脚本在 `%TEMP%`（`gs_analyze.py` / `gs_extra.py` / `gs_table.py` / `gs_build.py`）。没有启动游戏、没有改 NDF、没有改其它文件。
- 引用口径：所有 126,019 个对象的全部属性（递归 List / Map / MapList）；「入边」= 指向某个 TIAGeneralStrategy 的 ObjectReference 槽数；「在用」= 出现在本类 TransitionList 里的 transition（210 条），「孤儿」= 其余（50 条）。
- 「可达」= 假定 Origine 是当前状态门控，从 FirstGenerator 沿该策略自己的 TransitionList 做 BFS；该假设未验证（这是为什么有 15 条不可达边 / 121070 异常）。
- 名称解析：`core/schema_audit.py` 的 `read_dic` / `load_dic_index`（21 个语言，3,575 个 .dic，131,912 个索引键）。

---

## 附录 A：41 个实例全表

| id | StrategyName（us） | hash | FirstGenerator | FG 宏清单（类×次） | TL | 入边槽 / 入口 | top | 备注 |
|---:|---|---:|---:|---|---:|---|---|---|
| 119926 | AI Attack | 788632811471 | 119956 | Capture,Attack×4,Deploy,Supply | 2 | solo[0] | 是 | solo[0]；与 #121070 共用 TransitionList [119957,119958]，也与 #121070 共用 FirstGenerator #119956（#119926 的边从它出发） |
| 119927 | AI Defense Progressive | 1817195111376 | 119959 | Capture×3,Deploy,Defense,Supply×2 | 13 | solo[1]；cfg[0][1][3..5] | 是 | 入边 4 槽（solo[1] + cfg[0][1][3..5]）；13 条 transition；与 119929/119930 等共用若干生成器 |
| 119928 | AI Defense Ultime | 33663017936 | 119973 | Deploy,Capture×2,Defense,Supply | 5 | solo[2] | 是 | solo[2]；AI Defense Ultime；5 条 transition |
| 119929 | AI Rush | 7468882 | 119979 | Deploy,Capture,Attack×2,AirStrike,Supply | 3 | solo[3]；cfg[0][1][6] | 是 | solo[3] + cfg[0][1][6]；AI Rush；3 条 transition；2 条边从 FirstGenerator 不可达 |
| 119930 | AI alamo | 190363097 | 119983 | Deploy,Capture×2,Attack,Capture,Supply×2 | 8 | solo[4]；cfg[0][2][0] | 是 | solo[4] + cfg[0][2][0]；AI alamo；8 条 transition |
| 119931 | AI Attack | 788632811471 | 119992 | Deploy,Capture×3,Supply×2 | 8 | solo[5] | 是 | solo[5]；AI Attack；8 条 transition |
| 119932 | AI Defense Progressive | 1817195111376 | 120001 | Capture×3,Deploy,Defense,Supply×2 | 13 | solo[6] | 是 | solo[6] 模板；13 条 transition；用到共享生成器 120333 / 120335；首条 120002=Phase(2)→120373 |
| 119933 | AI Defense Ultime | 33663017936 | 120015 | Deploy,Capture×2,Defense,Supply | 5 | solo[7] | 是 | solo[7]；AI Defense Ultime；5 条 transition |
| 119934 | AI Rush | 7468882 | 120021 | Deploy,Capture,Attack×2,AirStrike,Supply | 3 | solo[8] | 是 | solo[8]；AI Rush；3 条 transition |
| 119935 | AI alamo | 190363097 | 120025 | Deploy,Capture×2,Attack,Capture,Supply×2 | 8 | solo[9] | 是 | solo[9]；AI alamo；8 条 transition |
| 119936 | AI Attack | 788632811471 | 120034 | Deploy,Capture×3,Attack,Supply×2 | 8 | solo[10] | 是 | solo[10]；AI Attack；8 条 transition |
| 119937 | AI Defense Progressive | 1817195111376 | 120043 | Capture×3,Deploy,Defense,Supply×2 | 13 | solo[11] | 是 | solo[11]；AI Defense Progressive；13 条 transition；4 条边不可达 |
| 119938 | AI Defense Ultime | 33663017936 | 120057 | Deploy,Capture×2,Defense,Supply | 5 | solo[12] | 是 | solo[12]；AI Defense Ultime；5 条 transition |
| 119939 | AI Rush | 7468882 | 120063 | Deploy,Capture,Attack×2,AirStrike,Supply | 3 | solo[13] | 是 | solo[13]；AI Rush；3 条 transition |
| 119940 | AI alamo | 190363097 | 120067 | Deploy,Capture×2,Attack,Capture,Supply×2 | 8 | solo[14] | 是 | solo[14]；AI alamo；8 条 transition |
| 119941 | AI Attack | 788632811471 | 120076 | Capture,Attack×4,Deploy,Supply | 2 | solo[15] | 是 | solo[15]；2 条 transition；FirstGenerator 120076（7 项） |
| 119942 | AI Defense Progressive | 1817195111376 | 120079 | Capture×3,Deploy,Defense,Supply×2 | 13 | solo[16] | 是 | solo[16]；AI Defense Progressive；13 条 transition |
| 119943 | AI Attack | 788632811471 | 120093 | Capture,Attack×4,Deploy,Supply | 2 | solo[17] | 是 | solo[17]；2 条 transition |
| 119944 | AI Attack | 788632811471 | 120096 | Capture,Attack×2,Deploy,Supply | 2 | solo[18] | 是 | solo[18]；2 条 transition |
| 119945 | AI Attack | 788632811471 | 120099 | Capture,Supply×2,Reco | 3 | solo[19] | 是 | solo[19]；3 条 transition；FirstGenerator 120099 的清单含 Reco |
| 119946 | AI Attack | 788632811471 | 120103 | Capture,Deploy,Defense,Attack,Supply×2,Reco | 4 | solo[20] | 是 | solo[20]；4 条 transition；与 119947 共用 120105/120106/120107 三条 transition |
| 119947 | AI Attack | 788632811471 | 120108 | Capture,Deploy,Attack,Supply,Reco | 4 | solo[21] | 是 | solo[21]；4 条 transition；与 119946 共用 120105/120106/120107 |
| 119949 | AI Attack | 788632811471 | 120255 | Deploy,Capture×3,Supply×2 | 8 | cfg[0][1][0..2] | 是 | cfg[0][1] 的 0..2 三个槽都是它（重复 3 次；权重/占位未知）；FirstGenerator 120255 是 Deploy 开局的 6 项清单 |
| 119950 | AI Defense Progressive | 1817195111376 | 120264 | Capture,Deploy,AirStrike,Capture,Attack,Capture,Supply | 10 | cfg[0][3][0] | 是 | 首条 transition #120265 不是 Phase(2)（And(Wait,CMP)），#120267 才是 Phase(2) |
| 119951 | ∅ 未解析 | 58918822541199 | 120275 | Capture×5,Deploy,Supply,Attack,AirStrike,Attack | 14 | cfg[0][4][0] | 是 | 最长 TransitionList=14；StrategyName hash 58918822541199 未解析（与 121068 共用）；cfg[0][4][0]；3 条自环 |
| 119952 | AI Defense Progressive | 1817195111376 | 120290 | Capture×3,Deploy,Attack,Supply×2,Reco | 10 | cfg[1][1][0]；cfg[1][2][0]；cfg[1][3][0] | 是 | FirstGenerator #120290 与 119953 共用；10 条 transition；cfg[1][1..3] 三个槽 |
| 119953 | AI Defense Progressive | 1817195111376 | 120290 | Capture×3,Deploy,Attack,Supply×2,Reco | 5 | cfg[1][4][0] | 是 | 与 119952 共用 FirstGenerator #120290 与 transition 120291；5 条 transition；cfg[1][4][0] |
| 119954 | AI Defense Progressive | 1817195111376 | 120305 | Capture×2,Attack,Supply×2,Reco | 6 | cfg[2][1][0]；cfg[2][2][0]；cfg[2][3][0] | 是 | FirstGenerator #120305 与 119955 共用；6 条 transition；cfg[2][1..3] 三个槽 |
| 119955 | AI Defense Progressive | 1817195111376 | 120305 | Capture×2,Attack,Supply×2,Reco | 5 | cfg[2][4][0] | 是 | 与 119954 共用 FirstGenerator #120305 与 5 条 transition（120306–120310）；cfg[2][4][0] |
| 120254 | ∅ 未解析 | 776944135737 | 120500 | Test×14 | 0 | TIASkirmishDescriptor#119948.GeneralStrategy | 否 | 唯一 non-top 策略；TransitionList 属性不存在（不是空表）；FirstGenerator #120500（non-top、14×Test）；TIASkirmishDescriptor #119948.GeneralStrategy 的 anti-regression 测试策略；hash 776944135737 未解析 |
| 121036 | AI Defense | 978451269455 | 121019 | Deploy,Capture×3,Defense,Supply×3 | 8 | —（0 入边） | 是 | 0 入边；名为 AI Defense（与 121101 同名，不同图）；8 条 transition |
| 121053 | Neutral AI | 1665901642454 | 121039 | Deploy,Capture×3,Defense,Supply | 5 | —（0 入边） | 是 | 0 入边；Neutral AI；5 条 transition |
| 121068 | ∅ 未解析 | 58918822541199 | 121054 | Capture×3,Deploy,Supply×2 | 3 | —（0 入边） | 是 | 0 入边；与 119951 共用未解析 hash 58918822541199；3 条 transition |
| 121070 | ∅ 未解析 | 7948190870992734 | 121071 | Capture,Attack×4,Reco,Deploy,Supply | 2 | —（0 入边） | 是 | 0 入边；FirstGenerator #121071 不是 TransitionList 任何边的 Origine；TransitionList 与 119926 完全相同 [119957,119958]；hash 7948190870992734 未解析 |
| 121101 | AI Defense | 978451269455 | 121102 | Capture | 1 | —（0 入边） | 是 | 0 入边；名为 AI Defense；仅 1 条 transition（FG 121102 的清单只有 Capture） |
| 121121 | Turtle AI | 32739812751 | 121108 | Deploy,Capture×4,Defense,Supply,Defense,Supply | 4 | —（0 入边） | 是 | 0 入边；Turtle AI；4 条 transition；FirstGenerator 121108 的清单 9 项（含 Defense×2） |
| 121130 | AI Tuto 1 | 511567426 | 121126 | Capture,Defense | 1 | —（0 入边） | 是 | 0 入边；AI Tuto 1；1 条 transition（Phase(2)）；FirstGenerator 121126 的清单只有 Capture,Defense |
| 121143 | AI Tuto 2 | 511567427 | 121139 | Deploy,Capture×3 | 1 | —（0 入边） | 是 | 0 入边；AI Tuto 2；1 条 transition |
| 121155 | AI Tuto 3 | 511567428 | 121151 | Deploy,Capture×2 | 1 | —（0 入边） | 是 | 0 入边；AI Tuto 3；1 条 transition |
| 121169 | ∅ 未解析 | 511567429 | 121165 | Deploy,Capture×2 | 1 | —（0 入边） | 是 | 0 入边；1 条 transition；hash 511567429 未解析（紧接 AI Tuto 3 的 511567428，疑为 Tuto 4 名） |
| 121185 | ∅ 未解析 | 511567430 | 121181 | Capture×4,Attack | 1 | —（0 入边） | 是 | 0 入边；1 条 transition；hash 511567430 未解析（疑为 Tuto 5 名） |

> 列说明：`FG 宏清单` 压缩连续重复（`Attack×4`）；`TL` = TransitionList 条数；`入边槽 / 入口` = 全库 41 个入边槽的分布（solo / cfg = IAStrategyConfiguration[mapType][victoryKey][slot]）；`top` = 是否顶层对象（40 是 / 1 否）。备注来自 JSON `instances[].notes`。全部对象 3 个属性之外无第 4 个；完整逐值见 JSON。

## 附录 B：选择入口与共享对象

### B.1 22 个 solo 槽（按顺序）

| 槽 | 策略 id | StrategyName（us） | FirstGenerator | TL 条数 |
|---:|---:|---|---|---:|
| 0 | 119926 | AI Attack | 119956 | 2 |
| 1 | 119927 | AI Defense Progressive | 119959 | 13 |
| 2 | 119928 | AI Defense Ultime | 119973 | 5 |
| 3 | 119929 | AI Rush | 119979 | 3 |
| 4 | 119930 | AI alamo | 119983 | 8 |
| 5 | 119931 | AI Attack | 119992 | 8 |
| 6 | 119932 | AI Defense Progressive | 120001 | 13 |
| 7 | 119933 | AI Defense Ultime | 120015 | 5 |
| 8 | 119934 | AI Rush | 120021 | 3 |
| 9 | 119935 | AI alamo | 120025 | 8 |
| 10 | 119936 | AI Attack | 120034 | 8 |
| 11 | 119937 | AI Defense Progressive | 120043 | 13 |
| 12 | 119938 | AI Defense Ultime | 120057 | 5 |
| 13 | 119939 | AI Rush | 120063 | 3 |
| 14 | 119940 | AI alamo | 120067 | 8 |
| 15 | 119941 | AI Attack | 120076 | 2 |
| 16 | 119942 | AI Defense Progressive | 120079 | 13 |
| 17 | 119943 | AI Attack | 120093 | 2 |
| 18 | 119944 | AI Attack | 120096 | 2 |
| 19 | 119945 | AI Attack | 120099 | 3 |
| 20 | 119946 | AI Attack | 120103 | 4 |
| 21 | 119947 | AI Attack | 120108 | 4 |

### B.2 IAStrategyConfiguration 映射（18 槽 / 10 个不同）

| mapType（外层 key） | victory key（内层 key） | 策略列表（id×次数） | 不同 |
|---:|---:|---|---:|
| 0 | 1 | 119949×3, 119927×3, 119929 | 3 |
| 0 | 2 | 119930 | 1 |
| 0 | 3 | 119950 | 1 |
| 0 | 4 | 119951 | 1 |
| 1 | 1 | 119952 | 1 |
| 1 | 2 | 119952 | 1 |
| 1 | 3 | 119952 | 1 |
| 1 | 4 | 119953 | 1 |
| 2 | 1 | 119954 | 1 |
| 2 | 2 | 119954 | 1 |
| 2 | 3 | 119954 | 1 |
| 2 | 4 | 119955 | 1 |

### B.3 11 条被两个策略共用的 transition

| transition id | 策略 1 | 策略 2 |
|---:|---:|---:|
| 119957 | 119926 | 121070 |
| 119958 | 119926 | 121070 |
| 120105 | 119946 | 119947 |
| 120106 | 119946 | 119947 |
| 120107 | 119946 | 119947 |
| 120291 | 119952 | 119953 |
| 120306 | 119954 | 119955 |
| 120307 | 119954 | 119955 |
| 120308 | 119954 | 119955 |
| 120309 | 119954 | 119955 |
| 120310 | 119954 | 119955 |

### B.4 共享 FirstGenerator / 相同 TransitionList

| 项 | 内容 |
|---|---|
| FirstGenerator 120290 | 119952、119953 |
| FirstGenerator 120305 | 119954、119955 |
| TransitionList 相同 | 119926 与 121070 = [119957,119958]（FirstGenerator 分别是 119956 / 121071） |
