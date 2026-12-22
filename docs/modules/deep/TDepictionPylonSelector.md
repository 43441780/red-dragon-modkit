# TDepictionPylonSelector · 外观挂架选择器

> **深度档案（DEEP_PLAN §2）** · 2026-12-22 · 作者 `deep-pylonselector` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用 / 共享；阈值语义见 §13）
>
> 机器可读版：[TDepictionPylonSelector.json](../../../data/modules/deep/TDepictionPylonSelector.json)
> 数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读全量重算）+ `data/reports/schema_reference.json` + `data/orig/_ndfL_131544.orig`（2,664 个 ndfbin 全包逐层扫描）+ `data/orig/WarGame3.exe.orig` / `re_rtti.txt` 旁证。本轮未启动游戏；10 条实验全部 `not_run`（§12）。
> Timeline：tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375`
> 中文名取自旧标签：`TDepictionPylonSelector` =「外观挂架选择器」（`editor_zh_labels.py` L376 / `zh_labels.json`）。

## 0. 一句话

**`TDepictionPylonSelector` 是 `TDepictionTemplate.Selector` 五类选择器之一，全库仅 1 个对象 `#102871`（top）**：4 个声明字段 = `HighLimit` 20000.0、`HighLimitFar` 60000.0、`Camera` TRAN[3] DefaultWorld、`CameraMoverManagerModernWarfare` TRAN[93] CommonTexture_MotherCountryFlag_RFA；被 8 个 `TDepictionPylonSet` 的全部 **22 个挂架模板**共享。它给这些模板在 `high`（有挂架 mesh）与 `none`（空描述符 #94254）两档之间做选择——按字段名/同族数值推断是**相机距离**选择器。**它不选「哪个挂架组」**：Default / Pod / Bomb 三套挂架集由上游 `TMultiPylonSet` 的三字段决定；它也没有 `PhysicalProperty`、没有 Key。

- **1 个对象，不是 22 个**：`docs/modules/03-visual.md` L100 的 `TDepictionPylonSelector 22` 是 22 条 `TDepictionTemplate.Selector` 引用 / 22 个模板，不是实例数。
- **0 条 ObjectReference 出边**：只有 2×Float32 + 2×TransTableReference；它不指向模板、描述符、mesh、PylonSet。
- **22 条入边全部来自 `TDepictionTemplate.Selector`**：22 个不同模板各 1 次，1/1 被用，无其它类/字段引用。
- **22 个模板 = 8 个 `TDepictionPylonSet.Pylons` 的全部元素**：`[DepictionAlternatives, Selector]` 两属性；alternatives 都是 2 项 `[high, none]`，high → 22 个互异 `TDepictionDescriptor` → 22 个互异 mesh（UsefulnessMask 全 81920），none → 共享 `#94254`，Selector → 全 `#102871`。
- **宿主**：489 个直接装 `TMissileCarriageModuleDescriptor` 的 `TUniteAuSolDescriptor`（= 全库带 MissileCarriage 的 489 单位）；若按全 ObjectReference 反向闭包含 Transportable / UpgradeRequire 链接则为 **550**（旧 bigmek `units_using=550` 正是这个口径）。
- **T-34 无**：`Unit_T34_85M #19914` 没有 MissileCarriage，主模板 #53658 用 `TWreckageAndLodSelector #58999`。

## 1. 在对象图里的位置

```text
TUniteAuSolDescriptor Unit_A10_Thunderbolt_II #20557
  ├ Modules["MissileCarriage"] → TModuleSelector #32307 → TMissileCarriageModuleDescriptor #45204
  │   └ .Connoisseur → TMissileCarriageConnoisseur #56845
  │       └ .PylonSet → TMultiPylonSet #59051
  │             ├ .DefaultPylonSet → TDepictionPylonSet #81223 (Pylone_1..7; IsPod 未写)
  │             ├ .PodPylonSet     → TDepictionPylonSet #81224 (8 个火箭巢/Matra 模板; IsPod=True)
  │             └ .BombPylonSet    → TDepictionPylonSet #81223
  │                   └ .Pylons[i] → TDepictionTemplate #94154…#94168
  │                         ├ DepictionAlternatives[0] → TDepictionDescriptor "high" → MeshDescriptor → Pylone_*.Ase2NdfBin
  │                         ├ DepictionAlternatives[1] → TDepictionDescriptor "none" #94254（RequireOthersSkeleton=True）
  │                         └ .Selector → TDepictionPylonSelector #102871 ★（本类）
  └ Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #32299 → Depiction #45196
      → TDepictionTemplate（主模板）#56838 → SubDepictionGenerators[0] → TMissileCarriageSubDepictionGenerator #77138
          └ .Pylons → TMultiPylonSet #59051   （与 conn.PylonSet 同一对象）
```

- **不是模块**：没有 `ControllerName` / `Default` / `Selection`；不出现于单位 `Modules`，也不是 `TModuleSelector`。唯一入口是 `TDepictionTemplate.Selector`。
- **距单位的跳数**：`unit → MissileCarriage module → conn → PylonSet → multi → set → pylon template → selector`（4–5 跳）；或从主外观模板 `SubDepictionGenerators[0] → generator → Pylons → multi` 走同一条下行链。
- **它不指向下面**：selector 是叶子（2 个 TRAN 之外无出边）；模板 → descriptor → mesh 是兄弟/上游分支，不是本类的字段。

## 2. 声明属性（全部 4 个，1/1 全填）

来源：`data/ndf/everything.ndfbin` PROP 表 class_id=228（PROP id 1394–1397）与 `schema_reference.json` 完全一致（objects=1, props=4, used/total 1/1, fill=1.0）。

