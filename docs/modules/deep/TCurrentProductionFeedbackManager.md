# TCurrentProductionFeedbackManager · 当前生产反馈管理器

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-prodfeedback` · 状态 **needs_test** · 置信度 **推测**（结构 / 计数 / 引用 / EXE 只读重算与反汇编为确定；三个字段的运行时表现未实测）
>
> 机器可读版：[`data/modules/deep/TCurrentProductionFeedbackManager.json`](../../../data/modules/deep/TCurrentProductionFeedbackManager.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…D2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top）；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig`（30,103,040 B；只读 RTTI/字段注册/反汇编）；既有深档 `docs/modules/deep/`。**本次没有启动游戏、没有改 NDF、没有改游戏文件。**
>
> 同批兄弟档：[TCurrentSelectionFeedbackManager.md](TCurrentSelectionFeedbackManager.md)（选择侧 #115034，可与本档对照阅读）。

## 0. 一句话

**全库唯一的「当前生产反馈管理器」#115035**：只被全局根 `TWorldInterface #115030.ProductionFeedbackManager` 这一条入边指向；只声明三个字段——与选择管理器共享的战术射击反馈资源 `TacticalFeedbackResource → TUIWargame2TacticalShootingFeedbacksResource #115040`、全类同值的 LocalisationHash `UnitsToken`（6-bit 反解 `RDF_UNITS`，无任何 `.dic` 译文）、以及生产侧独占的路径箭头 `SpawnLocationFeedback → TGfxDescriptorPath #113502`（`_ShortDatabaseName=GfxReinforcementPath`）。它不是单位模块（T-34 闭包 0 交集），与选择管理器 #115034 同构：共用 #115040 与 UnitsToken，只差路径对象（#113502 vs #113505）。

> **先纠正一个常见误解**：本类不是「生产数值 / 生产队列管理器」——3 个字段里没有生产成本、时间、单位列表或队列数组；以 schema 为准，它接的是「战术射击反馈资源 + 生成位置路径 + 单位 token」三件 UI 资源。

## 1. 在对象图里的位置（唯一实例）

```text
TWorldInterface #115030   (top=True；0 入边；17 属性；class_id 297；全库 1 个)
 ├─ FeedbackTextManager        → TFeedbackTextManager #115033          （屏幕浮字，另一条链）
 ├─ SelectionFeedbackManager   → TCurrentSelectionFeedbackManager #115034   （兄弟）
 └─ ProductionFeedbackManager  → TCurrentProductionFeedbackManager #115035  ← 本类 (top=True；入边 1)

TCurrentProductionFeedbackManager #115035  (class_id 302；3 字段；无 ClassNameForDebug / _ShortDatabaseName)
 ├─ TacticalFeedbackResource  → TUIWargame2TacticalShootingFeedbacksResource #115040   [共享：入边 2]
 │      ├─ CursorResource → TUITacticalShootingCursorResource #115047  (29 属性)
 │      │     ├─ CursorList       12 槽 #115049–#115060（键 0–11） → TUICursorDefinition
 │      │     ├─ WeaponCursorList  8 槽 #115061–#115068（键 1–8）  → TUIWeaponCursorDefinition
 │      │     ├─ 6 × CursorColor_* / 3 × TextStyle_* / ParagraphStyle #115069
 │      │     └─ BlinkInterval=0.5、PrecisionIndicator*、OrderValidation*、BonusDisplay*
 │      └─ LoSResource    → TUITacticalShootingLoSResource #113876  (8 属性：5×VisionLine*Color、DashedLineSize=5000、TRAN 264/265)
 ├─ UnitsToken               LocalisationHash 7944011765594013 = 0x1C39095F61379D（6-bit → "RDF_UNITS"；无 .dic 条目）
 └─ SpawnLocationFeedback   → TGfxDescriptorPath #113502 "GfxReinforcementPath" (16 属性；入边 1)
        ├─ Texture → TResourceTexture #113504 "VirtualData:/ToutVert"            [共享：入边 2]
        ├─ ViewVariantDescriptor → TViewVariantDescriptor #113503 "Calque_Fleche_GD"
        ├─ GFxInstanceDirectRenderHandler → TGFxInstanceDirectRenderHandler #18548   [47 入边]
        ├─ SizeMultiplierHelper → TPathAndArrowSizeMultiplierHelper #18551          [17 入边]
        ├─ VisibilityRange=TRAN[58]、Material=TRAN[49]、OpacityControlByFloat=TRAN[59]
        └─ Color=(0,255,0,1)、Width=1500、ArrowLength=2500、ArrowWidth=2500、EndPathShapeMode=2 …

兄弟：TCurrentSelectionFeedbackManager #115034
 ├─ TacticalFeedbackResource → #115040（同一个对象）
 ├─ UnitsToken               = 7944011765594013（同值）
 └─ SpawnLocationFeedback    → TGfxDescriptorPath #113505 "GfxAirplaneMissionPath"（与 #113502 逐字段同值）
```

- **类 / 实例**：class_id **302**；实例恰 **1** 个 `#115035`，`top=True`，无调试名。全库 30,258 个 top 对象之一。
- **入边**：全库递归扫描（含 List / MapList / Map 内的 ObjectReference）只有 **1** 条，来自 `TWorldInterface #115030.ProductionFeedbackManager`。`#115030` 自身 0 入边、top=True、17 属性，是全局根。
- **出边**：2 条 ObjectReference（`→#115040`、`→#113502`），没有 List/Map 容器字段。
- **闭包**：`#115035` 起 52 个对象；`#115040` 起 45 个；`#113502` 起 6 个；`#115030` 起 18,364 个；`#115034` 起 52 个（与本类交集 49，差 3↔3，见 §2.4）。**T-34 #19914 的前向闭包 295 个对象与本类交集 0**。
- **不在任何单位链**：`/unit` 里找不到它；入口只能是 `TWorldInterface → ProductionFeedbackManager`（或直接按 id 115035 打开）。`data/editor/project.json` 搜 `115035` 0 命中（当前工程未收录）。

## 2. 全库数据画像

### 2.1 声明属性（正好 3 个，全部填充）

| # | 属性 | prop_id | NDF 类型 | EXE 偏移 | 填充 | 唯一实例值 |
|---:|---|---:|---|---:|---:|---|
| 1 | `TacticalFeedbackResource` | 1662 | ObjectReference | +0x68（基类注册） | 1 / 1 | → `TUIWargame2TacticalShootingFeedbacksResource #115040` |
| 2 | `UnitsToken` | 1663 | LocalisationHash | +0x58（基类注册） | 1 / 1 | `7944011765594013`（`0x1C39095F61379D`） |
| 3 | `SpawnLocationFeedback` | 1664 | ObjectReference | +0xA4（生产子类注册） | 1 / 1 | → `TGfxDescriptorPath #113502`（`GfxReinforcementPath`） |

