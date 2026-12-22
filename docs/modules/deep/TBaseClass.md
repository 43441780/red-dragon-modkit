# TBaseClass · 基础类（空对象 / EXPR 命名空间锚点）（深度档案）

> 状态：**needs_test** ｜ 置信度：**确定**（结构/计数/路径为只读复算确定；运行时消费点未实测）
> 作者：`deep-baseclass` ｜ 更新：2026-12-22
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top）+ `data/orig/_ndfL_131544.orig`（全包 2,664 个 ndfbin 只读扫描）+ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；imagebase `0x400000`）。
> 机器可读版：[`data/modules/deep/TBaseClass.json`](../../../data/modules/deep/TBaseClass.json)
> **未启动游戏、未修改 NDF / EXE / 其它档案。** `tests` 全部是 `not_run` 的实验规格。

---

## 0. 一句话

**TBaseClass 是 Eugen RTTI 的通用基础类（`TBaseClass@RTTI@Eugen@@`），在 NDF 数据层却是一个 0 声明属性的空对象类；它的实例不靠字段、只靠 EXPR 导出路径命名，被大量用作 EXPR 子树的“命名空间/容器锚点”，偶尔也作为通用引用的空占位目标。**

| 问题 | 结论 |
|---|---|
| 它是什么 | RTTI 基础类的 NDF 空对象形态。**不是**单位模块，**没有**可填属性；语义只在类名与 EXPR 路径/子树上 |
| 实例 / 声明属性 | `everything.ndfbin` **1** 个（`#123110`）/ **0** 条声明属性 |
| 唯一实例 | `#123110`，top=True，8 字节记录 `6d010000abababab`，EXPR `$/GFX/Everything/LocalisationConstantes` |
| 它的“名字” | 没有 `ClassNameForDebug` / `_ShortDatabaseName`；**只有 EXPR 导出路径** |
| 它的“内容” | 10 个直接 EXPR 子节点 `#123111`–`#123120`，全是 `TEugBWideString` 的本地化字典名常量（LANG…BRIEFING） |
| 引用谁 / 被谁引用（everything） | 出边 **0**、入边 **0**（全库 385,812 条 ObjectReference 中无一条指向它） |
| 全包分布（关键补充） | `_ndfL_131544.orig` 的 2,664 个 ndfbin 中 **1,186 个文件共 1,294 个 TBaseClass**；全为 0 属性、top=True、恰 1 条 EXPR 路径 |
| 全包角色 | 1,245 个有 EXPR 子节点（`MapInstance` 908、`LocalisationConstantes` 275、`GameSpecificMapConstantes` 46、`TerrainMultiScaleGenerator` 46、M3D 动态战役材质组 13、UI 子命名空间 3）；49 个叶（`GameSpecificMapConstantes` 46、`GameplayDXFSurfaceName` 2、`ShaderForLevelBuild_CaseInfoKey` 1） |
| 全包 ObjectReference 入边 | **4 条**，全在 `shaders.ndfbin`，4 个 uniform 的 `Key` → `#323`（叶，`$/M3D/Shader/ShaderForLevelBuild_CaseInfoKey`） |
| 在 T-34 里？ | **不在**。`Unit_T34_85M #19914` 的 295 对象闭包里 0 个 TBaseClass；`data/editor/project.json` 也没有 |
| 能不能加字段/当模块 | **不能**。NDF 严格 schema、无属性继承；TBaseClass 在 PROP 表中 0 行 |
| 最大坑 | 把 RTTI 层的 `DatabaseName`/`ClassName` 只读元信息当 NDF 字段；把 `deep_state` 的 count=1 当全包；以为 0 入边=死数据而忽略 EXPR 路径 |

> ⚠️ **给 lead 的统计口径提示**：`data/modules/deep_state.json` 的 `count: 1` 是 **everything.ndfbin** 的单层统计；跨 2,664 个 ndfbin 的全包复核是 **1,294 个实例 / 1,186 个文件**。两数都真，但范围不同。

---

## 1. 它是什么 / 不是什么

### 1.1 RTTI 层：真的叫 “TBaseClass” 的基础类

- `archive/shelved/reverse_engineering/re_rtti.txt:300`：`01DE8ACC .?AVTBaseClass@RTTI@Eugen@@`（另有 L304 `.?AVTInScopeMetaClass@TBaseClass@RTTI@Eugen@@` 的等价模板实例；L227–230 等 `TPropertyTraits<refptr<TBaseClass>>`）。
- 多份深档解出的 `COL → ClassHierarchyDescriptor → BaseClassArray` 都把 TBaseClass 放在基链里，例如：
  - `TDebugLabelDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`（`docs/modules/deep/TDebugLabelDescriptor.md:301`）；
  - `TCityLabelDescriptor → TText3DDescriptorAbstract → TBaseClass → …`（`TCityLabelDescriptor.md:286`）；
  - `TGfxDescriptorRotor → TGfxDescriptor → TBaseClass → TAbstractBaseClass → …`（`TGfxDescriptorRotor.md:239`）。
- **EXE 类描述符 getter**：`VA 0x557e30`（file offset `0x157230`）在 `[0x2011cd4]` 缓存；为 0 时：
  - 分配 `0xac` 字节的类描述符；
  - push 类名字串 VA `0x194cfc8`（file `0x154c3c8`）→ 我们实测该字节串就是 `TBaseClass\0`；
  - ctor `0x561e00`；调用 `0x54f1a0`；写 vtable `0x194c52c`；最后存 `[0x2011cd4]`。
  - 既有深档也把 `0x557e30` 注为 TBaseClass getter：`TGFxInstanceDirectRenderHandler.md:144`、`TFeedbackLabelDescriptor.md:232`。
- `re_xrefs.pkl`：`0x557e30` 有 **722 条 `call 0x557e30` xref（722 个 caller 地址）**。与“许多 descriptor getter 先获取/确保 TBaseClass 类描述符”的用法吻合（未逐个 caller 反汇编命名）。
- EXE 字串另见：`TBaseClass.DatabaseName is read-only`（0x15a12b0）、`TBaseClass.ClassName is read-only`（0x15a12d8）、`_rtti.TBaseClass`（0x15a12fc）——这是 RTTI/Python 层的**只读元信息**，不是 NDF 数据对象字段。

> 结论：**RTTI 层的 TBaseClass 是实打实的基础类/类型注册**；但 NDF 数据对象并不因“是它的子类”就继承任何属性（见 §2）。

### 1.2 NDF 数据层：0 声明属性的空对象

