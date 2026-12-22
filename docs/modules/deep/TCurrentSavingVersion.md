# TCurrentSavingVersion · 当前保存版本号（全局保存版本常量单例）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-currentsavever` · 状态 **needs_test** · 置信度 **确定**（数据面与 EXE 只读静态均为确定；改值后的运行期后果未实测）
>
> 机器可读版：[`data/modules/deep/TCurrentSavingVersion.json`](../../../data/modules/deep/TCurrentSavingVersion.json)。数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…ddc2c8`，Build 131544；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top / 15,874 EXPR）；EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785…ecde`，imagebase `0x400000`，与安装目录的 `WarGame3.exe` 同哈希）。**本次没有启动游戏、没有修改 NDF 或任何游戏文件。**

## 0. 一句话

**全库第一个类、第一个属性、第一个对象 #0** 的**全局常量单例**：只有一个 `UInt32 VersionNum = 32`；0 条 ObjectReference 入边、0 条出边，没有调试名；靠顶层登记 + EXPR 名 `$/GFX/Everything/CurrentSavingVersion` 暴露。EXE 静态里它是 `IA::Eugen::SavingSystem` 的 native 类 `TCurrentSavingVersion`：vtable slot 7 的 `apply`（`0xB5CED0`）把 `VersionNum` 写进全局 **`0x1DB5440`**（`.data` 初值 1，NDF 载入后覆盖为 32）；保存系统在 14+2 个读点把它作为版本参数送进 `0xB5B630` / `0xB5B520` 的 chunk 头写入 helper（写 u32 版本 + 1 字节 0），因此它就是**当前保存（chunk）格式的版本号**，不是游戏构建号。

```text
NDF:  n.classes[0]  TCurrentSavingVersion
      n.properties[0] VersionNum  (prop_id 0, UInt32, class_id 0)
      n.objects[0]  #0   top=True   OBJE offset 40
          VersionNum = 32          0 个 ObjectReference 入 / 0 出
          EXPR: $/GFX/Everything/CurrentSavingVersion
          source: GameData:/System/CurrentSavingVersion.ndf
                  → cluster.ndfbin TNDFTransaction #52 → GFX/Everything.NdfBin

EXE:  RTTI TD 0x1EC0EE8 · COL 0x1BACD9C · vtable 0x19B0330（指针 0x19B0334）
      slot 7 = 0xB5CED0 (apply):  mov eax,[esi+0xC]; mov [0x1DB5440],eax
      全局 0x1DB5440（.data 初值 = 1）
          → 14 个 push 读点 → 0xB5B630（写 u32 版本 + 1 字节 0）
          →  2 个 push 读点 → 0xB5B520（同构变体，writer vtable+4）
          →  2 个内联 mov（0xB05F16 → 保存对象 +0x4C；0xB5D3A9 → 临时头对象 +4）
```

---

