# TParagraphStyle · 段落样式（NDF 只导出 2 个 Int32；6 实例 / 21 入边）

> 数据口径：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性声明 / 30,362 字符串 / 16,219 TRAN / 30,258 top-level），2026-12-21 只读重算；与 `data/reports/schema_reference.json`（L6229–6265）、`data/schema/unit_schema/class_schema_all.json`（L9472–9489）逐项一致。
> **status = needs_test；confidence = 确定**（结构/计数/引用/EXE 字段与类型/默认值均已核对）；**两个整型枚举的取值含义仍为推测**，见 §9。
> 本档不启动游戏；§8 只写实验规格（全部 `not_run`）。配套 JSON：`data/modules/deep/TParagraphStyle.json`。

## 0. 一句话

**6 个纯数据的「段落样式」叶子对象**：NDF 只导出 `Alignment`、`VerticalAlignment` 两个 Int32；**0 出边、0 名字、0 顶层**，6 个全部被 UI/标签链引用（**21 条入边 / 17 个对象 / 6 个类**）。**所有单位（含 T-34）不可达**。同一个 C++ 类在 EXE 里还有 5 个未导出的段落布局字段（`InterLine`、`LineWidth`、`Balanced`、`BigWordAction`、`MaxLine`），NDF 严格 schema 写不了。

| 项 | 值 |
|---|---|
| 类索引（CLAS，0-based） | 71 |
| 实例数 | **6**：#18605、#18610、#113482、#113598、#113610、#115069 |
| 声明属性 | **2**：`Alignment` (pid 409)、`VerticalAlignment` (pid 410)，均 Int32，只声明在本类 |
| 填充率 | Alignment 3/6 (0.5)；VerticalAlignment 4/6 (0.667)；合计 7 行 |
| 出边 | **0**（属性全是标量）；前向闭包 = 6 个自身 |
| 入边 | **21 条**，17 个对象 / 6 个类（均 100% 填充的 ParagraphStyle* 字段） |
| 顶层 / 有名字 | **0 / 0**（无 ClassNameForDebug、无 _ShortDatabaseName） |
| 反向祖先并集 | **51 对象**，其中 28 top-level；**无任何 TUnite\*** |
| T-34 可达 | **否**（#19914 的 295 对象闭包 ∩ 6 = 0） |
| EXE 同类字段 | **7**（NDF 2 + EXE-only 5）；对象 0x28 字节；7 字段默认全 0；vtable 0x1977f00 |

## 1. 全量数据画像

### 1.1 类声明

```text
TParagraphStyle   (CLAS index 71, 0-based)
  pid 409  Alignment          Int32     used 3/6   fill 0.500   samples [1,1,1]
  pid 410  VerticalAlignment  Int32     used 4/6   fill 0.667   samples [1,4,2]
```

- 全库 1,996 条属性里，名为 `Alignment` / `VerticalAlignment` 的属性都**只声明在 TParagraphStyle**（各 1 次）。
- 全库没有任何属性名是 `InterLine` / `LineWidth` / `Balanced` / `BigWordAction` / `MaxLine`（这 5 个只在 EXE，见 §4）。
- 含 “Paragraph” 的属性名只有 7 个：TRuseChronoLabelDescriptor 的 `ParagraphStyleName`、`ParagraphStyleTimer`，以及 TDebugLabelDescriptor / TFeedbackLabelDescriptor / TCityLabelDescriptor / TMountainLabelDescriptor / TUITacticalShootingCursorResource 的 5 个 `ParagraphStyle`。本类没有名字属性、没有父样式指针、没有容器字段。
- `schema_reference` 对这两个字段的自动释义是 `alignment（直译，含未确认词：alignment）` / `垂直alignment…`（`meaning_source=auto-partial`），没有有用的语义说明。

### 1.2 6 个实例全表

| # | Alignment | VerticalAlignment | 属性数 | 入度 | 引用者（对象.字段） | 用途 |
|---|---:|---:|---:|---:|---|---|
| **#18605** | 1 | 1 | 2 | 2 | #18595.ParagraphStyleName + #18595.ParagraphStyleTimer | CommandPoint 计时标签（RuseChrono） |
| **#18610** | —（0） | 4 | 1 | 6 | #18601/#18602/#18603 各 .ParagraphStyleName + .ParagraphStyleTimer | 陆/海/空增援标签（RuseChrono） |
| **#113482** | —（0） | 2 | 1 | 4 | #113480/#113486/#113496/#113500.ParagraphStyle | 4 个 Debug 浮字（AdjustedArtilleryShot / Critic / DebugIA / Stun） |
| **#113598** | 1 | —（0） | 1 | 7 | #113594/#113600.ParagraphStyle（City）；#113604.ParagraphStyle（Mountain）；#113611/#113613/#113615/#113617.ParagraphStyle（Feedback 1–4） | 共享最广（4 种 UI） |
| **#113610** | —（0） | —（0） | **0** | 1 | #113608.ParagraphStyle | Feedback[0] 独用；全默认 |
| **#115069** | 1 | 2 | 2 | 1 | #115047.ParagraphStyle | 战术准星（6 个 TextStyle_* 状态共用） |

> “—” = 该声明字段没有出现在实例里；按 EXE 构造函数（§4.1）默认补 0。
> 6 个实例都没有其它属性（无 debug 名、无短名、无任何附加标量）：属性数 2/1/1/1/0/2，合计 7 行。

### 1.3 数值分布与缺省

**Alignment**（3/6 有值，fill .500）

| 值 | 个数 | 对象 |
|---:|---:|---|
| 1 | 3 | #18605、#113598、#115069 |
| 缺省 | 3 | #18610、#113482、#113610 |

**VerticalAlignment**（4/6 有值，fill .667）

| 值 | 个数 | 对象 |
|---:|---:|---|
| 1 | 1 | #18605 |
| 2 | 2 | #113482、#115069 |
| 4 | 1 | #18610 |
| 缺省 | 2 | #113598、#113610 |

- **Alignment 全库只出现过 1 这一个值**；VerticalAlignment 出现 1/2/4 三值。
- 缺省 = 0 的依据：EXE 默认构造函数（VA 0x7a08a0）把 7 个字段逐字节清零 → 6 个从 NDF 加载的对象缺的字段应为 0。**默认 0 的视觉含义仍待测**（T-PARAGRAPHSTYLE-03）。
- 六种组合：`(1,1)` #18605 · `(0,4)` #18610 · `(0,2)` #113482 · `(1,0)` #113598 · `(0,0)` #113610 · `(1,2)` #115069。
- 三个 `Alignment=1` 对象内容等价但**没有合并**（#18605 / #113598 / #115069）；两个 `VerticalAlignment=2` 对象（#113482、#115069，Alignment 不同）也不是同一个。共享只发生在具体引用上，不是「按值去重」。

