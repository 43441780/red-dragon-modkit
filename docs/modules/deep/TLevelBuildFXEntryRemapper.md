# TLevelBuildFXEntryRemapper · 等级建造特效条目重映射器

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-fxremapper-b` · 状态 **needs_test** · 置信度 **推测**
> （声明结构、2 实例、15/8 条映射、入边/祖先、11 个版本层演化均为本轮只读重算；运行时是否被消费、值语义与错位假说是推断，见 §9）
> 机器可读版：[`data/modules/deep/TLevelBuildFXEntryRemapper.json`](../../../data/modules/deep/TLevelBuildFXEntryRemapper.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`（本轮 `team_task_get` 未找到该 id、任务板为空，按派工消息交付）
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）+ `data/reports/schema_reference.json` + 11 个历史层 + EXE/RTTI，只读。未启动游戏、未改 NDF。

## 0. 一句话

**全库只有 2 个的无名查表对象：`#102814`（15 条）挂 `TUnitLevelBuildViewDescriptor #94082.DefaultFxRemapper`，`#102815`（8 条）挂同一 descriptor 的 `MultiRenderTypeMaterialPackToFxRemapper{GraphicOption}`；唯一声明属性 `ActionDescriptorMap` 把 15 个 LevelBuild/景物 FX 条目名（施工、受损/摧毁、生产烟、占领）映射为 TRAN 特效名，经 46 个 Geo 被全部 23 座 FOB 共用；T-34 与普通单位不用。当前 15 个值疑似整体错位（与按名候选的 `*_Call` token 恒差 −12），运行时是否被引擎消费未测。**

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | 只有 1 个声明属性 `ActionDescriptorMap`（MapList；TableString → TRAN）的叶子数据对象；没有网格/模型/数值，不是可挂载模块 |
| 谁引用它 | **只有** `TUnitLevelBuildViewDescriptor #94082` 的两个字段：`DefaultFxRemapper`（→ `#102814`）与 `MultiRenderTypeMaterialPackToFxRemapper`（`GraphicOption` → `#102815`）；**各 1 条入边** |
| 它引用谁 | 无 ObjectReference 出边；15+8 个 value 全是 TransTableReference（不是对象） |
| 2 实例怎么分 | `#102814` = DefaultFxRemapper（15 条）；`#102815` = GraphicOption/材质包覆盖（8 条，是 15 条的子集，同键同值） |
| 怎么到 FOB | `#94082` ← 46 个 Geo.Descriptor ← 46 个 TGfxDescriptorModifyLevelBuild ← 46 个 app 模块 ← 23 个 selector + 23 个 filter ← 23 座 `Building_FOB_*`（#20835–#20857） |
| 共享 | 两者经 `#94082` 被 23 座 FOB × 2 分支共用；直接入度虽各 1，改任何一处都是全 FOB 生效 |
| T-34 | **不用**（BFS 295 个对象里 `#102814`/`#102815`/`#94082` 全 0） |
| 最可信的用途 | LevelBuild / 景物 FX 的 aspect/entry 名 → ActionDescriptor 名（TRAN）查表；EXE 的 `TSceneryDescriptorFX` / `TSceneryDescriptorFXAspectSimple{Production,Capture,Captured,Construction,Destruction}` / `…Composite{FxAspect}` 是旁证 |
| 最大坑 | 现在 15 个 value 是连续 `TRAN[150..164]`，与按名候选的 `*_Call` token 连续段 `[162..176]` 恒差 **−12**（11 个版本层皆然）——疑似数据整体错位，不能把当前值当语义映射 |

## 1. 数据画像

### 1.1 类声明与 2 个实例

`data/reports/schema_reference.json` 的 `TLevelBuildFXEntryRemapper`：`objects=2`，**1 个 prop** `ActionDescriptorMap`（MapList），used **2/2**、fill **1.0**，samples `MapList[15]` / `MapList[8]`。只读重算 `everything.ndfbin` 完全一致：类索引 **224**，声明属性 id **1371**（value_type 18 = MapList）；实例 `#102814`（15 对）与 `#102815`（8 对）都**只有这一个属性**、top-level（TOPO，`top=True`，全库 30,258 个 top 对象之二）、无 `ClassNameForDebug` / `_ShortDatabaseName`。它们是叶子数据对象，不是模块。

| 实例 | 唯一直接入边（来源字段） | 条数 | 键 | 值 |
|---|---|---|---:|---|---|
| **#102814** | `TUnitLevelBuildViewDescriptor #94082.DefaultFxRemapper`（ObjectReference） | **15** | 15 个键全有 | `TRAN[150..164]`（连续） |
| **#102815** | `#94082.MultiRenderTypeMaterialPackToFxRemapper` = `{ TRAN[103] GraphicOption → #102815 }`（MapList 的 1 对） | **8** | 15 个键的子集（8 个） | 同键同值（`TRAN 150,152,159..164`） |

- 两个实例不是「同一个表的 15/8 两个版本」：8 条是 15 条的真子集（同 key、同样 value），缺的 7 条 = `FX_Batiment_Base_Construction_SFX` + 6 个毁伤键。
- 两个实例**互不引用**，各被 `#94082` 的一个字段/一个 map 值指向；它们都是被同一个 `#94082` 引用的平级叶子。
- 它们的直接入边各只有 1 条，**没有其它类/字段引用**（全库递归扫描；包括 `List` / `MapList` / `Map` 的嵌套）。

### 1.2 十五个条目 × 当前值（全表）

`#102814` 的 MapList 顺序 = key 自然顺序 = `strings[27822..27836]`；`#102815` 顺序不同（见下）：

