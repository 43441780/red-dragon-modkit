# TModernWarfareTacticalGameRulesHelper — 现代战争·战术游戏规则辅助（TSingleton 全局常量）深度档案

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-22 · 作者 `deep-tacticalruleshelper` · 状态 **needs_test** · 置信度 **推测**（数据 / EXE 静态结构确定；玩法公式未实机）
>
> 机器可读版：[data/modules/deep/TModernWarfareTacticalGameRulesHelper.json](../../../data/modules/deep/TModernWarfareTacticalGameRulesHelper.json)。
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 15,874 EXPR 导出）。EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，imagebase `0x400000`）。
> **本轮只读**：没有启动游戏，没有修改 NDF、游戏文件或其它档案；只写了本类 JSON / MD 两个文件。临时脚本均在 `%TEMP%`。

## 0. 核心结论（TL;DR）

1. **它是什么：** `TModernWarfareTacticalGameRulesHelper` 是引擎的**全局 TSingleton 战术规则常量袋**（EXE RTTI：`TModernWarfareTacticalGameRulesHelper` + `TSingleton<…>::Meta`）。它不是可挂到单位上的模块、不引用任何对象、也不被任何 NDF 对象引用；全库唯一的 `#46` 提供 6 个现代战争（Conquest / Economy）规则常量。
2. **6 个字段（全部声明属性，6/6 填）：** 两套“比分进度提示”阈值 `List<Float32>`，原版都是 `[70.0, 80.0, 90.0]`；两套显示时长 `Float32`，都是 `5.0 s`；经济宽限 `EconomyTimeOfGraceInMinutes = 5`（分钟，转 300 s）；经济目标分“流血”常数 `EconomyBleedConstante = 100.0`（Float32）。字段拼写（含 `Constante`、`InSecond`）照 NDF 原样。
3. **唯一实例与引用：** 全库 **1 实例 `#46`**（class_id 12、top=True、data offset 4317、128 B）；**0 ObjectReference 入 / 0 出**；**0/15,874 EXPR 导出**；无 `_ShortDatabaseName` / `ClassNameForDebug`；不在 T-34-85M `#19914` 的 295 对象 / 107 类闭包；无法从 `/unit` 的单位链点到它。11 个历史 `_ndfL_*.orig` 层 11/11 同 class / 同 #46 / 同 offset / 同值；VFS 12,093 个 `.ndfbin` 中只有 `everything.ndfbin` 有本类。
4. **引擎怎么找它：** 不靠 OREF、不靠 EXPR 名。EXE 的 TSingleton 类注册块（class 名 VA `0x19C5D2C`，push @`0xCAD563`）构造 0xAC B 的类元数据（`0x0204DD38`）；工厂/回调 `0xCAF0F0` 经 allocator 分配 0x4C B 实例，写实例指针 `0x0204CDE0`、安装 vtable `0x19C5CFC`。6 个属性由 `0xCB1790`（经 `0xCB10A0` 的 NDF 绑定路径）绑到 native 偏移 **0x1C / 0x38 / 0x2C / 0x48 / 0x30 / 0x34**。
5. **实际消费点（静态）：** `.text` 直接引用 `[0x0204CDE0]` 共 9 处：1 写、4 析构/清理、**4 读**：`0xC215DA`、`0xC21725`（Economy 时间推进 `0xC215A0`，读 `+0x30` 宽限 / `+0x34` 流血）；`0x11E07F3`（Conquest 比分提示 `0x11E0740`）、`0x11E0B9B`（非征服提示 `0x11E0AE0`）。两个提示函数都读 `+0x24/+0x28` 的阈值数组，显示时长分别读 `+0x48` / `+0x2C`。
6. **最反直觉的一点：** 两个提示函数**都**读 `helper+0x24/+0x28`，也就是 **offset 0x1C 的 `EconomyModeStepMessageInPercent` 的 List 存储**（指针在 +8、元素数在 +0xC 的 List 头）；带 `CQSTLOCWIN` 文案的 Conquest 函数 `0x11E0740` 也读它。**`ConquestModeStepMessageInPercent`（offset 0x38，数组 +0x40/+0x44）在 `.text` 中没找到读者**。原版两个列表逐值相同，所以以前没人能靠数据发现；改它前先做 TGRH-T04。
7. **经济公式（静态读法，未实机）：** 时间推进 `0xC215A0` 把 `float(helper[+0x30]) × 60.0` 当宽限秒数；累计时间 `[this+0x70]` 未到宽限直接 `return`；再要求累计时间 ≥ 宽限秒 + `[this+0x74]` + 1.0 才首次扣分；之后 `[this+0x78] -= (float(k) / helper[+0x34]) × (60.0 / x)`，其中 `k = [玩家对象+0x30]`（0x5B8750）、`x = [[this+0x64]+0x10]`（≤0 时 3600.0）。`100.0` 在分母，越大→目标分掉得越慢。**k / x 的真实语义未证。**
8. **怎么改：** 它不在 `/unit` 的单位链，也不是可克隆的模块；只能在表编辑器「其他类表」打开唯一行 `#46`，或在 `data/editor/table_edits.json` 草稿里改（列表用 `nums:70,80,90`）。**不能克隆后换引用隔离**——没有字段接受本类引用，TSingleton 直接取唯一实例；改一处、所有对局/模式共变。
9. **社区旁证：** 社区只说模式级事实：Economy 的剩余指挥点=胜利进度、买单位会扣、目标分随时间下降；Conquest 靠占区得分先到阈值。**没有任何社区资料提到这 6 个字段名/数值/公式**。本机官方 `.dic` 的 `HGM_ECO` 原文直接有 “Target score decreases within time.”，与流血代码相符。

---