### 1.4 五个用途族

1. **RuseChrono 计时标签**（2 个）：#18605（CommandPoint：A=1,V=1）、#18610（增援：V=4，A 缺省）。分别被 1 / 3 个 top-level `TRuseChronoLabelDescriptor` 引用；都是 Name+Timer 两槽同指。
2. **Debug 浮字**（1 个）：#113482（V=2，A 缺省），4 个 `TDebugLabelDescriptor` 共用。
3. **城市 / 山脉 / 反馈共享**（1 个）：#113598（A=1，V 缺省），7 个对象共用 = 2 City + 1 Mountain + 4 Feedback。
4. **Feedback[0] 缺省**（1 个）：#113610（0 属性），只被 #113608 用。
5. **战术准星**（1 个）：#115069（A=1,V=2），只被 #115047 用（6 个 TextStyle_* 状态共用同一个 ParagraphStyle 槽）。

## 2. 声明属性逐项

### 2.1 `Alignment`（Int32；pid 409；3/6）

- **含义（推测）**：段落**水平**对齐。名字只写 `Alignment`；与 `VerticalAlignment` 成对出现是主要依据。消费场景（城市名、反馈浮字、准星文字）通常是居中文字 → **1 最可能 = Center**，0（默认）最可能 = Left；2/3 未出现，可能是 Right / Justify。**没有实机验证**（T-PARAGRAPHSTYLE-01）。
- **典型值**：`1` × 3（#18605、#113598、#115069）；缺省 0 × 3（#18610、#113482、#113610）。全部实例只出现 1。
- **改法**：写 Int32 整数（**不是**布尔、不是字符串）。候选 0/1/2/3。共享的 #113598（7 入边）或 #18605（2 入边）改前先 clone 新对象再重指那一格引用槽；#115069（仅准星）与 #113610（仅 Feedback[0]）入度 1，可直接改。
- **证据**：`schema_reference` used=3/total=6、samples=[1]；`class_schema_all` occurrences 3；旧 bigmek audit 同值。`none` 给不出枚举名。

### 2.2 `VerticalAlignment`（Int32；pid 410；4/6）

- **含义（推测）**：段落**垂直**对齐。观测到 1、2、4 三个值，**像位式枚举 1=Top、2=Center、4=Bottom**；0 为默认（可能 = Top）。与用途相容：#115069 准星（A=1,V=2，水平/垂直居中）、#113482 Debug（V=2）、#18610 增援（V=4，可能靠底）、#18605 CommandPoint（V=1）。**没有实机验证**（T-PARAGRAPHSTYLE-02）。
- **典型值**：1 → #18605；2 → #113482、#115069；4 → #18610；缺省 0 → #113598、#113610。fill=4/6。
- **改法**：写 Int32；候选 0/1/2/3/4。共享对象：#113482（4 个 Debug 标签）、#18610（3 个增援标签 × Name/Timer 两槽）、#18605（#18595 两槽）；改前 clone。
- **证据**：`schema_reference` used=4/total=6、samples=[1,4,2]；`class_schema_all` occurrences 4。

### 2.3 缺省值 0 与稀疏实例

- 6 个对象合计只有 7 个属性行；缺的字段由 EXE 构造默认 0 补（依据：`VA 0x7a08a0` 的构造函数把所有 7 个字段逐字节清零，见 §4.1）。**内存默认 ≠ 一定等于视觉默认**，所以 T-PARAGRAPHSTYLE-03 要专门验证「显式 0 与不写字段是否完全等价」。
- **#113610 是唯一的 0 属性对象**，因此是「全默认段落样式」的天然样本：它唯一的使用者是 Feedback[0] #113608。
- 没有继承：0 出边、没有父样式/默认样式指针；「缺省」不是「从上级继承」。

## 3. 引用、共享、可达性

### 3.1 入边（21 条 / 17 对象 / 6 类）

全库递归扫描所有对象的所有属性（含 List/MapList/Map 内嵌），得 21 条指向 6 个 TParagraphStyle 的 ObjectReference 入边：

| 引用类 | 对象数 | 边数 | 逐条 |
|---|---:|---:|---|
| **TRuseChronoLabelDescriptor** | 4 | **8** | #18595.ParagraphStyleName→#18605、#18595.ParagraphStyleTimer→#18605；#18601/#18602/#18603 各 .ParagraphStyleName 与 .ParagraphStyleTimer→#18610 |
| **TFeedbackLabelDescriptor** | 5 | 5 | #113608.ParagraphStyle→#113610；#113611/#113613/#113615/#113617.ParagraphStyle→#113598 |
| **TDebugLabelDescriptor** | 4 | 4 | #113480/#113486/#113496/#113500.ParagraphStyle→#113482 |
| **TCityLabelDescriptor** | 2 | 2 | #113594.ParagraphStyle→#113598；#113600.ParagraphStyle→#113598 |
| **TMountainLabelDescriptor** | 1 | 1 | #113604.ParagraphStyle→#113598 |
| **TUITacticalShootingCursorResource** | 1 | 1 | #115047.ParagraphStyle→#115069 |
| **合计** | **17** | **21** | 6 个类 |

- 与消费类 `schema_reference` 的 used 合计 21 一致：ParagraphStyleName 4/4、ParagraphStyleTimer 4/4、TFeedbackLabelDescriptor.ParagraphStyle 5/5、TDebugLabelDescriptor.ParagraphStyle 4/4、TCityLabelDescriptor.ParagraphStyle 2/2、TMountainLabelDescriptor.ParagraphStyle 1/1、TUITacticalShootingCursorResource.ParagraphStyle 1/1 —— **所有 ParagraphStyle\* 槽 fill 都是 100%**，看起来是必填。
- 逐对象入度：**#18605→2、#18610→6、#113482→4、#113598→7、#113610→1、#115069→1**。直方图：1×2、2×1、4×1、6×1、7×1。
- 17 个直接引用者里 12 个 top-level（4 RuseChrono + 5 Feedback + 2 City + 1 Mountain），非 top 的 5 个是 4 个 TDebugLabelDescriptor + 1 个 TUITacticalShootingCursorResource。

### 3.2 出边

