# TModuleSelectorCondition_OR · 模块选择器条件·或（filter 条件树的二元 OR 复合节点）（深度档案）

> 状态：`needs_test`（结构 / 字段 / 计数 / 引用已全量复核；运行时语义未测） · 置信度：**确定**（结构、计数、引用）/ **推测**（布尔或语义） · 作者：`deep-cond-or` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性定义）只读重算；`data/reports/schema_reference.json`；`data/reports/schema_audit.json`；`archive/shelved/reverse_engineering/re_rtti.txt`；仓库文档与社区检索（详见 §10）。
> **没有启动游戏；tests 全部是待执行的实验规格（not_run）。**

---

## 0. 一句话

`TModuleSelectorCondition_OR` 是模块选择器 filter 条件树里的**二元「或」复合节点**：只有 **A、B** 两个 `ObjectReference` 属性，各指向另一个 `TModuleSelectorCondition_*` 对象。全库只有 **2 个实例**：

- **#47305** = `(ParamId[11] == 1) OR (ParamId[11] == 2)` → filter **#34410** → **3,741 个 selector** → **36,327 条模块槽** → **4,486 个单位**（21 种控制器）。
- **#94109** = `((ParamId[11] == 2) AND Bool(ParamId[23])) OR (ParamId[11] == 1)` → filter **#81169** → **2,194 个 Label selector** → **2,204 条 `Modules["Label"]`** → **2,204 个 `TUniteDescriptor` 公司**。

全库 6 个 condition 对象（4 个类）**恰好就是这两个 OR 根及其全部后代**：`#47305`、`#94109`、`#47302`、`#47303`、`#102816`、`#108459`。两个 OR 每个都只被 **1 个 filter 的 `Condition`** 引用（分别 1 个），但它们通过共享 filter → 共享 selector 放大到全库过半 selector。

**字段是 A、B，不是 Condition1 / Condition2**（`Condition1`/`Condition2` 属于另一棵树上的 `TSequenceCondition_Or`）。

---

## 1. 它做什么：条件树里的 OR 复合节点

### 1.1 对象图里的位置（两个真实样本）

**#47305（T-34 的 WeaponManager 槽，最典型）：**

```text
Unit_T34_85M #19914.Modules["WeaponManager"]
  → TModuleSelector #28612
        ControllerName = "WeaponManagerController"
        Selection      = [ TModuleSelectorFilter #34410
                              Condition → TModuleSelectorCondition_OR #47305
                                  ├─ A → TModuleSelectorCondition_ParamEquals_Integer #47302
                                  │        ParamId=11, ParamValue=1        (P11 == 1)
                                  └─ B → TModuleSelectorCondition_ParamEquals_Integer #47303
                                           ParamId=11, ParamValue=2        (P11 == 2)
                           ]                          ← 没有 Descriptor
        Default        → TWeaponManagerModuleDescriptor #41579
```

**#94109（T-34 所属公司的 Label 槽）：**

```text
Company_T34_85M #53657.Modules["Label"]
  → TModuleSelector #70656
        ControllerName = "LabelController"
        Selection      = [ TModuleSelectorFilter #81169
                              Condition → TModuleSelectorCondition_OR #94109
                                  ├─ A → TModuleSelectorCondition_AND #102816
                                  │        ├─ A → ParamEquals_Integer #47303   (P11 == 2)
                                  │        └─ B → ParamEquals_Boolean #108459  (ParamId=23；无 ParamValue)
                                  └─ B → ParamEquals_Integer #47302            (P11 == 1)
                           ]                          ← 没有 Descriptor
        Default        → TWargameLabelModuleDescriptor #87907
```

- **它做什么**：OR 自身不携带控制器名、数值、描述符或槽名。它只在 `TModuleSelectorFilter.Condition` 处被求值：A、B 是两棵条件子树（或叶子）的引用，按类名与 RTTI 的读法是 **A 真或 B 真则条件为真**。它的结果只影响所在 filter 是否命中。
- **它不做什么**：不直接选模块、不参与 `TModuleSelector.ControllerName` 分派、不携带 `Descriptor`、不是升级链、不是 AI 序列条件。
- **两个使用者 filter 都没有 Descriptor**（#34410 / #81169 各自只有 `Condition` 一个属性）。所以 OR 的真值只是 filter 的「命中/未命中」门；命中后的行为（沿用 Default 还是存在门）是 `TModuleSelectorFilter` 的未决语义。

### 1.2 条件类家族与词表闭合（全库 6 对象 / 4 类）

| 对象 id | 类 | 属性全值 | 表达式（按公式读法） | 直接被 filter 引用 | 全库入边 | 在 OR 树里的角色 |
|---:|---|---|---|---:|---:|---|
| **#47305** | `TModuleSelectorCondition_OR` | A=#47302, B=#47303 | `(P11 == 1) OR (P11 == 2)` | 1 | 1 | 根（flat，2 叶） |
| **#94109** | `TModuleSelectorCondition_OR` | A=#102816, B=#47302 | `((P11 == 2) AND Bool(P23)) OR (P11 == 1)` | 1 | 1 | 根（嵌套 1 个 AND，3 叶） |
| #47302 | `TModuleSelectorCondition_ParamEquals_Integer` | ParamId=11, ParamValue=1 | `P11 == 1` | 17 | 19 | #47305.A、#94109.B |
| #47303 | `TModuleSelectorCondition_ParamEquals_Integer` | ParamId=11, ParamValue=2 | `P11 == 2` | 2,229 | 2,231 | #47305.B、#102816.A |
| #102816 | `TModuleSelectorCondition_AND` | A=#47303, B=#108459 | `(P11 == 2) AND Bool(P23)` | 0 | 1 | #94109.A（内部节点） |
| #108459 | `TModuleSelectorCondition_ParamEquals_Boolean` | ParamId=23（**只有 ParamId，没有 ParamValue**） | `Bool(P23)`（推测读法） | 0 | 1 | #102816.B（叶子） |

