# TUITacticalShootingLoSResource — UI 战术射击视野（LoS）资源

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-shootinglos` · 状态 **needs_test** · 置信度 **确定**（结构/字段/IMPR 路径/引用/EXE 偏移与 switch 直接重算；颜色通道序、DashedLineSize 单位、用户可见触发条件未实机验证，见 §8）。
> 机器可读版：[`data/modules/deep/TUITacticalShootingLoSResource.json`](../../../data/modules/deep/TUITacticalShootingLoSResource.json)。
> 数据源：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象 / 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；与 VFS `pc\ndf\patchable\gfx\everything.ndfbin` 相同）、VFS 全部 12,093 个 `.ndfbin`（其中 2,935 个压缩体，只读）、`data/orig/WarGame3.exe.orig`（只读 capstone/pefile）。**没有启动游戏、没有改 NDF、没有改其它文件。**
>
> **E-001 勘误适用**：本类 2 个 `TransTableReference` 字段是 **IMPR import**，不是 TRAN 下标。旧显示的 `TRAN[264] CalqueArray_PointChaud`、`TRAN[265] ArrayUI` **作废**；真实值是 `$/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line` 与 `$/M3D/Shader/MeshMaterialLoS`。

## 0. 一句话

**全库唯一的 UI 战术射击 LoS 样式资源 #113876（class_id 270，8/8 字段）**：5 个按状态区分的视线颜色（原始元组 `(255,255,117,a)`；BGRA 口径下为浅青，alpha 32/32/32/8/128）、`DashedLineSize=5000.0`，以及两个实际参与渲染的 IMPR：3D 图层 **`DebugInfo_Scene/Calque_DebugInfo_Line`**（scene.ndfbin #14 `TRenderLayer`）和专用材质 **`MeshMaterialLoS`**（shaders.ndfbin #1470，shader `LoS.cg`）。它不在单位链上，唯一直接入边是 `TUIWargame2TacticalShootingFeedbacksResource #115040.LoSResource`；#115040 被选择/生产两个反馈管理器共用。EXE 静态：proxy 更新函数按状态 0–4 读五色（UnSeen/Blocked 置虚线标志），资源 vtable slot7 用两个 import 构造 `TTriangleBag`。

## 1. 对象图位置

```text
TWorldInterface #115030  (top; EXPR $/GFX/Everything/WorldInterface; 0 入边; 17 属性)
 ├─ SelectionFeedbackManager  → TCurrentSelectionFeedbackManager #115034 (top; 3 属性)
 └─ ProductionFeedbackManager → TCurrentProductionFeedbackManager #115035 (top; 3 属性)
        │ 两个 manager 的 TacticalFeedbackResource 都指向同一个 #115040
        ▼
TUIWargame2TacticalShootingFeedbacksResource #115040 (top; 2 属性; 入边 2; 无 EXPR 名)
 ├─ CursorResource → TUITacticalShootingCursorResource #115047 (top=False; 29 属性; 入边 1)
 └─ LoSResource    → TUITacticalShootingLoSResource #113876  ← 本类 (top=True; EXPR $/GFX/Everything/UITacticalShootingLoSResource; 8 属性; 入边 1)
      ├─ VisionLineBlockedColor            Color32  (255,255,117,32)
      ├─ VisionLineUnSeenColor             Color32  (255,255,117,32)
      ├─ VisionLineOutOfRangeColor         Color32  (255,255,117,32)
      ├─ VisionLineInefficientColor        Color32  (249,255,117,8)
      ├─ VisionLineVisibleAndShootableColor Color32 (255,255,117,128)
      ├─ DashedLineSize                    Float32  5000.0
      ├─ RenderLayerLine  IMPR[264] → $/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line → scene #14 TRenderLayer
      └─ MeshMaterialLine IMPR[265] → $/M3D/Shader/MeshMaterialLoS → shaders #1470 TMeshMaterial → #1467 TShaderDescriptor (LoS.cg)
```

要点：

- **直接入边恰 1 条**：`#115040.LoSResource`（prop 1696）。全 126,019 对象递归扫 List/MapList/Map 后仍只有这一条。
- **事实上是两侧共享**：#115040 有 2 条入边（#115034 与 #115035 的 `TacticalFeedbackResource`），所以选择和生产的 LoS 画风是同一份 #113876。
- **反向闭包 5 个**：`113876 ← 115040 ← {115034,115035} ← 115030`；全部 top=True；只有 #113876 与 #115030 有 EXPR 名。
- **正向闭包只有自身**：0 条 ObjectReference 出边（8 个字段全是标量或 import）。跨文件目标不算 ObjectReference 图。
- **不是单位资源**：`Unit_T34_85M #19914` 的前向 ObjectReference 闭包 295 个对象与 #113876 交集 **0**；反向闭包里也没有 `TUnite*`/`TModuleSelector`。

## 2. 全库数据画像

### 2.1 声明与唯一实例

`data/reports/schema_reference.json`：`objects=1`，8 个 prop，全部 `used=1/total=1/fill=1.0`。`data/schema/unit_schema/class_schema_all.json`：objects 1、property_count 8。`docs/UNIT_SCHEMA.md` L568 列 1 / 8（该行字段列表截断，仅列 6 个）、L598 相邻类 `TUIWargame2TacticalShootingFeedbacksResource` 1 / 2。

本轮重算：class index **270**；唯一实例 **#113876**；object 记录在 OBJE 偏移 **17309414**，长 **112 B**（下一对象 #113877 @17309526）；`top=True`；**有 EXPR 名 `$/GFX/Everything/UITacticalShootingLoSResource`**（全文件仅此一条映射到 #113876）；没有 `_ShortDatabaseName`/`ClassNameForDebug` 属性。声明属性 8 个，prop_id 连续 **1536–1543**，无缺、无越界、8/8 全填。

