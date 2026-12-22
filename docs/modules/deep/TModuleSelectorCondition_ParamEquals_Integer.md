# TModuleSelectorCondition_ParamEquals_Integer · 模块选择器条件·参数等于·整数（深度档案）

> 状态 **needs_test**（结构确定；运行时语义待实验） · 置信度 结构=确定 / 运行时=推测  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 1,996 个属性声明），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`（T-34 公司 `#53657`）。  
> 机器可读版：[TModuleSelectorCondition_ParamEquals_Integer.json](../../../data/modules/deep/TModuleSelectorCondition_ParamEquals_Integer.json) · 作者 deep-cond-peqint · 2026-12-22

## 0. 一句话

**模块选择器条件树最底层的「整数相等」叶：读运行时参数 `ParamId`，与 `ParamValue` 比较。** 全库只有 2 个实例——`#47302`（11 == 1）与 `#47303`（11 == 2）——却被 2,248 个 `TModuleSelectorFilter` 全部使用；这是只读公共零件，不是给每个单位填的数值。

```text
unit.Modules["TypeUnit"]                              Unit_T34_85M #19914
  → TModuleSelector #28609   ControllerName="TypeUnitController"
        Selection = [
          TModuleSelectorFilter #34407  Condition → #47302 { ParamId=11, ParamValue=1 }       ← 无 Descriptor
          TModuleSelectorFilter #41575  Condition → #47303 { ParamId=11, ParamValue=2 }
                                        Descriptor → TTypeUnitModuleDescriptor #53656          ← 瘦身件
        ]
        Default   → TTypeUnitModuleDescriptor #41576  （完整件）
```

## 1. 它做什么 / 在条件树里的位置

`TModuleSelectorCondition_ParamEquals_Integer` 是 `TModuleSelectorFilter.Condition` 指向的条件树里的**叶子**：从当前模块选择上下文读一个编号为 `ParamId` 的整数参数，与 `ParamValue` 做整数相等比较（类名与字段名直读；引擎源码/注释未见，故运行时行为标推测）。它**不引用任何对象**，自身也没有名字或描述；语义完全由它被挂在哪个条件树/滤波器上决定。

全库条件词表闭合为 **4 个类、6 个对象**（下面 6 个就是全部；无其它 `TModuleSelectorCondition_*` 实例）：

```text
#47302  ParamEquals_Integer { ParamId=11, ParamValue=1 }      ── P11 == 1
#47303  ParamEquals_Integer { ParamId=11, ParamValue=2 }      ── P11 == 2
#47305  OR  { A=#47302, B=#47303 }                            ── (P11 == 1) OR (P11 == 2)
#94109  OR  { A=#102816, B=#47302 }                           ── ((P11 == 2) AND Bool(P23)) OR (P11 == 1)
           ├─ #102816  AND { A=#47303, B=#108459 }            ── (P11 == 2) AND Bool(P23)
           └─ #108459  ParamEquals_Boolean { ParamId=23 }     ── Bool(P23)（只有 ParamId，无 ParamValue）
```

| condition id | 类 | 表达式（读法） | 被 filter 直接引用 | 这些 filter 的 Selection 边 |
|---:|---|---|---:|---:|
| `#47302` | ParamEquals_Integer | P11 == 1 | 17 个 | 4,956 |
| `#47303` | ParamEquals_Integer | P11 == 2 | 2,229 个 | 2,231 |
| `#47305` | OR | (P11 == 1) OR (P11 == 2) | 1 个（`#34410`） | 3,741 |
| `#94109` | OR | ((P11 == 2) AND Bool(P23)) OR (P11 == 1) | 1 个（`#81169`） | 2,194 |
| `#102816` | AND | (P11 == 2) AND Bool(P23) | **0**（只被 `#94109.A` 引用） | 0 |
| `#108459` | ParamEquals_Boolean | Bool(P23) | **0**（只被 `#102816.B` 引用） | 0 |

**关键点**