- **词表闭合**：`data/ndf/everything.ndfbin` 的 6 个 condition 对象全部是上述 6 个；4 个非 OR 对象全部是这两个 OR 的后代。不存在与 OR 无关的条件对象。
- **入边账**：#47302 的 19 = 17 filter + #47305.A + #94109.B；#47303 的 2,231 = 2,229 filter + #47305.B + #102816.A；#102816 的 1 = #94109.A；#108459 的 1 = #102816.B；#47305 / #94109 各 1 = 各自 filter 的 `Condition`。全部闭合，没有其它类引用条件对象。
- **叶节点计数**（全部 condition 树）：`ParamId=11` 叶 2,250 个（值 1→19、值 2→2,231），`ParamId=23` 叶 1 个（只在 #94109 的 AND 分支）。所有 filter 的条件都包含至少一个 `ParamId=11` 比较。

### 1.3 容易混淆的邻居

| 名字 | 是什么 | 字段 | 区别 |
|---|---|---|---|
| `TModuleSelectorCondition_OR`（本类） | 模块选择器 filter 条件的二元 OR | **A、B**；2 个对象；2 属性 | 本类 |
| `TModuleSelectorCondition_AND` | 同一棵 filter 条件树的二元 AND | A、B；1 个对象 #102816 | 只被 #94109.A 引用；没有 filter 直接用它 |
| `TSequenceCondition_Or` | **AI 通用策略**状态转移条件树的 OR | **Condition1、Condition2**；1 个对象 | 另一棵树，字段名不同；`TSequenceCondition_And` 有 34 个对象 |
| `TSequenceCondition_And` | AI 通用策略条件树的 AND | Condition1、Condition2；34 个对象 | 与单位模块选择器无关 |
| `TModuleSelectorCondition_NOT` / `_FlagMatch` / `ParamEquals_Float/String/WString` | EXE RTTI 中存在、NDF **未实例化** | — | 不能假定可新建（无原版样本） |

---

## 2. Schema 与全库数据画像（只读重算，2026-12-22）

### 2.1 声明属性：2 个，2/2 全填

| 属性 | 属性 id | 类型 | 填充 | 作用 |
|---|---:|---|---:|---|
| **A** | 720 | `ObjectReference` → `TModuleSelectorCondition_*` | 2/2 | 左／第一个操作数 |
| **B** | 721 | `ObjectReference` → `TModuleSelectorCondition_*` | 2/2 | 右／第二个操作数 |

- 类索引 124；2 个对象；每个对象恰 2 个属性；**没有**其它声明属性；没有 `ControllerName` / `Descriptor` / 数值 / 字符串字段。
- 2 个对象都**不是 top 对象**（`top=false`），也没有 `ClassNameForDebug`（只能凭对象 id / 引用路径找到）。
- `data/reports/schema_reference.json` 的 A/B 是 auto-full 直译（「A（直译）」「B（直译）」），没有人工注；本档案的「左右操作数」是依据类名 + RTTI 的推断。
- 4 个 OR 槽的目标类：`ParamEquals_Integer` ×2（#47305.A/B）、`AND` ×1（#94109.A）、`ParamEquals_Integer` ×1（#94109.B）。**A 接过 AND 子树（1 次），B 只接过叶子（2 次）**——样本量 2，没有证据说明槽位有顺序或深度约束。
- `TModuleSelectorCondition` / `TModuleSelectorConditionOperand` 只是 EXE RTTI 里的基类名（`re_rtti.txt:7315-7316`），不是 375 个 NDF 类之一。

### 2.2 两个实例全值

```jsonc
// #47305  (TModuleSelectorCondition_OR; 2 props)
{ "A": {"$ref": "#47302"}, "B": {"$ref": "#47303"} }
// #47302 = ParamEquals_Integer { ParamId: 11, ParamValue: 1 }
// #47303 = ParamEquals_Integer { ParamId: 11, ParamValue: 2 }

// #94109  (TModuleSelectorCondition_OR; 2 props)
{ "A": {"$ref": "#102816"}, "B": {"$ref": "#47302"} }
// #102816 = AND { A: #47303 (11 == 2), B: #108459 (ParamEquals_Boolean, ParamId=23) }
// #47303 = ParamEquals_Integer { ParamId: 11, ParamValue: 2 }
// #47302 = ParamEquals_Integer { ParamId: 11, ParamValue: 1 }
```