| 属性（PROP id） | 类型 | 填充 | 唯一实例值 | 含义 / 改法 |
|---|---|---:|---|---|
| **`HighLimit`** (1394) | `Float32` | 1/1 | 20000.0 | 第一距离上限（直译「高限制」）。与 `TLodSelector.HighMidLimit=20000`、`TWreckageAndLodSelector.HighMidLimit=20000`、54 个 `TDepictionMissileSelector.HighLimit=20000` 同值 → 推断是 high 档的距离阈值。比较对象/单位/边界未实测。**改前 clone #102871**，把目标模板的 `Selector` 指到克隆。 |
| **`HighLimitFar`** (1395) | `Float32` | 1/1 | 60000.0 | 第二距离上限 / 远限（直译「高限制远」）。与 HighLimit 成对，在 TDepictionMissileSelector 54/55 个中也是 20000/60000。可能表示远距隐藏阈值 / 滞回上界 / 远视角阈值；模板只有 high/none、没有 far 档，角色未解。保持 Far>High。 |
| **`Camera`** (1396) | `TransTableReference` | 1/1 | TRAN[3] DefaultWorld | 相机引用（TRAN 表索引，**不是对象 id**）。同族 4 类 selector 与全库 114 个 `Camera` 字段全部同值。照抄，不改；实验先 clone selector。 |
| **`CameraMoverManagerModernWarfare`** (1397) | `TransTableReference` | 1/1 | TRAN[93] CommonTexture_MotherCountryFlag_RFA | 镜头移动管理器引用（TRAN 表索引）。名字像贴图（这是 TRAN 表里该索引的字符串）；同族 4 类 selector 全同值（58 次）。照抄。 |

- 1/1 的属性顺序：`HighLimit:Float32 → HighLimitFar:Float32 → Camera:TransTableReference → CameraMoverManagerModernWarfare:TransTableReference`（唯一实例，属性顺序与类型都相同）。
- **没有** `PhysicalProperty`（TDepictionMissileSelector 有，用来按物理状态开关）；没有 `HighKey/MidKey/LowKey/NoneKey`、`HighMidLimit`、`Choices`、`SelectorId`、`Pylon/Pylons/PylonSet`、`DepictionAlternatives`、`MeshDescriptor`、`ClassNameForDebug`、`DescriptorId`。
- `Camera=TRAN[3] DefaultWorld` 与 `CameraMoverManagerModernWarfare=TRAN[93] CommonTexture_MotherCountryFlag_RFA` 的命名疑点（TRAN 表里是国旗下贴图）是原版全族一致的现象，不是读错；见 `TDepictionMissileSelector.md` 同段。

## 3. 唯一实例 #102871（全包口径）

| 项 | 值 |
|---|---|
| class_id / CLAS 索引 | **228** |
| 实例 / id | **1 个：`#102871`** |
| 属性 | `[HighLimit 20000.0, HighLimitFar 60000.0, Camera TRAN[3] DefaultWorld, CameraMoverManagerModernWarfare TRAN[93] …_RFA]` |
| DebugName / 短名 | 无（无 `ClassNameForDebug`） |
| top 标志 | **True**（全库 TOPO 30,258 项之一） |
| ObjectReference 出边 | 0 |
| 入边 | 22（全来自 `TDepictionTemplate.Selector`） |
| 全包（`_ndfL_131544.orig`，2,664 个 ndfbin） | **只有** `pc\ndf\patchable\gfx\everything.ndfbin` 含本类（1 个 #102871）；无场景层局部副本 |

- 旧 bigmek 的 `class_schema_all.json` 也记 1 object / 4 props；`component_audit.json` 记 `documented_props=0`（当时未做语义文档）。
- `TDepictionPylonSet`（8）、`TMultiPylonSet`（7）也只在 everything.ndfbin 出现；与 `TDebugDepictionSelector` 的 543 层场景副本不同。
- 未扫 `data/orig` 其它 `.orig`（`NDF_Win_*`、`ZZ_1_131544.orig`、`_DataMap` 等）；见 open_questions。

## 4. 引用关系（全库扫描，唯一来源）

### 4.1 谁引用它

对 126,019 个对象的所有字段递归（List / MapList / Map 展开）后，**指向 #102871 的边 22 条**，来源字段只有 `TDepictionTemplate.Selector`，22 个不同模板、各 1 条；1/1 被引用、0 未用。**没有第二个类或字段直接指向它**，也没有别的 selector 对象。

22 个模板正好是 8 个 `TDepictionPylonSet.Pylons` 的全部元素（每个模板入度 1，只来自唯一一个 set）：

- `#81223`：94154–94160（7 个 `Pylone_1..7`），IsPod 未写
- `#81224`：94161–94168（8 个 `Pylone_Roquettes_4/7/14/16/19/20/32` + `Matra_Type_155mm_x18`），IsPod=True
- `#81992`：94840（`Pylone_ATGM`），IsPod=True
- `#89863`：100195（`Pod_Apache`），IsPod=True
- `#89869`：100199、100200（`Tigre_Rocket_Pod_2/1`），IsPod=True
- `#90332`：100377（`Pod_MI8`），IsPod=True
- `#90509`：100451（`Pod_MD_500`），IsPod=True
- `#90749`：100574（`Pod_MI4`），IsPod=True

### 4.2 上游链条（本类之上）

| 层 | 边数 / 对象 |
|---|---|
| `TDepictionTemplate.Selector` → 本类 | 22 条 → 22 模板（全库唯一直接入边） |
| `TDepictionPylonSet.Pylons[i]` → 22 个模板 | 22 条；模板各 1，set 8 个 |
| `TMultiPylonSet.{Default,Pod,Bomb}PylonSet` → 8 个 set | 21 条（3 字段各 7）；7 个 multi 互异 |
| `TMissileCarriageConnoisseur.PylonSet` → 7 个 multi | 489 条 |
| `TMissileCarriageSubDepictionGenerator.Pylons` → 7 个 multi | 382 条 |
| 合计 multi 入边 | **871 = 489 + 382**（与 `TMultiPylonSet` 深档一致） |