- `everything.ndfbin`：CLAS 第 **365** 号是 `TBaseClass`；`PROP` 表中 `class_id==365` 的声明 **0 条**。
- 该类唯一对象 **`#123110`**：
  - `class_id=365`，`top=True`，**0 个属性**；
  - 原始 OBJE 记录只有 **8 字节**：`6d010000 abababab`（u32 365 + `END_MARK`）；
  - offset `18202439`，下一对象 offset `18202447`；
  - 没有 `_ShortDatabaseName` / `ClassNameForDebug`（它俩都是属性，当然不存在）。
- 因此它没有“每个声明属性的含义/典型值/改法”可写：**`key_fields = []`，覆盖 0/0**。可改的只有它的**外部身份**（EXPR 路径/EXPR 子树）以及（shaders 层的）谁指向它。

### 1.3 不是单位模块 / 不在 T-34

- 没有 `ControllerName` / `Selection` / `InitialFlagSet` 等模块字段。
- `Unit_T34_85M #19914` 的 295 对象 ObjectReference 闭包中 **0 个 TBaseClass**；全库没有任何单位/模块属性指向它。
- `data/editor/project.json` 中 grep 不到 `TBaseClass` / `123110` → 现有 `/unit`、`unit_editor.py` 不会覆盖本类。
- 所以：**不要在拼装器里把 TBaseClass 当模块模板挂到单位上**。它属于“全局 EXPR 命名空间/常量组织”的数据，不属于单位实例图。

### 1.4 容易混淆的邻居

| 对象/类 | 关系 / 区别 |
|---|---|
| **`TBaseClass`（本类）** | NDF：0 属性空对象；实例靠 EXPR 路径命名；RTTI：`TBaseClass@RTTI@Eugen@@` |
| `TAbstractBaseClass` | RTTI 元类链中 TBaseClass 的基类（再上到 `TWeakAndRefCountableWithVirtualDestructor` 等）；不是 NDF 375 类之一 |
| `TEugBListPBaseClass` / `TEugBDicoPBaseClass` / `TEugBPBaseClass` / `TEugBBase` | Eugen 的 TEugB* 动态值容器/基类（有 `Value`、列表/字典等）；**不同族**。不要因名字同含 `BaseClass` 混用 |
| `FxEvent_OnAddToWorld` / `FxEvent_OnRemoveFromWorld` | 0 属性事件标记类（3+3 实例）；是**被引用的事件对象**，不是命名空间根；本类则是 EXPR 容器/路径锚点 |
| `TBaseClass` RTTI 的 `DatabaseName` / `ClassName` | Python/RTTI 层只读元属性；**不是** NDF 的 `PROP` 声明 |
| `Unit_T34_85M` / `TUniteAuSolDescriptor` / `TWeaponManagerModuleDescriptor` | 单位/模块链；与本类无 ObjectReference 关系，T-34 闭包交集 0 |
| `TUniteAuSolDescriptor.Modules[...]` | 模块表槽位；本类没有模块契约，不能作 controller 目标 |

---

## 2. Schema：TBaseClass 的全部声明属性 = 0 条

| 检查 | 结果 |
|---|---:|
| `CLAS[365]` | `TBaseClass` |
| `PROP` 中 `class_id==365` 的行 | **0** |
| `data/schema/unit_schema/class_schema_all.json` 的 TBaseClass 条目（L1203） | `{"objects": 1, "property_count": 0, "properties": {}}` |
| `data/reports/schema_reference.json` | **365 键，无 TBaseClass**（不是漏；见下） |
| `data/reports/schema_classes.json` | 375 名单含 TBaseClass（第 22 位） |
| `key_fields` | `[]`（按 DEEP_PLAN §2：覆盖 0/0；没有 name/type/meaning/typical/edit_tip） |

### 2.1 为什么 schema_reference 没有它

`core/schema_reference.py:526–572` 的 `collect()` 先建 `props_by_class = defaultdict(list)`，`for p in m.n.properties: props_by_class[owner].append(p)`，然后**只遍历 `props_by_class.items()`** 输出类。TBaseClass 没有任何 PROP 行，所以永远不进 schema_reference；这不是解析漏类。

### 2.2 三个易混点（schema_clarification）

1. **“基础类”不等于 NDF 继承字段。** NDF 语法没有属性继承（`docs/NDF_DATA_GRAMMAR.md` §1.3 规则 2/4；PROP 按类重复声明）。TBaseClass 在 PROP 0 行 → 实例只能 0 属性。硬写未声明属性违反严格 schema（原文实测：602,046 次使用、0 次越界）。
2. **RTTI 的 `DatabaseName`/`ClassName` 不是数据字段。** EXE 有 `TBaseClass.DatabaseName is read-only` / `TBaseClass.ClassName is read-only` 字串，属于 RTTI/Python 只读元信息；NDF 对象没有这两个属性，不要在对象页造它们。
3. **名字里带 BaseClass 的别的类不是它。** 见 §1.4。

### 2.3 可改什么？

- **不能**给 `#123110` 加属性、改 `Value` 之类（它没有 `Value`）。
- **能**改的是：EXPR 树里的路径 token / 它和子节点的挂接；在更外层（shaders）改 `Key` 引用；或 clone 对象后在新 EXPR 位置使用。
- `_ShortDatabaseName` / `ClassNameForDebug` 也没有；**唯一可读名字就是 EXPR 路径的末段 `LocalisationConstantes`**。

---

## 3. everything.ndfbin 的唯一实例 `#123110`

### 3.1 记录级事实

| 项 | 值 |
|---|---|
| 对象 id | `123110` |
| class_id | `365`（`TBaseClass`） |
| top | `True`（`TOPO` 集合内） |
| props | `[]`（0 条） |
| raw | `6d010000abababab`（8 字节：class 365 + END_MARK） |
| offset / next | `18202439` / `18202447` |
| 邻居 | 前一对象 `#123109 TUIResourceTexture`；后一对象 `#123111 TEugBWideString` |
| debug name / 短名 | 无 |
| ObjectReference 入边 / 出边 | **0** / **0** |

### 3.2 名字：EXPR 路径与 10 个子节点

EXPR 树（`(u32 token, u32 oid, u32 child_count)` + child_count × u32 relative offsets；token→`n.trans`；解析方法同 `archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93–116`）：

- 全树 **15,874** 条路径，**全部唯一**；
- `#123110` 的唯一路径：**`$/GFX/Everything/LocalisationConstantes`**（父 `$/GFX/Everything`）；
- 10 个直接 EXPR 子节点全是 `TEugBWideString`，对应 `TEugBWideString` 深档的 10 个 `LocalisationConstantes/dico_*` 常量：