## 1. 数据事实速览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TCurrentSavingVersion`（当前保存版本号） | `data/reports/schema_reference.json` L2–L19；`docs/UNIT_SCHEMA.md` L490 |
| class_id / class 索引 | **0** / `n.classes[0]`（375 类里第 1 个） | `core/ndf.py` 只读重算；CLAS 起始 `15 00 00 00` + 类名 |
| 声明属性 | **1**：`VersionNum`（prop_id **0**，`n.properties[0]`） | PROP 起始 `0a 00 00 00` + `VersionNum` + class_id 0 |
| 类型 | **UInt32**（`0x03`） | `class_schema_all.json` L2791；`schema_reference.json` |
| 实例 | **1**：`#0`（OBJE offset **40 = 0x28**），top=True，无 ClassNameForDebug / _ShortDatabaseName / DescriptorId / InitStage | `core/ndf.py` |
| 填充 | **1/1**（used=1 / total=1 / fill=1.0） | `schema_reference.json` |
| 值 | **32**（0x20；原生小端 `20 00 00 00`） | `core/ndf.py` 直读 |
| top-level | **True**（`n.top_objects` 的 30,258 个之一，min id=0） | TOPO 集合 |
| EXPR 导出 | **1 条**：`$/GFX/Everything/CurrentSavingVersion`（15,874 条唯一路径之一，也是遍历到的第一个节点） | EXPR 树（`%TEMP%\currentsavever\analyze.py`） |
| ObjectReference | **出 0 / 入 0**（全库 126,019 对象递归扫 List / MapList / Map：385,812 条边 / 120,572 个不同目标） | §3.1 |
| 全 VFS | 12,093 个 `.ndfbin` 全扫；类名/字段名只在 `pc\ndf\patchable\gfx\everything.ndfbin`；`ia\cluster.ndfbin` 只有源路径串 | `data/reports/vfs_index.json` + 全扫 |
| 源 NDF 文件 | `GameData:/System/CurrentSavingVersion.ndf`（源文件不在 VFS；只由 cluster 事务引用） | §3.3 |
| T-34 | **不在** T-34 #19914 的闭包；单位/模块链不可达（0 入边） | §3.2 |
| 历史值 | **11 个历史 NDF 层全是 32**（build 48574→131544） | §2.4 |
| 作用域（静态） | **全局**：已见 14+2 个调用点把该全局版本送进 SavingSystem 的 chunk 头 helper；无 per-unit / per-save 分流。具体影响的存档类型未测 | §4 |

**schema_reference 的自动直译**是「版本数量（直译）」——拆词直译，不是语义。本档按类名与 EXE 用法修正为「**当前保存版本号**」。

---

## 2. 唯一实例与字段

### 2.1 字段全表（全部声明属性）

| prop_id | 属性 | NDF 类型 | native 偏移 | 原值 | 原始字节 | 语义（本档读法） |
|---:|---|---|---|---:|---|---|
| 0 | `VersionNum` | UInt32 | `+0x0C` | **32** | `20 00 00 00` | 当前保存版本号（chunk 头版本） |

- 本类**只声明这一个**属性；实例也只有这一个 prop（1/1）。没有 `ObjectReference`、没有容器字段、没有名字字段。
- 类型 `UInt32`：无换算、无小数；schema_reference 的 `samples` 只有 `"32"`。

### 2.2 唯一实例原样字节

```text
OBJE 偏移 40 (0x28):
00 00 00 00 | 00 00 00 00 | 03 00 00 00 | 20 00 00 00 | ab ab ab ab
class_id=0   prop_id=0      type=3 UInt32  value=32      END_MARK
（紧接着 01 00 00 00 就是下一个对象 #1 的 class_id = 1 = TAirplaneConstantesModernWarfareDescriptor）
```

- `#0` 对象属性数 = 1；`top=True`；没有 ClassNameForDebug、_ShortDatabaseName、DescriptorId、InitStage；这些名字在 STRG 里都查不到（类名在 CLAS、字段名在 PROP）。
- 值读法：`n.objects[0].props[0]` → `(0, Value(type=3, value=32))`；`ndf_explore.py class-objs TCurrentSavingVersion` 只打印 `#0`。

### 2.3 全库分布

- `n.objects` 中 `class_id == 0` 的恰 1 个，且 id 就是 0；没有第二个实例，非 top 实例 0 个。
- 全部声明属性填充：`VersionNum` 1/1；实例填充 1/1；没有空对象；没有默认缺失。
- 没有对象引用它，也没有任何「共享子对象」——它本身是唯一、孤立的叶子常量。

### 2.4 历史层（`data/orig/_ndfL_*.orig`）

从 11 个历史 NDF 层里抽出各自的 `pc\ndf\patchable\gfx\everything.ndfbin`，用 `core/ndf.py` 重读：

