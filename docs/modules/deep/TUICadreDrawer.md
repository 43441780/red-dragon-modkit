# TUICadreDrawer · UI 框（cadre / cartouche）绘制器（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（everything 的类声明/全部实例/引用共享/闭包、全部 2,664 个 NDF 的分布、IMPR/EXPR 引用树、EXE 的类注册/构造/析构/字段注册/RTTI/vtable，以及唯一外框 helper `0xf83b60` 的字段读点与调用点均已只读复算；外框的最终画面、材质替换/克隆效果、userinterface 两个实例是否被 UI 消费未实机）
> 作者 `deep-uicadredrawer` ｜ 更新 2026-12-22
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN）＋ `data/reports/schema_reference.json` ＋ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；imagebase `0x400000`）只读静态；另扫 VFS 2,664 个 NDF（含 `userinterface.ndfbin`）。
> 机器可读版：[`data/modules/deep/TUICadreDrawer.json`](../../../data/modules/deep/TUICadreDrawer.json)
> **未启动游戏、未改 NDF、未改 EXE。** 只读脚本在 `%TEMP%\uicadre_*.py`；本档只写了 JSON 与本文。
> ⚠️ 本档所有 “TRAN[n]” 旧显示名均按 **E-001** 作废并用 **IMPR 路径**重写（见 §3 与 `DEEP_ERRATA.md`）。

---

## 0. 一句话与速查表

**TUICadreDrawer 是旧 3D 地图标签 / UI 的“框（cadre，牌匾式边框）”绘制参数对象**：everything 仅 1 个实例 **#113605**（`top=False`，2 个声明属性 `CartoucheMaterial`、`RenderLayersManager`），由 `TMountainLabelDescriptor #113604.UICadreDrawer` 独占引用。它的 `CartoucheMaterial` raw slot 203 → `IMPR[203]` `$/M3D/Shader/MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess`（shaders `#960 TMeshMaterial`，`Cadre.cg` 的 `ShaderDescriptor_CartoucheText3DBordureDefined`），`RenderLayersManager` → 共享 `#113599 TLabelRenderLayersManager`。**外框大小/粗细的 `SymbolSize`、`SymbolBorderSize` 属于 `#113604`，不是本类的字段**。真正的绘制由 `TMountainLabelInstance::update 0xe7f9e0` 在 `0xe7fd7d` 调 free helper `0xf83b60`（以 `#113605` 为 this，读 `+0xc/+0x10`）完成。全 VFS 另有 `userinterface.ndfbin` 的 2 个 top 实例 **#33/#34**（`$/UserInterface/UICadreDrawer`、`…Additif`，`Material_Cadre / Material_Cadre_Additif`，共享 `#31 TUIRenderLayersManager_Deprecated`），无 OREF 入边，是否被 UI 消费未证。

| 问题 | 结论 |
|---|---|
| 它是什么 | 旧标签/UI 的 **cadre（框/牌匾边框）绘制参数**：只存 `CartoucheMaterial` + `RenderLayersManager` 两个引用；不是尺寸、不是文字、不是坐标 |
| 实例 / 声明属性 | **everything 1**（#113605） / **2**（prop id 1493–1494，按声明顺序）；全 VFS 共 **3** 个实例（+userinterface #33/#34） |
| 填充 | **2/2 = 100%**（每个字段 1/1） |
| 名字 / 顶层 | #113605 `top=False`；无 `ClassNameForDebug`、无 `_ShortDatabaseName`、EXPR 无路径（只有这 2 个属性） |
| 谁引用它 | **1 条 ObjectReference 入边**：#113604 `TMountainLabelDescriptor.UICadreDrawer`（prop 1483、native `+0x18`）；userinterface #33/#34 各自 0 入边 |
| 它引用谁 | 1 个 ObjectReference（→ #113599）+ 1 个 IMPR import（slot 203）；闭包 = {#113605, #113599}，1 条 OREF 边 |
| 共享面 | 本对象独占（1 入边）；它指向的 **#113599 被 2 个对象共用**（#113596 TLabelDrawer + #113605） |
| 单位可达 | **不在** Unit_T34_85M #19914 的 295 对象闭包 / 420 条 OREF 边里（交集 0）；不是模块 |
| 全 VFS | 2,664 个 ndfbin 中只有 2 个文件有本类：`everything.ndfbin`（1 个，#113605）+ `userinterface.ndfbin`（2 个，#33/#34） |
| 引擎怎么用它 | `TMountainLabelInstance::update` 0xe7f9e0 → 0xe7fd7d → helper `0xf83b60`（this=#113605）：读 +0xc 材质与 +0x10 RLM，`0xf7edd0→0xf7edf0` 取/建 index 的三角形袋，按 descriptor.SymbolSize/SymbolBorderSize 生成 6 顶点/18 索引的框 |
| 最大坑 | E-001（schema sample 的 `SFX_Tir_CanonAP_1_Instant_01` 是误名）；**Symbol\* 不在本类**；#113599 共享 2 入边；本类没有自己的 Draw 虚方法（helper 是自由函数）；userinterface #33/#34 消费方未定位 |

---

## 1. 它做什么 / 不是什么

### 1.1 在旧 TText3D 标签 / UI drawer 家族里的位置

