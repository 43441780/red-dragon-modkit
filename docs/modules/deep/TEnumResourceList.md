# TEnumResourceList — 资源种类枚举词表（0=CommandPoints / 1=PoliticPoints / 2=MoralPoints）

> **状态**：`needs_test` · **置信度**：`推测`（结构/计数/值/字节/0 入边/0 出边/唯一实例/EXPR 名 **确定**；0 基资源序号词表的用途与 0/1/2 映射 **强推断**；运行时消费者与改动效果 **未实测**）
> **档案**：[TEnumResourceList.json](../../../data/modules/deep/TEnumResourceList.json) · 2026-12-22 · `deep-enumresources`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level）全量只读复核；`data/reports/schema_reference.json`；全 VFS 12,093 个 `.ndfbin` 只读扫描；`data/orig/WarGame3.exe.orig` 只读字符串/xref、`archive/shelved/reverse_engineering/re_rtti.txt` RTTI。**本轮不启动游戏、不改 NDF；`tests` 全部 `not_run`。只写了本档案对应的 JSON + MD 两个文件。**

## 0. 一句话

**`TEnumResourceList` 是全局单例的“资源种类名称词表”：唯一属性 `Values` = 3 个 TableString，按 0 基下标是 `[Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints]`。它不存任何数值，0 条 ObjectReference 入边/出边，仅由 EXPR 名 `$/GFX/Everything/ResourceList_Enum` 登记；同库 TEugBInteger #123121–#123123 的导出名/值 0(推断)/1/2 与 `TModernWarfareResourcesAccesser #19` 的 Political=1 / Moral=2 与它同序对齐，支持 0=指挥/部署点、1=政治点、2=士气点——但“谁在运行时读它”仍未证实。**

| 项目 | 全库复核结果 |
|---|---:|
| 实例 | **1**：`#123124`（class_id **368**） |
| 类计数排名 | **232 / 375**（231 个类更多；**144** 个类同为 1 实例） |
| 声明属性 | **1**：`Values`（prop_id **1988**） |
| 填充 | **1 / 1**（100%）；无空对象、无其它属性 |
| 物理类型 | `T_LIST`(0x11)，长度 **3**；元素 `T_TABLESTRING`(0x07) + STRG 下标 |
| 值分布 | 全库唯一一组：`Resource_CommandPoints`、`Resource_PoliticPoints`、`Resource_MoralPoints` |
| top-level | **1 / 1**（True） |
| EXPR 导出 | **1**：`$/GFX/Everything/ResourceList_Enum` |
| 入边 / 出边 | **0 / 0**（ObjectReference） |
| 对象字节 / 偏移 | **44 B** @ 解压数据 **18,202,813** |
| 全 VFS | 12,093 个 `.ndfbin` 中仅 `everything.ndfbin` 含本类（1 实例） |
| T-34-85M `#19914` 可达 | **0**（闭包 295 对象 / 107 类，不含本类） |

## 1. 它是什么、唯一实例与全部字节

### 1.1 它是 TEnumFromNDF 家族的一个“名字词表”

- CLAS index **368**；唯一 PROP **1988** 名为 `Values`（class_id 368，schema 类型 `List`）。
- 全类只有 `#123124` 一个对象：`top=True`，恰好 1 个属性，无 `_ShortDatabaseName`、`ClassNameForDebug`、`ControllerName` 等名字/控制器字段。
- RTTI（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6901–6907）：
  `TEnumFromNDF@IA@Eugen` → `TEnumResourceList@IA@Eugen` + `TSingleton<TEnumResourceList>::Meta`；
  紧接着 `TEnumAlertMessageType`、`TEnumMovementType`。说明它是**由 NDF 提供的枚举类的 C++ 单例**。
- `Values` 是三个资源名称（TableString），不是 `TEugBInteger` 列表、不是数字列表、不是 ObjectReference 列表。
- 表编辑器按类 `TEnumResourceList` 能看到它（唯一行）；`/unit` 对象页与 `data/editor/project.json` 都没有它（也不是单位模块）。

### 1.2 Values 三项全表（数组下标 = 资源序号）

| 数组下标 | STRG 下标 | 值（STRG 文本） | TRAN 同名 token | 对齐的 TEugBInteger | 对齐的数值/字段 |
|---:|---:|---|---:|---|---|
| **0** | 30273 | `Resource_CommandPoints` | 368 | `#123121`：**props=[]**，`Value` 缺失；强推断读 **0** | `TModernWarfareResourcesAccesser #19` 没有 Command 字段；EXE 的 `TWargameResourcesAccesser` 旁有 `CommandPointResource` 属性名（NDF 无该属性）；`TPiggyBankDescriptor #114258` 不写 `CurrencyType` |
| **1** | 30274 | `Resource_PoliticPoints` | 369 | `#123122`：`Value=1` | `TModernWarfareResourcesAccesser #19.PoliticalPointResource=1`；`TPiggyBankDescriptor #114275.CurrencyType=1`；`InitialPoliticalPoints` |
| **2** | 30275 | `Resource_MoralPoints` | 370 | `#123123`：`Value=2` | `TModernWarfareResourcesAccesser #19.MoralPointResource=2`；`TPiggyBankDescriptor #114276.CurrencyType=2`；`MoralPointsToReach` |