- 本表是 **NDF 声明顺序**；`data/reports/schema_reference.json` L25085–25128 的 3 条按字母序（SpawnLocationFeedback, TacticalFeedbackResource, UnitsToken），不是语义顺序。
- 实例恰有这 3 个 prop（3/3），**没有** `ClassNameForDebug`、`_ShortDatabaseName`、第 4 个属性，也没有空对象。
- 与 schema_reference 的 `TCurrentProductionFeedbackManager` 条目（objects 1；3 props；`used=1 total=1 fill=1.0`；samples `-> TGfxDescriptorPath`、`-> TUIWargame2TacticalShootingFeedbacksResource`、`hash 7944011765594013`）逐项一致。schema 的 meaning（「战术反馈资源 / 单位哈希 / 生成位置反馈」）只是 auto 直译。
- 字段来源：EXE 里 `TacticalFeedbackResource`、`UnitsToken` 注册在 **native 基类** `TCurrentElementFeedbackManager`（`[0x204BE20]`）上，`SpawnLocationFeedback` 才由生产子类（`[0x204BE28]`）注册。基类不在 NDF 的 375 类里；NDF 的 3 个字段是展平继承后的结果（详见 §4）。

### 2.2 唯一实例原样 dump

```text
TCurrentProductionFeedbackManager #115035  (3 properties set)
    TacticalFeedbackResource                   ObjectReference -> TUIWargame2TacticalShootingFeedbacksResource #115040
    UnitsToken                                 LocalisationHash 7944011765594013
    SpawnLocationFeedback                      ObjectReference -> TGfxDescriptorPath #113502
```

### 2.3 入边 / 出边 / 共享 / 闭包

| 项目 | 结果 |
|---|---|
| 入边总数 | **1**（`TWorldInterface #115030.ProductionFeedbackManager` → #115035） |
| 指向本类的类/字段 | 仅 `TWorldInterface.ProductionFeedbackManager`（TWorldInterface class_id 297 的 1 个字段；#115030 0 入边） |
| 本类对象被共享？ | 否（唯一实例，恰 1 条入边） |
| 出边 | 2 条 ObjectReference；distinct 目标 2 个（#115040、#113502） |
| 值层共享 | `TacticalFeedbackResource` 目标 #115040 被 #115035 与 #115034 共用（入边 2）；`UnitsToken` 与 #115034 同值（全库该 hash 只出现 2 次）；`SpawnLocationFeedback` 目标 #113502 **不**被别的对象引用（入边 1） |
| 下游共享件 | #113504 入边 2（#113502/#113505）；#18548 入边 47；#18551 入边 17；#18559 入边 5；#115040 入边 2；#115047 入边 1；#113876 入边 1 |
| 反向闭包 | 仅 `TWorldInterface #115030`（自身 0 入边） |
| 正向闭包（#115035） | **52** 个对象：TUICursorDefinition 12、TUIWeaponCursorDefinition 8、TMouseCursorAnimationSoftware 8、TUIResourceTexture 8、TTextStyle 3，其余 13 个 singleton（见 §2.6） |
| T-34 #19914 可达性 | **不可达**（闭包 295 ∩ 本类 = 0） |
| top 标志 | #115035/#115030/#115034/#115040/#113502/#113505/#113504/#113876/#18548/#18551/#18559=True；#115047/#113503/#113506=False（top 不是「无入边根」的同义词，TOPO 共 30,258 个 top） |

### 2.4 与兄弟类 #115034 的逐字段比较

| 字段 | `TCurrentProductionFeedbackManager #115035`（本类 · 生产） | `TCurrentSelectionFeedbackManager #115034`（兄弟 · 选择） | 共享？ |
|---|---|---|---|
| `TacticalFeedbackResource` | → #115040 | → #115040 | **同一对象**（入边 2） |
| `UnitsToken` | 7944011765594013 | 7944011765594013 | 同值（都在基类注册） |
| `SpawnLocationFeedback` | → #113502 `GfxReinforcementPath` | → #113505 `GfxAirplaneMissionPath` | 两个对象；16 字段中 14 个值相同 |

- 两个 manager 的闭包都是 52 个；`#115035` 独有 3 个 = `{#115035, #113502, #113503}`，`#115034` 独有 3 个 = `{#115034, #113505, #113506}`，交集 49。
- `#113502` 与 `#113505` 只差 `_ShortDatabaseName`（`GfxReinforcementPath` vs `GfxAirplaneMissionPath`）和 `ViewVariantDescriptor` 指的对象（#113503 vs #113506；二者 `RenderLayerName` 都是 `Calque_Fleche_GD`）。其余 14 个字段逐值相同（见 §3.3 表）。
- `#113504`（`VirtualData:/ToutVert`）同时被 #113502 / #113505 引用 → 改纹理路径会同时影响生产/选择两条箭头。

### 2.5 `UnitsToken`：LocalisationHash，不是对象

- 值 `7944011765594013` = `0x1C39095F61379D`。按 moddingSuite `CreateLocalisationHash` 的 **6-bit 打包**（0-9→1..10、A-Z→11..36、`_`→37、a-z→38..63）反解得到 9 个字符：**`RDF_UNITS`**（6-bit 组 28,14,16,37,31,24,19,30,29；编码往返一致）。9 组需要 `maxSize ≥ 9`，而该函数默认 `maxSize=8`——用默认参数无法生成它。
- **所有 `.dic` 都没有**：对 11 个受支持语言（us / fr / ger / spa / ita / pol / ru / ukr / jpn / kor / tc）的 `.dic` 扫描（每语言约 325 个文件、11,992 个 key），`7944011765594013` 全部查无。其余 10 个语言代码没有 `.dic` 文件。
- 全库 126,019 对象的 LocalisationHash 值扫描：该 hash 只出现 **2 次**——`#115034.UnitsToken` 与 `#115035.UnitsToken`。不在任何其它类/字段。
- 所以：**它是生产/选择共用的一个哈希值，6-bit 名字是 RDF_UNITS；但没有任何可读译文、没有直接可见的用途。** 是缺译文的 UI 标签、废弃键，还是非显示的标识，数据面分不出（T-CPFM-03）。
- EXE 侧：注册在 native 基类（push 偏移 0x58 @`0xBDF8C0`，name @`0xBDF8C4`）；base ctor `0xBD6430` 用 `0x4F77C0` 清零这 8 字节。除 ctor 初始化外，**没有找到** manager 内部读 +0x58 的指令（不代表运行时不用，可能经通用属性系统读取）。