## 1. 数据事实速览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TModernWarfareTacticalGameRulesHelper`（现代战争战术游戏规则辅助） | `schema_reference.json`；`UNIT_SCHEMA.md` L497 |
| class 索引 / class_id | **12** / `n.classes[12]` | `core/ndf.py` 只读重算 |
| 声明属性 | **6**（prop_id **99–104**，按声明顺序）：EconomyModeStepMessageInPercent、ConquestModeStepMessageInPercent、EconomyTimeToShowMessageInSecond、ConquestTimeToShowMessageInSecond、EconomyTimeOfGraceInMinutes、EconomyBleedConstante | `PROP` 段；schema_reference 按字母序显示（与本表顺序不同） |
| 类型 | **List ×2（元素 Float32）/ Float32 ×3 / UInt32 ×1** | schema_reference + 实例直读 |
| 实例 | **1：`#46`**，top=True | `n.objects[46]` |
| 填充 | **6/6 = 100%**（每项 used=1/total=1/fill=1.0） | schema_reference；实例直读 |
| 对象位置 / 大小 | data offset **4317**（0x10DD）；**128 B**（到下一个 #47 offset 4445）；NdfEditor body 4277（减 40 B 头） | core/ndf.py |
| 值 | 两 List 皆 `[70.0, 80.0, 90.0]`；两 Time 皆 `5.0`；Grace=`5`；Bleed=`100.0` | 直读（见 §2） |
| 名字字段 | **无** `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId` / `ControllerName` | #46.props 仅 99–104 |
| top-level | **True**（30,258 个 top 之一） | TOPO |
| EXPR 导出 | **0 条**（15,874 条唯一路径 / 15,874 oid，无 oid=46） | 自写 EXPR ReferenceTree 遍历 |
| ObjectReference | **出 0 / 入 0**（126,019 个对象递归扫 List/MapList/Map value） | 自写全量扫描 |
| 全 VFS | 12,093 个 `.ndfbin` 全部 `ndf.Ndf` 解析（0 失败）；**只有** `pc\ndf\patchable\gfx\everything.ndfbin` 含本类 | `core/game_data.GameData()` 全扫 |
| 历史层 | 11 个 `data/orig/_ndfL_*.orig` 全同：class 12、#46、offset 4317、top、6 值一致 | edat → everything.ndfbin → Ndf |
| T-34 闭包 | **不在** Unit_T34_85M #19914 的 295 对象 / 107 类 / 420 边闭包 | 重算 BFS |
| IMPR import | **0**（6 个值都是标量 / List<Float32>，没有 0x09+0xAAAAAAAA 字段） | 直读；DEEP_ERRATA E-001 不影响本档字段值 |
| 原生（EXE） | TSingleton；类元数据 `0x0204DD38`（0xAC B）；实例 `0x0204CDE0`（0x4C B）；vtable `0x19C5CFC` | §4 |

```text
#46  TModernWarfareTacticalGameRulesHelper   (class_id 12, top=True, offset 4317, 128 B)
  [99]  EconomyModeStepMessageInPercent      List[3] of Float32  [70.0, 80.0, 90.0]
  [100] ConquestModeStepMessageInPercent     List[3] of Float32  [70.0, 80.0, 90.0]
  [101] EconomyTimeToShowMessageInSecond     Float32             5.0
  [102] ConquestTimeToShowMessageInSecond    Float32             5.0
  [103] EconomyTimeOfGraceInMinutes          UInt32              5
  [104] EconomyBleedConstante                Float32             100.0
```

> `schema_reference.json` 的 `meaning` 是自动直译（例如 “conquest模式步长消息百分比（直译，含未确认词：conquest）”“经济时间宽限分钟（直译）”），`meaning_source` 多为 `auto-partial`；本档语义以字段名 + 本地化 + EXE 消费代码为准，不拿自动直译当独立证据。
> 旧 `archive/shelved/bigmek_data/schema/component_audit.json` / `class_schema_all.json` 只重复 6 个字段名与类型（旧 `zh_class` 未翻译）；没有字段释义。

### 1.1 原始值 / 位模式

| prop_id | 字段 | NDF 类型 | 值 | 位模式 / 备注 |
|---:|---|---|---|---|
| 99 | `EconomyModeStepMessageInPercent` | List（元素 Float32） | `[70.0, 80.0, 90.0]` | `0x428C0000 / 0x42A00000 / 0x42B40000` |
| 100 | `ConquestModeStepMessageInPercent` | List（元素 Float32） | `[70.0, 80.0, 90.0]` | 同上，逐值相同 |
| 101 | `EconomyTimeToShowMessageInSecond` | Float32 | `5.0` | `0x40A00000` |
| 102 | `ConquestTimeToShowMessageInSecond` | Float32 | `5.0` | `0x40A00000` |
| 103 | `EconomyTimeOfGraceInMinutes` | UInt32 | `5` | `0x00000005` |
| 104 | `EconomyBleedConstante` | Float32 | `100.0` | `0x42C80000` |

- 唯一实例每个属性都恰出现一次，无重复、无越界、无空对象；声明属性集 = 对象属性集（6/6）。
- **顺序陷阱**：schema_reference 按字母序把 `Conquest…` 排在 `Economy…` 前面；NDF 物理声明顺序是上面这张表（prop_id 99→104）。写回按 prop_id 或名字，不要按显示顺序。

---

## 2. 字段布局与 native 偏移

`0xCB1790` 是属性注册回调（由 `0xCB10A0` 经 `0x56D3C0` 调用）；它先 `mov esi,[0x0204DD38]`（类元数据），对每个字段 `push <offset>; push 0; push <name VA>; call <accessor>`，再加到字段表（`0x5658A0`）。**第三个 push 的数值就是实例的 native 偏移**（不是类型码）。访问器：

- `0x545060` = List 字段（`push 0x1C` / `push 0x38`）
- `0x544860` = Float32 字段（`0x2C` / `0x48` / `0x34`）
- `0x5447E0` = UInt32 字段（`0x30`）

| prop_id | 字段 | native 偏移 | List 存储（对照消费代码） | name VA | xref push |
|---:|---|---:|---|---|---|
| 99 | EconomyModeStepMessageInPercent | **0x1C** | 数据指针 +0x24、元素数 +0x28 | 0x19C5D54 | 0xCB179B |
| 100 | ConquestModeStepMessageInPercent | **0x38** | 数据指针 +0x40、元素数 +0x44 | 0x19C5D74 | 0xCB17B4 |
| 101 | EconomyTimeToShowMessageInSecond | **0x2C** | —（Float32） | 0x19C5D98 | 0xCB17CD |
| 102 | ConquestTimeToShowMessageInSecond | **0x48** | —（Float32） | 0x19C5DBC | 0xCB17E6 |
| 103 | EconomyTimeOfGraceInMinutes | **0x30** | —（UInt32） | 0x19C5DE0 | 0xCB17FF |
| 104 | EconomyBleedConstante | **0x34** | —（Float32） | 0x19C5DFC | 0xCB1818 |

