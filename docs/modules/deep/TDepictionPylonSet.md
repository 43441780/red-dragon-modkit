# TDepictionPylonSet · 外观挂架组

> **深度档案（DEEP_PLAN §2）** · 2026-12-21 · 作者 `deep-pylonset` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 取值 / 引用 / 共享）· `IsPod` 与 `Pylons` 的运行期语义见 §11
>
> 机器可读版：[TDepictionPylonSet.json](../../../data/modules/deep/TDepictionPylonSet.json)
> 数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读全量重算）+ `data/reports/schema_reference.json` + `%TEMP%` 统计脚本。本轮未启动游戏；11 条实验全部 `not_run`（§10）。
> Timeline：tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375`
> 中文名取自旧标签：`TDepictionPylonSet` =「外观挂架组」（`editor_zh_labels.py` L376 / `zh_labels.json`；任务书也写作「外观挂架设置」）。

## 0. 一句话

**`TDepictionPylonSet` 是 `TMissileCarriageConnoisseur.PylonSet → TMultiPylonSet → 三子集` 这条挂架外观链的最底一层「一组挂架模板」**：schema 只有 2 个声明属性——`Pylons`（`List<ObjectReference → TDepictionTemplate>`，8/8）和 `IsPod`（`Bool`，7/8 为 `True`，1 个未写）。全库仅 **8 个**（8/8 TOPO），一共列出 **22 个**互异的挂架 `TDepictionTemplate`；模板全是 2 档 `[high, none]`、`none` 全是共享 `#94254`、Selector 全是共享 `TDepictionPylonSelector #102871`。

- **先纠正命名**：`DefaultPylonSet` / `PodPylonSet` / `BombPylonSet` **不是本类属性**，是 `TMultiPylonSet`（7 个）的三个字段（各指向一个 TDepictionPylonSet）。本类被它们指向；本类自己不声明、也不指向 TMultiPylonSet。
- **直接入边 21 条**：全部来自 `TMultiPylonSet` 三个字段（每个字段 7 条）；7 个源对象、8/8 个 set 全被引用、0 未用。`#81223` 入度 14（Bomb 7、Default 6、Pod 1），其余 7 个各 1。
- **直接出边 22 条**：Pylons[i] → TDepictionTemplate（22 个互异）；本类**不直接**指向 selector / descriptor / mesh。
- **22 个挂架模板**：全部 2 字段 `DepictionAlternatives + Selector`；alternatives 长度 2、SelectorId 顺序 `[high, none]`；high 22 个互异描述符（各 3 字段），none 全是 `#94254`，Selector 全是 `#102871`。网格文件名：`Pylone_1..7`、`Pylone_Roquettes_4/7/14/16/19/20/32`、`Matra_Type_155mm_x18`、`Pylone_ATGM`、`Pod_Apache`、`Tigre_Rocket_Pod_1/2`、`Pod_MI8`、`Pod_MD_500`、`Pod_MI4`。
- **IsPod**：7 个 `True`（`#81224、#81992、#89863、#89869、#90332、#90509、#90749`），唯一没写的是 `#81223`；**0 个 False**。它不对应槽位：`#81992`（IsPod=True）是 `#60237` 的 **DefaultPylonSet**，而 `#60237` 的 **PodPylonSet** 反而是无 IsPod 的 `#81223`。
- **可达宿主**：经 `conn.PylonSet` 489 个 `TUniteAuSolDescriptor`（= 全库带 MissileCarriage 的 489 单位），经 `generator.Pylons` 382 个 generator → 389 个宿主（HAWK 8 家共享 #63625）；并集 489。`#81223` 覆盖全部 489；其余 7 个 `IsPod=True` 集合在 conn 路径上互不相交地划分这 489（425+43+7+4+7+2+1）。
- **T-34 无**：`Unit_T34_85M #19914` 及 `#19913 Unit_T34B`、`#19915 Unit_T34_85M1` 都没有 MissileCarriage，也没有 generator。

## 1. 在对象图里的位置

```text
TUniteAuSolDescriptor Unit_A10_Thunderbolt_II #20557
  ├ Modules["MissileCarriage"] → TModuleSelector #32307 → TMissileCarriageModuleDescriptor #45204
  │   └ .Connoisseur → TMissileCarriageConnoisseur #56845
  │       ├ .PylonSet → TMultiPylonSet #59051
  │       └ .WeaponInfos → [#77150 {WeaponIndex:2, MissileType:2, Count:6}]
  └ Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #32299 → Depiction #45196
      → DepictionTemplate (主模板) #56838 → SubDepictionGenerators[0] → TMissileCarriageSubDepictionGenerator #77138
          └ .Pylons → TMultiPylonSet #59051      （与 conn.PylonSet 同一对象；382/382 对象、389/389 宿主）
TMultiPylonSet #59051
  ├ .DefaultPylonSet → TDepictionPylonSet #81223   （7 个模板：Pylone_1..7；IsPod 未写）
  │     └ Pylons[0..6] → TDepictionTemplate #94154…#94160
  │           DepictionAlternatives = [TDepictionDescriptor #102870 "high" → Mesh #108484 → Pylone_1.Ase2NdfBin,
  │                                     TDepictionDescriptor #94254 "none" (全库共享)]
  │           Selector → TDepictionPylonSelector #102871  {20000, 60000, DefaultWorld, CommonTexture_..._RFA}
  ├ .PodPylonSet     → TDepictionPylonSet #81224   （8 个模板：Pylone_Roquettes_4/7/14/16/19/20/32 + Matra_Type_155mm_x18；IsPod=True）
  └ .BombPylonSet    → TDepictionPylonSet #81223   （同 Default）
```

- 调用方向：`单位 → MissileCarriage 模块 → conn → PylonSet → TMultiPylonSet → 本类 → TDepictionTemplate → Descriptor → Mesh`；或从主外观模板的 `SubDepictionGenerators[0]` 走 `generator.Pylons` 到**同一个** TMultiPylonSet。
- **本类自己不再向下引用 TDepictionPylonSelector / TDepictionDescriptor / TResourceMultiMaterialMesh**：它们都在下游 2–4 跳（模板→descriptor/mesh/selector）。
- 8 个对象 id：`81223、81224、81992、89863、89869、90332、90509、90749`；`class_id=208`。旧 RTTI 里有 `TDepictionPylonSet@Eugen`（L6179）与 `TPylonSet@Eugen`（L6180）；`TMultiPylonSet@Eugen`（L8585）；`refptr<VTPylonSet>` 的属性 traits 在 L8550–8553 / L8602（`conn.PylonSet`、`generator.Pylons` 的基类指针）。

## 2. 声明属性（全部 2 个，覆盖 8/8）

| 属性（PROP id） | 类型 | 填充 /8 | 取值分布 | 含义 / 改法 |
|---|---|---:|---|---|
| **`Pylons`** (1230) | `List<ObjectReference → TDepictionTemplate>` | 8/8 (1.0) | 长度：1×5、2×1、7×1、8×1；共 22 项 = 22 个互异 TDepictionTemplate | 本类的挂架模板列表（唯一作用）：逐项列出本 set 包含的 TDepictionTemplate（模板再经 alternatives → descriptor → mesh；并挂共享 Selector #102871）。**不是** `generator.Pylons` 那个 `ObjectReference→TMultiPylonSet`（同名不同类），也**不是** mesh/路径列表。改：clone set→template→high descriptor→mesh 整链，或新建模板插入克隆的列表；原顺序照抄（#89869 = Pod_2→Pod_1）。 |
| **`IsPod`** (1231) | `Bool` | 7/8 (0.875) | `True`×7；`#81223` **未写**；`False`×0 | 可选布尔标志（直译「是否 pod」）。7 个 True 的 set 的网格都是 `Pylone_Roquettes_*`/`Pod_*`/`Pylone_ATGM`；唯一没写的 `#81223` 是通用 `Pylone_1..7`。推断是「这组挂架是 pod 型」的渲染提示；**语义未证**。它不等于 PodPylonSet 槽位（#81992=True 却是 DefaultPylonSet；#60237 的 Pod 槽反而是无 IsPod 的 #81223）。改前 clone；无 False 样本。 |

