# TGroupableUnitModuleDescriptor · 可编组单位模块描述符（深度档案）

> 状态：`needs_test`（静态 / 文档 / EXE 研究完成，未进游戏；rd_mod FPV 旁证单列） · 置信度：**确定（结构）**；运行期语义有 rd_mod 旁证、细节为推测 · 作者：`deep-groupableunit` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性；本类 class_id=197）全库重算 + `data/reports/schema_reference.json` + 仓库文档 + rd_mod 归档 + EXE 只读字符串 / RTTI。
> **没有启动游戏；§10 tests 全部是待执行规格（not_run）。**

---

## 0. 一句话

**`Company_*` 的 `Modules['GroupableUnit']` 槽唯一终点**：全库只有 **1 个实例 #81175**，唯一属性 `ControllerName = "GroupableUnitController"`，经**唯一 selector #58984** 被**全部 2,227 家公司**共享；2,204 个兵卡 `TUniteAuSolDescriptor` 一个都没有。

它是**公司运行期的“可编组”状态占位**，不是组大小 / 合并半径 / 命令开关表——那些数值分别在公司的 `UnitListCompany` 与 `ModernWarfareOrderable` 里。**删掉它会让公司逻辑崩溃**（rd_mod FPV 2026-12-08 实测：BE4C2A），不是可以随手删的 UI 开关。

```text
TUniteDescriptor (Company_*, 2,227 家)
  Modules['GroupableUnit']                       0 基索引 2 / 5 / 6（FOB / 8 槽 / 9 槽）
    └─ TModuleSelector #58984                    ControllerName = GroupableUnitController
         ├─ Selection[0] → TModuleSelectorFilter #34410
         │                    Condition → OR(#47302, #47303)
         │                    #47302 = ParamEquals_Integer(ParamId=11, ParamValue=1)
         │                    #47303 = ParamEquals_Integer(ParamId=11, ParamValue=2)
         └─ Default → TGroupableUnitModuleDescriptor #81175
                        { ControllerName = "GroupableUnitController" }
                        → 0 条 ObjectReference 出边
                        → 运行期 TGroupableUnitModule（RTTI 存在；字段未知）
```

---

## 1. 它做什么：公司编组状态占位，不是组规模表

1. **它是公司的基础槽。** 2,227/2,227 个 `Company_*` 都有 `Modules['GroupableUnit']`；7 槽 FOB 公司也有；2,204 个可出兵兵卡没有、414 个非公司 `TUniteDescriptor` 也没有。也就是说，玩家看到的“单位卡”（`TUniteAuSolDescriptor`）并不直接挂本类，而是它的公司实体（`TUniteDescriptor`，通过 `CompanyUnit` 链）才挂。
2. **它没有数值。** 全类只声明 `ControllerName` 一个属性，1/1 填充，值为 `GroupableUnitController`。没有组大小上限、合并半径、队形、开关、列表或对象引用。
3. **它是运行期必需状态。** rd_mod 的 FPV 在克隆公司上把编组 / 合并 / 拆分 / 跟随队形 / 散开等命令用 `ModernWarfareOrderable` 的 Bool 全禁掉后，再删除 `GroupableUnit`，游戏在 **BE4C2A** 的 company 行为谓词处空指针崩溃；恢复模块就正常（`FPV.md` L9、L22；`build_data.py` L186-198）。所以它不能当成“编组按钮”来删。
4. **它有运行期类。** `re_rtti.txt` L7087-7088 有 `TGroupableUnitModuleDescriptor` / `TGroupableUnitModule`；EXE 字符串有 `GroupableUnitControllerName`、`GroupableUnitModuleName`、`TGroupableUnitModuleDescriptor`；`StateEngineUpdater.cpp` 的调试串还有 `GroupableOrdersHidden : `（含义未确认，见 open_questions）。
5. **名字同族但无数据连接。** `Group` 也用于 WargameGroup：唯一 `TUniteDescriptor #114246` 的 `GroupModule → TGroupModuleDescriptor #114256 (GroupController)` 和 `StateEngineGroup → #114257 (StateEngineGroupController, GroupIdle)`。NDF 里本类与它没有任何引用；不要因为名字相近就把两者当同一物。

### 1.1 它不是谁：最容易混淆的 6 个邻居

