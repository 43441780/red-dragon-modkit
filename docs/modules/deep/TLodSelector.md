# TLodSelector · 细节层级（LOD）选择器

> **深度档案（DEEP_PLAN §2）** · 2026-12-22 · 作者 `deep-lodselector` · 状态 **needs_test** · 置信度 **确定**（结构 / 字段 / 引用 / 计数 / 共享 / 全包与版本分布；阈值语义见 §2、§11）
>
> 机器可读版：[TLodSelector.json](../../../data/modules/deep/TLodSelector.json)
> 数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读全量重算）+ `data/reports/schema_reference.json` + `data/orig/_ndfL_131544.orig`（2,664 个 ndfbin 全包逐层扫描）与另 10 个 `_ndfL_*.orig` 版本 + `data/orig/NDF_Win_131544.orig` 的 `scene.ndfbin` + `data/orig/WarGame3.exe.orig` 字符串 + `archive/shelved/reverse_engineering/re_rtti.txt`。**本轮未启动游戏、未改 NDF；12 条实验全部 `not_run`（§10）。**
> Timeline：tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375`
> 旧中文标签：`细节层级选择器`（`archive/shelved/tools_legacy/editor_zh_labels.py` L342）。

> **⚠️ E-001（先读）**：`0x09 + 0xAAAAAAAA` 是 **IMPR import 引用**，不是 TRAN 字符串下标。`Camera` / `CameraMoverManagerModernWarfare` 的旧显示 `TRAN[3] DefaultWorld` / `TRAN[93] CommonTexture_MotherCountryFlag_RFA` **作废**；正确解析是 `$/M3D/Scene/CameraPrincipale` 与 `$/Camera/CameraMoverManager`。见 `docs/modules/DEEP_ERRATA.md` E-001。本档全部按 IMPR 重读。

## 0. 一句话

**`TLodSelector` 是 `TDepictionTemplate.Selector` 五类选择器之一，也是唯一的 4 档 LOD 选择器：全库仅 1 个对象 `#94256`（top），9 个字段 = HighMidLimit 20000 / MidLowLimit 125000 / LowNoneLimit 250000 + HighKey `high` / MidKey `mid` / LowKey `low` / NoneKey `none` + Camera / CameraMoverManagerModernWarfare 两个 import；被 828 个模板共享，用于步兵武器与乘员体表（742 个 `TWeaponModelHolder` 模板 + 86 个 `TSubDepiction` 目标），没有残骸档。**

- **1 个对象，不是 828 个**：`03-visual.md` L100 的 `TLodSelector 828` 是 `TDepictionTemplate.Selector` 的引用数 / 模板数。
- **828 个模板** = 742 个 `TWeaponModelHolder` 武器模板（372 GfxWeaponModel + 370 GfxSecondaryWeaponModel） + 86 个 `TSubDepiction` 目标（61 手持武器 + 25 Driver/Pilote 等乘员体表）。
- **4 档契约**：828/828 模板的 `DepictionAlternatives` 都是 4 条，`SelectorId` 序列 `[high, mid, low, none]`，与 4 个 `*Key` 逐条一致（3,312/3,312，0 失配）。
- **0 条 ObjectReference 出边**：只有 3×Float32 + 4×TableString + 2×IMPR import；不指向模板 / 描述符 / mesh。
- **唯一直接入边**：`TDepictionTemplate.Selector`（828 条 → 828 个不同模板）；没有第二个类/字段指向它。
- **单位**：1,050 个直接宿主（372 GroupeCombat 步兵 + 678 ApparenceModel 体表单位）；全反向闭包 **1,122**（+72），恰好等于旧 bigmek `units_using=1122`。**T-34 不可达**（它用 `TWreckageAndLodSelector #58999`）。
- **典型样本**：`Unit_CHI_85_Riflemen #18880 → … → TDepictionTemplate #82688 → Selector #94256`；`Unit_VM90P_Protetto_ITA #20140 → … → SubDepiction #59727 (Driver) → TDepictionTemplate #81681 → #94256`。

## 1. 在对象图里的位置

```text
TUniteAuSolDescriptor Unit_CHI_85_Riflemen #18880
  └─ Modules[13]{"GroupeCombat"} → TModuleSelector #22496
      └─ .Default → TGroupeCombatModuleDescriptor #35973
          └─ .GfxWeaponModels → TWeaponModelHolder #48545
              ├─ .GfxWeaponModel → TTimelyReceiverFactoryCarrier #61447
              │     └─ .DepictionTemplate → TDepictionTemplate #82688
              │           ├─ DepictionAlternatives = [ high #95224, mid #95225, low #95226, none #94254 ]
              │           │     high/mid/low → Zhanshi_75.Ase2NdfBin（三个不同 mesh 对象、同 FileName）
              │           ├─ Operators = [ #94255 (biped/STAND) ]
              │           ├─ Actions = [ ["weapon","1"]→94301, ["weapon","2"]→94319, ["weapon","3"]→94303, ["weapon","4"]→94304 ]
              │           └─ .Selector → TLodSelector #94256 ★（本类）
              └─ .GfxSecondaryWeaponModel → TTimelyReceiverFactoryCarrier → TDepictionTemplate（另一套）

TUniteAuSolDescriptor Unit_VM90P_Protetto_ITA #20140
  └─ Modules[10]{"ApparenceModel"} → TApparenceModelModuleDescriptor #29849
      └─ .Depiction → TTimelyReceiverFactoryCarrier #42772
          └─ .DepictionTemplate → TDepictionTemplate #54739（Selector #58999，TWreckage 6 档）
              └─ SubDepictions[0] → TSubDepiction #59727 (Anchor=Driver)
                  └─ .Depiction → TDepictionTemplate #81681
                      ├─ DepictionAlternatives = [ high #94631→mesh#103330, mid #94632→#103330, low #94633（无 mesh）, none #94254 ]
                      ├─ Operators = [ #94634 (biped) ]
                      └─ .Selector → TLodSelector #94256 ★（同一对象）
```