| 层（build） | 总对象 | 本类 class 索引 | 本类实例 | top | VersionNum |
|---|---:|---:|---|---|---:|
| 48574 | 115,093 | 0 | 1（#0） | True | **32** |
| 49125 | 115,093 | 0 | 1（#0） | True | **32** |
| 49964 | 115,093 | 0 | 1（#0） | True | **32** |
| 58710 | 120,313 | 0 | 1（#0） | True | **32** |
| 59095 | 120,514 | 0 | 1（#0） | True | **32** |
| 59638 | 120,516 | 0 | 1（#0） | True | **32** |
| 68335 | 120,516 | 0 | 1（#0） | True | **32** |
| 72352 | 120,516 | 0 | 1（#0） | True | **32** |
| 116084 | 120,516 | 0 | 1（#0） | True | **32** |
| 130278 | 126,019 | 0 | 1（#0） | True | **32** |
| 131544（当前） | 126,019 | 0 | 1（#0） | True | **32** |

→ 对象数从 115,093 到 126,019 变化，但本类始终是 class 0 / 唯一对象 #0 / top / 32。**32 在本作可用历史里没有变过**（不要期待它是可变的“补丁版本”）。

---

## 3. 引用关系与登记方式

### 3.1 0 条出边 / 0 条入边

- 只声明一个标量属性 → 出边 **0**。
- 对全库 126,019 个对象的所有属性做递归 ObjectReference 扫描（含 List / MapList / Map 内部）：**指向 #0 的边 0 条**；全库 385,812 条边、120,572 个不同目标里没有 #0。
- 因此它不在任何单位/模块闭包里；从 T-34 #19914 走对象图永远到不了 #0。

### 3.2 靠 TOPO + EXPR 登记

- **TOPO**：`0 in n.top_objects`，是 30,258 个顶层对象之一（`min(top_objects)=0`）。
- **EXPR**：EXPR 树遍历出 15,874 条路径、15,874 个不同目标（0 碰撞）；指向 #0 的唯一路径是 **`$/GFX/Everything/CurrentSavingVersion`**，它也是遍历到的第一个带 oid 节点。
- **入口未证**：EXE 里没有 `$/GFX/Everything/CurrentSavingVersion` 或 `CurrentSavingVersion.ndf` 字符串（只有 `CurrentSavingVersion` 类名与 RTTI 名）；`0xB5CED0` 是 vtable slot 7，没找到直接 `call` 它的指令（是间接调用）。所以具体是「NDF 载入后对全部 top-level 对象调 apply」还是「按 EXPR 名查找」没有实锤。能确定的只是：**0 条 NDF 引用 + 顶层 + EXPR 路径 = 它的暴露方式**。

### 3.3 来源文件与 cluster 事务（全 VFS 扫描发现）

全 VFS 的 12,093 个 `.ndfbin` 里：
- `pc\ndf\patchable\gfx\everything.ndfbin`：含类名 `TCurrentSavingVersion` 与字段名 `VersionNum`（即本类唯一编译位置）；
- `pc\ndf\patchable\ia\cluster.ndfbin`：只在 STRG #111 出现 `GameData:/System/CurrentSavingVersion.ndf` 这个**路径字符串**，不是第二个实例。

该字符串的父对象是 `TNDFTransactionFileList #67.Files`（唯一一项，TableStringFile），被 `TNDFTransaction #52.NdfTransactionFileListList[1]` 引用：

| 字段 | 值 |
|---|---|
| #52 BaseName | `Patchable/GFX/Everything` |
| #52 NameSpace | `GFX/Everything` |
| #52 ExplicitImportedNamespaces | 14 项（`GFX/Visibility`、`M3D/Scene`、`M3D/Shader`、`M3D/Fonts`、`M3D/System`、`GraphicOption` …） |
| #52 UsingNamespaces | `['System/EvaluableIntrinsics']` |
| #52 StripPrivateRootObjects / DebugInfo | True / True |
| #52 FillResourceListOutputFileName | `GFX/Everything.NdfBin` |
| #52 的源文件清单（35 个 file list 中） | #66 = `CommonData:/System/Globals.ndf` + `GameData:/System/Globals.ndf`；**#67 = `GameData:/System/CurrentSavingVersion.ndf`（唯一项）**；#68 = `TemplateTexture.ndf` + `LocalisationConstantes.ndf`；#69 = `Enumerations.ndf`；#70 = `ConstantsUsedInGenerated.ndf`；#71 = `FlagList.ndf` … |