**0 条**。6 个实例只有 Int32 标量（Alignment/VerticalAlignment），没有任何 ObjectReference/List/TRAN/字符串；前向闭包就是各自自身。它不引用 TTextStyle/TTextFormatScript/字体，反之也不被它们引用——这些是引用者上并列的兄弟字段。

### 3.3 消费链：谁在用它

**A. 战术准星 — TUITacticalShootingCursorResource #115047 → #115069（A=1,V=2）**

```text
TWorldInterface #115030 (top)
  .SelectionFeedbackManager  → #115034 TCurrentSelectionFeedbackManager (top) ┐
  .ProductionFeedbackManager → #115035 TCurrentProductionFeedbackManager (top) ┤ 两个都 .TacticalFeedbackResource
                                                                               └→ #115040 TUIWargame2TacticalShootingFeedbacksResource (top)
                                                                                    .CursorResource → #115047 TUITacticalShootingCursorResource
#115047.ParagraphStyle → #115069 TParagraphStyle  (Alignment=1, VerticalAlignment=2)
#115047.TypeFace = TRAN[194] ToVector ; UILayer=TRAN[282] IntrinsicOperatorOr
#115047.TextStyle_WithinRange/Bonus → #115070 ; OutOfRange/Unseen/Invalid → #115071 ; Blocked → #115072
```

**B. Feedback 浮字 — TWorldInterface #115030.FeedbackTextManager → TFeedbackTextManager #115033 → FeedbackDescriptors[0..4]**

| index | TFeedbackLabelDescriptor | ParagraphStyle | TextStyle |
|---:|---|---|---|
| 0 | #113608 (top) | **#113610**（0 属性，全默认） | #113609 |
| 1 | #113611 (top) | **#113598** | #113612 |
| 2 | #113613 (top) | **#113598** | #113614 |
| 3 | #113615 (top) | **#113598** | #113616 |
| 4 | #113617 (top) | **#113598** | #113618 |

五者 `TextTypeface=TRAN[204] Scene_2D_Interface`、`UI3DLayer=TRAN[61] Zoom12bis`、`LabelReferentiel→#113607 TModernWarfareLabelTransformation`。

**C. Debug 浮字 — TWorldConstantes #115029 → TGfxDescriptorDebugLabel → TDebugLabelDescriptor → #113482（V=2）**

| TWorldConstantes 字段 | TGfxDescriptorDebugLabel | _ShortDatabaseName | TDebugLabelDescriptor | ParagraphStyle |
|---|---|---|---|---|
| GfxTextAdjustedArtilleryShot | #113479 top | GfxDescriptorAdjustedArtilleryShotLabel | #113480 | **#113482** |
| GfxTextCritic | #113485 top | GfxDescriptorCriticLabel | #113486 | **#113482** |
| GfxTextDebugIA | #113495 top | GfxDescriptorDebugLabel | #113496 | **#113482** |
| GfxTextStun | #113499 top | GfxDescriptorStunLabel | #113500 | **#113482** |

**D. 城市 / 山脉标签（三个都是 top-level、0 入边）→ #113598（A=1）**

| 描述符 | TextTypeface | TextStyle | MaxDistance / MinDistance |
|---|---|---|---|
| TCityLabelDescriptor #113594 | TRAN[199] TIR_Missile | #113597 | MaxDistance **340000.0** |
| TCityLabelDescriptor #113600 | TRAN[202] FX_Tir_bombe | #113601 | MaxDistance **2147483648.0** |
| TMountainLabelDescriptor #113604 | TRAN[202] FX_Tir_bombe | #113606 | MinDistance 6000.0 / MaxDistance 270000.0 |

三者 LabelReferentiel 分别是 #113590（CityLabelReferentiel）/ #113590 / #113602（MountainLabelReferentiel）。

**E. RuseChrono 计时标签 → #18605 / #18610**

```text
TGamePhaseManagerDescriptor #18571 (top) .GamePhaseDescriptorList → #18572 TWargameGamePhaseDescriptor, #18573 TDeploiementGamePhaseDescriptor
#18572.ZoneManagerDescriptor → #18574 TCommandementZoneManagerDescriptor (top)
#18573.ZoneManagerDescriptor → #18575 TDeploiementZoneManagerDescriptor (top)
TWorldInterface #115030.ScriptZoneManagerDescriptor → #115036 TScriptZoneManagerDescriptor (top)

#18574 / #18575 / #115036 .CommandPointFeedbackDescriptor → #18582 / #18591 / #115041 TGfxDescriptorRuseChrono
   → TRuseChronoLabelDescriptor #18595 (top) .ParagraphStyleName & .ParagraphStyleTimer → #18605
#18574 / #18575 / #115036 .ReinforcementText{Land,Sea,Air}FeedbackDescriptor
   → #18588–#18590 / #18592–#18594 / #115042–#115044 TGfxDescriptorRuseChrono
   → #18601 / #18602 / #18603 TRuseChronoLabelDescriptor (top) .ParagraphStyleName & .ParagraphStyleTimer → #18610
```

### 3.4 共享对象（不要就地改）

| TParagraphStyle | 入度 | 谁共用 |
|---|---:|---|
| #113598（A=1） | 7 | #113594、#113600（City）；#113604（Mountain）；#113611、#113613、#113615、#113617（Feedback 1–4） |
| #18610（V=4） | 6 | #18601/#18602/#18603 的 ParagraphStyleName + ParagraphStyleTimer（3 个增援标签 × 2 槽） |
| #113482（V=2） | 4 | #113480、#113486、#113496、#113500 四个 Debug 标签 |
| #18605（A=1,V=1） | 2 | #18595 的 ParagraphStyleName + ParagraphStyleTimer（1 个标签 × 2 槽） |
| #113610（空） | 1 | #113608.ParagraphStyle（Feedback[0]） |
| #115069（A=1,V=2） | 1 | #115047.ParagraphStyle（准星，6 个 TextStyle_* 共用） |

### 3.5 可达性

- **反向祖先并集 51 对象 / 28 top-level**：TParagraphStyle 6、TGfxDescriptorRuseChrono 12、TRuseChronoLabelDescriptor 4、TGfxDescriptorDebugLabel 4、TDebugLabelDescriptor 4、TFeedbackLabelDescriptor 5、TCityLabelDescriptor 2、TMountainLabelDescriptor 1，以及 TGamePhaseManagerDescriptor、TWargameGamePhaseDescriptor、TDeploiementGamePhaseDescriptor、TCommandementZoneManagerDescriptor、TDeploiementZoneManagerDescriptor、TScriptZoneManagerDescriptor、TWorldConstantes、TWorldInterface、TFeedbackTextManager、TCurrentSelectionFeedbackManager、TCurrentProductionFeedbackManager、TUIWargame2TacticalShootingFeedbacksResource、TUITacticalShootingCursorResource 各 1。
- 祖先里 **没有任何 TUnite\*** 类；Unit_T34_85M #19914 的前向闭包 295 个对象 ∩ 本类 6 = **0**。全库 2,204 个 TUniteAuSolDescriptor / 2,641 个 TUniteDescriptor 都到不了。
- 结论：这是**全局 UI 样式**，不是单位/模块字段；不能在单位对象页沿引用找到它。

