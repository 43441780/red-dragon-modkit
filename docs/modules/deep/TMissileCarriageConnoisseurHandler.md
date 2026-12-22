# TMissileCarriageConnoisseurHandler 深度档案 —— 导弹挂载行家处理器（0 属性全局单例 / 运行期 conn 注册与初始化器）

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-22 · 作者 `deep-connoisseurhandler` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / EXE 静态地址与调用链）；运行时效果未实机
>
> 机器可读版：[`data/modules/deep/TMissileCarriageConnoisseurHandler.json`](../../../data/modules/deep/TMissileCarriageConnoisseurHandler.json)。
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 30,362 STRG / 16,219 TRAN / 15,874 EXPR 导出）。EXE：已安装 `WarGame3.exe` 与 `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，imagebase `0x400000`，build 131544）。**本轮只读；没有启动游戏、没有改 NDF 或任何游戏文件。**

## 0. 一句话

**TMissileCarriageConnoisseurHandler 是 0 声明属性的全局单例（全库唯一 `#113372`，class_id 237，top=True，无 EXPR 名，NDF 0 入边 / 0 出边）。它在 EXE 里是全部 `TMissileCarriageConnoisseur` 的运行期注册表：每个 conn 的 vtable slot 7（apply，0xC85EA0）把自己追加进 handler 的裸指针向量（capacity `+0x1C` / data `+0x24` / count `+0x28`）；两条启动或状态初始化路径（0xBE4BA8、0xBE4DE5）再调用 handler 的 0xC88A40，对向量里每个 conn 一次性初始化三个挂架组（`TMultiPylonSet.Default/Pod/Bomb` = conn 的 PylonSet +0xC/+0x10/+0x14）并构建其运行时挂载数据。它不是武器数值，不是逐枚弹体模型，也不是 `TDepictionMissileSelector`。**

```text
NDF:  class_id 237 = CLAS[237] = TMissileCarriageConnoisseurHandler
      PROP: class_id 237 的声明数 0   →  key_fields = []（0/0）
      对象: #113372，唯一，top=True（TOPO 0-based #23910 / 30258），props=[]，8 B `ed 000000 abababab`
            data offset 0x1076111(17,260,817) .. 0x1076119  → 下一个 #113373 TMissileCarriageConnoisseur
            0 ObjectReference in / 0 out；0/15,874 EXPR 路径；不在 T-34 295 对象闭包；不在 editor project
      全包: _ndfL_131544 的 2,664 个 ndfbin / 297,026 对象 → 只有 everything.ndfbin 有 1 个
      版本: 11 个 _ndfL_*.orig / 3,196,284 对象 → 每层都恰 1 个 top / 0 属性对象

EXE:  RTTI .?AVTMissileCarriageConnoisseurHandler@Eugen@@  (re_rtti 8588；TD 0x1EE94C0 / 名字 0x1EE94C8)
      RTTI TSingleton<...Handler...>                         (re_rtti 8589；TD 0x1EE94F8 / 名字 0x1EE9508)
      COL 0x1BC39AC → vtable 0x19C3478 (10 slots；slot2=getter 0xC94630；slot7=base apply 0x55D190)
      class descriptor builder 0xC84D40 → 0x0204D75C；ctor callback 0xC8A140 → 0x30 B 实例
      handler instance pointer 0x0204BFA4 (TSingleton；0x5179F0 挂入 0x1FDE6FC 单例链)
      隐藏向量: +0x1C cap / +0x24 data / +0x28 count；+0x2C = once flag
      conn apply 0xC85EA0  → append conn* to handler vector
      conn dtor  0xC7E280  → 在向量中把本 conn 槽置 NULL
      0xC88A40 (only callers 0xBE4BA8 / 0xBE4DE5) → 一次性初始化向量里所有未处理的 conn
      [0x0204BFA4] 全 .text 9 个 instruction sites，无其它业务读取
```

---

## 1. 数据事实速览

| 项 | 值 | 说明 |
|---|---|---|
| 类名 / 类索引 | `TMissileCarriageConnoisseurHandler` / **`CLAS[237]`**（class_id 237） | everything.ndfbin 只读重算 |
| schema 条目 | **无**（`schema_reference.json` 是 365 键 dict；本类是 10 个 0 属性类之一） | 见 §2；不是类不存在 |
| 声明属性 | **0**（PROP 表 class_id=237 的行数 0；`class_schema_all` → `property_count:0`, `properties:{}`） | `key_fields=[]` 是完整覆盖 |
| 实例 | **1**：`#113372`，`top=True`，`props=[]` | `CLAS[237]` 的唯一对象 |
| 对象记录 | 8 B `ed 00 00 00 ab ab ab ab`；解压 data offset **0x1076111**（17,260,817） | 下一偏移 0x1076119（#113373） |
| 名字 | **无** `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId` / `ControllerName` | props 为空 |
| EXPR 导出 | **0** 条（15,877 节点 / 15,874 条唯一非空路径），无 `$/GFX/Everything/...` 名字 | 自写 EXPR 树遍历 |
| ObjectReference | **入 0 / 出 0**（126,019 对象，385,812 个槽位递归扫描） | 自写全量扫描 |
| TOPO | 在 TOPO，0-based 序号 **23,910** / 30,258 | top=True |
| 全包 | `_ndfL_131544.orig` 2,664 个 ndfbin、297,026 个对象：仅 `everything.ndfbin` 有 1 个 | 0 解析失败 |
| 11 个历史层 | 每层都恰 **1 个** top / 0 属性对象（id 102724→107848→108049→108051→113372） | 详见 §5 / JSON |
| T-34 | **不在** `Unit_T34_85M #19914` 的 295 对象闭包；也不在 `data/editor/project.json` | 全 OREF BFS 重算 |
| 运行时实例 | TSingleton 单例全局 `0x0204BFA4`；native 对象 **0x30 B** | 见 §3 |
| 运行时类描述符 | 全局 `0x0204D75C`，0xAC B 元数据；slot2 `0xC94630` 返回它 | 不是实例 |
| 旧资料 | `component_audit.json`：count 1 / sample_ids [113372] / prop_count 0 / zh_class '导弹识别器处理器'；`class_schema_all.json`：objects 1 / property_count 0 | 旧直译名不是 gameplay 语义 |

CLI 可复核：

```powershell
$py = "C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
& $py core\ndf.py data\ndf\everything.ndfbin objects TMissileCarriageConnoisseurHandler
#113372 class=TMissileCarriageConnoisseurHandler top=True
& $py core\ndf_explore.py class-objs TMissileCarriageConnoisseurHandler --limit 5
# TMissileCarriageConnoisseurHandler: 1 objects
#    #113372
& $py core\ndf_explore.py props TMissileCarriageConnoisseurHandler
# TMissileCarriageConnoisseurHandler  (0 declared properties)
```

### 1.1 先纠偏：0 属性不等于“运行时只是个空壳”

