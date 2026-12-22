# TUICursorDefinition · UI 光标定义（战术瞄准光标槽）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-cursor` · 状态 **needs_test** · 置信度 **确定**（结构/计数/引用/可达性为只读重算；键 2–11 的语义、TRAN 的解析方式、`RelativeTextPlacement` 的坐标单位未实测）
>
> 机器可读版：[`data/modules/deep/TUICursorDefinition.json`](../../../data/modules/deep/TUICursorDefinition.json)。数据源：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象，只读解析）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（只读字段名/RTTI/xref 旁证）+ 安装目录 `...\PC\48574\ZZ_2.dat` 的 TGV 头只读探测（经 `core/game_data.py::read_path`，已按 lead 更正；见 lead_errata）。**本次没有启动游戏、没有改 NDF、没有改游戏文件。**
>
> **lead_errata（2026-12-21 跨档更正）**：旧稿把 `#113827` 的 TGV 头读成 128×128 / DXT5 / 6 mip —— **错误**。`vfs_index` 的 offset 是 edat 容器内相对偏移，须加 `edat.EdatContainer.file_offset`（`48574\ZZ_2.dat` = 49152）或用 `core/game_data.py::read_path`；直接按 raw 57344 读到的其实是 `2d\area\noise.tgv`。正确 `#113827 / Curseur_Blank_01.tgv`：v2、is_compressed=1、**32×32**、image 32×32、**mip_count=1**、**A8R8G8B8_LIN**、**104 B**。`TResourceDescriptorTextureAnimation` 10 个对象的 FileNameList 共 **72 帧全部存在**（67 帧 32×32、5 帧 64×64，均 A8R8G8B8_LIN / 1 mip），合计 85,820 B、69 个不同 MD5（capture/supply/load/merge 四文件字节相同）。TMouseCursorAnimation 的 AnimationCycleTime（32 帧宿主 3.2，其余 1.0）、HotSpotX/Y（1/2/16/32）、IgnoreContent（仅 #113826=True）不变。其余结论不变，status 仍 needs_test。详见 [TResourceDescriptorTextureAnimation 深档](TResourceDescriptorTextureAnimation.md)。

## 0. 一句话

**12 个对象组成的「战术瞄准光标槽位表」**：每个槽只有两个字段——`HardwareMouseCursorAnimation`（硬件光标动画；1 个直接对象引用 + 11 个 TRAN 名称键）和 `RelativeTextPlacement`（随附文字的相对位置；11/12 有值）。它们全部、且只被唯一 `TUITacticalShootingCursorResource #115047` 的 `CursorList`（UInt32 键 0–11）引用，每槽入度 1、对象层不共享；**纹理、热点、时长都不在本类**，而在它指向的 `TMouseCursorAnimation`。

## 1. 在对象图里的位置

```text
TWorldInterface #115030 (0 入边；TOPO 根；class 1 个)
 ├─ SelectionFeedbackManager  → TCurrentSelectionFeedbackManager #115034
 └─ ProductionFeedbackManager → TCurrentProductionFeedbackManager #115035
        │ .TacticalFeedbackResource（两者都指向同一个）
        ▼
TUIWargame2TacticalShootingFeedbacksResource #115040
        │ .CursorResource
        ▼
TUITacticalShootingCursorResource #115047  (全库 1 个，29 个属性)
 ├─ BlankHardwareCursor              ObjectReference → TMouseCursorAnimation #113826
 ├─ DefaultHardwareCursor            TransTableReference TRAN[283] FX_FeedbackSS_Degats_OffScreen_Call
 ├─ CursorList : MapList<UInt32, TUICursorDefinition>   ← 本类唯一入口
 │    {0 → #115049, 1 → #115050, 2 → #115051, 3 → #115052,
 │     4 → #115053, 5 → #115054, 6 → #115055, 7 → #115056,
 │     8 → #115057, 9 → #115058, 10 → #115059, 11 → #115060}
 ├─ WeaponCursorList : MapList<UInt32, TUIWeaponCursorDefinition> {1..8 → #115061..#115068}
 ├─ 6 × TextStyle_*  → TTextStyle #115070/#115071/#115072
 └─ 6 × CursorColor_* / ParagraphStyle / TypeFace / BlinkInterval / …
    
TUICursorDefinition #115049..#115060  (本类，class_id 310，12 个)
 ├──(仅 #115049)  HardwareMouseCursorAnimation  ObjectReference → TMouseCursorAnimation #113826
 │                                                 ├─ TextureList → TResourceDescriptorTextureAnimation #113827
 │                                                 │               UsefulnessMask=4210688
 │                                                 │               FileNameList[0]="GameData:/Assets/2D/Curseur/Curseur_Blank_01.tga"
 │                                                 ├─ AnimationCycleTime=1.0, HotSpotX=1, HotSpotY=1
 │                                                 └─ IgnoreContent=True
 └──(11 个)       HardwareMouseCursorAnimation  TransTableReference → TRAN[283..291]（名称池，不是对象）
     全部 12 个   RelativeTextPlacement（11 个有值，缺 #115049）
```

- **入边**：全库只有 12 条，全部来自 `#115047.CursorList{key}`；没有第二个类/字段引用本类，12 个对象互不共享。
- **出边**：本类只有 1 条 ObjectReference（`#115049 → #113826`）；其它 11 条是 TransTableReference（TRAN 名称键），不是对象引用。
- **不在单位链里**：反向闭包 17 个对象（12 个本类 + 5 个 UI 资源/管理器），没有任何 `TUnite*`；`Unit_T34_85M #19914` 的前向闭包 295 个对象与本类交集 0。

## 2. 全库数据画像

### 2.1 声明属性（正好 2 个）

