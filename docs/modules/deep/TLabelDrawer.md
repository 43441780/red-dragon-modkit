# TLabelDrawer · 标签绘制器（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/数量/全部取值/入边共享/闭包 + EXE 的 RTTI、类注册、工厂、构造器、字段注册、vtable、城市/山标签 update 的 `[drawer+0x14]` 读取链、析构与 IExecutor 字典 tick 都已只读复算；`ShaderDescriptorTextureColorOverlay` 的运行时消费点未找到，改动效果、克隆对象是否被引擎初始化未实机）
> 作者 `deep-labeldrawer` ｜ 更新 2026-12-22
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`（团队任务板为空，按 lead 消息记）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 字符串 / 16,219 TRAN）＋ `data/reports/schema_reference.json` ＋ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；imagebase `0x400000`）只读静态分析。
> 机器可读版：[`data/modules/deep/TLabelDrawer.json`](../../../data/modules/deep/TLabelDrawer.json)
> **未启动游戏、未改 NDF、未改 EXE。** 复算脚本在 `%TEMP%\tld_work\`；只写了本档案与同名 JSON。
> 全 NDF 补充：复用 `%TEMP%\tlrm_ndf_all` 的 2,664 个解包 `*.ndfbin` 只读扫描，本类共 **47** 个实例（everything #113596 + 46 个 mapconstante 局部实例，见 §2.6）。

---

## 0. 一句话 + 速览

**TLabelDrawer 是旧 TText3D 地图标签系统（城市名 #113594/#113600 + 山名 #113604）共用的全局绘制配置对象**：everything 里唯一实例 **`#113596`**（top=True、无名字），只有 2 个字段——`RenderLayersManager → TLabelRenderLayersManager #113599`、`ShaderDescriptorTextureColorOverlay = TRAN[200] PropulsionOn_Missile_Selector`。它被三个描述符的 `LabelDrawer` 字段共用（**3 条入边**）。两个标签实例的 update 都只经它取 `[drawer+0x14]` 的 RenderLayersManager 才真正绘制；它自己还是 `IExecutor`，持有一份 `TUIDrawerTexturedMaterialDico_Deprecated` 材质字典，回调时以 30 为阈值做字典的计数/重哈希维护。**全 NDF 共 47 个实例**：everything 的 #113596 之外，46 个 `mapconstante.ndfbin` 各有 1 个 top=False 的局部实例（被该图 `TCursorDrawerForStereo.Drawer` 引用，§2.6）。

| 问题 | 结论 |
|---|---|
| 它是什么 | 3D 地图标签（2 套城市 + 1 套山）共用的**绘制配置对象 / RenderLayersManager 桥**；同时是 IExecutor（材质字典 tick） |
| 实例 / 声明属性 | everything **1**（#113596） / **2**（prop id 1475–1476）；全 NDF **47**（+46 个 map 局部，§2.6） |
| 填充 | **2/2 = 100%**（每字段 1/1） |
| 名字 / 顶层 | `ClassNameForDebug` 缺省、`_ShortDatabaseName` 缺省；`top=True`，top 顺序 23992/30258 |
| 谁引用它 | everything **3 条 ObjectReference 入边**：#113594、#113600（`TCityLabelDescriptor`）、#113604（`TMountainLabelDescriptor`），全部来自 `LabelDrawer` 字段；另 46 个 map 实例各被 `TCursorDrawerForStereo.Drawer` 引用 |
| 它引用谁 | **1 条 ObjectReference**：`RenderLayersManager → #113599`；**1 条 TRAN**：`ShaderDescriptorTextureColorOverlay = TRAN[200]` |
| 全对象闭包 | 前向（含自身）**2 对象 / 1 条 OR 边** `{#113596, #113599}`；反向（含自身）4 对象 `{#113594, #113596, #113600, #113604}` |
| 共享 | #113596 被 3 个描述符共用；**#113599 入边 2**：#113596 + #113605（`TUICadreDrawer`，山标签方框）；`TRAN[200]` 全库仅 1 次使用 |
| 单位可达 | **不在** `Unit_T34_85M #19914` 的 295 对象前向闭包（420 条 OR 边）里，交集 0 |
| 引擎怎么用它 | `TCityLabelInstance.update 0xdee630` / `TMountainLabelInstance.update 0xe7f9e0`：`[desc+0x10]→drawer→[drawer+0x14]→RLM`，再以 RLM 为 this 调 `0xe63130` / `0xe63520`。主 vtable[7] `0xe62be0` 把 `this+0xc` 注册进全局执行器表 `[0x20217cc]+0xa4`；IExecutor tick `0xe630b0` → `0xf7efb0(字典, 0x1e)` |
| 最大坑 | 3 个描述符共用本对象；它指向的 #113599 还被山方框 #113605 共用；`ShaderDescriptorTextureColorOverlay` 的消费者**未定位**（不要假设改它一定可见）；clone 是否会被引擎初始化未知；`deep_clone.py` 不支持本类 |

---

## 1. 它做什么 / 不是什么

### 1.1 在 3D 标签系统中的位置

`TLabelDrawer` 属于旧的 `TText3DDescriptorAbstract` / `TDeprecatedLabelInstance` 那条 3D 地图标签线（类名里的 `Deprecated` 是引擎自带的）。

| 角色 | 数据对象 | 说明 |
|---|---|---|
| 风格描述符 | `TCityLabelDescriptor` #113594、#113600；`TMountainLabelDescriptor` #113604 | 9 / 9 / 13 个字段；都有 `LabelDrawer → #113596`（山：pid 1481） |
| 标签管理器 | `TLabelManager` #113595（唯一） | 维护标签数组、排序、驱动 update（见 [TLabelManager.md](TLabelManager.md)） |
| **标签绘制器** | **`TLabelDrawer` #113596（本类，唯一）** | **2 字段；`RenderLayersManager → #113599`；shader = TRAN[200]** |
| 渲染层管理器 | `TLabelRenderLayersManager` #113599（唯一） | 2 字段：`RenderLayerArray=TRAN[201]`、`Camera=TRAN[3]`；入边 2（本类 + TUICadreDrawer） |
| 山方框绘制器 | `TUICadreDrawer` #113605（唯一，top=False） | `CartoucheMaterial=TRAN[203]`、`RenderLayersManager → #113599`；只被 #113604 引用 |
| 标签实例（运行时） | `TCityLabelInstance`（vtable 0x19d2fc8，update 0xdee630）；`TMountainLabelInstance`（vtable 0x19dfbbc，update 0xe7f9e0） | 构造时从描述符取 drawer/manager；走旧的 TText3D 实例基类 |

数据上的引用图：

```text
TCityLabelDescriptor #113594 (top=True, 0 入边)          TCityLabelDescriptor #113600 (top=True, 0 入边)
 ├─ LabelDrawer → TLabelDrawer #113596 ────────────────────────────── 共用（3 入边，含山 #113604）
 │                  ├─ RenderLayersManager → TLabelRenderLayersManager #113599
 │                  │                          ├─ RenderLayerArray = TRAN[201] PropulsionOff_Missile_Selector
 │                  │                          └─ Camera = TRAN[3] DefaultWorld
 │                  └─ ShaderDescriptorTextureColorOverlay = TRAN[200] PropulsionOn_Missile_Selector
 └─ LabelManager → TLabelManager #113595（另 1 个同族共享对象，见其档案）

TMountainLabelDescriptor #113604 (top=True, 0 入边)
 ├─ LabelDrawer → TLabelDrawer #113596
 └─ UICadreDrawer → TUICadreDrawer #113605
                      ├─ RenderLayersManager → #113599   （#113599 的第二引用者 → 改 #113599 也动山方框）
                      └─ CartoucheMaterial = TRAN[203] SFX_Tir_CanonAP_1_Instant_01
```

运行时（EXE 静态）：谁连到谁