7 个 multi 对应 8 个 set：`59051 {D 81223,P 81224,B 81223}`、`60237 {D 81992,P 81223,B 81223}`、`74573 {81223,89863,81223}`、`74587 {81223,89869,81223}`、`75382 {81223,90332,81223}`、`75686 {81223,90509,81223}`、`76124 {81223,90749,81223}`。

### 4.3 同族 5 类 selector（`TDepictionTemplate.Selector` 的全部分布）

| Selector 类 | 对象数（id） | 模板数 | 声明属性 | 阈值 / Key |
|---|---:|---:|---:|---|
| `TDepictionMissileSelector` | 55 | 2,103 | 5 | HighLimit/HighLimitFar + PhysicalProperty + Camera×2；54 个 20000/60000，1 个 1000000/1000001；`tourelle*_missile_*` / `InShowRoom` |
| **`TDepictionPylonSelector`** | **1（#102871）** | **22** | **4** | **HighLimit 20000 / HighLimitFar 60000 / Camera / CMMW；无 Key、无 PhysicalProperty** |
| `TLodSelector` | 1（#94256） | 828 | 9 | HighMidLimit 20000 / MidLowLimit 125000 / LowNoneLimit 250000 + high/mid/low/none |
| `TWreckageAndLodSelector` | 1（#58999） | 1,832 | 14 | HighMidLimit 20000 / MidLowLimit 45000 / WreckedHighMidLimit 10000 / WreckedMidLowLimit 25000 + 6 Key + OptionalLimit |
| `TDebugDepictionSelector` | 1（#18562） | 390 | 0 | 无（1 条 high） |
| **合计** | **59** | **5,175** | | = 全库 `TDepictionTemplate` 总数 |

- 全库只有 **TDepictionMissileSelector 与 TDepictionPylonSelector** 声明 `HighLimit` / `HighLimitFar`（对 1,996 个 PROP 名 owner 扫描的结果）；也只有这两类的值是 20000/60000。
- `Camera` / `CameraMoverManagerModernWarfare` 在 TDepictionMissileSelector、TDepictionPylonSelector、TLodSelector、TWreckageAndLodSelector 四类中**全部同值**（TRAN[3] / TRAN[93]）；`TDebugDepictionSelector` 没有字段。全库 114 个 `Camera` 字段全为 TRAN[3]。
- 本类与 TDepictionMissileSelector 的**唯一属性差别 = 没有 PhysicalProperty**（两阈值与相机同值）。
- 除 TDepictionMissileSelector 外，每个 selector 类都只有 1 个主对象且 top=True；TDepictionMissileSelector 55 个里只有起落架 `#100743` 是 top。

## 5. 22 个挂架模板全量表

**模板契约**（22/22 一致，本轮直读 `everything.ndfbin`）：

- 模板属性：`DepictionAlternatives` + `Selector`（恰 2 个，顺序同）
- `DepictionAlternatives`：长度 2、SelectorId 序列 **`[high, none]`**
- `none`：`TDepictionDescriptor #94254` = `{SelectorId: "none", RequireOthersSkeleton: True}`（共享；全库入边 850 = 本类 22 + TLod 828 个模板）
- `high`：22 个互异 descriptor（下表的 high 列）；每个恰 `{SelectorId: "high", MeshDescriptor, AdditionalMaterialTags: #18565}`（无 DisabledOperators）
- 网格：22 个互异 `TResourceMultiMaterialMesh`，`UsefulnessMask` 全 **81920**，文件名全 `GameData:/Assets/3D/Units/...Ase2NdfBin`，22/22 在 TOPO
- `Selector`：22/22 = `#102871`

| 模板 | set | high descriptor | mesh | FileName（basename） | 直接单位 |
|---:|---:|---:|---:|---|---:|
| 94154 | 81223 | 102870 | 108484 | Pylone_1 | 489 |
| 94155 | 81223 | 102872 | 108485 | Pylone_2 | 489 |
| 94156 | 81223 | 102873 | 108486 | Pylone_3 | 489 |
| 94157 | 81223 | 102874 | 108487 | Pylone_4 | 489 |
| 94158 | 81223 | 102875 | 108488 | Pylone_5 | 489 |
| 94159 | 81223 | 102876 | 108489 | Pylone_6 | 489 |
| 94160 | 81223 | 102877 | 108490 | Pylone_7 | 489 |
| 94161 | 81224 | 102878 | 108491 | Pylone_Roquettes_4 | 425 |
| 94162 | 81224 | 102879 | 108492 | Pylone_Roquettes_7 | 425 |
| 94163 | 81224 | 102880 | 108493 | Pylone_Roquettes_14 | 425 |
| 94164 | 81224 | 102881 | 108494 | Pylone_Roquettes_16 | 425 |
| 94165 | 81224 | 102882 | 108495 | Matra_Type_155mm_x18 | 425 |
| 94166 | 81224 | 102883 | 108496 | Pylone_Roquettes_19 | 425 |
| 94167 | 81224 | 102884 | 108497 | Pylone_Roquettes_20 | 425 |
| 94168 | 81224 | 102885 | 108498 | Pylone_Roquettes_32 | 425 |
| 94840 | 81992 | 103439 | 108797 | Pylone_ATGM | 43 |
| 100195 | 89863 | 106223 | 109393 | Pod_Apache | 7 |
| 100199 | 89869 | 106226 | 109395 | Tigre_Rocket_Pod_2 | 4 |
| 100200 | 89869 | 106227 | 109396 | Tigre_Rocket_Pod_1 | 4 |
| 100377 | 90332 | 106373 | 109489 | Pod_MI8 | 7 |
| 100451 | 90509 | 106431 | 109542 | Pod_MD_500 | 2 |
| 100574 | 90749 | 106524 | 109622 | Pod_MI4 | 1 |

