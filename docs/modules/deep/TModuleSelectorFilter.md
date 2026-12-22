# TModuleSelectorFilter · 选择器过滤器表（深度档案）

> 状态 **needs_test**（结构确定；运行时语义待实验） · 置信度 结构=确定 / 运行时=推测  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`（T-34 公司 `#53657`）。  
> 机器可读版：[TModuleSelectorFilter.json](../../../data/modules/deep/TModuleSelectorFilter.json) · 作者 deep-selectorfilter · 2026-12-21

## 1. 一句话 & 为什么存在

**它是 `TModuleSelector.Selection` 里的一条「条件分支」：`Condition`（必填）判定命中时，用可选的 `Descriptor` 顶替 selector 的 `Default`。** 它自己不含控制器名、名字或任何数值——只是一个「如果…则换成…」的二元组。

```text
unit.Modules["TypeUnit"]                     例：Unit_T34_85M #19914
  → TModuleSelector #28609   ControllerName="TypeUnitController"
        Selection = [ TModuleSelectorFilter #34407  { Condition → #47302 (P11==1) }                        ← 无 Descriptor
                      TModuleSelectorFilter #41575  { Condition → #47303 (P11==2), Descriptor → #53656 } ]  ← 瘦身 TTypeUnit
        Default   → TTypeUnitModuleDescriptor #41576   （完整件：带 Filters / GenerateName / UnitInfoJaugeType）
```

| 部分 | 职责 |
|---|---|
| `Condition` | 对运行时参数求值；全库条件树只涉及 `ParamId=11`（整数 1/2）与 1 处 `ParamId=23`（布尔） |
| `Descriptor` | 命中的分支目标（2,244/2,248 有）；没有就只剩 Condition |

全库 **2,248 个 filter** 全部被 `TModuleSelector.Selection` 引用（**13,122 条**，无孤立、无其它入边）。其中 **2,239 个只用一次**；9 个共享 filter 吃下 10,883 条（82.9%），头 4 个无 Descriptor 的公共 filter 就占 **10,865 条（82.8%）**。它们和 6 个 condition 对象是**只读公共件**，绝不原地改。

```text
TModuleSelector.Selection[]
  └─ TModuleSelectorFilter
       ├─ Condition  → TModuleSelectorCondition_*（必填，2248/2248）
       └─ Descriptor → 模块描述符（可选，2244/2248；条件命中时覆盖 Default）
```

---

## 2. 声明的全部属性（2 个）＋ 条件侧字段（4 个）

`schema_reference.json` 的 `TModuleSelectorFilter` 只声明 2 个属性；本表覆盖这两个。条件侧的字段属于 `TModuleSelectorCondition_*` 四个类，写在下表后半供改条件时查。

| 属性 | 声明类型 | 填充 | 含义 / 实测 |
|---|---|---:|---|
| **`Condition`** | `ObjectReference → TModuleSelectorCondition_*` | 2,248 / 2,248 (100%) | 必填。全库只引用 6 个 condition 对象、4 个类。直接引用：`#47302` 17 个 filter、`#47303` 2,229 个、`#47305` 1 个、`#94109` 1 个；`#102816`/`#108459` 只经 `#94109` 可达。**每个 filter 的条件树都含至少一个 `ParamId=11` 比较**；整数取值只有 1 / 2；1 个 filter 额外含 `ParamId=23` 布尔比较。 |
| **`Descriptor`** | `ObjectReference → 模块描述符` | 2,244 / 2,248 (99.82%) | 可选。命中时替换 selector 的 `Default`（数据形态支持；读法与不确定性见 §9）。2,244 个 filter 各指向 1 个**互不相同**的描述符，只有 5 个目标类：`TTypeUnitModuleDescriptor` 2,204、`TApparenceModelModuleDescriptor` 23、`TPositionModuleDescriptor` 11、`TModernWarfareCadavreModuleDescriptor` 5、`TGhostManagerDescriptor` 1。缺的 4 个正是无 Descriptor 的公共 filter。 |

**条件侧字段（属于 condition 类，不属于本类；改条件时要用）**

| 字段 | 声明在 | 类型 | 全库取值 |
|---|---|---|---|
| `ParamId` | `ParamEquals_Integer`（2 个对象）/ `ParamEquals_Boolean`（1 个对象） | Int32 | 只有 **11**（整数，所有 filter 条件树都有）与 **23**（布尔，1 个 filter 经 `#94109` 使用） |
| `ParamValue` | `ParamEquals_Integer` 独有 | Int32 | 只有 **1** 与 **2**。filter 级叶节点：值 1 出现 19 次、值 2 出现 2,231 次（同一个 filter 可在一个 OR 里出现两次） |
| `A` / `B` | `_OR`（2 个对象）/ `_AND`（1 个对象） | ObjectRef → 条件对象 | `OR`、`AND` 的左右操作数，可嵌套 |

