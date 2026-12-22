# TGfxDescriptorRuseChrono · 图形描述符诡计计时（RuseChrono 计时标签句柄）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-rusechrono` · 状态 **needs_test** · 置信度 **确定**（结构 / 数量 / 引用 / EXE 注册；显示语义为字段名推断）
> 机器可读版：[`data/modules/deep/TGfxDescriptorRuseChrono.json`](../../../data/modules/deep/TGfxDescriptorRuseChrono.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / SHA-256 `6B829A65…9DC2C8` / 126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（只读）。**未启动游戏、未改 NDF。**

## 0. 一句话

**TGfxDescriptorRuseChrono 是 12 个单字段「计时标签句柄」**：唯一字段 `RuseChronoLabelDescriptor` 指向 4 个共享的 `TRuseChronoLabelDescriptor`（#18595 CommandPoint + #18601/#18602/#18603 增援陆/海/空）。12 个句柄 = **3 个 ZoneManager × 4 个反馈槽**：每个管理器的 4 个字段各指一个私有 wrapper，而同一槽的 3 个管理器共用同一 label。它不存颜色、字体、位置或时长；上游根是 `TGamePhaseManagerDescriptor #18571` 与 `TWorldInterface #115030`，与任何单位不可达。

| 问题 | 结论 |
|---|---|
| 它是什么 | 3D 计时标签的「战区反馈槽 → 标签」单指针句柄；1 个 ObjectReference，别的什么字段都没有 |
| 实例 / 属性 | **12** / **1**（`RuseChronoLabelDescriptor`，fill 12/12）；class idx 68、prop id 393 |
| 谁引用它 | **12 条入边 / 3 个 ZoneManager / 4 个字段**；每对象入度 1（无 wrapper 共享入边） |
| 它引用谁 | **12 条出边 → 4 个 TRuseChronoLabelDescriptor**，每个 label 来自 3 个 wrapper；无其它出边 |
| 12 个怎么分 | 3 管理器（#18574 / #18575 / #115036）× 4 槽（CommandPoint / Land / Sea / Air）；id 分两块 8+4 |
| 传递消费 | TTextStyle 8 条（→3 个样式）、TParagraphStyle 8 条（→2）、TLabelTransformationComposition 4 条（→2）、TTextFormatScript 1 条（→#18608，全库唯一）；闭包含自身 40 对象 |
| 共享 | wrapper 12/12 私有；label 4 个各 3 入边；#18607 4 入边、#18611 3、#18610 6、#18605 2、#18609 3、#18613 2 |
| 名字 / 顶层 | **0/12** 有名字；**0/12** top=True（4 个 label 全 top=True） |
| 单位可达 | **0**：T-34 闭包 295 对象 ∩ 本链 = 0；反向祖先只有 7 个全局对象，里面没有 TUnite* |
| 最大坑 | 把 wrapper 当样式对象；就地改共享 label；以为有 VVD / 名字；把「Ruse」当玩法数值 |

## 1. 全量数据画像

### 1.1 类声明

- `TGfxDescriptorRuseChrono`：class index **68**，**12** 个实例，**1** 个声明属性（prop id **393**），0 个 top-level，0 个 `_ShortDatabaseName` / `ClassNameForDebug`。
- 声明属性：

| # | 属性（prop id） | 类型 | 填充 | 一句话 |
|---:|---|---|---:|---|
| 1 | `RuseChronoLabelDescriptor` (393) | ObjectReference (`0xBBBBBBBB`) | **12/12** | 指向本槽的 `TRuseChronoLabelDescriptor`；本类唯一字段 |

- `data/reports/schema_reference.json:6007–6027`：`objects 12`，唯一 prop `RuseChronoLabelDescriptor`，`used 12 / total 12 / fill 1.0`，samples `["-> TRuseChronoLabelDescriptor"]`；本轮重算一致。
- `data/schema/unit_schema/class_schema_all.json:5226` 也记 `objects: 12, property_count: 1, occurrences: 12`；目标类在 `:10012`（4 对象 / 12 属性，TFSName occurrences 1）。
- 对象全部只写这一个属性：0 个 `_ShortDatabaseName`、0 个 `ClassNameForDebug`、0 个 `VisibilityRange`、0 个 `SousElements`、0 个 `GFxInstanceDirectRenderHandler`、0 个 `ViewVariantDescriptor`。**EXE 里 TGfxDescriptor 基类的字段在本类 NDF 一个都没有。**

### 1.2 12 个实例与三个管理器

| 管理器 | 所在场景 | `CommandPointFeedbackDescriptor` | `ReinforcementTextLandFeedbackDescriptor` | `ReinforcementTextSeaFeedbackDescriptor` | `ReinforcementTextAirFeedbackDescriptor` |
|---|---|---|---|---|---|
| `TCommandementZoneManagerDescriptor` **#18574**（top，20 字段） | `TWargameGamePhaseDescriptor` #18572（GamePhaseType=2，CommandPhase） | #18582 → **#18595** | #18588 → **#18601** | #18589 → **#18602** | #18590 → **#18603** |
| `TDeploiementZoneManagerDescriptor` **#18575**（top，19 字段） | `TDeploiementGamePhaseDescriptor` #18573（GamePhaseType=1，DeploiementPhase） | #18591 → **#18595** | #18592 → **#18601** | #18593 → **#18602** | #18594 → **#18603** |
| `TScriptZoneManagerDescriptor` **#115036**（top，11 字段） | `TWorldInterface` #115030 `ScriptZoneManagerDescriptor` | #115041 → **#18595** | #115042 → **#18601** | #115043 → **#18602** | #115044 → **#18603** |

- 12 个 id：`#18582 #18588 #18589 #18590 #18591 #18592 #18593 #18594 #115041 #115042 #115043 #115044`。
- 8+4 两块：`#18582–#18594` 段（每管理器一组、组内按槽顺序），`#115041–#115044` 段（Script manager 一组）。
- 按目标 label 看（每个 3 条入边）：

| 目标 label | 3 个 wrapper |
|---|---|
| **#18595**（CommandPoint） | #18582、#18591、#115041 |
| **#18601**（增援陆） | #18588、#18592、#115042 |
| **#18602**（增援海） | #18589、#18593、#115043 |
| **#18603**（增援空） | #18590、#18594、#115044 |

- 每条值都是 `(目标 id, 69)`；69 = `TRuseChronoLabelDescriptor` 的类 idx（即 68 + 1，紧邻的下一类）。全部 12 条指向存在的对象，0 空值、0 缺失、0 指向其它类。
- 12 个 wrapper 只有 4 种取值；同一槽的 3 个 wrapper 逐字段相同（只是 id 和父字段不同）→ **12 个实例 ≠ 12 种外观**。

### 1.3 取值 / 重复总结

- `value_counts`：`#18595 → 3`、`#18601 → 3`、`#18602 → 3`、`#18603 → 3`；distinct 目标 **4**。
- wrapper：12 个都只有 1 条属性、结构全同。
- 目标 label：**#18601/#18602/#18603 逐字段完全相同**（11 个属性、同值、同引用），只有对象 id 不同；**#18595 独一档**（多 TFSName、字号 35000 vs 16000、参考系/段落/VisibilityRange/TextStyle 不同，见 §3）。
- id 排列（raw OBJE offset，供按字节对照）：18582@0x132fe4、18588@0x1334b5、18589@0x1334d1、18590@0x1334ed、18591@0x133509、18592@0x133525、18593@0x133541、18594@0x13355d、115041@0x1094186、115042@0x10941a2、115043@0x10941be、115044@0x10941da。

## 2. 声明属性逐项

### 2.1 `RuseChronoLabelDescriptor`（ObjectReference；12/12）

- **类型**：NDF `ObjectReference`（type code `0xBBBBBBBB`，8 字节 = 对象 id + 目标类 idx）；prop id **393**；`ObjectReference` 是弱类型指针，语义只由「哪个字段指过来」决定。
- **含义**：本槽要用的 3D 计时标签 = `TRuseChronoLabelDescriptor`。auto 直译 `ruse chrono 标签描述符` 里的 `ruse` / `chrono` 两个词未解（见 §11），但引用对象/字段接线是确定的：`CommandPointFeedbackDescriptor` 槽 → #18595（CommandPoint 标签），`ReinforcementText{Land,Sea,Air}FeedbackDescriptor` 槽 → #18601/#18602/#18603（增援文本标签）。
- **典型值**：上表 4 目标 × 3 wrapper；100% 填充、全部非空。
- **它只是句柄**：本类 1 个字段里没有任何外观；所有颜色/字号/字体/段落/参考系/淡出/可见范围/TFS 都在目标 label 上（§3）。
- **改法**：要让某个管理器的一槽换标签 → 改该管理器字段指向的 wrapper 的这一个字段（wrapper 入度 1，是私有的），或直接改管理器字段指到另一个 wrapper。要改外观 → 不要就地改共享 label（3 入边）；先 clone label（和要改的下游），再让 wrapper/字段指过去。
- **边界**：只能写这一个 ObjectReference；不能填 TTextStyle / TRAN / 字符串，也不能加第 2 个字段（严格 schema：全库 602,046 次属性使用 0 越界）。
- **缺省/异常**：12/12 非空，没有缺失/空引用样本；删字段/置空/指错类的行为未测（T-RUSECHRONO-07）。

## 3. 下游：4 个 `TRuseChronoLabelDescriptor`（本类唯一引用目标）

4 个 label 都是 **top=True**、无 `_ShortDatabaseName` / `ClassNameForDebug`；`TRuseChronoLabelDescriptor` 有 12 个声明属性，总使用 45 次（#18595 12 个 + 另外 3 个各 11 个）。

### 3.1 四 label 对照

| 字段 | **#18595**（CommandPoint；12 字段） | **#18601 / #18602 / #18603**（增援陆/海/空；各 11 字段） |
|---|---|---|
| `UI3DLayer` | TRAN[61] `Zoom12bis` | 同 |
| `LabelReferentiel` | **#18604** `RuseChronoLabelReferentiel`（2 个变换） | **#18609** `ReinforcementTextReferentiel`（1 个变换） |
| `TextTypefaceName` | TRAN[62] `AreaFillOpacity` | 同 |
| `TextTypefaceTimer` | TRAN[63] `MaterialBezierLine_BichromeStrided` | 同 |
| `ParagraphStyleName` / `ParagraphStyleTimer` | **#18605**（Alignment=1, VerticalAlignment=1） | **#18610**（VerticalAlignment=4） |
| `TextStyleName` | **#18606**（35000，黄） | **#18611**（16000，黄） |
| `TextStyleTimer` | **#18607**（40000，近透明） | 同（#18607） |
| `TFSName` | **#18608**（全库唯一 TTextFormatScript；7 个命令） | **无**（fill 0.25） |
| `VisibilityRange` | TRAN[64] `UI3DLayer_Wargame` | TRAN[58] `CommandZoneManagerProxy` |
| `FadeDuration` | 0.5 | 0.5 |
| `OpacityControlByFloat` | TRAN[59] `Material_AreaFill_Deploiement` | 同 |

- TRAN 是通用名字池：`AreaFillOpacity` / `MaterialBezierLine_BichromeStrided` 等是 token 名，不要当成真实字体名或材质文件。
- `#18601/#18602/#18603` 三者逐字段同值：**从 label 的静态数据完全区分不出陆/海/空**，只靠父字段名。

### 3.2 文字外观：TTextStyle 8 条（本类的核心下游）

`TRuseChronoLabelDescriptor` → `TTextStyle` 共 **8 条**（= TTextStyle 档案 28 条入边里的 8 条）：`TextStyleName` ×4 + `TextStyleTimer` ×4；实际只到 3 个样式：

| TTextStyle | 来自 label 的入边 | FontSize | ColorUp → ColorBottom | ColorStroke | Stroke |
|---|---:|---:|---|---|---|
| **#18606** | 1（#18595.TextStyleName） | 35000 | (255,255,117,255) 纯黄 | (0,0,0,128) | — |
| **#18611** | 3（#18601–3.TextStyleName） | 16000 | (255,255,117,255) 纯黄 | (0,0,0,128) | — |
| **#18607** | 4（4 个 label 的 TextStyleTimer） | 40000 | (255,255,255,**0**) → (255,255,255,**8**) | (0,0,0,8) | — |

- `#18607` 的 alpha 0/8/8 是原值（近全透明），不是缺字段；四个 label 的计时样式都用它。推测是计时数字的显示由运行态/淡入控制，但未证。
- `#18606` 只被 #18595 用（入度 1，最安全的改色点）；`#18611` 被 3 个增援 label 共享；`#18607` 被 4 个 label 共享。
- TFS 内部的 `TTFSCommand_StyleChange` 另指 `#18621`（35000 黄，stroke 255）与 `#18623`（35000，(128,128,128)→(128,128,255)，stroke 255），那是 TFS 行内样式，不经 `TextStyleName`。

### 3.3 `TTextFormatScript #18608`（只有 #18595.TFSName 指它；全库唯一）

| `Commands` 键 | 命令 | 目标 / 取值 |
|---|---|---|
| `default` | `TTFSCommand_StyleChange #18614` | `Style`→TTextStyle **#18621**（35000，黄，stroke α255） |
| `command` | `TTFSCommand_UISymbol #18615` | Texture→**#18622** `…/Area/com_unit_big.png`；BBMin (0,-20000,0)、BBMax (40000,0,0)；ShaderDescriptor TRAN[65] `Typefaces`；`UseTextColor=True` |
| `DLC2_NOBODY` | `TTFSCommand_StyleChange #18616` | `Style`→TTextStyle **#18623**（35000，灰→蓝） |
| `DLC2_NATO` | `TTFSCommand_UISymbol #18617` | Texture→**#18624** `…/DLC2/Zone_NATO.png`；BB 40000×40000；TRAN[65] |
| `DLC2_PACT` | `TTFSCommand_UISymbol #18618` | Texture→**#18625** `Zone_PACT.png`；同上 |
| `DLC2_NATO_OPFOR` | `TTFSCommand_UISymbol #18619` | Texture→**#18626** `Zone_NATO_OPFOR.png`；同上 |
| `DLC2_PACT_OPFOR` | `TTFSCommand_UISymbol #18620` | Texture→**#18627** `Zone_PACT_OPFOR.png`；同上 |

- 这张 TFS 只在 CommandPoint label（#18595）上；三个增援 label 都没有 TFSName。
- `#18608` 出边：`TTFSCommand_UISymbol` 5 个 → `TUIResourceTexture` 5 个（#18622/#18624–#18627，各 1 入边）；`TTFSCommand_StyleChange` 2 个 → #18621/#18623；这些是闭包里另外 2 个 TTextStyle 和 5 个 texture 的来源。
- 社区 Steam 指南 “Text Format Script…”（Vaakalintu）的摘要提到游戏文本内嵌 `#code{…}` / `#style1{…}` 之类标签；只拿到搜索摘要，未读全文（与 TTextStyle 档同）。

### 3.4 参考系与变换

- **#18604** `TLabelTransformationComposition` `_ShortDatabaseName='RuseChronoLabelReferentiel'`：`Transformations=[#18612 TLabelTransformVerticalQuantizedOrientation, #18613 TLabelTransformPostTranslateForArea]`。
  - #18612：`Camera=TRAN[3] DefaultWorld`、`IsLabelHorizontal=True`、`DynamicOrientationTimeConstante=4.0`、`DynamicOrientationHysteresisFactor=1.399999976158142`、`DynamicOrientationAnimDuration=0.5`。
  - #18613：`_ShortDatabaseName='LabelTranslateForArea'`（无其它字段）。
- **#18609** `ReinforcementTextReferentiel`：`Transformations=[#18613]`（没有 #18612）。
- #18613 被 #18604 与 #18609 两个参考系共享（2 入边）；#18604 只被 #18595 用，`#18609` 被 3 个增援 label 用。
- 这两个参考系的实际效果（贴到 command zone 上方？朝向？）未测；字段名提示「ForArea」与「VerticalQuantizedOrientation」。

## 4. 上游：谁引用它 / 根

入边 **12 条 / 3 个对象 / 4 字段 ×3**；全库没有其它类/字段引用这 12 个 wrapper。每 wrapper 入度恰 1。**0 个 List/Map 键**指入本类。

```text
TGamePhaseManagerDescriptor #18571 (top, 0 入边; GamePhaseDescriptorList=[#18572, #18573], InitPhaseType=2)
├─[0] TWargameGamePhaseDescriptor #18572 (GamePhaseType=2 = CommandPhase)
│      └ ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574 (top; 20 字段)
│            ├ CommandPointFeedbackDescriptor       → #18582 → #18595
│            ├ ReinforcementTextLandFeedbackDescriptor → #18588 → #18601
│            ├ ReinforcementTextSeaFeedbackDescriptor  → #18589 → #18602
│            └ ReinforcementTextAirFeedbackDescriptor  → #18590 → #18603
└─[1] TDeploiementGamePhaseDescriptor #18573 (GamePhaseType=1 = DeploiementPhase; GracePeriodForTimer=20; StepList=[#18576–#18579])
       └ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575 (top; 19 字段)
             ├ CommandPointFeedbackDescriptor       → #18591 → #18595
             ├ ReinforcementTextLandFeedbackDescriptor → #18592 → #18601
             ├ ReinforcementTextSeaFeedbackDescriptor  → #18593 → #18602
             └ ReinforcementTextAirFeedbackDescriptor  → #18594 → #18603

TWorldInterface #115030 (top, 0 入边, 17 字段)
└ ScriptZoneManagerDescriptor → TScriptZoneManagerDescriptor #115036 (top; 11 字段)
      ├ CommandPointFeedbackDescriptor       → #115041 → #18595
      ├ ReinforcementTextLandFeedbackDescriptor → #115042 → #18601
      ├ ReinforcementTextSeaFeedbackDescriptor  → #115043 → #18602
      └ ReinforcementTextAirFeedbackDescriptor  → #115044 → #18603
```

- **阶段数值来源**：`TEugBInteger` 深档把 #18573.GamePhaseType=1 对到 `DeploiementPhase`、#18572.GamePhaseType=2 对到 `CommandPhase`；#18571.InitPhaseType=2；EXE 枚举名 `WargameDeploiementPhase`/`WargameCommandPhase` @0x1993f38/0x1993f24。本档沿用该结论。
- **祖先并集（除 12 wrapper）= 7 个对象**：#18571、#18572、#18573、#18574、#18575、#115030、#115036。**7 个全部 top=True**；0 入边根只有 **#18571** 与 **#115030**；其余 5 个 top=True 但各有 1 条入边（top 标记不代表未用）。
- 同一批管理器还各持有 5 个 `TGfxDescriptorPath` 反馈字段（`ReinforcementLocationFeedbackDescriptor`、`AerialCorridor*`、`EnemyAerialCorridor*`、`MaritimeCorridor*`、`EnemyMaritimeCorridor*`）及长度/偏移 Float —— 那些是 Path / VVD 链，和本类的 4 个槽无关。Script manager 只有 `ReinforcementLocation*` 这 1 个 Path 字段（没有 4 个走廊字段）。
- `TDeploiementGamePhaseDescriptor #18573` 还有 `GracePeriodForTimer=20` 与 4 个 `TGracePeriodStepForDeploiementTimer`：#18576 (TimeMaxInSecond=60, GracePeriodMultiplicator=6)、#18577 (120, 4)、#18578 (180, 2)、#18579 (-1, 1)。它们是部署时限机制，不引用本类，只作阶段上下文。

## 5. 可达性、共享与 TViewVariantDescriptor

### 5.1 可达性

| 根 / 起点 | BFS 大小 | 命中的 wrapper |
|---|---:|---|
| `TGamePhaseManagerDescriptor` #18571 | 61 | #18582、#18588–#18594（8 个） |
| `TWorldInterface` #115030 | ≈18,364（本轮口径） | #115041–#115044（4 个） |
| `Unit_T34_85M` #19914 | 295 | **0** |

- **反向祖先并集 = 7 个**（§4），全部是全局对象，无任何 `TUnite*` / 模块 → 所有单位不可达。
- **从 12 wrapper 出发的前向闭包（含自身，递归展开全部容器）= 40 对象**：12 wrapper + 4 `TRuseChronoLabelDescriptor` + 5 TTextStyle（#18606,#18607,#18611,#18621,#18623）+ 2 TParagraphStyle（#18605,#18610）+ 2 TLabelTransformationComposition（#18604,#18609）+ 1 TTextFormatScript（#18608）+ 2 TTFSCommand_StyleChange（#18614,#18616）+ 5 TTFSCommand_UISymbol（#18615,#18617–#18620）+ 5 TUIResourceTexture（#18622,#18624–#18627）+ 1 TLabelTransformVerticalQuantizedOrientation（#18612）+ 1 TLabelTransformPostTranslateForArea（#18613）。
- **TViewVariantDescriptor：没有直接引用/入边，前向闭包 0 个 VVD。** 同 3 个管理器的并集闭包里出现的 5 个 VVD（#18596–#18600，层名 `Calque_Fleche_GD` 等；#18574/#18575 各可达 5 个，#115036 只有 #18596）来自兄弟 `TGfxDescriptorPath` 的字段，不是本类。本类 schema 也不允许加 `ViewVariantDescriptor`。

### 5.2 共享（改前先 clone）

| 对象 | 入边 | 谁在共用 |
|---|---:|---|
| 12 个 wrapper | 各 1 | **无共享**：每个 wrapper 只被自己的管理器字段引用 |
| 4 个 label | 各 3 | 三管理器同槽共享；见 §1.2 表 |
| TTextStyle **#18607** | 4 | 4 个 label 的 `TextStyleTimer`（CommandPoint + 陆/海/空增援） |
| TTextStyle **#18611** | 3 | #18601/#18602/#18603 的 `TextStyleName` |
| TParagraphStyle **#18610** | 6 | 3 个增援 label 的 `ParagraphStyleName` + `ParagraphStyleTimer` |
| TParagraphStyle **#18605** | 2 | #18595 的 Name + Timer |
| TLabelTransformationComposition **#18609** | 3 | 3 个增援 label 的 `LabelReferentiel` |
| TLabelTransformationComposition **#18604** | 1 | #18595 |
| TLabelTransformPostTranslateForArea **#18613** | 2 | #18604 + #18609 的 Transformations |
| TTextFormatScript **#18608** | 1 | #18595.TFSName |
| TTextStyle **#18606** | 1 | #18595.TextStyleName |
| TUIResourceTexture #18622/#18624–#18627 | 各 1 | TFS 的 5 个 UISymbol |
| TTextStyle #18621/#18623 | 各 1 | TFS 的 StyleChange #18614/#18616 |

- 改 #18607 会同时改 4 个计时标签；改 #18611 会同时改 3 个增援名称；改 #18604 / #18609 会改对应 label 的位置/朝向；改 #18613 同时改两条 referentiel 链。

## 6. 典型样本链

```text
[CommandPoint 槽]  TGamePhaseManagerDescriptor #18571
  → TWargameGamePhaseDescriptor #18572 → TCommandementZoneManagerDescriptor #18574
      .CommandPointFeedbackDescriptor → TGfxDescriptorRuseChrono #18582
        └ RuseChronoLabelDescriptor → TRuseChronoLabelDescriptor #18595  (top; 12 字段)
            UI3DLayer=TRAN[61] Zoom12bis
            LabelReferentiel→#18604 RuseChronoLabelReferentiel
                 ├ #18612 TLabelTransformVerticalQuantizedOrientation (IsLabelHorizontal=True, …)
                 └ #18613 TLabelTransformPostTranslateForArea (LabelTranslateForArea)
            TextTypefaceName=TRAN[62]; TextTypefaceTimer=TRAN[63]
            ParagraphStyleName/Timer→#18605 (Alignment=1, VerticalAlignment=1)
            TextStyleName→#18606 TTextStyle (35000 黄, ColorStroke α128)
            TextStyleTimer→#18607 TTextStyle (40000, A=0/8/8)
            TFSName→#18608 TTextFormatScript: default→#18621 / command→#18622(com_unit_big.png)
                                               DLC2_NOBODY→#18623 / DLC2_NATO/PACT/…→#18624–#18627
            VisibilityRange=TRAN[64] UI3DLayer_Wargame; FadeDuration=0.5
            OpacityControlByFloat=TRAN[59] Material_AreaFill_Deploiement

[增援文本槽] #18575.ReinforcementTextLandFeedbackDescriptor → #18592 → #18601  (同 #18593→#18602, #18594→#18603)
  TRuseChronoLabelDescriptor #18601 (top; 11 字段，无 TFSName；与 #18602/#18603 同值)
      LabelReferentiel→#18609 ReinforcementTextReferentiel → [#18613]
      ParagraphStyleName/Timer→#18610 (VerticalAlignment=4)
      TextStyleName→#18611 TTextStyle (16000 黄, ColorStroke α128)
      TextStyleTimer→#18607 (同上，共享)
      VisibilityRange=TRAN[58] CommandZoneManagerProxy; FadeDuration=0.5
      其余 UI3DLayer / typeface / OpacityControlByFloat 同 #18595

[Script 槽] TWorldInterface #115030 → TScriptZoneManagerDescriptor #115036
  .CommandPointFeedbackDescriptor → #115041 → #18595
  .ReinforcementText{Land,Sea,Air}FeedbackDescriptor → #115042/#115043/#115044 → #18601/#18602/#18603
```

## 7. EXE / RTTI 证据（只读反汇编；未启动游戏）

- **RTTI**（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt)）：
  - L5782 `TGfxDescriptorRuseChrono`；L5891 `TGfxInstanceRuseChrono`；L5892 `TGfxInstanceRegistrationHelper<TGfxInstanceRuseChrono, TGfxInstance, TGfxDescriptor>`（运行时实例类 + 注册助手）。
  - L8009–8012 `TPropertyTraits<refptr<TGfxDescriptorRuseChrono>>`；L8080 `TPropertyFastAndDumbReadWriteField<refptr<TGfxDescriptorRuseChrono>>`（有属性持该类型）。
  - L5743–5746 `TPropertyTraits<refptr<TRuseChronoLabelDescriptor>>`；L5817 `TPropertyFastAndDumbReadWriteField<refptr<TRuseChronoLabelDescriptor>>`（唯一字段的类型）。
  - L11095 `TRuseChronoLabelDescriptor`；L11096 `TRuseChronoLabelInstance`；L11097 `TLabelFadeHelper<VTLabelInstance>`。
