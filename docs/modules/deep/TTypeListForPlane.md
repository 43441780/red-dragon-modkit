# TTypeListForPlane — 飞机类型列表（固定翼四类角色短名词表：AirSup / MultFigh / GAA / SEAD）

> **状态**：`needs_test` · **置信度**：`推测`（结构/计数/值/字节/0 入边/0 出边/唯一实例/无 EXPR/VFS 唯一性/RTTI/注册代码 **确定**；"四个值是固定翼四类角色短名" **强推断**；运行时消费者与改动效果 **未实测**）
> **档案**：[TTypeListForPlane.json](../../../data/modules/deep/TTypeListForPlane.json) · 2026-12-22 · `deep-typellistplane`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level）全量只读复核；`data/reports/schema_reference.json`；全 VFS 12,093 个 `.ndfbin` 只读扫描；`data/orig/WarGame3.exe.orig` 只读字符串/xref/RTTI/反汇编。**本轮不启动游戏、不改 NDF；`tests` 全部 `not_run`。只写了本档案对应的 JSON + MD 两个文件。**
> **勘误口径**：`0x09+0xAAAAAAAA` 是 IMPR import，不是 TRAN 下标（DEEP_ERRATA E-001/E-004）。本类**没有**这类字段：唯一属性的 4 个元素都是 `0x08` WideString，无 TRAN/IMPR、无 OREF。

## 0. 一句话

**`TTypeListForPlane` 是 Wargame 命名空间的顶层单例词表（class_id 318，唯一对象 `#115155`）：唯一属性 `TypeListForPlane` 是 4 个内联 WideString `[AirSup, MultFigh, GAA, SEAD]`。它与全库 279 架固定翼的四个 `TypeUnitHintToken` 角色（Air Superiority fighter 84 / Multirole combat aircraft 83 / Ground Attack Aircraft 93 / SEAD 19）及飞机专用 `AcknowUnitType` 15–18 按同序逐类对应，最可能是固定翼四类角色的短名词表；但 0 条 ObjectReference、无 EXPR 导出、EXE 只有注册/工厂/属性元数据与 vtable getter 而没有任何读取者，运行时是否读取未证。**

| 项目 | 全库复核结果 |
|---|---:|
| 实例 | **1**：`#115155`（class_id **318**） |
| 类计数排名 | **232 / 375**（231 个类更多；**144** 个类同为 1 实例） |
| 声明属性 | **1**：`TypeListForPlane`（prop_id **1752**） |
| 填充 | **1 / 1**（100%）；无空对象、无其它属性 |
| 物理类型 | `T_LIST`(0x11)，长度 **4**；元素 `T_WIDESTRING`(0x08) 内联 UTF-16LE |
| 值分布 | 全库唯一一组：`AirSup`、`MultFigh`、`GAA`、`SEAD` |
| top-level | **1 / 1**（True；TOPO 0 基第 24,687） |
| EXPR 导出 | **0**（无 `$/...` 名） |
| 入边 / 出边 | **0 / 0**（ObjectReference；385,812 槽全扫） |
| 对象字节 / 偏移 | **94 B** @ 解压数据 **17,391,077**（0x1095DE5） |
| 全 VFS | 12,093 个 `.ndfbin` 中仅 `everything.ndfbin` 含本类（1 实例）；四个值各只出现 1 次 |
| T-34-85M `#19914` 可达 | **0**（闭包 295 对象 / 107 类，不含本类） |

---

## 1. 它是什么、唯一实例与全部字节

### 1.1 类与唯一实例

- CLAS index **318**；唯一 PROP **1752** 名为 `TypeListForPlane`（class_id 318，schema 类型 `List`）。
- 全类只有 `#115155` 一个对象：`top=True`，恰好 1 个属性，无 `_ShortDatabaseName`、`ClassNameForDebug`、`ControllerName` 等名字/控制器字段。
- RTTI（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L8762–8764）：
  `TTypeListForPlane@Eugen` + `TSingleton<TTypeListForPlane>::Meta`；属性类型 RTTI 是
  `ITypedProperty<TContiguousVectorWithInSituStorage<TEuGString<wchar_t>, 0xBA, …>>`（宽字符串向量）。
- 它**不是** `TEnumFromNDF@IA@Eugen` 家族的枚举（那个家族才有 `Values`、`List<TableString>`、EXPR 导出名）。本类是 Wargame 命名空间的 `TSingleton` 数据类，只有一条普通 List 属性。
- 表编辑器按类 `TTypeListForPlane` 能看到它（唯一行）；`/unit` 对象页与 `data/editor/project.json` 都没有它（也不是单位模块，不能挂进 `Modules`）。

