# TMouseCursorAnimation · 鼠标光标动画（硬件光标帧动画）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-mouseanim` · 状态 **needs_test** · 置信度 **确定**（类结构、10 实例、5 个声明属性、入/出边、TOPO/EXPR、TGV 尺寸为本轮只读重算；`AnimationCycleTime` 的“整段周期 ÷ 帧数”有 EXE 代码，`HotSpotX/Y` 的像素原点/单位与 `IgnoreContent` 的含义属推断/未定）
>
> 机器可读版：[`data/modules/deep/TMouseCursorAnimation.json`](../../../data/modules/deep/TMouseCursorAnimation.json)。数据源：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象，只读）、`data/reports/schema_reference.json`、`data/reports/vfs_index.json`、`data/orig/WarGame3.exe.orig`（只读）、安装目录 `...\WarGame\PC\...` 的 EDAT 只读。**本轮没有启动游戏、没有改 NDF、没有改游戏文件**；tests 全部 `not_run`。

## 0. 一句话

**10 个全局硬件鼠标光标动画描述符**：每个只有 5 个声明属性——`AnimationCycleTime`（整段周期）、`TextureList`（**单个** `ObjectReference` → `TResourceDescriptorTextureAnimation`，后者 `FileNameList` 给 1 或 32 帧 `.tga` 路径）、`HotSpotX/HotSpotY`（热点像素）、`IgnoreContent`（仅 #113826 有）。10 个全在 TOPO、全有 `$/GFX/Everything/Curseur_*` 导出名；但 NDF 引用边只有 **2 条**、都指向 **#113826（Curseur_Blank）**。其余 9 个 0 入边。**同一个类名还在另外 3 个 NDF 库里有 24 个实例**（components 15 / mousecursors 8 / mousecursordefault 1，全 VFS 合计 **34** 个）。

## 1. 在对象图里的位置

```text
TWorldInterface #115030 → … → TUITacticalShootingCursorResource #115047 (29 属性)
 ├─ BlankHardwareCursor    ObjectReference ───────────────┐
 ├─ DefaultHardwareCursor  TransTableReference TRAN[283]  │
 ├─ CursorList : MapList<UInt32, TUICursorDefinition> {0..11 → #115049..#115060}
 │     #115049.HardwareMouseCursorAnimation  ObjectReference ──┤ 两条入边都落在 #113826
 │     #115050..#115060 的 HardwareMouseCursorAnimation = TRAN[283..291]（不是本类对象）
 ├─ WeaponCursorList {1..8} → TUIWeaponCursorDefinition → TMouseCursorAnimationSoftware   ← 另一类（软件武器光标）
 └─ …

                            ▼ 2 条 NDF 入边
TMouseCursorAnimation #113826  (TOPO top=True; EXPR $/GFX/Everything/Curseur_Blank)
  AnimationCycleTime = 1.0
  TextureList        → TResourceDescriptorTextureAnimation #113827
                         UsefulnessMask = 4210688 (0x404000)
                         FileNameList = ["GameData:/Assets/2D/Curseur/Curseur_Blank_01.tga"]   ← 1 帧
  HotSpotX = 1, HotSpotY = 1
  IgnoreContent = True

同类另 9 个（全 TOPO + EXPR、NDF 入边 0）：
  #113828 Curseur_Pointer       32 帧  cycle 3.2  hs(2,2)
  #113830 Curseur_Select        32 帧  cycle 3.2  hs(2,2)
  #113832 Curseur_Capture        1 帧  cycle 1.0  hs(32,32)
  #113834 Curseur_Oeil           1 帧  cycle 1.0  hs(16,16)   (纹理文件叫 Curseur_Reco.tga)
  #113836 Curseur_Interdit       1 帧  cycle 1.0  hs(16,16)
  #113838 Curseur_Atterissage    1 帧  cycle 1.0  hs(16,16)
  #115148 Curseur_Supply         1 帧  cycle 1.0  hs(32,32)
  #115150 Curseur_Load           1 帧  cycle 1.0  hs(32,32)
  #115152 Curseur_Merge          1 帧  cycle 1.0  hs(32,32)
```

- **入边**：全库只有 2 条，均为 ObjectReference，且都 → `#113826`：`#115047.BlankHardwareCursor` 与 `#115049.HardwareMouseCursorAnimation`（`#115047.CursorList{0}` 的槽；12 个槽里唯一走对象引用的那个）。#113826 入度 2，是唯一被共享的对象；其余 9 个入度 0。
- **出边**：每个动画恰 1 条 `TextureList` → 一个互不相同的 `TResourceDescriptorTextureAnimation`（10 个目标各有 1 条入边）。无其它 ObjectReference 出边，也没有名字字段。
- **不在单位链里**：T-34_85M #19914 的前向闭包 295 个对象与本类 10 个交集 0；反向闭包中没有任何 `TUnite*`。这是全局 UI 光标资源。
- **登记**：10/10 `top=True`（TOPO 30,258 个 id 中）；10/10 有且仅有 1 条唯一 EXPR 导出名（全库 15,874 条唯一导出）；10 个都没有 `ClassNameForDebug` / `_ShortDatabaseName`。

## 2. 全库数据画像

### 2.1 声明属性（正好 5 个）

| 属性 | prop id | NDF 类型 | C++ 偏移（EXE） | 填充 | 分布 / 说明 |
|---|---:|---|---:|---:|---|
| `AnimationCycleTime` | 1518 | Float32 | 0x60 | 10 / 10（100%） | `1.0`×8；`3.200000047683716`×2（#113828/#113830，32 帧） |
| `TextureList` | 1519 | **ObjectReference**（单个；不是 List） | 0x54 | 10 / 10（100%） | 10 个不同目标：113826→113827、113828→113829、113830→113831、113832→113833、113834→113835、113836→113837、113838→113839、115148→115149、115150→115151、115152→115153 |
| `HotSpotX` | 1520 | UInt32 | 0x58 | 10 / 10（100%） | 1 (×1)、2 (×2)、16 (×3)、32 (×4) |
| `HotSpotY` | 1521 | UInt32 | 0x5c | 10 / 10（100%） | 与 HotSpotX 逐对象相等，同上 |
| `IgnoreContent` | 1522 | Bool | 0x64 | 1 / 10（10%） | 仅 #113826=True；其余 9 个无该属性 |

