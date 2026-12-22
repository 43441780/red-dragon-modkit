# TModernWarfareResourcesAccesser 深度档案 —— 现代战争资源访问器（资源编号单例）

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-22 · 作者 `deep-resourcesaccesser` · 状态 **needs_test** · 置信度 **推测**（数据面 + EXE 静态确定；资源编号的运行时语义未实机）
>
> 机器可读版：[`data/modules/deep/TModernWarfareResourcesAccesser.json`](../../../data/modules/deep/TModernWarfareResourcesAccesser.json)。
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 30,362 STRG / 16,219 TRAN / 15,874 EXPR 导出；解压后 data 21,188,634 B）。EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，imagebase `0x400000`）。**本轮只读；没有启动游戏，也没有改 NDF 或任何游戏文件。**

## 0. 一句话

**TModernWarfareResourcesAccesser 是一个极小的全局资源编号访问器（TSingleton）：全库唯一对象 #19（class 索引 7，top=True）只声明两个 UInt32 —— `PoliticalPointResource = 1`、`MoralPointResource = 2`。它不是数值池，而是把“政治点 / 士气点”映射到资源种类编号的 key：与 `TEnumResourceList #123124.Values = [Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints]`（0/1/2）及 `TEugBInteger #123121–#123123`（0 缺省/1/2）同值同序对齐。NDF 侧 0 入边/0 出边、0 条 EXPR 导出、不在 T-34 闭包；EXE 侧实例指针 `0x0204CBE8`，17 处读取点把 `+0x1C`/`+0x20` 的值当 key 传给资源查询 helper（0xB80580 / 0xB805B0），不是直接读余额。11 个历史 NDF 层始终为 1/2。**

```text
NDF:  n.classes[7]  TModernWarfareResourcesAccesser  (class_id 7)
      n.properties[43] PoliticalPointResource UInt32 class_id 7
      n.properties[44] MoralPointResource     UInt32 class_id 7
      n.objects[19] #19  top=True  data offset 2841 (0x0B19)  32 B  2/2 filled
          PoliticalPointResource = 1   (prop 43, type 0x03, value @2853 / 0xB25)
          MoralPointResource     = 2   (prop 44, type 0x03, value @2865 / 0xB31)
          0 ObjectReference in / 0 out; 0/15,874 EXPR paths; T-34 closure 295 objs / 107 classes — NOT in it

EXE:  RTTI TModernWarfareResourcesAccesser + TSingleton<...>::Meta (re_rtti L8682–8683)
      class string VA 0x19C5844  ← push @0xCAD2A3   factory callback 0xCAEE70 (0x24 B object)
      PoliticalPointResource VA 0x19C5864 ← push @0xCB161B → native +0x1C
      MoralPointResource     VA 0x19C587C ← push @0xCB1634 → native +0x20
      singleton instance pointer 0x0204CBE8 (written by 0xCAEE70; +0x1C/+0x20 zeroed there)
      22 .text references = 5 lifecycle + 17 reads:
          13 × [inst+0x1C] (Political)   4 × [inst+0x20] (Moral)
          e.g. 0xC3C8D9: push [eax+0x1C] → 0xB80580 → 0xB4AE00
               0xC0D089: push [eax+0x20] → 0xB805B0 → 0xB4AE00
          helper = hash-map lookup keyed by the integer (resource id), not a point amount
```

---

## 1. 数据事实速览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TModernWarfareResourcesAccesser`（现代战争资源访问器） | [schema_reference.json](../../../data/reports/schema_reference.json) L609–639；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L495 |
| class 索引 / class_id | **7** / `n.classes[7]` | core/ndf.py 只读重算 |
| 声明属性 | **2**：`PoliticalPointResource`（prop **43**）、`MoralPointResource`（prop **44**） | PROP 段；schema 按字母排序显示为 Moral、Political，物理顺序相反 |
| 类型 | **UInt32**（NDF value type `0x03`，4 B 小端） | schema_reference；实例直读 |
| 实例 | **1**：`#19`，top=True | `n.objects[19]`（`core\ndf_explore.py object 19`） |
| 填充 | **2/2**（两属性 used=1/total=1/fill=1.0，samples ['2'] / ['1']） | schema_reference L609–639 |
| 值 | `PoliticalPointResource = 1`、`MoralPointResource = 2` | 直读 |
| 对象位置/大小 | 解压 data 偏移 **2841**（0x0B19），**32 B**；取值 @2853（0xB25）/ @2865（0xB31） | core/ndf.py |
| 名字字段 | **无** `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId` / `ControllerName` | #19.props 仅 43/44 |
| top-level | **True**（30,258 个 top 对象之一） | TOPO |
| EXPR 导出 | **0 条**（15,874 条唯一路径，无一条 oid=19） | 自写 EXPR 遍历 |
| ObjectReference | **出 0 / 入 0**（126,019 对象，385,812 个槽位递归扫描） | 自写全量扫描 |
| 全 VFS | 12,093 个 .ndfbin 全解析：只有 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类（1 实例）以及两字段名 | 自写扫描，0 错误 |
| 历史值 | 11 个 `_ndfL_*.orig` 历史层全部同 class 索引 7、同 #19、top、同值 1/2 | §2.4 |
| T-34 | **不在** Unit_T34_85M #19914 闭包（295 对象 / 107 类，不含 #19） | 重算 BFS |
| 原生实例 | 0x0204CBE8（TSingleton，工厂 0xCAEE70，0x24 B） | §4 |
| 兄弟类 | `TWargameResourcesAccesser` class 8 / 对象 #20（NDF 0 属性；EXE 有 CommandPointResource +0x1C） | §4.6 |

