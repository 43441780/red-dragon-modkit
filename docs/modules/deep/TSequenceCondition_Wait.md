# TSequenceCondition_Wait · 序列条件·等待（深度档案）

> 状态：`needs_test`（结构 / 计数 / 类型 / 引用 / EXPR 名已全量复核；运行时语义未测） · 置信度：**推测**（结构=确定；`Time` 单位=强推；计时语义=未测） · 作者：`deep-seqwait` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性）只读全量重算；`data/reports/schema_reference.json`:28029–28048；`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读字符串；`archive/shelved/reverse_engineering/re_rtti.txt`；同族深档；社区 / 网络检索。
> **没有启动游戏；`tests` 全部是待执行的实验规格（`not_run`）；没有改动 NDF。**
> 配对文件：[`data/modules/deep/TSequenceCondition_Wait.json`](../../../data/modules/deep/TSequenceCondition_Wait.json)（16 实例 / 54 条 transition 出现 / 19 个策略；本 MD 是它的可读版）。

---

## 0. 一句话

`TSequenceCondition_Wait` 是 AI 通用策略（`TIAGeneralStrategy`）状态转移条件树里的**计时等待叶**：16 个对象、只声明 `Time:Int32`（值 1–360，单位强推为秒）、0 出引用；16/16 是 `top` 对象并各有独立 EXPR 名。30 条直接入边 = `TIAGeneralStrategyTransition.Condition` 9 + `TSequenceCondition_And.Condition1` 9 + `Condition2` 12，来自 30 个不同父对象。260 条 transition 的条件树有 54 条含 Wait（每条恰好 1 个叶：9 条为根 + 45 条嵌在 And，最多两层），分布在 19 个策略 / 17 个被 `TIASkirmish*` 选中的策略。最热 `#120582 {180, wait3min}`：7 个 And 父 → 16 条 transition → 7 个策略 → 12 条在用叶出现；`#121188 {120}` 从未进入任何树。它**不是** `TMacroActionDescriptor_Wait`（那是 17 个对象的宏动作），也不挂任何单位。

- **结构 / 计数 / 类型 / 引用 / EXPR 名：确定**（对 `everything.ndfbin` 只读重算，与 `schema_reference`、`UNIT_SCHEMA`、RTTI、EXE 字段名块、同族深档逐项一致）。
- **`Time` 单位=秒：强推**（5 个带单位词的导出名 5/5 吻合：`wait3min=180`、`wait1min=60`、`wait6min=360`、`wait1sec=1`、`ConditionWait1Sec=1`；`timer_120=120` 也吻合）。无官方文档、无反编译、无实测。
- **计时起算点 / 重置 / 求值频率 / And 短路 / 0·负数·缺省行为：未测 → 推测 / 不确定**（§7、§12）。
- **不在单位链**：T-34-85M #19914 的 ObjectReference BFS 295 个对象 0 命中；`data/editor/project.json` 0 条；`/unit` 看不到。

---

## 1. 它做什么：AI 策略转移条件树里的计时等待叶

### 1.1 在树里的位置（3 个真实样本）

**样本 A — 根 Wait，AI Attack #119926（按 `TransitionList` 顺序）**

```text
TIAGeneralStrategy #119926 "AI Attack"   FirstGenerator #119956
  TransitionList[0] → TIAGeneralStrategyTransition #119957
        Origine #119956 → Destination #120317
        Condition → TSequenceCondition_Phase #120316 { PhaseType = 2 }
  TransitionList[1] → TIAGeneralStrategyTransition #119958
        Origine #120317   [Capture, Attack, AirStrike, Supply]
        Condition → TSequenceCondition_Wait #120318 { Time = 240 }
                    EXPR: $/GFX/Everything/condition_transition_Phase_1_attaque
        Destination #120319 [Capture, Attack, Supply, AirStrike, Capture]
```

**样本 B — And(Compare, Wait)，AI Defense Progressive #119927**

```text
TIAGeneralStrategy #119927 "AI Defense Progressive"   FirstGenerator #119959
  TransitionList[5] → TIAGeneralStrategyTransition #119965 (O #120325 → D #120333)
  TransitionList[6] → TIAGeneralStrategyTransition #119966 (O #120333 → D #120333，自环)
       两条 transition 的 Condition 都直接指向同一个 And #120332：
            Condition1 → TSequenceCondition_Compare #120581
                         { Value1=[9], Value2 缺省, Operator=3, Multiplicator=1.0, AddToValue2=2.0 }
            Condition2 → TSequenceCondition_Wait #120582 { Time = 180 }
                         EXPR: $/GFX/Everything/wait3min
```

**样本 C — 两层 And，AI Defense Progressive #119952**

```text
#120293: O #120543 → D #120546
   Condition → TSequenceCondition_And #120545
      Condition1 → TSequenceCondition_And #120672
           Condition1 → TSequenceCondition_Compare #120910 { v1=[9], v2=∅, op=3, mul=1.0, add2=2.0 }
           Condition2 → TSequenceCondition_Wait #120582 { Time = 180 }
      Condition2 → TSequenceCondition_Compare #120673 { v1=[2], v2=∅, op=3, mul=1.0, add2=350.0 }
```

> 缩写说明：`CMP(v1=[9], v2=∅, op=3, mul=1.0, add2=2.0)` 是 `Value1 / Value2 / Operator / Multiplicator / AddToValue2`；`∅` 表示属性缺省；`Wait(180)` 是 `Time=180`。完整表达式见 §4.4。

- **字段告诉我们的**：本类只有一个字段 `Time:Int32`，没有子对象（0 出引用）。所以它是一个**叶条件**：没有「读哪个量 / 比较什么」的配置，唯一输入是数字 `Time`；要表达更复杂条件，必须靠外层 `TSequenceCondition_And` 与 `Compare` 等兄弟叶。
- **最合理读法（推测，未实测）**：`Time` 是「本次判断前需经过的时长」。计时到达 `Time` 秒后此叶为真；单独作根时，transition 的时间一到就切换；嵌入 And 时，要与其它子条件同时为真。它只管「等够了没有」，不读战场数据、不执行动作。
- **EXPR 名给出的语境**：根 Wait 的 5 个选中用法都在 AI Attack，名字是 `condition_transition_Phase_1_attaque`（及 BvD / Terrestre_BvD / CN / 2KW 变体）；180 秒的名字直接是 `wait3min`，60 秒是 `wait1min`，360 秒是 `wait6min`。这支持「阶段计时门」，而不是动作级延时。
- **运行时线索**：RTTI 里有 `TSequenceConditionInstance_Wait`（`re_rtti.txt` L12152），与 `TSequenceConditionInstance_And/_Not/_Or` 同族（L12140–12154）；没有 `Instance_Compare/_Phase/_CmdInDeck`。Wait 是独立运行时实例、可能有自身计时状态——这是弱线索，不是函数级证据（§10）。
- **数据里的份量**：16 个对象，7 个 `TSequenceCondition_*` 类中第 4 多（Compare 103、Phase 38、And 34、**Wait 16**、Not 2、Or 1、CmdInDeck 1；合计 195）。260 条 transition 的 346 次叶出现里 Wait 占 **54（15.6%）**；在用的 210 条树里 37/271（13.7%）。

### 1.2 条件家族（同批 7 个具体类）

| 类 | 对象数 | 声明属性 | 树里位置 | 与本类关系 |
|---|---:|---|---|---|
| **`TSequenceCondition_Wait`** | **16** | **Time:Int32** | 叶；根或 And 子条件 | 本类 |
| `TSequenceCondition_Compare` | 103 | Value1, Value2, Operator, Multiplicator, AddToValue1, AddToValue2 | 叶 | 最常和 Wait 同在 And 中；无直接引用边 |
| `TSequenceCondition_Phase` | 38 | PhaseType:Int32（全=2） | 叶；38/38 只作根 | 同一条件树，无直接引用边 |
| `TSequenceCondition_And` | 34 | Condition1/2:ObjectReference | 内部节点；`Condition1/2` | **21 条边 / 21 个 And** 指向本类 |
| `TSequenceCondition_Or` | 1 | Condition1/2 | 内部节点；全库唯一 #120516 | 0 条指向本类 |
| `TSequenceCondition_Not` | 2 | Condition | 内部节点 | 0 条指向本类 |
| `TSequenceCondition_CmdInDeck` | 1 | （无属性，#120665） | 叶 | 0 条指向本类；可与 Wait 同处一个 And 的更深子树 |

- RTTI 基类名 `TSequenceConditionDescriptor`（re_rtti L12054）**不在** NDF 375 个类里。
- Wait 的直接父槽只有三种：`TIAGeneralStrategyTransition.Condition`、`TSequenceCondition_And.Condition1`、`TSequenceCondition_And.Condition2`。

### 1.3 它不在单位 / T-34 链里

- 从 `Unit_T34_85M` #19914 沿 ObjectReference BFS：**295 个对象，0 个 `TSequenceCondition_*`，0 个 `TIAGeneralStrategy*`**。BFS 里出现的 6 个 `TModuleSelectorCondition_*`（AND 1、OR 2、ParamEquals_Boolean 1、ParamEquals_Integer 2）是单位级模块选择器条件，与本类无关。
- `data/editor/project.json`（88,661 字符）：`TSequenceCondition_Wait` / `TSequenceCondition` / `GeneralStrategy` 都是 **0 次** —— 当前 `/unit` 工程没有导入任何策略对象。
- 上游入口只有 `TIAGeneralStrategy.TransitionList` → `TIAGeneralStrategyTransition` → `Condition`。编辑它要从策略对象 / 表编辑器 / 直接 NDF 层进入，而不是从单位页。

---

## 2. 全库数据画像（2026-12-21 只读重算）

### 2.1 类与声明属性

| 项 | 值 |
|---|---|
| 类名 / class index | `TSequenceCondition_Wait` / **338** |
| 对象数（按数量排名） | **16**（第 120 / 375 类）；id **120318–121283** |
| 全部对象 id | 120318, 120449, 120471, 120478, 120484, 120582, 120621, 120634, 120635, 120654, 120909, 120911, 121058, 121076, 121188, 121283 |
| 声明属性（全部） | **1 个**：`Time` (pid **1858**, Int32) |
| 填充 | `Time` **16/16**（fill 1.0）；缺省 0；多余属性 0；每对象恰好 1 条属性 |
| 值类型（实测） | 16/16 是 NDF Int32（类型码 2）；16/16 为正整数；无 0 / 负数 / 浮点 |
| top 对象 | **16/16**（全部是 TOPO 顶层；top=true 不等于被策略用，见 #121188） |
| EXPR 导出名 | **16/16** 各有唯一路径（`$/GFX/Everything/…`；见 §2.3） |
| 出引用 | **0**（唯一属性不是 ObjectReference / List / Map / 字符串） |
| 直接入边 / 不同父对象 | **30 条 / 30 个**（9 个 transition + 21 个 And） |
| schema_reference | `objects=16`，`props=[{prop:'Time', type:'Int32', used:16, total:16, fill:1.0, samples:['240','100','180']}]` |