| 属性 | prop_id | NDF 值类型 | 填充 | 分布 / 说明 |
|---|---:|---|---:|---|
| `HardwareMouseCursorAnimation` | 1731 | **ObjectReference ∪ TransTableReference**（schema_reference 写作 `TransTableReference/ObjectReference`） | 12 / 12（100%） | ObjectReference 1（8.33%）：`#115049 → #113826`；TransTableReference 11（91.67%）：9 个不同 TRAN（283–291，其中 284、288 各 2 次） |
| `RelativeTextPlacement` | 1732 | `EugFloat2`（0x21，2×float32） | 11 / 12（91.7%） | 缺 `#115049`；`(0.9,0.9)`×1（#115050）；`(0.5,1.5)`×10（#115051–#115060） |

- 12 个对象都只有这两个属性；没有 `ClassNameForDebug`、`_ShortDatabaseName`、第 3 个属性。
- 与 `data/reports/schema_reference.json` 的 `TUICursorDefinition` 条目一致（objects 12；两属性）。EXE 字段名块也只列这两个名字（§6）。
- `HardwareMouseCursorAnimation` 该字段在 12 个对象里**类型不统一**（1 个 ObjectReference / 11 个 TRAN）；NDF 允许这种混合值，编辑器不能把它当纯对象引用。

### 2.2 12 个实例（槽位）完整表

键序、id、对象值、相对文本位置都是只读重算的原始数据；本构建中 `id = 115049 + key`。

| key | TUICursorDefinition id | `HardwareMouseCursorAnimation` 的值 | `RelativeTextPlacement` |
|---:|---:|---|---|
| 0 | 115049 | **ObjectReference → TMouseCursorAnimation #113826**（Blank；`Curseur_Blank_01.tga`；1 帧；HotSpot (1,1)；cycle 1.0；IgnoreContent=True） | —（缺） |
| 1 | 115050 | TRAN[283] `FX_FeedbackSS_Degats_OffScreen_Call`（= `#115047.DefaultHardwareCursor`） | `(0.8999999761581421, 0.8999999761581421)` |
| 2 | 115051 | TRAN[284] `FX_Feedback_Construct_Call` | `(0.5, 1.5)` |
| 3 | 115052 | TRAN[284] `FX_Feedback_Construct_Call` | `(0.5, 1.5)` |
| 4 | 115053 | TRAN[285] `FX_FeedbackSS_Construct_OffScreen_Call` | `(0.5, 1.5)` |
| 5 | 115054 | TRAN[286] `FX_FeedbackSS_Dead_OffScreen_Call` | `(0.5, 1.5)` |
| 6 | 115055 | TRAN[287] `MainPositionEvents` | `(0.5, 1.5)` |
| 7 | 115056 | TRAN[288] `Zoom2` | `(0.5, 1.5)` |
| 8 | 115057 | TRAN[288] `Zoom2` | `(0.5, 1.5)` |
| 9 | 115058 | TRAN[289] `Zoom3` | `(0.5, 1.5)` |
| 10 | 115059 | TRAN[290] `Zoom4` | `(0.5, 1.5)` |
| 11 | 115060 | TRAN[291] `ScriptZoneManagerProxy` | `(0.5, 1.5)` |

**可用性说明（推断强度不同）**

- 键 0 = 空白光标：`#115049` 的对象引用目标 `#113826` 与 `#115047.BlankHardwareCursor` **同一个对象** → 证据强（确定）。
- 键 1 = 默认光标：TRAN[283] 与 `#115047.DefaultHardwareCursor` **同一个 TRAN 索引** → 证据强（确定）。
- 键 2–11：**没有状态名**。TRAN 字符串（Construct/Zoom/MainPositionEvents/ScriptZoneManagerProxy）与本字段名的关系未定，不能拿来给槽命名（见 §9）。

### 2.3 值分布

`HardwareMouseCursorAnimation`（12）

| 类型 | 数量 | 值 |
|---|---:|---|
| ObjectReference | 1 | `#113826` |
| TransTableReference | 11（9 unique） | 283×1、284×2、285×1、286×1、287×1、288×2、289×1、290×1、291×1 |

`RelativeTextPlacement`（12）

| 值 | 数量 | 对象 |
|---|---:|---|
| 无 | 1 | #115049 (key 0) |
| `(0.8999999761581421, 0.8999999761581421)` | 1 | #115050 (key 1) |
| `(0.5, 1.5)` | 10 | #115051–#115060 (key 2–11) |

> 这两个坐标是**内联标量**，不是可共享对象。float32 下 0.9 被写成 0.8999999761581421 是单精度表示问题，不是编辑器文本差异。

### 2.4 入边 / 出边 / 共享 / 祖先闭包

| 项目 | 结果 |
|---|---|
| 入边总数 | **12**（全为 ObjectReference，且全部来自 `#115047.CursorList{key}`） |
| 指向本类的类/字段 | 仅 `TUITacticalShootingCursorResource.CursorList` 1 类 1 字段 |
| 每对象入度 | 12 个全部恰为 1 |
| 本类对象被共享？ | **无**（12 个对象互不相同、各被 1 个槽引用） |
| 本类出边 | 1 条 ObjectReference（#115049→#113826）；11 条 TRAN 值（非对象边） |
| 值层共享 | TRAN[284] 被键 2/3 共用；TRAN[288] 被键 7/8 共用；#113826 被 `BlankHardwareCursor` 与键 0 共用（入度 2） |
| 反向闭包（17） | 12 × TUICursorDefinition + #115047 TUITacticalShootingCursorResource + #115040 TUIWargame2TacticalShootingFeedbacksResource + #115034 TCurrentSelectionFeedbackManager + #115035 TCurrentProductionFeedbackManager + #115030 TWorldInterface |
| 根 | #115030 TWorldInterface（0 入边；TOPO 标 top；全库 1 个 TWorldInterface） |
| T-34 可达性 | **不可达**（#19914 闭包 295 个对象 ∩ 本类 = ∅；闭包中没有 TUnite*） |
| 同类对象总数 | TUICursorDefinition 12；TUITacticalShootingCursorResource 1；TUIWargame2TacticalShootingFeedbacksResource 1；TCurrentSelectionFeedbackManager 1；TCurrentProductionFeedbackManager 1；TWorldInterface 1 |