- 工厂 `0xCAF0F0` 在分配实例后把 `[edi+0x1C]`、`+0x24`、`+0x28`、`+0x2C`、`+0x30`、`+0x34`、`+0x38`、`+0x40`、`+0x44`、`+0x48` 都清 0（0xCAF17E–0xCAF1BD）——正好覆盖 6 个字段 + 两个 List 的指针/计数；这同时证明 List 不是单个指针，而是带内部数据指针/计数的结构。消费函数读 `+0x24/+0x28` 对应 offset 0x1C 的 List；读 `+0x40/+0x44` 对应 offset 0x38 的 List（但后者没找到读者）。
- 本类 **没有** `_ShortDatabaseName`、`ClassNameForDebug`、`DescriptorId` 等任何名字/标识字段；在 `/unit`/表编辑器之外，唯一定位方式是 class + `#46`。

---

## 3. 关系、登记、可达性

### 3.1 0 入 / 0 出

对 `data/ndf/everything.ndfbin` 的 **126,019 个对象**、每个对象的全部属性递归遍历 `ObjectReference`（含 `List` / `MapList` / `Map` 的 value）：

- 指向 `#46` 的 OREF 边：**0 条**。
- `#46` 自己出边：**0 条**（6 个属性全是 `List<Float32>` / `Float32` / `UInt32` 叶子；对象内 0 个 OREF 槽；0 个 IMPR slot）。
- 没有任何 `TModuleSelector`、`TUniteAuSolDescriptor`、`TUniteDescriptor`、公司、容器指向它。
- 无 `TableString` / `LocalisationHash` / `TransTableReference` 字段；没有 `0x09+0xAAAAAAAA` 需要按 IMPR 重解（E-001 对本档没有改动）。

### 3.2 top=True，但**没有 EXPR 名**

| 登记方式 | 事实 |
|---|---|
| TOPO | `#46 ∈ n.top_objects`（30,258 个 top 之一） |
| EXPR 树 | 全树 15,877 节点 / 15,874 条唯一路径 / 15,874 oid，**0 条指向 #46**；没有 `$/GFX/Everything/...` 路径（与同排的 #50 TModernWarfarePlayerXPCalculatorDescriptor 有导出名不同） |
| RTTI | `.?AVTModernWarfareTacticalGameRulesHelper@IA@Eugen@@` @ 0x1EECA3C（`re_rtti.txt` L8695）；`.?AV?$TSingleton@VTModernWarfareTacticalGameRulesHelper@IA@Eugen@@$0A@@Meta@Eugen@@` @ 0x1EECA80（L8696） |
| 名字字段 | 无。只能按 class 枚举 / id 46 定位 |
| EXE 类注册 | class 名 VA 0x19C5D2C，push @0xCAD563；类元数据构造 0xCAD500 → [0x0204DD38]；实例 0x0204CDE0 |
| EXE 绑定 | 0xCB1790 字段注册（§2） |

**能确认的**是 RTTI 的 TSingleton 元数据、类注册块、工厂、实例指针和 6 个字段的 native 偏移；**未定位的**是“NDF #46 的 6 个值在什么时刻、由哪个函数写进 `0x0204CDE0` 实例”的指令级链路（推测是通用 NDF object loader；见 §10 问题）。

### 3.3 全 VFS 与历史层

- **全 VFS**：`core/game_data.GameData()` 读 12,093 个 `.ndfbin`，全部 `core.ndf.Ndf` 解析成功（0 错误）；**只有** `pc\ndf\patchable\gfx\everything.ndfbin` 的 class 列表含 `TModernWarfareTacticalGameRulesHelper`。没有第二个文件/副本。
- **11 个历史层**（`data/orig/_ndfL_*.orig`，EDAT 里 `pc\ndf\patchable\gfx\everything.ndfbin`）：全部 class 12、唯一 **#46**、offset **4317**、top=True、6 字段逐项同值（含两个 `[70,80,90]`、两个 5.0、5、100.0）。层对象总数：115,093（48574–49964）→120,313（58710）→120,514（59095）→120,516（59638–116084）→126,019（130278/131544）；本类从不变。
- 没有源 `.ndf`；VFS 里只有编译后的 ndfbin。

### 3.4 与 T-34 的关系

- 从 `Unit_T34_85M #19914` 起 ObjectReference BFS 重算 = **295 对象 / 107 类 / 420 条出边**；不含 `#46`。
- 它不在任何单位/模块/选择器/公司链上，`/unit` 从 T-34 逐层点不到；表编辑器「其他类表」可按类打开。
- **但不能说“与 T-34 无关”**：它是全局规则常数；T-34 一局中的 Conquest/Economy 提示与目标分衰减都可能读它，只是不走对象引用边。

### 3.5 近名对象/类（都不是本类）

| 对象 / 类名 | 是什么 | 与本类关系 |
|---|---|---|
| `TWargameTacticalGameRules` / `...Conquest` / `...Economy` / `...TimeDestruction` / `...StrategicBattle` | EXE RTTI 里的原生规则类（`re_rtti.txt` L6421–6423、L8288–8296），不是 NDF 类 | 名字最近、逻辑上最可能相关；本轮没有把它们的 vtable 方法对应到 helper 字段，无 NDF 引用边 |
| `TModernWarfareTacticalGameRulesParams` | EXE RTTI（`TGameRulesParams` 派生，C++ 参数结构）；不是 NDF 类 | 只有名字/RTTI，不在 `n.objects`，无对象引用 |
| `WargameTacticalGameRulesDefault` | XYZ 脚本的 `leveldesign_specific.game_rules` 类（2 个实例，16 参数：AllianceMode / InitialGamePhase / PointToCountType 等） | 脚本 DSL 类，不在 everything 的 375 类里；与 `#46` 无关系 |
| `TModernWarfareResourcesAccesser #19` | 同批 TSingleton 资源编号单例（Political=1 / Moral=2） | 同为 0 入/0 出、无 EXPR、top；工厂/vtable 模式近似，是方法论对照；无引用 |
| `TModernWarfarePlayerXPCalculatorDescriptor #50` | 同区全局经验计算器 TSingleton（16 属性、5 个 Evaluable） | 同为 top 单例；#50 有 EXPR 路径，本类没有；无引用 |
| `TDeploiementGamePhaseDescriptor` / `TGracePeriodStepForDeploiementTimer` | 部署阶段 / 部署倒计时描述符 | 名字里也有 grace/deployment，但无 OREF 边；不要与本类 EconomyTimeOfGraceInMinutes 混 |
| `TCommandManagerModuleDescriptor.DeploymentDuration` | 单位命令模块的部署动作时长（0.2 s） | 与宽限/流血无关；无 OREF |

---

## 4. EXE 静态证据（只读反汇编）

> 工具：`pefile` + `capstone` 只读；`archive/shelved/reverse_engineering/re_rtti.txt`、`re_xrefs.pkl`。所有地址 VA 为 imagebase `0x400000` 下的 RVA+基址。**未实机，未写 exe**。