- NDF 里它确实只有 8 字节：`class_id 237` + `END_MARK 0xABABABAB`。没有字段，没有引用，没有名字。**`key_fields=[]` 就是 0/0 的完整覆盖**；不要造 `MeshDescriptor` / `WeaponInfos` / `PylonSet` 字段，那些属于 `TMissileCarriageConnoisseur`（class 144，489 个实例）。
- 但 C++ 运行期对象有 **48 字节** 状态：主 vptr、TBaseClass 基状态、嵌入的 TSingleton 子对象、conn 指针向量三连（+0x1C cap / +0x24 data / +0x28 count）、以及 +0x2C 的一次性初始化标志。**这些不是 NDF 属性，不能通过 NDF 编辑。**
- 因此本类的正确读法是：**“数据层空、运行期忙”**。它在 NDF 里无需可配值，却是引擎连接全部 489 个 `TMissileCarriageConnoisseur` 的全局锚点。

### 1.2 为什么 `schema_reference.json` / `UNIT_SCHEMA.md` 搜不到

- `data/reports/schema_reference.json` 是 **365 键**的 dict；375 类里缺的 10 个键恰好就是 10 个 **0 属性类**：
  `FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`TBaseClass`、`TCosmeticSetToPoseOperatorDesc`、`TDebugDepictionSelector`、`TLabelTransformScaleAsInterface`、`TMissileCarriageConnoisseurHandler`、`TSequenceCondition_CmdInDeck`、`TUnitIdleManagerArtillerieAutoMoteurDescriptor`、`TWargameResourcesAccesser`。
  `core/schema_reference.py` 的 `collect()` 只遍历 `props_by_class`（有属性声明的类），0 属性类自然不入。
- 同库 `data/schema/unit_schema/class_schema_all.json` 的 `classes.TMissileCarriageConnoisseurHandler` 明确是 `{ "objects": 1, "property_count": 0, "properties": {} }`。
- `data/reports/schema_classes.json` 的 375 类名单（索引 **201**）含本类；`everything.ndfbin` 的 `CLAS[237]` 就是它；PROP 表里 class_id=237 的声明数为 0。
- `docs/UNIT_SCHEMA.md` 没有本类行（与它只列有属性类的口径一致），不是漏列。
- **不要**把它与 `TMissileCarriageConnoisseur`（class 144，489 实例，3 属性 `MeshDescriptor` / `PylonSet` / `WeaponInfos`）、`TMissileCarriageModuleDescriptor`（class 114，489）、`TMissileCarriageWeaponInfo`（class 179，711）混为一谈。旧 zh_labels 的“导弹识别器处理器”只是直译；本档沿用 DEEP_COVERAGE 的 **导弹挂载行家处理器**。

---

## 2. 唯一实例与全版本分布

### 2.1 唯一对象 #113372 的原始记录

```text
解压后 OBJE data offset 0x1076111 (17,260,817):
  ed 00 00 00 | ab ab ab ab
  class_id 237    END_MARK
  共 8 B；下一条对象从 0x1076119 开始（#113373 TMissileCarriageConnoisseur，top=True）
```

- 全部 17,260,817..17,260,825 内没有 prop_id。无 `_ShortDatabaseName` / `ClassNameForDebug`。`Ndf` 解析为 `objects[113372].props == []`、`top == True`。
- 前一对象 `#113371 TActionCall`；后一对象 `#113373 TMissileCarriageConnoisseur`；随后 `#113374 TResourceMultiMaterialMesh`、`#113375/#113376 TMissileCarriageWeaponInfo`。**相邻只是数据区段相邻，不是引用关系**（见 §7 坑）。
- 以 `n.top_objects` 排序计，0-based 序号 **23910**（0..30257 共 30,258 个）。所有 11 个历史层它都是 top=True。

### 2.2 引用扫描：0 入 / 0 出

对 `everything.ndfbin` 全部 **126,019 个对象** 的所有属性递归（`List`、`MapList`、`Map` 的 key 和 value 都走）共 **385,812 条 ObjectReference**：

- 指向 `#113372` 的边：**0**。
- 从 `#113372` 出发的边：**0**（它 props=[]）。
- 没有任何 `TModuleSelector` / `TModuleDescriptor` / `TUniteAuSolDescriptor` / `TMissileCarriageConnoisseur` / `TDepictionMissileSelector` / `TResourceAnimationMapHolder` 指向它。
- EXPR 树 15,874 条唯一非空路径中没有它；没有 `_ShortDatabaseName` / ClassNameForDebug；IMPR 树路径也没有含 `MissileCarriage` / `Connoisseur` 的 import。
- 因此它**不可能**被“从单位页沿引用进去”或按名字找到；只能按 class 表 / 对象表 / 调试器访问。这不是坏档，也没有断边。

### 2.3 全包 / 11 个历史 NDF 层

- `data/orig/_ndfL_131544.orig`（EDAT v2，2,664 个成员全是 ndfbin）：全量 Ndf 解析 **0 失败**、合计 **297,026 个对象**；只有 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类，**恰好 1 个** `#113372`（top=True、props=0）。其余 2,663 个 ndfbin 0 命中。
- `data/orig/_ndfL_*.orig` **11 层**（48574、49125、49964、58710、59095、59638、68335、72352、116084、130278、131544）各 2,664 个 ndfbin、合计 **3,196,284 个对象**：每层都是 **1 个 top=True、0 属性的本类对象**；只有 `everything.ndfbin` 有。

| 版本 | 全部对象数 | handler 对象 id | 每层实例 | top / 属性 |
|---|---:|---:|---:|---|
| 48574 | 285,297 | 102724 | 1 | True / 0 |
| 49125 | 285,297 | 102724 | 1 | True / 0 |
| 49964 | 285,297 | 102724 | 1 | True / 0 |
| 58710 | 290,888 | 107848 | 1 | True / 0 |
| 59095 | 291,089 | 108049 | 1 | True / 0 |
| 59638 | 291,091 | 108051 | 1 | True / 0 |
| 68335 | 291,091 | 108051 | 1 | True / 0 |
| 72352 | 291,091 | 108051 | 1 | True / 0 |
| 116084 | 291,091 | 108051 | 1 | True / 0 |
| 130278 | 297,026 | 113372 | 1 | True / 0 |
| 131544 | 297,026 | 113372 | 1 | True / 0 |

> 注意：对象 id 随版本改变，**不能硬编码 `#113372` 当跨版本锚点**（只在 130278 / 131544 是本对象）；48574 的 class index 也抽查为 237。旧 3 层（48574/49125/49964）里 handler 的 id 并不紧邻最高 id 的 conn（handler #102724，max conn #53292）；8/11 层的“紧邻 #maxconn”只是导出顺序的偶然。

### 2.4 T-34 / 编辑器

- 以 `ClassNameForDebug == 'Unit_T34_85M'` 精确定位单位 `#19914`，从它做全部 OREF 递归 BFS = **295 个对象**，不含 `#113372`（也不含 conn `#113373`）。
- `data/editor/project.json` 以及整个 `data/editor/` 无类名、无 113372。
- 这不代表“T-34 与 handler 无关”：T-34 根本没有 `MissileCarriage` 模块；handler 是**全局单例**，与单位不是 1:1 关系。

---

## 3. 它做什么：EXE 131544 的只读静态证据

> 证据等级：数据/地址/计数确定；运行期语义为**直接反汇编证据**（未实机）。地址均来自 build 131544（`WarGame3.exe`，SHA-256 `fe70…ecde`）。本节把“分析性标签”与“官方符号”分开：该类没有 PDB/符号，下面的字段名（`conn_vector` 等）是为叙述起的标签。