- `TEugBInteger` 三个对象的 EXPR 导出分别是 `$/GFX/Everything/Resource_CommandPoints` / `.../Resource_PoliticPoints` / `.../Resource_MoralPoints`；**与 `Values` 三串文本相同**。这是名称表之间的同名，不是 ObjectReference（详 §3）。
- 三个 STRG 下标在全库 126,019 个对象的属性里**各只出现 1 次**（就在 #123124.Values[0..2]）；三串文本在 STRG 里也无重复。
- 三个 TRAN 下标 368/369/370 在 EXPR 树里**各恰好用 1 次**，分别是上面三个 TEugBInteger 叶子；`n.trans` 与 `n.strings` 是两张独立表。

### 1.3 原始字节 X 光（#123124，44 B，解压偏移 18,202,813）

```text
70 01 00 00   class_id = 368 (TEnumResourceList)
c4 07 00 00   prop_id  = 1988 (Values)
11 00 00 00   value type = 0x11 T_LIST
03 00 00 00   list length = 3
07 00 00 00   item[0] type = 0x07 T_TABLESTRING
41 76 00 00   item[0] value = 30273 → "Resource_CommandPoints"
07 00 00 00   item[1] type = 0x07
42 76 00 00   item[1] value = 30274 → "Resource_PoliticPoints"
07 00 00 00   item[2] type = 0x07
43 76 00 00   item[2] value = 30275 → "Resource_MoralPoints"
ab ab ab ab   END_MARK
```

- 偏移关系：对象起点 **18,202,813**；列表头 +8；item0 的类型在 **+16**、STRG 下标在 **+20**；item1 +24/+28；item2 +32/+36；END +40。前邻 `#123123 TEugBInteger`（18,202,793，20 B），后邻 `#123125 TEugBInteger`（18,202,857，44 B）。
- 三个下标（30273 = `0x7641`、30274=`0x7642`、30275=`0x7643`）小端写出正是 `41 76 00 00` 等。
- 解压数据里 u32 123124 只出现 **2 次**：TOPO @`0x11DD63E`、EXPR @`0x140685A`（OBJE 的对象 id 隐式顺序，不在记录里）。

### 1.4 同族（TEnumFromNDF）：3 个 NDF 词表，形状一模一样

| 类 | class_id | 对象 | prop_id | Values 长度 | EXPR 导出名 | ObjectReference 入边 |
|---|---:|---:|---:|---:|---|---:|
| **TEnumResourceList** | 368 | #123124 | 1988 | **3** | `$/GFX/Everything/ResourceList_Enum` | 0 |
| TEnumAlertMessageType | 372 | #125790 | 1993 | 17 | `$/GFX/Everything/AlertMessage_Enum` | 0 |
| TEnumUnitTypeForPool | 373 | #125806 | 1994 | 70 | `$/GFX/Everything/Generated_TypeUnitForIAPool_Enum` | 0 |

- 三者都：1 个 top-level 单例、唯一属性 `Values`（`List<TableString>`）、0 条 ObjectReference 入边/出边、RTTI 有 `TSingleton<...>::Meta`。
- RTTI 另有 **NDF 无实例**的同类：`TEnumMovementType`（L6906–6907）、`TEnumTransformerType`（L8505–8506）、`TEnumStrategicRoadType`（L8507–8508）。它们不在 `classes` 名单里，也没有 NDF 对象。
- **用法先例（非本类引用）**：`TEnumUnitTypeForPool` 的 70 项被 `TPoolElement.TypePriority`、`TIAStratModuleDescriptor.TypeForPoolSelection` 等按 **0 基整数下标**使用（见 [TPoolElement.md](TPoolElement.md) §4、[TIAStratModuleDescriptor.md](TIAStratModuleDescriptor.md) §5；例：T-34 的 21 = `CavTank`）；`TEnumAlertMessageType` 的 17 个 `AlertMsg_*` 在 [THudSoundDescriptor.md](THudSoundDescriptor.md) 中被作为警报文本 key 分析。二者同样 0 入边 —— 同族枚举的消费方式是**代码按整数/名字**，不是对象字段引用。

## 2. 它到底在干什么（分级结论）