旧工具的资料：`archive/shelved/bigmek_data/schema/component_audit.json` 记录 `count=1`、`sample_ids=[19]`、`prop_count=2`、`documented_props=0`、`missing_props=['PoliticalPointResource','MoralPointResource']`、`zh_class='现代战争'`；`class_schema_all.json:7936` 记 `objects=1, property_count=2, types UInt32, occurrences 1`；`zh_labels.json:1668` 旧显示名就是 `现代战争`（截断式标签，不是语义）。旧资料没有任何字段说明。

---

## 2. 唯一实例与字段

### 2.1 字段全表（全部声明属性，2/2）

| prop_id | 属性 | NDF 类型 | native 偏移 | 值 | 值在 data 中偏移 | 语义（本档读法） |
|---:|---|---|---|---:|---:|---|
| **43** | `PoliticalPointResource` | UInt32 | `+0x1C` | **1** | 2853（0xB25） | 政治点对应的资源编号（强推断 = Resource_PoliticPoints） |
| **44** | `MoralPointResource` | UInt32 | `+0x20` | **2** | 2865（0xB31） | 士气点对应的资源编号（强推断 = Resource_MoralPoints）；拼写是 **Moral**，不是 Morale |

- 本类**只声明这两个属性**，唯一实例也只有这两个 prop（2/2）。没有容器、没有 ObjectReference、没有名字/文本字段。
- `schema_reference`：两属性 `meaning_source='auto-full'`、`unknown_tokens=[]`：Political = 「政治点资源（直译）」、Moral = 「士气点资源（直译）」。自动直译本身不构成独立证据；语义增强来自 §2.5 的资源枚举对齐与 §4 的 EXE 消费方式。
- **顺序陷阱**：`schema_reference` 按属性名字母序把 `MoralPointResource` 排在 `PoliticalPointResource` 前；NDF 物理顺序是 Political (prop 43) 在前、Moral (prop 44) 在后。写回/回读按 **prop_id** 或按名字，不要按显示顺序。

### 2.2 唯一实例的原始记录

```text
OBJE data offset 2841 (0x0B19), 32 bytes:
07 00 00 00 | 2b 00 00 00 | 03 00 00 00 | 01 00 00 00 |
2c 00 00 00 | 03 00 00 00 | 02 00 00 00 | ab ab ab ab
 class_id 7    prop_id 43     type 0x03       value 1
                               (UInt32)         PoliticalPointResource
 class_id 7    prop_id 44     type 0x03       value 2
                               (UInt32)         MoralPointResource
                                                                 END 0xABABABAB
```

- 解压 data 偏移：对象 2841（0x0B19）、prop 43 的 prop_id 2845、type 2849、value 2853（0xB25）；prop 44 的 prop_id 2857、type 2861、value 2865（0xB31）；END 2869。记录 2841..2873。
- `NdfEditor`（`core/ndf_edit.py`，内部 `ndf_container.Container` 解压后）的 body 偏移比 data 偏移少 40 B（header_size=40）：对象 **2801**、value **2813 / 2825**。文件本身只有 1,578,004 B（zlib 容器），不要拿外部文件偏移直接 patch。

### 2.3 类型 / 偏移核对

- `PoliticalPointResource` → prop 43 → native `+0x1C`；`MoralPointResource` → prop 44 → native `+0x20`。来源是 EXE 的属性注册（§4.3），与 NDF 的 prop 顺序一致。
- 工厂 0xCAEE70 在 NDF 填值之前把 `[edi+0x1C]`、`[edi+0x20]` 都清 0：**未写/缺失字段的运行期默认值是 0**（不是 1/2）。当前 NDF 两字段都写了值。

### 2.4 历史 NDF 层：11/11 完全同值

`data/orig/_ndfL_*.orig`（EDAT 中 `pc\ndf\patchable\gfx\everything.ndfbin`）全扫 11 层：

| 层 | everything 解压字节 | 对象数 | class 索引 | 本类对象 | top | Political | Moral | 指向 #19 的 EXPR |
|---|---:|---:|---:|---|---|---:|---:|---:|
| 48574 | 1,440,416 | 115,093 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 49125 | 1,440,416 | 115,093 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 49964 | 1,440,416 | 115,093 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 58710 | 1,505,652 | 120,313 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 59095 | 1,505,792 | 120,514 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 59638 | 1,505,922 | 120,516 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 68335 | 1,505,922 | 120,516 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 72352 | 1,505,922 | 120,516 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 116084 | 1,505,922 | 120,516 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 130278 | 1,578,004 | 126,019 | 7 | #19 ×1 | True | 1 | 2 | 0 |
| 131544 | 1,578,004 | 126,019 | 7 | #19 ×1 | True | 1 | 2 | 0 |

- EXPR 导出总数从 14,756（48574）到 15,874（131544），但**每层都是 0 条指向 #19**；对象从 115,093 增到 126,019，本类始终 1 实例、值始终 1/2。
- 这 11 层历史链中本类完全没有变化。没有源 `.ndf` 文件在 VFS（只有编译产物 ndfbin），所以看不到声明处注释。

### 2.5 与资源枚举的同值对齐（强推断，不是引用）

| 枚举下标 | 资源名（TEnumResourceList.Values） | 本类字段 | 旁证 |
|---:|---|---|---|
| **0** | `Resource_CommandPoints` | **本类没有** | `TEugBInteger #123121` 是此名的 EXPR 导出但 props=[]（强推断 Value=0）；EXE 的 `TWargameResourcesAccesser` 注册 `CommandPointResource`（+0x1C）；TPiggyBank #114258 不写 CurrencyType |
| **1** | `Resource_PoliticPoints` | `PoliticalPointResource = 1` | `TEugBInteger #123122.Value=1`，EXPR `Resource_PoliticPoints`；`TPiggyBank #114275.CurrencyType=1`（战略队）；`.dic` 有 `Political points` |
| **2** | `Resource_MoralPoints` | `MoralPointResource = 2` | `TEugBInteger #123123.Value=2`，EXPR `Resource_MoralPoints`；`TPiggyBank #114276.CurrencyType=2`（战略队）；`.dic` 有 `Morale Points` |

