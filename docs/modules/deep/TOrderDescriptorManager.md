# TOrderDescriptorManager · 命令描述符管理器（OrderDescriptors 映射单例）

> **状态**：`needs_test` · **置信度**：`推测`（结构/计数/引用/EXE 注册为**确定**；key 枚举、value 语义与运行期消费者为**推测**）
> **档案**：[TOrderDescriptorManager.json](../../../data/modules/deep/TOrderDescriptorManager.json) · 2026-12-22 · `deep-orderdescriptormgr`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性）只读全量复算。EXE 为 `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785…82ECDE`，与已安装的 WarGame3.exe 同哈希），只读反汇编；**未启动游戏**，`tests` 全部 `not_run`。
> **勘误口径**：本类**没有** `0x09+0xAAAAAAAA`（IMPR import / 旧 TRAN 显示）字段，也**没有** ObjectReference 字段；[DEEP_ERRATA](../DEEP_ERRATA.md) E-001/E-004 的误读不影响本档案。

## 0. 一句话结论

**TOrderDescriptorManager 是全库唯一的顶层单例 #113840（class 268）：全类只有 1 个字段 `OrderDescriptors`，值为 13 对 `Int32→Int32` 的 MapList——键 = `{0,1,2,3,4,5,6,7,9,10,11,12,15}`，13 个值全是 `1`；0 条对象入边、0 条对象出边、无 EXPR 路径、无调试名。** EXE 证明它是 `Eugen::IA::TOrderDescriptorManager` + `TSingleton<…>`，有完整的 NDF 字段注册（偏移 `0x1C`、对象 0x24 B），但**没有任何代码读这张表的静态证据**。它像是旧式/全局的「订单类型 → 描述符（或启用标志）」映射表；key 到底是哪套订单枚举、value 的 1 是布尔还是描述符索引/计数、运行时谁消费它，**全都未证实**。它**不是**公司级命令许可 `TModernWarfareOrderableModuleDescriptor`，也**不是**状态机入口 `TStateEngineModuleDescriptor`。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **1**（#113840；class index 268；top=true） |
| 声明属性 | **1**：`OrderDescriptors`（prop id 1525，MapList） |
| 填充 | **1/1**（schema_reference：used=1, total=1, fill=1.0, samples `["MapList[13]"]`） |
| 实际值 | 13 对；keys `0–7,9–12,15`；values **全为 1** |
| ObjectReference 入边 | **0** |
| ObjectReference 出边 | **0**（MapList 键/值均为 Int32） |
| 闭包 | 仅自身 1 个对象 |
| EXPR 路径 | **无**（15,877 条路径 / 15,875 个 oid 中无 #113840） |
| `_ShortDatabaseName` / `ClassNameForDebug` | 无 / 无 |
| 顶层索引 | 0 基 **24,072** / 30,258 |
| T-34 可达性 | **不可达**（不在 T-34-85M #19914 的引用闭包；不是模块） |
| 建议 | `needs_test`：原地改值/键 → 观察订单 UI/行为 → 再考虑克隆或 top 标志 |

## 1. 它做什么（数据事实 + EXE 证据）

### 1.1 全库唯一实例

```
TOrderDescriptorManager #113840   (class 268, top=true, TOPO index 24072, OBJE offset 17,306,590)
  OrderDescriptors : MapList[13]  (prop 1525; 13 × (Int32, Int32))
      {0:1, 1:1, 2:1, 3:1, 4:1, 5:1, 6:1, 7:1, 9:1, 10:1, 11:1, 12:1, 15:1}
```

- 对象 `#113840` 是唯一的 `TOrderDescriptorManager`；全类 1 个对象，属 144 个「单例类」之一。
- 该对象在对象列表里的位置就是 index 113,840（id 与列表下标一致）；前一个对象是 `TMouseCursorAnimation #113838`，后一个是 `TModernWarfareScannerModuleDescriptor #113841`。这就是 UI/全局资源段里的一个单例，不是单位模块。
- 它 **top=true**（TOPO 0 基第 24,072 项），但**没有任何 EXPR 命名路径**；`OrderDescriptors` 是唯一属性、唯一值，没有 `_ShortDatabaseName` / `ClassNameForDebug`。