## 4. 运行时 / EXE / 社区证据

### 4.1 EXE 字段表：7 个运行时字段，NDF 只声明 2 个

`data/orig/WarGame3.exe.orig` @ **0x1577508** 的字符串块是 `TParagraphStyle`，后跟 7 个字段名：
`Alignment, VerticalAlignment, InterLine, LineWidth, Balanced, BigWordAction, MaxLine`（紧接 0x1577574 就是 TTextStyle 的 10 个字段名：Bold、Italic、SubOrSuperScript、FontSize、Offset、ColorUp、ColorBottom、ColorStroke、Stroke、AllowSmallFont）。

属性注册函数 **VA 0x7a5ee0（文件 0x3a52e0）** 依次把下列字段名 push 进去（字符串 xref 正是 0x7a5eeb…0x7a5f81）、每个经工厂构造字段描述符后 `call 0x5658a0` 挂进字段表；再把工厂 vtable 经 MSVC RTTI 解析（vtable[-1] → COL → TypeDescriptor）即可得到 C++ 类型：

| 字段 | 偏移 | C++ 类型（RTTI） | 注册工厂 → vtable | 默认（构造） | NDF |
|---|---:|---|---|---:|---|
| **Alignment** | 0x0c | `int`（H） | 0x544760 → 0x194f2bc | 0 | ✅ pid 409 |
| **VerticalAlignment** | 0x10 | `int`（H） | 0x544760 → 0x194f2bc | 0 | ✅ pid 410 |
| InterLine | 0x14 | `float`（M） | 0x544860 → 0x194f214 | 0.0 | ❌ |
| LineWidth | 0x18 | `float`（M） | 0x544860 → 0x194f214 | 0.0 | ❌ |
| Balanced | 0x1c | `bool`（_N） | 0x545460 → 0x194f364 | false | ❌ |
| BigWordAction | 0x20 | `int`（H） | 0x544760 → 0x194f2bc | 0 | ❌ |
| MaxLine | 0x24 | `unsigned int`（I） | 0x5447e0 → 0x194f2f4 | 0 | ❌ |

- **默认构造函数 VA 0x7a08a0**：分配 0x28 字节（40 B，call 0x556f90），把 vtable 0x1977f00 写入 [esi]（0x7a08e8），随后 [esi+0xc]、+0x10、+0x14、+0x18、byte +0x1c、+0x20、+0x24 全部置 0（0x7a08f0–0x7a0917）→ **7 个字段默认全 0/false**，对象大小 0x28。
- vtable **0x1977f00**：vtable[-1]→COL 0x1b4d9a4→TD 0x1e3e0bc→名字 `.?AVTParagraphStyle@Eugen@@`。确认 vtable 属于本类。
- EXE-only 5 字段的**语义只是按名字推测**（未实测）：
  - `InterLine`（float）= 行距（inter-line）——单位/倍率未知；
  - `LineWidth`（float）= 行宽 / 换行阈值；
  - `Balanced`（bool）= 均衡断行（让各行长度均衡）；
  - `BigWordAction`（int）= 超长词（宽于行）时的处理动作（枚举取值未知）；
  - `MaxLine`（uint）= 最大行数（0 可能 = 不限）。
- 这 5 个字段**在 NDF 完全写不了**：无属性名、无属性 id、无声明；只能在运行时内存补丁/DLL hook 层面碰（本档无通道）。

### 4.2 RTTI

`archive/shelved/reverse_engineering/re_rtti.txt`：

- L3366 `.?AVTParagraphStyle@Eugen@@`（本类）；L3367–3378 是相邻的 `TTextStyle`、`TTextModifier`、`TTextModifier_StyleChange`、`TTextModifier_RelativeStyleChange(_Color)`、**`TTextModifier_Justification`**、`TTextModifier_PenPosition`、`TTextModifier_Jump`、`TTextFormatScriptCommand`、`TTextFormatScript`、`TTFSCommand_StyleChange`、`TTFSCommand_AbstractSymbol`。
- L5604–5607 `TPropertyTraits<refptr<TParagraphStyle>>` 等 4 条；L5690 `TPropertyFastAndDumbReadWriteField<refptr<TParagraphStyle>>`。→ 运行时确有 `refptr<TParagraphStyle>` 字段类型（和引用者的 ParagraphStyle 字段对应）。
- `TTFSCommand` 的 RTTI 具体类只有 `TTFSCommand_StyleChange` / `TTFSCommand_AbstractSymbol` / `TTFSCommand_UISymbol` / `TTFSCommand_AlternativeUISymbol`：**没有段落样式切换命令**；NDF 的 `TTFSCommand_StyleChange.Style` 只接 TTextStyle。行内改对齐若存在，只可能是 RTTI 里的 `TTextModifier_Justification`（NDF 无入口）。
- RTTI 还有 `evector<refptr<TTextStyle>>` 的 property traits（TTextStyle 档已记）；未找到 `vector<refptr<TParagraphStyle>>` 或 NDF 中的 List<TParagraphStyle>。

### 4.3 社区 / 仓库 / 检索

