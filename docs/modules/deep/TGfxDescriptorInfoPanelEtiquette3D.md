# TGfxDescriptorInfoPanelEtiquette3D · 图形描述符信息面板标签3D（3D 浮动信息面板/目标标签样式）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-etiquette3d` · 状态 **needs_test** · 置信度 **确定**（结构/数量/取值均为本轮只读重算；运行时用途与 24 个预设的 UI 映射是推断，见 §9）
> 机器可读版：[`data/modules/deep/TGfxDescriptorInfoPanelEtiquette3D.json`](../../../data/modules/deep/TGfxDescriptorInfoPanelEtiquette3D.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 602,046 次属性使用）+ `data/reports/schema_reference.json` + 只读 EXE/RTTI。**未启动游戏、未改 NDF。**

## 0. 一句话

**25 个 3D 浮动信息面板标签的“样式描述符”**：只存 5 个颜色（正文/正文底/标题/标题底/分隔线）、2 个渲染 TRAN（VisibilityRange/Layer）、1 个渲染处理器指针和 1 个 ObjectiveManager 指针——**没有文字、字体、字号、图标、坐标、时长**。24 个匿名预设经 `TGfxBuilder → TGfxDescriptor.SousElements['info_panel']` 交付；另 1 个具名 `#18545`（`GfxDescriptorFumigeneText3D`）挂在全局 `TBaseUniteConstantes.GfxFumigeneEtiquette` 上，是烟雾云文字标签的样式。**不在任何单位链上，T-34 与全部 2,204 个地面单位都不用。**

| 问题 | 结论 |
|---|---|
| 它是什么 | 3D 浮动 info-panel 标签（标题栏 + 正文 + 可选分隔线）的**配色/渲染样式**；内容与字体由引擎/运行时提供 |
| 实例/属性 | 25 个对象；10 个声明属性（5 Color32 + 2 TRAN + 2 ObjectReference + 1 TableString）；合计 208 次属性使用 |
| 谁引用它 | 全库只有 **25 条入边**：`TGfxDescriptor.SousElements`（MapList key=`'info_panel'`）24 条 → 24 个匿名预设；`TBaseUniteConstantes.GfxFumigeneEtiquette` 1 条 → `#18545`。无其他来源 |
| 它引用谁 | `GFxInstanceDirectRenderHandler → TGFxInstanceDirectRenderHandler #18548`（25/25）；`ObjectiveManager → TNewObjectiveManager #113511`（24/24，除 #18545）；无其他 ObjectReference |
| 25 个怎么分 | 24 个匿名预设 = 24 组 `TGfxBuilder → TGfxDescriptor → 本类`；+ 1 个顶层具名烟雾样式 `#18545`。匿名组内 = 8 棕色 + 13 四色 + 3 黑底 |
| 共享 | 本类 25 个对象彼此不共享（各入度 1）；共享在下一层：**#18548 被 47 条入边 / 5 个类共用**；**#113511 被 24 个预设共用**；`Layer` 的 `TRAN[50]` 全类共用（全库只此一处用） |
| 单位可达 | 反向祖先闭包 74 个对象（25 本类 + 24 TGfxDescriptor + 24 TGfxBuilder + 1 TBaseUniteConstantes），**没有一个单位/模块**。T-34 `#19914` BFS 295 个对象，本类 0 命中 |
| 最大坑 | ① 无文字/字体；② 24 个匿名预设无名字、builder 无入边、无法按名查；③ `#18548`/`#113511` 共享；④ VisibilityRange 是 TRAN 不是距离；⑤ `_ShortDatabaseName` 只是描述符名，不是屏显文字 |

## 1. 全量数据画像

### 1.1 类声明

- 类索引 **48**（`n.classes`）。25 个实例；0 个 `ClassNameForDebug`（类甚至不声明这个属性）。
- 10 个声明属性（括号为 `n.properties` 下标）：

| # | 属性 | 类型 | 填充 | 一句话 |
|---|---|---|---:|---|
| 1 | `VisibilityRange` (305) | TransTableReference | 25/25 | 渲染 pass/可见层 token（**不是**距离） |
| 2 | `_ShortDatabaseName` (306) | TableString | **1/25** | 只有 #18545 有：`GfxDescriptorFumigeneText3D` |
| 3 | `GFxInstanceDirectRenderHandler` (307) | ObjectReference → TGFxInstanceDirectRenderHandler | 25/25 | 全部 → `#18548` |
| 4 | `TextColor` (308) | Color32 | 25/25 | 正文字色 |
| 5 | `BackgroundColor` (309) | Color32 | 25/25 | 正文底色 |
| 6 | `TitleColor` (310) | Color32 | 25/25 | 标题字色 |
| 7 | `TitleBackgroundColor` (311) | Color32 | 25/25 | 标题底色 |
| 8 | `Layer` (312) | TransTableReference | 25/25 | 全部 → `TRAN[50] MaterialBezierLine_Vision` |
| 9 | `LineColor` (1455) | Color32 | **8/25** | 8 个棕色预设全是 `(255,255,255,179)` |
| 10 | `ObjectiveManager` (1456) | ObjectReference → TNewObjectiveManager | **24/25** | 除 #18545 外全部 → `#113511` |

这 10 行与 `schema_reference.json` 的 objects=25 和 10 个 prop 的 used/fill 完全一致（25/25、24/25、8/25、1/25）。注意 NDF 声明顺序与 EXE 反射块顺序不同：EXE 0x15903b0 只列 6 个（TextColor, BackgroundColor, TitleColor, TitleBackgroundColor, LineColor, ObjectiveManager，见 §4.1），另 4 个疑似来自基类。

### 1.2 25 个实例与属性数

```
#18545
#113510  #113514  #113517  #113520  #113523  #113526  #113529  #113532
#113535  #113538  #113541  #113544  #113547  #113550  #113553  #113556
#113559  #113562  #113565  #113568  #113571  #113574  #113577  #113580
```

- 属性数：`#18545` = 8；8 个棕色预设 `#113510–#113532` = **9**（多 `LineColor`）；其余 16 个 = 8。合计 8 + 8×9 + 16×8 = **208 次属性使用**。
- **0/25 有 `ClassNameForDebug`**；**1/25 有 `_ShortDatabaseName`**（仅 #18545）。
- #113510–#113532 中相邻 id 差 3（#113510→#113514 差 4，中间是 `TNewObjectiveManager #113511` 与下一组的 `TGfxBuilder #113512`/`TGfxDescriptor #113513`），其后一路步长 3。

### 1.3 两条交付路径（对象图）

**路径 A — 24 个匿名预设：24 组三连对象 `TGfxBuilder → TGfxDescriptor → 本类`**

24 组在 id 上连续：`#113508–#113580` 共 73 个 id = 24×3 个（builder, descriptor, 本类） + 1 个插在首组后的 `TNewObjectiveManager #113511`。

```text
TGfxBuilder #113508  (top-level；唯一字段 GfxDescriptor)
  └ GfxDescriptor → TGfxDescriptor #113509  (唯一字段 SousElements；没有 _ShortDatabaseName)
       └ SousElements: MapList { 'info_panel' → TGfxDescriptorInfoPanelEtiquette3D #113510 }
            ├ VisibilityRange=TRAN[4], TextColor=(255,255,250,255),
            ├ BackgroundColor=(88,63,41,179), TitleColor=(255,255,117,255),
            ├ TitleBackgroundColor=(88,63,41,179), LineColor=(255,255,255,179),
            ├ GFxInstanceDirectRenderHandler → #18548
            ├ ObjectiveManager → #113511
            └ Layer=TRAN[50]

… 下一组 #113512→#113513→#113514；之后 #113515→#113516→#113517 … 最后一组 #113578→#113579→#113580
```

- 24 个 `TGfxBuilder`：各只有 `GfxDescriptor` 1 个属性，**全部是 top-level（`top_objects`）**，**入边 0**。
- 24 个 `TGfxDescriptor`：各只有 `SousElements` 1 个属性；MapList 只有 1 个键 `'info_panel'`。全库 `SousElements` 只有这 24 条、只有这一个 key。
- 24 个 `TGfxBuilder` 之外，`TGfxDescriptor` 全库共 25 个：第 25 个是 `#113507`（top-level；`_ShortDatabaseName='GfxFeedbackPrincipal_Batiment'`；被 `TApparenceModelModuleDescriptor #114241` 引用；**没有** SousElements），不属于本类路径。
- 引擎如何选这 24 个 builder（按类枚举/按 TOPO 顺序/硬编码索引）NDF 中无证据；**不要假设 id 顺序就是游戏语义顺序**。

**路径 B — #18545：全局烟雾文字样式**

```text
TBaseUniteConstantes #18529  (top-level，0 入边，19 个字段)
  ├ GfxFumigene              → TTimelyReceiverFactoryCarrier #18544
  │                              └ DepictionTemplate → TDepictionTemplate #18557
  │                                   ├ DepictionAlternatives → [#18561 {SelectorId='high',
  │                                   │      MeshDescriptor #18564: CommonData:/Assets/3D/Editor/FxBatiment.Ase2NdfBin,
  │                                   │      UsefulnessMask 81920; AdditionalMaterialTags #18565}]
  │                                   ├ Selector → TDebugDepictionSelector #18562
  │                                   └ Actions {'fumigene' → TSequencingActionHappening #18563
  │                                        → TActionCall #18566 '_ShortDatabaseName'='FxFumigeneWithParams',
  │                                          Action=TRAN[54], NamedParams Par_Fumigene_Color/Alpha/KillSprayParticles}
  └ GfxFumigeneEtiquette    → TGfxDescriptorInfoPanelEtiquette3D #18545   ← 本类唯一具名实例
                                   {VisibilityRange=TRAN[4], _ShortDatabaseName='GfxDescriptorFumigeneText3D',
                                    GFxInstanceDirectRenderHandler→#18548,
                                    TextColor=(255,255,255,255), BackgroundColor=(0,0,0,180),
                                    TitleColor=(220,220,220,255), TitleBackgroundColor=(96,96,96,128),
                                    Layer=TRAN[50]}     ← 没有 LineColor、没有 ObjectiveManager
```

- `TBaseUniteConstantes.GfxFumigene` 是**烟雾云/烟幕的效果**（空网格 `FxBatiment` + `FxFumigeneWithParams` action）；`GfxFumigeneEtiquette` 是并列的文字样式，不是效果本体。
- `rd_mod` 的 `DATA_MODEL.md` 把本类归到“3D 浮动标签”，并点名“烟雾云文字标签 `GfxDescriptorFumigeneText3D`”。

### 1.4 24 个匿名预设的配色分组

| 组 | id | 特征 |
|---|---|---|
| 棕色组（8） | #113510,#113514,#113517,#113520,#113523,#113526,#113529,#113532 | 正文底棕 `(88,63,41,179)`、正文奶白（#113532 纯白）、分隔线 `(255,255,255,179)`；标题底前 4 棕后 4 灰 `(96,96,96,255)`；标题字 黄×2 / 灰×2 / 白×4；VR 6×4 + 2×196（#113526/#113532） |
| 四色组（13） | 深蓝 `(10,10,128,128)`：#113535,#113547,#113559,#113562；浅蓝 `(51,133,215,192)`：#113538,#113550,#113565；深绿 `(50,110,50,192)`：#113541,#113553,#113568；深红 `(128,0,0,128)`：#113544,#113556,#113571 | 正文白、标题白、标题底 `(96,96,96,255)`，**无 LineColor**。 VR 分配：64→#113535/538/541/544；4→#113547/550/553/556；198→#113562/565/568/571；197→#113559（仅深蓝） |
| 黑底组（3） | #113574（白字）、#113577（绿字 `(0,255,0,255)`）、#113580（蓝字 `(0,0,255,255)`） | 正文底 `(0,0,0,128)`、标题白、标题底 `(96,96,96,255)`，无 LineColor，VR=4 |
| 单个烟雾样式 | #18545 | 黑底 `(0,0,0,180)`、白字、标题 `(220,220,220)`、标题底 `(96,96,96,128)`、VR=4、只有 8 个属性 |

**这 24 个预设没有任何名字、字符串或枚举**：`_ShortDatabaseName` 24/24 缺失，`ClassNameForDebug` 全部没有。分组（棕/四色/黑底、4 个 VisibilityRange）是数据上可数的唯一结构线索；它们与阵营、目标级别、状态、菜单的对应关系**未知**。

### 1.5 25 个实例全表

（颜色按 RGBA 四元组原样；`—` 表示该字段未填）

| id | 载体 | VR | TextColor | BackgroundColor | TitleColor | TitleBackgroundColor | LineColor | 其他 |
|---|---|---|---|---|---|---|---|---|
| #18545 | TBaseUniteConstantes.GfxFumigeneEtiquette | 4 JustAfterShadingScene | (255,255,255,255) | (0,0,0,180) | (220,220,220,255) | (96,96,96,128) | — | 名=`GfxDescriptorFumigeneText3D` |
| #113510 | TGfxBuilder #113508→TGfxDescriptor #113509 | 4 | (255,255,250,255) | (88,63,41,179) | (255,255,117,255) | (88,63,41,179) | (255,255,255,179) | OM#113511 |
| #113514 | #113512→#113513 | 4 | (255,255,250,255) | (88,63,41,179) | (255,255,117,255) | (88,63,41,179) | (255,255,255,179) | OM#113511 |
| #113517 | #113515→#113516 | 4 | (255,255,250,255) | (88,63,41,179) | (196,196,196,255) | (88,63,41,179) | (255,255,255,179) | OM#113511 |
| #113520 | #113518→#113519 | 4 | (255,255,250,255) | (88,63,41,179) | (196,196,196,255) | (88,63,41,179) | (255,255,255,179) | OM#113511 |
| #113523 | #113521→#113522 | 4 | (255,255,250,255) | (88,63,41,179) | (255,255,255,255) | (96,96,96,255) | (255,255,255,179) | OM#113511 |
| #113526 | #113524→#113525 | 196 FX_Tir_LanceFlammes_SFX | (255,255,250,255) | (88,63,41,179) | (255,255,255,255) | (96,96,96,255) | (255,255,255,179) | OM#113511 |
| #113529 | #113527→#113528 | 4 | (255,255,250,255) | (88,63,41,179) | (255,255,255,255) | (96,96,96,255) | (255,255,255,179) | OM#113511 |
| #113532 | #113530→#113531 | 196 FX_Tir_LanceFlammes_SFX | (255,255,255,255) | (88,63,41,179) | (255,255,255,255) | (96,96,96,255) | (255,255,255,179) | OM#113511 |
| #113535 | #113533→#113534 | 64 UI3DLayer_Wargame | (255,255,255,255) | (10,10,128,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113538 | #113536→#113537 | 64 UI3DLayer_Wargame | (255,255,255,255) | (51,133,215,192) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113541 | #113539→#113540 | 64 UI3DLayer_Wargame | (255,255,255,255) | (50,110,50,192) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113544 | #113542→#113543 | 64 UI3DLayer_Wargame | (255,255,255,255) | (128,0,0,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113547 | #113545→#113546 | 4 | (255,255,255,255) | (10,10,128,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113550 | #113548→#113549 | 4 | (255,255,255,255) | (51,133,215,192) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113553 | #113551→#113552 | 4 | (255,255,255,255) | (50,110,50,192) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113556 | #113554→#113555 | 4 | (255,255,255,255) | (128,0,0,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113559 | #113557→#113558 | 197 FX_Tir_grenade | (255,255,255,255) | (10,10,128,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113562 | #113560→#113561 | 198 FX_Binder_Smoke_Screen | (255,255,255,255) | (10,10,128,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113565 | #113563→#113564 | 198 FX_Binder_Smoke_Screen | (255,255,255,255) | (51,133,215,192) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113568 | #113566→#113567 | 198 FX_Binder_Smoke_Screen | (255,255,255,255) | (50,110,50,192) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113571 | #113569→#113570 | 198 FX_Binder_Smoke_Screen | (255,255,255,255) | (128,0,0,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113574 | #113572→#113573 | 4 | (255,255,255,255) | (0,0,0,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113577 | #113575→#113576 | 4 | (0,255,0,255) | (0,0,0,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |
| #113580 | #113578→#113579 | 4 | (0,0,255,255) | (0,0,0,128) | (255,255,255,255) | (96,96,96,255) | — | OM#113511 |

汇总分布：TextColor 白 16 / 奶白 7 / 绿 1 / 蓝 1；BackgroundColor 棕 8 / 深蓝 4 / 浅蓝 3 / 深绿 3 / 深红 3 / 黑128 3 / 黑180 1；TitleColor 白 20 / 黄 2 / 灰 2 / (220,220,220) 1；TitleBackgroundColor 灰255 20 / 棕179 4 / 灰128 1；Layer 25/25 = TRAN[50]；VisibilityRange 4×14、64×4、196×2、197×1、198×4。

## 2. 声明属性逐项

### 2.1 `VisibilityRange`（TransTableReference；25/25）

- **含义**：3D 标签在哪个渲染 pass / 可见层绘制。中文 auto 释义“可见范围”容易被误读成距离，实际是 TRAN 下标。
- **典型**：只用 5 个 token：`TRAN[4] JustAfterShadingScene` 14 个；`TRAN[64] UI3DLayer_Wargame` 4 个（#113535/538/541/544）；`TRAN[196] FX_Tir_LanceFlammes_SFX` 2 个（#113526/#113532）；`TRAN[197] FX_Tir_grenade` 1 个（#113559）；`TRAN[198] FX_Binder_Smoke_Screen` 4 个（#113562/565/568/571）。
- **上下文**：`TRAN[4]` 还被 `TGfxDescriptorPath`（6）、`TGfxDescriptorPathZonePortee`（4）、`TGfxDescriptorDebugLabel`（2）、`TMetaCircleDrawer`（7）用作 VisibilityRange；`TRAN[64]` 另被 `TRuseChronoLabelDescriptor` 用 1 次。`TRAN[196/197/198]` **全库只有本类用**，且只在这里当 VisibilityRange，其它类没有以这三个值作任何属性。
- **改法**：只在 5 个既有 token 间改并先做 T-ETIQ3D-04；写不存在的 TRAN 可能不显示/报错。四色在 4、64、198 各有一组**独立副本**（197 只深蓝），改一个不会联动。

### 2.2 `_ShortDatabaseName`（TableString；1/25）

- **含义**：描述符内部短名/查找名，不是屏显文字。**只有 #18545** 有：`GfxDescriptorFumigeneText3D`；24 个匿名预设没有，也不存在其他可作标识的字段（无 ClassNameForDebug）。
- **典型**：1/25。全类没有 LocalisationHash/WideString，没有任何可见文本或本地化 key。
- **改法**：只影响名字。不要拿它当本地化 token；要改屏显文字不在本类的 NDF 范围内。

### 2.3 `GFxInstanceDirectRenderHandler`（ObjectReference → TGFxInstanceDirectRenderHandler；25/25）

- **含义**：直连渲染处理器（运行时 `TGfxInstanceDirectRender` 的注册/入口）。目标 `#18548` 只有一个字段：`Scene=TRAN[1] M3D`。RTTI 的 `TGfxInstanceRegistrationHelper<TGfxInstanceInfoPanelEtiquette3D, TGfxInstanceDirectRender, TGfxDescriptor>` 把“实例类—直接渲染—描述符”串起来。
- **典型**：25/25 → **#18548**。`#18548` 总入边 **47**：本类 25、`TGfxDescriptorPath` 13、`TGfxDescriptorPathZonePortee` 4、`TGfxDescriptorDebugLabel` 4、`TGfxDescriptorTexte` 1；top-level；`Scene=TRAN[1] M3D`。全库 `TGFxInstanceDirectRenderHandler` 3 个：`#18548`（47 入边）、`#115099`（0 入边，Scene=M3D）、`#115100`（0 入边，Scene=`TRAN[192] Fx_Deplacement_Boat_Front`）。
- **改法**：**不要改 #18548**（跨 5 类 47 个描述符共用；改 Scene 会同时动路径/视野圈/调试标签/光标文本）。要试换先 clone 或做 T-ETIQ3D-06 指向未用 `#115099`。

### 2.4 `TextColor`（Color32；25/25）

- **含义**：面板正文文字颜色；alpha 全部 255。
- **典型**：白 `(255,255,255,255)`×16；奶白 `(255,255,250,255)`×7（#113510–#113529 的棕色组）；绿 `(0,255,0,255)`×1（#113577）；蓝 `(0,0,255,255)`×1（#113580）。
- **改法**：4 字节一起改；A 通常保 255。绿/蓝字只出现在黑底组，改白就和 #113574 同款；与底色对比要够。

### 2.5 `BackgroundColor`（Color32；25/25）

- **含义**：面板正文（body）底色，含 alpha；不是场景/单位颜色。
- **典型**：7 种——棕 `(88,63,41,179)`×8（#113510–#113532）；深蓝 `(10,10,128,128)`×4（#113535/#113547/#113559/#113562）；浅蓝 `(51,133,215,192)`×3；深绿 `(50,110,50,192)`×3；深红 `(128,0,0,128)`×3；黑 `(0,0,0,128)`×3（#113574/577/580）；黑 `(0,0,0,180)`×1（#18545）。
- **改法**：A<255 即半透明：128≈50%、179/180≈70%、192≈75%。要更醒目只调 RGB，别轻易 A=255（大块不透明是否遮挡未测）。四色在 4/64/198 各有一份**独立副本**。

### 2.6 `TitleColor`（Color32；25/25）

- **含义**：标题栏文字颜色；alpha 全 255。
- **典型**：白 ×20；黄 `(255,255,117,255)`×2（#113510/#113514）；灰 `(196,196,196,255)`×2（#113517/#113520）；`(220,220,220,255)`×1（#18545）。
- **改法**：只影响标题字；不用时标题栏可能是空/单行（未测）。

### 2.7 `TitleBackgroundColor`（Color32；25/25）

- **含义**：标题栏底色，含 alpha。
- **典型**：`(96,96,96,255)`×20（四色 13 + 黑底 3 + 棕色后 4）；棕 `(88,63,41,179)`×4（#113510/#113514/#113517/#113520）；`(96,96,96,128)`×1（#18545）。
- **改法**：与 BackgroundColor 分开调。棕色前 4 个的标题底=正文底（同棕），后 4 个才切成灰；这是棕色组内部最明显的结构差别。

### 2.8 `Layer`（TransTableReference；25/25）

- **含义**：渲染层/图层 token。**25/25 都是 `TRAN[50] MaterialBezierLine_Vision`**；这个 TRAN 条目全库只被本类 Layer 使用（25 次），没有别的对象/字段可对照。
- **怎么读**：名字像“视野线材质层”，但这只是 token 名；不能据此说它真在画视野圈。它是 TRAN 下标不是字符串。
- **改法**：别改，语义未验证；真要试先 clone，并观察是否消失/错层。

### 2.9 `LineColor`（Color32；8/25）

- **含义**：标题/正文分隔线的颜色（据命名与版面结构推断）。**仅 8/25**，恰好是 8 个棕色预设 #113510–#113532；全部 `(255,255,255,179)`。其余 16 个匿名预设与 #18545 都未填。
- **改法/坑**：不知道“未填”是默认无分隔线还是引擎默认色；加或删是否可见未测（T-ETIQ3D-03）。179≈70% 的透明度会影响线是否看得见。

### 2.10 `ObjectiveManager`（ObjectReference → TNewObjectiveManager；24/25）

- **含义**：目标/回调管理器指针。24 个匿名预设**全部**指向全库唯一的 `#113511`（top-level；唯一字段 `SceneForCallbacks=TRAN[1] M3D`）；**#18545 没有这个字段**。RTTI 有 `TWargame2InGameLabelListenerHelper<TGfxInstanceInfoPanelEtiquette3D, OnButtonClickDown>`：这类 in-game label 可点击。该指针很可能用于点击后的 objective 回调/选择，不是文字也不是颜色。
- **典型**：24/25 → #113511。`TNewObjectiveManager` 全库只有 1 个对象。
- **改法**：**不要改 #113511**。要试删/换，clone 目标预设的三件套并让 `TGfxBuilder.GfxDescriptor` 指向 clone（T-ETIQ3D-07）；直接删可能令点击失效或崩。

## 3. 引用、共享、可达性

### 3.1 入边（全库递归扫所有属性值，含 List/MapList）

**恰 25 条，无其他来源：**

1. `TGfxDescriptor.SousElements`（MapList，key `'info_panel'`）→ 本类：**24 条**，24 个不同 TGfxDescriptor，24 个不同目标，**每个目标入度 1**。
2. `TBaseUniteConstantes.GfxFumigeneEtiquette` → `#18545`：**1 条**（#18545 既是 top-level，也恰好只有这 1 条入边）。

继续往上：24 个 TGfxDescriptor 各被 1 个 `TGfxBuilder.GfxDescriptor` 引用（24 个不同 builder，入边 0、top-level、只有 GfxDescriptor 1 个属性）。反向祖先闭包 **74** 个对象 = 25 本类 + 24 TGfxDescriptor + 24 TGfxBuilder + 1 TBaseUniteConstantes。

### 3.2 出边

- `GFxInstanceDirectRenderHandler` 25 条，全 → #18548。
- `ObjectiveManager` 24 条，全 → #113511。
- 无第三类 ObjectReference。前向可达闭包 **27** 个 = 25 本类 + #18548 + #113511（二者都只有 1 个 TRAN 字段，无下一层对象）。

### 3.3 共享对象（不要就地改）

| 对象 | 类 | 入边 | 谁在用 | 字段 |
|---|---|---:|---|---|
| **#18548** | TGFxInstanceDirectRenderHandler | **47** | 本类 25 + TGfxDescriptorPath 13 + TGfxDescriptorPathZonePortee 4 + TGfxDescriptorDebugLabel 4 + TGfxDescriptorTexte 1 | Scene=TRAN[1] M3D；top-level |
| **#113511** | TNewObjectiveManager | **24** | 仅本类 24 个匿名预设 | SceneForCallbacks=TRAN[1] M3D；top-level；全库唯一 |
| **#18529** | TBaseUniteConstantes | 0 | top-level 全局常量（19 字段）；只有它的 GfxFumigeneEtiquette 指 #18545 | GfxFumigene→#18544…；GfxFumigeneEtiquette→#18545 |
| #115099 | TGFxInstanceDirectRenderHandler | 0 | 未使用 | Scene=TRAN[1] M3D |
| #115100 | TGFxInstanceDirectRenderHandler | 0 | 未使用 | Scene=TRAN[192] Fx_Deplacement_Boat_Front |

本类 25 个对象彼此不共享；24 个 TGfxDescriptor 与 24 个 TGfxBuilder 也各自独立（各 1 条入边、1 属性）。共享只发生在下一层的 #18548、#113511 以及所有对象共用的 `TRAN[50]`（Layer）。

### 3.4 T-34 / 单位可达性

- `Unit_T34_85M #19914` 的可达闭包（沿 ObjectReference）**295** 个对象里，本类 **0** 个；#18548、#113511、#18529 也都不在其中。
- 全库 25 个对象的反向祖先闭包 74 个对象里**没有任何 TUniteAuSolDescriptor/TUniteDescriptor/模块对象**。
- 所以 2,204 个 `TUniteAuSolDescriptor`、2,641 个 `TUniteDescriptor` 都不经过本类；T-34 的 3D 外观（Depiction）与标签链不走这里。在对象式编辑器里**不要从单位页找它**；从 `TGfxBuilder` 顶层或按 id 打开。

## 4. 运行时与 EXE 证据（非 NDF；用于解释“它到底干什么”）

### 4.1 反射字段名块（`data/orig/WarGame3.exe.orig` @0x15903b0）

```text
TGfxDescriptorInfoPanelEtiquette3D
  TextColor, BackgroundColor, TitleColor, TitleBackgroundColor, LineColor, ObjectiveManager
```

本类名下只列了 **6** 个字段名；NDF 里的另 4 个（`VisibilityRange`、`_ShortDatabaseName`、`GFxInstanceDirectRenderHandler`、`Layer`）不在块里，**疑似来自基类**（RTTI 有 `TGfxDescriptorWithGFxInstanceDirectRenderHandler` 等类；未验证继承树）。别因 EXE 没列就删这 4 个字段。

### 4.2 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）

- L5766 `TGfxDescriptorInfoPanelEtiquette3D`
- L5767 `TGfxInstanceInfoPanelEtiquette3D` —— **运行时实例类**（NDF 里 0 个）
- L5768 `TGfxInstanceRegistrationHelper<TGfxInstanceInfoPanelEtiquette3D, TGfxInstanceDirectRender, TGfxDescriptor>`
- L5821 `TWargame2InGameLabelListenerHelper<TGfxInstanceInfoPanelEtiquette3D, …OnButtonClickDown…>`（**可点击的 in-game label**）
- L5755 `TGfxInstanceDirectRender`；L5758 `TGFxInstanceDirectRenderHandler`
- L5698–5701 / L5805 `TNewObjectiveManager` 的属性 traits；L6730–6733 本类指针的属性 traits

### 4.3 脚本绑定字符串

- @0x159f5c0 `_gfx_instance.TGfxInstanceInfoPanelEtiquette3D`（运行时 label 暴露给脚本）
- @0x159f3ac `_gfx.TGfxBuilder`；`TGfxBuilder.GfxDescriptor is read-only`（_gfx 脚本模块里的 builder，其 GfxDescriptor 只读）
- @0x19a2218–0x19a22a0 紧邻该绑定类名的 10 个名字：**FoldedText、ObjectiveAnimStart、ObjectiveOnMap、ObjectiveScore、ObjectiveFailed、ObjectiveCompleted、IsObjective、Yaw、Position、Name**。这些串在全 EXE 只出现一次，就在这一段；按该串表的排布（成员名在类名之前）推断属于 `TGfxInstanceInfoPanelEtiquette3D`（字符串表无法严格证明归属，但语义高度吻合“目标标签”）。
- @0x19924bc `ChangeSectorObjectiveLabel`；`docs/SCRIPT_DSL.md` L277–284 的 `DynamicCampaignChangeSectorObjectiveLabel` 28 条语句（参数 `NewPrimaryObjective`/`NewSecondaryObjective`/`Sector`，如 `SKW_OBJ_P3`、`GR_95`）。
- @0x15a403c `GfxFumigeneEtiquette` 出现在 `TBaseUniteConstantes` 字段名串列表里。

### 4.4 可以下的结论与不能下的结论

**确定（数据 + 名字）**：它是 3D `info_panel` 标签的样式；在本类之外有 `TGfxInstanceInfoPanelEtiquette3D` 运行时类、直接渲染、可点击 label 监听、Objective 相关脚本名；共享 handler/ObjectiveManager 的 Scene 都是 `M3D`（主 3D 场景）；#18545 是烟雾云文字样式。

**推断（未实测）**：它服务“动态战役 sector objective 3D 标签”和/或战斗内目标浮签；具体 24 个预设分别对应哪个界面/状态未知，文本/字体/位置等来自运行时而非本类。

## 5. 典型样本（原样）

**#18545（唯一具名，烟雾）**

```text
VisibilityRange             TRAN[4] JustAfterShadingScene
_ShortDatabaseName          "GfxDescriptorFumigeneText3D"
GFxInstanceDirectRenderHandler → TGFxInstanceDirectRenderHandler #18548
TextColor                   (255, 255, 255, 255)
BackgroundColor             (0, 0, 0, 180)
TitleColor                  (220, 220, 220, 255)
TitleBackgroundColor        (96, 96, 96, 128)
Layer                       TRAN[50] MaterialBezierLine_Vision
（没有 LineColor / ObjectiveManager；它是 top-level）
```

**#113510（棕色首发样式）**

```text
VisibilityRange=TRAN[4]；GFxInstanceDirectRenderHandler→#18548
TextColor=(255,255,250,255)；BackgroundColor=(88,63,41,179)
TitleColor=(255,255,117,255)；TitleBackgroundColor=(88,63,41,179)
LineColor=(255,255,255,179)；ObjectiveManager→#113511；Layer=TRAN[50]
父链：TGfxBuilder #113508 → GfxDescriptor → TGfxDescriptor #113509 → SousElements{'info_panel': → #113510}
```

**#113535（四色·深蓝·VR64）**

```text
VisibilityRange=TRAN[64] UI3DLayer_Wargame；TextColor=(255,255,255,255)
BackgroundColor=(10,10,128,128)；TitleColor=(255,255,255,255)
TitleBackgroundColor=(96,96,96,255)；无 LineColor；ObjectiveManager→#113511；Layer=TRAN[50]
```

**#113577 / #113580（黑底绿字 / 黑底蓝字）**：其余同上（VR4、黑底 128、白标题、灰标题底），仅 `TextColor` 分别为 `(0,255,0,255)` / `(0,0,255,255)`。

## 6. 怎么用、怎么改

1. **先认链**：24 个匿名预设——`TGfxBuilder #113508 → GfxDescriptor → TGfxDescriptor #113509 → SousElements['info_panel'] → #113510`，其余 23 组按 §1.3 的连续三连对象类推；烟雾——`TBaseUniteConstantes #18529.GfxFumigeneEtiquette → #18545`。
2. **只调配色**：改目标 `TGfxDescriptorInfoPanelEtiquette3D` 的 Color32 字段（A=alpha）；每个对象只有自己 TGfxDescriptor 一条入边，24 个互不共享。先做 T-ETIQ3D-01 确定当前场景用的是哪个 id（/哪组 VisibilityRange），再改。
3. **加/换样式**：clone 本类对象 → clone 它的 `TGfxDescriptor`（把 `SousElements` 的 `'info_panel'` 指到 clone 本类）→ 让对应 `TGfxBuilder.GfxDescriptor` 指向 clone descriptor（必要时也 clone builder，且保证 TGfxBuilder 仍在 TOPO）。引擎是否把新增 builder 认作“第 25 个预设”未知；稳妥是先替换现成 24 个之一。
4. **烟雾**：clone #18545，再把 `TBaseUniteConstantes.GfxFumigeneEtiquette` 指到 clone。`TBaseUniteConstantes` 是全局单例（0 入边），该改动是全局的，不会只影响一个单位。
5. **共享件**：#18548、#113511 先 clone 再改自己这边的指针；#18529 也是共享全局。别就地改。
6. **“文字”不在这里**：没有文本/字体/字号/图标/位置/时长字段。字体文本对照同家族的 `TGfxDescriptorTexte #115038`（有 Color/FontSize=14/FreeTypeGenerator/Camera/Calque/MeshMaterial，被 `TWorldInterface.GfxAffichageInfoCurseur` 用）或 `TRuseChronoLabelDescriptor`/`TTextStyle`；动态内容在运行时/脚本（`TGfxInstanceInfoPanelEtiquette3D` 的 `Name/FoldedText/Objective*` 等），NDF 无入口。
7. **对象页**：从 TGfxBuilder 往下钻（GfxDescriptor → SousElements → info_panel），或直接按 id 打开本类。它没有单位父链。

## 7. 坑

1. 不是 HUD 的 2D 单位信息面板（EXE 另有 `TUIWargame2InGameHUDUnitInfoPanel`、`TUIWargame2InGameHUDSelectedCompanyInfoPanel…`）；本类是 3D 浮动标签样式。
2. 没有文本/字体/字号/图标/坐标/时长/缩放字段：10 属性 = 5 Color32 + 2 TRAN + 2 ObjectReference + 1 TableString。
3. EXE 反射块只列 6 个本类字段；另 4 个疑似基类字段（`VisibilityRange`、`_ShortDatabaseName`、`GFxInstanceDirectRenderHandler`、`Layer`）。NDF 有 10 个，别删。
4. 25 个对象是**两种交付方式**混在一起：24 个匿名预设（不在 top_objects；TGfxBuilder→TGfxDescriptor→'info_panel'）＋ 1 个顶层具名全局烟雾样式 `#18545`（无 ObjectiveManager、无 LineColor）。
5. 24 个匿名预设没有 `_ShortDatabaseName`/`ClassNameForDebug`，24 个 builder 是 top-level 且入边 0——不能按名字或引用图找用途，别把 id 顺序当语义；需要 T-ETIQ3D-01 改色映射。
6. 不要就地改 **#18548**（47 条入边、5 个类）或 **#113511**（24 条入边）；改 `#18548.Scene` 会同时动所有路径/视野圈/调试标签/光标文本。
7. `VisibilityRange` **不是射程**，是 TRAN 下标（本类只有 4/64/196/197/198）。`FX_Tir_LanceFlammes_SFX`/`FX_Tir_grenade`/`FX_Binder_Smoke_Screen` 是 pass 名，不能推断“只在喷火/手雷/烟幕时出现”。别自造 TRAN。
8. `Layer` 25/25 都是 `TRAN[50] MaterialBezierLine_Vision`，且这个 TRAN 全库只被本类 Layer 用（25 次）；名字像视野线材质层不代表真在画视野圈。语义未验证。
9. Color32：parser 是 `<4B`；本档按常见 RGBA 读（深蓝 `(10,10,128,128)`、深红 `(128,0,0,128)`、棕 `(88,63,41,179)`），**通道序未反编译核对**。改色前先做显色实验 T-ETIQ3D-02。
10. `LineColor` 只在 8 个棕色预设里有 `(255,255,255,179)`；其余 17 个没填。缺省行为未知，不要假定“无”或“白”。
11. 只有 `#18545` 有 `_ShortDatabaseName 'GfxDescriptorFumigeneText3D'`，它只是**描述符名**，不是标签实际显示文字；全类没有 LocalisationHash/WideString。
12. `TBaseUniteConstantes #18529` 是顶层全局单例（0 入边）：改它的 `GfxFumigeneEtiquette` 就全局换掉烟雾文字样式；别顺手改。
13. 四色（深蓝/浅蓝/深绿/深红）在 VisibilityRange=4/64/198 各有一组**独立副本**（197 只有深蓝）；改 #113535 不会改 #113547/#113562。若当前 UI 用的是另一层副本，只改一个会看不到变化。
14. NDF 里没有任何字符串或脚本调用点指向 24 个匿名预设；“改色没反应”不等于对象无用，可能是改到了当前场景不用的 preset / VisibilityRange。
15. 24 个匿名对象的属性顺序是 VisibilityRange→GFxInstanceDirectRenderHandler→TextColor→BackgroundColor→TitleColor→TitleBackgroundColor→[LineColor]→ObjectiveManager→Layer；`_ShortDatabaseName` 只在 #18545 的第 2 个位置。编辑器按属性名读/写即可，别依赖顺序。

## 8. 试验规格（`tests[].status = not_run`；由 lead 统一测试通道执行，本 Agent 不启动游戏）

| id | 目的 | 做法（独立测试副本） | 预期 / 判定 |
|---|---|---|---|
| **T-ETIQ3D-01** | 24 个预设 → UI 场景映射 | 把 24 个匿名预设的 `BackgroundColor` 各改成唯一高饱和色（A=255），其余与 #18545 不动；进 Army General 动态战役战略地图 / 一局战斗，逐屏截图对照 id | 预期能在 3D 标签上看到各自颜色→得到映射；若 24 色全不出现，说明当前模式未用或颜色被运行时覆盖，转 02/07 |
| **T-ETIQ3D-02** | 四个颜色字段各管哪块 | 对一个可见预设同时设 `BackgroundColor=(255,0,255,255)`、`TitleBackgroundColor=(0,255,255,255)`、`TitleColor=(255,0,0,255)`、`TextColor=(0,255,0,255)`；另做 A=0 / A=255 的底对比 | 预期：标题栏底青、标题字红、正文底洋红、正文字绿；alpha 控透明。若标题两字段无效→该 label 不画独立标题；全无变化→可能改错预设 |
| **T-ETIQ3D-03** | LineColor 与缺省 | A）给无 LineColor 的可见预设（如 #113535）加 `(255,0,255,255)`；B）删掉 #113510 的 LineColor；同场景对照 | 预期 A 出现洋红分隔线、B 消失→确认是分隔线且缺省=无；若无变化→UI 不消费它或默认色另有来源 |
| **T-ETIQ3D-04** | VisibilityRange 语义 | ①#113535(VR64) 与 #113547(VR4) 同配色、分别改两种鲜明色，在含烟幕/喷火/手雷的场景看各何时出现；②交换两者 VR 值再看是否随 VR 互换；③把一个可见预设 VR 改 4→64 或 4→198 | 预期 VR 决定渲染 pass/层级；①②有分工且可互换即证因果。若无变化→VR 可能只是提示/当前场景未用/由运行时状态选预设 |
| **T-ETIQ3D-05** | 验证 #18545 = 烟雾文字 | 把 #18545 `TextColor`→(255,0,255,255)、`BackgroundColor`→(0,255,0,255)；战斗里放烟幕，看/截 3D 文字颜色与内容 | 预期烟雾相关文字变洋红字绿底；若看不到或不随色变→样式用途另有所指或需特定模式 |
| **T-ETIQ3D-06** | 共享 handler 能否换 | clone #18545；clone 的 `GFxInstanceDirectRenderHandler` 改指未用 #115099（同为 Scene=TRAN[1] M3D）；`TBaseUniteConstantes.GfxFumigeneEtiquette` 指 clone；做 05 的烟幕观察。对照组指 #115100（Scene=TRAN[192]） | 预期 A 组仍显示→handler 实例身份无关，仅 Scene 有用；若 A 组就失败→handler 需原实例注册/绑定；B 组预期不显示或异常 |
| **T-ETIQ3D-07** | ObjectiveManager 是否点击所需 | 对一个可见预设 clone（et3d+TGfxDescriptor，builder 指 clone descriptor）并删 clone 的 `ObjectiveManager`；看仍否显示、点击是否仍触发 objective 回调 | 预期外观仍显示、点击失效/崩溃→它是点击/目标回调必需；若无变化→此路径不消费它。注意可能崩溃，独立测试 |

## 9. 未知 / 待验证（open_questions）

1. **24 个匿名预设各自对应哪个 UI 场景/状态**：NDF 里没有名字、索引、调用点；只能靠 T-ETIQ3D-01。它们是不是 Army General 的 sector objective 标签、战斗内目标标签或别的，都未实测。
2. **24 个的顺序/分组含义**（8 棕色标题组、13 四色组、3 黑底组）：是否对应阵营/归属（蓝/浅蓝/绿/红）、目标级别（主/次）、状态（进行中/完成/失败）、VisibilityRange 或不同 menu？没有枚举名或对照物，不能坐实。
3. **VisibilityRange=64/196/197/198 的真实含义**：是“只在某渲染 pass 画”，还是可见性条件/其他？为何四色在 64/4/198 各有一份，197 只有深蓝？
4. **Layer=TRAN[50] MaterialBezierLine_Vision** 的语义与来源：全库只有本类用它，无从对照；名字像视野线材质层，可能只是 render layer slot。改动后果未知。
5. **17/25 没有 LineColor 时缺省是什么**（无分隔线/默认色）；棕色组有、四色与黑底组没有，是有意还是漏填？
6. **Color32 的通道顺序**（RGBA vs BGRA）未反编译/显色验证；本档按 RGBA 解读，若反了颜色名称要修正。
7. **ObjectiveManager #113511 的实际角色**：点击回调、查询字幕/分数、还是数据占位？它的唯一字段是 `SceneForCallbacks=TRAN[1] M3D`；烟雾样式没有它，提示它与“可点击目标标签”强相关，但未证。
8. **运行时 `TGfxInstanceInfoPanelEtiquette3D` 的脚本成员与 24 个预设的对应**：FoldedText/ObjectiveAnimStart/ObjectiveOnMap/ObjectiveScore/ObjectiveFailed/ObjectiveCompleted/IsObjective/Yaw/Position/Name 从哪来、显示什么文本，均无 NDF 入口。字符串表紧邻类名不能严格证明归属。
9. **TGfxBuilder 怎样被引擎获取**：按类枚举 24 个？按 TOPO 顺序？某个场景脚本按索引/id 选（NDF 无 ObjectReference）？新增/删除 TGfxBuilder 或改其 GfxDescriptor 是否被接受未知。
10. **继承树**：EXE 字段块只列 6 个本类字段，NDF 有 10 个；缺的 4 个疑似基类（如 TGfxDescriptorWithGFxInstanceDirectRenderHandler），未逐级验证。
11. **`_ShortDatabaseName` 只出现在 #18545** 是否说明 24 个匿名预设本来就没有名字（生成器直接造）？引擎是按名字查找 #18545 还是按地址引用？改这个名字的后果未知。
12. **#18545 的烟雾文字具体显示什么/何时显示/多久/挂在哪里**：DATA_MODEL 的“烟雾云文字标签”只给主题佐证，无字段级细节。

## 10. 来源与复算

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式/完成标准）。
- `data/reports/schema_reference.json` → `TGfxDescriptorInfoPanelEtiquette3D`（objects 25；10 个 props 行）；对照 `TGFxInstanceDirectRenderHandler`/`TNewObjectiveManager`/`TGfxBuilder`/`TBaseUniteConstantes` 条目。
- `data/schema/unit_schema/class_schema_all.json` L4698–4763（本类）；L4392 起 `TGfxBuilder`；L1254 `GfxFumigeneEtiquette`。
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py` 只读重算（临时脚本 `%TEMP%\et3d_analyze.py`、`et3d_table.py`、`et3d_closure.py`、`et3d_global.py`、`et3d_mdrows.py`）。
- `docs/UNIT_SCHEMA.md` L364（本类 25/10）、L366（TGfxDescriptor 25/2）、L368（TGfxBuilder 24/1）、L556（TNewObjectiveManager 1/1）。
- `docs/modules/03-visual.md`（旧浅层；grep `Etiquette|InfoPanel` 0 命中）、`docs/modules/00-overview.md`（无本类）、`docs/NDF_DATA_GRAMMAR.md` L33/L54–80、`docs/UNIT_AUTHORING_GUIDE.md`（无本类专条）、`docs/GAME_TEST_PROTOCOL.md`。
- `docs/SCRIPT_DSL.md` L36、L277–284（`DynamicCampaignChangeSectorObjectiveLabel` 28 条；只作旁证）。
- 同级深度档案：`docs/modules/deep/TGfxDescriptorAnimation.md`、`TGfxDescriptorModifyLevelBuild.md`（格式/粒度参照；未涉及本类）。
- **社区**：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（“3D 浮动标签”列本类 25 个，并称含烟雾云文字标签 `GfxDescriptorFumigeneText3D`）；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（通读；无本类，grep 0 命中）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L5698–5701、L5755、L5758、L5766–5768、L5821、L6730–6733。
- `data/orig/WarGame3.exe.orig` 字符串 @0x15903b0（类字段块）、@0x159f3ac/0x159f5c0（Lua 绑定）、@0x19a2218–0x19a22a0（Objective 名字）、@0x19924bc、@0x15a403c。
- `archive/shelved/bigmek_data/schema/component_audit.json`（旧审计 count 25 / prop_count 10 / sample_ids [18545,113510,113514,113517]；旧样本值与本次一致）。
- `web_search`（2026-12-21）关键词：`InfoPanelEtiquette3D`、`TGfxDescriptorInfoPanelEtiquette3D`、`GfxFumigeneText3D`、`GfxFumigeneEtiquette`、`TGfxBuilder` Wargame、`info_panel` TGfxBuilder——无字段级命中。