### 2.6 闭包按类（从 #115035 起，52 个）

| 类 | 数量 |
|---|---:|
| `TUICursorDefinition` | 12（#115049–#115060） |
| `TUIWeaponCursorDefinition` | 8（#115061–#115068） |
| `TMouseCursorAnimationSoftware` | 8（#115073–#115080） |
| `TUIResourceTexture` | 8（#115081–#115088） |
| `TTextStyle` | 3（#115070–#115072） |
| `TMouseCursorAnimation` / `TResourceDescriptorTextureAnimation` / `THelperVisibility` / `TUITacticalShootingLoSResource` / `TCurrentProductionFeedbackManager` / `TResourceTexture` / `TGfxDescriptorPath` / `TViewVariantDescriptor` / `TUIWargame2TacticalShootingFeedbacksResource` / `TUITacticalShootingCursorResource` / `TGFxInstanceDirectRenderHandler` / `TPathAndArrowSizeMultiplierHelper` / `TParagraphStyle` | 各 1 |

### 2.7 下游共享件（别原地改）

| 对象 | 类 | 入边 | top |
|---|---|---:|---|
| #115040 `TacticalFeedbackResource` 目标 | TUIWargame2TacticalShootingFeedbacksResource | **2**（本类 + #115034） | True |
| #115047 | TUITacticalShootingCursorResource | 1（只经 #115040） | False |
| #113876 | TUITacticalShootingLoSResource | 1（只经 #115040） | True |
| #113504 `Texture` 目标 | TResourceTexture（`VirtualData:/ToutVert`） | **2**（#113502/#113505） | True |
| #18548 | TGFxInstanceDirectRenderHandler | **47** | True |
| #18551 | TPathAndArrowSizeMultiplierHelper | **17** | True |
| #18559（经 #18551） | THelperVisibility | **5** | True |

> 要改任一共享件（#115040/#115047/#113876/#113504/#18548/#18551/#18559）先 clone 并在引用它的对象上重接；否则会波及选择管理器、其它路径或别的全局 UI。

## 3. 三个声明属性逐条

### 3.1 `TacticalFeedbackResource`（ObjectReference；prop 1662；偏移 +0x68；1/1）

- **它是什么**：生产侧「当前元素战术射击反馈资源」的指针。EXE 把它注册在基类 `TCurrentElementFeedbackManager`（`[0x204BE20]`，工厂 `0xBDA7B0`）；注册函数 `0xBDF8A0` 先 `push 0x68 @0xBDF8A7`、再 `push name 0x19BB8D0 @0xBDF8AB`，构造器 `0xBD45C0` 把 `[prop+0xC]=0x68`。所以 NDF 的生产类、选择类里都出现这个同名字段。
- **指向什么**：`#115040` `TUIWargame2TacticalShootingFeedbacksResource`（top=True，class_id 307，恰 1 个，2 字段）：
  - `CursorResource → #115047 TUITacticalShootingCursorResource`（29 字段）：`CursorList` 12 槽（键 0–11 → #115049–#115060 `TUICursorDefinition`）、`WeaponCursorList` 8 槽（键 1–8 → #115061–#115068 `TUIWeaponCursorDefinition`）、6 个 `CursorColor_*`、3 个 `TextStyle_*`（#115070–#115072）、`ParagraphStyle #115069`、`BlinkInterval=0.5`、`PrecisionIndicatorWithinRange='+++++'` / `OutOfRange='-----'`、`OrderValidationDuration=1.0` / `FadeDuration=1.0` / `FadeFromColor=(255,255,255,255)`、`BonusDisplayWaitDuration=0.5` / `WriteDuration=2.0`。
  - `LoSResource → #113876 TUITacticalShootingLoSResource`（8 字段，top=True）：`VisionLineBlockedColor` / `UnSeenColor` / `OutOfRangeColor=(255,255,117,32)`、`VisionLineInefficientColor=(249,255,117,8)`、`VisionLineVisibleAndShootableColor=(255,255,117,128)`、`DashedLineSize=5000.0`、`RenderLayerLine=TRAN[264] CalqueArray_PointChaud`、`MeshMaterialLine=TRAN[265] ArrayUI`。
- **静态消费证据**：基类访问器 `0xBDB500`（call 点 `0xBDD81A`、`0xBE237F`、`0xBE2917`、`0xBE3237`、`0xBE332A`）在 `+0x6C==0` 时取 `[esi+0x68]`，经 `0x629440`（`mov eax,[ecx]; jmp [eax+0x28]`）调用 `#115040` vtable `0x1A1E5E0` 的 slot10 `0x1303870`。该函数分配 0xB4 字节的 **运行时对象** `TUIWargame2TacticalShootingFeedbackProxy`（vtable `0x1A1E5B0`，+0x98 存 resource 指针），结果缓存进 manager `+0x6C`；之后读 proxy `+0x30`、`+0x90`、`+0x95`。→ 这是 manager 真正使用的「战术反馈 proxy」入口，不是 #115040 本身。
- **怎么改**：只改生产侧 → clone `#115040` → B；clone 想改的 `#115047` / `#113876`（及其内部共享件），把 B 的 `CursorResource` / `LoSResource` 重接；再 `#115035.TacticalFeedbackResource → B`。若只改颜色，可只 clone `#115047` 改 `CursorColor_*`，重接 B.CursorResource。**不要原地改 #115040/#115047/#113876**（选择管理器 #115034 也在用）。两套 MapList 的键域不同，不要互相套/重建 key。

### 3.2 `UnitsToken`（LocalisationHash；prop 1663；偏移 +0x58；1/1）

- **类型与值**：`LocalisationHash`（u64，NDF 0x1D）。唯一值 `7944011765594013` = `0x1C39095F61379D`。6-bit 反解为 `RDF_UNITS`（见 §2.5）。不是对象引用、不是 TableString、不是 TRAN，也不能写成 `@id`。
- **填充**：1/1；与选择 #115034 同值；全库该 hash 只在这两个字段出现。
- **来源**：基类注册（push 偏移 0x58 @`0xBDF8C0`，name @`0xBDF8C4`，构造 `0x722E70`，`[prop+0xC]=0x58`）；base ctor `0xBD6430` 用 `0x4F77C0` 清 8 字节。NDF 里它是基类展平字段。
- **怎么改**：`hash:<u64>`（project 的 `$hash`）。`7944011765594013` 在 11 个语言的 `.dic` 都无译文，改它之前先做 **T-CPFM-03**；不要凭 `RDF_UNITS` 猜中文文案。若只想找显示位置，可用已有独特译文的 hash 探针（如 `32280711575` = `KPz T-34/85M`）。未找到读 +0x58 的 manager 内部指令，所以实测才是唯一确认途径。

