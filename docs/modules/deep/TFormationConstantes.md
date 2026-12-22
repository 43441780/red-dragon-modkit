# TFormationConstantes · 队形常量（深度档案）

> 状态：**needs_test** ｜ 置信度：**确定**（结构 / 值 / 引用 / 历史层 / EXE 静态）；字段精确玩法效果、raw→米 的实测与若干“无消费点”的结论为**推断或未实机**
> 作者：`deep-formationconst` ｜ 更新：2026-12-22 ｜ 未启动游戏、未改 NDF（只读脚本在 `%TEMP%`）
> 数据：[everything.ndfbin](../../../data/ndf/everything.ndfbin)（1,578,004 B；sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top / 15,874 EXPR）
> EXE：[WarGame3.exe.orig](../../../data/orig/WarGame3.exe.orig)（30,103,040 B；sha256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`；imagebase 0x400000；Build 131544；只读静态反汇编）
> 机读版：[TFormationConstantes.json](../../../data/modules/deep/TFormationConstantes.json)

---

## 0. 一句话

**全库唯一实例 #3 的 top-level 队形全局常量单例**：9 个声明属性 = 1 个类别顺序表 `OrdreCategory`（9 个字符串）+ 7 个 Float32 数组（各队形类别下的横向节间距 / 纵深节间距 / 线宽，分静止与移动两套；长度 10/10/10/10/11/10/10）+ 1 个归一化浮点 `PositionTyranLargeur=0.5`。全库 0 条 ObjectReference 入边/出边，靠 TOPO + EXPR `$/GFX/Everything/FormationConstantes` 暴露。EXE 的 apply（vtable slot 7 = `0xAA5770`）把 `OrdreCategory` 字符串译成枚举码（NotDefined=0, Reco=1, Char=2, Infanterie=3, CanonAT=4, DCA=5, Artillerie=6, Avion=7, Batiment=8），把 7 组 Float32 数组拷进全局向量并做长度 / 比值 / [0,1] 校验；消费函数按类别码读这些数组来摆队形几何。

**最重要的 6 条：**

1. **唯一实例 #3、class_id 3、9/9 属性填满**；没有第二个实例；`ClassNameForDebug` / `_ShortDatabaseName` 都没有，只能按 id 3 或 class 枚举找。
2. **不是模块、0 条 NDF 引用**：126,019 对象 / 385,812 个 ObjectReference 槽位里对 #3 0 入 0 出，全 .text 也不在 T-34 闭包；登记方式是 **TOPO + EXPR `$/GFX/Everything/FormationConstantes`**（15,874 条导出之一，`n.trans[359]`）。克隆不会生效。
3. **数组按“枚举码”索引，不按 `OrdreCategory` 列表位置索引**：码是 NotDefined=0 / Reco=1 / Char=2 / Infanterie=3 / CanonAT=4 / DCA=5 / Artillerie=6 / Avion=7 / Batiment=8；`OrdreCategory` 的列表顺序是 **Char → Infanterie → CanonAT → Reco → DCA → Artillerie → Avion → Batiment → NotDefined**（[2,3,4,1,5,6,7,8,0]），它只决定按类别布阵的处理先后。
4. **数组不是 9 项**：7 个 Float32 数组长度依次为 **10 / 10 / 10 / 10 / 11 / 10 / 10**（只有 `EspaceEntreSectionProfondeurEnMouvement` 是 11 项）。索引 0..8 是 9 个已命名类别，9（以及该 11 项数组的 10）没有枚举名。apply 只校验 **两对** 数组等长，其它数组短了可能越界。
5. **EXE 有第 10 个字段 `PositionTyranProfondeur`（+0xC4），NDF 类定义没有声明它**：native 默认 0.0；NDF 严格 schema 下不能直接写。`PositionTyranLargeur=0.5` 与它都必须在 [0,1]，否则 apply 报法语警告。全 .text 没找到读这两个全局值的指令。
6. **有直接消费点的只有 `DistanceCategorySuivante`、`EspaceEntreSection`、`EspaceEntreSectionProfondeur`、`LargeurLigne`、`EspaceEntreSectionProfondeurEnMouvement`**（+类别码表）。`EspaceEntreSectionEnMouvement` 与 `LargeurLigneEnMouvement` 只有 apply 的复制/校验和析构引用，没找到读点——别把它们当已验证生效的功能。所有效果待实测（§11）。

---

## 1. 数据事实速览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TFormationConstantes`（deep_state 标题「队形常量」；`group=other`） | [deep_state.json](../../../data/modules/deep_state.json)、[schema_reference.json](../../../data/reports/schema_reference.json) |
| class_id / class 索引 | **3** / `n.classes[3]` | `core/ndf.py` 只读重算 |
| 声明属性 | **9**，prop_id **12–20**：OrdreCategory、DistanceCategorySuivante、EspaceEntreSection、EspaceEntreSectionProfondeur、EspaceEntreSectionEnMouvement、EspaceEntreSectionProfondeurEnMouvement、LargeurLigne、LargeurLigneEnMouvement、PositionTyranLargeur | [class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) |
| 类型 | **List ×8 + Float32 ×1**；`OrdreCategory` 是 List[TableString]（9 项），其余 7 个 List 是 Float32 | NDF 值类型 + EXE 绑定 |
| 实例 | **1 个**：`#3`（OBJE offset **205**），无第二个；没有 ClassNameForDebug / _ShortDatabaseName / DescriptorId / InitStage | 全量重算 |
| 填充 | **9/9 = 1.0**（schema_reference 每项 used=1 / total=1） | schema_reference |
| top-level | **True**（`n.top_objects` 30,258 个之一；`#3 ∈ top`） | TOPO |
| EXPR 导出 | **1 条**：`$/GFX/Everything/FormationConstantes`（15,874 条唯一路径之一，对应 TRAN 359） | EXPR 树（`(token, oid, count, child_count×rel offset)`） |
| ObjectReference | **出 0 / 入 0**（全部 126,019 对象递归扫 List / MapList / Map；全库 385,812 槽位 / 120,572 不同目标） | §4 |
| 全层唯一 | `_ndfL_131544.orig` 的 2,664 个 `.ndfbin` 全解析（0 失败）：**只有** `pc\ndf\patchable\gfx\everything.ndfbin` 有本类，1 实例（没有场景/UI 副本） | 全层扫描 |
| 11 个历史层 | 48574→131544 **全部**：class_id 3、唯一 #3、top、9 属性、**值逐项完全一致** | 11 个 `_ndfL_*.orig` |
| T-34 | **不在**（0 入边、0 出边、对象图不可达） | §4 |
| 作用域 | **全局**：所有走这套队形逻辑的类别/单位；没有 per-unit / per-map 覆盖 | §5–§6 |

> schema_reference 的自动直译（「间距之间班组」「宽度线」「位置队列宽度」等）只是机械拆词，不是语义；以本档 §6 的字段结论为准。

---

## 2. 唯一实例与全部值

### 2.1 九字段全表