| prop_id | 属性 | NDF 类型 | EXE 偏移 | 唯一实例 #113876 的 raw 值 |
|---:|---|---|---:|---|
| 1536 | `VisionLineBlockedColor` | Color32 | 0x0C | (255, 255, 117, 32) |
| 1537 | `VisionLineUnSeenColor` | Color32 | 0x10 | (255, 255, 117, 32) |
| 1538 | `VisionLineOutOfRangeColor` | Color32 | 0x14 | (255, 255, 117, 32) |
| 1539 | `VisionLineInefficientColor` | Color32 | 0x18 | (249, 255, 117, 8) |
| 1540 | `VisionLineVisibleAndShootableColor` | Color32 | 0x1C | (255, 255, 117, 128) |
| 1541 | `DashedLineSize` | Float32 | 0x20 | 5000.0 |
| 1542 | `RenderLayerLine` | TransTableReference（IMPR raw 264） | 0x24 | IMPR[264] → `$/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line` |
| 1543 | `MeshMaterialLine` | TransTableReference（IMPR raw 265） | 0x28 | IMPR[265] → `$/M3D/Shader/MeshMaterialLoS` |

对象记录（OBJE 17309414，112 B）原样十六进制：

```text
0e 01 00 00 00 06 00 00 0d 00 00 00 ff ff 75 20
01 06 00 00 0d 00 00 00 ff ff 75 20
02 06 00 00 0d 00 00 00 ff ff 75 20
03 06 00 00 0d 00 00 00 f9 ff 75 08
04 06 00 00 0d 00 00 00 ff ff 75 80
05 06 00 00 05 00 00 00 00 40 9c 45
06 06 00 00 09 00 00 00 aa aa aa aa 08 01 00 00
07 06 00 00 09 00 00 00 aa aa aa aa 09 01 00 00
ab ab ab ab
```

（`0e 01 00 00`=class 270；prop 1536 起；Color32 是 4 个字节；`00 40 9c 45`=5000.0f；`08 01 00 00`=264；`09 01 00 00`=265；末尾 END_MARK。）

### 2.2 两个 TransTableReference 字段：IMPR 正确解析（E-001）

`off,size = n.section('IMPR')`；节点 = `token, slot, childCount` 三个 u32；`slot != 0xffffffff` 时 `imp[slot] = '/'.join(path)`；子偏移相对 node+12。everything 的 IMPR 共 328 个 slot，全部可解析。

| 字段 | raw slot | IMPR 路径 | 跨文件目标（EXPR 命中） | 旧误读（作废） |
|---|---:|---|---|---|
| `RenderLayerLine` | 264 | `$/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line` | scene.ndfbin **#14 TRenderLayer**（top；object offset 985；唯一属性 `_ShortDatabaseName='Calque_DebugInfo_Line'`） | `TRAN[264] CalqueArray_PointChaud` |
| `MeshMaterialLine` | 265 | `$/M3D/Shader/MeshMaterialLoS` | shaders.ndfbin **#1470 TMeshMaterial**（top；MaterialName='MeshMaterialLoS'） | `TRAN[265] ArrayUI` |

- 旧名字来自 `n.trans[264]='CalqueArray_PointChaud'`、`n.trans[265]='ArrayUI'`，纯属 slot 数字巧合；它们与 LoS 无关。真正属于这两个名字的 raw slot 是 253/254，在 everything 中只被 `#113869 TTacticalMapScreenShotGenerationHelper.InterfaceLayerArraysToHide` 使用。
- 在 everything 中 raw slot **264/265 各只用 1 次**，且都在本对象这两个字段上。不是 slot 级多字段共享。
- 写回不能把 264/265 当 TRAN 下标或 `$tran` 字符串；必须保持 IMPR ReferenceTree。换路径会牵动全文件共享的 import 表项。

### 2.3 跨文件解析

#### RenderLayerLine → scene.ndfbin #14

- scene.ndfbin 有 1,061 个对象、76 个类。其 EXPR 树中：
  - `$/M3D/Scene/DebugInfo_Scene` → **#6 TScene3D**（top；6 属性；`_ShortDatabaseName='DebugInfo_Scene'`）。
  - `$/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line` → **#14 TRenderLayer**（top；offset 985；唯一属性 `_ShortDatabaseName='Calque_DebugInfo_Line'`）。
- #6 的 `RenderLayers` 列表正好 5 项：
  - #12 `TRenderLayerSetRenderSurface`（SetRenderSurface）
  - #13 `TRenderLayer`（Calque_DebugInfo_Fill）
  - **#14 `TRenderLayer`（Calque_DebugInfo_Line）← 本字段**
  - #15 `TRenderLayer`（Calque_DebugInfo_Text3D）
  - #16 `TRenderLayerArray`（LayerArray_UIDebug3D）
- #6 的其他字段：Camera→#1 `TCameraWithMover`；RenderType=IMPR slot 1；SynchronizeViewPort2D→#17 `TRenderSurfaceFactory`。
- #6 还被同文件的 `TSceneShadowMapping #849.ShadowedScene` 指向（对象 (6,5)）。
- 图层共用：`DebugInfo_Scene/Calque_DebugInfo_Line` 还被 `visualdebuginfohandler.ndfbin` 的 **14** 个 `TRenderTypeParameters.CalqueLine3D`（IMPR slot 24）和 `components.ndfbin` 的 **10** 个 `TRenderTypeParameters.CalqueLine3D`（IMPR slot 11）引用；`DebugInfo_Scene` 还被 everything #113869（TTacticalMapScreenShotGenerationHelper，slot 262 `LayerArray_UIDebug3D`）以及 visualdebuginfo/components 引用。→ **共用 debug 线图层，不是 LoS 专用独占资源**。

