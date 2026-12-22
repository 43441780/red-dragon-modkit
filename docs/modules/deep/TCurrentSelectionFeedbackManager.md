# TCurrentSelectionFeedbackManager · 当前选择反馈管理器

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-selffeedback` · 状态 **needs_test** · 置信度 **推测**（结构/计数/引用/EXE 为只读重算，确定；三个字段的运行语义未实测）
>
> 机器可读版：[`data/modules/deep/TCurrentSelectionFeedbackManager.json`](../../../data/modules/deep/TCurrentSelectionFeedbackManager.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…D2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top）；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig`（30,103,040 B；只读 RTTI/字段注册）；既有深档 `docs/modules/deep/`。**本次没有启动游戏、没有改 NDF、没有改游戏文件。**

## 0. 一句话

**全库唯一的「当前选择反馈管理器」#115034**：只被全局根 `TWorldInterface #115030.SelectionFeedbackManager` 这一条入边指向；只声明三个字段——共享的战术射击反馈资源 `TacticalFeedbackResource → TUIWargame2TacticalShootingFeedbacksResource #115040`、一个没有任何 `.dic` 译文的 LocalisationHash `UnitsToken`（6-bit 反解 `RDF_UNITS`）、以及选择侧路径箭头 `SpawnLocationFeedback → TGfxDescriptorPath #113505`（`_ShortDatabaseName=GfxAirplaneMissionPath`）。它不是单位模块（T-34 闭包 0 交集），与生产管理器 #115035 同构：共用 #115040 与 UnitsToken，只差路径对象（#113505 vs #113502）。

> **先纠正一个常见误解**：本类**不是**「信息面板 / UI 面板管理器」——3 个字段里没有面板描述符、文本、布局或 `TGfxDescriptorInfoPanelEtiquette3D` 引用；以 schema 为准，它接的是「战术射击反馈资源 + 生成位置路径 + 单位 token」。

## 1. 在对象图里的位置（唯一实例）

```text
TWorldInterface #115030   (top=True；0 入边；17 属性；全库 1 个)
 ├─ FeedbackTextManager        → TFeedbackTextManager #115033          （屏幕浮字，另一条链）
 ├─ SelectionFeedbackManager   → TCurrentSelectionFeedbackManager #115034   ← 本类 (top=True；入边 1)
 └─ ProductionFeedbackManager  → TCurrentProductionFeedbackManager #115035  （兄弟；top=True；入边 1）

TCurrentSelectionFeedbackManager #115034  (class_id 301；3 字段；无 ClassNameForDebug / _ShortDatabaseName)
 ├─ TacticalFeedbackResource  → TUIWargame2TacticalShootingFeedbacksResource #115040   [共享：入边 2]
 │      ├─ CursorResource → TUITacticalShootingCursorResource #115047  (29 属性)
 │      │     ├─ CursorList       12 槽 #115049–#115060（键 0–11） → TUICursorDefinition
 │      │     ├─ WeaponCursorList  8 槽 #115061–#115068（键 1–8）  → TUIWeaponCursorDefinition
 │      │     ├─ 6 × CursorColor_* / 3 × TextStyle_* / ParagraphStyle #115069
 │      │     └─ BlinkInterval=0.5、PrecisionIndicator*、OrderValidation*、BonusDisplay*
 │      └─ LoSResource    → TUITacticalShootingLoSResource #113876  (8 属性：5×VisionLine*Color、DashedLineSize=5000、TRAN 264/265)
 ├─ UnitsToken               LocalisationHash 7944011765594013 = 0x1C39095F61379D（6-bit → "RDF_UNITS"；无 .dic 条目）
 └─ SpawnLocationFeedback   → TGfxDescriptorPath #113505 "GfxAirplaneMissionPath" (16 属性；入边 1)
        ├─ Texture → TResourceTexture #113504 "VirtualData:/ToutVert"            [共享：入边 2]
        ├─ ViewVariantDescriptor → TViewVariantDescriptor #113506 "Calque_Fleche_GD"
        ├─ GFxInstanceDirectRenderHandler → TGFxInstanceDirectRenderHandler #18548   [47 入边]
        ├─ SizeMultiplierHelper → TPathAndArrowSizeMultiplierHelper #18551          [17 入边]
        ├─ VisibilityRange=TRAN[58]、Material=TRAN[49]、OpacityControlByFloat=TRAN[59]
        └─ Color=(0,255,0,1)、Width=1500、ArrowLength=2500、ArrowWidth=2500、EndPathShapeMode=2 …

兄弟：TCurrentProductionFeedbackManager #115035
 ├─ TacticalFeedbackResource → #115040（同一个对象）
 ├─ UnitsToken               = 7944011765594013（同值）
 └─ SpawnLocationFeedback    → TGfxDescriptorPath #113502 "GfxReinforcementPath"（与 #113505 逐字段同值）
```

- **类 / 实例**：class_id **301**；实例恰 **1** 个 `#115034`，`top=True`，无调试名。全库 30,258 个 top 对象之一。
- **入边**：全库递归扫描（含 List / MapList / Map 内的 ObjectReference）只有 **1** 条，来自 `TWorldInterface #115030.SelectionFeedbackManager`。`#115030` 自身 0 入边、top=True、17 属性，是全局根。
- **出边**：2 条 ObjectReference（`→#115040`、`→#113505`），没有 List/Map 容器字段。
- **闭包**：`#115034` 起 52 个对象；`#115040` 起 45 个；`#113505` 起 6 个；`#115030` 起 18,364 个；`#115035` 起 52 个（与本类交集 49，差 3↔3，见 §2.4）。**T-34 #19914 的前向闭包 295 个对象与本类交集 0**。
- **不在任何单位链**：`/unit` 里找不到它；入口只能是 `TWorldInterface → SelectionFeedbackManager`（或直接按 id 115034 打开）。