补充：
- **`Time` 这个属性名在全库 1,996 条属性声明中只出现 1 次**，只属于本类（prop id 1858）；不是枚举、不是 `Duration`、不是 Float32。
- 16 个实例属于 7 个 `TSequenceCondition_*` 类的对象池；所有对象共同属性签名 = 仅 `Time` 一个值，所以「完整签名」有 9 种（= 9 个 Time 值）。**同值不是同一个对象**（§4.3）。

### 2.2 Time 分布（对象级 / 叶出现级 / 用途）

| Time | 对象数 | 对象 id | 叶出现 | 在用 | 孤儿 | 根 | 嵌套 | 选中策略的叶出现 |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| **1** | 2 | 120654, 121283 | 6 | 3 | 3 | 2 | 4 | 3 |
| **30** | 1 | 120635 | 2 | 2 | 0 | 0 | 2 | 2 |
| **60** | 2 | 120634, 120909 | 18 | 10 | 8 | 0 | 18 | 10 |
| **90** | 1 | 120621 | 1 | 1 | 0 | 0 | 1 | 1 |
| **100** | 1 | 120484 | 1 | 1 | 0 | 1 | 0 | 1 |
| **120** | 1 | 121188 | 0 | 0 | 0 | 0 | 0 | 0 |
| **180** | 2 | 120582, 121058 | 18 | 14 | 4 | 1 | 17 | 12 |
| **240** | 5 | 120318, 120449, 120471, 120478, 121076 | 5 | 4 | 1 | 5 | 0 | 4 |
| **360** | 1 | 120911 | 3 | 2 | 1 | 0 | 3 | 2 |
| **合计** | **16** | | **54** | **37** | **17** | **9** | **45** | **35** |

- 对象级：240×5、180×2、60×2、1×2，100/90/30/360/120 各 1；和 2,382，均值 148.875，中位 150。**叶出现级**：180×18、60×18、1×6、240×5、360×3、30×2、100×1、90×1（120 为 0）；和 6,856，均值 126.963，中位 95；在用 37 次均值 136.568；选中策略 35 次均值 134.086。
- 现网只出现 9 个值（1, 30, 60, 90, 100, 120, 180, 240, 360）；**120 仅出现在 #121188，且它从未进入任何树**。没有 0 / 负数 / 大于 360 的值。
- `240` 与 `100` 只作根条件；`60/90/30/360` 只作 And 子叶；`180` 多为 And 子叶（18 次里 1 次根，即未选中 121068 的 #121066）；`1` 根/嵌套都有。
- **单位口径的说明**：`叶出现` = 某条 transition 的 Condition 树包含该 Wait（54 条 transition，每条恰好 1 个 Wait）；`在用` = 该 transition 至少被一个 TIAGeneralStrategy.TransitionList 引用；`孤儿` = 0 个策略引用该 transition；`选中` = 策略被 TIASkirmishList / TIASkirmishDescriptor 引用（`referenced_by_tias=True`）。一个 transition 可能被两个策略引用，所以下面另有 `(strategy, slot)` 口径（44 个出现 / 41 个选中）。

### 2.3 16 个实例总表

> EXPR 名是 `$/GFX/Everything/` 后的部分；EXPR 是导出名不是本地化文本。策略 id 的姓名见附录 C。`入边槽`：T=trans.Condition，C1/C2=And.Condition1/Condition2。

| id | Time | EXPR 名 | 入度 | 入边槽 | 叶出现 | 在用/孤儿 | 策略数 | 角色 |
|---:|---:|---|---:|---|---:|---:|---:|---|
| 120318 | 240 | condition_transition_Phase_1_attaque | 1 | T | 1 | 1/0 | 2 | root-only |
| 120449 | 240 | condition_transition_Phase_1_attaque_BvD | 1 | T | 1 | 1/0 | 1 | root-only |
| 120471 | 240 | condition_transition_Phase_1_Attaque_Terrestre_BvD | 1 | T | 1 | 1/0 | 1 | root-only |
| 120478 | 240 | condition_transition_Phase_1_attaque_CN | 1 | T | 1 | 1/0 | 1 | root-only |
| 120484 | 100 | condition_transition_Phase_1_attaque_2KW | 1 | T | 1 | 1/0 | 1 | root-only |
| 120582 | 180 | wait3min | **7** | C2×7 | **16** | 12/4 | **7** | nested-only |
| 120621 | 90 | condition_transition_timer_attaque_2KW | 1 | C1 | 1 | 1/0 | 1 | nested-only |
| 120634 | 60 | observation_tempo | **4** | C1×4 | 6 | 6/0 | 3 | nested-only |
| 120635 | 30 | timer_boucle_capture | 1 | C1 | 2 | 2/0 | 3 | nested-only |
| 120654 | 1 | ConditionWait1Sec | 1 | C1 | 4 | 3/1 | 1 | nested-only |
| 120909 | 60 | wait1min | **4** | C2×4 | **12** | 4/8 | 3 | nested-only |
| 120911 | 360 | wait6min | 1 | C2 | 3 | 2/1 | 1 | nested-only |
| 121058 | 180 | timer_boucle | 2 | C1 + T | 2 | 2/0 | 1 | root+nested |
| 121076 | 240 | condition_transition_Phase_1_Reco | 1 | T | 1 | 0/1 | 0 | root-only |
| 121188 | 120 | timer_120 | 1 | C1 | **0** | 0/0 | 0 | **never-in-tree** |
| 121283 | 1 | wait1sec | 2 | T×2 | 2 | 0/2 | 0 | root-only |

### 2.4 角色与覆盖

| 角色 | 对象 | id |
|---|---|---|
| 只作根 | 7 | 120318, 120449, 120471, 120478, 120484, 121076, 121283 |
| 根 + 嵌套 | 1 | 121058（根为 #121066、And.C1 为 #121067） |
| 只作嵌套（都在 And 下） | 7 | 120582, 120621, 120634, 120635, 120654, 120909, 120911 |
| 从未入树 | 1 | 121188（其父 And #121189 0 入边） |

- 作过根的 8 个对象（9 条根 transition）；作过嵌套的 8 个对象（45 条）。
- 出现在任一 transition 树里的对象 **15**；进入任一 TransitionList 的 **13**；被选中策略用的 **12**（列表见 §4.5）。
- **只**出现在孤儿 transition 的 Wait：**121076, 121283**；**只**被未选中策略使用的：**121058**；永不入树：**121188**。

---

## 3. `Time` 是什么：秒单位与计时门

### 3.1 秒的命名证据（强推）

| EXPR 名（$ /GFX/Everything/ 后） | Wait id | Time | 核对 |
|---|---:|---:|---|
| `wait3min` | 120582 | 180 | 3 分 = 180 秒 ✔ |
| `wait1min` | 120909 | 60 | 1 分 = 60 秒 ✔ |
| `wait6min` | 120911 | 360 | 6 分 = 360 秒 ✔ |
| `wait1sec` | 121283 | 1 | 1 秒 ✔ |
| `ConditionWait1Sec` | 120654 | 1 | 1 秒 ✔ |
| `timer_120` | 121188 | 120 | 数字 120，无单位词（吻合） |

- **带单位词的 5/5 全部与秒相符**，没有反例。若按毫秒，`wait3min` 会是 0.18 秒；若按分钟，会是 3 小时——都荒谬。**单位=秒：强推**。
- 这些名字只存在于 EXPR（导出名），不在本地化字符串；它们是命名线索，不是官方文档。
- 除表中的 `timer_120` 外，其余 10 个对象的名字没有单位词（`observation_tempo`=60、`timer_boucle_capture`=30、`timer_boucle`=180、`condition_transition_timer_attaque_2KW`=90、`condition_transition_Phase_1_attaque_2KW`=100、`condition_transition_Phase_1_attaque*`=240、`condition_transition_Phase_1_Reco`=240）。它们与上面的秒口径不冲突。
- 16/16 的 `Time` 是 **Int32 正整数**，1–360；没有 0/负数，也没有缺省样本。合法上界与边界行为未测（WAIT-T6）。

### 3.2 语义假设（都不是定论）

| # | 观察 | 假设 | 置信 |
|---|---|---|---|
| H1 | 名字 `waitNmin/sec` 与 5/5 数值吻合；字段名 `Time` 是 Int32 | 叶为真条件：**已等待 ≥ Time 秒**（累计时长门） | 强推（单位）；求值公式仍未知 |
| H2 | 9 条根 Wait 里 4 条是 AI Attack 的 240「Phase_1_attaque」，1 条是 AI Attack 100「2KW」；无 60/90/30/360 的根 | 根 Wait = 当前策略阶段的**总时长门**；And 内 Wait = 「等够 N 秒 且 条件 X」的复合门 | 推测 |
| H3 | 原版同时有 `And(Compare, Wait)` 与 `And(Wait, Compare)`；Wait 嵌在 And 的 C1 或 C2 | 计时可能从进入 Origine generator 起算（与兄弟条件无关），也可能从条件首次被求值起算；求值顺序/短路未知 | 不确定（WAIT-T2/T4） |
| H4 | 19/54 条含 Wait 的 transition 是自环（O==D）；`timer_boucle` / `timer_boucle_capture` 命名 | 自环 + Wait 是循环/节拍器：等够时间重新进入同一生成器、可能重置 GeneratorList；也可能计时器不随自环重置 | 推测（WAIT-T2/T3） |
| H5 | RTTI 有 `TSequenceConditionInstance_Wait`，无 `Instance_Compare/_Phase/_CmdInDeck` | Wait 在运行时是带状态的计时叶；是否 per-instance / per-team 未知 | 弱推测 |
| H6 | 按策略名：AI Attack 7/10、AI Defense Progressive 9/9、其它有名字 0/16；Wait 值按流派集中（240/100 vs 180/360/1） | Wait 是 AI Attack 与 AI Defense Progressive 两套主战策略专属的节奏器；其它流派故意不用 | 推测（相关，非因果） |
| H7 | 120582 {180} 被 7 个 And 父引用，跨 7 个策略；120634/120635 跨 3 策略；120318 跨 2 策略 | 原版把 Wait 当可复用「计时常量对象」；改字段前必须沿父链克隆 | 结构确定；复用意图推测 |