> `TModuleSelectorCondition_ParamEquals_Boolean` **只有 `ParamId`，类上没有 `ParamValue` 字段**。别按「布尔比较要写 true」去找不存在的字段；它比较的是什么值，见 §9。

---

## 3. 条件对象全库盘点（6 个对象 / 4 个类）

```text
#47302  ParamEquals_Integer { ParamId=11, ParamValue=1 }      ── P11 == 1
#47303  ParamEquals_Integer { ParamId=11, ParamValue=2 }      ── P11 == 2
#47305  OR  { A=#47302, B=#47303 }                            ── (P11 == 1) OR (P11 == 2)
#94109  OR  { A=#102816, B=#47302 }                           ── ((P11==2) AND Bool(P23)) OR (P11==1)
           ├─ #102816  AND { A=#47303, B=#108459 }            ── (P11==2) AND Bool(P23)
           └─ #108459  ParamEquals_Boolean { ParamId=23 }     ── Bool(P23)（无 ParamValue）
```

| condition id | 类 | 表达式 | 被 filter 直接引用 | 这些 filter 的 Selection 边 | 备注 |
|---:|---|---|---:|---:|---|
| `#47302` | ParamEquals_Integer | P11 == 1 | 17 个 | 4,956 | #34407 及 16 个 P11=1 带 Descriptor 的 filter |
| `#47303` | ParamEquals_Integer | P11 == 2 | 2,229 个 | 2,231 | 2,228 个 P11=2 带 Descriptor 的 filter + 无 Descriptor `#81171` |
| `#47305` | OR | (P11==1) OR (P11==2) | 1 个 | 3,741 | 唯一使用者 `#34410`（无 Descriptor） |
| `#94109` | OR | ((P11==2) AND Bool(P23)) OR (P11==1) | 1 个 | 2,194 | 唯一使用者 `#81169`（无 Descriptor，全 Label） |
| `#102816` | AND | (P11==2) AND Bool(P23) | **0** | 0 | 只被 `#94109.A` 引用 |
| `#108459` | ParamEquals_Boolean | Bool(P23) | **0** | 0 | 只被 `#102816.B` 引用；类上只有 ParamId |

**叶节点参数计数**：全部 filter 条件树共 **2,250** 个 `ParamId=11` 叶（`ParamValue=1` 19 个、`=2` 2,231 个）＋ **1** 个 `ParamId=23` 布尔叶。没有其它 ParamId、没有其它比较值。**条件词表封闭**在这一棵树上；`_AND` / `_OR` 都只是 ObjectReference 组合，没有嵌套更深的种类。

### 条件真值轮廓（哪种 P11 / Bool23 下哪些 filter 为真）

| 上下文 | 为真的 filter | 其中带 Descriptor | 为真的 Selection 边数 |
|---|---:|---:|---:|
| P11=1（Bool23 任意） | 19 | 16（11 Position + 5 Cadavre） | 10,891 |
| P11=2, Bool23=False | 2,230 | 2,228 | 5,972 |
| P11=2, Bool23=True | 2,231 | 2,228 | 8,166 |
| P11=3 或其它值 | 0 | 0 | 0 |

（边数是「为真的 filter 被多少条 selector 引用」。P11=1 时为真的 3 个无 Descriptor filter 是 `#34407/#34410/#81169`。）

**这些数字说明什么**

- P11 是**唯一主轴**：`#47302`/`#47303` 把 2,228 个带 Descriptor 的分支切成两半（2,228 per P11=2；16 per P11=1）。
- `#34410` 的 OR(1,2) 是一个「1/2 两场景都开」的公共门（3,741 条边，21 种控制器）。
- Bool23 只在 Label 的 `#81169` 里出现：**P11=1 时标签恒开（与 Bool23 无关）；P11=2 时只有 Bool23 真才开**。2,194 个 Label selector 用这个 filter；另有 1 个 Label selector `#81100` 用 `#34407`（P11=1 无 Descriptor）。
- **P11 的 1/2 分别代表哪个场景（军械库 / 战场 / spawned-object / …）没有钉死**；Bool23 是什么开关也不知道。见 §9。

---

## 4. 谁在共享这些 filter（引用数量排序）

**引用计数直方图**（按「有多少个 TModuleSelector.Selection 引用它」）：

| 引用次数 | filter 数 | 代表 |
|---:|---:|---|
| 1 | 2,239 | 绝大多数私有分支（含 2,204 个 TypeUnit 的 P11=2 分支） |
| 2 | 2 | `#34538`、`#43695`（Position 覆盖） |
| 3 | 1 | `#81171`（P11=2，无 Descriptor） |
| 4 | 2 | `#34626`、`#34635`（Position 覆盖） |
| 6 | 1 | `#34413`（Position 覆盖） |
| 2,194 | 1 | `#81169`（Label 公共门） |
| 3,741 | 1 | `#34410`（OR(1,2) 公共门） |
| 4,927 | 1 | `#34407`（P11=1 公共门） |

