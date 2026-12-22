# TModuleSelectorCondition_AND · 模块选择器条件·与（filter 条件树的二元 AND 节点）（深度档案）

> 状态：`needs_test`（结构 / 字段 / 计数 / 引用已全量复核；运行时语义未测） · 置信度：**确定**（结构、计数、引用）/ **推测**（布尔与语义） · 作者：`deep-cond-and` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性定义）只读重算；`data/reports/schema_reference.json`；`data/reports/schema_audit.json`；`archive/shelved/reverse_engineering/re_rtti.txt`；仓库文档与社区检索（详见 §10）。
> **没有启动游戏；tests 全部是待执行的实验规格（not_run）。**
> 机器可读版：[TModuleSelectorCondition_AND.json](../../../data/modules/deep/TModuleSelectorCondition_AND.json)

---

## 0. 一句话

`TModuleSelectorCondition_AND` 是模块选择器 filter 条件树里的**二元「与」复合节点**：只有 **A、B** 两个 `ObjectReference` 属性，各指向另一个 `TModuleSelectorCondition_*` 对象。全库只有 **1 个实例**：

- **#102816** = `AND(A=#47303 {ParamId=11, ParamValue=2}, B=#108459 {ParamId=23})`，按公式读作 `(P11 == 2) AND Bool(P23)`。
- 它**没有** filter 直接引用（`used_by_filters = 0`）；唯一入边是 **#94109（OR）.A**。整条规则是 `OR(AND(P11==2, Bool23), P11==1)`。
- 经 **#94109 → filter #81169 → 2,194 个 Label selector → 2,204 条 `Modules["Label"]` → 2,204 家 `TUniteDescriptor` 公司**：P11=2 时整个 filter 是否命中取决于这个 AND；P11=1 时由 OR 的另一支 #47302 直接通过。
- **字段是 A、B，不是 Condition1 / Condition2**（后者属于 AI 通用策略条件树的 `TSequenceCondition_And`）。

---

## 1. 它做什么：条件树里的 AND 节点

### 1.1 唯一实例的完整链（T-34 公司 Label）

```text
Company_T34_85M #53657 (TUniteDescriptor).Modules["Label"]
  → TModuleSelector #70656
        ControllerName = "LabelController"
        Selection      = [ TModuleSelectorFilter #81169
                              Condition → TModuleSelectorCondition_OR #94109
                                  ├─ A → TModuleSelectorCondition_AND #102816
                                  │        ├─ A → ParamEquals_Integer #47303  (ParamId=11, ParamValue=2)
                                  │        └─ B → ParamEquals_Boolean #108459 (ParamId=23；无 ParamValue)
                                  └─ B → ParamEquals_Integer #47302  (ParamId=11, ParamValue=1)
                           ]                           ← #81169 没有 Descriptor
        Default        → TWargameLabelModuleDescriptor #87907
```

- **它做什么**：#102816 是条件树里的一个内部节点，只在 `TModuleSelectorFilter.Condition` 的求值过程中被用到。它比较 `ParamId=11` 的整数是否等于 2（A），并要求 `ParamId=23` 的布尔参数为真（B，推测读法）；类名 `_AND` + 与 `_OR` 同形的双操作数槽 + RTTI 基类 `TModuleSelectorConditionOperand` 支持「A 与 B」的读法。尚无实机/源码确证。
- **它不做什么**：不携带 `Descriptor`、`ControllerName`、数值或字符串；不直接选择标签描述符；不是 `TModuleSelectorFilter` / `TModuleSelector`；也不在 AI 序列条件（`TSequenceCondition_*`）那棵树里。
- **它只是 OR 的一支**：#102816 的父节点是 #94109.A。`#94109.B=#47302`（P11==1）与本 AND 无关；所以这个实例的实际作用范围只限于 **P11==2** 时的 Bool(P23) 门控（推测）。
- **使用者 filter 没有 Descriptor**：#81169 和 #94109 都只有 `Condition`。命中后是回退 `Default`（`TWargameLabelModuleDescriptor`）还是未命中即禁用 Label，属于 `TModuleSelectorFilter` 的未决语义（见 §8）。

### 1.2 条件类家族与词表闭合（全库 6 对象 / 4 类）

| 对象 id | 类 | 属性全值 | 表达式（按公式读法） | 直接被 filter 引用 | 全库入边 | 角色 |
|---:|---|---|---|---:|---:|---|
| **#102816** | `TModuleSelectorCondition_AND` | A=#47303, B=#108459 | `(P11 == 2) AND Bool(P23)` | **0** | **1** | #94109.A（内部节点） |
| #94109 | `TModuleSelectorCondition_OR` | A=#102816, B=#47302 | `((P11 == 2) AND Bool(P23)) OR (P11 == 1)` | 1 | 1 | 根（#81169.Condition） |
| #47305 | `TModuleSelectorCondition_OR` | A=#47302, B=#47303 | `(P11 == 1) OR (P11 == 2)` | 1 | 1 | 另一根（#34410.Condition） |
| #47302 | `TModuleSelectorCondition_ParamEquals_Integer` | ParamId=11, ParamValue=1 | `P11 == 1` | 17 | 19 | #47305.A、#94109.B |
| #47303 | `TModuleSelectorCondition_ParamEquals_Integer` | ParamId=11, ParamValue=2 | `P11 == 2` | 2,229 | 2,231 | #47305.B、**#102816.A** |
| #108459 | `TModuleSelectorCondition_ParamEquals_Boolean` | ParamId=23（**只有 ParamId，没有 ParamValue**） | `Bool(P23)`（推测读法） | 0 | 1 | **#102816.B**（叶子） |

