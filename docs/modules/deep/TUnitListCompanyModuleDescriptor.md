# TUnitListCompanyModuleDescriptor · 公司单位列表（UnitListCompany）深度档案

> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；126,019 对象 / 375 类 / 1,996 属性）。以下计数全部由本轮只读重算；与 `data/reports/schema_reference.json`、`data/schema/unit_schema/class_schema_all.json` 一致。
> 状态：`needs_test`；结构 = **确定**，玩法语义 = 部分推测（见 §11 未解问题）。
> 样本：`Unit_T34_85M #19914` → `Company_T34_85M #53657`（TUniteDescriptor）→ `UnitListCompany #58979`。
> 作者：deep-unitlistcompany · 2026-12-21

## 0. 一句话结论（TL;DR）

**`TUnitListCompanyModuleDescriptor` 不是「成员名单」，而是每个公司（兵牌实体）上一组编成参数：规模 / 合并半径 / 成员间距 / 能否被补给 + 一个 GFx 载体引用。** 全库只有 **7** 个对象，被 **2,227** 家公司（`Company_*`，`TUniteDescriptor`）共用；真正的成员列表是运行期 C++ `UnitList` 容器，NDF 里**没有** `UnitList` 字段可以编辑。

| 问题 | 结论 |
|---|---|
| 类 / 实例 | `class_id=156`；**7** 个实例：`#58979 #59731 #74508 #74909 #77119 #81099 #113253` |
| 声明属性 | **7** 个（prop id 973–979）：`ControllerName`、`PorteurDescriptor`、`CompanyMergeRadius`、`NbUniteInCompagnieToSpawn`、`NbUniteInCompagnieMax`、`EspaceEntreMembreCompany`、`CanBeSupplied`。**没有 `UnitList`，没有任何 List/数组字段** |
| 谁引用它 | 只有 `TUniteDescriptor.Modules`：**2,227** 条边 / 2,227 个不同源（全部是 `Company_*`），每条都是 `Modules[0]`、key=`UnitListCompany` |
| 它引用谁 | 只有 `PorteurDescriptor` ×7 → `TGfxDescriptorPorteur` **#81168**（`_ShortDatabaseName="GfxPorteurCompany"`）；#81168 的全部入边也正是这 7 条 |
| 不是 selector | 全库 10,918 个 `TModuleSelector` 里 `ControllerName=UnitListCompanyController` 的 **0 个**；本类入边 0 条来自 `Default` / `Filter.Descriptor`。它是**直挂** |
| 共享 | 7 个模板 ↔ 2,227 家公司：`#58979` 1,520、`#77119` 279、`#74508` 247、`#59731` 142、`#81099` 23、`#74909` 15、`#113253` 1 |
| T-34 | `#19914 → #28610 → #41577 → #53657 → Modules[0] "UnitListCompany" → #58979`；#58979 被 1,520 家公司共用 |
| 最大坑 | ① 没有成员表；② 7 模板全共享，改前必须 clone；③ 直挂不是 selector；④ 缺字段 ≠ 0/False；⑤ `Max` 与 `CanMerge` 是两份独立数据；⑥ ToSpawn 全库为 1、和 Max 从未被隔离过 |
| 语义确定度 | `CompanyMergeRadius` / `EspaceEntreMembreCompany` / `ToSpawn` / `Max` = Toolkit 的 4 行字段表 + rd_mod 旁证；`CanBeSupplied`、`PorteurDescriptor` 社区完全没提。全部行为语义**未实机** |

---

## 1. 它做什么 / 在对象图里的位置

### 1.1 一条完整链（T-34，全值）

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
  └─ Modules["CompanyUnit"] = TModuleSelector #28610
        └─ Default → TCompanyUnitModuleDescriptor #41577
              └─ CompanyDescriptor → Company_T34_85M #53657 (TUniteDescriptor)
                    ├─ Modules[0] key "UnitListCompany" → TUnitListCompanyModuleDescriptor #58979  ★ 本类
                    │     ├─ ControllerName               = "UnitListCompanyController"
                    │     ├─ PorteurDescriptor            → TGfxDescriptorPorteur #81168 "GfxPorteurCompany"
                    │     ├─ CompanyMergeRadius           = 26000.0
                    │     ├─ NbUniteInCompagnieToSpawn    = 1
                    │     ├─ NbUniteInCompagnieMax        = 4
                    │     ├─ EspaceEntreMembreCompany     = 4000.0
                    │     └─ CanBeSupplied                = True
                    ├─ Label                 #70656 (selector) → #87907 TWargameLabelModuleDescriptor
                    ├─ TargetManager         #58981 (selector) → #81172
                    ├─ StateEngine           #58982 (selector) → #81173
                    ├─ ModernWarfareOrderable #58983 (selector) → #81174
                    ├─ GroupableUnit         #58984 (selector) → #81175
                    ├─ IAStratModule         #21184 (selector) → #34723
                    └─ Selection             #20882 (selector) → #34432
```

- 公司本体 `#53657` 只有 5 个字段：`DescriptorId`、`Modules`（8 槽）、`_ShortDatabaseName=Descriptor_Company_T34_85M`、`ClassNameForDebug=Company_T34_85M`、`UnitMovingType=5`。**命令（Orderable）、兵牌 Label、状态机都在公司上，不在本类。**
- 本类是 `Modules` 的**第 0 槽**；它没有 `TModuleSelector` 包裹，`ControllerName` 直接写在描述符里（详见 §4.2）。
- 2,227 家公司全部如此；没有一家公司缺这个槽，也没有任何地面单位本体直接挂它。

### 1.2 运行时：成员表是 C++ 的 `UnitList`

- RTTI 里除本类外还有 `TUnitListCompanyModule` 与 `TModernWarfareUnitLogicUnitListCompanyModuleData`（`re_rtti.txt` L9179–9180、L9184、L14037）；EXE 同时有 `UnitListCompanyControllerName` / `UnitListCompanyModuleName` 两个注册名（`WarGame3.exe.orig` 0x22699468、0x22727484）。
- rd_mod FPV（已实测的相邻工作，非本档 tests）：company 实体上 vtable **0x19bf314** 的模块是 `unit_list`（`native_factory.h` L231），用 **`0xD9AD40(unit_list, &entity)`** 把新单位插进去（L276–284）。FPV 还记录：原生拆分消息 **DB4133 要求单位已在来源 UnitList 里**，否则会被跳过、一直不出兵牌（`development/docs/FPV.md` L12、L22；`fpv.md` L83、L151）。
- → 结论：`TUnitListCompanyModuleDescriptor` 是**参数 / 配置**，不是运行时成员容器；`UnitList` 成员由引擎在部署、合并、拆分时维护，NDF 里没有对应的可编辑成员数组。

### 1.3 它不是什么