- 2,248 个 filter **全部**至少含一个 `ParamId=11` 叶：只含 `#47302` 的 17 个、只含 `#47303` 的 2,229 个、两者都含的 2 个（`#34410`、`#81169`）、一个都不含的 **0** 个。所以每个 `TModuleSelectorFilter` 都受这条整数轴影响。
- 全部 filter 条件树共 **2,250** 个 `ParamId=11` 叶（`ParamValue=1` 19 个、`=2` 2,231 个）＋ 1 个 `ParamId=23` 布尔叶（在 `#94109` 的 AND 分支里）。
- 整数叶的「真/假」与 filter 的「命中后覆盖 Default / 未命中如何」是两层问题；后者属 `TModuleSelectorFilter` 的未决语义，本类单独证明不了（见 §9）。

## 2. 声明的全部属性（2 个，均必填）

`schema_reference.json` 的 `TModuleSelectorCondition_ParamEquals_Integer` 只声明 2 个属性；2 个实例都写满（fill 2/2 = 100%），无需默认值假设。

| 属性 | 类型 | prop_id | 填充 | 语义 / 实测 |
|---|---|---:|---:|---|
| **`ParamId`** | `Int32` | 718 | 2 / 2 | 要读取的运行时参数编号。全库 2 个实例都 = **11**。同族 `ParamEquals_Boolean` 的 `ParamId=23` 只出现在 1 个对象 `#108459`，不是本类。 |
| **`ParamValue`** | `Int32` | 719 | 2 / 2 | 相等比较的期望值；只有 **1** 与 **2**（`#47302=1`、`#47303=2`）。只在 Integer 类上声明；`ParamEquals_Boolean` **没有** `ParamValue`。 |

**没有其它字段**：无 ObjectReference、无 `_ShortDatabaseName`、无 debug name、无类继承字段；两个对象 `top=False`、出引用 0。NDF 内它们是内联 Int32，不是对象引用；WSD 里写作 `ParamId : t02 = 11` / `ParamValue : t02 = 1|2`（`t02` 是 Int32 类型标签）。

## 3. 两个实例（全值）与值分布

| id | ParamId | ParamValue | 表达式 | top | debug name | 出边 | 直接入边 | 直接 filter | 条件树含它的 filter |
|---:|---:|---:|---|---|---|---:|---:|---:|---:|
| **#47302** | 11 | 1 | `P11 == 1` | False | 无 | 0 | **19** | 17 | 19 |
| **#47303** | 11 | 2 | `P11 == 2` | False | 无 | 0 | **2,231** | 2,229 | 2,231 |

- `ParamId`：只有一个取值 **11**（2/2）。
- `ParamValue`：只有 **1** 和 **2**；按条件树叶计：1 出现 19 次、2 出现 2,231 次（约 99.16% 的叶是 2）；按直接 filter 计：17 vs 2,229。
- **注意「谁用得多」有两种相反口径**：按直接 filter / 叶数，`#47303`（2）压倒性多；但按最终被 selector 引用的边数，`#47302`（1）反而更多（10,891 vs 8,166），因为它被公共无 Descriptor 的 `#34407/#34410/#81169` 链共享（见 §4）。

## 4. 引用关系（全量，两个方向）

### 4.1 出边：0

两个对象都只有 2 个 Int32，**没有任何 ObjectReference**；没有可顺着找到的「参数定义」「枚举」或子条件。

### 4.2 直接入边（全对象递归扫描的 ObjectReference）

| 目标 | 总入边 | `TModuleSelectorFilter.Condition` | `TModuleSelectorCondition_OR` | `TModuleSelectorCondition_AND` | 其它 |
|---:|---:|---:|---|---|---|
| `#47302` | **19** | 17 个 filter | `#47305.A`、`#94109.B`（各 1） | — | 0 |
| `#47303` | **2,231** | 2,229 个 filter | `#47305.B`（1） | `#102816.A`（1） | 0 |

没有来自其它类或其它属性的引用；没有 top 引用。两个对象都被大量共享。

### 4.3 经 OR/AND 的间接 filter

| 条件根 | filter | 表达式 | selector 边 | 单位模块槽 | 控制器 |
|---|---|---:|---:|---:|---|
| `#47305` | `#34410`（无 Descriptor） | OR(P11==1, P11==2) | 3,741 | 36,327 | 21 种 |
| `#94109` | `#81169`（无 Descriptor） | OR(AND(P11==2,Bool23), P11==1) | 2,194 | 2,204 | 全 LabelController |