```text
TCityLabelInstance.update 0xdee630（vtable[3]）
  [inst+0x70] = desc
  0xdee7a0: eax = [desc+0x10]              → TLabelDrawer #113596
  0xdee7a3: eax = [drawer+0x14]            → TLabelRenderLayersManager #113599   → 存 [ebp-0x18]
  0xdee7b9: ecx = [ebp-0x18] ; call 0xe63130    （this = RLM；算层/变换）
  0xdee7d3: ecx = [[desc+0x10]+0x14] ; call 0xe63520   （this = RLM；0xf7ef20 组绘制数据）
                                   ★ 全程不读 [drawer+0x18]（shader 字段）

TMountainLabelInstance.update 0xe7f9e0
  0xe7fc56: [desc+0x10]→drawer ; 0xe7fc5a: [drawer+0x14]→RLM ; call 0xe63130 / 0xe63520   （同读法）

TLabelDrawer 的第二身份（IExecutor，this+0xc）
  主 vtable[7] 0xe62be0 → [0x20217cc]+0xa4 容器 ← 0x584ed0(this+0xc)；byte [this+0x38]=1
  IExecutor 副 vtable[0] 0xe630b0 → push 0x1e ; this+0x10（→ +0x1c 字典）; call 0xf7efb0
```

### 1.2 不是什么（容易混淆的邻居）

| 对象/类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。`Unit_T34_85M #19914` 的 295 对象闭包 ∩ `#113596/#113599` = 0；没有 unit/module/depiction 引用它。 |
| **`TLabelManager #113595`** | 同族但不同对象：管标签列表、排序、逐标签 update；本类只被 update 当 `LabelDrawer` 读取。两者入边来源同是 3 个描述符。 |
| **`TLabelRenderLayersManager #113599`** | 本类 `RenderLayersManager` 字段所指；真正被 Update 调 `0xe63130/0xe63520` 的 this。它还有第二个引用者 `TUICadreDrawer #113605`。 |
| **`TUICadreDrawer #113605`** | 山标签的方框/牌匾绘制器：`CartoucheMaterial=TRAN[203]`、`RenderLayersManager→#113599`；不是本类。 |
| **`TUIDrawer_Deprecated`** | **native-only 类**（不在 NDF 375 类里），有同名 shader 字段家族 + 同款材质字典成员；本类**不是**它的子类（RTTI 基链是 TBaseClass… + IExecutor）。不要把它当成 NDF 对象。 |
| **`TFeedbackLabelDescriptor`（5）/ `TDebugLabelDescriptor`（4）/ `TRuseChronoLabelDescriptor`（4）** | 另 3D 标签族，**都没有 `LabelDrawer` 字段**，不走本对象（走 TModernWarfareLabelTransformation 等）。 |
| **`TLabelTransformationComposition` / `TLabelTransform*`** | 标签参照系/变换管线，挂在描述符的 `LabelReferentiel` 上；与本类无直接引用。 |
| **`TWargameLabelModuleDescriptor`** | 2,196 个实例、15 个字段；单位 UI 标签模块（单位名/图标/编制），名字带 Label 但无关。 |
| **文本 / 字体 / 颜色 / 淡出** | 在 `TTextStyle` / `TTextTypeface`(TRAN) / `TParagraphStyle` / 描述符的 `FadeTime`/`MaxDistance` 里；本类 2 个字段没有任何文字、颜色、坐标。 |

---

## 2. 数据画像

### 2.1 类声明

- 类索引 **257**（0-based；`TCityLabelDescriptor`=255、`TLabelManager`=256、`TLabelRenderLayersManager`=258、`TMountainLabelDescriptor`=259、`TUICadreDrawer`=260）。**1 个实例**、0 个 `ClassNameForDebug`、0 个 `_ShortDatabaseName`、**1/1 top-level**。
- **2 个声明属性**（按 NDF 声明顺序；schema_reference 按字母序排）：

| # | prop id | 属性 | NDF 类型 | 填充 | 全部值 | native offset |
|---:|---:|---|---|---|---|---|
| 1 | 1475 | `RenderLayersManager` | ObjectReference | 1/1 | → `TLabelRenderLayersManager #113599` | +0x14 |
| 2 | 1476 | `ShaderDescriptorTextureColorOverlay` | TransTableReference | 1/1 | `TRAN[200] PropulsionOn_Missile_Selector` | +0x18 |

- 唯一对象恰好 2 个属性、无缺省、无越界 → 合计 2/2；与 `schema_reference.json` 的 `objects=1`、每属性 `used=1,total=1,fill=1.0` 完全一致（samples：`→ TLabelRenderLayersManager`、`TRAN PropulsionOn_Missile_Selector`）。
- `docs/UNIT_SCHEMA.md` L561 的浅层行 `| TLabelDrawer | 1 | 2 | RenderLayersManager, ShaderDescriptorTextureColorOverlay |` 就是全部 2 个。
- 旧 `docs/modules/03-visual.md`、`00-overview.md` 没有本类条目；`archive/shelved/projects/editor/zh_labels.json` 把类名译成“标签”（不准确，本档用 DEEP 计划的“标签绘制器”）。

### 2.2 everything 唯一实例全值（#113596）

| 字段 | 值 | 备注 |
|---|---|---|
| class / top / props | TLabelDrawer / **top=True** / 2 | `ClassNameForDebug`、`_ShortDatabaseName` 缺省；对象偏移 `0x107b53b` |
| RenderLayersManager | **→ TLabelRenderLayersManager #113599** | 唯一被 update 读取的 NDF 字段 |
| ShaderDescriptorTextureColorOverlay | **TRAN[200] PropulsionOn_Missile_Selector** | 全库仅此 1 次；native 加载成 refptr&lt;TShaderDescriptor&gt; |

对象 id 处于标签数据簇：top 顺序里相邻的是 `113590, 113594, 113595, 113596, 113599, 113600, 113602`（top 索引 23992 / 30258）。没有名字 → 对象页标题只能是类名 + id。

### 2.3 入边 / 出边 / 闭包

**入边恰 3 条**（对 126,019 个对象全部属性值递归扫 `ObjectReference` / `List` / `MapList` / `Map`）：

| 来源 | 类 | 属性 | prop id | 入边位置 |
|---:|---|---|---:|---|
| #113594 | TCityLabelDescriptor | LabelDrawer | 1464 | 直接字段 |
| #113600 | TCityLabelDescriptor | LabelDrawer | 1464 | 直接字段 |
| #113604 | TMountainLabelDescriptor | LabelDrawer | 1481 | 直接字段 |

> 字段名 `LabelDrawer` 只在 `TCityLabelDescriptor`（1464）与 `TMountainLabelDescriptor`（1481）声明；二者所有实例都指向 #113596。没有 List/Map 容器持有它。

**出边**：

- ObjectReference **1 条**：`RenderLayersManager → TLabelRenderLayersManager #113599`（pid 1475；native +0x14）。
- TRAN **1 条**：`ShaderDescriptorTextureColorOverlay → TRAN[200] PropulsionOn_Missile_Selector`（pid 1476；native +0x18）。
- #113599 本身没有 ObjectReference 出边，只有 2 个 TRAN：`RenderLayerArray=TRAN[201] PropulsionOff_Missile_Selector`、`Camera=TRAN[3] DefaultWorld`。

**闭包**：

- 前向（含自身）= **2 对象** `{#113596, #113599}` / **1 条 OR 边** / 3 个 TRAN 字段（200/201/3）。
- 反向（含自身）= **4 对象** `{#113594, #113596, #113600, #113604}` / 3 条 OR 边；三个描述符都 top=True、入边 0。
- **不在 T-34**：`Unit_T34_85M #19914` 前向闭包 = 295 对象 / 420 条 OR 边；与本类 2 对象交集 0。三个描述符入边 0 → 无法从 TWorldInterface 等根对象达到。

### 2.4 共享与 TRAN token