- **不是成员名单**。旧浅层 `docs/modules/05-identity-logic.md` L80 的「UnitListCompany 的成员列表」和 `docs/UNIT_PARSING_HANDOFF.md` L137 的「公司队列」都是不准确说法。
- **不是单位级模块**：2,204 个 `TUniteAuSolDescriptor` 的 `Modules` 里 0 个 `UnitListCompany`；它只在 `TUniteDescriptor`（公司）上。
- **不是牌组（deck）条目**：`TAllUnits.PlayableUnits` / `TShowRoomDeckSerializer.PactUnitIds` 只列 unit，不列公司，也不列 ULC。
- **不是模型 / 外观**：`PorteurDescriptor` 指向的 `TGfxDescriptorPorteur` 是无 mesh 引用的 GFx「载体」配置，不是 `TApparenceModelModuleDescriptor`。
- **不是命令开关**：`CanMerge` / `CanSplitCompany` / `CanMove`… 在公司 `ModernWarfareOrderable` 描述符上（另类）。
- **不是 `TCompanyUnitModuleDescriptor`**：后者（2,227 实例、2 属性）是「单位 → 公司」的链接；本类（7 实例、7 属性）是公司上的编成参数块。两者缩写（CU / ULC）相近，不要混。

---

## 2. 全库普查

### 2.1 类声明（7 个属性）

| prop id | 属性 | 类型 | 填充 | 一句话 |
|---:|---|---|---:|---|
| 973 | `ControllerName` | TableString | 7/7 | 直挂分派键，全为 `UnitListCompanyController`（字符串池 #19793） |
| 974 | `PorteurDescriptor` | ObjectReference → `TGfxDescriptorPorteur` | 7/7 | 全指 `#81168` `GfxPorteurCompany`（叶子，无出边） |
| 975 | `CompanyMergeRadius` | Float32 | 7/7 | 合并距离：26000 / 19500 / 5720 |
| 976 | `NbUniteInCompagnieToSpawn` | Int32 | 7/7 | 初始生成数；**全库恒 1** |
| 977 | `NbUniteInCompagnieMax` | Int32 | 7/7 | 允许规模上限：1 / 2 / 4 |
| 978 | `EspaceEntreMembreCompany` | Float32 | 6/7 | 成员间距：4000 / 8000；**只有 #81099 FOB 缺** |
| 979 | `CanBeSupplied` | Bool | 6/7 | 6 个模板 True；**只有 #77119 固定翼缺**；全库无 False |

`schema_reference.json` 的该条目：`objects=7`；7 个 prop 的 `used` 分别是 7/7/7/7/7/6/6，`fill` 是 1.0/1.0/1.0/1.0/1.0/0.857/0.857。声明之外没有字段；**没有任何 List / Map / 数组**。

### 2.2 七个实例全值矩阵

| ULC | 公司数 | CompanyMergeRadius | ToSpawn | Max | Espace | CanBeSupplied | 消费者 archetype（详见 §5） |
|---|---:|---:|---:|---:|---:|---|---|
| `#58979` | **1,520** | 26000.0 | 1 | **4** | 4000.0 | True | 主战：坦克/车辆/步兵/炮兵/侦察…（T-34 用这个） |
| `#59731` | 142 | 26000.0 | 1 | 1 | 4000.0 | True | 指挥车/指挥班/单件 + 19 艘小船 |
| `#74508` | 247 | 19500.0 | 1 | 2 | 8000.0 | True | 直升机（含 72 家运输直升机） |
| `#74909` | 15 | 19500.0 | 1 | 1 | 8000.0 | True | 15 家指挥直升机 |
| `#77119` | 279 | 19500.0 | 1 | 1 | 8000.0 | **缺** | 固定翼 |
| `#81099` | 23 | **5720.0** | 1 | 1 | **缺** | True | 23 个 FOB（`Building_FOB_*`） |
| `#113253` | 1 | 19500.0 | 1 | **4** | 4000.0 | True | 仅 `Unit_HEMTT_E3`（未启用/隐藏单位） |

其余两属性在所有实例相同：`ControllerName = UnitListCompanyController`、`PorteurDescriptor → #81168`。

### 2.3 2,227 家公司的取值分布（按公司数）

| 字段 | 取值 → 公司数 |
|---|---|
| `CompanyMergeRadius` | 26000.0 → **1,662**（#58979 1,520 + #59731 142）；19500.0 → **542**（#74508 247 + #74909 15 + #77119 279 + #113253 1）；5720.0 → **23**（#81099） |
| `NbUniteInCompagnieToSpawn` | 1 → **2,227**（唯一值） |
| `NbUniteInCompagnieMax` | 4 → **1,521**（#58979 1,520 + #113253 1）；2 → **247**（#74508）；1 → **459**（#59731 142 + #74909 15 + #77119 279 + #81099 23） |
| `EspaceEntreMembreCompany` | 4000.0 → **1,663**（#58979/#59731/#113253）；8000.0 → **541**（#74508/#74909/#77119）；缺 → **23**（#81099） |
| `CanBeSupplied` | True → **1,948**（6 个模板）；缺 → **279**（#77119） |
| `ControllerName` | `UnitListCompanyController` → 2,227 |
| `PorteurDescriptor` | `#81168` → 2,227 |

合计校验：1,520+142+247+15+279+23+1 = **2,227**；4 的 1,521 + 2 的 247 + 1 的 459 = 2,227。

### 2.4 其它结构事实

- 7 个 ULC 对象都 **没有** `ClassNameForDebug`、`_ShortDatabaseName`、`DescriptorId`；`top=False`（不在 TOPO 顶层，也没有 EXPR 名）。在 `/unit` 里只能按类名+#id 显示，或从公司 `Modules[0]` 进去。
- 所有 7 个 ULC 的槽都固定在第 0 位（2,227/2,227）。**但其它槽的顺序会变**（如 `TransporterCompany` 插入 Label 之前时 Label 变成序号 2），所以要用 **key** 读。
- `TUniteDescriptor` 共 2,641 个；引用 ULC 的是其中 **2,227** 个（全部是 `Company_*`）；其余 414 个不引用 = 23 个 FOB 单位 + 391 个导弹/火/烟等。FOB 的 ULC 在它的**公司** `Company_FOB_*` 上，不在 FOB 单位本体上。
- 字符串 `UnitListCompany` 在字符串池只出现 1 次（#15211），即槽名；`UnitListCompanyController` 也 1 次（#19793）。全库属性名中带 `UnitList` 的只有 `TIASkirmishDescriptor.MissionAndUnitList_OnlyForTest`（AI 反回归测试列表，与本类无关）。

---

## 3. 七个声明属性（含义 / 典型值 / 改法）

### 3.1 `ControllerName`（TableString，7/7）