### 1.2 全表（4 项）

`TypeListForPlane` 在 table_store/`value_json` 的 JSON shape 是：

```json
[{"$widestr":"AirSup"},{"$widestr":"MultFigh"},{"$widestr":"GAA"},{"$widestr":"SEAD"}]
```

| 0 基下标 | 值 | UTF-16 字节 | 业务语义（按 TypeUnitHintToken 推断） | Jauge=4 描述符 | 固定翼单位 | 角色专属 AcknowUnitType | 其他 Acknow | TEnumUnitTypeForPool 同名下标 |
|---:|---|---:|---|---:|---:|---|---:|---:|
| **0** | `AirSup` | 12 | Air Superiority fighter（制空战斗机） | 84 | 84 | 15「AirSup」×11 | 27 ×73 | 8 |
| **1** | `MultFigh` | 16 | Multirole combat aircraft（多用途战机） | 83 | 83 | 16「Multirole」×13 | 27 ×70 | 56 |
| **2** | `GAA` | 6 | Ground Attack Aircraft（对地攻击机） | 93 | 93 | 17「GroundAtk」×8 | 27 ×85 | **无（不在 70 项里）** |
| **3** | `SEAD` | 8 | SEAD（压制敌防空） | 19 | 19 | 18「SEAD」×2 | 27 ×17 | 60 |

- 四项互不重复、无空项、无其它 item 类型。
- 四个值按 **WideString** 在整个 VFS 12,093 个 `.ndfbin` 中各只出现 **1 次**（就在本对象）；按 TableString 只另有 TEnumUnitTypeForPool.Values 的 AirSup(8)/MultFigh(56)/SEAD(60)（各 1 次），GAA 没有 TableString 命中。
- 全库 **只有这 1 个 `List<WideString>` 字段**（1 对象 4 项）。直字段的 WideString 共 4,295 个（TEugBWideString.Value 2,658；TUniteAuSolDescriptor.AliasName 1,626；TConstantWideString.Value 9；TUITacticalShootingCursorResource 2），列表里的 WideString 只有本表的 4 项。

### 1.3 原始字节与偏移（#115155，94 B，解压偏移 0x1095DE5）

```text
3e 01 00 00   class_id = 318 (TTypeListForPlane)
d8 06 00 00   prop_id  = 1752 (TypeListForPlane)
11 00 00 00   value type = 0x11 T_LIST
04 00 00 00   list length = 4
08 00 00 00   item[0] type = 0x08 T_WIDESTRING
0c 00 00 00   item[0] byte length = 12
41 00 69 00 72 00 53 00 75 00 70 00   "AirSup"（UTF-16LE）
08 00 00 00   item[1] type = 0x08
10 00 00 00   item[1] byte length = 16
4d 00 75 00 6c 00 74 00 46 00 69 00 67 00 68 00   "MultFigh"
08 00 00 00   item[2] type = 0x08
06 00 00 00   item[2] byte length = 6
47 00 41 00 41 00   "GAA"
08 00 00 00   item[3] type = 0x08
08 00 00 00   item[3] byte length = 8
53 00 45 00 41 00 44 00   "SEAD"
ab ab ab ab   END_MARK
```

- 对象起点 **0x1095DE5**；元素头分别在 0x1095DF5 / 0x1095E09 / 0x1095E21 / 0x1095E2F；UTF-16LE 字符数据分别在 **0x1095DFD / 0x1095E11 / 0x1095E29 / 0x1095E37**；END 在 0x1095E3F。
- 4 个元素块共 74 B（0x1095DF5..0x1095E3E）；`rebuild` 时元素总长不变即可原地重排。
- 前邻 `#115154 TSelectionDisplayOrderWargame`（偏移 17,390,617，460 B），后邻 `#115156 TWargameIALogicAccesser`（偏移 17,391,171）。对象按 id 顺序连续存储，对象 id 是隐式序号（不在记录里）。
- 全 VFS 只有 `everything.ndfbin` 有本类；没有第二份可做 A/B。

### 1.4 不是 TEnumFromNDF，也不是 TEnumUnitTypeForPool

