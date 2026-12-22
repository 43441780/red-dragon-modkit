# TLinkToDistrictModuleDescriptor · 城镇街区链接模块描述符（深度档案）

> 状态 **needs_test** · 置信度 **确定**（结构 / 引用 / 计数）；运行期语义是强推断，见 §6、§10
> 数据基准：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象 / 1,996 属性，Build 131544）；另做全 VFS 扫描 12,093 个 ndfbin。标本 `Unit_2eme_REP_FAMAS #18649` 的公司 `Company_2eme_REP_FAMAS #47441`。
> 机器可读版：[TLinkToDistrictModuleDescriptor.json](../../../data/modules/deep/TLinkToDistrictModuleDescriptor.json) · 作者 `deep-linktodistrict` · 2026-12-22
> 关联深档：[TPositionModuleDescriptor](TPositionModuleDescriptor.md) · [TCompanyUnitModuleDescriptor](TCompanyUnitModuleDescriptor.md) · [TGroupeCombatModuleDescriptor](TGroupeCombatModuleDescriptor.md) · [TModernWarfareOrderableModuleDescriptor](TModernWarfareOrderableModuleDescriptor.md) · [TAreaEffect](TAreaEffect.md)

## 0. 速查卡

| 项 | 值 |
|---|---|
| 类名 | `TLinkToDistrictModuleDescriptor`（旧中文直译“区域连接模块”“链接到区域模块描述符”） |
| 槽键 | 公司 `Modules` 的 key **`LinkToDistrict`**（`world.ndfbin.TModuleNamesManager.LinkToDistrictModuleName`） |
| 控制器名 | **`LinkToDistrictController`**（本类 `ControllerName`；`world.ndfbin.TControllerNamesManager.LinkToDistrictControllerName`） |
| 运行期类 | `TLinkToDistrictModule`（RTTI） |
| 实例数 / 声明属性 | **1 / 2**：`ControllerName`、`RelativeScanningPosition`；两个都 1/1 填满 |
| 唯一实例 | **`#59208`**（class_idx 184；`top=False`；无 `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId`） |
| 谁引用它 | **372 条**，全部来自 `TUniteDescriptor` 公司对象（`ClassNameForDebug='Company_*'`，DescriptorId 第 3 个 u32=3）：`Modules[3]{"LinkToDistrict"}` 直挂 |
| 它引用谁 | **0 条** ObjectReference；两个字段都是标量 |
| 共享 | **`#59208` ×372**；无 clone、无第二实例；全 VFS 仅 `everything.ndfbin` 有本类 |
| 372 的等式 | = 全部 372 个 `UnitMovingType=1` 的 `TUniteAuSolDescriptor` = 有 `GroupeCombat` 的 372 个单位 = 公司 `CanEnterDistrict=True` 的 372 家 |
| 典型值 | `ControllerName="LinkToDistrictController"`（字符串表 19824）；`RelativeScanningPosition=(0.0, 0.0, 520.0)` |
| 长度单位 | 与 `TPositionModuleDescriptor` 同口径：520 raw ≈ 7 m（520/7 ≈ 74.29 raw/m；FPV 实测旁证） |
| 是什么 | 公司级**直挂**模块描述符，运行期把步兵公司（group）链接到其扫描点所在的**城镇街区 / urban sector（district）**；不是到 Army General 战役省的指针，也没有 district id |
| T-34 可达？ | **不可达**：`Unit_T34_85M #19914` 无 `GroupeCombat`，公司 `#53657` 的 8 槽无 `LinkToDistrict` |
| 建议改法 | 只改 `RelativeScanningPosition`，且先 clone `#59208` 再重指公司 `Modules['LinkToDistrict']`；**不要改 `ControllerName`** |

## 1. 它做什么

### 1.1 先把 schema 说清（权威口径）

`schema_reference.json` / `class_schema_all.json` / `UNIT_SCHEMA.md` 完全一致：本类在 `everything.ndfbin` 中只有 **1 个对象、2 个声明属性**，没有继承来的隐藏字段（NDF 类没有面向对象的继承表；`class_schema_all` 的 `properties` 就是全部）：

| prop_id | 属性 | 类型 | 填充 | 值 |
|---:|---|---|---:|---|
| 1103 | `ControllerName` | TableString | 1/1 | 字符串下标 19824 = `LinkToDistrictController` |
| 1104 | `RelativeScanningPosition` | Vector (x,y,z) | 1/1 | `(0.0, 0.0, 520.0)` |

所以它**不是**“某单位 → 某 district 描述符”的映射表：没有 district id、没有 `ObjectReference`、没有半径、没有距离、没有权重/优先级，也没有列表。它只带一个控制器分派名和一个相对扫描点。**它指向谁 = 谁都不指向；谁指向它 = 372 家步兵公司。** 这一点必须先把宣传名/旧中文直译“链接到区域”放下。

### 1.2 那它怎样“链接”到 district？（运行期读法）

- **控制器分派**：`ControllerName='LinkToDistrictController'`。RTTI 里有 `TLinkToDistrictModuleDescriptor` 与 `TLinkToDistrictModule`（`re_rtti.txt:8576-8577`）——描述符 → 运行期模块类这一对。`world.ndfbin` 还注册了 `LinkToDistrictController` 的世界控制器（见 §4.3）。
- **扫描点**：`RelativeScanningPosition=(0,0,520)` 与 `TPositionModuleDescriptor.RelativeScanningPosition` 同名、同值；`TPositionModuleDescriptor` 深档 §6.2 的结论是“扫描点，不是高度”，40/61 个 Position 有值，38 个是 `(0,0,520)`。在本类里没有任何半径/朝向/距离字段，因此它**最可能**是 `TLinkToDistrictModule` 做 district 空间查询时的采样点（世界坐标 = 公司/实体位置 + 该偏移；约在原点上方 7 m）。是 raycast、球形还是多边形命中，未验证。
- **RTTI 消息链**（同段 `re_rtti.txt:8578-8599`）：`TIAAsynchronousMessageHelperForDebug<TIADistrictEnteredMessage>`、`<TIAPrepareToLeaveDistrictMessage>`、`<TIADistrictLeaveMessage>`；`TMethodCallbackHolder<TLinkToDistrictModule>`；`TTaskIADeterministeCallbackItem<TLinkToDistrictModule, &OnTimeBeforeLeaveOver>`。这些名字把本模块与“进入街区 / 准备离开街区 / 离开街区”的 IA 异步消息，以及“离开前时间到”的确定性回调直接连起来。**没有指令级证据说明这些消息由谁发、回调做什么**，但三者同时出现在本类紧邻的 RTTI 区段，语义指向非常强。
- **district 是啥**：战术地图上的**城镇驻军区（urban sector）**，不是 Army General 的战略省/战区。社区攻略写得直接（俄文《Большой гайд по Wargame: Red Dragon》，Steam id 589975255）：
  > «Что такое квартал?» — «Это сектор… Пехота занимает весь сектор, а не какое-то одно здание. Сектором может быть одно большое здание, сторона дороги, или весь квартал. Одна группа пехоты (вплоть до 4 отрядов) может одновременно занимать лишь один сектор.»
  >
  > 另一语言版补充：«Для занятия сектора, нужно всего лишь переместить группу куда-нибудь рядом, она "впрыгнет" автоматически.»（把步兵组搬到附近，它会自动“跳进”该区。）
  >
  > 英文《200-Page Guide to Wargame: Red Dragon》(id 247884292)：*“one infantry group can fit in an urban sector at a time”*；游戏特性转载（Slickdeals）：*“When you send an infantry squad into a district, squad members automatically deploy to all buildings in the area in order to cover the maximum area while being sheltered.”*