- **含义**：直挂模块的控制器分派键。因为 UnitListCompany 不走 `TModuleSelector`，这是把该描述符绑到运行期 `TUnitListCompanyModule` 实现的唯一键（EXE 有 `UnitListCompanyControllerName` / `UnitListCompanyModuleName` 注册名；RTTI 有 `TUnitListCompanyModule`）。
- **典型值**：`UnitListCompanyController`，7/7（2,227 家）。
- **怎么改**：**不要改**。全库没有第二个取值的样本；改错可能加载/绑定失败（未测）。

### 3.2 `PorteurDescriptor`（ObjectReference → `TGfxDescriptorPorteur`，7/7）

- **含义**：指向 GFx「porteur（载体）」配置 `#81168`，短名 `GfxPorteurCompany`。它**不是模型**：`TGfxDescriptorPorteur` 只有 4 个 Bool + 1 个 TableString 短名、**0 条 ObjectReference 出边**；`#81168` 只写了 `_ShortDatabaseName="GfxPorteurCompany"`，4 个 Bool（`CreeSoundSlot` / `AlwaysTeleportASAP` / `PlaqueSurLeSol` / `AligneSurLeSol`）**全缺**，且是 14 个 `TGfxDescriptorPorteur` 里**唯一缺 `CreeSoundSlot`** 的。
- **典型值**：#81168 ×7；#81168 的入边总数也恰为 7，全来自本类。
- **怎么改**：一般不动。要改就得 clone `#81168`（或换另一个 `TGfxDescriptorPorteur` 模板的克隆）并改本字段——**#81168 是 7 模板共享的叶子**，动它会影响 2,227 家公司。WSD 文本导出里写作 `PorteurDescriptor : t09 = &"GfxPorteurCompany"`（按短名引用）。GFx 表现未验证（ULC-T6）。

### 3.3 `CompanyMergeRadius`（Float32，7/7）

- **含义**：连队合并距离。Toolkit `parameters/units.md` §Command and company 唯一的原话是 `Company-merging distance`。是否等于两家 CanMerge 公司可合并的最大间距、算不算 UI 高亮距离，均未验证。
- **典型值**：26000.0 → 1,662 家（#58979/#59731，含 T-34）；19500.0 → 542（#74508/#74909/#77119/#113253）；5720.0 → 23（#81099 FOB）。
- **怎么改**：raw Float32。若与位置字段一样 ÷74.2857，约 350 m / 262.5 m / 77 m —— **只是量级假设**，不要当常量。clone ULC 后改；只影响引用该 clone 的公司（ULC-T3）。

### 3.4 `NbUniteInCompagnieToSpawn`（Int32，7/7）

- **含义**：Toolkit：`initial company size`；字面「公司里要生成多少个单位」。**全库恒 1**。
- **J20 旁证**：rd_mod 把独立 J-20 公司的 ToSpawn 与 Max **同时**从 1/1 改成 4/4 后，用户看到选中后两侧出现额外机体、切换后残留、主预览异常；**只恢复这两个字段为 1** 后用户确认解决。没有单独只改 ToSpawn 的实验，两个字段各自贡献多少未知。
- **典型值**：1（7/7 模板、2,227 家；没有 0/2/4 的样本）。
- **怎么改**：原版无非 1 样本；改每卡数量必须 clone + 实测，并同时看 Max（ULC-T2）。不要因名字「ToSpawn」就断定「一张 T-34 卡只生 1 台」；原版 T-34 是 **1/4**。

### 3.5 `NbUniteInCompagnieMax`（Int32，7/7）

- **含义**：Toolkit：`allowed company size`（公司允许的最大单位数）。按 archetype 分三档：主战车/步兵 = **4**；普通直升机 = **2**；固定翼、指挥单件、FOB = **1**。若它才是初始部署数量的驱动，则能解释 T-34 的 1/4 = 4 台——待 ULC-T2 验证。
- **典型值**：4 → 1,521；2 → 247；1 → 459。
- **怎么改**：raw Int32。**与 `ModernWarfareOrderable.CanMerge` 不联动**（见 §5.2 交叉表）：不要只改 Max 就期待合并/拆分 UI 改变；也不要因为 Max=1 就断定不能合并。clone 后改，配合同 archetype 的值。

### 3.6 `EspaceEntreMembreCompany`（Float32，6/7）

- **含义**：Toolkit：`Distance between company members`（成员间距）。很可能是出生/行进队形中成员中心距；23 个 FOB 的模板 `#81099` 没写。
- **典型值**：4000.0 → 1,663 家（#58979、#59731、#113253）；8000.0 → 541 家（#74508、#74909、#77119）；缺 → 23 家（#81099）。
- **怎么改**：raw Float32；若同 ÷74.2857 约 53.8 m / 107.7 m（未验证）。**未写 ≠ 0**：不要给 FOB 补默认；要改须 clone 对应模板再测（ULC-T4）。

### 3.7 `CanBeSupplied`（Bool，6/7）

- **含义**：字面「能被补给」。6 个模板都写 True（合 1,948 家）；`#77119` 固定翼的 279 家**省略**该字段。Toolkit 没有解释；全库没有 False 的样本。
- **旁证**：rd_mod FPV 对单机直升机 clone 设 `NbUniteInCompagnieMax=1, CanBeSupplied=False`（同时把 Orderable 的 `CanAskForSupply` / `CanGoGetSupply` 等命令关掉）；这是**配方先例**，不是实测结论。
- **怎么改**：只写 True；缺省在引擎里的默认值未知（可能等同 False）。用 clone 改；测试按 ULC-T5（T-34 设 False 后看补给车是否还能补它；固定翼加 True 看是否改变补给方式）。

---

## 4. 引用 / 被引用 / 共享

### 4.1 出边：一个共享叶子 #81168

| 出边 | 数量 | 目标 | 备注 |
|---|---:|---|---|
| `PorteurDescriptor` | 7（7/7 实例） | `#81168 TGfxDescriptorPorteur` | 目标只有 `_ShortDatabaseName="GfxPorteurCompany"`，4 个 Bool 全缺；0 条 ObjectReference 出边 |

- `#81168` 的全部入边 = 7 条，全部来自本类 7 个模板（没有旁支）。整个图到这里就结束。
- 参照 `TGfxDescriptorPorteur` 深档：14 个实例、5 个声明属性（1 个短名 + 4 个 Bool）、819 条入边 / 439 个源。`#81168` 是其中唯一缺 `CreeSoundSlot` 的；`#18532` 等 Ghost 模板才把 4 个 Bool 写满。含义（推测）：`PlaqueSurLeSol` = 地面贴片、`AligneSurLeSol` = 贴地对齐、`CreeSoundSlot` = 建声音槽、`AlwaysTeleportASAP` = 立即传送。
- **除这 7 条外，本类没有任何 ObjectReference 出边**；`ControllerName` 是内联字符串，不是引用。

### 4.2 入边：2,227 家公司，全部是 `Modules[0]`