### 3.1 RTTI、继承链与两个 type descriptor

- `archive/shelved/reverse_engineering/re_rtti.txt:8588`：`.?AVTMissileCarriageConnoisseurHandler@Eugen@@` → 名字 VA `0x1EE94C8`，**TD 0x1EE94C0**。
- `re_rtti.txt:8589`：`.?AV?$TSingleton@VTMissileCarriageConnoisseurHandler@Eugen@@$0A@@Meta@Eugen@@` → 名字 VA `0x1EE9508`，**TD 0x1EE94F8**。
- `_RTTICompleteObjectLocator` **0x1BC39AC**（pTypeDescriptor 0x1EE94C0，pClassDescriptor 0x1BC39C0）；base-class array `0x1BC39D0` 共 9 项：self → `TBaseClass@RTTI@Eugen` → `TAbstractBaseClass` → `TWeakAndRefCountableWithVirtualDestructor` → `TWeakAndRefCountable` → `TSafeCountable` → `TClassWithVirtualDestructor`，另有 `TSingleton<...Handler...>` → `TSingletonBase@Meta@Eugen`。
- 没有 `TPropertyTraits<...Handler>` 之类的属性 traits，与 NDF 0 属性一致。
- 关键推断：**它不是“另一个 TMissileCarriageModule”**——RTTI 是 TBaseClass 家族 + TSingleton 单例模板；`TMissileCarriageModule@IA` / `TMissileCarriageModuleDescriptor@IA` 是旁边另一对运行时类（re_rtti 8590–8591），本轮未找到它们与 handler 的直接代码引用。

### 3.2 主 vtable 0x19C3478（10 槽）

| 槽 | VA | 读法与说明 |
|---:|---|---|
| 0 | `0xC7EFF0` | deleting destructor：写回主 vtable 0x19C3478 / 次 vtable 0x19C34A4；若 [this+0x1C]!=0 用 0x529190 释放 [this+0x24]；通过 0x514C30 摘单例链；清 [0x0204BFA4]；0x55DCC0 释放类描述符对象 |
| 1 | `0x5690B0` | 同族基类默认（未逐个定名） |
| 2 | `0xC94630` | **`mov eax,[0x0204D75C]; ret`** = 返回“类描述符”对象（对照 TModernWarfareResourcesAccesser slot2 = `mov eax,[0x0204DD28]; ret`） |
| 3 | `0x557690` | 同族基类默认 |
| 4 | `0x55AB50` | 同族基类默认 |
| 5 | `0x55AC80` | 同族基类默认 |
| 6 | `0x530B30` | 同族基类默认 |
| 7 | `0x55D190` | **基类 apply 钩子**：`or byte ptr [ecx+8],1; ret 4`；conn 覆写 slot 7 来注册，handler 自己沿用默认（什么都不注册） |
| 8 | `0x55D5D0` | 同族基类默认 |
| 9 | `0x563B90` | 同族基类默认 |

- 次对象（TSingleton 子对象，偏移 +0xC）初 vtable **0x19C3470**（首槽析构 0xC7EA50），构造后换 **0x19C34A4**（首槽 `0xC7E92E = sub ecx,0xC; jmp 0xC7EFF0` adjustor thunk）。
- 本类**没有 class-specific 的 gameplay 虚方法**：除了析构和 slot2 的类描述符 getter，其余槽都是同族默认；真正做事的是非虚函数 **0xC88A40**（见 3.6）。

### 3.3 类描述符、构造与两个全局

| 项 | 地址 / 值 | 证据 |
|---|---|---|
| 类名字符串 | `0x19C3914` = `TMissileCarriageConnoisseurHandler` | `.rdata`；`0xC84DA4 push` |
| 类描述符 builder | `0xC84D40` | `0xC84D40` 检查 [0x0204D75C]；为 0 时 `0x529250` 分配 **0xAC B**，再调 `0x54F140`：`push 0` / `push 0x30(size)` / `push 0x19C3914(name)` / `push 0xC8A140(ctor)` / `push [0x2011CD4](TBaseClass class descriptor)` → 结果写 **[0x0204D75C]** |
| builder 调用者 | `0xC8B850`（唯一直接 caller） | 先 call 0xC84D40，再 `0x56D3C0(classdesc, 0x4DC620, …)` 注册绑定；0x4DC620 是 `ret` 空函数 |
| 实例构造器 | **0xC8A140** | 见下 |
| handler 实例全局 | **0x0204BFA4** | ctor `0xC8A1AE` 写入；读取点见 3.7 |
| 类描述符全局 | **0x0204D75C** | builder 写；slot2 `0xC94630` 读 |

**构造器 0xC8A140**（`0x556F90` 分配 0x30 B → 基类 ctor `0x54EC90`）：

1. 写主 vtable `0x19C3478`（0xC8A1B9）；`esi = edi+0xC` 建立 TSingleton 子对象（先 vtable 0x19C3470、注册后换 0x19C34A4）。
2. **`mov [0x0204BFA4], edi`**（0xC8A1AE）→ 全局唯一实例指针。
3. `push esi; call 0x5179F0`：把 &this+0xC 插入单例链表（0x1FDE6FC 全局 +0x18 头，节点 +8/+0xC 为 prev/next）。
4. 清 `+0x1C`、`+0x24`、`+0x28` 三个 dword（0xC8A1CA/D1/D8）；`byte +0x2C = 0`（0xC8A1DF）。

> **两个全局不要混**：`0x0204BFA4` = handler **实例**；`0x0204D75C` = **类描述符对象**（0xAC B，构造回调 = 0xC8A140，name / size 0x30）。slot2 的 0xC94630 返回的是后者，不是实例。

### 3.4 conn 的 apply → handler 的向量（注册）

`TMissileCarriageConnoisseur` 的运行期属性偏移（属性注册序列 0xC8BAC0–0xC8BB2E）：

| NDF 属性 | runtime offset | 备注 |
|---|---:|---|
| `MeshDescriptor` | `+0xC` | push 0xc @ 0xC8BAC7 |
| `WeaponInfos` | `+0x10` | push 0x10 @ 0xC8BAE0 |
| `ForbiddenPrefixes` | `+0x20` | **NDF schema 没有**；push 0x20 @ 0xC8BAF9，名字串 0x19C368C |
| `PylonSet` | `+0xD8` | push 0xd8 @ 0xC8BB12，名字串 0x19C36A0 |

`TMissileCarriageConnoisseur` 的 **vtable 0x19C3444 slot 7 = 0xC85EA0**（apply；`TModuleSelector`/module 不参与这条注册）：

```text
0xC85EA0:
  call 0x55D190                     ; 基类 apply：or byte [this+8],1
  mov  ecx,[ebx+0xD8]               ; conn.PylonSet（运行时偏移 0xD8）
  push esi ; call 0x556FF0          ; 对 PylonSet 做懒 apply/级联（若尚未 apply）
  mov  esi,[0x0204BFA4]             ; handler 实例
  mov  edi,[esi+0x28]               ; count
  cmp  edi,[esi+0x1C]               ; count == capacity?
  jne  ...
  call 0x571CB0                     ; 扩 capacity（参数 &handler+0x1C）
  mov  eax,[esi+0x24]               ; data
  mov  [eax+edi*4],ebx              ; data[count] = this (conn*)
  inc  edi
  mov  [esi+0x28],edi               ; count++
  ret  4
```