| 类 | 实例 | 字段 | 与本类的关系 |
|---|---:|---|---|
| **TUICadreDrawer** | everything **1**（#113605） | 2：`CartoucheMaterial`、`RenderLayersManager` | 本类；山名标签外框（cadre） |
| `TLabelDrawer` | everything 1（#113596；另有 46 个 mapconstante 局部实例） | 2：`RenderLayersManager → #113599`、`ShaderDescriptorTextureColorOverlay` | 山/城文字绘制；与 #113605 **共用** #113599；是 IExecutor、有材质字典 |
| `TLabelRenderLayersManager` | everything 1（#113599） | 2：`RenderLayerArray`、`Camera` | 真正的“渲染层 + 投影相机”上下文；2 入边 #113596/#113605 |
| `TMountainLabelDescriptor` | everything 1（#113604，top=True、0 入边） | 13：含 `UICadreDrawer→#113605`、`SymbolSize`、`SymbolBorderSize` | 唯一引用本类者；外框尺寸/粗细在它上面 |
| `TCityLabelDescriptor` | everything 2（#113594/#113600） | 9：无 `UICadreDrawer`、无 `Symbol*` | 城市标签没有外框 |
| `TUIDrawer_Deprecated` | userinterface **1**（#32） | 5：4 个材质/ShaderDescriptor 字段 + `RenderLayersManager→#31` | native-only（不在 everything 375 类）；UI drawer 参考近邻 |

C++ 侧（RTTI 实测）：`TUICadreDrawer → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`（基链 7 项含自己 → 6 个基类；**无 IExecutor**，不自注册、不 tick）。类对象大小 **0x14**（vptr + `+0xc` + `+0x10`）。

### 1.2 外框绘制链（静态，来自 EXE）

```text
TMountainLabelInstance::update 0xe7f9e0
  ...
  0xe7fd11  eax = [descriptor+0x20] → [eax+0x28]       ; TTextStyle 的某个指针
  0xe7fd53  ecx = [desc+0x18]                           ; UICadreDrawer #113605（this）
  0xe7fd59  push &matrix [ebp-0x70]                     ; arg6
  0xe7fd5a  push esi                                    ; arg5 = 0xe63130 的返回值（index）
  0xe7fd5b  xmm0 = [desc+0x44]                          ; SymbolBorderSize（descriptor 字段）
  0xe7fd60  push &local [ebp-0xe4]                      ; arg4（调用点局部 char 缓冲）
  0xe7fd66  push &local [ebp-0xf4]                      ; arg3 = [TextStyle+0x28] 的指针
  0xe7fd6e  push <占位>                                ; arg2 的槽（下一步被改写）
  0xe7fd6f  ecx = [ecx+0x18]                            ; this = TUICadreDrawer #113605
  0xe7fd72  movss [esp], xmm0                           ; arg2 = float SymbolBorderSize
  0xe7fd77  push [ebp-0xf8]                             ; arg1 = &descriptor.SymbolSize
  0xe7fd7d  call 0xf83b60                               ; 全 EXE 唯一直接调用点
```

`0xf83b60`（stdcall，`ret 0x18`，6 个参数）里：

- `0xf83be4` 读 **`[this+0xc]` = CartoucheMaterial**；`0xf83be7` 读 **`[this+0x10]` = RenderLayersManager** 作为 `0xf7edd0` 的 ecx(this)。
- `0xf7edd0` → `0xf7edf0`：用 `[manager+0x28]` 的 `RenderLayerArray`（#113599 → scene #137 `LayerArray_Labels`）取/懒建 index 对应的三角形袋（TLRM 深档：`TRenderLayerArray` 虚方法 `0x6abb30`，懒建 `0x1c` B 的 `TUITriangleBagDicoForText`）。
- 读 arg1 `SymbolSize` 的 x/y（`0xf83cdb`/`0xf83ceb`），arg2 `SymbolBorderSize` 并 `addss 2.0`（`0xf83ca1`）；用 1.0 / 0.5 / -1.0 / 2.0 等常量与 `sqrt` 算框角。
- `0xf83c5a` 以 `push 6` / `&local` 调返回对象的 `[vtable]`；`0xf84440` 起用 `0x19eee8c` 的 **18 字节索引表**（`00 01 03 01 04 03 01 02 04 02 05 04 02 00 05 00 03 05` = 0,1,3,1,4,3,1,2,4,2,5,4,2,0,5,0,3,5）写 **6 顶点 / 6 个三角形**的索引；`0xf84501` 以 `this=#113605` 调 `[vtable+8]` 提交。
- 若 arg3+3 与 arg4+3 两字节均为 0，`0xf83ba4–0xf83bbc` 直接跳 `0xf84510` 返回、不画（这两个参数是什么完全没定名，见 §8）。
- **`SymbolSize`/`SymbolBorderSize` 不是从 `this` 读取的**：`arg1` 是 descriptor 的 `&SymbolSize`，`arg2` 是 descriptor 的 `SymbolBorderSize` 浮点；z 分量未见读取。

> 结论：`TUICadreDrawer` 自身**没有** `Draw` 虚函数，`0xf83b60` 不在任何 vtable 中；它是旧标签更新代码里的自由 helper。`TUICadreDrawer` 的两字段通过 helper 的 `this` 读点参与绘制（**已证**），但它只是数据持有者。

### 1.3 不是什么

