# TEvaluationMenaceConstantesDescriptor 深度档案 —— 威胁评估常量描述符（全局威胁圈单例）

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-22 · 作者 `deep-menaceconst` · 状态 **needs_test** · 置信度 **确定**（数据面 + EXE 只读静态确定；玩法语义是静态强推断，未实机）
>
> 机器可读版：[`data/modules/deep/TEvaluationMenaceConstantesDescriptor.json`](../../../data/modules/deep/TEvaluationMenaceConstantesDescriptor.json)。
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，375 类 / 126,019 对象 / 1,996 属性 / 30,258 top / 15,874 EXPR）；EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785…ecde`，与安装目录 `WarGame3.exe` 同哈希，imagebase `0x400000`）。**本轮只读；没有启动游戏，也没有改 NDF 或任何游戏文件。**

## 0. 一句话

**全库唯一实例 #18 的顶层全局常量单例：唯一字段 `CercleMenace = 26000.0`（Float32）；0 条 NDF 引用、0 个 ObjectReference，靠 top=True + EXPR 名 `$/GFX/Everything/EvaluationMenaceConstantes` 登记。EXE 的 vtable slot 7 `apply`（0xA97E80）把它写入全局 float `0x1DB44B8`；唯一读点 0xA9A85E 用「`CercleMenace` + 每 6 tick 刷新的 7 槽 Float 表值」作为半径，围绕单位位置做空间查询（0xAB3DB0→0xAB39F0），并把命中对象写成威胁记录、再对方向评分（0xC6A910 / 0xC6DEC0）。所以它是名副其实的「威胁圈」全局基准半径（raw 26000 ≈ 350 m），不是模块、不是分数、不是开关。**

```text
NDF:  n.classes[6]  TEvaluationMenaceConstantesDescriptor   (class_id 6)
      n.properties[42]  CercleMenace  Float32  class_id 6
      n.objects[18]  #18  top=True  OBJE offset 2821  1/1 filled
          CercleMenace = 26000.0   raw 00 20 cb 46  (0x46CB2000)
          0 个 ObjectReference 出 / 0 个入
          EXPR: $/GFX/Everything/EvaluationMenaceConstantes

EXE:  TypeDescriptor 0x1EAE6C0 · COL 0x1B9F2A0 · vtable 0x19A7FB4 (10 项)
      slot 7 = 0xA97E80 (apply):  movss xmm0,[esi+0xC];  movss [0x1DB44B8],xmm0
      全局 0x1DB44B8（.data 种子 1000.0）──唯一读点 0xA9A85E──▶ 0xA9A850
          0xA9A850(unitID) = [0x1DB44B8] + 0xC74150(unitID)
             0xC74150 → 7 槽 Float 表 0x204D504[ [unit+0xE4] ]
          唯一调用 0xC6AE9D（函数 0xC6AC30）
              → 0xAB3DB0 → 0xAB39F0：以 unitObj 位置（+0x30..+0x38）为心的空间查询，radius=上式
              → 命中者过滤成 28 B 记录（0xD776C0/0xD793B0）追加到 unit 向量（指针 +0x18 / count +0x1C）
              → 0xC6A910 逐方向遍历记录做加权投影；0xC6DEC0 在 8+3 方向挑结果 → 2 个 float
              → 0xC66CB0 包装 → 0xC6C960（0xC6D557 / 0xC6D76F）→ 0xBDF190（0xBDF32C）
```

---

## 1. 数据事实速览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TEvaluationMenaceConstantesDescriptor`（威胁评估常量描述符） | [schema_reference.json](../../../data/reports/schema_reference.json) L591–605；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L494 |
| class 索引 / class_id | **6** / `n.classes[6]`（375 类里第 7 个；不是 class 1 的飞机常量） | `core/ndf.py` 只读重算 |
| 声明属性 | **1**：`CercleMenace`，prop_id **42** | PROP 段 |
| 类型 | **Float32**（`0x05`） | class_schema_all / schema_reference |
| 实例 | **1**：`#18`，OBJE offset **2821 (0x0B05)**，top=True | `core/ndf.py` |
| 填充 | **1/1**（used=1 / total=1 / fill=1.0） | schema_reference L591–605 |
| 值 | **26000.0**（raw 小端 `00 20 cb 46`，Float32 bits `0x46CB2000`） | `core/ndf.py` 直读 |
| 名字字段 | **无** ClassNameForDebug / _ShortDatabaseName / DescriptorId / InitStage | `n.objects[18].props` |
| top-level | **True**（30,258 个 top 之一；不是最小 id，前面有 #0–#17） | TOPO 集合 |
| EXPR 导出 | **1 条**：`$/GFX/Everything/EvaluationMenaceConstantes`（15,874 条唯一路径之一） | 自写 EXPR 遍历 |
| ObjectReference | **出 0 / 入 0**（全库 126,019 对象、385,812 个槽位递归扫描） | §3.1 |
| 全 VFS | 12,093 个 `.ndfbin` 全扫：**只有** `pc\ndf\patchable\gfx\everything.ndfbin` 命中类名/字段名/EXPR 名 | 自写全扫，0 错误 |
| 历史值 | 11 个 `_ndfL_*.orig` 历史层全部同值、同 class、同 #18、同 top | §2.3 |
| T-34 | **不在** Unit_T34_85M #19914 的闭包（295 对象 / 107 类，无 #18） | §3.4 |
| 原生全局 | `0x1DB44B8`（.data 种子 1000.0；apply 后 26000.0） | §4 |