### 1.2 EXE 里的注册链（只读反汇编）

```
0xCFEA30  NDF 类注册 / 懒构造包装（与 TOrderConstantes 的 0xCFE980 同形）
   分配 0xAC 的类描述符对象
   call 0x54F140(registry=0x2011CD4, factory=0xD031B0,
                 name=0x19C96B0 "TOrderDescriptorManager", size=0x24, 0)
   → 结果存 [0x204E2D4]（类描述符）
0xD03740  包装（call 0xCFEA30，再 push 0xD038A0 → call 0x56D3C0）
0xD038A0  字段注册：
   esi=[0x204E2D4]; push 0x1C; push 0; push 0x19C96C8 "OrderDescriptors"
   call 0xCF99A0; ...; call 0x5658A0(esi, eax)         ← 字段偏移 +0x1C
0xD031B0  实例工厂（TClassDescriptor::Create 回调）：
   ecx=[0x204E2D4]; push 0x24; call 0x556F90 → 0x54EC90 基类构造
   [edi]=0x19C9680 (vtable); [0x204E444]=edi (全局实例)
   [edi+0x1C]=0; [edi+0x20]=0                          ← 唯一字段 = 2 个 dword / 8 B
```

- **对象大小 0x24 B**：`+0x00` vptr，`+0x0C` 一段类型记录（0x19C96AC），`+0x1C..+0x23` 是唯一的 `OrderDescriptors`（8 B，像 1 个映射容器；具体 STL 类型未定）。
- **vtable 0x19C9680** 的 10 个槽：`0xCFBB60`（析构）、`0x5690B0`、`0xD05A20`、`0x557690`、`0x55AB50`、`0x55AC80`、`0x530B30`、`0x55D190`、`0x55D5D0`、`0x563B90`。除析构外都是多类共享的 NDF 反射/基类通用方法；`0xD05A20` 只是 `mov eax,[0x204E2D4]; ret`（返回类描述符），**没有任何类专属的业务方法/读 +0x1C 的 accessor**。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L8844 `.?AVTOrderDescriptorManager@IA@Eugen@@`、L8845 `.?AV?$TSingleton@VTOrderDescriptorManager@IA@Eugen@@$0A@@Meta@Eugen@@`。TypeDescriptor VA 0x1EF6350；COL 0x1BC97C8；vtable 0x19C9680。
- **没有消费代码**：实例全局 `0x204E444` 的绝对立即数引用只有 5 处——`0xCFB98C`、`0xCFB9AD`、`0xCFBBA2`、`0xCFBBC3`（两路析构）与 `0xD03220`（构造函数写入）。字符串 `OrderDescriptors`(0x19C96C8) 的绝对 xref 唯一：`0xD038AB`（注册）。类名 `TOrderDescriptorManager` 的代码引用唯一：`0xCFEA93`（类工厂）+ RTTI 两处。**没有找到读取 [obj+0x1C] / [obj+0x20] 的消费者**（可能由通用反射加载器使用，也可能是遗留死数据——两者都不能下定论）。

### 1.3 它不是什么

- **不是**单位模块：无 `ControllerName`、无 `TModuleSelector`、无 `Modules` 槽；T-34 的 25 条模块里没有它，**不要**把它挂到单位上。
- **不是** `TModernWarfareOrderableModuleDescriptor`：后者是全库 24 个描述符 × 28 个 Bool 的**公司级命令许可**（2,227 家 `Company_*` 经 `Modules['ModernWarfareOrderable'] → TModuleSelector → Default`；T-34 公司 #53657 → selector #58983 → #81174），也是社区/实测里真正控制命令按钮的表（见 [TModernWarfareOrderableModuleDescriptor.md](TModernWarfareOrderableModuleDescriptor.md)）。本类只有 1 个 MapList，没有 Bool。
- **不是** `TStateEngineModuleDescriptor`：后者是 5 个实例的状态机入口（`ControllerName` / `InitialStateId` / `StateEngineUpdateMode`），管状态起点，不管命令描述符。
- **不是** `TOrderConstantes`：同段 RTTI 的邻居（L8842–8843）是 EXE-only 的运行时单例，11 个 `FXFeedback*` 字段（Reco/Capture/Move/FastMove/MoveAndAttack/ShootPosition/AirplaneAttack/AirplaneShootPosition/Attack/ValidateStrategic/Regen），**NDF 里没有这个类/对象**，与本类无引用。
- **不是** `TSelectionOrderType` / `TOrderUnitSource`（RTTI 里的 TFastHashMap 键值类型，选择/顺序相关；与本类无关）。
- **不是**旧文档 `05-identity-logic.md` 里说的「命令许可」：那份旧文档只写 `TModernWarfareOrderableModuleDescriptor`，没有本类。