| 对象/值 | 全库使用 | 说明 |
|---|---:|---|
| **#113596** 本身 | **3 条入边** | #113594、#113600（城市）×2 + #113604（山）。改它 = 同时改 2 套城市标签 + 山标签 |
| **#113599**（本类的 RLM） | **2 条入边** | #113596 + **#113605 TUICadreDrawer**（山标签方框）。改它的 RenderLayerArray/Camera 会连山方框一起动 |
| `TRAN[200] PropulsionOn_Missile_Selector` | **1 次** | 唯一用法 = 本对象 ShaderDescriptorTextureColorOverlay |
| `TRAN[201] PropulsionOff_Missile_Selector` | 1 次 | #113599.RenderLayerArray |
| `TRAN[3] DefaultWorld` | **114 次** | 全是 `Camera` 字段（24 个类），没有第二种 Camera token |
| `TRAN[199] TIR_Missile` | 1 次 | #113594.TextTypeface |
| `TRAN[202] FX_Tir_bombe` | 2 次 | #113600 / #113604.TextTypeface |
| `TRAN[203] SFX_Tir_CanonAP_1_Instant_01` | 1 次 | #113605.CartoucheMaterial |

**同名字段仅在这些类**：`RenderLayersManager` → TLabelDrawer(1475) 与 TUICadreDrawer(1494)；`ShaderDescriptorTextureColorOverlay` → 仅 TLabelDrawer；`LabelDrawer` → TCityLabelDescriptor(1464) 与 TMountainLabelDescriptor(1481)。同名的 `RenderLayersManager` 是不同类上的两个字段，它们恰好都指向同一个共享对象 #113599。

**改前提醒**：#113596 与 #113599 都是共享对象；要只让一套标签变，必须先 clone 并重指（见 §5 / §7）；`core/deep_clone.py` 的 CLONE_CLASSES 不含这两个类，要用 `core/ndf_build.py` 的 `clone_object` 或 lead 的通用 clone。

### 2.5 近亲对比（只列与本类相关的）

| 类 | 实例 | 字段数 | 有 LabelDrawer? | 备注 |
|---|---:|---:|---|---|
| **TLabelDrawer** | 1 | 2 | —（本类） | RenderLayersManager→#113599；ShaderDescriptorTextureColorOverlay=TRAN[200] |
| TLabelManager | 1 | 3 | 否（同为 3 描述符引用） | 排序/列表/update 调度 |
| TLabelRenderLayersManager | 1 | 2 | 否 | RenderLayerArray=TRAN[201]、Camera=TRAN[3]；入边 2 |
| TUICadreDrawer | 1 | 2 | 否 | CartoucheMaterial=TRAN[203]、RenderLayersManager→#113599 |
| TCityLabelDescriptor | 2 | 9 | 是（→#113596） | #113594/#113600 |
| TMountainLabelDescriptor | 1 | 13 | 是（→#113596） | #113604；另有 UICadreDrawer→#113605 |
| TFeedbackLabelDescriptor | 5 | 11 | 否 | 现代变换 TModernWarfareLabelTransformation |
| TDebugLabelDescriptor | 4 | 10 | 否 | top=False |
| TRuseChronoLabelDescriptor | 4 | 12 | 否 | 计时标签 |
| TWargameLabelModuleDescriptor | 2,196 | 15 | 否 | 单位 UI 标签模块，无关 |
| TUIDrawer_Deprecated | native-only | 字段见 §4.6 | — | 有同名 shader 字段家族；不在 NDF 375 类 |
| TCursorDrawerForStereo（map 局部） | 46 | 9 | 否 | 每图 top=True（#60/#61）；`Drawer` 指本图 TLabelDrawer；map 链见 §2.6 |

### 2.6 全 NDF 实例分布（2,664 个解包 NDF；mapconstante 局部实例）

复用同批 TLabelRenderLayersManager agent 解包的 `%TEMP%\tlrm_ndf_all`（`data/orig/NDF_Win_131544.orig` 的 2,664 个 `*.ndfbin`，含 everything、scene、gamefx、userinterface、vfx_bank、46 个 mapconstante）做只读扫描：

| 文件组 | 本类 class_id（文件局部） | 实例数 | top | 本类 id | RenderLayersManager | ShaderDescriptorTextureColorOverlay | 入边来源 |
|---|---:|---:|---|---:|---|---|---|
| `pc/ndf/patchable/gfx/everything.ndfbin` | 257 | 1 | True | #113596 | → #113599 TLabelRenderLayersManager | TRAN[200] PropulsionOn_Missile_Selector | TCityLabelDescriptor ×2 + TMountainLabelDescriptor ×1（LabelDrawer） |
| `pc/ndf/patchable/map/<41 图>/mapconstante.ndfbin` | 28 | 41 | False | #62 | → #64 TLabelRenderLayersManager | TRAN[15] LevelBuildGeoDatabaseProxy | TCursorDrawerForStereo #61（top=True）.Drawer |
| `pc/ndf/patchable/map/campdyn_*/mapconstante.ndfbin`（5 图） | 27 | 5 | False | #61 | → #63 TLabelRenderLayersManager | TRAN[13] MapWind | TCursorDrawerForStereo #60（top=True）.Drawer |

- 合计 **47 个文件、47 个实例**（47 个文件都还有 1 个本图 TLabelRenderLayersManager）；everything 以外的 46 个全是 **top=False** 的 map 局部实例。
- 全 NDF 入边合计 **49 条**：everything #113596 的 3 条 LabelDrawer + 46 个 map 实例各 1 条 `TCursorDrawerForStereo.Drawer`；没有其它入边。
- 局部 `class_id`（27/28）、`prop id`（campdyn：113/114；普通图：118/119 对应 RenderLayersManager/ShaderDescriptorTextureColorOverlay）、对象 id（61/62）、RLM id（63/64）与 TRAN 下标都是各文件局部的，**不能跨文件互指**；本档案 §2–§5 的 everything 数字（#113596/#113599、1475/1476、TRAN[200]）也只在 everything 内有效。
- **map 链示例**（campdyn_2nd_korean_war）：`TCursorDrawerForStereo #60`（top=True）：`Drawer→ #61 TLabelDrawer`、`Transformation→#62`、`WorldFloor→#23`、`InputLayer=11`、`Color=(220,220,220,255)`、`ZBiasIfVertical=2500.0`、`ZBiasCosAngleLimit=0.25`、`DoNotAllowCursorToBeNearerThan=12`、`DoNotAllowCursorToBeNearerThanMultiplier=1.3`；RLM #63 = {RenderLayerArray=MapDustColor, Camera=DefaultWorld}。41 个普通图是 `#61→#62→#63(#64)` 的同型链，`InputLayer=13`、`DoNotAllowCursorToBeNearerThan=14`。
- 字段名/结构相同，但值不同：everything 是 `PropulsionOn_Missile_Selector`，map 是 `MapWind` / `LevelBuildGeoDatabaseProxy`；这两组 map token 的语义与消费点同样未证（§7）。

---

## 3. 声明字段逐项（全部 2 个）

> 类型以 NDF/schema 为准；native 偏移来自 EXE 字段注册 0xe65660。“典型值”只列 everything 的唯一实例（全 NDF 的 map 实例见 §2.6）。

### 3.1 `RenderLayersManager`（ObjectReference；pid 1475；1/1；native +0x14）

- **含义**：渲染层管理器引用。字段注册 helper `0xdd2ba0`；native 属性类型是 `TPropertyFastAndDumbReadWriteField<refptr<TLabelRenderLayersManager>>`（vtable `0x19d1770`，名字串 VA `0x19d15c0`）——即 C++ 里的强类型 `refptr<TLabelRenderLayersManager>`。
- **运行时读取（已定位，唯一被 update 读的 NDF 字段）**：
  - `TCityLabelInstance.update 0xdee630`：`0xdee7a0 eax=[eax+0x10]`（LabelDrawer）→ `0xdee7a3 eax=[eax+0x14]`（RLM #113599）→ 存 `[ebp-0x18]`；`0xdee7b3–0xdee7c3` 以它为 this `call 0xe63130`；`0xdee7c8–0xdee7d9` 再次 `[desc+0x10]→[+0x14]` 得 RLM 并 `call 0xe63520`。
  - `TMountainLabelInstance.update 0xe7f9e0`：`0xe7fc56` 取 `[desc+0x10]→drawer`，`0xe7fc5a` 取 `[eax+0x14]`，`0xe7fc5d call 0xe63130`；`0xe7fc72–0xe7fc7b` 再取 RLM `call 0xe63520`。
  - `0xe63130` / `0xe63520` 的 `this` 是 RLM（不是本对象）；`0xe63520` 只是转调 `0xf7ef20`（→ `0xf7edf0`，构造 `TUITriangleBagDicoForText` vtable `0x19dae48` 的绘制数据）。
