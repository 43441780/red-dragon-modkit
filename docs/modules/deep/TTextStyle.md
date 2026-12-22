# TTextStyle · 文本样式（字号 / 上下字色 / 描边 / 小字号）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-textstyle` · 状态 **needs_test** · 置信度 **确定**（结构/数量/取值均为本轮只读重算；运行时细节是推断，见 §9）
> 机器可读版：[`data/modules/deep/TTextStyle.json`](../../../data/modules/deep/TTextStyle.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 602,046 次属性使用）+ `data/reports/schema_reference.json` + 只读 EXE/RTTI。**未启动游戏、未改 NDF。**

## 0. 一句话

**TTextStyle 是 18 个共享的「文字外观」叶子记录**：只有 6 个标量——`FontSize`、`ColorUp`、`ColorBottom`、`ColorStroke`、`Stroke`、`AllowSmallFont`。它不存文字、字体族、对齐、位置或时长；被 7 个 UI/标签类的 19 个对象通过 **28 条入边**消费。**全部在 UI 全局链上，不在任何单位链上（T-34 与全部 2,204 个地面单位都不可达）。**

| 问题 | 结论 |
|---|---|
| 它是什么 | 文本外观的纯参数记录（字号、两色、描边色/开关、小字号开关）；字体族/对齐/文案/位置在别处 |
| 实例 / 属性 | **18 个对象**；6 个声明属性（Float32×1 + Color32×3 + Bool×2）；**79 次属性使用** |
| 谁引用它 | **28 条入边 / 19 个直接引用对象 / 7 个类**（见 §3.1）；与 `schema_reference` 的 used 合计一致 |
| 它引用谁 | **无**（0 条 ObjectReference 出边；18 个都是叶子） |
| 18 个怎么分 | RuseChrono+TFS **5**；Debug **2**；City/Mountain **3**；Feedback **5**；Cursor **3** |
| 共享 | **5 个共享**：#18607×4、#18611×3、#113487×3、#115071×3、#115070×2；其余 13 个单用 |
| 名字 / 顶层 | **0/18** 有 `_ShortDatabaseName`；**0/18** 有 `ClassNameForDebug`；**0/18** 是 top-level |
| 单位可达 | 反向并集 **66 个对象**（含 28 个 top-level 根），没有任何 `TUnite*`；T-34 的 295 个对象闭包交集 **0** |
| 最大坑 | ① 不是字体/对齐；② 无名字、非顶层；③ 5 个共享；④ FontSize 两套量级；⑤ 填了 ColorStroke 未必开 Stroke；⑥ EXE 多出的 4 个字段 NDF 不能写 |

## 1. 全量数据画像

### 1.1 类声明

- `TTextStyle` 类索引 **72**；18 个实例；0 个 `ClassNameForDebug`；0 个 `_ShortDatabaseName`；0 个 top-level。
- 6 个声明属性（括号内为 `n.properties` 的 id）：

| # | 属性（prop id） | 类型 | 填充 | 一句话 |
|---:|---|---|---:|---|
| 1 | `FontSize` (411) | Float32 | **18/18** | 字号；分 14–24 与 16000–40000 两档 |
| 2 | `ColorUp` (412) | Color32 | 17/18 | 推测文字渐变的上端色 |
| 3 | `ColorBottom` (413) | Color32 | 17/18 | 推测文字渐变的下端色 |
| 4 | `ColorStroke` (414) | Color32 | 17/18 | 描边颜色；全为纯黑、三种 alpha |
| 5 | `Stroke` (1479) | Bool | **6/18** | 是否描边；只出现 `True` |
| 6 | `AllowSmallFont` (1505) | Bool | **4/18** | 推测允许小字号/自动缩字；只出现 `True` |

- 与 `data/reports/schema_reference.json` 的 `objects=18` 及 6 个 prop 行的 `used/fill` 完全一致（18、17、17、17、6、4），也与 `data/schema/unit_schema/class_schema_all.json` L11633–11674 一致。
- 对象里的实际属性顺序通常是 `FontSize → ColorUp → ColorBottom → ColorStroke → (Stroke →)(AllowSmallFont)`。
- 全类**没有** `_ShortDatabaseName`、`ClassNameForDebug`、`LocalisationHash`、任何 TRAN、任何 ObjectReference：它只被别人的指针指着，自己不指向任何对象。

### 1.2 18 个实例与属性数

```
#18606  #18607  #18611  #18621  #18623
#113481  #113487  #113597  #113601  #113606
#113609  #113612  #113614  #113616  #113618
#115070  #115071  #115072
```

| 属性数 | 个数 | 对象 |
|---:|---:|---|
| 4（FontSize+3 色） | 9 | #18606、#18607、#18611、#18621、#18623、#113481、#113487、#113597、#113616 |
| 5（+Stroke 或 +AllowSmallFont） | 7 | #113601、#113606、#113612、#113614、#113618、#115070、#115071 |
| 6（全字段） | 1 | #113609 |
| 2（只有 FontSize+AllowSmallFont） | 1 | #115072 |

- 合计 9×4 + 7×5 + 6 + 2 = **79 次属性使用**；0 个 top-level、0 个有名字。
- id 分三簇：**#18606–#18623**（5 个，RuseChrono/TFS 块）、**#113481–#113618**（10 个，标签块：Debug/City/Mountain/Feedback）、**#115070–#115072**（3 个，准星块）。
- 18 个对象彼此之间没有引用关系；它们都是叶子，只被消费方的指针引用。

### 1.3 五个用途族（概览）

| 族 | 样式（id：关键值） | 直接消费者 | 界面角色（由消费方字段/所有者推断） |
|---|---|---|---|
| RuseChrono + TFS | #18606（35000 黄）、#18607（40000 近透明）、#18611（16000 黄）、#18621（35000 黄）、#18623（35000 灰→蓝） | 4×`TRuseChronoLabelDescriptor`（TextStyleName/TextStyleTimer）+ 2×`TTFSCommand_StyleChange`（唯一 `TTextFormatScript #18608` 的行内样式） | command point 与陆/海/空增援的计时标签文字 + 行内富文本样式切换 |
| Debug 浮字 | #113481（19 黑）、#113487（19 蓝） | 4×`TDebugLabelDescriptor`（TextStyle） | AdjustedArtilleryShot / Critic / DebugIA / Stun 调试浮字 |
| City / Mountain | #113597（16 白）、#113601（20 灰渐变+描边）、#113606（16 青灰→灰+描边） | `TCityLabelDescriptor`×2、`TMountainLabelDescriptor`×1 | 战略地图城市名（两种描述符）/山脉名 |
| Feedback 浮字 | #113609（14 灰）、#113612（18 蓝→青）、#113614（18 灰渐变）、#113616（18 白）、#113618（16 灰渐变） | 5×`TFeedbackLabelDescriptor`（TextStyle） | `TFeedbackTextManager #115033` 的 `FeedbackDescriptors[0..4]` 五条反馈浮字 |
| 战术准星 | #115070（24 黄）、#115071（24 蓝）、#115072（24，只有 FontSize+AllowSmallFont） | `TUITacticalShootingCursorResource #115047` 的 6 个 `TextStyle_*` | 战术射击准星 6 个状态的文字 |

### 1.4 18 个实例全表

`—` = 字段缺失（稀疏实例，不是 0/False）。颜色原样按 Color32 4 字节写出（本档按 RGBA 读，未反编译验证）。

| id | 族 | FontSize | ColorUp | ColorBottom | ColorStroke | Stroke | AllowSmallFont | 入边（引用者 #id . 字段） |
|---|---:|---:|---|---|---|---|---|---|---|
| #18606 | RuseChrono | 35000 | (255,255,117,255) | (255,255,117,255) | (0,0,0,128) | — | — | TRuseChronoLabelDescriptor #18595.TextStyleName |
| #18607 | RuseChrono | 40000 | (255,255,255,0) | (255,255,255,8) | (0,0,0,8) | — | — | TRuseChronoLabelDescriptor #18595/#18601/#18602/#18603.TextStyleTimer（4 边） |
| #18611 | RuseChrono | 16000 | (255,255,117,255) | (255,255,117,255) | (0,0,0,128) | — | — | TRuseChronoLabelDescriptor #18601/#18602/#18603.TextStyleName（3 边） |
| #18621 | TFS | 35000 | (255,255,117,255) | (255,255,117,255) | (0,0,0,255) | — | — | TTFSCommand_StyleChange #18614.Style |
| #18623 | TFS | 35000 | (128,128,128,255) | (128,128,255,255) | (0,0,0,255) | — | — | TTFSCommand_StyleChange #18616.Style |
| #113481 | Debug | 19 | (0,0,0,255) | (0,0,0,255) | (0,0,0,255) | — | — | TDebugLabelDescriptor #113480.TextStyle |
| #113487 | Debug | 19 | (0,0,255,255) | (0,0,255,255) | (0,0,0,255) | — | — | TDebugLabelDescriptor #113486/#113496/#113500.TextStyle（3 边） |
| #113597 | City | 16 | (255,255,255,255) | (255,255,255,255) | (0,0,0,255) | — | — | TCityLabelDescriptor #113594.TextStyle |
| #113601 | City | 20 | (240,240,240,255) | (120,120,120,255) | (0,0,0,255) | True | — | TCityLabelDescriptor #113600.TextStyle |
| #113606 | Mountain | 16 | (170,200,200,255) | (128,128,128,255) | (0,0,0,255) | True | — | TMountainLabelDescriptor #113604.TextStyle |
| #113609 | Feedback | 14 | (128,128,128,255) | (128,128,128,255) | (0,0,0,255) | True | True | TFeedbackLabelDescriptor #113608.TextStyle |
| #113612 | Feedback | 18 | (0,128,255,255) | (0,255,255,255) | (0,0,0,255) | True | — | TFeedbackLabelDescriptor #113611.TextStyle |
| #113614 | Feedback | 18 | (96,96,96,255) | (160,160,160,255) | (0,0,0,128) | True | — | TFeedbackLabelDescriptor #113613.TextStyle |
| #113616 | Feedback | 18 | (255,255,255,255) | (255,255,255,255) | (0,0,0,255) | — | — | TFeedbackLabelDescriptor #113615.TextStyle |
| #113618 | Feedback | 16 | (96,96,96,255) | (160,160,160,255) | (0,0,0,128) | True | — | TFeedbackLabelDescriptor #113617.TextStyle |
| #115070 | Cursor | 24 | (255,255,117,255) | (255,255,117,255) | (0,0,0,255) | — | True | TUITacticalShootingCursorResource #115047.TextStyle_WithinRange / .TextStyle_Bonus（2 边） |
| #115071 | Cursor | 24 | (0,0,255,255) | (0,0,255,255) | (0,0,0,255) | — | True | TUITacticalShootingCursorResource #115047.TextStyle_OutOfRange / .TextStyle_Unseen / .TextStyle_Invalid（3 边） |
| #115072 | Cursor | 24 | — | — | — | — | True | TUITacticalShootingCursorResource #115047.TextStyle_Blocked |

### 1.5 数值分布

- **FontSize**（9 种）：14×1（#113609）；16×3（#113597/#113606/#113618）；18×3（#113612/#113614/#113616）；19×2（#113481/#113487）；20×1（#113601）；24×3（#115070–#115072）；16000×1（#18611）；35000×3（#18606/#18621/#18623）；40000×1（#18607）。
- **ColorUp**（10 种 / 17 值）：黄 (255,255,117,255)×4；白 (255,255,255,255)×2；蓝 (0,0,255,255)×2；中灰 (128,128,128,255)×2；深灰 (96,96,96,255)×2；另 (255,255,255,0)、(0,0,0,255)、(240,240,240,255)、(170,200,200,255)、(0,128,255,255) 各 1。
- **ColorBottom**（10 种 / 17 值）：黄 (255,255,117,255)×4；白 (255,255,255,255)×2；蓝 (0,0,255,255)×2；灰 (128,128,128,255)×2；灰 (160,160,160,255)×2；另 (255,255,255,8)、(128,128,255,255)、(0,0,0,255)、(120,120,120,255)、(0,255,255,255) 各 1。
- **ColorStroke**（3 种 / 17 值）：(0,0,0,255)×12；(0,0,0,128)×4（#18606/#18611/#113614/#113618）；(0,0,0,8)×1（#18607）。#115072 没有该字段。
- **Stroke**：只有 `True`×6（#113601、#113606、#113609、#113612、#113614、#113618）；其余 12 个字段缺失。
- **AllowSmallFont**：只有 `True`×4（#113609、#115070、#115071、#115072）。
- **上下双色不同**的 6 个：#18623（中灰→浅蓝）、#113601（240→120 灰）、#113606（青灰→128 灰）、#113612（蓝→青）、#113614、#113618（96→160 灰）。其余 11 个有色的实例 ColorUp = ColorBottom（纯色）。
- **特别值**：#18607 的 ColorUp A=0、ColorBottom A=8、ColorStroke A=8——整类唯一近乎全透明的样式；#115072 只有 FontSize 24 + AllowSmallFont 两个属性。

## 2. 声明属性逐项

> 类型以 schema 为准：`Float32`、`Color32`、`Bool`。Color32 是 4 字节；下文以 `(R,G,B,A)` 呈现，**通道顺序未反编译确认**。

### 2.1 `FontSize`（Float32；18/18）

- **含义**：字号。唯一满填充字段。两个量级：2D 界面/标签 14–24，`TRuseChronoLabelDescriptor` 与 TFS 的 3D 计时标签 16000 / 35000 / 40000。
- **典型值**：见 §1.5。35000 出现在 #18606/#18621/#18623，40000 只在 #18607（计时样式），16000 只在 #18611（三种增援标签的 name 样式）。
- **为什么两套量级**：同一 `TTextFormatScript #18608` 的 UISymbol 包围盒也用 0..40000 的坐标（`BBMin=(0,-40000,0)`/`BBMax=(40000,0,0)`），说明这些大数大概不是笔误，可能是 3D 标签专用的内部单位；与 2D 的 14–24 不能直接比较。**具体像素换算未测**（T-TEXTSTYLE-02）。
- **改法/坑**：直接改 Float32。先小步（20→24、24→48）确认是否线性；不要 1:1 把 35000 当 35 或 24 当 24000。

### 2.2 `ColorBottom`（Color32；17/18）

- **含义**：字色之一，直译「底部颜色」。和 ColorUp 成对，**推测**是竖向文字渐变的下端色（也可能是状态色；未证）。17 个有值，只 #115072 缺。
- **典型**：§1.5。多数与 ColorUp 同值（纯色）；6 个不同（见 §1.5）。
- **改法/坑**：与 ColorUp 一起改；只改一个会成渐变。要纯色就同值。Alpha 控制透明：#18607 的 A=8；缺省的 #115072 回落值未知，别假设黑/透明。

### 2.3 `ColorStroke`（Color32；17/18）

- **含义**：描边颜色（直译），推测仅在同对象 `Stroke=True` 时参与绘制。17 个全部是纯黑 `(0,0,0,a)`：A=255×12、128×4、8×1。
- **典型**：§1.5。
- **改法/坑**：11 个对象填了 `ColorStroke` 但没填 `Stroke`——只改 `ColorStroke` 可能看不到任何效果。要试就先加 `Stroke=True` 再设鲜艳描边（T-TEXTSTYLE-03）。黑描边在暗底不好判断效果。

### 2.4 `ColorUp`（Color32；17/18）

- **含义**：字色之一，直译「上方颜色」。和 ColorBottom 成对，**推测**是竖向文字渐变的上端色（也可能是抬起/正常状态色；未证）。17 个有值，只 #115072 缺。
- **典型**：§1.5。
- **改法/坑**：确认哪端是屏幕上方要做 T-TEXTSTYLE-01（红/蓝二分）。`#18607` 的 ColorUp A=0 会让上半段透明；六个上下异色见 §1.5。

### 2.5 `Stroke`（Bool；6/18）

- **含义**：是否给文字描边。数据只出现 `True`，没有 `False`；未填的 12 个是稀疏省略（推测等价 False，未证）。
- **为 True 的 6 个**：#113601、#113606（City/Mountain 的第二个样式）；#113609、#113612、#113614、#113618（Feedback[0,1,2,4]）。#113616（Feedback[3]）与全部 Debug/Cursor/RuseChrono/TFS 样式都没有。
- **改法/坑**：要开描边需同时有 `ColorStroke`（它们本来就有）；删除/设 False 应该关掉。描边宽度、偏移无字段可调（可能硬编码在引擎）。

### 2.6 `AllowSmallFont`（Bool；4/18）

- **含义**：按名直译「允许小字号」。推测文本放不下/空间小时允许引擎自动用更小字号或小号字体回退——未测，也可能是别的引擎开关。
- **为 True 的 4 个**：#113609（Feedback[0]，FontSize 14）与 #115070/#115071/#115072（三个准星样式，FontSize 24）。其余 14 个缺字段。
- **改法/坑**：不是字体名也不是字号。需要在超长文本/小容器/低缩放场景才可能看到差别（T-TEXTSTYLE-04）；对普通标签随手改它大概没效果。

## 3. 引用、共享、可达性

### 3.1 入边（28 条，7 类，19 个直接引用者）

全库 126,019 个对象的全部属性值（递归含 List/MapList/Map）扫描：**指向 TTextStyle 的 ObjectReference 恰好 28 条**，来自 19 个对象、7 个类；与 `schema_reference` 的 used 合计 4+4+6+5+4+2+2+1=28 一致。

| 引用者类 | 对象 / 字段 → 样式 | 条数 | 目标明细 |
|---|---|---:|---|
| `TRuseChronoLabelDescriptor` | #18595.TextStyleName→#18606；#18595.TextStyleTimer→#18607；#18601/#18602/#18603.TextStyleName→#18611；#18601/#18602/#18603.TextStyleTimer→#18607 | **8** | #18606(1)、#18607(4)、#18611(3) |
| `TUITacticalShootingCursorResource` | #115047：TextStyle_WithinRange、TextStyle_Bonus→#115070；TextStyle_OutOfRange、TextStyle_Unseen、TextStyle_Invalid→#115071；TextStyle_Blocked→#115072 | **6** | #115070(2)、#115071(3)、#115072(1) |
| `TFeedbackLabelDescriptor` | #113608.TextStyle→#113609；#113611→#113612；#113613→#113614；#113615→#113616；#113617→#113618 | **5** | 5 个各 1 |
| `TDebugLabelDescriptor` | #113480.TextStyle→#113481；#113486→#113487；#113496→#113487；#113500→#113487 | **4** | #113481(1)、#113487(3) |
| `TTFSCommand_StyleChange` | #18614.Style→#18621；#18616.Style→#18623 | **2** | 各 1 |
| `TCityLabelDescriptor` | #113594.TextStyle→#113597；#113600.TextStyle→#113601 | **2** | 各 1 |
| `TMountainLabelDescriptor` | #113604.TextStyle→#113606 | **1** | 1 |

- 入度直方图：**1×13、2×1、3×3、4×1**。
- 共享的 5 个：**#18607（4 边）**、**#18611（3 边）**、**#113487（3 边）**、**#115071（3 边）**、**#115070（2 边）**。其余 13 个入度 1。
- 没有别的类/字段引用本类。**0 条出边**（18 个对象都是叶子，前向闭包=自身）。

### 3.2 出边

**无。** 6 个声明属性全是标量；没有 ObjectReference、TRAN、TableString 或 List。它不引用任何对象。

### 3.3 消费链：谁最终显示这些样式

#### 3.3.1 RuseChrono 计时标签 + TTextFormatScript（5 个样式）

```
TGamePhaseManagerDescriptor #18571 (top-level)
├ TWargameGamePhaseDescriptor #18572 → TCommandementZoneManagerDescriptor #18574
│   ├ CommandPointFeedbackDescriptor → TGfxDescriptorRuseChrono #18582 → TRuseChronoLabelDescriptor #18595
│   └ ReinforcementText{Land,Sea,Air}FeedbackDescriptor → #18588 / #18589 / #18590 → #18601 / #18602 / #18603
└ TDeploiementGamePhaseDescriptor #18573 → TDeploiementZoneManagerDescriptor #18575
    ├ CommandPointFeedbackDescriptor → TGfxDescriptorRuseChrono #18591 → #18595
    └ ReinforcementText{Land,Sea,Air}FeedbackDescriptor → #18592 / #18593 / #18594 → #18601 / #18602 / #18603
TWorldInterface #115030 → TScriptZoneManagerDescriptor #115036
    ├ CommandPointFeedbackDescriptor → TGfxDescriptorRuseChrono #115041 → #18595
    └ ReinforcementText{Land,Sea,Air}FeedbackDescriptor → #115042 / #115043 / #115044 → #18601 / #18602 / #18603
```

- 4 个顶层 `TRuseChronoLabelDescriptor`（#18595、#18601、#18602、#18603）各被 3 个父属性引用（3 个区域管理器 × 1），合计 12 个 `TGfxDescriptorRuseChrono`（全库就 12 个，都只有 1 个字段 `RuseChronoLabelDescriptor`）。父类：TCommandementZoneManagerDescriptor（#18574）、TDeploiementZoneManagerDescriptor（#18575）、TScriptZoneManagerDescriptor（#115036）。
- **#18595 = CommandPoint 反馈**（三个管理器各自的 CommandPointFeedbackDescriptor）：`TextStyleName→#18606`，`TextStyleTimer→#18607`，`TFSName→#18608`，`VisibilityRange=TRAN[64] UI3DLayer_Wargame`，`FadeDuration=0.5`。
- **#18601/#18602/#18603 = 陆/海/空增援文本**（各自的 ReinforcementTextLand/Sea/AirFeedbackDescriptor）：三者的 `TextStyleName→#18611`、`TextStyleTimer→#18607`；**没有 TFSName**；`VisibilityRange=TRAN[58] CommandZoneManagerProxy`，`FadeDuration=0.5`。
- 字体族另给：`TextTypefaceName` / `TextTypefaceTimer` 都是 TRAN（如 #18595 的 TRAN[62] AreaFillOpacity / TRAN[63] MaterialBezierLine_BichromeStrided）；段落样式是 TParagraphStyle #18605 / #18610。计时/位置是 `LabelReferentiel` 等字段。**这些都不在 TTextStyle 里。**

`TTextFormatScript #18608`（全库唯一，只有 1 个 `Commands` MapList，7 个键）完整内容：

| 键 | 命令 | 目标 |
|---|---|---|
| `default` | `TTFSCommand_StyleChange #18614` | `.Style → TTextStyle #18621`（35000 黄） |
| `command` | `TTFSCommand_UISymbol #18615` | Texture #18622（`Area/com_unit_big.png`）、BBMin(0,-20000,0)、BBMax(40000,0,0)、UseTextColor=True |
| `DLC2_NOBODY` | `TTFSCommand_StyleChange #18616` | `.Style → TTextStyle #18623`（35000 灰→蓝） |
| `DLC2_NATO` | `TTFSCommand_UISymbol #18617` | Texture #18624 |
| `DLC2_PACT` | `TTFSCommand_UISymbol #18618` | Texture #18625 |
| `DLC2_NATO_OPFOR` | `TTFSCommand_UISymbol #18619` | Texture #18626 |
| `DLC2_PACT_OPFOR` | `TTFSCommand_UISymbol #18620` | Texture #18627 |

- #18608 只被 #18595.TFSName 引用；#18614/#18616 只通过它被引用。`TTFSCommand_UISymbol` 用 `Texture`→TUIResourceTexture（Area + 4 张 Zone_* 图），BB 也是 0..40000。
- 社区 Steam 指南（Vaakalintu 的 "Text Format Script…"）的搜索摘要显示游戏内文本支持 `#code{…}` / `#style1{…}` / `#styleyellow{…}` 等行内标签，与本 TFS 的「按键→StyleChange/UISymbol」结构吻合；**只拿到搜索摘要，页面两次抓取超时，未读全文**。

#### 3.3.2 Debug 浮字（2 个样式）

`TWorldConstantes #115029`（top-level 0 入边）的 4 个 GfxText* 字段各→一个顶层 `TGfxDescriptorDebugLabel`→`TDebugLabelDescriptor`→`TextStyle`：

| TWorldConstantes 字段 | TGfxDescriptorDebugLabel（_ShortDatabaseName） | TDebugLabelDescriptor | TTextStyle |
|---|---|---|---|
| GfxTextAdjustedArtilleryShot | #113479（`GfxDescriptorAdjustedArtilleryShotLabel`） | #113480 | #113481（19，黑） |
| GfxTextCritic | #113485（`GfxDescriptorCriticLabel`） | #113486 | #113487（19，蓝） |
| GfxTextDebugIA | #113495（`GfxDescriptorDebugLabel`） | #113496 | #113487 |
| GfxTextStun | #113499（`GfxDescriptorStunLabel`） | #113500 | #113487 |

- 4 个 `TDebugLabelDescriptor` 各 10 属性：UI3DLayer=TRAN[61] Zoom12bis、TextureDrawer=TRAN[193]、Typeface=TRAN[194] ToVector、ParagraphStyle #113482、TextureBG #113483/#113488/#113497/#113501、DefaultColor=(128,128,128,128)、DefaultLineColor=(255,255,255,255)、Margins=(5,3) 等 + `TextStyle`。
- 4 个 `TGfxDescriptorDebugLabel` 都是 top-level，`GFxInstanceDirectRenderHandler` 都→#18548；VisibilityRange：AdjustedArtilleryShot/Debug=TRAN[4]，Critic/Stun=TRAN[195]。
- **#113487 被 Critic、DebugIA、Stun 三处共用**（3 边）；#113481 仅 AdjustedArtilleryShot。

#### 3.3.3 City / Mountain 标签（3 个样式，都是顶层描述符、0 入边）

| 顶层描述符 | 关键同伴字段 | TextStyle |
|---|---|---|
| `TCityLabelDescriptor #113594` | TextTypeface=TRAN[199] TIR_Missile；ParagraphStyle→#113598；LabelReferentiel→#113590（`CityLabelReferentiel`）；Camera=TRAN[3] DefaultWorld；FadeTime=0.5；MaxDistance=340000.0 | **#113597**（16 白，无 Stroke） |
| `TCityLabelDescriptor #113600` | TextTypeface=TRAN[202] FX_Tir_bombe；ParagraphStyle→#113598；LabelReferentiel→#113590；Camera=TRAN[3]；FadeTime=0.5；MaxDistance=**2147483648.0** | **#113601**（20，240→120 灰，Stroke=True） |
| `TMountainLabelDescriptor #113604` | TextTypeface=TRAN[202]；ParagraphStyle→#113598；LabelReferentiel→#113602（`MountainLabelReferentiel`）；Camera=TRAN[3]；FadeTime=0.5；MinDistance=6000.0；MaxDistance=270000.0；SymbolSize=(15,13,0)；SymbolBorderSize=1.0；UICadreDrawer→#113605 | **#113606**（16，170/200/200→128 灰，Stroke=True） |

- 3 个描述符都是 **top-level、入边 0**（`LabelManager #113595` / `LabelDrawer #113596` 是共用对象）——引擎应是通过类枚举/某规则找到它们。两个城市描述符都用同一个 `CityLabelReferentiel #113590`，哪个对应哪类城市或距离档未知（T-TEXTSTYLE-08）。

#### 3.3.4 Feedback 浮字（5 个样式）

`TWorldInterface #115030.FeedbackTextManager → TFeedbackTextManager #115033.FeedbackDescriptors[0..4]`，5 个 `TFeedbackLabelDescriptor` 各 `TextStyle` 一个样式；共同 `UI3DLayer=TRAN[61] Zoom12bis`、`TextTypeface=TRAN[204] Scene_2D_Interface`、`LabelReferentiel→TModernWarfareLabelTransformation #113607`：

| idx | TFeedbackLabelDescriptor | TextStyle | 其余字段（原值） |
|---:|---|---|---|
| 0 | #113608 | #113609（14 灰，Stroke，AllowSmallFont） | TotalTime 5.0、FadeOutTime 1.5、InitialOffset 10.0、FinalOffset 200.0、UseInputColor=True、ParagraphStyle #113610 |
| 1 | #113611 | #113612（18 蓝→青，Stroke） | TotalTime 3.0、FadeOutTime 1.5、InitialOffset 10.0、FinalOffset 50.0、ParagraphStyle #113598 |
| 2 | #113613 | #113614（18 96→160 灰，Stroke，Stroke α128） | TotalTime 2.5、FinalOffset 100.0、UseInputColor=True、ParagraphStyle #113598 |
| 3 | #113615 | #113616（18 白，无 Stroke） | TotalTime 3.5、FadeInTime 0.5、FadeOutTime 1.0、FinalOffset 80.0、ParagraphStyle #113598 |
| 4 | #113617 | #113618（16 96→160 灰，Stroke，Stroke α128） | TotalTime 2.5、FinalOffset 100.0、UseInputColor=True、ParagraphStyle #113598 |

- 5 个描述符没有名字/本地化 hash；各自显示哪条反馈文案只能改色对照（T-TEXTSTYLE-06）。
- `UseInputColor=True`（0、2、4）是否会让输入/玩家颜色覆盖 TTextStyle 的颜色未知。

#### 3.3.5 战术准星文字（3 个样式）

`TWorldInterface #115030` 的 `SelectionFeedbackManager #115034` 与 `ProductionFeedbackManager #115035` 都 `.TacticalFeedbackResource → TUIWargame2TacticalShootingFeedbacksResource #115040`；`#115040.CursorResource → TUITacticalShootingCursorResource #115047`（29 属性）：

| #115047 字段 | 样式 | 值 | 同资源里的 CursorColor_* |
|---|---|---|---:|
| TextStyle_WithinRange | #115070 | 24 黄，AllowSmallFont=True | CursorColor_Default=(255,255,117,255)（同黄） |
| TextStyle_Bonus | #115070 | 同上 | — |
| TextStyle_OutOfRange | #115071 | 24 蓝，AllowSmallFont=True | CursorColor_OutOfRange=(0,0,255,255)（同蓝） |
| TextStyle_Unseen | #115071 | 同上 | CursorColor_Unseen 同蓝 |
| TextStyle_Invalid | #115071 | 同上 | CursorColor_Invalid=(128,128,128,255)（灰，与样式蓝不同） |
| TextStyle_Blocked | #115072 | 24，只有 FontSize+AllowSmallFont | CursorColor_Blocked=(0,0,255,255)（蓝） |

- 共同：`TypeFace=TRAN[194] ToVector`、`ParagraphStyle→TParagraphStyle #115069`、`UILayer=TRAN[282]`、`PrecisionIndicatorWithinRange='+++++'`、`PrecisionIndicatorOutOfRange='-----'`、`BlinkInterval=0.5`、OrderValidation*/BonusDisplay* 等。
- #115047 的 6 个 `TextStyle_*` 字段是文字外观；它自身另有 `CursorColor_*` 是准星颜色。两者是否有覆盖关系未知。

### 3.4 共享对象（不要就地改）

| 样式 | 入度 | 谁共用 |
|---|---:|---|
| #18607 | 4 | TRuseChronoLabelDescriptor #18595（CommandPoint）、#18601（增援陆）、#18602（增援海）、#18603（增援空）的 TextStyleTimer |
| #18611 | 3 | #18601、#18602、#18603 的 TextStyleName（陆/海/空增援名） |
| #113487 | 3 | TDebugLabelDescriptor #113486（Critic）、#113496（DebugIA）、#113500（Stun）的 TextStyle |
| #115071 | 3 | #115047 的 TextStyle_OutOfRange、TextStyle_Unseen、TextStyle_Invalid |
| #115070 | 2 | #115047 的 TextStyle_WithinRange、TextStyle_Bonus |

- 其余 13 个入度 1（单用）：#18606、#18621、#18623、#113481、#113597、#113601、#113606、#113609、#113612、#113614、#113616、#113618、#115072。
- 要局部改共享样式：先 clone TTextStyle，再改引用者上的字段（引用槽都在引用者上，不在样式上）。`TextStyleName/TextStyleTimer`、`TDebugLabelDescriptor.TextStyle`、`TUITacticalShootingCursorResource.TextStyle_*`、`TTFSCommand_StyleChange.Style` 都是对象引用字段。

### 3.5 可达性：T-34 与全部单位

- 18 个 TTextStyle 的**反向祖先并集 = 66 个对象**（18 本类 + 48 上游）。按类：

```
18 TTextStyle                         12 TGfxDescriptorRuseChrono
 4 TRuseChronoLabelDescriptor          1 TTextFormatScript
 2 TTFSCommand_StyleChange             4 TDebugLabelDescriptor
 4 TGfxDescriptorDebugLabel            5 TFeedbackLabelDescriptor
 1 TFeedbackTextManager                1 TUITacticalShootingCursorResource
 1 TUIWargame2TacticalShootingFeedbacksResource
 1 TCurrentSelectionFeedbackManager    1 TCurrentProductionFeedbackManager
 2 TCityLabelDescriptor                1 TMountainLabelDescriptor
 1 TWorldConstantes                     1 TWorldInterface
 1 TGamePhaseManagerDescriptor          1 TWargameGamePhaseDescriptor
 1 TDeploiementGamePhaseDescriptor      1 TCommandementZoneManagerDescriptor
 1 TDeploiementZoneManagerDescriptor    1 TScriptZoneManagerDescriptor
```

- 其中 **28 个是 top-level**：4×TGfxDescriptorDebugLabel、2×TCityLabelDescriptor、TMountainLabelDescriptor、5×TFeedbackLabelDescriptor、TWorldConstantes、TWorldInterface、TFeedbackTextManager、TCurrentSelectionFeedbackManager、TCurrentProductionFeedbackManager、TScriptZoneManagerDescriptor、TUIWargame2TacticalShootingFeedbacksResource、TGamePhaseManagerDescriptor、TWargameGamePhaseDescriptor、TDeploiementGamePhaseDescriptor、TCommandementZoneManagerDescriptor、TDeploiementZoneManagerDescriptor、4×TRuseChronoLabelDescriptor。
- **没有任何 `TUnite*` 类**在逆向并集里 → 2,204 个 `TUniteAuSolDescriptor` 与 2,641 个 `TUniteDescriptor` 都不可达。
- **T-34**：`Unit_T34_85M #19914` 的前向闭包 295 个对象与本类交集 **0**；这些样式不在 T-34 的 295 个对象里，也无法从它沿引用到达。
- 结论：这是 UI 全局资源，正确入口是 UI/标签资源或 TWorldInterface/TWorldConstantes，而不是 Unit 页面；对象页编辑器应按消费链引导到这些 id。

## 4. 运行时 / EXE / 社区证据

### 4.1 EXE 字段名块：10 个运行时字段，NDF 只声明 6 个

`data/orig/WarGame3.exe.orig` @0x1577574–0x15775e0 的反射字段名块：

```
TTextStyle → Bold, Italic, SubOrSuperScript, FontSize, Offset,
             ColorUp, ColorBottom, ColorStroke, Stroke, AllowSmallFont
```

- NDF 只声明 `FontSize、ColorUp、ColorBottom、ColorStroke、Stroke、AllowSmallFont`（6 个）。**`Bold`、`Italic`、`SubOrSuperScript`、`Offset` 在 NDF 整份 375 类的任何属性里都不存在**（全库 property 名统计：Bold/Italic/SubOrSuperScript/Offset 命中 0 类）。
- 同一 EXE 块附近的 `TParagraphStyle`（@0x1577508）列了 7 个字段 `Alignment、VerticalAlignment、InterLine、LineWidth、Balanced、BigWordAction、MaxLine`，而 NDF `TParagraphStyle` 只导出 `Alignment`（3 个有）与 `VerticalAlignment`（4 个有）——同样是「EXE 字段表 ⊃ NDF schema」。所以 EXE 块是运行时全量定义，不能拿来补 NDF 字段（严格 schema）。
- 推断：那 4 个是运行时默认/历史字段，NDF 侧不可编辑；它们是不是全为默认值、能否通过脚本改，未知。

### 4.2 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）

- L3367 `.?AVTTextStyle@Eugen@@`（`TTextStyle`）；L3262–3265 `TPropertyTraits<refptr<TTextStyle>>` 等；L3384 `TPropertyFastAndDumbReadWriteField<refptr<TTextStyle>>`。
- L3368–3374：`TTextModifier`、`TTextModifier_StyleChange`、`TTextModifier_RelativeStyleChange`、`TTextModifier_RelativeStyleChange_Color`、`TTextModifier_Justification`、`TTextModifier_PenPosition`、`TTextModifier_Jump`。
- L3375–3377：`TTextFormatScriptCommand`、`TTextFormatScript`、`TTFSCommand_StyleChange`。
- L10156–10157、L10205：`evector<refptr<TTextStyle>>` 的 property traits——运行时某处持有 TTextStyle **列表**；但 NDF 里没有任何 `List<TTextStyle>` 字段（见 §9）。
- 结论：TTextStyle 在运行时确实被文字修饰器（TTextModifier_*，与 TFS 的 StyleChange 平行）和 TFS 消费，不是孤立数据。字段级行为仍需测试。

### 4.3 社区 / 仓库资料

- **rd_mod**：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L278–286、尤其 L284：`样式 | TTextStyle(18)、TParagraphStyle(6)、字体 import | ⚠️ 数据在，字体资源未定位`。这是唯一直接点名本类的社区资料；**没有字段语义**，只确认数量 18 与字体资源未定位。
- **WGRD-Mod-Toolkit**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（41 行，通读）、`text-settings.md`（13 行）、`interface.md`（38 行）都**没有 TTextStyle / FontSize / AllowSmallFont / 文本描边**的条目；interface.md 的 `TextColorList`/`TextSizeList` 等是另一套控件调色板。整个 archive/research 的 *.md 里 grep 这些词只有 DATA_MODEL.md L284 一处命中。
- **本仓库旧浅层文档**：`docs/modules/03-visual.md`、`docs/modules/00-overview.md`、`docs/UNIT_AUTHORING_GUIDE.md` 对 `TTextStyle|TextStyle|文本样式` 均 **0 命中**；只有 `docs/UNIT_SCHEMA.md` L374 的汇总行与 `docs/modules/DEEP_COVERAGE.md` 的队列记录。`docs/modules/deep/TGfxDescriptorInfoPanelEtiquette3D.md` L326 把本类列为「字体/文本样式对照」，但它不是同一个类。
- **旧审计**：`archive/shelved/bigmek_data/schema/component_audit.json` → `details.TTextStyle`：count 18、sample_ids [18606,18607,18611,18621]、prop_count 6、missing_props 6（全部未文档化）。`archive/shelved/bigmek_data/schema/class_schema_all.json` 的 TTextStyle 同为 18/6。
- **Web（2026-12-21）**：搜 `"TTextStyle" "ColorUp" Wargame Red Dragon`、`"AllowSmallFont"`、`"TTextFormatScript" "TTFSCommand_StyleChange"`、`"TRuseChronoLabelDescriptor"` 等，**没有字段级命中**；命中的 TTextStyle 全是 Lazarus/Delphi graphics.TTextStyle（无关）。唯一相关：Steam 指南 **"Text Format Script: How I Learned to Stop Wargaming and Love the Tag"（Vaakalintu）** — 搜索摘要可见 `#code{…}` 与 `#style1{…}`/`#styleyellow{…}` 的文本内嵌样式语法（https://steamcommunity.com/sharedfiles/filedetails/?id=355698402 ，镜像 https://steamsolo.com/guide/text-format-script-how-i-learned-to-stop-wargaming-and-love-the-tag-everything-you-need-flags-colours-symbols-and-more-wargame-red-dragon/ ）；两次 `web_fetch` 都连接超时，只读到搜索摘要，未核全文。

## 5. 典型样本（原样）

**① 战术准星 — `TUITacticalShootingCursorResource #115047`（一个对象 6 个 TextStyle 槽）**

```
TUITacticalShootingCursorResource #115047
  TypeFace=TRAN[194] ToVector ; ParagraphStyle→TParagraphStyle #115069
  CursorColor_Default=(255,255,117,255)  CursorColor_OutOfRange/Unseen/Blocked=(0,0,255,255)
  CursorColor_Invalid=(128,128,128,255)  CursorColor_Inefficient=(0,0,255,255)
  TextStyle_WithinRange→TTextStyle #115070 : FontSize=24 ColorUp=ColorBottom=(255,255,117,255)
                                             ColorStroke=(0,0,0,255) AllowSmallFont=True
  TextStyle_Bonus      →TTextStyle #115070  (同一对象)
  TextStyle_OutOfRange→TTextStyle #115071 : FontSize=24 ColorUp=ColorBottom=(0,0,255,255)
  TextStyle_Unseen    →TTextStyle #115071    ColorStroke=(0,0,0,255) AllowSmallFont=True
  TextStyle_Invalid   →TTextStyle #115071
  TextStyle_Blocked   →TTextStyle #115072 : FontSize=24 AllowSmallFont=True   （无任何颜色/Stroke）
```

**② Feedback 浮字 — `TFeedbackTextManager #115033.FeedbackDescriptors[0]` → `#113608` → `#113609`**

```
TWorldInterface #115030.FeedbackTextManager → TFeedbackTextManager #115033
  FeedbackDescriptors[0] → TFeedbackLabelDescriptor #113608
    UI3DLayer=TRAN[61] Zoom12bis ; TextTypeface=TRAN[204] Scene_2D_Interface
    LabelReferentiel→TModernWarfareLabelTransformation #113607
    TotalTime=5.0 FadeOutTime=1.5 InitialOffset=10.0 FinalOffset=200.0 UseInputColor=True
    ParagraphStyle→TParagraphStyle #113610
    TextStyle→TTextStyle #113609 :
      FontSize=14 ColorUp=ColorBottom=(128,128,128,255) ColorStroke=(0,0,0,255)
      Stroke=True AllowSmallFont=True
```

**③ Debug 浮字 — `TWorldConstantes #115029.GfxTextDebugIA` → 三层 → `#113487`**

```
TWorldConstantes #115029  (top-level)
  .GfxTextDebugIA → TGfxDescriptorDebugLabel #113495
      _ShortDatabaseName="GfxDescriptorDebugLabel" VisibilityRange=TRAN[4]
      GFxInstanceDirectRenderHandler→#18548
      .DebugLabelDescriptor → TDebugLabelDescriptor #113496
          UI3DLayer=TRAN[61] Typeface=TRAN[194] ToVector ParagraphStyle→#113482
          DefaultColor=(128,128,128,128) DefaultLineColor=(255,255,255,255) Margins=(5,3)
          TextStyle→TTextStyle #113487 :
            FontSize=19 ColorUp=ColorBottom=(0,0,255,255) ColorStroke=(0,0,0,255)  （无 Stroke）
```

**④ RuseChrono 计量标签 — `TRuseChronoLabelDescriptor #18595`（顶层）+ TFS**

```
TRuseChronoLabelDescriptor #18595  (top-level；被 #18582/#18591/#115041 的 TGfxDescriptorRuseChrono 引用)
  TextStyleName  → TTextStyle #18606 : 35000 (255,255,117,255) (255,255,117,255) stroke (0,0,0,128)
  TextStyleTimer → TTextStyle #18607 : 40000 (255,255,255,0)  (255,255,255,8)   stroke (0,0,0,8)  ← 4 用共享
  TFSName → TTextFormatScript #18608 { default→StyleChange #18614→#18621;
                                       DLC2_NOBODY→StyleChange #18616→#18623;
                                       command/DLC2_NATO/DLC2_PACT/…→UISymbol }
  VisibilityRange=TRAN[64] UI3DLayer_Wargame ; FadeDuration=0.5
```

**⑤ 城市渐变+描边 — `TCityLabelDescriptor #113600` → `#113601`**

```
TCityLabelDescriptor #113600 (top-level, 0 入边; TextTypeface=TRAN[202] FX_Tir_bombe
  MaxDistance=2147483648.0 ; LabelReferentiel→TLabelTransformationComposition #113590)
  TextStyle→TTextStyle #113601 : FontSize=20
    ColorUp=(240,240,240,255) ColorBottom=(120,120,120,255) ColorStroke=(0,0,0,255) Stroke=True
```

## 6. 怎么用、怎么改

### 6.1 按目标找入口

| 想改什么 | 从哪里进（对象 id → 字段） | 会命中哪些样式 |
|---|---|---|
| 准星文字 | #115047（TUITacticalShootingCursorResource）的 `TextStyle_WithinRange/Bonus/OutOfRange/Unseen/Invalid/Blocked` | #115070/#115071/#115072（注意共享） |
| 反馈浮字 | #115033（TFeedbackTextManager）.FeedbackDescriptors[0..4] → TFeedbackLabelDescriptor 的 `.TextStyle` | #113609/#113612/#113614/#113616/#113618 |
| Debug 浮字 | #115029（TWorldConstantes）.GfxTextAdjustedArtilleryShot/GfxTextCritic/GfxTextDebugIA/GfxTextStun → 三层 → `.TextStyle` | #113481（1 用）、#113487（3 用共享） |
| 城市/山脉标签 | 顶层 #113594 / #113600（TCityLabelDescriptor）、#113604（TMountainLabelDescriptor）的 `.TextStyle` | #113597 / #113601 / #113606 |
| 计时/增援标签 | #18595 / #18601 / #18602 / #18603（TRuseChronoLabelDescriptor）的 `.TextStyleName`、`.TextStyleTimer` | #18606/#18611、#18607（4 用共享）；#18595 还有 `TFSName→#18608` |
| 行内富文本样式 | #18608.Commands['default'/'DLC2_NOBODY'] → TTFSCommand_StyleChange #18614/#18616 的 `.Style` | #18621 / #18623 |

### 6.2 改值（不换对象）

- 直接把目标的 6 个标量改成你要的值：改字号 `FontSize`；双色 `ColorUp`+`ColorBottom`（纯色就同值）；描边 `Stroke=True` 且 `ColorStroke`；`AllowSmallFont` 只有在做自动缩字实验时才动。
- 对入度 1 的 13 个样式可放心直接改（只影响它唯一的使用者）；对 5 个共享样式（#18607、#18611、#113487、#115070、#115071）要准备接受「所有引用者同时变」。
- 字体族不在本类：改引用者的 `TextTypefaceName`/`TextTypefaceTimer`/`TextTypeface`/`Typeface`/`TypeFace`（都是 TRAN）；对齐/行距改引用者 `ParagraphStyle`/`ParagraphStyleName` 指向的 `TParagraphStyle`（NDF 只有 Alignment、VerticalAlignment 两个字段）。文案在本地化/运行时。

### 6.3 复制/隔离（clone 策略）

1. 复制目标 `TTextStyle`（18 个都是叶子，复制其 2–6 个属性行即可），按原值改一个字段。
2. 把要隔离的那一个引用槽改指向新对象：`TRuseChronoLabelDescriptor.TextStyleName` 或 `.TextStyleTimer`；`TFeedbackLabelDescriptor.TextStyle`；`TDebugLabelDescriptor.TextStyle`；`TCityLabelDescriptor.TextStyle`；`TMountainLabelDescriptor.TextStyle`；`TUITacticalShootingCursorResource.TextStyle_*`；`TTFSCommand_StyleChange.Style`。
3. 因为 TTextStyle 没有出边，新对象无需再接线；也没有 top-level/命名要求。
4. 顶层城市/山脉描述符（#113594/#113600/#113604）是 top-level 0 入边：引擎如何找到它们未明（可能按类枚举 top-level），**不要 clone 顶层描述符来试**——先直接改它现有的 `TextStyle` 槽（或新建样式并重指该槽）。

### 6.4 快速例子

- 只让「Critic 浮字」变红而保持 DebugIA/Stun：#113487 被三者共用 → clone #113487 → 改 ColorUp/ColorBottom → 把 #113486.TextStyle 改为 clone（其余 #113496/#113500 仍指 #113487）。
- 只让「增援陆」的名称变大：#18611 被陆/海/空共用 → clone → 改 FontSize → #18601.TextStyleName 指 clone（#18602/#18603 仍用 #18611）。
- 想先试描边：对 #113597（16 白，城市 1）加 `Stroke=True` + 亮色 `ColorStroke`，不要动 #113601。
- 想查明 #18607 是否真的显示：先把它的 ColorUp/Bottom 改成 (255,0,0,255) 并保留 alpha=255，看 4 个计时标签（T-TEXTSTYLE-06）。

## 7. 坑

1. **TTextStyle 不是字体/对齐**：只有 6 个标量；字体族在引用者 TRAN 字段，对齐在 TParagraphStyle，文案在本地化/运行时，位置/时长在标签描述符上。
2. **0/18 有名字、都非 top-level**：不能按 `_ShortDatabaseName` 搜；必须从消费链往下钻（准星字段、TFeedbackTextManager、TWorldConstantes → TGfxDescriptorDebugLabel、TCity/Mountain 顶层对象等）。
3. **全部单位不可达**：反向并集 66 对象无 TUnite*；T-34 的 295 对象闭包交集 0；别在 Unit 页找本类，别试图把它挂到单位上。
4. **5 个共享样式**：#18607 动一下影响 4 个 TRuseChrono 计时（CommandPoint + 增援陆/海/空）；#113487 影响 Critic/DebugIA/Stun 三个调试浮字；#18611 影响陆/海/空增援名；#115070 影响 WithinRange+Bonus；#115071 影响 OutOfRange+Unseen+Invalid。先 clone。
5. **FontSize 两套量级**：2D 14–24，RuseChrono/TFS 16000–40000；不要按 1:1 互换或乱填。是否随分辨率/缩放变未知。
6. **#18607 近乎全透明**：ColorUp A=0、ColorBottom A=8、ColorStroke A=8 是数据原值（它还是 4 用共享的 TextStyleTimer）；不要误当缺失或 bug。
7. **11 个对象填了 ColorStroke 却没有 Stroke**：#18606/#18607/#18611/#18621/#18623/#113481/#113487/#113597/#113616/#115070/#115071（17−6=11）。只改 ColorStroke 很可能看不到效果；要描边需同时 `Stroke=True`（未证但强烈推断）。
8. **#115072（Blocked）没有任何颜色**：只有 FontSize 24 + AllowSmallFont；缺省颜色可能由 `CursorColor_Blocked=(0,0,255,255)` 或引擎默认补，未证，别硬加密色。
9. **只存外观不存文案**：改样式不改文字；改文案后涉及长度/排版时 AllowSmallFont 是否参与未知。
10. **EXE 反射有 4 个额外字段**（Bold、Italic、SubOrSuperScript、Offset）但 NDF 全库无声明；NDF 严格 schema，别加。TParagraphStyle 也出现同样的 EXE⊃NDF 现象。
11. **Color32 通道顺序按 RGBA 读是假设**：未反编译确认；第一次改色做 T-TEXTSTYLE-01。透明 alpha 对可见性影响很大（0 会完全看不见）。
12. **两个 TCityLabelDescriptor（#113594/#113600）与 TMountainLabelDescriptor #113604 都是 top-level、0 入边**，且两个 City 都用同一个目标 Referentiel #113590；哪个对应什么城市/距离未证，改色对照（T-TEXTSTYLE-08）。
13. **行内样式是另一条通道**：#18621/#18623 只经 TTextFormatScript #18608 的 `default`/`DLC2_NOBODY` 键生效，不在普通 TextStyleName/TextStyleTimer 上；其余 5 个键都是 UISymbol 图，不是文字样式。
14. **同名陷阱**：web 搜 `TTextStyle` 大多是 Lazarus/Delphi graphics.TTextStyle；权威只看 `data/schema/unit_schema/class_schema_all.json` 与实际重算。

## 8. 试验规格（`tests[].status = not_run`；由 lead 统一测试通道执行，本 Agent 不启动游戏）

> 实验均在独立测试副本上改，不在原版 NDF 上改；结果请回写 `data/modules/deep/TTextStyle.json` 的 tests。

### T-TEXTSTYLE-01 — ColorUp/ColorBottom 方向 + RGBA 通道

- **做什么**：在 #113601（TCityLabelDescriptor #113600 的样式，本来就是 240→120 渐变）设 ColorUp=(255,0,0,255)、ColorBottom=(0,0,255,255)，其余不动；进战略地图看城市标签。再在 #115070（准星）重复同一组红/蓝。
- **判读**：字上半红/下半蓝 → ColorUp 是上端；相反则改本档上下判断；整字单色 → 可能只有一个颜色/状态语义不同；红色显示成其他颜色 → Color32 不是 RGBA 顺序。#113594 与 #113600 哪个被实际使用未知（见 T-TEXTSTYLE-08）。

### T-TEXTSTYLE-02 — FontSize 两套量级与缩放

- **做什么**：固定分辨率/缩放，在同一界面：2D 样式 #113601 或 #115070 从 20/24 改 40、再改 10，测字高；RuseChrono #18606 从 35000 改 70000、17500，量字高并记录倍数；观察 #18607 的 40000。
- **判读**：字高随值单调/线性？2D 的 20→40 是否约 ×2？35000→70000 是否 ×2 且屏幕字高远小于 35000px？若是，则 3D 标签为独立内部单位（可与 UISymbol BB 40000 对照）；记录可行范围、是否随 UI 缩放/分辨率变。

### T-TEXTSTYLE-03 — Stroke 与 ColorStroke

- **做什么**：A）给无 Stroke 的可见样式（#113597 或 #115071）加 `Stroke=True` + `ColorStroke=(255,0,255,255)`；B）把 ColorStroke alpha 改 128、0；C）删掉 Stroke（或 False）；D）在已有 Stroke=True 的 #113601 只改 ColorStroke 为亮绿；E）在只填 ColorStroke 无 Stroke 的 #18606 只改 ColorStroke 为洋红。
- **判读**：A/B/D 描边出现/淡出/变色；C 无描边 → 缺省 False；E 无变化 → 11 个「仅 ColorStroke」是冗余。若 C 仍有描边，说明缺省非 False 或有别的描边来源。

### T-TEXTSTYLE-04 — AllowSmallFont

- **做什么**：选 AllowSmallFont=True 的 #115070（24）或 #113609（14），设 False/删除；制造长文本或小容器（改本地化变长、FontSize 提到 64、缩小控件），比较 True/False 是否自动缩字/截断。反向给没有该字段的 #113597 加 True 再重复。
- **判读**：True 自动缩字/换小字体，False 不缩/溢出 → 语义确认；若无差别 → 可能受全局开关或只对特定渲染器生效，转 open_questions。

### T-TEXTSTYLE-05 — 缺省字段与 #115072（Blocked）

- **做什么**：A）观察 Blocked 准星在原版/副本中的文字；B）给 #115072 加 ColorUp=ColorBottom=(255,0,255,255)、ColorStroke=(0,0,0,255)、Stroke=True，看是否变色/描边（判断默认色）；C）把 #115047.TextStyle_Blocked 临时指到 #115071（蓝），看 Blocked 是否变蓝；D）把 #115047.CursorColor_Blocked 改显眼色（如 (0,255,0,255)），看准星/文字是否跟着变；E）把 #115071 的颜色删掉/设 alpha 0，看是否回退到 CursorColor_OutOfRange。
- **判读**：B 得默认色/默认描边；C 验证 Blocked 是否可套有值样式；D/E 变色 → 缺色由 CursorColor_* 回落（UseInputColor 的作用）；都不变 → 引擎固定默认。

### T-TEXTSTYLE-06 — 共享影响面 + 找出可见文本

- **做什么**：一次只改一个共享样式并上鲜明色：#18607 改红且 alpha 255（看 CommandPoint + 陆/海/空增援的计时文字是否都变，原 alpha 0/8 时看不看得见）；#113487 改洋红（Critic/DebugIA/Stun 同时变？）；#18611 改亮绿（陆/海/空增援名同时变？）；#115070 改洋红、#115071 改绿（准星各状态是否同步）。
- **判读**：多处 UI 同时变色 → 直接证明共享与各族的可见文字；若某使用方不变，查该描述符的显示条件/可见性。

### T-TEXTSTYLE-07 — TTextFormatScript 行内样式切换

- **做什么**：把 #18621 改亮红 (255,0,0,255)、#18623 改亮绿 (0,255,0,255)，看 #18595 的 command point 文本是否按段变色（对照 #18608.Commands 的 `default` 与 `DLC2_NOBODY` 两个 StyleChange 键）；再只删 `default` 或改它的 Style 指向，看默认文本是否受影响。
- **判读**：若文本分段变红/绿 → TTFSCommand_StyleChange 行内切换成立并指出 default/DLC2_NOBODY 用的段落；若无变化 → 该 TFS 在当前模式未用或只在特定 DLC2 场景启用。

### T-TEXTSTYLE-08 — 两个 TCityLabelDescriptor / TMountain 的界面归属

- **做什么**：只把 #113597 改洋红，进战略地图看哪些城市名变；恢复后把 #113601 改亮绿看哪些城市名变（记录距离/缩放/城市等级/首都）；#113606 改亮蓝看山脉名是否变蓝。
- **判读**：定出 #113594 与 #113600 的类别划分（如大城市/小城市、近/远、不同视图）；#113606→山脉名。若城市名都不变 → 这些 top-level 描述符在可测模式未用或另有选择入口。

## 9. 未知 / 待验证（open_questions）

1. **ColorUp / ColorBottom 的语义**：真是竖向渐变上下端，还是「抬起/按下」等状态色？名字不对称（Up/Bottom），本档只是按直译+成对推断；需 T-TEXTSTYLE-01。
2. **Color32 通道顺序**：按 RGBA 是本档假设，未反编译确认。
3. **FontSize 单位**：14–24 怎样映射屏幕像素？16000/35000/40000 是 1e-3 像素、世界单位还是 DPI 缩放量？UISymbol BB 0..40000 只提示同量级。
4. **AllowSmallFont 行为**：自动缩字号适配容器？回退小号字体资源？触发条件？缺字段/False 是否等价？
5. **Stroke 缺省**是否 False？描边宽度/位置/分辨率影响？11 个「仅 ColorStroke」对象是否完全无用，还是另有默认开描边的路径？
6. **#115072 缺色回落**：来自 CursorColor_Blocked=(0,0,255,255)、CursorColor_Invalid 的灰、引擎默认，还是透明？
7. **#18607 为什么几乎透明**（A=0/8/8）：计时器默认隐藏、靠闪烁/淡入、还是它只用于未启用状态？TextStyleName 与 TextStyleTimer 各画哪一段尚未视觉验证。
8. **EXE 额外字段** Bold/Italic/SubOrSuperScript/Offset：旧版遗留、运行时默认、还是被编译掉？NDF 无入口。
9. **两个顶层 TCityLabelDescriptor / TMountain 的调用规则**：引擎按类枚举全部 top-level、按 id、按最大/最小距离切档还是别的？为什么 #113600 的 MaxDistance 是 2147483648.0？
10. **5 个 TFeedback 样式各对应哪条文本**？数据里没有名字/本地化 hash；3 个 UseInputColor=True 的 descriptor 是否用输入颜色覆盖 TTextStyle 颜色？
11. **各消费方屏幕上具体文字**：RuseChrono 的 TextStyleName vs TextStyleTimer 分工；TFS 的 default/DLC2_NOBODY 在什么语言/阵营生效；只能改色对照。
12. **TFS 键语义**：`default` 与 `DLC2_NOBODY` 是兜底/某国家换肤吗？#18608 唯一且只被 #18595 引用。
13. **RTTI 的 `evector<refptr<TTextStyle>>`** 属于哪个运行时类？NDF 无 `List<TTextStyle>` 字段——还有无 NDF 之外的 TTextStyle 列表消费方？
14. **匿名 + 非顶层**：18 个都没有名字，是生成器直接造的吗？引擎是否只按直接指针消费，还是另有按 id 顺序/索引的隐含规则？
15. **#113600 的 MaxDistance=2147483648.0**（2^31）是「无限远」哨兵还是另一个数值单位？#113594 的 340000 与其差两个数量级，而两者都叫 TCityLabelDescriptor——未证。

## 10. 来源与复算

- `docs/modules/DEEP_PLAN.md` §2–§3（深度档案字段、完成标准、tests 只写规格）。
- `data/reports/schema_reference.json` → TTextStyle（L6266 起；objects 18，6 props）及 7 个消费类条目。
- `data/schema/unit_schema/class_schema_all.json` L11633–11674（TTextStyle 18 对象/6 属性）；L11621 起 TTextFormatScript；同文件 TParagraphStyle / TFeedbackLabelDescriptor / TDebugLabelDescriptor / TUITacticalShootingCursorResource 等。
- `data/ndf/everything.ndfbin` 只读重算，脚本在 `%TEMP%`：`tts_analyze.py`（18 对象、属性全值、直方图）、`tts_refs.py`（全库 385,763 条 ObjectReference 边里的 28 条入边、19 个引用者）、`tts_chains.py`（反向闭包 66、top-level 28、T-34 交集 0）、`tts_table.py`（逐对象表/入度）、`tts_ctx.py`（TTextFormatScript、TParagraphStyle、#115047 上下文）、`tts_exe.py`（EXE 字段块、RTTI 相关）。
- `data/orig/WarGame3.exe.orig` @0x15774cc–0x15775e0（TTextFormatScript/TParagraphStyle/TTextStyle 字段名块；TTextStyle 的 10 字段中 4 个不在 NDF）、@0x15774cc 附近 `TTFSCommand_StyleChange`；@0x15d1180 / 0x15dc3c0（其它 UI 文本样式名称，说明另有体系，不是本类）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L3262–3265、L3367–3377、L3384、L10156–10157、L10205。
- `archive/shelved/bigmek_data/schema/component_audit.json`（旧审计 count 18 / prop_count 6 / missing_props 6 / sample_ids）与 `archive/shelved/bigmek_data/schema/class_schema_all.json`。
- `docs/UNIT_SCHEMA.md` L374（TTextStyle 18/6）、L389（TGfxDescriptorRuseChrono 12）、L426/L470/L485/L519/L563（TFS/UISymbol/FormatScript/City/Mountain）、L434/L439/L446（Feedback/RuseChrono/Debug label）、L587–600（WorldConstantes/WorldInterface/FeedbackTextManager/Selection+ProductionFeedbackManager/UIShootingFeedbackResource/Cursor）、L596（TGfxDescriptorTexte 的 FontSize=14 对照）。
- `docs/NDF_DATA_GRAMMAR.md` L10–20、L46–80（对象模型、严格 schema、稀疏实例、Color32/ObjectReference/TRAN）。
- `docs/UNIT_AUTHORING_GUIDE.md`、`docs/modules/03-visual.md`、`docs/modules/00-overview.md`、`docs/GAME_TEST_PROTOCOL.md`：grep TTextStyle/TextStyle/文本样式 均 0 命中。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L278–286，尤其 L284（TTextStyle 18、TParagraphStyle 6、字体资源未定位）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（通读 41 行）、`text-settings.md`（13 行）、`interface.md`（38 行）——无 TTextStyle 字段条目。整个 archive/research *.md 相关词仅 DATA_MODEL L284 一处。
- `docs/modules/deep/TGfxDescriptorInfoPanelEtiquette3D.json/.md`（相邻 3D 标签档案；只把本类列为字体/文本样式对照，未共享对象）。
- Web 2026-12-21：关键词组合见 `data/modules/deep/TTextStyle.json` sources；无 WGRD 字段级命中；Steam 指南 "Text Format Script…"（Vaakalintu，id=355698402）仅搜索摘要、fetch 两次超时；TTextStyle 的同名 Pascal 文档无关。
- 旧队列表：`docs/modules/DEEP_COVERAGE.md` 第 149 条（TTextStyle 文本样式，batch19 派工中）；本档案写完待 lead 验收。