### 4.1 RTTI / TSingleton

- `re_rtti.txt` L8695：`.?AVTModernWarfareTacticalGameRulesHelper@IA@Eugen@@`；L8696：`.?AV?$TSingleton@VTModernWarfareTacticalGameRulesHelper@IA@Eugen@@$0A@@Meta@Eugen@@`。**`TSingleton<T>`** 模板名坐实“全局单例”。
- 同文件 L6421–6423 / L8288–8296 还有 `TWargameTacticalGameRules` 系（`…TimeDestruction` / `…StrategicBattle` / `…Conquest` / `…Economy`）与 `TModernWarfareTacticalGameRulesParams`/`TMethodCallbackHolder<…>` 等；**这些不是 NDF 类**，本库的 375 类里没有它们。只能在 EXE 角度提醒“这里有同名的 C++ 规则线”，不构成对象引用。

### 4.2 类注册、类元数据、工厂、vtable

- **类名串**：VA **0x19C5D2C**（file 0x15C512C）→ `push` @ **0xCAD563**（在 `0xCAD500` 里）。
- **类注册块 0xCAD500**：如果 `[0x0204DD38]` 为空 → 分配/构造；调用 `0x54F140`，参数含 size **0xAC**、name 0x19C5D2C、callback **0xCAF0F0** → 返回值存 **[0x0204DD38]**（类元数据对象，0xAC B）。`0xCB10A0` 调用它并把 callback **0xCB1790** 传给 `0x56D3C0`（加载期字段注册包装）。
- **工厂回调 0xCAF0F0**：`mov ecx,[0x0204DD38]` → `push 0x4C` → `call 0x556F90`（allocator）→ `edi`；写 vtable **0x19C5CFC**（+0xC 还写 0x19C5D28 的 RTTI/类型 info），**0xCAF164 写 `[0x0204CDE0] = edi`**；随后清零字段：`+0x1C, +0x24, +0x28, +0x2C, +0x30, +0x34, +0x38, +0x40, +0x44, +0x48`。
- **vtable 0x19C5CFC（10 项）**：`0xCAA400, 0x5690B0, 0xCB4E10, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x55D190, 0x55D5D0, 0x563B90`。slot2 的 **0xCB4E10 = `mov eax,[0x0204DD38]; ret`**，返回的是**类元数据指针**，不是实例。
- **两个全局指针别混**：`0x0204DD38` = 类元数据/描述符（0xAC B）；`0x0204CDE0` = TSingleton 实例（0x4C B）。工厂写的是后者。

### 4.3 字段注册与 native 偏移

`0xCB1790` 的字段顺序（name → offset）就是 §2 的表：`EconomyModeStepMessageInPercent → 0x1C`、`ConquestModeStepMessageInPercent → 0x38`、`EconomyTimeToShowMessageInSecond → 0x2C`、`ConquestTimeToShowMessageInSecond → 0x48`、`EconomyTimeOfGraceInMinutes → 0x30`、`EconomyBleedConstante → 0x34`。属性名串各在 `.rdata` 恰好 1 次；xref 全在 `0xCB179B..0xCB1818` 的注册块内。

### 4.4 实例指针 `0x0204CDE0` 的 9 处直接引用（消费者全集）

| 类别 | 数量 | 地址 |
|---|---:|---|
| 写（工厂） | 1 | `0xCAF164` |
| 析构 / 清理（会清 `[0x0204CDE0]=0`） | 4 | `0xCA9C5C, 0xCA9C7D, 0xCAA48A, 0xCAA4AB` |
| 读：Economy 时间推进 | 2 | `0xC215DA`（helper[+0x30]）、`0xC21725`（helper[+0x34]） |
| 读：比分提示 | 2 | `0x11E07F3`（0x11E0740 → +0x24/+0x28/+0x48）、`0x11E0B9B`（0x11E0AE0 → +0x24/+0x28/+0x2C） |

全 `.text` 只有这 9 处出现 0x0204CDE0 的立即数；没有 .rdata/.data 指针表再转一跳。因此在 `WarGame3.exe.orig` 这个构建里，**helper 的静态消费者就是这四个读点**。`0x11E0740`/`0x11E0AE0` 还读 `0x0204CDE0` 所在对象字段的其他地方只在上面列出的偏移。

### 4.5 两个比分进度提示函数

**A. Conquest 消息：`0x11E0740`**

- 开头读 `helper = [0x0204CDE0]`；`esi = helper[+0x28]` 元素数、`edx = helper[+0x24]` 数组；若 `esi==0` 直接 return。
- 循环（0x11E0833–0x11E0865）：`threshold = pct[i] * total / 100.0`（`total = [ebp+0x14]` 转为 float；100.0 常量 @ 0x1940808），把阈值分别与 `[ebp+0xc]`、`[ebp+0x10]` 两个比分（int→float）比较；选出“刚跨过的最新档”。
- 命中后按 `[ebp+8]` 判自己/对手：`0x11E08AA` push `0x1A0ED78`（6-bit 键 `CQSTLOCWIN`），`0x11E094C` push `0x1A0ED84`（`CQSTOTHWIN`）；再用 `0x739B60`/`0x50C700` 做百分比格式化。
- 显示时长：`0x11E0A61 movss xmm0,[ebx+0x48]` → 写入消息记录 `[ebp-0x28]`，调用 **`0x11F3970`**（0x11E0AA0）。
- 二进制里没有在这条路径上出现 `[helper+0x40]`/`[helper+0x44]`；**读到的数组是 `+0x24/+0x28`，即 offset 0x1C 的 List**。

**B. 非征服（Economy / Destruction）消息：`0x11E0AE0`**

- 同一结构：`helper[+0x28]` 元素数、`helper[+0x24]` 数组；`total / 100.0` 比较；相同判断逻辑。
- 文案按 `[ebp+0x20]` 的值分支（`0x11E0C44–0x11E0D27`）：4 → `ECOLOCWIN`/`ECOOTHWIN`；2 → `DESOTHWIN`/`DESLOCWIN`（own/other 看似反着放）；其他 → `DESLOCWIN`/`DESOTHWIN`。键串 @0x1A0ED48/0x1A0ED54/0x1A0ED60/0x1A0ED6C。
- 显示时长：`0x11E0DD9 movss xmm0,[ebx+0x2C]` → 写入消息记录 → 调用 **`0x11F39A0`**。
- **同样读 `helper+0x24/+0x28`（offset 0x1C 的 Economy List）**。

