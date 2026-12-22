# TTextFormatScript · 文本格式脚本（#哈希标签命令字典）

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-22 · 作者 `deep-textformatscript` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 取值 / 引用 / 跨包分布 / EXE 工厂与字段注册 = 只读重算 + 静态反汇编；**未启动游戏**，`#tag` 的运行时替换、边界与回退未实测）
>
> 配套机器可读档案：[`data/modules/deep/TTextFormatScript.json`](../../../data/modules/deep/TTextFormatScript.json)（DEEP_PLAN §2 全键；`key_fields` 覆盖全部 1 个声明属性）。

## 0. 一句话（以及一个必须写清的口径）

**TTextFormatScript 是「文本里的 `#代码` → 命令对象」的查找表**：唯一字段 `Commands`（MapList）把 `WideString` 键映射到 `TTFSCommand_UISymbol`（内嵌贴图）或 `TTFSCommand_StyleChange`（切 `TTextStyle`）。在 **375 类口径的 `everything.ndfbin`** 里只有 **1** 个实例 **#18608**（7 键），只经 `TRuseChronoLabelDescriptor #18595.TFSName` 挂在 CommandPoint 3D 标签上；但**同层全包扫描**发现 **277** 张（`components.ndfbin` 5 张 + 271 个 `cutscenevideos.ndfbin` 各 1 张），两个口径不能混用。

| 速览 | 结论 |
|---|---|
| 它是什么 | 富文本 `#标签` 命令表：key=`#` 后的字样（WideString），value=命令对象（ObjectReference）；没有别的字段 |
| 375 类口径实例 | **1**：`TTextFormatScript #18608`（class idx **73**，top=False） |
| 声明属性 | **1**：`Commands`（prop id **415**，MapList，7 对，fill 1/1） |
| 7 个值 | 5 × `TTFSCommand_UISymbol`（#18615/#18617–#18620）+ 2 × `TTFSCommand_StyleChange`（#18614/#18616） |
| 唯一入边 | `TRuseChronoLabelDescriptor #18595.TFSName`；#18595 被 3 个 wrapper（#18582/#18591/#115041）共享 |
| 前向 / 反向闭包 | 15 / 12 个对象（含自身）；T-34 #19914 闭包交集 **0** |
| 全层 TFS 分布 | **277** 张 / 273 个文件 / **822** 对：everything 1 + components 5 + cutscene 271；UISymbol 221、StyleChange 601 |
| 单位可达 | **0**（不是单位模块） |
| 运行时确定度 | 结构/值/引用 100% 确定；`#tag` 解析、选表、缺键/重复键/回退 **未证** |

> **⚠ 口径提醒（对已有深档的补充）**：`TTFSCommand_UISymbol`、`TTFSCommand_StyleChange`、`TRuseChronoLabelDescriptor`、`TGfxDescriptorRuseChrono`、`TTextStyle` 等深档说的「全库只有 1 张 TFS / 5 个 UISymbol / 2 个 StyleChange」是在 **`data/ndf/everything.ndfbin`（375 类数据集）** 成立。按 `data/orig/_ndfL_131544.orig` 的 2664 个 ndfbin 全量解析：TFS **277**、UISymbol **221**、StyleChange **601**。不改变 everything 口径下的任何结论（#18608 的 7 键、入边、闭包 15/12、T-34 可达 0 均正确）。

## 1. 375 类口径（`everything.ndfbin`）

数据：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top。

### 1.1 类声明与唯一实例

| 项 | 值 |
|---|---|
| 类 | `TTextFormatScript`，class index **73** |
| 实例 | **1**：#18608（top=False，offset 1,260,001） |
| 声明属性 | **1**：`Commands`（prop id **415**，MapList） |
| 填充 / 总使用 | `Commands` 1/1（1.0）；总属性使用 1 |
| 名称 | 0/1 `ClassNameForDebug`、0/1 `_ShortDatabaseName`（没有名字可搜，只能按 id 或类表） |
| 7 个值 | `TTFSCommand_StyleChange` 2 个 + `TTFSCommand_UISymbol` 5 个（详见 §1.3） |
| 权威 schema | `schema_reference.json:6364–6383`：objects 1、props 1、Commands type MapList、used 1 / total 1 / fill 1.0、sample `MapList[7]`；`class_schema_all.json:11621–11632` 同；`UNIT_SCHEMA.md:519` `| TTextFormatScript | 1 | 1 | Commands |` |
| EXE | 工厂 @`0x79bbef`（size **0x18**）；ctor @`0x7a0b80`；字段注册 @`0x7a62a0` **只注册 Commands@0xc**（见 §7） |

### 1.2 唯一字段 `Commands`

- 类型：**MapList（0x12）**，7 对。key 全部 **WideString（0x08，内联 UTF-16）**，value 全部 **ObjectReference（0xBBBBBBBB，8 B）**——全层 822 对全是这一组合。
- schema_reference 只到「MapList」，不声明 key/value 类型；**value 的静态类型是 `TTextFormatScriptCommand`**（EXE RTTI：`TFastHashMap<TEugString<wchar_t>, refptr<TTextFormatScriptCommand>>`，`re_rtti.txt:3256–3261, 3382`）。NDF 里出现的具体子类只有 `TTFSCommand_UISymbol` 与 `TTFSCommand_StyleChange`。
- 键就是显示文本里 `#` **后面**的字样本身（不含 `#`）；不是对象名字段。
- 7 对全填、没有空值；无 `Name`/`Color`/`FontSize`/`Style`/`Texture` 等其它字段。
- 运行时容器是无序 hash map：MapList 的顺序只是序列化顺序，**不是优先级/fallback 的证据**。

### 1.3 7 个键全表（MapList 顺序）

