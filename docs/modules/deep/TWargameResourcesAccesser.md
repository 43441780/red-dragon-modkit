# TWargameResourcesAccesser 深度档案 —— 战争游戏资源访问器（0 属性 / EXE 注册 CommandPointResource 的经典资源编号单例）

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-22 · 作者 `deep-wargameresources` · 状态 **needs_test** · 置信 **推测**（结构/计数/地址与静态消费确定；运行时语义未实机）
>
> 机器可读版：[`data/modules/deep/TWargameResourcesAccesser.json`](../../../data/modules/deep/TWargameResourcesAccesser.json)。
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 30,362 STRG / 16,219 TRAN / 15,877 EXPR 节点）。EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，imagebase `0x400000`，build 131544）。**本轮只读；没有启动游戏、没有改 NDF。**

## 0. 一句话

**TWargameResourcesAccesser 是经典 Wargame 侧的 `TSingleton` 资源访问器：NDF 只有 1 个 0 属性、8 字节的空对象 `#20`（class 8，top=True，无 EXPR，0 入 / 0 出，不在 T-34）；EXE 里它并不空——**类描述符 `0x0204C9F4`、工厂 `0xC11B30` 分配 `0x20` B 并写实例指针 `0x0204BC78`，唯一注册属性 `CommandPointResource` 绑在 `+0x1C`、默认 0（`0xC122D0`）；NDF 没有这条 PROP，所以运行时字段=0。`.text` 的 21 处读取把 `+0x1C` 当资源 key 传给 `0xB80580` / `0xB7BBA0` / `0x1316740` 等 helper。按 TEnumResourceList 词表（`0=Resource_CommandPoints`）与经典队唯一 piggybank `#114258`（未写 CurrencyType，按缺省 0）对齐，它表示**资源编号 0 = `Resource_CommandPoints`**。**0 属性 = 不可通过 NDF 改，不是空壳。**

```text
NDF: class index 8 = CLAS[8] = TWargameResourcesAccesser
     PROP: class_id 8 的声明数 0 → key_fields = []（0/0，完整覆盖）
     object #20: top=True（TOPO 0-based #13 / 30,258），解压 offset 2873 (0x0B39)，8 B
                 `08 00 00 00 ab ab ab ab`，props=[]；
                 #19 TModernWarfareResourcesAccesser（前）/ #21 TModernWarfareSupplyDescriptor（后）
     OREF 全库扫描: 126,019 对象 / 385,812 槽位 → 入 0 / 出 0
     EXPR: 15,877 节点 / 15,874 个带 oid 的命名导出（15,872 叶 + 2 内部），oid 20 = 0 命中
     VFS: 12,093 ndfbin / 21 叠加层 / 0 解析失败 → 只有 everything.ndfbin 有 1 个 #20
     历史: 11 个 _ndfL_ 层 → 每层都是 class[8] / #20 / top=True / props=0

EXE (build 131544):
     RTTI  re_rtti.txt:8274  TWargameResourcesAccesser
           re_rtti.txt:8275  TSingleton<TWargameResourcesAccesser>::Meta
     class builder 0xC0E190 → push 0x20 / 0x19BD46C / 0xC11B30 / [0x2011CD4] → call 0x54F140
                       → class descriptor global 0x0204C9F4（size 0x20）
     factory 0xC11B30 → alloc 0x20 B (0x556F90) → instance global 0x0204BC78
                      → vtable 0x19BD43C（+0xC 的 TSingleton 子对象 0x19BD434→0x19BD468）
                      → 0xC11BBA  mov dword [edi+0x1C],0
     property registration 0xC122D0 → CommandPointResource (VA 0x19BD488) → offset 0x1C
     instance pointer 0x0204BC78: 26 个 .text 立即数引用全为真实指令
                      = 21 处读取 [reg+0x1C] + 5 处生命周期（工厂写 / 两套析构读+清 0）
     21 处读取：B80580→B4AE00 ×6；B7BBA0 ×6；1316740 ×3；先读入局部 ×6
```

## 1. 数据事实速览

| 项 | 值 | 说明 |
|---|---|---|
| 类名 / 类索引 | `TWargameResourcesAccesser` / **`CLAS[8]`** | everything.ndfbin 只读重算 |
| schema 条目 | **无** | `schema_reference.json` 是 365 键 dict；本类是 10 个 0 属性类之一（见 §1.2） |
| 声明属性 | **0** | PROP 表 class_id=8 的行数 0；`class_schema_all` → `property_count:0, properties:{}` |
| 实例 | **1**：`#20`，`top=True`，`props=[]` | 唯一；top 0-based 位置 13 / 30,258 |
| 对象记录 | 8 B `08000000 abababab`；解压 offset **0x0B39 (2873)** | 下一对象 `#21` 从 2881 开始 |
| 名字字段 | **无** `_ShortDatabaseName` / `ClassNameForDebug` / `ControllerName` | 0 属性；只能按 class/id 找 |
| EXPR 导出 | **0** 条指向 oid 20（15,877 节点、15,874 个带 oid 的命名导出） | 没有 `$/GFX/Everything/...` 名字 |
| ObjectReference | **入 0 / 出 0**（385,812 个槽位递归扫描） | 不能从任何单位/模块页走到 |
| 全 VFS | 12,093 个 .ndfbin（21 个叠加层）只有 `pc/ndf/patchable/gfx/everything.ndfbin` 有它 | 0 解析失败；全 VFS PROP 里 `CommandPointResource` 0 次 |
| 11 个历史层 | 每层 class 8、1 个 `#20`、top=True、0 属性 | 各层对象数见 §2.3 |
| T-34 | **不在** `Unit_T34_85M #19914` 的 295 对象 / 107 类 / 420 边闭包；`data/editor/project.json` 0 | 不是 T-34 配件或模块 |
| 运行时字段 | `CommandPointResource`（EXE 注册，`+0x1C`，4 B，默认 **0**） | **不是 NDF 声明属性**；见 §3 |
| 旧资料 | `class_schema_all`：objects 1 / property_count 0；component_audit：count 1、sample_ids [20]、prop_count 0、zh_class 'TWargameResourcesAccesser' | 旧名未翻译 |

