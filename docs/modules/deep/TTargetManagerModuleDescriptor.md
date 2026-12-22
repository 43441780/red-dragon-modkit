# TTargetManagerModuleDescriptor · 目标管理器模块描述符（公司 `Modules['TargetManager']` 槽）

> 状态 **needs_test** · 置信度 **推测**（结构 / 计数 / 字段 / 引用 / 槽位 / EXE 静态形状为确定；公司级目标管理的具体行为待 TM-T1…T6）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）全库只读重算，2026-12-22。
> 配套 JSON：`data/modules/deep/TTargetManagerModuleDescriptor.json`（全部证据、来源、实验规格与更细的字段结构）。
> 相关旧档：`docs/modules/05-identity-logic.md:79`（T-34 公司 8 槽）；`docs/modules/deep/TTargetCoordinatorModuleDescriptor.md`（易混同类）；`docs/modules/deep/TModuleSelectorFilter.md`。

## 一句话

公司/兵牌容器 `TUniteDescriptor` 的 `Modules['TargetManager']` 槽的最终描述符：全库 **1 个对象 `#81172`**，唯一字段 `ControllerName='TargetManagerController'`；经共享 selector **`#58981`** → 共享 filter **`#81171`**（仅 `ParamId11==2`）被 **2,204 / 2,227 家公司**引用。23 家 `Company_FOB_*` 没有它，**`TUniteAuSolDescriptor` 单位 0 条**。没有可调数值，但 EXE 的 `TTargetManagerModule` 是 0x74 B 有状态运行期模块，不是空壳；它与单位/FOB 级的 `TTargetCoordinatorModuleDescriptor #34412` 是两回事。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TTargetManagerModuleDescriptor`（NDF class_id 195） |
| 实例 | **1** 个：`#81172`（非 top-level；无 `ClassNameForDebug`、无 `_ShortDatabaseName`、无 `InitStage`） |
| 声明属性 | **1** 个：`ControllerName`（TableString；1/1 = `"TargetManagerController"`，NDF strings[19795]，pid 1145） |
| 直接入边 | **1** 条：`TModuleSelector #58981.Default → #81172` |
| 间接入边 | `#58981` 被 **2,204** 处引用：全是 `TUniteDescriptor.Modules['TargetManager']`（2,204 家公司各 1 次） |
| 出边 | 0（叶子描述符，只有内联字符串，没有 ObjectReference） |
| selector | `#58981`：`ControllerName='TargetManagerController'`，`Selection=[#81171]`，`Default→#81172`；无 `InitStage`、无 `_ShortDatabaseName` |
| filter | `#81171` → `Condition #47303` = `ParamEquals_Integer(ParamId=11, ParamValue=2)`；无 `Descriptor`；被 **3 个 selector / 2,491 家公司**共用 |
| 宿主 / 槽 key | `TUniteDescriptor` 的 `Modules['TargetManager']`（key = strings[15213]）；槽索引 2（1,917 家）/ 3（287 家） |
| 谁没有 | 23 家 FOB 公司（`Company_FOB_ANZ #58912` … `Company_FOB_YUG #58978`）；全部 2,204 个 `TUniteAuSolDescriptor`；414 个非公司 `TUniteDescriptor`（Missile/Smoke/Fire/FOB 建筑等） |
| T-34 | `Unit_T34_85M #19914`（25 槽，**无**本槽）→ CompanyUnit → 公司 `Company_T34_85M #53657`（8 槽）→ `Modules[2]{TargetManager}` → `#58981` → `#81172` |
| 运行期 | `TTargetManagerModule`，0x74 B，21 槽 vtable @VA 0x19ccbd8；描述符 vtable @VA 0x19ccb88，0 基第 10 槽 = 0xd7c730（运行期模块构造函数） |

## 2. 对象与全部声明属性

```text
TTargetManagerModuleDescriptor #81172   (class_id 195, top=False)
  ControllerName : TableString = "TargetManagerController"   ; strings[19795], pid 1145
```

