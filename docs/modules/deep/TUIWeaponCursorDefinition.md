# TUIWeaponCursorDefinition · UI 武器光标定义（战术射击 · 软件武器光标槽）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-weaponcursor` · 状态 **needs_test** · 置信度 **确定**（结构/计数/引用/取值/EXE 注册/TGV 头为只读重算；键 1–7 与 `TAmmunition.WeaponCursorType` 的对应、键 8 的触发、字段语义与坐标单位属推断）
>
> 机器可读版：[`data/modules/deep/TUIWeaponCursorDefinition.json`](../../../data/modules/deep/TUIWeaponCursorDefinition.json)。
> 数据源：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象，只读重算）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（只读字段名/RTTI/xref）+ 安装目录 `...\WarGame\PC\...` 的 VFS/PPK 只读扫描（12,093 个 `.ndfbin`、`commoninterface.ppk` 的 TGV 头）。**本轮没有启动游戏、没有改 NDF、没有改游戏文件；全部 tests 为 `not_run`。**
>
> 与同批/既有深档的界线：[TUICursorDefinition](TUICursorDefinition.md) 是 `CursorList` 键 0–11 的**硬件**光标状态槽；[TMouseCursorAnimation](TMouseCursorAnimation.md) 是硬件光标动画；[TUIResourceTexture](TUIResourceTexture.md) 是 2D UI 贴图叶子；`TMouseCursorAnimationSoftware`（8 个）是**本类的直接下游**（该批另有深档）。本类是 `WeaponCursorList` 键 1–8 的**软件武器光标**槽。

## 0. 一句话

**8 个「武器类型 → 软件光标」槽**（`TUIWeaponCursorDefinition` #115061–#115068，class_id 311）：只被唯一 `TUITacticalShootingCursorResource #115047` 的 `WeaponCursorList`（`MapList<UInt32, TUIWeaponCursorDefinition>`，键 **1–8**）各引用一次；每个槽只有 2 个声明属性——`SoftwareMouseCursorAnimation`（**ObjectReference → TMouseCursorAnimationSoftware**，全 8 个目标互不相同）和 `OverrideRelativeTextPlacement`（EugFloat2，键 1–7=(0.5,1.1)、键 8=(0.5,0.95)）。8 条下游纹理是 `Common/TacticalCursors` 的 8 张 146×146 PNG（`UnguidedMissile / GroundMissile / AirMissile / Canon / FastCanon / MG / artillery / SuppressFire`）。前 7 个名字与 `TAmmunition.WeaponCursorType` 的 1–7 强吻合（推断）；键 8 没有弹药取值对应。

## 1. 在对象图里的位置

```text
TWorldInterface #115030 (0 入边；TOPO 根；全库 1 个)
 ├─ SelectionFeedbackManager  → TCurrentSelectionFeedbackManager #115034
 └─ ProductionFeedbackManager → TCurrentProductionFeedbackManager #115035
        │ .TacticalFeedbackResource（两者共用同一个 #115040）
        ▼
TUIWargame2TacticalShootingFeedbacksResource #115040
        │ .CursorResource
        ▼
TUITacticalShootingCursorResource #115047   (全库 1 个，29 个属性)
 ├─ BlankHardwareCursor   ObjectReference      → TMouseCursorAnimation #113826
 ├─ DefaultHardwareCursor TransTableReference  TRAN[283] FX_FeedbackSS_Degats_OffScreen_Call
 ├─ CursorList        MapList<UInt32, TUICursorDefinition>       键 0–11 → #115049…#115060（硬件光标）
 ├─ WeaponCursorList  MapList<UInt32, TUIWeaponCursorDefinition> 键 1–8  → #115061…#115068（本类）
 │     │
 │     ├─ SoftwareMouseCursorAnimation  ObjectReference → TMouseCursorAnimationSoftware
 │     │       │   .TextureList  List    → TUIResourceTexture (#115081…#115088)
 │     │       │   .RelativeTargetPointerPlacement = (0.5, 0.5)（8/8）
 │     │       │   .AnimationDuration  只有键 8 的目标 #115080 有，= 2.0
 │     │       ▼
 │     │   #115073…#115080（8 个，一一对应、互不共享）
 │     │       ▼
 │     │   #115081…#115088（UnguidedMissile / GroundMissile / AirMissile / Canon /
 │     │                      FastCanon / MG / artillery / SuppressFire；#115088 在键 8 列表里 ×5）
 │     └─ OverrideRelativeTextPlacement  EugFloat2（8/8）
 └─ 6 × TextStyle_* / 6 × CursorColor_* / ParagraphStyle / TypeFace / BlinkInterval / …
```

- **入边**：全库只有 **8** 条，全部来自 `#115047.WeaponCursorList{key}`；没有第二个类/字段引用本类，8 个对象互不共享、每个入度恰 1。
- **出边**：8 条 ObjectReference，全部指向 `TMouseCursorAnimationSoftware` #115073–#115080（各 1 个，8 个不同）。
- **上游根**：`#115030 TWorldInterface`（无入边）→ `#115034/#115035` → `#115040` → `#115047`。
- **不在单位链里**：T-34 #19914 前向闭包 295 个对象与本类交集 0；反向闭包 13 个对象（8 个本类 + 5 个 UI 祖先），没有 `TUnite*`/`TWeaponManager*`。
- **没有名字**：8/8 不是 TOPO top、无 `ClassNameForDebug`、无 EXPR 导出名（全库 15,874 条唯一导出中 0 条指向本链任何 id）。只能按 id 或 `WeaponCursorList` 键定位。

## 2. 全库数据画像

### 2.1 声明属性（正好 2 个，8/8 全填）

| 属性 | prop_id | NDF 值类型 | 填充 | 分布 / 说明 |
|---|---:|---|---:|---|
| `SoftwareMouseCursorAnimation` | 1733 | **ObjectReference** → `TMouseCursorAnimationSoftware` | 8 / 8（100%） | 8 个不同目标 #115073–#115080，按 key 一一对应；没有 TRAN/整数分支 |
| `OverrideRelativeTextPlacement` | 1734 | `EugFloat2`（0x21，2×float32，8 B） | 8 / 8（100%） | 键 1–7 `(0.5, 1.100000023841858)`×7；键 8 `(0.5, 0.949999988079071)`×1 |

- 8 个对象都只有这两个属性；没有 `ClassNameForDebug`、`_ShortDatabaseName`、第 3 个属性。
- 与 `data/reports/schema_reference.json` 的 `TUIWeaponCursorDefinition` 条目一致（objects 8；两属性）；EXE 字段名块与字段注册函数也只列这两个名字（§6）。
- 两个字段都是必填（原版 8/8 都有）；**没有可选字段**。