## 2. 全库普查

| 项目 | 值 |
|---|---:|
| 对象总数 / 类 / 属性 | 126,019 / 375 / 1,996 |
| `TOrderDescriptorManager` 对象 | **1**（#113840） |
| class index | **268** |
| top 对象 / 其中本类 | 30,258 / 1（index 24,072） |
| 单实例类 | 144 个 |
| 声明属性 / 实际填充 | 1 / 1 |
| MapList 长度 / 不同 key | 13 / 13 |
| value 直方图 | `{1: 13}` |
| ObjectReference 入边 / 出边 | 0 / 0 |
| EXPR 路径 | 无 |

- `data/reports/schema_reference.json → TOrderDescriptorManager`：`objects=1`，`props=[{prop:"OrderDescriptors", type:"MapList", used:1, total:1, fill:1.0, samples:["MapList[13]"], meaning:"命令描述符（直译）", meaning_source:"auto-full"}]`。
- `data/schema/unit_schema/class_schema_all.json` 与 `archive/shelved/bigmek_data/schema/class_schema_all.json`：`objects:1, property_count:1, properties.OrderDescriptors.types:["MapList"], occurrences:1`。
- `archive/shelved/bigmek_data/schema/component_audit.json`：`count:1, sample_ids:[113840], prop_count:1, missing_props:["OrderDescriptors"]`。
- 对象 `#113840` 的 OBJE offset 17,306,590；下一个对象 `#113841` offset 17,306,818。没有 `ClassNameForDebug`、没有 `_ShortDatabaseName`。

## 3. 唯一声明属性：OrderDescriptors

| 项 | 值 |
|---|---|
| prop id / class_id | 1525 / 268 |
| 声明类型 | **MapList**（NDF type code 0x12）；`value_type` 在解析器里为 None |
| 实际键/值类型 | **Int32 → Int32**（值全部是整数 1；不是 Bool、不是 ObjectReference） |
| 填充 | **1/1**；共 13 对 |
| 键（升序） | `0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 15` |
| 值 | 13 个全部 `1` |
| 0–15 内缺 | `8, 13, 14` |
| 16 及以上 | 无 |

```text
OrderDescriptors (MapList[13], Int32 -> Int32)
  0 -> 1      1 -> 1      2 -> 1      3 -> 1
  4 -> 1      5 -> 1      6 -> 1      7 -> 1
  9 -> 1     10 -> 1     11 -> 1     12 -> 1
 15 -> 1
```

**含义（推测）**：名字直译是「订单描述符」。最自然的读法是一张「订单类型 → 描述符」的全局表：key = 订单类型编号，value = 该订单的某种描述符编号/存在标志/计数。13 个值同为 1，可能是：

1. **布尔启用**（1 = true）：等价于一张 13 个订单类型的白名单；
2. **描述符索引**：13 个订单都指向 1 号描述符/默认描述符；
3. **计数**：每个订单恰有 1 个描述符；
4. 某个枚举值 1。

**哪一种无法区分**：schema_reference 的 『命令描述符（直译）』只是 auto-full 的直译，不是官方说明；EXE 中也没有任何读取这张表的代码可看。

**怎么改**：`OrderDescriptors` 是 MapList——按 `(Int32 key, Int32 value)` 增删/改值即可；key/value 都要保持 Int32。改之前：