- **rd_mod** `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` **L284**：`样式 | TTextStyle(18)、TParagraphStyle(6)、字体 import | ⚠️ 数据在，字体资源未定位`。这是唯一直接点名本类的社区资料：只确认 6 个实例，无字段语义、无枚举。
- **WGRD-Mod-Toolkit**：`parameters/visuals.md`（41 行，通读）、`text-settings.md`（13 行，翻译/语言）、`interface.md`（38 行，UI 布局/TextColorList 等）——**无 TParagraphStyle / Alignment** 条目。`interface.md` 的 `AlignementToFather/AlignementToAnchor` 是控件锚点，不属本类。
- **旧浅层档**：`docs/modules/03-visual.md`、`docs/modules/00-overview.md` grep TParagraphStyle/ParagraphStyle/Paragraph 0 命中；`docs/UNIT_SCHEMA.md` 仅 L420 一行 `TParagraphStyle | 6 | 2 | VerticalAlignment, Alignment`；`docs/UNIT_AUTHORING_GUIDE.md` 0 命中。
- **旧数据审计**：`archive/shelved/bigmek_data/schema/component_audit.json` details.TParagraphStyle：count 6 / prop_count 2 / Alignment 3 / VerticalAlignment 4 / missing_props 2 / missing_count 2 / sample_ids [18605,18610,113482,113598]；`archive/shelved/bigmek_data/schema/class_schema_all.json` L9472–9489 同值。
- **web_search**：`"TParagraphStyle" "Wargame Red Dragon"`、`"TParagraphStyle" Eugen NDF`、`Wargame Red Dragon NDF TTextStyle font paragraph style` 三组查询均无相关公开资料（返回的是无关同名库/游戏维基）。**本类无公开社区语义文档**。
- `data/reports/missing_props.txt` L713–715 把 `ParagraphStyle`、`ParagraphStyleName`、`ParagraphStyleTimer` 列为未文档化属性（与 schema_reference 的 auto 释义一致）。

## 5. 典型样本（原样）

**① 战术准星 — TUITacticalShootingCursorResource #115047（一个 ParagraphStyle 槽）**

```text
TUITacticalShootingCursorResource #115047
  ParagraphStyle → #115069 TParagraphStyle { Alignment=1, VerticalAlignment=2 }   ← 本类
  TypeFace = TRAN[194] ToVector ; UILayer=TRAN[282] IntrinsicOperatorOr
  CursorColor_Default=(255,255,117,255) ; CursorColor_OutOfRange/Unseen/Blocked=(0,0,255,255)
  CursorColor_Invalid=(128,128,128,255) ; CursorColor_Inefficient=(0,0,255,255)
  TextStyle_WithinRange → #115070 TTextStyle ; TextStyle_Bonus → #115070
  TextStyle_OutOfRange → #115071 ; TextStyle_Unseen → #115071 ; TextStyle_Invalid → #115071
  TextStyle_Blocked → #115072
  BlinkInterval=0.5 ; PrecisionIndicatorWithinRange='+++++' ; PrecisionIndicatorOutOfRange='-----'
```

**② Feedback[0] vs Feedback[1] — 空段落样式与共享段落样式**

```text
TFeedbackTextManager #115033.FeedbackDescriptors[0] → #113608 TFeedbackLabelDescriptor
  ParagraphStyle → #113610 TParagraphStyle {}          ← 0 属性 = 全默认
  TextStyle → #113609 (FontSize 14, 灰 128, ColorStroke 黑, Stroke=True, AllowSmallFont=True)
  TextTypeface=TRAN[204] Scene_2D_Interface ; TotalTime=5.0 ; FadeOutTime=1.5
  InitialOffset=10.0 ; FinalOffset=200.0 ; UseInputColor=True
FeedbackDescriptors[1] → #113611 → ParagraphStyle → #113598 { Alignment=1 } ; TextStyle → #113612
FeedbackDescriptors[2] → #113613 → ParagraphStyle → #113598             ; TextStyle → #113614
FeedbackDescriptors[3] → #113615 → ParagraphStyle → #113598             ; TextStyle → #113616
FeedbackDescriptors[4] → #113617 → ParagraphStyle → #113598             ; TextStyle → #113618
```

**③ Debug 浮字 — #113480 → #113482（V=2）**

```text
TWorldConstantes #115029.GfxTextAdjustedArtilleryShot → #113479 TGfxDescriptorDebugLabel
  → DebugLabelDescriptor → #113480 TDebugLabelDescriptor
       ParagraphStyle → #113482 TParagraphStyle { VerticalAlignment=2 }   ← 4 个 Debug 共用
       TextStyle → #113481 ; Typeface=TRAN[194] ToVector ; UI3DLayer=TRAN[61] Zoom12bis
       Margins=(5.0,3.0) ; DefaultColor=(128,128,128,128) ; DefaultLineColor=(255,255,255,255)
  #113486 / #113496 / #113500 同型，ParagraphStyle 也都 → #113482
```

**④ 城市 / 山脉 → #113598（A=1）**

```text
TCityLabelDescriptor #113594 (top) → ParagraphStyle #113598 { Alignment=1 } ; TextStyle #113597 ; TextTypeface TRAN[199] TIR_Missile ; MaxDistance=340000.0
TCityLabelDescriptor #113600 (top) → ParagraphStyle #113598              ; TextStyle #113601 ; TextTypeface TRAN[202] FX_Tir_bombe ; MaxDistance=2147483648.0
TMountainLabelDescriptor #113604 (top) → ParagraphStyle #113598         ; TextStyle #113606 ; TextTypeface TRAN[202] FX_Tir_bombe ; MinDistance=6000.0 ; MaxDistance=270000.0
```

**⑤ RuseChrono — #18595→#18605（A=1,V=1）；#18601/#18602/#18603→#18610（V=4）**

```text
TRuseChronoLabelDescriptor #18595 (top)  UI3DLayer=TRAN[61]; TextTypefaceName=TRAN[62]; TextTypefaceTimer=TRAN[63]
  ParagraphStyleName  → #18605 { Alignment=1, VerticalAlignment=1 }
  ParagraphStyleTimer → #18605
  TextStyleName → #18606 ; TextStyleTimer → #18607 ; TFSName → #18608 ; VisibilityRange=TRAN[64] UI3DLayer_Wargame
TRuseChronoLabelDescriptor #18601 (top; 同 #18602,#18603)
  ParagraphStyleName/ParagraphStyleTimer → #18610 { VerticalAlignment=4 } ; TextStyleName→#18611 ; TextStyleTimer→#18607
  VisibilityRange=TRAN[58] CommandZoneManagerProxy ; FadeDuration=0.5
```

## 6. 怎么用、怎么改

### 6.1 入口（按目标找）

| 想改的文字 | 从哪个描述符进 | 引用的 TParagraphStyle | 入度 |
|---|---|---|---:|
| 战术准星文字（6 状态） | TUITacticalShootingCursorResource #115047.ParagraphStyle | #115069 | 1 |
| Feedback[0] | TFeedbackTextManager #115033.FeedbackDescriptors[0] → #113608.ParagraphStyle | #113610（空） | 1 |
| Feedback 1–4 | 同上 index1–4 → #113611/#113613/#113615/#113617.ParagraphStyle | #113598 | 7 |
| 城市标签（2 个描述符） | TCityLabelDescriptor #113594 / #113600 .ParagraphStyle | #113598 | 7 |
| 山脉标签 | TMountainLabelDescriptor #113604.ParagraphStyle | #113598 | 7 |
| Debug 浮字（4 种） | TWorldConstantes #115029.GfxText* → TGfxDescriptorDebugLabel → TDebugLabelDescriptor.ParagraphStyle | #113482 | 4 |
| CommandPoint 计时标签 | TRuseChronoLabelDescriptor #18595 .ParagraphStyleName / .ParagraphStyleTimer | #18605 | 2 |
| 陆/海/空增援标签 | TRuseChronoLabelDescriptor #18601/#18602/#18603 .ParagraphStyleName / .ParagraphStyleTimer | #18610 | 6 |