### 2.2 8 个槽完整表

键序、id、对象值与下游值均为只读重算；本构建中 `id = 115060 + key`，软件动画 `id = 115072 + key`，纹理 id 见下表（仅本构建分布，不建议当稳定公式用）。

| key | TUIWeaponCursorDefinition | `OverrideRelativeTextPlacement` | 软件动画 (`TMouseCursorAnimationSoftware`) | `TextureList`（项数 / TUIResourceTexture id） | 贴图文件（`Common/TacticalCursors/`） | `AnimationDuration` |
|---:|---:|---|---:|---|---|---:|
| 1 | 115061 | `(0.5, 1.100000023841858)` | 115073 | 1 项 / #115081 | `UnguidedMissile.png` | — |
| 2 | 115062 | `(0.5, 1.100000023841858)` | 115074 | 1 项 / #115082 | `GroundMissile.png` | — |
| 3 | 115063 | `(0.5, 1.100000023841858)` | 115075 | 1 项 / #115083 | `AirMissile.png` | — |
| 4 | 115064 | `(0.5, 1.100000023841858)` | 115076 | 1 项 / #115084 | `Canon.png` | — |
| 5 | 115065 | `(0.5, 1.100000023841858)` | 115077 | 1 项 / #115085 | `FastCanon.png` | — |
| 6 | 115066 | `(0.5, 1.100000023841858)` | 115078 | 1 项 / #115086 | `MG.png` | — |
| 7 | 115067 | `(0.5, 1.100000023841858)` | 115079 | 1 项 / #115087 | `artillery.png` | — |
| 8 | 115068 | `(0.5, 0.949999988079071)` | 115080 | **5 项** / #115088 ×5 | `SuppressFire.png` | **2.0** |

全部 8 个软件动画的 `RelativeTargetPointerPlacement` 都是 `(0.5, 0.5)`（8/8）。`AnimationDuration` 只在 #115080 上（1/8）。

### 2.3 值分布

`SoftwareMouseCursorAnimation`（8）

| 类型 | 数量 | 目标 |
|---|---:|---|
| ObjectReference | 8（8 个不同目标、每个入度 1） | 115073、115074、115075、115076、115077、115078、115079、115080 |

`OverrideRelativeTextPlacement`（8）

| 值 | 数量 | 对象 |
|---|---:|---|
| `(0.5, 1.100000023841858)`（≈(0.5,1.1)） | 7 | #115061–#115067（键 1–7） |
| `(0.5, 0.949999988079071)`（≈(0.5,0.95)） | 1 | #115068（键 8） |
| 缺失 | 0 | — |

> 这两个坐标是内联标量，不是可共享对象；float32 下 1.1 被写成 1.100000023841858、0.95 被写成 0.949999988079071，是单精度表示，不是编辑器文本差异。

### 2.4 入边 / 出边 / 共享 / 闭包

| 项目 | 结果 |
|---|---|
| 入边总数 | **8**（全为 ObjectReference，全部来自 `#115047.WeaponCursorList{key}`） |
| 指向本类的类/字段 | 仅 `TUITacticalShootingCursorResource.WeaponCursorList` 1 类 1 字段 |
| 每对象入度 | 8 个全部恰为 1 |
| 本类对象被共享？ | **无**（8 个对象互不相同、各被 1 个键引用） |
| 本类出边 | 8 条 ObjectReference（每对象 1 条，→8 个不同软件动画） |
| 下一层（软件动画） | 8 个对象，各入度 1；`TextureList` 共 12 项 → 8 个不同纹理 |
| 纹理共享 | #115088 在 #115080 的 `TextureList[0..4]` 被引用 5 次（全库入度 5，均来自同一对象）；其它 7 张各 1 条入边 |
| 每槽前向闭包 | 3 个对象（定义 → 软件动画 → 纹理）；8 槽并集 24 个对象 |
| 反向闭包 | 13 个对象：8 × 本类 + #115047 + #115040 + #115034 + #115035 + #115030 |
| 根 | #115030 TWorldInterface（0 入边；TOPO 标 top；全库 1 个 TWorldInterface） |
| T-34 可达性 | **不可达**（#19914 前向闭包 295 个对象 ∩ 本类 = ∅） |

完整上游消费链（逐字段）：

```text
#115030.SelectionFeedbackManager  → #115034
#115030.ProductionFeedbackManager → #115035
#115034.TacticalFeedbackResource  → #115040
#115035.TacticalFeedbackResource  → #115040   （两者共用同一对象）
#115040.CursorResource            → #115047
#115047.WeaponCursorList{1..8}    → #115061..#115068
#115061..#115068.SoftwareMouseCursorAnimation → #115073..#115080
#115073..#115080.TextureList      → #115081..#115088（键 8 为 5 项同一个 #115088）
```

### 2.5 相关类边界（不是本类的声明字段）

| 类 | 实例 | 与本类的关系 |
|---|---:|---|
| `TUITacticalShootingCursorResource` | 1（#115047） | 唯一引用者；`WeaponCursorList` 8 槽 + `CursorList` 12 槽 + 硬件默认光标/文字样式等 29 个属性 |
| `TUICursorDefinition` | 12（#115049–#115060） | 同父资源的 `CursorList` 键 **0–11** 硬件光标槽；不是本类、不共享对象 |
| `TMouseCursorAnimationSoftware` | 8（#115073–#115080） | 本类 8 个 `SoftwareMouseCursorAnimation` 的唯一目标；`TextureList`/`RelativeTargetPointerPlacement`/可选 `AnimationDuration` 的载体 |
| `TUIResourceTexture` | 5,063（`TacticalCursors` 共 11） | 本链叶子；8 张被本链使用，另 3 张未引用 |
| `TMouseCursorAnimation` | 10 | 硬件光标动画（`CursorList` 链）；不是本类下游 |
| `TResourceDescriptorTextureAnimation` | 10 | 硬件光标 `TMouseCursorAnimation.TextureList` 的目标（`FileNameList` 字符串）；不是本链 |
| `TAmmunition` | 2,092 | `WeaponCursorType` 是 Int32 标量（1915 个有值），**没有**指向本类的 ObjectReference；数值对应是推断 |

## 3. 两个声明属性逐条

### 3.1 `SoftwareMouseCursorAnimation`（ObjectReference，8/8）