1. 备份 `data/ndf/everything.ndfbin`；
2. 把原 13 对完整记录（本页与 JSON 有）；
3. 一次只改一个键/值（ODM-T1..T5），务必留对照组；
4. 不要把 value 写成 Bool/字符串/ObjectReference（NDF 写回工具会拒绝或写坏）；
5. 不要在 `/unit` 的模块表里找它（它不在任何单位闭包里）。

**E-001/E-004**：本类所有属性都是内联整数 MapList，没有 `0x09 + 0xAAAAAAAA`、没有 TRAN/IMPR，也没有 ObjectReference；按 IMPR 重解不改变本类任何结论。

## 4. 引用关系（入 / 出 / 共享）

- **出边 = 0**：`OrderDescriptors` 的键和值都是 Int32，没有任何 ObjectReference；本对象无子模块、无字符串字段、无导入字段。对象闭包只有它自己 1 个对象。
- **入边 = 0**：对 126,019 个对象的 ObjectReference（递归穿透 List / MapList / Map，连 Map 的键和值）全量反扫，#113840 的命中为 0。没有 `TModuleSelector.Default`、没有 `Modules`、没有容器指向它。
- **T-34 = 不可达**：T-34-85M #19914 的引用闭包里没有 #113840；它不是单位/公司模块，也没有模块槽。
- **无 EXPR**：按 EXPR 段全量解析得 15,877 条路径（15,875 个不同 oid），没有指向 #113840 的路径。也没有任何路径名含 `OrderDescriptor`。
- **0 入边不等于可删/没用**：它是 `top=true` 的 top-level 单例，EXE 有 `TSingleton<TOrderDescriptorManager>`；这类全局对象靠类单例/顶层加载才是常态（对照：TBase_Apparence_Constante、TDeckAttributes 等同样 0 入边）。但同样也不能仅凭 TSingleton 证明它在用——**是否生效必须实验**。
- **没有 per-unit 覆盖**：全库没有第二个 `TOrderDescriptorManager`，也没有字符串/模块指向它。改它就是改全局唯一一份（如果它被读的话）。

## 5. 键枚举候选：TStateEngineOrderTokenManager（推测，未证实）

EXE 里有一个**订单 token 名**运行时单例 `TStateEngineOrderTokenManager`（RTTI L7637–7638；全局 0x204ABB0）。它的构造器用 47 个连续字段装名字：

- 字段 +0x10（枚举 0）是 `None`（串在 0x1955D00）；
- +0x14 起（枚举 1 起）是 46 个订单名（0x19B104C 起）：`DoNothing, Move, Stop, StandBy, Attack, Attack2, FollowFormation, Shoot, Merge, Regroup, UnloadFromTransport, Land, GoUp, GoDown, MoveAndAttack, SplitCompany, Spread, Reverse, SupplyUnit, AskForSupply, GoGetSupply, EnterDistrict, AirplanePatrol, AirplaneAttack, LoadIntoTransport, LoadUnit, GenericLoadUnit, AirplaneTakeOff, AirplaneEvacuate, AirplaneShoot, BattleGroupDeploy, …`。

如果把 `OrderDescriptors` 的 key 当作这个枚举：

| key | 若枚举是 0=None（按分配） | 若从 DoNothing=0 起（忽略 None） |
|---:|---|---|
| 0 | None | DoNothing |
| 1 | DoNothing | Move |
| 2 | Move | Stop |
| 3 | Stop | StandBy |
| 4 | StandBy | Attack |
| 5 | Attack | Attack2 |
| 6 | Attack2 | FollowFormation |
| 7 | FollowFormation | Shoot |
| 9 | Merge | Regroup |
| 10 | Regroup | UnloadFromTransport |
| 11 | UnloadFromTransport | Land |
| 12 | Land | GoUp |
| 15 | MoveAndAttack | SplitCompany |

