# TCityLabelDescriptor · 城市标签描述符（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/数量/全部取值/引用/共享 + EXE 类工厂、构造器、字段注册、vtable、update 字段读取均已只读复算；视觉/界面归属/距离单位未实机）
> 作者 `deep-citylabel` ｜ 更新 2026-12-22
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN）＋ `data/reports/schema_reference.json` ＋ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；imagebase `0x400000`）只读静态分析 + `archive/shelved/reverse_engineering/re_xrefs.pkl`。
> 机器可读版：[`data/modules/deep/TCityLabelDescriptor.json`](../../../data/modules/deep/TCityLabelDescriptor.json)
> **未启动游戏、未改 NDF、未改 EXE。** 机器复算用 `%TEMP%\city_*.py`；只写了本档案与同名 JSON。

---

## 0. 一句话

**TCityLabelDescriptor 是战略地图上“城市名”3D 标签的 2 套全局风格记录**：`#113594` 与 `#113600` 都 top-level、0 入边、无名字、无文本字段。二者共用 `LabelManager #113595`、`LabelDrawer #113596`、`LabelReferentiel #113590`（`CityLabelReferentiel`）、`ParagraphStyle #113598`、`Camera TRAN[3]` 与 `FadeTime=0.5`；只在 `TextStyle`（#113597 16 号白字 vs #113601 20 号灰渐变+描边）、`TextTypeface`（`TRAN[199] TIR_Missile` vs `TRAN[202] FX_Tir_bombe`）与 `MaxDistance`（**340000 vs 2147483648**）三处不同。

| 问题 | 结论 |
|---|---|
| 它是什么 | 城市名 3D 标签的全局描述符（旧 TText3D 标签系统）：管理/绘制器引用、变换参照系、字体+文字+段落样式、相机、淡入淡出时间、最大距离 |
| 实例 / 声明属性 | **2**（#113594、#113600） / **9**（prop id 1463–1471） |
| 填充 | **18/18 = 100%**（每个字段 2/2） |
| 名字 / 顶层 | **0/2** 有 ClassNameForDebug、**0/2** 有 _ShortDatabaseName；2/2 `top=True` |
| 谁引用它 | **0 条 ObjectReference 入边**（全库 126,019 对象递归扫描；无 List/Map 容器持有） |
| 它引用谁 | 每实例 5 个 ObjectReference（manager、drawer、referentiel、TextStyle、ParagraphStyle）+ 2 个 TRAN（TextTypeface、Camera）；两实例去重后 6 个 ObjectReference 目标 |
| 全对象闭包 | **13 个对象 / 15 条 ObjectReference 边**（从 2 个 descriptor 出发沿 ObjectReference 递归） |
| 共享 | #113595×3、#113596×3、#113590×2、#113598×7；子节点 #113591×2、#113592×2、#113494×3、#113593×1；TextStyle 各 1 |
| 单位可达 | **不在** Unit_T34_85M #19914 的 **295** 对象前向闭包（420 条 OR 边）里，交集 0 |
| 引擎怎么用它 | vtable[10] `0xdedcc0` 创建 `TCityLabelInstance`（0x100 B，ctor `0xdecba0`）；实例 update `0xdee630` 用 Camera 算距离 → 和 MaxDistance 比较 → 淡入淡出 → LabelReferentiel.apply → LabelDrawer 绘制 |
| 最大坑 | 不是单位模块；两实例共享大量对象；`MaxDistance=2147483648.0` 是 2^31（≈无限远候选）；FadeTime 是计时器时长不是 alpha；TextTypeface 是 TRAN 下标且名字像 FX；两实例无文本、无入边 |

---

## 1. 它做什么 / 不是什么

### 1.1 在 3D 标签系统中的位置

`TCityLabelDescriptor` 是“城市名”的 3D 标签描述符。它和另外 4 类 3D 标签描述符是兄弟（各管一摊文字），但实现路线不完全相同：

| 类 | 实例数 | 标签对象/参照系 | C++ 基链 / 备注 |
|---|---:|---|---|
| **TCityLabelDescriptor** | **2** | `LabelReferentiel → TLabelTransformationComposition #113590` | **TCityLabelDescriptor → TText3DDescriptorAbstract → TBaseClass → …（不是 TGfxDescriptor）** |
| `TMountainLabelDescriptor` | 1（#113604） | → TLabelTransformationComposition #113602 | 13 个属性；多 `MinDistance`、`SymbolSize`、`SymbolBorderSize`、`UICadreDrawer`；共享 city 的管理器/绘制器/段落样式 |
| `TFeedbackLabelDescriptor` | 5 | → TModernWarfareLabelTransformation #113607 | 屏幕反馈浮字；11 个属性（`TotalTime/FadeOutTime/FadeInTime/InitialOffset/FinalOffset/UseInputColor`）；5 条全走现代变换，**不经过** TLabelTransformationComposition |
| `TDebugLabelDescriptor` | 4 | 3 个 TModernWarfare… + 1 个 composition #113489 | top=False（非顶层）；`Typeface`（不是 TextTypeface）等 10 属性；无 Camera/MaxDistance |
| `TRuseChronoLabelDescriptor` | 4 | → composition #18604 / #18609 | 计时标签；有 `FadeDuration`（不是 FadeTime）、`VisibilityRange`、`TextStyleName/Timer` 等 12 属性 |

本类在 C++ 侧继承 **`TText3DDescriptorAbstract`**（RTTI 类层级 8 项，详见 §4.1），
对应的源生实例类是 **`TCityLabelInstance`**（`TText3DInstanceAbstract → TDeprecatedLabelInstance → …`，
类名里带 “Deprecated” 提示它是旧标签系统）。它**只帮助**把文字画成 3D 浮动标签，
和单位属性、T-34 的模块表无关（T-34 闭包交集 0）。

### 1.2 不是什么（容易混淆的邻居）

| 对象/类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。Unit_T34_85M #19914 的 295 对象闭包 ∩ 本类闭包 = 0；全库没有 unit/module/depiction 引用本类或它引用的对象（共享的段落样式/管理器除外，均只被其他标签类引用）。 |
| **TGfxDescriptor** | **不是**它的基类。RTTI 基链是 TCityLabelDescriptor → TText3DDescriptorAbstract → TBaseClass → …；没有 UI3DLayer/TextureDrawer 等 GFX 字段。 |
| **TLabelTransformationComposition / TLabelTransformPostTranslate 等** | 只是本类 `LabelReferentiel` 指向的**子对象**（#113590 内有 4 个步骤）；参数（Translation 等）全在子对象，不在本类。 |
| **TTextStyle / TParagraphStyle / TTextStyle 等** | 本类字段指向的叶子对象，由别的深度档案详细分析；本档只列与城市标签相关的值。 |
| **TMountainLabelDescriptor** | 兄弟类，字段相似但更多（13 个）；共享管理器/绘制器/段落样式/部分变换子对象；其 MaxDistance=270000、FadeTime=0.5、TextTypeface=202（同 #113600）。 |
| **TFeedbackLabelDescriptor** | 另一类（HUD 反馈浮字）；不走本类的 composition，有 TotalTime/FadeIn/FadeOut/偏移，无 Camera/MaxDistance。共用 #113598 段落样式（4 条反馈用它）。 |
| **TLabelManager #113595 / TLabelDrawer #113596** | 城市和山标签共用的**全局单例对象**（各只有 1 个实例）；不是本类成员。 |
| **TextTypeface** | 是 `TransTableReference`（TRAN 表下标），**不是** ObjectReference、不是字体文件路径。 |
| **城市名文本 / 城市位置 / 城市数据** | 不在本类。9 个字段没有任何 `WideString/TableString/LocalisationHash` 或坐标字段。 |

### 1.3 引用图（对象页面式）

