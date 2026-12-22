# TModuleSelectorCondition_ParamEquals_Boolean · 模块选择器条件·参数等于·布尔（深度档案）

> 状态 **needs_test**（结构 / 实例 / 引用已确定；运行时语义待实测） · 置信度 结构=确定 / 运行时=推测
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，sha256 `6b829a65…`；375 类 / 126,019 对象 / 1,996 个属性声明），全部计数为本次回库重算。
> 机器可读版：[TModuleSelectorCondition_ParamEquals_Boolean.json](../../../data/modules/deep/TModuleSelectorCondition_ParamEquals_Boolean.json) · 作者 deep-cond-peqbool · 2026-12-22

## 0. 一句话

**条件树里唯一的「布尔参数」叶：读运行时参数 `ParamId=23`（读作 `Bool(P23)`，推测），全库只有 1 个对象 `#108459`、只有 `ParamId` 没有 `ParamValue`；它躲在 AND `#102816.B` 里，经 OR `#94109` → filter `#81169` → 2,194 个公司 Label 选择器，影响到 2,204 家 `TUniteDescriptor` 的 `Modules['Label']`。**

```text
Company_T34_85M #53657 (TUniteDescriptor)
  └ Modules['Label'] → TModuleSelector #70656 {ControllerName="LabelController",
                          Selection=[TModuleSelectorFilter #81169]        ← 无 Descriptor
                          Default=TWargameLabelModuleDescriptor #87907}
        #81169.Condition
          → TModuleSelectorCondition_OR #94109
                A → TModuleSelectorCondition_AND #102816
                        A → ParamEquals_Integer #47303 {ParamId=11, ParamValue=2}
                        B → ParamEquals_Boolean #108459 {ParamId=23}      ← 本类，唯一实例
                B → ParamEquals_Integer #47302 {ParamId=11, ParamValue=1}
```

按最自然的读法，整条表达式是 **`((P11 == 2) AND Bool(P23)) OR (P11 == 1)`**。其中 `Bool(P23)` 为真/假、以及「无 `ParamValue`」到底代表「== true」还是别的含义，都**没有被实机或源码证明**（§5、§10）。

## 1. 它做什么 / 在条件树里的位置

`TModuleSelectorCondition_ParamEquals_Boolean` 是 `TModuleSelectorFilter.Condition` 条件树里的一枚**叶子**：按类名，它读取 `ParamId` 指定的布尔运行时参数，判断是否相等（通常意味着「为真」）。它**不引用任何对象**，自身没有名字、`_ShortDatabaseName` 或 debug 名；它的语义完全由被挂在哪个条件树 / filter 上决定。

全库条件词表是**封闭**的——恰好 6 个 `TModuleSelectorCondition_*` 对象、4 个类（本次全库复核）：

| condition id | 类 | 字段（读法） | 表达式（推测） | 被 filter 直接引用 |
|---:|---|---|---|---:|
| `#47302` | ParamEquals_Integer | ParamId=11, ParamValue=1 | P11 == 1 | 17 |
| `#47303` | ParamEquals_Integer | ParamId=11, ParamValue=2 | P11 == 2 | 2,229 |
| `#47305` | OR | A=#47302, B=#47303 | (P11==1) OR (P11==2) | 1（`#34410`） |
| `#94109` | OR | A=#102816, B=#47302 | ((P11==2) AND Bool(P23)) OR (P11==1) | 1（`#81169`） |
| `#102816` | AND | A=#47303, B=#108459 | (P11==2) AND Bool(P23) | **0**（只被 `#94109.A` 引用） |
| `#108459` | **ParamEquals_Boolean** | **ParamId=23**（**无 ParamValue**） | **Bool(P23)**（推测） | **0**（只被 `#102816.B` 引用） |

**关键点**

- 本类**不是 filter 的直接条件**：`TModuleSelectorFilter.Condition` 全库只直接指 `#47302` / `#47303` / `#47305` / `#94109` 四个对象；`#102816` 与 `#108459` 都只是 `#94109` 的后代（`schema_audit` 给 `#108459` 的 `used_by_filters=0`）。
- 它在全库的**唯一实例**是 `#108459`，**唯一出边 0**、**唯一入边 1**（`#102816.B`）。全库不存在第二个 Boolean 条件，也不存在 filter 直挂 Boolean 叶的样本。
- 它**只在公司 Label 条件里**：经 `#94109` / `#81169` 到达 2,194 个 `TModuleSelector`（全部 `LabelController`）与 2,204 个 `TUniteDescriptor.Modules['Label']`。全部 6 个条件对象都属于两个 OR 根（`#47305`、`#94109`）及其后代。
- 因为 `#94109` 的 B 支是 `#47302`（`P11 == 1`），所以 **`#108459` 只在 `P11 == 2` 的 AND 支上有可能改变结果**；P11=1 时整体已由 OR 的 B 支直接为真，与本叶无关（真值表见 §5）。
- `#81169` **没有 Descriptor**（只有 `Condition` 一个属性），目标 selector 的 `Default` 都是 `TWargameLabelModuleDescriptor`。条件为真后是「落回 Default」、条件为假时是「回退 Default」还是「禁用 Label」，属 `TModuleSelectorFilter` 的未决语义，本类不能证明（见 `TModuleSelectorFilter` 深档 TF2/TF4/TF5）。