- **类工厂（继承）**：`@VA 0x96a873` `push 0x1991a1c`（类名）/ `push 0x96de80` / `push [0x202cdec]` → `call 0x54f140`，结果存 `[0x202d48c]`。`[0x202cdec]` 是 **TGfxDescriptor**（[TGfxDescriptorPath 档](TGfxDescriptorPath.md) §6.1 已定）→ C++ 层级 `TGfxDescriptor → TGfxDescriptorRuseChrono`。
- **字段注册**：`@VA 0x970b20–0x970b41`：`mov esi,[0x202d48c]` → `push 0x2c / push 0 / push 0x1991a38 ('RuseChronoLabelDescriptor') / call 0x9648d0` → `…call 0x5658a0`。**本类只注册这 1 个字段**，与 NDF 完全一致。紧接着 `0x970b50` 起是 `TGfxDescriptorTexte`（`[0x202d450]`）的 `Color / FontSize / Decalage3D / Decalage2D` —— 不要当成本类字段。
- **字符串 / xref**：类名 @file `0x1590e1c`（VA `0x1991a1c`）→ xref `0x96a873`；字段名 @file `0x1590e38`（VA `0x1991a38`）→ xref `0x970b2b`；`TGfxDescriptorTexte` @file `0x1590e90`。
- **目标类的 EXE 字段表**：`@VA 0xf334e3` 类名；`@VA 0xf36db0–0xf36efd` 字段注册 **13 个** = NDF 12 个 + **`TFSTimer`**（@VA `0xf36e9c`，push `0x19e78d4`，offset 0x30）。offset 表：0x0c UI3DLayer、0x10 LabelReferentiel、0x14 TextTypefaceName、0x18 TextTypefaceTimer、0x1c ParagraphStyleName、0x20 ParagraphStyleTimer、0x24 TextStyleName、0x28 TextStyleTimer、0x2c TFSName、0x30 **TFSTimer**、0x34 VisibilityRange、0x38 FadeDuration、0x3c OpacityControlByFloat。`TFSTimer` 在 NDF 375 类的任何属性名里都不存在，4 个 label 也 0 填充 → 严格 schema 不能写。
- **基类字段不进 NDF**：`TGfxDescriptor` 的 EXE 注册字段（`SousElements`、`VisibilityRange`、`InvisibleAtStart`、`_ShortDatabaseName`）不在本类 NDF schema 中，12 个对象一个都没填。
- **同词干扰**：EXE 还有 `ChronoDrawer` @0x159590c、`TUIChronoDrawer` / `TUICommonChronoDrawer`（RTTI）——2D UI 的 ChronoDrawer，与本类无静态引用；`NewRuseEnemy/NewRuseAlliance/NewRusePlayer`（@0x1993254–0x1993274，另一组 Acknow 枚举串）、`FxRuseHeight`/`FxRuseSpacing`（别类字段）、`..\Data\ActOfRuse\`（目录名）都只是同词，不能当本类语义证据。

> 证据边界：只做到「类工厂 / 字段注册 / RTTI / 字符串」级；**没有**反汇编运行时刷新逻辑。字段语义来自名字 + 引用链 + 游戏阶段上下文，均未实机验证。

## 8. 怎么用 / 怎么改

### 8.1 看

```powershell
python core\ndf_explore.py class-objs TGfxDescriptorRuseChrono     # 12 个，无 debug 名
python core\ndf_explore.py object 18582 --depth 2                 # 按 id 看 wrapper → label
python core\ndf_explore.py object 18574 --depth 1                 # 看 4 个槽所在的管理器
```

- `data/editor/project.json` 0 命中；`core/deep_clone.py` 的 CLONE_CLASSES 不含本类/目标/下游。**本类目前不在 `/unit` 对象页的链上，只能从 NDF 工具进入**（全局资源入口：`TGamePhaseManagerDescriptor #18571`、`TWorldInterface #115030`）。