> 更完整的观察→假设→置信表见 JSON `semantic_hypotheses`（8 条）。

### 3.3 哪些不是它

- 它**不是** `TMacroActionDescriptor_Wait` 的 `Duration`（§6）。后者在 `GeneratorList` 中占一个「等待 N 秒」的宏动作条目，17 个对象、`GenerationType + Duration` 两字段；本类在 transition 条件树里，16 个对象、只有 `Time`。全库 0 条引用边连接这两个类；同一策略可以两者都有（#119927 就有条件 Wait #120582 和生成器 #120335 里的宏 Wait #120583）。
- 它**不是** 单位级 `TModuleSelectorCondition_*`（§6）；`rd_mod DATA_MODEL.md:236` 把 `_Compare/_Phase/_Wait` 说成模块选择条件是混名。
- 它**不是** `TCondition_WaitTime`（RTTI L11998，另一 IAStrat 运行时类）；也不是 Sequencing 的 `TWaitInSec / TWaitInFrames`。

---

## 4. 引用、共享与树级使用

### 4.1 直接入边：30 条，只有 3 个来源槽

对全库 385,812 条 ObjectReference 做递归扫描（List / MapList / Map 都展开）：

| 来源 (class.property) | 边数 | 不同 owner 对象 | 不同 Wait 目标 | Wait 目标 id |
|---|---:|---:|---:|---|
| `TIAGeneralStrategyTransition.Condition` | **9** | 9 个 transition | 8 | 120318, 120449, 120471, 120478, 120484, 121058, 121076, 121283 |
| `TSequenceCondition_And.Condition1` | **9** | 9 个 And | 6 | 120621, 120634, 120635, 120654, 121058, 121188 |
| `TSequenceCondition_And.Condition2` | **12** | 12 个 And | 3 | 120582, 120909, 120911 |
| **合计** | **30** | **30** | **16** | |

- 30 个 owner 全部互不相同（9 + 21）；**16/16 个 Wait 都至少有 1 条入边**（没有 0 入边对象）。
- 对象级直接入度：**1×11、2×2（121058, 121283）、4×2（120634, 120909）、7×1（120582）**。
- **0 条出引用**；全库没有其它 class/property 指向本类。
- 9 个 transition owner：119958, 120078, 120095, 120098, 120101, 121066, 121077, 121298, 121328（其中 121283 被 121298 与 121328 两条 transition 共用）。
- 21 个 And owner：120332, 120380, 120420, 120464, 120486, 120493, 120494, 120512, 120529, 120530, 120531, 120671, 120672, 120677, 120680, 120681, 121060, 121189, 121285, 121306, 121308（#121189 对 #121188，未进入树；其余 20 个的父链使用见附录 B）。

### 4.2 条件树里的 54 次叶出现

遍历 260 条 transition 的 Condition 树：

| 范围 | 含 Wait 的 transition | Wait 叶出现 | 根 | 嵌套（C1 / C2 / C1.C2） |
|---|---:|---:|---:|---|
| 全部 260 | **54**（20.8%） | **54**（每条恰好 1 个） | **9** | **45**（14 / 10 / 21） |
| 在用 210 | 37（17.6%） | 37 | 6 | 31 |
| 孤儿 50 | 17（34.0%） | 17 | 3 | 14 |
| 被 TIAS 选中策略的 transition（去重） | 35 | 35 | 5 | 30 |

- **Wait 永远不会与另一个 Wait 同树**：54 条含 Wait 的 transition 每条叶数=1（直方图 {1:54}）；没有一条 transition 有 2 个 Wait。
- 路径只有 4 种：`ROOT` 9、`Condition1` 14、`Condition2` 10、`Condition1.Condition2` 21。**没有 depth≥3、没有 Or/Not 下的 Wait**。所有含 Wait 的树根只能是 `TSequenceCondition_Wait`（9）或 `TSequenceCondition_And`（45）。
- 9 条根 Wait transition：119958, 120078, 120095, 120098, 120101, 121066, 121077, 121298, 121328（**全非自环**；8 个不同 Wait 对象）。另 45 条为 And 树内的 Wait。
- 9 条根里：6 在用的 = 5 条选中策略（全 AI Attack：#119958/#120078/#120095/#120098/#120101）+ 121066（未选中 121068）；孤儿 3 条（121077/121298/121328）。
- Wait 叶在全部 346 个叶出现里占 54（15.6%）；在 271 个在用树叶出现里占 37（13.7%）。
- 54 条含 Wait 的 transition、54 次叶出现、54 条不同 transition——因为每条恰好 1 个 Wait；`54 = 37 在用 + 17 孤儿`。

### 4.3 共享：直接入度会低估影响面（叶出现 / 策略）

| Wait | Time | 直接入度 | 叶出现 | 在用 / 孤儿 | transition 数 | 策略数 | 路径（次数） | 自环叶出现 |
|---|---:|---:|---:|---|---:|---:|---|---:|
| **120582** | 180 | **7** | **16** | 12 / 4 | 16 | **7** | C2×10, C1.C2×6 | 7 |
| **120909** | 60 | **4** | **12** | 4 / 8 | 12 | 3 | C1.C2×12 | 4 |
| **120634** | 60 | **4** | **6** | 6 / 0 | 6 | 3 | C1×6 | 1 |
| **120654** | 1 | 1 | **4** | 3 / 1 | 4 | 1 | C1×4 | 3 |
| **120911** | 360 | 1 | **3** | 2 / 1 | 3 | 1 | C1.C2×3 | 1 |
| **120635** | 30 | 1 | **2** | 2 / 0 | 2 | **3** | C1×2 | 1 |
| **121058** | 180 | 2 | 2 | 2 / 0 | 2 | 1（未选中） | C1×1, ROOT×1 | 1 |
| **121283** | 1 | 2 | 2 | 0 / 2 | 2 | 0 | ROOT×2 | 0 |
| **120318** | 240 | 1 | 1 | 1 / 0 | 1 | **2** | ROOT×1 | 0 |

> 其余 7 个对象（120449、120471、120478、120484、120621、121076、121188）的直接入度都是 1；除 #121188 叶出现为 0 外，其余各 1 次（120621 走 C1；120449/120471/120478/120484/121076 走 ROOT）。完整字段与策略 slot 见 JSON `sharing_top` / `instances`。

**为什么入度 1 也能放大到 4 条 / 3 个策略**：Wait 的父 And 自身被多个 transition 共享。

- **120582 的 7 个 And 父**：120332（[119965, 119966]）、120380（[120007, 120008]）、120420（[120049, 120050]）、120464（[120085, 120086]）各 2 条；120672（[120293, 120295, 121315]）、120681（[120308, 120310, 121290]）各 3 条；121306（[121321, 121322]）2 条（孤儿）。总共 16 条。
- **120909 的 4 个 And 父**：120671（[120292, 120294, 121318]）、120680（[120307, 120309, 121292]）、121285（[121289, 121291, 121293]）、121308（[121314, 121317, 121319]）各 3 条 → 12 条。
- **120634 的 4 个 And 父**：120493（[120105]）、120529（[120278, 120289]）、120530（[120279]）、120531（[120280, 120288]）→ 6 条。
- **120654** 只有 1 个 And 父 120512，但 120512 被 4 条 transition 共用（[120265, 120266, 120274, 121069]）→ 4 条（3 在用 + 1 孤儿）。
- **120635** 的 And 父 120494 被 [120106, 120285] 共用；#120106 又同时被 119946/119947 引用 → 2 条过渡但 3 个策略。
- **120911** 的 And 父 120677 被 [120302, 120304, 121316] 共用 → 3 条（2 在用 + 1 孤儿）。
- **121058** 有 2 个直接父（And #121060 与 transition #121066）→ 2 条。
- **120318** 的 1 个 transition（#119958）被 119926 与 121070 两个策略共用 → 策略数 2。

**被两个策略列表共用的含 Wait transition（7 条）**

| transition | Wait | Time | 策略（slot） |
|---|---:|---:|---|
| 119958 | 120318 | 240 | 119926 AI Attack（slot 1）、121070 ∅hash（slot 1；不可达） |
| 120105 | 120634 | 60 | 119946 AI Attack（slot 1）、119947 AI Attack（slot 1） |
| 120106 | 120635 | 30 | 119946 AI Attack（slot 2）、119947 AI Attack（slot 2） |
| 120307 | 120909 | 60 | 119954 / 119955 AI Defense Progressive（slot 1） |
| 120308 | 120582 | 180 | 119954 / 119955（slot 2） |
| 120309 | 120909 | 60 | 119954 / 119955（slot 3） |
| 120310 | 120582 | 180 | 119954 / 119955（slot 4） |

### 4.4 含 Wait 的条件模式（54 次，归一化 `Wait(N)`）

| 出现 | 条件表达式（`Compare` 字段按原值；`∅`=缺省） | Wait id / Time | 路径 | 策略数 |
|---:|---|---|---|---:|
| **10** | `And(CMP(v1=[9], v2=∅, op=3, mul=1.0, add2=2.0), Wait(N))` | 120582 / 180 | C2 | 4 |
| **9** | `And(And(CMP(v1=[9], v2=∅, op=3, mul=1.0, add2=2.0), Wait(N)), CMP(v1=[2], v2=∅, op=3, mul=1.0, add2=350.0))` | 120582/180, 120911/360 | C1.C2 | 4 |
| **9** | `Wait(N)`（根） | 120318/120449/120471/120478/120484/121058/121076/121283；根出现 Time 240×5、100×1、180×1、1×2（121283 两条） | ROOT | 7（含未选中） |
| **6** | `And(And(CMP(v1=[5], v2=[6], op=2, mul=0.8999999761581421), Wait(N)), CMP(v1=[2], v2=∅, op=3, mul=1.0, add2=700.0))` | 120909 / 60 | C1.C2 | 3 |
| **6** | `And(And(CMP(v1=[6], v2=[5], op=2, mul=1.2000000476837158), Wait(N)), CMP(v1=[2], v2=∅, op=3, mul=1.0, add2=700.0))` | 120909 / 60 | C1.C2 | 0（全孤儿） |
| **4** | `And(Wait(N), CMP(v1=[2], v2=∅, op=4, mul=1.0, add2=200.0))` | 120654 / 1 | C1 | 1 |
| **2** | `And(Wait(N), And(And(CMP(v1=[2], v2=∅, op=4, mul=1.0, add2=300.0), CMP(v1=[10], v2=∅, op=4, mul=1.0)), CmdInDeck))` | 120635 / 30 | C1 | 3 |
| **2** | `And(Wait(N), CMP(v1=[2], v2=∅, op=3, mul=1.0, add2=500.0))` | 120621/90, 120634/60 | C1 | 2 |
| **2** | `And(Wait(N), CMP(v1=[5], v2=[6], op=4, mul=1.2000000476837158))` | 120634 / 60 | C1 | 1 |
| **2** | `And(Wait(N), CMP(v1=[5], v2=[6], op=5, mul=0.8999999761581421))` | 120634 / 60 | C1 | 1 |
| **1** | `And(Wait(N), CMP(v1=[10], v2=∅, op=4, mul=1.0))` | 120634 / 60 | C1 | 1 |
| **1** | `And(Wait(N), CMP(v1=[2], v2=∅, op=4, mul=1.0, add2=600.0))` | 121058 / 180 | C1 | 1（未选中） |