CLI 复核（只读）：

```powershell
$py = "C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
& $py core\ndf.py data\ndf\everything.ndfbin objects TWargameResourcesAccesser
#20 class=TWargameResourcesAccesser top=True
& $py core\ndf_explore.py props TWargameResourcesAccesser
TWargameResourcesAccesser  (0 declared properties)
& $py core\ndf_explore.py object 20 --depth 1
TWargameResourcesAccesser #20  (0 properties set)
```

### 1.1 先纠偏：0 属性 ≠ 运行时只是个空壳

- NDF 里它确实只有 8 字节：`class_id 8` + `END_MARK 0xABABABAB`。没有字段、没有引用、没有名字。**`key_fields=[]` 就是 0/0 的完整覆盖**；不要凭空补 `CommandPointResource`。
- 但 C++ 运行期对象有 **0x20 字节**：vptr + 内嵌的 TSingleton 子对象 + `+0x1C` 的 `CommandPointResource`（默认 0）。EXE 的 21 处业务读取明确把它当资源 key 使用（§3.6）。所以正确读法是「**数据层空、运行期忙**」。
- 这个类不是可挂载模块：没有 ControllerName / Selection / Fields，不能在 `/unit` 的“添加模块”里找到，也不在 `data/editor/project.json`。

### 1.2 为什么 `schema_reference.json` / `UNIT_SCHEMA.md` 搜不到

- `data/reports/schema_reference.json` 是 **365 键** dict，只遍历有 PROP 的类；缺的 10 个键正好就是 10 个 0 属性类：`FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`TBaseClass`、`TCosmeticSetToPoseOperatorDesc`、`TDebugDepictionSelector`、`TLabelTransformScaleAsInterface`、`TMissileCarriageConnoisseurHandler`、`TSequenceCondition_CmdInDeck`、`TUnitIdleManagerArtillerieAutoMoteurDescriptor`、`TWargameResourcesAccesser`。
- `data/reports/schema_classes.json` 的 375 名单索引 **364** 是 `TWargameResourcesAccesser`；`data/schema/unit_schema/class_schema_all.json` 的 `classes.TWargameResourcesAccesser = {"objects":1,"property_count":0,"properties":{}}`；`CLAS[8]` 就是它。
- `docs/UNIT_SCHEMA.md` 没本类行（它只列有属性类；L495 是本类的同伴 `TModernWarfareResourcesAccesser`）。旧 `bigmek` 的 `class_schema_all.json`、`component_audit.json` 也都能查到它（0 属性、1 个样本 #20）。

## 2. 唯一实例与全版本分布

### 2.1 唯一对象 #20 的原始记录

```text
解压后 OBJE data offset 0x0B39 (2873):
  08 00 00 00 | ab ab ab ab
  class_id 8     END_MARK
  共 8 B；下一对象从 2881 开始（#21 TModernWarfareSupplyDescriptor，top=True）
```

- `Ndf` 解析：`objects[20].props == []`、`top == True`。TOPO 0-based 序号 **13 / 30,258**。没有 `_ShortDatabaseName` / `ClassNameForDebug`。
- 前邻 `#19 TModernWarfareResourcesAccesser`（top=True，2 属性，32 B，PoliticalPointResource=1 / MoralPointResource=2）；后邻 `#21`、`#22 TModernWarfareSupplyDescriptor`。相邻只是数据区相邻，不是引用。
- 同一排 `#18 TEvaluationMenaceConstantesDescriptor`、`#19`、`#20` 都是 top-level 全局对象，但没有 NDF 关系。

### 2.2 引用扫描：0 入 / 0 出 / 无 EXPR

对 everything.ndfbin 全部 **126,019 个对象** 的所有属性递归（`T_LIST`、`T_MAPLIST`、`T_MAP` 的 key 和 value 都走）共 **385,812** 个 `T_OBJECTREF` 槽位：

- 指向 `#20` 的边：**0**；从 `#20` 出发的边：**0**（它 props=[]）。
- 没有任何 `TModuleSelector` / `TModuleDescriptor` / `TUniteAuSolDescriptor` / `TUniteDescriptor` 指向它；`#20` 也不指向任何对象。
- EXPR 树自写遍历：15,877 个节点（$ → $/GFX → $/GFX/Everything 这支下 15,874 个带 oid 的命名导出；15,872 个叶子 + 2 个有 oid 的内部节点）。`oid=20` 出现 **0** 次，也不在任何路径名上；它没有名字，完全是靠 class 表/拓扑或 C++ 全局指针访问的对象。
- 无属性 → 没有 `T_TRANSTABLE` / import 字段，E-001/E-004 的 `0x09+0xAAAAAAAA` 误读问题对本类不适用。

### 2.3 全 VFS 与 11 个历史层

- **当前 VFS 叠加**（`core.game_data.GameData()`，21 层）：**12,093** 个 `.ndfbin`、**0** 解析失败、**351,940** 个对象。只有 `pc\ndf\patchable\gfx\everything.ndfbin` 含 `TWargameResourcesAccesser`（1 个实例 #20）。全 VFS 的 PROP 中 `CommandPointResource` 出现 **0** 次。其余 12,092 个文件没有本类。
- **11 个历史层**（`data/orig/_ndfL_{48574,49125,49964,58710,59095,59638,68335,72352,116084,130278,131544}.orig`，每个 EDAT 2,664 个 ndfbin）：每层都在 `everything.ndfbin` 找到 **恰 1 个 `#20`、class 8、top=True、0 属性**。各层 `everything` 的对象总数如下（合计 1,320,208）：