| prop_id | 字段 | 类型 | EXE 绑定偏移 | 值（ndf.py 直读） | 长度 |
|---:|---|---|---|---|---:|
| 12 | `OrdreCategory` | List[TableString] | 0x0C（绑定器 0x9B4F60；ptr +0x18 / count +0x1C） | `[Char, Infanterie, CanonAT, Reco, DCA, Artillerie, Avion, Batiment, NotDefined]` | 9 |
| 13 | `DistanceCategorySuivante` | List[Float32] | 0x34（0xA9C8B0；ptr +0x40 / count +0x44） | 全 `5203.0` | 10 |
| 14 | `EspaceEntreSection` | List[Float32] | 0x48（ptr +0x54 / count +0x58） | 全 `18275.0` | 10 |
| 15 | `EspaceEntreSectionProfondeur` | List[Float32] | 0x5C（ptr +0x68 / count +0x6C） | 全 `5203.0` | 10 |
| 16 | `EspaceEntreSectionEnMouvement` | List[Float32] | 0x70（ptr +0x7C / count +0x80） | `6493, 6493, 20790.5, 6493, 6493, 6493, 6493, 2601.5, 13007.5, 7804.5` | 10 |
| 17 | `EspaceEntreSectionProfondeurEnMouvement` | List[Float32] | 0x84（ptr +0x90 / count +0x94） | `0.0, 7804.5 ×7, 13007.5, 7804.5, 7804.5` | **11** |
| 18 | `LargeurLigne` | List[Float32] | 0x98（ptr +0xA4 / count +0xA8） | 全 `78002.0` | 10 |
| 19 | `LargeurLigneEnMouvement` | List[Float32] | 0xAC（ptr +0xB8 / count +0xBC） | `52008.5, 52008.5, 52008.5, 25993.5, 52008.5, 52008.5, 52008.5, 12998.8994140625, 52008.5, 25993.5` | 10 |
| 20 | `PositionTyranLargeur` | Float32 | 0xC0 | `0.5` | — |

- 对象只写这 9 个属性；**没有** ClassNameForDebug、空属性、嵌套对象、ObjectReference。
- 属性声明顺序 = prop_id 12→20；OBJE 里存储顺序同。
- 所有值只有一份（唯一实例），没有分布/共享；每个 Float 数组都是全填充。
- **EXE 额外绑定**：`PositionTyranProfondeur`（+0xC4，Float32，不是 NDF 声明属性；native 默认 0.0）。详见 §5.2。

### 2.2 移动侧三数组：按枚举码逐格

| 码 | 类别名 | `EspaceEntreSectionEnMouvement` | `LargeurLigneEnMouvement` | `EspaceEntreSectionProfondeurEnMouvement` |
|---:|---|---:|---:|---:|
| 0 | NotDefined | 6493.0 | 52008.5 | 0.0 |
| 1 | Reco | 6493.0 | 52008.5 | 7804.5 |
| 2 | Char | **20790.5** | **25993.5** | 7804.5 |
| 3 | Infanterie | 6493.0 | 52008.5 | 7804.5 |
| 4 | CanonAT | 6493.0 | 52008.5 | 7804.5 |
| 5 | DCA | 6493.0 | 52008.5 | 7804.5 |
| 6 | Artillerie | 6493.0 | 52008.5 | 7804.5 |
| 7 | Avion | **2601.5** | **12998.8994140625** | 7804.5 |
| 8 | Batiment | **13007.5** | 52008.5 | **13007.5** |
| 9 | （无名字） | 7804.5 | 25993.5 | 7804.5 |
| 10 | （无名字；只有本列有） | — | — | 7804.5 |

静止侧四数组（`DistanceCategorySuivante`、`EspaceEntreSection`、`EspaceEntreSectionProfondeur`、`LargeurLigne`）**所有格同值**：5203 / 18275 / 5203 / 78002。

### 2.3 若按全库距离口径 ×7/520 = 米（**推断，未实机**）

| raw | ≈ 米 | 出现字段 |
|---:|---:|---|
| 5203 | 70.04 | DistanceCategorySuivante（全）/ EspaceEntreSectionProfondeur（静止全） |
| 18275 | 246.01 | EspaceEntreSection（静止全） |
| 78002 | 1050.03 | LargeurLigne（静止全） |
| 6493 | 87.41 | EnMouvement 横向间距（多数类别 + 槽 9 以外） |
| 20790.5 | 279.87 | EnMouvement 横向间距（Char） |
| 2601.5 | 35.02 | EnMouvement 横向间距（Avion） |
| 13007.5 | 175.10 | EnMouvement 横向间距（Batiment）/ 移动纵深（Batiment） |
| 7804.5 | 105.06 | 移动纵深（多数）/ 横向槽 9 |
| 52008.5 | 700.11 | 移动线宽（多数） |
| 25993.5 | 349.91 | 移动线宽（Char、槽 9） |
| 12998.8994140625 | 174.99 | 移动线宽（Avion） |
| 0.0 | 0.0 | 移动纵深（NotDefined） |

> 6493 不是整 87.5，12998.899 也不是整 175.0：原版数据有小数噪声，别为了“凑整”改它。换算的可靠度与 caveat 见 §7。

---

## 3. 类别枚举与两个“顺序”

### 3.1 `OrdreCategory` 是顺序表，不是数组标签

EXE 的 apply 逐项比较字符串并把结果 **append 到一个全局码表**（0x203623C 数据 / 0x2036240 count）：

| 名字 | Reco | Char | Infanterie | CanonAT | DCA | Artillerie | Avion | Batiment | NotDefined |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 码 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 0 |

而 NDF 里 `OrdreCategory` 的**列表顺序**是：

```text
Char, Infanterie, CanonAT, Reco, DCA, Artillerie, Avion, Batiment, NotDefined
→ 码序列 [2, 3, 4, 1, 5, 6, 7, 8, 0]
```

- 这个“顺序”是 `0xAACFB0` 逐类别摆放、并决定类别块先后 / 间隙计算的**迭代顺序**。
- **数组索引不是列表位置**：消费代码 `0xAB0989` 用 `[edi]` 的码直接 ×4 索引 `LargeurLigne`（`ecx=[edi]` → `eax=[0x203622C]; movss xmm0,[eax+ecx*4]`）；`0xAB0BA2` 用 `ecx=[edi]` 索引 `EspaceEntreSectionProfondeur`；`0xC559D0` 等也这样。因此 `Char` 永远读第 `2` 格，不是第 0 格。
- 反证支持：EXE 枚举名簇 0x1993D94（反序）为 `NotDefined, Batiment, Avion, Artillerie, DCA, CanonAT, Infanterie, Char, Reco`；它后面的 `FOB, Agglomeration, Defense, Support, Marine, Helis, Recons, Tanks, Vehicles, Planes` 是另一组枚举，不在本类 apply 的识别列表里。
- apply 对**不认识的字符串静默跳过**（没有报错分支），因此拼写/大小写必须准确。
- 初始 `ecx = 9` 是哨兵：第一个非空类别不做 `DistanceCategorySuivante` 累加；之后 `ecx` 变成刚处理完的类别码。9 不是枚举成员，但数组确实有第 10 格（以及 11 格数组的第 11 格）。

### 3.2 数组长度为何是 10/11

- 9 个已命名类别只覆盖码 0..8。码 9（以及 `EspaceEntreSectionProfondeurEnMouvement` 的码 10）**没有枚举名、没有注释**；推测是保留/哨兵/无用槽。
- apply **只校验** `count(LargeurLigne)==count(EspaceEntreSection)` 与 `count(LargeurLigneEnMouvement)==count(EspaceEntreSectionEnMouvement)`；**不校验** `DistanceCategorySuivante`、`EspaceEntreSectionProfondeur`、`EspaceEntreSectionProfondeurEnMouvement` 的长度。
- 因此不要以为“9 个类别 → 裁成 9 项”：消费端按码索引到 8，且可能（由别处的 9）读到 9；缩短数组有越界风险。原样保留 10/10/10/10/11/10/10 最安全。

---

## 4. 引用关系、登记、共享

