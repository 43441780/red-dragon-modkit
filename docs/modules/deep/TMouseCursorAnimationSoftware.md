# TMouseCursorAnimationSoftware · 鼠标光标动画（软件武器光标动画描述符）

> 子 Agent：`deep-cursorsoft` · 2026-12-21 · goal 暂停中（未调 update_goal） · 只读分析、未启动游戏
> 状态：`needs_test` · 置信：**确定**（结构/计数/引用/EXE 注册） + **推测**（字段运行时语义，见 §9）
> 数据：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65…dc2c8`；1,578,004 B；126,019 对象 / 375 类 / 1,996 属性 / 30,258 TOPO）
> 类：`class_id = 312`（375 类中的第 312 个） · 8 实例 · 3 个声明属性（PROP#1735–1737）
> 机器可读版：`data/modules/deep/TMouseCursorAnimationSoftware.json`

---

## 0. 一句话

**软件武器光标（游戏自绘的射击准星）的动画描述符**：8 个对象经 `TUIWeaponCursorDefinition.SoftwareMouseCursorAnimation` 一一挂在全局 UI 资源 `#115047 TUITacticalShootingCursorResource.WeaponCursorList` 的 **8 个键（1–8）** 下；每个对象含一个 `TUIResourceTexture` 列表（`TextureList`）、目标指针相对锚点（`RelativeTargetPointerPlacement`，8/8=(0.5,0.5)）和可选的动画时长（`AnimationDuration`，仅键 8 `SuppressFire`=2.0，列表是一张图重复 5 次）。**完全不是硬件鼠标光标链**（那是 `TUICursorDefinition → TMouseCursorAnimation → TResourceDescriptorTextureAnimation`），也不存像素。

---

## 1. 在对象图里的位置

```text
TWorldInterface（UI 根，未展开）
  └─ … TCurrentSelectionFeedbackManager / TCurrentProductionFeedbackManager …
       └─ #115040 TUIWargame2TacticalShootingFeedbacksResource
            ├─ CursorResource → #115047 TUITacticalShootingCursorResource      (唯一实例)
            │     ├─ BlankHardwareCursor → #113826 TMouseCursorAnimation
            │     ├─ DefaultHardwareCursor → TRAN[283] …                      (硬件光标)
            │     ├─ CursorList    MapList {0..11} → TUICursorDefinition #115049–#115060  (硬件槽)
            │     ├─ TextStyle_* / CursorColor_* / BlinkInterval …
            │     └─ WeaponCursorList MapList<UInt32,TUIWeaponCursorDefinition> {1..8}
            │           1 → #115061 ─ SoftwareMouseCursorAnimation → #115073 TMouseCursorAnimationSoftware
            │           2 → #115062 ─────────────────────────────────→ #115074
            │           3 → #115063 ─────────────────────────────────→ #115075
            │           4 → #115064 ─────────────────────────────────→ #115076   ← T-34 主炮（WeaponCursorType=4）
            │           5 → #115065 ─────────────────────────────────→ #115077
            │           6 → #115066 ─────────────────────────────────→ #115078   ← T-34 机枪（WeaponCursorType=6）
            │           7 → #115067 ─────────────────────────────────→ #115079
            │           8 → #115068 ─────────────────────────────────→ #115080   ← SuppressFire（5 帧同图 + 2.0）
            │                  │
            │                  └─ SoftwareMouseCursorAnimation → 本类（8 个，各入度 1）
            │                         ├─ TextureList List → TUIResourceTexture #115081–#115088
            │                         ├─ RelativeTargetPointerPlacement EugFloat2 (0.5, 0.5)
            │                         └─ AnimationDuration Float32 2.0（仅 #115080）
            └─ LoSResource → #113876 TUITacticalShootingLoSResource
```

- 本级**只有**一声入边：`TUIWeaponCursorDefinition.SoftwareMouseCursorAnimation`（8 个对象各 1 条）。
- 8 个 `TUIWeaponCursorDefinition` 各自也只被 `#115047.WeaponCursorList` 引用 1 条；`#115047` 只被 `#115040.CursorResource` 引用。
- **不在任何单位的 ObjectReference 闭包里**：T-34_85M `#19914` 的 295 对象闭包不含本类，也不含 `#115047`。它是全局 UI 单例资源；T-34 只是**数据上的间接对应**：主炮 AP `#87905` / HE `#87906` 的 `WeaponCursorType=4` → 键 4 → `#115064 → #115076 → #115084 Canon.png`；机枪 `#81197` 的 `WeaponCursorType=6` → 键 6 → `#115066 → #115078 → #115086 MG.png`。

### 1.1 八条链一览

| key | TUIWeaponCursorDefinition | 本类（Software） | TUIResourceTexture | 图片 | OverrideRelativeTextPlacement |
|---:|---:|---:|---:|---|---|
| 1 | #115061 | #115073 | #115081 | `UnguidedMissile.png` | (0.5, 1.1) |
| 2 | #115062 | #115074 | #115082 | `GroundMissile.png` | (0.5, 1.1) |
| 3 | #115063 | #115075 | #115083 | `AirMissile.png` | (0.5, 1.1) |
| 4 | #115064 | #115076 | #115084 | `Canon.png` | (0.5, 1.1) |
| 5 | #115065 | #115077 | #115085 | `FastCanon.png` | (0.5, 1.1) |
| 6 | #115066 | #115078 | #115086 | `MG.png` | (0.5, 1.1) |
| 7 | #115067 | #115079 | #115087 | `artillery.png` | (0.5, 1.1) |
| 8 | #115068 | #115080 | #115088 ×5 | `SuppressFire.png` | (0.5, 0.95) |

- 键 1–7 与 `TAmmunition.WeaponCursorType` 1–7 的对应是**推断**（贴图名 + 弹药交叉表，见 §2.5）；键 8 在原版弹药里**没有** `WeaponCursorType=8` 对应。
- 全部 8 个 `RelativeTargetPointerPlacement` 都是 **(0.5, 0.5)**；`AnimationDuration` 只有键 8 `#115080` = **2.0**。
- 注意这三个 Placement 字段别混：
  - 本类 `RelativeTargetPointerPlacement`：8/8=(0.5,0.5)；
  - `TUIWeaponCursorDefinition.OverrideRelativeTextPlacement`：7×(0.5,1.1)，键8=(0.5,0.95)；
  - `TUICursorDefinition.RelativeTextPlacement`（硬件槽）：如 (0.5,1.5)/(0.9,0.9)。

---

## 2. 全库数据画像

### 2.1 声明属性（正好 3 个）

从 `everything.ndfbin` PROP 节按 `class_id=312` 取，声明顺序：

| # | 属性 | 类型 | prop id | C++ offset | 填充 | 值（全 8 实例） |
|---:|---|---|---:|---:|---:|---|
| 1 | `TextureList` | List（List<ObjectReference→TUIResourceTexture>） | 1735 | 0x0c | 8/8 | 7 个 List[1]；#115080 List[5]（同一 #115088 ×5） |
| 2 | `RelativeTargetPointerPlacement` | EugFloat2 | 1736 | 0x20 | 8/8 | (0.5, 0.5) ×8 |
| 3 | `AnimationDuration` | Float32 | 1737 | 0x28 | 1/8 | 2.0 ×1（#115080） |

