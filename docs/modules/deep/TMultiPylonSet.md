# TMultiPylonSet · 多挂架设置（Default / Pod / Bomb 三套挂架外观子集容器）

> **状态** `needs_test` — 结构 / 字段 / 引用 / 值分布 / 共享 / 宿主 / TOPO = 确定；运行期「三选一」、`IsPod` 作用、克隆实验 = 未实机（tests 全部 `not_run`）。
> **数据基准**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）。本轮用 `core/ndf_explore.Model` + `core/ndf.py` 只读全量重算，未启动游戏。
> **机器可读档**：[TMultiPylonSet.json](../../../data/modules/deep/TMultiPylonSet.json) · 作者 **deep-multipylon** · 2026-12-21

## 0. 结论先行

- **它是什么**：MissileCarriage 外观链上的「三套挂架外观子集」容器。全库只有 **7 个** `TMultiPylonSet`，每个只声明 **3 个 ObjectReference 字段**：`DefaultPylonSet`、`PodPylonSet`、`BombPylonSet`，全部指向 `TDepictionPylonSet`。7/7 实例三字段全部填满（21/21），属性顺序固定 `Default → Pod → Bomb`，无 `ClassNameForDebug`，无其它字段。
- **入边只有两处**：`TMissileCarriageConnoisseur.PylonSet` **489** 条（489 个 conn）+ `TMissileCarriageSubDepictionGenerator.Pylons` **382** 条（382 个 generator）= **871** 条；全库递归扫描再没有其它类/字段引用它们。382/382 generator 与自己的 conn 指同一个 multi。
- **7 个对象都是重度共享**：覆盖全部 **489** 个带 `MissileCarriage` 模块的 `TUniteAuSolDescriptor`。分布：`#59051` **425**、`#60237` **43**、`#74573` 7、`#74587` 4、`#75382` 7、`#75686` 2、`#76124` 1。`#59051` 一家占 86.9%，另有 363/382 个 generator。
- **出边只有 `TDepictionPylonSet`**：21 条边、8 个目标。`Default` 取 `#81223`×6 + `#81992`×1；`Pod` 7 个 multi 各不相同（`#81224/#81223/#89863/#89869/#90332/#90509/#90749`）；`Bomb` **7/7 都是 `#81223`**。6/7 的 `DefaultPylonSet == BombPylonSet`（同一对象）；**唯一例外 `#60237`**：`Default=#81992`（单个 `Pylone_ATGM`，`IsPod=True`）而 `Pod=Bomb=#81223`。
- **下一层 `TDepictionPylonSet` 全库 8 个**：`Pylons[]` 长度 7/8/1/1/2/1/1/1，合计 **22 个互不共享** 的 `TDepictionTemplate`（每个恰 1 条入边，没有跨 DPS 共用）；`IsPod` 只有 7/8 写 `True`，**`#81223` 完全没写**（全库没有显式 `False`）。`#81223` 的 14 条 multi 入边 = 6 Default + 7 Bomb + `#60237` 的 Pod。
- **22 个 pylon 模板**一律只有 `DepictionAlternatives`（恰 2 项：`high` + `none`）与 `Selector`；22/22 共用唯一一个 `TDepictionPylonSelector #102871`（`HighLimit=20000.0`、`HighLimitFar=60000.0`，**没有 `PhysicalProperty`**）；22/22 的 `none` 档 = 共享 `#94254`（850 条入边），`high` 档各自指向一个独有 `TResourceMultiMaterialMesh`（22 个，`UsefulnessMask` 全 **81920**，文件名 22 个互异），`AdditionalMaterialTags` 22/22 = 共享空对象 `#18565`（12,014 条入边）。
- **TOPO 边界**：`TMultiPylonSet` 7/7、`TDepictionPylonSet` 8/8、`TDepictionPylonSelector` 1/1、22 个 pylon 网格 22/22 都在顶层对象表（30,258 项）；22 个 pylon 模板、22 个 high 描述符、`#94254`、`#18565` **都不在**。克隆时要按这一层级登记。
- **语义（强相关推断，未实机）**：`Default` ≈ 未写 `MountingType` 的普通/防空导弹用裸挂架；`Pod` ≈ `MountingType=1` 火箭巢的荚舱（AH-64 `Pod_Apache`、Tigre 两个火箭巢、Mi-8/MD500/Mi-4 的 `Pod_*`、`#59051` 的 `Pylone_Roquettes_*`+`Matra`）；`Bomb` ≈ `MountingType=2` 炸弹组，但 7/7 指向 `#81223`，没有专用炸弹挂架网格。**数据只证实 1↔火箭巢 81/81、2↔炸弹 93/93（且 93 条全在 `#59051` 宿主）**；`#60237` 的 Default 是 `IsPod=True` 的单 `Pylone_ATGM`，说明不能只按字段名/`IsPod` 判定。
- **T-34 没有 `MissileCarriage` 模块**，不能当模板（Unit_T34_85M #19914 不在 489 个宿主里）。用 A-10 #20557 / AH-64 #20315 / BMP1P #18753 / 2K12 Kub #18634 等。

## 1. 在对象图里的位置（A-10 实链）