- 即：**每个 conn 的 apply 都把自己 append 到 handler 的裸指针数组**。向量布局：`+0x1C` = capacity、`+0x24` = data、`+0x28` = count。
- **conn 析构 0xC7E280**（由 0xC7EF70 调）在向量里扫描 `== this` 的槽并**置 0**（0xC7E2AC–0xC7E2CE，不缩容、不移动）。这是注销路径。
- TMultiPylonSet 字段注册（0xC8C080）：`DefaultPylonSet` +0xC、`PodPylonSet` +0x10、`BombPylonSet` +0x14；三个都是 `TDepictionPylonSet`。
- 这里没有一个“conn→handler 的字段回指”；conn 只在 apply 中通过全局 `[0x0204BFA4]` 找到 handler。NDF 的 `TMissileCarriageConnoisseur` 与 handler 依然 0 条 OREF 相互引用。

### 3.5 handler 的隐藏状态（非 NDF）

| 分析性标签 | offset | 事实 / 使用点 |
|---|---:|---|
| conn 指针向量.capacity | `+0x1C` | 0xC85EC1 与 count 比较；0xC7F052 析构时若非 0 释放 data；构造清零 |
| conn 指针向量.data | `+0x24` | 0xC85ED1 读；`[data+count*4] = conn`；0xC7F036 push data→0x529190 释放 |
| conn 指针向量.count | `+0x28` | 0xC85EC1 / 0xC85EDB；0xC88A4C / 0xC88A9B 遍历 |
| 一次性初始化标志 | `+0x2C`（byte） | 0xC8A1DF 建时 0；0xC88A43 查；0xC88AA2 置 1 |

- 另有 TBaseClass 基状态（+0x4/+0x8；0x55D190 置 +0x8 bit0）和 +0xC 起的 TSingleton 子对象（+0x10 一字节、+0x14/+0x18 单例链 prev/next）。总对象 **0x30 B**。
- 这些不是 schema 字段，**NDF 编辑器 / `/unit` 不应该显示它们**。

### 3.6 一次性总初始化：0xC88A40

**只有两个调用点**：`0xBE4BA8` 和 `0xBE4DE5`。它们分别在两条启动/阶段初始化路径里：0xBE4B1E 读 `[0x0202CFA8]+0x14`，==2 走 0xBE4B10 路径（0xBE4BA2 读 `[0x0204BFA4]`，0xBE4BA8 call）；否则 ==1 时 0xBE4C94 call 0xBE4CB0（0xBE4DDF 读，0xBE4DE5 call）。两条路径都会在各自首段初始化序列的末尾调用它。

静态伪代码（由 0xC88A40 反汇编直译）：

```text
if (handler->byte[0x2C] != 0) return;              // 只做一次
for (i = 0; i < handler->count(+0x28); ++i) {
    conn = handler->data(+0x24)[i];
    if (conn == NULL) continue;                    // 析构后的空槽
    if (conn->byte[0xDC] != 0) continue;           // conn 已处理
    pylon = conn->PylonSet;                        // [conn+0xD8]（NDF PylonSet）
    0xC88F20(pylon->DefaultPylonSet);              // [pylon+0xC]，无判空
    if (pylon->PodPylonSet)  0xC88F20(pylon->PodPylonSet);    // +0x10
    if (pylon->BombPylonSet) 0xC88F20(pylon->BombPylonSet);   // +0x14
    0xC890A0(conn);                                // 构建此 conn 的运行时挂载数据
    conn->byte[0xDC] = 1;                          // 已处理
}
handler->byte[0x2C] = 1;                            // 本进程只做一次
```

- conn 构造器 0xC8A10F 已把 `byte[conn+0xDC]=0`；0xC88A40 处理完置 1。
- **DefaultPylonSet 不判空（+0xC 直接 call 0xC88F20）；Pod/Bomb 有 test+je**。原版 7/7 个 `TMultiPylonSet` 三字段全部有值，正好不会踩到；克隆时若清空 Default 需注意。
- 遍历结束才置 flag；中途崩溃/异常则下次重入仍从 flag=0 开始（未测，但代码如此）。

#### 3.6.1 0xC88F20：对每个挂架子集的懒初始化

- `ecx` = `TDepictionPylonSet` 运行期对象；`byte[ecx+0x19]` 是每次 guard（0 才做，做完置 1）。
- 先 `call [vtable+0x28]`（slot 10）拿输出（pylon 模板列表），再对每项 `0x55E0B0 → [item+0x28]` 取标识，用格式串 **`Missile_%1`**（0x19C34A8）与 **`%1`**（0x19C34B0）在 1..1000 内调用 `0x146DBE0` 查找；把 `(index, template)` 记录进对象 +0xC/+0x14（最大值）。
- 读法：很像“把每个挂架/弹位模板解析到模型中的 `Missile_<n>` / `<n>` 挂点索引”。这里 0xC88F20 的 0x19C34A8/0x19C34B0 字符串是本轮直接读到的格式串；未实机验证。

#### 3.6.2 0xC890A0：每个 conn 的运行时挂载数据构建

- 读 `conn.MeshDescriptor`（+0xC）→ `0x55E0B0` 返回 `[mesh+0x28]`；调用 `0xC88830(mesh值, conn.PylonSet, &conn.ForbiddenPrefixes, out-vector)`。0xC88830 内部读 `PylonSet` 的子集和 `ForbiddenPrefixes`（+0x20）字符串数组，并可见字符串 `AA` / `AS`（0x19C34B4 / 0x19C34B8）与 `_`（0x193FB40）→ 它在这条路径里对挂架分类/命名。
- 随后遍历 `conn` 的运行期 WeaponInfos 数组（`[conn+0x18]` data、`[conn+0x1c]` count），按 `item+0x10 == 1` / `== 2` 分支（与 `MountingType` 字段口径一致），构造 0x2C 字节记录，调用 0xC86350 / 0xC7BC00 等；最后返回。
- 这一步**只写运行时内存、不回写 NDF**；它的全部输出字段名/布局本轮没有逐项命名（见 open_questions）。

### 3.7 全局引用闭合：`[0x0204BFA4]` 的 9 处 instruction sites

| 地址 | 位置 | 作用 |
|---:|---|---|
| `0xC8A1AE` | ctor | 写实例 this |
| `0xC85EBB` | conn apply 0xC85EA0 | 读 handler → append conn* |
| `0xC7E2AC` | conn dtor 0xC7E280 | 读 handler → 把本 conn 槽置 0 |
| `0xC7EA7B` | TSingleton 次析构 0xC7EA50 | 读实例→摘链 |
| `0xC7EA9B` | TSingleton 次析构 | 清 0 |
| `0xC7F051` | handler 主析构 0xC7EFF0 | 读实例→摘链 |
| `0xC7F071` | handler 主析构 | 清 0 |
| `0xBE4BA2`→`0xBE4BA8` | 启动/状态路径（==2） | 读 handler → call 0xC88A40 |
| `0xBE4DDF`→`0xBE4DE5` | 启动/状态路径（==1） | 读 handler → call 0xC88A40 |