| 子 id | 子路径段 | Value | 说明 |
|---:|---|---|---|
| 123111 | `dico_lang` | `LANG` | 本地化字典名/符号常量（不是译文） |
| 123112 | `dico_input` | `INPUT` | 同上 |
| 123113 | `dico_interface_outgame` | `OUTGAME` | 同上 |
| 123114 | `dico_interface_options` | `OPTIONS` | 同上 |
| 123115 | `dico_interface_ingame` | `INGAME` | 同上 |
| 123116 | `dico_trophies` | `TROPHIES` | 同上 |
| 123117 | `dico_unites` | `UNITES` | 同上 |
| 123118 | `dico_maps` | `MAPS` | 同上 |
| 123119 | `dico_tutorial` | `TUTO` | 同上 |
| 123120 | `dico_briefing` | `BRIEFING` | 同上 |

> 子对象的 **Value** 来自 `docs/modules/deep/TEugBWideString.md` §3.4/§4.2（实测 `LANG`…`BRIEFING`，全 ASCII）；它们**不是译文**，真正的译文在 `.dic` 里。这里 TBaseClass 只是它们的 EXPR 父节点（命名空间），两者之间**没有** ObjectReference。

### 3.3 入/出边都 0

- 全库对象引用扫描：126,019 个对象展开 **385,812** 条 ObjectReference、120,572 个不同目标；无一条指向 `#123110`。
- `#123110` 自身 0 属性 → 0 条出边。
- **但“0 入边”不等于死数据**：它的名字是 EXPR 路径，下面挂着 10 个常量；EXE 里能找到 `$/GFX/Everything/`（0x1598398）、`$/MapIA/MapInstance/ScenarioLoader`（0x15a8a78）等路径字面，支持 EXPR 路径作为按名查找键的机制（具体读 `LocalisationConstantes` 的代码未定位）。

### 3.4 T-34 / 编辑器

- T-34 闭包（`Unit_T34_85M #19914`，295 对象）里 **0** 个 TBaseClass。
- `data/editor/project.json` 无 `TBaseClass`/`123110`；`/unit` 不会走到它。
- 如果表编辑器要展示它：**显示 0 个属性 + EXPR 路径 + 10 个 EXPR 子节点** 比显示空属性表单更准确。

---

## 4. 全包分布：1,294 个 TBaseClass（1,186 / 2,664 ndfbin）

> 本节是全档最重要的补充：**deep_state 的 `count: 1` 只是 everything.ndfbin 单层统计**；跨 `data/orig/_ndfL_131544.orig` 全包解析才发现这种空对象被大量复用。

### 4.1 扫描范围与口径

- 容器：`data/orig/_ndfL_131544.orig`；`core/edat.py` 枚举；**2,664 个 `.ndfbin` 全部 `ndf.Ndf` 解析成功（0 失败）**。
- 其中 **1,186 个文件**含 `TBaseClass`，共 **1,294 个实例**（全部 top=True、全部 props=[]、全部恰 1 条 EXPR 路径、声明属性全为 0）。
- 文件数/对象数分布：1 个实例的文件 1,092 个；2 个的 92 个（每张图的 `mapconstante`、`mapterrain` 各 2）；`shaders.ndfbin` 14 个；`ui/components.ndfbin` 4 个。
- 同一路径串可在不同文件重复（共 35 种不同路径串）；**同一文件内无重复路径**（检查 1,294/1,294 各恰 1 条且全文件无同路径重复）。

### 4.2 文件类型分布

| basename | 文件数 | TBaseClass 对象数 | 角色（多数） |
|---|---:|---:|---|
| `clustermap.ndfbin` | 317 | 317 | 场景 `$/ClusterMap/MapInstance` 271 个 + 地图 `$/ClusterTerrain/MapInstance` 46 个 |
| `cutscenevideos.ndfbin` | 271 | 271 | `$/CutSceneVideos/LocalisationConstantes`（10 子节点） |
| `mapia.ndfbin` | 271 | 271 | `$/MapIA/MapInstance`（27 子槽；场景 AI） |
| `hqloader.ndfbin` | 46 | 46 | `$/MapHQ/MapInstance`（2 子节点） |
| `mapconstante.ndfbin` | 46 | **92** | `$/MapConstante/MapInstance`（45 子节点）+ `…/GameSpecificMapConstantes`（叶） |
| `mapconstantelevelbuild.ndfbin` | 46 | 46 | `$/MapConstanteLevelBuild/MapInstance`（3 子节点） |
| `mapfin.ndfbin` | 46 | 46 | `$/MapObjects/MapInstance`（10 子节点） |
| `mapterrain.ndfbin` | 46 | **92** | `$/MapTerrain/MapInstance`（1 子节点）→ `…/TerrainMultiScaleGenerator`（14 子节点） |
| `skyloader.ndfbin` | 46 | 46 | `$/MapSky/MapInstance`（1 子节点） |
| `waterscene.ndfbin` | 44 | 44 | `$/M3D/Scene/MapInstance`（5 子节点） |
| `components.ndfbin` | 1 | 4 | `$/UI/Components/LocalisationConstantes`、`HorizontalPlacement`、`VerticalPlacement`、`OutOfBorderAction` |
| `shaders.ndfbin` | 1 | 14 | 13 个 `Material_DynamicCampaign_Area_Effect__*` 分组 + `ShaderForLevelBuild_CaseInfoKey` 叶 |
| `everything.ndfbin` | 1 | 1 | `$/GFX/Everything/LocalisationConstantes`（本档主实例） |
| `localisation.ndfbin` / `localisationpatchable.ndfbin` | 1 / 1 | 1 / 1 | `$/Localisation/LocalisationConstantes` / `$/LocalisationPatchable/LocalisationConstantes` |
| `fillers_gameplay_aride.ndfbin` / `..._tropical.ndfbin` | 1 / 1 | 1 / 1 | `$/TypeWarrior/GameplayDXFSurfaceName`（叶） |

（合计 17 个 basename、1,186 文件 / 1,294 对象。）

### 4.3 角色分布 & EXPR 子树