```text
TUniteAuSolDescriptor Unit_A10_Thunderbolt_II #20557
  Modules["MissileCarriage"] → TModuleSelector #32307
    .Default → TMissileCarriageModuleDescriptor #45204
      .Connoisseur → TMissileCarriageConnoisseur #56845
        .PylonSet → TMultiPylonSet #59051
          ├ DefaultPylonSet → TDepictionPylonSet #81223            （无 IsPod；7 个模板）
          │    └ Pylons[] → TDepictionTemplate #94154–#94160
          │          DepictionAlternatives[0] high → TDepictionDescriptor #102870/#102872–#102877
          │                MeshDescriptor → TResourceMultiMaterialMesh #108484–#108490
          │                AdditionalMaterialTags → #18565（共享空对象）
          │          DepictionAlternatives[1] none → TDepictionDescriptor #94254（共享）
          │          Selector → TDepictionPylonSelector #102871（共享）
          ├ PodPylonSet → TDepictionPylonSet #81224              （IsPod=True；8 个模板 #94161–#94168）
          └ BombPylonSet → TDepictionPylonSet #81223            （与 Default 同一个对象）
  Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #32299
    .Depiction → TTimelyReceiverFactoryCarrier #45196
      .DepictionTemplate → TDepictionTemplate #56838（宿主主外观）
        .SubDepictionGenerators[0] → TMissileCarriageSubDepictionGenerator #77138
          .Pylons → TMultiPylonSet #59051                      （与 conn.PylonSet 同一个对象）
          .MissileCarriageConnoisseur → TMissileCarriageConnoisseur #56845
          .Missiles[0..5] → W2/M2/C6 的 6 枚 AGM-65 Maverick
```

**两条入口汇合**：conn（模块 `MissileCarriageController`）的 `PylonSet` 与 generator（宿主主模板 `SubDepictionGenerators[0]`）的 `Pylons` 在原版 **382/382** 是同一个 `TMultiPylonSet`；`#60237` 的 43 个宿主没有 generator，只有 conn 侧。两者谁是「真正驱动显示」的权威字段未实机（MP-T5）。

## 2. 三个声明属性（全表，覆盖全部声明）

| 属性 | prop_id | 类型 | 填充 | 目标分布（7 条边） | 含义 / 典型值 | 改法 |
|---|---:|---|---:|---|---|---|
| **`DefaultPylonSet`** | 1086 | ObjectReference → `TDepictionPylonSet` | 7/7 | `#81223`×6、`#81992`×1（#60237） | 「默认」外观子集。6 个是通用裸挂架 `Pylone_1..7`（无 IsPod）；#60237 是单挂架 `Pylone_ATGM`（`IsPod=True`）。推断对应未写 `MountingType` 的普通导弹组（537/711 条 WeaponInfo 省略 MountingType）。**不是 NDF 默认值**：7/7 显式写入，无省略样本。 | 先克隆 `TMultiPylonSet`。要换这套的外观就克隆目标 DPS 再改其 `Pylons[]`。6/7 的 Default 与 Bomb 是同一对象：只改指针可分开，直接改 `#81223.Pylons` 会同时影响 6 Default + 7 Bomb + #60237 Pod（14 条入边）。不要「修正」#60237。 |
| **`PodPylonSet`** | 1087 | ObjectReference → `TDepictionPylonSet` | 7/7 | `#81224`、`#81223`、`#89863`、`#89869`、`#90332`、`#90509`、`#90749` 各 1（7 个不同目标） | 「荚舱（火箭巢）」子集。#59051→#81224（8 个：`Pylone_Roquettes_4/7/14/16` + `Matra_Type_155mm_x18` + `Pylone_Roquettes_19/20/32`）；五个直升机/侦察机 multi 各自专用 Pod 模型；#60237→#81223（裸挂架、无 IsPod）。Pod 字段引用的 7 个 DPS 中 6 个 `IsPod=True`，唯一缺省的是 #60237 的 Pod。 | 克隆 multi → 克隆该 Pod 的 DPS → 用其 Pylons[] 克隆/替换模板。`#89863`（AH-64）与 `#89869`（Tigre）各只被 1 个字段引用但仍服务多个宿主，不能原地改。IsPod 属 DPS，不是本字段的开关。 |
| **`BombPylonSet`** | 1088 | ObjectReference → `TDepictionPylonSet` | 7/7 | `#81223`×7（唯一值） | 「炸弹」子集。全库都是 `Pylone_1..7` 裸挂架；与 6/7 的 Default 同对象；只有 #60237 的 Bomb（#81223）≠ Default（#81992）。原版没有专用炸弹挂架网格。`MountingType=2` 的 93 条 WeaponInfo 全是 `TTurretBombardierDescriptor` 炸弹组（ProjectileType=4）且都属于 #59051 宿主——只是相关，未实机。 | 要试出 Bomb 的作用，需先克隆 #81223 的 DPS+模板，再把克隆 multi 的 BombPylonSet 指向它（只改指针不影响 Default/Pod，但改共享 DPS 内容会）。不要给 `#81223` 加 IsPod 或改 Pylons。 |

## 3. 全库画像（只读重算）

### 3.1 7 个 TMultiPylonSet 实例

| id | Default（模板数） | Pod（模板数） | Bomb（模板数） | conn 入边 | generator 入边 | 宿主单位 | 无 generator 宿主 | 代表宿主 |
|---:|---|---|---|---:|---:|---:|---:|---|
| **#59051** | #81223 (7) | #81224 (8) | #81223 (7) | **425** | **363** | 425 | 55 | A-10、2K12 Kub、9K35 Strela10、EOTS Hawk、Mirage IIIE2Z |
| **#60237** | **#81992 (1)** | #81223 (7) | #81223 (7) | **43** | **0** | 43 | 43 | BMP1P、CAN LAV TUA、FV510 Warrior MILAN、Udaloy II |
| **#74573** | #81223 (7) | #89863 (1) | #81223 (7) | 7 | 7 | 7 | 0 | AH-64 Apache、AH-64D Longbow、A129 CBT、Peten、Rooivalk |
| **#74587** | #81223 (7) | #89869 (2) | #81223 (7) | 4 | 3 | 4 | 1 | Tigre HAP/HAD、RFA Tigre UHT、A129 Mangusta ITA |
| **#75382** | #81223 (7) | #90332 (1) | #81223 (7) | 7 | 6 | 7 | 1 | KHS Mi-8TV、Mi-8TV_LSK、Mi-8TVK_LSK、Mi-8 Gunship NK、HT40 |
| **#75686** | #81223 (7) | #90509 (1) | #81223 (7) | 2 | 2 | 2 | 0 | MD500 Scout、OH6D JAP |
| **#76124** | #81223 (7) | #90749 (1) | #81223 (7) | 1 | 1 | 1 | 0 | Mi-4AV |
| **合计** | — | — | — | **489** | **382** | **489** | **100** | 每 multi 恰 2 个不同 DPS；Default==Bomb 6/7 |