- 属性顺序：**声明表**是 `Pylons(1230) → IsPod(1231)`；**7 个带 IsPod 的实例在 NDF 内的实际存储顺序都是 `IsPod` 先、`Pylons` 后**（`[IsPod, Pylons]`），`#81223` 只有 `[Pylons]`（J-20/KJ2000 的 WSD 也把 IsPod 写在 Pylons 前）。复刻时按原实例顺序。
- 两个字段之外没有第 3 个属性：没有 `DefaultPylonSet`/`PodPylonSet`/`BombPylonSet`、`Selector`、`DepictionAlternatives`、`MeshDescriptor`、`PhysicalProperty`、`ClassNameForDebug`、`DescriptorId`（全库严格 schema：越界 0 次）。
- 同名不同类提醒：`Pylons` 还出现在 `TMissileCarriageSubDepictionGenerator`（prop **1073**，单引用 → TMultiPylonSet，382/382）；本类的是 prop **1230**，List → TDepictionTemplate。复制字段别把类型/结构弄混。
- 旧 `schema_reference.json` 的 `Pylons` 直译「挂架（直译）」没写元素类型；`IsPod` 标 `auto-partial`（含未确认词 pod），samples 只有 `True`。旧 `property_classification` 把 Pylons 归 weapon、IsPod 归 visual_audio，但都给 `clone_policy=share_optional`、`units_using=550`（旧值，见 §12）。

## 3. 8 个实例全量画像

### 3.1 实例表

| id | IsPod | Pylons 长度 | Pylons 模板（按存储顺序） | 高模 basename | 直接入边（来自 TMultiPylonSet） | 所在 multi | 宿主（conn / gen / 并集） | TOPO |
|---:|---|---:|---|---|---|---|---:|---|
| **81223** | **未写** | 7 | 94154–94160 | Pylone_1..7 | **14**：Bomb 7、Default 6、Pod 1（#60237） | 全部 7 个 | 489 / 389 / 489 | ✓ |
| **81224** | True | 8 | 94161–94168 | Pylone_Roquettes_4,7,14,16,19,20,32；Matra_Type_155mm_x18 | 1：Pod | 59051 | 425 / 370 / 425 | ✓ |
| **81992** | True | 1 | 94840 | Pylone_ATGM | 1：**Default** | 60237 | 43 / 0 / 43 | ✓ |
| **89863** | True | 1 | 100195 | Pod_Apache | 1：Pod | 74573 | 7 / 7 / 7 | ✓ |
| **89869** | True | 2 | 100199（Pod_2）、100200（Pod_1） | Tigre_Rocket_Pod_2、Tigre_Rocket_Pod_1 | 1：Pod | 74587 | 4 / 3 / 4 | ✓ |
| **90332** | True | 1 | 100377 | Pod_MI8 | 1：Pod | 75382 | 7 / 6 / 7 | ✓ |
| **90509** | True | 1 | 100451 | Pod_MD_500 | 1：Pod | 75686 | 2 / 2 / 2 | ✓ |
| **90749** | True | 1 | 100574 | Pod_MI4 | 1：Pod | 76124 | 1 / 1 / 1 | ✓ |

- 8/8 在 TOPO；Pylons 8/8 填写；IsPod 7/8 填写；长度合计 7+8+1+1+2+1+1+1 = 22，22 个元素互异。
- 高模 FileName 目录：`GameData:/Assets/3D/Units/Ammo/Pylones/` 下 18 个（`Pylone_1..7`、`Pylone_Roquettes_4/7/14/16/19/20/32`、`Matra_Type_155mm_x18`、`Pylone_ATGM`、`Tigre_Rocket_Pod_1/2`）；`Pod_Apache` 在 `.../US/Helicos/AH-64A_Apache/`；`Pod_MI8` 在 `.../RDA/Helicos/Mil_Mi-8TV/`；`Pod_MD_500` 在 `.../DAN/Helicos/MD_500_Scout/`；`Pod_MI4` 在 `.../URSS/Helicos/MI_4A/`。
- `#81223` 的 14 条入边 = 7 个 multi 的 Bomb 字段全部 + 6 个 multi 的 Default（除 #60237）+ #60237 的 Pod。`#81992` 是唯一被用作 **Default** 的 `IsPod=True` 集。
- conn 宿主数等于 conn 数（conn↔unit 1:1）；generator 宿主数按去重后的 TUniteAuSolDescriptor 计（382 个 generator，8 家 HAWK 共享 #63625 → 389 宿主）。

### 3.2 22 个挂架模板明细（全量，按所在 set 分组）

每行共同点：`DepictionAlternatives = [high, #94254(none)]`（顺序固定 `[high,none]`）、`Selector = #102871`；high 描述符 = `{SelectorId:"high", MeshDescriptor, AdditionalMaterialTags:#18565}`；none = `{SelectorId:"none", RequireOthersSkeleton:True}`。

| set | idx | TDepictionTemplate | high 描述符 | mesh id | mesh FileName（basename） |
|---:|---:|---:|---:|---:|---|
| 81223 | 0 | 94154 | 102870 | 108484 | Pylone_1.Ase2NdfBin |
| 81223 | 1 | 94155 | 102872 | 108485 | Pylone_2.Ase2NdfBin |
| 81223 | 2 | 94156 | 102873 | 108486 | Pylone_3.Ase2NdfBin |
| 81223 | 3 | 94157 | 102874 | 108487 | Pylone_4.Ase2NdfBin |
| 81223 | 4 | 94158 | 102875 | 108488 | Pylone_5.Ase2NdfBin |
| 81223 | 5 | 94159 | 102876 | 108489 | Pylone_6.Ase2NdfBin |
| 81223 | 6 | 94160 | 102877 | 108490 | Pylone_7.Ase2NdfBin |
| 81224 | 0 | 94161 | 102878 | 108491 | Pylone_Roquettes_4.Ase2NdfBin |
| 81224 | 1 | 94162 | 102879 | 108492 | Pylone_Roquettes_7.Ase2NdfBin |
| 81224 | 2 | 94163 | 102880 | 108493 | Pylone_Roquettes_14.Ase2NdfBin |
| 81224 | 3 | 94164 | 102881 | 108494 | Pylone_Roquettes_16.Ase2NdfBin |
| 81224 | 4 | 94165 | 102882 | 108495 | **Matra_Type_155mm_x18.Ase2NdfBin** |
| 81224 | 5 | 94166 | 102883 | 108496 | Pylone_Roquettes_19.Ase2NdfBin |
| 81224 | 6 | 94167 | 102884 | 108497 | Pylone_Roquettes_20.Ase2NdfBin |
| 81224 | 7 | 94168 | 102885 | 108498 | Pylone_Roquettes_32.Ase2NdfBin |
| 81992 | 0 | 94840 | 103439 | 108797 | Pylone_ATGM.Ase2NdfBin |
| 89863 | 0 | 100195 | 106223 | 109393 | Pod_Apache.Ase2NdfBin |
| 89869 | 0 | 100199 | 106226 | 109395 | Tigre_Rocket_Pod_2.Ase2NdfBin |
| 89869 | 1 | 100200 | 106227 | 109396 | Tigre_Rocket_Pod_1.Ase2NdfBin |
| 90332 | 0 | 100377 | 106373 | 109489 | Pod_MI8.Ase2NdfBin |
| 90509 | 0 | 100451 | 106431 | 109542 | Pod_MD_500.Ase2NdfBin |
| 90749 | 0 | 100574 | 106524 | 109622 | Pod_MI4.Ase2NdfBin |

- 22 个 high 描述符互异（完整 id：`102870、102872–102885、103439、106223、106226–106227、106373、106431、106524`）；22 个 mesh 互异（`108484–108498、108797、109393、109395–109396、109489、109542、109622`）；22 个 FileName 互异。
- 22 个 mesh 全是 2 字段 `UsefulnessMask=81920, FileName`；22/22 在 TOPO。22 个模板、22 个 high 描述符都不在 TOPO；none #94254 不在 TOPO。
- `None` 不是“空”：`#94254` 全库入边 850 = 828（其它模板 `DepictionAlternatives[3]`）+ 22（本类模板 `DepictionAlternatives[1]`）。`AdditionalMaterialTags #18565` 是空对象 `TAdditionalMaterialTags`，全库入边 12,014。
- **#89869 的顺序是 Pod_2 在前、Pod_1 在后**；#81224 的 `Matra_Type_155mm_x18` 在索引 4。**不要按名字排序**；顺序是否有语义未知。

### 3.3 三个子集怎么被 7 个 `TMultiPylonSet` 拼起来

| TMultiPylonSet | DefaultPylonSet | PodPylonSet | BombPylonSet | conn 入边 | generator 入边 | conn 宿主 | gen 宿主 | 宿主并集 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **59051** | 81223 | 81224 | 81223 | 425 | 363 | 425 | 370 | 425 |
| **60237** | **81992** | **81223** | **81223** | 43 | **0** | 43 | 0 | 43 |
| **74573** | 81223 | 89863 | 81223 | 7 | 7 | 7 | 7 | 7 |
| **74587** | 81223 | 89869 | 81223 | 4 | 3 | 4 | 3 | 4 |
| **75382** | 81223 | 90332 | 81223 | 7 | 6 | 7 | 6 | 7 |
| **75686** | 81223 | 90509 | 81223 | 2 | 2 | 2 | 2 | 2 |
| **76124** | 81223 | 90749 | 81223 | 1 | 1 | 1 | 1 | 1 |

