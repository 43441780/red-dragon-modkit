# TGfxDescriptor · 图形描述符（3D 反馈标签基类）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-gfxdescriptor` · 状态 **needs_test** · 置信度 **推测**
> （类结构、25 个实例、2 个数据字段、全部入边/出边/共享/可达性均为本轮从 `data/ndf/everything.ndfbin` 只读重算 = 确定；运行时语义按 RTTI、EXE 字符串与命名推断，见 §9）
> 机器可读版：[`data/modules/deep/TGfxDescriptor.json`](../../../data/modules/deep/TGfxDescriptor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 条 ObjectReference）+ `data/reports/schema_reference.json` + 只读 RTTI/EXE。未启动游戏、未改 NDF。

## 0. 一句话

**`TGfxDescriptor` 不是网格/LOD 描述符，而是 3D 世界内 GFx 反馈标签描述符族的通用节点/基类**：25 个实例里，**24 个**（#113509…#113579）的 `SousElements` 只有一个子项 `'info_panel' → TGfxDescriptorInfoPanelEtiquette3D`（24 个配色/可见层各异的 3D 信息面板），每个被一个顶层 `TGfxBuilder.GfxDescriptor` 指向（builder 自身 0 入边、无名字）；**另 1 个** #113507 只有短名 `GfxFeedbackPrincipal_Batiment`，挂在 `UnitBarycentre #114238` 的 `ApparenceModel #114241.GfxDescriptor` 上。**T-34 与全部普通地面单位不用它**，本类也不指向任何 `TResourceMultiMaterialMesh` / 动画 / DepictionTemplate。

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | 3D GFx 反馈标签的通用描述符节点（RTTI：`TGfxInstanceRegistrationHelper<…, TGfxInstanceDirectRender, TGfxDescriptor>` 的第三参数）；NDF 只有 `SousElements` + `_ShortDatabaseName` |
| 谁引用它 | `TGfxBuilder.GfxDescriptor` 24 条 + `TApparenceModelModuleDescriptor.GfxDescriptor` 1 条（#114241 → #113507）；合计 **25 条 / 25 个源**，1:1、无共享 |
| 它引用谁 | `SousElements` → `TGfxDescriptorInfoPanelEtiquette3D` **24 条 / 24 个不同目标**；没有别的 ObjectReference |
| 25 实例怎么分 | 1 个命名根 **#113507** + 24 个 builder 描述符（#113509,#113513,#113516,…，#113579），另 24 个 builder（#113508,#113512,…，#113578）各指一个 |
| 共享 | **本类 0 共享**（入度均 1）；共享在下一层：`TNewObjectiveManager #113511`（24 个 panel）、`TGFxInstanceDirectRenderHandler #18548`（全库 47 条入边）、`Layer` = TRAN[50] |
| 单位可达 | 仅 `UnitBarycentre #114238` 的 7 对象 BFS（本类 1）；2,204 个 `TUniteAuSolDescriptor`、2,641 个 `TUniteDescriptor` 的 BFS 均 **0** |
| T-34 | **不用**：`Unit_T34_85M #19914` 的 295 个可达对象里本类 / `TGfxBuilder` / InfoPanel 均 0 |
| 最大坑 | 不是 MeshDescriptor；24 个 builder 无名字、无入边、无选择键；24 个 panel 有 3 对逐字段相同（21 种配置）；`SousElements` 键全库只得 `info_panel` 一个；下游 shared 改前必 clone |

## 1. 对象图里的位置

```text
UnitBarycentre #114238   (TUniteDescriptorBarycentre; ClassNameForDebug='UnitBarycentre'; _ShortDatabaseName='Descriptor_Unit_UnitBarycentre'; top=True; 入度 0)
 ├─ Modules[0] Flags             → TFlagsModuleDescriptor #114239       {InitialFlagSet=[97]}  (97 仅此单位用)
 ├─ Modules[1] Position          → TPositionModuleDescriptor #114240    {GfxDescriptorPorteur=#18535}
 ├─ Modules[2] ApparenceModel    → TApparenceModelModuleDescriptor #114241 {ControllerName='MainApparenceController', GfxDescriptor=#113507}
 │     └─ GfxDescriptor → TGfxDescriptor #113507 {_ShortDatabaseName='GfxFeedbackPrincipal_Batiment'}   ← 无 SousElements
 ├─ Modules[3] MouvementHandler  → TMouvementHandler_BarycentreModuleDescriptor #114242
 └─ GfxDescriptorPorteur → #18535 TGfxDescriptorPorteur {_ShortDatabaseName='GfxPorteurBatiment', PlaqueSurLeSol=True, CreeSoundSlot=True}
     （#114238 BFS 共 7 个对象：114238,114239,114240,114241,114242,113507,18535）
```

```text
24 组 builder（顶层根，全部 top=True、0 入边、无名字）：
TGfxBuilder #113508 ──GfxDescriptor──▶ TGfxDescriptor #113509 ──SousElements{'info_panel'}──▶ TGfxDescriptorInfoPanelEtiquette3D #113510
TGfxBuilder #113512 ──GfxDescriptor──▶ TGfxDescriptor #113513 ──SousElements{'info_panel'}──▶ TGfxDescriptorInfoPanelEtiquette3D #113514
TGfxBuilder #113515 ──▶ #113516 ──▶ #113517   …   TGfxBuilder #113578 ──▶ #113579 ──▶ #113580
（#113511 是 24 个 panel 共用的 TNewObjectiveManager，只是在 id 上夹在第一段里，不是这一组的成员）
```

- 24 组的 id 排法：在 #113508 之后基本是 **builder / descriptor / panel 三个一段**；第一段是 113508/113509/113510，第二段 113512/113513/113514（中间让出 113511 给共享的 `TNewObjectiveManager`），第三段 113515/113516/113517……最后一段 113578/113579/113580。
- `#113507` 是 25 个实例里**唯一 top=True** 的；24 个 builder 描述符 top=False，它们的父 `TGfxBuilder` 全是 top=True。
- 本类没有 `ClassNameForDebug`；`_ShortDatabaseName` 只有 #113507 一个。按名字搜 24 个 builder 描述符是搜不到的，只能按 id 或顺着 builder 找。

## 2. 全库数据画像

### 2.1 类声明与 25 个实例

`data/reports/schema_reference.json` 的 `TGfxDescriptor`：`objects=25`，2 个 prop 与本轮从 `data/ndf/everything.ndfbin` 重算逐条一致。类索引 **248**；NDF 属性 id **1452** `_ShortDatabaseName`（TableString）、**1454** `SousElements`（MapList）；1453 是 `TGfxBuilder.GfxDescriptor`。25 个实例都没有 `ClassNameForDebug`。

| 属性 | 类型（schema_reference） | 填充 | 分布 / 典型值 |
|---|---|---:|---|
| `SousElements` | `MapList` | 24/25（96%） | 24 条全部长度 1、键 = `info_panel`、值 → 24 个不同 `TGfxDescriptorInfoPanelEtiquette3D` |
| `_ShortDatabaseName` | `TableString` | 1/25（4%） | 仅 #113507 = `GfxFeedbackPrincipal_Batiment` |

- 实例属性数：**1 个字段 ×25**（没有对象同时拥有两个字段）。
- 25 个 id：`113507` 单独 + `113509,113513,113516,113519,113522,113525,113528,113531,113534,113537,113540,113543,113546,113549,113552,113555,113558,113561,113564,113567,113570,113573,113576,113579`（113513 起每 +3，共 24 个）。
- `top=True` 只有 #113507。24 个 builder 描述符 top=False；24 个 `TGfxBuilder` 全部 top=True。
- 注意：本轮核对 `n.properties` 的 1996 个 `(class, prop)` 对 = 所有实例实际用到的 1996 对（declared-but-unused=0、used-but-undeclared=0）——这份 NDF 的 PROP 表是 **used-only** 的；因此 schema_reference 的 2 个属性就是本 NDF 能看到的全部字段（`InvisibleAtStart` 不在其中，见 §3.3）。
- 同理，全库 126,019 个对象的所有 ObjectReference（递归 List/MapList/Map，仅 value；含 `T_MAP` 的 2 个 key 时为 385,765）中，指向本类的只有下面 §5 的 25 条。

### 2.2 24 组 builder → descriptor → panel

| 组 | TGfxBuilder | TGfxDescriptor | SousElements 值（panel） |
|---:|---:|---:|---:|
| 0 | 113508 | 113509 | 113510 |
| 1 | 113512 | 113513 | 113514 |
| 2 | 113515 | 113516 | 113517 |
| … | …（每段 +3） | … | … |
| 23 | 113578 | 113579 | 113580 |

- `TGfxBuilder` 全库 **24 个**，每个只有 1 个属性 `GfxDescriptor`（24/24 填），24 个值互不相同、正好覆盖除 #113507 外的 24 个本类实例。
- 24 个 builder **自身 0 条入边**（全库递归扫过，没有任何指针指向它们）；也没有 name/debug 名。只有 `top=True` 表明它们是顶层根。
- 24 个 panel 中有 `LineColor` 的是前 8 个（#113510…#113532），其余 16 个没有（`8 字段` vs `9 字段`）。

### 2.3 入边 / 可达性 / 祖先

| 事实 | 数字 |
|---|---:|
| 全库 ObjectReference 边（递归 List/MapList/Map，值） | 385,763（含 T_MAP 键 385,765） |
| **指向本类的入边** | **25 条 / 25 个源 / 25 个目标**（入度均 1） |
| — `TGfxBuilder.GfxDescriptor` | 24 条 / 24 个 builder；builder 的 1 个属性 100% 指向本类 |
| — `TApparenceModelModuleDescriptor.GfxDescriptor` | 1 条（#114241 → #113507） |
| 其它类/字段的入边 | **0** |
| 本类出边 | **24**（全部 `SousElements` → InfoPanel） |
| 反图祖先 | #113507：2 个（#114241 → #114238）；24 个 builder 描述符：各 1 个（自己的 builder）；24 个 builder：0 祖先 |
| 单位级可达 | 只有 `TUniteDescriptorBarycentre #114238`（1 个 unit 根）→ BFS 7 个对象，含本类 1（#113507） |
| 普通地面/单位 | 2,204 个 `TUniteAuSolDescriptor` 根 BFS 93,866 对象 → 本类 0；2,641 个 `TUniteDescriptor` 根 BFS 9,977 → 0 |
| T-34 | #19914 BFS 295 个对象 → 本类 0（`TGfxBuilder`、`TGfxDescriptorInfoPanelEtiquette3D` 也 0） |

- 反向祖先极短：#113507 只有一条父链 `#114238 → Modules[2].ApparenceModel #114241 → GfxDescriptor #113507`；`#114238` 没有入边（top 根）。
- 本类没有「多个单位共用同一 GfxDescriptor」的情况——每个实例恰好 1 条入边。

## 3. 两个声明属性 + 一个引擎侧属性

### 3.1 `SousElements`（MapList，24/25）

**含义**：字符串 → 子描述符 的**有序映射表**。RTTI 明确：`TPropertyFastAndDumbReadWriteField<TVectorStringMap<TEugString, refptr<TGfxDescriptor>>>`（re_rtti L5675）——即 `TVectorStringMap<string, refptr<TGfxDescriptor>>`；`NDF_DATA_GRAMMAR.md` 的 `MapList` 就是 key→value 的成对表。本类用它把「父」（3D 反馈根节点）与按名字命名的子描述符挂起来。它不是 List，不是资源路径，也不指向网格类。

**全量读数（本轮）**：

- 24/25 有值；每条 MapList **长度=1**；**键 24/24 = `info_panel`**（string index **29417**）；
- **值 24/24 = TGfxDescriptorInfoPanelEtiquette3D**，24 个 distinct：`113510,113514,113517,113520,113523,113526,113529,113532,113535,113538,113541,113544,113547,113550,113553,113556,113559,113562,113565,113568,113571,113574,113577,113580`；每个在 `SousElements` 的入度恰 1；
- 没有值指向 `TGfxDescriptor` 自身 → 这 25 个对象里**没有递归子树**；
- 唯一缺值是 **#113507**（`GfxFeedbackPrincipal_Batiment`）——它不是坏数据，见 §4。

**怎么改**：只换子描述符：clone 根 descriptor + 目标 panel，改 clone 的 `SousElements` 值（ObjectReference）；键是引擎按名字找子元素的唯一线索，**全库只有 `info_panel` 这一种**，改键/删键/追加未知键的运行时后果未测（T-GFXD-02）。不要把值错写成 `TDepictionDescriptor` / `TGfxDescriptorAnimation` / `TResourceMultiMaterialMesh` / `TGfxDescriptorModifyLevelBuild`。若只 clone 根而值仍指原 panel，改 panel 会波及原 builder 的那一组（虽然 panel 本身不共享，但你没有拿到独立副本）。

### 3.2 `_ShortDatabaseName`（TableString，1/25）

**含义**：NDF 层的短名 / 数据库名（给人和工具认对象）。**仅 #113507 = `GfxFeedbackPrincipal_Batiment`**（法文 *bâtiment* = 建筑，可读作「建筑主反馈」）；该串在全部 strings/trans 中只出现这 1 次（string index **29416**）。25 个都没有 `ClassNameForDebug`。

**证据倾向「编辑/导出元数据」**：EXE 的运行时属性注册块把 `SousElements` 与 `InvisibleAtStart` 列为 `TGfxDescriptor` 的属性（§3.3），没有 `_ShortDatabaseName`；而 EXE 里 `_ShortDatabaseName` 与 `_Filename`、`_Line`、`_Column` 位于同一个字符串区（file offset 0x154f080 附近）。所以它很可能只是编辑器/导入器的名字，不是引擎字段。但无法单凭静态数据排除按名查找（T-GFXD-05）。

**怎么改**：当作名字/注释读。改它大概率只改显示身份；没有任何字段或对象引用这个字符串（本轮全库扫描），EXE 里也搜不到。给新克隆命名可沿用 `GfxDescriptorXxx` 惯例（如 `GfxDescriptorStunLabel` / `GfxDescriptorDebugLabel` / `GfxDescriptorCriticLabel` / `GfxDescriptorAdjustedArtilleryShotLabel` 等，见 strings 29401–29412），但不要把它当查找键，也不要和 `ClassNameForDebug` 搞混。

### 3.3 `InvisibleAtStart`（引擎属性，非本轮 NDF schema）

- 在 `data/orig/WarGame3.exe.orig` 的类-字段名串表里，**`TGfxDescriptor` 后紧接 `SousElements`（file 0x158f004）和 `InvisibleAtStart`（file 0x158f014）**；属性注册代码在 VA 0x95f810 起的同一函数里分别 `push 0x198fc04`（`SousElements`）与 `push 0x198fc14`（`InvisibleAtStart`）。
- 本轮 NDF 的 PROP 表**没有**这条属性（used-only 表；见 §2.1），25 个实例 **0/25** 设置它。
- 语义只能按名字推断：「启动时不可见」。类型很可能是 `Bool`（RTTI L5652 有 `TProperty<bool, TGfxDescriptor>` 的 trait）。
- 用常规 NDF 编辑器**写不了**它；不要把它当成可改开关。同区 RTTI 还出现 `TProperty<FileName, TGfxDescriptor>`（L5653）与 `TProperty<unsigned short, TGfxDescriptor>`（L5654）两个模板，字段名/用途都不明（见 §9）。

## 4. 下游：24 个 `TGfxDescriptorInfoPanelEtiquette3D` 的配置（摘要）

24 个 panel 是本类 `SousElements['info_panel']` 的全部目标；全库 `TGfxDescriptorInfoPanelEtiquette3D` 共 **25**，第 25 个是 **#18545**（`_ShortDatabaseName='GfxDescriptorFumigeneText3D'`，被 `TBaseUniteConstantes #18529.GfxFumigeneEtiquette` 引用，不经本类）。24 个 panel 的共享配件：`ObjectiveManager` → `#113511 TNewObjectiveManager`（24/24，仅此一个共享对象，全库入度 24 全来自此处）；`GFxInstanceDirectRenderHandler` → `#18548 TGFxInstanceDirectRenderHandler`（24/24，全库 47 条入边来自 25 个 InfoPanel + 13 Path + 4 PathZonePortee + 4 DebugLabel + 1 Texte）；`Layer` = `TRAN[50] MaterialBezierLine_Vision`（25/25 InfoPanel）。

| #descriptor → #panel | VisibilityRange | BackgroundColor (RGBA) | TitleColor / TitleBackground | TextColor | LineColor | 备注 |
|---|---|---|---|---|---|---|
| 113509→113510 | JustAfterShadingScene | (88,63,41,179) | (255,255,117,255) / 同 BG | (255,255,250,255) | 有 | 棕底·黄标题 |
| 113513→113514 | JustAfterShadingScene | (88,63,41,179) | 同上 | 同上 | 有 | **与上一行逐字段相同** |
| 113516→113517 | JustAfterShadingScene | (88,63,41,179) | (196,196,196,255) / 同 BG | (255,255,250,255) | 有 | 棕底·灰标题 |
| 113519→113520 | JustAfterShadingScene | (88,63,41,179) | 同上 | 同上 | 有 | **与上一行相同** |
| 113522→113523 | JustAfterShadingScene | (88,63,41,179) | 白 / (96,96,96,255) | (255,255,250,255) | 有 | 白标题·灰标题底 |
| 113525→113526 | FX_Tir_LanceFlammes_SFX | (88,63,41,179) | 白 / (96,96,96,255) | (255,255,250,255) | 有 | 同上但换层 |
| 113528→113529 | JustAfterShadingScene | (88,63,41,179) | 白 / (96,96,96,255) | (255,255,250,255) | 有 | **与 #113522 相同** |
| 113531→113532 | FX_Tir_LanceFlammes_SFX | (88,63,41,179) | 白 / (96,96,96,255) | 白 (255,255,255,255) | 有 | 同 113525 但文本纯白 |
| 113534→113535 | UI3DLayer_Wargame | 深蓝 (10,10,128,128) | 白 / (96,96,96,255) | 白 | 无 | 四色组·蓝 |
| 113537→113538 | UI3DLayer_Wargame | 浅蓝 (51,133,215,192) | 白 / (96,96,96,255) | 白 | 无 | 四色组·浅蓝 |
| 113540→113541 | UI3DLayer_Wargame | 绿 (50,110,50,192) | 白 / (96,96,96,255) | 白 | 无 | 四色组·绿 |
| 113543→113544 | UI3DLayer_Wargame | 暗红 (128,0,0,128) | 白 / (96,96,96,255) | 白 | 无 | 四色组·红 |
| 113546→113547 | JustAfterShadingScene | 深蓝 | 白 / (96,96,96,255) | 白 | 无 | 四色组·蓝 |
| 113549→113550 | JustAfterShadingScene | 浅蓝 | 白 / 灰96 | 白 | 无 | 四色组·浅蓝 |
| 113552→113553 | JustAfterShadingScene | 绿 | 白 / 灰96 | 白 | 无 | 四色组·绿 |
| 113555→113556 | JustAfterShadingScene | 暗红 | 白 / 灰96 | 白 | 无 | 四色组·红 |
| 113558→113559 | FX_Tir_grenade | 深蓝 | 白 / 灰96 | 白 | 无 | 仅此层这一色 |
| 113561→113562 | FX_Binder_Smoke_Screen | 深蓝 | 白 / 灰96 | 白 | 无 | 四色组·蓝 |
| 113564→113565 | FX_Binder_Smoke_Screen | 浅蓝 | 白 / 灰96 | 白 | 无 | 四色组·浅蓝 |
| 113567→113568 | FX_Binder_Smoke_Screen | 绿 | 白 / 灰96 | 白 | 无 | 四色组·绿 |
| 113570→113571 | FX_Binder_Smoke_Screen | 暗红 | 白 / 灰96 | 白 | 无 | 四色组·红 |
| 113573→113574 | JustAfterShadingScene | 黑 (0,0,0,128) | 白 / 灰96 | 白 | 无 | 黑底·白字 |
| 113576→113577 | JustAfterShadingScene | 黑 | 白 / 灰96 | 绿 (0,255,0,255) | 无 | 黑底·绿字 |
| 113579→113580 | JustAfterShadingScene | 黑 | 白 / 灰96 | 蓝 (0,0,255,255) | 无 | 黑底·蓝字 |

- **分布**（24 个）：`VisibilityRange` = JustAfterShadingScene 13 / UI3DLayer_Wargame 4 / FX_Binder_Smoke_Screen 4 / FX_Tir_LanceFlammes_SFX 2 / FX_Tir_grenade 1；`BackgroundColor` = 棕 8 / 深蓝 4 / 浅蓝 3 / 绿 3 / 红 3 / 黑 3；`TitleColor` = 白 20 / 黄 2 / 灰(196) 2；`TitleBackground` = 灰96 20 / 棕 4；`TextColor` = 白 15 / (255,255,250) 7 / 绿 1 / 蓝 1；`LineColor` 8（仅前 8 个）。
- **3 对完全重复**（逐字段相同，包括 ObjectiveManager/Handler）：#113510≡#113514（descriptor #113509≡#113513）、#113517≡#113520（#113516≡#113519）、#113523≡#113529（#113522≡#113528）→ 24 个 panel 只有 **21 种配置**。
- 颜色大致组成「4 色组」（深蓝/浅蓝/绿/暗红）在 3 个层里各一遍（UI3DLayer_Wargame→JustAfter→FX_Binder_Smoke_Screen），加棕底 8 个、黑底 3 个、grenade 深蓝 1 个。**这些颜色/层/序号对应什么画面状态（我方/盟/敌/中立、选中等）没有任何字段证据**，只能列实验（T-GFXD-09）。

## 5. 引用谁 / 被谁引用（结构图）

```text
TGfxBuilder (24 个顶层根, 0 入边) ──GfxDescriptor: 24 条──┐
                                                          ├─▶ TGfxDescriptor (25) ──SousElements{'info_panel'}: 24 条──▶ TGfxDescriptorInfoPanelEtiquette3D (24 个目标)
TApparenceModelModuleDescriptor #114241 (UnitBarycentre) ──GfxDescriptor: 1 条──┘          ▲
                                                                                    （#113507 无 SousElements）
下游（不计本类出边）：
  InfoPanel #113510…#113580 ──GFxInstanceDirectRenderHandler──▶ #18548 (全库 47 入边)
  InfoPanel ──ObjectiveManager──▶ #113511 TNewObjectiveManager (全库 24 入边)
  InfoPanel ──Layer──▶ TRAN[50] MaterialBezierLine_Vision
```

- 入边：**25 = 24 (TGfxBuilder.GfxDescriptor) + 1 (TApparenceModelModuleDescriptor.GfxDescriptor)**，25 个源、25 个目标，入度均 1。全库没有第三类引用。
- 出边：**24 = 24×SousElements**，全是 `TGfxDescriptorInfoPanelEtiquette3D`。没有到其它类的 ObjectReference 出边。
- 反查：24 个 builder 的 `GfxDescriptor` 就是 `TGfxBuilder` 的唯一属性；`TApparenceModelModuleDescriptor.GfxDescriptor` 47 条 = 46 `TGfxDescriptorModifyLevelBuild` + 1 本类 #113507；与 `Depiction` 严格互斥（2263 = 2216 + 47，0 个同时有）。

## 6. 共享、可达性、T-34

- **本类无共享**：25 个入度均 1；24 个 SousElements 值 24 distinct（每 panel 仅这 1 条入边）。
- **下游共享**（改前必 clone）：
  - `TNewObjectiveManager #113511`：只有 `SceneForCallbacks=TRAN[1] M3D`；入度 **24**，全部来自本组 24 个 panel 的 `ObjectiveManager`。24 个 panel 引用它。
  - `TGFxInstanceDirectRenderHandler #18548`：只有 `Scene=TRAN[1] M3D`；入度 **47** = 25 个 InfoPanel（24 本组 + #18545）+ 13 个 `TGfxDescriptorPath` + 4 个 `TGfxDescriptorPathZonePortee` + 4 个 `TGfxDescriptorDebugLabel` + 1 个 `TGfxDescriptorTexte`。另有 #115099、#115100 两个同类的 handler 未被本组引用。
  - `Layer` TRAN[50] `MaterialBezierLine_Vision`：25 个 InfoPanel 全同；是共享的 TRAN token。
  - `#18545`（`GfxDescriptorFumigeneText3D`）：被 `TBaseUniteConstantes #18529.GfxFumigeneEtiquette` 引用，不入本类。
- **可达性**：UnitBarycentre #114238 → 7 个对象（含 #113507、#18535）；普通单位 0（2,204 `TUniteAuSolDescriptor` → 93,866 对象；2,641 `TUniteDescriptor` → 9,977 对象）。**T-34** #19914 → 295 对象，本类 0、builder 0、InfoPanel 0（T-34 的 ApparenceModel #28611 只走 `Depiction`，根本没有 `GfxDescriptor` 字段）。
- 为什么 24 个 builder 是顶层根却没有入边：从数据看只有 `top=True`；TOPO 集合本身无序。**引擎怎样选/何时用 24 个 builder 未知**（§9）。

## 7. 怎么用 / 怎么改

1. **先确认是不是这个类**：3D HUD/反馈标签族才用 `TGfxDescriptor`；单位模型/LOD 用 `TDepictionDescriptor`（本类没有 `MeshDescriptor` 字段）；步兵动画用 `TGfxDescriptorAnimation`；FOB 建造预览用 `TGfxDescriptorModifyLevelBuild`。这三者的名字都带 GfxDescriptor，但互不引用。
2. **读现有链（唯一命名根）**：`UnitBarycentre #114238 → Modules[2] 'ApparenceModel' #114241 → GfxDescriptor #113507（_ShortDatabaseName='GfxFeedbackPrincipal_Batiment'）`；#113507 没有 `SousElements`。`UnitBarycentre` 有 `ClassNameForDebug='UnitBarycentre'`、`_ShortDatabaseName='Descriptor_Unit_UnitBarycentre'`、top、0 入边；其 `GfxDescriptorPorteur=#18535` 是 `TGfxDescriptorPorteur` 建筑载体。
3. **读 builder 链**：`TGfxBuilder #113508 → #113509 → SousElements['info_panel'] → #113510`；其余按 §2.2 的 id 顺序。`#113511` 是被 24 个 panel 共用的 `TNewObjectiveManager`。
4. **改面板外观**（真正的颜色/层字段在下游 panel，不在本类）：clone `TGfxBuilder`（可选）→ clone 其 `TGfxDescriptor` → clone `SousElements['info_panel']` 的 `TGfxDescriptorInfoPanelEtiquette3D`；改 clone panel 的 `TextColor/BackgroundColor/TitleColor/TitleBackgroundColor/LineColor`（Color32，RGBA 0–255 四元组）、`VisibilityRange`（TRAN）、`Layer`（TRAN[50]）、`ObjectiveManager`（#113511）、`GFxInstanceDirectRenderHandler`（#18548）。要改 #113511/#18548 本身必须先 clone。
5. **换子描述符**：clone 根 descriptor，令其 `SousElements['info_panel']` 指新（克隆的）`TGfxDescriptorInfoPanelEtiquette3D` 或任何 `TGfxDescriptor` 派生类。24/24 的键都叫 `info_panel`（string 29417）——它不是可随意改的备注，按名查找与否未证，先别改名。
6. **挂到别处**：仅两类位置带 `GfxDescriptor`：`TApparenceModelModuleDescriptor.GfxDescriptor`（47/2263；46 个是 TGfxDescriptorModifyLevelBuild）和 `TGfxBuilder.GfxDescriptor`（24/24）。普通单位外观走 `Depiction`，**不要**给它们补 `GfxDescriptor`；也不要把值指向网格/贴图/动画资源类。
7. **名字**：`_ShortDatabaseName` 只在 #113507（`GfxFeedbackPrincipal_Batiment`）；本类 25 个都没有 ClassNameForDebug。要用名字定位只能在 `_ShortDatabaseName` 里搜到这一个；其它 24 个按 id/builder 找。
8. **不要写 `InvisibleAtStart`**：EXE 里引擎有该属性，但本轮 NDF 的 used-only 属性表没有它，25 个实例 0 个设置；常规工具会按 strict schema 拒绝。
9. **克隆白名单**：`core/deep_clone.py` 的 `CLONE_CLASSES` 不含 `TGfxDescriptor`、`TGfxBuilder`、`TGfxDescriptorInfoPanelEtiquette3D`——deep_clone 单位之后这些指针仍指原对象；要独立改只能逐层手工 clone 并重接（`TGfxBuilder` 没有入边，clone 它不会自动挂到引擎的登记里，见 T-GFXD-08）。

## 8. 坑（改前必读）

1. **名字陷阱**：本类不是 `TDepictionDescriptor`、也不是 `TGfxDescriptorAnimation`（309 个 GDC 动画片段）、`TGfxDescriptorModifyLevelBuild`（46 个 FOB LevelBuild）或 `TResourceMultiMaterialMesh`。本类没有网格/材质/动画字段。
2. **25 = 1 + 24**：1 个命名根 #113507 + 24 个 builder 描述符。24 个 builder 的对象**没有名字、0 入边、top=True**；TOPO 是集合、静态数据里没有选择键。不要假设它们按数组顺序一一对应某个画面状态（T-GFXD-09 才可能证实）。
3. **3 对重复**：24 个 panel 只有 21 种配置——#113510≡#113514、#113517≡#113520、#113523≡#113529；不能靠「每种配置唯一」来猜 builder 序号。
4. **键固定**：`SousElements` 的键 24/24 都是 `info_panel`；不要把它当注释/自由命名。改键、删键、多键的后果未测（T-GFXD-02）。
5. **本类自己不共享**，但下游共享：`#113511`（24 个 panel 的 ObjectiveManager）、`#18548`（全库 47 条入边的 handler）、`Layer` TRAN[50]。改 panel 的引用前先 clone 这些对象；本组 panel 之间无共享，但同一 panel 被 1 个 descriptor 指着，root 未 clone 时改 panel 会波及原 builder。
6. **#113507 的 SousElements 缺失不是损坏**：它只是一个命名根（只有一个 `_ShortDatabaseName`）；不要照 24 个 builder 的样子「补」一个 info_panel。它是 `UnitBarycentre` 的建筑主反馈入口，是否在运行期组合 24 个 panel 未知（T-GFXD-11）。
7. **按名字搜不到**：本类 25 个全都没有 `ClassNameForDebug`，只有 1 个 `_ShortDatabaseName`，`ndf_explore.py object <name>` 对 24 个 builder 描述符无效；只能按 id 或由 builder 顺藤摸瓜。
8. **`_ShortDatabaseName` 未必是查找键**：`GfxFeedbackPrincipal_Batiment` 只出现一次、EXE 里也不含该串；不要因为改名有/无效果就臆断机制（T-GFXD-05）。
9. **`InvisibleAtStart` 是本轮 NDF 写不了的属性**；`TProperty<FileName|unsigned short, TGfxDescriptor>` 等 RTTI 模板在本轮也无数据对应；别把它们当已有字段。
10. **不要给 T-34 等普通单位加 `GfxDescriptor`**：它们全都不用它（2,204 + 2,641 根 BFS = 0）；`TApparenceModelModuleDescriptor.GfxDescriptor` 与 `Depiction` 严格互斥。
11. **deep_clone 白名单不含本类族**：`core/deep_clone.py` 的 `CLONE_CLASSES` 只有 12 个类；deep_clone 单位后 `GfxDescriptor`（及整个 24 链）仍指原对象。要改必须 clone `TGfxBuilder`、`TGfxDescriptor`、`TGfxDescriptorInfoPanelEtiquette3D` 并自己重连。
12. **同批有独立档案负责 `TGfxDescriptorInfoPanelEtiquette3D`**：本档只讲 `TGfxDescriptor` 节点；颜色/RGBA/层字段的语义归 panel 档，不要重复推断。
13. **ID 不是连续 3 步**：首段跳 4（113507 后是 113508/113509/113510，再是 113512/…）；不要机械地按 id 等差写循环。

## 9. 未知项 / 需要实验

1. **TGfxBuilder 的运行期取用机制**：24 个 builder 没有名字字段、0 入边、都 top；TOPO 是无序集合。引擎是按类遍历所有 `TGfxBuilder` 根？按对象加载顺序取第 i 个？还是由某个没进数据的配置索引？静态数据不能判断。
2. **24 个 variant 与画面状态/配色/可见层的对应**：只见四色组、棕底组、黑底组和 3 对重复。谁是我方/盟友/敌/中立、谁是选中/悬停/建造/占领、谁用于火焰/手雷/烟幕，都没有字段或文档证据。
3. **`SousElements` 键是否按字符串查找**：全库只有 `info_panel` 一个键；缺键/改键/多键时是否回退或忽略，未知。
4. **#113507 与 24 个 builder 链的关系**：#113507 没有 SousElements 也没有任何字段连到 builder/panel；24 个 builder 也不指向 #113507。是「#113507 为父、builder 提供 info_panel 子项」还是两条独立入口，只能靠 T-GFXD-11。
5. **UnitBarycentre 实际是什么/何时被用**：`TUniteDescriptorBarycentre #114238` 0 入边、top=True、有 `ClassNameForDebug='UnitBarycentre'`，Flags `[97]` 仅它使用；没有 deck/单位引用。是建筑组/城镇重心？选择/占领时由代码按名取它？未证。
6. **`_ShortDatabaseName` 的查找作用**：`GfxFeedbackPrincipal_Batiment` 全库 1 次、EXE 查无此串；倾向只是元数据，但不能排除数据驱动映射之外还有别的查法。
7. **VisibilityRange 的 TRAN 语义**：值 4/64/196/197/198 的 n.trans 名分别为 JustAfterShadingScene / UI3DLayer_Wargame / FX_Tir_LanceFlammes_SFX / FX_Tir_grenade / FX_Binder_Smoke_Screen；同一 TRAN 表被跨域复用（如 Layer=TRAN[50] MaterialBezierLine_Vision），所以名字是否字面语义未验证。
8. **`InvisibleAtStart` 与 RTTI 的另两个属性模板**：`TProperty<bool|FileName|unsigned short, TGfxDescriptor>`（re_rtti L5652–5654）在 NDF 里没有对应字段（只见到 SousElements）；FileName 与 ushort 的名字/用途/是否历史残留未知。
9. **为何是 24 个 builder**：是否对应某个枚举/状态条目数；3 对重复是有意（同配置两种入口）还是占位？
10. **panel 的文字内容与交互**：`TNewObjectiveManager.SceneForCallbacks=TRAN[1] M3D` 怎么被点击/使用（RTTI 有 `TWargame2InGameLabelListenerHelper<TGfxInstanceInfoPanelEtiquette3D, OnButtonClickDown>`）；`info_panel` 显示什么文本来自哪里，均未知（panel 细节归同批 InfoPanel 档案）。
11. **RTTI only 的兄弟**：`TGfxDescriptorBillboard`、`TGfxDescriptorBillboardUI`、`TGfxDescriptorBillboardExtendedParam`、`TGfxDescriptorBoneOperator`、`TGfxDescriptorBoneOperatorBase`、`TGfxDescriptorChassis_Operator` 等只出现在 RTTI，本轮 NDF 375 类里没有它们；是否旧版遗留/另一分支未知。
12. **24 个 builder 描述符不是 top 却由 top 的 builder 引用**：是否是运行期由 builder 组装的匿名对象？数据无法判定。

## 10. 实验规格（status 全为 `not_run`；由 lead 统一测试通道执行）

| id | 做什么 | 预期 / 判定 |
|---|---|---|
| **T-GFXD-01** | 实验 NDF 里把 `UnitBarycentre #114238` 的 `ApparenceModel #114241.GfxDescriptor` 从 #113507 改指克隆的 TGfxDescriptor（clone #113509 及其 panel），或删除该字段；游戏里触发 UnitBarycentre 的建筑反馈。 | 未执行。预期建筑主反馈消失或变克隆面板；完全无变化→这条链不是可见入口或 UnitBarycentre 未被使用。 |
| **T-GFXD-02** | Clone #113508/#113509/#113510 → builder/descriptor/panel；确认 `SousElements['info_panel']` 指向 panel clone；把克隆 descriptor 的键改成 `info_panel_x`（值不变），builder 指克隆 descriptor。 | 未执行。预期 info panel 不再出现（键按字符串查）；无变化→键只是格式/另有查找法。 |
| **T-GFXD-03** | 克隆 #113509/#113510；只把克隆 panel 的 `BackgroundColor` 改 (255,0,255,255)，builder #113508.GfxDescriptor 指克隆 descriptor；进游戏看是否出现洋红 3D 面板。 | 未执行。出现洋红→#113508 的画面由该 panel 的 BackgroundColor 控制并识别它对应状态；无→试别的 builder。 |
| **T-GFXD-04** | 把 #113508.GfxDescriptor 从 #113509 改指 #113537（UI3DLayer_Wargame 浅蓝 panel）或反之；不动其它。 | 未执行。若画面配色/层随指针变→builder 直接按指针取描述符；不变→固定序号/缓存。 |
| **T-GFXD-05** | 把 #113507 的 `_ShortDatabaseName` 改成 `GfxFeedbackPrincipal_Batiment_X`；看建筑主反馈是否仍出现。 | 未执行。预期无变化（名字元数据）；消失/报错→存在按名查找。 |
| **T-GFXD-06** | 克隆 #113509/#113510，把克隆 panel `VisibilityRange` 从 TRAN[4] JustAfterShadingScene 改成 TRAN[64] UI3DLayer_Wargame（另组改 TRAN[196]）；builder 指克隆 descriptor。 | 未执行。预期只在其层可见；若不看层→TRAN 名不是字面语义或该字段不生效。 |
| **T-GFXD-07** | 克隆 #113510 panel 与 #113511（改 SceneForCallbacks）或删除 `ObjectiveManager`；builder 指克隆链，点击/悬停建筑反馈。 | 未执行。行为消失/改变→ObjectiveManager 是交互回调；无变化→另有用途。 |
| **T-GFXD-08** | 复制 #113508 为第 25 个顶层 TGfxBuilder（clone builder+descriptor+panel，并把 clone panel 改醒目颜色）；另一次删掉一个 builder；进游戏看是否多/少一种面板。 | 未执行。有可见变化→引擎枚举 TGfxBuilder 类根；无变化→固定索引/硬编码选择。 |
| **T-GFXD-09** | 普查：给 24 条链的 clone panel 设不同高对比色（或每 4 条一组改色），把 builder 指克隆链；记录哪些 builder 的面板在什么画面状态出现，并核对 3 对重复配置是否分别可见。 | 未执行。预期得到 builder 序号↔状态/配色映射；若只部分出现→部分未接线或仅特定场景。 |
| **T-GFXD-10** | 数据层：尝试往克隆 panel 写 `InvisibleAtStart=True`（本轮 NDF PROP 表无该属性，需绕过常规 schema 的原始写入工具或换版本 NDF/EXE）。 | 未执行。预期常规写入器按 strict schema 拒绝；若某版本接受，观察反馈是否起始不可见。 |
| **T-GFXD-11** | 克隆 #113507 后给它新增 `SousElements = {'info_panel': 克隆的 #113510（改醒目色）}`，接回 #114241.GfxDescriptor（或实验版直接给 #113507 加）；看建筑主反馈是否出现/变色。 | 未执行。出现→命名根与 builder 是「父描述符+info_panel 子项」关系；无变化/报错→两条入口独立。 |

## 11. 来源与检索记录

- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py`：本轮只读重算（126,019 对象 / 375 类 / 385,763 条 ObjectReference[值]（含 T_MAP 键 385,765）；类索引 248；统计脚本在 `%TEMP%`，未入仓库）。
- `data/reports/schema_reference.json` → `TGfxDescriptor`（objects 25；SousElements used 24/25、_ShortDatabaseName used 1/25）、`TGfxBuilder`（24；GfxDescriptor 24/24）、`TGfxDescriptorInfoPanelEtiquette3D`（25；10 属性：BackgroundColor/GFxInstanceDirectRenderHandler/Layer/LineColor/ObjectiveManager/TextColor/TitleBackgroundColor/TitleColor/VisibilityRange/_ShortDatabaseName）。
- `docs/modules/DEEP_PLAN.md` §2（深度档案键；key_fields 覆盖全部声明属性）。
- `docs/modules/03-visual.md` L60–63（旧浅层底稿：GfxDescriptor 47 = 46 TGfxDescriptorModifyLevelBuild + 1 TGfxDescriptor；T-34 直挂 ApparenceModel）、L112–127（TDepictionDescriptor 网格 LOD 链，对比用）。
- `docs/modules/deep/TApparenceModelModuleDescriptor.md` §3.6（L97–105）、§4.1（L129–143）与 `.json`：GfxDescriptor 支路、#113507/#114241/#114238 链、UnitBarycentre BFS 7。
- `docs/modules/deep/TGfxDescriptorModifyLevelBuild.md` §0、§2.3（L115–117）及 `.json`：同字段另一实现类（46 个，LevelBuild）；UnitBarycentre BFS 7 旁证。
- `docs/modules/deep/TGfxDescriptorAnimation.md`：名字相近的另一族（309 个 GDC 动画片段，T-34 0），确认不相关。
- `docs/UNIT_SCHEMA.md` L364（InfoPanel 25/10）、L366（TGfxDescriptor 25/2）、L368（TGfxBuilder 24/1）。
- `docs/NDF_DATA_GRAMMAR.md` §1.3（严格 schema / 无继承 / 稀疏实例）、§1.4（ObjectReference / TableString / TransTableReference）、L231（MapList 键→值）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（3D 浮动标签数据驱动：列表含 `TGfxDescriptorInfoPanelEtiquette3D`(25)、`GfxDescriptorFumigeneText3D`）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（仅 Materials / Texture alpha / Models and LODs / Animation；grep `TGfxDescriptor`、`GfxDescriptor`、`InfoPanel` 0 命中）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L5611（TGfxDescriptor）、L5632（TGfxDescriptorWithGFxInstanceDirectRenderHandler）、L5642（TGfxBuilder）、L5652–5654（TProperty<bool|FileName|unsigned short, TGfxDescriptor>）、L5675（TVectorStringMap<TEugString, refptr<TGfxDescriptor>> 的字段 trait）、L5758（TGFxInstanceDirectRenderHandler）、L5766–5768（InfoPanel 描述符/实例/注册 helper）、L5802（DebugLabel helper）、L5821（Wargame2 InGameLabelListenerHelper）、L5892（RuseChrono helper）、L10588（TNewObjectiveManager）。
- `data/orig/WarGame3.exe.orig`：字符串 @file 0x158ef74（`TGfxBuilder`）、0x158f004（`TGfxDescriptor`→`SousElements`）、0x158f014（`InvisibleAtStart`）、0x15903b0（`TGfxDescriptorInfoPanelEtiquette3D` 后跟其字段）；属性注册代码 @VA 0x95f810 起，`push 0x198fc04`（SousElements）与 `push 0x198fc14`（InvisibleAtStart）；`_ShortDatabaseName` 在 0x154f080（与 `_Filename`/`_Line`/`_Column` 同区）。
- `archive/shelved/bigmek_data/schema/component_audit.json`：TGfxDescriptor 25 / 2 属性（样例 ids 113507,113509,113513,113516），TGfxBuilder 24 / 1 属性；无额外语义。
- `docs/modules/deep/TFlagsModuleDescriptor.md`：`InitialFlagSet=[97]` 仅 `UnitBarycentre #114239` 使用（旁证其特殊单位身份）。
- 社区检索（2026-12-21，web_search）：`TGfxBuilder`、`TGfxDescriptor`、`TGfxDescriptorInfoPanelEtiquette3D`、`GfxFeedbackPrincipal_Batiment`、Wargame Red Dragon info panel、Eugen GfxFeedback —— **无本类字段级社区/官方文档命中**；`archive/research` 内除 DATA_MODEL L285 一行外无其它记载。
- 只读：未运行游戏、未修改 NDF。