- **出边 0**：9 个属性全是标量 / 字符串列表 / Float 列表，无 ObjectReference。
- **入边 0**：全库 126,019 对象的每个属性递归扫 ObjectReference（含 List / MapList / Map）→ 指向 #3 的边 0。没有类、selector、单位或容器指向它。
- **TOPO**：`#3 ∈ n.top_objects`（30,258 个 top 之一）。
- **EXPR**：全树 15,874 条唯一路径 / 15,874 个不同 oid 中，指向 #3 的**唯一**一条是 `$/GFX/Everything/FormationConstantes`（`n.trans[359] = "FormationConstantes"`；解析法见 [audit_j20_native.py:93–116](../../../archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py)）。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L7036 有 `.?AVTFormationConstantes@IA@Eugen@@`（0x1EB10A8）；**没有** `TSingleton<TFormationConstantes>`（对比 `TModernWarfareArrivalFormationConstantes` 有 TSingleton）。所以引擎怎样拿到它（top 枚举 apply 还是 EXPR 名查表）未实证——与 `TAirplaneConstantesModernWarfareDescriptor` / `TCurrentSavingVersion` 同型，推测是全局登记 + vtable slot7 apply。
- **T-34 无关**：不在 #19914 闭包；`/unit` / `nest_graph` 从任何单位都到不了。T-34 若走队形，只能经 EXE 的全局变量间接读到本类的数组（NDF 层无连接）。
- **共享**：全局单例，所有引用同一份；没有 per-unit 覆盖。克隆无意义（无入边可重指，且不会获得 EXPR 路径/名字）。
- **全层唯一**：只 `pc\ndf\patchable\gfx\everything.ndfbin` 有本类（1 实例）；其它 2,663 个 `.ndfbin` 无类/无实例（类名匹配），没有场景/UI 本地副本。
- **历史**：11 个 `_ndfL_*.orig` 层都只有 #3、top、9 个属性、值完全一致（48574→131544）。

### 4.1 相邻顶层常量（同模式，仅作定位参考）

| id | 类 | EXPR 名 | 备注 |
|---:|---|---|---|
| 0 | `TCurrentSavingVersion` | `…/CurrentSavingVersion` | 存档 chunk 版本 32 |
| 1 | `TAirplaneConstantesModernWarfareDescriptor` | `…/AirplaneConstantesWargame` | 飞机撤离/起飞常量；同型论证见其深档 |
| 2 | `TModernWarfareArrivalFormationConstantes` | `…/ArrivalFormationConstantesWargame` | 6 个“到达编队”Float32：CompanySpacingWidth=21500、CompanySpacingDepth=8600、CompanySpacingWidthBoats=43000、CompanySpacingDepthBoats=17200、UnitSpacingWidth=4300、FrontLineMinimalSize=10750；**不是本类** |
| 3 | **`TFormationConstantes`** | **`…/FormationConstantes`** | 本档 |

---

## 5. EXE 只读静态证据（Build 131544）

> 全部来自 `WarGame3.exe.orig` 的 capstone 反汇编 + 只读字节检查；**未运行游戏、未改 EXE/NDF**。地址为 VA（imagebase 0x400000）。

### 5.1 RTTI / 类注册 / 工厂 / vtable

| 项 | 证据 |
|---|---|
| RTTI 类型名 | `.?AVTFormationConstantes@IA@Eugen@@` @ `0x1EB10A8`（`re_rtti.txt:7036`）；无 `TSingleton<…>` |
| 类名串 | VA `0x19A89AC`（文件 0x15A7DAC）；其后紧邻字段名簇（0x19A89C4…0x19A8AAC）、类别名串（0x19A8AC4 起 Char..Batiment，Reco 在 0x19A8844，NotDefined 在 0x19A7EDC） |
| 类注册 | `0xAA4A00`：`0x529250` 分配 0xAC 字节 classinfo；`0x54F140(classmgr=[0x2011CD4], factory=0xAA71A0, name=0x19A89AC, size=0xC8, flag=0)`；结果存 **[0x2036998]** |
| 工厂 | `0xAA71A0`：`0x556F90(0xC8)` 分配 → `0x54EC90` 基类构造 → `[esi]=0x19A8984` vtable → 清零（含 `[esi+0xC4]=0`，即隐藏的 PositionTyranProfondeur 默认 0.0） |
| vtable | `0x19A8984`：`0xAA2990, 0x5690B0, 0xAAB250, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0xAA5770, 0x55D5D0, 0x563B90`；**slot 7 = 0xAA5770 = apply** |
| 属性绑定 | `0xAA7DA0`（classinfo=[0x2036998]）→ 见 §5.2。字段名簇也证明有第 10 个 `PositionTyranProfondeur` |

### 5.2 绑定了 10 个字段，NDF 只有 9 个 —— `PositionTyranProfondeur`

`0xAA7DA0` 依次绑定：

| 顺序 | 字段 | binder offset（push） | binder |
|---:|---|---:|---|
| 1 | OrdreCategory | 0x0C | 0x9B4F60 |
| 2 | DistanceCategorySuivante | 0x34 | 0xA9C8B0 |
| 3 | EspaceEntreSection | 0x48 | 0xA9C8B0 |
| 4 | EspaceEntreSectionProfondeur | 0x5C | 0xA9C8B0 |
| 5 | EspaceEntreSectionEnMouvement | 0x70 | 0xA9C8B0 |
| 6 | EspaceEntreSectionProfondeurEnMouvement | 0x84 | 0xA9C8B0 |
| 7 | LargeurLigne | 0x98 | 0xA9C8B0 |
| 8 | LargeurLigneEnMouvement | 0xAC | 0xA9C8B0 |
| 9 | PositionTyranLargeur | 0xC0 | 0x544860（Float） |
| 10 | **PositionTyranProfondeur**（字符串 @ 0x19A8AAC） | **0xC4** | 0x544860（Float） |

- 这 7 个 list binder 的 vector 数据指针 = 绑定偏移 **+0xC**、count = 绑定偏移 **+0x10**（apply 里如此使用：`[esi+0x40]/[esi+0x44]` 等），与 0x14 字节的 list 结构一致。
- NDF 的类定义 / schema_reference / class_schema_all 都**没有** `PositionTyranProfondeur` 这个属性。NDF 对象 #3 不写它，native 工厂清 0 → 实际值 **0.0**。这是 **NDF schema vs EXE native 的字段差**；不是 NDF 数据缺失，也不要在 strict schema 下硬加第 10 个 PROP。
- 可能来源：旧版本类曾有该字段而 NDF schema 被裁剪/未导出。未证。

### 5.3 apply `0xAA5770` 做了什么

1. 调 `0x55D190`（基类 apply）。
2. **类别名 → 码表**：遍历 `OrdreCategory`（`[esi+0x18]` 数据、`[esi+0x1C]` count），对每个字符串依次比较 `Reco(0x19A8844)→1`、`Char(0x19A8AC4)→2`、`Infanterie(0x19A8ACC)→3`、`CanonAT(0x19A8AD8)→4`、`DCA(0x19A8AE0)→5`、`Artillerie(0x19A8AE4)→6`、`Avion(0x19A8AF0)→7`、`Batiment(0x19A8AF8)→8`、`NotDefined(0x19A7EDC)→0`；append 到全局码表（容量 `0x2036234`、数据 `0x203623C`、count `0x2036240`）。不匹配：跳过。
3. **拷贝 7 个 Float32 数组**到全局向量（地址见 §5.4 表）；是 append 到全局（不清空）。每次 push一个元素用 `cmp count, capacity` → 满了调 `0x67E590` 扩容。
4. **拷贝/设置标量**：`+0xC0 → 0x2035FD0`（PositionTyranLargeur）；`+0xC4 → 0x2035FD4`（PositionTyranProfondeur）。
5. **范围检查**：两个 PositionTyran 值须在 **[0,1]**（`xmm2=[0x19407B8]=1.0`；`0xAA5B8B–0xAA5C19`）。
6. **长度检查**：`count(LargeurLigne) == count(EspaceEntreSection)` 且 `count(LargeurLigneEnMouvement) == count(EspaceEntreSectionEnMouvement)`（`0xAA5C19–0xAA5C72`）。
7. **比值检查**：对每个 i，算 `0x1813DC0( LargeurLigne[i] / EspaceEntreSection[i] )`（float→int；在 TAirplaneConstantes 的 apply 中同址用法是 floor 后 float→int，因此读作 int 商）；结果为 **0** 才进入告警分支。移动对同理（`0xAA5CF0–0xAA5D4C`）。

