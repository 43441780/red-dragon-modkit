# TResourceTexture · 资源贴图（基础纹理叶子；路径/区域填充用的虚拟纯色纹理）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-resourcetexture` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用 / 双向 BFS / EXE RTTI 为只读实测；`UsefulnessMask` 位义、`VirtualData` 的解析与颜色合成是数据+命名推断，未启动游戏）
>
> 机器可读版：[TResourceTexture.json](../../../data/modules/deep/TResourceTexture.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…9DC2C8`；126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`）的只读 RTTI/字符串/反汇编。本轮未改动 NDF、未启动游戏。

## 0. 一句话

**路径 / 圆圈样式用的基础纹理资源叶子**：NDF 只声明 `FileName` 与 `UsefulnessMask` 两个属性，没有尺寸 / 格式 / mip / LOD / 动画字段，也没有任何 ObjectReference 出边。全库只有 **2 个实例**：**#18550 `VirtualData:/ToutBlanc`（全白）** 与 **#113504 `VirtualData:/ToutVert`（全绿）**，两者 `UsefulnessMask=81920`；仅被 `TGfxDescriptorPath.Texture`（13 条）与 `TGfxDescriptorPathZonePortee.Texture`（4 条）引用，合计 **17 条入边 / 17 个源对象**，其中 #18550 被 15 个宿主共享、#113504 被 2 个。它是 TUIResourceTexture 的**父类**，但两者是完全不同的两条资源链（本类 2 个对象服务 3D 路径/圈底图；TUI 是 5,063 个 2D 界面贴图）。

## 1. 在对象图里的位置

```text
TGfxDescriptorPath.Texture（13 条）                     TGfxDescriptorPathZonePortee.Texture（4 条）
  ├─ → #18550  ×11                                       └─ → #18550 ×4
  │     #18542 #18543 #18583 #18584 #18585 #18586
  │     #18587 #115046 #115093 #115095 #115097
  └─ → #113504 ×2
        #113502 #113505

TResourceTexture #18550 / #113504   （只有这两个实例、两个字段；没有任何 ObjectReference 出边）
  ├─ FileName        TableStringFile → "VirtualData:/ToutBlanc" / "VirtualData:/ToutVert"   （虚拟纹理名，不是 NDF 对象）
  └─ UsefulnessMask  UInt32          → 81920 = 0x14000（bit14 + bit16）
```

- **谁引用它**：全库只有两个类、两个同名字段 `Texture`——`TGfxDescriptorPath.Texture` 13 条（→#18550 11、→#113504 2）和 `TGfxDescriptorPathZonePortee.Texture` 4 条（全 →#18550）。共 17 条入边、17 个不同源对象（每个源恰好 1 次）、2 个目标；没有其它类/字段（对象、List/MapList/Map 的键值都扫过）。两个宿主 schema 的填充率均为 100%（13/13、4/4）。
- **它引用谁**：**没有 ObjectReference 出边（0 条）**。`FileName` 是 `TableStringFile` 字符串，`UsefulnessMask` 是 `UInt32`；没有 List / Map / Vector / TRAN，没有 `Reference` 类型值（全库 type 9 = 0）。
- **EXE RTTI**：本类的基类链是 `TResourceTexture → TResourceDescriptorOneFile（FileName）→ TResourceDescriptorWithUsefulnessMask（UsefulnessMask）→ TResourceDescriptor → …`（10 项）。`TUIResourceTexture`、`TResourceTextureCube`、`TResourceTextureEnvMap`、`TResourceTextureForInterface` 都是它的子类；但 everything.ndfbin 的 375 个类里只有 `TResourceTexture`（2 个）与 `TUIResourceTexture`（5,063 个）。
- **是否在单位链**：**不在**。从 `Unit_T34_85M #19914` 出发的前向 BFS 295 个对象里没有本类（也没有 TGfxDescriptorPath / TGfxDescriptorPathZonePortee 这条渲染链）。本类 32 对象反向闭包与 T-34 闭包交集为 0；它不是模块、不进 `Modules`、不在外观链 `ApparenceModel → Depiction → …` 中。

## 2. 全库数据画像

### 2.1 声明属性（正好 2 个）

| 属性 | NDF 类型 | 填充 | 值分布（只读重算） |
|---|---|---|---:|
| `FileName` | `TableStringFile`（0x1C，4 字节字符串池下标） | 2 / 2 | 2 个值；`VirtualData:/ToutBlanc` ×1、`VirtualData:/ToutVert` ×1 |
| `UsefulnessMask` | `UInt32`（0x03） | 2 / 2 | 唯一值 `81920`（0x14000）×2 |

- 两个对象都**恰好只有这两个属性**（属性顺序：`UsefulnessMask` 先、`FileName` 后）；没有第三属性、没有 `ClassNameForDebug`、没有 `_ShortDatabaseName`。
- 与 `data/reports/schema_reference.json`（objects 2；FileName / UsefulnessMask 均 used 2、total 2、fill 1.0）和 `data/reports/ndf_dictionary.json` 一致。
- **没有** Width / Height / PixelFormat / Compression / MipCount / LOD / Selector / 动画 / 坐标 / Color 等字段；schema、实例、EXE RTTI 三方一致。实际虚拟纹理的尺寸 / 格式是运行时问题，见 §8。
- `schema_reference.json` 里 FileName 的 samples 是 `5907`、`29414`——那是 **STRG 字符串池下标**（str#5907 / str#29414），不是路径、也不是对象 id。

### 2.2 两个实例总表

| id | top | `FileName`（STRG 下标） | `UsefulnessMask` | 入度 | 被谁引用 |
|---:|---|---|---:|---:|---|
| **18550** | True | `VirtualData:/ToutBlanc`（#5907，法文「全白」） | 81920 = 0x14000 | **15** | `TGfxDescriptorPath.Texture` ×11 + `TGfxDescriptorPathZonePortee.Texture` ×4 |
| **113504** | True | `VirtualData:/ToutVert`（#29414，法文「全绿」） | 81920 = 0x14000 | **2** | `TGfxDescriptorPath.Texture` ×2（#113502、#113505） |

- 两者都 `top=True`、全局共享、无名字字段；只能按 id 或沿 `Texture` 回溯定位。
- #18550 的 11 个 Path：`#18542 GfxChemin`、`#18543 GfxCheminGhost`、`#18583 GfxReinforcementLocation`、`#18584 GfxAerialCorridorLocation`、`#18585 EnemyGfxAerialCorridorLocation`、`#18586 GfxMaritimeCorridorLocation`、`#18587 EnemyGfxMaritimeCorridorLocation`、`#115046 GfxCheminDirectValidationOrdre_PathDescriptor`、`#115093 GfxCheminDirectValidationOrdreAttack_PathDescriptor`、`#115095 GfxCheminDirectValidationOrdreMoveAvion_PathDescriptor`、`#115097 GfxCheminDirectValidationOrdreAttackAvion_PathDescriptor`。
- #18550 的 4 个 ZonePortee：`#18539 GfxCercleZoneVision`、`#18540 GfxCercleCheminPorteeMax`、`#18541 GfxCercleCheminPorteeMaxRaytrace`、`#18546 GfxCercleDispersion`。
- #113504 的 2 个 Path：`#113502 GfxReinforcementPath`、`#113505 GfxAirplaneMissionPath`。

### 2.3 `FileName`：两条 `VirtualData:` 虚拟纹理名

- 2/2 填充，**2 个不同值**，全部唯一：
  - `VirtualData:/ToutBlanc`（#18550；STRG #5907）
  - `VirtualData:/ToutVert`（#113504；STRG #29414）
- **没有任何扩展名**（无 `.png` / `.tga` / `.tgv`），也不带 `GameData:` / `CommonData:` 前缀。它属于 `VirtualData:/` 命名空间，和 TUIResourceTexture 的 `GameData:/Assets/2D/Interface/…png` 不是一个体系。
- 全库 30,362 条字符串中，包含 `VirtualData:` 的只有这两条；各只被自己的 TResourceTexture 对象使用，没有任何其它对象/字段的字符串值等于它们。
- `data/reports/vfs_index.json`、`pack_trees.json` 检索 `virtualdata` / `toutblanc` / `toutvert` 均 0 命中；`data/packs` 也没有贴图包。即它们不是已解包 PPK 中的 TGV 文件。
- **EXE 证据（强）**：`WarGame3.exe.orig` 的字符串表在 VA `0x195E3F0` 有 `VirtualData:/ToutBlanc`、`0x195E408` 有 `VirtualData:/ToutNoirTransparent`，紧邻 `0x195E3D0` 的 `TextureDico::FlushAllTexture`。代码 VA `0x66D380` / `0x66D470` 分别在缓存为空时用这两个名字去查 `TextureDico`（调用 `0x66F560`）并保存句柄——说明 `ToutBlanc` 是引擎内置、按名懒取的虚拟纹理。
- **异常点**：整个 EXE 的 ASCII 与 UTF-16 字符串中**找不到 `ToutVert`**（只找到 `ToutBlanc` 与 `ToutNoirTransparent`）。因此 #113504 的 `VirtualData:/ToutVert` 是有效内置名、别名/生成规则、还是无效路径（靠宿主 Color 兜底）尚未知——见 §8。
- EXE 另有一处 `0x1936950` 的字面 `CommonData:Assets/2D/Misc/ToutBlanc.tga`（在材质/编辑器字符串群里）。它不是本 NDF 的 FileName 值；是否与 `VirtualData:/ToutBlanc` 同源未知。

### 2.4 `UsefulnessMask`：2/2 = 81920

- 本类唯一值 **81920 = 0x14000 = bit14（16384）+ bit16（65536）**；两个对象同值。
- `UsefulnessMask` 在本库只出现在 5 个类（共 5 个取值家族；下表为实例数）：

| 类 | 实例数 | 81920 的个数 |
|---|---:|---:|
| `TResourceTexture`（本类） | 2 | 2 |
| `TResourceMultiMaterialMesh` | 10,871 | 2,233 |
| `TUIResourceTexture` | 5,063 | 111 |
| `TGfxDescriptorAnimation` | 309 | 309（全部） |
| `TResourceDescriptorTextureAnimation` | 10 | 0（全 4210688） |

- 全库 `UsefulnessMask=81920` 的对象共 **2,655 个**：本类 2 + 网格 2,233 + 动画 gfx 309 + TUI 111（标签图等）。同值跨类不等于同义：本类只有 2 个样本，无法从数据推出位义。
- 来自 C++ 基类 `TResourceDescriptorWithUsefulnessMask`（RTTI 已证）；TResourceMultiMaterialMesh 档记录运行时对象 `+0x10` 拷贝该值。**不是 LOD、不是质量、不是大小、不是透明度、也不是引用计数**。
- 没有官方 / 社区位名；不要置 0，也不要搬网格的 262145/262146 或 TUI 的其它 mask。

### 2.5 入边、共享、反向闭包

| 目标 | 入度 | 来源（类.字段） | 逐条源 id |
|---:|---:|---|---|
| #18550 | **15** | `TGfxDescriptorPath.Texture` ×11；`TGfxDescriptorPathZonePortee.Texture` ×4 | Path：18542、18543、18583、18584、18585、18586、18587、115046、115093、115095、115097；ZonePortee：18539、18540、18541、18546 |
| #113504 | **2** | `TGfxDescriptorPath.Texture` ×2 | 113502、113505 |

- **全库入边合计 17 条 / 17 个不同源对象 / 2 个目标；出边 0。** 每个源只引用一次，无重复计数；`Texture` 是唯一入边字段名。没有其它类、字段、Map 键或列表元素指向本类。
- 反向 BFS（全库 ObjectReference 反向邻接）从 `{18550, 113504}` 得到 **32 个对象** = 本类 2 + 直接宿主 17 + 全局祖先 13：除 13 个 `TGfxDescriptorPath` + 4 个 `TGfxDescriptorPathZonePortee` 外，还有 `TGamePhaseManagerDescriptor #18571`、`TWargameGamePhaseDescriptor #18572`、`TDeploiementGamePhaseDescriptor #18573`、`TCommandementZoneManagerDescriptor #18574`、`TDeploiementZoneManagerDescriptor #18575`、`TPathGroupManager #115102`、`TWorldInterface #115030`、`TPathDrawingManager #115032`、`TCurrentSelectionFeedbackManager #115034`、`TCurrentProductionFeedbackManager #115035`、`TScriptZoneManagerDescriptor #115036`、`TDynamicPathDrawerDescriptor #115039`、`TBaseUniteConstantes #18529`（13 个祖先）。
- 闭包内零入边根 = `#18571`、`#115102`、`#115030`、`#18529`，另有 3 个孤立 Path `#115093`、`#115095`、`#115097`（0 入边，但仍 `top=True`、仍引用 #18550）。
- 17 个宿主对象全部 `top=True`；**top 不代表在用**——3 个孤立 Path 就是反例。两个资源也都 `top=True`。

## 3. 两个声明属性逐条

### 3.1 `FileName`（TableStringFile，2/2）

**含义**：本类唯一的资源名 / 逻辑路径字段，C++ 侧来自 `TResourceDescriptorOneFile`。两个值都是引擎内置的 `VirtualData:/` 虚拟纹理名（法文 `ToutBlanc` = 全白、`ToutVert` = 全绿），**不是** NDF 对象引用、不是 TRAN、不是 PPK 内的 `.tgv` / `.png` 文件路径。

**典型值**：`VirtualData:/ToutBlanc`（#18550，15 个宿主）与 `VirtualData:/ToutVert`（#113504，2 个宿主）；2 个值都唯一。schema 样本 `5907` / `29414` 是字符串池下标。

**怎么改**：
- 先 **clone 本对象**（见 §7-1/§7-13）；编辑器 `set` 用 `str:` 前缀（JSON `{"$str": ...}`），不要写 `@id` / `tran:`。
- 只在这两个已有 VirtualData 名之间试，或 clone 后写同样格式；**不要**从 `TUIResourceTexture` 抄 `GameData:/Assets/2D/Interface/...png`（未验证本类是否能加载普通贴图）。
- 保留原大小写；不要补 `.tga/.tgv` 或把 `VirtualData:/` 改成 `CommonData:...`。`0x1936950` 的 `CommonData:Assets/2D/Misc/ToutBlanc.tga` 是 EXE 的另一处字面，不是 NDF 值。
- 想试 EXE 里出现但 NDF 未用的 `VirtualData:/ToutNoirTransparent`：仅在克隆体上试（T-RTEX-03）。

### 3.2 `UsefulnessMask`（UInt32，2/2）

**含义**：引擎级「资源用途」位掩码，来自 `TResourceDescriptorWithUsefulnessMask`。**不是 LOD、尺寸、质量、透明度或引用计数**；无官方位名。本类 2/2 = **81920（0x14000，bit14 + bit16）**，唯一值。

**典型值**：81920。全库同值 2,655 个（本类 2、网格 2,233、动画 gfx 309、TUI 111）。同类资源族里 TResourceMultiMaterialMesh 常用的 262145/262146（0x40001/0x40002）、TUI 的 131073/131074 等都是别的值，别混。

**怎么改**：对照供体原样抄 81920；不要置 0、别把 mesh 的 mask 搬来。改值后果未测（T-RTEX-05）；位义未知（见 §8）。

## 4. 与 TUIResourceTexture 的区别（RTTI 已证：TUI 是本类的子类）

| 项 | **TResourceTexture**（本类） | **TUIResourceTexture** |
|---|---|---|
| 实例数 | **2**（#18550、#113504） | **5,063** |
| NDF 声明属性 | **2**：FileName、UsefulnessMask | **3**：FileName、UsefulnessMask、AsynchronousTextureSourceCarac（4,681/5,063，全 = TRAN #66） |
| C++ RTTI 基类链 | TResourceTexture → TResourceDescriptorOneFile → TResourceDescriptorWithUsefulnessMask → TResourceDescriptor → …（10 项） | TUIResourceTexture → **TResourceTexture** → TResourceDescriptorOneFile → TResourceDescriptorWithUsefulnessMask → TResourceDescriptor → …（12 项，另 1 个 NonCopyable） |
| FileName 命名空间 | `VirtualData:/ToutBlanc`、`VirtualData:/ToutVert`（无扩展名） | `GameData:/Assets/2D/Interface/…` 5,059 条 + `CommonData:…F2` 4 条；`.png` 4,893 + `.PNG` 166 + `.tga` 4；5,063 条全唯一 |
| UsefulnessMask | 81920 ×2 | 8 个值（147456×1931、131073×1546、131074×1047、67125248×381、81920×111、8404992×32、4210688×11、540672×4） |
| 谁引用它 | 仅 `TGfxDescriptorPath.Texture` 13 + `TGfxDescriptorPathZonePortee.Texture` 4，共 17 条 / 17 个源对象 | 9 类 13 字段共 14,620 次 / 4,797 个目标（卡图、弹药图标、标签、运输、事件、光标…） |
| 角色 | **3D 路径 / 箭头 / 圈的填充底图（虚拟纯色纹理）** | **2D 界面贴图**（军械库卡图、武器图标、标签、光标、事件图） |
| T-34 可达 | **0** | 9 个（卡图 #28613、3 个武器图标、运输标签、4 张标签图） |

- **结论**：TUIResourceTexture 是「TResourceTexture + 第三字段 `AsynchronousTextureSourceCarac`」的 UI 专用子类；**两个类不能互相替代**。把 TUI 的 5,063 条 `.png` 路径抄进本类、或把本类 2 个 VirtualData 名抄进 TUI 都没有依据。
- **其它同名字段类**（不是本类）：TResourceMultiMaterialMesh（10,871，3D 网格 `.Ase2NdfBin`）、TGfxDescriptorAnimation（309，动画 gfx，mask 全 81920）、TResourceDescriptorTextureAnimation（10，光标帧，mask 4210688）。EXE RTTI 里本类还有 Cube / EnvMap / ForInterface 三个子类，但 **NDF 375 个类里没有它们、0 实例**；不要据 RTTI 假设可在 NDF 中使用。

## 5. 典型样本链

**A. 移动路径 / 幽灵（#18550）**

```text
TBaseUniteConstantes #18529  (0 入边)
  ├─ GfxChemin      → TGfxDescriptorPath #18542 (20 字段) ── Texture → TResourceTexture #18550
  │                    FileName = VirtualData:/ToutBlanc，UsefulnessMask=81920
  ├─ GfxCheminGhost → TGfxDescriptorPath #18543 ────────── Texture → 同一个 #18550
  └─ GfxCercleZoneVision / GfxCercleCheminPorteeMax / GfxCercleCheminPorteeMaxRaytrace / GfxCercleDispersion
       → TGfxDescriptorPathZonePortee #18539 / #18540 / #18541 / #18546 ── Texture → 同一个 #18550
```

（#18542 的 Width=200、ArrowLength=100、ArrowWidth=200、Color=(66,120,107,50)，但在本类只关心 `Texture → #18550`；完整样式见 TGfxDescriptorPath 档。）

**B. 部署 / 命令区 / 直连校验路径（#18550）**

```text
TGamePhaseManagerDescriptor #18571 → TWargameGamePhaseDescriptor #18572 / TDeploiementGamePhaseDescriptor #18573
  → TCommandementZoneManagerDescriptor #18574 / TDeploiementZoneManagerDescriptor #18575
      ├─ ReinforcementLocationFeedbackDescriptor    → #18583 → Texture #18550
      ├─ AerialCorridorLocationFeedbackDescriptor    → #18584 → #18550
      ├─ EnemyAerialCorridorLocationFeedbackDescriptor → #18585 → #18550
      ├─ MaritimeCorridorLocationFeedbackDescriptor  → #18586 → #18550
      └─ EnemyMaritimeCorridorLocationFeedbackDescriptor → #18587 → #18550
TWorldInterface #115030 → TScriptZoneManagerDescriptor #115036.ReinforcementLocationFeedbackDescriptor → #18583
TWorldInterface #115030 → TPathDrawingManager #115032 → #115039.GfxPath → #115046 → Texture #18550
（另有 3 个孤立 Path #115093/#115095/#115097 也指 #18550，但无入边）
```

**C. 生成反馈路径（#113504）**

```text
TWorldInterface #115030
  ├─ TCurrentProductionFeedbackManager #115035 .SpawnLocationFeedback → TGfxDescriptorPath #113502
  │     GfxReinforcementPath → Texture → TResourceTexture #113504 (VirtualData:/ToutVert)
  └─ TCurrentSelectionFeedbackManager #115034 .SpawnLocationFeedback → TGfxDescriptorPath #113505
        GfxAirplaneMissionPath → Texture → 同一个 #113504
```

两条 Path 的 `Color=(0,255,0,1)` 且有 `OpacityControlByFloat=TRAN[59]`（见 TGfxDescriptorPath 档）；`ToutVert` 是「全绿」的名字，但画面绿色是否来自它还是来自 Color 未测（T-RTEX-01/07）。

**D. 区域/视野圈（#18550）**：#18539 / #18540 / #18541 / #18546 四个 `TGfxDescriptorPathZonePortee` 的 `Texture` 全指 #18550。

## 6. 怎么用 / 怎么改

### A. 看

- 本类不在任何单位的 Modules / Depiction 链：`/unit` 从 T-34 走不到；`data/editor/project.json` 中 TResourceTexture / 18550 / 113504 均 0 命中。
- 只能按 id：`python core\ndf_explore.py object 18550 --depth 2`，或遍历 class_id 50（本档 class_id=50；TUIResourceTexture class_id=78）。
- 找宿主：从 `TWorldInterface #115030`、`TBaseUniteConstantes #18529`、`TGamePhaseManagerDescriptor #18571` 顺 `Texture` 反查（§5）。

### B. 只换现有纹理（最安全）

两个 TResourceTexture 都已存在；若只是想让某条 Path / 圈用另一个，改**宿主**的 `Texture` 指针（例如 clone #113502 上游链后把 clone 的 `Texture` 从 #113504 改为 #18550），不要改资源本体。需同步 clone 路径（及反馈管理器）并用 `set ... Texture @<clone>` 重接；注意 `Texture` 是 ObjectReference，`@` 引用。

### C. 改本类字段（先 clone）

1. 本类不在 project.json 里、`core/unit_editor.py clone-module` 只能克隆已在 `project.modules` 的对象，不能凭空 clone。要先按现有编辑器流程把 #18550 / #113504 加入工程（或走 lead 的 NDF 副本写入通道）。
2. clone 本类：
   - 保留的字段：`UsefulnessMask 81920` 原样；
   - FileName 改成 `str:VirtualData:/…`（已知只有两个值；其他名未验证）。
3. clone 宿主 `TGfxDescriptorPath`（或 `TGfxDescriptorPathZonePortee`），其 `Texture` 字段指向克隆体；再沿上游（例如 #115039.GfxPath、#115035/#115034.SpawnLocationFeedback、#18529 GfxChemin/GfxCercle*）把指针接回克隆宿主。
4. 验证：本档全部 tests 是 `not_run`；实际效果需 lead 的统一测试通道进游戏观察。

### D. 改颜色 / 形状

- **颜色**：改宿主的 `Color`（Color32 RGBA）与 `OpacityControlByFloat`（部分 Path 有）。本类只有白/绿两张现成虚拟纹理，没有 Color 字段。
- **宽度 / 箭头 / 曲率 / 渲染层 / 渲染处理器**：全部在 `TGfxDescriptorPath` / `TGfxDescriptorPathZonePortee` 的其它字段，不在本类。
- **尺寸 / 格式**：本类 schema 没有，无改法（见 §8）。

### E. 编辑器现状

`data/editor/project.json` 没有本类；`core/deep_clone.py` 的 `CLONE_CLASSES`（12 类）也不含本类、TGfxDescriptorPath、TGfxDescriptorPathZonePortee。所以 /unit 对象页看不到这条链；深克隆单位不会带上这两个贴图。要试验请按 lead 的 NDF 副本 / 统一测试通道，不要直接改正式 `everything.ndfbin`。

## 7. 坑

1. **与 TUIResourceTexture 不是一伙**：TUI 是本类子类，但 5,063 个 2D 界面贴图（`.png`/`.PNG`/`.tga`）与这 2 个 `VirtualData:/` 纯色纹理毫无对象关系；单位卡图/武器图标/标签都不经过本类，本类也服务不了单位外观。
2. **共享极大**：#18550 有 **15** 个宿主（11 条 Path + 4 个 ZonePortee），#113504 有 2 个。直接改 #18550.FileName 会同时影响全局移动路径、部署/命令区、直连校验路径和 4 个圈；改前必须 clone 并重接。不要因为「只有 2 个对象」就以为它很小众。
3. **两个对象都是 top=True 的全局叶子，但不在任何单位里**；`top=True` 也不代表在用（3 个孤立 Path 是反例）。查单位可达性是 0。
4. **只有 2 个属性**：没有尺寸、格式、mip、LOD、动画、坐标、采样、Color；schema + RTTI + 实例三重一致。不要给本类加字段（严格 schema）；要尺寸/格式只能找别的资源类型或运行时默认。
5. **FileName 不是引用**：是 TableStringFile 字符串；`set` 必须用 `str:`（JSON `$str`），不能写 `@id`/`tran:`。schema samples 5907/29414 是字符串池下标，不是 id / 路径。
6. **两条 FileName 是虚拟纹理名**：`VirtualData:/ToutBlanc`、`VirtualData:/ToutVert`，无扩展名；全库只有这两条 VirtualData 字符串、只被本类用；vfs/pack 索引 0 命中。不要补 `.tga/.tgv`，也不要用 EXE 里另见的 `CommonData:Assets/2D/Misc/ToutBlanc.tga` 替换。
7. **ToutVert 在 EXE 里搜不到**：ASCII/UTF-16 都没有，只有 ToutBlanc / ToutNoirTransparent（有 TextureDico 按名懒取代码）。ToutVert 是否有效/是否靠 Color 兜底未知；不要假设更多 VirtualData 名可用（T-RTEX-03/04）。
8. **UsefulnessMask=81920 不是 LOD/质量/尺寸**：0x14000=bit14+bit16；同为 81920 的还有网格（弹药等）2,233、动画 gfx 309、TUI 111。位义无文档；不要置 0、不要搬别的 mask。两个对象同值，单靠它区分不了。
9. **改颜色不要改本类**：先改宿主 `Color` / `OpacityControlByFloat`；白色/绿色虚拟纹理是否与 Color 相乘未测（T-RTEX-01/07）。#113502/#113505 同时有 Color=(0,255,0,1) 和 ToutVert 的「全绿」名，别假定哪个决定最终色。
10. **只有两个宿主字段且名字都叫 `Texture`**：`TGfxDescriptorPath.Texture` 13 条、`TGfxDescriptorPathZonePortee.Texture` 4 条；两宿主是兄弟类（都从 TGfxDescriptorPathBase），接错类/字段无效。没有其它类/字段引用本类。
11. **3 个孤立 Path** #115093/#115095/#115097：0 入边，但 top=True 且仍引用 #18550；改它们不会影响任何可达画面，除非按 TGfxDescriptorPath 档把它们接回 #115039.GfxPath / PathDrawerBank。
12. **两实例无 ClassNameForDebug / _ShortDatabaseName**：不能按名字搜，只能 id / Texture 入边。`VirtualData:/ToutBlanc` 不是对象名。
13. **编辑器/深克隆都不覆盖**：project.json 0 命中本类/两个 id；`CLONE_CLASSES` 12 类无本类、TGfxDescriptorPath、TGfxDescriptorPathZonePortee；`/unit` 从单位不可达。`clone-module` 源对象须已在 project.modules 里。
14. **别和近名混淆**：TResourceMultiMaterialMesh（3D 网格、10,871）、TGfxDescriptorAnimation（步兵动画、309、同样 mask 81920）、TResourceDescriptorTextureAnimation（光标帧、10、mask 4210688）、TResourceAnimationMapHolder（动画状态映射）、TUIResourceTexture（子类、2D UI）；还有 TResourceTextureCube / EnvMap / ForInterface 只存在于 EXE RTTI、NDF 无类/实例。
15. **只扫了 everything.ndfbin**：其它 NDF / 运行时生成 / 打包文件里可能还有本类实例或引用；不要据「2 个实例」断言整个游戏只有 2 个。
16. **全部 tests not_run**：未启动游戏、未改 NDF；颜色、采样、ToutVert 有效性、mask 语义都未实测。

## 8. 未决问题

1. **`VirtualData:/ToutVert` 是否真实有效**：EXE ASCII/UTF-16 均无此字符串，只内置了 `VirtualData:/ToutBlanc` 与 `VirtualData:/ToutNoirTransparent`；它是另一个内置名、别名/生成规则、还是无效路径而靠 Color 兜底？需要进游戏验证。
2. **VirtualData 纹理的尺寸/像素格式/mip/sRGB/alpha 与生成方式**：NDF 无尺寸/格式字段；EXE TextureDico 只是按名缓存（`0x66D380` / `0x66D470` → `0x66F560`）。是否 1×1 纯色、是否经 TGV 压缩未知。
3. **UsefulnessMask=81920 的位义**：本类 2 个对象为何都是 0x14000；与网格 81920（2,233 个弹药/道具）、动画 gfx 309、TUI 111 是否同属一个资源分组？跨类同值是否同义无文档。
4. **Texture 与宿主 `Color` / `Material`（TRAN 49/60/281）/ `OpacityControlByFloat` 的合成顺序**：白/绿虚拟纹理是颜色乘子、alpha 源还是最终颜色？为什么 #113502/#113505 同时有绿 Color 与 ToutVert？
5. **TResourceTexture 能否加载普通 GameData 贴图**（TUI 的 `.png/.tga` 或自制 TGV）？2 个样本全是 VirtualData；`TResourceDescriptorOneFile` 的文件解析是否区分包类型未知。
6. **RTTI 中 Cube / EnvMap / ForInterface 子类在哪里实例化**：NDF 375 类里只有 TResourceTexture 与 TUIResourceTexture；是别的 NDF、运行时对象还是遗留类？
7. **其它 NDF（system3d / patch / 运行时按名加载）是否还有本类实例或引用**：本轮只扫 everything.ndfbin + EXE 字符串，未解全部 NDF / 压缩包。
8. **为什么 #18550 被 11 Path + 4 ZonePortee 共用，而 #113504 只给 2 条生成路径**：是「白底 + 宿主 Color 上色」的设计、还是历史遗留？未找到说明。
9. **3 条孤立 Path 的用途**：#115093/#115095/#115097 是空军版直连校验路径，0 入边、top=True，仍引用 #18550；是废弃旧数据还是另有硬编码入口？
10. **`CommonData:Assets/2D/Misc/ToutBlanc.tga`（EXE 0x1936950）与 `VirtualData:/ToutBlanc` 的关系**：是同一张默认白图，还是材质编辑器自己的独立字符串？
11. **运行时隐式引用**：除了 17 条 `Texture` NDF 入边与 32 对象闭包，是否还有按 id/名字加载、脚本/引擎硬编码引用本类对象？
12. **同名字段跨类的统一枚举**：5 个资源类都从 `TResourceDescriptorWithUsefulnessMask` 继承该字段；是否存在官方位枚举／过滤器调用点？本轮只做 RTTI/字符串/xref 浅扫描，未全反汇编。

## 9. 实验规格（全部 `not_run`；lead 统一测试通道执行，本次未启动游戏）

| ID | 改法 / 观察 | 预期与判定 |
|---|---|---|
| T-RTEX-01 | 可回滚副本中把 `#113502.Texture` 从 #113504 改为 #18550，其余不动；触发一次增援生成路径（#115035.SpawnLocationFeedback）观察；改后恢复。 | 路径仍有色差 → Texture 直接决定颜色；仍同样绿色 → Color 主导，白/绿只作乘子/占位。 |
| T-RTEX-02 | clone #113504，FileName → `str:VirtualData:/ToutBlanc`（mask 81920），接到 clone Path 的 Texture；与原 #113504 对照。 | 判定 FileName 是实际纹理来源，以及白/绿在画面上的差异或兜底。 |
| T-RTEX-03 | clone #113504，FileName → `str:VirtualData:/ToutNoirTransparent`（EXE 有、NDF 未用的内置名），接到 clone Path/圈；观察。 | 若为内置透明纹理 → 只显 Color；若无效 → 与不存在名的兜底相同。 |
| T-RTEX-04 | 分别克隆 #113504 为 `VirtualData:/ToutRouge`、`VirtualData:/NoSuchTexture`、`virtualdata:/toutblanc`（全小写），各接 clone Path；观察空白/默认/白/崩溃。 | 判定 VirtualData 是否严格、大小写是否敏感、未知名的兜底；顺带验证 ToutVert 是否走同一字典。 |
| T-RTEX-05 | clone #113504，把 UsefulnessMask 分别改 0、262146（T-34 mesh 值）、81920（基线），各接一条 clone Path。 | 都不影响 → mask 只影响未知加载分组；0 导致不显示/加载失败 → 参与筛选。 |
| T-RTEX-06 | clone #113504，FileName → 现有 TUI 贴图 `str:GameData:/Assets/2D/Interface/UseInGame/LabelIcons/transport_armored.png`，接 clone Path / 圈，看是否按该图片渲染。 | 显示该图 → TResourceTexture 可通用加载 GameData 2D；失败 → 仅限 VirtualData 内建纹理。 |
| T-RTEX-07 | 在 clone Path 上分别用 #18550（白）与 #113504（绿），宿主 Color 设为 (255,0,255,255) / (0,255,0,255) / (255,255,255,64) 三组。 | 白底变品红而绿底不变/变暗 → 相乘；两者同色 → Color 覆盖/直接着色。 |
| T-RTEX-08 | clone 一条 TGfxDescriptorPath，`rm-prop` 掉 Texture 字段（稀疏实例合法），其它保持；观察路径/圈。 | 判定 Texture 是否必填、缺省回退（消失 / 默认白图 / 报错）。 |
| T-RTEX-09 | 不推荐正式使用：临时把 #18550.FileName 改成 `VirtualData:/ToutVert`，不改宿主；看 GfxChemin、区域圈、直连校验路径是否一起变；恢复。 | 预期 11 Path + 4 ZonePortee 全变 → 证实共享 15 入边；部分不变 → 记录按宿主/材质的缓存边界。 |

## 10. 证据与来源

### 10.1 只读数据证据（可复核）

- `data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性）：`class_id 50 = TResourceTexture`，**2 个实例 #18550、#113504**；每个恰好 2 个属性（UsefulnessMask、FileName 顺序），无第三属性、无 `ClassNameForDebug`、无 `_ShortDatabaseName`；两者 `top=True`。
- `data/reports/schema_reference.json`：objects=2；**FileName TableStringFile used 2/total 2/fill 1.0**（samples 5907,29414 = 字符串池下标）；**UsefulnessMask UInt32 used 2/total 2/fill 1.0**（81920）。
- 实际值：#18550 `{UsefulnessMask=81920, FileName='VirtualData:/ToutBlanc'(str#5907)}`；#113504 `{UsefulnessMask=81920, FileName='VirtualData:/ToutVert'(str#29414)}`。
- 字符串：全库 30,362 条中 `VirtualData:` 前缀只 2 条（就是这两个 FileName）；各只被本对象使用；无其它对象/字段的字符串等于它们；2 条都没有扩展名。
- UsefulnessMask：#18550/#113504 均 81920 = 0x14000；全库带该字段的 5 类：TResourceTexture 2、TResourceMultiMaterialMesh 10,871、TUIResourceTexture 5,063、TGfxDescriptorAnimation 309、TResourceDescriptorTextureAnimation 10；81920 全库 2,655 个（2 + 2,233 + 309 + 111）。
- 入边 **17 / 17 个不同源 / 2 个目标**：`TGfxDescriptorPath.Texture` 13（#18550 11、#113504 2：源 id 见 §2.2）、`TGfxDescriptorPathZonePortee.Texture` 4（全 #18550）；无其它类/字段（对象、List/MapList/Map 键值都扫过）。
- 出边 0；两对象 `top=True`；17 个宿主也全部 top=True，其中 #115093/#115095/#115097 入度 0（孤立）。
- 反向 BFS = 32 个对象（本类 2 + Path 13 + ZonePortee 4 + 全局祖先 13）；T-34 #19914 前向 BFS 295 个对象，交集 0。
- 工具：`data/editor/project.json` 无本类 / 18550 / 113504；`core/deep_clone.py` 的 `CLONE_CLASSES` 12 类不含本类或 TGfxDescriptorPath / TGfxDescriptorPathZonePortee；`core/unit_editor.py clone-module` 需源对象已在 `project.modules`。
- VFS / 包：`data/reports/vfs_index.json`、`pack_trees.json` 搜 virtualdata/toutblanc/toutvert 0 命中；`data/packs` 只有 mesh/skeleton 包。

### 10.2 EXE 只读证据（`data/orig/WarGame3.exe.orig`，SHA-256 `FE70E785…ECDE`）

- RTTI：`TResourceTexture` 类型名字符串在 VA `0x1E350B0`（`re_rtti.txt` L3035），TypeDescriptor `0x1E350A8`，CHD `0x1B45BE4`，BaseClassArray `0x1B45BF4` 共 **10 项**：`TResourceTexture`、`TResourceDescriptorOneFile`、`TResourceDescriptorWithUsefulnessMask`、`TResourceDescriptor`、`TBaseClass`、`TAbstractBaseClass`、`TWeakAndRefCountableWithVirtualDestructor`、`TWeakAndRefCountable`、`TSafeCountable`、`TClassWithVirtualDestructor` → 所以 FileName 来自 OneFile、UsefulnessMask 来自 WithUsefulnessMask。
- 子类（同一次 RTTI 扫描）：`TResourceTextureCube`（CHD `0x1B45C50`，11 项）、`TResourceTextureEnvMap`（`0x1B45CC0`，12 项）、`TResourceTextureForInterface`（`0x1B45D34`，11 项）、`TUIResourceTexture`（`0x1B5052C`，12 项，含 NonCopyable）——都把本类列为基类；NDF 中只有 `TResourceTexture` 与 `TUIResourceTexture` 两个类。
- 字符串：`0x195E3F0 = VirtualData:/ToutBlanc`、`0x195E408 = VirtualData:/ToutNoirTransparent`、`0x195E3D0 = TextureDico::FlushAllTexture`；EXE 的 `VirtualData` 共 6 处；`ToutVert` 在 ASCII/UTF-16 均 0 命中；另有 `0x1936950 = CommonData:Assets/2D/Misc/ToutBlanc.tga`（不是 NDF 值）。
- 代码：VA `0x66D380` / `0x66D470` 两个函数分别检查 `[esi+0x18]` / `[esi+0x1c]` 缓存，空则用 `VirtualData:/ToutBlanc` / `VirtualData:/ToutNoirTransparent` 调 `0x66F560` 并保存句柄（capstone 反汇编）。这证明 `ToutBlanc` 是引擎内置、按名缓存的 TextureDico 纹理名；`ToutVert` 没找到对应字符串/代码。

### 10.3 查过的资料 / 来源

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` 的 `TResourceTexture` 条目及 `TGfxDescriptorPath.Texture`、`TGfxDescriptorPathZonePortee.Texture` 条目。
- `data/ndf/everything.ndfbin`（本轮重算；`core/ndf.py` / `core/ndf_explore.py`；临时脚本在 `%TEMP%`，未入仓库）；`data/reports/vfs_index.json`、`pack_trees.json`；`data/editor/project.json`；`core/deep_clone.py`。
- `data/orig/WarGame3.exe.orig` RTTI / 字符串 / xref（pefile + capstone）；`archive/shelved/reverse_engineering/re_rtti.txt` L3035、L1956–1958。
- `docs/modules/deep/TUIResourceTexture.json` + `.md`（5,063 / 3 字段 / 14,620 入边 / 2D UI 链）、`TResourceMultiMaterialMesh.json` + `.md`（同字段资源、`TResourceDescriptorWithUsefulnessMask` / OneFile 基类、81920 家族）、`TResourceDescriptorTextureAnimation.json` + `.md`（RTTI 解析方法、4210688 光标族）、`TResourceAnimationMapHolder.json` + `.md`（同类档案格式 / 81920 动画 gfx）、`TGfxDescriptorPath.json` + `.md`（13 个 Path 宿主 / #18550 15 入边）、`TGfxDescriptorPathZonePortee.json` + `.md`（4 个 ZonePortee 入边）。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（TableStringFile 0x1C、ObjectReference、严格 schema、无继承）；`docs/UNIT_SCHEMA.md` L274/L279/L468；`docs/UNIT_AUTHORING_GUIDE.md`；`docs/modules/03-visual.md`（旧浅层稿没有单列 TResourceTexture，只讲 TUIResourceTexture / TResourceMultiMaterialMesh）；`docs/modules/00-overview.md`。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（只有材质/纹理 alpha/模型 LOD，无本类）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` / README.md（只有 TUIResourceTexture，无本类）；全 rd_mod / WGRD toolkit grep `TResourceTexture|VirtualData|ToutBlanc|ToutVert` 无命中。
- `archive/shelved/bigmek_data/schema/component_audit.json`（count 2、sample_ids 18550/113504、2 属性）、`class_schema_all.json`、`data/reports/ndf_dictionary.json`。
- `web_search` 2026-12-22：`TResourceTexture Wargame Red Dragon`、`UsefulnessMask Wargame texture`、`VirtualData:/ToutBlanc`、`ToutVert Wargame Red Dragon`、`TextureDico Eugen Systems ToutBlanc`——无相关字段级命中；`web_fetch` 未取得任何针对本类的资料。查证以数据 + EXE + 仓库文档为准。

> 备注：完整机器可读档案（20 个顶层键、16 条 pitfalls、15 条 evidence、19 条 sources、9 条 tests、12 条 open_questions）在 `data/modules/deep/TResourceTexture.json`；本文与之一致。