| 角色 | 实例数 | 子节点数 | 备注 |
|---|---:|---:|---|
| `MapInstance` 根（`$/MapIA`、`$/ClusterMap`、`$/ClusterTerrain`、`$/MapConstante`、`$/MapConstanteLevelBuild`、`$/MapObjects`、`$/MapTerrain`、`$/MapSky`、`$/MapHQ`、`$/M3D/Scene`） | **908** | 视类型 1–45 | 树根，绝大多数有子对象 |
| `LocalisationConstantes` 根（GFX/Everything、Localisation、LocalisationPatchable、CutSceneVideos、UI/Components） | **275** | 10 | 都下挂 10 个 `TEugBWideString` dico 名 |
| `GameSpecificMapConstantes` 叶 | **46** | 0 | 只有名字；可视为预留占位 |
| `TerrainMultiScaleGenerator` | **46** | 14 | 地形 loader/资源命名空间（嵌套 TBaseClass） |
| `Material_DynamicCampaign_Area_Effect__*` | **13** | 2 | 各 2 个 `TMeshMaterial` |
| `UI/Components` 子命名空间（HorizontalPlacement/VerticalPlacement/OutOfBorderAction） | **3** | 2 | 各 2 个 `TEugBInteger` |
| `TypeWarrior/GameplayDXFSurfaceName` 叶 | **2** | 0 | aride / tropical fillers |
| `ShaderForLevelBuild_CaseInfoKey` 叶 | **1** | 0 | 唯一有 ObjectReference 入边，见 §5 |
| **合计** | **1,294** | **15,850 子槽** | 1,245 容器 + 49 叶 |

- 直接 EXPR 子节点 15,850 个：**15,526 个指向实际对象**；另有 **324 个是 `oid=0xFFFFFFFF` 的无对象节点**（MapIA 270、`$/M3D/Scene` 44、`TerrainMultiScaleGenerator` 2 —— 共 316 个 TBaseClass 容器含这种无对象子节点）。
- 子节点类 top：`TEugBWideString` 3,834、`TClusterInitialisationWithSubClusters` 1,130、`TEugBString` 1,089、`TLocalisationDicoResource` 813、`TEugBFloat` 506、`TDualStateActivableControlUsingCameraHeight` 363、`TManuallyGeneratedTexture` 274、`TGameDesignDatabase` 271、`TScenarioLoader` 271 等。
- 有嵌套：`mapterrain` 的 `MapInstance`（1 子）→ `TerrainMultiScaleGenerator`（14 子）；`mapconstante` 的 `MapInstance`（45 子）里有 `GameSpecificMapConstantes` 叶。→ 证明 TBaseClass 可以多层嵌套作命名空间。

### 4.4 49 个叶 = 什么

- 46 × `$/MapConstante/MapInstance/GameSpecificMapConstantes`（每图一个；无属性无子）；
- 2 × `$/TypeWarrior/GameplayDXFSurfaceName`（aride / tropical fillers）；
- 1 × `$/M3D/Shader/ShaderForLevelBuild_CaseInfoKey`（被 4 个 shader uniform Key 引用）。
- 它们都只是“**有名字、无数据**”的叶。可能是给运行期/后续补层预留的命名占位，也可能只是编辑器/导出器为某些空槽生成的节点——未证（见 §10）。
- 注意：并非所有空 EXPR 节点都用 TBaseClass；有的直接是 `oid=0xFFFFFFFF` 的无对象节点（324 个）。

### 4.5 0 属性类不是只有 TBaseClass

`everything.ndfbin` 中「声明属性 0 条但仍有实例」的类共 **10 个 / 14 对象**：

| 类 | class_id | 实例 | top 数 | 对象 id |
|---|---:|---:|---:|---|
| TWargameResourcesAccesser | 8 | 1 | 1 | 20 |
| TDebugDepictionSelector | 56 | 1 | 1 | 18562 |
| TCosmeticSetToPoseOperatorDesc | 157 | 1 | 1 | 58991 |
| TUnitIdleManagerArtillerieAutoMoteurDescriptor | 167 | 1 | 1 | 59014 |
| FxEvent_OnAddToWorld | 205 | 3 | 0 | 81210, 111213, 111215 |
| FxEvent_OnRemoveFromWorld | 206 | 3 | 0 | 81211, 111214, 111216 |
| TMissileCarriageConnoisseurHandler | 237 | 1 | 1 | 113372 |
| TLabelTransformScaleAsInterface | 247 | 1 | 0 | 113494 |
| TSequenceCondition_CmdInDeck | 349 | 1 | 1 | 120665 |
| **TBaseClass** | **365** | **1** | **1** | **123110** |

→ 仅凭“0 属性”不能识别 TBaseClass；区别在它的 **RTTI 基础类身份**、**EXPR 命名空间用法（全包绝大多数是树根）** 和 **偶作通用引用目标**。

---

## 5. 引用图、EXPR 与共享

### 5.1 ObjectReference（属性边）

| 范围 | 入边 | 出边 |
|---|---:|---:|
| `everything.ndfbin`（#123110） | **0** | **0** |
| 全包 1,294 个 TBaseClass | **4**（仅 shaders 的 #323） | **0**（全部实例 0 属性） |

全包 4 条入边（全部 `Key` 属性，源对象 `_ShortDatabaseName`）：

| 源 id | 源类 | 属性 | 目标 | 源短名 |
|---:|---|---|---|---|
| 322 | TUniformShaderParameterFloat_BlendingFactorForDithering | `Key` | `#323` | uniBlendingFactorDithering |
| 1221 | TUniformShaderParameterFloat_TransparencyApparition | `Key` | `#323` | uniApparitionTransparency |
| 1222 | TUniformShaderParameterMeshPositionUnquantizeMAD | `Key` | `#323` | uniMeshQuantizationMul |
| 1223 | TUniformShaderParameterMeshPositionUnquantizeMAD | `Key` | `#323` | uniMeshQuantizationAdd |

- 目标 `#323`：`shaders.ndfbin`，`TBaseClass`，叶（0 子节点），路径 `$/M3D/Shader/ShaderForLevelBuild_CaseInfoKey`。4 个 uniform 共享同一个叶对象。
- 同层另外 2 条 `Key` 边指向 `TEugBBase`（TUniformShaderParameterFromMeshAdditionalProperty_float4 #685/#1407，共 2 条；`Key` 边共 4+2=6 条）；说明 `Key` 属性至少接受 `TBaseClass` 与 `TEugBBase` 两种类型（NDF 弱类型 ObjectReference；未测类约束）。
- 全包其余 1,293 个 TBaseClass 入边 0。**唯一有 ObjectReference 入边的就是 #323。**

### 5.2 EXPR 边（不是属性边）

- `everything` 中 `#123110` 的 EXPR 父路径 `$/GFX/Everything`，10 个直接子节点（§3.2）。
- 全包 1,294 个实例各恰有 1 条 EXPR 路径（同文件内无重复）；1,245 个有子节点、49 个叶。
- **不要把这些 child 数当 in-degree/out-degree**：EXPR 子节点不是属性值；它们只是名称树的结构。
- EXE 静态证据（file offset；VA=offset+0x400C00）：
  - `$/GFX/Everything/` @ `0x1598398`
  - `$/MapIA/MapInstance/ScenarioLoader` @ `0x15a8a78` ← `MapIA/MapInstance` TBaseClass 的子路径
  - `$/M3D/Scene/DefaultWorld` @ `0x159277c`
  - `$/GFX/Everything/UnitTag_` @ `0x15a7074`、`$/GFX/Everything/IAStratTacticalResolutionConstantes` @ `0x15f3138`
  - 这些支持“**EXPR 路径是引擎按名查对象的键**”（未定位到读取 `LocalisationConstantes` 的代码）。