完整消费链（逐字段）：

```text
#115030.SelectionFeedbackManager  → #115034
#115030.ProductionFeedbackManager → #115035
#115034.TacticalFeedbackResource  → #115040
#115035.TacticalFeedbackResource  → #115040   （两者共用同一对象）
#115040.CursorResource            → #115047
#115047.CursorList{0..11}         → #115049..#115060
```

### 2.5 相关类的边界（不是本类的声明字段）

| 类 | 实例 | 与本类的关系 |
|---|---:|---|
| `TUITacticalShootingCursorResource` | 1（#115047） | 唯一引用者；`CursorList` 12 槽 + `WeaponCursorList` 8 槽 + 两个默认光标字段 + 6 个 TextStyle/CursorColor |
| `TMouseCursorAnimation` | 10 | 键 0 的目标 #113826；热点/纹理/持续时间的真正载体。**只有 #113826 有 NDF 入边（2 条）** |
| `TResourceDescriptorTextureAnimation` | 10 | 每个 `TMouseCursorAnimation.TextureList` 的目标；`FileNameList`（字符串路径）、`UsefulnessMask` |
| `TUIWeaponCursorDefinition` | 8（#115061–#115068） | 兄弟表 `WeaponCursorList` 的 8 个软件武器光标（键 1–8） |
| `TMouseCursorAnimationSoftware` | 8（#115073–#115080） | 每个软件武器光标 1 个；`TextureList`（→TUIResourceTexture）、`RelativeTargetPointerPlacement`、可选 `AnimationDuration` |
| `TUIResourceTexture` | 5,063 | **不在本类硬件光标链上**；仅被软件动画的 `TextureList` 使用（#115081–#115088，TacticalCursors，mask 4210688） |
| `TTextStyle` / `TParagraphStyle` | 18 / 6 | 在 #115047 上供准星文字用；非本类字段 |

## 3. 两个声明属性逐条

### 3.1 `HardwareMouseCursorAnimation`（ObjectReference ∪ TransTableReference，12/12）

**含义（数据+词义）**：本槽绑定的「硬件鼠标光标动画」入口。hardware 指系统/硬件光标一路；同资源的 `TUIWeaponCursorDefinition.SoftwareMouseCursorAnimation` 才是游戏自绘的软件武器光标。该值可以是一个对象引用，也可以是一个 TRAN 名称键——同一字段在 12 个实例里两种类型都有。**不是纹理路径**，也不是 TMouseCursorAnimation 的列表；纹理/热点在 `TMouseCursorAnimation`。

**典型值**：见 §2.2。整体 ObjectReference 1 / TRAN 11；值得记的对照是：
- 键 0 的对象 `#113826` = `BlankHardwareCursor`，纹理 `Curseur_Blank_01.tga`；
- 键 1 的 TRAN[283] = `DefaultHardwareCursor`；
- TRAN 值 283–291 **全部且仅**被本字段与 `DefaultHardwareCursor`(283) 使用（全库 16,219 条 TRAN 里，284–291 只有本字段用）。

**怎么改**：
1. 先克隆目标槽对象，再把 `#115047.CursorList{key}` 指向克隆体（`CursorList` 是 UInt32→TUICursorDefinition 的 MapList；改 key 不是改 id）。
2. 想换动画，可把克隆体的该字段（用对象编辑器的 union 类型写入）设为现成的 `TMouseCursorAnimation` 对象引用，例如 `#113828`（Pointeur，32 帧）、`#113830`（Select，32 帧）等；这是待测方案（T-UICURSOR-01）。
3. 不要按 TRAN 字符串猜资产、不要手造新名字；TRAN 是全局名字池，不是 NDF 对象。
4. 改 `#113826` 的任何属性之前先 clone——它还挂在 `#115047.BlankHardwareCursor` 上。
5. 缺少该字段（不是本 12 个的情况）或值无效时引擎如何回落未知（见 §9）。

### 3.2 `RelativeTextPlacement`（EugFloat2，11/12）

**含义**：随光标文字/标记的相对二维位置（直译「相对文本放置」）。数据上只有两个小浮点值，看起来像归一化/相对坐标；**原点、轴向、单位没有代码或实验证据**。本类没有 `...Offset`/`FontSize`/对齐等周边字段；文字颜色/样式在 `#115047` 的 6 个 `TextStyle_*` 和 `CursorColor_*`，段落由 `TParagraphStyle #115069` 给。

**典型值**：`(0.5, 1.5)` ×10，`(0.9, 0.9)` ×1（键 1），无值 ×1（键 0）。对照软件武器光标：`TUIWeaponCursorDefinition.OverrideRelativeTextPlacement` 8/8 有值，7 个 `(0.5, 1.1)`、键 8 是 `(0.5, 0.95)`；`TMouseCursorAnimationSoftware.RelativeTargetPointerPlacement` 8/8 全 `(0.5, 0.5)`。这三个字段是**不同类上的不同字段**，别互相套用。

**怎么改**：克隆后只改这个标量。建议先用明显不同的试验值（如 `(0.5,0.0)`/`(0.5,2.0)`）确认坐标意义（T-UICURSOR-03）；不要凭 `(0.5,1.5)` 猜「像素」。克隆时带上原值；键 0 缺失时的回落未知（T-UICURSOR-07）。

## 4. 下游 `TMouseCursorAnimation`（真正承载纹理、热点、时长）