- **不是模块**：没有 `ControllerName` / `Selection` / `Default`；不出现于单位 `Modules`，也不是 `TModuleSelector`。唯一入口是 `TDepictionTemplate.Selector`。
- **它是叶子**：只有 2 个 import（`Camera`、`CameraMoverManagerModernWarfare`）+ 7 个标量/字符串，**0 条 ObjectReference**。模板 → descriptor → mesh 是兄弟/下游分支，不在本类字段里。
- 距单位的跳数：武器链 6 跳（unit → module → module desc → holder → carrier → template → selector）；乘员链 7 跳（多经 `SubDepictions → TSubDepiction`）。

## 2. 声明属性（全部 9 个，1/1 全填）

来源：`data/ndf/everything.ndfbin` 的 PROP 表 class_id=221（PROP 1350–1358）与 `schema_reference.json` 一致（objects=1, props=9, used/total 1/1, fill=1.0）。

| 属性（PROP id） | 类型 | 唯一实例值 | 含义 / 改法 |
|---|---|---:|---|
| **`Camera`** (1350) | TransTableReference → **IMPR import** | raw slot 3 → `$/M3D/Scene/CameraPrincipale` | 相机上下文 import 引用（4 字节 slot，不是字符串、不是 ObjectReference）。解析到 `scene.ndfbin` 导出 #1 `TCameraWithMover`（top）→ InitialDataRecord #2 `TCameraDataRecordRTTI`：Fov 0.785398、FrontClipping 1000、BackClipping 5000000、Position (−1.01,−1.01,200000)、Up (0,0,1)。`TDepictionDistanceToCameraBasedSelector` 基类名 + 本字段支持“按主相机距离选 LOD”的读法；是否参与计算未实测。**照抄 import，不要当 TRAN 改；旧 `TRAN[3] DefaultWorld` 是误读。** |
| **`CameraMoverManagerModernWarfare`** (1351) | TransTableReference → **IMPR import** | raw slot 93 → `$/Camera/CameraMoverManager` | 相机移动管理器 import 引用。4 个带相机的 selector 类（Missile/Pylon/TLod/TWreckage）全同。目标对象没在 `scene.ndfbin` 导出表里找到；是否参与计算未验证。**照抄；旧 `TRAN[93] CommonTexture_MotherCountryFlag_RFA` 是误读。** |
| **`HighMidLimit`** (1352) | Float32 | 20000.0 | high↔mid 阈值（推断）。与 TWreckage 的 `HighMidLimit`（20000）、Missile/Pylon 的 `HighLimit`（多 20000）同值，是同族旁证。全库只有 TLod + TWreckage 声明 `HighMidLimit`。单位/比较边界未实测。**clone 后改，保持 0 < 它 < MidLowLimit。** |
| **`MidLowLimit`** (1353) | Float32 | 125000.0 | mid↔low 阈值（推断）。比 TWreckage 的 45000 大 2.78 倍；全库只有 TLod + TWreckage 声明 `MidLowLimit`。**clone 后改，保持递增。** |
| **`LowNoneLimit`** (1354) | Float32 | 250000.0 | low↔none 阈值（推断）。全库**只有 TLod** 声明 `LowNoneLimit`；TWreckage 没有 none 档。超过后走 NoneKey → 共享 `#94254`（无 mesh）。**clone 后改；不要改共享 `#94254`。** |
| **`HighKey`** (1355) | TableString | `high`（idx 5909） | high 档的 SelectorId 字符串。828/828 个 high 描述符的 `SelectorId='high'`。**改名要同时改 selector 键与描述符 SelectorId；不要写 idx。** |
| **`MidKey`** (1356) | TableString | `mid`（idx 19798） | mid 档的 SelectorId 字符串；828/828 一致。 |
| **`LowKey`** (1357) | TableString | `low`（idx 19807） | low 档的 SelectorId 字符串；803 条有 mesh 的 + 25 条 `#94633` 无 mesh 的 low 描述符都是 `'low'`。 |
| **`NoneKey`** (1358) | TableString | `none`（idx 25193） | none 档的 SelectorId 字符串；TLod 是全库唯一声明 `NoneKey` 的类，828/828 模板都带 none 档。none=“远距无网格”，不等于整个模板/算子/骨架都删；实际隐藏什么未实测。 |

- 字段顺序（唯一实例）：`Camera → CameraMoverManagerModernWarfare → HighMidLimit → MidLowLimit → LowNoneLimit → HighKey → MidKey → LowKey → NoneKey`。
- **没有**：`ClassNameForDebug`、`DescriptorId`、`PhysicalProperty`、`HighLimit`、`HighLimitFar`、`OptionalLimit`、`CommandNameWhenOptionChanges`、`WreckedHighMidLimit`、`WreckedMidLowLimit`、`WreckedHighKey`、`WreckedMidKey`、`WreckedLowKey`、`Choices`、`SelectorId`、`Pylons`、`Default`。
- 旧 `schema_reference` 的直译「高中限制 / 中低限制 / 低none限制」无语义证据；以上语义均为**字段名 + 同族数值推断**，未实测。
- **EXE 字段串块**（22,630,128 附近）在 `TLodSelector` 后紧跟 `OptionalLimit`、`HighMidLimit`、`MidLowLimit`、`LowNoneLimit`、`CommandNameWhenOptionChanges`、`HighKey`、`MidKey`、`LowKey`、`NoneKey`。前两处 (OptionalLimit / CommandName…) 是 TWreckage NDF 声明、TLod **没有**的字段，疑似来自 RTTI 基类 `TDepictionDistanceToCameraBasedSelector`。**NDF 严格 schema 只有 9 个属性，不要硬加**（`set_scalar` 会 KeyError）。

## 3. 唯一实例 #94256（全包 / 版本口径）

| 项 | 值 |
|---|---|
| class_id | **221** |
| 实例 / id | **1 个：`#94256`** |
| top | **True** |
| 属性 | 9 个，顺序/类型见 §2；9/9 全填 |
| DebugName | 无（无 `ClassNameForDebug`） |
| ObjectReference 出边 | 0 |
| ObjectReference 入边 | 828（全部来自 `TDepictionTemplate.Selector`） |
| 全包（`_ndfL_131544.orig`，2,664 个 ndfbin） | **只有** `pc\ndf\patchable\gfx\everything.ndfbin` 含本类（1 个 #94256）；无场景层/地图层副本 |
| 版本稳定性（11 个 `_ndfL_*.orig`） | 每包都只有 1 个；9 个字段值全一致（CMMW raw slot 91/92/93，IMPR 路径相同）；对象 id 变（85577→89726→89927→89929→94256）；模板数 679→745→828 |