- **词表闭合**：全库恰好这 6 个 `TModuleSelectorCondition_*` 对象、4 个类（AND 1、OR 2、ParamEquals_Integer 2、ParamEquals_Boolean 1）；它们都在同一棵 filter 条件树里（两个 OR 根及全部后代）。
- **#102816 的子树**：`#102816 → #47303 / #108459`，3 个对象 / 3 个类。没有其它 AND、没有 AND→AND 嵌套、没有 AND 直接挂 filter。
- **入边账**：#102816 的 1 = `#94109.A`；#108459 的 1 = `#102816.B`；#47303 的 2,231 = 2,229 filter + `#47305.B` + `#102816.A`；#94109 的 1 = `#81169.Condition`；#47305 的 1 = `#34410.Condition`。全部闭合，没有别的类引用条件对象。
- **叶节点计数**（全部 condition 树）：`ParamId=11` 叶 2,250 个（值 1→19、值 2→2,231），`ParamId=23` 叶 1 个（只在 #94109 的 AND 分支）；无其它 ParamId / 比较值。

### 1.3 容易混淆的邻居

| 名字 | 是什么 | 字段 / 规模 | 区别 |
|---|---|---|---|
| `TModuleSelectorCondition_AND`（本类） | 模块选择器 filter 条件的二元 AND | **A、B**；1 个对象 #102816 | 本类 |
| `TModuleSelectorCondition_OR` | 同一棵 filter 条件树的二元 OR | A、B；2 个对象 | 字段同形，但语义读作 OR；#94109 的 A 就是本类。EXE RTTI 有 sibling 类 |
| `TSequenceCondition_And` | **AI 通用策略**状态转移条件树的 AND | **Condition1、Condition2**；34 个对象 | 另一棵树，字段名不同；不要混用 |
| `TSequenceCondition_Or` | AI 通用策略条件树的 OR | Condition1、Condition2；1 个对象 | 与单位模块选择器无关 |
| `TModuleSelectorCondition_NOT` / `_FlagMatch` / `ParamEquals_Float/String/WString` | EXE RTTI 存在、NDF **未实例化** | — | 不能假定可新建（无原版样本） |
| `TModuleSelectorFilter` | 包住 Condition 的过滤层 | Condition + 可选 Descriptor；2,248 个 | #102816 是它的 Condition 子树的一部分，不是它本身 |
| `TModuleSelectorCondition_ParamEquals_Boolean` | 本类的 B 操作数 / 布尔叶 | 只有 ParamId；1 个对象 #108459 | 不是独立 filter 条件；只在 #102816.B 下 |

---

## 2. Schema 与全库数据画像（只读重算，2026-12-22）

### 2.1 声明属性：2 个，1/1 全填

| 属性 | 属性 id | 类型 | 填充 | 作用 |
|---|---:|---|---:|---|
| **A** | 1372 | `ObjectReference` → `TModuleSelectorCondition_*` | 1/1 | 左／第一个操作数；本实例指向整数叶 #47303 |
| **B** | 1373 | `ObjectReference` → `TModuleSelectorCondition_*` | 1/1 | 右／第二个操作数；本实例指向布尔叶 #108459 |

- **类索引 225；对象数 1；每对象恰 2 个属性**；没有其它声明属性；没有 `ControllerName` / `Descriptor` / 数值 / 字符串字段。
- #102816 **不是 top 对象**（`top=false`），也没有 `ClassNameForDebug`；只能凭对象 id 或引用路径找到。
- `data/reports/schema_reference.json` 的 A/B 是 auto-full 直译（「A（直译）」「B（直译）」）；本档的「左右操作数 / 布尔与」是依据类名 + RTTI 同族 + 槽形推断。
- `TModuleSelectorCondition` / `TModuleSelectorConditionOperand` 只是 EXE RTTI 里的基类名（`re_rtti.txt:7315-7316`），不是 375 个 NDF 类之一。
- **本类没有 import / TRAN 字段**：A/B 是 ObjectReference（0xBBBBBBBB），两片叶只有 Int32；`DEEP_ERRATA` 的 E-001 / E-004 误读不会影响本类结论。

### 2.2 唯一实例全值

```jsonc
// #102816  (TModuleSelectorCondition_AND; 2 props; top=false; no debug name)
{
  "A": {"$ref": "#47303"},   // TModuleSelectorCondition_ParamEquals_Integer { ParamId: 11, ParamValue: 2 }  → P11 == 2
  "B": {"$ref": "#108459"}   // TModuleSelectorCondition_ParamEquals_Boolean { ParamId: 23 }              → Bool(P23)（无 ParamValue）
}
// 父：#94109 TModuleSelectorCondition_OR { A:#102816, B:#47302 }
// 下游：#94109 ← #81169 TModuleSelectorFilter.Condition ← 2,194 × TModuleSelector.Selection[0] ← 2,204 × Modules["Label"]
```

| | #102816 |
|---|---|
| A | #47303 `ParamEquals_Integer{11,2}` |
| B | #108459 `ParamEquals_Boolean{23}` |
| 树形状 | 2 叶 / 深度 1（AND 本身）；作为 #94109 的 A 时整棵树 3 叶 / 深 2 |
| 直接入边 | `TModuleSelectorCondition_OR #94109.A`（1 条） |
| 出边 | 2（#47303、#108459） |
| 直接 filter 引用 | **0** |
| 经 #94109 → #81169 的 selector | 2,194（全 LabelController） |
| 对应模块槽 / 单位 | 2,204 条 `Modules["Label"]` / 2,204 家 `TUniteDescriptor` |

### 2.3 真值轮廓（公式级推导，不是实机结果）

按「`ParamEquals_Integer` 做 `==`；`ParamEquals_Boolean` 在 `Bool(P23)` 为真时成立；`_AND`=与；`_OR`=或」的读法：