### 5.4 apply 写入的全局与告警原文

| NDF 字段 | 全局 count / 数据指针（容量） |
|---|---|
| OrdreCategory（码） | `0x2036240` / `0x203623C`（`0x2036234`） |
| DistanceCategorySuivante | `0x20362D0` / `0x20362CC`（`0x20362C4`） |
| EspaceEntreSection | `0x2036260` / `0x203625C`（`0x2036254`） |
| EspaceEntreSectionProfondeur | `0x2036220` / `0x203621C`（`0x2036214`） |
| EspaceEntreSectionEnMouvement | `0x20362C0` / `0x20362BC`（`0x20362B4`） |
| EspaceEntreSectionProfondeurEnMouvement | `0x2036210` / `0x203620C`（`0x2036204`） |
| LargeurLigne | `0x2036230` / `0x203622C`（`0x2036224`） |
| LargeurLigneEnMouvement | `0x2036200` / `0x20361FC`（`0x20361F4`） |
| PositionTyranLargeur（标量） | `0x2035FD0` |
| PositionTyranProfondeur（仅 EXE） | `0x2035FD4` |

告警是 **UTF-16LE** 字符串（原文照录；含拼写 `crahera`）：

| VA | 文本 | 触发条件 |
|---|---|---|
| `0x19A8B08` | `Vos Valeurs PositionTyranLargeur ou PositionTyranProfondeur sont fausses. Le jeu crahera, c'est sur !` | 两个 PositionTyran 任一不在 [0,1] |
| `0x19A8BD8` | `Vos Valeurs LargeurLigne ne correspondent pas a EspaceEntreSection. Le jeu crahera, c'est sur !` | `count(LargeurLigne) != count(EspaceEntreSection)` |
| `0x19A8C98` | `Vos Valeurs LargeurLigne ou EspaceEntreSection sont fausses.` | 某格 `int(LargeurLigne[i]/EspaceEntreSection[i]) == 0` |
| `0x19A8D18` | `Vos Valeurs LargeurLigneEnMouvement ou EspaceEntreSectionEnMouvement sont fausses.` | 移动对某格同理 |

> 告警只是传入 `0x51A960`（格式化/NULL 引用类 helper）的消息；它究竟只是日志、断言、拒绝加载，还是真的随后崩溃，**未测**。测试前备份，小步改。

### 5.5 谁消费这些全局（静态，按全局地址反查 imm32）

| 代码 | 读的字段 | 观测到的行为 |
|---|---|---|
| `0xAACFB0`（caller `0xABA92C`） | 类别码表、`DistanceCategorySuivante`、`EspaceEntreSectionProfondeur` | 按 `OrdreCategory` 顺序遍历；每进入一个非空类别，若上一个非空类别的码 prev≠9，则 `xmm1 += DistanceCategorySuivante[prev] − EspaceEntreSectionProfondeur[prev]`（`0xAAD13F–0xAAD15F`）；对非空类别调用 `0xAB0890`。 |
| `0xAB0890`（及其 helper `0xAB103E`/`0xAB13AA`/`0xAB1A10` 等） | `LargeurLigne`、`EspaceEntreSection`、`EspaceEntreSectionProfondeur` | 类别内 section 的几何摆放：`LargeurLigne[cat]`（`0xAB098E` 等 6 处）、`EspaceEntreSectionProfondeur[cat]`（`0xAB0BA2`，加到运行深度 `[esi+0x50]`）、`EspaceEntreSection[cat]`（`0xAB0DD1`/`0xAB10EE`/`0xAB1A33` 等）。 |
| `0xC559D0`（callers `0xABA699`、`0xC4B767`）与 `0xC55CD0`（caller `0xC4B4A5`） | 类别码表、`DistanceCategorySuivante`、`EspaceEntreSection`、`EspaceEntreSectionProfondeur`、`LargeurLigne` | 另一组队形几何/预览计算。`0xC55CD0`：某距离 ÷ `EspaceEntreSection[cat]` → 取整 → `min(cap)` → 再 × 该间距（`0xC55DD6–0xC55E49`），即把距离量化为整数个节距。高层场景未定。 |
| `0xC4F810`（caller `0xABACC4`） | 类别码表 | 取类别（`[edi+0x2C]`→`[eax+0x78]`）在顺序表里的下标，×`10000.0`（`0x1994C3C`），并遍历成员求和。疑似类别优先级/排序分。 |
| `0xABB07B` | `DistanceCategorySuivante` | `0xABB152–0xABB16B`：`esi=[0x20362CC]` → `fsub [esi+eax*4]`，从某长度量里减去该值。 |
| `0xABAC30` → `0xABFB90`（call `0xABAF89`） | **`EspaceEntreSectionProfondeurEnMouvement`** | `0xABAC30` 把单位按类别码 `[eax+0x78]` 分桶；`0xABFB90` 把每桶按**最多 4 个一组**分批（`min(4,剩余)`），在 `0xABFC38` 用 `[0x203620C][cat]` 取移动纵深间距，作为 float 与常数 `2000.0`（`0x44FA0000`）一起传给 `0xABFCC0`。 |
| `0xAA14A0`（析构/清理） | 所有全局 count 字段 | 设回 vtable，把各全局 vector count 清零并 free；不是业务消费。 |

**没有找到直接读点的字段/全局**（全 `.text` 的 imm32 反查，除 apply/校验/清理外 0 处）：

- `EspaceEntreSectionEnMouvement`（0x20362BC / 0x20362C0）
- `LargeurLigneEnMouvement`（0x20361FC / 0x2036200）
- `PositionTyranLargeur`（0x2035FD0）与 `PositionTyranProfondeur`（0x2035FD4）

> 只能证明“没有直接读全局指针的指令”；理论上可能是通过未识别的指针/结构体偏移/其他模块间接读，但全 VFS 只有一个 exe 层，暂未发现。用 FNC-T5/T10 区分。

### 5.6 交叉核对 / 负结果

- 字段名在 EXE 各 1 次（字段名簇）；`TFormationConstantes` 2 次（类名串 + RTTI）。`PositionTyranProfondeur` 只有字段名簇 1 次，**没有** NDF 声明。
- `TSingleton<TFormationConstantes>` 不存在；`TFormationConstantes` 的 apply 是 vtable slot7，未找到直接 call（和其他顶层常量同类；调用方式未证）。
- 没有在 EXE 找到 Formation 源文件名/路径串（`Formation*.cpp` 0 命中）。
- 相邻字符串 `TFormationAlignDescriptor`（MaxColumnCount、MaxRowCount、SpacingWidth、SpacingDepth）、`TFormationAlignDescriptorManager`（AutoRefreshFormationInSeconds、FormationAligns、FormationAligns）与 `TFormationPseudoMouvementHandlerDescriptor` / `TFormationPseudoMouvementHandler`（RTTI 名）只存在于 EXE；NDF 里**没有**这些类/实例。它们可能属于另一个队形系统或旧遗留，与本类的关系未证。

---

## 6. 逐字段详解