两者都**同时含 `#47302` 与 `#47303`**（`#47303` 经 `#102816` 也可达）。除这两个 filter 外，没有别的 filter 经组合节点间接使用这两个叶。

### 4.4 selector / 单位覆盖（直接 vs 条件树含叶）

| 目标 | 直接 filter | 直接 Selection 边 | 直接单位槽 | 直接单位 | 条件树含叶的 filter | 全部 Selection 边 | 全部单位槽 | 全部单位 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `#47302` | 17 | 4,956 | 18,525 | 4,814 | **19** | **10,891** | **57,056** | **4,814** |
| `#47303` | 2,229 | 2,231 | 6,945 | 4,431 | **2,231** | **8,166** | **45,476** | **4,486** |

- 分母：`TModuleSelector` 10,918 个；顶层单位 4,845 个（`TUniteAuSolDescriptor` 2,204 + `TUniteDescriptor` 2,641）；单位模块槽共 78,247，其中 selector 槽 61,797。
- 含 `#47302` 的条件树覆盖 **10,891 / 10,918 个 selector（99.75%）**、**4,814 / 4,845 个单位（99.36%）**；含 `#47303` 的覆盖 8,166 个 selector（74.79%）、4,486 个单位（92.59%）。两叶都没覆盖到的单位 31 个。
- 按 selector 槽计：`#47302` 覆盖 57,056 / 61,797（92.33%），`#47303` 45,476 / 61,797（73.59%）。

### 4.5 共享排行（按直接入边）

`#47303` 2,231 → `#47302` 19 → `#47305`/`#94109`/`#102816`/`#108459` 各 1。**两个整数叶是全库共享最广的两个 condition 对象**；没有私有副本。

## 5. 典型样本

### 5.1 T-34：一个单位里同时用到两支

`Unit_T34_85M #19914`：25 个 Modules = 20 selector + 5 直挂；21 条 Selection 链接**全部**含至少一个整数叶。

| 路径 | filter | 条件（叶） | 槽 / 备注 |
|---:|---|---|---|
| 直接 `#47302`（7 条） | `#34407` × 5 | 11 == 1 | TypeUnit `#28609`、Experience `#20865`、CompanyUnit `#28610`、ScannerConfiguration `#22899`、Selection `#20882` |
| | `#34635` | 11 == 1 | Position `#21125` → `#47498`（P11=1 精简 Position） |
| | `#34429` | 11 == 1 | Cadavre `#20878` → `#47335`（selector 无 Default） |
| 直接 `#47303`（2 条） | `#41575` | 11 == 2 | TypeUnit `#28609` 的第二分支 → `#53656`（瘦身 TypeUnit） |
| | `#34428` | 11 == 2 | GhostManager `#20877` → `#47334`（selector 无 Default） |
| 间接（12 条） | `#34410` | `#47305` = OR(11==1, 11==2) | CriticModule、TargetCoordinatorModule、Inflammable、Visibility、WeaponManager、Damage、Halo、MouvementHandler、Fuel、Scanner、IAStratModule、StateEngine |

`Company_T34_85M #53657`（7 个模块）也全部可达这两个叶：Label `#70656` → `#81169`（`#94109`，双叶）；TargetManager `#58981` → `#81171`（只用 `#47303`）；StateEngine `#58982` / ModernWarfareOrderable `#58983` / GroupableUnit `#58984` / IAStratModule `#21184` → `#34410`（双叶）；Selection `#20882` → `#34407`（只用 `#47302`）。

### 5.2 其它代表样本（按「条件 → 过滤器 → 描述符」）