| 类 / 槽 | 是什么 | 与本类的关系 |
|---|---|---|
| `TUnitListCompanyModuleDescriptor`（7 个模板，`UnitListCompany` 槽，直挂） | **公司规模 / 间距**：`NbUniteInCompagnieToSpawn`、`NbUniteInCompagnieMax`、`CompanyMergeRadius`、`EspaceEntreMembreCompany`、`CanBeSupplied` | 用户要找的“组大小上限”在这里，不在本类。T-34 模板 #58979 = ToSpawn 1 / Max 4 / 26000 / 4000 / True |
| `TModernWarfareOrderableModuleDescriptor`（24 个，`ModernWarfareOrderable` 槽 → selector） | 29 个命令 Bool；`CanMerge` / `CanSplitCompany` / `CanFollowFormation` / `CanSpread` 等 | 能否合并 / 拆分 / 跟随 / 散开的命令许可；FPV 的禁编组改这里，保留本类 |
| `TGroupeCombatModuleDescriptor`（372 实例，`GroupeCombat` 槽） | **步兵班组**（squad 的成员、模型、武器） | 不是“组”，无引用；不要混 |
| `TGroupModuleDescriptor`（1 实例 #114256，`WargameGroup` 的 `GroupModule` 槽） | WargameGroup 单例的组模块；`ControllerName=GroupController`、`_ShortDatabaseName=WargameGroupModuleDescriptor` | 无 NDF 引用；Group* 状态在它的 StateEngine 上 |
| `TLinkTeamModuleDescriptor`（3 实例，`LinkTeam` 槽，直挂） | 运行期 **gameplay team** 归属 UID（TLinkTeamModule `+0x10`） | 无 selector、无引用；不是本类 |
| `TStateEngineModuleDescriptor`（5 实例） | 状态机（`CompanyInit` / `UnitIdle` / `UnitAirplaneIdle` / `GroupIdle`） | WargameGroup 用 #114257；`GroupableOrdersHidden` 调试串在这条链；不引用本类 |

### 1.2 用户想改的“编组 / 组大小”实际在哪

| 想改什么 | 实际对象 / 槽 | 字段（全部在别类） |
|---|---|---|
| 一卡初始几台 / 最多并成几台 | 公司 `UnitListCompany`（直挂 `TUnitListCompanyModuleDescriptor`，全库 7 个模板） | `NbUniteInCompagnieToSpawn` = 初始；`NbUniteInCompagnieMax` = 上限（T-34 1/4；固定翼 #77119 1/1） |
| 合并距离 / 成员间距 | 同上 | `CompanyMergeRadius`（T-34 26000）、`EspaceEntreMembreCompany`（T-34 4000）；Toolkit 给了人话“company-merging distance / distance between company members” |
| 是否允许合并 / 拆分 / 跟随队形 / 散开 | 公司 `ModernWarfareOrderable`（`TModernWarfareOrderableModuleDescriptor`） | `CanMerge` / `CanSplitCompany` / `CanFollowFormation` / `CanSpread`（原版 24 套，公司 2,227 家用；无显式 False） |
| 编组命令 / 状态 | `StateEngine`、`WargameGroup` / `TGroupModuleDescriptor` | `CompanyInit`、`GroupIdle`、`GroupMove`/`GroupMerge`/`GroupSplit` 等 Group* 状态名（EXE）；与本类无 NDF 引用 |
| “可编组”这个状态槽本身 | **本类 `TGroupableUnitModuleDescriptor`** | 没有字段：`ControllerName` 是唯一属性 |

> 来源：Toolkit `units.md` §Command and company（L93-101）；`TUnitListCompanyModuleDescriptor`、`TModernWarfareOrderableModuleDescriptor` 深档；本档案全库统计。

---

## 2. 唯一实例与全部声明属性

| id | 类 | 声明属性 | 值 | NDF string idx | 入边 | 出边 |
|---:|---|---|---|---:|---:|---:|
| **81175** | TGroupableUnitModuleDescriptor（class_id=197） | `ControllerName`（TableString） | `GroupableUnitController` | 19797 | 1（selector #58984.Default） | **0** |

- **该类只声明 1 个属性**（PROP #1160 `ControllerName`），1/1 填充；`schema_reference.json` 条目：`objects=1`、`props=[ControllerName, TableString, used=1, total=1, fill=1.0, sample 19797]`；`docs/UNIT_SCHEMA.md` L544 为 `| TGroupableUnitModuleDescriptor | 1 | 1 | ControllerName |`。
- **没有别的字段**：没有 `_ShortDatabaseName`、`ClassNameForDebug`、`DescriptorId`、`InitStage`、`Label`、`Optional` 等；对象也没有 `top` 导出名。**没有** `NbUniteInCompagnieMax`、`GroupSize`、`MaxGroupSize`、`CompanyMergeRadius`、`CanMerge`、`GroupId` 之类的字段——不要因为名字或旧猜测往里加。
- 属性是**内联 TableString**，不是 ObjectReference。所以本类对象**无任何引用出边**；唯一的“值”就是字符串索引 19797。
- 全库精确等于 `GroupableUnit` 的字符串只有 1 条（idx 15215，`Modules` 的 key），精确等于 `GroupableUnitController` 的只有 1 条（idx 19797，属性值）；没有别的 NDF 字符串含 GroupableUnit。