> 共通：所有 raw Float32 的米换算均为 §7 的推断；数组下标规则见 §3；EXE 绑定偏移见 §2.1。

### 6.1 `OrdreCategory`（List[TableString]，9 项）

- **是什么**：类别处理顺序表。apply 把每个名字映射为枚举码并 **按本列表顺序** 写进全局码表（`0x203623C`）。
- **典型值**：唯一：[Char, Infanterie, CanonAT, Reco, DCA, Artillerie, Avion, Batiment, NotDefined] → 码 [2,3,4,1,5,6,7,8,0]。
- **怎么改**：只能写这 9 个精确名字（`CanonAT`、`Infanterie`、`Artillerie`、`Batiment`、`NotDefined`…）；不认识的字符串静默跳过。改顺序只改处理先后/类别块顺序（FNC-T6）；删/重复未测。
- **证据**：`0xAA5782–0xAA5994`（比较→码→append）；`0x1993D94` 枚举簇；`0xC4F849–0xC4F85D`；`0xAAD0E7–0xAAD1D0`。

### 6.2 `DistanceCategorySuivante`（List[Float32]，10 项）

- **是什么**：到下一类别的距离（raw）。在 `0xAACFB0` 中：进入下一个非空类别前 `xmm1 += DistanceCategorySuivante[prev] − EspaceEntreSectionProfondeur[prev]`（prev=上一个非空类别的码；初值 9 不累加）。`0xABB157` 另以 `fsub` 减它（语义未追完）。
- **典型值**：10 项全 `5203.0`（≈70.04 m）。
- **怎么改**：raw；增大 → 类别块之间加空档（因还要减去上一类别的 `EspaceEntreSectionProfondeur`）。默认与后者相等 → 额外增量为 0；只改一个会导致负增量/重叠。FNC-T8 验证。
- **证据**：`0xAAD13F–0xAAD15F`；`0xABB152–0xABB16B`。

### 6.3 `EspaceEntreSection`（List[Float32]，10 项）

- **是什么**：同一行内相邻 section 的**横向**间距（raw，静止）。`0xAB0890` 多处读；`0xC55CD0` 用它做距离的整数节距量化；apply 用它作 `LargeurLigne` 的分母校验。
- **典型值**：10 项全 `18275.0`（≈246.01 m）；所有类别共用一档。
- **怎么改**：raw；要和 `LargeurLigne` 等长、每格线宽÷间距 ≥1（`int` 非 0）。“300 m”≈ raw 22285.7。改它还会改 `0xC55CD0` 的量化步长。FNC-T1。
- **证据**：apply 复制 `0xAA59DE–0xAA5A25`、校验 `0xAA5C80–0xAA5CDC`；`0xC55DD6`；`0xAB0DD1` 等。

### 6.4 `EspaceEntreSectionProfondeur`（List[Float32]，10 项）

- **是什么**：同一类别内相邻 section 的**纵深**间距（raw，静止）。`0xAB0BA2` 把它加到运行深度 `[esi+0x50]`；`0xAAD14E` 在类别切换时从 `DistanceCategorySuivante` 减它。
- **典型值**：10 项全 `5203.0`（≈70.04 m）。
- **怎么改**：raw；改它会改纵深步进与类别间隙（若只改它而不改 `DistanceCategorySuivante`，类别间增量变负）。FNC-T2。
- **证据**：`0xAB0BA1–0xAB0BB2`；`0xAAD14E–0xAAD15F`。

### 6.5 `EspaceEntreSectionEnMouvement`（List[Float32]，10 项）

- **是什么**：移动状态的横向节间距（按码逐格，见 §2.2）。**但本 Build 的 .text 未找到读点**（除 apply 复制+校验、析构外 0 处 imm32 引用）。
- **典型值**：Char=20790.5（≈279.87 m，最大）、Avion=2601.5（≈35.02 m，最小）、其余已命名类别 6493（≈87.41 m）、槽 9=7804.5。
- **怎么改**：raw；设计上应与 `LargeurLigneEnMouvement` 成对（等长 10、逐格比值≥1，原版成立）。是否生效要 FNC-T5；别把它当作已确认功能。
- **证据**：apply 复制 `0xAA5A60–0xAA5AA8`、校验 `0xAA5CF0–0xAA5D4C`；除 apply/清理外 0 引用。

### 6.6 `EspaceEntreSectionProfondeurEnMouvement`（List[Float32]，**11 项**）

- **是什么**：移动状态纵深节间距（raw）。**唯一发现直接消费点的移动数组**：`0xABAC30` 按类别桶（每桶最多 4 个一组分批）→ `0xABFB90` → `0xABFC38` 读 `[0x203620C][cat]` → 与 `2000.0`（`0x44FA0000`）一起进 `0xABFCC0`。
- **典型值**：`[0.0, 7804.5×7, 13007.5, 7804.5, 7804.5]`；idx0=0.0（NotDefined）、idx8=13007.5（Batiment≈175.1 m）、其余 7804.5（≈105.06 m）。
- **怎么改**：**长度 11**，第 10 格只有本数组有；apply 不验该数组长度/不验等长。保留 idx0=0 是否必要未证。FNC-T4。
- **证据**：`0xABFC38–0xABFC61`；`0xABFB90–0xABFC38`；`0xABAF89`；`0xABFC10–0xABFC36`（4 个一组）。

### 6.7 `LargeurLigne`（List[Float32]，10 项）

- **是什么**：阵线/单行宽度（raw，静止）。`0xAB0890` 的 6 处读（起始/后续宽度）；`0xC559D0` 也读。apply：与 `EspaceEntreSection` 等长，并逐格校验 `int(LargeurLigne/EspaceEntreSection) != 0`。
- **典型值**：10 项全 `78002.0`（≈1050.03 m）；商 4.268 → 若按“每行节数”读则约 4 节/行（未证）。
- **怎么改**：raw；保持 ≥ 对应的 `EspaceEntreSection`（否则告警）；改它可能改一行能放几节/换行。FNC-T3。
- **证据**：`0xAB098E`、`0xAB0E94`、`0xAB0FCE`、`0xAB11C6`、`0xAB1334`、`0xAB153D`；`0xC55AFA`；apply `0xAA5C19–0xAA5C31`、`0xAA5C80–0xAA5CDC`。

### 6.8 `LargeurLigneEnMouvement`（List[Float32]，10 项）

- **是什么**：移动状态的阵线宽度（按码逐格，见 §2.2）。**未找到消费读点**（同 §6.5）。
- **典型值**：多数 52008.5（≈700.11 m）；Char 与槽 9=25993.5（≈349.91 m）；Avion=12998.8994（≈174.99 m）。
- **怎么改**：raw；与 `EspaceEntreSectionEnMouvement` 等长、逐格比值≥1；是否有作用见 FNC-T5。
- **证据**：apply 复制 `0xAA5B3B–0xAA5B89`、校验 `0xAA5CE2–0xAA5D4C`；无其它引用。

### 6.9 `PositionTyranLargeur`（Float32）

- **是什么**：归一化的“Tyran”横向位置（0..1）。apply 写 `0x2035FD0`，并与 EXE-only 的 `PositionTyranProfondeur`（`0x2035FD4`）一起做 [0,1] 范围检查。**除此之外没有找到读 0x2035FD0/0x2035FD4 的指令**；“Tyran”指什么未证。
- **典型值**：`0.5`（宽向正中）；唯一实例唯一值。
- **怎么改**：Float32，保持 [0,1]；可试 0 / 0.25 / 1.0（FNC-T10）。注意：同组的 `PositionTyranProfondeur` **不在 NDF schema**，native 默认 0.0，不能直接写；不要因为名字想当然补字段。
- **证据**：绑定 `0xAA7E78–0xAA7E94`（0xC0）与 `0xAA7E94–0xAA7EB1`（+0xC4 隐藏字段）；apply `0xAA5B8B–0xAA5C19`；告警 `0x19A8B08`。