- `data/reports/schema_reference.json:18139–18156`：`objects = 1`，`props` 仅 `ControllerName`（type `TableString`，used 1 / total 1，fill 1.0，sample `"19795"`，meaning `模块控制器名`，meaning_source `curated`）。
- `data/schema/unit_schema/class_schema_all.json` 的该类条目：`objects=1, property_count=1, properties.ControllerName.types=['TableString'], occurrences=1`；`docs/UNIT_SCHEMA.md:543` 同（1 实例 1 属性）。
- sample 的 `19795` 是 **TableString 在 NDF STRG 里的索引**，不是字符串字面、不是 import slot/TRAN 下标；解析为 `strings[19795] = "TargetManagerController"`。
- 没有数值、布尔、List、ObjectReference；没有 `_ShortDatabaseName` / `ClassNameForDebug` / `InitStage`。**全库 375 个类名中含 `TargetManager` 的只有本类；1,996 个属性名里没有一个含 `TargetManager`。**
- 全库写 `'TargetManagerController'` 的对象**只有 2 个**：本实例 `#81172` 和 selector `#58981`（两者的 ControllerName）。槽 key 则是另一个字符串 `'TargetManager'`（strings[15213]）。记住槽 key `TargetManager` ≠ ControllerName `TargetManagerController` ≠ 类名 `TTargetManagerModuleDescriptor`。

### 2.1 唯一配对链（全库唯一）

```text
TModuleSelector #58981
  ControllerName : "TargetManagerController"
  Selection      : [ TModuleSelectorFilter #81171 ]
  Default        : -> TTargetManagerModuleDescriptor #81172
  （无 InitStage；无 _ShortDatabaseName）

#58981.Selection[0] = TModuleSelectorFilter #81171
  Condition -> #47303 TModuleSelectorCondition_ParamEquals_Integer
       ParamId    = 11
       ParamValue = 2
  Descriptor : 无（命中后落回 Default）
```

- `#81171` 被 **3 个 selector** 共用，合计 **2,491 家公司**：`#58981`（TargetManagerController，2,204）、`#59376`（TransporterCompanyController，285）、`#74033`（TransporterCompanyController，2）。**不是 TargetManager 专用**，但也不是 GroupableUnit 的 filter（见下条）。
- **“TargetManager 与 GroupableUnit 共用 filter”不成立**：GroupableUnit 的 selector 是 `#58984 → Selection=[#34410]`（OR(`ParamId11 == 1`, `ParamId11 == 2`)，3,741 个 selector 共用）；TargetManager 的 selector 是 `#58981 → Selection=[#81171]`（`ParamId11 == 2` only）。两条链只共享**叶条件** `#47303`：`#34410 → #47305 OR(A=#47302, B=#47303)`，而 `#81171 → #47303`。
- **“filter #58981” 是口误**：`#58981` 是 `TModuleSelector`；filter 是 `#81171`；`#47303` 才是有 `ParamId/ParamValue` 的条件对象。
- `#47303` 全库直接入边 2,231：2,229 个 `TModuleSelectorFilter.Condition` + `#47305 OR.B` 1 条 + `#102816 AND.A` 1 条。它只表示条件叶，范围很广；不要把它当 TargetManager 专用数据。
- `ParamId 11 = 1/2` 分别是什么上下文尚未证定（见 `docs/modules/deep/TModuleSelector.md` 与 `TModuleSelectorFilter.md`）。对 TargetManager 而言，filter 的语义是“只在 11=2 通过”；无 Descriptor 的 filter 惯例是未命中回退 Default，但这在本类上没有实测。

## 3. 引用关系与分布（全库 ObjectReference 重算）

### 3.1 直接入边

| 来源 | 路径 | 条数 |
|---|---|---:|
| `TModuleSelector #58981` | `Default → #81172` | **1**（`#81172` 的唯一直接入边） |
| `TUniteDescriptor`（公司） | `Modules['TargetManager'] → #58981` | **2,204** |
| `TUniteAuSolDescriptor`（单位） | `Modules` 中 key `TargetManager` | **0** |
| 非公司 `TUniteDescriptor`（Missile/Smoke/Fire/FOB 建筑等 414 个） | 同上 | **0** |