### 3.3 `SpawnLocationFeedback`（ObjectReference；prop 1664；偏移 +0xA4；1/1）

- **它是什么**：生产侧「生成位置反馈」路径描述符指针。EXE 注册函数 `0xBDF8E0`，在生产类 class 对象 `[0x204BE28]` 上 `push 0xA4 @0xBDF8E7` / `push name 0x19BB928 @0xBDF8EE`，构造 `0xA6D400`；`[prop+0xC]=0xA4`。该字段只在生产子类注册（选择类在 #115034 用同名字段，偏移 0x8C，指 #113505）。
- **指向什么**：`#113502 TGfxDescriptorPath`，`_ShortDatabaseName='GfxReinforcementPath'`（top=True，16 字段，class_id 46）：

| 字段 | 值 | 说明（来自 TGfxDescriptorPath 深档） |
|---|---|---|
| `VisibilityRange` | TRAN[58] `CommandZoneManagerProxy` | 可见层 / pass |
| `GFxInstanceDirectRenderHandler` | → #18548 | 47 入边共享件 |
| `PlaqueSurLeSol` | True | 地面贴片（推测） |
| `Color` | (0, 255, 0, 1) | alpha=1，配 OpacityControlByFloat 使用 |
| `AngularPrecision` | 20.0 | 细分角度（推测） |
| `VertexCountPerSection` | 3 | 三角截面 |
| `ViewVariantDescriptor` | → #113503 (`Calque_Fleche_GD`) | 渲染层 |
| `Material` | TRAN[49] `Zoom34_Infanterie_Low` | |
| `Texture` | → #113504 (`VirtualData:/ToutVert`, UsefulnessMask=81920) | 绿色贴图；共享入边 2 |
| `Width` | 1500.0 | 条带宽（世界单位） |
| `ArrowLength` | 2500.0 | 箭头头长 |
| `ArrowWidth` | 2500.0 | 箭头头宽 |
| `EndPathShapeMode` | 2 | 末端形状枚举（未证） |
| `SizeMultiplierHelper` | → #18551 | 17 入边共享件 |
| `OpacityControlByFloat` | TRAN[59] `Material_AreaFill_Deploiement` | 与 alpha=1 搭配 |
| `_ShortDatabaseName` | `GfxReinforcementPath` | 名字元数据 |

- **与 #113505 比较**：#113505 `GfxAirplaneMissionPath` 16 字段里 14 个值完全同；只差 `_ShortDatabaseName` 和 `ViewVariantDescriptor`（#113503 vs #113506，二者 RenderLayerName 都是 `Calque_Fleche_GD`）。#113504 的 2 条入边正是 #113502 与 #113505。
- **生产专用静态消费者**：`0xBD7CB0`（非 vtable 项；只有 `0xC00A06`、`0xC026CC` 两处 `call`）先检查 `byte [ebx+0x70]`（共享初始化器 `0xBDBAB0` 把 `word [0x70]` 置 `0x0101`）；在 `[ebx+0xA8]==0` 时读 `[ebx+0xA4]`（本字段）并送 `0x629440`（→ `[descriptor vtable+0x28]`，生成运行时路径实例），返回值存 `+0xA8`；随后把 `[ebp+0x7C]` 字节写 `+0xAC`。函数还使用 base 的 `+0x0C/+0x14/+0x48/+0x4C/+0x70` 与 `+0x90`。`production dtor 0xBD78A0` 释放 `+0xA4`；`vtable slot12 0xBD9540` 释放 `+0xA8`、清 `+0x6C`；若 `byte[+0x70]` 非 0 另置 `+0x80=0`、`+0x84/+0x88/+0x8C=+inf`、`+0xA0=0`；`+0x90=0`。
- **怎么改**：`#113502` 本身入边只有 1（独享），可原地改标量（Color/Width/ArrowLength/ArrowWidth/EndPathShapeMode/AngularPrecision/VertexCountPerSection/OpacityControlByFloat/PlaqueSurLeSol）；要隔离 → clone #113502 → A、改 A、`#115035.SpawnLocationFeedback → A`。**别原地改** #113504（2 入边）、#18548（47）、#18551（17）、#18559（5）。不要改 #113503 的 `RenderLayerName` 猜层名（只能是 scene.ndfbin 里真实存在的 `Calque_Fleche_GD`）；不要把 #113502 与 #113505 互换。验证角色跑 T-CPFM-01。

## 4. EXE / RTTI 证据（只读，未启动）

### 4.1 类层次（关键发现：native 基类 `TCurrentElementFeedbackManager`）

`data/orig/WarGame3.exe.orig` 的 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt` L8114–8116 + 本轮 PE 解析）：

| 类 | TD | COL | vtable | 方法数 | 直接基类 |
|---|---:|---:|---:|---:|---|
| `TCurrentSelectionFeedbackManager` | 0x1ED8750 | 0x1BB90B8 | 0x19BB798 | 24 | `TCurrentElementFeedbackManager` |
| `TCurrentElementFeedbackManager` | 0x1ED8788 | 0x1BB9168 | 0x19BB734 | 23 | `TBaseClass` |
| `TCurrentProductionFeedbackManager` | 0x1ED87C0 | 0x1BB917C | 0x19BB7FC | 24 | `TCurrentElementFeedbackManager` |

完整基链（production）：`TCurrentProductionFeedbackManager → TCurrentElementFeedbackManager → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。

**`TCurrentElementFeedbackManager` 不在 NDF 的 375 个类里，只在 EXE RTTI 中**（命名空间 `Eugen::IA`）。这解释了为什么 NDF 里生产类有 3 个字段，而生产子类在 EXE 里只注册 1 个新字段：前两个字段（+0x68、+0x58）来自基类。

### 4.2 类工厂 / 字段注册 / 字符串