→ 解释了两件事：为什么源文件叫 `System/CurrentSavingVersion.ndf` 却出现在 `GFX/Everything` 的编译产物里；以及为什么 EXPR 路径是 `$/GFX/Everything/CurrentSavingVersion`。VFS（31,263 文件）里 **0 个 `.ndf` 源文件**——源 NDF 没有打进包，只有编译结果。

### 3.4 T-34 / 单位链

- T-34 #19914 的闭包与本类交集 0；本类 0 入边，根本不在任何单位图里。
- `/unit`、`nest_graph` 从 T-34 走不到；只能按 `class-objs TCurrentSavingVersion` 或 id 0 打开。

### 3.5 容易混淆的同类名 / 同名字段（都不是本类）

| 名称 | 是什么 | 为什么不是 |
|---|---|---|
| `TAirplaneConstantesModernWarfareDescriptor #1` | class 索引 1 的另一个顶层常量单例 | 同模式（top / 0 引用 / EXPR / slot 7 apply 写全局），不同类、不同字段 |
| `TModernWarfareArrivalFormationConstantes #2`、`TFormationConstantes #3` | 相邻顶层常量 | 同上 |
| 回放 JSON 的 `"Version":"131544"` | 构建号（build id） | 本字段是 32；不是构建号 |
| 本地回放容器头 `ESAV` + 版本 `1`（实测 `.wargamerpl2`） | 回放/存档容器层版本 | 不是同一个版本字段 |
| `TAcknowHQIntelDescriptor.Version`（prop 165）、`TAcknowUnitDescriptor.Version`（prop 182）、`TGdcFastAccessKey.Version`（prop 1627） | 三个不相干的同名 `Version` 属性 | 类名/语义都不同 |
| `TWargameDeckEndOfMissionRules.TransportsNotToSave`（prop 1928） | 名字里含 Save 的 Bool | 与 SavingSystem 无关 |

全库仅 `TCurrentSavingVersion` 一个类名带 Version/Saving/Save。

---

## 4. EXE 只读静态证据（pefile + capstone，未运行）

### 4.1 RTTI、继承与 vtable

- **TypeDescriptor** 0x1EC0EE8（name 0x1EC0EF0 = `.?AVTCurrentSavingVersion@IA@Eugen@@`）；**COL** 0x1BACD9C；**CHD** 0x1BACDB0（attributes=1，numBaseClasses=7，baseArray=0x1BACDC0）。
- 7 个基类（由浅到深）：`TCurrentSavingVersion` → `RTTI::TBaseClass` → `RTTI::TAbstractBaseClass` → `RTTI::TWeakAndRefCountableWithVirtualDestructor` → `TWeakAndRefCountable` → `TSafeCountable` → `RTTI::TClassWithVirtualDestructor`。后 6 个是通用「可反射、引用计数、虚析构」Native 对象层次 → 它是普通 native NDF 对象，不是 descriptor/module。
- **vtable 0x19B0330**（vtable 指针 = 0x19B0334；首项 COL 0x1BACD9C，后面 10 个函数）：

| slot | 地址 | 备注 |
|---:|---|---|
| 0 | 0xB5C030 | 析构（检查删除标志、归还类分配器） |
| 1 | 0x5690B0 | 通用接口函数（大函数，未展开） |
| 2 | 0xB603B0 | `mov eax,[0x204A3F0]; ret` → 返回类信息 |
| 3 | 0x557690 | 通用接口函数 |
| 4 | 0x55AB50 | 通用接口函数 |
| 5 | 0x55AC80 | 通用接口函数 |
| 6 | 0x530B30 | `mov eax,ecx; ret` |
| **7** | **0xB5CED0** | **apply：读 +0x0C → 写全局 0x1DB5440** |
| 8 | 0x55D5D0 | `or byte ptr [ecx+8], 2; ret 4` |
| 9 | 0x563B90 | 通用接口函数 |

### 4.2 类注册、工厂、字段偏移