- 递归扫描全部 126,019 个对象的 `T_LIST` / `T_MAPLIST` / `T_MAP` / `T_OBJECTREF`：`#81172` 只有 1 条入边（`#58981.Default`），没有公司直挂描述符，没有第二个 selector 指向它。
- `#58981` 的 2,204 条入边全部是 `TUniteDescriptor.Modules`；2204 家 owner 的 `_ShortDatabaseName` 全为 `Descriptor_Company_*`，无例外。

### 3.2 公司覆盖

| 集合 | 数量 | 有 TargetManager |
|---|---:|---:|
| 全部 `TUniteDescriptor` | 2,641 | 2,204 |
| 其中 `Company_*`（`Descriptor_Company_*`） | 2,227 | **2,204（98.97%）** |
| 其中非公司 TUniteDescriptor（Missile/Smoke/Fire/FOB 建筑/其它） | 414 | 0 |
| `TUniteAuSolDescriptor` 可玩单位 | 2,204 | **0** |

- 2,227 家公司中缺 TargetManager 的 23 家恰为全部 FOB 公司：`Company_FOB_ANZ #58912`、`CAN #58915`、`CHINE #58918`、`CZ #58921`、`DK #58924`、`FIN #58927`、`FR #58930`、`HOL #58933`、`ISR #58936`、`ITA #58939`、`JAP #58942`、`NK #58945`、`NOR #58948`、`OTAN #58951`、`POL #58954`、`RDA #58957`、`RFA #58960`、`ROK #58963`、`SA #58966`、`SWE #58969`、`UK #58972`、`Varsovie #58975`、`YUG #58978`。
- FOB 公司是 7 槽基础公司（`UnitListCompany / Label / GroupableUnit / StateEngine / ModernWarfareOrderable / IAStratModule / Selection`），没有 TargetManager 也没有 `UnitMovingType`；不要把“缺它”当数据损坏，也不要未测就补上。
- **2,204 家公司 ≠ 2,204 个可玩单位**：数字相同是巧合；2,204 个 `TUniteAuSolDescriptor` 的单位槽里是 `Modules['TargetCoordinatorModule']`，不是 `TargetManager`。

### 3.3 槽位索引与原因

- 0 基索引 **2**：1,917 家（8 槽公司，无 `TransporterCompany`）：`UnitListCompany, Label, TargetManager, StateEngine, ModernWarfareOrderable, GroupableUnit, IAStratModule, Selection`。
- 0 基索引 **3**：287 家（9 槽公司，有 `TransporterCompany`，它插在 `Label` 前）：`UnitListCompany, TransporterCompany, Label, TargetManager, StateEngine, …`。
- 逐家验证：索引 3 ⇔ 有 `TransporterCompany`（287/287 一致）；索引 2 ⇔ 无（1,917/1,917 一致），0 不一致。**按 key 查，不按索引抄。**
- `UnitMovingType` 分布（2,204 家 owner）：1 步兵 372；2 轮式重 49；3 轮式轻 293；5 履带 516；6 空中 541；7 两栖轮 143；8 两栖履带 258；9 海军 32。与 2,204 个 `TUniteAuSolDescriptor` 的分布相同，覆盖全类型、没有排除某一类。

### 3.4 典型样本

- **T-34**：`Unit_T34_85M #19914`（`TUniteAuSolDescriptor`，25 槽，**无** TargetManager）`Modules[8]{CompanyUnit}` → `#28610 TModuleSelector` → Default `#41577 TCompanyUnitModuleDescriptor` → `CompanyDescriptor #53657 Company_T34_85M`（`TUniteDescriptor`，8 槽）→ `Modules[2]{TargetManager}` → `#58981` → `#81172`。
- **`#53657` 的 8 槽**：`[0] UnitListCompany #58979 · [1] Label #70656 · [2] TargetManager #58981 · [3] StateEngine #58982 · [4] ModernWarfareOrderable #58983 · [5] GroupableUnit #58984 · [6] IAStratModule #21184 · [7] Selection #20882`。
- **有 TransporterCompany 的 9 槽样本**：`Company_AMX13_VTT #47520` → `UnitListCompany, TransporterCompany, Label, TargetManager, …`，TargetManager 在索引 3，仍指向 `#58981`。
- **FOB 反例**：`Company_FOB_ANZ #58912` 7 槽，无 TargetManager。
- 公司对象本身不共享：`#53657` 的直接入边只有 `#41577.CompanyDescriptor` 1 条。共享的是 selector/描述符/filter 链。**要局部改，只在克隆公司的 `Modules` 里增删 `TargetManager` 项。**

