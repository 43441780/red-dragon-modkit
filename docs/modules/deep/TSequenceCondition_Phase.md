# TSequenceCondition_Phase · 序列条件·阶段（深度档案）

> 状态：`needs_test`（结构 / 计数 / 引用已全量复核；运行时语义未测） · 置信度：**推测**（结构=确定；PhaseType 的含义=未知） · 作者：`deep-seqphase` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性）只读重算；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读字符串；`archive/shelved/reverse_engineering/re_rtti.txt`；仓库文档；社区 / 网络检索。
> **没有启动游戏；tests 全部是待执行的实验规格（not_run）。**

---

## 0. 一句话

`TSequenceCondition_Phase` 是战略 AI 通用策略（`TIAGeneralStrategy`）状态转移条件树里的**阶段门叶**：全类只有一个 `Int32 PhaseType`（**38/38 都写 2**，没有第二个值），没有出引用。全库 **40 条 `TIAGeneralStrategyTransition.Condition` 直接指向它**（37 个对象，3 个各被 2 条边共用），**40/40 次叶出现都是 depth 0 的根条件**，从不嵌套在 And / Or / Not 里。40 个有 `TransitionList` 的策略 **40/40 都含 Phase 叶**，其中 **38 个策略的 `TransitionList[0]` 就是 `FirstGenerator --Phase(2)--> 下一生成器`**；其余为 #119950（槽 2/3）、#121070（槽 0 但 Origine≠FirstGenerator）、#121121（槽 0/1 连续两条）、#120254（没有 transition）。结构上是「开局 / 阶段门」；**PhaseType=2 的枚举含义与求值规则未证**。

---

## 1. 它做什么：策略状态机的阶段条件叶

对象图里的标准位置（`#119926` AI Attack 的首条转移）：

```text
TIAGeneralStrategy #119926 「AI Attack」(StrategyName hash 788632811471, FirstGenerator #119956)
  └─ TransitionList[0] → TIAGeneralStrategyTransition #119957
        ├─ Origine      → TSequenceGeneratorDescriptor_Wargame #119956（= FirstGenerator）
        ├─ Condition    → TSequenceCondition_Phase #120316 { PhaseType = 2 }
        └─ Destination  → TSequenceGeneratorDescriptor_Wargame #120317
     （槽位 1 #119958：Origine #120317 → Condition Wait #120318 (Time=240) → #120319）
```

- **推断的角色**：RTTI 类名 `TSequenceCondition_Phase@IAStrat@IA@Eugen`（`re_rtti.txt` L12057），与 Compare / Wait / And / Or / Not / CmdInDeck 同属 `TSequenceConditionDescriptor` 家族。`TIAGeneralStrategyTransition.Condition` 与 And/Or/Not 的 child 都引用这个基类（L12118–12121）。本类只有一个 `PhaseType`，没有子对象、没有脚本、没有出引用——是一个不写状态的**叶条件**：条件成立时允许该 transition 成立（切换 GeneratorList）。
- **字段告诉我们的意图**：`PhaseType` 是「阶段类型」；它是 `Int32`，38/38 = 2。最自然的读法是「当前阶段类型 == PhaseType」时条件为真（`==` 还是 `≥` / 位掩码未知）。没有官方文档、源码或实测。
- **数据里的份量**：38 个对象，是 7 个条件类中**对象数第二多**（195 个中的 19.5%；Compare 103、Phase 38、And 34、Wait 16、Not 2、Or 1、CmdInDeck 1）；260 条 transition 的 346 次叶出现中 Phase 占 40 次（11.6%）。40 条 transition 的条件根是 Phase（40/260 = 15.4%）。
- **它总是根**：40 次 Phase 叶出现，depth 0 共 40 次、嵌套 0 次（递归展开所有 260 条 transition 的条件树；And/Or/Not 里没有任何 Phase）。这是一个很强但**尚未被解释**的规律（作者风格？引擎限制？见 §11）。
- **运行时线索**：RTTI 有 `TSequenceConditionInstance`、`_And`、`_Not`、`_Or`、`_Wait`，**没有 `TSequenceConditionInstance_Phase`**（也没有 Compare、CmdInDeck 的实例类）；是否由通用路径直接求值未知（§11）。
- **不挂任何单位**：§1.2。

### 1.1 条件类家族（同批 7 个具体类）

| 类 | 对象数 | 声明属性 | 在树里的位置 |
|---|---:|---|---|
| `TSequenceCondition_Compare` | 103 | Value1, Value2, Operator, Multiplicator, AddToValue1, AddToValue2 | 叶 |
| **`TSequenceCondition_Phase`** | **38** | **PhaseType** | **叶；38/38 的 PhaseType=2；40/40 出现是根，0 次嵌套** |
| `TSequenceCondition_Wait` | 16 | Time（1–360） | 叶 |
| `TSequenceCondition_And` | 34 | Condition1, Condition2 | 内部节点 |
| `TSequenceCondition_Or` | 1 | Condition1, Condition2 | 内部节点（全库唯一 #120516） |
| `TSequenceCondition_Not` | 2 | Condition | 内部节点 |
| `TSequenceCondition_CmdInDeck` | 1 | 无属性（#120665） | 叶 |
| `TSequenceConditionDescriptor` | — | RTTI 里的基类名（L12054） | NDF 375 类里没有它 |

- **本类的直接父节点只有一种属性槽**：`TIAGeneralStrategyTransition.Condition`。Compare 有五种（Transition.Condition + And.Condition1/2 + Or + Not）；Phase 只有第一种——这和「只作根」完全一致。
- **容易混淆的邻居（无关）**：`TModuleSelectorFilter.Condition` 用的是 `TModuleSelectorCondition_ParamEquals_Integer`（2,246）/ `TModuleSelectorCondition_OR`（2）——**不是**本类（`rd_mod DATA_MODEL.md:236` 把 `_Phase/_Wait` 说成模块选择条件，是混名，需纠正）；`TIAStratModuleDescriptor` 是单位级 AI 偏好（78 个，与 2,204 个单位 selector 相连），与本类 0 引用边；`TSequenceGeneratorDescriptor_Wargame` 是状态，`TMacroActionDescriptor_*` 是状态里的动作。
- **容易混淆的 `GamePhaseType`**：`TWargameStrategicGamePhaseDescriptor` 的 `GamePhaseType` 是 3/4/5——但全库 `GamePhaseType` 是 1–5：1=`TDeploiementGamePhaseDescriptor`、2=`TWargameGamePhaseDescriptor`、3/4/5=战略阶段。所以不能只拿 3/4/5 就断言 PhaseType 与它「不是同一个枚举」；是否共用 `TGamePhase` 枚举未证（§7）。

### 1.2 它不在单位 / T-34 链里

- 从 `Unit_T34_85M` #19914 沿 ObjectReference 做**唯一对象 BFS**：**295 个对象 / 420 条引用**，0 个 `TSequenceCondition_*`、0 个 `TIAGeneralStrategy*`；只含 1 个 `TIAStratModuleDescriptor` #34723。
- `data/editor/project.json`（88,661 B）：字符串 `TSequenceCondition` / `GeneralStrategy` / `TSequenceGenerator` / `120316` 各 0 次 —— 单位编辑器工程没有导入任何策略对象，`/unit` 页面看不到它。
- 全库所有指向本类的边，owner 只有 `TIAGeneralStrategyTransition` 一种类（§4）；不存在从 `TUnite*` / 模块 / `TModuleSelector` 指向它的边。
- 上游入口是 `TIAGeneralStrategy.TransitionList`（§4.4）；编辑它必须从策略对象 / 表编辑器 / 直接操作 NDF 层进入。

---

## 2. 全库数据画像（只读重算，2026-12-21）