- 与 `data/reports/schema_reference.json` 的 `objects=8`、3 props、used 8/8/1（fill 1.0/1.0/0.125）、samples 完全一致。
- **没有第四属性**；没有 `ClassNameForDebug`、`_ShortDatabaseName`、`Ensure…`、`UsefulnessMask` 之类的本类字段（mask 在目标 TUIResourceTexture 上）。
- 类型细节：`TextureList` 是 `List` 的 ObjectReference 元素（不是 TableStringFile，也不是单个 ObjectReference）。EXE 的 RTTI 把它定成 `TVectorWithInSituStorage<PAVTUIResourceTexture,1,…>`（§5）。`RelativeTargetPointerPlacement` 是两个 float32 的 `EugFloat2`（8 字节）；`AnimationDuration` 是 4 字节 Float32。

### 2.2 8 个实例总表

| id | 属性数 | key | TUIWeaponCursorDefinition | TextureList | 目标文件 | RelativeTargetPointerPlacement | AnimationDuration | OverrideRelativeTextPlacement |
|---:|---:|---:|---:|---|---|---|---|---|
| 115073 | 2 | 1 | 115061 | [115081] | UnguidedMissile.png | (0.5,0.5) | — | (0.5,1.1) |
| 115074 | 2 | 2 | 115062 | [115082] | GroundMissile.png | (0.5,0.5) | — | (0.5,1.1) |
| 115075 | 2 | 3 | 115063 | [115083] | AirMissile.png | (0.5,0.5) | — | (0.5,1.1) |
| 115076 | 2 | 4 | 115064 | [115084] | Canon.png | (0.5,0.5) | — | (0.5,1.1) |
| 115077 | 2 | 5 | 115065 | [115085] | FastCanon.png | (0.5,0.5) | — | (0.5,1.1) |
| 115078 | 2 | 6 | 115066 | [115086] | MG.png | (0.5,0.5) | — | (0.5,1.1) |
| 115079 | 2 | 7 | 115067 | [115087] | artillery.png | (0.5,0.5) | — | (0.5,1.1) |
| 115080 | 3 | 8 | 115068 | [115088 ×5] | SuppressFire.png | (0.5,0.5) | **2.0** | (0.5,0.95) |

- 8 个 id 是**连续**的 115073–115080，与 `TUIWeaponCursorDefinition` 115061–115068、`TUIResourceTexture` 115081–115088 三段分别连续。
- 全部 `top=False`（不在 TOPO）；EXPR 树无导出名指向本类；无 `ClassNameForDebug` / `_ShortDatabaseName`（命名只能按 id 或从 #115047 进入）。

### 2.3 值分布 / 填充

- `RelativeTargetPointerPlacement`：`(0.5, 0.5)` ×8（唯一值）。
- `AnimationDuration`：`2.0` ×1（#115080）；其余 7 个**字段缺失**（稀疏 NDF；不是显式 0）。Float32 精确 2.0。
- `TextureList` 长度：`1` ×7、`5` ×1；总元素 12 次；**去重后只有 8 个不同目标**（#115081–#115088）。
- 目标入度：#115081–#115087 各 1；#115088 = 5（全部来自 #115080 的列表元素重复）。
- 每个本类对象入度 = 1；无共享；无其它字段引用。
- 表达式/顶层：`top=False` ×8；EXPR 0 个导出；30,258 个 TOPO 项里没有本类。

### 2.4 入边 / 出边 / 共享 / 可达性

**出边（ObjectReference）**：12 条，全部是 `TextureList` 的列表元素：

```text
115073 → [115081]      115074 → [115082]      115075 → [115083]      115076 → [115084]
115077 → [115085]      115078 → [115086]      115079 → [115087]
115080 → [115088, 115088, 115088, 115088, 115088]
```

**入边（全库所有 ObjectReference/List/MapList/Map 递归扫描）**：8 条，全部来自 `TUIWeaponCursorDefinition.SoftwareMouseCursorAnimation`：

| 来源 TUIWeaponCursorDefinition | 来源字段 | → 本类 |
|---:|---|---:|
| #115061 | SoftwareMouseCursorAnimation | #115073 |
| #115062 | SoftwareMouseCursorAnimation | #115074 |
| #115063 | SoftwareMouseCursorAnimation | #115075 |
| #115064 | SoftwareMouseCursorAnimation | #115076 |
| #115065 | SoftwareMouseCursorAnimation | #115077 |
| #115066 | SoftwareMouseCursorAnimation | #115078 |
| #115067 | SoftwareMouseCursorAnimation | #115079 |
| #115068 | SoftwareMouseCursorAnimation | #115080 |

- **全库没有第二个类/字段引用本类**（inbound 总数=8；每对象入度 1）。
- 共享：**没有跨对象共享**。唯一的“重复”是 #115080 的 `TextureList` 把 **同一个** #115088 引用 5 次。#115088 总入度 5，全是 #115080 的列表元素；其它 7 张图入度各 1。
- 上溯（完整固定）：`#115047.WeaponCursorList{1..8}` → 8 个 `TUIWeaponCursorDefinition`（各入度1）→ 本类 8 个（各入度1）→ 8 个 `TUIResourceTexture`（#115088 入度5，其余1）；`#115047` ← `#115040.CursorResource`（唯一入边）。

### 2.5 上游 TUIWeaponCursorDefinition & WeaponCursorType 对照

`TUIWeaponCursorDefinition`（class_id 311，8 实例）有且只有 2 个字段：

- `SoftwareMouseCursorAnimation` — ObjectReference，8/8 → 本类 #115073–#115080；
- `OverrideRelativeTextPlacement` — EugFloat2，8/8：7×(0.5, 1.100000023841858)，键8=(0.5, 0.949999988079071)。

`#115047.WeaponCursorList` 是 `MapList<UInt32,TUIWeaponCursorDefinition>`，键恰好 `1,2,3,4,5,6,7,8`（**不是 0 起点**；不是 0–11 的 `CursorList`，后者是硬件槽 `TUICursorDefinition`）。

**WeaponCursorType 实测**（`TAmmunition` 2,092 个，1,915 个有值）：

| 值 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 弹药数 | 99 | 185 | 175 | 498 | 159 | 533 | 266 | **0** |

- 177/2,092 个弹药**没有** `WeaponCursorType`。
- 按贴图名与 `TAmmunition` 深档的交叉表推断（**未实机验证**）：1=LAW/火箭巢（UnguidedMissile）、2=ATGM/SSM/AGM/反辐射（GroundMissile）、3=防空/空空（AirMissile）、4=炮（Canon）、5=机炮（FastCanon）、6=轻武器（MG）、7=火炮/迫击炮/MLRS/炸弹（artillery）。**键 8 = SuppressFire 没有 WeaponCursorType=8 对应**。
- T-34：主炮 AP #87905、HE #87906 的 `WeaponCursorType=4` → 键4 `#115064 → #115076 → #115084 Canon.png`；机枪 #81197=6 → 键6 `#115066 → #115078 → #115086 MG.png`；可达弹药 #20901、#59028 无该字段。
- 关系是骨架/推理，不是已证的读取代码：本类与 `TUIWeaponCursorDefinition` 的相对应关系来自数据，不来自反汇编（见 §9-1）。