---

## 7. 单位 / 量纲

- 现状：**raw Float32**；本类没有文档直接声明单位。按全库“距离”口径（[NDF_WEAPONS.md](../../NDF_WEAPONS.md) L58/75–79、[00-overview.md](../00-overview.md) L66、Toolkit [values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md) L12）：
  - **米 = raw × 7/520 = raw ÷ 74.2857142857**
  - raw = 米 × 74.2857142857。
- 旁证：
  1. 按此换算，数值几乎都是整/近整米：5203→70.04、18275→246.01、78002→1050.03、52008.5→700.11、20790.5→279.87、12998.899→174.99；
  2. 消费代码直接把这些 raw 值与世界几何量相加/相除（`0xAB0BA2` 直接 `addss` 到深度、`0xAB098E` 直接进几何），无额外缩放；
  3. 位置/射程等其它距离字段同口径。
- **必须保留的 caveat**：Toolkit 也提醒换算只适用于采用该口径的字段；本类需用 FNC-T1 / T11 实测。6493→87.41 不是整 87.5，原版有小数值噪声，不要按“凑整”反推。

---

## 8. 相似的常量/类（不要混）

| 对象 | 是什么 | 与本类关系 |
|---|---|---|
| `TModernWarfareArrivalFormationConstantes #2` | **到达/公司生成队形**的 6 个 Float32：CompanySpacingWidth=21500、CompanySpacingDepth=8600、CompanySpacingWidthBoats=43000、CompanySpacingDepthBoats=17200、UnitSpacingWidth=4300、FrontLineMinimalSize=10750 | 同类名的相邻 top 常量；不同类、不同字段，别把 CompanySpacing 当本类的 LargeurLigne |
| `TUnitListCompanyModuleDescriptor.EspaceEntreMembreCompany` | 公司成员间距：4000 / 8000（7 个 ULC 模板中 6 个有） | 每公司模板字段；不是本类数组、无 NDF 引用 |
| `CompanyMergeRadius` / `LoadRadius` / `RadiusCapture` 等 | 合并/装载/占领半径 | 别的模块/实体的距离，同单位尺度但无关 |
| `TFormationAlignDescriptor` / `TFormationAlignDescriptorManager`（EXE 串：MaxColumnCount/MaxRowCount/SpacingWidth/SpacingDepth/AutoRefreshFormationInSeconds/FormationAligns） | EXE-only 的队形对齐类名/字段；NDF 无类、无实例 | 可能是另一套队形或遗留，关系未证 |
| `TFormationPseudoMouvementHandlerDescriptor` / `TFormationPseudoMouvementHandler` | 只出现在 RTTI 的队形伪移动 handler | 同上；不是本类 |
| `TUniteAuSolDescriptor.Category` / `TUniteDescriptor.Category` | Int32，值 1/2/3/5/6（T-34=3；TUniteDescriptor 的 FOB=8） | **另一套类别枚举**，别用它索引本类数组（Char=2/Infanterie=3 是另一回事） |
| `TModernWarfareOrderableModuleDescriptor.CanFollowFormation` 等订单 Bool | 公司级命令开关（2,227 公司） | 是“能不能显示命令”，不是队形常量 |
| `TFormationConstantes` 的自动直译（「间距之间班组」等） | schema_reference 机械拆词 | 不是官方语义 |

---

## 9. 怎么用 / 怎么改

### 9.1 定位

```text
python core\ndf_explore.py class-objs TFormationConstantes   → 只列 #3
python core\ndf_explore.py object 3 --depth 1               → 9 个属性全值
```

或 `n.objects[3]`、`m.cls(...)=="TFormationConstantes"`、`class_id=3`。没有名字字段可搜；`/unit`、`nest_graph` 从 T-34 或任何单位都到不了它。表编辑器按 **object id 3** 打开。

### 9.2 不要克隆

0 入边 + 0 出边 + 靠 TOPO/EXPR 名登记 → 克隆件没有 EXPR 名、没有引用者，不会被使用；core 也没有 EXPR 写 helper（要重定向需手改 EXPR 树并重算 TOC，风险高）。要改就直接改唯一的 #3（隔离副本）。

### 9.3 改值步骤

1. 备份 `data/ndf/everything.ndfbin`（及要用的 exe 只读）。
2. 在隔离副本里只改 #3 的一个字段；**Float32 按 raw 写浮点**（不要写字符串/整数文本；不要写米数）。
3. 读回：9/9 属性、类型、长度、值；`top=True`、EXPR 路径仍在。
4. **约束**（重述）：
   - `count(LargeurLigne) == count(EspaceEntreSection)`；
   - `count(LargeurLigneEnMouvement) == count(EspaceEntreSectionEnMouvement)`；
   - 逐格 `int(LargeurLigne[i]/EspaceEntreSection[i]) != 0`（≥1），移动对同理；
   - 两个 PositionTyran（后者 EXE-only）∈ [0,1]；
   - 为安全：保留 7 个 float 数组的原长度 10/10/10/10/11/10/10；分类名只用 9 个精确拼写。
5. 启动看告警/日志（原文见 §5.4）。异常即回滚。
6. 用 §11 的 FNC-T1…T11 验证。

“把 18275 改 9137.5” 之类的小步对照最稳；一次改一个字段。

### 9.4 只想影响一个单位？

别走本类（全局）。可选局部参数：公司模板的 `UnitListCompany.EspaceEntreMembreCompany` / `CompanyMergeRadius`（另一个机制）、单位的 Position/Behaviour 等，或克隆整单位链。但**不能**保证局部参数和本类有相同的队形语义（本类按类别全局生效）。

### 9.5 验证清单

- [ ] `class-objs TFormationConstantes` 仍只有 #3；9 属性全在；OBJE offset 205、class 3、top=True。
- [ ] `expr #3 == $/GFX/Everything/FormationConstantes`；`n.trans[359]` 未动。
- [ ] 对象 0 入 0 出未变。
- [ ] 改的字段长度/值符合 §9.3 约束；未引入 NaN/Inf/负值。
- [ ] 没有误改到别的一样名/同名近似字段（见 §8）。

---

## 10. 坑（重点）