| # | key | 值对象 | 值类 | 效果（沿对象引用展开） |
|---:|---|---:|---|---|
| 0 | `default` | #18614 | TTFSCommand_StyleChange | `.Style`→TTextStyle **#18621**：FontSize 35000，ColorUp=ColorBottom=(255,255,117,255)，ColorStroke=(0,0,0,255)；未写 Stroke/AllowSmallFont |
| 1 | `command` | #18615 | TTFSCommand_UISymbol | `.Texture`→#18622 `GameData:/Assets/2D/Interface/UseInGame/Area/com_unit_big.png`；BBMin (0,-20000,0)/BBMax (40000,0,0)；`.ShaderDescriptor`=TRAN[65] `Typefaces`；`.UseTextColor`=True |
| 2 | `DLC2_NOBODY` | #18616 | TTFSCommand_StyleChange | `.Style`→TTextStyle **#18623**：FontSize 35000，ColorUp (128,128,128,255)，ColorBottom (128,128,255,255)，ColorStroke (0,0,0,255) |
| 3 | `DLC2_NATO` | #18617 | TTFSCommand_UISymbol | `.Texture`→#18624 `Zone_NATO.png`；BBMin (0,-40000,0)/BBMax (40000,0,0)；UseTextColor 未写（缺省 False） |
| 4 | `DLC2_PACT` | #18618 | TTFSCommand_UISymbol | `.Texture`→#18625 `Zone_PACT.png`；其余同 #18617 |
| 5 | `DLC2_NATO_OPFOR` | #18619 | TTFSCommand_UISymbol | `.Texture`→#18626 `Zone_NATO_OPFOR.png`；其余同 #18617 |
| 6 | `DLC2_PACT_OPFOR` | #18620 | TTFSCommand_UISymbol | `.Texture`→#18627 `Zone_PACT_OPFOR.png`；其余同 #18617 |

- 4 张 Zone 贴图路径前缀 `GameData:/Assets/2D/InterfaceWithMipmap/DLC2/`，UsefulnessMask=8404992，带 `AsynchronousTextureSourceCarac=TRAN[66]`；`com_unit_big.png` 的 mask=81920，无 async（详见 [TTFSCommand_UISymbol.md](TTFSCommand_UISymbol.md)）。
- 5 个 UISymbol 的 ShaderDescriptor 全是 TRAN[65] `Typefaces`。
- 颜色值按现有 [TTextStyle.md](TTextStyle.md) 档的 RGBA 约定读出，通道顺序未反编译确认。
- 注意：这两个「样式」条目（`default`、`DLC2_NOBODY`）**不是** UISymbol；它们指向的 #18621/#18623 是 TTextStyle，不是本类实例。

### 1.4 值侧两类命令（不是本类字段）

| 类 | 实例（everything） | NDF 声明字段 | 作用 |
|---|---|---|---|
| `TTFSCommand_StyleChange` | #18614（default）、#18616（DLC2_NOBODY） | `Style`→TTextStyle | 把 tag 区段切到目标文本样式 |
| `TTFSCommand_UISymbol` | #18615、#18617–#18620 | `Texture`（TUIResourceTexture）、`BBMin`/`BBMax`（Vector）、`ShaderDescriptor`（TRAN）、`UseTextColor`（Bool） | 把 tag 换成一张内嵌贴图 |

EXE 里同家族还包括 `TTextFormatScriptCommand`（基类，size 0x10）、`TTFSCommand_AbstractSymbol`（size 0x10）、`TTFSCommand_AlternativeUISymbol`（size 0x1c，字段 SymbolFalse/SymbolTrue/Condition）——这三个在全层 2664 个 ndfbin 的 class 表里 **0 出现、0 实例**（只存在于 EXE RTTI/工厂）。`TTextModifier_*`（RTTI 3368–3374）也不是这组 NDF 类。

## 2. 引用图：谁引用它 / 它引用谁

### 2.1 前向（it references）

```
TTextFormatScript #18608 (Commands MapList, 7 items)
├─ default        → #18614 TTFSCommand_StyleChange → Style → #18621 TTextStyle
├─ command        → #18615 TTFSCommand_UISymbol → Texture → #18622 com_unit_big.png
├─ DLC2_NOBODY    → #18616 TTFSCommand_StyleChange → Style → #18623 TTextStyle
├─ DLC2_NATO      → #18617 TTFSCommand_UISymbol → Texture → #18624 Zone_NATO.png
├─ DLC2_PACT      → #18618 TTFSCommand_UISymbol → Texture → #18625 Zone_PACT.png
├─ DLC2_NATO_OPFOR→ #18619 TTFSCommand_UISymbol → Texture → #18626 Zone_NATO_OPFOR.png
└─ DLC2_PACT_OPFOR→ #18620 TTFSCommand_UISymbol → Texture → #18627 Zone_PACT_OPFOR.png
```

- **前向闭包 15**（含自身）= 1 TFS + 2 StyleChange + 5 UISymbol + 2 TTextStyle + 5 TUIResourceTexture。
- 直接出边只有 7 条，全是 Commands 的 ObjectReference。UISymbol 的 `ShaderDescriptor` 是 TRAN（不是对象边）；4 张 Zone 贴图上的 `Async…` 也是 TRAN。
- 没有出边指向自己/其他 TFS。

### 2.2 反向（who references it）

唯一入边是 `TRuseChronoLabelDescriptor #18595.TFSName`（全库 TFSName 只此 1 处；#18595 12 个字段之一，fill 1/4）：

```
TGamePhaseManagerDescriptor #18571 (top)
├─ GamePhaseDescriptorList[0] → TWargameGamePhaseDescriptor #18572 (GamePhaseType=2)
│     .ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574
│       .CommandPointFeedbackDescriptor → #18582 TGfxDescriptorRuseChrono → #18595
├─ GamePhaseDescriptorList[1] → TDeploiementGamePhaseDescriptor #18573 (GamePhaseType=1)
│     .ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575
│       .CommandPointFeedbackDescriptor → #18591 → #18595
TWorldInterface #115030 (top)
└─ ScriptZoneManagerDescriptor → TScriptZoneManagerDescriptor #115036
      .CommandPointFeedbackDescriptor → #115041 → #18595

#18595 TRuseChronoLabelDescriptor
  .TFSName → #18608 TTextFormatScript
```