**含义**：本槽绑定的「软件鼠标光标动画」入口（software = 游戏自绘，不是系统/硬件光标）。它是一个**纯 ObjectReference**，指向 `TMouseCursorAnimationSoftware`；不直接是贴图、不是 TRAN、不是名称字符串。目标软件动画才持有 `TextureList`（List<TUIResourceTexture>）、`RelativeTargetPointerPlacement`，以及键 8 目标独有的 `AnimationDuration`。

**典型值**：8/8 ObjectReference；8 个目标互不相同，按 key：1→#115073、2→#115074、3→#115075、4→#115076、5→#115077、6→#115078、7→#115079、8→#115080。每个目标入度 1（没有别处引用）。

**怎么改**：
1. 先克隆目标 `TUIWeaponCursorDefinition`，再改克隆体这个字段，最后把 `#115047.WeaponCursorList{key}` 的 value 换成克隆体（原对象保留可回退）。
2. 换模型：克隆 `TMouseCursorAnimationSoftware` 及其 `TUIResourceTexture` 链，把克隆定义的该字段指向克隆动画，再接回 key（T-WEAPONCURSOR-03）。
3. 只想快速试链路：可把克隆动画的 `TextureList` 临时指向其它槽的现成纹理（只读借用，不原地改别人的纹理）或现成软件动画（不改目标本体）。
4. 该字段没有 TRAN 分支、没有 union；不要写成名称或整数 id 的文本。所有 8 个原版字段都存在；缺失的后果未知。

### 3.2 `OverrideRelativeTextPlacement`（EugFloat2，8/8）

**含义**：本武器光标槽的「覆盖用相对文字放置」二维坐标（直译 override relative text placement）。是内联标量、不是对象。按命名推测：武器光标激活时用它覆盖某个已有的相对文字位置（可能是 `TUICursorDefinition.RelativeTextPlacement` 一类的基准）；但**覆盖谁、原点、轴向、单位**都没有代码或实验证据。它不是贴图热点，也不是 `TMouseCursorAnimationSoftware.RelativeTargetPointerPlacement`。

**典型值**：键 1–7 = `(0.5, 1.100000023841858)`（精确值，7 个）；键 8 = `(0.5, 0.949999988079071)`（1 个）；无缺失。对照（不要混用）：

| 字段 | 所属类 | 分布 |
|---|---|---|
| `OverrideRelativeTextPlacement` | **本类** | 7 × `(0.5,1.1)` + 1 × `(0.5,0.95)`（键 8） |
| `RelativeTextPlacement` | `TUICursorDefinition` | 10 × `(0.5,1.5)` + 1 × `(0.9,0.9)`（键 1）+ 1 缺失（键 0） |
| `RelativeTargetPointerPlacement` | `TMouseCursorAnimationSoftware` | 8/8 × `(0.5,0.5)` |

**怎么改**：
1. 克隆 `TUIWeaponCursorDefinition` → 只改这一对 float32 → 把 `#115047.WeaponCursorList{key}` 指到克隆体。
2. 先不要按像素/0–1 归一化理解；用明显不同的测试值（如 `(0.5,2.0)`、`(0.1,0.1)`）做 T-WEAPONCURSOR-02 反查方向/单位/原点。
3. 写浮点数即可；1.1/0.95 的 float32 展开值是正常的（1.100000023841858 / 0.949999988079071），不要取整。
4. 缺失时的回落未知（原版 8/8 有值）；克隆时带上原值。

## 4. 下游：`TMouseCursorAnimationSoftware` 与 `TUIResourceTexture`

8 个软件动画（class_id 312）各有 3 个声明属性，其中 `AnimationDuration` 只有 1 个实例填写：

| 属性 | NDF 类型 | 填充 | 分布 / 说明 |
|---|---|---:|---|
| `TextureList` | List（TUIResourceTexture 的 ObjectReference 列表） | 8 / 8 | #115073–#115079 各 1 项；#115080 为 5 项，全部指向 #115088（SuppressFire.png）重复 5 次 |
| `RelativeTargetPointerPlacement` | EugFloat2 | 8 / 8 | 8 个全 `(0.5, 0.5)`；单位/原点未知 |
| `AnimationDuration` | Float32 | 1 / 8 | 仅 #115080 = 2.0；其它 7 个无此属性 |

8 个被本链使用的 `TUIResourceTexture`（全部 `UsefulnessMask=4210688` = 0x404000 = bit22+bit14；全部 `AsynchronousTextureSourceCarac=TRAN[66]` `Typeface3D_Title_CompensatePostProcess`；`FileName` 是 TableStringFile 逻辑路径）：

| key | id | FileName（`GameData:/Assets/2D/Interface/Common/TacticalCursors/…`） | TGV 头（v2 / compressed / 宽高 / mip / 像素格式） | TGV 字节 | 全库入度 |
|---:|---:|---|---|---:|---:|
| 1 | 115081 | `UnguidedMissile.png` | 2 / 1 / 146×146 / 1 / A8R8G8B8_LIN | 2192 | 1 |
| 2 | 115082 | `GroundMissile.png` | 同上 146×146 | 2720 | 1 |
| 3 | 115083 | `AirMissile.png` | 同上 146×146 | 3128 | 1 |
| 4 | 115084 | `Canon.png` | 同上 146×146 | 2140 | 1 |
| 5 | 115085 | `FastCanon.png` | 同上 146×146 | 2112 | 1 |
| 6 | 115086 | `MG.png` | 同上 146×146 | 3208 | 1 |
| 7 | 115087 | `artillery.png` | 同上 146×146 | 2732 | 1 |
| 8 | 115088 | `SuppressFire.png` | 同上 146×146 | 1984 | **5**（#115080 的 5 个列表项） |

- **TacticalCursors 全集 11 张**（同 mask 4210688）：除上面 8 张外，还有 **#115137 `Forbidden.png`**（146×146，入度 0）、**#115138 `SelectionPointer.png`**（64×64，入度 0）、**#115139 `SquarePointer.png`**（64×64，入度 0），都是 A8R8G8B8_LIN / mip 1。本链未用它们，用途未定。
- 真实文件是 `commoninterface.ppk` 里的小写 `.tgv`（`pc/texture/assets/2d/interface/common/tacticalcursors/*.tgv`）；`FileName` 的 `.png` 只是逻辑路径。只读解包读取 TGV 头：8 张全部 `version 2 / is_compressed 1 / 146×146 / mip 1 / A8R8G8B8_LIN`（字节数见上表）。
- 本类、8 个软件动画、8 个纹理都**没有** debug 名 / TOPO / EXPR 导出；只能按父表值可达。

### 4.1 与 `TUICursorDefinition` / `TMouseCursorAnimationSoftware` / 硬件的对照