- 工厂：`0xBDA7B0` → 基类 class 对象 `[0x204BE20]`（size 0x80，类名 0x19BB8B0 = `TCurrentElementFeedbackManager`）；`0xBDA910` → 选择类 `[0x204BE24]`（size 0x98，类名 0x19BB904 @ 0xBDA976 push）；`0xBDA860` → 生产类 `[0x204BE28]`（size 0xB0，构造/factory 0xBDDA80，类名 0x19BB940 @ 0xBDA8C6 push，parent `[0x204BE20]`）。
- 字段注册：`0xBDF8A0` 在 **基类** `[0x204BE20]` 上注册 `TacticalFeedbackResource`（name push @0xBDF8AB，偏移 0x68，构造 0xBD45C0）与 `UnitsToken`（name @0xBDF8C4，偏移 0x58，构造 0x722E70）；`0xBDF8E0` 在**生产类** `[0x204BE28]` 上注册 `SpawnLocationFeedback`（name @0xBDF8EE，偏移 0xA4，构造 0xA6D400）；`0xBDF910` 在**选择类** `[0x204BE24]` 上注册同名偏移 0x8C。偏移由三个属性构造器写 `[prop+0xC] = arg10 − arg0C` 得到。
- 字段名块（file 0x15BACB0 起）：`TCurrentElementFeedbackManager / TacticalFeedbackResource / UnitsToken / CORRE_SHOT / TCurrentSelectionFeedbackManager / SpawnLocationFeedback / TCurrentProductionFeedbackManager`。**`CORRE_SHOT` 不是字段**：唯一 xref 0xBDBC67 在共享 vtable 方法 0xBDBAB0 里（字符串构造/查表 0x4F7780 / 0x739B60），不在字段注册函数中，NDF 也无此属性。
- `TWorldInterface.ProductionFeedbackManager` 字段名 push 在 0xBB9767（`ProductionFeedbackManager` @0x19B9F84），偏移 **+0x68**；`SelectionFeedbackManager` 在 0xBB974E（@0x19B9F68），偏移 **+0x64**。TWorldInterface 的 17 个字段里还有 `FeedbackTextManager→#115033`、`PathDrawingManager→#115032`、`ScriptZoneManagerDescriptor→#115036`、`GfxAffichageInfoCurseur→#115038` 等，不要相邻混用。

### 4.3 构造 / 运行时状态 / vtable

- **production factory `0xBDDA80`**：取 `[0x204BE28]` 分配 0xB0 → 调 base ctor `0xBD6430` → 写 vtable `0x19BB7FC`（`0xBDDACF`）→ 初始化 `+0x80=0`、`+0x84/+0x88/+0x8C=+inf`、`+0x90=0`、`+0x94=0`、`+0x9C=0`、`+0xA0=0`、`+0xA4=0`、`+0xA8=0`、`+0xAC byte=0`。
- **base ctor `0xBD6430`**：写 base vtable `0x19BB734`；`+0x0C..+0x14=+inf`、`+0x18=0`、`+0x1C..+0x24=+inf`、`+0x28=0`、`+0x2C word=0`、`+0x30..+0x38=+inf`、`+0x3C=0`、`+0x40=0`、`+0x48=0`/`+0x4C=0`/`+0x50=0`、`+0x58`（UnitsToken）用 `0x4F77C0` 清零、`+0x60..+0x7C=0`（含 `+0x68` TacticalFeedbackResource、`+0x6C` proxy 缓存）。
- **base dtor `0xBD7110` 释放 `+0x68` refptr；production dtor `0xBD78A0` 释放 `+0xA4`。**
- **vtable `0x19BB7FC`（24 项）**：`[0]0xBD78A0 [1]0x5690B0 [2]0xBAE1E0 [3]0x557690 [4]0x55AB50 [5]0x55AC80 [6]0x530B30 [7]0x5A0F10 [8]0x55D5D0 [9]0x563B90 [10]0xBDBAB0 [11]0xBDFCE0 [12]0xBD9540 [13]0xBE4930 [14]0xBE3140 [15]0xBE3790 [16]0x4DC620 [17]0xBDD0A0 [18]0xBDD060 [19]0xBDCF00 [20]0xBDB2D0 [21]0xBDB5C0 [22]0x57A260 [23]0xBE1DB0`。base 有 23 项，production 多 1 项并覆盖若干槽；两者共享 slot10/11（0xBDBAB0 / 0xBDFCE0）。
- **共享初始化器 `0xBDBAB0`**（base 与 production 的 vtable slot10 相同；selection slot10 `0xBDBD10` 在 `0xBDBD36` call 它）：`0xBDBAE3` 起分配 `+0x78/+0x7C`（0x34 字节对象）与 `+0x3C/+0x60/+0x64`；`0xBDBC21` 取 TWorldConstantes `[0x2036854]`、`+0x2C = GfxTextAdjustedArtilleryShot`，`0xBDBC40` 调 `0x629440`；`0xBDBC67` 用 `CORRE_SHOT` 字符串构造/查表。这是共享的初始化逻辑，**不能**据此把 CORRE_SHOT / GfxTextAdjustedArtilleryShot 当成这三个字段之一。

### 4.4 静态消费链与边界

- **`SpawnLocationFeedback`（+0xA4）确实被生产函数消费**：`0xBD7CB0` → `0x629440` → `[descriptor vtable+0x28]` → 运行时路径实例 → `+0xA8`；并写 `+0xAC`。这是本档最直接的「字段→运行时对象」证据。该函数只被 `0xC00A06`、`0xC026CC` 两处调用（xref 索引），不是 vtable 项。
- **`TacticalFeedbackResource`（+0x68）确实被基类访问器消费**：`0xBDB500` → `0x629440` → `#115040` vtable slot10 `0x1303870` → 0xB4 字节 `TUIWargame2TacticalShootingFeedbackProxy`（vtable `0x1A1E5B0`，+0x98 存 resource）→ 缓存 `+0x6C`。`0xBDB500` 的 5 个 call 点见 §3.1。
- **`UnitsToken`（+0x58）**：未找到 manager 内部直接读它的指令（base ctor 清零除外）；用途未证（T-CPFM-03）。
- **未定位 TWorldInterface.ProductionFeedbackManager 的运行时读取点**：只读静态代码没有找到明确从 WorldInterface 偏移 +0x68 取该指针并调用的路径；它是 NDF 唯一入边，运行时可能经通用属性系统/缓存/对象 id 获取（T-CPFM-05）。
- **vtable 方法**：本档只确认了地址/继承关系，没有对 24 个函数的语义逐个反编译命名；除 `0xBDBAB0`（初始化）、`0xBD9540`（清 +0xA8/+0x6C）、`0xBD7CB0`（+0xA4 消费者）、`0xBDB500`（+0x68 消费者）外，其余槽位不强行命名，避免「vtable 槽号 → 功能」的臆测。

## 5. 典型样本（只读 dump）