- **反向闭包 12**（含自身）：#18608、#18595、3 wrapper（#18582/#18591/#115041）、3 manager（#18574/#18575/#115036）、2 phase（#18572/#18573）、2 root（#18571/#115030）。
- **T-34 可达性 = 0**：Unit_T34_85M #19914 前向 295 个对象 ∩ 前向 15 = 0，∩ 反向 12 = 0；反向闭包没有任何 TUnite* / 模块类。它不是单位模块，在 `/unit` 的单位页找不到，只能从类表/按 id 或从 #18595 上溯。
- 跨包：`components.ndfbin` 的 5 张 TFS 各只有 1 条入边——见 §3.2；271 个 `cutscenevideos.ndfbin` 的 TFS 是 **top=True 且文件内 0 入边**（不能因无入边判废弃）。

### 2.3 共享

- **everything 本层 0 共享**：5 个 UISymbol 入度 1、5 张贴图入度 1、2 个 TTextStyle 入度 1；没有两个键指向同一个命令对象。
- **共享在上游**：#18595 入度 3，三个 ZoneManager 的 CommandPoint 槽共用同一个 label → 同一张 #18608 → 同一张 7 键表。原地改 #18608 任一键/任一命令/TTextStyle/贴图，会同时影响命令阶段、部署阶段、脚本战区 3 槽。要单槽变，必须 clone #18595 → clone #18608 →（按需 clone 命令/TTextStyle）→ clone 目标 wrapper → 重指 manager 的 CommandPointFeedbackDescriptor。
- **跨包 components 共享很重**：命令对象入度均 1（不复用），但 TTextStyle 28 个里 16 个多引用（最热 #74 入度 205 = style guides 的 BasicTextStyle，也是 TFS #391/#550/#578 的 default 目标）；#511 被 styleGreen×2 用、#533 被 styleYellow/styleyellow 共用、#538 被 blue/styleblue 共用、#541 被 red/stylered 共用。TUIResourceTexture 925 张里 96 张多引用（最多 #1126 共 32 条）。改这些目标会波及整套 UI。
- **cutscene**：每个文件里的 2 个 StyleChange 与 2 个 TTextStyle 都只被本地 TFS 引用（入度 1）；271 个文件之间是不同文件里的对象（相同本地 id 不代表同一对象）。

## 3. 跨包分布：everything 之外还有 276 张

做法：对 `data/orig/_ndfL_131544.orig` 里全部 **2664 个 ndfbin** 逐个 `ndf.Ndf(...)` 解析（2664/2664 成功），按 class 名找 `TTextFormatScript` / `TTFSCommand_UISymbol` / `TTFSCommand_StyleChange`。另对 11 个 `_ndfL_*.orig` 层和 `NDF_Win_131544.orig` 复扫。

### 3.1 全层总表（layer 131544）

| 范围 | TFS | TTFSCommand_UISymbol | TTFSCommand_StyleChange | 文件数 |
|---|---:|---:|---:|---:|
| everything.ndfbin（375 类口径） | 1（#18608） | 5 | 2 | 1 |
| components.ndfbin | 5（#90/#327/#391/#550/#578） | 216 | 57 | 1 |
| cutscenevideos.ndfbin ×271 | 271（每文件 1） | 0 | 542（每文件 2） | 271 |
| **本层合计** | **277** | **221** | **601** | **273** |

- 273 个含 TFS 的 ndfbin = 1 gfx + 1 ui + 271 map。`Commands` 项共 **822** 对（7 + 273 + 542），全部 WideString→ObjectReference；目标类合计 221 + 601 = 822。
- 11 个 `_ndfL_*.orig` 层都是 **277 TFS / 273 文件 / 601 StyleChange**；UISymbol 总数随补丁层变化 **216–221**（差在 components）。`NDF_Win_131544.orig` 同样是 277/601/221。
- `TTextFormatScriptCommand`、`TTFSCommand_AbstractSymbol`、`TTFSCommand_AlternativeUISymbol` 在 2664 个 ndfbin 的 class 表里 0 出现、0 实例。

### 3.2 `components.ndfbin` 的 5 张 UI 文本表

文件：`pc\ndf\patchable\ui\components.ndfbin`（48,651 B；2,816 对象 / 115 类 / 730 属性 / 1,036 字符串 / 712 TRAN / 841 top）。TTextFormatScript class idx **12**，5 个，Commands pid **98**，top 全 False。

| TFS | 键数（UISymbol + SC） | 入边（唯一） | style guide → 谁用 |
|---:|---|---|---|
| **#90** | 97（90 + 7） | #76 `TUIWargame2CockpitStyleGuide.TextFormatScript` | `TUIWargame2InGameResources #2204` / `ShowRoomResources #2400` / `StrategicResources #2434` 的 `MainStyleGuides[0]` |
| **#327** | 51（45 + 6） | #326 同上的 `.TextFormatScript` | 同三个资源的 `MainStyleGuides[1]` |
| **#391** | 86（66 + 20） | #381 `TUIWargame2DeskStyleGuide.TextFormatScript` | `TUIWargame2OutGameResources #635.MainStyleGuides[0]` |
| **#550** | 21（9 + 12） | #549 同上 | `#635.MainStyleGuides[1]` |
| **#578** | 18（6 + 12） | #577 同上 | `#635.MainStyleGuides[2]` |