## 2. 全库数据画像

### 2.1 声明属性（正好 3 个，全部填充）

| # | 属性 | prop_id | NDF 类型 | 填充 | 唯一实例值 |
|---:|---|---:|---|---:|---|
| 1 | `TacticalFeedbackResource` | 1659 | ObjectReference | 1 / 1 | → `TUIWargame2TacticalShootingFeedbacksResource #115040` |
| 2 | `UnitsToken` | 1660 | LocalisationHash | 1 / 1 | `7944011765594013`（`0x1C39095F61379D`） |
| 3 | `SpawnLocationFeedback` | 1661 | ObjectReference | 1 / 1 | → `TGfxDescriptorPath #113505`（`GfxAirplaneMissionPath`） |

- 本表是 **NDF 声明顺序**；`docs/UNIT_SCHEMA.md L592` 那行按字母序（SpawnLocationFeedback, TacticalFeedbackResource, UnitsToken），不是语义顺序。
- 实例恰有这 3 个 prop（3/3），**没有** `ClassNameForDebug`、`_ShortDatabaseName`、第 4 个属性，也没有空对象。
- 与 `data/reports/schema_reference.json` 的 `TCurrentSelectionFeedbackManager` 条目（objects 1；3 props；used=1/total=1/fill=1.0；samples `-> TGfxDescriptorPath`、`-> TUIWargame2TacticalShootingFeedbacksResource`、`hash 7944011765594013`）逐项一致。schema 的 meaning 只是 auto 直译。

### 2.2 唯一实例原样 dump

```text
TCurrentSelectionFeedbackManager #115034  (3 properties set)
    TacticalFeedbackResource                   ObjectReference -> TUIWargame2TacticalShootingFeedbacksResource #115040
    UnitsToken                                 LocalisationHash 7944011765594013
    SpawnLocationFeedback                      ObjectReference -> TGfxDescriptorPath #113505
```

### 2.3 入边 / 出边 / 共享 / 闭包

| 项目 | 结果 |
|---|---|
| 入边总数 | **1**（`TWorldInterface #115030.SelectionFeedbackManager` → #115034） |
| 指向本类的类/字段 | 仅 `TWorldInterface.SelectionFeedbackManager`（TWorldInterface class_id 297 的 1 个字段；#115030 0 入边） |
| 本类对象被共享？ | 否（唯一实例，恰 1 条入边） |
| 出边 | 2 条 ObjectReference；distinct 目标 2 个（#115040、#113505） |
| 值层共享 | `TacticalFeedbackResource` 目标 #115040 被 #115034 与 #115035 共用（入边 2）；`UnitsToken` 与 #115035 同值（全库该 hash 只出现 2 次）；`SpawnLocationFeedback` 目标 #113505 **不**被别的对象引用（入边 1） |
| 下游共享件 | #113504 入边 2（#113502/#113505）；#18548 入边 47；#18551 入边 17；#18559 入边 5；#115040 入边 2；#115047 入边 1；#113876 入边 1 |
| 反向闭包 | 仅 `TWorldInterface #115030`（自身 0 入边） |
| 正向闭包（#115034） | **52** 个对象：TUICursorDefinition 12、TUIWeaponCursorDefinition 8、TMouseCursorAnimationSoftware 8、TUIResourceTexture 8、TTextStyle 3，其余 13 个 singleton（见 §2.6） |
| T-34 #19914 可达性 | **不可达**（闭包 295 ∩ 本类 = 0） |
| top 标志 | #115034/#115030/#115035/#115040/#113505/#113504/#113876/#18548/#18551/#18559=True；#115047/#113506=False（top 不是「无入边根」的同义词，TOPO 共 30,258 个 top） |

### 2.4 与兄弟类 #115035 的逐字段比较

| 字段 | `TCurrentSelectionFeedbackManager #115034`（选择） | `TCurrentProductionFeedbackManager #115035`（生产） | 共享？ |
|---|---|---|---|
| `TacticalFeedbackResource` | → #115040 | → #115040 | **同一对象**（入边 2） |
| `UnitsToken` | 7944011765594013 | 7944011765594013 | 同值（基类默认值） |
| `SpawnLocationFeedback` | → #113505 `GfxAirplaneMissionPath` | → #113502 `GfxReinforcementPath` | 两个对象；16 字段中 14 个值相同 |

- 两个 manager 的闭包都是 52 个；`#115034` 独有 3 个 = `{#115034, #113505, #113506}`，`#115035` 独有 3 个 = `{#115035, #113502, #113503}`，交集 49。
- `#113505` 与 `#113502` 只差 `_ShortDatabaseName`（`GfxAirplaneMissionPath` vs `GfxReinforcementPath`）和 `ViewVariantDescriptor` 指的对象（#113506 vs #113503；二者 `RenderLayerName` 都是 `Calque_Fleche_GD`）。其余 14 个字段逐值相同（见 §3.3 表）。
- `#113504`（`VirtualData:/ToutVert`）同时被 #113502 / #113505 引用 → 改纹理路径会同时影响选择/生产两条箭头。

### 2.5 `UnitsToken`：LocalisationHash，不是对象