| 类 | class_id | 对象 | 属性 | 元素 | 长度 | EXPR 导出 | 与 `TTypeListForPlane` 的关系 |
|---|---:|---:|---|---|---:|---|---|
| **TTypeListForPlane** | 318 | #115155 | `TypeListForPlane` | **WideString** | 4 | **无** | — |
| TEnumResourceList | 368 | #123124 | `Values` | TableString | 3 | `$/GFX/Everything/ResourceList_Enum` | 同族词表，无引用 |
| TEnumAlertMessageType | 372 | #125790 | `Values` | TableString | 17 | `$/GFX/Everything/AlertMessage_Enum` | 同族词表，无引用 |
| TEnumUnitTypeForPool | 373 | #125806 | `Values` | TableString | 70 | `$/GFX/Everything/Generated_TypeUnitForIAPool_Enum` | 3 个同名值，但不同词表/不同用途 |

- 三个 TEnum* 都是 `TEnumFromNDF@IA@Eugen` 的 C++ 单例枚举：`Values` 是 `List<TableString>`，有 EXPR 名，0 入/0 出，按 **0 基整数下标** 被消费（TIAStratModuleDescriptor.TypeForPoolSelection、TPoolElement.TypePriority 等）。
- 本类没有 `Values`、没有 TableString、没有 EXPR，也不是枚举类派生；不要把它当那个 70 项枚举的副本或子集。
- **同名对照**：TEnumUnitTypeForPool 的 70 项里 `AirSup=8`、`MultFigh=56`、`SEAD=60`；**没有 `GAA`**（它有 `AGM=2`、`Bomber=20`、`Interceptor=48`、`AntishipAircraft=9`）。三个同名值只是同名字符串，不构成引用。

### 1.5 邻近的 Wargame 顶层单例

- `#115154 TSelectionDisplayOrderWargame`（class 317）：`NATOIconOrder` = 55 个 TableString；同是顶层单例、无 EXPR、0 入/0 出，深档同样没找到读取者（见 [TSelectionDisplayOrderWargame.md](TSelectionDisplayOrderWargame.md)）。它是本类前邻。
- `#115156 TWargameIALogicAccesser`（class 319）：`InGameLogicIATo3D` / `StrategicLogicIATo3D` / `ShowRoomLogicIATo3D` 三个 OREF；是后邻，不是本表消费者。
- 本类属于 Wargame 命名空间的旧单例群，可能沿用自 AirLand Battle 的角色词表，但没有版本史证据，不能据此断言它是死数据。

---

## 2. 语义证据：与固定翼四类角色的对齐（推断，不是引用）

### 2.1 数据侧的三重对齐（本轮全量复算）

全库 `TTypeUnitModuleDescriptor` 共 **4,457** 个。带这四个 `TypeUnitHintToken` 的共 **558** 个（每架固定翼有 **两个**：一个带 `UnitInfoJaugeType=4` 的主件，一个不带 Jauge 的孪生件，被 `TModuleSelectorFilter.Descriptor` 引用）。按 `UnitInfoJaugeType=4` 的 **279** 个主件统计（US `.dic` 文本）：

| TypeUnitHintToken（US dic） | 描述符数（Jauge=4） | 固定翼单位数 | 本表对应短名/下标 |
|---|---:|---:|---|
| Air Superiority fighter | 84 | 84 | `AirSup` / 0 |
| Multirole combat aircraft | 83 | 83 | `MultFigh` / 1 |
| Ground Attack Aircraft | 93 | 93 | `GAA` / 2 |
| SEAD | 19 | 19 | `SEAD` / 3 |

链（本轮实扫，全部计数复核过）：

```text
279 × TUniteAuSolDescriptor.Modules[ 'TypeUnit' ]（Map 的 key 是 TableString 'TypeUnit'）
      └─ OREF → TModuleSelector（279 个，ControllerName 全为 'TypeUnitController'）
                     └─ Default → TTypeUnitModuleDescriptor（279 个，UnitInfoJaugeType=4）
                                     ├─ TypeUnitHintToken = 上述四类之一（US dic 文本）
                                     └─ TypeUnitValue = 缺失（279/279）
```

- 279 个 selector 的 `Default` 全部指向角色描述符；279 个 `Modules['TypeUnit']` 全部来自 `TUniteAuSolDescriptor`（`TUniteDescriptor` 0 命中）。
- 279 个 Jauge=4 描述符 **全部没有 `TypeUnitValue`**；所以不能拿 `TypeUnitValue` 的整数来匹配本表下标。
- 另 279 个无 Jauge 的孪生描述符被 279 个 `TModuleSelectorFilter.Descriptor` 引用；总 hint 计数是 168/166/186/38（=84/83/93/19 ×2）。**复算时别把 558 当 279 架。**

### 2.2 AcknowUnitType：四个飞机专用值 15–18 也与本表同序

`TUniteAuSolDescriptor.AcknowUnitType` 在 279 架固定翼上的分布：