- **不是单位模块**：T-34 #19914 的 OREF 前向闭包 295 对象 / 420 边 ∩ 本类 everything 闭包 2 对象 = 0；全库没有 `TUnite*`/`TModule*` 字段指向它。不要从 `/unit` 的 Modules 表找。
- **不是 `TMountainLabelDescriptor` 的外框尺寸表**：`SymbolSize`/`SymbolBorderSize` 在 #113604（prop 1491/1492，native +0x38/+0x44）；本类只有 2 个引用字段。
- **不是文字/字体/样式**：`TextStyle #113606`、`TTextStyle.Stroke`/`ColorStroke` 是文字描边；本类的 `CartoucheMaterial` 是框材质（Cadre.cg）。
- **不是 `TLabelRenderLayersManager`**：本类只是持有 → #113599 的引用；#113599 另被 `TLabelDrawer #113596` 用来画文字。
- **不是 `TLabelDrawer`**：同名 `RenderLayersManager` 字段在两类上偏移不同（本类 +0x10；TLabelDrawer +0x14）。
- **不是 `TUIDrawer_Deprecated`（native-only）**：userinterface 的 #32 有 5 个字段（4 个材质/Shader 字段 + RLM）且没有 IExecutor；本类只有 2 个字段。

---

## 2. 数据画像

### 2.1 类声明（2 个声明属性，按 NDF 声明顺序）

| # | prop id | 属性 | 类型 | native 偏移 | fill | 声明于 |
|---:|---:|---|---|---|---|---|
| 1 | 1493 | `CartoucheMaterial` | TransTableReference（0xAAAAAAAA → 实为 IMPR import） | +0x0c | 1/1 | class_id 260 |
| 2 | 1494 | `RenderLayersManager` | ObjectReference | +0x10 | 1/1 | class_id 260 |

- `data/reports/schema_reference.json → TUICadreDrawer`：`objects=1`、2 props、`used=1/total=1/fill=1.0`，与 NDF 一致。
- **没有** `ClassNameForDebug`、`_ShortDatabaseName` 或其它属性（所以 #113605 无名字、EXPR 无路径）。
- `docs/UNIT_SCHEMA.md` L564 的简表行是 `TUICadreDrawer | 1 | 2 | CartoucheMaterial, RenderLayersManager`——**完整**（就这 2 个）。
- everything class index **260**（0-based）；同簇：257 TLabelDrawer、258 TLabelRenderLayersManager、259 TMountainLabelDescriptor、260 TUICadreDrawer、261 TFeedbackLabelDescriptor。

### 2.2 everything 唯一实例 #113605

```text
#113605  class=TUICadreDrawer  top=False  offset=0x107b820  props=2
  CartoucheMaterial   (pid 1493, 0x09+0xAAAAAAAA, raw u32=203)
      → IMPR[203] = $/M3D/Shader/MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess
  RenderLayersManager (pid 1494, ObjectReference)
      → #113599 TLabelRenderLayersManager
  EXPR path: none   ClassNameForDebug: none   _ShortDatabaseName: none
```

### 2.3 闭包、入边与共享

```text
入边（everything 全 126,019 对象递归扫描，含 List/MapList/Map）：
  #113604 TMountainLabelDescriptor .UICadreDrawer (prop 1483, native +0x18)  → 1 条

前向闭包（OREF）：
  #113605 ── RenderLayersManager ──→ #113599 TLabelRenderLayersManager
  共 2 个对象（#113605, #113599）、1 条 OREF 边；import 字段 1 条（slot 203）
```

- #113599 是 **top=True**、2 属性：`RenderLayerArray` raw 201 → `IMPR[201]` `$/M3D/Scene/Scene_3D_Principale/LayerArray_Labels` → scene #137 `TRenderLayerArray`；`Camera` raw 3 → `IMPR[3]` `$/M3D/Scene/CameraPrincipale` → scene #1 `TCameraWithMover`→#2 `TCameraDataRecordRTTI`。
- #113599 **入边 2**：#113596 `TLabelDrawer.RenderLayersManager`（native +0x14）与 #113605 `TUICadreDrawer.RenderLayersManager`（native +0x10）。
- 本对象 **#113605 入边 1（独占）**；本类的 `CartoucheMaterial` import 路径在全部 2,664 个 NDF 中也只被使用 1 次（everything slot 203）。
- 无任何单位、模块、Depiction、TGfxDescriptor 引用；无 List/Map 入边。
- 全 everything 中指向 #113605 的 OREF 只有 #113604.UICadreDrawer 这 1 条。

### 2.4 全 VFS：userinterface 另有 2 个 top 实例

| 文件 | 实例 | top | 字段 1（CartoucheMaterial） | 字段 2（RenderLayersManager） | EXPR |
|---|---:|---|---|---|---|
| `pc\ndf\patchable\gfx\everything.ndfbin` | **#113605** | False | raw 203 → `MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess` | → #113599 TLabelRenderLayersManager | 无 |
| `pc\ndf\nonpatchable\misc\userinterface.ndfbin` | **#33** | True | raw 33 → `Material_Cadre` | → #31 TUIRenderLayersManager_Deprecated | `$/UserInterface/UICadreDrawer` |
| 同上 | **#34** | True | raw 34 → `Material_Cadre_Additif` | → #31 TUIRenderLayersManager_Deprecated | `$/UserInterface/UICadreDrawerAdditif` |