- `LocalisationConstantes` 字面在 EXE 中 **0 命中**（只有 `$/GFX/Everything/` 前缀）；因此这条子树是哪层消费的还未定。

### 5.3 共享

- everything 主实例本身不是共享对象：入边 0。它下挂的 10 个 `TEugBWideString` 各自 `ObjectReference` 入边 0（与 TEugBWideString 深档一致），都只有 1 条 EXPR 父路径（`#123110`），共享的是 **LocalisationConstantes 命名空间**而非对象引用。
- 全包唯一被多个对象引用的是 `#323`：**4 个 uniform 共享 1 个空 TBaseClass 叶** 当 `Key`。要改其中一个 Key 前先 clone `#323`（别改共享对象），但 clone 的语义未测。
- 同一路径串重复（如 271 个 `$/MapIA/MapInstance`）是**不同文件的各自对象**，不是同一个 id 跨文件共享。全包 35 种不同路径串 → 1,294 个对象。

### 5.4 与 T-34 单位图的关系

- 不在 `Unit_T34_85M #19914` 的 295 对象闭包（0 个本类）。
- 不在 `data/editor/project.json`。
- 没有从单位字段到本类的路径；不给任何单位/模块提供属性值。**分析 T-34 时不需要它。**

---

## 6. 怎么用 / 怎么改

> 先确认目标：本类**不是单位模块**，不要往 `Modules` 之类里挂。下面分“改本地化常量”“新建 EXPR 命名空间”“改场景根”“改 shader Key”四条路径。

### 6.1 改 everything 里的 10 个本地化字典名常量

- 目标是 **TEugBWideString 子对象**（`#123111`–`#123120`）的 `Value`，不是 TBaseClass。
- 对照表见 §3.2；改 `LANG`/`INPUT`/… 会改 EXPR 子路径下挂的这些符号名值（是不是运行时使用未测；它们是字典名不是译文）。
- 若只想改某一个，先 clone 那个 TEugBWideString，再换 `#123110` 的 EXPR child 指向（当前无 EXPR 写工具；见 §6.2）。

### 6.2 新建 / 改名 EXPR 命名空间

- clone `#123110` → 新 id（0 属性、top=True）：`core/ndf_build.clone_object(cont, doc, oid)` 支持复制 8 字节对象并扩 OBJE/CHNK/TOPO；**不会**把它写进 EXPR。
- 当前 `core/ndf_build.py` / `ndf_edit.py` **没有 EXPR 写 API**（`grep EXPR core` 只有 docs 注释和 py27dis 的无关匹配；`ndf.py` 里 EXPR 未解析、无写）。要加新路径需手工改 EXPR 的 `(token, oid, count, relative offsets)` 树并重算 TOC；风险高。
- 若必须改：先在副本上做，回读 `ndf.Ndf` 验证 15,874+ 路径唯一、对象仍 0 属性、top 正常，再走测试通道（`TBC-T3`）。
- **不要**随意把 `LocalisationConstantes` / `MapInstance` 路径改名或搬移；`$/MapIA/MapInstance/ScenarioLoader` 等是 EXE 字面路径，硬改可能让场景/本地化按名查找失败（未测，`TBC-T4`）。

### 6.3 场景/地图里的 MapInstance 节点

- 根 `$/MapIA/MapInstance`、`$/ClusterMap/MapInstance`、`$/MapConstante/MapInstance`、`$/MapTerrain/MapInstance` 等是 TBaseClass 空节点；真正数据在它们的子节点（如 `ScenarioLoader`→TScenarioLoader、`GameDesignDatabase`、`TerrainGeometryLoader`…）。
- 改配置：去子节点改对应类属性，不要改 TBaseClass 根。需要加/删子项才会动 EXPR 关系；注意 EXE 硬编码子路径。
- 例如 `mapterrain.ndfbin`：`#58` TBaseClass → 唯一子 `#59` TBaseClass（TerrainMultiScaleGenerator）→ 14 个地形 loader 资源。层级可嵌套；别以为只有一层。

### 6.4 shaders.ndfbin 的 `#323`

- 它被 4 个 uniform 的 `Key` 共享（uniBlendingFactorDithering / uniApparitionTransparency / uniMeshQuantizationMul / uniMeshQuantizationAdd）。
- 要改：clone `#323` 得新 TBaseClass（0 属性），再把指定 uniform 的 `Key` 指向 clone；不要直接改共享 `#323`（虽然它没有属性可改，但引用共享关系可能影响 4 个 uniform）。
- 它是不是“空 key = 无 key”的 sentinel？未证。同层也有 Key→TEugBBase 的样本（2 条），可以对比（`TBC-T2`）。

---

## 7. 坑（按严重度）

1. **不要用 TBaseClass 当模块/单位字段模板**：它 0 属性，无 ControllerName/Selection；不在 T-34 闭包，module 表里没有它的位置。
2. **不要加属性**：`property_count=0` 是严格 schema；`Value` 等字段不属于它（`TConstantInteger` 等其它 0 属性类也一样）。
3. **别把 RTTI `DatabaseName`/`ClassName` 当 NDF 字段**：EXE 有只读元信息字符串；数据对象 0 声明属性。
4. **别把 `deep_state` count=1 当全包**：全包 1,294 个；绝大多数是每图/每场景的 `MapInstance` 与 `LocalisationConstantes`。
5. **别把 0 入边当死数据**：`LocalisationConstantes` 下面挂着 10 个 dico 名常量；EXE 含 EXPR 路径字面。
6. **别混淆 `TEugBListPBaseClass` / `TEugBDicoPBaseClass` / `TEugBBase`**：同带 BaseClass 名字但不同族（动态值容器 vs 空对象）。
7. **clone 不等有名字**：`clone_object` 不会写入 EXPR；没有 EXPR 路径就没有按名身份；没有 debug name。
8. **core 没有 EXPR 写接口**：想移动/改名/新增 EXPR 节点必须自己处理 `(token, oid, count, relative offsets)` 树并重算 TOC；别误以为 `ndf_build` 支持。
9. **不要乱改 `$/MapIA/MapInstance` 等字面路径**：EXE 有 `$/MapIA/MapInstance/ScenarioLoader` 字面；路径改名可能让按名查对象失败（TBC-T4 未跑）。
10. **`#323` 只是 4 个 uniform 的 Key 共享对象**，不是“全局 key 管理器”；动前先 clone，别破坏 4 个引用。
11. **EXPR child 数不是字段引用数**：`#123110` 有 10 个 EXPR 子节点但 0 条 ObjectReference 入/出；其中还有 0xFFFFFFFF 无对象节点（全包 324 个）。
12. **零属性类不是本类独有**：everything 有 10 类 / 14 对象（FxEvent_*、TDebugDepictionSelector 等）；不要靠 0 属性来识别。
13. **top=True 不是身份**：全包 1,294 个实例都 top=True；top 只是 TOPO 标记，不等于有名字或会被引擎消费。
14. **全包/版本限制**：本档全包只扫 `_ndfL_131544.orig`；其它 `_ndfL_*` 版本没逐个扫；别把 1,294 当所有历史版本总数。
15. **LocalisationConstantes 消费者未定位**：EXE 无该字面；别断言仅编辑器用或游戏一定读。