- 与 `data/reports/schema_reference.json` 的 `TMouseCursorAnimation` 条目（objects=10；5 props；used 10/10/10/10/1）逐项一致；`docs/UNIT_SCHEMA.md` L406 同为 `10 | 5 | AnimationCycleTime, HotSpotX, HotSpotY, TextureList, IgnoreContent`。
- 10 个对象都只写声明的属性：9 个 4 属性、1 个 5 属性；没有 `ClassNameForDebug`、`_ShortDatabaseName` 或第 6 个属性。属性出现顺序固定为 `AnimationCycleTime → TextureList → HotSpotX → HotSpotY → [IgnoreContent]`。
- EXE 字段注册函数 **0x74a0c0** 的 5 次注册与 NDF 的 5 个字段一一对应（见 §5）。**无 NDF 未导出的隐藏字段**。

### 2.2 10 个实例总表

“首/末文件”省略前缀 `GameData:/Assets/2D/Curseur/`；尺寸是本轮用 EDAT 正确读 TGV 头得到的（见 §2.6 的修正）。`EXPR` 全名均为 `$/GFX/Everything/<表中名>`。

| id | EXPR 名 | TextureAnimation id | 帧数 | 文件名（首 → 末） | 图尺寸 | cycle | HotSpot | IgnoreContent | 入度 |
|---:|---|---:|---:|---|---|---:|---|---|---:|
| **113826** | `Curseur_Blank` | 113827 | 1 | `Curseur_Blank_01.tga` | 32×32 | 1.0 | 1,1 | **True** | **2** |
| 113828 | `Curseur_Pointer` | 113829 | 32 | `Pointeur0001.tga` → `Pointeur0032.tga` | 32×32 | 3.2 | 2,2 | — | 0 |
| 113830 | `Curseur_Select` | 113831 | 32 | `Select0001.tga` → `Select0032.tga` | 32×32 | 3.2 | 2,2 | — | 0 |
| 113832 | `Curseur_Capture` | 113833 | 1 | `curseur_capture.tga` | 64×64 | 1.0 | 32,32 | — | 0 |
| 113834 | `Curseur_Oeil` | 113835 | 1 | `Curseur_Reco.tga` | 32×32 | 1.0 | 16,16 | — | 0 |
| 113836 | `Curseur_Interdit` | 113837 | 1 | `Curseur_Interdit_l.tga` | 32×32 | 1.0 | 16,16 | — | 0 |
| 113838 | `Curseur_Atterissage` | 113839 | 1 | `Curseur_Atterissage.tga` | 64×64 | 1.0 | 16,16 | — | 0 |
| 115148 | `Curseur_Supply` | 115149 | 1 | `curseur_supply.tga` | 64×64 | 1.0 | 32,32 | — | 0 |
| 115150 | `Curseur_Load` | 115151 | 1 | `curseur_load.tga` | 64×64 | 1.0 | 32,32 | — | 0 |
| 115152 | `Curseur_Merge` | 115153 | 1 | `curseur_merge.tga` | 64×64 | 1.0 | 32,32 | — | 0 |

- **id 形状**：前 7 个是 #113826–#113838 的连续偶数（奇数 113827…113839 是配对的 TResourceDescriptorTextureAnimation），后 3 个是 #115148/#115150/#115152（配对 115149/115151/115153）。不要按 id 连续性推断语义顺序。
- **名字只能靠 EXPR 认**：10 个全都没有 debug 名。EXPR 名与资源文件 stem 不一定同名：`Curseur_Oeil` 的图是 `Curseur_Reco.tga`；`Curseur_Pointer` 的帧是 `Pointeur000N.tga`；`Curseur_Interdit` 的图是 `Curseur_Interdit_l.tga`。
- **共享对象**：只有 #113826 被两处引用（见 §2.4）。
- **帧清单**：`Pointeur0001..0032`、`Select0001..0032` 是连续的 32 帧；其余都是单帧。72 条路径全部不同（无复用帧）。

### 2.3 值分布 / 填充

```text
AnimationCycleTime : 1.0 ×8 ；3.200000047683716 ×2（float32(3.2)，即 32 帧那两个）
HotSpotX / HotSpotY: (1,1) ×1  (2,2) ×2  (16,16) ×3  (32,32) ×4    ← 10/10 都是 x==y
IgnoreContent      : True ×1（#113826）；缺省 ×9
TextureList        : 10 个互不相同目标；目标 UsefulnessMask 全 4210688；目标 FileNameList：长度 1 ×8、32 ×2
FileNameList       : 共 72 条 TableStringFile；72 条全不同；72/72 可在 VFS 找到 .tgv
入度               : 2 ×1（#113826）；0 ×9
TOPO               : top=True ×10（无 top=False）
EXPR               : 每对象恰 1 条，全部 $/GFX/Everything/Curseur_*（共 10 条、互不重复）
```

### 2.4 入边 / 出边 / 共享 / 可达性

| 项目 | 结果 |
|---|---|
| 入边总数 | **2**（全为 ObjectReference，全 → #113826） |
| 入边来源 | `TUITacticalShootingCursorResource #115047.BlankHardwareCursor`；`TUICursorDefinition #115049.HardwareMouseCursorAnimation` |
| 每对象入度 | #113826=2；其余 9 个=0 |
| 对象共享 | 仅 #113826（两处）；其余 9 个没有任何 NDF 引用 |
| 出边 | 10 条 `TextureList` → 10 个不同的 `TResourceDescriptorTextureAnimation`；目标各入度 1 |
| 间接链 | #113826 → #113827 → FileNameList[0] `GameData:/Assets/2D/Curseur/Curseur_Blank_01.tga`（VFS `pc/texture/assets/2d/curseur/curseur_blank_01.tgv`，32×32，A8R8G8B8_LIN，mip 1） |
| TOPO / EXPR | 10/10 top=True；10/10 各 1 条 EXPR，如 §2.2 |
| T-34 可达性 | 不可达：Unit_T34_85M #19914 前向闭包 295 个对象 ∩ 本类 = ∅；反向闭包无 TUnite* |
| 同类对象全库 | everything.ndfbin：10；ui/components.ndfbin：15；mousecursors.ndfbin：8；mousecursordefault.ndfbin：1（全 VFS 合计 34） |

消费链（只有 #113826 有完整链）：

```text
#115049.HardwareMouseCursorAnimation ─┐
                                      ├→ TMouseCursorAnimation #113826 → TResourceDescriptorTextureAnimation #113827 → FileNameList[0]
#115047.BlankHardwareCursor ──────────┘    （TOPO top；EXPR $/GFX/Everything/Curseur_Blank）
```

### 2.5 同一类名在其它 3 个 NDF 库的实例（本轮新发现）