| 版本 | everything 对象数 | 本类实例 | top | 属性 |
|---|---:|---:|---|---:|
| 48574 | 115,093 | #20 ×1 | True | 0 |
| 49125 | 115,093 | #20 ×1 | True | 0 |
| 49964 | 115,093 | #20 ×1 | True | 0 |
| 58710 | 120,313 | #20 ×1 | True | 0 |
| 59095 | 120,514 | #20 ×1 | True | 0 |
| 59638 | 120,516 | #20 ×1 | True | 0 |
| 68335 | 120,516 | #20 ×1 | True | 0 |
| 72352 | 120,516 | #20 ×1 | True | 0 |
| 116084 | 120,516 | #20 ×1 | True | 0 |
| 130278 | 126,019 | #20 ×1 | True | 0 |
| 131544 | 126,019 | #20 ×1 | True | 0 |

> 说明：11 个历史层的 object id 都固定是 `#20`，但不要把它当跨版本/跨 mod 的保证；本档的偏移、id、VA 全部针对 131544 原版。

### 2.4 T-34 / 编辑器

- 以 `ClassNameForDebug == 'Unit_T34_85M'` 精确定位 `#19914`；对其做 ObjectReference BFS 得 **295 对象 / 107 类 / 420 条出边**，不含 `#20`。
- `data/editor/project.json` 以及 `data/editor/` 下没有任何对象/类名命中。
- 它不是单位模块，不能 `Modules[...]` 挂载，/unit 里点到；只能在通用表编辑器按 `class 8` / `#20` 看到（0 个可编辑属性）。

## 3. 它做什么：EXE 131544 的只读静态证据

> 证据等级：数据、地址、计数是只读复核的确定事实；运行时 `[0x0204BC78]+0x1C=0` 与“0=CommandPoints”是直接静态推断，未实机。

### 3.1 RTTI 与字符串 / xref

| 项 | 值 |
|---|---|
| RTTI 类型 | `re_rtti.txt:8274` `.?AVTWargameResourcesAccesser@IA@Eugen@@`（TD `0x1EE0398`） |
| RTTI 单例 | `re_rtti.txt:8275` `.?AV?$TSingleton@VTWargameResourcesAccesser@IA@Eugen@@$0A@@Meta@Eugen@@`（TD `0x1EE03D0`） |
| 类名字符串 | VA `0x19BD46C`（file `0x15BC86C`）；唯一 xref `0xC0E1F3`（push） |
| 属性名字符串 | `CommandPointResource` VA `0x19BD488`（file `0x15BC888`）；唯一 xref `0xC122DB`（push） |
| 其它 | 没有 `CommandPointResource` 的第二处 xref；没有按名查找/脚本绑定的字符串用法 |

### 3.2 类注册与工厂

- **类构建函数入口 `0xC0E190`**：先懒查 `[0x0204C9F4]`；为 0 时 `push 0` / `push 0x20` / `push 0x19BD46C`（类名）/ `push 0xC11B30`（构造回调）/ `push [0x2011CD4]` → `call 0x54F140` → `mov [0x0204C9F4],eax`。
  - 类描述符全局 `0x0204C9F4`；实例大小参数 `0x20`；构造回调 `0xC11B30`。
- **工厂 `0xC11B30`**：
  1. `push 0x20; call 0x556F90` 分配 0x20 B 对象，`edi` = 指针；
  2. `0x54EC90` 基类构造；
  3. 建 `+0xC` 的 TSingleton 子对象：先 vtable `0x19BD434`，+0x10 字节、+0x14/+0x18 dword 清 0（`0xC11B7E–0xC11B93`）；
  4. **`0xC11B9E mov [0x0204BC78],edi`** —— 唯一实例指针全局；
  5. `call 0x5179F0` 把 `&this+0xC` 注册到 TSingleton 链；
  6. 写主 vtable `0x19BD43C`，`+0xC` 的 vtable 改成 `0x19BD468`；
  7. **`0xC11BBA mov dword [edi+0x1C],0`** —— `CommandPointResource` 的默认 0。
- 两个全局不要混：**`0x0204BC78` 是实例指针**（工厂写、21 处业务读）；**`0x0204C9F4` 是类描述符指针**（类构建写、slot2 getter `0xC13B10` 返回；8 个 .text 引用）。对照 `TModernWarfareResourcesAccesser`：实例 `0x0204CBE8`、类描述符 `0x0204DD28`。

### 3.3 属性注册：唯一的 `CommandPointResource` 绑 `+0x1C`

```text
0xC122D0  push esi
0xC122D1  mov  esi,[0x0204C9F4]     ; 类描述符
0xC122D7  push 0x1C                  ; native offset
0xC122D9  push 0
0xC122DB  push 0x19BD488             ; "CommandPointResource"
0xC122E0  call 0x5447E0
0xC122EA  push eax
0xC122EB  call 0x5658A0
0xC122F0  pop esi
0xC122F1  ret
```

- 这是本类**唯一**一次属性注册（函数内没有第二个属性名）。
- 注册后的 C++ 类描述符在 `0x0204C9F4`，字段在实例 `+0x1C`，4 B，默认 0。从同族 `TModernWarfareResourcesAccesser` 的 `UInt32` 双字段与这里的哈希 key 用法，读作 UInt32。
- **NDF 侧没有 `CommandPointResource` PROP 行、也没有对象属性**：所以这条注册只定义了运行时字段和默认值，没有来自 NDF 的数据绑定。全 VFS 的 PROP 名中 `CommandPointResource` 0 次（本轮扫描）。

### 3.4 vtable 与 0x20 B 运行期对象

- 主 vtable `0x19BD43C`（前 10 槽）：`0xC0C360`（deleting destructor）、`0x5690B0`、**`0xC13B10`（`mov eax,[0x0204C9F4]; ret`，类描述符 getter）**、`0x557690`、`0x55AB50`、`0x55AC80`、`0x530B30`、`0x55D190`、`0x55D5D0`、`0x563B90`。`0xC0C040` 是 adjustor thunk：`sub ecx,0xC; jmp 0xC0C360`。
- `+0xC` 的 TSingleton 子对象：构先后 vtable `0x19BD434 → 0x19BD468`。
- 运行期字段（analysis 命名，不是 NDF 符号）：