| 源类.字段 | 边数 | 不同源 | 槽位 | 说明 |
|---|---:|---:|---|---|
| `TUniteDescriptor.Modules` | **2,227** | 2,227（互不重复） | **全部是第 0 项**，key=`UnitListCompany` | 2,227 家公司（`Company_*`）各 1 条 |
| `TModuleSelector.Default` | 0 | — | — | 不经过 selector |
| `TModuleSelectorFilter.Descriptor` | 0 | — | — | 无覆盖 |
| 其它类 | 0 | — | — | — |

- 全库 10,918 个 `TModuleSelector` 里 `ControllerName=UnitListCompanyController` 的 **0 个**。字符串池里 `UnitListCompanyController` 只被本类 7 个实例使用。
- 入度：`#58979` 1,520、`#77119` 279、`#74508` 247、`#59731` 142、`#81099` 23、`#74909` 15、`#113253` 1。
- 间接关系：2,227 家公司各经 `TCompanyUnitModuleDescriptor.CompanyDescriptor` 1:1 对应 2,227 个单位（2,204 个 `TUniteAuSolDescriptor` + 23 个 `Building_FOB_*`）。`TAllUnits.PlayableUnits`（2,225 项）与公司/ULC 无关；`TModuleSelector.Default` 不引用它。**地面单位本体（`TUniteAuSolDescriptor`）直挂 ULC 的条数 = 0。**

### 4.3 共享与可达

- 7 个模板全被多家公司共享；公司本体 1:1 私有，公司模块共享是常态。**只 clone 公司不会让 ULC 变成私有**：改公司其他槽不串，改 ULC 字段会串到整组（#58979 是 1,520 家）。
- 7 个模板 `top=False`、无 `DescriptorId` / `_ShortDatabaseName` / `ClassNameForDebug`；它们不是任何 EXPR 导出对象，只能沿公司 `Modules` 到达。
- **T-34 的 ULC 是 #58979**（共享 1,520 家）；#53657 公司本体私有；#81168 全类共享；同为 `#58979` 的还有 M1A1_Abrams（#51083）、2K22_Tunguska（#47373）、Challenger_1（#48847）等 1,520 家。
- #113253 只给 `Unit_HEMTT_E3 #113400` 用：该单位 `ShowInMenu=[False×5]`、不在 `TAllUnits.PlayableUnits`（2,225 项）、`MaxDeployableAmount=[0,0,0,0,0]`、缺 `ProductionYear` / `MaxPacks` / `UnitTypeTokens` → **未启用 / 遗留单例**。

---

## 5. 7 个模板的消费者画像

### 5.1 逐模板（公司数 / 页签 / 移动类型 / 关键标记）

| ULC | 公司数 | Factory 页签（单位） | UnitMovingType（单位） | 关键标记 / Orderable | 例 |
|---|---:|---|---|---|---|
| `#58979` | 1,520 | 车辆 398、支援 323、步兵 294、坦克 231、侦察 198、后勤 64、海军 12 | 履带 481、步兵 372、轮式轻 258、两栖履带 231、两栖轮 127、轮式重 49、海军 2 | IsCommandementUnit 24（这 24 家恰 CanMerge=False，即 24 个指挥班）；CanMerge 1,496；IsTransporter 215；IsSupply 40 | Unit_T34_85M、Unit_M1A1_Abrams、Unit_2K22_Tunguska；含 Unit_LCM_8、Unit_Type_068_Yuqing 两艘舰 |
| `#59731` | 142 | 后勤 112、海军 30 | 履带 35、轮式轻 34、海军 30、两栖履带 27、两栖轮 16 | IsCommandementUnit 123（这 123 家恰 CanMerge=False）；CanMerge 19（恰为非指挥的 19 艘船）；IsSupply 2 | Unit_AR76_CMD_ITA、Unit_BMD1K_URSS、Unit_AVGP_Grizzly_HQ；Chamsuri、Komar、Osa、Tarantul_III… |
| `#74508` | 247 | 直升机 167、侦察 45、后勤 27、海军 8 | 空中 247 | CanMerge 246（唯一 False：Unit_MI_4AVPK）；IsTransporter 72；IsCommandementUnit 1；IsSupply 26 | Unit_A109_CM_ITOW_ITA、Unit_AB204B_NL… |
| `#74909` | 15 | 后勤 15 | 空中 15 | IsCommandementUnit 15；CanMerge 0 | 15 家指挥直升机（见 §5.3） |
| `#77119` | 279 | 空军 264、海军 15 | 空中 279 | IsPlane 279；CanMerge 0；**未写 CanBeSupplied** | Unit_A10_Thunderbolt_II、Unit_rfa_Tornado_IDS… |
| `#81099` | 23 | 后勤 23 | —（无 UnitMovingType） | IsBuilding+IsSupply 23；CanMerge 23；CanSupplyUnit 23；只有 7 个公司槽 | 23 个 `Building_FOB_*` |
| `#113253` | 1 | 坦克 9 | 轮式轻 3 | IsSupply 1；CanMerge 1；4 台 | Unit_HEMTT_E3 #113400（隐藏） |

> `Factory` 页签含义（TUniteAuSolDescriptor 深档）：3 后勤、6 步兵、7 空军、8 车辆、9 坦克、10 侦察、11 直升机、12 海军、13 支援。`UnitMovingType`：1 步兵、2 轮式重、3 轮式轻、5 履带、6 空中、7 两栖轮、8 两栖履带、9 海军。

### 5.2 Max × CanMerge 交叉表（2,227 家）

| Max | CanMerge=True | CanMerge=False | 合计 |
|---:|---:|---:|---:|
| 4 | **1,497** | 24 | 1,521 |
| 2 | 246 | 1 | 247 |
| 1 | 42 | 417 | 459 |
| 合计 | 1,785 | 442 | 2,227 |

- `CanSplitCompany` 在 2,227/2,227 家上与 `CanMerge` **逐家完全相同**。
- Max=4/CanMerge=False 的 24 家：恰是 #58979 里 24 个 `Label.IsCommandementUnit=True` 的指挥班（Unit_2eme_REP、ANZ_CMD_Squad…）。
- Max=1/CanMerge=True 的 42 家：19 艘 #59731 的船（Chamsuri、Komar、Osa、Tarantul_III…）+ 23 个 #81099 的 FOB。
- Max=2/CanMerge=False 的 1 家：Unit_MI_4AVPK（#74508）。
- **结论**：`Max`、`CanMerge`、`CanSplitCompany` 是三份独立数据；不要用其一推断另一个。

### 5.3 小清单