- 7/7 个 TMultiPylonSet 全在 TOPO，三字段全填；入边合计 **871 = 489 conn + 382 generator**；逐目标 788 / 43 / 14 / 7 / 13 / 4 / 2。
- **6/7 套 Default==Bomb==#81223**；第 7 套 `#60237` 是 Pod==Bomb==#81223，而 Default=#81992（IsPod=True 的单挂架）。**#81223 一身三职**：Bomb×7、Default×6、Pod×1。
- 宿主数：`#59051` 425（其中 gen 370）；`#60237` 43（无 gen）；`#74573` 7；`#74587` 4（gen 3）；`#75382` 7（gen 6）；`#75686` 2；`#76124` 1。7 套集合的 conn 宿主互不相交，合计 489。

### 3.4 共享与传播面

| 对象 | 被谁用 | 数量 / 备注 |
|---|---|---:|
| **TDepictionPylonSet #81223** | 7 个 multi（Bomb×7、Default×6、Pod×1） | 14 条入边 → 全部 **489** 单位可通过 conn 到达 |
| **TDepictionPylonSet #81224** | #59051.PodPylonSet | 425 单位；8 个火箭巢模板 |
| **TDepictionPylonSet #81992** | #60237.DefaultPylonSet | 43 单位（全部无 generator） |
| **TDepictionPylonSet #89863** | #74573.PodPylonSet | 7 单位 |
| **TDepictionPylonSet #89869** | #74587.PodPylonSet | 4 单位 |
| **TDepictionPylonSet #90332** | #75382.PodPylonSet | 7 单位 |
| **TDepictionPylonSet #90509** | #75686.PodPylonSet | 2 单位 |
| **TDepictionPylonSet #90749** | #76124.PodPylonSet | 1 单位 |
| 22 个 pylon TDepictionTemplate | 各自 1 个 set 的 Pylons[i] | 每模板入度 1；但随 set/multi 被整族共享（#81223 的 7 个模板 = 489 单位） |
| 共享 TDepictionPylonSelector **#102871** | 22 个 pylon 模板的 Selector | 入边 22，top=True |
| 共享 none descriptor **#94254** | 22 个 pylon 模板 + 828 个其它模板 | 入库 850；**不要改** |
| 共享 TAdditionalMaterialTags **#18565** | 22 个 high 描述符 + 11,992 个其它 | 入库 12,014；空对象，**不要改** |
| 22 个 high descriptor 与 22 个 mesh | 每个模板/描述符 1:1 | 22 个互异；改 mesh 仍要整链 clone |

- **所有 8 个 set 都是共享对象**：即便短边入度 1 的 `#90749`（1 单位），也应先 clone 再改——它会随所挂的 multi/切片影响整个一族。
- 传播面：`#81223 → 7 multi → 489 单位`；`#81224 → #59051 → 425 单位`；`#81992 → #60237 → 43 单位`。只改 `set` 而不是 clone，会波及整族。

### 3.5 可达单位

口径：TUniteAuSolDescriptor（全库 **2,204** 个）；路径 A：`Modules[...] TModuleSelector('MissileCarriageController') → Default → TMissileCarriageModuleDescriptor → Connoisseur → PylonSet → TMultiPylonSet → 三字段 → 本类`；路径 B：`Modules[...] TApparenceModelModuleDescriptor → Depiction → TTimelyReceiverFactoryCarrier → DepictionTemplate → SubDepictionGenerators[0] → TMissileCarriageSubDepictionGenerator.Pylons → TMultiPylonSet → 三字段 → 本类`。

| 路径 | 对象数 | 可达 TUniteAuSolDescriptor | 说明 |
|---|---:|---:|---|
| A：conn.PylonSet | 489 conn | **489** | conn ↔ unit 1:1；= 全库带 MissileCarriage 的全部 489 单位 |
| B：generator.Pylons | 382 generator | **389** | 389 个宿主模板；HAWK 8 家共享 #63625 → 382 对象 / 389 宿主 |
| 并集 | — | **489** | 路径 B 的 389 全在路径 A 的 489 内；无 generator 的 100 个宿主只走 A |

逐 set（conn 宿主 / gen 宿主 / 并集）：`81223 489/389/489`；`81224 425/370/425`；`81992 43/0/43`；`89863 7/7/7`；`89869 4/3/4`；`90332 7/6/7`；`90509 2/2/2`；`90749 1/1/1`。逐 set 宿主数相加 = 978 = 489 + 489。

- **划分关系**：`#81223` 覆盖全部 489（conn 路径）；其余 7 个 set 的 conn 宿主互不相交且正好划分 489：425 + 43 + 7 + 4 + 7 + 2 + 1 = 489。
- generator 路径少 100 个（489−389）：这 100 个 MissileCarriage 宿主都没有 `SubDepictionGenerators`（其中 #60237 的 43 个全在）。少的是路径 B，不是少单位。
- 其他相关数：`TMissileCarriageConnoisseur.PylonSet` 489/489 → 7 个 TMultiPylonSet；`TMissileCarriageSubDepictionGenerator.Pylons` 382/382 → 7 个；原版两处同对象（对象 382/382、宿主 389/389）。

### 3.6 6 个小集合的宿主清单（全量；#81224 / #81223 只给样本）

- **#81992（43，全部无 generator）**：Unit_BMP1P #18753、Unit_BpzV_Svatava #18851、Unit_CAN_LAV_TUA #18874、Unit_FV510_Warrior_MILAN #19014、Unit_FV712_Ferret_UK #19020、Unit_JAP_CloseArrow #19150、Unit_Jaguar_1 #19165、Unit_Jaguar_2 #19166、Unit_LAV_AT_US #19246、Unit_M1097_Avenger #19319、Unit_M113A1_Dragon #19344、Unit_M113A3_Super_Dragon_US #19355、Unit_M113_MILAN_ANZ #19363、Unit_M2A1_Bradley_IFV #19404、Unit_M2A3_Bradley_US #19405、Unit_M2_Bradley #19406、Unit_M3A1_Bradley_CFV #19415、Unit_M3A3_Bradley_US #19416、Unit_M3_Bradley #19417、Unit_NM_195 #19570、Unit_P4_Milan_2_FR #19610、Unit_Pvptjgb_1111 #19675、Unit_SPZ_BMP_2 #19825、Unit_Stormer_HMV_UK #19887、Unit_Wolverine_CAN #20167、Unit_ZLF_92 #20194、Unit_Combat_Boat #20262、Unit_Hatsuyuki #20265、Unit_Komar #20267、Unit_Kongo #20268、Unit_Lafayette #20271、Unit_Najin #20273、Unit_Nanuchka_III #20274、Unit_Oliver_Hazard_Perry #20275、Unit_Osa #20276、Unit_Pegasus #20279、Unit_Pohang #20280、Unit_Sovremenny #20285、Unit_Tarantul_III #20286、Unit_Type_051_Luda #20288、Unit_Type_053HT_Jianghu_III #20289、Unit_Type_21_Frigate #20291、Unit_Udaloy_II #20293。
- **#89863（7）**：Unit_A129_Mangusta_CBT_ITA #20298、Unit_AH64_Apache #20315、Unit_AH64D_Longbow #20316、Unit_AH64_Escort_NL #20317、Unit_AH64_NL #20318、Unit_Peten #20489、Unit_Rooivalk_SA #20495。
- **#89869（4）**：Unit_A129_Mangusta_ITA #20299、Unit_RFA_Tigre_UHT #20494、Unit_Tigre_HAD_FR #20515、Unit_Tigre_HAP_FR #20516。
- **#90332（7）**：Unit_HT40_NRZ_128 #20381、Unit_HT40_NRZ_57 #20382、Unit_KHS_MI_8TV #20389、Unit_KHS_MI_8TVK #20390、Unit_MI_8TVK_LSK #20465、Unit_MI_8TV_LSK #20466、Unit_MI_8_Gunship_NK #20471。
- **#90509（2）**：Unit_MD_500_Scout #20412、Unit_OH6D_JAP #20486。
- **#90749（1）**：Unit_MI_4AV #20450。
- **#81224（425）与 #81223（489）**：太大，样本见 JSON `host_lists`（#81224 前 20 个含 2K12 Kub #18634、9K35 Strela10 #18656、9K37 Buk #18657、BOV 1 POLO #18773、Berliet Exocet #18847…；#81223 全部 489 单位）。完整 43 条的 id/name 表也在 JSON 里。

### 3.7 TOPO

`n.top_objects`（全库 30,258 项）：