## 2. 声明的全部属性（1 个）

`data/reports/schema_reference.json` 的 `TModuleSelectorCondition_ParamEquals_Boolean` 只列 1 个属性；NDF 的类声明（`n.properties` 中 `class_id==233`）也只有它；对象 `#108459` 也恰好写满 1/1。

| 属性 | 类型 | prop_id | 填充 | 含义 / 典型值 |
|---|---|---:|---:|---|
| **`ParamId`** | `Int32` | 1411 | 1/1 (100%) | 要读取的运行时参数编号。**全类唯一取值 23**（样本 `['23']`）。语义来自类名 `ParamEquals_Boolean` + 同族 `ParamEquals_Integer` 的两字段模式；不是官方注释。 |

**本类没有 `ParamValue` 属性**（这是最重要的 schema 事实）：

- `schema_reference.json` 的 props 只有 `ParamId`；`schema_audit.json → conditions` 的 `params` 只有 `ParamId:"23"`；`n.properties` 里 class 233 只声明 prop 1411；`#108459` 的 props 只有 `(1411, 23)`。
- 对比：`ParamEquals_Integer` 才有 `ParamId`(718) + `ParamValue`(719)。不要按整数变体的经验给本类加 `ParamValue=true/false`。
- `ParamId` 在 NDF 的类型标签是 **T_INT32**；WSD 写作 `ParamId : t02 = 23`（`t02`=Int32）。它不是 `Bool` 字段（NDF 的布尔字面量是 `t00`=True/False），也不是对象引用/枚举。
- `n.classes` 里没有 `TModuleSelectorCondition` 基类、`TModuleSelectorConditionOperand` 或 `ParamEquals_ValueType` 这些中间类；NDF 里只有 4 个具体条件类。EXE RTTI 的 `TModuleSelectorCondition_ParamEquals_ValueType<bool>` 是模板线索，不能当作 NDF 有 `ParamValue` 的依据。

**WSD 样本（只写 ParamId）**：

```text
B : t09 = @object_7 TModuleSelectorCondition_ParamEquals_Boolean (
    ParamId : t02 = 23
)
```

## 3. 唯一实例 `#108459` 与值分布

| id | ParamId | top | debug name | 出边 | 直接入边 | 直接 filter | 条件树含它的 filter | selector 边 | 单位槽 / 去重单位 |
|---:|---:|---|---|---:|---:|---:|---:|---:|---:|
| **#108459** | **23** | False | 无 | **0** | **1** | **0** | **1**（#81169） | **2,194** | **2,204 / 2,204** |

- `ParamId`：唯一的取值是 **23**（1/1）。全库只有 1 个 `ParamId=23` 叶；条件树里的 `ParamId=11` 叶有 2,250 个（Integer 类；值 1→19、2→2,231），不属于本类。
- 本类的对象不是 top、没有 `_ShortDatabaseName`/`ClassNameForDebug`、没有除 `ParamId` 之外的属性，也没有任何出向 ObjectReference。
- 它被 2,194 个 Label selector 间接引用（每个 selector 的 `Selection[0]` 都是 `#81169`，唯一 filter），放到 2,204 个 `TUniteDescriptor` 的 `Modules['Label']` 槽上。**2,194 是 selector 数，2,204 是公司与模块槽数**（有 10 个 selector 各被两家公司共用，§7）。

## 4. 引用关系（全量，两个方向）

### 4.1 入边：1 条

| 目标 | 入边数 | 来源 | 来源属性 |
|---:|---:|---|---|
| `#108459` | **1** | `TModuleSelectorCondition_AND #102816` | `B` |

没有来自 `TModuleSelectorFilter.Condition` 的直接边（0），也没有其它类 / 其它属性 / 列表 / 映射的入边（全对象 ObjectReference 扫描）。

### 4.2 祖先链（backward）

```text
#108459  ParamEquals_Boolean {ParamId=23}
   ↑ B（唯一入边 1）
#102816  AND {A=#47303 (11==2), B=#108459}
   ↑ A（唯一入边 1）
#94109  OR {A=#102816, B=#47302 (11==1)}
   ↑ Condition（唯一入边 1）
#81169  TModuleSelectorFilter {Condition=#94109}        ← 无 Descriptor
   ↑ Selection[0]（2,194 条；全部 LabelController）
2,194 × TModuleSelector
   ↑ Modules['Label']
2,204 × TUniteDescriptor                              （去重 2,204）
```

- 全库 filter 中，**只有 `#81169` 的条件闭包含 `#108459`**（闭包 = `{94109, 47302, 102816, 108459, 47303}`）。
- `#81169` 的入边 2,194 条全部为 `TModuleSelector.Selection[0]`；这 2,194 个 selector 的 `ControllerName` 全是 `LabelController`，`Selection` 都恰好是 `[#81169]`（没有第二个 filter），`Default` 是 2,194 个互不相同的 `TWargameLabelModuleDescriptor`（`#87907` 是 T-34 公司的那个）。
- `#81169` 无 `Descriptor`；`#102816`、`#94109` 也没有别的引用者。