- `TEnumResourceList #123124`（class 368，top=True，1 实例，0 入边）的 Values = `[Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints]`（STRG 30273/30274/30275）；详见 `TEnumResourceList.md` §2–§3。
- `TEugBInteger #123121`（空对象、强推断 0）/ `#123122=1` / `#123123=2` 分别导出上面三个名字；详见 `TEugBInteger.md` §2.1–2.2。
- 三者与 #19 之间 **没有一条 ObjectReference**；以上只是同值、同序、同域的对齐 + 字段名 + EXE 运行时把字段当 key 用（§4.5）。1-based 的其它解释未能排除；判别实验 MWRA-T1/T2/T3。
- 字段名与枚举名的拼写差：`PoliticalPointResource` ↔ `Resource_PoliticPoints`、`MoralPointResource` ↔ `Resource_MoralPoints`、UI 的 `Political points` / `Morale Points`。不要把拼写差异当作别的对象。

---

## 3. 引用关系、登记与可达性

### 3.1 0 入 0 出（全库递归扫）

对 `data/ndf/everything.ndfbin` 的 **126,019 个对象**的每个属性递归遍历 ObjectReference（含 `List` / `MapList` / `Map` 的 key 与 value），共 **385,812 个槽位**：

- 指向 `#19` 的边：**0 条**。
- `#19` 自己的出边：**0 条**（两属性都是 UInt32）。
- 没有任何 `TModuleSelector`、`TUniteDescriptor`、`TUniteAuSolDescriptor`、公司或容器指向它。

### 3.2 top=True，但**没有 EXPR 名**（真正的登记方式不同）

| 登记方式 | 事实 |
|---|---|
| TOPO | `#19 ∈ n.top_objects`（30,258 个 top 之一） |
| EXPR 树 | 全树 15,874 条唯一路径 / 15,874 个不同 oid，0 碰撞；**没有一条指向 #19**。这是本类与许多同排 top-level 常量（如 #18 EvaluationMenaceConstantes）最大的登记差异 |
| RTTI | `.?AVTModernWarfareResourcesAccesser@IA@Eugen@@` @ 0x1EEC5AC（re_rtti L8682）；`.?AV?$TSingleton@VTModernWarfareResourcesAccesser@IA@Eugen@@$0A@@Meta@Eugen@@` @ 0x1EEC5E8（L8683）→ C++ 的 **TSingleton** 类 |
| 名字字段 | **无**。只能按 class 枚举 / id #19 定位；不能靠 `_ShortDatabaseName` 等 |
| EXE 类注册 | 0xCAD2A3 的 class name push → 工厂 0xCAEE70；0xCB161B/0xCB1634 的属性注册（§4） |
| 运行时实例 | 0x0204CBE8（TSingleton 实例指针） |

**能确认的**是 RTTI 的 TSingleton 元数据、类注册、工厂和实例指针；**未定位的**是“NDF 对象 #19 的两个值被谁写入运行期实例、何时发生”的指令级证据。逻辑上最可能是通用 NDF loader 通过 +0x1C/+0x20 的属性绑定来填（见 §8 问题）；本轮只做静态，不启动游戏。

### 3.3 全 VFS 唯一

- 12,093 个 `.ndfbin` 全部用 `core/game_data.GameData` 读出并 `core/ndf.Ndf` 解析（0 错误）：只有 `pc\ndf\patchable\gfx\everything.ndfbin` 的 class 列表含 `TModernWarfareResourcesAccesser`（1 实例）与 `TWargameResourcesAccesser`（1 实例）；`PoliticalPointResource` / `MoralPointResource` 两个 PROP 名也只在它这里出现；`CommandPointResource` 在 12,093 个文件的 NDF PROP 中 0 次。
- 没有第二份可做 A/B 的 NDF 实例；没有 `.ndf` 源文件在 VFS。
- 类名/字段名的跨文件复用仅出现在 EXE 的字符串与 RTTI，不是 NDF 数据。

### 3.4 与 T-34 的关系

- `Unit_T34_85M #19914` 的 ObjectReference 闭包重算 = **295 个对象 / 107 个类 / 420 条出边**，不含 `#19`；且 #19 全库 0 入边。
- 它不在任何单位 / 模块 / 选择器 / 公司链上，`/unit` 从 T-34 逐层点不到；表编辑器按类 `TModernWarfareResourcesAccesser` 或按 id 打开。
- **但**它是全局单例资源编号表：任何走 Army General 资源读取的路径（含 T-34 所在战役的阵营/玩家）都可能读它，只是不通过 NDF 引用边。不要写成「与 T-34 无关」。

### 3.5 容易混淆的对象（都不是本类）