| | #47305 | #94109 |
|---|---|---|
| A | #47302 `ParamEquals_Integer{11,1}` | #102816 `AND{#47303{11,2}, #108459{ParamId=23}}` |
| B | #47303 `ParamEquals_Integer{11,2}` | #47302 `ParamEquals_Integer{11,1}` |
| 树形状 | 2 叶 / 深度 1 / OR=1 / AND=0 | 3 叶 / 深度 2 / OR=1 / AND=1 |
| 直接入边 | `TModuleSelectorFilter #34410.Condition` | `TModuleSelectorFilter #81169.Condition` |
| 唯一 filter 是否带 Descriptor | 否 | 否 |
| 下游 selector | 3,741 | 2,194（全 `LabelController`） |
| 下游模块槽 | 36,327 | 2,204（全 `Label`） |
| 下游单位 | 4,486（2,204 地面 + 2,282 公司） | 2,204 公司 |
| controller 数 | 21 | 1（`LabelController`） |

### 2.3 真值轮廓（公式级推导，不是实机结果）

按「`ParamEquals_Integer` 比较参数 == 字面值；`ParamEquals_Boolean` 在 `Bool(P23)` 为真时成立」的读法：

| P11 | P23（布尔） | #47305 | #94109 |
|---:|---|---|---|
| 1 | false | **true** | **true** |
| 1 | true | **true** | **true** |
| 2 | false | **true** | **false** |
| 2 | true | **true** | **true** |
| 其它值（如 3） | 任意 | false | false |

- 数据里所有 `ParamId=11` 的叶只有 **1 / 2**；若运行时也只有这两个值，**#47305 对已观测上下文恒真**（这就是它被当「两场景都生效」的原因），**#94109 在 11=1 恒真、在 11=2 取决于 `Bool(P23)`**。
- 两个 OR 的 filter 都没有 `Descriptor`；真值不改变选用哪个描述符，只决定 filter 是否命中。命中后的语义（落回 Default / 存在门）未验证。
- `Bool(P23)` 的比较值未知：`ParamEquals_Boolean #108459` 只声明 `ParamId`，没有 `ParamValue`；「为真」只是最自然的读法。

---

## 3. 引用关系与影响半径（全对象递归扫描）

### 3.1 直接入边 / 出边

| 对象 | 直接入边（唯一） | 出边 |
|---|---|---|
| #47305 | 1 条：`TModuleSelectorFilter #34410.Condition` | A→#47302，B→#47303 |
| #94109 | 1 条：`TModuleSelectorFilter #81169.Condition` | A→#102816（AND），B→#47302 |

- 全库 385,765 条 ObjectReference 引用（120,561 个目标）中，指向 #47305 的只有 1 条、指向 #94109 的只有 1 条；均来自 `TModuleSelectorFilter.Condition`，**没有**来自 selector、描述符或其它类的边。
- 直接引用两个 OR 的 filter 各 1 个；2,248 个 filter 中只占 **2 个（0.089%）**。不存在「同一 filter 引用两个 OR」或「一个 OR 被两个 filter 共用」的情况。
- 条件图是一个无环有向图（DAG）：两棵 OR 树共享 #47303/#47302 叶子（#47303 同时是 #47305.B 与 #102816.A；#47302 同时是 #47305.A 与 #94109.B）。

### 3.2 间接影响半径（经 filter → selector → unit）

| 路径 | #47305 经 #34410 | #94109 经 #81169 |
|---|---:|---:|
| filter | 1 | 1 |
| selector | **3,741**（10,918 的 34.26%） | **2,194**（20.10%） |
| Selection 边 | 3,741 | 2,194 |
| controller 种类 | **21** | 1（LabelController） |
| 模块槽 | **36,327**（61,797 的 58.78%） | **2,204**（3.57%） |
| 单位 | **4,486**（4,845 的 92.59%） | **2,204**（45.49%；全是公司） |
| 单位类 | TUniteAuSolDescriptor 2,204（全部）+ TUniteDescriptor 2,282 | TUniteDescriptor 2,204 |
| 模块槽按单位类 | 地面 27,134 + 公司 9,193 | 公司 2,204 |

- **两个 OR 合计**：5,935 / 10,918 selector（**54.36%**）、5,935 / 13,122 Selection 边（**45.23%**）、38,531 / 61,797 模块槽（**62.35%**）、4,486 / 4,845 单位（**92.59%**）。
- 每个使用 #34410 或 #81169 的 selector，其 `Selection` 长度都是 **1** 且只有该 filter。**没有 selector 同时引用两个 filter**（交集 0）。
- #81169 的 2,204 家公司**全部**也通过 #34410 用到 #47305（单位集合交集 = 2,204）。所以 #94109 的下游单位是 #47305 下游单位的子集。

### 3.3 #34410（#47305 的唯一 filter）—— 21 种控制器