**全 VFS 12,093 个 `.ndfbin`** 都扫过（`game_data.GameData()` overlay 读取、解压后搜 `TMouseCursorAnimation` / `MouseCursorAnimation` / `Curseur_`）：只有 4 个文件命中——`everything.ndfbin` 与本节的 3 个。对象 id 空间**各自独立**。

| NDF 库 | 实例 | 该类声明的字段 | top / EXPR | 谁用它们 |
|---|---:|---|---|---|
| `pc/ndf/patchable/ui/components.ndfbin` | **15** | AnimationCycleTime、TextureList、HotSpotX、HotSpotY（**无 IgnoreContent**） | 11 top + 4 non-top；11 个 top 有 `$/UI/Components/MouseCursorAnimation*`；4 个 non-top 无 EXPR | 4 个被 `TUIStrategicOrderFeedbacksResources #2441` 直接引用（见下）；其余 11 个 top 0 入边 |
| `pc/ndf/patchable/mousecursors.ndfbin` | **8** | AnimationCycleTime、TextureList、HotSpotX、HotSpotY（无 IgnoreContent） | 8/8 top；EXPR `$/MouseCursors/CursorCameraScroll{Top,Bottom,Left,Right,TopLeft,TopRight,BottomLeft,BottomRight}` | 0 条 ObjectReference 入边 |
| `pc/ndf/nonpatchable/system3d/mousecursordefault.ndfbin` | **1** | 只声明 AnimationCycleTime、TextureList（**无 HotSpotX/Y、无 IgnoreContent**） | 1/1 top；EXPR `$/M3D/Input/DefaultCursor_Interface` | `TLoadableActivateMouseCursor #2.MouseCursorAnimation`（ObjectReference）→ 该动画 #0 |

**components.ndfbin 的 4 个被引用实例**（`#2441 TUIStrategicOrderFeedbacksResources`，top=True；被 `#2434 TUIWargameStrategicResources.OrderFeedbacksResources` 引用；#2434 top、0 入边、EXPR `$/UI/Components/StrategicResources`）：

| #2441 的字段 | → TMouseCursorAnimation | 纹理（vfs pc/texture/assets/2d/...） | 帧 | cycle | HotSpot | 图尺寸 |
|---|---:|---|---:|---:|---|---|
| `DefaultPointer` | 2467 | `cursors/CursorDefault.png` | 1 | 1.0 | 无（缺 HotSpot 字段） | 32×32 |
| `ZoneAvailableForActionPointer` | 2468 | `curseur/Pointeur0001..0032.tga` | 32 | 3.2 | 2,2 | 32×32 |
| `ZoneNotAvailableForActiontPointer` | 2469 | `curseur/Curseur_Interdit_l.tga` | 1 | 1.0 | 16,16 | 32×32 |
| `GlassPointer` | 2470 | `cursors/ZoomCursorWhite.png` | 1 | 1.0 | 无（缺 HotSpot 字段） | 32×32 |

- components 的 **11 个 top 导出**（id 606,608,…,626，全 1 帧 / cycle 1.0 / 32×32）：`$/UI/Components/MouseCursorAnimationDefault`(CurseurDefault.png, hs 1,1)、`…DefaultFull`(PointerFull.png, hs 1,1)、`…PointerSelectionGreen`(hs 16,16)、`…PointerSelectionWhite`(hs 1,1)、`…PointerSelectionOrange`(hs 1,1)、`…PointerSelectionYellow`(hs 1,1)、`…PointerSelectionRed`(hs 16,16)、`…OrderCursorRed`/`Green`/`Yellow`/`White`（均 16,16）。
- **mousecursors.ndfbin 的 8 个**：id 0,2,…,14；全 top、1 帧、cycle 1.0、HotSpot (15,15)、32×32；纹理 `Cursors/CursorScroll*.png`。与 8 个 `TResourceDescriptorTextureAnimation`（id 1,3,…,15）交替成对。没有对象引用它们。
- **mousecursordefault.ndfbin**：对象 0 = 动画（cycle 1.0，纹理 `Cursors/CursorDefault.png` 32×32）；对象 2 = `TLoadableActivateMouseCursor`（top，EXPR `$/M3D/Input/ActivateMouse`），它的 `MouseCursorAnimation`（ObjectReference）→ 对象 0。`TLoadableActivateMouseCursor` 这个类不在 everything.ndfbin 的 375 类里（EXE 有）；本轮在它的字段注册函数里只看到 `MouseCursorAnimation` 一个字段（+0xc），NDF 对象也只写了这一个。
- 结论/不确定：在同一构建里，**有真实 NDF 引用**的同类对象只在 components（4 个）和 everything（#113826，2 条入边）以及 mousecursordefault（1 个）；其余 top+EXPR 对象（everything 9 个+components 11 个+mousecursors 8 个）是否由引擎按 EXPR 名消费没有直接证据（见 §9）。

### 2.6 TGV 尺寸复测（修正旧档的 128×128）

旧档 `docs/modules/deep/TUICursorDefinition.md/.json` §4 写 #113826 的唯一帧 `curseur_blank_01.tgv` 为 **128×128 / DXT5 / 6 mip**。本轮用 **EDAT 的 read（文件内 offset + `file_offset`=49152）** 读出 104 B，md5 = `56cf4ed955720e239b059e931e2bbb99`，与 EDAT 字典里的 checksum 完全一致；TGV 头实际为：

```text
curseur_blank_01.tgv:  version=2, compressed=1, width=32, height=32, image=32×32, mip_count=1, pixel_format='A8R8G8B8_LIN'
```

若不用 EDAT read 而直接把 vfs_index 的 `offset=57344` 当文件绝对位置读，读到的 TGV 头是 128×128（那一份的 md5 对不上 checksum，是别的数据）。**所以旧数字应纠正为 32×32 / A8R8G8B8_LIN / 1 mip**。

全部 72 帧都按 EDAT read 核对过尺寸：32×32 图 5 个对象（113826、113828、113830、113834、113836），64×64 图 5 个对象（113832、113838、115148、115150、115152）；首帧 TGV 均 `v2 / compressed / A8R8G8B8_LIN / mip_count=1`。没有 128×128，也没有 DXT5 的帧。

## 3. 五个声明属性逐条

### 3.1 `AnimationCycleTime` — Float32，10/10，C++ +0x60