工厂分布（沿用同批深档的 factory 码：7 空军/固定翼、8 车辆、9 坦克、10 侦察、11 直升机、12 海军、13 支援）：

| id | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|
| #59051 | 261 | 14 | 1 | 10 | 47 | 28 | 64 |
| #60237 | 0 | 16 | 0 | 5 | 0 | 17 | 5 |
| #74573 | 0 | 0 | 0 | 1 | 6 | 0 | 0 |
| #74587 | 0 | 0 | 0 | 1 | 3 | 0 | 0 |
| #75382 | 0 | 0 | 0 | 0 | 7 | 0 | 0 |
| #75686 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| #76124 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| **合计** | **261** | **30** | **1** | **19** | **64** | **45** | **69** |

- 7 个 multi 的宿主并集 = **489**，恰等于全库带 `Modules['MissileCarriage']` 的 `TUniteAuSolDescriptor` 数；无重复、无遗漏。
- 489 个宿主都有 MissileCarriage conn；其中 **389** 个还有 generator（主模板 `SubDepictionGenerators`），**100** 个没有。generator 侧宿主：59051 370、74573 7、74587 3、75382 6、75686 2、76124 1（#60237 0）。无 generator 宿主 = 59051 55 + 60237 43 + 74587 1 + 75382 1 = 100。
- 36 个空 `Missiles` 的 generator 分布：59051 29、74573 1、75382 4、75686 2（其余 multi 0）；非空 generator：59051 334、74573 6、74587 3、75382 2、76124 1，共 346。

### 3.2 8 个 TDepictionPylonSet 与 22 个 pylon 模板

| DPS id | IsPod | Pylons 数 | Pylons → 模板 → 网格文件名 | 被 multi 字段使用 |
|---:|---|---:|---|---|
| **#81223** | **缺省（未写）** | 7 | #94154–#94160 → `Pylone_1` … `Pylone_7` | Default×6（除 #60237）+ Bomb×7 + #60237 的 Pod = **14 条** |
| **#81224** | True | 8 | #94161–#94168 → `Pylone_Roquettes_4/7/14/16`、`Matra_Type_155mm_x18`、`Pylone_Roquettes_19/20/32` | Pod（#59051）= 1 条 |
| **#81992** | True | 1 | #94840 → `Pylone_ATGM` | Default（#60237）= 1 条 |
| **#89863** | True | 1 | #100195 → `Pod_Apache` | Pod（#74573）= 1 条 |
| **#89869** | True | 2 | #100199 → `Tigre_Rocket_Pod_2`；#100200 → `Tigre_Rocket_Pod_1` | Pod（#74587）= 1 条 |
| **#90332** | True | 1 | #100377 → `Pod_MI8` | Pod（#75382）= 1 条 |
| **#90509** | True | 1 | #100451 → `Pod_MD_500` | Pod（#75686）= 1 条 |
| **#90749** | True | 1 | #100574 → `Pod_MI4` | Pod（#76124）= 1 条 |

- `Pylons` 是 `List<ObjectReference → TDepictionTemplate>`，**不是** mesh 列表；22 个模板互不共享、每个恰 1 条入边。8 个 DPS 都在 TOPO、7/8 有 `IsPod=True`、无 False。
- 22 个 high 网格全部 `UsefulnessMask=81920`、22 个互异、22/22 在 TOPO；18 个在 `GameData:/Assets/3D/Units/Ammo/Pylones/`，4 个 Pod 在各自直升机目录：
  `US/Helicos/AH-64A_Apache/Pod_Apache`、`RDA/Helicos/Mil_Mi-8TV/Pod_MI8`、`DAN/Helicos/MD_500_Scout/Pod_MD_500`、`URSS/Helicos/MI_4A/Pod_MI4`。
- 22/22 模板 `DepictionAlternatives[1]` 都是共享 `TDepictionDescriptor #94254`（`SelectorId='none'`、`RequireOthersSkeleton=True`）；`#94254` 全库 850 条入边（828 个模板 alt[3] + 这 22 个 alt[1]）。22/22 的 `high` 都带 `AdditionalMaterialTags=#18565`（空 `TAdditionalMaterialTags`，全库 12,014 条入边）。两者都不要改。

### 3.3 22 个 pylon 模板/高模网格逐一