（带完整路径、每个模板所属 multi 的 JSON 见 `data_profile.template_table`；文件名完整路径示例：`GameData:/Assets/3D/Units/US/Helicos/AH-64A_Apache/Pod_Apache.Ase2NdfBin`、`GameData:/Assets/3D/Units/RDA/Helicos/Mil_Mi-8TV/Pod_MI8.Ase2NdfBin`。）

## 6. 8 个 set / 7 个 multi / 宿主

| TMultiPylonSet | Default | Pod | Bomb | 不同模板 | 直接单位 | conn 入边 | generator 入边 | 有 generator 的宿主 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 59051 | 81223 | 81224 | 81223 | 15 | 425 | 425 | 363 | 370 |
| 60237 | 81992 | 81223 | 81223 | 8 | 43 | 43 | 0 | 0 |
| 74573 | 81223 | 89863 | 81223 | 8 | 7 | 7 | 7 | 7 |
| 74587 | 81223 | 89869 | 81223 | 9 | 4 | 4 | 3 | 3 |
| 75382 | 81223 | 90332 | 81223 | 8 | 7 | 7 | 6 | 6 |
| 75686 | 81223 | 90509 | 81223 | 8 | 2 | 2 | 2 | 2 |
| 76124 | 81223 | 90749 | 81223 | 8 | 1 | 1 | 1 | 1 |

- **直接宿主 489**：`TUniteAuSolDescriptor` 的 `Modules`（直挂或经 `TModuleSelector.Default`）有 `TMissileCarriageModuleDescriptor`，其 `Connoisseur → PylonSet` 指向 7 个 multi 之一 —— 正好等于全库 489 个带 MissileCarriage 的单位。按 multi：425+43+7+4+7+2+1。
- **generator 宿主 389 / 无 generator 100**：主 `TApparenceModelModuleDescriptor → … → TDepictionTemplate.SubDepictionGenerators` 有 1 个 generator 的 389 个；100 个无（59051×55、60237×43、74587×1、75382×1）。`generator 入边` 59051 是 363（8 家 HAWK 共享 #63625），host 口径 370，差 7。
- **每个直接宿主可达的模板数**：15 个模板 ×425 单位（multi 59051）、8 个 ×60 单位（43+7+7+2+1）、9 个 ×4 单位（74587）。7 个模板 `Pylone_1..7` 覆盖全部 489 个直接单位；`Pylone_Roquettes_*` 覆盖 425；`Pylone_ATGM` 43；其余各 1–7。
- **闭包 550（重要口径）**：把 102871 做全 ObjectReference 反向 BFS，可达 550 个 `TUniteAuSolDescriptor`：489 直接 + **48** 个经 `Modules[..].Transportable`（Transportable 列表里的候选运输车指向有 MissileCarriage 的单位，如 `Unit_ATGM_Dragon_II #18718 → Units … #19344 → …`）+ **13** 个经 `UpgradeRequire`（如 `Unit_BMP1D #18751 → Unit_BMP1P #18753`）。**旧 bigmek `all_units_property_stats.json` 的 `units_using=550` 恰好等于这个闭包值**；不是 489 算错，也不能当作直接宿主数。语义上的直接宿主是 489，引用闭包是 550（祖先对象共 5,202 个，还有 decks / TLimitationPerUnit 等非使用者）。
- **TOPO**：`#102871` True；22 个模板 **0/22**；22 个 high descriptor **0/22**；`#94254` False；22 个 mesh **22/22**；set **8/8**；multi **7/7**；conn **489/489**；generator **0/382**。TOPO 不是“被引用即 top”，含义未验证。

## 7. 它不做什么（点名辨析）

1. **不是挂架组选择器**。`DefaultPylonSet` / `PodPylonSet` / `BombPylonSet` 是 `TMultiPylonSet` 的字段，不是本类；本类 schema 没有 `PylonSet`、`Pylons`、`Default`、`Pod`、`Bomb`。组选择在上游（哪些组、怎么用是 `TMultiPylonSet` 深档的开放问题）。
2. **不是 `TDepictionMissileSelector`**。两者阈值/相机同值，但导弹类有 `PhysicalProperty`（54 个 `tourelle{W}_missile_{M}` + 1 个 `InShowRoom`），服务 2,103 个模板（1,824 个逐枚弹体 + 279 个起落架）；本类 4 字段、22 个挂架模板。不要互换，也不要拿导弹 selector 代替它。
3. **不是 `TModuleSelector`**。没有 ControllerName / Selection / Default，不能进单位 Modules。
4. **不是 `TDepictionPylonSet`**。后者 8 个对象、`Pylons`（List<TDepictionTemplate>）+ `IsPod`，是模板容器；本类是模板的 `Selector`。
5. **不是 mesh / 描述符 / 路径**。它不存 FileName，也不含 `DepictionAlternatives`；这些在模板及其 high 描述符上。
6. **不是“选组”的引擎开关**。原版所有 22 个模板共用同一个对象：无法按机型/槽位/武器类型给不同距离规则；要按模板区别只能 clone。

## 8. 典型样本（逐跳核对，id 均为 everything.ndfbin）

### 8.1 A-10A Thunderbolt II #20557（15 个模板；multi 59051）