```text
TCityLabelDescriptor #113594 (top=True, 0 入边)          TCityLabelDescriptor #113600 (top=True, 0 入边)
 ├─ LabelManager    → TLabelManager #113595 ──────────────────────────── 共用（3 入边，含山 #113604）
 ├─ LabelDrawer     → TLabelDrawer #113596 ───────────────────────────── 共用（3 入边，含山 #113604）
 ├─ LabelReferentiel→ TLabelTransformationComposition #113590 CityLabelReferentiel ← 共用（2 入边）
 │      Transformations[0] → TLabelTransformFaceCam #113591 {Camera=TRAN[3]}
 │      Transformations[1] → TLabelTransformPixelConstant #113592 {Camera=TRAN[3], Scene2D=TRAN[192]}
 │      Transformations[2] → TLabelTransformPostTranslate #113593 {Translation=(0,0,18000)}
 │      Transformations[3] → TLabelTransformScaleAsInterface #113494 (0 字段)
 ├─ TextStyle       → TTextStyle #113597 (16.0 白)        / #113601 (20.0 灰渐变+描边)
 ├─ ParagraphStyle  → TParagraphStyle #113598 {Alignment=1} ───────── 共用（7 入边）
 ├─ TextTypeface    → TRAN[199] TIR_Missile              / TRAN[202] FX_Tir_bombe
 ├─ Camera          → TRAN[3] DefaultWorld ──────────────────────────── 同 token
 ├─ FadeTime        = 0.5                                 / 0.5
 └─ MaxDistance     = 340000.0                            / 2147483648.0

TLabelDrawer #113596 ─ RenderLayersManager → TLabelRenderLayersManager #113599
                          {RenderLayerArray=TRAN[201], Camera=TRAN[3]}
                     ─ ShaderDescriptorTextureColorOverlay = TRAN[200]
```

> `LabelManager`、`LabelDrawer`、`LabelReferentiel`、`ParagraphStyle`、`Camera`、`FadeTime` 六项完全一致；`TextTypeface`、`TextStyle`、`MaxDistance` 三项分别不同。

---

## 2. 数据画像

### 2.1 类声明

- 类索引 **255**；**2 个实例**；0 个 `ClassNameForDebug`；0 个 `_ShortDatabaseName`；2/2 top-level。
- **9 个声明属性**（括号内为 `n.properties` 的 prop id；NDF 声明顺序）：

| # | prop id | 属性 | NDF 类型 | 填充 | 样本 / 全部值 |
|---:|---:|---|---|---|---|
| 1 | 1463 | `LabelManager` | ObjectReference | 2/2 | → TLabelManager #113595（两实例同） |
| 2 | 1464 | `LabelDrawer` | ObjectReference | 2/2 | → TLabelDrawer #113596（两实例同） |
| 3 | 1465 | `LabelReferentiel` | ObjectReference | 2/2 | → TLabelTransformationComposition #113590（同） |
| 4 | 1466 | `TextTypeface` | TransTableReference | 2/2 | TRAN[199] TIR_Missile / TRAN[202] FX_Tir_bombe |
| 5 | 1467 | `TextStyle` | ObjectReference | 2/2 | → TTextStyle #113597 / #113601 |
| 6 | 1468 | `ParagraphStyle` | ObjectReference | 2/2 | → TParagraphStyle #113598（同） |
| 7 | 1469 | `Camera` | TransTableReference | 2/2 | TRAN[3] DefaultWorld（同） |
| 8 | 1470 | `FadeTime` | Float32 | 2/2 | 0.5 / 0.5 |
| 9 | 1471 | `MaxDistance` | Float32 | 2/2 | 340000.0 / 2147483648.0 |

- 两实例均**恰好 9 个属性、无缺省、无越界属性** → 合计 **18/18 次使用**；与 `data/reports/schema_reference.json` 的 `objects=2`、9 个 prop 的 `used=2,total=2,fill=1.0` 及 samples 完全一致。
- schema_reference 的 9 行是按属性名字排序的（Camera…TextTypeface），不是 NDF 声明顺序。`docs/UNIT_SCHEMA.md` L485 中那一行只列 6 个 key 字段，是缩写，**不是**完整属性清单。

### 2.2 两个实例全值

| 字段 | #113594 | #113600 | 是否相同 |
|---|---|---|---|
| class / top / props | TCityLabelDescriptor / top=True / 9 | TCityLabelDescriptor / top=True / 9 | — |
| LabelManager | → TLabelManager #113595 | → TLabelManager #113595 | 同 |
| LabelDrawer | → TLabelDrawer #113596 | → TLabelDrawer #113596 | 同 |
| LabelReferentiel | → TLabelTransformationComposition #113590 | → #113590 | 同 |
| **TextTypeface** | **TRAN[199] TIR_Missile** | **TRAN[202] FX_Tir_bombe** | **不同** |
| **TextStyle** | **→ TTextStyle #113597** | **→ TTextStyle #113601** | **不同** |
| ParagraphStyle | → TParagraphStyle #113598 | → TParagraphStyle #113598 | 同 |
| Camera | TRAN[3] DefaultWorld | TRAN[3] DefaultWorld | 同 |
| FadeTime | 0.5 | 0.5 | 同 |
| **MaxDistance** | **340000.0** | **2147483648.0** = 2^31 | **不同** |

**属性数分布**：两个对象均为 9 属性（没有 10+ 或更少）。**值分布**：LabelManager/LabelDrawer/LabelReferentiel/ParagraphStyle/Camera/FadeTime 是 2 份同值；TextTypeface/TextStyle/MaxDistance 各 1+1。**无 `_ShortDatabaseName`、无 ClassNameForDebug、无字符串/本地化/坐标字段。**

### 2.3 两个 TextStyle 的实际内容（供改色/字号）

| 对象 | FontSize | ColorUp | ColorBottom | ColorStroke | Stroke | AllowSmallFont | 被谁引用 |
|---|---:|---|---|---|---|---|---|
| **#113597** | 16.0 | (255,255,255,255) | (255,255,255,255) | (0,0,0,255) | **缺省**（native 0 → 推测 False） | 缺省 | #113594.TextStyle（1） |
| **#113601** | 20.0 | (240,240,240,255) | (120,120,120,255) | (0,0,0,255) | **True** | 缺省 | #113600.TextStyle（1） |

- 颜色按 `(R,G,B,A)` 写；通道顺序未在本轮反编译验证（T-TEXTSTYLE-01）。
- #113597 是 16 号白色纯色字（没有描边）；#113601 是 20 号竖向 240→120 灰渐变 + 黑色描边（`Stroke=True`）。两者都**无** `AllowSmallFont`。
- `#113598`：`Alignment=1`，`VerticalAlignment` 缺省（native 0）。T-PARAGRAPHSTYLE 推断 1=Center、0=Left；未实机。它被 **7** 个对象引用：本类 ×2、山 #113604、反馈 #113611/#113613/#113615/#113617。

### 2.4 出边 / 入边 / 闭包

**直接 ObjectReference 出边（每实例 5 条，共 10 条）**：

| 属性 | #113594 → | #113600 → | 去重后的目标 |
|---|---|---|---|
| LabelManager | #113595 | #113595 | TLabelManager #113595 |
| LabelDrawer | #113596 | #113596 | TLabelDrawer #113596 |
| LabelReferentiel | #113590 | #113590 | TLabelTransformationComposition #113590 |
| TextStyle | #113597 | #113601 | TTextStyle #113597、#113601 |
| ParagraphStyle | #113598 | #113598 | TParagraphStyle #113598 |

另有每实例 **2 个 TRAN 引用**（TextTypeface、Camera）→ 两实例合计 4 个 TRAN 值（199/202 + 3/3）。
`LabelDrawer #113596` 还有一个 `RenderLayersManager → #113599`（1 条）与 4 个 Transformations 列表项（→ #113591/#113592/#113593/#113494）进入闭包。

**全 ObjectReference 闭包**：**13 个对象 / 15 条 OR 边**：

- ids：`113494, 113590, 113591, 113592, 113593, 113594, 113595, 113596, 113597, 113598, 113599, 113600, 113601`
- 15 边 = 10（2 描述符×5）+ 4（#113590 的 Transformations）+ 1（#113596→#113599）。
- 闭包内其余 11 个对象的全值：