### 2.6 8 个目标 TUIResourceTexture / TGV

8 个 target 都是 `TUIResourceTexture`（class_id 78），均位于 `GameData:/Assets/2D/Interface/Common/TacticalCursors/`：

| id | FileName（逻辑路径，完整前缀 `GameData:/Assets/2D/Interface/Common/TacticalCursors/`） | UsefulnessMask | AsynchronousTextureSourceCarac | TGV 大小 | TGV 头 |
|---:|---|---:|---|---:|---|
| 115081 | UnguidedMissile.png | 4210688 | TRAN #66 | 2,192 B | v2/comp1/146×146/A8R8G8B8_LIN/1 mip |
| 115082 | GroundMissile.png | 4210688 | TRAN #66 | 2,720 B | 同上 |
| 115083 | AirMissile.png | 4210688 | TRAN #66 | 3,128 B | 同上 |
| 115084 | Canon.png | 4210688 | TRAN #66 | 2,140 B | 同上 |
| 115085 | FastCanon.png | 4210688 | TRAN #66 | 2,112 B | 同上 |
| 115086 | MG.png | 4210688 | TRAN #66 | 3,208 B | 同上 |
| 115087 | artillery.png | 4210688 | TRAN #66 | 2,732 B | 同上 |
| 115088 | SuppressFire.png | 4210688 | TRAN #66 | 1,984 B | 同上 |

- 包内实际路径：`pc/texture/assets/2d/interface/common/tacticalcursors/*.tgv`（小写）。8/8 存在于 `commoninterface.ppk` 的内层 EDAT（5,339 个 TGV）中；该目录一共 11 条（另 3 条 Forbidden / SelectionPointer / SquarePointer，64×64 或 146×146，不属于本类当前引用）。
- TGV 头全部：`version=2`、`is_compressed=1`、`image 146×146`、`mip_count=1`、`pixel_format=A8R8G8B8_LIN`（RGBA 32bpp；解压后像素 146×146×4=85,264 B，包内文件 1,984–3,208 B，`is_compressed=1`）。
- `UsefulnessMask=4210688`（0x404000 = bit22+bit14）与 `TResourceDescriptorTextureAnimation` 的 10 个硬件光标动画同码；全库只有这两类（10+11=21 个对象）用这个值。位义未知，不是 LOD；原样保留。
- `AsynchronousTextureSourceCarac` 是 TRAN 引用（不是 ObjectReference），全 8 个 = TRAN #66 `Typeface3D_Title_CompensatePostProcess`；不要写成 `@66`，也不要在克隆时丢。
- 目标 TUIResourceTexture 的入度：115081–115087 各 1；115088 = 5。

### 2.7 与硬件光标家族对照（最重要的“别混”）

| | **本类 TMouseCursorAnimationSoftware** | TMouseCursorAnimation | TResourceDescriptorTextureAnimation | TUICursorDefinition |
|---|---|---|---|---|
| 用途 | **软件武器准星**（游戏自绘，键1–8） | **硬件鼠标光标**帧动画 | 硬件光标的帧图列表叶子 | 键0–11的硬件光标槽 |
| 实例数 | 8（#115073–115080） | 10（#113826…） | 10 | 12 |
| 引用入口 | TUIWeaponCursorDefinition.SoftwareMouseCursorAnimation | TUICursorDefinition.HardwareMouseCursorAnimation / #115047.BlankHardwareCursor | TMouseCursorAnimation.TextureList | #115047.CursorList |
| 主要字段 | TextureList( List→TUIResourceTexture)、RelativeTargetPointerPlacement=EugFloat2、AnimationDuration(可选) | AnimationCycleTime、TextureList(单个 ObjectRef)、HotSpotX/Y、IgnoreContent | FileNameList(List<TableStringFile>)、UsefulnessMask | HardwareMouseCursorAnimation(union)、RelativeTextPlacement |
| 贴图 | TUIResourceTexture → 146×146 PNG → .tgv（A8R8G8B8） | .tga 逻辑路径 → .tgv（32/64×32/64） | 逐帧 .tga 路径列表 | （不直接持图） |
| 热点/锚点 | RelativeTargetPointerPlacement（0.5,0.5，归一化推断） | HotSpotX/HotSpotY（像素） | 无 | RelativeTextPlacement（文本） |
| 时长 | AnimationDuration=2.0（仅 #115080）；**EXE 槽7 无除法** | AnimationCycleTime；EXE 槽7 求 cycle/帧数=每帧时长 | 无 | 无 |
| 所属对象 | #115047.WeaponCursorList | #115047.CursorList / BlankHardwareCursor | 由 TMouseCursorAnimation.TextureList 指向 | #115047.CursorList |

- 两条链**共享同一个宿主** `#115047 TUITacticalShootingCursorResource`、共享 `UsefulnessMask=4210688` 的家族码，但对象/字段/类完全不同，互不引用。
- `TMouseCursorAnimation` 的 10 个 `Curseur_*` 全在 `Curseur` 目录；本类 8 个在 `TacticalCursors` 目录。

---

## 3. 三个声明属性逐条

### 3.1 `TextureList` — List，8/8，C++ +0x0c

**含义（数据可证的部分）**：每个元素是一个 `ObjectReference → TUIResourceTexture`（class 78）。它不是路径字符串，不是 `TResourceDescriptorTextureAnimation`，也不是单个 ObjectReference。EXE RTTI 证实 C++ 类型是 `TVectorWithInSituStorage<PAVTUIResourceTexture,1,…>`，字段偏移 0x0c。

**值**：
- 7 个对象都是 List[1]，各自唯一一张图：115073→[115081]、115074→[115082]、115075→[115083]、115076→[115084]、115077→[115085]、115078→[115086]、115079→[115087]；
- #115080（键8 SuppressFire）List[5]，5 项**全是** #115088（同一对象重复 5 次，不是 5 张不同图）。
- 全类 12 次引用 → 8 个不同目标。

**语义（推测）**：按 `AnimationDuration` 的存在（只有多帧的键8 有）、`TextureList` 的“帧列表”命名，推测是**按列表顺序播放的动画帧序列**（或至少是“多张候选帧”）。**未实机确认**：顺序/循环、重复项是否有意义、缺 `AnimationDuration` 时的播放速率都未知（T-MCAS-03/04）。

**怎么改**：
- 换图：先 clone `TUIWeaponCursorDefinition` + 本类 + 目标 `TUIResourceTexture`（或把本类 clone 的列表指向另一个**现成的同家族** TUIResourceTexture），再改目标图 `FileName` / 换 TGV，最后把 `#115047.WeaponCursorList{key}` 重接到克隆的 TUIWeaponCursorDefinition。
- 改长度=改帧数。给单帧对象加项前先做 T-MCAS-03，确定引擎确实按帧播放。
- 不要在唯一全局链上原地改；所有使用该 `WeaponCursorType` 的弹药/单位都共享它。
- **不要“去重” #115080**：它是原版数据（5×#115088）；如果为了克隆链而重建，保留 5 份和 2.0。