- 值 `7944011765594013` = `0x1C39095F61379D`。按 moddingSuite `CreateLocalisationHash` 的 **6-bit 打包**反解（0-9→1..10、A-Z→11..36、`_`→37、a-z→38..63）得到 9 个字符：**`RDF_UNITS`**（6-bit 组 28,14,16,37,31,24,19,30,29；编码往返一致）。9 组需要 `maxSize≥9`，而该函数默认 `maxSize=8`——用默认参数无法生成它。
- **所有 `.dic` 都没有**：对 21 个语言代码逐一 `load_dic_index`；11 个语言有 `.dic`（us / fr / ger / spa / ita / pol / ru / ukr / jpn / kor / tc，各 325 个文件、11,992 key）。`7944011765594013` 全部查无。其余 10 个语言代码（chi/da/fin/nor/swe/hol/anz/can/rfa/isr）没有 `.dic` 文件。
- 全库 126,019 对象的 LocalisationHash 值扫描：该 hash 只出现 **2 次**——`#115034.UnitsToken` 与 `#115035.UnitsToken`。不在任何其它类/字段。
- 所以：**它是选择/生产共用的一个哈希值，6-bit 名字是 RDF_UNITS；但没有任何可读译文、没有直接可见的用途。** 是缺译文的 UI 标签、废弃键，还是非显示的标识，数据面分不出（T-CSFM-03）。

### 2.6 闭包按类（从 #115034 起，52 个）

| 类 | 数量 |
|---|---:|
| `TUICursorDefinition` | 12（#115049–#115060） |
| `TUIWeaponCursorDefinition` | 8（#115061–#115068） |
| `TMouseCursorAnimationSoftware` | 8（#115073–#115080） |
| `TUIResourceTexture` | 8（#115081–#115088） |
| `TTextStyle` | 3（#115070–#115072） |
| `TMouseCursorAnimation` / `TResourceDescriptorTextureAnimation` / `THelperVisibility` / `TUITacticalShootingLoSResource` / `TCurrentSelectionFeedbackManager` / `TResourceTexture` / `TGfxDescriptorPath` / `TViewVariantDescriptor` / `TUIWargame2TacticalShootingFeedbacksResource` / `TUITacticalShootingCursorResource` / `TGFxInstanceDirectRenderHandler` / `TPathAndArrowSizeMultiplierHelper` / `TParagraphStyle` | 各 1 |

## 3. 三个声明属性逐条

### 3.1 `TacticalFeedbackResource`（ObjectReference；prop 1659；1/1）

**含义**：本管理器接到的「战术射击反馈资源」入口。唯一值 → `TUIWargame2TacticalShootingFeedbacksResource #115040`（top=True，2 字段，入边 2 = #115034/#115035 的 `TacticalFeedbackResource`）。它把两套资源绑在一起：

| #115040 字段 | 目标 | 内容 |
|---|---|---|
| `CursorResource` | `TUITacticalShootingCursorResource #115047`（29 属性） | 战术准星/武器光标：`CursorList` 12 槽（键 0–11 → #115049–#115060 `TUICursorDefinition`）、`WeaponCursorList` 8 槽（键 1–8 → #115061–#115068 `TUIWeaponCursorDefinition`）；6 个 `CursorColor_*`（Default=(255,255,117,255)、Invalid=(128,128,128,255)、Inefficient/OutOfRange/Unseen/Blocked=(0,0,255,255)）；`TextStyle_WithinRange/Bonus→#115070`、`OutOfRange/Unseen/Invalid→#115071`、`Blocked→#115072`；`ParagraphStyle→#115069`；`BlinkInterval=0.5`；`PrecisionIndicatorWithinRange="+++++"`、`PrecisionIndicatorOutOfRange="-----"`；`OrderValidationDuration=1.0`、`OrderValidationFadeDuration=1.0`、`OrderValidationFadeFromColor=(255,255,255,255)`；`BonusDisplayWaitDuration=0.5`、`BonusDisplayWriteDuration=2.0`；空白/默认硬件光标、TypeFace、Camera、UILayer 等 TRAN。完整逐字段见 [TUICursorDefinition 深档](TUICursorDefinition.md)、[TUIWeaponCursorDefinition 深档](TUIWeaponCursorDefinition.md)、[TTextStyle 深档](TTextStyle.md)。 |
| `LoSResource` | `TUITacticalShootingLoSResource #113876`（8 属性） | 视线反馈：`VisionLineBlockedColor` / `VisionLineUnSeenColor` / `VisionLineOutOfRangeColor` = (255,255,117,32)；`VisionLineInefficientColor` = (249,255,117,8)；`VisionLineVisibleAndShootableColor` = (255,255,117,128)；`DashedLineSize=5000.0`；`RenderLayerLine=TRAN[264] CalqueArray_PointChaud`；`MeshMaterialLine=TRAN[265] ArrayUI`。 |

**典型值**：1/1 → #115040；#115040 的目标 #115047/#113876 都是全库唯一实例（各 1 个）。#115040 正向闭包 45 个对象；与生产管理器共用。

**怎么改**：只改选择侧路径以外的准星/视线时，**不要原地改 #115040/#115047/#113876**（生产侧也指同一对象）。可 clone #115040→B，clone 想改的子对象（例如 #115047→C，改 C 的 `CursorColor_*` 或 `PrecisionIndicator*`），把 B 的 `CursorResource`/`LoSResource` 重接到克隆，再令 `#115034.TacticalFeedbackResource→B`；生产管理器仍指 #115040 原样。注意 #115047 的 `CursorList`（UInt32→TUICursorDefinition，键 0–11）与 `WeaponCursorList`（UInt32→TUIWeaponCursorDefinition，键 1–8）是两套 MapList，别互套/重排/追加 key（见 TUICursorDefinition 深档 §7）。要换整个“选择反馈”资源也可 clone 一个 `TUIWargame2TacticalShootingFeedbacksResource`；它自己名为 `TUIWargame2…`，在 NDF 375 类中只有 1 个实例。