`unit 20557 → ApparenceModel #32299 → carrier #45196 → 主模板 #56838 → generator #77138`；`MissileCarriage selector #32307 → module #45204 → conn #56845 → PylonSet #59051`。
59051 → `Default/Bomb #81223`（94154–94160，7 个）+ `Pod #81224`（94161–94168，8 个）= **15 个模板 → 全 Selector #102871**。该 multi 直接宿主 425。

### 8.2 AH-64 Apache #20315（8 个模板；multi 74573）

`unit 20315 → appmod #30953 → carrier #43852 → 主模板 #55739 → generator #74768`；`MissileCarriage selector #30956 → module #43855 → conn #55743 → PylonSet #74573`。
74573 → `#81223`（7 个 `Pylone_1..7`）+ `#89863`（`100195 → Pod_Apache`）= **8 个模板 → #102871**；该 multi 直接宿主 7（直 74573：20315/20316/20317/20489；59051+74573：20318/20495；74573+74587：20298）。

### 8.3 BMP1P #18753（无 generator 的 43 个宿主样本；multi 60237）

`unit 18753 → appmod #21724 → carrier #35225 → 主模板 #47945`（**无 SubDepictionGenerators**）；`MissileCarriage selector #21726 → module #35227 → conn #47947 → PylonSet #60237`。
60237 → `Default #81992`（`94840 → Pylone_ATGM`）+ `Pod/Bomb #81223`（7 个 `Pylone_1..7`）= **8 个模板 → #102871**。说明 #102871 的挂架模板也用于没有 generator 的固定发射架单位（是否同距离规则未测）。

### 8.4 2K12 Kub #18634（与 A-10 共享 59051）

`unit 18634 → appmod #20890 → carrier #34439 → 主模板 #47363 → generator #59044`；`MissileCarriage selector #20898 → module #34447 → conn #47367 → PylonSet #59051`，与 A-10 同 15 个模板。

### 8.5 T-34-85M #19914（反例）

`unit 19914 → ApparenceModel #28611 → carrier #41578 → 主模板 #53658`；可达 4 个 TDepictionTemplate / 4 个 mesh，但 **0 个 multi/set/conn/generator/PylonSelector**；主模板用的是 `TWreckageAndLodSelector #58999`。不要到 T-34 找本类（`T-34B #19913`、`T-34-85M1 #19915` 亦同）。

## 9. 共享 / 修改前必须克隆的清单

| 对象 | 数量 | 共享面 |
|---|---:|---|
| **TDepictionPylonSelector #102871** | 1 | **22 个模板 ↔ 489 个直接宿主**（550 闭包）；它 4 字段都是全局值 |
| TDepictionPylonSet 的 8 个 set | 8 | 7 个 multi 的 21 条字段；#81223 被 14 条字段、覆盖 489 单位 |
| TMultiPylonSet | 7 | 489 conn + 382 gen 入边；#59051 425 单位 |
| 22 个 pylon 模板 | 22 | 被 8 set 各 1 条；大多覆盖 489 / 425 / 43 单位 |
| 22 个 high descriptor / 22 个 mesh | 22 / 22 | 模板 ↔ descriptor ↔ mesh 1:1；改变 owner 就改很多单位 |
| TDepictionDescriptor #94254（none） | 1 | 850 个模板入边：本类 22 + TLod 828 |
| TAdditionalMaterialTags #18565 | 1 | 22 个 high + 大量普通 descriptor |
| TMissileCarriageConnoisseur / generator | 489 / 382 | 改挂架组要 conn.PylonSet 与 gen.Pylons 同步；见相关深档 |

**改任何共享对象前先 clone**：selector 尤其如此（只 1 个对象，改 HighLimit 一行 = 全库 489 个直接宿主的 22 个模板挂架一起变）。克隆 selector 的 `top=True` 是否要保留未验证（见 §12 TPS-T08）。

## 10. 怎么用 / 怎么改

1. **对象页 / 路径**：`Unit → Modules["MissileCarriage"] → … → PylonSet → TMultiPylonSet → Default/Pod/Bomb → TDepictionPylonSet → Pylons[i] → TDepictionTemplate → Selector`，看到 `TDepictionPylonSelector #102871`（4 个字段）。也可从 `ApparenceModel → carrier → 主模板 → SubDepictionGenerators[0] → generator → Pylons` 去同一个 multi。T-34 走不到。
2. **只换挂架外观（不动 selector）**：clone `TDepictionTemplate` → high `TDepictionDescriptor` → `TResourceMultiMaterialMesh`；只改克隆 mesh 的 `FileName`，保留 `UsefulnessMask=81920`、模板 2 属性 `[DepictionAlternatives, Selector]`、alternatives `[high(新), none(#94254)]`、`Selector=#102871`。若原 set 是共享（8/8 都是），再把 set（必要时 multi、conn、generator）逐层 clone，把克隆模板放到克隆 set 的 Pylons 对应位置。**原版 22 模板 ↔ 22 high descriptor ↔ 22 mesh 1:1，不要只改共享 mesh。**
3. **只改显示阈值（克隆 selector）**：clone `#102871` → 改 `HighLimit` / `HighLimitFar`（保持 Far>High）→ 把目标 `TDepictionTemplate.Selector` 指到克隆。需要只影响一个单位 → 整条挂架链 clone（multi→set→template→descriptor→mesh，再 clone conn/generator 并同步 `conn.PylonSet` / `gen.Pylons` / 主模板 `SubDepictionGenerators[0]`）。
4. **新建挂架模板**：照抄 2 属性模板（`DepictionAlternatives=[high, none]`，`Selector=#102871` 或 clone）；`none` 用 `#94254`（`RequireOthersSkeleton=True`）；high 用新的 descriptor（`SelectorId="high"`、`MeshDescriptor`、`AdditionalMaterialTags=#18565`）；mesh 用 `UsefulnessMask=81920`；把模板加进目标 set 的 `Pylons`（List）。
5. **换挂架组（Default/Pod/Bomb）**：不要改本类；改 `TMultiPylonSet` 的三字段（clone 后）以及 `conn.PylonSet`/`gen.Pylons`。这与 `MountingType` / 挂架槽位的对应仍未实测（见 TMultiPylonSet / TMissileCarriageWeaponInfo 深档）。
6. **核对清单**：① 目标模板仍只有 `DepictionAlternatives` + `Selector`；② alternatives 长度 2、`SelectorId` 顺序 high→none；③ none 仍 `#94254`（**不是**导弹的 `#100742`）；④ 模板 `Selector` 是 `#102871` 或克隆；⑤ 无 PhysicalProperty（想按物理状态开关得换 `TDepictionMissileSelector`，不能混）；⑥ 没有原地改共享 `#102871/#94254/#18565/22 模板/22 mesh/8 set/7 multi`；⑦ 有 generator 的单位 `conn.PylonSet == gen.Pylons`；⑧ 需要 top 的对象按原样（见 §6 TOPO）。