| 角色 | 专属 AcknowUnitType（.ogg 反推名） | 用专属值的架数 | 用 27（AttackHeli）的架数 |
|---|---|---:|---:|
| AirSup | 15「AirSup」 | 11 | 73 |
| MultFigh | 16「Multirole」 | 13 | 70 |
| GAA | 17「GroundAtk」 | 8 | 85 |
| SEAD | 18「SEAD」 | 2 | 17 |

- 合计 34 架使用角色专属值，245 架用 27；15–18 的顺序与四个短名一一对应（虽然拼写不同：Multirole vs MultFigh、GroundAtk vs GAA）。
- 15–18 的名称来自 `TAcknowUnitDescriptor` 的 .ogg 文件名（`docs/SCHEMA_AUDIT.md` §4；`docs/NDF_DATA_GRAMMAR.md` §4.5）；27 是 "AttackHeli" 但被固定翼复用（旧文档也提到）。
- 例子：15 有 `#20602 Unit_F104G_NL`、`#20616 Unit_F15A_Baz`；16 有 `#20620 Unit_F15I_Raam`、`#20625 Unit_F16A_Block10_NL`；17 有 `#20661 Unit_F84F_NL`、`#20699 Unit_Kfir_C2`；18 有 `#20562 Unit_A4N_Ayit`、`#20647 Unit_F4E_Kurnass_2000`。

### 2.3 Filters[1] 是另一套粒度（7 个 Aircraft:* 标签）

279 架中 278 架有 `TTypeUnitModuleDescriptor.Filters[1]` 的 `Aircraft:*` 标签，共 7 种：

| 标签 | 条数 |
|---|---:|
| Aircraft: Air Superiority | 80 |
| Aircraft: Multirole | 73 |
| Aircraft: Bomber | 56 |
| Aircraft: Anti-Tank | 32 |
| Aircraft: SEAD | 19 |
| Aircraft: Anti-Ship | 14 |
| Aircraft: Interceptor | 4 |

这是军械库的筛选标签，**不是**本表的 4 类；本表四项与 `TypeUnitHintToken` 的 4 类一致（`GAA` 更不能和 `AGM`/`Bomber`/`Interceptor` 等池枚举混为一谈）。若想改飞机筛选，改 `Filters[1]`；改卡面职能，改 `TypeUnitHintToken`。

### 2.4 样本链（4 个代表）

| 角色 | 单位 | TModuleSelector | TTypeUnitModuleDescriptor | TypeUnitHintToken | hint US 文本 |
|---|---|---|---:|---:|---|
| GAA | `Unit_A10_Thunderbolt_II` #20557 | #32294 | #45191 | 70347 | Ground Attack Aircraft |
| MultFigh | `Unit_A37B_ROK` #20558 | #32315 | #45210 | 105194373442349 | Multirole combat aircraft |
| AirSup | `Unit_Avia_S105` #20575 | #32457 | #45356 | 12597452469 | Air Superiority fighter |
| SEAD | `Unit_EA6_Prowler` #20595 | #32607 | #45506 | 7664334 | SEAD |

（这四个单位的 `AcknowUnitType` 都是 27；专属 15–18 的例子见 §2.2。）

### 2.5 结论与边界

**数据侧强推断**：四项是固定翼四类角色的短名，0..3 的顺序与 AcknowUnitType 15..18 的序号同序。**但没有一条 ObjectReference、没有一个 NDF 字段、没有一条 EXE 指令把任何飞机/描述符连到 `#115155`**；`GAA` 的展开也是依据提示文本集合的推断。是否存在运行时消费者、按名字还是按位置，见 §7 的测试。

---

## 3. 引用、EXE 侧与“有没有人读”

### 3.1 全量边与可达性

| 方向 | 结果 |
|---|---|
| 出边 | **0**：`TypeListForPlane` 是 4 个 T_WIDESTRING；不含 ObjectReference，也不含 STRG/TRAN/IMPR 值 |
| 入边 | **0**：全量 126,019 对象、385,812 个 OREF 槽（含 List/MapList/Map 的 key+value）递归扫描无 target=115155 |
| 名字登记 | TOPO：`#115155` 在里面；**EXPR 无**（解压数据里 u32 115155 只出现 1 次 @0x11DAADA，属于 TOPO；不在 EXPR 段）；无 `_ShortDatabaseName`/`ClassNameForDebug` |
| T-34 闭包 | 295 对象 / 107 类，不含本类；`data/editor/project.json` 0 命中；`/unit` 不可达 |
| 全 VFS | 12,093 个 `.ndfbin` 全解压 0 错误；仅 `pc/ndf/patchable/gfx/everything.ndfbin` 含本类（1 实例）；四个 WideString 各只在其中出现 1 次 |

