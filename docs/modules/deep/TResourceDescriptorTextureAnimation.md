# TResourceDescriptorTextureAnimation · 资源描述符贴图动画（光标帧动画资源）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-texanimation` · 状态 **needs_test** · 置信度 **确定**（类结构/10 个实例/2 个声明属性/值/入边/可达性/72 个 TGV 头/EXE RTTI 均为只读重算；运行时帧序、mask 位义、其余 9 个宿主的用途未实测）
>
> 机器可读版：[`data/modules/deep/TResourceDescriptorTextureAnimation.json`](../../../data/modules/deep/TResourceDescriptorTextureAnimation.json)。数据源：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象，只读解析）+ `data/reports/schema_reference.json` + `data/reports/vfs_index.json` + `data/orig/WarGame3.exe.orig`（只读字符串/RTTI/xref）+ 安装目录 `...\PC\48574\ZZ_2.dat` 的 72 个 TGV 头只读探测。**未启动游戏、未改 NDF、未改游戏文件。**

## 0. 一句话

**10 个硬件鼠标光标帧图片列表的叶子资源**：每个只有 `FileNameList`（按序的 `.tga` 逻辑路径列表，元素是 `TableStringFile` 字符串）和 `UsefulnessMask`（10/10 全 = **4210688** = `0x404000`）两个声明属性；`AnimationCycleTime`、`HotSpotX`、`HotSpotY`、`IgnoreContent` 都不在本类，而在宿主 `TMouseCursorAnimation` 上。10 个对象一一被 `TMouseCursorAnimation.TextureList` 引用（入边共 10、每个入度 1、不共享）；只有 `#113827`（Blank）沿 NDF 对象引用可达。72/72 个 TGV 存在，真实头为 32×32 / 64×64 的 `A8R8G8B8_LIN`、1 mip（旧档的 128×128 DXT5 6 mip 是读错 offset，见 §2.6）。

## 1. 在对象图里的位置

```text
TWorldInterface #115030  (0 入边；TOPO 根)
 ├─ SelectionFeedbackManager  → TCurrentSelectionFeedbackManager #115034
 └─ ProductionFeedbackManager → TCurrentProductionFeedbackManager #115035
        │ TacticalFeedbackResource（两个 manager 都指向同一对象）
        ▼
TUIWargame2TacticalShootingFeedbacksResource #115040
        │ CursorResource
        ▼
TUITacticalShootingCursorResource #115047
 ├─ BlankHardwareCursor  → TMouseCursorAnimation #113826      ← 入度 2（与下面槽 0 共用）
 ├─ CursorList{0}        → TUICursorDefinition #115049
 │       └─ HardwareMouseCursorAnimation → TMouseCursorAnimation #113826
 │               ├─ TextureList → TResourceDescriptorTextureAnimation #113827
 │               │        ├─ FileNameList = ["GameData:/Assets/2D/Curseur/Curseur_Blank_01.tga"]
 │               │        └─ UsefulnessMask = 4210688 (0x404000)
 │               ├─ AnimationCycleTime = 1.0
 │               ├─ HotSpotX = 1, HotSpotY = 1
 │               └─ IgnoreContent = True
 └─ CursorList{1..11}    → TUICursorDefinition #115050..#115060（HardwareMouseCursorAnimation = TRAN 值，不是对象）
```

同类的其余 9 组“宿主 → 本类”对子各自孤立（宿主 NDF 入度均为 0）：

```text
#113828 → #113829   Pointeur   32 帧      #113830 → #113831   Select     32 帧
#113832 → #113833   capture     1 帧      #113834 → #113835   Reco        1 帧
#113836 → #113837   Interdit    1 帧      #113838 → #113839   Atterissage 1 帧
#115148 → #115149   supply      1 帧      #115150 → #115151   load        1 帧
#115152 → #115153   merge       1 帧
```

- **引用谁**：**没有 ObjectReference 出边**（0 条）；`FileNameList` 是 `List<TableStringFile>` 字符串，`UsefulnessMask` 是 `UInt32`；没有 TRAN 引用。唯一的“下游”是 72 个逻辑 TGV 文件（非 NDF 对象）。
- **被谁引用**：全库入边恰 **10** 条，**全部**来自 `TMouseCursorAnimation.TextureList`；每个本类对象入度 1，无共享、无第二来源。
- **是否在单位链**：不在。`T-34_85M #19914` 的前向闭包 295 个对象与本类 10 个对象（以及 26 对象反向闭包）交集均为 0。
- **不是 TUIResourceTexture**：硬件光标走本类 `FileNameList` 的字符串；在光标语境里，`TUIResourceTexture` 只出现在**软件武器光标**链（`TUIWeaponCursorDefinition → TMouseCursorAnimationSoftware.TextureList → TUIResourceTexture`）。两者只共享 mask 数值 `0x404000`。

## 2. 全库数据画像

### 2.1 声明属性（正好 2 个）

| 属性 | prop_id | NDF 值类型 | 填充 | 值分布 |
|---|---:|---|---:|---|
| `UsefulnessMask` | 1523 | `UInt32` | 10 / 10（100%） | **4210688**（`0x404000`）×10，唯一值 |
| `FileNameList` | 1524 | `List`（元素 `0x1C TableStringFile`） | 10 / 10（100%） | 8 个 `List[1]` + 2 个 `List[32]`；共 72 个元素 |

- 10 个对象都**恰好只有这两个属性**；没有第三属性、没有 `ClassNameForDebug`、没有 `_ShortDatabaseName`。没有空列表、没有 0 mask。
- 与 `data/reports/schema_reference.json`（`objects: 10`，两属性均 `used: 10`）及 `data/schema/unit_schema/class_schema_all.json`（`objects: 10, property_count: 2`）一致。
- 这两个字段都是 **C++ 基类给的继承字段**（EXE RTTI 已证，§6）：`FileNameList` ← `TResourceDescriptorFileList`，`UsefulnessMask` ← `TResourceDescriptorWithUsefulnessMask`。本类自身没有第三个注册字段。

### 2.2 10 个实例总表