| 维度 | `TUIWeaponCursorDefinition`（本类） | `TUICursorDefinition` | `TMouseCursorAnimationSoftware` |
|---|---|---|---|
| 实例 | 8（#115061–#115068），class 311 | 12（#115049–#115060），class 310 | 8（#115073–#115080），class 312 |
| 父容器 / 键 | `#115047.WeaponCursorList`，UInt32 键 **1–8** | `#115047.CursorList`，UInt32 键 **0–11** | 被本类 `SoftwareMouseCursorAnimation` 各 1 个引用 |
| 声明属性 | `SoftwareMouseCursorAnimation`、`OverrideRelativeTextPlacement` | `HardwareMouseCursorAnimation`、`RelativeTextPlacement` | `TextureList`、`RelativeTargetPointerPlacement`、`AnimationDuration` |
| 下游 | ObjectReference → `TMouseCursorAnimationSoftware` → `TUIResourceTexture`（PNG/TacticalCursors） | 1 个 ObjectReference → `TMouseCursorAnimation #113826`；11 个 TransTableReference；后者再→`TResourceDescriptorTextureAnimation`（.tga 路径） | `TextureList` 直接是 `TUIResourceTexture` 的 List |
| 语义（推断） | 武器类型/动作选择的**软件**武器光标 | 瞄准/反馈状态的**硬件**光标槽 | 软件光标的动画/贴图/锚点参数 |
| 命名线索 | 贴图名 UnguidedMissile/…/SuppressFire | TRAN 名称/BlankDefault | 无文件名；靠父链 |

**共享/区分要点**：

- 两类都挂 `#115047`，但**不同字段、不同键域**（本类 1–8；`CursorList` 0–11）；不要把一个表的键当另一个的。`TUIWeaponCursorDefinition` 没有 0、9–11 槽；`TUICursorDefinition` 没有 8 以上的 key。
- 两张表的对象层都无共享（本类 8 个各入度 1；`TUICursorDefinition` 12 个各入度 1）。下游共享各不相同：硬件键 0 的 `#113826` 入度 2（`BlankHardwareCursor` 共用）；本链只有 `#115088` 在键 8 列表里重复 5 次。
- 硬件链的纹理由 `TResourceDescriptorTextureAnimation.FileNameList` 字符串给（`.tga`），**不经过 `TUIResourceTexture`**；只有本类这条软件链才用 `TUIResourceTexture`。
- 三个坐标字段（`OverrideRelativeTextPlacement` / `RelativeTextPlacement` / `RelativeTargetPointerPlacement`）是不同类上的不同字段，取值分布也不同；别互套。

### 4.2 `TAmmunition.WeaponCursorType`：数值 → key 的强推断（未实测）

`TAmmunition` 全库 2,092 个；`WeaponCursorType`（prop_id 1197，Int32）**1,915 个有值、177 个缺失**，取值只有 1–7（无 0/8/9）：

| WeaponCursorType | 个数 | TypeArme 主族群（TAmmunition 深档 §7.4） | 与本类同号 key 的贴图名 | 推断的光标 |
|---:|---:|---|---|---|
| 1 | 99 | LAW 52、Rocket Pod 45、Smoke Rocket Pod 2 | UnguidedMissile.png | 直瞄火箭/无制导导弹 |
| 2 | 185 | ATGM 104、SSM 32、AGM 24、Anti-Radar 15 | GroundMissile.png | 制导导弹（地面/反舰/空地/反辐射） |
| 3 | 175 | Anti-Aircraft Battlegroup 94、AAM 66、Naval SAM 13、Dual purpose 2 | AirMissile.png | 防空/空空导弹 |
| 4 | 498 | Main Gun 440、Recoilless Rifle 26、LAW 16、Naval Gun 12 | Canon.png | 炮 |
| 5 | 159 | Autocannon 81、Twin Autocannon 50、Naval Auto-cannon 10、Quad 6 | FastCanon.png | 机炮 |
| 6 | 533 | Assault Rifles 168、Battle Rifle 75、SMG 72、SAW 62 | MG.png | 轻武器/机枪 |
| 7 | 266 | Howitzer 89、MLRS 47、Mortar 45、HE Bomb 40 | artillery.png | 火炮/迫击炮/MLRS/炸弹 |
| 8 | **0** | —（无弹药取 8） | SuppressFire.png | 推测：压制火力指令/状态光标（无原版弹药类型对应） |

- **证据**：图标文件名按 key 逐项与 `WeaponCursorType` 1–7 的 TypeArme 族群语义一致，且 1–7 全有原始弹药取值；8 没有。`WeaponCursorType` 与 `WeaponCursorList` 之间**没有 ObjectReference**，只是数值相同；因此“引擎取弹药 WeaponCursorType 去查同号 key”是**强推断，不是已证代码路径**。
- 键 8 没有 `WeaponCursorType=8` 数据；它可能是 `SuppressFire`（压制开火）命令光标/状态光标（推测），也可能是遗留槽。**不要**把弹药设成 8 当正式改法；先做 T-WEAPONCURSOR-01。
- 177 个缺 `WeaponCursorType` 的弹药使用什么光标（默认/不显示/继承）未知。

## 5. 典型样本（原样 dump）

```text
TUIWeaponCursorDefinition #115061   (WeaponCursorList{1})
  SoftwareMouseCursorAnimation       ObjectReference      -> TMouseCursorAnimationSoftware #115073
  OverrideRelativeTextPlacement      EugFloat2            (0.5, 1.100000023841858)

TUIWeaponCursorDefinition #115068   (WeaponCursorList{8})
  SoftwareMouseCursorAnimation       ObjectReference      -> TMouseCursorAnimationSoftware #115080
  OverrideRelativeTextPlacement      EugFloat2            (0.5, 0.949999988079071)

TMouseCursorAnimationSoftware #115073
  TextureList                        List[1]              -> TUIResourceTexture #115081 (UnguidedMissile.png)
  RelativeTargetPointerPlacement     EugFloat2            (0.5, 0.5)

TMouseCursorAnimationSoftware #115080
  TextureList                        List[5]              -> TUIResourceTexture #115088 ×5 (SuppressFire.png)
  RelativeTargetPointerPlacement     EugFloat2            (0.5, 0.5)
  AnimationDuration                  Float32              2.0

TUIResourceTexture #115081
  FileName                           TableStringFile      "GameData:/Assets/2D/Interface/Common/TacticalCursors/UnguidedMissile.png"
  UsefulnessMask                     UInt32               4210688
  AsynchronousTextureSourceCarac     TransTableReference  TRAN[66] Typeface3D_Title_CompensatePostProcess

TUITacticalShootingCursorResource #115047   (摘录)
  WeaponCursorList                   MapList[8]           {1:#115061, 2:#115062, 3:#115063, 4:#115064,
                                                            5:#115065, 6:#115066, 7:#115067, 8:#115068}
  CursorList                         MapList[12]          {0:#115049, …, 11:#115060}
```