**schema_reference 的自动直译是「圆圈威胁（直译）」**——只是把 `Cercle`=圆圈、`Menace`=威胁按字面拼起来，不是语义。本档按类名（EvaluationMenaceConstantes）与 EXE 消费链，读到的是 **「威胁评估用的威胁圈（基准半径）」**。旧译名「威胁描述符 / 威胁」也过简（[component_audit.json](../../../archive/shelved/bigmek_data/schema/component_audit.json) L5105–5117、L8642–8677；[zh_labels.json](../../../archive/shelved/projects/editor/zh_labels.json) L374、L1551）。

---

## 2. 唯一实例与字段

### 2.1 字段全表（全部声明属性：1/1）

| prop_id | 属性 | NDF 类型 | native 偏移 | 原值 | 原始字节（小端） | 语义（本档读法） |
|---:|---|---|---|---:|---|---|
| 42 | `CercleMenace` | Float32 | `+0x0C` | **26000.0** | `00 20 cb 46` | 威胁圈的基础半径（raw 距离；≈350 m）；全局 AI 威胁评估用 |

- 本类**只声明这一个属性**，实例也只有这一个 prop（1/1）；没有 ObjectReference、没有容器、没有名字字段。
- `schema_reference`：`used=1 / total=1 / fill=1.0 / samples=['26000.0']`。全库 1,996 个属性里**没有**其他类声明 `CercleMenace`；[TUniteBehaviourDescriptor](TUniteBehaviourDescriptor.md) 的 `ViseMenaceTimeMin/Max`、`ProbaViseMenace` 只是拼写相近（士兵瞄准动作时长/概率），与本类无引用关系。
- 旧记录：`component_audit.json` 的 `missing_props=[CercleMenace]`、`documented_props=0` 说明旧资料没有任何字段解释；`data/reports/missing_props.txt` L157 也列了 `CercleMenace`。

### 2.2 唯一实例原始记录

```text
OBJE offset 2821 (0x0B05):
06 00 00 00 | 2a 00 00 00 | 05 00 00 00 | 00 20 cb 46 | ab ab ab ab
class_id=6    prop_id=42     type=5 Float32 value=26000.0  END_MARK
```

- 解压数据里 value 起始 offset **2833**（2821+12）；`core/ndf.py` 的 `Value.off` 即指数组内偏移（不是容器文件偏移）。
- 类型确认：`ndf.T_FLOAT32 = 0x05`；Float32 26000.0 的 IEEE-754 bits 是 `0x46CB2000`，小端字节 `00 20 CB 46`。

### 2.3 历史 NDF 层：11/11 完全同值

`data/orig` 的 `_ndfL_*.orig`（EDAT 里 `pc\ndf\patchable\gfx\everything.ndfbin`）全扫 11 层：

| 层 | everything 字节 | 对象数 | class 索引 | 本类对象 | top | CercleMenace |
|---|---:|---:|---:|---|---|---|
| 48574 | 1,440,416 | 115,093 | 6 | #18 ×1 | True | 26000.0 |
| 49125 | 1,440,416 | 115,093 | 6 | #18 ×1 | True | 26000.0 |
| 49964 | 1,440,416 | 115,093 | 6 | #18 ×1 | True | 26000.0 |
| 58710 | 1,505,652 | 120,313 | 6 | #18 ×1 | True | 26000.0 |
| 59095 | 1,505,792 | 120,514 | 6 | #18 ×1 | True | 26000.0 |
| 59638 | 1,505,922 | 120,516 | 6 | #18 ×1 | True | 26000.0 |
| 68335 | 1,505,922 | 120,516 | 6 | #18 ×1 | True | 26000.0 |
| 72352 | 1,505,922 | 120,516 | 6 | #18 ×1 | True | 26000.0 |
| 116084 | 1,505,922 | 120,516 | 6 | #18 ×1 | True | 26000.0 |
| 130278 | 1,578,004 | 126,019 | 6 | #18 ×1 | True | 26000.0 |
| 131544 | 1,578,004 | 126,019 | 6 | #18 ×1 | True | 26000.0 |

抽查 48574 / 116084 / 131544 三层的 EXPR 也仍是指向 #18 的 `$/GFX/Everything/EvaluationMenaceConstantes`。对象总数从 115,093 增到 126,019、本类始终 1 个实例、值始终 26000.0 —— **从 48574 到 131544 这 11 个层里完全没变过**。没有源 `.ndf` 文件在 VFS 里（编译产物只有 ndfbin），所以无法看声明处的注释。

### 2.4 同族全局常量（同模式、非引用）

| id | 类 | EXPR 名 | 说明 |
|---:|---|---|---|
| 0 | `TCurrentSavingVersion` | `…/CurrentSavingVersion` | 存档 chunk 版本号 32 |
| 1 | `TAirplaneConstantesModernWarfareDescriptor` | `…/AirplaneConstantesWargame` | 固定翼全局常量（5 字段） |
| 2 | `TModernWarfareArrivalFormationConstantes` | `…/ArrivalFormationConstantesWargame` | 编队间距 |
| 3 | `TFormationConstantes` | `…/FormationConstantes` | 阵型表 |
| **18** | **本类** | **`…/EvaluationMenaceConstantes`** | **本文** |
| 23 | `TStrategicActionConstantsDescriptor` | `…/StrategicActionConstants` | 43 个战略行动常量 |