| 等级 | 结论 |
|---|---|
| **确定（数据事实）** | class 368、prop 1988 `Values`、唯一实例 #123124（top=True、44 B、EXPR `$/GFX/Everything/ResourceList_Enum`）、`Values` 是 3 个 `T_TABLESTRING`（STRG 30273/30274/30275 → 三串 `Resource_*`）、0 条 ObjectReference 入/出边、全 VFS 唯一。 |
| **强推断 A（资源种类枚举词表）** | 数组下标 0/1/2 = `CommandPoints` / `PoliticPoints` / `MoralPoints`。证据：同名同序的三个 TEugBInteger 导出（#123122=1、#123123=2、#123121 空对象强推断 0）；`TModernWarfareResourcesAccesser #19` 的 Political=1/Moral=2；`TPiggyBankDescriptor.CurrencyType` 的 1/2；Army General 的初始政治/士气字段；EXE 的 `TWargameResourcesAccesser` + `CommandPointResource` 属性名。全部是数值/名字对齐，**没有一条 OREF**。 |
| **强推断 B（按 0 基下标被 C++ 单例读）** | RTTI 有 `TEnumFromNDF` 基类、`TSingleton<TEnumResourceList>::Meta`；EXE 有 TEnumResourceList 的懒构造 getter（0xA8F9B0，xref 0xA8FA13）；同族 `TEnumUnitTypeForPool` 已有跨类 0 基索引的硬用法。 |
| **未定** | 运行期谁读它、什么时候读、是否按数组下标、改后有没有可观察变化；`Values` 的字符串是做显示/日志/调试/脚本 key 还是完全没被读。**tests 全部 not_run，EBI/TPool 等其它档只提供对齐旁证。** |
| **边界 / 反证** | 它不是数值表、不是单位模块、不是资源余额/速率/上限；不在 T-34 闭包、不在 `/unit`、不在 `project.json`；与 `TResourceTexture` 等资产类无关。 |

## 3. 与 TEugBInteger、ResourcesAccesser、TPiggyBankDescriptor 的“对齐”（不是引用）

```text
TEnumResourceList #123124.Values（STRG 30273..30275）
  [0] Resource_CommandPoints  ──同名──▶  $/GFX/Everything/Resource_CommandPoints  → TEugBInteger #123121（props=[]，强推断 0）
  [1] Resource_PoliticPoints  ──同名──▶  $/GFX/Everything/Resource_PoliticPoints  → TEugBInteger #123122（Value=1）
  [2] Resource_MoralPoints    ──同名──▶  $/GFX/Everything/Resource_MoralPoints    → TEugBInteger #123123（Value=2）

TModernWarfareResourcesAccesser #19：PoliticalPointResource=1，MoralPointResource=2（无 Command 字段）
TWargameResourcesAccesser #20：NDF 0 属性空对象；EXE 类名旁有 CommandPointResource 属性名
TPiggyBankDescriptor #114275.CurrencyType=1、#114276=2；#114258 缺失（推断 0）
```

- **TEugBInteger**（[TEugBInteger.md](TEugBInteger.md) §2.1–2.2）：三个 `TEugBInteger` 对象 top=True、各 1 条 EXPR 导出，名字就是上面三串。`#123121` 是唯一 0 属性对象（不是显式 `Value=0`）；`#123122=1`，`#123123=2`。TEugBInteger 的 3 个对象分别有 0 / 3 / 2 条 OREF 入边（dico key、曲线坐标）——那些入边都与本类无关。
- **TModernWarfareResourcesAccesser #19**（class 7，top=True）：只有 `PoliticalPointResource`(prop 43)=1、`MoralPointResource`(prop 44)=2 两个 UInt32；字段名是 **Moral**PointResource（不是 Morale）。NDF 里找不到 `CommandPointResource` 属性。
- **TWargameResourcesAccesser #20**（class 8，top=True）在本版 NDF 是 **0 属性空对象**。EXE 字符串 `TWargameResourcesAccesser`（file `0x15BC86C`）之后紧跟 `CommandPointResource`（file `0x15BC888`，VA `0x19BD488`），且有一个属性注册 xref（`0xC122DB` 的 push）。这支持“0 号资源 = CommandPoint”，但**不是 NDF 可编辑字段**，也没有 OREF。
- **TPiggyBankDescriptor**（[TPiggyBankDescriptor.md](TPiggyBankDescriptor.md) §3.1）：Army General 战略队的 `PiggyBanks = [#114275 CurrencyType=1, #114276 CurrencyType=2]`；经典队 `#114258` 的 `CurrencyType` 未写（若缺省 0，则对应 CommandPoints，未测）。`CurrencyType` 与本类之间 0 条 OREF。
- **TStrategicMapInitialisationParameters**：战役场景里的 `InitialPoliticalPoints`、`MoralPointsToReach` 与政治/士气对应（引自 TPiggyBankDescriptor 深档）；只是语义对齐，不是本类字段。
- **名字表的共享文本**：`TEnumResourceList.Values` 走 **STRG**（30273–30275 → `n.strings`）；TEugBInteger 的 EXPR 叶子名走 **TRAN**（368–370 → `n.trans`）。两张表的字符串相同，但索引不同、互不引用。**不要把 TRAN 下标写进 Values**（反之亦然）。

## 4. 引用、入边 / 出边、共享与可达性

### 4.1 全量边计数：0 入 / 0 出