| filter | 条件 | Descriptor 目标 | selector 边 / 单位槽 | 说明 |
|---:|---|---|---:|---|
| `#34407` | `#47302` P11==1 | 无 | 4,927 / 14,094 | 公共 P11=1 门；7 种控制器；T-34 的 TypeUnit/Experience/CompanyUnit/ScannerConfiguration/Selection |
| `#34410` | `#47305` OR(1,2) | 无 | 3,741 / 36,327 | 公共「1/2 两场景都过」门；21 种控制器；T-34 12 条 |
| `#81169` | `#94109` OR(AND(2,Bool23),1) | 无 | 2,194 / 2,204 | Label 公共门（全部 LabelController） |
| `#81171` | `#47303` P11==2 | 无 | 3 / 2,491 | TransporterCompany×2 + TargetManager×1 |
| `#41575` | `#47303` P11==2 | `#53656` TTypeUnitModuleDescriptor | 1 / 2,204 | T-34 的 P11=2 瘦身分支（2,204 个 TypeUnit 覆盖之一） |
| `#34635` | `#47302` P11==1 | `#47498` TPositionModuleDescriptor | 4 / 384 | T-34 Position 精简覆盖；4 个 selector 共用 |
| `#34428` | `#47303` P11==2 | `#47334` TGhostManagerDescriptor | 1 / 2,227 | GhostManager，无 Default |
| `#34429` | `#47302` P11==1 | `#47335` TModernWarfareCadavreModuleDescriptor | 1 / 1,291 | Cadavre，无 Default |
| `#47208` | `#47303` P11==2 | `#58908` TApparenceModelModuleDescriptor | 1 / 23 | 23 个 FOB 的 Apparence 覆盖之一（只换 GfxDescriptor） |

### 5.3 直接 filter 的完整分组

- **`#47302` 的 17 个**：`#34407`（无 Descriptor，4,927 边 / 14,094 槽）；11 个 TPosition（`34413, 34538, 34626, 34635, 43695, 43764, 45193, 45211, 45223, 45249, 45347`；24 边 / 2,204 槽）；5 个 TCadavre（`34429, 34549, 43706, 45205, 47211`；5 边 / 2,227 槽）。
- **`#47303` 的 2,229 个**：2,204 个 TTypeUnit（2,204 边 / 2,204 槽，含末尾 `#113407`、`#113425`）；23 个 TApparenceModel（23 / 23）；1 个 TGhostManager `#34428`（1 / 2,227）；1 个无 Descriptor `#81171`（3 / 2,491）。

## 6. 语义解读：`ParamId` 与 `ParamValue` 到底怎么读

**数据直接支持的**

- 类名 `TModuleSelectorCondition_ParamEquals_Integer` + 两个 Int32 字段：这是「整数参数相等」比较，`ParamId` 指定参数、`ParamValue` 指定期望值。所有证据都符合 `ParamId == ParamValue` 这种读法。
- 参数轴只有一个：**`ParamId=11`**。比较值只有 **1** 和 **2**。`OR(#47302,#47303)` 等价于 `P11 ∈ {1,2}`，`#94109` 额外要求 `Bool(P23)` 只在 P11=2 分支生效。
- 上下文线索（都是**结构性**，不是实测）：
  - P11=2 一侧：`TTypeUnitModuleDescriptor` 瘦身覆盖 2,204 个、`TApparenceModelModuleDescriptor` 另一份 GfxDescriptor 23 个、`TGhostManagerDescriptor` 只在 2。
  - P11=1 一侧：`TPositionModuleDescriptor` 精简覆盖 11 个、`TModernWarfareCadavreModuleDescriptor` 只在 1。

**不知道的（不要写成事实）**

- `ParamId=11` 是什么运行时参数、1 和 2 各对应哪个场景（军械库 / 牌组、部署、战斗、FPV spawned-object 等），**没有钉死**。FPV 代码注释说 `CreateSpawnedUnit uses the spawned-object context (ParamId 11 = 1)`，但同一份 FPV 经验又要清空 CompanyUnit/TypeUnit/Selection 的 Selection 才保住模块——与「11=1 会命中 #34407」有张力。rd_mod 的 `WEAPON_TARGET_SYSTEM.md` 也明说「本轮未最终解释 ParamId11 的各阶段含义」。
- 没有官方/社区文档给 11 命名；NDF 字符串表无 Armory/Context 等名字，WarGame3.exe 字符串也未见参数 11 的枚举名（详见 §11）。
- 未知 `ParamValue`/未知 `ParamId` 时是 false、出错还是另有含义，未知；是否严格相等也未实测（TPEQ-02）。