- 全 VFS 扫描：2,664 个 `.ndfbin`、0 解析失败、10.4 s → 含 `TUICadreDrawer` 类的**只有上述 2 个文件**；合计 **3 实例**（1 + 2）；**没有地图局部实例**。
- userinterface 文件：2,227 B，SHA-256 `6369076D53B49472895820A4695D75D06E3A2BE54730109DD495F1DC7F89CC23`；15 类 / 41 对象（41/41 top=True）/ 30 属性 / 12 字符串 / 93 TRAN / **IMPR 44 / EXPR 40**。本类 class index **12**，props **pid 21/22**（与 everything 的不同！）。
- userinterface 内 #33/#34 各 **0 条 OREF 入边**（全文件 41 对象扫描）；全 2,664 文件的 EXPR 路径中含 “UICadre” 的只有这 2 条；IMPR 路径中含 “UICadre” 的 = 0。

---

## 3. IMPR 引用重解（E-001）

`0x09 + 0xAAAAAAAA` 后面的 u32 是 **IMPR slot**，不是 TRAN 下标。解析法：`off,size=n.section('IMPR')` → 节点 `(u32 token, u32 slot, u32 childCount)` + `childCount×u32` 相对偏移（相对 node+12）；`token→n.trans[token]` 只用于拼路径。

| 拥有者 | 字段 | raw slot | IMPR 路径 | 目标 | 旧显示（作废） |
|---|---|---:|---|---|---|
| TUICadreDrawer #113605 | CartoucheMaterial | 203 | `$/M3D/Shader/MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess` | shaders `#960 TMeshMaterial` → `#958 TShaderDescriptor` | `TRAN[203] SFX_Tir_CanonAP_1_Instant_01` ❌ |
| TUICadreDrawer #33 (UI) | CartoucheMaterial | 33 | `$/M3D/Shader/Material_Cadre` | shaders `#71 TMeshMaterial` → `#70 TShaderDescriptor`（Cadre.cg） | — |
| TUICadreDrawer #34 (UI) | CartoucheMaterial | 34 | `$/M3D/Shader/Material_Cadre_Additif` | shaders `#74 TMeshMaterial` → `#72 TShaderDescriptor`（Cadre.cg） | — |
| TLabelRenderLayersManager #113599 | RenderLayerArray | 201 | `$/M3D/Scene/Scene_3D_Principale/LayerArray_Labels` | scene `#137 TRenderLayerArray` | `TRAN[201] PropulsionOff_Missile_Selector` ❌ |
| TLabelRenderLayersManager #113599 | Camera | 3 | `$/M3D/Scene/CameraPrincipale` | scene `#1 TCameraWithMover` → `#2 TCameraDataRecordRTTI` | `TRAN[3] DefaultWorld` ❌ |
| TUIRenderLayersManager_Deprecated #31 (UI) | RenderLayerArray | 31 | `$/M3D/Scene/Scene_2D_Interface/ArrayUI` | scene `#805 TRenderLayerArray` | — |

> **slot 号是文件局部的**：everything 的 203 与 userinterface 的 33/34 互不相干；不要跨文件复制 raw 数字。

### 3.1 材质目标链（IMPR[203]）

| 层 | 对象 | 关键值 |
|---|---|---|
| 材质 | shaders `#960 TMeshMaterial` | `MaterialPasses → #958`；`AutoSubstitutions = None` |
| Shader | `#958 TShaderDescriptor` | `FileName = CommonData:/Shader/Cg/Cadre.cg`；`_ShortDatabaseName = ShaderDescriptor_CartoucheText3DBordureDefined`；`RenderState → #77 TObjectEvaluable`；`AllowedVertexTypes = [IMPR[44] → TVertex__Position_3f__Color0_col32__Color1_col32__TexCoord0_2f__TexCoord1_2f]` |
| RenderState | `#77 TObjectEvaluable` → `#75 TNonTextureGroupRenderState` | AlphaBlend `1_Add_InvSrcAlpha`；ColorBlend `1_InvSrcAlpha`；ZTest No；ZWrite No；Culling No；HighPrecision Yes；ColorWrite All；FillMode Auto；StencilTest No |
| 同文件 UI 材质 | `#71 TMeshMaterial` / `#74 TMeshMaterial` | → `#70 TShaderDescriptor`（`ShaderDescriptor_Cadre`）/ `#72 TShaderDescriptor`（`ShaderDescriptor_Cadre_Additif`），同为 `CommonData:/Shader/Cg/Cadre.cg` |

- `#960`、`#71`、`#74` 都走 `Cadre.cg`，说明 “cadre（框）” 是同一类 shader；山名用的版本是 **CartoucheText3DBordureDefined + Compensate3DPostProcess** 变体。
- 全 2,664 文件扫描：三条材质 import 路径各只用 1 次（everything 203 / userinterface 33 / 34）。
- 同 shaders.ndfbin 还有 `$/M3D/Shader/MaterialText_CartoucheText3D`（#959）与 `MaterialText_CartoucheText3DBordureDefined`（#961，与 #960 共用 #958 pass）——**都不在 everything 的 IMPR 树里**，要新增 import 路径才能引用。

### 3.2 userinterface 的 UI drawer 上下文