| 对象 | 是什么 | 与本类关系 |
|---|---|---|
| `TWargameResourcesAccesser` class 8 / #20 | 经典 Wargame 侧的资源访问器：NDF 0 属性空对象（8 B，top=True），EXE 注册 CommandPointResource +0x1C（0xC122DB），工厂 0xC11B30 建 0x20 B、实例 0x0204BC78、默认 +0x1C=0 | 同排的兄弟单例，无 OREF；**不能互相替代** |
| `TEnumResourceList` #123124 (class 368) | 3 个 TableString 的资源名字词表，0 入/0 出，EXPR `$/GFX/Everything/ResourceList_Enum` | 只同值同序对齐，无 OREF |
| `TEugBInteger` #123121/#123122/#123123 | 资源名常量的导出（空/1/2），EXPR `Resource_*` | 只同值对齐，无 OREF |
| `TPiggyBankDescriptor` #114275/#114276 | 战略队货币池的 CurrencyType=1/2 | 只同值对齐，无 OREF |
| `TModernWarfareSupplyDescriptor` #21/#22 | 紧邻 #19/#20 的顶层常量（补给），EXE 有 9/7 字段 | 相邻，无关系 |
| `TEvaluationMenaceConstantesDescriptor` #18 | 前一个顶层常量（威胁圈半径 26000） | 相邻，无关系 |
| `TResourceTexture` / `TResourceMultiMaterialMesh` / `TWargameIALogicAccesser` 等 | 只是名字含 Resource/Accesser | 无关 |

---

## 4. EXE 静态证据（只读反汇编）

### 4.1 RTTI / 字符串 / xref

- `re_rtti.txt` L8682：`.?AVTModernWarfareResourcesAccesser@IA@Eugen@@`（RTTI name VA 0x1EEC5AC）；L8683：`.?AV?$TSingleton@VTModernWarfareResourcesAccesser@IA@Eugen@@$0A@@Meta@Eugen@@`（VA 0x1EEC5E8）。**它是 TSingleton 类**。
- 类名串 VA **0x19C5844**（file 0x15C4C44）被 `push` 于 **0xCAD2A3**。
- `PoliticalPointResource` VA **0x19C5864**（file 0x15C4C64）被 push 于 **0xCB161B**；`MoralPointResource` VA **0x19C587C**（file 0x15C4C7C）被 push 于 **0xCB1634**。三个字符串在 .rdata 都只出现一次且紧邻。

### 4.2 类注册 / 工厂 / 默认值

- 类注册块（0xCAD253–0xCAD2E2 附近）：`cmp [0x2011CD4],0; je ...; call 0x557E30; mov eax,[0x0204DD28]; test eax,eax; jne` → 若空则 `push 0; push 0x24; push 0x19C5844; push 0xCAEE70; push [0x2011CD4]; call 0x54F140`，结果存 `[0x0204DD28]`。0x24 是对象尺寸字节。
- 工厂回调 **0xCAEE70**：`mov ecx,[0x0204DD28]; push 0x24; call 0x556F90` 分配对象；安装 vtable（主 0x19C5814，副 0x19C5840 等）；`mov [0x0204CBE8],edi` **写实例指针**；结尾 `mov dword ptr [edi+0x1C],0`、`mov dword ptr [edi+0x20],0`。
- 主 vtable 0x19C5814（10 项）：`0xCA9FD0`（删除析构）、`0x5690B0`、`0xCB4DD0`、`0x557690`、`0x55AB50`、`0x55AC80`、`0x530B30`、`0x55D190`、`0x55D5D0`、`0x563B90`。slot 2 的 0xCB4DD0 = `mov eax,[0x0204DD28]; ret`（返回类元数据指针，**不是** 0x0204CBE8 实例）。

### 4.3 属性注册（native 偏移）

0xCB1610 起的属性注册函数：

```text
0xCB1610  push esi
0xCB1611  mov esi,[0x0204DD28]             ; 类元数据对象
0xCB1617  push 0x1C; push 0; push 0x19C5864 ; "PoliticalPointResource"
           call 0x5447E0 → push eax → call 0x5658A0
0xCB1630  push 0x20; push 0; push 0x19C587C ; "MoralPointResource"
           call 0x5447E0 → push eax → call 0x5658A0
```

即：`PoliticalPointResource → +0x1C`，`MoralPointResource → +0x20`。与 NDF 对象里 prop 43/44 的顺序及 §2.1 的 offset 一致。

### 4.4 实例指针 0x0204CBE8 与 17 处读取点

全 `.text` 对 `0x0204CBE8` 的立即数引用 **22 处**（文件其它段无）；分类：

| 类 | 数量 | 地址 |
|---|---:|---|
| 读 `+0x1C`（Political） | **13** | `0xC3C8DA, 0xC3DD27, 0xD0017D, 0xD0A140, 0xD515ED, 0xD79311, 0xD80055, 0xD80201, 0x12FB5DC, 0x12FC4F4, 0x12FE7AD, 0x1359D4E, 0x135B576` |
| 读 `+0x20`（Moral） | **4** | `0xC0D08A, 0xC1028B, 0xD79201, 0xD828D3` |
| 构造 / 析构 / 清理 | **5** | `0xCA9B5C, 0xCA9B7D, 0xCAA003, 0xCAA024, 0xCAEEE0` |

读取形态包括 `mov eax,[0x0204CBE8]; mov eax,[eax+0x1C]`、`mov ecx,[0x0204CBE8]; mov ebx,[ecx+0x1C]`、`push dword ptr [eax+0x20]` 等（全部以 0x0204CBE8 为基址紧接着取字段）。这不是“读一次挂个空壳”，是真正有 17 个消费点。

### 4.5 字段被当 key 使用（不是金额）