“名字”列只是按文件名给的人读标签（不是类内字段）。TGV 头全部来自 `core/game_data.py::GameData().read_path` 的只读实测。

| 本类 id | 宿主 `TMouseCursorAnimation` | 名字（供人认图） | 帧数 | `FileNameList`（基名） | TGV | 宿主 NDF 入度 |
|---:|---:|---|---:|---|---|---:|
| **113827** | 113826 | Blank | 1 | `Curseur_Blank_01.tga` | 32×32，104 B | **2**（#115047.BlankHardwareCursor + #115049） |
| 113829 | 113828 | Pointeur | 32 | `Pointeur0001.tga` … `Pointeur0032.tga` | 32×32，34,928 B 合计 | 0 |
| 113831 | 113830 | Select | 32 | `Select0001.tga` … `Select0032.tga` | 32×32，35,052 B 合计 | 0 |
| 113833 | 113832 | capture | 1 | `curseur_capture.tga` | 64×64，2,316 B | 0 |
| 113835 | 113834 | Reco | 1 | `Curseur_Reco.tga` | 32×32，1,188 B | 0 |
| 113837 | 113836 | Interdit | 1 | `Curseur_Interdit_l.tga` | 32×32，1,000 B | 0 |
| 113839 | 113838 | Atterissage | 1 | `Curseur_Atterissage.tga` | 64×64，4,284 B | 0 |
| 115149 | 115148 | supply | 1 | `curseur_supply.tga` | 64×64，2,316 B | 0 |
| 115151 | 115150 | load | 1 | `curseur_load.tga` | 64×64，2,316 B | 0 |
| 115153 | 115152 | merge | 1 | `curseur_merge.tga` | 64×64，2,316 B | 0 |

- 所有路径都带 `GameData:/Assets/2D/Curseur/` 前缀，拼写与大小写照原值；`Curseur_Interdit_l.tga` 末尾是**小写 L**。
- 10 个 id 与宿主 id 一一相差 1（宿主 id = 本类 id − 1）；这是本构建的对象编号顺序，不是字段。
- 完整 72 条 FileNameList 已写入 JSON 的 `instances[].FileNameList`。

### 2.3 `FileNameList` 的值分布

- 元素总数 **72**；72 条路径**互不重复**；全库其它对象/任何属性里**没有**任何一条再次出现（全字符串值扫描，0 个非本类使用者）。
- 长度分布：`List[1]` × **8**（#113827、#113833、#113835、#113837、#113839、#115149、#115151、#115153）；`List[32]` × **2**（#113829、#113831）。无空、无重复元素、无其它长度。
- 单帧：8 个（Blank、capture、Reco、Interdit、Atterissage、supply、load、merge）；成组命名动画：Pointeur 与 Select 各 32 帧、编号 0001→0032。这支持“列表按顺序是帧序列”，但**没有运行时证据**（见 §9 T-TEXANIM-01/-04）。
- 所有值都以 `.tga` 结尾——虽然 PC 包内真实资源是 `.tgv`。`.tga` 是 NDF 的逻辑资源名，不能按包内文件名去改 NDF。

### 2.4 `UsefulnessMask` 的值分布

- 10/10 全 = **4210688** = `0x404000` = bit14（16384）+ bit22（4194304）。
- **全库只有 21 个对象使用 `0x404000`**，恰好两类：本类 10 个 + `TUIResourceTexture` 11 个（`#115081–#115088`、`#115137–#115139`，全在 `GameData:/Assets/2D/Interface/Common/TacticalCursors/`；软件武器光标图：UnguidedMissile / GroundMissile / AirMissile / Canon / FastCanon / MG / artillery / SuppressFire / Forbidden / SelectionPointer / SquarePointer；其中 #115081–#115088 共 8 个被 TMouseCursorAnimationSoftware.TextureList 引用，3 个 #115137–#115139 的 NDF 入度为 0）。这两类分别是硬件光标与软件武器光标，说明 `0x404000` 很可能是“光标 UI”家族码。
- **不是 LOD / 质量 / 权重**。同名字段跨 `TResourceMultiMaterialMesh`、`TUIResourceTexture`、`TResourceTexture`、`TGfxDescriptorAnimation` 等类；各资源类用自己的一组值。本类不要置 0，也不要搬 mesh 的 `262146` / `81920`。
- 数值位名无官方/社区说明；改值后果未测（T-TEXANIM-02）。

### 2.5 入边 / 出边 / 共享 / 祖先闭包

| 项目 | 结果 |
|---|---|
| 入边总数 | **10**（全为 `ObjectReference`），全部来自 `TMouseCursorAnimation.TextureList` |
| 指向本类的类/字段 | 仅 `TMouseCursorAnimation.TextureList` 1 类 1 字段 |
| 每对象入度 | 10 个全部恰好 **1** |
| 本类对象被共享？ | **否**（10 个对象互不相同、各被 1 个宿主引用） |
| 本类出边 | **0**（无 ObjectReference；无 TRAN） |
| 宿主的入边 | 仅 `#113826` 有 **2** 条（`#115047.BlankHardwareCursor`、`#115049.HardwareMouseCursorAnimation`）；其余 9 个宿主为 **0** |
| 反向闭包（26） | 10 本类 + 10 宿主 + `#115047` + `#115049` + `#115040` + `#115034` + `#115035` + `#115030` |
| 根 | `#115030 TWorldInterface`（0 入边；TOPO 标 top；全库唯一） |
| T-34 可达性 | **不可达**（`#19914` 闭包 295 个对象 ∩ 本类/反向闭包 = 0） |
| 其它引用者 | 无（对象、字符串、TRAN 三种值层面都扫过） |

完整入边映射：

```text
TMouseCursorAnimation #113826.TextureList → #113827  (Blank)
TMouseCursorAnimation #113828.TextureList → #113829  (Pointeur)
TMouseCursorAnimation #113830.TextureList → #113831  (Select)
TMouseCursorAnimation #113832.TextureList → #113833  (capture)
TMouseCursorAnimation #113834.TextureList → #113835  (Reco)
TMouseCursorAnimation #113836.TextureList → #113837  (Interdit)
TMouseCursorAnimation #113838.TextureList → #113839  (Atterissage)
TMouseCursorAnimation #115148.TextureList → #115149  (supply)
TMouseCursorAnimation #115150.TextureList → #115151  (load)
TMouseCursorAnimation #115152.TextureList → #115153  (merge)
```

