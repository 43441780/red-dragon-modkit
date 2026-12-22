# TTFSCommand_UISymbol · TFS 指挥·UI 符号（文本格式脚本内嵌图标命令）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-tfsuisymbol` · 状态 **needs_test** · 置信度 **确定**（结构/计数/引用/EXE 为只读重算；运行时行为为静态推断，未启动游戏）
> 机器可读版：[`data/modules/deep/TTFSCommand_UISymbol.json`](../../../data/modules/deep/TTFSCommand_UISymbol.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…DC2C8`；126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + 只读 EXE/RTTI + 抽出的 Typefaces NDF。**未启动游戏、未改 NDF。**

## 0. 一句话

**TTFSCommand_UISymbol 是文本格式脚本（TTextFormatScript）里「把一个内嵌 #标签 换成一张 UI 贴图」的命令**：全库 5 个实例，恰好是唯一 `TTextFormatScript #18608.Commands` 的 5 个值（键 `command`、`DLC2_NATO`、`DLC2_PACT`、`DLC2_NATO_OPFOR`、`DLC2_PACT_OPFOR`），每个指向一张 `TUIResourceTexture`。本类只存**贴图 + BBMin/BBMax 包围盒 + ShaderDescriptor + UseTextColor**——没有符号名、颜色、字体、字号、位置或时间段字段。它只通过 `TFSName` 挂在 CommandPoint 3D 反馈标签 `#18595` 上，由 3 个 ZoneManager 的 wrapper 共享；**任何单位都不可达**。

| 问题 | 结论 |
|---|---|
| 它是什么 | `TTextFormatScriptCommand` 家族的一条「内嵌 UI 符号」命令：贴图 + 2D 包围盒 + 着色开关 |
| 实例 / 属性 | **5 个对象**；5 个声明属性；**21 次属性使用**（5+5+5+5+1） |
| 符号名 | **不在本类**：是父 `TTextFormatScript #18608.Commands` 的 MapList 键 |
| 颜色 | **不在本类**：`UseTextColor` 只是 Bool 开关；实际颜色来自外层文本样式 |
| 谁引用它 | 唯一 `TTextFormatScript #18608.Commands` 的 5 个键 → 每对象入度 1；**无其它入边** |
| 它引用谁 | 5 条 `Texture` → `TUIResourceTexture`（#18622、#18624–#18627）；5 条 `ShaderDescriptor` = TRAN[65] `Typefaces` |
| 5 个怎么分 | 1 个 `command`（2:1 图，UseTextColor=True）+ 4 个 `DLC2_*` 阵营变体（1:1 图，默认不染色） |
| 共享 | 本层 0 共享；**共享发生在父链**：`#18595` 被 3 个 wrapper（#18582/#18591/#115041）引用 |
| 名字 / 顶层 | 0/5 `_ShortDatabaseName`、0/5 `ClassNameForDebug`、0/5 top-level |
| 单位可达 | **0**。T-34 #19914 前向闭包 295 对象 ∩ 17 对象反向闭包 = 0 |
| 最大坑 | ① 没有 Name/Color；② UseTextColor 缺省=False；③ ShaderDescriptor 是 TRAN 不是对象；④ EXE 多一个 `SymetrieX` 但 NDF 不能写；⑤ 3 槽共享 |

## 1. 数据画像

### 1.1 类声明

- `TTFSCommand_UISymbol` 类索引 **77**；**5 个实例**：`#18615`、`#18617`、`#18618`、`#18619`、`#18620`（无缺号含义；`#18616` 是 StyleChange）。
- 5 个声明属性（括号内是 `n.properties` 的 id）：
  - `BBMax`（425）`Vector`，fill **5/5**
  - `BBMin`（424）`Vector`，fill **5/5**
  - `ShaderDescriptor`（426）`TransTableReference`，fill **5/5**
  - `Texture`（423）`ObjectReference`，fill **5/5**
  - `UseTextColor`（427）`Bool`，fill **1/5（0.2）**
- 合计 **21 次属性使用**（schema_reference 的 used 5/5/5/5/1 与之一致）。
- **0/5** `_ShortDatabaseName`、**0/5** `ClassNameForDebug`、**0/5** top-level；除这 5 个属性外没有别的属性（如 `#18615` 总有 5 条，其余各 4 条）。
- 同库 `TTFSCommand_*` / `TTextFormatScript` 家族的实际实例：`TTFSCommand_StyleChange` **2**、`TTFSCommand_UISymbol` **5**、`TTextFormatScript` **1**；`TTFSCommand_AbstractSymbol` 与 `TTFSCommand_AlternativeUISymbol` 在 EXE 有 RTTI/工厂但 NDF 里 **0 实例**（甚至无类）。

### 1.2 五个对象全值

| id | Commands 键 | Texture | 贴图文件（basename） | BBMin | BBMax | UseTextColor | 属性数 |
|---|---|---|---|---|---|---|---|
| **#18615** | `command` | #18622 | `com_unit_big.png` | (0, −20000, 0) | (40000, 0, 0) | **True** | 5 |
| #18617 | `DLC2_NATO` | #18624 | `Zone_NATO.png` | (0, −40000, 0) | (40000, 0, 0) | 未写（默认 False） | 4 |
| #18618 | `DLC2_PACT` | #18625 | `Zone_PACT.png` | (0, −40000, 0) | (40000, 0, 0) | 未写（默认 False） | 4 |
| #18619 | `DLC2_NATO_OPFOR` | #18626 | `Zone_NATO_OPFOR.png` | (0, −40000, 0) | (40000, 0, 0) | 未写（默认 False） | 4 |
| #18620 | `DLC2_PACT_OPFOR` | #18627 | `Zone_PACT_OPFOR.png` | (0, −40000, 0) | (40000, 0, 0) | 未写（默认 False） | 4 |

- **5/5** 都是 `ShaderDescriptor = TRAN[65] Typefaces`（数值完全一致）。
- 连字符 `−` 表示负数（y 从上边 0 向下到 −H）。
- `schema_reference` 的列序是 `BBMax, BBMin, ShaderDescriptor, Texture, UseTextColor`；数值上 x 恒 0→40000、z 恒 0。

### 1.3 贴图目标（`TUIResourceTexture`）

| Texture id | 路径 | UsefulnessMask | AsynchronousTextureSourceCarac | 入度 |
|---|---|---|---|---|
| #18622 | `GameData:/Assets/2D/Interface/UseInGame/Area/com_unit_big.png` | **81920**（0x14000） | **无**（2 属性对象） | 1 |
| #18624 | `GameData:/Assets/2D/InterfaceWithMipmap/DLC2/Zone_NATO.png` | 8404992（0x804000） | TRAN[66] `Typeface3D_Title_CompensatePostProcess` | 1 |
| #18625 | `GameData:/Assets/2D/InterfaceWithMipmap/DLC2/Zone_PACT.png` | 8404992 | 同上 | 1 |
| #18626 | `GameData:/Assets/2D/InterfaceWithMipmap/DLC2/Zone_NATO_OPFOR.png` | 8404992 | 同上 | 1 |
| #18627 | `GameData:/Assets/2D/InterfaceWithMipmap/DLC2/Zone_PACT_OPFOR.png` | 8404992 | 同上 | 1 |

- 5 张都 `top=True`；每张**恰好被对应的 UISymbol 引用一次**（入度 1）；5 个 UISymbol 的入边也各只有 1 条。
- 8404992 家族里另有一个 **`Zone_NOBODY.png` #115140**（同 mask 8404992）存在，但**全库 0 引用**。它不在本类（DLC2_NOBODY 键是 StyleChange，不是 UISymbol）。
- `UsefulnessMask` 家族语义按 TUIResourceTexture 档：81920 = bit16+bit14（LabelIcons 110 + Area 1，**#18622 是全家族唯一缺 async 的**）；8404992 = bit23+bit14（LabelIcons 22 + Zone_* 5 + CompanyIcon 5）。
- `FileName` 是逻辑 `.png` 路径（引擎解析到贴图包里的 `.tgv`），不是像素；**这张贴图只是图标，不存颜色**。

### 1.4 父 `TTextFormatScript #18608` 的 7 个键

全库只有 1 个 `TTextFormatScript`（class idx 73），对象 **#18608**，只有 1 个字段 `Commands`（prop id 415，MapList；键 WideString，值 ObjectReference，7 对）：

| # | 键 | 值 | 结果 |
|---|---|---|---|
| 0 | `default` | `TTFSCommand_StyleChange #18614` | `.Style`→`TTextStyle #18621`（FontSize 35000，黄，描边黑 α255） |
| 1 | **`command`** | **`TTFSCommand_UISymbol #18615`** | `Texture`→#18622 `com_unit_big.png`，BB 40000×20000，UseTextColor=True |
| 2 | `DLC2_NOBODY` | `TTFSCommand_StyleChange #18616` | `.Style`→`TTextStyle #18623`（FontSize 35000，(128,128,128)→(128,128,255)，描边黑 α255） |
| 3 | `DLC2_NATO` | `TTFSCommand_UISymbol #18617` | #18624 `Zone_NATO.png`，BB 40000×40000 |
| 4 | `DLC2_PACT` | `TTFSCommand_UISymbol #18618` | #18625 `Zone_PACT.png`，同上 |
| 5 | `DLC2_NATO_OPFOR` | `TTFSCommand_UISymbol #18619` | #18626 `Zone_NATO_OPFOR.png`，同上 |
| 6 | `DLC2_PACT_OPFOR` | `TTFSCommand_UISymbol #18620` | #18627 `Zone_PACT_OPFOR.png`，同上 |

- 5 个 UISymbol = 7 个键里的 5 个；另 2 个键是 StyleChange。#18614/#18616 各只有 `Style` 1 个属性。
- **#18608 整张表只有 1 条入边**：`TRuseChronoLabelDescriptor #18595.TFSName`。全库 `TFSName` 只有这一处。
- 同父闭包与引用关系见 §3。

## 2. 字段逐项

### 2.1 `BBMax` — `Vector`，5/5 填充

- **含义**：内嵌符号四边形的局部包围盒最大角 `(x,y,z)`。5/5 都是 `(40000.0, 0.0, 0.0)`：x 轴 0→40000 是图标宽，y=0 是上边，z=0。
- **典型值**：`(40000.0, 0.0, 0.0)` ×5（无变化）。
- **怎么改**：x 保持 40000 时，高度 = 40000 × (图高/图宽)：1:1 → 40000，2:1 → 20000；并把 `BBMin.y` 设为 `-H`。**这不是屏幕像素**；40000 的量级与 3D 计时标签的 FontSize（16000–35000，见 TTextStyle 档）相同，推测是 3D 文本内部单位。只改一边会拉伸/裁切（未测，T-UISYMBOL-03）。

### 2.2 `BBMin` — `Vector`，5/5 填充

- **含义**：局部包围盒最小角；y 从上边 0 向下为负（屏幕 y 向下）。
- **典型值**：`(0.0, −20000.0, 0.0)` ×1（**#18615**，2:1 的 `com_unit_big.png`）；`(0.0, −40000.0, 0.0)` ×4（#18617–#18620，1:1 的 Zone_* 图）。
- **怎么改**：与 `BBMax` **成对**改。x=0、z=0 保持不变；高度 H = `BBMax.y − BBMin.y`（原厂 BBMax.y=0、BBMin.y=−H）。这一对不是位置——标签位置在 `TRuseChronoLabelDescriptor` 的 `LabelReferentiel` / 变换里。

### 2.3 `ShaderDescriptor` — `TransTableReference`，5/5 填充

- **含义**：值全部是 `TRAN[65] Typefaces`（**TRAN 下标，不是 ObjectReference/贴图路径**）。全库只有 `TTFSCommand_UISymbol` 这个字段使用（也只有这 5 个对象用 TRAN[65]）。
- 名字虽然是 `ShaderDescriptor`，但 `Typefaces` 同时是：一个全局 TRAN 字符串；EXE 里 `Typefaces.NdfBin` 资源名（VA 0x193e60c）；VFS 条目 `pc\ndf\nonpatchable\system3d\typefaces.ndfbin`。该 NDF 有 33 对象 / 4 类（`TTypefaceProxy`、`TFreeType3DSimulatedTypeface`、`TGlyphSlotsHandler`、`TFreeType3DSimulatedTypefaceWithHighlight`），字段有 `Material`/`MaterialStroke`/`FreeTypeGenerator`/`Techno`/`GlyphSlotsHandler` 等——是 3D 字形生成/材质定义。**推测**这个字段让内嵌符号接 Typefaces 的字形/着色配置；实际管线没有证明。
- **怎么改**：按仓库工具约定写 TRAN（例如 JSON `{"$tran": "Typefaces"}`），不要写成对象 id 或字符串。保持 `Typefaces`；改写/删除的后果未知（open_questions）。

### 2.4 `Texture` — `ObjectReference`，5/5 填充

- **含义**：内嵌 UI 符号实际显示的 2D 贴图，指向 `TUIResourceTexture`。5 个 distinct 目标（见 §1.3），每个入度 1。
- **怎么改**：换图 = 换指针到另一张 TUIResourceTexture（建议 clone 后改 `FileName`）；**同时按新图比例改 BBMin/BBMax**。复制贴图时照抄 donor 的 `UsefulnessMask` / `AsynchronousTextureSourceCarac`——`com_unit_big` **没有** async，别补；4 张 Zone_* 有 `TRAN[66]`。
- 贴图对象只有 2–3 个属性，**没有** `_ShortDatabaseName`/`ClassNameForDebug`，且都是 top-level。不能从单位卡图链到达它们（T-34 无这些）。

### 2.5 `UseTextColor` — `Bool`，**1/5 填充**

- **含义**：是否用所在文本的颜色给符号着色（tint）。只有 **#18615（command）写 `True`**；其余 4 个**没有这个属性**。EXE 构造器把 0x30 的 word 清零（`SymetrieX` + `UseTextColor` 两个 bool）→ **缺省 = False**。
- **依据**：Mod-Toolkit 的 deck 图片控件文档描述同名字段：“`UseTextColor` tints it with the surrounding text color”（见 §7）。本类没有 Color 字段；实际颜色来自外层文本样式（#18595.TextStyleName→#18606，以及 TFS 内联 default→#18621、DLC2_NOBODY→#18623）。
- **典型值**：True×1（#18615）；缺省×4。
- **怎么改**：想测着色就加 `UseTextColor=True`；设 False 或删掉都回默认。True 时若贴图本身是彩色的，可能是乘色而非替换（未测，T-UISYMBOL-02）。**不要把它当颜色值**。

### 2.6 EXE 有、NDF 没有的 `SymetrieX`（只记录，不写）

- EXE 字段注册 @`0xf8f670–0xf8f70e` 共 **6 个**字段：`Texture@0x10`、`BBMin@0x14`、`BBMax@0x20`、`ShaderDescriptor@0x2c`、**`SymetrieX@0x30`**、`UseTextColor@0x31`。NDF 的 375 类 properties 里**没有** `SymetrieX`，5 个对象也全不写。
- Mod-Toolkit deck 图片文档说同名字段 “mirrors an emoji horizontally”（水平镜像）→ 推测这里控制图标 X 镜像。
- **不能用 NDF `set_prop` 写**；要试验只能扩展 schema 或二进制补丁（高风险），本轮不做。构造器还初始化了未注册的 0x34–0x44 字段（0、±FLT_MAX），用途未知，别当 NDF 属性。

## 3. 接线：从文本到图标

### 3.1 `#command` 的直接证据

- EXE 里有 UTF-16 字符串 **`+%1#command` + LF + `%2`**（file 0x15b9b94，VA 0x19ba794；xref 0xbc6ea9，位于 CommandPoint 反馈文本构造函数里）。
- 附近还有：ASCII `ZONETO_NAM…`（file 0x15b9b88，紧贴格式串之前）、`REINF_LAND` / `REINF_AIR` / `REINF_SEA`（file 0x15b9bb4–0x15b9bd8）；法语调试说明（UTF-16 0x15b9c00）大意是“command-point tag 的 `Name` 字段已被另一个 command-point tag 使用……Nom du tag = %1”。
- 因此 `%1` 是标签 `Name`（字符串），`%2` 是另一个格式化参数（推测点数/数值，**未证**）；**字面量 `#command` 与 #18608 的键 `command` 对应**。结合 `TTextFormatScript` 的 `Commands` 字典结构与 Steam 指南把 TFS 称作 “lookup tables for … ingame text-embedded graphics / hashtag codes”，可以**高置信推断**：运行时把该标签文本里的 `#command` 用 #18615 的 UISymbol 换图。**尚未运行验证。**
- 文本里只有 `#command` 这一个已知键被直接看到；`default`/`DLC2_*` 的选取/是否是 hashtag 仍未知（open question）。

### 3.2 上游链（谁把它接到 3 个槽）

```
#18571 TGamePhaseManagerDescriptor
 ├─ GamePhaseDescriptorList[0] → #18572 TWargameGamePhaseDescriptor
 │     .ZoneManagerDescriptor → #18574 TCommandementZoneManagerDescriptor
 │       .CommandPointFeedbackDescriptor → #18582 TGfxDescriptorRuseChrono
 ├─ GamePhaseDescriptorList[1] → #18573 TDeploiementGamePhaseDescriptor
 │     .ZoneManagerDescriptor → #18575 TDeploiementZoneManagerDescriptor
 │       .CommandPointFeedbackDescriptor → #18591 TGfxDescriptorRuseChrono
#115030 TWorldInterface .ScriptZoneManagerDescriptor → #115036 TScriptZoneManagerDescriptor
      .CommandPointFeedbackDescriptor → #115041 TGfxDescriptorRuseChrono

#18582 / #18591 / #115041 .RuseChronoLabelDescriptor → #18595 TRuseChronoLabelDescriptor
      .TFSName → #18608 TTextFormatScript .Commands['command'] → #18615 TTFSCommand_UISymbol
      .Texture → #18622 com_unit_big.png
      #18595 .TextStyleName→#18606, .TextStyleTimer→#18607, .ParagraphStyleName→#18605,
            .LabelReferentiel→#18604, .TFSName→#18608 …
```

- **上游根**：#18571 `TGamePhaseManagerDescriptor`（两个 phase 及其 zone manager）与 #115030 `TWorldInterface`（script zone manager）；另有 2 个 phase descriptor #18572/#18573。
- **反向闭包（含 5 个 UISymbol 自身）= 17 个对象**：5 UISymbol + #18608 + #18595 + 3 wrapper（#18582/#18591/#115041）+ 3 manager（#18574/#18575/#115036）+ 2 phase（#18572/#18573）+ 2 root（#18571/#115030）。
- **前向闭包**：每个 UISymbol = 自身 + 1 张 TUIResourceTexture；5 个并集 **10** 个对象；`#18608` 前向 **15** 个对象；`#18595` 前向 **22** 个对象（= #18595 + #18608 + 2 StyleChange #18614/#18616 + 4 TTextStyle #18606/#18607/#18621/#18623 + 1 TParagraphStyle #18605 + 1 TLabelTransformationComposition #18604 + 2 label transform #18612/#18613 + 5 UISymbol + 5 TUIResourceTexture）。
- **T-34 不可达**：`Unit_T34_85M #19914` 前向 295 对象 ∩ 以上 17 = **0**；反向闭包也没有任何 `TUnite*`/模块类。不是单位模块，单位对象页永远点不到它。

### 3.3 共享

- **本层 0 共享**：5 个 UISymbol 各入度 1，5 张贴图各入度 1，对应关系一一对应（command→com_unit_big；四个 DLC2 键→四张 Zone）。
- **共享发生在 #18595**：它入度 3，被 3 个 zone manager 的 `CommandPointFeedbackDescriptor` wrapper 共用；因此 3 个槽共用同一 `TFS #18608` 与同一套 5 个图标。原地改 #18608/#18615/#18622 会**同时**影响命令阶段、部署阶段、脚本战区。
- 要只改一个槽：clone `#18595`（可按需再 clone `#18608` 并改 clone label 的 `TFSName`），再把某一个 wrapper 的 `RuseChronoLabelDescriptor` 指向 clone label（或 clone 该 wrapper 并改 manager 的 `CommandPointFeedbackDescriptor` 指向它）。

## 4. 怎么用 / 怎么改

### 4.1 推荐配方

1. **换 command 图标（最常见）**
   - 先确认目标是 `#18608.Commands['command']` → `#18615` → `#18622`。
   - clone `#18622`（保留 `UsefulnessMask=81920`、无 async），`FileName` 换成同 mask 的标签图；或选一张现成 TUIResourceTexture。
   - 把 `#18615.Texture` 指向新贴图。
   - 若新图不是 2:1，按 §4.2 改 `BBMin/BBMax`。
2. **换某个 DLC2 变体**：改 `#18617`/`#18618`/`#18619`/`#18620` 的 `Texture`（分别对应 `DLC2_NATO` / `DLC2_PACT` / `DLC2_NATO_OPFOR` / `DLC2_PACT_OPFOR`）。四个键的触发条件未明，见 T-UISYMBOL-04。
3. **调尺寸/比例**：按 §4.2 的 `H = 40000 × 图高 / 图宽` 改 `BBMin.y=-H`、`BBMax=(40000,0,0)`；最好同时保持 40000 宽以与原厂一致。
4. **调颜色**：
   - 不给本类写颜色（没有 Color 字段）。
   - 改外层文字样式：`#18595.TextStyleName`→#18606（35000 黄）或 TFS 内联 default→#18621 / DLC2_NOBODY→#18623（这些在 TTextStyle 档；修改会影响对应文本）。
   - 切换 `UseTextColor`：True=符号跟随文字颜色（如 command 图标），False/缺省=保持贴图原色（如 4 张 Zone 图）。
5. **隔离到单一 zone manager**：clone `#18595`（TRuseChronoLabelDescriptor，12 字段，别忘了把它的其它指针也 clone/指向你要保持的样式）；需要不同 TFS 时再把 clone label 的 `TFSName` 指向 clone 的 `#18608`。最后把只该变的那个 wrapper 的 `RuseChronoLabelDescriptor` 指向 clone label（或 clone wrapper 并改 manager 的 `CommandPointFeedbackDescriptor`）。
6. **增加新符号/新键**：clone 一个 UISymbol；把它接到 `#18608.Commands` 的新键或替换某键。**注意**：键词法、选择条件、是否会被文本解析器识别都没有实例验证；不要期待立刻在游戏里看到，先走 T-UISYMBOL-05 的缺键/回退实验。
7. **不要在**单位页（T-34 / 任何单位）**找它**：只能从 TTextFormatScript #18608 或全局管理器链进入（对象 id 为 #18615/#18617–#18620）。

### 4.2 包围盒的换算

| 图标 | 贴图 | 原厂 BBMax | 原厂 BBMin | 宽×高 |
|---|---|---|---|---|
| command | `Area/com_unit_big.png` | (40000, 0, 0) | (0, −20000, 0) | 40000 × 20000（2:1） |
| 4 个 Zone_* | `InterfaceWithMipmap/DLC2/Zone_*.png` | (40000, 0, 0) | (0, −40000, 0) | 40000 × 40000（1:1） |

- 换 1:1 图给 command：`BBMin=(0,-40000,0)`，`BBMax=(40000,0,0)`。
- 换 2:1 图给 Zone：`BBMin=(0,-20000,0)`。
- 一般：`BBMin=(0, -40000*h/w, 0)`，`BBMax=(40000, 0, 0)`。
- 这些数**不是像素**；屏幕尺寸如何换算未测。`BB` 很可能是 “bounding box”（数据吻合宽高比）。z 恒 0。

### 4.3 不要做的事

- 别写 `SymetrieX`（NDF 没声明；标准 set_prop 无效/有风险）。
- 别把 `ShaderDescriptor` 当 ObjectReference，别指向贴图/对象；它始终是 `TRAN[65] Typefaces`。
- 别改 `Commands['command']` 的键名（EXE 模板里就是 `#command`）；别把 StyleChange 的键（default/DLC2_NOBODY）随手改成 UISymbol，除非你就是要改文本样式语义。
- 别给 4 个 Zone 图加 `UseTextColor=True`（会丢原队色）；别把 command 的 `UseTextColor=True` 随手删掉（可能让图标不能跟随文字色）。
- 别把 `Zone_NOBODY.png #115140` 当成本类实例；它无引用，DLC2_NOBODY 是 StyleChange。
- 别原地改共享的 #18608/#18595（3 槽共享）。

## 5. 坑（按严重程度）

1. **没有 `Name`/`SymbolName`/`Color`/`FontSize`/`Position`/`Duration` 字段**。符号名 = 父 `TTextFormatScript.Commands` 的键；颜色 = 外层 TextStyle + UseTextColor 开关。别照类名找这些。
2. **`UseTextColor` 缺省不是未知**：EXE 构造器清零两个 bool；仅 command 图标为 True。别给 4 张 Zone_* 加 True。
3. **`ShaderDescriptor` 是 TRAN 不是对象**：`TRAN[65] Typefaces` 5/5；只有本类这 5 个对象使用它。用 TRAN 写法。
4. **EXE 多一个 `SymetrieX`（Bool @0x30）**：NDF 375 类属性声明没有它，5 个对象也没写；本轮不能写。
5. **BBMin/BBMax 不是像素**，且必须与图比例匹配；command 40000×20000 vs Zone 40000×40000，硬套会拉伸。
6. **共享只在父链**：本层 5 UISymbol/5 贴图各入度 1，但 #18595 被 3 个 wrapper 共享 → 原地改影响 3 个 ZoneManager；要隔离 clone #18595 或 #18608。
7. **不是单位模块**：T-34 前向 295 ∩ 17 = 0；全部 TUnite* 不可达。单位页找不到。
8. **`Zone_NOBODY.png` #115140 存在但 0 引用**；`DLC2_NOBODY` 键→StyleChange #18616（改字色），不是符号。
9. **`#command` 是 EXE 模板字面量**：`Commands['command']` 才被该标签使用；其它 `DLC2_*`/`default` 的选取机制不明；改键/增键可能无声无效。
10. **全库只有 1 个 TTextFormatScript**（7 个键）；不要拿 2014 Steam 指南的“许多 TFS 查找表”来预期本版数据（本库只 #18608）。
11. **`TTextFormatScript` 只有 `Commands` 一个字段**：换 `TFSName` 就是整张 7 键表都换；要保留 default/DLC2_NOBODY 样式必须整表 clone。
12. **对象没有名字**：0/5 `_ShortDatabaseName`、0/5 `ClassNameForDebug`、0/5 top-level；只能靠 id 或父键定位。
13. **构造器 0x34–0x44 的未注册字段**（0、±FLT_MAX）用途未知，不是 NDF 属性。
14. **类型安全**：`TTextFormatScriptCommand`（含 UISymbol）是 `Commands` 的合法值类型；别把任意对象塞进 Commands。

## 6. EXE 证据（只读反汇编）

### 6.1 继承与工厂

```
TTextFormatScriptCommand                    (factory @0x79bc40; size 0x10; NDF 0)
 ├─ TTFSCommand_StyleChange                 (factory @0x79bb3f; size 0x14; NDF 2: #18614/#18616)
 └─ TTFSCommand_AbstractSymbol              (factory @0x79ba70/0x79ba8f; size 0x10; NDF 0)
      ├─ TTFSCommand_UISymbol               (factory @0xf8a5af; size 0x48; NDF 5)  ← 本类
      └─ TTFSCommand_AlternativeUISymbol    (factory @0xf8a4ff; size 0x1c; NDF 0)
                                            (fields: SymbolFalse@0x10, SymbolTrue@0x14, Condition@0x18)
```

- RTTI：`re_rtti.txt:11575` = `.?AVTTFSCommand_UISymbol@Eugen@@`（0x1F5B198）；`11576` = `AlternativeUISymbol`（0x1F5B1C4）；`11568–11571` = `TPropertyTraits<refptr<TTFSCommand_AbstractSymbol>>`。
- 本类工厂 @`0xf8a5af–0xf8a5ca`（函数从 0xf8a550 起）：`push 0`；`push 0x48`（大小 72）；`push 0x19ef054`（类名）；`push 0xf8de10`（ctor）；`push [0x2024be8]`（基类 = `TTFSCommand_AbstractSymbol`，由 0x79ba8f 工厂存入）；`call 0x54f140`；存 `[0x20585f8]`。
- 基类：`TTFSCommand_AbstractSymbol`（0x10 大小，名字 0x19780ec，ctor 0x4de3b0，基类 `[0x2024bdc]`=`TTextFormatScriptCommand`）；`TTextFormatScriptCommand`（0x10，名字 0x19780b0，ctor 0x4de3b0，基类 `[0x2011cd4]`）。`TTextFormatScript` 工厂 @0x79bbef（0x18，名字 0x1978058，ctor 0x7a0b80，基类 `[0x2011cd4]`）。
- 也确认了 ABI 上 `TTFSCommand_UISymbol` 对象是 0x48 字节（见 ctor）。

### 6.2 字段注册 @`0xf8f670–0xf8f70e`（6 个）

| offset | 名字 | 名字 VA（file→VA） | helper | NDF 声明？ |
|---|---|---|---|---|
| 0x10 | `Texture` | 0x193ef24 | 0x9397d0 | 有 |
| 0x14 | `BBMin` | 0x19ef06c（0x15ee46c） | 0x544c60 | 有 |
| 0x20 | `BBMax` | 0x19ef074（0x15ee474） | 0x544c60 | 有 |
| 0x2c | `ShaderDescriptor` | 0x196fcc8 | 0x593150 | 有 |
| 0x30 | `SymetrieX` | 0x19ef07c（0x15ee47c） | 0x545460 | **无** |
| 0x31 | `UseTextColor` | 0x19ef088（0x15ee488） | 0x545460 | 有 |

- 每个字段都 `push offset`、`push 0`、`push name`、call helper，再 `call 0x5658a0` 注册。**6 个 vs NDF 5 个**的差 = `SymetrieX`。
- `AlternativeUISymbol` 的字段注册 @`0xf8f610–0xf8f663`：`SymbolFalse@0x10`（0x19ef0b8）、`SymbolTrue@0x14`（0x19ef0c4）、`Condition@0x18`（0x1963cb4）——3 个，NDF 0 实例。
- `TTextFormatScript.Commands` 的字段名 VA 0x19780a4（file 0x15774a4），xref `0x7a62ac`（注册/构造区域）。

### 6.3 构造器 @`0xf8de10`

- 分配 0x48；`call 0x795cc0`（基类/基构造初始化）；vtable `0x19eeff8`。
- 清零：`[esi+0x10]`（Texture）、`0x14–0x2c`（BBMin/BBMax/ShaderDescriptor）；**`word [esi+0x30]=0`**（SymetrieX+UseTextColor 两个 bool 默认 false）。
- `[esi+0x34]=0`、`[esi+0x38]=[esi+0x3c]=FLT_MAX (0x7f7fffff)`、`[esi+0x40]=[esi+0x44]=-FLT_MAX (0xff7fffff)`——字段注册表里没有这些名字，推测是运行时包围盒极值缓存（未证）。

### 6.4 字符串与文本模板

| 内容 | file | VA | 备注 |
|---|---|---|---|
| `TTFSCommand_UISymbol` | 0x15ee454 | 0x19ef054 | 类名；xref 0xf8a5b3 |
| `BBMin` / `BBMax` / `SymetrieX` / `UseTextColor` | 0x15ee46c / 474 / 47c / 488 | 0x19ef06c / 074 / 07c / 088 | 字段名，代码 xref 0xf8f695 / 6ae / 6e0 / 6f9 |
| `TTFSCommand_AlternativeUISymbol` | 0x15ee498 | 0x19ef098 | 兄弟类 |
| `+%1#command` + LF + `%2` | 0x15b9b94 | 0x19ba794 | UTF-16；xref 0xbc6ea9；**#command 的直接证据** |
| `ZONETO_NAM…`、`REINF_LAND/AIR/SEA` | 0x15b9b88、0x15b9bb4–0x15b9bd8 | — | 与 CommandPoint/增援标签同区的 ASCII token |
| 法语调试注释（command-point tag `Name`，`Nom du tag = %1`） | 0x15b9c00 | 0x19ba800 | UTF-16；xref 0xbc890b |
| `Typefaces.NdfBin` | 0x153da0c | 0x193e60c | 支持 Typefaces 是资源名 |
| `TTextModifier_UISymbolInsert` | — | 0x1F5B164 | RTTI 中，NDF 无 |

### 6.5 Typefaces NDF（旁证，不是本类）

- `data/reports/vfs_index.json`：`pc\ndf\nonpatchable\system3d\typefaces.ndfbin`（包 `131544\NDF_Win.dat`）。
- 从 `data/orig/NDF_Win_131544.orig` 只读抽到 `%TEMP%\typefaces.ndfbin`：**1,077 B / 33 对象 / 4 类**（`TTypefaceProxy` 18、`TFreeType3DSimulatedTypeface` 9、`TGlyphSlotsHandler` 5、`TFreeType3DSimulatedTypefaceWithHighlight` 1）。
- 字段：`Material` / `MaterialStroke` / `GlyphSlotsHandler` / `SecondaryGlyphSlotsHandlers` / `FreeTypeGenerator` / `Techno` / `InterCharSpace` / `IsMonospace` / `DefaultTypeface`。它们引用 `Shader`、`MaterialText_Text3D` 等 TRAN。说明 `Typefaces` 是字形/材质配置体系；但本类 `ShaderDescriptor` 到底怎样消费它，未证明。

### 6.6 没有证明的部分

- 未反汇编「`#command` 解析器」的主体；只有格式串 + Commands 表 + 字典结构的间接证据。
- `SymetrieX` 在 NDF 中没有声明（为什么没有？）；本轮没做 schema 修改或二进制补丁。
- 没有游戏运行截图、没有改 NDF、没有测试通过/失败的记录。

## 7. 已查资料 / 社区

- **工具/结构**：`schema_reference.json` 条目（objects 5；used 5/5/5/5/1；samples 与值一致）；`data/ndf/everything.ndfbin` 只读重算；`core/ndf_explore.py`。
- **旧浅层文档**：`03-visual.md`（只有 TUIResourceTexture，无 TTFSCommand_UISymbol/UISymbol/TFSName 命中）；`00-overview.md` 无；`UNIT_SCHEMA.md:426` 列本类；`DEEP_COVERAGE.md:210` 状态 researching；`NDF_DATA_GRAMMAR.md` 的 TRAN 说明。
- **同轮深度档**：
  - `TGfxDescriptorRuseChrono.json/.md` §3.3：`#18608` 7 个键、`#18595.TFSName`、3 wrapper 共享、40 对象闭包；
  - `TTextStyle.json/.md` §3.3.1：#18621/#18623 内联样式、字号 16000–35000、与 UISymbol BB 40000 同量级；
  - `TUIResourceTexture.json/.md` §2.2/§3.3：81920 vs 8404992、async TRAN[66]、`com_unit_big` 缺 async、`Zone_NOBODY #115140` 无引用；
  - `TParagraphStyle.md` L243/L436：RTTI 的 TTFSCommand 家族清单（没有段落切换命令）。
- **Mod-Toolkit 文档**（archive/research/WGRD-Mod-Toolkit-src/.../parameters/）：
  - `decks.md:59`：“`SymetrieX` mirrors an emoji horizontally. `UseTextColor` tints it with the surrounding text color.”
  - `interface.md:38` 同义复述。
  - `text-settings.md`、`visuals.md` 查过：无 TFS/UISymbol 内容（text-settings 只讲翻译/偏好，visuals 是其它视觉参数）。
- **Steam 指南**（只拿到搜索摘要，正文 `web_fetch` 两次超时）：Vaakalintu《Text Format Script: How I Learned to Stop Wargaming and Love the Tag》[链接](https://steamcommunity.com/sharedfiles/filedetails/?id=355698402) / [镜像](https://steamsolo.com/guide/text-format-script-how-i-learned-to-stop-wargaming-and-love-the-tag-everything-you-need-flags-colours-symbols-and-more-wargame-red-dragon/)：摘要说 TTextFormatScript 是 “numerous lookup tables for different parameter entries for ingame text-embedded graphics”，并提及 flags / colours / symbols；Steam [“Hashtag Codes” 讨论](https://steamcommunity.com/app/919640/discussions/0/4158467629229075725/) 的摘要说 symbols/flags 可与 plain white text 并用。**全文未读到**。
- **Web 搜索**：`"TTFSCommand_UISymbol"`、`"TTextFormatScript" Wargame Red Dragon`、`"DLC2_NATO"`、`"com_unit_big.png"` 等均无字段级命中；命中的 TTextFormatScript 页面只到作者/摘要层。
- **旧审计**：`archive/shelved/bigmek_data/schema/class_schema_all.json`（objects 5 / 5 属性）、`component_audit.json` 与本轮一致；`archive/shelved/projects/editor/zh_labels.json:1761` 旧标签“指挥界面符号”。

## 8. 实验规格（全部 not_run，由 lead 的统一测试通道执行）

| id | 实验 | 判读 |
|---|---|---|
| **T-UISYMBOL-01** | clone #18622（保留 mask 81920），FileName 改成同 mask 的显眼标签图（如 #94390 的 `LabelIcons/RTS/NATO_Armored.png`；或任何 mask 81920 的图），只把 `#18615.Texture` 指向 clone；进遭遇战部署/指挥阶段看 CommandPoint 标签（`+<Name>` 后、换行前的 #command 槽）是否换图。 | 换图 → `#18608.Commands['command']`→UISymbol→Texture 成立；不变 → 查 TFS 是否被使用/键是否另有选择条件。 |
| **T-UISYMBOL-02** | A) 把 #18615.UseTextColor 设 False/删；B) 另一副本给 #18617 加 UseTextColor=True，并把 #18595.TextStyleName 的 #18606 颜色改纯红 (255,0,0,255)。分别进游戏看标签。 | True 时 command 图标随文字变红/被染、False 保持原色；Zone_NATO 加 True 后也被染色。若都不变，说明开关另有条件/跟随的不是 #18606。 |
| **T-UISYMBOL-03** | 只把 #18615 的 BBMin/BBMax 改成 (0,-40000,0)/(40000,0,0)（方形），贴图不变；另做一版 BBMax.x=20000；对比图标高度/宽度和拉伸/裁切。 | 图标随 BB 变高/变窄 → BB 是局部包围盒（非像素）；并记是否影响相邻文本排版。 |
| **T-UISYMBOL-04** | 把 #18617–#18620 的贴图 clone 成 4 张可区分标记图（或一次只换 #18617），保留键；用 NATO/PACT、OPFOR 条件/DLC2 相关 deck 建对局，看 CommandPoint 标签显示哪张 Zone 图。 | 不同对局显示不同 Zone_* → 键按阵营/模式选变体；始终显示 command 图标 → 这 4 键未接入该标签解析（可能别处用/废弃）。 |
| **T-UISYMBOL-05** | clone #18595 与 #18608；clone TFS 的 Commands 删掉 command 键（或改指 StyleChange），clone label.TFSName 指向它；只把 #115041（TScriptZoneManagerDescriptor #115036 的 wrapper）.RuseChronoLabelDescriptor 指向 clone label（或 clone #115041 后改 #115036.CommandPointFeedbackDescriptor 指向它）。进游戏看该槽显示字面 `#command`、图标消失还是回退 default，并确认其它 manager 未变。 | 显示字面 `#command` → 键即标签词表、无键则不解；有回退/隐藏 → 说明有 default fallback。顺带验证共享范围。 |
| **T-UISYMBOL-06** | （需 schema 扩展）给 NDF 的 TTFSCommand_UISymbol 增加 Bool 属性 SymetrieX（EXE 0x30 对应字段），只给 #18615 设 True，看 command 图标是否水平镜像。 | 标准 set_prop 写不了未声明属性；若测试通道不支持 schema 扩展则不做，保留 open question。 |

## 9. 开放问题 / 未证

1. `#command` 到 #18615 的运行时替换具体怎么发生？解析器语法（# 触发、是否允许 `#command{...}`、转义）未测。
2. `DLC2_*` 与 `default` 键何时被选？是文本里可写的 hashtag（#DLC2_NATO）还是引擎按 DLC2/阵营/OPFOR 自动选的变体？为何 `DLC2_NOBODY` 是 StyleChange？
3. `UseTextColor=True` 的视觉算法：乘 RGB、替换、还是只影响 alpha？“周围文字颜色”是 #18606、行内 #18621/#18623、还是运行时混合？
4. `ShaderDescriptor=TRAN[65] Typefaces` 到底怎么用？是否加载 `typefaces.ndfbin`？控制字形生成、材质还是采样器？改/删会怎样？
5. BB 的 40000 是什么单位（3D 文本内部单位/设计单位/像素）？负 y、z=0 含义？屏幕换算、宽高比不符时拉伸还是裁切？
6. `SymetrieX` 为什么 EXE 有、NDF 没声明（0/5 实例）？是 NDF 类表漏了、旧版遗留，还是本来不导出？能否通过未声明属性写/要改 schema？真的镜像 X 吗？
7. 构造器 0x34–0x44 未注册字段（0、±FLT_MAX）是什么？运行时包围盒缓存？
8. `TTextFormatScript #18608.Commands` 的顺序/优先级（default 是否 fallback）、大小写敏感性；它除 `TFSName` 文本外是否还用于 #18595 的其它文本？
9. `everything.ndfbin` 之外（其它 NDF 包/语言/模式）是否还有 TTextFormatScript 实例？2014 指南的“许多 TFS 查找表”在本版只剩 #18608；是否合并/裁剪未证。
10. `TTFSCommand_AlternativeUISymbol`（SymbolFalse/SymbolTrue/Condition，0 实例）与 RTTI 的 `TTextModifier_UISymbolInsert` 是什么关系？是否曾/仍能替代本类某些路径？
11. `Zone_NOBODY.png #115140`（0 引用）与 `DLC2_NOBODY`→StyleChange 是有意（Nobody 只改字色）还是数据残漏？
12. 改本类对回放、多人同步、存档、反作弊、语言切换的影响未知（本轮未启动游戏、未改 NDF）。

## 10. 复现（只读）

- 数据：`python core\ndf_explore.py class-objs TTFSCommand_UISymbol`、`python core\ndf_explore.py object 18615 --depth 1`、`python core\ndf_explore.py refs 18615`。
- 本轮 `%TEMP%` 只读脚本（都已保留于临时目录，可重跑）：
  - `ui_symbol_dump.py`（5 对象全值）、`ui_symbol_refs.py`（入边 + TFS #18608 Commands）、`ui_symbol_tex2.py`（5 张 TUI 的字段/路径/出边）、`ui_symbol_closure.py`（前向 10/15、反向 17、T-34 295∩0、TTFS 家族计数）。
  - `ui_symbol_va.py` / `ui_symbol_dis2.py` / `ui_symbol_names.py` / `ui_symbol_ctor.py`（EXE 字符串 VA、工厂 @0xf8a5af、字段注册 @0xf8f670、构造器 @0xf8de10、名称解析）。
  - `ui_symbol_typefaces.py` / `ui_symbol_typefaces2.py`（从 `data/orig/NDF_Win_131544.orig` 只读抽出 typefaces.ndfbin 并 dump）。
- 只写入了：
  - `data/modules/deep/TTFSCommand_UISymbol.json`
  - `docs/modules/deep/TTFSCommand_UISymbol.md`
- **未启动游戏、未改 NDF、未修改其它文件。** 所有运行时语义仍标 `needs_test`。