`ControllerName` 详细说明见 JSON `key_fields`；这里再强调：它是**分派键**——引擎按它把 `Modules['GroupableUnit']` 实例化成运行期 `TGroupableUnitModule`。改 `ControllerName` 没有原版样本，加载 / 行为未测（GU-T3）。

---

## 3. 引用关系：1 条直接入边 / 0 条出边；selector 被 2,227 家引用

### 3.1 出边 = 0

唯一属性 `ControllerName` 是 TableString；全库递归扫描（所有对象的全部属性，递归 List/Map/MapList）没有从 #81175 出来的 ObjectReference。

### 3.2 入边 = 1：`TModuleSelector #58984.Default`

| 对象 | 类 | 属性 | 值 |
|---:|---|---|---|
| **58984** | TModuleSelector | `ControllerName` | `GroupableUnitController` |
|  |  | `Selection` | `[#34410]`（TModuleSelectorFilter） |
|  |  | `Default` | `#81175`（TGroupableUnitModuleDescriptor） |
|  |  | 未写 | `_ShortDatabaseName`、`InitStage` |

- 全库 **ControllerName=`GroupableUnitController` 的 TModuleSelector 只有这 1 个**（33 种 selector controller 里占 1 个）。
- **filter #34410**：只写 `Condition → #47305`，**没有** `Descriptor` 覆盖。`#47305 = TModuleSelectorCondition_OR{A=#47302, B=#47303}`；`#47302 = ParamEquals_Integer(ParamId=11, ParamValue=1)`、`#47303 = ParamEquals_Integer(ParamId=11, ParamValue=2)`。
- 即：**本 selector 在 ParamId=11 等于 1 或 2 时放行**（两者是什么场景未解，TModuleSelector 深档也是推测）。
- **共享 filter**：#34410 被 **3,741 个 selector** 的 `Selection[0]` 引用（21 种 ControllerName）：WeaponManager 2,008、MouvementHandler 559、MissileCarriage 489、Fuel 281、Damage 209、IAStrat 78、Scanner 26、ModernWarfareOrderable 24、Visibility 20、ModernWarfareSupply 18、CriticalEffect 9、Halo 5、StateEngine 4、Transporter 3、CommandManager 2，以及 TargetCoordinator / Inflammable / Capturable / AttacheAeroport / ScannerConfiguration / GroupableUnit 各 1。**不要改它。**

### 3.3 谁引用 selector #58984：2,227 家 `Company_*`，按槽索引分布 2 / 5 / 6

全库递归扫描指向 #58984 的边 = **2,227 条 / 2,227 个不同来源**，全部是 `TUniteDescriptor.Modules['GroupableUnit']` 项；没有 TModuleSelectorFilter.Descriptor、List、其它类或其它路径的入边。2,227 个来源 = 全库全部 `Company_*`。

| 公司类别 | 公司数 | 0 基槽索引 | 全部模块槽（按序） | 例 |
|---|---:|---:|---|---|
| 7 槽 FOB | **23** | **2** | UnitListCompany, Label, GroupableUnit, StateEngine, ModernWarfareOrderable, IAStratModule, Selection | `Company_FOB_ANZ #58912` |
| 8 槽基础 | **1,266** | **5** | UnitListCompany, Label, TargetManager, StateEngine, ModernWarfareOrderable, GroupableUnit, IAStratModule, Selection | `Company_152mm_SpGH_Dana #47327` |
| 9 槽 + LinkToDistrict | **372** | **6** | + LinkToDistrict（TargetManager 之后） | `Company_2eme_REP #47431` |
| 9 槽 + TransporterCompany | **287** | **6** | + TransporterCompany（UnitListCompany 之后） | `Company_AMX13_VTT #47520` |
| 9 槽 + Airplane | **279** | **6** | + Airplane（TargetManager 之后） | `Company_A10_Thunderbolt_II #56837` |

- 槽索引随公司可用的额外槽（LinkToDistrict / TransporterCompany / Airplane）而变：**按 key `GroupableUnit` 找，不要写死 index**。
- 覆盖：`TUniteAuSolDescriptor` 2,204 个中 **0** 个；非公司 `TUniteDescriptor` 414 个中 **0** 个；`Company_*` 2,227/2,227 全部（id 范围 47,327–113,258）。
- `TUniteDescriptor` 总数 2,641 = 2,227 个 `Company_*`（含 23 FOB 公司）+ 414 其它（Missile / Smoke / Fire / ghost / WargameGroup 等）。