| 对象 | 在 TOPO |
|---|---:|
| TDepictionPylonSet（8 个） | **8/8** |
| TMultiPylonSet（7 个） | 7/7 |
| pylon TDepictionTemplate（22 个） | **0/22** |
| high TDepictionDescriptor（22 个） | **0/22** |
| none TDepictionDescriptor #94254 | 不在 |
| pylon TResourceMultiMaterialMesh（22 个） | **22/22** |
| TDepictionPylonSelector #102871 | **在**（1/1） |
| TAdditionalMaterialTags #18565 | 不在 |

- 原版规律：**set、multi、mesh、selector 在 TOPO；模板与 descriptor 不在**。`core.ndf_build.clone_object` 会把任何克隆对象一律加入 TOPO（对 conn 也是），所以 clone 模板/描述符后与原版会有 TOPO 差异；语义未证，见 §11 与 DPS-T08。
- 旧 `TMissileCarriageConnoisseur` 深档同样记录：conn 489/489 在 TOPO，而 module/WeaponInfo/generator/MissileInfo/TDepictionTemplate 0 在 TOPO；7 个 TMultiPylonSet、8 个 TDepictionPylonSet 全在。rd_mod 2026-12-08 日志提过 conn 克隆漏 TOPO 的怀疑（后来症状归因于编队数量，见该日志 L132）。

## 4. 引用关系（全库扫描，唯一来源）

| 方向 | 结果 |
|---|---|
| **入边（唯一）** | `TMultiPylonSet.DefaultPylonSet / PodPylonSet / BombPylonSet`：**21 条**（每字段 7 条；7 个源对象互异）。全库 126,019 对象所有字段递归扫描：**没有第二个类/字段**直接指向本类。 |
| 逐 set 入边 | #81223 **14**（Bomb 7、Default 6、Pod 1）；#81224 1（Pod #59051）；#81992 1（Default #60237）；#89863 1（Pod #74573）；#89869 1（Pod #74587）；#90332 1（Pod #75382）；#90509 1（Pod #75686）；#90749 1（Pod #76124）。8/8 被引用、0 未用。 |
| **出边** | 22 条 ObjectReference，全部 `Pylons[i]` → TDepictionTemplate（22 个互异）；没有其它对象引用字段（IsPod 是 Bool）。 |
| 模板契约（22 个） | 全部只有 `DepictionAlternatives + Selector`；alternatives 长度 22/22 = 2；SelectorId 顺序 22/22 = `[high, none]`；none 全 #94254；high 22 个互异；Selector 全 #102871。 |
| 下游链 | 模板 → `DepictionAlternatives[0]` → high TDepictionDescriptor（`SelectorId="high"` / `MeshDescriptor` / `AdditionalMaterialTags=#18565`）→ TResourceMultiMaterialMesh（`UsefulnessMask=81920` / `FileName`）；模板 → `Selector` → TDepictionPylonSelector #102871（4 字段）；模板 → `DepictionAlternatives[1]` → #94254。 |
| 间接上游 | `TMissileCarriageConnoisseur.PylonSet` 489 → 7 个 TMultiPylonSet；`TMissileCarriageSubDepictionGenerator.Pylons` 382 → 7 个；7 个 multi → 21 条 → 8 个本类。 |
| 字符串可定位性 | NDF STRG 中与 pylon/pod 相关、且为挂架网格的 **22 条资源路径**正好是 22 个 mesh 的 FileName（另有 1 条 `12_7_mm_pod_HMP_helico_x2.png` UI 贴图）。没有名为 Pylone/IsPod 的 NDF 对象或额外状态表。 |

**模板链路全值示例**（A-10 的第一个模板）：`TDepictionTemplate #94154 {DepictionAlternatives:[#102870, #94254], Selector:#102871}`；`#102870 {SelectorId:"high", MeshDescriptor:#108484, AdditionalMaterialTags:#18565}`；`#108484 TResourceMultiMaterialMesh {UsefulnessMask:81920, FileName:"GameData:/Assets/3D/Units/Ammo/Pylones/Pylone_1.Ase2NdfBin"}`；`#94254 {SelectorId:"none", RequireOthersSkeleton:True}`；`#102871 TDepictionPylonSelector {HighLimit:20000.0, HighLimitFar:60000.0, Camera:TRAN[3] DefaultWorld, CameraMoverManagerModernWarfare:TRAN[93] CommonTexture_MotherCountryFlag_RFA}`；`#18565 TAdditionalMaterialTags {}`（空）。

## 5. 典型样本（逐跳核对）

### 5.1 A-10A THUNDERBOLT II #20557（#59051 → Default/Bomb #81223 + Pod #81224）

- MissileCarriage：selector **#32307** → module **#45204**（ControllerName `MissileCarriageController`）→ conn **#56845** → `PylonSet = #59051`；`WeaponInfos = [#77150 {WeaponIndex:2, MissileType:2, Count:6}]`（无 MountingType）。
- ApparenceModel：module **#32299** → Depiction **#45196** → 主模板 **#56838** → SubDepictionGenerators[0] → generator **#77138**（`Pylons=#59051`，`MissileCarriageConnoisseur=#56845`）。
- `#59051` → DefaultPylonSet **#81223**（7 模板：94154–94160 → Pylone_1..7）；PodPylonSet **#81224**（8 模板：94161–94168 → Pylone_Roquettes_4/7/14/16、Matra_Type_155mm_x18、Pylone_Roquettes_19/20/32）；BombPylonSet **#81223**。
- 完整链：`20557 → 45204 → 56845 → 59051 → 81223 → 94154 → 102870 → 108484 → Pylone_1.Ase2NdfBin`；或 `… → 81223 → 94154 → 102871`、`… → 94154 → 94254`。

### 5.2 AH-64 Apache #20315（#74573 → Pod #89863 → Pod_Apache）

- conn **#55743**（selector #30956 → module #43855）；`PylonSet=#74573`；WeaponInfos：**#74775** {W2, M2, Count 38, **MountingType 1**}、**#74776** {W3, M2, Count 8}。
- 主模板 **#55739** → generator **#74768**（`Pylons=#74573`，conn 回指 #55743）；app module #30953 → carrier #43852。
- `#74573` → Default #81223、**Pod #89863**（IsPod=True；模板 **#100195** → high **#106223** → mesh **#109393** → `GameData:/Assets/3D/Units/US/Helicos/AH-64A_Apache/Pod_Apache.Ase2NdfBin`）、Bomb #81223。
- 7 个宿主：AH-64 Apache #20315、AH-64D Longbow #20316、AH-64 Escort NL #20317、AH-64 NL #20318、A129 Mangusta CBT ITA #20298、Peten #20489、Rooivalk SA #20495。它们都同时可达 #81223（Default/Bomb）与 #89863（Pod）。

### 5.3 BMP1P #18753（#60237 → Default #81992，IsPod=True 单 Pylone_ATGM；无 generator）

- MissileCarriage：selector **#21726** → module **#35227** → conn **#47947**；`PylonSet=#60237`；`WeaponInfos=[#60236 {W1, M2, C4}]`。
- ApparenceModel：module **#21724** → carrier **#35225** → 主模板 **#47945**；**没有 SubDepictionGenerators**（100 个无 generator 宿主之一）。
- `#60237`：DefaultPylonSet **#81992**（IsPod=True；Pylons=[**94840**] → high **#103439** → mesh **#108797** → `Pylone_ATGM.Ase2NdfBin`）；PodPylonSet **#81223**；BombPylonSet **#81223**。
- `#81992` 被 43 个无 generator 宿主用（BMP1P、Bradley 家族、LAV-AT、M1097 Avenger、M113 系列、Stormer、Wolverine、Osa、Kongo、Udaloy II 等，完整表见 §3.6）。

### 5.4 Tigre UHT #20494（#74587 → Pod #89869：Pod_2 在前）

- conn **#56546**（selector #31957 → module #44854）；`PylonSet=#74587`；WeaponInfos #76518 {W1,M1,C4}、#76519 {W2,M2,C22,**MT1**}、#76520 {W3,M2,C4}。
- 主模板 **#56542** → generator **#76512**（Pylons #74587）；app module #31953 → carrier #44850。
- `#74587` → Pod **#89869**（IsPod=True）→ Pylons[0] **#100199** (high 106226 → mesh 109395 → `Tigre_Rocket_Pod_2.Ase2NdfBin`)、Pylons[1] **#100200** (high 106227 → mesh 109396 → `Tigre_Rocket_Pod_1.Ase2NdfBin`)；4 个宿主：Tigre UHT #20494、Tigre HAD FR #20515、Tigre HAP FR #20516、A129 Mangusta ITA #20299。

### 5.5 小集合代表

- **Mi-4AV #20450**：conn #56363（selector #31728 → module #44625）→ `#76124` → Pod **#90749**（1 模板 **#100574** → high #106524 → mesh #109622 → `Pod_MI4.Ase2NdfBin`）；主 #56359 → generator #76117。唯一宿主就是自己。
- **Mi-8 族 #90332（7 宿主）**：模板 #100377 → `Pod_MI8.Ase2NdfBin`；**MD500/OH6D #90509（2 宿主）**：模板 #100451 → `Pod_MD_500.Ase2NdfBin`。
- **通用火箭巢 #81224（8 模板）** 的宿主是 425 个使用 #59051 的单位（A-10、2K12 Kub、大量固定翼/直升机）。