| ControllerName | selector 数 | 对应典型槽名 |
|---|---:|---|
| WeaponManagerController | 2,008 | WeaponManager |
| MouvementHandlerController | 559 | MouvementHandler |
| MissileCarriageController | 489 | MissileCarriage |
| FuelController | 281 | Fuel |
| DamageController | 209 | Damage |
| IAStratController | 78 | IAStratModule |
| ScannerController | 26 | Scanner |
| ModernWarfareOrderableController | 24 | ModernWarfareOrderable |
| VisibilityController | 20 | Visibility |
| ModernWarfareSupplyController | 18 | Supply |
| CriticalEffectController | 9 | CriticModule |
| HaloController | 5 | Halo |
| StateEngineController | 4 | StateEngine |
| TransporterController | 3 | Transporter |
| CommandManagerController | 2 | CommandManager |
| TargetCoordinatorController | 1 | TargetCoordinatorModule |
| InflammableController | 1 | Inflammable |
| CapturableController | 1 | Capturable |
| AttacheAeroportController | 1 | AttacheAeroport |
| ScannerConfigurationController | 1 | ScannerConfiguration |
| GroupableUnitController | 1 | GroupableUnit |

- 模块槽分布（条）：IAStratModule 4,454；StateEngine 4,454；Damage 2,259；TargetCoordinatorModule 2,227；Inflammable 2,227；Visibility 2,227；Halo 2,227；Scanner 2,227；ModernWarfareOrderable 2,227；GroupableUnit 2,227；CriticModule 2,204；MouvementHandler 2,204；WeaponManager 2,008；Fuel 1,730；MissileCarriage 489；Transporter 287；AttacheAeroport 279；CommandManager 163；Supply 92；Capturable 92；ScannerConfiguration 23。
- 21 种控制器与 23 个 Default 描述符类：`TWeaponManagerModuleDescriptor` 2,008、`TMissileCarriageModuleDescriptor` 489、`TFuelModuleDescriptor` 281、`TMouvementHandlerAirplaneDescriptor` 279、`TMouvementHandlerLandVehicleDescriptor` 211、`TModernWarfareDamageModuleDescriptor` 209、`TIAStratModuleDescriptor` 78、`TMouvementHandlerHelicopterDescriptor` 69、`TModernWarfareScannerModuleDescriptor` 26、`TModernWarfareOrderableModuleDescriptor` 24、`TVisibilityModuleDescriptor` 20、`TModuleModernWarfareSupplyDescriptor` 18、`TCriticalEffectModuleDescriptor` 9、`THaloModuleDescriptor` 5、`TStateEngineModuleDescriptor` 4、`TTransporterModuleDescriptor` 3、`TCommandManagerModuleDescriptor` 2，以及 6 个各 1 个的对象类。

### 3.4 #81169（#94109 的唯一 filter）—— Label

- 2,194 个 selector 的 `ControllerName` 全为 `LabelController`；`Default` 全为 `TWargameLabelModuleDescriptor`；每个 selector 的 `Selection=[#81169]`。
- 2,194 个 selector 中 **2,184 个各被 1 家公司引用、10 个各被 2 家引用**（共享 selector：#62796、#69409、#74240、#74859、#74900、#76554、#77531、#77939、#79521、#79910），合计 2,204 条 `Modules["Label"]`。
- **不是所有 Label 都走 OR**：`TUniteDescriptor` 的 Label 槽共 **2,228** 条——#81169→#94109 占 **2,204（98.92%）**；另有共享 selector **#81100** 经 filter **#34407**（仅 11=1）覆盖 **23** 条；还有 **1** 条直挂 `TWargameLabelModuleDescriptor #114235`。因此「Label 的条件=#94109」只对 98.92% 的 Label 槽成立，不能把 Label 一概而论。

### 3.5 共享怎样放大

- #47305 直接入度 1 的唯一 filter #34410 被 **3,741 个 selector** 共用；这 3,741 个 selector 中，3,061 个只被 1 个单位用、145 个被 2 个、74 个被 3 个、70 个被 4 个、32 个被 5 个……最长尾处 **#58984（GroupableUnit）、#20863（Inflammable）、#20861（TargetCoordinator）各被 2,227 个单位引用**。
- #94109 直接入度 1 的唯一 filter #81169 被 2,194 个 Label selector 共用；其中 10 个 selector 各被 2 家公司共用。
- 结论：**直接入度 = 1 绝不等于可以原地改**。改 1 个 OR 对象，等于改全库 54.36% 的 selector 的条件树入口。

### 3.6 T-34 链

- `Unit_T34_85M #19914`（`TUniteAuSolDescriptor`）的 25 个 `Modules` 中，**12 个 selector** 的 `Selection=[#34410]`，即经 #47305 取条件：
  - `CriticModule #20888`、`TargetCoordinatorModule #20861`、`Inflammable #20863`、`Visibility #20867`、`WeaponManager #28612`、`Damage #21116`、`Halo #20871`、`MouvementHandler #22640`、`Fuel #28607`、`Scanner #20875`、`IAStratModule #21184`、`StateEngine #20880`。
- 公司 `Company_T34_85M #53657`（`TUniteDescriptor`）的 `Label` selector **#70656** → `Selection=[#81169]` → #94109 → Default `#87907`。
- T-34 本体**不直接**用 #94109；它只在公司 Label 链上。T-34 也**不直接**引用 OR 对象（对象层级是 selector→filter→OR，隔了两层）。

---

## 4. 典型样本（含 WSD 写法）

### 4.1 二进制样本：两个 OR 的全值

见 §2.2；对应 filter / selector / 下游计数见 §2.2、§3.2。