**全部 9 个共享 filter（引用 > 1）**；其余 2,239 个都是单用：

| filter | 条件 | Descriptor | Selection 边 | 单位槽位覆盖* | 谁用 |
|---:|---|---|---:|---:|---|
| `#34407` | P11==1 | 无 | **4,927** | 14,094 | 7 种控制器（见下表） |
| `#34410` | OR(1,2) | 无 | **3,741** | 36,327 | 21 种控制器（见下表） |
| `#81169` | OR(AND(P11=2,Bool23), P11=1) | 无 | **2,194** | 2,204 | LabelController 2,194 |
| `#34413` | P11==1 | `#47325` TPosition | 6 | 362 | PositionController；selector 20862/20918/21449/21761/30484/30520 |
| `#34626` | P11==1 | `#47492` TPosition | 4 | 545 | PositionController；selector 21087/21134/21176/21394 |
| `#34635` | P11==1 | `#47498` TPosition | 4 | 384 | PositionController；selector 21096/**21125(T-34)**/21470/22605 |
| `#81171` | P11==2 | 无 | 3 | 2,491 | TransporterCompany ×2（#59376→Default #81457、#74033→#89634）+ TargetManager ×1（#58981→#81172） |
| `#34538` | P11==1 | `#47429` TPosition | 2 | 372 | PositionController；selector 20993/21010 |
| `#43695` | P11==1 | `#55616` TPosition | 2 | 260 | PositionController；selector 30795/31042 |

\* 单位槽位覆盖 = 把引用该 filter 的每个 selector 被 `unit.Modules` 引用的次数相加（一条「单位×模块槽」链接算 1，不是去重单位数）。

### 4 个无 Descriptor 的公共 filter（不能原地改）

| filter | Condition | 引用 | 控制器分布（selector 条数） |
|---:|---|---:|---|
| `#34407` | P11==1 (`#47302`) | 4,927 | TypeUnit 2,227、CompanyUnit 2,227、GroupeCombat 372、ScannerConfiguration 97、Experience 2、Selection 1、Label 1（selector `#81100`） |
| `#34410` | OR(P11==1,P11==2) (`#47305`) | 3,741 | WeaponManager 2,008、MouvementHandler 559、MissileCarriage 489、Fuel 281、Damage 209、IAStrat 78、Scanner 26、ModernWarfareOrderable 24、Visibility 20、ModernWarfareSupply 18、CriticalEffect 9、Halo 5、StateEngine 4、Transporter 3、CommandManager 2、ScannerConfiguration 1、GroupableUnit 1、TargetCoordinator 1、Inflammable 1、Capturable 1、AttacheAeroport 1 |
| `#81169` | OR(AND(P11==2, Bool23), P11==1) (`#94109`) | 2,194 | LabelController 2,194（全部） |
| `#81171` | P11==2 (`#47303`) | 3 | TransporterCompany 2、TargetManager 1 |

> 无 Descriptor 的 filter 在语义上未必是空操作：如果「未命中 = 模块不启用」，它们就是控制一个模块在什么场景存在的**门**；如果「未命中 = 仍用 Default」，它们就是 no-op。静态数据不能区分（实验 TF2/TF3）。4 个公共 filter 合计占 10,865/13,122 条边。

### 带 Descriptor 的 filter 按目标类

| 目标类 | filter 数 | Selection 边 | 条件 | selector 的 ControllerName | 说明 |
|---|---:|---:|---|---|---|
| `TTypeUnitModuleDescriptor` | 2,204 | 2,204 | P11==2 | TypeUnitController | 每个 TypeUnit selector 一个，全部不同对象；瘦身件 |
| `TApparenceModelModuleDescriptor` | 23 | 23 | P11==2 | MainApparenceController | 23/23 只换 GfxDescriptor |
| `TPositionModuleDescriptor` | 11 | 24 | P11==1 | PositionController | 5 个 filter 被 2–6 个 selector 共享（18 条） |
| `TModernWarfareCadavreModuleDescriptor` | 5 | 5 | P11==1 | CadavreController | 所在 selector 无 Default |
| `TGhostManagerDescriptor` | 1 | 1 | P11==2 | GhostManagerController | 所在 selector 无 Default |
| **合计** | **2,244** | **2,257** |  |  | 所有目标互不相同 |