### 3.2 `UnitsToken`（LocalisationHash；prop 1660；1/1）

**含义**：64 位本地化哈希，**不是对象引用、不是字符串、不是 TRAN**。唯一值 `7944011765594013`（`0x1C39095F61379D`），6-bit 反解 `RDF_UNITS`。11 个有 `.dic` 的语言全查不到这个 hash；全库该 hash 只出现在本类与 #115035。EXE 字段注册证明它是在 **native 基类 `TCurrentElementFeedbackManager`** 上注册的（注册函数 `0xBDF8A0`，push 字符串 @ `0xBDF8C4`），不是选择子类新增。

**典型值**：唯一值 7944011765594013；选择/生产两个 manager 同值。无 .dic 条目、无它处引用。

**怎么改**：编辑器中是 `hash:<u64>`（项目 JSON 的 `$hash`）；不能写字符串，也不能写成 `@id`。因为当前值没有译文，换值前先做 T-CSFM-03（换成已有独特译文的 hash，如 `32280711575` = “KPz T-34/85M”，看选中单位时 UI 有没有出现该文字）；也可以（若测试通道能写 `.dic`）给 `7944011765594013` 补一条译文。不要用 “RDF_UNITS” 去猜文本含义。

### 3.3 `SpawnLocationFeedback`（ObjectReference；prop 1661；1/1）

**含义**：选择侧的「生成位置反馈」路径箭头。唯一值 → `TGfxDescriptorPath #113505`，`_ShortDatabaseName='GfxAirplaneMissionPath'`（top=True；16 属性；入边 1 仅本字段；闭包 6 个对象）。名字指向**飞机任务航线**。字段名 `SpawnLocationFeedback` 的 `Spawn` 提示生成/部署位置；综合看是选中单位的（飞机）路径/位置箭头；**触发时机未实测**（T-CSFM-01）。

`#113505` 的 16 个字段（本轮 dump；与 #113502 中除名字/VVD 外的 14 个值完全相同）：

| 字段 | 值 | 说明 / 备注 |
|---|---|---|
| `_ShortDatabaseName` | `"GfxAirplaneMissionPath"` | 唯一与 #113502（`GfxReinforcementPath`）不同的名字 |
| `VisibilityRange` | TRAN[58] `CommandZoneManagerProxy` | TransTableReference，不是距离 |
| `GFxInstanceDirectRenderHandler` | → `#18548` | 47 条入边的全局共享件 |
| `PlaqueSurLeSol` | `True` | 贴地牌 |
| `Color` | `(0, 255, 0, 1)` | 绿色；alpha 静态=1，另有 OpacityControlByFloat |
| `AngularPrecision` | `20.0` | 折线转角精度 |
| `VertexCountPerSection` | `3` | 每段顶点数 |
| `ViewVariantDescriptor` | → `#113506` | `TViewVariantDescriptor`：`RenderLayerName="Calque_Fleche_GD"`（与 #113503 不同对象、同值） |
| `Material` | TRAN[49] `Zoom34_Infanterie_Low` | TransTableReference |
| `Texture` | → `#113504` | `TResourceTexture`：`FileName="VirtualData:/ToutVert"`、`UsefulnessMask=81920`；**2 入边**（#113502/#113505） |
| `Width` | `1500.0` | 路径宽 |
| `ArrowLength` | `2500.0` | 箭头长 |
| `ArrowWidth` | `2500.0` | 箭头宽 |
| `EndPathShapeMode` | `2` | 末端形状枚举（2 的含义未证） |
| `SizeMultiplierHelper` | → `#18551` | 17 条入边共享件 |
| `OpacityControlByFloat` | TRAN[59] `Material_AreaFill_Deploiement` | 与 Color alpha=1 搭配，推测运行时由浮点控制透明度 |

（字段语义的具体单位/枚举数值的含义来自 [TGfxDescriptorPath 深档](TGfxDescriptorPath.md) §3 的推断；不是本轮实测。）

**怎么改**：`#113505` 本身只有一条入边，原地改标量只影响选择侧路径（但仍先备份；想回滚就 clone）。要隔离：clone `#113505` → A，改 A（如 `Color=(255,0,0,255)`、`Width=3000`、`ArrowLength=4000`），再 `#115034.SpawnLocationFeedback → A`（T-CSFM-01）。**不要原地改共享子对象** `#113504`（2 入边）、`#18548`（47）、`#18551`（17）、`#18559`（5）；要改先 clone 并在 A 里重接。不要把 #113505 和 #113502 互换（视觉参数同值，但名字和 VVD 不同）。

## 4. EXE / RTTI 证据（只读，未启动）

### 4.1 类层次（关键发现：native 基类 `TCurrentElementFeedbackManager`）

`data/orig/WarGame3.exe.orig` 的 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt` L8114–8116 + 本轮 PE 解析）：

| 类 | TD | COL | vtable | 方法数 | 直接基类 |
|---|---:|---:|---:|---:|---|
| `TCurrentSelectionFeedbackManager` | 0x1ED8750 | 0x1BB90B8 | 0x19BB798 | 24 | `TCurrentElementFeedbackManager` |
| `TCurrentElementFeedbackManager` | 0x1ED8788 | 0x1BB9168 | 0x19BB734 | 23 | `TBaseClass` |
| `TCurrentProductionFeedbackManager` | 0x1ED87C0 | 0x1BB917C | 0x19BB7FC | 24 | `TCurrentElementFeedbackManager` |

完整基链：`TCurrentSelectionFeedbackManager → TCurrentElementFeedbackManager → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。

