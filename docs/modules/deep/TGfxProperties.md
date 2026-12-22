# TGfxProperties · 图形属性（GFx 全局单例 / 默认 3D 世界上下文）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-gfxproperties` · 状态 **needs_test** · 置信度 **确定**
> （数据面全量只读重算；运行时语义/使用点由只读 EXE 反汇编 + RTTI 推断，未进游戏、未改任何 NDF）
> 机器可读版：[`data/modules/deep/TGfxProperties.json`](../../../data/modules/deep/TGfxProperties.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top）+ `data/orig/WarGame3.exe.orig`（只读）+ scene.ndfbin + rd_mod WSD。**未启动游戏。**

## 0. 一句话

**`TGfxProperties` 是全库唯一的 GFx 全局属性单例（#113589，class 252）：只有 1 个字段 `World`（TransTableReference = TRAN[0] `$`），0 条 NDF 入边、0 条 ObjectReference 出边、T-34 的 295 对象闭包 0 个。** EXE 里它是 `TSingleton<TGfxProperties,0>`：实例在全局 `0x202d600`，`World` 在原生 `+0x1c`，约 20 个 `TGfxInstance*` / 选择辅助函数在运行时读它当**世界上下文**；另有 NDF 未声明的运行期槽 `+0x20`。它不是单位模块，改它就是改全局。

| 问题 | 结论 |
|---|---|
| 它是什么 | GFx 子系统的全局属性单例：只有 1 个 `World`（3D 世界上下文 token）。**不是**单位模块，也不是几何/样式/材质本身 |
| 实例 / 声明属性 | **1 个对象** #113589；**1 个声明属性** `World`（1/1 填、fill 1.0） |
| 谁引用它 | **0 条 NDF 入边**。入口只有 TOPO top、EXPR 名 `$/GFX/Everything/GfxProperties`、EXE 的 `TSingleton` / 全局 `0x202d600` |
| 它引用谁 | 0 条 ObjectReference。`World` 是 TRAN[0] `$`（非对象边）→ 语义上解析到 TWorld3D；WSD 写 `$/M3D/Scene/DefaultWorld`，scene.ndfbin 这条路径 → **TWorld3D #142** |
| 全包分布 | 2,664 个 ndfbin 中仅 `everything.ndfbin` 1 个文件、1 个实例 |
| 单位可达 | **0**：T-34 #19914 闭包 295 个对象里 0 个；因入度 0，任何单位闭包都不含它。`/unit` 与 `data/editor/project.json` 无入口 |
| 运行时旁证 | RTTI `TGfxProperties` + `TSingleton`；getter 0x97d570、工厂 0x982f10、全局 0x202d600、World getter 0x57e030；直接使用点约 20 个函数；+0x20 运行期槽 |
| 最大坑 | TRAN token 不是对象引用；`$` 是根 token 不是全路径；全局单例、clone 不能替代；无 Lua 绑定串；运行时语义未实测 |

## 1. 全量数据画像

### 1.1 类声明与唯一实例

- 类索引 **252**（`n.classes` 0-based）；相邻：249 `TGfxBuilder`、250 `TNewObjectiveManager`、251 `TAreaColor`、**252 `TGfxProperties`**、253 `TLabelTransformFaceCam`、254 `TLabelTransformPixelConstant`、255 `TCityLabelDescriptor`。
- 全库 **1** 个 `TGfxProperties` 实例：**#113589**；`top=True`；无 `ClassNameForDebug`、无 `_ShortDatabaseName`（STRG 中 `TGfxProperties` 0 条）；没有其它命名入口。
- 对象只有 **1 个属性**：`(prop_id 1459, type 0xAAAAAAAA, value 0)`；`World`。无 List/Map/MapList/数值/文本字段。
- `data/reports/schema_reference.json:22252-22268`：

```text
objects: 1
props: [ { prop: "World", type: "TransTableReference", used: 1, total: 1, fill: 1.0,
           samples: ["TRAN $"], meaning: "世界对象引用", meaning_source: "auto-exact",
           unknown_tokens: [] } ]
```

- `data/schema/unit_schema/class_schema_all.json:5376-5388`：`objects 1 / property_count 1 / World TransTableReference occurrences 1`。
- `docs/UNIT_SCHEMA.md:557`：`TGfxProperties | 1 | 1 | World`。
- 旧浅层 `docs/modules/03-visual.md` 与 `docs/modules/00-overview.md` **无本类条目**（grep `TGfxProperties` / `GfxProperties` 0 命中）。

### 1.2 `World`（唯一的声明属性）

| # | 属性 | 类型 | prop id | 值 | 填充 | 说明 |
|---:|---|---|---:|---|---|---|
| 1 | `World` | `TransTableReference`（4 字节 TRAN 下标，`0xAAAAAAAA`） | 1459 | **TRAN[0] `$`**（raw 0） | **1/1**（1.0） | 不是 ObjectReference；语义是世界上下文（见 §2） |

- `n.trans[0] = '$'`；`schema_reference` 的 samples 原样是字符串 `"TRAN $"`。
- 同名字段的类型旁证：`TMetaCircleDrawer.World` 的 EXE RTTI trait 是 `TPropertyFastAndDumbReadWriteField<checkedptr<TWorld3D, weakptr<TWorld3D>>>`（`re_rtti.txt:2841`）——即加载时按名字解析到 `TWorld3D`。`TGfxProperties.World` 由通用字段注册 0x6dd1f0 创建，未找到本类专属 trait 行，但字段名、类型、取值和使用方式一致。
- 自动中文义「世界对象引用」（auto-exact 直译）**不是**「ObjectReference」：别按对象指针理解。

### 1.3 TOPO、EXPR、全包

- **TOPO**：`top_objects` 含 113589。按 TOPO 原始顺序是第 **11044** 位（0-based；30,258 个 top 中的第 11,045 个）。相邻：`18535 TGfxDescriptorPorteur`、`18531 TGfxDescriptorPorteur`、`113589`、`18622 TUIResourceTexture`、`113590 TLabelTransformationComposition`。
- **EXPR**（自写解析，同 `audit_j20_native.py:101-109`）：全树 **15,874 条唯一路径 / 15,874 个不同 oid**；指向 113589 的唯一路径是 **`$/GFX/Everything/GfxProperties`**（token 下标 `[0 '$', 8 'GFX', 56 'Everything', 9885 'GfxProperties']`）。全树含 `GfxProperties` 的路径仅此 1 条。
- **全包扫描**：`data/orig/_ndfL_131544.orig`（`core/edat.py`）**2,664** 个 ndfbin，0 解析失败；仅 **1 个文件**声明 `TGfxProperties`：`pc\ndf\patchable\gfx\everything.ndfbin`，**1 个实例**。其余 2,663 个（含全部 map/scenario、system3d）0 个本类。**它是全包唯一实例。**
- **入边**：对全库 126,019 个对象的所有属性递归遍历（List/MapList 的 key 与 value、Map）→ 指向 #113589 的 ObjectReference **0 条**；无 Map 键；无 type 0x09 Reference。**出边 ObjectReference 0 条**。
- **单位**：`Unit_T34_85M #19914` 的 ObjectReference BFS 闭包 **295** 个对象，0 个本类；因入度=0，任何 `TUniteAuSolDescriptor` 根都到不了它。`data/editor/project.json` 中 `TGfxProperties` / `GfxProperties` / `113589` 计数均为 0。
- **编辑器**：通用表编辑器 `TableStore.tables()['others']` 含 `{id:'TGfxProperties', count:1, title:'图形属性', title_source:'auto'}`；`table_page` 返回 1 行 #113589，列 `World / TransTableReference / 世界对象引用(auto-exact)`，单元格 `TRAN:$`（编辑文本 `tran:$`）。`core/deep_clone.py` 的 `CLONE_CLASSES` 12 个类不含本类。

### 1.4 全库 `World` / `World3D` 对照（同类 schema 的旁证）

全库声明名为 `World` 的属性共 **6 类 12 次使用**，**全部 = TRAN[0] `$`**：

| 类 | 次数 |
|---|---:|
| `TMetaCircleDrawer` | 7 |
| `TVisionCircle3Renderer` | 1 |
| `THelperVisibility` | 1 |
| `TUnitLevelBuildViewDescriptor` | 1 |
| **`TGfxProperties`** | **1** |
| `TMimeticWorldDescriptor` | 1 |

另 `TWorldInterface.World3D` 1 次也是 TRAN[0] `$`。全库 `TransTableReference` 取值为 0 的共 **13 次**，恰为这 13 处（7 类）——没有一个无关字段碰巧用 0。这说明 `$` 是这一族「世界上下文」字段的统一默认 token。

## 2. `World` 的语义：默认 3D 世界

### 2.1 文字 NDF 样本（rd_mod WSD）

`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd` 有 3 个 `TMetaCircleDrawer` 块（行 **950 / 975 / 1002**），每个都写：

```text
World : t09 = $/M3D/Scene/DefaultWorld
```

同文件仅这 3 处 `World` 字段。`t09` 在 WSD 里同时用于 ObjectReference 与 TransTableReference（都是引用值），不要把它读成 0x09 的「Reference」类型。

### 2.2 路径实体在 scene.ndfbin

`data/orig/NDF_Win_131544.orig` → `pc\ndf\nonpatchable\system3d\scene.ndfbin`（21,943 B；1,061 对象 / 76 类 / 438 TRAN / **397** EXPR 路径）：

- EXPR 路径 **`$/M3D/Scene/DefaultWorld` → oid 142**，对象是 **`TWorld3D`**（class 9）。
- `TWorld3D` 只声明 1 个属性 `LightingEnvironment`；#142 的值 → **#24 `TLightingEnvironment`**（class 15）。
- scene 里 `TWorld3D` 共 10 个：`#10, #142, #247, #368, #381, #944, #945, #946, #953, #954`；对应路径另有 `DoppelgangerWorld (#247)`、`WorldSticker`、`WorldHQHighRes`、`WorldInterface2D` 等。

所以：**若 WSD 的展开在当前构建成立，`World` 的语义目标就是 scene 的默认世界 TWorld3D #142**。但从编译值到这条路径的规则**未知**（见下）。

### 2.3 编译值与 WSD 全路径的落差（必须记住）

- 本 NDF 的 `World` 值就是 **TRAN[0] `$`**（根 token），不是 `DefaultWorld`（TRAN[3]）、也不是 scene 里的 `142`。
- 同一文件里很多其它 `TransTableReference` 的编译值就是 WSD 路径的 **leaf token**（如 `TextureMotherCountryForInterface` 的 `CommonTexture_MotherCountryFlag_CHI`，WSD 是 `$/UI/Components/...`）。但 `World` 这一族全是根 token `$`——不能按「把 leaf 填进去」的惯例去“修正”它。
- 可能解释（未证）：`$` 是「该类字段取默认世界」的简写；或由加载器结合字段类型 `checkedptr<TWorld3D>` 去解析。究竟是哪一种，GPR-T1/T2/T6 才能分清。

## 3. EXE 侧证据（只读扫描 + capstone 反汇编）

> `data/orig/WarGame3.exe.orig`：30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`。未启动游戏。
> 所有地址为这次构建的静态 VA；换构建不要照搬。

### 3.1 RTTI 与类注册

- `re_rtti.txt:5863`：`01E92000 .?AVTGfxProperties@Eugen@@`；`:5864`：`01E92028 .?AV?$TSingleton@VTGfxProperties@Eugen@@$0A@@Meta@Eugen@@`；紧随 `:5865-5868` 是 `TGfxInstancePorteur / WithMobile / WithEffets / WithScaleSource`（同族符号相邻）。
- 类名串：ASCII 文件偏移 `0x15924f4`（VA `0x19930f4`）`'TGfxProperties'`，代码里唯一引用 `0x97d5d3`（在 getter `0x97d570` 内）；RTTI 串在文件 `0x1a91404 / 0x1a9143a`（VA `0x1e92004 / 0x1e9203a`）。EXE 中 `'TGfxProperties'` 的 ASCII 出现共 3 处；`_gfx.TGfxProperties` 0 命中（没有 Lua 绑定串）。
- 类 getter **0x97d570**：若 `[0x202d728]` 为空则分配 `0xac` 字节（0x529250），再 `push 0; push 0x24; push 0x19930f4("TGfxProperties"); push 0x982f10`（工厂）、`push [0x2011cd4]`；`call 0x54f140`；结果存 `[0x202d728]`。唯一直接 `call 0x97d570` 的代码位置是 `0x985cc1`（类属性注册派发器）。

### 3.2 实例布局、vtable、属性偏移

- 工厂 **0x982f10**：`mov ecx,[0x202d728]; push 0x24; call 0x556f90` → edi（0x24 字节实例）；`mov [0x202d600], edi`；`[edi]=0x19928ec`、`[edi+0xc]=0x1992918`；随后 `mov dword [edi+0x1c],0`、`mov dword [edi+0x20],0`。
- vtable（读 COL→TypeDescriptor）：`0x19928ec` → `. ?AVTGfxProperties@Eugen@@`；`0x19928e4` → `. ?AV?$TSingleton@VTGfxProperties@Eugen@@$0A@@Meta@Eugen@@`；`0x1992918` 的 COL `cdOffset=12`，TypeDescriptor 同名（次 vtable，this 调整 −12）。
- **属性注册 0x985f30**（TGfxProperties 的注册回调）：`push 0x1c; push 0; push 0x193e77c("World"); call 0x6dd1f0`（建字段描述符）；`mov ecx,esi; push eax; call 0x5658a0`（加入类）。→ 唯一属性名 **World** ↔ 原生偏移 **+0x1c**。
- **World getter 0x57e030 = `mov eax,[ecx+0x1c]; ret`**；**+0x20 getter 0x58d930 = `mov eax,[ecx+0x20]; ret`**。这两个是「按偏移取字段」的通用 getter 形态：全 `.text` 到 0x57e030 的 call 有 **83** 处、到 0x58d930 有 **53** 处；不能把所有调用者都算成本类消费者。真正消费者要以全局实例指针 `[0x202d600]` 定位。

### 3.3 直接使用全局实例 `[0x202d600]` 的代码

`.text` 中该 4 字节模式共 **30 处**，按函数边界归类属 **23 个不同函数**：

- **27 次加载**（20 次 `mov ecx`、7 次 `mov eax`）；
- **2 次清零**（`0x97a87d` 在 `0x97a830`（TSingleton Meta 的析构）；`0x97b332` 在 `0x97b2b0`（TGfxProperties 析构））；
- **1 次赋值**（`0x982f80`，工厂）。
- 约 **20 个非构造/析构函数**是实际消费者。

| 使用点 | 代码 / 作用 |
|---|---|
| `0x973bc2` | `mov ecx,[0x202d600]; jmp 0x57e030`（tail-call World getter） |
| `0x97cd83`、`0x988da6` | `mov eax,[0x202d600]; mov eax,[eax+0x1c]; ... [eax+0x34]`（经 World 再解引用） |
| `0x999741`（fn `0x999710`） | `mov ecx,[0x202d600]; call 0x57e030; mov ebp,[eax+0x34]` |
| `0x98c16b`（fn `0x98c0d0`） | 把 `[0x202d600]+0x1c` 传给 0x7f31e0；该函数地址出现在 **TGfxInstanceWithMobile / TGfxInstancePorteur / TGfxInstanceUnderCursor** 的 vtable |
| `0x989928`（fn `0x989800`） | 取 `[0x202d600]+0x20` → ebx；fn 0x989800 在 **TGfxInstancePorteur** vtable |
| `0x9725a6`（fn `0x972590`） | 经 0x58d930 取 +0x20 对象后 call 0x99c320；fn 在 `TBaseUniteSelectionHelper<TGfxInstanceBillboard…>` vtable |

→ 消费者就是 **TGfx 实例（Porteur/Mobile/UnderCursor/Billboard…）与选中辅助层**，读 `World` 得到世界指针再访问 world+0x34。

### 3.4 运行期槽 `+0x20`（NDF 中没有）

- 构造清 0；`0x634340` 是 setter（`mov [ecx+0x20],eax; ret 4`）；`0x991ff3`、`0x992b28` 在 `[0x202d600]` 上调用它设值。
- 被 0x58d930 取出后的使用点是容器式操作：`0x99c320`（带 hash 运算的插入，形似哈希表）、`0x9450a0`（往 this+0x2c 的 vector 追加）、`0x9a0d10`（从 this+0x34 的 vector 移除），以及若干 TGfxInstance 方法。
- **类型/语义未定**；NDF 只有 `World`，schema 严格，不能写 `+0x20`。

## 4. 怎么用 / 怎么改

### 4.1 读（只读安全）

- `python core\ndf_explore.py object 113589 --depth 1` → `TGfxProperties #113589 (1 properties set)` / `World TransTableReference TRAN[0] $`。
- 或通用表编辑器（TableStore）：它不在 curated 指南表里，在 **others**：`{id:'TGfxProperties', count:1, title:'图形属性', title_source:'auto'}`；唯一行 #113589，列 `World`，值 `TRAN:$`。
- 定位键：类 `TGfxProperties`（class 252）、id **113589**、EXPR `$/GFX/Everything/GfxProperties`、TOPO top。**不要按名字搜**（无 debug name）。
- `/unit` / 单位模块图 / `data/editor/project.json` 都到不了它；deep_clone 也不会复制它。

### 4.2 改（唯一可编辑格 = `World`）

- 表编辑器文本：原版写 `tran:$`；候选写 `tran:DefaultWorld` 等。结构化值 `{"$tran": "$"}`（`docs/UNIT_EDITOR.md:57`、`docs/TABLE_EDITOR.md:129`）。
- **不要**写 `@id`、`str:`、数字。`core/ndf_edit.py` 的 `NdfEditor.set_scalar` **不支持 T_TRANSTABLE，会抛 TypeError**；改它要走 `TableStore.set_cell`（或直接改 4 字节值）。
- 改前备份、只在隔离副本上试：`#113589.World` 是**全局单例唯一槽**，没有 per-unit 隔离。只想改某个单位的光环/路径/圈，应改各自描述符的 `World`（如 `TMetaCircleDrawer.World`、`TGfxDescriptorPath.World`）或整链 clone。
- 候选 token 只能在 `everything.ndfbin` 的 TRAN 里找：`3 DefaultWorld`、`55 WorldFloorForIAProxy`、`13344 World_Constante`、`13345 WorldInterface`（以及 14 个 `WorldImpact_*`）；原版唯一值 0 `$`。这些是否可用/是否等价于默认世界**未知**（见 §9）。

### 4.3 不要做

- **不要 clone #113589 指望替代它**：它是 TSingleton、以 EXPR 名 `GfxProperties` 命名、并是 TOPO top；克隆件没有 EXPR 路径，引擎不会自动改用克隆件。要造第二实例需同时改 TOPO + EXPR 树（仓库**没有** EXPR 写工具），且引擎按类单例还是按 EXPR 名取用未证。
- 不要改 TRAN 表项本身；不要改 scene.ndfbin 的 TWorld3D #142，除非做跨文件实验。
- 不要把它挂进任何单位 `Modules`（没有 ControllerName/InitStage）；不要指望 `/unit` 显示它。
- 不要用 `World` 字段做单位级开关；它是全局世界上下文。

### 4.4 改后校验

- 读回 `n.objects[113589].props` 仍为 1 项 `(1459, type 0xAAAAAAAA, value=期望下标)`；
- `top=True` 与 EXPR `$/GFX/Everything/GfxProperties` 仍指向 113589；类声明/对象数不变；
- 若在 TableStore 的 edits 里改，`row_detail(113589)` 的 `text` 应为 `tran:...`、`json` 为 `{"$tran":"..."}`。

## 5. 邻近概念 / 别混

| 对象 | 关系 |
|---|---|
| `TGfxBuilder`、`TGfxDescriptor*`、`TGfxInstance*` | 同 GFx 家族；`TGfxBuilder` 是 24 条 3D info-panel 预设的顶层构建入口，与 TGfxProperties 之间**无 NDF 引用**。`TGfxInstance*` 是运行期类（不在 375 个 NDF 类中）——正是读本类 `World`/`+0x20` 的消费者族 |
| `TMetaCircleDrawer.World`（7）、`TVisionCircle3Renderer.World`、`THelperVisibility.World`、`TUnitLevelBuildViewDescriptor.World`、`TMimeticWorldDescriptor.World` | 同名同类型同值（TRAN[0]）的**各自对象字段**；改本单例的 World 不会改它们，反之亦然 |
| `TWorldInterface.World3D`（1） | 也是 TRAN[0] `$`；名字不同（World3D），是另一全局对象的字段 |
| `TWorld3D`（scene.ndfbin，10 个） | 世界实体（只有 LightingEnvironment）；`DefaultWorld` #142 是 `World` 语义上的目标。它们不是 375 类（在 scene，不是 everything） |
| `TBaseUniteConstantes`、`TBase_Apparence_Constante`、`TCurrentSavingVersion` 等 | 同模式：`TSingleton` + 0 入边 + top + EXPR 命名的全局常量单例；本类只是「GFx 世界上下文」这一只 |
| `TAreaEffect` / 其它 `TransTableReference` 字段 | TRAN 是跨类型复用的通用名字池；字面名不总等于语义（见 TAreaEffect 深档）。本类 World 同理 |

## 6. 坑（取舍要点）

1. **不是模块**：没有 `ControllerName`/`InitStage`；不要加进 `Modules`，也不在任何单位闭包里。
2. **`World` 是 TransTableReference**：`$` 不是对象 #0、不是字符串 `'World'`、不是文件路径；不要写 `@0` / `str:`。
3. **自动中文义只是直译**「世界对象引用」（auto-exact）；实际不是 ObjectReference。
4. **别与同名 `World` 字段混**：全库 6 类 12 处都 = TRAN[0]；`TWorldInterface.World3D` 也是 0。它们各属各自对象。
5. **全局单例**：改 `#113589.World` = 全局；没有 per-unit 隔离。
6. **clone 无用**：TSingleton + EXPR 名 + TOPO 都指 #113589；克隆件没有 EXPR 路径。
7. **全包唯一**：2,664 个 ndfbin 仅 everything 1 个实例；不要把 scene 里的 10 个 TWorld3D 当成本类实例。
8. **编译值 ≠ WSD 全路径**：原值是 `$`（根 token），不是 `DefaultWorld` 或 `$/M3D/Scene/DefaultWorld`。改它前先实验。
9. **World 目标实体在 scene.ndfbin**：`$/M3D/Scene/DefaultWorld` → TWorld3D #142；其 NDF 只有 `LightingEnvironment`，EXE 读的 `[world+0x34]` 不是 NDF 字段。
10. **没有 NDF 引用图入口**：0 入/0 ObjectReference 出；入口是 EXPR 名、TOPO、EXE 的 TSingleton。「0 入边 ≠ 无用」。
11. **`+0x20` 不是 NDF 字段**：schema 严格，写 schema 外属性会被拒；表编辑器没有它。
12. **类型证据是旁证**：`checkedptr<TWorld3D>` trait 来自 `TMetaCircleDrawer.World`（re_rtti.txt:2841），本类属性由通用 0x6dd1f0 注册，没找到本类自己的 trait 行。
13. **运行时未测**：哪些模式读它（军械库 3D 预览 / 战斗 / 动态战役 / ShowRoom）、场景切换是否重绑 World，全未实测；静态 0 入边也不证明运行时不影响 T-34。

## 7. 证据摘要

- **文件**：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top。
- **类/实例**：class 252；1 实例 #113589；PROP 仅 1459 `World`；对象属性仅 1 个 `(1459,0xAAAAAAAA,0)`；无名字；top=True。
- **引用**：全库递归扫描 0 条入边；0 条 ObjectReference 出边；T-34 295 对象闭包 0；project.json 0。
- **TOPO/EXPR**：TOPO 第 11044 位（0-based）；EXPR `$/GFX/Everything/GfxProperties`（15,874 条唯一路径中的 1 条）。
- **全包**：`_ndfL_131544.orig` 2,664 ndfbin → 仅 everything 1 文件 1 例。
- **World 普查**：6 类 12 个 `World` + 1 个 `World3D` 全 = TRAN[0] `'$'`（全库 TRANSTABLE 值 0 恰 13 次）。
- **文字 NDF**：`Type_85_IIA_CHI.unit.wsd:950/975/1002` → `World : t09 = $/M3D/Scene/DefaultWorld`。
- **scene.ndfbin**：`$/M3D/Scene/DefaultWorld` → TWorld3D #142（LightingEnvironment → #24 TLightingEnvironment）；TWorld3D 10 个。
- **EXE**：RTTI 5863-5864；类 getter 0x97d570（[0x202d728]；工厂 0x982f10；0xac 字节类对象）；工厂分配 0x24 字节实例 → [0x202d600]；vtable 0x19928ec/0x1992918/0x19928e4；属性注册 0x985f30 → World @ +0x1c；getter 0x57e030 `mov eax,[ecx+0x1c]`；+0x20 getter 0x58d930；30 处 `.text` 直接引用 [0x202d600]（23 函数；27 加载 + 2 清零 + 1 赋值）；约 20 个消费者，含 TGfxInstancePorteur/WithMobile/UnderCursor vtable 函数。
- **旧审计**：`component_audit.json:6362,42924` count 1 / sample 113589 / prop_count 1 / documented_props 0 / missing_props ['World']。
- 未改任何 NDF、未启动游戏；临时脚本在 `%TEMP%`，不属仓库。

## 8. 来源

- `docs/modules/DEEP_PLAN.md` §2。
- `data/reports/schema_reference.json:22252-22268`、`data/reports/schema_classes.json:146`、`data/schema/unit_schema/class_schema_all.json:5376-5388`、`docs/UNIT_SCHEMA.md:557`。
- `docs/NDF_DATA_GRAMMAR.md:54-59,71-80`（值类型 / 严格 schema / 无继承 / 稀疏实例 / 标识符）。
- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`（grep 0 命中，旧浅层未覆盖）。
- `docs/modules/deep/TMetaCircleDrawer.json` / `.md`（World 7/7 = TRAN[0]；RTTI `checkedptr<TWorld3D>`）。
- `docs/modules/deep/TContinuousSoundImpactHappening.json`（`TMimeticWorldDescriptor.World` 同型）、`TBaseUniteConstantes.json`（TSingleton 单例模式对照）、`TGfxBuilder.json` / `TViewVariantDescriptor.json`（GFx 家族与 EXPR 命名背景）。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd:950,975,1002`。
- `archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93-116`（EXPR 解析法）。
- `archive/shelved/reverse_engineering/re_rtti.txt:5863-5868,2841`；`re_xrefs.pkl`（另用 capstone 5.0.7 直接扫 EXE）。
- `data/orig/WarGame3.exe.orig`；`data/orig/_ndfL_131544.orig`；`data/orig/NDF_Win_131544.orig` → `scene.ndfbin`。
- `data/editor/project.json`；`core/deep_clone.py`；`core/table_store.py:175-216,398-419,567-589`；`docs/TABLE_EDITOR.md:129`；`docs/UNIT_EDITOR.md:57`。
- `archive/shelved/bigmek_data/schema/component_audit.json:6362,42924`。
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md`（通读；0 命中）；`archive/research/rd_mod-src/development/docs/*.md`（grep 0 命中）。
- web_search 2026-12-22：`"TGfxProperties" Wargame Red Dragon`、`"TGfxProperties" Eugen NDF`、`Wargame Red Dragon NDF World TransTableReference GfxProperties` → 无相关命中（仅 SweetFX 预设、PCGamingWiki、无关学术结果）。

## 9. 测试规格（全部 not_run；由 lead 统一测试通道执行，本子 Agent 不启动游戏）

| ID | 规格 | 判读 |
|---|---|---|
| **GPR-T1** | 副本把 #113589.World 从 TRAN[0] `$` 改成 TRAN[3] `DefaultWorld`（只改 4 字节；EXPR/TOPO 不动）；主菜单→军械库→带 T-34 遭遇战，看日志与 3D 元素（选择圈/路径/视野圈/3D 标签）。原版对照 | 若 GFx 整体异常/消失或日志报 world 取不到 → 值参与解析世界上下文；无变化 → token 被忽略或与 `$` 等价 |
| **GPR-T2** | 副本：A World=0xFFFFFFFF；B=TRAN[55] `WorldFloorForIAProxy`；C=TRAN[13344] `World_Constante`。分别启动进战斗/军械库 | 稳定回退→有默认世界；全挂/崩溃→须解析为 TWorld3D 实体 |
| **GPR-T3** | 把 #113589 的 World 属性整条删掉（留空对象、top/EXPR 不变）；启动 | 仍正常→缺省即默认世界；全缺/报错→必须显式有值 |
| **GPR-T4** | clone #113589（World 设别的 token）并令其为 TOPO top；另一臂再把 EXPR `$/GFX/Everything/GfxProperties` 的 oid 改成 clone（需 EXPR 写工具） | 只有改 EXPR 才生效→按路径查；clone 直接生效→按类枚举；都不生效→固定原单例/按 id |
| **GPR-T5** | 只把 EXPR 叶子 token 9885 `GfxProperties` 改名（等长、已存在 token），对象/值/TOPO 不动，重算 EXPR/TOC；启动 | 加载错误/GFx 失效→按 EXPR 名查；无变化→按类单例/TOPO 取用 |
| **GPR-T6** | scene.ndfbin 副本：把 `$/M3D/Scene/DefaultWorld` oid 从 142 改 247（DoppelgangerWorld），或只改 #142 的 LightingEnvironment；启动战斗比较光照/3D 元素 | 随 scene 改动变化→World=DefaultWorld 解析成立、World 与场景默认世界同实体 |
| **GPR-T7** | 离线回读：TableStore.set_cell(113589,'World','tran:DefaultWorld') → row_detail text/json 应更新，`NdfEditor.set_scalar` 应拒绝（TypeError）；确认 /unit 无入口、project 0、CLONE_CLASSES 无本类 | 验证写入链路与隔离性（本轮只做只读部分） |
| **GPR-T8** | 调试器：对 [0x202d600]+0x20 下写 watch / 0x634340 断点，看谁何时设置 +0x20 及其类型；对 +0x1c watch 看场景切换是否重写 World | 确认 +0x20 容器身份与 World 生命周期 |

## 10. 未知项（open questions）

1. **语义边界**：数据只有 `World` 一个字段，类名是泛称；本档定为「GFx 全局世界上下文单例（+ 运行期容器槽）」，依据是 TSingleton、World 类型/取值与 TGfxInstance*/选择 helper 使用点，**未反编译完整消费者、未实机验证**；+0x20 容器是否承担其它「properties」未知。
2. **+0x20 槽**：类型/用途/何时设置未定（构造 0；0x634340 可写；使用点形似 hash/vector 容器）。
3. **`World=TRAN[0] '$'` 如何解析到 TWorld3D #142**：WSD 写全路径，编译值只是根 token；是类型驱动的默认解析还是另有规则？换 token 会怎样？
4. **引擎如何取单例**：TSingleton、TOPO top、EXPR 名三条线索并存；按类、按名还是枚举 TOPO？clone/删除/改名后果未知（GPR-T4/T5）。
5. **何时/哪些模式读**：军械库 3D 预览、ShowRoom、动态战役、战斗是否都用它？场景切换是否重绑 World？静态数据无法回答。
6. **为什么类叫 Properties（复数）却只有 World**：是留作全局属性桶、还是其它字段只在运行期（+0x20）？
7. **本类 World 的类型是否 direct `checkedptr<TWorld3D>`**：trait 证据来自同名字段 TMetaCircleDrawer.World；本类未见专属 TPropertyTraits。
8. **`[world+0x34]` 是什么**：TWorld3D 的 NDF 只有 LightingEnvironment；+0x34 是运行期成员/别类布局，未继续逆向。
9. **其它构建/旧包**是否有第二个实例（本档只扫 `_ndfL_131544.orig` 的 2,664 文件 + everything/scene）。
10. **无 Lua 绑定串** → 是否纯 C++ 内部单例、脚本不可见？
11. **静态 T-34 闭包 0** 不证明运行时不影响 T-34：它本来就是全局按类/名取用；需 GPR-T1/T6 类实验。