### 6.2 改值

- 只改 NDF 两个字段：`Alignment`、`VerticalAlignment`（Int32 整数）。不要用布尔字符串，也不要把 1 当 True。
- 入度 1 的 **#113610、#115069** 可以直接改（影响面仅 Feedback[0] / 准星）。
- 共享的 **#113598（7）、#18610（6）、#113482（4）、#18605（2）**：**先 clone 一个新 TParagraphStyle**（只复制原对象的 0–2 个 Int32 行，给新 id），把要改的那一个引用槽重指到 clone，其余槽保留原对象。
- 两个 RuseChrono 槽（Name/Timer）在 4 个标签里都同指：如果只想改 Name 或只改 Timer，克隆后只重指那一槽（T-PARAGRAPHSTYLE-06）。
- 改完只有对齐变化；字号/颜色/描边/小字号仍在兄弟 TTextStyle，字体族仍在引用者的 typeface TRAN。NDF 不能改 InterLine 等 5 个 EXE-only 字段。

### 6.3 clone 隔离（clone 策略）

1. 复制目标 `TParagraphStyle` 的现有属性行（例如 #113598 只有一行 `Alignment=1`），新对象 id，加上要改的新值（如 `Alignment=2`）。
2. 只把目标那个引用槽（`TFeedbackLabelDescriptor.ParagraphStyle` / `TCityLabelDescriptor.ParagraphStyle` / `TRuseChronoLabelDescriptor.ParagraphStyleName` …）指向 clone。
3. 不需要顶层标志/名字（原 6 个也没有）；不要改引用者别的字段。它是叶子，**不需要回改下游**。
4. 不要为绕共享去 clone TCityLabelDescriptor / TMountainLabelDescriptor（它们是顶层描述符，引擎按类枚举的机制未证）；clone 段落样式就已经隔离。

### 6.4 快速例子

- **想让反馈 1–4 左对齐**：clone #113598（带 `Alignment=1`）→ 改 `Alignment=0` → 把 #113611/#113613/#113615/#113617 的 `.ParagraphStyle` 逐格重指；城市/山脉仍用 #113598；不要动 #113608 的 #113610。
- **想试「居中→右对齐」是否真的生效**：先改入度 1 的 #115069（准星）`Alignment` 1→2，看准星文字位置；不影响任何其它 UI。
- **想给 Feedback[0] 居中**：给 #113610 加一行 `Alignment=1`（原 0 属性，全默认），与其它 4 条反馈对照（T-PARAGRAPHSTYLE-03）。
- **新建最小默认样式**：克隆 #113610（0 属性）；或者克隆 #115069 的 2 行再改。

### 6.5 给编辑器 / KB 的展示句

“段落样式：只管文字段落的水平/垂直对齐（NDF 里只有 `Alignment`、`VerticalAlignment` 两个整数）。全局 UI 对象，不在单位里；6 个对象中 #113598（城市/山脉/反馈 1–4）、#18610（增援标签）、#113482（4 个 Debug 标签）、#18605（指挥点）是共享的，改之前先 clone。”

## 7. 坑

1. **NDF 只有 2 个字段**：不要写 `InterLine`/`LineWidth`/`Balanced`/`BigWordAction`/`MaxLine`——它们只在 EXE（注册函数 0x7a5ee0），全库 1,996 个属性名 0 命中，严格 schema 会拒绝。
2. **0/6 顶层、0/6 有名字**：不能按名字搜，只能从引用者的 `ParagraphStyle` / `ParagraphStyleName` / `ParagraphStyleTimer` 槽进入。
3. **不在任何单位链上**：T-34 前向闭包 295 ∩ 本类 6 = 0；反向祖先 51 对象无 TUnite*。别当单位模块、别挂 Modules。
4. **#113598 入度 7**：2 个城市 + 1 个山脉 + 4 个反馈共用；就地改会同时改 4 种 UI。
5. **#18610 入度 6 / #18605 入度 2**：每行 label 的 Name 与 Timer 两槽同指，改一个对象会动两段文字。
6. **#113482 入度 4**：4 个 Debug 浮字全部共用。
7. **准星只有一个 ParagraphStyle**（#115069）：6 个 TextStyle_* 状态共用 → 不能按状态分别设对齐。
8. **Feedback[0] 特例**：#113608 用空对象 #113610，其余 4 个反馈用 #113598（A=1）；不要以为 5 个反馈共用同一段落样式。
9. **只管对齐**：字号/颜色/描边/AllowSmallFont 在兄弟 `TTextStyle`；字体族在引用者的 TRAN；文案在本地化/运行时；位置与时长在 LabelReferentiel / TotalTime 等。
10. **枚举是整数不是布尔**：Alignment 只见到 1（3 个对象）；VerticalAlignment 见到 1/2/4。把 1 当 True 或猜「1=左对齐」都不可靠；枚举名不在 NDF、EXE 字符串表或 RTTI 里。先按 T-PARAGRAPHSTYLE-01/02 实测。
11. **缺省字段=0 来自 EXE 构造函数**（VA 0x7a08a0 清零）；#113610 无属性即全默认，#113598 缺 VerticalAlignment 也是 0。默认 0 的视觉含义（是否=Left/Top）仍需 T-PARAGRAPHSTYLE-03。
12. **没有继承**：0 出边，不存在「继承上一个/父样式」；缺省只是构造默认 0。
13. **先备份、先 clone**：共享对象一处改，多处同时变，难以归因。
14. **改对齐不改文字/换行宽度**：EXE-only 的 LineWidth/MaxLine 默认 0 可能表示不限，但 NDF 写不了。
15. **top-level、0 入边 ≠ 没人用**：TCity/TMountain 三个描述符靠顶层枚举/管理器显示；不要为绕共享 clone 顶层描述符——clone TParagraphStyle 即可。

## 8. 试验规格（`tests[].status = not_run`；由 lead 统一测试通道执行，本 Agent 不启动游戏）

### T-PARAGRAPHSTYLE-01 — 解码 Alignment 枚举（水平对齐）