| # | key（TableString，strings 索引） | 当前 value（TRAN 索引） | #102814 | #102815 | 族（按名） |
|---:|---|---|:---:|:---:|---|
| 1 | `FX_Batiment_Base_Construction` (27822) | `FX_Tir_Rocket_SAMP_T200` (150) | ✓ | ✓ | 施工 |
| 2 | `FX_Batiment_Base_Construction_SFX` (27823) | `FX_Tir_Rocket_Mk84` (151) | ✓ | — | 施工 |
| 3 | `FX_Batiment_Base_Construction_Palissade` (27824) | `FX_Tir_Rocket_British_500kg_bomb` (152) | ✓ | ✓ | 施工 |
| 4 | `FX_Dest01_Batiment_Base_00_100` (27825) | `FX_Binder_Avion_Reacteur_NoSmoke` (153) | ✓ | — | 毁伤 |
| 5 | `FX_Dest01_Batiment_Base_33_100` (27826) | `FX_Tir_Rocket_ZB_500` (154) | ✓ | — | 毁伤 |
| 6 | `FX_Dest01_Batiment_Base_66_100` (27827) | `FX_Tir_Rocket_Aerea_559G1` (155) | ✓ | — | 毁伤 |
| 7 | `FX_Batiment_Base_Dest_Leger` (27828) | `FX_Tir_Rocket_FAB500` (156) | ✓ | — | 毁伤 |
| 8 | `FX_Batiment_Base_Dest_Medium` (27829) | `FX_Tir_Rocket_French_Napalm` (157) | ✓ | — | 毁伤 |
| 9 | `FX_Batiment_Base_Dest_Lourd` (27830) | `FX_Tir_Rocket_RBK_500` (158) | ✓ | — | 毁伤 |
| 10 | `FX_Prod_Batiment_Base_Smoke_33` (27831) | `FX_Tir_Rocket_BLG_66_Belouga` (159) | ✓ | ✓ | 生产 |
| 11 | `FX_Prod_Batiment_Base_Smoke_66` (27832) | `FX_Tir_Rocket_BK90_Mjolner` (160) | ✓ | ✓ | 生产 |
| 12 | `FX_Prod_Batiment_Base_Smoke_100` (27833) | `FX_Binder_Avion_Reacteur_BigNoSmoke` (161) | ✓ | ✓ | 生产 |
| 13 | `FX_Prod_Batiment_Base_Gyro` (27834) | `FX_Batiment_Base_Construction_Call` (162) | ✓ | ✓ | 生产 |
| 14 | `FX_Capture_Batiment_Base_Gyro` (27835) | `FX_Batiment_Base_Construction_SFX` (163) | ✓ | ✓ | 占领 |
| 15 | `FX_Capture_Batiment_Base_Circle` (27836) | `FX_Batiment_Base_Construction_Palissade_Call` (164) | ✓ | ✓ | 占领 |

- **key 集合（全库仅此一用）**：15 个不同 TableString，连续 `strings[27822..27836]`（从 `FX_Batiment_Base_Construction` 到 `FX_Capture_Batiment_Base_Circle`）；8 个共享键各出现 2 次、7 个仅 #102814 各 1 次（合计 30 次），全部是本类 `ActionDescriptorMap` 的 key，无其它类/字段使用。
- **`#102815` 的 MapList 顺序**：`Construction → Construction_Palissade → Smoke_100 → Smoke_66 → Smoke_33 → Prod_Gyro → Capture_Gyro → Capture_Circle`（顺序与 #102814 不同；MapList 顺序无保证，比较请按 key 排序）。
- **value 使用（全库仅此一用）**：15 个值全是连续 `TRAN[150..164]`；其中 8 个（150,152,159..164）在两张表里各 1 次=2 次，7 个（151,153..158）各 1 次。这 15 个 token **没有别的 NDF 使用者**。
- 15 个 key 的 `FX_*` 前缀有些词按序成组：`_Dest01_..._00_100 / _33_100 / _66_100`（受击/损毁百分比？）与 `Dest_Leger / Medium / Lourd`（轻/中/重毁），`Prod_..._Smoke_33/66/100`（生产烟阶段）、`Capture_...`（占领）。按名归组不是官方语义。

### 1.3 值不是按名对应，而是「往前错 12 个」的连续块

- 单看名字，#102814 第 i 个 key（i=0..14）最该找的 15 个 token 是**连续**的 `TRAN[162..176]`（形如 key + `_Call`；`FX_Batiment_Base_Construction_SFX` 本身即 163；`Leger` 注意 token 是 `leger`）：

```text
162 FX_Batiment_Base_Construction_Call
163 FX_Batiment_Base_Construction_SFX
164 FX_Batiment_Base_Construction_Palissade_Call
165 FX_Dest01_Batiment_Base_00_100_Call
166 FX_Dest01_Batiment_Base_33_100_Call
167 FX_Dest01_Batiment_Base_66_100_Call
168 FX_Batiment_Base_Dest_leger_Call
169 FX_Batiment_Base_Dest_Medium_Call
170 FX_Batiment_Base_Dest_Lourd_Call
171 FX_Prod_Batiment_Base_Smoke_33_Call
172 FX_Prod_Batiment_Base_Smoke_66_Call
173 FX_Prod_Batiment_Base_Smoke_100_Call
174 FX_Prod_Batiment_Base_Gyro_Call
175 FX_Capture_Batiment_Base_Gyro_Call
176 FX_Capture_Batiment_Base_Circle_Call
```

- 当前表的值正好是**前一个相邻的 15-token 连续块** `TRAN[150..164]`：第 i 个 = `150+i`，而按名候选 = `162+i`，**15/15 恒差 −12**，0 条同名匹配。
- `TActionCall` 侧的数字（旁证）：154 个 `TActionCall.Action` 使用了 165–176 这 12 个 `*_Call` token（165×23、166×30、167×11、168/169/170 各 1、171×9、172×1、173×40、174×28、175×7、176×2）；**162–164 在 NDF 里没有 `TActionCall` 引用**。154 个 TActionCall 被 `TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch`（334 条）/`TSequencingActionHappening.ActionDescriptor`（9 条）/`TSimultaneousAction.Actions`（2 条）引用。
- 但 `TActionCall` 深档也明确：T-34 的开火链用的正是 `FX_Dest01_Batiment_Base_33_100_Call`、`FX_Dest01_Batiment_Base_66_100_Call`、`FX_Prod_Batiment_Base_Gyro_Call`、`FX_Prod_Batiment_Base_Smoke_33_Call` 等「建筑名」token——**这些名字是通用 FX 库 key，会跨语义复用**，所以不能靠名字断言「施工就该用 Construction_Call」。

## 2. 对象图里它在哪（ANZ 例）

