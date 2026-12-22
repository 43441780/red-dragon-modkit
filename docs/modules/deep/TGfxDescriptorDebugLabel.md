# TGfxDescriptorDebugLabel · 图形描述符调试标签（4 条全局 3D 调试浮字的 GFx 描述符壳）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-gfxdebuglabel` · 状态 **needs_test** · 置信度 **确定**（结构/计数/取值/引用/共享与 EXE 字段注册、实例入口均为只读全量复算或静态反汇编；**未启动游戏**，可见文案、触发时机、VisibilityRange 语义与克隆接受度未实测）
> 机器可读版：[`data/modules/deep/TGfxDescriptorDebugLabel.json`](../../../data/modules/deep/TGfxDescriptorDebugLabel.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · 任务编号 `deep-375`（团队任务板当前为空，查无此条；按 lead 消息编号记录）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…D2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`）只读。**未启动游戏、未改 NDF。**
> 机器复算：`%TEMP%\gfxdbglabel_*.py`（只读加载 everything.ndfbin / WarGame3.exe.orig / re_rtti.txt / re_xrefs.pkl）；本轮只写本档与同名 JSON。

## 0. 一句话

**TGfxDescriptorDebugLabel 是 4 条全局 3D「调试浮字」的 GFx 描述符壳**：`TWorldConstantes #115029` 的 4 个 `GfxText*` 字段各指向一个（`#113479/#113485/#113495/#113499`，均 top=True、入度 1）。每个只有 4 个字段——`_ShortDatabaseName`、`VisibilityRange`、共享的 `GFxInstanceDirectRenderHandler #18548`、`DebugLabelDescriptor`→`TDebugLabelDescriptor`。**它自己不存文字、不存样式**；真正的外观/纹理/偏移在 `TDebugLabelDescriptor` 的 10 个字段里，引擎经 `TGfxInstanceDebugLabel` 建 8 个 `TDebugLabelInstance` 才画出浮字。

| 问题 | 结论 |
|---|---|
| 它是什么 | 4 条全局 3D 调试浮字的 **GFx 描述符壳**；RTTI：`TGfxDescriptorDebugLabel → TGfxDescriptorWithGFxInstanceDirectRenderHandler → TGfxDescriptor → TBaseClass → …` |
| 实例 / 属性 | **4** 个（#113479 / #113485 / #113495 / #113499）；**4** 个声明属性（ObjectReference×2、TransTableReference×1、TableString×1）；**16/16 填充（100%）**；0/4 `ClassNameForDebug`；4/4 `top=True` |
| 谁引用它 | **4 条入边、入度各 1**：`TWorldConstantes #115029` 的 4 个 `GfxText*`（GfxTextAdjustedArtilleryShot→#113479、GfxTextCritic→#113485、GfxTextDebugIA→#113495、GfxTextStun→#113499）。无其它入边 |
| 它引用谁 | ObjectReference **8 条**（4×2）→ **5 个不同目标**：共享 `TGFxInstanceDirectRenderHandler #18548` ×4 + 4 个不同的 `TDebugLabelDescriptor`（#113480 / #113486 / #113496 / #113500）。另有 4 条 TransTableReference（VisibilityRange） |
| 4 个怎么分 | 4 个短名一一对应；VisibilityRange 2+2（#113479/#113495=TRAN[4]；#113485/#113499=TRAN[195]）；外观/纹理/偏移在子对象里，见 §1.2 |
| 共享面 | `#18548`（**47 入边 / 5 个类**）；`TRAN[4]`（全程 33 次字段用法）；`TRAN[195]` 全库只有这 2 处；子对象的 `#113487`（3 用）、`#113482`（4 用）、`#113494`（3 个 composition 共用）是 `TDebugLabelDescriptor` 层的共享 |
| 名字 / 顶层 | `_ShortDatabaseName` 4/4 各不相同（4 个串各只出现 1 次、EXE 0 命中）；0/4 `ClassNameForDebug`；4/4 top=True；4 个 `TDebugLabelDescriptor` 全部 top=False |
| 单位可达 | **不可达**。T-34 #19914 前向闭包 295 ∩ 本类 = 0；TWorldInterface #115030 前向闭包 18,365（含自身）∩ 本类 = 0；只有 `TWorldConstantes #115029` 的前向闭包（27）含全部 4 个 |
| 最大坑 | ① 不是 `TDebugLabelDescriptor` / `TGfxDescriptor` 本体；② 外观数值全在子对象；③ `#18548` 是 47 条入边共享件，不可原地改；④ VisibilityRange 的 TRAN 名与「调试浮字」语义不对应；⑤ 静态 xref 只见 `GfxTextAdjustedArtilleryShot` 被直接读；⑥ 一切视觉效果未实机 |

## 1. 全量数据画像

### 1.1 类声明与 4 个属性

- `TGfxDescriptorDebugLabel`：CLAS 索引 **241**（0-based；同族 `TGfxDescriptor` 248、`TDebugLabelDescriptor` 242 可对照）。**4 个实例**：`#113479, #113485, #113495, #113499`。0/4 `ClassNameForDebug`；4/4 top=True。
- **4 个声明属性**（pid 1430–1433；`schema_reference.json` L21836–21895、`class_schema_all.json` L4668–4697 一致），每个实例 4/4 全填，**无稀疏、无额外属性**：

| # | 属性 | prop id | 类型 | NDF 值类型 | EXE offset | 填充 | 一句话 |
|---:|---|---:|---|---|---|---:|---|
| 1 | `VisibilityRange` | 1430 | TransTableReference | 全局 TRAN 下标 | 0x14 | 4/4 | 2×TRAN[4] JustAfterShadingScene；2×TRAN[195] FX_Binder_Avion_Reacteur_NoFlameNoSmoke |
| 2 | `_ShortDatabaseName` | 1431 | TableString | STRG 下标 | 0x0c | 4/4 | 4 个 `GfxDescriptor…Label` 短名（只是名字） |
| 3 | `GFxInstanceDirectRenderHandler` | 1432 | ObjectReference | → TGFxInstanceDirectRenderHandler | 0x2c | 4/4 | 全部 → 共享 **#18548** |
| 4 | `DebugLabelDescriptor` | 1433 | ObjectReference | → TDebugLabelDescriptor | 0x30 | 4/4 | 4 个不同的样式记录（本类的「内容」指针） |

- **NDF schema 是 used-only**：本类在 NDF 里只有这 4 条；EXE 的 `TGfxDescriptor` 基类还注册了 `SousElements`(0x18)、`InvisibleAtStart`（NDF 无声明、4 个对象 0 填），继承链上另注册了 `VisibilityRange`、`_ShortDatabaseName`、`GFxInstanceDirectRenderHandler`——**继承只是 C++ 层事实，NDF 没有继承语义**，不能把 `SousElements`/`InvisibleAtStart` 当成本类可写字段（写会被严格 schema 拒）。
- **没有 `ViewVariantDescriptor`**（本类 4 个字段里没有，前向闭包 0 个 VVD）。带 ViewVariantDescriptor 的是 `TGfxDescriptorPath` / `TGfxDescriptorPathZonePortee`。
- `schema_reference.json` 的 `_ShortDatabaseName` 通用释义是「内部短名（Descriptor_ 前缀）」；**这 4 个实际不带 `Descriptor_`**，不要机械照抄。

### 1.2 四个实例全表

**身份与接线：**

| 槽 | 对象 id | `_ShortDatabaseName`（STRG） | TWorldConstantes #115029 字段（pid） | VisibilityRange |
|---|---:|---|---|---|
| AdjustedArtilleryShot | **#113479** | `GfxDescriptorAdjustedArtilleryShotLabel`（29402） | `GfxTextAdjustedArtilleryShot`（1638） | TRAN[4] `JustAfterShadingScene` |
| Critic | **#113485** | `GfxDescriptorCriticLabel`（29405） | `GfxTextCritic`（1637） | TRAN[195] `FX_Binder_Avion_Reacteur_NoFlameNoSmoke` |
| DebugIA | **#113495** | `GfxDescriptorDebugLabel`（29408） | `GfxTextDebugIA`（1635） | TRAN[4] `JustAfterShadingScene` |
| Stun | **#113499** | `GfxDescriptorStunLabel`（29411） | `GfxTextStun`（1636） | TRAN[195] `FX_Binder_Avion_Reacteur_NoFlameNoSmoke` |

**下游外观摘要（`DebugLabelDescriptor` 指向的 TDebugLabelDescriptor；细节归其深档）：**

| 槽 | DebugLabelDescriptor | TextStyle（→ 颜色/字号） | LabelReferentiel | TextureBG（`GameData:/Assets/2D/Interface/UseInGame/LabelIcons/…`） |
|---|---:|---|---|---|
| AdjustedArtilleryShot | **#113480** | #113481（19 号**黑** (0,0,0,255)，独享） | #113478 `TModernWarfareLabelTransformation`：Pre=(0,-50,0)，Post z=**200** | #113483 `Texture_Label_BG_AdjustedArtilleryShot.PNG` |
| Critic | **#113486** | #113487（19 号**蓝** (0,0,255,255)，3 个共享） | #113484 `TModernWarfareLabelTransformation`：Pre=(0,-50,0)，Post z=**800** | #113488 `Texture_Label_BG_Critic.PNG` |
| DebugIA | **#113496** | #113487（共享蓝） | #113489 `TLabelTransformationComposition`（Transformations 5 项：… PostTranslate z=**1000** …） | #113497 `positive_warning_bg.png` |
| Stun | **#113500** | #113487（共享蓝） | #113498 `TModernWarfareLabelTransformation`：Pre=(0,-50,0)，Post z=**200** | #113501 `Texture_Label_BG_Stun.png` |

- 子对象 4/4 都填满 10 个字段；UI3DLayer=TRAN[61] Zoom12bis、TextureDrawer=TRAN[193] Fx_Deplacement_Boat_Center、Typeface=TRAN[194] ToVector、ParagraphStyle=#113482、DefaultColor=(128,128,128,128)、DefaultLineColor=(255,255,255,255)、Margins=(5.0,3.0)。
- **文件名勘误**：`TDebugLabelDescriptor` 档 `instances[3].texture_file` 写的是 `Texture_Label_BG_Stun.PNG`，实际 STRG 29412 / TUIResourceTexture #113501.FileName 是 **`Texture_Label_BG_Stun.png`**（小写扩展名）。以本档为准。
- 4 个短名在 STRG 各只出现 1 次；4 个串在 `WarGame3.exe.orig` 里搜索 **0 命中**（EXE 只有类名串 0x1990370 和 4 个 GfxText* 字段名）。

### 1.3 引用图（全量）

```text
TWorldConstantes #115029  (top=True、入度 0、5 属性；全局单例)
├─ GfxTextAdjustedArtilleryShot → TGfxDescriptorDebugLabel #113479 (top=True)  'GfxDescriptorAdjustedArtilleryShotLabel'
│    ├─ GFxInstanceDirectRenderHandler → TGFxInstanceDirectRenderHandler #18548  (47 入边 / 5 类共享；Scene=TRAN[1] M3D)
│    ├─ VisibilityRange = TRAN[4] JustAfterShadingScene
│    └─ DebugLabelDescriptor → TDebugLabelDescriptor #113480 → TextStyle #113481(黑) / Ref #113478(z200) / BG #113483
├─ GfxTextCritic → #113485 'GfxDescriptorCriticLabel'
│    ├─ GFxInstanceDirectRenderHandler → #18548
│    ├─ VisibilityRange = TRAN[195] FX_Binder_Avion_Reacteur_NoFlameNoSmoke
│    └─ DebugLabelDescriptor → #113486 → TextStyle #113487(蓝，共享) / Ref #113484(z800) / BG #113488
├─ GfxTextDebugIA → #113495 'GfxDescriptorDebugLabel'
│    ├─ GFxInstanceDirectRenderHandler → #18548
│    ├─ VisibilityRange = TRAN[4] JustAfterShadingScene
│    └─ DebugLabelDescriptor → #113496 → TextStyle #113487 / Ref #113489(composition, z1000) / BG #113497
└─ GfxTextStun → #113499 'GfxDescriptorStunLabel'
     ├─ GFxInstanceDirectRenderHandler → #18548
     ├─ VisibilityRange = TRAN[195] FX_Binder_Avion_Reacteur_NoFlameNoSmoke
     └─ DebugLabelDescriptor → #113500 → TextStyle #113487 / Ref #113498(z200) / BG #113501

#115029 还有一个 HelperVisibility → THelperVisibility #18559（pid 1634），与 4 条标签无关。
```

- **入边**：全库 126,019 对象所有属性递归扫（List/MapList/Map 的值与键，385,812 条 ObjectReference 边）→ 指向本类 4 个实例的 **只有 4 条**，全是 `TWorldConstantes #115029` 的 GfxText* 字段；入度各 1。无其它类/字段/列表引用。
- **出边**：ObjectReference **8 条**（4 对象 × 2）→ 5 个不同目标（#18548 + 4 个 TDebugLabelDescriptor）。TransTableReference 4 条（VisibilityRange）。
- **前向闭包（含自身）**：#113479=7、#113485=7、#113495=12、#113499=7；**并集 25** = 4 本类 + 4 TDebugLabelDescriptor + 2 TTextStyle + 1 TParagraphStyle + 4 TUIResourceTexture + 3 TModernWarfareLabelTransformation + 1 TLabelTransformationComposition + 5 TLabelTransform*（#113490 VerticalFollowView、#113491 FakePerspective、#113492 PostTranslate、#113493 PreTranslate、#113494 ScaleAsInterface）+ 1 TGFxInstanceDirectRenderHandler。
- **反向祖先（含自身）**：**5 个** = 4 本类 + TWorldConstantes #115029；无任何 TUnite* / 模块 / 其它类。`#115029` 自身 top=True、入度 0、5 属性。
- **可达性**：T-34 #19914 前向闭包 295 ∩ 本类 = **0**；`TWorldInterface #115030` 前向闭包 18,365（含自身）∩ 本类 = **0**；`TWorldConstantes #115029` 前向闭包 **27** 含全部 4 个；`data/editor/project.json` 搜 4 个 id 0 命中。
- **不是 `TGfxDescriptor` 的直接字段**：TGfxDescriptor 没有 GfxText*，也不直接引用本类（继承是 C++ 关系）。**方向别写反**：`TDebugLabelDescriptor` 的 4 条入边来自本类的 `DebugLabelDescriptor`。

### 1.4 共享面（改前必看）

| 目标 | 类 | 入度 | 谁引用 | 改它影响 |
|---|---|---:|---|---|
| **#18548** | TGFxInstanceDirectRenderHandler | **47** | InfoPanelEtiquette3D 25 + Path 13 + PathZonePortee 4 + **DebugLabel 4** + Texte 1 | 所有 GFx 3D 标签/路径的直接渲染；Scene=TRAN[1] M3D |
| #115099 | TGFxInstanceDirectRenderHandler | 0 | 无（Scene=TRAN[1] M3D） | 可做 handler 替换候选（未测） |
| #115100 | TGFxInstanceDirectRenderHandler | 0 | 无（Scene=TRAN[192] Fx_Deplacement_Boat_Front） | 可做 handler 替换候选（未测） |
| TRAN[4] | VisibilityRange token | 33 次字段用法 | 本类 2 + InfoPanel 14 + MetaCircleDrawer 7 + Path 6 + PathZonePortee 4 | 同一 token 还被 4 个类共享；换 token 只改自己字段的值 |
| TRAN[195] | VisibilityRange token | 2 | 仅本类 #113485 / #113499 | 换 token 只改自己字段的值；全库无其它用途 |
| #113487 | TTextStyle | 3 | #113486 Critic、#113496 DebugIA、#113500 Stun 的 TextStyle | 3 个调试标签的字色/字号/描边（TDebugLabelDescriptor 层共享） |
| #113482 | TParagraphStyle | 4 | 本类 4 个对象的 ParagraphStyle | 4 个调试标签的对齐（仅本类用） |
| #113494 | TLabelTransformScaleAsInterface | 3 | Debug #113489、City #113590、Mountain #113602 三个 composition | 调试 + 城市 + 山脉标签（TDebugLabelDescriptor 层共享） |

- 4 个 `DebugLabelDescriptor`（#113480/#113486/#113496/#113500）**各自入度 1、互不共享**；4 个 `_ShortDatabaseName` 值各不相同；**本类字段本身没有别的共享对象**。
- 4 个 `TGfxDescriptorDebugLabel` 的 `DebugLabelDescriptor` **各自** 指向不同的 TDebugLabelDescriptor——想改一个标签的字色只改对应子对象（除共享的 #113487/#113482）。

### 1.5 TViewVariantDescriptor / 其它容易混的类

- `TViewVariantDescriptor` **无关**：本类 4 个属性里没有 `ViewVariantDescriptor`，前向闭包 0 个 VVD；VVD 26 条入边来自 `TMetaCircleDrawer`、`TGfxDescriptorPath`、`TGfxDescriptorPathZonePortee`、`TVisionCircle3Renderer`、`TBase_Apparence_Constante`，不含本类。
- 不是 `TGfxDescriptor`（25 个）：那 25 个是 3D 信息面板族的基类节点，NDF 只有 `SousElements`/`_ShortDatabaseName`。本类是它的**间接子类**，NDF 数据里没有任何一个 TGfxDescriptor 实例属于 TGfxDescriptorDebugLabel（是不同的类/实例集）。
- 不是 `TDebugLabelDescriptor`（4 个）：那是 `DebugLabelDescriptor` 指向的子对象（样式/绘制参数）。
- 不是 `TGfxDescriptorPath` / `PathZonePortee` / `InfoPanelEtiquette3D` / `Texte` / `RuseChrono` / `Porteur` / `CameraFollower` 等：同前缀族，各自类/字段不同；**它们的字段不能写到本类**（严格 schema）。
- 不是 `TDebugModuleDescriptor`（单位的 Debug 模块，另一条系统，无引用）也不是 `TFeedbackLabelDescriptor`（5 个，屏幕反馈浮字）/`TRuseChronoLabelDescriptor`（4 个）。
- 这些对象不是单位模块：没有 ControllerName/InitStage，不进 Modules；不要试图在 `/unit` 页找到它。

## 2. 引擎里怎么起作用（EXE 静态证据）

### 2.1 继承、类工厂、字段偏移

```text
TGfxDescriptorDebugLabel                         (NDF: 4 字段)
  → TGfxDescriptorWithGFxInstanceDirectRenderHandler   (EXE-only: + GFxInstanceDirectRenderHandler @0x2c)
      → TGfxDescriptor                                 (EXE: SousElements @0x18, VisibilityRange @0x14,
                                                        InvisibleAtStart, _ShortDatabaseName @0x0c)
          → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → … 
```

- `TGfxDescriptorDebugLabel` 类名串在 EXE **0x1990370**；类工厂 **0x958820–0x9588c3**：确认基类描述符 `[0x202d468]`（= `TGfxDescriptorWithGFxInstanceDirectRenderHandler`）→ 分配 0xAC 字节类描述对象 → 以 `(base, ctor 0x95E170, name 0x1990370, size 0x34, 0)` 调 0x54F140 → 结果存 `[0x202ce20]`。**实例对象大小 0x34 字节**。
- 构造器 **0x95E170**：先调基类构造 0x9667B0，再设 vtable=**0x199030C**，`[this+0x30]=0`。
- **字段注册 0x960460–0x960481**：只注册 1 条 `DebugLabelDescriptor` @ **0x30**（name 串 0x199038c，trait 0x94E980）。加上继承链的 3 个 (0x0c/0x14/0x2c)，正好对上 NDF 的 4 个字段的 EXE 偏移。

| NDF 字段 | EXE offset | 注册来源（EXE 函数） | 注册证据（VA） |
|---|---:|---|---|
| `_ShortDatabaseName` | 0x0c | `TGfxDescriptor`（0x95F810 起） | 0x95F955 push 0x0c，name 0x194fc80 |
| `VisibilityRange` | 0x14 | `TGfxDescriptor` | 0x95F85A，name 0x196dde8 |
| `GFxInstanceDirectRenderHandler` | 0x2c | `TGfxDescriptorWithGFxInstanceDirectRenderHandler`（0x970C60 起） | 0x970C6B name 0x19922f4 |
| `DebugLabelDescriptor` | 0x30 | `TGfxDescriptorDebugLabel`（0x960460 起） | 0x96046B name 0x199038c |
| （`SousElements`，NDF 无声明） | 0x18 | `TGfxDescriptor` | 0x95F83D，name 0x198fc04；4 对象 0 填 |
| （`InvisibleAtStart`，NDF 无声明） | — | `TGfxDescriptor` | 0x95F86F，name 0x198fc14；4 对象 0 填 |

> 注：NDF 是 used-only schema，所以 `SousElements`/`InvisibleAtStart` 不出现在本类的 4 条声明里。`TGfxDescriptor` 的 25 个实例中 24 个填了 `SousElements`、仅 #113507 有 `_ShortDatabaseName`、无人填 `InvisibleAtStart`——这些继承字段在本类 4 个对象上同样 0 填，只对其它子类/其它路径有意义。

### 2.2 描述符 → 实例 → 8 个 TDebugLabelInstance

- vtable **0x199030C** 共 **14** 项（0-based）：… 槽 **10 = 0x961FF0**。它分配 **0xE8** 字节（call 0x529250）后调 **0x966B90**（`TGfxInstanceDebugLabel` 构造器，vtable 0x19921D8）。
- 0x966B90：先调基类 0x9667D0 → `[实例+0x28] = TGfxDescriptorDebugLabel*` → **`mov ecx,[edi+0x30]`（= DebugLabelDescriptor → TDebugLabelDescriptor）** → 读它的 DefaultColor (desc+0x28) 等。这直接证明本类 `DebugLabelDescriptor` 字段（+0x30）真的被消费。
- 其后：`0x96E340` 建 **8 个 TDebugLabelInstance**（每次 0x44C 字节），把 `TDebugLabelDescriptor` 的 UI3DLayer/LabelReferentiel/Typeface/TextStyle/ParagraphStyle/DefaultLineColor/DefaultColor 带入；`TDebugLabelInstance::update` 0x973230 读 Margins 并以 TextureDrawer + TextureBG 画背景。原始地址与偏移见 `TDebugLabelDescriptor` 深档 exe_evidence（本轮只复核到 0x966B90）。
- RTTI：`re_rtti.txt` L5631 类名、L5632 直接基类、L5801 `TGfxInstanceDebugLabel`、L5802 `TGfxInstanceRegistrationHelper<TGfxInstanceDebugLabel, TGfxInstanceDirectRender, TGfxDescriptor>`、L7938–7941/L7996 `refptr<TGfxDescriptorDebugLabel>` property traits。

### 2.3 静态上「还没有证据」的部分

- **VisibilityRange 的消费点没逐步跟踪**（只确认字段注册 + 取值 + 全库用法分布）。它是否控制本类标签在哪个 pass 出现，需要 T-GFXDDL-01。
- **GFxInstanceDirectRenderHandler 对本类实例的具体读取**只确认了字段注册与 #18548 的共享；没有在本轮跟踪 TGfxInstanceDebugLabel 是否/如何读 +0x2c。需要 T-GFXDDL-02。
- **4 个 GfxText* 只有 1 个被直接读**：静态 xref 只见 `TWorldConstantes.GfxTextAdjustedArtilleryShot` 被原生代码直接读（0xBDBC21 取 singleton、0xBDBC2D 读 +0x2c，0x629440 创实例；见 TDebugLabelDescriptor 档）。其余 3 个没找到直接读 singleton 的指令——可能间接/脚本/反射使用，也可能部分未启用。需要 T-GFXDDL-03。

## 3. 怎么用 / 怎么改

### 3.1 看（定位）

- 本类**不在 `/unit` 单位页**（不可从任何单位到达）。入口：`TWorldConstantes #115029`（top、0 入边）→ `GfxTextAdjustedArtilleryShot` / `GfxTextCritic` / `GfxTextDebugIA` / `GfxTextStun` → 4 个本类对象。
- 按 id 看：`python core\ndf_explore.py object 113479 --depth 2`（或 `class-objs TGfxDescriptorDebugLabel`）。也可在表编辑器按类过滤（4 个）。
- 4 个对象都**没有** `ClassNameForDebug`，不能按调试名搜；靠 id 或 4 个 `_ShortDatabaseName`（只作显示，不是查表键）。

### 3.2 改本层（绑定 / 可见范围 / 名字）

- **换绑定**：改 `TWorldConstantes` 的某个 `GfxText*` 指针（@id）→ 该槽改用另一条描述符（T-GFXDDL-03）。4 个字段是固定的；**不能加第 5 个 GfxText***。
- **换 VisibilityRange**：写 `tran:JustAfterShadingScene` / `tran:FX_Binder_Avion_Reacteur_NoFlameNoSmoke` 或下标（**不是 @id**）。改前先 clone 本描述符（T-GFXDDL-01）。TRAN[4] 是很多其它标签在用的 token，别以为改它会影响别人——你改的只是这个对象的引用值。
- **换 handler**：4 个都指共享 #18548，**不要在原对象上改**。clone 本描述符后改指零入边的 #115099/#115100（T-GFXDDL-02）。
- **改 `_ShortDatabaseName`**：只当改注释；T-GFXDDL-04。
- **要改外观**：**不要在本类加字段**，走 `DebugLabelDescriptor` → TDebugLabelDescriptor：TextStyle（字号/颜色/描边）、ParagraphStyle、Typeface、LabelReferentiel（偏移/缩放）、TextureBG、UI3DLayer、TextureDrawer、DefaultColor/DefaultLineColor/Margins。对应深档：[TDebugLabelDescriptor.json](../../../data/modules/deep/TDebugLabelDescriptor.json) / [TDebugLabelDescriptor.md](TDebugLabelDescriptor.md)。

### 3.3 克隆 / 新增一条（伪代码，实际走 lead 的统一编辑通道）

```text
# 1) 克隆本层（GFx 描述符壳）与它指向的样式记录
clone-module tgfxdescriptordebuglabel_113479 --id g_dbgdesc
clone-module tdebuglabeldescriptor_113480 --id g_dbgstyle
set g_dbgdesc DebugLabelDescriptor @g_dbgstyle
# 2) 若还要改字色/字号：clone TTextStyle #113481（Adjusted）或 #113487（共享蓝）再重指
# 3) 把全局入口中的一个字段重指到克隆
set <TWorldConstantes #115029> GfxTextAdjustedArtilleryShot @g_dbgdesc
```

- 只 clone 本类而不 clone 子对象 → `DebugLabelDescriptor` 仍指原 TDebugLabelDescriptor，改样式会连带改回原对象（或根本没法单独改）。
- 改子对象里被共享的 `#113487`（3 标签）、`#113482`（4 标签）、`#113494`（3 个 composition）前必须先 clone；否则会影响别的标签，甚至 City/Mountain。
- 只改 `VisibilityRange` 的话不用换子对象；但要做隔离测试，还是建议 clone 本层再重指上游字段（T-GFXDDL-01）。
- **`core/deep_clone.py` 的 CLONE_CLASSES 不包含**本类与 TDebugLabelDescriptor——单位深克隆不会复制它（单位也不引用它）。
- 克隆是否能被引擎接受（top=True 的克隆、指针替换）未测：T-GFXDDL-05。

### 3.4 该做 / 不该做

- 该做：改前备份 `everything.ndfbin`；一次只改一个变量；保留原对象作对照；用 T-GFXDDL-01..07 的规格交给 lead 统一通道。
- 不该做：原地改 `#18548`（47 入边）；原地改共享 TextStyle/ParagraphStyle/#113494；在单位/模块表里找它；给本类加 `ViewVariantDescriptor` / `TextStyle` / `Offset` / `SousElements`；删字段当「稀疏优化」（4/4 全填，缺省=0/null 可能崩）；把 `GfxText*` 当文字字符串写。

## 4. 坑（改前必读）

1. **类名≠内容**：`TGfxDescriptorDebugLabel` 是描述符壳；真正 10 个外观字段在 `TDebugLabelDescriptor`。不要拿本类当样式表。
2. **严格 schema**：NDF 只声明 `VisibilityRange/_ShortDatabaseName/GFxInstanceDirectRenderHandler/DebugLabelDescriptor` 4 个；`SousElements/InvisibleAtStart` 是 EXE 基类注册但 NDF 无声明、0 填充，不能写（T-GFXDDL-06）。
3. **0/4 ClassNameForDebug**：只能按 id 或 TWorldConstantes 的字段找。
4. **`GfxText*` 不是文本**：都是指向本类的 ObjectReference；本链无文字/本地化字段（文字由运行时给）。
5. **`_ShortDatabaseName` 不是查找键**：4 个串 STRG 各 1 次、EXE 0 命中；schema 的「Descriptor_ 前缀」通用释义在这里不成立。
6. **VisibilityRange 2+2**：`#113479/#113495`=TRAN[4] `JustAfterShadingScene`，`#113485/#113499`=TRAN[195] `FX_Binder_Avion_Reacteur_NoFlameNoSmoke`；195 全库只这 2 次、名字与标签毫无关系。写 `tran:` 或下标。
7. **#18548 是 47 条入边 / 5 类共享**（InfoPanel 25 + Path 13 + ZonePortee 4 + Debug 4 + Texte 1）；绝不在原地改 Scene。
8. **子层的共享**：`#113487` TextStyle（3 标签）、`#113482` ParagraphStyle（4 标签）、`#113494` ScaleAsInterface（Debug/City/Mountain）。要单独改先 clone。
9. **静态只见 1/4 的 GfxText* 被直接读**：AdjustedArtilleryShot 有直接 xref，Critic/DebugIA/Stun 没有；不要假设 4 条都在游戏里可见。
10. **顶层语义未知**：4 个本类对象 top=True，4 个 TDebugLabelDescriptor top=False；克隆/替换的接受度未测。
11. **TViewVariantDescriptor 无关**（无字段、闭包 0）；不要套 Path 的层选择器。
12. **不是 TGfxDescriptor 实例、不是单位模块**：不是 TDebugModuleDescriptor；不是 TFeedbackLabelDescriptor/TRuseChronoLabelDescriptor；不参与 Depiction/网格/LOD/模块表。
13. **本档全部测试 not_run**：不要写成已验证。

## 5. 实验规格（tests，全部 not_run，交 lead 统一通道）

| id | 实验 | 判读 |
|---|---|---|
| **T-GFXDDL-01** | VisibilityRange 语义：clone #113479 把 4→195，`GfxTextAdjustedArtilleryShot` 指 clone，触发 AdjustedArtilleryShot；反向 clone #113485 把 195→4；可加 4→64。 | 换 token 后可见时机/渲染阶段变化 → 真控制 pass；无变化 → 死字段或另有用途。 |
| **T-GFXDDL-02** | Handler 语义：clone #113479，把 `GFxInstanceDirectRenderHandler` 从 #18548 改指 #115099（Scene=M3D）→ 再看 #115100（Scene=Fx_Deplacement_Boat_Front）；不动原 #18548。 | #115099 仍显示→可换、Scene 有关；#115100 不显示/异常→Scene 决定场景；都失败→handler 实例身份/注册有要求。 |
| **T-GFXDDL-03** | 交换 #115029 的 GfxText* 指针（Critic→#113495、Stun→#113485、Adjusted→#113495），不改描述符本体；比较黑/蓝字、两套背景、z=800/1000。 | 外观随指针变→字段是真实入口；仍按触发类别→字段可能是占位/另有硬编码入口。 |
| **T-GFXDDL-04** | `_ShortDatabaseName`：把 #113479 的短名改后缀，或 4 个互相交换/省略；触发 AdjustedArtilleryShot。 | 预期无变化（元数据）；若报错/消失→存在按名查找。 |
| **T-GFXDDL-05** | 整链克隆：clone #113479→g_dbgdesc、#113480→g_dbgstyle、#113481→g_style；改 g_style 为洋红；GfxTextAdjustedArtilleryShot→g_dbgdesc；另一组只 clone 本类做对照。 | 整链组出洋红→可克隆、top 非必需；只 clone 组跟原样式→须重指子对象；都不显示→top/注册另有要求。 |
| **T-GFXDDL-06** | 严格 schema 边界：尝试在克隆本类上写 `SousElements`/`InvisibleAtStart`/`ViewVariantDescriptor`/`TextStyle`/`Color`。 | 预期被 schema 拒绝（只声明 4 属性）；离线校验即可。 |
| **T-GFXDDL-07** | 空指针风险（实验版、单独备份）：把 #113479.DebugLabelDescriptor 删除/置空，或 GfxTextAdjustedArtilleryShot 置空；触发看崩溃/不显示。 | 缺 DebugLabelDescriptor→[desc+0x30] 可能崩；缺字段→标签不创建。只在统一通道做。 |

> 样式层的 T-DBG-01..10 属 `TDebugLabelDescriptor` 档（已存在，未跑）；本档不重复。本档的实验是**父层 4 字段与上/下游接线**的增量。

## 6. 未知项（open questions）

1. 4 条浮字何时触发、显示什么文字、最多几行？本类与 TDebugLabelDescriptor 都无文字/触发字段；AdjustedArtilleryShot/Critic/DebugIA/Stun 只是字段名语义。
2. 4 个 GfxText* 是否都被真实消费：仅 GfxTextAdjustedArtilleryShot 有直接 xref（0xBDBC21/0xBDBC2D）；其余 3 个可能死字段、间接路径或扫描漏了（T-GFXDDL-03）。
3. VisibilityRange 的语义与 2+2 分档：为什么 AdjustedArtilleryShot/DebugIA 用 TRAN[4]，而 Critic/Stun 用全库只在这里出现的 TRAN[195]？它控制的是渲染 pass 还是可见层？未测。
4. GFxInstanceDirectRenderHandler 在本类的具体作用：基类注册 @0x2c、Scene=M3D；TGfxInstanceDebugLabel 是否/如何读它？换 #115099/#115100 的效果未知。
5. top=True 的语义（TOPO 根/加载必需？）；克隆本类（top=True）替换后能否被引擎成功创建。
6. EXE 继承但 NDF 未声明的 SousElements/InvisibleAtStart 是否有作用；能否经原始写工具设置 InvisibleAtStart=True 隐藏。
7. `_ShortDatabaseName` 的真实用途（EXE 0 命中，大概只是编辑器显示名）。
8. 4 个 GfxText* 的 pid 顺序（DebugIA→Stun→Critic→AdjustedArtilleryShot）与对象 id 顺序不一致是否有含义；无证据。
9. TDebugLabelDescriptor 层未解（8 个 TDebugLabelInstance、8 个 DefaultLineColor 槽、文字由谁按行喂入等）沿用其档 open_questions。
10. 本轮只扫 `everything.ndfbin` 与 `WarGame3.exe.orig`；其它 ndfbin/另一版本是否还有同类或额外引用未查。

## 7. 证据与来源

### 7.1 关键证据（详见 JSON `evidence`）

- 类表索引 241；4 实例 #113479/#113485/#113495/#113499；4 属性 pid 1430–1433；16/16 填充；4/4 top；0/4 ClassNameForDebug。
- 逐值：VisibilityRange 4/195 ×2+2；_ShortDatabaseName 29402/29405/29408/29411；GFxInstanceDirectRenderHandler #18548 ×4；DebugLabelDescriptor #113480/#113486/#113496/#113500。
- 全库递归扫 385,812 条 ObjectReference：指向本类只有 4 条（TWorldConstantes #115029 的 GfxText*）；出边 8 条 → 5 个不同目标；前向闭包 7/7/12/7，并集 25；反向闭包 5。
- #18548：47 条入边 / 5 类（25+13+4+4+1），Scene=TRAN[1] M3D；#115099/#115100 零入边。
- TRAN[4] 33 次字段用法（本类 2 + InfoPanel 14 + MetaCircleDrawer 7 + Path 6 + PathZonePortee 4）；TRAN[195] 仅 2 次（本类）。
- 可达性：T-34 295 ∩ 0；TWorldInterface 18,365 ∩ 0；TWorldConstantes 27 含 4；project.json 0。
- 字符串：4 短名 STRG 各 1 次、EXE 0 命中；类名串 0x1990370。
- EXE：工厂 0x958820（size 0x34, ctor 0x95E170, base [0x202d468]）；vtable 0x199030C（14 项，槽 10=0x961FF0）；0x961FF0→0x966B90 读 [desc+0x30]；字段注册 0x960460（DebugLabelDescriptor @0x30）；基类注册 0x95F810（0x0c/0x14/0x18）与 0x970C60（0x2c）。
- RTTI `re_rtti.txt` L5631–5632、L5801–5802、L7938–7941、L7996。

### 7.2 来源

- `docs/modules/DEEP_PLAN.md` §2（深档字段规格）、§3（子 Agent 只读规则）
- `data/reports/schema_reference.json` L21836–21895（objects=4、4 props、fill=1.0）；`data/schema/unit_schema/class_schema_all.json` L4668–4697
- `docs/UNIT_SCHEMA.md` L445 / L449 / L587；`docs/NDF_DATA_GRAMMAR.md` L39–84；`docs/UNIT_AUTHORING_GUIDE.md` L452–453；`docs/UNIT_EDITOR.md` L111/L116
- [TDebugLabelDescriptor.json](../../../data/modules/deep/TDebugLabelDescriptor.json) / [TDebugLabelDescriptor.md](TDebugLabelDescriptor.md)（batch25：下游 10 字段、EXE 0x966b90/0x96e340/0x973230、共享、T-DBG-01..10）
- [TGfxDescriptor.json](../../../data/modules/deep/TGfxDescriptor.json) / [TGfxDescriptor.md](TGfxDescriptor.md)（batch18：基类 25 实例、#18548 47 入边/5 类）
- [TGfxDescriptorPath.md](TGfxDescriptorPath.md) L273–301 + json（同族 20 字段、VVD、RTTI 链、EXE 基类注册）
- [TGfxDescriptorInfoPanelEtiquette3D.md](TGfxDescriptorInfoPanelEtiquette3D.md) L167–170 + json（handler 语义/共享、#115099/#115100）
- [TViewVariantDescriptor.json](../../../data/modules/deep/TViewVariantDescriptor.json) / [.md](TViewVariantDescriptor.md)（VVD 26 入边不含本类）
- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`（grep DebugLabel/GfxText：0 命中）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（29 行；grep debug|gfx|label 0 命中）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（3D 浮动标签数据驱动；未点名本类）
- `archive/shelved/reverse_engineering/re_rtti.txt` L5631–5632、L5801–5802、L7938–7941、L7996；`re_xrefs.pkl`（VA xref 索引）
- `archive/shelved/projects/editor/zh_labels.json` L1580（「图形描述符调试标签」）
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`；只读 pefile+capstone）
- Web（2026-12-22）搜 `TGfxDescriptorDebugLabel`、`GfxDescriptorDebugLabel`、`GfxTextDebugIA`、`GfxTextAdjustedArtilleryShot`、Wargame Red Dragon debug label descriptor modding：无本类/字段级命中（只返回通用页，未采信）
- `%TEMP%\gfxdbglabel_*.py` 只读脚本；未启动游戏、未改 NDF