| label | offset | width | 值 / 证据 |
|---|---:|---:|---|
| vptr | 0x00 | 4 | 主 vtable `0x19BD43C`（工厂 `0xC11BAC`） |
| TSingleton 子对象（嵌入） | 0x0C | 16 | vtable `0x19BD434→0x19BD468`；+0x10/+0x14/+0x18 初值 0；未逐字段定名 |
| **CommandPointResource** | **0x1C** | **4** | 唯一注册属性；默认 **0**；21 处读；只有工厂 `0xC11BBA` 写 0 |

### 3.5 实例指针 `0x0204BC78`：26 处直接引用

- `.text` 中 `0x0204BC78` 的立即数出现 **26** 次，全部是真实指令（按所在函数序言对齐 capstone 逐条核对）；`.data` / `.rdata` 无额外引用。
- 分类：**21 处读取 `[reg+0x1C]`** + **5 处生命周期**（1 处工厂写指针、2 处析构读指针→`+0xC`→`call 0x514C30` 摘 TSingleton 链、2 处随后 `mov dword [0x0204BC78],0`）。
- 关键提醒：`0x11D4F38` / `0x11D9C02` 是位于 `0x11D4F36` / `0x11D9C00` 的 `mov ecx,[0x0204BC78]` 指令的 imm32，**也是读取**（正确指令紧接着 `push dword [ecx+0x1C]`，call `0x1316740`）。不要把它们当作数据而扣减读取数。

| 类型 | 指令 VA | 摘要 |
|---|---|---|
| 读取 | `0xBCD567` `0xBD10C1` `0xBD415A` `0xBD8688` `0xBE848B` `0xC0C6FD` `0xC0C95F` `0xC17390` `0xC18BAF` `0xC1BAE5` `0xC1BEE2` `0xC1C7E6` `0xC1D1DD` `0xC2055D` `0x1040821` `0x104201B` `0x10609CF` `0x11D4F36` `0x11D9C00` `0x11DD847` `0x134AE3A` | 全部 `[reg+0x1C]` |
| 生命周期 | `0xC0C0FB`、`0xC0C11B`、`0xC0C392`、`0xC0C3B2`、`0xC11B9E` | 两套析构（读指针→摘链→清 0）+ 工厂写指针 |
| 写 `+0x1C` | 仅 `0xC11BBA`（`mov [edi+0x1C],0`） | 工厂默认；未见业务写入 |

### 3.6 21 处读取：字段被当资源 key

| 用法 | 数量 | 指令 VA |
|---|---:|---|
| `push [reg+0x1C]` → `0xB80580` → `0xB4AE00` 解码 | 6 | `0xBD10C1`、`0xBD415A`、`0xC0C6FD`、`0xC0C95F`、`0x104201B`、`0x10609CF` |
| `… → 0xB7BBA0`（4 参、按 key 哈希查找/更新） | 6 | `0xBCD567`、`0xBD8688`、`0xBE848B`、`0xC18BAF`、`0xC1D1DD`、`0xC2055D` |
| `… → 0x1316740`（int key 的 8 B 项查找） | 3 | `0x11D4F36`、`0x11D9C00`、`0x11DD847` |
| 先读入 `[ebp-…]` / 局部，后循环/构结构使用（未逐条追到最终消费） | 6 | `0xC17390`、`0xC1BAE5`、`0xC1BEE2`、`0xC1C7E6`、`0x1040821`、`0x134AE3A` |

- `0xB80580` 是以 `ecx+0x14` 的哈希结构按 int key 查表的 helper；`0xB4AE00` 对返回值做解码。它与 `TModernWarfareResourcesAccesser` 的 Political/Moral 读取点相同。
- `0xB7BBA0` 是 `ecx` + 4 个栈参的按 key helper：`test` 第二参、在 `ecx+0x14` 哈希按 `[ebp+8]`（=资源编号）查节点，随后走条件加减/通知路径（未完全命名）；`0x1316740` 也用于 MWRA 的 Political/Moral 路径。
- 所在函数的字符串线索（只说明领域，不代表直接读取关系）：`0xBD0FB0` 有 `'Erreur sur la zone de conquete : %1.'`；`0xC0C680/0xC0C8D0` 有飞机/Team 管理提示；`0xC1C740/0xC1D0B0` 有 `EarnCommandPointsWithSeveralUnitsOnCommandZone`、`TimeBeforeEarningCommandPoints`、`IncomeMultiplierInPercent` 等配置键；`0x11DD690` 有 `HUD_PROD/HUD_PROINC/HUD_PROCOM/HUD_UNKN`；`0x1060670` 有 `$/GFX/Everything/StrategicActionConfiguration`；`0x134AD80` 有 `replay_%Y-%m-%d_%H-%M-%S`。
- 结论：字段是**资源种类编号/key**，不是金额；读点遍布部署/收入/购买/HUD/战略行动/回放等可能的消费路径（精确命中待实测）。

### 3.7 资源编号 0 = CommandPoints（强推断）

| 证据 | 内容 |
|---|---|
| 字段名 | `CommandPointResource` 直译“指挥点资源”；`0xC122D0` 注册、`+0x1C` 默认 0 |
| 资源词表 | `TEnumResourceList #123124.Values[0..2]` = `Resource_CommandPoints` / `Resource_PoliticPoints` / `Resource_MoralPoints`（STRG 30273–30275） |
| 数值锚点 | `TEugBInteger #123121`（0 属性→0）/ `#123122.Value=1` / `#123123.Value=2`，EXPR 名正好是三串；`TModernWarfareResourcesAccesser #19` Political=1 / Moral=2 |
| 经典队货币池 | `TTeamCurrencyManagerModuleDescriptor #114248`（ControllerName=TeamCurrencyManagerController）→ `PiggyBanks=[#114258]`；`#114258` 是 0 属性的 `TPiggyBankDescriptor`（**未写 CurrencyType**，按缺省 0）。Army General 的 `#114271` 则恰有两个池 `#114275=1`、`#114276=2` |
| 用法 | 21 处读取都把 `+0x1C` 传作 int key；与 MWRA 的 1/2 是同型资源 helper |