```text
Building_FOB_ANZ #20835 (TUniteDescriptor, Modules[15]='ApparenceModel')
└─ TModuleSelector #34313 (ControllerName='MainApparenceController')
   ├─ Default → TApparenceModelModuleDescriptor #47209
   │     GfxDescriptor → TGfxDescriptorModifyLevelBuild #58909
   │        ├─ LevelBuildStateGeoDatabaseModification → TGfxLevelBuildStateGeoDatabaseModification #81096
   │        └─ LevelBuildGeoDatabaseModification → TGfxLevelBuildGeoDatabaseModification #81097
   │              Descriptor → TUnitLevelBuildViewDescriptor #94082
   └─ Selection[0] → TModuleSelectorFilter #47208 (Condition #47303: ParamId 11 == 2)
         Descriptor → TApparenceModelModuleDescriptor #58908
            GfxDescriptor → TGfxDescriptorModifyLevelBuild #81095
               └─ LevelBuildGeoDatabaseModification → TGfxLevelBuildGeoDatabaseModification #94081
                     Descriptor → #94082 (同一个 TUnitLevelBuildViewDescriptor)
```

`TUnitLevelBuildViewDescriptor #94082`（全库唯一、18 个声明属性全填）：

```text
#94082
├─ DefaultFxRemapper → TLevelBuildFXEntryRemapper #102814                         [15 条]
└─ MultiRenderTypeMaterialPackToFxRemapper = { TRAN[103] GraphicOption → #102815 } [8 条]
```

- `#94082` 的入边 **46 条**，全部来自 46 个 `TGfxLevelBuildGeoDatabaseModification.Descriptor`（Default 23 + filter 23）；它是全库唯一的 `TUnitLevelBuildViewDescriptor`。
- 链：46 Geo ← 46 `TGfxDescriptorModifyLevelBuild` ← 46 `TApparenceModelModuleDescriptor.GfxDescriptor` ← 23 `TModuleSelector.Default` + 23 `TModuleSelectorFilter.Descriptor` ← 23 座 `TUniteDescriptor`（`Building_FOB_ANZ #20835` … `Building_FOB_YUG #20857`）。23 个 filter 的 Condition 全是共享 `#47303`（ParamId 11 == 2，入度 2231）。
- `#102814` / `#102815` 的直接入边各 **1** 条，全来自 `#94082`；逆 BFS 祖先 **575 个（含自身）**：TWargameNationDeck 288、TLimitationPerUnit 56、TApparenceModelModuleDescriptor 46、TGfxDescriptorModifyLevelBuild 46、TGfxLevelBuildGeoDatabaseModification 46、TModuleSelectorFilter 23、TModuleSelector 23、TUniteDescriptor 23、TUnitSpawnInfos 5、TEugBListPBaseClass 4、TShowRoomNdfDeck 3、TShowRoomNdfDeckPack 3、TAllUnits 1、TWargameDecks 1、TEugBDicoPBaseClass 1、TIASkirmishList 1、TIASkirmishDescriptor 1、TShowRoomNdfDeckManager 1、TShowRoomDeckSerializer 1、TUnitLevelBuildViewDescriptor 1、TLevelBuildFXEntryRemapper 1（自身）等。
- **23 座 FOB 的 BFS 都同时可达 `#102814`、`#102815`**；`Building_FOB_ANZ #20835` BFS 107 个对象含两者。
- **T-34 不用**：`Unit_T34_85M #19914` 的 BFS 295 个对象里 `#102814` / `#102815` / `#94082` 均为 0（也不到 46 个 Geo / 46 个 TGfxDescriptorModifyLevelBuild）。T-34 外观走 `TApparenceModelModuleDescriptor #28611 → Depiction #41578 → TDepictionTemplate #53658 → TDepictionDescriptor #70657…`；它的 TActionCall 也使用同名 `FX_Dest01_…_Call` token，但那是 DepictionTemplate.Actions 的开火调用，与本类无关。
- `#94082` 中与 FX 相关的其它字段：`FxMode=32768`；`PropertyToken` 7 项（见 §3.1）。其余字段见既有 LevelBuild 深档（SymbolDatabaseProxy/StateDatabaseProxy/ImposteurSystemProxy/Modes/Ranges/…）。

## 3. 语义推断：它应该做什么

### 3.1 key 的四个族对得上 `#94082.PropertyToken` 的 7 个状态名

| key 族（15 条） | key 名 | `#94082.PropertyToken`（7 个）里看着对应的 |
|---|---|---|
| 施工 3 | `FX_Batiment_Base_Construction`、`_SFX`、`_Palissade` | `NiveauConstruction`（施工等级） |
| 毁伤 6 | `FX_Dest01_Batiment_Base_00_100 / _33_100 / _66_100`、`FX_Batiment_Base_Dest_Leger / Medium / Lourd` | `NiveauDegat`（受损）、`NiveauDestruction`（摧毁）、`BatimentDestroyed` |
| 生产 4 | `FX_Prod_Batiment_Base_Smoke_33 / 66 / 100`、`FX_Prod_Batiment_Base_Gyro` | `NiveauProduction`（生产） |
| 占领 2 | `FX_Capture_Batiment_Base_Gyro`、`FX_Capture_Batiment_Base_Circle` | `NiveauCapture`、`NiveauCaptured` |

这只是**按名字的归组**（不是引擎文档）：`#94082` 的 `PropertyToken` 就是 `[NiveauDegat, NiveauProduction, NiveauCapture, NiveauCaptured, NiveauConstruction, NiveauDestruction, BatimentDestroyed]`。它让「本表 = FOB/LevelBuild 的这些状态切换时挑哪个 FX」的读法很自然，但不构成证明。

### 3.2 EXE / RTTI 的同族邻居

`data/orig/WarGame3.exe.orig` 的类-字段名块（@22968796–22969236）按顺序是：

```text
TSceneryDescriptorFX            { ActionDescriptorName, ActionDescriptor, TransitionFx }
TLevelBuildFXEntryRemapper      { ActionDescriptorMap }
TSceneryDescriptorFXAspect
TSceneryDescriptorFXAspectSimple { Production, Capture, Captured, Construction, Destruction }
TSceneryDescriptorFXAspectComposite { FxAspect }
```