### 2.1 声明属性：1 个（全必填）

class index **337**；38 个对象，id 范围 **120316–121183**（不连续）；37/38 是 top 对象，**唯一非 top 的是 #121075**；38 个都没有 `ClassNameForDebug`。属性 id：`PhaseType`=**1857**。`schema_reference.json:28011–28028` 的条目就是这 1 个属性。

| 属性 | prop_id | schema 类型 | 填充（used/38） | 观测到的实际形态 |
|---|---:|---|---:|---|
| `PhaseType` | 1857 | `Int32` | **38**（100%） | 38/38 是 NDF Int32，**全部 = 2**；无缺省、无 List、无引用 |

- **38 个对象每个恰好只有 1 个属性**（`PhaseType`），0 个缺省、0 个额外属性、0 个字符串。与 schema 的 fill=1.0 / samples=["2"] 完全一致。
- **全类 38 个对象 id**（升序）：120316, 120324, 120337, 120347, 120356, 120364, 120372, 120382, 120390, 120396, 120404, 120412, 120422, 120430, 120436, 120447, 120456, 120469, 120476, 120482, 120491, 120499, 120501, 120514, 120524, 120542, 120556, 121023, 121043, 121057, 121075, 121105, 121114, 121128, 121141, 121153, 121167, 121183。
- **top 标记**：37 个在 TOPO；#121075 不在。`top` 是 NDF TOPO 表里的顶层对象标记；非 top 意味着什么（是否只是序列化/导出差别）未验证。注意 #121057 是 top 却 0 入边，所以 top≠在用。

### 2.2 PhaseType 取值频次（对象级，38 个对象）

| 值 | 2 |
|---|---:|
| 对象数 | **38** |

- 只有 1 个值、1 种取值。**没有第二个值可比较**：无法从数据判断 1/3/4/5 是否合法，也看不出是 `==` 还是别的比较。
- 候选参照：全库 `GamePhaseType` 跨类为 1–5（§7）。但那是另一个属性；PhaseType 的 RTTI/字段块里没有枚举成员名（EXE 全文件只有 3 处 `PhaseType` 字符串：2 处属于 GamePhase descriptor，1 处是本类）。

### 2.3 角色：全是根，从不嵌套

递归展开 260 条 transition 的 `Condition` 树（And/Or/Not 全展开）：

| 指标 | 数值 |
|---|---:|
| Phase 叶出现（全部树） | **40** |
| depth 0（根） | **40**（100%） |
| 嵌套（And/Or/Not 里） | **0** |
| 出现的不同 Phase 对象 | 37 |
| 在用 transition 里的叶出现 | 39 |
| 孤儿 transition 里的叶出现 | 1 |
| 有叶出现的对象中：1 次 / 2 次 | 34 个 / 3 个 |
| 无任何叶出现的对象 | 1 个（#121057） |
| 只出现在孤儿树的对象 | 1 个（#121075） |

### 2.4 与策略 / 槽位的关系（计数）

| 指标 | 数值 |
|---|---:|
| TIAGeneralStrategy 总数 | 41 |
| 有 TransitionList 的策略 | 40（#120254 为 0 条） |
| TransitionList 槽位总数 | 221 |
| 去重在用 transition | 210 |
| 无任何策略引用的 transition | 50 |
| 带 Phase 叶的策略 | 40 / 41（只有 #120254 不含） |
| slot 0 是 Phase 的策略 | 39 |
| slot0 Phase 且 Origine==FirstGenerator | **38** |
| Phase 的 (strategy, slot) 出现总数 | 42 |
| 其中从该策略 FirstGenerator 可达 | 41 |
| 不可达的 (strategy, slot) 出现 | 1（#121070 / slot 0 / #121070.FirstGenerator #121071） |

- 槽位分布：slot 0 = 39、slot 1 = 1（#121121）、slot 2 = 1、slot 3 = 1（#119950 的槽 2/3 共用 #120514）。
- 首条规律：38 个标准型 = 所有策略中除 #119950（无 Phase 首条）、#121070（slot0 Phase 但 Origine≠FirstGenerator）、#120254（无 transition）以外的 38 个（含 #121121）。
- 另 2 个特殊策略：#119950（slot0 是 And #120512；slot2/3 各一条 Phase #120514）与 #121121（slot0、slot1 都用 #121114）。

---

## 3. 声明属性逐项（`key_fields` 摘要）

### 3.1 `PhaseType` — 阶段类型（Int32，prop_id 1857，fill 38/38）

- **含义**：schema 直译「阶段类型（直译）」。类名 + 字段名表示它检查 AI 当前阶段是否等于这个类型；但**枚举名 / 成员名 / 比较方式都没有证据**。
- **典型值**：38/38 = **2**（唯一值）。没有缺省对象，也没出现过第二个值。
- **改法**：写裸 Int32（`PhaseType = 2`）。不要写 `"Phase2"`、`[2]` 或对象引用。要试其它值先克隆（§8、tests T1/T2/T4）。
- **不要**把它和 `GamePhaseType` 自动等同（见 §7 / §9）。

---

## 4. 引用关系（全量）

### 4.1 出引用：0

唯一属性 `PhaseType` 是 Int32；38 个对象全部只有这一项；逐对象验证没有 ObjectReference / List / Map / 字符串 / 表达式。没有 ClassNameForDebug。

### 4.2 直接入边：40 条 / 37 个对象 / 40 个 transition

| 来源 (class.prop) | 边数 | 来源对象 | 目标 Phase 对象 |
|---|---:|---|---|
| `TIAGeneralStrategyTransition.Condition` | **40** | 40 个不同 transition | **37** |
| 其它 class.prop（含 And/Or/Not、ModuleSelectorFilter、单位、模块） | 0 | — | — |

- 对象级直接入度分布：**0×1、1×34、2×3**。入度 2 的对象：`#120324`（←#119960, #121065）、`#120514`（←#120267, #120268）、`#121114`（←#121117, #121118）。
- 40 条边来自 40 个不同 transition（每条 transition 只有一个 Condition）。总对象 37 个，所以 3 个对象贡献了 2 条边。
- 40 条边 100% 直接；没有任何「A→B→Phase」的中间类。

### 4.3 在用 vs 孤儿

- 定义（沿用 batch14）：在用 = transition 被至少一个 `TIAGeneralStrategy.TransitionList` 收录。
- 40 条 Phase 根 transition：**39 条在用、1 条孤儿**（#121074，0 个策略收录，其 Condition → #121075）。
- 叶出现：39 在用 + 1 孤儿 = 40。
- 对象层面：**36 个 Phase 在在用树里**（33 个出现 1 次 + 3 个出现 2 次 = 39 次）；#121075 只出现在孤儿树；#121057 0 入边。
- 可达性（从每个策略 FirstGenerator 沿 Origine→Destination BFS）：39 条在用 Phase transition 里 38 条在全部拥有策略中可达；#119957 在 #121070 中不可达（其 Origine #119956 ≠ FirstGenerator #121071），但在 #119926 中可达。42 个 (strategy, slot) 出现中 41 个可达。

### 4.4 上游入口：41 个策略 → 221 槽 → 210 条在用 transition

- `TIAGeneralStrategy` 41 个；`TransitionList` 是 `List<ObjectReference>`。221 个槽 → 210 条不同在用 transition（199 条×1 + 11 条×2）；50 条 transition 无入边。
- 40 个有 TransitionList 的策略 40/40 都含 Phase。**38 个策略的 slot0 是 `FirstGenerator → Phase(2) → 下一生成器`**。
- 例：#119926 `FirstGenerator #119956` → slot0 #119957 `Condition #120316` → `#120317`；槽1 #119958 Wait #120318(240) → #120319。

### 4.5 共享排行（对象级）