**结构性校验（全库重算）**：2,244 个 Descriptor 目标对象**全部只有 1 条入边**（即其 filter 的 `Descriptor`；无 selector.Default、无其它引用），2,244/2,244；`Descriptor.ControllerName == 所在 selector.ControllerName` 全对（0 例外）；有 Default 的组里 `Descriptor` 类与 Default 类一致；`filter.Descriptor` 与 selector.Default 相同的样本 **0** 个。

---

## 5. Descriptor 目标盘点（5 类，2,244 个唯一样本）

### 5.1 TypeUnit 的 2,204 个 P11=2 覆盖是「瘦身件」

- 键的并集只有 5 个：`ControllerName`、`MotherCountry`、`NameInMenuToken`、`TypeUnitHintToken`、`TypeUnitValue`。
- 相对各自 Default 缺：`GenerateName` **2,204/2,204**、`Filters` **2,163**、`UnitInfoJaugeType` **2,033**、`Training` 372、`Sailing` 32、`CIWS` 32。
- 没有新增键；`TypeUnitValue` 与 Default **同有同无**（有 1,391 个，无 813 个；813 个的 Default 也没有它）。
- **T-34 例子**：filter `#41575`（Condition `#47303` P11=2）→ Descriptor `#53656`：`ControllerName=TypeUnitController`、`TypeUnitValue=4`、`TypeUnitHintToken=935153265904`、`NameInMenuToken=32280711575`、`MotherCountry=RDA`。它的 Default `#41576` 是带 `Filters` 4 轴、`GenerateName=True`、`UnitInfoJaugeType=2` 的完整件。
- **读法**：P11=2 场景读到的 TypeUnit 只剩身份/显示字段，牌组筛选四轴与完整名生成不来自它；P11=1 的场景走 Default 完整件（间接说明 1/2 是两种不同用途的上下文）。

### 5.2 Position 的 11 个 P11=1 覆盖（24 条边）是「去掉持久化/相机字段的精简件」

- 键并集：`ControllerName`、`PorteurMustBeVisible`、`Radius`、`GfxDescriptorPorteur`、`RelativeScanningPosition`、`ClampInWorld`(6)、`LowAltitudeFlyingAltitude`(7)、`NearGroundFlyingAltitude`(2)、`ClampOutMap`(5)。
- 相对各自 Default **全部缺**：`InGeoDb`（11/11）、`AddToHexagonMap`（11/11）、`CameraFollower`（11/11）；其中 1 个还缺 `MustUpdateZoneIndice`；无新增键。
- **T-34 例子**：filter `#34635`（P11=1）→ Descriptor `#47498`：`ControllerName=PositionController`、`ClampInWorld=True`、`GfxDescriptorPorteur→#18536`、`Radius=780.0`、`PorteurMustBeVisible=True`、`RelativeScanningPosition=(0,0,520)`。Default `#34664` 另带 `InGeoDb=True`、`AddToHexagonMap=True`、`CameraFollower→#47514`。
- 11 个 filter 中 5 个共享：`#34413`(6)、`#34626`(4)、`#34635`(4)、`#34538`(2)、`#43695`(2)（见 §4 表）。

### 5.3 ApparenceModel 的 23 个 P11=2 覆盖：只换 GfxDescriptor

- 键只有 `ControllerName`、`GfxDescriptor`、`PickableObject`；**23/23 的 `GfxDescriptor` 与各自 Default 不同**（例如 filter `#47208`→Descriptor `#58908`：GfxDescriptor `#81095`；其 selector 的 Default `#47209`：GfxDescriptor `#58909`）；其它键与 Default 相同。控制器全是 `MainApparenceController`；全部 P11=2 条件。

### 5.4 Cadavre（5 个，P11=1）与 GhostManager（1 个，P11=2）：所在 selector 无 Default

| filter → Descriptor | 类 | 关键字段 |
|---|---|---|
| `#34429` → `#47335` | TModernWarfareCadavreModuleDescriptor | 车：`CadavreDuration=3000.0`、`KillAsVehicule=True`、`ExplodeAtEnd=True`、`ModulesToSteal=[WeaponManager,MouvementHandler,Transporter]` |
| `#34549` → `#47439` | 同上 | 步兵：10s |
| `#43706` → `#55624` | 同上 | 直升机：3000s |
| `#45205` → `#56846` | 同上 | 固定翼：3000s |
| `#47211` → `#58911` | 同上 | 建筑：6s、`BatimentShader→#18570` |
| `#34428` → `#47334` | TGhostManagerDescriptor | 只有 `ControllerName=GhostManagerController` + `_ShortDatabaseName=GhostManagerDescriptor` |

这 6 个 filter 各自只服务一个无 Default 的 selector（`#20877`、`#20878/#21003/#30806/#32308/#34315`），是「条件存在」形态的直接样本。

---

## 6. T-34 的 21 条 Selection 链接 → 6 个 filter