#### MeshMaterialLine → shaders.ndfbin #1470

- shaders.ndfbin 有 1,532 个对象、153 个类。EXPR `$/M3D/Shader/MeshMaterialLoS` → **#1470 TMeshMaterial**（top；offset 138590；`MaterialName='MeshMaterialLoS'`），`MaterialPasses` → **#1467 TShaderDescriptor**（top；offset 138214）。
- #1467 的 5 个字段：
  - `FileName`（TableStringFile）= **`GameData:/Shader/Cg/LoS.cg`**
  - `RenderState` → #1468 `TObjectEvaluable` → Object → **#1469 TNonTextureGroupRenderState**
  - `ShaderSortValueWithinRenderLayer` = **3.0**
  - `AllowedVertexTypes` = [IMPR slot 169] → `$/M3D/System/VertexType/TVertex__Position_3f__Color0_col32__TexCoord0_2f__TexCoord1_2f__TexCoord2_2f`
  - `_ShortDatabaseName` = `ShaderDescriptorLoS`
- #1469 的 15 个 IMPR 字段解析结果（shaders 的 IMPR 170 slots）：

| 字段 | IMPR 路径 | 字段 | IMPR 路径 |
|---|---|---|---|
| AlphaBlend | `$/M3D/SHADER/AlphaBlend/No` | ZWrite | `$/M3D/SHADER/ZWrite/No` |
| AlphaToCoverage | `.../AlphaToCoverage/No` | ColorWrite | `.../ColorWrite/All` |
| ColorBlend | `.../ColorBlend/1_InvSrcAlpha` | FillMode | `.../FillMode/Auto` |
| ZTest | `.../ZTest/No` | HighPrecision | `.../HighPrecision/No` |
| Culling | `.../Culling/No` | StencilTest | `.../StencilTest/No` |
| StencilPass/StencilFail | Keep / Keep | StencilReadMask/WriteMask/Value | Default / Default / Default |

> 含义：**不做 alpha blend，按 `1_InvSrcAlpha` 做颜色混合（src + dst×(1−srcA)）**；不做深度测试/写、不剔除背面、全部颜色写入。顶点格式带 **Color0 col32**。这两点支持“5 个 Color32 是逐顶点/逐段线色”。shader 源文件 LoS.cg 不在 VFS 索引（全 VFS 无 `.cg` 文件），只能读到文件名/NDF 参数。

### 2.4 五色与状态映射（EXE 静态）+ 通道序

`TUIWargame2TacticalShootingFeedbackProxy` 的更新函数 **0x1305810**：

1. `mov eax,[proxy+0x98]` → #115040，再 `mov eax,[eax+0x10]` → #113876，存 `[ebp-0x28]`。
2. 遍历渲染段读其 state（0–4），`cmp edi,4` 后 `jmp [edi*4 + 0x1305B8C]`（jump table）。
3. 各 case 从 `[LoSResource+offset]` 取色，做成 `(float distance, color32, flag)` 的渲染项（stride 0xC），写进 proxy+0xA0 的 0x34B LoS 运行时对象。

| state index | 取色 offset | 字段 | 该项第 3 dword（dashed flag） |
|---:|---:|---|---:|
| 0 | +0x1C | `VisionLineVisibleAndShootableColor` | 0 |
| 1 | +0x14 | `VisionLineOutOfRangeColor` | 0 |
| 2 | +0x18 | `VisionLineInefficientColor` | 0 |
| 3 | +0x10 | `VisionLineUnSeenColor` | **1** |
| 4 | +0x0C | `VisionLineBlockedColor` | **1** |

- 这证明 5 个颜色字段**真的被读取**；UnSeen/Blocked 的 flag=1 与“点线/虚线代表看不见或被挡”的社区描述相符（flag→dashed 的最终语义由 renderer 实现，未反到）。state 枚举名/用户触发条件未实测。
- proxy 初始化 0x1305C52：若 `[#115040+0x10]`（LoSResource）非空，则分配 **0x34 B**，把 LoSResource 指针写在首 dword（并加引用计数），缓存到 proxy+0xA0；清 +4..+0x28 与 byte+0x30。若 LoSResource 为 null，不创建 LoS renderer。

#### Color32 通道序：BGRA（本档主口径） vs RGBA（旧档口径）

`core/ndf.py` 的 Color32 返回 `<4B` 的**文件字节序**。本档采用 **BGRA**（B,G,R,A）口径，依据 `docs/modules/deep/TAreaColor.md §2.3` 与 `TMetaCircleDrawer.md`：WSD 里补给金圈 `hffffe800`（D3DCOLOR/ARGB = FF FF E8 00）⇔ ndf.py `(0,232,255,255)`；按 B,G,R,A = 0,232,255,255 才是金黄，按 RGBA 会是青色。RTTI 同时有 `ColorBGRA` / `ColorRGBA` 两种类型。