| Phase 对象 | 直接入度（transition 数） | 在用叶出现 | 影响策略数 | 归属 (strategy/slot) | 备注 |
|---:|---:|---:|---:|---|---|
| #120324 | 2 | 2 | **2** | 119927 AI Defense Progressive/0；121068 未命名/0 | 唯一跨两个策略的叶 |
| #120514 | 2 | 2 | 1 | 119950 AI Defense Progressive/2,3 | 同策略两条边共用 |
| #121114 | 2 | 2 | 1 | 121121 Turtle AI/0,1 | 同策略两条连续边共用 |
| #120316 | 1 | 1 | **2** | 119926 AI Attack/0；121070 未命名/0 | 经共享 transition #119957（在 121070 不可达） |
| #120542 | 1 | 1 | **2** | 119952、119953 AI Defense Progressive/0 | 经共享 transition #120291 |
| #120556 | 1 | 1 | **2** | 119954、119955 AI Defense Progressive/0 | 经共享 transition #120306 |
| 其余 30 个（单边、单策略） | 1 | 1 | 1 | 各 1 个策略 | 120337 等 30 个单例叶 |
| #121057 | 0 | 0 | 0 | — | top=True，无入边 |
| #121075 | 1 | 0 | 0 | — | 仅孤儿 #121074 引用，top=False |

- **共享 transition**：`#119957`（Condition #120316，策略 119926 + 121070，slot 0；两个策略的列表都是 [#119957, #119958]）、`#120291`（#120542，119952 + 119953 slot 0）、`#120306`（#120556，119954 + 119955 slot 0）。
- **影响 2 个策略的 Phase 对象共 4 个**：120316、120324、120542、120556。影响 1 个策略的 32 个；不影响任何策略的 2 个（121057、121075）。
- 重复/共用是原版核心特征，不是错误。

### 4.6 T-34 / 单位链：0 命中

同 §1.2：唯一对象 BFS 295 个对象，0 个 `TSequenceCondition*` / `TIAGeneralStrategy*`；`project.json` 0 次。单位级 AI 是 `TIAStratModuleDescriptor`，不是本类。

---

## 5. 典型样本（全值）

### 5.1 标准首条门：AI Attack #119926（= #121070 共用同一 transition）

```text
TIAGeneralStrategy #119926「AI Attack」(name_hash 788632811471, FirstGenerator #119956)
  TransitionList[0] #119957  Origine #119956 → Destination #120317
      Condition #120316 = TSequenceCondition_Phase { PhaseType = 2 }
  TransitionList[1] #119958  Origine #120317 → Destination #120319
      Condition #120318 = TSequenceCondition_Wait { Time = 240 }
```
- #119926 的 GeneratorList（第一个状态）7 项；#120317 4 项（首项 120569,120570,120346…）。这是一个「先在开局阶段门切到第二套 GeneratorList，再等 240 个单位时间切第三套」的链。
- #119957 也被未命名策略 #121070 的 TransitionList[0] 收录（同一个对象）；在 #121070 中它从 FirstGenerator #121071 不可达（§5.6）。

### 5.2 标准首条门：AI Defense Progressive #119932

```text
TIAGeneralStrategy #119932 → FirstGenerator #120001
  TransitionList[0] #120002 { Condition #120372 PhaseType=2 }  #120001 → #120373
  TransitionList[1] #120003 { Condition Compare #120374 {Value1=[5],Value2=[6],Operator=2,Multiplicator=0.8} }  #120373 → #120375
  TransitionList[2] #120004 { Condition Compare #120376 {Value1=[5],Value2=[6],Operator=3,Multiplicator=1.2} }  #120373 → #120377
```
- Phase 只做入场；之后马上是 Compare 的双量比较（#120003/#120004）。这是 13 条槽位的大策略，Phase 叶 #120372 仅出现 1 次。

### 5.3 叶级跨策略共享：#120324（#119927 & #121068）

```text
策略 #119927「AI Defense Progressive」slot0 #119960 : Origine #119959(FirstGenerator) → Condition #120324(Phase=2) → Dest #120325
策略 #121068（未命名）              slot0 #121065 : Origine #121054(FirstGenerator) → Condition #120324(Phase=2) → Dest #121055
```
- 同一 #120324 是两条不同 transition 的 Condition，属两个策略。只改 #119927 必须克隆 #120324 + #119960 并只改自己 strategy 的列表；只改名 #120324 会同时换掉 #121068 的入场门。
- #121068 的后续：#121066 Wait #121058(180) → #121056；#121067 And #121060（自环 #121056→#121056）。

### 5.4 非标准 #119950：槽 0 是 And，Phase 在槽 2/3 且共用 #120514

```text
TIAGeneralStrategy #119950「AI Defense Progressive」 FirstGenerator #120264
  slot 0  #120265  Condition And #120512               #120264 → #120513
  slot 1  #120266  Condition And #120512               #120513 → #120513
  slot 2  #120267  Condition #120514 PhaseType=2       #120264 → #120515
  slot 3  #120268  Condition #120514 PhaseType=2       #120513 → #120515
  slot 4–9: Or #120516/#120517、And、Not #120520…（全部 10 槽见附录 B）
```
- #120514 被同策略的两条 Phase 边共用；一条从 FirstGenerator 直发，另一条从 #120513 出发，都指向 #120515。Phase 不是首条。之后的 Or/Not 树是该策略唯一的 Or/Not（batch15）。
- 不要按『首条必须 Phase(2)』把它改平；也不要把 #120514 拆成两个对象（原因未证）。

### 5.5 连续两道 Phase：#121121 Turtle AI 共用 #121114

```text
TIAGeneralStrategy #121121「Turtle AI」 FirstGenerator #121108
  slot 0  #121117  Condition #121114 PhaseType=2   #121108 → #121110
  slot 1  #121118  Condition #121114 PhaseType=2   #121110 → #121111
  slot 2  #121119  Condition Compare #121115 {Value1=[1],Value2=[3],Operator=3,Multiplicator=2.2}  #121111 → #120348
  slot 3  #121120  Condition Compare #121116 {Value1=[1],Value2=[3],Operator=2,Multiplicator=1.5}  #120348 → #121111
```
- 同一叶 #121114 在两条连续边复用。若 Phase(2) 为真，可能一次跨两级（#121108→#121110→#121111），未测。

### 5.6 异常 #121070：首条 Phase 的 Origine 不是 FirstGenerator；孤儿 #121074 与它配型

```text
策略 #121070（未命名，name_hash 7948190870992734） FirstGenerator #121071
  TransitionList = [#119957, #119958]  —— 与 #119926 完全同一组 transition
    #119957: Origine #119956  → Condition #120316(Phase=2) → Dest #120317   （#119956 != FirstGenerator #121071；不可达）
    #119958: Origine #120317  → Wait #120318(240)         → Dest #120319
  全库孤儿 #121074（top=True，0 策略收录）:
    Origine #121071 → Condition #121075(Phase=2) → Destination #121072
    #121071 正是 #121070.FirstGenerator；#121075 是唯一 top=False 的 Phase
```
- 看起来 #121070 是「复制了 119926 的 transition 列表、换了 FirstGenerator，却漏挂/错挂新边」的副本；#121074+#121075 像是给它准备的首条。未验证，不建议直接『修』。
- 另外：从 #121071 沿 #119957/#119958 不可达（#119957.Origine #119956、#119958.Origine #120317 都不是 #121071）；#121070 在 TIASkirmish 的引用里也不存在（batch14）。

### 5.7 两个未用对象

- **#121057**：PhaseType=2，top=True，全库 0 条入边（没有 transition 指向它）。它不参与任何条件树。
- **#121075**：PhaseType=2，top=False，只被孤儿 #121074.Condition 引用；#121074 不在任何 TransitionList 中。
- 不要把它们当模板，也不要把「用上它们」当作修正。