- **目标 #113599**：everything 唯一的 `TLabelRenderLayersManager`（top=True，class 258；全 NDF 另有 46 个 map 局部 RLM，见 §2.6）；类注册 `0xe61250`（类描述符 `[0x2053ebc]`、工厂 `0xe63a10`、对象 `0x70 B`）；字段 `RenderLayerArray=TRAN[201] PropulsionOff_Missile_Selector`、`Camera=TRAN[3] DefaultWorld`。它的 RTTI 基类是 `TLabelRenderLayersManager → TUIRenderLayersManager_Deprecated → TBaseClass → … → TTextTextureCleanUpListener`。`RenderLayerArray` 是父类 `[0x2058308]` 注册的字段（@0x28，函数 0xf80520）；`Camera` 在 `0xe65700` 注册 @0x6c。
- **典型值**：1/1 → **#113599**。#113599 的入边 2：#113596（本字段）与 #113605 `TUICadreDrawer.RenderLayersManager`（#113605 唯一入边 #113604.UICadreDrawer）。
- **改法/坑**：**共享两跳**——改 `#113596` 会同时影响 2 套城市标签 + 山标签；改 `#113599` 的字段还会动山名方框 `#113605`。要隔离先 clone `#113596→g_drawer`、`#113599→g_rlm` 并重指目标描述符；克隆体是否会被初始化未证（T-LABELDRAWER-01/03）。写 ObjectReference（对象 id / @引用），不要填 TRAN[201]/TRAN[3]。改前备份。

### 3.2 `ShaderDescriptorTextureColorOverlay`（TransTableReference；pid 1476；1/1；native +0x18）

- **含义**：shader 描述符的 TRAN 引用（名字里的 TextureColorOverlay = 贴图颜色叠色用途）。**NDF 类型是 TransTableReference，但 native 属性是 `TPropertyFastAndDumbReadWriteField<refptr<TShaderDescriptor>>`**（helper 0x593150 → vtable `0x1953050`，名字串 VA `0x19dd938`）：加载时把 `TRAN[200]` 解析成 `TShaderDescriptor` 指针；构造器 `0xe63889` 清 0，析构 `0xe5f850` 起按 refptr 引用计数释放。
- **同族线索**：`TUIDrawer_Deprecated`（native-only）在 `0xf80490` 的字段注册有 `MeshMaterialUniform@0x14`、`ShaderDescriptorTexture@0x18`、`ShaderDescriptorTextureColorOverlay@0x1c`、`ShaderDescriptorTextureColorBWMultiply@0x20` 四个 shader 字段（+0x24 就是同款 `TUIDrawerTexturedMaterialDico_Deprecated`、+0x40 RenderLayersManager）。本类的 +0x18 同名，属这个 shader 变体家族；本类可以看成一个缩减版 drawer。
- **运行时读取（未定位！）**：
  - 已确认的只有：构造器清 0、NDF 属性加载写入、**析构** `0xe5f850` 起作为 refptr 递减释放。
  - 两个 update（0xdee630 / 0xe7f9e0）**都只读 [drawer+0x14]**，不读 [drawer+0x18]。
  - 对 `.text` 全量 capstone 扫描（7,343,277 条指令）找“`mov R,[R2+0x10]` 后 200 字节内 `mov R,[同R+0x18]`”的候选 953 处，把标签代码区 `0xdd0000–0xe70000` 的 27 处逐条看过，**均不是** `[desc+0x10]→[drawer+0x18]` 的读取。
  - 所以它可能是由材质字典构建、renderer 或别处消费，也可能是已废弃/只预载的字段；**未实机前不要假设改它马上改变画面**（T-LABELDRAWER-02）。
- **典型值**：1/1 → **TRAN[200] PropulsionOn_Missile_Selector**（全库唯一使用）。同簇 token 199 TIR_Missile（#113594.TextTypeface）、201 PropulsionOff_Missile_Selector（#113599.RenderLayerArray）、202 FX_Tir_bombe（#113600/#113604.TextTypeface）、203 SFX_Tir_CanonAP_1_Instant_01（#113605.CartoucheMaterial）、204 Scene_2D_Interface（5 个 TFeedbackLabelDescriptor.TextTypeface）——这些像 FX 的名字都被标签 UI 类使用，**不能按字面当导弹特效**。
- **改法/坑**：写 TRAN 下标（`200`），不是 `@id`；全库无第二样本。只在小范围/克隆体上试换同簇 token（199/201/202/204），并准备回滚；换错可能解析不到 TShaderDescriptor（加载失败/材质缺失），也可能完全无可见变化。schema_reference 的 meaning 是 auto-partial（overlay 未确认）。

---

## 4. 运行时证据（`WarGame3.exe.orig` 只读静态）

> 本节地址均为 **VA**（imagebase `0x400000`）；由 pefile + capstone 只读反汇编，未运行、未 patch。

### 4.1 RTTI / 类注册 / 构造器 / 字段注册

- **类名字符串** `TLabelDrawer` @ `0x19dd928`（`0xe610a3 push 0x19dd928`）。
- **类注册 `0xe61040`**：`push 0xac/push1/call 0x529250` 分配类描述对象 → `push 0`、`push 0x3c`（**对象 60 B**）、`push 0x19dd928`（类名）、`push 0xe63820`（工厂）、`push [0x2011cd4]`（TBaseClass 类描述符）、`call 0x54f140` → 结果存 **`[0x2053ec0]`**。`0x2053ec0` 的 8 处代码 xref：`0xdd2861`（getter）、`0xe5edb7`、`0xe5f8c0`、`0xe61072/0xe610bb/0xe610d1`（工厂）、`0xe63847`（构造器）、`0xe65663`（字段注册）。
- **工厂/构造器 `0xe63820`**：`call 0x556f90` 分配 0x3c → `call 0x54ec90`（基类构造）→ `lea ecx,[edi+0xc]; call 0x5821e0`（IExecutor 子对象构造）→ `[edi]=0x19dd8d8`（主 vtable）、`[edi+0xc]=0x19dd904`（IExecutor 副 vtable）→ 清零 +0x14、+0x18 → `lea ecx,[edi+0x1c]; call 0xf7ba00`（`TUIDrawerTexturedMaterialDico_Deprecated` ctor：vtable `0x19ee768`，0x1c 字节）→ `byte [edi+0x38]=0`。
- **字段注册 `0xe65660`**（esi=[0x2053ec0]）：
  - `push 0x14/0/0x19d15c0("RenderLayersManager")/call 0xdd2ba0; push eax; call 0x5658a0` → 属性 vtable `0x19d1770` = `TPropertyFastAndDumbReadWriteField<refptr<TLabelRenderLayersManager>>`
  - `push 0x18/0/0x19dd938("ShaderDescriptorTextureColorOverlay")/call 0x593150; push eax; call 0x5658a0` → 属性 vtable `0x1953050` = `TPropertyFastAndDumbReadWriteField<refptr<TShaderDescriptor>>`
  - 偏移 0x14/0x18 与 NDF 两字段一一对应；**没有第 3 个注册字段**。