| 字段 | raw (B,G,R,A) | BGRA 读法（本档） | RGBA 读法（旧档） |
|---|---|---|---|
| Blocked / UnSeen / OutOfRange | (255,255,117,32) | B=255,G=255,R=117 → **#75FFFF 浅青**，A=32≈12.5% | R=255,G=255,B=117 → **#FFFF75 浅黄** |
| Inefficient | (249,255,117,8) | B=249,G=255,R=117 → #75FFF9 浅青，A=8≈3.1% | #F9FF75 浅黄，A=8 |
| VisibleAndShootable | (255,255,117,128) | **#75FFFF 浅青**，A=128≈50% | #FFFF75 浅黄，A=128 |

- 社区把 LoS 线描述成 light blue / faint blue（见 §9），与 BGRA 下的浅青更相符；但这只是弱旁证，**本类未显色实测**。旧 `TUITacticalShootingCursorResource` 与两个 manager 深档使用 RGBA 命名，存在口径冲突（见 JSON `color_order`）。
- 改色实验先用对称色（纯绿 (0,255,0,255)、品红 (255,0,255,255)）或同时做 (0,0,255,255) 红 / (255,0,0,255) 蓝的对照，一次判定通道序（T-LOS-01）。

### 2.5 入边 / 出边 / 共享 / 闭包

- **入边**：全 126,019 对象递归（含 List/MapList/Map 内 ObjectReference）只有 1 条——`#115040.LoSResource`。
- **#115040 入边 2**：#115034.TacticalFeedbackResource、#115035.TacticalFeedbackResource。#115034/#115035 各自唯一入边来自 #115030 的 SelectionFeedbackManager / ProductionFeedbackManager；#115030 0 入边，是 TOPO 根。
- **出边**：0 条 ObjectReference；2 条 IMPR。
- **共享**：#113876 直接入边 1，但经 #115040 被两侧共用；import 目标 scene 图层、shader 材质被其它 debug 渲染引用（见 §2.3）。
- **闭包计数（含自身）**：从 #113876 前向 1；反向 5；从 #115040 前向 45（= #115040 + #115047 的 43 + #113876）；从 #115034/#115035 各 52；从 #115030 18,365（不含自身 18,364）。T-34 #19914 前向 295，与 #113876 交集 0。
- **全 VFS**：12,093 个 `.ndfbin`（2,935 个压缩）中 `TUITacticalShootingLoSResource` / `VisionLineBlockedColor` / `DashedLineSize` 都只命中 `pc\ndf\patchable\gfx\everything.ndfbin` 一个文件；`MeshMaterialLoS` 命中 shaders + everything；`Calque_DebugInfo_Line` 命中 scene、visualdebuginfohandler、everything、components。→ 没有第二个实例/第二处类定义。

## 3. 8 个声明属性逐条

> 逐字段的完整 `meaning/typical/edit_tip/confidence` 见 JSON `key_fields`。这里列要点。

| 字段 | 含义 / 改法要点 |
|---|---|
| `VisionLineBlockedColor` | **state 4**，受阻段色。raw (255,255,117,32)。BGRA 浅青 α12.5%。UnSeen/OutOfRange 同值；flag=1（虚线）。 |
| `VisionLineUnSeenColor` | **state 3**，未侦察/不可见段色。同值；flag=1（虚线）。注意 `UnSeen` 的 S 大写。 |
| `VisionLineOutOfRangeColor` | **state 1**，可见但超射程段色。同值；flag=0（实线）。 |
| `VisionLineInefficientColor` | **state 2**，低效段色。raw (249,255,117,8)：B 字节 249、**alpha 仅 8/255≈3%**，五色中最透明且唯一 B=249；flag=0。 |
| `VisionLineVisibleAndShootableColor` | **state 0**，可见且可射击段色。raw (255,255,117,128)，**alpha 128/255≈50%**，五色中最高。 |
| `DashedLineSize` | Float32 5000.0；推测为 UnSeen/Blocked 的虚线长度/周期，但**直接消费者未定位**（0x1305810 不读 +0x20）。单位未证。 |
| `RenderLayerLine` | IMPR[264] → scene #14 `Calque_DebugInfo_Line`（DebugInfo_Scene #6 的 RenderLayers[2]）。**不是 TRAN 名**。 |
| `MeshMaterialLine` | IMPR[265] → shaders #1470 `MeshMaterialLoS` → #1467 `ShaderDescriptorLoS`（`GameData:/Shader/Cg/LoS.cg`）。**不是 TRAN 名**。 |

补充：

- **五色不是五套独立“语义色板”**：Blocked/UnSeen/OutOfRange 三值完全同；Inefficient 只差 B 字节与 alpha；VisibleAndShootable 只把 alpha 提到 128。也就是说，数据中可直接区分的只有 **alpha 8 / 32 / 128** 与 **B 249/255**；其余差别在字段名、state index 与 dashed flag。
- 字段名与 cursor 兄弟的六色不完全对应：LoS 没有 `Invalid`，cursor 没有 `VisibleAndShootable`（它叫 `Default`）；同名的 Inefficient/OutOfRange/Unseen/Blocked 数值和 alpha 也不同。两者是否同一状态机驱动未测（T-LOS-06）。
- 8 个字段没有 ObjectReference；`/unit` 的对象引用视图不能展开本资源，只能表编辑器或按 id 打开。

## 4. EXE 静态证据（Build 131544，只读）

### 4.1 类、字段、构造、vtable

- 类名字符串：file `0x161DAD4` → VA **`0x1A1E6D4`**；xref **`0xF03BA4`**（`push 0x1A1E6D4`，位于 class-descriptor 构造函数 `0xF03B40` 内）。
- class descriptor 全局 **`[0x205F934]`**（邻类：`[0x205F930]`=TUIWargame2TacticalShootingFeedbacksResource，`[0x205F928]`=TUITacticalShootingCursorResource）。
- factory **`0x13049E0`**：分配 **0x30 B**（call 0x556F90）→ 调基类构造 0x54EC90 → 写 vtable **0x1A1E610** → 清零 +0x0C..+0x2C（9 个 dword）→ 返回。构造内联在 factory 里。
- 字段注册函数 **`0xF06300`**（8 项；`push offset; push 0; push name; call type-builder; push eax; call 0x1658A0`）：