## 11. 坑（按踩中概率）

1. **把 22 当实例数**：它是模板引用数；实例只有 1 个 #102871。
2. **和 TDepictionMissileSelector 互换**：两者阈值/相机同值，但导弹类有 PhysicalProperty、2,103 模板；本类 22 模板、4 字段。别把本类当“逐枚导弹 selector”，也别拿导弹类顶替（想按物理状态关挂架，测试 TPS-T07 未做）。
3. **以为它选 Default/Pod/Bomb**：不选组；schema 无相关字段。`TMultiPylonSet` 三字段才是组。
4. **原地改 #102871**：1 个对象 → 22 模板 → 489 直接宿主（550 闭包）全局变。必须 clone 再指模板 Selector。
5. **只改模板 Selector 以为只影响一个单位**：模板经共享 set/multi 大范围共享（Pylone_1..7 覆盖 489 单位）；单单位要整链 clone。
6. **把 HighLimit/HighLimitFar 当已证实的米/算法**：只有命名与同族数值（TLod/Wreckage 的 20000、Missile 的 20000/60000）旁证；单位、比较对象、边界、Far 作用未实测。不要用 gameplay 的 7/520 换算推相机距离。
7. **只改一个阈值**：HighLimit/Far 分工未知，原版 Far>High；改动前先 clone 并做对照（TPS-T01/T02/T03）。
8. **忘记模板契约**：22/22 都是 2 属性、DA 2 项 `[high, none]`、none `#94254`、high 只有 3 属性、AdditionalMaterialTags 全 `#18565`、无 DisabledOperators。缺 none → 远距无回退；把 none 指到 `#100742` 会把共享链弄乱。
9. **共享细节**：`#94254` 还被 828 个 TLod 模板用（总 850）；`#18565` 巨量共享；8 个 set、7 个 multi、22 模板、22 mesh 都共享。改前 clone。
10. **Camera / CMMW 当对象引用**：它们是 `TransTableReference`（TRAN[3] / TRAN[93]），不是 NDF 对象 id；全族同值，照抄。要试验前 clone selector。
11. **用 TLodSelector/TWreckage 替换却不改 alternatives**：它们要 4/6 个 SelectorId（mid/low/wrecked*/wreckedhigh…）；只换 Selector 指针会让 2 档模板匹配不到。
12. **把 top 当“整条链都该 top”**：本类 top=True，22 个模板/high descriptor 0/22，mesh 22/22，generator 0/382。不要批量补，克隆先照原 top。
13. **把 units_using=550 当直接宿主**：550 是全闭包（+48 Transportable、+13 UpgradeRequire）；直接宿主 489。文档写作要分开。
14. **把 WRG-Patcher 的 Camera import 名当数据**：RenderRules 期望 `$ M3D Scene CameraPrincipale` / `$ Camera CameraMoverManager`，实际 NDF 是 TRAN[3] DefaultWorld / TRAN[93] …RFA；两者字面不同，可能是 patcher 自有一致化/版本差异，不要据此改 TRAN 值。
15. **在 T-34 找不到**：T-34 没有 MissileCarriage；用 A-10 #20557、AH-64 #20315、BMP1P #18753、Kub #18634。
16. **把它当 TModuleSelector / TDepictionPylonSet**：都不是（§7）。
17. **以为 key 可改**：本类没有 Key 字段，模板的 `SelectorId` 仍写 high/none；是否硬编码未知（TPS-T04/T10）。

## 12. 实验规格（全部 `not_run`；由 lead 统一通道执行，本轮不启动游戏）