| id | 类 | 全部字段 |
|---:|---|---|
| 113595 | TLabelManager | SceneForCallbacks=TRAN[1] M3D；Camera=TRAN[3] DefaultWorld；SortLabelsMode=1 |
| 113596 | TLabelDrawer | RenderLayersManager→#113599；ShaderDescriptorTextureColorOverlay=TRAN[200] PropulsionOn_Missile_Selector |
| 113599 | TLabelRenderLayersManager | RenderLayerArray=TRAN[201] PropulsionOff_Missile_Selector；Camera=TRAN[3] DefaultWorld |
| 113590 | TLabelTransformationComposition | `_ShortDatabaseName="CityLabelReferentiel"`；Transformations=[#113591,#113592,#113593,#113494] |
| 113591 | TLabelTransformFaceCam | Camera=TRAN[3] DefaultWorld |
| 113592 | TLabelTransformPixelConstant | Camera=TRAN[3] DefaultWorld；Scene2D=TRAN[192] Fx_Deplacement_Boat_Front |
| 113593 | TLabelTransformPostTranslate | Translation=(0.0, 0.0, 18000.0) |
| 113494 | TLabelTransformScaleAsInterface | （0 个声明属性） |
| 113597 | TTextStyle | FontSize=16.0；ColorUp=ColorBottom=(255,255,255,255)；ColorStroke=(0,0,0,255) |
| 113598 | TParagraphStyle | Alignment=1 |
| 113601 | TTextStyle | FontSize=20.0；ColorUp=(240,240,240,255)；ColorBottom=(120,120,120,255)；ColorStroke=(0,0,0,255)；Stroke=True |

**入边：0。** 对 126,019 个对象的全部属性值递归扫 `ObjectReference` / `List` / `MapList` / `Map`，指向 #113594 / #113600 的边为 **0**；也没有 `TList`/`TWorld*` 容器指向它们。两者都 `top=True`，推测引擎按 top-level 的类枚举实例化（和山/反馈/RuseChrono 顶层描述符一样），**具体入口/顺序未证**。

**T-34**：`Unit_T34_85M #19914` 的 295 对象前向闭包（420 条 OR 边）与本类及 13 对象闭包 **交集 0**（本档重算）。任意 `TUnite*` / `TModule*` 也没有指向本类。

### 2.5 共享表（改前先 clone）

| 对象 | 类 | 入边 | 引用者（#id） | 在本类里的角色 |
|---:|---|---:|---|---|
| 113595 | TLabelManager | **3** | #113594、#113600、#113604 | LabelManager（两实例共用；山也用） |
| 113596 | TLabelDrawer | **3** | #113594、#113600、#113604 | LabelDrawer（两实例共用；山也用） |
| 113590 | TLabelTransformationComposition | **2** | #113594、#113600 | LabelReferentiel（两城共用） |
| 113598 | TParagraphStyle | **7** | #113594、#113600、#113604、#113611、#113613、#113615、#113617 | ParagraphStyle（两城+山+4反馈） |
| 113591 | TLabelTransformFaceCam | 2 | #113590、#113602 | 城市/山 composition[0] |
| 113592 | TLabelTransformPixelConstant | 2 | #113590、#113602 | 城市/山 composition[1] |
| 113593 | TLabelTransformPostTranslate | 1 | #113590 | 城市专用 Translation z=18000（但两城共享） |
| 113494 | TLabelTransformScaleAsInterface | 3 | #113489、#113590、#113602 | 城市/debug/山 composition 尾步 |
| 113597 | TTextStyle | 1 | #113594 | #113594 独有 TextStyle |
| 113601 | TTextStyle | 1 | #113600 | #113600 独有 TextStyle |
| 113599 | TLabelRenderLayersManager | 2 | #113596、#113605（TUICadreDrawer） | 经 LabelDrawer 的 RenderLayersManager |

> 换句话说：**“两套城市标签共用”的有 #113595/#113596/#113590/#113598；其中 #113595/#113596 还多给山用，#113598 还多给 4 条反馈用。** 真正能安全单改的只有 `TextStyle`（各自 1 入边）、`TextTypeface`、`MaxDistance`、`FadeTime`（后三者是值/TRAN，不是可变共享对象）。

### 2.6 近亲对比（只列与本类相关的）

| 类 | 实例 | LabelReferentiel | 字体/文字 | Fade/时间 | 距离 | 其它 |
|---|---:|---|---|---|---|---|
| TCityLabelDescriptor | 2 | 都是 TLabelTransformationComposition #113590 | 199 / 202；TextStyle 113597 / 113601 | FadeTime 0.5 ×2 | 340000 / 2147483648 | 9 属性；top=True |
| TMountainLabelDescriptor | 1 (#113604) | → #113602 | 202；TextStyle #113606 | FadeTime 0.5 | MinDistance=6000；MaxDistance=270000 | 13 属性；SymbolSize=(15,13,0)；SymbolBorderSize=1.0；UICadreDrawer→#113605；top=True |
| TFeedbackLabelDescriptor | 5 | 全部→TModernWarfareLabelTransformation #113607 | 204 全部；TextStyle 5 个不同 | TotalTime/FadeInTime/FadeOutTime/InitialOffset/FinalOffset | 无 | 11 属性；top=True；不经过 composition |
| TDebugLabelDescriptor | 4 | 3×ModernWarfare + composition #113489 | Typeface 194；TextStyle 3 个不同 | 无 | 无 | top=False；10 属性；有 UI3DLayer/TextureBG |
| TRuseChronoLabelDescriptor | 4 | composition #18604/#18609 | TextTypefaceName/Timer 等 | FadeDuration 0.5 | 有 VisibilityRange（TRAN） | top=True；12 属性；TextStyleName/Timer |

---

## 3. 声明字段逐项（全部 9 个）

> 类型以 NDF/schema 为准。native 偏移来自 EXE 字段注册（见 §4.2）；“典型值”只列本类 2 个实例（所有字段都 2/2 填充，没有稀疏）。

### 3.1 `LabelManager`（ObjectReference；pid 1463；2/2；native +0x0c）

- **含义**：标签管理器引用。`TCityLabelDescriptor` vtable[10] `0xdedcc0` 创建 `TCityLabelInstance` 时把 `desc+0x0c` 包成 `&LabelManager` 交给实例构造器 `0xdecba0`；构造器（`0xdecbcd`）再把它交给基类 `0xe5e7e0`。目标 `#113595` 是全库唯一 `TLabelManager`（top=True，无名字）：`SceneForCallbacks=TRAN[1] M3D`、`Camera=TRAN[3] DefaultWorld`、`SortLabelsMode=1`。
- **典型值**：2/2 → **#113595**；它的入边恰 3 条：#113594、#113600、`TMountainLabelDescriptor #113604`。
- **改法/坑**：共享单例；改 `SortLabelsMode`/`Camera`/`SceneForCallbacks` 会同时影响两套城市标签和山标签。要隔离先 clone #113595 再重指目标 descriptor（新增管理器是否被引擎采用未知）。不要把它当可自由改的每标签字段。

### 3.2 `LabelDrawer`（ObjectReference；pid 1464；2/2；native +0x10）

- **含义**：标签绘制器引用。实例 `update 0xdee630` 在变换后经 `desc+0x10` 取到 #113596，再取 `[drawer+0x14]` 传给 `0xe63520`（绘制路径）。目标 `#113596` 是唯一 `TLabelDrawer`（top=True）：`RenderLayersManager→#113599 TLabelRenderLayersManager`（`RenderLayerArray=TRAN[201] PropulsionOff_Missile_Selector`、`Camera=TRAN[3] DefaultWorld`）；`ShaderDescriptorTextureColorOverlay=TRAN[200] PropulsionOn_Missile_Selector`。
- **典型值**：2/2 → **#113596**；入边 3：本类 ×2 + 山 #113604。#113599 还被 #113596 与 `TUICadreDrawer #113605` 共用（2 入边）。
- **改法/坑**：共享单例，改它会波及山标签；两个子字段都是渲染资源（对象/TRAN），视觉含义未实测。隔离先 clone #113596 再重指；不要直接改公共对象。

### 3.3 `LabelReferentiel`（ObjectReference；pid 1465；2/2；native +0x14）

- **含义**：标签参照系/变换管线（弱类型 ObjectReference）。`update` 在 `0xdee78d` 取 `desc+0x14`，`0xdee793` 调它的 `vtable+0x28`（apply）把变换作用在标签矩阵上。数据中两实例都指向 **#113590 `TLabelTransformationComposition`**（`_ShortDatabaseName=CityLabelReferentiel`），其 `Transformations` 有序 4 项：
  1. **#113591 `TLabelTransformFaceCam`** `{Camera=TRAN[3] DefaultWorld}`
  2. **#113592 `TLabelTransformPixelConstant`** `{Camera=TRAN[3] DefaultWorld, Scene2D=TRAN[192] Fx_Deplacement_Boat_Front}`
  3. **#113593 `TLabelTransformPostTranslate`** `{Translation=(0.0, 0.0, 18000.0)}`
  4. **#113494 `TLabelTransformScaleAsInterface`**（0 个声明属性）
- **典型值**：2/2 → **#113590**；入边恰 2（#113594/#113600）。后代入边：#113591/#113592 各 2（另一条属山 #113602）；#113593 只 1（本 composition）；#113494 共 3（也用于 debug #113489、山 #113602）。
- **改法/坑**：两套城市标签共用 #113590；要只改一条，先 clone #113590 与要改的叶子（#113593 只属城市，可 clone），换 `g_city_ref.Transformations[2]`，再把目标 `descriptor.LabelReferentiel` 重指。改 #113591/#113592/#113494 等跨类共享 children 会影响山/调试标签。该字段弱类型，别的 label 类可以指向 `TModernWarfareLabelTransformation`，但本类数据中没有这种用法。

### 3.4 `TextTypeface`（TransTableReference；pid 1466；2/2；native +0x18）

- **含义**：文字字体/字型标识（TRAN 下标，**不是对象**）。构造器 `0xdecc7b–0xdecc89` 把 `desc+0x18/+0x1c/+0x20` 一起传给 `0xe3d940`（文字设置调用），与 TextStyle、ParagraphStyle 同批生效。注意 TRAN 名称（`TIR_Missile`、`FX_Tir_bombe`、`ToVector`、`Scene_2D_Interface`）看起来像 FX/材质名，**不能按字面找字体文件**。
- **典型值**：#113594 = **TRAN[199] TIR_Missile**（全库仅这一处引用）；#113600 = **TRAN[202] FX_Tir_bombe**（另被 `TMountainLabelDescriptor #113604` 用作 TextTypeface，共 2 处）。同族 TextTypeface 还用 `TRAN[194] ToVector`（Debug）、`TRAN[204] Scene_2D_Interface`（Feedback）。
- **改法/坑**：写 TRAN 下标/名，不写 `@id`。可试把 199 与 202 互换（两值都已知有效）看字形是否变化；不要猜不存在的下标。#113600 的 202 与山标签共享 token，改字段只改本 descriptor 的槽值，不影响另一对象。

### 3.5 `TextStyle`（ObjectReference；pid 1467；2/2；native +0x1c）

- **含义**：文字外观叶子 `TTextStyle` 的指针；构造器把它与 TextTypeface、ParagraphStyle 一起传给 `0xe3d940`。`TTextStyle` 声明 6 字段：`FontSize`、`ColorUp`、`ColorBottom`、`ColorStroke`、`Stroke`、`AllowSmallFont`。
- **典型值**：
  - **#113594 → #113597**（独占，1 入边）：`FontSize=16.0`；`ColorUp=ColorBottom=(255,255,255,255)`；`ColorStroke=(0,0,0,255)`；`Stroke` 与 `AllowSmallFont` **缺省**（native 构造清 0 → 推测 False）→ 白字无描边。
  - **#113600 → #113601**（独占，1 入边）：`FontSize=20.0`；`ColorUp=(240,240,240,255)`；`ColorBottom=(120,120,120,255)`；`ColorStroke=(0,0,0,255)`；`Stroke=True`；`AllowSmallFont` 缺省 → 灰渐变描边大字。
- **改法/坑**：首选安全改法——直接改自己那份 TTextStyle（两对象各只被本 descriptor 指向，互不共享）。改 `FontSize` / `ColorUp` / `ColorBottom` / `ColorStroke` / `Stroke`；#113597 若要描边必须显式写 `Stroke=True`。新增样式先 clone TTextStyle 再把对应 `TextStyle` 槽重指克隆件。视觉语义未实机（T-TEXTSTYLE）。

### 3.6 `ParagraphStyle`（ObjectReference；pid 1468；2/2；native +0x20）

- **含义**：段落布局/对齐叶子 `TParagraphStyle` 的指针；构造器把它与 TextStyle、TextTypeface 一起传给 `0xe3d940`。目标 **#113598** 只有 `Alignment=1` 一个属性，`VerticalAlignment` 缺省（native 0）。
- **典型值**：2/2 → **#113598**；共有 **7** 条入边：本类 ×2 + 山 #113604 + 反馈 #113611/#113613/#113615/#113617。`Alignment` 全库只出现过 1（T-PARAGRAPHSTYLE 推测 = Center）；`VerticalAlignment` 缺省推测 0。
- **改法/坑**：本类共享面最广的叶子：改 `#113598.Alignment` 会同时影响 2 套城市标签、山标签、4 条反馈文字。必须 clone（如 `#113598→g_city_para`）再重指目标 `descriptor.ParagraphStyle`；写 Int32，不写 bool/字符串。

### 3.7 `Camera`（TransTableReference；pid 1469；2/2；native +0x24）

- **含义**：相机 TRAN 引用。`update 0xdee67e` 用 `desc+0x24` 找相机对象，在 `0xdee681/0xdee689/0xdee691` 读 `[obj+0x188]/[+0x18c]/[+0x190]` 三个 float 当作相机位置，再与标签矩阵位置求距离（`0xdee6e7 sqrtss`）后与 `MaxDistance` 比较（`0xdee6eb`）。它是可见距离判定用的相机。
- **典型值**：2/2 → **TRAN[3] DefaultWorld**（全库含 114 个 Camera 属性引用，此 token 最常见；本类闭包内的 #113595/#113591/#113592/#113599 的 Camera 也都是它）。
- **改法/坑**：不要动：默认世界相机 token 全库共享（114 次 Camera 属性引用）；换 token 会改距离判定所用的相机位置。想调可见距离请改 `MaxDistance`。

### 3.8 `FadeTime`（Float32；pid 1470；2/2；native +0x28）

- **含义**：淡入淡出计时器时长。构造器 `0xdecbff` 读 `[desc+0x28]`（`movss xmm0,[eax+0x28]`）作为第 1 参调 `0x7c5640`（`0xdecc0d`），初始化实例 `+0xe0` 的平滑计时器；该函数把 duration 存 `[+4]`、`1.0/max(duration,0.001)` 存 `[+8]`。`update` 在距离判定后把计时器方向字节置 1 或 0，并读取当前值；因此它是渐变**时长**而不是 alpha。
- **典型值**：**2/2 = 0.5**。全库只有 3 个名为 FadeTime 的字段对象：本类 2 个 + `TMountainLabelDescriptor #113604=0.5`，没有其他样本。
- **改法/坑**：按秒理解只是推断。直接改 Float32，0.5→2.0/3.0 观察过渡是否等比例变慢；`0x7c5640` 有 `max(v,0.001)` 底（0 被钳到 0.001，不会除零）。不要与 `TFeedbackLabelDescriptor` 的 `FadeInTime/FadeOutTime` 或 `TUniteBehaviourDescriptor` 的同名字段混淆。

### 3.9 `MaxDistance`（Float32；pid 1471；2/2；native +0x2c）

- **含义**：最大可见距离阈值。`update` 先对相机位置与标签位置差平方求和开方（`0xdee6e7 sqrtss`），`0xdee6eb comiss` 与 `[desc+0x2c]` 比较；**距离 > MaxDistance 时走 `0x7cd5b0`**（计时器方向字节置 1），**<= 且 `[instance+0xf8]==0` 时走 `0x7cbe30`**（置 0）。阈值只控制淡入淡出/可见状态，不做随距离缩放。
- **典型值**：#113594 = **340000.0**；#113600 = **2147483648.0**（=2^31，float32 可精确表示）。全库只有 3 个 MaxDistance：这两个 + 山 #113604=270000.0（山另有 MinDistance=6000.0）。若沿用单位距离的 `raw÷74.2857=米`（docs/modules/00-overview.md §3 第 66 行）：340000≈4,576.9 m≈4.58 km、270000≈3,634.6 m≈3.63 km、6000≈80.8 m、2^31≈2.89e7 m≈28,908 km；**这是把单位属性换算借来的候选，标签相机距离是否同一换算未证**。
- **改法/坑**：Float32。先试 #113594 `340000→100000`（若换算成立约 1.35 km）让白字更早淡出；再试 #113600 `2^31→340000` 确认它现在是否也在相同阈值淡出。#113600 的 2^31 是“无限远”哨兵候选而非损坏：不要当 int 溢出改写，也不要随手把两者改成相等。改 0/负数未测。

---

## 4. 运行时证据（`WarGame3.exe.orig` 只读静态）

> 本节地址均为 **VA**（imagebase `0x400000`）；指令由 pefile+capstone 读出，未运行、未 patch。

### 4.1 RTTI / 类工厂 / 构造器

- **类名字符串** `TCityLabelDescriptor` @ `0x19d3020`（引用它的 `push` 位于 `0xdee1d3`）。
- **类工厂** `0xdee170`：分配 `0xac` 字节的类描述对象后，`push 0x30`（对象大小）/ `push 0x19d3020`（类名）/ `push 0xdef830`（构造器）/ `push [0x2057de8]`（基描述符）/ `call 0x54f140`；结果存 **[0x2051854]**。`0xdf0181 call 0xdee170` 是注册调度点。
- **类描述符**：`[0x2051854]`；**native 对象大小 0x30（48 B）**；构造器 `0xdef830`：`call 0x54ec90` → `mov [esi],0x19d2ff4`（vtable）→ 把 `+0x0c..+0x2c` 共 **9 个 dword 清 0**。这 9 个 dword 正好对应 9 个声明属性（见 §4.2），**无额外隐藏字段**。
- **RTTI**：`TD=0x1f0d560`、`COL=0x1bd8c24`、`CHD=0x1bd8c38`，基类数 8：`TCityLabelDescriptor → TText3DDescriptorAbstract → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。**不是 TGfxDescriptor**。
- **vtable `0x19d2ff4`，11 项**：`0xded960, 0x5690b0, 0xdf0e20, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0x5a0f10, 0x55d5d0, 0x563b90, 0xdedcc0`。最后一项 `0xdedcc0` 是**创建实例**的方法。
- **字段注册 `0xdf0580`**：对 `[0x2051854]` 逐条 `helper(offset,0,字段名串)` 后 `call 0x5658a0` 加入字段表；9 条、顺序/偏移见下。字段名字符串与 NDF 完全一致。

### 4.2 字段注册：native 偏移 ↔ 9 个字段 ↔ 读取点

| native 偏移 | 字段 | prop id | 注册 helper | 字段名串 VA | 运行时读取点（本轮找到） |
|---|---|---|---:|---|---|---|
| 0x0c | LabelManager | 1463 | 0xdd2b20 | 0x19d1560 | `0xdedcc0` 创建实例时作为 &LabelManager 传 `0xdecba0` → 基类 `0xe5e7e0`（push @ `0xdecbcd`） |
| 0x10 | LabelDrawer | 1464 | 0xdd2aa0 | 0x19d1570 | update `0xdee7a0` 取 `[desc+0x10]`；`0xdee7a3 [eax+0x14]`；`0xdee7d3/0xdee7d6` 取绘制器字段；`0xdee7d9 call 0xe63520` |
| 0x14 | LabelReferentiel | 1465 | 0x94ec80 | 0x19903bc | update `0xdee78d ecx=[desc+0x14]`；`0xdee793 call [eax+0x28]`（apply） |
| 0x18 | TextTypeface | 1466 | 0x94ed80 | 0x19d157c | ctor `0xdecc7e lea ecx=[desc+0x18]` → `0xdecc89 call 0xe3d940` |
| 0x1c | TextStyle | 1467 | 0x794300 | 0x19903dc | ctor `0xdecc7b lea edx=[desc+0x1c]` → `0xdecc89 call 0xe3d940` |
| 0x20 | ParagraphStyle | 1468 | 0x94ed00 | 0x19903e8 | ctor `0xdecc81 add eax,0x20 → push` → `0xdecc89 call 0xe3d940` |
| 0x24 | Camera | 1469 | 0x6e7ec0 | 0x193b5cc | update `0xdee67e eax=[desc+0x24]`；`0xdee681/0xdee689/0xdee691` 读相机位置 `[eax+0x188/0x18c/0x190]` |
| 0x28 | FadeTime | 1470 | 0x544860 | 0x19d15a4 | ctor `0xdecbff movss xmm0,[eax+0x28]`；`0xdecc0d call 0x7c5640` 初始化 `[inst+0xe0]` 计时器 |
| 0x2c | MaxDistance | 1471 | 0x544860 | 0x19d3038 | update `0xdee6eb comiss xmm0,[edx+0x2c]` → `0xdee6ef jbe`；>`走 0x7cd5b0`，`<=`走 `0x7cbe30` |

- `0x544860` 是 Float32 的注册 helper（和 TParagraphStyle 的 float 字段同一 helper）；`0x94ec80` 是 `refptr<TLabelTransformation>` 类；`0x794300`/`0x94ed00`/`0x94ed80` 分别是 TextStyle / ParagraphStyle / Typeface 的引用 helper；`0x6e7ec0` 对应 Camera 的 TRAN 引用。
- 9 个 offset 的 dword 连续铺满 `0x0c..0x2c`；`0x30` 对象里剩下 `+0x04..+0x0b` 是基类所有（构造器 `0x54ec90` 之后才会被本类字段占用），所以**没有 NDF 不能写的额外派生字段**。

### 4.3 `TCityLabelInstance`：创建、vtable、构造器

- **实例类** `TCityLabelInstance`（RTTI：`TD=0x1f0d58c`、`COL=0x1bd8c88`、`CHD=0x1bd8c9c`；基类 5：`TCityLabelInstance → TText3DInstanceAbstract → TDeprecatedLabelInstance → TWeakAndRefCountable → TSafeCountable`）。
- **实例 vtable `0x19d2fc8`，10 项**：`0xded9e0, 0x671b00, 0xddadd0, 0xdee630, 0xddcfe0, 0xddcc10, 0xdf0810, 0x4d7ea0, 0xdf0c30, 0x4de3b0`。
- **descriptor vtable[10] `0xdedcc0`**：`push 0x10 / push 0x100 / call 0x529070` 分配 **0x100 字节**，随后 `call 0xdecba0`（构造器，`ret 0xc`）并返回。它把 `desc+0x0c` 的 LabelManager 指针与 descriptor 指针等一起压栈。
- **构造器 `0xdecba0`** 的关键动作：
  - `0xdecbcd push [ebp+8]` → `call 0xe5e7e0`（基类构造；传入 LabelManager 指针）
  - `0xdecbd8 mov [esi],0x19d2fc8`（实例 vtable）；`0xdecbe9 mov [esi+0x70],desc`（descriptor 指针存实例 +0x70）
  - `0xdecbff movss xmm0,[desc+0x28]`（FadeTime）→ `0xdecc0d call 0x7c5640`（初始化 `inst+0xe0` 的计时器，mode 2）
  - `0xdecc7b lea edx,[desc+0x1c]`（TextStyle）、`0xdecc7e lea ecx,[desc+0x18]`（TextTypeface）、`0xdecc81 add eax,0x20`（ParagraphStyle）→ `0xdecc89 call 0xe3d940`
  - `0xdecc12` 起从 `[ebp+0x10]` 拷贝 16 个 float（4×4 矩阵）到 `inst+0x20..0x5f`；`[inst+0x50..0x58]` 是后面 update 用来算距离的标签位置。
- 构造器把 `[inst+0x74]` 传给 `0xe3aa10`（文字子对象准备），其余字段是文字/计时/绘制状态。

### 4.4 `update`（vtable[3] `0xdee630`）：距离 → 淡入淡出 → apply → 绘制

1. `0xdee673 edx=[esi+0x70]`：取 descriptor。
2. `0xdee67e eax=[edx+0x24]`：**Camera**；`0xdee681/0xdee689/0xdee691` 读 `[eax+0x188]/[+0x18c]/[+0x190]` 三个 float（相机位置）。
3. `0xdee69f..0xdee6e7`：取 `[esi+0x50..0x58]`（标签矩阵平移）与相机位置差，三轴平方和：
   `0xdee6e3 movss xmm0,xmm4` → `0xdee6e7 sqrtss xmm0,xmm0` 得到距离 → `0xdee6eb comiss xmm0, [edx+0x2c]`（**MaxDistance**）。
4. `0xdee6ef jbe 0xdee6fe`：**距离 > MaxDistance** → `0xdee6f1..0xdee6f7 call 0x7cd5b0`（`[timer+0xd]=1`）；否则若 `[esi+0xf8]==0` → `0xdee707..0xdee70d call 0x7cbe30`（`[timer+0xd]=0`）。
5. `0xdee712..0xdee71d`：`call 0x7ca390` 取计时器当前值；`0xdee723` 与 `0xdee75a` 和 `0x194be7c = 1/255` 比较；`0xdee737` 看 `[esi+0xec]`、`[esi+0xf8]` 条件。
6. 若当前值 > 1/255（`0xdee761`）：`0xdee767..0xdee789` 复制 4×4 矩阵到栈；`0xdee78d ecx=[desc+0x14]`（**LabelReferentiel**）→ `0xdee793 call [eax+0x28]`（**apply**，参数为矩阵指针）。
7. `0xdee79d` 再取 descriptor；`0xdee7a0 eax=[desc+0x10]`（**LabelDrawer**）、`0xdee7a3 eax=[eax+0x14]`；在 `0xdee7c8` 又经 `desc+0x10 → [..+0x14]` 取绘制器字段，最后 `0xdee7d9 call 0xe63520`（绘制）；`0xdee7ab` 还 `call 0xe3d160` 处理 `[esi+0x74]` 的文字状态，`0xdee7c3 call 0xe63130` 得文字信息。
8. 若当前值 <= 1/255 或未进入绘制分支，`0xdee8ae` 收尾返回。

> 读点汇总：**9 个字段全被读取**（+0xc 通过 ctor/factory、+0x10/+0x14/+0x24/+0x2c 在 update、+0x18/+0x1c/+0x20/+0x28 在 ctor）。

### 4.5 FadeTime：计时器细节（本轮逆到的部分）

- `0x7c5640`（timers，`this` 在 `ecx`）：`xmm0=[esp+4]`（duration）；`xmm1=max(duration, 0.001)`；`[ecx+4]=duration`；`[ecx+8]=1.0/xmm1`；`[ecx+0x10]=arg3(0)`；`[ecx+0x14]=arg2(2)`；返回。调用点 `0xdecc0d` 传的第 1 参正是 `[desc+0x28]`。
- 两方向 helper：`0x7cd5b0` 把 `[timer+0xd]` 置 1，`0x7cbe30` 置 0；两者都调用 `0x7c9e10`（按 `[timer+0x14]` mode 取目标；本类 mode=2）并用 `rate=1/max(FadeTime,0.001)` 做插值。
- `0x7ca390` 返回计时器结构的 float；update 在它 >1/255 时才进入变换/绘制分支。

> **未完全逆透**：方向位 1/0 的精确视觉含义、`0x7ca390` 返回值的数学定义（alpha / 剩余量 / 进度）以及 `0x7cd5b0` vs `0x7cbe30` 谁是淡出谁是淡入，本档按调用条件（距离 > MaxDistance 时调 0x7cd5b0、<= 时调 0x7cbe30）作“fade-out candidate / fade-in candidate”的保守描述；见 open questions 与 T-CITYLABEL-03。

### 4.6 其它已在静态看到的点

- `TCityLabelDescriptor` vtable 的第 3 项是 `0xdf0e20`（短函数，`mov eax,[0x2051854]; ret` 之类的类描述符 getter 候选），第 10 项才是实例工厂 `0xdedcc0`。
- TLabelManager / TLabelDrawer 的对象是 top-level，字段值由数据表确认（见 §2.4），本轮没有逐一反它们的构造函数；其字段语义按 schema_reference 的中文释义与名字给出，未实机。
- 字段 `TextTypeface` 的 TRAN 值在运行时经 `0xe3d940` 送文字设置（与 TextStyle/ParagraphStyle 同调），所以它是“字型/字体”用途；但 TRAN 名字为什么是 FX 名（TIR_Missile/FX_Tir_bombe）未能解释（见 open questions）。

---

## 5. 两个描述符的分工：数据能说到哪

**可证的只是三点差异**：

| 维度 | #113594 | #113600 |
|---|---|---|
| TextStyle | #113597：16.0 白、无描边（无 Stroke） | #113601：20.0、240→120 灰渐变、Stroke=True 黑描边 |
| TextTypeface | TRAN[199] TIR_Missile（本类独有） | TRAN[202] FX_Tir_bombe（与山 #113604 同） |
| MaxDistance | 340000.0（≈4.58 km，若换算成立） | 2147483648.0（2^31，≈无限远候选） |
| 其余 6 字段 | 相同 | 相同 |

**推测（明确未证）**：

- 更可能的一套解释是：**#113594 = 普通/小城市名（小号白字，超过一定距离淡出）**，**#113600 = 重要城市（大号、灰渐变+描边，几乎任何距离可见）**。两者共享同一城市标签变换（z=18000）、管理器与段落样式，区别像“层级”。
- 另一种可能是距离档/镜头档（近用一套、远用一套），或选中/悬停态（大号描边更像强调）。
- 数据里没有“城市等级”字段：TCityLabelDescriptor 只有 9 个字段且 0 入边；城市数据（名称、坐标）不在本库的这类对象里，所以无法从 NDF 证明映射。需 T-CITYLABEL-01（改两套 TextStyle 颜色看哪种城市变）与 02（改 MaxDistance）判定。

**为什么 #113600 的 MaxDistance 是 2^31**：数据只是 Float32 `2147483648.0`；`2^31` 作为 float32 精确可表示、远超 map 坐标；可能是“永不淡出”的哨兵、也可能是历史遗留。**没有代码把超过某阈值的 MaxDistance 特殊处理**——update 只是普通 `comiss`；2^31 效果就是任何实际相机距离都 <= 它。是否故意、以及为何只给 #113600 尚未知。

---

## 6. 怎么用 / 怎么改（对象页面式）

### 6.1 入口

- **不是** `/unit` 的模块表项，也不在 T-34 的 295 对象闭包里。请按类名 **`TCityLabelDescriptor`**（2 个实例）或 id **`#113594` / `#113600`** 在全局对象表/对象页里钻取。
- 对象页显示 9 个直属属性 + 每个 ObjectReference 的子对象链接（LabelManager #113595、LabelDrawer #113596、LabelReferentiel #113590 → 4 个 transform、TextStyle #11359x、ParagraphStyle #113598 等）。
- 没有名字（`ClassNameForDebug` 和 `_ShortDatabaseName` 均缺省）→ 页面标题只能显示类名+id。

### 6.2 建议改法（从低风险到高风险）

1. **改字号/颜色/描边（低风险，推荐）**：
   - `#113594.TextStyle → #113597`：`FontSize 16.0 → 40`（或 20）、`ColorUp/ColorBottom` 改色、要描边就显式加 `Stroke=True`。
   - `#113600.TextStyle → #113601`：`FontSize 20.0 → 40`、`Stroke True → False`、`ColorUp=(255,0,0,255)` / `ColorBottom=(0,0,255,255)`。
   - 两者各 1 入边，互不共享；改完只影响对应那一套城市标签（未实机确认它们各自对应哪些城市）。
2. **只调可见距离**：直接改 `#113594.MaxDistance 340000.0→100000.0`；或 `#113600.MaxDistance 2147483648.0→340000.0`。这是 descriptor 私有标量，不影响别的对象。
3. **只调淡入淡出速度**：直接改 `maxdistance` 不需要动；改 `FadeTime 0.5→3.0`（私有 Float32）。
4. **只调城市名高度**（需 clone 共享链）：
   - clone `#113590` → `g_city_ref`；clone `#113593` → `g_post`，改 `g_post.Translation.z`（18000→0 或 36000）；
   - `g_city_ref.Transformations[2] = g_post`；
   - 只把 `#113594.LabelReferentiel` 指向 `g_city_ref`（`#113600` 仍指原 `#113590` 作对照）。
   - 不要原地改 `#113593`（两城共用）或 `#113591/#113592/#113494`（山/debug 共用）。
5. **改段落对齐（共享，需 clone）**：clone `#113598` → `g_city_para`，改 `Alignment`（1→0/2），只把目标 descriptor 的 `ParagraphStyle` 重指它。直接改 #113598 会影响 7 个对象（见 §2.5）。
6. **改字体族**：把 `#113594.TextTypeface` 的 199 与 `#113600` 的 202 互换，或各试 `TRAN[206] Typeface3D_Default`（数据里另有此 token，未测）；只写 TRAN 下标，不写 `@id`。

### 6.3 不应做的事

- **不要为新城市克隆再加 descriptor**：#113594/#113600 是 top-level、0 入边；引擎发现方式未知（很可能是按 top-level 类枚举/对象表顺序）。clone 第 3 个可能不生效/重复，须先做 T-CITYLABEL-06 B。
- **不要直接改 #113595/#113596/#113590/#113598 的原对象** 来试“只影响一套城市标签”：这些分别被 3、3、2、7 个对象引用。
- **不要把 `MaxDistance` 的 2^31 当整数溢出修掉**，也不要把它和 340000 统一成同一值。
- **不要给 TCityLabelDescriptor 加 Translation/UI3DLayer/TotalTime 等字段**：严格 schema 只允许这 9 个；参数全在子对象上。
- **不要把 TextTypeface 当 ObjectReference**：它是 `TransTableReference`；`TRAN[199]` 不是 `#199` 对象。

### 6.4 写回/字段语法提醒（来自 NDF_DATA_GRAMMAR）

- `ObjectReference`：写目标对象 id（`-> #113597`）。弱类型，语义由字段决定。
- `TransTableReference`：写 TRAN 下标（如 `TRAN[199]` / `TRAN[3]`）；同名 token 可能被其他字段复用（例如 Camera=3 被 114 个字段引用）。
- `Float32`：`340000.0` / `2147483648.0` 这样写；`2147483648` 超出带符号 int32，但作为 Float32 是合法的精确值（2^31）。
- 稀疏：缺字段不等于 0；though native ctor zeroes，NDF 加载后的缺省语义未实机。本类两个实例没有缺字段。
- **无继承**：C++ 基类 `TText3DDescriptorAbstract` 的字段不在 NDF 中重复声明；本类 9 个 prop 即全部可写。

---

## 7. 坑（Top pitfalls）

1. **不是单位模块**：T-34 前向闭包 295 对象交集 0；2 实例 0 入边、无名字；不要在 `/unit` 的 25 条模块表里找它，也不是 `Modules` 下的子对象。
2. **共享面大**：#113595 和 #113596 各 3 入边、#113590 2、#113598 7；先 clone 再重指，别直接改公共对象。
3. **2^31 不是错误**：`#113600.MaxDistance=2147483648.0` 是正常 Float32（2^31）；不要当溢出、不要当 typo 改成 340000，除非在做 T-CITYLABEL-02 实验。
4. **FadeTime 不是 alpha/延迟**：它是计时器 duration，helper 会算 `1/max(v,0.001)` 的 rate；全局只有 0.5 一个样本，单位按秒为推断。
5. **稀疏 ≠ 没有**：#113597 缺 `Stroke`、#113598 缺 `VerticalAlignment`；native 构造器清 0，所以缺省从 0/False 起。要描边必须显式加 `Stroke=True`。
6. **TextTypeface 是 TRAN 下标**：199/202 名字像 FX（`TIR_Missile`/`FX_Tir_bombe`），不是字体文件名；不能写 `@id`。
7. **LabelReferentiel 是弱类型**：本类数据只用 `TLabelTransformationComposition #113590`；不要因别的 label 类（如反馈）用 `TModernWarfareLabelTransformation` 就随意换类型。
8. **距离单位未证**：`340000` 若按单位属性 `raw÷74.2857=米`≈4.58 km，但 label 相机（相机对象 +0x188..）的坐标是否同单位未知；不要把换算写死成事实。
9. **top-level 克隆风险**：在没有发现机制证据前，不要拿 clone 的第 3 个 `TCityLabelDescriptor` 做隔离实验（T-CITYLABEL-06 B）。
10. **别和近亲字段混**：山的 `SymbolSize/SymbolBorderSize/MinDistance/UICadreDrawer`、反馈的 `TotalTime/FadeInTime/FadeOutTime/InitialOffset/FinalOffset/UseInputColor` 都是别的类；`TUniteBehaviourDescriptor.FadeInTime`（372 个实例）同名无关。
11. **没有文本/坐标**：本类不存城市名、坐标、国家、人口、本地化 hash——改不了这些；只改外观/变换/可见性。
12. **schema_reference 的 9 个 prop 是字母序**；`docs/UNIT_SCHEMA.md` L485 的 6 个 key 字段是缩写（少了 ParagraphStyle/TextStyle/TextTypeface）。以 NDF 声明为准。

---

## 8. 未知 / Open questions

1. **两套描述符各自的界面归属**：按城市规模（首都/大小城）、距离档、镜头类型、选中/悬停状态或地图类型？描述符没有分类字段且 0 入边，EXE 中没找到调用 vtable[10] `0xdedcc0` 的入口——只能实机（T-CITYLABEL-01）。
2. **为什么 #113600.MaxDistance=2^31**：是“无限远”哨兵、历史遗留、还是与其 20 号渐变描边的大标签定位相关？#113594 的 340000 与它差约 6300 倍，两者只差 3 字段。
3. **MaxDistance 单位/换算**：update 用相机对象 +0x188/+0x18c/+0x190 与标签矩阵 inst+0x50 求欧氏距离；若套用单位属性 raw÷74.2857=米 → 340000≈4.58 km、270000≈3.63 km、6000≈80.8 m；但标签相机是否同坐标系/同单位未知（T-CITYLABEL-02）。
4. **FadeTime 的精确单位/曲线**以及 `0x7cd5b0`（距离>）与 `0x7cbe30`（距离<=）谁是淡出/淡入；`0x7ca390` 的返回值是 alpha、剩余量还是进度（见 §4.5）。
5. **TextTypeface 的 TRAN 解析**：为什么 TIR_Missile/FX_Tir_bombe 这种 FX 名会被当字型 token？206 `Typeface3D_Default` 能否用于城市标签（T-CITYLABEL-06 A）？
6. **引擎如何发现/实例化 top-level 描述符**：按类枚举？按对象表顺序？每个 top-level 都自动造 TCityLabelInstance？clone 第 3 个会怎样（T-CITYLABEL-06 B）？
7. **TLabelManager.SortLabelsMode=1 的枚举含义**；TLabelDrawer/TLabelRenderLayersManager 的字段语义；update 中 `[drawer+0x14]` 对应 NDF 的哪个字段（未逐一映射 native 偏移）。
8. **ParagraphStyle #113598 的 VerticalAlignment 缺省=0 是什么对齐；Alignment=1 是否真的 Center**（T-PARAGRAPHSTYLE 未实机）。两套城市是否都真的用 #113598？
9. **Camera TRAN[3] 的运行时对象**是什么、+0x188/+0x18c/+0x190 是位置还是别的；换 Camera token 能否工作？
10. **旧/新标签系统关系**：C++ 名 `TText3DDescriptorAbstract` / `TDeprecatedLabelInstance` 提示旧系统；它与 TFeedbackLabelDescriptor 的现代变换路线是并行还是模式切换？未知。
11. **缺省字段加载后的默认值**：native ctor 把 9 个 dword 清 0，但 NDF 加载器对缺失字段的处理、以及 #113597 省略 Stroke / #113598 省略 VerticalAlignment 的可见效果未实测。
12. **极端值**：MaxDistance=0/负、FadeTime=0/负，或把 LabelReferentiel 指到 TModernWarfareLabelTransformation 的结果未知（代码有 max(0.001) 但未测）。

---

## 9. 实验规格（只写规格；均由 lead 统一测试通道执行，本子 Agent 未跑）

| id | status | 做什么 / 判读 |
|---|---|---|
| **T-CITYLABEL-01** | not_run | 备份后只改 `#113597` 颜色→品红 `(255,0,255,255)`、`#113601`→青 `(0,255,255,255)`；进有多个城市名的战略地图，近/中/远镜头截图。判读：全同色→另一套未用/另有条件；近远不同色→距离档；不同城市按大小/首都分色→城市等级。记录各色最远可见距离，与 MaxDistance 对照。 |
| **T-CITYLABEL-02** | not_run | A) 只改 `#113594.MaxDistance 340000→100000`，同一城市由近到远缩放，记录白字开始淡出的镜头距离并与原版比。B) 恢复后 `#113600.MaxDistance 2147483648→340000`，看灰色描边字是否出现相同截止；再 `→1000`。判读：阈值变小→更早淡出；若 B 变有限→原 2^31 是“无限远”；全无变化→未走该路径/实例未被使用。可用镜头坐标估 raw→米。 |
| **T-CITYLABEL-03** | not_run | 只改 `#113594.FadeTime 0.5→3.0`（必要时同时把 MaxDistance 降到 100000 让阈值在常用视野出现），跨阈值前后录屏/计时；再试 `0.5→0.0/0.05` 看是否瞬隐。判读：3.0 过渡约 6 倍慢→FadeTime 是时长（大概秒）；0.0 不除零与 `max(v,0.001)` 一致。 |
| **T-CITYLABEL-04** | not_run | `#113601` 上依次单字段：`FontSize 20→40`；恢复后 `Stroke True→False`；恢复后 `ColorUp=(255,0,0,255)`、`ColorBottom=(0,0,255,255)`。看城市名大小/描边/上红下蓝（或相反→修正上下解释）；全无变化→核对改的是否加载的 descriptor。 |
| **T-CITYLABEL-05** | not_run | 记录后 `#113598.Alignment 1→0`：看两城市、山 #113604、4 条反馈是否一起移动（验证 7 入边共享）。恢复后 clone `#113598→g_city_para`，只把 `#113594.ParagraphStyle` 重指它，再改 Alignment 1→0，看是否只有 #113594 变。 |
| **T-CITYLABEL-06** | not_run | A) 只交换两 descriptor 的 TextTypeface（199↔202），看字形/字重是否变；可试单个改成 `TRAN[206] Typeface3D_Default`。B) 另存一份，clone `#113594→g_city_extra`（其余不动），看多出 descriptor 是生成额外标签/不生效/崩溃——验证类枚举发现机制。 |
| **T-CITYLABEL-07** | not_run | clone `#113590→g_city_ref`、clone `#113593→g_post`（z 18000→0 或 36000），`g_city_ref.Transformations[2]=g_post`；只把 `#113594.LabelReferentiel` 重指 g_city_ref（#113600 仍指 #113590）。判读：只有 #113594 的城市名上下移动→PostTranslate z 是上抬偏移且隔离成功；若山/两套一起动→误改共享对象或引擎未区分。 |