`Unit_T34_85M #19914`：25 个 Modules（20 个 selector + 5 个直挂），**Selection 共 21 条链接，落在 6 个 filter 上**：

| filter | 条件 | Descriptor | 全库边数 | T-34 的槽（selector） | 用了几次 |
|---:|---|---|---:|---|---:|
| `#34407` | P11==1 | 无 | 4,927 | TypeUnit #28609、Experience #20865、CompanyUnit #28610、ScannerConfiguration #22899、Selection #20882 | **5** |
| `#34410` | OR(1,2) | 无 | 3,741 | CriticModule #20888、TargetCoordinatorModule #20861、Inflammable #20863、Visibility #20867、WeaponManager #28612、Damage #21116、Halo #20871、MouvementHandler #22640、Fuel #28607、Scanner #20875、IAStratModule #21184、StateEngine #20880 | **12** |
| `#41575` | P11==2 | `#53656` TTypeUnitModuleDescriptor | 1 | TypeUnit #28609（与 #34407 配对的两分支之一） | 1 |
| `#34635` | P11==1 | `#47498` TPositionModuleDescriptor | 4 | Position #21125 | 1 |
| `#34428` | P11==2 | `#47334` TGhostManagerDescriptor | 1 | GhostManager #20877（该 selector **无 Default**） | 1 |
| `#34429` | P11==1 | `#47335` TModernWarfareCadavreModuleDescriptor | 1 | Cadavre #20878（该 selector **无 Default**） | 1 |
| **合计** |  |  |  |  | **21** |

> 4 个无 Descriptor 公共 filter 中的 2 个（`#34407/#34410`）就覆盖了 T-34 21 条链接中的 17 条；`#34635` 另外还被 3 个 selector 共用；真正 T-34 独占的是 `#41575`、`#34428`、`#34429` 三个。  
> T-34 的 6 个 filter 中没有 `#81169`/`#81171`；T-34 的 **公司** `#53657` 的 Label selector `#70656` → `Selection=[#81169]` → Default `#87907`，这是 `#81169` 的 T-34 用例（单位本体没有 Label 槽）。

**四件套逐个看**（也就是「T-34 的 #34407/#41575/#34428/#34429」）

- `#34407`：公共 P11=1 门（无 Descriptor）。T-34 的 TypeUnit/Experience/CompanyUnit/ScannerConfiguration/Selection 5 个槽都只写了它；如果它在 P11=1 时是「用 Default」，这些槽在 P11=1 走各自 Default；若它是「未命中=关闭」，则这些模块只在 P11=1 存在（需 TF2/TF3）。
- `#41575`：T-34 专属的 P11=2 分支（入边 1）→ `#53656` 瘦身 TypeUnit。它和 `#34407` 组成 TypeUnit 的两分支；也是全库 2,204 个 TypeUnit 双分支形态的之一。
- `#34428`：T-34 专属 P11=2 → Ghost 描述符；宿主 selector `#20877` 没 Default。也就是说 T-34 的 Ghost 只在 P11=2 时存在（若条件即存在门）。
- `#34429`：T-34 专属 P11=1 → 车辆残骸描述符（3000s）；宿主 selector `#20878` 没 Default。T-34 的 Cadavre 只在 P11=1 时存在。
- 另外两个：`#34410`（OR 1,2 的共享门，12 个槽，无需分支）与 `#34635`（4 selector 共用的 P11=1 Position 精简覆盖）。

---

## 7. 怎么用 / 怎么改

### 7.1 模板与套路

| 想达到 | 写法 | 原版依据 |
|---|---|---|
| 1/2 两个场景都生效 | 引用 `#34410`（OR(1,2)）；要自建 filter 时 Condition 用 `#47305`。只在 P11=1 的门是 `#34407`（`#47302`） | `#34410` 3,741 条边、`#34407` 4,927 条边 |
| 只在 P11=1 / 只在 P11=2 | Condition=`#47302` / `#47303` | 16 个 P11=1 覆盖、2,228 个 P11=2 覆盖 |
| TypeUnit 两分支 | `Selection=[#34407(P11=1 无 Descriptor), 自己的 P11=2→瘦身 TypeUnit]`；Default 完整件 | 2,204 个 TypeUnit selector 全是 2-filter 且条件互斥 |
| 单分支覆盖、保留 Default | Position 11 个 filter：P11=1→精简 Position（去 InGeoDb/AddToHexagonMap/CameraFollower） | T-34 `#34635→#47498` |
| 无 Default 纯条件模块 | Ghost：P11=2→`#47334`；Cadavre：P11=1→5 个兵种描述符 | `#20877` 等 6 个 selector |
| Label | 2,194 个 Label 用 `#81169`：`OR(AND(P11=2, Bool23), P11=1)` | T-34 公司 Label selector `#70656` |

### 7.2 克隆与重指（最重要）