**模式分支：** 0x11E0357 读对象 `[eax+0xC]` 作为模式值；`cmp eax,3` 后经 jump table @0x11E0404 = `[0x11E0369, 0x11E0369, 0x11E0387, 0x11E0369]`：只有 **值 3** 走 `0x11E0387` → **0x11E0740（CQST 文案）**；值 1/2/4 全走 `0x11E0369` → **0x11E0AE0（ECO/DES 文案）**。模式 enum 数值→名字未定；Destruction 也会经过 0x11E0AE0。

### 4.6 Economy 时间推进（宽限 + 流血）

函数 **`0xC215A0` 起**（我们没在 re_xrefs 里找到直接 call 者，可能经 vtable/间接调用）：

```text
xmm1 = dt([ebp+8]) + [this+0x70]            ; 累计秒
[this+0x70] = xmm1
a = float(helper[+0x30]) * 60.0             ; 宽限秒（0x194B4F0 = 60.0）
if a > xmm1: return                          ; 宽限内不扣
if float([this+0x74]) + a + 1.0 > xmm1: return
...（玩家/队伍对象的取表与筛选，略）...
[this+0x74]++                                ; 0xC2170F
x = [[this+0x64]+0x10]                       ; 0xC2170C；<=0 时用 3600.0 (0x19AE974)
k = [某玩家对象+0x30]（getter 0x5B8750）
target = [this+0x78]
target -= (float(k) / helper[+0x34]) * (60.0 / x)   ; 0xC2173E–0xC21765
[this+0x78] = target
... 对玩家/队伍应用变化（0xC21799 之后，略）...
```

- `[this+0x70]` 是累计时间；`[this+0x74]` 是完成扣分的步数（每步+1，用于闸门）；`[this+0x78]` 是目标分；`[this+0x64]` 指向另一个对象，其 `+0x10` 是分母时长的候选（≤0 时用 **3600.0**）。
- `0x5B8750` 只是一个通用 `+0x30` 整数 getter（同函数也被注册到 `ConsecutiveThrashFrames` / `HighPrecision` / `MipMapBias` 等无关属性），**它本身不证明 `k` 是哪种量**。因此静态式只能确认：`helper[+0x30]` 被乘 60 是宽限、`helper[+0x34]` 在分母、`60.0/x` 是另一个比例。**k/x 语义未证**。
- 常量：`0x194B4F0` = 60.0；`0x1940808` = 100.0（提示阈值除 100 用）；`0x19AE974` = 3600.0；`0x19407B8` = 1.0（+1.0 闸门）。

### 4.7 本地化与阈值文案（us `.dic`，经 `GameData()` + `load_dic_index`）

| 6-bit 键 | LocalisationHash | 文件 | US 文案 |
|---|---:|---|---|
| `CQSTLOCWIN` | 241916633972872408 | interface_ingame.dic | Your team owns %1%% of the conquest points needed to win |
| `CQSTOTHWIN` | 241916637279294680 | interface_ingame.dic | The enemy team owns %1%% of the conquest points needed to win. |
| `ECOLOCWIN` | 4281041287517400 | interface_ingame.dic | Your team owns %1%% of the command points needed to win. |
| `ECOOTHWIN` | 4281044593939672 | interface_ingame.dic | The enemy team owns %1%% of the command points needed to win. |
| `DESLOCWIN` | 4008637281735896 | interface_ingame.dic | Your team owns %1%% of the destruction points needed to win. |
| `DESOTHWIN` | 4008640588158168 | interface_ingame.dic | The enemy team owns %1%% of the destruction points needed to win. |
| `GRL_ECO` | 1198674735961 | interface_outgame.dic | Mode: economy |
| `HGM_ECO` | 1255599829849 | interface_outgame.dic | As deployment points increase when you control command zones, the first team to reach the target score wins. **Target score decreases within time.** |
| `GRL_CONQ` | 76715182626331 | interface_outgame.dic | Mode: conquest |
| `HGM_CQST` | 80358388643678 | interface_outgame.dic | Each zone is worth points that can be secured with a Command unit. When your team earns more points, you start scoring Conquest points. The first team to reach the score limit, or to be in the lead at the end of the timit limit, wins. The amount of deployment points earned every 4sec is fixed and not related to the zones. Destruction points are not taken in account. |

> `GRL_ECO`/`HGM_ECO` 和 `GRL_CONQ`/`HGM_CQST` 是模式名/模式说明（UI），不是这 6 个字段的本地化键；它们只作旁证（Economy 的“目标分随时间降”官方措辞）。进度消息文案是 `%1%%`（格式化百分比）；代码把 `threshold` 的基值 `pct[i]` 当参数传入，而非每次比分的实时百分比。

---

## 5. 6 个字段逐个说

> 共同点：唯一实例 #46 6/6 全填；全库只有这一组值，没有范围或第二样本。改法都要通过表编辑器/`table_edits.json` 改 #46 本身；**没有克隆隔离**。下表的“语义”按 `字段名 + 本地化 + 静态消费代码`；未实机验证处标“推断/未证”。

### 5.1 `EconomyModeStepMessageInPercent` — `[70.0, 80.0, 90.0]`（prop 99，offset 0x1C）

- **含义（强推断）：** 经济/非征服比分进度提示的**百分比阈值**列表：比分到目标分的 70%、80%、90% 时触发相应提示；US 文案 `Your team owns %1%% of the command points needed to win.`（敌方用 OTH 版）。
- **消费证据：** 两个提示函数都读 `helper+0x24` 指针/`+0x28` 数量；`0x11E0740`（CQST 文案）也读此数组（不是 Conquest 字段）——详见 §4.5。
- **典型：** 3 个 Float32；bits `0x428C0000 / 0x42A00000 / 0x42B40000`；11 个历史层逐项同值。
- **改法：** 表编辑器 `nums:70,80,90`（百分比点，不是 0.7）；空列表会让两函数看到 count=0 直接返回（静态）；`[10,20,30]` 可测 TGRH-T03。只改它就同时可能影响 Conquest/Economy（以及 Destruction 提示）——全局。

### 5.2 `ConquestModeStepMessageInPercent` — `[70.0, 80.0, 90.0]`（prop 100，offset 0x38）

- **字面含义：** Conquest 模式的进度提示阈值列表，原版同值。
- **关键疑点（静态确定）：** 带 CQSTLOCWIN/CQSTOTHWIN 的 `0x11E0740` 实际读 `+0x24/+0x28`（offset 0x1C 的经济 List）；全 `.text` 中**没有**读 `+0x38/+0x40/+0x44` 的指令（除加载、工厂、析构）。所以当前 EXE 里它**可能是未被消费的影子/预留字段**。不能排除间接路径（getter/复制）没被本轮找到。
- **改法：** 不要用它来改变 Conquest 提示（按静态结论应先无效）；TGRH-T04 单独改它 → 期望“无变化”，若变化则存在未发现读取路径，应回改档案。要影响提示按静态改 `EconomyModeStepMessageInPercent`（TGRH-T03）。