- **Political**：0xC3C8D9 → `mov eax,[0x0204CBE8]; mov ecx,esi; mov eax,[eax+0x1C]; push eax; ... call 0xB80580; mov ecx,eax; call 0xB4AE00`；返回值再参与比较/后续。0x1359D4E 类似，读 +0x1C push 后 call 0x1316740。
- **Moral**：0xC0D089 → `mov eax,[0x0204CBE8]; push dword ptr [eax+0x20]; call 0xB805B0; mov ecx,eax; call 0xB4AE00`；0xC1028A 同型并把结果转 float；0xD79200 读 +0x20。
- **helper 形状**：`0xB805B0` 对 ecx+0x14 处的哈希结构做 `test [ecx+0x14],0x7ffffff`，把 `[esp+0xc]` 的 int 参数经 `xor 0xdeadbeef`、移位、`imul 0x81` 散列后查表，返回 `[found+4]`（找不到返回 0）；`0xB80580` 是另一形态的查表；`0x1316740` 又是另一种资源查询 helper（在 ecx+0x24.. 的 8 B 项表中按 int key 找条目），也被 0x12FB5DC / 0x12FE7AD / 0x1359D4E 等读取点调用；`0xB4AE00` 对返回的 int 做解码（按 +0xC 的分支）。
- **结论**：字段值被 `push` 为 lookup 的 **key**（1/2 这种小整数正好是资源种类编号），不是直接作为点数/金额相加。这给“资源编号/资源种类 key”的解释以直接静态依据。

### 4.6 兄弟 TWargameResourcesAccesser（class 8 / #20）

| 项 | 值 |
|---|---|
| NDF | class 8，n.properties 无 class_id 8 行（**0 声明属性**）；对象 **#20**，top=True，8 B：`08000000 abababab`（仅 class_id + END）；0 入/0 出；0 EXPR；无 ClassNameForDebug 等 |
| RTTI | `TWargameResourcesAccesser` + `TSingleton<TWargameResourcesAccesser>::Meta`（re_rtti L8274–8275） |
| 类注册 | 0xC0E1F3 `push 0x19BD46C`（TWargameResourcesAccesser）→ 工厂 0xC11B30；类元数据指针 0x0204C9F4（注意不是本类 0x0204DD28） |
| 工厂 | 0xC11B30：分配 0x20 B；vtable 0x19BD43C 等；**实例指针 0x0204BC78**；`mov dword ptr [edi+0x1C],0` |
| 属性 | 0xC122DB `push 0x19BD488`（"CommandPointResource"）→ 注册 offset **0x1C**；NDF PROP 里没有它（所以不可从 NDF/表编辑器改） |

这是 **0=CommandPoints 的旁证**，也是为什么不要把 `CommandPointResource` 加到 class 7（本类 NDF 只声明 43/44）。经典访问器的 NDF 属性缺失与运行时 +0x1C 默认 0 是开放问题（§8）。

---

## 5. 怎么用 / 怎么改

### 5.1 定位

- 不是模块：无 `ControllerName`，挂不进单位/公司 `Modules`；不在 T-34 闭包。
- 表编辑器：按类 `TModernWarfareResourcesAccesser`（class 7，1 行），或按 id `#19`；没有短名。
- Python：`python core\ndf_explore.py object 19` 输出：
  ```text
  TModernWarfareResourcesAccesser #19  (2 properties set)
      PoliticalPointResource                     UInt32         1
      MoralPointResource                         UInt32         2
  ```
  或 `python core\ndf.py data\ndf\everything.ndfbin objects TModernWarfareResourcesAccesser`。
- 不显示在 `/unit` 的单位页（连不到）；只能走表编辑器/对象 id。

### 5.2 改两个 UInt32（同长度原地改）

1. **备份整个 everything.ndfbin**（独立一次性副本；不要改正式档/正式层）。改之前先用 `core/ndf.py` 回读确认目标 class 7、prop 43/44、type 0x03。
2. 用 `core/ndf_edit.py` 的 `NdfEditor`：`ed = NdfEditor(raw)` → `ed.doc.objects[19]` → `ed.set_scalar(obj19, 'PoliticalPointResource', x)` / `ed.set_scalar(obj19, 'MoralPointResource', y)`。它支持 `T_UINT32`，会按 value.off 定位（data 2853/2865，body 2813/2825）；`to_bytes()` 写回的是**压缩容器**（NdfEditor 已处理 ndf_container 解压/压缩）。
3. 回读确认：仍 class_id 7、32 B 记录、prop 43/44 的 type 0x03、新值；不要改 record 长度、不要动 TOPO 顺序（本来就是 top）。
4. 进游戏前先看 §7 的实验规格；建议只做一次只改一个变量的隔离副本。

直接在解压 data 上按小端写 offset 2853 / 2865 也可以（4 B），但别用 NdfEditor 的 body 偏移算到外部文件上（两者差 40 B header + 压缩）。

### 5.3 改什么、不改什么

- **改**：这两个值代表“代码拿哪个资源编号”；可做 1↔2 对调、1→0、3/0xFFFFFFFF 等探测（见 §7），但都只是实验规格，未执行。
- **不改这里**：政治点余额/初始值、士气值/阈值、上限、收入、UI 文本、资源名字。Army General 初始政治点/士气阈值在战役场景的 `TStrategicMapInitialisationParameters`（`InitialPoliticalPoints`、`MoralPointsToReach` 等；见 TPiggyBankDescriptor.md 的引用链）；资源/货币池在 `TPiggyBankDescriptor` + 队伍货币管理器，不在本类。
- **不要**给 class 7 增加 `CommandPointResource`（NDF schema 没有；0=CommandPoints 的逻辑属于 TEnumResourceList/TWargame 兄弟类，且未实测）。不要改 `TEnumResourceList`/`TEugBInteger` 指望同步。
- **不要** clone #19 当第二实例：无 OREF、无 EXPR；clone_object 只会再生成一个 top 对象，C++ TSingleton 仍只有 0x0204CBE8 一个实例，多出的对象能否被采用未证（MWRA-T6）。
- 注意这是**全局单例**：一次改动对所有读 0x0204CBE8 的调用者生效（所有 Army General 战役/队伍；按单例结构强推断，未测）；没有 per-unit 覆盖。

### 5.4 失败/验证清单