### 3.5 `#81171` 的共用面

| selector | ControllerName | Default | owners |
|---|---|---|---:|
| `#58981` | `TargetManagerController` | `#81172 TTargetManagerModuleDescriptor` | **2,204** |
| `#59376` | `TransporterCompanyController` | `#81457` | 285 |
| `#74033` | `TransporterCompanyController` | `#89634` | 2 |
| **合计** | | | **2,491** |

因此改 `#81171` 的 Condition、清空 Selection 或重连，会同时影响 TargetManager 和两个 TransporterCompany selector 的 2,491 家公司；不要原地试。

## 4. 与 `TTargetCoordinatorModuleDescriptor` 的对照（最关键的近名陷阱）

| 项 | **TTargetCoordinatorModuleDescriptor** | **TTargetManagerModuleDescriptor（本类）** |
|---|---|---|
| 描述符 | `#34412`（1 个） | `#81172`（1 个） |
| ControllerName | `TargetCoordinatorController`（strings[10421]） | `TargetManagerController`（strings[19795]） |
| selector | `#20861` | `#58981` |
| filter / 门槛 | `#34410 → OR(P11=1, P11=2)`（两个上下文） | `#81171 → P11=2` only（`#47303`） |
| 宿主 / 槽 key / 索引 | `TUniteAuSolDescriptor.Modules['TargetCoordinatorModule']`（2,204，索引 3）+ 23 FOB 建筑 `TUniteDescriptor`（索引 10） | `TUniteDescriptor.Modules['TargetManager']`（2,204 公司，索引 2/3） |
| 谁没有 | 公司、导弹、火/烟、幽灵等 | 单位、23 家 FOB 公司、导弹、FOB 建筑等 |
| 运行期类 | `TTargetCoordinatorModule`，0x28 B，21 槽 vtable @0x19cca20 | `TTargetManagerModule`，0x74 B，21 槽 vtable @0x19ccbd8 |
| 描述符 vtable 第 10 槽 | `0xd7c680` | `0xd7c730` |

- 两个 owner 集合**完全不相交**：一个是 2,204 个 `TUniteAuSolDescriptor` + 23 个 FOB 建筑；一个是 2,204 家 `TUniteDescriptor` 公司。数据上没有直接 ObjectReference 关系；运行时是否合作未测。
- **旧公司档的一句话需要校正**：`TCompanyUnitModuleDescriptor` 旧档里个别句把 TargetManager 写成挂在“全部非 FOB 的 `TUniteAuSol` 单位 / `TUniteAuSol` 单位再加 TargetManager”。全库重算：`#58981` 的 2,204 条入边全部来自 `TUniteDescriptor` 公司对象，`TUniteAuSolDescriptor` 0 条。请以本档/原始 NDF 为准。
- rd_mod 的 FPV 实测说 `TargetManager +0x10` 是**状态数据**、不是当前目标 UID；“StateEngine 当前 order 的 `TAttackOrderParameters +4` 才是当前指定/原生获取目标（单位或公司 UID）”。不要反过来把 `+0x10` 当目标字段。

## 5. EXE 侧静态证据（只读扫描 + 反汇编，未运行游戏）