| DPS | 模板（TDepictionTemplate） | high 描述符 | 网格（TResourceMultiMaterialMesh） | 文件名（`GameData:/Assets/3D/Units/…`） |
|---:|---:|---:|---:|---|
| 81223 | 94154 | 102870 | 108484 | Ammo/Pylones/Pylone_1.Ase2NdfBin |
| 81223 | 94155 | 102872 | 108485 | Ammo/Pylones/Pylone_2.Ase2NdfBin |
| 81223 | 94156 | 102873 | 108486 | Ammo/Pylones/Pylone_3.Ase2NdfBin |
| 81223 | 94157 | 102874 | 108487 | Ammo/Pylones/Pylone_4.Ase2NdfBin |
| 81223 | 94158 | 102875 | 108488 | Ammo/Pylones/Pylone_5.Ase2NdfBin |
| 81223 | 94159 | 102876 | 108489 | Ammo/Pylones/Pylone_6.Ase2NdfBin |
| 81223 | 94160 | 102877 | 108490 | Ammo/Pylones/Pylone_7.Ase2NdfBin |
| 81224 | 94161 | 102878 | 108491 | Ammo/Pylones/Pylone_Roquettes_4.Ase2NdfBin |
| 81224 | 94162 | 102879 | 108492 | Ammo/Pylones/Pylone_Roquettes_7.Ase2NdfBin |
| 81224 | 94163 | 102880 | 108493 | Ammo/Pylones/Pylone_Roquettes_14.Ase2NdfBin |
| 81224 | 94164 | 102881 | 108494 | Ammo/Pylones/Pylone_Roquettes_16.Ase2NdfBin |
| 81224 | 94165 | 102882 | 108495 | Ammo/Pylones/Matra_Type_155mm_x18.Ase2NdfBin |
| 81224 | 94166 | 102883 | 108496 | Ammo/Pylones/Pylone_Roquettes_19.Ase2NdfBin |
| 81224 | 94167 | 102884 | 108497 | Ammo/Pylones/Pylone_Roquettes_20.Ase2NdfBin |
| 81224 | 94168 | 102885 | 108498 | Ammo/Pylones/Pylone_Roquettes_32.Ase2NdfBin |
| 81992 | 94840 | 103439 | 108797 | Ammo/Pylones/Pylone_ATGM.Ase2NdfBin |
| 89863 | 100195 | 106223 | 109393 | US/Helicos/AH-64A_Apache/Pod_Apache.Ase2NdfBin |
| 89869 | 100199 | 106226 | 109395 | Ammo/Pylones/Tigre_Rocket_Pod_2.Ase2NdfBin |
| 89869 | 100200 | 106227 | 109396 | Ammo/Pylones/Tigre_Rocket_Pod_1.Ase2NdfBin |
| 90332 | 100377 | 106373 | 109489 | RDA/Helicos/Mil_Mi-8TV/Pod_MI8.Ase2NdfBin |
| 90509 | 100451 | 106431 | 109542 | DAN/Helicos/MD_500_Scout/Pod_MD_500.Ase2NdfBin |
| 90749 | 100574 | 106524 | 109622 | URSS/Helicos/MI_4A/Pod_MI4.Ase2NdfBin |

**模板公共结构**（22/22）：`DepictionAlternatives`（2 项）+ `Selector`（→`#102871`）。high 描述符 3 字段：`SelectorId='high'`、`MeshDescriptor`、`AdditionalMaterialTags=#18565`；none 描述符 `#94254` 2 字段：`SelectorId='none'`、`RequireOthersSkeleton=True`。无 SubDepiction、无 Operators。

**`TDepictionPylonSelector #102871`**（全库唯一 1 个，TOPO，无名字）：`HighLimit=20000.0`、`HighLimitFar=60000.0`、`Camera=TRAN[3] DefaultWorld`、`CameraMoverManagerModernWarfare=TRAN[93] CommonTexture_MotherCountryFlag_RFA`；恰有 22 条入边（全部来自这 22 个模板的 `Selector`）。无 `PhysicalProperty` / `Key` / `Choices`；同类 `TDepictionMissileSelector` 深档把两个 limit 解释为距离阈值（推测），本类这个 selector 推断只是 high/none 两档显隐，不逐枚读物理状态。`CameraMover…` 的 TRAN 名字像贴图，是原版值，别修。

### 3.4 引用图谱

| 方向 | 类 / 字段 | 边数 | 去重目标 | 说明 |
|---|---|---:|---:|---|
| 入 | `TMissileCarriageConnoisseur.PylonSet` | **489** | 489 conn → 7 multi | 每 conn 恰 1 条；7 个目标 425/43/7/4/7/2/1 |
| 入 | `TMissileCarriageSubDepictionGenerator.Pylons` | **382** | 382 generator → 6 multi | 59051:363、74573:7、75382:6、74587:3、75686:2、76124:1；#60237:0 |
| 入 | 其它类 / 其它字段 | **0** | — | 全库 126,019 对象递归含 List/MapList/Map 与 map 键 |
| 出 | `DefaultPylonSet` | 7 | 2 DPS | #81223×6、#81992×1 |
| 出 | `PodPylonSet` | 7 | 7 DPS | 各 1：81224、81223、89863、89869、90332、90509、90749 |
| 出 | `BombPylonSet` | 7 | 1 DPS | #81223×7 |
| 间接 | `DPS.Pylons[]` | 22 | 22 模板 | 7/8/1/1/2/1/1/1；每模板 1 入边 |
| 间接 | 模板 high 描述符 / 网格 | 22 | 22 / 22 | 网格 22/22 在 TOPO；描述符不在 |
| 间接 | 模板 `Selector` | 22 | 1 selector | #102871；selector 全库只有 22 条入边 |
| 间接 | 模板 none 档 | 22 | 1 描述符 | #94254（850 入边）；`#18565`（12,014 入边） |

**共享一览**：`#59051` 425 hosts（788 入边）、`#60237` 43（43）、`#81223` 14 条 multi 入边、`#81224` 1、`#102871` 22 模板、`#94254` 850、`#18565` 12,014。所有 7 个 multi、8 个 DPS、1 个 selector 都在 TOPO，全是「克隆前先想清楚」的共享对象。

## 4. 关键关系

### 4.1 conn.PylonSet ↔ generator.Pylons

- 原版 **382/382** 个带 generator 的宿主两处指同一个 `TMultiPylonSet`；改动时必须一起改（一个克隆 multi）。
- **43 个 #60237 宿主无 generator**，只能改 conn.PylonSet；另有 100 个宿主整体没有 generator（其中 55 个用 #59051、43 个用 #60237、1 个 #74587、1 个 #75382）。
- 7 家 HAWK 家族共享 generator `#63625` 的特例属上一级 TMissileCarriage 链（gen 的 conn 指别家），不要在本层顺手改。
- 382 个 generator 中 36 个 `Missiles` 缺省（全 M1 火箭巢）；`PodPylonSet` 与这种「无 MissileInfo」的宿主共存是原版常态。

### 4.2 Default / Pod / Bomb 与 MountingType 的数据相关