- 改完加载不进：确认没有写错类型（不是 float）、没有改对象长度/TOC、拷贝的是正确层的 raw ndfbin（压缩容器），并用 `ndf.Ndf`/`NdfEditor` 重新加载对比 `objects[19]`。
- 行为没变化：可能是该战役/UI 路径没有读这个字段（先跑 MWRA-T8 确认读取点），或改的是 overlay 而非文件，或 #19 不是被采用的实例（MWRA-T6）。
- 出现了资源对调/报错/空值：说明字段是 key；记录并回滚。

---

## 6. 坑（pitfalls）

1. **字段是资源编号 key，不是点数/余额**：改它不会改变“我现在有几点”，只会让政治点角色去读编号 1/2 的资源；要改战役数值去 `TStrategicMapInitialisationParameters` 等。
2. **拼写**：`MoralPointResource`（Moral，不是 Morale）；枚举名字是 `Resource_MoralPoints`；UI 是 `Morale Points`。按名字写错会 KeyError。
3. **顺序**：schema_reference 把 Moral 排在 Political 前（字母序），NDF 物理是 Political(43) 在前、Moral(44) 在后。按 prop_id/名字，不按显示顺序。
4. **0 入边 / 0 EXPR**：不是可挂模块；`/unit`、`nest_graph`、引用树都到不了；也不能按 EXPR 名字找（它没有 EXPR 名）。只能按类/id。
5. **TSingleton 全局**：不是 per-unit/per-faction；改一次全局生效（强推断）。没有 OREF 可隔离；要测试必须备份并复制整个 everything。
6. **别 clone**：无 OREF/EXPR；C++ 单例只有一份；clone 可能变成无关的 top 对象或导致多实例歧义；更可能不生效。
7. **别加 CommandPointResource**：NDF schema 的 class 7 只有 43/44；EXE 里 CommandPointResource 的注册是 **class 8 TWargameResourcesAccesser**（0xC122DB，+0x1C），不是本类。`TWargameResourcesAccesser #20` 在 NDF 是 0 属性空对象（8 B）；也不要试图在表编辑器给它加字段。
8. **0x0204DD28 与 0x0204CBE8 别混**：前者是类元数据/描述符（0xCB4DD0 getter 返回它），后者是单例实例指针（工厂写、17 处业务读）。类注册/属性注册用前者。
9. **default = 0**：工厂 0xCAEE70 先把 +0x1C 与 +0x20 清 0。缺属性/删属性的运行时行为可能落到 0（按枚举 = CommandPoints），但未测（MWRA-T4）。不要用“缺属性”当作“没写=1/2”。
10. **偏移混用**：NDF data 偏移（2853/2865）比 NdfEditor body 偏移（2813/2825）大 40 B；外部文件又是 zlib 压缩容器（1,578,004 B → 解压 21,188,634 B）。不要直接按文件字节偏移 patch。
11. **0/1/2 是全局枚举推论，未实测**：有 1 处特例（TEnumResourceList 本身 0 入边），也可能 1-based/另一套编号。写入 0/3/0xFFFFFFFF 的后果未知（MWRA-T2/T3）。
12. **TEnumResourceList / TEugBInteger / TPiggyBankDescriptor 不是本类的字段或引用**：只是同值旁证；改它们不会自动改本类（反之亦然）。
13. **TWargameResourcesAccesser（#20）不是本类**：同排 class 8、0 属性；有 CommandPointResource 的 C++ 字段但 NDF 未序列化。把 #20 的 CommandPointResource 当作本类可编辑字段是常见误解。
14. **11 个历史层都是 1/2**：如果改了没看到效果，先确认不是改到了旧层/overlay；`data/orig` 的 `_ndfL_*` 只用于只读历史复核，不要拿来当工作层。
15. **schema 自动直译不是证据**：`auto-full` 只是字面直译「政治点资源 / 士气点资源」；真正的语义增强来自资源枚举对齐与 EXE 消费方式，且都没有实机。
16. **top=True 不等于被这个版本使用**：它有 17 个 EXE 读取点说明会被某些路径读，但哪条 UI/结算路径、是否对每个 Army General 战役生效仍未实测。
17. **不要把 `TModernWarfareResourcesAccesser` 与 `TResourceTexture` / `TResourceMultiMaterialMesh` / `TResourceAnimationMapHolder` / `TUIResourceTexture` / `TWargameIALogicAccesser` 等混**：仅名字相似或都含 Resource/Accesser。

---