- **#74909 的 15 家指挥直升机**：Unit_Alouette_III_CMD_SA、Unit_CMD_Lynx_AH1、Unit_HK41_Komandni、Unit_MI2D_NK、Unit_MI2D_Przetacznik、Unit_MI_4_CZ_HQ、Unit_MI_4_HQ_CHI、Unit_MI_4_KOPA、Unit_OH58D_Kiowa、Unit_SA_330B_Puma、Unit_Sayfan_Pikud、Unit_UH14_Cmd_NL、Unit_UH1A、Unit_UH1A_ROK、Unit_UH_1H_CMD_ITA。
- **#81099 的 23 家 FOB**：Building_FOB_ANZ / CAN / CHINE / CZ / DK / FIN / FR / HOL / ISR / ITA / JAP / NK / NOR / OTAN / POL / RDA / RFA / ROK / SA / SWE / UK / Varsovie / YUG。
- **#59731 的 19 艘船**：Unit_Chamsuri、Unit_Combat_Boat、Unit_Donghae、Unit_Howitzer、Unit_Komar、Unit_LCU1610、Unit_Muna、Unit_Nanuchka_III、Unit_Osa、Unit_PC_Chong_ju、Unit_Paek_Ku_52、Unit_Pegasus、Unit_Pohang、Unit_Shantou、Unit_Shmel、Unit_Tarantul_III、Unit_Type_037_II、Unit_Type_62_Shangai、Unit_Zippo。
- **#58979 的 2 艘舰**：Unit_LCM_8、Unit_Type_068_Yuqing（UnitMovingType=9，Factory 12）。
- **#113253 的唯一用户**：Unit_HEMTT_E3 #113400（Company_HEMTT_E3 #113252）。

---

## 6. 怎么用 / 怎么改

### 6.1 读链（/unit 对象页或脚本）

`unit.Modules["CompanyUnit"].Default.CompanyDescriptor.Modules[0]`（0 基；key=`UnitListCompany`）→ 本类。T-34 是 `#19914 → #28610 → #41577 → #53657 → #58979`。
本类对象没有名字，`/unit` 面包屑应显示 `TUnitListCompanyModuleDescriptor #58979`；字段表 7 个，可改；子模块只有 `PorteurDescriptor → #81168` 一条。

### 6.2 clone 配方（rd_mod Editor 风格；本档案只读，未执行）

```python
# company = #53657 (TUniteDescriptor); cm = dict(company.Modules)
ulc = cm["UnitListCompany"]["ref"]                 # 58979 — 共享，只读
new_ulc = e.clone(ulc, "company-list")              # 克隆 → 新 id（保留 7 字段）
e.patch(new_ulc, NbUniteInCompagnieMax=2)           # 只改打算改的字段
cm["UnitListCompany"] = e.ref(new_ulc)              # 写回公司的槽
e.patch(company, Modules=list(cm.items()))          # （示意；实际写法见 rd_mod build_data）
# 若还要改 PorteurDescriptor：
#   new_porteur = e.clone(81168, "company-porteur"); e.patch(new_ulc, PorteurDescriptor=e.ref(new_porteur))
```

> 真实写法见 `fpv/build_data.py` L196–198、`special_category/build.py`。本档未执行任何 NDF 写入。
> 只 clone ULC 改字段即可；**不要只 clone 公司而不 clone ULC 又去改 ULC**。#81168 要改也必须 clone。
> `/unit` 页如提供「克隆此模块」，应克隆后改属性、保存公司槽；等价于上面的手工步骤。

### 6.3 常见改动 → 改哪里

| 想改什么 | 改哪个对象 | 具体 / 坑 |
|---|---|---|
| 每卡初始几台 / 最多几台 | 公司 `UnitListCompany` 的 `NbUniteInCompagnieToSpawn` / `NbUniteInCompagnieMax` | 全库 ToSpawn=1；T-34 是 1/4，固定翼 1/1，直升 1/2；先 clone（#58979 1,520 家）。J20 4/4 多机已实测；两字段未隔离（ULC-T2） |
| 合并距离 | `CompanyMergeRadius` | raw float；26000/19500/5720；换算未知（ULC-T3） |
| 成员间距 / 队形 | `EspaceEntreMembreCompany` | 4000/8000；FOB 缺；#81099 不要硬补（ULC-T4） |
| 能否被补给 / 补给行为 | `CanBeSupplied` | 只有 True；缺=固定翼；FPV 有设 False 的配方先例；未测（ULC-T5） |
| 公司级 GFx 载体 | `PorteurDescriptor` → clone #81168 | 一般不动；不是模型；改要连 #81168 clone（ULC-T6） |
| 显示名 / 图标 / 提示 | 公司 `Label`（`TWargameLabelModuleDescriptor`） | **不在本类**；`CompanyName`=单位 `NameInMenuToken`，`HintToken`=TypeUnit 的 `TypeUnitHintToken` |
| 命令（移动/攻击/合并/拆分/补给…） | 公司 `ModernWarfareOrderable`（24 套） | **不在本类**；`CanMerge` 与 Max 独立（§5.2） |
| 兵牌选择 / 高亮 / 状态机 / AI | 公司 `Selection` / `StateEngine` / `IAStratModule` 等 | 不在本类；见 TCompanyUnitModuleDescriptor 深档 |
| 成员名单 / 增员 / 名单修改 | **没有 NDF 字段** | 运行期 C++ `UnitList` 容器；FPV/脚本维护；不要自造 `UnitList` 字段 |
| 牌组上限 / 可购买性 | `TWargameNationDeck.UnitLimitations`、`TAllUnits.PlayableUnits` 等 | 与本类无关（那些是单位/牌组层） |

### 6.4 改前检查清单

1. `core/ndf_explore.py object TUnitListCompanyModuleDescriptor` 不识别无调试名对象；请用 id 或读公司 Modules。可写只读脚本读 7 个实例。
2. 先确认你要改的模板被多少公司引用（§4.2）；>1 就必须 clone。
3. 确认 archetype 选对了 donor（§5.1）；不要用 #58979 配固定翼 / FOB。
4. 只改 clone；公司 `Modules[0]` 的引用要指到 clone；若还改了其他槽需一并写回。
5. 改完做 JSON/schema 回读（7 属性类型、Bool/数值都可解析），再走 lead 的实机测试通道。

---

## 7. 坑（按风险排序）