**含义**：整段动画一个周期的**总时长**（不是每帧时长）。EXE 的 vtable 槽 7 （VA 0x747320，TMouseCursorAnimation 重写）读取 `[this+0x60]`，除以 `TextureList` 目标的帧数 `[Texture+0x28]`，把结果（double）存到 `[this+0x10]`：`per_frame = AnimationCycleTime / frame_count`。同 vtable 槽 10（0x748530）用 `[Texture+0x28]` 作为循环上限、逐项访问 `[Texture+0x24]+i*8` 的帧条目 —— 该数字即帧数（与本轮实测的 FileNameList 长度 1/32 完全吻合）。单位推断为**秒**（名字/数值/除法行为一致，未实机确认）。

**典型值**：`1.0`×8（全部单帧对象）；`3.200000047683716`×2（#113828、#113830，都 32 帧）。按上述公式：32 帧时 Cycle 3.2 → 0.1 秒/帧（约 10 fps）；单帧 1.0 → 1.0 秒（静态无感）。NDF 里的 `3.200000047683716` 只是 float32 的 3.2，不是特殊值。

**怎么改**：改它 = 改整段速度（帧数不变时值越小越快；6.4 为半速、1.6 为倍速）。不要当成每帧时长；与目标的 `FileNameList` 长度联动（把 32 帧目标塞给 cycle=1.0 的动画，就会变成 0.03125 秒/帧）。保持 >0（0/负值未测）。单帧对象改它很可能没可见效果（除非以后换多帧目标）。

### 3.2 `TextureList` — ObjectReference，10/10，C++ +0x54

**含义**：**单个** `ObjectReference` → `TResourceDescriptorTextureAnimation`（不是 List/数组）。目标类有 2 个 NDF 字段：`FileNameList`（List<TableStringFile>，逐帧 `.tga` 逻辑路径）和 `UsefulnessMask`。真正的“列表”在这两层的目标上。硬件光标链**不经过** `TUIResourceTexture`（那是软件武器光标 `TMouseCursorAnimationSoftware.TextureList` 的 List<TUIResourceTexture>）。

**典型值**：10/10 有值、10 个目标全部不同、无共享（映射见 §2.2/§2.4）；目标均为全部 10 个 `TResourceDescriptorTextureAnimation` 实例、`UsefulnessMask=4210688 (0x404000)`。帧数为 `FileNameList` 长度：1 ×8、32 ×2，总 72 条 `.tga` 路径全唯一、72/72 在 VFS 中存在。名字叫 List 是历史命名。

**怎么改**：要换帧序列 → 克隆**整条链**（先动画、再它指向的 `TResourceDescriptorTextureAnimation`），改克隆目标 `FileNameList`，再让克隆动画的 `TextureList` 指向克隆目标。每项写 `GameData:/Assets/2D/Curseur/<Name>.tga` 的 TableStringFile（真实资产在 VFS 中是 `.tgv`）；写不存在的路径后果未测。不要直接往 `TextureList` 塞数组；不要改 `UsefulnessMask` 猜意思（全 10 个都同值）。#113826 的链有 2 个入边，改前先 clone。

### 3.3 `HotSpotX` / `HotSpotY` — UInt32，10/10，C++ +0x58 / +0x5c

**含义**：光标“热点”（光标图中被当作鼠标实际位置的点）的坐标。从值×尺寸看，最合理是自图像**左/上边缘的像素偏移**（34 个跨库对象都只有 1,2,15,16,32 这种像素量级，没有 0.x 归一化值，也没有超过图像宽/高的值）。**原点、0 起或 1 起、是否随 UI/分辨率缩放、越界行为都未实测**；EXE 只追到字段注册（0x74A0FD / 0x74A116），没追到读取点。

**典型值**（本轮 EDAT 读 TGV 后按实际尺寸）：`32×32` 图 5 个 → (1,1)×1（#113826）、(2,2)×2（#113828/#113830）、(16,16)×2（#113834/#113836）；`64×64` 图 5 个 → (32,32)×4（#113832/#115148/#115150/#115152）、(16,16)×1（#113838）。**10/10 是 (x,x) 成对**，整类值集合是 {1,2,16,32}。跨库旁证（同类同值）：components 32×32 图用 1,1/2,2/16,16；mousecursors 32×32 全 15,15；`#2468`（32 帧 Pointeur 副本）2,2。

**怎么改**：先按图像实际尺寸定（不要一律套“中心”：64×64 的 capture/supply/load/merge 是 32,32 但 Atterissage 64×64 是 16,16；32×32 的 Pointeur/Select 2,2 贴左上，Reco/Interdit 16,16 中心）。**必须 X/Y 成对改**。疑似最大值是 `width-1`/`height-1`（64×64 → 32,32 只是中心附近；没有 63 的样本），别直接写越界值。它不是“热区大小”，也不是 `RelativeTextPlacement`（那是 TUICursorDefinition 字段）。

### 3.4 `IgnoreContent` — Bool，1/10，C++ +0x64

**含义**：直译“忽略内容”。EXE 里该字段名只在 TMouseCursorAnimation 的注册函数出现一次；没追到读取代码。**只有 everything.ndfbin 的类声明有它**（另 3 个 NDF 库的同类 schema 都没有）。全库仅 **#113826（Curseur_Blank）= True**，其余 9 个没有这个属性。猜测与“空白光标是否忽略底层内容/像素命中（例如点击穿透/不遮挡）”有关，但无证据。

**典型值**：填充 1/10（10%），仅 #113826=True；9/10 缺省。缺省时引擎默认值未知（不一定是 False）。

**怎么改**：不是必填，9/10 不写也正常。只有做 T-MCA-04 对比实验时才去改：克隆 #113826，把 IgnoreContent 设 False，接回两个引用之一/全部，观察是否还看得见、是否挡点击/hover。不要仅凭字段名当“点击穿透”使用。

## 4. 典型样本（原样 dump）

```text
TMouseCursorAnimation #113826   (TOPO top=True; EXPR $/GFX/Everything/Curseur_Blank)
  AnimationCycleTime   Float32            1.0
  TextureList          ObjectReference    -> TResourceDescriptorTextureAnimation #113827
  HotSpotX             UInt32             1
  HotSpotY             UInt32             1
  IgnoreContent        Bool               True
TResourceDescriptorTextureAnimation #113827   (top=False; 仅 #113826 引用)
  UsefulnessMask       UInt32             4210688
  FileNameList         List[1]            ["GameData:/Assets/2D/Curseur/Curseur_Blank_01.tga"]

TMouseCursorAnimation #113828   (top=True; EXPR $/GFX/Everything/Curseur_Pointer; 入度 0)
  AnimationCycleTime   Float32            3.200000047683716
  TextureList          ObjectReference    -> TResourceDescriptorTextureAnimation #113829
  HotSpotX             UInt32             2
  HotSpotY             UInt32             2
TResourceDescriptorTextureAnimation #113829
  UsefulnessMask       UInt32             4210688
  FileNameList         List[32]           ["GameData:/Assets/2D/Curseur/Pointeur0001.tga", … , "…/Pointeur0032.tga"]

TMouseCursorAnimation #115148   (top=True; EXPR $/GFX/Everything/Curseur_Supply; 入度 0)
  AnimationCycleTime   Float32            1.0
  TextureList          ObjectReference    -> TResourceDescriptorTextureAnimation #115149
  HotSpotX             UInt32             32
  HotSpotY             UInt32             32
TResourceDescriptorTextureAnimation #115149
  UsefulnessMask       UInt32             4210688
  FileNameList         List[1]            ["GameData:/Assets/2D/Curseur/curseur_supply.tga"]
```