## 6. 与相邻类的关系（点名回答）

- **`TMultiPylonSet`（7）**：本类唯一的直接上级。3 个字段 → 本类；全部 top；Default/Pod/Bomb 全部 7×3 填满；`Default==Bomb` 6/7 套；#60237 是唯一 `Default=#81992、Pod=Bomb=#81223`。它自身入边 871 = 489 conn + 382 generator。**改本类前必须连它一起 clone**；其字段语义/子集选择未证（见 TMultiPylonSet 深档，如已交）。
- **`TDepictionTemplate`（22/5,175）**：本类出边的唯一目标；22 个模板全是 Pylon 族（Selector=#102871 的 22 个恰是本类这 22 个），全部 2 档 `[high,none]`、无 Operators/Actions/Constants/SubDepictions。`DepictionAlternatives` 的 `[high,none]` 顺序与 `SelectorId` 是模板属性，不是本类属性。
- **`TDepictionPylonSelector #102871`（1）**：本类不直接指向它；经 22 个模板的 `Selector` 指向它。4 字段：`HighLimit 20000.0、HighLimitFar 60000.0、Camera TRAN[3] DefaultWorld、CameraMoverManagerModernWarfare TRAN[93] CommonTexture_MotherCountryFlag_RFA`；**无 PhysicalProperty**、无 Key；top=True；入边 22 全来自本类模板。与 `TDepictionMissileSelector` 的两阈值/相机同值，但后者有 PP（tourelle{W}_missile_{M} 等），不要互换。
- **`TDepictionDescriptor` / `TResourceMultiMaterialMesh` / `TAdditionalMaterialTags`**：high 22 个互异（3 字段 SelectorId/MeshDescriptor/AdditionalMaterialTags=#18565），none 共享 #94254（2 字段，RequireOthersSkeleton=True），mesh 22 个互异（2 字段，UsefulnessMask=81920，FileName 22 个互异）。含 Pylon 在内的整条链在 WRG-Patcher 里算 render 路由（`RenderRules.h` L223–237）与 CopySafe（`GraphEquivalence.h` L74–100）。
- **`TMissileCarriageConnoisseur.PylonSet`（489/489）**：→ TMultiPylonSet，不直接指本类；7 个 multi 共享。**`TMissileCarriageSubDepictionGenerator.Pylons`（382/382）**：同样 → TMultiPylonSet，原版与 conn.PylonSet 同对象（对象 382/382、宿主 389/389）。两者是“是否/哪套挂架集被选中”的上层入口；本类只提供其中三套子集的内容。
- **`TMissileCarriageWeaponInfo.MountingType`**：仅 174/711 写出（1:81、2:93、缺省 537）。社区 Steam 说“Determines which pylons should be used. null=anywhere, 1=Rocket Pods, 2=Air to Ground”；数据上 1 全是火箭巢、2 全是炸弹。本类看不到该字段；它若选子集，是经 TMultiPylonSet 的 Default/Pod/Bomb 间接选到本类——未实测（DPS-T03）。
- **`TMissileCarriageModuleDescriptor`（489）/ `TMissileCarriageSubDepictionMissileInfo`（1,824）**：逐枚导弹链走 `TDepictionTemplate → TDepictionMissileSelector(PhysicalProperty=tourelle{W}_missile_{M})`，与本类无关；本类是挂架/火箭巢外形，不是逐枚弹体。**不要**给本类模板的 selector 加 PhysicalProperty。
- **`TUniteAuSolDescriptor`**：489 个宿主；`Unit_T34_85M #19914` 没有 MissileCarriage、没有 generator、不在宿主集合。T-34 只有 MainApparence，链上无本类。

## 7. 共享 / 修改前必须克隆的清单

| 对象 / 数量 | 直接入边 / 传播面 | 备注 |
|---|---:|---|
| **TDepictionPylonSet #81223** | 14 入边 → 7 multi → **489 单位** | 通用 Default/Bomb；无 IsPod；7 个 Pylone_1..7 |
| **TDepictionPylonSet #81224** | 1 → #59051 → **425 单位** | 通用 Pod；8 个火箭巢模板；IsPod=True |
| **TDepictionPylonSet #81992** | 1 → #60237 → **43 单位** | 唯一 Default=IsPod=True；Pylone_ATGM；全部无 generator |
| **#89863 / #89869 / #90332 / #90509 / #90749** | 1 each → 7 / 4 / 7 / 2 / 1 单位 | 各机型 Pod；IsPod=True |
| **7 个 TMultiPylonSet** | 入边 871 | 全部共享；#59051 被 425 单位 + 363 gen；#60237 43 conn |
| **22 个 pylon TDepictionTemplate** | 每个 1 入边；随 set 共享 | 22 个互异；clone 时整条链一起（template→high descriptor→mesh） |
| **22 个 high TDepictionDescriptor / 22 个 TResourceMultiMaterialMesh** | 1:1，各 1 入边 | mesh 22/22 在 TOPO；FileName 22 个互异 |
| **TDepictionPylonSelector #102871** | 22 个模板 | 全库唯一；top；改阈值先 clone |
| **TDepictionDescriptor #94254（none）** | 850（22 ours + 828 other index 3） | 全库共享；**不要改** |
| **TAdditionalMaterialTags #18565** | 12,014 | 空对象、全库共享；不要改 |
| **conn / generator 侧**：489 conn、382 gen | 同对象 | 改子集要同步 `conn.PylonSet` 与 `generator.Pylons`；仅改一侧行为未测 |
| 7 家 HAWK 共享 **generator #63625** | 8 个宿主 | 改挂架时若涉及 `#59051`，这 8 家的 generator 是共享的 |

- **克隆范围**：只换一个 pylon mesh → clone `TDepictionPylonSet` + 该 `TDepictionTemplate` + high `TDepictionDescriptor` + `TResourceMultiMaterialMesh`；若该 set 是共享 multi 的一部分，再 clone `TMultiPylonSet`（以及需要对单单位生效时的 conn/generator 链）。**不要**只 clone template/只改消息描述符/只改 FileName —— #81223 的 7 个模板被 489 单位共享。
- 只改 IsPod → 至少 clone set + multi（以及上述传播链）。
- 验收时检查：8 个 set 全在 TOPO、clone 的 set 也在 TOPO（如照原版）；22 个模板/descriptor 原版不在 TOPO；22 个 mesh 在 TOPO；#102871 在 TOPO。

## 8. 怎么用 / 怎么改

1. **定位**：不要在 `unit.Modules` 直接找本类。
   - 路径 A：`unit → Modules['MissileCarriage'] → TModuleSelector（ControllerName='MissileCarriageController'） → Default → TMissileCarriageModuleDescriptor → Connoisseur → PylonSet → TMultiPylonSet → Default/Pod/Bomb → 本类`。
   - 路径 B：`unit → Modules['ApparenceModel'] → TApparenceModelModuleDescriptor → Depiction → TTimelyReceiverFactoryCarrier → DepictionTemplate（主模板） → SubDepictionGenerators[0] → TMissileCarriageSubDepictionGenerator → Pylons → 同一个 TMultiPylonSet → 本类`。
   - A-10 #20557：A 是 `32307→45204→56845`，B 是 `32299→45196→56838→77138`，都指 `#59051`。AH-64 #20315：`55743` / `74768` → `#74573`。BMP1P #18753：`47947` → `#60237`（无 generator）。T-34 三型号无。