| 字段 | offset | 类型构造器 |
|---|---:|---|
| VisionLineBlockedColor | 0x0C | 0x145260（Color32，5 个颜色同一构造器） |
| VisionLineUnSeenColor | 0x10 | 0x145260 |
| VisionLineOutOfRangeColor | 0x14 | 0x145260 |
| VisionLineInefficientColor | 0x18 | 0x145260 |
| VisionLineVisibleAndShootableColor | 0x1C | 0x145260 |
| DashedLineSize | 0x20 | 0x144860（Float32） |
| RenderLayerLine | 0x24 | 0x2A7810 |
| MeshMaterialLine | 0x28 | 0x2F18D0 |

  字段名字符串块 `0x161DAF4–0x161DBB1`。NDF 顺序 = 运行时偏移顺序（无 cursor 那种对调）。
- **vtable 0x1A1E610，10 槽**：`[0]0x13030B0`（析构）、`[1]0x5690B0`、`[2]0x1301580`（`mov eax,[0x205F934]; ret`，取 class descriptor）、`[3]0x557690`、`[4]0x55AB50`、`[5]0x55AC80`、`[6]0x530B30`、**`[7]0x1304240`（运行时几何构建）**、`[8]0x55D5D0`、`[9]0x563B90`。除 0/2/7 外与 cursor 资源 vtable 0x1A1E240 的对应槽相同。
- RTTI：CompleteObjectLocator `0x1C3CC88` → type_info `0x1FA0650` `.?AVTUITacticalShootingLoSResource@Wargame@Eugen@@`；7 个基类：自身、TBaseClass、TAbstractBaseClass、TWeakAndRefCountableWithVirtualDestructor、TWeakAndRefCountable、TSafeCountable、TClassWithVirtualDestructor。

### 4.2 析构与 slot7：两个 import 被用来建 `TTriangleBag`

- **析构 0x13030B0**：重置 vtable=0x1A1E610；若 `+0x2C` 非空，经其 vtable+0xC(1) 释放；递减 `+0x28` 与 `+0x24` 的引用计数（必要时 0x54E370 释放）；调用基类析构 0x550380；按 flags 释放 0x30 B 并归还 class descriptor 池。→ +0x24/+0x28 是受引用计数管理的运行时指针，+0x2C 是本类拥有的运行时对象。
- **vtable slot7 0x1304240**：先调基类 0x55D190；`0x7B5850(0x64)` 分配 **0x64 B**；以 `ecx=新对象` 调 `0x7B4280`；参数包括 `[this+0x24]`（RenderLayerLine）与 `lea eax,[this+0x28]; push eax`（MeshMaterialLine 地址），以及全局 `[0x201E17C]`、常量 4/2/0；返回结果写 `[this+0x2C]`（旧值若非空先经 vtable+0xC 释放）。
- `0x7B4280` 先写 `[edi]=0x196DBE4`（RTTI：COL 0x1B40620 → type_info 0x1E2F108 = `TTriangleExportFilter`），再写 `[edi]=0x19793D8`（COL 0x1B4EB34 → type_info 0x1E3F544 = **`TTriangleBag`**）。→ **+0x2C 是 TTriangleBag（继承 TTriangleExportFilter）**，不是普通 task；它由两个 import 字段（图层+材质）构造。这比“task”更精确（见修正列表）。
- 因此：`RenderLayerLine` 与 `MeshMaterialLine` 不只是外观描述，静态证据显示它们被填入真实线几何构造调用；`+0x2C` 是运行期状态，**不是** NDF 属性（schema 只到 0x28）。

### 4.3 proxy 端读五色

- proxy 初始化 `0x1305C52`：`[#115040+0x10]` 非空 → 分配 **0x34 B** 的 LoS 运行时对象并缓存 proxy+0xA0（首 dword=LoSResource，并加引用计数；其余清零）。
- 更新函数 **0x1305810**：入口从 `[proxy+0x98]`→#115040→`[+0x10]` 取 #113876；用 §2.4 的 jump table **0x1305B8C** 按 state 取五色，并把 UnSeen/Blocked 的 flag 置 1；把 `(float, color32, flag)` 写入 proxy+0xA0 对象。
- proxy 同一函数还把 proxy+0x70/+0x74/+0x78 的 3 个 float 写入 LoS 运行时对象的 +0xC/+0x10/+0x14，把 proxy+0x64 的 byte 写入 +0x30；这些是运行期状态，不在 NDF。
- **TUITacticalShootingLoSRenderer**：全 exe 只在 `TSpecializedTaskCallbackItem<TUITacticalShootingLoSRenderer::Render>` 的 RTTI 名字里出现 4 次（type_info 0x1FA0D50；Pools 包装 0x1FA10F0；另有 .rdata 模板名）。没有独立 type_info/vtable/NDF 对象定位到；proxy+0xA0 的 0x34 B 对象是否就是它只是合理推测。

## 5. 共享、改法与克隆边界