它们都 top=True、0 引用、EXPR 一名、vtable slot 7 apply 写全局；详 [TAirplaneConstantesModernWarfareDescriptor.md](TAirplaneConstantesModernWarfareDescriptor.md) §3.4 与 [TCurrentSavingVersion.md](TCurrentSavingVersion.md)。**同模式旁证，不是引用或语义关联。**

---

## 3. 引用关系与登记

### 3.1 0 入 0 出（全库递归扫）

对 `data/ndf/everything.ndfbin` 的 **126,019 个对象**的每个属性递归遍历 ObjectReference（含 `List` / `MapList` / `Map` 的 key 与 value），共 **385,812 个槽位**：

- 指向 `#18` 的边：**0 条**。
- `#18` 自己的出边：**0 条**（唯一属性是 Float32）。
- 没有任何 `TModuleSelector`、`TUniteDescriptor`、公司或容器指向它。**从 T-34 / 任何单位 / 对象图 / `/unit` / `nest_graph` 都到不了它**。

### 3.2 top=True + 唯一 EXPR 名（真正的登记方式）

| 登记方式 | 事实 |
|---|---|
| TOPO | `#18 ∈ n.top_objects`（30,258 个 top 之一） |
| EXPR 树 | 全树 15,874 条唯一路径 / 15,874 个不同 oid，0 碰撞；恰 1 条指向 #18：`$/GFX/Everything/EvaluationMenaceConstantes`（token 序列 `$`→`GFX`→`Everything`→`EvaluationMenaceConstantes`，父路径 `$/GFX/Everything`） |
| RTTI | `.?AVTEvaluationMenaceConstantesDescriptor@IA@Eugen@@` @ 0x1EAE6C8（`re_rtti.txt:6959`）；TypeDescriptor 0x1EAE6C0；无 `TSingleton<…>` 的 RTTI 名 |
| 工厂 / vtable | 工厂 0xA984C0，实例 0x10 B，vtable 0x19A7FB4（10 项），slot 7 = apply 0xA97E80 |
| 对象名字段 | **无**。只能靠 id #18 或按类枚举（`class-objs`）定位 |

### 3.3 全 VFS 唯一

- `data/reports/vfs_index.json` 的 **12,093 个 `.ndfbin`** 全扫（`core/game_data.GameData` 读取 + `core/ndf.Ndf` 解析，0 错误）：只有 `pc\ndf\patchable\gfx\everything.ndfbin` 同时含 `TEvaluationMenaceConstantesDescriptor`、`CercleMenace`、`EvaluationMenaceConstantes` 三个串；其余 12,092 个文件 0 命中。
- 第 4 个提及该类的「文档」是 `TAirplaneConstantes…` 深档里把它列为同族常量；不是数据来源。
- **没有 `.ndf` 源文件**在 VFS（31263 条记录里 0 个 `.ndf`）；也搜不到任何社区条目。

### 3.4 与 T-34 的关系

- `Unit_T34_85M #19914` 的 ObjectReference 闭包 = **295 个对象 / 107 个类**，**不含 #18**；且 #18 全库 0 入边。
- 它不在任何单位/模块/选择器链上，`/unit` 从 T-34 逐层点不到；表编辑器按 id 打开。
- **但**它是全局 AI 常数：改它会影响任何走这条威胁评估代码的单位（包括 AI 控制的 T-34），只是不通过 NDF 引用链。不要写成「与 T-34 无关」。

### 3.5 容易混淆的（都不是本类）

| 对象 | 是什么 | 与本类关系 |
|---|---|---|
| `TUniteBehaviourDescriptor.ViseMenaceTimeMin/Max`、`ProbaViseMenace` | 士兵「瞄准威胁」的最短/最长时长与概率（372 实例全同值） | 同名根 `Menace`，无引用；那是逐兵动作参数，不是 AI 威胁圈 |
| `TCondition_UnitIsUnderMenace`（IAStrat，RTTI 0x1B60CA5） | 战略 AI 的「单位是否受威胁」条件类 | 语义近邻；不读 0x1DB44B8（全 EXE 读点只 0xA9A85E），NDF 无引用 |
| `TIAMenace` / `TDataIA<evector<TIAMenace>>`（RTTI 0x1B5EA29 附近） | IAStrat 的威胁数据类型 | 可能与本链的 28 B 记录有关，但未证；不读该全局 |
| `TAirplaneConstantesModernWarfareDescriptor #1`、`TStrategicActionConstantsDescriptor #23` | 相邻顶层常量单例 | 同登记/apply 模式，互不引用 |
| `TUnitListCompanyModuleDescriptor.CompanyMergeRadius = 26000`、`TAirplane…EvacuationAltitude = 910000` | 数值同为 26000 的别类字段 | 纯数值巧合；没有关系 |
| `TScannerConfigurationDescriptor.PorteeVision = 260000`（T-34 = 3500 m） | 单位视野 | 不同量级/不同系统；不要拿本类的 350 m 当视野 |
| WARNO 的 `EvaluationMenace`（若有） | 续作数据/不同 schema | 本档未取得；不可照搬 |

---

## 4. EXE 只读静态：从类到消费链

> 文件：`data/orig/WarGame3.exe.orig`，与安装 exe 同 SHA-256；用 `pefile`+`capstone`+自写 imm32/xref 扫；没有运行、没有改。以下 VA 均为 imagebase `0x400000` 的绝对地址。

### 4.1 类注册 / 对象布局

- 注册块（0xA97A80 附近，惰性建 `[0x20366E4]` 的 class 描述符）：

  ```text
  push 0
  push 0x10             ; 实例尺寸
  push 0x19A7FDC        ; "TEvaluationMenaceConstantesDescriptor"
  push 0xA984C0         ; factory
  push dword ptr [0x2011CD4]
  call 0x54F140
  mov  dword ptr [0x20366E4], eax
  ```