- `MountingType` 只写 174/711 条 WeaponInfo：**1 = 81 条**（全为 `TTurretUnitDescriptor` 的无 MissileDescriptor 火箭巢，如 AH-64 W2），**2 = 93 条**（全为 `TTurretBombardierDescriptor` 炸弹组、ProjectileType=4，如 A-37B/A-6/F-111/F-15E），**缺省 537 条**（普通制导导弹/防空）。
- 81 条 M1 的 multi 归属：59051:64、75382:7、74587:4、74573:3、75686:2、76124:1——全部是「有专用/通用火箭荚舱 Pod 子集」的 multi。93 条 M2 **全部**属于 #59051（它 Bomb = Default = #81223）。
- Steam「help for modding」只写：`MountingType = Determines which pylons should be used. null = anywhere, 1 = Rocket Pods, 2 = Air to Ground`（未提 TMultiPylonSet、IsPod）。TK3600 wiki 只有 `mounting type 2 = inner`；两者对 2 冲突。**因此只能是「1 与火箭巢、2 与炸弹强相关」+ 推断 1→PodPylonSet / 2→BombPylonSet / 缺省→DefaultPylonSet**；`#60237` 的 Default 是 IsPod=True 的单 `Pylone_ATGM`，使任何简单规则都需实测（MP-T1..T3）。

### 4.3 IsPod 与字段名的错位

- `IsPod=True` 的 7 个 DPS：`#81224 #89863 #89869 #90332 #90509 #90749`（6 个 Pod 字段目标）+ `#81992`（#60237 的 Default）；`#81223` 未写（被 14 条字段引用）。全库没有显式 `False`。
- 所以不能说「PodPylonSet 才是 IsPod=True 的那套」：**#60237 的 Pod 指向未写 IsPod 的 #81223，而它的 Default 指向 IsPod=True 的 #81992**。`IsPod` 的真实作用（渲染分组/摆放/选套/仅标签）未知。

### 4.4 外观与 TOPO 边界

- `TMultiPylonSet`（7/7）、`TDepictionPylonSet`（8/8）、`TDepictionPylonSelector`（1/1）、pylon 网格（22/22）都在 TOPO；22 个 pylon 模板、22 个 high 描述符、`#94254`、`#18565` 都不在。
- 因此「克隆整链」时：多克隆 multi/DPS/网格要保留顶层成员资格（`core.ndf_build.clone_object` 会处理；自写 patch 注意补）；模板/描述符照原版非顶层。TMultiPylonSet 克隆漏 TOPO 的后果未实机（MP-T9）。

## 5. 典型样本（全值）

### 5.1 A-10A Thunderbolt II —— 通用 #59051（Default/Bomb 共用 #81223）

| 项 | 值 |
|---|---|
| 单位 | `Unit_A10_Thunderbolt_II` **#20557**，factory 7 |
| 模块 | Modules["MissileCarriage"] → TModuleSelector **#32307** → module **#45204** → conn **#56845** |
| 外观链 | ApparenceModel **#32299** → carrier **#45196** → 主模板 **#56838** → generator **#77138** |
| 多挂架 | `PylonSet` / `generator.Pylons` = **#59051** |
| 三子集 | Default #81223（7）、Pod #81224（8）、Bomb #81223（7） |
| 武器组 | WeaponInfo **#77150**：WeaponIndex 2 / MissileType 2 / Count 6，**无 MountingType**（Maverick 组） |
| 备注 | 7 个 `Pylone_1..7` 的 A-10 典型样本；generator 有 6 条 MissileInfo（W2/M1–6） |

### 5.2 AH-64 Apache —— #74573（Pod 是专用 Pod_Apache）

| 项 | 值 |
|---|---|
| 单位 | `Unit_AH64_Apache` **#20315**，factory 11 |
| 模块 | selector **#30956** → module **#43855** → conn **#55743**；Apparence **#30953** → carrier **#43852** → 主模板 **#55739** → generator **#74768** |
| 多挂架 | **#74573**：Default #81223、Pod **#89863**（1 个 `Pod_Apache`）、Bomb #81223 |
| 武器组 | **#74775** W2/M2/Count38/**MountingType 1**（火箭巢，不在 Missiles）；**#74776** W3/M2/Count8（Hellfire，无 MountingType） |
| 备注 | 最直观的「M1 火箭巢 ↔ PodPylonSet」候选；空 Missiles 只含 W2 火箭巢组 |

### 5.3 BMP1P —— 唯一 Default≠Bomb 的 #60237（无 generator）

| 项 | 值 |
|---|---|
| 单位 | `Unit_BMP1P` **#18753**，factory 8 |
| 模块 | selector **#21726** → module **#35227** → conn **#47947**；Apparence **#21724** → carrier **#35225** → 主模板 **#47945** |
| 多挂架 | **#60237**：Default **#81992**（1 个 `Pylone_ATGM`，IsPod=True）、Pod #81223、Bomb #81223 |
| 武器组 | WeaponInfo **#60236** W1/M2/C4 |
| 备注 | 43 个无 generator 宿主之一（BMP1P、Udaloy II 等 43 个）；单挂架 ATGM 外观的来源 |

### 5.4 其余代表宿主的链