1. **不是模块**：没有 ControllerName、没有 ObjectReference，挂不进任何 `Modules` 表，也不在 selector 链上。
2. **0 入边 ≠ 死数据**：它 top=True、有 EXPR 名、EXE 有 RTTI/工厂/vtable/apply 和多组消费点。用 `nest_graph` 找不到它是正常的。
3. **没有名字字段**：无 ClassNameForDebug / _ShortDatabaseName / DescriptorId；只能 class 枚举或 id **3**。
4. **全局单例**：改 #3 影响所有走队形逻辑的类别/单位；没有 per-unit 覆盖。克隆没用、也没有“只改某个单位”的入口。
5. **按枚举码索引，不按列表位置**：Char 永远是 `[2]`，不是 `[0]`。`OrdreCategory` 是处理顺序；改顺序只改先后。
6. **数组长度不是 9**：10/10/10/10/**11**/10/10；索引 9/10 无枚举名；apply 只校验两对等长，其它短了可能会越界读。不要盲裁/盲补。
7. **移动三数组只有一个被直接消费**：只有 `EspaceEntreSectionProfondeurEnMouvement` 有直接读点（0xABAC30→0xABFB90）；`EspaceEntreSectionEnMouvement`、`LargeurLigneEnMouvement` 只被复制/校验。别把它们当已验证功能。
8. **PositionTyran 两个坑**：`PositionTyranLargeur` 是 NDF 字段（0.5）；`PositionTyranProfondeur` **只在 EXE 绑定里**（+0xC4，默认 0.0，NDF 无声明，不能直接写）。两者都必须在 [0,1]。全 .text 没找到读这两个全局的指令。
9. **约束与告警**：等长检查、比值 >0 的 int 检查、范围 [0,1] 检查都在 apply 里。告警原文说 `Le jeu crahera, c'est sur !`；但到底日志/断言/中止/崩溃未测。先备份、隔离副本、小步。
10. **单位是 raw**：按全库口径 ×7/520≈米；写米数会放大 ~74 倍。不要把 246 直接写进 `EspaceEntreSection`。
11. **别把移动/静止弄反**：静止横向间距 18275（≈246 m）> 移动 6493（≈87.4 m）；静止线宽 78002（≈1050 m）> 移动基数 52008.5（≈700 m）；但静止纵深 5203（≈70 m）< 移动 7804.5（≈105 m）。Char 在移动时横向间距 20790.5（≈279.9 m）是特例；NotDefined 的移动纵深间距是 0.0。
12. **别混近似名**：`TModernWarfareArrivalFormationConstantes`、`EspaceEntreMembreCompany`、`TFormationAlignDescriptor*`、`TFormationPseudoMouvementHandler*`、`TUniteAuSolDescriptor.Category` 都不是本类（§8）。尤其 `TUniteAuSolDescriptor.Category` 的值是 1/2/3/5/6（T-34=3），**不是** 本类的 Char=2 / Infanterie=3 枚举。
13. **11 个历史层全同值**（48574→131544）：别期望它随补丁变；要测就自己改。
14. **EXE 地址仅对 Build 131544**（`WarGame3.exe.orig`）；别把 0xAA5770 等套到别的版本/别处。
15. **`OrdreCategory` 拼写精确**：`CanonAT`、`Infanterie`、`Artillerie`、`Batiment`（无重音）、`NotDefined`；未知名静默跳过。
16. **所有 9 项都填满（9/9）**：没有“缺省=默认”的字段；schema_reference 的直译不要当语义读。

---

## 11. 实验规格（全部 not_run；由 lead 统一测试通道执行）

| id | 做什么（只动隔离副本、先备份） | 判读 |
|---|---|---|
| **FNC-T1** `espace-section-scale` | #3.`EspaceEntreSection` 10 个 18275 → A 9137.5（半）/ B 36550（双）/ C 原版。Company_T34_85M 或能分节的公司在开阔地停驻同一种队形，量相邻单位/节中心距。 | 间距随之减半/加倍 → 是横向节间距，且 18275×7/520≈246 m 得到旁证；若每行节数也变 → LargeurLigne 比值参与分行；无变化 → 该命令不走这条几何。 |
| **FNC-T2** `espace-profondeur-scale` | 只改 `EspaceEntreSectionProfondeur`：5203→10406（A）/ →2601.5（B）。量纵向前后间距；看类别块之间间隙是否也随之变。 | 前后间距成比例 → 纵深节间距；类别间额外间隙反向变化 → 0xAACFB0 减法链。 |
| **FNC-T3** `largeur-ligne-scale` | 只改 `LargeurLigne`：78002→A 39001 / B 18275（商=1）/ C 156004。看每行节数/换行/正面宽。 | A 每行节数减半、B 每行 1 节、C 增多 → 是单行宽度且商≈每行节数（原版 4.27→4）；无变化 → 非可见路径。 |
| **FNC-T4** `espace-profondeur-mouvement` | 只改 `EspaceEntreSectionProfondeurEnMouvement`（11 项）：A 1–10 项 7804.5→3902.25，保 idx0=0；B →15609。多单位公司走直线，移动中量同类别前后单位/“每 4 个一组”的纵深间距。 | 移动中间距成比例变化 → 该数组用于移动队形（静态有 0xABAC30→0xABFB90 消费者）；也看“4 个一组”分组是否可见。 |
| **FNC-T5** `en-mouvement-lateraux-dead-check` | 只改 `EspaceEntreSectionEnMouvement`（A 统一 ×2）与 `LargeurLigneEnMouvement`（B 统一 ×2，保持比值≥1）；C 原版。混合类别公司移动，记录横向间距/行宽/队形。 | 任何可见变化 → 至少一者被（可能间接）消费，推翻“无直接读点=未用”；完全无变化 → 与静态反查一致，是仅复制/校验的数据。 |
| **FNC-T6** `ordre-category-reorder` | 只改 `OrdreCategory` 顺序（名字集不变）：A 把 Avion 放最前；B 把 NotDefined 放最前；C 原版。混编公司停驻/移动，记各类别块前后顺序。D：从列表删 `Reco` 看该类是否被跳过。 | 类别块顺序随列表变 → 列表是处理/摆放顺序；D 中 Reco 不参与队形 → 0xAACFB0 跳过。 |
| **FNC-T7** `code-index-vs-order-position` | 只改 `EspaceEntreSection` 单格：A 索引 1（Reco 码）→52000；B 索引 3（Infanterie 码）→52000；C 原版。用 Reco / 步兵 / 坦克同场看谁变。 | A 只有 Reco、B 只有步兵变 → 按枚举码索引；若变成 OrdreCategory 列表位置 1/3 的类别 → 按位置索引，需复查。别只改索引 2（Char 同时是列表第一个 + 码 2，区分不了）。 |
| **FNC-T8** `distance-category-suivante` | 只改 `DistanceCategorySuivante`：A 5203→10406（双）/ B →2601.5（半）。混编公司（如 Char + Infanterie）同队形，量类别块间隙/下一类别第一排相对位置。 | A 空档 +70 m、B 缩小 → 字段是到下一类别距离且 0xAACFB0 减法成立；单类别无差、混编有差 → 类别间用；全无变化 → 特定队形才用。 |
| **FNC-T9** `validation-triggers` | A `LargeurLigne` 截为 9 项（与 Espace 10 不等）；B `LargeurLigne` 全 100（商=0）；C `LargeurLigneEnMouvement` 截为 9 项；D `PositionTyranLargeur`=1.5；E =0.0。启动看日志/报错/能否进局。 | 出现 §5.4 的对应原文 → 验证 apply 校验与文本；仅日志仍进 → 非致命；崩溃 → 验证“Le jeu crahera”。E 不告警（0 合法）。 |
| **FNC-T10** `position-tyran-hidden-field` | 只改 `PositionTyranLargeur`：0.5→0.0 / 1.0 / 0.25，观察是否有任何“锚点/领队/中心”位置变化。另尝试给 #3 加 NDF 的 `PositionTyranProfondeur`（需新 PROP，strict schema 下多半不可行，先查工具）。 | 完全无效果 → 与“无读点”一致（本 Build 不用）；有变化 → 找到间接消费者。隐藏字段写不了则记录 native 默认 0.0，不要动。 |
| **FNC-T11** `unit-conversion-and-mixed-cats` | 原版基线：Company_T34_85M 与其他可多节公司，平地图停驻/移动，测同类中心距、类别块间距、正面/纵深；对比 raw÷74.2857。再用 FNC-T1 的一半改值验证线性。 | 测得米数与 raw×7/520 吻合（18275≈246 m；5203≈70 m；6493≈87.4 m；78002≈1050 m），或至少与 A/B 线性比例一致 → 确立距离口径；顺带反推 T-34 的 OrdreCategory 码。 |

---

## 12. 未决问题