**文件**：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`。根 exe + `Data\PC\*` 下 10 个构建共 **11 个可读 exe**，每个都含 `2×TTargetManagerModuleDescriptor`、`1×TTargetManagerModule@`、`1×TargetManagerControllerName`、`1×TargetManagerModuleName`。绝对地址仅属本 hash 的构建。

- ASCII 串：`TargetManagerControllerName @0x19a6914`（file 0x15a5d14）；`TargetManagerModuleName @0x19ad664`（file 0x15aca64）；`TTargetManagerModuleDescriptor @0x19ccc2c`（file 0x15cc02c）。
- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt:9106–9107`）：`TTargetManagerModuleDescriptor@IA@Eugen@@ @0x1efeecc`、`TTargetManagerModule@IA@Eugen@@ @0x1efef04`；其前后还有 `TTargetFinder`、`TTargetCoordinatorModule*`、`TTargetAirplane`、`TTargetHelico` 等相邻 RTTI 名，只说明同一 target 命名群，不证明类间继承/调用关系。
- vtable：描述符 `@0x19ccb88`（19 槽；vtable 前一字 `0x19ccb84` 是 COL 指针 `0x1bcf0d8`）；运行期 `TTargetManagerModule @0x19ccbd8`（21 槽）。描述符 **0 基第 10 槽 = 0xd7c730**，即运行期模块构造函数（与 TargetCoordinator 的 `0xd7c680` 同构）。
- 构造函数 `0xd7c730`：分配 **0x74 B**（`call 0x529250`）、调基类 `0xb05f60`、写 `vptr=0x19ccbd8`；清零 `+0x14,+0x1c,+0x20,+0x28,+0x30,+0x34,+0x3c,+0x44,+0x48,+0x50,+0x58,+0x5c`；`lea ecx,[esi+0x60]; call 0x4f6d70` 初始化内嵌对象；`and byte [esi+0x70],0xf8`；清零 `+0x64,+0x68,+0x6c`。⇒ 不是空壳。
- 状态例程（vtable 槽 2/5/7/3/4/6/8；`0xd75680`、`0xd74bd0`、`0xd767c0`、`0xd73fb0`、`0xd75120`、`0xd73100`、`0xd731f0`）读/写：
  - `+0x68` 4 B float（构造清零，0.0）；`+0x64`、`+0x6c` 4 B dword；
  - `+0x10` / `+0x24` / `+0x38` 三个 **4 字节元素数组**；
  - `+0x4c` 列表：元素 **0x14 B**，记录内 `+0x10` = count dword、`+0xc` = 指向 4 字节元素数组的指针；
  - `+0x60` 内嵌对象、`+0x70` 低 3 位标志。
- 另有 vtable 槽 17（`0xd88280`）在 `+0x44/+0x48` 的 4 字节数组里查找并置 `+0x70` 的 bit `0x02`；槽 14（`0xd87d00`）在 `+0x64==0` 时用 `0xd7fe40(+8)` 解析并缓存。**这些是布局/操作事实，不是字段名元数据**：不能把某个数组断定为“目标 UID/可见性候选/玩家分组”，也不知道 `+0x68` float 是不是时间。
- rd_mod：`WEAPON_TARGET_SYSTEM.md:98` 把 `TTargetManagerModuleDescriptor / TTargetCoordinatorModuleDescriptor` 并列“目标管理 / 原生目标管理实现”；`DATA_MODEL.md:94` 记 `TargetManager / TTargetManagerModuleDescriptor / 2,204 / 目标管理`；`FPV.md:42` 与 `fpv.md:109,166` 说当前目标在 StateEngine 的 order（`TAttackOrderParameters +4`），TargetManager `+0x10` 是状态数据；`tools/runtime/fpv/live.h:171–179` 的注释说 StateEngine order 是 “current explicit/native acquired target, not the TargetManager's visibility candidates”。
- 手写/导出样本：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:1245–1255` 的公司段内联 `TargetManager = TModuleSelector(ControllerName='TargetManagerController'; Selection=[TModuleSelectorFilter(Condition=&object_6)]; Default=TTargetManagerModuleDescriptor(ControllerName='TargetManagerController'))`，可由 Toolkit/导出层接受。
- 边界：只能证明运行期类存在、大小 0x74 B、有状态容器/读写例程；**不能证明**它到底如何选目标，也不能证明删槽的后果。细节见 JSON 的 `runtime_class_evidence`。

## 6. 怎么用 / 怎么改

### 6.1 克隆公司（最常用）

- 原样保留 `Modules` 里的 `TargetManager` 项（→ `#58981` → `#81172`）即可。不要为克隆改动共享 `#81172/#58981/#81171/#47303`。
- 公司对象自身不是共享的（`#53657` 只被 `#41577.CompanyDescriptor` 引用 1 条），但它的 `Modules` 值是共享模块链。克隆公司**不会**自动克隆 selector/描述符。
- 只影响一家公司的做法：在该公司的 `Modules` 里**增加/删除 `TargetManager` 这一项**；不动共享对象。