- **数据侧三件套**：
  - 单位侧 `GroupeCombat`：372 个单位（`TGroupeCombatModuleDescriptor` 深档；步兵班）；
  - 公司侧 `LinkToDistrict`：372 家（本类；直接挂 `#59208`）；
  - 公司侧 `ModernWarfareOrderable.CanEnterDistrict`：372 家 True（`TModernWarfareOrderableModuleDescriptor` 深档 §4）。

  三组集合**逐项相等**，且都等于 `UnitMovingType=1` 的全部 372 个单位。这是“进城镇街区”能力包，不是巧合；但“谁是因、谁是果”静态数据不能证明（§8、§10）。

### 1.3 为什么说不是 Army General 的战略“区域”

- `District` 的大小写事件名、`CanEnterDistrict` 订单、`ColorDistrictHighlight`/`ColorDistrictAssault`、`MinimumStayInDistrict`、社区“区可以是一栋楼/路一侧/整个街区”“自动跳进去”“一个步兵组最多占一个区”的描述，都是**战斗层城镇驻军区**。
- 数据里 271 张地图有 `scenario/*/mapia.ndfbin` 的 `TWorldDistrictModernWarfare`，271 个地图目录有 `districtzone/leveldesign.kdt`（183 非空）——district 的几何/世界层属于每张战术地图；而 Army General 的省/战区在 `campdyn_*` 的 `ndfscriptingforalternative1.ndfbin` 里，另一套（`TStrategicMapInitialisationParameters` 等，见 `docs/SCRIPTING.md`）。
- 本类 372 家全是步兵公司（Factory 6:294 / 10:55 / 3:23；`UnitMovingType=1`），不是 934 个 Army General 预置战斗群；别把两者混为一谈。

### 1.4 它不是什么

- 不是单位 `TUniteAuSolDescriptor.Modules` 的槽（在 **公司** `TUniteDescriptor` 对象上；`TUniteDescriptor` 文档里的“LinkToDistrict 372”指的就是这些公司）。
- 不是 `TModuleSelector`：372/372 直挂（无 `Default` / `Selection` / filter）。不要给它包一层 selector。
- 不是指向 district 对象的 `ObjectReference`：本类 0 出边、无 id 字段。
- 不是碰撞/弹道/视野/飞行高度：本类无 Effect/Damage/Radius；`RelativeScanningPosition` 只是扫描点。
- 不是 E-001 的 `TransTableReference`/IMPR import 字段：`ControllerName` 是 **TableString 字符串下标**（19824），不是 `TRAN[19824]`。

## 2. 逐字段：含义、典型值、改法

### 2.1 `ControllerName`（prop 1103；TableString）

| 项 | 内容 |
|---|---|
| 原值 | 字符串表下标 **19824** → `LinkToDistrictController`（该串在 everything 中只被本属性使用 1 次） |
| 作用 | 描述符的控制器分派名；运行期对应 `TLinkToDistrictModule`。`world.ndfbin` 的 `TControllerNamesManager #0.LinkToDistrictControllerName` 与 `TModuleNamesManager #2.LinkToDistrictModuleName` 绑定 `LinkToDistrictController` / 槽名 `LinkToDistrict`；`TGameWorldDescriptor #3.Controllers[41]` → 世界控制器描述符 **#45** `{Name='LinkToDistrictController', NeedIndexedModules=True, NeedUnitIds=True}`。 |
| 典型 | 唯一值，没有第二种；不是可调参数。 |
| 改法 | **不要改**。要复制功能就 clone `#59208` 并原样保留本串。不要写 world registry 的属性名 `LinkToDistrictControllerName`，也不要写槽键 `LinkToDistrict`。改错无原版样本，预期不实例化/错派发（LTD-T4）。 |

### 2.2 `RelativeScanningPosition`（prop 1104；Vector，3×float32）

| 项 | 内容 |
|---|---|
| 原值 | **`(0.0, 0.0, 520.0)`**，全库唯一取值（1/1） |
| 作用（推断） | 相对实体原点的**扫描点**。结合同名字段在 `TPositionModuleDescriptor`（38/40 用 `(0,0,520)`，2 艘舰船用 `(0,0,1560)`）的分布，以及本类的 district 语义，最合理读法是：运行期在“实体原点 + 该向量”附近查城镇街区，判断/附着公司所在区。具体是 raycast / 球形 / 多边形命中未知。 |
| 数值换算 | 520/7 ≈ 74.29 raw/m；故 520 ≈ 7 m（z 高）。此换算来自 `TPositionModuleDescriptor` 深档 + rd_mod FPV 工具（`80×520/7` 实测约 80 m AGL）。本类没有实测过；x/y 同单位，x=74 ≈ 1 m。 |
| 典型 | 仅 `(0.0, 0.0, 520.0)`；全部 372 家步兵公司共用同一个值。 |
| 改法 | clone `#59208` → 只改克隆的 Vector → 把目标公司 `Modules['LinkToDistrict']` 的 ObjectReference 指到克隆。可试：`(0,0,0)`（去掉高度）、`(0,0,1560)`（≈21 m）、`(74,0,520)`（水平偏 ~1 m）。若改后“靠近城镇自动进入/占位”没有变化，字段可能在该逻辑中未被读（LTD-T1）。不要把它当命中点/飞行高度。 |