| P11 | Bool(P23) | #102816 | #94109 |
|---:|---|---|---|
| 1 | false | **false** | **true**（B 支 #47302 直接为真） |
| 1 | true | **false** | **true** |
| 2 | false | **false** | **false** |
| 2 | true | **true** | **true** |
| 其它值（如 3） | 任意 | false | false |

- 数据里所有 `ParamId=11` 的叶只有 **1 / 2**；若运行时也只有这两个值，AND 仅在 **P11=2 且 Bool(P23)** 时为真；#94109 在 P11=1 恒真、在 P11=2 取决于 Bool(P23)。
- **P11=1 时 #102816 为 false 并不影响 #94109**：OR 的 B=#47302 直接为真。不要单看 AND 的假值来判断 Label 会隐藏。
- 两个 filter 都没有 `Descriptor`；真值只决定 filter 命中，不决定选用哪个标签描述符。命中后语义（落回 Default / 存在门）未验证。
- `Bool(P23)` 的比较值未知：`ParamEquals_Boolean #108459` 只声明 `ParamId`，没有 `ParamValue`；「为真」只是最自然的读法。

---

## 3. 引用关系与影响半径（全对象递归扫描）

### 3.1 直接入边 / 出边

| 对象 | 入边 | 出边 |
|---|---|---|
| **#102816** | **1 条**：`TModuleSelectorCondition_OR #94109.A` | A→#47303、B→#108459 |
| #108459 | 1 条：`#102816.B` | —（叶子只有 ParamId=23） |
| #94109 | 1 条：`TModuleSelectorFilter #81169.Condition` | A→#102816、B→#47302 |

- 全库 385,765 条 ObjectReference 引用（120,561 个目标，与 OR 档同口径）中，指向 #102816 的只有 1 条；它来自 **条件节点** #94109.A，**不是**来自 filter、selector 或描述符。没有任何 `TModuleSelectorFilter` 直接引用 #102816（`used_by_filters=0`）。
- 条件图是无环有向图（DAG）：#102816 只连向两个叶子；与 #94109 的 B 支共享 #47302/#47303 等叶子，没有环。
- #102816 的兄弟/后代关系不改变入边账：`#102816.A=#47303` 让 #47303 的入边增加 1（2,231）；`#102816.B=#108459` 是 #108459 的唯一入边（1）。

### 3.2 间接影响半径（经 #94109 → #81169）

| 路径 | 数值 |
|---|---:|
| filter | **#81169**（唯一） |
| filter 的 Condition | #94109（OR；无 Descriptor） |
| 直接 `TModuleSelector.Selection` 引用 | **2,194**（全 `LabelController`） |
| Selection 边 | 2,194（每个 selector 的 Selection 长度都是 1，且只有 #81169） |
| 模块槽 | **2,204** 条（全是 `Modules["Label"]`） |
| 单位 | **2,204** 个不同 `TUniteDescriptor`（公司）；占 2,641 个 TUniteDescriptor 的 **83.45%** |
| 模块槽 / 单位按类 | 全部 TUniteDescriptor；地面单位 TUniteAuSolDescriptor 0 个 |
| Default 描述符 | 全部 `TWargameLabelModuleDescriptor`（2,194 个不同 Default） |
| 每 selector 被引次数 | 2,184 个各 1 家；10 个各 2 家；最大 2 |

### 3.3 共享怎样放大

- #102816 的直接入度只有 1，但它的父节点 #94109 经 filter #81169 被 **2,194 个** Label selector 共用；这 2,194 个 selector 覆盖 **2,204 家公司**（其中 10 个 selector 各被 2 家共用：#62796、#69409、#74240、#74859、#74900、#76554、#77531、#77939、#79521、#79910）。
- 结论：**直接入度 = 1 绝不等于可以原地改**。改 1 个 #102816 对象（或多个叶/祖先）等于改全库 2,194 个 Label selector / 2,204 家公司的条件树。
- 关联共享数：#94109 入边 1（#81169.Condition）但下游 2,194；#81169 被 2,194 个 selector 引用；#47303 全库入边 2,231（2,229 filter + #47305.B + #102816.A）；#108459 入边 1（但同一 2,204 广播路径）。这些全是**只读公共零件**。

### 3.4 Label 槽覆盖：并非全部走 AND

全库 `Modules["Label"]` 共 **2,228** 条，全部在 `TUniteDescriptor`：

| 路径 | 条数 | 占比 | 条件 |
|---|---:|---:|---|
| `#81169 → #94109`（含本 AND） | **2,204** | 98.92% | `OR(AND(P11==2,Bool23), P11==1)` |
| 共享 selector `#81100 → #34407 → #47302` | 23 | 1.03% | 仅 P11==1（FOB 公司） |
| 直接挂 `TWargameLabelModuleDescriptor #114235` | 1 | 0.04% | 无条件 / 无 selector（1 家公司） |

所以「公司 Label 的条件 = #94109」只对 **98.92%** 的 Label 槽成立；23 个 FOB 公司 Label 和 1 个直挂 Label 是例外。

### 3.5 T-34 链