只有 `#113826` 继续向上连着 2 个字段（两个都指同一个对象）：

```text
#115047.BlankHardwareCursor            → #113826
#115049.HardwareMouseCursorAnimation   → #113826   (#115049 = #115047.CursorList{0})
#115049.HardwareMouseCursorAnimation → #113826 与 #113827 的链只属于槽 0
```

> 其余 9 个宿主在 NDF 中入度 0：它们的存在不代表能从 `CursorList` 或其他对象图走到。可能由引擎内建名表/旧数据使用，也可能只是遗留（见 §10）。

### 2.6 TGV 头实测与旧档更正（重要）

用 `core/game_data.py::GameData().read_path`（内部 `edat.EdatContainer.read`，会加 `file_offset`）逐个读取 72 个小写 TGV 路径，结果：

| TGV 头字段 | 值 |
|---|---|
| version | 2 |
| is_compressed | 1（每个 mip 是 ZIPO + zlib 记录） |
| width / height / image | 32×32 或 64×64（image 与 width/height 相等） |
| mip_count | 1 |
| pixel_format | `A8R8G8B8_LIN` |
| 位置 | 全部 72 个在 `48574\ZZ_2.dat`；合计 **85,820 B** |

- 67 帧是 32×32（#113827、#113829、#113831、#113835、#113837）；5 帧是 64×64（#113833、#113839、#115149、#115151、#115153）。
- 72 个 TGV 共 **69 个不同 MD5**。唯一重复组：`curseur_capture.tga`（#113833）、`curseur_supply.tga`（#115149）、`curseur_load.tga`（#115151）、`curseur_merge.tga`（#115153）——4 个**不同路径/独立文件条目**，内容字节完全相同（各 64×64、2,316 B，MD5 `c1064d2c77187bf5d4899ee62aff1eaa`）。改一个包内文件不会自动改其余 3 个。
- 其余每个对象的 TGV 合计字节：113827 **104**；113829 **34,928**；113831 **35,052**；113833 **2,316**；113835 **1,188**；113837 **1,000**；113839 **4,284**；115149/115151/115153 各 **2,316**。

#### 旧档的 128×128 DXT5 6 mip 是 offset 读错了

`TUICursorDefinition.md` L188 / L254–256 / L304 / L320 写 `#113827` 的 TGV 是 `128×128、DXT5、6 mip`，并写“offset 57344”。这是把 `data/reports/vfs_index.json` 的 **edat 容器内相对偏移**当成了 `.dat` 的文件绝对偏移：`48574\ZZ_2.dat` 的 `edat.header.file_offset = 49152`，真实绝对位置是 `49152 + 57344 = 106496`。直接读 raw 57344 读到的是容器 offset 8192 的 `pc\texture\assets\2d\area\noise.tgv`（`128×128 / DXT5 / 6 mip`，正好是旧档记录的那个头）。

实际 `#113827`（raw 106496）的头：

```text
02 00 00 00  01 00 00 00  20 00 00 00  20 00 00 00
20 00 00 00  20 00 00 00  01 00  0c 00  "A8R8G8B8_LIN"
→ version=2, is_compressed=1, 32×32, image 32×32, mip_count=1, pixel_format=A8R8G8B8_LIN（104 B）
```

因此本档按真实 `edat.read` 结果记：**#113827 = 32×32 A8R8G8B8_LIN 1 mip 104 B**。所有 72 帧都按同一方式重读，结论见上表。

#### `_stereo` 伴生文件

72 条本类 TGV 每条都有一个同名 `_stereo.tgv` 伴生（72/72 存在，头部尺寸/格式/mip 与本尊相同；例如 `curseur_blank_01_stereo.tgv` 也是 32×32、104 B）。**没有任何 NDF 字段引用它们**；EXE 的 `_Stereo` 串也没有在本类构造/字段注册路径里（§6）。它们可能由立体显示开关使用，但未证。