### 8.2 改一条槽（示意；这些 id 不在当前工程，需先导入或改用实验 NDF 直接写入）

```text
# 只改 CommandPhase 管理器的 CommandPoint 槽（其余 11 个 wrapper 不动）
clone TRuseChronoLabelDescriptor #18595 → g_cp_label
clone TTextStyle #18606 → g_cp_name              # 名字样式：入度 1，可放心改 clone
set g_cp_name ColorUp 255,0,255,255
set g_cp_name ColorBottom 255,0,255,255
set g_cp_label TextStyleName @g_cp_name
clone TGfxDescriptorRuseChrono #18582 → g_cp_wrap
set g_cp_wrap RuseChronoLabelDescriptor @g_cp_label
set #18574 CommandPointFeedbackDescriptor @g_cp_wrap
check
```

- 想改计时色，还要 `clone TTextStyle #18607 → g_timer` 并 `set g_cp_label TextStyleTimer @g_timer`（#18607 原样是共享 + 近透明）。
- 不想动 label 结构时，**也可以只改 wrapper 的这一个字段**（如把 #18582.RuseChronoLabelDescriptor 从 #18595 改指 #18601）——wrapper 是私有的，只会影响 #18574 的 CommandPoint 槽；这同时改变整套外观（见 T-RUSECHRONO-04）。
- wrapper 自己没人共享，但 **wrapper 的目标 label 共享**：不要 `set #18595 TextStyleName …`（会同时改 3 个管理器）。