- 工厂 **0xA984C0**：分配 **0x10 B**（`push 0x10; call 0x556F90`），调用 ctor 0x54EC90，写 vtable **0x19A7FB4**，`[esi+0xC]=0`。
- 对象布局：vptr@0x00；+0x04..+0x0B 是基类字段；**唯一数据字段 CercleMenace @ +0x0C**（4 B）；对象总大小 0x10。

### 4.2 属性绑定与 vtable / apply

- 属性注册（0xA99C30）：

  ```text
  mov esi, [0x20366E4]
  push 0xC              ; native offset
  push 0
  push 0x19A8004        ; "CercleMenace"
  call 0x544860         ; Float binder
  add esp, 0xc
  mov ecx, esi
  push eax
  call 0x5658A0         ; add property
  ```

  → `CercleMenace` 绑定到 **+0x0C**，Float32。字符串在 .rdata 只有 1 次（0x19A8004）。
- RTTI：TypeDescriptor **0x1EAE6C0**（name 0x1EAE6C8）、COL **0x1B9F2A0**、vtable **0x19A7FB4**。
- vtable 10 项（0x19A7FB4..0x19A7FDB，之后紧接类名字符串）：

  | slot | 函数 | 说明 |
  |---:|---|---|
  | 0 | 0xA96BE0 | 析构（调 0x550380 / 0x55DCC0 等） |
  | 1 | 0x5690B0 | 基类 |
  | 2 | 0xA9AF30 | `mov eax,[0x20366E4]; ret`（返回 class 对象） |
  | 3 | 0x557690 | 基类 |
  | 4 | 0x55AB50 | 基类 |
  | 5 | 0x55AC80 | 基类 |
  | 6 | 0x530B30 | `mov eax,ecx; ret` |
  | **7** | **0xA97E80** | **apply** |
  | 8 | 0x55D5D0 | `or byte ptr [ecx+8],2; ret 4` |
  | 9 | 0x563B90 | 基类 |

- **apply 0xA97E80**（不是 0xA96BE0）：

  ```text
  0xA97E80 push esi
  0xA97E81 push [esp+8]        ; 参数原样
  0xA97E85 mov esi, ecx
  0xA97E87 call 0x55D190        ; 基类 apply
  0xA97E8C movss xmm0, [esi+0xC] ; CercleMenace
  0xA97E91 movss [0x1DB44B8], xmm0
  0xA97E99 pop esi
  0xA97E9A ret 4
  ```

  → 唯一写指令 **0xA97E91**（`movss [0x1DB44B8],xmm0`；imm32 `0x1DB44B8` 在 0xA97E95；`re_xrefs` 条目 11107985 = 0xA97E91）。目标：全局 float **0x1DB44B8**。

### 4.3 全局 0x1DB44B8：只有 1 写 1 读

对 `.text` 的全部 imm32 扫 + `re_xrefs.pkl` 一致，`0x1DB44B8` 只有 2 个代码引用：

| 角色 | 地址 | 指令 |
|---|---|---|
| 写（apply） | 0xA97E91（0xA97E80 内；imm @0xA97E95） | `movss dword ptr [0x1DB44B8], xmm0` |
| 读（唯一） | 0xA9A85E（0xA9A850 内） | `fld dword ptr [0x1DB44B8]` |

- `.data` 的静态种子（文件内容，未 apply）在 VA 0x1DB44B8：`00 00 7a 44` = **1000.0**；NDF apply 后为 26000.0。
- 0x1DB44B8 在 `.data`（有初值）；不要误读成 BSS。

### 4.4 唯一读点：0xA9A850 = CercleMenace + g(unitID)

```text
0xA9A850 push ecx
0xA9A851 push dword ptr [esp+8]   ; 原参数（unitID）
0xA9A855 call 0xC74150             ; g(unitID) → st0
0xA9A85A fstp dword ptr [esp+4]
0xA9A85E fld  dword ptr [0x1DB44B8] ; CercleMenace
0xA9A864 fadd dword ptr [esp+4]    ; + g(unitID)
0xA9A868 add esp, 8
0xA9A86B ret
```

→ 返回 **`CercleMenace + g(unitID)`**。全 EXE 只有 1 个调用点 **0xC6AE9D**。

**g(unitID) = 0xC74150(unitID)** 的查表：

- 从 `[0x202E330] + 0xAC` 取一个索引 → `[0x2036BA0 + idx*4]` 得一个对象 → `vtable + 0x3C` 取列表（指针/计数）→ 以 `word ptr [unitID]` 为下标 → 得 `unitObj`。
- 取 `[unitObj + 0xE4]` 为下标 → 从 **0x204D504** 取 Float（`fld dword ptr [eax*4 + 0x204D504]`），返回。
- 所以 **g 是某个 0..6 类别的动态 Float 值**；并不是常量。

### 4.5 7 槽动态表 0x204D504 / 0x204D520（BSS）

这段是必要的上下文（为什么最终半径不是 CercleMenace 本身）：