**除以上 9 处外，全 `.text` 没有别的 `[0x0204BFA4]` 直接引用**：没有 per-frame tick、没有 gameplay 查询、没有其它业务消费者。`[0x0204D75C]`（类描述符）的指令起点为 0xC84D71 / 0xC84DBA / 0xC84DD0（builder）、0xC8A167（alloc）、0xC7F09B（release）、0xC94630（getter）、0xC7E615（release wrapper）。

> 工具口径补注：`archive/shelved/reverse_engineering/re_xrefs.pkl` 只收集 0x00401000–0x02000000 的绝对引用，`0x0204BFA4` 这类 >0x02000000 的 `.data` 全局不在索引里。本轮是用 `imm32` 原始扫描（`data.find`/capstone）补查的。**不要因为 xref pickle 没记录就说“没人用”。**

### 3.8 它不做什么 / 边界

- 不是 `TMissileCarriageModule` / `MissileCarriageController` 的 gameplay handler；没有到 `TWeaponManager` / 炮塔 / 弹药 / 伤害/射程字段的任何数据或代码引用。`TMissileCarriageModule@IA` 可能另有职责，本轮未见它与 handler 直接关联。
- 不决定逐枚弹体的外观（`TMissileCarriageSubDepictionGenerator` / `TDepictionMissileSelector` 是另一条链，无引用也无静态共同代码）。
- 不读 `WeaponIndex` / `Count` 语义（那是 conn→WeaponInfo 的字段；handler 只通过 conn 的 apply 间接把 conn 收入向量，并在 0xC890A0 里遍历其 WeaponInfos 运行期数组按 MountingType 分支）。
- 不是“运行时每帧逻辑”；只在 apply / 两处启动点出现。它没有 NDF 可调参数。

---

## 4. 关系：谁引用它 / 它引用谁

### 4.1 NDF 层

- **入边 0**、**出边 0**、**无 EXPR**、**无名字**。NDF 里没有任何 `TModuleSelector`、`TModuleDescriptor`、`TUniteAuSolDescriptor`、`TMissileCarriageConnoisseur`、generator、selector、holder 指向它。
- 全库仅有 1 个实例；不是通过引用共享的“共享对象”。

### 4.2 运行期关系（不是 NDF 边）

```text
NDF（数据）                         EXE（131544）
#113373 TMissileCarriageConnoisseur  ──apply(slot7, 0xC85EA0)──►  handler instance [0x0204BFA4]
   489 个 conn 各 1 个 apply                                      ├─ vector(+0x24)[i] = conn*
   （NDF 无 → handler 的边）                                      ├─ +0x1C cap / +0x28 count
                                                                  └─ +0x2C once flag
启动/状态路径 (==2 @0xBE4BA8; ==1 @0xBE4DE5) ──call 0xC88A40──►  遍历向量 → 每 conn 三 Pylon 子集
                                                                       └─ 0xC88F20 ×3 → 0xC890A0(conn) → conn+0xDC=1
```

- **handler → conn**：仅运行时向量（+0x24 data，count +0x28）。handler 不存 NDF 对象 id，只存 C++ `TMissileCarriageConnoisseur*`。
- **conn → handler**：无字段回指；apply 通过全局 `[0x0204BFA4]` 访问 handler。conn 析构只置空槽。
- **loader → handler**：NDF #113372 是 top=True；类描述符 builder 0xC84D40 准备 ctor，0xC8A140 写 `[0x0204BFA4]` 并挂单例链表。具体“哪个通用 loader 调 ctor”未逐指令定位（见 open_questions）。

### 4.3 与点名提到的类的关系

| 类 | 与本类关系 |
|---|---|
| `TMissileCarriageConnoisseur`（class 144，489，3 属性） | **运行期反向注册**：它的 apply 0xC85EA0 把自己加入 handler 向量；NDF 中 0 条相互引用。handler 不存它 NDF 字段，只存指针。 |
| `TMissileCarriageModuleDescriptor`（114）、`TModuleSelector`（83） | 单位 Modules['MissileCarriage'] → selector → module → conn → …；它们间接引到 conn，但**没有**到 handler 的 OREF、也没有直接代码调用。 |
| `TMissileCarriageSubDepictionGenerator`（176）、`TMissileCarriageSubDepictionMissileInfo`（207）、`TDepictionMissileSelector` | 逐枚弹体外观 / PhysicalProperty 选择器链；**不影响 handler 向量**（pin 量只有 conn*），无 NDF 或静态代码引用。 |
| `TMultiPylonSet`（180）、`TDepictionPylonSet`（208）、`TResourceMultiMaterialMesh`（58） | handler 通过 conn 的运行时字段间接遍历/初始化它们（0xC88A40 → 0xC88F20 / 0xC890A0）；handler 没有 NDF 边直接指向它们。 |
| `TResourceAnimationMapHolder` / `TMultipleResourceAnimationMapHolder` | 步兵/乘员动画 map；**完全无关**，不要因为同批深档提到就建立联系。 |
| `TBaseClass` 家族 / `TSingletonBase` | C++ RTTI 基类与单例模板；不是 NDF 引用、也不是模块。 |
| `TModernWarfareResourcesAccesser` / `TWargameResourcesAccesser` / `TFxHandler` | 同属“0 属性类 / 单例 / handler 字样”的现象对照；无引用、无共享 vtable/全局，不能互相代替。 |

### 4.4 与 TOPO 的关系

- 原版 **handler 1/1、conn 489/489 都是 top=True**；conn 的 apply（0xC85EA0）注册进 handler。一个很有吸引力但**尚未证明**的机制解释是：**顶层（TOPO）对象才被通用 apply 轮询 → conn 必须 top 才能注册；handler 必须 top 才能实例化**。如果真如此，克隆/新增 MissileCarriage 链时漏 TOPO 的后果可能不仅是渲染缺失，而是根本不注册、不初始化（测试 MCH-T5）。
- 反证/提醒：不是所有 top 对象都有此行为（只有 conn 的 slot7 做了这件事）；`TDepictionMissileSelector` 55 个里 54 个非 top 也正常工作。TOPO→apply 的调用者本轮没定位（见 open_questions）。

---

## 5. 典型样本

### 5.1 唯一对象

`#113372 TMissileCarriageConnoisseurHandler`：top=True，props=[]，data offset 0x1076111，8 B `ed 00 00 00 ab ab ab ab`。没有任何可编辑字段，因此“典型字段值”不存在（`key_fields=[]`）。

### 5.2 相邻宿主样本（说明链，不是引用）

`Unit_Mirage_IIIE2Z_SA #113417`（`TUniteAuSolDescriptor`）的 `Modules[19]`：

```text
#113417 Unit_Mirage_IIIE2Z_SA
  Modules[19] key="MissileCarriage" → #113423 TModuleSelector (ControllerName='MissileCarriageController',
                                                                 Selection=[#34410], Default=#113431)
    → #113431 TMissileCarriageModuleDescriptor (ControllerName='MissileCarriageController', Connoisseur=#113373)
      → #113373 TMissileCarriageConnoisseur
          MeshDescriptor=#113374, WeaponInfos=[#113375 W2/M2/C4, #113376 W3/M1/C2], PylonSet=#59051
  主 TDepictionTemplate #113433 → SubDepictionGenerators[0] #113445 → MissileCarriageConnoisseur=#113373
```