### 6.2 从零拼或自建链

```text
Modules += { 'TargetManager' -> TModuleSelector #58981 }      # 最稳，直接复用
# 或私有链（要改门控时）：
TModuleSelector{ ControllerName='TargetManagerController',
                 Selection=[clone(#81171 → Condition #47303)],
                 Default=clone(#81172, ControllerName='TargetManagerController') }
```

- 槽 key 必须精确是 `'TargetManager'`（strings[15213]）；不要写 `'TargetManagerController'` 或类名。
- selector 与 descriptor 的 `ControllerName` 保持同名（`TargetManagerController`）；要不要改这两个名去换行为未测，见 TM-T4。
- 要改选择条件：克隆 selector + filter（`#81171` 被 3 个 selector 共用）；Condition 可复用 `#47303` 或克隆它。`#47303` 有 2,231 条直接入边，别原地改。
- 槽位按 key 找：T-34 公司在 index 2；有 TransporterCompany 的公司在 index 3。

### 6.3 删除 / 加给 FOB

- 公司克隆里删 `TargetManager` 项 → 仅该公司；后果未知（TM-T1）。
- 23 家 FOB 公司本来没有；要测试，克隆 `Company_FOB_ANZ #58912` 再加 `TargetManager → #58981`（TM-T2）。不要改原版 FOB。
- 若删公司槽后公司仍可加载，不代表“这个模块无作用”的证明；它只说明槽不是硬性加载条件。需看选敌/命令行为。

### 6.4 没有可调字段

本类只有 `ControllerName`：没有范围、优先级、目标数上限、权重、冷却等 NDF 字段。想调目标行为应去看：
公司 `StateEngine` 订单（当前目标所在）、单位 `TargetCoordinatorModule`、`WeaponManager → Turret* → MountedWeapon → TAmmunition`、`ScannerConfiguration` / `ModernWarfareScannerModuleDescriptor`、`FlagsModuleDescriptor.initialFlagSet`、`ModernWarfareDamageModuleDescriptor.IsTargetableAsBoat` 等；不要改 ControllerName 猜效果。

### 6.5 当前 `/unit` 模型

`data/editor/project.json` 只有 `Unit_T34_85M` 的 **206** 个扁平整形模块（1 个 unit、3 external），没有公司对象；其中没有 `TargetManager` / `ttargetmanagermoduledescriptor_81172`（只有 TargetCoordinator 3 处）。这是公司层未纳入当前投影，不是 NDF 没数据。若要把本类接进对象页，需先把 `TUniteDescriptor` 公司对象（`#53657` 等）纳入展平模型；不要把 TargetManager 塞进单位的 25 个槽。

## 7. 坑 / 禁止项