- 地址 0x204D504 起 7 个 Float（0x1C B，`0x204D504..0x204D51F`）；0x204D520 起是 7 个 Float 的**累积器**（`0x204D520..0x204D53B`）；合计 14 dword = 56 B。
- `0xC6C7E0: mov eax,0x204D504; ret`（取表地址）；`0xC6D840: mov ecx,0x204D504; jmp 0xC66E80`，0xC66E80 清 14 dword。
- `0xC6C960`（逐 tick 更新编排 0xBDF190 直接调用，入口 0xBDF32C）里：
  - tick = `[0x202CFAC] + 0x2BC`；当 `tick % 6 == 0` 时把 0x204D520.. 的 7 个 float **复制到** 0x204D504.. 并清零（0xC6CB24–0xC6CB7A）。
  - 对单位按 `(tick + ([unit+0x134] & 0x0FFFFFFF)) % 6 == 0` 调度（0xC6CBF0 起）：对 i=0..6 调 `0xDA8AF0(obj,i)`；`0xDA8AF0` 读 `[ecx+0xC8]` 指向的 Float 数组第 i 项；把该值和 0x204D520[i] 取 `max` 写回（0xC6CCF4 / 0xC6D265）。
  - `0xC74150` 读 `0x204D504[[unit+0xE4]]`。
- **7 个槽到底代表什么（哪些类别、单位是什么量）没定位**；只是从循环 0..6 和下标访问知道是 7 个并列类别。`[unit+0xC8]` 的产物 / `[unit+0xE4]` 的枚举名也是 open question。

### 4.6 半径 → 空间查询 → 威胁记录 → 方向评分（消费者链）

**唯一调用点 0xC6AE9D（函数 0xC6AC30）**：

- 0xC6AC30 参数：`[ebx+8]` = unitID，`[ebx+0xC]` = 一个 float 乘数（调用者 0xC66CB0 的第三参数）。
- 它先用 `unitID` 查 `[0x202E330]+0xAC` 的列表得到 `unitObj`，读位置 `unitObj+0x30/+0x34/+0x38`。
- 0xC6AE9D：`call 0xA9A850(unitID)` → `fstp [ebp-0x11C]`（半径）；随后：

  ```text
  ecx = [[0x202CFAC] + 0x30]      ; 空间网格对象
  push outlist [ebp-0x2D0]
  push radius
  push posVector [ebp-0x30] (= unitObj+0x30..+0x38)
  call 0xAB3DB0                  ; → 0xAB39F0
  ```

- **0xAB3DB0 → 0xAB39F0**：`0xAB39F0` 开头 `movss xmm2,[ecx+0x10]; addss xmm2,xmm0`——把 radius 加到网格 cell 尺度上，算 AABB 并遍历格子；所以传入的一定是**空间半径**，不是分数/时间。

**查询结果 → 28 B 威胁记录（0xC6AC30 后半）**：

- 0xC6AC30 遍历返回的候选（0xC6AEF4…），做多道过滤（flag/状态/类别 5 等判断）；通过后用 `[unitObj 位置] - [自身位置]` 生成三维方向向量（快速 invsqrt 归一化），并取另一个对象 `+0x38/+0x3C/+0x40` 的三个 float、以及 flags。
- 0xD776C0 把「3 个方向 float + 3 个 float + 1 个 int flags」写成 **28 B** 记录；0xD793B0 以 28 B 步长追加到某 unit 的向量（base `ecx+0x10`，指针 `+0x18`，count `+0x1C`；0xC6A910 正是读 `unit+0x18` 指针、`unit+0x1C` count 来遍历）。
- **0xC6A910(dx, dy, unit)**：遍历这 28 B 记录，按方向做归一化 + 加权投影求和，返回一个 float。在 3 个 call site 被 **0xC6DEC0** 调用（8 次首轮循环里的 0xC6DF8E；3 次细化循环里的 0xC6E159 / 0xC6E1CD）。
- **0xC6DEC0(out, unitObj)**：一次 `esi=8` 的循环（0xC6DF46，起始角 0x3F490FDB=π/4，由 0x531F80 生成方向）逐方向调 0xC6A910；再一次 `esi=3`（0xC6E028，起始角 0x3EC90FDB=π/8，每轮 ×0.5）的细化循环；最后把选中的两个 float 写入 `out[0]`、`out[4]`（0xC6E266/0xC6E26A）。这读起来像**在 8+3 个方向里挑一个最有利/最少威胁的方向**（方向向量，输出两 float；具体是「最安全」还是「最大威胁」未实测确认）。
- **0xC66CB0(out, unitID, float)** 包装：先 `0xC6AC30(unitID,float)`，再从 `[0x202E330]+0x1DC` 的列表取 `unitObj` 调 `0xC6DEC0(out, unitObj)`；返回 out 指针。0xC6C960 在 **0xC6D557**、**0xC6D76F** 两处调用它（第三参数是 `[ebp-0x164] + 1.2`，1.2 @ 0x196B7B4），随后把输出通过 `vtable+0xD4` 交给某对象（具体订单/结构未深追）。
- **0xC6C960** 的唯一直接调用点是 **0xBDF32C**（在 0xBDF190 内）。0xBDF190 是一长串逐系统更新编排（调用几十个系统函数），没有直接 call/数据引用，具体线程/入口未追。本文说的「每 tick」来自它读 tick（`[0x202CFAC]+0x2BC`）与 mod 6 调度，**不是实测帧率**。

### 4.7 语义结论与证据强度