- **做法**：用入度 1 的 #115069（TUITacticalShootingCursorResource #115047.ParagraphStyle；原 A=1,V=2）或 #113610（Feedback[0]）：逐次把 Alignment 改为 0、2、3（其余不动），进游戏触发对应文字（准星文字 / Feedback[0] 浮字），对同一参照物（准星中心/反馈锚点）截图，判断文字块是左、居中、右还是两端对齐，或完全没变化。再用共享 #113598（A=1）把 1→0/2，看城市名位置是否同步变化。
- **预期**：0=Left、1=Center、2=Right、3=Justify（当前 3 个有值实例全是 1，城市名/准星文字/反馈字都像居中）。若 1→0 毫无视觉差异 → 记「字段可能未被当前渲染器消费」并查截图范围。
- **result**：未执行。

### T-PARAGRAPHSTYLE-02 — 解码 VerticalAlignment

- **做法**：用 #113482（V=2，4 个 Debug 标签共用）或 #115069（V=2）：逐次改成 0、1、3、4（保持 Alignment=1），看文字块相对锚点/文本框的上/中/下位置；能造多行文字更明显。对照原样：#18605(V=1) 指挥点标签、#18610(V=4) 增援标签的位置。
- **预期**：1=Top、2=Center、4=Bottom（像位值枚举），0=默认=Top；测 3 是否合法、越界是否崩溃。
- **result**：未执行。

### T-PARAGRAPHSTYLE-03 — 缺省字段 = 0 与 #113610 全默认

- **做法**：先截原版 #113608（Feedback[0]）的反馈文字；给 #113610 显式加 A=0、V=0 再截图（应不变）；再设 A=1（同 #113598）比较反馈[0]与反馈[1..4]是否趋同；在 #18610 显式写 A=0 看有无变化；在 #113598 显式写 V=0 对比。
- **预期**：缺省=0（EXE 构造函数清零），显式 0 不改变任何像素、补 A=1 使反馈[0]向其它反馈靠拢。若显式 0 反而变化 → 说明反序列化/渲染另有非零默认或「未设置」状态。
- **result**：未执行。

### T-PARAGRAPHSTYLE-04 — 共享影响面实测

- **做法**（一次只改一个）：(a) #113598 A 1→0/2 → 看两档城市 #113594/#113600、山脉 #113604、反馈 #113611/#113613/#113615/#113617 全变；#113608、准星、Debug 应不变。(b) #113482 V 2→1 → 4 个 Debug 浮字同时变。(c) #18610 V 4→1 → 陆/海/空增援同时变，Name 与 Timer 一起变。(d) #18605 改值 → 指挥点标签文字变。
- **预期**：21 条入边对应的可见面全部同步；反向验证入度表与 used 计数。若某对象不随动，记下可能未渲染/模式未启用，不要据此否定边。
- **result**：未执行。

### T-PARAGRAPHSTYLE-05 — clone 隔离

- **做法**：克隆 #113598（A=1）→ 改 A=2；只把 #113594.ParagraphStyle 重指 clone。检查 #113594 变，#113600、#113604、#113611/#113613/#113615/#113617 不变。再克隆 #18610，把 #18601.ParagraphStyleTimer 单槽改指 clone，验证只影响 #18601 的 Timer 段；另给 #113610 加属性确认只影响 Feedback[0]。
- **预期**：只变被重指的那一槽；TParagraphStyle 是叶子，无下游要改。若引擎对 id/顶层有隐藏要求则记录报错。
- **result**：未执行。

### T-PARAGRAPHSTYLE-06 — Name 与 Timer 两槽是否独立消费

- **做法**：克隆 #18605 → 改 V=4，仅把 #18595.ParagraphStyleTimer 重指 clone（Name 仍→#18605），看指挥点标签名字段与计时段垂直位置是否不同；再拆 #18601 的两槽同法。
- **预期**：两槽分别被读取，两段位置分别变；若一样 → 同一布局器统一处理或第二槽未用（记入 open_questions）。
- **result**：未执行。

### T-PARAGRAPHSTYLE-07 — EXE-only 字段与越界值

- **做法**：A) 用现有 NDF 写入通道尝试给某 TParagraphStyle 加 InterLine=-2.0 / LineWidth=100.0 / Balanced=True / BigWordAction=1 / MaxLine=2 → 预期严格 schema 拒绝（记录报错）。B) 若 lead 有内存补丁/DLL hook 通道：按 §4 偏移改 #113598 运行态对象，看多行城市名/反馈的换行（InterLine 放大→行距大；LineWidth 变小→提前换行；MaxLine=1→只留一行；Balanced/BigWordAction 记录行为）；否则保持未知。C) clone 一个样式，设 Alignment=99、VerticalAlignment=7，看是回退默认、忽略还是崩溃。
- **预期**：A 拒绝；B 需越权通道；C 未定义行为（可能崩溃），只在测试副本做。
- **result**：未执行。

### T-PARAGRAPHSTYLE-08 — 引用槽必填性/删除测试

- **做法**：测试副本里删掉 #115047.ParagraphStyle、或 #18595.ParagraphStyleName、或 #113598 的 .ParagraphStyle（城市/反馈会一起失样式），看是回退默认、无对齐、还是崩溃/加载失败。7 个 ParagraphStyle* 字段 fill 均 100%，推测必填。
- **预期**：缺引用或回退默认、或访问时空指针崩溃；记录哪种描述符更敏感，写进用法「不要删这个字段」。
- **result**：未执行。

## 9. 未知 / open_questions