**⚠️ 两种对齐只差一项，落到完全不同的订单名**（key=8 是 Shoot 还是 Merge；key=15 是 MoveAndAttack 还是 SplitCompany）。没有任何代码或文档把 `TStateEngineOrderTokenManager` 与 `OrderDescriptors` 连起来；也可能 key 是另一套旧订单类型号/描述符类别号。**不要把上表当成已确认的映射。**

这张候选表也解释不了为什么 0–15 内缺 8/13/14（以及为何没有 16+）；是旧版遗留编号还是有意空缺，未知。

## 6. 怎么用 / 怎么改

1. **定位**：表编辑器按类 `TOrderDescriptorManager` 筛到唯一 `#113840`；或按 id `113840` / 属性 `OrderDescriptors`。没有名字可搜（无调试名/短名/EXPR）。
2. **读**：`python core\ndf_explore.py object 113840 --depth 1` 会显示 `MapList {0: 1, 1: 1, …}`；完整 13 对见 §3。`python core\ndf_explore.py props TOrderDescriptorManager` 显示唯一声明 `1525 OrderDescriptors`。
3. **改**：只改 `OrderDescriptors` 内的整数对。最小实验是 ODM-T1（key=1 的 value 1→0）；再 ODM-T2（删 key）、ODM-T3/T4（加 8/16）、ODM-T5（value 2）、ODM-T6（空表）。每次只变一项。
4. **克隆**：目前只有 1 个实例、0 个 owner，克隆后没有字段需要重接。但克隆出的第二个 top-level 单例是否会被引擎采用、是否会与 #113840 冲突**未测**（ODM-T7）。在 ODM-T7 之前不要用克隆做正式内容。
5. **不要**试图通过给单位加模块/selector 来挂它；它没有 `ControllerName`，不是 `TModuleSelector` 的目标。
6. **保存后验证**：至少重新读回 NDF 确认 MapList 未被写成字符串/浮点；进遭遇战看命令栏、订单校验光标、订单反馈与状态机日志（`OrderToken : ` / `State : `）。

## 7. 坑（清单）

1. **不是模块**：无 ControllerName / selector / Modules；不要往单位/公司挂，也不要在 T-34 的 `/unit` 下钻里找它。
2. **别与 `TModernWarfareOrderableModuleDescriptor` 混**：后者才是 2,227 家公司的 28 个 Bool 命令许可（24 个描述符，实测很可能是按钮开关）；本类只有 1 个 MapList。
3. **别与 `TStateEngineModuleDescriptor` 混**：后者管状态机入口（5 个实例、InitialStateId 等）。
4. **0 入边 ≠ 死数据 ≠ 可删**：`top=true` + `TSingleton` 的全局单例可能是按类加载；要试只能 ODM-T6/T8。
5. **无名字/无 EXPR**：不能按名搜、不能在 EXPR 里找；只能按类/id/top。
6. **value 是 Int32 的 1，不是 Bool 的 True**：写回别塞 Bool；也别把「全 1」直接读成「启用」。
7. **键枚举对齐未证实**：候选表有「0=None」和「忽略 None」两种 0 基对齐，差一位就是不同命令（见 §5）。不要凭名单声称某 key 一定是某条命令。
8. **缺 8/13/14 可能是花招**：不要「顺手补齐」就当作官方行为。
9. **不要原地改后期待只影响某单位**：它是全局唯一表；没有 per-unit 覆盖。
10. **中文译名不权威**：`zh_labels.json` 的「描述符管理器」与 schema_reference 的「命令描述符（直译）」都是自动直译。
11. **无 E-001 风险**：本类无 TRAN/IMPR / ObjectReference 字段；不要因为别处存在 TRAN 误读而怀疑这里的 MapList。
12. **没有消费者证据 ≠ 已确认废弃**：只能写「未找到静态消费者、需实验」，不能写「确认已废弃」。

## 8. 实验规格（全部 `status=not_run`；由 lead 的统一测试通道执行）

