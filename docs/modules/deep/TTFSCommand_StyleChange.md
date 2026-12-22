# TTFSCommand_StyleChange · TFS 指挥·样式变化（文本格式脚本内嵌样式切换命令）

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-22 · 作者 `deep-tfsstyle` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 取值 / 引用 / 闭包 / EXE 工厂与字段注册 = 只读重算 + 静态反汇编；**未启动游戏**，`default` / `DLC2_NOBODY` 的运行时触发与排版行为未实测）
>
> 配套机器可读档案：[`data/modules/deep/TTFSCommand_StyleChange.json`](../../../data/modules/deep/TTFSCommand_StyleChange.json)（DEEP_PLAN §2 全键；`key_fields` 覆盖全部声明属性）。

## 0. 一句话与一个 id 更正

**TTFSCommand_StyleChange 是文本格式脚本里「把文字切到某个 `TTextStyle`」的命令**：全库 2 个实例 `#18614`、`#18616` 各只有 1 个 `Style` 引用，分别指向 `TTextStyle #18621`（35000 字号、纯黄）与 `#18623`（35000 字号、灰→浅蓝渐变）。它们被唯一 `TTextFormatScript #18608.Commands` 的 `default` 与 `DLC2_NOBODY` 两个键引用；整条脚本只经 `TRuseChronoLabelDescriptor #18595.TFSName` 挂在 CommandPoint 3D 标签上，由 3 个 ZoneManager 共享，**任何单位都不可达**。

> **⚠ 更正派工消息的 id**：消息里写“2 实例（#18621/#18623 等）”，实际 **TTFSCommand_StyleChange 的实例是 `#18614` / `#18616`**；`#18621` / `#18623` 是它们 `Style` 指向的 `TTextStyle`（叶子样式对象）。被 `#18608` 引用的是 `#18614` / `#18616`，不是 `#18621` / `#18623`。按 id 搜类时请用类表/class-objs，别按 id 猜类。

| 速览 | 结论 |
|---|---|
| 它是什么 | `TTextFormatScriptCommand` 的直接子类：文本格式脚本里的一条「内嵌样式切换」命令 |
| 实例 | **2**：#18614（键 `default`）、#18616（键 `DLC2_NOBODY`）；class idx **76** |
| 声明属性 | **1**：`Style`（ObjectReference→`TTextStyle`，2/2 填充） |
| 它引用谁 | `Style`→`TTextStyle #18621`（#18614）/`#18623`（#18616） |
| 谁引用它 | 唯一 `TTextFormatScript #18608.Commands` 的两个键（每个入度 1）；无其它入边 |
| 共享 | 本层 0 共享（2 个 StyleChange、2 个 TTextStyle 入度各 1）；**共享在上游 `#18595`**：被 3 个 wrapper（#18582/#18591/#115041）引用 → 3 个 ZoneManager 共用一个 CommandPoint 标签、同一张 TFS |
| 单位可达 | **0**。T-34 #19914 前向闭包 295 对象 ∩ 14 对象反向闭包 = 0 |
| 运行时确定度 | 结构/值/引用 100% 确定；`default`/`DLC2_NOBODY` 是否 hashtag、作用范围、缺键回退 **未证** |

## 1. 数据画像

### 1.1 类声明与家族

| 项 | 值 |
|---|---|
| 类 | `TTFSCommand_StyleChange`，class idx **76**（紧邻 `TTextStyle` 72、`TTextFormatScript` 73、`TLabelTransform*` 74–75，后面是 `TTFSCommand_UISymbol` 77、`TUIResourceTexture` 78） |
| 实例 | **2**：#18614、#18616 |
| 声明属性 | **1**：`Style`（prop id **422**，ObjectReference） |
| 填充 / 总使用 | `Style` 2/2 = 1.0；总属性使用 2（每对象恰 1 条） |
| top-level | 0/2 |
| `ClassNameForDebug` / `_ShortDatabaseName` | 0/2 / 0/2（没有名字可用于搜索） |
| EXE 类 | 工厂 @`0x79bb3f`：size **0x14**、name VA `0x19780cc`、ctor `0x7a0b00`、基类 `[0x2024bdc]`=`TTextFormatScriptCommand`、结果 `[0x2024be4]` |
| 同父 TFS 的兄弟 | `TTFSCommand_UISymbol` 5 个（#18615/#18617–#18620）；`TTFSCommand_AbstractSymbol`、`TTFSCommand_AlternativeUISymbol`、`TTextFormatScriptCommand` 在本 NDF 无 class/实例（EXE 有 RTTI/工厂） |
| 父容器 | `TTextFormatScript #18608`（全库唯一，唯一字段 `Commands`，MapList 7 对：WideString→ObjectReference） |

继承（EXE 工厂）：

```
TTextFormatScriptCommand            (factory @0x79bc40; size 0x10; NDF 无 class)
 └─ TTFSCommand_StyleChange          (factory @0x79bb3f; size 0x14; NDF 2: #18614/#18616)
另：TTFSCommand_AbstractSymbol       (0x10, factory @0x79ba8f)
     └─ TTFSCommand_UISymbol         (0x48, factory @0xf8a5af; NDF 5)
     └─ TTFSCommand_AlternativeUISymbol (0x1c, factory @0xf8a4ff; NDF 0)
TTextFormatScript                    (0x18, factory @0x79bbef; NDF 1: #18608)
```

`TTFSCommand_*` 的 RTTI 具体类只有 `StyleChange` / `AbstractSymbol` / `UISymbol` / `AlternativeUISymbol`；**没有段落样式切换命令**（另见 `TParagraphStyle` 档）。RTTI 里另有 `TTextModifier_StyleChange`、`TTextModifier_RelativeStyleChange`、`_Color`、`TTextModifier_Justification` 等（`re_rtti.txt:3368–3374`），NDF 375 类没有这些类，与本类关系未证，不要混同。