- 合计 **273 键 / 140 个不同键名**；216 UISymbol + 57 StyleChange，所有命令对象入度恰 1。5 个 style guide 对象自身 top=True。
- 键名样本：`default`、`pricetext`、`style1`、`styleGreen`、`styleYellow`、`styleyellow`、`grayed`、`grayed2`、`smallertitle`、`coloredtext1/2`、`conquestincometext`、`star`、`smallstar`、`starIcon`、`lockIcon`、`command`、`reco1–3`、`unplugged`、`capital`、`airport`、`harbor`、`loupe`；国家/联盟：`US`、`UK`、`FRA`、`RFA`、`RDA`、`URSS`、`CAN`、`DAN`、`SWE`、`NOR`、`FIN`、`POL`、`CZ`、`TCH`、`CHI`、`JAP`、`ROK`、`NK`、`ANZ`、`HOL`、`ISR`、`YUG`、`SA`、`ITA`、`GER`、`NATO`、`PACT`、`OTAN`、`EURO`、`NSWP`、`CMW`、`REDDRAGONS`、`BLUEDRAGONS`、`SCAND`、`LAND`、`NORAD`、`NLGR`、`FINPOL`、`YUGVAK`；兵种/编制：`type_infantry`…`type_air_sead`（30 个 `type_*`）、`Armored`、`Marine`、`Mecanized`、`Motorised`、`Airborne`、`Support`、`Naval`、`CatA/B/C`、`1vs1`…`10vs10`、`sea`、`land_sea`；状态：`initiative_full/empty`、`cohesion_full/empty`、`cohesion_bonus_full/empty`、`contentDLC`、`locked`、`supply`、`gras`、`gras1`、`iconSteam/GOG/Epic/Wargaming/Eugen`。
- 逐表全部 273 个键名在 JSON 的 `distribution.components_tables[].keys`。
- **重复键**：TFS #90 的 `PACT` 两项（#37→#133、#40→#136；两 UISymbol 的 Texture 同为 #196 `PACT_FLAG.png`，BB 同为 (0,-0.85,0)/(1.7,0.15,0) → 视觉等价）；TFS #391 的 `styleGreen` 两项（#2→#402、#66→#466；都→TTextStyle #511）。未见其它重复。
- **大小写别名**：`styleYellow`/`styleyellow`→#533；`blue`/`styleblue`→#538；`red`/`stylered`→#541。两 spelling 同时存在且同一 TTS → 说明 case-sensitive 查表并刻意提供两种写法（未实测）。
- **量纲**：components 的 FontSize 多为 **1.0**、UISymbol BB 约 **1–2** 单位；与 everything 的 35000 / 40000、cutscene 的 40/26 是不同上下文的本地单位。`command` 图标：TFS 90→#187、327→#377、391→#464 都→贴图 #320 `…/UseInGame/LabelIcons/com_unit.PNG`，BB (0,-0.8,0)/(2.0,0.2,0)，UseTextColor True；TFS 550→#560 用 `…/UseOutGame/com_unit.PNG`、BBMax x=1.0、无 UseTextColor（同语义，不同 UI 量纲）。

### 3.3 `cutscenevideos.ndfbin` 的 271 张表

- 分布：`pc\ndf\patchable\map\<map>\cutscenevideos.ndfbin`，**271 个文件**各 1 张 TFS（本地 id 0、class idx **0**、Commands pid **0**、**top=True**）。每个文件 26 对象 / 11 类（部分战役文件 33/17），与 TFS 同文件的还有 `TVideoSubtitlesDico`、`TCutSceneBlackBoards`、`TParagraphStyle`、`TLoadableQuadTextureAnimatedBlade` 等。
- 每个文件 **2 对**：`default` → `TTFSCommand_StyleChange` → `TTextStyle`（FontSize 40.0、Offset (0,20,0)、ColorUp=ColorBottom=(255,255,255,255)、ColorStroke=(0,0,0,255)、Stroke=True，6 属性）；`invisible` → `StyleChange` → `TTextStyle`（FontSize 26.0、Stroke=True，仅 2 属性）。
- **271/271 文件**的键集合与两份 TTextStyle 的全部属性签名逐值一致（全量比对，无例外）。
- TFS 在文件内 **0 条 ObjectReference 入边**、top=True；**推测**是过场字幕的默认/隐藏格式表（`invisible` 很可能是隐藏态），但哪个字段/管理器选它未证——只能说是文件级模板，不要按普通对象引用去改。

### 3.4 跨包差异（坑的根因）

| 项 | everything | components | 每个 cutscenevideos |
|---|---|---|---|
| TTextFormatScript class idx / Commands pid | 73 / 415 | 12 / 98 | 0 / 0 |
| TTextFormatScript 实例数 | 1 | 5 | 1 |
| 表大小 | 7 | 18–97 | 2 |
| TTextStyle 声明 | FontSize/ColorUp/ColorBottom/ColorStroke/Stroke/AllowSmallFont（无 Offset） | 同左 | FontSize/**Offset**/ColorUp/ColorBottom/ColorStroke/Stroke（**无 AllowSmallFont**） |
| 代表 FontSize | 35000 | 1.0 左右 | 40 / 26 |
| TFS 的 top 标记 | False | False | True |
| 谁引用 | #18595.TFSName | style guide `.TextFormatScript` | 无（文件内 top） |

**class index / property id 是文件局部的**；`schema_reference` 的 375 类 schema 只适用于 everything。把 (73,415) 套到别的文件、把 everything 的 TTextStyle/BB 数值跨包复制都会出错。

## 4. 文本里真的有 `#标签`：us 本地化实证

方法：`GameData` overlay（`data/reports/vfs_index.json`）读 **us** 语言的 **325 个 TRAD `.dic`**（`schema_audit.read_dic`；20,455 条含每文件 1 条 sentinel ≈ 20,130 有效），对 components 的 **140** 个 TFS 键做 `#key`（后随非 `[A-Za-z0-9_]`）匹配。