| id | 改什么（都在克隆上，先备份） | 预期 / 判定 |
|---|---|---|
| **TPS-T01** | clone #102871，只把 HighLimit 20000→2000（Far 仍 60000），接 A-10 模板 #94154.Selector | 若 Pylone_1 变近才消失 → HighLimit 是近档上限；不变 → 不参与或需 Far 配合 |
| **TPS-T02** | clone #102871：A Far→6000；B High 2000/Far 6000；C Far→120000；D High 2000；各接 #94154 | 看 Far 是否独立影响、Far<High 是否异常，对比 High 单独 |
| **TPS-T03** | clone：High=Far=20000；交换 60000/20000；0/0；60000/60000 | 判边界含等号、Far>High 约束、0 行为 |
| **TPS-T04** | clone #94154 + selector：删 none；none 改 SelectorId=far；删 high | 判 high/none 是否硬编码、无回退档的行为 |
| **TPS-T05** | 不 clone，直接改 #102871.HighLimit→2000，看 A-10 与 AH-64 全局 | 证实 22 模板/489 单位一起变（然后还原） |
| **TPS-T06** | 克隆 A-10 挂架链（multi→set→15 模板→desc→mesh）+ conn/generator，改一个克隆 selector | 验证单单位隔离、conn.PylonSet 与 gen.Pylons 同步 |
| **TPS-T07** | #94154.Selector 换成 clone 的 TDepictionMissileSelector，PP=NoSuch… / InShowRoom | 判 PP 闸门差异；若 PP 无效说明本类=无闸门版 |
| **TPS-T08** | clone #102871，不加入 TOPO / 加入 TOPO；再测去掉原 top | 判 top 是否必需；原 22 模板/desc 都非 top 而 mesh 是 top |
| **TPS-T09** | clone #102871，Camera→TRAN[7] CameraPrincipale；CMMW→TRAN[0]；两者都改 | 判相机字段是否参与/是否默认占位 |
| **TPS-T10** | clone #94154，DA 加 mid/low/far 新 descriptor（clone high mesh） | 判本类是否只认 high/none（无 Key）还是可多档 |

（T01–T04、T07–T10 只 clone selector / 模板；直接改 #94154 的 Selector 会波及它共享的 489 个直接单位。要只影响一个单位，先按 T06 整链 clone。）

## 13. 未决问题（`open_questions` 全 16 条见 JSON）

- **阈值算法**：HighLimit/HighLimitFar 比较谁（相机距离？屏幕尺寸？）、单位、边界含不含等号、只有 2 档时两阈值如何分工（近/远阈值？滞回？两种相机模式？）。未反汇编、未实测（TPS-T01–T03）。
- **无 Key 的 high/none 是否硬编码**：本类没有 HighKey/NoneKey；模板缺 none/改 key 会怎样（TPS-T04/T10）。
- **为何没有 PhysicalProperty**：pylon 模板是否纯距离控制、不受武器/弹药状态影响？导弹发射后挂架怎么表现？
- **Camera / CameraMoverManagerModernWarfare 实际作用**：四类同值、CMMW 字符串像贴图；是基类默认/占位，还是参与计算？为何 WRG-Patcher 的 import 名与 TRAN 值字面不同？
- **继承**：RTTI/EXE 里 `TAbstractDepictionSelector`、`TDepictionDistanceToCameraBasedSelector`、`TDepictionStrategicPawnSelector` 都不是 NDF 类；4 字段是否继承自距离基类（EXE 字段串块里本类后没有自己的字段段）？未反汇编。
- **TOPO 含义**：selector top、模板/descriptor 不 top、mesh top 的规则与克隆要求（TPS-T08）。
- **模板 2 档 / high 只有 3 属性**：是否只允许 2 档（TPS-T10）、缺少 DisabledOperators 是裁剪还是约定。
- **550 的口径**：旧 bigmek 统计脚本为何也等于全闭包；那 61 个 Transportable / UpgradeRequire 单位是否在玩法上真的“使用”本类，还是只是数据引用链接。
- **为什么只有 1 个全局对象**：改它全库挂架距离同变；是否需要在运行时按机型/槽位区分？mod 必然要 clone。
- **距离阈值的游戏观感**：Pylone_* 在军械库/战术视图/过场何时绘制、20000/60000 对应多近；Pod 火箭巢是否同样受本距离切换。未实机。
- **无 generator 的 43 个单位（#60237 → #81992 Pylone_ATGM）**：是否与有 generator 的单位同一距离规则、只靠 PylonSet 静态显示还是另有路径。
- **WRG-Patcher 的 CopySafe 名单**：含本类而 TDepictionMissileSelector 不在；是否因为前者纯渲染无状态，对 layered mod 克隆/覆盖有何影响。
- **none 用共享 #94254（RequireOthersSkeleton=True）**：切到 none 是隐藏整个挂架还是只换空描述符由骨骼处理。
- **4 字段是否 all-or-nothing**：缺 HighLimitFar / Camera / CMMW 的缺省行为；原版 1/1 全填。
- **未扫其它 .orig**：只扫 `_ndfL_131544.orig` 的 2,664 个 ndfbin；`NDF_Win_*`、`ZZ_1_131544.orig`、`_DataMap` 等未逐层。

## 14. 证据与来源

**关键实测（只读全量重算）**