> 另：`pc\texture\assets\2d\cursors\` 下还有 21 组（42 个含 stereo）`cursordefault` / `curseurdefault` / `scroll*` / `ordercursor*` / `pointer*` / `zoomcursorwhite` TGV；它们不被本类 `FileNameList` 也不被 `TUIResourceTexture` 引用，别和本类的 `2d\curseur\` 目录混淆。

## 3. 两个声明属性逐条

### 3.1 `FileNameList`（List<TableStringFile>；prop_id 1524；10/10）

**含义（数据+命名）**：按序排列的帧文件逻辑路径列表。元素不是对象引用，而是 `TableStringFile`（0x1C）字符串——全库其它任何对象的任何属性都没有使用这 72 条路径，并且全库也没有任何 `TResourceTexture`/`TUIResourceTexture` 的 `FileName` 等于它们。`FileNameList` 这个名字和 `List<TableStringFile>` 形态来自 C++ 基类 `TResourceDescriptorFileList`（RTTI）。

**典型值**：
- 8 个 `List[1]`：`Curseur_Blank_01.tga`、`curseur_capture.tga`、`Curseur_Reco.tga`、`Curseur_Interdit_l.tga`、`Curseur_Atterissage.tga`、`curseur_supply.tga`、`curseur_load.tga`、`curseur_merge.tga`。
- 2 个 `List[32]`：`Pointeur0001.tga`…`Pointeur0032.tga`、`Select0001.tga`…`Select0032.tga`。
- 共 72 条，全部 `GameData:/Assets/2D/Curseur/` 前缀，全互异。

**为什么像帧序列**：连续编号 0001→0032 的 32 帧列表配 `TMouseCursorAnimation.AnimationCycleTime=3.2`（其余单帧列表对应 1.0）；其它 8 个是单帧。这是强推断，不是 schema 的语义说明。若 `AnimationCycleTime` 是整段总时长，则 3.2 s / 32 ≈ 0.1 s/帧；未实测（T-TEXANIM-01 / -04）。

**怎么改**：
1. 先 clone，不要原地改（尤其 #113827 对应的宿主 #113826 是共享的）。
2. 每个元素写完整字符串 `GameData:/Assets/2D/Curseur/<原名>.tga`；不要写 `@id`，不要指向 TUIResourceTexture，不要把 `.tga` 改成 `.tgv`（除非按 T-TEXANIM-03 验证过解析规则）。
3. 保持 NDF 字符串的原大小写（`Curseur_Interdit_l.tga` 末尾是小写 L）；文件系统查找按小写 TGV，原大小写关系见 §2.6。
4. 改顺序/长度/换 64×64 图要与宿主 `AnimationCycleTime`、`HotSpotX/Y` 一起考虑；schema 不校验配对，改完只能靠实验确认。
5. 实际图像必须存在：把 TGV 放进/替换到贴图包（当前全在 `48574\ZZ_2.dat`）；只改 NDF 字符串不会生成图。

### 3.2 `UsefulnessMask`（UInt32；prop_id 1523；10/10）

**含义**：引擎级“资源用途”位掩码，来自 C++ 基类 `TResourceDescriptorWithUsefulnessMask`。官方/社区没有位名文件；同名字段用于 3D mesh、UI 贴图、gfx 动画描述符等，不同资源类各自使用一组值。**不是 LOD、不是质量/权重**。

**典型值**：本类 10/10 全 `4210688` = `0x404000`（bit14 + bit22），无其它值。全库只有 21 个对象用这个值：本类 10 个 + TUIResourceTexture 的 11 个 TacticalCursors（软件武器光标图）。因此它可能是“光标 UI 家族”的加载/预载/分类码，但位名和精确行为无文档、未实测。

**怎么改**：按供体原样抄 `4210688`；不要置 0，不要与 `TResourceMultiMaterialMesh` 的 262146/81920 混。需要实验时用克隆体改 `0 / 81920 / 131073` 三组（T-TEXANIM-02），不要写进正式数据。

### 3.3 不在本类、但容易看错的 5 个宿主字段（`TMouseCursorAnimation`）

本类对象页只显示 2 个属性；要换图/调时长/调热点，去宿主对象看这 5 个字段：

| 宿主字段 | NDF 类型 | 填充 | 实际值分布 | 说明 |
|---|---|---|---:|---|
| `AnimationCycleTime` | Float32 | 10/10 | `1.0` ×8；`3.200000047683716` ×2（#113828、#113830） | 名字像“动画周期时间”；按 32 帧配 3.2 推断是总周期秒数→0.1 s/帧，未实测（§9 T-TEXANIM-04） |
| `TextureList` | ObjectReference | 10/10 | 全部各指 1 个不同本类对象（§2.5 表） | 虽是“List”名，本字段是**单个 ObjectReference**，不是 List；本类对象入度 1 |
| `HotSpotX` | UInt32 | 10/10 | 1（#113826）、2（#113828/#113830）、16（#113834/#113836/#113838）、32（#113832/#115148/#115150/#115152） | 热点 X。像像素坐标、随 32/64 尺寸变化，未实测 |
| `HotSpotY` | UInt32 | 10/10 | 同 HotSpotX 的分布 | 热点 Y |
| `IgnoreContent` | Bool | 1/10 | 仅 `#113826=True`；其余 9 个**没有这个属性** | 语义未知；不是本类字段 |

## 4. 宿主 `TMouseCursorAnimation` 全表与可达性

全库 10 个 `TMouseCursorAnimation`（5 个声明属性）。宿主 id = 本类 id − 1：

| 宿主 id | 本类 id | 帧数 | AnimationCycleTime | HotSpot X,Y | IgnoreContent | 宿主 NDF 入边 |
|---:|---:|---:|---:|---|---|---|
| **113826** | 113827 | 1 | 1.0 | 1, 1 | True | **2**：`#115047.BlankHardwareCursor`、`#115049.HardwareMouseCursorAnimation` |
| 113828 | 113829 | 32 | 3.2 | 2, 2 | — | 0 |
| 113830 | 113831 | 32 | 3.2 | 2, 2 | — | 0 |
| 113832 | 113833 | 1 | 1.0 | 32, 32 | — | 0 |
| 113834 | 113835 | 1 | 1.0 | 16, 16 | — | 0 |
| 113836 | 113837 | 1 | 1.0 | 16, 16 | — | 0 |
| 113838 | 113839 | 1 | 1.0 | 16, 16 | — | 0 |
| 115148 | 115149 | 1 | 1.0 | 32, 32 | — | 0 |
| 115150 | 115151 | 1 | 1.0 | 32, 32 | — | 0 |
| 115152 | 115153 | 1 | 1.0 | 32, 32 | — | 0 |

- “—”=该字段不存在（不是 False）；只有 #113826 有 `IgnoreContent=True`。
- 10 个宿主的 `TextureList` 都各指 1 个本类对象；只有 #113826 的宿主入度 2，其余 9 个入度 0。
- TUITacticalShootingCursorResource #115047 的 `CursorList` 键 0–11 → `TUICursorDefinition #115049..#115060`：只有键 0 的 `HardwareMouseCursorAnimation` 是 ObjectReference→#113826，键 1–11 是 TRAN[283..291]（旧 `TUICursorDefinition` 深档已列）。`#115047.CursorList{0}` 与 `#115047.BlankHardwareCursor` 共同让 #113826 成为唯一可达宿主。
- `AnimationCycleTime` 存的是 Float32，因此 3.2 在数据里是 3.200000047683716；这是单精度显示问题。

## 5. 典型样本 #113827（Blank）

```text
TResourceDescriptorTextureAnimation #113827   (2 properties)
  UsefulnessMask   UInt32              4210688  (0x404000)
  FileNameList     List<TableStringFile>  [1 item]
    [0] "GameData:/Assets/2D/Curseur/Curseur_Blank_01.tga"

TMouseCursorAnimation #113826   (5 properties)
  AnimationCycleTime  Float32  1.0
  TextureList         ObjectReference  -> TResourceDescriptorTextureAnimation #113827
  HotSpotX            UInt32   1
  HotSpotY            UInt32   1
  IgnoreContent       Bool     True

#115047.BlankHardwareCursor            -> #113826   (TUITacticalShootingCursorResource)
#115049.HardwareMouseCursorAnimation   -> #113826   (#115049 = CursorList{0})
```