需要另配的字段不在本类：`GroupeCombat` 在单位；`CanEnterDistrict` 在公司 `ModernWarfareOrderable`；district 的几何/颜色在别的文件（§4.3）。

## 3. 唯一实例与全库分布

### 3.1 实例 #59208 原始 X 光

```text
TLinkToDistrictModuleDescriptor #59208  (2 properties set, top=False)
    ControllerName               TableString  "LinkToDistrictController"   (字符串 19824)
    RelativeScanningPosition     Vector       (0.0, 0.0, 520.0)
```

- class_idx **184**；`top=False`（不是 TOPO 根；属于公司 Modules 的引用图）。一切类计数 = 1。
- 没有 `_ShortDatabaseName`、`ClassNameForDebug`、`DescriptorId`。不能根据短名搜它；只能按 `#59208` / 类查找。
- `schema_reference.json`：objects=1，两个 prop 均 used=1/total=1/fill=1.0，`unknown_tokens=[]`；`class_schema_all.json` objects=1 / property_count=2；`docs/UNIT_SCHEMA.md:541`：1 实例 / 2 属性。
- **全 VFS 扫描**：12,093 个 ndfbin 中只有 `pc/ndf/patchable/gfx/everything.ndfbin` 有本类（1 对象）。scenario / ui / gameplay 等其它文件无本类实例，没有第二份 clone。
- 全 VFS 类名带 `district` 的只有本类与 `TWorldDistrictModernWarfare`（271 个，全在 scenario mapia.ndfbin）。属性名带 district 的列在 §4.3。

### 3.2 372 条入边的结构

逐对象递归扫描 126,019 个对象的全部属性（含 List / Map / MapList）：

| 方向 | 结果 |
|---|---|
| 出边 | **0**（无 ObjectReference） |
| 入边 | **372**，owner 全是 `TUniteDescriptor`（不是 `TUniteAuSolDescriptor`） |
| 入边路径 | 372/372 = `Modules[3]{"LinkToDistrict"}`；直挂 |
| `TModuleSelector.Default` | 0 |
| `TModuleSelectorFilter.Descriptor` | 0 |
| 其它类 / UI / 战略层 | 0 |

372 家公司的 `Modules` 都是同一条 9 槽模式：

```text
[0] UnitListCompany   [1] Label   [2] TargetManager   [3] LinkToDistrict
[4] StateEngine   [5] ModernWarfareOrderable   [6] GroupableUnit
[7] IAStratModule   [8] Selection
```

> ⚠️ 不要写死 index 3：这是这 372 家（以及 2,227 家公司中的部分）恰好一致的顺序；含 `TransporterCompany` 的公司槽序会移动（TCompanyUnitModuleDescriptor 深档 §5.2）。按 key `LinkToDistrict` 查。

### 3.3 372 家是谁：步兵团（全部）

| 分类 | 数量 / 细节 |
|---|---:|
| 公司对象 | 372 个 `TUniteDescriptor`，`ClassNameForDebug='Company_*'`，id **47431–55055**；全部恰 5 字段：DescriptorId, Modules, _ShortDatabaseName, ClassNameForDebug, UnitMovingType |
| 对应单位 | 372 个 `TUniteAuSolDescriptor`，id **18648–20211**；每个公司经 `TCompanyUnitModuleDescriptor.CompanyDescriptor` 1:1 指到 |
| 与全集相等 | = 全部 `UnitMovingType=1` 单位（372）= 有 `GroupeCombat` 的单位（372）= 公司 Orderable `CanEnterDistrict=True`（372） |
| 指挥 vs 普通 | 23 家指挥步兵（25 个模块，含 `CommandManager`，Factory=3）；349 家其它（24 个模块；Factory 6: 294、10: 55） |
| 国家（23） | URSS 25、ITA 23、SA 22、US 20、FR 18、UK 18、TCH 17、POL 17、RDA 17、FIN 16、CAN 15、ISR 15、YUG 15、CHI 15、RFA 14、NOR 14、NK 14、ROK 14、ANZ 13、DAN 13、HOL 13、SWE 12、JAP 12 |
| 年代 | ProductionYear 1962–1995（360 家有值；12 家缺）；CoutEtoile 277 家有值（1:187、2:62、3:21、4:7；95 家缺） |
| Category / MovingType | Category 全 3；UnitMovingType 全 1 |

**链路**（注意 `CompanyUnit` 槽指向的不是公司：是 selector → TCompanyUnitModuleDescriptor → CompanyDescriptor → 公司）：

```text
Unit_2eme_REP_FAMAS #18649 (TUniteAuSolDescriptor)
 └─ Modules['CompanyUnit'] → TModuleSelector (ControllerName='CompanyUnitController')
      └─ Default → TCompanyUnitModuleDescriptor
            └─ CompanyDescriptor → Company_2eme_REP_FAMAS #47441 (TUniteDescriptor 公司)  ★ 持有者
                  └─ Modules[3]{'LinkToDistrict'} → TLinkToDistrictModuleDescriptor #59208
                        ├─ ControllerName = 'LinkToDistrictController'
                        └─ RelativeScanningPosition = (0,0,520)
```

## 4. 引用关系

### 4.1 入边（372）与全集核对

- **372 条入边**全部来自 `TUniteDescriptor` 公司对象，全部为 `Modules[3]{"LinkToDistrict"}` 直接指向 `#59208`。
- 没有 selector 默认/覆盖、没有单位直接引用、没有 UI/战略层引用；递归全属性（126,019 对象）只得到这 372 条。
- 372 家公司在 `everything.ndfbin` 的 2,227 家公司中只有这些有本槽；其余（如 T-34 公司 #53657）没有。
- 用公司反查单位、并做集合比对：372 家 ↔ 372 个单位 ↔ 372 个 `GroupeCombat` ↔ 372 个 `CanEnterDistrict=True`，四者集合完全相等（不是同数偶合）。
- 23 家指挥步兵（`CommandManager`、Factory=3）也在这 372 内；`CommandManager` 与 `LinkToDistrict` 相互独立，不是同一功能。

### 4.2 出边（0）

`ControllerName`（TableString）与 `RelativeScanningPosition`（Vector）都不可能是 ObjectReference。全库递归 = 0 出边。所以 `/unit` 的对象页在这一对象处是叶子；没有可点进去的子模块。编辑时不能“顺藤摸瓜”到 district；反向应从任意步兵公司的 `LinkToDistrict` 进入。

### 4.3 district 的其它半部：不是引用，但必须知道

**gameplay/world.ndfbin**（137 对象，world 系统注册表）：

