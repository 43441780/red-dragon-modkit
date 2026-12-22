# TWorldConstantes — 世界常量（全局世界视觉常量单例）

> 深档 · `deep-worldconstantes` · 2026-12-22 · status **needs_test** · confidence **确定**（结构/引用/EXE 读点为确定事实；画面行为未实测）
> 机器可读版：[TWorldConstantes.json](../../../data/modules/deep/TWorldConstantes.json)

## 0. 一句话

**TWorldConstantes 是全局 3D 调试浮字与 helper 可见性上下文的“根指针桶”**：全库唯一实例 `#115029`，5 个 ObjectReference —— 4 个 `GfxText*` 各指向一条 3D 调试浮字描述符，`HelperVisibility` 指向 5 家共享的 `THelperVisibility #18559`。它没有数值、文字、样式，不是单位模块；没有任何 NDF 对象指向它，引擎通过 `TSingleton<TWorldConstantes>` 的全局指针 `[0x2036854]` 取用。

---

## 1. 是什么 / 不是什么

| 项 | 值 |
|---|---|
| class / class_index | `TWorldConstantes` / **296** |
| 实例 | **1**：`#115029`（top=True，object chunk offset 17382449，记录 108 B，下个对象 #115030 从 17382557 起） |
| 声明属性 | **5**（pid 1634–1638：`HelperVisibility`、`GfxTextDebugIA`、`GfxTextStun`、`GfxTextCritic`、`GfxTextAdjustedArtilleryShot`），5/5 填充 |
| 类型 | 5/5 `ObjectReference`（`0x09 0xBBBBBBBB` + id + class id）；**0 个 import、0 个标量、0 个 List/Map** |
| 入边 / 出边 | **0 / 5**；反向闭包 = 1（只有自身）；正向闭包 = **27** 个对象 |
| EXPR 导出 | `$/GFX/Everything/World_Constante` |
| 引擎入口 | `TSingleton<TWorldConstantes>`，构造器把 this 写进 `[0x2036854]`；registry 0xBB9530；工厂 0xBB3F30 / 构造 0xBB7620 |
| 单位可达 | 否：T-34 #19914 的 295 对象闭包 ∩ 27 = **0**；`data/editor/project.json` 0 命中 |
| 形态 | 不是模块、不是渲染器、不是可调数值表——是**全局指针表** |

### 不是什么（易混项）