- **#113372 紧挨 #113373**，#113373 的 EXPR 名是 `$/GFX/Everything/MissileCarriage_Mirage_IIIE2Z_SA`。但 handler 与 conn 没有 NDF 边；“相邻”只是对象导出序列相邻。旧层 48574 里 handler #102724 的下一条是 `TFloatArmeArmureContainer`，足以证明相邻不具语义。
- 该 conn 会在 apply 时注册到 handler；这一条是本轮推断的运行期机制，不是 NDF 引用。

### 5.3 典型 MissileCarriage 宿主

`Unit_A10_Thunderbolt_II #20557` → selector #32307 → module #45204 → conn #56845（Mesh #77149、Pylon #59051、WeaponInfos=[#77150 W2/M2/C6]）→ 其 conn apply 注册进 handler（按 0xC85EA0 静态机制）。A-10 / AH-64 #20315 / 2K12 Kub #18634 是已有深档的典型宿主；**T-34 没有这条链**。

---

## 6. 共享 / 克隆 / 删除

- **NDF 对象级**：全库仅 1 个；0 入边，不能通过引用共享。没有 `clone`/共享策略可选。
- **运行期**：`TSingleton<TMissileCarriageConnoisseurHandler>` 全局单例；所有 conn 的 apply 写同一向量；不是 per-unit / per-conn 的。改这个对象（如果存在字段）会全局生效——但它没有 NDF 字段。
- **不要克隆**：构造器 0xC8A140 在每次构造时都写 `[0x0204BFA4] = this` 并把它插进单例链；克隆第二实例会覆盖全局指针（哪个是“活”的、另一个是否泄漏、是否崩，未测但显然非原版用法）。11 个历史层都是 1 个，没有任何多实例先例。
- **不要删除 / 移到 TOPO 外**：两条启动路径 0xBE4BA2 / 0xBE4DDF 都直接读 `[0x0204BFA4]` 后不判空地 call 0xC88A40；如果它没被创建，0xC88A43 的 `cmp byte [ebx+0x2C],0` 就会访问空指针。原版所有 11 层都保留这个 top 对象。风险未实测，但别做。
- **什么时候可以无害地忽略它**：在你的 NDF 副本里只改 conn 的字段、只克隆单位/模块链时，不需要复制 handler；保持 `#113372` 原样（并留在 TOPO），其余按 TMissileCarriageConnoisseur / TMissileCarriageModuleDescriptor 深档做。
- **删一条 conn**：不用删 handler；conn 析构 0xC7E280 会把它的向量槽置 0，handler 遍历时跳过 NULL。
- **新建 conn**：让它 top=True（原版 489/489），并确保 loader 会 apply 它；不要手动 clone handler。

---

## 7. 怎么用 / 怎么改

1. **看它**：没有 EXPR / 名字 / 引用；按 class 表（class_id 237）看唯一 `#113372`，或 `core/ndf.py ... objects TMissileCarriageConnoisseurHandler`。`/unit` 的 T-34 页看不到它；这是正常。
2. **不要填字段**：0 属性，key_fields=[]。`MeshDescriptor` / `WeaponInfos` / `PylonSet` 是 `TMissileCarriageConnoisseur` 的字段；不是本类的。
3. **不要 clone / 删 / 改 TOPO**。#113372 是 TSingleton 单例的 NDF 对应物；构造器直接写 `[0x0204BFA4]`，启动路径无 null 检查。
4. **做单位/挂载外观**：改 `TMissileCarriageConnoisseur`（MeshDescriptor/PylonSet/WeaponInfos）、`TMissileCarriageWeaponInfo`、`TMultiPylonSet`、`TDepictionPylonSet`、`TMissileCarriageSubDepictionGenerator`、`TMissileCarriageSubDepictionMissileInfo` → `TDepictionTemplate` → `TDepictionMissileSelector` 等；不要动 handler。
5. **给没有 MissileCarriage 的宿主加可见导弹**：克隆整条链并确保新的 conn 是 top；不要手动克隆 handler、不要往 Modules 加 handler。新增 conn 若能注册，apply 会自动进向量；0xC88A40 会在下次启动一次性初始化它（按静态机制）。
6. **改挂架/弹位**：改 `TMultiPylonSet` 的三个 `TDepictionPylonSet`（Default/Pod/Bomb）和生成器；DefaultPylonSet 不要置空（0xC88A40 对 +0xC 没有判空）。PylonSet 原版只有 7 个共享 `TMultiPylonSet`，原版要改必须先 clone。
7. **验证**：见 §9 的 8 条规格；最优先 MCH-T1（TOPO 缺失后果）与 MCH-T3（向量 count 489、0xC88A40 一次性）。
8. **高级代码修改**：0xC88A40 是普通非虚函数，0xC85EA0 是 conn slot7；若要做运行期 hook，需按 build 131544 的地址（不要用于其它版本未经验证）。NDF 数据层无合法改法。

---

## 8. 坑

1. `schema_reference.json` 没有本类 ≠ 类不存在；它是 10 个 0 属性类之一，`class_schema_all` / `schema_classes` / CLAS[237] 都能证明。
2. `key_fields=[]` 是完整覆盖 0/0；不要为凑数把 conn 的 3 个字段列进来。
3. 本类 vs `TMissileCarriageConnoisseur`（class 144，489 实例，3 属性）是两回事；它也不是 `TMissileCarriageModuleDescriptor`（class 114）或 `TMissileCarriageWeaponInfo`（class 179）。
4. NDF 0 入 0 出、无 EXPR、无名字 → 单位页 / 引用导航 / 按名查找到不了它，不是坏档。
5. 唯一实例 + TSingleton：不要 clone（构造器写全局 0x0204BFA4）；不要删除或移出 TOPO（启动路径不判空）。历史 11 层都只有 1 个。
6. 不要误以为必须给每个单位挂 handler；它不参与 Modules。NDF 里也没有任何模块指向它。
7. 不要把 `0x0204BFA4`（实例）和 `0x0204D75C`（类描述符）混用；slot2 返回后者。
8. EXE 的 +0x1C/+0x24/+0x28/+0x2C 是 runtime 状态，不是 NDF 字段，不能编辑。
9. `ForbiddenPrefixes` 是 `TMissileCarriageConnoisseur` 的运行期反射属性（+0x20，NDF schema 没有）；它不是 handler 的属性，不要往 NDF 里写它。
10. 0xC88A40 对三个 Pylon 子集的判空不一致：Default (+0xC) 不判空，Pod/Bomb 判空；不要把 DefaultPylonSet 置空。
11. 相邻 #113372→#113373 不是语义；老层 48574 的下一个对象是 `TFloatArmeArmureContainer`。
12. 它没有 per-frame/gameplay 业务消费者（9 处直接引用全部枚举）；不要写成“逐帧驱动可见导弹”。
13. 它和 `TDepictionMissileSelector` / `TResourceAnimationMapHolder` / `TMultipleResourceAnimationMapHolder` 没有任何引用或静态代码关系。
14. xref pickle 只收录 ≤0x02000000 的地址，0x0204BFA4 / 0x0204D75C 不在里面；用 imm32 扫描补。不要因为 pickle 查不到就判“没人用”。
15. 地址/ID 是 build 131544 的；历史层对象 id 不同（102724 … 108051 … 113372）。旧版本的 EXE vtable/ctor 地址未验证。
16. `/unit` 页不显示它：无 EXPR/无名字/无引用，非单位模块；要查看用类/对象表。