`TUICursorDefinition` 只有 2 个字段；要看到「纹理、热点、大小、名称」，必须看下游。全库 `TMouseCursorAnimation` 10 个，5 个属性：`AnimationCycleTime`、`TextureList`、`HotSpotX`、`HotSpotY`、`IgnoreContent`。

| TMouseCursorAnimation id | TextureList → TResourceDescriptorTextureAnimation | 首帧文件（`Curseur/`） | 帧数 | cycle | HotSpot X,Y | IgnoreContent | NDF 入边 |
|---:|---:|---|---:|---:|---|---|---|
| **113826** | 113827 | `Curseur_Blank_01.tga` | 1 | 1.0 | 1,1 | True | **2（本类+BlankHardwareCursor）** |
| 113828 | 113829 | `Pointeur0001.tga` … | 32 | 3.2 | 2,2 | — | 0 |
| 113830 | 113831 | `Select0001.tga` … | 32 | 3.2 | 2,2 | — | 0 |
| 113832 | 113833 | `curseur_capture.tga` | 1 | 1.0 | 32,32 | — | 0 |
| 113834 | 113835 | `Curseur_Reco.tga` | 1 | 1.0 | 16,16 | — | 0 |
| 113836 | 113837 | `Curseur_Interdit_l.tga` | 1 | 1.0 | 16,16 | — | 0 |
| 113838 | 113839 | `Curseur_Atterissage.tga` | 1 | 1.0 | 16,16 | — | 0 |
| 115148 | 115149 | `curseur_supply.tga` | 1 | 1.0 | 32,32 | — | 0 |
| 115150 | 115151 | `curseur_load.tga` | 1 | 1.0 | 32,32 | — | 0 |
| 115152 | 115153 | `curseur_merge.tga` | 1 | 1.0 | 32,32 | — | 0 |

- 所有 `TResourceDescriptorTextureAnimation.UsefulnessMask = 4210688`（0x404000）；`FileNameList` 是 `TableStringFile` 字符串列表（不是 TUIResourceTexture 对象）。
- 10 个动画中**只有 #113826 有 NDF 入边**（`#115047.BlankHardwareCursor` 与 `#115049.HardwareMouseCursorAnimation`）；其余 9 个 0 入边（是否引擎按名使用未知，见 §9）。
- **大小/名称不在 schema**：TUICursorDefinition、TMouseCursorAnimation 都没有 width/height/scale/name 字段。经 `core/game_data.py::read_path`（内部经 `edat.EdatContainer.read`；vfs_index 的 offset 是容器内相对偏移，要加 `file_offset=49152`，不是原始文件偏移）只读读取 `pc/texture/assets/2d/curseur/curseur_blank_01.tgv`：`version=2、is_compressed=1、width=32、height=32、image=32×32、mip_count=1、pixel_format='A8R8G8B8_LIN'`，文件 **104 B**。同批 10 个 `TResourceDescriptorTextureAnimation` 的 `FileNameList` 共 72 帧全部存在：**67 帧 32×32、5 帧 64×64**（5 个 64×64：`curseur_capture`、`Curseur_Atterissage`、`curseur_supply`、`curseur_load`、`curseur_merge`），均 `A8R8G8B8_LIN` / 1 mip，合计 85,820 B、69 个不同 MD5（capture/supply/load/merge 四文件字节相同）。这是键 0 的唯一帧；其它动画的首帧路径/帧数见上表。
- **#113826 的两个共享者**：`TUITacticalShootingCursorResource.BlankHardwareCursor`（对象引用）与 `TUICursorDefinition #115049.HardwareMouseCursorAnimation`。要改它的 `HotSpotX/Y`、`TextureList`、`AnimationCycleTime`、`IgnoreContent`，先 clone。

### 4.1 兄弟类 `TUIWeaponCursorDefinition`（软件武器光标，别混淆）

`#115047.WeaponCursorList` 的键 1–8 → 8 个 TUIWeaponCursorDefinition（#115061–#115068）。每个有一个 `SoftwareMouseCursorAnimation`（8/8 ObjectReference→`TMouseCursorAnimationSoftware` #115073–#115080）和一个 `OverrideRelativeTextPlacement`（8/8）。