### 4.3 出边：0

`#108459` 只有 1 个 `Int32`，没有 ObjectReference：没有可顺着找到的「参数定义」「枚举」「子条件」，出边 0。因此「`ParamId=23` 是什么」在 NDF 内**没有可查的定义对象**。

### 4.4 覆盖分母与占比

| 口径 | 数值 | 说明 |
|---|---:|---|
| 全库 `TModuleSelector` | 10,918 | 含 2 项的 2,204 个全是 TypeUnit selector |
| 全库 `TModuleSelectorFilter` | 2,248 | |
| 全库 top-level 单位类对象 | 4,845 | `TUniteAuSolDescriptor` 2,204 + `TUniteDescriptor` 2,641 |
| 全库 `TUniteAuSolDescriptor` | 2,204 | 无一使用本类（无 Label 槽） |
| 全库 `TUniteDescriptor` | 2,641 | 公司 / 其它顶层对象 |
| 全部 Modules 条目 | 78,247 | 其中 61,797 条指向 `TModuleSelector` |
| 全部 selector→filter 链接 | 13,122 | 8,714 个 selector×1 + 2,204 个×2 |
| 全部 Label 槽 | 2,228 | 全部在 `TUniteDescriptor` 上；`TUniteAuSolDescriptor` 0 |
| **本类覆盖 selector** | **2,194** | 10,918 的 **20.1%**；2,195 个 `LabelController` selector 的 **99.95%** |
| **本类覆盖单位槽** | **2,204** | 61,797 条 selector 槽的 **3.57%**；去重 **2,204 个 TUniteDescriptor** |
| **本类覆盖去重单位** | **2,204** | 全部 top-level 单位的 **45.49%**；`TUniteDescriptor` 的 **83.45%** |
| 其中 `TUniteAuSolDescriptor` | **0** | 无一使用 |

补充：2,204 个去重单位全部是 `TUniteDescriptor`；每个 `TUniteDescriptor` 最多 1 条 Label 槽。2,641 个 TUniteDescriptor 中 2,228 个有 Label 槽、413 个没有；2,204 个 TUniteAuSolDescriptor 都没有 Label 槽。

### 4.5 Label 槽的三种去向（2,228 个）

| 去向 | 数量 | 占比 | 说明 |
|---|---:|---:|---|
| 经 `#94109` → 本类 | **2,204** | 98.92% | 非 FOB 公司；`#81169` 无 Descriptor |
| 经共享 selector `#81100` → filter `#34407` | 23 | 1.03% | FOB 公司（`Company_FOB_*`）；仅 `P11==1`，不用 Boolean |
| 直挂 `TWargameLabelModuleDescriptor #114235` | 1 | 0.04% | `TUniteDescriptor BatimentGhost #114233` 的 Label 槽；无 selector |

- 23 个 FOB 公司共用同一个 selector `#81100`（`LabelController`，`Selection=[#34407]`，`Default=TWargameLabelModuleDescriptor #94085`）。它们的 Label 不经过 `#108459`。
- 全库 2,195 个 `LabelController` selector 中：2,194 个用 `#81169`（本类）、1 个用 `#34407`（`#81100`）；**没有别的**。

## 5. 逻辑表达式、真值表、语义假说

### 5.1 表达式

按最自然的读法（**全部是推测，未实测**）：

```text
#108459  = Bool(P23)                    （ParamId=23；无 ParamValue）
#102816  = (P11 == 2) AND Bool(P23)      （A=#47303, B=#108459）
#94109   = ((P11 == 2) AND Bool(P23)) OR (P11 == 1)
```

数据里 `ParamId=11` 的叶只出现 1 / 2；`ParamId=23` 只有一个布尔叶。因此：

| P11 | Bool(P23) | #102816 | #94109 | 备注 |
|---:|---|---|---|---|
| 1 | false / true | false | **true** | OR 的 B 支 `#47302` 直接为真；本叶不影响结果 |
| 2 | false | false | **false** | 本叶起作用（若读作 Bool(P23)=真才通过） |
| 2 | true | true | **true** | 本叶起作用 |
| 其它 | any | false | false | 假设 Integer 是严格 `==`、只匹配 11；无样本 |

**解读**：如果 P11 真的只取 1/2，则 `#108459` 只在 **P11=2** 的分支里有意义；P11=1 的群组永远走 OR 的 B 支，不需要 Bool23。若 Bool23 恒真，#94109 等价于 `P11 ∈ {1,2}`（即 #47305）；若 Bool23 在 P11=2 时为假，则那部分公司的 Label 条件为假——**是否为「隐藏 Label」还取决于 filter 是门还是兜底**。

### 5.2 语义假说（标明强度）