---

## 9. 测试规格（全部 not_run）

> 不启动游戏、不改正式档；由 lead 的统一测试通道在隔离副本 / 一次性副本上执行。每组都备份 everything.ndfbin；改前记录 hash；改后回读验证。

### MCH-T1 — 移出 TOPO / 删除对象（P0）
**what**：独立副本只从 TOPO 删掉 `#113372` 条目（保留对象记录），另做一份删除对象（如工具支持重排 id）；正常进游戏到需加载 MissileCarriage 的场景。
**result（预期判读）**：not_run。启动于 0xBE4BA2/0xBE4DDF 附近空指针崩 → NDF 顶层对象是单例创建来源，不能动；仍正常 → 引擎由类描述符/全局自动创建，TOPO 只是登记；仅外观异常无崩 → 单例存在但 conn 未注册/未初始化。

### MCH-T2 — clone 第二实例（P1）
**what**：独立副本用 `core.ndf_build.clone_object(#113372)` 克隆一个 top 的 0 属性同 class 对象（不改原对象），进游戏。
**result**：not_run。崩/报重复单例 → 必须唯一；无异常 → 通用 loader 允许第二个空对象，但 ctor 可能重写 [0x0204BFA4]，需再测哪个生效。

### MCH-T3 — 动态观察 apply 与 0xC88A40（P0）
**what**：只读调试器断 0xC85EA0 / 0xC88A40 / 0xC890A0；进有导弹挂载的关卡，读 `[0x0204BFA4]+0x28` 的 count（期望 489）与 +0xDC 标志；检查 0xC88A40 是否只实质跑一次。
**result**：not_run。count == 489 且 0xC88A40 只实质执行一次 → 注册表/一次性设计被动态证实；count < 489 → 部分 conn 没有 apply（需查 TOPO/加载筛选）；未命中 0xC88A40 → 路径或版本不同。

### MCH-T4 — 去掉一个 conn 的启用（P1）
**what**：独立副本删 A-10 #20557 的 MissileCarriage 模块项（或去掉 selector Default #45204、保留 conn #56845 对象）；看 A-10 挂架/可见导弹是否消失，handler count 是否变为 488（断点看 0xC85EA0 是否跳过）。
**result**：not_run。若外观消失且 count 488 → 注册来自 conn apply；若模块禁用后仍注册 → apply 可能对 TOPO conn 自动跑，说明与模块启用与否无关。

### MCH-T5 — 新增 conn 自动注册（P1）
**what**：按 TMissileCarriageConnoisseur 深档克隆整条链并确保新 conn top=True，不手动克隆 handler；启动后看新挂载外观是否正常，断 0xC88A40 看向量是否变为 490。
**result**：not_run。新 conn 自动进向量并完成初始化 → 不需要手动 clone handler；未进向量 → 新链加载/apply 条件不同，需补 TOPO 或重查加载路径。

### MCH-T6 — 清空 DefaultPylonSet（P1）
**what**：克隆某个 conn 用的 TMultiPylonSet，只清空 `DefaultPylonSet` (+0xC) 并让 conn.PylonSet 指向克隆；另做清空 Pod/Bomb 的对照。观察是否在 0xC88F20 空指针崩。
**result**：not_run。清 Default 崩、清 Pod/Bomb 不崩 → 与静态代码的非对称判空一致；都不崩/都崩 → 还有其它 null 处理/调用顺序需重审。

### MCH-T7 — 一次性标志与跨场景重入（P2）
**what**：断点查看 0xC88A40 首次执行后 handler+0x2C 是否为 1；不重启进程切回菜单/进第二场战斗，确认是否再次调用、是否立即返回；确认新会话的 conn 是否已烘焙。
**result**：not_run。再次调用直接返回 → 进程级一次性，跨场景复用；第二次重新构造/重置 flag → 每场独立初始化，需查 NDF reload。

### MCH-T8 — ForbiddenPrefixes 能否 NDF 驱动（P2）
**what**：只读调试器看 conn+0x20 的运行时是否恒空；隔离副本试图给 conn 添加 ForbiddenPrefixes（若 schema 工具允许），看是否被拒绝或生效。**不要写正式档。**
**result**：not_run。NDF 报未知属性或加载忽略 → 该字段不在 schema，不能数据驱动（本轮建议结论）；+0x20 非空并影响过滤 → 存在未解析的填充/序列化路径，再研究属性类型。

---

## 10. 未确定 / open questions

1. **NDF #113372 ↔ C++ 单例的实例化入口**未逐指令定位：通用 top-level loader 按类描述符 ctor 回调 0xC8A140 创建？还是 0xC8B850 类注册块 eager 创建？删掉/移出 TOPO 的真实结果未测（MCH-T1）。
2. **0xC88A40 两条调用路径**（[0x0202CFA8]+0x14 == 1 / == 2）各自对应什么模式或阶段？跨模式、重载、第二场战斗是否重跑（MCH-T7）。
3. **0xC890A0 的 0x2C 字节记录**具体字段布局、0xC88F20 的 `(index, template)` 映射语义、0xC88830 中 ForbiddenPrefixes 的精确匹配规则，均只到“读了哪些字段/调了哪些 helper”层，未全部命名。
4. **489 个 conn 是否都在运行期 apply 并最终 count==489**：静态机制 + 数量支持；未动态验证（MCH-T3）。
5. **TOPO 的原因**：conn 489/489、handler 1/1 都 top=True；“top 才被 apply 轮询 → conn 注册进 handler”是候选解释，但没有找到轮询 TOPO 的代码。若成立，漏 TOPO 的克隆 conn 不仅外观缺失，还不注册（MCH-T5）。
6. **三个 Pylon 子集的非对称判空**（Default 不判、Pod/Bomb 判）是否只是原版 7/7 全填的优化；清空 Default 的后果未测（MCH-T6）。
7. **ForbiddenPrefixes**（运行时 +0x20，属性注册名 0x19C368C）是什么？像字符串前缀过滤（0xC88830 有逐项比较），NDF schema 未声明、489 个 conn 都没写；是脚本/代码填的、历史遗留、还是编辑器专用？ 
8. **为什么 PylonSet 运行时偏移是 +0xD8**（MeshDescriptor +0xC / WeaponInfos +0x10 / ForbiddenPrefixes +0x20）？字段历史布局？dump/改内存时要按 +0xD8 找，不能按 NDF 顺序猜。
9. **为什么两边 boot 路径都要 call 0xC88A40**（0xBE4BA8 / 0xBE4DE5）？是军械库/战斗两种状态各自首次进入都可能触发，还是互斥路径保证只一次？flag 只置 1 不重置；跨模式后新增的 conn 是否已烘焙未测。
10. **是否存在没枚举到的间接访问**（通过单例链表 0x1FDE6FC 遍历、或从 vector 被别处复制）？本轮只扫了 `[0x0204BFA4]` 的直接 imm32 引用（9 处）。
11. **向量不做缩容**：conn 析构把槽置 0；大量动态删除/重载后，count 仍原值、遍历跳过 NULL。内存/性能、重载 NDF 后是否会重复 append 未测。
12. **TSingleton<...> 模板的 $0A@（第 2 参数 0）与 Meta 命名空间、TSingletonBase 析构/初始化顺序**意味着什么；RTTI 只能看到名字，未从源码级确认。
13. **0xC8B850 → 0xC84D40 的 binder 包装**（0x56D3C0，回调 0x4DC620 = `ret` 空函数）注册了什么？是属性表/拷贝构造/脚本绑定，还是占位？它是否决定本类在反射编辑器中的可见性未知。
14. **为什么只有类注册字符串 0x19C3914 出现、没有以类名做脚本/Lua 绑定的引用**？本类是否仅原生 C++ 可访问、无法通过脚本/控制台触达？
15. **版本差异**：所有地址都是 131544（SHA-256 fe70…ecde）；别的 EXE 版本中 vtable/ctor 段是否偏移一致未验证。历史层只验证了 NDF 侧 1 个实例不变。
16. **8/11 层 handler id 紧邻 max conn，3 个最老层不是**：是导出顺序偶然，还是早期 conn 分布不同？不影响语义，但说明不能用相邻 id 找关系。