---

## 6. 共享与影响半径（改之前必读）

1. **叶级重复（3 个对象）**：`#120324`（→2 策略：119927 + 121068）、`#120514`（119950 的槽 2/3 两条 transition）、`#121114`（121121 的槽 0/1 两条 transition）。原地改 PhaseType 会同时改这些边。
2. **transition 级重复（3 条）**：`#119957`（119926 + 121070）、`#120291`（119952 + 119953）、`#120306`（119954 + 119955）。它们各带一个 Phase 叶（120316 / 120542 / 120556）；如果只克隆 transition 却仍指向原叶，或只克隆叶但改原 transition，都不隔离。
3. **影响 2 个策略的 Phase 对象 = 4 个**：120316、120324、120542、120556。影响 1 个的 32 个；不影响策略的 2 个（121057、121075）。
4. **不是 38 个都同样重要**：想改「开局门」时，推荐用单策略单边的标准叶，如 `#120372`（119932 slot0）或 `#120337`（119928 slot0）；先按 §8 的克隆顺序做。
5. **克隆隔离配方**（以 119927 的 #120324 为例）：原叶 #120324 → 复制成 P'；原 transition #119960 → 复制成 T'，Condition 指 P'；原 strategy #119927 → 复制成 S'，TransitionList[0] 指 T'。不要动 #121068 的 #121065。只改 P' 的 PhaseType。

---

## 7. 语义：数据支持的倾向性读法（全是推测，不是官方）

| # | 观察 | 倾向读法 | 置信 |
|---:|---|---|---|
| 1 | 38/38 PhaseType=2；40/40 出现是根条件；38 个标准型策略把 Phase(2) 放在 slot0、Origine=FirstGenerator | Phase(2) 是「进入战斗/主游戏阶段后放行第一条转移」的**入场门** | 弱推测（位置吻合，无对照值） |
| 2 | 全库 GamePhaseType=1（TDeploiement）/2（TWargameGamePhase）/3,4,5（TWargameStrategic）；EXE 有 TGamePhase 的 traits；本类只出现 2 | PhaseType 可能共用 TGamePhase，2=TWargame 战斗阶段 | 弱推测（字段只标 Int32；两个 TGamePhaseManager 对象 0 入边；无枚举成员字符串） |
| 3 | RTTI 无 TSequenceConditionInstance_Phase，只有 And/Not/Or/Wait 的实例类 | Phase 用基类/通用路径求值（或 RTTI 抽取不全） | 不确定 |
| 4 | #119950 与 #121121 各在同一策略不同槽复用同一 Phase(2) | 多入口/分步门是刻意，不是语义差异 | 推测 |
| 5 | 全库 Phase 从不嵌套 | 作者只把 Phase 当根门；引擎是否禁止嵌套未知 | 不确定 |

**反读法 / 要警惕的结论**：
- 不能从「全 2」推出「2 是强攻击/弱防御」等战术含义；数据没有能区分它们的对照。
- 不能从「1–5 在 GamePhaseType 上都出现过」就断定 PhaseType 合法值也是 1–5 或意义相同。
- 不能从「Phase 都在首条」就推出「首条是 Phase 的策略一定按顺序执行」；也可能是扫描所有 transition。

---

## 8. 怎么用 / 怎么改

### 8.1 找它

1. 表编辑器打开 `TIAGeneralStrategy`（41 个，如 #119926 AI Attack / #119932 AI Defense Progressive / #121036 AI Defense）。
2. 看 `FirstGenerator` / `TransitionList`；`TransitionList[i]` 是 `TIAGeneralStrategyTransition`。
3. 取该 transition 的 `Condition`：如果类名是 `TSequenceCondition_Phase`，唯一字段 `PhaseType` 就是它。
4. 反向找：`#120316` → 119926/121070；`#120324` → 119927/121068；`#120514` → 119950；`#121114` → 121121；`#120372` → 119932；`#120337` → 119928。

### 8.2 最小克隆顺序

```text
要在某个策略里改/加 Phase 条件：
  Phase 叶 → transition → strategy（TransitionList 指向新 transition）
  如果原 transition 被 2 个策略用：每个策略各一份 transition 副本（叶也跟着各自一份）
  如果原叶被 2 条 transition 用：每条边各一份叶副本
```
例（标准型，只影响 1 个策略）：克隆 #119926 → 克隆 #119957 → 克隆 #120316 → 改克隆叶的 PhaseType（或保持 2 做对照） → 把克隆 strategy 的 TransitionList[0] 改成克隆 transition。别把原 strategy 的槽位指回原 transition（共享）。

### 8.3 字段填法

```text
TSequenceCondition_Phase: PhaseType = 2      # 只有这一种原版值，裸 Int32
```
- 只有 `PhaseType` 一个属性；没有子对象、没有对象引用。不要写枚举名。
- 原版 38/38 都是 2。要试验 1/3/4/5/0 等值，见 tests。
- 不要「给 Phase 加父级」：现有 40/40 都是根 Condition；嵌套见 PHASE-T5。

### 8.4 结构 / 顺序的规矩（按原版，不要自行整理）

- 标准型：`TransitionList[0]` = `FirstGenerator --Phase(2)--> 下一生成器`。38 个策略如此。
- #119950 例外（slot0 And；slot2/3 Phase 共用 #120514）；#121121 例外（slot0/1 都用 #121114）；#121070 例外（slot0 Phase 的 Origine≠FirstGenerator）；#120254 没有 transition。
- `And/Or/Not` 里没有 Phase 样本。
- 不要清掉共享 / 不要合并重复叶 / 不要重排 TransitionList；除非按 test 做对照。

---

## 9. 常见坑（TL;DR）

1. **它不是模块选择器条件**：`TModuleSelectorFilter.Condition` 只指 `TModuleSelectorCondition_ParamEquals_Integer`（2,246）或 `_OR`（2）；`TSequenceCondition_Phase` 0 条在那边。rd_mod DATA_MODEL.md:236 的 `_Phase/_Wait` 是混名。
2. **不要用 GamePhaseType 3/4/5 断言不同枚举**：全库 GamePhaseType 是 1–5，其中 2 就是 TWargameGamePhaseDescriptor。但也不能断言同一枚举；见 §7。
3. **它不在 /unit / T-34 链里**：295 个唯一对象 0 命中，`project.json` 0 次；没有 ClassNameForDebug，只能从 strategy 对象进入。
4. **共享必须克隆**：3 个叶被 2 条边用、3 条 transition 被 2 个策略用；4 个 Phase 影响 2 个策略（120316、120324、120542、120556）。
5. **#121057 / #121075 不是模板**：#121057 top 但 0 入边；#121075 只被孤儿 #121074 引用，且是唯一 top=False。
6. **40/40 是根，0 嵌套**：没有嵌套模板；不要默认 And(Phase, X) 可行。
7. **不是所有策略首条都是 Phase(2)**：39 个有 TransitionList 的策略 slot0 是 Phase，但只有 38 个 Origine==FirstGenerator；还有 #119950（slot 2/3）、#121121（slot 1 也有 Phase）、#120254（0 transition）。
8. **#120514 / #121114 的原版共用不要拆**；#119957/#120291/#120306 被两个策略共用。
9. **PhaseType 是裸 Int32，值只见过 2**：不要写字符串/列表；不要凭数值大小猜「阶段 2」。
10. **0/1/3/4/5/99/-1 的加载行为未知**：只拿克隆测（T4）。
11. **没有 TSequenceConditionInstance_Phase**：不要因 RTTI 里没有实例类就判断它不生效；也不要想当然按别的叶的求值路径套。
12. **文档/社区没写它**：Toolkit / rd_mod 0 命中；SD44 手册只讲 Generator/Transition 的总体机制，没写 PhaseType；任何"2 表示…"的说法目前都是猜测。