1. **没有 `UnitList` 字段**：7 属性里没有任何名单。旧浅层 05 的「UnitListCompany 的成员列表」与 UNIT_PARSING_HANDOFF 的「公司队列」都不准确；成员列表在 C++ `UnitList`（D9AD40 插入；拆分 DB4133 要求已在来源 UnitList）。不要自造字段。
2. **7 个模板全库共享**：2,227 家公司只用 7 个对象（#58979 占 1,520）。原地改会串整组；必须 clone ULC 并把公司 `Modules[0]` 指过去。只 clone 公司本体不能让 ULC 私有。
3. **直挂、不走 selector**：入边 2,227 条全部是 `TUniteDescriptor.Modules`，无一条来自 `TModuleSelector`。不要给它加 selector→Default 三层；原版 0 个 selector 带 `UnitListCompanyController`。
4. **按 key 读、不要按位置写死别的槽**：`UnitListCompany` 永远第 0，但其它槽会换位（例如 TransporterCompany 插到 Label 前）。
5. **别混用 archetype 的模板**：主战 #58979（1/4/26000/4000/True）；直升 #74508（1/2/19500/8000/True）；固定翼 #77119（1/1/19500/8000/无 CanBeSupplied）；指挥直升 #74909（1/1/19500/8000/True）；指挥/舰船 #59731（1/1/26000/4000/True）；FOB #81099（1/1/5720/无 spacing/True）；HEMTT_E3 #113253（1/4/19500/4000/True）。用 T-34 模板做飞机会多机/错编成（J20 案）。
6. **缺字段 ≠ 0/False**：#81099 缺 `EspaceEntreMembreCompany`；#77119 缺 `CanBeSupplied`。不要「补齐」成主战模板的值。
7. **`Max` ≠ `CanMerge`**：交叉表见 §5.2。24 个指挥班 Max=4/CanMerge=False；19 艘船+23 个 FOB Max=1 却 CanMerge=True；别只改一侧。
8. **ToSpawn 全库 = 1**：J20 是同时改 ToSpawn 与 Max（1/1→4/4→1/1），没有隔离；T-34 的 1/4 ≠ 一张卡只生 1 台。改前先做 ULC-T2。
9. **PorteurDescriptor 不是模型**：#81168 是 `TGfxDescriptorPorteur`（GFx porteur 配置、无 mesh/对象引用），全类共享、只写短名，且是 14 个里唯一缺 `CreeSoundSlot` 的（4 个 Bool 全缺）。动它影响 2,227 家；要改必须 clone #81168 后改指针。
10. **数值单位未定**：`CompanyMergeRadius` / `EspaceEntreMembreCompany` 是 raw float；Toolkit 只说 distance。按位置字段 ÷74.2857 的换算是推算（26000≈350 m、19500≈262.5 m、5720≈77 m；4000≈53.8 m、8000≈107.7 m），不要当常量。
11. **7 个对象没有调试名**：没有 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId`；`/unit` 只能「类名+#id」。按 id（58979、59731、74508、74909、77119、81099、113253）或经公司 `Modules[0]` 定位。
12. **#113253 的用户是未启用单位**：Unit_HEMTT_E3 #113400（ShowInMenu 全 False、不在 PlayableUnits、MaxDeployableAmount 全 0、缺 ProductionYear/MaxPacks/UnitTypeTokens）；它的 Max=4、MergeRadius=19500、Espace=4000（不是 #58979 的 26000）。别当普通补给卡车模板。
13. **#59731 不是纯指挥模板**：142 家里 123 指挥 + **19 艘船**；#58979 也有 2 艘舰（Unit_LCM_8、Unit_Type_068_Yuqing）。按 archetype 选 donor，不要看类名猜。
14. **别和 `TCompanyUnitModuleDescriptor` 混**：CU = 单位→公司链接（2,227 实例、2 属性）；ULC = 公司上的编成参数（7 实例、7 属性）。
15. **不要把它放进单位本体 Modules**：2,204 个 `TUniteAuSolDescriptor` 的 Modules 里 0 个 UnitListCompany；也不要把公司/ULC 加进 `PlayableUnits` / `PactUnitIds`。

---

## 8. 证据（全部由原库/文件复算或逐字核对）

- **类与属性**：class_id=156；7 实例 `#58979 #59731 #74508 #74909 #77119 #81099 #113253`；7 个声明属性 prop 973–979：`ControllerName`(TableString)、`PorteurDescriptor`(ObjectReference)、`CompanyMergeRadius`(Float32)、`NbUniteInCompagnieToSpawn`(Int32)、`NbUniteInCompagnieMax`(Int32)、`EspaceEntreMembreCompany`(Float32)、`CanBeSupplied`(Bool)。与 `schema_reference.json`（objects=7；used 7/7/7/7/7/6/6）、`class_schema_all.json` 一致。
- **填充**：7/7 ×5（ControllerName、PorteurDescriptor、CompanyMergeRadius、ToSpawn、Max）；6/7 ×2（Espace 缺 #81099；CanBeSupplied 缺 #77119）。
- **实例全值**：#58979: 26000/1/4/4000/True；#59731: 26000/1/1/4000/True；#74508: 19500/1/2/8000/True；#74909: 19500/1/1/8000/True；#77119: 19500/1/1/8000/(缺)；#81099: 5720/1/1/(缺)/True；#113253: 19500/1/4/4000/True。全部 `UnitListCompanyController`、`PorteurDescriptor=81168`。
- **公司分布**：MergeRadius 26000→1,662 / 19500→542 / 5720→23；ToSpawn 1→2,227；Max 4→1,521 / 2→247 / 1→459；Espace 4000→1,663 / 8000→541 / 缺→23；CanBeSupplied True→1,948 / 缺→279。
- **入边**：7 个 ULC 入边合计 **2,227**、2,227 个不同源，全部 `TUniteDescriptor.Modules`；每条都在第 0 槽、key=`UnitListCompany`（2,227/2,227）。无 selector / filter / 其它类入边。
- **无 selector**：10,918 个 `TModuleSelector` 中 ControllerName=`UnitListCompanyController` 的 0 个；`Default` / `Filter.Descriptor` 引用本类 0 条。
- **出边**：7 条，全部 `PorteurDescriptor → #81168`；#81168 入边总数 7、全来自本类；其唯一字段 `_ShortDatabaseName="GfxPorteurCompany"`。
- **消费者**：2,227 家公司 → 2,227 个单位（2,204 TUniteAuSolDescriptor + 23 Building_FOB_*）；各模板计数 1,520 / 279 / 247 / 142 / 23 / 15 / 1。分布见 §5.1。
- **Max × CanMerge**：4/True 1,497、4/False 24、2/True 246、2/False 1、1/True 42、1/False 417；CanSplitCompany 与 CanMerge 逐家相同。
- **RTTI**：`re_rtti.txt` L9179 `TUnitListCompanyModuleDescriptor`、L9180 `TUnitListCompanyModule`、L9184 `TCommonGameplayUnitModuleIATo3D<TModernWarfareUnitLogicUnitListCompanyModuleData>`、L14037 `TModernWarfareUnitLogicUnitListCompanyModuleData`。
- **EXE（`data/orig/WarGame3.exe.orig`）**：0x22699468 `UnitListCompanyControllerName`；0x22727484 `UnitListCompanyModuleName`；0x22860384 起的反射字段：`TUnitListCompanyModuleDescriptor | PorteurDescriptor | CompanyMergeRadius | NbUniteInCompagnieToSpawn | NbUniteInCompagnieMax | EspaceEntreMembreCompany | CanBeSupplied`；0x28313133/0x28313189 RTTI；0x28313502/0x29004459 `TModernWarfareUnitLogicUnitListCompanyModuleData`；0x26808276 附近 Lua 名单里有 `NbUniteInCompagnieMax`（与 Factory/ShowInMenu 等卡面字段同表）。
- **rd_mod J20 实测**：model.md L334、tank_model_creation.md L171、logs/2026-12-08-model-refinement.md L116–118、j20/README.md L31 — ToSpawn+Max 从 1/1 误成 4/4 → 多机/残留/主预览异常；只恢复两字段为 1 → 用户确认解决。
- **rd_mod FPV**：native_factory.h L231 `module_by_vtable(card,0x19bf314)`；L276–284 `D9AD40(unit_list,&entity)`；FPV.md L12/L22 DB4133 要求已在来源 UnitList；fpv.md L83/L151。→ 运行期成员容器存在且不是 NDF 字段。
- **FPV 克隆配方**：build_data.py L196–198 `e.clone(cm["UnitListCompany"]["ref"],"company-list")` + `e.patch(company_list, NbUniteInCompagnieMax=1, CanBeSupplied=False)` + 写回 `cm["UnitListCompany"]`；verify_data.py L69/L80 断言。唯一的 CanBeSupplied=False 先例（非实测结论）。
- **社区**：WGRD-Mod-Toolkit `parameters/units.md` §Command and company L93–101 的 4 行（Max/ToSpawn = Allowed and initial company size；CompanyMergeRadius = Company-merging distance；EspaceEntreMembreCompany = Distance between company members）。CanBeSupplied / PorteurDescriptor 无社区说明；Toolkit 全文无本类专页。
- **旧档**：`05-identity-logic.md` L79–81（直挂对、「成员列表」错）；`UNIT_PARSING_HANDOFF.md` L137（「公司队列」不准确）；`UNIT_SCHEMA.md` L418（7 属性名）；旧 bigmek `Unit_T80U_full.json` L7548 附近 / `Unit_T80_full.json` L5810（#58979 七字段一致）；`zh_labels.json` L1296 的 `CanBeSupplied` 仍是英文。