---

## 8. 证据（可复核）

| # | 证据 |
|---:|---|
| 1 | `everything.ndfbin`：375 类 / 1,996 属性 / 126,019 对象 / 30,258 top；`class_id 365 = TBaseClass`；PROP owner=365 为 0 行；该类 1 对象 `#123110` |
| 2 | `#123110`：offset `18202439`，下个 offset `18202447`（8 字节），hex `6d010000 abababab`；props `[]`，top=True，无 debug name；邻 `#123109 TUIResourceTexture`、`#123111 TEugBWideString` |
| 3 | EXPR：全树 15,874 路径全唯一；`#123110` 唯一路径 `$/GFX/Everything/LocalisationConstantes`（父 `$/GFX/Everything`）；10 个直接子 `#123111`–`#123120` 全 `TEugBWideString`；值 LANG…BRIEFING（`TEugBWideString` 深档 §3.4） |
| 4 | ObjectReference 全库扫描：126,019 对象展开 385,812 条边、120,572 不同目标；`#123110` 入 0 出 0。T-34 295 闭包 0 个 TBaseClass；`data/editor/project.json` 无本类/本对象 |
| 5 | schema：`schema_reference.json` 365 键无本类；`schema_classes.json:24` 有；`class_schema_all.json:1203` 为 `{objects:1, property_count:0, properties:{}}`；同库 10 个 0 属性类 14 对象；`core/schema_reference.py:526–572` 解释了缺席 |
| 6 | 全包扫描 `_ndfL_131544.orig`: 2,664 ndfbin 全解析 0 失败；1,186 文件 / 1,294 实例；1,092 文件各 1、92 文件各 2、shaders 14、ui/components 4；全部 top、props=[]、1 条 EXPR；每文件 TBaseClass 声明属性数 0 |
| 7 | 全包角色：1,245 容器 / 49 叶；MapInstance 908、LocalisationConstantes 275、GameSpecificMapConstantes 46（叶）、TerrainMultiScaleGenerator 46、M3D 材质组 13、UI 子空间 3、GameplayDXFSurfaceName 2（叶）、ShaderForLevelBuild_CaseInfoKey 1（叶）；child 槽 15,850（15,526 对象 + 324 无对象） |
| 8 | 全包 ObjectReference：仅 4 条入边，全 `shaders.ndfbin` → `#323`（`$/M3D/Shader/ShaderForLevelBuild_CaseInfoKey`，叶）；源 `#322/#1221/#1222/#1223`，属性名全 `Key`；其余 1,293 个对象 0 入边 |
| 9 | RTTI：`re_rtti.txt:300` `.?AVTBaseClass@RTTI@Eugen@@`；多份深档基链含它；`0x557e30` getter 反汇编（0xac 描述符、类名字串 `0x194cfc8`→`TBaseClass`、ctor `0x561e00`、vtable `0x194c52c`、缓存 `[0x2011cd4]`） |
| 10 | EXE 静态：`0x557e30` 有 722 条 call xref；`$/GFX/Everything/` 0x1598398、`$/MapIA/MapInstance/ScenarioLoader` 0x15a8a78、`$/M3D/Scene/DefaultWorld` 0x159277c；`TBaseClass` 精确串在 0x154c3c8/0x15a1302/0x19aaae0；RTTI 只读元串 0x15a12b0/0x15a12d8/0x15a12fc |
| 11 | 根因判断：1（everything）+1,294（全包）实例的共性（0 属性、top、只有 EXPR 路径、多作树根）+ 4 条 shader Key 入边 → “EXPR 命名空间锚点 / 空占位对象”，而非单位模块 |

### 关键来源

- `docs/modules/DEEP_PLAN.md` §2（档案格式/验收）。
- `data/ndf/everything.ndfbin`（SHA-256 见头）；`data/orig/_ndfL_131544.orig`（全包 2,664 ndfbin）；`data/orig/WarGame3.exe.orig`。
- `data/schema/unit_schema/class_schema_all.json:1203`；`data/reports/schema_reference.json` / `data/reports/schema_classes.json:24`；`core/schema_reference.py:526–572`。
- `docs/NDF_DATA_GRAMMAR.md:24–84`（对象语法、严格 schema、无继承、弱类型引用）；`docs/UNIT_SCHEMA.md` 无本类专条；`docs/modules/00-overview.md` 无本类专条。
- `docs/modules/deep/TEugBWideString.md:20,51–57,132–145,453–466` 与 `data/modules/deep/TEugBWideString.json`（10 个 `LocalisationConstantes/dico_*` 路径与值）。
- `docs/modules/deep/TLocalisationDicoResource.md:200,228,300`（dico_* 是符号名，不是译文）。
- RTTI 基链例：`docs/modules/deep/TDebugLabelDescriptor.md:301`、`TCityLabelDescriptor.md:286`、`TGfxDescriptorRotor.md:239`、`TCosmeticLaunchActionDesc.md:145`。
- getter 例：`docs/modules/deep/TGFxInstanceDirectRenderHandler.md:144`、`TFeedbackLabelDescriptor.md:232`。
- `archive/shelved/reverse_engineering/re_rtti.txt:300,304,227–230`；`archive/shelved/reverse_engineering/re_xrefs.pkl`。
- `archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93–116`（EXPR 解析模式）。
- 社区检索（查过但无直接资料）：`archive/research/{WGRD-Mod-Toolkit-src,rd_mod-src,WGRD-Mod-Manager-src,WRG-Patcher-src}` 检索 `TBaseClass` / `LocalisationConstantes` / `GameSpecificMapConstantes` / `ShaderForLevelBuild_CaseInfoKey` → **0 命中**；web_search 3 组关键词 → 无 TBaseClass 资料（仅 WARNO 的 LocalisationConstantes.ndf 讨论，不同作品）。
- `data/modules/deep_state.json` 的 TBaseClass 条目（count=1 仅 everything 单层）；`data/editor/project.json` 无本类。