**常见错误**：把 `TextureList` 当字符串数组填 `"GameData:/...png"`；把目标写成 `TResourceDescriptorTextureAnimation`；找 `TMouseCursorAnimation.TextureList` 的单对象语义；漏掉目标 TUIResourceTexture 的 mask/TRAN。

### 3.2 `RelativeTargetPointerPlacement` — EugFloat2，8/8，C++ +0x20

**含义（推测，命名+数值）**：两个 float32 的“相对目标指针放置”。8/8 全 `(0.5, 0.5)`。推测是**准星贴图内目标指针（瞄准/命中点）的归一化锚点**：0=贴图左/上边，1=右/下边，0.5=图像正中心（146×146 → ≈73,73 px）。与硬件类的像素 HotSpot、与文本位置不是同一个东西。

**依据/反证边界**：
- 同族“文本位置”字段取 (0.5,1.1)、(0.5,0.95)、(0.5,1.5)、(0.9,0.9) 等可 >1 的值，说明这类 Placement 是**相对图尺寸的归一化坐标**而不是像素；本字段全 0.5 正好是 146×146 图的中心。
- 没有变化样本（全 8 同值）可进一步验证；原点/轴向/是否参与命中都未知。

**怎么改**：
- 先 clone 本类（及父 TUIWeaponCursorDefinition），再改两项。按推断：把 x 调小把目标点左移（渲染图相对鼠标右移），y 调小把目标点上移。用 T-MCAS-02 输入 (0,0)/(0.5,0.5)/(1,1) 验证。
- 未验证前保持 (0.5,0.5)。**不要填像素值**，不要把 HotSpotX/Y 的 1/2/16/32 抄过来，也不要把 `OverrideRelativeTextPlacement` 的 (0.5,1.1) 抄过来。

### 3.3 `AnimationDuration` — Float32，1/8，C++ +0x28

**含义（数据/EXE 可证 + 推理）**：
- 只有 `#115080`（键8 SuppressFire）写了 **2.0**；其余 7 个没有该字段。构造函数把 +0x28 清零，因此缺省默认=0。
- **EXE 槽7（0x1304220，本类专有）** 在加载/初始化后：
  ```text
  call 0x55d190                 ; 把 [this+8] 的 bit0 置 1
  cmp  dword ptr [this+0x18], 0 ; TextureList 的长度（vector size）
  jne  下一句(返回)
  mov  dword ptr [this+0x28], 0 ; AnimationDuration=0
  ret  4
  ```
  即 **TextureList 为空 ⇒ AnimationDuration 强制清零**；非空则保留加载值。这是“无帧则无动画时长”的防御式逻辑。`this+0x18` 是向量长度由 TextureList 的 vector 写函数 0x13071f0 证实（+0x08 数据指针、+0x0c 长度、+0x10 容量，相对 field base=this+0x0c）。
- **槽7 不做除法**。对比硬件类 `TMouseCursorAnimation` 的槽7（0x747320）会把 AnimationCycleTime/帧数存成每帧时长；本类没有对应代码。因此“2.0 = 整段秒数”只是**推测**（与硬件动画的“整段周期”命名习惯一致），单位/整段还是每帧**未确认**。
- 若 2.0 是整段秒数：5 帧 → 0.4 s/帧。若 2.0 是每帧：5 帧 → 10 s。若 `AnimationDuration` 缺失（0）：单帧对象看起来无所谓，多帧对象会怎样未知。

**怎么改**：只有需要控制多帧动画速度才写；给别的对象加动画要先给其 `TextureList` 放 ≥2 个不同 TUIResourceTexture，再在**本类**加 `AnimationDuration`（不要写到 TUIWeaponCursorDefinition 上，它没有声明这个字段——会变成 schema 外属性）。单帧对象改它很可能看不到变化。验证：T-MCAS-03（2.0/1.0/4.0 对照）。

---

## 4. 典型样本（原样 dump）

### 4.1 键4 / T-34 主炮：#115076 与父/目标

```text
#115076  TMouseCursorAnimationSoftware  (top=False, 2 properties)
    TextureList                    List              [115084]
    RelativeTargetPointerPlacement EugFloat2         (0.5, 0.5)

父 #115064  TUIWeaponCursorDefinition
    SoftwareMouseCursorAnimation    ObjectReference   -> #115076
    OverrideRelativeTextPlacement   EugFloat2         (0.5, 1.100000023841858)

祖父 #115047.WeaponCursorList{4} = #115064

目标 #115084  TUIResourceTexture
    FileName                       TableStringFile   "GameData:/Assets/2D/Interface/Common/TacticalCursors/Canon.png"
    UsefulnessMask                 UInt32            4210688
    AsynchronousTextureSourceCarac TransTableReference TRAN[66] Typeface3D_Title_CompensatePostProcess
```

### 4.2 键8 SuppressFire（唯一动画样本）：#115080 与父/目标

```text
#115080  TMouseCursorAnimationSoftware  (top=False, 3 properties)
    TextureList                    List              [115088, 115088, 115088, 115088, 115088]
    RelativeTargetPointerPlacement EugFloat2         (0.5, 0.5)
    AnimationDuration              Float32           2.0

父 #115068  TUIWeaponCursorDefinition
    SoftwareMouseCursorAnimation    ObjectReference   -> #115080
    OverrideRelativeTextPlacement   EugFloat2         (0.5, 0.949999988079071)

祖父 #115047.WeaponCursorList{8} = #115068

目标 #115088  TUIResourceTexture  (入度 5，全来自 #115080)
    FileName                       TableStringFile   "GameData:/Assets/2D/Interface/Common/TacticalCursors/SuppressFire.png"
    UsefulnessMask                 UInt32            4210688
    AsynchronousTextureSourceCarac TransTableReference TRAN[66] Typeface3D_Title_CompensatePostProcess
```

### 4.3 最小对象（键1）#115073

```text
#115073  TMouseCursorAnimationSoftware  (top=False, 2 properties)
    TextureList                    List              [115081]   # 115081 = UnguidedMissile.png
    RelativeTargetPointerPlacement EugFloat2         (0.5, 0.5)
#115061 TUIWeaponCursorDefinition.SoftwareMouseCursorAnimation -> #115073
```

---

## 5. 运行时 / EXE / RTTI 证据（只读反汇编）

源：`data/orig/WarGame3.exe.orig`（30,103,040 B）、`archive/shelved/reverse_engineering/re_rtti.txt`、`re_xrefs.pkl`、`archive/shelved/tools_legacy/re_pe.py` + Capstone x86-32。地址为 VA（imagebase 0x400000）。

### 5.1 类注册 / 构造器 / vtable