---

## 9. 资料来源（查过的）

- `docs/modules/DEEP_PLAN.md` §2（深度规格）；`docs/UNIT_SCHEMA.md` L418；`docs/UNIT_PARSING_HANDOFF.md` L137；`docs/modules/05-identity-logic.md` L79–81；`docs/modules/00-overview.md`；`docs/NDF_DATA_GRAMMAR.md`、`docs/UNIT_AUTHORING_GUIDE.md`（查过，无本类专节）。
- `data/reports/schema_reference.json` → TUnitListCompanyModuleDescriptor；`data/schema/unit_schema/class_schema_all.json`；`archive/shelved/bigmek_data/schema/class_schema.json`、`Unit_T80U_full.json`。
- `data/ndf/everything.ndfbin`（本轮只读重算）；`data/orig/WarGame3.exe.orig`（EXE 字符串）。
- `docs/modules/deep/TCompanyUnitModuleDescriptor.json/.md`（直接前作：§6 的 7 模板表；本档独立重算并细化）；`TGfxDescriptorPorteur.json/.md`（#81168 / 14 实例 / 819 入边）；`TUniteDescriptor.json/.md`；`TUniteAuSolDescriptor.json/.md`；`TModernWarfareOrderableModuleDescriptor.json/.md`。
- `archive/shelved/reverse_engineering/re_rtti.txt` L9179–9184、L14037。
- **WGRD-Mod-Toolkit**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md` §Command and company L93–101（社区文档）。decks.md、text-settings.md 无 company/UnitList 专页。
- **rd_mod**：`model.md` L334；`tank_model_creation.md` L171；`development/logs/2026-12-08-model-refinement.md` L116–118；`development/archive/local-investigations/v1.1.0-dev.1/development/build/modeling/j20/README.md` L31；`development/docs/FPV.md` L12/L22；`fpv.md` L83/L151；`development/tools/runtime/fpv/native_factory.h` L228–231、L276–284；`development/tools/runtime/fpv/build_data.py` L196–198、`verify_data.py` L69/L80；`development/docs/DATA_MODEL.md` L90；`development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L1182–1197；`airborne_ew/build_data.py` L31–42、`awacs/build_data.py` L30–31。
- **搜索记录**：web_search `"TUnitListCompanyModuleDescriptor"`、`"NbUniteInCompagnieMax" Wargame`、`"UnitListCompanyController" Wargame Red Dragon`、`"CompanyMergeRadius" Wargame Red Dragon` → 无相关命中（只返回无关页面）。本地 grep `UnitListCompany|CompanyMergeRadius|EspaceEntreMembreCompany|CanBeSupplied|NbUniteInCompagnie|PorteurDescriptor` → 仅上述文件命中，无专页/官方说明。

---

## 10. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行；本 Agent 未启动游戏）

| id | 做什么 | 判读 |
|---|---|---|
| **ULC-T1** 共享边界 | A：原地改 #58979 的 ToSpawn 1→2（或 CanBeSupplied→False），看 T-34/M1A1/2K22 等是否全 1,520 家一起变；B：先 clone #58979，改 #53657 的 `Modules[0]` 指到 clone 再改同字段；C：对照原库字节。 | A 全变/崩溃 → 共享不可原地改；B 只该单位变、原版不变 → clone 配方正确。 |
| **ULC-T2** ToSpawn/Max 隔离 | 克隆 T-34 公司 + #58979：A 只 ToSpawn 1→4（Max=4）；B 只 Max 4→1（ToSpawn=1）；C 只 Max 4→2；D 固定翼 #77119 clone 只 Max 1→4。数实际生成数、兵牌数、合并上限。 | 若 A 仍 4、B=1 → Max 控初生/上限；若 A=4、B 仍 4 → ToSpawn 控初生；记下比例。 |
| **ULC-T3** CompanyMergeRadius | 克隆两支：26000→2600 / →260000；两家同型公司间隔 60m/120m/300m/600m 下 CanMerge；确认其它 1,519 家不受影响。 | 2600 时约 1/10 间距就不可合并 → 线性=距离阈值；完全无变化 → 可能是 UI 提示/另有所指。 |
| **ULC-T4** Espace | 克隆 #58979：4000→400 / 4000→16000；部署 4 台 T-34 到开阔地，量中心距/队形宽度；再对 #74508（8000→800）重复。 | 间距随值等比变 → 字段即成员间距；4000≈53.8m 则 ÷74.2857 成立。若初生只 1 台见 ULC-T2。 |
| **ULC-T5** CanBeSupplied | 克隆 #58979 设 False，与补给车相邻，看油/弹是否不再回升/UI 变化；另 #77119 clone 加 True 与 False 两种，看固定翼是否补给方式改变。 | False 使补给中断 → 可被补给开关；无影响 → 另有含义。记录缺省是否等同 False。 |
| **ULC-T6** Porteur/#81168 | 克隆 #58979 + #81168：A 给 #81168 clone 补 4 个 Bool=True；B 把 PorteurDescriptor 指到别的 TGfxDescriptorPorteur clone（#18536/#18532）。看选择环/地面标记/音槽。 | 表现随 porteur 变 → 公司 GFx 载体配置；无变化 → 只在编辑器/GFx 用或另有消费点；崩溃则记字段。 |
| **ULC-T7** 槽必需性 | 克隆 T-34 公司：A 删 `Modules[0]` UnitListCompany 槽；B 改成 TModuleSelector（ControllerName 同、Default=clone #58979）。分别部署。 | A 能部署 → 有默认/不依赖；A 失败 → 必需。B 无效 → 与「原版 0 selector」一致。 |
| **ULC-T8** 缺字段/错配 | #81099 clone 加 `EspaceEntreMembreCompany=4000`；#77119 clone 加 `CanBeSupplied=True`；把 #58979 clone 挂到固定翼公司（Max=4）。 | FOB spacing 是否有作用；固定翼加 True 是否补给；#58979→固定翼是否复现多机（archetype 不可混）。 |