1. **Alignment 枚举**：3 个有值实例全是 1；0（默认）与 2、3、>3 的效果未知。是否 0=Left / 1=Center / 2=Right / 3=Justify？（T-PARAGRAPHSTYLE-01）
2. **VerticalAlignment 枚举**：1/2/4 是不是 Top/Center/Bottom 的位式枚举（0=默认=Top）？3 是否合法？还有别的值吗？（T-PARAGRAPHSTYLE-02）
3. 这两个字段在当前版本里真的被渲染器消费吗？（6 个实例都被引用不代表 UI 一定读它；若 1→0 无视觉变化要回头判断。）
4. 缺省字段是否严格等价于显式 0？构造函数清零只能证明内存默认 0；反序列化/渲染层可能有「未设置」状态。（T-PARAGRAPHSTYLE-03）
5. `ParagraphStyleName` 与 `ParagraphStyleTimer` 是否被独立读取、各画哪一段（名称 vs 计时）？4 个 RuseChrono 标签两槽永远同指同一对象，数据上无法区分。（T-PARAGRAPHSTYLE-06）
6. EXE-only 的 5 个字段运行时是否被读？NDF 无法设置；它们是否永远停在默认 0，或由代码在构造后赋值？内存补丁后换行/行距实际效果如何？（T-PARAGRAPHSTYLE-07）
7. 为什么 NDF 只导出 7 个字段中的 Alignment/VerticalAlignment？旧版遗留还是刻意只开放对齐？5 个未导出字段对 NDF 加载的 6 个对象是否真为默认 0？
8. Alignment 真是水平对齐吗？名字只写 Alignment，与 VerticalAlignment 成对、消费场景是居中标签 → 推断为水平对齐；若实际是别的含义需改本档。
9. `TTextModifier_Justification`（RTTI 有、NDF 无）与其它 TTextModifier_* 是否在运行时持有/消费 TParagraphStyle，或能生成它？NDF 之外是否还有运行态 TParagraphStyle 实例？RTTI 只找到 evector<refptr<TTextStyle>>，没找到 TParagraphStyle 的 List。
10. TTFSCommand 系列（RTTI：StyleChange/AbstractSymbol/UISymbol/AlternativeUISymbol）没有段落样式切换命令；#18608 的 7 个 TFS 键只指向 TTextStyle/UISymbol。行内改对齐是否只能靠运行时 TTextModifier_Justification？NDF 无入口。
11. 为何 TFeedbackLabelDescriptor #113608（FeedbackDescriptors[0]）用空对象 #113610，而 index1–4 都用 #113598（A=1）？是设计（第 0 条左对齐）还是漏填？#113610 全默认与 #113598 的可见差异多大？
12. clone TParagraphStyle 并重指引用槽是否安全（是否需顶层标志/注册）？预计纯指针，需 T-PARAGRAPHSTYLE-05 确认。
13. 6 个实例 id 分两块（#18605/#18610 在前；#113482/#113598/#113610/#115069 在后）是否说明不同批次/生成器？为什么 3 个 Alignment=1 的等价对象没合并（#18605/#113598/#115069）？
14. TCityLabelDescriptor / TMountainLabelDescriptor 三个 top-level、0 入边描述符各对应哪些可见文字/何时生效？#113598 一改影响它们，具体归属需类似 TTextStyle 档 T-TEXTSTYLE-08 的实验。

## 10. 来源与复算

- `docs/modules/DEEP_PLAN.md` §2–§3（深度档案字段、验收标准、tests 只写规格）。
- `data/reports/schema_reference.json` → TParagraphStyle **L6229–6265**；消费类中 7 个 `ParagraphStyle*` 属性的 used 合计 21（fill 均 1.0）。
- `data/schema/unit_schema/class_schema_all.json` **L9472–9489**（6 对象 / 2 属性 / occurrences 3 与 4）。
- `data/ndf/everything.ndfbin` 只读重算（`core/ndf.py` / `core/ndf_explore.py`）；本轮 `%TEMP%` 脚本：`tps_explore1.py`、`tps_refs.py`、`tps_consumers.py`、`tps_graph2.py`、`tps_ancestry.py`、`tps_chains.py`、`tps_chains2.py`、`tps_propnames.py`、`tps_exe.py`、`tps_pe.py`、`tps_ptrs.py`、`tps_xrefs*.py`、`tps_dis*.py`、`tps_factory.py`、`tps_rttiresolve.py`、`tps_vtable2.py`、`tps_ctor3.py`、`tps_verifyvt.py`。
- `data/orig/WarGame3.exe.orig`：**@0x1577508–0x1577590**（TParagraphStyle 7 字段名串块，紧邻 TTextStyle）；字段串 xref VA 0x7a5eeb…0x7a5f81；**注册函数 VA 0x7a5ee0**（FO 0x3a52e0）；**构造 VA 0x7a08a0**；vtable **0x1977f00**（COL 0x1b4d9a4 → TD 0x1e3e0bc）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L3366（TParagraphStyle）、L3368–3378（TTextModifier_*/TTextFormatScript/TTFSCommand_*）、L5604–5607、L5690（refptr<TParagraphStyle> 的 property traits）。
- `archive/shelved/bigmek_data/schema/component_audit.json`（details.TParagraphStyle）、`archive/shelved/bigmek_data/schema/class_schema_all.json` L9472–9489。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` **L284**（唯一直接点名本类的社区资料）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/` 的 `visuals.md`（41 行）、`text-settings.md`（13 行）、`interface.md`（38 行）——通读，无本类条目。
- `docs/UNIT_SCHEMA.md` **L420**（仅一行 6/2）；`docs/NDF_DATA_GRAMMAR.md` L49–60、L63–68、L79；`docs/modules/03-visual.md`、`docs/modules/00-overview.md`、`docs/UNIT_AUTHORING_GUIDE.md` grep 0 命中。
- `docs/modules/deep/TTextStyle.json` / `.md`（兄弟档；TParagraphStyle 6 个、EXE 7 字段）；`docs/modules/deep/TGfxDescriptorRuseChrono.json` / `.md`（#18605 2 入边、#18610 6 入边）。
- `data/reports/missing_props.txt` L713–715（ParagraphStyle/ParagraphStyleName/ParagraphStyleTimer 未文档化）。
- `docs/GAME_TEST_PROTOCOL.md`（in-game 实验须截图/进程状态；本档 tests 未运行）。
- `web_search` 三组查询（"TParagraphStyle" "Wargame Red Dragon"；"TParagraphStyle" Eugen NDF；Wargame Red Dragon NDF TTextStyle font paragraph style）— 无相关公开资料。

### 复算命令（只读）

```powershell
$env:PYTHONIOENCODING='utf-8'
$py = 'C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py -c "import sys; sys.path.insert(0,'core'); import ndf; n=ndf.load(r'data/ndf/everything.ndfbin'); c=n.classes.index('TParagraphStyle'); pn={p.id:p.name for p in n.properties}; print([(o.id,[(pn[a],b.value) for a,b in o.props]) for o in n.objects if o.class_id==c])"
```

> 旁证（不属本类，供 TTextStyle 档复核）：TTextStyle 的 ColorUp/ColorBottom/ColorStroke 注册工厂 0x545260 的 RTTI 为 `TPropertyFastAndDumbReadWriteField<ColorBGRA>` → 引擎内颜色类型是 **BGRA**；NDF `Color32` 用 `<4B` 读出的元组很可能是 (B,G,R,A)，TTextStyle 档按 RGBA 记录的颜色名（如 “黄”）需要复核。