RTTI 里（`archive/shelved/reverse_engineering/re_rtti.txt`）：L11136 `TSceneryDescriptorFXAspect`、L11157–11160 `TSceneryDescriptorFX` / `TLevelBuildFXEntryRemapper` / `TSceneryDescriptorFXAspectSimple` / `TSceneryDescriptorFXAspectComposite`；L11115–11120 有 `evector<refptr<TSceneryDescriptorFXAspect>>` 的 PropertyTraits；L9211 有 `refptr<TLevelBuildFXEntryRemapper>` 的 PropertyTraits；L9215/9268 有 `TFastHashMap<const TMultiRenderTypeMaterialPack*, const TLevelBuildFXEntryRemapper*>` 的 PropertyTraits / FastAndDumbReadWriteField。

读法（推测）：`TSceneryDescriptorFXAspectSimple` 的五个字段 `Production / Capture / Captured / Construction / Destruction` 正是「状态 aspect」，每个 aspect 给一个 `ActionDescriptorName`；`TSceneryDescriptorFX` 再由 `ActionDescriptor` / `TransitionFx` 找到实际动作；`TLevelBuildFXEntryRemapper.ActionDescriptorMap` 则把 aspect/entry 名 → ActionDescriptor 名（TRAN token）查表。`TSceneryDescriptorFX*` 只在 EXE 出现，NDF 375 类里没有实例——数据/逻辑在引擎侧，无法在 ndfbin 里改。

### 3.3 假说

- **H1（较可能）**：LevelBuild / 景物描述符的 FX aspect 系统在状态切换时按「条目名」查 `ActionDescriptorMap`，取到 TRAN 的 ActionDescriptor 名去播放；`#94082.DefaultFxRemapper` 是默认表，`#102815` 是某个 `MultiRenderTypeMaterialPack` 的覆盖表。
- **H2**：这是遗留/从未消费（或已坏）的数据；NDF 没有任何代码型消费者，value 错位 11 个版本没人修，FOB 的施工/毁伤/生产/占领 FX 实际由 TActionCall 的 `*_Call` 直接驱动（另一种链）。

哪个成立只能靠 §8 的实验（T-LBFXR-01…07）。

## 4. 11 个版本层：偏移不是一次性的

从 `data/reports/game_layers.json` 的 depot 顺序，取 `data/orig/_ndfL_*.orig` 拆出的 11 个累积层（`%TEMP%\wgr_everything__ndfL_*.ndfbin`）逐层重算。每层的类/对象数不同，id 也随层变（同层两对象 id 相邻）：

| depot 层 | 两个 remapper id | 15 值的 TRAN 区间 | 同名候选区间 | 偏移 |
|---|---|---:|---:|---:|
| 48574, 49125, 49964 | 93281, 93282 | 136–150 | 147–161 | **−11** |
| 58710 | 97876, 97877 | 148–162 | 160–174 | −12 |
| 59095 | 98077, 98078 | 148–162 | 160–174 | −12 |
| 59638, 68335, 72352, 116084 | 98079, 98080 | 148–162 | 160–174 | −12 |
| 130278, 131544（当前 everything） | **102814, 102815** | **150–164** | **162–176** | **−12** |

- 11 层 **key 集完全不变**（15 个）、MapList 长度始终 15/8、`#102815` 始终与 `#102814` 同键同值、`#102815` 始终是 8 键子集（哪 8 个也不变）。
- 每层的 15 个 value 都**连续**（长度=15 的窗口），且同一层 15 个 key 的**偏移都相同**；**没有任何一层**有任何键对上同名 `*_Call`。
- 值块随版本整体右移：136→148→150；`ids` 也变。这种「每个版本把整段 token 窗口搬家」的形态更像生成/下标错位，不是按语义挑 FX；但仍是推测。
- 另：`#94082.MultiRenderTypeMaterialPackToFxRemapper` 的 key 也变过：48574–49964 为 `TRAN[100] CameraMoverManager`，58710–116084 为 `TRAN[102] GraphicOption`，130278/131544 为 `TRAN[103] GraphicOption`。这片 token 邻域存在随版本改名/重排，**别把 key 当稳定枚举**。RTTI 说这个字段是 `TFastHashMap<const TMultiRenderTypeMaterialPack*, const TLevelBuildFXEntryRemapper*>`，而 NDF 的 key 只是 TRAN token；`TMultiRenderTypeMaterialPack` 本身不在 375 类里。

## 5. 共享、克隆与怎么改

| 对象 | 入度 | 处理 |
|---|---:|---|
| `#102814` | 1（`#94082.DefaultFxRemapper`） | 改前 clone `#94082` + `#102814` |
| `#102815` | 1（`#94082.MultiRenderTypeMaterialPackToFxRemapper` 的 `GraphicOption` 值） | 改前 clone `#94082` + `#102815` |
| `#94082` TUnitLevelBuildViewDescriptor | **46**（46 个 Geo.Descriptor） | 先 clone `#94082`；只让目标 FOB 的 clone Geo.Descriptor 指 clone `#94082` |
| 46 Geo / 46 ModifyLevelBuild / 46 app 模块 | 各 1 | 要只改某 FOB 某一分支时按 LevelBuild 深档的整链 clone 清单；至少 Geo→Descriptor 这一层必须 clone |

### 5.1 定位（ANZ）

- `Building_FOB_ANZ #20835` → `Modules[15]`（`ApparenceModel`）→ `TModuleSelector #34313` → `Default` `#47209` → `GfxDescriptor #58909` → `LevelBuildGeoDatabaseModification` → `Geo #81097` → `Descriptor #94082` → `DefaultFxRemapper #102814`。
- 同一 `#94082` 的 `MultiRenderTypeMaterialPackToFxRemapper`（1 对：`TRAN[103] GraphicOption → #102815`）。
- filter 支：`#47208`（Condition `#47303` 11==2）→ `#58908` → `#81095` → `Geo #94081` → 同一 `#94082`。
- **NDF 里没有「LevelBuild 模块」**可挂：不要找 `TLevelBuildFXEntryRemapper` 的 ControllerName / Modules 槽，它只在 `#94082` 的两个字段底下。

### 5.2 克隆与接回