### 5.3 `EconomyTimeToShowMessageInSecond` — `5.0`（prop 101，offset 0x2C）

- **含义（强推断）：** 非征服分支 `0x11E0AE0` 的 ECO/DES 进度消息**显示时长（秒）**；`0x11E0DD9` 把 `helper[+0x2C]` 的 float 写入消息记录，随后调用 `0x11F39A0`。
- **典型：** Float32 5.0（bits `0x40A00000`）；1/1；11 层同值。
- **改法：** float 秒；`5→1` 用 TGRH-T05 看提示停留是否变短。静态上它不参与目标分/阈值。

### 5.4 `ConquestTimeToShowMessageInSecond` — `5.0`（prop 102，offset 0x48）

- **含义（强推断）：** Conquest 分支 `0x11E0740` 的 CQST 提示显示时长（秒）；`0x11E0A61` 把 `helper[+0x48]` 写入消息记录，再调 `0x11F3970`。
- **典型：** Float32 5.0；1/1；11 层同值。
- **改法：** float 秒，TGRH-T05 的 B 臂；与 0x2C 的那个成对但独立（静态读取点不同）。

### 5.5 `EconomyTimeOfGraceInMinutes` — `5`（prop 103，offset 0x30，UInt32）

- **含义（静态）：** Economy 的宽限**分钟**。`0xC215A0` 读 `float(helper[+0x30]) * 60.0` 作为宽限秒；累计时间 `[this+0x70] < 宽限秒` 时直接 return；之后还要 `≥ 宽限秒 + [this+0x74] + 1.0` 才首次扣分。原版 5 → **300 秒**。
- **典型：** UInt32 5；1/1；11 层同值；无缺省样本。
- **改法：** 写整数分钟（5→1 是 300→60 s）；不要写秒值/负数。不要拿部署宽限（`TDeploiementGamePhaseDescriptor`、`TGracePeriodStepForDeploiementTimer`、服务器 `DeploiementTimeMax`、`DeploymentDuration`）套它。0 的行为未测（公式上变为无宽限、满足 +0x74+1.0 秒后即可扣）。

### 5.6 `EconomyBleedConstante` — `100.0`（prop 104，offset 0x34，Float32）

- **含义（静态读法）：** Economy 目标分（`[this+0x78]`）随时间下降的“流血”常数。`0xC21724–0xC21765`：`target -= (float(k)/helper[+0x34]) * (60.0/x)`；`100.0` 在**分母** → 数值越大流血越慢。
- **k / x：** `k = [玩家对象+0x30]`（0x5B8750）；`x = [[this+0x64]+0x10]`（≤0 时 3600.0）。二者对象/字段身份未证。
- **典型：** Float32 100.0（bits `0x42C80000`）；1/1；11 层同值。
- **改法：** float；`100→200` 按静态式血流减半（TGRH-T02）；**不要 0（分母除零）**或负（反号）除非专测边界。拼写是 **Constante**（不是 Constant）。

---

## 6. 社区资料与旁证

- **社区（只到模式级，不提本类字段）：**
  - Steam “Victory conditions doubt”：Economy 中“your money is your victory progress…you gain money by capturing zones…if you buy units you lose money…the threshold for victory decreases over time.”
  - Wargame Fandom Gameplay（Game modes / Economy）：通过占区获得 requisition points；victory/requisition 共用；所需分数随时间降低。
  - Matchstick for my Eyes《The Beginner's Guide to Wargame》：Conquest 按控制领地计分；Economy 与 Destruction 相关但按攒点/存点获胜。
  - Steam “Income Rate”：Economy 靠攒够点数获胜。
  - ResidentMario《Wargame Values Manual》/ WGRD-Mod-Toolkit / rd_mod 文档：**没有**这 6 个字段的描述或公式。搜索 `EconomyBleedConstante` / `TModernWarfareTacticalGameRulesHelper` / `StepMessageInPercent` 无社区结果。
- **官方本地化（本机 `GameData()`）：** `HGM_ECO` = “…first team to reach the target score wins. **Target score decreases within time.**”；`GRL_ECO` = “Mode: economy”；`GRL_CONQ` = “Mode: conquest”；`HGM_CQST` 描述占区/得分。与 `0xC215A0` 的流血机制一致。
- **文档：**[SCRIPT_DSL.md](../../SCRIPT_DSL.md) 的 `WargameTacticalGameRulesDefault`（16 参数，`PointToCountType` 等）是 XYZ 脚本 DSL 类，不是本 NDF 类；`docs/modules/05-identity-logic.md` 等旧文档没有本类字段说明。

---

## 7. 怎么用 / 怎么改（编辑器口径）

1. **入口：** 表编辑器（`python core\table_server.py`，`http://127.0.0.1:8766/`）→「其他类表」→ `TModernWarfareTacticalGameRulesHelper` → 唯一行 `#46`。`/unit` 的单位链点不到它（0 入边）；也不能 `add_unit_module`。
2. **草稿格式（写叠加层，不改原 NDF）：**
   ```json
   {"schema":"wgr-table-edits-v1","ndf":"wargame-rd-131544",
    "cells":{"TModernWarfareTacticalGameRulesHelper":{"46":{"EconomyTimeOfGraceInMinutes":1}}}}
   ```
   列表用表编辑器的 `nums:70,80,90` 语法（对应 Float32 List）；Float32 写 `5.0`/`100.0`；UInt32 写 `5`。位置：`data/editor/table_edits.json`（与 `data/editor/project.json` 是两套独立数据）。
3. **不能克隆隔离：** 没有任何字段接受本类引用；引擎用类注册/TSingleton 直接拿唯一实例。想“只改一局”的常规 clone 方法不可用；改了 #46，全部对局、全部模式共享同一组常量。要 A/B 只能构建两份/改回，或做两局对照；不推荐直接修改原版 `data/ndf/everything.ndfbin`（用上层工具/草稿）。
4. **别改错文件：** 改动工作层是 `data/ndf/everything.ndfbin`（或 `table_edits` 叠加）；`data/orig/_ndfL_*.orig` 只是历史只读备份（11 层同值）。
5. **实验顺序：** 先宽限（TGRH-T01）→ 流血常数（T02）→ 阈值（T03/T04）→ 显示时长（T05）→ 边界（T06–T08）。每局只改一个字段，记录目标分/提示出现的百分比/停留时长。
6. **不需要动** `.dic`：文案是模式/进度消息既有本地化键；改这几个数值不改文案。反过来，改进度文案应改 `interface_ingame.dic` 的对应 hash（CQSTLOCWIN 等），与本类无关。