消费方（只到 #113826）：

```text
TUITacticalShootingCursorResource #115047
  BlankHardwareCursor    ObjectReference  -> TMouseCursorAnimation #113826
  DefaultHardwareCursor  TransTableReference TRAN[283] FX_FeedbackSS_Degats_OffScreen_Call
  CursorList             MapList[12]      {0→#115049, 1→#115050, …, 11→#115060}
TUICursorDefinition #115049   (CursorList{0}；唯一 ObjectReference 的槽)
  HardwareMouseCursorAnimation   ObjectReference    -> TMouseCursorAnimation #113826
  (RelativeTextPlacement 未设置)
```

跨库样本：

```text
ui/components.ndfbin（库内 #2441 TUIStrategicOrderFeedbacksResources，top=True）
  DefaultPointer               -> TMouseCursorAnimation #2467  (CursorDefault.png；无 HotSpot 字段；cycle1.0)
  ZoneAvailableForActionPointer -> TMouseCursorAnimation #2468  (Pointeur0001..0032.tga；32帧；3.2；hs 2,2)
  ZoneNotAvailableForActiontPointer -> TMouseCursorAnimation #2469  (Curseur_Interdit_l.tga；1帧；1.0；hs16,16)
  GlassPointer                 -> TMouseCursorAnimation #2470  (ZoomCursorWhite.png；无 HotSpot 字段；cycle1.0)

mousecursors.ndfbin        : #0..#14 偶数（8 个 top）  CursorScroll*.png；hs(15,15)；cycle1.0；EXPR $/MouseCursors/CursorCameraScroll*
mousecursordefault.ndfbin  : TMouseCursorAnimation #0 → TLoadableActivateMouseCursor #2.MouseCursorAnimation
                              （EXPR $/M3D/Input/DefaultCursor_Interface / $/M3D/Input/ActivateMouse）
```

## 5. 运行时 / EXE / RTTI 证据（只读）

### 5.1 类、vtable、字段注册

- **类名** `TMouseCursorAnimation` 在 EXE 文件里：VA `0x196edb8`；类注册 `0x745943`（`push 0x196edb8`、size `0x68`、ctor `0x749120`）。ctor `0x749120` 写 vtable **`0x196ec54`**（10 槽：槽 0=删除析构 `0x743ae0`、槽 7=`0x747320`；其余多与基类 `TResourceDescriptorTextureAnimation` 的 vtable `0x196ec1c` 共用）。
- **字段注册函数 `0x74a0c0`**（5 次注册，与 NDF 5 字段对应）：

```text
push 0x60 ; name VA 0x196edd0 "AnimationCycleTime" ; call 0x544860   → Float32
push 0x54 ; name VA 0x196ede4 "TextureList"        ; call 0x73fc50   → ObjectReference
push 0x58 ; name VA 0x196edf0 "HotSpotX"           ; call 0x5447e0   → UInt32
push 0x5c ; name VA 0x196edfc "HotSpotY"           ; call 0x5447e0   → UInt32
push 0x64 ; name VA 0x196ee08 "IgnoreContent"      ; call 0x545460   → Bool
```

  C++ 字段偏移即 `0x60 / 0x54 / 0x58 / 0x5c / 0x64`；类大小 0x68。**与 NDF 的 5 个声明属性一一对应，无遗漏**。

### 5.2 vtable 槽 7 = 每帧时长（关键语义代码）

`TMouseCursorAnimation::vtable[7]` = **0x747320**，反汇编摘要：

```text
mov  ecx, [edi+0x54]          ; TextureList 目标 (TResourceDescriptorTextureAnimation)
call 0x556ff0                 ; 对目标做一次加载/准备
mov  eax, [edi+0x54]
movss xmm1, [edi+0x60]        ; AnimationCycleTime
mov  eax, [eax+0x28]          ; u32 = 帧数（FileNameList 条数）
movd xmm0,eax ; cvtdq2pd ; shr eax,0x1f ; addsd ... ; cvtpd2ps
divss xmm1, xmm0              ; AnimationCycleTime / frame_count
cvtps2pd xmm0,xmm1
movsd [edi+0x10], xmm0        ; 存 double（每帧秒数缓存）
ret 4
```

同 vtable 槽 10 = `0x748530` 的循环：`cmp dword ptr [esi+0x28], edi / jbe …`，条目在 `[esi+0x24] + i*8` —— 证明 `[Texture+0x28]` 是目标 TextureAnimation 的帧数。→ **AnimationCycleTime 是整段周期，不是每帧**；32 帧 3.2 → 0.1 秒/帧；1 帧 1.0 → 1.0 秒。单位“秒”是按命名与数值推断（代码没直接出现单位常量）。

### 5.3 RTTI / 相关类 / 加载名表