| 单位 | unit id | selector → module → conn | multi | 主模板 → generator | 关键特征 |
|---|---:|---|---:|---|---|
| `Unit_2K12_Kub` | 18634 | 20898 → 34447 → 47367 | #59051 | 47363 → 59044 | 防空车；WeaponInfo 59050 W1/M1/C3 |
| `Unit_Udaloy_II` | 20293 | 30784 → 43685 → 55594 | #60237 | 55586 → 无 | 海军无 generator；6 条 WeaponInfo |
| `Unit_Tigre_HAP_FR` | 20516 | 32083 → 44980 → 56647 | #74587 | 56643 → 76743 | Pod #89869 两个 TIGRE 火箭巢 |
| `Unit_A129_Mangusta_ITA` | 20299 | 30842 → 43740 → 55649 | #74587 | 55646 → 无 | 4 个 #74587 宿主里唯一无 generator 的 |
| `Unit_MI_4AV` | 20450 | 31728 → 44625 → 56363 | #76124 | 56359 → 76117 | 最小套：1 宿主、1 gen、Pod #90749=Pod_MI4 |
| `Unit_MD_500_Scout` | 20412 | 31514 → 44411 → 56154 | #75686 | 56152 → 75682 | gen 75682 的 Missiles 缺省（全 M1） |
| `Unit_KHS_MI_8TV` | 20389 | 31378 → 44275 → 56045 | #75382 | 56043 → 75446 | Pod #90332=Pod_MI8；gen 75446 Missiles 缺省 |
| `Unit_HT40_NRZ_128` | 20381 | — → — → — | #75382 | — → 无 | #75382 里唯一无 generator 的宿主 |

## 6. 怎么用 / 怎么改

### 6.1 选模板（按宿主）

- 要通用大池（425 家，7 裸架 + 8 火箭巢）：**#59051**（A-10 #20557、2K12 Kub #18634）。
- 要专用火箭荚舱：AH-64 #20315 → #74573（Pod_Apache）；Tigre HAP #20516 → #74587（两个 Tigre Pod）；Mi-8 #20389 → #75382（Pod_MI8）；MD500 #20412 → #75686（Pod_MD_500）；Mi-4AV #20450 → #76124（Pod_MI4）。
- 要单 ATGM 挂架、无 generator 的地面/舰船：BMP1P #18753 → #60237（Default=#81992）。
- **不要用 T-34**：没有 MissileCarriage 模块。

### 6.2 克隆顺序

1. 从目标单位的 `Modules.MissileCarriage` 进入：`TModuleSelector → TMissileCarriageModuleDescriptor → Connoisseur → PylonSet`；同时记录主模板 `SubDepictionGenerators[0].Pylons`。
2. 克隆 `TMultiPylonSet`（保留 3 字段；原版 TMultiPylonSet 在 TOPO）。
3. 若要改某一套子集：克隆该 `TDepictionPylonSet`（保留 IsPod/Pylons；在 TOPO）。**不要只克隆 multi 后改原 DPS 的 Pylons**。
4. 要换模型：克隆 `TDepictionTemplate` → 克隆其 high `TDepictionDescriptor` → 克隆 `TResourceMultiMaterialMesh`；只改 `FileName`，`UsefulnessMask=81920`、`SelectorId='high'`、`AdditionalMaterialTags=#18565` 不动；模板保留 [high,none] 与 `Selector=#102871`，none 档继续用 `#94254`。
5. 让 `conn.PylonSet` 与 `generator.Pylons` 同时指向新 multi（382/382 原版同对象；#60237 类无 generator 的只改 conn）。
6. 若新增模型文件，按原 22 个网格的 `GameData:/Assets/3D/Units/...` 路径放入对应包；`UsefulnessMask` 照 81920。

### 6.3 验证清单

- 7 个原 `TMultiPylonSet`、8 个原 `TDepictionPylonSet`、`#102871`、22 个原 pylon 模板/网格未被修改；未动 `#94254`、`#18565`。
- 新 multi 恰 3 字段、类型正确、非空；每个 multi 3 字段仍只应引到 ≤2 个不同 DPS（原版如此；不是硬性，但值得对照）。
- `conn.PylonSet == generator.Pylons`（有 generator 的宿主）；43 个 #60237 宿主无 generator 属正常。
- 新 pylon 模板仍是 2 个 `DepictionAlternatives`（high 的 SelectorId='high'；none 用 #94254）、Selector=#102871；high 网格 `UsefulnessMask=81920`。
- 新 multi、DPS、网格已登记 TOPO；模板/high 描述符未登记（照原版）。
- 不要动 `#81223`（14 条入边）、`#81224`（#59051 的 Pod）、`#81992`（#60237 默认）。
- 显示是否真的改变需实机验证（本 Agent 未启动游戏；tests 见 §8）。

## 7. 坑（按踩中概率）

1. **原地改共享**：7 个 multi 全部共享（#59051 影响 425 单位，788 条入边）；#81223 被 14 条字段引用。clone 整链后再改。
2. **只改 Default 指针对 Bomb 不管**：6/7 的 Default 与 Bomb 同对象，只改指向能分开；直接改 `#81223.Pylons` 会同时改 6 Default + 7 Bomb + #60237 Pod。
3. **把 #60237 的 Default=#81992 当错**：它是 IsPod=True 的单 `Pylone_ATGM`，原版如此；也别把「PodPylonSet = IsPod=True」当定理（#60237 的 Pod=#81223 无 IsPod）。
4. **以为 Bomb 有专用炸弹架**：7/7 都指 #81223（裸挂架），与 6/7 的 Default 同对象；想试 Bomb 要先给克隆 multi 一个不同的 Bomb DPS。
5. **在 TMultiPylonSet 上找 Pylons 字段**：它只有 3 个字段；`Pylons` 在 `TDepictionPylonSet`（List<TDepictionTemplate>），不是 mesh 列表。
6. **给 IsPod 当布尔开关套用**：只有 7 个 True + #81223 缺省，没有 False 样本；别给 #81223 补写。
7. **把 TDepictionMissileSelector 的结构套过来**：本类共用 #102871，没有 PhysicalProperty/tourelleN_missile_M；它是 22 模板共用的唯一 pylon selector。
8. **改 #94254 / #18565 / #102871**：#94254 850 条入边、#18565 12,014 条入边、#102871 22 条入边；全部共享。
9. **TOPO 登记错层**：multi/DPS/selector/网格在顶层；模板/high 描述符/#94254/#18565 不在。#94254、#18565 不要改。
10. **以为每宿主都有 generator**：100 个没有（59051:55、60237:43、74587:1、75382:1）；36 个 generator 的 Missiles 缺省也是原版，不要补 MissileInfo。
11. **把 MountingType 推断当结论**：Steam 的 null=anywhere / 1=Rocket Pods / 2=Air to Ground 与数据相关性一致，但 TK3600 有 '2=inner'、schema_reference 写 '2=内置'；值 0/3 没有样本；三选一机制未实机。
12. **用 ClassNameForDebug 查找**：7 个 multi、8 个 DPS 都没有名字；ID 不连续（59051…76124、81223…90749、模板 94154…100574），按 ID 或沿 conn/generator 进入。
13. **T-34 当模板**：T-34 没有 MissileCarriage；选 A-10 / AH-64 / BMP1P / 2K12 Kub。
14. **在 `Pylons[]` 中塞 mesh 或 missile template**：只能放 TDepictionTemplate；22 个 pylon 模板与 1,824 个 missile Depiction 模板是两套不同对象。
15. **把 `TDepictionPylonSet.IsPod` 值复制到共享 DPS**：要改就克隆该 DPS，再改 IsPod。
16. **遗漏另侧入口**：conn.PylonSet 与 generator.Pylons 原版 382/382 相同，只改一侧会分裂（MP-T5）。