- #47305 的典型下游：`TModuleSelector #28612`（WeaponManager，`Selection=[#34410]`，`Default=#41579`）。
- #94109 的典型下游：`TModuleSelector #70656`（Label，`Selection=[#81169]`，`Default=#87907`）。
- 被最多单位复用的 selector（#34410 路径）：`#58984` GroupableUnit、`#20863` Inflammable、`#20861` TargetCoordinatorModule，各 2,227 个单位。

### 4.2 WSD 源里的 OR 写法（rd_mod 的 `XJU9_ZTZ_99A_CHI.unit.wsd`）

**#47305 等价写法**（一个普通 selector，第 88-99 行）：

```text
CriticModule = @object_9 TModuleSelector (
    ControllerName : t07 = 'CriticalEffectController'
    Selection : t11 = [
        @object_10 TModuleSelectorFilter (
            Condition : t09 = @object_11 TModuleSelectorCondition_OR (
                A : t09 = &object_3
                B : t09 = &object_5
            )
        )
    ]
    Default : t09 = &"CriticalEffectModule_Chenilles"
)
```

同一份 WSD 里 `&object_3` / `&object_5` 是前面 TypeUnit selector 的两个 `ParamEquals_Integer` 条件（ParamId=11，ParamValue=1/2）。**WSD 用引用（甚至内联对象树）表达 A/B，不是数值。**

**#94109 等价写法**（公司 Label，第 1199-1215 行，缩写）：

```text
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
```

**注意计数口径**：WSD 是每单位一份局部对象（同一份 WSD 里有 `@object_11`、`@object_4`、`@object_19` 三个 `TModuleSelectorCondition_OR`）；合并/去重进 `everything.ndfbin` 后，全库只剩 **#47305、#94109 两个全局对象**。共享统计必须用 `.ndfbin`。

### 4.3 可复用的最小模板（如要新建一个 OR 条件）

```text
TModuleSelectorFilter                      ← 克隆一个已有 filter（不要改 #34410/#81169）
  Condition → TModuleSelectorCondition_OR
      A → TModuleSelectorCondition_ParamEquals_Integer { ParamId=11, ParamValue=1 }
      B → TModuleSelectorCondition_ParamEquals_Integer { ParamId=11, ParamValue=2 }
```

- 若只是复用原规则：把完整克隆/新建的 filter 的 `Condition` 直接指向现成 **#47305**（或 #94109）即可，不必新建 OR。
- 若要改某支的参数值/ID：克隆对应叶子（`#47302` 或 `#47303`，或 AND 子树）后重指。没有「A/B 置空」或「OR 列表」的原版样本。

---

## 5. 怎么用 / 怎么改

1. **定位**：`unit.Modules[槽]` → `TModuleSelector.Selection` → `TModuleSelectorFilter.Condition` → 看类名。字段是 **A / B**。要展开就看 A/B 指向的对象；A 可能是叶子（`ParamEquals_Integer`）也可能是内部节点（`AND`）。
2. **只读复用**（推荐）：
   - 要「11=1 或 2 两个场景都生效」：在克隆 filter 的 `Condition` 复用 **#47305**。
   - Label 的规则原样保留 **#94109**；不要为了简洁把它换成 #47305（P11=2 时语义可能变）。
   - **6 个 condition 对象全部只读**：#47302/#47303/#47305/#94109/#102816/#108459。它们被 2,248 个 filter（含子树）或彼此的条件树引用，均非私有。
3. **自定义 OR**（动手前读 §6 的坑）：
   1. 克隆 `TModuleSelectorFilter`（或新建一个 filter 对象）；
   2. 把 `Condition` 指向新的/克隆的 `TModuleSelectorCondition_OR`（或现成 OR）；
   3. 要改的叶子/子树克隆后再重指（如复制 #47302 改 `ParamValue`/`ParamId`；复制 #102816 改 A/B）；
   4. 把新 filter 放进克隆 selector 的 `Selection`；
   5. 确认 `ControllerName`/`Default` 等与 selector 仍匹配。
4. **只保留一支**：把 `filter.Condition` 直接换成对应子条件（#47302=仅 11=1；#47303=仅 11=2；#102816=11=2 且 Bool23），**不要**把 OR 的 A/B 清空或删掉一个槽。
5. **做三支/更多**：自然写法是 `OR(X, OR(Y, Z))`（OR 再套 OR），但 **原版没有 OR→OR 样本**（唯一的嵌套是 #94109.A 的 AND）；嵌套形状与加载验收见 OR-T3 / OR-T5。
6. **在 WSD 文本里**：`Condition : t09 = @object_N TModuleSelectorCondition_OR ( A : t09 = &object_X ; B : t09 = &object_Y )`，A/B 类型 token 是 `t09`（ObjectReference）；内联子树写法见 §4.2 的样本。WSD 局部对象数量不是全库对象数。
7. **当前 /unit 编辑链**：
   - `data/editor/project.json` 只有 1 个 OR（`tmoduleselectorcondition_or_47305` → A/B 指向 `...47302`/`...47303`）与 2 个 `ParamEquals_Integer`；**没有** #94109/#102816/#108459。
   - 没有添加/修改 `link.selection` 或条件对象的编辑器 op；`deep_clone.CLONE_CLASSES` 不含 `TModuleSelectorFilter` 与 condition 类（见 §6）。要让某单位有独立条件变体，需手工改 project JSON 或走 NDF/测试通道。