- `#33` / `#34` 与 `TUIDrawer_Deprecated #32` 共享 **#31 TUIRenderLayersManager_Deprecated**（top=True，EXPR `$/UserInterface/UIRenderLayersManager`）：`RenderLayerArray` raw 31 → `IMPR[31]` `$/M3D/Scene/Scene_2D_Interface/ArrayUI` → scene #805 `TRenderLayerArray`；入边 3（#32/#33/#34）。
- userinterface 同族还包括 `TUIUniformDrawer`、`TUIUniformAntiAliasedDrawer`、`TUITextureDrawer`、`TUIVideoDrawer`、`TUIDistortTextureDrawer`、`TUICommonChronoDrawer`、`TUIDrawer_Deprecated` 等（都是 top=True、EXPR `$/UserInterface/...`）。
- EXE 中 `UICadreDrawer` 的字符串命中只有类名/字段名/模板 RTTI（如 0x19dd1c8 是 TMountainLabelDescriptor 的字段名 `UICadreDrawer`，0x19eeea0 是类名 `TUICadreDrawer`）；**没有** `$/UserInterface/UICadreDrawer` 的 ASCII/UTF-16 字面量。EXE 的 NDF 文件列表里有 `UserInterface.NdfBin`（VA 0x193e6bc），说明该文件在加载表中，但具体 UI 查找机制未反到。

---

## 4. EXE 静态证据

### 4.1 类、注册、vtable、RTTI

| 项 | 值 |
|---|---|
| 类名串 | `0x19eeea0` `TUICadreDrawer`（RTTI 名串 `0x1f5a1f8` `.?AVTUICadreDrawer@Eugen@@`） |
| 类描述符全局 | `[0x205847c]` |
| lazy-init | `0xf836b0`：call `0x529250` 分配 `0xac` B；call `0x54f140(this, name 0x19eeea0, ctor 0xf84700, size 0x14, base [0x2011cd4]=TBaseClass, 0)` |
| 注册 wrapper | `0xf84d40` → `0xf84d41 call 0xf836b0`；随后以 `0x56d3c0` 注册字段函数 `0xf85030` |
| 对象大小 / 构造器 | **0x14** / `0xf84700`：`0x556f90` 分配 0x14 → `0x54ec90` 基类 ctor → vptr `[esi]=0x19eecf0` → 清 `[esi+0xc]=[esi+0x10]=0` |
| deleting dtor | `0xf82dc0`：先减/放 `[esi+0x10]`（RLM），再 `[esi+0xc]`（CartoucheMaterial），再 `0x550380` |
| vtable | `0x19eecf0`，**10 项**：`0xf82dc0`(dtor), `0x5690b0`, `0xe50a50`(类描述符 getter：`mov eax,[0x205847c]; ret`), `0x557690`, `0x55ab50`, `0x55ac80`, `0x530b30`, `0x5a0f10`, `0x55d5d0`, `0x563b90`；下一 dword `0x19eed18=0x1c0711c` 是别类的 COL |
| RTTI | TD `0x1f5a1f0` / COL `0x1c070bc` / CHD `0x1c070d0`；base 列表 7 项（含自己）：TUICadreDrawer, TBaseClass, TAbstractBaseClass, TWeakAndRefCountableWithVirtualDestructor, TWeakAndRefCountable, TSafeCountable, TClassWithVirtualDestructor |

- 10 项 vtable 里只有 `[0]` deleting destructor 与 `[2]` class getter 能直接对应；其余地址（0x5690b0、0x557690…）也出现在 TLabelDrawer / TMountainLabelDescriptor 等的 vtable 同一位置，是基类通用方法。**没有本类专属 Draw 虚函数**。
- 无 IExecutor：RTTI 基链不含 IExecutor，vtable 里没有 IExecutor 副表 / tick。

### 4.2 字段注册（2 条，覆盖全部声明属性）

`0xf85030`：

| 字段名串 | 字段 | 偏移 | type ctor |
|---|---|---:|---|
| `0x19eeeb0` `CartoucheMaterial` | pid 1493 | +0x0c | `0x6f18d0` → `0x5658a0` 加到类描述符 |
| `0x19d15c0` `RenderLayersManager` | pid 1494 | +0x10 | `0xe51100` → `0x5658a0` 加到类描述符 |

### 4.3 外框 helper `0xf83b60`（全 EXE 只有 1 个调用点）

- 全 `.text` 的 `E8 rel32` 扫描：`call 0xf83b60` **只有 `0xe7fd7d` 一处**，位于 `TMountainLabelInstance::update 0xe7f9e0`；不在任何 vtable，也没有数据指针指向它。
- 调用点 6 个参数（逆序 push）：arg1=&SymbolSize（descriptor+0x38）、arg2=float SymbolBorderSize（descriptor+0x44）、arg3=[TextStyle+0x28] 的指针、arg4=&局部 char 缓冲（先写 “AAA”）、arg5=`0xe63130` 的返回值（esi，index 候选）、arg6=&matrix。
- helper 读 `[this+0xc]`/`[this+0x10]`（CartoucheMaterial / RLM）；用 `0xf7edd0`（ecx=RLM，参数 index、[0x201dff0]、material、4）→ `0xf7edf0` 取/懒建 index 的三角形袋。
- 几何：`SymbolSize.x`、`.y` 与 `SymbolBorderSize + 2.0`；`1.0/0.5/-1.0/2.0` 常量与 `sqrt`；6 顶点、0x19eee8c 的 18 字节索引表（6 三角形）；`SymbolSize.z` 未见读取。
- arg3+3 与 arg4+3 均为 0 → 直接跳 `0xf84510` 不画。两个参数的确切语义未定名。