- **类注册 0xB5CB50**（wrapper 0xB5EDE0 调用）：`0x529250` 分配 0xAC 字节类信息 → `0x54F140(classmgr=[0x2011CD4], factory=0xB5DE20, name=0x19B038C "TCurrentSavingVersion", size=0x10, flag=0)` → 结果存 **[0x204A3F0]**；随后 `0x56D3C0` 以回调 0xB5EEA0 注册字段。
- **字段注册 0xB5EEA0**：`push 0xC`（native 偏移）、`push 0`、`push 0x19B03A4 "VersionNum"`、`call 0x5447E0`（UInt32 binder，见 `TMouseCursorAnimation.md` L260 同址）→ `call 0x5658A0` 把属性加到 [0x204A3F0]。
- **工厂 0xB5DE20**：`push 0x10` → `call 0x556F90`（classinfo,[0x204A3F0]）→ 分配 16 字节 → `0x54EC90` 基类构造 → `[esi]=0x19B0334`（vtable 指针）→ `[esi+0xC]=0` → 返回。
  - 因此 native 布局：`+0x00` vptr、`+0x0C` VersionNum、对象大小 0x10；+4/+8 属基类/系统状态，不是 NDF 属性。
- **类名/属性名/源文件串**：`TCurrentSavingVersion` VA 0x19B038C；`VersionNum` VA 0x19B03A4；`SavingSystemFreeList` VA 0x19B03B4；源文件路径 `C:\Repos1\wargame3\Slayer\Code\Eugen\CPP\EugIA_Common\SavingSystem.cpp` 在 VA 0x19B0818。命名空间 `IA::Eugen`。

### 4.3 apply 与全局

```asm
0xB5CED0 (slot 7):
    push esi
    push [esp+8]
    mov  esi, ecx
    call 0x55D190            ; 基类 apply/base 调用（未深究）
    mov  eax, [esi+0x0C]     ; VersionNum
    mov  [0x1DB5440], eax    ; 全局「当前保存版本」= 32
    pop  esi
    ret  4
```

- 全局 **0x1DB5440**：VA 0x1DB5440 → RVA 0x19B5440 → 文件偏移 **0x19B4840**，初值 `01 00 00 00`（**1**）。NDF 的 apply 把 32 写进去；若 apply 没跑到，值会回落到 1。
- 直接 4 字节 xref 含 26 个地址命中：**1 个写**（apply 的 `mov [0x1DB5440],eax`）、**18 个真读**、**7 个是别的指令（xor/inc）里的字节误匹配**（不是操作数）。18 个真读：
  - **14 个** `push dword ptr [0x1DB5440]` 之后 `call 0xB5B630`：0x9CCF83、0xA32BAC、0xA4E7CA、0xA56DBC、0xA750AC、0xA75130、0xB09381、0xB53FE5、0xB7D56D、0xD80E92、0xD82AEE、0xD86099、0x106526B、0x10AD834
  - **2 个** `push dword ptr [0x1DB5440]` 之后 `call 0xB5B520`：0xB3427D、0xB34655
  - **2 个** 内联 `mov`：0xB05F16（`mov eax,[0x1DB5440]; mov [esi+0x4C],eax`，保存对象构造时）、0xB5D3A9（`mov eax,[0x1DB5440]; ... mov [ebp+0x20],eax`，构造 vtable 0x19B0360 的临时头对象）

### 4.4 版本值怎么写进 chunk 头

`0xB5B630` 是一个版本头写入 helper（`this` = 临时对象）：

```text
0xB5B630(this, writer, version, extra):
  this->vtable = 0x19B0360
  this+4  = version          ← 调用点传入 push [0x1DB5440]
  this+8  = 0
  this+0xC = extra
  this+0x10 = writer
  writer->vtable+0x1C(4, &this+4)   ; 写 4 字节 = 版本
  writer->vtable+0x1C(1, &this+8)   ; 写 1 字节 0
```