- `#113827` 入度 **1**（仅 #113826.TextureList）；宿主 #113826 入度 **2**（上两行）。所以**要改 Blank，必须 clone #113826 + #113827**，不能只改 leaf；只改 leaf 也会同时影响两个入口。
- 实际资源：`pc\texture\assets\2d\curseur\curseur_blank_01.tgv`，在 `48574\ZZ_2.dat`（容器 offset 57344，raw 106496），TGV v2 / compressed / **32×32** / image 32×32 / **mip_count=1** / **A8R8G8B8_LIN** / **104 B**。伴生 `curseur_blank_01_stereo.tgv` 也存在（同尺寸 104 B）。
- 这是“空白硬件光标”：文件名/宿主名 Blank 且只有 1 帧、HotSpot (1,1)、IgnoreContent=True。它是否完全不显示由运行时决定（未测）；不要拿它当“看不清所以图没加载”的证据。

## 6. EXE / RTTI 证据（只读）

原文件：`data/orig/WarGame3.exe.orig`，30,103,040 B。下面“VA”均由 PE section 映射（imagebase 0x400000），可用 `archive/shelved/tools_legacy/re_pe.py` 复算。

### 6.1 字符串块：本类与字段名的真实归属

- `.rdata` 文件偏移 `0x156E18C` = `TResourceDescriptorTextureAnimation`（VA `0x196ED8C`），紧接 `0x156E1B0` `_Stereo`、`0x156E1B8` `TMouseCursorAnimation`、以及 `0x156E1D0/0x156E1E4/0x156E1F0/0x156E1FC/0x156E208` 的 `AnimationCycleTime` / `TextureList` / `HotSpotX` / `HotSpotY` / `IgnoreContent`。**后半是宿主的字段名块，不是本类的字段。**
- 基类/字段块在 `0x1562A2C` 起：`TResourceDomain`、`TResourceDescriptor`、`TResourceDescriptorWithUsefulnessMask`→`UsefulnessMask`（0x1562A58→0x1562A80）、`TResourceDescriptorOneFile`、`TResourceDescriptorFileList`→`FileNameList`（0x1562ADC→0x1562AF8）、`TResourceDescriptorFileMap`→`FileNameMap`。没有第三个本类字段。

### 6.2 字段注册与类注册（xref）

- `UsefulnessMask`（VA 0x1963680）的 push 立即数在 VA **0x6A209C**（函数 0x6A2090，对 `[0x2021298]` = `TResourceDescriptorWithUsefulnessMask` 的类描述符注册 0x10 字节 property）。
- `FileNameList`（VA 0x19636F8）的 push 立即数在 VA **0x6A200C**（函数 0x6A2000，对 `[0x20212A0]` = `TResourceDescriptorFileList` 注册 0x1C 字节 property）。
- 本类类名 push 立即数在 VA **0x7459F4**（函数 0x745990）：用 0x54F140 创建类元数据，实参含 `[0x20212A0]`（TResourceDescriptorFileList 描述符）、构造回调 **0x749210**、类名指针 0x196ED8C、大小 **0x3C**、1；结果存 `[0x2023980]`。基类 TResourceDescriptorFileList 注册于 0x6A1480，大小 0x2C。
- 构造器 **0x749210**：申请 0x3C 字节，调 0x6A0A00 做基类构造，设 vtable **0x196EC1C**，清零 `+0x2C/+0x34/+0x38`；其前一 dword（0x196EC18）是 COL 0x1B42B9C，vptr 起 13 个方法槽（0x743BC0, 0x5690B0, 0x73F7E0, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x6A19B0, 0x55D5D0, 0x563B90, 0x748530, 0x74A930, 0x6A1270）。未逐一做方法语义标注。

### 6.3 RTTI 继承链

`archive/shelved/reverse_engineering/re_rtti.txt` L2850–2853、L2913、L2916；TypeDescriptor 名字 VA **0x1E31988**（TD 结构 0x1E31980），CompleteObjectLocator **0x1B42B9C**，ClassHierarchyDescriptor 0x1B42BB0，BaseClassArray 0x1B42BC0 共 10 项：

```text
TResourceDescriptorTextureAnimation (numContainedBases=9)
  → TResourceDescriptorFileList (8)          ← FileNameList
  → TResourceDescriptorWithUsefulnessMask (7) ← UsefulnessMask
  → TResourceDescriptor (6)
  → TBaseClass / TAbstractBaseClass / TWeakAndRefCountableWithVirtualDestructor /
    TWeakAndRefCountable / TSafeCountable / TClassWithVirtualDestructor
```

这证明 `FileNameList` / `UsefulnessMask` 是继承字段，本类没有注册自己的第三个 property。NDF 的 375 个类里没有任何 `TResourceDescriptorFileList` 或 `TResourceDescriptorWithUsefulnessMask` 的对象（只有本类 class_id 267 带 ResourceDescriptor 名）。

### 6.4 `_Stereo` 与未序列化的 0x10 字节

- `_Stereo` 串 VA **0x196EDB0**，xref 只有 push 立即数 **0x74477A**（位于 0x744640 开始的函数），不在 0x745990 类注册或 0x749210 构造路径。
- NDF 全部 126,019 个对象里没有任何 `_Stereo` 属性（PROP 里也没有）。**它不是可编辑 NDF 字段。**
- 构造器申请 0x3C 字节，而基类 TResourceDescriptorFileList 是 0x2C；清零的 `+0x2C/+0x34/+0x38` 共 0x10 字节说明运行时对象可能有未写入 NDF 的成员。是否与 `_Stereo` 或 72 个 `_stereo.tgv` 伴生文件有关未证（§10）。

## 7. 怎么用 / 怎么改