## 7. 怎么用 / 怎么改

### 7.1 先复用现成谓词

| 想表达 | 用哪个 condition | 谁在用 |
|---|---|---|
| P11 == 1 | `#47302` | `#34407` 及 16 个 P11=1 带 Descriptor 的 filter |
| P11 == 2 | `#47303` | `#81171` 及 2,228 个 P11=2 带 Descriptor 的 filter |
| P11 ∈ {1,2} | `#47305` | 唯一 filter `#34410`（3,741 条边） |
| P11==1 OR (P11==2 AND Bool23) | `#94109` | 唯一 filter `#81169`（Label，2,194 条边） |

把 condition 的 ObjectReference 填到 `TModuleSelectorFilter.Condition`，或填到已有 OR/AND 的 A/B。**不要在单位模块表里直接写 ParamId/ParamValue**：这两个字段在条件对象上，条件对象由 filter 引用。

### 7.2 克隆与重指（最重要）

1. **克隆叶子**：clone `#47302` 或 `#47303`（新对象 id），在新对象上改 `ParamValue`。若这个叶在 OR/AND 内，还要把 OR/AND 及祖先节点 clone 并重指 A/B（`#47305/#94109/#102816` 也是共享的）。
2. **克隆 filter**：clone `TModuleSelectorFilter`，把 `Condition` 重指到第 1 步的 clone；如果要改 Descriptor，clone 目标描述符并重指 `Descriptor`。
3. **接回 selector**：在**克隆后的** `TModuleSelector.Selection` 里把旧 filter 引用换成 clone filter。不要在共享 selector 的 Selection 上直接替换，也不要修改公共 filter（`#34407/#34410/#81169/#81171`）。
4. **保持类型**：`ParamId`/`ParamValue` 是 Int32，不是对象引用、不是 TableString；`ParamEquals_Boolean` 不能当整数类用（它只有 `ParamId=23`、无 `ParamValue`）。
5. **不要发明**：`ParamId=12`、`ParamValue=0/3`、新的 AND/OR 组合、`_NOT`/`_FlagMatch`/Float/String 条件——原版 NDF 没有样本。

### 7.3 当前 `/unit` 编辑器与工程

- `data/editor/project.json`：206 个 modules 中有 `tmoduleselectorcondition_paramequals_integer_47302`（`{ParamId:11, ParamValue:1}`）、`tmoduleselectorcondition_paramequals_integer_47303`（`{11,2}`）与 `tmoduleselectorcondition_or_47305`；**没有** `#94109/#102816/#108459`。6 个 filter 的 Condition 引用：`34407→47302`、`41575→47303`、`34410→47305`、`34635→47302`、`34428→47303`、`34429→47302`；T-34 的 21 条 selection 链接全部能解析。没有 `TModuleSelector` 对象（selector 被展平成 `unit.modules[]` 的 `{controller, default, selection}`）。
- 通用 `set`（unit_editor）/`set_prop`（assemble_model）能改这两个 module 的 Int32，但改的是**共享 condition**（项目内 34407/34635/34429 或 41575/34428 会同时变）；先 clone。
- `add_unit_module` 克隆模板后追加的 link 固定 `selection: []`；**没有**修改 `unit.modules[i].selection` 或新建 filter 的 op。要加/换分支需直接改 `project.json` 的 `link.selection`（并补 filter/condition/descriptor 对象），或补一个 assemble_model op；改完用 `check`。
- `clone_module` 只做 JSON 深拷（引用仍共享）；`core/deep_clone.py` 的 `CLONE_CLASSES` 含 `TModuleSelector`，**不含 `TModuleSelectorFilter` 与 4 个 condition 类**；`_collect` 只沿 CLONE_CLASSES 递归，所以整单位深克隆后 Selection 仍指向原全库共享 filter（以及旧覆盖目标）。

### 7.4 不要做

- 不要原地改 `#47302`/`#47303` 的 `ParamValue` 或 `ParamId`（见 §8 第 1 条）。
- 不要给 `ParamEquals_Boolean` 加 `ParamValue`；不要把它的 `ParamId=23` 当整数参数。
- 不要给无 Default 的 Ghost/Cadavre selector 清掉条件或补 Default（本类相关：`#34428` P11=2、`#34429` P11=1）。

