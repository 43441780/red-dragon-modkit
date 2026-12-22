# TGfxDescriptorTexte · 图形描述符文本（光标信息 3D 文字）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-gfxtexte` · 状态 **needs_test** · 置信度 **确定**（结构/计数/取值是只读全量复核；运行期用途与 2 个可疑 token 为推断，见 §7）
> 机器可读版：[`data/modules/deep/TGfxDescriptorTexte.json`](../../../data/modules/deep/TGfxDescriptorTexte.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类 / 1,996 属性 / 30,258 top / 30,362 字符串 / 16,219 TRAN / 602,046 次属性使用）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785…82ECDE`，imagebase `0x400000`，只读 pefile+capstone）及其它 ndfbin（scene/shaders/fonts/gamefx/typefaces，经 `core/game_data.py` 只读叠加 VFS）。**未启动游戏、未改 NDF。**

## 0. 一句话

**全库唯一的 3D 文字样式描述符 `#115038`**：`_ShortDatabaseName='Affichage_Info_Curseur'`（法语“光标信息显示”），只被全局根 `TWorldInterface #115030.GfxAffichageInfoCurseur` 一条引用指向；它自己带 `Color`、`FontSize`、`Camera`、`Calque`、`MeshMaterial`、`FreeTypeGenerator`，并指向全库共用的 `TGFxInstanceDirectRenderHandler #18548`（`Scene=M3D`）。**它不存文案、没有坐标/时长、不是单位模块**；T-34 与全部 4,846 个单位根都不可达。

| 问题 | 结论 |
|---|---|
| 它是什么 | `TGfxDescriptor` 族的 3D 直接渲染文字描述符（RTTI 链：`TGfxDescriptorTexte → TGfxDescriptorWithGFxInstanceDirectRenderHandler → TGfxDescriptor`；运行期实例类 `TGfxInstanceTexte`） |
| 实例/属性 | **1 个对象**（`#115038`，class_id/class_index 305，`top=True`，无 `ClassNameForDebug`）；**9 个声明属性**，9/9 全填；无 List/Map/MapList/Blob |
| 谁引用它 | 全库**只有 1 条入边**：`TWorldInterface #115030.GfxAffichageInfoCurseur`（prop 1655，EXE 偏移 **+0x78**）→ `#115038`；`TWorldInterface` 自身 0 入边、17 属性、top=True |
| 它引用谁 | ObjectReference **只 1 条**：`GFxInstanceDirectRenderHandler → TGFxInstanceDirectRenderHandler #18548`。其余是 4 个 TRAN token：`Camera`、`Calque`、`MeshMaterial`、`FreeTypeGenerator`；另有 `VisibilityRange` 也是 TRAN |
| 资源 token | `VisibilityRange=278 Calque_DebugInfo_Line`；`Camera=3 DefaultWorld`；`Calque=234 Fx_APShellOnWaterUnit`；`MeshMaterial=279 MeshMaterialLoS`；`FreeTypeGenerator=280 IntrinsicOperatorAnd`。**后两者中 MeshMaterialLoS 能在 shaders 命中真实 TMeshMaterial，Calque/FreeTypeGenerator 对不上目标类型，见 §2.1** |
| 共享 | 本对象不被共享（入度 1）；下游 **#18548 被 5 类 47 个描述符共用**（InfoPanel 25 + Path 13 + PathZonePortee 4 + DebugLabel 4 + Texte 1），**不能原地改** |
| 单位可达 | **0**。T-34 `#19914` BFS 295 对象 ∩ 本类 = 0；全部 4,846 个单位根闭包并集 94,448 ∩ 本类 = 0；`data/editor/project.json` 无 115038；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类 |
| 最大坑 | ① 只能从全局 `TWorldInterface` 进入，`/unit` 找不到；② `VisibilityRange` 是 token 不是射程；③ `_ShortDatabaseName` 的 schema sample `29734` 是 STRG 下标；④ Color32 通道序 BGRA/RGBA 有冲突；⑤ `Calque`/`FreeTypeGenerator` 的值看起来不像有效目标；⑥ `Decalage2D/3D` 是 EXE-only，严格 NDF 写不了 |

## 1. 全量数据画像

### 1.1 类声明与全部属性

- 类索引 **305**（`n.classes[305] == 'TGfxDescriptorTexte'`）；**1 个实例** `#115038`；**9 个声明属性**（`n.properties` 中 class_id=305 的 9 条）。
- 属性全部用 1 次、1 个实例全填（9/9 = 100%）；`schema_reference.json` 的 `objects=1`、每个 prop 的 `used=1/total=1/fill=1.0` 与此一致。
- `ClassNameForDebug`：**无**；`top`：**True**。

| # | prop id | 属性 | NDF 类型 | 填充 | 本对象的值（全部值） |
|---:|---:|---|---|---:|---|
| 1 | 1677 | `VisibilityRange` | TransTableReference | 1/1 | `TRAN[278] Calque_DebugInfo_Line` |
| 2 | 1678 | `_ShortDatabaseName` | TableString | 1/1 | `STRG[29734] Affichage_Info_Curseur` |
| 3 | 1679 | `GFxInstanceDirectRenderHandler` | ObjectReference → TGFxInstanceDirectRenderHandler | 1/1 | `#18548` |
| 4 | 1680 | `Color` | Color32 | 1/1 | `(0, 0, 255, 255)` |
| 5 | 1681 | `FontSize` | UInt32 | 1/1 | `14` |
| 6 | 1682 | `Camera` | TransTableReference | 1/1 | `TRAN[3] DefaultWorld` |
| 7 | 1683 | `Calque` | TransTableReference | 1/1 | `TRAN[234] Fx_APShellOnWaterUnit` |
| 8 | 1684 | `MeshMaterial` | TransTableReference | 1/1 | `TRAN[279] MeshMaterialLoS` |
| 9 | 1685 | `FreeTypeGenerator` | TransTableReference | 1/1 | `TRAN[280] IntrinsicOperatorAnd` |

> schema_reference 的 `_ShortDatabaseName.samples=["29734"]` 是**字符串表下标**，不是明文；真实明文要 `n.strings[29734] == 'Affichage_Info_Curseur'`。本类全表只有这一个字符串，也是唯一一次出现该串。

### 1.2 唯一实例（原始 dump）

```
TGfxDescriptorTexte #115038   (class_id=305; top=True; 9 properties set; 无 ClassNameForDebug)
    VisibilityRange                 TransTableReference  TRAN[278] Calque_DebugInfo_Line
    _ShortDatabaseName              TableString          "Affichage_Info_Curseur"   (STRG 29734)
    GFxInstanceDirectRenderHandler  ObjectReference      -> TGFxInstanceDirectRenderHandler #18548
    Color                           Color32              (0, 0, 255, 255)
    FontSize                        UInt32               14
    Camera                          TransTableReference  TRAN[3] DefaultWorld
    Calque                          TransTableReference  TRAN[234] Fx_APShellOnWaterUnit
    MeshMaterial                    TransTableReference  TRAN[279] MeshMaterialLoS
    FreeTypeGenerator               TransTableReference  TRAN[280] IntrinsicOperatorAnd
```

- 全 VFS 的 12,093 个 `.ndfbin` 逐个只读解析：`TGfxDescriptorTexte` **只在 `pc/ndf/patchable/gfx/everything.ndfbin` 出现**（1 对象）；其它 12,092 个文件 0 对象。所以“全库 1 个实例”也是“全 VFS 1 个”。
- 无隐藏引用：递归扫描全库所有属性的 List/MapList/Map 值、Map 键、MapList 键，入边仍只有 1 条（见 §1.3）。

### 1.3 引用图

```
TWorldInterface #115030   (top=True; 0 入边; 17 属性; class_id 297; 0x204ba10 全局)
  ├ GfxPorteurUnderCursor   (prop 1654; EXE +0x74) → TGfxDescriptorUnderCursor #115037 (1 属性 _ShortDatabaseName='GfxPorteurUnderCursor')
  └ GfxAffichageInfoCurseur (prop 1655; EXE +0x78) → TGfxDescriptorTexte #115038   ← 本类唯一入边
        ├ GFxInstanceDirectRenderHandler → TGFxInstanceDirectRenderHandler #18548 (top=True; Scene=TRAN[1] M3D)
        │                                    ← 全库 47 条入边 / 5 类：InfoPanelEtiquette3D 25 + Path 13 + PathZonePortee 4 + DebugLabel 4 + Texte 1
        └ VisibilityRange / Camera / Calque / MeshMaterial / FreeTypeGenerator 各是 TRAN 名字（非对象图边）
```

- **入边**：1 条、1 个源对象：`TWorldInterface #115030.GfxAffichageInfoCurseur`（prop_id 1655；EXE 字段注册 @VA 0xbb97cb，字段偏移 **+0x78**，属性类型 `refptr<TGfxDescriptor>`，不是 `TGfxDescriptorTexte` 专用槽）。
- **出边**：1 条 ObjectReference：`#115038.GFxInstanceDirectRenderHandler → #18548`（`#18548` 只有 `Scene=TRAN[1] M3D`；前向闭包 1、反向闭包 110）。
- **闭包**：`#115038` 前向 2（自 + `#18548`），反向 2（自 + `#115030`）。`TWorldInterface` 前向 **18,364**（含自身，包含 `#115038` 与 `#18548`）。
- **单位**：T-34 `#19914` 前向 295 ∩ `{115038}` = 0；全部 4,846 个单位根（2,204 `TUniteAuSolDescriptor` + 2,641 `TUniteDescriptor` + 1 `TUniteDescriptorBarycentre`）前向闭包并集 94,448 ∩ = 0。
- **工程/克隆**：`data/editor/project.json`（88,661 字符）搜 `115038` / `TGfxDescriptorTexte` 均 0 命中；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类或 `#18548`。
- **top 不是根**：`#115038` 是 `top=True` 但仍有 1 条入边；真正 0 入边的根是 `TWorldInterface #115030`。

## 2. 每个字段怎么读、怎么改

NDF 层面 9 个属性都是“本类声明、对象自己写入”（NDF 没有 C++ 式继承；这个类的 9 条都列在 `PROP` 里）。下表的 C++ 类型来自 EXE 字段构造器的 RTTI，能解释 NDF 的 `TransTableReference` 其实对应**资源指针**：

| 属性 | NDF 写入 | C++ 属性类型（RTTI） | 怎么改 |
|---|---|---|---|
| `VisibilityRange` | TRAN 下标 | `refptr<TVisibilityRange>` | 不能当数值射程；clone 后试 4 / 64 等 token |
| `_ShortDatabaseName` | TableString 下标 | **未在 EXE 字段注册块出现**（编辑/导出元数据） | 改名只改身份（运行时是否用未证） |
| `GFxInstanceDirectRenderHandler` | ObjectReference | `refptr<TGFxInstanceDirectRenderHandler>` | 不要改共享的 #18548；clone 后可指 #115099/#115100 |
| `Color` | Color32 四字节 | `TPropertyFastAndDumbReadWriteField<ColorRGBA>`（其 RTTI 基类项写 ColorBGRA，见 §2.2） | 4×0–255；通道序先实测 |
| `FontSize` | UInt32 | `TPropertyFastAndDumbReadWriteField<unsigned int>` | 写整数，勿抄 TTextStyle 的 Float32 |
| `Camera` | TRAN 下标 | `refptr<TCamera>` | 保持 `3 DefaultWorld`；无已知第二合法值 |
| `Calque` | TRAN 下标 | `refptr<TRenderLayer>` | 当前 234 可疑；候选 261/262/278；非 ObjectReference |
| `MeshMaterial` | TRAN 下标 | `refptr<TMeshMaterial>` | 当前 279 命中了 shaders 的真实材质；换前先查 MaterialName |
| `FreeTypeGenerator` | TRAN 下标 | `refptr<TFreeTypeGenerator>` | 当前 280 可疑；候选 295 GlobalFreeTypeGenerator |

### 2.1 资源 token 到底对不对得上

`TransTableReference` 只是“everything.ndfbin 的 TRAN 字串下标”（NDF 文法 §1.2/§1.4）；字段的 C++ 类型却分别是 `refptr<TCamera / TRenderLayer / TMeshMaterial / TFreeTypeGenerator / TVisibilityRange>`。因此运行期大概率按名字去某资源注册表解析。本轮在其它 ndfbin 里做了对名：

| 值（everything TRAN） | 同名资源在别处是什么 | 结论 |
|---|---|---|
| `Camera = 3 DefaultWorld` | scene.ndfbin 有 3 个 `TCamera`（只有 `InitialDataRecord`，无 `_ShortDatabaseName`）；**全库 24 个类的 114 个 `Camera` 字段 114/114 都是 3** | 全局默认相机 token，一致但绑定机制未证 |
| `Calque = 234 Fx_APShellOnWaterUnit` | `gamefx.ndfbin` 中 `Fx_APShellOnWaterUnit` 是 **`TSimultaneousActionForActionCallTemplate #4837`** 的 `_ShortDatabaseName`；scene.ndfbin 的 200 个 `TRenderLayer` 无此名 | **对不上 `TRenderLayer`，最可疑** |
| `MeshMaterial = 279 MeshMaterialLoS` | `shaders.ndfbin` 的 **`TMeshMaterial #1470`**，`MaterialName='MeshMaterialLoS'`，`MaterialPasses→#1467` | **能对上真实材质**，本类最可信的资源 token |
| `FreeTypeGenerator = 280 IntrinsicOperatorAnd` | 同串在 evaluable/shaders/scene/gamefx/… 的 TRAN 池里作 `TIntrinsicCall_*` 运算符枚举名；`fonts.ndfbin` 的 6 个 `TFreeTypeGenerator` 名是 GlobalFreeTypeGenerator / TitleFont / MainFont / AsiaFont / KoreanFont / BriefingFont | **对不上 `TFreeTypeGenerator`，可疑** |
| `VisibilityRange = 278 Calque_DebugInfo_Line` | scene.ndfbin 有 3 个同名 `TRenderLayer`（#14/#238/#400），但主场景 `Scene_3D_Principale #42` 的 78 项 `RenderLayers` 里**没有它**；scene 另有 `TVisibilityRange` 类（在 `visibility.ndfbin` 56 个、gamefx 1 个、vfx_bank 2 个）却无此名 | 名字像 debug 层；按哪个系统解析未证，可能是 debug 专用或陈旧 |

> everything.ndfbin 的 TRAN 池里其实还有 `Calque_LabelText`(261)、`Calque_HighlightText`(262)、`Calque_DebugInfo_Line`(278) 等 19 个 243–262 的 `Calque_*` 名，但**全库没有对象使用它们**；`everything` 的 `Fonts`(294)/`GlobalFreeTypeGenerator`(295) 也存在但没人当 `FreeTypeGenerator` 用。这正说明 TRAN 是跨类型共享的名字池，不能只凭“名字像”判断字段解析一定成功。

### 2.2 Color 通道序

- NDF 原始四字节是 `(0, 0, 255, 255)`。`TAreaColor` 深档的 WSD 证据（`hffffe800` ↔ NDF `(0,232,255,255)`，已知为金色）得出 `Color32` 的文件字节顺序是 **B,G,R,A**；按此口径本值 = **纯红**不透明（B0 G0 R255 A255）。
- 旧 `TGfxDescriptorInfoPanelEtiquette3D` / `TTextStyle` 深档按 **R,G,B,A** 读，同一值会被叫**纯蓝**。本轮不解这个冲突，只把它列为 open question。
- 静态侧：`Color` 属性的 RTTI 模板名是 `TPropertyFastAndDumbReadWriteField<ColorRGBA>`（re_rtti L2335），但其基类项又出现 `TBasePropertyFastAndDumbReadWriteField<ColorBGRA>`（很可能是 RTTI/COMDAT 合并痕迹），不能拿类型名当通道序铁证。需要 GFXT-01 显色实测。

### 2.3 FontSize 与 TTextStyle 的差别

| | TGfxDescriptorTexte.FontSize | TTextStyle.FontSize |
|---|---|---|
| NDF 类型 | **UInt32** | **Float32** |
| 本库样本 | 14（1 个对象） | 16/18/24/19/20/14/16000/35000/40000（18 对象） |
| 模块 | 世界空间 3D 直渲文字 | 2D UI / 浮字 / 城市标签等 |
| 可否互抄 | **不能**（类/类型/量纲都不同） | |

`FontSize=14` 的单位/基准（屏幕像素、字号点、FreeType 尺寸）没有文档，也没有从实例构造器直接看到 `desc+0x4c` 的读取；见 §3.4 与 §7。

### 2.4 EXE-only 字段（NDF 不可写）

| 字段 | 偏移 | C++ 类型 | 构造器读取 |
|---|---:|---|---|
| `Decalage2D` | +0x30..+0x38 | `EugVector<float,3>`（12 B） | 读 `desc+0x30/+0x34` 两个 float，`cvttss2si` 成 int ×3 组写到实例 +0x50..+0x64 → 2D 偏移 (x,y) |
| `Decalage3D` | +0x3c..+0x44 | `EugVector<float,3>`（12 B） | 读 `desc+0x3c/+0x40/+0x44` 三个 dword，复制 ×3 组写到实例 +0x68..+0x88 → 3D 偏移 (x,y,z) |
| 基类 `SousElements` | +0x18（TGfxDescriptor） | MapList | 本对象 NDF 未写；本类 schema 不声明 |
| 基类 `InvisibleAtStart` | —（TGfxDescriptor 字段注册 @0x95f86f） | Bool | 本对象 NDF 未写；本类 schema 不声明 |

- 这两个 `Decalage*` 不在 `n.properties` 中，`Decalage2D` / `Decalage3D` 在全库 1,996 条属性里 0 条；唯一对象 0 个设置。**严格 NDF schema 不能写**；`0x96df00` 构造器默认把 +0x2c..+0x60 清零，所以默认 (0,0,0)。
- 字段注册 `0x970b50–0x970c20` 一共 8 个字段：`Color` +0x48、`FontSize` +0x4c、`Decalage3D` +0x3c、`Decalage2D` +0x30、`Camera` +0x50、`Calque` +0x54、`MeshMaterial` +0x58、`FreeTypeGenerator` +0x5c。NDF 的 9 个 = 这 8 个里的 6 个（去掉两个 Decalage）+ 基类的 `VisibilityRange` + `_ShortDatabaseName` + `GFxInstanceDirectRenderHandler`（部分来自 WithGFx 基类）。
- 同批 `TGfxDescriptorRuseChrono` 深档当时只写到“0x970b50 起是 Color / FontSize / Decalage3D / Decalage2D”；本轮把同一函数追到 `0x970c20 ret`，确认还有后 4 个字段。

## 3. EXE 静态证据（只读）

> 全部来自 `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785…82ECDE`，imagebase `0x400000`）；pefile 2024.8.26 + capstone 5.0.7；VA=绝对地址。**未启动、未改 EXE。**

### 3.1 类、构造函数、RTTI

- RTTI：`re_rtti.txt:5783` `.?AVTGfxDescriptorTexte@Eugen@@`（TD `0x1e8f028`，vtable `0x1991a58`）；`re_rtti.txt:5893` `.?AVTGfxInstanceTexte@Eugen@@`（TD `0x1e8f050`，vtable `0x1992f24`）。
- 类名串 `TGfxDescriptorTexte` @VA `0x1991a90`，xref 唯一 `0x96a923`。
- 类工厂（入口 `0x96a8c0`；关键段 `0x96a8e0–0x96a963`）：base `[0x202d468]`（`TGfxDescriptorWithGFxInstanceDirectRenderHandler`，其工厂 `0x96aad0`，base `[0x202cdec]=TGfxDescriptor`）；ctor `0x96df00`，size `0x64`，name `0x1991a90`；结果存 `[0x202d450]`。
- 构造器 `0x96df00` 清零 `[esi+0x2c]..[esi+0x60]`，写 vtable `0x1991a58`。本类的 3 层 RTTI 链（自解）：`TGfxDescriptorTexte → TGfxDescriptorWithGFxInstanceDirectRenderHandler → TGfxDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。
- `TGfxInstanceTexte` 的 RTTI 链：`TGfxInstanceTexte → TGfxInstanceDirectRender → TGfxInstance → TSynchronisationItem3DWithProperties → TSynchronisationItem3D → …`（说明它是直接渲染实例，不是普通 GFx 标签实例）。

### 3.2 字段注册（0x970b50）

类注册代码 `0x96f80d` push `0x970b50` 到注册器；函数加载 `[0x202d450]` 后对每个字段 `push name → ctor → 0x5658a0`：

| 字段 | 偏移 | name 字符串 xref | 字段 ctor | RTTI 类型（解 vtable→COL→TD） |
|---|---:|---:|---:|---|
| `Color` | +0x48 | 0x970b5b | 0x6dd270 | `TPropertyFastAndDumbReadWriteField<ColorRGBA>`（其 base[1] 为 `<ColorBGRA>`） |
| `FontSize` | +0x4c | 0x970b74 | 0x5447e0 | `<unsigned int>` |
| `Decalage3D` | +0x3c | 0x970b8d | 0x544c60 | `<EugVector<float,3>>` |
| `Decalage2D` | +0x30 | 0x970ba6 | 0x544c60 | `<EugVector<float,3>>` |
| `Camera` | +0x50 | 0x970bbf | 0x6e7ec0 | `<refptr<TCamera>>` |
| `Calque` | +0x54 | 0x970bd8 | 0x6a7810 | `<refptr<TRenderLayer>>` |
| `MeshMaterial` | +0x58 | 0x970bf1 | 0x6f18d0 | `<refptr<TMeshMaterial>>` |
| `FreeTypeGenerator` | +0x5c | 0x970c0a | 0x6f1850 | `<refptr<TFreeTypeGenerator>>` |

名字字符串 VA：`Color=0x195a0e4`、`FontSize=0x19781a4`、`Decalage3D=0x1991aa4`、`Decalage2D=0x1991ab0`、`Camera=0x193b5cc`、`Calque=0x1970948`、`MeshMaterial=0x196aa48`、`FreeTypeGenerator=0x1969958`。函数在 `0x970c20 ret` 结束（后一个 `0x970c30` 是另一类的 `BinderEffets`）。

**基类注册**：

- `TGfxDescriptor` @`0x95f837–0x95f85f`：`SousElements` +0x18（ctor 0x94e680）、`VisibilityRange` +0x14（ctor 0x72e130 → `<refptr<TVisibilityRange>>`）、`InvisibleAtStart`（name push 0x95f86f）。**没有 `_ShortDatabaseName`**。
- `TGfxDescriptorWithGFxInstanceDirectRenderHandler` @`0x970c60–0x970c81`：`GFxInstanceDirectRenderHandler` +0x2c（ctor 0x9645d0 → `<refptr<TGFxInstanceDirectRenderHandler>>`；name VA 0x19922f4）。

### 3.3 vtable slot 10 与 `TGfxInstanceTexte` 构造器

- vtable `0x1991a58` 共 14 个文本槽（0x968bb0 / 0x5690b0 / 0x973160(get class desc) / 0x557690 / 0x55ab50 / 0x55ac80 / 0x530b30 / 0x95a560 / 0x55d5d0 / 0x563b90 / **0x972430(slot10)** / 0x5128e0 / 0x961c60 / 0x962640）。
- slot 10 `0x972430`：分配 `0x90` 字节，`call 0x9770f0`；0x9770f0 写 `vtable 0x1992f24`（`TGfxInstanceTexte`），其调用 xref 唯一 `0x972484`。
- 构造器 `0x9770f0` 对描述符的读取：
  - `0x977143` 读 `desc+0x48`（`Color`）→ 写 `inst+0x38/+0x3c/+0x40`（三份颜色）。
  - `0x9771b1` 读 `desc+0x30`、`desc+0x34`（`Decalage2D` 的 x,y）→ `cvttss2si` → 写 `inst+0x50..+0x64` 三组 int。
  - `0x9771d7..0x977210` 读 `desc+0x3c/+0x40/+0x44`（`Decalage3D`）→ 写 `inst+0x68..+0x88` 三组。
  - **没有**直接读 `desc+0x4c`（FontSize）、`+0x50`（Camera）、`+0x54`（Calque）、`+0x58`（MeshMaterial）、`+0x5c`（FreeTypeGenerator）。这些字段的运行期读取点未定位（见 §7）。

### 3.4 `TWorldInterface.GfxAffichageInfoCurseur` 的注册

- `TWorldInterface`：类名 `TWorldInterface` @VA `0x19b9ec4`，xref `0xbb40f3`；工厂 `0xbb40e0–0xbb4133`（ctor `0xbb7700`）；class 全局 `[0x204b800]`，实例全局 `[0x204ba10]`。
- 字段注册块（@`0xbb9633` 附近；字段名 string `0x19b9fd4`）：
  - `0xbb97ae push 0x74` / `0xbb97b2 push 0x19b9fbc ('GfxPorteurUnderCursor')` → `0x94ea00`（`refptr<TGfxDescriptor>`）→ #115037。
  - `0xbb97c7 push 0x78` / `0xbb97cb push 0x19b9fd4 ('GfxAffichageInfoCurseur')` → `0x94ea00`（`refptr<TGfxDescriptor>`）→ #115038。
  - 两者是 TWorldInterface 的末两个字段（prop 1654 / 1655）。属性构造器 0x94ea00 的 RTTI 是 `<refptr<TGfxDescriptor>>`——槽位是基类指针，不是 `TGfxDescriptorTexte` 专用。
- 读取点：`[0x204ba10]` 的 19 个代码引用点逐一看过 ±0x50 字节，未见读取 `+0x78` 的指令；`[0x204b800]` 的 8 个 xref 都是类工厂/构造/注册/类 getter。**运行期谁读这个槽、何时读，未定位**（可能经通用反射/缓存）。不要因为 `TWorldInterface` 有字段就断言 engine 每帧从它取指针。
- `GfxAffichageInfoCurseur` / `GfxPorteurUnderCursor` 以外的 15 个 TWorldInterface 字段：`World3D=TRAN[0] $`、`HelperVisibility→THelperVisibility #18559`、`Damage`、`AcknowHQ`、`DeadUnit`（Map）、`PositionEventsManager=TRAN[273] LayerArray_UIDebug`、`VisibilityRangeZooms→TVisibilityRangeContainer #115031`、`PlayEventMessageSounds=True`、`SoundAndMusicSwitchDescriptor→#18514`、`PathDrawingManager→#115032`、`FeedbackTextManager→#115033`、`SelectionFeedbackManager→#115034`、`ProductionFeedbackManager→#115035`、`ScriptZoneManagerDescriptor→#115036`、`HudSoundManager→#18436`。别把本类字段与相邻的 #115033–#115036 混用。

## 4. 共享、克隆与怎么用

### 4.1 共享对象

| 对象 | 入边 | 说明 |
|---|---:|---|
| `#115038 TGfxDescriptorTexte` | 1 | 本类唯一对象；**不共享**（1 个源：TWorldInterface） |
| `#18548 TGFxInstanceDirectRenderHandler` | 47 | 5 类共享（InfoPanel 25 + Path 13 + PathZonePortee 4 + DebugLabel 4 + Texte 1）；`Scene=TRAN[1] M3D`，top=True。**绝不能就地改** |
| `#115030 TWorldInterface` | 0 | 全局根（top=True，17 字段）；**不是单位模块**，改它的字段是全局行为 |
| TRAN 名字池 | — | 全局共享；`DefaultWorld` 被 24 类的 114 个 `Camera` 字段使用；改 TRAN 文本会波及其它消费者，不要用改字符串做实验 |

另两个零入边 `TGFxInstanceDirectRenderHandler` 备用件：`#115099`（Scene=TRAN[1] M3D）、`#115100`（Scene=TRAN[192] Fx_Deplacement_Boat_Front）。它们没有 NDF 使用者，最适合做“换 handler”实验的目标；不要直接改 `#18548`。

### 4.2 定位（/unit 不可达）

1. 表编辑器按类筛 `TGfxDescriptorTexte` → 唯一 `#115038`；或按 id 115038。`data/editor/project.json` 未收录它，先导入。
2. 有对象图时：`TWorldInterface #115030`（top，0 入边）→ `GfxAffichageInfoCurseur`（prop 1655，+0x78）→ `TGfxDescriptorTexte #115038`。
3. 别在 `Unit_T34_85M` 的 25 个模块/`Modules` 或任何外观链里找；T-34 前向闭包 295 与全部单位根并集 94,448 都没有它。

### 4.3 改法（安全路径）

1. **备份** `data/ndf/everything.ndfbin`；子 Agent 不启动游戏、不改原 NDF。所有写入都在测试副本上。
2. **只试外观**：clone `#115038` → `D'`（保留 9 个属性），改 `D'.Color` / `D'.FontSize`；把 `TWorldInterface #115030.GfxAffichageInfoCurseur` 从 `#115038` 指到 `D'`。`#115038` 保留作基线；`#115030` 是 0 入边根，**不 clone 它**（要 clone 它会牵扯到加载语义，未测）。
3. **不改共享件**：`#115038.GFxInstanceDirectRenderHandler` 默认仍指 `#18548`。若做 handler/场景实验，只改 `D'` 的该字段指向 `#115099`（同 Scene）或 `#115100`（换 Scene）；不要改 `#18548.Scene`。
4. **改资源 token**：只写 `everything.ndfbin` 的 TRAN 下标/名字（不是对象 id，也不是其它 ndfbin 的下标）。候选（都先在 `everything` 的 TRAN 表里查好）：
   - `Calque`：`261 Calque_LabelText` / `262 Calque_HighlightText` / `278 Calque_DebugInfo_Line`；
   - `FreeTypeGenerator`：`295 GlobalFreeTypeGenerator`（fonts.ndfbin 有同名 TFreeTypeGenerator）；
   - `VisibilityRange`：`4 JustAfterShadingScene` / `64 UI3DLayer_Wargame`；
   - `Camera`：保持 `3 DefaultWorld`；`192 Fx_Deplacement_Boat_Front` 仅作负对照；
   - `MeshMaterial`：保持 `279 MeshMaterialLoS`（shaders.ndfbin 的 TMeshMaterial #1470）。
5. **不要写** `SousElements` / `InvisibleAtStart` / `Decalage2D` / `Decalage3D`：它们不在本类的 NDF schema；前两者是 C++ 基类运行期字段，后两者只在 EXE 字段注册里。严格 schema 会拒绝（工具是否正确拒绝也要看实际实现）。
6. **check**：写入后应仍然是 9 个键（或者只有你改值的键）；`TWorldInterface` 只改指针、不要重排 17 个属性；确认 `#18548` 与 `#115038` 原值未变。保存/重载后再核一遍。
7. **进游戏**：需要一个统一测试通道来确认显示/触发条件（本档 `tests` 全部 `not_run`）。见 §6。

### 4.4 不推荐/不要做的

- 不要因为 `Top` 就认定 `#115038` 是根：它有一条 TWorldInterface 入边，真正的根是 `#115030`（0 入边）。
- 不要试图让某个单位“私有化”这条文字：入边是全局槽，clone 单位不会 clone 这条链（`CLONE_CLASSES` 不含本类/#18548/TWorldInterface）。
- 不要把 `VisibilityRange` 填成距离/半径/浮点；不要把 `Camera`/`Calque`/`MeshMaterial`/`FreeTypeGenerator` 填成对象 id 或自己臆造字符串。
- 不要只凭 `Calque_DebugInfo_Line` 这个名字就断言“debug 模式一定可见”；名字存在 ≠ 解析/生效。
- 不要只改 `TEXT` 文案试图改文字：本类没有文案字段；`_ShortDatabaseName` 只是对象短名，不是显示文本。

## 5. 坑

1. **不在 /unit**：唯一入口是 `TWorldInterface #115030.GfxAffichageInfoCurseur`（或 id 115038）；`/unit` 的 T-34 页到不了。
2. **不是单位模块**：全单位根 94,448 对象闭包 0 命中；别在单位外观/模块里找。
3. **`VisibilityRange` 是 token**：不是射程、不是浮点、不是米。当前 `Calque_DebugInfo_Line` 不在主场景 78 个 RenderLayers 中。
4. **`_ShortDatabaseName` 的 sample 是下标**：`schema_reference.json` 里 `29734` 只是 STRG 下标，明文是 `Affichage_Info_Curseur`。
5. **Color32 通道序冲突**：按 `TAreaColor` 的 BGRA 当前值是纯红；按旧 InfoPanel/TTextStyle 的 RGBA 是纯蓝；RTTI 模板名又是 `ColorRGBA`。必须显色实测（GFXT-01）。
6. **`Calque=234` 对不上 `TRenderLayer`**：`Fx_APShellOnWaterUnit` 在 gamefx 里是 `TSimultaneousActionForActionCallTemplate #4837`；`FreeTypeGenerator=280 IntrinsicOperatorAnd` 也不是 fonts 的 6 个 TFreeTypeGenerator 名。不要把它们当有效的资源引用。
7. **`MeshMaterialLoS` 有真实同名材质**（shaders.ndfbin #1470 TMeshMaterial）；但不是每一项都对得上——别把 `MeshMaterial` 的成功外推到 `Calque`/`FreeTypeGenerator`。
8. **`#18548` 被 47 个描述符共用**（5 类）；绝不要原地改它或它的 `Scene`；改来改去只改 clone 的字段或使用 #115099/#115100。
9. **TWorldInterface 全局**：0 入边、top=True、17 属性；改 `GfxAffichageInfoCurseur` 是全局行为，不是 T-34 专属。不要顺手改别的字段（`FeedbackTextManager` / `SelectionFeedbackManager` / `ProductionFeedbackManager` / `ScriptZoneManagerDescriptor` 等都有各自含义）。
10. **`FontSize` 类型不同**：本类 UInt32=14；TTextStyle 是 Float32 14–40000。不能互换数值/类型；NDF 解析器也会因类型不匹配报错。
11. **EXE-only 字段不可写**：`Decalage2D`/`Decalage3D`/`SousElements`/`InvisibleAtStart` 不在本类 9 个声明属性；不要写进去。
12. **TRAN 下标是文件局部的**：everything 的 278/279/280/234 只在 everything 有意义；scene 438、shaders 511、fonts 9 等其它文件的 TRAN 下标不同，别照抄。
13. **top ≠ 根**：`#115038` top=True 但有 1 条入边；`#115030` 才是 0 入边根。
14. **`data/editor/project.json` 无本类**；不导入则对象页看不到。`core/deep_clone.py` 不包含本类、#18548、TWorldInterface。

## 6. 实验规格（全部 `not_run`，只写规格；由 lead 统一测试通道执行）

> 共同准备：在 `everything.ndfbin` 测试副本上操作；clone `#115038→D'`（保留全部 9 个属性），只改 1 个字段；把 `TWorldInterface #115030.GfxAffichageInfoCurseur` 重指 `D'`，原 `#115038` 不动；先确认触发“光标信息文字”的场景（悬停/调试开关；本档未知，见 §7）。每次改动单独一份副本，记录是否崩溃/是否可见。

| ID | 状态 | 改什么 | 期望/判读 |
|---|---|---|---|
| **GFXT-01** | not_run | `D'`: `Color=(255,0,0,255)`、`FontSize=28`（只此两处）；指针重指 `D'`；对照原版触发光标文字并截图 | 原版红→改后蓝 ⇒ BGRA；原版蓝→改后红 ⇒ RGBA；字号明显变大 ⇒ FontSize 被消费。若无文字出现，先做 GFXT-02/04 |
| **GFXT-02** | not_run | `D'`: 仅 `FreeTypeGenerator` 280 IntrinsicOperatorAnd → **295 GlobalFreeTypeGenerator**（其余保留）；指针重指 | 由“无字”变“有字/字形不同” ⇒ 原 token 失效或错配；无变化不能单独证明（可能触发条件未找到/另有 token）。可加 280→294 Fonts 作第二臂 |
| **GFXT-03** | not_run | `D'`: 仅 `Calque` 234 → 261 Calque_LabelText（另一臂 262 Calque_HighlightText / 278 Calque_DebugInfo_Line）；指针重指 | 换层后层级/遮挡/可见性变化 ⇒ 按 TRenderLayer 解析；无变化 ⇒ 当前 234 未解析/该字段未消费 |
| **GFXT-04** | not_run | `D'`: 仅 `VisibilityRange` 278 → 4 JustAfterShadingScene（或 64 UI3DLayer_Wargame）；正常视角与 debug info 开/关对照 | 换值后平时可见 ⇒ 当前 278 是 debug 门控；都不出现 ⇒ 触发点/解析待查 |
| **GFXT-05** | not_run | `D'`: 仅 `GFxInstanceDirectRenderHandler` → `#115099`（Scene=M3D；同 Scene 对照）；另一臂 → `#115100`（Scene=TRAN[192]；换 Scene 对照）；**不改 #18548** | #115099 正常、#115100 异常 ⇒ handler 的 Scene 被消费、换 handler 可行；两者同原版 ⇒ handler 身份可能无关或路径未用该字段 |
| **GFXT-06** | not_run | `D'`: 仅 `Camera` 3 DefaultWorld → 192 Fx_Deplacement_Boat_Front（故意错 token） | 文字消失/异常 ⇒ Camera 被按名字解析；无变化 ⇒ 该字段未用或值被忽略 |
| **GFXT-07** | not_run | 测试副本直接改 `#115038.Color` alpha 255→0（或 FontSize 14→1），**不改指针**；触发光标文字并截图对照基线 | 文字消失/缩小 ⇒ 该对象确实被读；无变化且基线可见 ⇒ 该描述符可能未用/字段只影响别处 |
| **GFXT-08** | not_run | 离线：clone #115038→D8，改 `Color=(0,255,0,255)`、`FontSize=20`，`TWorldInterface.GfxAffichageInfoCurseur→D8`；`check` 应为 9 个键；再尝试给 D8 加 `Decalage2D`/`Decalage3D`/`SousElements`/`InvisibleAtStart`，各应被严格 schema 拒绝；保存重载后确认 #115038/#18548 未改 | 预期 clone/重指可离线通过；若任何工具允许加未声明字段，记录工具名与回读结果（这是工具缺陷，不是 schema 允许） |

## 7. 未知项 / open questions

1. **显示什么、何时显示**：类名/字段名 `_ShortDatabaseName='Affichage_Info_Curseur'`（“光标信息显示”）和 `TWorldInterface.GfxAffichageInfoCurseur` 指向“光标信息”，但 NDF **无文案字段**；未找到字符串源、触发条件或 UI 提示。是悬停单位/地形时显示，还是 debug 模式的鼠标坐标/性能信息？`TWorldInterface +0x78` 的直接读取点也未定位。
2. **`Calque`/`FreeTypeGenerator` 是失效/遗留配置吗**：`Fx_APShellOnWaterUnit` 是 gamefx 的 `TSimultaneousActionForActionCallTemplate #4837`（不是 TRenderLayer）；`IntrinsicOperatorAnd` 是运算符枚举名（不是 fonts 的 TFreeTypeGenerator 名）。若无法解析，这段文字是否根本不可见？
3. **`TransTableReference → refptr<T>` 解析规则**：引擎按名字在哪个注册表/哪个 ndfbin 里找？找不到是忽略、回退还是报错？为什么 `MeshMaterialLoS` 能命中 shaders 的 TMeshMaterial，而 `Fx_APShellOnWaterUnit`/`IntrinsicOperatorAnd` 对不上目标类型？
4. **Color32 通道序**：BGRA（TAreaColor）vs RGBA（旧稿）vs RTTI 的 `ColorRGBA` 模板名 + 基类项 `ColorBGRA`；需要 GFXT-01 实拍。
5. **VisibilityRange 解析**：`Calque_DebugInfo_Line` 是 scene 的 TRenderLayer（#14/#238/#400）但不在主场景 42 的 78 项 RenderLayers。它按 TRenderLayer、TVisibilityRange，还是别的可见性注册表解析？是否只在 debug 场景有效？
6. **TWorldInterface 槽的运行时读取点**：`[0x204ba10]` 的 19 个引用点附近未见 `+0x78` 读；若引擎缓存的是 #115038 而非每帧读 WorldInterface，替换为 clone 是否生效？（GFXT-01/08）
7. **FontSize/Camera/Calque/MeshMaterial/FreeTypeGenerator 的运行时读取点**：构造器 0x9770f0 只直接读 Color 与 Decalage；这 5 个字段在哪里被读、是否真的参与 `TGfxInstanceTexte` 的栅格化/绘制？
8. **Decalage2D/Decalage3D**：本数据为 0（默认）；只能 EXE 读取。它们是历史遗留的屏幕/世界偏移吗？会由脚本/运行时覆盖吗？有没有旧版 ndfbin 或 raw 属性通道能设置？
9. **`_ShortDatabaseName` 的运行时意义**：不在 EXE 的类字段注册块里；纯编辑器元数据还是别处按名使用？改名是否有影响？
10. **`TGfxInstanceTexte` 的创建/文本入口**：RTTI 只找到 `TGfxInstanceTexte`（无 `TGfxInstanceRegistrationHelper<TGfxInstanceTexte,...>` 命名），是否由基类工厂/其他入口创建、是否另有 `SetText/SetString` 之类内容入口未知。

## 8. 复核数字与来源

**复核数字**（只读重算，`data/ndf/everything.ndfbin`）：126,019 对象 / 375 类 / 1,996 属性 / 30,258 top / 602,046 属性使用 · `TGfxDescriptorTexte` class_index/class_id **305** · **1** 实例 `#115038`，top=True，9/9 属性，无 `ClassNameForDebug` · `#115038` 前向闭包 **2**，反向闭包 **2** · 1 条 ObjectReference 出边（→#18548）· 1 条入边（TWorldInterface.GfxAffichageInfoCurseur→#115038）· #18548 入边 **47 / 5 类**（InfoPanel 25、Path 13、PathZonePortee 4、DebugLabel 4、Texte 1）、前向 1、反向 110 · TWorldInterface 前向 **18,364**（含自身）· T-34 #19914 前向 **295**，交集 0 · 全单位根 4,846 个、闭包并集 **94,448**，交集 0 · project.json **0** 命中 · 全 VFS 解析 **12,093** 个 ndfbin，本类只在 everything 出现 1 个对象 · `DefaultWorld` 作 Camera 出现 **114** 次 / 24 类 · `MeshMaterialLoS` ↔ shaders `TMeshMaterial #1470` · `Fx_APShellOnWaterUnit` ↔ gamefx `TSimultaneousActionForActionCallTemplate #4837` · scene `TRenderLayer` 200 个、main scene RenderLayers 78 项（无 Calque_DebugInfo_Line）· fonts `TFreeTypeGenerator` 6 个。

**源**（详细版见 JSON `sources`）：

- 规范：[`docs/modules/DEEP_PLAN.md`](../DEEP_PLAN.md) §2–§3；[`docs/NDF_DATA_GRAMMAR.md`](../../NDF_DATA_GRAMMAR.md) §1.2–1.4；[`docs/UNIT_SCHEMA.md`](../../UNIT_SCHEMA.md):594–596；[`docs/modules/00-overview.md`](../00-overview.md)；[`docs/UNIT_AUTHORING_GUIDE.md`](../../UNIT_AUTHORING_GUIDE.md)（grep 无本类）。
- schema：[`data/reports/schema_reference.json`](../../../data/reports/schema_reference.json):25295 起（objects=1；9 props used=1/fill=1.0；samples 的 `29734` 是 STRG 下标）。
- 数据：`data/ndf/everything.ndfbin`（SHA-256 见页首）全量只读；全 VFS 12,093 个 `.ndfbin` 逐个解析；`data/orig/NDF_Win_131544.orig` 经 `core/game_data.py` 读 scene.ndfbin / shaders.ndfbin / fonts.ndfbin / typefaces.ndfbin / gamefx.ndfbin。
- EXE：`data/orig/WarGame3.exe.orig`（SHA-256 见页首），只读 pefile+capstone + `archive/shelved/reverse_engineering/re_xrefs.pkl`；`archive/shelved/reverse_engineering/re_rtti.txt` L504/2029/2335/2405/2484/2485/2842/5632/5783/5893。
- 同族深档：[`TGFxInstanceDirectRenderHandler`](TGFxInstanceDirectRenderHandler.md)（47 入边/5 类、#18548）；[`TGfxDescriptorInfoPanelEtiquette3D`](TGfxDescriptorInfoPanelEtiquette3D.md)（共享 #18548、颜色读法旧口径）；[`TGfxDescriptorRuseChrono`](TGfxDescriptorRuseChrono.md)（0x970b50 邻接注册）；[`TViewVariantDescriptor`](TViewVariantDescriptor.md)（TRenderLayer / scene.ndfbin）；[`TTextStyle`](TTextStyle.md) / [`TParagraphStyle`](TParagraphStyle.md)（2D 文本对照）；[`TAreaEffect`](TAreaEffect.md) §2.3（Color32=BGRA）与 §6.2（MeshMaterial 命名疑点）；[`TGfxDescriptor`](TGfxDescriptor.md)（基类边界）。
- 社区资料：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（全文读过；只有通用材质/动画参数，无本类/FreeTypeGenerator/Calque 条目）、`interface.md`（只有 UI 共享调色板/文本大小，无本类）；在线同名文档 <https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/visuals/>。`archive/research/rd_mod-src` 检索 `GFx/GfxDescriptor/FreeType/MeshMaterialLoS/Affichage/Decalage` 未发现本类专门说明（`DATA_MODEL.md` 的 3D 浮动标签表不含它）。
- Web 搜索：`"TGfxDescriptorTexte"`、`"GfxAffichageInfoCurseur"`、`"Affichage_Info_Curseur"`、`"GfxDescriptorTexte"`、`"MeshMaterialLoS"`、`"FreeTypeGenerator" "Wargame Red Dragon"`、`Wargame Red Dragon NDF GFx descriptor text cursor info` —— 未找到字段级社区资料/官方说明（命中的是无关注释/硬件/UI 页）。