2. **选供体**：通用 Default/Bomb 挂架用 `#81223`（7 个 `Pylone_1..7`）；通用火箭巢用 `#81224`（8 个：Roquettes_4/7/14/16/19/20/32 + Matra_Type_155mm_x18）；机型 Pod 按平台选（AH-64 → #89863；Tigre → #89869；Mi-8 → #90332；MD500/OH6D → #90509；Mi-4AV → #90749）；单管 ATGM → #81992。克隆哪个 set 就同时 clone 它的 multi 的相应字段。
3. **只换网格（不动结构）**：clone `TDepictionPylonSet` → 目标 `TDepictionTemplate` → high `TDepictionDescriptor` → `TResourceMultiMaterialMesh`；只改克隆 mesh 的 `FileName`（保留 `UsefulnessMask=81920`）；模板保持 `DepictionAlternatives` 2 项 `[high,none]`、none 仍指 `#94254`、`Selector` 仍 `#102871`、`AdditionalMaterialTags=#18565`；把克隆模板放进克隆 set 的 Pylons 对应位置。22 个模板 ↔ 22 个 high descriptor ↔ 22 个 mesh 是 1:1，不要共用原版后原地改。
4. **改列表/增删模板**：先 clone set 与 multi；clone 或新建 `TDepictionTemplate`（原版 22 个互异，每模板入度 1）；按原列表顺序插入/替换（`#89869` 是 Pod_2→Pod_1；`#81224` 第 4 项是 Matra；不要按字母序重排）。`Pylons` 为空/重复/缺项的原版样本为 0，边界实验见 DPS-T05。
5. **IsPod**：照供体最稳——通用挂架 `#81223` 不写；Pod/Pylone_ATGM 集写 `True`；原版没有 `False`。要改语义先 clone。不要把 IsPod 当槽位；不要在 `#60237` 上把 Default 的 `#81992` 和 Pod 的 `#81223` “互换修正”。
6. **同步宿主和上层**（改子集时）：把 `TMultiPylonSet` 的 Default/Pod/Bomb 指向新 set（multi 本身也要 clone 若不只影响一单位）；把 `TMissileCarriageConnoisseur.PylonSet` 与 `TMissileCarriageSubDepictionGenerator.Pylons` **同时**指到新 multi（原版同对象）。只影响一个单位时，继续 clone `module → conn → generator` 及其 WeaponInfo/MissileInfo/主模板（按 TMissileCarriage* 深档；HAWK 共享 #63625 不要原地改）。
7. **TOPO**：原版 8 set 在 TOPO、22 模板/22 high desc/#94254 不在、22 mesh 在、#102871 在。用 `core.ndf_build.clone_object` 会一律给克隆对象加 TOPO；若要与原版状态一致，克隆后手工调 TOPO（或做 DPS-T08 确认差异无影响）。
8. **验证清单**：① 每个 Pylons 元素是 TDepictionTemplate，模板恰 2 字段 `[DepictionAlternatives, Selector]`；② alternatives 长度 2、顺序 `[high,none]`、none `#94254`；③ Selector 是 `#102871`（不是 TDepictionMissileSelector）；④ 22 个 mesh 的 `UsefulnessMask=81920`、FileName 有效；⑤ 未原地改共享（8 set、7 multi、22 模板、#102871、#94254、#18565、22 mesh）；⑥ `conn.PylonSet == gen.Pylons`；⑦ set 在 TOPO；⑧ 重启/读回后入边与引用计数与 §4 一致。

## 9. 坑（按踩中概率）

1. **把本类当 TMultiPylonSet**：DefaultPylonSet / PodPylonSet / BombPylonSet 不在本类声明里（严格 schema，越界 0 次是原版硬规则）。本类只有 `Pylons`、`IsPod`。
2. **把 `Pylons` 当单个 ObjectReference→TMultiPylonSet**：那是 `TMissileCarriageSubDepictionGenerator.Pylons`（prop 1073）。本类 Pylons（prop 1230）是 `List<ObjectReference → TDepictionTemplate>`（8/8）；元素不是 set、不是 mesh、不是路径字符串。
3. **原地改共享 set**：#81223 被 7 个 multi / 14 入边 / 全部 489 单位使用；#81224 425 单位；#81992 43；#89863 7；#89869 4；#90332 7；#90509 2；#90749 1。8/8 共享，要改先 clone。
4. **只 clone 模板/直接改 mesh**：22 个模板虽然入度 1，但属于被 7 个 multi / 489 单位共享的 set；改网格必须同时 clone set→template→high descriptor→mesh（以及 multi/上层若只影响一个单位）。
5. **忘了同步 `TMultiPylonSet` 与两个入口**：conn.PylonSet 与 generator.Pylons 原版 382/382 同对象（389/389 宿主）；改子集要同时改，否则不知道以哪边为准（SDG-T3 未测）。
6. **把 IsPod 当槽位选择器**：7 个 True 里 6 个是 Pod 槽，但 `#81992`(True) 是 `#60237.DefaultPylonSet`，`#60237.PodPylonSet` 是无 IsPod 的 `#81223`。不要按 IsPod 推断槽位、不要“修正”#60237。
7. **把未写 IsPod 当 False**：没有 False 实例；`#81223` 是缺省。缺省/False/True 的区别未测（DPS-T01/T02）。
8. **以为 8 个 set 与 Default/Pod/Bomb 一一对应**：7 个 multi 的 21 条边只落在 8 个 set 上，每个 multi 的 3 个字段只用到 2 个不同的 set；6/7 的 Default==Bomb==#81223；#60237 是 Pod==Bomb==#81223；#81223 同时是 7 个 Bomb、6 个 Default、1 个 Pod。
9. **把 `Pylons` 长度当挂点/硬点数**：长度 7/8 的列表可能只是「挂架/火箭巢外形候选」（`Pylone_1..7`、`Pylone_Roquettes_4..32`、`Matra_x18`）；全部同时显示、按索引取、按 Count（4/7/14/16/19/20/32 与弹量）选尚无证据。不要把它当 7 个硬点数组。
10. **按名字排序/重排 `Pylons`**：`#89869` 是 `[Pod_2, Pod_1]`（反文件名序）；`#81224` 的 `Matra_Type_155mm_x18` 在索引 4。顺序作用未证，照原顺序。
11. **在 unit.Modules / TMissileCarriageModuleDescriptor 直接找本类**：本类在 4 跳外（module→conn→PylonSet→multi→本类）；本类也不直接指 selector/descriptor/mesh。
12. **去 T-34 找**：T-34 三型号均无 MissileCarriage（#19914 的 25 个 Modules 键无此键）、无 generator。用 A-10 #20557、AH-64 #20315、BMP1P #18753、Tigre UHT #20494、Mi-4AV #20450。
13. **混淆属性顺序**：声明表 `Pylons→IsPod`；7 个带 IsPod 的实例（以及 J-20/KJ2000 WSD 的 PodPylonSet）实际是 `IsPod→Pylons`。按原实例照抄。
14. **误信旧 `units_using=550`**：旧 bigmek 对 TDepictionPylonSet / TMultiPylonSet 都写 550；本轮全库重算为 489 个 TUniteAuSolDescriptor（conn 路径）；550 口径未追。
15. **只看到 Pylons 8/8 就以为两属性都全填**：IsPod 只有 7/8（fill 0.875）；schema 的 samples 只有 `True` 一项，不是完整分布。
16. **改 mesh 时忘了 `UsefulnessMask`**：22/22 都是 `{UsefulnessMask:81920, FileName}`；只改 FileName，保留 81920。
17. **换错 Selector 族**：22/22 用的是唯一 TDepictionPylonSelector #102871（4 字段、无 PhysicalProperty）；TDepictionMissileSelector 有 PhysicalProperty，别互换；pylon 模板都是 2 档 high/none 的合同。
18. **改共享 none `#94254`**：它不是空对象（`{SelectorId:'none', RequireOthersSkeleton:True}`），全库入边 850（828+22）；改了会波及别的族。新模板照抄或 clone。
19. **改共享 `TAdditionalMaterialTags #18565`**：空对象但被 12,014 个描述符用；要改只能 clone。
20. **TOPO 状态抄错**：set 8/8、mesh 22/22、#102871 在；模板 0/22、high desc 0/22、#94254 不在。`core.ndf_build.clone_object` 会把克隆对象一律加 TOPO（模板/描述符会多出 top 位），语义未证，先做 DPS-T08 或手动还原。
21. **只改 `#81992` / 把 #60237 的 Default 改指 #81223**：43 个无 generator 的宿主只有 conn.PylonSet 可达；Default=#81992(IsPod=True) 是原版数据，别“修”掉它们唯一的 ATGM 挂架集。
22. **空/重复/缺 Pylons**：原版 0 个空列表、0 个重复项；22 个互异、Pylons 必填。边界行为未测（DPS-T05）。
23. **以为 22 个模板各自独立**：22 个模板由 8 个 set 编排，set 被 7 个 multi 复用；改 #81223 会波及全部 489 单位、改 #81224 会波及 425。

## 10. 实验规格（全部 `not_run`；由 lead 统一通道执行，本轮不启动游戏）