| 结论 | 强度 | 依据 |
|---|---|---|
| 它是威胁评估全局常量、唯一字段是 raw 距离（非概率/开关） | **确定** | 类名 EvaluationMenaceConstantes + CercleMenace；唯一读点的结果直接进空间查询的 radius 参数（0xAB3DB0/0xAB39F0 的 `addss`） |
| 26000 ≈ 350 m | **强推断** | WGRD 通用距离换算 raw÷74.2857142857 = 350.0（Toolkit values-and-ownership.md L12）；且同库多个半径字段用同一换算；这条路径实际是否同坐标未实机 |
| 它是「威胁圈」基础半径，实际半径 = 本值 + 7 槽动态项 | **确定**（加法/查表）/ **静态推断**（动态项语义） | 0xA9A850 的 `fadd`；0xC74150 的 7 槽查表；0x204D504/0x204D520 的更新代码 |
| 它决定某个 AI 单位是否把对手当威胁/如何规避 | **未测** | 方向评分函数 0xC6DEC0 的确在算 8+3 方向，但游戏内表现/是否影响可见行为未实机 |
| 「每 6 tick 刷新」「被 0xBDF190 调用」 | **确定**（静态步骤）/ 未证入口与模式 | §4.5/4.6 |
| apply 由谁调用（top 枚举 / EXPR 查找 / 类单例） | **未知** | apply 是 vtable slot 7，无直接 call；EXE 没有完整 EXPR 字符串 |
| 7 槽 / `[unit+0xE4]` / `[obj+0xC8]` 的类别名 | **未知** | 需更多 RTTI/类布局分析 |

---

## 5. 怎么用 / 怎么改

### 5.1 定位

- **不是单位模块**：没有 ControllerName、ObjectReference、选择器；不能挂进 `Modules`。不要在 `/unit` 里找它。
- class 索引 **6**、class_id **6**、对象 **#18**；无 ClassNameForDebug / _ShortDatabaseName（`ndf_explore.py find` 找不到）。
- 只读查看：
  - `python core\ndf_explore.py object 18`（数字 id 直接走 `by_id`）
  - `python core\ndf_explore.py class-objs TEvaluationMenaceConstantesDescriptor`
  - 表编辑器按对象 id 18 打开；在对象页面上它是「0 个子对象、1 个 Float32」的叶子。

### 5.2 修改步骤（只在隔离副本；先备份）

1. 备份 `data/ndf/everything.ndfbin`（或使用 lead 的隔离层）。
2. `core/ndf_edit.py` 的 `NdfEditor` 能直接改同长 Float32（无需重序列化）：

   ```python
   import sys; sys.path.insert(0, r"core")
   from ndf_edit import NdfEditor
   ed = NdfEditor(open(r"<隔离副本>\everything.ndfbin", "rb").read())
   obj = ed.doc.objects[18]                 # class_id 6, prop_id 42
   ed.set_scalar(obj, "CercleMenace", 52000.0)
   open(r"<隔离副本>\everything_patched.ndfbin", "wb").write(ed.to_bytes())
   ```

   `set_scalar` 会按 Float32 写 4 B，并更新 body/TOC；用 `core/ndf.py` 重新 load 回读 `objects[18]`，确认 class_id 6、prop_id 42、Float32、新值。
3. 装回测试层（lead 统一通道）；**不要动原版**。
4. 读回校验：`n.objects[18].props[0]` 为 `(42, Value(type=5, value=新值))`；`top_objects` 仍含 18；EXPR 路径仍指向 18。

### 5.3 数值换算 / 推荐梯度

WGRD 通用距离：**raw = 米 × 74.2857142857（= ×520/7）**；`米 = raw × 7/520`。

| 米 | raw |
|---:|---:|
| 175 | 13000 |
| **350** | **26000（原版）** |
| 700 | 52000 |
| 1400 | 104000 |
| 1750 | 130000 |
| 3500 | 260000 |

- 这个 26000 在库中也是常见「350 m」档（例如 CompanyMergeRadius、若干半径），所以换算方向可信；但本路径的坐标是否同一换算未实机。
- 推荐对照（一次一个）：原版 26000；0；52000；104000；130000。0 不是关闭；非常负/极大的值未验证，容易炸网格查询/性能。
- 注意最终半径 = **本值 + 7 槽动态项**，所以改本值不等于等比例改「实际搜索距离」。

### 5.4 不要做的

- 不要 clone #18 → 改 clone → 改某引用：没有引用可改；clone 无 EXPR 名；引擎选实例机制未知。
- 不要试图加入单位的 `Modules` 或 selector。
- 不要填 350（米）当 raw；不要按 % 写 26。
- 不要拿它当「视野」/「发现距离」（Scanner 的 PorteeVision 是 260000=3500 m），也不是 `ViseMenace*` 的瞄准威胁时长。

---

## 6. 坑（Pitfalls）