---

## 9. 实验规格（全部 `not_run`，不启动游戏 / 不写 NDF）

> 由 lead 的统一测试通道执行；本子 Agent 只写规格。统一前置：先备份，所有修改只在副本；测试后不要回写正式包。

| id | 优先级 | 要验证什么 | 关键做法与预期 |
|---|---|---|---|
| **TBC-T1** | P1 | `LocalisationConstantes` 的 TBaseClass 节点是否是本地化按名查找锚点；类身份是否必要 | everything 副本三臂：A 原版；B 仅把 EXPR 里 `#123110` 的路径 token `LocalisationConstantes` 改名（10 个 dico 子路径随之变化）；C 仅把 `#123110` class_id 365→205（FxEvent_OnAddToWorld，同为 0 属性）而路径/子节点不动。跑主菜单/单位名/提示/日志。判读：B 异常而 A 正常 → 路径确有运行时作用；C 等价 → 解析不看类；B/C 都没变化 → 消费者不在当前构建/只给编辑器。 |
| **TBC-T2** | P1 | shaders `#323` 被 4 个 uniform `Key` 共享的语义 | shaders.ndfbin 副本：A 基线；B 只把 `#322` 的 Key 改指 `#323` 的 clone（0 属性 top、无 EXPR 路径）；C 四个 Key 都改 clone；D 把 `#322` Key 改指同层 TEugBBase 的 Key 目标（如 #685/#1407 的那个）。看 shader 编译日志与 DynamicCampaign 区域特效/网格渲染。判读见 JSON；未定位 Key 读取代码。 |
| **TBC-T3** | P2 | 能否新增一个 0 属性 TBaseClass EXPR 命名空间 | `ndf_build.clone_object(#123110)` 得 X（top、0 属性）；手工在 EXPR 树 `$/GFX/Everything/` 下加节点 `TBC_TestNs → X`（叶子或挂 clone 的 TEugBWideString）；回读 `ndf.Ndf` 确认路径唯一/props=[]/top；进游戏查错。无 core EXPR 写 API，需手改并重算 TOC。 |
| **TBC-T4** | P2 | MapInstance 类 EXPR 根是否按名参与场景加载 | 单场景复制 `scenario\_2x2_port_wonsan\scenario\mapia.ndfbin`：A 原版，B 仅把 `#1` 路径 token `MapInstance`→`MapInstancX`；启动看是否找到 `$/MapIA/MapInstance/ScenarioLoader`。B 失败 → 硬编码子路径被按名读；B 仍正常 → EXPR 只是编辑器名/id 索引。 |
| **TBC-T5** | P2 | 给 0 属性类写未声明属性是否被严格拒绝 | everything 副本：给 `#123110` 塞一条 `Value`（TEugBWideString prop_id=1986）；core `ndf.Ndf` 能解码但 owner class 不符（需人工查）；临时进测试通道看是否报 schema/解析错。预期拒绝/丢弃或不可靠；正式包绝不写回。 |

### 建议 lead 关注的额外检查

- 若 `/unit` 对象页打开非 T-34 路径的 EXPR 节点（比如以后给 `/unit` 加“EXPR 命名空间”视图）：把 TBaseClass 显示成 “0 属性 + EXPR 路径 + 子节点”；不要给属性表单。
- 若做全包统计：请把 `deep_state` 的 count 注明“everything 单层”，并考虑加一列 `package_count`（TBaseClass=1294）或备注。

---

## 10. 未知项 / open questions

1. **谁读 `$/GFX/Everything/LocalisationConstantes` 子树？** EXE 无 `LocalisationConstantes` 字面（只有 `$/GFX/Everything/` 前缀等）；消费者是编辑器、本地化工具、Python 还是别处未定位。
2. **TBaseClass 的类身份是否必要？** 任何 0 属性类 / `oid=0xFFFFFFFF` 无对象节点能否代替它当 EXPR 命名空间父节点？未测（TBC-T1/T3）。
3. **49 个叶的语义**：`GameSpecificMapConstantes`×46、`GameplayDXFSurfaceName`×2、`ShaderForLevelBuild_CaseInfoKey`×1 是预留占位、空 key、还是保留名？为什么有些空节点用 TBaseClass、有些用无对象节点？
4. **为什么每图/每场景都复制一份** `MapInstance` / `LocalisationConstantes` TBaseClass（全包 1,294 个复制体）？是编辑器导出约定、按文件隔离，还是给未来内容预留？
5. **#323 被 4 个 uniform 共享当 Key**：空 TBaseClass 作为 Key 代表“无 key/缺省”还是普通标识？为何不直接空引用？读取 Key 的代码在哪？
6. **top=True 的作用**：全包实例都 top=True，无法从现有样本判断 TOPO 是否影响 EXPR 按名查找。
7. **324 个无对象 EXPR 子节点**（MapIA 270、`M3D/Scene` 44、TerrainMultiScaleGenerator 2）：纯分组节点、预留插槽还是解析异常？
8. **为什么用 TBaseClass 作空节点类型**，不用专门命名空间类？是否与 RTTI 的 `refptr<TBaseClass>` traits 相关？
9. **其它版本** `_ndfL_*`（116084、130278、48574…）的 TBaseClass 分布是否同 131544？本档只扫最新 `_ndfL_131544.orig`。
10. **RTTI 元类 vs 数据实例**：TBaseClass 的 RTTI 有只读 `DatabaseName`/`ClassName` 元属性，NDF 数据类 0 属性；引擎如何区分？
11. **与 `TLocalisationDicoResource` 的关系**：LocalisationConstantes 命名空间与带 DicoToken 的 40 个 dico resource 是什么关系？是否 WARNO `LocalisationConstantes.ndf` 概念的 WGRD 早期形态？

---

## 附录 A：代表实例速查（全包；`_2x2_port_wonsan` 为样本地图）