**强推断**：`+0x1C=0` → 资源枚举下标 0 → `Resource_CommandPoints`；`#114258` 的缺省 0 与它对应。**缺口**：全是同值/同序/同域对齐，没有 ObjectReference；0 也是 C++ 工厂清 0 的默认，不能排除“未设置/无效”的替代解释；未实机。判别实验见 WRA-T1–T4/T7。

### 3.8 它不做什么

- 不保存部署点/指挥点的余额、收入速率、上限、初始值——本类没有数值字段。
- 不是单位模块，不参与 `Modules` / `TModuleSelector` / `TUnite*` 的拼装。
- 不引用 `TEnumResourceList`、`TEugBInteger`、`TPiggyBankDescriptor`（0 条 OREF）；改词表/货币池不会自动改这里的 0。
- 没有 NDF 可编辑字段：表编辑器/对象页里是 0 行属性，`NdfEditor.set_scalar` 无处可写；不能通过 NDF 改它的值。

## 4. 关系：谁引用它 / 它引用谁

### 4.1 NDF 层

- 出边 **0**：0 个属性，没有 List/Map/ObjectReference/字符串字段。
- 入边 **0**：126,019 个对象、385,812 个 OREF 槽位递归扫描，无任何对象指向 #20。
- EXPR **0**；它无名字，只在 TOPO 里 top=True。没有任何 `_ShortDatabaseName`。
- 因此它不可从 T-34 / 单位页逐层钻取，也不可通过按名搜索；只能按 class 8 / id 20 或 C++ 指针访问。

### 4.2 运行期关系（不是 NDF 边）

```text
Class descriptor [0x0204C9F4] --slot2--> 0xC13B10 (getter)
Factory 0xC11B30 --alloc 0x20--> [0x0204BC78] --+0x1C--> CommandPointResource = 0
                              \
                               +--> 21 个读取点（0xB80580 / 0xB7BBA0 / 0x1316740 / 局部）
NDF #20 (top-level, class 8, 0 props)  --（没有 OREF、没有 EXPR；实例化/赋值时序未定位）--> C++ TSingleton
```

- 实例化：EXE 有 `TSingleton<TWargameResourcesAccesser>::Meta` RTTI、类构建/工厂、`0x5179F0` 的 TSingleton 链登记；但 NDF #20 与工厂调用之间的确切时序未逐指令定位（WRA-T5）。
- 所有消费者共享同一 `0x0204BC78` 实例，字段在静态上恒定 0。

### 4.3 容易混淆的对象（都不是本类）

| 对象 | 关系 |
|---|---|
| `TModernWarfareResourcesAccesser #19`（class 7） | 紧邻；PoliticalPointResource=1、MoralPointResource=2（NDF 可写两个 UInt32）；同排 TSingleton；0 OREF 互通。不要把它的字段加到 class 8，也不要把本类的 CommandPointResource 加到 class 7 |
| `TEnumResourceList #123124`（class 368） | 3 项 TableString 词表 `[Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints]`；0 入/0 出，EXPR `$/GFX/Everything/ResourceList_Enum`；非 OREF |
| `TEugBInteger #123121–#123123` | 0 属性（推断 0）/1/2，EXPR 名同三串；非本类字段 |
| `TTeamCurrencyManagerModuleDescriptor #114248 / #114271`、`TPiggyBankDescriptor #114258 / #114275 / #114276` | 经典队 1 个池（未写 CurrencyType，缺省 0）、战略队 2 个池（1/2）；两者无 OREF |
| `TModernWarfareSupplyDescriptor #21/#22`（SupplyPointCostInCommandPoints） | 只共 “CommandPoints” 一词，有独立价值；不是本类字段 |
| `TCommandManagerModuleDescriptor` | 指挥单位的模块（DeploymentDuration / WithdrawalDuration），跟资源访问器无关 |
| `TGameDesignAddOn_CommandPoints`、`TModernWarfareCommandPointGenerationHelper` | 只在 EXE 的 RTTI/字符串里出现的名字；NDF 类表没有同名类；不能当本类属性 |
| `TResourceTexture` / `TResourceMultiMaterialMesh` / `TResourceAnimationMapHolder` / `TWargameIALogicAccesser` 等 | 名字带 Resource/Accesser，无关系 |

## 5. 典型样本

1. **唯一对象 `#20`**（本类样本）：`top=True`，8 B `08000000 abababab`，0 属性，无名字；`Ndf` 对象 offset 2873。是“数据层空、运行期字段 0”的典型 0 属性 TSingleton。
2. **语义旁证（相邻）`#19 TModernWarfareResourcesAccesser`**：class 7，top=True，32 B，`PoliticalPointResource=1`、`MoralPointResource=2`；同样 TSingleton，但 NDF 有 2 个 UInt32。这解释 `1/2` 的映射，也是 `0=CommandPoints` 的补集。
3. **语义旁证（词表）`#123124 TEnumResourceList`**：`Values=[Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints]`（STRG 30273–30275）；0 基顺序。
4. **语义旁证（经典队货币池）`#114258 TPiggyBankDescriptor`**：由经典 `TTeamCurrencyManagerModuleDescriptor #114248` 的 `PiggyBanks[0]` 引用；0 属性（未写 CurrencyType），按缺省 0 对齐资源 0。Army General 的 `#114271` 两个池是 1/2。

## 6. 共享 / 克隆 / 删除

- **NDF 对象级**：唯一实例、0 入边、0 出边 → 没有共享叶子的概念，也没有任何对象会因删除 `#20` 而悬空。
- **运行期**：`TSingleton<TWargameResourcesAccesser>` 一个实例，指针 `[0x0204BC78]`；21 个读取点共享同一字段。它是**全局**的（不是 per-unit / per-faction），改一次（如果动态改）对全部消费者生效（单例结构强推断，未实测）。
- **clone 第二实例**（WRA-T6）：`ndf_build.clone_object(20)` 会得到另一个 top-level 空对象；没有 OREF、无 EXPR，C++ 工厂仍只写一个 `[0x0204BC78]`。clone 是否被采用、是否触发重复注册/加载错误未知；不要拿 clone 当可用副本。
- **删除 `#20`**（WRA-T5）：NDF 层面可删，但它没有引用，不影响别的对象；是否影响 loader 对 class 8 的实例化/TSingleton 的建立未知。不要发布删除后的正式档。