- **公司 `Company_T34_85M #53657`**（`TUniteDescriptor`；`_ShortDatabaseName Descriptor_Company_T34_85M`）的 8 个模块中，**`Modules["Label"]` = #70656** → `#81169` → #94109 → A #102816；`Default=#87907 TWargameLabelModuleDescriptor`。T-34 公司是 2,204 家之一。
- **地面单位 `Unit_T34_85M #19914`**（`TUniteAuSolDescriptor`）：25 个模块、20 个 selector、21 条 Selection 链接，**都不含 #102816 / #94109**：
  - 12 条经 `#34410 → #47305`（OR 1/2）：CriticModule #20888、TargetCoordinatorModule #20861、Inflammable #20863、Visibility #20867、WeaponManager #28612、Damage #21116、Halo #20871、MouvementHandler #22640、Fuel #28607、Scanner #20875、IAStratModule #21184、StateEngine #20880。
  - 5 条经 `#34407 → #47302`（TypeUnit、Experience、CompanyUnit、ScannerConfiguration、Selection）；另有 #41575→#47303（TypeUnit 的 P11=2 分支）、#34635→#47302（Position 覆盖）、#34428→#47303（GhostManager 覆盖）、#34429→#47302（Cadavre 覆盖）。
- T-34 公司自身另有 4 个 selector 走 #34410（StateEngine #58982、ModernWarfareOrderable #58983、GroupableUnit #58984、IAStratModule #21184）、TargetManager #58981→#81171、Selection #20882→#34407 —— 都与 AND 无关。

---

## 4. 典型样本（含 WSD 写法）

### 4.1 二进制样本

见 §2.2 全值；下游计数见 §3。可配的最小二进制链（T-34 公司）：

```text
Company_T34_85M #53657.Modules["Label"]
  → #70656 TModuleSelector {ControllerName="LabelController", Selection=[#81169], Default=#87907}
      → #81169 TModuleSelectorFilter {Condition=#94109}          （无 Descriptor）
          → #94109 TModuleSelectorCondition_OR {A=#102816, B=#47302}
              → #102816 TModuleSelectorCondition_AND {A=#47303, B=#108459}
                  → #47303 TModuleSelectorCondition_ParamEquals_Integer {ParamId=11, ParamValue=2}
                  → #108459 TModuleSelectorCondition_ParamEquals_Boolean {ParamId=23}
```

### 4.2 WSD 源里的 AND 写法（rd_mod 的 `XJU9_ZTZ_99A_CHI.unit.wsd:1196-1215`）

```text
Label = @object_2 TModuleSelector (
    ControllerName : t07 = 'LabelController'
    Selection : t11 = [
        @object_3 TModuleSelectorFilter (
            Condition : t09 = @object_4 TModuleSelectorCondition_OR (
                A : t09 = @object_5 TModuleSelectorCondition_AND (
                    A : t09 = @object_6 TModuleSelectorCondition_ParamEquals_Integer (
                        ParamId : t02 = 11
                        ParamValue : t02 = 2
                    )
                    B : t09 = @object_7 TModuleSelectorCondition_ParamEquals_Boolean (
                        ParamId : t02 = 23
                    )
                )
                B : t09 = @object_8 TModuleSelectorCondition_ParamEquals_Integer (
                    ParamId : t02 = 11
                    ParamValue : t02 = 1
                )
            )
        )
    ]
    Default : t09 = @object_9 TWargameLabelModuleDescriptor ( ... )
)
```

- **计数口径**：rd_mod 的 11 个 `.unit.wsd`（含副本/探针）各有一份局部 AND 段，`@object_N` 是文件内局部编号；合并/去重进 `everything.ndfbin` 后全库只有 **1 个 AND / 1 个 Boolean / 2 个 Integer / 2 个 OR**（6 个条件对象）。WSD 数量 ≠ NDF 对象数；共享与影响半径统计必须用 `.ndfbin`。
- WSD 里的 A/B 是 ObjectReference（`t09`），可内联对象树；ParamId / ParamValue 是 `t02`（Int32），不是对象引用。

### 4.3 可复用的最小模板（如要新建 AND 条件）

```text
（克隆）TModuleSelector #70656
  Selection = [ （克隆）TModuleSelectorFilter #81169
      Condition → （克隆）TModuleSelectorCondition_OR #94109
          A → （克隆）TModuleSelectorCondition_AND #102816
              A → TModuleSelectorCondition_ParamEquals_Integer #47303 { ParamId=11, ParamValue=2 }
              B → TModuleSelectorCondition_ParamEquals_Boolean #108459 { ParamId=23 }
          B → TModuleSelectorCondition_ParamEquals_Integer #47302 { ParamId=11, ParamValue=1 }
  ]
  Default → TWargameLabelModuleDescriptor（原 #87907）
```

- 若只是复用原规则：把完整克隆的 filter 的 `Condition` 直接指向现成 **#94109** 即可，不必新建 OR/AND。
- 若要改某支：克隆对应的叶（整数叶可改 ParamValue / ParamId；Boolean 叶 #108459 只有 ParamId，没有 ParamValue），再克隆 AND/OR/filter 重指。没有「A/B 置空」或「AND 列表」的原版样本。
- 若只要 AND 分支（没有原版样本）：`filter.Condition = #102816` 或克隆的 AND；类型上同族，但 `used_by_filters=0`，加载/行为需测试（AND-T2/T3）。

---

## 5. 怎么用 / 怎么改

1. **定位**：`unit.Modules["Label"]` → `TModuleSelector.Selection[0]`（#81169）→ `TModuleSelectorFilter.Condition`（#94109，OR）→ 看 `A`，即 `TModuleSelectorCondition_AND #102816`。字段是 **A / B**，A 可能是叶子或内部节点。
2. **只读复用（推荐）**：
   - 要「Label 原规则」：克隆 Label selector / filter，`Condition` 直接复用 **#94109**（或克隆 filter 保留 #94109）。
   - 要「P11==1」用 **#47302**；「P11==2」用 **#47303**；「P11∈{1,2}」用 **#47305**；「P11==1 或 (P11==2 且 Bool23)」用 **#94109**。
   - 不要单独用 #102816 去替换整个 OR —— 会丢掉 P11==1 分支。