| id | 变量 / 做法 | 预期 / 判读 |
|---|---|---|
| **DPS-T01** | clone AH-64 共享链（#74573→#89863）使只影响 1 家：clone #89863 的 IsPod，A True→False；B 删 IsPod；C 原样 True。接回克隆 multi 的 PodPylonSet（并同步 conn.PylonSet / gen.Pylons）。兵工廠 + 对局看 AH-64 W2 火箭巢（#74775，MT1，Count38）的 Pod_Apache 外形。 | A/B 与 C 有差 → IsPod 是有效渲染开关；全同 → 对该显示无作用；B 是否等于 A 可判缺省是否=False。 |
| **DPS-T02** | 在无 IsPod 的 #81223 上：clone A-10 链（#59051→#81223；conn/gen 同克隆）；A 原样缺省；B 加 IsPod=False；C 加 IsPod=True。兵工廠看 Default/Bomb 的 7 个 Pylone_1..7。 | A=B≠C → 缺省=False 且 IsPod 对普通挂架有可见作用；A≠B → 缺省≠False；全同 → 无可见作用。 |
| **DPS-T03** | MountingType → 子集：clone AH-64 #20315 链（#74573）；只改 #74775.MountingType：A 1→2；B 1→删；C 原样 1。看 W2 火箭巢是否从 Pod_Apache(#89863) 切到 Pylone_1..7(#81223)。 | 切换 → MountingType 决定子集（1→Pod）；不切 → 另有决定源（引擎自选/MissileType/WeaponIndex）。也判 Steam 的 1=Rocket Pods、2=Air to Ground。 |
| **DPS-T04** | Pylons 列表是候选还是全渲染：clone A-10 链（#59051→#81223）；A 克隆 set.Pylons 只留 [94154]（Pylone_1）；B 只留 [94160]（Pylone_7）；C 反序 7 项。兵工廠近景看 A-10 挂架与 6 枚 Maverick（#77150 Count6）周围网格。 | A/B 看出不同挂架 → 按项/索引取用；改项数/顺序外观变 → 候选/索引；全同 → 列表不是逐项渲染或按固定索引。 |
| **DPS-T05** | 列表边界：clone A-10 链；A Pylons=[]；B 删除 Pylons 字段；C Pylons=[94154,94154] 重复；D 加一项不存在的 999999。看兵工廠/对局是否报错、缺挂架、重复渲染。 | 空/缺字段是回退默认、消失、报错还是崩溃；重复项是否画两次或被忽略；悬空引用如何处理。原版 0 样本。 |
| **DPS-T06** | 只换一个模板的网格：clone A-10 链 + 模板 #94154→high #102870→mesh #108484；把克隆 mesh FileName 指向另一个已有资源（如 Pylone_7.Ase2NdfBin 或 Pod_Apache）；克隆 set 的 Pylons[0] 指克隆模板，接回 conn/gen。 | 若该模板被渲染，能见原 Pylone_1 的位置/样被替换；不变 → 该索引模板在当前配置没用到（与 DPS-T04 合读）。 |
| **DPS-T07** | #102871 的阈值：clone A-10 链 + 模板 #94154 + clone #102871；A High=0/Far=0；B High=5000/Far=10000；C 只改 High=5000；D 原样 20000/60000。兵工廠用不同镜头距离看挂架何时消失。 | 距离相关 → 两阈值是 pylon 的 high/none 距离阈值（与 TDepictionMissileSelector 同族但无 PP）；全不变 → 该 selector 不用于距离。单位/边界仍未知。 |
| **DPS-T08** | TOPO：clone A-10 链（#59051→#81223→template/high desc/mesh）；A 用 core.ndf_build.clone_object（全部新对象进 TOPO）；B 手工把克隆模板/描述符移出 TOPO 以匹配原版（set、mesh、selector 留）；C 把克隆的 set 移出 TOPO。接回克隆 conn/gen，看外观与日志。 | A 正常 B 异常 → 克隆模板须在 TOPO（原版状态不是必需）；C 失效 → set 的 TOPO 必要。TOPO 语义未证。 |
| **DPS-T09** | #60237 的反直觉映射：clone BMP1P #18753 链（#60237：Default #81992 / Pod #81223 / Bomb #81223；无 gen）；A 把 #81992 的 IsPod True→删；B 把 #60237.DefaultPylonSet 改指 #81223；C 原样。看 BMP1P 的 Pylone_ATGM / 导弹外形（#60236 W1/M2/C4）。 | A 变 → IsPod=True 对 Default 也生效；B 变 → Default 槽决定默认挂架；不变 → 由更上层决定。也答 43 个无 gen 宿主靠什么显示。 |
| **DPS-T10** | 多模板 Pod 列表的顺序/取用：clone Tigre UHT #20494 链（#74587→Pod #89869 = [100199 Pod_2, 100200 Pod_1]）；A 反序；B 只留 Pod_1；C 只留 Pod_2；D 原样。看 W2/M1 火箭巢（#76519，Count22，MT1）外形。 | A 变 → 顺序有语义（左右/数量）；B/C 变 → 引擎按某项选（与 Count22 相关？）；全同 → 候选/同时显示。 |
| **DPS-T11** | 共享传播面复核（实验副本）：A 只 clone A-10 的 multi/set，但引用原版模板 #94154，原地改原版 high descriptor #102870 的 MeshDescriptor（只换描述符中的 mesh）→ 看 489 个用 #81223 的单位是否一起变；B 模板/描述符/mesh 一并克隆。 | A 波及全部引用者（证明须深克隆）；B 只影响 A-10。验证传播路径。 |

## 11. 未决问题（open_questions，见 JSON 全 17 条）

1. **`IsPod` 精确语义**：pod 型外形的渲染提示，还是显示/隐藏/材质/锚点开关，或根本被忽略？为何 7/8 为 True、唯一无 IsPod 的 #81223 是通用集？缺省是否等于 False？（DPS-T01/T02）
2. **`Pylons` 列表如何被消费**：7 个 `Pylone_1..7` 是 7 个挂点还是 1–7 枚的数量变体？`Pylone_Roquettes_4/7/14/16/19/20/32` / `Matra_x18` 是否按 Count 选？全部同时渲染还是按索引/条件取一个？顺序有语义吗？（DPS-T04/T06/T10）
3. **Default/Pod/Bomb 由什么选择**：WeaponInfo.MountingType？MissileType？缺省回退？#60237 的 Default=IsPod=True（#81992）、Pod/Bomb=无 IsPod（#81223）是特例还是映射另有所指？（DPS-T03/T09；MC-T3/SDG-T4）
4. **为什么 #60237 的 43 个无 generator 宿主**（BMP1P、Bradley 家族、LAV-AT、Stormer、Wolverine、Osa、Kongo、Udaloy II 等）只有 conn.PylonSet、没有 generator，Default 是单模板 IsPod=True 的 Pylone_ATGM？它们的可见弹/挂架到底走哪条路径？
5. **运行期触发**：pylon 模板的 Selector #102871 没有 PhysicalProperty（不像 TDepictionMissileSelector 的 tourelle{W}_missile_{M}）；HighLimit/Far 是否只按相机距离选 high/none？发射完/部分挂载/切武器后挂架如何显隐？
6. **#102871 的 20000/60000 是真实距离阈值还是默认拷贝**？pylon 只有 22 模板共用一个 selector，没有逐族差异；单位/边界/是否 Far>High 未测（DPS-T07）。
7. **TOPO 语义与克隆规则**：set/mesh/selector 在 top、template/descriptor 不在；TOPO 是资源登记还是生命周期需要？clone_object 给模板/desc 自动加 top 有害吗？（DPS-T08）
8. **为什么 22 个模板全用 #102871、none 全用 #94254、AdditionalMaterialTags 全用 #18565**：只是省对象，还是契约？换成独立同构对象会否工作？
9. **声明顺序 Pylons→IsPod vs 实例存储 IsPod→Pylons**：是序列化惯例还是必须？引擎按名/ID 查找应该无关，但未测。
10. **旧 `units_using=550` 从哪来**？本轮 489（conn 路径）；差 61 是含 generator-only 路径、别的单位类型还是历史口径？未追。
11. **为什么只有 7 multi / 8 set / 22 模板**：是设计把挂架集当枚举，还是 22 个外观只能覆盖 7 个族？能否给新单位照抄一个 multi？
12. **Pylons 空列表、缺省、重复项、悬空引用、IsPod 显式 False 是否合法**（原版均无样本，DPS-T02/T05）。
13. **`TAdditionalMaterialTags #18565` 是空对象、12,014 入边全部来 TDepictionDescriptor.AdditionalMaterialTags**：删掉该字段或换空 tags 是否等价？pod 是否需要额外材质标签？
14. **资源侧**：仓库无 `.Ase2NdfBin` 实体（rd_mod 只有 metadata；model_probe 报 pylone_1 / pylone_atgm 无法导出），无法验证 Pylone_1..7 与 Roquettes_N 的几何差别、骨架锚点/硬点绑定与自定义模型约定。
15. **共享对象的运行期安全性**：8 set + 7 multi 是全局共享；若引擎为 pylon 外观存逐实例状态（挂载/发射数/左右），共享为何不出错？若纯只读渲染，风险只剩“改一处全族同变”。
16. **缺省 MountingType 的 537 条 WeaponInfo 与三子集怎么对应**：本类只看到 set；选择逻辑在 TMultiPylonSet/引擎侧（若 TMultiPylonSet 深档已答，以那档为准）。
17. **外观改动是否纯 render**：所有引用都在 render 子图（WRG-Patcher 也列为 render/CopySafe），本类无 WeaponManager/炮塔/弹药引用；理论上不改伤害/射速/射程，但未实机回放确认。