- `TControllerNamesManager #0`：`LinkToDistrictControllerName = 'LinkToDistrictController'`
- `TModuleNamesManager #2`：`LinkToDistrictModuleName = 'LinkToDistrict'`
- `TGameWorldDescriptor #3.Controllers[41]` → `TEugGameModuleInstanceWorldControllerDescriptor #45`：`Name='LinkToDistrictController'`, `NeedIndexedModules=True`, `NeedUnitIds=True`

→ 证明 `LinkToDistrictController` 是引擎注册的世界模块控制器；“模块要按单位索引、需要单位 id”与公司层步兵组的运行期需求一致。但这些对象**不引用** `#59208`（跨文件无对象边）。

**gfx/gdconstanteoriginal.ndfbin**：`TModernWarfareTunableConstante #1`（101 字段，top=True）有：

| 常量 | 值 | 备注 |
|---|---|---|
| `ColorDistrictHighlight` | `(125,125,125,255)` | district 高亮色（RGBA）；未实测用途 |
| `ColorDistrictAssault` | `(235,67,205,255)` | district 强攻色；未实测用途 |
| `MinimumStayInDistrict` | `6.0` | 在 district 内最少停留；单位/消费者未知（秒？AI？） |

**ui/components.ndfbin**：`TGfxDescriptorCompanyInfoLabel #2202` 有 `UI3DTransformationInDistrict → #2206 TModernWarfareLabelTransformation`（普通 `UI3DTransformation → #2205`）。→ district 内公司信息标签的三维变换由 UI 单独配置。

**271 张地图（scenario）**：

- 每个 `scenario/*/mapia.ndfbin`（含 `scenarioalternative1`）各有 1 个 `TWorldDistrictModernWarfare`。例 `_2x2_port_wonsan/scenario/mapia.ndfbin #30`：
  `GameDesignDatabase→#4`、`AreaManagerProxy=TRAN "Shader"`、`WorldFloor=TRAN "$"`、`GameDesignPointSubType=1`、`DefaultEffect → TAreaEffect #31 { MeshMaterial = TRAN[22] "DistrictZoneManagerProxy" }`。
- `data/reports/vfs_index.json`：271 条 `map/scenario/*/districtzone/leveldesign.kdt`（**183 个非空、88 个 0 字节**）。district 的几何应在这些 level-design 文件中（未解析）。
- 这些属于各 scenario 文件自己的对象空间/TRAN 表，**不是** everything 的对象，也不引用 `#59208`。

**其它同名面**（全 VFS 类/属性名扫描）：

- 类名仅 `TLinkToDistrictModuleDescriptor` + `TWorldDistrictModernWarfare`。
- 属性名：`TControllerNamesManager.LinkToDistrictControllerName`、`TModuleNamesManager.LinkToDistrictModuleName`、`TBaseUniteConstantes.GfxPorteur_DistrictPointDeTir`、`TModernWarfareOrderableModuleDescriptor.CanEnterDistrict`、`TModernWarfareTunableConstante.ColorDistrictHighlight/ColorDistrictAssault/MinimumStayInDistrict`、`TGfxDescriptorCompanyInfoLabel.UI3DTransformationInDistrict`。
- 其中 `GfxPorteur_DistrictPointDeTir`（`#18547 GfxPorteurDistrictPointDeTir`）只是名字里有 District，**与本类无引用、用途未知**（TPosition 深档把它列为未解）。

### 4.4 全 VFS 扫描

| 扫描项 | 结果 |
|---|---|
| ndfbin 文件 | 12,093（`core.game_data.GameData` 读全 VFS） |
| 含 `TLinkToDistrictModuleDescriptor` 的文件 | **1**（`pc/ndf/patchable/gfx/everything.ndfbin`）；**1 对象** |
| 含 `TWorldDistrictModernWarfare` 的文件 | 271 个 scenario `mapia.ndfbin`，各 1 个（271 对象） |
| 类名含 `district` 的类 | 仅以上两类 |
| districtzone KDT | 271 个（183 非空） |

## 5. 典型样本

### 样本 A：唯一实例 #59208

```text
TLinkToDistrictModuleDescriptor #59208  (top=False; 2 fields, 1/1 filled)
  ControllerName            = "LinkToDistrictController"   (TableString idx 19824)
  RelativeScanningPosition  = (0.0, 0.0, 520.0)            (Vector)
```

### 样本 B：非指挥步兵（推荐新档的默认 donor）

```text
Unit_2eme_REP_FAMAS #18649  (TUniteAuSolDescriptor; Factory=10 侦察步兵; 24 模块; MotherCountry='FR')
  Modules['CompanyUnit'] → TModuleSelector
     └─ Default → TCompanyUnitModuleDescriptor.CompanyDescriptor → Company_2eme_REP_FAMAS #47441
          UnitMovingType=1
          Modules[3] {"LinkToDistrict"} → #59208
  Modules['GroupeCombat'] → selector → TGroupeCombatModuleDescriptor
  ModernWarfareOrderable (公司侧) → … .CanEnterDistrict = True
```

- 公司 5 字段；`Modules` 9 槽（§3.2 模式）；`ClassNameForDebug='Company_2eme_REP_FAMAS'`；`_ShortDatabaseName`；DescriptorId 第 3 个 u32=3。无 `ProductionYear`。
- 这不是“T-34 那个公司”：T-34 公司有 8 槽无 `LinkToDistrict`（§5 样本 D）。

### 样本 C：指挥步兵（25 槽）

```text
Unit_2eme_REP #18648 (TUniteAuSolDescriptor; 25 模块; Factory=3; 有 CommandManager)
  Modules['CompanyUnit'] → selector → TCompanyUnitModuleDescriptor → CompanyDescriptor → Company_2eme_REP #47431
      公司 Modules[3]{"LinkToDistrict"} → #59208；UnitMovingType=1
```

与前者的差：多 `CommandManager`（仅 23 家指挥步兵有）。 `LinkToDistrict` 槽同样是 `#59208`，没有专用变体；349+23=372 家共享同一对象。

### 样本 D（负样本）：T-34-85M

```text
Unit_T34_85M #19914 没有 GroupeCombat（25 个模块里无此项）
  Modules['CompanyUnit'] → selector #28610 → TCompanyUnitModuleDescriptor #41577
      └─ CompanyDescriptor → Company_T34_85M #53657（8 槽：UnitListCompany, Label, TargetManager,
            StateEngine, ModernWarfareOrderable, GroupableUnit, IAStratModule, Selection）
      没有 LinkToDistrict → #59208 不可达
```