## 8. 坑

1. **只读公共件（最大的坑）**：`#47302` 19 条直接入边 / 19 个 filter → 10,891 条 selection 边 / 57,056 个单位槽 / 4,814 个单位；`#47303` 2,231 条 / 2,231 个 filter → 8,166 条边 / 45,476 槽 / 4,486 单位。改任一字段都是全库级改动。
2. **克隆要成套**：leaf →（OR/AND 及祖先）→ filter → selector.Selection（必要时 Descriptor）；漏一层就不隔离。只 clone condition 不改引用者不生效；只 clone filter 则 Condition 仍指共享叶。
3. **两个对象都 top=False、无 debug name、无 `_ShortDatabaseName`、0 出边**；只有 2 个 Int32，别去找不存在的参数定义对象。
4. **P11 的 1/2 场景含义未定**。不是「升级等级」；也不能写死「军械库=1 / 战场=2」。FPV 的 spawned context=1 注释与 FPV 清空 Selection 的实际做法有张力。
5. **所有 filter 都含 P11 叶**（2,248/2,248；17 only-1、2,229 only-2、2 both、0 none）；每个 filter 都受这条轴影响，不存在“与 P11 无关”的 filter。
6. **值域封闭**：`ParamId` 只有 11，`ParamValue` 只有 1/2。0/3/负数、ParamId=12 无样本；严格 `==` 与未知值行为未实测。`ParamEquals_Boolean` 只有 ParamId=23，没有 ParamValue。
7. **OR/AND 只经 `#94109` 可达内部节点**（`#102816`、`#108459` 没有 filter 直引）；把内部节点直接挂到别的 filter 上没有原版样本。
8. **无 Descriptor 不等于没用到条件**：`#34407`（P11=1）与 `#81171`（P11=2）就是无 Descriptor 的公共门；它们是真门控还是 no-op 仍未定（TModuleSelectorFilter TF2/TF3）。
9. **共享不止本类**：4 个公共 filter 与 6 个 condition 都全局共享；T-34 的 `#34635` 还另有 3 个 selector 共用，改前数引用。
10. **编辑链路缺口**：`add_unit_module` 写 `selection:[]`；无改 selection 的 op；`deep_clone.CLONE_CLASSES` 不含 filter/condition；project 只有 `47302/47303/47305`，没有 `94109/102816/108459`。手工改 project 后要 check + 回读。
11. **WSD 语法**：`ParamId : t02 = 11` / `ParamValue : t02 = 1|2` 是 Int32 文本语法，不是对象引用；`t02` 是类型 tag。社区 wiki 的「make all selectorconditions top objects」是 Toolkit 编辑提示，原版 6 个 condition 在 `everything.ndfbin` 里都 `top=False`；不要据此改 TOPO（未测）。
12. **exe 里有但 NDF 没实例化**：`ParamEquals_Float/String/WString`、`_NOT`、`_FlagMatch` 等只存在于 RTTI/字符串；不能当现有样本。

## 9. 未知、实验规格（全部 not_run；交 lead 统一测试通道）

| 实验 | 想验证什么 | 要点 |
|---|---|---|
| **TPEQ-01** `param11-context-map` | P11 的 1/2 是哪个场景；叶求值是否由 ParamValue 决定 | 克隆 T-34 TypeUnit 双 filter 链（#28609 + 两 filter + 两 condition + 两 descriptor）；A=clone 47303(11,2)，B=把 clone 的 ParamValue 改 1，C=反向改。把 P11=2 描述符的 NameInMenuToken 改唯一名；在军械库/战斗/FPV context 看哪个场景显示唯一名。可与 TF1 合并。 |
| **TPEQ-02** `out-of-vocabulary-integer` | 是否严格整数 `==`；样本外 ParamValue/ParamId 行为 | 克隆 TypeUnit selector，Selection 只放一条带 Descriptor 的 filter：#A (11,2) 阳性对照；#B (11,3)；#C (12,2)；#D (11,0)；两 descriptor 用可辨认名称。看 B/C/D 是否出现、是否崩溃/报错。 |
| **TPEQ-03** `clone-isolation-project-roundtrip` | 克隆隔离 + project.json→NDF 写回 | project 副本：clone 47302 改 2；clone 47305 与 filter 34407/41575 重指；selector.Selection 换 clone。确认原 47302 仍 (11,1)、原 10,891 条 selection 链不变；记录无 selection op、add_unit_module `selection:[]`、deep_clone 缺口。 |