1. clone `#94082` → `v'`。
2. clone 要改的 remapper：`#102814`（15 条）→ `r1'`；`#102815`（8 条）→ `r2'`。
3. 在 `v'` 上：`DefaultFxRemapper → r1'`；`MultiRenderTypeMaterialPackToFxRemapper` 的 `GraphicOption` 值 → `r2'`。
4. 把目标 FOB 的 `Geo.Descriptor` 指 `v'`（只改 Default 支就只改 `#81097`，只改 filter 支就只改 `#94081`；两支都要就两支都改）。
5. 其余上游（selector / app / GfxDescriptorModifyLevelBuild / Geo）要 clone 时按 `TGfxDescriptorModifyLevelBuild` 深档 §6.1 的清单。

### 5.3 MapList 在编辑器里怎么改

- `%TEMP%` 副本实测：`copy data/editor/project.json` → `unit_editor.py --project <tmp> import-unit Building_FOB_ANZ` → 输出 `imported Building_FOB_ANZ: +75 modules, units=2, external=4`，得到模块 id **`tlevelbuildfxentryremapper_102814`** / **`tlevelbuildfxentryremapper_102815`**。原 `data/editor/project.json` 没有 FOB，也没有这两对象。
- `ActionDescriptorMap` 在编辑器模型里是一个整表：`{"$map": [[{"$str": "FX_..."}, {"$tran": "FX_..."}], ...]}`（key 用 `$str`，value 用 `$tran`）；不能写 `@对象 id`。`unit_editor.py set <模块id> ActionDescriptorMap json:{"$map":[...]}` 需整表写回（或改 project.json 的 props）。
- 示例（**只示例，不要原样用**；这是 #102814 现在的头两对）：

```json
{"$map": [
  [{"$str": "FX_Batiment_Base_Construction"}, {"$tran": "FX_Tir_Rocket_SAMP_T200"}],
  [{"$str": "FX_Batiment_Base_Construction_SFX"}, {"$tran": "FX_Tir_Rocket_Mk84"}]
]}
```

- `#102815` 的 8 个 key：#102814 15 个去掉 `FX_Batiment_Base_Construction_SFX` 与 6 个毁伤键；**两边独立**，要两条路径都改必须分别写。

### 5.4 建议的试验顺序

1. clone `#94082` + 两 remapper 原样接回，先确认无变化（T-LBFXR-01）。
2. 只改 `r1'` 一个键（`FX_Prod_Batiment_Base_Smoke_100`）为一个合法 TRAN，观察生产烟（T-LBFXR-02）。
3. 再把 15 条全改成按名候选 `*_Call`（162..176）看是否「纠偏」生效（T-LBFXR-03）。
4. 区分 DefaultFxRemapper 与 GraphicOption 路径、做空表/缺字段回退（T-LBFXR-04/05）。

## 6. 坑

1. **LevelBuild 不是等级**：它是关卡静态建筑/场景数据库子系统（`TLevelBuildGeoDatabase` / `StateGeoDatabase` / `SymbolDatabase`；原版 `mapconstante.ndfbin` 有 `TLevelBuildGeoDatabase` 实例），不是升级等级或普通 LOD。本类只是它的 FX 条目重映射表。
2. **不是模块**：只有 1 个声明属性 `ActionDescriptorMap`，没有 `ClassNameForDebug` / `_ShortDatabaseName` / `ControllerName`，没有网格/模型/数值。不要塞进 `Modules`。
3. **不要就地改**：`#102814`/`#102815` 各 1 条直接入边，但经 `#94082`（46 条入边）被 23 座 FOB 的两条分支共用。改 `#94082`、remapper、或任一 value 前先 clone。
4. **类型**：key 是 `TableString`，value 是 `TransTableReference`（不是 ObjectReference）。不能写 `@id`/对象 id；不能写成 `@102814`。key 大小写敏感：`FX_Batiment_Base_Dest_Leger` 的 `leger` 只有 l 小写；`Medium`/`Lourd` 首字母大写。
5. **两个对象不是一张表的两个版本**：`#102815` 的 8 条是 `#102814` 15 条的子集（同键同值），缺 `Construction_SFX` + 6 个毁伤键；`#102814` 由 `DefaultFxRemapper` 用，`#102815` 由 `MultiRenderTypeMaterialPackToFxRemapper{GraphicOption}` 用。只改一个不会同步另一个。
6. **名字会骗人**：值多是火箭/飞机引擎名（施工→`FX_Tir_Rocket_SAMP_T200`），不能按名字推实际特效。TActionCall 深档证据：T-34 开火也使用 `FX_Dest01_Batiment_Base_33_100_Call` / `FX_Prod_Batiment_Base_Gyro_Call` 等「建筑名」——这些是通用 FX 库 key，跨语义复用。
7. **错位强线索（仍是推测）**：#102814 的 15 值在 131544 是连续 `TRAN[150..164]`，逐个与按名候选的 15 个 `*_Call` token（162..176）差 −12；#102815 同样；11 个累积层全如此（48574/49125/49964 的 15 值是 136..150，差 −11）。每层值块连续、key 集不变、偏移恒定、0 条同名匹配。像生成时整体错位/旧下标，不像手工语义映射；无源码/反汇编，不能断言是 bug，实验时当假设。
8. **即使按名换成 `*_Call` 也有坑**：162–164（`Construction_Call` / `Construction_SFX` / `Construction_Palissade_Call`）在 NDF 中没有 `TActionCall` 引用（只有 165–176 的 12 个被 154 个 TActionCall 用）；不能因为缺 TActionCall 就断定这 3 个 token 无效（ActionDescriptor 在引擎侧，不一定在 NDF）。
9. **`MultiRenderTypeMaterialPackToFxRemapper` 的 key 语义未定**：本版 `TRAN[103] GraphicOption`；最早三层是 `TRAN[100] CameraMoverManager`；RTTI 真实类型是 `TFastHashMap<const TMultiRenderTypeMaterialPack*, const TLevelBuildFXEntryRemapper*>`。NDF key 只是 token，不是 `TMultiRenderTypeMaterialPack` 对象（该类不在 375 类里）；别当画质枚举/材质包名。
10. **MapList 顺序无保证**：`#102814` 与 `#102815` 对同样键的排列不同；比较/生成 diff 按 key 排序，不靠位置。
11. **别混淆消费侧**：`TSceneryDescriptorFX` / `TSceneryDescriptorFXAspectSimple` 只在 EXE 字符串/RTTI，NDF 375 类没有实例，无法在 ndfbin 里改；在 NDF 可改的只有本类表。
12. **trans 名不对题是普遍现象**（`#94082.StateDatabaseProxy=92→CommonTexture_MotherCountryFlag_YUG`）；`n.trans` 解析出的 value 名只是现状，不能把 token 名当权威语义。本类 value 名是 FX 样式，仍别凭名推断。
13. **top-level 无 debug 名**：两者都是 TOPO（`top=True`，全库 30,258 个 top 对象之二），定位只能按 id 或 `#94082` 链；别在单位模块列表里找。
14. **T-34 不用**：全库只有 23 座 FOB 可达；不要为改 T-34 特效动它。
15. **纠偏风险**：一次改 15 条（clone 表）会同时影响接上的 FOB 的施工/毁伤/生产/占领全部状态；先在测试档只接一条分支、留一条对照并备份。