---

## 11. 未解问题（open questions）

1. **`NbUniteInCompagnieToSpawn` 与 `Max` 各自的作用**：原版 ToSpawn 恒 1（含 T-34 的 1/4）；J20 是两者同时 4/4 才见 4 架、同时改回 1/1 才正常；到底哪个控「一次部署几台」、哪个只是上限，未隔离（ULC-T2）。T-34 的 1/4 究竟先出 4 台还是 1 台后补到 4 台，未实机确认。
2. **`CompanyMergeRadius` 的真实判定**：合并判定半径还是 UI 高亮距离？受地形/移动影响吗？原始单位是否 ÷74.2857？未测（ULC-T3）。
3. **`EspaceEntreMembreCompany` 换算与队形语义**：4000/8000 如何映射到米？成员中心距还是边缘距？FOB 缺省是「不适用」还是默认 0？未测（ULC-T4）。
4. **`CanBeSupplied` 语义与缺省**：只观测 True 与「缺」；缺是默认 false 还是「不参与补给系统」？False 的后果未见受控实验；FPV 的 False 是配方先例不是结果。
5. **`PorteurDescriptor` / #81168 的可见作用**：占位/编辑器配置还是运行时 GFx？#81168 只有短名、无 Bool，与其它 13 个 TGfxDescriptorPorteur 的影响差异？未知（ULC-T6）。
6. **Max 与 Orderable 的 CanMerge/CanSplitCompany 为什么不一致**：24 个指挥班 Max=4 却 CanMerge=False；19 艘非指挥船与 23 个 FOB Max=1 却 CanMerge=True；#81099 的 CanMerge 对 FOB 什么意义？是否只是模板沿用？
7. **为什么选这 7 个模板**：1,520 家共用 #58979，却仍有 26000/19500 两种半径、4/2/1 三种 Max；为何 HEMTT_E3 单独 #113253（Max=4/19500/4000）而其它 Max=4 用 26000？是历史遗留还是该单位特性（补给卡车）？
8. **#113253 的唯一用户 Unit_HEMTT_E3 是未启用单位**（ShowInMenu 全 False、不在 PlayableUnits、MaxDeployableAmount 全 0、缺 ProductionYear/MaxPacks/UnitTypeTokens）：这个模板是否遗留/未发布？能否当新单位模板？
9. **运行期 UnitList 的普通部署/合并路径**：D9AD40 只在 FPV 原生工厂路径被确认；普通购买/部署由哪个函数填 UnitList、合并/拆分怎样改变它、是否按 Max 截断？拆分消息 DB4133 只确认「要求已在来源 UnitList」。
10. **共享描述符的运行时状态**：2,227 家公司共用 7 个 ULC；每家公司是否都有各自的 UnitList 容器（预期是，但无直接观察）？共享 ULC 描述符只是只读参数吗？运行时写回会串吗？
11. **`ControllerName` 的替代值**：是否必须为 `UnitListCompanyController`？换名会加载失败还是不走绑定？未测。
12. **为什么 ToSpawn 全是 1**：没有 0/2/4 原版样本；允许的上限与非法值（0/负）未测。

---

## 附录 A：7 个模板的完整快照（同 `data/modules/deep/TUnitListCompanyModuleDescriptor.json`）

| id | ControllerName | Porteur | MergeRadius | ToSpawn | Max | Espace | CanBeSupplied |
|---:|---|---|---:|---:|---:|---:|---|
| 58979 | UnitListCompanyController | 81168 | 26000.0 | 1 | 4 | 4000.0 | True |
| 59731 | UnitListCompanyController | 81168 | 26000.0 | 1 | 1 | 4000.0 | True |
| 74508 | UnitListCompanyController | 81168 | 19500.0 | 1 | 2 | 8000.0 | True |
| 74909 | UnitListCompanyController | 81168 | 19500.0 | 1 | 1 | 8000.0 | True |
| 77119 | UnitListCompanyController | 81168 | 19500.0 | 1 | 1 | 8000.0 | **缺** |
| 81099 | UnitListCompanyController | 81168 | 5720.0 | 1 | 1 | **缺** | True |
| 113253 | UnitListCompanyController | 81168 | 19500.0 | 1 | 4 | 4000.0 | True |

## 附录 B：来源侧 / 消费侧对照（速查）

| 方向 | 对象 | 条数 | 备注 |
|---|---|---:|---|
| 入边 | `TUniteDescriptor.Modules`（公司） | 2,227 | 全部 `Modules[0]` / key `UnitListCompany` |
| 出边 | `TGfxDescriptorPorteur` #81168 | 7 | 7/7 的 `PorteurDescriptor`；#81168 入边也只有这 7 条 |
| 间接 | 公司 → `TCompanyUnitModuleDescriptor.CompanyDescriptor` → 单位 | 2,227 | 2,204 TUniteAuSolDescriptor + 23 FOB |
| selector | `TModuleSelector`（ControllerName=`UnitListCompanyController`） | **0** | 直挂，无 selector |
| 列表 | `TAllUnits.PlayableUnits` / `PactUnitIds` | 0 | 只列 unit，不列公司/ULC |
| 同类名易混 | `TIASkirmishDescriptor.MissionAndUnitList_OnlyForTest` | 150 条 TUnitSpawnInfos | 完全无关的 AI 反回归测试名单 |

---

*本档案仅只读分析；未修改 NDF、未启动游戏。两个文件：`data/modules/deep/TUnitListCompanyModuleDescriptor.json` 与 `docs/modules/deep/TUnitListCompanyModuleDescriptor.md`。*