**与 filter 档案的交叉**：filter 级行为（命中带 Descriptor 是否覆盖 Default、未命中是否回退 Default、空 Selection、多 filter 优先级、Bool23 含义）已由 `TModuleSelectorFilter` 深档的 TF1–TF6 覆盖；本类的 TPEQ-01 是其中 P11 轴的叶级特化。

**open questions（与 JSON 一致）**

1. **ParamId=11 是谁**？1 与 2 分别是什么场景？数据线索（P11=2 → TypeUnit 瘦身/Apparence 换 Gfx/Ghost 只在 2；P11=1 → Position 精简/Cadavre 只在 1；FPV spawned=1 注释与 FPV 清空 Selection 的张力）不能钉死。
2. **P11 在什么上下文有值**？缺少该参数时是 false、跳过还是报错？无实机/日志证据。
3. **是否严格整数 `==`**（不是 >=/位标志）？ParamValue 可否是 0/3/负数？ParamId=12 会怎样？无样本，需 TPEQ-02。
4. 为什么只有 **ParamId=11 的 1/2** 两个整数实例？是否还有运行时才出现的上下文值没有做成 NDF 条件？
5. EXE 还有 `_NOT`、`_FlagMatch`、`ParamEquals_Float/String/WString` 等类，但 NDF 没有实例；能否新建这些类或新 ParamId？无原版样本。
6. 社区 wiki 要编辑时把「all selectorconditions」设 top objects，原版 6 个 condition 却都 `top=False`；这是工具流要求还是运行时必需？未测。
7. 本类真值如何与 filter 的命中/回退语义组合？仍是 TModuleSelectorFilter 的未决项（TF1–TF3），本类单独不能证明。
8. 从 project.json 写回新 clone condition/filter 的端到端路径、/unit 的 selection 编辑 op、deep_clone 覆盖何时补齐，均未定。

## 10. 证据摘要（全部可复算）