### 1.2 两个对象全值

| 对象 | 父 TFS 键（MapList 顺序） | 实填属性 | `Style` → `TTextStyle` |
|---|---|---|---|
| **#18614** | `default`（第 0 项） | 1 条：`Style` | **#18621** |
| **#18616** | `DLC2_NOBODY`（第 2 项） | 1 条：`Style` | **#18623** |

- 2 个对象都非 top-level、无 `ClassNameForDebug`、无 `_ShortDatabaseName`、无任何其它属性。属性数 = 1。
- 属性 id = 422；EXE 字段注册：offset **0x10**、name VA `0x19780e4`、creator `0x794300`（与 `TRuseChronoLabelDescriptor.TextStyleName/TextStyleTimer` 同一 `refptr<TTextStyle>` 属性创建器）、注册器 `0x5658a0`。
- 构造器 @`0x7a0b00` 只做 `[esi]=vtable 0x1977ff0`、`[esi+0x10]=0`；size 0x14 = 基类 0x10 + **一个指针**。没有像 `TTFSCommand_UISymbol.SymetrieX` 那样的 EXE-only 隐藏字段。

### 1.3 父 `TTextFormatScript #18608` 的 7 个键

#18608 只有 1 个属性 `Commands`（prop id 415，MapList，7 对；键 **WideString**（内联 UTF-16）、值 **ObjectReference**）。NDF 中顺序如下；EXE RTTI 显示运行时容器是 `TFastHashMap<TEugString<wchar_t>, refptr<TTextFormatScriptCommand>>`，**MapList 顺序只是序列化顺序，不构成优先级证据**。

| # | 键 | 值对象 | 类 | 结果 |
|---|---|---|---|---|
| 0 | **`default`** | **#18614** | **TTFSCommand_StyleChange** | `.Style`→TTextStyle **#18621**（35000，黄） |
| 1 | `command` | #18615 | TTFSCommand_UISymbol | `Texture`→#18622 `com_unit_big.png`，BB 40000×20000，UseTextColor=True |
| 2 | **`DLC2_NOBODY`** | **#18616** | **TTFSCommand_StyleChange** | `.Style`→TTextStyle **#18623**（35000，灰→浅蓝） |
| 3 | `DLC2_NATO` | #18617 | TTFSCommand_UISymbol | →#18624 `Zone_NATO.png` |
| 4 | `DLC2_PACT` | #18618 | TTFSCommand_UISymbol | →#18625 `Zone_PACT.png` |
| 5 | `DLC2_NATO_OPFOR` | #18619 | TTFSCommand_UISymbol | →#18626 `Zone_NATO_OPFOR.png` |
| 6 | `DLC2_PACT_OPFOR` | #18620 | TTFSCommand_UISymbol | →#18627 `Zone_PACT_OPFOR.png` |

- 5 个 UISymbol + 2 个 StyleChange = 7 个键；#18608 的前向闭包 15 个对象（含 2 个 TTextStyle 与 5 张贴图）。
- #18608 **唯一入边**：`TRuseChronoLabelDescriptor #18595.TFSName`。全库 `TFSName` 只有这一处（另 3 个增援标签没有 TFS）。
- `default`/`DLC2_NOBODY` 这 2 个键 **只存在于 NDF 的 WideString MapList**：全 EXE 搜 `DLC2_NOBODY`、`DLC2_NATO`、`#default`、`styleyellow`（ASCII/UTF-16LE）均 0 命中；全库 `n.strings` 也无相应字符串（MapList 键不进入 STRG）。

### 1.4 目标 `TTextStyle` 全值（6 个声明字段，缺 = `—`）

| 对象 | 用途 | FontSize | ColorUp（RGBA） | ColorBottom（RGBA） | ColorStroke（RGBA） | Stroke | AllowSmallFont | 入边 |
|---|---|---|---|---|---|---|---|---|
| #18606 | 对照：#18595.TextStyleName 外层基准样式 | 35000 | (255,255,117,255) | (255,255,117,255) | (0,0,0,128) | — | — | #18595.TextStyleName |
| **#18621** | **#18614.Style（default）** | **35000** | **(255,255,117,255)** | **(255,255,117,255)** | **(0,0,0,255)** | — | — | 1（#18614） |
| **#18623** | **#18616.Style（DLC2_NOBODY）** | **35000** | **(128,128,128,255)** | **(128,128,255,255)** | **(0,0,0,255)** | — | — | 1（#18616） |
| #18607 | 对照：#18595.TextStyleTimer | 40000 | (255,255,255,0) | (255,255,255,8) | (0,0,0,8) | — | — | 4 个 TextStyleTimer |

- `#18621` 与 `#18606` **除 ColorStroke alpha（255 vs 128）外逐值相同**（同 35000、同黄）→ 支持 `default` 是“名称文字默认样式”的推断，但无法证明。
- `#18621`/`#18623` 都写了 `ColorStroke=(0,0,0,255)` 却**没有 `Stroke=True`**、也没有 `AllowSmallFont`；按 `TTextStyle` 档的推断，描边是否真的画出来未知（见 T-TEXTSTYLE-03）。
- Color32 以 RGBA 读是既有 TTextStyle 档的约定，未反编译确认通道顺序；“黄/灰→蓝”是按该约定的人读。

## 2. 唯一字段：`Style`