| 方向 | 结果 |
|---|---|
| 出边 | **0**：`Values` 是 `T_LIST` 的 3 个 `T_TABLESTRING`，没有任何 ObjectReference；对象不指向其它对象 |
| 入边 | **0**：遍历全部 126,019 个对象的属性（含 `T_LIST` / `T_MAPLIST` / `T_MAP` 的 key+value），没有 OREF 指向 `#123124` |
| 名字登记 | EXPR `$/GFX/Everything/ResourceList_Enum` → oid 123124（**不是 ObjectReference**） |
| 原始数据中 id 出现 | 仅 **2** 次：TOPO `0x11DD63E`、EXPR `0x140685A`；OBJE 里无对象 id |
| T-34-85M `#19914` 闭包 | 295 对象 / 107 类；**不含** TEnumResourceList，也不含 TEugBInteger |
| `data/editor/project.json` | 0 命中；`/unit` 页不可达 |
| 全 VFS | 12,093 个 `.ndfbin` 全解析、0 错误：仅 `pc/ndf/patchable/gfx/everything.ndfbin` 含本类（1 实例）；三个资源字符串也只在该文件出现 |

### 4.2 有没有共享？

- **对象级：没有**。它是唯一实例且 0 入边，没有别的对象通过 OREF “共用”它；反过来说，如果引擎通过代码单例读它，那它是**全局唯一**的一份词表（所有模式共用同一词表），改它就是全局改 —— 这是 Singleton 的语义，不是对象图共享。
- **字符串级：** 三串 STRG 下标各只被 `#123124.Values` 使用 1 次；但同名文本也出现在 TRAN 表（被 TEugBInteger 的 EXPORT 使用）。同文本 ≠ 同一个表项。
- **克隆**：`clone_object` 会把它追加为新的 top-level（原对象 top=False 无，原对象 top=True，clone 也 top），但不会新增 EXPR 名；没有任何字段能指向 clone，因此没有可用的 clone 用途。

### 4.3 EXE/RTTI 侧（只读静态，不证明消费）

- RTTI：`TEnumFromNDF@IA@Eugen`（L6901）、`TEnumResourceList@IA@Eugen`（L6902）、`TSingleton<TEnumResourceList>::Meta`（L6903）。
- EXE 字符串：`TEnumResourceList` 在文件 `0x15A70A0`（VA `0x19A7CA0`）；唯一 xref `0xA8FA13` 在其懒构造 getter `0xA8F9B0` 内（`push 0x34`、`push 0x19A7CA0`、`push 0xA919A0`、`call 0x54F140`，写全局 `0x203652C`）。
- 该 getter 的 1 个直接调用者 `0xA92181` 随后 `call 0x56D3C0`（push `0x4DC620`）。再外层没有找到 xref；没有从本类名到具体 UI/资源结算函数的静态链。
- **EXE 的 `Resource_CommandPoints`、`Resource_PoliticPoints`、`Resource_MoralPoints` 字符串 0 命中；`ResourceList_Enum` 0 命中。** 所以内部的三个资源名只在 NDF 的 STRG/TRAN，不在 EXE 字面量里。
- 本地化：US `interface_ingame.dic` 有 `command points`×4（另有 `command zone` 含义）、`Political points`×1、`Morale Points`×1；`interface_outgame.dic` 有 `Command points`×2。**它们不是本类 `Values` 字符串的本地化 key**（内部名不出现）。

## 5. 怎么用 / 怎么改

### 5.1 先读（已验证）

```powershell
$env:PYTHONIOENCODING='utf-8'
& 'C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe' core\ndf.py data\ndf\everything.ndfbin objects TEnumResourceList
# #123124 class=TEnumResourceList top=True
#    Values                                   List           [List x3]
```

- 表编辑器里按类名 `TEnumResourceList`（自动标签 `tenumresourcelist_123124`）→ 唯一行；`Values` 列文本为
  `json:[{"$str":"Resource_CommandPoints"},{"$str":"Resource_PoliticPoints"},{"$str":"Resource_MoralPoints"}]`。
- Python 只读：`o = [o for o in n.objects if o.class_id == n.classes.index('TEnumResourceList')][0]`；`o.props` 只有一个 `(1988, Value(type=17, items=[Value(type=7,value=30273),…]))`。

### 5.2 表编辑器（只是 overlay，不改游戏）

`TableStore.set_cell(123124, "Values", 'json:[{"$str":"..."}, ...]')` 可写进 `data/editor/table_edits.json`（overlay），但 **不会写 NDF**（`core/table_store.py` 文件头注释）。用来观察/试填空可以；要进游戏必须走 §5.3。

### 5.3 直接改 NDF（备份副本；仅在实验时）

1. **等长改（推荐，最小）**：对象在解压数据偏移 `18,202,813`；三个 STRG 下标在 **+20（30273）**、**+28（30274）**、**+36（30275）**，各 4 B 小端。
   - 交换 0/1：把 `+20` 与 `+28` 的 u32 对调（`41 76 00 00` ↔ `42 76 00 00`）；其它一字节不动。
   - 改成已存在字符串：查 `n.strings.index("某文本")` 后写入对应 dword；若继续用 `n.strings`/`n.trans`，注意别写成 TRAN 下标。