版本表：

| 包 | selector id | 引用它的模板数 | CMMW raw slot（IMPR 路径不变） |
|---|---:|---:|---:|
| `_ndfL_48574/49125/49964.orig` | 85577 | 679 | 91 |
| `_ndfL_58710.orig` | 89726 | 745 | 92 |
| `_ndfL_59095.orig` | 89927 | 745 | 92 |
| `_ndfL_59638/68335/72352/116084.orig` | 89929 | 745 | 92 |
| `_ndfL_130278.orig` | 94256 | 828 | 93 |
| `_ndfL_131544.orig`（当前） | 94256 | 828 | 93 |

- 旧 bigmek `class_schema_all.json` 也记 1 object / 9 props；`all_units_property_stats.json` 记 `TLodSelector: 1122`（= 反向闭包口径，见 §4）。
- 2,664 个 ndfbin 全解析成功，0 失败（297,026 对象）。**不要硬编码 #94256：id 跨版本变。**

## 4. 引用关系（全库扫描）

### 4.1 谁引用它

对 126,019 个对象的所有字段递归（List / MapList / Map 展开）后，**指向 #94256 的边 828 条，来源字段只有 `TDepictionTemplate.Selector`**，828 个不同模板、各 1 条；1/1 被用、0 未用。**没有第二个类或字段直接指向它。**

### 4.2 828 个模板由什么组成

| 组 | 数量 | 入口 | 说明 |
|---|---:|---|---|
| **carrier 模板** | **742** | `TTimelyReceiverFactoryCarrier.DepictionTemplate` ← `TWeaponModelHolder.GfxWeaponModel` 372 / `GfxSecondaryWeaponModel` 370 | 372 个 TWeaponModelHolder；372 个 `TGroupeCombatModuleDescriptor.GfxWeaponModels`；372 个直接单位；740 有 Actions、742 有 Operators、59 有 SubDepictions；mask 471/271（524289/524290）；583 个不同 FileName、2226 个不同 mesh |
| **subdepiction 目标：武器** | **61** | `TSubDepiction.Depiction`（61 条，Anchor `Arme_1` 60 / `Arme_2` 1） | 来自 59 个宿主 TLod 武器模板（46 GfxWeaponModel + 13 GfxSecondaryWeaponModel）；61 有 Actions、0 有 Operators；high 有 #103126，mid/low #18565 |
| **subdepiction 目标：乘员** | **25** | `TSubDepiction.Depiction`（42 条，Anchor `Driver` 17 / `Driver_2` 7 / `Tireur_1` 7 / `Tireur_Debout` 7 / `Tireur_2` 2 / `Pilot` 1 / `Pilot2` 1） | 25 有 Operators、0 有 Actions；high/mid 共享同一个 mesh 对象；low 是 `#94633` 无 mesh；没有 tags；其中 **22 个被 678 个 TWreckage 体表模板实际挂载**，**3 个（114619/114625/114631）0 宿主**（只被 114618/114624/114630 引用） |
| **合计** | **828** | — | 742 + 86；两组无交集 |

- **103 条 TSubDepiction 引用**：61 武器 + 42 乘员。其中 **99 条有宿主**（61 武器 + 38 乘员；38 条来自 678 个体表模板）；**4 条无宿主**：114617（Driver → #86758；#86758 另有宿主 68611/68612，仍属 22 个在用乘员模板）、114618/114624/114630（Tireur_Debout → #114619/#114625/#114631）。因此 **86 个目标 = 83 个被宿主实际挂载 + 3 个只被孤儿引用**。
- **737 个宿主模板** = 678 个 `TWreckageAndLodSelector #58999` 的体表模板（经 `TApparenceModelModuleDescriptor.Depiction` → carrier → template） + 59 个本身也是 TLod 的武器模板（经 TWeaponModelHolder）。
- **直接宿主**：372 个 GroupeCombat 单位（`TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder`）+ 678 个 ApparenceModel 位（`Depiction → carrier → #58999 体表模板 → SubDepictions`） = **1,050**，两集合无交集。
- **反向闭包**：**1,122** 个 `TUniteAuSolDescriptor`（+72 个经 `UpgradeRequire` / `Transportable` / `TUnitSpawnInfos` / ShowRoom 等间接引用）；闭包对象共 9,285（含 TLimitationPerUnit 2,157、TWargameNationDeck 805 等）。**旧 bigmek `units_using=1122` 正是这个闭包值**，不是直接宿主。
- **T-34-85M #19914 不在闭包里**：`ApparenceModel #28611 → carrier #41578 → TDepictionTemplate #53658 → Selector #58999`（TWreckage，6 档）；T-34 不含 TLod 模板。

### 4.3 同族 5 类 selector（`TDepictionTemplate.Selector` 的全部分布）

| Selector 类 | 对象数 | 模板数 | 声明属性 | 阈值 / Key |
|---|---:|---:|---:|---|
| `TDepictionMissileSelector` | 55 | 2,103 | 5 | HighLimit/HighLimitFar + PhysicalProperty + Camera×2；54 个 20000/60000，1 个 1000000/1000001 |
| `TDepictionPylonSelector` | 1（#102871） | 22 | 4 | HighLimit 20000 / HighLimitFar 60000 + Camera×2 |
| **`TLodSelector`** | **1（#94256）** | **828** | **9** | **HighMidLimit 20000 / MidLowLimit 125000 / LowNoneLimit 250000 + high/mid/low/none + Camera×2** |
| `TWreckageAndLodSelector` | 1（#58999） | 1,832 | 14 | HighMidLimit 20000 / MidLowLimit 45000 / WreckedHighMidLimit 10000 / WreckedMidLowLimit 25000 + 6 Key + OptionalLimit + CommandNameWhenOptionChanges + Camera×2 |
| `TDebugDepictionSelector` | 1（#18562） | 390 | 0 | 无（只 high） |
| **合计** | **59** | **5,175** | | = 全库 `TDepictionTemplate` 总数 |