**定位**：这类对象不在单位/模块页；如果要看，按 [TUICursorDefinition.md](TUICursorDefinition.md) 的链从 `#115047.CursorList{0}` 走到 `#115049` → `#113826` → `#113827`。另 9 个对象的宿主没有 NDF 对象入口，只能按 id 查（`#113829` 等）。

**换 Blank 的图片（推荐的安全做法，需实验验证）**：
1. 备份/回滚方案先做好；所有改动只做副本（本轮没有做任何改动）。
2. 克隆 `TMouseCursorAnimation #113826` → A，克隆 `TResourceDescriptorTextureAnimation #113827` → B。
3. `B.FileNameList[0]` 改成现有可见图，例如 `GameData:/Assets/2D/Curseur/Curseur_Reco.tga`（32×32）或 `curseur_capture.tga`（64×64，要同步 HotSpot）。
4. `A.TextureList` → B；改 A 的 `HotSpotX/HotSpotY`（或 `AnimationCycleTime`、`IgnoreContent`）在 A 上改，不要在 B 上加字段。
5. 克隆 `TUICursorDefinition #115049` → D，`D.HardwareMouseCursorAnimation` → A，并把 `#115047.CursorList{0}` → D。注意 `#115047.BlankHardwareCursor` 仍指原 #113826，这样可隔离比较；要整体替换 Blank 则两处都接克隆宿主（但先确认语义）。
6. 进战术射击界面触发 Blank/默认光标（见 §9 T-TEXANIM-07）。

**换其它 9 个图片**：同结构（clone 宿主 → clone 本类 → host.TextureList 指新对象），但这 9 个宿主 NDF 入度 0；**不能**只是把 `#115049.HardwareMouseCursorAnimation` 改成这 9 个宿主之一就假设可用（旧档 T-UICURSOR-01 的待测方案，未证）。请先做 T-TEXANIM-05 的可达性实验，再决定是否值得改。

**调时长/热点**：都在宿主 `TMouseCursorAnimation`：`AnimationCycleTime`（Float32；32 帧的 Pointeur/Select 是 3.2，其余 1.0）、`HotSpotX/HotSpotY`（UInt32；按尺寸 1/2/16/32）、`IgnoreContent`（仅 #113826=True）。本类只有 `FileNameList` 与 `UsefulnessMask`。

**改 mask**：保持 4210688（0x404000）；不要置 0。若做 T-TEXANIM-02 的实验只改克隆体并回滚。

**换/加帧**：改 `FileNameList` 的 `TableStringFile` 元素；顺序=帧序是推断，改完做 T-TEXANIM-01 / -06。真实 TGV 必须在 `pc\texture\assets\2d\curseur\`（当前全在 `48574\ZZ_2.dat`）；只改 NDF 不够。参考 `archive/releases/release_v3/model_tools/tgv.py` 的 TGV<->DDS 转换（只读旁证）和 `texture_flower_test.py` 的 TGV 原位替换思路（未执行）。

**编辑器**：`/unit` 的对象页不会自然走到（T-34 闭包不含）；若要用，需从 `#115047` 手工下钻并让对象编辑器支持 `List<TableStringFile>` 写回。克隆后记得把宿主和两层上游一起接好。

## 8. 坑