**`TCurrentElementFeedbackManager` 不在 NDF 的 375 个类里，只在 EXE RTTI 中**（NAMESPACE：`Eugen::IA`）。这解释了为什么 NDF 里选择类有 3 个字段，而选择子类在 EXE 里只注册 1 个新字段：前两个字段来自基类。

### 4.2 类工厂 / 字段注册 / 字符串

- 工厂：`0xBDA7B0` → 基类 class 对象 `[0x204BE20]`（类名 0x19BB8B0 = `TCurrentElementFeedbackManager`）；`0xBDA910` → 选择类 `[0x204BE24]`（类名 0x19BB904 @ 0xBDA976 push）；`0xBDA860` → 生产类 `[0x204BE28]`（类名 0x19BB940 @ 0xBDA8C6 push）。
- 字段注册：`0xBDF8A0` 在 **基类** `[0x204BE20]` 上注册 `TacticalFeedbackResource`（push 0x19BB8D0 @ **0xBDF8AB**，0x68 字节）与 `UnitsToken`（push 0x19BB8EC @ **0xBDF8C4**，0x58）；`0xBDF910` 在**选择类** `[0x204BE24]` 上注册 `SpawnLocationFeedback`（push 0x19BB928 @ **0xBDF91E**，0x8C）；`0xBDF8E0` 在**生产类** `[0x204BE28]` 上注册同名 `SpawnLocationFeedback`（push @ **0xBDF8EE**，0xA4）。
- 字段名块（file 0x15BACB0 起）：`TCurrentElementFeedbackManager / TacticalFeedbackResource / UnitsToken / CORRE_SHOT / TCurrentSelectionFeedbackManager / SpawnLocationFeedback / TCurrentProductionFeedbackManager`。**`CORRE_SHOT` 不是字段**：它的唯一 xref 0xBDBC67 在共享 vtable 方法 0xBDBAB0 里，是字符串构造 + 查表（call 0x4F7780 / 0x739B60），不在字段注册函数中，NDF 也无此属性。
- `TWorldInterface.SelectionFeedbackManager` 字段名 push 在 0xBB974E（`SelectionFeedbackManager` @0x19B9F68）；`ProductionFeedbackManager` 在 0xBB9767。`TWorldInterface` 的 17 个字段里还有 `FeedbackTextManager→#115033`、`PathDrawingManager→#115032`、`ScriptZoneManagerDescriptor→#115036`、`GfxAffichageInfoCurseur→#115038` 等，不要相邻混用。

### 4.3 静态旁证与边界

- 基类 vtable 方法 `0xBDBAB0` 在 `0xBDBC21` 取 `TWorldConstantes` 单例 `[0x2036854]`、`0xBDBC2D` 读 `+0x2c = GfxTextAdjustedArtilleryShot`、`0xBDBC40` call `0x629440` 创建对象；该方法在 `TCurrentElementFeedbackManager` / `TCurrentProductionFeedbackManager` 的 vtable 中存在（[TDebugLabelDescriptor 深档](TDebugLabelDescriptor.md) §4.3 也记录了这一点）。说明这个族的方法会接触“校正炮击”调试标签资源，但与本类三字段的直接关系未见。
- **未做**：没有定位读本类三字段（native 偏移）的访问指令，没有做运行时调试；三个字段的实际消费方与触发条件仍属推测（见 §9）。
- 未发现 `TWorldInterface` 的 NDF 入边；`#115030` 是 top、0 入边的全局根。

## 5. 典型样本（只读 dump）

```text
TUIWargame2TacticalShootingFeedbacksResource #115040  (2 properties)
    CursorResource    ObjectReference -> TUITacticalShootingCursorResource #115047
    LoSResource       ObjectReference -> TUITacticalShootingLoSResource #113876

TUITacticalShootingCursorResource #115047  (摘录; 29 properties)
    CursorList        MapList[12]  {0→#115049, 1→#115050, …, 11→#115060}
    WeaponCursorList  MapList[8]   {1→#115061, 2→#115062, …, 8→#115068}
    CursorColor_Default=(255,255,117,255)  CursorColor_Invalid=(128,128,128,255)
    CursorColor_Inefficient / OutOfRange / Unseen / Blocked = (0,0,255,255)
    TextStyle_WithinRange / Bonus → #115070
    TextStyle_OutOfRange / Unseen / Invalid → #115071
    TextStyle_Blocked → #115072   ParagraphStyle → #115069
    BlinkInterval=0.5  PrecisionIndicatorWithinRange="+++++"  PrecisionIndicatorOutOfRange="-----"
    OrderValidationDuration=1.0  OrderValidationFadeDuration=1.0
    OrderValidationFadeFromColor=(255,255,255,255)
    BonusDisplayWaitDuration=0.5  BonusDisplayWriteDuration=2.0

TUITacticalShootingLoSResource #113876  (8 properties)
    VisionLineBlockedColor / VisionLineUnSeenColor / VisionLineOutOfRangeColor = (255,255,117,32)
    VisionLineInefficientColor = (249,255,117,8)
    VisionLineVisibleAndShootableColor = (255,255,117,128)
    DashedLineSize=5000.0
    RenderLayerLine=TRAN[264] CalqueArray_PointChaud
    MeshMaterialLine=TRAN[265] ArrayUI

TGfxDescriptorPath #113505  (_ShortDatabaseName="GfxAirplaneMissionPath"; 16 properties)
    VisibilityRange=TRAN[58] CommandZoneManagerProxy  Material=TRAN[49] Zoom34_Infanterie_Low
    OpacityControlByFloat=TRAN[59] Material_AreaFill_Deploiement
    Color=(0,255,0,1)  Width=1500.0  ArrowLength=2500.0  ArrowWidth=2500.0
    EndPathShapeMode=2  AngularPrecision=20.0  VertexCountPerSection=3  PlaqueSurLeSol=True
    Texture→TResourceTexture #113504 (UsefulnessMask=81920, FileName="VirtualData:/ToutVert")
    ViewVariantDescriptor→TViewVariantDescriptor #113506 (RenderLayerName="Calque_Fleche_GD")
    GFxInstanceDirectRenderHandler→#18548   SizeMultiplierHelper→#18551
```