---

## 10. 实验规格（全部 `not_run`，交 lead 统一测试通道）

> 子 Agent 不启动游戏；以下是实验规格，**没有跑过**。每次只改一个字段；一律用克隆副本，完成后再回读确认改的是克隆对象。

### PHASE-T1 `PHASE-T1-firstgate` — Phase(2) 是否有效的首条入场门

**基线**：AI Attack #119926（FirstGenerator #119956；slot0 #119957 → Phase #120316=2 → #120317；slot1 #119958 Wait #120318(240) → #120319）。**变体**：克隆 #119926+#119957+#120316；把克隆叶 PhaseType 分别改 **1 / 3 / 4 / 5**（A=原版，B–E 各一；其余字段/Origine/Destination 不变）。**观测**：同图同难度同种子 AI 对 AI，每档≥3 局；记录 #119956 的 GeneratorList（7 项）何时被 #120317（4 项，首项 120569,120570）替换，及 #119958 的 Wait 是否随后触发。**判读**：A 进入正常战斗阶段即切；B–E 延迟/永不切 → PhaseType 被读取且有阶段选择性；B–E 与 A 同 → 字段未参与求值/被忽略；A 也不切 → 换 #119932/#121036 复验。

### PHASE-T2 `PHASE-T2-enum-mapping` — PhaseType 1–5 与游戏阶段对应

克隆 #119932（#120001 → #120002 → #120372=2 → #120373）或 #121036（#121019 → #121028 → #121023=2 → #121020）；克隆叶依次写 **1/2/3/4/5**。分别在普通遭遇战（部署 / 战斗）与 Army General 战略层跑。记录转移发生时游戏所处阶段及时间点。**判读**：1 只在部署、2 只在战斗、3/4/5 只在战略层触发 → 与 GamePhaseType 的 1..5 同一枚举且 `==`；1–5 都在同一时点 → 不是该枚举或只是非零判定；加载失败 → 有枚举/范围校验。

### PHASE-T3 `PHASE-T3-shared-clone-isolation` — 共享隔离

#120324 同时是 #119927 的 slot0 #119960 与 #121068 的 slot0 #121065 的 Condition。克隆 #119927 → #119960 → #120324，把克隆叶 PhaseType 改 1，把克隆 strategy 的 TransitionList[0] 指向克隆 transition；确认 #119927 不再在战斗开始切到 #120325，而原版 #121068 的 #121065 仍引用原 #120324=2 并照常切到 #121055。再（仅实验环境）原地改原 #120324=1，看 119927/121068 是否一起受影响。

### PHASE-T4 `PHASE-T4-value-range` — PhaseType 值域与加载稳定性

克隆 #120316（或 #120372）及其 #119926（或 #119932）；依次写 PhaseType=**0、1、2、3、4、5、-1、99**（每值一个独立副本）；另做缺 PhaseType 的空 Phase 对象对照。先只加载对局/存档看是否报错；能加载则按 T1 观察是否触发。判读：哪些值可加载、是否只允许 1–5、越界是报错/忽略/永不触发。

### PHASE-T5 `PHASE-T5-nested-condition` — Phase 可不可以嵌套

现网 40/40 是根。克隆 #119932 的 slot1 transition #120003（Compare #120374，Origine #120373→Destination #120375）；把 Condition 换成 A=And(Condition1=Phase克隆(2), Condition2=Compare #120374 克隆) 或 B=And(Condition1=Compare 克隆, Condition2=Phase 克隆)；另做仅 Phase / 仅 Compare 对照。观察 #120373→#120375 的切换。判读：嵌套 Phase 能 gate Compare → 支持嵌套（现网只是没用）；无效/报错 → 可能只支持根条件。

### PHASE-T6 `PHASE-T6-121070-orphan` — 孤儿首条能否修复

克隆 #121070：FirstGenerator #121071；TransitionList 目前是 [#119957, #119958]，都不从 #121071 可达。全库孤儿 #121074={Origine #121071→Condition #121075(Phase=2)→Destination #121072} 与它配型；#121075 是唯一 top=False 的 Phase。克隆 #121070，把 TransitionList[0] 从 #119957 换成 #121074（或克隆 #121074+#121075），AI 对 AI 与原 #121070、#119926 比。判读：换后 #121071→#121072 能切且不崩 → 原版漏挂的边，#121075 可用；加载失败/忽略 → top=False 的对象不能作被引用叶或该边无效。

---

## 11. 未决问题（open questions）

1. PhaseType=2 到底是什么意思：哪一个枚举（是否 TGamePhase）、成员名是什么、为什么 38/38 都是 2？无文档/源码/实测；只有名字与位置可推测。
2. PhaseType 与 GamePhaseType 是否同一枚举：全库 GamePhaseType 为 1（TDeploiement）、2（TWargameGamePhase）、3/4/5（TWargameStrategic…），而本类只见 2；若是同一枚举则 2≈战斗阶段。但 PhaseType 的 trait 没有解析出枚举名；两个 TGamePhaseManagerDescriptor 对象在 NDF 中 0 入边，佐证很弱。
3. 求值语义是 ==、≥、≤ 还是位掩码？是读全局游戏阶段还是读 AI 内部阶段/时间？多久求值一次、是否缓存？
4. 为什么没有 TSequenceConditionInstance_Phase（只有 _And/_Not/_Or/_Wait 的实例类）？Phase 是由基类直接求值、内联，还是 RTTI 抽取不全？
5. Phase(2) 若在当前阶段为真，是立即触发 #119957 的切换，还是只允许（可能仍受其它门控）？#121121 的槽0/槽1 用同一个 Phase(2) 连续两条边，是否一次跨两级 (#121108→121110→121111)？
6. TransitionList 是否按序求值/短路？#119950 的 slot0 And 在 Phase 前，两个 Phase（slot2/3）是否都在列表里被查？未测。
7. #119950 为什么把 Phase 放槽 2/3 并共用 #120514，而不是像标准型首条？#121121 为什么连续两次 Phase？是刻意的多入口/分步门还是历史遗留？
8. #121070 的 TransitionList 复用 #119926 的 #119957/#119958，而 FirstGenerator #121071 配型的 #121074/#121075 是孤儿；#121075 又恰好是唯一 top=False 的 Phase。它是『漏挂的边』『被禁用的副本』还是生成残留？修好是否有副作用？
9. #121057 为什么是 top 对象却 0 入边（被删的边？未用的模板？）？删/用它会怎样？
10. Phase 能否嵌进 And/Or/Not 当子条件？现网 0 样例；是引擎不支持还是作者从未这么写？（PHASE-T5）
11. PhaseType 的合法值域：0、负数、>5、99 是加载报错、被忽略，还是可接受但永不触发？缺 PhaseType 的对象默认是什么？（PHASE-T4）
12. 这些 Phase 对象没有 ClassNameForDebug / StrategyName 辅助定位；有没有其它运行时日志/编辑器能显示『当前 PhaseType』或让作者验证阶段？目前只能通过 strategy id 定位。
13. 38 个 Phase 对象全为 2：若某天要表达『其它阶段』（部署/战略），原版是否从未使用过；是否有别的手段（Wait/Compare）承担同一目的？

---

## 12. 证据与来源

### 12.1 关键证据（只读，2026-12-21 全量重算）