```text
TCurrentProductionFeedbackManager #115035  (top=True; 3 properties)
    TacticalFeedbackResource  ObjectReference  -> TUIWargame2TacticalShootingFeedbacksResource #115040
    UnitsToken                LocalisationHash 7944011765594013
    SpawnLocationFeedback     ObjectReference  -> TGfxDescriptorPath #113502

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

TGfxDescriptorPath #113502  (_ShortDatabaseName="GfxReinforcementPath"; 16 properties)
    VisibilityRange=TRAN[58] CommandZoneManagerProxy  Material=TRAN[49] Zoom34_Infanterie_Low
    OpacityControlByFloat=TRAN[59] Material_AreaFill_Deploiement
    Color=(0,255,0,1)  Width=1500.0  ArrowLength=2500.0  ArrowWidth=2500.0
    EndPathShapeMode=2  AngularPrecision=20.0  VertexCountPerSection=3  PlaqueSurLeSol=True
    Texture→TResourceTexture #113504 (UsefulnessMask=81920, FileName="VirtualData:/ToutVert")
    ViewVariantDescriptor→TViewVariantDescriptor #113503 (RenderLayerName="Calque_Fleche_GD")
    GFxInstanceDirectRenderHandler→#18548   SizeMultiplierHelper→#18551
```

> 完整逐字段值见 JSON `instances` / `distribution`；#113502 与 #113505 的差别只有 `_ShortDatabaseName` 和 `ViewVariantDescriptor` 的目标 id（#113503 vs #113506）。

## 6. 怎么用 / 怎么改

1. **定位（不在单位页）**：对象页走 `TWorldInterface #115030 → ProductionFeedbackManager → TCurrentProductionFeedbackManager #115035`（三层），或直接按 id 115035 打开。它没有 debug 名，不能按名字搜索。当前 `data/editor/project.json` 无 115035，需先导入。
2. **只改生产侧的路径箭头**：在 #115035 上改 `SpawnLocationFeedback`（→ #113502）。#113502 本身入边 1（独享）——改它的标量（`Color`、`Width`、`ArrowLength`、`ArrowWidth`、`EndPathShapeMode`、`AngularPrecision`、`VertexCountPerSection`、`OpacityControlByFloat`、`PlaqueSurLeSol`）只影响生产侧；更安全是 clone #113502 → A，改 A，再 `#115035.SpawnLocationFeedback → A`。
3. **共享子对象先 clone**：#113504（纹理，2 入边）、#18548（47）、#18551（17）、#18559（5）都是全局共享件；改它们必须先 clone 并在 #113502 上重接。
4. **只改生产侧准星/视线**：先 clone #115040 → B，把要改的子对象（如 #115047 → C、#113876 → D）也 clone 并重接，再令 `#115035.TacticalFeedbackResource → B`；不要直接改 #115040 / #115047 / #113876（选择管理器 #115034 也指它们，入边 2）。
5. **UnitsToken**：`LocalisationHash` → `hash:<u64>`。现值无 .dic 条目；换值先测 T-CPFM-03。不要用 `@id`、不要写字符串。
6. **验证入口是否权威**：T-CPFM-05（clone #115035 → E、改 E、仅替换 #115030.ProductionFeedbackManager → E）。不要假定 #115035 的 top 标记或对象 id 就一定是运行时的查找方式。
7. **选择侧对照**：`TCurrentSelectionFeedbackManager #115034` 同构，只差 `SpawnLocationFeedback → #113505 GfxAirplaneMissionPath`；不要混改两边的字段值。
8. **不要做**：不要删/重排 #115047 的 `CursorList`/`WeaponCursorList` 键（见 TUICursorDefinition 深档）；不要把 0xBDBAB0… 的 vtable/函数地址当数据引用；不要为了「某单位专属生产反馈」去 clone 单位（本类是全局单例，clone 单位不会复制它）。
9. **原生运行时字段不可写**：+0x80..+0x93 的位置/状态、+0x94 堆缓冲、+0x9C/+0xA0、+0xA8 路径实例、+0xAC flag 都是 ctor/方法维护的；NDF 只能写 3 个声明属性，别往对象里加这些字段。

## 7. 坑

0. **不是生产队列 / 数值管理器**：3 个字段没有生产时间、成本、单位 ID、队列或文本；实际是「战术射击反馈资源 #115040 + 生成位置路径 #113502 + LocalisationHash UnitsToken」。不要按『生产数值管理器』的假设找字段（schema 与全库引用扫描为准）。
1. **不在 /unit、不是单位模块**：T-34 #19914 闭包 295 ∩ 本类 = 0；唯一入口 `TWorldInterface #115030.ProductionFeedbackManager`。
2. **唯一实例没有 debug 名**：无 `ClassNameForDebug` / `_ShortDatabaseName`，只能按 id 115035 或按链钻取。`top=True` 也不等于「有名字」「无入边」「在用」。
3. **`TacticalFeedbackResource` 的 #115040 与选择 #115034 共享**（入边 2）；#115047/#113876 等下游也共享。直接改会同时影响 production 与 selection；要隔离必须 clone 并重接。
4. **`SpawnLocationFeedback` 的 #113502 本身独享，但子对象共享**：#113504 入边 2、#18548 入边 47、#18551 入边 17、#18559 入边 5——先 clone 再改。
5. **#113502 与 #113505 逐字段同值**（16 字段中 14 个值相同），只差 `_ShortDatabaseName` 和 `ViewVariantDescriptor` 对象 id（#113503 vs #113506，值都 `Calque_Fleche_GD`）。不要用「改数值」分别控制两侧，只能改上游 manager 指针。
6. **`UnitsToken` 是 u64 不是对象/字符串**：7944011765594013 ↔ 6-bit `RDF_UNITS`；11 个语言 .dic 都没这个词条。不要填字符串、不要当显示名、不要凭名字猜文案；改了可能无效果（T-CPFM-03）。
7. **字段来自 native 基类**：`TacticalFeedbackResource`（+0x68）/`UnitsToken`（+0x58）注册在 `TCurrentElementFeedbackManager`（只在 EXE RTTI，不在 NDF 375 类）；`SpawnLocationFeedback`（+0xA4）才由本子类注册。别因为类表查不到基类就以为数据丢了——NDF 是展平继承后的 3 字段。
8. **同名/近名混淆**：`TFeedbackTextManager #115033` / `TFeedbackLabelDescriptor`（屏幕浮字，另一个链）、`TSelectionModuleDescriptor`（单位可选开关）、`TSelectionDisplayOrderWargame`（图标排序）、`TUIWargame2TacticalShootingFeedbacksResource #115040`（下游资源，不是 manager）、`TCurrentSelectionFeedbackManager #115034`（兄弟）。`TUIWargame2TacticalShootingFeedbackProxy` 是运行时 proxy（#115040 vtable slot10 创建），不是 NDF 对象。
9. **top 不等于根**：#115030 是 top、0 入边；#115035 也是 top、但入边 1；#115034 也同样。用引用扫描判断父子。
10. **名字与字段名**：本类 `SpawnLocationFeedback` 的 `_ShortDatabaseName` 是 `GfxReinforcementPath`（选择侧才是 `GfxAirplaneMissionPath`）。看起来是增援/部署路径，但「给谁画/何时画」未实测（T-CPFM-01）。
11. **两套光标 MapList 别混**：`CursorList` 键 0–11 → `TUICursorDefinition`（硬件光标槽）；`WeaponCursorList` 键 1–8 → `TUIWeaponCursorDefinition`（软件武器光标）；键域/目标类不同（详见 TUICursorDefinition 深档）。
12. **clone 单位不会复制本类**：全局单例 + TWorldInterface 唯一；想做到「某单位专属生产反馈」没有数据面支持（除非替换全局指针并另造 manager，未测 T-CPFM-05）。
13. **schema_reference 的 meaning 只是 auto 直译**（战术反馈资源 / 单位哈希 / 生成位置反馈），不能当语义证据。`UNIT_SCHEMA.md` 的字段顺序按字母，不是声明序（NDF: TacticalFeedbackResource, UnitsToken, SpawnLocationFeedback）。
14. **`CORRE_SHOT` 不是字段**：紧挨字段名块，但 xref 0xBDBC67 是共享 vtable 方法 `0xBDBAB0` 里的字符串构造/查表；NDF 无此属性，别写进 NDF。`0xBDBAB0` 也读 `GfxTextAdjustedArtilleryShot`——共享初始化旁证，不是三字段语义。
15. **#115030 的另外 16 个字段**（FeedbackTextManager、SelectionFeedbackManager、PathDrawingManager、ScriptZoneManagerDescriptor、GfxAffichageInfoCurseur…）是别的全局 UI 资源，不要因为都在 TWorldInterface 上就混用字段名（ProductionFeedbackManager 偏移 +0x68；SelectionFeedbackManager +0x64）。
16. **LoS/Cursor 的「TacticalShooting」只说明资源命名**：本类是否只在射击瞄准时用、是否同时影响部署光标/兵牌信息面板，数据面看不到（§9）。
17. **+0xA8/+0xAC 等是运行时字段**：NDF 只认 3 个声明属性；不要试图写 +0xA8（路径实例缓存）或 +0xAC（byte flag）。