---

## 8. 坑（重要）

1. **非模块、非 OREF 可达**：全库唯一 #46、0 入/0 出、0 EXPR、top=True、`/unit` 不到达；不要按“单位模块/描述符”的常规套路挂它。
2. **不能 clone 出第二个生效实例**：TSingleton 直接取唯一实例；没有引用字段可改指向。改就是全局。
3. **Conquest 阈值列表疑似未消费**：`0x11E0740` 读的是 Economy 列表（+0x24/+0x28），不是 +0x38 的 Conquest 列表。**只改 Conquest 列表很可能没效果**。
4. **百分比点不是比例**：70.0 = 70%；代码再除 100.0（0x1940808）。写 0.7 是 0.7%。
5. **宽限是分钟（UInt32）**：EXE 乘 60；5→300 s。不是秒；不是部署宽限/`DeploymentDuration`/`DeploiementTimeMax`。
6. **流血常数在分母**：100→200 应慢一半（静态）；0 会除零（未测）；拼写 Constante 不要改。
7. **TimeToShowMessage 是 Float32 秒**（5.0）；不是毫秒/tick；显示时长只由静态路径推断到消息记录与调用 0x11F3970/0x11F39A0，未实机。
8. **+0x38 系列没有静态读点**：不是 6 个字段都同等生效；当前 EXE 只静态读到 +0x30/+0x34/+0x24/+0x28/+0x48/+0x2C。
9. **历史层完全同值**：若改后没变化，确认读的是当前层（everything/overlay）而不是 `data/orig/_ndfL_*.orig` 备用层。
10. **近名陷阱**：脚本 DSL 的 `WargameTacticalGameRulesDefault`、RTTI 的 `TWargameTacticalGameRulesConquest/Economy`、`TModernWarfareTacticalGameRulesParams`、`TModernWarfareResourcesAccesser`、`TModernWarfarePlayerXPCalculatorDescriptor` 都不是它；`TDeploiementGamePhaseDescriptor`/`TGracePeriodStepForDeploiementTimer`/`DeploymentDuration` 的宽限/部署词也不是它。
11. **缺省/0 值未测**：6/6 全填没有缺省样本；工厂把 6 字段与 List 指针都清 0。空 List 静态上不提示；`Grace=0` 会很快进入扣分条件；`Bleed=0` 会除零（未测）。

---

## 9. 实验规格（全部 `not_run`，只做规格；lead 统一通道执行）

> 方法：`table_edits` 只改 #46 一格；同一地图/模式/时间/分数设置/AI/种子；记录 HUD 的目标分、百分比消息及出现百分比、完整画面/录屏时间。**子 Agent 没有启动游戏**。

| id | 状态 | 做什么 | 判读 |
|---|---|---|---|
| **TGRH-T01** | not_run | 只把 `EconomyTimeOfGraceInMinutes` 5→1；Economy 模式；记录目标分首次下降的时间（基线应 ~300 s；改后应 ~60 s，再满足 +0x74+1.0 s）。 | ~60 s 才开始扣 → 字段是宽限且单位分钟；仍 300 s → 不读它/别处覆盖。 |
| **TGRH-T02** | not_run | 只把 `EconomyBleedConstante` 100→200；Economy，过宽限后固定间隔采样目标分/比分 60–120 s，与未改基线比斜率。 | 斜率约减半 → 常数在分母（符合静态式）；若不变/加倍 → k、x 身份或读法要改。 |
| **TGRH-T03** | not_run | 只把 `EconomyModeStepMessageInPercent` [70,80,90]→[10,20,30]；分别打 Conquest 与 Economy（可加 Destruction）小局，记录百分比提示出现档位。 | Conquest 也变 → 证实 0x11E0740 读 Economy 表；只有 Economy 变 → 静态结论错；Destruction 也变 → 它也共享这表。 |
| **TGRH-T04** | not_run | 只把 `ConquestModeStepMessageInPercent` [70,80,90]→[10,20,30]（Economy 列表不动）；打 Conquest，看百分比提示是否变化。 | 仍 70/80/90 → 该字段未被消费（与静态一致）；变 10/20/30 → 有别的读取路径，回改档案。 |
| **TGRH-T05** | not_run | A：只改 `EconomyTimeToShowMessageInSecond` 5→1，Economy 看 ECO 提示停留秒；B：只改 `ConquestTimeToShowMessageInSecond` 5→1，Conquest 看 CQST 提示。 | 提示停留随字段缩短 → 确为显示时长；不变/反向 → 非该语义/另有参数。 |
| **TGRH-T06** | not_run | `EconomyModeStepMessageInPercent` 改 `[50]` 与 `[]` 各打一局。 | 空列表应无提示且不崩（count=0 return）；单元素只出现 50% 档 → 确认是阈值表。 |
| **TGRH-T07** | not_run | `EconomyModeStepMessageInPercent` 改 `[0.7,0.8,0.9]`（小数而不是百分点）；看提示是否仍出现在 70/80/90% 附近。 | 阈值变成 0.7/0.8/0.9% 附近 → 确认百分比点+再 /100.0；若仍 70/80/90 相近 → 按 0–1 解释，静态常量读法被推翻。 |
| **TGRH-T08** | not_run | 只把 `EconomyTimeOfGraceInMinutes` 5→0，记录是否开局约 1 s 后扣；测试副本把 `EconomyBleedConstante` 设 0/删字段看除零/崩溃/不流血（高风险先备份，单局）。 | Grace=0 若 1 s 后可扣 → 无宽限可关；0 若永不扣 → 0 有特殊语义；Bleed=0 若崩溃/NaN → 证实它是除数且无保护。 |

---

## 10. 复算摘要（数据 / EXE）

```python
# data（只读）
import sys; sys.path.insert(0,'core'); import ndf
n=ndf.load('data/ndf/everything.ndfbin')
cid=n.classes.index('TModernWarfareTacticalGameRulesHelper')   # 12
objs=[o for o in n.objects if o.class_id==cid]                # [#46]
o=objs[0]; print(o.id,o.top,o.offset)                         # 46 True 4317
pn={p.id:p.name for p in n.properties}
for pid,v in o.props:
    print(pid,pn[pid],v.type,[i.value for i in v.items] if v.type==17 else v.value)
# OREF: recursive List/MapList/Map(value) walk over all 126,019 objects -> into #46 = 0
# EXPR: node=(token,oid,count)+count*rel offsets from node+12; visit(0,[]) -> 15,874 paths, no oid 46
# history: core.edat.EdatContainer('data/orig/_ndfL_*.orig').read(everything_entry) -> ndf.Ndf(data)
```