### 8.3 想改什么 → 动哪里

| 目标 | 字段 / 对象 | 备注 |
|---|---|---|
| CommandPoint 名文字颜色/字号/描边 | `TTextStyle #18606`（`#18595.TextStyleName`） | 入度 1，可直改；FontSize 35000（3D 内部量级，勿按 2D 的 14–24 改） |
| CommandPoint 计时文字样式 | `TTextStyle #18607` | 4 个 label 共用；FontSize 40000；alpha 0/8/8 是原值 |
| 增援名文字样式 | `TTextStyle #18611` | 3 个增援 label 共用；FontSize 16000 |
| 字体族（typeface） | label.`TextTypefaceName` / `.TextTypefaceTimer` | 4 个 label 全用 TRAN[62] / TRAN[63]（同一个 token）；TRAN 是名字池，不能凭空猜 |
| 段落对齐 | `TParagraphStyle #18605` / `#18610` | #18610 6 入边；Alignment/VerticalAlignment 枚举值含义未证 |
| 位置 / 朝向 | `LabelReferentiel` → #18604 / #18609 → #18612 / #18613 | #18612 只 CommandPoint 有；#18613 共享 2 处；运行效果未测 |
| 淡出时长 | label.`FadeDuration` | 4 个都是 0.5；改哪个 label 就只影响哪个（但 label 本身共享 3 管理器） |
| 可见层 / pass | label.`VisibilityRange`；`UI3DLayer` | 64 `UI3DLayer_Wargame` vs 58 `CommandZoneManagerProxy`；UI3DLayer 都是 TRAN[61] `Zoom12bis` |
| CommandPoint 内嵌 `#command` 图标 / TFS 样式 | `#18595.TFSName → TTextFormatScript #18608` | 只有 #18595 有；改 #18608 就只影响它（入度 1） |
| 只改一个管理器的一槽 | 管理器的 4 个字段 → wrapper → label | clone label（+要改的下游）→ 改 wrapper 指针 → 改管理器字段 |
| 整个 3D 标签链的绘制层 / VVD | 不在本类 | 没有 VVD 字段；同管理器 5 个 VVD 属 Path 兄弟 |
| 计时数字 / 文案 / 触发时机 | 不在 NDF（运行态） | 链上无文本/本地化/时间数值字段 |