2. **新字符串**：`core.ndf_build.add_string(cont, "MyName")` 追加 STRG 并自动 rebuild（返回新下标）→ 重新 parse → patch 对应 item 的 dword → 再 rebuild。
3. **增 / 删条目**：必须重写 `#123124` 的整条 OBJE 记录（`class 4B + prop 4B + type 0x11 4B + count 4B + count×8B + END 4B`），再用 `core.ndf_build.rebuild` 重排 OBJE/CHNK/TOC。**仓库没有列表变长的现成 helper**（`NdfEditor.set_scalar` 只支持标量；`ndf_build.clone_object` 只克隆整个对象且会加 TOPO）。
4. 写后读回：1 个实例、class_id 368、prop 1988、长度 3、STRG 下标/文本；`top=True`；EXPR 名仍是 `$/GFX/Everything/ResourceList_Enum`。再做加载/日志测试（§7）。

### 5.4 “想改玩法数值”请去别处（本类没有数值）

| 想改的东西 | 真正该改的位置 |
|---|---|
| Army General 初始政治点 / 士气阈值 | 战役场景 `TStrategicMapInitialisationParameters.InitialPoliticalPoints` / `MoralPointsToReach`（各 campdyn 的 `dfscriptingforalternative1.ndfbin`；见 TPiggyBankDescriptor 深档） |
| 队伍有哪些货币池 / 是什么种类 | `TTeamCurrencyManagerModuleDescriptor.PiggyBanks` → `TPiggyBankDescriptor.CurrencyType` |
| 哪些资源有数值/索引字段 | `TModernWarfareResourcesAccesser #19` 的 `PoliticalPointResource` / `MoralPointResource`（只有 2 个字段）；`TWargameResourcesAccesser` 在 NDF 无字段 |
| 经典部署点/指挥点的收入、上限 | 不在本类；需另找场景/规则/引擎常量（本档未定位） |

### 5.5 什么时候不要改

- 不要为了“给资源多一个种类 / 改资源名”在没有实验的情况下改长度/顺序：下游是按 0/1/2 的假定写的（`TModernWarfareResourcesAccesser` 1/2、`CurrencyType` 1/2 等）。
- 不要只改本类就宣称改到了 TEugBInteger 的 `Value` 或 EXPORT 名：它们没有 OREF；两边独立。
- 不要把它接进单位 / 模块 / `TModuleSelector`；它不是那种类（无 ControllerName、无槽名）。`/unit` 看不到它。

## 6. 坑（改前必读）

1. **它不是数值**：没有金额、上限、速率、初始值；只有三个 TableString。改它最多改“资源种类的名字/顺序”。改数值去 §5.4。
2. **不是 ObjectReference 列表**：`Values` 的元素是 0x07 TableString（STRG 下标）；它不引用 TEugBInteger #123121–#123123，TEugBInteger 也不引用它。不要“把它指到 #123121”之类的想法；物理上根本没有 OREF 槽。
3. **0 入边 / 0 出边**：全库无对象引用它，它也不引用任何对象；T-34 闭包 0、`/unit` 不可达、`project.json` 0 命中。输出里不是缺数据，是这个类的本质。
4. **不是 `TEnumAlertMessageType`（17 项）也不是 `TEnumUnitTypeForPool`（70 项）**：三者同族但各 1 个单例、不可混用；名字相近的 RTTI-only TEnumMovementType / TEnumTransformerType / TEnumStrategicRoadType 在 NDF 没有实例。
5. **STRG 30273–30275 ≠ TRAN 368–370**：前者是 `Values` 用的 TableString 下标，后者是 TEugBInteger EXPORT 叶名用的 token。两张表文本相同、索引不同；写错表就读不到。
6. **表编辑器只写 overlay**：`data/editor/table_edits.json`；要进游戏必须 patch/rebuild。`ndf_edit.NdfEditor.set_scalar` 不支持 List。
7. **改长度要重写 OBJE 并 rebuild**：目前没有列表变长 helper；44 B 记录结构见 §1.3。`clone_object` 会新增 top-level 且不登记 EXPR 名，别拿它当“模板克隆”。
8. **0=CommandPoints 是强推断，未实测**：依据是同名 TEugBInteger、ResourcesAccesser 1/2、CurrencyType 1/2、EXE CommandPointResource。没有从 CurrencyType / ResourcesAccesser 到本类的 OREF，也没有 schema enum 注释。
9. **“CommandPoints” vs 经典 UI 的 deployment points**：本地化里两种说法都有；interface_ingame 还有 command zone 的 “command points”。本类内部名只证明“内部叫 CommandPoints”，不证明经典模式的显示/数值归属。
10. **`TWargameResourcesAccesser #20` 是 NDF 空对象**，EXE 里的 `CommandPointResource` 没有 NDF 属性/值；不要试图在表编辑器给它写非声明字段。同理 `TModernWarfareResourcesAccesser #19` 只有 Political/Moral 两个字段，没有 Command。
11. **top-level + EXPR 名 ≠ 有消费者**：有 14,384 个 top-level 对象没有 EXPR 导出（不是所有 top 都有名）；本类有 EXPR 名，但仍可能只是编辑器/旧数据。0 入边不能推出“没用”，有名字也不能推出“有用”——只能靠 §7 实测。
12. **`Values` 的字符串不在 EXE 字面量里、不在 `.dic` 本地化键里**：不要拿 `Resource_CommandPoints` 去 `.dic` 找显示文本（本地化是 u64 hash 键）；US 显示词是 `Political points` / `Morale Points` / `command points`。
13. **没有名字字段**：`_ShortDatabaseName`/`ClassNameForDebug` 都没有；表编辑器标签 `tenumresourcelist_123124` 是自动生成，不是数据。按 class 或 id #123124 找。
14. **schema_reference 只写 `List`**：没有元素类型提示（真实元素 0x07），不要因为 schema 只写 List 就当数字列表。
15. **全 VFS 只有这一个实例**：12,093 个 `.ndfbin` 中只有 everything.ndfbin 有；不要到 world.ndfbin / ui/components 找第二份。