→ 在 `/unit` 里从 T-34 往下点**永远看不到本模块**；要看本模块，打开任一有 `GroupeCombat` 的步兵单位，沿 `CompanyUnit` 链进入公司后看 `LinkToDistrict` 槽。

## 6. 运行期语义（推断，未实测）

### 6.1 最合理的剧情

1. 公司（步兵组，最多 4 个班）被玩家/ AI 移动；`TLinkToDistrictModule` 以 `(公司位置 + RelativeScanningPosition)` 做空间查询，找到或判断所在的城镇街区（district）。
2. 进入时发/收 `TIADistrictEnteredMessage`；班组被分配到街区内的驻军位置/建筑（与社区“自动进入、自动分散到建筑”相符）。
3. 准备离开时 `TIAPrepareToLeaveDistrictMessage`；有 `OnTimeBeforeLeaveOver` 的 `TTaskIADeterministeCallbackItem`，说明离开前有计时/延迟判定；离开时 `TIADistrictLeaveMessage`。
4. `world.ndfbin` 注册 `LinkToDistrictController`（NeedIndexedModules + NeedUnitIds），与公司/单位的 indexed modules、unit id 对应。

### 6.2 证据等级

- **确定**：1 实例、2 字段、372 条入边、0 出边、公司 owner、集合相等、全 VFS 单实例、字符串/类型、world 注册表/常量/UI/地图对象存在。
- **强推断**：district = 城镇驻军区；`RelativeScanningPosition` 是扫描/判定点；消息链是进入/离开街区；`OnTimeBeforeLeaveOver` 是延时离开。
- **未知**：具体消费路径、查询算法/半径、谁能触发消息、删/加后的效果、`MinimumStayInDistrict` 单位与消费者；均未实测。

### 6.3 RTTI 线索（仅名字，不是引用）

`re_rtti.txt:8576-8599`（紧邻本类）：

- `TLinkToDistrictModuleDescriptor` / `TLinkToDistrictModule`
- `TIAAsynchronousMessageHelperForDebug<TIADistrictEnteredMessage>`
- `TIAAsynchronousMessageHelperForDebug<TIAPrepareToLeaveDistrictMessage>`
- `TIAAsynchronousMessageHelperForDebug<TIADistrictLeaveMessage>`
- `TMethodCallbackHolder<TLinkToDistrictModule>`
- `TTaskIADeterministeCallbackItem<TLinkToDistrictModule, &OnTimeBeforeLeaveOver>`
- 同文件其它 district 名字（非本类的直接消费者）：`TWorldDistrictModernWarfare` / `TSelectionnableObjectProxyDistrictUnits`（9181-9183）、`TGameDesignAddOn_District`（10098）、`TActionIA_EnterIntoDistrict@IAStrat`（11732）、`TCondition_DistrictChoosen@IAStrat`（11792）、`TDistrictAssigner@IAStrat`（11955）、`TEnterDistrictCustomData` / `TEnterDistrictPointerCustomData` / `TLeaveDistrictCustomData`（8943-8948 一带）。

> 不要把这些 RTTI 名当作“NDF 对象引用”；它们只说明引擎中有这些类/消息/回调名字。

## 7. 共享、克隆、改法

### 7.1 共享范围

`#59208` 是**唯一共享对象**，被 372 家公司直接引用。它没有 `DescriptorId`、没有 `_ShortDatabaseName`，克隆只涉及新对象 id。**原地改 `RelativeScanningPosition` 或 `ControllerName` = 同时改 372 家全部步兵（23 国、349 普通 + 23 指挥）**。

`core/deep_clone.py` 的 `CLONE_CLASSES` **不含** `TLinkToDistrictModuleDescriptor`（也不含许多其它描述符），所以“deep clone 整单位”不会自动把它克隆出来——测试要独立值时必须显式克隆。

### 7.2 只改一家公司扫描点的最短链

1. 备份 `everything.ndfbin`；建议在副本上做。
2. 克隆 `#59208` → `#59208c`（2 个标量，很小）。
3. 改 `#59208c.RelativeScanningPosition`（只改 Vector 的 x/y/z）。
4. 找目标步兵公司（如 `#47441`）→ `Modules` 里 key `LinkToDistrict` 的那一条 → 把 ObjectReference 从 `#59208` 指到 `#59208c`。
5. 不进游戏无法知道结果；测试见 §10 的 LTD-T1。

### 7.3 添加/删除槽

- **删**：只删除目标公司 `Modules` 的 `'LinkToDistrict'` 这一条（公司 1:1 私有，只影响这一家），保留单位 `GroupeCombat` 与公司 `CanEnterDistrict=True`。未验证是否会禁用 EnterDistrict 命令/自动进入（LTD-T3）。
- **加给非步兵**（如 T-34 公司 `#53657`）：需 clone `#59208` + 在 `Modules` 追加 `'LinkToDistrict' → clone`。但 T-34 没有 `GroupeCombat`、没有 `CanEnterDistrict`——可能无效果；再克隆其 `ModernWarfareOrderable` 的 selector/Default 开 `CanEnterDistrict=True` 也不保证能进（LTD-T3）。
- **加给另一家步兵**：没有缺 `LinkToDistrict` 的步兵（372/372 都有），所以没有“原版缺口”可照抄。只能从已有步兵公司模板复制。
- **不要**给本类包 `TModuleSelector`（0 个原版样本）；**不要**在 `Modules` 里把单键 T_MAP 写成整张 T_MAP（`Modules` 是 List of maps；原结构约束见 `TCompanyUnitModuleDescriptor` 深档 §5.1，rd_mod fpv.md）。

### 7.4 常用操作对照

| 想做的事 | 改哪里 | 注意事项 / 证据 |
|---|---|---|
| 调整某步兵的 district 扫描高度/偏移 | clone `#59208`，改 `RelativeScanningPosition`，重指公司 `Modules['LinkToDistrict']` | 先备份；共享单例；未实测（LTD-T1） |
| 让所有步兵变扫描点 | 原地改 `#59208.RelativeScanningPosition` | = 372 家同时变；需确认这是目的 |
| 加/关“进入街区”命令入口 | 公司 `ModernWarfareOrderable` 的 `CanEnterDistrict`（clone selector→Default） | 命令许可≠实际能力；Toggle 可能不够（TModernWarfareOrderable 深档） |
| 把步兵改成能进街区 | 先确认 `GroupeCombat` + 公司 `LinkToDistrict` + `CanEnterDistrict` 三件套 | 只加槽的因果未测（LTD-T3） |
| 改 district 的几何/位置 | 对应地图 `districtzone/leveldesign.kdt`（未解析）或 `scenario/.../mapia.ndfbin` 的 `TWorldDistrictModernWarfare` | 不在 everything；与 #59208 无 OREF |
| 改 district 高亮/强攻颜色/停留 | `gfx/gdconstanteoriginal.ndfbin` 的 `TModernWarfareTunableConstante #1` | 全游戏常量；不是本类字段（LTD-T6） |
| 换控制器/引擎绑定 | 不改本对象；`world.ndfbin` 已注册 | 改 `ControllerName` 未测且可能崩（LTD-T4） |