1. **不是 `TTargetCoordinatorModuleDescriptor`**：`#81172 / TargetManagerController / #58981 / #81171` 只给公司 `TUniteDescriptor`；`#34412 / TargetCoordinatorController / #20861 / #34410` 给 `TUniteAuSolDescriptor` + 23 FOB 建筑。owner 集合不相交。
2. **旧档单位/公司混写**：说“非 FOB 的 `TUniteAuSol` 单位都有 TargetManager”是错的；`TUniteAuSolDescriptor` 0 条，2,204 条全是 `TUniteDescriptor` 公司。
3. **别把 `#58981` 叫 filter**：`#58981` = `TModuleSelector`；`#81171` = filter；`#47303` = `ParamEquals_Integer` 条件叶。
4. **不要原地改共享对象**：`#81172`（2,204 家公司间接用）、`#58981`（2,204 条入边）、`#81171`（3 个 selector / 2,491 家）、`#47303`（2,231 条入边）。编辑器保存后会全库生效。
5. **不是 GroupableUnit 的 filter**：`#58984 → #34410`（OR P11=1,2）；`#58981 → #81171`（P11=2）。只共享叶条件 `#47303`（经 `#34410 → #47305.B`）。
6. **只有 `ControllerName`**，没有数值/布尔/引用；别改字符串找“目标参数”。
7. **`TargetManager` 是槽 key**（strings[15213]），不是 ControllerName，也不带 `Controller` 后缀。
8. **槽位可变**：1,917 家 index 2，287 家 index 3（有 TransporterCompany 时）；按 key 查。
9. **不是所有公司都有**：23 家 FOB 公司 7 槽无 TargetManager；不要未测回填或当损坏。
10. **2,204 是公司数**，不是单位数；单位侧有 2,204 个但用的是 `TargetCoordinatorModule`。
11. **`ParamId11==2` 只是门控**：`#81171` 无 Descriptor，惯例命中落 Default；未命中/命中/上下文语义未实测（TM-T3）。不要假设它所有时候都创建，也不要改共享 filter 来“关掉某个单位”。
12. **单字段 ≠ 空壳**：`TTargetManagerModule` 0x74 B、21 槽 vtable、多个状态数组/容器和读写例程；删槽后果未知（TM-T1/T2）。
13. **当前攻击目标不在 TargetManager**：rd_mod FPV 实测从 StateEngine 的 order `TAttackOrderParameters+4` 读当前目标；TargetManager `+0x10` 是状态、不是目标 UID。
14. **EXE 地址会漂移**：0xd7c730/0x19ccbd8 只对 hash `fe70…ecde` 的构建负责；11 个 exe 都有相同字符串计数，别把 VA 当跨版本事实。
15. **当前 `/unit` 不显示公司模块**：`project.json` 只有单位，不含公司；不要因此以为 NDF 没这个对象，也不要往单位槽里伪造。

## 8. 实验规格（全部 `not_run`）

| id | 实验 | 看什么 |
|---|---|---|
| **TM-T1-remove-company-slot** | 克隆 T-34 单位→公司链；A 原样，B 只从克隆公司 `Modules` 删 `TargetManager` 键（其余 7 槽、共享对象不动）。进军械库、部署、选中/移动、手动攻击、攻击移动、停火再交战、分合编。 | B 是否加载/报错/崩溃？公司级自动选敌/命令是否变化？ |
| **TM-T2-add-slot-to-FOB-company** | A=克隆 `Company_FOB_ANZ #58912`（7 槽，无）；B=在 `Modules` 加 `TargetManager→#58981`。部署 FOB，试选中/补给/占领/被攻击。 | 加载/崩溃？FOB 会获得什么目标行为？缺槽是硬性还是未配？ |
| **TM-T3-selector-gate-and-P11-context** | 克隆 `#58981`+`#81171`：A 原样；B `Selection=[]`；C filter Condition=`#47302`（P11=1）；D `#47303`（P11=2）；E 在 D 上再加 Descriptor 覆盖。军械库 vs 战场观察。 | 11=1/2 是什么上下文；未命中是回退 Default 还是模块消失；Descriptor 是否覆盖。 |
| **TM-T4-clone-chain-and-controller-name** | 克隆 selector+descriptor，公司槽指克隆：A 两侧同名；B 仅 descriptor 改错；C 仅 selector 改；D 两侧都改成同个别名。 | 模块是否创建、是否报 controller 缺失/崩溃；ControllerName 是否必须一致。 |
| **TM-T5-company-vs-unit-division** | 2×2：A 原样；B 删公司 TargetManager；C 删单位 TargetCoordinatorModule（`#20861` 链）；D 都删。接敌 5 次，比较选敌速度/切换/多武器分工/攻击移动/手动攻击。 | 两个目标模块是否分工/互补/之一冗余。 |
| **TM-T6-runtime-state-save-load** | 接敌产生状态后，战斗保存、读档；比较有/无公司 TargetManager 的克隆组。 | 是否读档异常、候选/目标状态是否保留；0x74 B 状态是否参与存档。 |