## 7. 测试规格（全部 `not_run`，由 lead 统一测试通道执行）

> 前提：备份 `everything.ndfbin`；每个实验用独立副本；一次只改一个变量；本子 Agent 不启动游戏、不改原版。

| ID | 要验证什么 | 操作摘要 | 判读 |
|---|---|---|---|
| **ERL-T1** `swap-values-0-1` | 下标顺序是否被运行时按序消费 | 只对调 #123124.Values[0]/[1] 的 STRG 下标（+20 ↔ +28）；进经典遭遇战 + Army General，对照未改副本看政治/士气/指挥标签、HUD、买兵/加点 | 对调后显示/行为随下标变 → 按 0 基下标读；完全不变 → 未读或顺序无关；加载报错 → 校验固定顺序 |
| **ERL-T2** `rename-values-new-strings` | 字符串内容本身是否被读 | `add_string` 加 3 个 `Resource_Test*`，把三个下标改成它们；进同样界面看 HUD/日志/异常 | 出现新名或原显示丢失 → 名称被运行时读；加载报找不到原名 → 按名查找；无变化 → 不参与运行时 |
| **ERL-T3** `drop-command-entry` | 长度是否固定为 3、0 号能否缺 | 重写 OBJE 为 2 项 `[Politic, Moral]`（44→36 B）+ rebuild；启动两模式 | 加载/运行正常 → 未读或长度不固定；崩溃/越界/资源栏异常 → 引擎假定 3 项 |
| **ERL-T4** `append-fourth-value` | 能否加第 4 项、是否多余项 | `add_string` 加 `Resource_TestFourth`；重写为 4 项（44→52 B）+ rebuild；启动 | 越界/加载失败 → 只接受 3 项；界面多出项 → 按长度枚举；无变化 → 未消费 |
| **ERL-T5** `accesser-index-counterpart` | 从数值侧验 1=政治/2=士气/0=指挥 | 不改本类：A) `TModernWarfareResourcesAccesser #19` 的 1↔2 对调；B) 只把 Political 1→0；进 Army General 对照 | 政治/士气对调 → 1/2 语义实证（与 TEnumResourceList 对齐）；Political→0 出现异常/变指挥点 → 0 号可接受 |
| **ERL-T6** `expr-export-name-dependence` | 是否按 EXPR 名查枚举 | 改 EXPR 树 oid 123124 的叶 token（`ResourceList_Enum` → 另一已存在 token；需手改 EXPR/rebuild）；启动看日志 | 报找不到枚举/路径 → 按 EXPR 名查；无变化 → 按类 Singleton 或未消费 |
| **ERL-T7** `teugb-name-independence` | 同名 ≠ 共享 | 只改 TEugBInteger #123122.Value 1→7（预期 dico key1 + 2 处曲线连带变），本类不动；再测只改本类；读回并启动 | 两边值不互改 → 证实无共享/无自动同步；若一侧变化影响另一侧 → 存在按名动态匹配（目前无证据） |

（完整 `what`/`result` 见 JSON `tests`；共 7 条，全部 `not_run`。）

## 8. 未知项 / 待验证（详见 JSON `open_questions`）