- **最安全的最小隔离**：clone `#115040`→B，clone `#113876`→C；改 C 的五色/DashedLineSize；`B.LoSResource→C`（CursorResource 保持 #115047）；只把 `#115034.TacticalFeedbackResource→B`。生产侧 #115035 仍用 #115040 → 保留对照。
- **要两侧都变**：把 #115035.TacticalFeedbackResource 也指 B，或直接原地改 #113876（备份；同时影响两侧）。
- **#113876 本身没有 ObjectReference 子对象**：克隆它就能整体携带 8 个字段与两个 import slot；不需要像 cursor 那样克隆 CursorList/WeaponCursorList 的叶子。
- **只改颜色/虚线**：可直接改 C 的字段。颜色先用对称色；DashedLineSize 用 500/5000/50000 对照。
- **改 import**：必须走 IMPR ReferenceTree；不要写 TRAN 名。everything 中 slot 264/265 各只用 1 次（本对象），但改动 scene/shaders 目标对象会影响其它 debug 系统。实际工具支持与否未知；不建议在未备份时尝试。
- **不要置空 #115040.LoSResource**：proxy init 0x1305C52 会检查非空；null 就不建 LoS renderer（不是“关闭开关”）。
- **运行期缓存**：proxy+0xA0（0x34 B LoS 对象）、资源 +0x2C（TTriangleBag）。保存后重进战斗/重启测试；热生效未知。
- **入口**：表编辑器按 class TUITacticalShootingLoSResource（唯一 #113876）或按 id；或走 #115030 → manager → #115040 → LoSResource。有 EXPR 名 `$/GFX/Everything/UITacticalShootingLoSResource` 可作按名定位线索。

## 6. 坑

1. **E-001**：`RenderLayerLine`/`MeshMaterialLine` 不是 TRAN 下标；`TRAN[264] CalqueArray_PointChaud` / `TRAN[265] ArrayUI` 是 `n.trans` 巧合。真实是 `DebugInfo_Scene/Calque_DebugInfo_Line` 与 `MeshMaterialLoS`。
2. **共享**：原地改 #113876 会同时改选择/生产两侧（经 #115040）。单侧要 clone #115040 + #113876。
3. **Color32 通道序冲突**：本档按 BGRA（浅青），旧档按 RGBA（浅黄）；未显色实测。红蓝对照测试后再写颜色名。
4. **四色/三值相同**：Blocked/UnSeen/OutOfRange 完全同值；Inefficient alpha=8 极低；VisibleAndShootable alpha=128。别以为五色能直观区分五态；能分的还有 dashed flag（UnSeen/Blocked=1）。
5. **DashedLineSize 单位/语义未知**：可能是虚线长度/间隔/周期，也可能世界单位而非像素；proxy 0x1305810 不读它。
6. **import 目标在 debug 场景**：`DebugInfo_Scene` 不是主 Scene_3D_Principale；图层被 14+10 个 RenderTypeParameters 共用；改动可能影响其它 debug 渲染。
7. **不要动 +0x2C / +0xA0**：它们是运行时缓存，不是 NDF 字段；`+0x2C` 是 TTriangleBag 指针。
8. **别混类**：父 #115040（2 字段）、光标兄弟 #115047（29 字段）、`TUITacticalShootingLoSRenderer` / `TUIWargame2TacticalShootingFeedbackProxy`（仅 EXE 名，无 NDF 对象）。
9. **字段大小写**：`VisionLineUnSeenColor`（S 大写）、`VisionLineVisibleAndShootableColor`、`VisionLineInefficientColor`（双 f）。8/8 全填，别删字段或新增。
10. **top/EXPR 名**：本类 top=True 且有 EXPR 名；不要随意改路径或去 top。
11. **测试都未跑**：本档全部实验为 not_run（不启动游戏）。

## 7. 实验规格（全部 `not_run`；子 Agent 不启动游戏）

### T-LOS-01 — 五状态颜色映射 + 通道序（`not_run`）

备份；clone #115040→B、#113876→C；把 C 五色改为互异不透明色（**BGRA**：Blocked=(0,0,255,255) 红、UnSeen=(0,255,0,255) 绿、OutOfRange=(255,0,0,255) 蓝、Inefficient=(0,255,255,255) 黄、VisibleAndShootable=(255,0,255,255) 品红）；B.LoSResource→C，B.CursorResource 保持 #115047；只把 #115034.TacticalFeedbackResource→B。进战术战斗，选直接射击单位，用 hover/fire-pos 造出五态（可见可射/可见超程/低效/未侦察不可见/被地形挡），逐状态截图；生产侧仍用 #115040 作对照。判读：对应段变色→映射/通道序成立；红蓝对调→通道序需改；两侧都变→运行时缓存可能不走指针；全不变→副本未被消费或 shader 覆盖。

### T-LOS-02 — DashedLineSize 与虚线 flag（`not_run`）

clone 链同上；C.DashedLineSize 分别 500.0 / 50000.0 / 0.0（三臂），五色可先设高对比色；固定镜头、固定距离对 UnSeen 与 Blocked 状态录屏，同时看 VisibleAndShootable/OutOfRange/Inefficient 是否也变。判读：只有 UnSeen/Blocked 的虚线随值变化→证实虚线几何且只作用 flag=1 两态；五态都变→flag 解读要修；不变→字段未用或由别处消费；0.0 变实线/消失也是线索。

### T-LOS-03 — 两个 IMPR 是否真被运行期消费（`not_run`）

副本上以保留 ReferenceTree 的写回方式：把 RenderLayerLine 从 `$/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line` 改为 `.../Calque_DebugInfo_Fill`（或旧 2D 层 `.../Scene_2D_Interface/CalqueArray_PointChaud`）；另一臂把 MeshMaterialLine 换为已有 shader import（如 `$/M3D/Shader/MaterialBezierLine_Vision` 或 `MaterialVisionCircle`）。保存、进战斗、选直接射击单位，看线是否消失/换层/换混合方式。判读：变化→import 被真实消费（与 slot7 证据一致）；无变化→可能按对象缓存或该画面不用。改层到 2D/换非 LoS 材质可能崩溃，必须副本。