### 3.4 T-34 的完整对象链（读路径）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
  Modules[8] 'CompanyUnit'
  → TModuleSelector #28610 { Selection=[#34407], Default=#41577 }
  → TCompanyUnitModuleDescriptor #41577 { ControllerName=CompanyUnitController, CompanyDescriptor=#53657 }
  → Company_T34_85M #53657 (TUniteDescriptor, _ShortDatabaseName=Descriptor_Company_T34_85M)
      Modules = [0] UnitListCompany #58979
                [1] Label #70656
                [2] TargetManager #58981
                [3] StateEngine #58982
                [4] ModernWarfareOrderable #58983
                [5] GroupableUnit #58984          ← 本类入口
                [6] IAStratModule #21184
                [7] Selection #20882
  → TModuleSelector #58984 { ControllerName=GroupableUnitController, Selection=[#34410], Default=#81175 }
  → TGroupableUnitModuleDescriptor #81175 { ControllerName=GroupableUnitController }
```

另一个入口例：`Company_FOB_ANZ #58912`（7 槽）的 `Modules[2] GroupableUnit = #58984` → #81175。

---

## 4. 共享：1 个描述符 + 1 个 selector 服务 2,227 家公司

| 对象 | 数量 | 谁引用 | 备注 |
|---|---:|---|---|
| 描述符 `#81175` | **1** | `TModuleSelector #58984.Default` 1 条 | 全库无第二个实例 |
| selector `#58984` | **1** | 2,227 家公司（每家公司恰 1 次） | 所有 `Company_*` 共用，无例外 |
| filter `#34410` | 1 | 3,741 个 selector（含 #58984） | 21 种 ControllerName；改它波及 2,227 家 + 其它拥有者 |
| 条件 `#47305` / `#47302` / `#47303` | 1 / 1 / 1 | 由 #34410 等引用 | 共享条件对象，不要原地改 |

**风险**：改 `#81175.ControllerName`、改 `#58984.Default` / `Selection`、改 `#34410.Condition` 都会串全库（2,227 家或 3,741 个 selector 的拥有者）。虽然本类没有“值”可调，但**改共享对象是真实风险**；需要实验就克隆 selector → Default（rd_mod `e.selector(...)`）或整条公司链。因为无字段，原版一致地共享这 1 个对象看起来是安全的；运行期是否会 per-company 修改这些模块对象未知（open_questions）。

---

## 5. 怎么用 / 怎么改

**在 `/unit` 里读链（无需改）：** 打开 `Company_T34_85M #53657` → 模块表第 6 项（0 基 5）`GroupableUnit` → `TModuleSelector #58984` → `Default` → `TGroupableUnitModuleDescriptor #81175`；在 selector 页还能点 `Selection` → `TModuleSelectorFilter #34410` → `Condition` → `#47305 → #47302 / #47303`。这是“对象页式拼装”应有的层级。

**克隆公司（新建单位 / 变体）：**
1. 从同 archetype 原单位起手，克隆单位 + 它的公司；公司 7 个基础槽原样带：`UnitListCompany`、`Label`、`StateEngine`、`ModernWarfareOrderable`、`GroupableUnit`、`IAStratModule`、`Selection`；非 FOB 再按单位能力有 `TargetManager`，以及 `LinkToDistrict` / `TransporterCompany` / `Airplane`（看原单位）。
2. **`GroupableUnit` 保持指向共享 `#58984` → `#81175` 即可**（原版 2,227 家都这样）。它没有可调字段；不需要为了它 clone descriptor，也不需要写 `_ShortDatabaseName`/DescriptorId。
3. 如果确实想私有化：`e.selector(58984, 'groupable', **{})` 这类调用会克隆 selector + Default 并重链；或克隆整个公司链（见 `TCompanyUnitModuleDescriptor` 深档的完整配方）。克隆后 `ControllerName` 两处仍保持 `GroupableUnitController`。

**想改“组大小上限 / 台数 / 间距”：** 改公司 `UnitListCompany`，不是本类。T-34 用的是共享 #58979（1,520 家共享），必须也克隆：`ulc = e.clone(58979, 'company-list')` → `e.patch(ulc, NbUniteInCompagnieMax=8, ...)` → 把公司 `Modules['UnitListCompany']` 指向新 ULC。7 个模板的数值见 §6。Toolkit 的口径：`NbUniteInCompagnieMax` / `NbUniteInCompagnieToSpawn` = allowed and initial company size；`CompanyMergeRadius` = merging distance；`EspaceEntreMembreCompany` = distance between members。

**想禁编组 / 合并 / 拆分等命令：** 改公司 `ModernWarfareOrderable`（`TModernWarfareOrderableModuleDescriptor` 的 29 个 Bool；原版 24 套组合共享，必须 clone selector+Default）。FPV 的实测配方设 `CanLand, CanGoUp, CanGoDown, CanMerge, CanSplitCompany, CanFollowFormation, CanSpread, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport = False`（`fpv/build_data.py` L190-198）。**保留 `GroupableUnit`**；`verify_data.py` L70 专门断言它还在。