- **谁在运行时读它？** 0 条 ObjectReference 入边、0 个数据字段指向它；只能推断为 `TSingleton<TEnumResourceList>` 的枚举。EXE 里只定位到懒构造 getter（0xA8F9B0）→ 一个 wrapper 调用者（0xA92181），没有后续调用链，未见 UI/结算的静态消费者。
- **下标是否严格 0 基并绑定 Command/Politic/Moral？** 全部证据都是同值/同名/同序对齐（TEugBInteger 空对象推断 0，1/2 明确；ResourcesAccesser 1/2 明确；CurrencyType 1/2 明确）；无字段直接引用本类，1-based 未能 100% 排除。
- **这三个字符串被读去做什么？** `.dic` 无内部名（不是本地化 key），EXE 无字面量；可能是调试/编辑器/枚举名显示，也可能根本不被运行时读。
- **TWargameResourcesAccesser 的 `CommandPointResource`**：EXE 有属性名与注册代码，NDF 的 #20 却是空对象；该字段是否以默认 0 在 C++ 里存在？为何未序列化？
- **0=CommandPoints 在经典模式下对应 deployment points 还是 Army General 的 command points？** 本地化里两种词都存在；不能仅凭内部名断言。
- **STRG 与 TRAN 的同名同步是人工/自动/编辑器导出？** 为什么 Values 走 STRG、EXPR 叶子走 TRAN？
- **长度 2/4、任意改名是否合法？** 引擎是否在 C++ 硬编码“3 个资源类型”？（ERL-T3/T4）
- **是否按 EXPR 路径名（`$/GFX/Everything/ResourceList_Enum`）查找？**（ERL-T6）
- **RTTI-only 的 TEnumMovementType / TEnumTransformerType / TEnumStrategicRoadType** 在 NDF 没有类/实例，其值表从哪来？是否反推 TEnumFromNDF 的通用注册机制？
- **其它版本/补丁/其它 ndfbin 的不同？** 当前 VFS 只有 1 个实例；未扫旧版本游戏目录/存档。
- **top-level 且有 EXPR 名 ≠ 已证实被使用**：0 入边可能是“代码副作用”的全球词表，也可能是遗留数据。

## 9. 证据摘要与来源

### 9.1 可复算的数字

