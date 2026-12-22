# TGfxDescriptorPathZonePortee · 图形描述符路径区域射程（视野圈 / 最大射程圈 / Raytrace 最大射程圈 / 散布圈）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-pathzoneportee` · 状态 **needs_test** · 置信度 **确定**
> （结构 / 计数 / 引用 / 可达性 / EXE 继承与字段注册为只读重算与反汇编；字段的视觉语义与运行效果未实测。）
>
> 机器可读版：[TGfxDescriptorPathZonePortee.json](../../../data/modules/deep/TGfxDescriptorPathZonePortee.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`，126,019 对象 / 375 类 / 1,996 属性）+ `WarGame3.exe`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）。本轮只读解析，未改 NDF，未启动游戏。

## 0. 一句话

**TGfxDescriptorPathZonePortee 是 4 个全局「射程区域圈」的纯样式描述符**：不存半径，只规定圆线的颜色 / 线宽 / 材质 / 贴图 / 渲染层、采样精度、障碍射线检测与生长 / 淡出动画；它们只被唯一全局单例 `TBaseUniteConstantes #18529` 的 4 个字段引用（视野圈、最大射程圈、带 Raytrace 的最大射程圈、散布圈）。全库 4 条入边，T-34 与全部 4,846 个单位根 0 可达。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TGfxDescriptorPathZonePortee`，`everything.ndfbin` 里 **class_id 45** |
| 实例 | **4**：#18539、#18540、#18541、#18546 |
| 声明属性 | **35** 个（`schema_reference.json:3799` 起；`UNIT_SCHEMA.md:437` 的 4/35 一致） |
| 属性数分布 | **31**（#18539）· **31**（#18540）· **33**（#18541）· **30**（#18546）；125/140 槽 = 89.29% |
| 填充覆盖 | 35 个都至少出现 1 次：4/4 填充 27 个、3/4 填充 4 个、2/4 填充 1 个、1/4 填充 3 个 |
| 入边 | **4 条**，全部来自 `TBaseUniteConstantes #18529` 的 4 个字段；每对象恰好 1 条 |
| 出边 | **20 条 ObjectReference / 8 个 distinct 目标**（每对象 5 条）+ 每对象 2 条 TransTableReference；无 List/Map/Vector |
| 下游入度 | #18548=47（5 类）· #18550=15 · #18551=17 · #18552=4 · 4 个 VVD 各 1 · #18559=5 · #18560=1 |
| 可达 | 4/4 从 #18529 可达（都只有一个入边；无孤儿） |
| 顶层标记 | 4/4 `top=True`；4/4 无 `ClassNameForDebug` |
| T-34 / 单位 | **0**：Unit_T34_85M #19914 BFS 295 个对象 0 命中；4,846 个单位根全部 0 |
| 字段来源（EXE） | TGfxDescriptor 2 + GFx handler 1 + PathBase 10 + 本类 22 = 35；本类 EXE 另注册 2 个 NDF 不可见的 TempsMin* |
| 定位 | 纯视觉的全局**射程圈样式**；不是模块、不承载玩法数值、不进单位 Modules |

## 2. 声明属性逐项（35 个）

| # | 属性 | 类型 | 填充 | 典型值（分布） | 含义 / 改法 |
|---:|---|---|---:|---|---|
| 1 | `_ShortDatabaseName` | TableString | 4/4 | GfxCercleZoneVision / GfxCercleCheminPorteeMax / GfxCercleCheminPorteeMaxRaytrace / GfxCercleDispersion 各 1 | 对象短名；正好等于 TBaseUniteConstantes 的 4 个字段名。不是屏显文本/本地化 key；EXE 无独立按名查表串。保持。 |
| 2 | `AlphaExpansionMax` | Int32 | 4/4 | 128 ×4 | 「扩张透明度最大」；扩张阶段 alpha 上限（推测）。与 AlphaExpansionMin 成对。 |
| 3 | `AlphaExpansionMin` | Int32 | 4/4 | 32 ×4 | 「扩张透明度最小」；淡入/扩张起点的 alpha 下限（推测）。 |
| 4 | `AlphaMax` | Int32 | 4/4 | 128 ×4 | 「透明度最大」；圆完全显示时 alpha 上限（推测）。128 可能≈50%，刻度未测。 |
| 5 | `AlphaMin` | Int32 | 4/4 | 128 ×4 | 「透明度最小」；与 AlphaMax 同值，静态可见阶段推测恒定半透明。 |
| 6 | `AngularPrecision` | Float32 | 4/4 | 20.0 ×4 | 「角度精度」；圆采样/射线的角度步长或阈值（可能是度）。与 Path 13 个同值。 |
| 7 | `Color` | Color32 | 4/4 | 白 (255,255,255,255)×1；橙 (255,66,0,255)×2；淡黄 (255,255,117,255)×1 | 圆线/区域主 RGBA。调色最先动这里；先 clone。与 Alpha* 的叠加未知。 |
| 8 | `GFxInstanceDirectRenderHandler` | ObjectReference → TGFxInstanceDirectRenderHandler | 4/4 | 全 #18548 | 直连渲染处理器：`Scene=TRAN[1] M3D`。47 入边 / 5 类，**共享，勿就地改**。 |
| 9 | `Material` | TransTableReference | 4/4 | 全 TRAN[48] MultiRenderTypeMaterialPack_OnWater_Damage | 材质 token；全库仅这 4 个 ZonePortee 的 Material 用它。名字像水面/受损材质包，含义未证。 |
| 10 | `MultiplicateurAlphaNoObstacle` | Float32 | 4/4 | 0.3499999940395355×1（#18539）；1.0×3 | 「无障碍透明度倍率」（推测）。视野圈把无障碍段压到 0.35。 |
| 11 | `MultiplicateurWidthObstacle` | Float32 | 4/4 | 1.100000023841858×3；1.0×1（#18541） | 「障碍宽度倍率」（推测）；唯一 RayTrace 的 #18541 是 1.0。 |
| 12 | `NombrePointPrecision` | Int32 | 4/4 | 25×1（#18539）；15×3 | 「精度点数」；圆/射线采样点数或精度档（推测）。改小看是否变多边形。 |
| 13 | `PlaqueSurLeSol` | Bool | 4/4 | True ×4 | 「地面贴片」；推测把圈贴地。4/4 True。 |
| 14 | `RatioLissage` | Float32 | 4/4 | 3.0 ×4 | 「平滑比率」（lissage=平滑）；推测用于障碍轮廓平滑。 |
| 15 | `SizeMultiplierHelper` | ObjectReference → TPathAndArrowSizeMultiplierHelper | 4/4 | 全 #18551 | 缩放助手：LineSizeMultiplierParam=(0.30000001192092896, 7.0, 16000.0)、HelperVisibility→#18559。17 入边共享。 |
| 16 | `Texture` | ObjectReference → TResourceTexture | 4/4 | 全 #18550 | UsefulnessMask=81920，FileName='VirtualData:/ToutBlanc'（全白）。15 入边共享。 |
| 17 | `VertexCountPerSection` | Int32 | 4/4 | 3 ×4 | 每段截面顶点数（横截面）。保持 3。 |
| 18 | `ViewVariantDescriptor` | ObjectReference → TViewVariantDescriptor | 4/4 | #18549 / #18553 / #18554 / #18558 各 1，层名均 Calque_Chemins | 本对象自己的渲染层。每个 VVD 入度 1。改层先 clone VVD。 |
| 19 | `VisibilityRange` | TransTableReference | 4/4 | 全 TRAN[4] JustAfterShadingScene | 渲染 pass token，**不是距离**。全库 TRAN[4] 33 次。 |
| 20 | `VisionCircleRenderer` | ObjectReference → TVisionCircle3Renderer | 4/4 | 全 #18552 | 共享 3D 渲染器。字段：VVD #18560 (Calque_VisionCircle)、World $、Camera DefaultWorld、MeshMaterial MaterialBezierLine_Bichrome、WorldFloorProxy UserInterface、MinRadiusToBeVisible 250.0。 |
| 21 | `VitesseCroissance` | Int32 | 4/4 | 100000 ×4 | 「增长速度」（推测：半径/范围生长动画速度；内部单位未知）。 |
| 22 | `VitesseCroissanceAlpha` | Int32 | 4/4 | 128 ×4 | 「增长透明度速度」（推测）。 |
| 23 | `VitesseDecroissance` | Int32 | 4/4 | 300000 ×4 | 「衰减速度」（推测：圆收缩速度）。 |
| 24 | `VitesseDecroissanceAlpha` | Int32 | 4/4 | 128 ×4 | 「衰减透明度速度」（推测）。 |
| 25 | `VitesseExpansionCroissanceAlpha` | Int32 | 4/4 | 130 ×4 | 「扩张增长透明度速度」（推测）。 |
| 26 | `VitesseExpansionDecroissanceAlpha` | Int32 | 4/4 | 400 ×4 | 「扩张衰减透明度速度」（推测）。 |
| 27 | `Width` | Float32 | 4/4 | 360.0×1；2159.999755859375×2；1440.0×1 | 圈的**线宽**（推测世界单位），不是半径。调粗细改这里。 |
| 28 | `AngleEnDegrePourFadeAlphaNoObstacle` | Float32 | 3/4 | 1.0×2；5.0×1；#18539 缺 | 「无障碍时 alpha 淡出的角度（度）」（推测）；#18541 用 5.0。 |
| 29 | `DirectionalBlipping` | Bool | 3/4 | True×3；#18539 缺 | 「定向闪烁」；PathBase 字段，Path 13 个不填、本类 3/4 True。表现未知。 |
| 30 | `TempsMaxCroissance` | Int32 | 3/4 | 750×3；#18546 缺 | 「最大增长时间」（推测，单位未知）。 |
| 31 | `TempsMaxDecroissance` | Int32 | 3/4 | 500×3；#18546 缺 | 「最大衰减时间」（推测）。 |
| 32 | `ConsiderObstacles` | Bool | 2/4 | True×2（#18539、#18541）；#18540、#18546 缺 | 「考虑障碍」；推测启用地形/障碍遮挡裁剪。与 ZoneVision/RayTrace 同组。 |
| 33 | `ColorSmoke` | Color32 | 1/4 | (255,255,255,255)×1（#18546） | 直译「烟颜色」；仅散布圈。推测是散布/烟幕提示色，**与 TSmoke 模块无任何引用**。 |
| 34 | `RayTrace` | Bool | 1/4 | True×1（#18541）；其余 3 个缺 | 「射线追踪」；推测启用沿圆边界的 raycast / 障碍裁剪。 |
| 35 | `ZoneVision` | Bool | 1/4 | True×1（#18539）；其余 3 个缺 | 「区域视野」；推测是视野圈的标记/模式开关。不是视野距离。 |

> 覆盖核对：35 个名字 = `schema_reference.json:3799` 条目的 35 个 `prop`，不多不少；values 与 `distribution.field_value_counts` 一致。**缺字段 = 稀疏实例用类默认，不等于显式 False/0**。

### 2.1 四个圈的身份与差异

| 对象 | `_ShortDatabaseName` | 角色（推测） | Color | Width | 关键区别 | 自己的 VVD |
|---:|---|---|---|---:|---|---:|
| #18539 | GfxCercleZoneVision | 视野圈 | (255,255,255,255) | 360.0 | `ZoneVision=True`、`ConsiderObstacles=True`、`MultiplicateurAlphaNoObstacle=0.35`、`NombrePointPrecision=25` | #18549 |
| #18540 | GfxCercleCheminPorteeMax | 最大射程圈 | (255,66,0,255) | 2159.999755859375 | `DirectionalBlipping=True`、Angle=1.0、15 点；无 RayTrace/ConsiderObstacles | #18553 |
| #18541 | GfxCercleCheminPorteeMaxRaytrace | 带 Raytrace 的最大射程圈 | (255,66,0,255) | 1440.0 | 唯一 `RayTrace=True`；`ConsiderObstacles=True`；`MultiplicateurWidthObstacle=1.0`；Angle=5.0 | #18554 |
| #18546 | GfxCercleDispersion | 散布圈 | (255,255,117,255) | 2159.999755859375 | 唯一 `ColorSmoke`；缺 `TempsMaxCroissance/TempsMaxDecroissance`；无 ConsiderObstacles/RayTrace/ZoneVision | #18558 |

- 4 个对象的属性数分别是 31/31/33/30；去掉 `_ShortDatabaseName` 与 `ViewVariantDescriptor` 后仍是 **4 个不同配置**，没有重复件。
- #18539 的 4 个缺字段：`AngleEnDegrePourFadeAlphaNoObstacle`、`DirectionalBlipping`、`ColorSmoke`、`RayTrace`。
- #18540 的缺字段：`ConsiderObstacles`、`ColorSmoke`、`RayTrace`、`ZoneVision`。
- #18541 的缺字段：`ColorSmoke`、`ZoneVision`。
- #18546 的缺字段：`TempsMaxCroissance`、`TempsMaxDecroissance`、`ConsiderObstacles`、`RayTrace`、`ZoneVision`。
- 4 个 VVD 都是 `RenderLayerName='Calque_Chemins'`（STRG 5906）；Renderer 自己的 VVD #18560 是 `Calque_VisionCircle`（STRG 5908）。**两个 VVD 谁决定最终可见层未知**。

### 2.2 字段分组与继承（EXE 来源）

- **TGfxDescriptor（2）**：`VisibilityRange`、`_ShortDatabaseName`。属 `TGfxDescriptor` 的字段注册（@VA 0x95f810 起）。
- **TGfxDescriptorWithGFxInstanceDirectRenderHandler（1）**：`GFxInstanceDirectRenderHandler`（@VA 0x970c60）。
- **TGfxDescriptorPathBase（本类 NDF 用了 10 个）**：`PlaqueSurLeSol`、`DirectionalBlipping`、`Color`、`AngularPrecision`、`VertexCountPerSection`、`ViewVariantDescriptor`、`Material`、`Texture`、`Width`、`SizeMultiplierHelper`。PathBase 的 EXE 注册共 25 个字段（@VA 0x96fbc0–0x97010e），本类未声明另外 15 个（ArrowLength、ArrowWidth、UseCurvature、EndPathShapeMode、OpacityControlByFloat 等）。
- **本类自己的注册（22 个 NDF + 2 个 EXE-only）**：ZoneVision、RayTrace、Vitesse*（6 个）、TempsMaxCroissance、TempsMaxDecroissance、AlphaExpansionMax/Min、AlphaMax/Min、MultiplicateurWidthObstacle、MultiplicateurAlphaNoObstacle、AngleEnDegrePourFadeAlphaNoObstacle、RatioLissage、NombrePointPrecision、ConsiderObstacles、VisionCircleRenderer、ColorSmoke；EXE 另有 `TempsMinCroissance`、`TempsMinDecroissance`（不在 schema）。
- 合计 2 + 1 + 10 + 22 = **35**，与 NDF 完全一致。NDF 没有继承语义：属性按类重复声明；EXE 的 C++ 继承不等于可写字段列表。

### 2.3 动画 / 透明度字段组

- 全部 4 个共有：`VitesseCroissance=100000`、`VitesseDecroissance=300000`、`VitesseExpansionCroissanceAlpha=130`、`VitesseExpansionDecroissanceAlpha=400`、`VitesseCroissanceAlpha=128`、`VitesseDecroissanceAlpha=128`、`AlphaExpansionMin=32`、`AlphaExpansionMax=128`、`AlphaMax=128`、`AlphaMin=128`。
- 只有 #18546 缺 `TempsMaxCroissance=750`、`TempsMaxDecroissance=500`（其余 3 个有）；缺省取类默认，未知。
- 这些名字强烈指向「圆出现→半径扩张→稳定→收缩/淡出」的动画，但**单位与是否真的驱动半径动画未测**；Alpha 的刻度是否为 0..255 也未证。可能是给视野/射程圈统一做的出现/消失表现。

### 2.4 障碍 / 射线相关字段组

- `ConsiderObstacles=True` 只在 #18539（ZoneVision）与 #18541（RayTrace）出现；`RayTrace=True` 只在 #18541；`ZoneVision=True` 只在 #18539。
- `MultiplicateurAlphaNoObstacle`：只有 #18539 是 0.35，其余 1.0；`AngleEnDegrePourFadeAlphaNoObstacle`：#18541=5.0（唯一非 1.0），#18540/#18546=1.0，#18539 缺；`MultiplicateurWidthObstacle`：只有 #18541=1.0，其余 1.1。
- 这一组很像：`RayTrace`/`ConsiderObstacles` 决定是否沿圆做地形遮挡检测；`NombrePointPrecision`/`AngularPrecision` 决定采样密度，`RatioLissage` 决定轮廓平滑；障碍段宽度 / 无障碍段 alpha 系数决定显示强弱。**全部是名称+分组推断，未实机证**。
- #18540 没有 `ConsiderObstacles`/`RayTrace`，推测是「不考虑遮挡的普通最大射程圈」；#18541 是「按地形遮挡裁剪的版本」。两者是否对应不同显示上下文（例如悬停 vs 固定显示）未知。

### 2.5 它不管半径：数值来源在别处

- T-34 的视野半径来自 `TScannerConfigurationDescriptor #36337.PorteeVision=260000`（×7/520 = 3500 m）；`DetectionTBA=364000`（4900 m）。武器射程在弹药/武器的 `PorteeMaximale` 等字段。全库没有任何 `TScannerConfigurationDescriptor`、`TAmmunition`、武器模块字段引用这 4 个 ZonePortee 对象。
- 本类的 `Width` 是线的粗细（360 / 2160 / 1440）；`VisibilityRange` 是渲染 pass token；`NombrePointPrecision` 是采样精度。**不要把任何一个当作半径**。
- 数据入口只有 `TBaseUniteConstantes #18529` 的 4 个字段；该对象 top=True、0 入边，是引擎的全局单例（NDF 里没有谁指向它）。

## 3. 4 实例分布

| id | 短名 | 属性数 | 缺字段 | 布尔 True（出现即列） | VVD | 入边（恰 1） |
|---:|---|---:|---|---|---:|---|
| 18539 | GfxCercleZoneVision | 31 | AngleEnDegrePourFadeAlphaNoObstacle、DirectionalBlipping、ColorSmoke、RayTrace | PlaqueSurLeSol、ZoneVision、ConsiderObstacles | #18549 | #18529.GfxCercleZoneVision |
| 18540 | GfxCercleCheminPorteeMax | 31 | ConsiderObstacles、ColorSmoke、RayTrace、ZoneVision | PlaqueSurLeSol、DirectionalBlipping | #18553 | #18529.GfxCercleCheminPorteeMax |
| 18541 | GfxCercleCheminPorteeMaxRaytrace | 33 | ColorSmoke、ZoneVision | PlaqueSurLeSol、DirectionalBlipping、RayTrace、ConsiderObstacles | #18554 | #18529.GfxCercleCheminPorteeMaxRaytrace |
| 18546 | GfxCercleDispersion | 30 | TempsMaxCroissance、TempsMaxDecroissance、ConsiderObstacles、RayTrace、ZoneVision | PlaqueSurLeSol、DirectionalBlipping | #18558 | #18529.GfxCercleDispersion |

- 完整逐字段值分布见 JSON `distribution.field_value_counts`；全 4 个对象都是 `top=True`、没有 `ClassNameForDebug`，按对象 id 定位即可。
- 4 个都是「在用」对象（入度 1），不存在像 TGfxDescriptorPath 里那样零入边的孤儿。

## 4. 引用关系

### 4.1 出边（20 条 ObjectReference / 8 个不同目标；每对象固定 5 条）

| 字段 | 目标 | 条数 | 目标的全局入度 | 备注 |
|---|---|---:|---:|---|
| `GFxInstanceDirectRenderHandler` | TGFxInstanceDirectRenderHandler #18548 | 4 | 47（5 类） | 唯一字段 Scene=TRAN[1] M3D。47 = Path 13 + 本类 4 + InfoPanelEtiquette3D 25 + DebugLabel 4 + Texte 1 |
| `Texture` | TResourceTexture #18550 | 4 | 15 | 11 Path + 4 本类；UsefulnessMask=81920；FileName='VirtualData:/ToutBlanc' |
| `SizeMultiplierHelper` | TPathAndArrowSizeMultiplierHelper #18551 | 4 | 17 | 13 Path + 4 本类；→ #18559 THelperVisibility（入度 5） |
| `VisionCircleRenderer` | TVisionCircle3Renderer #18552 | 4 | 4 | 仅本类；→ #18560 VVD（Calque_VisionCircle） |
| `ViewVariantDescriptor` | TViewVariantDescriptor #18549 / #18553 / #18554 / #18558 | 各 1 | 各 1 | 层名都 Calque_Chemins；每个只被自己的 ZonePortee 引用 |

- TransTableReference（不是对象引用）：`VisibilityRange` → TRAN[4] JustAfterShadingScene（4/4）；`Material` → TRAN[48] MultiRenderTypeMaterialPack_OnWater_Damage（4/4）。
- 无 List / Map / Vector / Blob 字段；每个对象恰好 5 条 ObjectReference + 2 条 TransTableReference。

### 4.2 入边（4 条，全部来自 #18529）

| 源对象 | 字段 | 目标 |
|---|---|---:|
| TBaseUniteConstantes #18529 | GfxCercleZoneVision | #18539 |
| TBaseUniteConstantes #18529 | GfxCercleCheminPorteeMax | #18540 |
| TBaseUniteConstantes #18529 | GfxCercleCheminPorteeMaxRaytrace | #18541 |
| TBaseUniteConstantes #18529 | GfxCercleDispersion | #18546 |

- **没有** TScannerConfigurationDescriptor / TAmmunition / TWeaponManagerModuleDescriptor / 单位 / selector 的入边。全库仅此 4 条。
- `TBaseUniteConstantes #18529`：全库唯一，top=True，**0 入边**，19 字段。字段计：8 个 `GfxPorteur_*` + `GfxPorteur_GroupHelperInfanterie` + 4 个圈（本类）+ `GfxChemin`/`GfxCheminGhost`（TGfxDescriptorPath）+ `GfxFumigene`（#18544）+ `GfxFumigeneEtiquette`（#18545）+ `VisibilityRangeInfanterie=TRAN[47] ShootVideoModeDisabled` + `GfxPorteur_DistrictPointDeTir`。它是「单位全局视觉常量」桶，本类只是其中 4 个字段。
- 反向祖先闭包 = 仅 `{#18529}`（1 个对象）；4 个目标的每个入度都恰好 1。

### 4.3 可达性（只读 BFS）

| 起点 | BFS 对象数 | 命中本类 |
|---|---:|---:|
| `Unit_T34_85M #19914` | 295 | **0** |
| 4,846 个单位根（2,641 TUniteDescriptor + 2,204 TUniteAuSolDescriptor + 1 TUniteDescriptorBarycentre） | — | **0** |
| `TBaseUniteConstantes #18529`（唯一根） | 41 个对象（Path 专题已测） | 4/4 |

- 结论：**不是单位模块**；单位页 / Modules / 任何单位引用链都走不到。想改只能从全局常量 #18529 的字段入手。

### 4.4 共享下游速查

| 共享件 | 类 | 全库入度 | 谁在用 | 单独改的后果 |
|---|---|---:|---|---|
| #18548 | TGFxInstanceDirectRenderHandler | 47 | Path 13、本类 4、InfoPanelEtiquette3D 25、DebugLabel 4、Texte 1 | 5 类 47 个描述符的 Scene/直连渲染 |
| #18550 | TResourceTexture | 15 | Path 11、本类 4 | 所有用白贴图的路径+圈 |
| #18551 | TPathAndArrowSizeMultiplierHelper | 17 | Path 13、本类 4 | 17 个路径/圈的尺寸缩放 |
| #18559 | THelperVisibility | 5 | #18551、#115029、#115030、#115039、#115102 | 尺寸辅助的可见性 |
| #18552 | TVisionCircle3Renderer | 4 | 本类 4（全部） | 4 个圈全部；含 MinRadiusToBeVisible、MeshMaterial、它自己的 VVD #18560 |
| #18549/#18553/#18554/#18558 | TViewVariantDescriptor | 各 1 | 各自 ZonePortee | 只影响对应圈（但 4 个层名相同） |

## 5. 典型样本链

```text
TBaseUniteConstantes #18529  (top=True, 0 入边, 19 字段)
├─ GfxCercleZoneVision → TGfxDescriptorPathZonePortee #18539  (31 属性)
│     GFxInstanceDirectRenderHandler → #18548  {Scene=TRAN[1] M3D}
│     ViewVariantDescriptor → #18549  {RenderLayerName='Calque_Chemins'}
│     Texture → #18550  {UsefulnessMask=81920, FileName='VirtualData:/ToutBlanc'}
│     SizeMultiplierHelper → #18551  {LineSizeMultiplierParam=(0.3,7.0,16000.0)}
│                                        └→ HelperVisibility #18559 {World=$, Camera=DefaultWorld, RangeList=UILayer_3D_Label}
│     VisionCircleRenderer → #18552  {World=$, Camera=DefaultWorld, MeshMaterial=TRAN[51] MaterialBezierLine_Bichrome,
│                                     WorldFloorProxy=TRAN[52] UserInterface, MinRadiusToBeVisible=250.0}
│                                        └→ ViewVariantDescriptor #18560 {RenderLayerName='Calque_VisionCircle'}
│     VisibilityRange=TRAN[4] JustAfterShadingScene; Material=TRAN[48] MultiRenderTypeMaterialPack_OnWater_Damage
│     Color=(255,255,255,255); Width=360.0; ZoneVision=True; ConsiderObstacles=True;
│     MultiplicateurAlphaNoObstacle=0.35; NombrePointPrecision=25; (无 DirectionalBlipping/Angle/ColorSmoke/RayTrace)
├─ GfxCercleCheminPorteeMax → #18540  (31 属性)  Color=(255,66,0,255), Width=2160, Angle=1.0, 15 点
├─ GfxCercleCheminPorteeMaxRaytrace → #18541  (33 属性)  RayTrace=True, ConsiderObstacles=True, Width=1440, Angle=5.0
└─ GfxCercleDispersion → #18546  (30 属性)  Color=(255,255,117,255), ColorSmoke=(255,255,255,255), 缺 TempsMax*

旁边的「半径」来源（无引用，仅语义上下文）：
Unit_T34_85M #19914 → Modules['ScannerConfiguration'] #22899 → Default #36337.PorteeVision=260000 → 3500 m
```

- 四个对象共享的下游：#18548、#18550、#18551、#18552；#18559 经 #18551 被间接共享。
- 四者不共享自己的 VVD。所有 VVD 的 `RenderLayerName` 必须在 `scene.ndfbin` 的 `TRenderLayer` 中存在（TViewVariantDescriptor 深档已按名字核对）。

## 6. 家族、继承与 EXE 证据（RTTI / 字段注册）

### 6.1 RTTI 继承链（自解 TypeDescriptor / ClassHierarchyDescriptor / BaseClassArray）

```text
TGfxDescriptorPathZonePortee
  → TGfxDescriptorPathBase
      → TGfxDescriptorWithGFxInstanceDirectRenderHandler
          → TGfxDescriptor
              → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor
                  → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor
```

- 自解：`TGfxDescriptorPathZonePortee` TypeDescriptor = `0x1e8eb34`，COL `0x1b83e30`，CHD numBase=10；完整链如上。
- 与 `TGfxDescriptorPath` **同级**（都是 TGfxDescriptorPathBase 的子类）：不是 Path 的子类，也不是 Path 的父类。Path 的 13 个实例与这 4 个没有对象引用关系。
- 类元数据：字段注册函数 `@VA 0x970110–0x9704C5` 读取类全局 `[0x202d464]`；该对象在 `0x96a421–0x96a46d` 以 type name 串 `0x19914a8`、基类元数据 `[0x202d454]`（PathBase）、**分配 0xe0** 创建。PathBase 元数据 `[0x202d454]`，Path 元数据 `[0x202d458]`（Path 深档）。

### 6.2 本类字段注册（24 个 EXE 字段名，NDF 用 22 个）

- 字段名串块 `0x19914c8–0x19916cc`，`@VA 0x970110–0x9704C5` 按顺序注册 24 个字段名：
  ZoneVision、RayTrace、VitesseCroissance、VitesseDecroissance、VitesseExpansionCroissanceAlpha、VitesseExpansionDecroissanceAlpha、VitesseCroissanceAlpha、VitesseDecroissanceAlpha、TempsMaxCroissance、TempsMaxDecroissance、**TempsMinCroissance**、**TempsMinDecroissance**、AlphaExpansionMax、AlphaExpansionMin、AlphaMax、AlphaMin、MultiplicateurWidthObstacle、MultiplicateurAlphaNoObstacle、AngleEnDegrePourFadeAlphaNoObstacle、RatioLissage、NombrePointPrecision、ConsiderObstacles、VisionCircleRenderer、ColorSmoke。
- 反汇编可见的字段偏移：VitesseCroissance 0x88、VitesseDecroissance 0x8c、TempsMaxCroissance 0x90、TempsMaxDecroissance 0x94、TempsMinCroissance 0x98、TempsMinDecroissance 0x9c、VitesseExpansionCroissanceAlpha 0xa0、VitesseExpansionDecroissanceAlpha 0xa4、VitesseCroissanceAlpha 0xa8、VitesseDecroissanceAlpha 0xac、AlphaExpansionMax 0xb0、AlphaExpansionMin 0xb4、AlphaMax 0xb8、AlphaMin 0xbc、MultiplicateurWidthObstacle 0xc0、MultiplicateurAlphaNoObstacle 0xc4、AngleEnDegrePourFadeAlphaNoObstacle 0xc8、RatioLissage 0xcc、NombrePointPrecision 0xd0、ConsiderObstacles 0xd4、VisionCircleRenderer 0xd8、ColorSmoke 0xdc；最后偏移 0xdc + 4 与 0xe0 分配吻合。
- NDF 35 = 2（TGfxDescriptor）+ 1（GFx handler）+ 10（PathBase）+ 22（本类）= 35；本类注册的 24 个里 **TempsMinCroissance / TempsMinDecroissance 是 EXE-only**（全库 0 用、不在 schema）。

### 6.3 NDF 可写性边界

| 来源 | EXE 注册字段 | 本类 NDF 声明 |
|---|---|---:|
| TGfxDescriptor | SousElements、VisibilityRange、InvisibleAtStart、_ShortDatabaseName | 2（VisibilityRange、_ShortDatabaseName） |
| WithGFxInstanceDirectRenderHandler | GFxInstanceDirectRenderHandler | 1 |
| TGfxDescriptorPathBase | 25 个（Color/AngularPrecision/…/OpacityControlByFloat） | 10 |
| TGfxDescriptorPathZonePortee | 24 个（含 TempsMinCroissance、TempsMinDecroissance） | 22 |

- 未声明的继承字段（PathBase 的 15 个 + TGfxDescriptor 的 SousElements/InvisibleAtStart）和 EXE-only 的 TempsMin* 都**不能**按 strict schema 写入本类对象。不要照搬 Path 的 ArrowLength/UseCurvature 等。
- 反过来，`DirectionalBlipping` 在 Path 13 个里 0 填，在本类 NDF 3/4 True——同一继承字段可以在别处是活的，但本类 schema 并未因此多出字段。

### 6.4 其它 EXE 线索

- **按名查表**：EXE 里 `GfxCercleZoneVision` / `GfxCercleDispersion` 各 1 次、`GfxCercleCheminPorteeMax` 2 次（自身 + `...MaxRaytrace` 前缀），都只在 `TBaseUniteConstantes` 的字段名块 `0x15a3ea8–0x15a4084` 内，没有独立字符串副本。引擎很可能通过 #18529 的字段读这些描述符，而不是按 `_ShortDatabaseName` 查表。
- **运行时类**：RTTI/字符串含 `TGfxInstancePathZonePortee`、`TGfxInstancePathBase`、`TGfxInstancePath`（re_rtti.txt:5872–5873；字符串 `0x1a915c4` 起），说明描述符由运行时的 path 实例类消费（描边/射线/动画可能在那边实现）。本轮只确认名称存在，未进一步反汇编其行为。
- **无 FPV / rd_mod 使用记录**：rd_mod 的 FPV 连线只 clone `TGfxDescriptorPath`（#115045/#115046/#115039），没有用到 ZonePortee；社区文档也没有直接字段级说明（见 §11）。
- **EXE 解析细节**：本类字段注册函数不是由 RTTI 继承自动叠加，而是显式按字段名注册；NDF 里 35 个字段与 EXE 的三段注册（PathBase 25 / TGfx 4 / WithGFx 1 / self 24）中实际序列化的 35 个能一一对上。

## 7. 怎么用 / 怎么改

### 7.1 看

- 不要在单位 Modules 里找。先看 `TBaseUniteConstantes #18529`（全库唯一），再跳到 4 个 id。
- 工具：`python core/ndf_explore.py object 18529 --depth 1`、`... object 18539 --depth 1`（按 id；4 个都没有 ClassNameForDebug）。`schema_reference.json:3799`；`docs/UNIT_SCHEMA.md:437`。
- 编辑器：`data/editor/project.json` 对这 4 个 id / 类名 / 短名 **0 命中**，`/unit` 页面从 T-34 走不到本类（无单位引用）；要改得直接编辑实验 NDF 或先导入对象。
- 克隆工具：`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类及它们的下游（TViewVariantDescriptor、TVisionCircle3Renderer、TResourceTexture、TPathAndArrowSizeMultiplierHelper 也都不在），所以深克隆单位不会带上它们。

### 7.2 改法骨架（先 clone、再重接；不要改共享基线）

```text
# 概念流程（工程里没有这些对象；实际可以在实验 NDF 上 clone / 写入，或先导入）
clone TGfxDescriptorPathZonePortee #18539        -> zp_vision
# 只有要改下游时才 clone：#18549(VVD)、#18552(渲染器)、#18560(其 VVD)、#18550(贴图)、#18551(助手)
set zp_vision Color 255,0,255,255
set zp_vision Width 720
set TBaseUniteConstantes #18529.GfxCercleZoneVision -> zp_vision
check
```

- 目标必须是同类对象：引用是弱类型 `(对象 id, 类 id)`；把 #18529 的字段指向别的类可能不生效或报错。
- **不要 clone #18529 本身**：它是 top=True、0 入边的全局单例；克隆出的第二个 `TBaseUniteConstantes` 大概率无人引用。要切换时只改它的对应字段。
- 如果要用 #18529 的「全部圈」样式做对照，保留原对象，clone 目标圈即可；一次只改一个变量。
- 要改层：clone 该圈自己的 VVD → `RenderLayerName='Calque_…'`（TableString，写 `str:`）→ 让 ZonePortee 指过去；目标名必须存在于 `scene.ndfbin` 的 `TRenderLayer`。要改渲染器层则 clone #18552 与 #18560。
- 要改共享下游：#18548 / #18551 / #18550 / #18559 / #18552 都先 clone（并连带 clone 它引用的下一级，如 #18551→#18559、#18552→#18560）。

### 7.3 想改什么 → 动哪里

| 目标 | 字段 / 做法 | 备注 |
|---|---|---|
| 颜色 | `Color`（Color32 RGBA） | 四个圈分别白/橙/橙/淡黄；先 clone |
| 线宽（粗细） | `Width`（Float32） | 360 / 2160 / 1440 / 2160；推测世界单位，不是半径 |
| 静态透明度 | `AlphaMax`、`AlphaMin`（现都 128） | 刻度未知（可能是 0..255） |
| 出现/消失的动画 | `VitesseCroissance`、`VitesseDecroissance`、`Vitesse*Alpha`、`TempsMax*`、`AlphaExpansion*` | #18546 缺 TempsMax*（默认未知） |
| 是否考虑障碍 | `ConsiderObstacles`（#18539/#18541=True） | 推测控制地形遮挡裁剪 |
| 启用射线检测 | `RayTrace`（仅 #18541=True） | 和 ConsiderObstacles 搭配 |
| 视野圈特殊模式 | `ZoneVision`（仅 #18539=True） | 含义未证；不是视野距离 |
| 障碍/无障碍显示权重 | `MultiplicateurWidthObstacle`、`MultiplicateurAlphaNoObstacle`、`AngleEnDegrePourFadeAlphaNoObstacle` | 推测；先 clone 再单变量 |
| 采样/平滑精度 | `NombrePointPrecision`、`AngularPrecision`、`RatioLissage`、`VertexCountPerSection` | 25/20/3/3 与 15/20/3/3 |
| 贴地 | `PlaqueSurLeSol`（4/4 True） | 推测 |
| 换渲染层 | clone 自己的 VVD（#18549等）→ `RenderLayerName` | 层名须在 scene.ndfbin 存在；与渲染器 VVD 的分工未知 |
| 换渲染器 / 最小可见半径 | clone #18552（+ #18560）→ `MinRadiusToBeVisible` 等 | #18552 只被这 4 个用 |
| 换贴图 | clone #18550 TResourceTexture → `FileName` | 原贴图被 11 Path + 4 圈共用 |
| 尺寸缩放 | clone #18551（+ #18559）→ `LineSizeMultiplierParam` | 三个 float 含义未知；17 入边 |
| 换渲染处理器 | clone #18548 或指未用的 #115099 | #18548 47 入边 / 5 类 |
| 散布提示辅助色 | `ColorSmoke`（仅 #18546） | 不是烟幕颜色；只影响可能的散布提示 |
| 改半径 | **不在本类** | 去 TScannerConfigurationDescriptor / 弹药武器射程；本类只画样式 |

### 7.4 共享件清单（详见 §4.4）

`#18548`（47 / 5 类）> `#18551`（17 / Path 13 + 本类 4）> `#18550`（15 / Path 11 + 本类 4）> `#18559`（5）> `#18552`（4 / 本类全部）> 4 个 VVD（各 1）。任何「直接就地改」都会影响比你想要的范围大；这是本类最容易踩的坑。

## 8. 坑（精简版；完整 16 条见 JSON `pitfalls`）

1. **不是单位模块**：无 ControllerName/InitStage，不进 Modules；T-34 与 4,846 个单位根全 0 可达。
2. **它不存半径**：类名里有 Portee，但半径由 Scanner/武器数值给出。`Width` 是粗细，`VisibilityRange` 是渲染 pass token，`NombrePointPrecision` 是采样精度。
3. **四个全局单例**：只被唯一 `TBaseUniteConstantes #18529` 的 4 个字段引用；改一处=全游戏所有圈。先 clone 目标 ZonePortee 再改 #18529 的字段，**不要 clone #18529**。
4. **共享下游**：#18548（47 入边 / 5 类）、#18551（17）、#18550（15）、#18559（5）、#18552（4，全部是本类）都是共享件。要改先 clone，并连带 clone 下一级（#18551→#18559、#18552→#18560）。
5. **两个 VVD**：ZonePortee 自己的 VVD 是 Calque_Chemins；#18552 的 VVD #18560 是 Calque_VisionCircle。谁决定最终可见层未知；层名必须在 scene.ndfbin 里真实存在，不能自造。
6. **严格 schema**：只能写 35 个声明属性。PathBase 的 15 个继承字段、TGfxDescriptor 的 SousElements/InvisibleAtStart、EXE-only 的 TempsMinCroissance/TempsMinDecroissance 都不可写。不要照搬 TGfxDescriptorPath 的 ArrowLength/UseCurvature 等。
7. **缺字段 = 类默认**（未必 False/0）：DirectionalBlipping（3/4）、ConsiderObstacles（2/4）、RayTrace/ZoneVision/ColorSmoke（1/4）的缺省效果未知。
8. **Material 名字异常**：TRAN[48] `MultiRenderTypeMaterialPack_OnWater_Damage` 是 4 个圈共用、全库唯一作 Material 的 token。先别认定是坏引用，也别盲换成 49/60。
9. **ColorSmoke ≠ 烟幕颜色**：仅 #18546 有；与 TSmoke 无任何 NDF 引用，TSmoke 没有颜色字段；改它不会通过 NDF 改烟幕单位。
10. **按 id 定位**：没有 ClassNameForDebug；`_ShortDatabaseName` 只是元数据，EXE 无独立按名查表串；`data/editor/project.json` 0 命中，`core/deep_clone.py` 不含本类及其下游。
11. **四个对象不是重复件**：参数有实质区别（#18540 vs #18541 尤其不能互换）。不要拿 #18540 顶替 #18541。
12. **Alpha 刻度未证**：不要在未测试前假设 128 = 50%；不要直接改极端值。
13. **全部运行效果未测**：tests 均 `not_run`。静态数据只能证明结构、样式与引用；触发、视觉结果与语义需 lead 统一测试通道实测。

## 9. 实验规格（全部 `not_run`，由 lead 统一测试通道执行）

| id | 做法要点 | 判读 |
|---|---|---|
| `T-ZP-01-color-width-vision` | clone #18539 → ZP1；先只改 Color=(255,0,255,255)，再只改 Width=720；#18529.GfxCercleZoneVision→ZP1；选有对地视野的侦察/地面单位，显示视野圈。 | 白→洋红、变粗 ⇒ Color/Width 生效且 Width 是线宽；完全不变得先查触发/是否另有渲染路径。 |
| `T-ZP-02-dispersion-colorsmoke` | clone #18546 → ZP4；改 Color=(0,200,255,255)、Width=720、ColorSmoke=(255,0,0,255)；#18529.GfxCercleDispersion→ZP4；炮兵/迫击炮瞄准看散布圈；再做只改 ColorSmoke 的对照。 | 圈线变色/变粗 ⇒ 本类管散布圈；ColorSmoke 独立变化 ⇒ 散布辅助色；无变化 ⇒ 预留或未发现用途。不是 TSmoke 烟色。 |
| `T-ZP-03-max-vs-raytrace` | clone #18540→M（蓝）、#18541→R（绿），Width 加大；分别接 #18529 两字段；在开阔地与被建筑/山体挡视线两种情形下显示最大射程圈；再翻 M.RayTrace/ConsiderObstacles 与 R 的相同字段。 | 绿色只在被遮挡时出现/裁边 ⇒ RayTrace=遮挡感知；蓝/绿对应两种上下文；若都不显示，触发不是「最大射程」的通常显示。 |
| `T-ZP-04-alpha-animation` | clone #18539 三份：A AlphaMax=AlphaMin=255；B 都=64；C VitesseCroissance=10000、VitesseDecroissance=30000、TempsMaxCroissance=3000、TempsMaxDecroissance=2000；逐个接回看出现/展开/淡出。 | Alpha 改后透明度变化 ⇒ 0..255 刻度且字段活；速度/时间改后时长变化 ⇒ 动画字段活；全无变化 ⇒ 只在特定状态生效。 |
| `T-ZP-05-raytrace-sampling` | #18541 克隆上单变量：NombrePointPrecision 15→5；RatioLissage 3→0；AngularPrecision 20→45；VertexCountPerSection 3→4；看障碍边缘的圈轮廓。 | 点数小→多边形更粗；平滑改动→轮廓平滑度变化；角度/顶点改动→采样/带形变化；都不变可能只对某些状态生效。 |
| `T-ZP-06-renderer-layer-shared` | clone #18552 + #18560，把 #18560.RenderLayerName 从 Calque_VisionCircle 改另一个已有层；四个 VisionCircleRenderer 全指克隆；另单独改 #18549 的层；再把克隆渲染器 MinRadiusToBeVisible 250→2000。 | 改 #18560 层后变化 ⇒ renderer VVD 生效；只改 #18549 后变化 ⇒ 自身 VVD 生效；MinRadius 变化 ⇒ 阈值生效。 |
| `T-ZP-07-flags` | clone #18539 改 ZoneVision=False；clone #18540 加 ConsiderObstacles=True；clone #18541 翻 RayTrace/ConsiderObstacles=False；再在 #18540 克隆上 DirectionalBlipping=False。 | 翻某 Bool 后圈形状/出现/闪烁变化 ⇒ 语义成立；完全不变 ⇒ 当前画面不生效或默认不同。ZoneVision 与 ConsiderObstacles 需分开在 #18540 上测。 |

## 10. 不确定项（完整 16 条见 JSON `open_questions`）

1. 四个圈的**确切触发/UI 操作**（选中、悬停、按范围显示键）分别对应哪一个；`CheminPorteeMax` 的「Chemin」具体指最大射程、可移动距离还是路径校验。
2. `GfxCercleCheminPorteeMax` vs `...MaxRaytrace` 的分工：两种显示上下文，还是 RayTrace 开启后地形裁剪/其它情形回退。
3. 各字段**单位**：Width 是否世界单位、AngularPrecision 是否度、NombrePointPrecision 点定义、RatioLissage 含义、Vitesse*/Temps* 计时单位。
4. Alpha 刻度是否 0..255；128 是否 50%；与 Color.A 如何叠加。
5. 障碍字段组的精确几何语义与相互作用（裁剪、边界加深、无遮挡淡化？）。
6. `ZoneVision=True` 是纯标记还是启用特殊绘制；`DirectionalBlipping` 到底「定向」什么，缺省值。
7. `Material=TRAN[48] MultiRenderTypeMaterialPack_OnWater_Damage` 命名异常是否有意（全库唯一作 Material 的 token）。
8. 两个 VVD 的分工（Calque_Chemins vs Calque_VisionCircle）及为何 4 个 ZonePortee 独占 VVD 却同层名。
9. `ColorSmoke` 的具体用途/着色位置（仅 #18546，全白）。
10. EXE-only `TempsMinCroissance`/`TempsMinDecroissance` 默认值与单位；能否用非严格写入/字节 patch 设置。
11. 未声明的 15 个 PathBase 字段与 TGfxDescriptor 的 SousElements/InvisibleAtStart 能否通过非 NDF 工具写入并生效。
12. 引擎如何定位无入边的 #18529（决定克隆替换是否可行）；改这些全局样式是否需要重载/重启，圈是否缓存。
13. 四个圈是否在所有模式（遭遇战/战役/回放/军械库预览）都使用同一 #18529。
14. 全部运行效果待实测；`tests` 仅实验规格。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式与验收标准）
- `data/reports/schema_reference.json:3799` 起 → TGfxDescriptorPathZonePortee（objects=4；35 props）
- `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65…9C2C8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN）；本轮用 `core/ndf.py` 全库只读重算
- `WarGame3.exe`（D:/Program Files/Epic Games/WargameRedDragon，30,103,040 B，SHA-256 `FE70E785…ECDE`）只读扫描 + capstone：RTTI、类元数据、字段注册
- `archive/shelved/reverse_engineering/re_rtti.txt:5764–5775、5872–5873`（TGfxDescriptorPathZonePortee / TGfxInstancePathZonePortee RTTI 名）
- [TGfxDescriptorPath.md](TGfxDescriptorPath.md) 与 [TGfxDescriptorPath.json](../../../data/modules/deep/TGfxDescriptorPath.json)（batch20：PathBase 25 字段、Path 20 字段、共享 #18548/#18550/#18551/#18559）
- [TViewVariantDescriptor.md](TViewVariantDescriptor.md) 与 [TViewVariantDescriptor.json](../../../data/modules/deep/TViewVariantDescriptor.json)（batch18：4 条本类入边、层名与 scene.ndfbin 的核对）
- [TGfxDescriptorInfoPanelEtiquette3D.md](TGfxDescriptorInfoPanelEtiquette3D.md)（#18548 的 5 类 47 入边）
- [TSmokeModuleDescriptor.md](TSmokeModuleDescriptor.md) §5.3（ColorSmoke 只是射程/散布圈 UI 色；TSmoke 没有颜色字段）
- [TScannerConfigurationDescriptor.md](TScannerConfigurationDescriptor.md)（PorteeVision 数值语义，T-34 #36337=260000→3500 m）
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_SCHEMA.md:437`；`docs/modules/00-overview.md`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（查过：只讲材质/贴图/模型/动画，无 Portee/GfxCercle/ZonePortee/PathZonePortee 命中）；`movement-sensors.md`、`weapons.md`（PorteeVision/PorteeMaximale 数值旁证）
- `archive/research/rd_mod-src/development/docs/*.md`、`development/README.md`（查过 GfxCercle/ZonePortee/PathZone/TVisionCircle：0 命中；射程换算 ×7/520 旁证）
- web 搜索 `"TGfxDescriptorPathZonePortee"` / `"GfxCercleZoneVision"` / `"GfxCercleDispersion"`：无相关社区结果；只命中贴吧《战争游戏：红龙》修改教程的 PorteeVision 字段映射（<http://c.tieba.baidu.com/p/5304514963>，623=PorteeVision），仅作数值语义旁证，不是本类文档
- `data/editor/project.json`（4 个 id/类名 0 命中）；`core/deep_clone.py:19–32`（CLONE_CLASSES 不含本类及下游）