- **RTTI**：type descriptor `0x1f23d98`（名字串 `0x1f23da0` `.?AVTLabelDrawer@Eugen@@`）；主 COL `0x1be9310`、副 COL `0x1be9374`（offset 0xc）、CHD `0x1be9324`；**基类 8 项**：`TLabelDrawer → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor → IExecutor`（IExecutor mdisp **0xc**）。**不含 TUIDrawer_Deprecated**。
- **主 vtable `0x19dd8d8`（10 项）**：`[0]0xe5f7f0 [1]0x5690b0 [2]0xdd2860 [3]0x557690 [4]0x55ab50 [5]0x55ac80 [6]0x530b30 [7]0xe62be0 [8]0x55d5d0 [9]0x563b90`。`[2]` = `mov eax,[0x2053ec0]; ret`（类描述符 getter）；`[7]` 是 `0xe62be0` 覆写（见 4.3）。vtable 之后紧跟副 vtable 的 COL `0x1be9374`，**不能把后面的数据当方法**。
- **副 vtable `0x19dd904`（IExecutor 子对象，2 项）**：`[0]0xe630b0`（Tick 入口）、`[1]0xe5f3df`（`sub ecx,0xc; jmp 0xe5f7f0` 的析构 thunk）。

### 4.2 native 偏移 ↔ 2 个字段 ↔ 读取点

| native | 字段 | pid | 注册 helper | 名字串 VA | 运行时读取点 |
|---|---:|---:|---|---|---|
| 0x14 | RenderLayersManager | 1475 | 0xdd2ba0 | 0x19d15c0 | `0xdee7a0` `[desc+0x10]→[drawer+0x14]`；`0xdee7b9/0xdee7d3` 用为 this → `0xe63130` / `0xe63520`；山 `0xe7fc56` 同 |
| 0x18 | ShaderDescriptorTextureColorOverlay | 1476 | 0x593150 | 0x19dd938 | **未定位**；ctor 0xe63889 清零、加载写入、析构 `0xe5f850` refptr 释放 |

隐藏 native 状态（**非 NDF，只在本轮反汇编里看到**）：

- `+0x0c`：IExecutor 子对象 vptr（副 vtable `0x19dd904`；工厂在 `0x5821e0` 后写 `[edi+0xc]=0x19dd904`）。
- `+0x1c`：`TUIDrawerTexturedMaterialDico_Deprecated` 成员（0x1c 字节；vtable `0x19ee768`；ctor `0xf7ba00`，析构 `0xf7bed0`；IExecutor Tick 的 `0xf7efb0` 操作它）。
- `+0x38`：byte“已注册”标记（ctor 清 0；vtable[7] 置 1；析构据此注销）。
- `+0x04/+0x08`：TBaseClass 基类状态（`0x55d190` 置 `[ecx+8]` 位）。

### 4.3 update 如何使用它

1. `TCityLabelInstance` ctor `0xdecba0` 把 descriptor 存 `[inst+0x70]`；`update` = vtable[3] `0xdee630`。
2. `0xdee7a0`: `eax=[inst+0x70]`（desc）→ `eax=[eax+0x10]`（LabelDrawer #113596）→ `0xdee7a3 eax=[eax+0x14]`（RLM #113599）→ `[ebp-0x18]`。
3. `0xdee7b3–0xdee7c3`: `push 1; lea ecx,[ebp-0x60]; push ecx; lea eax,[esi+0xa0]; push eax; mov ecx,[ebp-0x18]; call 0xe63130`（this=RLM）。
4. `0xdee7c8–0xdee7d9`: 再次 `[desc+0x10]→[+0x14]` 得 RLM 为 ecx；`push eax`（上一步返回）→ `lea eax,[ebp-0xe0]; push eax; call 0xe63520`。
5. 山：`TMountainLabelInstance.update 0xe7f9e0`，`0xe7fc56` 取 `[desc+0x10]→drawer`、`0xe7fc5a` 取 `[eax+0x14]→RLM`、`0xe7fc5d call 0xe63130`；`0xe7fc72–0xe7fc7b` 再得 RLM `call 0xe63520`。
6. 全程**没有读 [drawer+0x18]**。`0xe63130` / `0xe63520` 的 `this` 都是 RLM；`0xe63520` 把参数转给 `0xf7ef20` → `0xf7edf0`，返回 `TUITriangleBagDicoForText`（vtable `0x19dae48`）一类绘制数据。

### 4.4 IExecutor：注册 / Tick / 析构

- **注册（主 vtable[7] `0xe62be0`）**：先 `push arg; call 0x55d190`（`or byte [ecx+8],1; ret 4`），再 `mov ecx,[0x20217cc]` → `lea eax,[esi+0xc]`（IExecutor 子对象）→ `lea ecx,[ecx+0xa4]` → `push edx; call 0x584ed0` → `byte [esi+0x38]=1`。这与 TLabelManager 的槽 7（`0xe62c20`，注册进 `[this+0x28]+0x38` 并置 `this+0x30`）同型——都是“把 IExecutor 子对象挂进执行器容器”。
- **Tick（副 vtable[0] `0xe630b0`）**：`push 0x1e; add ecx,0x10; call 0xf7efb0; ret`。进入时 ecx = drawer+0xc（IExecutor），+0x10 → drawer+0x1c（字典）。`0xf7efb0` 是 `TUIDrawerTexturedMaterialDico_Deprecated` 的方法：遍历条目 0x14 字节的表，按 `[entry+0xc]` 与参数 0x1e(30) 比较：<30 则计数 +1；≥30 则拷出并重哈希；末尾销毁临时副本。**推定**为材质字典的访问计数/整理，量纲/频率未证。
- **析构（`0xe5f7f0`）**：若 `byte [esi+0x38]!=0`，从 `[0x20217cc]+0xa4` 用 `0x586790` 注销 `[esi+0xc]`；`call 0xf7bed0` 析构 +0x1c 字典（vtable 0x19ee768）；随后对 `[esi+0x18]`（shader）与 `[esi+0x14]`（RLM）做 refptr 引用计数递减/释放；再走基类析构。→ 证实 +0x18 是 refptr&lt;TShaderDescriptor&gt; 一类引用计数对象。

### 4.5 +0x18 消费点的搜索（未找到）

- 对 `.text` 全量 capstone（skipdata；7,343,277 条指令）搜 `mov R,[R2+0x10]` 后 200 字节内 `mov R,[同R+0x18]`：候选 953 处；限定标签代码区 `0xdd0000–0xe70000` 的 27 处逐条看过，**没有** `[desc+0x10]→[drawer+0x18]` 的读取（27 处多是别类的矩阵/排序/文本结构）。
- 两个 update 只读 `+0x14`；两个 update 函数里没有访问 `+0x18` 的指令。已确认触到 +0x18 的代码只有：构造器清零、字段加载（属性系统）、析构 refptr 释放。
- 因此“ShaderDescriptorTextureColorOverlay 控制什么外观”只能列为 open question，**不许当成已证**。

### 4.6 同族 native 对照：TUIDrawer_Deprecated

- `TUIDrawer_Deprecated`（native-only；class desc `[0x205830c]`、工厂 `0xf7f4c0`、大小 0x44、vtable `0x19ee778`、基类 TBaseClass）在 `0xf80490` 的字段注册：`MeshMaterialUniform@0x14`、`ShaderDescriptorTexture@0x18`、`ShaderDescriptorTextureColorOverlay@0x1c`、`ShaderDescriptorTextureColorBWMultiply@0x20`；+0x24 是 `TUIDrawerTexturedMaterialDico_Deprecated`（0x1c B）、+0x40 是 `RenderLayersManager`。本类 `+0x18` 的字段名正是这个 shader 变体家族之一；本类只有这一个 shader 字段 + RLM + 同款字典，布局是它的缩减版，但 RTTI 基链**没有**它。

---

## 5. 怎么用 / 怎么改（对象页面式）

### 5.1 入口

- **不是 `/unit` 的模块表项**，不在 T-34 #19914 的 295 对象闭包里。按类名 `TLabelDrawer` 或 id **`#113596`** 在全局对象表/对象页查找。
- 对象页只有 2 个直属字段：`RenderLayersManager`（可点进 `#113599`）、`ShaderDescriptorTextureColorOverlay`（TRAN 值）。
- 常见入口：`TCityLabelDescriptor #113594/#113600` 或 `TMountainLabelDescriptor #113604` 的 `LabelDrawer` 字段 → `#113596`。
- 无名字 → 页面标题显示类名 + id。

### 5.2 建议改法（低风险 → 高风险）

