# TDebugLabelDescriptor · 调试标签描述符（4 个全局 3D 调试浮字的样式/绘制参数）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-debuglabel` · 状态 **needs_test** · 置信度 **确定**（结构/计数/取值/引用/共享与 EXE 消费链是只读全量复算 + 静态反汇编；**未启动游戏**，视觉与触发见 §7/§8）
> 机器可读版：[`data/modules/deep/TDebugLabelDescriptor.json`](../../../data/modules/deep/TDebugLabelDescriptor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · 任务编号 `deep-375`（团队任务板当前为空，查无此条；按 lead 消息编号记录）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…D2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`）只读 EXE/RTTI。**未启动游戏、未改 NDF。**
> 机器复算：`%TEMP%\tdbg_*.py`（只读加载 everything.ndfbin / WarGame3.exe.orig / re_rtti.txt / re_xrefs.pkl；未写仓库内其它文件）

## 0. 一句话

**TDebugLabelDescriptor 是 4 条全局 3D「调试浮字」的样式/绘制参数记录**：`TWorldConstantes #115029` 的 4 个 `GfxText*` → 4 个 `TGfxDescriptorDebugLabel` → `DebugLabelDescriptor` → 本类（`#113480/#113486/#113496/#113500`）。它持有 TextStyle、ParagraphStyle、Typeface、TextureBG、TextureDrawer、LabelReferentiel、UI3DLayer、DefaultColor、DefaultLineColor、Margins；**不存文字、不存触发、不是单位模块、不是 TGfxDescriptor 的派生**，不在 T-34 或任何单位链上。

| 问题 | 结论 |
|---|---|
| 它是什么 | 4 条 3D 调试浮字的**外观 + 背景 + 锚点 + 边距**参数记录；文案/触发由运行时给 |
| 实例 / 属性 | **4 个对象**（#113480/#113486/#113496/#113500）；**10 个声明属性**（TransTableReference×3、ObjectReference×4、Color32×2、EugFloat2×1）；**40/40 填充（100%，无稀疏）** |
| 谁引用它 | **4 条入边，入度各 1**：4 个 `TGfxDescriptorDebugLabel` 的 `DebugLabelDescriptor`（#113479→#113480、#113485→#113486、#113495→#113496、#113499→#113500）。无其他入边 |
| 它引用谁 | ObjectReference **16 条 → 11 个不同目标**：TModernWarfareLabelTransformation×3、TLabelTransformationComposition×1、TTextStyle×2、TParagraphStyle×1、TUIResourceTexture×4；另有 TRAN 12 条（61/193/194 各 4 次） |
| 上游全局入口 | `TWorldConstantes #115029`（top=True、0 入边、5 属性）：`GfxTextAdjustedArtilleryShot→#113479`、`GfxTextCritic→#113485`、`GfxTextDebugIA→#113495`、`GfxTextStun→#113499` |
| 4 个怎么分 | 3 个用 `TModernWarfareLabelTransformation`（PostTranslate z=200/800/200）；DebugIA 用 `TLabelTransformationComposition`（5 项，PostTranslate z=1000）；TextStyle 只有 #113480 黑、其余 3 个共用一个蓝样式 |
| 共享 | `#113487` TTextStyle（3 用）；`#113482` TParagraphStyle（4 用，仅本类）；`#113494` TLabelTransformScaleAsInterface（3 个 composition：Debug/City/Mountain）；`#18548` handler（47 入边/5 类）；TRAN[61]（13 次）、TRAN[193]/[194]（各 5 次） |
| 名字 / 顶层 | **0/4** 有 `ClassNameForDebug` / `_ShortDatabaseName`；**4/4 top=False**。只能用 id 或沿全局链进入 |
| 单位可达 | T-34 #19914 前向闭包 295 对象 ∩ 本类 = 0；TWorldInterface 前向闭包也不含；只有 `TWorldConstantes #115029` 的前向闭包（27 个）包含全部 4 个 |
| 最大坑 | ① 不是 TGfxDescriptor、不是单位模块；② #113487/#113482/#113494/#18548 都是共享件；③ 偏移不在本类，在 LabelReferentiel；④ TRAN 三个名字（Zoom12bis / Fx_Deplacement_Boat_Center / ToVector）和语义不对应；⑤ 静态 xref 只见 `GfxTextAdjustedArtilleryShot` 被原生代码直接读；⑥ 一切视觉效果尚未实机 |

## 1. 全量数据画像

### 1.1 类声明

- `TDebugLabelDescriptor` 类索引 **242**；**4 个实例**；0/4 `ClassNameForDebug`；0/4 `_ShortDatabaseName`；0/4 `top=True`。
- **10 个声明属性**（prop id 1434–1443；与 `schema_reference.json` L21896 起、`class_schema_all.json` L2832 起一致），且每个实例 **10/10 全填**：

| # | 属性 | prop id | 类型 | EXE offset | 填充 | 一句话 |
|---:|---|---:|---|---|---:|---|
| 1 | `UI3DLayer` | 1434 | TransTableReference | 0x0c | 4/4 | 全=TRAN[61] `Zoom12bis`（13 个 3D 标签共用） |
| 2 | `TextureDrawer` | 1435 | TransTableReference | 0x10 | 4/4 | 全=TRAN[193] `Fx_Deplacement_Boat_Center`（准星也用） |
| 3 | `LabelReferentiel` | 1436 | ObjectReference | 0x14 | 4/4 | 4 个不同的 3D 锚点/变换对象；**偏移在这里** |
| 4 | `Typeface` | 1437 | TransTableReference | 0x18 | 4/4 | 全=TRAN[194] `ToVector`（准星 TypeFace 也用） |
| 5 | `TextStyle` | 1438 | ObjectReference | 0x1c | 4/4 | #113481×1（黑）；#113487×3（蓝，共享） |
| 6 | `ParagraphStyle` | 1439 | ObjectReference | 0x20 | 4/4 | 全→#113482（VerticalAlignment=2，Alignment 缺省） |
| 7 | `TextureBG` | 1440 | ObjectReference | 0x24 | 4/4 | 4 个不同的 TUIResourceTexture（各入度 1，top-level） |
| 8 | `DefaultColor` | 1441 | Color32 | 0x28 | 4/4 | 全=(128,128,128,128) 中灰半透明 |
| 9 | `DefaultLineColor` | 1442 | Color32 | 0x2c | 4/4 | 全=(255,255,255,255) 白 |
| 10 | `Margins` | 1443 | EugFloat2 | 0x30 | 4/4 | 全=(5.0,3.0) 的 x/y padding |

- 无 `_ShortDatabaseName`/`ClassNameForDebug`、无文本字段/本地化 hash、无 TotalTime/Fade/Offset（那些是 `TFeedbackLabelDescriptor` 的字段；见 §6）。
- 10 个字段的属性值全是**每对象自己的标量/指针**；唯一被多个对象共用的目标是 TextStyle #113487、ParagraphStyle #113482（见 §1.4）。
- EXE 注册的 10 个偏移与 NDF 10 个字段一一对应，**无隐藏字段**（§4）。

### 1.2 四个实例全表

**身份 / 上游入口：**

| 槽 | TDebugLabelDescriptor | 父 `TGfxDescriptorDebugLabel` | 父的 `_ShortDatabaseName` | TWorldConstantes #115029 字段 | 父的 VisibilityRange |
|---|---:|---:|---|---|---|
| AdjustedArtilleryShot | **#113480** | #113479 | `GfxDescriptorAdjustedArtilleryShotLabel` | `GfxTextAdjustedArtilleryShot` | TRAN[4] `JustAfterShadingScene` |
| Critic | **#113486** | #113485 | `GfxDescriptorCriticLabel` | `GfxTextCritic` | TRAN[195] `FX_Binder_Avion_Reacteur_NoFlameNoSmoke` |
| DebugIA | **#113496** | #113495 | `GfxDescriptorDebugLabel` | `GfxTextDebugIA` | TRAN[4] `JustAfterShadingScene` |
| Stun | **#113500** | #113499 | `GfxDescriptorStunLabel` | `GfxTextStun` | TRAN[195] `FX_Binder_Avion_Reacteur_NoFlameNoSmoke` |

**外观 / 参照系 / 背景：**

| 槽（对象） | TextStyle | 文字外观 | LabelReferentiel（偏移关键值） | TextureBG 文件 | UI3DLayer / TextureDrawer / Typeface | 其他 |
|---|---|---|---|---|---|---|
| AdjustedArtilleryShot #113480 | #113481（独享） | 19，黑 (0,0,0,255) 上下，黑描边，无 Stroke/AllowSmallFont | #113478 `AdjustedArtilleryShotLabelReferentiel`（TModernWarfareLabelTransformation；Pre=(0,-50,0)、Post=(0,0,200)） | #113483 `…/LabelIcons/Texture_Label_BG_AdjustedArtilleryShot.PNG` | 61 / 193 / 194 | ParagraphStyle #113482；DefaultColor=(128,128,128,128)；DefaultLineColor=(255,255,255,255)；Margins=(5,3) |
| Critic #113486 | #113487（共享 3） | 19，蓝 (0,0,255,255) 上下，黑描边，无 Stroke/AllowSmallFont | #113484 `CriticLabelReferentiel`（Pre=(0,-50,0)、Post=(0,0,800)） | #113488 `…/LabelIcons/Texture_Label_BG_Critic.PNG` | 61 / 193 / 194 | 同上 |
| DebugIA #113496 | #113487（共享 3） | 同 Critic | #113489 `DebugLabelReferentiel`（TLabelTransformationComposition；列表 5 项，Post=(0,0,1000)、Pre=(0,-50,0)） | #113497 `…/LabelIcons/positive_warning_bg.png` | 61 / 193 / 194 | 同上 |
| Stun #113500 | #113487（共享 3） | 同 Critic | #113498 `StunLabelReferentiel`（Pre=(0,-50,0)、Post=(0,0,200)） | #113501 `…/LabelIcons/Texture_Label_BG_Stun.PNG` | 61 / 193 / 194 | 同上 |

- 文件路径完整前缀：`GameData:/Assets/2D/Interface/UseInGame/LabelIcons/`。四张 TUIResourceTexture 的 `UsefulnessMask=8404992`（0x804000）、`AsynchronousTextureSourceCarac=TRAN[66] Typeface3D_Title_CompensatePostProcess`、top=True、入度各 1。
- 四个实例的 **UI3DLayer=TRAN[61] Zoom12bis**、**TextureDrawer=TRAN[193] Fx_Deplacement_Boat_Center**、**Typeface=TRAN[194] ToVector** 完全一致；只有 LabelReferentiel / TextStyle / TextureBG 三项有差异（另有各自父 descriptor 的 VisibilityRange 不同）。
- 除 DebugIA 外，三个参照系字段完全相同，仅 PostTranslate 的 z 是 200/800/200。
- **#113486 与 #113500 的字段只差 Reference 名称/PostTranslate z（800 vs 200）和背景图**；其余同。

### 1.3 引用图（全量）

```text
TWorldConstantes #115029  (top=True, 0 入边；5 属性；EXE 侧还注册了未导出的 0x18 UnitStealthBonus)
├─ GfxTextAdjustedArtilleryShot → TGfxDescriptorDebugLabel #113479 (top=True, 'GfxDescriptorAdjustedArtilleryShotLabel')
│   ├─ GFxInstanceDirectRenderHandler → TGFxInstanceDirectRenderHandler #18548  (47 入边 / 5 类共享)
│   ├─ VisibilityRange = TRAN[4] JustAfterShadingScene
│   └─ DebugLabelDescriptor → TDebugLabelDescriptor #113480
│       ├─ UI3DLayer  → TRAN[61] Zoom12bis
│       ├─ TextureDrawer → TRAN[193] Fx_Deplacement_Boat_Center
│       ├─ LabelReferentiel → TModernWarfareLabelTransformation #113478
│       │     (PreTranslate=(0,-50,0), PostTranslate=(0,0,200), 1.5/0.5, DefaultWorld)
│       ├─ Typeface → TRAN[194] ToVector
│       ├─ TextStyle → TTextStyle #113481 (19, 黑)
│       ├─ ParagraphStyle → TParagraphStyle #113482 (V=2)  ← 4 个共用
│       ├─ TextureBG → TUIResourceTexture #113483 (Texture_Label_BG_AdjustedArtilleryShot.PNG)
│       ├─ DefaultColor = (128,128,128,128)
│       ├─ DefaultLineColor = (255,255,255,255)
│       └─ Margins = (5.0, 3.0)
├─ GfxTextCritic → #113485 → #113486 → TextStyle #113487 / Ref #113484 / BG #113488
├─ GfxTextDebugIA → #113495 → #113496 → TextStyle #113487 / Ref #113489 (5 项 composition) / BG #113497
└─ GfxTextStun → #113499 → #113500 → TextStyle #113487 / Ref #113498 / BG #113501
```

- **入边**：全库 126,019 对象所有属性递归扫（含 List/MapList/Map）→ 指向本类的 ObjectReference **4 条**，全部来自 4 个 `TGfxDescriptorDebugLabel.DebugLabelDescriptor`，入度各 1。
- **出边**：每个对象 4 条 ObjectReference，共 16 条 → 11 个不同目标；另有 3×4=12 条 TransTableReference。
- **前向闭包**：逐实例 #113480=5、#113486=5、#113496=10、#113500=5 个对象；并集 **20**：4 TDebugLabelDescriptor + 2 TTextStyle + 1 TParagraphStyle + 4 TUIResourceTexture + 3 TModernWarfareLabelTransformation + 1 TLabelTransformationComposition + 5 个 TLabelTransform*。
- **反向祖先（含自身）**：并集 **9** 个对象 = 4 本类 + 4 TGfxDescriptorDebugLabel + `TWorldConstantes #115029`。没有任何 TUnite* / 模块 / 其他类。`#115029` 自身 top=True、0 入边。
- **可达性**：`Unit_T34_85M #19914` 前向闭包 295 ∩ 本类 = **0**；`TWorldInterface #115030` 前向闭包 18,364 个对象（与 TTextStyle/TFeedback 档一致）∩ 本类 = 0；`TWorldConstantes #115029` 前向闭包 **27** 个包含本类全部 4 个。
- **TGfxDescriptor 澄清**：`TGfxDescriptor` 并非本类直接引用者。它档案里的 DebugLabel 相关是 `TGfxInstanceRegistrationHelper<…TGfxInstanceDebugLabel…>` 的注册族与 `#18548` 的 47 条入边/5 个类（`TGfxDescriptorDebugLabel` 占 4 条）。本类直接入边只有 4 条，不是 5。

### 1.4 共享面（改前必看）

| 目标 | 类 | 入度 | 谁引用 | 改它影响 |
|---|---|---:|---|---|
| **#113487** | TTextStyle | **3** | #113486 Critic、#113496 DebugIA、#113500 Stun（TextStyle） | 3 个调试标签的文字颜色/字号/描边 |
| **#113482** | TParagraphStyle | **4** | 本类 4 个（仅本类；无跨类引用） | 4 个调试标签的对齐 |
| **#113494** | TLabelTransformScaleAsInterface | **3** | #113489 Debug、#113590 City、#113602 Mountain 三个 composition 的 Transformations | 调试 + 城市 + 山脉标签的 ScaleAsInterface 行为 |
| **#18548** | TGFxInstanceDirectRenderHandler | **47** | 5 个类：InfoPanel 25 + Path 13 + PathZonePortee 4 + TGfxDescriptorDebugLabel 4 + Texte 1 | 所有 GFx 标签/路径渲染 handler（不是本类直接字段） |
| TRAN[61] | TransTableReference | 13 次 | Feedback 5 + RuseChrono 4 + 本类 4 | 所有 3D 标签的 UI 层/档位 |
| TRAN[193] | TransTableReference | 5 次 | 本类 4 + TUITacticalShootingCursorResource #115047 1 | 背景绘制方式（含准星） |
| TRAN[194] | TransTableReference | 5 次 | 本类 4 + 同一准星资源 #115047.TypeFace 1 | 字体 token（含准星） |
| #113481 | TTextStyle | 1 | 仅 #113480 | 可安全单独改（AdjustedArtilleryShot 的字色/字号） |
| #113478 / #113484 / #113498 | TModernWarfareLabelTransformation | 1 each | 本类对应 1 个对象 | 各自标签的 3D 偏移/缩放（各 top=True） |
| #113489 | TLabelTransformationComposition | 1 | #113496 | DebugIA 的变换管线（其 #113494 共享，见上） |
| #113490–#113493 | TLabelTransform* | 1 each | 仅 #113489 | 仅 DebugIA 的对应变换项 |
| #113483 / #113488 / #113497 / #113501 | TUIResourceTexture | 1 each | 本类对应 1 个对象 | 各自标签背景图（top=True） |

- 非共享：`LabelReferentiel` 的 4 个目标各入度 1；`TextureBG` 4 个各入度 1；`DefaultColor`/`DefaultLineColor`/`Margins` 是每对象自己的标量（4 个值相同，但不是共享对象）。
- 所以只有 **#113487、#113482、#113494、#18548、三个 TRAN token** 是真正需要先 clone/慎改的共享件；#113487、#113482 是本类内共享，#113494、#18548 与外部类共享。

### 1.5 被引用目标明细

**两个 TTextStyle（叶子；6 字段）：**

| 对象 | 用者 | FontSize | ColorUp | ColorBottom | ColorStroke | Stroke | AllowSmallFont |
|---|---|---:|---|---|---|---|---|
| #113481 | #113480 | 19.0 | (0,0,0,255) | (0,0,0,255) | (0,0,0,255) | —（缺省） | —（缺省） |
| #113487 | #113486/#113496/#113500 | 19.0 | (0,0,255,255) | (0,0,255,255) | (0,0,0,255) | —（缺省） | —（缺省） |

**TParagraphStyle #113482：** 只有 `VerticalAlignment=2`；`Alignment` 缺省（EXE 构造默认 0）。入度 4 全来自本类。

**LabelReferentiel 的 4 个目标：**

| 文件内名称 | 类 | 属性 |
|---|---|---|
| #113478 `AdjustedArtilleryShotLabelReferentiel` | TModernWarfareLabelTransformation | ScalePerAltitudeConstReso=1.5；Camera=TRAN[3] DefaultWorld；Scene2D=TRAN[192] Fx_Deplacement_Boat_Front；ConstnessFactor=0.5；PreTranslate=(0,-50,0)；PostTranslate=(0,0,200) |
| #113484 `CriticLabelReferentiel` | TModernWarfareLabelTransformation | 同上，PostTranslate=(0,0,800) |
| #113498 `StunLabelReferentiel` | TModernWarfareLabelTransformation | 同上，PostTranslate=(0,0,200) |
| #113489 `DebugLabelReferentiel` | TLabelTransformationComposition | `_ShortDatabaseName` + `Transformations`（List 5 项）：见下 |

DebugIA 的 5 项（按列表顺序 = apply 顺序）：

1. #113490 `TLabelTransformVerticalFollowView`：Camera=TRAN[3] DefaultWorld；ZOrientation=-9.0
2. #113491 `TLabelTransformFakePerspective`：ScalePerAltitudeConstReso=1.5；Camera=TRAN[3]；Scene2D=TRAN[192]；ConstnessFactor=0.5
3. #113492 `TLabelTransformPostTranslate`：Translation=(0,0,1000)
4. #113493 `TLabelTransformPreTranslate`：Translation=(0,-50,0)
5. #113494 `TLabelTransformScaleAsInterface`：0 属性（与 City/Mountain 的 composition 共用，入度 3）

**TUIResourceTexture 4 个：** 均 top=True、3 属性：`UsefulnessMask=8404992 (0x804000)`、`FileName`、`AsynchronousTextureSourceCarac=TRAN[66] Typeface3D_Title_CompensatePostProcess`。FileName 见 §1.2；四个入度各 1。

## 2. 声明属性逐项

> 运行时偏移以 `WarGame3.exe.orig` 只读静态为准（`descriptor` 指针为基；§4）。**未实机**。

### 2.1 `UI3DLayer`（TransTableReference；4/4；offset 0x0c）

- **含义**：3D/UI 层标识（TRAN 下标，**不是 ObjectReference**）。4/4 = `TRAN[61] Zoom12bis`。全库同一 token 共 13 次：本类 4 + TFeedbackLabelDescriptor 5 + TRuseChronoLabelDescriptor 4，是 3D 标签族共用层/档位标识。
- **典型值**：`TRAN[61] Zoom12bis`（唯一）。
- **EXE**：`TLabelInstance` 基类构造 `0xe5e840` 会同时收到 `descriptor+0x0c`（本字段）与 `descriptor+0x14`（LabelReferentiel），与 TFeedback 的 `TLabelInstance` 构造路径同型（`0x96e39e` 附近 push）。
- **改法/坑**：写 `tran:Zoom12bis`/下标，不写 `@id`；这是全局共享 token，换它用克隆 descriptor 做单变量测试（T-DBG-07）。TRAN 名 `Zoom12bis` 不能当"缩放档"的确定语义。

### 2.2 `TextureDrawer`（TransTableReference；4/4；offset 0x10）

- **含义**：背景贴图的绘制方式/抽屉 token。4/4 = `TRAN[193] Fx_Deplacement_Boat_Center`；全库 5 次（本类 4 + TUITacticalShootingCursorResource #115047 1）。
- **EXE**：`TDebugLabelInstance::update` 0x973230 把 `descriptor+0x10` 作为 ECX（fastcall 首参）、`descriptor+0x24` TextureBG 作为参数，一起传给 `0x10e5210`（矩形 + 纹理 + 颜色绘制 helper）——即它决定背景的绘制路径。
- **改法/坑**：TRAN 名是船特效名，与绘制方式无关；不要写 `@id`。未知 token 可能不画背景/报错。要换先 clone descriptor，T-DBG-07。

### 2.3 `LabelReferentiel`（ObjectReference；4/4；offset 0x14）

- **含义**：3D 标签的参照系/变换管线，**本类的偏移全在它里面**。4 个对象各不同、入度各 1：
  - #113480 → **#113478** `TModernWarfareLabelTransformation`（`AdjustedArtilleryShotLabelReferentiel`）
  - #113486 → **#113484** `TModernWarfareLabelTransformation`（`CriticLabelReferentiel`）
  - #113496 → **#113489** `TLabelTransformationComposition`（`DebugLabelReferentiel`，5 项）
  - #113500 → **#113498** `TModernWarfareLabelTransformation`（`StunLabelReferentiel`）
- **典型值**：三个 TModernWarfare... 都 `ScalePerAltitudeConstReso=1.5`、`Camera=TRAN[3] DefaultWorld`、`Scene2D=TRAN[192] Fx_Deplacement_Boat_Front`、`ConstnessFactor=0.5`、`PreTranslate=(0,-50,0)`；`PostTranslate` 的 z 分别 200 / 800 / 200。DebugIA 用 5 项 composition（见 §1.5）：VerticalFollowView(ZOrientation=-9) + FakePerspective + PostTranslate(0,0,1000) + PreTranslate(0,-50,0) + ScaleAsInterface。
- **改法/坑**：想改"偏移"去改这些 referentiel 里的 `PostTranslate.Translation` / `PreTranslate.Translation`（T-DBG-04），不要往本类加 `Translation`/`Offset`（严格 schema）；composition 的列表顺序就是 apply 顺序，不要排序；`#113494` 是共享件（3 个 composition），改/删它会影响 City/Mountain。4 个 referentiel 都是 top=True 且入度 1。
- **EXE**：`TLabelInstance` 基类构造 `0xe5e840` 收到 `descriptor+0x14`（LabelReferentiel）并挂到实例（TParagraphStyle 档记录 #113489 的 apply 经 vtable 末项 0xe67080）。

### 2.4 `Typeface`（TransTableReference；4/4；offset 0x18）

- **含义**：字族/字样 token。4/4 = `TRAN[194] ToVector`；全库 5 次（本类 4 + TUITacticalShootingCursorResource #115047.TypeFace 1）。
- **EXE**：`0x96e340` 把 `descriptor+0x18` 的地址交给文字设置函数 `0x10d5760`（与 `descriptor+0x1c` TextStyle、`descriptor+0x20` ParagraphStyle 的地址一起）——文字设置三参数之一。
- **典型值**：`TRAN[194] ToVector`（唯一）。
- **改法/坑**：不要写 `.ttf` 路径；`ToVector` 是全局 TRAN 名，不是字体名。可用的备选 token 未验证（其它标签的 `TextTypeface*`/`TextTypefaceName` 204/199/202/62 是同用途候选）；改前 clone descriptor，用 T-DBG-07 看字形。

### 2.5 `TextStyle`（ObjectReference；4/4；offset 0x1c）

- **含义**：文字外观（TTextStyle：FontSize / ColorUp / ColorBottom / ColorStroke / Stroke / AllowSmallFont）。`#113480→#113481`（独享，入度 1）：19、黑色上下、黑描边、无 Stroke/AllowSmallFont；`#113486/#113496/#113500→#113487`（入度 3）：19、蓝 (0,0,255,255)、黑描边、无 Stroke/AllowSmallFont。
- **EXE**：`0x96e340` 把 `descriptor+0x1c` 的地址交给 `0x10d5760`。
- **改法/坑**：**最直接的视觉调法**。#113481 可原地改；#113487 是 3 个共用，必须先 clone TTextStyle 并重指单个 TextStyle（`@id`）。两个样式都没有 `Stroke=True`/`AllowSmallFont`；只改 ColorStroke 不加 Stroke 可能看不到；颜色按 Color32 四元组写（按 RGBA 读，通道序未反编译确认）。详见 [TTextStyle.md](TTextStyle.md)。

### 2.6 `ParagraphStyle`（ObjectReference；4/4；offset 0x20）

- **含义**：段落样式/对齐（TParagraphStyle 在 NDF 只声明 Alignment、VerticalAlignment 两个 Int32）。4/4 → `#113482`；该对象只有 `VerticalAlignment=2`，`Alignment` 缺省（EXE 构造默认 0）；入度恰 4 全来自本类 4 个对象。
- **EXE**：`0x96e340` 把 `descriptor+0x20` 的地址交给 `0x10d5760`。
- **改法/坑**：4 个共用，改前 clone #113482 并重指；`VerticalAlignment=2` 是上/中/下哪个尚未验明（TParagraphStyle 档 T-PARAGRAPHSTYLE-02），不要当"2=居中"；严格 schema 里不能加 InterLine/LineWidth 等 EXE-only 字段。详见 [TParagraphStyle.md](TParagraphStyle.md)。

### 2.7 `TextureBG`（ObjectReference；4/4；offset 0x24）

- **含义**：标签背景贴图（TUIResourceTexture，叶子）。4 个互不相同、入度各 1、均 top=True：
  - #113480 → **#113483** `GameData:/Assets/2D/Interface/UseInGame/LabelIcons/Texture_Label_BG_AdjustedArtilleryShot.PNG`
  - #113486 → **#113488** `…/Texture_Label_BG_Critic.PNG`
  - #113496 → **#113497** `…/positive_warning_bg.png`
  - #113500 → **#113501** `…/Texture_Label_BG_Stun.PNG`
  四者都 `UsefulnessMask=8404992`、`AsynchronousTextureSourceCarac=TRAN[66]`。
- **EXE**：`TDebugLabelInstance::update` 把 `descriptor+0x24` 的指针作为参数与 TextureDrawer 一起传 `0x10e5210`。
- **改法/坑**：改 `TUIResourceTexture.FileName`（须有对应 TGV 在包内）或把 TextureBG 换到另一个 TUIResourceTexture；四个不共享，但都是 top-level——clone 后能否被引擎识别未证。详见 [TUIResourceTexture.md](TUIResourceTexture.md) 与 T-DBG-08。

### 2.8 `DefaultColor`（Color32；4/4；offset 0x28）

- **含义**：默认颜色；4/4 = `(128,128,128,128)`（中灰、alpha 128）。EXE 的 `TGfxInstanceDebugLabel` 构造 `0x966b90` 从 `descriptor+0x28` 读 4 字节（按 +0x2a/+0x29/+0x28/+0x2b 重排）→ 实例 `+0x50`；`0x9737d0` 追踪它，方法 5 把它传到 `TDebugLabelInstance +0x448`。
- **视觉角色未定**：可能是背景填充色/默认底色/默认文字色；与 TextStyle 的 ColorUp/ColorBottom 如何取舍未知（T-DBG-02）。
- **改法**：每对象自己的 Color32（非共享对象）；改一个不影响其他 3 个。先只改 #113480 看哪一部分颜色变化；alpha 128 是否=50% 透明未实机。

### 2.9 `DefaultLineColor`（Color32；4/4；offset 0x2c）

- **含义**：默认线色；4/4 = `(255,255,255,255)`。EXE 构造 `0x966b90` 从 `descriptor+0x2c` 读出并复制成 **8 份**写进实例 `+0x58..+0x74`；`0x96e340` 把它逐份复制到 8 个 `TDebugLabelInstance` 的 `+0x428..+0x444`；`TGfxInstanceDebugLabel` 方法 24 (`0x96c910`) 是直接返回 `[descriptor+0x2c]` 的 getter。
- **"8"** 与每个 `TGfxInstanceDebugLabel` 创建 **8 个** `TDebugLabelInstance` 一致，推测是逐行/逐槽默认色（未实机）。
- **改法**：每对象自己的 Color32，但 EXE 用在 8 个槽位——改色可能让多行一起变。先只改 #113480 看效果（T-DBG-02）。无 NDF 字段可单独设某一行的颜色。

### 2.10 `Margins`（EugFloat2；4/4；offset 0x30）

- **含义**：标签框的 X/Y 边距；4/4 = `(5.0, 3.0)`。EXE `TDebugLabelInstance::update` 0x973230 在 `0x973427–0x97343D` 读 `descriptor+0x30/+0x34`，从矩形左/上角减掉、加回右/下角（`x0-=m.x; y0-=m.y; x1+=m.x; y1+=m.y`），即背景框向外扩的 padding。
- **单位/坐标空间未验证**（像素？UI 单位？世界单位？是否随 DPI 缩放？）。
- **改法/坑**：每对象自己的两个 float；可小步 `(5,3)→(30,20)` 看框是否变大、字是否不动（T-DBG-03）；`(0,0)` 推测=无 padding；不要一次改太大以免遮挡其他标签。

## 3. 典型样本（原样）

**① 最"干净"的 AdjustedArtilleryShot：#113480（唯一用 19 号黑字 + 独享 TextStyle）**

```text
TDebugLabelDescriptor #113480  top=False  props=10
  UI3DLayer        = TRAN[61] Zoom12bis
  TextureDrawer    = TRAN[193] Fx_Deplacement_Boat_Center
  LabelReferentiel = -> #113478 TModernWarfareLabelTransformation ('AdjustedArtilleryShotLabelReferentiel')
  Typeface         = TRAN[194] ToVector
  TextStyle        = -> #113481 TTextStyle
  ParagraphStyle   = -> #113482 TParagraphStyle
  TextureBG        = -> #113483 TUIResourceTexture
  DefaultColor     = (128, 128, 128, 128)
  DefaultLineColor = (255, 255, 255, 255)
  Margins          = (5.0, 3.0)

#113481 TTextStyle: FontSize=19.0; ColorUp=(0,0,0,255); ColorBottom=(0,0,0,255); ColorStroke=(0,0,0,255)
#113482 TParagraphStyle: VerticalAlignment=2
#113478: ScalePerAltitudeConstReso=1.5; Camera=TRAN[3]; Scene2D=TRAN[192]; ConstnessFactor=0.5;
        PreTranslate=(0,-50,0); PostTranslate=(0,0,200)
#113483 TUIResourceTexture: UsefulnessMask=8404992;
        FileName='GameData:/Assets/2D/Interface/UseInGame/LabelIcons/Texture_Label_BG_AdjustedArtilleryShot.PNG';
        AsynchronousTextureSourceCarac=TRAN[66]
```

**② 唯一的 composition 样本 DebugIA：#113496 → #113489 → 5 个变换**

```text
#113496 TDebugLabelDescriptor
  LabelReferentiel -> #113489 TLabelTransformationComposition ('DebugLabelReferentiel')
  TextStyle        -> #113487 TTextStyle (19, 蓝；同时被 #113486/#113500 用)
  TextureBG        -> #113497 TUIResourceTexture ('…/LabelIcons/positive_warning_bg.png')
  DefaultColor=(128,128,128,128); DefaultLineColor=(255,255,255,255); Margins=(5,3)

#113489.Transformations = [ #113490, #113491, #113492, #113493, #113494 ]
  #113490 TLabelTransformVerticalFollowView  Camera=TRAN[3]; ZOrientation=-9.0
  #113491 TLabelTransformFakePerspective      ScalePerAltitudeConstReso=1.5; Camera=TRAN[3]; Scene2D=TRAN[192]; ConstnessFactor=0.5
  #113492 TLabelTransformPostTranslate        Translation=(0,0,1000)
  #113493 TLabelTransformPreTranslate         Translation=(0,-50,0)
  #113494 TLabelTransformScaleAsInterface     (0 属性；与 City/Mountain 的 composition 共用)
```

**③ 其余两条**与 ① 的差别只是：TextStyle #113487（蓝）、LabelReferentiel #113484/#113498、TextureBG #113488/#113501、父 descriptor 的 `_ShortDatabaseName` 和 VisibilityRange（见 §1.2 表）。

## 4. 运行时 / EXE / RTTI 静态证据（只读，未启动）

> 二进制：`data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`（Build 131544，imagebase 0x400000）。地址均为 VA；`re_xrefs.pkl` 的 xref 地址也是 VA。

### 4.1 类身份 / 构造 / 字段注册（与 NDF 10/10 对齐）

- 类名字符串 `TDebugLabelDescriptor` @file **0x158F7A4** / VA **0x19903A4**，xref `0x957e33 push`。字段名就在旁边：LabelReferentiel 0x19903BC、Typeface 0x19903D0、TextStyle 0x19903DC、ParagraphStyle 0x19903E8、TextureBG 0x19903F8、DefaultLineColor 0x1990404、Margins 0x1990418；UI3DLayer 0x198FE5C、TextureDrawer 0x198FE78、DefaultColor 0x196FA5C（复用串）。
- **类工厂 0x957dd0**：push 0x38（对象大小）、0x19903A4（类名）、0x95d630（构造器）、[0x2011cd4]（基类描述符）→ `0x54f140`；类描述符存 **[0x202ce24]**。对象总大小 0x38。
- **构造器 0x95d630**：`0x54ec90` → set vtable **0x1990348** → 把 `+0x0c..+0x34` 的 11 个 dword 全清 0（覆盖到 Margins 的 8 字节）。缺省字段的原生默认 = 0/null/False。
- **字段注册 0x95f5e0**：按 (offset, 0, name) 调 trait helper → `0x5658a0`，恰 10 条：

| offset | 字段 | trait helper |
|---|---|---:|
| 0x0c | UI3DLayer | 0x94ee00 |
| 0x10 | TextureDrawer | 0x94ee80 |
| 0x14 | LabelReferentiel | 0x94ec80 |
| 0x18 | Typeface | 0x94ed80 |
| 0x1c | TextStyle | 0x794300 |
| 0x20 | ParagraphStyle | 0x94ed00 |
| 0x24 | TextureBG | 0x9397d0 |
| 0x28 | DefaultColor | 0x6dd270 |
| 0x2c | DefaultLineColor | 0x6dd270 |
| 0x30 | Margins | 0x544be0 |

- **RTTI**：TD **0x1E8ABC4**，COL **0x1B81AA4**，vtable **0x1990348**（10 方法：0x955f40、0x5690b0、0x94d980、0x557690、0x55ab50、0x55ac80、0x530b30、0x5a0f10、0x55d5d0、0x563b90）。基类数组：`TDebugLabelDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。**直接基类 TBaseClass，不是 TGfxDescriptor**。`re_rtti.txt` 的相关 property traits 在 5600–5603、5688、7996。

### 4.2 消费链：从 Gfx 描述符到 8 个标签实例

`TGfxDescriptorDebugLabel`（TD 0x1E8A388、COL 0x1B80EF4、vtable 0x199030C，14 方法；基链 `TGfxDescriptorDebugLabel → TGfxDescriptorWithGFxInstanceDirectRenderHandler → TGfxDescriptor → TBaseClass → …`）的 vtable 方法 10 是构造入口：

1. **0x961ff0**：分配 **0xE8** 字节 → 调 **0x966b90**（`TGfxInstanceDebugLabel` 构造，set vtable 0x19921D8）。其基类构造 **0x9667d0** 把 `TGfxDescriptorDebugLabel*` 存到实例 `+0x28`。
2. **0x966b90**：`[实例+0x28] → +0x30` 得到 **TDebugLabelDescriptor***（偏移也由析构 `0x956d30` 释放 `[esi+0x30]` 交叉证明）。然后：
   - 读 `desc+0x28`（DefaultColor）4 字节（`+0x2a/+0x29/+0x28/+0x2b` 重排）→ 实例 `+0x50`；
   - 读 `desc+0x2c`（DefaultLineColor）→ 8 个 dword 写进实例 `+0x58..+0x74`（并设 `+0x98..+0x9f`=1、`+0xe0..+0xe7`=0）。
3. **0x96e340 一带**：再创建 **8 个 TDebugLabelInstance**（每次 0x44c 字节；vtable 0x1992258；TD 0x1E8F608、COL 0x1B84C28；基链 `TDebugLabelInstance → TLabelInstance → TUIComponent → …`）：
   - 把 `desc+0x0c`（UI3DLayer）与 `desc+0x14`（LabelReferentiel）传给 `0xe5e840`（`TLabelInstance` 基类构造）；
   - 把 `desc+0x18/0x1c/0x20` 的地址传给 **0x10d5760**（Typeface / TextStyle / ParagraphStyle 的文字设置；与 TFeedback 的静态路径同型）；
   - 把 `desc+0x2c`（DefaultLineColor）逐字节写入 8 个实例的 `+0x428..+0x444`；把 `desc+0x28`（DefaultColor）状态写到实例 `+0x448`。
4. **TDebugLabelInstance::update 0x973230**：从 `[实例+0x44]`（该构造设置的 descriptor 指针）读 `+0x30/+0x34` 的 **Margins**，在 0x973427–0x97343D 做矩形外扩；接着把 `desc+0x10` 作为 ECX（**TextureDrawer** token）、push `desc+0x24`（**TextureBG** 指针）、`+0x448` 状态等 → call **0x10e5210**（矩形 + 纹理 + 颜色绘制）。
5. **0x96c910**（TGfxInstanceDebugLabel 方法 24）：`mov eax,[ecx+0x28]; mov eax,[eax+0x2c]; ret`——直接返回 **DefaultLineColor** 的 getter。`0x9737d0` / `0x972830` 还会同步实例 `+0x50`（DefaultColor）到 `+0x4c/+0x48`。

**RTTI 补充**：`TGfxInstanceDebugLabel` TD 0x1E8F654、COL 0x1B84D08、vtable 0x19921D8；基链含 `TGfxInstanceRegistrationHelper<TGfxInstanceDebugLabel, TGfxInstanceDirectRender, TGfxDescriptor> → TGfxInstanceDirectRender → TGfxInstance → TSynchronisationItem3DWithProperties → …`（`re_rtti.txt` L5799–5802）。两个运行时类 `TGfxInstanceDebugLabel` / `TDebugLabelInstance` 不在 NDF 375 类里，只在 EXE RTTI。

### 4.3 上游 `TWorldConstantes` 与静态 xref 的边界

- `TWorldConstantes` 类名 0x19B9E64；类工厂 0xBB3F30；大小 0x30、构造器 0xBB7620；类描述符 `[0x204B808]`；构造器把 this 存到 singleton 全局 **`[0x2036854]`**。字段注册 0xBB9530：0x18 **UnitStealthBonus**（EXE 侧已注册但 NDF 无此声明/无实例，可能基类或历史）、0x1c HelperVisibility、**0x20 GfxTextDebugIA、0x24 GfxTextStun、0x28 GfxTextCritic、0x2c GfxTextAdjustedArtilleryShot**。
- 全二进制对 `[0x2036854]` 的直接代码引用共 7 处；除构造/析构/工厂外，只有：
  - **0xA98E55** 读 `[eax+0x1c]` = HelperVisibility；
  - **0xBDBC21** 取 singleton，**0xBDBC2D** 读 `[eax+0x2c]` = **GfxTextAdjustedArtilleryShot** →（0x629440 创建实例）。
  - 0xBDBC21 所在函数 0xBDBAB0，被 `TCurrentElementFeedbackManager` / `TCurrentProductionFeedbackManager` 的 vtable slot 10 与 `TCurrentSelectionFeedbackManager` 的 slot 35 引用。
- **GfxTextCritic / GfxTextDebugIA / GfxTextStun 没有找到通过 singleton 指针直读的 xref**（它们只在字段注册里出现字符串）。它们可能经间接路径/脚本/反射，或部分未启用——不要假设 4 条都会在游戏里显示。
- 另有 0xA98E55 读的是 HelperVisibility 字段（与本类无关），不混淆。

### 4.4 什么被证明了、什么没有

| 已证（只读数据 + EXE 静态） | 未证（待 T-DBG-*） |
|---|---|
| 4 实例、10 字段 40/40、无隐藏字段；4 条入边全部来自 `TGfxDescriptorDebugLabel.DebugLabelDescriptor` | 4 条标签的可见文案、触发事件、是否 debug-only |
| 10 个字段的 native 偏移与类型；构造清零；RTTI 基类 `TBaseClass` | DefaultColor / DefaultLineColor 的精确视觉用途与与 TextStyle 的覆盖关系 |
| 上游 `TWorldConstantes #115029` 的 4 个 GfxText* 与 4 个父 descriptor；#18548 共享 | GfxTextCritic / DebugIA / Stun 是否真的被原生路径消费 |
| `TGfxDescriptorDebugLabel → TGfxInstanceDebugLabel → 8×TDebugLabelInstance`；字段被读入的位置（0x966b90 / 0x96e340 / 0x973230） | Margins 的单位/坐标空间；8 个槽位怎样与文本行对应 |
| Labels 的 `TextStyle` / `ParagraphStyle` / `TextureBG` / `LabelReferentiel` 全部经 EXE 传入 | TRAN token 的枚举域/合法候选；VerticalAlignment=2 的方向 |
| 共享：#113487、#113482、#113494、#18548、TRAN | clone 引用目标（top=True）后引擎是否接受；Color32 字节序 |

## 5. 怎么用 / 怎么改（对象链与编辑器）

1. **定位**：不在 `/unit` 页（不是单位链）。若编辑器有对象页，按 `TWorldConstantes #115029 → GfxTextAdjustedArtilleryShot/GfxTextCritic/GfxTextDebugIA/GfxTextStun → TGfxDescriptorDebugLabel → DebugLabelDescriptor → TDebugLabelDescriptor #113480/#113486/#113496/#113500` 逐层钻取；或按 id 直接打开。四个槽位对应关系见 §1.2。
2. **只改文字外观**：改 `TextStyle`。#113481 独享，可原地改；#113487 共享 3 个，先 clone TTextStyle、再改对应 `TDebugLabelDescriptor.TextStyle`（`@id`）。两个都是字号 19、无 Stroke、无 AllowSmallFont；改描边需 `Stroke=True`。
3. **改对齐**：clone TParagraphStyle #113482（`VerticalAlignment=2`），重指一个对象的 `ParagraphStyle`，再做 T-PARAGRAPHSTYLE-02（值→上/中/下）。
4. **改字体/层/绘制方式**：`Typeface=TRAN[194]`、`UI3DLayer=TRAN[61]`、`TextureDrawer=TRAN[193]`；都是 TRAN 全局标识符（`tran:<名>`），不是对象引用；不要写 `@id` 或资源路径。先 clone descriptor，逐项 T-DBG-07。
5. **改偏移**：去 `LabelReferentiel` 的 `TModernWarfareLabelTransformation.PreTranslate/PostTranslate`（#113478/#113484/#113498），或 DebugIA 的 #113492/#113493（composition 5 项，顺序=apply 顺序，不要排序）。`#113494` 是共享件（Debug/City/Mountain），谨慎。
6. **改背景**：`TextureBG` 指向 TUIResourceTexture；改其 `FileName`（包内有对应 TGV）或换指针；四张图不共享，但 top=True，clone 风险未测（T-DBG-08）。
7. **改默认色/边距**：`DefaultColor`、`DefaultLineColor`、`Margins` 是每对象标量（4 个值相同，不是共享对象）；改单个只影响该标签，但 DefaultLineColor 会被复制到 8 个槽（T-DBG-02/03）。
8. **克隆与隔离**：`clone TDebugLabelDescriptor` → 改父 `TGfxDescriptorDebugLabel.DebugLabelDescriptor` 指针；共享/参照系也要按需 clone/repoint（T-DBG-09）。父 descriptor 是 top=True、`TGfxDescriptorDebugLabel` 自己也被 TWorldConstantes 指向；不要就地改共享 `#18548`。改前备份 everything.ndfbin；所有 tests 由 lead 统一通道执行。

## 6. 坑（浓缩版）

1. **不是 TGfxDescriptor、不是单位模块**：本类直接基类 TBaseClass；与 TGfxDescriptorDebugLabel 是组合关系；不参与 Depiction/网格/LOD/模块表；T-34 不可达。
2. **不能按名字搜**：4/4 无 ClassNameForDebug/_ShortDatabaseName、top=False；只能按 id 或沿全局链进。
3. **TGfxDescriptor 不直接引用本类**：其档案里的 "DebugLabel" 是注册 helper 与 #18548 的共享（47 入边/5 类，其中 TGfxDescriptorDebugLabel 4 条）；本类入边只有 4 条，不要误写 5。
4. **共享件**：#113487（TTextStyle）3 个共用；#113482（TParagraphStyle）4 个共用（仅本类）；#113494（ScaleAsInterface）3 个 composition 共用（Debug/City/Mountain）；#18548 handler 47 入边/5 类。改前 clone。
5. **TRAN 三 token 共享且名不符实**：UI3DLayer 61（13 次）、TextureDrawer 193、Typeface 194（各 5 次，含准星）；写 `tran:` 而非 `@id`；不要当字体/贴图路径。
6. **偏移不在本类**：在 `TModernWarfareLabelTransformation` 或 `TLabelTransformationComposition` 子变换里（Pre/PostTranslate 等）。严格 schema；不要加 `Translation`/`Offset`/`Time` 等未声明字段（EXE 也无隐藏字段）。
7. **不要与 TFeedbackLabelDescriptor 混**：后者是 TWorldInterface #115030.FeedbackTextManager 的 5 条屏幕反馈浮字（11 字段，含 TotalTime/Fade/Offsets/UseInputColor），入口/机制/字段不同。本类没有时间/淡入淡出/UseInputColor。
8. **不要与 TDebugLabelInstance / TGfxInstanceDebugLabel / TDebugModuleDescriptor 混**：前两者是 EXE 运行时类（不在 NDF），后者是单位 Debug 模块。
9. **DefaultColor/DefaultLineColor 是每对象标量**（值同但对象不共享）——改一个只影响该标签；#113487/#113482 才是对象共享。它们被 EXE 读入状态（DefaultLineColor→8 槽）但视觉角色未定，不要假定覆盖 TextStyle。
10. **全部 4×10 字段有值**（无稀疏）；EXE 构造清零，缺字段的运行时默认=0/null，TRAN=0/空引用不是合法值；不要删字段。
11. **两个 TTextStyle 都无 Stroke、无 AllowSmallFont**；只改 ColorStroke 不加 Stroke=True 可能无效；ColorUp/ColorBottom 相同；Color32 字节序（RGBA 假设）未反编译确认。
12. **Margins 单位未测**；小步改，别写很大。
13. **GfxText* 消费不对等**：静态 xref 只见 GfxTextAdjustedArtilleryShot 被直读；其余 3 个是否真显示未知。
14. **top=True 的目标**：LabelReferentiel/TextureBG/TGfxDescriptorDebugLabel 是 top 层；clone 之后引擎是否接受仅指针替换未测。
15. **核心工具未包含本类**：`core/deep_clone.py` 的 CLONE_CLASSES 不含本类及其目标；单位深克隆不会涉及它。编辑本链用全表/对象工具，别挂到 /unit 模块表。
16. **未实机**：所有 "视觉/触发" 结论来自命名与静态反汇编；T-DBG-01..10 仍 not_run。

## 7. 测试规格（全部 `not_run`；由 lead 的统一测试通道执行，子 Agent 不启动游戏）

| id | 做什么 | 判读 |
|---|---|---|
| **T-DBG-01** | 标签识别/触发：备份后 #113480 的 #113481 改品红；3 个共享样式先 clone 成不同亮色（绿/青/黄）重指 #113486/#113496/#113500.TextStyle；依次触发炮兵校射/落点、暴击/严重命中、AI 调试显示、压制/眩晕状态，截图记颜色/文字。 | 某颜色只在某事件出现→该槽可见文案/触发确定；4 种都没出现→可能 debug-only，需另开调试模式；3 个共享色一起变属预期。 |
| **T-DBG-02** | DefaultColor / DefaultLineColor 的角色：只把 #113480.DefaultColor (128,128,128,128)→(255,0,255,255)，触发看文字/背景/线/框哪一项变；恢复后只把 DefaultLineColor→(0,255,0,255) 再看；以 TextStyle 改色作阳性对照。 | DefaultColor 变→填充/底色类；DefaultLineColor 变→线/行/边类；都不变而 TextStyle 变→二者只是 fallback/未用；记录是否逐行。 |
| **T-DBG-03** | Margins：#113480.Margins (5,3)→(30,20)，再试 (0,0)；触发看背景框/边界、文字位置、命中区与相邻标签。 | 框变大而字不动→padding；都动→参与整体布局；完全不变→可能走别的实例/尺寸路径。 |
| **T-DBG-04** | 偏移在 LabelReferentiel：#113478.PostTranslate z 200→400（再 0/1000），看锚点/高度；恢复后 #113478.PreTranslate y -50→-150。DebugIA 改 #113492.Translation z 1000→500 与 #113493 y -50→-150（或改 #113489 列表）。 | z 变→标签高度/锚点变，估单位；不动→变换未生效或单位尺度抵消。 |
| **T-DBG-05** | ParagraphStyle：clone #113482→g_ps，重指 #113480.ParagraphStyle；依次改 VerticalAlignment=2→0/1/3/4（必要时补 Alignment=0/1/2），看文字块位置；最好 2–3 行文本。 | 记录值→上/中/下及 0 默认；完全无变化→可能需多行/文本框宽度，或字段未消费。 |
| **T-DBG-06** | 共享验证：#113487.ColorUp 改品红（3 个共用），触发 3 个标签；再试 #113487.Stroke=True 看描边；对照 #113481。 | 3 个同时变色→共享成立并验证标签可见；再 clone #113487 单指一个做隔离。 |
| **T-DBG-07** | TRAN 域：clone #113480 生效后单变量 (A) UI3DLayer 61→64；(B) Typeface 194→204 或 66；(C) TextureDrawer 193→合法候选；看出现/消失/字形/背景。 | A 特定缩放/层出现→层/缩放档；B 字形变化→字体；C 绘制变化→drawer 枚举；无效/崩溃则弱绑定或 token 非法。 |
| **T-DBG-08** | TextureBG：#113480.TextureBG 换成 #113488 或 #113497，看背景变图；再新增一张 TGV PNG 并把 FileName 指过去。 | 背景随目标变→字段是背景图；改 FileName 无效→检查 TGV 写入的 pack/大小写/路径。 |
| **T-DBG-09** | 克隆隔离/顶层：clone #113480→g_dbg，把 #113479.DebugLabelDescriptor 指 g_dbg，看 AdjustedArtilleryShot 是否仍显示；同时 clone #113482/#113487 等共享件并重接。 | 显示不变→可按普通对象 clone、不需 top 枚举；不显示/异常→需额外注册或 top 标记。 |
| **T-DBG-10** | GfxText* 是否都被真实消费：把 #115029.GfxTextCritic 临时指向 #113496（或互换 Critic/Stun），触发看外观随字段还是随触发类型；再只留一个/置空。 | 外观随字段→该字段是实际入口；不变→可能只有部分字段被消费（静态只见 AdjustedArtilleryShot 直读）。 |

## 8. 不确定项 / open_questions（摘要）

1. **可见文案/触发**：4 条标签什么时候显示、显示什么字、最多几行？NDF 无文本/本地化/触发字段；靠 T-DBG-01。
2. **DefaultColor / DefaultLineColor 的精确视觉角色**：被读入状态/8 行槽（EXE 已证），但背景/边框/线/默认字色哪一种、是否盖过 TextStyle 的颜色未测。
3. **Margins 的单位/坐标空间**：代码中是矩形外扩 padding；像素/UI/世界单位？负值/大值？未测。
4. **TRAN 枚举域**：61 Zoom12bis / 193 Fx_Deplacement_Boat_Center / 194 ToVector 名称与用途不符；合法替代有哪些？这些名字是否只是全局表里的弱标识？未测。
5. **参照系选择的依据**：Critic 的 z=800 vs 其余 200；DebugIA 用 5 项 composition（VerticalFollowView ZOrientation=-9、FakePerspective、PostTranslate 1000、PreTranslate -50、ScaleAsInterface）——视觉差异/单位/为何不用简化类型未测。
6. **8 个 TDebugLabelInstance**：是否=最多 8 行/8 个槽？文字由谁按行喂入？单行标签用哪个槽？8 个 DefaultLineColor 槽与 TextStyle 颜色如何配合？
7. **GfxText* 不对等**：静态 xref 只见 GfxTextAdjustedArtilleryShot 被直读（0xBDBC21 取 singleton、0xBDBC2D 读 +0x2c），其余 3 个没有直读 singleton 的指令；它们是死字段/由脚本/反射访问，还是我漏了间接路径？
8. **VisibilityRange（父 descriptor）**：AdjustedArtilleryShot/DebugIA=TRAN[4] JustAfterShadingScene；Critic/Stun=TRAN[195] FX_Binder_Avion_Reacteur_NoFlameNoSmoke；这两个 token 名称像渲染 pass 而非距离，实际控制什么未证（不属本类字段，但影响可见性）。
9. **TWorldConstantes 的 EXE 额外字段 UnitStealthBonus（0x18）**：NDF 未导出、未实例化；是基类字段还是历史字段？与本链无关但说明 EXE 反射可多出字段（本类没有隐藏字段）。
10. **clone 与 top-level**：本类 top=False，但引用目标均 top=True；clone 目标后仅换指针引擎是否接受、是否需登记未测（T-DBG-09 只覆盖本类）。
11. **Color32 字节序/alpha**：按 RGBA 读；EXE 在 0x966b90 按 +0x2a/+0x29/+0x28/+0x2b 重排，实际内存可能 BGRA 或别的布局；alpha=128 是否 50% 透明未验证。
12. **扫描范围**：只重算 `data/ndf/everything.ndfbin` 与 `WarGame3.exe.orig`；其它 ndfbin/补丁层/版本是否还有 TDebugLabelDescriptor 或第二组 GfxText* 未扫。
13. **可见性可达**：这些标签是否只在开发/调试模式启用？4 个父 descriptor top=True 且由单例引用，但何时创建实例、是否有游戏规则依赖未追到底。
14. **类型 trait 名称**：字段 trait helper 地址已由偏移/值类型交叉验证；未逐条打印其 RTTI 全名，不影响 NDF 结论。

## 9. 来源与复核（本轮查过的）

| 来源 | 用途 / 结论 |
|---|---|
| [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2–§3 | 深度档案键、key_fields 覆盖所有声明属性、tests 只写规格 |
| [data/reports/schema_reference.json](../../../data/reports/schema_reference.json) L21896 起 | TDebugLabelDescriptor：objects=4、10 props，used=total=4、fill=1.0 |
| [data/schema/unit_schema/class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) L2832 / L4668 起 | TDebugLabelDescriptor 与 TGfxDescriptorDebugLabel 声明 |
| [docs/UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L445–446、L587 | 两个类汇总行；TWorldConstantes 5 字段 |
| [docs/UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) L452、[docs/UNIT_EDITOR.md](../../UNIT_EDITOR.md) L57/L111、[docs/NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) | 值语法 `tran:`/`@`；TRAN 是全局标识符表不是本地化文本 |
| [TParagraphStyle.json](../../../data/modules/deep/TParagraphStyle.json) / [.md](TParagraphStyle.md) | #113482：VerticalAlignment=2、入度 4 全来自本类；T-PARAGRAPHSTYLE-02 |
| [TTextStyle.json](../../../data/modules/deep/TTextStyle.json) / [.md](TTextStyle.md) | #113481 / #113487 的 6 字段值、#113487 3 向共享与 Color32 语义注意 |
| [TFeedbackLabelDescriptor.json](../../../data/modules/deep/TFeedbackLabelDescriptor.json) / [.md](TFeedbackLabelDescriptor.md) | 另一条 3D 标签链；TLabelInstance ctor 0xe5e840、文字 0x10d5760 的对照证据 |
| [TGfxDescriptor.json](../../../data/modules/deep/TGfxDescriptor.json)、[TGfxDescriptorInfoPanelEtiquette3D.json](../../../data/modules/deep/TGfxDescriptorInfoPanelEtiquette3D.json) | GFx 标签族、#18548 47 入边/5 类、TGfxInstanceRegistrationHelper |
| [TLabelTransformationComposition.json](../../../data/modules/deep/TLabelTransformationComposition.json) / [.md](TLabelTransformationComposition.md) | #113489 的 5 项子变换、#113494 被 3 个 composition 共用 |
| [TUIResourceTexture.json](../../../data/modules/deep/TUIResourceTexture.json) / [.md](TUIResourceTexture.md) | 4 个 TextureBG 是 TUI 贴图；5,063 条 FileName→TGV 全量校验 |
| [archive/research/rd_mod-src/development/docs/DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) L285 | 仓库内社区文档：3D 浮动标签属数据驱动（未点名本类） |
| `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/{visuals,text-settings,interface}.md` | 通读；DebugLabel/GfxText 字段 0 命中，无字段级资料 |
| `docs/modules/00-overview.md`、[03-visual.md](../03-visual.md) | grep DebugLabel/TDebugLabelDescriptor：0 命中；03-visual L143–152 仅 TUIResourceTexture 汇总 |
| `archive/shelved/reverse_engineering/re_rtti.txt` L5600–5603、5631、5663、5688、5799–5802、7938–7941、7996 | RTTI 名与 property traits |
| `data/orig/WarGame3.exe.orig` + `archive/shelved/reverse_engineering/re_xrefs.pkl` | 只读 pefile/capstone：类工厂/构造器/字段注册/vtable/RTTI/消费链（地址见 §4 与 JSON `exe_evidence`） |
| Web（2026-12-22） | 查询 "TDebugLabelDescriptor" Wargame Red Dragon / "TGfxDescriptorDebugLabel" / "GfxTextDebugIA"：无字段级命中，未采信 |

---

**复核数字（本档案引用的关键数）**：类索引 242 · 4 实例 · 10 属性 · 40/40 填充 · 4 条入边/入度各 1 · 16 条 ObjectReference 出边→11 目标 · 12 条 TRAN · 前向闭包并集 20 · 祖先 9 · T-34 交集 0 · TWorldConstantes 闭包含 4/4 · TWorldInterface 闭包不含 · #113487 入度 3 · #113482 入度 4 · #113494 入度 3 · #18548 入度 47（5 类） · TRAN[61] 13 次 · TRAN[193]/[194] 各 5 次 · TTextStyle #113481 入度 1。