1. **H1（最自然，推测）**：本类读取 `ParamId=23` 的布尔参数，并在其为真时返回真。依据：类名 `ParamEquals_Boolean`、同族 `ParamEquals_Integer` 的字段模式、RTTI 有 `TModuleSelectorCondition_ParamEquals_ValueType<bool>` 特化、它在 `#102816` 中作为 B 操作数。
2. **H2（未定）**：类名说「等于」，却只有 `ParamId`、没有 `ParamValue`。右值可能被省略 / 默认 `true` / 引擎固定，也可能「ParamEquals」只是模板名、实际只返回参数值本身。NDF schema、RTTI 与可见字符串都没给出该常量。
3. **H3（未定）**：`ParamId=23` 是什么运行时布尔开关（军械库/战斗/牌组校验/标签显示/旁观……）完全未知；全库只有这一个 Boolean 叶，没有第二个 ParamId 可对比。任何把它猜成「升级等级/国家/军械库开关」的说法都没有证据。
4. **P11 场景说（旁证，未钉死）**：`ParamId=11` 只出现 1/2，疑为场景/上下文轴：P11=2 侧有 2,204 个 TypeUnit 瘦身覆盖、23 个 ApparenceModel 换 Gfx、GhostManager 只在 2；P11=1 侧有 11 个 Position 精简覆盖、5 个 Cadavre 只在 1。FPV 注释说 `CreateSpawnedUnit` 的 spawned-object context=1，但 1/2 与界面/阶段的对应未定（rd_mod 也明说未最终解释）。**本类不能证明 P11 语义。**
5. **filter 语义未决**：`#81169` 无 Descriptor，条件为真时是落回 Default（`#87907` 等）、为假时是隐藏 Label 还是仍回退 Default，属 `TModuleSelectorFilter` 的 TF2/TF4/TF5；本类只提供布尔值。

## 6. 典型样本

### 6.1 T-34 公司（全库模式的代表）

`Company_T34_85M #53657` 是 `TUniteDescriptor`（顶层，`_ShortDatabaseName=Descriptor_Company_T34_85M`，8 个 Modules）：

```text
#53657.Modules['Label'] → TModuleSelector #70656
   ControllerName = LabelController
   Selection      = [TModuleSelectorFilter #81169]
   Default        = TWargameLabelModuleDescriptor #87907
        #81169.Condition = #94109  OR
             A = #102816 AND { A=#47303(ParamId=11, ParamValue=2), B=#108459(ParamId=23) }
             B = #47302 (ParamId=11, ParamValue=1)
```

- `#81169` 没有 `Descriptor`；`#87907` 是 T-34 公司唯一（2,194 个 target selector 的 default 全不相同）。
- 这个条件链不是 T-34 私有：`#81169` 被 2,194 个 Label selector 共用，`#108459` 被 2,204 家公司共用；只有 `#70656` 与 `#87907` 是 T-34 公司自己的（本例中）。
- T-34 **地面单位** `Unit_T34_85M #19914`（`TUniteAuSolDescriptor`）的 25 个 Modules 没有 `Label` 槽；21 条 Selection 链接也不含 `#108459`。它只能经：

```text
Unit_T34_85M #19914.Modules['CompanyUnit'] → TModuleSelector #28610
   → Default TCompanyUnitModuleDescriptor #41577 {CompanyDescriptor = #53657}
   → Company_T34_85M.Modules['Label'] → #70656 → #81169 → #94109 → #102816 → #108459
```

- 因此 `in_t34` 的准确说法是：**T-34 的 Label 条件链在公司 `#53657` 上，不在 T-34 地面单位 `#19914` 的 25 个模块里**。

### 6.2 其它公司 / 共享实例

| 公司 | Label selector | filter | 备注 |
|---:|---:|---:|---|
| `Company_T34_85M #53657` | `#70656` | `#81169` | T-34 公司 |
| `Company_152mm_SpGH_Dana #47327` | `#58980` | `#81169` | 按 id 初排的第一个 target 公司 |
| `Company_Ferret_Entac_ANZ #49291` / `Company_Ferret_Entac_SA #49296` | 共用 `#62796` | `#81169` | 10 个「1 selector 2 公司」之一 |
| `Company_Mig29_POL` / `Company_Mig29_RDA` | 共用 `#79910` | `#81169` | 同上 |
| 23 家 `Company_FOB_*` | 共用 `#81100` | `#34407` | 仅 P11==1，不用 Boolean |
| `BatimentGhost #114233` | 无 selector | — | 直挂 `TWargameLabelModuleDescriptor #114235` |

### 6.3 WSD 写法

`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:1196-1216`：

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

- **WSD 里本类只写 `ParamId : t02 = 23`，没有 ParamValue**。
- `@object_N` 是每份 WSD 的局部编号；rd_mod 研究目录里 11 份 `.wsd` 含同形 Boolean 叶（各 1 个；10 份 `.unit.wsd` + 1 份 `failed-v1-unit.wsd`），合并进 everything.ndfbin 后去重为全局 `#108459` 一个对象。

## 7. 共享与放大

`#108459` 的**直接入度是 1**（只被 `#102816.B` 引用），但这只是「链的开头」：