- **只有 TLod** 声明 `LowNoneLimit` 与 `NoneKey`；**只有 TLod + TWreckage** 声明 `HighMidLimit` / `MidLowLimit` / 3 个基本 Key（high/mid/low）；`HighMidLimit` 两个值都是 20000。`OptionalLimit` / `CommandNameWhenOptionChanges` 只有 TWreckage（NDF）。
- `Camera` / `CameraMoverManagerModernWarfare` 在四类（Missile / Pylon / TLod / TWreckage）全同：IMPR → `$/M3D/Scene/CameraPrincipale` / `$/Camera/CameraMoverManager`。
- **不要跨族换 Selector 而不改 alternatives**：TLod 要 4 键高/中/低/none，TWreckage 要 6 键（含 wrecked*），Missile/Pylon 只要 high/none，Debug 只 high。

### 4.4 它不做什么（点名辨析）

1. **不是模块**（无 ControllerName/Selection/Default），不在 `Modules`。
2. **不是 TWreckageAndLodSelector**：没有 wrecked 三档、没有 `OptionalLimit` / `CommandNameWhenOptionChanges`；阈值也不同（MidLowLimit 125000 vs 45000）。车身/车辆主体用 TWreckage。
3. **不是 TDepictionMissileSelector**：没有 `PhysicalProperty`，也不按弹药状态切换；后者 55 个对象/2,103 模板。
4. **不是 TDepictionPylonSelector**：后者只有 HighLimit/HighLimitFar，2 档 high/none，给挂架用。
5. **不是 TDepictionDescriptor / mesh / 路径**：不存 FileName，也不含 DepictionAlternatives。
6. **不选武器/兵种**：它只选择 LOD 档位；`Actions ["weapon",N]` 是模板上的另一套机制。

## 5. 模板契约与分布（828 个）

**828/828 一致**（本轮直读 everything.ndfbin）：

- 恰 4 条 `DepictionAlternatives`；SelectorId 序列 `[high, mid, low, none]`；**3,312 条 SelectorId 与 4 个 *Key 100% 一致，0 失配、0 模板内重复**。
- `none` → 共享 `TDepictionDescriptor #94254`（SelectorId=`none`, RequireOthersSkeleton=True, 无 mesh）。全库入边 850 = 828 TLod + 22 Pylon。
- 25 个乘员模板的 `low` → 共享 `#94633`（SelectorId=`low`, RequireOthersSkeleton=True, 无 mesh）。
- 描述符 3,312 次引用 → **2,447 个不同 descriptor**；复用只有：#94254×828、#94633×25、14 对乘员 high/mid 描述符各 ×2。属性组合只有 3 种：`SelectorId+MeshDescriptor+AdditionalMaterialTags` 2,409、`SelectorId+MeshDescriptor` 36、`SelectorId+RequireOthersSkeleton` 2。
- **0 个描述符写 `DisabledOperators`**（所有相关 2,447 个都没有）。
- 模板属性组合只有 5 种：`Actions+DA+Operators+Selector` 683、`Actions+DA+Selector` 61、`Actions+DA+Operators+Selector+SubDepictions` 57、`DA+Operators+Selector` 25、`DA+Operators+Selector+SubDepictions` 2；无 `Constants`、无 `SubDepictionGenerators`。
- 801 个模板有 `Actions`（2,363 条、108 个目标；键全是 `["weapon",N]`，N=1..5 次数 696/485/733/447/2；carrier 2,302 + sub 61）；767 个有 `Operators`（每个恰 1 个 `TCosmeticSkeletalAnimationOperatorDesc`；27 个不同对象：#94255×372、#94263×370、25 个乘员各 1）；59 个有 `SubDepictions`（61 条 anchor：Arme_1 60 + Arme_2 1）。
- 模板高/中/低三档的 **FileName 完全相同**（803 个带 tags 的模板）；25 个乘员模板 high==mid 共享同一 mesh 对象。
- **网格**：2,459 次引用 → 2,427 个不同 `TResourceMultiMaterialMesh`、617 个不同 FileName（全是 `.Ase2NdfBin`）；mask 只 2 种：524289（1,626 个 distinct descriptor）/ 524290（819）；按模板 high 算 553/275；18 个 mesh 是 top（全部是共享乘员网格）；共享 mesh 18 个（7 个被 4 次用，11 个被 2 次用）。
- **tags**：high=#103126 `["dualquaternion"]` ×803；mid/low=#18565（空）×803；25 个乘员三档都没有 tag。
- **TOPO**：#94256 top=True；828 模板 0 top；2,447 描述符 0 top；18 mesh top；operator #94255 top（共 19）。

典型样本（descriptor / mesh / tag）：

| 模板 | 来源 | 高档 | 中档 | 低档 | none | Operators | Actions |
|---|---|---|---|---|---|---|---:|
| 82688 | carrier（CHI 步兵主武器） | mesh 103652 `Zhanshi_75` mask 524290 + tag 103126 | 103653 同文件 mask 524290 + 18565 | 103654 同文件 + 18565 | 94254 | 94255 | 4 |
| 81338 | carrier（FR 2emeREP） | 103125 `2emeREP` mask 524289 + 103126 | 103127 同文件 + 18565 | 103128 同文件 + 18565 | 94254 | 94255 | 3 |
| 103410 | subdep（B10，Arme_1） | 111312 `AK47` mask 524289 + 103126 | 111313 | 111314 | 94254 | 无 | 1 |
| 87160 | carrier（Riflemen 主，无 Actions） | 105511 `Riflemen` mask 524289 + 103126 | 105512 | 105513 | 94254 | 94255 | 0 |
| 87161 | carrier（Riflemen 副，无 Actions） | 105516 `Riflemen` + 103126 | 105517 | 105518 | 94254 | 94263 | 0 |
| 81681 | subdep（Driver_ITA） | 94631→mesh 103330 `Driver_ITA` mask 524289 | 94632→**同一 mesh 103330** | **94633**（无 mesh） | 94254 | 94634 | 0 |
| 81831 | subdep（Driver） | 103387 `Driver` mask 524289 | 同 103387 | 94633 | 94254 | 94740 | 0 |
| 89825 | subdep（Pilot） | 106208 `Pilote` mask 524289 | 同 106208 | 94633 | 94254 | 100165 | 0 |
| 114619 | subdep 孤儿（Driver_FIN，0 宿主） | 95969 | 95970 | 94633 | 94254 | 114620 | 0 |