1. **filter 不能单独隔离**：`TPositionModuleDescriptor`、条件对象、TypeUnit 瘦身描述符都共享。克隆 filter 后：
   - `Condition` 仍是原 condition 引用（只读复用 OK；要改条件就另外克隆 condition 子树并重指 A/B）；
   - `Descriptor` 仍是原描述符引用（要改目标就克隆描述符，再把 clone filter 的 Descriptor 重指）。
2. **放进 selector**：在**克隆后的** selector.Selection 里把旧 filter 引用换成 clone；不要把 clone filter 接回仍共享的 selector（会改到别人）。不要在公共 filter（`#34407/#34410/#81169/#81171`）或 5 个共享 Position filter 上原地加/改 Descriptor。
3. **匹配**：filter 没有 ControllerName；Descriptor 的类与 ControllerName 必须和 selector 的 ControllerName 一致（全库 2,244 个 0 例外）。TypeUnit→TypeUnitController、Apparence→MainApparenceController、Position→PositionController、Cadavre→CadavreController、Ghost→GhostManagerController。
4. **不要给无 Default 的 selector 补 Default**，也不要清掉它唯一带 Descriptor 的 filter（原版 6 个都如此；TF3 未跑）。
5. **不要发明**：新 ParamId、新 ParamValue（0/3/…）、新的 AND/OR 组合、`_NOT`/`_FlagMatch`/Float/String 条件（RTTI 有类，但 NDF 无样本）；`Selection=[]` 或「未命中」的语义也未实测。

### 7.3 当前 /unit 编辑器与工程

- `data/editor/project.json`：206 个 modules 中有 **6 个 TModuleSelectorFilter**（34407/41575/34410/34635/34428/34429）与 **3 个 condition**（47302/47303/47305）；`Unit_T34_85M` 的 21 条 `selection` 链接全部能解析到这 6 个 filter。**没有 TModuleSelector 对象**：selector 被 `unit_model.import_unit` 展平成 `unit.modules[]` 的 `{controller, default, selection:[{$ref: filter}]}`（`core/unit_model.py:265-319`）。
- `add_unit_module` 克隆模板后追加的 link 固定 `selection: []`（`core/assemble_model.py:275-297`）——新加的模块没有条件分支。`set_prop/remove_ref/add_ref` 只改 module.props，**没有改 `unit.modules[i].selection` 或新建 filter 的 op**。要加/换分支需直接改 project.json 的 `link.selection`（并补 filter/condition/descriptor 对象），或补一个 assemble_model op；改完用 `check`。
- `clone_module` 只做 `json.loads(json.dumps(...))`（`core/unit_model.py:95-102`）：clone filter 后 Condition/Descriptor 仍是原引用，要分别 clone 并重指。
- `core/deep_clone.py:19-32` 的 `CLONE_CLASSES` 含 `TModuleSelector`、`TTypeUnitModuleDescriptor`、`TApparenceModelModuleDescriptor` 等，**不含 `TModuleSelectorFilter`、4 个 condition 类、`TPositionModuleDescriptor`、`TGhostManagerDescriptor`、`TModernWarfareCadavreModuleDescriptor`**；`_collect` 只沿 CLONE_CLASSES 递归（:62-64）。所以整单位深克隆后 Selection 仍指向原全库共享 filter（以及旧覆盖目标）——要独立变体必须手工成套克隆与重指。

---

## 8. 坑