合计 54；完整归一化文本与 transition id 列表见 JSON `patterns`。**解释约束**：`op` 的数字只是字段值，不是「< / >」的官方定义（见 Compare 深档）；这里只说明「Wait 与什么字段共现」，不把比较结果当真。

### 4.5 策略分布：19 个策略含 Wait（17 个被选中）

| 口径 | 数量 |
|---|---:|
| 全部 TIAGeneralStrategy | 41（40 个有 TransitionList；#120254 无） |
| 含 Wait transition 的策略 | **19**（46.3%） |
| 其中 `referenced_by_tias=True`（被 TIASkirmishList/Descriptor 选中） | **17**（19 个里 17 个；30 个选中策略里 56.7%） |
| 含 Wait 的 (strategy, TransitionList slot) 出现 | **44**（41 在选中策略，3 在未选中：121068×2 + 121070×1） |
| 去重 transition 出现 | 54（37 在用 = 35 选中策略 + 2 仅未选中；17 孤儿） |

按策略名（19 个含 Wait 的）：

- **AI Attack（10 个中有 7 个）**：119926（240 根）、119941（240 根）、119943（240 根）、119944（240 根）、119945（100 根 + 90 自环）、119946（60 + 30）、119947（60 + 30）。未用的 3 个：119931、119936、119949。
- **AI Defense Progressive（9 个全部用）**：119927 / 119932 / 119937 / 119942（180）、119950（1，首条）、119952 / 119954 / 119955（60 + 180）、119953（360）。
- **未解析 hash（3 个）**：119951（选中；60 + 30）、121068（未选中；180，root+nested）、121070（未选中；240 根，不可达）。
- **其它有名字的 16 个策略 0 个用 Wait**：AI Defense Ultime×3、AI Rush×3、AI alamo×3、AI Defense×2、Neutral AI、Turtle AI、AI Tuto 1/2/3。
- 所有被选中的**根 Wait** transition（5 条）都在 AI Attack；被选中的嵌套 Wait 30 条分布在 AI Attack 与 Defense Progressive。每个策略的 Wait 值/transition 列表见附录 C。

### 4.6 9 条根 Wait transition

| transition | Wait | Time | EXPR 名 | 策略（选中?） | Origine → Destination 的宏动作序列 | 状态 |
|---|---:|---:|---|---|---|---|
| 119958 | 120318 | 240 | condition_transition_Phase_1_attaque | 119926 AI Attack（是）+121070（否） | `Capture,Attack,AirStrike,Supply` → `Capture,Attack,Supply,AirStrike,Capture` | 119926 可达；121070 不可达 |
| 120078 | 120449 | 240 | condition_transition_Phase_1_attaque_BvD | 119941 AI Attack（是） | 同上 | 在用 |
| 120095 | 120471 | 240 | condition_transition_Phase_1_Attaque_Terrestre_BvD | 119943 AI Attack（是） | `Capture,Attack,Supply,AirStrike` → `Capture,Attack,Supply,AirStrike,Capture` | 在用 |
| 120098 | 120478 | 240 | condition_transition_Phase_1_attaque_CN | 119944 AI Attack（是） | `Capture,Attack,AirStrike,Supply` → `Capture,Attack,Supply,AirStrike,Capture` | 在用 |
| 120101 | 120484 | 100 | condition_transition_Phase_1_attaque_2KW | 119945 AI Attack（是） | `AirStrike,Capture,AirStrike,Attack,Capture,Supply` → `AirStrike,Capture,Attack,Supply,AirStrike,Attack,Attack,Attack` | 在用 |
| 121066 | 121058 | 180 | timer_boucle | 121068 ∅hash（否） | `Defense,Capture,Supply,AirStrike,Capture,Capture,Capture,Defense,AirStrike` → `Attack,Defense,Capture,Supply,Capture,AirStrike,AirStrike,AirStrike` | 在用（未选中策略） |
| 121077 | 121076 | 240 | condition_transition_Phase_1_Reco | — | `Capture,Attack,Reco,AirStrike,Supply` → `Capture,Attack,Reco,Supply,AirStrike,Capture` | 孤儿 |
| 121298 | 121283 | 1 | wait1sec | — | `Defense,Capture,Capture,AirStrike,Defense` → `Defense,Capture,Defense,Capture,AirStrike` | 孤儿 |
| 121328 | 121283 | 1 | wait1sec | — | `Defense,Capture,Capture,AirStrike,Defense` → `Defense,Capture,AirStrike` | 孤儿 |

**读法（推测）**：AI Attack 的 2 条 transition 策略（#119926/#119941/#119943/#119944）在 `Phase(2)` 入场后才把 FirstGenerator 切到第一个生成器，再用根 Wait(240) 在 240 秒后切到「下一段」；#119945 是 100 秒的 2KW 变体，之后还有 90 秒自环。根 Wait 只出现在这种「阶段末尾/阶段门」。这与 EXPR 名 `Phase_1_attaque` 的语境相符，但引擎实际如何计 240 秒未测。

### 4.7 异常、孤儿与死对象

- **17 条 0 入边 transition 含 Wait**（各 1 次叶出现）：121069, 121077, 121289, 121290, 121291, 121292, 121293, 121298, 121314, 121315, 121316, 121317, 121318, 121319, 121321, 121322, 121328。其中 3 条根是 Wait（121077→121076 240；121298/121328→121283 1）；其余 14 条为 And 下的嵌套。
- **若按 Origine 门控，另有 3 条在列表内的 Wait 边不可达**：119932 slot 6 **#120008**（Wait 120582）、119937 slot 6 **#120050**（120582）、未选中 121070 slot 1 **#119958**（120318）。最后一条在 119926 里可达（同一 transition 被两个策略列表共用）。这是沿用 `TIAGeneralStrategyTransition` 深档的「Origine 可能是硬门控」假设：它未实测，若 Origine 不是门控，这 3 条仍可能触发。
- **#121188 {120, 'timer_120'}**：唯一 0 叶出现的 Wait，只被 `And #121189.Condition1` 引用；#121189 **0 入边**（不在任何 transition 树）。#121189 与在用 `#120494` 同构（都有一条 `Condition2 #120533`），只是 Wait 值不同（#120494 用 #120635 {30}；#121189 用 #121188 {120}）。是重复模板/废弃分支未知。Time=120 只出现在这里。
- **#121076 {240, 'condition_transition_Phase_1_Reco'}**：只在孤儿 transition #121077（O #121072 `Capture,Attack,Reco,AirStrike,Supply` → D #121073 `Capture,Attack,Reco,Supply,AirStrike,Capture`）里；它对应一个带 `Reco` 宏的缺失策略分支。
- **#121283 {1, 'wait1sec'}**：被两条孤儿 transition #121298（O #121282→D #121281）与 #121328（O #121305→D #120549）共享；0 策略。
- **#121058 {180, 'timer_boucle'}**：只被未选中策略 #121068 引用；同时是根（#121066）与 And.C1（#121067）。
- **#120318 {240}**：被 119926（AI Attack）与 121070（未选中；列表相同但 FirstGenerator #121071，两跳都不在边 Origine）共用；在 121070 里不可达。
- **同名值重复**：240 是 5 个独立对象（120318, 120449, 120471, 120478, 121076），180 是 2 个（120582, 121058），60 是 2 个（120634, 120909），1 是 2 个（120654, 121283）——**同值不共享**。
- **自环**：19/54 次 Wait 叶出现的 transition 是 Origine==Destination（19 条不同 transition；在用 15、孤儿 4；按 Time：1×3、30×1、60×5、90×1、180×8、360×1；无 100/240）。自环的 Wait 是否「重新计时」是实现层问题（WAIT-T2/T3）。

---

## 5. 怎么用 / 怎么改

### 5.1 定位与步骤

1. **不要从 `/unit` 找**：本类不在单位 BFS；`data/editor/project.json` 里也没有。用表编辑器 / NDF 对象层：
   `TIAGeneralStrategy（41 个）→ TransitionList → TIAGeneralStrategyTransition → Condition`。
   - Condition 直接是 Wait → 根 Wait（9 条；如 #120318/#120449/#120484）。
   - Condition 是 And → 向下看 `Condition1` / `Condition2`；原版 Wait 只出现在 `Condition1`、`Condition2` 或 `Condition1.Condition2`。
2. **选模板**（见 §5.2）。不要拿 #121188（0 树）、#121076/#121283（只孤儿）、#121058（只未选中 121068）当「会生效」的模板；它们可作字段参考，不是活跃行为样本。
3. **整条路径克隆**：
   - 克隆 `TIAGeneralStrategyTransition` →（若 Wait 在 And 下）沿路径克隆每个 And → 克隆 Wait；
   - 若 transition 被多个策略共用（§4.3 的 7 条表），还要克隆 strategy / 它的 TransitionList（否则另一个策略也变）；
   - 若 Wait 被多个父对象共用（§4.3 的 sharing_top），克隆所有父链；只克隆 Wait 而不重指父对象等于没改；只克隆父 And 而不克隆 Wait 仍改到共享 Wait。最稳：从 `TIAGeneralStrategy` 克隆到 Wait 的整条路径并逐步重指。
4. **写 `Time`**：Int32 正整数（秒）。原版值：1, 30, 60, 90, 100, 120, 180, 240, 360。按语境选值（见 §5.2）。不要写毫秒/分钟/浮点/负数/0（边界未测，WAIT-T6）。
5. **组合**：原版只出现「Wait 单独作 Condition 根」或「Wait 作 And 的 Condition1/2」。没有 Or/Not 下的 Wait，没有 depth≥3。要「等 N 秒 且条件 X」，选一个已有 And 模板（如 #120332/#120545）并保持 Time 在对应槽；不要给 Wait 强塞 ObjectReference 或子条件（它没有这些字段）。
6. **验证**：重算直接入边 / 叶出现 / 在用 transition / TIAS 选中策略；确认至少一条被选中策略的 transition 从 FirstGenerator 可达（不是孤儿、不是不可达边）；确认旧 id 未变、新 id 生效；再按 §11 做游戏对照（本子 Agent 不启动游戏）。