## 6. 典型样本（逐跳核对，id 均为 everything.ndfbin）

1. **Unit_CHI_85_Riflemen #18880** → TModuleSelector #22496 (`Modules[13]{"GroupeCombat"}`) → TGroupeCombatModuleDescriptor #35973 → TWeaponModelHolder #48545 → carrier #61447 (`GfxWeaponModel`) → TDepictionTemplate #82688 → **TLodSelector #94256**；模板高/中/低都指 `Zhanshi_75.Ase2NdfBin`，mask 524290，4 条 Actions，operator #94255。
2. **Unit_2eme_REP #18648** → #20999 → #34545 → TWeaponModelHolder #47438 → carrier #59217 → TDepictionTemplate #81338 → **#94256**；`2emeREP.Ase2NdfBin`，mask 524289。
3. **Unit_B10_UNITA_SA #18735** → #21613 → #35116 → TWeaponModelHolder #47869 → carrier #60054 → TDepictionTemplate #81882 → SubDepictions[0] #94779 (`Anchor=Arme_1`) → TDepictionTemplate #103410 → **#94256**；`AK47.Ase2NdfBin`，1 条 Action。
4. **Unit_VM90P_Protetto_ITA #20140** → Modules["ApparenceModel"] #29849 → carrier #42772 → TDepictionTemplate #54739（Selector #58999，6 档）→ SubDepictions[0] #59727 (`Driver`) → TDepictionTemplate #81681 → **#94256**；`Driver_ITA.Ase2NdfBin`，low=#94633，operator #94634。
5. **Unit_Riflemen #19752** → #27690 → #40734 → TWeaponModelHolder #52883 → carrier #69282 → TDepictionTemplate #87160（主，#94255，无 Actions）与 carrier #69283 → #87161（副，#94263，无 Actions）；两者各有 2 条 SubDepictions（Arme_1 / Arme_2）。
6. **T-34-85M #19914（反例）**：Unit_T34_85M → ApparenceModel #28611 → carrier #41578 → TDepictionTemplate #53658 → Selector #58999；**0 个 TLod 模板，不在 1,122 闭包**。

## 7. 共享 / 修改前必须克隆的清单

| 对象 | 数量 | 共享面 |
|---|---:|---|
| **TLodSelector #94256** | 1 | 828 个模板 ↔ 1,050 直接宿主（1,122 闭包）；9 个字段是全局值 |
| TDepictionDescriptor #94254（none） | 1 | 850 个模板（828 TLod + 22 Pylon） |
| TDepictionDescriptor #94633（low 无 mesh） | 1 | 25 个乘员模板 |
| TAdditionalMaterialTags #103126（dualquaternion） | 1 | 803 个 TLod high 描述符（+ 其它类） |
| TAdditionalMaterialTags #18565（空） | 1 | 2,409 个 TLod mid/low 描述符（+ 极大量其它） |
| 828 个模板 | 828 | 742 个 carrier 模板 / 86 个 subdep 目标；模板本身也高度共享（一个模板被多单位使用） |
| 2,447 个描述符 / 2,427 个 mesh | — | 描述符 14 对乘员 high/mid 共享；mesh 18 个共享（7×4、11×2） |
| 27 个 operator | 27 | #94255 ×372、#94263 ×370，25 个乘员各 1 |
| 108 个 action 目标 | 108 | carrier 2,302 条 + sub 61 条 |

**改任何共享对象前先 clone**：selector 尤其如此（1 个对象，改一行 HighMidLimit = 全库 828 模板 / 1,050 直接宿主一起变）。克隆 selector 时 `top=True` 是否必需未验证（LOD-T08）。

## 8. 怎么用 / 怎么改

1. **定位**：从单位页按 §1 的链下钻。步兵武器走 `Modules["GroupeCombat"] → … → TWeaponModelHolder → GfxWeaponModel/GfxSecondaryWeaponModel → carrier → template → Selector`；乘员/手持武器走 `Modules["ApparenceModel"] → carrier → template → SubDepictions[i] → TSubDepiction → template → Selector`。对象页显示 `TLodSelector #94256`，点进去是 9 个字段。
2. **只换模型**：clone 模板 → 4 个描述符 → 对应 mesh，保持 4 条 alternatives 的 SelectorId=high/mid/low/none、保持 Selector 指 #94256（或克隆）；只改 `mesh.FileName`。原版 high/mid/low 的 FileName 相同，想把三档做成不同模型就给它们不同文件。none 档要显示：clone #94254 并加 MeshDescriptor，不要改共享。
3. **只改距离阈值**：clone #94256 → 改三个 Float32（保持递增）→ 目标模板 `Selector` 指到克隆。要单单位隔离：整链 clone（TWeaponModelHolder 或 ApparenceModel → carrier → template → descriptor → mesh；有 SubDepictions 的还要 clone TSubDepiction 与目标模板）。
4. **改键名**：同时改 selector 的 *Key 与对应描述符的 SelectorId；原版 3,312/3,312 一致。只改一边会失配；一般别改（LOD-T04）。
5. **新建模板**：照抄 4 档契约（`DepictionAlternatives=[high,mid,low,none]`，none=#94254，可选 biped operator + Actions；Selector=#94256 或克隆；mask 照抄 524289/524290；tag 用法照抄）。参考 §5 的 5 种属性组合。
6. **需要残骸档 → TWreckageAndLodSelector #58999**，不要硬套 TLod（LOD-T10 未测）。
7. **核对清单**：4 条 alternatives，顺序 high→mid→low→none；none=#94254；0 处 DisabledOperators；Selector=#94256 或克隆；没有原地改 #94254 / #94633 / #103126 / #18565 / 828 模板 / 2,427 mesh；TOPO 照原样（selector True，模板/描述符 0，18 个乘员 mesh True）；没有硬加 `OptionalLimit` / `CommandNameWhenOptionChanges`。

## 9. 坑（按踩中概率）