| 项 | 内容 |
|---|---|
| name / prop id | `Style` / **422** |
| NDF type | **ObjectReference**（0xBBBBBBBB）→ `TTextStyle`；EXE offset **0x10** |
| fill | **2/2**（2 个对象各 1 条） |
| 含义 | 该命令要切换到的文本样式；全库 2 个 distinct 目标：#18614→#18621（黄）、#18616→#18623（灰→浅蓝） |
| 典型值 | 见 §1.4；`#18614.Style → TTextStyle #18621`；`#18616.Style → TTextStyle #18623` |
| 改法 | 改外观 → 改**目标 TTextStyle 的 6 个标量**（FontSize / ColorUp / ColorBottom / ColorStroke / Stroke / AllowSmallFont）；换该键用的样式 → 改本指针 `set #18614.Style @<TTextStyle>`。目标必须是 TTextStyle，不要接 TParagraphStyle / UISymbol。 |
| 坑 | 只此 1 个字段；不要往本类加 Color/FontSize/Name。Style 可空/可错类但未测（可能跳过/默认/崩）。**换键、换 zone 的隔离要连 #18608/#18595/wrapper 一起 clone**。 |

`Style` 的 2 个目标都是叶子（TTextStyle 出边 0），所以每个 StyleChange 的前向闭包就是 2 个对象。

## 3. 接线：从文本到样式

### 3.1 上游链

```
#18571 TGamePhaseManagerDescriptor (top, 2 字段)
 ├─ GamePhaseDescriptorList[0] → #18572 TWargameGamePhaseDescriptor (GamePhaseType=2, CommandPhase)
 │      .ZoneManagerDescriptor → #18574 TCommandementZoneManagerDescriptor
 │        .CommandPointFeedbackDescriptor → #18582 TGfxDescriptorRuseChrono (唯一字段 RuseChronoLabelDescriptor)
 ├─ GamePhaseDescriptorList[1] → #18573 TDeploiementGamePhaseDescriptor (GamePhaseType=1, DeploiementPhase)
 │      .ZoneManagerDescriptor → #18575 TDeploiementZoneManagerDescriptor
 │        .CommandPointFeedbackDescriptor → #18591 TGfxDescriptorRuseChrono
#115030 TWorldInterface (top, 17 字段)
 └─ ScriptZoneManagerDescriptor → #115036 TScriptZoneManagerDescriptor
        .CommandPointFeedbackDescriptor → #115041 TGfxDescriptorRuseChrono

#18582 / #18591 / #115041  .RuseChronoLabelDescriptor → #18595 TRuseChronoLabelDescriptor (top, 12 字段)
        #18595 .TFSName → #18608 TTextFormatScript  (全库唯一 TTextFormatScript，7 个 Commands)
                 ├─ Commands['default']      → #18614 TTFSCommand_StyleChange ─ .Style → #18621 TTextStyle
                 ├─ Commands['DLC2_NOBODY']  → #18616 TTFSCommand_StyleChange ─ .Style → #18623 TTextStyle
                 ├─ Commands['command']      → #18615 TTFSCommand_UISymbol → #18622 com_unit_big.png
                 ├─ Commands['DLC2_NATO']    → #18617 → #18624 Zone_NATO.png
                 ├─ Commands['DLC2_PACT']    → #18618 → #18625 Zone_PACT.png
                 ├─ Commands['DLC2_NATO_OPFOR'] → #18619 → #18626 Zone_NATO_OPFOR.png
                 └─ Commands['DLC2_PACT_OPFOR'] → #18620 → #18627 Zone_PACT_OPFOR.png

#18595 的其余字段：TextStyleName→#18606、TextStyleTimer→#18607、ParagraphStyleName/Timer→#18605、
LabelReferentiel→#18604、UI3DLayer=TRAN[61] Zoom12bis、TextTypefaceName=TRAN[62] AreaFillOpacity、
TextTypefaceTimer=TRAN[63] MaterialBezierLine_BichromeStrided、VisibilityRange=TRAN[64] UI3DLayer_Wargame、
FadeDuration=0.5、OpacityControlByFloat=TRAN[59] Material_AreaFill_Deploiement。
```

### 3.2 引用、入度与闭包

- **出边**：`#18614` 1 条 → `#18621`；`#18616` 1 条 → `#18623`。无其它 ObjectReference/TRAN/标量。均为单个对象引用、非 List。
- **入边**：`#18614` 1 条 ← `#18608.Commands['default']`；`#18616` 1 条 ← `#18608.Commands['DLC2_NOBODY']`。全库递归扫所有属性值（含 List/MapList/Map）只有这 2 条。
- **#18608 入边**：1 条 ← `#18595.TFSName`。**#18595 入边**：3 条 ← `#18582` / `#18591` / `#115041`（每个 wrapper 唯一字段 `RuseChronoLabelDescriptor`）。**manager 入边**：`#18574`←`#18572`、`#18575`←`#18573`、`#115036`←`#115030`；`#18572`/`#18573`←`#18571.GamePhaseDescriptorList[0/1]`。`#18571`、`#115030` 是 top-level 根（0 入边）。