3. **自定义 AND**（动手前读 §6）：
   1. 克隆 Label selector（如 T-34 公司 #70656）；
   2. 克隆 `TModuleSelectorFilter #81169`；
   3. 克隆 `TModuleSelectorCondition_OR #94109`（若原式保留）；
   4. 克隆 `TModuleSelectorCondition_AND #102816`；
   5. 按需克隆叶 #47303 / #108459；
   6. 把克隆 AND 的 A/B 重指到克隆后的孩子；把克隆 filter.Condition 指向克隆 OR（或克隆 AND）；`selector.Selection = [克隆 filter]`；
   7. 确认 `ControllerName`/`Default` 仍匹配；`Default` 本身可继续共享（只读），要替换再克隆。
   - **不要原地改 #102816 / #47303 / #108459 / #94109 / #81169** 中的任何一个。
4. **化简 / 换分支**：把 `filter.Condition` 直接换成对应子条件（#47302、#47303、#102816、#94109），而不是清空 A/B 或删掉一个槽——原版没有缺槽/空引用样本。
5. **WSD 文本**：`Condition : t09 = @object_N TModuleSelectorCondition_AND ( A : t09 = &... ; B : t09 = &... )`，A/B 类型 token 是 `t09`；内联样本见 §4.2。`ParamEquals_Boolean` 只写 `ParamId : t02 = 23`，不要写 ParamValue。
6. **当前 /unit 编辑链**：
   - `data/editor/project.json` 只有 `Unit_T34_85M`（无 Company_T34_85M / Label 链），206 modules；6 个 filter（34407、41575、34410、34635、34428、34429）；condition modules 只有 `tmoduleselectorcondition_paramequals_integer_47302` / `_47303` / `tmoduleselectorcondition_or_47305` —— **没有 #94109 / #102816 / #108459**，也没有 AND 条件对象。
   - 没有添加/修改 `link.selection` 或条件对象的 op（`add_unit_module` 固定写 `selection: []`）。
   - `core/deep_clone.py:19-32` 的 `CLONE_CLASSES` 含 `TModuleSelector`，但不含 `TModuleSelectorFilter` / `TModuleSelectorCondition_*`；`_collect` 只递归 `CLONE_CLASSES`，深克隆后 selector.Selection 仍指原共享 filter → 条件仍共享。要试新条件树需手工改 project JSON 或走 NDF/测试通道。
7. **校验思路**：改完检查 `#102816` 入边是否仍为 1（#94109.A）、`#94109` 入边是否仍为 1（#81169.Condition）、`#81169` 是否仍被 2,194 个 selector 引用、原 6 个条件对象的值是否未变；新增引用应只在你的克隆链上；若新建 filter 直挂 AND，确认没有影响原 #81169 的引用。

---

## 6. 常见坑（TL;DR）