所有 `status` 均为 `not_run`；仅实验规格，未启动游戏、未改 NDF。

## 9. 未解问题

- `TTargetManagerModule` 的具体职责：可见性候选、目标分配、目标共享、AI/UI 辅助？类名和 rd_mod 的 “visibility candidates” 注释只给方向。
- 公司 TargetManager 与单位 TargetCoordinator 在运行时是否合作？数据无直接引用，未测。
- `+0x10/+0x24/+0x38` 三个 4 B 数组、`+0x4c` 的 0x14 B 记录列表、`+0x64/+0x68/+0x6c`、`+0x70` 标志分别是什么？哪些是目标 UID/候选/玩家分组/时间？无符号。
- `ParamId11` 1/2 各是什么上下文？为何 TargetManager filter 只在 2 通过、而 TargetCoordinator 两者都通过？
- 为什么 23 家 FOB 公司恰好没有 TargetManager？硬性、故意还是历史遗留？加回会怎样？
- 删除公司 TargetManager 槽的后果：加载失败/命令失效/自动选敌失效/静默退化？（TM-T1）
- ControllerName 是否只是校验还是分派键？selector 与 descriptor 不同名会怎样？（TM-T4）
- 无 Descriptor 的 filter 未命中到底回退 Default 还是关闭？本类 filter 只有 P11=2 会不会导致特定上下文没有 TargetManager 实例？（TM-T3）
- 0x74 B 运行期对象里未在序列化例程出现的那批字段（`+0x44/+0x48` 数组、`+0x50/+0x58/+0x5c` 等）是什么状态？
- 当前 `/unit` 公司层未纳入；若要接续对象页，需要展平 `TUniteDescriptor` 公司及其模块链。

## 10. 来源 / 证据（详版见 JSON）

- `data/reports/schema_reference.json:18139–18156`；`data/schema/unit_schema/class_schema_all.json`（objects=1, property_count=1）；`docs/UNIT_SCHEMA.md:543`。
- `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a031…9dc2c8`）：本次全库递归重算（375 类 / 1,996 属性 / 126,019 对象）；所有计数、槽位、T-34 链与 `UnitMovingType` 分布均由脚本重算。
- `docs/modules/05-identity-logic.md:79`；`data/modules/deep/` 下的 `TTargetCoordinatorModuleDescriptor.json` / `TModuleSelectorFilter.json` / `TModuleSelector.json` / `TGroupableUnitModuleDescriptor.json` / `TCompanyUnitModuleDescriptor.json` / `TTransporterCompanyModuleDescriptor.json` / `TUniteDescriptor.json` / `TUniteAuSolDescriptor.json`，对应同名 `.md` 在 `docs/modules/deep/`。
- `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md:98`；`DATA_MODEL.md:94`；`FPV.md:42`；`fpv.md:109,166`；`tools/runtime/fpv/live.h:171–179`；`mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:1245–1255`。
- `archive/shelved/reverse_engineering/re_rtti.txt:9102–9107`；`re_xrefs.pkl`；本机只读 `WarGame3.exe`（30,103,040 B，SHA-256 `fe70e785…ecde`）+ 10 个 `Data\PC` 构建的只读字符串计数（未运行游戏）。
- Web 检索（TTargetManagerModuleDescriptor / TargetManagerController / TargetManagerModule / TargetManager + Wargame Red Dragon mod / TargetManager + TargetCoordinator 等）：未找到字段级/行为级公开说明；只找到同名无关软件、3DM moddingSuite 帖（摘要只提 `TargetCoordinatorModule : constant among all unit instances.`）等。检索过的关键词与结果记在 JSON 的 sources。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://bbs.3dmgame.com/thread-4176597-12-1.html —— 3DM《战争游戏：空地一体战 - mod修改工具moddingSuite(简单介绍和使用)》：搜索摘要仅提 TargetCoordinatorModule，未提 TargetManager（正文抓取空）
- https://download.csdn.net/download/weixin_35747785/86353713 —— 《红龙修改数据文档v2.81》搜索摘要（未找到 TargetManager 字段说明）