8. **校验思路**：改完检查 `selectors with Selection=[你的 filter]` 是否只覆盖你的克隆 selector；原 #34410 / #81169 的引用计数是否仍为 3,741 / 2,194；原 #47305 / #94109 的两个槽是否仍分别指原对象；没有新增对公共对象的引用。

---

## 6. 常见坑（TL;DR）

1. **两个 OR 都是全局共享对象，不能原地改**。#47305→3,741 selector / 36,327 模块槽 / 4,486 单位（21 控制器；全部 2,204 地面单位）；#94109→2,194 Label selector / 2,204 公司。直接入度 1 是「唯一 filter」的假象，filter 后面有数千共享 selector。
2. **子节点同样不能改**：#47302 入边 19、#47303 入边 2,231、#102816 入边 1（但位于 2,194 selector 的广播路径上）、#108459 入边 1。改任一 `ParamId`/`ParamValue` 都是全局语义修改；要改先克隆整条相关分支。
3. **字段名是 A、B**；`Condition1`/`Condition2` 属于 `TSequenceCondition_Or`（AI 通用策略，另一棵条件树，1 个对象）。不要与本类、`TModuleSelectorCondition_AND` 混用。
4. **只有二元、4 个 OR 槽全填（2/2）；无 3 元以上列表、无 OR→OR、无缺槽/空引用样本**。要做三支得嵌套 OR（无原版样本，未测）。
5. **#94109 ≠ #47305**：#94109 在 `P11=2` 时依赖 `Bool(P23)`；把 Label 的 #81169 条件换成 #47305 可能让 P11=2 且 Bool23=False 时的标签由隐藏变可见（未测，OR-T2）。
6. **`ParamEquals_Boolean #108459` 只有 ParamId=23、没有 ParamValue**；不要硬加 true/false 字段。`Bool(P23)` 是读法，不是已证事实。
7. **OR 的结果不等于「选哪个描述符」**：#34410/#81169 都没有 Descriptor。命中后是落回 Default 还是存在门、未命中是否禁用，都是 TModuleSelectorFilter 的未决语义。
8. **条件词表在 NDF 中封闭**：4 类 6 对象全部是这两个 OR 根或其后代。EXE RTTI 还有 `_NOT`/`_FlagMatch`/`ParamEquals_Float/String/WString`（re_rtti.txt:7315-7326）等未使用类；**不能假设**能新建这些类、新 ParamId/ParamValue 或任意 OR 组合会被加载。
9. **当前 /unit 工具链缺口**：`project.json` 只有 1 个 OR（#47305）；没有 add-filter/condition 的 op；`core/deep_clone.py:19-32` 的 `CLONE_CLASSES` 不含 `TModuleSelectorFilter` 与 condition 类——**深克隆后 `Selection` 仍指原共享 filter/condition**。手工改 project 的 #47305 同样会影响其所有引用者。
10. **不要把 `ParamId=11` 的 1/2 当升级等级**：这是场景/上下文轴（FPV 注释说 CreateSpawnedUnit 上下文=1；哪个是军械库、哪个是战场未钉死）。旧 `NDF_DATA_GRAMMAR.md:292` 的「像升级等级」是旧猜测，不是结论；OR 也与 `UpgradeRequire` 无关。
11. **WSD 的 OR 数量 ≠ 全库对象数**：rd_mod 的 `.unit.wsd` 每个单位可各自内联/定义 OR（XJU9 就有 @object_11/@object_4/@object_19），合并进 `everything.ndfbin` 后全局去重只剩 2 个对象。
12. **A/B 顺序、交换等价、短路、求值时机都未实测**；不要把两个叶子/一种形状当成唯一合法形状，也不要基于顺序假设写依赖。

---

## 7. 实验规格（全部 `not_run`，交 lead 统一测试通道）

