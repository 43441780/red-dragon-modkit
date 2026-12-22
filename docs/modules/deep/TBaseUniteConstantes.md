# TBaseUniteConstantes · 基础单位常量（全局 GFx 常量单例）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-baseuniteconst` · 状态 **needs_test** · 置信度 **确定**
> （结构 / 实例 / 19 字段 / 入出边 / 共享 / 可达性为本轮只读重算 = 确定；各槽的运行时语义与触发是字段名 + 目标对象 + 邻居类深档 + EXE 推断，均未进游戏验证。）
> 机器可读版：[`data/modules/deep/TBaseUniteConstantes.json`](../../../data/modules/deep/TBaseUniteConstantes.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65…B8799DC2C8`）· 126,019 对象 / 375 类 / 385,763 条可遍历 ObjectReference · `data/reports/schema_reference.json` · `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785…B50482ECDE`）RTTI + 反汇编。未启动游戏、未改 NDF。

## 0. 一句话

**`TBaseUniteConstantes` 是 NDF 里唯一的全局常量单例 `#18529`（top=True、0 入边）：19 个字段全是引用（18 ObjectReference + 1 TransTableReference），自己不含任何数值、几何或文本。** 它把全游戏共用的 9 个 `TGfxDescriptorPorteur` 载体、1 个 `TGfxDescriptorPorteurGroupHelper`、4 个射程/视野圈样式、2 条全局路径样式、1 套烟幕特效入口、1 个烟幕浮字标签样式和 1 个步兵可见范围名串在一起——**改它的一个字段，全游戏一起变；它不是单位，也没法挂进任何单位的 Modules。**

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TBaseUniteConstantes` / 42 |
| 实例 | **1 个**：`#18529`；`top=True`；没有 `ClassNameForDebug` / `_ShortDatabaseName`（只能按 id 找） |
| 声明属性 | **19** 个（属性 id 230–248，全满填 19/19）：**18 ObjectReference + 1 TransTableReference**；没有 List/Map/Vector/数值/文本 |
| 出边 | 18 条 ObjectReference → **18 个不同目标**（#18530–#18547 连续 18 个 id）+ 1 条 `TRAN[47] ShootVideoModeDisabled`；缺目标 0 |
| 目标类 | TGfxDescriptorPorteur ×9、TGfxDescriptorPathZonePortee ×4、TGfxDescriptorPath ×2、TTimelyReceiverFactoryCarrier ×1、TGfxDescriptorInfoPanelEtiquette3D ×1、TGfxDescriptorPorteurGroupHelper ×1、TRAN ×1 |
| 入边 | **0**（126,019 对象全扫，连 Map 键都扫；无 T_REFERENCE）→ 任何单位 / 模块都到不了它 |
| 正向闭包 | 41 个对象（含自己；最大深度 5）：9 Porteur + 4 ZonePortee + 2 Path + 1 Timely + 1 Etiquette3D + 1 GroupHelper + 下游 VVD/handler/texture/helper/烟幕链… |
| T-34 | `Unit_T34_85M #19914` 的 295 对象闭包 **不含 #18529**（交集仅 3 个下游共享件：#18536、#18562、#18565，且是 T-34 自己另外的入口） |
| 编辑器 | `data/editor/project.json` 无本类/任何字段（0 命中）、`core/deep_clone.py` 的 `CLONE_CLASSES` 也没有；`/unit` 从单位走不到，只能按 id 只读 / 在实验 NDF 里改 |
| EXE | RTTI `TSingleton<TBaseUniteConstantes,0>`；类名 + 19 字段名连续串块 VA `0x19a4aa8–0x19a4ca4`；字段注册函数 VA `0xa79100–0xa792e3`，19 个字段名 xref 全部命中、成员偏移 `0x1c–0x64` |

## 2. 唯一实例 #18529 全貌（按 NDF 属性表顺序，pid 230–248）

| # | pid | 字段 | 值 | 目标说明 |
|---:|---:|---|---|---|
| 1 | 230 | `GfxPorteur_Ghost_OmbreVolant` | → TGfxDescriptorPorteur #18530 | `GfxPorteurOmbreVolanteGhost` |
| 2 | 231 | `GfxPorteur_Ghost_Batiment` | → TGfxDescriptorPorteur #18531 | `GfxPorteurBatimentGhost` |
| 3 | 232 | `GfxPorteur_Ghost_UniteTerrestre` | → TGfxDescriptorPorteur #18532 | `GfxPorteurUniteTerrestreGhost` |
| 4 | 233 | `GfxPorteur_Ghost_UniteVolante` | → TGfxDescriptorPorteur #18533 | `GfxPorteurUniteVolanteGhost` |
| 5 | 234 | `GfxPorteur_OmbreVolant` | → TGfxDescriptorPorteur #18534 | `GfxPorteurOmbreVolante` |
| 6 | 235 | `GfxPorteur_Batiment` | → TGfxDescriptorPorteur #18535 | `GfxPorteurBatiment` |
| 7 | 236 | `GfxPorteur_UniteTerrestre` | → TGfxDescriptorPorteur #18536 | `GfxPorteurUniteTerrestre`（T-34 也在用） |
| 8 | 237 | `GfxPorteur_UniteVolante` | → TGfxDescriptorPorteur #18537 | `GfxPorteurUniteVolante` |
| 9 | 238 | `GfxPorteur_GroupHelperInfanterie` | → TGfxDescriptorPorteurGroupHelper #18538 | `GfxPorteurGroupHelperInfanterie`（另一类） |
| 10 | 239 | `GfxCercleZoneVision` | → TGfxDescriptorPathZonePortee #18539 | 视野圈 |
| 11 | 240 | `GfxCercleCheminPorteeMax` | → TGfxDescriptorPathZonePortee #18540 | 最大射程圈 |
| 12 | 241 | `GfxCercleCheminPorteeMaxRaytrace` | → TGfxDescriptorPathZonePortee #18541 | 带 RayTrace 的最大射程圈 |
| 13 | 242 | `GfxChemin` | → TGfxDescriptorPath #18542 | 全局移动路径 |
| 14 | 243 | `GfxCheminGhost` | → TGfxDescriptorPath #18543 | 全局幽灵路径 |
| 15 | 244 | `GfxFumigene` | → TTimelyReceiverFactoryCarrier #18544 | → TDepictionTemplate #18557 |
| 16 | 245 | `GfxFumigeneEtiquette` | → TGfxDescriptorInfoPanelEtiquette3D #18545 | `GfxDescriptorFumigeneText3D` |
| 17 | 246 | `VisibilityRangeInfanterie` | `TRAN[47] ShootVideoModeDisabled` | 唯一非对象字段 |
| 18 | 247 | `GfxCercleDispersion` | → TGfxDescriptorPathZonePortee #18546 | 散布圈 |
| 19 | 248 | `GfxPorteur_DistrictPointDeTir` | → TGfxDescriptorPorteur #18547 | `GfxPorteurDistrictPointDeTir` |

> 说明：schema_reference 的 props 按字母序列出；上表是 NDF 属性表的真实顺序，也是 EXE 字段名块的顺序。`GfxCercleDispersion` 是第 18 个，不是第 15 个（看两份清单时别数错）。

## 3. 字段分组：含义 / 典型值 / 改法

### 3.1 9 个 TGfxDescriptorPorteur + 1 个 GroupHelper

9 个 Porteur 槽的全部 Bool 组合（`✓`=属性填 True；空格=未填，按稀疏/默认推断 False；语义按 `TGfxDescriptorPorteur` 深档：`PlaqueSurLeSol`=脚下地面贴片、`AligneSurLeSol`=贴地对齐、`CreeSoundSlot`=建声音槽、`AlwaysTeleportASAP`=立即传送）：

| 字段 | 目标 | 短名 | Plaque | Aligne | SoundSlot | TeleportASAP | 目标入度 |
|---|---|---|---|---|---|---|---:|
| `GfxPorteur_Ghost_OmbreVolant` | #18530 | GfxPorteurOmbreVolanteGhost |  |  | ✓ | ✓ | 1 |
| `GfxPorteur_Ghost_Batiment` | #18531 | GfxPorteurBatimentGhost | ✓ |  | ✓ | ✓ | 1 |
| `GfxPorteur_Ghost_UniteTerrestre` | #18532 | GfxPorteurUniteTerrestreGhost | ✓ | ✓ | ✓ | ✓ | **373** |
| `GfxPorteur_Ghost_UniteVolante` | #18533 | GfxPorteurUniteVolanteGhost |  |  | ✓ | ✓ | 1 |
| `GfxPorteur_OmbreVolant` | #18534 | GfxPorteurOmbreVolante |  |  | ✓ |  | 1 |
| `GfxPorteur_Batiment` | #18535 | GfxPorteurBatiment | ✓ |  | ✓ |  | **4** |
| `GfxPorteur_UniteTerrestre` | #18536 | GfxPorteurUniteTerrestre |  | ✓ | ✓ |  | **36** |
| `GfxPorteur_UniteVolante` | #18537 | GfxPorteurUniteVolante |  |  | ✓ |  | **18** |
| `GfxPorteur_DistrictPointDeTir` | #18547 | GfxPorteurDistrictPointDeTir |  |  | ✓ |  | 1 |
| `GfxPorteur_GroupHelperInfanterie` | #18538（另一类） | GfxPorteurGroupHelperInfanterie | — | — | — | — | 1 |

- 命名规律：`Ghost_` 组都带 `AlwaysTeleportASAP`（4 个 ghost 专用）；`UniteTerrestre` 带 `AligneSurLeSol`；`Batiment` 带 `PlaqueSurLeSol`；`OmbreVolant` 只带 `CreeSoundSlot`。
- **共享红线**：`#18532` 的 373 条入边 = 本字段 1 + **372 个 `TGroupeCombatModuleDescriptor.GfxPorteurGhost`**；`#18536` 的 36 = 本字段 + **35 个 `TPositionModuleDescriptor.GfxDescriptorPorteur`（含 T-34 #34664 与 #47498）**；`#18537` 18 = 本字段 + 17 个 Position；`#18535` 4 = 本字段 + 2 个 Position + 1 个 `TUniteDescriptorBarycentre`。**原地改这些目标会波及单位**：只调全局槽要先 clone 目标，再把 #18529 字段指到 clone。
- `#18538` 是 **`TGfxDescriptorPorteurGroupHelper`**（全库仅 1 个，只有 `_ShortDatabaseName='GfxPorteurGroupHelperInfanterie'` 一个属性），**不是** TGfxDescriptorPorteur，不能套上面的 Bool。它的用途无文档、无单位引用，先别动。

### 3.2 4 个 GfxCercle* 圈（TGfxDescriptorPathZonePortee）

| 字段 | 目标 | 关键配置（完整见 T-ZP 深档） |
|---|---|---|
| `GfxCercleZoneVision` | #18539 | Color=(255,255,255,255)、**Width=360**、ZoneVision=True、ConsiderObstacles=True、NombrePointPrecision=25、MultiplicateurAlphaNoObstacle=0.35；VVD #18549；31 props |
| `GfxCercleCheminPorteeMax` | #18540 | Color=(255,66,0,255)、**Width=2160**、DirectionalBlipping=True、MultiplicateurWidthObstacle=1.1、NombrePointPrecision=15；无 RayTrace/ConsiderObstacles/ZoneVision；VVD #18553；31 props |
| `GfxCercleCheminPorteeMaxRaytrace` | #18541 | 同为橙色、**Width=1440**、**RayTrace=True**、ConsiderObstacles=True、DirectionalBlipping=True、AngleEnDegrePourFadeAlphaNoObstacle=5.0、MultiplicateurWidthObstacle=1.0；VVD #18554；33 props（4 圈最全） |
| `GfxCercleDispersion` | #18546 | Color=(255,255,117,255)、**Width=2160**、**ColorSmoke=(255,255,255,255)**、DirectionalBlipping=True、PlaqueSurLeSol=True；无 Consider/RayTrace/ZoneVision；**无 TempsMaxCroissance/Decroissance**；VVD #18558；30 props |

四圈都只有本对象 1 条入边；都共享 `#18548` handler、`#18550` Texture、`#18551` SizeMultiplierHelper、`#18552` TVisionCircle3Renderer。**它们只是样式，不是半径**；半径数值来自扫描器/武器（如 T-34 的 PorteeVision 260000 → ×7/520 = 3500 m，见 ZonePortee 档）。改样式 → clone 对应圈再改 Color/Width 等，然后把 #18529 的槽指过去；测试看 T-ZP-01..04 与 T-BUC-01。

### 3.3 2 条 GfxChemin* 路径（TGfxDescriptorPath）

- `GfxChemin` → **#18542**；`GfxCheminGhost` → **#18543**。各 15 props，全部填。
- 两者数据上除 `_ShortDatabaseName` 与 `ViewVariantDescriptor`（#18555 / #18556，**RenderLayerName 都是 `Calque_Chemins`**）外**逐字段相同**：Color=(66,120,107,50)、Width=200、ArrowLength=100、ArrowWidth=200、EndPathShapeMode=1、Material=TRAN[49] `Zoom34_Infanterie_Low`、Texture=#18550、VisibilityRange=TRAN[4] `JustAfterShadingScene`、PlaqueSurLeSol=True、AngularPrecision=20、VertexCountPerSection=3、SizeMultiplierHelper=#18551。
- 语义（来自 TGfxDescriptorPath 深档）：全局移动/命令路径与幽灵预览样式；哪个字段对应哪个显示时刻，需 T-GFXPATH-01 的换色 A/B 才能分清。改样式先 clone #18542/#18543（以及要动的 VVD/handler/texture/helper），再改 clone 并把本对象字段指过去。

### 3.4 GfxFumigene / GfxFumigeneEtiquette：两件不同的事

**`GfxFumigene` → #18544（TTimelyReceiverFactoryCarrier，1 prop：`DepictionTemplate=#18557`）→ #18557 TDepictionTemplate（3 props）：**

```text
#18544 TTimelyReceiverFactoryCarrier (无短名)
  DepictionTemplate → #18557 TDepictionTemplate
     DepictionAlternatives[0] → #18561 TDepictionDescriptor (SelectorId='high')
        MeshDescriptor → #18564 TResourceMultiMaterialMesh (UsefulnessMask=81920,
                         FileName='CommonData:/Assets/3D/Editor/FxBatiment.Ase2NdfBin')
        AdditionalMaterialTags → #18565 TAdditionalMaterialTags (0 props, 12,014 入边)
     Selector → #18562 TDebugDepictionSelector (0 props, 390 入边)
     Actions['fumigene'] → #18563 TSequencingActionHappening
        ActionDescriptor → #18566 TActionCall (_ShortDatabaseName='FxFumigeneWithParams')
           LocalVariables: #18567 Par_Fumigene_Color (float3)
                           #18568 Par_Fumigene_Alpha (float)
                           #18569 Par_Fumigene_KillSprayParticles (bool)
           Action = TRAN[54] 'MaterialVisionCircle'
```

- 整条链中除几个共享下游外入度都为 1；`#18544` 只被 `GfxFumigene` 这一字段引用。它是**烟幕的 3D 特效模板入口**（mesh 名是 `Editor/FxBatiment.Ase2NdfBin`，Actions 的 key 是 `fumigene`），不是 TSmokeModuleDescriptor 的烟幕玩法参数。

**`GfxFumigeneEtiquette` → #18545（TGfxDescriptorInfoPanelEtiquette3D，短名 `GfxDescriptorFumigeneText3D`；8 props）：**

- TextColor=(255,255,255,255)、BackgroundColor=(0,0,0,180)、TitleColor=(220,220,220,255)、TitleBackgroundColor=(96,96,96,128)、VisibilityRange=TRAN[4]、Layer=TRAN[50] `MaterialBezierLine_Vision`、GFxInstanceDirectRenderHandler=#18548。
- 没有 ObjectiveManager、没有 LineColor、**没有任何文字/字体/位置/时长**：它是 3D 面板浮字的**样式**。全类 25 个对象里它是唯一有 `_ShortDatabaseName` 的；24 个匿名预设没有名字。
- 改配色可直接改 #18545（只被本字段引用）；若烟幕上根本不出现浮字，可能在别的 3D label 场景用或未启用。

### 3.5 VisibilityRangeInfanterie（唯一的非 ObjectReference 字段）

- 类型 **TransTableReference**，唯一值 **`TRAN[47] ShootVideoModeDisabled`**；全库中 `TRAN[47]` 仅被这 1 处引用，位置在 TRAN 表 46=`MultiRenderTypeMaterialPack_Ghost` 与 48=`MultiRenderTypeMaterialPack_OnWater_Damage` 之间。
- 字段名字面是「步兵可见范围（VisibilityRange）」，**不是距离**。同名字段在别处（TGfxDescriptorPath / ZonePortee / InfoPanelEtiquette3D 等）都是 VisibilityRange 的渲染 pass 名（如 TRAN[4] `JustAfterShadingScene`、TRAN[58] `CommandZoneManagerProxy`）。所以它大概率是某个可见范围/渲染 pass 的名字（与「shoot video mode」有关的状态），但**未证实**。
- 改法：只能换成另一个已有的 TRAN 名（实验可用 `TRAN[4] JustAfterShadingScene` 或 `TRAN[58] CommandZoneManagerProxy`）；**不要写数值/距离，不要自造 TRAN**。想看「步兵实际视野/隐蔽范围数值」应去 `TScannerConfigurationDescriptor` / `TVisibilityModuleDescriptor` 等，不在本对象。

### 3.6 GfxPorteur_DistrictPointDeTir

- → **#18547** `TGfxDescriptorPorteur`（短名 `GfxPorteurDistrictPointDeTir`；2 props：`_ShortDatabaseName` + `CreeSoundSlot=True`）；只有本字段 1 条入边。
- 「District point de tir」（防区/区域射击点）的法文精确语义、何时用它，无文档、无其它数据引用，属于未知项。

## 4. 引用关系、可达性、共享

### 4.1 出边 / 入边

- 出：**18 ObjectReference + 1 TRAN**（=19 字段全填）。18 个目标 id **18530–18547 连续**；类别 = 上表分布（9+4+2+1+1+1+TRAN）。
- 入：**0**。全库 126,019 个对象、含嵌套 List/MapList/Map（连 Map 键）的 385,812 个 ObjectReference 值里没有指向 #18529 的；全库无 T_REFERENCE（type 9）。`top=True` + 0 入边 → 顶级根 / 全局单例。

### 4.2 可达性（只读 BFS）

- **T-34 #19914**：闭包 295 个对象（深度 11），不含 #18529。因为 0 入边，**任何**单位根（2,204 个 `TUniteAuSolDescriptor`、2,641 个 `TUniteDescriptor`）都到不了它。
- 交集仅 3 个下游共享节点：`#18536`（T-34 Position→#34664）、`#18562`（T-34 Halo→#34422→#47332→#59025→Selector）、`#18565`（T-34 ApparenceModel→#41578→#53658→#70657→AdditionalMaterialTags）。**这些是 T-34 自己另走的路，不经过 #18529**。
- **正向闭包**：#18529 沿 ObjectReference 可达 **41** 个对象，最大深度 5：本对象 1 + TGfxDescriptorPorteur 9 + TGfxDescriptorPathZonePortee 4 + TGfxDescriptorPath 2 + TViewVariantDescriptor 7 + TPinnableValue 3 + 其余 15 个各 1 类（TTimelyReceiverFactoryCarrier、TGfxDescriptorPorteurGroupHelper、TGfxDescriptorInfoPanelEtiquette3D、TDepictionTemplate、TDepictionDescriptor、TDebugDepictionSelector、TSequencingActionHappening、TActionCall、TResourceMultiMaterialMesh、TAdditionalMaterialTags、TGFxInstanceDirectRenderHandler、TResourceTexture、TPathAndArrowSizeMultiplierHelper、TVisionCircle3Renderer、THelperVisibility）；共 21 类，见 JSON `distribution.forward_closure_class_counts`。

### 4.3 共享下游（入度 = 全库 ObjectReference 总数）

| 对象 | 类 | 入度 | 主要来源 |
|---|---|---:|---|
| `#18532` | TGfxDescriptorPorteur | **373** | 372× `TGroupeCombatModuleDescriptor.GfxPorteurGhost` + 本对象 GfxPorteur_Ghost_UniteTerrestre |
| `#18536` | TGfxDescriptorPorteur | **36** | 35× `TPositionModuleDescriptor.GfxDescriptorPorteur` + 本对象 GfxPorteur_UniteTerrestre（含 T-34 #34664/#47498） |
| `#18537` | TGfxDescriptorPorteur | **18** | 17× TPositionModuleDescriptor + 本对象 |
| `#18535` | TGfxDescriptorPorteur | **4** | 2× TPositionModuleDescriptor + 1× TUniteDescriptorBarycentre + 本对象 |
| `#18548` | TGFxInstanceDirectRenderHandler | **47** | 25× InfoPanelEtiquette3D + 13× Path + 4× ZonePortee + 4× DebugLabel + 1× Texte |
| `#18550` | TResourceTexture | **15** | 11× Path（含这两条）+ 4× ZonePortee（4 圈） |
| `#18551` | TPathAndArrowSizeMultiplierHelper | **17** | 13× Path + 4× ZonePortee |
| `#18552` | TVisionCircle3Renderer | **4** | 4× ZonePortee（正是 4 圈） |
| `#18559` | THelperVisibility | **5** | PathAndArrowSizeMultiplierHelper、TWorldConstantes、TWorldInterface、TDynamicPathDrawerDescriptor、TPathGroupManager 各 1 |
| `#18562` | TDebugDepictionSelector | **390** | 390× TDepictionTemplate.Selector |
| `#18565` | TAdditionalMaterialTags | **12,014** | 12,014× TDepictionDescriptor.AdditionalMaterialTags（0 props 的空共享件） |

- 6 个 VVD（#18549/#18553/#18554/#18555/#18556/#18558，层名 `Calque_Chemins`）与 #18560（#18552 的 VVD）入度都为 1。
- 其余 14 个目标（#18530/#18531/#18533/#18534/#18538/#18539–#18547）入度都为 1（只此全局字段）；#18567–#18569 三个 TPinnableValue 入度 2。
- **改共享下游 = 改别处**：#18548 / #18550 / #18551 / #18552 / #18559 / #18562 / #18565 都在本对象链外还有大量使用者；要改必须先 clone。

## 5. EXE / RTTI 证据（只读，capstone + 字节扫描）

- 源：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 与先前深档引用的安装版 WarGame3.exe 相同）。VA = 文件偏移 + `0x400c00`。
- **RTTI**：`re_rtti.txt:6756–6757`：`.?AVTBaseUniteConstantes@IA@Eugen@@`（VA 0x01EA864C）与 `.?AV?$TSingleton@VTBaseUniteConstantes@IA@Eugen@@$0A@@Meta@Eugen@@`（VA 0x01EA8678）→ 它是一个 `TSingleton`（类单例）元类。未解完整继承链。
- **字段名块**：文件偏移 `0x15a3ea8–0x15a40a4`（VA `0x19a4aa8–0x19a4ca4`，`.rdata`）：`TBaseUniteConstantes` + 19 个字段名，**顺序 = NDF 属性 230–248**，逐字一致；下一串是 `fumee_noire`（别的类）。没有 EXE-only 字段。
- **字段注册函数**：VA `0xa79100–0xa792e3`（文件 `0x678500–0x6786e3`）。19 次 push 字段名 + int 偏移 `0x1c,0x20,…,0x64`（4 字节步长，19 个连续槽）→ 19 个字段名在 `.text` 里的 xref 各恰好 1 次，全在这个函数内（`0xa7910c…0xa792ce`）。`0x64+4 = 0x68` 是字段区尾部，对象内部其他字节未解释。
- **类注册/getter**：VA `0xa73520`（文件 `0x672920`）用 `[0x2035c60]` 做类元数据，push 类名 VA `0x19a4aa8`，建 `0xac` 字节的 class 对象；工厂 `0xa77d70` 为实例分配 `0xb0` 字节并 call `0xa6df90`；getter VA `0xa78a10` 调 `0xa73520` 后把字段注册函数 `0xa79100` 交给 `0x56d3c0`。
- **目标类构造器分派**（与 NDF 目标类完全吻合）：0x1c–0x38 的 8 个 Porteur 与 0x64 的 Porteur → `0xa6c900`；0x3c GroupHelper → `0x94de00`；0x40–0x48、0x60 ZonePortee → `0xa6c880`；0x4c–0x50 Path → `0xa6c800`；0x54 Fumigene → `0xa6ca00`；0x58 FumigeneEtiquette → `0xa6c780`；0x5c VisibilityRangeInfanterie → `0x72d530`（TransTable 构造器）。
- **字符串扫描**：`TBaseUniteConstantes` 全 EXE 只 3 次（字段名块 1 + RTTI 2）；所有目标短名（GfxPorteur… / GfxDescriptorFumigeneText3D 等）0 次；`GfxCercleZoneVision` 等只作为字段名（`GfxCercleZoneVision` 1 次、`GfxCercleCheminPorteeMax` 2 次含前缀、`GfxChemin` 2 次含前缀、`GfxCheminGhost` 1 次等）出现；`ShootVideoModeDisabled`、`VideoMode`、`Visibilite` 全 EXE 0 次。→ 引擎按类单例/字段偏移消费，不按对象短名查找（至少不是硬编码字符串）。

## 6. 怎么用 / 怎么改

1. **只读**：`python core/ndf_explore.py object 18529 --depth 2` 或 `refs 18529`；或看本档案 / JSON `all_instances`。无类名/短名，`ndf_explore` 按 id 找。`/unit` 从单位页不可达（`data/editor/project.json` 无它，`deep_clone.CLONE_CLASSES` 无它）。
2. **不要改 #18529 自身的值**——它没有可调值，只有 19 个指针（+ 1 个 TRAN 名）。要改视觉：clone 对应目标（连同要改的下游）→ 改 clone → 把 #18529 的字段指到 clone。只改本对象已经指向的、入度 1 的对象（如 #18539/#18542/#18545）的字段，是相对安全的「全局快速试色」；但共享下游（#18548/#18550/#18551/#18552 等）仍然不要原地改。
3. **先判断目标是否与单位共享**：改 `#18539/#18540/#18541/#18546/#18542/#18543/#18544/#18545/#18538/#18530/#18531/#18533/#18534/#18547` 只影响全局链；改 `#18532/#18535/#18536/#18537` 会同时改 372 个步兵组 / 位置模块 / Barycentre。要只改全局槽，打 clone 并重接 #18529 的字段。
4. **改什么 → 去哪里**：
   - 视野圈样式 → #18539；最大射程圈 → #18540 或 #18541；散布圈 → #18546（见 T-ZP-01..04、T-BUC-01）。
   - 全局移动路径 / 幽灵路径样式 → #18542 / #18543（见 T-GFXPATH-01）。
   - 烟幕 3D 外观 → #18544.DepictionTemplate（#18557）或 clone #18557 改 mesh/Actions；烟幕浮字样式 → #18545 的 Color32。
   - 载体：贴片（PlaqueSurLeSol）、贴地（AligneSurLeSol）、声音槽（CreeSoundSlot）、立即传送（AlwaysTeleportASAP）→ 在 #18530–#18537、#18547 的 clone 上改 Bool。
   - 步兵可见范围名 → `VisibilityRangeInfanterie` 的 TRAN（实验用 TRAN[4] / TRAN[58]）。
5. **对象引用写对类**：ObjectReference 是 `(id, class id)` 8 字节；改指针要带对目标类，各目标 class id：TGfxDescriptorPorteur=43、TGfxDescriptorPorteurGroupHelper=44、TGfxDescriptorPathZonePortee=45、TGfxDescriptorPath=46、TTimelyReceiverFactoryCarrier=47、TGfxDescriptorInfoPanelEtiquette3D=48。
6. **校验**：改完按 `docs/NDF_DATA_GRAMMAR.md` 的严格 schema（只能写类已声明属性；稀疏，不写 False）；实验只在 NDF 副本上做，由 lead 的统一测试通道执行（本子 Agent 不启动游戏、不改 NDF）。所有 tests 见 §9 与 JSON，均为 `not_run`。

## 7. 坑（改前必读，节选）

- **不是单位也不是模块**：没有 `ControllerName`/`InitStage`，不进任何 TUniteDescriptor 的 Modules，不参与战斗数值。旧 bigmek 目录给它 `zh_class='基准单位'`，别按字面当单位描述符或用它挂模块。
- **它是指针桶**：19 个字段全是引用（18 ObjectReference + 1 TRAN）；没有颜色、宽度、半径、贴图、文本。改数值必须进目标对象。
- **单例唯一性**：#18529 唯一、top=True、无名字、0 入边、RTTI `TSingleton`。不要把它 clone 一份指望被引擎采用（T-BUC-05）；不要改名。
- **共享目标**：#18532（373 入边）、#18536（36，含 T-34）、#18537（18）、#18535（4）是单位侧也在用的共享对象；原地改会波及 372 个组/35 个 Position 等。先 clone 目标再重接。
- **共享下游**：#18548（47）、#18550（15）、#18551（17）、#18552（4）、#18559（5）、#18562（390）、#18565（12,014，0 props）等不是本对象私有的；改它们会连带别处（InfoPanelEtiquette3D / Path / 单位 Depiction 等）。
- **`GfxChemin` 与 `GfxCheminGhost` 数据一样**：只差短名和 VVD（层名同为 Calque_Chemins）；不试试换色 A/B 分不出哪个管哪种显示。
- **`VisibilityRangeInfanterie` 不是视距**：是 TransTableReference，唯一值 `ShootVideoModeDisabled`，全库仅 1 次使用，EXE 无 `ShootVideoMode*` 字串。要改真实视野/隐蔽去扫描器/可见性模块。
- **`GfxFumigene` ≠ 烟幕玩法**：是 TTimelyReceiverFactoryCarrier → DepictionTemplate 的 3D 特效入口（mesh=FxBatiment.Ase2NdfBin，Actions['fumigene']→FxFumigeneWithParams，Action=TRAN[54] MaterialVisionCircle）；不是 TSmokeModuleDescriptor 的烟幕参数。
- **`GfxFumigeneEtiquette` ≠ 烟幕对象**：是 8 属性的 3D 浮字样式（无 ObjectiveManager/LineColor，无文字/字体/位置）；比 24 个匿名 InfoPanelEtiquette3D 预设少字段，只有它有短名 `GfxDescriptorFumigeneText3D`。
- **`GfxPorteur_GroupHelperInfanterie` 指向另一个类**：TGfxDescriptorPorteurGroupHelper 只有 `_ShortDatabaseName`；不能套 Porteur 的 Bool。
- **两个 Max 圈别弄反**：#18540 无 RayTrace/ConsiderObstacles、Width=2160、31 props；#18541 有 RayTrace/ConsiderObstacles、Width=1440、33 props。
- **`GfxCercleDispersion` 缺 TempsMax\***（4 圈里唯一），走类默认，别把缺省当 0；它是唯一有 ColorSmoke 的。
- **编辑器走不到**：`data/editor/project.json`、`core/deep_clone.py` 的 CLONE_CLASSES 都不含本类；从 T-34 或任何单位 BFS 0 命中；改它需按 id 做实验 NDF 或导入。
- **id 连续不等于语义顺序**：#18529 常量 → #18530–#18547 的 18 个目标 → #18548 handler 等是连续分配的一批对象；不要按 id 猜角色。
- **运行效果全未测**：status=needs_test；上述语义多为推断。

## 8. 典型样本链（把「全局桶」走到底）

- **圈链**：`#18529.GfxCercleZoneVision → #18539 (Color=白色/Width=360) → #18548 handler + #18550 Texture + #18551 helper + #18552 renderer (#18559 helperVisibility + #18560 VVD) + #18549 VVD (Calque_Chemins)`。4 圈的 4 个 VVD 各自独立但同层名。
- **路径链**：`#18529.GfxChemin → #18542 → #18548/#18550/#18551/#18555`（#18543 同，VVD #18556）。
- **烟幕链**：`#18529.GfxFumigene → #18544 → #18557 → #18561 → #18564` + `#18562` + `#18563 → #18566 → #18567–#18569`（FxFumigeneWithParams → MaterialVisionCircle）；`#18529.GfxFumigeneEtiquette → #18545 → #18548`。
- **Porteur 链**：`#18529.GfxPorteur_UniteTerrestre → #18536 ← #34664/#47498 (T-34 Position)`，以及 `…UniteTerrestreGhost → #18532 ← 372× GroupeCombat.GfxPorteurGhost`。

## 9. 实验规格（全部 `not_run`，由 lead 统一测试通道执行）

| id | 内容 | 判读 |
|---|---|---|
| `T-BUC-01` | 交换 `GfxCercleZoneVision` 与 `GfxCercleCheminPorteeMax` 的指针（#18540 ↔ #18539），进遭遇战看视野圈与最大射程圈的白色 360 细圈 / 橙色 2160 粗圈是否互换；可再交换 RayTrace 圈与散布圈。 | 互换 = 字段→圈绑定成立；不变 = 显示不读这两个槽或另有缓存。可配 T-ZP-01。 |
| `T-BUC-02` | clone #18532 → P（加 `PlaqueSurLeSol=True`，或删 `AlwaysTeleportASAP`），`#18529.GfxPorteur_Ghost_UniteTerrestre→P`；clone #18536 → Q（加 Plaque），`#18529.GfxPorteur_UniteTerrestre→Q`；遇战看地面步兵幽灵预览与普通地面车辆选择/移动预览有没有新增贴片/音效/传送；372 个 GroupeCombat 仍用原 #18532 作对照。 | 有变化 = #18529 的 Porteur 槽是独立全局布局通路；无变化 = 只作引擎内部 fallback 或幽灵载体只由模块字段决定。 |
| `T-BUC-03` | 把 `#18529.VisibilityRangeInfanterie` 从 TRAN[47] 改为 TRAN[4]（可再试 TRAN[58]），遇战看步兵可见性/淡出/渲染层在正常与开火镜头下的差异。 | 随 TRAN 变 = 是步兵可见范围/渲染 pass 名；不变 = 旧字段或别处未用。它不是视野距离。 |
| `T-BUC-04` | A）clone #18545 改 5 个颜色（如 TextColor 洋红、BackgroundColor 绿）→ `GfxFumigeneEtiquette`；B）clone #18544 把 DepictionTemplate 改指 #111212（Smoke_Fumi152/155mm 共用模板）或 #111225 → `GfxFumigene`。遇战用烟幕载具/迫击炮放烟，看 3D 烟云与浮字是否变。 | 浮字变色 = #18545 是烟幕标签样式；烟云变 = #18544/#18557 模板是烟幕外观；不出现则可能属别的 3D label / 未启用场景。 |
| `T-BUC-05` | 克隆 #18529 成第二个 top=True 的 TBaseUniteConstantes（只让新对象的 GfxChemin 指向洋红路径 clone），读档看重复单例报错还是哪个生效；可选反向删 #18529（若 lead 允许风险）。 | 只取原件 = 改原件才有效；报错 = 唯一性校验；第二个生效 = 可做影子覆盖（仍非单位级）。 |

## 10. 不确定项（完整见 JSON `open_questions`）

- 19 个槽的真实消费者/触发与是否都生效（0 入边；RTTI `TSingleton` 但未反汇编字段读取；全部靠测试/逆向）。
- 引擎选择 #18529 的规则：类单例？唯一 top 对象？加载顺序？添加第二个/删除它会怎样？
- `VisibilityRangeInfanterie=TRAN[47] ShootVideoModeDisabled` 的含义：哪种「shoot video mode」？render pass 还是其它？EXE 无此字串可用。
- `GfxPorteur_*` 全局槽与单位字段（Position.GfxDescriptorPorteur、GroupeCombat.GfxPorteur/Ghost）的分工：默认/fallback 还是别的对象用？T-BUC-02 才能初步分辨。
- `#18532` 被 372 个 GroupeCombat 共享的原因及全局槽改 clone 后这些组是否仍用原 #18532。
- `GfxPorteur_GroupHelperInfanterie`（只有短名的类）的意义/消费者；`GfxPorteur_DistrictPointDeTir` 的 District 语义/触发。
- `GfxFumigene` 模板 mesh 为什么是 `FxBatiment.Ase2NdfBin`、Action `MaterialVisionCircle` 做什么、是否就是实际烟幕外观。
- `GfxFumigeneEtiquette` 何时出现、是否真有 3D 浮字（无 ObjectiveManager/LineColor、短名 EXE 0 次）。
- 4 圈 Width/半径单位与四个槽是否都真正被本版本消费（T-ZP-01..04）；`GfxChemin` vs `GfxCheminGhost` 的实际时刻；VVD 层名相同是否真的可见差别。
- 改错目标类/缺字段时的失败模式（校验报错、加载崩、静默回退）没有样本；修改器是否校验 class id 未知。
- 与 TAllUnits #18632 / TWorldInterface #115030 等其它 0 入边 top-level 根是否有加载/枚举顺序耦合；EXE 是否另有 NDF 名/表达式引用（未查脚本层）。

## 11. 来源与检索记录

- `docs/modules/DEEP_PLAN.md` §2
- `data/reports/schema_reference.json:3442` 起 → `TBaseUniteConstantes`（objects=1、19 props、fill=1.0）；`data/reports/schema_classes.json:25`；`docs/UNIT_SCHEMA.md:510`
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）本轮只读全量重算
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读扫描 + capstone 5.0.7 反汇编
- `archive/shelved/reverse_engineering/re_rtti.txt:6756–6757`
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_SCHEMA.md:510`；`docs/UNIT_EDITOR.md`
- `docs/modules/deep/TGfxDescriptorPorteur.json` / `.md`（batch20）
- `docs/modules/deep/TGfxDescriptorPath.json` / `.md`（batch20）
- `docs/modules/deep/TGfxDescriptorPathZonePortee.json` / `.md`（batch26）
- `docs/modules/deep/TGfxDescriptorInfoPanelEtiquette3D.json` / `.md`
- `docs/modules/deep/TTimelyReceiverFactoryCarrier.json` / `.md`
- `docs/modules/deep/TResourceTexture.json` / `.md`（batch30）；`TViewVariantDescriptor.json` / `.md`；`TAllUnits.json`（batch31，未提本类）
- `docs/modules/03-visual.md:87`（以 TTimelyReceiverFactoryCarrier 角度提 GfxFumigene 1 条边）；`docs/modules/00-overview.md`、`docs/UNIT_AUTHORING_GUIDE.md`（查过；无本类专条）
- `archive/shelved/bigmek_data/schema/component_audit.json`（count=1，sample_ids=[18529]，prop_count=19，documented_props=0，zh_class='基准单位'）；`archive/shelved/bigmek_data/schema/class_schema_all.json`；`data/reports/missing_props.txt`
- 查过无本类：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` 及同目录 *.md；`archive/research/rd_mod-src/development/docs/*.md` 与 README（关键词 TBaseUniteConstantes / BaseUniteConstantes / GfxChemin / GfxCercle / GfxPorteur / GfxFumigene / GfxPorteur… / VisibilityRangeInfanterie / ShootVideoModeDisabled；只命中无关的 PorteeMax 武器射程文档）
- `web_search` 2026-12-22 三组查询（TBaseUniteConstantes Wargame Red Dragon；GfxCercleZoneVision OR GfxCheminGhost；NDF GfxPorteur GfxFumigene modding）无直接技术命中；只找到 moddingSuite / Steam 泛泛 mod 讨论（https://github.com/is-consulting/moddingSuite 、https://steamcommunity.com/app/251060/discussions/0/4516523369474627409 ）
- `core/deep_clone.py` `CLONE_CLASSES`、`core/ndf_explore.py`、`data/editor/project.json`（确认编辑器/克隆路径不含本类）