1. **只有 2 个字段，别在本类找 HotSpot/cycle/ignore**。`HotSpotX/HotSpotY`、`AnimationCycleTime`、`IgnoreContent` 全在 `TMouseCursorAnimation` 上；本类 schema 里没有这些字段；一切以 `schema_reference` / 实际 PROP 为准。
2. `FileNameList` 元素是 `TableStringFile`（字符串），不是 ObjectReference、不是 `TUIResourceTexture`；不要写 `@id`，不要在 TUIResourceTexture 找这些图。
3. NDF 写 `.tga`、包内实际是小写 `.tgv`（`pc\texture\assets\2d\curseur\*.tgv`，全部 72/72 在 `48574\ZZ_2.dat`）；只改 NDF 字符串不会生成图。`Curseur_Interdit_l.tga` 末尾是小写 **L**，别改成大写 I。
4. **TGV offset 坑（已纠正旧档）**：`vfs_index.json` 的 offset 是 edat 容器内相对偏移，要加 `file_offset=49152`（或直接用 `GameData().read_path` / `edat.EdatContainer.read`）。raw 57344 是 `2d\area\noise.tgv`（128×128 DXT5 6 mip），不是 #113827；实际 #113827 是 32×32 A8R8G8B8_LIN 1 mip 104 B。见 §2.6。
5. `UsefulnessMask` 不是 LOD/质量/权重：10/10 = 4210688（0x404000，bit14+bit22）；全库只有本类 10 + TUIResourceTexture 11 个 TacticalCursors 用这个值。原样保留，不要置 0 或搬 mesh 的 mask。
6. **本类对象不共享，但宿主 #113826 共享**（#115047.BlankHardwareCursor 与 #115049.HardwareMouseCursorAnimation 入度 2）；要改 Blank 必须同时 clone 宿主与叶子并重接，否则两处都变。
7. **只有 #113827 在 NDF 对象图可达**；其余 9 个宿主入度 0。给这 9 条换图未必在游戏里出现；先做 T-TEXANIM-05。
8. 10 个对象都**没有 ClassNameForDebug / _ShortDatabaseName**；只能按 id 或宿主链定位。
9. **不在单位/武器模块链**（T-34 #19914 闭包 295 ∩ = 0）；不要挂到 TUnite，也不要在 T-34 页面找。
10. schema **不校验** `FileNameList` 的长度/顺序与宿主 `AnimationCycleTime`、`HotSpotX/Y`、TGV 尺寸的配对：8×单帧 + 2×32 帧；32 帧宿主 cycle=3.2。改长度/顺序必须实验（T-TEXANIM-01/-04/-06）；帧序=列表序与 3.2 的计时含义都是推断。
11. 72 条路径互不重复，但 4 个不同 TGV（capture/supply/load/merge，64×64，2,316 B）内容字节完全相同（MD5 `c1064d2c…`）；它们是 4 个独立文件条目，改一个包内文件不会改另 3 个。
12. **`_Stereo` 不是 NDF 字段**：EXE 类名块紧跟它，但全库无 `_Stereo` 属性、其 xref 也不在构造/注册路径。72 个 TGV 都有 `_stereo.tgv` 伴生（同尺寸/格式），运行时如何选用未知；不要给本类加 `_Stereo` 字段。
13. 别把 `pc\texture\assets\2d\cursors\` 的 21 组 cursordefault/scroll/order/pointer 贴图（含 stereo）与本类 `2d\curseur\` 混：它们不被本类或 TUIResourceTexture 的 NDF 字段引用。
14. `TUIResourceTexture` 不在本类链上；不要把“所有 UI 图都是 TUIResourceTexture”套过来。本类的图是 `FileNameList` 里的字符串路径；`UsefulnessMask` 与 11 个 TUIResourceTexture 的路径同值，只是推测同家族，不是对象引用。

## 9. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

> 下面是**实验规格**，本轮没有启动游戏、没有改动 NDF/包。所有结果栏是预期/判读，不是结果。修改前备份原文件，逐组回滚。与旧档 `T-UICURSOR-01/02` 有交叉的已注明。

| id | 状态 | 做什么 | 观察 / 判读 |
|---|---|---|---|
| T-TEXANIM-01 | not_run | 克隆 `#113826`→A、`#113827`→B；B.FileNameList 改为 2 条现有 32×32 图 `[Curseur_Reco.tga, Curseur_Interdit_l.tga]`；A.AnimationCycleTime=0.4，A.HotSpot 保持 1,1；A.TextureList→B；克隆 `#115049`→D，D.HardwareMouseCursorAnimation→A，`#115047.CursorList{0}`→D（原 BlankHardwareCursor/#113826 不动）；触发槽0 | 若光标 Reco→Interdit 顺序循环 → FileNameList 是帧序列且顺序如列表；只显示首帧/不切换 → 列表可能只是资源清单或另需接线 |
| T-TEXANIM-02 | not_run | 克隆 `#113834`→A、`#113835`→B（Reco 32×32）；B.UsefulnessMask 分三组 = 0 / 81920 / 131073；A.TextureList→B；克隆 `#115049`→D，D→A，CursorList{0}→D；触发槽0 | 三组都能显示 Reco → mask 不参与该资源加载；某组空白/缺图/错图/报错 → mask 位控制加载/分类（记录是哪一位） |
| T-TEXANIM-03 | not_run | 沿用 T-02 接线，B.FileNameList[0] 分三组改：(a) 大小写不同的同资源 `gamedata:/assets/2d/curseur/CURSEUR_RECO.TGA`；(b) 不存在 `Curseur_NoSuch.tga`；(c) 真实存在但扩展名/目录不同：`.../Curseur_Reco.tgv` 或 `.../2d/cursors/curseurdefault.tga`；触发槽0 | 判断路径是否大小写不敏感、是否只认 `.tga` 逻辑名、缺文件时默认箭头/空白/旧图/报错；决定编辑必须保持的字符串格式 |
| T-TEXANIM-04 | not_run | 克隆 `#113828`（Pointeur，32 帧）→A、`#113829`→B；A.AnimationCycleTime 分三组 0.8 / 3.2 / 6.4；克隆 `#115049`→D，D→A，CursorList{0}→D；触发槽0并录屏数帧 | 32 帧循环耗时随 0.8/3.2/6.4 成比例（3.2 时约 0.1 s/帧）→ AnimationCycleTime 是整段循环总时长（秒）、FileNameList 长度参与定时；否则该字段可能被硬编码覆盖 |
| T-TEXANIM-05 | not_run | 备份后每次只改一个：`#113828,#113830,#113832,#113834,#113836,#113838,#115148,#115150,#115152` 各自把 TextureList 改指克隆的 1 帧可见图（如 Reco）；重启进对应光标状态截图；逐个回滚 | 某状态出现替换图 → 该宿主实际被使用（可反推状态）；所有状态都不变 → 这些宿主是遗留或引擎不读 NDF 的这 10 个对象 |
| T-TEXANIM-06 | not_run | 在 T-01 克隆接线上，B.FileNameList 分四组：(a) 空 `[]`；(b) 单帧 64×64 `curseur_capture.tga` 且 A.HotSpot=32,32；(c) 倒序 `[Pointeur0002, Pointeur0001]`；(d) 33 帧（重复 Pointeur0001）；触发槽0 | 空/33 帧是否崩溃或只取首帧/忽略多余帧；倒序是否改变播放顺序；64×64 是否缩放/热点如何生效 |
| T-TEXANIM-07 | not_run | clone 隔离与 #113826 共享（交叉 T-UICURSOR-02）：clone `#113826`→A、`#113827`→B；B.FileNameList[0]=`Curseur_Reco.tga`，A.TextureList→B，A.HotSpot=16,16；clone `#115049`→D，D→A，`CursorList{0}`→D；观察 BlankHardwareCursor（仍指原 #113826→#113827）与槽0 | 只有槽0变 Reco 且 BlankHardwareCursor 仍空白 → clone 隔离成立、图/热点来自宿主+本类；都变或槽0不变 → 槽0还有 BlankHardwareCursor 优先等额外逻辑 |

## 10. 未知项（open questions）