| 层 | 对象数 | 说明 |
|---|---:|---|
| condition leaf | 1 | `#108459` |
| AND | 1 | `#102816`（无 filter 直引） |
| OR | 1 | `#94109` |
| filter | 1 | `#81169` |
| TModuleSelector（LabelController） | 2,194 | 全部 `Selection[0]=#81169` |
| `TUniteDescriptor.Modules['Label']` 槽 | 2,204 | 2,184 个 selector 各 1 家 + 10 个各 2 家 |
| 去重公司 | 2,204 | 全 TUniteDescriptor；0 个 TUniteAuSolDescriptor |

**10 个共享 selector**：`62796, 69409, 74240, 74859, 74900, 76554, 77531, 77939, 79521, 79910`（各 2 家公司）。例：

- `#62796` → `Company_Ferret_Entac_ANZ #49291` 与 `Company_Ferret_Entac_SA #49296`
- `#69409` → `Company_Rover_ANZ #52953` 与 `Company_Rover_Recon_SA #52995`
- `#74240` → `Company_ProtoBatal_OTAN` 与 `Company_ProtoBatal_PACT`
- `#79910` → `Company_Mig29_POL` 与 `Company_Mig29_RDA`

**放大结论**：改 `#108459`（或 `#102816` / `#94109` / `#81169`）会覆盖 2,194 个 Label selector、2,204 个公司 Label 槽。不要因为「它只有 1 条入边」就以为安全。

**口径提示**：BigMek 存档的 `editor_property_map.json` 写 `units_using=4408`，是全库精确去重 2,204 的 2 倍（可能是把配对单位也算了）；不要把 4,408 当作本类的去重单位数或引用数。全库对象图口径为 2,204。

## 8. 怎么用 / 怎么改

### 8.1 先复用现成布尔叶，不要原地改

- 全库只有 1 个 Boolean 叶 `#108459`（ParamId=23），不要改它的 `ParamId`。它被 `#102816.B` 依赖，向上放大到 2,204 家公司。
- 如果只是想理解/绕开 Bool23 做实验：克隆整条链或克隆 filter，把 `Condition` 换成现成的 `#47305`（OR(1,2)）、`#47303`（P11==2）或 `#47302`（P11==1）作对照（对应 OR-T2 / AND-T2 / TF4），**不要改原版 `#81169/#94109/#102816/#108459`**。
- 若只需要表达 `P11 == 2`，应使用整数叶 `#47303`，不要把本类当整数类；若想「P11 ∈ {1,2}」，用 `#47305`。这两者有原版样本。

### 8.2 要改时必须成套克隆

1. **克隆叶** `#108459`（新 id；ParamId 可改但不建议乱改为 23 以外的值；没有 ParamValue 可加）。
2. **克隆祖先**：`#102816`（AND；A/B 重指向 clone）、`#94109`（OR；A 指向 clone AND、B 按需指向 clone `#47302`）。
3. **克隆 filter** `#81169`，`Condition` 指向 clone OR；保持**无 Descriptor**（若要改 Descriptor 则需另做实验）。
4. **克隆 selector**（如 T-34 公司的 `#70656`）或在克隆链上新建 `TModuleSelector`，`Selection[0]` 换成 clone filter，`ControllerName='LabelController'`，`Default` 指向 clone 的 `TWargameLabelModuleDescriptor`。
5. **只改一家公司**：克隆目标 `TUniteDescriptor`（及其 `TCompanyUnitModuleDescriptor` 的 `CompanyDescriptor`），把 clone 公司的 `Modules['Label']` 指向 clone selector；否则会碰共享对象。T-34 的 `#70656/#87907` 虽是 T-34 公司私有，但 `#81169/#94109/#102816/#108459` 是公共的。
6. 检查：原 `#108459` 仍 (ParamId=23)；原 2,194 个 selector 的 `Selection` 仍指 `#81169`；原 2,204 家公司不变。

### 8.3 当前编辑器 / 工具链状态（数据来自 `data/editor/project.json` 与 `core/`）

- `data/editor/project.json`：206 个 modules、units 只有 `Unit_T34_85M`；含 6 个 filter（`34407, 41575, 34410, 34635, 34428, 34429`）与 3 个 condition 模块（Integer `47302`/`47303` + OR `47305`）；**不含 `#81169/#94109/#102816/#108459`，也没有 Label 链**。`Company_T34_85M` 只在 `external`（`ext_Company_T34_85M`），不是可展开对象。
- `core/assemble_model.py` 的 ops：`clone_unit / clone_module / add_ref / add_unit_module / set_prop / remove_unit_module / remove_ref / check`。`add_unit_module` 固定写 `selection: []`；**没有**直接修改 `unit.modules[].selection` 的 op。
- `core/deep_clone.py:19-32` 的 `CLONE_CLASSES` 含 `TModuleSelector`，但**不含** `TModuleSelectorFilter` / `TModuleSelectorCondition_*`；`_collect` 只沿 `CLONE_CLASSES` 递归，所以 deep clone 后 `Selection` 仍指原共享 filter，`Condition` 仍指共享叶。
- `/unit` 打开 `Unit_T34_85M` 看不到本类：它是地面单位，没有 Label 槽；要先经 `CompanyUnit → CompanyDescriptor` 到公司 `Company_T34_85M`（project 目前没有）。
- 想用 /unit 做实验必须先手工编辑 `project.json`（补 filter/filter condition/公司对象）或补 op；改完用 `check` + 回读。不要手工写出 undeclared 的 `ParamValue` 让 check 报错。