1. **只改外观（首选）**：改各描述符的 `TextStyle`（字号/颜色/描边）、`TextTypeface`、`MaxDistance`、`FadeTime`，或改 `#113599` 的 `RenderLayerArray`/`Camera`——但后者记得它有 2 个引用者（见 5.3）。
2. **隔离一套的绘制器（要试 clone）**：用 `core/ndf_build.py` 的 `clone_object(#113596)→g_drawer`，把目标描述符（如 `#113594`）的 `LabelDrawer` 重指 g_drawer。**`core/deep_clone.py` 的 CLONE_CLASSES 不含本类**，不能直接用 deep_clone。克隆体是否被引擎初始化/注册未证（T-LABELDRAWER-01）。
3. **改 RenderLayersManager 的字段又想避开山方框**：clone `#113599→g_rlm`、clone `#113596→g_drawer`、`g_drawer.RenderLayersManager=g_rlm`、目标 `descriptor.LabelDrawer=g_drawer`，再改 g_rlm 的 RenderLayerArray/Camera。
4. **试 shader 字段**：只在 clone + 备份上把 `ShaderDescriptorTextureColorOverlay` 从 TRAN[200] 改成同簇的 199/201/202/204（逐个试）。先确认原版标签可见，否则无变化不可判读（T-LABELDRAWER-02）。
5. **不要**为了“调标签”去改 `#113599.Camera` 到非 DefaultWorld、或把 `#113596` 的 2 个字段改成不符合类型的值：全库只有一种 Camera token 样本，TRAN 与对象引用不能混写。

### 5.3 不应做的事

- **不要**直接原地改 `#113596` 的任意字段来表达“只改城市/只改山”—— 3 个描述符共用它。
- **不要**以为改 `#113599` 只影响标签：它的 `RenderLayersManager` 还被 `TUICadreDrawer #113605` 的字段引用（山方框）。
- **不要**往本类加 `TextStyle`/`TextTypeface`/`Camera`/`FadeTime`/`RenderLayerArray`/`Transformations` 等字段（严格 schema 2 个）。
- **不要**把 `ShaderDescriptorTextureColorOverlay` 当已证有效可改的外观开关：消费点没找到；只按未证实验处理。
- **不要**用 `core/deep_clone.py` 克隆本类（不在 CLONE_CLASSES）；用 `ndf_build.clone_object` 或 lead 的通用 clone。
- **不要**把 `TLabelDrawer` 和 `TUIDrawer_Deprecated`（native-only）、`TLabelRenderLayersManager`、`TUICadreDrawer`、`TLabelManager` 混为一谈。

### 5.4 字段语法提醒（NDF_DATA_GRAMMAR）

- `RenderLayersManager`：ObjectReference → 对象 id / @引用（`#113599` 是字符串渲染，写回按 NDF 语法写引用）。
- `ShaderDescriptorTextureColorOverlay`：TransTableReference → TRAN 下标（200），不要写 `@id`。
- 严格 schema：类只声明 2 个属性，不能加第 3 个；无继承字段。
- 共享：本对象（3 入边）与它的目标 #113599（2 入边）都要 clone 后重指。

---

## 6. 坑（Top pitfalls）

1. **不是单位模块**：T-34 闭包 295 对象 / 420 条 OR 边 ∩ 本类 = 0；`/unit` 模块表没有它。只能全局对象表/描述符的 `LabelDrawer` 链接进入。
   **“唯一实例”只在 everything 成立**：全 2,664 个解包 NDF 共 **47** 实例——46 个 `mapconstante.ndfbin` 各有 1 个 top=False 局部实例（被同图 `TCursorDrawerForStereo.Drawer` 引用）；class_id 27/28、prop id 113/114 或 118/119、对象 id 61/62、RLM id 63/64、TRAN 下标（13 MapWind / 15 LevelBuildGeoDatabaseProxy）全是文件局部的，不能跨文件互指（§2.6）。map 局部实例的 shader 值也与 everything（TRAN[200] PropulsionOn_Missile_Selector）不同。
2. **三处共享**：`#113594`、`#113600`、`#113604` 的 `LabelDrawer` 都指 `#113596`；改本对象任何字段 = 同时改 2 套城市标签 + 山标签。
3. **共享第二跳**：本对象 `RenderLayersManager` 指 `#113599`，而 `#113599` 同时被 `TUICadreDrawer #113605`（山方框）引用；改 #113599 的 RenderLayerArray/Camera 也会动山方框。
4. **严格 schema 2 字段**（1475/1476）：不能加 TextStyle/Camera/FadeTime/RenderLayerArray 等；这些在描述符或子对象上。
5. **ObjectReference ≠ TRAN**：`RenderLayersManager` 写对象引用，`ShaderDescriptorTextureColorOverlay` 写 TRAN 下标；native 后者实际是 `refptr<TShaderDescriptor>`，不是字符串/整数。
6. **shader 字段的消费者未定位**：两个 update 只读 [drawer+0x14]；全 .text 候选扫描没找到 [desc+0x10]→[drawer+0x18]。别把改它当“肯定可见”的按钮；可能只是材质预载或已废弃。
7. **token 名别按字面读**：`PropulsionOn_Missile_Selector`、`TIR_Missile`、`FX_Tir_bombe`、`SFX_Tir_CanonAP_1_Instant_01` 等在同一标签 UI 资源簇（199–204）里分别被 TextTypeface / RenderLayerArray / CartoucheMaterial 消费；不是导弹特效。
8. **隐藏 native 状态**：+0xc IExecutor、+0x1c 材质字典（0x1c B）、+0x38 registered bool、+0x04/+0x08 基类状态，不在 NDF；对象页看不到、也改不了。
9. **IExecutor 注册/Tick 的调用者未知**：vtable[7] 0xe62be0 谁调、何时调未知；Tick 0xe630b0→0xf7efb0(·,0x1e=30) 的频率/单位未知；clone 出来的对象可能根本不被注册。
10. **`deep_clone.py` 不支持**本类与 TLabelRenderLayersManager；要用 `core/ndf_build.py` 的 `clone_object`。
11. **不是死数据**：它有 3 条入边，3 个 top-level 描述符都指着它；别因“只有 1 个实例、无名字”删掉。
12. **命名易混**：`TLabelManager #113595` 管排序/列表；`TLabelRenderLayersManager #113599` 是真绘制层；`TUICadreDrawer #113605` 是山方框；`TUIDrawer_Deprecated` 是 native-only 的近亲。`RenderLayersManager` 字段名同时在 TLabelDrawer 和 TUICadreDrawer 上声明（不同字段，都指向 #113599）。
13. **其他 3D 标签族不用它**：TFeedbackLabelDescriptor(5)、TDebugLabelDescriptor(4)、TRuseChronoLabelDescriptor(4) 都没有 LabelDrawer 字段。
14. **缺省不是安全配置**：native ctor 把 +0x14/+0x18 清 0（null），+0x38=0。删除字段后的加载行为未测（T-LABELDRAWER-04）。
15. **map 局部实例**：46 个 `mapconstante.ndfbin` 各有 1 个 TLabelDrawer（top=False，id 61/62），被同图 top-level `TCursorDrawerForStereo.Drawer` 引用；它们的 shader token 是 `MapWind`（5 个 campdyn 图）/ `LevelBuildGeoDatabaseProxy`（41 图），与 everything 的 `PropulsionOn_Missile_Selector` 不同。字段名相同但语义/消费点仍未知（T-LABELDRAWER-06）。

---

## 7. 未知 / Open questions