1. **唯一实例≠私有件**：直接入度 1（只有 #94109.A），但经 #94109 → #81169 → 2,194 个 Label selector → 2,204 家公司。不要原地改 #102816，也不要改它的 A/B 目标或祖先（#94109、#81169）。
2. **子节点同样不能改**：#47303 入边 2,231（2,229 filter + #47305.B + #102816.A）；#108459 入边 1（但同一 2,204 家广播路径）；#94109 入边 1（但后面 2,194 个 selector 共享）；#81169 被 2,194 个 selector 共享。
3. **`used_by_filters=0` 不代表死数据**：它是 #94109（OR）的 A 分支，经 #94109 到达 2,204 家公司。反过来，**原版没有 filter 直接指向 #102816 的样本**；要直挂只能克隆后试（类型同族，未测）。
4. **字段名是 A、B**（pid 1372 / 1373），不是 `Condition1` / `Condition2`；后者属于 `TSequenceCondition_And`（AI 通用策略，另一棵树，34 个对象）。也不是 `TSequenceCondition_Or`。
5. **只有 1 个样本**：二元、A/B 均填满（1/1），没有 n 元列表、没有缺槽/空引用、没有 AND→AND、没有 AND(整数叶,整数叶) 等形状。不要假设 3 个以上操作数、缺 B、错误目标类型都会加载。
6. **`ParamEquals_Boolean #108459` 只有 `ParamId=23`，没有 `ParamValue`**；不要硬加 `ParamValue=true`。`Bool(P23)` 是读法；Boolean 比较到底比什么（值 / 存在 / 默认 true）未知。
7. **`ParamId=11` 的 1/2 不是升级等级**（旧 `NDF_DATA_GRAMMAR.md:292`「像升级等级」是旧猜测）；档案倾向场景/上下文（FPV 注释：CreateSpawnedUnit context=1；rd_mod 的 `WEAPON_TARGET_SYSTEM.md` 也说未最终解释）。哪个是军械库/战场/生成对象未定。`ParamId=23` 含义更未知。
8. **不要把 #94109 化简成 #47305**（OR 11∈{1,2}）：#94109 在 P11==2 还要 Bool(P23)，#47305 不要；把 filter #81169 的条件换过去可能让 P11==2 时标签由隐藏变可见（未测）。也不要把 #102816 等同于 #47303。
9. **不要把 Label 一概而论**：全库 2,228 条 Label 槽中，#94109 路径 2,204（98.92%）；23 个 FOB Label 走共享 selector #81100 → filter #34407 → #47302（仅 P11==1）；1 个直挂 `TWargameLabelModuleDescriptor #114235`。
10. **条件只决定 filter 命中**：#81169 与 #94109 都没有 Descriptor（且只有一个 Condition）；命中后回退 `Default` 还是未命中时 Label 禁用，属 `TModuleSelectorFilter` 的未决语义。不要把 AND 真值等同于「选哪个标签描述符」。
11. **当前编辑链缺口**：`data/editor/project.json` 只有 `Unit_T34_85M`（无公司/Label 链），没有 #94109/#102816/#108459；没有 add-filter/condition 的 op；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含 filter/condition。要在 /unit 试必须手动改 project 或补 op。
12. **WSD 的 AND 数量 ≠ 全库对象数**：11 个 rd_mod `.unit.wsd` 各自内联同一 AND 段，`@object_N` 是局部编号；合并后全库只有 1 个 AND / 1 个 Boolean / 2 个 Integer / 2 个 OR。共享统计必须用 `.ndfbin`。
13. **E-001/E-004 不适用于本类**：本类 2 个字段都是 ObjectReference（0xBBBBBBBB），叶只有 Int32，没有 TransTableReference / import 字段。
14. **旧浅层表的 4,408 不要当影响半径**：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:70` 的「使用单位数 4,408」不是全局去重口径；本档全量去重为 2,204 家公司。

---

## 7. 实验规格（全部 `not_run`，交 lead 统一测试通道）

| id | 验证什么 | 最小做法 | 预期判读 |
|---|---|---|---|
| **AND-T1-operand-truth** | #102816 是否真为布尔与；A/B 是否可交换；是否幂等 | 克隆 `Company_T34_85M #53657` 的 Label selector #70656 与 filter #81169；建 9 条单 filter 变体（全用克隆 filter）：a #94109（对照）；b #102816；c 克隆 #102816.A→#47302（AND(P11==1,Bool23)）；d 克隆 A/B 互换；e 克隆 B→#47303（AND(P11==2,P11==2)）；f 克隆 A→#47303、B→#47302（互斥，预期恒假）；g #47302；h #47303；i #47305。进军械库公司列表/牌组与实战部署/重部署看 Label。 | 若为布尔与且 P11 只有 1/2：f 永不出；e≡h；d≡b；a 等值 OR(b,g)；c 只在 g 出现且 Bool23 为真时出现（c 出现而 g 不出现→不是与）。若 a/b/d/e/f 违反 → 非标准 AND、顺序敏感或 Bool(P23) 读法错。 |
| **AND-T2-label-bool23-gate** | Bool(P23) 是否真的门控 2,204 家 Label；P11=2 的实际表现 | 克隆 T-34 公司 Label 链。对照 filter：A 原样 #94109；B 只 #47303；C 只 #47302；D #47305（OR 1/2）；E 只 #102816。在军械库公司列表/牌组、实战选择/部署/重部署等上下文记录 Label（名称/图标/兵牌）显隐。 | A 与 B 在某上下文不同 → Bool23 门控真实；A 与 B 处处相同 → Bool23 在该处恒真或 B 分支无效果；E 若载入即异常 → filter.Condition 直挂 AND 有约束。C/D 用来标定 P11=1/2 场景。 |
| **AND-T3-order-and-direct-use** | A/B 顺序（交换）与 AND 直挂 filter.Condition 的兼容性 | 克隆公司 Label 的 filter #81169：A `Condition=#102816`（直挂 AND）；B #94109（原式对照）；C 新 OR{#102816,#47302}（按原式重建）；D 新 OR{#47302,#102816}（OR 的 A/B 交换）；E 新 AND{#108459,#47303}（AND 的 A/B 交换）；F 新 OR{#102816,#102816}（同支重复）。军械库/实战看 Label、看日志。 | 期望 A 直挂可用且 A≡E≡F；B≡C≡D。若 A 载入失败、B/C/D 不等或 E/F 不等 → 有顺序/结构约束或直挂 AND 不被接受。 |
| **AND-T4-malformed-operands** | 缺槽/错类/自环/AND→AND 的加载边界（低优先；只丢弃副本） | (a) 删 B；(b) B→TModuleSelectorFilter #81169（错类）；(c) A→#94109 或自身；(d) A→#102816 自身（自环）；(e) AND→AND（A/B 为克隆 AND）。分别挂到克隆 filter → 克隆 Label selector。看 NDF 载入/启动：拒绝/日志/崩溃。 | 仅作防御/校验，不用于设计新条件。 |
| **AND-T5-clone-isolation-and-deep-clone** | 克隆隔离 + deep_clone 缺口 | 在副本里把 #70656→#81169→#94109→#102816→#47303/#108459 全链克隆重指；只改克隆 AND.A 为 #47302（或克隆叶 ParamValue）；挂到克隆公司 Label selector。另用 `core/deep_clone.py` clone Company_T34_85M（若支持 TUniteDescriptor），检查克隆 selector.Selection 是否仍指原 #81169/#94109。 | 原 2,203 家不变、克隆生效 → 隔离成功。deep_clone 后仍共享（预期：filter/condition 不在 CLONE_CLASSES）→ 必须手工克隆 filter+OR+AND+leaves。 |

> 本表与 TModuleSelectorFilter 的 TF1–TF6、OR 档的 OR-T1–T5 不冲突：TF 关注 Descriptor/命中回退，OR-T 关注 OR 组合；本表专测 **AND 自己的真值、Bool23 门控、直挂/顺序/非法形状、克隆隔离**。

---

## 8. 未决问题（open questions）