### 8.4 不要做

- 不要原地改 `#108459`、`#102816`、`#94109`、`#81169` 中的任何一个（全库 2,204 家公司共享）。
- 不要给 `TModuleSelectorCondition_ParamEquals_Boolean` 加 `ParamValue`（schema 没有；见 §2）。
- 不要把 `ParamId=23` 当整数参数 11 用，不要发明 `ParamId=24`、新的 `_NOT`/`_FlagMatch` 或 `ParamEquals_String` 对象（NDF 无样本）。
- 不要给 `#81169` 补 Descriptor、不要把 `#94109` 简化为 `#47305`（会绕过 Bool23）；也不要把 `#102816` 当 `#47303`。
- 不要给 23 家 FOB 的 `#81100` / 1 家 BatimentGhost 直挂 Label 强加 Bool23 条件。
- 不要把 T-34 地面单位 #19914 的 21 条 Selection 条件与本类的 Label 条件混淆。

## 9. 坑

1. **入度 1 是假象**：唯一入边 `#102816.B` 之上是共享的 `#94109 → #81169 → 2,194 selector → 2,204 公司`；这是全库级联动修改。
2. **`ParamValue` 不存在**：类只声明 `ParamId`（prop 1411）。「ParamEquals」的右值未知；不要按 Integer 变体硬加。
3. **ParamId 是 Int32 索引**：23 不是 `Bool` 字面量，也不是对象引用；WSD 是 `t02` 不是 `t00`。
4. **它不是 filter 直接条件**：`used_by_filters=0`；只在 `#102816.B` 下。直接挂 filter 没样本（类型上可能是子类，未测）。
5. **只在 P11==2 分支有作用**：`#94109` 的 B 支 `#47302` 在 P11=1 已让整体为真，Bool23 与 P11=1 无关；不要写「所有标签受 Bool23 门控」。
6. **只挂在公司 Label 上**：全部 2,204 个 target 是 `TUniteDescriptor`；T-34 地面单位 #19914 没有 Label；`TUniteAuSolDescriptor` 无一使用。
7. **不是所有 Label 都走本类**：2,228 个 Label 槽中 2,204 走 `#94109`；23 个 FOB 走 `#81100→#34407`（仅 P11=1）；1 个 `BatimentGhost` 直挂 `#114235`。
8. **`#81169` 无 Descriptor**：条件命中/未命中后 Label 到底怎样（显示、隐藏、回退 Default）是 filter 的未决问题；不能从本类断言「隐藏 2,204 家公司标签」。
9. **参数语义全黑**：ParamId=11 的 1/2、ParamId=23 的布尔开关都没有官方名字；EXE RTTI 只有 `ValueType<bool>` 模板；无参数枚举、无注释、无社区定义。
10. **克隆要成套**：leaf → AND → OR → filter → selector.Selection →（公司）Modules['Label']；漏一层，引用者仍指原共享对象。
11. **编辑链缺口**：project 无本链；无 selection 修改 op；`add_unit_module` 写 `selection: []`；`deep_clone` 不含 filter/condition；`/unit` 看不到 Company_T34_85M。
12. **Toolkit wiki 的提示**：社区 wiki 说编辑时把 "all selectorconditions" 设为 top objects；原版 6 个 condition 全部 `top=False`。这是工具流提示，不是 NDF 原版形态；不要据此改 TOPO（未测）。
13. **E-001/E-004 不适用**：本类唯一属性是 Int32；没有 `TransTableReference`/import、也没有 `Variability`/`Intrinsic` 字段。不要把它和 UI 资源类/上下文 getter 的 TRAN/IMPR 误读混在一起。
14. **BigMek `units_using=4408` ≠ 2,204**：这是不同计数口径（恰为 2 倍），不要把 4,408 当去重单位数；本档的 2,204 是对象图直接重算。
15. **WSD 局部 id**：rd_mod 目录里 11 份 WSD 各有一个 Boolean 叶（示例中局部 id 为 `@object_7`），局部的 11 不等于全局有 11 个；全库只有 1 个 `#108459`。

## 10. 未知、实验规格（全部 not_run；交 lead 统一测试通道）