- 类名字符串 `TMouseCursorAnimationSoftware`：VA **0x1a1e268**，唯一 xref = **0x1303993**（类注册包装 0x1303930）。在 `0x130398F` 起的压栈顺序：`push 0` / `push 0x2c`（实例大小）/ `push 0x1a1e268` / `push 0x1304840`（ctor）→ `call 0x54f140` → 结果存入 `[0x205f938]`。
- 构造器 **0x1304840**：`call 0x54ec90`（基类）→ `mov [esi],0x1a1e1bc`（vtable）→ 清零 `+0x14,+0x18,+0x1c,+0x20,+0x24,+0x28`（6 dword，共 24 字节）。对象大小 0x2c。
- vtable **0x1a1e1bc** 共 10 槽：

  | 槽 | 地址 | 备注 |
  |---:|---|---|
  | 0 | 0x1302e10 | 本类析构/释放 |
  | 1 | 0x5690b0 | 基类通用（共用） |
  | 2 | 0x1301560 | `mov eax,[0x205f938]; ret`（取类注册表） |
  | 3 | 0x557690 | 基类通用 |
  | 4 | 0x55ab50 | 基类通用 |
  | 5 | 0x55ac80 | 基类通用 |
  | 6 | 0x530b30 | 基类通用 |
  | **7** | **0x1304220** | **本类特有：空 TextureList ⇒ AnimationDuration=0** |
  | 8 | 0x55d5d0 | 基类通用（`or byte [ecx+8],2`） |
  | 9 | 0x563b90 | 基类通用 |

- 槽 7 反汇编（0x1304220，共 0x1b 字节）：
  ```text
  01304220  push esi
  01304221  push dword ptr [esp+8]
  01304225  mov  esi, ecx
  01304227  call 0x55d190            ; or byte ptr [ecx+8],1
  0130422C  cmp  dword ptr [esi+0x18],0
  01304230  jne  01304239
  01304232  mov  dword ptr [esi+0x28],0
  01304239  pop  esi
  0130423A  ret  4
  ```
- 字段归属：`+0x28` = AnimationDuration（§5.2）。`+0x18` = TextureList vector 的长度：vector 的写函数 **0x13071f0**（trait 槽）以 `[ecx+0xc]` 得到字段基址，`[base+0x08]` 当数据指针，`[base+0x0c]` 当长度、`[base+0x10]` 当容量；长度 <2 时把元素直接写到 `[base + size*4]` 内联区（ObjectReference 4 字节）。所以 `this+0x18` 恰是 `TextureList.size()`。→ 槽7 的语义确定：**当且仅当 TextureList 为空时把 AnimationDuration 设为 0**。

### 5.2 字段注册（三个偏移与 NDF 完全对应）

字段注册函数 **0x1305f70**（目标类注册表 `[0x205f938]`）：

| NDF 属性 | 传入 offset | trait helper | 备注 |
|---|---:|---|---|
| `TextureList` | **0x0c** | `0x13018b0` | 创建 0x10 字节 trait，vtable **0x1a1e8f4**；trait 槽2 返回 0x11（NdfType List）；槽6 0x1304020 / 槽7 0x1309080 处理该向量的读写 |
| `RelativeTargetPointerPlacement` | **0x20** | `0x544be0` | EugFloat2 trait |
| `AnimationDuration` | **0x28** | `0x544860` | Float32 trait |

- 注册顺序（PROP 声明顺序）`TextureList` → `RelativeTargetPointerPlacement` → `AnimationDuration`；无第 4 个注册。
- `0x13018b0` 的实现：分配 0x10 字节、以 name 构造基 trait、`[trait+0xc]=offset`、vtable=0x1a1e8f4。
- 类大小 0x2c、字段偏移 0x0c/0x20/0x28 与 RTTI 类型一致：vector 占 0x0c–0x1f（20 字节：内联槽 0x0c–0x13 + 指针/长度/容量 0x14–0x1f）；Placement 0x20–0x27（8 字节）；Duration 0x28–0x2b（4 字节）。

### 5.3 RTTI / 类型

`archive/shelved/reverse_engineering/re_rtti.txt`：

- L13666 `TPropertyTraits<TVectorWithInSituStorage<PAVTUIResourceTexture,1,allocator<...>>>`
- L13667–13670 `TPropertyTraits<refptr<TMouseCursorAnimationSoftware>>`、`TBasePropertyTraitsOfPointerLikeTypes<…>`、`TPropertyTraitsOfSubClassSpecialization<…>`、`TTypedDerivesFromTBaseClassPropertyTraits<…>`
- L13712 `TPropertyFastAndDumbReadWriteField<TVectorWithInSituStorage<PAVTUIResourceTexture,1,…>>` → **TextureList 的真实字段类型**
- L13713 `TPropertyFastAndDumbReadWriteField<refptr<TMouseCursorAnimationSoftware>>` → **TUIWeaponCursorDefinition.SoftwareMouseCursorAnimation 的字段类型**
- L13705 类型名条 `TMouseCursorAnimationSoftware@Wargame@Eugen@@` @ 0x1FA0580
- L13701–13705 相邻：TUICursorDefinition、TUIWeaponCursorDefinition、TUITacticalShootingCursorResource、TUITacticalShootingCursorRenderer、TMouseCursorAnimationSoftware。
- L13704 的 `TUITacticalShootingCursorRenderer` 在 EXE 里只有 RTTI 名字，没有类名字符串 xref；本轮**没能定位**它读取本类字段的代码（见 §9-1）。

### 5.4 相邻类 `TUIWeaponCursorDefinition` 的注册（关系证据）

- 类名 VA 0x1a1e308，xref 0x1303db3；size **0x18**；ctor 0x1304bc0。
- 字段注册 **0x1306480**：`SoftwareMouseCursorAnimation` 偏移 **0x0c**（helper 0x1301930，refptr trait），`OverrideRelativeTextPlacement` 偏移 **0x10**（0x544be0）。→ 与 NDF 8/8 两个字段一致。
- `#115047.TUITacticalShootingCursorResource` 在 RTTI 中 `WeaponCursorList` 是 `TFastHashMap<UInt, refptr<const TUIWeaponCursorDefinition>>`（L13683–13688）；`CursorList` 是 `TFastHashMap<UInt, refptr<const TUICursorDefinition>>`（L13677–13682，见 TUICursorDefinition 深档）。→ MapList<UInt32> 在 C++ 是哈希表。

### 5.5 其它 NDF 库 / 全安装扫描

- 用 `core/game_data.py::GameData` 枚举 VFS 全部 **12,093 个 `.ndfbin`**，NDF zlib 解压后在原字节中搜 `TMouseCursorAnimationSoftware`、`TUIWeaponCursorDefinition`、`WeaponCursorList`、`TacticalCursors`：**仅 `pc\ndf\patchable\gfx\everything.ndfbin` 命中**（四个 token 同库）。
- 因此本类的 8 个实例就是全游戏安装的全部；**没有** “components.ndfbin 15 个 / mousecursors 8 个” 那种额外库实例（那些是硬件 `TMouseCursorAnimation`）。
- EXE 里也搜不到 `TacticalCursors`、`SuppressFire`、`UnguidedMissile`、`GroundMissile`、`AirMissile`、`FastCanon` 等字符串：图片路径是纯 NDF 数据，不是硬编码。

### 5.6 包内 TGV 复核