1. **把 828 当实例数**：对象只有 1 个 #94256；828 是模板/引用数。
2. **原地改 #94256**：1 个对象 = 828 模板 / 1,050 直接单位 / 1,122 闭包。改阈值/键前必须 clone selector 并改指模板。
3. **只 clone selector 不改模板**：仍对所有共享模板生效；要单单位隔离必须整链 clone（TWeaponModelHolder / ApparenceModel → carrier → template → descriptor → mesh；含 TSubDepiction）。
4. **当它是模块**：无 ControllerName/Selection/Default；不在 Unit.Modules。
5. **跨族换 Selector 不改 alternatives**：TLod 4 键、TWreckage 6 键、Missile/Pylon 2 键、Debug 1 键；换指针不换 descriptor 集合 → 缺档。
6. **键名只改一半**：*Key 与 descriptor.SelectorId 同步；原版 0 失配。别写字符串表 idx。
7. **不要原地改共享哨兵**：#94254、#94633、#103126、#18565、828 模板、2,427 mesh、27 operator。
8. **E-001**：Camera/CMMW 是 IMPR import；旧 `TRAN[3] DefaultWorld` / `TRAN[93] CommonTexture_MotherCountryFlag_RFA` 作废。不要按 TRAN 字符串改。
9. **阈值单位/边界没实测**：不要写「米」。若世界坐标是 cm（scene 相机 FrontClipping=1000、z=200000），则 = 200 m / 1.25 km / 2.5 km；但「平方距离」（√=141/354/500）与比较方向/等号未验证（LOD-T01/T02）。
10. **high/mid/low 的 FileName 完全相同（803/803）**：只改阈值可能完全看不到差异；要观察切档给 mid/low 换不同文件名。仅 high 有 dualquaternion 标签；乘员 25 个三档都没 tag。
11. **TLod 描述符从不写 DisabledOperators**（2,447/2,447 无）；不要拿载具那套按 LOD 禁算子（biped 动画是否随档位变未测）。
12. **NDF schema 没有 OptionalLimit / CommandNameWhenOptionChanges**（EXE 字段串里有，疑似基类）；不要硬加（set_scalar KeyError）。
13. **3 个孤儿乘员模板 / 4 个孤儿 TSubDepiction**：114619/114625/114631 只被 114618/114624/114630（Tireur_Debout）引用，0 模板/单位可达；另有 114617（Driver）→ #86758，也 0 宿主，但 #86758 经 68611/68612 仍被 52472 宿主在用。别把孤儿当「原版正在用」。
14. **2 个无 Actions 的模板** 87160/87161 仍各有 2 个 SubDepictions（Arme_1×2 / Arme_1+Arme_2）、4 档 + biped operator；照抄时别漏。
15. **1,050 直接宿主 vs 1,122 闭包**：bigmek `units_using=1122` 是闭包（+72 经 UpgradeRequire/Transportable 等）；直接 = 372 GroupeCombat + 678 ApparenceModel。
16. **TOPO 照原样**：#94256 top；828 模板 / 2,447 描述符 0 top；18 个乘员共享 mesh 与 operator #94255 top；别批量补 top。
17. **T-34 找不到本类**：T-34-85M #19914 主模板 #53658 用 #58999；不在 1,122 闭包。用 §6 的样本。
18. **对象 id 跨版本变**：11 个 _ndfL 版本 id 85577/89726/89927/89929/94256，模板数 679→745→828；#94256 只对当前 131544 成立。
19. **UsefulnessMask 不是 LOD 档位**：524289/524290 按模板/模型分配（553/275 模板；乘员 21/4），三档同 mask；位义未解。
20. **25 个乘员模板特殊**：high/mid 同 mesh 对象（25/25），low=#94633 无 mesh，none=#94254；其中 4 个用 mask 524290（Driver_URSS、Driver_JAP×2、Driver_POL）；不要和 803 个带 tag 的「三文件结构」混谈。
21. **用途**：TLod 只服务步兵/乘员视觉；车辆主体用 TWreckage（带残骸）。给车辆主模板换 TLod 会没有 wrecked 档。

## 10. 实验规格（全部 `not_run`；由 lead 统一通道执行，本轮不启动游戏）

| id | 改什么（都在克隆上，先备份） | 预期 / 判定 |
|---|---|---|
| **LOD-T01** | clone #94256（S）与 #82688（T，连 4 descriptor/3 mesh）；给 T 的 mid/low 换可区分的 FileName；S 阈值设 (1000,2000,3000)，接 #18880 战场拉远 | 距离依次越过 → high→mid→low→none；不按顺序/提前消失 → 阈值不是按该顺序比较 |
| **LOD-T02** | 同上，小阈值（1000/2000/3000），记录切换瞬间相机位置/高度/zoom/距离 | 判定是否等于阈值、cm↔m、是否平方或投影距离、是否含等号；scene 数据提示 cm |
| **LOD-T03** | clone S：A (0,125000,250000)；B (200000,125000,250000) 反转；C 三者相等；D 负值；E 原值对照 | 记录 0/反转/相等/负数时是否全 high / 全 none / 不显示 / 崩溃 |
| **LOD-T04** | clone S+T；同时改 HighKey 与 high descriptor SelectorId 为 'highX'；再只改一侧 | 同改仍 work → 键数据驱动；单侧失配 → 按字符串匹配 |
| **LOD-T05** | clone T：删 mid、删 none、复制 high 同 SelectorId 两条 | 有无回退（沿用上一个 LOD / 不显示）、重复键命中哪条、是否拒绝加载 |
| **LOD-T06** | clone #94254 加 MeshDescriptor → 换入 clone T 的 none；超出 LowNoneLimit（或把阈值改小） | 远处出现 mesh → none 只是普通描述符；始终不显示 → none/RequireOthersSkeleton 有特殊语义 |
| **LOD-T07** | A 只改 #94256.HighMidLimit；B 整链 clone #82688 并给新 S；C 找共享模板的两个单位 | A 全库变化；B 单单位隔离（需整链 clone）；核对 1,050/1,122 口径 |
| **LOD-T08** | clone #94256 得 S2，加入 TOPO / 不加入，各接 clone T；clone 共享乘员 mesh 对照 | 判断 top 是否必需；若否，则复制 top 标志只是照原样 |
| **LOD-T09** | clone S：Camera import 3→另相机（如 0 DefaultWorld）；CMMW 93→另 import；两者都改（保留 IMPR 引用树） | 是否改变/失效 → 判定相机字段是上下文句柄还是参与计算 |
| **LOD-T10** | clone #82688 → Selector 换 clone #58999，alternatives 扩 6 档；反向把 T-34 #53658 clone 改 TLod 4 档 | TLod 无残骸档 → 坦克被毁无残骸/显示 none；反向 4 键命中不了 6 档。确认不可直接互换 |
| **LOD-T11** | 静态负试验：对 #94256 set_scalar `OptionalLimit` / `CommandNameWhenOptionChanges` / `WreckedHighMidLimit`；再试给 TLod descriptor 加 DisabledOperators | 预期 KeyError（严格 9 属性）；DisabledOperators schema 允许但全库 0 例，行为未知 |
| **LOD-T12** | 原版 #82688/#81681 镜头从近到远逐档截图；clone high 去掉 #103126 / clone mid 挂 #103126 对比 | 同文件三档是否真无视觉差异？dualquaternion 是否有可见效果？ |