## 12. 证据与来源

**本轮只读重算**（`data/ndf/everything.ndfbin`；126,019 对象 / 375 类；`core/ndf_explore.Model`；`%TEMP%` 脚本 `pylonset_explore.py` / `pylonset_detail.py` / `pylonset_summary.py` / `pylonset_hosts.py` / `pylonset_stats2.py` / `pylonset_stats3.py`）：

- 8 个实例，class_id=208；声明属性恰 2 个（PROP 1230 Pylons、1231 IsPod；声明顺序 Pylons→IsPod）；Pylons 8/8（List，fill 1.0），IsPod 7/8（Bool，fill 0.875）；schema_reference 一致。
- id：81223、81224、81992、89863、89869、90332、90509、90749；8/8 top=True。Pylons 长度 7、8、1、1、2、1、1、1（1×5、2×1、7×1、8×1）；22 项 = 22 个互异 TDepictionTemplate；7 个带 IsPod 的实例存储 `[IsPod, Pylons]`（全 True），#81223 仅 `[Pylons]`（缺省）；False 0 个。
- 出边：22 条全为 Pylons[i] → TDepictionTemplate（22 互异，每模板入度 1）；其它 ObjectReference 出边 0。
- 入边：126,019 对象全字段递归扫描，21 条全来自 TMultiPylonSet 的 3 字段（Default 7 / Pod 7 / Bomb 7；7 个源对象）；8/8 被用、0 未用。逐 set：81223 14（Bomb 7 / Default 6 / Pod 1），81224 1（Pod），81992 1（Default），89863/89869/90332/90509/90749 各 1（Pod）。
- 模板契约：22/22 只有 [DepictionAlternatives, Selector]；alternatives 长度 2、顺序 [high,none]；none 22/22 → #94254；high 22 互异；Selector 22/22 → #102871。high 描述符 22 互异：102870、102872–102885、103439、106223、106226–106227、106373、106431、106524；mesh 22 互异：108484–108498、108797、109393、109395–109396、109489、109542、109622；mesh 全是 `{UsefulnessMask:81920, FileName}`，FileName 22 互异。
- 共享：none #94254 入边 850 = 828（其它模板 `DepictionAlternatives[3]`）+ 22（本类模板 `DepictionAlternatives[1]`）；#18565 空对象，入边 12,014；#102871 入边 22，top=True，4 字段 HighLimit 20000.0 / HighLimitFar 60000.0 / Camera TRAN[3] DefaultWorld / CameraMoverManagerModernWarfare TRAN[93] CommonTexture_MotherCountryFlag_RFA。
- 7 个 TMultiPylonSet（全 top、全 3 字段）：59051 {D 81223,P 81224,B 81223}；60237 {D 81992,P 81223,B 81223}；74573 {81223,89863,81223}；74587 {81223,89869,81223}；75382 {81223,90332,81223}；75686 {81223,90509,81223}；76124 {81223,90749,81223}。入边 871=489 conn+382 gen；逐目标 788、43、14、7、13、4、2。6/7 的 Default==Bomb==#81223；#60237 是唯一例外。
- 可达：conn 489 conn → 489 单位；generator 382 对象 → 389 宿主；并集 489。逐 set（conn/gen/union）：81223 489/389/489；81224 425/370/425；81992 43/0/43；89863 7/7/7；89869 4/3/4；90332 7/6/7；90509 2/2/2；90749 1/1/1。其余 7 个 set 的 conn 宿主互不相交、合计 489；逐 set 宿主数相加 978=489+489。
- 样本逐跳：A-10 #20557 = conn #56845 / gen #77138 → #59051 → #81223/#81224；AH-64 #20315 = conn #55743 / gen #74768 → #74573 → Pod #89863 → #100195 → #106223 → #109393 → Pod_Apache；BMP1P #18753 = conn #47947 → #60237 → Default #81992 → #94840 → #103439 → #108797 → Pylone_ATGM（无 gen）；Tigre UHT #20494 = conn #56546 / gen #76512 → #74587 → Pod #89869 → #100199 Pod_2 / #100200 Pod_1；Mi-4AV #20450 = conn #56363 / gen #76117 → #76124 → Pod #90749 → #100574 → #106524 → #109622 → Pod_MI4。
- T-34 三型号（19913、19914、19915）都不在 489 宿主；#19914 的 25 个 Modules 键无 MissileCarriage。
- TOPO：本类 8/8；模板 0/22；high desc 0/22；#94254 不在；mesh 22/22；#102871 在；#18565 不在。
- 字符串：STRG 中 22 条与挂架网格对应的 pylon/pod 资源路径正好是 22 个 FileName（另有 1 条 12_7_mm_pod_HMP_helico_x2.png UI 贴图）；没有同名 NDF 对象或状态。

**相关深档 / 文档**：[TMissileCarriageConnoisseur.md](TMissileCarriageConnoisseur.md)（PylonSet → 7 个 multi、8 个 set、489 conn、TOPO）；[TMissileCarriageSubDepictionGenerator.md](TMissileCarriageSubDepictionGenerator.md)（Pylons==conn.PylonSet、382 gen/389 宿主、22 模板）；[TDepictionMissileSelector.md](TDepictionMissileSelector.md) §6（#102871 4 字段/22 模板/无 PP）；[TDepictionTemplate.md](TDepictionTemplate.md)；[TDepictionDescriptor.md](TDepictionDescriptor.md)；[TMissileCarriageModuleDescriptor.md](TMissileCarriageModuleDescriptor.md)；[TMissileCarriageWeaponInfo.md](TMissileCarriageWeaponInfo.md)；`docs/modules/03-visual.md` L100/L106（22 是引用数）；`docs/modules/01-weapons.md` L210–216；`docs/UNIT_SCHEMA.md` L414/L419；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4。

**仓库 / 社区 / 第三方**：

- WRG-Patcher：`archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h` L73–105（Pylons() 只接受 List→TDepictionTemplate）、L226、L231–237（generate→multi→set→template 的 pylon render 路由）、L332–406（PylonObject 形状校验：模板 2 字段、pylon selector 4 字段、mesh 2 字段）；`GraphEquivalence.h` L74–100（CopySafe 含本类）、L392–394（**IsPod 特判**：old/new 同为 Bool 且两对象 render-exclusive 时差值接受）、L423–431（Pylons render 闭包）、L483–511（Carriage）。
- rd_mod：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L448–673 / `XJU9_KJ2000_CHI.unit.wsd` L371–710（`DefaultPylonSet` 无 IsPod 的 Pylone_1..7；`PodPylonSet` IsPod=True 的 8 个 Roquettes/Matra；Bomb=Default；conn.PylonSet=gen.Pylons=&object_76；`toplevel`）；`development/logs/2026-12-08-model-refinement.md` L31（MissileCarriage 四件套 + 挂架外形来自 PylonSet）。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L6167–6169（TAbstractDepictionSelector / TDepictionMissileSelector / TDepictionPylonSelector）、L6179–6180（TDepictionPylonSet / TPylonSet）、L6203–6204（evector<refptr<TDepictionTemplate>> / refptr<TDepictionTemplate> traits）、L8550–8553 / L8602（refptr<VTPylonSet> traits）、L8585（TMultiPylonSet）。
- 旧表：`archive/shelved/tools_legacy/editor_zh_labels.py` L376（外观挂架组）；`archive/shelved/bigmek_data/schema/property_classification.json` L3294–（objects=8, units_using=550, 2 props, occurrences 7/8, clone_policy=share_optional）、`class_schema_all.json`、`component_audit.json`。
- 查过没有字段级内容：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`、`missiles.md`（grep `PylonSet|Pylone|IsPod|PylonSelector` 0 命中）；`docs/modules/00-overview.md`、`docs/UNIT_AUTHORING_GUIDE.md` 0 命中。
- 社区：Steam「help for modding」<https://steamcommunity.com/app/251060/discussions/0/558752450924292432/> 仅给 `MountingType`：null=anywhere、1=Rocket Pods、2=Air to Ground（direct fetch 超时，只有 web_search 摘要）。web_search 关键词 `TDepictionPylonSet` / `TMultiPylonSet` / `DepictionPylonSet` / `TDepictionPylonSelector` / `PodPylonSet` / `BombPylonSet` / `DefaultPylonSet` / `IsPod+pylon` / `Pylone_Roquettes` / `Pylone_ATGM` 均无字段级命中。

> **完整的 8 行实例表、22 行模板表、7 行 multi 表、43+7+4+7+2+1 个宿主清单、11 条 tests、17 条 open_questions、数据校验清单见 [JSON](../../../data/modules/deep/TDepictionPylonSet.json)。**