- `0xB5B520` 是同构变体（vtable 0x19B0370，writer 用 vtable+4）。
- 它们被保存/序列化函数大量调用；对应到调用点，就是把 **32** 作为**版本**写进 chunk 头。
- `0xB5D3A9` 的内联写法完全等价：vtable 0x19B0360、`+4=0x1DB5440`、`+8=0`、`+0xC=[0x204A408]`、`+0x10=writer`，再写 4 字节 + 1 字节 0。
- **静态结论**：`VersionNum` 是「当前保存版本」的 NDF 配置源；改它=改所有 chunk 头里的版本字段。**运行期结论未测**：读档侧是否比较/拒绝、哪些存档类型（战役存档/自动存档/回放）会用到这些写点，未证。

### 4.5 负结果 / 边界

- EXE 里没有 `$/GFX/Everything/CurrentSavingVersion`、`CurrentSavingVersion.ndf` 字符串；EXE 里的 `CurrentSavingVersion` 只有类名 0x19B038C 与 RTTI 名 0x1EC0EF0 两处，`VersionNum` 只有 0x19B03A4 一处。
- 0xB5CED0 没有直接 `call` 引用（是 vtable slot 7 间接调用）。
- 没找到 `cmp` 全局 0x1DB5440 的直接比较指令（不排除读档走 helper 间接比较）。
- `.data` 的 1 是 NDF 未 apply 时的默认，不是原版数据值。

---

## 5. 它在游戏里做什么（语义判定）

按「类名 + EXE 静态」能确定到如下程度：

1. `TCurrentSavingVersion` 是 `IA::Eugen::SavingSystem`（`SavingSystem.cpp`）的 native NDF 对象。NDF 中它只有一个 UInt32，值 32，顶层，EXPR 名 `CurrentSavingVersion`。
2. 它的 native 唯一字段 `VersionNum`（+0x0C）在 apply 时被写入全局 `0x1DB5440`。
3. 保存系统的 chunk 头写入 helper 在至少 14+2 个调用点把这个全局作为 `version` 参数，写成 4 字节版本 + 1 字节 0。
4. 因此它最合理的语义是：**「当前保存（存档块）格式版本号」常量**——本安装保存时写出的版本戳；不是游戏构建号（131544），不是容器层 `ESAV` 版本（1），不是逐存档字段。

尚不能确定（需要实测）：读档时它是否参与兼容性比较、改值后是拒绝旧档还是只写新戳、影响哪些存档类型。

---

## 6. 怎么用 / 怎么改

### 6.1 看

```text
python core\ndf_explore.py class-objs TCurrentSavingVersion   → 只列 #0
python core\ndf_explore.py props TCurrentSavingVersion        → VersionNum (prop_id 0)
```

或 `n.objects[0]`、`n.classes[0]`、`n.properties[0]`。**没有名字字段**，不要按 `Unit_…` / 调试名去找；`/unit` 里也找不到它。

### 6.2 改（只改 #0，先备份 everything.ndfbin）

- 字段：`VersionNum`，UInt32，4 字节，native +0x0C，NDF 原值 **32**。
- 同宽写整数即可；建议对照 32（原版）/ 33 / 31 / 0，一次只改一个；不要写 `32.0`、`"32"`、`0x20` 文本。
- 改后读回 `n.objects[0].props[0]`：type=UInt32，值符合预期。改 NDF 用现有编辑器/写工具并回读确认（NDF 严格 schema；不要加别的属性）。
- 预期生效方式：NDF 重新载入（重启游戏）后 apply 把新值写进 0x1DB5440。**未实测**。
- 不要克隆：0 入边，克隆件不会被引用、不会得到那条 EXPR 路径；要改就直接改 #0（在隔离副本里）。
- 影响范围：全局：已见 14+2 个调用点用该全局写 chunk 头版本字段（具体存档类型未测）；**不是**按单位/地图/存档的设置。改前知道这是全局改动并把原档备份。

---

## 7. 坑