| 实验 | 想验证什么 | 要点 / 预期 | 状态 |
|---|---|---|---:|
| **PEQB-T1-bool23-through-label-chain** | #108459 是否作为 Bool(P23) 布尔叶工作、是否只在 P11==2 分支影响公司 Label | 克隆 `#53657` 的完整 Label 链；对照 A `#94109`、B `#47303`（仅 2）、C `#47302`（仅 1）、D `#47305`（1∨2）、E `clone #108459` 直挂 filter 根；注意 E 无 Descriptor 需看 Default/可见性；在军械库/牌组/战斗等场景看 Label。可与 AND-T2 / OR-T2 / TF4 合并。 | not_run |
| **PEQB-T2-paramid-and-implicit-constant** | ParamId 是否被读取；无 ParamValue 的「等于」常量是什么；样本外 ParamId | 克隆 Label 链，只改 clone `#108459` 的 ParamId：A 原 23；B 11；C 0；D 24；E 1。看 Label 可见性是否随 ParamId 变；在可丢弃副本中尝试给 clone 加 `ParamValue : t00 = True`，预期 schema 拒绝/忽略（记录结果）。 | not_run |
| **PEQB-T3-clone-isolation-and-project-roundtrip** | 克隆隔离 + project→NDF 写回 | 副本里补 `#81169/#94109/#102816/#108459` 链或克隆公司，只改 clone 叶的 ParamId；check 通过，原 2,194 selector / 2,204 公司不变；记录 editor 缺口（无 selection op、deep_clone CLONE_CLASSES 不含 filter/condition）。可与 AND-T5 合并。 | not_run |

**交叉引用**：filter 级语义（命中/未命中、Default 兜底、Bool23 门控、多 filter 优先级）由 `TModuleSelectorFilter` 深档 TF2/TF3/TF4/TF5 覆盖；AND 求值由 `TModuleSelectorCondition_AND` 深档 AND-T1/T2/T3 覆盖；OR 由 `TModuleSelectorCondition_OR` 的 OR-T1/T2 覆盖。本档只追加布尔叶特异性实验。

### open questions（与 JSON 一致）

1. **ParamId=23 是什么布尔参数**（界面/阶段/含义）？全库没有第二个 Boolean 叶可对照；RTTI/字符串扫描没有可读枚举名。
2. **「等于」的右值是什么**？类名 `ParamEquals_Boolean` 却只声明 `ParamId`；是隐含 `== true`、默认 true、存在/非 0，还是模板遗留而实际返回参数值？为何 class 233 没有 `ParamValue`？
3. 参数 23 缺失、未设置或为 false 时，叶子值是什么（false / true / 未定义 / 报错）？在哪些场景为假？
4. P11=1 与 P11=2 分别对应哪个场景？Bool23 只在 P11==2 的分支起作用；FPV 注释与数据线索未钉死 1/2 的界面映射。
5. 条件为假时 Label 是隐藏还是回退 Default？`#81169` 无 Descriptor；这决定本叶是否能真正隐藏 2,204 家公司的 Label。
6. 为什么 23 家 FOB 用 `#81100→#34407`（仅 P11=1）而不用 Bool23？为什么 `BatimentGhost #114233` 直接挂 Label `#114235`？
7. 为什么全库只有一个 ParamId=23 布尔叶？其它布尔场景是靠硬编码、别的机制，还是没有？
8. 能否把本类直接挂到 `TModuleSelectorFilter.Condition`（used_by_filters=0）、用 23 以外的 ParamId、添加 ParamValue 或新建 `_NOT/_FlagMatch/ParamEquals_ValueType<float|string>` 等 RTTI 里存在的类？无原版样本。
9. `/unit` 无 `Company_T34_85M`、无 selection 编辑 op、`deep_clone.CLONE_CLASSES` 不含 filter/condition；端到端写回路径待补。
10. BigMek `units_using=4408` 与精确去重 2,204 的 2 倍关系（计数口径）待确认。

## 11. 证据摘要（全部可复算）