TOPO 0 基位置 **24,687** / 30,258；对象偏移 **0x1095DE5**、94 B。前邻 #115154（460 B），后邻 #115156。

### 3.2 EXE：只有注册、工厂、属性元数据与 getter

（`data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，与安装目录 exe 相同；只读，未运行。）

| 项目 | 值 |
|---|---|
| plain 类名 | VA `0x19C76F8`（file 0x15C6AF8）；xref 仅 `0xCBD2C3`（push，类注册） |
| 属性名 | VA `0x19C7744`；xref 仅 `0xCC6AEB`（push，属性注册） |
| RTTI 名 | `TTypeListForPlane@Eugen` VA `0x1EF2624`；Meta VA `0x1EF265A` |
| 类注册 | `0xCBD260`：分配 0xAC B 类描述符，push 类名 `0x19C76F8`、工厂 `0xCC4190` → `call 0x54F140`，结果存 `[0x204DEE4]` |
| 工厂 | `0xCC4190`：从 `[0x204DEE4]` 取类，push 0x2C → `call 0x556F90` 分配 44 B 实例 |
| 属性注册 | `0xCC6AE0`：读 `[0x204DEE4]`，push 0x1C / 0 / `0x19C7744` → `call 0xCB65F0`，再 `call 0x5658A0` 注册 |
| getter | `0xCC9A90`：`mov eax, [0x204DEE4]; ret`；位于 vtable `0x19C76C8` 第 3 槽（+8），.rdata 里的指针在 `0x19C76D0`；xref 索引 **0 个直接调用者** |
| RTTI 结构 | TD `0x1EF2618`，COL `0x1BC7AB8`；CHD 9 个基类：TTypeListForPlane → TBaseClass@RTTI → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor → TSingleton<TTypeListForPlane>::Meta → TSingletonBase@Meta |
| vtable | `0x19C76C8`，10 个方法槽：0xCBC070, 0x5690B0, **0xCC9A90**, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x55D190, 0x55D5D0, 0x563B90 |
| 属性 RTTI | `ITypedProperty<TContiguousVectorWithInSituStorage<TEuGString<wchar_t>, 0xBA, …>>`（L8764） |

- 对 `[0x204DEE4]` 的实质访问只有类注册、工厂、属性注册、getter 四处（另有 2 处是错位解码 `or eax, imm` 伪命中）。
- 对类名、属性名、`[0x204DEE4]`、getter 的引用**除此之外没有别的 xref**。四个值 `AirSup`/`MultFigh`/`SEAD` 在 EXE ASCII/UTF-16 中 0 命中；`GAA` 的 1 处 ASCII 命中在非字符串数据；`SEAD` 的 1 处（VA 0x19C78E8）是 Trait 词表里的 SEAD，与本表无关。
- **没有找到运行时读者**。这不能断言本表已死——可能经反射/虚拟调用/其它路径读取；需要断点或行为实验（§7）。

---

## 4. 怎么用 / 怎么改

### 4.1 定位（只读）

```text
python core\ndf_explore.py class-objs TTypeListForPlane      → #115155
python core\ndf_explore.py object 115155 --depth 2            → [AirSup, MultFigh, GAA, SEAD]
python core\ndf.py data\ndf\everything.ndfbin objects TTypeListForPlane
```

- 没有名字字段/EXPR，不能按名字搜索；用 class index **318** / object id **115155** / prop 1752。
- 它是顶层单例，不是单位模块；`/unit` 与 `data/editor/project.json` 没有它；不能加进 `Modules`，也没有任何字段可以指向它。
- 表编辑器按类名可以看到唯一行；显示为 `[{"$widestr":"AirSup"},…]`。`set_cell` 只写 `data/editor/table_edits.json` 的 overlay，**不改游戏文件**。

### 4.2 要改飞机角色/筛选，不要改本表

- 卡面职能文字：`TTypeUnitModuleDescriptor.TypeUnitHintToken`（LocalisationHash，u64；四类文本见 §2.1）。**不要**把短串写进去。
- 军械库筛选：`TTypeUnitModuleDescriptor.Filters[1]`（7 个 `Aircraft:*` 标签，见 §2.3）。
- 牌组特化：`Filters[3]` / `UnitTypeTokens`；`TypeUnitValue` 对这四类固定翼缺失，别当角色枚举去用。
- 确认语音：`TUniteAuSolDescriptor.AcknowUnitType`（15–18 / 27）以及 `TAcknowUnitDescriptor` 链（`TypeSpecific`/`Action`/`FXName`）。
- 改以上任何东西都要先克隆对应描述符/模块对象并改引用；`TModuleSelector`（#32294 等）是共享的，不能原地改来“只影响一架”。

### 4.3 如果一定要实验性地改本表

- 备份 `everything.ndfbin`；保存后按项目 `check` 校验。
- **等长改名**（总长不变）：直接改 UTF-16LE 字符数据。例：`AirSup` 在 0x1095DFD（12 B）、`MultFigh` 0x1095E11（16 B）、`GAA` 0x1095E29（6 B）、`SEAD` 0x1095E37（8 B）。
- **重排**（总长不变）：重写 0x1095DF5..0x1095E3E 的 74 B，把四个元素块按新顺序拼回；对象仍 94 B，不必搬家。**注意**元素块长度不同，顺序变了之后头/数据偏移也随之变，要按块搬。
- **增删 / 变长**：必须重写 `#115155` 的 OBJE 记录（`0x11 list + 0x08 item… + 0xABABABAB`），再 `ndf_build.rebuild` 使 OBJE/CHNK/TOC 偏移一致。现成工具没有“WideString 列表变长”helper；`add_string` 只对 STRG 有用，本类用不到。
- **不要**写 STRG 下标、TRAN/IMPR、OREF，或把值改成 `$str`/`tran:` 表示。表编辑器只做 overlay。
- 这是**全局唯一**实例、0 入边，没有可用于隔离的引用；`clone_object` 会把克隆体追加为 top-level，但没有任何消费者指向它，也不会有 EXPR。