- `archive/shelved/reverse_engineering/re_rtti.txt`：L2651–2654 有 `TPropertyTraits<refptr<TMouseCursorAnimation>>` 等 4 条 property-traits；L2699 `TPropertyFastAndDumbReadWriteField<refptr<TMouseCursorAnimation>>`；L2911 `TMouseCursorAnimation`、L2913 `TResourceDescriptorTextureAnimation`；L13667+ / L13713 `TMouseCursorAnimationSoftware`；L11613 `TLoadableActivateMouseCursor`。
- `archive/shelved/docs/archive/handover/RE_FILEREAD_INVENTORY.md` L2459–2466：`0x743AE0` vfunc[0]、`0x714410` vfunc[2]、`0x747320` vfunc[7]、`0x714410` property traits。
- **`TLoadableActivateMouseCursor`**（EXE 的类，不在 everything.ndfbin 的 375 类里）：类名 VA 0x19efa00、类注册 0xf8a193（size 0x24、ctor 0xf8dab0）；本轮看到的字段注册是 `MouseCursorAnimation`（VA 0x19efa20、注册 0xf8f15b、偏移 +0xc、trait 0x714730；RTTI 有 TPropertyFastAndDumbReadWriteField<refptr<TMouseCursorAnimation>>）。在 `mousecursordefault.ndfbin` 中 `#2.MouseCursorAnimation → #0`（默认光标动画）。
- **EXE 的加载名表**里出现 `MouseCursorDefault.NdfBin`（VA 0x193dbac，xref 0x4f3ecb）与 `MouseCursors.NdfBin`（VA 0x193dbc8，xref 0x4f3efd）—— 说明这两个小 NDF 是引擎会读的 NDF 文件（同表还含很多其它名字，不能据此说专门按名找光标）。
- 探索性：Win32 `CreateIconIndirect` 有 3 个调用点（0x5a6dd4 / 0x5c676f / 0x5ffe5b），`SetCursor`、`LoadCursorA` 也有调用（`0x1921670`/`0x1921698`）；但本轮**没有**把这些调用与 TMouseCursorAnimation 的 HotSpot 字段建立直接引用关系，不能当证据（它们是别的 icon 生成路径也说不定）。
- EXE 是 `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）；用 `archive/shelved/tools_legacy/re_pe.py` + capstone 5.0.7 只读反汇编。

## 6. 社区 / 仓库检索（没有字段级资料）

- **WGRD-Mod-Toolkit** `Mod-SDK-Public/src/content/docs/parameters/visuals.md`（41 行，通读：材质/贴图/动画，无光标字段）、`weapons.md` L19（只有 `WeaponCursorType`=Command/UI classification）、`interface.md`（UI 坐标，无本类）；整个 Toolkit md 里 grep `cursor|Cursor|HotSpot` 只有 `WeaponCursorType` 和一句武器教程的 “targeting cursor”（非本类）。
- **rd_mod** `development/docs/DATA_MODEL.md` L161 只提 `TUIResourceTexture`/`WeaponCursorType`；`development/logs/...` 里有 `WeaponCursorType` 取值讨论（1=LAW…7=Howitzer），与 TMouseCursorAnimation 无关。没有本类字段级说明。
- **旧浅层档**：`docs/modules/03-visual.md` grep `MouseCursor|CursorAnimation|HotSpot|光标|准星` 0 命中；`docs/modules/00-overview.md` 只提 TUIResourceTexture。`docs/UNIT_SCHEMA.md` L406 有 `TMouseCursorAnimation | 10 | 5 | …`（L407 是 TResourceDescriptorTextureAnimation 10/2）。
- **旧审计**：`archive/shelved/bigmek_data/schema/class_schema_all.json` L8986 起是 TMouseCursorAnimation（5 props）；`component_audit.json` 有该类、`zh_labels.json` L1693 旧中文标签 `"TMouseCursorAnimation": "准星动画"`（偏窄，本档用“鼠标光标动画”）。
- **Web**（2026-12-21）：`"TMouseCursorAnimation" Wargame Red Dragon`、`"AnimationCycleTime" "HotSpotX" ndfbin`、`"HardwareMouseCursorAnimation" "TMouseCursorAnimation"`、`"Curseur_Blank_01.tga"`、`"mousecursors.ndfbin" Wargame` —— 无字段级命中。只有泛化结果：[PCGamingWiki Wargame: Red Dragon](https://www.pcgamingwiki.com/wiki/Wargame:_Red_Dragon)（仅输入设置）；[SixLabors AniFrameMetadata.HotspotX](https://docs.sixlabors.com/api/ImageSharp/SixLabors.ImageSharp.Formats.Ani.AniFrameMetadata.html)（别的库：HotspotX=距左的像素，可作“热点像素”的词义旁证，不是本游戏证据）；[Dazzler User Guide](https://manualzilla.com/doc/6859108/dazzler-user-guide?page=105)（别的软件的 AnimationCycleTime = 整段秒数，仅词义对照）。

## 7. 坑

1. **`TextureList` 不是 List**：单个 ObjectReference → `TResourceDescriptorTextureAnimation`，逐帧表在其 `FileNameList`。不要找 List<TResourceDescriptorTextureAnimation>。
2. **0 入边 ≠ 死资产**：9 个 0 入边对象也全部 top=True + 有唯一 `$/GFX/Everything/Curseur_*` 导出名；同类在别的 NDF 库有被直接引用的实例（components #2468 就是 32 帧 Pointeur，被 TUIStrategicOrderFeedbacksResources.ZoneAvailableForActionPointer 用）。是否按 EXPR 名消费这 9 个无直接证据——不要删、也不要假定无用。
3. **#113826 共享（入度 2）**：`#115047.BlankHardwareCursor` 和 `#115049.HardwareMouseCursorAnimation` 都引用它。改 HotSpot / TextureList / cycle / IgnoreContent 会同时影响两处；**先 clone** #113826（和它的纹理动画 #113827）。要隔离两处时分别把引用指向 clone。
4. **尺寸修正（会踩旧档的坑）**：旧 `TUICursorDefinition` 深档写的 Blank 128×128 / DXT5 / 6 mip 是直接按 vfs_index 的 offset 读（漏加 EDAT file_offset=49152）读错文件所致；**正确是 32×32 / A8R8G8B8_LIN / 1 mip**（用 EDAT read + md5 对 checksum 验证）。72 帧无 128×128。
5. **HotSpot 的坐标约定未知**：不是归一化/百分比；不能一律套“中心”（64×64 Atterissage 是 16,16）；X/Y 必须成对。要改前做 T-MCA-01。
6. **AnimationCycleTime 是整段周期**：EXE vfunc7 会除以 `[TextureList+0x28]` 帧数。换 32 帧目标而周期不改 → 快 32 倍。float32 的 3.2 显示成 3.200000047683716。单位秒是推断。
7. **IgnoreContent 只有 #113826=True**，其余 9 个没有该属性；缺省默认/含义未知；只在 everything.ndfbin 的类声明里有。
8. **4 个 NDF 库、4 个独立对象 id 空间**：everything 10（#113826..#113838 偶数、#115148/#115150/#115152）；components 15（#606..#626 偶数 + #2467..#2470）；mousecursors 8（#0..#14 偶数）；mousecursordefault 1（#0）。不要把 components #606 或 mousecursors #0 当成 everything 的 #606/#0。
9. **各库 schema 不同**：components / mousecursors 的类只声明 4 个字段（无 IgnoreContent）；mousecursordefault 的类只声明 2 个（连 HotSpotX/Y 都没有，其对象 #0 也只有 2 个属性）。不要拿 everything 的 5 字段硬套别库。
10. **不要和 `TMouseCursorAnimationSoftware` 混**：Software 是 TUIWeaponCursorDefinition 的 8 个软件武器光标，TextureList 是 List<TUIResourceTexture>（PNG、TacticalCursors）、有 AnimationDuration；本类是硬件光标，逐帧 .tga 经 TResourceDescriptorTextureAnimation。也不走 TUIResourceTexture。
11. **没 debug 名**；EXPR 名与文件名不一样（Oeil↔Reco、Pointer↔Pointeur、Interdit↔Interdit_l）。别按 stem 找。
12. **TOPO/EXPR 克隆**：`core/ndf_build.clone_object` 会加 TOPO，但不写 EXPR；只替换引用不需要新名字，新增按名导出资源还缺 EXPR 写入（现无工具、未测）。用 lead 的测试副本通道，不要改原版 everything.ndfbin。
13. **UsefulnessMask 全 4210688 (0x404000)**，与软件光标 TUIResourceTexture 的 TacticalCursors 同掩码；不知道改成别的会怎样，别随手改。
14. **文件路径**：`GameData:/Assets/2D/Curseur/<Name>.tga` 是 TableStringFile 的逻辑路径（正斜杠）；真实数据是 VFS 里的 `pc/texture/assets/2d/curseur/<name>.tgv`（小写）。写不存在的路径后果未测。
15. **TOPO 里 30,258 个对象**：10/10 top 不等于“被 NDF 引用”；top 的语义只是登记。不要用 top 来论证“一定被用”或“一定没用”。