### 5.2 模板速查

| 用途 | 参考对象 / 路径 | 结构 | Time | 备注 |
|---|---|---|---:|---|
| AI Attack 根阶段计时 | #120449（#120078，AI Attack 119941）+ #120448→#120450 | Wait 单根 | 240 | 独立（不共享）；首选根模板 |
| AI Attack 根 2KW | #120484（#120101，119945） | Wait 单根 | 100 | 后接 90 秒自环（#120621） |
| Defense Progressive 简单 And | #120582 @ #120332（#119965/#119966，119927） | `And(Compare#120581, Wait)` | 180 | 最热共享（7 父/16 transition/7 策略） |
| Defense Progressive 两层 And | #120582 @ #120672（#120293 等）或 #120909 @ #120671 | `And(And(Compare,Wait),Compare)` | 180 / 60 | 60 的是 wait1min（120909） |
| AI Attack 自环节拍 | #120634 @ #120493（#120105，119946/119947） | `And(Wait, Compare#120496)` | 60 | observation_tempo；自环 O=D=120492 |
| AI Attack 30 秒带 CmdInDeck | #120635 @ #120494（#120106/#120285） | `And(Wait, And(And(CMP,CMP),CmdInDeck))` | 30 | timer_boucle_capture |
| 首条 1 秒去抖 / 首条时间门 | #120654 @ #120512（#120265，119950） | `And(Wait, Compare#120655)` | 1 | ConditionWait1Sec；在 slot 0 |
| Defense Progressive 6 分钟 | #120911 @ #120677（#120302/#120304，119953） | 两层 And | 360 | wait6min |
| AI Attack 90 秒自环 | #120621 @ #120486（#120102，119945） | `And(Wait, Compare#120496)` | 90 | 自环（O=D=120485） |
| 未选中/孤儿参考 | #121058（121068；root+And）；#121076（121077）；#121283（121298/121328） | — | 180 / 240 / 1 | 不保证生效，仅字段参考 |

### 5.3 共享与克隆检查清单

- 先查 `sharing_top`（16 个对象的入度/叶出现/策略）。最大：**120582**（7 个 And 父、16 条 transition、7 个策略、12 在用）、**120909**（4 / 12 / 3 / 4）、**120634**（4 / 6 / 3 / 6）、**120654**（1 / 4 / 1 / 3）。
- 查父 And 的复用（附录 B）：如 #120512 一个 And 就用于 [120265,120266,120274,121069]，#120494 用于 [120106,120285]。
- 查 transition 被两个策略共用（§4.3 的 7 条）：119958、120105、120106、120307–120310。
- **只改克隆**：克隆后逐个 `add_ref` 重指关系：strategy TransitionList slot → 新 transition；transition.Condition → 新 And（或新 Wait）；And.Condition1/2 → 新 And/Wait。最后检查旧对象入边/值未动、新对象入边正确。
- 值相同不是共享（240×5 等），别按 Time 值相同去改一个就以为改了全部；共享只按同一个 id。

### 5.4 常见改法示例（全部要先克隆）

- 「把 AI Attack 的 240 秒阶段计时改短」：克隆 #119941 的 strategy + #120077/#120078 + #120449（或 #119943/#120095/#120471 等独立链）→ Time=30/60；不要原地改 #119958（还连着 121070）。
- 「让 Defense Progressive 的 180 秒换守更频繁」：克隆 #119927 的 strategy + #119965/#119966 → 新 And #120332 → 新 Compare #120581 与 新 Wait #120582 → Time=60。别直接改 #120582（7 个策略都会变）。
- 「在 AI Attack 自环加长时间节拍」：克隆 #119946（或 119947）的 strategy + #120105/#120106 + #120493/#120494 + #120634/#120635 → Time 60→30、30→10 等。
- 「做 Defense Progressive 的 1 秒去抖」：克隆 #119950 → #120265 + #120512 + #120654 + #120655；或只调 #120654.Time（但会影响 119950 所有三条含 Wait 的 transition + 孤儿 121069）。
- 「保留条件、只改等待」：别碰 Compare（枚举语义未证，见 Compare 深档）；只改 Wait.Time 或换成同结构模板。

---

## 6. 容易混淆的邻居（一表看清）

| 类 / 名字 | 对象 / 位置 | 字段 | 与本类关系 |
|---|---|---|---|
| **`TSequenceCondition_Wait`** | **16**；transition 条件树 | **Time:Int32** | 本档 |
| `TMacroActionDescriptor_Wait` | 17；`TSequenceGeneratorDescriptor_Wargame.GeneratorList`（70 槽/50 生成器） | GenerationType:Int32, Duration:UInt32 | **不是**；0 引用边、无共享字段。Duration 是宏动作延时（秒，命名强推）；本类 Time 是条件阈值。见其深档（batch19） |
| `TModuleSelectorCondition_AND/_OR/_ParamEquals_*` | 6；单位 `TModuleSelectorFilter.Condition` | 各自条件字段；**无 Wait** | 不是；单位级模块选择器（T-34 BFS 里的那 6 个）。`rd_mod DATA_MODEL.md:236` 的 `_Compare/_Phase/_Wait` 是混名 |
| `TCondition_WaitTime` | RTTI L11998（IAStrat） | 未知；NDF 375 类无同名 | 不是；另一族 IAStrat 运行时条件（未解析） |
| `TWaitInSec` / `TWaitInFrames` | RTTI（Sequencing） | — | 不是；动作/特效时序等待 |
| `TSequenceCondition_Phase` | 38；同族叶；全=2；38/38 只作根 | PhaseType:Int32 | 同树兄弟；无引用边；常与 Wait 前后相邻（Phase 入场 → Wait 计时） |
| `TSequenceCondition_Compare` | 103；同族叶；0 出引用 | 6 个字段 | 同树兄弟；和 Wait 最常一起当 And 的两个孩子（§4.4） |
| `TSequenceCondition_And` | 34；内部节点 | Condition1/2:ObjectReference | 本类的 21 个直接父（21 条边） |
| `TSequenceCondition_Or` / `_Not` | 1 / 2 | Condition1/2 / Condition | 同族内部节点；原版 0 条指向 Wait |
| `TSequenceCondition_CmdInDeck` | 1（#120665，无属性） | — | 同族叶；和 Wait 共处 #120494 的深层 And，不是父节点 |

---

## 7. 语义假设（推测，供实验排序）

> 全部未实测；下面的「置信」只是对静态证据的评估，不是官方语义。

1. **H1 — Time=秒级累计时间门**（强推单位、推测语义）：到 `Time` 秒后此叶为真。若 `Time=0` 立即为真、`Time=3600` 约 1 小时后为真 → 支持。
2. **H2 — 根 Wait 是阶段总时长门，And 内 Wait 是复合门**（推测）：根 Wait 5 条选中用法都是 AI Attack 的阶段计时；180 秒 `wait3min` 常与 Compare 合取。
3. **H3 — 起算点**（不确定）：候选：进入 orig generator 时 / Condition 实例创建时 / 首次求值 / Compare 先为真时。原版两种书写顺序都有（`And(Compare,Wait)`、`And(Wait,Compare)`），所以不能靠顺序推。
4. **H4 — 自环重置**（推测）：19 条自环 transition 的 Wait 如果按状态进入重置，就会形成周期节拍（`timer_boucle` / `timer_boucle_capture`）。若不重置，则是「只触发一次」的 loop。
5. **H5 — 独立实例状态**（弱推测）：RTTI 的 `TSequenceConditionInstance_Wait` 表明可能有 per-instance 计时器；是否 per-team、per-strategy、共享 clock 未知。
6. **H6 — 策略流派专属**（推测）：Attack 用 240/100/60/90/30；Defense Progressive 全用 180/60/360/1；其它有名字策略不用。
7. **H7 — 可复用计时常量**（结构=确定，意图=推测）：#120582 被 7 个 And 父复用、跨 7 个策略；#120909 4 父 / 3 策略；同值另一对象互不共享。
8. **H8 — 与宏 Wait 独立**（弱推测）：同一策略 #119927 同时有条件 Wait #120582 与宏 Wait #120583，但 0 引用边；是否为同一时间源/同一时钟未测（WAIT-T7）。

---

## 8. 坑（pitfalls）