> 完整逐字段值见 JSON `instances`/`distribution`；#113505 与 #113502 的差别只有 `_ShortDatabaseName` 和 `ViewVariantDescriptor` 的目标 id（#113506 vs #113503）。

## 6. 怎么用 / 怎么改

1. **定位（不在单位页）**：对象页走 `TWorldInterface #115030 → SelectionFeedbackManager → TCurrentSelectionFeedbackManager #115034`（三层），或直接按 id 115034 打开。它没有 debug 名，不能按名字搜索。
2. **只改选择侧的路径箭头**：在 #115034 上改 `SpawnLocationFeedback`（→ #113505）。#113505 本身入边 1（独享）——改它的标量（`Color`、`Width`、`ArrowLength`、`ArrowWidth`、`EndPathShapeMode`、`AngularPrecision`、`VertexCountPerSection`、`OpacityControlByFloat`、`PlaqueSurLeSol`）只影响选择侧；更安全是 clone #113505 再重指。
3. **共享子对象先 clone**：#113504（纹理，2 入边）、#18548（47）、#18551（17）、#18559（5）都是全局共享件；改它们必须先 clone 并在 #113505 上重接。
4. **只改选择侧准星/视线**：先 clone #115040→B，把要改的子对象（如 #115047→C）也 clone 并重接，再令 `#115034.TacticalFeedbackResource→B`；不要直接改 #115040/#115047/#113876（生产管理器 #115035 也指它们，入边 2）。
5. **UnitsToken**：`LocalisationHash` → `hash:<u64>`。现值无 .dic 条目；换值先测 T-CSFM-03。不要用 `@id`、不要写字符串。
6. **验证入口是否权威**：T-CSFM-05（clone #115034→E、改 E、仅替换 #115030.SelectionFeedbackManager→E）。不要假定 #115034 的 top 标记或对象 id 就一定是运行时的查找方式。
7. **生产侧对照**：`TCurrentProductionFeedbackManager #115035` 同构，只差 `SpawnLocationFeedback→#113502 GfxReinforcementPath`；不要混改两边的字段值。
8. **不要做**：不要删/重排 #115047 的 `CursorList`/`WeaponCursorList` 键（见 TUICursorDefinition 深档）；不要把 0xBDBAB0… 的 vtable/函数地址当数据引用；不要为了「某单位专属选择反馈」去 clone 单位（本类是全局单例，clone 单位不会复制它）。

## 7. 坑

0. **不是信息面板 / UI 面板管理器**：3 个字段没有面板描述符、文本、布局、`TGfxDescriptorInfoPanelEtiquette3D` 引用或 `TGfxDescriptor` 面板对象。实际是「战术射击反馈资源 #115040（准星 + LoS）+ 生成位置路径 #113505 + LocalisationHash UnitsToken」；不要按『信息面板 UI 管理器』的假设去找面板/文字控件（schema 与全库引用扫描为准）。
1. **不在 /unit、不是单位模块**：T-34 #19914 闭包 295 ∩ 本类 = 0；唯一入口 `TWorldInterface #115030.SelectionFeedbackManager`。
2. **唯一实例没有 debug 名**：无 `ClassNameForDebug` / `_ShortDatabaseName`，只能按 id 115034 或按链钻取。`top=True` 也不等于「有名字」「无入边」「在用」。
3. **`TacticalFeedbackResource` 的 #115040 与生产 #115035 共享**（入边 2）；#115047/#113876 等下游也共享。直接改会同时影响 selection 与 production；要隔离必须 clone 并重接。
4. **`SpawnLocationFeedback` 的 #113505 本身独享，但子对象共享**：#113504 入边 2、#18548 入边 47、#18551 入边 17、#18559 入边 5——先 clone 再改。
5. **#113505 与 #113502 逐字段同值**（16 字段中 14 个值相同），只差 `_ShortDatabaseName` 和 `ViewVariantDescriptor` 对象 id（#113506 vs #113503，值都 `Calque_Fleche_GD`）。不要用「改数值」分别控制两侧，只能改上游 manager 指针。
6. **`UnitsToken` 是 u64 不是对象/字符串**：7944011765594013 ↔ 6-bit `RDF_UNITS`；11 个语言 .dic 都没这个词条。不要填字符串、不要当显示名、不要凭名字猜文案；改了可能无效果（T-CSFM-03）。
7. **字段来自 native 基类**：`TacticalFeedbackResource`/`UnitsToken` 注册在 `TCurrentElementFeedbackManager`（只在 EXE RTTI，不在 NDF 375 类）；`SpawnLocationFeedback` 才由本子类注册。别因为类表查不到基类就以为数据丢了——NDF 是展平继承后的 3 字段。
8. **同名/近名混淆**：`TFeedbackTextManager #115033` / `TFeedbackLabelDescriptor`（屏幕浮字，另一个链）、`TSelectionModuleDescriptor`（单位可选开关）、`TSelectionDisplayOrderWargame`（图标排序）、`TUIWargame2TacticalShootingFeedbacksResource #115040`（下游资源，不是 manager）、`TCurrentProductionFeedbackManager #115035`（兄弟）。`TTacticalShootingFeedbacksResource` 只在 EXE RTTI，NDF 无实例。
9. **top 不等于根**：#115030 是 top、0 入边；#115034 也是 top、但入边 1；#115035 也是 top、入边 1。用引用扫描判断父子。
10. **名字与字段名**：`SpawnLocationFeedback` 的 `_ShortDatabaseName` 是 `GfxAirplaneMissionPath`（不是 `GfxReinforcementPath`，后者是生产侧 #113502）。看起来是飞机任务路径，但「给谁画/何时画」未实测（T-CSFM-01）。
11. **两套光标 MapList 别混**：`CursorList` 键 0–11 → `TUICursorDefinition`（硬件光标槽）；`WeaponCursorList` 键 1–8 → `TUIWeaponCursorDefinition`（软件武器光标）；键域/目标类不同（详见 TUICursorDefinition 深档）。
12. **clone 单位不会复制本类**：全局单例 + TWorldInterface 唯一；想做到「某单位专属选择反馈」没有数据面支持（除非替换全局指针并另造 manager，未测 T-CSFM-05）。
13. **schema_reference 的 meaning 只是 auto 直译**（战术反馈资源 / 单位哈希 / 生成位置反馈），不能当语义证据。`UNIT_SCHEMA.md` 的字段顺序按字母，不是声明序。
14. **`CORRE_SHOT` 不是字段**：紧挨字段名块，但 xref 0xBDBC67 是共享 vtable 方法里的字符串构造/查表；NDF 无此属性，别写进 NDF。
15. **#115030 的其它 16 个字段**（FeedbackTextManager、ProductionFeedbackManager、PathDrawingManager、ScriptZoneManagerDescriptor、GfxAffichageInfoCurseur…）是别的全局 UI 资源，不要因为都在 TWorldInterface 上就混用字段名。
16. **LoS/Cursor 的「TacticalShooting」只说明资源命名**：本类是否只在射击瞄准时用、是否同时影响选择框/兵牌信息面板，数据面看不到（§9）。