### T-LOS-04 — 选择/生产共享 + 克隆隔离（`not_run`）

Arm A：只把原件 #113876.VisibleAndShootableColor 改为高对比色（如品红），看选择侧与生产/增援侧是否都变。Arm B：还原本体；clone #115040→B、#113876→C，C 改同色，B.LoSResource→C，仅 #115034→B，#115035 留 #115040。判读：A 两边变、B 只选择侧变→共享边界证实；B 仍两边变→生产侧可能缓存了原件/按类取；A 只选择侧变→生产侧可能未用此资源。

### T-LOS-05 — 字段依赖 / 健壮性 / 缓存（`not_run`）

clone 链：#115040→B、#113876→C；分别删除 C.RenderLayerLine、C.MeshMaterialLine、C.VisionLineBlockedColor、C.DashedLineSize（每臂单独）后 B.LoSResource→C、#115034→B，进战斗看加载报错/崩溃/线消失/颜色异常；另做“保存后不重进 vs 重进战斗”对比看 +0x2C/+0xA0 缓存是否要求重载。判读：崩溃/报错=强依赖；只是线消失/颜色异常=可缺省；重进才生效=证实运行期缓存。

### T-LOS-06 — 与光标状态机对照（`not_run`，可选）

clone #115047→D、#113876→C；分别为 cursor 六色与 LoS 五色设一一可辨色；B.CursorResource→D、B.LoSResource→C，B→#115034；同一目标状态下看准星/文字颜色与线色是否同步切换。判读：某些状态总同时出现→可建立两者状态名对应；互不相关→两套状态机独立。

## 8. 未决问题

1. `DashedLineSize=5000.0` 的消费者、单位（世界/像素）、语义（段长/间隔/周期）；是否只作用于 flag=1 的 UnSeen/Blocked。proxy 0x1305810 不读 +0x20。
2. **Color32 通道序**：BGRA（本档，浅青）vs RGBA（旧档，浅黄）；本类未显色实测。T-LOS-01 可判。
3. 五色 state index 0–4 对应的 UX 状态名/触发条件（“Inefficient”具体指什么；Blocked 与 UnSeen/OutOfRange 的分界）。
4. 为什么 Blocked/UnSeen/OutOfRange 完全同色；是否由 cursor/shaders 再次染色（社区说 faint blue/grey）。
5. `TUITacticalShootingLoSRenderer` 只有 RTTI 模板名，无独立 type_info/vtable/NDF 对象；proxy+0xA0 的 0x34 B 对象是否就是它，其 Render 实现如何使用 DashedLineSize、材质、层，未定位。
6. resource vtable slot7 何时被调用（进入战斗/每次更新/重载）、频率，以及 +0x2C 的 TTriangleBag 与 proxy+0xA0 对象的交互未确认。
7. `DebugInfo_Scene` 是否常驻/只在 debug 模式启用；关闭视觉调试是否让 LoS 消失（T-LOS-03 可探）。
8. 本类 top=True + EXPR 名而父/兄弟没有；谁按名加载？改名/去 top 会怎样？
9. 五色与 cursor 六色不是一一对应（无 Invalid / VisibleAndShootable 命名差）；是否同一状态机（T-LOS-06）。
10. `AlphaBlend=No` + `ColorBlend=1_InvSrcAlpha` + ZTest/ZWrite No 的实际观感（alpha 32/8 是否生效、夜间/亮地形可见性）；shader 内是否还有覆盖颜色的 uniform。
11. 全 VFS 只找 NDF 实例；xyz/Lua 脚本、EXE 里按 EXPR 名或硬编码地址的引用未全扫；VFS 无 `.cg` 文件，LoS.cg 源不可读。
12. 是否要给该 8 字段资源做专用对象页（颜色色块 + import 显示）；目前只能表编辑器/id。

## 9. 来源 / 复现

### 9.1 仓库 / 数据来源