## 8. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 状态 | 一句话做法 | 看什么 / 判读 |
|---|---|---|---|
| **T-CPFM-01** | not_run | clone #113502→A，`A.Color=(255,0,0,255)`、`Width=3000`、`ArrowLength=4000`，`#115035.SpawnLocationFeedback→A`；进战斗触发生产/增援部署/放置/悬停、选地面单位、选飞机（选择侧 #113505 不动） | 只有生产/增援相关画面出现红色加粗箭头 → 证 `SpawnLocationFeedback` 是生产侧生成路径反馈；选飞机也出现 → 可能共享绘制器/路径复用；无变化 → 不在此画面触发或入口不在指针（T-CPFM-05） |
| **T-CPFM-02** | not_run | clone #115040→B、clone #115047→C；`C.CursorColor_Default/OutOfRange=(255,0,255,255)`；`B.CursorResource→C`；`#115035.TacticalFeedbackResource→B`，选择仍指 #115040；观察生产光标/准星、选择/瞄准准星、LoS 线 | 生产侧变洋红、选择不变 → #115040 被两 manager 共享，可只拆生产侧；两侧都变 → 运行时缓存了 #115047；都不变 → 颜色字段不是该场景的光标色 |
| **T-CPFM-03** | not_run | A：只把 `#115035.UnitsToken` 改成已有独特译文的 hash（如 32280711575 “KPz T-34/85M”），打开增援菜单/生产界面看文字；B（若能改 .dic）：给 7944011765594013 补译文 “RDF_UNITS_TEST” 再看 | 出现该文字 → 是 UI 标签 hash 并定位到控件；无变化 → 可能是未使用/废弃/非显示查表；报缺字典 → 引擎会查 .dic |
| **T-CPFM-04** | not_run | clone #115035→D，分别删 `SpawnLocationFeedback` / `UnitsToken` / `TacticalFeedbackResource`（或置空/指向无效），`#115030.ProductionFeedbackManager→D`；进战斗触发生产/增援/部署反馈 | 能进且只丢对应反馈 → 字段可选、有回落；崩溃/报错 → 强依赖；替换后完全无差 → 先看 T-CPFM-05（可能不是从该指针取） |
| **T-CPFM-05** | not_run | 做 A（clone #113502→A 改红，同 T-CPFM-01）；clone #115035→E，`E.SpawnLocationFeedback→A`；只把 `#115030.ProductionFeedbackManager→E`（#115035 不动）。对照：只改 `#115035.SpawnLocationFeedback→A`（#115030 不动） | 只换接口指针就出现红箭头 → #115030 指针是运行时入口；必须改 #115035 才生效 → 引擎按类/固定 id 取原单例（克隆 E 无效）；对照臂确认 A 可见 |
| **T-CPFM-06** | not_run | A：原地改 `#115047.CursorColor_Invalid=(255,0,255,255)`；B：原地改 #113504（纹理）不动指针；分别在生产/增援与选择/瞄准场景观察 | 生产+选择两侧都变 → 证共享（A：#115040/#115047；B：#113504）；只一处变 → 共享图与静态图不符，需要重新核对 |

## 9. 未知项（open questions）