| id | 做什么 | 判据 / 备注 |
|---|---|---|
| **ODM-T1-key1-value0** | 只把 key=1 的 value 1→0；进遭遇战看命令栏、订单按钮、移动/攻击、光标与状态机。 | 若为启用表，某命令应消失/变灰/被拒；无变化 → value 非布尔或表未消费/ key 非该含义。 |
| **ODM-T2-delete-key1** | 删除 key=1 整条（不补位）；与 ODM-T1 对照。 | 缺 key 与 value=0 等价 → 集合成员测试；不同 → 稀疏覆盖/回退默认。 |
| **ODM-T3-add-key8** | 追加 `8→1`；按两种候选对齐分别解读（Shoot / Merge）。 | 新命令出现 → key 即该订单号且 1 表启用；无变化 → 枚举不对或表未消费。 |
| **ODM-T4-add-key16** | 追加 `16→1`（SplitCompany 或下一项）；再试 31/32（BattleGroup*）。 | 观察新命令/报错/日志，确立可扩展边界。 |
| **ODM-T5-values-2** | 13 个 value 全改 2（keys 不动）；另做全改 0 对照。 | 仅 value==1 有效 → 布尔；换样式 → 索引；完全不变 → 计数或未消费。 |
| **ODM-T6-empty-list** | `OrderDescriptors` 置空（长度 0）。 | 全禁用/启动失败 → 强消费证据；无变化 → 可能未走该表。 |
| **ODM-T7-clone-singleton** | 克隆 #113840 为新对象 N，试 (a) 原对象 top→false 或删原对象只留 N；(b) 原对象与新 N 都 top=true。 | 原对象仍生效 → 按固定 id/top 取；N 生效 → 可按类重定向；重复报错 → 有唯一性校验。 |
| **ODM-T8-original-top-false** | 只把 #113840 的 top 改 false（对象不动），启动后再恢复。 | 订单行为消失 → top 是加载入口；无差异 → 按类注册取，不依赖 TOPO。 |
| **ODM-T9-order-log-correlation** | 用 ODM-T1/T3 的改法配合状态机日志（`OrderToken : ` / `State : `）记录实际 token 名，与 key 集对照。 | 对应上即获得 key→订单名映射；无对应 → 与状态机 token 无关。 |
| **ODM-T10-baseline-golden** | 不改数据，完整记录原版 #113840 的 13 对与 UI 行为作为基线。 | 所有实验的对照组。 |

## 9. 未解问题

1. key 是哪套枚举？`TStateEngineOrderTokenManager` 的 47 个名字（0=None、1=DoNothing、…）还是另一套旧订单类型号？两种 0 基对齐只有一字之差。
2. 13 个 value 全为 1 是什么：布尔真、描述符索引 1、计数，还是枚举值？
3. **谁在运行期读这张表？** EXE 里没有直接引用实例 0x204E444 或字段名 `OrderDescriptors` 的消费代码；是反射加载、遗留，还是别的数据层在用？
4. 为什么键集缺 8/13/14、且只到 15？有意还是不覆盖？
5. 与同段 RTTI 的 `TOrderConstantes`（11 个 FXFeedback*）是否有语义联系（订单→反馈 FX）？
6. 没有 EXPR、0 入边、top=true 的它是怎么被加载的（TSingleton / top 枚举 / 固定 id）？克隆能否被采用（ODM-T7）？
7. top=false 或删除 #113840 后游戏能否启动、订单是否异常（ODM-T8 / T6）？
8. MapList 的重复键、排序、空表在 NDF 重新打包后是否被接受？
9. 社区（rd_mod、WGRD-Mod-Manager、Mod-Toolkit、TK3600 wiki、Web）都无本类说明——它是否只是 NDF 数据里一个从未被任何已知 mod 用过的类？
10. 「OrderDescriptors / 命令描述符 / 描述符管理器」都是直译，是否能作为用户可见说明？

## 10. 来源、证据与检索边界

**复算 / 原始数据**