1. 只读解析 data/ndf/everything.ndfbin（1,578,004 B，SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8；126,019 对象 / 375 类 / 1,996 属性 / 38 个 TSequenceCondition_Phase 对象）：classes[337]=='TSequenceCondition_Phase'；对象 id 排序后为 120316,120324,120337,120347,120356,120364,120372,120382,120390,120396,120404,120412,120422,120430,120436,120447,120456,120469,120476,120482,120491,120499,120501,120514,120524,120542,120556,121023,121043,121057,121075,121105,121114,121128,121141,121153,121167,121183。
2. schema：TSequenceCondition_Phase 只声明 1 个属性 PhaseType（prop_id 1857），schema_reference.json:28011–28028 objects=38 / fill=1.0 / sample 2；实测 38/38 对象都只写这一项，NDF 类型全部 Int32、值全部 2（0 缺省、0 额外属性、0 字符串），PhaseType 分布 {2:38}。
3. TOPO：37/38 是 top 对象；唯一不在 TOPO 的 Phase 是 #121075（top=False）。全部 38 个都没有 ClassNameForDebug。
4. 直接入边（全库逐对象属性值递归扫描，含 List/Map/MapList）：40 条，全部来自 TIAGeneralStrategyTransition.Condition；40 个不同 transition → 37 个不同 Phase 对象。对象入度 0×1、1×34、2×3；入度为 2 的是 #120324（←#119960,#121065）、#120514（←#120267,#120268）、#121114（←#121117,#121118）。无其它类/属性入边。
5. 条件树：从 260 条 transition 的 Condition 递归展开（根 159 Compare / 49 And / 40 Phase / 9 Wait / 2 Or / 1 Not；所有叶计数 248 Compare / 54 Wait / 40 Phase / 4 CmdInDeck），Phase 叶出现 40 次，全部 depth 0；0 次嵌套在 And/Or/Not 中。出现次数：1×34 对象、2×3 对象、0×1（#121057）。
6. 在用/孤儿：40 条 Phase 根 transition 中 39 条的 transition 被至少一个 TIAGeneralStrategy.TransitionList 收录，1 条（#121074）是孤儿；属于在用 transition 的叶出现 = 39，属于孤儿 = 1。在用叶覆盖 36 个不同对象；#121075 只出现在孤儿树， #121057 0 边。
7. 策略/槽：TIAGeneralStrategy 41 个；40 个有 TransitionList（#120254 空），共 221 槽 → 210 条去重 transition，50 条 transition 无入边。40 个有 TransitionList 的策略 40/40 都含 Phase；只 #120254 不含。Phase 的 (strategy,slot) 出现 42 次：slot 0 39、slot 1 1（#121121）、slot 2 与 3 各 1（#119950，共用 #120514）。
8. 首条规律：39 个策略 slot0 是 Phase 叶；其中 38 个 Origine==FirstGenerator。例：#119926 slot0 #119957 的 Origine #119956=FirstGenerator，Condition #120316，Destination #120317。剩余：#119950 slot0 是 And #120512（无 Phase 首条，Phase 在 2/3）；#121070 slot0 是 Phase #120316 的 #119957，但 Origine #119956≠FirstGenerator #121071；#120254 无 transition。
9. 可达性：从每个策略 FirstGenerator 沿 transition 图中 Origine→Destination 做 BFS：只有 #121070 的 #119957 不可达（1/42 个 strategy-slot 出现）；其余 41 个出现可达；所有 39 条在用 Phase transition 至少在一个拥有它的策略中可达。
10. 共享与影响：叶级 3 个对象各被 2 条 transition 用；40 条 Phase 根 transition 里 3 条被 2 个策略用（#119957:119926+121070；#120291:119952+119953；#120306:119954+119955）；影响 2 个策略的 Phase 对象 4 个（120316/120324/120542/120556），影响 1 个的 32 个，0 个的 2 个。
11. T-34/单位链：从 Unit_T34_85M #19914 沿 ObjectReference 唯一对象 BFS = 295 个对象 / 420 条引用；0 个 TSequenceCondition*、0 个 TIAGeneralStrategy*；含 1 个 TIAStratModuleDescriptor #34723。data/editor/project.json 中 TSequenceCondition/GeneralStrategy/TSequenceGenerator 各 0 次。
12. RTTI：archive/shelved/reverse_engineering/re_rtti.txt L12053–12059 有 TSequenceCondition_CmdInDeck / Descriptor / Compare / Phase / TSequenceGeneratorDescriptor_Wargame；L12140–12154 有 TSequenceConditionInstance 以及 _And/_Not/_Or/_Wait，但没有 TSequenceConditionInstance_Phase（也没有 Compare / CmdInDeck 的）；L11932–11939 有 TSequenceConditionValues；L6991–6992、7055 有 TGamePhase 的 PropertyTraits。
13. EXE 只读字符串（data/orig/WarGame3.exe.orig，SHA-256 FE70E785…）：0x15f493c 字段块依次是 'TSequenceCondition_Phase' 'PhaseType'（值块）；0x1b6e684 是 RTTI 名 'TSequenceCondition_Phase@IAStrat@IA@Eugen@@'。全文件仅 3 处 'PhaseType'：0x15a8550、0x15a8988（TGamePhaseDescriptor/TGamePhaseManagerDescriptor 的 GamePhaseType 区）与 0x15f493c（本类）。
14. 游戏阶段旁证：本 NDF 中 GamePhaseType 全库值：1（TDeploiementGamePhaseDescriptor #18573，默认/部署）、2（TWargameGamePhaseDescriptor #18572）、3/4/5（TWargameStrategicGamePhaseDescriptor #18630/#18631/#18629，NextPhase 成环）；TGamePhaseManagerDescriptor #18571 InitPhaseType=2（列表 [18572,18573]）、#18628 InitPhaseType=5（列表 [18629,18630,18631]）。两者均 0 入边、无调试名；不能证明 PhaseType 就是 GamePhaseType。
15. rd_mod/工具包检索：WGRD-Mod-Toolkit-src 的 parameters/*.md 对 TSequenceCondition / SequenceCondition / PhaseType / TIAGeneralStrategy / FirstGenerator 0 命中；rd_mod development/docs 其余 0 命中，只有 DATA_MODEL.md:236 泛称选择器条件含 _Phase/_Wait（实测选择器 Condition 只有 TModuleSelectorCondition_*）。
16. 未启动游戏；所有 tests 均 not_run。重算脚本：%TEMP%\phase_analysis.py（读取/全扫，写 phase_analysis.json）、%TEMP%\phase_build.py（生成本档案）。

### 12.2 来源清单

- docs/modules/DEEP_PLAN.md §2（L29–L47，深度档案格式与验收）
- data/reports/schema_reference.json:28011–28028（TSequenceCondition_Phase：objects 38 / props 1 / fill 1.0 / sample 2）；:27398–27408（TIAGeneralStrategyTransition.Condition 的 samples 以 → TSequenceCondition_Phase 开头）
- data/ndf/everything.ndfbin（1,578,004 B，SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8；126,019 对象 / 375 类 / 1,996 属性）只读全量解析：core/ndf.py、core/ndf_explore.py
- docs/UNIT_SCHEMA.md:350（`TSequenceCondition_Phase` | 38 | 1 | PhaseType）
- docs/modules/00-overview.md:16/46（IAStratController → TIAStratModuleDescriptor / T-34 第 22 槽）；docs/modules/05-identity-logic.md:181–196（旧浅层 TIAStratModuleDescriptor，无本类）
- docs/NDF_DATA_GRAMMAR.md §1.2–1.4（L39–86：对象/值类型/四条硬规则/标识）；docs/UNIT_AUTHORING_GUIDE.md §1.3–1.4（L75–93：四条硬规则、六种标识）
- docs/modules/deep/TIAGeneralStrategyTransition.json / .md（batch14：260 transition / Condition 根类分布 / Phase 40 次叶出现、39 在用 / 38 策略首条 Phase(2) / #119950 与 #121070 例外 / 策略表 / 共享与可达性）
- docs/modules/deep/TSequenceCondition_Compare.json / .md（batch15：7 个条件类家族、Compare 193 条入边、树统计；用其条件叶计数与家族表交叉核对）
- archive/shelved/reverse_engineering/re_rtti.txt L12053–12059（IAStrat 条件类名）、L12140–12154（Instance 类，无 Instance_Phase）、L11932–11939（TSequenceConditionValues）、L6991–6992/L7055（TGamePhase traits）
- data/orig/WarGame3.exe.orig（30,103,040 B，SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE）只读字符串：0x15f493c（TSequenceCondition_Phase/PhaseType 字段块）、0x1b6e684（RTTI 名）、0x15a8550/0x15a8988（GamePhase 的 PhaseType）、0x1aae7c8（TGamePhase traits）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md：grep TSequenceCondition / SequenceCondition / PhaseType / TIAGeneralStrategy / FirstGenerator → 0 命中（Toolkit 只讲单位级 IAStrat）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md:236（称模块选择器条件含 _Phase/_Wait，是混名；实测 TModuleSelectorFilter.Condition 仅 TModuleSelectorCondition_*）；其余 development/docs grep 0 命中
- Eugen Systems · Steel Division: Normandy 44 Modding Manual（https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf，2026-12-21 直接访问 HTTP 404；web_search 索引摘要只有 AI 节通用描述：AI 按 TIAGeneralStrategyTransition 在 TSequenceGeneratorDescriptor 间导航，Generator 描述激活期 priorities；未提任何 PhaseType 或条件字段）
- https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/（Modding AI and game speed：只谈单位 IAStrat，无本类）
- 2026-12-21 web_search："TSequenceCondition_Phase" / "TSequenceCondition" Eugen "PhaseType" / Steel Division 2 TSequenceCondition_Phase AI strategy modding / Wargame Red Dragon IAStrat PhaseType 2 — 无本类/本字段专页；只有 SD44 手册摘要与 Steam 帖
- 本机只读重算（未启动游戏、未改 NDF）：%TEMP%\phase_analysis.py → phase_analysis.json；%TEMP%\phase_build.py；输入仅 data/ndf/everything.ndfbin、data/orig/WarGame3.exe.orig 与仓库文档

### 12.3 方法与边界

- 数据源：`data/ndf/everything.ndfbin`（只读，未改）；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig`（只读字符串 / RTTI）；`archive/shelved/reverse_engineering/re_rtti.txt`；仓库文档与社区检索。
- 脚本：`%TEMP%\phase_analysis.py`（全量解析 + 引用扫描 + 条件树 + 共享/可达性）、`%TEMP%\phase_build.py`（生成本档案）；未进仓库。
- 所有数字都是对原库的全量重算，与 batch14 / batch15 的对应数字逐项交叉核对（40 叶出现、39 在用、38 策略首条、260 transition、41 策略、221 槽、210 在用 transition）。
- **没有启动游戏；没有改 NDF；没有做任何进游戏测试。** tests 是实验规格。

---

## 附录 A · 38 个实例全表（按 id 升序）

| id | top | 叶出现 | 直接入度 | 归属 transition | 策略 / slot | 状态 |
|---:|:---:|---:|---:|---|---|---|
| 120316 | ✓ | 1 | 1 | 119957 | 119926 AI Attack / 0；121070（未命名） / 0 | 在用 / 2 策略 |
| 120324 | ✓ | 2 | 2 | 119960, 121065 | 119927 AI Defense Progressive / 0；121068（未命名） / 0 | 在用 / 2 策略 |
| 120337 | ✓ | 1 | 1 | 119974 | 119928 AI Defense Ultime / 0 | 在用 / 1 策略 |
| 120347 | ✓ | 1 | 1 | 119980 | 119929 AI Rush / 0 | 在用 / 1 策略 |
| 120356 | ✓ | 1 | 1 | 119984 | 119930 AI alamo / 0 | 在用 / 1 策略 |
| 120364 | ✓ | 1 | 1 | 119993 | 119931 AI Attack / 0 | 在用 / 1 策略 |
| 120372 | ✓ | 1 | 1 | 120002 | 119932 AI Defense Progressive / 0 | 在用 / 1 策略 |
| 120382 | ✓ | 1 | 1 | 120016 | 119933 AI Defense Ultime / 0 | 在用 / 1 策略 |
| 120390 | ✓ | 1 | 1 | 120022 | 119934 AI Rush / 0 | 在用 / 1 策略 |
| 120396 | ✓ | 1 | 1 | 120026 | 119935 AI alamo / 0 | 在用 / 1 策略 |
| 120404 | ✓ | 1 | 1 | 120035 | 119936 AI Attack / 0 | 在用 / 1 策略 |
| 120412 | ✓ | 1 | 1 | 120044 | 119937 AI Defense Progressive / 0 | 在用 / 1 策略 |
| 120422 | ✓ | 1 | 1 | 120058 | 119938 AI Defense Ultime / 0 | 在用 / 1 策略 |
| 120430 | ✓ | 1 | 1 | 120064 | 119939 AI Rush / 0 | 在用 / 1 策略 |
| 120436 | ✓ | 1 | 1 | 120068 | 119940 AI alamo / 0 | 在用 / 1 策略 |
| 120447 | ✓ | 1 | 1 | 120077 | 119941 AI Attack / 0 | 在用 / 1 策略 |
| 120456 | ✓ | 1 | 1 | 120080 | 119942 AI Defense Progressive / 0 | 在用 / 1 策略 |
| 120469 | ✓ | 1 | 1 | 120094 | 119943 AI Attack / 0 | 在用 / 1 策略 |
| 120476 | ✓ | 1 | 1 | 120097 | 119944 AI Attack / 0 | 在用 / 1 策略 |
| 120482 | ✓ | 1 | 1 | 120100 | 119945 AI Attack / 0 | 在用 / 1 策略 |
| 120491 | ✓ | 1 | 1 | 120104 | 119946 AI Attack / 0 | 在用 / 1 策略 |
| 120499 | ✓ | 1 | 1 | 120109 | 119947 AI Attack / 0 | 在用 / 1 策略 |
| 120501 | ✓ | 1 | 1 | 120256 | 119949 AI Attack / 0 | 在用 / 1 策略 |
| 120514 | ✓ | 2 | 2 | 120267, 120268 | 119950 AI Defense Progressive / 2,3 | 在用 / 1 策略 |
| 120524 | ✓ | 1 | 1 | 120276 | 119951（未命名） / 0 | 在用 / 1 策略 |
| 120542 | ✓ | 1 | 1 | 120291 | 119952 AI Defense Progressive / 0；119953 AI Defense Progressive / 0 | 在用 / 2 策略 |
| 120556 | ✓ | 1 | 1 | 120306 | 119954 AI Defense Progressive / 0；119955 AI Defense Progressive / 0 | 在用 / 2 策略 |
| 121023 | ✓ | 1 | 1 | 121028 | 121036 AI Defense / 0 | 在用 / 1 策略 |
| 121043 | ✓ | 1 | 1 | 121048 | 121053 Neutral AI / 0 | 在用 / 1 策略 |
| 121057 | ✓ | 0 | 0 | — | — | 无入边 / 未用 |
| 121075 | — | 1 | 1 | 121074 | — | 仅孤儿 transition / 未用 |
| 121105 | ✓ | 1 | 1 | 121103 | 121101 AI Defense / 0 | 在用 / 1 策略 |
| 121114 | ✓ | 2 | 2 | 121117, 121118 | 121121 Turtle AI / 0,1 | 在用 / 1 策略 |
| 121128 | ✓ | 1 | 1 | 121129 | 121130 AI Tuto 1 / 0 | 在用 / 1 策略 |
| 121141 | ✓ | 1 | 1 | 121142 | 121143 AI Tuto 2 / 0 | 在用 / 1 策略 |
| 121153 | ✓ | 1 | 1 | 121154 | 121155 AI Tuto 3 / 0 | 在用 / 1 策略 |
| 121167 | ✓ | 1 | 1 | 121168 | 121169（未命名） / 0 | 在用 / 1 策略 |
| 121183 | ✓ | 1 | 1 | 121184 | 121185（未命名） / 0 | 在用 / 1 策略 |

> `top` = NDF TOPO 顶层对象标记；`叶出现` = 在 260 条 transition 的完整条件树中作为 Phase 叶出现的次数；`直接入度` = TIAGeneralStrategyTransition.Condition 指向它的条数；`策略 / slot` 只列 `TransitionList` 中实际指向它的槽位（如有多个槽用逗号）。`—` 表示没有。

## 附录 B · 42 个 (strategy, slot) 的 Phase 条件全表

| # | 策略（id 名称） | slot | transition | Phase | Origine → Destination | Origine==FirstGenerator | 从 FirstGenerator 可达 |
|---:|---|---:|---:|---:|---|---|:---:|
| 1 | 119926 AI Attack | 0 | 119957 | 120316 | 119956 → 120317 | ✓ | ✓ |
| 2 | 119927 AI Defense Progressive | 0 | 119960 | 120324 | 119959 → 120325 | ✓ | ✓ |
| 3 | 119928 AI Defense Ultime | 0 | 119974 | 120337 | 119973 → 120338 | ✓ | ✓ |
| 4 | 119929 AI Rush | 0 | 119980 | 120347 | 119979 → 120348 | ✓ | ✓ |
| 5 | 119930 AI alamo | 0 | 119984 | 120356 | 119983 → 120357 | ✓ | ✓ |
| 6 | 119931 AI Attack | 0 | 119993 | 120364 | 119992 → 120365 | ✓ | ✓ |
| 7 | 119932 AI Defense Progressive | 0 | 120002 | 120372 | 120001 → 120373 | ✓ | ✓ |
| 8 | 119933 AI Defense Ultime | 0 | 120016 | 120382 | 120015 → 120383 | ✓ | ✓ |
| 9 | 119934 AI Rush | 0 | 120022 | 120390 | 120021 → 120391 | ✓ | ✓ |
| 10 | 119935 AI alamo | 0 | 120026 | 120396 | 120025 → 120397 | ✓ | ✓ |
| 11 | 119936 AI Attack | 0 | 120035 | 120404 | 120034 → 120405 | ✓ | ✓ |
| 12 | 119937 AI Defense Progressive | 0 | 120044 | 120412 | 120043 → 120413 | ✓ | ✓ |
| 13 | 119938 AI Defense Ultime | 0 | 120058 | 120422 | 120057 → 120423 | ✓ | ✓ |
| 14 | 119939 AI Rush | 0 | 120064 | 120430 | 120063 → 120431 | ✓ | ✓ |
| 15 | 119940 AI alamo | 0 | 120068 | 120436 | 120067 → 120437 | ✓ | ✓ |
| 16 | 119941 AI Attack | 0 | 120077 | 120447 | 120076 → 120448 | ✓ | ✓ |
| 17 | 119942 AI Defense Progressive | 0 | 120080 | 120456 | 120079 → 120457 | ✓ | ✓ |
| 18 | 119943 AI Attack | 0 | 120094 | 120469 | 120093 → 120470 | ✓ | ✓ |
| 19 | 119944 AI Attack | 0 | 120097 | 120476 | 120096 → 120477 | ✓ | ✓ |
| 20 | 119945 AI Attack | 0 | 120100 | 120482 | 120099 → 120483 | ✓ | ✓ |
| 21 | 119946 AI Attack | 0 | 120104 | 120491 | 120103 → 120492 | ✓ | ✓ |
| 22 | 119947 AI Attack | 0 | 120109 | 120499 | 120108 → 120492 | ✓ | ✓ |
| 23 | 119949 AI Attack | 0 | 120256 | 120501 | 120255 → 120502 | ✓ | ✓ |
| 24 | 119950 AI Defense Progressive | 2 | 120267 | 120514 | 120264 → 120515 | ✓ | ✓ |
| 25 | 119950 AI Defense Progressive | 3 | 120268 | 120514 | 120513 → 120515 | ✗ | ✓ |
| 26 | 119951（未命名） | 0 | 120276 | 120524 | 120275 → 120525 | ✓ | ✓ |
| 27 | 119952 AI Defense Progressive | 0 | 120291 | 120542 | 120290 → 120543 | ✓ | ✓ |
| 28 | 119953 AI Defense Progressive | 0 | 120291 | 120542 | 120290 → 120543 | ✓ | ✓ |
| 29 | 119954 AI Defense Progressive | 0 | 120306 | 120556 | 120305 → 120557 | ✓ | ✓ |
| 30 | 119955 AI Defense Progressive | 0 | 120306 | 120556 | 120305 → 120557 | ✓ | ✓ |
| 31 | 121036 AI Defense | 0 | 121028 | 121023 | 121019 → 121020 | ✓ | ✓ |
| 32 | 121053 Neutral AI | 0 | 121048 | 121043 | 121039 → 121040 | ✓ | ✓ |
| 33 | 121068（未命名） | 0 | 121065 | 120324 | 121054 → 121055 | ✓ | ✓ |
| 34 | 121070（未命名） | 0 | 119957 | 120316 | 119956 → 120317 | ✗ | ✗ |
| 35 | 121101 AI Defense | 0 | 121103 | 121105 | 121102 → 121106 | ✓ | ✓ |
| 36 | 121121 Turtle AI | 0 | 121117 | 121114 | 121108 → 121110 | ✓ | ✓ |
| 37 | 121121 Turtle AI | 1 | 121118 | 121114 | 121110 → 121111 | ✗ | ✓ |
| 38 | 121130 AI Tuto 1 | 0 | 121129 | 121128 | 121126 → 121127 | ✓ | ✓ |
| 39 | 121143 AI Tuto 2 | 0 | 121142 | 121141 | 121139 → 121140 | ✓ | ✓ |
| 40 | 121155 AI Tuto 3 | 0 | 121154 | 121153 | 121151 → 121152 | ✓ | ✓ |
| 41 | 121169（未命名） | 0 | 121168 | 121167 | 121165 → 121166 | ✓ | ✓ |
| 42 | 121185（未命名） | 0 | 121184 | 121183 | 121181 → 121182 | ✓ | ✓ |

> 共 42 行 = 39 个 slot 0 + 1 个 slot 1（#121121）+ 2 个 slot 2/3（#119950）。`Origine==FirstGenerator` 与 `从 FirstGenerator 可达` 是两件事：只有 #121070 的 slot0 不可达（Origine #119956 ≠ FirstGenerator #121071）。

## 附录 C · 一句话索引

- 标准型 38 个策略：`FirstGenerator → TransitionList[0](Phase=2) → 下一生成器`。
- 例外：`#119950`（slot 2/3，共用 #120514；首条 And）、`#121070`（slot0 Phase 但 Origine≠FirstGenerator；配型孤儿 #121074/#121075）、`#121121`（slot0/1 连续 Phase 共用 #121114）、`#120254`（0 transition）。
- 未用：#121057（0 入边）、#121075（孤儿 transition #121074 的 Condition；非 top）。
- 跨策略共享叶：#120324（119927 + 121068）。跨策略共享 transition：#119957（120316）、#120291（120542）、#120306（120556）。
- 不要混淆：`TModuleSelectorCondition_*`、`GamePhaseType`、`TIAStratModuleDescriptor` 都不是本类。