- **全库** `data/ndf/everything.ndfbin`（Build 131544）：375 类 / 126,019 对象 / 1,996 个属性声明；本类 2 个实例 `#47302`=(11,1)、`#47303`=(11,2)，类只声明 ParamId(prop 718)、ParamValue(prop 719) 两个 Int32，两实例都填满、`top=False`、无 debug name、无其它属性、出边 0。
- **入边**（全对象 ObjectReference 递归扫描）：`#47302` 19 = filter.Condition 17 + OR.A 1（#47305）+ OR.B 1（#94109）；`#47303` 2,231 = filter.Condition 2,229 + OR.B 1（#47305）+ AND.A 1（#102816）；没有其它来源。
- **条件族** 4 类 6 对象（§1 表）；节点入边 #47305 1、#94109 1、#102816 1、#108459 1；叶：P11 2,250 个（1→19、2→2,231），P23 布尔叶 1 个；2,248 filter 全部含 P11 叶（17 only-1 / 2,229 only-2 / 2 both / 0 none）。
- **直接覆盖**：`#47302` 17 filter / 4,956 边 / 18,525 槽 / 4,814 单位；`#47303` 2,229 filter / 2,231 边 / 6,945 槽 / 4,431 单位。**条件树**：`#47302` 19 filter / 10,891 边 / 57,056 槽 / 4,814 单位；`#47303` 2,231 / 8,166 / 45,476 / 4,486。分母 10,918 selectors、4,845 单位、61,797 selector 槽（78,247 总槽）。
- **直接分组**：`#47302` = #34407 无 Descriptor（4,927 / 14,094）+ 11 TPosition（24 / 2,204）+ 5 TCadavre（5 / 2,227）；`#47303` = 2,204 TTypeUnit（2,204 / 2,204）+ 23 TApparence（23 / 23）+ 1 TGhostManager #34428（1 / 2,227）+ #81171 无 Descriptor（3 / 2,491）。
- **间接**：#34410（via #47305）3,741 边 / 36,327 槽 / 21 控制器；#81169（via #94109）2,194 边 / 2,204 槽 / 全 LabelController。
- **T-34** `#19914`：25 Modules（20 selector + 5 直挂）、21 条 Selection → 全部含 P11 叶；7 条直接 #47302（#34407×5、#34635、#34429）、2 条直接 #47303（#41575、#34428）、12 条 via #34410。公司 `#53657`：7 模块 → #81169 1、#81171 1（47303）、#34410 4、#34407 1（47302）。
- **project.json**：206 modules；含 2 个 Integer condition + OR #47305；无 94109/102816/108459；6 filter Condition 均解析；21 selection 链接解析；无 TModuleSelector 对象；add_unit_module `selection:[]`；无 selection 修改 op；deep_clone.CLONE_CLASSES 无 filter/condition。
- **WSD**：`XJU9_ZTZ_99A_CHI.unit.wsd:45-66`（TypeUnit 两条件 11==1 / 11==2；后者带 TTypeUnit Descriptor）；`:1196-1216`（Label 的 OR(AND(11==2, Boolean 23), 11==1)）。
- **RTTI/EXE**：`re_rtti.txt:7301-7326` 与 WarGame3.exe（30,103,040 bytes）字符串都有 ParamEquals 的 int/bool/float/string/wstring、_NOT、_FlagMatch 等类名；NDF 只实例化 4 类 6 对象；exe 里无参数 11 的枚举/上下文名。
- **BigMek 存档旁证**：`editor_property_map.json` 的该表 `objects=2, units_using=4814, category=module_wiring, control=number, clone_policy=clone`（4814 与 #47302 树覆盖单位数一致）；`zh_labels.json` 类名「模块选择条件(整数等于)」，ParamId=参数ID、ParamValue=参数值。
- **社区**：WGRD-Mod-Toolkit 的 units.md / values-and-ownership.md 无相关说明（grep 0）；GitHub Wiki 只列 selectorconditions 要设 top objects，未解释 ParamId；web_search 3 组查询无有效结果。

## 11. 来源

- 规则：`docs/modules/DEEP_PLAN.md` §2；`docs/modules/05-identity-logic.md:234-248`；`docs/modules/00-overview.md:62,64,84,98,99`；`docs/NDF_DATA_GRAMMAR.md:273-294`；`docs/UNIT_SCHEMA.md:475-476,547,550`。
- 前作：`docs/modules/deep/TModuleSelectorFilter.json` / `.md`（batch7）、`TModuleSelector.json` / `.md`（batch1）、`TCompanyUnitModuleDescriptor.md:51,394,441,450`、`TGfxDescriptorModifyLevelBuild.md:49,263,269`。
- 数据/代码：`data/ndf/everything.ndfbin` 全库重算（%TEMP% 只读脚本）；`data/reports/schema_reference.json`；`data/editor/project.json`；`core/unit_model.py:95-102,265-319`；`core/assemble_model.py:275-297`；`core/deep_clone.py:19-32,49-64`。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/units.md`、`values-and-ownership.md`、`decks.md:45-53`；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:236`、`WEAPON_TARGET_SYSTEM.md:77-79`；`tank_model_creation.md:168`；`development/logs/2026-12-08-model-refinement.md:65`；`fpv/build_data.py:225-232`；[TK3600's cheat sheets（GitHub Wiki 镜像）](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)。
- WSD/RTTI/存档：`XJU9_ZTZ_99A_CHI.unit.wsd:45-66,1196-1216`；`archive/shelved/reverse_engineering/re_rtti.txt:7295-7326`；`archive/shelved/bigmek_data/schema/editor_property_map.json`、`property_classification.json`；`archive/shelved/projects/editor/zh_labels.json`；本机 `WarGame3.exe` 只读字符串扫描。
- 完整 `sources` 清单（含逐条说明与社区检索说明）见 [JSON](../../../data/modules/deep/TModuleSelectorCondition_ParamEquals_Integer.json)。
