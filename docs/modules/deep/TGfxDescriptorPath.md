# TGfxDescriptorPath · 图形描述符路径（3D 路径 / 箭头样式）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-gfxpath` · 状态 **needs_test** · 置信度 **确定**
> （结构 / 计数 / 引用 / 可达性 / EXE 继承与字段注册为只读重算与反汇编；字段的视觉语义与运行效果未实测。）
>
> 机器可读版：[TGfxDescriptorPath.json](../../../data/modules/deep/TGfxDescriptorPath.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`，126,019 对象 / 375 类 / 1,996 属性）+ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785…ECDE`）。本轮只读解析，未改 NDF，未启动游戏。

## 0. 一句话

**TGfxDescriptorPath 是 13 个「3D 路径 / 箭头」的纯样式描述符**：没有路径点、没有时间轴，只有颜色、线宽、箭头尺寸、材质 / 贴图、可见层、渲染层、曲率与若干引用。它服务三组画面：全局移动路径 `GfxChemin` / `GfxCheminGhost`（2 个）、部署 / 命令区的增援点与空中 / 海上走廊、生产 / 选择的生成路径（7 个）、以及 `TPathDrawingManager` 的 `direct_path_order` 直连校验路径（4 个，其中 3 个是无入边孤儿）。全库 16 条入边来自 7 个全局管理器 / 常量对象；T-34 与全部 4,845 个单位根都不引用它。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TGfxDescriptorPath`，`everything.ndfbin` 里 **class_id 46** |
| 实例 | **13** |
| 声明属性 | **20** 个（schema_reference 的 (类,字段) 全量；prop id 289–303、394、1698–1701） |
| 属性数分布 | **15 属性 ×2**（#18542、#18543）· **16 属性 ×7**（#18583–#18587、#113502、#113505）· **18 属性 ×4**（#115046、#115093、#115095、#115097） |
| 出边 | **52 条 ObjectReference** / **17 个 distinct 目标**（handler×1、helper×1、texture×2、VVD×13）；无 List / Map / Vector 字段 |
| 入边 | **16 条** → 13 个对象中的 10 个 / **7 个不同源对象**（每源 1–5 个字段） |
| 源类（入边） | `TBaseUniteConstantes` 2、`TCommandementZoneManagerDescriptor` 5、`TDeploiementZoneManagerDescriptor` 5、`TScriptZoneManagerDescriptor` 1、`TCurrentProductionFeedbackManager` 1、`TCurrentSelectionFeedbackManager` 1、`TDynamicPathDrawerDescriptor` 1 |
| 可达 | 从 4 个全局根可达 **10 / 13**；**3 个孤儿**：#115093、#115095、#115097 |
| 顶层标记 | 13/13 `top=True`（top 不代表在用：3 个孤儿也是 top） |
| 名字 | 13/13 有 `_ShortDatabaseName`；**0 个** `ClassNameForDebug` |
| T-34 | **0**（Unit_T34_85M #19914 BFS 295 对象）；4,845 个单位根也全部 0 |
| 定位 | 纯视觉 **3D 路径 / 箭头的样式描述符**；不承载玩法数值，不进单位 Modules |

## 2. 声明属性逐项（20 个）

| # | 属性 | 类型 | 填充 | 典型值（分布） | 含义 / 改法 |
|---:|---|---|---:|---|---|
| 1 | `VisibilityRange` | TransTableReference | 13/13 | `TRAN[4] JustAfterShadingScene` ×6；`TRAN[58] CommandZoneManagerProxy` ×7 | 渲染 **pass / 可见层 token，不是距离**。主路径 / 曲率组用 4；区域 / 部署组用 58。只换现有 token；改错可能消失（T-GFXPATH-04）。 |
| 2 | `_ShortDatabaseName` | TableString | 13/13 | 13 个唯一 Gfx* 名（见 §3.2） | 名字元数据，不是屏显文字 / 本地化 key，EXE 搜不到。改名未知（推测无影响）。 |
| 3 | `GFxInstanceDirectRenderHandler` | ObjectReference → `TGFxInstanceDirectRenderHandler` | 13/13 | 全部 `#18548`（只有 `Scene=TRAN[1] M3D`） | 直连渲染处理器。共享 47 入边 / 5 类，**不要就地改**；可指未用的 `#115099`（同 Scene）。 |
| 4 | `PlaqueSurLeSol` | Bool | 9/13 | 9 个全是 `True`；4 个曲率实例**没有**此字段 | 「地面贴片」：推测把路径 / 箭头贴地。缺省 ≈ 默认（推测 False）。T-GFXPATH-08。 |
| 5 | `Color` | Color32 | 13/13 | `(66,120,107,50)` ×6；`(0,255,0,64)` ×4；`(0,255,0,1)` ×3 | RGBA（A 是透明度，不是强度）。3 个 A=1 的都有 OpacityControlByFloat，别当它不可见。 |
| 6 | `AngularPrecision` | Float32 | 13/13 | 全 `20.0` | 角度精度；推测为细分 / 转角阈值（单位可能是度），未证。 |
| 7 | `VertexCountPerSection` | Int32 | 13/13 | `3` ×9；`4` ×4（曲率组） | 横截面顶点数：三角截面 vs 四边截面（推测）。与 UseCurvature 完全同组。 |
| 8 | `ViewVariantDescriptor` | ObjectReference → `TViewVariantDescriptor` | 13/13 | 13 个不同 VVD；3 个层名 | 渲染层（其内 1 个 `RenderLayerName` TableString）：Calque_Chemins 3、Calque_Fleche_GD 7、Calque_Chemins_Avion 3。 |
| 9 | `Material` | TransTableReference | 13/13 | `TRAN[49] Zoom34_Infanterie_Low` ×7；`TRAN[60] Material_AreaFill_zonebloquee` ×2；`TRAN[281] IntrinsicOperatorGreaterEqual` ×4 | 材质 token；**281 是表达式算子名，疑似坏引用 / 占位**，见 §2.2。 |
| 10 | `Texture` | ObjectReference → `TResourceTexture` | 13/13 | `#18550` ×11；`#113504` ×2 | `#18550`: VirtualData:/ToutBlanc（全白）；`#113504`: VirtualData:/ToutVert（全绿）。#18550 还被 4 个 ZonePortee 共用。 |
| 11 | `Width` | Float32 | 13/13 | 200×2、1000×1、1250×4、1500×5、2400×1 | 条带 **线宽，世界单位**（rd_mod 用 125 做细线）。不是 ArrowWidth。 |
| 12 | `ArrowLength` | Float32 | 13/13 | 100×2、1000×1、2200×4、2400×1、2500×5 | 箭头头长；与 ArrowWidth 同时置 0 = 无箭头（rd_mod 做法）。 |
| 13 | `ArrowWidth` | Float32 | 13/13 | 200×2、500×1、2400×1、2500×5、3200×4 | 箭头头宽；与 ArrowLength 成对。 |
| 14 | `EndPathShapeMode` | UInt32 | 13/13 | `1` ×8；`2` ×5；rd_mod 代码用 `0` | 末端形状模式。推测 0=无末端形状（mod 代码）、1/2=两种端形；枚举未证。 |
| 15 | `SizeMultiplierHelper` | ObjectReference → `TPathAndArrowSizeMultiplierHelper` | 13/13 | 全部 `#18551`（全库唯一） | `#18551`: LineSizeMultiplierParam=(0.3,7.0,16000.0)、HelperVisibility→#18559。17 入边共享，改前 clone。 |
| 16 | `OpacityControlByFloat` | TransTableReference | 7/13 | 全 `TRAN[59] Material_AreaFill_Deploiement` | 「由浮点控制透明度」。恰是 VisibilityRange=58 的 7 个一组。机制未证。 |
| 17 | `UseCurvature` | Bool | 4/13 | 全 `True`（曲率组） | 曲率开关；rd_mod 克隆 #115046 时置 False 画直线。其余 9 个无字段。 |
| 18 | `CurvatureRatio` | Float32 | 4/13 | 全 `1.0` | 曲率比率；4 个曲率实例。 |
| 19 | `CurvatureCutOffRatio` | Float32 | 4/13 | 全 `1.0` | 曲率截断比（直译）；4 个曲率实例。 |
| 20 | `AutoScaleArrowPathRatio` | Float32 | 4/13 | 全 `0.33`（float32 `0.33000001311302185`） | 箭头 / 路径自动缩放比（直译）；4 个曲率实例。 |

> 覆盖核对：20 个名字 = `schema_reference.json:4283` 条目的 20 个 `prop`，不多不少。`PlaqueSurLeSol` 9、`OpacityControlByFloat` 7、4 个曲率字段各 4 与 `used` 完全一致。

### 2.1 VisibilityRange（TRAN token，不是距离）

- 两个值：`TRAN[4] JustAfterShadingScene` → #18542、#18543、#115046、#115093、#115095、#115097（6 个）；`TRAN[58] CommandZoneManagerProxy` → #18583–#18587、#113502、#113505（7 个）。
- 全库 `TRAN[4]` 33 次（InfoPanel 14、MetaCircle 7、Path 6、ZonePortee 4、DebugLabel 2）；`TRAN[58]` 10 次（本类 7 + `TRuseChronoLabelDescriptor` 3 次）。
- EXE：这是基类 **TGfxDescriptor** 的注册字段（注册函数 `@VA 0x95f810` 内的 `push 0x196dde8` @ `0x95f85a`），不是 PathBase 新加的。
- 改法：只在确实存在的 token 间对照（T-GFXPATH-04）。不要写成射程 / 米数，也不要自造 TRAN。

### 2.2 Material（含异常 TRAN[281]）、Texture、Color

| 组 | Material | Texture | Color | OpacityControlByFloat |
|---|---|---|---|---|
| A 主路径 | TRAN[49] Zoom34_Infanterie_Low | #18550 ToutBlanc | (66,120,107,50) | — |
| B 区域：增援点 #18583、走廊 #18584/#18585 | TRAN[49] | #18550 | #18583 (0,255,0,1)；#18584/#18585 (0,255,0,64) | TRAN[59] |
| B 区域：海上走廊 #18586/#18587 | TRAN[60] Material_AreaFill_zonebloquee | #18550 | (0,255,0,64) | TRAN[59] |
| B 生成路径 #113502/#113505 | TRAN[49] | **#113504 ToutVert** | (0,255,0,1) | TRAN[59] |
| C 曲率路径 | **TRAN[281] IntrinsicOperatorGreaterEqual** | #18550 | (66,120,107,50) | — |

- **TOKEN 池是通用的**：`TRAN` 同一张表里还有 `IntrinsicOperatorAnd`(280)、`IntrinsicOperatorOr`(282)、`Calque_*`、游标名等。`TRAN[281]` 是表达式算子名，全库只被这 4 个曲率路径当 `Material` 用（`TRAN[49]` 也只在 7 个 Path.Material 出现，`TRAN[60]` 只在 2 个）。**疑似资源 / 索引错误或占位**：若 #115046 的曲率路径显示异常，先怀疑这里（T-GFXPATH-05）。别把 281 抄给新路径。
- `Texture` 只有两个实例：
  - `#18550`: `UsefulnessMask=81920`、`FileName='VirtualData:/ToutBlanc'`（法文「全白」）→ 11 个 Path + 4 个 ZonePortee，共 15 入边；
  - `#113504`: `UsefulnessMask=81920`、`FileName='VirtualData:/ToutVert'`（「全绿」）→ 只 #113502、#113505，2 入边。
- `Color` 的 alpha：A=50 / 64 是半透明主色；A=1 的 3 个（#18583、#113502、#113505）都有 `OpacityControlByFloat`，静态 alpha 极低，推测由运行时浮点 / 渐变显形。
- 改色先 clone 路径；只改 Color 不动下游共享件也可以，但若是改上游共享路径（#18583 3 个源、#18584–#18587 各 2 个源），要先 clone 再改上游指针。

### 2.3 ViewVariantDescriptor（13 个互不相同，但只有 3 个层名）

| 层名（VVD.RenderLayerName） | VVD id | 对应 Path |
|---|---|---:|
| `Calque_Chemins` | 18555 / 18556 / 115048 | #18542 / #18543 / #115046 |
| `Calque_Fleche_GD` | 18596 / 18597 / 18598 / 18599 / 18600 / 113503 / 113506 | #18583 / #18584 / #18585 / #18586 / #18587 / #113502 / #113505 |
| `Calque_Chemins_Avion` | 115094 / 115096 / 115098 | #115093 / #115095 / #115097（3 个孤儿） |

- 每个 VVD 入度 1（仅其 Path），只有 1 个 `RenderLayerName : TableString`；VVD 自身 0 条 ObjectReference 出边。
- 层的定义不在 everything：在 `data/orig/NDF_Win_131544.orig` 解出的 `pc\ndf\nonpatchable\system3d\scene.ndfbin` → `TRenderLayer` / `TScene3D.RenderLayers`；按名字解析、缓存层号（详见 [TViewVariantDescriptor.md](TViewVariantDescriptor.md)）。
- 改层 = clone VVD 后改它的 `RenderLayerName`（写 `str:Calque_…`，不是 `$tran`），再让 Path 指过去；目标名必须在 scene 中存在。

### 2.4 Width / ArrowLength / ArrowWidth / EndPathShapeMode / SizeMultiplierHelper

- **Width** 是条带线宽（世界单位）。rd_mod FPV 连线注释「宽125世界单位」；原厂 200–2400。**ArrowLength / ArrowWidth** 是箭头头的长 / 宽，同样是世界单位。`ArrowLength=ArrowWidth=0` = 无箭头（rd_mod 的 `fpv/build_data.py:317`、`datalink/build_data.py:16`）。
- **EndPathShapeMode**：原厂只 1（8 个）和 2（5 个）；rd_mod 的克隆 #115046 设为 0 并与箭头 0 一起使用。推测 0=无末端形状。EXE 里 `TArrowDescription` 也有同名 `EndPathShapeMode` + `PathIsArrow`（该类在 everything 无实例）；另有 `TGFXArrowShape_Simple/Typed/AvecRebord` RTTI，但无法证明 1/2 与它们的映射。
- **SizeMultiplierHelper #18551**（唯一实例）：`LineSizeMultiplierParam=(0.30000001192092896, 7.0, 16000.0)`、`HelperVisibility→THelperVisibility #18559`。`#18559`：`World=TRAN[0] $`、`Camera=TRAN[3] DefaultWorld`、`RangeList=TRAN[53] UILayer_3D_Label`。三个 float 的含义未证（可能线宽系数 / 箭头系数 / 距离阈值）。#18551 共 17 入边（13 Path + 4 ZonePortee）；#18559 共 5 入边（#18551、TWorldConstantes、TWorldInterface、#115039、#115102）。**要改先 clone**。

### 2.5 曲率组（4 个：UseCurvature + 3 个比率）

- 只在 #115046、#115093、#115095、#115097 出现：`UseCurvature=True`、`CurvatureRatio=1.0`、`CurvatureCutOffRatio=1.0`、`AutoScaleArrowPathRatio=0.33`、`VertexCountPerSection=4`；同时它们**没有** `PlaqueSurLeSol`、`OpacityControlByFloat`，`Material` 是 TRAN[281]。
- rd_mod 克隆 #115046 时置 `UseCurvature=False` 画直线；所以这个开关是活的。比率字段的公式 / 单位未知（T-GFXPATH-03 可测）。
- **4 个里只有 #115046 可达**（#115039.GfxPath）；另外 3 个是孤儿。

### 2.6 EXE 有注册、但本类 NDF 13 个实例 0 填充的 PathBase 字段（8 个）

| 字段 | 推测类型 | 本类 NDF | 备注 |
|---|---|---:|---|
| `GlobalBlipping` | Bool | 0/13；全库 0 处 | 「全局闪烁」；与 `GENFS_GetBlippingGlobal/None/Directional` 串相邻 |
| `DirectionalBlipping` | Bool | 0/13；**兄弟 ZonePortee 3/4 用 True** | 「定向闪烁」；证明此字段是活的 |
| `RelatifPorteur` | Bool | 0/13；全库 0 处 | 「相对载体」 |
| `LinearGrowing` | Bool | 0/13；全库 0 处 | 「线性生长」 |
| `GrowingDuration` | Float32 | 0/13；另一类 TDynamicPathDrawerDescriptor 用 0.1 | 生长时长 |
| `FadeOffDuration` | Float32 | 0/13；全库 0 处 | 淡出时长 |
| `GrowingSpeed` | Float32 | 0/13；全库 0 处 | 生长速度 |
| `StartPathShapeMode` | UInt32 | 0/13；全库 0 处 | 起点形状模式（与 EndPathShapeMode 对） |

> 这些是 EXE 在 **TGfxDescriptorPathBase** 上注册的 25 个字段里、不属于本类 schema 的 8 个（见 §6）。NDF 是严格 schema，**不能**直接往本类对象写它们。`DirectionalBlipping` 在 ZonePortee 的 NDF 里有 3/4 样本，说明同类继承字段在别处会出现，但本类 13 个没用。

## 3. 13 实例分布

### 3.1 三组

| 组 | ids | 数量 | 属性数 | 共同特征 |
|---|---|---:|---:|---|
| **A · 全局移动路径 / 幽灵**（`TBaseUniteConstantes #18529` 的 GfxChemin / GfxCheminGhost） | 18542、18543 | 2 | 15 | VisibilityRange=4；PlaqueSurLeSol=True；Color=(66,120,107,50)；Material=49；Texture=#18550；Width=200；ArrowLength=100；ArrowWidth=200；EndPathShapeMode=1；Vertex=3；VVD=#18555/#18556 → Calque_Chemins；无 Opacity / 曲率字段。两者除名字 / VVD 外**逐字段相同**。 |
| **B · 区域 / 部署反馈**（增援点、空中走廊、海上走廊、生成路径） | 18583、18584、18585、18586、18587、113502、113505 | 7 | 16 | VisibilityRange=58；OpacityControlByFloat=59；PlaqueSurLeSol=True；Vertex=3；VVD → Calque_Fleche_GD；无曲率字段；Texture=#18550（#113502/#113505 是 #113504）。 |
| **C · direct validation order 曲率路径**（TPathDrawingManager 的 direct_path_order + 3 孤儿） | 115046、115093、115095、115097 | 4 | 18 | VisibilityRange=4；UseCurvature=True；CurvatureRatio=1；CurvatureCutOffRatio=1；AutoScaleArrowPathRatio=0.33；Vertex=4；**无** PlaqueSurLeSol / OpacityControlByFloat；Color=(66,120,107,50)；Material=281；Texture=#18550；Width=1250；ArrowLength=2200；ArrowWidth=3200；EndPathShapeMode=1；VVD：115046→#115048 Calque_Chemins，其余 → Calque_Chemins_Avion。四个除名字 / VVD 外**逐字段相同**。 |

### 3.2 逐实例表

| id | `_ShortDatabaseName` | 组 | 入度 | VVD → 层 | 可达 | 差异（其余见上组共同值） |
|---:|---|---|---:|---|---|---|
| 18542 | `GfxChemin` | A | 1 | #18555 → Calque_Chemins | `TBaseUniteConstantes #18529.GfxChemin` | 见组 A |
| 18543 | `GfxCheminGhost` | A | 1 | #18556 → Calque_Chemins | `#18529.GfxCheminGhost` | 见组 A |
| 18583 | `GfxReinforcementLocation` | B | **3** | #18596 → Calque_Fleche_GD | `#18574` / `#18575` / `#115036` | Color=(0,255,0,1)；W1500/L2500/AW2500/EndMode2；Mat49；Tex#18550 |
| 18584 | `GfxAerialCorridorLocation` | B | 2 | #18597 → Calque_Fleche_GD | `#18574` / `#18575` | Color=(0,255,0,64)；W1000/L1000/AW500/EndMode1；Mat49；Tex#18550 |
| 18585 | `EnemyGfxAerialCorridorLocation` | B | 2 | #18598 → Calque_Fleche_GD | `#18574` / `#18575` | Color=(0,255,0,64)；W2400/L2400/AW2400/EndMode1；Mat49；Tex#18550 |
| 18586 | `GfxMaritimeCorridorLocation` | B | 2 | #18599 → Calque_Fleche_GD | `#18574` / `#18575` | Color=(0,255,0,64)；W1500/L2500/AW2500/EndMode2；**Mat60**；Tex#18550 |
| 18587 | `EnemyGfxMaritimeCorridorLocation` | B | 2 | #18600 → Calque_Fleche_GD | `#18574` / `#18575` | 同 18586（逐字段同值） |
| 113502 | `GfxReinforcementPath` | B | 1 | #113503 → Calque_Fleche_GD | `TCurrentProductionFeedbackManager #115035.SpawnLocationFeedback` | Color=(0,255,0,1)；W1500/L2500/AW2500/EndMode2；Mat49；**Tex#113504** |
| 113505 | `GfxAirplaneMissionPath` | B | 1 | #113506 → Calque_Fleche_GD | `TCurrentSelectionFeedbackManager #115034.SpawnLocationFeedback` | 同 113502（逐字段同值） |
| 115046 | `GfxCheminDirectValidationOrdre_PathDescriptor` | C | 1 | #115048 → Calque_Chemins | `TDynamicPathDrawerDescriptor #115039.GfxPath` | 见组 C（唯一可达的曲率路径） |
| 115093 | `GfxCheminDirectValidationOrdreAttack_PathDescriptor` | C | **0** | #115094 → Calque_Chemins_Avion | **无（孤儿）** | 与 115046 同字段，仅名 / VVD 不同 |
| 115095 | `GfxCheminDirectValidationOrdreMoveAvion_PathDescriptor` | C | **0** | #115096 → Calque_Chemins_Avion | **无（孤儿）** | 同上 |
| 115097 | `GfxCheminDirectValidationOrdreAttackAvion_PathDescriptor` | C | **0** | #115098 → Calque_Chemins_Avion | **无（孤儿）** | 同上 |

- 13 个都 `top=True`、无 `ClassNameForDebug`；`top=True` 不是「在用」——3 个孤儿也是 top。
- **重复配置**（去掉 `_ShortDatabaseName`、`ViewVariantDescriptor`）：`{18542,18543}`、`{18586,18587}`、`{113502,113505}`、`{115046,115093,115095,115097}` 四组逐字段相同，另 18583、18584、18585 各一种 → **13 个对象仅 7 种配置**。
- 值的完整计数见 JSON `distribution.value_counts`；逐 id 的字段快照见 `distribution.by_id`。

## 4. 引用关系

### 4.1 出边（52 条 / 17 目标）

| 字段 | 目标 | 条数 | 目标入度 / 说明 |
|---|---|---:|---|
| `GFxInstanceDirectRenderHandler` | `TGFxInstanceDirectRenderHandler #18548` | 13 | 47 入边：InfoPanel 25 + Path 13 + ZonePortee 4 + DebugLabel 4 + Texte 1；`Scene=TRAN[1] M3D` |
| `SizeMultiplierHelper` | `TPathAndArrowSizeMultiplierHelper #18551` | 13 | 17 入边：Path 13 + ZonePortee 4；全库唯一实例 |
| `Texture` | `TResourceTexture #18550`（11）/ `#113504`（2） | 13 | #18550 共 15 入边（Path 11 + ZonePortee 4）；#113504 仅 2（Path） |
| `ViewVariantDescriptor` | 13 个不同 `TViewVariantDescriptor` | 13 | 每个入度 1；0 ObjectReference 出边，只有 `RenderLayerName` |

- 没有其它 ObjectReference / T_REFERENCE 出边；没有 List / Map / MapList / Vector / Blob 字段。
- 上游共享对象：`#18548`(47)、`#18551`(17)、`#18550`(15)、`#18559`(5) —— 改这些会「一改全族」。

### 4.2 入边（16 条 / 7 个源对象）

| 目标 path | 入边数 | 源对象.字段 |
|---|---:|---|
| #18542 | 1 | `TBaseUniteConstantes #18529.GfxChemin` |
| #18543 | 1 | `TBaseUniteConstantes #18529.GfxCheminGhost` |
| #18583 | **3** | `TCommandementZoneManagerDescriptor #18574.ReinforcementLocationFeedbackDescriptor`、`TDeploiementZoneManagerDescriptor #18575.同`、`TScriptZoneManagerDescriptor #115036.同` |
| #18584 | 2 | `#18574.AerialCorridorLocationFeedbackDescriptor`、`#18575.同` |
| #18585 | 2 | `#18574.EnemyAerialCorridorLocationFeedbackDescriptor`、`#18575.同` |
| #18586 | 2 | `#18574.MaritimeCorridorLocationFeedbackDescriptor`、`#18575.同` |
| #18587 | 2 | `#18574.EnemyMaritimeCorridorLocationFeedbackDescriptor`、`#18575.同` |
| #113502 | 1 | `TCurrentProductionFeedbackManager #115035.SpawnLocationFeedback` |
| #113505 | 1 | `TCurrentSelectionFeedbackManager #115034.SpawnLocationFeedback` |
| #115046 | 1 | `TDynamicPathDrawerDescriptor #115039.GfxPath` |
| #115093 / #115095 / #115097 | 0 | 无 |

- 合计 16 条；无其它类 / 字段入边；无 T_MAP 键指入本类（全库 Scan 含 key）。
- 反向 BFS 祖先（除 13 个 path）共 13 个对象：TGamePhaseManagerDescriptor #18571、TWargameGamePhaseDescriptor #18572、TDeploiementGamePhaseDescriptor #18573、TCommandementZoneManagerDescriptor #18574、TDeploiementZoneManagerDescriptor #18575、TPathGroupManager #115102、TWorldInterface #115030、TPathDrawingManager #115032、TCurrentSelectionFeedbackManager #115034、TCurrentProductionFeedbackManager #115035、TScriptZoneManagerDescriptor #115036、TDynamicPathDrawerDescriptor #115039、TBaseUniteConstantes #18529。零入边的根 4 个：**#18571、#115102、#115030、#18529**。

### 4.3 上游链（4 个根）

```text
root TGamePhaseManagerDescriptor #18571  (top, 0 入边; GamePhaseDescriptorList=[18572,18573], InitPhaseType=2)
 ├─ TWargameGamePhaseDescriptor #18572 (GamePhaseType=2)
 │    └─ ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574 (20 字段)
 │         ├─ ReinforcementLocationFeedbackDescriptor → #18583
 │         ├─ AerialCorridorLocationFeedbackDescriptor → #18584
 │         ├─ EnemyAerialCorridorLocationFeedbackDescriptor → #18585
 │         ├─ MaritimeCorridorLocationFeedbackDescriptor → #18586
 │         └─ EnemyMaritimeCorridorLocationFeedbackDescriptor → #18587
 └─ TDeploiementGamePhaseDescriptor #18573 (GamePhaseType=1; GracePeriodForTimer=20; 4 Step)
      └─ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575 (19 字段)
           └─ 同 5 个 {Reinforcement,Aerial,EnemyAerial,Maritime,EnemyMaritime}…FeedbackDescriptor → #18583–#18587

root TBaseUniteConstantes #18529 (top, 0 入边, 19 字段)
 ├─ GfxChemin → TGfxDescriptorPath #18542
 ├─ GfxCheminGhost → TGfxDescriptorPath #18543
 ├─ GfxCercleZoneVision / GfxCercleCheminPorteeMax / GfxCercleCheminPorteeMaxRaytrace / GfxCercleDispersion
 │      → TGfxDescriptorPathZonePortee #18539 / #18540 / #18541 / #18546
 └─ 其余 GfxPorteur_* / GfxFumigene / GfxFumigeneEtiquette / VisibilityRangeInfanterie 等

root TWorldInterface #115030 (top, 0 入边)
 ├─ SelectionFeedbackManager → TCurrentSelectionFeedbackManager #115034 .SpawnLocationFeedback → #113505
 ├─ ProductionFeedbackManager → TCurrentProductionFeedbackManager #115035 .SpawnLocationFeedback → #113502
 ├─ ScriptZoneManagerDescriptor → TScriptZoneManagerDescriptor #115036 .ReinforcementLocationFeedbackDescriptor → #18583
 └─ PathDrawingManager → TPathDrawingManager #115032 { PathDrawerBank: {'direct_path_order' → #115039} }
      └─ #115039 TDynamicPathDrawerDescriptor .GfxPath → #115046

root TPathGroupManager #115102 (top, 0 入边; 4 字段) → PathDrawingManager → #115032 → #115039 → #115046
```

`TDynamicPathDrawerDescriptor #115039`（top=False，9 字段）的其余字段：`PathStateDescriptor→#115045 TPathStateDescriptorStraight{GradientLength=1000.0}`、`NearClipOffset=2250.0`、`FarClipOffset=4000.0`、`Opacity=0.5`、`GrowingDuration=0.1`、`WaitingDuration=0.5`、`FadingOffDuration=0.1`、`HelperVisibility→#18559`。**动画 / 等待 / 淡出 / 整体不透明度在 drawer 上，不在 TGfxDescriptorPath 上**。

### 4.4 可达性（BFS，只读）

| 根 | BFS 对象数 | 可达的 Path |
|---|---:|---|
| TWorldInterface #115030 | 18,365 | #18583、#113502、#113505、#115046 |
| TBaseUniteConstantes #18529 | 41 | #18542、#18543 |
| TGamePhaseManagerDescriptor #18571 | 50 | #18583–#18587 |
| TPathGroupManager #115102 | 10 | #115046 |
| Unit_T34_85M #19914 | 295 | **0** |
| 全部 4,845 个单位根（TUniteAuSolDescriptor+TUniteDescriptor） | — | **0**（反向 BFS 祖先里没有单位类） |

可达合计 **10** 个；**#115093、#115095、#115097 没有任何入边、不在任何根的可达集里**。全库只读 BFS 的反向祖先也止于上表 13 个全局对象，没有任何单位 / 模块描述符。

## 5. 典型样本链

```text
[移动路径 / 幽灵]  TBaseUniteConstantes #18529
  ├─ GfxChemin      #18542 → VVD #18555 (Calque_Chemins)
  │    VisibilityRange=TRAN[4], PlaqueSurLeSol=True, Color=(66,120,107,50), AngularPrecision=20,
  │    VertexCountPerSection=3, Material=TRAN[49], Texture=#18550(VirtualData:/ToutBlanc),
  │    Width=200, ArrowLength=100, ArrowWidth=200, EndPathShapeMode=1,
  │    GFxInstanceDirectRenderHandler=#18548, SizeMultiplierHelper=#18551
  └─ GfxCheminGhost #18543 → VVD #18556 (Calque_Chemins)；除名/VVD 外同 #18542

[部署/战斗阶段 · 增援点]  TGamePhaseManagerDescriptor #18571
  → TWargameGamePhaseDescriptor #18572 → TCommandementZoneManagerDescriptor #18574
       .ReinforcementLocationFeedbackDescriptor → #18583 (GfxReinforcementLocation)
  → TDeploiementGamePhaseDescriptor #18573 → TDeploiementZoneManagerDescriptor #18575 → 同一个 #18583
  → TWorldInterface #115030 → TScriptZoneManagerDescriptor #115036 → 同一个 #18583（第 3 个源）
  #18583: VisibilityRange=TRAN[58], Color=(0,255,0,1), OpacityControlByFloat=TRAN[59],
          Material=TRAN[49], Texture=#18550, Width=1500, ArrowLength=2500, ArrowWidth=2500,
          EndPathShapeMode=2, Vertex=3, PlaqueSurLeSol=True, VVD #18596 (Calque_Fleche_GD)

[直连校验路径 · 曲率]  TWorldInterface #115030 → TPathDrawingManager #115032
  .PathDrawerBank['direct_path_order'] → TDynamicPathDrawerDescriptor #115039
       PathStateDescriptor → #115045 (GradientLength=1000.0)
       GfxPath → #115046 (GfxCheminDirectValidationOrdre_PathDescriptor)
       NearClipOffset=2250, FarClipOffset=4000, Opacity=0.5,
       GrowingDuration=0.1, WaitingDuration=0.5, FadingOffDuration=0.1, HelperVisibility→#18559
  #115046: VisibilityRange=TRAN[4], UseCurvature=True, CurvatureRatio=1.0, CurvatureCutOffRatio=1.0,
           AutoScaleArrowPathRatio=0.33, VertexCountPerSection=4, Color=(66,120,107,50),
           Material=TRAN[281] IntrinsicOperatorGreaterEqual, Texture=#18550,
           Width=1250, ArrowLength=2200, ArrowWidth=3200, EndPathShapeMode=1,
           VVD #115048 (Calque_Chemins), 无 PlaqueSurLeSol/Opacity

[生成路径]  TWorldInterface #115030
  ├─ ProductionFeedbackManager #115035 .SpawnLocationFeedback → #113502 (GfxReinforcementPath) → VVD #113503
  └─ SelectionFeedbackManager #115034 .SpawnLocationFeedback → #113505 (GfxAirplaneMissionPath) → VVD #113506
  #113502/#113505: 同配置；Color=(0,255,0,1), Texture=#113504 (VirtualData:/ToutVert),
                   VisibilityRange=58, Opacity=TRAN[59], Width=1500, 2500/2500, EndMode=2

[孤儿]  #115093/#115095/#115097（名字 Attack / MoveAvion / AttackAvion）→ VVD #115094/#115096/#115098
        零入边；与 #115046 同字段（除名/VVD 与 Calque_Chemins_Avion 层）
```

## 6. 家族、继承与 EXE 证据（RTTI / 字段注册）

### 6.1 EXE RTTI 继承链（从 TypeDescriptor/ClassHierarchyDescriptor/BaseClassArray 解出）

```text
TGfxDescriptorPath
  → TGfxDescriptorPathBase
      → TGfxDescriptorWithGFxInstanceDirectRenderHandler
          → TGfxDescriptor
              → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor
                  → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor
```

- `TGfxDescriptorPathZonePortee`（4 个）是 **TGfxDescriptorPathBase 的另一个子类**，与 TGfxDescriptorPath 同级——不是本类的子类 / 父类。它的 NDF schema 35 个字段 = PathBase 字段 + ZoneVision、RayTrace、AlphaMax/AlphaMin、VitesseCroissance… 等圆/区域字段；同样共享 #18548 / #18551 / #18550 和 VVD；也填了 PathBase 的 `DirectionalBlipping`（3/4 True，本类 13 个 0 填）。
- 类元数据全局：TGfxDescriptor `[0x202cdec]`；TGfxDescriptorWithGFxInstanceDirectRenderHandler `[0x202d468]`；TGfxDescriptorPathBase `[0x202d454]`；TGfxDescriptorPath `[0x202d458]`。

### 6.2 字段按类的来源（EXE 字段注册 vs NDF 实际 20）

| 来源类 | EXE 注册字段 | 本类 NDF 用了的 |
|---|---|---:|
| TGfxDescriptor（@VA 0x95f810 函数） | SousElements、VisibilityRange、InvisibleAtStart、_ShortDatabaseName | VisibilityRange、_ShortDatabaseName（2）——SousElements/InvisibleAtStart 未用 |
| TGfxDescriptorWithGFxInstanceDirectRenderHandler（@VA 0x970c60） | GFxInstanceDirectRenderHandler | 1 |
| TGfxDescriptorPathBase（@VA 0x96fbc0–0x97010e，25 字段） | GlobalBlipping、DirectionalBlipping、RelatifPorteur、PlaqueSurLeSol、LinearGrowing、UseCurvature、Color、AngularPrecision、VertexCountPerSection、ViewVariantDescriptor、Material、Texture、Width、ArrowLength、ArrowWidth、GrowingDuration、FadeOffDuration、GrowingSpeed、EndPathShapeMode、StartPathShapeMode、SizeMultiplierHelper、CurvatureRatio、CurvatureCutOffRatio、AutoScaleArrowPathRatio、OpacityControlByFloat | 17 个（见 §2）；另 8 个 NDF 0 填（§2.6） |
| TGfxDescriptorPath | 未见额外字段注册（对象分配 0x88 恰容纳 PathBase 到 0x84 的字段） | 0 |

合计 2+1+17 = **20**，与 NDF 完全一致。NDF 无继承语义（属性按类重复声明），上述「继承」是 EXE 的 C++ 类层级。

> 补注：旧 [TGfxDescriptor.md](TGfxDescriptor.md) 的 EXE 字段段只列了 SousElements/InvisibleAtStart；本轮反汇编确认 **TGfxDescriptor 还注册了 VisibilityRange（@0x95f85a）与 _ShortDatabaseName（@0x95f955）**，正好解释本类的这两个字段来源。NDF 的 TGfxDescriptor 25 个实例几乎不填这两个字段（VisibilityRange 0/25；_ShortDatabaseName 仅 #113507 有；used-only schema）。

### 6.3 其它 EXE 线索

- **不是本类字段**：`OARTexture0` 只是运行时串（@file 0x15907fc，被 @VA 0x96c0a0 的运行时函数用），不在 PathBase 字段注册表；不要写它。
- **TArrowDescription**：EXE 有类（字符串块 @file 0x158ea9c：TArrowDescription / Width / FillColor / OutlineColor / GrowingDuration / GrowingAcceleration / GrowingSpeed / EndPathShapeMode / PathIsArrow；字段注册 @0x95f420 起），但 everything.ndfbin 375 类里 **0 实例**。本类没有 PathIsArrow / GrowingAcceleration / FillColor / OutlineColor。两者只是共用几个字段名字符串。
- **运行时路径类**：RTTI 有 `TGfxInstancePathBase` / `TGfxInstancePath` / `TGfxInstancePathZonePortee`，箭头形状 `TGFXArrowShape_Simple` / `_Typed` / `_AvecRebord`，路径命令 `TPathShapeCommandPointList` / `TPathShapeCommandParabolic` / `IPathShapeCommand`。字符串 @0x19a2150 附近有 TGfxInstancePath 的绑定（growing_duration、SetCmdList、ResetGrowingTime、DontCastShadow、set_multirendertypematerial_pack 等）→ **描述符只存样式，点列 / 几何由运行时 PathShapeCommand / InstancePath 给**。
- **rd_mod 原生 mod（实机线索）**：`archive/research/rd_mod-src/fpv.md:305,315,323` 记录 `TPathDrawingManager` 运行时按名创建 `TDynamicPathDrawer`、更新两个 Float3 端点和 RGBA、终止/销毁；`WaitingDuration=-2` 是原生无限等待分支；`Width=125` 注释为世界单位。`fpv/build_data.py:315-325` 与 `datalink/build_data.py:14-20` 的克隆改法见 §7。

## 7. 怎么用 / 怎么改

### 7.1 看

- 本类不在任何单位链上：`/unit` 从 T-34 走不到，`data/editor/project.json` 也没有它（0 命中）。用 `python core\ndf_explore.py object 18542 --depth 2`（**按 id**，因为 13 个都没有 ClassNameForDebug），或直接遍历 class_id 46。
- 找全局入口：`TWorldInterface #115030` 的 4 个字段（PathDrawingManager / SelectionFeedbackManager / ProductionFeedbackManager / ScriptZoneManagerDescriptor）；`TBaseUniteConstantes #18529` 的 GfxChemin/GfxCheminGhost；`TGamePhaseManagerDescriptor #18571` 的 GamePhaseDescriptorList → #18572/#18573 → ZoneManager。

### 7.2 改一条路径的样式（先 clone，再重接）

```text
# 以 B 组的共享路径 #18583 为例：只改 TScriptZoneManagerDescriptor 那一路
clone-module tscriptzonemanagerdescriptor_115036 --id g_scriptzone
clone-module tgfxdescriptorpath_18583 --id g_path
clone-module tviewvariantdescriptor_18596 --id g_vv     # 若同时换层
clone-module tpathandarrowsizeMultiplierhelper_18551 --id g_size   # 若改缩放助手
set g_path PlaqueSurLeSol False
set g_path Color 255,0,255,255
set g_path Width 600
set g_vv RenderLayerName str:Calque_Chemins
set g_path ViewVariantDescriptor @g_vv
set g_path SizeMultiplierHelper @g_size
set g_scriptzone ReinforcementLocationFeedbackDescriptor @g_path
check
```

（对象名 / id 以 `data/editor/project.json` 为准；若工程里没导入这些对象，先在 project 里导入或改用实验版 NDF 的直接对象写入。**#18583 不 clone 就改会同时改 #18574/#18575/#115036 三路**。）

### 7.3 加一条新的原生绘制路径（rd_mod 实际采用的原生骨架；绘制句柄曾创建成功，画面细节未完全验收）

```text
# 来自 archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py:315-325
clone #115045 → link_state          (TPathStateDescriptorStraight, GradientLength=1000)
clone #115046 → link_gfx            (TGfxDescriptorPath)
clone #115039 → link_path           (TDynamicPathDrawerDescriptor)
patch link_gfx: UseCurvature=False, Width=125.0, ArrowLength=0.0, ArrowWidth=0.0, EndPathShapeMode=0
patch link_path: PathStateDescriptor=link_state, GfxPath=link_gfx,
                 NearClipOffset=0.0, FarClipOffset=0.0, Opacity=0.22,
                 GrowingDuration=0.0, WaitingDuration=-2.0, FadingOffDuration=0.0
# 追加而不是覆盖：PathDrawerBank = 原 Bank + [['rd_fpv_link', link_path]]
patch #115032: PathDrawerBank = ... (append key 'rd_fpv_link')
# 运行时用 TPathDrawingManager 的按名创建 API 来创建/更新端点与 RGBA
```

- `WaitingDuration=-2` → 原生无限等待；`GrowingDuration=0` → 立即可见；`Opacity` 在 drawer 上（不是 Path.Color.A）。
- `ArrowLength=ArrowWidth=0` + `EndPathShapeMode=0` → 无箭头细线（Width=85/125）。原厂 13 个没有 `EndPathShapeMode=0`，这是 mod 代码用值。
- 此流程只 clone + 追加，原始 `direct_path_order` 不变——是安全的做法。

### 7.4 常用「想改什么 → 动哪里」

| 目标 | 字段 / 做法 | 备注 |
|---|---|---|
| 变粗 / 变细 | `Width`（世界单位） | rd_mod 细线 85/125；原厂 200–2400 |
| 改颜色 | `Color`（RGBA） | A 是透明度；3 个 A=1 的有 OpacityControlByFloat |
| 去箭头 | `ArrowLength=0` + `ArrowWidth=0`（+`EndPathShapeMode=0`） | rd_mod 做法；原厂无 0 样本 |
| 改箭头大小 | `ArrowLength` / `ArrowWidth` | 世界单位 |
| 换渲染层 | clone VVD → `RenderLayerName`（TableString） | 目标名须在 scene 的 TRenderLayer 里 |
| 换 pass / 可见范围 | `VisibilityRange`（TRAN[4] ↔ 58） | 不是距离；未测 |
| 直线 / 弯曲 | `UseCurvature`（+ 3 个曲率值） | 只有 C 组；rd_mod 用 False |
| 改尺寸缩放 | clone `#18551`（+ #18559）→ `LineSizeMultiplierParam` 三 float | 17 入边共享 |
| 换贴图 | clone `TResourceTexture` 改 FileName | #18550 15 入边共享；#113504 仅 2 入边 |
| 换渲染处理器 | clone `#18548` 或指 `#115099` | #18548 47 入边共享 |
| 改整体淡出 / 等待 | 在 `TDynamicPathDrawerDescriptor #115039`（不是本类） | Opacity/GrowingDuration/WaitingDuration/FadingOffDuration |
| 改几何 / 路径点 | 不在 NDF 本类；由 TPathDrawingManager / TPathShapeCommand* 运行时提供 | 不要再找 waypoint 字段 |

## 8. 坑（精简版；完整 19 条见 JSON `pitfalls`）

1. **不是单位模块**：无 ControllerName/InitStage，不进 Modules；T-34 与 4,845 个单位根均 0 可达。
2. **没有路径点 / 轨迹 / 时间轴**：20 个字段没有一个 List/Map/Vector；几何 / 动画 / 等待 / 淡出在 `TPathDrawingManager` / `#115039` / 运行时 `TPathShapeCommand*`。
3. **不是 TGfxDescriptor 标签、不是 ZonePortee 圆**：TGfxDescriptorPathZonePortee 是同级兄弟（35 字段，圆/区域）；TGfxDescriptor 是祖先（25 实例标签）；TGfxDescriptorAnimation(309) 只是近名。
4. **`VisibilityRange` 是 TRAN token 不是射程**：只有 4 / 58 两个值。
5. **`Material=TRAN[281]` 是 `IntrinsicOperatorGreaterEqual`**（表达式算子名），全库仅这 4 个曲率路径当材质用；疑似坏引用，别抄 281。TRAN 是通用名字池。
6. **共享下游**：#18548 47 入边、#18551 17、#18550 15、#18559 5；改前 clone。
7. **上游共享**：#18583 有 3 个源（#18574/#18575/#115036）；#18584–#18587 各 2 个源（#18574/#18575）；#18542/#18543 是全局常量。
8. **3 个孤儿**：#115093/#115095/#115097 零入边、不可达；`top=True` 不代表在用。改它们没用，除非重接 #115039.GfxPath / PathDrawerBank。
9. **13 个对象仅 7 种配置**（除名字/VVD）：4 对重复组（见 §3）；不要靠数值区分对象。
10. **曲率只 4 个且只 #115046 可达**；曲率组 Vertex=4、无 PlaqueSurLeSol、Material=281。
11. **Color A 很小**（3 个 A=1，6 个 A=50）；A=1 的都有 OpacityControlByFloat，别以为不可见。
12. **`ViewVariantDescriptor` 不是层名字符串**；层名在其内部 `RenderLayerName`（str: 写法）；13 个 VVD 各不同但只有 3 个层名。
13. **无 ClassNameForDebug**：13 个都只能按 id 找；`_ShortDatabaseName` 在 EXE 无引用（推测只是元数据）。
14. **`data/editor/project.json` 0 个本类；`core/deep_clone.py` CLONE_CLASSES 无路径 / VVD 链**：深克隆单位不会复制它们。
15. **8 个 EXE-only PathBase 字段**（GlobalBlipping、DirectionalBlipping、RelatifPorteur、LinearGrowing、GrowingDuration、FadeOffDuration、GrowingSpeed、StartPathShapeMode）本类 NDF 0 填、schema 无 → 严格 schema 下不能写；`DirectionalBlipping` 在 ZonePortee 的 3 个样本里是 True（名字是活的）。
16. **TArrowDescription 是另一个类**（EXE 有、NDF 0 实例；有 FillColor/OutlineColor/GrowingAcceleration/PathIsArrow），不要照它改。
17. **OARTexture0 不是字段**；`SousElements`/`InvisibleAtStart` 是 TGfxDescriptor 的，不要补。
18. **单位**：Width/ArrowLength/ArrowWidth 是世界单位（rd_mod 注 Width=125）；1000–3200 是很大的 overlay，不要按像素。
19. **tests 全部 not_run**：改完必须进游戏看；本档只给结构 + 推断。

## 9. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | 一句话 | 判读 |
|---|---|---|
| **T-GFXPATH-01** | clone #18542/#18543 各改显眼色；把 TBaseUniteConstantes #18529.GfxChemin/GfxCheminGhost 分别指向两个 clone；进遭遇战选中地面单位，移动鼠标看预览线、下一道移动命令看实际线。可交换字段再对照。 | 哪条字段对应预览 / 实际路径（或都无变化 → 这两个常量不是这代的实际入口）。 |
| **T-GFXPATH-02** | clone #115046 接回 #115039.GfxPath，单变量测 Color=(255,0,255,255)、Width=600、ArrowLength=ArrowWidth=0、EndPathShapeMode=0；下右键移动命令看直连校验路径。 | 字段生效性；确认 rd_mod 的「无箭头」写法对原厂 direct_path_order 也可用。 |
| **T-GFXPATH-03** | clone #115046：UseCurvature True→False、CurvatureRatio 0.5/2.0、CurvatureCutOffRatio 0.5/2.0、AutoScaleArrowPathRatio 0.1/0.6、VertexCountPerSection 4→3、AngularPrecision 20→5/60（一次一项）。 | 直线开关 / 曲率系数 / 截断 / 箭头缩放 / 截面 / 角度精度的真实效果。 |
| **T-GFXPATH-04** | clone #115046：VisibilityRange 4→58；反向 clone #18583：58→4；接回原上游，在部署 / 战斗 / 校验等场景看出现时机。 | 4 / 58 是否阶段 / pass 门控；或只是同层别名。 |
| **T-GFXPATH-05** | clone #115046（接 #115039.GfxPath）：Material 保持 281；改 TRAN[49]；改 TRAN[60]；Texture 白→绿（#113504）。对比同一弯曲路径的显示。 | 281 是否坏材质 / 是否被回退；49/60 是否可用。 |
| **T-GFXPATH-06** | 把 #115039.GfxPath 指向 #115093/#115095/#115097（或把 clone 加入 PathDrawerBank）；或 clone #115046 把 VVD 换 #115094（Calque_Chemins_Avion）。 | 3 个孤儿是否 = 未接线的空军版直连校验路径；Avion 层是否有可见差异。 |
| **T-GFXPATH-07** | clone #18551/#18559，替换 clone 路径的 SizeMultiplierHelper；单改 LineSizeMultiplierParam 三个 float；另把 clone 的 handler 指 #115099；clone VVD 改层名 Calque_Fleche_GD / Calque_Chemins_Avion。 | 三个 float 各对应什么缩放；#115099 能否作 handler；层名影响。 |
| **T-GFXPATH-08** | A. clone #18583 改色，只把 #115036 的 Reinforce…字段指 clone（#18574/#18575 保持原版）；B. clone #18542 PlaqueSurLeSol=True→False；C. clone #18583 Color A 1→255，并删/留 OpacityControlByFloat。 | A 验证 #18583 三个源/阶段的归属；B 贴地开关；C Color.A 与 OpacityControlByFloat 的关系。 |

## 10. 不确定项（完整 15 条见 JSON `open_questions`）

- 字段语义多为推测：Width/ArrowLength/ArrowWidth 的「世界单位」只有 rd_mod 一条注（Width=125）；AngularPrecision 的单位；VertexCountPerSection 的几何解释；全部缺实机对照。
- `EndPathShapeMode` 枚举：NDF 只有 1/2；rd_mod 用 0（无箭头）。1/2 对应什么端形？与 `TGFXArrowShape_Simple/Typed/AvecRebord`、`TArrowDescription.EndPathShapeMode` 的关系未证。
- `Material=TRAN[281] IntrinsicOperatorGreaterEqual` 是坏索引 / 占位 / 还是另有 index 解析？#115046 的曲率路径当前到底正不正常显示？
- `UseCurvature` / `CurvatureRatio` / `CurvatureCutOffRatio` / `AutoScaleArrowPathRatio` 的数学 / 单位 / 为什么只 direct validation 有；3 个 Avion 版为什么没接线。
- `VisibilityRange` 的 4 vs 58 的 engine 语义；是否与部署 / 战斗阶段联动。
- `GfxChemin` / `GfxCheminGhost` 何时被谁用（哪个是预览、哪个是实际路径）；挂 TBaseUniteConstantes 全局单例上，静态数据没说明。
- 3 个孤儿 #115093/#115095/#115097 的用途 / 来源 / 是否被其它 NDF 或脚本按名引用。
- `OpacityControlByFloat` 的机制（材质 token？float 来源？与 Color.A 的合成顺序？为什么只 7 个有）。
- `PlaqueSurLeSol` 的精确行为与缺省默认值。
- `Texture` 两个 `VirtualData:/ToutBlanc` / `ToutVert` 的 UsefulnessMask=81920 与采样方式。
- 8 个 EXE-only PathBase 字段的默认 / 效果 / 能不能写；DirectionalBlipping 只在 ZonePortee 有 NDF 样本。
- `OARTexture0` 的运行时角色；`SizeMultiplierHelper.LineSizeMultiplierParam` 三项的公式；`HelperVisibility.RangeList=UILayer_3D_Label` 的作用。
- 其它 NDF 文件（scene / patch / 其它 .ndfbin）里是否还有 TGfxDescriptorPath 或同名路径实例（本轮只扫 everything.ndfbin；scene.ndfbin 只用于 VVD 层名查询，未查本类）。
- 修改纯视觉描述符对多人同步 / 存档 / 反作弊的影响未知。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json:4283`（TGfxDescriptorPath）、`:3799`（TGfxDescriptorPathZonePortee）；`data/reports/schema_classes.json`
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…DC2C8`）全库只读重算；`core/ndf.py` / `core/ndf_explore.py`；临时脚本在 `%TEMP%\gfxpath_*.py`
- `docs/UNIT_SCHEMA.md:386,437`；`docs/NDF_DATA_GRAMMAR.md:54-69,75-80`；`docs/modules/03-visual.md:60-63`；`docs/modules/00-overview.md`
- [TViewVariantDescriptor.md](TViewVariantDescriptor.md) 与同名 JSON（13 个 path→VVD、层名、scene 证据；:94-110、:136、:146）
- [TGfxDescriptor.md](TGfxDescriptor.md) 与 JSON（Gfx 家族、#18548 47 入边、RTTI、同族清单）；[TGfxDescriptorInfoPanelEtiquette3D.md](TGfxDescriptorInfoPanelEtiquette3D.md):150-171（VisibilityRange 的 TRAN 性质、#18548）；[TGfxBuilder.md](TGfxBuilder.md):59-97
- `archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py:313-325`；`.../datalink/build_data.py:14-20`；`.../fpv/verify_data.py:29-30`；`archive/research/rd_mod-src/fpv.md:305,315,323`（原生 TPathDrawingManager、Width 世界单位、WaitingDuration=-2、克隆 #115046 改法）
- `archive/shelved/reverse_engineering/re_rtti.txt:5726-5729, 5764-5775, 5813, 5872-5886, 6006, 6722-6729, 6786-6787, 7472-7495`
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）只读扫描 + capstone：字段串 @file `0x15906a8` 起（GlobalBlipping…OpacityControlByFloat）、类名 `0x1590858`/`0x15908a8`/`0x15916c0`/`0x158eff4`、字段注册 @VA `0x96fbc0`（PathBase 25 字段）、`0x970c60`（WithGFx 的 GFxInstanceDirectRenderHandler）、`0x95f810`（TGfxDescriptor 的 SousElements/VisibilityRange/InvisibleAtStart/_ShortDatabaseName）、RTTI 层级解析
- `archive/shelved/bigmek_data/schema/component_audit.json:2748-2800`（旧审计 13/20）；`archive/shelved/bigmek_data/schema/class_schema_all.json:4782` 起
- `data/editor/project.json`（无本类）；`core/deep_clone.py`（CLONE_CLASSES 12 类，无路径链）；`core/unit_editor.py`
- `web_search`（2026-12-21，`TGfxDescriptorPath`、`EndPathShapeMode`、`PathAndArrowSizeMultiplierHelper`、`GfxCheminDirectValidationOrdre`、`CurvatureCutOffRatio`、Wargame Red Dragon render layer 等）—— 无针对本类的社区 / 官方说明命中；WGRD-Mod-Toolkit `visuals.md` 无本类条目；rd_mod docs 的 `fpv.md` 是唯一有实质的原生路径逆向笔记。