---

## 5. 坑（易错点）

1. **不是枚举/不是模块**：没有 `Values`、不是 `TEnumFromNDF`；没有 `ControllerName` / `_ShortDatabaseName` / `ClassNameForDebug`；不能挂进 `Modules`。别拿 TEnumResourceList / TEnumUnitTypeForPool 的 EXPR 定位方式来照搬。
2. **是 `List<WideString>` 不是 `List<TableString>`**：元素是内联 UTF-16LE（0x08），不是 STRG 下标（0x07）、不是 TRAN/IMPR、不是 OREF。没有 STRG/TRAN 可改下标；等长 patch 才不动布局，增删/变长要 rebuild。
3. **0 条 ObjectReference**：无法用引用把飞机连到它；clone 无消费者；改它就是全局改唯一一份。全 VFS 没有第二份可 A/B。
4. **别把四个短串写进 `TypeUnitHintToken`**：它是 u64 LocalisationHash；四类的 US 文本是 Air Superiority fighter / Multirole combat aircraft / Ground Attack Aircraft / SEAD。短串是另一套（推测的）短码。
5. **它不是 `Filters[1]` 的 7 个 `Aircraft:*` 标签**：本表 4 类 = TypeUnitHintToken 口径；筛选是 7 类（含 Bomber/Anti-Tank/Anti-Ship/Interceptor），别混为一谈，也别为改筛选来改本表。
6. **别和 TEnumUnitTypeForPool 混**：70 项 TableString 枚举（有 EXPR），有 AirSup=8、MultFigh=56、SEAD=60，**没有 GAA**；它的消费是整数下标（TIAStratModuleDescriptor.TypeForPoolSelection、TPoolElement.TypePriority/TransportTypePriority）。本表没有整数语义。
7. **GAA 的拼写/展开无独立文档**：只在本表出现；"Ground Attack Aircraft" 是按 TypeUnitHintToken 集合推的。`MultFigh`/`GAA` 也与 Acknow 名 `Multirole`/`GroundAtk` 不同。
8. **AcknowUnitType 只有 34/279 架是专属 15–18**，其余 245 是 27（AttackHeli 旧名复用）；别以为所有飞机都自动按角色给了 Acknow，也别把本表当语音设置的入口。
9. **计数别算成 558 架**：全库 4,457 个 TTypeUnitModuleDescriptor 中 558 个带四类 hint（每架 2 份：Jauge=4 主件 + 无 Jauge 孪生件）；279 架是 `UnitInfoJaugeType=4` 的 279 个描述符 / 279 个 `TypeUnitController` selector / 279 个 `Modules['TypeUnit']` 单位。`Filters[1]` 合计 278 条（279 架中 278 架有标注）。
10. **279 个描述符的 `TypeUnitValue` 全缺**：不要用 `TypeUnitValue` 数字匹配本表下标。
11. **top-level ≠ 有 EXPR**：本类无 EXPR、无名字；它仅是 TOPO 根集合成员。无 EXPR 时别用 `$/…` 名去找；用 id #115155 / class 318。
12. **0 入边不等于死数据**：TTypeUnitTag 深档有“0 入边但 EXE 按导出路径查找”的先例；不过本类也没有正向的 EXE 读取证据。必须行为/断点实测。
13. **schema 的 meaning ‘类型列表飞机（直译）’ 是自动翻译**，不是语义证据。旧 `zh_labels` 的“类型列表/飞机类型列表”也仅是标签。
14. **表编辑器只写 overlay**；真实 NDF 改动需要备份 + patch/rebuild + 读回校验。EXE 地址来自当前 SHA `FE70…ECDE` 的版本，换补丁后重核。
15. **别把邻居当成本类**：#115154 是 TSelectionDisplayOrderWargame（NATOIconOrder），#115156 是 TWargameIALogicAccesser；class 318 不是 object 115155 的别名。