1. **不是模块**：无 ControllerName、无 ObjectReference、不在 selector 链，不能挂单位/公司；别给它找「父模块」。
2. **0 入边 ≠ 死数据**：top=True、唯一 EXPR 名 `$/GFX/Everything/EvaluationMenaceConstantes`、EXE 有注册/工厂/vtable/apply 与完整消费链；它靠全局登记被发现，不是字段引用。
3. **名字字段全无**：无 ClassNameForDebug/_ShortDatabaseName/DescriptorId；`find` 找不到，只能 #18/按类枚举。
4. **schema 自动意译是机械拆词**：「圆圈威胁」→应按类名+EXE 读成「威胁圈（基础半径）」；旧「威胁」也过简。
5. **改它 = 全局改动**：所有走这条威胁评估代码的单位（AI）一起变；没有 per-unit 覆盖接口。只改某个单位应改该单位自身模块/行为（本常量做不到局部覆盖）。
6. **「clone→改 clone→改引用」行不通**：0 入边无可改指；clone 不带 EXPR 名（NDF clone 只追加 TOPO、不写 EXPR）。克隆能否被引擎当作实例也未知；要改就改 #18。
7. **raw 不是米**：26000 raw = 350 m；别写 350（=4.71 m）。也别当 26 km / 26000 m。
8. **不是威胁分数，也不是开关**：它被加载为 float 后直接放进空间查询 radius；0 只是去掉基础项，不关闭评估。不是 Bool、不是概率。
9. **最终半径有动态加项**：0x204D504 每 6 tick 从累积器刷新（按 `[unit+0xE4]` 分类的 7 槽 float）；不能预期改 26000 后看到精确同比例的范围/行为；它也不是扫描/视野距离。
10. **.data 种子 1000.0 不是现值**：NDF apply 后 26000.0；只读文件 `.data` 或 apply 未跑会误读 1000.0。
11. **「每 6 tick」是静态调度**：tick=`[0x202CFAC]+0x2BC`，单位 `[0x134]` 相位；不是实测帧率，也没确认哪些模式/难度走这条链。
12. **别与同名根/近义类混淆**：TUniteBehaviourDescriptor 的 `ViseMenace*`（瞄准威胁时长/概率）、IAStrat 的 `TCondition_UnitIsUnderMenace` / `TIAMenace`、WARNO 的 EvaluationMenace：都不同；后两者不读本全局。
13. **性能/边界**：值越大，每 tick 的网格查询（0xAB3DB0/0xAB39F0）范围/结果越大；极大值可能拖慢/异常；negative/0 是否被保护未证。先备份、小步。
14. **全 VFS 仅 everything.ndfbin 命中**：其它 ndfbin 里可能有 `ViseMenace*` 子串；别按字符串 grep 判重复实例。
15. **apply 的实例选择未知**：top 枚举 vs EXPR 名查找 vs 类单例，未证（EXE 无完整 EXPR 字符串；apply 仅间接调用）。

---

## 7. 测试规格（全部 not_run；子 Agent 不启动游戏，交 lead 统一测试通道）

| id | 优先级 | what / 判读 | 预期（静态） |
|---|---|---|---|
| **TELM-T1** `radius-shift-avoidance` | P1 | 副本 A=52000 (≈700 m)、B=104000 (≈1400 m)、C=0、D=原版 26000。AI 陆战战斗群前进路上放不攻击的高威胁敌军（防空/SAM）在 ~400/700/1200 m；录屏看 AI 何时转向/停下/规避。 | A 应比 D 更早/更远开始规避，B 更早，C 最晚；若四者无差，则此链未参与当前模式决策，或动态项/阈值主导。 |
| **TELM-T2** `global-write-and-query-radius` | P1 | 用调试器/内存探针（lead 通道）：进遭遇战后读 `[0x1DB44B8]`（float，A 副本为 52000）；在 0xA97E80 看 apply 是否被调用；在 0xA9A85E / 0xC6AE9D / 0xAB3DB0 断下，看 radius 实参 = `[0x1DB44B8] + 0x204D504[unit+0xE4]`。 | 写后全局=新值；radius 符合公式证明静态读法；若读到 1000.0 → apply 未跑/加载路径不同。地址随 ASLR 变：用模块基址+偏移。 |
| **TELM-T3** `clone-entry-vs-class` | P2 | 需 EXPR/TOPO 写工具（仓库当前没有）：clone #18 为 X（值 888880.0），仅加 TOPO 不加 EXPR，读 `[0x1DB44B8]` 是 26000 还是 888880；再把 EXPR 改指 X 试。 | 仅 TOPO 生效 → top 枚举/按类；仅 EXPR 重指生效 → 按 EXPR 名查；都不变 → 另有按 class 取首个/缓存。只用于登记入口，不是正常改法。 |
| **TELM-T4** `player-vs-ai-scope` | P2 | 原版 vs 0/104000：一方 AI、一方玩家手动；看改动是否只影响 AI 侧；换模式（Campaign/Skirmish）、难度重复。 | 仅 AI 行为变 → 属 AI 评估；玩家侧也变 → 通用单位行为。静态只看到 0xBDF190 全局更新链，无模式守卫。 |
| **TELM-T5** `extremes-zero-negative` | P3 | 副本 0 / -26000 / 1e9；AI-vs-AI 数分钟，看崩溃、日志、卡顿、异常；断 0xA9A85E 看 radius 与 0xAB39F0 的 AABB 值。 | 0 仍走动态项（非关闭）；负值/过小可能出界；极大值可能性能爆炸。未发现范围检查；先备份，非推荐改法。 |

**为什么不能靠静态结案**：以上都是指令级静态链；字段的 gameplay 语义、7 槽含义、最终半径是否同坐标、以及真正可见行为都没有实机证据。状态 = `needs_test`。

---

## 8. 开放问题（open_questions）