1. **别和 `TMacroActionDescriptor_Wait` 混**：后者 17 个对象、字段 `GenerationType` + `Duration`、挂在 GeneratorList（70 槽 / 50 生成器）；本类 16 个对象、只有 `Time`、挂在 transition 条件树。0 引用边、0 共享字段；不要把 `Duration` 写进本类，也不要把 Wait 塞进 GeneratorList。
2. **别和单位模块选择器条件混**：本库 `TModuleSelectorCondition_*` 只有 AND/OR/ParamEquals_Boolean/ParamEquals_Integer（6 个）；`TModuleSelectorFilter.Condition` 从未指向本类。`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:236` 把 `_Compare/_Phase/_Wait` 说成模块选择条件是混名。T-34 BFS 里的 6 个 selector condition 是另一个家族。
3. **同一个 Time 值 ≠ 同一个对象**：16 个对象只有 9 个 `Time` 值（240×5、180/60/1 各 2）；共享以同一个 id 被多个父对象引用为准。改 #120582 不会影响同为 180 的 #121058；改 #120449 不会影响同为 240 的 #120318/#120471/#120478。
4. **直接入度低估影响面**：120582 直接 7 条 → 16 条 transition / 7 个策略 / 12 条在用；120909 4 → 12 / 3 / 4；120634 4 → 6 / 3 / 6；120654 1 → 4 条 transition；120635 1 → 2 条但 3 个策略；120318 1 → 1 条但 2 个策略。用「叶出现 / 在用 transition / 策略数」估影响半径。
5. **共享 Wait 必须连父链克隆**：120582 有 7 个 And 父（120332/120380/120420/120464 各 2 条；120672/120681 各 3 条；121306 2 条孤儿），120909 4 个（120671/120680/121285/121308 各 3 条），120634 4 个。只克隆 Wait 不重指父对象 = 没改；只克隆父 And 不克隆 Wait = 仍改原 Wait。最稳：从 TIAGeneralStrategy 克隆到 Wait 整条路径。
6. **transition 也可能被两个策略共用**：#119958 → 119926 + 121070；#120105/#120106 → 119946 + 119947；#120307–120310 → 119954 + 119955。只想改一个策略时先克隆 strategy（含 TransitionList）或至少克隆 transition。
7. **原版只在根 / And 下，且最多两层**：路径只有 `ROOT` 9、`Condition1` 14、`Condition2` 10、`Condition1.Condition2` 21；Or/Not 下 0、depth≥3 的 0。不要假定 Or/Not 能放 Wait 或能工作（WAIT-T9）。
8. **根 Wait 的 Time 只有 240/100（选中，全 AI Attack）、180（仅未选中 121068）、1（仅孤儿）**；60/90/30/360 从没作根。把 60 做根或把 240 塞进 And 都没原版样例。
9. **按 Origine 门控会漏掉可达性**：**3** 条在列表内、含 Wait 的边不可达（#120008、#120050、#119958@121070）。#120008/#120050 在选中策略里也排在列表里但不可达（若 Origine 是硬门控）；别只看「在 TransitionList 里」。
10. **孤儿/死对象**：17 条 0 入边 transition 含 Wait；只孤儿 Wait = 121076, 121283；只未选中策略 = 121058；从不入树 = 121188（只被 0 入边 And 121189 引用，Time 120 唯一）。别用它们的内容推断活跃行为，也别擅自补引用「修好」。
11. **Time 的单位是秒（强推）但无官方文档/实测**：5 个带单位名字 5/5 对得上（`wait3min=180` 等）；不要写分钟/毫秒/Tick。现网只有 1–360 的正整数；0/负数/超界/缺省未测（WAIT-T6）。
12. **Time 是 Int32（pid 1858；全库唯一叫 Time 的属性声明），不是 Float32 / 枚举 / Duration**。16/16 恰好 1 条属性、全部填满。
13. **自环**：19/54 条含 Wait 的 transition 是自环（19 条不同 transition；15 在用 / 4 孤儿）；Time 1/30/60/90/180/360 都有。是否重置/周期未知（WAIT-T2/T3）；不要默认它只触发一次或一定重置。
14. **全部 16 个 top 且 16/16 有 EXPR 名**：top 是 TOPO 导出标志，不是「被策略选中/可达」；EXPR 名不是本地化文案，不能当官方语义说明（唯一较硬的用途是单位验证）。
15. **不在单位链**：T-34-85M BFS 295 对象 0 命中；`data/editor/project.json` 0 条。只能从表编辑器/直接 NDF 的 TIAGeneralStrategy→TransitionList→transition→Condition（→And→Condition1/2）进入，`/unit` 看不到。
16. **不要从字段存在推出公式**：起算点/重置/求值频率/是否受暂停、游戏速度、难度影响/是否 per-team——全未证。RTTI 有 `TSequenceConditionInstance_Wait` 只说明可能有计时状态。

---

## 9. 证据（证据清单）

1. **只读解析** `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65…9DC2C8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN）：`classes[338]=='TSequenceCondition_Wait'`，16 个对象（120318–121283）；16/16 `top`；`schema_reference.json:28029–28048` objects=16 / props=1（Time Int32 used 16 fill 1.0 samples 240,100,180）。
2. **属性**：class index 338；`Time` prop id **1858**；全 1,996 条属性声明里只有这一条 name=`Time`（只属本类）。16/16 恰好 1 条属性，NDF 类型码 2=**Int32**，全部正整数（无 0/负数/浮点/缺省）。7 个 TSequenceCondition_* 中对象数第 4（Compare 103、Phase 38、And 34、Wait 16、Not 2、Or 1、CmdInDeck 1；合计 195）；375 类中第 120。
3. **分布**：对象级 240×5、180×2、60×2、1×2，100/90/30/360/120 各 1（和 2,382，均值 148.875，中位 150）。叶出现级 60×18、180×18、1×6、240×5、360×3、30×2、100×1、90×1（总 54，和 6,856，均值 126.963，中位 95）；在用 37 次（均值 136.568）；选中 35 次（和 4,693，均值 134.086）。120 只在 121188，0 叶出现。
4. **EXPR 名 16/16**（$/GFX/Everything/ 后）：120318=condition_transition_Phase_1_attaque(240)；120449=…_BvD(240)；120471=…_Attaque_Terrestre_BvD(240)；120478=…_attaque_CN(240)；120484=…_attaque_2KW(100)；120582=wait3min(180)；120621=condition_transition_timer_attaque_2KW(90)；120634=observation_tempo(60)；120635=timer_boucle_capture(30)；120654=ConditionWait1Sec(1)；120909=wait1min(60)；120911=wait6min(360)；121058=timer_boucle(180)；121076=condition_transition_Phase_1_Reco(240)；121188=timer_120(120)；121283=wait1sec(1)。
5. **直接入边**：全库 385,812 条 ObjectReference 扫描，指向本类 30 条 = Transition.Condition 9 + And.Condition1 9 + And.Condition2 12；**30 个不同 owner**（9 transition + 21 And）；16/16 个 Wait 有入边；**0 出边**。直接入度 1×11、2×2、4×2、7×1；没有其它 class/property 指向本类。
6. **树遍历**：260 条 transition 的树里 54 条含 Wait（每条恰好 1 个）= 54 叶出现；9 根 / 45 嵌套；路径 Condition1 14、Condition2 10、Condition1.Condition2 21；无 Or/Not、无 depth≥3。树根只有 Wait（9）或 And（45）。54/346 叶出现 = 15.6%；在用 37/271 = 13.7%。
7. **策略**：19 个策略含 Wait（17 个被 TIAS 选中；2 个未选中 121068/121070）；44 个 (strategy, slot) 出现（41 选中，3 未选中）。按名字：AI Attack 7/10、AI Defense Progressive 9/9、其他有名字 0/16、未解析 hash 3/6。选中策略的根 Wait transitions 5 条全为 AI Attack（240×4 + 100×1）。
8. **共享**：120582 入度 7 / 叶 16 / 7 策略 / 12 在用；120909 4/12/3/4；120634 4/6/3/6；120654 1/4/1/3；120911 1/3/1/2；120635 1/2/3/2；121058 2/2/1/2（未选中）；120318 1/1/2；120582 的 7 个 And 父为 120332、120380、120420、120464、120672、120681、121306。
9. **对象状态**：root-only 7、root+nested 1（121058）、nested-only 7、never-in-tree 1（121188）；any tree 15、any StrategyList 13、selected strategy 12。只孤儿：121076、121283；只未选中：121058；从不入树：121188。
10. **孤儿/不可达**：17 条 0 入边 transition 含 Wait（121069,121077,121289–121293,121298,121314–121319,121321,121322,121328）；按 Origine 门控 3 条不可达 (#120008@119932 slot6、#120050@119937 slot6、#119958@121070 slot1；最后一条在 119926 可达)。121070 与 119926 的 TransitionList 相同（[119957,119958]）但 FirstGenerator=121071。
11. **自环**：54 条含 Wait 的 transition 里 19 条 O==D（19 条不同；在用 15、孤儿 4）；按 Time：1×3、30×1、60×5、90×1、180×8、360×1；100/240 无。
12. **单位链**：T-34-85M #19914 BFS 295 个对象 0 个 TSequenceCondition_* / 0 个 TIAGeneralStrategy；BFS 里 6 个 TModuleSelectorCondition_* 是另一族；`data/editor/project.json` 0 条。
13. **RTTI**：`re_rtti.txt` L12152 `TSequenceConditionInstance_Wait`、L12154 `TSequenceCondition_Wait`、L12140–12154 Instance_And/Not/Or/Wait；L12054 Descriptor、L12055 Compare、L12057 Phase；L12108–12109 TSequenceConditionValues traits；L12118–12121 refptr<TSequenceConditionDescriptor>；L11998 TCondition_WaitTime（另一族）。
14. **EXE 只读字符串**：`WarGame3.exe.orig` 0x15f621c `TSequenceCondition_Wait` → 0x15f6234 `Time` → 0x15f623c `TSequenceConditionDescriptor`（字段名块仅 Time）；0x1b74324 RTTI 名 `.?AVTSequenceCondition_Wait@IAStrat@IA@Eugen@@`；0x1b742ac 是 `.?AVTSequenceConditionInstance_Wait@IAStrat@IA@Eugen@@` 的 RTTI 串。未反编译函数。
15. **交叉核对**：与 `TIAGeneralStrategyTransition`（Wait 根 9 / Wait 叶 54 / 在用 37 / 孤儿 17 / 值分布）一致；与 `TSequenceCondition_And`（Wait 21 槽 / 9 对象；C1 9、C2 12）一致；与 Compare / Phase 的 Wait 计数一致；与 `TMacroActionDescriptor_Wait` 完全分开。

---

## 10. 来源

- `docs/modules/DEEP_PLAN.md` §2（L27–L48）；`docs/modules/DEEP_QA.md`（14 必填键、key_fields 全属性、tests not_run）。
- `data/reports/schema_reference.json`:28029–28048（`TSequenceCondition_Wait`: objects 16 / Time Int32 / used 16 / fill 1.0 / samples 240,100,180）。
- `data/ndf/everything.ndfbin`（SHA-256 见页首）只读全量重算：core/ndf.py + %TEMP%\wgr_seqwait 的 analyze1–6 / facts / build_json。
- `docs/UNIT_SCHEMA.md:383`（16 / 1 / Time）；`:371`（TMacroActionDescriptor_Wait 17 / 2 / Duration,GenerationType）。
- `docs/modules/00-overview.md:16,46`；`docs/modules/05-identity-logic.md`（grep SequenceCondition/Wait 0 命中）。
- `docs/modules/deep/TIAGeneralStrategyTransition.json` / `.md`（batch14：260 transition、210 在用 / 50 孤儿、条件树、FirstGenerator 可达性、策略名表）。
- `docs/modules/deep/TSequenceCondition_And.json` / `.md`（batch17：C1/C2 结构、Wait 21 槽 / 9 对象、And 父表）。
- `docs/modules/deep/TSequenceCondition_Compare.json` / `.md`、`TSequenceCondition_Phase.json` / `.md`（同族叶的字段 / 树位）。
- `docs/modules/deep/TMacroActionDescriptor_Wait.json` / `.md`（batch19：同名宏动作 Wait 的 17 对象 / Duration / GeneratorList；明确区分）。
- `data/modules/deep/TSequenceGeneratorDescriptor_Wargame.json`（152 生成器 / GeneratorList / 策略归属；用于 O/D 宏序列与宏 Wait 对比）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L11932–11939、L11998、L12053–12059、L12108–12154。
- `data/orig/WarGame3.exe.orig`（SHA-256 见页首）只读字符串：0x15f621c / 0x15f6234 / 0x15f623c；0x1b74324（未反编译）。
- `archive/shelved/bigmek_data/schema/component_audit.json`（details.TSequenceCondition_Wait：count 16、sample_ids [120318,120449,120471,120478]、numeric_range [1,360]）；`archive/shelved/docs/COMPONENT_AUDIT.md:193,208,211`。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（12 篇）：grep SequenceCondition / GeneralStrategy / IAStrat / Wait 仅 effects.md:59 的 `parWaitBetweenShot`，无本类内容。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:78`（IAStratModule 单位级）；`:236` 的 `_Compare/_Phase/_Wait` 混名（本库 TModuleSelectorCondition_* 只有 AND/OR/ParamEquals_*）。
- Eugen Systems《Modding Manual — Steel Division: Normandy 44》AI 节（搜索索引摘要，2026-12-21；PDF 直链 https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf 访问 404）：『The AI navigates from one TSequenceGeneratorDescriptor to another depending on TIAGeneralStrategyTransition.』仅结构旁证（SD44，非 WGRD，无 Wait 细节）。
- TK3600《Wargame-Red-Dragon-modding-wiki · TK3600's cheat sheets》（https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets，2026-12-21 抓取）：AI 段只说 “see the deciphered AI code guide”；指向的 Google Doc（https://docs.google.com/document/d/1rRjeQjR8mwfssOEpy56_waRjL2MT1GtsP-Mh1uhnhqI/edit）连接超时，未读到。
- 2026-12-21 web_search（`TSequenceCondition_Wait`、`TSequenceCondition Wargame Red Dragon`、`Wargame Red Dragon AI modding TSequenceCondition TIAGeneralStrategyTransition` 等）：无 TSequenceCondition_Wait 专页；只有 Steam「Modding AI and game speed」(https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/) 的单位级 IAStrat 讨论和上述 Eugen/SD44 资料。
- 同批深档对照：`TIAGeneralStrategyTransition.md`:173,198,415；`TSequenceCondition_And.md`:59,100,112,116,132–139；`TSequenceCondition_Compare.md`:40,54；`TSequenceCondition_Phase.md`:41。