1. 消费者对应的**具体游戏场景**：0xAB0890 / 0xAACFB0 / 0xC559D0 / 0xC55CD0 / 0xC4F810 是停驻队形、移动队形、命令预览、路径/编队绘制，还是 AI 集结？只能确定是队形几何/放置计算。
2. **“Tyran”**是什么？`PositionTyranLargeur/Profondeur` 只有 apply 拷贝+范围检查、全 .text 无读点；是旧系统遗留、间接读取还是未启用？
3. EXE 有第 10 个绑定字段 `PositionTyranProfondeur`（+0xC4，0x19A8AAC），NDF 类定义却没有；为什么？native 默认 0.0 是否有作用？NDF strict schema 下怎样写（需新 PROP/重建类）？
4. 两个移动横向数组（`EspaceEntreSectionEnMouvement`、`LargeurLigneEnMouvement`）没有直接消费点：是无效遗留 / 被裁剪，还是间接读取？
5. 多出的槽位 9、10（以及长度 11）是什么？0xAACFB0 初始 `ecx=9` 显然是哨兵；其余索引 9/10 无枚举名，是否预留给未来类别/FOB？
6. **单位**：raw×7/520≈米只是全库口径推断；本类无文档直接写单位，0xAB0890 是否另有缩放？
7. 单位如何归类到 9 个 `OrdreCategory` 码？`TUniteAuSolDescriptor.Category`（1/2/3/5/6，T-34=3）不是同一枚举；是 TypeUnit/行为模块/AI 字段还是代码判定？
8. `OrdreCategory` 顺序除 0xAACFB0 迭代还影响什么？删/重复/未知名会怎样？
9. 校验失败时 0x51A960 是日志、断言、异常、拒绝加载还是真的随后崩溃？告警文本写“Le jeu crahera…”。
10. 边界：数组截短到 9 以下、长度不等、负值/NaN/Inf、槽 9/10 取值该是什么？apply 只校验部分条件，越界读取后果未测。
11. `DistanceCategorySuivante` 与 `EspaceEntreSectionProfondeur` 默认全相等（类别间增量为 0）是设计还是巧合？0xABB157 的 fsub 语义未追完（从哪个长度量里减？）。
12. EXE-only 的 `TFormationAlignDescriptor*` / `TFormationPseudoMouvementHandler*` 与本类什么关系？是否有另一套队形系统并存？
13. apply 的调用时点/次数未证（slot 7 间接调用，无直接 call）；全局向量是 append 不先清空——若多次 apply 会不会重复/变长？
14. 为什么两个移动横向数组被 apply 校验/复制却（本 exe）无消费点？是逻辑被删、在别的模块，还是数据驱动脚本用？
15. `LargeurLigne / EspaceEntreSection` 的商（静止 4.268、移动多数 8.01、Char 1.25、Avion 4.997）是否就是“每行节数”？为什么不是整数（4.268 / 4.997）？

---

## 13. 来源与查过什么

**仓库内数据 / 文档**

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（档案字段）、§3（只读子 Agent 规则）
- [schema_reference.json](../../../data/reports/schema_reference.json) → TFormationConstantes（objects=1；9 props：List[9]×1、List[10]×6、List[11]×1、Float32×1；used=1/total=1/fill=1.0；自动直译仅作线索）
- [class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) → TFormationConstantes（objects=1，property_count=9；8×List + Float32；**没有** PositionTyranProfondeur）
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L493（1 实例 / 9 属性；该行只列 6 个属性，其余以 schema_reference 为准）
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.1–1.4（CLAS/PROP/OBJE/TOPO/EXPR、严格 schema、类型）、§4.2
- [everything.ndfbin](../../../data/ndf/everything.ndfbin)（sha256 见页首；本轮全量重算：375 类 / 126,019 对象 / 1,996 属性 / 30,258 top / 15,874 EXPR / 385,812 ObjectReference 槽位）
- [WarGame3.exe.orig](../../../data/orig/WarGame3.exe.orig)（sha256 见页首；Build 131544；只读 capstone 反汇编）
- 11 个历史 NDF 层 `data/orig/_ndfL_{48574,49125,49964,58710,59095,59638,68335,72352,116084,130278,131544}.orig`（本轮逐层读 `pc\ndf\patchable\gfx\everything.ndfbin` 复核：本类全部同值）
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L7036（`TFormationConstantes` 的 RTTI 名；无 TSingleton）
- [00-overview.md](../00-overview.md) L66、[04-move-sense.md](../04-move-sense.md) L4（全库距离换算 raw×7/520=米；grep `FormationConstantes` 0 命中，只有 `CanFollowFormation`）
- [NDF_WEAPONS.md](../../NDF_WEAPONS.md) L58、L75–79（×7/520 换算与公式）
- [values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md) L12（`metres = raw / 74.2857142857`；并提醒换算只适用于采用该口径的控件）
- [movement-sensors.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md)（全读：formation / spacing / column 无本类字段）
- [audit_j20_native.py](../../../archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py) L93–116（EXPR 树遍历方法）
- rd_mod 文档：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md`、`fpv.md`（grep `FormationConstantes` 0 命中；只有 `CanFollowFormation` / FPV 禁命令，与本类无直接关系）
- 邻档：[TAirplaneConstantesModernWarfareDescriptor.md](TAirplaneConstantesModernWarfareDescriptor.md)（同型顶层常量、EXE 分析范式）、[TCurrentSavingVersion.md](TCurrentSavingVersion.md)（同型 top-level 常量）、[TModernWarfareOrderableModuleDescriptor.md](TModernWarfareOrderableModuleDescriptor.md)（CanFollowFormation 订单布尔，不是本类）、[TUnitListCompanyModuleDescriptor.md](TUnitListCompanyModuleDescriptor.md)（EspaceEntreMembreCompany 4000/8000）、[TAirplaneConstantesModernWarfareDescriptor.md](TAirplaneConstantesModernWarfareDescriptor.md) §3.4（相邻常量表）

**社区 / 网络（外部，未信任；只取线索）**

- [cr173：战争游戏空地一体战 mod 修改工具 v8.0](https://www.cr173.com/soft/83311.html)（2014 年 ALB 工具文章；NDF 编辑器截图/文本里出现 `TFormationConstantes` 类名，无字段解释）
- web_search 2026-12-22 检索：`TFormationConstantes`、`PositionTyranLargeur`、`EspaceEntreSection Wargame Red Dragon formation`、`DistanceCategorySuivante`、`FormationConstantes OrdreCategory`、`Wargame Red Dragon formation spacing constants modding` → 除 cr173 外无相关命中；未找到公开字段文档。
- 本地全库 grep（`EspaceEntreSection|LargeurLigne|PositionTyran|DistanceCategorySuivante|OrdreCategory|ArrivalFormationConstantes`）：除本档/相邻档案/ schema/字典外，无其它说明。

**工具**：`core/ndf.py`、`core/ndf_explore.py`（`Model`）、`core/edat.py`（读 `_ndfL_*.orig`）；本轮只读脚本在 `%TEMP%`（`fc_dump.py`、`fc_refs.py`、`fc_xref.py`、`fc_apply*.py`、`fc_hist*.py`、`fc_vfs*.py` 等），未写入仓库其它位置。

---

> **一句话结论**：`TFormationConstantes #3` 是 9 个声明字段的全局队形常量表——`OrdreCategory` 定处理顺序，7 个 Float32 数组按类别枚举码提供横向节间距/纵深/线宽（静止+移动），`PositionTyranLargeur=0.5` 只有范围检查。EXE 的 apply 0xAA5770 与多组消费函数证明了它的用途与硬约束；两个移动横向数组、两个 PositionTyran 全局和隐藏的 `PositionTyranProfondeur` 仍是待实测/未决。所有游戏内效果尚待 FNC-T1…T11。