## 6. EXE / RTTI / VFS 证据（只读）

### 6.1 EXE 字段名块与字段注册（证明 schema 无遗漏）

- `data/orig/WarGame3.exe.orig` 的运行时字段名块：文件偏移 **0x161D708** `TUIWeaponCursorDefinition`，紧接着 **0x161D724** `SoftwareMouseCursorAnimation`、**0x161D744** `OverrideRelativeTextPlacement`，随后就是 `TUITacticalShootingCursorResource`（0x161D764）、`WeaponCursorList`（0x161D7C0）。类名到下个类名之间**只有这 2 个字段名**。前邻 0x161D668 是 `TMouseCursorAnimationSoftware` 的 3 个字段名，0x161D6BC 是 `TUICursorDefinition` 的 2 个字段名。NDF 的两字段与 EXE 一致，**没有隐藏字段**。
- xref（`archive/shelved/reverse_engineering/re_xrefs.pkl` + `re_pe.PE`，只读）：
  - 类名 VA `0x1A1E308` 的 push 在 **0x1303DB3**；
  - `SoftwareMouseCursorAnimation` VA `0x1A1E324` 的 push 在 **0x130648B**；
  - `OverrideRelativeTextPlacement` VA `0x1A1E344` 的 push 在 **0x13064A4**；
  - `WeaponCursorList` VA `0x1A1E3C0` 的 push 在 **0x13060B1**。
- 字段注册函数 **0x1306480**：`push 0xc` 后用 `0x1a1e324`（SoftwareMouseCursorAnimation）注册；`push 0x10` 后用 `0x1a1e344`（OverrideRelativeTextPlacement）注册 → 运行时字段偏移 **+0xc** / **+0x10**。该函数只做这两次注册，对应 NDF 的两个字段。
- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：**L13702** `.?AVTUIWeaponCursorDefinition@Wargame@Eugen@@`；L13683–13688 `TPropertyTraits<TFastHashMap<UInt, refptr<const TUIWeaponCursorDefinition>>>` 等 traits；**L13713** `TPropertyFastAndDumbReadWriteField<refptr<TMouseCursorAnimationSoftware>>`；**L13717** `TPropertyFastAndDumbReadWriteField<TFastHashMap<UInt, refptr<const TUIWeaponCursorDefinition>>>`；相邻 L13701 `TUICursorDefinition`、L13705 `TMouseCursorAnimationSoftware`。
- `TWeaponCursor::Type` 的枚举 traits 只在 RTTI（L8312–8313）；EXE 中没有 `UnguidedMissile`/`GroundMissile`/`AirMissile`/`FastCanon`/`SuppressFire` 字符串，也没有可读的 key→枚举名表。`WeaponCursorType` 属性字符串在文件 0x15BDDB8，其 xref 只指向 `TAmmunition` 的属性注册（push 0x19BE9B8 @ 0xC336CD），**不直接连到本类**。

### 6.2 全 VFS `.ndfbin` 扫描（是否有别库副本）

经 `core/game_data.py::GameData()` overlay 只读读取并解压全 VFS **12,093 个 `.ndfbin`**（其中 2,935 个压缩体，zlib 解压后按字节搜索），对 `TUIWeaponCursorDefinition` / `SoftwareMouseCursorAnimation` / `OverrideRelativeTextPlacement` / `WeaponCursorList` / `TacticalCursors` 五个关键词：

- 唯一命中：**`pc\ndf\patchable\gfx\everything.ndfbin`**（即主库）。
- 其它 12,092 个库 0 命中；不存在 `components.ndfbin` / `mousecursors.ndfbin` 等的同类副本（与 `TMouseCursorAnimation` 在 4 个 NDF 库都有副本的情况不同）。

### 6.3 TGV 头（commoninterface.ppk 内嵌 EDAT，只读）

只读解包 `commoninterface.ppk` 的内嵌 EDAT，按 `FileName` 小写 `.tgv` 路径读取 8 张 TacticalCursors 的 TGV 头：全部 `version 2 / is_compressed 1 / 146×146 / image 146×146 / mip_count 1 / A8R8G8B8_LIN`，字节数依次 2192、2720、3128、2140、2112、3208、2732、1984（见 §4 表）。未使用另外 3 张：`Forbidden.png` 146×146，`SelectionPointer.png` 64×64，`SquarePointer.png` 64×64，均同格式/mip 1。未改任何贴图。

### 6.4 社区 / 仓库检索