（另见 `docs/modules/deep/TTextStyle.md` 的 T-TEXTSTYLE-01/08、`TParagraphStyle.md` 的 T-PARAGRAPHSTYLE-01、`TLabelTransformPostTranslate.md` 的实验；本表只列本类新增。）

---

## 10. 复核方法与证据索引

### 10.1 本轮只读复算

- `python core\ndf_explore.py props TCityLabelDescriptor` → 9 个声明属性（pid 1463–1471）。
- `python core\ndf_explore.py class-objs TCityLabelDescriptor` → `#113594`、`#113600`。
- `python core\ndf_explore.py object 113594 --depth 3` / `object 113600 --depth 3` → 全值（见 §2.2）。
- 自写 `%TEMP%\city_label_probe1.py`：全量 126,019 对象递归 `ObjectReference`（含 List/MapList/Map）入边扫描 → #113594/#113600 入边 **0**；所有目标入边计数（§2.5）。
- `%TEMP%\city_closure.py`：两 descriptor 的 ObjectReference 闭包 → 13 对象 / 15 边；其余 11 对象全值。
- `%TEMP%\city_stats1.py`：5 个 label 族的字段对比；全库 FadeTime/ MaxDistance / TextTypeface 分布；TRAN 199/202/3/200/1/192/61/204 的用途。
- `%TEMP%\city_dis*.py` / `city_rtti*.py` / `city_inst*.py` / `city_timer*.py` / `city_fieldreg.py` / `city_bases.py`：EXE 的 RTTI、类工厂、构造器、字段注册、vtable、实例 ctor/update、计时器 helper 只读反汇编。
- 独立重算 T-34 闭包：`Unit_T34_85M #19914` = **295 个对象 / 420 条 OR 边**，与本类及 13 对象闭包交集 0。

