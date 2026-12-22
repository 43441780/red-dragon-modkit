# TFeedbackLabelDescriptor · 反馈标签描述符（全局反馈浮字的 5 个样式/动画槽位）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-feedbacklabel` · 状态 **needs_test** · 置信度 **确定**（结构/数量/取值是只读全量复算 + EXE 静态佐证；运行时未实测，见 §8）
> 机器可读版：[`data/modules/deep/TFeedbackLabelDescriptor.json`](../../../data/modules/deep/TFeedbackLabelDescriptor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · 任务编号 `deep-375`（团队任务板 `team_task_list` 当前为空，`deep-375` 查无此条；按 lead 消息编号记录）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…D2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig` 只读 EXE/RTTI。**未启动游戏、未改 NDF。**
> 机器复算：`%TEMP%\fb_*.py`（仅只读加载 everything.ndfbin / WarGame3.exe.orig / re_rtti.txt / re_xrefs.pkl；未改任何其它仓库文件）

## 0. 一句话

**TFeedbackLabelDescriptor 是挂在全局 HUD 上的 5 个「屏幕反馈浮字」样式/动画槽位**：`TWorldInterface #115030.FeedbackTextManager → TFeedbackTextManager #115033.FeedbackDescriptors[0..4]` 按顺序指向 `#113608 / #113611 / #113613 / #113615 / #113617`。每个对象只描述一条浮字的文字外观（`TTextStyle`）、段落样式、起止偏移、总时长/淡入淡出、是否用输入色；**不存文案、不存目标单位**，不是 `TGfxDescriptor` 的子对象，也不在 T-34/任何单位链上。

| 问题 | 结论 |
|---|---|
| 它是什么 | 全局反馈浮字的**样式+动画参数记录**；文字本身来自触发反馈时的运行时输入 |
| 实例 / 属性 | **5 个对象**；11 个声明属性（Float32×5 + ObjectReference×3 + TransTableReference×2 + Bool×1）；**44/55 次填充（80%）** |
| 谁引用它 | 5 条入边，**全部**来自 `TFeedbackTextManager #115033.FeedbackDescriptors` 这一个 List 的 5 个槽位 |
| 它引用谁 | ObjectReference **15 条 → 8 个对象**：`TModernWarfareLabelTransformation` ×1（#113607）、`TTextStyle` ×5、`TParagraphStyle` ×2（#113598/#113610）；另有 TRAN 61 ×5、TRAN 204 ×5 |
| 5 个怎么分 | index 0–4：全部共用 `UI3DLayer=TRAN[61]`、`TextTypeface=TRAN[204]`、`LabelReferentiel→#113607`；`TextStyle` 各一个（独享）；`ParagraphStyle` 只有 idx0 用独立空对象，其余 4 个都用 #113598 |
| 共享 | **5 个 TTextStyle 全独享**（入度各 1）；**#113598** 被 4 条反馈 + 2 个城市标签 + 1 个山脉标签 = **7 个对象**共用；**#113607** 5 条反馈共用；TRAN 61 还被 4 RuseChrono + 4 Debug 标签共用（13 次） |
| 名字 / 顶层 | **0/5** 有 `_ShortDatabaseName`/`ClassNameForDebug`；**5/5 是 top-level（TOPO）**，但都有一条入边（不是孤立根） |
| 单位可达 | T-34 #19914 前向闭包 **295 对象 ∩ 本类 = 0**；TWorldInterface 前向闭包 18,364 个对象包含这 5 个（入口是全局 UI，不是单位） |
| 最大坑 | ① 不是 TGfxDescriptor；② 无名字只能按链找；③ 列表顺序可能是槽位键；④ #113598 跨界共享；⑤ 稀疏 ≠ 0（但 native 构造器确实清零）；⑥ TRAN 61 不是本类独占 |

## 1. 全量数据画像

### 1.1 类声明

- `TFeedbackLabelDescriptor` 类索引 **261**；**5 个实例**；0 个 `ClassNameForDebug`；0 个 `_ShortDatabaseName`；5/5 `top=True`。
- **11 个声明属性**（`n.properties` 的 prop id；与 `schema_reference.json` L22763 起、`class_schema_all.json` 一致）：

| # | 属性（prop id） | 类型 | 填充 | 一句话 |
|---:|---|---|---:|---|
| 1 | `UI3DLayer` (1495) | TransTableReference | 5/5 | 5 个都=TRAN[61] `Zoom12bis`；13 个标签描述符共用 |
| 2 | `LabelReferentiel` (1496) | ObjectReference | 5/5 | 5 个都→`TModernWarfareLabelTransformation #113607`（`FeedbackLabelReferentiel`） |
| 3 | `TextTypeface` (1497) | TransTableReference | 5/5 | 5 个都=TRAN[204] `Scene_2D_Interface`（全库仅本类用） |
| 4 | `TextStyle` (1498) | ObjectReference | 5/5 | 各指 1 个独享 `TTextStyle`（#113609/612/614/616/618） |
| 5 | `ParagraphStyle` (1499) | ObjectReference | 5/5 | idx0→空 #113610；idx1–4→#113598（Alignment=1，共享 7 处） |
| 6 | `TotalTime` (1500) | Float32 | 5/5 | 总时长；5.0/3.0/2.5/3.5/2.5（推测秒） |
| 7 | `FadeOutTime` (1501) | Float32 | 3/5 | 淡出时长；1.5/1.5/—/1.0/— |
| 8 | `InitialOffset` (1502) | Float32 | 2/5 | 起始偏移；10.0/10.0/—/—/— |
| 9 | `FinalOffset` (1503) | Float32 | 5/5 | 结束偏移；200/50/100/80/100 |
| 10 | `UseInputColor` (1504) | Bool | 3/5 | True×3（idx0/2/4）；其余缺省（False） |
| 11 | `FadeInTime` (1506) | Float32 | 1/5 | 仅 `#113615`=0.5；其余缺省 |

- 属性 id 1505 不属于本类（它属于 `TTextStyle.AllowSmallFont`，是全局 prop 表里的邻号）。全类无 `_ShortDatabaseName`、无 `ClassNameForDebug`、无任何文本/本地化字段。
- 合计填充 = 10+9+8+9+8 = **44 / 55**；按属性计：`UI3DLayer 5, LabelReferentiel 5, TextTypeface 5, TextStyle 5, ParagraphStyle 5, TotalTime 5, FadeOutTime 3, InitialOffset 2, FinalOffset 5, UseInputColor 3, FadeInTime 1`，与 schema_reference 的 used 完全一致。

### 1.2 5 个实例全表（`FeedbackDescriptors` 的顺序 = 索引）

| idx | 对象 id | prop 数 | TotalTime | FadeInTime | FadeOutTime | InitialOffset | FinalOffset | UseInputColor | TextStyle | ParagraphStyle |
|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 0 | **#113608** | 10 | 5.0 | — | 1.5 | 10.0 | 200.0 | True | #113609 | #113610（空） |
| 1 | **#113611** | 9 | 3.0 | — | 1.5 | 10.0 | 50.0 | — | #113612 | #113598 |
| 2 | **#113613** | 8 | 2.5 | — | — | — | 100.0 | True | #113614 | #113598 |
| 3 | **#113615** | 9 | 3.5 | 0.5 | 1.0 | — | 80.0 | — | #113616 | #113598 |
| 4 | **#113617** | 8 | 2.5 | — | — | — | 100.0 | True | #113618 | #113598 |

- `—` = 字段**缺省**（稀疏实例，不是写 0）。
- 5 个共同字段：`UI3DLayer=TRAN[61] Zoom12bis`；`TextTypeface=TRAN[204] Scene_2D_Interface`；`LabelReferentiel→#113607`。
- 5 个对象 id 是连续编号中的间隔簇（113608、113611、113613、113615、113617），夹在它们中间的是各自的 `TTextStyle` 与 `TParagraphStyle` 子对象；整块 #113585–#113618 是同一段标签资源区。

### 1.3 五个 `TTextStyle` 的完整外观（均由本类独享，入度 1）

| 槽位 → TextStyle | FontSize | ColorUp | ColorBottom | ColorStroke | Stroke | AllowSmallFont |
|---|---:|---|---|---|---|---|
| idx0 #113608 → **#113609** | 14 | (128,128,128,255) | (128,128,128,255) | (0,0,0,255) | True | **True** |
| idx1 #113611 → **#113612** | 18 | (0,128,255,255) | (0,255,255,255) | (0,0,0,255) | True | — |
| idx2 #113613 → **#113614** | 18 | (96,96,96,255) | (160,160,160,255) | (0,0,0,128) | True | — |
| idx3 #113615 → **#113616** | 18 | (255,255,255,255) | (255,255,255,255) | (0,0,0,255) | — | — |
| idx4 #113617 → **#113618** | 16 | (96,96,96,255) | (160,160,160,255) | (0,0,0,128) | True | — |

- 颜色按 4 字节原样写（通道顺序未反编译验证，沿用 TTextStyle 档的 RGBA 读法）。
- 五个样式互不相同、互不共享：`#113609` 最小且唯一有 AllowSmallFont，`#113612` 是蓝→青，`#113614/#113618` 是 96→160 灰（α128 描边，字号 18/16），`#113616` 是白且无 Stroke。
- `TTextStyle` 本身只有 6 个标量，不存文字/字体/对齐/位置；详见 [TTextStyle.md](TTextStyle.md)。

### 1.4 引用图（全量）

```text
TWorldInterface #115030  (top=True, 0 条入边; 17 属性)
  .FeedbackTextManager
      ↓
TFeedbackTextManager #115033  (top=True; 唯一字段 FeedbackDescriptors, List[5], offset +0xc)
  .FeedbackDescriptors[0..4]  ── 5 条入边（本类全部入边）
      ├─[0]→ TFeedbackLabelDescriptor #113608 (top) ── TextStyle→#113609, ParagraphStyle→#113610, LabelReferentiel→#113607
      ├─[1]→ TFeedbackLabelDescriptor #113611 (top) ── TextStyle→#113612, ParagraphStyle→#113598, LabelReferentiel→#113607
      ├─[2]→ TFeedbackLabelDescriptor #113613 (top) ── TextStyle→#113614, ParagraphStyle→#113598, LabelReferentiel→#113607
      ├─[3]→ TFeedbackLabelDescriptor #113615 (top) ── TextStyle→#113616, ParagraphStyle→#113598, LabelReferentiel→#113607
      └─[4]→ TFeedbackLabelDescriptor #113617 (top) ── TextStyle→#113618, ParagraphStyle→#113598, LabelReferentiel→#113607

共同：UI3DLayer=TRAN[61] Zoom12bis ; TextTypeface=TRAN[204] Scene_2D_Interface
#113607 TModernWarfareLabelTransformation (top, _ShortDatabaseName="FeedbackLabelReferentiel") ← 本类 5 条
#113598 TParagraphStyle (Alignment=1) ← 本类 4（idx1–4）+ TCityLabelDescriptor #113594/#113600 + TMountainLabelDescriptor #113604（共 7）
#113610 TParagraphStyle (0 属性) ← 仅本类 #113608
```

- 5 个 descriptor 的**入边数都是 1**；5 条入边全来自 #115033 同一个 List 的 5 个元素。
- 出边：15 条 ObjectReference → 8 个不同目标；2 种 TRAN 引用。
- **线性祖先只有 7 个对象**：5 个 descriptor + `#115033` + `#115030`。之后再无入边（#115030 就是根；引擎按全局界面的入口/类枚举拿它）。
- **T-34 不可达**：`Unit_T34_85M #19914` 前向闭包 295 个对象 ∩ 本类 = 0；TWorldInterface #115030 前向闭包 18,364 个对象**包含**这 5 个（说明它是全局 UI 资源）。`core/deep_clone.py` 的 `CLONE_CLASSES` 也不含本类。

### 1.5 共享面（改前必看）

| 对象 | 入度 | 谁在用 | 建议 |
|---|---:|---|---|
| `TTextStyle` #113609/#113612/#113614/#113616/#113618 | 各 1 | 各自只属于一个反馈槽位 | **独享，可分别改**（仍建议 clone 后换指针，便于回滚） |
| `TParagraphStyle` #113598 | **7** | 反馈 idx1–4 + `TCityLabelDescriptor #113594/#113600` + `TMountainLabelDescriptor #113604` | **先 clone 再改**，否则城市/山脉标签对齐一起变 |
| `TParagraphStyle` #113610 | 1 | 仅 #113608 | 独享；不过它是空对象（0 属性） |
| `TModernWarfareLabelTransformation` #113607 | 5 | 本类全部 5 条 | 单条隔离改 → clone；整体调 → 可原地改（仍有风险，未测） |
| `TFeedbackTextManager` #115033 | 1 | `TWorldInterface #115030.FeedbackTextManager` | 全局单例；不要复制第 2 个 |
| TRAN[61] `Zoom12bis`（UI3DLayer） | 13 次使用 | 本类 5 + `TRuseChronoLabelDescriptor` 4 + `TDebugLabelDescriptor` 4 | **不是本类独占**；改 token 会牵动其它标签 |
| TRAN[204] `Scene_2D_Interface`（TextTypeface） | 5 次使用 | 仅本类 5 | 本类独占，但语义未证，慎改 |

## 2. 声明属性逐项

> 类型以 schema 为准：`Float32`、`Bool`、`ObjectReference`、`TransTableReference`。  
> 运行时证据来自 `WarGame3.exe` 只读反汇编（偏移以 descriptor 指针 `[esi+0x44]` 为基；见 §4）。未实机。

### 2.1 `UI3DLayer`（TransTableReference；5/5）

- **含义**：UI 3D 层的 TRAN 标识符（全局标识符表下标，**不是 ObjectReference**）。5/5 都是 `TRAN[61] Zoom12bis`；另 8 个 3D 标签描述符的同一字段也用这个 token（合计 13 次），所以是标签族共用的层/档位标识。EXE 实例构造器把 `descriptor+0xc` 与 LabelReferentiel 一起传给 `TLabelInstance` 基类构造（`0xe3a882 push [esi+0x10]`、`0xe3a88a push [esi+0xc]` → `0xe5e840`），至少参与基类/层初始化；TRAN 名怎么解析成层未知。
- **典型值**：唯一值 `TRAN[61] Zoom12bis`（TRAN 表 16,219 条）。
- **改法/坑**：TR 写 `tran:Zoom12bis` 一类（或保留原 TRAN 下标），**不要写 `@id`**。该 token 与 RuseChrono/Debug 标签共用，改它不只影响反馈浮字；换 token 是否改变层/可见性未测（T-FBL-08）。

### 2.2 `LabelReferentiel`（ObjectReference；5/5）

- **含义**：标签参照系/位置变换。5/5 都指向 `TModernWarfareLabelTransformation #113607`（top=True、`_ShortDatabaseName="FeedbackLabelReferentiel"`）：`ScalePerAltitudeConstReso=1.5`、`Camera=TRAN[3] DefaultWorld`、`Scene2D=TRAN[192] Fx_Deplacement_Boat_Front`、`ConstnessFactor=0.5`、`PostTranslate=(0.0, 0.0, 1000.0)`，**没有 PreTranslate**（该类型另 3 个实例都有 `(0.0,-50.0,0.0)`）。
- **典型值**：5/5 → #113607（入边 5 条全来自本类）。另 3 个同类型实例都被 `TDebugLabelDescriptor` 用：#113478 `AdjustedArtilleryShotLabelReferentiel`、#113484 `CriticLabelReferentiel`、#113498 `StunLabelReferentiel`（PostTranslate z=200/800/200）。
- **改法/坑**：整类调 → 改 #113607（5 条一起动）；单条调 → clone #113607 再改指针。`PostTranslate` 的 z=1000 比 debug 的 200/800 都大，可能控制浮字高度/锚点，但字段语义/单位/相机含义未实测（T-FBL-06）。

### 2.3 `TextTypeface`（TransTableReference；5/5）

- **含义**：字体族/字样 token（**不是 ObjectReference**）。5/5 都是 `TRAN[204] Scene_2D_Interface`；全库仅这个类的 5 次使用。字段名指向“字体”，但 TRAN 名是一个场景名；TRAN 是全局标识符池，名字与上下文的对应未证实，不能当字体路径。
- **典型值**：唯一值 `TRAN[204] Scene_2D_Interface`。
- **改法/坑**：保留原值最安全。它不是字体文件路径，别写 `.ttf`/`.dds` 或 `@id`。若换 token，先 clone descriptor 做隔离实验（T-FBL-08）。EXE 创建 `TSimpleFeedbackLabelInstance` 时把 `+0x14` 的地址交给 `0x10d5760`（与 TextStyle/ParagraphStyle 一起），说明它确实被送进文字设置调用。

### 2.4 `TextStyle`（ObjectReference；5/5）

- **含义**：文字外观，指向 `TTextStyle`（FontSize / ColorUp / ColorBottom / ColorStroke / Stroke / AllowSmallFont）。5 个 descriptor 各指 1 个**互不相同**的样式，每个样式入度 1（无共享）。
- **典型值**：见 §1.3。idx0→#113609（14 灰、Stroke、AllowSmallFont）；idx1→#113612（18 蓝→青、Stroke）；idx2→#113614（18 灰渐变、α128 描边）；idx3→#113616（18 白、无 Stroke）；idx4→#113618（16 灰渐变、α128 描边）。
- **改法/坑**：**最安全、最直观的调法**——改各自独享的样式或 clone TTextStyle 后换指针。注意 idx0/2/4 的 UseInputColor=True 可能让 TextStyle 的 Colors 不参与最终颜色（T-FBL-04）。

### 2.5 `ParagraphStyle`（ObjectReference；5/5）

- **含义**：段落样式（`TParagraphStyle` 在 NDF 只声明两个 Int32：`Alignment`、`VerticalAlignment`）。5/5 有值：**idx0 → #113610（0 属性空对象）**；**idx1–4 → #113598（Alignment=1）**。
- **典型值**：#113598 入边 **7**（本类 4 + TCity #113594/#113600 + TMountain #113604），所以是跨类共享件；#113610 仅 #113608 用。
- **改法/坑**：改 #113598 会波及城市/山脉名 → **先 clone TParagraphStyle** 重指反馈槽位。`Alignment=1` 的枚举义（左/中/右）与空对象的默认对齐未证；只调 idx0 可放心用 #113610。

### 2.6 `TotalTime`（Float32；5/5）

- **含义**：总时长（按字段名与计时器用法推测**秒**）。EXE 的 `TFeedbackLabelInstance` 构造器读 `descriptor+0x20`（`0xe3a8c9 movss xmm0,[eax+0x20]`）并通过 `call 0x7c5640` 初始化计时器；`update` 用 `[esi+0xdc]/[esi+0xe0]` 两个运行时 float 与 `0x7caac0` 算插值进度。
- **典型值**：idx0 5.0、idx1 3.0、idx2 2.5、idx3 3.5、idx4 2.5；4 种值，总和 **16.5**。
- **改法/坑**：Float32 秒数，小步改（2.5→1.0 / 8.0）测停留时间。FadeOutTime 接近或超过 TotalTime 的行为未测。

### 2.7 `FadeOutTime`（Float32；3/5）

- **含义**：淡出时长（按字段名推测秒；本次静态反汇编**没定位到读取它的指令**）。3/5 填充：idx0 1.5、idx1 1.5、idx3 1.0；idx2/idx4 缺省。构造器 `0xe3cce0` 把 `+0x28` 清 0，缺省很可能是 0（无淡出）——未实机。
- **典型值**：1.5（#113608、#113611）、1.0（#113615）；#113613/#113617 缺失。
- **改法/坑**：稀疏字段——缺字段≠显式写 0；要给 idx2/4 加淡出需**显式加**该 Float32。先小步并与 TotalTime/FadeInTime 联动观察（T-FBL-03）。

### 2.8 `InitialOffset`（Float32；2/5）

- **含义**：起始偏移（单位未证实；按 update 取负推测是向上位移）。只有 idx0、idx1 显式 10.0，其余 3 条缺省（构造器清 0）。
  - `TFeedbackLabelInstance::update`（0xe3df50）在 `0xe3e045–0xe3e061` 读 `+0x2c`/`+0x30`，做 **(Final − Initial) × t + Initial**；`0xe3e05a xorps` 符号位反转后再送绘制。
  - `TSimpleFeedbackLabelInstance::update`（0xe3e100）在 `0xe3e130` 只读 `+0x2c` 当作固定偏移，并把绘制参数中的一个 byte 置 0xFF（很可能是 alpha；无插值）。
- **典型值**：10.0（#113608、#113611）；#113613/#113615/#113617 缺失（缺省 0）。
- **改法/坑**：要给 idx2–4 加位移动画，显式加 `InitialOffset`（0.0 或 10.0）并由 `FinalOffset` 控终点。单位/方向先做 T-FBL-03 小步验证；别直接写大负数。

### 2.9 `FinalOffset`（Float32；5/5）

- **含义**：结束偏移（屏幕/UI 偏移，单位未证实）。`TFeedbackLabelInstance::update` 从 InitialOffset 插值到它；`TSimpleFeedbackLabelInstance` **不读** FinalOffset。
- **典型值**：200.0（#113608）、50.0（#113611）、100.0（#113613、#113617）、80.0（#113615）。
- **改法/坑**：与 InitialOffset 成对改。若某槽位实际走 simple 实例，改它可能无效（T-FBL-03 可顺带验证）；值越大终点位移越大。

### 2.10 `UseInputColor`（Bool；3/5）

- **含义**：是否用「输入颜色」（创建反馈时调用方传入的颜色）替代 TextStyle 的颜色。3/5 显式 True（idx0/2/4），2 条缺省（构造器清 0 → False）。
  - 两个 update 都读 `descriptor+0x34`：`TFeedbackLabelInstance` 在 `0xe3e090–0xe3e0ad`，`TSimpleFeedbackLabelInstance` 在 `0xe3e14e–0xe3e16c`。
  - 非 0 时把实例 `+0xe4` 的颜色放进绘制参数并置一个 mode=2；该实例字段由构造器 `0xe3a8f8` 从调用参数 `[ebx+0x14]` 写入。`0xe3a8df` 还把 `[ebx+0x18..0x1f]` 存到实例 `+0xe8`（另一组时间/参数）。
- **典型值**：True：#113608、#113613、#113617；缺省 False：#113611、#113615。
- **改法/坑**：True→False（或删字段）→ 颜色应回到 TextStyle 的 ColorUp/Bottom/Stroke，idx2/4 的灰色渐变可能才显现（未测）。给 idx1/3 加 True 会用输入色；输入色是什么颜色/由谁传入未知（T-FBL-04）。

### 2.11 `FadeInTime`（Float32；1/5）

- **含义**：淡入时长（按字段名推测秒；**未定位读取指令**）。仅 idx3（#113615）显式 0.5；其余 4 条缺省（构造器清 0）。同名 `FadeInTime` 还存在于 `TUniteBehaviourDescriptor`（372 个实例）——不同类、无关，别误连。
- **典型值**：0.5（仅 #113615）；全类填充率最低（1/5）。
- **改法/坑**：要给别的槽位加淡入须显式加 Float32；先做 T-FBL-03。若希望浮字一开始就完全可见，保持缺省（0）。

## 3. 典型样本（原样）

**① 槽位 0 — 最“长”的一条：`TFeedbackTextManager #115033.FeedbackDescriptors[0] → #113608`**

```text
TWorldInterface #115030  (top=True, 0 入边)
  FeedbackTextManager → TFeedbackTextManager #115033 (top=True)
    FeedbackDescriptors[0] → TFeedbackLabelDescriptor #113608 (top=True, 10 props)
      UI3DLayer        = TRAN[61] Zoom12bis
      LabelReferentiel → TModernWarfareLabelTransformation #113607 ("FeedbackLabelReferentiel")
      TextTypeface     = TRAN[204] Scene_2D_Interface
      TextStyle        → TTextStyle #113609
      ParagraphStyle   → TParagraphStyle #113610 (0 props, 空)
      TotalTime        = 5.0
      FadeOutTime      = 1.5
      InitialOffset    = 10.0
      FinalOffset      = 200.0
      UseInputColor    = True
TTextStyle #113609: FontSize=14, ColorUp=(128,128,128,255), ColorBottom=(128,128,128,255),
                    ColorStroke=(0,0,0,255), Stroke=True, AllowSmallFont=True
```

**② 槽位 3 — 唯一有 FadeInTime 的一条：`#113615`**

```text
TFeedbackLabelDescriptor #113615 (top=True, 9 props)
  UI3DLayer=TRAN[61] Zoom12bis ; TextTypeface=TRAN[204] Scene_2D_Interface
  LabelReferentiel→#113607 ; ParagraphStyle→#113598 (Alignment=1)
  TotalTime=3.5 ; FadeInTime=0.5 ; FadeOutTime=1.0 ; FinalOffset=80.0
  （无 InitialOffset、无 UseInputColor → 缺省 0/False）
  TextStyle→#113616: FontSize=18, ColorUp=ColorBottom=(255,255,255,255),
                     ColorStroke=(0,0,0,255), 无 Stroke, 无 AllowSmallFont
```

**③ 槽位 2/4 的“孪生”**：`#113613` 与 `#113617` 除 TextStyle 字号外逐字段相同（TotalTime 2.5、FinalOffset 100、UseInputColor=True、无 FadeIn/Out、无 InitialOffset；ParagraphStyle 都 #113598），TextStyle 分别为 18 灰渐变 `#113614` 与 16 灰渐变 `#113618`。这种“只差字号”的孪生说明不了语义（可能是两种反馈类别，也可能只是刻意调了字号），只能进游戏用 T-FBL-01 区分。

## 4. 运行时 / EXE / RTTI 静态证据（只读，未启动）

> 二进制：`data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`（Build 131544；imagebase 0x400000）。地址均在 VA 下；**不是实测**。

### 4.1 类工厂 / 字段注册（结构证据，11/11 对齐）

- 类名串 `TFeedbackLabelDescriptor` @file `0x15da1d8` / VA `0x19dadd8`（`push` xref `0xe3b6e3`）。
- 类工厂 `0xe3b680`：分配后 `push 0` / `push 0x38` / `push 0x19dadd8` / `push 0xe3cce0`（构造器）/ `push [0x2011cd4]`（基类指针，来自 `0x557e30` 构造的 `TBaseClass`）→ `call 0x54f140`；结果存 `[0x20531f4]`。`0xe3d250` 调工厂后再把字段注册函数 `0xe3d310` 交给 `0x56d3c0`（`push 0xe3d310 @0xe3d27d`）。
- **字段注册 `0xe3d310–0xe3d42b`** 逐项按 (offset, 0, name) 调用 trait helper，再 `0x5658a0` 注册：

| offset | 字段 | helper | 备注 |
|---:|---|---|---|
| 0x0c | `UI3DLayer` | 0x94ee00 | 5 个新串块之外的复用名 @0x198fe5c |
| 0x10 | `LabelReferentiel` | 0x94ec80 | @0x19903bc |
| 0x14 | `TextTypeface` | 0x94ed80 | @0x19d157c |
| 0x18 | `TextStyle` | 0x794300 | @0x19903dc |
| 0x1c | `ParagraphStyle` | 0x94ecc0 | @0x19903e8 |
| 0x20 | `TotalTime` | 0x544860 | 新串块 |
| 0x24 | `FadeInTime` | 0x544860 | @0x19b79dc（与 TUniteBehaviourDescriptor 的 FadeInTime 是**同一个全库字符串**） |
| 0x28 | `FadeOutTime` | 0x544860 | 新串块 |
| 0x2c | `InitialOffset` | 0x544860 | 新串块 |
| 0x30 | `FinalOffset` | 0x544860 | 新串块 |
| 0x34 | `UseInputColor` | 0x545460 | 新串块（Bool） |

- **构造器 `0xe3cce0–0xe3cd89`**：从类描述符 `[0x20531f4]` 经 `push 0x38` / `call 0x556f90` 取得对象 → `mov [esi], 0x19dada8` → `+0xc..+0x30` 全清 0、`byte +0x34` 清 0。即 NDF 稀疏字段在 native 对象上的初值就是 **0 / null / False**。
- 结论：EXE 的运行时字段表 **11 个与 NDF 完全一致，无额外隐藏字段**；类构造无父类特有字段可写。

### 4.2 RTTI 与 native 实例类

- `TFeedbackLabelDescriptor` RTTI：TD `0x1f1e280`、COL `0x1be4bb4`、vtable `0x19dada8`；方法表 `[0xe3b2e0, 0x5690b0, 0xa95010, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0x55d190, 0x55d5d0, 0x563b90, 0xe3b5e0, 0xe3b890]`。
- **基链**：`TFeedbackLabelDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。直接基类是 `TBaseClass`，**不是 `TGfxDescriptor`**；数据层也没有任何 `SousElements`/`ViewVariantDescriptor` 关系。
- **两个运行时实例类**（NDF 375 类里没有，只在 EXE RTTI 中）：
  - `TFeedbackLabelInstance`（TD `0x1f1e2b0`、COL `0x1be4c14`、vtable `0x19dad10`）→ `TLabelInstance` → `TUIComponent` → `TRefCountableWithVirtualDestructor` → … → `TUICleanUpListener`。
  - `TSimpleFeedbackLabelInstance`（TD `0x1f1e2dc`、COL `0x1be4c8c`、vtable `0x19dad5c`），同一条 `TLabelInstance` 基链。
- **descriptor 的两个工厂方法**：`0xe3b5e0`（方法 10）分配 0xf8 字节 → 调 `0xe3a830` 构造 `TFeedbackLabelInstance`（`0xe3a840` 构造器：`[instance+0x44]=descriptor`；`0xe3a882/0xe3a88a` 把 `descriptor+0x10/+0xc` 传 `0xe5e840`；`0xe3a8c9` 读 `descriptor+0x20` TotalTime 传 `0x7c5640`；`0xe3a8f8` 存调用参数颜色 `[ebx+0x14]` 到 `instance+0xe4`；`0xe3a8df` 存 `[ebx+0x18..0x1f]` 到 `instance+0xe8`）；`0xe3b890`（方法 11）分配 0xc8 字节 → 构造 `TSimpleFeedbackLabelInstance`（vtable `0x19dad5c`；`[instance+0x44]=descriptor`；把 `descriptor+0x14/+0x18/+0x1c` 推给 `0x10d5760`）。哪个槽位/何时走哪个工厂未定位。
- **`TFeedbackLabelInstance::update` `0xe3df50`**：`0xe3e045 movss xmm1,[eax+0x30]`（FinalOffset）；`0xe3e04a subss xmm1,[eax+0x2c]`（InitialOffset）；`0xe3e04f mulss`（插值因子）；`0xe3e055 addss`（+InitialOffset）；`0xe3e05a xorps 0x194b0b0`（翻转符号位）；`0xe3e090/0xe3e093` 读 `descriptor+0x34`（UseInputColor）；`0xe3e0a7` 取 `[instance+0xe4]` 放入绘制参数并置 `[esp+0x80]=2`。
- **`TSimpleFeedbackLabelInstance::update` `0xe3e100`**：`0xe3e130` 只读 `descriptor+0x2c`（InitialOffset）；`0xe3e146` 把一个绘制参数字节置 0xFF（很可能是 alpha）；`0xe3e14e` 读 `descriptor+0x34`；`0xe3e162` 取 `[instance+0xc4]` 并置 mode=2。**不读 FinalOffset、不算插值**。
- `TFeedbackTextManager`：类名 @VA `0x19a8394`（`push @0xa97da3`）；工厂 `0xa97d40` 附近 `call 0x54f140`，vtable `0x19a834c`（COL `0x1b9f3fc`），工厂传入构造器候选 `0xa985d0`。唯一字段 `FeedbackDescriptors` 的注册在 `0xa99d00`：`push offset 0xc → call 0xa950a0 → 0x5658a0`（字段名 `0x19a83ac`，`push @0xa99d0b`）；工厂 `push 0x24`。
- `TFeedbackTextManagerImpl`（TD `0x1eaeb24`、COL `0x1b9f74c`、vtable `0x19a8378`）基链 `TSynchronisationItem3D → TSynchronisationItemImpl<…> → TSynchronisationItem → TClassWithVirtualDestructor`：它是 native 同步项实现，但本轮没有追出它的调用方/是否真的注册到同步队列。
- 相关 RTTI 行：`re_rtti.txt` **L6945–6950**（`TPropertyTraits<evector<refptr<TFeedbackLabelDescriptor>>>` 等）、**L6963**（`TFeedbackTextManager@IA`）、**L6973**（`TFeedbackTextManagerImpl@IA`）、**L6978**（`TPropertyFastAndDumbReadWriteField<evector<refptr<TFeedbackLabelDescriptor>>>`）、**L10061–10063**（descriptor / instance / simple instance 的 `.?AV` 名）。`re_xrefs.pkl` 里 xref 地址为 VA。

### 4.3 什么被证明了、什么没有

| 已由静态代码/数据支撑 | 只有名字/推断，未证 |
|---|---|
| 有 5 个实例、11 个字段、值与填充全表 | 5 个槽位各显示哪条文字/由哪个事件触发 |
| 入口是 TWorldInterface → TFeedbackTextManager → List[0..4] | 列表顺序/长度是否就是索引键；追加第 6 项会怎样 |
| 类不是 TGfxDescriptor 派生；有 native 两实例类 | 哪个槽位走 TFeedbackLabelInstance、哪个走 Simple |
| TFeedbackLabelInstance::update 读 Initial/Final/UseInputColor 并插值 | FadeInTime/FadeOutTime 在哪读、是否秒、单位/曲线 |
| 构造器读 TotalTime 给计时器；构造器全字段清零 | TotalTime 与 alpha 的精确公式 |
| UseInputColor 非 0 时使用实例 +0xe4 的颜色（mode=2） | 「input color」的来源/颜色语义；是否覆盖描边/渐变 |
| UI3DLayer/LabelReferentiel 传基类构造；TextTypeface/TextStyle/ParagraphStyle 送文字设置 | TRAN 61/204 的解析结果与可替换值；#113607 的字段语义 |

## 5. 怎么用 / 怎么改（编辑器与拼装）

1. **找到它**：不要在 `/unit` 的模块表里找。走全局 UI 链：`TWorldInterface #115030 → FeedbackTextManager → TFeedbackTextManager #115033 → FeedbackDescriptors[0..4]`。5 个对象的 id 是 `113608, 113611, 113613, 113615, 113617`；都没有名字，不能按名搜索。对象页可按 `TWorldInterface > TFeedbackTextManager > TFeedbackLabelDescriptor` 的面包屑展示。
2. **改外观（推荐首选）**：改 `TextStyle` 目标（#113609/#113612/#113614/#113616/#113618）的 `FontSize / ColorUp / ColorBottom / ColorStroke / Stroke / AllowSmallFont`。五个样式各只有 1 条入边 → 改哪个只影响哪个槽位。最保险：clone `TTextStyle` → 改 clone → 把该 descriptor 的 `TextStyle` 重指。
3. **改时长/位移动画**：只改同对象的 Float32 字段，小步测试：
   - `TotalTime`（全部 5 条）：5.0 / 3.0 / 2.5 / 3.5 / 2.5；
   - `FadeOutTime`（3/5 有）与 `FadeInTime`（仅 #113615=0.5）：缺的槽位要**显式加字段**；
   - `InitialOffset`（仅 idx0/1=10）与 `FinalOffset`（5/5）：`InitialOffset` 缺省时 idx2–4 只靠 `FinalOffset` 的 meaning 未证（若走 dynamic 实例则 0→Final）。
4. **改颜色来源**：`UseInputColor` 三真两缺。想固定用 TextStyle 的颜色 → 改 False 或删字段；想用触发方输入色 → 加 True。输入色是什么未证，先做 T-FBL-04。
5. **共享件先 clone**：#113598（段落样式，7 个引用者 → 城市/山脉也吃）必须先 `clone TParagraphStyle` 再改反馈槽位指针；#113607（5 条反馈共用）只改一条也要先 clone。TRAN 61（Zoom12bis）由 13 个标签描述符共用，改 token 影响面更大。
6. **加/删/重排槽位**：clone `TFeedbackLabelDescriptor`（+ 必要时 clone 独享 TTextStyle）；把克隆件 id 插入 `#115033.FeedbackDescriptors` 的对应位置。先备份 everything.ndfbin；重排/追加/删除的行为未测（T-FBL-07）——顺序/长度可能是引擎取槽位的键，别在正式包上直接试。
7. **写完怎么校验**：用既有 `core` 的 NDF 读/校验路径确认对象声明属性仍在 11 个内（严格 schema：越界属性会报错）；ObjectReference 写 `@id`、TRAN 不能写 `@id`。跑 `core\ndf_explore.py object 113608` 对照本档逐字段值。

## 6. 坑（浓缩版）

1. **不是 TGfxDescriptor**：基链是 `TBaseClass` 一路的 TWeakAndRefCountable 家族；你改 `TGfxDescriptor` 的 `SousElements`/`ViewVariantDescriptor` 与这 5 条无关。
2. **无名字**：5 个都 `None`；`_ShortDatabaseName`/`ClassNameForDebug` 都是空。按链或 id 访问。
3. **列表是唯一入口**：5 条入边全来自 #115033 的 List[5]；重排/增删未测，可能错位或越界。
4. **#113598 跨界共享（7 处）**：段落下调对齐会同时改城市/山脉标签。要改先 clone。
5. **TRAN 61 不是独占**：13 个标签描述符共用；TRAN 204 是唯一本类独占的 token 但语义未证。
6. **稀疏 ≠ 0**：`FadeOutTime 3/5、InitialOffset 2/5、UseInputColor 3/5、FadeInTime 1/5`；不过 EXE 构造器 `0xe3cce0` 确实把全部字段清 0（NDF 加载后默认值未实机）。
7. **FadeInTime 同名碰撞**：`TUniteBehaviourDescriptor.FadeInTime`（372 个实例）是另一个类的字段，和本类无关。
8. **单位未证**：TotalTime 可能秒；Offset 可能是像素/UI 单位，update 对值取负（暗示向上）。别把 200/1000 当确定像素；先小步。
9. **UseInputColor 的含义**：是「用调用方传入的输入色」的切换，不是描边开关；输入色来源未知。
10. **FadeIn/FadeOut 无读取点**：本轮静态反汇编没找到 +0x24/+0x28 的读取指令，只有字段名/注册/清 0 构造器；别把它们当已证。
11. **不是单位模块**：不要加入 `Modules`、不要找 `ControllerName/InitStage`；`core/deep_clone.CLONE_CLASSES` 不含本类。
12. **EXE 没有隐藏字段**：11/11 与 NDF 一致；严守 schema，不要加未声明属性。

## 7. 测试规格（全部 `not_run`；由 lead 的统一测试通道执行，子 Agent 不启动游戏）

| id | 实验 | 判读 |
|---|---|---|
| **T-FBL-01** | 槽位→文案映射：备份后逐个把 5 个独享 TextStyle 染成不同高辨识纯色（或单改时只染一个）；进游戏触发各种反馈浮字并截图。**UseInputColor=True 的 idx0/2/4 可能不吃 TextStyle 色，优先先用 idx1/#113612、idx3/#113616 两条 False 的识别。** | 恰好一条浮字变色 → 得 index→文案/事件；5 条都变/都不变 → 另有覆盖色或非此链。 |
| **T-FBL-02** | 只改 #113608.TotalTime 5.0→1.0（一组）/→10.0（另一组）；固定画质/分辨率录屏，量该浮字从出现到消失的时间，与原版 5.0 对照。 | 消失时间随 TotalTime 近线性缩放 → 总存活秒数成立。 |
| **T-FBL-03** | (A) #113608.FinalOffset 200→400（InitialOffset 仍 10），比终点高度；(B) 给 #113613 显式加 InitialOffset=10.0、FadeInTime=0.5、FadeOutTime=1.5（TotalTime=2.5）；(C) #113615.FadeInTime 0.5→0/删，看首帧。 | FinalOffset 增大→位移变大；B 开始位移/淡入淡出→缺字段=0 可补；只改 FinalOffset 不变→可能走 simple 实例（只读 InitialOffset）；C 首帧变不透明→淡入成立。 |
| **T-FBL-04** | #113617（True）→False/删，保留灰渐变 TextStyle；#113615（缺省 False）→True；触发多种反馈，比较文字颜色与触发方/事件的关系。 | True 时颜色随触发变化、False 时固定为 TextStyle → 字段成立；再据多种触发对象判断颜色来源（伤害/玩家/阵营…）。 |
| **T-FBL-05** | clone #113598→g_ps（先避免影响城市/山脉），g_ps.Alignment=0/2，把 #113611（idx1）的 ParagraphStyle 重指 g_ps；对照只给 idx0 的 #113610 加 Alignment=0/1/2。 | 对齐随 Alignment 变→记下值→方向；都不变→可能单行/宽度短或另有默认。 |
| **T-FBL-06** | clone #113607→g_ref，PostTranslate (0,0,1000)→(0,0,2000) 或 500，重指 #113608.LabelReferentiel；另组补 PreTranslate=(0,-50,0)（其余 3 个变换的既有值）。 | 浮字屏幕高度/锚点随 z 变→PostTranslate 是位置偏移；不变→被相机/锚点覆盖。 |
| **T-FBL-07** | 组 A：FeedbackDescriptors 的第 1、2 项指针互换（#113611↔#113613 对调，对象不动）；组 B：clone #113608 追加为第 6 项；组 C：删 1 项变 4。每组单独备份。 | A：若文字/样式随 index 换→引擎按固定下标取；B/C 看是否报错/崩溃/越界 → 长度是否必须 5（RTTI 的 evector property traits 表明 List 本可改，引擎用法未证）。 |
| **T-FBL-08** | clone #113608→g_desc 并让列表第 0 项指它：(A) g_desc.UI3DLayer 改 TRAN[64] UI3DLayer_Wargame；(B) g_desc.TextTypeface 改 TRAN[66] Typeface3D_Title_CompensatePostProcess。每次单变量。 | A：浮字在特定缩放/层级才出现→UI3DLayer 是层/档位；B：字形变化→TextTypeface 是字体 token；都不变→弱绑定或需配套场景资源。 |

（完整 `what` 见 JSON `tests`；全部 `status=not_run`、`result` 写明未启动游戏与判读。）

## 8. 不确定项 / open_questions（摘要）

1. **槽位→文案/事件未知**：5 个对象没有文字、LocalisationHash、名字或枚举；数据层无 index→文本映射（T-FBL-01）。
2. **索引机制未知**：`FeedbackDescriptors` 是 List[5]；引擎按固定下标、按遍历、还是别的键？重排/追加/删除会怎样（T-FBL-07）。
3. **两个实例类的分工未知**：`TFeedbackLabelInstance`（动态偏移+逐帧插值）vs `TSimpleFeedbackLabelInstance`（只用 InitialOffset、一个绘制字节固定 0xFF、无 fade）——哪些槽位/何时用？descriptor vtable 的 `0xe3b5e0`/`0xe3b890` 两个工厂的调用点未找到。
4. **FadeInTime/FadeOutTime 的读取点未定位**；缺字段是否真按构造器清零的 0 生效；单位是否秒。
5. **TotalTime 的精确公式**：构造器送 0x7c5640 计时器；update 里 `[esi+0xdc]/[esi+0xe0]` 与 0x7caac0 的进度/alpha 曲线未反编译透。
6. **Offset 的单位与方向**：像素？UI 单位？屏幕空间还是世界 z？update 取负（推断向上）未实机；simple 变体是否真的忽略 FinalOffset。
7. **UseInputColor 的 input color 是什么/从哪来**（伤害色/玩家色/阵营色/准星色？），是否覆盖渐变与描边；实例 `+0xe4` 由 `[ebx+0x14]` 写入但上游未追。
8. **TextTypeface=TRAN[204] Scene_2D_Interface** 与 **UI3DLayer=TRAN[61] Zoom12bis** 的 TRAN 名称与字段名不一致（场景名 vs 字体/层）；TRAN 是全局标识符表，解析机制与可替代值未知。
9. **#113607 TModernWarfareLabelTransformation 的字段语义/单位**：Camera=DefaultWorld、Scene2D=Fx_Deplacement_Boat_Front、ScalePerAltitudeConstReso=1.5、ConstnessFactor=0.5、PostTranslate z=1000、为什么没有其它 3 个实例的 PreTranslate=(0,-50,0)。

10. **ParagraphStyle Alignment=1 的枚举义**与空对象 #113610 的默认对齐；改 #113598 对城市/山脉标签的实际影响。
11. **谁触发这套浮字**：TFeedbackTextManagerImpl 是 TSynchronisationItem3D 派生但未追调用方；哪些事件、是否所有 5 条都启用、是否还有占位槽位未知。
12. **同名 Feedback 系列是否共用渲染器**：TCurrentSelectionFeedbackManager / TCurrentProductionFeedbackManager / TUIWargame2TacticalShootingFeedbacksResource / TTacticalShootingFeedbacksResource 与本类没有对象引用关系；是否共用未证。
13. **范围**：只扫 `data/ndf/everything.ndfbin`；其它 ndfbin（UI/场景/补丁）是否还有本类实例或第二个 TFeedbackTextManager 未查。
14. **为什么是 5**：idx2/idx4 只差字号；idx0/1 有 InitialOffset 而 2/3/4 缺 —— 是类别差异、历史遗留还是占位？追加第 6 槽是否越界？克隆对象是否需同步 TOPO 标志？未测。

## 9. 来源与复核（本轮查过的）

| 来源 | 用途/结论 |
|---|---|
| [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2–§3 | 深度档案字段规格；只读边界 |
| `data/reports/schema_reference.json` L22763 起 | 本类 objects=5、11 props 的 used/total/fill/samples；本轮逐字段回读一致 |
| `docs/UNIT_SCHEMA.md` L434、L444、L591 | 类-属性汇总行；TWorldInterface L588 附近 / TFeedbackTextManager L591 |
| [docs/modules/deep/TTextStyle.md](TTextStyle.md) L237–250、L354–366、L519–524；[TTextStyle.json](../../../data/modules/deep/TTextStyle.json) | 5 个 Feedback TTextStyle 的逐字段值；5 条 Feedback 的已经点名 |
| [docs/modules/deep/TGfxDescriptor.md](TGfxDescriptor.md) | 同名易混：TGfxDescriptor(25) 不是本类父类；无引用关系 |
| `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285 | 唯一直接点名本类的社区/仓库文档：3D 浮动标签族含 `TFeedbackLabelDescriptor`(5) |
| `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/{visuals,text-settings,interface}.md` | 通读；无 Feedback/Label 浮字字段级条目（0 命中） |
| `archive/shelved/reverse_engineering/re_rtti.txt` L6945–6950、L6963、L6973、L6978、L10061–10063 | RTTI 名与 `evector<refptr<TFeedbackLabelDescriptor>>` property traits |
| `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）+ `re_xrefs.pkl` | 只读 pefile/capstone：类工厂/构造器/字段注册/vtable/update（地址见 §4 与 JSON `exe_evidence`） |
| `docs/modules/00-overview.md`、`docs/modules/03-visual.md` | grep `Feedback` **0 命中**（旧浅层无资料） |
| `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4、`docs/SCHEMA_AUDIT.md` §6 | TRAN 是全局标识符表（16,219 条），不是人类可读本地化文本；本地化走 `.dic` + LocalisationHash |
| Web（2026-12-21） | 搜 `"TFeedbackLabelDescriptor" Wargame Red Dragon`、`"TFeedbackTextManager" FeedbackDescriptors`、Wargame feedback label descriptor modding：无字段级命中（仅通用 WGRD 页面/无关 UI），未采信 |

**复核数字**：想重算只需 `core/ndf.py` 读 `data/ndf/everything.ndfbin`，按类名找 5 个对象、打印 props，并对 `TFeedbackTextManager #115033` 的 `FeedbackDescriptors` 逐项取对象 id；本档全部数字均由此得到（脚本在 `%TEMP%\fb_*.py`，未入库、未改其它文件）。