- **WGRD-Mod-Toolkit** `parameters/visuals.md`（41 行通读）：只看材质/纹理/动画，没有光标字段；`parameters/weapons.md` L19 只有 `WeaponCursorType` = “Command/UI classification”；`parameters/interface.md` 讲 UI 控件/坐标，无本类；整个 WGRD-Mod-Toolkit-src 的 md 中无 `TUIWeaponCursorDefinition` / `SoftwareMouseCursorAnimation` / `OverrideRelativeTextPlacement` / `WeaponCursorList` / `TacticalCursors`。
- **rd_mod** `development/docs/DATA_MODEL.md` L51 / L161 只有 `TUIResourceTexture`、`WeaponCursorType` 的汇总级提及；其它 docs 无本类字段级说明。
- **旧浅层档**：`docs/modules/03-visual.md` grep `WeaponCursor`/`TUIWeaponCursor` 0 命中；`docs/modules/00-overview.md` 无本类条目。`docs/UNIT_SCHEMA.md` L415 有 `TUIWeaponCursorDefinition | 8 | 2 | …` 汇总，L416 是下游类；L164 旧 `WeaponCursorType` 表仍是“1 炮/2 导弹/3 防空”的旧说法，本库数据不支持（见 §4.2）。
- **旧 bigmek 审计**：`class_schema_all.json` → `TUIWeaponCursorDefinition` objects 8、property_count 2、两属性 occurrences 8；`component_audit.json` → 中文旧名“武器准星”，count 8，sample_ids 115061–115064，documented_props 0，missing_props 两项（当时无字段文档）。
- **Web（2026-12-21）**：搜索 `"TUIWeaponCursorDefinition" Wargame Red Dragon`、`"SoftwareMouseCursorAnimation" "OverrideRelativeTextPlacement"`、`"WeaponCursorList" "TUITacticalShootingCursorResource"`、`Wargame Red Dragon "WeaponCursorType" cursor modding` —— **没有**本类/本字段级命中；只有泛化结果：[ndf-parse 文档](https://ulibos.github.io/ndf-parse/v0.1.2/pages/docs.html)（通用 NDF 读写工具，示例用 `WeaponCursorType`）、[ResidentMario/wargame-data](https://github.com/ResidentMario/wargame-data)（数据表列名 `WeaponCursorType`，无字段级解释）、[PCGamingWiki Wargame: Red Dragon](https://www.pcgamingwiki.com/wiki/Wargame:_Red_Dragon)（仅输入设置）、[wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools)（NDF 解析 README）。未找到官方/社区对 `TUIWeaponCursorDefinition`、`WeaponCursorList` 键、`OverrideRelativeTextPlacement` 或 `SoftwareMouseCursorAnimation` 的说明。

## 7. 怎么用 / 怎么改

进入方式（对象编辑器）：按 id 打开 `TUIWeaponCursorDefinition` #115061–#115068；或从 `#115047 TUITacticalShootingCursorResource` → `WeaponCursorList` → 任一 value 进入。**不要**在单位/模块链里找（不可达、无名称）。

| 目标 | 要改什么 | 步骤 / 注意事项 |
|---|---|---|
| 换某一武器类型的光标图 | `TUIResourceTexture.FileName`（叶子）或`SoftwareMouseCursorAnimation`指向的动画 | 克隆 `TUIResourceTexture` → 改 `FileName` 为现成 TacticalCursors 路径（新路径先往 PPK 放 TGV）→ 克隆 `TMouseCursorAnimationSoftware`，`TextureList` 指向克隆纹理 → 克隆定义，`SoftwareMouseCursorAnimation` 指向克隆动画 → `#115047.WeaponCursorList{key}` 换成克隆定义。至少 clone 涂改的纹理（#115088 共享 5 次）与动画。 |
| 改文字相对位置 | 本类 `OverrideRelativeTextPlacement` | 克隆定义 → 改 scalar → `WeaponCursorList{key}` 换 value。先用明显不同的值确认单位（T-WEAPONCURSOR-02）。 |
| 换某一键用别种光标 | 本类 `SoftwareMouseCursorAnimation` | 克隆定义 → 指向现成目标软件动画（试验）或克隆动画链（正式）→ 换 map value。 |
| 让某弹药使用不同光标 | `TAmmunition.WeaponCursorType`（不属于本类） | 取 1–7（原版都有值）；只影响 UI（推断）；8 未测，不要正式使用；改前备份（弹药对象被多个 TMountedWeaponDescriptor 共享）。 |
| 改键 8 的 2 秒/5 项 | `TMouseCursorAnimationSoftware.TextureList`/`AnimationDuration`（键 8 目标 #115080） | 克隆 #115068 → 克隆 #115080 → 改 TextureList 或 Duration → 克隆定义指向克隆动画 → `WeaponCursorList{8}` 换 value；勿改原 #115088/#115080。 |
| 增加/删除键 | `#115047.WeaponCursorList` MapList | **未测、不推荐**；键域可能被引擎当固定枚举。若要试，备份并用 T-WEAPONCURSOR-05 观察。 |

**千万不要**：

- 不要直接改 `#115047` 的其它字段；它经 `#115040` 同时供 SelectionFeedbackManager (#115034) 与 ProductionFeedbackManager (#115035) 使用。
- 不要把 `#115088` 的 5 个列表项去重成 1 个；不要把 `AnimationDuration` 删掉后假定默认是 2.0。
- 不要把本类的 `OverrideRelativeTextPlacement` 当成 `TUICursorDefinition.RelativeTextPlacement` 或 `RelativeTargetPointerPlacement`；不要当像素/热点改。
- 不要改 NDF 的 FileName 却不放 TGV；不要随意使用未引用的 3 张 TacticalCursors（Forbidden / SelectionPointer / SquarePointer）当替代图（未测）。
- 不要把本类当 TOPO/EXPR 名对象搜索；它们都无名字，只靠 `#115047.WeaponCursorList` 的 value 可达。

## 8. 坑（速查）

1. **不是单位/武器模块**：反向闭包只有 5 个 UI 祖先；T-34 前向闭包 295 个对象交集 0。
2. **两类光标别混**：本类 `WeaponCursorList` 键 1–8；`TUICursorDefinition` 的 `CursorList` 键 0–11。不要互套键/字段。
3. **三个坐标字段别互套**：本类 `OverrideRelativeTextPlacement` ≠ `TUICursorDefinition.RelativeTextPlacement` ≠ `TMouseCursorAnimationSoftware.RelativeTargetPointerPlacement`。
4. **两字段全 8/8 必填**：没有可选字段；缺省回落未知（T-WEAPONCURSOR-06）。
5. **`WeaponCursorList` 在 #115047 上**（不在本类），MapList<UInt32,…>；改 value 不是改 id。当前 id=`115060+key` 是本构建巧合。
6. **#115047 共享**：#115040 的 Selection/Production 两个反馈管理器共用；别顺手改其它字段。
7. **#115088 在 #115080.TextureList 中 ×5**：改它影响键 8 的 5 项；先 clone。#115081–#115087 各只有 1 个入边。
8. **TextureList 长度不是随便的**：7 个 =1；键 8 =5 个相同引用 + AnimationDuration=2.0（仅它）；去重/复制前先测。
9. **无 debug/TOPO/EXPR 名**：8 定义 + 8 动画 + 8 纹理全部 0 导出名；不能按名搜；不要套用 `$/GFX/Everything/Curseur_*`。
10. **改 FileName 前先有 TGV**：真实资源是 commoninterface.ppk 里的小写 .tgv；8 张现成 TGV 全 146×146、A8R8G8B8_LIN、mip 1。
11. **键 1–7 ↔ `WeaponCursorType` 是强推断**（贴图名 + 分布 + TypeArme 吻合，但无引用边）；键 8 无弹药取值，可能是压制火力指令/状态光标。
12. **`WeaponCursorType` 有 177 个缺失**且无 0/8；缺省/非法值的兜底未知。
13. **Float32 精度**：1.1→1.100000023841858；0.95→0.949999988079071；不要取整或写成字符串。
14. **TacticalCursors 11 张只用 8 张**；另 3 张入度 0（Forbidden 146×146 / SelectionPointer 64×64 / SquarePointer 64×64）。
15. **别串链到硬件**：`TMouseCursorAnimationSoftware.TextureList` 是 List<TUIResourceTexture>；硬件 `TMouseCursorAnimation.TextureList` 是单个 ObjectReference→TResourceDescriptorTextureAnimation（FileNameList 字符串），不用 TUIResourceTexture。

## 9. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行；本子 Agent 未启动游戏）

| id | 状态 | 做什么 | 观察 / 预期 |
|---|---|---|---|
| **T-WEAPONCURSOR-01** | not_run | 用 T-34 #19914 的弹药 #87905（TAmmunition，原 `WeaponCursorType=4`；被多个 TMountedWeaponDescriptor 共享，先备份）设 1,2,3,4,5,6,7,8 各一次；战术战斗选中 T-34，在清晰 LOS/有效射程内瞄准敌方，截图准星并对照 8 张 TacticalCursors 图标 | 1–7 依次对应 UnguidedMissile/GroundMissile/AirMissile/Canon/FastCanon/MG/artillery → 确认数值=key；8 若也出现 SuppressFire → 弹药 8 有效；否则 key8 另路（转 05）；对不上则记录实际映射 |
| **T-WEAPONCURSOR-02** | not_run | 克隆 #115061→D，仅改 `D.OverrideRelativeTextPlacement` 为 (0.5,2.0)（再试 (0.1,0.1)）；`WeaponCursorList{1}`→D；用 WeaponCursorType=1 的弹药在战术战斗瞄准，截图文字/标记；与保留原值 (0.5,1.1) 对照 | 文字随 D 移动 → 证实是相对文字位置覆盖，可反推原点/轴向/单位；完全不动 → 字段可能只在特定状态生效或文字层另有所属；布局错乱 → 记录边界 |
| **T-WEAPONCURSOR-03** | not_run | 克隆 #115064→D、#115076→A、#115085（FastCanon）→B；A.TextureList[0]→B；D.SoftwareMouseCursorAnimation→A；`WeaponCursorList{4}`→D；T-34（WC4）瞄准截图 | 若 Canon 图变 FastCanon 图 → 图标来自本类→软件动画→TextureList→TUIResourceTexture 链、clone 链可用；若仍 Canon → 缓存/按名/另有覆盖；不改 #115085 本体 |
| **T-WEAPONCURSOR-04** | not_run | 克隆 #115068→D、#115080→A；三组：(a) TextureList=克隆 #115088×5、Duration=2.0；(b) 只留 1 个克隆 #115088、Duration=2.0；(c) 5 个不同图（#115081/#115082/#115084/#115085/#115086 的克隆）、Duration=2.0；都让 `WeaponCursorList{8}`→D 并触发键 8，录屏/逐帧 | 5 个不同图按序播放 → 是帧序列（键 8 的 5 个重复=5 帧）；单元素仍 2s → Duration 不按长度；只闪一下/不显示 → 长度参与时长；看不出区别 → 重复可能是占位/由别处驱动 |
| **T-WEAPONCURSOR-05** | not_run | 克隆 #115068→D，D.SoftwareMouseCursorAnimation→克隆 #115073（UnguidedMissile）或只读借用 #115073，D.Override=(0.5,1.7)，`WeaponCursorList{8}`→D；在战术战斗发 Suppress Fire/压制射击指令（若有）或依 01 用 WeaponCursorType=8，观察是否出现改后的图标/位置。第二段：备份副本中 `WeaponCursorList{9}`→克隆 #115068，测试弹药 WC=9，观察是否被读 | 压制指令中出现改后图标 → 键 8 是压制火力类光标；key9 可用 → 键域可扩展；无效/回落 → 键域固定或该字段不直接驱动选择 |
| **T-WEAPONCURSOR-06** | not_run | 克隆 #115061→D，删除 `D.OverrideRelativeTextPlacement`（若编辑器允许），`WeaponCursorList{1}`→D，用 WC=1 触发观察/截图；对照原值 (0.5,1.1)。可选再删 `SoftwareMouseCursorAnimation`（先备份） | 仍显示且位置等于 `TUICursorDefinition.RelativeTextPlacement` 或软件动画 `RelativeTargetPointerPlacement` → 有基准回落；崩溃/不显示/位置异常 → 缺省没有安全默认，克隆必须保留两字段 |

> 未执行、未启动游戏；JSON 里 6 条 `tests` 的 `status` 均为 `not_run`，`result` 写明“未执行 + 预期/判读”。
>
> 与同批 `TMouseCursorAnimationSoftware` 深档的实验有部分重叠：本档 `T-WEAPONCURSOR-01/03/04/05/06` 分别与 `T-MCAS-05/01/04·03/05/06` 有重合片段，建议 lead 合并到同一测试批次执行（保留各自观察项）。

## 10. 未知项（open questions）

1. **key 1–8 的完整运行时语义**：1–7 只是由 8 张图标文件名 + `TAmmunition.WeaponCursorType` 的 1–7 分布/TypeArme 族群逐项吻合推断；没有引用边或代码证明引擎按同号数值查表。键 8（SuppressFire）无 `WeaponCursorType=8` 弹药；是压制火力命令光标、某种目标/武器状态，还是遗留槽，未定。
2. **`OverrideRelativeTextPlacement` 的语义/单位/原点/基准**：覆盖谁（`TUICursorDefinition.RelativeTextPlacement`？屏幕坐标？目标点？），x/y 是否归一化 0..1、y 轴向、是否随分辨率缩放；为何 1–7=(0.5,1.1)、键 8=(0.5,0.95)；`override` 是否意味着有激活条件。无代码/实验证据。
3. **`TMouseCursorAnimationSoftware` 的 TextureList/AnimationDuration 语义**（跨类）：7 个槽列表长度 1 且无 Duration；键 8 是 5 个完全相同 #115088 + 2.0。5 个重复是 5 帧/5 段脉冲/5 次闪烁/列表规范化？2.0 单位是否秒？同批 `TMouseCursorAnimationSoftware` 深档已给出：C++ 偏移 +0x28 构造清零、vtable 槽 7 在空 `TextureList` 时再把 Duration 清 0，因此 7 个未写 Duration 的对象默认很可能是 0（未写≠显式 0，但构造器清零）；推测 2.0 是整段动画秒数、无除以帧数的代码。帧间表现/单位仍未实测（T-WEAPONCURSOR-04 / T-MCAS-03/04）。
4. **`RelativeTargetPointerPlacement`（8/8 (0.5,0.5)）与 `OverrideRelativeTextPlacement` 的组合、单位、原点**；它是否就是软件光标热点（软件动画没有 HotSpot 字段）？是否按 146×146 贴图归一化？三者谁覆盖谁未知。
5. **`WeaponCursorList` 与 `CursorList` 的优先级/组合**：武器类型槽（1–8）与光标状态槽（0–11：NoLOS/OutOfRange/无效目标等，状态名也未完全确定）同时成立时，谁覆盖谁、是否叠加（硬件光标 + 软件武器图标 + 文字）？这些状态下还显示软件武器光标吗？无代码/未测。
6. **缺字段/无效引用/非法 key 的兜底**：`OverrideRelativeTextPlacement` 缺失、`SoftwareMouseCursorAnimation` 为 null/指向错误类、key 缺失、值 0/8/9、`WeaponCursorType` 越界时会显示默认/空白/无软件光标/崩溃？全未测。
7. **键域是否固定**：`WeaponCursorList` 是普通 MapList<UInt32,…>、原版 1..8 连续；增加 key 9+、删除、重排、id 与 key 脱钩是否被引擎读取，还是按固定 enum 查表？未知（T-WEAPONCURSOR-05）。
8. **贴图如何被绘制/锚点**：8 张都 146×146、A8R8G8B8_LIN、1 mip；本类/软件动画没有 HotSpot/宽高/缩放字段。软件光标的锚点是贴图内容固定、引擎内建，还是 `RelativeTargetPointerPlacement`？非 100% UI 缩放下是否缩放？未测。
9. **`WeaponCursorType` 缺失（177/2092）或未知值的默认武器光标**：是否用 `#115047.DefaultHardwareCursor` / `BlankHardwareCursor` / `TMouseCursorAnimation` 兜底？未证。
10. **另 3 张 TacticalCursors 的用途**（#115137 Forbidden.png 146×146、#115138 SelectionPointer.png 64×64、#115139 SquarePointer.png 64×64，mask 同 4210688，入度 0）：是否可被软件光标链引用？是遗留还是别处按名使用？未测。
11. **无 EXPR/TOPO/debug 名**：8 个定义、8 个软件动画、8 个纹理都只靠父表值可达。引擎是否还有按 id/内部顺序的硬编码？`#115047.WeaponCursorList` 的 8 个 value 是否是唯一入口？无法从静态 NDF 证明。

## 11. 来源 / 复现

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式）；`data/reports/schema_reference.json` → `TUIWeaponCursorDefinition`（objects 8；props 2，fill 8/8，samples 见 §3）及 `TAmmunition`/`TMouseCursorAnimationSoftware`/`TUICursorDefinition`/`TUIResourceTexture` 条目；`data/reports/schema_classes.json`；`data/reports/vfs_index.json`。
- `docs/UNIT_SCHEMA.md` L415（TUIWeaponCursorDefinition 8 / 2 / `OverrideRelativeTextPlacement`,`SoftwareMouseCursorAnimation`）、L416（TMouseCursorAnimationSoftware 8 / 3）、L164（WeaponCursorType 旧摘要，已被数据更正）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4、§6；`docs/NDF_FORMAT.md` §3/§5。
- `docs/modules/00-overview.md`；`docs/modules/03-visual.md`（grep 0 命中）；`docs/modules/DEEP_COVERAGE.md` L195/L214。
- 既有深档：`docs/modules/deep/TUICursorDefinition.md` / `.json`（§4.1 兄弟表；§6.1 字段块；§7 坑 6）；`docs/modules/deep/TUIResourceTexture.md` / `.json`（§2.2 mask、§2.5 入引用、§3.4 PPK→TGV、§4 11 张 TacticalCursors、#115080 #115088×5）；`docs/modules/deep/TMouseCursorAnimation.md` / `.json`（硬件光标交叉引用）；`docs/modules/deep/TMouseCursorAnimationSoftware.md` / `.json`（同批深档，2026-12-21：`TextureList` 为 `TVectorWithInSituStorage<PAVTUIResourceTexture,1>`、C++ 偏移 +0xc/+0x20/+0x28、vtable 槽 7 空列表清零、`T-MCAS-01..06`）；`docs/modules/deep/TAmmunition.md` §7.4（WeaponCursorType 分布/TypeArme 交叉推断）。
- 社区/仓库：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（41 行；无光标字段）、`weapons.md` L19（WeaponCursorType=Command/UI classification）、`interface.md`（无本类）；整个 Toolkit md 无本类关键词。`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L51/L161（汇总级提及，无字段级）。
- 旧审计：`archive/shelved/bigmek_data/schema/class_schema_all.json`（8/2，两属性 occurrences 8）、`component_audit.json`（旧中文名“武器准星”，count 8，sample_ids、missing_props）；`archive/shelved/reverse_engineering/re_rtti.txt` L8312–8313、L13683–13688、L13701–13705、L13713、L13717。
- `data/orig/WarGame3.exe.orig`（只读）：字段名块 0x161D708 / 0x161D724 / 0x161D744；相邻 0x161D668 / 0x161D6BC / 0x161D764 / 0x161D7C0；xref 0x1303DB3（类）、0x130648B、0x13064A4、0x13060B1（WeaponCursorList）；字段注册函数 0x1306480 的 +0xc/+0x10；属性字符串 `WeaponCursorType` 0x15BDDB8 的 xref 0xC336CD。
- VFS/PPK（只读，经 `core/game_data.py::GameData()`）：全 VFS 12,093 个 `.ndfbin` 扫描（仅主库命中）；`commoninterface.ppk` 内嵌 EDAT 读 8 张 TGV 头（146×146、A8R8G8B8_LIN、mip1）与 3 张未使用 TacticalCursors。
- Web（2026-12-21）：`"TUIWeaponCursorDefinition" Wargame Red Dragon`、`"SoftwareMouseCursorAnimation" "OverrideRelativeTextPlacement"`、`"WeaponCursorList" "TUITacticalShootingCursorResource"`、`Wargame Red Dragon "WeaponCursorType" cursor modding`；无字段级命中。泛化结果：[ndf-parse 文档](https://ulibos.github.io/ndf-parse/v0.1.2/pages/docs.html)、[ResidentMario/wargame-data](https://github.com/ResidentMario/wargame-data)、[PCGamingWiki Wargame: Red Dragon](https://www.pcgamingwiki.com/wiki/Wargame:_Red_Dragon)、[wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools)。
- 复现：`python core\ndf_explore.py props TUIWeaponCursorDefinition`；`python core\ndf_explore.py class-objs TUIWeaponCursorDefinition --limit 20`；`python core\ndf_explore.py object 115061 --depth 2`；`python core\ndf_explore.py object 115068 --depth 2`；`python core\ndf_explore.py object 115047 --depth 1`。只读、未改 `data/ndf/everything.ndfbin`。