1. **`ShaderDescriptorTextureColorOverlay (+0x18)` 的运行时消费者在哪？** 已确认的仅：ctor 清零、加载写入、析构 refptr 释放；两个 update 只读 +0x14；全 .text 的候选搜索未找到 [desc+0x10]→[drawer+0x18] 读取。可能在材质字典构建/renderer/废弃字段（T-LABELDRAWER-02）。
2. **TShaderDescriptor 是什么、TRAN[200] 如何解析成它**：值名 `PropulsionOn_Missile_Selector` 像特效名，但被标签当 shader；资源资产定义未查。
3. **0xf7efb0 的参数 0x1e（30）与字典条目 0x14 字节**究竟表示什么（帧？引用计数阈值？容量？）；只确认按 `[entry+0xc]` 比较、<30 计数 +1、≥30 拷出重哈希；未符号名、未实机。
4. **IExecutor 的调用者/频率**：主 vtable[7] 0xe62be0 谁/何时调；全局 `[0x20217cc]+0xa4` 是哪一层容器的什么表（0x20217cc 有 144 处 xref，未识别类名）；未定位。
5. **clone 出来的 TLabelDrawer 会不会被引擎注册/执行 vtable[7]**（决定 T-LABELDRAWER-01 隔离能否成立；与 TLabelManager 的 clone 问题同型）。
6. **为什么 2 城市描述符 + 1 山描述符共用一个 LabelDrawer**，而两城市在 TextTypeface/TextStyle/MaxDistance 上分家；没有单类 drawer 的数据样本。
7. **TLabelRenderLayersManager #113599 的 RenderLayerArray/Camera 与 0xe63130 / 0xe63520 的内部语义**（谁按什么顺序画、这两个函数是否真为 RLM 的（虚/非虚）方法）由 TLabelRenderLayersManager 自己的 deep dossier 负责；本档只确认“update 从 drawer+0x14 取 RLM，并以 RLM 为 this 调这两个函数”。同批 `TLabelRenderLayersManager.json` 已交付（本档写时只有 JSON）；它还指出按名字在 2,664 个 NDF 中找不到与 #113599.RenderLayerArray 的 TRAN[201] 同名的 TRenderLayerArray（候选 `LayerArray_Labels` 等另有其对象），TRAN→具体资源对象的解析未证。
8. **TUIDrawerTexturedMaterialDico_Deprecated 的完整结构**（+0x14 计数、+0x18 数据；条目 0x14 B）与 TUIDrawer_Deprecated 的 shader 字段家族在 label 场景如何被使用，未解。
9. **TArmyLabelInstance**（EXE 有 vtable 0x19d14bc，也走 TDeprecatedLabelInstance 基类）没有 NDF descriptor；将来 army 标签是否也用本 LabelDrawer/RLM，数据里看不到。
10. 把 TRAN[200] 改成别的合法 token 会不会导致加载失败/画面变化，未实机（T-LABELDRAWER-02）；缺省（删字段）时 loader 是否保留 0 指针、null 是否安全未测（T-LABELDRAWER-04）。
11. **46 个 mapconstante 的 `TCursorDrawerForStereo.Drawer→TLabelDrawer`（top=False）链是干什么的**：光标相关 3D 绘制？它的 shader token 是 `MapWind` / `LevelBuildGeoDatabaseProxy`，与 everything 的 `PropulsionOn_Missile_Selector` 完全不同；未实机（T-LABELDRAWER-06）。
12. **“TLabelDrawer 唯一实例”只在 everything 的 schema 视野成立**：全 NDF 47 个实例；map 实例的 class/prop/对象 id/TRAN 下标都是文件局部的。

---

## 8. 实验规格（只写规格；均由 lead 统一测试通道执行，本子 Agent 未跑）

| id | status | 做什么 / 判读 |
|---|---|---|
| **T-LABELDRAWER-01** | not_run | 备份。用 `core/ndf_build.py` 的 `clone_object` 复制 `#113596→g_drawer`（2 字段原样），`#113594.LabelDrawer→g_drawer`（#113600 仍指 #113596，#113604 不动）。进战略地图看 2 套城市标签+山名是否仍显示、#113594 那套是否异常。判读：都正常 → 克隆体至少被 draw 路径使用（IExecutor 注册未必）；#113594 对应的城市标签消失/不更新/加载失败 → 克隆体未被初始化（vtable[7] 注册没发生）；三套一起异常 → 字段替换不被引擎认可或改坏共享。 |
| **T-LABELDRAWER-02** | not_run | 备份。在 T-01 的 `g_drawer` 上（若克隆不行，则短暂改 #113596 后立即恢复）把 `ShaderDescriptorTextureColorOverlay` 从 TRAN[200] 依次改为 201、202、199（每次只改一个，重启；必要时试 204）。进战略地图看 2 套城市标签、山标签的文字材质（颜色叠加/描边）是否变化、消失、崩溃。判读：有可见变化 → 该字段确控制标签材质 shader；完全无变化 → 绘制路径未消费它（或仅预载/废弃）；标签消失/崩溃 → token 不是有效 TShaderDescriptor，或该材质必需。 |
| **T-LABELDRAWER-03** | not_run | 备份。A 组不改本类，直接改 `#113599.RenderLayerArray`（201→候选 214 `LayerArray_Labels`，仅按名字猜）或 `Camera`（3→候选 7 `CameraPrincipale`），看 2 套城市名 + 山名 + 山名方框（TUICadreDrawer #113605 共用 #113599）是否一起变；恢复。B 组 clone `#113599→g_rlm`、`#113596→g_drawer`，`g_drawer.RenderLayersManager=g_rlm`，仅 `#113594.LabelDrawer=g_drawer`，再改 g_rlm 同字段，看是否只有 #113594 标签变而 #113600/山/方框不变。判读：A 一起变 → #113599 共享面成立；B 只一份变 → 隔离成立；B 全不变 → 克隆未被采用。 |
| **T-LABELDRAWER-04** | not_run | 备份。clone `#113596→g_drawer` 并**删除**其 `ShaderDescriptorTextureColorOverlay` 属性（只剩 RenderLayersManager），`#113594.LabelDrawer=g_drawer`；触发 #113594 的城市标签，与保留原字段版本对照。判读：仍正常 → 该字段可缺省（ctor 0、null shader 可能被容忍或本来没用）；该套标签消失/材质缺失/加载崩溃 → 该字段对绘制必需（0 指针不安全）。可再对 `RenderLayersManager` 做缺省试验（预期标签消失或崩溃，因为 update 直接解引用）。 |
| **T-LABELDRAWER-05** | not_run | （低优先、间接）IExecutor Tick 是否运行：`#113594` 指 clone `g_drawer`（其 IExecutor 可能未注册），#113600/#113604 仍用 #113596；在战略地图反复缩放/平移/开关视图 2–3 分钟并反复触发标签材质，比较两组标签的纹理内存/卡顿/闪烁。判读：clone 一侧随时间出现纹理缓存不回收/变卡 → clone 未被注册，`0xe630b0→0xf7efb0(字典,30)` tick 未跑；无差异 → tick 影响不可见或 clone 也被初始化。只能旁证，不能定 0x1e 量纲。 |
| **T-LABELDRAWER-06** | not_run | 地图局部实例：备份一个 campdyn 图（如 `campdyn_2nd_korean_war`）的 `mapconstante.ndfbin`；只改该图 TLabelDrawer #61 的 `ShaderDescriptorTextureColorOverlay`（本地 TRAN[13] MapWind→另一本地 token）或 `RenderLayersManager`（→本地 clone 的 RLM）；进该图观察部署光标（TCursorDrawerForStereo）或其 3D 标签/层是否变化。另一个 41 图组（class 28 / #62 / TRAN[15] LevelBuildGeoDatabaseProxy）作对照。判读：光标相关画面变化 → map 局部 TLabelDrawer 确被 TCursorDrawerForStereo 使用；无变化 → 该字段未消费/地图实例仅数据。注意不能跨文件写 id。 |

（另见 TCityLabelDescriptor 的 T-CITYLABEL-01..07、TLabelManager 的 T-LABELMGR-01..06；涉及 `#113596` 的地方不多，主要在共享面。）

---

## 9. 复核方法与证据索引

### 9.1 本轮只读复算（`%TEMP%\tld_work\`）