1. **`UsefulnessMask` 位义**：`0x404000`（bit14+bit22）无官方/社区位名；全库恰好 21 个光标 UI 对象（本类 10 + TUIResourceTexture 11 个 TacticalCursors）同值。它是光标 UI 家族的加载/预载分组，还是与异步纹理/图集/着色器选择有关？改值会否缺图？（T-TEXANIM-02）
2. **其余 9 个宿主入度 0 如何运行期被选中**？是引擎内建名表/硬编码还是遗留？TRAN 名字池有 10 个 `Curseur_*` 名字（9892–9898、13387–13389）与 10 个动画似一一对应（`Curseur_Oeil`↔`Reco` 仅按数量+语义推测），但 0 个 NDF 对象使用、EXE 也无字面量；是不是旧名字池？（T-TEXANIM-05）
3. **FileNameList 是否就是严格按列表循环的帧序列**？32 帧宿主 cycle=3.2 支持“整段 3.2 秒、约 0.1 s/帧”，但未实测；AnimationCycleTime 的单位是秒吗？单帧 cycle=1.0 是显示 1 秒还是无意义？（T-TEXANIM-01/-04）
4. **`_Stereo` 与 0x10 未序列化字节**：EXE 类名块紧跟 `_Stereo`（VA 0x196EDB0；xref 0x74477A），NDF 全库无 `_Stereo` 属性；72 个 `_stereo.tgv` 同名伴生全部存在且头一致；构造器申请 0x3c 字节 vs 基类 0x2c，并清零 +0x2c/+0x34/+0x38。立体显示是否按 `_stereo.tgv` 查找、由谁控制？NDF 无法表达。
5. **CursorList 键/动画状态映射**：只有槽0是对象引用→#113826；槽1–11 是 TRAN 名称（旧档已列）。这 10 个动画分别对应哪个游戏状态（Pointeur/Select/capture/Reco/Interdit/Atterissage/supply/load/merge 仅文件名猜测）？是否在非战术射击界面复用？
6. **路径解析**：NDF 写 `.tga`，包里是 `.tgv`；路径大小写是否不敏感？缺文件/扩展名不对时回落 Blank、Default 光标、空图还是报错？是否必须保留 `.tga` 而不能写 `.tgv`？（T-TEXANIM-03）
7. **FileNameList 结构边界**：空、>32 帧、重复帧、非 Curseur 目录、32/64 混合是否允许？长度/顺序与 HotSpot/AnimationCycleTime 是否有引擎校验？64×64 图是缩放还是原像素？（T-TEXANIM-06）
8. **HotSpotX/HotSpotY**（宿主字段）随图像尺寸变化（32×32 用 1/2/16；64×64 用 16/32），像像素坐标但单位/原点/是否随分辨率缩放未知；`IgnoreContent` 只有 #113826=True，语义未知。
9. **范围**：是否还有其它 NDF/补丁文件定义本类或引用其对象？本轮只读 `data/ndf/everything.ndfbin`（与 schema objects=10 一致）；overlay 中 72 个 TGV 当前都来自 `48574\ZZ_2.dat`，后续补丁是否覆盖未查。另 `2d\cursors\` 下 21 组默认/滚动/命令/指针贴图不被本类或 TUIResourceTexture 引用，由谁使用也未知。

## 11. 来源 / 复现

**文档/数据源**：

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式）；`docs/modules/00-overview.md` §1–§3；`docs/modules/03-visual.md`（旧浅层，grep 本类 0 命中）。
- `data/reports/schema_reference.json` → `TResourceDescriptorTextureAnimation`（objects 10；FileNameList List 10/10 samples List[1]/List[32]；UsefulnessMask UInt32 10/10 sample 4210688）、`TMouseCursorAnimation`（10 / 5）、`TUIResourceTexture`（5063）。
- `data/schema/unit_schema/class_schema_all.json` → 本类 `{objects:10, property_count:2}`；`docs/UNIT_SCHEMA.md` L406–407；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4 / §6；`docs/NDF_FORMAT.md` §5；`model/tgv.py`。
- 深档互证：`docs/modules/deep/TUICursorDefinition.md` §4、§6.2（TGV 头读数按本档 §2.6 更正；其 L188/L254–256/L304/L320 待改）；`docs/modules/deep/TUIResourceTexture.md` L62/L69/L92/L313（4210688 / TacticalCursors 11）；`docs/modules/deep/TResourceMultiMaterialMesh.md` §3.2；`docs/modules/deep/TGfxDescriptorAnimation.md` §3.4。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（41 行；无本类）、`parameters/interface.md`（无本类）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L161（只提 WeaponCursorType，无本类字段）；`development/docs` 全文无本类。
- 旧审计：`archive/shelved/bigmek_data/schema/component_audit.json`（count 10、prop_count 2、UsefulnessMask documented / FileNameList missing）；`class_schema_all.json`（10 objects 2 props）；`archive/shelved/reverse_engineering/re_rtti.txt` L2850–2853、L2913、L2916。
- EXE：`data/orig/WarGame3.exe.orig` 只读（offset/VA/xref 见 §6）；`archive/shelved/tools_legacy/re_pe.py`、`re_rtti.py`（方法）。
- 资源：`data/reports/vfs_index.json`；`core/edat.py`（`read` 加 `file_offset`）；`core/game_data.py`（overlay `read_path`）；`48574\ZZ_2.dat` 的 TGV 头（只读，未改）。
- 社区 web_search（2026-12-21）：`TResourceDescriptorTextureAnimation` Wargame Red Dragon、`TResourceDescriptorFileList`、`TResourceDescriptorWithUsefulnessMask`、`Curseur_Blank_01.tga`、`TextureList` `TMouseCursorAnimation` Wargame、`curseur_capture.tga` OR `Curseur_Reco.tga` OR `curseur_supply.tga`、Wargame Red Dragon cursor mod Curseur tga tgv —— **均无字段级命中**，仅无关结果（Wargame wiki/输入设置等）。没有找到可引用的字段级社区说明。

**复现（只读）**：

```powershell
$py = 'C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py core\ndf_explore.py props TResourceDescriptorTextureAnimation
& $py core\ndf_explore.py class-objs TResourceDescriptorTextureAnimation --limit 20
& $py core\ndf_explore.py object 113827 --depth 3
& $py core\ndf_explore.py object 113826 --depth 3
```

- TGV 头：`core.game_data.GameData().read_path('pc\\texture\\assets\\2d\\curseur\\curseur_blank_01.tgv')`，用 `struct.unpack_from('<IiIIIIHH', blob, 0)` 读。**不要**把 `vfs_index["files"][path][2]` 直接当文件绝对偏移（见 §2.6）。
- 入边/闭包：读 `data\ndf\everything.ndfbin` 后递归所有 `List/MapList/Map` 里的 `ObjectReference`；本类的 10 条入边、26 对象反向闭包、T-34 闭包 295 均来自该只读遍历。未启动游戏、未修改任何 NDF/包/游戏文件。