1. **AND 的求值行为**：类名/RTTI/写法支持「A 与 B」，但求值顺序、是否短路、何时求值（载入 / 筛选 / 每次刷新）均无实机证据。
2. **ParamId=23 是什么布尔开关？** `ParamEquals_Boolean #108459` 只有 `ParamId`、没有 `ParamValue`；比较的是「值为真」「存在」「不等于 0」还是默认 true？在哪一界面/阶段为真，未知。
3. **ParamId=11 的 1/2 分别是什么场景/上下文**（军械库 / 战场 / 生成对象）？与 #94109 的 P11==2 分支结合后，实际哪个阶段会看 Bool23 未见实机。
4. **为什么 Label 规则需要 `OR(AND(P11==2,Bool23), P11==1)`？** 23 个 FOB 公司 Label 为什么只用 #34407（P11==1）？1 个 Label 直挂 `TWargameLabelModuleDescriptor #114235` 的原因？
5. **能否让 `TModuleSelectorFilter.Condition` 直接指向 #102816**（AND 作为根）？原版 `used_by_filters=0`，无样本；类型上属同族，引擎是否接受、行为是否等价于用 OR 包裹未知。
6. **只有一个 AND 实例**：能否新建 AND(整数叶,整数叶)、AND(布尔叶,布尔叶)、AND→AND 嵌套、缺 B、3 元以上？无原版样本；引擎是否校验、加载失败/崩溃未知。
7. **#102816 的实际可达性**：Bool(P23) 在 P11==2 时是否可能为假？若恒为真，这个 AND 分支就是冗余（但 #94109 仍保留结构）；若为假，哪些公司 Label 会隐藏？未知。
8. **Label 条件命中后的行为**：filter #81169 与 OR #94109 都没有 Descriptor；命中时是否就回退 Default、未命中时 Label 是否被禁用（或仍回退 Default），属 `TModuleSelectorFilter` 的未决语义，AND 数据不能回答。
9. **Boolean 条件能否给 ParamId=23 以外的值、或用未序列化的默认值？** EXE RTTI 还有 `_NOT` / `_FlagMatch` / `ParamEquals_Float/String/WString` 等未实例化类（`re_rtti.txt:7315-7326`）；能否新建未知。

---

## 9. 它不在哪里 / 不要在哪里找

- 它不在 `TModuleSelector.Selection` 的直接值里（Selection 的元素是 `TModuleSelectorFilter`；AND 在 filter.Condition 的子树里，隔两层）。
- 它不在 `TModuleSelectorFilter` 的直接引用目标里：全库 2,248 个 filter 的 `Condition` 只直接指 #47302 / #47303 / #47305 / #94109（#102816、#108459 均为 OR 的后代）。
- 它不在 T-34 地面单位 `Unit_T34_85M #19914` 的任何链上（只有 T-34 **公司** `Company_T34_85M #53657` 的 Label 链）。
- 它不在 `data/editor/project.json` 中（project 只有 Unit_T34_85M、6 个 filter、2 个 Integer 叶、1 个 OR #47305；没有 AND / Boolean / #94109）。
- 它不在 AI 通用策略序列条件里（那是 `TSequenceCondition_And`，字段 Condition1/Condition2）。

---

## 10. 证据、来源与方法

### 10.1 关键证据（只读重算，2026-12-22）

- 全库 `data/ndf/everything.ndfbin`：375 类 / 126,019 对象 / 1,996 属性定义；`TModuleSelectorCondition_AND` 恰好 **1** 个对象 #102816；类索引 **225**；A(pid 1372)、B(pid 1373) 均为 `ObjectReference`，**1/1 填满**；每对象 2 属性；`top=false`；无 `ClassNameForDebug`。
- `schema_reference.json`：AND objects=1、A/B used=1 total=1 fill=1.0；A→ParamEquals_Integer、B→ParamEquals_Boolean。`schema_audit.json` → conditions：#102816 `used_by_filters=0`；#94109 `used_by_filters=1`。
- 唯一实例全值：#102816.A=#47303 `ParamEquals_Integer{ParamId=11, ParamValue=2}`；#102816.B=#108459 `ParamEquals_Boolean{ParamId=23}`；#108459 类仅 ParamId（pid 1411，Int32）；#102816 出边 2、入边 1。
- 全对象 ObjectReference 递归扫描（与 OR 档同口径 **385,765 条 / 120,561 个目标**）：入 #102816 仅 1 条 = **#94109.A**（TModuleSelectorCondition_OR）；无 TModuleSelectorFilter 直引；无其它类/属性/列表引用。入 #108459 仅 1 条 = #102816.B。
- 祖先链：#102816 ← #94109.A；#94109 ← `TModuleSelectorFilter #81169.Condition`（唯一）；#81169 被 **2,194** 个 `TModuleSelector.Selection[0]` 引用 → **2,204** 条 `TUniteDescriptor.Modules["Label"]` → **2,204** 个不同 TUniteDescriptor。
- 下游 #81169：2,194 个 selector 的 ControllerName 全 `LabelController`、Selection 长度全 1 且只有 #81169、Default 全 `TWargameLabelModuleDescriptor`（2,194 个不同 Default）；2,184 个 selector 各 1 家、10 个各 2 家（#62796/#69409/#74240/#74859/#74900/#76554/#77531/#77939/#79521/#79910）。
- Label 槽覆盖：TUniteDescriptor 的 `Modules["Label"]` 共 **2,228** 条 = #81169/#94109 **2,204**（98.92%）+ 共享 selector `#81100 → #34407 → #47302`（P11==1）**23** + 直挂 `TWargameLabelModuleDescriptor #114235` **1**。TUniteDescriptor 总数 2,641；经 #94109 的 2,204 家占 **83.45%**。
- 条件对象全表（6 对象 / 4 类）：AND 1（#102816{A=#47303,B=#108459}）、OR 2（#47305{A=#47302,B=#47303}、#94109{A=#102816,B=#47302}）、ParamEquals_Integer 2（#47302{11,1}、#47303{11,2}）、ParamEquals_Boolean 1（#108459{23}）。入边闭合：#47302 19 = 17 filter + #47305.A + #94109.B；#47303 2,231 = 2,229 filter + #47305.B + #102816.A；#47305 1=#34410；#94109 1=#81169；#102816 1=#94109.A；#108459 1=#102816.B。
- 全库 2,248 个 `TModuleSelectorFilter`、10,918 个 `TModuleSelector`、13,122 条 Selection 边、61,797 个 selector 目标模块槽（所有 Modules 条目 78,247，含直挂）；TUniteAuSolDescriptor 2,204、TUniteDescriptor 2,641。
- T-34：`Company_T34_85M #53657`（TUniteDescriptor；Descriptor_Company_T34_85M）`Modules["Label"]` → TModuleSelector #70656 → `Selection=[#81169]` → #94109 → A #102816；Default #87907。`Unit_T34_85M #19914`（TUniteAuSolDescriptor）的 20 个 selector / 21 条 Selection 链接经 6 个 filter，均不含 #102816：12 条经 #34410→#47305；#34407×5、#41575、#34635、#34428、#34429。
- WSD：11 个 rd_mod `.unit.wsd` 含 `TModuleSelectorCondition_AND`（如 `XJU9_ZTZ_99A_CHI.unit.wsd:1196-1215`），全部在 Label 的 OR 里，模式都是 `AND(A=ParamEquals_Integer(11,2), B=ParamEquals_Boolean(23))`；局部 `@object_N` 去重后为全库 1 个 AND。
- editor：`data/editor/project.json` 206 modules、1 个 unit `Unit_T34_85M`；6 个 filter（34407/41575/34410/34635/34428/34429）；condition modules 只有 47302/47303/47305；无 94109/102816/108459；无 add-filter/condition op；`deep_clone.CLONE_CLASSES` 含 TModuleSelector 但不含 TModuleSelectorFilter/condition 类。
- RTTI：`TModuleSelectorCondition` / `Operand` / `_AND` / `_OR` / `_NOT` / `ParamEquals` / `ValueType<int,bool,float,string,wide string>` / `FlagMatch` 均存在（`re_rtti.txt:7301-7326`）；#102816 是 `_AND` 的唯一 NDF 实例。`GraphEquivalence.h:76-78` 把 AND/OR/Integer/Boolean 条件列入 CopySafe 类表。
- 旧浅层档 `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:70` 记 AND 1 对象、2 属性、clone；使用单位数 4,408（不去重；本档规范口径 2,204 家）。旧 bigmek `class_schema*.json` 同样只给 A、B 两 ObjectReference，Boolean 叶只给 ParamId。