- `build_tld_json.py`：本档案 JSON 的构建与写入。
- 用 `core/ndf_explore.py` 的 `Model` 加载 `data/ndf/everything.ndfbin`：类索引 257、2 个声明属性（1475/1476）、#113596 全值、top 顺序 23992/30258。
- 全库 126,019 对象递归扫描 ObjectReference / List / MapList / Map → 入边 3 条（#113594/#113600/#113604）、#113599 入边 2（#113596/#113605）、#113605 入边 1（#113604）、闭包 2 对象 + 反向 4 对象；T-34 #19914 闭包 295 对象 / 420 边 ∩ = 0。
- 全库 TRAN 使用统计：200=1、201=1、3=114、199=1、202=2、203=1；同名字段声明类表。
- EXE：`data/orig/WarGame3.exe.orig` 只读 pefile + capstone；`re_rtti.txt`/`re_xrefs.pkl` 交叉索引；原始字节扫描找类描述符 `0x2053ec0`/属性 helper/字符串 xref；RTTI COL→TD/CHD→基类名解析；vtable 逐项反汇编；工厂 0xe63820、字段注册 0xe65660、主 vtable[7] 0xe62be0、副 vtable[0] 0xe630b0、0xf7efb0、析构 0xe5f7f0、城市/山 update 的 drawer 读取、`0xe63130`/`0xe63520` 调用点。
- 全 .text capstone skipdata 扫描（7,343,277 指令）核对 +0x18 消费点（未见标签路径读取）。
- 对照：TUIDrawer_Deprecated（0xf80490 字段注册、0xf7f4c0 工厂、0x19ee778 vtable）、TLabelRenderLayersManager（0xe61250 注册、0xe63a10 工厂、0xe65700/0xf80520 字段、RTTI 基类）。
- 全 NDF：遍历 `%TEMP%\tlrm_ndf_all` 的 2,664 个 `*.ndfbin` → 含 TLabelDrawer 的 47 文件 / 47 实例（1 everything + 46 map 局部）；类 id 分布 257×1 / 28×41 / 27×5；全部 49 条入边 = 3 LabelDrawer + 46 TCursorDrawerForStereo.Drawer；map 值 41×LevelBuildGeoDatabaseProxy、5×MapWind。

### 9.2 证据摘要

- **数量**：class 257；everything 唯一实例 #113596（全 NDF 47：+46 个 map 局部实例）；2 属性；2/2 填充；1/1 top=True；0 个 debug name / 0 个短名；offset 0x107b53b。
- **值**：RenderLayersManager→#113599；ShaderDescriptorTextureColorOverlay=TRAN[200]；schema_reference objects=1、used=1、fill=1.0 全对。
- **出边**：1 OR + 1 TRAN；闭包 2 对象 / 1 边；#113599 只有 2 个 TRAN 值。
- **入边**：3 条（#113594/#113600/#113604，全部 LabelDrawer）；T-34 闭包交集 0。
- **共享**：#113596 3 入边；#113599 2 入边（含 #113605 TUICadreDrawer）；TRAN[200] 1 次；TRAN[3] 114 次。
- **EXE**：类名字串 0x19dd928、类描述符 [0x2053ec0]、注册 0xe61040、工厂 0xe63820、对象 0x3c B、字段注册 0xe65660（+0x14/+0x18）、TD 0x1f23d98、主 vtable 0x19dd8d8（10 项，[7]=0xe62be0）、副 vtable 0x19dd904（2 项，[0]=0xe630b0）、基类 8 项含 IExecutor mdisp 0xc；隐藏 +0xc/+0x1c/+0x38。
- **调用链**：update 0xdee7a0/0xe7fc56 只读 drawer+0x14 → RLM → 0xe63130 & 0xe63520；主 vtable[7] 注册 IExecutor 到 [0x20217cc]+0xa4；Tick 0xe630b0 → 0xf7efb0(字典,30)。
- **未定位**：+0x18 shader 的消费者（见 §4.5）。
- **全 NDF**：47 文件 / 47 实例（everything #113596 top=True + 46 个 mapconstante 的 top=False 局部实例）；46 个 map 实例被同图 top-level TCursorDrawerForStereo.Drawer 引用；shader 值 41×TRAN[15] LevelBuildGeoDatabaseProxy、5×TRAN[13] MapWind。

### 9.3 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）。
- `data/reports/schema_reference.json` → `TLabelDrawer`（objects=1；2 prop；fill 1.0；meanings）；`data/reports/schema_classes.json` 有 TLabelDrawer 名。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…DC2C8`）＋本轮 `%TEMP%\tld_work\` 只读复算。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（ObjectReference / TransTableReference / 严格 schema / 稀疏）。
- `docs/UNIT_SCHEMA.md` L561（`TLabelDrawer | 1 | 2 | RenderLayersManager, ShaderDescriptorTextureColorOverlay`）。
- `docs/modules/deep/TCityLabelDescriptor.md`、`TCityLabelDescriptor.json`（LabelDrawer 字段与 3 入边、TCityLabelInstance update 0xdee630 的 +0x10→+0x14、3 套共享面、#113599）。
- `docs/modules/deep/TLabelManager.md`、`TLabelManager.json`（batch37，本轮已交；LabelDrawer 描述、IExecutor 同型注册、共享 3 入边）。
- `docs/modules/deep/TLabelTransformationComposition.md` L44（TLabelManager/TLabelDrawer 与本 composition 无直接引用）。
- `docs/modules/deep/TLabelTransformPostTranslate.md` L122/L124（#113594/#113604 的 LabelDrawer → #113596）。
- `docs/modules/deep/TLabelTransformFaceCam.md` L141–142（城市/山描述符共用 LabelDrawer #113596）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` — grep LabelDrawer/TLabelDrawer/ShaderDescriptorTextureColorOverlay：0 命中（只讲材质/贴图/模型/动画）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L90/L285 — 只列 3D 浮动标签类（TFeedbackLabelDescriptor/TRuseChronoLabelDescriptor/TModernWarfareLabelTransformation 等），无 TLabelDrawer；该仓库 grep LabelDrawer 0 命中。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`（TLabelDrawer objects=1、property_count=2）；`archive/shelved/projects/editor/zh_labels.json`（TLabelDrawer → 标签）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L9372–9375 / L9400 / L10237（TLabelDrawer RTTI 名、refptr&lt;TLabelDrawer&gt; traits）；`re_xrefs.pkl`。
- `data/orig/NDF_Win_131544.orig` 解包的 2,664 个 `*.ndfbin`（`%TEMP%\tlrm_ndf_all`，复用 batch37 TLabelRenderLayersManager agent 的解包；本轮只读扫描 46 个 mapconstante）；`data/modules/deep/TLabelRenderLayersManager.json`（同批，`all_ndf_instances`：47 RLM 实例、map 链）。
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）＋ 只读 pefile+capstone。
- `web_search` 2026-12-22：`"TLabelDrawer" "Wargame Red Dragon"` / `"ShaderDescriptorTextureColorOverlay" "Wargame"` / `Wargame Red Dragon NDF LabelDrawer RenderLayersManager` → 无直接命中。
- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`、`docs/UNIT_AUTHORING_GUIDE.md` — grep LabelDrawer/TLabelDrawer 0 命中（旧浅层未覆盖本类）。

---

## 10. 交叉链接

- 城市标签描述符：[TCityLabelDescriptor.md](TCityLabelDescriptor.md)（LabelDrawer 字段 / 3 入边 / TCityLabelInstance update）
- 标签管理器：[TLabelManager.md](TLabelManager.md)（同源共享 / IExecutor 同型）
- 变换组合：[TLabelTransformationComposition.md](TLabelTransformationComposition.md)
- 后平移：[TLabelTransformPostTranslate.md](TLabelTransformPostTranslate.md)
- 相机/变换邻居：[TLabelTransformFaceCam.md](TLabelTransformFaceCam.md)、[TLabelTransformFakePerspective.md](TLabelTransformFakePerspective.md)
- 渲染层管理器（同批）：[TLabelRenderLayersManager.md](TLabelRenderLayersManager.md) / `TLabelRenderLayersManager.json`
- 同族待交：`TLabelTransformVerticalFollowView` 等
- 总览：[docs/modules/00-overview.md](../00-overview.md)