- **6** 个 `.dic` 含 `#`：`event_popup.dic`、`interface_ingame.dic`、`interface_outgame.dic`、`maps.dic`、`tutos.dic`、`unites.dic`；共 **584** 条含 `#`。
- **60 / 140** 个 components 键名以 `#key` 命中。最高：`command` **171**、`reco2` 128、`reco1` 103、`reco3` 32、`3vs3` 14、`1vs1` 13、`4vs4` 13、`2vs2` 12、`styleGreen` 12、`sea` 8、`styleYellow` 8、`land_sea` 6、`styleblue` 5、`stylered` 5、`RFA` 4、`star` 4、`10vs10` 3。
- 实例：
  - `interface_ingame.dic`：`#conquestincometext{[+%1]}#command` —— 同一串里一个 StyleChange tag（包住 `[+%1]`）+ 一个无括号图标 tag。
  - `tutos.dic`：`Command units are indicated by the #command symbol …` —— 教程正文直接用 `#command`。
  - `event_popup.dic`：`#styleGreen{Le cessez-le-feu entrera en vigueur demain 6h. …}`（与 [TStrategicMapEventPopupDescriptor.md](TStrategicMapEventPopupDescriptor.md) 的 12 条 `#style…` 统计一致）。
  - `interface_ingame.dic`：`A conflict is occurring in zone #styleTurquoise{%1} at #styleYellow{%2}`。
  - `interface_outgame.dic`：`Next level star reward #styleYellow{+%1}#star`。
  - `maps.dic`：`#3vs3 Bloody Ridge`、`#styleblue{M1A1 Abrams}`；`interface_outgame.dic`：`#RFA WEST-GERMANY`、`#US USA`。