### 4.4 构造 / 析构摘要

- ctor `0xf84700`：`0x556f90` 分配 0x14 → `0x54ec90` 基类构造 → `[esi]=0x19eecf0` → 清 `[esi+0xc]`、`[esi+0x10]` → 返回。两字段初始为空（未填 → 引擎读到的 null 候选）。
- deleting dtor `0xf82dc0`：vptr 设回 `0x19eecf0`；对 `[esi+0x10]`（RLM）与 `[esi+0xc]`（CartoucheMaterial）分别做 refcount 减 2/释放（`0x54e370`）的弱引用计数指针逻辑；`0x550380` 基类析构；按 flag 释放。释放顺序 **先 +0x10 再 +0xc**。

### 4.5 userinterface 的 #33/#34 有没有被消费？

未定位。证据是：全 41 个 userinterface 对象 0 条 OREF 入边；EXE 无该 EXPR 路径字面量；全 2,664 个 NDF 无 import 指向该路径。仅知 `UserInterface.NdfBin` 在 EXE 的 NDF 文件列表里。可能由某处按 EXPR 路径的 UI 注册表/脚本查找，或为旧数据；**不能凭静态证据判活/判死**。已列为 T-UICADRE-03 的实测项。

---

## 5. 怎么用 / 怎么改

### 5.1 定位

1. **不是 `/unit` 可达**：T-34 #19914 闭包 295 对象 / 420 边 ∩ 本类闭包 2 对象 = 0；不要在单位模块表 / `TApparenceModelModuleDescriptor` / Depiction 链里找。
2. 在全局对象表按类 `TUICadreDrawer` 或 id `#113605` 打开；或从 `TMountainLabelDescriptor #113604` 的 `UICadreDrawer` 字段进入。
3. #113605 无名字、无 EXPR 路径，不能按名字搜。另 2 个实例在 `userinterface.ndfbin`，可按 `$/UserInterface/UICadreDrawer`、`$/UserInterface/UICadreDrawerAdditif` 找。

### 5.2 安全、独立的改法

| 目的 | 改哪里 | 现值 → 建议 | 说明 / 风险 |
|---|---|---|---|
| 改山名外框材质 | `#113605.CartoucheMaterial` raw slot | 203 → 279 / 48 / 51 等 everything 内 TMeshMaterial slot | #113605 独占（1 入边），可直接改；必须保留 import raw slot/IMPR 树；材质兼容性未证；**不要写旧 TRAN 名** |
| 改外框渲染层 | `#113605.RenderLayersManager` | #113599 → clone `g_rlm` | 共享件（2 入边），先 clone 再改 g_rlm 的字段；clone 是否被初始化未证 |
| 改外框大小/粗细 | `#113604.SymbolSize` / `SymbolBorderSize` | (15,13,0)→(30,26,0)；1.0→4.0/0.0 | 这是 descriptor 字段，**不是本类字段**；见 T-MOUNTAIN-04 |
| 改 UI 外框材质（未证是否生效） | userinterface `#33` / `#34` 的 `CartoucheMaterial` | raw 33→19 / raw 34→21（同文件 TMeshMaterial） | 先备份；**不要拿 everything 的 203 填进 userinterface**；改了可能毫无表现（是否 live 未证） |
| 改 UI 渲染层（未证） | `#31` 的 RenderLayerArray | raw 31 → 29 / 30 / 28 等 | #31 被 #32/#33/#34 共享（3 入边），改一处会影响 3 个 UI 对象 |

### 5.3 共享件 clone 配方

- **隔离外框与文字**：clone `#113605 → g_cadre`（2 字段原样），把 `#113604.UICadreDrawer` 从 #113605 改指 g_cadre；之后只改 g_cadre。`#113605` 是 `top=False` 的普通引用对象，克隆后仍应能被 descriptor 的 OREF 找到（未实测）。
- **隔离渲染层**：先 clone `#113599 → g_rlm`，把 `#113605.RenderLayersManager` 改指 g_rlm，再改 g_rlm 的 RenderLayerArray/Camera。**不要**直接改 #113599：它会被 `TLabelDrawer #113596` 用于城市/山文字（2 入边）。
- **不要**为了隔离去 clone `#113604` 顶层描述符（顶层发现机制未知，见 T-MOUNTAIN-07）；优先只用 `#113604.SymbolSize/SymbolBorderSize`（山名独享）。
- **UI #33/#34**：它们是 top-level、靠 EXPR 名字找到的对象，clone 出一个新对象不会自动有 EXPR 路径；优先备份后原地改，或在 `userinterface.ndfbin` 内改动后观察。

### 5.4 写回注意事项

- `CartoucheMaterial`：`0x09+0xAAAAAAAA` 的 import 引用，**写 raw u32 slot 并维护 IMPR 引用树**；不要写 `@id`、不要写 `n.trans[…]` 的旧显示名。
- `RenderLayersManager`：ObjectReference，写对象 id / `@` 引用；目标必须在同一文件（everything → #113599；不能指到 userinterface #31）。
- `NdfEditor.set_scalar` / 表编辑器对 import 字段显示的 `tran:` 值是 display-only，不能当 import 用（E-001）。改前备份 `everything.ndfbin`（或 `userinterface.ndfbin`）；改后回归城市名/山名/UI。