## 9. 坑（精简；完整 18 条见 JSON `pitfalls`）

1. **只有 1 个字段**：颜色、字体、字号、描边、位置、淡出、计时样式都不在本类——在 `TRuseChronoLabelDescriptor` 及 `TTextStyle` / `TParagraphStyle` / `TTextFormatScript` / TRAN 里。别在本类找时间/字号。
2. 不要把 `_ShortDatabaseName`、`ClassNameForDebug`、`VisibilityRange`、`SousElements` 等写进本类：NDF schema 只有 `RuseChronoLabelDescriptor`；EXE 的 TGfxDescriptor 基类虽有这些字段，本类 12 个对象一个都没填。
3. **共享在下游**：12 个 wrapper 私有（入度 1），4 个 label 各共享 3 次。改 label 或其下游 = 同时改 CommandPhase、DeployPhase、Script 三个管理器；要局部改先 clone label 再改管理器字段。
4. **三个增援 label 逐字段相同**（#18601/#18602/#18603）：只能靠父字段名区分 Land / Sea / Air；要分别改样式就各自 clone。
5. **12 个 wrapper 只有 4 种取值**：同槽 3 个 wrapper 同值；不是 12 种外观。
6. **TViewVariantDescriptor 无引用**：本类闭包 0 VVD；同管理器闭包里的 5 个 VVD 属 Path 字段。不要加 `ViewVariantDescriptor`。
7. **不是单位模块 / 不在单位链**：T-34 闭包 0；反向祖先 7 个全局对象里没有 TUnite*。不要把三个 ZoneManager 加进单位 Modules。
8. **没有名字、不是 top**：0/12 `_ShortDatabaseName`、0/12 `ClassNameForDebug`、0/12 top=True；只能按 id / 类枚举找。
9. **top 标记不代表未用**：0 入边根是 #18571 与 #115030；中间 5 个（#18572/#18573/#18574/#18575/#115036）也 top=True 但被引用；4 个 label 也 top=True。
10. **#18607 近透明不是 bug**：ColorUp A=0、ColorBottom A=8、ColorStroke A=8；4 个 label 共用，别随手改成不透明还当修复。
11. **TFSName 只有 #18595 有**（fill 0.25）：CommandPoint 标签的 TFS #18608 含 `command` UISymbol（com_unit_big.png）和 4 个 DLC2 阵营符号；增援 label 没有 TFS。
12. **EXE 多出的 `TFSTimer`**：TRuseChronoLabelDescriptor 运行时 13 字段，NDF 12 字段（无 TFSTimer）；它不在任何 NDF 类里 → 不能写，也不属本类。
13. **别和 Path 字段混**：同一批管理器还有 5 个 `TGfxDescriptorPath` 反馈字段（ReinforcementLocation / 走廊…）。RuseChrono 只有 4 个槽：CommandPoint + 增援文本 ×3。
14. **编辑器 / 深克隆不支持**：`data/editor/project.json` 无本类，`core/deep_clone.py` CLONE_CLASSES 不含本类/目标/下游；要手工 NDF 写入。
15. **tests 全 not_run**：显示文字、何时显示/更新、`TextStyleName` vs `TextStyleTimer` 分工、`FadeDuration`、Script manager 使用时机都没实测；不要把 12 个对象当作游戏里的计时器数值。
16. **「Ruse」别望文生义**：无社区/官方解释；EXE 的 `NewRuse*` / `FxRuse*` 与本类无静态引用。按接线它只跟 command point 与增援文本计时标签有关。
17. **空引用未测**：12/12 都非空；删字段 / 置空 / 指错类会怎样未知（T-RUSECHRONO-07）。
18. **未运行游戏、未改 NDF**；改纯视觉标签对多人同步 / 存档 / 反作弊的影响未知。