**不要做：**
- 不要把本类加到 `TUniteAuSolDescriptor`（0 样本；它明确只在公司上）；
- 不要为“禁编组”删 `GroupableUnit` 槽（FPV → BE4C2A 崩溃）；
- 不要改 `#34410` / `#47305` 等共享条件；
- 不要往本类添加 `GroupSize` 之类 schema 没有的字段（NDF 的对象属性必须是类声明过的）；
- 不要用 index 找槽（2/5/6 随公司模块数变）。

---

## 6. 典型样本与值分布

### 6.1 实例（唯一）

| 属性 | 值 | 说明 |
|---|---|---|
| `ControllerName` | `GroupableUnitController`（idx 19797） | 1/1；与 selector #58984.ControllerName 逐字一致 |

### 6.2 拥有者分布

- **2,227 / 2,227 家 `Company_*`** 全部拥有，且都恰好 1 次；`TUniteAuSolDescriptor` 2,204 个：**0**；非公司 `TUniteDescriptor` 414 个：**0**。
- 槽索引分布：2 → 23 家（FOB，7 槽）；5 → 1,266 家（8 槽）；6 → 938 家（9 槽）。
- 2,227 家公司的模块组合只有 5 种（见 §3.3 的表）；共同点 = 7 个基础槽 + 0/1 个能力槽（LinkToDistrict / TransporterCompany / Airplane），FOB 为 7 槽。
- 所有 2,227 家都指向同一个 selector #58984、同一个描述符 #81175；没有公司私有副本。

### 6.3 `UnitListCompany` 模板（想改上限时你看的其实是这里）

| 模板 id | 共用公司数 | ToSpawn | Max | MergeRadius | Espace | CanBeSupplied |
|---:|---:|---:|---:|---:|---:|---|
| #58979 | 1,520 | 1 | **4** | 26000 | 4000 | True |
| #77119 | 279 | 1 | 1 | 19500 | 8000 | 缺省 |
| #74508 | 247 | 1 | 2 | 19500 | 8000 | True |
| #59731 | 142 | 1 | 1 | 26000 | 4000 | True |
| #81099 | 23 | 1 | 1 | 5720 | 缺省 | True |
| #74909 | 15 | 1 | 1 | 19500 | 8000 | True |
| #113253 | 1 | 1 | 4 | 19500 | 4000 | True |

（“共用公司数”= 引用该模板的公司数；全库 7 个模板被 2,227 家公司共享。T-34 是 #58979。固定翼是 #77119，FOB 是 #81099。）

### 6.4 近邻样板

- `Company_T34_85M #53657`：8 槽，GroupableUnit 在 [5]（见 §3.4）。
- `Company_FOB_ANZ #58912`：7 槽，GroupableUnit 在 [2]；无 TargetManager、无 UnitMovingType（FOB 不因此缺本类）。
- `Company_2eme_REP #47431`：9 槽 + LinkToDistrict，[6]。
- `Company_AMX13_VTT #47520`：9 槽 + TransporterCompany，[6]。
- `Company_A10_Thunderbolt_II #56837`：9 槽 + Airplane，[6]。

---

## 7. 坑（按重要性）

1. **没有组大小上限字段。** 唯一属性是 `ControllerName`。组规模 / 半径 / 成员间距在 `TUnitListCompanyModuleDescriptor`；命令许可见 `TModernWarfareOrderableModuleDescriptor`。不要改错对象。
2. **全局共享。** 1 个描述符 + 1 个 selector 被 2,227 家公司共用；改任何共享对象都串全库。要定制必须 clone selector → Default（或整公司链）；共享 filter #34410 还被 3,741 个 selector 使用，更不要动。
3. **不能删它来禁编组。** FPV 已实测：Orderable 命令全 False 后删 GroupableUnit → 在 BE4C2A 的 company 行为谓词空指针崩溃；恢复即正常。禁命令改 Orderable 的 Bool，保留本模块。
4. **不能反推“有它就能编组”。** 2,227/2,227 家公司（含 23 个 7 槽 FOB）都有它，它是基础槽；能否合并 / 编组要看 Orderable、UnitListCompany、StateEngine 与运行期。原版没有反例（没有“不可编组”公司）。
5. **别和近邻混淆**：TGroupeCombat（步兵班组）、TGroupModuleDescriptor / WargameGroup、TLinkTeamModuleDescriptor（gameplay team）、TUnitListCompany（组规模）、TStateEngine（状态机）——见 §1.1。
6. **槽索引不固定**（2 / 5 / 6），按 key `GroupableUnit` 找。
7. **`ControllerName` 别乱改**：当前 selector 和 descriptor 都写 `GroupableUnitController`（1/1 一致）；两处是否必须一致、改哪侧生效未测（GU-T3）。不要只改一处。
8. **不是“直挂”。** 原版 2,227 条全部走 `TModuleSelector`（`Default` + `Selection`）；没有公司 `Modules['GroupableUnit']` 直接写描述符的样本。照着 selector 链做，不要只把 #81175 塞进 Modules。
9. **旧统计 4,454 不是实例数。** 那是 archive 里 `all_units_property_stats.json` 的“根图出现次数”（4,846 个根，公司既是根也在单位图里 → 2,227×2）；当前 `everything.ndfbin` 全库明确只有 1 个本类对象（`schema_reference.json` objects=1，且本次对象扫描一致）。
10. **名字里有 Unit，但它只在公司 `TUniteDescriptor` 上**（2,204 张兵卡一个都没有）；不要往 `TUniteAuSolDescriptor` 搬。
11. **rd_mod 的 FPV 崩溃是旁证、非本档案实测**：FPV 是自定义 spawned 公司路径；BE4C2A 的 faulting instruction 未做 minidump 级确认。别把“删了必崩”夸大为所有路径的受控结论（见 GU-T1）。
12. **EXE 的 `GroupableOrdersHidden` 调试串不能过度解读**：只说明 StateEngineUpdater 里有那样一个打印名字；它与本模块的具体关系未知。