- 源：`%TEMP%/commoninterface_inner_edat.bin`（由 `Data/WarGame/PC/116084/130278/ZZ_4.dat` 的 `pc/texture/pack/commoninterface.ppk` 的 8192 B 头 + 内层 EDAT 解出，5,339 条）。
- `tacticalcursors` 目录 11 条；本类目标 8 条全部存在，TGV 头全部 `version=2, is_compressed=1, 146×146, image 146×146, mip_count=1, pixel_format=A8R8G8B8_LIN`。
- 另 3 条（未接本类）：forbidden 146×146、selectionpointer 64×64、squarepointer 64×64（均同格式 v2/A8R8G8B8_LIN/1 mip）。

---

## 6. 社区 / 仓库检索（没有字段级资料）

- **WGRD-Mod-Toolkit**（`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/`）：
  - `visuals.md`（41 行，通读）：只讲 Tracks / Texture alpha / material / 动画绑定，**没有光标字段**；
  - `weapons.md` L19：只列 `WeaponCursorType` = "Command/UI classification"（没有 1–8 映射，没有本类）；
  - `interface.md`：UI 坐标/控件，没有 `TMouseCursorAnimationSoftware` / `TUIWeaponCursorDefinition`。
- **rd_mod**：`development/docs/DATA_MODEL.md` L51/L161/L283 只汇总 `TUIResourceTexture`、`WeaponCursorType`、`commoninterface` TGV；`grep -r` 整个 archive 的 md 未见 `SoftwareMouseCursorAnimation` / `RelativeTargetPointerPlacement` / `TMouseCursorAnimationSoftware` 字段级说明。
- **旧浅层文档**：`docs/modules/03-visual.md`、`docs/modules/00-overview.md` grep `Cursor` / `CursorAnimation` / `光标` / `准星` **0 命中**；`docs/UNIT_SCHEMA.md` 只列类/计数（L415–416），无含义。
- **bigmek 旧 schema**：`class_schema_all.json` 只有 `objects:8` + 三属性 types/occurrences；`component_audit.json` 把本类三个属性全标 `missing_props`（0 documented / 3 translated）；`zh_labels.json` L1694 只给中文机翻「准星动画」——不是语义来源。
- **web_search（2026-12-21）**：`"TMouseCursorAnimationSoftware"`、`"RelativeTargetPointerPlacement"`、`"SoftwareMouseCursorAnimation"`、`"TUIWeaponCursorDefinition"`、`"TacticalCursors" Wargame`、GitHub 限定等，**没有字段级有效命中**。结果只有泛化的 Wargame 游戏介绍 / 其它作品的 cursor-motion 资料（未采用）。

---

## 7. 坑

1. **别和 `TMouseCursorAnimation` 混**：硬件光标，5 字段（AnimationCycleTime/HotSpotX/HotSpotY/TextureList→单个 TResourceDescriptorTextureAnimation/IgnoreContent），10 实例，逐帧 .tga；本类 3 字段，TextureList 是 `List<TUIResourceTexture>`（PNG），没有 HotSpotX/Y。
2. **别和 `TResourceDescriptorTextureAnimation` 混**：本类 TextureList 目标不是它；TUIResourceTexture 只有一张 FileName（没有 FileNameList）。硬件链的 TGV 是 32/64×32/64 `.tga`，软件链是 146×146 `.png`。
3. **别和 `TUICursorDefinition` 混**：后者是键 0–11 的硬件槽（`CursorList`、`HardwareMouseCursorAnimation`、`RelativeTextPlacement`）；本类是键 1–8 的软件武器光标（`WeaponCursorList`、`SoftwareMouseCursorAnimation`）。都挂 #115047，但不同字段/键域。
4. **TextureList 是 `List<ObjectReference→TUIResourceTexture>`**，不是路径字符串，不是 TResourceDescriptorTextureAnimation，不是单对象。不要填 `"GameData:/..."`；要改图就改目标 TUIResourceTexture.FileName/换 TGV。
5. **8 个对象不在任何单位闭包**：T-34_85M 295 对象闭包不含本类也不含 #115047；单位页/模块表找不到。只能按 id 或从 #115047→WeaponCursorList→TUIWeaponCursorDefinition→SoftwareMouseCursorAnimation 进入。
6. **全局共享**：每个 TUIWeaponCursorDefinition / 本类对象入度 1，但整条链是**全局单例**资源；原地改一个 key 的光标影响所有使用该 `WeaponCursorType` 的弹药/单位。先 clone 三层（TUIWeaponCursorDefinition + 本类 + TUIResourceTexture）再重接 `#115047.WeaponCursorList{key}`。
7. **计数陷阱**：#115080 的 TextureList 5 项全是同一个 #115088（该目标入度 5）；全类 12 次引用 → 8 个不同 TUIResourceTexture。不要数成 12 张不同图，也不要给 #115080 的列表去重。
8. **7 个缺 `AnimationDuration` 不是漏填**：稀疏 NDF，ctor 清零故缺省=0。只有 #115080 写 2.0；别全补。该字段不在 TUIWeaponCursorDefinition 上。
9. **不要把 `RelativeTargetPointerPlacement` 当像素坐标 / HotSpotX/Y / 文本位置**：本字段 8/8=(0.5,0.5)；单位/原点/命中参与未测。文本位置在 `TUIWeaponCursorDefinition.OverrideRelativeTextPlacement`（7×(0.5,1.1)、键8=(0.5,0.95)），硬件热点像素在 `TMouseCursorAnimation`（1/2/16/32）。
10. **键域 1..8 不是 0..7**：键 8 存在但原版 `TAmmunition.WeaponCursorType` 只有 1–7（1,915/2,092 有值，无 8）。不要漏键8，也不要按 0 基下标。
11. **WeaponCursorType↔键 1–7 是推断**（贴图名 + 弹药交叉表），未实机验证；177/2,092 弹药无该字段（回退未知）。改 `TAmmunition.WeaponCursorType` 要 clone 弹药并重接挂载，否则影响所有用该弹的单位。
12. **别只改 TUIResourceTexture.FileName 就以为换图成功**：像素在 `commoninterface.ppk` 的 TGV 里（8 张 146×146 A8R8G8B8_LIN、v2、compressed=1、mip=1）；NDF 里的 `.png` 是逻辑名，包内是小写 `.tgv`。按 TUIResourceTexture 深档处理 TGV/包。
13. **8 个目标 TUIResourceTexture 的 UsefulnessMask 全 4210688（0x404000 = bit22+bit14）、TRAN#66**；是光标家族码（与硬件光标动画类的 10 个同码），不是 LOD；位义未知。克隆换图时原样抄。
14. **同目录还有 #115137 Forbidden、#115138 SelectionPointer、#115139 SquarePointer**（mask 4210688、0 NDF 入边）：看起来可作试验替图，但不在本类当前 12 条引用里，不是已接线目标。
15. **本类无 `ClassNameForDebug` / `_ShortDatabaseName` / EXPR 导出名 / TOPO 标记**（8/8 top=False、EXPR 0）：不要按名字或 $ 导出名找；用 id 或从 #115047 进入。
16. **只有 `everything.ndfbin` 有本类**（扫了 12,093 个 .ndfbin，唯一命中）；其它 NDF 库里的 `TMouseCursorAnimation`（components/mousecursors 等，即 TMouseCursorAnimation 深档里的实例）是硬件光标类，不是本类实例。
17. **EXE 槽7 只做「空列表清 AnimationDuration=0」**，没有像硬件类那样除以帧数；不要照搬硬件类「AnimationDuration=整段/秒」的结论（那只是推测）。本类字段的运行时读取点未定位（`TUITacticalShootingCursorRenderer` 只出现在 RTTI）。
18. **社区/仓库无字段级资料**：Toolkit visuals.md 无光标字段（weapons.md 只有 WeaponCursorType="Command/UI classification"）；rd_mod DATA_MODEL 只汇总；旧 03-visual.md grep Cursor 0 命中；web_search 精确名无有效结果。中文「准星动画」只是机翻（zh_labels L1694），不是权威释义。
19. **本轮只读静态分析、未启动游戏、未改 NDF**；编辑器草稿（project.json）≠ 能写回 NDF。测试走 lead 的统一实验通道并先备份。