| 文件 | id | EXPR 路径 | 子槽数 / 对象子数 | 备注 |
|---|---:|---|---|---|
| `patchable\gfx\everything.ndfbin` | 123110 | `$/GFX/Everything/LocalisationConstantes` | 10 / 10 | 本目录主实例；10 个 TEugBWideString |
| `nonpatchable\misc\localisation.ndfbin` | 5 | `$/Localisation/LocalisationConstantes` | 10 / 10 | 非 patchable 本地化层 |
| `patchable\localisationpatchable.ndfbin` | 4 | `$/LocalisationPatchable/LocalisationConstantes` | 10 / 10 | patchable 本地化层 |
| `patchable\map\_2x2_port_wonsan\cutscenevideos.ndfbin` | 15 | `$/CutSceneVideos/LocalisationConstantes` | 10 / 10 | 271 个同构 |
| `patchable\scenario\_2x2_port_wonsan\scenario\mapia.ndfbin` | 1 | `$/MapIA/MapInstance` | 27 / 26 | 1 个无对象子节点；EXE 有 `…/ScenarioLoader` |
| `patchable\scenario\_2x2_port_wonsan\scenario\clustermap.ndfbin` | 7 | `$/ClusterMap/MapInstance` | 7 / 7 | TClusterInitialisationWithSubClusters×4、TLocalisationDicoResource×3 |
| `patchable\map\_2x2_port_wonsan\clustermap.ndfbin` | 0 | `$/ClusterTerrain/MapInstance` | 3 / 3 | 46 个同构 |
| `patchable\map\_2x2_port_wonsan\mapconstante.ndfbin` | 13 | `$/MapConstante/MapInstance` | 45 / 45 | 地图常量根；含嵌套 TBaseClass #18 |
| `patchable\map\_2x2_port_wonsan\mapconstante.ndfbin` | 18 | `$/MapConstante/MapInstance/GameSpecificMapConstantes` | 0 / 0 | 叶（46 个） |
| `patchable\map\_2x2_port_wonsan\mapterrain.ndfbin` | 58 | `$/MapTerrain/MapInstance` | 1 / 1 | 唯一子节点是 #59 TBaseClass |
| `patchable\map\_2x2_port_wonsan\mapterrain.ndfbin` | 59 | `$/MapTerrain/MapInstance/TerrainMultiScaleGenerator` | 14 / 14 | 14 个地形 loader/资源 |
| `patchable\map\_2x2_port_wonsan\waterscene.ndfbin` | 0 | `$/M3D/Scene/MapInstance` | 5 / 4 | 1 个无对象子节点；44 个同构 |
| `nonpatchable\system3d\shaders.ndfbin` | 323 | `$/M3D/Shader/ShaderForLevelBuild_CaseInfoKey` | 0 / 0 | **唯一有入边（4 条 Key）** |
| `nonpatchable\system3d\shaders.ndfbin` | 1483 | `$/M3D/Shader/Material_DynamicCampaign_Area_Effect__satelite` | 2 / 2 | 13 个材质组之一（TMeshMaterial×2） |
| `patchable\ui\components.ndfbin` | 2796 | `$/UI/Components/LocalisationConstantes` | 10 / 10 | UI LocalisationConstantes |
| `patchable\ui\components.ndfbin` | 2807 | `$/UI/Components/HorizontalPlacement` | 2 / 2 | 另有 2810/2813 同类 |
| `patchable\scenery\subset_aride\fillers_gameplay_aride.ndfbin` | 12 | `$/TypeWarrior/GameplayDXFSurfaceName` | 0 / 0 | 叶；tropical 同名 #12 |
| `patchable\scenery\subset_tropical\fillers_gameplay_tropical.ndfbin` | 12 | `$/TypeWarrior/GameplayDXFSurfaceName` | 0 / 0 | 叶 |

## 附录 B：全包 path 角色 top（按出现次数）

| 路径 | 次数 | 角色 |
|---|---:|---|
| `$/MapIA/MapInstance` | 271 | 场景 AI 根 |
| `$/CutSceneVideos/LocalisationConstantes` | 271 | 过场视频 dico 常量根 |
| `$/ClusterMap/MapInstance` | 271 | 场景 cluster 根 |
| `$/ClusterTerrain/MapInstance` | 46 | 地图 cluster 根 |
| `$/MapHQ/MapInstance` | 46 | 地图 HQ 根 |
| `$/MapConstante/MapInstance` | 46 | 地图常量根 |
| `$/MapConstante/MapInstance/GameSpecificMapConstantes` | 46 | 叶 |
| `$/MapConstanteLevelBuild/MapInstance` | 46 | 地图 level build 根 |
| `$/MapObjects/MapInstance` | 46 | 地图对象根 |
| `$/MapTerrain/MapInstance` | 46 | 地形根 |
| `$/MapTerrain/MapInstance/TerrainMultiScaleGenerator` | 46 | 地形多尺度生成器 |
| `$/MapSky/MapInstance` | 46 | 地图天空根 |
| `$/M3D/Scene/MapInstance` | 44 | 水面场景根 |
| `$/TypeWarrior/GameplayDXFSurfaceName` | 2 | aride/tropical 叶 |
| `$/M3D/Shader/Material_DynamicCampaign_Area_Effect__*` | 13（各 1） | 13 个材质组 |
| `$/M3D/Shader/ShaderForLevelBuild_CaseInfoKey` | 1 | shader Key 叶 |
| `$/Localisation/LocalisationConstantes` / `$/LocalisationPatchable/LocalisationConstantes` / `$/GFX/Everything/LocalisationConstantes` / `$/UI/Components/LocalisationConstantes` | 各 1 | 四个额外 dico 常量根 |
| `$/UI/Components/HorizontalPlacement` / `VerticalPlacement` / `OutOfBorderAction` | 各 1 | UI 子命名空间 |

> 全包 35 种不同路径串；以上为主要路径。所有 TBaseClass 实例在各自文件内路径唯一，不同文件可重复同名路径（同构对象）。

---

*本档只读分析；机器可读版本见 `data/modules/deep/TBaseClass.json`。若 lead 要复用，最值得关注的是“全包 1,294 实例”与“唯一 4 条 Key 入边”两项；`deep_state` 的 count=1 请按 everything 单层口径引用。*

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- 社区检索（查过但无直接资料）：archive/research/{WGRD-Mod-Toolkit-src,rd_mod-src,WGRD-Mod-Manager-src,WRG-Patcher-src} 检索 TBaseClass / LocalisationConstantes / GameSpecificMapConstantes / ShaderForLevelBuild_CaseInfoKey → 0 命中；web_search='Wargame Red Dragon TBaseClass NDF'、'Eugen NDF TBaseClass LocalisationConstantes'、'Wargame Red Dragon modding MapInstance NDF EXPR' → 无 TBaseClass 资料；仅 WARNO 讨论提到 LocalisationConstantes.ndf（不同作品，https://steamcommunity.com/app/1611600/discussions/1/4361243264666828529）