## 7. 怎么用 / 怎么改

1. **先确认它是什么**：不是数值池，不是模块。`/unit` 里到不了；表编辑器按类 `TWargameResourcesAccesser`（class_id 8）→ 唯一 `#20`，0 个属性。CLI：`python core\ndf.py data\ndf\everything.ndfbin objects TWargameResourcesAccesser` → `#20 class=TWargameResourcesAccesser top=True`。
2. **想查“0/1/2 是什么”**：只读看 `TEnumResourceList #123124.Values`、`TEugBInteger #123121–#123123`、`TModernWarfareResourcesAccesser #19`、`TTeamCurrencyManagerModuleDescriptor #114248 → #114258`；本类只是对齐的一方，无 OREF。
3. **想改“指挥点有多少 / 收入多少 / 上限 / 胜负分”**：不在本类。本类没有任何金额/速率/阈值字段；本轮没有定位经典模式这些规则所在的 NDF 类。Army General 的初始政治点/士气阈值在 `TStrategicMapInitialisationParameters`（`InitialPoliticalPoints` / `MoralPointsToReach` 等），不是这里。
4. **想改本类的“资源编号”**：NDF 改不了——全库 0 条 `CommandPointResource` PROP，`NdfEditor.set_scalar(20,...)` 没有目标。正式改法不存在。仅隔离实验可用：
   - 调试器：进程内写 `[0x0204BC78]+0x1C`（WRA-T3，危险、不改磁盘）；
   - 或备份后用 `ndf_build` 重建：向 PROP 追加 class_id=8 的 `CommandPointResource`（新 prop_id），把 `#20` 从 8 B 写成 20 B（class + prop + type 0x03 + value + END），rebuild（WRA-T4；loader 是否绑定未知）。不要在正式档上试。
5. **不能做**：不要 `clone #20` 当第二实例；不要删 `#20` 后发布；不要给 class 8 手加未声明属性并声称是官方 schema；不要把 `TGameDesignAddOn_CommandPoints` 当本类字段。
6. **只读验证点**：类描述符 `0x0204C9F4`；工厂 `0xC11B30`；实例 `0x0204BC78`；`+0x1C`=0；属性注册 `0xC122D0`；21 个读取点（§3.5/§3.6）。全部是 build 131544 的 VA，换版本别照抄。

## 8. 坑

1. `schema_reference.json` 没有本类不是类不存在：它是 10 个 0 属性类之一；`class_schema_all` 明确 `objects:1, property_count:0, properties:{}`。不要因为搜不到就补字段。
2. `key_fields=[]` 是 0/0 的完整覆盖；不要把 EXE 的 `CommandPointResource` 塞进 `key_fields`（它不是 NDF 声明属性）。
3. **0 属性 ≠ 空壳**：运行时对象 0x20 B，有 vtable、TSingleton 子对象、`CommandPointResource(+0x1C=0)`、21 处业务读取。
4. `CommandPointResource` 是资源种类**编号/key**，不是余额/点数/收入；即使能改，也只是换资源桶。
5. 别把 `+0x1C` 当 NDF 偏移：NDF `#20` 只有 8 B；`+0x1C` 是 C++ 运行期对象字段。
6. 别混 `0x0204BC78`（实例指针）与 `0x0204C9F4`（类描述符指针，slot2 `0xC13B10` 返回）。对照 MWRA：`0x0204CBE8` / `0x0204DD28`。
7. 别和 `TModernWarfareResourcesAccesser #19`（class 7，2 个 UInt32，可编辑）混：本类 `#20` class 8，0 属性、默认 0；两者相邻、都 TSingleton、无 OREF。
8. `CommandPointResource` 与 `CurrencyType` / `TEnumResourceList.Values` 无 OREF，只是值/名/序对齐；改一个不会自动同步。
9. 26 个 `0x0204BC78` 立即数引用**全部是真实指令**（21 读 + 5 生命周期）；`0x11D4F38`/`0x11D9C02` 是 imm32，属于 `0x11D4F36`/`0x11D9C00` 的读取指令，别误当数据。
10. 地址是 build 131544 的 VA；NDF 的 class 8/#20/0 属性在 11 个历史层稳定，但 VA 不跨版本保证。
11. 不能 `NdfEditor.set_scalar`；表编辑器搜 `CommandPointResource` 全库 0 次。不要发布手加 PROP/对象属性。
12. 不要 clone `#20`（0 入/0 出、无 EXPR；`TSingleton` 由工厂构造并写 `0x0204BC78`）。
13. 不要因为 0 是工厂清零默认就认定“未设置=无效”：0 也是 `Resource_CommandPoints` 的合法下标；两解需 WRA-T1–T4 区分。
14. `0=CommandPoints` 是强推断；经典 UI 的 `deployment points` 与 `command points` 是否同一计数未证。
15. 字段名是 `CommandPointResource`（单数 Point）；NDF 无此字符串。`TGameDesignAddOn_CommandPoints` / `TModernWarfareCommandPointGenerationHelper` 是另一层的 RTTI 名，不是本类字段。
16. 本类不可从 `/unit` 点进去；只能按类/ID/调试器；全 VFS 唯一实例，没有第二个可做 NDF A/B 的对象。
17. 别把 `#114258` 的“没写 CurrencyType”说成显式 0：是 0 属性对象，按缺省 0 是未实测推断。
18. 可见写 `+0x1C` 只有工厂清 0；若动态观测到非 0，说明有间接写路径，语义需重做。

## 9. 测试规格（全部 `not_run`；由 lead 的统一测试通道执行）

### WRA-T1 — 运行时字段读取（P0）

只读调试：进经典 Wargame 遭遇战，断在 `0xBD10C1` / `0xBD10C6`，记录 `[0x0204BC78]` 与 `[eax+0x1C]`；主菜单再测一次。**判读**：指针非空且 +0x1C 恒 0 → 默认 0 为实际值；非 0 → 有隐藏写入；指针为 0 但执行到读 → 构造时序待查。