---

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

> 共同前提：在测试副本上进行，改前备份；每次只动一个变量；正式数据不动。本类 8 个对象是全局单例，克隆链后要重接 `#115047.WeaponCursorList{key}`。

| ID | 改法 | 预期 / 判定 |
|---|---|---|
| **T-MCAS-01** | 键4换图（T-34 主炮）：clone #115064→D、#115076→A、#115084→B；B.FileName→`GroundMissile.png`（或 clone #115082）；A.TextureList=[B]；D.SoftwareMouseCursorAnimation→A；`#115047.WeaponCursorList{4}`→D（原 #115064 保留）。战斗选 T-34_85M，主炮 AP #87905 / HE #87906 瞄准；机枪 #81197（键6）对照。 | 主炮准星由 Canon 变 GroundMissile、机枪仍 MG → 链与键4映射成立；主炮不变 → 键/资源不对；全准星都变 → 影响范围超预期。 |
| **T-MCAS-02** | 在上述克隆上把 A.RelativeTargetPointerPlacement 分三组设 (0,0)、(0.5,0.5)、(1,1)；固定鼠标位置截屏记录准星图形相对鼠标的偏移 / 命中点。 | 两极端让整图相对鼠标分别反向平移约半张图 → 归一化锚点；完全不变 → 未读/另义；准星消失/错位 → 记录。 |
| **T-MCAS-03** | 帧序列/时长：clone #115064→D、#115076→A、#115084 Canon→B、#115085 FastCanon→C；A.TextureList=[B,C]；A.AnimationDuration=2.0；键4→D。录屏看是否按顺序交替、完整循环耗时；再做 1.0 / 4.0 变体与 [B]+2.0 对照。 | 顺序循环且 2.0=整段 → 帧序列 + 秒；2.0 时每帧 2 秒（周期4秒）→ 每帧时长；始终只第一张 → 不是帧序列/另需接线；单帧+2.0 与不加无区别 → 对单帧无可见作用。 |
| **T-MCAS-04** | 键8 的 5 份同图 + 2.0：先取 key8 触发（T-MCAS-05 若可用于是）。clone #115068→E、#115080→F、#115088→G；F1=[G]+2.0；F2=[G]×5+2.0；F3=[G]×5 删 duration；分别接 `WeaponCursorList{8}`。 | 三组视觉相同 → 5 重复项可能占位/被忽略；有闪烁/脉动且随项数/时长变 → 重复项参与动画计时；1 项静止、5 项动 → 5 帧动画；都无变化 → duration 在该状态未读。 |
| **T-MCAS-05** | WeaponCursorType→键 & key8：clone T-34 AP 弹药 #87905→AmmoA 并重接挂载；AmmoA.WeaponCursorType 4→2（另一组 4→8）；瞄准看光标。对照组保持4。 | 4→2 变 GroundMissile → 键号=WeaponCursorType；4→8 出现 SuppressFire → 键8直映且原版只是没用；1–7 变而 8 不变 → key8 由别的 UI 状态触发；4→2 不变 → 映射需重审。 |
| **T-MCAS-06** | 空 TextureList / 缺省时长：clone #115064→D、#115076→A；A.TextureList=[]、A.AnimationDuration=2.0（槽7 应清 0）；键4→D；选 T-34 主炮瞄准看崩溃/无准星/退回默认硬件光标。另一组只留 1 帧、不写 duration，与写 2.0 对照。 | 空列表不崩溃且无软件准星 → 安全处理（与槽7一致）；退回默认硬件光标 → 记录；崩溃 → 必须避免空列表。单帧+2.0 对照可判 duration 是否只对多帧起作用。 |

---

## 9. 未知项（open questions）

1. **运行期谁消费、怎么选键**：没定位到读取本类 `+0x0c/+0x20/+0x28` 的渲染代码；`TUITacticalShootingCursorRenderer` 只出现于 RTTI L13704，类名字符串无 xref。`TAmmunition.WeaponCursorType → #115047.WeaponCursorList 键` 是数据/文件名推断（1–7 与值分布吻合），未实机验证。
2. **`RelativeTargetPointerPlacement` 的单位/原点/语义**：全 8=(0.5,0.5)，没有变化样本。是贴图内归一化坐标 0..1 还是屏幕/相对偏移？x/y 方向？是「准星图上的目标点」还是「准星相对目标点的偏移」？是否参与命中测试/只影响绘制？是否随分辨率/UI 缩放？未测（T-MCAS-02）。
3. **`AnimationDuration` 的单位与计时方式**：2.0 是秒吗？整段循环（5 帧×0.4 s）还是每帧（5×2=10 s）？槽7 没有除法，只在空 TextureList 时清零；渲染器是否在别处除、有无最短/最大钳制、0/负值如何——未知（T-MCAS-03）。
4. **`TextureList` 多项语义**：是否严格按列表顺序逐帧循环？重复 #115088 五次是否有意义（5 帧动画/节流/占位）？`AnimationDuration` 缺省(0) 时多帧是静止第一张、瞬切还是默认速率？不同 TUIResourceTexture 可混在同一列表吗（mask/异步参数须相同？）——未测。
5. **键8 SuppressFire 触发条件**：原版 `WeaponCursorType` 无 8；是 `WeaponCursorType=8` 的直映（暂时没弹药用）、还是某个 UI 状态/命令（压制射击 / Fire Position / No Weapon…）选中的槽？为何只有它 5 个同图项 + 2.0？「闪烁的压制准星」还是遗留资产？未测（T-MCAS-05/04）。
6. **空/缺失 TextureList 与缺省 AnimationDuration 的兜底**：槽7 把空列表的 duration 清 0 之后，渲染器是无光标、默认硬件光标、还是崩溃？7 个对象缺 duration 默认 0 时多帧是静止、瞬切、还是无动画？未测（T-MCAS-06）。
7. **WeaponCursorType 与 WeaponCursorList 键的精确关系 + 缺省**：1–7 只是推断；177/2,092 个弹药没有该字段时用什么光标（默认空闲硬件光标？空？第一键？）？填 8/0/越界会怎样？未测。
8. **`RelativeTargetPointerPlacement` 与 `OverrideRelativeTextPlacement` 如何组合**：是否同一套归一化 UI 坐标？为何键8 文本位置不同（0.95 vs 1.1）？文本锚点原点/图关系未测（不属本类，但影响解释）。
9. **UsefulnessMask=4210688 / TRAN#66 对软件光标的加载作用**：位义未知；克隆/新增软件光标 TUIResourceTexture 是否必须同 mask 同 TRAN；能否直接复用同目录 #115137–#115139（Forbidden/SelectionPointer/SquarePointer）作替图——未测。
10. **编辑器/KB 可达性**：本类不在单位闭包与模块表，`/unit` 目前没有从 #115047 走到这里的入口；能否展示本类 KB、按 id 打开、克隆链/重接 MapList 值，本轮未触及（需 lead 的后端/UI 工作）。
11. **非 `.ndfbin` 的消费者**：Lua / UI JSON / 资源表是否按名字/路径引用 key8 或软件光标未查（全安装 .ndfbin 扫描只有 everything 持有本类，但 UI 代码可硬编码状态；EXE 未找到 TacticalCursors/SuppressFire 等文件名，说明路径是数据而非硬编码）。
12. **版本/模式差异**：只看当前安装的 everything.ndfbin；其它游戏版本/模式是否有更多软件光标槽未查（当前安装所有 NDF 库只有这 8 个）。