## 11. 未决问题（`open_questions` 全 18 条见 JSON 摘要）

- **阈值单位/比较对象**：到 Camera 的直线距离、水平距离、相机高度还是别的？世界是否 cm（→200 m / 1.25 km / 2.5 km）？是否平方（√=141.4/353.6/500）？边界含不含等号？未反汇编。
- **三阈值分工/滞回**：是否简单 d<HighMid→high、d<MidLow→mid、d<LowNone→low、否则 none？有没 showroom/战场相机之分？
- **为什么 MidLowLimit 125000 / LowNoneLimit 250000 远大于 TWreckage 的 45000/25000？** 步兵武器/乘员是否有另一套相机刻度？
- **键名数据驱动还是硬编码**：3312 条全一致，原版无法判；LOD-T04 未做。
- **NoneKey / none 的真实语义**：#94254 的 RequireOthersSkeleton=True 是否意味着骨架/算子继续？超出 LowNoneLimit 后整个模板、operators、actions 如何？
- **Camera / CMMW 的真实作用**：CMMW 的 `$/Camera/CameraMoverManager` 在 scene.ndfbin 导出表找不到对象；是否只作上下文句柄？
- **继承**：RTTI `TDepictionDistanceToCameraBasedSelector` / `TAbstractDepictionSelector` / `TNamedCallbackItem<TLodSelector,OnOptionChange>`；无源码/反编译。EXE 字段串里的 OptionalLimit / CommandNameWhenOptionChanges 在 NDF 不存在——基类默认？对 TLod 是否有效？
- **TOPO 含义**：为什么 1 个 selector 是 top、828 模板与 2,447 描述符 0 top、18 个乘员共享 mesh 是 top？
- **高/中/低同 FileName 的意义**：只有 high 多 dualquaternion、descriptor/mesh 对象不同；切档到底改什么（双四元数蒙皮？LOD bias？动画更新？）？为何还要 3 个阈值（LOD-T12）？
- **乘员 25 个的 high/mid 同 mesh、low 无 mesh**：low 与 none 的区别是什么？
- **UsefulnessMask 524289 / 524290 的位义**（553/275 模板；乘员 21/4）；是否与 showroom/战场/dualquaternion 有关？
- **3 个孤儿乘员模板 / 4 个孤儿 TSubDepiction**：旧数据/预留/运行时别的方式找？为什么有 0 宿主 TSubDepiction？
- **2 个无 Actions 模板 87160/87161** 为什么保留 SubDepictions？
- **为什么 828 模板 / 1,050 直接单位共用 1 个 selector？** 有没有按枪种/兵种区分阈值的历史设计？单单位调 LOD 有没有更轻的入口？
- **11 个版本模板数 679→745→828、id 多次变**：新增是否都是新 DLC/新兵种？9 字段值跨版本不变说明什么？
- **为什么 TLod 用于武器/乘员、TWreckage 用于体表？** 仅因为残骸档需求？
- **其它补丁层**：只扫 11 个 `_ndfL_*.orig` + NDF_Win_131544 的 scene；`_ZZ_*`、`_DataMap_*`、未来补丁未扫。
- **运行时副作用**：dualquaternion 与 TLod 切换是否改变步兵骨骼/动画？low/none 时 biped 算子是否仍播放？全库 TLod descriptor 0 个 DisabledOperators，没有可对照样本。

## 12. 证据与来源

**关键实测（只读全量重算）**