## 8. 实验规格（全部 `not_run`；由 lead 统一测试通道执行，本 Agent 未启动游戏）

| ID | 要做什么（关键 ID） | 预期 / 判读 |
|---|---|---|
| **MP-T1** | 克隆 AH-64 #20315 的 #74573；交换指针：clone.Default=#89863（Pod_Apache 1 个）、clone.Pod=#81223（Pylone_1..7 7 个），两入口同指 clone。看 W2（MountingType=1，Count38）与 W3。 | 若 W2 改显 Pylone_1..7 → M1 选 PodPylonSet；若仍 Pod_Apache → 字段名/IsPod 优先或另有规则。 |
| **MP-T2** | 克隆 A-10 #20557 的 #59051；只把 clone.Default 指 #89863（Pod_Apache）或克隆的 #81224，两入口同指 clone。看 W2/M2/C6（Maverick，未写 MountingType）。 | 若 Maverick 挂架由 Pylone_1..7 变 Pod_Apache/火箭巢 → 缺省走 Default；若无变化 → Default 未被使用或另有规则。 |
| **MP-T3** | 用 A-6 Intruder #20567（conn 56921，#59051，W2/M2/C12，MountingType=2）；克隆 #59051，clone.Bomb→克隆的 #81224（8 火箭巢）或 #81992；看炸弹组。 | 若 Bomb 改火箭荚舱 → M2 选 BombPylonSet；否则 M2 可能走 Default（原版同对象）。 |
| **MP-T4** | 克隆 AH-64 的 #74573 与 #89863（+模板 #100195/high #106223/mesh #109393）；克隆 DPS 的 IsPod 由 True→False（另组删 IsPod）；接入 clone.Pod。另反向：克隆 #81223 加 IsPod=True 当 A-10 Default。 | 若火箭巢外观改变/消失 → IsPod 是渲染/选套开关；若不变 → 可能只影响摆放或当前未用。 |
| **MP-T5** | 克隆 A-10 整链与两套 multi（M1=三字段全指 #81224 克隆；M2=原样 #81223 克隆）；A 组只改 conn.PylonSet→M1、B 组只改 generator.Pylons→M1。 | 若单独改一侧也换外观 → 两入口都读/并集；若只有一侧生效 → 另一入口可能冗余。 |
| **MP-T6** | 克隆 A-10 的 #59051 与 #81223（7 模板）；A 删 clone.Pylons[0]（Pylone_1）、B 反转列表、C 把 Pylons[0] 换成 #81224 的 Roquettes_4 模板。 | 若只某一站位少/变/换位 → 列表对应硬点；若无关 → 每站用整套或顺序无意义。 |
| **MP-T7** | 克隆 BMP1P #18753 的 #60237，删 clone.DefaultPylonSet（另组尝试置 null）；看 `Pylone_ATGM` 是否消失/回退 #81223/加载失败。 | 判三字段是否必填、缺省回退规则（原版 7/7 全填，无样本）。 |
| **MP-T8** | 克隆 AH-64 Pod 模板 #100195、high #106223、mesh #109393、selector #102871 → selM（HighLimit 20000→1000、HighLimitFar 60000→2000）；克隆 DPS #89863，令其 Pylons[0]→克隆模板，接入 clone.Pod；镜头由近拉远。 | 若近处可见、超过 ~1000–2000 后消失/换 none → 距离阈值；若不变 → limit 另有语义。 |
| **MP-T9** | 克隆 A-10 整链（multi #59051、DPS #81223/#81224、15 模板、15 high、15 网格；#102871/#94254/#18565 共享）。A 组按原版登记 TOPO（multi/DPS/mesh 顶层）；B 组漏网格或全不登记。 | A 应外观一致；B 若丢模型/异常 → 说明 TOPO 登记是克隆必需（对照 TMissileCarriageConnoisseur 的观察）。 |

## 9. 未决问题（open_questions）