## 8. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 状态 | 一句话做法 | 看什么 / 判读 |
|---|---|---|---|
| **T-CSFM-01** | not_run | clone #113505→A，`A.Color=(255,0,0,255)`、`Width=3000`、`ArrowLength=4000`，#115034.SpawnLocationFeedback→A；进战斗选有航线的飞机、选地面单位、看生产增援（#113502 不动） | 只有选中飞机出现红色加粗箭头 → 证 `SpawnLocationFeedback` 是选中飞机任务路径/生成位置反馈且只影响选择侧；地面也出现 → 不专属飞机；无变化 → 不在此画面触发或入口不在指针（T-CSFM-05） |
| **T-CSFM-02** | not_run | clone #115040→B、clone #115047→C；C.CursorColor_Default/OutOfRange=(255,0,255,255)；B.CursorResource→C；#115034.TacticalFeedbackResource→B，生产仍指 #115040 原样；观察选择侧瞄准/超射程准星与生产侧 | 选择侧变洋红、生产不变 → #115040 被两 manager 共享，可只拆选择侧；两侧都变 → 运行时缓存了 #115047；都不变 → 颜色字段不是该场景的光标色 |
| **T-CSFM-03** | not_run | A：只把 #115034.UnitsToken 改成已有独特译文的 hash（如 32280711575 “KPz T-34/85M”），选中单位看 HUD/兵牌/信息面板/提示是否出现该文字；B（若能改 .dic）：给 7944011765594013 补译文 “RDF_UNITS_TEST” 再看 | 出现该文字 → 是 UI 标签 hash 并定位到控件；无变化 → 可能是未使用/废弃/非显示查表；报缺字典 → 引擎会查 .dic |
| **T-CSFM-04** | not_run | clone #115034→D，分别删 `SpawnLocationFeedback` / `UnitsToken` / `TacticalFeedbackResource`（或置空/指向无效），#115030.SelectionFeedbackManager→D；进战斗、选飞机/地面、瞄准、开火 | 能进且只丢对应反馈 → 字段可选、有回落；崩溃/报错 → 强依赖；替换后完全无差 → 先看 T-CSFM-05（可能不是从该指针取） |
| **T-CSFM-05** | not_run | 做 A（clone #113505→A 改红，同 T-CSFM-01）；clone #115034→E，E.SpawnLocationFeedback→A；只把 #115030.SelectionFeedbackManager→E（#115034 不动）。对照：只改 #115034.SpawnLocationFeedback→A（#115030 不动） | 只换接口指针就出现红箭头 → #115030 指针是运行时入口；必须改 #115034 才生效 → 引擎按类/按固定 id 取原单例（克隆 E 无效）；对照臂确认 A 可见 |
| **T-CSFM-06** | not_run | A：原地改 #115047.CursorColor_Invalid=(255,0,255,255)；B：原地改 #113504（纹理）不动指针；分别在选择/瞄准与生产增援场景观察 | 选择+生产两侧都变 → 证共享（A：#115040/#115047；B：#113504）；只一处变 → 共享图与静态图不符，需要重新核对 |

## 9. 未知项（open questions）

