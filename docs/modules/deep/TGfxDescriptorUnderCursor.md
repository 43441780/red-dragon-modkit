# TGfxDescriptorUnderCursor · 图形描述符下光标（光标下单位 GFx 描述符）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-gfxundercursor` · 状态 **needs_test** · 置信度 **确定**
> （结构/计数/引用/可达性/RTTI 继承/虚表/字段注册均为对 `data/ndf/everything.ndfbin` 与 `data/orig/WarGame3.exe.orig` 的只读重算 = 确定；运行时视觉形态、改名/断链效果未实测 = 推测，见 §7/§10）
> 机器可读版：[`data/modules/deep/TGfxDescriptorUnderCursor.json`](../../../data/modules/deep/TGfxDescriptorUnderCursor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375` · batch36
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 个 used (类,属性) 对 / 30,362 字符串 / 16,219 TRAN / 30,258 top / 385,763 条 ObjectReference 值）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；32 位 PE，ImageBase 0x400000）。**未启动游戏、未改 NDF、未启动测试。** 复算脚本只在 `%TEMP%`。

## 0. 一句话

**`TGfxDescriptorUnderCursor` 是整个 NDF 库里最“空”的一个 GFx 描述符：全类只有 1 个声明属性 `_ShortDatabaseName`，唯一实例 `#115037` 的值是 `GfxPorteurUnderCursor`，唯一引用者是全局界面根 `TWorldInterface #115030` 的同名字段。** 它没有颜色、线宽、圈/框/轮廓形状、材质、贴图、可见层、缩放、Opacity、时间轴或任何 ObjectReference —— 所以「鼠标悬浮单位时的高亮/圈/框」不是这个类在 NDF 里的数据，而是引擎硬编码的效果；这个对象只是全局挂点/开关。EXE 证据（继承 `TGfxDescriptorWithMobile → TGfxDescriptorWithEffets → TGfxDescriptor`、虚表会构造 `TGfxInstanceUnderCursor`、配套 `TMobileUnderCursor` 注册鼠标/选择事件监听）支持“随被指单位移动的光标下 3D 指示效果”的定位，但 NDF 没有可以证明它画成什么的字段。

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | `TWorldInterface.GfxPorteurUnderCursor` 指向的全局 GFx 描述符（1 类 1 实例 1 属性）；运行时会挂出 `TGfxInstanceUnderCursor` 的「光标下载体」 |
| 实例 / 属性 | **1** 实例 `#115037`；**1** 个 NDF 属性 `_ShortDatabaseName`（TableString，1/1，fill=1.0）；prop id 1676；类索引 304 |
| 谁引用它 | **唯一 1 条入边**：`TWorldInterface #115030.GfxPorteurUnderCursor` → `#115037`（#115030 是该类唯一实例，top=True，入度 0，17 属性，前向闭包 18,364 含自身） |
| 它引用谁 | **0** 条 ObjectReference 出边；唯一值是字符串 #29733 `GfxPorteurUnderCursor`；前向闭包（含自身）= 1 |
| 共享 | **无共享**；唯一引用者自身也 0 入边。无下游共享对象。改 `#115030.GfxPorteurUnderCursor` 是改全局界面根 |
| 单位可达 | **否**：T-34 #19914 闭包 295 对象中 0；2,204 个 `TUniteAuSolDescriptor` 根、2,641 个 `TUniteDescriptor` 根、1 个 Barycentre 根可达数均 0 |
| 最大坑 | ① 它没有可调样式；② schema 的 sample `29733` 是 STRG 下标不是值；③ 不是单位模块；④ `top=True` 不等于无引用；⑤ 与 `TGfxDescriptorPorteur` / `TGfxDescriptorTexte` 是不同类；⑥ EXE 继承字段不在 NDF schema 里，不能写 |

## 1. 数据速览与核验

- `n.classes[304] = "TGfxDescriptorUnderCursor"`；全库该类 **1 个对象 `#115037`**；`#115037` 恰有 **1 个属性**（pid **1676**）。
- `schema_reference.json:25277` 起的条目：`objects=1`，只有一个 prop `_ShortDatabaseName`，`used=1 / total=1 / fill=1.0`，`samples=["29733"]`。与从 `everything.ndfbin` 重算**逐项一致**。
- `schema_reference` 的 sample `"29733"` 是 **STRG 字符串表下标**（`n.strings[29733] == 'GfxPorteurUnderCursor'`）；不是值本身。字符串 `GfxPorteurUnderCursor` 在字符串表只出现 1 份，全库对象中只有 `#115037` 的 `_ShortDatabaseName` 值使用它。
- `0/1` 有 `ClassNameForDebug`（该类不声明此属性）；`1/1` 在 `top_objects` 里（top=True）。
- 全库 no other `TGfxDescriptorUnderCursor` objects；类索引相邻的 305 是 `TGfxDescriptorTexte`（光标文字）。
- 唯一实例 `#115037` 位于 `#115036 TScriptZoneManagerDescriptor` 与 `#115038 TGfxDescriptorTexte` 之间（`#115029–#115040` 是一批全局界面/反馈对象，见 §4.3）。

可直接复现：

```text
python core\ndf_explore.py object 115037 --depth 2
TGfxDescriptorUnderCursor #115037  (1 properties set)
    _ShortDatabaseName                         TableString    "GfxPorteurUnderCursor"
```

## 2. 声明属性逐项（1 个，key_fields 全覆盖）

| # | 属性 | 类型 | 填充 | 唯一值 | 含义 / 改法 |
|---:|---|---|---:|---|---|
| 1 | `_ShortDatabaseName` | `TableString`（STRING 表下标） | 1/1 | `"GfxPorteurUnderCursor"`（STRG #29733） | 内部短名/调试名；**不是屏显文字、不是本地化 key**。恰好与引用它的 TWorldInterface 字段同名。预计只影响调试识别，不影响悬停画面（未测，T-GFXUC-01）。这是全类唯一可改的 NDF 字段。 |

覆盖核对：`schema_reference` 的 1 个 `prop` = `key_fields` 的 1 个 `name`，无缺、无多；`runtime_fields`（§6.4）是 EXE 继承字段，**不是**本类 NDF 声明属性。

### 2.1 这个类**没有**的字段（重要）

没有 `Color`、`Width`、`Height`、`Material`、`Texture`、`Shape`、`Radius`、`Opacity`、`Scale`、`VisibilityRange`、`ViewVariantDescriptor`、`Layer`、`GFxInstanceDirectRenderHandler`、`SousElements`、`BinderEffets`、`InvisibleAtStart`、`Camera`、时间/生命周期、任何 `List/Map/MapList`，也没有任何 ObjectReference。**“圈/框/高亮”不能在 NDF 中配置**。

## 3. 唯一实例 #115037

| 项 | 值 |
|---|---|
| id / class / class_index | 115037 / `TGfxDescriptorUnderCursor` / 304 |
| 属性 | 1 个：`_ShortDatabaseName = "GfxPorteurUnderCursor"`（值字符串表 #29733） |
| `ClassNameForDebug` | 无 |
| top | **True**（全库 30,258 个 top 之一） |
| 直接入边 | **1** 条：`TWorldInterface #115030.GfxPorteurUnderCursor`（字段名与值短名相同） |
| 出边 | **0** 条 ObjectReference |
| 前向闭包（含自身） | **1** |
| 反向祖先闭包（含自身） | **{115037, 115030}** |
| 单位根可达 | **0**（T-34 #19914 的 295 对象闭包含 0；2,204 AuSol 根 0；2,641 `TUniteDescriptor` 根 0） |
| 共享 | 无（入度 1 的唯一实例；无下游引用） |

> 注意：`top=True` 不代表“没人引用”。全库 30,258 个 top 对象里 **24,808 个有入边**；`#115037` 就是一个 top 且被 `#115030` 引用的例子。不要把它当孤儿删掉。

## 4. 对象图：它在哪、谁引用它

### 4.1 主图

```text
TWorldInterface #115030      (唯一实例；top=True；入度 0；17 属性；前向闭包 18,364 含自身)
 ├─ GfxPorteurUnderCursor  ──▶ TGfxDescriptorUnderCursor #115037   ← 本类唯一实例
 │                               └ _ShortDatabaseName = "GfxPorteurUnderCursor"
 └─ GfxAffichageInfoCurseur ──▶ TGfxDescriptorTexte #115038          ← 光标文字（配对）
                                  VisibilityRange = TRAN[278] Calque_DebugInfo_Line
                                  _ShortDatabaseName = "Affichage_Info_Curseur"
                                  GFxInstanceDirectRenderHandler → #18548
                                  Color = (0,0,255,255); FontSize = 14
                                  Camera = TRAN[3] DefaultWorld
                                  Calque = TRAN[234] Fx_APShellOnWaterUnit
                                  MeshMaterial = TRAN[279] MeshMaterialLoS
                                  FreeTypeGenerator = TRAN[280] IntrinsicOperatorAnd
```

- 入边 **1 条 / 1 个源对象 / 1 个源类**：`TWorldInterface #115030.GfxPorteurUnderCursor`。全库递归扫过所有 385,763 条 ObjectReference（含 List/MapList/Map 内嵌值）后没有第二条。
- 出边 **0 条**：唯一属性是 TableString，不是引用。
- 反向祖先闭包只有 `{#115037, #115030}`；`#115030` 入度 0 → 没有任何“上游单位/模块”能到它。

### 4.2 `TWorldInterface #115030` 的 17 个属性（背景）

| # | 属性 | 类型 | 值 |
|---:|---|---|---|
| 1 | `World3D` | TransTableReference | `TRAN[0] $` |
| 2 | `HelperVisibility` | ObjectReference | → `THelperVisibility #18559` |
| 3 | `Damage` | Map | `{—(missing): TRAN[269] CalqueArray_2DInterface_OutGame}` |
| 4 | `AcknowHQ` | Map | `{TRAN[270] Scene_2D_TopInterface: TRAN[271] CalqueArray_TopUI}` |
| 5 | `DeadUnit` | Map | `{—(missing): TRAN[272] Scene_2D_AlwaysOnTopInterface}` |
| 6 | `PositionEventsManager` | TransTableReference | `TRAN[273] LayerArray_UIDebug` |
| 7 | `VisibilityRangeZooms` | ObjectReference | → `TVisibilityRangeContainer #115031` |
| 8 | `PlayEventMessageSounds` | Bool | `True` |
| 9 | `SoundAndMusicSwitchDescriptor` | ObjectReference | → `TSoundAndMusicSwitchDescriptor #18514` |
| 10 | `PathDrawingManager` | ObjectReference | → `TPathDrawingManager #115032` |
| 11 | `FeedbackTextManager` | ObjectReference | → `TFeedbackTextManager #115033` |
| 12 | `SelectionFeedbackManager` | ObjectReference | → `TCurrentSelectionFeedbackManager #115034` |
| 13 | `ProductionFeedbackManager` | ObjectReference | → `TCurrentProductionFeedbackManager #115035` |
| 14 | `ScriptZoneManagerDescriptor` | ObjectReference | → `TScriptZoneManagerDescriptor #115036` |
| 15 | `HudSoundManager` | ObjectReference | → `TSoundManager #18436` |
| 16 | **`GfxPorteurUnderCursor`** | ObjectReference | → **`TGfxDescriptorUnderCursor #115037`** |
| 17 | `GfxAffichageInfoCurseur` | ObjectReference | → `TGfxDescriptorTexte #115038` |

- `TWorldInterface` 全库只有 1 个实例 `#115030`，`top=True`，**入度 0**，17 个属性中 **11 个 ObjectReference**（11 个不同目标，无嵌套）+ 6 个非引用（3 Map + 2 TransTableReference + 1 Bool）。
- 其前向闭包（含自身）按“真实对象 / ObjectReference 值”重算为 **18,364** 个对象，包含 `#115037` 与 `#115038`。（另一份档案 `TGFxInstanceDirectRenderHandler.md` 写 18,365：那是把 TWorldInterface.Damage/DeadUnit 两个 Map 的 **键** ObjectReference 也计入 BFS，键指向 missing 哨兵 `#4294967295`，多出 1 个哨兵节点；含 Map 键共 385,765 条引用、18,365 个含哨兵节点。两种口径都不影响真实对象结论。）
- 改 `#115030` 的任何一个字段都是改**全局界面根**；它不是单位对象，不要原地改原版。

### 4.3 同批 id（#115029–#115040，“全局反馈/界面”批）

| id | 类 | 属性数 | 备注 |
|---:|---|---:|---|
| 115029 | TWorldConstantes | 5 | 全局常量（GfxText* / HelperVisibility） |
| 115030 | TWorldInterface | 17 | 唯一全局界面根（本类父） |
| 115031 | TVisibilityRangeContainer | 1 | VisibilityRangeZooms |
| 115032 | TPathDrawingManager | 1 | PathDrawerBank |
| 115033 | TFeedbackTextManager | 1 | FeedbackDescriptors |
| 115034 | TCurrentSelectionFeedbackManager | 3 | 选择反馈 |
| 115035 | TCurrentProductionFeedbackManager | 3 | 生产反馈 |
| 115036 | TScriptZoneManagerDescriptor | 11 | 区域/增援反馈 |
| **115037** | **TGfxDescriptorUnderCursor** | **1** | **本类唯一实例** |
| 115038 | TGfxDescriptorTexte | 9 | 光标信息文字（`GfxAffichageInfoCurseur`） |
| 115039 | TDynamicPathDrawerDescriptor | 9 | direct_path_order |
| 115040 | TUIWargame2TacticalShootingFeedbacksResource | 2 | CursorResource/LoSResource |

## 5. 共享、可达性与“为什么单位里找不到它”

- **无共享**：本类只有 1 个对象；它的 1 条入边来自唯一的 `TWorldInterface`。没有可以“先克隆再改”的下游共享对象。
- **无出边**：没有 material/texture/handler/VVD 等可替换引用。
- **单位不可达**：祖先闭包只有 `{#115037,#115030}` 且 `#115030` 入度 0；所以 2,204 个 `TUniteAuSolDescriptor` 根、2,641 个 `TUniteDescriptor` 根、1 个 `TUniteDescriptorBarycentre` 根都到不了它。T-34 `Unit_T34_85M #19914` 的 BFS（295 个对象）为 0 命中。
- 反过来，唯一入口 `#115030` 是 top-level 全局根、0 入边（不可由任何别的东西引用到），所以它在 `TWorldInterface` 闭包内；只要进游戏，世界界面初始化就可能会碰到它。
- 结论：它是**全局悬停反馈**配置，不是单位的模块/外观引用； `data/editor/project.json` 之类的单位工程也不该出现它。

## 6. EXE 证据：继承、构造、虚表与字段注册

> EXE 为 32 位 PE（Machine 0x14c，ImageBase 0x400000）；以下 VA 是首选基址下的虚拟地址，@file 是文件偏移。只读反汇编，未运行。

### 6.1 RTTI 继承链（ClassHierarchyDescriptor 0x1b846b8）

```text
TGfxDescriptorUnderCursor
  → TGfxDescriptorWithMobile
      → TGfxDescriptorWithEffets
          → TGfxDescriptor
              → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor
                  → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor
```

- TypeDescriptor 0x1e8f050（名称串 0x1e8f058）；vftable **0x1991ac0**（COL 0x1b846a4 → TypeDescriptor 0x1e8f050）。
- NDF 里 `TGfxDescriptorPorteur`（14 个实例）也在这条 `WithMobile → WithEffets` 链上；`TGfxDescriptorTexte` 走的是另一条 `TGfxDescriptorWithGFxInstanceDirectRenderHandler → TGfxDescriptor` 链。所以不能把三者的字段混着写。
- RTTI 原始行：`re_rtti.txt:5762`（WithMobile）、`5763`（WithEffets）、`5784`（UnderCursor）。

### 6.2 类工厂/构造器/虚表

- 类元数据全局：`TGfxDescriptor [0x202cdec]`、`TGfxDescriptorWithEffets [0x202d484]`、`TGfxDescriptorWithMobile [0x202d494]`、`TGfxDescriptorUnderCursor [0x202d45c]`、`TGfxDescriptorTexte [0x202d450]`。
- 类注册在 **0x96a9c1–0x96a9ea**：`push 0`、`push 0x40`（实例大小）、`push 0x1991af8`（'TGfxDescriptorUnderCursor'，@file 0x1590ef8）、`push 0x96dfe0`（构造器）、`push [0x202d494]`（WithMobile 基类）→ `call 0x54f140` → 写 `[0x202d45c]`。紧邻的上一段 0x96a91f–0x96a93a 注册的是 `TGfxDescriptorTexte`（名字 0x1991a90、ctor 0x96df00、基类 `[0x202d468]`）。
- 构造器 **0x96dfe0**：调用基构造 `0x953cc0`，`[esi]=0x1991ac0`（本类 vftable），清零 `[esi+0x2c]/[0x34]/[0x38]/[0x3c]`。基构造 `0x953cc0` 的 vftable 为 0x198facc（TGfxDescriptor，COL→TypeDescriptor 0x1e89f80）。
- 本类 vftable 0x1991ac0 共 14 项；与基类 vftable 0x198facc 相比 **slot 0/2/7/10/12** 被重写：
  - slot 2 = `0x973170`：返回类元数据 `[0x202d45c]`。
  - slot 7 = `0x96c3f0`：先调基类 `0x95a560`，再调 `0x974090(&this+0x2c)`。
  - **slot 10 = `0x9724b0`**：参数为空时 `new` 一个 **0xe8** 字节对象（`call 0x529250`），用 `call 0x977240` 构造；参数非空时走带事件结构的另一支（栈上 `0x25/0x10/7/...` + `call 0x51a960`）。
  - slot 12 = `0x971e70`：先调基类 `0x961c60`，再做事件结构的收尾（栈上 `0x36/0x10/7/...` + `call 0x51a960`）。
  - slot 0 = `0x968c30` 析构（调用 `0x56d760` 清 `[esi+0x34]`、释放 `[esi+0x2c]`，再调基类 `0x9548a0`）。
- **0x977240 的产物是 `TGfxInstanceUnderCursor`**：0x977240 的构造链最后写 vftable **0x1992f9c**；该 vftable 的 COL 0x1b86ed8 → TypeDescriptor 0x1e92a40 = `.?AVTGfxInstanceUnderCursor@Eugen@@`；`TGfxInstanceUnderCursor` 的 RTTI 链是 `TGfxInstanceUnderCursor → TGfxInstanceWithMobile → TGfxInstanceWithEffets → TGfxInstanceWithScaleSource → TGfxInstance → TSynchronisationItem3DWithProperties → … → TAbstractMobileForColliderInterface`。→ **描述符的运行时“实例”就是光标下移动体特效**，不是 DirectRender 的标签或路径。

### 6.3 配套运行时类（RTTI 名，语义推断）

- `TGfxInstanceUnderCursor`（`re_rtti.txt:5894`）、`TMobileUnderCursor`（`:5895`）。
- `TMobileUnderCursor → TMobileWithLocalRepereMatrix → TMobile → …`。
- `TSelectionHandlerListenerHelper<TMobileUnderCursor, OnMouseEvent, OnTouchEvent, OnSelectionChanged, OnFocusChanged>`（`re_rtti.txt:5926`）——该 mobile 带有鼠标/触摸/选择/焦点事件监听能力。这支持“光标下效果随被指单位移动、受鼠标/选择事件驱动”的定位（RTTI 名是如此，具体行为未实测）。
- 另有 `TGfxInstanceTexte`（与 `TGfxDescriptorTexte` 配对）、`TSelectionHandlerListenerHelper` 等；本类没有 `TGFxInstanceDirectRenderHandler` 字段（那是 `TGfxDescriptorWithGFxInstanceDirectRenderHandler` 支链的），所以不共用 DirectRender 标签的 Scene/层。
- 与 `TGfxDescriptorPorteur` 同基链、共享 `WithMobile/WithEffets`，但本类 NDF 没有 `Porteur` 的 4 个 Bool 字段。名字暗示“porteur under cursor”，是否运行时复制一份 porteur 逻辑尚属推测。

### 6.4 本类没有自己的 EXE 字段名；继承字段不可在 NDF 写

- EXE 的类属性名表（@file）：`0x1590ef8 "TGfxDescriptorUnderCursor"` 后**紧跟** `0x1590f98 "TGfxDescriptorWithEffets"`（其间只有字符串 'BinderEffets' @0x1590fb4 属于 WithEffets，和 'TGfxDescriptorWithMobile' @0x1590fc4；下一个类名到 0x15911c8 "TScaleSourceDescriptor"）。→ **本类 0 个自己的属性名字符串**。`TGfxDescriptorWithMobile` 自己也没有属性名。
- 因此 NDF 的 1 个字段 `_ShortDatabaseName` 来自基类 `TGfxDescriptor`（该基类的字段注册在 **0x95f810** 起，类元数据 `[0x202cdec]`：`SousElements` (0x198fc04) → `VisibilityRange` (0x196dde8) → `InvisibleAtStart` (0x198fc14) → `_ShortDatabaseName` (0x194fc80)）。
- 另一条继承来自 `TGfxDescriptorWithEffets`：字段注册 **0x970c30**，字段名 'BinderEffets'（0x1991bb4；类元数据 `[0x202d484]`）。

| 继承字段（EXE） | 来源类 | NDF 本类 | 说明 |
|---|---|---:|---|
| `BinderEffets` | TGfxDescriptorWithEffets（@0x970c30） | 0/1 | “效果绑定器”；全库 1,996 个 (类,属性) 对里没有它（NDF 不使用） |
| `SousElements` | TGfxDescriptor（@0x95f810 段） | 0/1 | NDF 字段只出现在 TGfxDescriptor 类；本类 NDF 不声明 |
| `VisibilityRange` | TGfxDescriptor（@0x95f85a 附近） | 0/1 | 可见层 token，不是距离 |
| `InvisibleAtStart` | TGfxDescriptor（@0x95f86f 段） | 0/1 | 起始不可见 Bool |
| `_ShortDatabaseName` | TGfxDescriptor（@0x95f955） | **1/1** | 本类唯一 NDF 声明/填充 |

> 不要被“继承”误导：NDF 是**按类重复声明**（`NDF_DATA_GRAMMAR §1.3` 规则 2），严格 schema、used-only；本类 NDF 声明里只有 `_ShortDatabaseName`。EXE 字段能证明运行时父类结构，但不代表可以往 #115037 写这些字段。

### 6.5 TWorldInterface 字段注册与静态读点

- 字段注册（0xbb97b0–0xbb97d5）：
  - `push 0x70; push 0; push 0x19a80f4`（HudSoundManager）→ 通用注册
  - `push 0x74; push 0; push 0x19b9fbc`（**'GfxPorteurUnderCursor'**）→ `call 0x94ea00`
  - `push 0x78; push 0; push 0x19b9fd4`（'GfxAffichageInfoCurseur'）→ `call 0x94ea00`
  - → 本类字段在 TWorldInterface 偏移 **0x74**，文字描述符紧随 0x78。
- 静态读点：同文件 **0xbb94f5** 有 `mov eax, [eax+0x74]`（所在大函数从 0xbb90e0 起；本轮未逐指令追该调用链）。至少证明 +0x74 有运行时消费点，不是只被存着。
- 关于名字相同：`GfxPorteurUnderCursor` 这个串在 EXE 里出现在字段注册 `push`（0x19b9fbc）与字符串表；NDF 里的值 `GfxPorteurUnderCursor` 与之同文。不要把“字段名 = 短名”误读为“引擎按短名查找”。

## 7. 它干什么 / 不干什么（语义边界）

**能确定的（数据 + EXE 结构）：**

1. 它是 `TWorldInterface` 全局根的一个字段目标；`TWorldInterface` 全库唯一、顶层、0 入边。
2. 它继承 `TGfxDescriptorWithMobile → TGfxDescriptorWithEffets → TGfxDescriptor`，运行时通过自身虚表构造 `TGfxInstanceUnderCursor`（`TGfxInstanceWithMobile` 链），并有 `TMobileUnderCursor` 与鼠标/选择事件监听配套。
3. 它和 `GfxAffichageInfoCurseur → TGfxDescriptorTexte #115038` 是 TWorldInterface 里相邻的一对“光标下”反馈：一个是指示效果，一个是光标文字。
4. NDF 数据中没有任何可调样式字段——它只有名字。

**只能推测的（未实测）：**

- 悬停时画面到底长什么样：**轮廓、圈、框、发光高亮中的哪一种，NDF 无法证明**；不要根据类名/local 旧译“图形准星”把它写成“准星/圈”。本档案只说“光标下单位 GFx 指示效果”，具体视觉留给 T-GFXUC-02 实机录屏确认。
- 它是否对敌/我/建筑/飞机/空地面都生效、是否只在选择模式/战斗中生效；未知。
- 它是否本质上就是“给被指单位临时复制一份 porteur 实例”；`GfxPorteurUnderCursor` 名字和同基链像，但 NDF 没有引用关系。

**它不是：**
- 不是单位模块；不是单位外观字段；全库无模块/单位指向它。
- 不是 `TGfxDescriptorPorteur`（14 实例，4 个 NDF Bool，被单位 Position/GC/Company/Barycentre 等大量引用）。
- 不是 `TGfxDescriptor`（24 个 builder 的 GFx 反馈父节点，有 SousElements）；也不是 `TGfxDescriptorTexte`（#115038，9 属性）。
- 不是 DirectRender 标签/路径类（没有 `GFxInstanceDirectRenderHandler`、没有 `ViewVariantDescriptor`、`Material`、`Texture` 等）。
- 不是“不填字段=不可见”的实例：NDF 稀疏，继承字段可能用引擎默认；它运行时确实会 new `TGfxInstanceUnderCursor`。

## 8. 怎么用 / 怎么改

### 8.1 查看

- 在 `/unit` 单位编辑器里看不到它（不在任何单位链路）。
- 用 ndf_explore：`python core\ndf_explore.py object 115037 --depth 2`（按 id，因为它没有 `ClassNameForDebug`），或从 `TWorldInterface #115030` 顺着 `GfxPorteurUnderCursor` 走。
- 用 `schema_reference.json` 查：`TGfxDescriptorUnderCursor.objects=1`、`props=[_ShortDatabaseName]`；`TWorldInterface` 的 `GfxPorteurUnderCursor` 类型是 ObjectReference → 本类。

### 8.2 能改的只有一个名字

```text
# 实验副本（不要改原版）
# 只要把 #115037._ShortDatabaseName 改成别的字符串即可；预计无视觉变化（T-GFXUC-01）
```

想验证悬停效果入口，改**引用**而不是改短名：

```text
# 实验副本的概念步骤（工具语法以 data/editor 或 assemble_model.py 为准）
# 1) clone #115037（得到 #clone）
# 2) 把 #115030.GfxPorteurUnderCursor 改指 #clone
# 3) check；保留 #115030.GfxAffichageInfoCurseur 不动做对照
# 4) 进遭遇战对单位/建筑/空中悬停录屏（T-GFXUC-02）
```

- 也可试把 `#115030.GfxPorteurUnderCursor` 置空或指错类型，#115030 是全局根，务必仅实验副本、一次只改一个变量。
- **不要**在 NDF 里给 #115037 加 `Color` / `Width` / `Material` / `BinderEffets` 等 EXE 继承字段：严格 schema 会拒绝（NDF_DATA_GRAMMAR §1.3 规则 1）。若工具链接受，说明另有入口，需要修订档案（T-GFXUC-03）。
- 若真的想改悬停视觉（颜色/形状/大小），在 NDF 层面这条路到此为止：改运行时资源/引擎，或换 `TGfxDescriptorUnderCursor` 的实现（二进制 mod）。这不属于本类的数据编辑。

### 8.3 常见误区

- 不要把它当“鼠标圆形选区”之类的 unit 模块；它没有接口给单位。
- 不要用 `schema_reference.samples=["29733"]` 直接当文本写；真实值在 STRG #29733。
- 不要拿 `TGfxDescriptorPorteur` 的 4 个 Bool 或 `TGfxDescriptorTexte` 的 9 个字段来填本类：类不同、NDF schema 不同。

## 9. 坑

1. **没有可配置样式**：1 个属性只有短名，没有任何样式字段/引用；NDF 改不了悬停外观。
2. **`29733` 是字符串表下标**，不是值；真实是 `"GfxPorteurUnderCursor"`。
3. **短名 ≠ 屏显文字**，也恰好=字段名；改名预计无视觉变化（未测）；别把同名当归一查找。
4. **不是单位模块/外观引用**；全库 0 个单位可达它；`/unit` 看不到。
5. **`top=True` 不等于无引用**：本对象 top=True 且入度 1；全库 24,808 个 top 有入边。别把它当孤儿。
6. **入口是全局根**：唯一引用者 TWorldInterface #115030 是唯一实例、入度 0、top，闭包 18,364；改它影响全局界面。改前备份、在副本上做。
7. **别混同**：`TGfxDescriptorPorteur`（14 实例、4 Bool）、`TGfxDescriptorTexte`（#115038 光标文字）、`TGfxDescriptor`（24 builder）是不同类/对象。
8. **EXE 继承字段不能写**：BinderEffets、SousElements、VisibilityRange、InvisibleAtStart 只在 EXE 父类注册，NDF schema 不声明；不能往 #115037 加。
9. **它没有 DirectRenderHandler**：不是 `TGfxDescriptorWithGFxInstanceDirectRenderHandler` 支链，不要照 InfoPanel/Path/Texte 的字段改。
10. **只有 1 个字段 ≠ 没效果**：稀疏 NDF + 继承缺省；运行时真的会 new `TGfxInstanceUnderCursor`（0xe8 字节）。

## 10. 测试规格（全部 not_run，未启动游戏）

| id | 状态 | 做什么 | 判读 |
|---|---|---|---|
| **T-GFXUC-01** | not_run | 实验副本只改 `#115037._ShortDatabaseName` 为唯一值（如 `UC_Renamed_TEST`），其他不动；进遭遇战对己方地面、敌方、空中、建筑、空地面同一镜头悬停各 2–3 秒并录屏对比改前。 | 完全一致 → 短名仅标识；若某反馈变化/消失 → 存在按名查找，需记调用点。 |
| **T-GFXUC-02** | not_run | 克隆 #115037 为 #clone，把 `#115030.GfxPorteurUnderCursor` 改指 #clone；另一版置空或改指 `TGfxDescriptorPorteur #18536`（类型不符，预期校验拒）；保持 #115038 不动做对照。 | 指 clone 后不变 → 只认类行为、无样式字段；置空后悬停效果消失 → 确认入口并记录真实视觉；指 #18536 能加载 → 记录（但静态 schema 只写本类）。 |
| **T-GFXUC-03** | not_run | 实验副本给 #115037 加一个 EXE-only 字段名（如 `BinderEffets` / `SousElements`）后校验/加载；可选：调试器 watch 战斗悬停时 `TGfxInstanceUnderCursor` 的创建/销毁条件。 | 预期严格 schema 拒绝（原版越界 0 次）；若接受则说明继承字段另有入口，修订档案。 |

## 11. 不确定项 / open questions

- 实际画出来的形态（轮廓/圈/框/高亮）、作用于哪些目标、在什么状态下显示：**未实测**，NDF 没有任何字段可证。
- 改名 `_ShortDatabaseName` 是否真无影响（按名查找可能藏在动态逻辑里）；T-GFXUC-01。
- 置空/删除/改指错类型 `GfxPorteurUnderCursor` 的后果（无高亮/崩溃/回退默认）未知；T-GFXUC-02。
- 继承的 EXE 字段在 #115037 上的默认值/是否生效（BinderEffets/SousElements/VisibilityRange/InvisibleAtStart）未知；NDF 不持久化。
- 与 `TGfxDescriptorPorteur` 是否共用运行时 porteur 逻辑（同基链、名字相近）未证；`TGfxInstanceUnderCursor` 是否也在 `Scene=TRAN[1] M3D`/相同渲染层未知。
- EXE 大更新函数里只确认 `[+0x74]` 的静态读点，没有逐指令追到调用链/触发条件；更新顺序与是否只在战斗中未知。
- 只扫了 `everything.ndfbin` 与 `WarGame3.exe.orig`；其它 NDF/补丁/DLC/脚本按名引用未全扫。
- 社区无该类可证实条目（Toolkit visuals.md 29 行无、rd_mod DATA_MODEL.md 无；web 查询无相关命中）；旧标签“图形准星”是历史机翻，不能当语义证据。

## 12. 证据与复现

- **全库重算**：`data/ndf/everything.ndfbin`（SHA-256 见页首）；126,019 对象 / 375 类 / 1,996 used (类,属性) 对 / 30,362 字符串 / 16,219 TRAN / 30,258 top / 385,763 条 ObjectReference 值（distinct targets 120,561）。
- **本类**：`n.classes[304]='TGfxDescriptorUnderCursor'`；1 对象 `#115037`；1 属性 pid 1676 `_ShortDatabaseName` = TableString → STRG #29733 `GfxPorteurUnderCursor`；0/1 `ClassNameForDebug`；top=True；与 `schema_reference.json:25277` 条目一致。
- **入边**：全量遍历只 1 条 → `TWorldInterface #115030.GfxPorteurUnderCursor`；`#115030` 是 TWorldInterface 唯一实例、top=True、入度 0、17 属性（11 引用 + 6 非引用）、前向闭包含自身 18,364（含 #115037/#115038）。
- **出边 0；前向闭包 1；反向祖先闭包 {115037,115030}；T-34 闭包 295 且 0 命中；2,204 AuSol 根 / 2,641 TUniteDescriptor 根均 0 可达**。
- **EXE**：RTTI 链 `TGfxDescriptorUnderCursor → TGfxDescriptorWithMobile → TGfxDescriptorWithEffets → TGfxDescriptor → …`（ClassHierarchyDescriptor 0x1b846b8；TypeDescriptor 0x1e8f050；vftable 0x1991ac0）。类注册 0x96a9c1–ea（名字 0x1991af8、ctor 0x96dfe0、size 0x40、base [0x202d494]）。vftable[10]=0x9724b0 → 分配 0xe8 并 call 0x977240 → `TGfxInstanceUnderCursor`（vftable 0x1992f9c，COL→0x1e92a40）。配套 RTTI `TGfxInstanceUnderCursor`、`TMobileUnderCursor`、`TSelectionHandlerListenerHelper<TMobileUnderCursor,…>`（re_rtti.txt:5894–5896、5926）。
- **EXE 字段**：本类属性名表无自有字段（@file 0x1590ef8 后直入 WithEffets @0x1590f98）；TGfxDescriptor 字段注册 @0x95f810 段（SousElements/VisibilityRange/InvisibleAtStart/_ShortDatabaseName）、WithEffets BinderEffets @0x970c30。TWorldInterface 字段注册 0xbb97b0–d5：+0x74 GfxPorteurUnderCursor、+0x78 GfxAffichageInfoCurseur；0xbb94f5 `mov eax,[eax+0x74]` 静态读点。
- **可复现命令**：`python core\ndf_explore.py object 115037 --depth 2` → 输出见 §1；全量统计用 `core/ndf.py` + `core/ndf_explore.py` 的 `Model`（只读；本轮 %TEMP% 脚本）。
- **旧资料**：`archive/shelved/projects/editor/zh_labels.json:1432`（GfxPorteurUnderCursor→图形准星）、`:1591`（TGfxDescriptorUnderCursor→图形描述符准星）；`archive/shelved/bigmek_data/schema/component_audit.json` 记 count 1 / sample_ids [115037]。旧浅层文档 `docs/modules/03-visual.md`、`00-overview.md` 均 grep 不到本类。

## 13. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式/验收标准）
- `data/reports/schema_reference.json:25277` 起（TGfxDescriptorUnderCursor）与 `:24741` 起（TWorldInterface）
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…D2C8`；全量只读重算）；`data/reports/schema_classes.json` 375 类之列
- `docs/UNIT_SCHEMA.md:588`、`:595`
- `docs/NDF_DATA_GRAMMAR.md:61-80`
- `docs/modules/deep/TGfxDescriptor.md`、`TGfxDescriptorPorteur.md`、`TGfxDescriptorPath.md` §6.1–6.3、`TGfxDescriptorInfoPanelEtiquette3D.md`、`TGFxInstanceDirectRenderHandler.md`（同族/同方法/相邻关系）
- `archive/shelved/reverse_engineering/re_rtti.txt:5762-5763,5784,5894-5896,5926`
- `archive/shelved/projects/editor/zh_labels.json:1432,1591`；`archive/shelved/bigmek_data/schema/component_audit.json`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（29 行，无 GFx/UnderCursor 命中）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（GFx 标签/载体族，无 UnderCursor 命中）
- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`（0 命中；旧浅层文档未收录）
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）只读扫描 + capstone 反汇编
- `web_search` 2026-12-22（`GfxPorteurUnderCursor` / `TGfxDescriptorUnderCursor` / Wargame hover 关键词无相关命中；社区查无可证实文档）

## 14. 覆盖核对

| 项 | 结果 |
|---|---|
| `schema_reference` 声明属性 | 1：`_ShortDatabaseName` |
| `key_fields` 覆盖 | 1/1（`_ShortDatabaseName`），无缺无多 |
| 实例 | 1/1（#115037）已逐字段核对 |
| 入边/出边 | 1 / 0（全量遍历 385,763 条引用） |
| 共享 / 单位可达 | 无共享 / 0 个根可达（T-34 0） |
| EXE 结构 | RTTI 继承链、类注册/构造器/虚表/字段表、TWorldInterface 字段偏移均核对（只读） |
| 实测 | **未做**（tests 全 not_run；不启动游戏） |