## 10. 实验规格（全部 `status: not_run`，由 lead 的统一测试通道执行）

| id | 做什么 | 判读 |
|---|---|---|
| **T-RUSECHRONO-01** | 实验副本：A) TTextStyle #18606（只被 #18595 引）ColorUp/Bottom→洋红、ColorStroke→绿；B) #18607（4 label 共享）颜色→红、alpha→255。进遭遇战部署 + 指挥阶段看 command zone 附近的 3D 标签。 | 名字洋红 + 计时红 → #18595 是 CommandPoint 标签且两样式都参与；只变一部分 → 记录哪部分；全不变 → 该模式未用该管理器或标签被遮/未触发（做 03/08）。 |
| **T-RUSECHRONO-02** | 把 #18611（3 增援 label 的 TextStyleName）ColorUp/Bottom→绿，看部署阶段的陆/海/空增援文本是否都变。再隔离：clone #18601→g_land，clone #18611→g_style（洋红），clone wrapper #18588→g_wland，改 g_wland.RuseChronoLabelDescriptor→g_land、g_land.TextStyleName→g_style，把 #18574.ReinforcementTextLandFeedbackDescriptor→g_wland。只在指挥阶段看。 | 3 个都变 → 共享成立；隔离后只有 Land 变 → 槽→label→样式映射成立；否则记录哪个模式显示哪些文案。 |
| **T-RUSECHRONO-03** | clone #18595 为 cpA/B/C（配不同显色样式）与 3 个 CommandPoint wrapper → wA/wB/wC；把 #18574→wA（洋红）、#18575→wB（绿）、#115036→wC（蓝），其余槽不动。跑普通遭遇战部署→指挥阶段；#115036 若看不到再试教程/战役/脚本战斗。 | 预期 #18575=部署、#18574=指挥；#115036 仅脚本场景；三者都看不到 → 记录实际使用的管理器。 |
| **T-RUSECHRONO-04** | 只把 #18582.RuseChronoLabelDescriptor 从 #18595 改成 #18601，跑一局看 CommandPoint 槽是否变成增援文本外观（16000 字体、ReinforcementTextReferentiel、无 TFSName）。 | 整套外观变化 → 纯单指针句柄成立，槽的样式身份由目标 label 决定；无变化 → 引擎另有选择逻辑或槽不可见。 |
| **T-RUSECHRONO-05** | clone #18595→g_cp、clone wrapper #18582→g_w，把 #18574.CommandPointFeedbackDescriptor→g_w；分别单变量：A) FadeDuration 0.5→5.0；B) VisibilityRange TRAN[64]→TRAN[58]；C) UI3DLayer TRAN[61]→另一 token；D) TextStyleName #18606→#18611（16000）。 | A 淡出变化 / B、C 出现层变化 / D 字号变化 → 字段经 label 生效；全无变化先做 03。 |
| **T-RUSECHRONO-06** | 同 05 挂 clone label：A) 删 g_cp.TFSName（或 clone #18608 并删 `command` 键）；B) 把 #18622 com_unit_big.png 改指别的显眼贴图。看 CommandPoint 标签内嵌符号/样式变化。 | 内嵌 command 图标或样式消失/换图 → TFSName 用于标签富文本；否则该 TFS 用在别处。 |
| **T-RUSECHRONO-07** | 从 clone 的 wrapper 删 RuseChronoLabelDescriptor、置空、或指向错误类（TTextStyle）；让管理器只指向它，启动进战斗，记录日志/崩溃/标签状态。 | 无崩溃且标签消失 → 空引用被跳过；加载器报错 → 严格校验；崩溃 → 必须有有效 label。 |
| **T-RUSECHRONO-08** | 用未改副本录一局遭遇战部署→指挥 30–60 秒，每秒截图/记时：记录三维标签实际文字与数值、出现/消失、与 command zone 占领/增援到达的关系；比较 1 vs 2 个 command zone 时计时变化。 | 数值随时间/占区更新 → 运行态计时显示；记录实际文案、计时方向与阈值，回答 §11 的显示语义问题。 |