## 7. 证据

- `data/reports/schema_reference.json` → `TLevelBuildFXEntryRemapper`：objects=2；唯一 prop `ActionDescriptorMap`（MapList），used 2/2、fill 1.0、samples `["MapList[15]","MapList[8]"]`。
- 只读重算 `data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 strings / 16,219 trans / 30,258 top）：本类 **index 224**，声明属性 **id 1371**（value_type 18=MapList）；`#102814` 15 对、`#102815` 8 对，均 top=True，无 debug 名，各自只有 `ActionDescriptorMap` 一个属性。
- 全库 ObjectReference 计数：沿用仓内口径 **385,763**（不含 T_MAP 容器）；含 T_MAP 内 49 条为 385,812（差正好 49，已核对）。本类相关入边两种口径都是 2 条（各 1）。
- key：15 个不同 TableString 连续 `strings[27822..27836]`；`#102814` 按此顺序收全 15，`#102815` 收其中 8。字符串使用：共享的 8 个键各 2 次、其余 7 个各 1 次（合计 30 次），全是本类 `ActionDescriptorMap` 的 key，无其它类/字段使用。
- 两表对相同键的 value 完全相同；`#102815` 的 MapList 顺序是 Construction→Construction_Palissade→Smoke_100→Smoke_66→Smoke_33→Prod_Gyro→Capture_Gyro→Capture_Circle。
- value：131544 里全是连续 `TRAN[150..164]`（名见 §1.2）；8 个（150,152,159..164）各 2 次、7 个（151,153..158）各 1 次，全部只来自本类；15 个 token 无其它 NDF 使用者。按名候选是 `TRAN[162..176]`（见 §1.3）；#102814 每个值 = 对应 token − 12，15/15 满足，无一条同名匹配。
- TActionCall：154 个 `TActionCall.Action` 用 165–176 的 12 个 `*_Call` token（165×23、166×30、167×11、168/169/170 各 1、171×9、172×1、173×40、174×28、175×7、176×2）；162–164 无 TActionCall.Action 引用。154 个 TActionCall 的引用：TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch 334、TSequencingActionHappening.ActionDescriptor 9、TSimultaneousAction.Actions 2。`TActionCall` 深档：T-34 开火链也用 `FX_Dest01_Batiment_Base_33_100_Call` 等（名称复用）。
- 唯一直接入边：`#94082.DefaultFxRemapper → #102814`（ObjectReference）；`#94082.MultiRenderTypeMaterialPackToFxRemapper`（MapList，1 对）：key `TRAN[103] "GraphicOption"` → `#102815`。各恰 1 条入边，全库扫描无第二来源。
- `#94082` = `TUnitLevelBuildViewDescriptor` 全库唯一（18 个声明属性全填）；46 条入边全来自 46 个 `Geo.Descriptor`（TGfxLevelBuildGeoDatabaseModification，Default 23 + filter 23）。链：46 Geo ← 46 `TGfxDescriptorModifyLevelBuild.LevelBuildGeoDatabaseModification` ← 46 `TApparenceModelModuleDescriptor.GfxDescriptor` ← 23 `TModuleSelector`（Default）/23 `TModuleSelectorFilter`（Descriptor，Condition 全 `#47303` P11==2）← 23 个 `TUniteDescriptor` `Building_FOB_ANZ #20835…Building_FOB_YUG #20857`。
- 可达性：逆 BFS 祖先 **575**（含自身，分布见 §2）；23 座 FOB 的 BFS 都同时含两对象；`Building_FOB_ANZ #20835` BFS 107 个对象含两者；`Unit_T34_85M #19914` BFS 295 个对象里两者全 0。
- 版本层（11 个累积 ndfbin）：见 §4 表。48574/49125/49964 → id 93281/93282、值 136–150（−11）；58710 → 97876/97877、59095 → 98077/98078、59638/68335/72352/116084 → 98079/98080、值 148–162（−12）；130278/131544 → 102814/102815、值 150–164（−12）。11 层 key 集不变、始终 15/8 子集同值、每层值都连续、每层偏移一致、0 条同名匹配。
- EXE 字符串（`data/orig/WarGame3.exe.orig`）：@22968796 `TSceneryDescriptorFX` → @22968820 `ActionDescriptorName` / @22968844 `ActionDescriptor` / @22968864 `TransitionFx`；@22969028 `TLevelBuildFXEntryRemapper` → @22969056 `ActionDescriptorMap`；@22969076 `TSceneryDescriptorFXAspect` → Simple @22969104 → `Production/Capture/Captured/Construction/Destruction` @22969140–22969188；@22969200 `TSceneryDescriptorFXAspectComposite` → @22969236 `FxAspect`。@22862781 `TUnitLevelBuildViewDescriptor` 字段块含 `DefaultFxRemapper` / `MultiRenderTypeMaterialPackToFxRemapper`。
- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：L11136 `TSceneryDescriptorFXAspect`、L11157–11160 `TSceneryDescriptorFX` / `TLevelBuildFXEntryRemapper` / `TSceneryDescriptorFXAspectSimple` / `TSceneryDescriptorFXAspectComposite`；L11115–11120 `evector<refptr<TSceneryDescriptorFXAspect>>` 的 PropertyTraits；L9211 `refptr<TLevelBuildFXEntryRemapper>` 的 PropertyTraits；L9215/9268 `TFastHashMap<const TMultiRenderTypeMaterialPack*, const TLevelBuildFXEntryRemapper*>` 的 PropertyTraits / FastAndDumbReadWriteField。
- 编辑器读取（只在 `%TEMP%` 副本）：copy `data/editor/project.json` → `unit_editor.py --project tmp import-unit Building_FOB_ANZ` → `imported Building_FOB_ANZ: +75 modules, units=2, external=4`；产生 `tlevelbuildfxentryremapper_102814`、`tlevelbuildfxentryremapper_102815`；ActionDescriptorMap 在 editor model 里是 `{"$map": [[{"$str":"…"},{"$tran":"…"}], …]}`；原 `data/editor/project.json` 中 grep 不到 `TLevelBuildFXEntryRemapper` / `94082` / `Building_FOB_ANZ`。
- 旧档对账：`docs/UNIT_SCHEMA.md:482` 行 `TLevelBuildFXEntryRemapper | 2 | 1 | ActionDescriptorMap`；`docs/modules/03-visual.md:60–63` 只写 GfxDescriptor 支路（47=46+1），未提本类；`TGfxDescriptorModifyLevelBuild` 深档 §4.1（L186–210）已抄两张表的 15/8 映射，但未发现值偏移问题；`TGfxLevelBuildGeoDatabaseModification` 深档 §3 给出 `#94082` 与该两字段（L145–146、L161）。
- grep/外部检索：全仓 grep `FXEntryRemapper` 只命中 3 个已验收 LevelBuild 深档、旧 schema、EXE/RTTI 与本轮待写档；`archive/research` 下 `TSceneryDescriptorFX`、`ActionDescriptorName`、`ActionDescriptorMap`、`DefaultFxRemapper` 均 0 命中。web_search 2026-12-22：`"TLevelBuildFXEntryRemapper"`、`"FX_Batiment_Base_Construction_Call"`、`"FX_Batiment_Base_Construction"` Wargame、`"ActionDescriptorMap" "LevelBuild"` → 无相关社区资料。