---

## 11. 待做实验（全部 `not_run`，本子 Agent 不启动游戏）

> 统一由 lead 的测试通道执行；每条都是独立克隆 + 原始对照。不改原版对象。具体克隆路径见 §5。

### WAIT-T1 · seconds-dose — Time 单位与剂量响应
**基线**：AI Attack #119941（FirstGenerator #120076；TransitionList [120077,120078]）；#120078 的 Condition 是根 Wait #120449 {Time=240, `condition_transition_Phase_1_attaque_BvD`}，O #120448（Capture,Attack,AirStrike,Supply）→ D #120450（Capture,Attack,Supply,AirStrike,Capture）。
**做法**：克隆 #119941 整条链；克隆 Wait.Time 分别 30/60/120/180/240/360（6 档独立）。同图同难度同种子 ≥3 局，记录进入 #120448 到切到 #120450 的间隔。**判读**：间隔中位数≈Time（秒，斜率 1）→ 秒级计时；≈Time×60 → 分钟（与 wait3min=180 命名矛盾）；不随 Time 变 → 字段没读/克隆没生效；只有某些档位触发 → 阈值/校验（合 WAIT-T6）。

### WAIT-T2 · start-reset — 计时起点、重置与 And 合成
**基线**：AI Defense Progressive #119927（FirstGenerator #119959；TransitionList 13 条）：slot 5 #119965（O #120325→D #120333）与 slot 6 #119966（O=#120333→D=#120333 自环）共用 And #120332 = And(Compare #120581 {v1=[9],v2=∅,op=3,mul=1.0,add2=2.0}, Wait #120582 {180})。**做法**：克隆 #119927 / 两条 transition / And / 两叶；Time=30/180/600；再加「Condition 直接指 Wait（去掉 Compare）」对照。逐秒记录进入 #120325、Compare 首次为真（若可读）、进入 #120333、#120333 自环再次进入。**判读**：延迟≈Time 且从进入 #120325 起算 → 状态计时；从 Compare 首真起算 → 条件计时；从首次求值起算 → 另说；自环每 Time 重复 → 重置/重新启用；只一次 → 一次性；去掉 Compare 后时点变 → Compare 参与 AND。

### WAIT-T3 · selfloop-tempo — 自环 Wait 的循环节拍
**基线**：#119946 AI Attack（FirstGenerator #120103；TransitionList [120104,120105,120106,120107]）：#120105（O=#120492→D=#120492 自环）cond And #120493 = And(Wait #120634 {60}, Compare #120496 {v1=[2],v2=∅,op=4,mul=1.0,add2=500.0})；#120106（O #120492→D #120495）cond And #120494 = And(Wait #120635 {30}, And(…, CmdInDeck #120665))。**做法**：克隆 #119946 的策略及用到的 transition / And / Wait（这些与 119947/119951 共享）；#120634.Time 60→10/30；#120635.Time 30→10/60；再做「只用 Compare 不用 Wait」对照。记录 #120492 的进入/重复进入时刻、每次停留、之后是否走 #120106/#120107。**判读**：自环以≈Time 为周期重复 → Wait 是循环节拍且自环重置；Time 放大周期同向；不重复 → 不重置；删 Wait 后不自环 → Wait 必要。

### WAIT-T4 · and-composition — AND 中 Wait 与 Compare 的合成/顺序
**基线 1**：#119965 And(#120581 Compare, #120582 Wait 180)（#119927）。**基线 2**：#120265（#119950 slot 0，#120264→#120513）And(#120654 Wait 1, #120655 Compare{v1=[2],op=4,mul=1.0,add2=200.0})。**做法**：分别克隆后做 A=原 And；B=Condition 直接指 Wait（只留 Wait）；C=Condition 直接指 Compare（只留 Compare）；D=对调 And 的 Condition1/2（若工具支持）。记录首次触发时间/频率。**判读**：A 不早于 B 的等待且比 C 晚/少 → 合取；A≈B → Compare 不参与；A≈C → Wait 不参与；C/D 换序后变 → 有顺序/短路依赖；永不触发 → Compare 不满足，另择对局/阈值。

### WAIT-T5 · first-slot-wait1 — AI Defense Progressive #119950 的首条 Wait(1)
**基线**：#119950（FirstGenerator #120264；TransitionList 10 条）：slot 0 #120265（O #120264→D #120513）cond And #120512 = And(Wait #120654 {1}, Compare #120655 {v1=[2],op=4,mul=1.0,add2=200.0})；同 Origine 的 slot 2 #120267 是 Phase(2)→#120514。**做法**：克隆 #119950 / 相关 transition / And / Wait；Time=1/5/30/60（边界允许时加 0）。记录进入 #120264 后 #120513 与 #120514 谁先、多久。**判读**：Time 变大→#120513 延后或不再先占 → Wait(1) 是真实首条时间门/去抖；Time=1 与 0 无差别 → tick 取整/字段没读；#120514 总先 → 查 Compare 门槛。

### WAIT-T6 · boundary-missing — 边界与缺省
用 #119941 克隆链（#120078+#120449，原 240）：Time=0 / -1 / 1 / 3600 / 2147483647；另做「删掉 Time 属性」克隆（可选：Float32 类型观察回读）。记录能否加载/进局、报错文本、是否立即触发/永不触发/按默认值。**判读**：0 立即 → >= 且 0 合法；0 永不 → 要求 >0 或非法；-1 立即 → 无下界校验；3600 正常 → 可放大；缺 Time 失败 → 必填；缺 Time 仍加载 → 有默认值（记录）；类型报错 → 只收 Int32。

### WAIT-T7 · independence-macro-wait — 与 TMacroActionDescriptor_Wait 是否独立
#119927 同时有：条件 Wait #120582 {180}（#119965/#119966）和生成器 #120335 的 GeneratorList 中宏动作 Wait #120583 {GenerationType=7, Duration=10}（宏类序列 Defense,Capture,Supply,Defense,AirStrike,AirStrike,Wait,AirStrike；#120335 共享于 11 个策略）。**做法**：A=原版；B=只把条件 Wait.Time 180→30；C=只把宏 Duration 10→30（需克隆 #120335 / #120583 并重指克隆策略的边）；D=B+C。记录状态切换/驻留时间 vs 动作间距。**判读**：B 只改状态时点、C 只改动作间隔 → 两套独立计时；C 也改边界或 B 也改动作间隔 → 有耦合。若整体克隆太重，可先只做 B 与对原 #120583 的 C（接受共享，结论只记「独立」倾向）。

### WAIT-T8 · sharing-blast-radius — 共享/克隆隔离（结构核对，无需游戏）
A 原版：120582.Time=180，16 transition / 7 策略叶出现都 180。B 副本里只改 120582.Time=30：应 16 条 transition / 7 策略全变 30，其他 Wait 不变。C 正确克隆一条路径（如 #119927 的 #119965→新 And→新 Wait）并改新 Wait=30：只影响该克隆 transition/strategy，原 16/7 仍 180。D 只克隆 Wait、不重指父 And（负例）：应无变化。**判读**：B/C/D 符合预期 → 共享模型/克隆工具正确；不符 → add_ref 漏改，回查。

> 可选补充 **WAIT-T9 · or-not-probe**：克隆 #120332 为 `TSequenceCondition_Or`（同两个孩子 #120581/#120582）并把 #119965 的条件指向它；看加载/求值是否接受（原版 Or/Not 下 0 个 Wait）。若加载失败 → 引擎只允许 And 子叶；若可加载 → 测 Or 是否短路（WAIT-T4 的扩展）。

---

## 12. 开放问题