## 11. 不确定项（完整 15 条见 JSON `open_questions`）

- **「Ruse」的词义/来历**：没有社区/官方解释；EXE 的 `NewRuseEnemy/NewRuseAlliance/NewRusePlayer`、`FxRuseHeight/FxRuseSpacing`、`..\Data\ActOfRuse\` 都只是同词，无法证明语义。按接线它只跟 command point / 增援文本计时标签有关。
- **四槽各自显示什么**：`CommandPointFeedbackDescriptor` 显示的是可用 command points 余额、收入速率、还是下一个增援倒计时？`ReinforcementText{Land,Sea,Air}FeedbackDescriptor` 显示到达倒计时、可用提示还是增援点名称？仅有字段名 + 文本样式。
- **文字内容从哪里来**：整条链没有文案 / 本地化 hash / 格式字符串字段（TFS 只管内嵌符号和样式）→ 推测运行态给；实际文本、数字格式未知。
- **TextStyleName vs TextStyleTimer 的分工**：推测名称 vs 计时数字（35000 vs 40000、16000 vs 40000）。为什么 #18607 的 alpha 只有 0/8/8？是计时器未激活时隐藏，还是淡入/闪烁用？未证。
- **参考系位置/朝向**：#18612 `TLabelTransformVerticalQuantizedOrientation`（`TimeConstante=4`、`Hysteresis=1.4`、`AnimDuration=0.5`）与 #18613 `TLabelTransformPostTranslateForArea`（只有短名 `LabelTranslateForArea`）具体怎么算、是否贴在 command zone / 增援区域上方，未测。
- **为什么 3 个增援 label 完全同值、3 管理器共享 label 却各建 wrapper**：是历史复制（方便以后分风格）还是运行时会分别写状态（每个 manager 一个 `TGfxInstanceRuseChrono`）？静态数据看不出。
- **`TScriptZoneManagerDescriptor #115036` 什么时候用**：教程 / 战役 / 脚本战区专用，还是普通遭遇战也访问？未证。
- **同套 label 同时被 CommandPhase #18572 与 DeploiementPhase #18573 使用**：两阶段显示差异（位置/淡入/值的语义）是什么？为何不分开调？
- **空/错引用**：删字段、置空、指错类时跳过 / 日志 / 崩溃？12/12 有值（fill 1.0）没有样本。
- **VVD / 渲染层**：本类与 VVD 无静态边；3D 标签的层/绘制顺序由什么决定（UI3DLayer + VisibilityRange，还是另有 RenderLayer 入口）？
- **`TFSTimer`**：TRuseChronoLabelDescriptor 的 EXE 运行时多出 offset 0x30 的 TFSTimer，NDF 0 填充 → 是 TFSName 的计时版（另一个 TTextFormatScript）吗？为什么原厂从不写？
- **#18607 近透明** 是设计（计时数字被隐藏）还是原厂数据异常？为何 4 个 label 共用？
- **其它 NDF 文件**：本轮只扫 `data/ndf/everything.ndfbin`；scene、scenario/mapia、ui 等其它 NDF 是否还有同类对象或按名引用，未查。
- **多人 / 存档 / 反作弊**：修改纯视觉计时标签的副作用未知；未启动游戏。