## 8. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 状态 | 做什么 | 观察 / 预期 |
|---|---|---|---|
| **T-MCA-01** | not_run | 克隆 #113826→A、#113827→B；A.TextureList→B；克隆 #115049→D、D.HardwareMouseCursorAnimation→A；#115047.CursorList{0}→D。分三次 A.HotSpotX/Y=(0,0)/(10,10)/(31,31)，进战术战斗触发空白光标，把鼠标移到已知像素看命中点。 | 热点随设置移动 → 自左上像素坐标；无变化 → 被忽略/硬件空白总隐藏；布局错乱 → 越界有风险。与 T-UICURSOR-02 部分重叠。 |
| **T-MCA-02** | not_run | 克隆 components.ndfbin #2468（32 帧 Pointeur，3.2，被 #2441.ZoneAvailableForActionPointer 活引用）→ cycle 改 6.4 接回同字段；对照原版 3.2。在战略层悬停“可行动区域”看该指针动画，录屏数一周期用时。 | 6.4 ≈ 3.2 的两倍 → cycle=整段时长且在运行时生效；不变 → 该字段未必被读/另有速度。也可用 everything #113828 走 T-UICURSOR-01 的槽1。 |
| **T-MCA-03** | not_run | 克隆 #113826→A、#113829（32 帧 Pointeur 纹理）→B；A.TextureList→B，A.AnimationCycleTime 保 1.0；克隆 #115049 槽0→A。观察是否变成很短的 1.0/32 秒/帧动画；再把 A.cycle 改 3.2 对照（应≈0.1s/帧）。 | 32 帧都动且 3.2 时与默认 Pointeur 速度一致 → 帧数=FileNameList 条数、cycle 是整段；只显示首帧 → 还有别的静态/索引控制。 |
| **T-MCA-04** | not_run | 克隆 #113826→A，A.IgnoreContent=False；克隆 #115049→D、D.HardwareMouseCursorAnimation→A，CursorList{0}→D（#115047.BlankHardwareCursor 留原或也指 A）。触发空白硬件光标，比较点击/悬停是否被挡、是否看得见、事件穿透。 | True 时能穿过/无高亮、False 时被挡 → IgnoreContent 与命中/内容消费有关；两者无差 → 另有含义或此状态不走它。 |
| **T-MCA-05** | not_run | 9 个 0 入边动画的按名消费测试：把 #113828（Pointer，32 帧）的帧换成高辨识度颜色（先克隆全链；或仅改原件并留备份）。依次进主菜单/军械库/战略/对局，试悬停、框选、右键移动、攻击、侦察、禁止、着陆、补给、装载、合并等状态，录屏对照。同时查日志。 | 某操作出现新图 → 该动画被按 EXPR 名/内建表消费（建立映射）；全无变化 → 大概遗留；仍不能排除罕见状态。先做 T-MCA-06 验证按名机制。 |
| **T-MCA-06** | not_run | 复制 components.ndfbin，把 `$/UI/Components/MouseCursorAnimationDefault`（#606，CurseurDefault.png）的纹理改成鲜艳色块（保持 EXPR/top）；进任意 UI 移动鼠标看默认界面指针是否变色。可另改 #608 MouseCursorAnimationDefaultFull。 | 变 → UI 按 `$/UI/Components/MouseCursorAnimation*` 名取动画（则 everything 的 Curseur_* 9 个也可能按名取）；不变 → 这些 top/EXPR 可能不是实际 UI 路径。 |
| **T-MCA-07** | not_run | 改副本 mousecursordefault.ndfbin 的 #0 动画（CursorDefault.png）换图，看主菜单/界面默认鼠标是否变；另把 TLoadableActivateMouseCursor #2.MouseCursorAnimation 改指别的动画，看是否无光标/报错。 | 变 → 该库+TLoadableActivateMouseCursor 是默认接口光标入口；不变 → 默认来自 components 的 MouseCursorAnimationDefault 或别处。 |
| **T-MCA-08** | not_run | 把某 32×32 帧换成 64×64 同图（或反过来），HotSpotX/Y 不变，观察热点按原像素、按比例还是重新居中。可用 everything #113828 或 components 32×32 的图。 | 热点不变 → 原样像素；偏移随尺寸放大 → 归一化/缩放。用于定 HotSpotX/Y 的坐标惯例。 |
| **T-MCA-09** | not_run | 直接改 #113826 的 HotSpotX 1→20（不克隆），分别只把 CursorList{0} 或 BlankHardwareCursor 一处的目标换成克隆 A（A.HotSpotX=20），观察哪一处变。 | 原位改同时影响两处 → 共享；只换一处造成两种不同空白光标 → clone 可隔离。若只影响一处 → 另一处走缓存/不是同对象。 |

> 未执行、未启动游戏；JSON 的 `tests[].result` 均为“未执行 + 预期判读”。

## 9. 未知项（open questions）