- **schema**：`schema_reference.json` → `objects=1`、`props` 只 `ParamId` Int32 `used 1 total 1 fill 1.0 samples ['23']`；无 `ParamValue`。`schema_audit.json → conditions` → `#108459 params={ParamId:'23'}, used_by_filters=0`；condition 类 4、对象 6、filter 2,248、selector 10,918（1-filter 8,714 / 2-filter 2,204）。
- **对象**：`data/ndf/everything.ndfbin` sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性声明；类 index 233；声明属性仅 `(1411, ParamId)`；唯一对象 `#108459`，props `[(1411, 23)]`，`top=False`，无 debug/短名，出边 0。
- **入边**：全对象 ObjectReference 扫描（385,765 边含 2 条 T_MAP key sentinel；有效目标 120,561）→ `#108459` 入边仅 1 条 `#102816.B`；0 个 filter 直引；全库无其它来源。
- **条件族**：6 对象 / 4 类（§1 表）。入边：`#47302` 19、`#47303` 2,231、`#47305` 1（`#34410`）、`#94109` 1（`#81169`）、`#102816` 1（`#94109.A`）、`#108459` 1（`#102816.B`）；闭合无其它。
- **链与覆盖**：`#108459 → #102816 → #94109 → #81169 → 2,194 selector.Selection[0] → 2,204 TUniteDescriptor.Modules['Label']`。所有 2,194 selector 全 `LabelController`、Selection 都只有 `#81169`；2,194 个 Default 各不相同、全为 `TWargameLabelModuleDescriptor`。
- **分母**：selector 10,918；filter 2,248；top-level 单位 4,845（AuSol 2,204 + Unite 2,641）；Modules 78,247、其中 selector 61,797；Selection 13,122；Label 槽 2,228（全部 TUniteDescriptor）。覆盖 2,194 selector（20.1%）、2,204 槽（3.57%）、2,204 去重公司（45.49% 全部 / 83.45% TUniteDescriptor）、0 AuSol。
- **Label 三去向**：2,204 经 `#94109`（98.92%）；23 个 FOB 共用 `#81100→#34407`（仅 P11=1）；1 个 `BatimentGhost #114233` 直挂 `#114235`。`LabelController` selector 2,195 = 2,194 + 1。
- **共享**：2,184 个 target selector 各服务 1 家、10 个各服务 2 家（id 见 §7）；2,204 家公司。
- **T-34**：公司 `#53657` 的 `Label #70656 → #81169 → #94109 → #102816 → #108459`，Default `#87907`；地面 `Unit_T34_85M #19914` 25 槽无 Label、21 条 Selection 不含本类；Unit→Company 经 `#28610 → #41577 → #53657`。
- **WSD**：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:1196-1216`，写 `ParamEquals_Boolean { ParamId : t02 = 23 }`（无 ParamValue）；rd_mod 研究目录里另有 10 份 `.unit.wsd` 同形（该目录内另 6 份，其它目录 4 份）。
- **RTTI**：`re_rtti.txt:7315-7326` 有 `TModuleSelectorCondition`、`Operand`、`_AND/_OR/_NOT`、`ParamEquals` 的 int/bool/float/string/wstring 特化、`_FlagMatch`；NDF 只实例化 4 类 6 对象。`ValueType<bool>` 是模板名，不代表 NDF 有 ParamValue。
- **editor**：`project.json` 206 modules、1 unit、6 filter、2 Integer + OR；无 `#108459/#81169/#94109/#102816`；deep_clone.CLONE_CLASSES 无 filter/condition；assemble_model 无 selection 编辑 op；add_unit_module 固定 `selection: []`。
- **BigMek**：`editor_property_map.json` / `property_classification.json` → `objects=1, units_using=4408, property_count=1, ParamId Int32 occurrences=1, module_wiring/number/clone`；`zh_labels.json` 类名「模块选择条件(布尔等于)」。`units_using=4408` 与精确图 2,204 不一致，别混用。
- **社区**：WGRD-Mod-Toolkit 文档 grep ParamEquals/ModuleSelectorCondition/ParamId 0 命中；rd_mod 只谈 ParamId=11（`WEAPON_TARGET_SYSTEM.md:77-79`, `tank_model_creation.md:168`），没有 ParamId=23 的定义；TK3600 wiki 只说把 all selectorconditions 设为 top objects；web_search 4 组关键词无相关技术解释。
- **E-001/E-004**：本类无 TRAN/import、无 Variability/Intrinsic 字段；唯一属性是 Int32 `ParamId`；不受那两条 errata 影响。

## 12. 来源

- 规则：`docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_ERRATA.md` E-001/E-004。
- 数据：`data/ndf/everything.ndfbin`（全库重算，sha256 `6b829a65…`，%TEMP% 只读脚本）；`data/reports/schema_reference.json`、`schema_audit.json`、`schema_classes.json`。
- 旧浅档：`docs/modules/05-identity-logic.md:229-247`；`docs/modules/00-overview.md:62,64,98,99`；`docs/NDF_DATA_GRAMMAR.md:273-294`；`docs/UNIT_SCHEMA.md:547,550`。
- 族深档：`docs/modules/deep/TModuleSelectorCondition_AND.json/.md`（batch40）、`TModuleSelectorCondition_OR.json/.md`（batch29）、`TModuleSelectorCondition_ParamEquals_Integer.json/.md`（batch30）、`TModuleSelectorFilter.json/.md`（batch7）、`TModuleSelector.md`、`TWargameLabelModuleDescriptor.md:39-60,229-232,438-449`、`TCompanyUnitModuleDescriptor.md:269,393,455`、`TUniteDescriptor.md:182,246`。
- 编辑器/工具：`data/editor/project.json`；`core/assemble_model.py:275-297`；`core/deep_clone.py:19-32,49-64`。
- WSD / 社区：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:1196-1216`（+ rd_mod 目录内另 10 份同形 `.unit.wsd`）；`archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md:77-79`；`tank_model_creation.md:168`；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`、`values-and-ownership.md`（grep 0）；[TK3600's cheat sheets（GitHub Wiki 镜像）](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)。
- RTTI / 存档：`archive/shelved/reverse_engineering/re_rtti.txt:7315-7326`；`archive/shelved/bigmek_data/schema/editor_property_map.json`、`property_classification.json`；`archive/shelved/projects/editor/zh_labels.json`。
- 完整 `sources`、`tests`、`evidence`、`open_questions` 见 [JSON](../../../data/modules/deep/TModuleSelectorCondition_ParamEquals_Boolean.json)。