- 类 `TDepictionPylonSelector`，class_id **228**；1 个实例 **#102871**；声明 4 个属性（PROP 1394–1397）；对象恰 4 属性、顺序/类型 = `Float32, Float32, TransTableReference, TransTableReference`；无 `ClassNameForDebug`；top=True。
- 值：`HighLimit 20000.0`、`HighLimitFar 60000.0`、`Camera TRAN[3] DefaultWorld`、`CameraMoverManagerModernWarfare TRAN[93] CommonTexture_MotherCountryFlag_RFA`。
- 全字段递归入边：**22 条全部来自 `TDepictionTemplate.Selector`**（22 个不同模板各 1）；0 条其它来源；ObjectReference 出边 0。
- 22 个模板 22/22 只有 `DepictionAlternatives + Selector`；DA 2 项 `[high, none]`；none 全 #94254（全库入边 850 = 22 + 828）；high 22 个互异 descriptor（102870, 102872–102885, 103439, 106223, 106226, 106227, 106373, 106431, 106524），各 `SelectorId + MeshDescriptor + AdditionalMaterialTags=#18565`；22 个 mesh（UsefulnessMask 全 81920，22/22 top）。
- 上游：22 模板 ← 8 个 set（22 条，各模板 1）← 7 个 multi × 3 字段（21 条）← 489 conn + 382 gen（871 条）。`conn` per multi：59051 425 / 60237 43 / 74573 7 / 74587 4 / 75382 7 / 75686 2 / 76124 1；`gen`：363/0/7/3/6/2/1。
- 直接宿主：**489 个** TUniteAuSolDescriptor（= 全库带 MissileCarriage 的 489）；389 有 generator、100 无；直接可达模板数 15×425、8×60、9×4。
- 闭包：**550** 单位（489 + 48 Transportable + 13 UpgradeRequire）；祖先对象 5,202（其中 TLimitationPerUnit 912、TWargameNationDeck 578、TDepictionTemplate 411、…）。
- TOPO：selector 1/1；templates 0/22；high desc 0/22；#94254 False；mesh 22/22；set 8/8；multi 7/7；conn 489/489；gen 0/382（全库 TOPO 30,258）。
- 全包：`_ndfL_131544.orig` 的 2,664 个 ndfbin 全解析成功；**仅 everything 层**含本类（1）/set（8）/multi（7），无场景层副本。
- 同族：missile 55/2,103/5 字段；TLod 1/828/9；Wreckage 1/1,832/14；Debug 1/390/0；合计模板 5,175 = 全库模板数；只有 missile 与本类有 HighLimit/HighLimitFar。
- RTTI/EXE：`re_rtti.txt` L6167–6170 相邻的 TAbstractDepictionSelector / TDepictionMissileSelector / TDepictionPylonSelector / TDepictionStrategicPawnSelector；L15558 `TDepictionDistanceToCameraBasedSelector`；`WarGame3.exe.orig` 0x1594c08 起 `TDepictionMissileSelector|HighLimit|HighLimitFar|PhysicalProperty|TDepictionPylonSelector|TDepictionStrategicPawnSelector…`（本类名后没有自己的字段名段）；0x1631bb0 起 `TDepictionDistanceToCameraBasedSelector|TAbstractDepictionSelector|TDebugDepictionSelector`。
- WRG-Patcher：`RenderRules.h` L226（Selector route → TDepictionPylonSelector）、L367–382（只校验这 4 字段）、L406（恰 4 属性）；`GraphEquivalence.h` L74–99 CopySafe 含 TDepictionPylonSelector / TDepictionPylonSet / TMultiPylonSet / TMissileCarriageConnoisseur / TMissileCarriageSubDepictionGenerator（不含 TDepictionMissileSelector）。

**主要来源**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → TDepictionPylonSelector（objects=1, props=4）。
- `data/ndf/everything.ndfbin`（全量只读）；`data/orig/_ndfL_131544.orig`（全包）；`data/orig/WarGame3.exe.orig`、`archive/shelved/reverse_engineering/re_rtti.txt`。
- 深档：[TDepictionPylonSet](TDepictionPylonSet.md)、[TMultiPylonSet](TMultiPylonSet.md)、[TDepictionTemplate](TDepictionTemplate.md)、[TDepictionMissileSelector](TDepictionMissileSelector.md)、[TDepictionDescriptor](TDepictionDescriptor.md)、[TDebugDepictionSelector](TDebugDepictionSelector.md)、[TMissileCarriageConnoisseur](TMissileCarriageConnoisseur.md)、[TMissileCarriageSubDepictionGenerator](TMissileCarriageSubDepictionGenerator.md)、[TMissileCarriageModuleDescriptor](TMissileCarriageModuleDescriptor.md)。
- 浅层：[03-visual.md](../03-visual.md) L100/L106、[00-overview.md](../00-overview.md) L96、[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L548、[NDF_WEAPONS.md](../../NDF_WEAPONS.md) L234、[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md)（外观链）、[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md)。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md`（已读全文；无 selector/HighLimit 细节）、`.../parameters/mounts-loadouts.md`（Connectors 的 Normal/Mesh 是永久挂架几何，不是本类）、`.../guides/loadouts.md`；`archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h`、`GraphEquivalence.h`；`archive/research/rd_mod-src` 的 docs/logs/tools grep `TDepictionPylonSelector|PylonSelector|HighLimitFar` 无命中。
- 旧档：`archive/shelved/bigmek_data/schema/all_units_property_stats.json` L227（units_using=550）、`class_schema_all.json`（1 object / 4 props）、`component_audit.json`、`zh_labels.json`、`editor_zh_labels.py` L376。
- web_search（TDepictionPylonSelector / DepictionPylonSelector / DepictionDistanceToCameraBasedSelector / HighLimitFar Wargame）：无相关公开资料。

## 15. 对旧结论的修正

1. **`03-visual.md` L100 的 22 不是对象数**：是 `TDepictionTemplate.Selector` 的引用/模板数；对象数 = 1（#102871）。
2. **旧 bigmek `units_using=550` 已闭环**：不是 489 的误算，而是全 ObjectReference 反向闭包单位数 = 489 直接 + 48 Transportable + 13 UpgradeRequire。语义宿主 = 489；引用闭包 = 550。`TDepictionPylonSet` / `TMultiPylonSet` 的旧 550 同源。
3. **TDepictionPylonSet 深档“旧 units_using=550 口径未追”**：本档给出解释（见上）。
4. **schema_reference 的中文直译**：`HighLimit`=「高限制（直译）」、`HighLimitFar`=「高限制远（直译）」没有语义；本档语义是命名 + 同族数值的推断，未实测，不要当定论。
5. **WRG-Patcher 的 Camera import 名**（`$ M3D Scene CameraPrincipale` / `$ Camera CameraMoverManager`）与 NDF 的 TRAN 值（DefaultWorld / …RFA）字面不一致；不据此改 NDF。
6. **T-34 不可达**：T-34-85M #19914 没有 MissileCarriage / 挂架集 / 本类，主模板是 TWreckageAndLodSelector #58999。