1. **`UnitsToken` 的用途**：6-bit 反解 `RDF_UNITS`，但 11 个有 .dic 的语言（各 11,992 key）全无该 hash；是缺译文/废弃 UI 键、非显示查表标识，还是只在 dev 词典？选中单位时哪里会用到？换值会显示什么？（T-CSFM-03）
2. **`SpawnLocationFeedback` 到底给谁画**：`_ShortDatabaseName=GfxAirplaneMissionPath` 指向选中飞机的任务航线；但没有找到读该字段的代码，出现时机（选中/悬停/下令/返航/部署）未知。（T-CSFM-01）
3. **`TacticalFeedbackResource` 的精确影响面**：这套准星 + LoS 资源是否也用于选择框、兵牌信息面板、移动路径或别的选择态提示？是常驻还是只在某个控制器模式被取用？
4. **运行时如何找这个 manager**：按 `TWorldInterface.SelectionFeedbackManager` 指针、按类首个/顶层对象，还是缓存对象 id #115034？clone 后替换接口指针是否生效？（T-CSFM-05）
5. **为什么选择/生产共用 #115040 与同一 UnitsToken**：是设计上的共享资源，还是 native 基类 `TCurrentElementFeedbackManager` 的默认值？拆开后有什么可观察变化？（T-CSFM-02）
6. **native 基类 `TCurrentElementFeedbackManager`（不在 NDF 375 类）的完整职责**：它还有哪些 NDF 不可见字段/行为？其 vtable 方法 0xBDBAB0 读 `GfxTextAdjustedArtilleryShot` 并创建对象，这一支是否与选择/生产反馈相关？
7. **`CORRE_SHOT` 字符串**（xref 0xBDBC67，在共享 vtable 方法 0xBDBAB0 内使用）属于哪个系统？和本类有没有语义联系（如校正射击反馈）？
8. **缺少/置空三字段任一是否崩溃或有回落**（T-CSFM-04）？删整个 manager 或把 `#115030.SelectionFeedbackManager` 置空会怎样？
9. **在战术战斗之外**（回放、观战、菜单、战役）是否也使用本类？NDF 给不出证据。
10. **两套光标 MapList 的键枚举**（CursorList 0–11、WeaponCursorList 1–8 各自的状态含义）与运行时如何选 key——见 TUICursorDefinition 深档；本轮未新增证据。

## 10. 来源 / 复现

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段规格）、§3（只读规则）；`data/reports/schema_reference.json`（TCurrentSelectionFeedbackManager L25041 起；TCurrentProductionFeedbackManager L25085 起；TWorldInterface 引用）。`docs/UNIT_SCHEMA.md` L592–593；`docs/modules/DEEP_COVERAGE.md` L276/278。
- 深档：[TGfxDescriptorPath](TGfxDescriptorPath.md)（§3.2/§4.1/§4.4：113502/113505 同值、入边、共享纹理）、[TViewVariantDescriptor](TViewVariantDescriptor.md) L105–106、[TUICursorDefinition](TUICursorDefinition.md)（§1–§2、§7）、[TUIWeaponCursorDefinition](TUIWeaponCursorDefinition.md)、[TTextStyle](TTextStyle.md) L254/292/300、[TResourceTexture](TResourceTexture.md) L50/55/94/170–172、[TParagraphStyle](TParagraphStyle.md) L136–137、[TFeedbackLabelDescriptor](TFeedbackLabelDescriptor.md) L335、[TDebugLabelDescriptor](TDebugLabelDescriptor.md) L322–326、[TSelectionModuleDescriptor](TSelectionModuleDescriptor.md) L187、[TResourceDescriptorTextureAnimation](TResourceDescriptorTextureAnimation.md) L15–16、[TGFxInstanceDirectRenderHandler](TGFxInstanceDirectRenderHandler.md) L78–79。
- 规范/旧浅层：`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4、§6；`docs/modules/00-overview.md`、`03-visual.md`、`05-identity-logic.md`、`docs/UNIT_AUTHORING_GUIDE.md` —— grep `Feedback|反馈` **0 命中**（旧资料未覆盖本类）。
- 社区仓库：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/interface.md`（38 行，通读；只讲 UI 坐标/颜色/文字，无本类）；整个 parameters/ 与 `archive/research/rd_mod-src/development/docs/` grep `FeedbackManager|SelectionFeedback|Feedback|UnitsToken` 无本类字段级资料（rd_mod DATA_MODEL.md L285 仅标签汇总）。
- 旧审计：`archive/shelved/bigmek_data/schema/component_audit.json`（count 1 / sample 115034 / prop_count 3 / documented 0 / missing 3）。
- 哈希：`archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Util/Utils.cs` L112–138（CreateLocalisationHash 6-bit；用于反解 `RDF_UNITS`）。
- EXE/RTTI：`data/orig/WarGame3.exe.orig`（只读 pefile/capstone；SHA-256 `FE70E785…ECDE`）；`archive/shelved/reverse_engineering/re_rtti.txt` L7952–7959、L8000–8001、L8114–8116；`re_xrefs.pkl`（0x19BB904/0x19BB8D0/0x19BB8EC/0x19BB928 的 xref）。
- Web（2026-12-22）：搜索 `"TCurrentSelectionFeedbackManager"`、`"TCurrentElementFeedbackManager"`、`"RDF_UNITS" wargame`、`"SpawnLocationFeedback" "TacticalFeedbackResource"`、`"TUIWargame2TacticalShootingFeedbacksResource"` —— 无字段级命中（仅通用页，未采信）。
- 复现（只读）：`python core\ndf_explore.py props TCurrentSelectionFeedbackManager`；`python core\ndf_explore.py object 115034 --depth 3`；`python core\ndf_explore.py object 115040 --depth 2`；`python core\ndf_explore.py object 113505 --depth 2`；再用 `%TEMP%` 脚本做全库 ObjectReference 反扫 / 闭包 / 哈希扫描（见 JSON 的 evidence）。未改 `data/ndf/everything.ndfbin`。