## 8. 坑

1. **共享单例**：唯一 `#59208` 被 372 家引用；原地改一个字段 = 改所有步兵。先 clone 再改。
2. **持有者是公司**：`Company_*`（`TUniteDescriptor`，DescriptorId kind=3）上的 `Modules['LinkToDistrict']`；不是 `TUniteAuSolDescriptor`，也不是 `TCompanyUnitModuleDescriptor`（后者只是一个有 `ControllerName` + `CompanyDescriptor` 的模块）。查阅时别找错对象。
3. **schema 没有 district id**：本类只有两个标量、0 出边。“链接到区域”是运行期链接，不是 OREF；不要往本类加 `DistrictId`/`ObjectReference`。
4. **district 不是 Army General 的省/战区**：是战术地图 urban sector；社区/地图数据/常量都指这个。别去 `ndfscriptingforalternative1.ndfbin` 的战略省表里找它。
5. **不要包 selector**：372/372 直挂；本类没有 `Default`/`Selection`。selector 包装无原版样本。
6. **没有隐藏名/ID**：无 `_ShortDatabaseName`、`ClassNameForDebug`、`DescriptorId`，`top=False`；不能按其名搜、不能 `DescriptorId` 对照。
7. **三个名字别写混**：槽键 `LinkToDistrict` / 控制器 `LinkToDistrictController` / world 注册表属性 `LinkToDistrictControllerName`、`LinkToDistrictModuleName`；`ControllerName` 里只能填中间那个。
8. **`RelativeScanningPosition` 不是高度**：同名字段在 `TPositionModuleDescriptor` 是扫描点；520≈7 m 的读法来自长度换算，不是“飞行高度”。本类无 Radius/Effect/Damage。
9. **E-001**：本类没有 `0x09+0xAAAAAAAA` 的 TransTableReference；`ControllerName` 是 TableString（字符串 19824），不是 TRAN。`n.trans[19824]` 是错的。
10. **真正生效的配套在别的文件**：world.ndfbin 的注册、gdconstanteoriginal 的常量、components 的 UI 变换、scenario mapia 的 TWorldDistrictModernWarfare、districtzone KDT。只改 `#59208` 不会改地图几何；改地图也不会改这个共享描述符。
11. **deep_clone 盲区**：`CLONE_CLASSES` 不含本类；deep clone 后仍指向 `#59208`。不要误以为已独立。
12. **相等≠因果**：GroupeCombat / LinkToDistrict / CanEnterDistrict 三个集合完全相等；只加一个槽不保证有功能（LTD-T3）。
13. **index 3 是巧合的整齐**：本批 372 家都相同，但其它公司槽序会变；按 key 找。`Modules` 是 List of single-key maps，不是整张 map。

## 9. 查询/复现

```powershell
$py = "C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
& $py core\ndf_explore.py object 59208 --depth 1
& $py core\ndf_explore.py class-objs TLinkToDistrictModuleDescriptor
& $py core\ndf_explore.py props TLinkToDistrictModuleDescriptor
```

输出（`object 59208`）：

```text
TLinkToDistrictModuleDescriptor #59208  (2 properties set)
    ControllerName                             TableString    "LinkToDistrictController"
    RelativeScanningPosition                   Vector         (0.0, 0.0, 520.0)
```

关键重算数字（本次脚本结果，只读）：
- 372 个 owner 的 class 分布：`Counter({'TUniteDescriptor': 372})`；路径 `Counter({'Modules[3]{"LinkToDistrict"}': 372})`。
- 372 家公司 → 372 个父单位（`TUniteAuSolDescriptor`）；`UnitMovingType=1` 全集 372，集合相等；`GroupeCombat` 372；`CanEnterDistrict` 372。
- 349 家 24 模块 / 23 家 25 模块（有 `CommandManager`）；Factory 6:294 / 10:55 / 3:23。
- 全 VFS 12,093 个 ndfbin → 1 个 everything 对象；TWorldDistrictModernWarfare → 271 个 scenario mapia 对象；`districtzone/leveldesign.kdt` → 271（183 非空）。
- `world.ndfbin`：`TControllerNamesManager #0.LinkToDistrictControllerName='LinkToDistrictController'`；`TModuleNamesManager #2.LinkToDistrictModuleName='LinkToDistrict'`；`TGameWorldDescriptor #3.Controllers[41]→#45`（Name=LinkToDistrictController）。
- `gdconstanteoriginal.ndfbin #1`：`ColorDistrictHighlight=(125,125,125,255)`、`ColorDistrictAssault=(235,67,205,255)`、`MinimumStayInDistrict=6.0`。

方法：`core/ndf.py` + `core/ndf_explore.py` 读 `data/ndf/everything.ndfbin`；对 126,019 个对象所有属性递归（List / Map / MapList）做入边/出边；逐条反查 `TCompanyUnitModuleDescriptor.CompanyDescriptor` / `TModuleSelector.Default` / 单位 `Modules['CompanyUnit']`；与 `schema_reference.json`、`class_schema_all.json`、`UNIT_SCHEMA.md` 对账；`core/game_data.GameData` + `ndf.Ndf` 全 VFS 扫 12,093 ndfbin；没有改数据、没有启动游戏。

## 10. 实验规格（全部 not_run，待 lead 统一测试通道）