| id | 验证什么 | 最小做法 | 预期判读 |
|---|---|---|---|
| **OR-T1-union-vs-leaves** | #47305 是否就是 `P11=1`、`P11=2` 两支的并集；顺带区分 1/2 | 克隆 `Unit_T34_85M` + WeaponManager selector #28612（原 `Selection=[#34410]`）。A：保留 #34410；B：克隆 filter 只接 #47302；C：只接 #47303；D：`Selection=[]`。进军械库与实战看武器面板/开火（或改用 Visibility/Halo 等低风险槽）。 | 若 A 在两场景都可用、B/C 各只在一场景 → OR=并集且 P11 只取 1/2。若 A 与 B/C 任一相同或只在一场景 → 需重读 OR/场景数。 |
| **OR-T2-label-bool23-truth** | #94109 各分支及 Bool23 门控 | 克隆 `Company_T34_85M #53657` 的 Label selector #70656。A 原样（#94109）；B `Condition=#47305`；C 仅 #47302；D 仅 #47303；E 仅 #102816；F 新 OR{A=#102816,B=#47303}。看公司 Label 在军械库/牌组的显隐与实战。 | A 在 11=2 隐藏而 B/D 显示 → Bool23 门控真实；A=B 处处相同 → 该场景 Bool23 为真或无关；C/D 判 1/2 场景。 |
| **OR-T3-order-arity-nesting** | 交换 A/B 是否等价；嵌套/重复槽是否可加载 | 以 #94109 模板做克隆条件：A 原样；B A/B 对调；C 嵌套 OR{A=#47302,B=新 OR{#47303,#47302}}；D OR(#47302,#47302)。分别挂到克隆 Label filter #81169。 | A/B 等价、C 在 11∈{1,2} 等价原式、D 等价仅 11=1；不一致 → 有顺序/结构约束。 |
| **OR-T4-clone-isolation-and-deep-clone** | 克隆隔离 + 当前 deep_clone 缺口 | 克隆 filter #34410、OR #47305、叶子 #47302/#47303；克隆 OR.A 改指 #47303（OR(2,2)）或改克隆叶子 ParamValue；挂到某个克隆 T-34 的 WeaponManager selector。检查原单位未变、新单位按改后真值变化；再用 deep_clone 克隆 T-34 看 Selection 是否仍指原 #34410/#47305。 | 原对象不变且 clone 生效 → 隔离成功；deep_clone 后仍共享 → 必须手工克隆 filter+OR+叶子。 |
| **OR-T5-malformed-operands** | 缺 B / 错类 / 自环的加载边界（低优先、只在丢弃副本） | 构造 (a) 只留 A 删 B；(b) B 指 TModuleSelectorFilter；(c) OR.A=自身；(d) OR→OR 嵌套（正例，同 OR-T3 C）。看 NDF 载入/启动是拒绝、日志报错还是崩溃。 | 仅作防御/校验用；结果不用于设计新条件。 |

> 与既有 TModuleSelectorFilter 档案的 TF1–TF6 不冲突：TF1/TF2/TF3 关注 Descriptor 覆盖、无 Descriptor 门控、未命中回退；本表专测 **OR 组合本身**（并集、Bool23 分支、顺序/形状、克隆隔离、非法操作数）。

---

## 8. 未决问题（open questions）

1. **布尔或的求值行为**：类名/RTTI/写法支持「A 或 B」，但求值顺序、是否短路、何时求值（载入/筛选时）、是否每次求值，均无实机证据。
2. **ParamId=11 的 1/2 各是什么场景**（军械库 / 战场 / 生成对象）？全库叶值只出现 1、2；FPV 注释说 CreateSpawnedUnit 上下文=1，但 1/2 的场景对应未钉死。若存在第三个值，#47305 会为假。
3. **ParamId=23 是什么布尔开关**？`ParamEquals_Boolean #108459` 只有 ParamId 没有 ParamValue，比较值如何表示？`Bool(P23)` 按「为真」读只是假设；#94109 在 11=2 时是否真依赖它、在哪一界面/阶段为真，未知。
4. **OR 的结构边界**：A/B 缺失、空引用、错误目标类（filter/descriptor）、自引用/环、OR→OR 嵌套——无原版样本；引擎是否校验、是否加载失败/崩溃未知（OR-T5）。
5. **filter 命中语义**：两个 OR 都只挂在无 Descriptor 的 filter 上。条件为假时模块回退 Default 还是被禁用（门控）？条件为真但无 Descriptor 是否等价于 Default？这是 TModuleSelectorFilter 的未决问题，OR 数据不能回答。
6. **Label 规则的缘由**：为什么 Label 需要 `OR(AND(11=2,Bool23), 11=1)`？23 个 FOB 公司的 Label 为什么走 #34407（仅 11=1）而不用 #81169？1 个 Label 直挂 `TWargameLabelModuleDescriptor #114235` 的原因？
7. **能否新建 OR / 新组合**：不同 ParamId/ParamValue、`OR(#47302,#47302)`、OR 组合任意条件，引擎是否接受？RTTI 还有 `_NOT`/`_FlagMatch`/`ParamEquals_Float/String/WString` 等未实例化类，能否新建未知。
8. **为何分布如此**：#47305 服务 21 种控制器 / 3,741 个 selector（近乎全部无 Descriptor 的公共 filter），#94109 只服务 Label——是原版作者分类习惯，还是有运行时约束（如该条件只对特定控制器安全）？无文档，只能陈述数据现状。

---

## 9. 它不在哪里 / 不要在哪里找

- 它不在 `TModuleSelector.Selection` 的直接值里（Selection 的元素是 `TModuleSelectorFilter`，OR 在 filter.Condition 下一层）；也不在描述符、`ControllerName`、`Default` 中。
- 它不在 AI 通用策略序列条件里（那是 `TSequenceCondition_Or`，字段 Condition1/Condition2）。
- 它不在 `data/editor/project.json` 的 units/modules 之外：project 只导入了 #47305 这一棵；#94109 及 AND/Boolean 节点不在 project 中。

---

## 10. 证据、来源与方法

### 10.1 关键证据（只读重算，2026-12-22）