## 8. 实验规格（全部 not_run，由 lead 统一测试通道执行）

| id | 做什么 | 预期 / 判据 |
|---|---|---|
| **T-LBFXR-01** | `%TEMP%` 工程 import-unit FOB_ANZ；clone `#94082→v'`、`#102814→r1'`、`#102815→r2'`（原样），`v'.DefaultFxRemapper=r1'`，GraphicOption→r2'；ANZ Default 支 Geo `#81097.Descriptor→v'`（filter 支留原 #94082） | 与未改表现一致、无报错 → clone 链安全、可作基线；不同 → clone/重接有副作用 |
| **T-LBFXR-02** | 只改 `r1'` 的 `FX_Prod_Batiment_Base_Smoke_100` → 另一合法 TRAN（如 `FX_Tir_Rocket_SAMP_T200` 或 `FX_Prod_Batiment_Base_Smoke_100_Call`）；只接 ANZ Default 支，看生产/施工烟 | 若被查则 Smoke_100 特效变化/异常；无变化 → 未消费/被 #102815 覆盖/key 不匹配 |
| **T-LBFXR-03** | 纠偏假设：`r1'` 的 15 个 value 全改成按名候选 `TRAN[162..176]`（`Construction_SFX` 用 163；`leger` 小写），`r2'` 的 8 条同样改；`v'` 接 ANZ 两支 Geo，对比原版 FOB 的施工/受损/摧毁/生产/占领 FX | 若错位假设成立且表被读 → 状态 FX 变「对题」或至少不同；无变化 → 表未被消费或引擎按当前 offset 使用 |
| **T-LBFXR-04** | 分路径：`v1'`（DefaultFxRemapper→clone 8 键 r2'，GraphicOption 也→r2'）与 `v2'`（DefaultFxRemapper→clone 15 键 r1'，GraphicOption 也→r1'）；另组删 `MultiRenderTypeMaterialPackToFxRemapper`。分别接 ANZ，比较 FX（如能设 GraphicOption 则分档） | 若互为默认/材质包覆盖，则改哪个只影响其档位；恒定一致 → 只有其一被读或有命中顺序 |
| **T-LBFXR-05** | clone `#94082`：A) DefaultFxRemapper→空 ActionDescriptorMap 的 remapper；B) 删 DefaultFxRemapper；C) 清空 clone remapper 的 map（或删属性）；分别接 ANZ Default 支 | 被查则 FX 消失/回退默认（如 `TRAN[9833] DefaultUnitLevelBuildViewDescriptor`）/报错；完全不变 → 不参与 |
| **T-LBFXR-06** | clone `r1'`，只把 key `FX_Prod_Batiment_Base_Smoke_100` 改 `..._X`（或另一族名）；接 clone `#94082` 到 ANZ，看生产烟 | 若按 key 字面匹配，改名后该条不命中（回退/不变）；仍变化 → 不是按该名字查表 |
| **T-LBFXR-07** | 破坏性共享验证（独立测试档）：不 clone，直接把 `#94082.DefaultFxRemapper` 改指 clone 的 8 键 `#102815'`，观察 23 座 FOB；随后恢复 | 23 座 FOB 同时受影响 → 证实 `#94082` 共享；只有某国/分支变 → 另有路径 |

规格全文（条件、判据）见 JSON 的 `tests`。

## 9. 未知项（open questions）