| ID | 状态 | 做法 | 判读 |
|---|---|---|---|
| **LTD-T1-scan-offset** | not_run | 克隆 `#59208`→ `#59208s`，`RelativeScanningPosition` 改 `(0,0,0)`；把 `Company_2eme_REP_FAMAS #47441` 的 `Modules['LinkToDistrict']` 指到 `#59208s`。进带城镇街区的遭遇战（`_2x2_port_wonsan`），对比未改副本：公司移到街区附近/边界，记录自动进入/占位/离开。再做 `z=1560`、`x=+74`（≈1 m）变体。 | 若 `(0,0,0)` 让该班不再自动进街区、触发距离/占位变化 → 向量是 district 扫描点且 z 参与；三组无差别 → 字段在该逻辑可能未读或另作别用；加载报错 → 字段受校验。 |
| **LTD-T2-shared-inplace** | not_run | 副本原地把 `#59208.RelativeScanningPosition` 改 `(0,0,0)`，不动引用。用两家不同国家/工厂的普通步兵公司（`#47441`、`#47448`）进带城镇图，看是否同时受影响；看 23 家指挥步兵之一 `#18648`。 | 所有 372 家都变 → 验证共享范围；只部分变 → 与“仅 1 实例”矛盾，需重查。 |
| **LTD-T3-remove-and-add-slot** | not_run | A：只对 `Company_2eme_REP_FAMAS #47441` 删除 `'LinkToDistrict'` 槽（保留 GroupeCombat、CanEnterDistrict=True），看 EnterDistrict 命令/自动进入/占位是否失效/报错/崩溃。B：给 T-34 公司 `#53657` 加克隆的 `'LinkToDistrict'` 槽（它无 GroupeCombat、无 CanEnterDistrict）；C：再克隆其 Orderable 的 selector→Default 开 `CanEnterDistrict=True`。 | A 失效 → 模块是 district 行为必需件；A 无变化 → 其它等价路径或遗留。B 无变化 → 需 GroupeCombat/CanEnterDistrict 配合；B/C 出现命令/异常 → 模块单独能触发更多，或证明 CanEnterDistrict 只是命令门。 |
| **LTD-T4-controller-name** | not_run | 克隆 `#59208`：A `ControllerName='LinkToDistrictControllerX'`（不存在）；B `'LinkTeamController'`（别族已注册）；只把 `#47441` 的槽指到克隆。启动遭遇战，记录加载日志、模块是否工作/崩溃/仍可选区。 | A 预期不实例化/报错/功能缺失；B 预期类型错配/错误绑定（可能崩溃）；若全无影响 → ControllerName 不是直接分派键，需复测。 |
| **LTD-T5-runtime-message-probe** | not_run | 不改数据，调试器在 `TLinkToDistrictModule` 构造/析构/回调下断点（RTTI `.?AVTLinkToDistrictModule@IA@Eugen@@`）；使步兵公司进入、停留、离开城镇街区，观察是否触发 `TIADistrictEnteredMessage` / `TIAPrepareToLeaveDistrictMessage` / `TIADistrictLeaveMessage` 与 `OnTimeBeforeLeaveOver` 回调项；确认 `LinkToDistrictController` 被注册表消费。 | 命中 → 直接证明运行期消费者与三阶段消息/延时回调；不命中 → 模块可能未实例化、类名仅调试符号，或该模式不走此路径。 |
| **LTD-T6-district-constants-context** | not_run | 只改 `gfx/gdconstanteoriginal.ndfbin` 的 `TModernWarfareTunableConstante #1`：`MinimumStayInDistrict` 6.0→30.0（另组 1.0），观察进/离街区、滞留、AI 离开是否变化；另改 `ColorDistrictHighlight`、`ColorDistrictAssault` 看选中/强攻时 district 叠层颜色。 | 这些是同一 district 系统的其它常量，改它们不改 `#59208`。MinimumStay 改变停留/离开 → 可量出 6.0 单位并助解释 `OnTimeBeforeLeaveOver`；颜色变 → 证实色常量用途。无变化 → 常量只在特定 AI/渲染路径。 |

> 实验全部未执行（子 Agent 不启动游戏）；JSON 中保留完整的 `what`/`result` 文本。判读是预期不是结果。

## 11. 未解 / 待测（open questions）

1. **`RelativeScanningPosition` 的准确算法**：raycast、球形还是点在多边形？半径/高度从哪来？为什么取 `(0,0,520)`（≈7 m）而不是原点？和 `TPosition` 的同名字段是否共用一个扫描器？无指令级证据、未实测（LTD-T1）。
2. **TLinkToDistrictModule 的完整行为**：RTTI 只给类名与消息/回调名。何时发 `DistrictEntered` / `PrepareToLeaveDistrict` / `DistrictLeave`？`OnTimeBeforeLeaveOver` 延迟多少？`TIAAsynchronousMessageHelperForDebug` 只是 debug 辅助还是实际通路？需要运行期断点（LTD-T5）。
3. **模块对步兵是否必需**：删掉一家公司的 `LinkToDistrict` 槽后，EnterDistrict 命令/自动进入/占位是否失效？只给非步兵加槽是否危险/无效（LTD-T3）。
4. **三件套的因果**：`GroupeCombat`（单位）/ `LinkToDistrict`（公司）/ `CanEnterDistrict`（公司 Orderable）集合完全相等，但开/关任意一个对其它行为影响未知。`CanEnterDistrict` 是否只是命令按钮许可？`GroupeCombat` 是否只给班模型/武器？`LinkToDistrict` 是否提供实际区域绑定？
5. **为什么在公司层**：Wargame 步兵“公司”是一组（最多 4 个班）；一组只占一个 district，是否这就是模块放公司层的原因？还是因为公司是玩家选择/命令单元？无直接证据。
6. **district 的 id 与几何从哪来**：`TWorldDistrictModernWarfare` 只有 GameDesignDatabase/AreaManagerProxy/WorldFloor/GameDesignPointSubType/DefaultEffect；区多边形应在 `districtzone/leveldesign.kdt`（未解析）。是空间查询直接找多边形，还是按点找区 id？游戏如何把多班分到区内各建筑位置？
7. **`MinimumStayInDistrict=6.0` 的单位与消费者**（秒？AI 停留？自动离开？）；`ColorDistrictHighlight` (125,125,125,255) 的状态（选中/悬停？）、`ColorDistrictAssault` (235,67,205,255) 是否强攻高亮？与本类运行期联动？
8. **`TBaseUniteConstantes.GfxPorteur_DistrictPointDeTir`（`GfxPorteurDistrictPointDeTir #18547`）** 是否也与 district 有关（另一个 district 射击点？）；本类无引用、未查清。
9. **无 `_ShortDatabaseName`/`DescriptorId`** 的唯一实例为何仍需注册在 `TControllerNamesManager`；其它直挂描述符（如 `TAirplaneModuleDescriptor`）是否也这样？clone 后只换对象 id 是否足够被运行期认出？（无 id/短名，未实测。）
10. **适用范围**：只在有 districtzone 的地图/模式（遭遇战 vs Army General 战术战斗）生效吗？271 张地图有 `TWorldDistrictModernWarfare`，但 88 个 `districtzone/leveldesign.kdt` 为 0 字节；这些地图上步兵进街区能力如何？静态无法回答。
11. **全部 `Modules[3]` 的整齐槽序**：是公司槽生成器固定顺序还是作者按模板复制？引擎按 key 还是 index 找？无测试；本档一律按 key 操作。