---

## 8. 证据（全部由 data/ndf/everything.ndfbin 全库重算，2026-12-22）

- **类 / 对象 / 属性**：class_id=197 的 TGroupableUnitModuleDescriptor 恰 1 个对象 #81175；PROP #1160 `ControllerName`（TableString）1/1 填充，唯一值 `GroupableUnitController`（strings[19797]）。`schema_reference.json` objects=1、1 个 prop；`docs/UNIT_SCHEMA.md` L544。旧 bigmek `class_schema.json` 也是 1 对象 / 1 属性。
- **入 / 出边**：指向 #81175 的全部边 = 1 条，来自 `TModuleSelector #58984.Default`；没有其它来源（filter.Descriptor / List / Map / 其它类 0）。从 #81175 出来的 ObjectReference 边 = 0。全库扫描覆盖所有对象所有属性（递归 List / Map / MapList，共 385,763 条对象引用边）。
- **selector**：#58984 是 TModuleSelector，属性恰 3 个：`ControllerName=GroupableUnitController`、`Selection=[#34410]`、`Default=#81175`。全库 ControllerName=`GroupableUnitController` 的 selector 仅 1 个。
- **filter 树**：#34410 只写 `Condition=#47305`；#47305=OR(#47302,#47303)；#47302=ParamEquals_Integer(11,1)；#47303=ParamEquals_Integer(11,2)；无 Descriptor 覆盖。#34410 被 3,741 个 selector 的 Selection[0] 引用（21 种 controller）。
- **selector 入边**：2,227 条，2,227 个不同来源，全部 `TUniteDescriptor.Modules['GroupableUnit']`；槽索引 2→23、5→1,266、6→938。无其它路径、无同公司重复。
- **覆盖**：2,227/2,227 家 `Company_*` 全有；2,204 个 `TUniteAuSolDescriptor` 0 个；414 个非公司 `TUniteDescriptor` 0 个。2,227 个公司 id 范围 47,327–113,258。TUniteDescriptor 2,641 = 2,227 公司 + 414 其它。
- **5 种组合**：基础 8 槽 1,266；+LinkToDistrict 372；+TransporterCompany 287；+Airplane 279；7 槽 FOB 23（§3.3 表）。全 2,227 家都含本类。
- **T-34 链**：Unit_T34_85M #19914 → Modules[8] CompanyUnit #28610 → #41577 → Company_T34_85M #53657 → Modules[5] GroupableUnit #58984 → #81175（§3.4）。
- **组规模 / 命令别处**：`TUnitListCompanyModuleDescriptor` 7 个对象 / 7 属性（§6.3）；`TModernWarfareOrderableModuleDescriptor` 公司侧去重后 24 个描述符，2,227 家公司共用；24 个描述符中 CanMerge True 17 未写 7，CanSplitCompany True 17 未写 7，CanFollowFormation True 23 未写 1，CanSpread True 22 未写 2（全库无显式 False；FPV 克隆才会写 False）。
- **rd_mod FPV 实测旁证**：`development/docs/FPV.md` L9、L22；`fpv.md` L67、L154；`fpv/build_data.py` L186-198 注释 “Keep the native GroupableUnit state module: BE4C2A's company behavior predicate dereferences it even with grouping disabled”；`verify_data.py` L70 断言其在公司 Modules 中；`DATA_MODEL.md` L90-92 把它列为 2,227 个“辅助”模块。
- **EXE / RTTI（只读扫描，未启动游戏）**：`WarGame3.exe`（30,103,040 字节）file offset 0x15a5258 `GroupableUnitControllerName`；0x15a912c `TGroupableUnitModuleDescriptor`；0x15ac354 `GroupableUnitModuleName`；0x1ab1d68 `.?AVTGroupableUnitModuleDescriptor@IA@Eugen@@`；0x1ab1da0 `.?AVTGroupableUnitModule@IA@Eugen@@`；0x15b30d1 `GroupableOrdersHidden : `（StateEngineUpdater.cpp）。`re_rtti.txt` L7087-7088 同行。
- **WargameGroup 对照**：#114246 的 `Modules[0]=GroupModule → TGroupModuleDescriptor #114256`（WargameGroupModuleDescriptor, GroupController），`[1]=StateEngineGroup → #114257`（WargameGroupStateEngineDescriptor, StateEngineGroupController, InitialStateId=GroupIdle）。无 GroupableUnit 槽；2,227 家公司无 GroupModule。
- **社区 / 文档**：Toolkit docs 全目录 groupable 0 命中（`units.md` 的 “group test” 指士气）；rd_mod 仅 FPV 记录 / 生成 .unit.wsd；Web 无本类专页（见 §9）。旧浅层 `05-identity-logic.md` L79 只在公司 8 槽里列到它；`00-overview.md` 无命中；TCompanyUnit 深档 L193 说“只有 ControllerName（空占位，但内部状态机要用；别删）”。
- **旧 4,454**：archive `all_units_property_stats.json` 的 `unit_classes` 统计（4,846 个根图，公司图也在单位图里）→ 2,227×2=4,454，不是实例数。