- 数据统计：375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 15,874 EXPR 路径 / VFS 12,093 ndfbin（0 解析失败，只有 everything 含本类）。
- 对象：class 12、#46、offset 4317（0x10DD）、128 B、top=True、6 props 6/6（无缺/无多）；无 `_ShortDatabaseName` / `ClassNameForDebug`。
- 值：两 List `[70.0,80.0,90.0]`；两个 `5.0`；`EconomyTimeOfGraceInMinutes=5`；`EconomyBleedConstante=100.0`。
- 引用：0 OREF 入、0 out；0 EXPR；T-34 闭包 295/107/420 不含。
- 历史：11/11 同 class 12 / #46 / 4317 / top / 同值。
- EXE：RTTI `TModernWarfareTacticalGameRulesHelper`+`TSingleton<…>::Meta`（L8695–8696）；类名/属性名 xref/VA 见 §4；native 绑定 `0x1C,0x38,0x2C,0x48,0x30,0x34`；instance ptr `0x0204CDE0` 9 处直接引用 → 4 读点；`0x11E0740`/`0x11E0AE0` 阈值提示（读 `+0x24/+0x28`、`+0x48`/`+0x2C`）；`0xC215A0` 宽限/流血（`+0x30`/`+0x34`；60.0、100.0、3600.0 常量）。
- 复算临时脚本：`%TEMP%\deep_*.py`、`%TEMP%\mk_deep_tgrh.py`（只读，无仓库外写）。

---

## 11. 未解 / 需要实测（open questions）

1. **流血公式的 k/x 身份**：`target -= (float(k)/[helper+0x34]) × (60.0/x)`；`k=[玩家对象+0x30]`、`x=[[this+0x64]+0x10]`（≤0 → 3600.0）。k 是人数/分数/其他量？x 是否对局总时长？未证；`0x5B8750` 只是通用 getter。
2. **Conquest 阈值列表是否真未被消费**：全 `.text` 4 个读点不触 +0x38/+0x40/+0x44；带 CQST 文案的函数读 offset 0x1C 的 Economy 表。是否有 getter/复制/间接路径未找到，需 TGRH-T03/T04。
3. **TimeToShowMessage 是否就是 UI 停留时长**：只追到写入消息记录并传 float 给 0x11F3970/0x11F39A0；未进消息队列/未实测。
4. **模式编号含义**：0x11E0357 用 `[eax+0xC]`；仅知 ==3 走 CQST、1/2/4 走 ECO/DES；enum 名未定。Destruction 也走 0x11E0AE0 → 是否共享 Economy 阈值未测。
5. **mode==2 的 own/other 文案** 在 0x11E0AE0 中显示为 `DESOTHWIN`/`DESLOCWIN`（似乎反着放）；不确定 `[ebp+0x20]` 是否真是模式。
6. **TSingleton 实例何时/如何被 NDF #46 填值**：`0xCAF0F0` 只分配/清零，`0xCB1790` 只注册字段描述符；具体写入 0x0204CDE0 的指令链未定位（推测通用 NDF loader）。
7. **缺省/0**：工厂清 0；原版 6/6 全填。空 List/0 宽限/0 流血/删字段的运行时结果未测（0 分母疑似除零）。
8. **`TModernWarfareTacticalGameRulesParams` / `TWargameTacticalGameRulesConquest/Economy` 与 helper 的调用关系**：它们很可能是相关 C++ 规则/参数类，但本轮没定位到它们的方法读 helper；经济流血代码在另一个对象 0xC215A0 里。
9. **为什么定义/加载了没有静态读点的 Conquest 列表**：旧版遗留？另一个工具/模式？还是本轮没找到读取者？

---

## 12. 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2；[DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001（0x09+0xAAAAAAAA = IMPR import；本类无 import 字段）
- `data/reports/schema_reference.json` → `TModernWarfareTacticalGameRulesHelper`（objects=1；6 props；used=1/total=1/fill=1.0）
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65…`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 15,874 EXPR）
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785…`；与安装目录 WarGame3.exe 同哈希）
- `archive/shelved/reverse_engineering/re_rtti.txt` L8695–8696、L6421–6423、L8288–8296；`re_xrefs.pkl`
- `data/orig/_ndfL_*.orig` ×11（经 `core/edat.py` 取 `pc\ndf\patchable\gfx\everything.ndfbin`）
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L497；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1；[05-identity-logic.md](../05-identity-logic.md)（旧浅层，仅背景）
- [SCRIPT_DSL.md](../../SCRIPT_DSL.md) L48/L379–398（`WargameTacticalGameRulesDefault` 是脚本 DSL 近名类，非本类）
- [TModernWarfareResourcesAccesser.md](TModernWarfareResourcesAccesser.md)（同为 TSingleton、0 入/0 出、无 EXPR；方法论对照）
- [TModernWarfarePlayerXPCalculatorDescriptor.md](TModernWarfarePlayerXPCalculatorDescriptor.md)（同区 TSingleton #50 的 EXPR 对照）
- [TModernWarfareDistanceMultiplierRollRuleDescriptor.md](TModernWarfareDistanceMultiplierRollRuleDescriptor.md)（MW 规则深档写法/实验格式）
- [TABLE_EDITOR.md](../../TABLE_EDITOR.md)（「其他类表」入口、table_edits / nums: 语法）
- 社区：Steam “Victory conditions doubt” `https://steamcommunity.com/app/251060/discussions/0/2592234299549147691`；Wargame Fandom Gameplay `https://wargame.fandom.com/wiki/Gameplay`；Matchstick for my Eyes `https://www.matchstickeyes.com/2014/08/24/the-beginners-guide-to-wargame/`；Steam “Income Rate” `https://steamcommunity.com/app/251060/discussions/0/558752450595562608`
- 本机 us `.dic`：`pc\localisation\us\localisation\interface_ingame.dic`（CQST/ECO/DES 进度消息）、`interface_outgame.dic`（GRL_*/HGM_* 模式名/说明）

*机器可读文件：`data/modules/deep/TModernWarfareTacticalGameRulesHelper.json`（本 MD 是展开版，所有数字同源）。*