- **不是单位模块**：没有 ControllerName / InitStage / Modules 槽；不在 `/unit` 的 T-34 页链上，`core/deep_clone.py` 的 `CLONE_CLASSES` 也不含它。
- **`GfxText*` 不是文字**：虽叫 GfxText，但四个字段都是 `ObjectReference → TGfxDescriptorDebugLabel`；整条链没有文字、localisation hash、触发条件。“AdjustedArtilleryShot / Critic / DebugIA / Stun”只是字段名推断。
- **不含 `VisibilityRangeInfanterie`**：那是 [TBaseUniteConstantes #18529](TBaseUniteConstantes.md) 的第 17 个字段（pid 246），`IMPR[47] = $/GFX/Visibility/AllRanges/Zoom34_Infanterie_Low`。`TWorldConstantes` 只有 5 个字段（schema 与 NDF 一致）。
- **不含 `UnitStealthBonus`**：那是 `TVisibilityModuleDescriptor` 的 `+0x18` 字段（注册函数 0xBB9500、工厂 0xBB3E80）。`TWorldConstantes` 的注册函数 0xBB9530 只注册 `+0x1c..+0x2c` 五个；构造器也只清零这五个偏移。详见 §8.4。
- **不是 TWorldInterface / TFeedback 体系**：`TWorldInterface #115030` 的 `FeedbackTextManager` 是 5 条屏幕反馈浮字（`TFeedbackLabelDescriptor`），与本类的 4 条世界 3D 调试浮字不同入口；两个根的闭包只共享 `#18548` 和 `#18559`。

---

## 2. NDF 结构与 5 个字段（顺序=EXE 偏移）

NDF 属性顺序与 EXE 字段偏移一致（schema 按字母排序，不要被它带偏）：

| # | 字段 | pid | EXE 偏移 | 值（id, class_id） | 目标类 | 目标短名 / 备注 |
|---|---|---|---|---|---|---|
| 1 | `HelperVisibility` | 1634 | `+0x1c` | (18559, 54) | `THelperVisibility` | 共享的可见性上下文（5 入边） |
| 2 | `GfxTextDebugIA` | 1635 | `+0x20` | (113495, 241) | `TGfxDescriptorDebugLabel` | `GfxDescriptorDebugLabel`（与类同名） |
| 3 | `GfxTextStun` | 1636 | `+0x24` | (113499, 241) | `TGfxDescriptorDebugLabel` | `GfxDescriptorStunLabel` |
| 4 | `GfxTextCritic` | 1637 | `+0x28` | (113485, 241) | `TGfxDescriptorDebugLabel` | `GfxDescriptorCriticLabel` |
| 5 | `GfxTextAdjustedArtilleryShot` | 1638 | `+0x2c` | (113479, 241) | `TGfxDescriptorDebugLabel` | `GfxDescriptorAdjustedArtilleryShotLabel` |

记录头/尾（原样字节，可当 object_record_hex 复现）：

```
28 01 00 00 62 06 00 00 09 00 00 00 bb bb bb bb 7f 48 00 00 36 00 00 00 63 06 00 00 09 00 00 00
... (5 个字段均为 09 00 00 00 bb bb bb bb <id> <classid>)
66 06 00 00 09 00 00 00 bb bb bb bb 47 bb 01 00 f1 00 00 00 ab ab ab ab
```

- `28 01 00 00` = class 296；`62 06 00 00` = pid 1634；`09 00 00 00 bb bb bb bb` = ObjectReference；`7f 48 00 00` = 18559；`36 00 00 00` = class 54。
- 只有 `ab ab ab ab` 是记录结束符；对象后直接是 #115030。
- **没有 `0x09 0xAAAAAAAA` 形式的 import**：本类 5/5 是 OREF。`n.trans` 的 5 个数全不被本类使用。

### 原子层级列表（schema）

`data/reports/schema_reference.json → TWorldConstantes`：objects=1；5 条 prop 全 `type=ObjectReference`、`used=total=1`、`fill=1.0`。`data/schema/unit_schema/class_schema_all.json` 的 `TWorldConstantes.objects=1, property_count=5` 一致；`docs/UNIT_SCHEMA.md:587` 同为 1/5。

---

## 3. 实例分布、跨构建与邻域

- 全库 126,019 对象 / 375 类 / 602,046 次属性使用 / 385,812 条 ObjectReference 边（含 List/MapList/Map 的键与值）。top 对象 30,258 个；入度 0 对象 5,448 个。
- `TWorldConstantes` 单实例 #115029，top=True 且入度 0（很多 top 对象有入边，top≠根；in-degree 0 也≠无消费者）。
- instance-count 排名：**232/375（144 个单实例类并列）**；无 ClassNameForDebug、无 `_ShortDatabaseName`，只能按类/ID 定位。
- 邻域（全局 UI/视觉常量簇）：`#115028 TResourceMultiMaterialMesh` → **`#115029 TWorldConstantes`** → `#115030 TWorldInterface` → `#115031 TVisibilityRangeContainer`（top=False）→ `#115032 TPathDrawingManager` → `#115033 TFeedbackTextManager` → `#115034/#115035 TCurrent*FeedbackManager` → `#115036 TScriptZoneManagerDescriptor` → `#115037 TGfxDescriptorUnderCursor` → `#115038 TGfxDescriptorTexte` → `#115039 TDynamicPathDrawerDescriptor`（top=False）→ … → `#115102 TPathGroupManager`。

### 跨构建（5 个 `_ndfL_*.orig`，全部同结构）

| build | class | 实例 id | 字段数 | HelperVisibility 目标 | 4 个 label 目标 id（Adjusted/Critic/DebugIA/Stun） |
|---|---|---|---|---|---|
| 48574 | 296 | 104436 | 5 | 16480 | 102869 / 102875 / 102885 / 102889 |
| 58710 | 296 | 109508 | 5 | 17419 | 107959 / 107965 / 107975 / 107979 |
| 116084 | 296 | 109711 | 5 | 17620 | 108162 / 108168 / 108178 / 108182 |
| 130278 | 296 | 115029 | 5 | 18559 | 113479 / 113485 / 113495 / 113499 |
| 131544 | 296 | 115029 | 5 | 18559 | 113479 / 113485 / 113495 / 113499 |

- class_id **296 稳定**，5 个属性名与顺序稳定；对象 id 与目标 id 会顺移（**不要硬编码 #115029**）。
- IMPR slot 0 / 3 / 53 在 5 个构建中都解析为 `/M3D/Scene/DefaultWorld`、`/M3D/Scene/CameraPrincipale`、`/GFX/Visibility/AllRanges`。
- 同批复核：`TBaseUniteConstantes #18529.VisibilityRangeInfanterie` 在 5 个构建都是 raw 47 → `$/GFX/Visibility/AllRanges/Zoom34_Infanterie_Low`；`n.trans[47]` 在五个构建都是 `ShootVideoModeDisabled`（旧名诱饵跨构建一致）。

---

## 4. 引用图与可达性

### 4.1 出边 / 正向闭包

- 5 条出边，只有两类目标：`TGfxDescriptorDebugLabel` ×4、`THelperVisibility` ×1。
- 正向闭包（含自身；沿所有 OREF，含 `#113489.Transformations` 的 List 项）：**27 对象 / 34 条边**；深度直方图 `{0:1, 1:5, 2:5, 3:11, 4:5}`，最大深度 4；其中 15 个 top=True。
- 类直方图（27 个）：`TWorldConstantes` 1、`THelperVisibility` 1、`TGfxDescriptorDebugLabel` 4、`TDebugLabelDescriptor` 4、`TGFxInstanceDirectRenderHandler` 1、`TTextStyle` 2、`TParagraphStyle` 1、`TUIResourceTexture` 4、`TModernWarfareLabelTransformation` 3、`TLabelTransformationComposition` 1、`TLabelTransformVerticalFollowView` 1、`TLabelTransformFakePerspective` 1、`TLabelTransformPostTranslate` 1、`TLabelTransformPreTranslate` 1、`TLabelTransformScaleAsInterface` 1。
- 分支闭包大小（含分支根）：Adjusted **7**、Critic **7**、Stun **7**、DebugIA **12**（唯一走 5 项 `TLabelTransformationComposition` 的分支）。

### 4.2 ASCII 结构图

```
TWorldConstantes #115029 (top=True, 入边 0, 5 属性)
├─ HelperVisibility → #18559 THelperVisibility (top=True, 3 属性, 入度 5)
│    ├─ World      [IMPR 0]  → $/M3D/Scene/DefaultWorld       → scene #142 TWorld3D
│    ├─ Camera     [IMPR 3]  → $/M3D/Scene/CameraPrincipale   → scene #1 TCameraWithMover
│    └─ RangeList  [IMPR 53] → $/GFX/Visibility/AllRanges      → visibility #0 TVisibilityRangeContainer (56 项)
├─ GfxTextAdjustedArtilleryShot → #113479 TGfxDescriptorDebugLabel "GfxDescriptorAdjustedArtilleryShotLabel"
│    ├─ VisibilityRange [IMPR 4] → $/GFX/Visibility/AllRanges/Zoom1234 → visibility #15
│    ├─ GFxInstanceDirectRenderHandler → #18548 (共享, 47 入边)
│    └─ DebugLabelDescriptor → #113480 TDebugLabelDescriptor → TextStyle #113481 黑19 / #113482 / #113483 / ...
├─ GfxTextCritic → #113485 TGfxDescriptorDebugLabel "GfxDescriptorCriticLabel"
│    ├─ VisibilityRange [IMPR 195] → $/GFX/Visibility/AllRanges/Zoom34 → visibility #12
│    └─ DebugLabelDescriptor → #113486 TDebugLabelDescriptor → TextStyle #113487 蓝19 / Paragraph #113482 / #113488 /…
├─ GfxTextDebugIA → #113495 TGfxDescriptorDebugLabel "GfxDescriptorDebugLabel"
│    ├─ VisibilityRange [IMPR 4] → $/GFX/Visibility/AllRanges/Zoom1234 → visibility #15
│    └─ DebugLabelDescriptor → #113496 TDebugLabelDescriptor → LabelReferentiel #113489
│         └─ TLabelTransformationComposition.Transformations[5] → #113490/#113491/#113492/#113493/#113494
└─ GfxTextStun → #113499 TGfxDescriptorDebugLabel "GfxDescriptorStunLabel"
     ├─ VisibilityRange [IMPR 195] → $/GFX/Visibility/AllRanges/Zoom34 → visibility #12
     └─ DebugLabelDescriptor → #113500 TDebugLabelDescriptor → TextStyle #113487 / #113482 / #113501 / ...
```

### 4.3 入边与命名登记

- **ObjectReference 入边 0**：126,019 对象、385,812 条边（含 List/Map 键值）递归扫描，无任何对象指向 #115029；反向闭包 = {#115029}。
- **IMPR 入边 0**：全 VFS 12,093 个 `.ndfbin`，2,109 个有非空 IMPR、9,984 个 IMPR size=0；无任何 path 含 `World_Constante`（详见 §4.6）。
- **唯一名字登记**：EXPR 共 15,874 条绑定，`$/GFX/Everything/World_Constante → #115029`。
- **引擎入口**：`TSingleton<TWorldConstantes>` + 全局 `[0x2036854]`；EXE 构造器/工厂/字段注册见 §8。这不是 OREF 入边，是类单例机制。

### 4.4 可达性

- `Unit_T34_85M #19914` 闭包 295（含自身）∩ 27 = **0**；全库无 `TUnite*` 类可达它（任何单位页都看不到）。
- `TWorldInterface #115030` 闭包 **18,365**（含自身）∩ 27 = **{ #18548, #18559 }** 两个共享对象；不含 4 个 `TGfxDescriptorDebugLabel`、4 个 `TDebugLabelDescriptor` 或 4 条标签链的样式/变换对象。
- `data/editor/project.json` 对 115029 / WorldConstantes / GfxText / HelperVisibility 全 0 命中；`core/deep_clone.py` 的 `CLONE_CLASSES`（13 个模块类）不含它。

### 4.5 共享下游（改之前先看）

| 对象 | 类 | 入度 | 来源 |
|---|---|---|---|
| #18548 | TGFxInstanceDirectRenderHandler | **47** | 5 个来源类：TGfxDescriptorInfoPanelEtiquette3D 25、TGfxDescriptorPath 13、TGfxDescriptorPathZonePortee 4、TGfxDescriptorDebugLabel 4（含本类四条）、TGfxDescriptorTexte 1 |
| #18559 | THelperVisibility | **5** | #18551、#115029、#115030、#115039、#115102；#18551 再覆盖 13 Path + 4 ZonePortee |
| #113482 | TParagraphStyle | **4** | 4 个 TDebugLabelDescriptor（全部） |
| #113487 | TTextStyle | **3** | Critic / DebugIA / Stun（蓝色 19）；Adjusted 用独享的 #113481（黑 19） |
| #113494 | TLabelTransformScaleAsInterface | **3** | DebugIA #113489 + 城市 #113590 + 山 #113602 |
| #113481 | TTextStyle | 1 | 只给 Adjusted（黑色 19） |

> 共享件关系来自全库入度；另有 `TParagraphStyle #113482` 等上游更多（见各自深档）。**只 clone 顶层描述符不改共享件**会让新描述符继续指向原共享样式。

### 4.6 跨文件 import（全 VFS 扫描）

| path | 结果 |
|---|---|
| `$/GFX/Everything/World_Constante` | **0 条 import**（任何其它 .ndfbin 都不按路径引用本单例） |
| `$/GFX/Everything/HelperVisibility` | 2 个文件：`pc/ndf/patchable/gfx/debug.ndfbin`（TPathAndArrowSizeMultiplierHelper #2.HelperVisibility，1 条，TPathAndArrowSizeMultiplierHelper 的 LineSizeMultiplierParam=(0.3,7,16000)）；`pc/ndf/patchable/ia/launcher.ndfbin`（**11** 个 TLauncherItemVisibility.Visibility） |

> 这些 import 指向的是 **#18559 THelperVisibility**，不是 #115029。不要误读为“TWorldConstantes 被别的文件引用”。

---

## 5. 四条调试浮字链（下游一眼看懂）

每个 `TGfxDescriptorDebugLabel` 有 4 个字段：`VisibilityRange`(import)、`_ShortDatabaseName`、`GFxInstanceDirectRenderHandler`（都 → #18548）、`DebugLabelDescriptor`（→ TDebugLabelDescriptor）。后者 10 字段共同点：`ParagraphStyle→#113482`、`DefaultColor=(128,128,128,128)`、`DefaultLineColor=(255,255,255,255)`、`Margins=(5.0,3.0)`、`UI3DLayer import 61→$/UserInterface/UI3DLayer_Wargame`、`TextureDrawer import 193→$/UserInterface/UITextureDrawer_ColorMultiply`、`Typeface import 194→$/M3D/Typefaces/Typeface3D_Default`。

| 入口字段 | Descriptor / 短名 | TDebugLabelDescriptor | TextStyle | TextureBG | 锚点/参考系 | VisibilityRange |
|---|---|---|---|---|---|---|
| `GfxTextAdjustedArtilleryShot` | #113479 / `GfxDescriptorAdjustedArtilleryShotLabel` | #113480 | **#113481**（黑 19，独享） | #113483 `Texture_Label_BG_AdjustedArtilleryShot.PNG` | #113478 `TModernWarfareLabelTransformation`：PreTranslate (0,-50,0)、**PostTranslate z=200** | import 4 → `Zoom1234` |
| `GfxTextCritic` | #113485 / `GfxDescriptorCriticLabel` | #113486 | #113487（蓝 19，共享） | #113488 `Texture_Label_BG_Critic.PNG` | #113484 `TModernWarfareLabelTransformation`：PreTranslate (0,-50,0)、**PostTranslate z=800** | import 195 → `Zoom34` |
| `GfxTextDebugIA` | #113495 / `GfxDescriptorDebugLabel` | #113496 | #113487（蓝 19，共享） | #113497 `positive_warning_bg.png` | #113489 `TLabelTransformationComposition`，5 项（见下） | import 4 → `Zoom1234` |
| `GfxTextStun` | #113499 / `GfxDescriptorStunLabel` | #113500 | #113487（蓝 19，共享） | #113501 `Texture_Label_BG_Stun.png` | #113498 `TModernWarfareLabelTransformation`：PreTranslate (0,-50,0)、**PostTranslate z=200** | import 195 → `Zoom34` |

- 三个 `TModernWarfareLabelTransformation` 的其余字段同值：`ScalePerAltitudeConstReso=1.5`、`ConstnessFactor=0.5`、`Camera` import 3、`Scene2D` import 192；`#113478/113484/113498` 的 `_ShortDatabaseName` 分别是 `AdjustedArtilleryShotLabelReferentiel` / `CriticLabelReferentiel` / `StunLabelReferentiel`。
- `#113489`（`DebugLabelReferentiel`）的 `Transformations` 顺序（index → id / 类）：
  0. #113490 `TLabelTransformVerticalFollowView`
  1. #113491 `TLabelTransformFakePerspective`（Camera import3、Scene2D import192、ScalePerAltitudeConstReso 1.5、ConstnessFactor 0.5）
  2. #113492 `TLabelTransformPostTranslate`（Translation=(0,0,1000)）
  3. #113493 `TLabelTransformPreTranslate`（Translation=(0,-50,0)）
  4. #113494 `TLabelTransformScaleAsInterface`（0 字段）
- 注意 `#113495` 的短名是 `GfxDescriptorDebugLabel`，与类名同名，不要按名字搜。
- 四条 label descriptor 都 top=True、入度 1；四个 TDebugLabelDescriptor top=False、入度 1。
- 旧深档中以 `TRAN[...]` 写的 `VisibilityRange`（4/195）、`UI3DLayer`（61）、`TextureDrawer`（193）、`Typeface`（194）、`#18548.Scene`（1）都是 `n.trans` 名误读；真实 IMPR 见 §7。

### 5.1 每条链的极简样本（从字段到画什么）

- **AdjustedArtilleryShot**：`#115029.GfxTextAdjustedArtilleryShot → #113479（VisibilityRange import4→Zoom1234）→ #113480 → TextStyle #113481 黑19 / ParagraphStyle #113482（VerticalAlignment=2） / LabelReferentiel #113478（Pre (0,-50,0), Post z=200） / TextureBG #113483`。整条分支闭包 7。
- **Critic**：`#115029.GfxTextCritic → #113485（import195→Zoom34）→ #113486 → TextStyle #113487 蓝19 / LabelReferentiel #113484（Post z=800） / TextureBG #113488`。分支 7。
- **Stun**：`#115029.GfxTextStun → #113499（import195→Zoom34）→ #113500 → TextStyle #113487 / LabelReferentiel #113498（Post z=200） / TextureBG #113501`。分支 7。
- **DebugIA**：`#115029.GfxTextDebugIA → #113495（import4→Zoom1234）→ #113496 → TextStyle #113487 / LabelReferentiel #113489（5 段 composition，Post z=1000） / TextureBG #113497`。分支 12。

> 这些只是“数据长什么样”。4 条各自何时出现不在 NDF 里：`GfxText*` 名字是唯一线索，且目前只有 `GfxTextAdjustedArtilleryShot` 有原生直接 xref。

---

## 6. HelperVisibility：共享的可见性上下文

`#115029.HelperVisibility`（+0x1c，pid 1634）→ **#18559 THelperVisibility**（class 54，top=True，3 字段，入度 5，反向闭包 33 对象/18 类，无 ClassNameForDebug / _ShortDatabaseName）。

| 字段 | raw | 旧 `n.trans` 名（诱饵，勿信） | IMPR 路径 | 解析目标 |
|---|---|---|---|---|
| `World` | 0 | `$` | `$/M3D/Scene/DefaultWorld` | scene.ndfbin #142 `TWorld3D` |
| `Camera` | 3 | `DefaultWorld` | `$/M3D/Scene/CameraPrincipale` | scene.ndfbin #1 `TCameraWithMover` |
| `RangeList` | 53 | `UILayer_3D_Label` | `$/GFX/Visibility/AllRanges` | visibility.ndfbin #0 `TVisibilityRangeContainer`（ItemList 56 个 `TVisibilityRange`） |

- **唯一已定位的运行时读点**在 TWorldConstantes 的标签路径：函数 `0xA98E00` 的 `0xA98E54 mov eax,[0x2036854]` → `0xA98E5E mov ecx,[eax+0x1c]` → `0xA98E61 call 0x71D190`。`0x71D190` 取 helper `+0x2c` 缓存（THelperVisibility 的 Camera 派生缓存）并转 `0x5A3860`（`0x5A77B0` 做 4×4 投影/齐次）；`0x5A3860` 做四个边界比较返回 bool。false → `0xA99370(tag=0x17)`，true → `0xBB6430`。
- `0x71D190` 在 `re_xrefs.pkl` 中只有 `0xA98E61` 一个 caller；`0xA98E00` 的唯一 caller 是 `0xA7C327`（函数所属类未由符号证明）。
- `#18559` 的 5 个直接消费者：`#18551 TPathAndArrowSizeMultiplierHelper`、`#115029 TWorldConstantes`、`#115030 TWorldInterface`、`#115039 TDynamicPathDrawerDescriptor`、`#115102 TPathGroupManager`。**不要就地改 #18559**；要只影响本类，clone #18559→hv1，只重接 `#115029.HelperVisibility`。
- `TVisibilityRange` 的可见性名字语义：[TVisibilityRangeContainer 深档](TVisibilityRangeContainer.md) 认为名字是“缩放档位集合”的线索（vfx_bank 有 `'3_4'`, `'1_2_3_4'` 等对应串）。本链相关两档：`Zoom34` = visibility #12（`AltitudeMax=420000`）；`Zoom1234` = visibility #15（`AltitudeMax=15000000`）。**AltitudeMax 单位/阈值含义未实测**；不要把 `Zoom34` 当成“视野 34 km”。
- 另：`$/GFX/Visibility/AllRanges` 的 56 项列表由 visibility.ndfbin #0 的 `TVisibilityRangeContainer.ItemList` 给出；`everything` 里同类的 `TVisibilityRangeContainer #115031` 只被 `TWorldInterface.VisibilityRangeZooms` 引用（4 项：Zoom1..4，经 IMPR 槽 198/274/275/276），不是本链的 RangeList。

---

## 7. 闭包里的 IMPR 解析（旧 TRAN 名全部作废）

**规则**：`0x09` 后的第二 word 若为 `0xAAAAAAAA` 则是 import（4 字节 slot），不是 TRAN 下标。`n.trans[slot]` 只是恰好同下标的字符串，绝大多数语义不符。解析法：`off,size=n.section('IMPR')`；node = 3×u32 `(token, slot, childCount)`，子偏移相对 node+12；`slot != 0xffffffff` 时 `imp[slot] = '/'.join(path)`（token 查 `n.trans` 只用于拼路径）。

- TWorldConstantes 自身 5 字段：**0 个 import**。
- 正向闭包 27 对象里：**33 个 import 字段 / 11 个 slot**：

| slot | 真 IMPR 路径 | 闭包内使用 | 旧 n.trans 名（decoy） |
|---|---|---|---|
| 0 | `$/M3D/Scene/DefaultWorld` | THelperVisibility #18559.World | `$` |
| 1 | `$/M3D/Scene/JustAfterShadingScene` | TGFxInstanceDirectRenderHandler #18548.Scene | `M3D` |
| 3 | `$/M3D/Scene/CameraPrincipale` | #18559.Camera + 3×TModernWarfareLabelTransformation.Camera + #113490.Camera + #113491.Camera（6） | `DefaultWorld` |
| 4 | `$/GFX/Visibility/AllRanges/Zoom1234` | #113479.VisibilityRange、#113495.VisibilityRange | `JustAfterShadingScene` |
| 53 | `$/GFX/Visibility/AllRanges` | #18559.RangeList | `UILayer_3D_Label` |
| 61 | `$/UserInterface/UI3DLayer_Wargame` | 4×TDebugLabelDescriptor.UI3DLayer | `Zoom12bis` |
| 66 | `$/M3D/Divers/TextureSourceCaracChooser/TextureType_TextureAnimationUnitIcone_Asynchrone` | 4×TUIResourceTexture.AsynchronousTextureSourceCarac | `Typeface3D_Title_CompensatePostProcess` |
| 192 | `$/M3D/Scene/Scene_2D_Interface` | 3×TModernWarfareLabelTransformation.Scene2D + #113491.Scene2D | `Fx_Deplacement_Boat_Front` |
| 193 | `$/UserInterface/UITextureDrawer_ColorMultiply` | 4×TDebugLabelDescriptor.TextureDrawer | `Fx_Deplacement_Boat_Center` |
| 194 | `$/M3D/Typefaces/Typeface3D_Default` | 4×TDebugLabelDescriptor.Typeface | `ToVector` |
| 195 | `$/GFX/Visibility/AllRanges/Zoom34` | #113485.VisibilityRange、#113499.VisibilityRange | `FX_Binder_Avion_Reacteur_NoFlameNoSmoke` |

字段级用量（整个 everything，非仅闭包）：slot 4 = 33 个字段/5 类；slot 195 = 2/1；slot 3 = 114/24；slot 0 = 13/7；slot 53 = 1/1；slot 61 = 13/3；slot 193 = 5/2；slot 194 = 5/2。可见 slot 195 只被 Critic/Stun 两个字段用，slot 53 只被本 helper 用。

**注意**：`$`、`DefaultWorld`、`UILayer_3D_Label` 等名字在旧档反复出现，读者若只看 `n.trans[raw]` 会得到完全对不上的语义。写回 import 必须改 raw 4 字节 slot（或按 IMPR 重指向），`tran:` 文本/`$tran` JSON 只是旧显示层（display-only）；`NdfEditor.set_scalar` 不支持 0xAAAAAAAA（按 [TParamShaderModifier_Constante 深档](TParamShaderModifier_Constante.md) 会抛 TypeError）。

---

## 8. EXE 证据（WarGame3.exe.orig，30,103,040 B，SHA-256 `fe70e785…ecde`）

### 8.1 类 / 单例 / 构造

- RTTI：`re_rtti.txt:7982-7983` → `.?AVTWorldConstantes@IA@Eugen@@`（VA **0x01ED1018**）；紧跟 `.?AV?$TSingleton@VTWorldConstantes@IA@Eugen@@$0A@@Meta@Eugen@@`（**0x01ED1040**）。
- 类工厂 **0xBB3F30**：`0xBB3F91 push 0x30`（对象大小 0x30）；`0xBB3F93 push 0x19B9E64`（class 名 `TWorldConstantes`）；`0xBB3F98 push 0xBB7620`（构造器）；class descriptor `[0x204B808]`。包装函数 **0xBB9380** 调工厂并 `push 0xBB9530` 注册字段。
- 构造器 **0xBB7620**：`0xBB768E mov dword ptr [0x2036854], edi` 把 this 写入单例全局；随后对 `+0x1c`（0xBB76AA）、`+0x20`（0xBB76B1）、`+0x24`（0xBB76B8）、`+0x28`（0xBB76BF）、`+0x2c`（0xBB76C6）清零。**没有 +0x18 初始化**。

### 8.2 字段注册 0xBB9530（与 NDF 5 字段逐一对齐）

| 偏移 | name 串地址 | 字符串 |
|---|---|---|
| +0x1c | 0x1993E00 | `HelperVisibility` |
| +0x20 | 0x19B9E78 | `GfxTextDebugIA` |
| +0x24 | 0x19B9E88 | `GfxTextStun` |
| +0x28 | 0x19B9E94 | `GfxTextCritic` |
| +0x2c | 0x19B9EA4 | `GfxTextAdjustedArtilleryShot` |

### 8.3 `[0x2036854]` 的 7 处数据引用与两处读点

`.text` 中小端 `54 68 03 02` 共 **7** 次（capstone 对齐反汇编确认）：

| VA | 含义 |
|---|---|
| 0xA98E55 | 函数 0xA98E00 → `0xA98E54 mov eax,[0x2036854]`；`0xA98E5E mov ecx,[eax+0x1c]`；`0xA98E61 call 0x71D190`。判 false → 0xA99370(tag 0x17)；true → 0xBB6430 |
| 0xBDBC22 | 共享初始化器 0xBDBAB0 → `0xBDBC21 mov eax,[0x2036854]`；`0xBDBC2D mov esi,[eax+0x2c]`；test esi,esi / je 0xBDBCFE；非空 → `0xBDBC40 call 0x629440` → `[edi+0x50]`；`0xBDBC67 push 0x19BB8F8` (`CORRE_SHOT`) |
| 0xBB7690 | 构造器 0xBB7620 内的 store（`0xBB768E mov [0x2036854],edi`） |
| 0xBB115D | 生命周期/清理函数（0xBB1140 起）读指针 → 在 0xBB117E 清零 |
| 0xBB117E | 同上：`0xBB117C mov dword ptr [0x2036854],0` |
| 0xBB1A8C | 另一条清理/析构路径读指针 → 在 0xBB1AAD 清零 |
| 0xBB1AAD | `0xBB1AAB mov dword ptr [0x2036854],0` |

**真正读取字段的只有两处**：+0x1c（HelperVisibility，0xA98E5E）与 +0x2c（GfxTextAdjustedArtilleryShot，0xBDBC2D）。**+0x20 / +0x24 / +0x28 没有直读指令**（不能据此断言死字段，见 open questions）。

- 0xBDBAB0 的调用关系：`TCurrentProductionFeedbackManager` / `TCurrentElementFeedbackManager` 的 vtable slot10 = 0xBDBAB0；`TCurrentSelectionFeedbackManager` 的 `0xBDBD10` 于 `0xBDBD36 call 0xBDBAB0`（见 [TCurrentSelectionFeedbackManager](TCurrentSelectionFeedbackManager.md) / [TCurrentProductionFeedbackManager](TCurrentProductionFeedbackManager.md) 深档）。
- `0x629440` 在 re_xrefs 有 45 个 caller（通用工厂）——不要把它当作只服务本类；关键是 0xBDBC2D 读的是本类 `+0x2c`。
- `0x71D190` 在 re_xrefs 只有 `0xA98E61` 一个 caller；`0xA98E00` 的 caller 为 `0xA7C327`（未由符号证明所属类）。

### 8.4 重要纠正：+0x18 `UnitStealthBonus` 不是本类

- `0xBB9500` 注册 +0x18 的 `UnitStealthBonus`（name 0x19B9AD4）。该函数属于 **TVisibilityModuleDescriptor**：其工厂 **0xBB3E80** 用类名串 `0x19B9AB8='TVisibilityModuleDescriptor'`、class descriptor `[0x204B80C]`（见 `0xBB9380/0xBB9340` 两条包装函数的差异）。
- TWorldConstantes 的工厂/注册：`0xBB3F30` → class name `0x19B9E64` → wrapper `0xBB9380` → 注册 `0xBB9530`；只有 +0x1c..+0x2c 五个字段；构造器也只清零这五个。
- 因此 [TDebugLabelDescriptor 深档](TDebugLabelDescriptor.md) 中“TWorldConstantes 在 EXE 侧还有 +0x18 UnitStealthBonus”的说法应作废。TWorldConstantes 无隐藏字段。

### 8.5 属性类型 RTTI

- `TPropertyFastAndDumbReadWriteField<refptr<TGfxDescriptorDebugLabel>>`：VA 0x01ED1408（re_rtti 7996）；`TPropertyTraits<...>` 0x01ECF7F0。
- `TPropertyFastAndDumbReadWriteField<refptr<THelperVisibility>>`：VA 0x01EBE488（re_rtti 7487）；traits 0x01EBC9F8。
- 说明 5 个 ObjectReference 在运行期是强类型 refptr，不是裸整数；4 个 GfxText* 目标类固定为 `TGfxDescriptorDebugLabel`。

---

## 9. 怎么改（编辑器 / 实验操作手册）

### 9.1 先看

```
python core/ndf_explore.py object 115029 --depth 2
python core/ndf_explore.py refs 115029
```

> 无 ClassNameForDebug / 无短名，只能按 id 或类筛；跨构建 id 会变（§3），用类名(class 296)+EXPR 定位。

### 9.2 改外观（不在本类改数值）

1. 选目标槽：Adjusted / Critic / DebugIA / Stun 之一。
2. clone 链：`TGfxDescriptorDebugLabel`（如 #113479）→ `DebugLabelDescriptor` 的 `TDebugLabelDescriptor`（#113480）→ 需要改的 `TextStyle` / `LabelReferentiel` / `TextureBG` 等。共享件特别处理：`#113487`（3 用蓝字）、`#113482`（4 用）、`#18548`（47 用）、`#113494`（3 用）必须 clone。
3. 改 clone 的字段（字号/颜色/背景/偏移/VisibilityRange import slot）。
4. 把 `#115029` 对应的 `GfxText*` 指到 clone 的顶层 descriptor。
5. 回归：其余 3 条标签、城市/山、反馈浮字、路径/圈应保持原样（除非改到了共享件）。

### 9.3 改“在哪些 zoom 档可见”

- 改 `TGfxDescriptorDebugLabel.VisibilityRange` 的 **import slot**：Adjusted/DebugIA 原本 4 → `Zoom1234`；Critic/Stun 原本 195 → `Zoom34`。
- slot 4 和 195 的 IMPR 目标都是 `TVisibilityRange`（#15/#12，仅 `AltitudeMax` 420000 / 15000000 不同），不是容器。别改成 53（那是 `TVisibilityRangeContainer`，类型不符，helper 的 RangeList 才用它）。
- 单改先 clone descriptor；不要动共享的 `TVisibilityRange` 对象（它们是 visibility.ndfbin 的全局对象）。

### 9.4 只改本类的 HelperVisibility

- 不要直接改 #18559（5 入边；#18551 间接覆盖 17 个路径/圈）。
- `clone #18559 → hv1`（3 个 import 原样保留）→ 只把 `#115029.HelperVisibility = hv1`。
- 要改 hv1 的 `World`/`Camera`/`RangeList`：它们也是 import，按 §6/§7 的方式；`Camera` 可换的其它相机候选见 THelperVisibility 深档（IMPR 里还有 Camera 相关路径），但错 type 可能 fail-closed，未测。
- 与 THelperVisibility 的 T-HV-01/04 规格同源；本类是 +0x1c 这一消费边。

### 9.5 换指针 / 置空的边界

- `GfxText*` 是普通 OREF：可以指向任意 `TGfxDescriptorDebugLabel`（例如互换 4 个描述符），也可置空（未测）。
- `HelperVisibility` 置空或指向非 THelperVisibility 可能使 0xA98E5E→0x71D190 解引用空指针/错类型（未测，别在正式存档做）。
- **不要往 #115029 加第 6 个字段**：严格 schema 5 个；`VisibilityRangeInfanterie` / `UnitStealthBonus` 都不属于它。
- 克隆与 top=True 接受度未测（T-WC-06）；按 TDebugLabelDescriptor 深档，4 条 label descriptor 都 top=True，但运行时是否按 top 枚举未知。

---

## 10. 坑与更正速查

1. **0 入边 ≠ 死数据**：#115029 是 top=True、入度 0 的 TSingleton，构造器写 `[0x2036854]`；还有 30,258 个 top 对象 / 5,448 个入度 0 对象。不要按“孤儿”删。
2. **字段名 `GfxText*` 不是文字**：无文字/本地化/触发字段；四个都是 TGfxDescriptorDebugLabel 指针。
3. **`VisibilityRangeInfanterie` 不属于本类**：属于 `TBaseUniteConstantes #18529`（pid 246），IMPR[47]→`$/GFX/Visibility/AllRanges/Zoom34_Infanterie_Low`。任务提示与旧草表这里的归属要纠正。
4. **`UnitStealthBonus` 不属于本类**：属于 `TVisibilityModuleDescriptor`（+0x18，注册 0xBB9500）。TDebugLabelDescriptor 旧档的 +0x18 说法作废。
5. **`0x09+0xAAAAAAAA` 是 import**：TWorldConstantes 自身 0 个；闭包 33 个字段/11 slot 必须按 IMPR 读。旧 `n.trans` 名（4=JustAfterShadingScene、195=FX_Binder_Avion_Reacteur_NoFlameNoSmoke、61=Zoom12bis、193=Fx_Deplacement_Boat_Center、194=ToVector、1=M3D、192=Fx_Deplacement_Boat_Front、66=Typeface3D_Title_CompensatePostProcess）都是诱饵。
6. **共享下游多**：#18548 47 入边、#18559 5 入边、#113482 4、#113487 3、#113494 3；#113481 黑字独享。先 clone 再改。
7. **只 2 个原生读点**：+0x1c HelperVisibility、+0x2c GfxTextAdjustedArtilleryShot；另外 3 个 GfxText* 无 [0x2036854] 直读——未必会在游戏里显示。
8. **改 import 要 raw patch**：`NdfEditor.set_scalar` 不支持 0xAAAAAAAA；`tran:` 文本只是 display-only；按旧名写回会改错 slot。
9. **对象 id 跨构建变**：104436→109508→109711→115029；class 296 与 5 props 稳定。
10. **不要与 TWorldInterface 的 5 条反馈浮字 / TFeedbackLabelDescriptor 混**；两个根只共享 #18548/#18559。
11. **别把 HelperVisibility 的跨文件 import 算到本类**：全 VFS 0 条 `World_Constante` import；2 个文件 import `HelperVisibility`（debug.ndfbin、ia/launcher.ndfbin），指向 #18559。
12. **EXE 静态 ≠ 运行**：所有 tests not_run，未启动游戏；别凭本档保证画面效果。

### 对旧深档的具体 corrections（同步写在 JSON `corrections_to_prior_dossiers`）

- 任务派工/旧草表：`TWorldConstantes.VisibilityRangeInfanterie` → 错；应归 `TBaseUniteConstantes #18529`（pid 246），IMPR47→Zoom34_Infanterie_Low。
- `TDebugLabelDescriptor`：`+0x18 UnitStealthBonus` 归 TWorldConstantes → 错；属 TVisibilityModuleDescriptor（0xBB9500/0xBB3E80）。
- `TGfxDescriptorDebugLabel` / `TDebugLabelDescriptor`：`VisibilityRange` 4/195、`UI3DLayer` 61、`TextureDrawer` 193、`Typeface` 194 的旧 TRAN 名 → 改为 §7 的 IMPR 路径。
- `TGFxInstanceDirectRenderHandler`：`Scene` `TRAN[1] M3D` → IMPR[1] `$/M3D/Scene/JustAfterShadingScene`。
- `TModernWarfareLabelTransformation` / `TLabelTransformVerticalFollowView` / `TLabelTransformFakePerspective`：Camera 3、Scene2D 192 是 import（`$/M3D/Scene/CameraPrincipale` / `$/M3D/Scene/Scene_2D_Interface`），不是 TRAN 下标。
- `THelperVisibility`：World/Camera/RangeList 的旧 TRAN 名作废，按 E-001c 的 IMPR 路径（§6）。
- `TBaseUniteConstantes` / `TParamShaderModifier_Constante` 已记的 E-001b/d 更正复核成立。

---

## 11. 实验规格（全部 not_run；由 lead 统一通道执行）

| id | 实验 | 判读 |
|---|---|---|
| **T-WC-01** | 只在 #115029 上交换 GfxTextCritic ↔ GfxTextStun 的指针（#113485↔#113499），另做 Adjusted ↔ DebugIA；触发各自事件，比较背景图/偏移/transform。 | 外观随字段指向变 → 该字段是真实入口；不变 → 该槽未消费或事件未触发。 |
| **T-WC-02** | 分别仅把 GfxTextDebugIA / Stun / Critic 置空（一次一个、备份还原），进战斗/回放尝试触发。 | 标签消失/变化 → 字段被间接消费；无变化 → 可能脚本/反射/本构建未用；崩溃 → 不可置空。 |
| **T-WC-03** | `GfxTextAdjustedArtilleryShot` 改为 #113495 或置空；制造炮兵校射/落点反馈，看 CORRE_SHOT 浮字外观/是否出现。 | 随指针变 → 0xBDBC2D 读点成立；置空不崩且不出现 → 空指针保护（je 0xBDBCFE）。 |
| **T-WC-04** | clone #113479→g_dbgdesc，把 VisibilityRange 的 raw import slot 从 4 改 195（Zoom34），接回 GfxTextAdjustedArtilleryShot；反向 clone #113485 slot 195→4；逐档 zoom 看可见性。 | 只在目标档可见 → import 语义与 zoom 过滤成立；无变化 → 非本字段控制或未消费。 |
| **T-WC-05** | clone #18559→hv1，只改 #115029.HelperVisibility→hv1；触发 4 条浮字，比较基线。 | 不变 → top=True 的 THelperVisibility clone 可被引用、可隔离；消失/报错 → 依赖 top/注册，只能共享。同 T-HV-01/04。 |
| **T-WC-06** | clone #113479→g_dbg、#113480→g_style、#113481→g_text（改洋红），接好指针并把 GfxTextAdjustedArtilleryShot→g_dbg，触发 Adjusted。 | 只 Adjusted 变洋红 → clone 链隔离可行；不显示/崩 → top=True clone 需额外注册；全变 → 指错共享件。 |
| **T-WC-07** | clone #113487→g_blue 并只把 #113486.TextStyle→g_blue（改洋红）；触发 Critic/DebugIA/Stun，确认只有 Critic 变；再 clone #113482→g_para 只接 #113500。 | 只目标标签变 → 拆分共享样式成功；三家全变 → 没接对；不触发 → 无法判读。 |

> 全部 `status: not_run`；本子 Agent 未启动游戏、未改 NDF。与 TDebugLabelDescriptor / TGfxDescriptorDebugLabel / THelperVisibility 的既有 tests 有重叠，执行方按 lead 统一通道去重。

---

## 12. 不确定项（open questions 摘要）

1. 四条调试浮字各由什么事件触发、显示什么文字？整条链无文字/触发字段；字段名是唯一线索。
2. 为什么只有 `GfxTextAdjustedArtilleryShot` 有原生直读？另外 3 个（+0x20/+0x24/+0x28）是间接消费、脚本/反射消费，还是死字段？
3. `0xA98E00` 属于哪个系统/类？`0xA99370(tag=0x17)`、`0xBB6430` 的语义？它只用在本类还是别的 3D helper？
4. `0x71D190→0x5A3860→0x5A77B0` 的“四个边界”具体是什么（NDC/屏幕/视锥）？`RangeList`（56 项）/World 是否参与判定（当前只见 Camera 派生 +0x2c 缓存）？
5. Zoom1234 vs Zoom34 的 2+2 分档是否实际按相机高度/zoom 过滤？是否还受 HelperVisibility.RangeList 二次过滤？
6. `0xBDBAB0` 里 CORRE_SHOT 对应的反馈对象/类型/槽位；是否真的等于“炮兵校射”语义？
7. 5 个 HelperVisibility 消费者是否都读同一份 #18559 的运行时状态？只有本类的 0xA98E5E 读点有定位。
8. 缺省/删除字段的加载行为、置空行为（5/5 全填，无缺省样本）。
9. top=True 的 clone（TGfxDescriptorDebugLabel、TDebugLabelDescriptor、THelperVisibility）是否被引擎接受/按 top 枚举。
10. `[0x2036854]` 之外的重建/复位流程；运行时场景切换是否重写单例。
11. 5 个 `_ndfL_*` 构建之外的其它 NDF/热更层是否另有本类实例；5 构建内一致。
12. 是否有代码按 EXPR 路径/对象 id 而非 [0x2036854] 查 TWorldConstantes；`World_Constante` import 为 0 只说明数据层未按路径引用。
13. `GfxTextCritic`、`GfxTextStun` 的确切游戏语义/状态名；社区/本地化文档未找到。

---

## 13. 来源与检索记录

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案结构）；[DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001 / E-001c / E-001d。
- `data/reports/schema_reference.json → TWorldConstantes`（objects=1，5 props，全 ObjectReference、fill=1.0）；`data/schema/unit_schema/class_schema_all.json → TWorldConstantes`（objects 1 / property_count 5）。
- `docs/UNIT_SCHEMA.md:587`（TWorldConstantes 1/5）；`:512-514`（TPathAndArrowSizeMultiplierHelper、THelperVisibility）。
- 深档交叉：[TDebugLabelDescriptor.json](../../../data/modules/deep/TDebugLabelDescriptor.json) / [.md](TDebugLabelDescriptor.md)；[TGfxDescriptorDebugLabel.json](../../../data/modules/deep/TGfxDescriptorDebugLabel.json) / [.md](TGfxDescriptorDebugLabel.md)；[THelperVisibility.json](../../../data/modules/deep/THelperVisibility.json) / [.md](THelperVisibility.md)；[TBaseUniteConstantes.json](../../../data/modules/deep/TBaseUniteConstantes.json)；[TParamShaderModifier_Constante.json](../../../data/modules/deep/TParamShaderModifier_Constante.json)；[TVisibilityRangeContainer.json](../../../data/modules/deep/TVisibilityRangeContainer.json)；[TCurrentSelectionFeedbackManager.json](../../../data/modules/deep/TCurrentSelectionFeedbackManager.json)；[TCurrentProductionFeedbackManager.json](../../../data/modules/deep/TCurrentProductionFeedbackManager.json)。
- EXE：`data/orig/WarGame3.exe.orig`（SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）；`archive/shelved/reverse_engineering/re_rtti.txt:7982-7983, 7487, 7938-7940, 7996`；`archive/shelved/reverse_engineering/re_xrefs.pkl`；capstone 全 `.text` 地址字节扫描。
- `archive/shelved/projects/editor/zh_labels.json:1423-1426, 1822`（仅旧中文直译：TWorldConstantes='世界'、GfxTextDebugIA='图形调试'，未作为语义证据）。
- 社区：WGRD-Mod-Toolkit `parameters/visuals.md`、`text-settings.md`、`interface.md`（通读；grep TWorldConstantes / GfxText / DebugLabel / HelperVisibility 0 命中）；`archive/research/rd_mod-src/development/docs/*.md`（同 grep 0 命中）。
- web_search 2026-12-22：`"TWorldConstantes" Wargame Red Dragon`、`"GfxTextAdjustedArtilleryShot"`、`"GfxDescriptorDebugLabel" Wargame`、`"VisibilityRangeInfanterie" Wargame Red Dragon`、`"THelperVisibility" Wargame Red Dragon` — 无相关字段级命中（其它游戏/通用页，未采信）。
- 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）；`data/orig/_ndfL_{48574,58710,116084,130278,131544}.orig`；全 VFS 12,093 `.ndfbin` 只读扫描（game_data）。
- 预恢复快照 `archive/builds/pre-restore/everything_live.ndfbin` #115029 的 5 个值与当前一致。

---

## 附录 A：复现片段

```python
import sys, struct
sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TWorldConstantes')          # 296
print([(o.id, o.top, o.offset, len(o.props)) for o in n.objects if o.class_id == cid])
# [(115029, True, 17382449, 5)]
o = n.objects[115029]
for pid, v in o.props:
    print(n.properties[pid].name, hex(v.type), v.value)
# HelperVisibility 0xbbbbbbbb (18559, 54)
# GfxTextDebugIA 0xbbbbbbbb (113495, 241)
# GfxTextStun 0xbbbbbbbb (113499, 241)
# GfxTextCritic 0xbbbbbbbb (113485, 241)
# GfxTextAdjustedArtilleryShot 0xbbbbbbbb (113479, 241)

# IMPR ReferenceTree
off, size = n.section('IMPR'); blob = n.data[off:off+size]; imp = {}
def walk(o, path, vis):
    if o in vis: return
    vis.add(o)
    tok, slot, count = struct.unpack_from('<III', blob, o)
    if tok != 0xffffffff: path = path + [n.trans[tok]]
    if slot != 0xffffffff: imp[slot] = '/'.join(path)
    for j in range(count):
        walk(o + 12 + struct.unpack_from('<I', blob, o + 12 + 4*j)[0], path, vis)
walk(0, [], set())
for s in (0, 3, 53, 4, 195, 61, 193, 194, 1, 192, 66):
    print(s, '->', imp[s])
```

## 附录 B：关键数字（快速对账）

`class_id 296` · 1 实例 `#115029`（offset 17382449，108 B）· 5 属性 / 5 填充 · 入度 0 / 出度 5 · 正向闭包 27 对象 / 34 边 / 深度 0..4 `{1,5,5,11,5}` · 类数 15（闭包）/375（全库）· 反向闭包 1 · #18548 入度 47 · #18559 入度 5 / 反向 33 · #113482 入度 4 · #113487 入度 3 · #113494 入度 3 · T-34 295∩27=0 · TWorldInterface 18,365∩27={18548,18559} · 闭包 import 33 字段/11 slot · 全 VFS import `World_Constante`=0、`HelperVisibility`=2 文件 · 5 构建 class 296 / 5 props · EXE [0x2036854] 数据引用 7（读点 2：0xA98E5E、0xBDBC2D）· 记录 SHA-256 `6b829a65…c2c8`。
