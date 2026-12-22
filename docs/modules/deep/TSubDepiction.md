# TSubDepiction · 子外观（附加件）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-subdepiction` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 取值 / 引用）· 运行时语义见 §11
>
> 机器可读版：`data/modules/deep/TSubDepiction.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读全量重算）+ `data/reports/schema_reference.json`。本轮未启动游戏；10 条实验全部 `not_run`（§12）。
>
> Timeline：tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375`

## 0. 一句话

**`TDepictionTemplate.SubDepictions` 里的一项「静态附加外观槽」**：它只有 `Depiction`（→ 另一张完整的 `TDepictionTemplate`）、`Anchor`（骨架节点名）和 `IdName`（命名子外观）3 个字段，自身没有 Selector、没有 mesh、没有 Actions。

**382 个实例 = 279 个起落架 + 103 个锚点（42 乘员体表 + 61 手持武器）**。全库入边只有 `TDepictionTemplate.SubDepictions`（1,209 条，来自 737 个宿主模板）；出边只有 `TDepictionTemplate.Depiction`（382 条，365 个不同目标）。378/382 被引用，4 个无主。

- 279 个起落架：`IdName='Landing Gear'`、目标模板 279/279 用 `TDepictionMissileSelector #100743`（`PhysicalProperty='InShowRoom'`、high/none），并与 279 个 `TMouvementHandlerAirplaneDescriptor.LandingGearSubDepictionName='Landing Gear'` 一一对上。
- 103 个锚点：`Anchor`（9 个骨名）、目标模板 103/103 用 `TLodSelector #94256`（high/mid/low/none）：25 张乘员体表模板（SkeletalAnimation operator）+ 61 张手持武器模板（`[weapon,N]` Actions）。
- **T-34 #19914 没有 SubDepictions**（主模板 #53658 无此字段）；典型样本用 A-10 #20557、F-4D #20643、AR59_M40A1_ITA #18699、Unit_Riflemen #19752。

## 1. 在对象图里的位置

```text
TUniteAuSolDescriptor Unit_A10_Thunderbolt_II #20557
└ Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #32299
  └ Depiction → TTimelyReceiverFactoryCarrier #45196
    └ DepictionTemplate → TDepictionTemplate #56838
      ├ SubDepictions[0] → TSubDepiction #77137   { IdName="Landing Gear" }
      │   └ Depiction → TDepictionTemplate #91306
      │       ├ Selector → TDepictionMissileSelector #100743
      │       │     PhysicalProperty="InShowRoom"; HighLimit 1000000; HighLimitFar 1000001
      │       ├ DepictionAlternatives[0] high → TDepictionDescriptor #100741
      │       │     └ MeshDescriptor → TResourceMultiMaterialMesh #106654
      │       │           GameData:/Assets/3D/Units/US/Avions/A10_Thunderbolt_II/A10_Thunderbolt_II_train.Ase2NdfBin
      │       └ DepictionAlternatives[1] none → TDepictionDescriptor #100742  (全库共享哨兵)
      └ SubDepictions[1] → TSubDepiction #74519   { Anchor="Pilot" }
          └ Depiction → TDepictionTemplate #89825
              ├ Selector → TLodSelector #94256
              ├ DepictionAlternatives[high #100163, mid #100164, low #94633, none #94254]
              │     high / mid 都 → TResourceMultiMaterialMesh #106208
              │     GameData:/Assets/3D/Units/US/Infanterie/US_Marines/Pilote.Ase2NdfBin
              └ Operators[0] → TCosmeticSkeletalAnimationOperatorDesc #100165
                    OperatorId="biped"; DefaultAnimationKey="STAND"; AnimationFastAccessor #106209
```

步兵手持武器的另一条入口（**不是** ApparenceModel，而是 GroupeCombat）：

```text
Unit_Riflemen #19752
└ Modules["GroupeCombat"] → TModuleSelector #27690
  └ Default → TGroupeCombatModuleDescriptor #40734
    └ GfxWeaponModels → TWeaponModelHolder #52883
      ├ GfxWeaponModel → carrier #69282 → TDepictionTemplate #87160（自身 mesh = Riflemen.Ase2NdfBin）
      │    └ SubDepictions: #98730 Arme_1 → #105514 (M16; Actions [weapon,1])
      │                     #98731 Arme_1 → #105515 (M16; Actions [weapon,3])
      └ GfxSecondaryWeaponModel → carrier #69283 → TDepictionTemplate #87161（同 Riflemen mesh）
           └ SubDepictions: #98735 Arme_2 → #105519 (M72_LAW; Actions [weapon,2])
                            #98736 Arme_1 → #105520 (M60; Actions [weapon,4])
```

**这个类本身是「叶子指向」的中继，不参与 LOD 计算**：它的 `Depiction` 目标才是 `DepictionAlternatives → Descriptor → Mesh`、`Selector`、`Operators`、`Actions` 的真正宿主。目标模板 365/365 都没有 `SubDepictions` / `SubDepictionGenerators`。

## 2. 声明属性与 382 实例数据

类声明 **3 个属性**（`class_id=186`，实例 id 59727–114630；与 `data/reports/schema_reference.json` objects=382 / 3 props 一致）：

| 属性（PROP id） | 类型 | 填充 / 382 | 取值 |
|---|---|---:|---|
| **`Anchor`** (1107) | `TableString` | 103（26.96%） | `Arme_1` 60、`Driver` 17、`Driver_2` 7、`Tireur_1` 7、`Tireur_Debout` 7、`Tireur_2` 2、`Pilot` 1、`Pilot2` 1、`Arme_2` 1 |
| **`Depiction`** (1108) | `ObjectReference → TDepictionTemplate` | 382（100%） | 365 个不同目标（279 起落架 + 86 锚点模板） |
| **`IdName`** (1126) | `TableString` | 279（73.04%） | 唯一值 `'Landing Gear'` 279/279 |

- **属性组合只有 2 种**：`{Anchor, Depiction}` 103；`{Depiction, IdName}` 279。**both=0、neither=0**。
- **没有** `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId` / `Selector`（均 0）——对象页无名字，只能按 id、父模板、Anchor/IdName 或目标 mesh 定位。
- TOPO：**103/103 个 Anchor 条目 top=True；279/279 个 IdName 条目 top=False**（详见 §9 坑 9、§11 #3）。TOPO 不是引用边，含义未解。
- id 范围：全部 59727–114630；`IdName` 条目 77137–113444；`Anchor` 条目 59727–114630（含 4 个无主，见 §6.5）。