| 起点 | 前向闭包（含自身） |
|---|---|
| `#18614` / `#18616` | 各 **2**：{自己, #18621 / #18623} |
| `#18608`（TFS） | **15** = #18608 + 2 StyleChange + 2 TTextStyle（#18621/#18623）+ 5 UISymbol + 5 TUIResourceTexture |
| `#18595`（label） | **22** = #18595 + #18608 的 15 个 + #18604 + #18605 + #18606 + #18607 + #18612 + #18613 |
| `#19914`（T-34） | **295**；与 14 对象反向闭包交集 **0** |

| 反向闭包（含自身） | 对象数 | 对象 |
|---|---|---|
| 从 `#18614` | 13 | #18614, #18608, #18595, #18582, #18591, #115041, #18574, #18575, #115036, #18572, #18573, #18571, #115030 |
| 从 `#18616` | 13 | 同上，把 #18614 换成 #18616 |
| 两者并集 | **14** | 上面并集：2 StyleChange + #18608 + #18595 + 3 wrapper + 3 manager + 2 phase + #18571 + #115030 |

### 3.3 共享

- **本层 0 共享**：2 个 StyleChange 入度 1；2 个 TTextStyle（#18621/#18623）入度各 1，只被对应 StyleChange 引用。改 #18621 只影响 `default` 的样式，改 #18623 只影响 `DLC2_NOBODY` 的样式（在它们被用到的前提下）。
- **共享在上游**：`#18595` 入度 3，三个 ZoneManager 的 `CommandPointFeedbackDescriptor` 槽共用**同一个** label。所以 `#18608` 的 7 键、2 个 StyleChange、2 个 TTextStyle 同时服务：
  - 命令阶段（`TCommandementZoneManagerDescriptor #18574` → wrapper `#18582`）
  - 部署阶段（`TDeploiementZoneManagerDescriptor #18575` → wrapper `#18591`）
  - 脚本战区（`TScriptZoneManagerDescriptor #115036` → wrapper `#115041`）
- 原地改 `#18614` / `#18616` / `#18621` / `#18623` / `#18608.Commands` 会影响全部 3 个槽。要只改一个槽：clone `#18595`、clone `#18608`（按需再 clone 2 个 StyleChange 与 2 个 TTextStyle）、clone 目标 wrapper，并把对应 manager 的 `CommandPointFeedbackDescriptor` 重指到 clone wrapper（配方见 §4）。
- 其它 3 个增援标签 `#18601/#18602/#18603` **没有** `TFSName`，不参与这里；`#18608` 只在 `#18595`。

### 3.4 运行时语义：已知与未知

**已知（静态/数据）**

1. `TTextFormatScript` 的 `Commands` 是 **wstring 键 → `refptr<TTextFormatScriptCommand>`** 的哈希表（RTTI `re_rtti.txt:3256–3261, 3382`），`StyleChange` 与 `UISymbol` 是同一基类下的两种命令；`Style` 是 `refptr<TTextStyle>`（`:3262–3265, 3384`）。
2. `#18595.TFSName` 在 EXE 构造器（`0xf2fb60`）里进的是 **Name 文本的四元组第 4 项**（`TextStyleName`, `ParagraphStyleName`, `TextTypefaceName`, `TFSName`）——见 `TRuseChronoLabelDescriptor` 档。因此脚本配的是 CommandPoint 的 **Name 段**（不是 Timer 段；Timer 对位的是 EXE-only `TFSTimer`，NDF 未声明）。
3. CommandPoint 文本构造的 UTF-16 模板是 **`+%1#command` + LF + `%2`**（file `0x15b9b94`→VA `0x19ba794`；xref `0xbc6ea9`），其中 `%1` 推测是名字/令牌、`%2` 推测是点数/数值（未证）。**#command 与 #18608 的 `command` 键对应**，这是唯一直观的“键被文本用”的证据。
4. 社区指南（2014–2021 的 Wargame 文本格式系统）说明 hashtag 语法：`#Code{Text}`，可堆叠，`#` 用 `\` 转义；例子有 `#styleyellow{...}`、`#style1{...}`、`#default{...}`。这支持通用模型：MapList 的键是文本里 `#` 后的代码，值是被调用的命令（换图 or 换样式）。
5. 与外层基准样式 #18606 的对照：#18621 同字号同黄、只差描边 alpha，符合“default 是名称默认样式”的猜测；#18623 灰→浅蓝则像某种未定/无人状态的暗淡色。

**未知（未启动游戏；见 §9）**

- `default`、`DLC2_NOBODY` 是否真是文本里可写的 `#default{...}` / `#DLC2_NOBODY{...}`；还是引擎按 DLC2/阵营/无阵营自动选择的样式槽。EXE 里没有任何一个的硬编码字面量（只找到 `#command`）。
- 生效范围：从 `#标签` 到行尾、到 `{}` 闭合、还是只影响紧随的一段？`+%1#command` 后换行，`%2` 会不会也被样式作用？
- 与 `TextStyleName #18606` 的叠放：StyleChange 是替换整组 6 个标量还是只覆盖已写字段？#18621 的 `ColorStroke` alpha 255 与 #18606 的 128 谁生效？
- 缺键、空 `Style`、错类时的回落/崩溃行为；`Commands` 键大小写敏感性。
- `default` 是不是 fallback（MapList 第 0 项不等于优先级，运行时是 hash map）。

## 4. 怎么用 / 怎么改

**入口**：不要在单位页找（T-34 前向闭包不含本类，反向也没有任何 TUnite*）。从 `TTextFormatScript #18608` 的 `Commands` 逐值进入，或直接按 id `#18614/#18616`。`data/editor/project.json`（T-34 草稿）里没有这些 id；`core/deep_clone.py` 的 `CLONE_CLASSES` 也不含本类——需要测试通道支持通用 clone 或多步 clone。

### 4.1 改外观（最小、最安全）

1. 找到目标：`#18608.Commands['default']` → `#18614` → `.Style` → `#18621`；或 `Commands['DLC2_NOBODY']` → `#18616` → `#18623`。
2. 直接改 **TTextStyle** 的标量。例：
   - 把 `default` 改亮红：`set #18621 ColorUp (255,0,0,255)` + `ColorBottom (255,0,0,255)`（成对改，避免渐变）。
   - 把 `DLC2_NOBODY` 改亮绿：`#18623.ColorUp = ColorBottom = (0,255,0,255)`。
   - 要描边：给 #18621/#18623 加 `Stroke=True`（它们当前缺该字段），`ColorStroke` 已有 (0,0,0,255)。
   - 字号：`FontSize` 当前 35000（3D 标签量级，不是 2D 的 14–24），改前看 TTextStyle 档的换算警告。
3. 只影响 CommandPoint 的这两个内联样式；不会动 `#18606` 外层基准样式或其它 TTextStyle。原地改 #18621/#18623 会因共享影响三个 ZoneManager 的 CommandPoint 槽。

### 4.2 换某个键用的样式 / 换 Style

- `set #18614.Style @<TTextStyle>`（或 `#18616`）。受控的 TTextStyle 必须是已有对象（或新建克隆）。
- 例：把 `default` 改成用 #18623 的灰→蓝：`set #18614.Style @18623`。T-TFSSTYLE-02 可用它验“单指针语义”。
- 不要指到 `TParagraphStyle`（那是段落对齐，不是本字段类型），也不要指到 UISymbol。

### 4.3 只改一个阶段 / 一个槽（隔离共享）

三个槽共用 `#18595`；要只改一个，必须拆链：

| 槽 | manager | wrapper | 槽字段 |
|---|---|---|---|
| 命令阶段 CommandPoint | #18574 `TCommandementZoneManagerDescriptor` | #18582 `TGfxDescriptorRuseChrono` | `CommandPointFeedbackDescriptor` |
| 部署阶段 CommandPoint | #18575 `TDeploiementZoneManagerDescriptor` | #18591 | 同上 |
| 脚本战区 CommandPoint | #115036 `TScriptZoneManagerDescriptor` | #115041 | 同上 |

以只改**脚本战区**、只改 `default` 样式为例：

1. `clone #18621` → `g_red`；改 `g_red.ColorUp/ColorBottom=(255,0,255,255)`（洋红）。
2. `clone #18614` → `g_sc`；`set g_sc.Style @g_red`。
3. `clone #18608` → `g_tfs`；把 `g_tfs.Commands['default']` 改指 `@g_sc`（其余 6 键保留原值；`Commands` 是 MapList，需要 clone 整表并只替换一个值——不要只改一格导致引用共享）。
4. `clone #18595` → `g_cp`；`set g_cp.TFSName @g_tfs`（**必须**重指，否则还是原 TFS）。
5. `clone #115041` → `g_w`；`set g_w.RuseChronoLabelDescriptor @g_cp`；`set #115036.CommandPointFeedbackDescriptor @g_w`。
6. 只进脚本战区（或目标阶段）看：应只有该槽的 CommandPoint 文本变洋红；另两个槽不变。

要改某个键“切换到哪个样式”而不改外观，可只 clone 1–3 并改 `g_sc.Style`；若要新增/改名键，见 §4.5。

### 4.4 用 StyleChange 替掉图标（实验，高风险）

`#18608.Commands['command']` 目前是 UISymbol #18615；若改成 `#18614`（StyleChange），文本里字面的 `#command` 会被当作样式命令——可检验“键=hashtag、StyleChange 真的被解析”（T-TFSSTYLE-03）。代价是 CommandPoint 图标消失；只在测试副本做。反之，把 `default`/`DLC2_NOBODY` 改成 UISymbol 也不是不能写，但语义完全变了，不要当修复。

### 4.5 加一条新样式命令（未验证）

1. `clone #18621` → `g_magenta`（或新建 TTextStyle），设 35000、ColorUp/ColorBottom 洋红、ColorStroke 黑、按需 `Stroke=True`。
2. `clone #18614` → `g_sc2`；`set g_sc2.Style @g_magenta`。
3. `clone #18608` → `g_tfs2`；在 `Commands` **加一对** `styleMagenta → @g_sc2`（WideString 键）。
4. 把某 label 的 `TFSName` 指 `@g_tfs2`，并把显示文本写成 `#styleMagenta{ABC}` 之类（需要能改文本/本地化的测试通道）。
5. 观察是否变色/括号范围如何；再试大小写、`\` 转义、省略闭括号。**注意**：键词法、是否大小写敏感、文本来源都不明；别直接往生产数据加。

### 4.6 不要做的事

- 别把 `#18621/#18623` 当成本类实例（它们是 TTextStyle）。别对这 2 个 id 调本类的 `Style` 字段操作。
- 别在本类写 `ColorUp`/`FontSize`/`Stroke`/`Name`：schema 只声明 `Style`（EXE 也只注册它）。
- 别把 `default`/`DLC2_NOBODY` 当“必定是 fallback/必定是标签”；EXE 无字面量，运行时未测。
- 别原地改共享的 `#18608` / `#18595`（会同时影响 3 个 ZoneManager）。
- 别把 `DLC2_NOBODY` 接到 `Zone_NOBODY.png #115140`（该贴图全库 0 引用；`DLC2_NOBODY` 是 StyleChange）。
- 别把本 TFS 的 7 键当作全部游戏文本样式：全库只有 1 张 TFS；Steam 指南里的 `#styleyellow` 等不在本库。

## 5. 坑（按严重度）

1. **id 混淆**：#18614/#18616 才是 TTFSCommand_StyleChange；#18621/#18623 是 TTextStyle。派工消息写反了，复核数据为准。
2. **单字段**：只有 `Style`；所有外观在目标 TTextStyle。写未声明字段会违反严格 schema（没有 UISymbol 那种 EXE-only 字段可写）。
3. **共享链**：#18608 → #18595 被 3 个 ZoneManager 共享；原地改任一环节影响 3 槽。单槽必须 clone label→TFS→StyleChange/TTextStyle→wrapper→manager 字段逐级重指。
4. **default/DLC2_NOBODY 触发未知**：可能是 `#标签`，也可能是引擎自动选的样式槽；EXE 无字面量；MapList 顺序不是优先级（运行时 hash map）。不要预设 fallback。
5. **生效范围/叠放未知**：到哪结束、是否覆盖外层 #18606 的 6 个标量、描边 alpha 谁赢，全未测（T-TFSSTYLE-01/03）。
6. **目标样式缺 `Stroke=True`**：#18621/#18623 有 `ColorStroke` 但无 Stroke；描边可能不渲染，改描边前先加 Stroke 并实测（T-TEXTSTYLE-03）。
7. **#18606 与 #18621 近乎同值**（只差 stroke alpha）→ 别把 default 的样式影响误当“改了 #18606”；它们是两个不同对象。
8. **不是单位模块**：0 个单位可达，无 debug name/无 top-level；project.json 0 命中，CLONE_CLASSES 不含本类；只能从 TFS/全局 HUD 链或按 id 找。
9. **DLC2_NOBODY ≠ Zone_NOBODY.png**；4 个 DLC2_* 才是 UISymbol。全库字符串里 DLC2 只有 5 条 `Zone_*.png` 路径（含 0 引用的 Zone_NOBODY），没有键名。
10. **只有 1 个 TFS**：全库唯一 #18608；不要用 2014 指南的“大量 TFS 表”预期本库。指南里的标签名不适用于本 7 键。
11. **弱类型/可空**：Style 清空、指错类、删键、加新键时的引擎行为全部未测，可能崩溃/静默失效。先小步测试副本。
12. **Color32 通道顺序**：RGBA 读法是 TTextStyle 档的约定（未反编译）；颜色人读可能偏色，数值/连接关系确定。
13. **RTTI 的 TTextModifier_StyleChange 系列** 是另一组类（NDF 无实例），别把它们的字段当本类字段。
14. **EXE-only TFSTimer**：属 TRuseChronoLabelDescriptor，不是本类；Timer 段没有 TFSName 的 NDF 入口，别往本类/ label 加。

## 6. EXE 证据（只读反汇编）

来源：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）。VA = file offset + `0x400c00`（.text/.rdata/.data 的 RVA−raw 都是 0xc00）。

### 6.1 RTTI 与继承

- `archive/shelved/reverse_engineering/re_rtti.txt:3375–3378`：`TTextFormatScriptCommand`（0x1E3E258）、`TTextFormatScript`（0x1E3E288）、**`TTFSCommand_StyleChange`（0x1E3E2B0，L3377）**、`TTFSCommand_AbstractSymbol`（0x1E3E2DC）。
- `re_rtti.txt:11575–11576`：`TTFSCommand_UISymbol`（0x1F5B198）、`TTFSCommand_AlternativeUISymbol`（0x1F5B1C4）。
- 类工厂 **@0x79bb3f–0x79bb5a**：`push 0`；`push 0x14`（大小）；`push 0x19780cc`（类名，file 0x15774cc）；`push 0x7a0b00`（构造器）；`push dword [0x2024bdc]`（基类 = TTextFormatScriptCommand，由 @0x79bc40 工厂写入）；`call 0x54f140`；`mov [0x2024be4], eax`。
- `TTextFormatScriptCommand` 工厂 **@0x79bc40**：`push 1; push 0x10; push 0x19780b0; push 0x4de3b0; push [0x2011cd4]`；结果 `[0x2024bdc]`。
- `TTextFormatScript` 工厂 **@0x79bbef**：`push 0; push 0x18; push 0x1978058; push 0x7a0b80; push [0x2011cd4]`；结果 `[0x2024bd8]`。
- 类名字符串块 file `0x15774a0–0x15775e0`（VA `0x19780a0–0x19781e0`）：`Commands / TTextFormatScript / TTextFormatScriptCommand / TTFSCommand_StyleChange / Style / TTFSCommand_AbstractSymbol / TParagraphStyle / … / TTextStyle / …`。`TTFSCommand_StyleChange` VA **0x19780cc**；`Style` VA **0x19780e4**。

### 6.2 字段注册与构造器

- **字段注册 @0x7a6270**：`push 0x10`（offset）、`push 0`、`push 0x19780e4`（字符串 `Style`）、`call 0x794300`（`refptr<TTextStyle>` 属性创建器，和 TRuseChronoLabelDescriptor 的 TextStyleName/TextStyleTimer 同 helper）、`mov ecx,[0x2024be4]`、`call 0x5658a0`（注册）。**整个类只注册 1 个字段。**
- **构造器 @0x7a0b00**：`call 0x556f90` 分配 0x14；`call 0x54ec90`（基类初始化）；`mov [esi+0xc],1`；`mov [esi],0x1977ff0`（vtable）；`mov dword [esi+0x10],0`（Style 默认 null）；返回。没有未注册字段。
- **RTTI 属性 traits**：
  - `re_rtti.txt:3256–3261` = `TPropertyTraits<TFastHashMap<TEugString<wchar_t>, refptr<TTextFormatScriptCommand>>>` / `TTypedPropertyTraitsDico` / 相关派生 → `Commands` 的运行时容器类型；
  - `re_rtti.txt:3382` = `TPropertyFastAndDumbReadWriteField<TFastHashMap<…>>`；
  - `re_rtti.txt:3262–3265` = `TPropertyTraits<refptr<TTextStyle>>`；
  - `re_rtti.txt:3384` = `TPropertyFastAndDumbReadWriteField<refptr<TTextStyle>>`（`Style` 字段的强类型证据）。

### 6.3 字符串与 CommandPoint 模板

- UTF-16 `+%1#command` + LF + `%2` @file `0x15b9b94`（VA `0x19ba794`；`#command` 在 VA `0x19ba79a`），xref `0xbc6ea9`。来自 `TTFSCommand_UISymbol` / `TTextStyle` 档复核。
- 全 EXE 搜 `DLC2_NOBODY`、`DLC2_NATO`、`#default`、`styleyellow`（ASCII 与 UTF-16LE）**0 命中**；`#command` 只在上述模板里出现。结论：`default`/`DLC2_NOBODY` 键不是 EXE 字面量，可能由文本/本地化/运行态选出。
- 未反汇编出 `#tag` 解析器主体；只有模板 + Commands + RTTI hash map 的间接证据。

## 7. 已查资料 / 社区

- **Steam 指南全文（本轮成功）**：Vaakalintu《Text Format Script: How I Learned to Stop Wargaming and Love the Tag…》，SteamSolo 镜像 2026-12-22 返回 200，全文可见（原 Steam 页 https://steamcommunity.com/sharedfiles/filedetails/?id=355698402 ；镜像 https://steamsolo.com/guide/text-format-script-how-i-learned-to-stop-wargaming-and-love-the-tag-everything-you-need-flags-colours-symbols-and-more-wargame-red-dragon/ ）。要点：
  - `TextFormatting needs brackets — #YourTextFormatScriptCodeHere{YourTextHere}`，可省略闭括号“Everything After This Bracket Is Parsed As Part Of The Text Format Script Code”；
  - 颜色/样式可“stack”：`#blue{VIVE#style1{LA#red{FRANCE`；
  - 转义 `\#YoloSwag`；
  - 示例标签 `#styleyellow{...}`、`#style1{...}`、`#default{...}`、`#stylePACT{...}`、`#styleNATO` 等；说 `#default` 与 `#coloredtext1` 等 “Ingame flare markers only”。
  - **未提到 `DLC2_NOBODY`**；它是 2014–2021 年的指南，覆盖的 TFS 集合远比本库（仅 #18608）大。作为“TFS 用 hashtag 选命令”的通用旁证，不能直接证明本库两键。
- **WGRD-Mod-Toolkit 文档**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（材质/贴图/动画）、`text-settings.md`（翻译/设置）——都读过，**无 TFS/StyleChange/TTextStyle 内容**。
- **rd_mod 文档**：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:284` 记「样式：TTextStyle(18)、TParagraphStyle(6)、字体 import … 数据在，字体资源未定位」；其它 docs 搜 StyleChange/TFSCommand/TTextFormatScript 0 命中。
- **旧浅层**：`docs/modules/03-visual.md`（仅 TUIResourceTexture，无 TFS 命中）、`docs/modules/00-overview.md` 无；`docs/modules/DEEP_COVERAGE.md:255` 只列「TFS指挥·样式变化 · other — … agent batch30 子Agent 深度分析中」，`:270` 是 batch30 派工记录。
- **既有深档**（交叉核对、未改）：
  - `TTFSCommand_UISymbol.json/.md`：§1.4 七键全表、§3.2 上游链、§3.3 共享、§6 EXE；
  - `TTextStyle.json/.md`：§3.3.1 #18621/#18623 全值与 #18606 对照、T-TEXTSTYLE-07；
  - `TRuseChronoLabelDescriptor.json/.md`：§2.9 `TFSName`、§3 共享与 22/28 闭包；
  - `TGfxDescriptorRuseChrono.json/.md`：§3.3 七键、12 wrapper 40 对象闭包；
  - `TParagraphStyle.json/.md`：TTFSCommand 家族无段落切换命令；
  - `TLabelTransformationComposition.json/.md`：#18604 属 label 参照系链，非本类。
- **Web 搜索 2026-12-22**：`"DLC2_NOBODY"`、`"DLC2_NATO" "DLC2_PACT"`、`"TTextFormatScript" "TTFSCommand_StyleChange"` 等无字段级命中（主要是 Steam 指南与 DLC depot 页）。
- `data/editor/project.json` 搜 18614/18616/18621/18623/18608 **0 命中**；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类。

## 8. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行；子 Agent 未启动游戏）

| id | 怎么做 | 判读 |
|---|---|---|
| **T-TFSSTYLE-01** | 测试副本：`#18621.ColorUp=ColorBottom=(255,0,0,255)`、`#18623.ColorUp=ColorBottom=(0,255,0,255)`，其余不动。进遭遇战部署/指挥阶段（NATO/PACT、DLC2 有无各可试），看 #18595 的 CommandPoint Name 文本（`+Name`→`#command` 图标→LF→点数）是否红/绿或整段变色；再做只改一个的 A/B。 | 出现红/绿 → StyleChange 确实作用于 CommandPoint 文字；据颜色判断哪段/哪种模式用哪个键。全无变化 → 该 TFS 未用或键非文本触发（见 03/04）。 |
| **T-TFSSTYLE-02** | 在 T-01 能观测到变化的前提下，`set #18614.Style=@18623`、`#18616.Style=@18621`（交换）。进游戏看颜色是否对调。 | 对调 → Style 是唯一“切到哪个样式”的指针；不变 → 缓存或键未被消费。 |
| **T-TFSSTYLE-03** | clone #18608→g_tfs；把 `g_tfs.Commands['command']` 的值从 UISymbol #18615 改成 StyleChange #18614；clone #18595→g_cp，`g_cp.TFSName=@g_tfs`，挂到某一槽（clone #115041 后重指 #115036.CommandPointFeedbackDescriptor）。进游戏看 CommandPoint 标签。 | 图标消失且其后文字按 #18621 显示（或 `#command` 字样被吞）→ 键=hashtag，StyleChange 被解析；仍显示字面 #command/图标不变 → 键不按 hashtag 解析。破坏性：仅测试副本。 |
| **T-TFSSTYLE-04** | 隔离链：clone #18621→g_red（洋红）；clone #18614→g_sc，`Style=@g_red`；clone #18608→g_tfs，只把 `Commands['default']` 指 `@g_sc`；clone #18595→g_cp，`TFSName=@g_tfs`；clone #115041→g_w，`RuseChronoLabelDescriptor=@g_cp`；`#115036.CommandPointFeedbackDescriptor=@g_w`。进脚本战区与另两个阶段对比。 | 只有目标槽变洋红 → 共享/隔离结论成立。三槽全变 → clone 链未生效或引擎缓存；全不变 → 槽的 TFSName 不是按 label 动态取的。 |
| **T-TFSSTYLE-05** | clone #18608→g_tfs，删掉 `default`（或 `DLC2_NOBODY`）键；clone #18595→g_cp 改 TFSName；按 T-04 只挂一个槽。进游戏看文字：保持外层 #18606 样式、显示字面 `#default`、回退另一 StyleChange、还是丢字/崩溃。另做只删 `command` 键的对照（同 UISymbol T-UISYMBOL-05）。 | 删 default 后外观不变 → default 可能不是兜底/未用；显示字面标签/整段消失 → 它是文本模板的显式标签。 |
| **T-TFSSTYLE-06** | 把 `#18614.Style` 置空（若编辑器允许）、删该属性，或改指 `TParagraphStyle #18605`；跑一局记录跳过/默认/崩溃。同样测 #18616。 | 低优先、有风险；严格 schema 能否写空/错类取决于测试通道。 |
| **T-TFSSTYLE-07** | （需可改文本/本地化的通道）clone #18608→g_tfs；新建/克隆 TTextStyle（35000、洋红）；clone #18614 并 `Style→新样式`；在 g_tfs.Commands 加 `styleMagenta→新 StyleChange`；把某槽文本改成含 `#styleMagenta{ABC}`。看是否变色、括号/闭包范围，再测大小写与 `\` 转义。若不能改文本则只保留规格。 | 能变色 → 键就是 hashtag；不能 → 键名受限或消费方式不是文本标签。 |

## 9. 开放问题 / 未证

1. `default` 与 `DLC2_NOBODY` 如何被选中：是文本里可写的 `#标签`（如 `#default{…}`、`#DLC2_NOBODY{…}`），还是引擎按上下文（DLC2/阵营/无阵营）自动选的样式槽？已知 CommandPoint EXE 模板只有 `#command`；EXE 无这两串字面量。
2. `DLC2_NOBODY` 的语义与命名来源：为何 4 个 `DLC2_*` 键是 UISymbol、唯独 `DLC2_NOBODY` 是 StyleChange？它与 0 引用的 `Zone_NOBODY.png #115140` 同源（NOBODY=无阵营/中立）还是巧合？“DLC2”具体指哪个 DLC/模式也未证。
3. StyleChange 的生效范围与语法：从标签持续到行尾、到 `{}` 闭合、还是只影响下一段？`+%1#command`+LF+`%2` 中 `#command` 后紧接换行，会否把 `%2` 也染色？括号嵌套/堆叠怎样？
4. 与 `#18595.TextStyleName #18606` 的叠放：StyleChange 是整体替换 6 个标量还是只覆盖已写字段？#18621 `ColorStroke` α255 与 #18606 α128 谁赢？两目标都无 Stroke/AllowSmallFont，是否画描边/自动缩字号？
5. `default` 是否是隐式兜底（无 tag 文本用它）？运行时 Commands 是 hash map（无序），MapList 第 0 位不构成优先级；fallback 逻辑在哪层？
6. 缺键/删键/空 Style/错类（如 TParagraphStyle）时，引擎是跳过、回退、默认还是崩溃？
7. 本库只有 TTextFormatScript #18608；Steam 指南有大量 `#styleyellow/#style1` 等标签——那些 TFS 在哪（其它 NDF 包/版本/语言）？本库是不是被裁剪/合并？
8. StyleChange 与 RTTI 的 `TTextModifier_StyleChange`/`TTextModifier_RelativeStyleChange` 等是什么关系？真正富文本渲染可能走 TTextModifier；NDF 无这些类的实例，是否只由 TFS 命令间接触发？
9. TFS 是否也作用于 Timer 文本？NDF 只有 `TFSName` 挂 #18595，EXE 另有未导出的 `TFSTimer`；#18607（TextStyleTimer）是否与它并排用未知。
10. 改写/新增 key（如 `styleMagenta`）能否被引擎识别？键名大小写/下划线/数字、`\` 转义、闭括号省略规则；#18608 的 7 键是否要与某处文本/本地化 token 同步？
11. 用 TFSName 指 clone 的 TFS 后，是否要对 3 个 wrapper 都重指 clone label 才生效？clone 链在加载后是否被正确绑定（T-04）？clone 时 `Commands` MapList 是否要整体复制？
12. `default` 的 #18621 与 #18606 只差描边 alpha，是冗余/巧合？若 default 真是默认样式，为什么和 TextStyleName 重复？没有反编译/本地化证据。
13. 本类是否 100% 只服务 #18595（CommandPoint）？全库引用是；但引擎是否有不经 NDF 引用的隐式调用（按 class 名/全局表）未知，未找到证据。

## 10. 复现（只读）

- 数据文件：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 命名属性 / 30,362 字符串 / 16,219 TRAN。
- 命令（工作目录 = 仓库根）：
  - `python core\ndf_explore.py props TTFSCommand_StyleChange` → 1 属性 `Style`（422）
  - `python core\ndf_explore.py class-objs TTFSCommand_StyleChange --limit 10` → #18614、#18616
  - `python core\ndf_explore.py object 18614 --depth 2` / `18616` → `Style -> TTextStyle #18621/#18623`
  - `python core\ndf_explore.py object 18608 --depth 3` → Commands 7 对
- 本轮 `%TEMP%` 只读脚本：`tfsstyle_dump.py`（类/对象/属性）、`tfsstyle_dump2.py`（出边/入边/闭包/全值）、`tfsstyle_dump3.py`（反向闭包、入度）、`tfsstyle_dump4.py`（全库入边、Commands 键类型/顺序、上游 REV）、`tfsstyle_dis.py` / `tfsstyle_dis2.py` / `tfsstyle_dis3.py`（工厂/ctor/字段注册/TFS 工厂）、`tfsstyle_str*.py`（字符串地址与字面量）、`tfsstyle_styles.py`（#18606/#18607/#18621/#18623 全值）、`tfsstyle_pe.py`（PE 段）、`tfsstyle_xref*.py`（re_xrefs 复核）。
- EXE 反汇编：`capstone` 5.0.7 + `pefile` 2024.8.26；只读，未改 `data/orig/WarGame3.exe.orig`。
- 本轮**只写**了 `data/modules/deep/TTFSCommand_StyleChange.json` 与 `docs/modules/deep/TTFSCommand_StyleChange.md`；未改任何其它文件、未启动游戏、未改 NDF。

*结构/计数/取值/引用/EXE 事实为确定；运行时触发、作用范围、叠放与缺键行为属推断，待统一测试通道（§8）。*