---

## 6. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 状态 | 内容 | 判读 |
|---|---|---|---|
| **T-UICADRE-01** | not_run | 备份 everything；只把 `#113605.CartoucheMaterial` raw 203 改成 everything 内另一个 TMeshMaterial slot（先 279 `MaterialText_Stroke`、再 48、51）；固定镜头看山名外框；必要时同时把 `#113604.SymbolBorderSize`→4.0、`SymbolSize`→(30,26,0) | 外框变化 → 材质生效且 helper 读 +0xc；不变/崩溃 → 材质/顶点格式不兼容或 helper 分支未走 |
| **T-UICADRE-02** | not_run | 备份；clone `#113605→g_cadre`，`#113604.UICadreDrawer=g_cadre`，确认正常；改 g_cadre.CartoucheMaterial 看是否只山名变化。再 clone `#113599→g_rlm`，`#113605.RenderLayersManager=g_rlm`，改 g_rlm.RenderLayerArray（201→247/251 候选）看外框是否单独换层、文字不变 | clone 后正常 → 指针隔离成立；clone 后不画 → 克隆未初始化；文字同变 → 共享 RLM 仍生效 |
| **T-UICADRE-03** | not_run | 备份 userinterface；只改 `#33.CartoucheMaterial` 33→19 或 `#34` 34→21；主菜单/部署/战局 HUD 各处截图对比；恢复后再试改共享 #31 | 有任何 UI 框变化 → #33/#34 被消费；全套无变化 → 可能未消费/旧数据（不得直接判死，需更多界面） |
| **T-UICADRE-04** | not_run | 与 T-MOUNTAIN-04 联测：外框可见后，clone g_rlm 并改其 Camera raw 3→另一可用相机，看外框投影是否单独变化；观察外框是否随 FadeTime alpha 淡入淡出 | 随文字 alpha/相机动 → 同管线；不动/消失 → Camera 只对文字袋或克隆未初始化 |

---

## 7. 坑（Pitfalls）

1. **E-001 重灾区**：`schema_reference` 的 sample `TRAN SFX_Tir_CanonAP_1_Instant_01` 是 `n.trans[203]` 的误读；`IMPR[203]` = `$/M3D/Shader/MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess`。不要按旧 TRAN 名做语义或写回。
2. **SymbolSize/SymbolBorderSize 不在本类**：它们在 `TMountainLabelDescriptor #113604`（native +0x38/+0x44），是 helper 的参数；本类只有 2 个引用字段。
3. **两个文件的 id 体系不同**：everything class 260 / prop 1493–1494 / 实例 #113605；userinterface class 12 / prop 21–22 / 实例 #33/#34；IMPR slot 也是文件局部的（203 vs 33/34）。
4. **不是模块**：T-34 闭包交集 0；全库无 unit/module 指向本类；全 VFS 仅 3 个实例。
5. **#113599 共享 2 入边**（#113596 + 本类）：改它的 RenderLayerArray/Camera 会同时动城市/山文字与山外框；隔离要 clone + 重指。
6. **无自己的 Draw 虚方法**：helper `0xf83b60` 是自由函数，全 EXE 只有 `0xe7fd7d` 一处调用（TMountainLabelInstance update）；别在 vtable 里找绘制方法。
7. **别混外框与文字描边**：`CartoucheMaterial`（Cadre.cg）≠ `TTextStyle.Stroke/ColorStroke`；`SymbolBorderSize` 只进 helper，不是字体描边。
8. **字段类型两种**：`CartoucheMaterial` 是 import（0x09+0xAAAAAAAA，raw u32 slot + IMPR 树），`RenderLayersManager` 是 ObjectReference（id/@）——写回路径不同。
9. **UI #33/#34 ≠ #113605**：不同文件，不共享 #113599；UI 用 #31 TUIRenderLayersManager_Deprecated（3 入边：#32/#33/#34）。
10. **UI #33/#34 无 OREF 入边、EXE 无路径字面量**：是否 live 未证；别假定改了必有效。
11. **everything IMPR 有 Calque_LabelCartouche（slot 247/251）却未被 #113599 用**：它的 RenderLayerArray 是 `LayerArray_Labels`（201）；不要按名字自行改指，未证。
12. **native 大小 0x14**：只有 vptr + 2 个指针字段，无 name/debug 字段；不要强加别的字段。
13. **0x19eee8c 是 18 字节索引表**（6 顶点/6 三角形），不是字符串/字段。
14. **同名 `RenderLayersManager` 偏移不同**：本类 +0x10，TLabelDrawer +0x14；不要套用。
15. **三条材质 import 各只用 1 次**：改 shaders #960/#71/#74 的目标对象只影响对应唯一引用；但改 slot/路径本身仍需维护 IMPR 树。

---

## 8. 未知 / 待验证