---

## 11. 证据 / 来源 / 复核

### 11.1 关键计数与来源

- **schema / 类**：`schema_reference.json` 365 键无本类；`class_schema_all.json` `classes.TMissileCarriageConnoisseurHandler = {objects:1, property_count:0, properties:{}}`；`schema_classes.json`（375 名单，下标 201）含本类；`everything.ndfbin` CLAS[237]；PROP class_id 237 行数 0；`docs/UNIT_SCHEMA.md` 无本类行。
- **对象**：126,019 对象 / 375 类 / 1,996 属性 / 30,258 top / 30,362 STRG / 16,219 TRAN；#113372 top=True、props=[]、8 B `ed 000000 abababab`、offset 0x1076111、TOPO 0-based 23910；无名字；EXPR 0/15,874；IMPR 0。
- **全图引用**：126,019 对象、385,812 条 ObjectReference，入 0 / 出 0。
- **包**：`_ndfL_131544.orig` 2,664 ndfbin、297,026 对象、0 失败、仅 everything 1 个；11 个历史层 2,664×11 文件、3,196,284 对象、每层 1 个 top/0 属性。
- **T-34**：#19914 的 OREF BFS = 295 对象，不含 #113372；editor project 无。
- **相邻样本**：#113417 Unit_Mirage_IIIE2Z_SA → Modules[19] #113423 → #113431 → #113373；主模板 #113433 → #113445 → #113373；#113374/#113375/#113376 为 conn 的子对象。
- **EXE**：RTTI 行 8588–8589；COL 0x1BC39AC；vtable 0x19C3478（10 槽）；builder 0xC84D40 / 类描述符全局 0x0204D75C / 类名 0x19C3914 / ctor 0xC8A140 / 实例全局 0x0204BFA4；conn apply 0xC85EA0；conn dtor 0xC7E280；一次性初始化 0xC88A40（callers 0xBE4BA8/0xBE4DE5）；子初始化 0xC88F20 / 0xC890A0；属性偏移注册 0xC8BAC0–0xC8BB2E（Mesh +0xC、WeaponInfos +0x10、ForbiddenPrefixes +0x20、PylonSet +0xD8）；TMultiPylonSet 注册 0xC8C080（Default +0xC、Pod +0x10、Bomb +0x14）。
- **旧资料**：`archive/shelved/bigmek_data/schema/component_audit.json` 本类 `count 1 / sample_ids [113372] / prop_count 0 / zh_class 导弹识别器处理器`；`class_schema_all.json` objects 1 / property_count 0；旧深档 `TMissileCarriageModuleDescriptor.md:57` “0 属性、0 引用边（NDF 里只是存在）”——NDF 部分对，运行期并非只是存在。

### 11.2 关键命令 / 复核

```powershell
$py = "C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
# 数据 / 唯一对象
& $py core\ndf.py data\ndf\everything.ndfbin objects TMissileCarriageConnoisseurHandler
& $py core\ndf_explore.py class-objs TMissileCarriageConnoisseurHandler --limit 5
# 自写只读脚本（本轮在 %TEMP% 中，不入库）：
#   - everything 全量 OREF 递归（List/MapList/Map key+value）→ 385,812 条边；#113372 入 0 出 0
#   - EXPR ReferenceTree 遍历 → 15,877 节点 / 15,874 唯一非空路径；0 命中 #113372
#   - 全包 / 11 个历史层：edat 读 _ndfL_*.orig 全部 ndfbin → ndf.Ndf 解析计数
#   - T-34 #19914 全 OREF BFS = 295 对象
#   - 原版 EXE：pefile + capstone 读 RTTI/COL/vtable/ctor/寄存器交叉引用；
#     imm32 扫描补 re_xrefs.pkl 不覆盖的 >0x02000000 全局
```

### 11.3 来源清单（详见 JSON 的 `sources`）

- `docs/modules/DEEP_PLAN.md` §2/§3；`docs/modules/DEEP_ERRATA.md` E-001；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4 / §6；`docs/UNIT_AUTHORING_GUIDE.md` §3.2–3.4；`docs/modules/00-overview.md`；`docs/modules/01-weapons.md`；`docs/modules/03-visual.md`。
- 深档：`TMissileCarriageConnoisseur`、`TMissileCarriageModuleDescriptor`、`TMissileCarriageWeaponInfo`、`TMissileCarriageSubDepictionGenerator`、`TMissileCarriageSubDepictionMissileInfo`、`TDepictionMissileSelector`、`TResourceAnimationMapHolder`、`TMultipleResourceAnimationMapHolder`、`TBaseClass`、`TDebugDepictionSelector`、`TCosmeticSetToPoseOperatorDesc`、`TModernWarfareResourcesAccesser`。
- 逆向：`archive/shelved/reverse_engineering/re_rtti.txt`、`re_xrefs.pkl`、`re_pe.py`；`data/orig/WarGame3.exe.orig`（与已安装 EXE 同 hash）；capstone 5.0.7 + pefile。
- 社区 / 仓库：`archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h` L225–237、`GraphEquivalence.h` L486–548（只处理 TMissileCarriageConnoisseur 字段，未提 handler）；`archive/research/rd_mod-src` 的 J-20 / MissileCarriage 日志与 `DATA_MODEL.md`、`tank_model_creation.md`；[Steam 'help for modding'](https://steamcommunity.com/app/251060/discussions/0/558752450924292432/)（只到 MissileCarriage→Connoisseur→WeaponInfos，无 handler）；[TK3600 cheat sheet](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（未提 handler）。
- **查过但没找到**：`web_search` 用 `"MissileCarriageConnoisseur"`、`"ConnoisseurHandler" Wargame`、`TMissileCarriageConnoisseur`（2026-12-22）没有专门讲 handler 的社区页；WGRD Mod Toolkit 的 parameters 文档 grep `Connoisseur|MissileCarriage` 无相关条目；`archive/research` 除上述文件外无 handler 提及。