1. **不是模块**：没有 ControllerName / ObjectReference，不能挂进单位/公司/任何 Modules 表；不在任何 selector 链上。
2. **0 入边 ≠ 死数据**：top=True、EXPR 路径、EXE 类注册/apply/18 个读点都在；它靠全局登记而不是对象引用。
3. **没有调试名**：只有 `#0` 或 class 枚举；`if oid:` 会把合法的 id 0 当空值（JS/Python 都踩）。
4. **它是第一个类/属性/对象**（`classes[0]` / `properties[0]` / `objects[0]`）：按索引的循环别从 1 开始、别用 0 当哨兵。
5. **全局单例**：改 #0 = 改所有新写出的存档 chunk 版本；没有 per-unit / per-save 的覆盖接口。克隆无用（0 入边）。
6. **不是构建号**：构建号 131544（回放 JSON 的 `Version`）≠ 32。也不要拿 build id 去推 32。
7. **不是容器层版本**：本地回放文件头 `ESAV` + 1 是另一层（只核了 `.wargamerpl2`）；本字段在 chunk 头写成 u32 + 1 字节 0。
8. **自动直译「版本数量」是错的**：读作「当前保存版本号」，不是数量，不做乘法/换算。
9. **11 个历史层全是 32**：别等它随补丁涨；要测试就自己改 33/31/0。
10. **VFS 只有一份**：类/字段只在 everything.ndfbin；cluster.ndfbin 只有源文件路径字符串；VFS 里没有 `.ndf` 源文件。
11. **`.data` 初值 1**：apply 未跑到时 0x1DB5440 是 1；别把 1 当原版值、也别把「apply 没生效」误判成改值成功。
12. **只能有 VersionNum**：严格 schema；UInt32 4 字节，不写浮点/字符串。
13. **native +4/+8 是基类/系统状态**：不是 NDF 属性，别用 NDF 设。
14. **改值后果未证**：32→33/31/0 可能导致旧档读不进去，也可能完全无提示；异常即回滚，别在正式存档上首测。

---

## 8. 实验规格（全部 not_run；由 lead 统一测试通道执行）

| id | 做什么 | 判据 |
|---|---|---|
| **TCSV-T1** `version-32-vs-33-save` | 备份 everything.ndfbin；隔离副本把 #0.VersionNum 32→33（原版 32 作对照）。启动后 (A) 新建战役存档/快速保存；(B) 读原版旧存档；(C) 写一次回放。看能否保存、是否提示不兼容、原版游戏能否读 33 的档、新存档头版本字段是否 32→33。 | 新写存档头版本变 33 → 证实来源；读档被拒/提示 → 证实兼容性比较；完全无差异 → 写路径版本可能不是唯一比较点，或 apply 未调用。异常即回滚。 |
| **TCSV-T2** `zero-and-boundary` | 改 0（A）、1（B）、4294967295（C），每次只改一值，保存/读档观察。若可行用调试器确认 apply 后 [0x1DB5440] 的值。 | 0/1 异常 → 有下限/范围检查；4294967295 异常 → 溢出/有符号读取。静态无范围检查证据。 |
| **TCSV-T3** `entry-top-vs-expr` | 需 EXPR/TOPO 写工具（仓库无）：从 TOPO 去掉 #0（保留 EXPR 路径）/ 反向只保留 TOPO 去 EXPR 名，分别启动看保存头版本是否回落到 .data 的 1；再 clone #0（VersionNum=77）只加 TOPO，看全局是否被 clone 覆盖。 | 仅 TOPO 有效 → 顶层枚举 apply；仅 EXPR 有效 → 按路径查找；clone 覆盖 → 枚举时多次 apply。此实验只解释入口，不是正常改法。 |
| **TCSV-T4** `which-save-kinds` | 原版 32 下分别做手动存档、自动存档、回放、profile 保存，在文件里找 chunk 头的 `20 00 00 00 00`；再用 33 副本看哪个字段变 `21`。 | 32→33 且受影响的文件类型 = 消费范围（战役存档 `.wargamesav2`? 回放 `.wargamerpl2`? 自动存档? profile?）。本机 Saved Games 只有回放/配置，无 `.wargamesav2`。 |

---

## 9. 未决问题