1. **userinterface #33/#34 的消费者 / 是否 live**：无 OREF 入边、无 EXE 路径字面量；仅 `UserInterface.NdfBin` 在加载列表。若活，绘制是否走同一 helper？全 EXE 0xf83b60 只被山名 update 调，故 UI 若用必走别的路径（或未用）。
2. **0xf83b60 的 arg3/arg4 语义**：arg3 来自 `[TextStyle+0x28]` 的指针、arg4 是局部字符缓冲（有 “AAA” 字节）；helper 用 `[arg+3]` 判空。它们可能承载字符串/颜色/格式选项，未定名。
3. **完整几何**：只逆到 6 顶点 / 18 索引、`SymbolSize.x/y + (SymbolBorderSize+2.0)`、常量与 sqrt；框角半径/UV/颜色、0xf7edd0 返回对象的关系未全解。
4. **替代材质的兼容性**：C++ 期望的材质类型（TMeshMaterial？）、`0xf7edd0` 的 arg4=4 含义、换成别的 TMeshMaterial 是否崩/是否必须 Cadre.cg 的顶点布局，未测。
5. **外框显隐**：`SymbolBorderSize=0` 是否能隐藏外框、`SymbolSize.z` 是否永不参与、改 #113605 是否会影响山名文字除渲染层外的行为，未测。
6. **clone 行为**：`#113605`/`#113599` 克隆后引擎是否正常初始化/使用，`deep_clone` / 对象导入工具是否支持本类，未证。
7. **LayerArray 选择**：为何是 `LayerArray_Labels` 而非 `Calque_LabelCartouche`（IMPR 247/251 存在）；是遗留还是别的索引机制，未证。
8. **Additif 语义**：UI “UICadreDrawerAdditif” 的加法混合变体与正常版的差别、调用时机，未测。

---

## 9. 来源与复算

**数据 / 文档**

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_ERRATA.md` E-001（0x09+0xAAAAAAAA = IMPR import）。
- `data/reports/schema_reference.json` → `TUICadreDrawer`（objects=1，2 props，used=1/total=1/fill=1.0；samples 的旧 TRAN 名为误显示）。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN）。
- `data/reports/vfs_index.json`（`pc\ndf\nonpatchable\misc\userinterface.ndfbin`：`131544\NDF_Win.dat`，size 2227）＋ `data/orig/NDF_Win_131544.orig` 解包的 2,664 个 `.ndfbin` 全扫（0 失败）。
- `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70…ECDE`，imagebase 0x400000）pefile + capstone 只读；脚本 `%TEMP%\uicadre_exe*.py`、`uicadre_cadre_full.py`、`uicadre_consts.py`。
- `docs/NDF_DATA_GRAMMAR.md` §1；`docs/UNIT_SCHEMA.md` L564；`docs/modules/00-overview.md`（raw÷74.2857 只用于单位属性；本类无浮点属性）；`docs/UNIT_AUTHORING_GUIDE.md`（无本类）；`docs/modules/03-visual.md`（无本类）。
- 同簇深档：`TMountainLabelDescriptor`（batch41）、`TLabelDrawer`、`TLabelRenderLayersManager`、`TCityLabelDescriptor`、`TTextStyle`、`TParagraphStyle` 等。
- 社区代码：`archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99；`DocumentReader.h` L35–36/L52；`ReferenceTree.h` L88–117。
- 社区文档搜索：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/*.md` 与 `archive/research/rd_mod-src` 搜 `TUICadreDrawer / UICadreDrawer / CartoucheMaterial / Material_Cadre / Cadre.cg` → **0 命中**。
- `web_search` 2026-12-22（`"TUICadreDrawer" Wargame Red Dragon`、`"UICadreDrawer" Wargame NDF`、`"CartoucheText3DBordureDefined"`、`"Material_Cadre_Additif" Wargame`、`Wargame Red Dragon NDF "CartoucheMaterial"`、`Eugen NDF "Cadre.cg" shader`）→ **无直接命中**，仅通用 Wargame 页面/无关结果。

**复算脚本（只读，`%TEMP%`）**

- `uicadre_probe.py`：everything 类/字段/实例/IMPR/EXPR/入边/闭包 + userinterface 实例全值。
- `uicadre_probe2.py`：userinterface 15 类/41 对象/全部 EXPR/IMPR 值 + 三类 Cadre/Cartouche 材质跨文件解析。
- `uicadre_shaders.py`：shaders.ndfbin 材质目标链（#71/#74/#960）。
- `uicadre_exe1.py` … `uicadre_exe4.py`：RTTI/vtable/类注册/xref/字符串。
- `uicadre_cadre_full.py`、`uicadre_consts.py`：helper 0xf83b60 全反汇编、调用点参数、float 常量。
- `uicadre_scanall.py`（2,664 文件 10.4 s，0 错误）、`uicadre_scan2.py`（Cadre/Drawer 类名/属性）、`uicadre_scan3.py`（EXPR/IMPR 路径，9.8 s）、`uicadre_scan4.py`（三个材质 import 使用数，6.6 s）、`uicadre_imprslots.py`（everything 的 50 个 /Shader/ slot 与各目标类型）。

**核心数字**：everything 375 类 / 126,019 对象 / 1,996 属性；本类 class 260、1 实例 #113605（top=False）、2 属性、2/2 fill、1 条 OREF 入边（#113604.UICadreDrawer）、1 条 OREF 出边（→#113599）、1 条 import（203）、闭包 2 对象 / 1 边；#113599 入边 2；全 VFS 3 实例 / 2 文件；userinterface 15 类 / 41 对象 / 2 实例；EXE class desc `[0x205847c]`、lazy-init `0xf836b0`、ctor `0xf84700`、size 0x14、vtable `0x19eecf0`、字段注册 `0xf85030`、helper `0xf83b60` 唯一调用点 `0xe7fd7d`。