1. **`UnitsToken` 的用途**：6-bit 反解 `RDF_UNITS`，但 11 个有 .dic 的语言（各 11,992 key）全无该 hash；是缺译文/废弃 UI 键、非显示查表标识，还是只在 dev/GFx 内部别处有文本？生产界面哪里会用到？换值会显示什么？（T-CPFM-03）
2. **`SpawnLocationFeedback` 到底何时画、给谁画**：`_ShortDatabaseName=GfxReinforcementPath` 指向生产/增援部署的生成位置箭头，但没做实时观察，且未找到 `TWorldInterface.ProductionFeedbackManager` 的运行时读取点；是打开增援菜单、悬停、放置还是路径预览时出现？（T-CPFM-01）
3. **`0xBD7CB0` 的完整调用协议与参数**：由 `0xC00A06` / `0xC026CC` 两处 UI 代码调用，接收 4 个栈参数，并把 `[ebp+0x7C]` 写 `+0xAC`；`+0xAC` 是可见/有效 flag 吗？`+0xA8` 的运行时路径实例如何取得点列、如何被渲染？没有动态调试验证。
4. **`TacticalFeedbackResource` 在生产侧的精确影响面**：生产模式是否也显示准星颜色、射程 +/- 指示、LoS 线？还是只被基类通用逻辑借用？在选择框/兵牌信息面板是否也有作用？
5. **为什么生产/选择共用 #115040 与同一个 UnitsToken**：是设计上的共享资源，还是 native 基类 `TCurrentElementFeedbackManager` 的默认值（相同对象）？拆开后有什么可观察变化？（T-CPFM-02 / T-CPFM-06）
6. **native 基类 `TCurrentElementFeedbackManager`（不在 NDF 375 类）的完整职责**：它还有哪些 NDF 不可见字段/行为（+0x0C..+0x7C 大量状态）？vtable slot10 `0xBDBAB0` 读 `GfxTextAdjustedArtilleryShot` 并用 `CORRE_SHOT` 初始化——这一支是否与选择/生产反馈相关？
7. **`CORRE_SHOT` 字符串**（xref 0xBDBC67，在共享 vtable 方法 `0xBDBAB0` 内）属于哪个系统？和本类有没有语义联系（如校正射击反馈）？
8. **缺少/置空三字段任一是否崩溃或有回落**（T-CPFM-04）？删除整个 manager 或把 `#115030.ProductionFeedbackManager` 置空会怎样？把它指向 selection manager #115034 会怎样？
9. **运行时如何找到本管理器**：按 `TWorldInterface.ProductionFeedbackManager` 指针、按类首个/顶层对象，还是缓存对象 id #115035？clone 后替换接口指针是否生效？（T-CPFM-05）
10. **运行时 state 字段**（+0x80..+0x93 的 +inf 初始化、+0x94 堆缓冲、+0x9C/+0xA0 等）各自的含义/单位？本档只确认 ctor 初始化与少数方法的读写。
11. **`TWorldInterface #115030.ProductionFeedbackManager` 字段的运行时读取点未定位**：只读静态代码没有找到明确从 WorldInterface 偏移 +0x68 读该指针并调用 vtable 的路径（可能经通用属性系统/缓存/对象 id）。

## 10. 来源 / 复现

- 规范/计划：`docs/modules/DEEP_PLAN.md` §2（深度档案字段规格）、§3（只读规则）；`data/reports/schema_reference.json`（TCurrentProductionFeedbackManager L25085–25128；TWorldInterface L24741 起；TUIWargame2TacticalShootingFeedbacksResource L25545 起）；`data/schema/unit_schema/class_schema_all.json` L2767；`docs/UNIT_SCHEMA.md` L592–593；`docs/modules/DEEP_COVERAGE.md` L276 / L294。
- 语法/数据：`docs/NDF_DATA_GRAMMAR.md` L39–84（对象/值类型、LocalisationHash/ObjectReference、严格 schema、稀疏实例、弱类型指针）；`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`）只读 pefile/capstone。
- 深档：[TGfxDescriptorPath](TGfxDescriptorPath.md)（§3.2/§4.1/§4.4：#113502/#113505 同值、入边、共享纹理）、[TViewVariantDescriptor](TViewVariantDescriptor.md) L105–106、[TUICursorDefinition](TUICursorDefinition.md)（§1–§2、§7）、[TUIWeaponCursorDefinition](TUIWeaponCursorDefinition.md)、[TTextStyle](TTextStyle.md) L254/292/300、[TResourceTexture](TResourceTexture.md) L50/55/94/170–172/249、[TParagraphStyle](TParagraphStyle.md) L136–137、[TFeedbackLabelDescriptor](TFeedbackLabelDescriptor.md) L335、[TDebugLabelDescriptor](TDebugLabelDescriptor.md) L322–326、[TSelectionModuleDescriptor](TSelectionModuleDescriptor.md) L187、[TResourceDescriptorTextureAnimation](TResourceDescriptorTextureAnimation.md) L15–17、[TGFxInstanceDirectRenderHandler](TGFxInstanceDirectRenderHandler.md) L78–79、[TMouseCursorAnimationSoftware](TMouseCursorAnimationSoftware.md) L21、[TCurrentSelectionFeedbackManager](TCurrentSelectionFeedbackManager.md)（兄弟类深档）。
- 旧浅层：`docs/modules/00-overview.md`、`03-visual.md`、`05-identity-logic.md`、`docs/UNIT_AUTHORING_GUIDE.md` —— grep `Feedback|FeedbackManager|ProductionFeedback` **0 命中**（旧资料未覆盖本类）；`archive/shelved/bigmek_data/schema/component_audit.json`：count 1 / sample 115035 / prop_count 3 / documented_props 0 / missing 3。
- 社区仓库：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/interface.md`（通读；只讲 UI 坐标/颜色/文字，无本类）；整个 parameters/ 与 `archive/research/rd_mod-src/development/docs/` grep `TCurrentProductionFeedbackManager|ProductionFeedback|SpawnLocationFeedback|TacticalFeedbackResource|RDF_UNITS` 无本类字段级资料（rd_mod `DATA_MODEL.md` L285 仅标签汇总）。
- 哈希：`archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Util/Utils.cs` L112–138（CreateLocalisationHash 6-bit；用于反解 `RDF_UNITS`）。
- EXE/RTTI：`data/orig/WarGame3.exe.orig`（只读 pefile/capstone）；`archive/shelved/reverse_engineering/re_rtti.txt` L7956–7959、L8001、L8114–8116；`re_xrefs.pkl`（VA xref 索引：类名/字段名 push、工厂、0xBD7CB0 的两处 call、0xBDB500 的 5 处 call）。
- Web（2026-12-22）：搜索 `"TCurrentProductionFeedbackManager"`、`"CurrentProductionFeedbackManager"`、`"GfxReinforcementPath" "SpawnLocationFeedback"` —— 无字段级命中（仅通用页，未采信）。
- 复现（只读）：`python core\ndf_explore.py props TCurrentProductionFeedbackManager`；`python core\ndf_explore.py object 115035 --depth 3`；`python core\ndf_explore.py object 115030 --depth 1`；`python core\ndf_explore.py object 115040 --depth 2`；`python core\ndf_explore.py object 113502 --depth 2`；再用 `%TEMP%` 脚本（ndf Model / capstone / pickle）做全库 ObjectReference 反扫、闭包、hash 扫描。未改 `data/ndf/everything.ndfbin`。