## 12. 数据来源与查过什么

**仓库内**

- `data/reports/schema_reference.json` → `TLinkToDistrictModuleDescriptor`（objects=1；ControllerName used 1/1 samples `['19824']`；RelativeScanningPosition used 1/1 samples `['(0.0, 0.0, 520.0)']`）
- `data/schema/unit_schema/class_schema_all.json`（objects=1, property_count=2）；`docs/UNIT_SCHEMA.md:541`
- `data/ndf/everything.ndfbin`（全量重算）；`data/reports/schema_classes.json`（375 类清单）；`data/reports/vfs_index.json`（271 districtzone KDT；31,263 文件）
- `docs/NDF_DATA_GRAMMAR.md:229-248`（`Modules` 是 key→value 的 MapList；selector 与直挂两种形态）
- `docs/UNIT_AUTHORING_GUIDE.md:201-259`（模块槽形态表；`GroupeCombat 372`）
- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_ERRATA.md` E-001
- `docs/modules/deep/TCompanyUnitModuleDescriptor.md:233-260, 297`（LinkToDistrict 372 直挂 `#59208`；= 有 GroupeCombat 的 372 单位）；同 `.json`
- `docs/modules/deep/TGroupeCombatModuleDescriptor.md`（步兵班 372；T-34 无 GroupeCombat）
- `docs/modules/deep/TModernWarfareOrderableModuleDescriptor.md:18,159,199`（`CanEnterDistrict` 集合 = GroupeCombat = LinkToDistrict = 372）
- `docs/modules/deep/TPositionModuleDescriptor.md:198-203, 338`（同名字段语义；520≈7 m；不是高度）
- `docs/modules/deep/TAreaEffect.md:223-249`（271 个 mapia 的 TWorldDistrictModernWarfare/DefaultEffect/DistrictZoneManagerProxy）；同 `.json`
- `docs/modules/05-identity-logic.md:122, 263`（旧浅层：RelativeScanningPosition 泛化直译；CanEnterDistrict 归“进镇”）
- `docs/modules/00-overview.md`（grep：没有 LinkToDistrict/District 专条）

**存档 / 调研笔记**

- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:100`（`LinkToDistrict | TLinkToDistrictModuleDescriptor | 372 | 绑定地形区`）、`:231`（CanEnterDistrict）
- `archive/research/rd_mod-src/development/docs/combat_map_creation.md:28`（WARNO 的驻军多边形 + district tag）
- `archive/shelved/reverse_engineering/re_rtti.txt:8576-8599`（本类与消息/回调），`9181-9183, 10098, 11732, 11792, 11955`（其它 district 类）
- `archive/shelved/bigmek_data/schema/component_audit.json:35336-35387`（count=1, sample_ids [59208], ControllerName=`LinkToDistrictController`）；`archive/shelved/tools_legacy/editor_zh_labels.py:320`（旧中文“区域连接模块”）
- 我做的全 VFS 扫描（12093 ndfbin）与跨文件对象查证：`gameplay/world.ndfbin #0/#2/#3/#45`；`gfx/gdconstanteoriginal.ndfbin #1`；`ui/components.ndfbin #2202/#2206`；`scenario/_2x2_port_wonsan/scenario/mapia.ndfbin #30/#31`

**社区 / 网上**

- [Steam · Большой гайд по Wargame: Red Dragon (id=589975255)](https://steamcommunity.com/sharedfiles/filedetails/?id=589975255) — «Что такое квартал?» 节：district=一个 sector，一栋楼/路一侧/整个街区；步兵占整区；一组只能占一个；“搬到附近自动进入”。（搜索摘要可读；直连 fetch 超时）
- [Steam · 200-Page Guide to Wargame: Red Dragon (id=247884292)](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292) — urban warfare/buildings：one infantry group can fit in an urban sector at a time；urban sector 内多个驻军位置。（搜索摘要；直连 fetch 超时）
- [Slickdeals 转载游戏特性](https://slickdeals.net/e/7891701-in-depth-military-tactical-rts-wargame-red-dragon-9-99-from-39-99-steam-for-2-days-only) — “send an infantry squad into a district → squad members automatically deploy to all buildings in the area…”。（fetch 403，搜索摘要）
- [ResidentMario · Wargame: Red Dragon Internal Mechanics Manual（full fetch）](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex) — 只在 TPositionModuleDescriptor 节列 `RelativeScanningPosition` = Unknown；无 LinkToDistrict 节。
- [Quarter To Three 论坛帖](https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/612) — town “box” 内 infantry positions；urban sector 讨论。（搜索摘要）

**查过但没有字段级资料**：`TLinkToDistrictModuleDescriptor`、`LinkToDistrictController`、`RelativeScanningPosition Wargame`、`LinkToDistrictControllerName`、`TWorldDistrictModernWarfare`、`CanEnterDistrict mod`、`Wargame district data`；`WGRD-Mod-Toolkit-src` 全库 district 0 命中；rd_mod 全库 grep 只有 `DATA_MODEL.md` 一行（无字段说明）。WGRD-Mod-Toolkit docs 没有本类页面。

## 13. 给 `/unit` 对象页的使用提示

- **入店路径**：`Unit_2eme_REP_FAMAS #18649` → `Modules['CompanyUnit']`（selector）→ `TCompanyUnitModuleDescriptor` → `CompanyDescriptor` → `Company_2eme_REP_FAMAS #47441` → `Modules['LinkToDistrict']` → `TLinkToDistrictModuleDescriptor #59208`。
- 该模块页显示：标题 + 类名 + 两个直属属性（`ControllerName` 只读建议；`RelativeScanningPosition` 可改但需先克隆）；子模块 = 空；KB 从本档读取 what/how_to_use/key_fields/pitfalls。
- T-34 页面不会出现本类；这是正确行为，不要为了“让 T-34 有”而硬加（需 LTD-T3 测试）。
- 如果要“改一处只影响一个原型”：clone 按钮的默认行为可能只复制本对象还是仍共享？本仓库 `deep_clone` 不含本类；`/unit` 的 `clone_module` 是否深克隆本类未验证——请在测试前显式克隆 `#59208` 并重指。