1. 运行时是否真的消费本类、由谁调用（`TSceneryDescriptorFX` / LevelBuild 视图？）无源码、无反汇编可证；NDF 内只有 `#94082` 的两个字段引用。
2. `ActionDescriptorMap` 的值应为哪组 token：当前 15 个值 `TRAN[150..164]` 与按名候选的 15 个 `*_Call` token `TRAN[162..176]` 恒差 −12（11 层一致，最早 3 层 −11）。这是历史遗留索引错位 bug、旧版本 token 改名，还是故意如此？按名纠偏后 FOB FX 会怎样？
3. 为什么 15 个 value 总是一段连续 token、且随版本整体平移（136→148→150）；生成器是按数组下标而不是按名字填表吗？
4. 15 个 key（`FX_Batiment_Base_...`）是 TableString，NDF 里只在本类出现（不是 TRAN）；引擎在何处把 aspect 名（Construction/Destruction/…）与这些 key 关联？它们与 `#94082.PropertyToken` 的 7 个状态名如何一一对应？
5. `TSceneryDescriptorFX` 的 `ActionDescriptorName` / `ActionDescriptor` / `TransitionFx`，`TSceneryDescriptorFXAspectSimple` 的五个字段，以及 `TSceneryDescriptorFXAspectComposite.FxAspect` 的真实类型与语义；这些类只在 EXE 出现，NDF 无实例，运行时数据来自哪里？
6. `#102815` 的 8 条子集为何恰是 Construction / Construction_Palissade / Prod Smoke×3 / Prod Gyro / Capture Gyro / Capture Circle（无 Construction_SFX、无 6 个毁伤键），它与 `#102814` 的 15 条是什么分工？
7. `MultiRenderTypeMaterialPackToFxRemapper` 的 key：当前 `TRAN[103] GraphicOption`，最早三层是 `TRAN[100] CameraMoverManager`；RTTI 真实类型是 `TFastHashMap<const TMultiRenderTypeMaterialPack*, const TLevelBuildFXEntryRemapper*>`。它是画质选项、材质包（`TMultiRenderTypeMaterialPack` 不在 NDF 375 类里）还是别的？为什么 key 也随版本变名？
8. `ActionDescriptorMap` 缺键 / 空表 / 删字段时的回退链是什么？会回落到 `DefaultFxRemapper`、`TRAN[9833] DefaultUnitLevelBuildViewDescriptor`，还是无 FX/报错？
9. 值 token 是仅按名字解析到 GFX/FX 定义吗？当前 15 个值中 12 个（除 162–164）在 NDF 无 TActionCall 引用，而 165–176 被 154 个 TActionCall 使用；是否存在不经 TActionCall 的 ActionDescriptor 库（引擎侧 GFX Everything）使这些值合法？
10. 本类是否也用于非 FOB 的 LevelBuild 静态场景、地图装饰或 ShowRoom？（everything 只有 2 实例、`#94082` 链仅 FOB；`mapconstante` 等 NDF 之外的数据是否引用这些 key 名未知。）
11. 为什么 `#102814` 与 `#102815` 不合并/不共享：是生成器按字段各建一份，还是未来要分叉？
12. 两张表是否为从未消费的遗留死数据（value 错位却 11 层没人修）？若是，FOB 的施工/受损/生产/占领 FX 实际由哪条链驱动（是否为 TActionCall.Action 的 `*_Call` 调用）？

## 10. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）
- `data/reports/schema_reference.json` → `TLevelBuildFXEntryRemapper`（objects 2；`ActionDescriptorMap` MapList used 2/2 fill 1.0；samples `MapList[15]`/`MapList[8]`）
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py` / `nest_graph.py`（本轮只读重算：类、属性、键值、入边、祖先、可达性）
- `data/reports/game_layers.json` + `data/orig/_ndfL_*.orig` → `%TEMP%` 的 11 个累积层 `wgr_everything__ndfL_*.ndfbin`（逐层重算 remapper；统计脚本只在 `%TEMP%`，未入仓库）
- `docs/UNIT_SCHEMA.md:482`（`TLevelBuildFXEntryRemapper | 2 | 1 | ActionDescriptorMap`）
- `docs/modules/03-visual.md:60–63`（GfxDescriptor 支路 47=46+1；未提本类）
- `docs/NDF_DATA_GRAMMAR.md:33,58,80`（TRAN 16,219 条；MapList；TransTableReference 指向 TRAN 表）
- `data/modules/deep/TGfxDescriptorModifyLevelBuild.json` 与 `docs/modules/deep/TGfxDescriptorModifyLevelBuild.md` §4.1（L186–210）、§5（L222）、§6.2（L247）、pitfall（L272）
- `data/modules/deep/TGfxLevelBuildGeoDatabaseModification.json`（#94082 / 46 Geo / Descriptor 链）
- `data/modules/deep/TGfxLevelBuildStateGeoDatabaseModification.json`（State 入边与共享拓扑）
- `data/modules/deep/TDepictionTemplate.json`（Depiction 外观程序、Actions/Happening 树）
- `data/modules/deep/TActionCall.json` 与 `docs/modules/deep/TActionCall.md`（Action=TRAN；T-34 的 building `*_Call` token；4 个挂接口）
- `archive/shelved/reverse_engineering/re_rtti.txt:9211,9215,9268,11115–11120,11136,11157–11160`（TSceneryDescriptorFX* / TLevelBuildFXEntryRemapper / refptr / TFastHashMap 属性 Traits）
- `data/orig/WarGame3.exe.orig` @22862781（TUnitLevelBuildViewDescriptor 字段块）、@22968796–22969236（TSceneryDescriptorFX 到 FXAspectComposite 的类-字段块）、@28623743 附近（RTTI 串）
- `archive/research/rd_mod-src/development/docs/combat_map_creation.md:213`（mapconstante 的 `TLevelBuildGeoDatabase` 水位值，证 LevelBuild 是关卡数据）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd`（`TCosmeticStateDBWriterOperatorDesc.LevelBuildStateGeoDatabaseProxy : t09 = $/M3D/Scene/LevelBuildStateGeoDatabaseProxy`；`DefaultMultiRenderTypeMaterialPack : t09 = $/M3D/Shader/...`）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（grep `LevelBuild` / `FxEntryRemapper` / `ActionDescriptorMap` 0 命中）
- web_search 2026-12-22 关键词 `"TLevelBuildFXEntryRemapper"`、`"FX_Batiment_Base_Construction_Call"`、`"FX_Batiment_Base_Construction"` Wargame Red Dragon、`"ActionDescriptorMap" "LevelBuild"` → 无相关社区文档（只命中无关的通用编程/资料页）

## 11. 过程备注

- 本轮 `team_task_get("deep-375")` 返回 task not found、`team_task_list` 为空；已向 lead 报告并按派工消息里的类/树继续，未因此阻塞。
- 仅新增本 md 与 `data/modules/deep/TLevelBuildFXEntryRemapper.json` 两个文件；所有统计脚本在 `%TEMP%`（未入仓库）；未启动游戏、未改 NDF。
- 全库 ObjectReference 计数与旧档的对账：本轮脚本含 `T_MAP` 为 385,812，旧档 385,763；差额 49 恰好是 `T_MAP` 容器内的 ObjectReference，排除后一致，不影响本类计数。