- 与 Steam 指南（[Vaakalintu 指南](https://steamcommunity.com/sharedfiles/filedetails/?id=355698402)，[SteamSolo 镜像](https://steamsolo.com/guide/text-format-script-how-i-learned-to-stop-wargaming-and-love-the-tag-everything-you-need-flags-colours-symbols-and-more-wargame-red-dragon/)）逐项对照：指南的 `#PACT/#OTAN/#YUGVAK/#FINPOL/#NLGR/#TCH/#RFA/#styleyellow/#styleGreen/#pricetext/#Mecanized/#reco1–3/#command/#star` 等都在 140 个键名中（连 `Mecanized` 的拼写都一致）；指南标注 "Ingame flare markers only" 的 `#default/#coloredtext1/#coloredtext2/#conquestincometext/#smallertitle` 正好对应 cockpit 表 #90/#327 的键。指南还给出 `#Code{Text}`、闭括号可省、可堆叠（`#blue{VIVE#style1{LA#red{FRANCE`）、反斜杠转义 `\#`。
- **边界**：7 个 everything 键中只有 `command` 在 us `.dic` 命中 1 次（`tutos.dic` 的 `#command symbol`），其余 6 个 0 命中——不能把教程里的 `#command` 当作 #18608 被本地化文本使用（它更可能由 components 的 `command` 键解析）；也不能证明某个具体 UI 字符串由 5 张 components 表中的哪一张解析。

## 5. 怎么用 / 怎么改

### 5.1 在 everything（375 类）口径

1. 从类表/按 id **18608** 打开；或从 `TRuseChronoLabelDescriptor #18595.TFSName` 进入（单位页找不到它）。
2. 改某键行为：`Commands` 是 WideString→ObjectReference 的 MapList。把对应 key 的 **ObjectReference** 改指到已有/克隆的 `TTFSCommand_UISymbol` 或 `TTFSCommand_StyleChange`（值 #18615/#18617–#18620 与 #18614/#18616）。**不要**把 TTextStyle、TUIResourceTexture、字符串或 TRAN 写进 Commands。
3. 改图标/样式：去值侧改——UISymbol 的 `Texture`→TUIResourceTexture、`BBMin/BBMax`、`UseTextColor`、`ShaderDescriptor`；StyleChange 的 `Style`→TTextStyle 的 `FontSize/ColorUp/ColorBottom/ColorStroke/Stroke/AllowSmallFont`（详见 [TTFSCommand_UISymbol.md](TTFSCommand_UISymbol.md)、[TTFSCommand_StyleChange.md](TTFSCommand_StyleChange.md)、[TTextStyle.md](TTextStyle.md)）。
4. 加键：**clone 整张 #18608 的 Commands（7 对）** → 追加一对 WideString→命令对象（key 不含 `#`）。只有文本里出现 `#key{…}` 且该文本读取这张 TFS 才生效；375 类口径只有 #18595 持 TFSName，所以加的非 command 键不会被 CommandPoint 模板用到（除非把你的 clone label 的 TFSName 指到 clone TFS 并改相应文本）。
5. 改键名必须匹配文本；不要加 `#`。`command` 是唯一在 EXE 有硬编码字面量（CommandPoint 模板）的键。
6. 隔离：clone #18595 → clone #18608（→ 按需 clone 命令/TTextStyle）→ clone 目标 wrapper → 重指 manager 的 CommandPointFeedbackDescriptor（3 槽：#18582 命令阶段 / #18591 部署阶段 / #115041 脚本战区）。

### 5.2 在 components（UI 文本）口径

- 5 张表分别挂在 `TUIWargame2CockpitStyleGuide #76/#326` 与 `TUIWargame2DeskStyleGuide #381/#549/#577` 的 `TextFormatScript` 字段上；这些 style guide 再由 `TUIWargame2InGameResources #2204` / `ShowRoomResources #2400` / `StrategicResources #2434`（cockpit 两张）与 `TUIWargame2OutGameResources #635`（desk 三张）的 `MainStyleGuides[]` 引用。
- 想改 `#styleGreen`、`#US`、`#star`、`#reco1` 等的颜色/图标：改这 5 张表对应的键目标（不是 #18608）。共享严重：改 #74/#511/#533 这类 TTStyle 或热门贴图会影响大量文本；要单键生效就 clone 该键的 StyleChange/UISymbol（以及对 TTStyle/贴图）并改该键的指针。
- 要**新增标签**（例如 `#styleMagenta`）：clone 一张 components TFS（整表）→ 加宽键→ clone style guide / 改 `TextFormatScript` 重指 → 在文本（us `.dic`）里写 `#styleMagenta{…}`。全部要测试副本。
- 当前仓库的 375 类表编辑器/`schema_reference`/`data/editor/project.json`/`core/deep_clone.py` 都不覆盖 components 或 cutscene 的类（跨包编辑需要扩展 schema 与写回通道）。

### 5.3 不做的事

- 不往本类写 `Name/Color/FontSize/Style/Texture` 等未声明字段（EXE 也只注册 Commands@0xc）。
- 不把 `default` 当「兜底」；不把 MapList 第 0 项当优先级；不故意造重复键。
- 不把 `TTFSCommand_StyleChange.Style` 指到 TParagraphStyle/UISymbol；不存在段落切换命令。
- 不原地改共享的 #18608/#18595（三个 ZoneManager 同变）。
- 不把 everything 的 class/prop id 或 BB/FontSize 数值套到 components/cutscene。

## 6. 坑（按严重度）

1. **「唯一实例」只在 everything 口径成立**：同层 2664 ndfbin 中 TFS 277（components 5 + cutscene 271）、UISymbol 221、StyleChange 601。先用 §0/§3 的口径再引用「全库只有 1 张」。
2. **单字段**：只有 `Commands`（prop 415；EXE 仅 offset 0xc 一个字段）。写在别处的字段都无效/违约。
3. **值类型**：ObjectReference → 命令对象；不是 TTextStyle/贴图/字符串/TRAN。schema_reference 的 `MapList` 不告诉你 value 类型。
4. **MapList 无序**：运行时是 `TFastHashMap<TEugString<wchar_t>, refptr<TTextFormatScriptCommand>>`；`default` 是否回退、重复键谁生效、缺键时字面显示还是吞掉，全部未知。不要依赖顺序。
5. **键是文本 `#` 后的字样**（无 `#`）；大小写很可能敏感（styleYellow/styleyellow 并存）；改键名要同步改文本。
6. **共享上游**：#18595 入度 3 → 同一张 TFS 服务命令/部署/脚本战区三个 CommandPoint 槽；原地改任一键三槽同变。单槽 clone 链：label→TFS→command/TTStyle→wrapper→manager 字段。
7. **不是单位模块**：T-34 #19914 闭包交集 0；反向闭包 12 个对象也没有 TUnite*。无 `ClassNameForDebug`/`_ShortDatabaseName`、非 top（everything），CLONE_CLASSES/project.json 无本类。
8. **跨包 class idx/pid 不同**（73/415、12/98、0/0）且 TTextStyle schema 不同（cutscene 有 Offset 无 AllowSmallFont）。不能照 everything 的 schema 写 components/cutscene。
9. **跨包量纲不同**：everything 35000/40000、components 1.0/1–2、cutscene 40/26。BB/FontSize 跨包复制会极小/极大/不可见。
10. **components 共享**：TTextStyle 28 个中 16 个多引用（#74 入度 205；#511/#533/#538/#541 被别名共用）；TUIResourceTexture 96/925 多引用（#1126 32）。改共享目标影响全域；先 clone。
11. **components 重复键**（PACT×2、styleGreen×2，两值视觉等价）与大小写别名（styleYellow/styleyellow 等）——不要新增重复键，不要假设运行时选哪条。
12. **cutscene TFS 是 top=True、文件内 0 入边**：不是靠 ObjectReference 挂上的（可能按顶层/注册表消费）；不要因无入边判废弃，也不要以为改一份会全 271 张图变（每图独立拷贝、逐值一致）。
13. **不是 TTextStyle/TParagraphStyle**：无字体/对齐字段；StyleChange 只能→TTextStyle。TTFSCommand_AlternativeUISymbol 等只在 EXE，本层 0 NDF class/实例。
14. **边界**：未启动游戏、未写任何 NDF/.dic；多人/存档/回放/反作弊/语言切换的影响未知。

## 7. EXE / RTTI 证据（只读反汇编）

来源 `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`），pefile + capstone。

- **RTTI**（`archive/shelved/reverse_engineering/re_rtti.txt`）：3375 `TTextFormatScriptCommand`（0x1E3E258）、**3376 `TTextFormatScript`（0x1E3E288）**、3377 `TTFSCommand_StyleChange`、3378 `TTFSCommand_AbstractSymbol`、11575 `TTFSCommand_UISymbol`、11576 `TTFSCommand_AlternativeUISymbol`。
- **类工厂 @0x79bbef–0x79bc1d**：`push 0; push 0x18; push 0x1978058`（类名 `TTextFormatScript`，file 0x15774a8）`; push 0x7a0b80`（ctor）`; push [0x2011cd4]`（base）`; call 0x54f140; mov [0x2024bd8], eax`。
- **构造器 @0x7a0b80**：alloc 0x18 → `call 0x54ec90`（基类）→ `[esi]=0x1977f98`（vtable）→ `[esi+0xc]=0`、`[esi+0x10]=0` → ret。**只有一个 0xc 字节字段**（空 hash map 头）。
- **Commands 字段注册 @0x7a62a0–0x7a62c1**：`mov esi,[0x2024bd8]; push 0xc; push 0; push 0x19780a4`（`Commands`）`; call 0x794280; …; call 0x5658a0`。整个类只注册 1 个字段。注意紧接着 0x7a62d0 是别类（[0x2024ba0]）的字段注册，别读混。
- **属性 traits**（TTFSCommand_StyleChange 档已读）：`re_rtti.txt:3256–3261` = `TPropertyTraits<TFastHashMap<TEugString<wchar_t>, refptr<TTextFormatScriptCommand>>>`；`:3382` = `TPropertyFastAndDumbReadWriteField<…>`；`:3262–3265` / `:3384` 是 `refptr<TTextStyle>`。
- **CommandPoint 模板**（TTFSCommand_UISymbol/StyleChange 档）：UTF-16 `` `+%1#command` + LF + `%2` `` @file `0x15b9b94`→VA `0x19ba794`，xref `0xbc6ea9`。`#command` 与 #18608 的键 command 同名；%1 推测是 Name 文本，%2 未证。
- **DLC2 键不是 EXE 字面量**：全 EXE 搜 `DLC2_NOBODY`、`DLC2_NATO`、`#default`、`styleyellow`（ASCII/UTF-16LE）0 命中（前档）。
- **抽象类**：TTextFormatScriptCommand（factory @0x79bc40，0x10）、TTFSCommand_AbstractSymbol（@0x79ba8f，0x10）、TTFSCommand_AlternativeUISymbol（@0xf8a4ff，0x1c；字段 SymbolFalse@0x10 / SymbolTrue@0x14 / Condition@0x18）只存在 EXE RTTI/工厂。

## 8. 已查资料 / 社区

- **Steam 指南全文（本轮 2026-12-22 再次抓取成功，HTTP 200）**：Vaakalintu《Text Format Script: How I Learned to Stop Wargaming and Love the Tag…》，原文 <https://steamcommunity.com/sharedfiles/filedetails/?id=355698402>，镜像 <https://steamsolo.com/guide/text-format-script-how-i-learned-to-stop-wargaming-and-love-the-tag-everything-you-need-flags-colours-symbols-and-more-wargame-red-dragon/>。要点：`TextFormatting needs brackets — #YourTextFormatScriptCodeHere{YourTextHere}`；闭括号可省（"Everything After This Bracket Is Parsed As Part Of The Text Format Script Code"）；颜色/样式可堆叠 `#blue{VIVE#style1{LA#red{FRANCE`；`#` 用反斜杠转义 `\#`；有 `#styleyellow{…}`、`#style1{…}`、`#default{…}`、`#stylePACT{…}` 等；`#default/#coloredtext1/#coloredtext2/#conquestincometext/#smallertitle` 标注 "Ingame flare markers only"；`#PACT/#OTAN/#YUGVAK/#FINPOL/#NLGR/#TCH/#RFA/#styleGreen/#pricetext/#Mecanized/#reco1–3/#command/#star` 等与 components 5 张表的 140 个键名逐字对应。指南为 2014–2021 年资料，不能直接证明本库的具体键都启用，但键名/拼写一致性极强。
- **仓库内**：`docs/modules/03-visual.md`、`docs/modules/00-overview.md` 无 TFS/TTFSCommand 命中；`docs/modules/DEEP_COVERAGE.md:364` 当时列 batch44 researching；`docs/NDF_DATA_GRAMMAR.md`（MapList/WideString/ObjectReference）；`docs/UNIT_SCHEMA.md:519`；`docs/modules/deep/TStrategicMapEventPopupDescriptor.md` 的 `#styleGreen{…}` 统计（12 条）。
- **archive/research**：WGRD-Mod-Toolkit 的 `parameters/{visuals,text-settings,interface}.md` 读查无 TFS 字段说明；`rd_mod-src/development/docs/DATA_MODEL.md:284` 的 TTextStyle/TParagraphStyle 旧口径；未找到 TFS 专门文档。
- **既有深档**（交叉核对、未改）：[TTFSCommand_UISymbol.md](TTFSCommand_UISymbol.md)（batch25）、[TTFSCommand_StyleChange.md](TTFSCommand_StyleChange.md)（batch30）、[TRuseChronoLabelDescriptor.md](TRuseChronoLabelDescriptor.md)（batch26）、[TGfxDescriptorRuseChrono.md](TGfxDescriptorRuseChrono.md)、[TTextStyle.md](TTextStyle.md)（batch19）、[TLabelTransformationComposition.md](TLabelTransformationComposition.md)（#18604 属参照系链，非本类）。
- **Web search 2026-12-22**：`"TTextFormatScript"`、`"TTFSCommand_UISymbol"`、`Wargame Red Dragon Text Format Script hashtag styleGreen`、`Wargame Red Dragon #command #styleYellow`——除 Steam 指南/SteamSolo 镜像/Steam 论坛转发外无字段级页面。
- 口径提醒：本类没有 `0x09+0xAAAAAAAA` 字段；`Commands` 的 ObjectReference 读法不受 DEEP_ERRATA E-001/E-004 影响（E-004 只对 `GetFromContext_*`/`IntrinsicCall_*` 的 import 字段）。

## 9. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行；子 Agent 未启动游戏）

| id | 做什么 | 判读 |
|---|---|---|
| **T-TFS-01** | clone #18608→g_tfs；clone #18615→g_icon，clone #18622→g_tex 改 FileName 为显眼图（保留 mask 81920、2:1 比例）；g_icon.Texture=@g_tex；g_tfs.Commands['command']=@g_icon；clone #18595→g_cp（TFSName=@g_tfs）；clone #115041→g_w（RuseChronoLabelDescriptor=@g_cp）；#115036.CommandPointFeedbackDescriptor=@g_w。进部署/指挥/脚本战区看 CommandPoint 的 `#command` 图标。 | 只脚本战区换图 → key=command 走 #18608.Commands→UISymbol→Texture，clone 链有效；全不变/三槽全变 → 逐一排查键选择/clone/缓存。 |
| **T-TFS-02** | （需可写 components + us .dic 的测试通道）clone components TFS #578→g_tfs；clone TTS #533→g_ts 改洋红 + AllowSmallFont；clone #579→g_sc，Style=@g_ts；在 g_tfs.Commands 追加 `styleMagenta`→@g_sc；clone #577→g_sg（TextFormatScript=@g_tfs）并把它接到 #635.MainStyleGuides[2]；把 us interface_outgame.dic 的一条可见文案改成 `#styleMagenta{TEST}`，启动 Outgame。 | 该文案变洋红 → 键即 `#` 后的词、新键可解析、style guide 的 TextFormatScript 是活动表；无变化/显示字面 → 查大小写/缓存/是否需同时换另 4 表。 |
| **T-TFS-03** | 重复键优先级：components TFS #391 两条 styleGreen（#2→#402、#66→#466，都→TTS #511 绿）。测试副本只把 #466.Style 改→TTS #74（白），#402 留绿；看含 `#styleGreen{AAA}` 的 UI 文本是绿还是白；再做反向（改 #402）。同法可用 #90 的两条 PACT 改 Texture。 | 绿 → 首条/前项被用；白 → 后项覆盖或后写胜；记录只限副本。 |
| **T-TFS-04** | （大小写敏感）components #391 的 styleYellow→#467 与 styleyellow→#478 都最终落 TTS #533。把 #478 改→洋红 clone TTS，#467 留黄；本地化文本放同一段 `#styleYellow{A}` + `#styleyellow{B}`；看是否一黄一洋红。 | 一黄一洋红 → 大小写敏感（别名）；都变 → 不敏感/归一化；都不变 → 该表未生效。 |
| **T-TFS-05** | （default 语义/缺键）clone components TFS #578→g_tfs，做 A 删 default；B 改 default→不同 TTS；把 #577.TextFormatScript 暂指 g_tfs；观察 ① 无 # 的普通文案 ② 含 `#default{XYZ}` ③ 含未注册 `#nosuch{XYZ}` 的文案。 | ①随 default 改变 → 默认回退；仅②生效 → default 只是字面量键；③的字面/吞掉/回退显示决定缺键行为。 |
| **T-TFS-06** | （cutscene TFS）取一张 map 的 cutscenevideos.ndfbin 副本；clone TTS #3（default 40 号白）→洋红、#4（invisible 26 号）→绿；分别让 default/invisible 的 StyleChange.Style 指 clone；进该地图过场（开/关字幕）看字幕颜色是否变。 | 字幕按两色变化 → 该顶层 TFS 是字幕格式表且 default/invisible 被消费；完全无变化 → 可能另作它用/死数据，查顶层 TFS 注册。 |
| **T-TFS-07** | （两套表分流）A：只改 components TFS 90 的 command UISymbol #187 的 Texture 为显眼图；进游戏看教程 `#command symbol` 与 HUD `#conquestincometext{[+%1]}#command` 是否换图，同时看 3D CommandPoint（#18615，com_unit_big.png）是否不变；B：反过来只改 #18615.Texture。 | A 改教程/HUD 不改 3D → 分流（本地化 UI 走 components、3D 标签走 everything）；都变 → 有跨表回退/同解析器，需重判。 |

## 10. 未知 / open questions（精简，完整见 JSON）

1. `#代码{文本}` 的精确语法/边界：闭括号省略、嵌套/堆叠深度、换行、允许字符集、反斜杠转义的作用域；未在引擎实测（指南 2014–2021 只能作旁证）。
2. 哪个 UI 文本用哪张 TFS？5 张 components 表（cockpit 97/51 键、desk 86/21/18 键）如何按屏幕/分辨率/语言/UI 层级选择；为什么有两套 cockpit、三套 desk？
3. everything 的 `default` / `DLC2_NOBODY` / 4 个 `DLC2_*` 如何被选中：文本里可写的 `#DLC2_NATO{}`，还是引擎按 DLC2/阵营/OPFOR 自动选槽？EXE 只硬编码 `#command`。
4. 重复键的运行时规则；`default` 是否 fallback；大小写是否敏感；缺键会字面显示、吞掉还是回退。
5. cutscene 的 271 张 local TFS 由谁消费、如何找到（按 class 的 top-level 注册表？字幕管理器？）；`invisible` 何时生效；为何逐 map 复制相同数据。
6. `TTFSCommand_AlternativeUISymbol`（SymbolFalse/SymbolTrue/Condition，0 实例）原本用途；RTTI 的 `TTextModifier_*` 与 TFS 的关系。
7. 跨包编辑工具缺口：components/cutscenevideos 的类不在 everything schema，无写回通道；`Commands` 的 MapList 表示/重复键支持未知。
8. components 的 UISymbol 数随补丁层变（216–221）而 TFS 数与键总数不变的原因；只完整枚举了 131544 层的键。
9. 多语言 .dic、其它 depot/未来补丁是否另有不同 TFS；只扫 us。
10. 运行时缓存/重启需求、多人同步/回放/存档/反作弊影响；本轮未启动游戏、未写任何 NDF/.dic。
11. UseTextColor 的着色算法、BB 的单位与真实像素换算（相邻类深档），本轮只确证量纲随上下文变。

## 11. 复现（只读）

- 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）；`data/orig/_ndfL_131544.orig`（及另 10 层 `_ndfL_*`、`NDF_Win_131544.orig`）；`data/orig/WarGame3.exe.orig`；`data/reports/schema_reference.json`；`data/schema/unit_schema/class_schema_all.json`。
- 本轮 `%TEMP%` 只读脚本：`tfs_analyze.py`（类/对象/7 键）、`tfs_graph.py`（入边/闭包/T-34 交集）、`tfs_scanndf.py`/`tfs_layer_counts.py`（2664 ndfbin × 11 层）、`tfs_components.py`/`tfs_components_refs.py`/`tfs_compstats.py`（components 5 表/入边/共享/重复）、`tfs_cutscene.py`/`tfs_cutscene_consistency.py`（271 切场景签名）、`tfs_hashtags.py`/`tfs_hashtag_evidence.py`（us .dic 命中）、`tfs_dis.py`/`tfs_dis2.py`（EXE 工厂/ctor/字段注册）、`tfs_fill.py`（写回 JSON 的 components keys）。
- 命令示例（工作目录 = 仓库根）：

```powershell
$py = "C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
& $py core\ndf_explore.py props TTextFormatScript          # 1 属性 Commands (415)
& $py core\ndf_explore.py class-objs TTextFormatScript --limit 10   # #18608
& $py core\ndf_explore.py object 18608 --depth 3          # Commands 7 对
```

- 其它：`archive/shelved/reverse_engineering/re_rtti.txt:3375–3378, 11575–11576, 3256–3265, 3382–3384`；`docs/modules/deep/` 下相关深档（见 §8）；本轮只写了 `data/modules/deep/TTextFormatScript.json` 与 `docs/modules/deep/TTextFormatScript.md`，未改其它文件、未启动游戏、未改 NDF。

*结构/计数/取值/引用/跨包分布/EXE 事实为确定；`#tag` 的运行时替换、选表、边界与缺键/重复键行为属推断，待统一测试通道（§9）。*