## 12. 来源

- [`docs/modules/DEEP_PLAN.md`](../DEEP_PLAN.md) §2–§3（深度档案格式 / tests 只写规格）。
- `data/reports/schema_reference.json:6007–6027`（TGfxDescriptorRuseChrono）；`data/schema/unit_schema/class_schema_all.json:5226`、`:10012`（TRuseChronoLabelDescriptor）。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性）+ `core/ndf.py`、`core/ndf_explore.py`；本轮只读重算脚本在 `%TEMP%`：`trc_analyze.py`、`trc_parents.py`、`trc_labels.py`、`trc_roots.py`、`trc_reach.py`、`trc_extra.py`、`trc_tfs.py`、`trc_exestr.py`、`trc_disasm.py`、`trc_dis2.py`。
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读字符串扫描 + pefile + capstone 5.0.7 + `archive/shelved/reverse_engineering/re_xrefs.pkl`（VA=文件偏移+0x400c00）。
- `archive/shelved/reverse_engineering/re_rtti.txt:5743–5746, 5782, 5817, 5891–5892, 8009–8012, 8080, 11095–11097`。
- [`docs/UNIT_SCHEMA.md`](../../UNIT_SCHEMA.md):389（本类 12/1）、439（TRuseChronoLabelDescriptor 4/12）、469、515–517、594；[`docs/NDF_DATA_GRAMMAR.md`](../../NDF_DATA_GRAMMAR.md):54–80。
- [`docs/modules/00-overview.md`](../00-overview.md)（全局 UI 资源背景）；[`docs/modules/03-visual.md`](../03-visual.md)（未提本类）。
- [`TTextStyle.md`](TTextStyle.md) §3.3.1（L177–210；TTextStyle 8 条入边、#18606/#18607/#18611、TFS #18608 7 键、共享 #18607/#18611、FontSize 两档）与 [`TTextStyle.json`](../../../data/modules/deep/TTextStyle.json)。
- [`TGfxDescriptor.md`](TGfxDescriptor.md) / `TGfxDescriptor.json`（TGfxDescriptor 25 实例、RTTI 的 TGfxInstanceRuseChrono 线索）；[`TGfxDescriptorPath.md`](TGfxDescriptorPath.md) L182–214、242–250、314 与 `.json`（同 3 个 ZoneManager 的 Path 字段 / VVD / 根 / 0 入边；§6.1 [0x202cdec]=TGfxDescriptor）。
- [`TViewVariantDescriptor.md`](TViewVariantDescriptor.md) / `.json`（VVD 入边来自 Path/ZonePortee 等，不含本类）；[`TAreaEffect.md`](TAreaEffect.md) L30–41、205–226（3 个 ZoneManager 的上游链）。
- [`TEugBInteger.md`](TEugBInteger.md):110–114、146–150（GamePhaseType 1=DeploiementPhase、2=CommandPhase）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:285`（「3D 浮动标签 … TRuseChronoLabelDescriptor(4) … 数据驱动，… 计时器」）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（41 行通读，无本类）、`text-settings.md`、`interface.md`（无本类）；WGRD-Mod-Toolkit 的 `*.md` 无 `RuseChrono|Ruse` 命中；rd_mod docs 仅 `DATA_MODEL.md:285` 一处（已单列）。
- `archive/shelved/bigmek_data/schema/component_audit.json`（旧审计：count 12、prop_count 1、missing_props 1）；`archive/shelved/bigmek_data/schema/class_schema_all.json`。
- 社区机制背景（非字段级）：[Wargame Red Dragon 官方站 · Command zones](https://www.wargame-rd.com/en/rd-gameplay-command.html)（Command Points 与 Reinforcement Sectors）；[Wikipedia: Wargame: Red Dragon](https://en.wikipedia.org/wiki/Wargame:_Red_Dragon)；Steam 指南 *Text Format Script…* https://steamcommunity.com/sharedfiles/filedetails/?id=355698402（仅搜索摘要）。
- Web 搜索 2026-12-21：`"RuseChronoLabelDescriptor"`、`"TGfxDescriptorRuseChrono"`、`"ReinforcementTextLandFeedbackDescriptor"`、`"CommandPointFeedbackDescriptor"`、`"RuseChrono"`、`"FxRuseHeight"`、`"NewRuseEnemy"`、`"Wargame Red Dragon ruse timer"` 等——无字段级/类级命中；只命中 command point 机制的公开描述。
- `data/editor/project.json`（0 命中）；`core/deep_clone.py` CLONE_CLASSES（无本类/TRuseChronoLabelDescriptor/下游）。