- `data/ndf/everything.ndfbin`：SHA-256 `6b829a65…c2c8`；class 268；对象 #113840；prop 1525；13 对键值（§3）；入边 0/出边 0；EXPR 15,877 条路径无 #113840；126,019 对象递归反扫。
- `data/reports/schema_reference.json → TOrderDescriptorManager`（objects=1；MapList used/total 1/1；fill 1.0；samples `["MapList[13]"]`；meaning 命令描述符（直译））。
- `data/schema/unit_schema/class_schema_all.json`、`archive/shelved/bigmek_data/schema/class_schema_all.json`、`archive/shelved/bigmek_data/schema/component_audit.json`（count 1 / sample [113840] / prop_count 1）。
- `docs/UNIT_SCHEMA.md:566`（类清单行）；`docs/NDF_DATA_GRAMMAR.md:51,229–247`（类型码、MapList）；`docs/modules/DEEP_PLAN.md §2–3`；`docs/modules/DEEP_ERRATA.md`（E-001/E-004，本类不适用）。
- `archive/shelved/projects/editor/zh_labels.json:960,1704`（自动中文直译）。
- `archive/shelved/bigmek_data/schema/class_schema_all.json` 与 `archive/research/...` 全部关键字检索见下。

**EXE / RTTI（只读）**

- `archive/shelved/reverse_engineering/re_rtti.txt` L8842–8845（TOrderConstantes / TSingleton 与 TOrderDescriptorManager / TSingleton）；L7637–7638（TStateEngineOrderTokenManager / TSingleton）。
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…82ECDE`，与已安装 exe 同哈希）：类名串 0x19C96B0、字段名串 0x19C96C8；注册 0xCFEA30、0xD03740、0xD038A0、0xCF99A0；工厂 0xD031B0；vtable 0x19C9680；实例全局 0x204E444；类描述符 0x204E2D4；xref 用 `archive/shelved/reverse_engineering/re_xrefs.pkl` + 原始 `find_imm32` 复核。
- 邻居：`TOrderConstantes`（0xCFE980 / 0xD030B0 / 0x204E440；11 个 FXFeedback* 字段 @0x1C–0x44）；`TStateEngineOrderTokenManager`（0x204ABB0；47 个名称字段，0=None，1=DoNothing…；构造代码 0xB6AB…）。
- 相关深档：[TStateEngineModuleDescriptor.md](TStateEngineModuleDescriptor.md) §8.1–8.2（46 个订单名 + 状态名池 + token manager RTTI）、[TModernWarfareOrderableModuleDescriptor.md](TModernWarfareOrderableModuleDescriptor.md)（公司级 28 Bool 命令许可，与本类对照）；`TOrderConstantes` 无独立深档/NDF 对象。

**社区 / 仓库搜索（查过什么）**

- `archive/research/rd_mod-src`（全部 `.md/.h/.cpp/.hpp/.py`）搜 `OrderDescriptorManager|OrderDescriptors`：**0 命中**；`DATA_MODEL.md` 的 order 提及是 Orderable 模块。
- `archive/research/WGRD-Mod-Toolkit-src`（`.md/.cs/.ts/.json`）同搜：**0 命中**。
- `archive/research/WGRD-Mod-Manager-src` 的 Order* 是 Order 文件工具（OrderFileIdentity），与游戏订单无关。
- `docs/`：除本档案外仅 `DEEP_COVERAGE.md`、`UNIT_SCHEMA.md` 的清单行；旧 `05-identity-logic.md` 只写 `TModernWarfareOrderableModuleDescriptor`，无本类。
- 社区 [TK3600 WGRD modding cheat sheet](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)：提到 `TModernWarfareOrderableModuleDescriptor` / `ModernWarfareOrderable` 的公司命令许可，**没有**本类。
- Web 检索（2026-12-22）：`"TOrderDescriptorManager"`、`"OrderDescriptors" Wargame`、`Wargame Red Dragon OrderDescriptors NDF mod`、`"?AVTOrderDescriptorManager"`、`Eugen NDF OrderDescriptorManager` —— 无 WGRD 相关结果（只有通用 “order descriptor” 噪声）。`grep.app` / `Sourcegraph` / GitHub Code Search API 被限流或需要认证，未能检索。
- **结论边界**：社区与仓库文档均无本类；本档案的语义推断仅能基于「类名 + 唯一 MapList 的键值形状 + EXE 的同段订单 token 名单」。必须用 §8 的实验验证后才能把 key/value 的语义写死。