### 10.2 证据（摘要）

- **数量**：class 255；2 个实例；9 个属性；18/18 填充；2/2 top=True；0 个 debug name / 0 个短名。
- **值**：见 §2.2 表；schema_reference `objects=2`、9 prop `used=2`、`fill=1.0` 全对。
- **差异**：只有 TextTypeface / TextStyle / MaxDistance 三处不同（§2.2、§5）。
- **出边**：每实例 5 条 ObjectReference + 2 条 TRAN；闭包 13 对象 / 15 OR 边。
- **入边**：0（全库递归扫描）；T-34 闭包交集 0。
- **共享**：#113595 3、#113596 3、#113590 2、#113598 7；#113591 2、#113592 2、#113494 3、#113593 1；TextStyle 各 1；#113599 2。
- **EXE**：类工厂 `0xdee170`/对象 0x30/构造器 `0xdef830`/字段注册 `0xdf0580`/vtable `0x19d2ff4`（11 项，[10]=`0xdedcc0`）；实例 vtable `0x19d2fc8`，ctor `0xdecba0`，update `0xdee630`；9 个字段的读取点见 §4.2–4.4。
- **文档对照**：TTextStyle.md L87–88（#113597/#113601 值）、TParagraphStyle.md L46/L70（#113598 7 入边/Alignment=1）、TLabelTransformationComposition.md §5（#113590 4 步/两城共用）、TLabelTransformPostTranslate.md（#113593 z=18000 两城共用）、TFeedbackLabelDescriptor.md（反馈 4 个亦用 #113598）、docs/modules/00-overview.md L66（raw÷74.2857=米，仅候选）。