---

## 6. 来源 / 查过什么

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（字段规格）、§3（只读规则）；[DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001/E-004（本类无此类字段）
- [schema_reference.json](../../../data/reports/schema_reference.json) L26337–26354；[class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) L12017–12028；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L605；[DEEP_COVERAGE.md](../DEEP_COVERAGE.md) L365
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) L46–59（0x08 WideString / 0x11 List 等值类型）、L61–84（硬规则、标识）、L340–370（AcknowUnitType 15–18）、L431–441（Factory 7 的 279 个固定翼）
- [SCHEMA_AUDIT.md](../../SCHEMA_AUDIT.md) §4 L258–283（AcknowUnitType 15/16/17/18 的名称由 ack 音频文件名反推）；[05-identity-logic.md](../05-identity-logic.md)（全文无本类，仅 279 固定翼作为数量旁证）
- [TEnumUnitTypeForPool.json](../../../data/modules/deep/TEnumUnitTypeForPool.json) + [.md](TEnumUnitTypeForPool.md)（batch34；70 项；AirSup 8 / MultFigh 56 / SEAD 60；无 GAA）
- [TEnumResourceList.json](../../../data/modules/deep/TEnumResourceList.json) / [.md](TEnumResourceList.md)、[TEnumAlertMessageType.json](../../../data/modules/deep/TEnumAlertMessageType.json) / [.md](TEnumAlertMessageType.md)（TEnumFromNDF 对照）
- [TTypeUnitTag.json](../../../data/modules/deep/TTypeUnitTag.json) / [.md](TTypeUnitTag.md)（0 入边≠死数据的背景）
- [TSelectionDisplayOrderWargame.json](../../../data/modules/deep/TSelectionDisplayOrderWargame.json) / [.md](TSelectionDisplayOrderWargame.md)（紧邻前对象；无 EXPR 无读取者的 Wargame 顶层词表）
- [TTypeUnitModuleDescriptor.json](../../../data/modules/deep/TTypeUnitModuleDescriptor.json) / [.md](TTypeUnitModuleDescriptor.md)（TypeUnitHintToken 四类、7 个 Aircraft:*、TypeUnitValue 缺失、279 固定翼）
- [TUniteAuSolDescriptor.md](TUniteAuSolDescriptor.md)（AcknowUnitType 分布）；[TMouvementHandlerAirplaneDescriptor.md](TMouvementHandlerAirplaneDescriptor.md)（93/84/83/19 另一路统计）
- [UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §1.3–1.4、§3.2（无继承、OREF 弱类型、Modules 是 MapList）
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）只读：字符串/xref/RTTI/反汇编；[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L8762–8764；`archive/shelved/reverse_engineering/re_xrefs.pkl`、`archive/shelved/tools_legacy/re_pe.py` / `re_xref.py` / `re_query.py`
- `data/ndf/everything.ndfbin` 只读全量解析（core/ndf.py、core/ndf_explore.py、core/ndf_build.py、core/game_data.py、core/schema_audit.py）；全 VFS 12,093 个 `.ndfbin` 扫描（0 错误）
- **查过但无结果**：web_search `"TTypeListForPlane"` / `"TypeListForPlane"` / `"MultFigh"` / `"TTypeListForPlane" Eugen` / `site:github.com`（只得到无关结果）；`archive/research/WGRD-Mod-Toolkit-src` 与 `archive/research/rd_mod-src` 文档全文搜 TypeListForPlane / MultFigh / GAA 0 命中
- 旧浅层：`core/class_gloss.py:134`「飞机类型列表」；`archive/shelved/projects/editor/zh_labels.json` L1217/L1779「类型列表」；`archive/shelved/bigmek_data/schema/component_audit.json` L7250/L49397 仅有计数 1

---

## 7. 实验规格（全部 `not_run`；子 Agent 不启动游戏）

| ID | 实验 | 判读 |
|---|---|---|
| **TLFP-T1** same-length-rename | 备份；把四个 WideString 原地改成等长新串 `QirSup` / `QultFigh` / `QAA` / `QEAD`（字符数据分别在 0x1095DFD / 0x1095E11 / 0x1095E29 / 0x1095E37，仍 94 B）。A/B 看军械库空军页、卡面职能、筛选/排序、部署 A-10/F-15/F-14/EA-6B/A-4N、语音、AI 空袭池、日志。 | 出现新串或行为随改名变 → 运行时按字符串读；全不变 → 没有消费者或不按名字匹配；报找不到原词 → 按名查找。 |
| **TLFP-T2** reorder-elements | 备份；把 74 B 元素块重排为 `[SEAD, GAA, MultFigh, AirSup]`（总长仍 94 B）。A/B 看角色显示/排序、Acknow 语音类别、AI 空袭池。 | 某界面/语音随下标变 → 按位置消费（可检验 index+15→Acknow 假设）；全不变 → 未读或按名字/集合。与 T1 区分“按名/按位”。 |
| **TLFP-T3** append-Bomber-Interceptor | 备份；末尾追加 `Bomber`、`Interceptor`（分两次 A/B；重写 OBJE 并 rebuild），看空军页是否多出新角色；看 Bomber（A-6 Intruder #20567、A-4 Skyhawk II #20563）与 Interceptor（F-14 #20614、MiG-31 #20754）。 | 出新类别/行为变 → 可扩展的字符串匹配；崩/断言 → 固定长度或白名单；全不变 → 未读或该项不在路径。 |
| **TLFP-T4** empty-or-remove-field | 备份；count→0（重建 16 B 记录）或删属性；启动进空军页/牌组、部署固定翼。 | 崩/报错/功能失效 → 引擎假定非空或固定 4 项；照常 → 无消费者或容错；只筛选异常 → 被读但能容忍缺项。 |
| **TLFP-T5** runtime-breakpoint | 在未改 EXE 上对 getter `0xCC9A90` 下执行断点（或对 `[0x204DEE4]` 读点下条件断点，跳过注册阶段）；走主菜单→军械库（空军页、飞机卡、牌组）→部署固定翼/空袭/语音。记录命中、调用栈、读到的 4 项。 | 有命中 → 找到运行时消费者；0 命中 → 该路径不读本表（不排除其它模式/编辑器）。若测试通道不能下断点，优先 T1–T4。 |

---

## 8. 不确定项（open_questions）

1. 运行时谁读 `TypeListForPlane`？EXE 只有类注册/工厂/属性注册/getter（0xCC9A90），没有读字段的指令或直接调用 getter 的 xref；可能经反射/虚拟调用/编辑器/本版外路径。TLFP-T5 可判定。
2. 列表顺序是否有语义？0–3 是否 = 显示排序或 = AcknowUnitType 15–18 的序号（index+15）？数据同序但无代码证据；TLFP-T2。
3. 四个短名是显示/调试字符串还是运行时比较 key？它们是未本地化的 WideString；正常界面显示的是本地化全称。
4. `GAA` 的展开是推断（依据 TypeUnitHintToken 四类集合）；无独立命名文档。`MultFigh`/`GAA` 与 Acknow 名 `Multirole`/`GroundAtk` 的拼写差异是否说明两套独立枚举？
5. 为什么 TEnumUnitTypeForPool 有 AirSup/MultFigh/SEAD 而没有 GAA？两套词表是否曾互相映射（如 GAA→AGM/Bomber/Interceptor），或是完全独立？
6. 4 类（TypeUnitHintToken）与 7 个 `Aircraft:*` 筛选标签是什么关系？哪些标签属于 GAA 一类？
7. 279 架中仅 34 架使用专属 AcknowUnitType 15–18，其余 245 用 27；本表是否参与 Acknow 分类，还是仅旧配音词表？
8. 本类是否是 AirLand Battle 时代的遗留、在 Red Dragon 已无消费者？无版本史可比对。
9. 只被编辑器/数据校验读取（而不是玩法）的可能性？若如此，玩法测试看不到变化。
10. 为什么它是全库唯一的 `List<WideString>` 字段？是直接显示/调试用途还是旧格式遗留？
11. 长度是否硬编码为 4（增删会崩/被忽略）？空表/删字段如何？TLFP-T3/T4。
12. 表编辑器的 `[{"$widestr":…}]` overlay 是否能完整回放这种 List<WideString>？本轮只读未试。