## 7. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| ID | 状态 | 目的 / 做法 | 判读 |
|---|---|---|---|
| **MWRA-T1-swap-political-moral** | not_run | 独立副本只对调 #19：Political 1↔2、Moral 2↔1（NdfEditor.set_scalar；记录仍 32 B）。进 Army General（2nd Korean War / Busan Pocket 等），记录政治/士气 HUD、买战斗群/Refit、士气阈值显示；与未改 A/B。 | 两资源栏目/功能对调 → 字段是资源 key，1=政治、2=士气得到实证；一栏异常 → key 语义成立但约束更强；全无变化 → 本版本这条路径不使用或需排查。 |
| **MWRA-T2-political-to-zero** | not_run | 独立副本只把 Political 1→0（Moral=2）；另做 Moral 2→0。进 Army General，看政治点 HUD 是否变成指挥/部署点或异常，观察买兵/结算。 | 政治点走 0 号（CommandPoints）→ 支持 0/1/2 枚举；栏消失/报错 → 0 不被接受；全无变化 → 不由该字段直接决定 UI。 |
| **MWRA-T3-invalid-index-3** | not_run | 副本 A：Political→3；B：Moral→0xFFFFFFFF；C：两字段同值（都 2）。分别看加载、HUD、操作、崩溃/断言。 | 被忽略/安全回落 → 对未知 key 容错；崩溃/断言 → key 必须合法；同值导致资源串流 → 两角色共享 key 冲突。 |
| **MWRA-T4-missing-property-default-zero** | not_run | 独立副本把 #19 的 prop 43 删除（32 B→20 B：class + prop44 UInt32=2 + END），手写记录 + core/ndf_build.rebuild 重排 CHNK/TOC（NdfEditor.set_scalar 不能删属性）。进游戏看政治点的行为是否等于 0 号资源/异常。 | 变成 0 号或异常 → 工厂默认 0 生效；加载失败 → 缺属性不等价于显式 0；可作为 loader 语义证据。 |
| **MWRA-T5-global-scope-two-sides** | not_run | 按 T1 改，但开 2 人热座 / 两阵营、两个不同 Army General 战役；看双方/所有战役是否同时变；再恢复对照。 | 全部同时变 → 全局单例；只一方/一战役变 → 有每队/每局拷贝（与 TSingleton 推断冲突，要重查）。 |
| **MWRA-T6-clone-binding** | not_run | 保持 #19 不变；clone_object(#19) 得 X（新 top，无 EXPR），只把 X 改成异常值 0x101/0x102；启动看行为/日志。对照只改 #19 的 T1。 | 行为跟 X → 引擎按后一个/某个规则选实例；仍跟 #19 → clone 无用；加载失败 → 必须唯一实例。 |
| **MWRA-T7-wargame-sibling-commandpoint** | not_run | 只读调试/隔离：看经典模式下 [0x0204BC78]+0x1C 是否 0；或手写 class 8 的 NDF 属性（需 PROP 声明/重建）观察 CommandPoint 是否变。 | 运行时为 0 → 默认 0=CommandPoint 推断；手写可生效 → class 8 NDF schema 缺一条；无效 → 不要走这条路。 |
| **MWRA-T8-reader-path-cross-check** | not_run | 只读调试器断点 0xC3C8D9（+0x1C→0xB80580）、0xC0D089（+0x20→0xB805B0），在政治点买入/士气结算时看实际命中及 0xB4AE00 的返回值与 HUD 是否一致；记录 ecx 的容器类型。 | 命中并 push 1/2 → 静态消费链被动态证实；只部分命中 → 真正用字段的子系统范围缩小；完全不命中 → 可能只在加载/编辑器路径用。 |

> 所有 test 均**未执行**（not_run），没有启动游戏、没有改 NDF。改法均需**独立副本**；正式档不动。

---

## 8. 未知项（open questions）

1. **1/2 是否真等于 Resource_PoliticPoints / Resource_MoralPoints**（以及 0=CommandPoints）？目前是同值同序对齐 + 字段名 + EXE 把字段当 key；无 OREF；未实测。
2. **0x0204CBE8 的实例何时由 NDF #19 填充**？工厂能看、字段绑定能看、17 处读取能看，但“把 NDF 的 1/2 写进 +0x1C/+0x20”的指令路径未定位（推测是通用 loader + 属性偏移绑定）。
3. **为什么没有 EXPR 名**（15,874 条中没有它），而同排 top-level 常量有？是 TSingleton 不需要名字，还是另有登记？#19 为 top=True 但没有导出。
4. **TWargameResourcesAccesser 在 NDF 是 0 属性**（#20 只有 8 B），但 EXE 注册了 CommandPointResource +0x1C 并把实例 +0x1C 清 0。是“省略=0”还是遗留？为什么 PROP 没有 class 8 行？运行时 [0x0204BC78]+0x1C 是否为 0？能否给 class 8 加 NDF 属性？
5. **为什么有两个 resource accesser**（TModernWarfare 与 TWargame），分别对应 Army General 与经典 Wargame 吗？是否按模式二选一？会不会同时存在？
6. **TModernWarfareResourcesAccesser 没有 CommandPointResource**：Army General 的 command points 是不存在，还是由 per-battlegroup/战斗层管理？若 0=CommandPoints，为何本类只列 1/2？
7. **17 个读取点各自属于哪些功能**（购买/Refit/结算/AI）？本轮没有逐函数命名，只用静态指令和 helper；MWRA-T8 可补动态证据。
8. **资源查询 helper（0xB80580 / 0xB805B0）的 ecx 容器是什么类**，存的是余额/上限/配置？越界 key 返回 0 还是崩溃？字段偏移是否永远 +0x1C/+0x20？
9. **默认值 0 的等效性**：工厂清 0；若缺属性/不写属性会不会静默变成 CommandPoints？删属性的记录重写（32 B→20 B + rebuild）是未知风险（MWRA-T4）。
10. **拼写差**：Political vs Politic、Moral vs Morale，是否只是历史拼写/不同变量？是否有另一个带 e 的 Moral 字段/变量？
11. **为什么 11 个历史层都用 1/2**：设计常量还是从更早作品沿用？未来官方若改资源编号，这两字段会跟着改吗？
12. **“ModernWarfare”前缀的准确范围**：指 Army General 的现代战役，还是一般现代战争规则组？经典遭遇战是否构造这个单例？
13. **社区/文档缺口**：没有找到 TModernWarfareResourcesAccesser 的社区/文档资料；是否在 patch note 或 mod 教程中以 ResourceAccesser/resource accessor 别的名字提过？
14. **脚本/控制台暴露**：没有发现类名字符串的脚本绑定 xref（只有类注册 0xCAD2A3）；若 Lua/DSL 能按 TSingleton 取这个对象，可绕过 NDF。未证。
15. **除 0x1C/0x20 外是否还有未注册进 NDF 的同实例字段**？工厂对象 0x24 B；+0x1C/+0x20 是已绑定的两个；0x0..0x1B 是基类/管理结构，没发现其它业务字段。