### WRA-T2 — key 解码值 vs HUD 部署点（P0）

在 T1 副本断 `0xB80580` / `0xB4AE00`，记录 key（应 0）和解码结果，和经典部署/增援 HUD 的 deployment points 余额对照；再切 Army General 重复。**判读**：等于 HUD 余额 → 资源 0 就是经典池；Army General 若也命中 → 该 accesser 不只经典模式。

### WRA-T3 — 运行时改字段（P1，危险，仅隔离进程）

在某局开始前把 `[0x0204BC78]+0x1C` 从 0 改成 1 或 2，不改磁盘；看部署点/收入/胜负是否切到 Political/Moral 资源桶或异常。**判读**：切换 → 字段是资源编号；崩溃/空白 → 本模式只有 0 号池；完全无变化 → 缓存或路径未命中。

### WRA-T4 — 追加 NDF 属性验证绑定（P1）

隔离副本：PROP 末尾追加 class_id=8 的 `CommandPointResource`（新 prop_id，UInt32）；`#20` 由 8 B 改写成 20 B 属性记录；rebuild；X=0 对照，再 X=7/1，断点读 `[0x0204BC78]+0x1C`。**判读**：字段=X → loader 按名绑定已注册属性；仍 0 → 不绑；加载失败 → 不能加。

### WRA-T5 — 删除 NDF `#20`（P1）

隔离副本：从 OBJE/TOPO 删 `#20`（或只移出 TOPO），启动经典战/主菜单；断 `0xC11B30`，看 TSingleton 是否仍构造、`[0x0204BC78]+0x1C` 是否可读。**判读**：仍构造 → `#20` 只是占位/可懒构造；加载失败 → loader 需要 top-level 实例。

### WRA-T6 — clone `#20`（P2）

`ndf_build.clone_object(20)` 产生第二个 top-level 空对象；看加载是否报错；若正常，重复 T1 看实例指针/字段是否仍 0。**判读**：行为不变 → clone 不参与单例；报错 → 要求唯一 top-level；指针指向 clone 也需加字段区分，不能只看行为。

### WRA-T7 — 术语与经典池（P1）

不改文件：查经典 HUD/本地化 `deployment points` 与 `command points` 的上下文，与 `Resource_CommandPoints` 对齐。**判读**：同词/同域 → 命名闭环；若是两个不同计数 → 本 accesser 只服务其中一种。

### WRA-T8 — 21 个断点地图（P1）

对 21 个读取点下断点，跑主菜单 / 部署 / 增援购买 / 飞机呼叫 / 生产 / HUD / 结算 / 回放 / Army General，记录命中序列与调用栈。**判读**：命中子集 = 实际消费者；全不命中 → 可能只在旧/死功能；可识别站点所在类/界面。

### WRA-T9 — 硬件写断点（P1）

工厂 `0xC11BBA` 后对 `[0x0204BC78]+0x1C` 下硬件写断点，跑经典遭遇战 + Army General。**判读**：无写入 → 字段整个进程恒 0；有写入 → 找到 NDF 之外动态设置点，语义重做。

## 10. 未知项 / open questions

1. **为什么 NDF 0 条 class 8 PROP，而 EXE 注册 `CommandPointResource`？** 是有意“只给运行期默认 0”，还是 schema 漏声明/历史遗留？11 个历史层全 0 属性（WRA-T4）。
2. **`[0x0204BC78]+0x1C` 真的恒 0 吗？** 静态只见工厂 `0xC11BBA` 写 0，无动态写断点；是否有间接指针写 +0x1C（WRA-T1/T9）？
3. **NDF `#20` 与 TSingleton 实例化的关系**：是看到 top-level class 8 才调 0xC11B30，还是类注册/首次访问懒构造？删 #20 会怎样（WRA-T5）？
4. **21 个读取点在正常运行中哪些命中？** 所属函数/类名/消费逻辑未逐个定名；字符串线索待 WRA-T8 验证。
5. **0 是否真是 `Resource_CommandPoints`？** 有字段名、同排 MWRA 1/2、资源词表、TEugBInteger、经典队 piggybank #114258（未写 CurrencyType）多重对齐；但无 OREF、未实机（WRA-T2/T3/T7）。
6. **经典 UI 的 deployment points 与 command points 是否同一资源？** Wikipedia 仅说 command zones 奖励 deployment points；本地化两者都有；未实测。
7. **经典队 piggybank `#114258` 的 CurrencyType 缺省是不是 0？** 改它会不会和访问器的 0 对应/冲突（PGB-01）？
8. **是否存在间接获取 `[0x0204BC78]` 的路径**（以参数/返回指针传递、getter 或 TSingleton 链）？本轮只全 .text 扫立即数，未找到 `mov eax,[0x0204BC78]; ret` 型 getter。
9. **`0xB7BBA0` 的精确语义**（4 个参数、add/sub 还是通知）、`0x1316740` 的表结构、`0xB4AE00` 解码值如何对应 UI 余额，均未完全反编译。
10. **`TGameDesignAddOn_CommandPoints` / `TModernWarfareCommandPointGenerationHelper`** 与本法有没有运行时读取关系？本类 0 字段/0 OREF，未发现直接联系；它们可能是保存规则的 runtime 对象。
11. **是否也被 Army General 使用？** 命名相对 ModernWarfare；21 个读取点分布在共享逻辑/HUD，未按模式实测。
12. **`0x5447E0` 注册的属性类型元数据**：是 UInt32/int32、默认由谁设置？未 dump 属性描述符；NDF 无字段可核对。
13. **为什么 object id 固定 20（11 层）**：是官方稳定加载顺序（class 7/8 位于早期 top-level 块）还是巧合？改动插入/删除会改变 id；本档所有偏移只对 131544 原版。
14. **0x20 B 对象中 +0x04..+0x1B 是否有其它未注册字段**：只确认 vptr、TSingleton 子对象、+0x1C；其余可能是基类/填充。
15. **运行时改值 / clone / 删除** 的加载器与玩法后果（WRA-T3–T6）全未测。