1. **真实入口未证**：0 条 NDF 引用；#0 在 TOPO 且有 EXPR 路径，但 EXE 无 EXPR 路径字符串，`0xB5CED0` 是 vtable slot 7 间接调用——到底是 top-level 枚举 apply 还是按 EXPR 名查表？（TCSV-T3）
2. **apply 时点**：启动载入时一次还是每次读写档时？0x1DB5440 从 `.data` 1 覆盖为 32 的调用链未追。
3. **影响哪些存档类型**：静态只看到 SavingSystem 的 chunk 头写点 18 个；具体覆盖战役存档/自动存档/回放/profile 未测（本机无 `.wargamesav2`）。
4. **读档侧是否比较**：没找到 `cmp [0x1DB5440]` 的直接指令；是否经 helper 间接比较、不等时拒绝/迁移/忽略，未证。
5. **0x204A408**（由 0xB5FC80 写、0xB5D900 读的陪伴值）是什么语义？它与 0x1DB5440 一起放在 chunk 头对象里（+0xC vs +4），未追全。
6. **32 的历史**：11 个可得的 WGRD 历史层都是 32；社区文档没查到「32 对应哪个补丁/格式」的说明。
7. **多人/在线存档或反作弊校验**是否受影响，未测。

---

## 10. 来源与查过什么

**仓库数据 / 文档**
- `docs/modules/DEEP_PLAN.md` §2（档案字段）、§3（只读子 Agent 规则）
- `data/reports/schema_reference.json` L2–L19（`TCurrentSavingVersion`：objects=1；VersionNum UInt32 used=1/total=1/fill=1.0，sample `32`，自动 meaning 「版本数量（直译）」）
- `data/schema/unit_schema/class_schema_all.json` L2791 起（objects=1, property_count=1, `VersionNum`: UInt32 ×1）
- `docs/UNIT_SCHEMA.md` L490：`| TCurrentSavingVersion | 1 | 1 | VersionNum |`
- `docs/NDF_DATA_GRAMMAR.md` §1.1–1.4（容器段、UInt32 / ObjectReference 类型、严格 schema）
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65…ddc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top / 15,874 EXPR）
- `data/reports/vfs_index.json`（31,263 文件；12,093 个 `.ndfbin`，0 个 `.ndf`）
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70…ecde`；与安装目录 exe 同哈希）；`data/orig/_ndfL_*.orig` 11 个历史 NDF 层（48574/49125/49964/58710/59095/59638/68335/72352/116084/130278/131544）
- `archive/shelved/reverse_engineering/re_rtti.txt` L7572–7576（SavingSystem 系列；`TCurrentSavingVersion` 在 L7575）
- `docs/modules/deep/TAirplaneConstantesModernWarfareDescriptor.json` / `.md`（相邻 class 1 顶层常量单例；同 top/EXPR/0 引用/vtable slot 7 apply 模式）
- 工具：`core/ndf.py`、`core/ndf_explore.py`、`core/game_data.py`、`core/edat.py`；本轮只读脚本在 `%TEMP%\currentsavever\`（`analyze.py`、`history.py`、`vfs_scan.py`、`cluster*.py`、`vtable.py`、`bases2.py`、`precision.py`、`callsmap.py`、`dis*.py`）

**社区 / 仓库文档检索（关键词都查过，未找到该类说明）**
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（12 篇）：全目录 grep `CurrentSavingVersion|SavingVersion|SaveVersion` → 0 命中；无该类说明。
- `archive/research/rd_mod-src/development/docs/*.md`（26 篇）：grep `savegame|saving system|save file|save version|SavingVersion` → 0 命中；无该类说明。
- 网络检索（2026-12-22，4 组）：`"TCurrentSavingVersion"`、`"CurrentSavingVersion" "VersionNum"`、`Wargame Red Dragon save file version 32 savegame format`、`Wargame Red Dragon saving version save compatibility patch` → 无相关命中。只有 PCGamingWiki 的存档目录页（https://www.pcgamingwiki.com/wiki/Wargame%3A_Red_Dragon），不涉及本类语义。
- 本机 `Saved Games\EugenSystems\WarGame3\`：只有 56 个 `.wargamerpl2`、2 个 `.ini`、profile 等；**没有** `.wargamesav2` 可检查。