---

## 9. 证据与来源（关键条目）

- **schema**：`data/reports/schema_reference.json` L609–639（objects=1；Moral UInt32 used 1/total 1/samples ['2']；Political UInt32 used 1/total 1/samples ['1']；fill 1.0；auto-full）。`docs/UNIT_SCHEMA.md` L495。
- **NDF 全量**：`data/ndf/everything.ndfbin`（sha256 `6b829a65…dc2c8`）：class 索引 7，PROP 43/44，唯一对象 #19，offset 2841、32 B，raw `07000000 2b000000 03000000 01000000 2c000000 03000000 02000000 abababab`；0 入 / 0 出（385,812 槽位）；EXPR 0/15,874；top=True；T-34 闭包 295 对象 / 107 类不含。
- **VFS**：12,093 个 .ndfbin 全解析 0 错误；仅 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类（1）与兄弟类（1）；Political/Moral 的 PROP 名也只在它这里。
- **历史**：`data/orig/_ndfL_{48574,49125,49964,58710,59095,59638,68335,72352,116084,130278,131544}.orig` 11/11 同 class/同 #19/top/值 1/2，EXPR 无指向。
- **EXE**：`data/orig/WarGame3.exe.orig`（30,103,040 B，sha256 `fe70e785…ecde`）：re_rtti L8682–8683；类名 VA 0x19C5844 → xref 0xCAD2A3；Political VA 0x19C5864 → xref 0xCB161B；Moral VA 0x19C587C → xref 0xCB1634；工厂 0xCAEE70（0x24 B、vtable 0x19C5814、+0x1C/+0x20=0、实例 0x0204CBE8）；22 处实例引用 = 17 读（13 Political / 4 Moral）+ 5 生命周期；helper 0xB80580/0xB805B0 → 0xB4AE00。
- **兄弟类**：class 8 / #20（NDF 8 B 空对象、top、无 EXPR）；EXE RTTI L8274–8275；类注册 0xC0E1F3、工厂 0xC11B30、实例 0x0204BC78、CommandPointResource 0xC122DB（+0x1C）。
- **资源枚举对齐**：`TEnumResourceList #123124`（Values = CommandPoints/PoliticPoints/MoralPoints，STRG 30273–30275，EXPR `$/GFX/Everything/ResourceList_Enum`）；`TEugBInteger #123121` 空对象 / `#123122=1`（`Resource_PoliticPoints`）/ `#123123=2`（`Resource_MoralPoints`）；`TPiggyBankDescriptor #114275.CurrencyType=1`、`#114276.CurrencyType=2`。详见 `TEnumResourceList.md` §2–§3、`TEugBInteger.md` §2.1–2.2、`TPiggyBankDescriptor.md` §3.1。
- **旧资料**：`archive/shelved/bigmek_data/schema/class_schema_all.json:7936`、`component_audit.json:5121/8681`（count 1 / sample 19 / prop_count 2 / missing_props 2 / zh_class 现代战争）；`archive/shelved/projects/editor/zh_labels.json:1668`（旧名「现代战争」）。
- **文档/工具**：`docs/NDF_DATA_GRAMMAR.md` §1.1–1.4（UInt32=0x03、ObjectReference 8B、无继承、稀疏实例）；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4；`core/ndf.py`、`core/ndf_explore.py`、`core/ndf_edit.py`、`core/ndf_container.py`、`core/ndf_build.py`；`docs/modules/DEEP_PLAN.md` §2、`docs/modules/DEEP_QA.md`。
- **社区检索**：`archive/research/WGRD-Mod-Toolkit-src`、`archive/research/rd_mod-src`、`archive/shelved/docs` grep 精确类名/字段名 0 命中；`web_search` 2026-12-22 对 `"TModernWarfareResourcesAccesser"`、`"PoliticalPointResource" "MoralPointResource"`、`"TWargameResourcesAccesser"` 等无类/字段级结果。一般背景（非字段证据）：[Army General 攻略（政治点=战役货币）](https://www.dajingyu.com.cn/gonglue/238745.html)、[Steam: Campaign Political Points hack](https://steamcommunity.com/app/251060/discussions/0/7252559325158242070/)。
- **同排背景**：`docs/modules/deep/TEvaluationMenaceConstantesDescriptor.md` §2.4/§3.4（#18 的 EXPR 登记模式、T-34 闭包 295/107）；`docs/modules/deep/TBaseClass.md` L228–241（0 属性类清单含 TWargameResourcesAccesser）。

---

## 10. 覆盖与未做

**覆盖**：两属性 2/2（Political=1、Moral=2）；唯一实例 #19 完整 32 B 逐字节/偏移；0 入 / 0 出（126,019 对象、385,812 槽位）；TOPO / 无 EXPR（15,874 条中 0）；VFS 12,093（唯一 everything）；11 历史层；T-34 闭包 295/107；EXE 的 RTTI、类注册、工厂、属性注册（+0x1C/+0x20）、0x0204CBE8 实例、22 处引用/17 读取点、哈希查询 helper；兄弟类 TWargameResourcesAccesser 的 NDF/EXE 对照；与 TEnumResourceList / TEugBInteger / TPiggyBankDescriptor 的逐项对齐；旧工具计数和标签；社区/仓库检索。

**未做**：启动游戏（8 个 tests 全部 not_run）；运行时 1/2 → 资源名的实证；17 个读取点逐函数命名；NDF → 运行期实例的赋值路径；Mod / 自定义 NDF 的兼容性；TWargame 兄弟类的完整读取点普查；`.dic` 本地化 hash 的原生复核（沿用 TPiggyBankDescriptor 已有记录）。