### 2.1 两种互斥形态（按 key 汇总）

| key | 实例 | 被宿主模板引用 | 目标模板 | 可达单位 | TOPO top=True | 目标模板特征 |
|---|---:|---:|---:|---:|---:|---|
| `IdName:Landing Gear` | 279 | 279 | 279 | 279 | 0 | `TDepictionMissileSelector #100743`，high/none；`DepictionAlternatives[1]` 全是 `#100742` |
| `Anchor:Pilot` | 1 | 392 | 1 (#89825) | 392 | 1 | `TLodSelector #94256`，4 档；乘员体表，1 个 biped SkeletalAnimation operator |
| `Anchor:Pilot2` | 1 | 163 | 1 (#89825) | 163 | 1 | 与 Pilot 共用目标模板 |
| `Anchor:Driver` | 17 | 277 | 17 | 277 | 17 | 25 张体表模板中的 17 张 |
| `Anchor:Driver_2` | 7 | 9 | 7 | 9 | 7 | 体表 |
| `Anchor:Tireur_1` | 7 | 16 | 7 | 16 | 7 | 体表 |
| `Anchor:Tireur_2` | 2 | 7 | 2 | 7 | 2 | 体表 |
| `Anchor:Tireur_Debout` | 7 | 5 | 7 | 5 | 7 | 体表 |
| `Anchor:Arme_1` | 60 | 60 | 60 | 46 | 60 | 手持武器，`[weapon,N]` Actions |
| `Anchor:Arme_2` | 1 | 1 | 1 | 1 | 1 | 手持武器（Unit_Riflemen 的 M72_LAW） |

- 按 key 汇总合计 **382 个对象 / 1,209 条引用**：`279 + 392 + 163 + 277 + 9 + 16 + 7 + 5 + 60 + 1 = 1,209`。
- 单位数（按 anchor 去重并集，共 724）：Pilot 392、Pilot2 163、Driver 277、Arme_1 46、Tireur_1 16、Driver_2 9、Tireur_2 7、Tireur_Debout 5、Arme_2 1。
- 起落架单位全为固定翼（Factory 7 空军 264 + Factory 12 海军 15）；**没有**其它 Factory 的起落架。

### 2.2 入度 / 共享

- 入边 **1,209** 条，唯一来源 `TDepictionTemplate.SubDepictions`；737 个宿主模板，List 长度 **1:334、2:334、3:69**。
- 378/382 被引用；**入度 = 宿主模板数 = 可达单位数**（378/378 逐一相等，因为 737 个宿主模板每个只归属 1 个单位）。
- 入度分布：`1→353、2→4、3→1、6→1、7→3、9→1、10→1、12→2、13→2、14→3、18→1、19→1、26→1、31→1、58→1、163→1、392→1`。**25 个共享（覆盖 856 条引用），353 个独享**。

| 共享 TSubDepiction（Top） | Anchor | 引用 |
|---|---|---:|
| #74519 | Pilot | 392 |
| #74520 | Pilot2 | 163 |
| #59980 | Driver | 58 |
| #60086 | Driver | 31 |
| #61112 | Driver | 26 |
| #63043 | Driver | 19 |
| #60712 | Driver | 18 |
| #62315 / #62404 / #63645 | Driver | 14 each |
| #59727 / #60003 | Driver | 13 each |
| #61372 / #63009 | Driver | 12 each |
| #61137 | Driver | 10 |
| #60037 | Driver | 9 |
| #60956 / #62217 / #63973 | Tireur_1 / Driver / Driver | 7 each |
| #62923 | Tireur_2 | 6 |
| 其余 5 个共享（#60690 3；#60867 / #61172 / #63209 / #63574 各 2） | Driver_2 / Tireur_1 / Tireur_1 / Tireur_Debout / Tireur_1 | 3–2 |

> 完整 25 个共享清单可由 JSON `data_profile.inbound` 与 `by_key` 还原；上表已覆盖主要对象。

## 3. 宿主模板（谁挂 SubDepictions）

**737 个宿主模板** = 678 个 `TWreckageAndLodSelector` + 59 个 `TLodSelector`；每个模板有且只有 1 个 `TTimelyReceiverFactoryCarrier.DepictionTemplate` 入边。

| Selector 族 | 宿主模板 | 形态 | 上游 owner 字段 |
|---|---:|---|---|
| `TWreckageAndLodSelector` (#58999) | 678 | 399 crew-only + 279 gear+crew | `TApparenceModelModuleDescriptor.Depiction` 678 |
| `TLodSelector` (#94256) | 59 | 59 crew-only | `TWeaponModelHolder.GfxWeaponModel` 46 + `GfxSecondaryWeaponModel` 13 |
| **合计** | **737** | crew-only 458 + gear+crew 279 | — |

- 宿主模板的 List 长度：**1:334、2:334、3:69**。279 个起落架宿主全部同时带乘员（`gear+crew`），**没有 gear-only**。
- 59 个 TLod 宿主模板 ← 46 个 `TWeaponModelHolder`（33 个各 1 个宿主模板，13 个各 2 个）→ 46 个单位。这 59 个模板的 SubDepictions 是全部 **61** 个 `Arme_1/Arme_2` 条目（45 个单位只有 Arme_1，1 个 Unit_Riflemen 有 Arme_1+Arme_2；57 个宿主 1 条、2 个宿主 2 条）。
- 宿主模板与 `SubDepictionGenerators` 的共存：**329/737 宿主有**，408 没有；全库 389 个模板有 generator，其中 329 有 SubDepictions、**60 只有 generator**。279 个起落架宿主中 275 个有 generator、4 个没有。
- **只有 3 种 owner 字段**能到达宿主模板：`TApparenceModelModuleDescriptor.Depiction` 678、`TWeaponModelHolder.GfxWeaponModel` 46、`TWeaponModelHolder.GfxSecondaryWeaponModel` 13。TLod 宿主模板的 GfxWeaponModel 46、GfxSecondaryWeaponModel 13 之和 = 59，正好覆盖全部 TLod 宿主。

### 3.1 单位可达（反图 BFS，仅计 `TUniteAuSolDescriptor`）

- **724 个单位**可达：711 个单位 1 个宿主模板、13 个单位 2 个宿主模板（12 个 Italian 单位 + `Unit_Riflemen`）。
- 按 Factory：**7:264、8:108、3:86、10:69、13:69、11:66、6:38、12:24**。
- 起落架单位 279 = 7:264 + 12:15；**279 个固定翼单位全有起落架**（且每架至少有 Pilot 或 Pilot2）。其余 445 个单位无起落架（crew-only）。
- **46 个单位有 `Arme_*` 锚点**：Factory 6:38、10:6、3:2。其中 45 个只有 Arme_1、Unit_Riflemen 同时有 Arme_1+Arme_2。
- 单位锚点集合分布（全部 724 个，合计 724）：

| 单位拥有的子外观 key 集合 | 单位数 |
|---|---:|
| Driver | 257 |
| GEAR + Pilot | 211 |
| Pilot + Pilot2 | 95 |
| GEAR + Pilot + Pilot2 | 68 |
| Arme_1 | 45 |
| Pilot | 18 |
| Driver + Driver_2 | 8 |
| Driver + Tireur_1 | 7 |
| Tireur_1 + Tireur_2 | 7 |
| Driver + Tireur_Debout | 4 |
| Tireur_1 | 2 |
| Driver + Driver_2 + Tireur_Debout | 1 |
| Arme_1 + Arme_2 | 1 |

## 4. 与相邻类的关系（点名回答）

### 4.1 `TDepictionTemplate.SubDepictions`（唯一入边）

只有 `TDepictionTemplate.SubDepictions`（`List<ObjectReference → TSubDepiction>`，PROP id 885）指向本类。全库 126,019 个对象所有 `ObjectReference`（含 List / MapList / Map 递归）反扫，**没有第二类 / 字段**指向 TSubDepiction；也没有 TSubDepiction 到其它类的引用（除 `Depiction`）。
读取方向：`TDepictionTemplate（宿主） → SubDepictions[] → TSubDepiction → Depiction → TDepictionTemplate（目标）`。WRG-Patcher 的 `RenderRules.h` L224/L229 也以这两条路线登记；`GraphEquivalence.h` L92 把 TSubDepiction 列入。

### 4.2 `TDepictionMissileSelector`（只在目标模板上）

- 全库 55 个 `TDepictionMissileSelector`：**54 个**给 1,824 个 `TMissileCarriageSubDepictionMissileInfo.Depiction` 的弹体模板（`PhysicalProperty='tourelle{W}_missile_{M}'`，HighLimit 20000 / HighLimitFar 60000）；**1 个 #100743** 给 279 个起落架 `TSubDepiction` 的目标模板（`PhysicalProperty='InShowRoom'`、HighLimit 1000000、HighLimitFar 1000001，high/none）。
- 其余 103 个锚点目标模板全部用全库共享的 `TLodSelector #94256`（HighMidLimit 20000 / MidLowLimit 125000 / LowNoneLimit 250000，high/mid/low/none）。
- **TSubDepiction 没有 Selector 字段**；Selector 在 `Depiction → TDepictionTemplate.Selector` 上。

### 4.3 `TMissileCarriageSubDepictionGenerator`（兄弟字段，不是同一条链）

- `TDepictionTemplate` 有两个并列 List：`SubDepictions`（→ TSubDepiction，1,209 条 / 737 模板）与 `SubDepictionGenerators`（→ TMissileCarriageSubDepictionGenerator，389 条 / 389 模板）。
- **没有任何 ObjectReference 连接 TSubDepiction ↔ generator**；二者只是同一模板上的兄弟字段：**329 个模板同时有两者**；60 个模板只有 generator；279 个起落架宿主中 275 个也有 generator（4 个没有）。
- generator 管导弹挂架 / 逐枚导弹：`MissileCarriageConnoisseur`、`Pylons → TMultiPylonSet`、`Missiles[] → TMissileCarriageSubDepictionMissileInfo → 弹体 TDepictionTemplate → TDepictionMissileSelector(tourelleN_missile_M)`。**逐枚导弹显隐不是 TSubDepiction 的活**。
- 两者共用的只是「都在 TDepictionTemplate 上挂附加外观」这一层概念，以及 `TDepictionMissileSelector` 这个类（54 个给导弹、#100743 给起落架）。

### 4.4 `TWeaponModelHolder`（TLod 宿主模板的上游）

- `TWeaponModelHolder` 是 `TGroupeCombatModuleDescriptor.GfxWeaponModels` 单值引用（不是 List）的步兵外观持有者：4 字段 `GfxWeaponModel` / `GfxSecondaryWeaponModel` / `GroupDepiction` / `DefaultMultiRenderTypeMaterialPack`。
- 全库 **372** 个 holder；其中 **46** 个的 GfxWeaponModel(46) / GfxSecondaryWeaponModel(13) carrier 指向 59 个 TLod 宿主模板 → 这 59 个模板的 SubDepictions = 全部 61 个 Arme_1/Arme_2 条目。**46 个 holder = 46 个带 Arme_* 锚点的单位**（33 个 1 宿主模板、13 个 2 个）。
- 其余 326 个 holder 的模板没有 SubDepictions。`TWeaponModelHolder` 引用的是 carrier→**宿主模板**，**不直接引用 TSubDepiction**。
- 注意：59 个 TLod 宿主模板中 **57 个自带 Actions**；只有 `Unit_Riflemen` 的 `#87160/#87161` 两个自己无 Actions，其 4 个 Arme 目标模板带 `[weapon,1]`（M16）、`[weapon,3]`（M16）、`[weapon,2]`（M72_LAW）、`[weapon,4]`（M60）。`TGroupeCombatModuleDescriptor` 深档也记了「Unit_Riflemen 两个模板 Actions 全空仍是 ShowInMenu=True 的数据」。

### 4.5 `TMouvementHandlerAirplaneDescriptor`（按名字的软匹配）

- 该类 **279** 个实例，`LandingGearSubDepictionName` **279/279 = 'Landing Gear'**；279 个 handler 的可达单位集合与 279 个起落架 TSubDepiction 宿主单位集合**完全相等**（缺失 0、额外 0）。同批 handler 还有 `LandingGearOutPhysicalPropertyName='InShowRoom'` 279/279、`FrontLandingGearMeshNodeName='Train_Avant'`、`BackLandingGearMeshNodeName='Train_Arriere'`。
- 全库字符串 `'Landing Gear'` 只出现在两处：`TSubDepiction.IdName`（279）与 `TMouvementHandlerAirplaneDescriptor.LandingGearSubDepictionName`（279）。这是「按名查找」的强旁证，但**不是 ObjectReference，匹配代码未反汇编、未实测**（见 §11）。

### 4.6 其它

- `TDepictionDescriptor`：TSubDepiction 不直接指 descriptor；只经目标模板的 `DepictionAlternatives`。目标模板的 sentinel：#100742（none，2,103 个父模板）、#94254（none，103 条 Anchor）、#94633（low，42 条 Anchor，全库被 25 个 TLod 父模板用）。
- `TGroupeCombatModuleDescriptor`：步兵路径「单位 → GroupeCombat selector → GC → GfxWeaponModels → TWeaponModelHolder → carrier → TLod 宿主模板 → SubDepictions（Arme 武器）」；不是单位直挂 TSubDepiction。
- `TDepictionTemplate` / `TDepictionDescriptor` / `TResourceMultiMaterialMesh` / `TTimelyReceiverFactoryCarrier`：结构与共享见 §3、§5。
- 无任何 `TMissileCarriage*`、`TWeaponManager*`、`TMountedWeaponDescriptor`、`TAmmunition` 指向 TSubDepiction 的引用边。

## 5. 目标模板：365 个，279 起落架 + 86 锚点

| 项目 | 起落架（279 目标） | 锚点（86 目标，103 条） |
|---|---|---|
| Depiction 引用 | 279（每条目标各 1） | 103 条 → 86 个；13 个共享模板共 17 条重复 |
| Selector | `TDepictionMissileSelector #100743` 279 | `TLodSelector #94256` 103 |
| Alternatives 长度 | 2（high / none） | 4（high / mid / low / none） |
| high descriptor | 279 个互异 | 103 次 → 79 个不同（15 个共享） |
| mid descriptor | — | 103 次 → 79 个不同 |
| low descriptor | — | 103 次 → 62 个不同：`#94633` ×42 + 61 个武器 low |
| none descriptor | `#100742` ×279 | `#94254` ×103 |
| mesh 对象 | 279 个互异 | 201 个不同 |
| 不同 FileName | 204 | 34 |
| UsefulnessMask | 262145 ×278、262146 ×1 | 524289 / 524290 |
| Actions | 0 | 61 个模板各 1 条 `[weapon,N]` → TCompositeHappening |
| Operators | 0 | 25 个模板各 1 个 biped SkeletalAnimation operator |

- 起落架 FileName 全为 `*_train.Ase2NdfBin`。Top：`F16_Fighting_Falcon_train` 7、`F4J_Phantom_II_train` 7、`Northrop_Freedom_Fighter_train` 6、`Su27_Flanker_train` 4、`AV8_Harrier_train` 3、`DAN/NOR F16..._train` 各 3、`Netz_train` 3、`FA18_Hornet_train` 3、`J22_Orao_train` 3、`J35FS_train` 3、`JH7_Xian_train` 3。
- 唯一 mask 异常：**Unit_Yak38M #20825** 的起落架目标 `#93980`、high descriptor `#102738`、子件 `#80955`、宿主 `#58834`，UsefulnessMask=**262146**（其余 278 个 262145）。
- 锚点目标 FileName（34 种）Top：`MG42_59` 36 次（含 high/mid/low 档引用）、`Vektor_R1` 24、`Beretta_M38` 24、`AR70_90` 15、`BM59_TA/BM59` 各 12、`Vektor_R5/R4` 各 12、`AK47` 9、`M16` 9、`Driver_URSS/FIN` 各 8。
- 锚点目标的 13 个共享模板（全是乘员体表，不是武器）：
  - `#89825` ← Pilot #74519、Pilot2 #74520（2）
  - `#81902` ← Driver #60086、Driver_2 #60690、Tireur_1 #60956、Tireur_2 #62923（4）
  - `#86758` ← Tireur_1 #68611、Tireur_2 #68612、**无主** Driver #114617（3）
  - `#83625` ← Driver #63043、Tireur_1 #63574、Driver_2 #70094（3）
  - `#81681` ← Driver #59727、Driver_2 #68684（2）
  - `#81831` ← Driver #59980、Driver_2 #65355（2）
  - `#81867` ← Driver #60037、Driver_2 #69791（2）
  - `#82249` ← Driver #60712、Tireur_1 #60867（2）
  - `#82459` ← Driver #61112、Tireur_1 #61172（2）
  - `#82476` ← Driver #61137、Driver_2 #72777（2）
  - `#83251` ← Driver #62404、Tireur_1 #68128（2）
  - `#83604` ← Driver #63009、Tireur_1 #67670（2）
  - `#84224` ← Driver #63973、Driver_2 #64736（2）
- 目标模板 body/weapon 分工：**25** 个乘员体表模板各 1 个 `TCosmeticSkeletalAnimationOperatorDesc`（OperatorId='biped'）；**61** 个手持武器模板各 1 条 `Actions [weapon,N]`（N=1:46、4:13、3:1、2:1）。目标模板 0 个带 SubDepictions / SubDepictionGenerators / Constants。

## 6. 典型样本（全值）

### 6.1 起落架 · A-10 `#20557` / 宿主 `#56838` / 子件 `#77137`

| 项 | 值 |
|---|---|
| TSubDepiction #77137 | `IdName="Landing Gear"`、`Depiction → #91306` |
| 目标模板 #91306 | 仅 `DepictionAlternatives` + `Selector`；Selector #100743 = TDepictionMissileSelector |
| Selector #100743 | HighLimit 1000000.0；HighLimitFar 1000001.0；PhysicalProperty `InShowRoom`；Camera TRAN[3] DefaultWorld；CameraMoverManagerModernWarfare TRAN[93] CommonTexture_MotherCountryFlag_RFA |
| Alternatives | `high` #100741 → mesh #106654 → `GameData:/Assets/3D/Units/US/Avions/A10_Thunderbolt_II/A10_Thunderbolt_II_train.Ase2NdfBin`，mask **262145**；`none` #100742（无 MeshDescriptor） |

### 6.2 飞行员 · 同宿主 `#56838` / 子件 `#74519`

| 项 | 值 |
|---|---|
| TSubDepiction #74519 | `Anchor="Pilot"`、`Depiction → #89825`；引用 392 次 |
| 目标模板 #89825 | `DepictionAlternatives` + `Operators` + `Selector`；Selector **#94256** TLodSelector |
| Alternatives | `high` #100163→mesh #106208（mask 524289）；`mid` #100164→**同一 mesh #106208**；`low` #94633（共享，RequireOthersSkeleton=True，无 mesh）；`none` #94254（共享，RequireOthersSkeleton=True） |
| mesh FileName | `GameData:/Assets/3D/Units/US/Infanterie/US_Marines/Pilote.Ase2NdfBin` |
| Operator | #100165 TCosmeticSkeletalAnimationOperatorDesc：OperatorId `biped`、DefaultAnimationKey `STAND`、AnimationFastAccessor #106209、Camera TRAN DefaultWorld |

> 同模板 #89825 也被 `Pilot2 #74520` 引用（163 次）；F-4D `Unit_F4Ds_ROK #20643` 的宿主 `#57481` 是完整三件套 `GEAR + Pilot + Pilot2`。

### 6.3 驾驶员 · `Unit_AR59_M40A1_ITA #18699` / 宿主 `#47706`（TWreckage selector #58999）/ 子件 `#59727`

- 宿主 #47706：6 档 mesh（AR59_M40A1 高/中/低 + 3 个 wrecked 复用同一组 mesh），`SubDepictions = [#59727]`。
- #59727：`Anchor="Driver"` → `#81681`（TLodSelector #94256）→ high #94631 / mid #94632 → mesh #103330 `GameData:/Assets/3D/Units/ITA/Infanterie/FANTARIA/Driver_ITA.Ase2NdfBin`（mask 524289）；low #94633、none #94254；operator #94634（biped/STAND）。
- 同模板 #81681 还被 `#68684 Driver_2` 引用（共享）。

### 6.4 步兵手持武器 · `Unit_Riflemen #19752`

| 宿主模板 | 子件 | Anchor | 目标模板 | 目标 mesh（high/mid/low） | Actions |
|---|---|---|---|---|---:|
| #87160（GfxWeaponModel） | #98730 | Arme_1 | #105514 | #109239/109240/109241 → M16.Ase2NdfBin | `[weapon,1]` → #94281 |
| #87160 | #98731 | Arme_1 | #105515 | #109242/109243/109244 → M16.Ase2NdfBin | `[weapon,3]` → #94283 |
| #87161（GfxSecondaryWeaponModel） | #98735 | Arme_2 | #105519 | #109245/109246/109247 → M72_LAW.Ase2NdfBin | `[weapon,2]` → #94522 |
| #87161 | #98736 | Arme_1 | #105520 | #109248/109249/109250 → M60.Ase2NdfBin | `[weapon,4]` → #94616 |

- 两支宿主模板自己的 mesh 都是 `Riflemen.Ase2NdfBin`（high/mid/low 同 FileName，3 个不同 mesh 对象；none 无 mesh）。
- 两支宿主模板**自身没有 Actions**；上面 4 个目标模板各带 `[weapon,N]`，覆盖 1..4。这是全库唯一「TLod 宿主无 Actions」的 2 个，即 59 个 TLod 宿主中只有它俩。
- #87160 同一宿主模板有 2 条 Anchor=Arme_1（M16 ×2），#87161 有 Arme_2+Arme_1。**重复 Anchor 的解析规则未测**（§11 #6）。

### 6.5 4 个无主 TSubDepiction

| id | Anchor | Depiction | 目标模板情况 |
|---:|---|---:|---|
| 114617 | Driver | #86758 | **#86758 仍在用**：还被 #68611 Tireur_1、#68612 Tireur_2 引用（POL Driver_POL 模板）；114617 是多出来的无主 Driver 条目 |
| 114618 | Tireur_Debout | #114619 | 目标模板、operator #114620、accessor 链均仅由它可达；无单位可达（晚出乘员链） |
| 114624 | Tireur_Debout | #114625 | 同上；operator #114626 |
| 114630 | Tireur_Debout | #114631 | 同上；operator #114632 |

> `TResourceAnimationMapHolder` 深档把 `#114619/#114625/#114631 ← TSubDepiction #114618/#114624/#114630` 记为「3 个晚出乘员链，无单位可达」。它们不算「死模板」（depiction 有 1 条入边），只是没被任何宿主模板的 SubDepictions 挂上。

## 7. 共享 / 修改前必须克隆的清单

| 对象 / 数量 | 被引用 | 说明 |
|---|---:|---|
| TSubDepiction #74519 / #74520（Pilot/Pilot2） | 392 / 163 | 同一对象被 392 个飞机/直升机模板引用；改 Anchor 或 Depiction 会波及全部 |
| TSubDepiction #59980 / #60086 / #61112 等 Driver | 58 / 31 / 26 | 25 个共享 TSubDepiction 占 856 条引用 |
| 目标模板 #89825（Pilot/Pilot2）等 13 个 | 2–4 | 17 条重复；#81902 被 4 条引用 |
| `TDepictionMissileSelector #100743` | 279 | 起落架专用选择器（InShowRoom）；不要原地改 |
| `TLodSelector #94256` | 103 条 Anchor 引用（全库 828 模板） | 选择器本身共享 |
| `TDepictionDescriptor #100742`（none） | 279（全库 2,103，含导弹） | 共享哨兵 |
| `TDepictionDescriptor #94254`（none） | 103 | 共享哨兵（RequireOthersSkeleton=True） |
| `TDepictionDescriptor #94633`（low） | 42 | 共享哨兵（RequireOthersSkeleton=True） |
| 目标模板的 high/mid/low descriptor | 79/79/62 不同（103 条 Anchor 引用） | 25 个体表模板中 13 个共享模板整组共用（如 high #94631）；high 侧共有 15 个 descriptor 对象被多条引用（最多 4 条） |
| `TResourceMultiMaterialMesh` 共享 | 279 个起落架 mesh 各不同、但 204 个 FileName；204 里 7 次同名的 F16/F4J 等；crew 34 个 FileName | 改资源文件字节影响所有同名引用；改 mesh 对象的 FileName 只影响该对象 |
| `TWeaponModelHolder` 46/372 | — | 59 个宿主模板分布在 46 个 holder（33×1+13×2）；改 holder 内 carrier 会波及整个单位 |
| 固定翼起落架的前后节点名 | 279 | `FrontLandingGearMeshNodeName='Train_Avant'`、`BackLandingGearMeshNodeName='Train_Arriere'` 在 MouvementHandler 上；与起落架子外观一起改 |

**克隆闭合建议**：`TSubDepiction` →（若要改）目标 `TDepictionTemplate` → 要改档的 `TDepictionDescriptor` → `TResourceMultiMaterialMesh`；如需改阈值/键，再 clone `Selector`；如需改骨骼动画再 clone `Operator` → `TUnite_Gdc_AnimationFastAccessor` → 动画链。不要用 `unit_editor clone-module` / `deep_clone.py` 指望自动深拷：`CLONE_CLASSES` 不含这些外观类（见 §9）。

## 8. 怎么用 / 怎么改

1. **定位宿主**：从单位 `Modules["ApparenceModel"] → Depiction → … → TDepictionTemplate`（A-10）或 `Modules["GroupeCombat"] → GfxWeaponModels → TWeaponModelHolder → GfxWeaponModel / GfxSecondaryWeaponModel → … → TDepictionTemplate`（步兵）；在模板上找 `SubDepictions` 字段。**T-34 没有**，不要拿 T-34 当模板。
2. **起落架**：抄 A-10 的 `#77137 → #91306 → high #100741 → mesh #106654` 这一串；保留 `IdName='Landing Gear'`，**不填 Anchor**；目标模板保留 `TDepictionMissileSelector #100743`（PP=`InShowRoom`、HighLimit 1000000/HighLimitFar 1000001，high/none），或 clone 它后改阈值/PP；确保单位的 `TMouvementHandlerAirplaneDescriptor.LandingGearSubDepictionName='Landing Gear'`。要换模型只改克隆 mesh 的 FileName（保留 `*_train.Ase2NdfBin` 命名惯例与 mask 262145）。
3. **乘员/炮手（体表）**：clone 一个 Anchor 条目（Pilot #74519、Driver #59727 等）及其目标（TLodSelector #94256 的四档模板 + descriptor + mesh + SkeletalAnimation operator）。Anchor 写原版 9 个值之一，必须与模型骨架节点严格同名；`high/mid/low` 是否共用 mesh 随原模板（42/103 条 Anchor 引用 high==mid = 全部 25 个体表模板）；改外观前先克隆 13 个共享目标里的那个。
4. **步兵手持武器（Arme）**：用 TLod 宿主模板（如 Unit_Riflemen #87160/#87161）的 SubDepictions，Anchor 写 `Arme_1` / `Arme_2`；目标模板是带 Actions `[weapon,N]` 的武器模板（TLod 4 档），N 与武器挂载的 `EffectTag` 后缀对应（对照 TGroupeCombat / TDepictionTemplate 深档 230/142/0 的覆盖统计）。注意一个宿主里可以出现多条同名 Anchor（#87160 两条 Arme_1）。
5. **克隆方式**：现有 `unit_editor.py` 的 `clone-module` 只深拷自身 props，引用仍指原对象；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含 TSubDepiction、TDepictionTemplate、TDepictionDescriptor、TResourceMultiMaterialMesh、TTimelyReceiverFactoryCarrier，因此整单位深克隆后外观链仍与原件共享。要改外观就自己写闭合克隆（容器克隆见 `core/ndf_build.py`；TDepictionTemplate 深档经验：clone 后逐一重接、验证入边）。
6. **验证清单**：`Depiction` 恰好 1 个目标 TDepictionTemplate；`IdName` 与 `Anchor` 恰好取一个；目标模板有 Selector+DepictionAlternatives；起落架单位有同名 LandingGearSubDepictionName；未改共享对象的计数（#100743 279、#94256 828、#100742 2,103、#94254 850、#94633 25 个父模板）；新增对象后重新统计入边。
7. **UI / 对象页**：TSubDepiction 无名字字段；显示成 `子外观 #id · Anchor=… / IdName=…`；下拉跳 `Depiction` 目标模板；父模板页把它列在 SubDepictions 列表，与 SubDepictionGenerators 分组区分。

## 9. 坑（按踩中概率）

1. **字段误加**：TSubDepiction 只有 3 个声明属性（Anchor / Depiction / IdName），没有 Selector，也没有 mesh。`test_strip_pilots.py` 第 7 行的 `Selector = ('InShowRoom')` 是测试夹具的**合成 WSD**，不是本类 schema；InShowRoom 在目标模板的 `TDepictionMissileSelector #100743.PhysicalProperty`。不要把 Selector 加到 TSubDepiction 上。
2. **两种形态混用**：279 只有 IdName（'Landing Gear'，无 Anchor）；103 只有 Anchor（无 IdName）；没有 both/neither。起落架不要写 Anchor，乘员不要加 IdName。
3. **共享对象先 clone**：Pilot #74519 392 次、Pilot2 #74520 163、Driver #59980 58……25 个共享 TSubDepiction 占 856/1,209 引用。只改 Anchor/Depiction 指针也会改全部宿主。
4. **共享目标模板**：13 个锚点目标被多用（#89825 Pilot/Pilot2；#81902 四条；#86758 三条；#83625 三条），17 条重复；改目标 mesh 前先 clone 目标模板+descriptor+mesh。
5. **共享哨兵 / 选择器**：不要把 #100743、#94256、#100742、#94254、#94633 原地改；#100742 同时是 1,824 个导弹模板的 none。
6. **目标模板是叶子**：365/365 目标模板没有 SubDepictions/Generators；想递归在目标里再挂子件没有原版先例（TSD-10 未测）。
7. **只改 high 不够**：锚点目标 4 档（103/103）；起落架只有 high/none。42/103 条锚点引用 high==mid 共 mesh（全部 25 个体表模板）；61 个武器目标 high/mid/low 通常同 FileName 但不同 mesh 对象。
8. **4 个无主别乱接**：#114617（Driver→#86758，而目标模板在别处被 Tireur_1/Tireur_2 在用——这个 Driver 是多出来的）+ 三个 Tireur_Debout → 晚出 #114619/#114625/#114631（单位不可达）。要接必须先确认动画链完整，别把「无主」当「坏档」。
9. **TOPO**：Anchor 103/103 top=True、IdName 279/279 top=False（100% 相关）。TOPO 不是引用，也不是「是否被引用」；语义未解，克隆时先照抄原对象的 top 状态。
10. **起落架名字软匹配**：`IdName='Landing Gear'` ↔ `LandingGearSubDepictionName='Landing Gear'`（279/279，集合完全相等）；改一边不改另一边是否坏未测；同 handler 的 `LandingGearOutPhysicalPropertyName='InShowRoom'`、`Train_Avant` / `Train_Arriere` 也相关。
11. **固定翼 / 车辆边界**：279 个起落架 = 279 个固定翼（Factory 7:264 + 12:15），全部也有 Pilot/Pilot2；没有「无起落架的固定翼」样本。别给车辆/直升机加 IdName='Landing Gear'。
12. **Anchor ≠ 武器序号**：同一 Anchor 可指不同 `[weapon,N]` 模板（Unit_Riflemen 的两条 Arme_1 是 [weapon,1] 与 [weapon,3]；Arme_2 是 [weapon,2]；另一条 Arme_1 是 [weapon,4]）。而且同一宿主模板里可以有重复 Anchor（#87160 两条 Arme_1）。
13. **TWeaponModelHolder 关系别读反**：TWeaponModelHolder 引用 carrier→宿主模板；不直接引用 TSubDepiction。46 个 holder / 46 个 Arme 单位；其余 326 个 holder 没 SubDepictions。
14. **与 generator 并列**：`SubDepictions` 与 `SubDepictionGenerators` 互不引用；329 模板两者都有、60 只有 generator。逐枚导弹显示不要用 TSubDepiction。
15. **没有名字 / 标识**：无 ClassNameForDebug、_ShortDatabaseName、DescriptorId；对象页/搜索只能靠 id、父模板、Anchor/IdName、目标 mesh。
16. **克隆盲区**：`core/deep_clone.py` 的 CLONE_CLASSES 不含 TSubDepiction/TDepictionTemplate/TDepictionDescriptor/TResourceMultiMaterialMesh（也不含 carrier）；unit_editor clone-module 只拷自身 props；整单位克隆后 SubDepictions 仍指原对象。
17. **Unit_Riflemen 特例**：#87160/#87161 自身无 Actions，4 个 Arme 目标各有 `[weapon,N]`；另 57 个 TLod 宿主自己带 Actions。别据此认为「子件 Actions 一定生效」或「步兵宿主一定没 Actions」（未测）。

## 10. 数据口径与不可靠的旧说法

- **旧浅层 03-visual** 写「737/5,175；1,209 次（382 个 TSubDepiction）」「→ 18,939×TDepictionDescriptor … 1,209×TSubDepiction、389×生成器」，只给了总量；本档拆出：378/382 被引用，279 起落架 + 103 锚点；入度 392 的 Pilot 和 163 的 Pilot2 等。
- **TDepictionTemplate 深档**已注意「4 个未被模板引用的 TSubDepiction」，本档列出它们与 3 条晚出动画链。
- **旧说法「TSubDepiction 只有 Anchor/Depiction/IdName」** 与本轮重算一致；schema_reference 的 `IdName` used=279、`Anchor` used=103 也一致。
- **`Selector` 不是本类字段**（同 TDepictionTemplate / 模型探针 夹具可能造成混淆）。
- **T-34 无本类链**：#53658 无 SubDepictions；724 个可达单位不含 T-34（Factory 9 坦克无 SubDepiction 单位）。

## 11. 未决问题（open_questions，见 JSON 全 13 条）

1. **IdName ↔ LandingGearSubDepictionName 的匹配实现**：是按名查 SubDepictions、handler 主动找模板，还是只是命名槽（引擎硬编码 'Landing Gear'）？改单边、改两边、加第三个值都未测（TSD-02）。
2. **Anchor 解析**：如何匹配骨架节点（大小写、空格、优先哪个骨架）；不存在骨名时是报错、跳过还是落原点；9 个值是否覆盖全部合法名；Arme_1 在骨架 mask 与武器槽两个层面的关系；都未测。
3. **TOPO 关联**：Anchor 103/103 top=True vs IdName 279/279 top=False 的 100% 相关是巧合还是序列化根？克隆时是否必须照抄？未解（TSD-08）。
4. **4 个无主来历**：114617 为什么多出（目标模板在用）；三个晚出 Tireur_Debout 模板是 DLC / 裁掉内容 / 未接线的遗留？是否该接、该删？不知。
5. **子件目标模板 Actions 是否生效**：Unit_Riflemen 两支宿主模板自身无 Actions、4 个 Arme 子件各带 [weapon,1..4]；另外 57 个 TLod 宿主自带 Actions。子件 Actions 是主路径还是冗余？未测（TSD-06）。
6. **重复 Anchor**：Unit_Riflemen #87160 有两条 Arme_1 同锚点；引擎是都渲染、取第一条还是后者覆盖？未测（TSD-07）。
7. **IdName 机制是否通用**：全库只有 'Landing Gear' 一个值；给乘员写 IdName（不写 Anchor）会怎样？给非固定翼加 IdName='Landing Gear' 会怎样？未测。
8. **InShowRoom 语义**：rd_mod 记录「军械库显示、实战飞行隐藏」但没有本工作区实测/反汇编证据；#100743 的 HighLimit 1000000/1000001 + PP='InShowRoom' 如何合成显隐规则未知。
9. **SubDepictions 与 SubDepictionGenerators 共存**：329 个模板两者都有；先后顺序？相互影响？未测。
10. **目标模板 leaf 约束**：0/365 目标有 SubDepictions/Generators；引擎是否允许递归（乘员背后再挂武器）未知（TSD-10）。
11. **Yak-38M 的 mask 异常**：#102738 的 UsefulnessMask=262146（其余 278 个 262145）——差 1 位，原因/含义未解，别当规范。
12. **high/mid mesh 共用**（42/103 条 Anchor 引用、25 个体表模板）是否有意让近/远 LOD 同模；改一个会不会破坏 LOD 语义未知。
13. **Depiction 缺省/类型错误**：无原版样本；缺失时引擎报错还是空外观未知。

## 12. 实验规格（全部 `not_run`；由 lead 统一通道执行，本轮不启动游戏）

| id | 变量 / 做法 | 预期 / 判读 |
|---|---|---|
| **TSD-01** | 克隆 A-10 #20557 的宿主模板 #56838（连 carrier），从 SubDepictions 删 #77137（Landing Gear），保留 Pilot #74519。进兵工厂与对局各看。 | 军械库起落架消失、机身/Pilot 不变 → SubDepictions 是入口。 |
| **TSD-02** | 克隆 A-10 全链：#77137.IdName → 'Landing Gear X'（A）；handler.LandingGearSubDepictionName → 'Landing Gear X'（B）；两边都改（C）。 | A/B 不显示、C 恢复 → 名字匹配；A/B 仍显示 → IdName 只是标签。 |
| **TSD-03** | AR59 #18699 宿主 #47706：Driver #59727.Anchor → 'NoSuchBone'（A）/'Pilot'（B）。 | 不存在骨名 → 不显示或落原点；存在的骨名 → 移位。 |
| **TSD-04** | 克隆 #20643 宿主 #57481：从 SubDepictions 移除 Pilot #74519 和 Pilot2 #74520，保留 GEAR。 | 飞行员消失、起落架与玩法不变（复现 rd_mod 去飞行员实践）。 |
| **TSD-05** | 克隆 #89825 及 high #100163/mid #100164/mesh #106208，改 FileName 为另一乘员模型，把 A-10 #74519.Depiction 指向新模板；对照组直改原 #89825。 | 克隆只改 A-10；直改会波及 392 个 Pilot + 163 个 Pilot2 单位。 |
| **TSD-06** | 克隆 Unit_Riflemen #87161，SubDepictions 删 Arme_2 #98735；另组把 #105519 的 Actions 键 [weapon,2] 改 [weapon,9]。 | 删条目后 M72 模型/特效缺；改键后开火无该动作 → 子件 Actions 生效。 |
| **TSD-07** | 给 #87160 再追加一条 clone Arme_1（M60 模板）；或看现有两条 Arme_1 的解析。 | 都显示 → 重复合法；只显示一条 → 有同名去重/后写胜。 |
| **TSD-08** | 克隆 Pilot #74519，指向新对象：A 组保留 TOPO（top=True）、B 组不进 TOPO；C 组把起落架子件设 top=True。 | 两组一样 → TOPO 非必需；B 组异常 → top 有意义。 |
| **TSD-09** | 克隆 #100743，PhysicalProperty 'InShowRoom'→'InFlight'（A）/ HighLimit 1000000→20000（B），接 A-10 起落架模板 #91306。 | A 都不显示或规则变；B 距离显隐变 → 验证 selector 语义。 |
| **TSD-10** | 克隆 #89825，在它 SubDepictions 加 Arme_1 → 武器模板，挂回 A-10 Pilot #74519。 | 渲染 → 允许递归；不渲染/异常 → 目标必须 leaf。 |

## 13. 证据与来源

**只读重算**（`data/ndf/everything.ndfbin`，`core/ndf.py` + `core/ndf_explore.Model`，126,019 对象 / 375 类；本轮 Python 在 `%TEMP%` 脚本中全量统计）：

- 382 实例、3 声明属性（1107/1108/1126）；填充 382/279/103；两种属性组合 103/279；无名字字段。
- 入边 1,209 / 737 模板（List 长度 334/334/69）；378 被引、4 无主；入度分布与 25 个共享（856 条）。
- 出边 382 → 365 个 TDepictionTemplate；279 起落架目标 + 86 锚点目标（13 共享/17 重复）。
- 目标模板：279 个 `TDepictionMissileSelector #100743` + 103 个 `TLodSelector #94256`；2 档 vs 4 档；365 个全无 SubDepictions/Generators。
- 宿主：678 TWreckage（→ ApparenceModel.Depiction）+ 59 TLod（→ TWeaponModelHolder 46 GfxWeaponModel + 13 GfxSecondaryWeaponModel，46 个 holder，33×1+13×2）；329 个宿主也有 generator；279 个起落架宿主中 275 有 generator。
- 单位：724（711×1 宿主、13×2），Factory 分布；279 固定翼全有起落架；46 个 Arme 单位；全部 13 种锚点集合。
- 名字：279 个 handler `LandingGearSubDepictionName='Landing Gear'`，与 279 个起落架宿主单位集合完全相等。
- TOPO：Anchor 103/103 top=True、IdName 279/279 false。
- 4 个无主对象与其目标模板。
- 目标模板的 descriptor count（gear: 279 high + #100742；anchor: 79 high / 79 mid / 62 low / #94254）与 mesh count（gear 279 mesh/204 names；anchor 201 mesh/34 names）。
- 详细数字（`by_key`、`hosts`、`units.anchor_sets`、`targets`、`orphans`）在 JSON 的 `data_profile` 与 `evidence`。

**旁证 / 文档**：

- `data/reports/schema_reference.json` TSubDepiction；`docs/UNIT_SCHEMA.md` L302。
- `docs/modules/03-visual.md` §TDepictionTemplate L103/L106/L132–137；`docs/modules/00-overview.md` L55。
- 深档：`TDepictionTemplate`（§3.5/§9/§10）、`TDepictionDescriptor`（#94633/#94254/#100742 哨兵）、`TMissileCarriageSubDepictionMissileInfo`（1,824 导弹与 #100743 口径）、`TMissileCarriageModuleDescriptor`、`TMouvementHandlerAirplaneDescriptor`（LandingGearSubDepictionName 279/279、MA-T6）、`TResourceAnimationMapHolder`（25 乘员 operator、3 条晚出链）、`TGroupeCombatModuleDescriptor`（GfxWeaponModels→TWeaponModelHolder）、`TDepictionTemplate`。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7、§4.5；`docs/NDF_DATA_GRAMMAR.md` §5.1；`docs/UNIT_SCHEMA.md`；`docs/modules/EXPERIMENT_LOG.md`（尚无 TSubDepiction 实测）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` 只有「Models and LODs / Animation」概述，grep SubDepiction/Anchor/Pilot **0 命中**，不覆盖此层；Steam『help for modding』帖（https://steamcommunity.com/app/251060/discussions/0/558752450924292432/）只讲 SubDepictionGenerators→MissileInfo 的导弹模块链；web_search（关键词见 JSON `sources`）无 TSubDepiction 字段级资料。
- rd_mod：`AGENTS.md`（固定翼起落架用独立子外观、军械库显示/实战隐藏、保留 InShowRoom；导入模型默认剔除 Pilot/Pilote 子外观）；`development/docs/AWACS.md` L39、`FIREFIGHTER.md` L6、`AIRBORNE_EW.md` L20；`development/logs/2026-12-08-model-refinement.md` L31/L100/L106（J-20 的 Anchor=Pilot TSubDepiction、移除飞行员）；`model_sources/.../XJU9_J20_CHI.unit.wsd` L343–445（WSD 全字段示范）。
- WRG-Patcher：`RenderRules.h` L224/L229、L237；`GraphEquivalence.h` L92。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L15560（TSubDepiction@Eugen）、L15584–15585（`evector<refptr<TSubDepiction>>` 与 `evector<refptr<TAbstractSubDepictionGenerator>>` 并列属性）。

**一句话结论**：TSubDepiction 只是「父模板 → 子件」这根静态线的一头：`Depiction` 指向真正的外观模板；`IdName='Landing Gear'` 的 279 个靠名字接起落架（InShowRoom + 279 个 handler 同名），`Anchor` 的 103 个把 25 张乘员体表模板和 61 张手持武器模板绑到 9 个骨名上；所有共享对象先 clone 再改，且不要把它跟 `SubDepictionGenerators` 的导弹生成链混为一谈。