---

## 9. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案规格）
- `data/reports/schema_reference.json` — TGroupableUnitModuleDescriptor 条目（objects=1，仅 ControllerName）
- `docs/UNIT_SCHEMA.md` L544；`docs/modules/05-identity-logic.md` L79；`docs/modules/00-overview.md`（0 命中）
- `docs/NDF_DATA_GRAMMAR.md` L229-293（Modules 的 MapList、TModuleSelector、ParamId 11 条件词表）
- `docs/UNIT_AUTHORING_GUIDE.md` L201-245、L601
- `docs/modules/deep/TCompanyUnitModuleDescriptor.md` L50、L193、L242、L266、L295、L338、L353、L391、L442、L458；对应 JSON
- `docs/modules/deep/TModernWarfareOrderableModuleDescriptor.md` L19、L64、L349、L375、L437
- `docs/modules/deep/TStateEngineModuleDescriptor.md` L30、L70、L201-208、L224-226、L337-338、L350
- `docs/modules/deep/TModuleSelector.md` L47、L51、L172
- `docs/modules/deep/TUniteAuSolDescriptor.md` L363、L418-430
- `archive/research/rd_mod-src/development/docs/FPV.md` L9、L22、L67；`fpv.md` L67、L154
- `archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py` L186-198；`verify_data.py` L70
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L90-92
- `archive/shelved/reverse_engineering/re_rtti.txt` L7087-7088
- `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe` 只读字符串（偏移见 §8）
- `archive/shelved/bigmek_data/schema/class_schema.json`（1 对象 / 1 属性）；`all_units_property_stats.json`、`UNIT_PROPERTY_SCHEMA.md` L175（旧 4,454 口径）
- `archive/shelved/tools_legacy/editor_zh_labels.py` L309 / `editor/zh_labels.json` L1598（旧中文名“可编组单位模块”）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md` §Command and company L93-101（公司四参数；无 GroupableUnit 专述）
- 社区网页（只佐证玩家侧“合并 / 拆队 / 组”的玩法词，非本类字段）：[steamsolo 红龙基础教程](https://steamsolo.com/guide/ver1-0-wargame-red-dragon/)、[Quarter to Three 讨论](https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/147)、[IrisZoomDataAPI](https://github.com/mathieujaumain/IrisZoomDataAPI)
- 查过而无果：Toolkit docs `GroupableUnit|groupable`；rd_mod `Groupable|GroupableOrdersHidden|TGroupableUnit`；Web 搜索 `GroupableUnitModuleDescriptor` / `GroupableUnit Wargame NDF` / `Wargame Red Dragon group units company merge split modding`

---

## 10. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 状态 | 做什么 | 判据 / 已有旁证 |
|---|---|---|---|
| **GU-T1** | not_run | 一次性副本克隆 T-34 单位→公司链。A 原样；B 从克隆公司 Modules 删 `GroupableUnit`（其余 7 槽、Orderable 原值）；C 同 B 且把 Orderable 的 CanMerge/CanSplitCompany/CanFollowFormation/CanSpread 置 False；D 保留 GroupableUnit 但同样禁命令。四份军械库 / 部署 / 选中 / 移动 / 试 Merge/Split/编组，读错误日志。 | 复现 rd_mod FPV 旁证：删 GroupableUnit → BE4C2A 空指针；D 正常。若 B/C 仅失去功能而不崩，说明 FPV 崩溃属特定路径。 |
| **GU-T2** | not_run | 共享边界：只改 #81175.ControllerName（如 GroupController / 拼错）→ 看 T-34、M1A1、FOB_ANZ 是否同时坏；只改 #58984.Default → 看影响面；克隆 selector 改 Selection=[] / 只留 #47302 看门控。 | 原地改共享对象应串全库；只改克隆链应只影响新变体。 |
| **GU-T3** | not_run | 克隆 selector + Default：A selector 保 GroupableUnitController / descriptor 改 GroupController；B 反过来；C 都改 GroupController 并 Default 指 TGroupModuleDescriptor 克隆；D 都原样。各进游戏看加载报错 / 崩溃 / 行为。 | 判断 controller 是否必须同名、引擎按哪侧分派、换 controller 能否改变行为。 |
| **GU-T4** | not_run | 克隆 #58984，A Selection=[]；B 原样 [#34410]；C 只 #47302（P11=1）；D 只 #47303（P11=2）；E 加 filter.Descriptor 覆盖。在军械库 / 战斗部署 / 重部署等上下文看模块是否生效及是否崩。 | 未命中时是回退 Default、模块消失还是崩；ParamId=11 的 1/2 各是什么上下文。 |
| **GU-T5** | not_run | 给 A T-34 兵卡（TUniteAuSolDescriptor）追加 GroupableUnit（克隆 selector→descriptor）；B 给非公司 TUniteDescriptor（如 Missile_*）追加；C 给 WargameGroup #114246 追加；D 正常公司对照。试 Ctrl+数字组队、Group Move/Stop、同型 Merge/Regroup/Split。 | 若 A/B/C 获得编组/合并能力 = 能力开关；若无变化 / 崩 = 它只是公司基础槽 / 内部状态。 |
| **GU-T6** | not_run | 克隆 T-34 公司及 UnitListCompany #58979：A 副本 Max=8（或 ToSpawn=2），GroupableUnit 原样；B 只改 GroupableUnit 的 ControllerName（或删槽），ULC 不变；C 克隆 #58984→#81175 但不改数值。部署、Merge/Regroup/Split，数上限。 | 预期只有 ULC 改上限 / 初始生成，本类无数值；与 TCompanyUnit 深档 CU-T3 互证。 |

---

## 11. 未知项 / open_questions

1. **`TGroupableUnitModule` 的运行期布局**：RTTI 与 EXE 名字证明类存在，但本档案未解析 vtable / 字段。它存的是 company 的 Group 成员句柄、隐藏订单布尔，还是仅一个“我存在”的标记？
2. **`GroupableOrdersHidden : `** 在 StateEngineUpdater.cpp 里是什么：隐藏编组订单的布尔？状态 / 订单令牌的一部分？与本模块是直接读取关系还是仅命名同源？
3. **BE4C2A 的精确 faulting instruction**：rd_mod 说“company 行为谓词”；本档案快速静态反汇编发现 0xBE4C2A 落在 0xBE4B10 起始的大 update 函数中、0xBE4C2A 本身不是指令边界（0xBE4C2C 才是 addsd）；需 minidump / 调用栈确认。本档案未复跑。
4. **“Groupable” 指的是哪一种组**：Ctrl+数字的多公司 Group（WargameGroup、Group* 状态）还是同型公司 Merge/Regroup（UnitListCompany 规模）？名字支持前者，FPV 崩在 company 行为谓词、且 FOB 也有本模块，不能凭数据定论。
5. **为什么 23 个 7 槽 FOB 公司也有本类**：是“所有公司基础槽”的强证据；数据里没有“不可编组”的反例（2,227/2,227 全有）。不能反推“有它就能编组”。
6. **ParamId=11 的 1/2 语义**：本类 filter #34410 在 11=1 或 2 时都放行；两者都不是时模块消失还是公司因缺它而崩？`TModuleSelector` 深档也未解。
7. **ControllerName 配对**：selector 与 descriptor 是否必须同名、按哪侧分派、改任一侧的失败形态。
8. **把本类加到 `TUniteAuSolDescriptor` 或其它 TUniteDescriptor**：能否获得编组 / 合并，或被忽略 / 崩溃？原版 0 样本。
9. **共享是否是设计**：2,227 家公司统一共享 1 个 selector + 1 个 descriptor（无可调值）；运行期是否会对它们做 per-company 修改（共享会串）未知。原版有没有有意共享的其它约束？
10. **与 TGroupModule / WargameGroup 的运行期关系**：NDF 无引用；只能靠运行时或逆向。
11. **旧存档里是否曾有多实例**：旧 bigmek 4,454 是“根图出现次数”，无法证明旧版有多个实例；当前 1 个。
12. **直挂 GroupableUnit**：当前 2,227 条全是 selector 路径；NDF 语法允许直挂模块，但本类没有直挂样本，公司引擎会否接受未知。