1. **公共只读**：4 个无 Descriptor filter（10,865 条边）＋6 个 condition 对象。原地改 Condition 或给 `#34407` 加 Descriptor 会同时影响 4,927 个 selector。
2. **共享还有 5 个 Position filter**（18 条边）：`#34413`(6)、`#34626`(4)、`#34635`(4)、`#34538`(2)、`#43695`(2)。改 T-34 的 `#34635` 会改到其它 3 个 selector（还有 21096/21470/22605）。
3. **filter 没有 ControllerName**；Descriptor 的类/控制器名必须匹配所在 selector（2,244/2,244 一致；无跨控制器样本）。
4. **「命中带 Descriptor → 覆盖 Default」是结构推断**，未实机验证；「未命中 → Default」「命中无 Descriptor → Default」「Selection=[] → 无条件」全未实测（TF1/TF2/TF3）。
5. **无 Descriptor filter 未必是空操作**：它们占 82.8% 的边，是「存在门」还是 no-op 取决于未命中语义。
6. **6 个无 Default 的 selector 原版就 Unset**：Ghost `#20877`（`#34428` P11=2→#47334）；Cadavre `#20878`（`#34429`→#47335）、`#21003`（`#34549`→#47439）、`#30806`（`#43706`→#55624）、`#32308`（`#45205`→#56846）、`#34315`（`#47211`→#58911）。别补 Default；它们的 `check` Unset 警告是正常的。
7. **`ParamEquals_Boolean #108459` 只有 ParamId=23，没有 ParamValue**；「Bool(P23)」是推测读法。Label 的 `#81169` 在 P11=1 恒真、P11=2 看 Bool23；把 Label 的 filter 直接换 `#47305` 可能让 P11=2 且 Bool23=False 的标签由隐藏变可见（TF4）。
8. **AND/OR 只经 `#94109` 可达**（`#102816` 无 filter 直引、`#108459` 只被 AND 引用）；让别的 filter 直接指这些内部节点没有原版样本。
9. **TypeUnit P11=2 覆盖是瘦身件**：2,204 个的键并集只有 5 个，缺 GenerateName/Filters/UnitInfoJaugeType/Training/Sailing/CIWS；TypeUnitValue 只与 Default 同有同无（1,391 有 / 813 无）。别拿完整 Default 模板手搓「瘦身」覆盖，可能改变牌组筛选/显示名（TF1 未跑）。
10. **Position 的 P11=1 覆盖故意去掉 InGeoDb/AddToHexagonMap/CameraFollower**（11/11），1 个还去 MustUpdateZoneIndice；「补回」会抵消原版设计。
11. **ApparenceModel 的 23 个覆盖只换 GfxDescriptor**（23/23 不同），没有别的差异。
12. **2-filter 只在 TypeUnit**（2,204 个）且两条件互斥；多 filter 同时命中的优先级未知（TF5）。10,918 个原版 selector 的 Selection 全部非空；空表语义未知（TF2）。
13. **编辑器链路的坑**：`add_unit_module` 写 `selection: []`；没有修改 `link.selection` 的 op；`clone_module` 浅隔离；`deep_clone.CLONE_CLASSES` 不含 filter/condition/Position/Ghost/Cadavre。要落盘 NDF 或做单位克隆，先按 §7.2 手工成套克隆。

---

## 9. 未知与实验（全部 not_run，由 lead 统一测试通道执行）

| 实验 | 想验证什么 | 要点 |
|---|---|---|
| **TF1** descriptor-override-and-param11 | Descriptor 是否取代 Default；P11 1/2 谁是军械库/战场；未命中是否回退 Default | 克隆 T-34 TypeUnit selector #28609，Selection 只留 clone #41575；clone #41575 + #53656 并改 NameInMenuToken；A=P11=2、B=P11=1；看哪场景显示瘦身件的名字、哪场景回退完整件/模块缺失 |
| **TF2** nodescriptor-gate-vs-noop | 无 Descriptor filter 是门还是 no-op；空 Selection 语义 | 克隆 WeaponManager #28612：Selection=[] / [clone #34407] / [P11=2 无 Descriptor] / 原 #34410；看军械库与实战武器面板 |
| **TF3** unmatched-fallback | 未命中→Default 还是模块消失 | 克隆 Experience #20865（[#34407]）、Ghost #20877（无 Default，[#34428]）；换 P11 / 空 Selection 对照 |
| **TF4** bool23-label-gate | Bool23 的影响；Label 场景 | 克隆 T-34 公司 Label selector #70656；Condition 换 #47305 / #47302，比较军械库与战场标签显隐 |
| **TF5** multi-filter-priority | 多 filter 同时命中的优先级 | 克隆 TypeUnit #28609，加第二个 P11=2 带 Descriptor 分支（不同名字），看谁生效 |
| **TF6** shared-filter-clone-isolation-and-editor-wiring | 克隆隔离；/unit 的 selection 是否能持久化 | 克隆 #34635 + #47498 + selector #21125，改 Radius；确认其它 3 个 selector 不变、NDF 里只新单位变；记录当前编辑器无 add-filter op 的失败点 |

**open questions（与 JSON 一致）**