---

## 10. 来源 / 复现

**数据（只读重算 `data/ndf/everything.ndfbin`）**

- 对象总数 126,019；类 375；属性 1,996；TOPO 30,258。本类 `class_id=312`，8 个（#115073–#115080 连续）；`TUIWeaponCursorDefinition` class_id=311（8 个）、`TUITacticalShootingCursorResource` class_id=309（1 个 #115047）、`TUIResourceTexture` class_id=78（5,063 个）。
- 属性：PROP#1735 TextureList (List, 8/8)、#1736 RelativeTargetPointerPlacement (EugFloat2, 8/8)、#1737 AnimationDuration (Float32, 1/8)。与 `data/reports/schema_reference.json` 的 TMouseCursorAnimationSoftware 条目一致。
- 值：placement (0.5,0.5)×8；duration 2.0×1（#115080）；TextureList 7×1 + 1×5 → 12 次→8 目标 #115081–#115088；#115088 入度5，其余各1。入边 8 条（TUIWeaponCursorDefinition.SoftwareMouseCursorAnimation #115061–#115068）；出边 12 条。8/8 top=False；EXPR 0 导出；无 ClassNameForDebug/_ShortDatabaseName。
- 链：`#115040.CursorResource→#115047`；`#115047.WeaponCursorList {1..8}→#115061..#115068`；`TUIWeaponCursorDefinition {SoftwareMouseCursorAnimation→#115073..#115080；OverrideRelativeTextPlacement 7×(0.5,1.1)、键8=(0.5,0.95)}`；`TMouseCursorAnimationSoftware {TextureList→#115081..#115088；RelativeTargetPointerPlacement=(0.5,0.5)；#115080 AnimationDuration=2.0}`。
- `TAmmunition.WeaponCursorType`：2,092 个中 1,915 有值；1:99、2:185、3:175、4:498、5:159、6:533、7:266；无 8；177 缺省。T-34 可达弹药：AP #87905=4、HE #87906=4、MG #81197=6；#20901/#59028 无值。T-34 闭包 295 对象不含本类/#115047。
- 目标 TUIResourceTexture：FileName / mask 4210688 / TRAN#66；TGV 从 commoninterface 内层 EDAT 读到 8/8：v2、compressed1、146×146、A8R8G8B8_LIN、mip1，大小 1,984–3,208 B。另 3 个 TacticalCursors（forbidden 146×146、selectionpointer 64×64、squarepointer 64×64）未引用。
- 全 NDF 扫描：`core/game_data.py` 的 VFS 12,093 个 `.ndfbin` 中仅 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类/`TUIWeaponCursorDefinition`/`WeaponCursorList`/`TacticalCursors`。
- 文件 SHA-256：`6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`。

**EXE / RTTI（只读）**

- `data/orig/WarGame3.exe.orig`（30,103,040 B）、`archive/shelved/reverse_engineering/re_rtti.txt`（L13666–13723、L13701–13705、L13683–13688）、`re_xrefs.pkl`、`archive/shelved/tools_legacy/re_pe.py`、Capstone。
- 类名 VA 0x1a1e268，xref 0x1303993；size 0x2c；ctor 0x1304840；vtable 0x1a1e1bc（10 槽）；槽7 0x1304220（空 TextureList ⇒ AnimationDuration=0）；字段注册 0x1305f70（0x0c / 0x20 / 0x28）；TextureList vector 写 0x13071f0；trait vtable 0x1a1e8f4。
- 相邻：TUIWeaponCursorDefinition 类名 0x1a1e308，注册 0x1303db3，size 0x18，ctor 0x1304bc0，字段注册 0x1306480（0x0c / 0x10）。
- 对照：TMouseCursorAnimation 槽7 0x747320（cycle/帧数→[this+0x10]）；其 vtable 0x196ec54。

**文档 / 社区（查过，无字段级结果）**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json`。
- `docs/UNIT_SCHEMA.md` L415–416、L600；`docs/NDF_DATA_GRAMMAR.md` §1.2/§1.4；`docs/UNIT_AUTHORING_GUIDE.md` §1/§4.7–4.8。
- `docs/modules/00-overview.md` §1–§3；`docs/modules/03-visual.md`（grep Cursor 0）；`docs/modules/DEEP_COVERAGE.md` L194/L214。
- 已有深档：`docs/modules/deep/TMouseCursorAnimation.md/.json`（batch22）、`TResourceDescriptorTextureAnimation.md/.json`（batch22）、`TUICursorDefinition.md/.json`（batch21）、`TUIResourceTexture.md/.json`；`data/modules/deep/TAmmunition.json`。
- 社区仓库：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md`（41 行通读）、`weapons.md` L19、`interface.md`；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L51/L161/L283；`archive/shelved/bigmek_data/schema/class_schema_all.json`、`component_audit.json`、`archive/shelved/projects/editor/zh_labels.json` L1694。
- web_search 2026-12-21（精确类名/字段名、GitHub、TacticalCursors）：无字段级有效命中。
- 包校验：`%TEMP%/commoninterface_inner_edat.bin`（commoninterface.ppk 内层 EDAT）；其源 `Data/WarGame/PC/116084/130278/ZZ_4.dat`。
- 复现脚本（均在 `%TEMP%`，不入库）：`mcas_enum.py`（对象/入出边）、`mcas_chain.py`（武器光标链）、`mcas_texdims2.py`（TGV 头）、`mcas_scanall2.py`（全 NDF token 扫描）、`mcas_exe*.py`（类/字段/vtable 反汇编）、`build_mcas_dossier.py`（本档案）、`audit_mcas.py`（档案对数据校验）。

> 备注：完整机器可读档案（19 条 pitfalls、16 条 evidence、18 条 sources、6 条 tests、11 条 open_questions、8 条 instances、chain、exe_evidence）在 `data/modules/deep/TMouseCursorAnimationSoftware.json`；本文与之一致。