### 10.2 来源清单

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）；`docs/modules/00-overview.md` L64；`docs/modules/05-identity-logic.md` L229–247；`docs/modules/06-misc.md` L29。
- `data/reports/schema_reference.json` → `TModuleSelectorCondition_AND`（objects 1；A/B 1/1）及 `ParamEquals_Boolean` / `_Integer` / `_OR`、`TModuleSelectorFilter`、`TModuleSelector`；`data/reports/schema_audit.json` → conditions。
- `docs/modules/deep/TModuleSelectorCondition_OR.json` / `.md`（batch29）；`TModuleSelectorCondition_ParamEquals_Integer.json` / `.md`（batch30）；`TModuleSelectorFilter.json` / `.md`（batch7）；`TModuleSelector.json` / `.md`（batch1）；`TCompanyUnitModuleDescriptor.md` L269。
- `docs/NDF_DATA_GRAMMAR.md` §4.3 L273–294；`docs/UNIT_SCHEMA.md` L475–476 / L547 / L550；`docs/UNIT_AUTHORING_GUIDE.md` §3.2 / §4.6；`docs/SCRIPTING.md` L195, 257–259。
- `data/ndf/everything.ndfbin` 全量只读重算（SHA-256 `6b829a65…`；%TEMP% 脚本）；`data/editor/project.json`；`core/deep_clone.py:19-32`；`core/schema_audit.py:258-305`。
- `archive/shelved/reverse_engineering/re_rtti.txt` L7301–7326；`archive/research/WRG-Patcher-src/src/ndf/classification/GraphEquivalence.h` L74–78。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L1196–1215（11 个同型 WSD）。
- `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md` L60–79；`DATA_MODEL.md:236`；`tank_model_creation.md:168`；`development/logs/2026-12-08-model-refinement.md:65`。
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:70`；`archive/shelved/tools_legacy/editor_zh_labels.py:277`；`archive/shelved/bigmek_data/schema/class_schema*.json`。
- WGRD-Mod-Toolkit `parameters/*.md`：ModuleSelectorCondition / ParamEquals / ParamId 0 命中（查过 units.md 等）。
- 网络：`web_search` 查 `"TModuleSelectorCondition_AND"`、`"TModuleSelectorCondition ParamId"`、`"Wargame Red Dragon TModuleSelectorFilter"` —— 无相关社区文档；[TK3600 Wargame-Red-Dragon-modding-wiki cheat sheet](https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets) 只提「all selectorconditions」做 top objects，未解释 ParamId / AND。

### 10.3 方法与边界

- 只读：`data/ndf/everything.ndfbin`；%TEMP% 脚本重算；未改 NDF、未改其它文件、未启动游戏。
- 引用统计用全对象递归遍历（ObjectReference / List / Map / MapList），并手动重算「#102816 → #94109 → filter → selector → Modules」路线；Module 槽按 `Modules` List 的 `T_MAP` key 取（槽名）。
- 结构、计数、引用：**确定**；「A、B 求布尔与」「Bool(P23) 为真时成立」「P11 是场景上下文」是**推测**，等待 AND-T1/T2/T3 实测。
- 本档案的 JSON：`data/modules/deep/TModuleSelectorCondition_AND.json`（含完整 `instance_catalog`、`condition_family`、`truth_table`、`sharing`、`data_snapshot`、`editor_state`、`tests`）。