- `docs/modules/DEEP_PLAN.md §2`、`docs/modules/DEEP_ERRATA.md`（E-001/E-004）。
- `data/reports/schema_reference.json` → TUITacticalShootingLoSResource（objects 1；8 props；旧 samples/meaning 对两个 import 是 E-001 误读）；`data/schema/unit_schema/class_schema_all.json`；`docs/UNIT_SCHEMA.md` L568/L598。
- `data/ndf/everything.ndfbin`（IMPR/EXPR 解析）；VFS 全部 12,093 `.ndfbin`；`pc\ndf\nonpatchable\system3d\scene.ndfbin`、`shaders.ndfbin`、`visualdebuginfohandler.ndfbin`、`pc\ndf\patchable\ui\components.ndfbin`。
- 兄弟/相关深档：`TUIWargame2TacticalShootingFeedbacksResource.md/.json`（batch45，已交；其 §4.2 状态表与 §6.4 的 0x1305810/0x1304240 与本档独立核对一致）、`TUITacticalShootingCursorResource.md/.json`（batch44）、`TCurrentSelectionFeedbackManager` / `TCurrentProductionFeedbackManager`（batch33）。
- 颜色通道旁证：`TAreaColor.md §2.3`（WSD hffffe800 ⇔ (0,232,255,255) 金圈；ColorBGRA/ColorRGBA）、`TMetaCircleDrawer.md` L157、`archive/research/rd_mod-src/.../Type_85_IIA_CHI.unit.wsd:998`。
- 工具/代码：`archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99（0x09+0xAAAAAAAA→IMPORT）；`archive/shelved/reverse_engineering/re_rtti.txt` L13696–13726；`data/orig/WarGame3.exe.orig`（只读反汇编）。
- `docs/modules/03-visual.md`（检索：无本类/LoS 条目）；`docs/NDF_DATA_GRAMMAR.md §1.2–1.4`；`docs/UNIT_AUTHORING_GUIDE.md`（无单位链章节）。
- Web 玩法语境（**无字段级证据**）：[Steam 200-Page Guide to Wargame: Red Dragon](https://steamcommunity.com/sharedfiles/filedetails?id=247884292&l=dutch#6)（LoS 线三段；透明白=视线、点状白=极限/被挡）、[Steam: How exactly do recon units work?](https://steamcommunity.com/app/251060/discussions/0/3211505894139538447/?l=indonesian&ctp=2#1)（light blue/faint blue/dotted white）、[Quarter To Three 论坛](https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/517#1)（蓝线/深蓝=最长武器射程）、[Steam: I'm completely lost](https://steamcommunity.com/app/251060/discussions/0/1727575977520333749/)（solid blue/grey/dots）。仅作语境与 BGRA 弱旁证。

### 9.2 复算片段

```python
import sys, struct
sys.path.insert(0, 'core'); import ndf, game_data
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TUITacticalShootingLoSResource')       # 270
objs = [o for o in n.objects if o.class_id == cid]            # [(113876, True, 17309414, 8)]
o = n.objects[113876]
print([(pid, n.properties[pid].name, hex(v.type), v.value) for pid, v in o.props])

# IMPR ReferenceTree: node = token, slot, childCount (3 x u32); child offsets relative to node+12
off, size = n.section('IMPR'); blob = n.data[off:off+size]; imp = {}
def walk(offnode, path, vis):
    if offnode in vis: return
    vis.add(offnode); tok, slot, count = struct.unpack_from('<III', blob, offnode)
    if tok != 0xFFFFFFFF: path = path + [n.trans[tok]]
    if slot != 0xFFFFFFFF: imp[slot] = '/'.join(path)
    for k in range(count):
        walk(offnode + 12 + struct.unpack_from('<I', blob, offnode + 12 + 4*k)[0], path, vis)
walk(0, [], set())
print(imp[264], imp[265])
# -> $/M3D/Scene/DebugInfo_Scene/Calque_DebugInfo_Line
#    $/M3D/Shader/MeshMaterialLoS

# EXPR uses the same node layout but 'slot' is the object id in that file:
#   exp[113876] == '$/GFX/Everything/UITacticalShootingLoSResource'

g = game_data.GameData()
s = ndf.Ndf(g.read_path('pc\\ndf\\nonpatchable\\system3d\\scene.ndfbin'), 'scene')
t = ndf.Ndf(g.read_path('pc\\ndf\\nonpatchable\\system3d\\shaders.ndfbin'), 'shaders')
# s EXPR: .../DebugInfo_Scene -> 6 ; .../Calque_DebugInfo_Line -> 14
# t EXPR: $/M3D/Shader/MeshMaterialLoS -> 1470 ; #1470.MaterialPasses -> #1467 ; FileName = 'GameData:/Shader/Cg/LoS.cg'

# graph: recursive ObjectReference lookup incl List/MapList/Map
#   in-edges to 113876 == [(115040, 'TUIWargame2TacticalShootingFeedbacksResource', 'LoSResource')]
#   reverse closure (incl self) = {113876, 115040, 115034, 115035, 115030}
#   forward closure of 113876 = 1 ; T-34 #19914 forward = 295 ; intersection = 0

# EXE (data/orig/WarGame3.exe.orig; imagebase 0x400000; .text/.rdata file->VA = file + 0x400000 + 0xC00)
#   class name VA 0x1A1E6D4 ; xref 0xF03BA4 ; class descriptor [0x205F934]
#   factory 0x13049E0 ; vtable 0x1A1E610 ; field registration 0xF06300
#   slot7 0x1304240 -> TTriangleBag (0x7B5850/0x7B4280), stored +0x2C
#   proxy update 0x1305810 ; jump table 0x1305B8C:
#       state 0 -> [LoS+0x1C] VisibleAndShootable
#       state 1 -> [LoS+0x14] OutOfRange
#       state 2 -> [LoS+0x18] Inefficient
#       state 3 -> [LoS+0x10] UnSeen       (flag=1)
#       state 4 -> [LoS+0x0C] Blocked      (flag=1)
```

## 10. 结论与待办摘要

- **确定**：1 个实例 #113876（class 270，8/8）；top=True + EXPR 名；0 ObjectReference 出边；1 条入边 #115040.LoSResource；#115040 被 #115034/#115035 共用；不在 T-34 闭包；IMPR 264/265 正确目标；EXE 8 字段偏移/注册/vtable/slot7→TTriangleBag/五色 switch 与 UnSeen+Blocked 的 dashed flag。
- **推断/待测**：BGRA 颜色名；DashedLineSize 单位与精确用途；五态的具体 UX 触发条件；TUITacticalShootingLoSRenderer 实现；DebugInfo_Scene 常驻性；运行期缓存/热生效；与 cursor 状态机的对应。
- **建议 lead 验收**：本档结构与静态证据充分；状态 needs_test（可视化实验 T-LOS-01/02/04 优先）。若统一测试通道能写回 import，则 T-LOS-03 验证 14 个 import 的实际作用。