1. **`AnimationCycleTime` 的单位与运行时读取**：EXE vfunc7 确实做 周期÷帧数 存 [this+0x10]，但谁读该 double、单位是否秒、是否随游戏速度/回放/UI 缩放变化，未实机确认。
2. **HotSpot 的原点/单位/朝向/越界**：左/上？0 起还是 1 起？是否随 UI/分辨率缩放？越界会怎样？仅由 32/64 图的数值范围和命名推断为像素坐标。
3. **IgnoreContent 的含义和缺省值**：仅 #113826=True；是空白光标忽略底层内容/点击穿透，还是忽略 alpha 命中测试，或别的？未追到读取点；为何只有 Blank 有，为什么其它 NDF 库没有该字段。
4. **9 个 0 入边动画的去留**：都有 TOPO + `$/GFX/Everything/Curseur_*` 导出名，但 NDF 0 引用，EXE 字符串也没有这些导出名。是否有按名/按 id 的硬编码表、Lua 或 UI 场景定义用到它们？对应哪个界面状态？
5. **为什么有 4 套 NDF 数据**：everything 的 10 个 Curseur_* 与 components 的 15 个 MouseCursorAnimation* / mousecursors 的 8 个 CursorCameraScroll* / mousecursordefault 的 1 个默认，哪个在哪个界面/版本生效？旧 Curseur_* 是否被 components 的新名替代或只是重名残留？
6. **TLoadableActivateMouseCursor 的运行时**：不在 375 类里；它只有 MouseCursorAnimation 一个字段，是默认光标激活入口吗？mousecursors 8 个 CameraScroll 与 components 4 个指针是否也有同类 wrapper，还是另有消费者？
7. **components 的 11 个 top/EXPR 对象 + everything 的 9 个 0 入边对象**到底由谁按名取用？`TUIStrategicOrderFeedbacksResources` 的 4 个字段只能解释 components 的 4 个（2467–2470），其余 top 对象没有字段入口。
8. **UsefulnessMask=4210688 的作用**：全部目标同值（与 TacticalCursors 同掩码）；加载器是否按它过滤？改其它位会怎样？
9. **帧计数的来源**：TResourceDescriptorTextureAnimation 的 [obj+0x28]（vfunc7/10 用的）与 NDF `FileNameList` 长度在本轮完全吻合（1/32），但未直接验证运行时赋值；其它 NDF 库 schema 只有 4 个字段，是否预计算缓存不同？
10. **旧档 128×128 的冲突**：旧 TUICursorDefinition 深档按 vfs_index 原始 offset 读出 128×128/DXT5/6mip；本轮按 EDAT file_offset+offset 读、md5 与 checksum 对得上得 32×32/A8R8G8B8_LIN/mip1。推测旧档读错文件。请 lead 确认并回改；若确有另一份 128×128 blank 资源请记录来源。
11. **新增按名导出**：clone_object 自动加 TOPO 不写 EXPR；新增一个按名的 TMouseCursorAnimation（$/GFX/Everything/…、$/UI/Components/…、$/MouseCursors/…、$/M3D/Input/…）需要什么 EXPR 节点、引擎按什么路径查找，未测。

## 10. 来源 / 复现

- 规格：`docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → TMouseCursorAnimation（objects 10；5 props；fill 1/1/1/1/0.1；samples 1.0 / 3.200000047683716 / 1 / 2 / 32 / True / -> TResourceDescriptorTextureAnimation）；TResourceDescriptorTextureAnimation / TUICursorDefinition / TUIWeaponCursorDefinition / TMouseCursorAnimationSoftware 条目。
- 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR）；`data/reports/vfs_index.json`；`data/reports/schema_classes.json`；`docs/UNIT_SCHEMA.md` L406–407、L395、L415–416。
- 已有深档：`docs/modules/deep/TUICursorDefinition.md/.json`（初表 #113826→#113827、两处入边、10 个 id/帧数/热点/cycle；其 TGV 128×128 数字见 §2.6 修正）；`TUIResourceTexture.md`（TacticalCursors 掩码 4210688 / 软件光标链边界）；`TTextStyle.md`（#115047 的 6 个 TextStyle / 6 个 CursorColor）。
- EXE / RTTI：`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785…ecde`）只读 capstone：类名 0x196edb8、字段名 0x196edd0/0x196ede4/0x196edf0/0x196edfc/0x196ee08；类注册 0x745943、字段注册 0x74a0c0、ctor 0x749120、vtable 0x196ec54、vfunc7 0x747320、vfunc10 0x748530、TLoadableActivateMouseCursor 注册 0xf8a193 与字段 0xf8f15b。RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L2651–2654/L2699/L2911/L2913/L11613；`archive/shelved/docs/archive/handover/RE_FILEREAD_INVENTORY.md` L2459–2466；`archive/shelved/reverse_engineering/re_xrefs.pkl`。
- 安装目录只读：`D:/Program Files/Epic Games/WargameRedDragon/Data/WarGame/PC` 的 `48574/ZZ_2.dat`（TGV 头 72 帧；用 `core/edat.py` 的 `EdatContainer.read`：绝对位置=file_offset(49152)+表内 offset，读出的 md5 与字典 checksum 对上）；`130278~131544/NDF_Win.dat` 的 `pc/ndf/patchable/ui/components.ndfbin`（15 实例）、`pc/ndf/patchable/mousecursors.ndfbin`（8）、`pc/ndf/nonpatchable/system3d/mousecursordefault.ndfbin`（1）。全 VFS 12,093 个 .ndfbin 扫描只有 4 个文件含本类相关字符串。
- 文档/社区：`docs/modules/00-overview.md` §1–§3；`docs/modules/03-visual.md`（grep 无命中）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4/§6；`docs/NDF_FORMAT.md` §3/§5；`archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md`（41 行无光标字段）、`weapons.md` L19（WeaponCursorType）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L161；`archive/shelved/bigmek_data/schema/class_schema_all.json` L8986 起、`component_audit.json`、`archive/shelved/projects/editor/zh_labels.json` L1693。
- Web（2026-12-21）：上述 5 个搜索词无字段级结果；引用见 §6。
- 复现命令（只读）：`python core/ndf_explore.py props TMouseCursorAnimation`；`python core/ndf_explore.py class-objs TMouseCursorAnimation`；`python core/ndf_explore.py object 115049 --depth 2`；`python core/ndf_explore.py object 115047 --depth 1`；`python core/ndf_explore.py refs TUICursorDefinition`。本轮统计/EXE 脚本在 `%TEMP%`（`mc_*.py`，只读，未入库）。