- 全库 `data/ndf/everything.ndfbin`：375 类 / 126,019 对象 / 1,996 属性定义；`TModuleSelectorCondition_OR` 2 个对象（#47305、#94109）；类索引 124；A(pid 720)、B(pid 721) 均是 `ObjectReference`，2/2 填满；每对象 2 属性；`top=false`；无 `ClassNameForDebug`。
- 全对象 ObjectReference 递归扫描：385,765 条引用 / 120,561 个目标；入 #47305 仅 1 条（filter #34410.Condition），入 #94109 仅 1 条（filter #81169.Condition）；指向条件对象的其它入边已逐一列在 §1.2。
- 条件对象 6 个 / 4 类：ParamEquals_Integer 2、OR 2、AND 1、ParamEquals_Boolean 1；全部 6 个是这两个 OR 的根或后代；叶：P11=2,250 个（1→19、2→2,231），P23=1 个。
- #47305 → #34410 → 3,741 selector → 36,327 模块槽 → 4,486 单位；controller 21 种；#94109 → #81169 → 2,194 selector → 2,204 Label 槽 → 2,204 公司；两个 OR 合计 5,935 selector / 38,531 槽 / 4,486 单位。
- 两 filter 都无 Descriptor；每个使用它们的 selector 的 Selection 长度=1 且只有该 filter；无 selector 同时引用两者。
- Label 槽共 2,228：#94109 2,204、#81100→#34407 23、直挂 #114235 1。
- T-34 12 槽经 #34410；公司 Label #70656 经 #81169。
- `data/editor/project.json`：1 个 OR（#47305）、2 个 ParamEquals_Integer；filter 34410 的 Condition 指它；无 #94109。`core/deep_clone.py:19-32` 不含 filter/condition 类。
- RTTI 条件家族（`re_rtti.txt:7315-7326`）；WSD 样本（`XJU9_ZTZ_99A_CHI.unit.wsd:44-99,1196-1215,1256-1266`）。
- 旧浅层表 `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:71` 记 OR 2 对象、使用单位数 4,486、2 属性、clone 策略——单位数与本次并集重算一致。

### 10.2 来源清单

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）。
- `data/reports/schema_reference.json` → `TModuleSelectorCondition_OR`（2 对象、A/B 2/2）、`TModuleSelectorCondition_AND`、`ParamEquals_Integer`、`ParamEquals_Boolean`、`TModuleSelectorFilter`、`TModuleSelector`。
- `data/reports/schema_audit.json` → `conditions`（6 个条件对象、used_by_filters）。
- `docs/modules/05-identity-logic.md` L229–247（三件套 / filter 条件 / 条件词表 / 公共对象只读）。
- `docs/modules/00-overview.md` L64（ParamId=11 是场景上下文；词表封闭）。
- `docs/modules/deep/TModuleSelectorFilter.json` 与 `TModuleSelectorFilter.md`（batch7：2,248 filter、condition_catalog、condition_side_fields）。
- `docs/modules/deep/TModuleSelector.json` 与 `TModuleSelector.md`（batch1：10,918 selector、Selection 分布）。
- `docs/NDF_DATA_GRAMMAR.md` §4.3 L273–294（条件词表与两个 OR；L292 的「像升级等级」是旧猜测）。
- `docs/UNIT_SCHEMA.md` L475–476（本类 2 实例 / 2 属性 A、B）；L547/L550（AND / Boolean）；L613（TSequenceCondition_Or 的 Condition1/Condition2）。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.2 / §4.6（T-34 模块表与校验；公共 filter/condition 只读）。
- `data/ndf/everything.ndfbin` 全库只读重算（SHA-256 `6b829a65…`；%TEMP% 脚本；Build 131544）。
- `data/editor/project.json`；`core/deep_clone.py:19-32`；`core/schema_audit.py:258-305`。
- `archive/shelved/reverse_engineering/re_rtti.txt` L7301–7326（TModuleSelectorCondition / Operand / _OR / _AND / _NOT / ParamEquals 特化 / FlagMatch）。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L44–99, 1196–1215, 1256–1266。
- `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md:60-79`；`archive/research/rd_mod-src/tank_model_creation.md:168`；`archive/research/rd_mod-src/fpv.md:67`；`archive/research/rd_mod-src/development/logs/2026-12-08-model-refinement.md:65`。
- `archive/research/WRG-Patcher-src/src/ndf/classification/GraphEquivalence.h:76-78`（CopySafe 类表含本类）。
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:69-74`。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（units.md / decks.md / values-and-ownership.md 等全查：ModuleSelectorCondition / ParamEquals / ParamId 0 命中）。
- 网络：`web_search` 查 `"TModuleSelectorCondition_OR"`、`"TModuleSelectorCondition ParamId 11"`、`"Wargame Red Dragon TModuleSelectorFilter OR condition"`，无相关社区文档（只返回通用 OR 说明 / 百科）。

### 10.3 方法与边界

- 只读：`data/ndf/everything.ndfbin`；`%TEMP%` 脚本重算；未改 NDF、未改其它文件、未启动游戏。
- 引用统计用全对象递归遍历（ObjectReference / List / Map / MapList），并手动重算「OR → filter → selector → Modules」四级；Module 槽按 `Modules` List 的 `T_MAP` key 取（槽名）。
- 结构、计数、引用：**确定**；「A、B 求布尔或」「11/23 是场景/布尔参数」「Bool(P23) 为真时成立」是**推测**，等待 OR-T1/T2/T3 实测。
- 本档案的 JSON：`data/modules/deep/TModuleSelectorCondition_OR.json`（含完整 `or_instances`、`truth_table`、`condition_family`、`sharing`、`data_snapshot`）。