## 11. 证据 / 来源 / 复核

### 11.1 本轮只读复核（可直接复算）

- `data/ndf/everything.ndfbin`：1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；解压后 data 21,188,634 B；`CLAS[8]`；PROP class_id=8 行数 0；唯一 `#20` top=True offset 2873，8 B `08000000 abababab`；全量 OREF 0 入/0 出；EXPR oid 20 0 命中；T-34 闭包 295/107/420 不含。
- 全 VFS：`core.game_data.GameData()` 21 层、12,093 个 `.ndfbin`、0 失败、351,940 对象；只有 `everything.ndfbin` 有 1 个实例；全 VFS PROP 中 `CommandPointResource` 0 次。
- 11 个历史层：每层 2,664 个 ndfbin；只 `everything.ndfbin` 有 class 8，每层 1 个 `#20`、top=True、0 属性；本档 `version_scan` 表列各层对象数。
- EXE：`pefile` + `capstone`：RTTI 8274–8275；类名/属性名 VA 与 xref；类构建 0xC0E190→`0x0204C9F4`；工厂 0xC11B30→`0x0204BC78`/`[edi+0x1C]=0`；属性注册 0xC122D0→`+0x1C`；主 vtable 0x19BD43C / slot2 0xC13B10；`0x0204BC78` 26 个 imm32 全为指令（21 读 + 5 生命周期）。
- 21 读取的 helper 分组：`0xB80580` 6；`0xB7BBA0` 6；`0x1316740` 3；局部 6。所有 21 处均读 `+0x1C`。
- 语义旁证只读：`TEnumResourceList #123124.Values` 的 STRG 30273–30275；`TEugBInteger #123121`（props=[]，推断 0）、#123122=1、#123123=2；`TTeamCurrencyManagerModuleDescriptor #114248` → `PiggyBanks=[#114258]`（TPiggyBankDescriptor props=[]）；`#114271` → `[#114275=1, #114276=2]`；`TModernWarfareResourcesAccesser #19` P=1/M=2。
- 自写只读脚本（本轮在 %TEMP%，不入库）：everything 全量 OREF 递归（List/MapList/Map 的 key+value）→ 385,812 条；EXPR 树遍历 → 15,877 节点 / 15,874 个带 oid 的导出；VFS 全量 Ndf 解析；11 个 EDAT 层抽查 everything；T-34 BFS 295/107；EXE imm32 扫描 + 逐指令上下文（0x0204BC78 的 26 个）。

### 11.2 关键来源

- `docs/modules/DEEP_PLAN.md` §2、§3；`docs/modules/DEEP_QA.md`；`docs/modules/DEEP_ERRATA.md` E-001 / E-004（本类 0 属性，不适用）。
- `docs/NDF_DATA_GRAMMAR.md` §1.1–1.4；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4；`docs/UNIT_SCHEMA.md`（无本类行，L495 为 MWRA）；`docs/modules/05-identity-logic.md`（0 命中）。
- `data/reports/schema_reference.json`（365 键无本类）；`data/reports/schema_classes.json` 索引 364；`data/schema/unit_schema/class_schema_all.json`；`data/ndf/everything.ndfbin`；`data/orig/_ndfL_*.orig`；`data/orig/WarGame3.exe.orig`。
- 深档：`TModernWarfareResourcesAccesser.json/.md`（wargame_sibling）、`TEnumResourceList.json/.md`、`TEugBInteger.json/.md`、`TPiggyBankDescriptor.json/.md`、`TTeamCurrencyManagerModuleDescriptor.json/.md`、`TBaseClass.json/.md`、`TMissileCarriageConnoisseurHandler.json/.md`（0 属性 TSingleton 对照）。
- 旧资料：`archive/shelved/bigmek_data/schema/class_schema_all.json`（objects 1 / property_count 0）、`component_audit.json`（count 1、sample_ids [20]）、`zh_labels.json`（旧名同）；`archive/shelved/reverse_engineering/re_rtti.txt:8274–8275`、`re_xrefs.pkl`。
- 源码/工具：`core/ndf.py`、`core/game_data.py`、`core/edat.py`、`core/ndf_explore.py`、`core/ndf_build.py`、`core/ndf_edit.py`、`archive/shelved/tools_legacy/re_pe.py`、`re_xref.py`。
- 社区/仓库：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`、`archive/research/rd_mod-src/development/docs/*`、`archive/shelved/docs` 全 grep `TWargameResourcesAccesser` / `CommandPointResource` / `ResourcesAccesser` → 0 命中。web_search 2026-12-22 对精确类名/字段名、联合名、command points resource modding 等查询 → 无字段级社区资料；仅一般玩法/[修改器表](https://www.playground.ru/wargame_red_dragon/cheat/wargame_red_dragon_tablitsa_dlya_cheat_engine_21_02_23_recifense-823049)（Cheat Engine “Unlimited Resources”）、[Wikipedia: Wargame: Red Dragon](https://en.wikipedia.org/wiki/Wargame:_Red_Dragon)（command zones 奖励 deployment points）与 [Wargame EE 手册](https://cdn.akamai.steamstatic.com/steam/apps/58610/manuals/WARGAME-EE_MANUEL-ONLINE_DE.pdf)（Aufstellungspunkte）等一般背景，不能当字段证据。

### 11.3 覆盖与未做

**覆盖**：NDF 全量（class/PROP/对象/OREF/EXPR/TOPO/VFS/11 层/T-34/schema 三件套）；EXE（RTTI、字符串 xref、类注册、工厂、属性注册、vtable、26 个实例指针引用的逐条反汇编与分类）；语义（词表/整数锚点/经典队 piggybank/同排 MWRA 对齐）。**未做**：未启动游戏（tests 全 `not_run`）；未动态验证 0 值、21 个消费者命中、NDF #20→TSingleton 绑定；未给 21 个函数逐个定名；未验证添加 NDF 属性后的行为。