| WeaponCursorList key | TUIWeaponCursorDefinition | 软件动画 | TUIResourceTexture（TacticalCursors/） | OverrideRelativeTextPlacement |
|---:|---:|---:|---|---|
| 1 | 115061 | 115073 | `UnguidedMissile.png` (#115081) | (0.5,1.1) |
| 2 | 115062 | 115074 | `GroundMissile.png` (#115082) | (0.5,1.1) |
| 3 | 115063 | 115075 | `AirMissile.png` (#115083) | (0.5,1.1) |
| 4 | 115064 | 115076 | `Canon.png` (#115084) | (0.5,1.1) |
| 5 | 115065 | 115077 | `FastCanon.png` (#115085) | (0.5,1.1) |
| 6 | 115066 | 115078 | `MG.png` (#115086) | (0.5,1.1) |
| 7 | 115067 | 115079 | `artillery.png` (#115087) | (0.5,1.1) |
| 8 | 115068 | 115080 | `SuppressFire.png` (#115088) ×5 | (0.5,0.95) |

- 只有 #115080 有 `AnimationDuration=2.0`；其余软件动画没有该属性。所有 `RelativeTargetPointerPlacement=(0.5,0.5)`。
- `TAmmunition.WeaponCursorType` 实测分布：1:99、2:185、3:175、4:498、5:159、6:533、7:266（无 8）。结合贴图名，键 1–7 与 `WeaponCursorType` 的 1–7 强对应（据 `data/modules/deep/TAmmunition.json` 的推断：1=LAW/火箭巢、2=ATGM/SSM/AGM/反辐射弹、3=防空/空空导弹、4=炮、5=机炮、6=轻武器、7=火炮/迫击炮/MLRS/炸弹）；键 8=`SuppressFire` 无 `WeaponCursorType=8` 对应。
- 这部分是**对照**：`TUICursorDefinition` 的键是 0–11，`TUIWeaponCursorDefinition` 的键是 1–8；不要因为两者都挂在 `#115047` 下就把一个表的键当另一个的。

## 5. 典型样本（原样 dump）

```text
TUICursorDefinition #115049   (CursorList{0})
  HardwareMouseCursorAnimation   ObjectReference      -> TMouseCursorAnimation #113826
  (RelativeTextPlacement 未设置)

TUICursorDefinition #115050   (CursorList{1})
  HardwareMouseCursorAnimation   TransTableReference  TRAN[283] FX_FeedbackSS_Degats_OffScreen_Call
  RelativeTextPlacement          EugFloat2            (0.8999999761581421, 0.8999999761581421)

TUICursorDefinition #115055   (CursorList{6})
  HardwareMouseCursorAnimation   TransTableReference  TRAN[287] MainPositionEvents
  RelativeTextPlacement          EugFloat2            (0.5, 1.5)

TMouseCursorAnimation #113826
  AnimationCycleTime=1.0
  TextureList -> TResourceDescriptorTextureAnimation #113827
  HotSpotX=1  HotSpotY=1  IgnoreContent=True
TResourceDescriptorTextureAnimation #113827
  UsefulnessMask=4210688
  FileNameList=["GameData:/Assets/2D/Curseur/Curseur_Blank_01.tga"]

TUITacticalShootingCursorResource #115047  (摘录)
  BlankHardwareCursor     ObjectReference     -> TMouseCursorAnimation #113826
  DefaultHardwareCursor   TransTableReference TRAN[283] FX_FeedbackSS_Degats_OffScreen_Call
  CursorList              MapList[12]         {0→#115049, 1→#115050, …, 11→#115060}
  WeaponCursorList        MapList[8]          {1→#115061, …, 8→#115068}
  CursorColor_Default=(255,255,117,255)  CursorColor_Invalid=(128,128,128,255)  其余 4 个=(0,0,255,255)
  TextStyle_WithinRange/Bonus→#115070 (24,黄); OutOfRange/Unseen/Invalid→#115071 (24,蓝); Blocked→#115072 (24)
  BlinkInterval=0.5  PrecisionIndicatorWithinRange="+++++"  PrecisionIndicatorOutOfRange="-----"
```

## 6. 运行时 / EXE / 社区证据

### 6.1 EXE 字段名块（证明 schema 无遗漏）

- `data/orig/WarGame3.exe.orig`（30,103,040 B）文件偏移 **0x161D6BC** 是 `TUICursorDefinition`，紧跟 `HardwareMouseCursorAnimation`（0x161D6D0）、`RelativeTextPlacement`（0x161D6F0），然后就是 `TUIWeaponCursorDefinition`。运行时字段块**只有这两个**字段，与 NDF 一致。
- xref：类名 VA 0x1A1E2BC 的 push 在 **0x1303A43**；`HardwareMouseCursorAnimation` VA 0x1A1E2D0 的 push 在 **0x1305FDB**；`RelativeTextPlacement` VA 0x1A1E2F0 的 push 在 **0x1305FF4**。后两者位于同一个从 0x1305FD0 起、也注册 `TMouseCursorAnimationSoftware` 与 `TUITacticalShootingCursorResource` 字段的注册函数里。
- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：L13677–13682 有 `TPropertyTraits<refptr<const TUICursorDefinition>>` 与 `TFastHashMap<UInt,refptr<const TUICursorDefinition>>` 的 property traits（说明 `CursorList` 运行时是 UInt32→指针 的哈希表）；L13701 `TUICursorDefinition`；L13703–13705 依次是 `TUITacticalShootingCursorResource`、`TUITacticalShootingCursorRenderer`、`TMouseCursorAnimationSoftware`。L8312–8313 的 `TWeaponCursor::Type` 枚举 traits 与 `WeaponCursorType` 有关，不提供 CursorList 键名。
- EXE 字符串偏移 0x161DA38 起有 9 个 `TC_*` token：`TC_NCS / TC_NOLOS / TC_MR / TC_OTC / TC_OOR / TC_INEFF / TC_NOWEAP / TC_ERRPOS / TC_ERRTARG`（`TC_NOWEAP` 字符串另在文件偏移 0x160EF40 / VA 0x1A0FB40）。静态初始化代码 0x1305403/0x1305474/0x13054E5/0x1305556/0x13055C7/0x1305638/0x13056A9/0x130571A/0x130578B 把它们按数组下标 0..8 装入。英文候选（据 `.dic` 文案，未标号验证）：NO CLEAR SIGHT / NO LINE OF SIGHT / MINIMAL RANGE / ? / OUT OF RANGE / INEFFICIENT / NO WEAPON / INCORRECT POSITION / NOT A VALID TARGET。**没有找到它们与 CursorList key 0..11 的对应映射**，不要当映射用。

### 6.2 只读 TGV 探测（已更正）

- **lead_errata（2026-12-21 跨档更正）**：旧稿误把 `data/reports/vfs_index.json` 的 `offset=57344` 当作 `48574\ZZ_2.dat` 的原始文件偏移，直接读到了 `2d\area\noise.tgv`（128×128、DXT5、6 mip），并误记为 #113827。实际上 vfs_index 的 offset 是 **edat 容器内相对偏移**，必须加 `edat.EdatContainer.file_offset`（该 dat = **49152**，原始偏移 = **106496**）或直接用 `core/game_data.py::read_path` / `edat.EdatContainer.read`。**旧 128×128 / DXT5 / 6 mip 结论作废**，其余结论不变。
- 正确读法（`core/game_data.py::read_path("pc/texture/assets/2d/curseur/curseur_blank_01.tgv")`）得到 104 B：`version=2、is_compressed=1、width=32、height=32、image 32×32、mip_count=1、pixel_format='A8R8G8B8_LIN'`；头字节 `02 00 00 00 01 00 00 00 20 00 00 00 20 00 00 00 20 00 00 00 20 00 00 00 01 00 0c 00 "A8R8G8B8_LIN"`。
- 同档深查（[TResourceDescriptorTextureAnimation 深档](TResourceDescriptorTextureAnimation.md) 并经 `read_path` 独立复核）：10 个 `TResourceDescriptorTextureAnimation` 的 `FileNameList` 共 **72 帧全部存在**——**67 帧 32×32、5 帧 64×64**，全部 `A8R8G8B8_LIN`、1 mip、version=2、is_compressed=1，合计 **85,820 B**、**69 个不同 MD5**（capture/supply/load/merge 四文件字节完全相同，MD5 c1064d2c77187bf5d4899ee62aff1eaa）。`TMouseCursorAnimation` 的 `AnimationCycleTime`（32 帧宿主 3.2，其余 1.0）、`HotSpotX/Y`（1/2/16/32）、`IgnoreContent`（仅 #113826=True）不变。
- 全部 10 个 `TMouseCursorAnimation` 的首帧文件名可在 `TResourceDescriptorTextureAnimation.FileNameList` 里看到（§4 表）；未改文件。

### 6.3 社区 / 仓库检索（未找到字段级说明）

- **WGRD-Mod-Toolkit** `parameters/visuals.md`（41 行，通读）只看材质/纹理/动画；`parameters/weapons.md` L19 只写 `WeaponCursorType` = "Command/UI classification"；`parameters/interface.md` 讲 UI 坐标/控件语法、无 TUICursorDefinition。整个 `archive/research/WGRD-Mod-Toolkit-src` 的 md 里没有本类字段说明。
- **rd_mod** `development/docs/DATA_MODEL.md` L51/L161 只提到 `TUIResourceTexture`、`WeaponCursorType` 的汇总；无 `TUICursorDefinition` 字段级资料。`development/docs` 其它 markdown 也无。
- **旧浅层档**：`docs/modules/03-visual.md` grep `Cursor|准星|光标` **0 命中**；`docs/modules/00-overview.md` 和 `UNIT_AUTHORING_GUIDE.md` 只在 TUIResourceTexture/视觉链里出现。`docs/UNIT_SCHEMA.md` L395 有 12/2 汇总行。`DEEP_COVERAGE.md` L181/L198 只是队列记录。
- **旧审计**：`archive/shelved/bigmek_data/schema/component_audit.json` → TUICursorDefinition：count 12、sample_ids [115049,115050,115051,115052]、prop_count 2、documented_props 0、missing_props 两项（说明当时无字段文档）。`class_schema_all.json` → 两属性的 types 为 `[ObjectReference, TransTableReference]` / `[EugFloat2]`。
- **Web 2026-12-21**：搜索 `"TUICursorDefinition" Wargame Red Dragon`、`"HardwareMouseCursorAnimation" "RelativeTextPlacement"`、`"WeaponCursorList"`、`"TUITacticalShootingCursorResource"`、`"CursorList" "TUICursorDefinition"` 等：无字段级命中；只有泛化结果（[wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools) 是 NDF 解析工具 README，无字段语义；[PCGamingWiki Wargame: Red Dragon](https://www.pcgamingwiki.com/wiki/Wargame:_Red_Dragon) 只有输入设置）。**未找到**官方/社区对这两个字段或 CursorList key 的枚举说明。

## 7. 坑

1. **只有 2 个字段，别在本类找纹理/热点/尺寸/名称**；它们在 `TMouseCursorAnimation` / `TResourceDescriptorTextureAnimation`。
2. **`HardwareMouseCursorAnimation` 是混合类型**：11/12 是 TransTableReference，不是断链，也不是 “Pointer 为 null”。编辑器只能给 `#115049` 一个 `→ 对象` 跳转；其它 11 个应显示 `TRAN[n] 名`，不要解析成对象 id。
3. **12 个对象没有 debug 名（无 `ClassNameForDebug`/`_ShortDatabaseName`）**：只能按 id 或 `CursorList` 的 key 定位，无法按名字搜索；T-34/单位页里也找不到（闭包交集 0）。
4. **`#113826` 共享（入度 2）**：`#115047.BlankHardwareCursor` 与 `#115049.HardwareMouseCursorAnimation` 都指它。改 HotSpot/TextureList/cycle 会同时影响两者；先 clone `#113826`。12 个 TUICursorDefinition 对象自身**不共享**（每对象入度 1）。
5. **值层共享**：TRAN[284] 被键 2/3 共用，TRAN[288] 被键 7/8 共用；TRAN 不是可 clone 的 NDF 对象。它们只是全库 16,219 条名字池里的索引（仅 263 条被用到）。
6. **不要与 `TUIWeaponCursorDefinition` / `WeaponCursorList` 混**：那是键 1–8 的软件武器光标（UnguidedMissile/GroundMissile/AirMissile/Canon/FastCanon/MG/artillery/SuppressFire）。本类是键 0–11 的硬件光标槽，两者共挂 `#115047` 但不同字段/键域。
7. **只有 0=blank、1=default 有数据对照**（与 `BlankHardwareCursor`/`DefaultHardwareCursor` 同对象/同 TRAN）。键 2–11 的状态名未知；不要根据 TRAN 名给槽起名，也不要盲加 key 12+ 或删键/重排（T-UICURSOR-05）。
8. **TRAN 名字不是对象引用**：`FX_Feedback… / MainPositionEvents / Zoom2 / Zoom3 / Zoom4 / ScriptZoneManagerProxy` 是全局名字池条目；TAreaEffect 等深档也见过“字段名与值看起来无关”的 TRAN 值（如 `MeshMaterial=GlobalFreeTypeGenerator`）。不要按字段语义编造新 TRAN，不要把它们当普通对象路径。
9. **不要从单位/武器模块找入口**：2,204 个地面单位、2,641 个 TUniteDescriptor 都不在这条链；入口是 `TWorldInterface #115030 → #115040 → #115047`。
10. **其余 9 个 `TMouseCursorAnimation` 对象入度 0**：可能遗留，也可能由引擎内建名表使用；不能假定可随便改/随便用。唯一有 NDF 入边的是 `#113826`。
11. **`RelativeTextPlacement` 单位/原点未知**：不要把它当像素或硬套归一化；不要与 `TUIWeaponCursorDefinition.OverrideRelativeTextPlacement` / `TMouseCursorAnimationSoftware.RelativeTargetPointerPlacement` 混淆。键 0 无此字段，回落未知。
12. **`TUIResourceTexture` 不在本类的纹理解析链上**：硬件光标是 `TResourceDescriptorTextureAnimation.FileNameList` 的 `.tga/.tgv` 逻辑路径；不要把“所有 UI 图都走 TUIResourceTexture”套到这里。
13. **TOPO 根≠自动枚举**：`#115030` 无入边、标 top，但本类 12 个对象全是 `CursorList` 显式 MapList 的 value；加入新对象/新键能否被读取未证。
14. **TGV 读取坑（2026-12-21 已按 lead 跨档更正）**：`data/reports/vfs_index.json` 的 offset 是 edat 容器内相对偏移；读 `48574\ZZ_2.dat` 须加 `edat.EdatContainer.file_offset`（=49152）或用 `core/game_data.py::read_path` / `edat.EdatContainer.read`。直接按 raw 57344 读到的是 `2d\area\noise.tgv`（128×128、DXT5、6 mip），**不是 #113827**。正确 `#113827` = 32×32、A8R8G8B8_LIN、1 mip、104 B；10 个 `TResourceDescriptorTextureAnimation` 共 72 帧全部存在（67 帧 32×32、5 帧 64×64，合计 85,820 B、69 个不同 MD5）。

## 8. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 状态 | 做什么 | 观察 / 预期 |
|---|---|---|---|
| T-UICURSOR-01 | not_run | 克隆 `#115050`（键1，保留 RelativeTextPlacement=(0.9,0.9)），`HardwareMouseCursorAnimation` 设为 ObjectReference→`#113828`（Pointeur 32 帧；HotSpot 2,2）；`#115047.CursorList{1}`→克隆体；进战术战斗触发默认瞄准光标 | 默认光标是否变成 32 帧 Pointeur → 验证 union 的对象引用分支可用；无变化/报错 → 该槽只认 TRAN 或 `DefaultHardwareCursor` 覆盖 |
| T-UICURSOR-02 | not_run | 克隆 `#113826`→A、`#113827`→B；B.FileNameList[0] 改现有 `Curseur_Reco.tga`（32×32；HotSpot 16,16），A.TextureList→B，A.HotSpotX/Y=16；克隆 `#115049`→D，D.HardwareMouseCursorAnimation→A，CursorList{0}→D（原 BlankHardwareCursor 仍指 #113826） | 槽0/默认是否出现新图并按新热点命中；原 BlankHardwareCursor 应保持旧图（证明 clone 隔离共享），并证明纹理/热点来自下游对象 |
| T-UICURSOR-03 | not_run | 给键 2–11 各克隆一个槽，仅把 `RelativeTextPlacement` 改成互异值（键 k→(0.1*k,2.0)）接回；战斗中让光标进入各种可选状态并截图记录文字位置反查 key | 若文字随 key 移动：同时证明该字段管文字位置并实测出 key→状态映射；若不动：字段可能作用于别的东西 |
| T-UICURSOR-04 | not_run | 克隆 `#115050`，把 HardwareMouseCursorAnimation 从 TRAN[283] 依次改为 TRAN[284] / TRAN[288]，CursorList{1}→克隆体，分别观察默认光标 | 不同 TRAN 导致可区分动画 → TRAN 走另一套动画名注册表；毫无变化 → 可能是占位/被 Default 覆盖。勿直接改原对象 |
| T-UICURSOR-05 | not_run | 备份后给 CursorList 追加 key 12（克隆 #115060 并接一个新动画或 #113826），另一次删 key 11；跑各光标状态 | 新键被读取/状态缺失回落另一槽 → key 是运行时 enum；完全无影响/崩溃 → 固定键集，禁任意增删 |
| T-UICURSOR-06 | not_run | 把 `#115047.DefaultHardwareCursor` 改 TRAN[284] 而保留 CursorList{1}；另一组只把 CursorList{1} 克隆体.RelativeTextPlacement 改 (0.5,3.0)；观察默认光标/文字 | 判断真实默认取 `DefaultHardwareCursor` 还是 `CursorList[1]`（当前两者值相同） |
| T-UICURSOR-07 | not_run | 克隆 `#115051`（键2）后删 `RelativeTextPlacement`（或置 (0,0)）接回；另给 `#115049` 加 (0.5,1.5)。按 T-UICURSOR-03 的 key→状态 映射触发 | 缺省时的回落/默认位置；键0加字段后的文字表现 |

> 未执行、未启动游戏；所有结果栏在 JSON 里均为“未执行 + 预期/判读”。

## 9. 未知项（open questions）

1. **`CursorList` 键 0–11 的完整状态枚举**：只有 0=blank、1=default 有数据对照；2–11 无状态名。EXE 有 9 个 `TC_*` token（NCS/NOLOS/MR/OTC/OOR/INEFF/NOWEAP/ERRPOS/ERRTARG；候选英文 NO CLEAR SIGHT / NO LINE OF SIGHT / MINIMAL RANGE / ? / OUT OF RANGE / INEFFICIENT / NO WEAPON / INCORRECT POSITION / NOT A VALID TARGET），但未找到它们与 0–11 的对应关系，且 9 个 token 对 12 个槽也对不齐。
2. **11 个 TransTableReference 在运行时如何解析**：查哪份表/脚本/资源？是名字→动画还是遗留占位？为何键1 的 TRAN[283] 恰等于 `DefaultHardwareCursor`、键0 的 `#113826` 恰等于 `BlankHardwareCursor`？
3. **`RelativeTextPlacement` 的坐标系/单位/原点**：像素、光标尺寸归一化还是屏幕归一化？是给 `TextStyle_*` 的提示字、PrecisionIndicator 还是别的元素？键0 缺值时引擎默认是什么？
4. **运行时谁按什么条件选择哪个 key**？`CursorList` 与 `WeaponCursorList` 的优先级/组合关系（武器类型 1–7 与状态槽 2–11 同时存在）未知。
5. **9 个入度 0 的 TMouseCursorAnimation**（Pointeur/Select/capture/Reco/Interdit/Atterissage/supply/load/merge）是死资产还是引擎按内建名使用？能否直接作为 `HardwareMouseCursorAnimation` 的对象引用目标？
6. **`IgnoreContent` 的语义**（只有 #113826=True）；**光标缩放/尺寸**是否只由 TGV 决定，是否随分辨率/UI 缩放变化（#113826 的 TGV 经更正为 32×32、A8R8G8B8_LIN、1 mip、104 B，仅探测到 blank）。
7. 缺失/无效的 `HardwareMouseCursorAnimation` 会回落到 Blank/Default，还是显示默认箭头/报错/不显示？
8. 新增 key 12+ / 删键 / 重排的后果（`T-UICURSOR-05`）；`CursorList` 是固定枚举键还是纯查表。
9. 是否存在 NDF 审查看不到的硬编码 key 名/状态枚举（`TUITacticalShootingCursorRenderer` 内）？本类是否在 tactical shooting 之外复用？
10. 本轮只读 `everything.ndfbin`（工作区主库）。未逐一检查其它 patchable NDF 中是否还有本类实例（按 schema_reference 的 objects=12 口径应为全部）。

## 10. 来源 / 复现

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式）；`data/reports/schema_reference.json`（TUICursorDefinition、TUITacticalShootingCursorResource、TUIWeaponCursorDefinition、TMouseCursorAnimation、TMouseCursorAnimationSoftware、TResourceDescriptorTextureAnimation 条目）；`data/reports/schema_classes.json`、`docs/UNIT_SCHEMA.md` L395/L406/L415–416/L600。
- `docs/modules/00-overview.md` §1–§3；`docs/modules/03-visual.md`（旧浅层，无光标条目）；`docs/modules/DEEP_COVERAGE.md` L181/L198。
- `docs/modules/deep/TUIResourceTexture.md` §2.2/§2.5/§3.4/§4（TacticalCursors mask=4210688、11 张 TacticalCursors 贴图、TMouseCursorAnimationSoftware.TextureList 12 次/8 目标）；`docs/modules/deep/TTextStyle.md` §3.3.5（#115047 的 6 个 TextStyle 槽与 6 个 CursorColor）；`docs/modules/deep/TAreaEffect.md` §2.1（TRAN 名字池跨类型复用旁证）；`data/modules/deep/TAmmunition.json`（WeaponCursorType 交叉表推断）。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（值类型、严格 schema、ObjectReference vs TransTableReference、稀疏实例）；§6（375 类/126,019 对象）；`docs/NDF_FORMAT.md` §3（TRAD/.dic）与 §5（TGV 结构）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（41 行；无光标字段）、`weapons.md` L19（WeaponCursorType=Command/UI classification）、`interface.md`（UI 坐标；无本类）。`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L51/L161（无本类字段级资料）。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`（TUICursorDefinition 12/2；types 两属性）、`component_audit.json`（count 12；documented_props 0；缺两字段）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L13677–13682、L13701–13705、L8312–8313；`archive/shelved/tools_legacy/re_query.py`/`re_pe.py` 的 xref 索引检索方式。
- `data/orig/WarGame3.exe.orig` 只读：字符串块 0x161D6BC、0x161D6D0、0x161D6F0；xref 0x1303A43、0x1305FDB、0x1305FF4；字段名块 0x161DA38 起；RTTI 与静态初始化地址见 §6.1。
- `data/reports/vfs_index.json`（`pc\texture\assets\2d\curseur\curseur_blank_01.tgv` → `48574\ZZ_2.dat`，容器内相对 offset 57344；+ `edat.EdatContainer.file_offset` 49152 = 原始 106496）；`core/game_data.py::read_path` 只读核对 72 帧全部存在（67 帧 32×32、5 帧 64×64，均 A8R8G8B8_LIN / 1 mip，合计 85,820 B），#113827 为 32×32、104 B。另见 [TResourceDescriptorTextureAnimation 深档](TResourceDescriptorTextureAnimation.md)（lead 跨档更正）。
- Web（2026-12-21）：`web_search` 上述关键词，无字段级命中；[wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools)（仅解析工具 README）、[PCGamingWiki Wargame: Red Dragon](https://www.pcgamingwiki.com/wiki/Wargame:_Red_Dragon)（仅输入设置）。
- 复现：`python core\ndf_explore.py props TUICursorDefinition`；`python core\ndf_explore.py object 115050 --depth 3`；`python core\ndf_explore.py class-objs TUICursorDefinition --limit 20`；`python core\ndf_explore.py object 115047 --depth 2`。只读、未改 `data/ndf/everything.ndfbin`。