### 10.3 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）。
- `data/reports/schema_reference.json` → `TCityLabelDescriptor`（objects=2；9 prop；fill 1.0）。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…DC2C8`）+ 本轮 `%TEMP%\city_*.py` 只读复算。
- `docs/NDF_DATA_GRAMMAR.md` §1.3–1.4（严格 schema、无继承、稀疏实例、弱类型引用；TRAN 与 ObjectReference 的区别）。
- `docs/UNIT_SCHEMA.md` L485（TCityLabelDescriptor 行；只列 6 个 key 字段）。
- `docs/modules/00-overview.md` §3 第 66 行（距离 raw÷74.2857=米，仅单位属性的换算；本档只是候选）。
- `docs/UNIT_AUTHORING_GUIDE.md`（通读：讲单位/模块装配；没有 CityLabel 条目）。
- `docs/modules/03-visual.md`（旧浅层参考；grep `CityLabel`/`City` 无本类条目）。
- `docs/modules/deep/TTextStyle.md` L70、L87–88、L231–232。
- `docs/modules/deep/TParagraphStyle.md` L46、L70、L88。
- `docs/modules/deep/TLabelTransformationComposition.md` §5 L140/L148。
- `docs/modules/deep/TLabelTransformPostTranslate.md` L13/L96/L169。
- `docs/modules/deep/TFeedbackLabelDescriptor.md`、`TDebugLabelDescriptor.md`、`TRuseChronoLabelDescriptor.md`（近亲对比）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` — 已通读：仅材质/贴图/模型/动画；无 CityLabel/TextTypeface/TTextStyle 条目；本地搜索 "CityLabel" 0 命中。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285 — 只列 3D 浮动标签类 `TGfxDescriptorInfoPanelEtiquette3D` / `TFeedbackLabelDescriptor` / `TRuseChronoLabelDescriptor` / `TModernWarfareLabelTransformation`；未列 TCityLabelDescriptor 或城市标签。
- `web_search` 2026-12-22（`"TCityLabelDescriptor" Wargame Red Dragon`、`Wargame Red Dragon "CityLabel" Mod Toolkit`、`Eugen NDF "TCityLabelDescriptor" city label descriptor`）→ 无直接命中，只有通用 NDF/汉化/Mod 工具页。
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）+ `archive/shelved/reverse_engineering/re_xrefs.pkl` — 只读 pefile+capstone。

---

## 11. 交叉链接

- 文本样式：[TTextStyle.md](TTextStyle.md)（#113597/#113601）
- 段落样式：[TParagraphStyle.md](TParagraphStyle.md)（#113598，7 入边）
- 变换组合：[TLabelTransformationComposition.md](TLabelTransformationComposition.md)（#113590 / CityLabelReferentiel）
- 后平移：[TLabelTransformPostTranslate.md](TLabelTransformPostTranslate.md)（#113593，z=18000）
- 现代变换（反馈浮字）：[TModernWarfareLabelTransformation.md](TModernWarfareLabelTransformation.md)
- 反馈标签（共享 #113598）：[TFeedbackLabelDescriptor.md](TFeedbackLabelDescriptor.md)
- 调试标签：[TDebugLabelDescriptor.md](TDebugLabelDescriptor.md)
- Ruse/增援计时标签：[TRuseChronoLabelDescriptor.md](TRuseChronoLabelDescriptor.md)
- 总览：[docs/modules/00-overview.md](../00-overview.md)