- 类 `TLodSelector`，class_id **221**；1 个实例 **#94256**，top=True，无 debug 名；9 个声明属性（PROP 1350–1358），对象恰 9 属性、顺序/类型一致，9/9 全填。
- 值：`Camera` raw slot 3、`CameraMoverManagerModernWarfare` raw slot 93；`HighMidLimit 20000.0`、`MidLowLimit 125000.0`、`LowNoneLimit 250000.0`；`HighKey 'high'`、`MidKey 'mid'`、`LowKey 'low'`、`NoneKey 'none'`。
- IMPR：3 → `$/M3D/Scene/CameraPrincipale` → `NDF_Win_131544.orig` 的 `scene.ndfbin` 导出 #1 `TCameraWithMover`（InitialDataRecord #2：Fov 0.785398、FrontClipping 1000、BackClipping 5000000、Position (−1.01,−1.01,200000)）；93 → `$/Camera/CameraMoverManager`（scene 导出未定位对象）。
- 全库 126,019 对象 / 385,763 条 ObjectReference 边：入边 **828 条全来自 `TDepictionTemplate.Selector`**（828 个不同模板、各 1）；其它类/字段 0；出边 0。
- 828 模板：4 条 DA ×828；`[high,mid,low,none]`；3,312/3,312 键一致、0 失配；#94254×828、#94633×25、14 对乘员 high/mid 共享；描述符 2,447 个（2,409 带 tag、36 乘员无 tag、2 哨兵）；**0 DisabledOperators**。
- 模板来源：742 carrier（372+370；372 holder；372 module；372 单位）+ 86 subdep 目标（61 武器 + 25 乘员）。103 条 subdep 引用中 99 有宿主（61+38），4 孤儿（114617/114618/114624/114630）。737 宿主 = 678 TWreckage + 59 TLod。25 乘员里 22 在用、3 仅孤儿。
- 单位：直接 1,050 = 372 + 678（无交集）；反向闭包 **1,122**（+72）；闭包对象 9,285；旧 bigmek `units_using=1122` = 闭包；T-34 #19914 不在闭包。
- 其余计数：2,447 descriptor；2,459→2,427 mesh（617 文件名，mask 1626/819 distinct descriptors、模板 high 553/275）；18 mesh top；operator 27 对象（94255×372、94263×370、25 乘员各 1）；767 模板有 operator；801 模板有 Actions（2,363 条、108 目标；2,302+61；weapon 1..5 = 696/485/733/447/2）。
- 全包：`_ndfL_131544.orig` 2,664 ndfbin 全解析 0 失败（297,026 对象）→ 只有 `everything.ndfbin` 有 1 个 TLodSelector；11 个 `_ndfL_*.orig` 每包同样 1 个、9 字段值一致、id 与模板数变化见 §3。
- 同族：TWreckage 1,832 / TLod 828 / Debug 390 / Missile 2,103 / Pylon 22 = 5,175；对象 1/1/1/55/1=59；只有 TLod 有 LowNoneLimit/NoneKey；HighMidLimit 只在 TLod+TWreckage（均 20000）。
- EXE：偏移 22,630,128 的 `TLodSelector` 字段串块（含 OptionalLimit、HighMidLimit、MidLowLimit、LowNoneLimit、CommandNameWhenOptionChanges、HighKey、MidKey、LowKey、NoneKey）；23,272,368 附近 `TDepictionDistanceToCameraBasedSelector|TAbstractDepictionSelector|TDebugDepictionSelector|TDepictionTemplate`；`re_rtti.txt` L6177（`TLodSelector`）、L6202（`TNamedCallbackItem<TLodSelector,OnOptionChange>`）、L15558（`TDepictionDistanceToCameraBasedSelector`）。
- WSD：`XJU9_J20_CHI.unit.wsd` L368–442 的 Pilot 子外观 TLodSelector 块（同 9 值；Camera `$/M3D/Scene/CameraPrincipale`、CMMW `$/Camera/CameraMoverManager`；high/mid 共用 mesh，low/none RequireOthersSkeleton=True）。
- 社区：`visuals.md` 只有通用 Models and LODs 行；rd_mod 文档 / web_search 无字段级资料。

**主要来源**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → TLodSelector（objects=1, props=9）。
- `data/ndf/everything.ndfbin`（全量只读）；`data/orig/_ndfL_131544.orig`（2,664 ndfbin 全包）+ 10 个版本；`data/orig/NDF_Win_131544.orig` → `pc/ndf/nonpatchable/system3d/scene.ndfbin`；`data/orig/WarGame3.exe.orig`；`archive/shelved/reverse_engineering/re_rtti.txt`。
- `docs/modules/DEEP_ERRATA.md` E-001。
- 深档：[TDepictionTemplate](TDepictionTemplate.md)、[TDepictionDescriptor](TDepictionDescriptor.md)、[TWeaponModelHolder](TWeaponModelHolder.md)、[TSubDepiction](TSubDepiction.md)、[TAdditionalMaterialTags](TAdditionalMaterialTags.md)、[TDepictionPylonSelector](TDepictionPylonSelector.md)、[TDepictionMissileSelector](TDepictionMissileSelector.md)、[TCosmeticTorsoTwisterOperatorDesc](TCosmeticTorsoTwisterOperatorDesc.md)、[TCosmeticSkeletalAnimationOperatorDesc](TCosmeticSkeletalAnimationOperatorDesc.md)、[TGroupeCombatModuleDescriptor](TGroupeCombatModuleDescriptor.md)、[TApparenceModelModuleDescriptor](TApparenceModelModuleDescriptor.md)。
- 浅层：[03-visual.md](../03-visual.md) L100、[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L546、[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md)（depiction）、[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md)（外观链）。
- 社区/仓库：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md`（无字段）；`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L343–443（TLodSelector 样例）；`rd_mod-src/development/logs/2026-12-08-model-refinement.md` L125；`archive/shelved/docs/archive/handover/HANDOVER.md` L2780–2794（首次看到 #94256）；`archive/shelved/bigmek_data/schema/class_schema_all.json` L6299 / `all_units_property_stats.json` L203（1122）/ `editor_zh_labels.py` L342。
- web_search（TLodSelector / HighMidLimit / DepictionDistanceToCameraBasedSelector / Wargame Red Dragon LOD selector）：无相关公开资料（2026-12-22）。

## 13. 对旧结论的修正

1. **E-001**：`Camera` / `CameraMoverManagerModernWarfare` 的旧 `TRAN[…]` 名全部作废；按 IMPR 是 `$/M3D/Scene/CameraPrincipale` 与 `$/Camera/CameraMoverManager`。旧档「Camera 全是 TRAN[3] DefaultWorld」的说法不再成立（值本身仍是 raw slot 3）。
2. **`03-visual.md` L100 的 `TLodSelector 828` 是模板/引用数**，不是实例数；对象 = 1（#94256）。
3. **旧 bigmek `units_using=1122` 已闭环**：= 全 ObjectReference 反向闭包 1,122（直接 1,050 = 372 GroupeCombat + 678 ApparenceModel，另有 72 个经 UpgradeRequire / Transportable 等间接引用），不是 828 个模板、也不是直接宿主数。
4. **旧「TLod 与 TWreckage 阈值 20000/45000」的对照要分开**：TLod 是 20000/125000/250000（有 LowNoneLimit、没有 wrecked 字段），TWreckage 是 20000/45000 + wrecked 10000/25000（无 LowNoneLimit）。只有 HighMidLimit=20000 相同。
5. **`schema_reference` 的直译**（高中限制 / 低none限制 / 中低限制）没有语义；本档的「距离阈值」是字段名 + 同族数值 + 基类名的推断，未实测。
6. **25 个乘员模板 / 86 个 TSubDepiction 目标**不是全部「在用」：103 条 subdep 引用有 4 条无宿主，3 个乘员模板（114619/114625/114631）0 宿主；86758 虽有一条孤儿 subdep（114617），但另有宿主（68611/68612）在用。旧档若写「25 个乘员模板全被使用」需按此修正。