- `schema_reference.json:29838–29855` → TEnumResourceList：`objects=1`；唯一属性 `Values`，type=`List`，used=1，total=1，fill=1.0，samples=`['List[3]']`，meaning=`取值列表`，meaning_source=`auto-exact`，unknown_tokens=`[]`。
- `data/ndf/everything.ndfbin`：1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 STRG / 16,219 TRAN / 15,874 条唯一 EXPR 导出；class index **368**；PROP **1988** name=`Values` class_id=368。
- 实例 `#123124`：top=True；1 属性；解压偏移 **18,202,813**、**44 B**；前邻 #123123（18,202,793，20 B）、后邻 #123125（18,202,857，44 B）。
- 逐字节：`70 01 00 00 | c4 07 00 00 | 11 00 00 00 | 03 00 00 00 | 07 00 00 00 | 41 76 00 00 | 07 00 00 00 | 42 76 00 00 | 07 00 00 00 | 43 76 00 00 | ab ab ab ab`。
- `Values`：T_LIST(17) len 3；三个 T_TABLESTRING(7) 下标 30273/30274/30275 → `Resource_CommandPoints` / `Resource_PoliticPoints` / `Resource_MoralPoints`。它们在全部对象属性里各出现 1 次（仅此处）；STRG 无重复文本。
- `n.trans[368..370]` 文本相同，各在 EXPR 树使用 1 次；分别构成 TEugBInteger `#123121` / `#123122` / `#123123` 的 EXPR 叶名 `$/GFX/Everything/Resource_*`。
- EXPR：`$/GFX/Everything/ResourceList_Enum` → oid 123124；15,874 条导出之一。u32 123124 在解压数据只出现 2 次：TOPO `0x11DD63E`、EXPR `0x140685A`。
- 边：递归遍历 126,019 对象（含 List/MapList/Map 的 key+value）入边 **0**、出边 **0**。T-34-85M #19914 闭包 = 295 对象 / 107 类，不含本类。`data/editor/project.json` 0 命中。
- 同族：TEnumAlertMessageType #125790（17 项，prop 1993，EXPR AlertMessage_Enum）、TEnumUnitTypeForPool #125806（70 项，prop 1994，EXPR Generated_TypeUnitForIAPool_Enum）；均 1 实例、top=True、0 入边、0 出边。
- 全 VFS：12,093 个 `.ndfbin` 全解析、0 错误；唯一 `pc/ndf/patchable/gfx/everything.ndfbin`（与本地 data 副本同 sha256）；三个资源字符串也只在该文件。
- RTTI：`re_rtti.txt` L6901–6907、L8505–8508、L11979–11980（见 §1.4、§4.3）。
- EXE：30,103,040 B；`TEnumResourceList` file `0x15A70A0`（VA `0x19A7CA0`）；xref 0xA8FA13 → getter 0xA8F9B0（push 0x34 / 0x19A7CA0 / 0xA919A0；call 0x54F140；写 0x203652C）；getter 1 个调用者 0xA92181。`CommandPointResource` VA `0x19BD488`、xref 0xC122DB；`PoliticalPointResource` VA `0x19C5864`、`MoralPointResource` VA `0x19C587C`。
- 本地化：US `interface_ingame.dic`（`command points`×4、`Political points`×1、`Morale Points`×1）；`interface_outgame.dic`（`Command points`×2）。内部名 `Resource_*` 不在 `.dic`。
- 旧浅档：`archive/shelved/bigmek_data/schema/class_schema_all.json:3486`（objects=1、property_count=1、Values types=['List'] occurrences=1）；`component_audit.json:55014`（count 1 / sample_ids [123124] / missing_props ['Values']）；`archive/shelved/projects/editor/zh_labels.json:1543`（“资源列表”）。
- 检索无结果：`docs/modules/00-overview.md`、`05-identity-logic.md` grep 本类 0 命中；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`、`archive/research/rd_mod-src/development/docs/*` 0 命中；web_search 2026-12-22 查询 `TEnumResourceList` / `TEnumFromNDF` / `Resource_CommandPoints` / `Resource_PoliticPoints` 等无 WGRD 相关结果（仅通用 NDF 解析器 [ndf-parse-csharp](https://github.com/dninemfive/ndf-parse-csharp)，不含本类）。

### 9.2 来源

- [schema_reference.json](../../../data/reports/schema_reference.json) → `TEnumResourceList`（objects=1；Values/List/fill 1.0；meaning 取值列表/auto-exact）；[schema_classes.json](../../../data/reports/schema_classes.json):95；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md):620–623；[DEEP_COVERAGE.md](../DEEP_COVERAGE.md):286。
- [everything.ndfbin](../../../data/ndf/everything.ndfbin) 只读全量解析（`core/ndf.py`）；[ndf_explore.py](../../../core/ndf_explore.py)、[nest_graph.py](../../../core/nest_graph.py) 的对象/引用模型；[table_store.py](../../../core/table_store.py):131–221,567–589（value_json / edit_text / overlay）；[ndf_build.py](../../../core/ndf_build.py):86–136（add_string / clone_object / rebuild）；[ndf_edit.py](../../../core/ndf_edit.py):56–85（set_scalar 仅标量）。
- 全 VFS 扫描（`core/game_data.py`；12,093 个 `.ndfbin`，0 错误）；`data/reports/vfs_index.json`（文件存在性）。
- [TEugBInteger.md](TEugBInteger.md) §2.1–2.2 与 `TEugBInteger.json`（#123121 缺 Value→强推断 0、#123122=1、#123123=2；三个同名 EXPORT）；[TPiggyBankDescriptor.md](TPiggyBankDescriptor.md) §3.1 与 `TPiggyBankDescriptor.json`（CurrencyType 0/1/2 旁证）；[TTeamCurrencyManagerModuleDescriptor.md](TTeamCurrencyManagerModuleDescriptor.md) 与 JSON。
- [TIAStratModuleDescriptor.md](TIAStratModuleDescriptor.md) §5、[TPoolElement.md](TPoolElement.md) §4、[TPoolModel.md](TPoolModel.md)（TEnumUnitTypeForPool 的 70 项 0 基索引先例）；[THudSoundDescriptor.md](THudSoundDescriptor.md)（TEnumAlertMessageType 的 17 项 AlertMsg_*）。
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.4（0x07 TableString=STRG 下标、0x11 List、无继承、稀疏实例）；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §1.3–1.4（ObjectReference = id + class id 的弱类型指针）。
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6901–6907、L8505–8508、L11979–11980；`data/orig/WarGame3.exe.orig`（30,103,040 B）只读串/xref；`archive/shelved/reverse_engineering/re_xrefs.pkl`。
- 本地化 `pc/localisation/us/localisation/interface_ingame.dic` / `interface_outgame.dic`。
- 旧浅档：`archive/shelved/bigmek_data/schema/class_schema_all.json:3486`、`component_audit.json:55014`、`archive/shelved/projects/editor/zh_labels.json:1543`。
- [DEEP_PLAN.md](../DEEP_PLAN.md) §2；[DEEP_QA.md](../DEEP_QA.md)。
- web_search 2026-12-22（`TEnumResourceList` / `TEnumFromNDF` / `Resource_CommandPoints` / `Resource_PoliticPoints` / `Wargame Red Dragon resource enum`）：无 WGRD 社区字段级资料；唯一相关为通用 [ndf-parse-csharp](https://github.com/dninemfive/ndf-parse-csharp)（不是本类说明）。

---

**本档增量（相对旧资料）**：首次逐字节确认唯一实例 #123124 的完整 44 B 记录与偏移；确认 `Values` 是 3 个 `T_TABLESTRING`（STRG 30273–30275）而非 OREF；确认 0 入边/0 出边、top=True 与 EXPR 名 `$/GFX/Everything/ResourceList_Enum`（旧 TEugB 档未提此名）；把 0/1/2 与 TEugBInteger #123121–123123、ResourcesAccesser #19、CurrencyType、EXE 的 CommandPointResource 逐项对齐；核对同族 3 个 TEnumFromNDF 词表与 RTTI-only 成员；给出 STRG 下标 patch 位置、表编辑器 overlay 限制与 7 个未执行实验。**未改其它文件。**
