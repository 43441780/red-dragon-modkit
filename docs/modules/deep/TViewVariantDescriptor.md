# TViewVariantDescriptor · 视图变体描述符（渲染层选择器 / RenderLayerName）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-viewvariant` · 状态 **needs_test** · 置信度 **确定**
> （结构/计数/引用/层名命中为只读全量重算；EXE 字符串证实按名解析层。换层后的画面结果未实测。）
>
> 机器可读版：[TViewVariantDescriptor.json](../../../data/modules/deep/TViewVariantDescriptor.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`，126,019 对象 / 375 类 / 1,996 属性）+ `data/orig/NDF_Win_131544.orig` 里解包出的 `pc\ndf\nonpatchable\system3d\scene.ndfbin`（21,943 B）+ `data/reports/schema_reference.json:571`。本次只读解析，未改 NDF，未启动游戏。

## 0. 一句话

**TViewVariantDescriptor 是一个只有 1 个字段的“渲染层名”描述符**：`RenderLayerName : TableString`，28 个实例、11 个 `Calque_*` 名。它被 5 个纯视觉父类的同名属性 `ViewVariantDescriptor` 引用（TMetaCircleDrawer 7、TGfxDescriptorPath 13、TGfxDescriptorPathZonePortee 4、TVisionCircle3Renderer 1、TBase_Apparence_Constante 1；共 26 条入边）。引擎按 **名字** 在当前场景的 RenderLayer 数组（`scene.ndfbin` 的 TRenderLayer / TScene3D.RenderLayers）里找到层并缓存 `RenderLayerArrayName`/`RenderLayerIndex`，**层在场景数组中的位置决定绘制顺序**。它不承载任何玩法数值，也不进单位 Modules 表。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TViewVariantDescriptor`，everything.ndfbin 里 class_id **5**；scene.ndfbin 里 class_id 70 |
| 实例 | **28**（everything.ndfbin）；另有 **5** 个在 scene.ndfbin（#982–#986，不计入 28） |
| 声明属性 | **1** 个：`RenderLayerName`（prop id 40，TableString，type 0x07），**28/28** 填充 |
| 出边 | **0** 个 ObjectReference（只有 1 个 TableString） |
| 入边 | **26** 条 → **26** 个不同父对象（最大入度 1），无其它属性/其它类入边 |
| 源类（入边） | TMetaCircleDrawer **7**、TGfxDescriptorPath **13**、TGfxDescriptorPathZonePortee **4**、TVisionCircle3Renderer **1**、TBase_Apparence_Constante **1** |
| 层名 | **11** 个不同 `Calque_*` 名（STRG 9 … 29747） |
| 孤儿 | **2** 个零入边：#115091（Calque_Pawn）、#115092（Calque_UnitAboveArea）；二者 `top=True` |
| 实际不可达 | **7** 个（2 孤儿 + 2 个只被零入边 drawer #14/#16 指向 + 3 个只被零入边 path #115093/#115095/#115097 指向） |
| 层的实体 | `scene.ndfbin` 的 TRenderLayer：**200** 个对象 / **118** 个不同名；本库 11 个名字**全部命中** |
| T-34 | 3 个：`#7`/`#9`/`#5`（都经 Halo 链，见 §6），无直连 |
| 定位 | 纯视觉的**渲染层名选择器**；无逻辑/数值字段 |

## 2. 唯一的声明属性：RenderLayerName

| 属性 | 类型 | 填充 | 典型值 | 含义 / 改法 |
|---|---|---:|---|---|
| `RenderLayerName` | TableString | 28/28 | `Calque_SelectionCircles`（STRG 9）、`Calque_HighlightCircles`（10）、`Calque_Chemins`（5906）、`Calque_Fleche_GD`（5921）…共 11 种 | 渲染层名。必须与 scene.ndfbin 某 TRenderLayer 的 `_ShortDatabaseName` 字面相同。引擎解析后缓存到运行时字段（见下）。**不是** TRAN 下标、**不是** ObjectReference。改它＝换该视觉的层（绘制顺序/目标），不改颜色/宽度/半径（父对象）、不改可见性（`VisibilityRange`）。 |

- `schema_reference.json:571`：`objects=28`，`RenderLayerName`，`used 28 / total 28 / fill 1.0`；`samples` 的 `"9","10","11"` 是 **STRG 下标**，不是层名文本（全库 TableString samples 都这样）。
- 文本 NDF 的写法（`Type_85_IIA_CHI.unit.wsd:947-949`）：

```text
CircleDrawer : t09 = @object_167 TMetaCircleDrawer toplevel (
    Color : t0d = h80ffffff
    ViewVariantDescriptor : t09 = @object_168 TViewVariantDescriptor (
        RenderLayerName : t07 = 'Calque_SelectionCircles'
    )
    ...
)
```

### 2.1 运行时还有两个不写入 NDF 的字段（EXE 证据）

| 字段（EXE 反射表 0x157B150 起） | NDF | 推断含义 |
|---|---|---|
| `RenderLayerName` | 写（28/28） | 序列化的层名 |
| `RenderLayerArrayName` | 不写 | 解析/缓存：所在 RenderLayer 数组的名字 |
| `RenderLayerIndex` | 不写 | 解析/缓存：在该数组里的 RenderLayer 编号 |

同一字符串池里有 UTF-16LE 法语串（0x157B050）：

> `Impossible pour le ViewVariantDescriptor %1 de récupérer le RenderLayer n° %2 dans le RenderLayerArray %3 pour la scène %4`

（大意：ViewVariantDescriptor %1 在场景 %4 的 RenderLayerArray %3 里取不到第 %2 号 RenderLayer。）这说明 **名字 → 场景的 RenderLayer 数组 → 层号** 的解析链，失败会报这个错。NDF 只有 `RenderLayerName`，另外两个是运行时字段，**不要**把它们当声明属性去写。

## 3. 28 实例分布（11 个层名）

| 层名 | STRG idx | 数量 | 对象 id | 父对象 / 用途 |
|---|---:|---:|---|---|
| `Calque_Chemins` | 5906 | 7 | 18549, 18553, 18554, 18555, 18556, 18558, 115048 | 4 个 `TGfxDescriptorPathZonePortee` + 3 个 `TGfxDescriptorPath`（路径 / 射程圈 / 散布圈） |
| `Calque_Fleche_GD` | 5921 | 7 | 18596, 18597, 18598, 18599, 18600, 113503, 113506 | 7 个 `TGfxDescriptorPath`（增援点 / 空中走廊 / 海上走廊 / 增援路径 / 飞机任务路径箭头；GD 全称未证） |
| `Calque_Chemins_Avion` | 29747 | 3 | 115094, 115096, 115098 | 3 个 `TGfxDescriptorPath`；**父对象 #115093/#115095/#115097 均零入边（不可达）** |
| `Calque_SelectionCircles` | 9 | 3 | 5, 7, 15 | `TMetaCircleDrawer` #4(supply)、#6(select)、#14(未用) |
| `Calque_HighlightCircles` | 10 | 2 | 9, 17 | `TMetaCircleDrawer` #8(highlight)、#16(未用) |
| `Calque_HighlightCirclesAvion` | 12 | 1 | 13 | `TMetaCircleDrawer` #12（飞行 highlight） |
| `Calque_Opaque` | 5888 | 1 | 18516 | `TBase_Apparence_Constante` #18515（全局外观常量） |
| `Calque_Pawn` | 29744 | 1 | 115091 | **零入边孤儿**，`top=True` |
| `Calque_SelectionCirclesAvion` | 11 | 1 | 11 | `TMetaCircleDrawer` #10（飞行 select） |
| `Calque_UnitAboveArea` | 29745 | 1 | 115092 | **零入边孤儿**，`top=True` |
| `Calque_VisionCircle` | 5908 | 1 | 18560 | `TVisionCircle3Renderer` #18552（4 个 ZonePortee 的视野圆盘） |

合计 11 个名字 = 28 个对象，无重号、无空值。

### 3.1 逐个父对象 → ViewVariantDescriptor（全部 26 条直连）

**TMetaCircleDrawer（7）**

| drawer | VVD | 层 | 被哪些 halo 算子用 / 备注 |
|---:|---:|---|---|
| 4 | 5 | Calque_SelectionCircles | haloSupply `#81203`、`#89831`（2 个；跨车/建筑/直升机/固定翼） |
| 6 | 7 | Calque_SelectionCircles | haloSelect `#81201`、`#81335`、`#94083`（3 个；车/步兵/建筑） |
| 8 | 9 | Calque_HighlightCircles | haloHighlight `#81202`、`#81336`、`#94084`（3 个） |
| 10 | 11 | Calque_SelectionCirclesAvion | 飞行 haloSelect `#89829`、`#91320`（2 个） |
| 12 | 13 | Calque_HighlightCirclesAvion | 飞行 haloHighlight `#89830`、`#91321`（2 个） |
| 14 | 15 | Calque_SelectionCircles | **零入边**，未用 drawer |
| 16 | 17 | Calque_HighlightCircles | **零入边**，未用 drawer |

**TGfxDescriptorPath（13）**

| path | VVD | 层 | 上游字段（谁引用 path） |
|---:|---:|---|---|
| 18542 GfxChemin | 18555 | Calque_Chemins | TBaseUniteConstantes #18529.GfxChemin |
| 18543 GfxCheminGhost | 18556 | Calque_Chemins | #18529.GfxCheminGhost |
| 18583 GfxReinforcementLocation | 18596 | Calque_Fleche_GD | #18574 / #18575 / #115036 的 ReinforcementLocationFeedbackDescriptor（3 条） |
| 18584 GfxAerialCorridorLocation | 18597 | Calque_Fleche_GD | #18574 / #18575 的 AerialCorridorLocationFeedbackDescriptor |
| 18585 EnemyGfxAerialCorridorLocation | 18598 | Calque_Fleche_GD | #18574 / #18575 的 EnemyAerialCorridorLocationFeedbackDescriptor |
| 18586 GfxMaritimeCorridorLocation | 18599 | Calque_Fleche_GD | #18574 / #18575 的 MaritimeCorridorLocationFeedbackDescriptor |
| 18587 EnemyGfxMaritimeCorridorLocation | 18600 | Calque_Fleche_GD | #18574 / #18575 的 EnemyMaritimeCorridorLocationFeedbackDescriptor |
| 113502 GfxReinforcementPath | 113503 | Calque_Fleche_GD | TCurrentProductionFeedbackManager #115035.SpawnLocationFeedback |
| 113505 GfxAirplaneMissionPath | 113506 | Calque_Fleche_GD | TCurrentSelectionFeedbackManager #115034.SpawnLocationFeedback |
| 115046 GfxCheminDirectValidationOrdre_PathDescriptor | 115048 | Calque_Chemins | TDynamicPathDrawerDescriptor #115039.GfxPath ← TPathDrawingManager #115032 ← TWorldInterface #115030 |
| 115093 …OrdreAttack_PathDescriptor | 115094 | Calque_Chemins_Avion | **无入边（不可达）** |
| 115095 …OrdreMoveAvion_PathDescriptor | 115096 | Calque_Chemins_Avion | **无入边（不可达）** |
| 115097 …OrdreAttackAvion_PathDescriptor | 115098 | Calque_Chemins_Avion | **无入边（不可达）** |

**其余 6 条**

| 父对象 | VVD | 层 | 上游 / 备注 |
|---:|---:|---|---|
| TGfxDescriptorPathZonePortee #18539 GfxCercleZoneVision | 18549 | Calque_Chemins | #18529.GfxCercleZoneVision；另有 VisionCircleRenderer #18552 → #18560 |
| TGfxDescriptorPathZonePortee #18540 GfxCercleCheminPorteeMax | 18553 | Calque_Chemins | #18529.GfxCercleCheminPorteeMax；#18552 → #18560 |
| TGfxDescriptorPathZonePortee #18541 GfxCercleCheminPorteeMaxRaytrace | 18554 | Calque_Chemins | #18529.GfxCercleCheminPorteeMaxRaytrace；#18552 → #18560 |
| TGfxDescriptorPathZonePortee #18546 GfxCercleDispersion | 18558 | Calque_Chemins | #18529.GfxCercleDispersion；#18552 → #18560 |
| TVisionCircle3Renderer #18552 | 18560 | Calque_VisionCircle | 被上面 4 个 ZonePortee 的 VisionCircleRenderer 引用 |
| TBase_Apparence_Constante #18515 | 18516 | Calque_Opaque | 全局外观单例，自身零入边（按类加载） |

## 4. 引用关系

### 4.1 出边 = 0，入边 = 26（全库递归复核）

- 28 个对象各自只有 **1 个 TableString**；出边 **0 个 ObjectReference**，没有 List/Map/Blob，因此既不指向 TRenderLayer，也不指向别的对象。
- 全库递归扫 List / MapList / Map 的值 **和键**：入边 **26 条 / 26 个不同源对象 / 每源 1 条**；路径**全部**是 `ViewVariantDescriptor` 字段，没有第二条路径、没有其它属性名。
- 隐藏入边复核：全库 **0** 个 `T_REFERENCE`(0x09) 值；ObjectReference 作 Map/MapList key 的 49 处（2 Map + 47 MapList：TWorldInterface 的 Damage/DeadUnit 为 0xFFFFFFFF 无效 id，TWargameDeckEndOfMissionRules.ComboToRebuild → 牌，TEugBDicoPBaseClass → 字典对象）**无一**指向本类。→ 26 条即全部对象引用入边。
- 每对象入度最多 1：**没有**两个父对象共享同一个描述符对象（共享的是父对象与字符串文本，见 §7/§8）。

### 4.2 入边的类分布

| 源类 | 入边数 | 占该类实例 | 说明 |
|---|---:|---|---|
| `TGfxDescriptorPath` | 13 | 13/13 全填 | 路径/箭头/走廊/订单预览 |
| `TMetaCircleDrawer` | 7 | 7/7 全填 | halo 圈；2 个 drawer 未用 |
| `TGfxDescriptorPathZonePortee` | 4 | 4/4 全填 | 视野/射程/散布圈 |
| `TVisionCircle3Renderer` | 1 | 1/1 全填 | 视野圆盘 |
| `TBase_Apparence_Constante` | 1 | 1/1 全填 | 全局外观常量 |
| 其他类 | 0 | — | 无 |

### 4.3 孤儿 / 不可达

- **直接孤儿（零入边）**：`#115091`（Calque_Pawn）、`#115092`（Calque_UnitAboveArea），都是 `top=True`。
- **只被零入边父对象指向**：`#115094←#115093`、`#115096←#115095`、`#115098←#115097`（三个 `TGfxDescriptorPath` 无入边）。
- **只被零入边 drawer 指向**：`#15←#14`、`#17←#16`。
- 28 − 7 = **21** 个处于有上游的链上（其中 TBase_Apparence_Constante / TBaseUniteConstantes 是零入边的全局单例，按类加载）。
- ⚠ `top=True` 不是“在用”：3 个 `top=True` 是 #18516、#115091、#115092，后两个是孤儿。

### 4.4 间接覆盖（最要紧的“共享”）

VVD 本身都是单父，但**父对象被共享**。Halo 链的推算（单位分支计数来自 [THaloModuleDescriptor.md](THaloModuleDescriptor.md)：车 1,291 / 步兵 372 / 直升机 262 / 固定翼 279 / 建筑 23）：

| VVD | 经 drawer | halo 算子 | 模板 | 覆盖单位（推算） |
|---:|---:|---|---|---:|
| 5 | 4 | 81203, 89831 | 59025, 81098, 74525, 77148 | **1,855**（supply，跨 4 支） |
| 7 | 6 | 81201, 81335, 94083 | 59025, 59215, 81098 | **1,686**（地面 select） |
| 9 | 8 | 81202, 81336, 94084 | 59025, 59215, 81098 | **1,686**（地面 highlight） |
| 11 | 10 | 89829, 91320 | 74525, 77148 | **541**（飞行 select） |
| 13 | 12 | 89830, 91321 | 74525, 77148 | **541**（飞行 highlight） |
| 15 | 14 | — | — | 0（drawer 未用） |
| 17 | 16 | — | — | 0（drawer 未用） |

其余 21 个 VVD 经路径/视野/全局外观等全局图形描述符使用（不按单位计数）。注意 `TCosmeticHaloDesc #81203` 被车+建筑共享、`#89831` 被直升机+固定翼共享；**改一个 VVD 的名字会影响整条父链上的所有使用者**。

## 5. 层定义在 `scene.ndfbin` —— 为什么叫“视图变体”

`everything.ndfbin` 里这 11 个 `Calque_*` 只是 **TableString**：没有对象引用、也没有层定义。真正的层对象在另一个 NDF：

- 从 `data/orig/NDF_Win_131544.orig` 用 `core/edat.py` 解包 `pc\ndf\nonpatchable\system3d\scene.ndfbin`（21,943 B；1,061 对象 / 76 类 / 234 属性 / 462 字符串 / 438 TRAN）。
- 该文件有 **200 个 `TRenderLayer`**、**118 个不同 `_ShortDatabaseName`**（同名可多对象：`Calque_Opaque` 7 个、`Calque_OpaqueLevelBuild` 5 个）。
- 本库 11 个名字 **全部**在 TRenderLayer 中出现，且都在主场景 `Scene_3D_Principale #42`（TScene3D，`RenderLayers` 长 78）里；`DynamicCampaignShadingScene #46`（长 57）里也各有一份**同名的另一个对象**：

| 层名 | 主场景 #42 位置（1-based） | 主场景 layer id | 动态战役 #46 位置 | 动态战役 layer id |
|---|---:|---:|---:|---:|
| Calque_Opaque | 20 | 83 | 21 | 168 |
| Calque_Fleche_GD | 31 | 94 | 28 | 175 |
| Calque_SelectionCircles | 32 | 95 | 29 | 176 |
| Calque_HighlightCircles | 33 | 96 | 30 | 177 |
| Calque_Pawn | 46 | 109 | 36 | 183 |
| Calque_UnitAboveArea | 47 | 110 | 37 | 184 |
| Calque_Chemins | 50 | 113 | 40 | 187 |
| Calque_Chemins_Avion | 51 | 114 | 41 | 188 |
| Calque_SelectionCirclesAvion | 63 | 126 | 32 | 179 |
| Calque_HighlightCirclesAvion | 64 | 127 | 33 | 180 |
| Calque_VisionCircle | 77 | 140 | 56 | 203 |

- 另外 `Calque_Opaque` 还在 `DynamicCampaignReflectionScene #147`(位置 5)、`ShowRoomReflectionScene #231`(4)、`Scene3D_ScreenSpeedObjectUpdate #635`(3)、`Scene_2D_Interface #776`(6) 的 RenderLayers 里。
- **同名不是同一对象、位置也不同**（如 Calque_SelectionCircles：主场景 #95/第 32 位，动态战役 #176/第 29 位）。所以 `RenderLayerName` 是“按场景解析的名字”，不是全局唯一句柄——这正对应“**视图变体**”：同一视觉在不同视图里解析到各自的层。
- 两个场景的列表顺序不同 → 同一个 VVD 在不同视图里的“前后关系”可能不同。
- **额外 5 个**：scene.ndfbin 里还有 5 个 `TViewVariantDescriptor`（class_id 70）：`#982` Calque_Opaque（唯一有入边：`TStudioRoomDecorMobileMeshFactory #1032.ViewVariantDescriptor`）、`#983` Calque_OpaqueFx、`#984` Calque_OpaqueLevelBuild、`#985` Calque_OpaqueVegetation、`#986` ImposteurOpaque（后 4 个零入边）。它们**不在本档案的 28 内**；28 只是 everything.ndfbin 的数，别当全游戏总数。
- 在 everything.ndfbin 里看到的 11 个名只是本类用到的；scene 里还有 `Calque_Area`、`Calque_ReinforcementArrow`、`Calque_Hexagon`、`Calque_LabelText` 等共 118 个层名。**“有效层名只有 11 个”不成立**——只是本库的 28 个描述符只用了这 11 个。
- EXE 的报错串（§2.1）就是这条解析链失败时的消息；换层时**目标名必须在当前场景的 RenderLayers 里存在**。

## 6. 典型样本链

```text
[halo] Unit_T34_85M #19914
  └─ Modules['Halo'] → TModuleSelector #20871
       └─ Default THaloModuleDescriptor #34422 → Depiction #47332 → TDepictionTemplate #59025
            ├─ Operators[0] TCosmeticHaloDesc #81201 (haloSelect, r780)   → CircleDrawer #6  → ViewVariantDescriptor #7  (Calque_SelectionCircles)
            ├─ Operators[1] TCosmeticHaloDesc #81202 (haloHighlight, r780)→ CircleDrawer #8  → ViewVariantDescriptor #9  (Calque_HighlightCircles)
            └─ Operators[2] TCosmeticHaloDesc #81203 (haloSupply, r52000)→ CircleDrawer #4  → ViewVariantDescriptor #5  (Calque_SelectionCircles)

[path]  TBaseUniteConstantes #18529.GfxChemin → TGfxDescriptorPath #18542 → ViewVariantDescriptor #18555 (Calque_Chemins)

[vision] TBaseUniteConstantes #18529.GfxCercleZoneVision → TGfxDescriptorPathZonePortee #18539
           ├─ ViewVariantDescriptor #18549 (Calque_Chemins)
           └─ VisionCircleRenderer #18552 → ViewVariantDescriptor #18560 (Calque_VisionCircle)

[arrow] TDeploiementZoneManagerDescriptor #18575.AerialCorridorLocationFeedbackDescriptor
           → TGfxDescriptorPath #18584 → ViewVariantDescriptor #18597 (Calque_Fleche_GD)

[global appearance] TBase_Apparence_Constante #18515 → ViewVariantDescriptor #18516 (Calque_Opaque)
[orphan] #115091 (Calque_Pawn)、#115092 (Calque_UnitAboveArea)   ← 0 入边
```

- T-34 的 3 个 VVD 都在 `data/editor/project.json`：`tmetacircledrawer_6/8/4` 的 `ViewVariantDescriptor` 分别 `$ref` 到 `tviewvariantdescriptor_7/9/5`。
- 3 个 VVD 各自只有一个 TableString，没有其它字段——改层就是改这个字符串。

## 7. 怎么用 / 怎么改

### 7.1 看

`/unit` → `Unit_T34_85M` → Halo → 逐层点到 `tmetacircledrawer_6` → `tviewvariantdescriptor_7`；或 `python core\unit_editor.py show tviewvariantdescriptor_7`。当前 project 只导入了 T-34 halo 的 3 个 VVD；其余 25 个可用 `core\ndf_explore.py object` / 临时只读脚本查。

### 7.2 改一条视觉的层（必须克隆整条共享链）

父对象都是共享的（drawer #6 被 3 个 halo 算子用，路径/常量也共享）。只改一个单位时按 [THaloModuleDescriptor.md](THaloModuleDescriptor.md) 的 how_to_use 先克隆整条分支：

```text
clone-module tmetacircledrawer_6 --id g_drawer
clone-module tviewvariantdescriptor_7 --id g_vv
set g_vv RenderLayerName str:Calque_HighlightCircles      # TableString，不是 tran:
set g_drawer ViewVariantDescriptor @g_vv
# 再把克隆 drawer 接回克隆的 TCosmeticHaloDesc → 模板 → carrier → descriptor → selector → 单位
check
```

- `core/unit_editor.py clone-module` 是**通用浅克隆**（任何类）；`core/deep_clone.py` 的 `CLONE_CLASSES` **不含**本类（也不含 drawer/path），所以深克隆单位不会自动复制它，需手工 clone + set。
- 若只 clone VVD 而不改父 drawer 的指针，clone 件是**没人引用**的（等于没改）。
- 若只改共享原件（例如工程里 `tviewvariantdescriptor_7`）：会同时改到车/步兵/建筑的 select 圈（约 1,686 个单位，推算）——仅适合做“整类”实验。

### 7.3 常见改法 / 风险

| 目标 | 改哪个 VVD | 备注 |
|---|---|---|
| T-34 选中圈换层 | 克隆链上的 #7：`Calque_SelectionCircles` → 别的已有层 | 越后位置（主场景列表 63/64/77 等）越后画（推测）；不确定视觉 |
| 选中圈/高亮圈分层 | #7 / #9 | 只改 #7 与 #9 的层名使二者前后关系改变 |
| 补给圈变大/变显眼 | 不改层；改 `TCosmeticHaloDesc.DefaultRadius` / drawer 的 Color/宽 | 层只管顺序；颜色/宽在 `TMetaCircleDrawer`，半径在算子 |
| 飞行圈 | #11 / #13 | `Calque_SelectionCirclesAvion` / `HighlightCirclesAvion` |
| 路径/射程圈 | #18549/53/54/55/56/58/115048 的父对象对应 | 都是 `Calque_Chemins` |
| 增援/走廊箭头 | #18596–18600、#113503、#113506 | 都是 `Calque_Fleche_GD` |
| 全局单位外观层 | #18516：Calque_Opaque → 别的 | 全局单例，风险全局（未测） |
| 新建层 | **要改 scene.ndfbin**：加 TRenderLayer 并插到对应场景 RenderLayers | everything-only 的补丁不够；当前 /unit 不支持 |

### 7.4 不能做 / 注意

- **不要**在 everything.ndfbin 的 28 个名字之外瞎填：先确认 `scene.ndfbin` 的 `TRenderLayer._ShortDatabaseName` 里有它；否则按 EXE 报错串会取层失败（消失还是崩溃未测）。
- **不要**把 `RenderLayerName` 当 `TRAN`（不要 `$tran` / `tran:`）；project 里是 `{"$str":"Calque_..."}`。
- **不要**以为改 `RenderLayerName` 能改颜色、宽度、半径、可见性：那些在父对象字段 / `VisibilityRange` / `Camera` / `World` / `SceneForCallbacks`。
- **不要**改共享的 #18515/#18529 下的层名来只影响一个单位；全局外观/常量会波及所有使用者。
- `data/editor/project.json` 目前不能导出回 NDF（UNIT_AUTHORING_GUIDE §4.8）；本档案的改法都是规格，需 lead 的统一测试通道执行。

## 8. 坑（精简版；完整 14 条见 JSON `pitfalls`）

1. **不是单位模块**：不进 Modules、没有 ControllerName/InitStage；它是父对象 `ViewVariantDescriptor` 属性指向的子对象。
2. **单父但父共享**：#5/#7/#9/#11/#13 经共享 drawer 间接覆盖约 1,855/1,686/1,686/541/541 个单位（THalo 分支推算）；#81203 跨车+建筑、#89831 跨直升机+固定翼。
3. **深克隆不含它**：`deep_clone.CLONE_CLASSES` 无本类；必须手工 clone-module + set 接链。
4. **7 个不可达**：2 个孤儿 #115091/#115092（top=True）；#15/#17 的 drawer #14/#16 零入边；#115094/#115096/#115098 的父 path #115093/#115095/#115097 零入边。`top=True` 不是“在用”。
5. **层定义在 scene.ndfbin**（不在 everything）：200 TRenderLayer / 118 名；本库 11 个名全部命中。新层要改 scene.ndfbin 的 TRenderLayer + 场景 RenderLayers 顺序。
6. **同名不同对象**：主场景 #95 与动态战役 #176 都是 `Calque_SelectionCircles`，位置 32 vs 29；Calque_Opaque 有 7 个对象。不要当全局唯一层对象；`RenderLayerName` 不是 ObjectReference。
7. **TableString 下标**：值写 `str:`，不要 `tran:`/数字；schema 的 samples 9/10/11 是下标。
8. **属性名＝类名**：`ViewVariantDescriptor` 既是属性名也是类名；别与 `TGdcFastAccessKey.Variant` 或 EXE 里的 `ViewVariantDescriptorAlternative/Border/Internal` 混。
9. **换层≠换颜色/可见性**；层顺序/依赖在 scene 的 TScene3D.RenderLayers 与 TRenderLayer.NextDependentRenderLayer 里。
10. **全局单例**：TBase_Apparence_Constante #18515、TBaseUniteConstantes #18529 自身零入边（按类加载），别找它们的父；#18516 改的是全局外观层。
11. **“只有 11 个有效层名”不成立**：scene 里还有 118 个不同 TRenderLayer 名（如 Calque_Area、Calque_ReinforcementArrow 等），未测能否挂给这些渲染器。
12. **scene.ndfbin 另有 5 个 TViewVariantDescriptor**（#982–#986，class_id 70）不在 28 内。别把 28 当全游戏总数。
13. **旧 2,227 误导**：`UNIT_PROPERTY_SCHEMA.md:255` 的 2227 是“使用单位数”（单位根 BFS 可达），不是本类入边数；本类入边 26。
14. **id/下标对应 Build 131544**；换版本按类名+短名重定位。改完必须进游戏看（tests 全部 not_run）。

## 9. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | 一句话 | 判读 |
|---|---|---|
| **VV-T1** | 克隆 T-34 整条 Halo 链，select 的 #7 改 `Calque_SelectionCircles`→`Calque_HighlightCircles`，原版对照，军械库+遭遇战 | 圈的前后/遮挡关系变 → 层决定顺序；无差异 → 查层属性 |
| **VV-T2** | 克隆件 #7 改成不存在名字（`Calque_NoSuchLayer_VV`）或空串，带日志 | 是否出现 `Impossible pour le ViewVariantDescriptor …`；圈消失/崩溃？ |
| **VV-T3** | 克隆 select 链，层名分别换成 Calque_VisionCircle / Calque_Area / Calque_Opaque / Calque_Fleche_GD | 各种已有层是否都能显示，只是遮挡/深度不同 |
| **VV-T4** | 改 scene.ndfbin：把 Calque_SelectionCircles #95 在 Scene_3D_Principale.RenderLayers 中前移/后移；或加 `Calque_TestVV` 并插入列表 | 列表顺序变 → 圈顺序变（验证排序）；新名字能用 → 名字解析 |
| **VV-T5** | 改 TBase_Apparence_Constante #18515 的 #18516：Calque_Opaque → Calque_OpaqueFx / Calque_Chemins / Calque_OpaqueLevelBuild | 全部单位模型是否仍显示/被遮挡；验证全局外观层 |
| **VV-T6** | 克隆 GfxChemin #18542/#18555，层名改 Calque_Fleche_GD / Calque_Opaque；另试 #18539/#18549 与 #18552/#18560 | 路径/圆盘的前后关系是否随层名变 |
| **VV-T7** | 把克隆 halo #7 的层名设为 Calque_Pawn / Calque_UnitAboveArea；或把某 path 指向 #115091/#115092 | 能否“复活”孤儿层名、它们本来的视觉是什么 |
| **VV-T8** | 只改共享 tmetacircledrawer_6.ViewVariantDescriptor（不克隆）；看 T-34 / 步兵 / 建筑 select 是否同时变，#8 highlight 是否不动 | 验证共享面（1,686 / 1,855 单位推算） |
| **VV-T9** | 离线：clone-module → clone VVD → set `str:` → 重接 → check/show 回读；另验证 deep_clone 不复制 VVD | 编辑/回读链可用；深克隆不含本类 |

## 10. 不确定项（完整 12 条见 JSON `open_questions`）

- 名字→TRenderLayer 的解析是否真是逐项比对 `TScene3D.RenderLayers` 的 `_ShortDatabaseName`？**失败时**跳绘制/默认层/崩溃？没有代码级 xref 或实机确认。
- `RenderLayerArrayName` / `RenderLayerIndex` 何时写、值是什么、多场景切换是否重算？
- `Calque_Fleche_GD` 的 GD 全称；`Calque_Pawn` / `Calque_UnitAboveArea` 给谁用；为什么 #115091/#115092 零入边（残留？别的文件按名引用？）。
- 7 个 Calque_Chemins / Fleche_GD 同名却各自建对象：复制习惯还是有意可单改？
- `top=True` 的语义（为何恰是 #18516、#115091、#115092）？
- #18516 的 Calque_Opaque 是否真作用于所有单位外观、是否全局生效？
- 用 11 个之外的 scene 层名（118 个，如 Calque_Area / Calque_ReinforcementArrow）是否也能用？
- 换层对深度测试/遮挡/透明/淡出的影响；VisibilityRange/Camera/World 与层的优先级？
- scene.ndfbin 的 5 个额外 VVD（#982–#986）是否同一机制、#983–#986 别处是否有引用？其它 NDF（地图/特效/UI）还有多少实例？
- 为何同名 TRenderLayer 有多份（Calque_Opaque 7 个）——是否每个视图（主/战役/反射/ShowRoom/HawkEye）各一套 RenderLayerArray？
- TRenderLayer 本身只有 `_ShortDatabaseName`/`NextDependentRenderLayer`/`InternalEnabled`，看不到深度属性：排序是否完全由 TScene3D.RenderLayers 列表序表达？

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json:571-590`（objects=28；RenderLayerName 28/28）；`data/reports/schema_classes.json:354`
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…DC2C8`）全库只读重算；`data/orig/NDF_Win_131544.orig` → `pc\ndf\nonpatchable\system3d\scene.ndfbin`（`core/edat.py` 解包、`core/ndf.py` 只读解析）
- `docs/UNIT_SCHEMA.md:358, 386, 417, 437, 508, 510, 513`；`docs/NDF_DATA_GRAMMAR.md:54-59, 75-79`
- `docs/modules/03-visual.md:157-171`；`docs/modules/00-overview.md:38`；`docs/modules/deep/THaloModuleDescriptor.md:127-140, 149-171, 257-273` 与同名 JSON（drawer→VVD 7 条、分支计数 1,291/372/262/279/23）
- `docs/UNIT_AUTHORING_GUIDE.md:531-551`（§4.8 不能导出）；`core/unit_editor.py`；`core/deep_clone.py`；`data/editor/project.json`（tviewvariantdescriptor_5/7/9）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md:34`（社区对同名 RenderLayerName 的说明：`Layer (RenderLayerName) | Drawing order and destination`，指粒子效果参数、非本类）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd:947-1000`（文本 NDF 写法；全部 WSD 只出现 4 个光环层名）
- `archive/shelved/reverse_engineering/re_rtti.txt:2507-2510, 2789-2792, 2840, 2854-2856, 2908-2909, 3593`
- `WarGame3.exe`（SHA-256 `FE70E785…ECDE`）只读串扫描：0x157B050 法语报错串；0x157B150 `RenderLayerName/RenderLayerArrayName/RenderLayerIndex`；0x156A17C / 0x15EA000 / 0x15D06E0 的其它 `ViewVariantDescriptor*` 字段
- 社区搜索：web_search `TViewVariantDescriptor`、`RenderLayerName`、`Calque_SelectionCircles`、`Calque_Chemins`、`Calque_Fleche_GD`、`Calque_Opaque`、`Wargame Red Dragon render layer`、`红龙 渲染层` 等均未找到针对本类的说明；[cr173《战争游戏空地一体战 mod 修改工具》](https://www.cr173.com/soft/83311.html) 仅在截图表格里出现 `TViewVariantDescriptor` 一行，无解释；Steam「help for modding」帖只有 NDF 打开步骤。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- web_search 关键词：TViewVariantDescriptor、RenderLayerName、Calque_SelectionCircles、Calque_Chemins、Calque_Fleche_GD、Calque_Opaque、Wargame Red Dragon render layer ViewVariantDescriptor、RenderLayerArray Eugen NDF、红龙 渲染层 等 —— 未找到针对本类的社区说明/教程/官方文档。唯一相关命中是 cr173 的《战争游戏空地一体战 mod 修改工具》页面（https://www.cr173.com/soft/83311.html）：正文乱码、仅截图表格里出现 TViewVariantDescriptor 一行，无解释；Steam help for modding 帖（https://steamcommunity.com/app/251060/discussions/0/558752450924292432）的搜索摘要只有 NDF 打开步骤。
