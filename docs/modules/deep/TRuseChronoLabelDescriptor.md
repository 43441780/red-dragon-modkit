# TRuseChronoLabelDescriptor · 诡计计时标签描述符（3D 计时标签：CommandPoint + 增援陆/海/空）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-rusechronolabel` · 状态 **needs_test** · 置信度 **确定**（结构 / 数量 / 引用 / EXE 注册与构造器消费；可见文案、单位未实机）
> 机器可读版：[`data/modules/deep/TRuseChronoLabelDescriptor.json`](../../../data/modules/deep/TRuseChronoLabelDescriptor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / SHA-256 `6B829A65…9DC2C8` / 126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B / SHA-256 `FE70E785…ECDE`；只读）。**未启动游戏、未改 NDF。**

## 0. 一句话

**TRuseChronoLabelDescriptor 是 4 个全局 3D『计时/反馈标签』的样式与变换描述符**：每个对象把 **Name 段**与 **Timer 段**各配一套 TextStyle / ParagraphStyle / TextTypeface（TRAN），再带 LabelReferentiel、UI3DLayer、VisibilityRange、OpacityControlByFloat 与 FadeDuration。4 个实例是 **#18595 CommandPoint**（3 个 ZoneManager 共享，12 字段，唯一有 TFSName→#18608）与 **#18601/#18602/#18603 增援 Land/Sea/Air**（各 11 字段、逐值全同）。它不含文案、计时数值或触发条件，也不在任何单位链上。

| 问题 | 结论 |
|---|---|
| 它是什么 | 4 个全局 3D 计时/反馈标签的样式与变换参数记录（class idx 69） |
| 实例 / 属性 | **4** / **12** 个声明属性（prop id 395–406）；45 次属性使用；4 个 top=True（TOPO）、0 个 `_ShortDatabaseName` / `ClassNameForDebug` |
| 谁引用它 | **12 条入边**，全部 `TGfxDescriptorRuseChrono.RuseChronoLabelDescriptor`；每 label 入度 3；3 个 ZoneManager × 4 个反馈槽 |
| 它引用谁 | 21 条 ObjectReference → 8 个 distinct 目标；20 条 TRAN；4 个 FadeDuration Float32；前向闭包并集 28 个对象 |
| 4 个怎么分 | #18595 CommandPoint（3 wrapper 共享）；#18601 Land；#18602 Sea；#18603 Air（后三者 11 字段逐值全同） |
| 最大共享 | #18607 入度 4（4 个 TextStyleTimer）；#18611=3；#18610=6；#18609=3；#18613=2；#18605=2；#18606=1 但经 #18595 影响 3 个管理器 |
| 单位可达 | **0**：T-34 闭包 295 对象 ∩ 4 label = 0；反向祖先 23 个对象无 TUnite* |
| 最大坑 | 当单位模块；就地改共享；以为 label 自身有文案/倒计时数值；把 `Ruse` 当玩法术语；以为 3 个增援标签值不同 |

## 1. 全量数据画像

### 1.1 类声明

- `TRuseChronoLabelDescriptor`：class index **69**，**4** 个实例，**12** 个声明属性（prop id **395–406**），4 个 `top=True`（TOPO 集合成员），0 个 `_ShortDatabaseName`、0 个 `ClassNameForDebug`。
- 4 个实例：**#18595、#18601、#18602、#18603**。
- `data/reports/schema_reference.json:6028–6191` 与 `data/schema/unit_schema/class_schema_all.json:10012` 一致：objects 4、property_count 12；TFSName occurrences 1，其余 4。
- 45 次属性使用 = #18595 12 + #18601/#18602/#18603 各 11（3 个增援无 TFSName）。

| # | 属性（prop id） | 类型 | EXE 偏移 | 填充 | 值分布（4 个实例） |
|---:|---|---|---:|---:|---|
| 1 | `UI3DLayer` (395) | TransTableReference | 0x0c | 4/4 | TRAN[61] `Zoom12bis` ×4 |
| 2 | `LabelReferentiel` (396) | ObjectReference | 0x10 | 4/4 | →#18604 ×1；→#18609 ×3 |
| 3 | `TextTypefaceName` (397) | TransTableReference | 0x14 | 4/4 | TRAN[62] `AreaFillOpacity` ×4 |
| 4 | `TextTypefaceTimer` (398) | TransTableReference | 0x18 | 4/4 | TRAN[63] `MaterialBezierLine_BichromeStrided` ×4 |
| 5 | `ParagraphStyleName` (399) | ObjectReference | 0x1c | 4/4 | →#18605 ×1；→#18610 ×3 |
| 6 | `ParagraphStyleTimer` (400) | ObjectReference | 0x20 | 4/4 | 同 5（Name 与 Timer 同指） |
| 7 | `TextStyleName` (401) | ObjectReference | 0x24 | 4/4 | →#18606 ×1；→#18611 ×3 |
| 8 | `TextStyleTimer` (402) | ObjectReference | 0x28 | 4/4 | →#18607 ×4 |
| 9 | `TFSName` (403) | ObjectReference | 0x2c | **1/4** | →#18608 ×1（仅 #18595） |
| 10 | `VisibilityRange` (404) | TransTableReference | 0x34 | 4/4 | TRAN[64] ×1；TRAN[58] ×3 |
| 11 | `FadeDuration` (405) | Float32 | 0x38 | 4/4 | 0.5 ×4 |
| 12 | `OpacityControlByFloat` (406) | TransTableReference | 0x3c | 4/4 | TRAN[59] `Material_AreaFill_Deploiement` ×4 |

> EXE 偏移来自字段注册函数 0xf36db0–0xf36efd；EXE 实际注册 **13** 个字段，多一个 NDF 没有的 **`TFSTimer`（0x30）**，见 §5。

### 1.2 4 个实例与 3 个 ZoneManager

| label | 角色 | 3 个 wrapper（唯一字段 = `RuseChronoLabelDescriptor`） | 3 个管理器槽（字段名） | 属性数 | TFSName |
|---|---|---|---|---:|---|
| **#18595** | CommandPoint（命令点反馈标签） | #18582、#18591、#115041 | #18574/#18575/#115036 的 `CommandPointFeedbackDescriptor` | 12 | →#18608 |
| **#18601** | 增援陆（Reinforcement Land） | #18588、#18592、#115042 | 3 管理器的 `ReinforcementTextLandFeedbackDescriptor` | 11 | — |
| **#18602** | 增援海（Reinforcement Sea） | #18589、#18593、#115043 | 3 管理器的 `ReinforcementTextSeaFeedbackDescriptor` | 11 | — |
| **#18603** | 增援空（Reinforcement Air） | #18590、#18594、#115044 | 3 管理器的 `ReinforcementTextAirFeedbackDescriptor` | 11 | — |

| 管理器 | 所在阶段 / 场景 | CommandPoint | Land | Sea | Air |
|---|---|---|---|---|---|
| TCommandementZoneManagerDescriptor **#18574** | TWargameGamePhaseDescriptor #18572（GamePhaseType=2，CommandPhase） | #18582→#18595 | #18588→#18601 | #18589→#18602 | #18590→#18603 |
| TDeploiementZoneManagerDescriptor **#18575** | TDeploiementGamePhaseDescriptor #18573（GamePhaseType=1，DeploiementPhase） | #18591→#18595 | #18592→#18601 | #18593→#18602 | #18594→#18603 |
| TScriptZoneManagerDescriptor **#115036** | TWorldInterface #115030.ScriptZoneManagerDescriptor | #115041→#18595 | #115042→#18601 | #115043→#18602 | #115044→#18603 |

- 根是 **TGamePhaseManagerDescriptor #18571**（top，0 入边）与 **TWorldInterface #115030**（top，0 入边）。
- 3 个管理器把 4 个 label 各引用 3 次 → **每个 label 入度 3**；12 个 wrapper 每个入度 1（私有），没有 wrapper 被共享。
- **#18601/#18602/#18603 逐字段完全同值**（11 属性：同引用目标、同标量、同 TRAN）；三者只是 id / 入边不同。**#18595** 有 12 个字段（多 TFSName），并且 LabelReferentiel、ParagraphStyleName/Timer、TextStyleName、VisibilityRange 的取值与 3 个增援不同。
- 4 个 label 都 top=True（TOPO 列表成员），但**不是 0 入边**（各 3 条入边）；top 只是 NDF 容器的另一个成员标记，见 §3.4。

### 1.3 逐值分布（复核）

- `UI3DLayer` = TRAN[61] `Zoom12bis` ×4/4
- `LabelReferentiel` = #18604 ×1（#18595）/ #18609 ×3
- `TextTypefaceName` = TRAN[62] `AreaFillOpacity` ×4/4
- `TextTypefaceTimer` = TRAN[63] `MaterialBezierLine_BichromeStrided` ×4/4
- `ParagraphStyleName` = #18605 ×1 / #18610 ×3；`ParagraphStyleTimer` 同
- `TextStyleName` = #18606 ×1 / #18611 ×3
- `TextStyleTimer` = #18607 ×4/4
- `TFSName` = #18608 ×1（#18595）
- `VisibilityRange` = TRAN[64] `UI3DLayer_Wargame` ×1（#18595）/ TRAN[58] `CommandZoneManagerProxy` ×3
- `FadeDuration` = 0.5 ×4/4
- `OpacityControlByFloat` = TRAN[59] `Material_AreaFill_Deploiement` ×4/4

## 2. 声明属性逐项

### 2.1 `UI3DLayer`（395；TransTableReference；4/4；EXE 0x0c）

- 4/4 = **TRAN[61] `Zoom12bis`**。全库该 token 共 **13** 次：本类 4 + TFeedbackLabelDescriptor 5 + TDebugLabelDescriptor 4 —— 是 3D 标签族共用的层/档位标识。
- 字段创建器 0x94ee00；构造器 `TRuseChronoLabelInstance::ctor 0xf2fb60` 在 0xf2fbac / 0xf2fba9 把 `descriptor+0xc` 与 `descriptor+0x10`（LabelReferentiel）一起推给 **TLabelInstance 基类构造 0xe5e840**（与 TFeedback 同型），说明它参与标签基类/层的初始化。TRAN 名如何解析成层未知。
- 改：写 `tran:Zoom12bis`（或 61），不是 `@id`。**共享 TRAN token**：改它影响整个 3D 标签族，不是本类私有；换 token 的可见后果未测（T-RUSECHRONOLABEL-04）。不要按字面把 `Zoom12bis` 当缩放档。

### 2.2 `LabelReferentiel`（396；ObjectReference；4/4；EXE 0x10）

- #18595 → **#18604** `TLabelTransformationComposition`（top=True）：`_ShortDatabaseName=RuseChronoLabelReferentiel`，`Transformations=[#18612 TLabelTransformVerticalQuantizedOrientation, #18613 TLabelTransformPostTranslateForArea]`。
  - #18612：`Camera=TRAN[3] DefaultWorld`、`IsLabelHorizontal=True`、`DynamicOrientationTimeConstante=4.0`、`DynamicOrientationHysteresisFactor≈1.4`、`DynamicOrientationAnimDuration=0.5`。
  - #18613：`TLabelTransformPostTranslateForArea`，NDF 只有 `_ShortDatabaseName=LabelTranslateForArea`，**没有 Translation 字段**；native 类派生自 PostTranslate，是否零位移见 TLabelTransformationComposition 档的 open_questions。
- #18601/#18602/#18603 → **#18609** `ReinforcementTextReferentiel`（top=True）：`Transformations=[#18613]`（只有 1 项，无 #18612）。
- 共享：#18604 入度 1（仅 #18595）；#18609 入度 3；#18612 入度 1；**#18613 入度 2**（#18604 与 #18609 共用）。
- 构造器 0xf2fba9 把 `descriptor+0x10` 推给 TLabelInstance 构造 0xe5e840（另一个实参是 `descriptor+0xc` UI3DLayer）。
- 改：偏移/朝向在 #18612/#18613 及 composition 的列表顺序里，不在 label；`Transformations` 是有序管线（TLabelTransformationComposition::apply 按顺序 apply），别排序。要只改一槽先 clone label（必要时 clone composition/子变换）。**不要往 label 加 Translation**（严格 schema）。相关实验：T-LTC-01/02/05 与本档 T-RUSECHRONOLABEL-07。

### 2.3 `TextTypefaceName`（397；TransTableReference；4/4；EXE 0x14）

- 4/4 = **TRAN[62] `AreaFillOpacity`**；该 token 全库仅 4 次、全在本类。
- 名字是材料/透明度词，不是真实字体名——TRAN 是全局 token 池，**解析到哪种字形未知**；它与 TextTypefaceTimer 成对，推测给 Name / Timer 两段选字形。构造器 0xf2fc1c 起把 `descriptor+0x14` 作为 Name 文本四元组之一推给 `0x10d5760`。
- 改：写 `tran:AreaFillOpacity` 或 62；不写 `@id`、不写字体路径。4 个 label 共用此 token；未知合法替换值（T-RUSECHRONOLABEL-08）。

### 2.4 `TextTypefaceTimer`（398；TransTableReference；4/4；EXE 0x18）

- 4/4 = **TRAN[63] `MaterialBezierLine_BichromeStrided`**；全库仅本类 4 次。名像材质/线型，与字段名不对应；真实字形与解析机制未知。
- 构造器 0xf2fc91 起把 `descriptor+0x18` 作为 Timer 文本四元组之一推给 `0x10d5760`。
- 改：同 2.3（`tran:…`/63，不写 @id）；换 token 是否换字体未测。4 个 label 共用此 token。

### 2.5 `ParagraphStyleName`（399；ObjectReference；4/4；EXE 0x1c）

- #18595 → **#18605** `TParagraphStyle`：`Alignment=1`、`VerticalAlignment=1`；入度 **2**（#18595 的 ParagraphStyleName 与 ParagraphStyleTimer 都指它）。
- #18601–#18603 → **#18610** `TParagraphStyle`：`VerticalAlignment=4`、`Alignment` 缺省（按 EXE 构造默认 0）；入度 **6**（3 个 label × Name/Timer 两槽）。
- 这两个 TParagraphStyle 的全部入边都来自本类 4 个 label（没有别的类引用）。
- 构造器 0xf2fc1c 起把 `descriptor+0x1c` 推给 0x10d5760 作为 Name 文本段落。
- 原厂 Name 与 Timer 同指同一段落对象 → 改它会同时改两段对齐。共享先 clone；Alignment/VerticalAlignment 的整数枚举未证（见 TParagraphStyle 档）。

### 2.6 `ParagraphStyleTimer`（400；ObjectReference；4/4；EXE 0x20）

- 4/4 与 ParagraphStyleName 指向同一对象（#18595 两槽同指 #18605；增援 3 个两槽同指 #18610）→ **数据上不存在 Name/Timer 段落差异**。
- 构造器 0xf2fc91 起把 `descriptor+0x20` 推给 0x10d5760 作为 Timer 文本段落。
- 若要让两段段落不同：先 clone TParagraphStyle 并分别重指两槽（T-RUSECHRONOLABEL-01 可顺带验证）。

### 2.7 `TextStyleName`（401；ObjectReference；4/4；EXE 0x24）

- #18595 → **#18606** `TTextStyle`（入度 1）：`FontSize=35000`、`ColorUp=ColorBottom=(255,255,117,255)` 黄、`ColorStroke=(0,0,0,128)`、无 `Stroke`/`AllowSmallFont`。
- #18601–#18603 → **#18611** `TTextStyle`（入度 3）：`FontSize=16000`、同黄、同 ColorStroke；无 Stroke。
- 字号 35000 / 16000 远大于 2D 标签的 14–24，与 TFS UISymbol 的 40000 包围盒同量级（同量级不是换算证明）。
- 构造器 0xf2fc1c 起把 `descriptor+0x24` 推给 0x10d5760 作为 Name 文本样式。
- 改颜色/字号改 **TTextStyle 的 6 个标量字段**，不在 label。注意：#18606 直接入度 1，但 **#18595 被 3 个管理器共享** → 改 #18606 也同时改 3 个 CommandPoint 槽；#18611 改一次影响 3 个增援 Name。要单槽先 clone label + clone TTextStyle 再重指。`Stroke` 未写 True → ColorStroke 是否生效未知（T-TEXTSTYLE-03）。

### 2.8 `TextStyleTimer`（402；ObjectReference；4/4；EXE 0x28）

- 4/4 → **#18607** `TTextStyle`（入度 4）：`FontSize=40000`、`ColorUp=(255,255,255,0)`、`ColorBottom=(255,255,255,8)`、`ColorStroke=(0,0,0,8)`，无 `Stroke`/`AllowSmallFont`。
- **alpha 0/8/8 近透明是原厂值**，不是缺字段。Timer 段可能默认隐藏、靠淡入/闪烁/运行时 alpha 显示，或只在某状态出现（见 open_questions）。
- 构造器 0xf2fc91 起把 `descriptor+0x28` 与 +0x20/+0x18/+0x30 一起推给 0x10d5760 作为 Timer 文本样式 —— 与 Name 四元组（+0x1c/+0x14/+0x24/+0x2c）结构对称，**静态证实 Name/Timer 是两套独立文本**。
- 改 #18607 影响全部 4 个 label 的 Timer 段。要测 Timer：clone #18607 并把 ColorUp/ColorBottom alpha 提到 255（如红色），只重指一个 label 的 TextStyleTimer；别直接改原档（T-RUSECHRONOLABEL-01/02）。

### 2.9 `TFSName`（403；ObjectReference；1/4；EXE 0x2c）

- 仅 **#18595** 有 → **#18608** `TTextFormatScript`（top 属性的**唯一** TFSName 用法、唯一入边）。#18601/#18602/#18603 **没有 TFSName**（fill 1/4）。
- `#18608.Commands` 是 7 键 MapList：
  - `default` → #18614 `TTFSCommand_StyleChange` → #18621 `TTextStyle`（35000 黄，ColorStroke alpha 255）
  - `command` → #18615 `TTFSCommand_UISymbol` → #18622 `TUIResourceTexture` `com_unit_big.png`（BBMin (0,-20000,0)、BBMax (40000,0,0)、UseTextColor=True）
  - `DLC2_NOBODY` → #18616 `TTFSCommand_StyleChange` → #18623 `TTextStyle`（35000 灰→蓝）
  - `DLC2_NATO` → #18617 → #18624 `Zone_NATO.png`
  - `DLC2_PACT` → #18618 → #18625 `Zone_PACT.png`
  - `DLC2_NATO_OPFOR` → #18619 → #18626 `Zone_NATO_OPFOR.png`
  - `DLC2_PACT_OPFOR` → #18620 → #18627 `Zone_PACT_OPFOR.png`
  - 4 张 Zone 图都是 40000×40000、UsefulnessMask=8404992、AsynchronousTextureSourceCarac=TRAN[66]；5 个 UISymbol 都是 UseTextColor 只 #18615 True，ShaderDescriptor=TRAN[65] Typefaces。
- 构造器 0xf2fc2c 起把 `descriptor+0x2c` 推给 0x10d5760 —— **Name 文本四元组的第 4 项**；Timer 文本的四元组第 4 项是 **TFSTimer（+0x30，EXE-only）**。这是「TFSName 管 Name 段」最直接的静态证据。
- EXE 的 CommandPoint 反馈文本格式串（UTF-16）：VA 0x19ba794 = `+%1#command` + LF + `%2`，唯一 xref 0xbc6ea8。`#command` 与 #18608 的 `command` 键吻合：%1 是 Name 段（带 `#command` 图标），%2 是另一段（推测 Timer 段）。旁边 VA 0x19ba800 还有法文诊断串 `Le tag de point de commandement a le champ Name qui est déjà utilisé par un autre tag de point de commandement... Nom du tag = %1`（说明 CommandPoint tag 有运行态 Name 概念，不是本类字段名）。
- 改：换图标/内嵌样式改 #18608.Commands 的键值；#18608 只被 #18595 引用，但 #18595 被 3 个管理器共享 → 3 槽同变。要单槽 clone #18595（必要时 clone #18608）并挂到目标 wrapper。**不要加 TFSTimer**（NDF 无此属性名，严格 schema 写入会失败）。T-RUSECHRONOLABEL-05 可测删键/缺省。

### 2.10 `VisibilityRange`（404；TransTableReference；4/4；EXE 0x34）

- #18595 = **TRAN[64] `UI3DLayer_Wargame`**（全库 5 次：4 个 TGfxDescriptorInfoPanelEtiquette3D + 本 1）。
- #18601/#18602/#18603 = **TRAN[58] `CommandZoneManagerProxy`**（全库 10 次：TGfxDescriptorPath 7 + 本 3）。
- 同字段在 CommandPoint 与增援标签用不同 token，可能是不同渲染 pass/可见性组；**不是数值距离**。auto 释义「可见范围」只是按字段名直译。
- **更新函数 0xf37650**（主 vtable 0x19e77b4 第 3 项）读 `[descriptor+0x34]` 指针并 `call 0x7fc580`：0x7fc580 读该对象 `[ecx+0x30]` 所指 float(+0xc) 与 `[ecx+0x34]` 比较（`setae`），或读 `[ecx+0x1c]` byte → 作为可见性判定（非 0 才继续）。所以它确实是运行态的可见性门控，不是一个距离数字。
- 改：token 不是数字；隔离先 clone label。可测 #18595 的 64→58 是否消失/换层（T-RUSECHRONOLABEL-04）。

### 2.11 `FadeDuration`（405；Float32；4/4；EXE 0x38）

- 4/4 全为 **0.5**；本类唯一数值标量，也是全库 NDF 唯一声明 `FadeDuration` 的类。
- 构造器 0xf2fd1a 读 `descriptor+0x38` 的 float → 0x7c6ef0(ecx=instance+0x48, 2) → 0x7c6e50(float)；0x7c6e50 用 `maxss 0.001`（[0x194be78]）clamp 后写 fade helper → **是淡入淡出 helper 的时长参数，不是倒计时总长**。单位（秒？）与触发（出现/消失/切换）仍未实机。
- 改：直接改 Float（单槽则 clone label + wrapper）。先试 5.0 或 0.05 看淡出速度；不要把它当计时器时长（T-RUSECHRONOLABEL-03）。

### 2.12 `OpacityControlByFloat`（406；TransTableReference；4/4；EXE 0x3c）

- 4/4 = **TRAN[59] `Material_AreaFill_Deploiement`**。全库 11 次：TGfxDescriptorPath 7 + 本类 4；与 TGfxDescriptorPath 同名字段、同 token。
- 字段名直译「由浮点控制透明度」，但类型是 **TRAN**（材质/模式 token）不是 float。构造器 0xf2fb60 未读它；**更新函数 0xf37650** 读 `[descriptor+0x3c]` 所指对象（非空时）的 float `[+0xc]`，与 fade helper 的 alpha 值取 `minss` 封顶，再以 **1/255**（[0x194be7c]）为阈值决定是否跳过渲染 → 已静态证实它是 **alpha 上限控制**（不是直接透明度值）。
- 改：写 `tran:…`/59，不是改数值透明度；该 token 还被 7 个 TGfxDescriptorPath 用。要测先 clone label 换 token（T-RUSECHRONOLABEL-04）。

## 3. 引用、闭包与共享

### 3.1 上游（谁引用 4 个 label）

递归扫描 126,019 个对象的所有属性（含 List / MapList / Map 的 key 与 value）指向 4 个 label 的 ObjectReference **共 12 条**，全部来自 `TGfxDescriptorRuseChrono.RuseChronoLabelDescriptor`，**入度各 3**，没有其它类/字段/列表引用：

| label | 引用的 wrapper（→ 管理器） |
|---|---|
| #18595 | #18582（#18574）、#18591（#18575）、#115041（#115036） |
| #18601 | #18588（#18574）、#18592（#18575）、#115042（#115036） |
| #18602 | #18589（#18574）、#18593（#18575）、#115043（#115036） |
| #18603 | #18590（#18574）、#18594（#18575）、#115044（#115036） |

- 反向祖先（含自身，沿全部 ObjectReference 边 BFS）并集 **23 个对象**：4 label + 12 wrapper（#18582,#18588,#18589,#18590,#18591,#18592,#18593,#18594,#115041,#115042,#115043,#115044）+ #18571 TGamePhaseManagerDescriptor + #18572 TWargameGamePhaseDescriptor + #18573 TDeploiementGamePhaseDescriptor + #18574 TCommandementZoneManagerDescriptor + #18575 TDeploiementZoneManagerDescriptor + #115030 TWorldInterface + #115036 TScriptZoneManagerDescriptor。
- 无 TUnite* / 单位模块 / 装备类。

### 3.2 直接出边与闭包

- 直接 ObjectReference 出边 **21 条**（#18595 6 条、其余各 5 条）→ **8 个 distinct 目标**：
  - TTextStyle 8 条：#18606×1（TextStyleName）、#18611×3（TextStyleName）、#18607×4（TextStyleTimer）
  - TParagraphStyle 8 条：#18605×2（#18595 Name+Timer）、#18610×6（3 个增援 ×2）
  - TLabelTransformationComposition 4 条：#18604×1、#18609×3
  - TTextFormatScript 1 条：#18608×1
- 另有 **20 条 TRAN**（UI3DLayer / TextTypefaceName / TextTypefaceTimer / VisibilityRange / OpacityControlByFloat ×4）与 **4 条 Float32**（FadeDuration）。
- 前向闭包（含自身，递归展开 List/MapList/Map）：**#18595 = 22 个对象；#18601/#18602/#18603 各 6 个；并集 28 个对象**：
  - 4 TRuseChronoLabelDescriptor
  - 2 TLabelTransformationComposition（#18604、#18609）
  - 2 TParagraphStyle（#18605、#18610）
  - 5 TTextStyle（#18606、#18607、#18611、#18621、#18623）
  - 1 TTextFormatScript（#18608）
  - 2 TTFSCommand_StyleChange（#18614、#18616）
  - 5 TTFSCommand_UISymbol（#18615、#18617–#18620）
  - 5 TUIResourceTexture（#18622、#18624–#18627）
  - 1 TLabelTransformVerticalQuantizedOrientation（#18612）
  - 1 TLabelTransformPostTranslateForArea（#18613）

### 3.3 下游共享（改前先 clone）

| 对象 | 类 | 全库入度 | 引用者（全部是这 4 个 label 的字段，除 #18613 经 composition） | 备注 |
|---|---|---:|---|---|
| #18607 | TTextStyle | **4** | 4 个 label 的 TextStyleTimer | FontSize 40000、alpha 0/8/8 |
| #18611 | TTextStyle | **3** | #18601–03 的 TextStyleName | 16000 黄 |
| #18610 | TParagraphStyle | **6** | #18601–03 的 ParagraphStyleName+Timer | VerticalAlignment=4 |
| #18609 | TLabelTransformationComposition | **3** | #18601–03 的 LabelReferentiel | ReinforcementTextReferentiel，[#18613] |
| #18613 | TLabelTransformPostTranslateForArea | **2** | #18604、#18609 的 Transformations | 跨 CommandPoint/增援 |
| #18605 | TParagraphStyle | **2** | #18595 的 ParagraphStyleName+Timer | Alignment=1、VerticalAlignment=1 |
| #18604 | TLabelTransformationComposition | 1 | #18595.LabelReferentiel | RuseChronoLabelReferentiel，[#18612,#18613] |
| #18606 | TTextStyle | 1 | #18595.TextStyleName | **但 #18595 被 3 管理器共享 → 改它 3 槽同变** |
| #18608 | TTextFormatScript | 1 | #18595.TFSName | 其 7 个 Commands 子对象各有 1 入边；整个 #18608 经 #18595 被 3 管理器共享 |
| #18612 | TLabelTransformVerticalQuantizedOrientation | 1 | #18604.Transformations[0] | 仅 CommandPoint |

- TRAN 共享：**#61 Zoom12bis = 13 次**（本类 4 + TFeedbackLabelDescriptor 5 + TDebugLabelDescriptor 4）；**#64 UI3DLayer_Wargame = 5 次**（本类 1 + TGfxDescriptorInfoPanelEtiquette3D 4）；**#58 CommandZoneManagerProxy = 10 次**（本类 3 + TGfxDescriptorPath 7）；**#59 Material_AreaFill_Deploiement = 11 次**（本类 4 + TGfxDescriptorPath 7）；**#62、#63 各 4 次且全在本类**。
- 4 个 label 自身入度 3；3 个增援 label 逐值相同但对象不同（id / 入边不同）。

### 3.4 可达性

- **不可达**：Unit_T34_85M #19914 的前向闭包 **295** 个对象与 4 个 label 交集 **0**；反向祖先 23 个对象没有 TUnite*；`data/editor/project.json` 0 命中；`core/deep_clone.py` 的 `CLONE_CLASSES`（12 个模块类）不含本类；`/unit` 没有入口。
- TWorldInterface #115030 的前向闭包 **18,364** 个对象包含本类 4 个及 28 对象并集。
- top=True（`n.top_objects`，NDF 的 TOPO 列表）是 4/4；这不等于「0 入边」（各 3 条入边）。`_ShortDatabaseName` / `ClassNameForDebug` 0/4，不能按显示名搜，只能按 id。
- 本类不是 TGfxDescriptor 的子类实例（无 `SousElements` / 基类字段）；它由 `TGfxDescriptorRuseChrono`（GFx wrapper）单独指向。

### 3.5 与邻居 3D 标签类的对照

| 类 | 实例 | 区别 |
|---|---:|---|
| **TRuseChronoLabelDescriptor** | 4 | Name/Timer 两套样式 + TextTypeface 两 token + TFSName + FadeDuration + VisibilityRange + OpacityControlByFloat；经阶段 ZoneManager 的 wrapper 进入 |
| TFeedbackLabelDescriptor | 5 | TWorldInterface.FeedbackTextManager→5 个；有 TextStyle/ParagraphStyle/LabelReferentiel/UI3DLayer=61/TextTypeface=TRAN[204]+TotalTime/FadeOutTime/InitialOffset/FinalOffset/FadeInTime 等；无 Name/Timer 两套、无 TFSName |
| TDebugLabelDescriptor | 4 | TWorldConstantes.GfxText*→4 个；有 TextStyle/ParagraphStyle/LabelReferentiel/TextureBG/TextureDrawer/Typeface/DefaultColor/DefaultLineColor/Margins；UI3DLayer=61；无 TFS/FadeDuration |
| TCityLabelDescriptor（#113594/#113600）/ TMountainLabelDescriptor（#113604） | 2 / 1 | 各 3 字段（TextStyle/ParagraphStyle/LabelReferentiel），LabelReferentiel→TLabelTransformationComposition #113590/#113602；top=True、0 入边 |

共性：4 个 *LabelDescriptor 类都在全局 UI 链上、都不在任何单位链上、都无 `ClassNameForDebug`。本类独特处：**Name/Timer 成对样式 + TFSName + FadeDuration + OpacityControlByFloat + VisibilityRange**，且被 3 个阶段管理器共享。

## 4. 典型样本链

### 4.1 CommandPoint 链（#18595，3 个管理器共享）

```text
TGamePhaseManagerDescriptor #18571 (top, 0 入边)
├─ GamePhaseDescriptorList[0] → TWargameGamePhaseDescriptor #18572 (GamePhaseType=2, CommandPhase)
│    └ ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574
│         ├ CommandPointFeedbackDescriptor → TGfxDescriptorRuseChrono #18582
│         │    └ RuseChronoLabelDescriptor → TRuseChronoLabelDescriptor #18595  ★ 12 字段
│         ├ ReinforcementTextLandFeedbackDescriptor → #18588 → #18601
│         ├ ReinforcementTextSeaFeedbackDescriptor  → #18589 → #18602
│         └ ReinforcementTextAirFeedbackDescriptor  → #18590 → #18603
└─ GamePhaseDescriptorList[1] → TDeploiementGamePhaseDescriptor #18573 (GamePhaseType=1, DeploiementPhase)
     └ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575
          ├ CommandPointFeedbackDescriptor → #18591 → #18595
          ├ ReinforcementTextLandFeedbackDescriptor → #18592 → #18601
          ├ ReinforcementTextSeaFeedbackDescriptor  → #18593 → #18602
          └ ReinforcementTextAirFeedbackDescriptor  → #18594 → #18603

TWorldInterface #115030 (top, 0 入边)
└─ ScriptZoneManagerDescriptor → TScriptZoneManagerDescriptor #115036
     ├ CommandPointFeedbackDescriptor → #115041 → #18595
     ├ ReinforcementTextLandFeedbackDescriptor → #115042 → #18601
     ├ ReinforcementTextSeaFeedbackDescriptor  → #115043 → #18602
     └ ReinforcementTextAirFeedbackDescriptor  → #115044 → #18603
```

**#18595 的 12 字段 / 下游（全部值）**

| 字段 | 值 |
|---|---|
| UI3DLayer | TRAN[61] Zoom12bis |
| LabelReferentiel | →#18604 TLabelTransformationComposition（`RuseChronoLabelReferentiel`；Transformations=[#18612 VerticalQuantizedOrientation, #18613 PostTranslateForArea]） |
| TextTypefaceName | TRAN[62] AreaFillOpacity |
| TextTypefaceTimer | TRAN[63] MaterialBezierLine_BichromeStrided |
| ParagraphStyleName / Timer | →#18605（Alignment=1，VerticalAlignment=1） |
| TextStyleName | →#18606（35000，ColorUp=ColorBottom=(255,255,117,255)，ColorStroke=(0,0,0,128)） |
| TextStyleTimer | →#18607（40000，ColorUp=(255,255,255,0)，ColorBottom=(255,255,255,8)，ColorStroke=(0,0,0,8)） |
| TFSName | →#18608 TTextFormatScript（7 Commands） |
| VisibilityRange | TRAN[64] UI3DLayer_Wargame |
| FadeDuration | 0.5 |
| OpacityControlByFloat | TRAN[59] Material_AreaFill_Deploiement |

### 4.2 增援 Land 链（#18601；Sea #18602 / Air #18603 逐值相同）

```text
TCommandementZoneManagerDescriptor #18574
└ ReinforcementTextLandFeedbackDescriptor → TGfxDescriptorRuseChrono #18588
   └ RuseChronoLabelDescriptor → TRuseChronoLabelDescriptor #18601 (11 字段)
      ├ LabelReferentiel       → #18609 TLabelTransformationComposition (ReinforcementTextReferentiel; [#18613])
      ├ ParagraphStyleName     → #18610 TParagraphStyle (VerticalAlignment=4)
      ├ ParagraphStyleTimer    → #18610
      ├ TextStyleName          → #18611 TTextStyle (FontSize 16000, 黄, ColorStroke (0,0,0,128))
      ├ TextStyleTimer         → #18607 TTextStyle (FontSize 40000, alpha 0/8/8)
      ├ TextTypefaceName       = TRAN[62] AreaFillOpacity
      ├ TextTypefaceTimer      = TRAN[63] MaterialBezierLine_BichromeStrided
      ├ UI3DLayer              = TRAN[61] Zoom12bis
      ├ VisibilityRange        = TRAN[58] CommandZoneManagerProxy
      ├ FadeDuration           = 0.5
      └ OpacityControlByFloat  = TRAN[59] Material_AreaFill_Deploiement
```

- #18601/#18602/#18603 的 11 个字段逐值相同；它们被 #18588/#18592/#115042 等 3 个 wrapper 分别指向（Land 槽），Sea 用 #18602，Air 用 #18603。
- 增援链没有 TFSName，也没有 #18612（垂直量化朝向）。它们的 `VisibilityRange=TRAN[58]` 与 CommandPoint 的 `TRAN[64]` 不同。

### 4.3 同一部署阶段的旁证（不是本类直接引用）

TDeploiementGamePhaseDescriptor #18573（拥有 #18575）还有 `GracePeriodForTimer=20` 与 `StepList=[#18576,#18577,#18578,#18579]`（`TGracePeriodStepForDeploiementTimer`：`TimeMaxInSecond`/`GracePeriodMultiplicator` = 60/6、120/4、180/2、-1/1）。它可能是「计时」数值来源的候选，但与 4 个 label 没有直接引用边，**不能据此断定**。

## 5. EXE / RTTI 证据（只读反汇编；未启动游戏）

> `data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`（Build 131544，imagebase 0x400000）；capstone 5.0.7 + pefile + `archive/shelved/reverse_engineering/re_xrefs.pkl`。

### 5.1 类与字段注册（13 字段，含 TFSTimer）

- 类名字符串 **VA 0x19e7840**（file 0x15e6c40），唯一 xref 是 **VA 0xf334e3 的 `push 0x19e7840`**；之后 `push 0xf36450; push [0x2011cd4]; mov ecx,eax; call 0x54f140; mov [0x2056674],eax` → class descriptor 全局 **0x2056674**、工厂 **0xf36450**。
  - 更正前档 `TGfxDescriptorRuseChrono` 的写法：它把 `0xf334e3` 写成「类名 @VA」，实际 0xf334e3 是 push 指令地址；类名字符串 VA 是 **0x19e7840**。字段注册地址 0xf36db0 无误。
- 字段注册函数 **VA 0xf36db0–0xf36efd**，13 个字段（offset 为 descriptor 内偏移；括号是字段创建器调用地址）：

| offset | 字段 | NDF 声明 | 创建器 |
|---:|---|---|---:|
| 0x0c | UI3DLayer | 有 | 0x94ee00 |
| 0x10 | LabelReferentiel | 有 | 0x94ec80 |
| 0x14 | TextTypefaceName | 有 | 0x94ed80 |
| 0x18 | TextTypefaceTimer | 有 | 0x94ed80 |
| 0x1c | ParagraphStyleName | 有 | 0x94ed00 |
| 0x20 | ParagraphStyleTimer | 有 | 0x94ed00 |
| 0x24 | TextStyleName | 有 | 0x794300 |
| 0x28 | TextStyleTimer | 有 | 0x794300 |
| 0x2c | TFSName | 有 | 0xf2e150 |
| **0x30** | **TFSTimer** | **无** | 0xf2e150 |
| 0x34 | VisibilityRange | 有 | 0x72e130 |
| 0x38 | FadeDuration | 有 | 0x544860 |
| 0x3c | OpacityControlByFloat | 有 | 0x714630 |

- **TFSTimer**：字符串 VA **0x19e78d4**（file 0x15e6cd4），唯一 xref 0xf36e9c；与 TFSName 同创建器 0xf2e150 → 类型应为 `refptr<TTextFormatScript>`。NDF 375 类 / 1,996 个属性名中 **0 命中**，4 个实例 0 填充 → 严格 schema 不可写。
- RTTI（`re_rtti.txt`）：L5743–5746 `TPropertyTraits<refptr<TRuseChronoLabelDescriptor>>` 等 4 条；L5817 `TPropertyFastAndDumbReadWriteField<refptr<TRuseChronoLabelDescriptor>>`；L11095–11097 `TRuseChronoLabelDescriptor` / `TRuseChronoLabelInstance` / `TLabelFadeHelper<VTLabelInstance>`。

### 5.2 实例构造器 0xf2fb60 的字段消费（本轮新证据）

`TRuseChronoLabelInstance::ctor` **0xf2fb60**（0xf33410 分配 0x164 B 后调用）；`[instance]=vtable 0x19e77b4`（RTTI COL 0x1bfc8dc → `?AVTRuseChronoLabelInstance@Eugen@@`；构造器还写 0x19e77f0 / 0x19e7800 两个同类子对象虚表，并临时写 0x19e77ac——RTTI 为 `TLabelFadeHelper<TLabelInstance>`），用 0x7c5640 初始化 `[instance+0x48]` 处的 fade helper 字段（初值 1.0）。它把 descriptor 指针存 `[instance+0x60]`，然后：

1. **0xf2fba9–0xf2fbaf**：`push [esi+0x10]`（LabelReferentiel）、`push [esi+0xc]`（UI3DLayer）→ `call 0xe5e840`（TLabelInstance 基类构造）。
2. **Name 文本**（对象 `instance+0x64`）：0xf2fc1c–0xf2fc2f 把 `descriptor+0x1c`（ParagraphStyleName）、`+0x14`（TextTypefaceName）、`+0x24`（TextStyleName）、`+0x2c`（TFSName）推给 **0x10d5760**。
3. **Timer 文本**（对象 `instance+0xe0`）：0xf2fc91–0xf2fcaa 把 `descriptor+0x20`（ParagraphStyleTimer）、`+0x18`（TextTypefaceTimer）、`+0x28`（TextStyleTimer）、`+0x30`（TFSTimer）推给 **0x10d5760**。
4. **初始文案**：Name 用 UTF-16 `DEFAULT NAME`（VA 0x1992ef8）；Timer 用 `??:??`（VA 0x19e7834）→ Timer 段就是倒计时/时间显示（mm:ss 占位）。
5. **0xf2fd1a**：读 `descriptor+0x38`（FadeDuration）→ `0x7c6ef0(ecx=instance+0x48, 2)` → `0x7c6e50(float)`；0x7c6e50 用 `maxss 0.001`（[0x194be78]）clamp 后写 fade helper → FadeDuration 是 fade helper 参数，不是倒计时总长。
6. 之后 0xe660d0 接收一个 (0,0,0,1) 四元向量（常量 0x194be00）——未深追其用途。

> 构造器未读 `+0x34` 与 `+0x3c`，但**更新函数 0xf37650** 会读两者，见下。
>
> 0x10d5760 在 TFeedback/TDebug 档里被称为「文字设置函数」；本类是每段文本 4 个指针（ParagraphStyle、Typeface、TextStyle、TFS），TFeedback/TDebug 为 3 个（无 TFS）。这从调用形式上支持「Name/Timer 是两套独立文本，TFSName 仅配 Name，TFSTimer 配 Timer」。

**更新函数 0xf37650**（vtable 0x19e77b4 第 3 项）：

- 0x7ca390(instance+0x48 fade helper) 取 float xmm1；
- 0xf376be 读 `descriptor = [esi+0x60]` 的 `+0x3c`（OpacityControlByFloat）对象；非空时 `movss xmm0,[eax+0xc]; minss xmm0,xmm1` → xmm1 被封顶；
- `comiss xmm1, [0x194be7c]`（=1/255），≤ 则跳到 0xf377ce 跳过；
- `mov ecx,[ecx+0x34]`（VisibilityRange）→ `call 0x7fc580`；al=0 也跳过；0x7fc580 读 `[ecx+0x30]` 指针：非空时比较 `[ptr+0xc]` float 与 `[ecx+0x34]` float 返回 setae，否则返回 `[ecx+0x1c]` byte；
- 通过后 0xf37702–0xf37727 把 alpha 量化（×255.0 + 0.5 → int），0xf37782 lea ecx,[esi+0x64] / 0xf3778d call 0x10d1040（Name 文本），0xf377a1 lea ecx,[esi+0xe0] / 0xf377c9 call 0x10d1040（Timer 文本）（同组 alpha/颜色参数）。

→ 静态证实 OpacityControlByFloat 是 alpha 封顶、VisibilityRange 是可见性门控；两者解析到的具体对象/阈值未知。

### 5.3 命令点格式串

- UTF-16 `+%1#command` + LF + `%2`：**VA 0x19ba794**（file 0x15b9b94），唯一 xref **0xbc6ea8** `push 0x19ba794`。
- 相邻 VA 0x19ba800 的法文串：`Le tag de point de commandement a le champ Name qui est déjà utilisé par un autre tag de point de commandement... Nom du tag = %1`（说明 CommandPoint tag 有运行态 `Name` 概念；不是本类字段）。
- `%1` 带 `#command` → 与 #18608.Commands['command']（→ UISymbol #18615 → com_unit_big.png）对应；`%2` 是第二段文本（推测 Timer 段）。未实机验证。

## 6. 怎么用 / 怎么改

### 6.1 定位（不在单位页）

1. 按 id 打开 **TGamePhaseManagerDescriptor #18571** → `GamePhaseDescriptorList` = [#18572 CommandPhase, #18573 DeploiementPhase] → 各 `ZoneManagerDescriptor` #18574 / #18575（各 20/19 个字段）。
2. 或 **TWorldInterface #115030** → `ScriptZoneManagerDescriptor` #115036（11 字段）。
3. 每个管理器找 4 个字段：`CommandPointFeedbackDescriptor`、`ReinforcementTextLandFeedbackDescriptor`、`ReinforcementTextSeaFeedbackDescriptor`、`ReinforcementTextAirFeedbackDescriptor` → 对应 `TGfxDescriptorRuseChrono` 的 wrapper → 唯一字段 `RuseChronoLabelDescriptor` → 本类 4 个 label。
4. 本类 4 个 label 都无 `_ShortDatabaseName` / `ClassNameForDebug`，不能按名字搜；data/editor/project.json 无它们，`core/deep_clone.py` 也不含本类，**当前没有专属页面/克隆入口**。

### 6.2 想改什么 → 动哪里

| 目标 | 字段/对象 | 先 clone？ | 备注 |
|---|---|---|---|
| CommandPoint 名字字号/颜色 | #18595.TextStyleName → **#18606** 的 TTextStyle 标量 | 要单管理器先 clone 整条；改 #18606 会同时改 3 个管理器的 CommandPoint 槽 | #18606 直接入度 1，但不属于单管理器 |
| 增援名字字号/颜色 | #18601–03.TextStyleName → **#18611** | 必须 clone #18611（3 label 共用） | 16000 黄 |
| 四个 Timer 的字号/颜色 | 4 个 label.TextStyleTimer → **#18607** | 必须 clone #18607（4 label 共用） | 原厂 alpha 0/8/8 近透明 |
| 段落对齐 | ParagraphStyleName/Timer → **#18605**（CommandPoint）/ **#18610**（增援） | 共享 clone | 原厂 Name/Timer 同指 |
| 位置/朝向/变换 | LabelReferentiel → **#18604**（CommandPoint）/ **#18609**（增援）→ #18612/#18613 | clone label/composition/子变换 | 列表顺序不改 |
| CommandPoint 内嵌图标/样式 | #18595.TFSName → **#18608**.Commands → #18615 等 UISymbol / #18621 等 TTextStyle / #18624 等 texture | clone #18595（及 #18608 如需） | 仅 #18595 有 TFSName |
| 淡出速度 | label.**FadeDuration** | 单槽要 clone label | ctor 把其送给 fade helper；单位未知 |
| 可见层/范围 | label.**VisibilityRange**、**UI3DLayer** | 单槽先 clone label | TRAN token，不是数值；0xf37650→0x7fc580 做 VisibilityRange 可见性判定 |
| 字体/字形 | label.**TextTypefaceName / TextTypefaceTimer** | 单槽先 clone label | TRAN token，名字与字体不符 |
| 透明度控制 | label.**OpacityControlByFloat** | 单槽先 clone label | TRAN token；0xf37650 证是 alpha 上限（与 fade helper 取 minss） |

### 6.3 隔离（只改一个管理器的一槽）

1. clone 目标 label（新 id；手工/实验 NDF，工具不支持本类）。
2. 对其 TextStyle/ParagraphStyle/LabelReferentiel 等指针，若要改的值属于共享对象，**先 clone 该共享对象**，把 clone label 的字段重指 clone（浅 clone 仍共享 #18607 等，不能自动隔离）。
3. 找到该槽的 wrapper（**入度 1，是私有对象**）：把它的 `RuseChronoLabelDescriptor` 改指 clone label（或 clone wrapper 后改管理器的 FeedbackDescriptor 字段）。
4. 不要就地修改共享 label / #18607 / #18611 / #18610 / #18609 / #18613 / #18608。
5. 改后备份/回滚可用；建议先做 T-RUSECHRONOLABEL-01/02。

### 6.4 写入语法与严格 schema

- **ObjectReference**：`@id`（编辑器 set 语法；目标类应为 TLabelTransformationComposition / TParagraphStyle / TTextStyle / TTextFormatScript；本数据都是这些类）。
- **TRAN**：`tran:…` 或整数下标（不是 `@id`、不是字体路径/文件名）。
- **Float**：`FadeDuration` 直接写数值。
- 严格 schema 只允许 12 个声明字段。**不能**加 `TFSTimer`（NDF 无属性名）、`_ShortDatabaseName`、`ClassNameForDebug`、`Translation` 等。
- 一切改动在实验副本上做：当前工程没有本链的页面，CLONE_CLASSES 不含本类；`data/editor/project.json` 0 命中。

## 7. 坑（精简；完整 19 条见 JSON `pitfalls`）

1. **不是单位模块**：T-34 闭包 295 ∩ 4 label = 0；祖先 23 个对象无 TUnite*；没有 /unit 入口。
2. **4 个 label 不是 4 种外观**：#18601/#18602/#18603 逐值全同；#18595 在 LabelReferentiel / ParagraphStyle / TextStyleName / VisibilityRange 上不同（不只是多 TFSName）。12 个 wrapper = 3 管理器 × 4 槽的重复配置。
3. **共享陷阱**：#18607（4）、#18611（3）、#18610（6）、#18609（3）、#18613（2）、#18605（2）；#18606 直接入度 1 但经 #18595 影响 3 个管理器。改前 clone。
4. **只 clone label 不够**：它会继续指向共享 TextStyle / ParagraphStyle / composition；要 clone 下游并重指。
5. **TFSName 只在 #18595**（fill 1/4），3 个增援没有是原厂值；不要随意补 TFSName。
6. **TFSTimer 仅 EXE 注册**（offset 0x30，同创建器 0xf2e150），NDF 无属性名、0/4 填充 → 不能写。
7. **FadeDuration 是唯一数值字段（0.5）**，也是全库唯一声明它的类；不是倒计时总长。本类没有文案/本地化 key/时长数值字段。
8. **TRAN 不是对象**：UI3DLayer=61 `Zoom12bis`、TextTypefaceName=62 `AreaFillOpacity`、TextTypefaceTimer=63 `MaterialBezierLine_BichromeStrided`、VisibilityRange 64/58、OpacityControlByFloat=59，写 `tran:`/下标，不是 `@id`、不是文件路径。名字与语义不对应。
9. **不要按字面**：VisibilityRange ≠ 数值距离，UI3DLayer ≠ 缩放档，TextTypeface* ≠ 字体文件；token 解析未知。
10. **#18607 的 alpha 0/8/8 是原厂值**，不是 bug；先 clone 后再提亮 alpha 测 Timer 段。
11. **top=True 不等于 0 入边**（4 个 label 各 3 入边）；无 `_ShortDatabaseName`/`ClassNameForDebug` 不能按名搜。新增 top 对象的行为未知，隔离实验优先重指现有 wrapper。
12. **弱类型引用**：LabelReferentiel 在本数据都是 TLabelTransformationComposition（不是 TModernWarfareLabelTransformation）；TFSName 只指 TTextFormatScript；错类/空值的加载行为未测。
13. **#18613 没有 Translation**（NDF 只 `_ShortDatabaseName`）；不要照 PostTranslate 写字段。
14. **`Ruse` 不是玩法证据**：NewRuse*、FxRuseHeight/FxRuseSpacing、`..\Data\ActOfRuse\` 都只是同词字面，和本类无静态引用。
15. 本档所有视觉结论未实机（tests 全部 not_run）。

## 8. 实验规格（全部 `status: not_run`，由 lead 的统一测试通道执行）

| id | 实验 | 预期 / 判读 |
|---|---|---|
| **T-RUSECHRONOLABEL-01** | clone #18606→g_nm（洋红），clone #18607→g_tm（红色、alpha 255）；clone #18595→g_cp，`TextStyleName=@g_nm`，`TextStyleTimer=@g_tm`；clone wrapper #18582→g_w，`RuseChronoLabelDescriptor=@g_cp`，`#18574.CommandPointFeedbackDescriptor=@g_w`；进指挥/部署阶段看 CommandPoint 标签。 | Name 段洋红、Timer 段红字（第二行/倒计时）→ 两段样式分工成立；只变一段/全不变 → 记录对应或隐藏状态。 |
| **T-RUSECHRONOLABEL-02** | clone #18607→g_tm（绿色、alpha 255）；clone #18601→g_land，`TextStyleTimer=@g_tm`；clone #18588→g_w 挂回 #18574 的 Land 槽。看 Land / Sea / Air 增援文本。 | 只 Land 的 Timer 段变绿、Sea/Air 仍近透明 → 单槽隔离 + 共享 #18607 重指有效；三个都变 → 隔离失败。 |
| **T-RUSECHRONOLABEL-03** | clone #18595→g_cp，`FadeDuration` 0.5→5.0（另两份 0.0 / 0.05）；clone #18582→g_w→#18574.CommandPointFeedbackDescriptor；录屏看出现/消失淡出。 | 5.0 淡出更长、0.0 立即 → 是淡出时长；无差异 → 触发点不在该槽/需阶段切换。 |
| **T-RUSECHRONOLABEL-04** | 分别 clone #18595→g_cp 并挂到克隆 wrapper（#18582→#18574）：A) VisibilityRange 64→58；B) UI3DLayer 61→64；C) OpacityControlByFloat 59→60。逐项进指挥/部署阶段看出现/消失/层级/明暗。 | A/B 改层/可见性 → 是渲染层 token；C 改透明度 → 参与 alpha；全无差异 → 需另找控制点。 |
| **T-RUSECHRONOLABEL-05** | clone #18608→g_tfs，把它 Commands 的 command 键改指 #18616（StyleChange）或删掉；clone #18595→g_cp 并把 TFSName 指 @g_tfs；挂到克隆 wrapper/#18574。另做一条 g_cp 删 TFSName 的副本；再给增援 label clone 补 TFSName=@18608。 | 图标消失/变字面 `#command` → TFSName 是解析表；删 TFSName 后仍显示 → 可选；崩溃 → 必需。 |
| **T-RUSECHRONOLABEL-06** | clone #18611→g_rs（绿）；clone #18601→g_land，`TextStyleName=@g_rs`；clone #18588→g_w 挂 #18574 Land 槽；Sea/Air 不动。部署阶段看 3 个增援文本。 | 只 Land 的 Name 变绿 → 3 个增援 label 各自生效且可隔离；三者都变 → 共享没隔离/仍用 #18611。 |
| **T-RUSECHRONOLABEL-07** | clone #18595→g_cp，clone #18604→g_ref，`g_ref.Transformations` 删 #18612（只留 #18613）；`g_cp.LabelReferentiel=@g_ref`；clone #18582→g_w 挂回。比较 CommandPoint 标签朝向。 | 去掉 #18612 后朝向/水平化变化 → 是垂直量化朝向；无变化 → 未生效或该槽不显示。 |
| **T-RUSECHRONOLABEL-08** | clone #18595→g_cp；A) `TextTypefaceName` 62→TRAN[194] ToVector（Debug 的 Typeface token）；B) 另一份 `TextTypefaceTimer` 63→TRAN[204] Scene_2D_Interface（Feedback 的 TextTypeface token）；挂克隆 wrapper 到 #18574。看字体/字形是否变化。 | 字体改变 → token 真选字形；无变化 → token 只在某 typeface 表有意义或未被消费；记录崩溃。 |
| **T-RUSECHRONOLABEL-09** | 只读观察：在遭遇战部署/指挥阶段截图 CommandPoint 与 3 个增援槽的原始 3D 标签；记录实际文本、出现/消失时机、是否两行、是否有倒计时，三增援是否不同。 | 把 Name/Timer 字段对到屏幕上的实际两段文字，确认增援三槽是否都显示。 |

## 9. 不确定项（完整 17 条见 JSON `open_questions`）

1. **`Ruse` / `Chrono` 的准确含义**：EXE 的同词串（NewRuse*、FxRuse*、ActOfRuse 目录）与本类无静态关系；不能下结论说它是「诡计」玩法系统。按接线只服务 CommandPoint 与增援计时文本。
2. **Name/Timer 是否总两行/何时替换**：构造器已证是两套独立文本（instance+0x64 / +0xe0；初始 `DEFAULT NAME` / `??:??`），但何时/被什么真实文案替换、是否总两行、`%1`/`%2` 与 TextStyleName/Timer 的对应未实机。
3. **实际文本**：CommandPoint 到底显示什么、增援 Land/Sea/Air 各显示什么？本类无本地化 key，引擎运行态填入。
4. **计时数值来源**：本类无时长；同阶段的 #18573 `GracePeriodForTimer=20` + 4 个 `TGracePeriodStepForDeploiementTimer` 是候选但无静态边。
5. **#18607 alpha 0/8/8 的用途**：默认隐藏 Timer？运行时按状态改 alpha？字体 40000 是否有闪烁/描边？需 T-RUSECHRONOLABEL-01/09。
6. **FadeDuration 单位与触发**：ctor 已证进 fade helper（clamp ≥0.001）；秒/帧、淡出/淡入/切换、与 OpacityControlByFloat 的配合未实机。
7. **OpacityControlByFloat 的机制**：更新函数 0xf37650 已证它指向对象 +0xc 的 float 会被与 fade helper 的 alpha 取 minss（alpha 上限）、≤1/255 即跳过；仍未知该 TRAN token 解析成哪个对象、float 数值/来源及名字含义。
8. **VisibilityRange 的 64 vs 58 差别**：更新函数 0xf37650 读 `[descriptor+0x34]` 对象并 call 0x7fc580 做可见性判定（读 +0x30 指针的 +0xc float 与 +0x34 float 比较，或读 +0x1c byte）；仍未知两者解析到对象的阈值/语义差别与为何两处用不同 token。
9. **UI3DLayer=TRAN[61] 的语义**：与 9 个其它 3D 标签共用；层、缩放档还是其它？可用值有哪些？
10. **TextTypeface 两个 token 的名字与字体不对应**：62 = AreaFillOpacity、63 = MaterialBezierLine_BichromeStrided；全库仅本类用、如何解析成字体/字形未知。
11. **TFSName 的解析范围**：ctor 已证它进 Name 文本四元组；#18608 的键何时被选中（文本 #tag？DLC/阵营自动？）未知；Timer 对位的是 TFSTimer。
12. **TFSTimer**：EXE 注册但 NDF 无声明、原厂 0 填充；ctor 已把它作为 Timer 文本四元组第 4 项（应为 TTextFormatScript）。为何不导出/是否运行态赋值/能否写入未知。
13. **三个增援 label 为什么逐值全同**：Land/Sea/Air 的区别是否仅靠管理器字段/位置（ReinforcementText*Offset=5000、Path 字段）？
14. **#18604 vs #18609 变换差异**（#18604 有 #18612 垂直量化朝向 + #18613；#18609 只有 #18613）的视觉后果；#18613 在 NDF 只有 `_ShortDatabaseName`，native 是否零位移/另有 area 逻辑？
15. **top=True（TOPO）的准确含义**：能全局枚举/直接加载？clone 新 label 加入 TOPO 是否会自动创建标签，还是必须经 wrapper 引用？
16. **错误引用/缺字段**：错类、置空、删 TFSName/LabelReferentiel 时引擎是跳过、日志、崩溃还是回退？全部未测。
17. **3 管理器是否都会显示同一 label**：CommandPhase / DeployPhase / Script zone 是否都显示，还是只有某些模式可见？未实机。

## 10. 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案字段规格）与 §3（子 Agent 只读规则）
- [schema_reference.json](../../../data/reports/schema_reference.json) L6028–6191（TRuseChronoLabelDescriptor：objects 4、12 props、fill、samples、auto meaning）
- [class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) L10012（4 对象 / 12 属性 / occurrences）
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L439（TRuseChronoLabelDescriptor 4/12）、L389（TGfxDescriptorRuseChrono 12/1）
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) L54–80（类型与引用显示）、L33（TRAN 16,219 条）
- [UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) L90–91、L452（`tran:` / `@id` 值语法）
- [TGfxDescriptorRuseChrono.md](TGfxDescriptorRuseChrono.md) + [JSON](../../../data/modules/deep/TGfxDescriptorRuseChrono.json)（batch21：12 wrapper→4 label、3 管理器、EXE 13 字段/TFSTimer、上下游）
- [TTextStyle.md](TTextStyle.md)（#18606/#18607/#18611 全字段值与 28 条入边；2D/3D 字号量级）
- [TParagraphStyle.md](TParagraphStyle.md)（#18605/#18610 的 Alignment/VerticalAlignment 与入边）
- [TLabelTransformationComposition.md](TLabelTransformationComposition.md)（#18604/#18609、#18612/#18613、apply 顺序、TLabelInstance ctor 0xe5e840）
- [TTFSCommand_UISymbol.md](TTFSCommand_UISymbol.md)（#18608 的 7 个 Commands、UISymbol/Texture、CommandPoint 格式串）
- [TFeedbackLabelDescriptor.md](TFeedbackLabelDescriptor.md)、[TDebugLabelDescriptor.md](TDebugLabelDescriptor.md)（3D 标签邻居：UI3DLayer=61、TextStyle、LabelReferentiel、TLabelInstance / 0x10d5760 证据）
- [DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md)（「3D 浮动标签 … TRuseChronoLabelDescriptor(4) … 数据驱动，… 计时器」）
- WGRD-Mod-Toolkit `parameters/visuals.md`（grep RuseChronoLabelDescriptor / TextStyle / UI3DLayer / LabelReferentiel 0 命中）
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L5743–5746、L5817、L11095–11097；[re_xrefs.pkl](../../../archive/shelved/reverse_engineering/re_xrefs.pkl)；`data/orig/WarGame3.exe.orig`（只读 pefile/capstone）
- [03-visual.md](../03-visual.md)、[00-overview.md](../00-overview.md)：grep `Ruse` / `RuseChrono` / `ChronoLabel` 0 命中（旧浅层文档未覆盖本类）
- Web 搜索 2026-12-22：`"TRuseChronoLabelDescriptor"`、`"RuseChronoLabelDescriptor"`、`"TextTypefaceName" "TextStyleTimer" Wargame Red Dragon` 等无类/字段级命中
- Steam 指南 "Text Format Script: How I Learned to Stop Wargaming and Love the Tag"（Vaakalintu，https://steamcommunity.com/sharedfiles/filedetails/?id=355698402）——前档 TTextStyle 记有 `#style`/`#code` 标签语法的搜索摘要；本轮 web_fetch 连接超时，未核全文