1. **P11 的 1/2 分别是什么场景**？数据内拉扯（P11=2 → TypeUnit 瘦身、Apparence 另一 GfxDescriptor、Ghost 只在 2；P11=1 → Position 精简、Cadavre 只在 1）；FPV `build_data.py:228` 注释说 `CreateSpawnedUnit` 的 spawned-object 上下文=1；rd_mod 只说「军械库等 1/2 场景」并明言「本轮未最终解释 ParamId11 的各阶段含义」。不要写死哪个是军械库。
2. Condition 命中带 Descriptor 是否覆盖 Default、未命中是否仍用 Default、命中无 Descriptor 是否等于 Default——都缺实机证据（强结构证据支持第一个）。
3. `Selection=[]` 是否无条件生效？原版 0 个空样本；FPV 代码用 `Selection=[]` 只是经验级。
4. 4 个无 Descriptor 的公共 filter 是「存在门」还是 no-op？（两者都与数据相容。）
5. `ParamId=23` 是什么开关？`ParamEquals_Boolean` 只有 ParamId 没有 ParamValue，比较的是否恒为真？为什么 1 个 Label selector `#81100` 用 `#34407` 而不是 `#81169`？
6. 多 filter 同时命中的优先级（first/last/更具体优先）未知。
7. 813/2,204 个 P11=2 TypeUnit 瘦身件与对应 Default 都没有 TypeUnitValue；缺省值如何落/继承？为什么瘦身件只保留 5 个键、缺 GenerateName/Filters/UnitInfoJaugeType 等？
8. 6 个无 Default selector 未命中是否模块消失？补 Default 或清空 filter 的后果未知。
9. EXE RTTI 还有 `_NOT`、`_FlagMatch`、`ParamEquals_Float/String/WString` 等未使用类（`archive/shelved/reverse_engineering/re_rtti.txt:7295-7326`）；能否新建这些类或新增 ParamId，无原版样本。
10. `/unit` 编辑器尚无新增/修改 `link.selection` 的 op；`deep_clone.CLONE_CLASSES` 何时补 filter/condition 类；NDF 写回链路未定。

---

## 10. 证据摘要（全部可复算）

- **全库重算** `data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象）：`TModuleSelectorFilter` **2,248**；`Condition` 2,248/2,248，`Descriptor` 2,244/2,248；无其它属性；无孤立件。
- **入边**（全对象 ObjectReference 递归扫描）：**13,122 条全部是 `TModuleSelector.Selection`**，无其它来源；最小入边 1、最大 `#34407` 4,927；`Selection` 长度 1 项 8,714 个、2 项 2,204 个（全 TypeUnitController）。
- **引用直方图**：1 次 2,239 个；2 次 2 个、3 次 1 个、4 次 2 个、6 次 1 个（见 §4）；共享 9 个 = 4 公共 + 5 Position；4 公共合计 **10,865** 条。
- **条件 6 对象 4 类**：`#47302`(11=1, 17 filter/4,956 边)、`#47303`(11=2, 2,229/2,231)、`#47305`(OR 1,2, 1/3,741)、`#94109`(OR(AND(11=2,Bool23),1), 1/2,194)、`#102816`(AND, 0 直引)、`#108459`(Boolean ParamId=23, 0 直引)。叶节点 P11 2,250 个（1→19、2→2,231）、P23 1 个。
- **Descriptor 2,244 个目标互不相同**：TypeUnit 2,204、Apparence 23、Position 11、Cadavre 5、Ghost 1。每个目标全库只有 1 条入边（其 filter.Descriptor）；`Descriptor` 与 selector.Default 相同 0 例；ControllerName 不一致 0 例。
- **T-34** `#19914`：25 Modules（20 selector + 5 直挂）；21 条 Selection → 6 filter（`#34407`×5、`#34410`×12、`#41575`→#53656、`#34635`→#47498、`#34428`→#47334、`#34429`→#47335）；公司 `#53657` Label selector `#70656`=[#81169]→#87907。
- **project.json**：6 个 filter、3 个 condition；21 条 selection 引用全部解析；无 TModuleSelector 对象（扁平 link）；`add_unit_module` 固定 `selection: []`；`deep_clone.CLONE_CLASSES` 缺 filter/condition/Position/Ghost/Cadavre。
- **WSD 反编译样本**：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:45-66`（TypeUnit filter）、`:1196-1216`（Label 的 Boolean 条件）——可看到 `Condition : t09 = …`、`ParamId : t02 = 11`、`ParamValue : t02 = 2` 的文本结构。
- **社区检索**：WGRD-Mod-Toolkit parameters 未覆盖；rd_mod `WEAPON_TARGET_SYSTEM.md:77-79` 承认 P11 未解释、`tank_model_creation.md:168` 说 F-16 的 MissileCarriage 用场景选择器（1/2）、`build_data.py:228` 注释 spawned context=1；GitHub Wiki（TK3600 cheat sheets）只写到 `tmoduleselector > TModernWarfareDamageModuleDescriptor` 与「all selectorconditions 是顶层对象」，未解释 ParamId。web_search 也找不到 ParamId=11/23 的公开定义。

**完整来源**见 JSON 的 `sources`（docs / schema_reference / 旧档 / WSD / RTTI / 社区 URL）。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（社区：tmoduleselector → TModernWarfareDamageModuleDescriptor；'all selectorconditions' 顶层对象；未提 ParamId 含义）
- https://jump2.bdimg.com/p/7218891474?pn=2（百度贴吧《战争游戏mod制作基础教程》：Modules→TModuleSelector→双击 Default）
- https://steamcommunity.com/app/919640/discussions/0/3338785229798860570/（同引擎 Steel Division 2 旁证：TModuleSelector(Default, Selection) 写法；非本作）