1. **三套子集的运行期选择键**：WeaponInfo.MountingType（Steam：null=anywhere、1=Rocket Pods、2=Air to Ground；数据 1↔火箭巢 81/81、2↔炸弹 93/93 且都在 #59051）、MissileType、挂点列，还是引擎按 IsPod 自选？#60237 的 Default=IsPod=True 打破了简单规则。
2. **IsPod 的真实作用**：渲染分组、摆放、选套过滤器、还是纯资产标签？为何 #81223 缺省而另 7 个 True？缺省是否 False？无显式 False 样本。
3. **conn.PylonSet 与 generator.Pylons 谁是权威**：原版 382/382 同对象、#60237 43 个宿主只有 conn；两处都被读吗？（MP-T5）
4. **Pylons[] 与硬点/挂架站位的对应**：长度 1–8 是否就是站位数、顺序有没有意义、同模板能否被多个硬点复用？7 个 Pylone_1..7 怎么服务 425 个不同单位/舰船/车辆？
5. **BombPylonSet 的独立作用**：7/7 都是 #81223，与 6/7 的 Default 同对象；只有 #60237 的 Default≠Bomb 才可能看出差别。为何原版没有专用炸弹挂架网格？
6. **#60237 的异常**：唯一 Default≠Bomb 的 multi，43 个宿主全无 generator 且都是反坦克导弹/舰船（BMP1P、Udaloy II 等）；一个 `Pylone_ATGM` 模板如何服务各种载具（每车一个？每弹一个？）
7. **selector 的 HighLimit/HighLimitFar 语义**：22/22 共用 #102871、无 PhysicalProperty；距离阈值？单位是什么？high/none 之外是否还有别档？
8. **TOPO 登记分组是否必须**：multi/DPS/selector/网格在顶层，模板/high 描述符不在；克隆时漏登记会怎样（MP-T9）。
9. **字段缺省/置空**：原版 7/7 全填、无 null/省略样本；删 Default/Pod 会回退还是失败（MP-T7）。
10. **#81223 的 IsPod 缺失**是资产疏漏还是刻意？给它补 True 是否改任何行为（MP-T4 反向）。
11. **MountingType 的 'Air to Ground' / 'inner' / '内置' 三说**都未证实；它是选 TMultiPylonSet，还是选硬点/挂架槽位？
12. **RTTI 没有方法名/调用点**：只能证明 `TMultiPylonSet` 类型与 field traits 存在；未来有 PDB 才能确认谁消费三选一与 IsPod。

## 10. 证据与来源

### 10.1 本轮只读重算（数据）

- 126,019 对象 / 375 类；`TMultiPylonSet` 7（class 180）、`TDepictionPylonSet` 8（class 208）、`TDepictionPylonSelector` 1（class 228）、`TDepictionTemplate` 5,175、`TDepictionDescriptor` 15,909、`TResourceMultiMaterialMesh` 10,871。
- class 180 仅 3 字段（1086/1087/1088），7/7 全填 21/21，实例属性顺序一致；无 ClassNameForDebug；7/7 在 TOPO。8 DPS 中 7 个写 IsPod=True、#81223 缺省；22 模板/高模描述符/网格/selector 的完整分布见 §3 与 JSON `data_profile`。
- 入边 871 = 489 conn + 382 gen；出边 21 → DPS；实际 8 个 DPS 目标。全部数字由 `core/ndf_explore.Model` / `core/ndf.py` 递归扫描重算，并交叉核对前批深档。

### 10.2 仓库内文件

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2–§3
- `data/reports/schema_reference.json` → `TMultiPylonSet`（objects 7；三字段各 7/7）、`TDepictionPylonSet`（objects 8；Pylons 8/8、IsPod 7/8）、`TDepictionPylonSelector`（objects 1）
- `docs/UNIT_SCHEMA.md` L414、L419；`docs/modules/01-weapons.md`（PylonSet 7 共享）；`docs/modules/03-visual.md` L106
- `docs/modules/deep/TMissileCarriageConnoisseur.{json,md}` §2.3；`TMissileCarriageSubDepictionGenerator.{json,md}`；`TMissileCarriageModuleDescriptor.{json,md}`；`TMissileCarriageWeaponInfo.{json,md}`；`TDepictionMissileSelector.md`；`TDepictionTemplate.md`
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_KJ2000_CHI.unit.wsd` L371–599、L710（TMultiPylonSet toplevel、Bomb=&object_77、conn.PylonSet=&object_76）；`XJU9_J20_CHI.unit.wsd` L448–673、L784
- `archive/research/rd_mod-src/development/logs/2026-12-08-model-refinement.md` L31（挂架外形来自 PylonSet）
- `archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h` L231–237；`GraphEquivalence.h` L93、L392–430、L490–507
- `archive/shelved/reverse_engineering/re_rtti.txt` L6179–6182、L8585、L6143、L6205（TMultiPylonSet/TDepictionPylonSet/TPylonSet 符号）
- `archive/shelved/bigmek_data/schema/class_schema_all.json` TMultiPylonSet（7/3）、TDepictionPylonSet（8/2）；`property_classification.json`（weapon / visual_audio）
- `archive/shelved/docs/archive/BIGMEK_PLAN_rounds1-24.md` L241–247（对象图）

### 10.3 社区与查空记录

- Steam「help for modding」：<https://steamcommunity.com/app/251060/discussions/0/558752450924292432/> — web_search 摘要给出 `MountingType = Determines which pylons should be used. null = anywhere, 1 = Rocket Pods, 2 = Air to Ground`；本轮 web_fetch 直连 10s 超时。**未提 TMultiPylonSet / DefaultPylonSet / IsPod。**
- TK3600 Wargame-Red-Dragon modding wiki → TK3600's cheat sheets：<https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600%27s-cheat-sheets> — 仅 `mounting type 2 = inner`（同批深档转录）。
- WGRD Mod Toolkit（`archive/research/WGRD-Mod-Toolkit-src`）：全部参数文档与源码 grep `TMultiPylonSet|PylonSet|DepictionPylon|IsPod` **0 命中**；`parameters/mounts-loadouts.md` 只有通用的 “Connectors and pylon behavior” 段（Normal / Mesh 等 connector 控件，不是本类）。
- web_search 2026-12-21：`"TMultiPylonSet"`、`"DefaultPylonSet" "PodPylonSet" Wargame Red Dragon`、`Wargame Red Dragon modding IsPod pylon set` — 无本类专门资料（仅有 Steam 帖的 MountingType 摘要相关）。
- 旧浅层参考：`docs/modules/01-weapons.md` L210、`docs/modules/03-visual.md` L106、`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md`（旧统计 7 个 / 550 units_using，与本次 host 精确值 489 不同；本档以真实单位反查为准）。