1. **7 槽语义**：0x204D504/0x204D520 的每个槽代表什么？`[unit+0xE4]` 的 0..6 枚举名/含义未定位。
2. **`[obj+0xC8][0..6]` 是什么**：0xDA8AF0 只读数组；哪个类/字段产生它？源对象与 `unitID`、列表的关系未追。
3. **量纲/参照**：`[obj+0xC8]` 与 CercleMenace 是否同单位（raw 距离）？加在一起做半径是否有额外缩放？只看 `fadd` + `addss`，没看全。
4. **350 m 换算**：WGRD 通用 raw/74.285714 是否适用于这条 AI 路径；它是半径还是直径、中心距还是边界距，均未实机。
5. **登记入口**：top 枚举 apply、按 EXPR 名找 #18、还是按类单例？为什么 `.data` 种子是 1000.0？未证。
6. **0xBDF190 / 0xC6C960 的语义与入口**：主循环？AI 子系统？线程？哪些模式/难度走？0xBDF190 没有直接 call/数据引用。
7. **方向结果的下游**：0xC6DEC0 输出的两 float 经 vtable+0xD4 交给谁/是什么订单（移动方向/朝向/规避）？玩法表现未追。
8. **28 B 记录与 TIAMenace**：是否就是 IAStrat 的 TIAMenace？三个 float（另一对象 +0x38/+0x3C/+0x40）与 flags 每位含义？只是 RTTI 有 TIAMenace 名。
9. **IAStrat 关联**：TCondition_UnitIsUnderMenace / TIAMenace / TDataIA<evector<TIAMenace>> 是否共用算法/记录结构？全 EXE 0x1DB44B8 唯一读点、NDF 无引用 ⇒ 若相关也是另一条路径。
10. **修改后的实际效果**：改 26000 对 AI 规避/撤退/方向选择的影响、饱和/上限、0 是否等价禁用、负数/极大是否崩/性能退化？全部未测。
11. **为什么 26000（350 m）**：与 CompanyMergeRadius 等 26000 档只是同值，无来源证明设计关联。
12. **多实例**：clone 后（无 EXPR）会被类枚举一起 apply 吗？多个实例时谁生效？需 TELM-T3。

---

## 9. 来源与查证（sources）

**数据/仓库文档**

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（字段标准）、§3（子 Agent 范围）。
- [schema_reference.json](../../../data/reports/schema_reference.json) L591–605：objects=1；`CercleMenace` Float32 used=1/total=1/fill=1.0/samples=['26000.0']/meaning='圆圈威胁（直译）'。
- [class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) L3582–3593：objects=1、property_count=1、`CercleMenace` Float32 occurrences=1。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L494：`| TEvaluationMenaceConstantesDescriptor | 1 | 1 | CercleMenace |`。
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65…ddc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top / 15,874 EXPR；本轮只读重算）。
- `data/reports/vfs_index.json` + 自写全扫（`%TEMP%\menace\vfs_scan.json`）：12,093 个 .ndfbin、0 错误、仅 `pc\ndf\patchable\gfx\everything.ndfbin` 命中类名/字段名/EXPR 名。
- `data/orig/_ndfL_*.orig` 11 个历史层（48574 / 49125 / 49964 / 58710 / 59095 / 59638 / 68335 / 72352 / 116084 / 130278 / 131544）：全部 class 6 / #18 / top=True / CercleMenace=26000.0。
- [component_audit.json](../../../archive/shelved/bigmek_data/schema/component_audit.json) L5105–5117、L8642–8677（旧记录：count=1、sample_ids=[18]、zh_class=威胁描述符、zh_label=威胁、missing_props=[CercleMenace]）。
- [zh_labels.json](../../../archive/shelved/projects/editor/zh_labels.json) L374（CercleMenace→威胁）、L1551（TEvaluation…→威胁描述符）。
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6959（`?AVTEvaluationMenaceConstantesDescriptor@IA@Eugen@@` @ 0x1EAE6C8）。
- `archive/shelved/reverse_engineering/re_xrefs.pkl` + `data/orig/WarGame3.exe.orig` 的 imm32 扫（0x1DB44B8 的 2 个 xref、0x204D504 的引用）。
- [values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md) L12：`metres = raw / 74.2857142857`（仅通用换算；不是本类专属说明）。
- [TAirplaneConstantesModernWarfareDescriptor.md](TAirplaneConstantesModernWarfareDescriptor.md) §3.4（相邻顶层常量；同 top/EXPR/0 引用/slot 7 apply 模式）。
- [TCurrentSavingVersion.md](TCurrentSavingVersion.md)（同模式顶层常量全局深档；EXPR/TOPO/apply 结论）。
- [TIAGeneralStrategy.md](TIAGeneralStrategy.md)（IAStrat 策略结构；未提 Menace/本类，仅上下文）。
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md)（NDF 段/类型/EXPR 语法）、[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md)（编辑/验证）。
- `docs/modules/05-identity-logic.md`、`docs/modules/00-overview.md`：grep EvaluationMenace/Menace 无本类（旧浅层未覆盖）。

**社区/网络（查过；无本类资料）**

- WGRD Mod Toolkit `parameters/*.md`（values-and-ownership、units、movement-sensors、weapons 等）：grep `CercleMenace` / `EvaluationMenace` / `Menace` / `threat` → 0 命中；只有通用距离换算。
- rd_mod `development/docs/*.md`：搜同样关键词 → 无本类；`WEAPON_TARGET_SYSTEM.md` 等处出现的 “threat” 是别的语义。
- `archive/` 全目录（含 shelved 旧笔记、re_rtti/re_hits）：`CercleMenace` / `EvaluationMenace` / `TEvaluationMenace` 只命中本档相关文件与 `re_rtti`。
- `web_search`：`"CercleMenace" Wargame Red Dragon`、`"TEvaluationMenaceConstantesDescriptor"`、`"EvaluationMenaceConstantes"`、`Wargame Red Dragon "AI threat" circle` → 没有相关社区/文档结果（只返回无关网页）。

> 结论：**本类没有公开社区资料**；以上结论全部来自 NDF 数据与 EXE 只读静态。若后续找到 WGRD 源码/PDB 或社区文档，应优先核对 §8 的 7 槽语义和 26000 的用法。