1. `Time` 的官方单位/语义：命名 5/5 支持秒，但没有官方文档/反编译/实测；是否严格秒、是否随游戏速度/暂停变化未证。
2. 计时起算点：进入 Origine generator？transition.Condition 首次求值？Compare 先真？FirstGenerator 开局？全局任务时钟？根 Wait(240) 与 And 内 Wait(180) 同一时钟吗？
3. 计时器是否重置：离开/自环重进后重新计时？一次性还是每次满足都可触发？19 个自环 Wait 是循环节拍吗？（WAIT-T2/T3）
4. 求值频率：每 tick / 每 N 秒 / 仅 TransitionList 扫描？`elapsed >= Time` 还是 `>`？1 秒是否因 tick 取整立即触发？
5. AND/OR 顺序与短路：原版同时有 And(Compare,Wait) 与 And(Wait,Compare)；顺序有意义吗？Compare 晚为真时计时器是否后台继续走？
6. `TSequenceConditionInstance_Wait` 的内部状态：RTTI 只有名字（L12152），没有字段/代码；per condition instance、per team、per strategy？是否共享 clock？
7. Wait 能否放 Or / Not 或更深条件树？原版 0 例（Or 1 个、Not 2 个都不引用 Wait）；加载校验/引擎支持未知（WAIT-T9）。
8. 为什么 240/100 只作根、60/90/30/360 只作 And 子叶、180/1 两种都有？设计约定、引擎限制还是偶然？60 作根、240 进 And 合法吗？
9. 为什么 #120318 {240} 同时被 AI Attack #119926 与未选中 121070 共用（#119958）？121070 的 FirstGenerator #121071 使 #119958 不可达；121070 是复制遗留/未来内容/待启用变体？
10. 孤儿/不可达：17 条 0 入边 transition 含 Wait；按 Origine 门控另有 3 条列表内 Wait 边不可达（#120008、#120050、#119958@121070）。它们真永不生效，还是引擎并不以 Origine 为硬门控？
11. 死对象：121188 {120,'timer_120'} 只被 0 入边 And 121189 引用；121189 与 live #120494 同构（共享 Condition2 #120533）但 Wait 120 vs 30；是老模板/废弃分支/未完成内容？删掉/修好有副作用吗？
12. 121076 {240,'condition_transition_Phase_1_Reco'} 只在孤儿 transition 121077（121072→121073；这两个生成器从未进策略图）；121283 {1,'wait1sec'} 的两个孤儿 transition 也是残留吗？
13. 16 个对象都 top 且都有 EXPR 名（其他条件类是否同样？）；EXPR 名（condition_transition_Phase_1_attaque 等）能否作为行为语义线索（是否真的 Phase 1 attack 时段）？
14. 边界合法性：Time=0 / 负数 / >360 / 2147483647 / 缺 Time / Float32 写 Time 是加载报错、截断、默认还是生效？（WAIT-T6）
15. Wait 与 TMacroActionDescriptor_Wait 是否共享运行时计时/时间单位？数据 0 引用边、无共享字段；同策略 #119927 两者都在，行为是否独立？（WAIT-T7）
16. 值档位：120 只 #121188（从未入树）、100 只 #119945 根、90 只 #119945、360 只 #119953、30/60 只在 Attack 系与 119951——这些档位有设计规则吗？无时间轴/设计文档可证。

---

## 附录 A · 16 个 Wait 的直接父节点与路径

> 路径 `ROOT` = transition.Condition 直接指向；`C1`/`C2` = And.Condition1/2；`C1.C2` = 外层 And 的 Condition1 → 内层 And 的 Condition2。原版没有其它路径。

| Wait id | Time | 直接父（槽: id） | 路径（出现次数） | 叶出现 | 策略 id |
|---:|---:|---|---|---:|---|
| 120318 | 240 | T: 119958 | ROOT×1 | 1 | 119926, 121070 |
| 120449 | 240 | T: 120078 | ROOT×1 | 1 | 119941 |
| 120471 | 240 | T: 120095 | ROOT×1 | 1 | 119943 |
| 120478 | 240 | T: 120098 | ROOT×1 | 1 | 119944 |
| 120484 | 100 | T: 120101 | ROOT×1 | 1 | 119945 |
| 120582 | 180 | C2: 120332, 120380, 120420, 120464, 120672, 120681, 121306 | C2×10, C1.C2×6 | 16 | 119927, 119932, 119937, 119942, 119952, 119954, 119955 |
| 120621 | 90 | C1: 120486 | C1×1 | 1 | 119945 |
| 120634 | 60 | C1: 120493, 120529, 120530, 120531 | C1×6 | 6 | 119946, 119947, 119951 |
| 120635 | 30 | C1: 120494 | C1×2 | 2 | 119946, 119947, 119951 |
| 120654 | 1 | C1: 120512 | C1×4 | 4 | 119950 |
| 120909 | 60 | C2: 120671, 120680, 121285, 121308 | C1.C2×12 | 12 | 119952, 119954, 119955 |
| 120911 | 360 | C2: 120677 | C1.C2×3 | 3 | 119953 |
| 121058 | 180 | C1: 121060；T: 121066 | C1×1, ROOT×1 | 2 | 121068 |
| 121076 | 240 | T: 121077 | ROOT×1 | 1 | — |
| 121188 | 120 | C1: 121189（0 入边） | — | 0 | — |
| 121283 | 1 | T: 121298, 121328 | ROOT×2 | 2 | — |

（对照：16 实例总表 §2.3；完整 transition id 列表见 JSON `instances[].transition_ids`。）

## 附录 B · And 父节点 → transition（20 个进入树 + 1 个死节点）

| And id | Wait | 叶出现 | transition（=出现次数） | 策略 | 路径 |
|---:|---:|---:|---|---|---|
| 120332 | #120582 | 2 | 119965, 119966 | 119927 | Condition2 |
| 120380 | #120582 | 2 | 120007, 120008 | 119932 | Condition2 |
| 120420 | #120582 | 2 | 120049, 120050 | 119937 | Condition2 |
| 120464 | #120582 | 2 | 120085, 120086 | 119942 | Condition2 |
| 120486 | #120621 | 1 | 120102 | 119945 | Condition1 |
| 120493 | #120634 | 1 | 120105 | 119946, 119947 | Condition1 |
| 120494 | #120635 | 2 | 120106, 120285 | 119946, 119947, 119951 | Condition1 |
| 120512 | #120654 | 4 | 120265, 120266, 120274, 121069 | 119950 | Condition1 |
| 120529 | #120634 | 2 | 120278, 120289 | 119951 | Condition1 |
| 120530 | #120634 | 1 | 120279 | 119951 | Condition1 |
| 120531 | #120634 | 2 | 120280, 120288 | 119951 | Condition1 |
| 120671 | #120909 | 3 | 120292, 120294, 121318 | 119952 | Condition1.Condition2 |
| 120672 | #120582 | 3 | 120293, 120295, 121315 | 119952 | Condition1.Condition2 |
| 120677 | #120911 | 3 | 120302, 120304, 121316 | 119953 | Condition1.Condition2 |
| 120680 | #120909 | 3 | 120307, 120309, 121292 | 119954, 119955 | Condition1.Condition2 |
| 120681 | #120582 | 3 | 120308, 120310, 121290 | 119954, 119955 | Condition1.Condition2 |
| 121060 | #121058 | 1 | 121067 | 121068 | Condition1 |
| 121285 | #120909 | 3 | 121289, 121291, 121293 | — | Condition1.Condition2 |
| 121306 | #120582 | 2 | 121321, 121322 | — | Condition2 |
| 121308 | #120909 | 3 | 121314, 121317, 121319 | — | Condition1.Condition2 |
| **121189** | **#121188** | **0** | —（0 入边） | — | —（不在树） |

> #121189 与 live #120494 同构：都共享 Condition2 #120533；#120494.C1=#120635{30}，#121189.C1=#121188{120}。

## 附录 C · 19 个含 Wait 的策略

| 策略 id | 名字 | 选中 (TIAS) | FirstGenerator | Wait transition 数 | (strategy,slot) 出现 | Wait transitions | Wait 值 | 不可达 Wait transition |
|---:|---|---|---:|---:|---:|---|---|---|
| 119926 | AI Attack | 是 | 119956 | 1 | 1 | 119958 | 240 | — |
| 119927 | AI Defense Progressive | 是 | 119959 | 2 | 2 | 119965,119966 | 180 | — |
| 119932 | AI Defense Progressive | 是 | 120001 | 2 | 2 | 120007,120008 | 180 | 120008 |
| 119937 | AI Defense Progressive | 是 | 120043 | 2 | 2 | 120049,120050 | 180 | 120050 |
| 119941 | AI Attack | 是 | 120076 | 1 | 1 | 120078 | 240 | — |
| 119942 | AI Defense Progressive | 是 | 120079 | 2 | 2 | 120085,120086 | 180 | — |
| 119943 | AI Attack | 是 | 120093 | 1 | 1 | 120095 | 240 | — |
| 119944 | AI Attack | 是 | 120096 | 1 | 1 | 120098 | 240 | — |
| 119945 | AI Attack | 是 | 120099 | 2 | 2 | 120101,120102 | 90,100 | — |
| 119946 | AI Attack | 是 | 120103 | 2 | 2 | 120105,120106 | 30,60 | — |
| 119947 | AI Attack | 是 | 120108 | 2 | 2 | 120105,120106 | 30,60 | — |
| 119950 | AI Defense Progressive | 是 | 120264 | 3 | 3 | 120265,120266,120274 | 1 | — |
| 119951 | ∅hash 58918822541199 | 是 | 120275 | 6 | 6 | 120278,120279,120280,120285,120288,120289 | 30,60 | — |
| 119952 | AI Defense Progressive | 是 | 120290 | 4 | 4 | 120292,120293,120294,120295 | 60,180 | — |
| 119953 | AI Defense Progressive | 是 | 120290 | 2 | 2 | 120302,120304 | 360 | — |
| 119954 | AI Defense Progressive | 是 | 120305 | 4 | 4 | 120307,120308,120309,120310 | 60,180 | — |
| 119955 | AI Defense Progressive | 是 | 120305 | 4 | 4 | 120307,120308,120309,120310 | 60,180 | — |
| 121068 | ∅hash 58918822541199 | 否 | 121054 | 2 | 2 | 121066,121067 | 180 | — |
| 121070 | ∅hash 7948190870992734 | 否 | 121071 | 1 | 1 | 119958 | 240 | 119958 |

> “不可达 Wait transition” = 该策略按 `FirstGenerator` 做 Origine→Destination BFS 不可达的 transition（沿用 transition 深档的假设；若 Origine 不是门控则不适用）。策略名 hash 均可在 JSON `strategy_usage.rows[].name_hash` 查。

## 附录 D · 方法 / 复现

- 2026-12-21 只读：`core/ndf.py` 读 `data/ndf/everything.ndfbin`；`%TEMP%\wgr_seqwait\analyze1..6.py`、`facts.py`、`build_json.py` 做对象/属性/ObjectReference/EXPR/条件树遍历/策略 BFS/统计；`core/ndf_explore.py` 做 T-34 BFS。所有脚本仅读库、只在 `%TEMP%` 写中间产物；仓库里只写了本 MD 与 JSON。
- 本档没有启动游戏、没有改 NDF、没有写其它仓库文件。
- 关键哈希：`data/ndf/everything.ndfbin` = `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`（1,578,004 B）；`data/orig/WarGame3.exe.orig` = `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`（30,103,040 B）。

---

*dossier: `deep-seqwait` · 2026-12-21 · status `needs_test` · confidence `推测`（结构确定；Time 秒=强推；计时语义未测）。*
