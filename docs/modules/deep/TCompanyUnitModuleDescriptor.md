# TCompanyUnitModuleDescriptor · 单位—公司（编成 / 兵牌）链接表（深度档案）

> 数据：`data/ndf/everything.ndfbin`（375 类 / 1,996 属性 / 126,019 对象），2026-12-21 只读重算；标本 `Unit_T34_85M #19914` ↔ `Company_T34_85M #53657`。
> 状态：`needs_test`；置信度：**确定** = 结构 / 计数 / 引用全库复算；**推测** = 运行时消费者与未实机边界（§11 / §12）。
> 配套 JSON：`data/modules/deep/TCompanyUnitModuleDescriptor.json`（另有 `coverage` / `selector_wiring` / `company_entity` / `company_module_sharing` / `t34_snapshot` 结构化块）。
> 复核入口：`python core\ndf_explore.py object Company_T34_85M --depth 2`、`python core\ndf_explore.py object Unit_T34_85M --depth 3`；全部数字为对原库的全表扫描。

## 0. 一句话结论

`TCompanyUnitModuleDescriptor` 是 `Modules["CompanyUnit"]` 的终点：**2,227 个单位各有一个私有实例，通过 `CompanyDescriptor` 指向全库唯一的 `Company_*`（类 `TUniteDescriptor`）**。它只有 2 个声明属性、1 条 ObjectReference 出边，没有数值开关——兵牌的标签、命令、编成规模、状态机都在公司实体及其子模块上。

**最重要的 6 条：**

1. **四件套严格 1:1**：2,227 个单位 ↔ 2,227 个私有 `TModuleSelector` ↔ 2,227 个 `TCompanyUnitModuleDescriptor` ↔ 2,227 个不同公司；无共享、无孤儿、无第二入边。2,227 = 2,204 个 `TUniteAuSolDescriptor`（全部）+ 23 个 `Building_FOB_*`（`TUniteDescriptor`）。
2. **公司实体是另一类对象**：2,227 个目标全是 `TUniteDescriptor` 的 `Company_*`，每家有 5 个字段（`DescriptorId` / `Modules` / `_ShortDatabaseName` / `ClassNameForDebug` / `UnitMovingType`；23 个 FOB 无最后一项）和 7–9 个模块槽。它不是「公司界面」或牌组 deck；没有工厂/名称/国家等玩家字段。
3. **公司本体不共享，公司子模块高度共享**：18,731 条 company→module 边只落到 2,313 个不同模块对象。`UnitListCompany` 全库仅 **7** 个对象（T-34 的 `#58979` 被 **1,520** 家共用）；`GroupableUnit #81175` 2,227 家；`TargetManager #81172` 2,204 家；`StateEngine #81173` 1,948 家；`Orderable #81174` 875 家；`Selection` 的 selector `#20882` 全库 4,454 次（公司 2,227 + 单位 2,227）。**改任何公司字段前必须克隆对应对。**
4. **`UnitListCompany` 没有 `UnitList` 字段**：它只声明 7 个属性（`ControllerName`、`PorteurDescriptor`、`CompanyMergeRadius`、`NbUniteInCompagnieToSpawn`、`NbUniteInCompagnieMax`、`EspaceEntreMembreCompany`、`CanBeSupplied`）。所谓成员列表是**运行期 UnitList**（rd_mod FPV：D9AD40 把单位加入公司）；全库 2,227 家 `ToSpawn` 全是 1，`Max` 4/2/1 分别 1,521 / 247 / 459 家。
5. **真正的逻辑在公司上**：Label（名称 = 单位 `NameInMenuToken` 2,227/2,227；提示 = 单位 TypeUnit 的 `TypeUnitHintToken` 2,227/2,227；图标/`IsCommandementUnit` 等 Is* 标记 100% 对齐单位能力）、ModernWarfareOrderable（24 套命令布尔）、StateEngine（`CompanyInit`）、IAStrat、Selection 与按能力追加的 `LinkToDistrict`/`TransporterCompany`/`Airplane` 都在公司实体。
6. **飞机不能抄 T-34 的编成模板**：279 家固定翼公司用 ULC `#77119`（ToSpawn/Max = 1/1、merge 19500、spacing 8000），T-34 用的 `#58979` 是 1/4。rd_mod 记录：歼-20 把独立公司的 ToSpawn/Max 误设 4/4 时，用户实测多机 + 主预览异常 + 切换后残留，改回 1/1 后用户确认恢复。

---

## 1. 它做什么、在单位里的位置

```text
TUniteAuSolDescriptor（2,204 个地面/水面/空中兵牌）
  Modules["CompanyUnit"]                       ← 0 基第 8 项 / 1 基第 9 项
      └─ TModuleSelector #28610（每单位 1 个，私有）
            ControllerName = "CompanyUnitController"
            Selection[0]   = #34407（共享 filter；Condition = ParamId 11 == 1；无 Descriptor）
            Default        = TCompanyUnitModuleDescriptor #41577
                                 ControllerName = "CompanyUnitController"
                                 CompanyDescriptor ──> TUniteDescriptor #53657 "Company_T34_85M"
                                                           Modules：UnitListCompany / Label /
                                                           TargetManager / StateEngine /
                                                           ModernWarfareOrderable / GroupableUnit /
                                                           IAStratModule / Selection
TUniteDescriptor 的 23 个 Building_FOB_* 兵牌同理（Modules[21].CompanyUnit，也 1:1）。
```

**它只做一件事**：把单位挂到它的公司。`TCompanyUnitModuleDescriptor` 没有任何数值；唯一的数据载荷是 `CompanyDescriptor`（一个指向 `TUniteDescriptor` 的对象引用）。所有「公司能干什么」都落在它指向的公司实体的模块表里（§5）。

**静态图里只有单向边**：单位 → `CompanyUnit` selector → 本类 → 公司。全库扫描 385,763 条对象引用：公司实体的入边只有 `TCompanyUnitModuleDescriptor.CompanyDescriptor` 2,227 条，**没有任何反向指针/成员表**；公司也不在 `TAllUnits.PlayableUnits` 或 `PactUnitIds` 里（那里只列单位）。

### 1.1 运行时它怎么被用（rd_mod 的实测 / 反汇编旁证）

- **公司 UID 存在 CompanyUnit 运行期模块里**：rd_mod 的 `ENGINEER.md:31` 记「CompanyUnit VT `19B2350` 的 `+10` 是公司 UID；公司 StateEngine VT `19A26B4`」；`ENGINEER.md:42-43` 还记「同组成员共享公司命令状态，不能逐人覆盖公司 Move」。→ 一个单位（成员）通过 CompanyUnit 指向其公司，命令代次是公司层共享的。
- **先有公司，才能造单位**：`native_factory.h:240-243` 注释：原生 `C4FF20` 只在创建属性 `tag 0x22 / scope 0xA` 已持有公司 UID 时才建出 CompanyUnit，随后会解引用该公司的某些字段，所以公司必须先存在。FPV 的实际流程是先用 FPV company 描述符（`TUniteDescriptor` / vtable `19A8CC8`）创建 company，再以 tag 22/scope A 生成单位（`development/docs/FPV.md:12`）。
- **成员列表是运行期容器**：`native_factory.h:276-284` 在创单位后用 `C582D0`（`SetCompany`）写入归属，再 `D9AD40(unit_list, [entity])`「CompanyUnit already points at this company; D9AD40 publishes its list」；`fpv.md:83` 说新 company 的逻辑/UI ID 起初可能是 0，要等 company `+0x1C` 有效后再 `C582D0` 发布实际归属。→ **UnitListCompany 只有编成参数，成员列表由引擎/脚本在运行时维护**，NDF 里没有可写的成员数组。
- **删内部模块的代价**：FPV 试图删 GroupableUnit（以为只是「编组按钮」）→ 在 BE4C2A 的 company 行为谓词空指针崩溃；恢复后正常（`fpv.md:9,22`）。所以「禁命令」应保留 GroupableUnit 并改公司 Orderable 的布尔，而不是删槽。
- **selector 上下文**：`fpv.md:67` — CompanyUnit / TypeUnit / Selection 的 selector 条件需要允许 spawned context，否则新生成实体缺选择和兵牌相关模块；FPV 的做法是把这三个 selector 的 `Selection=[]`。FPV 代码注释（`fpv/build_data.py:228-232`）把 CreateSpawnedUnit 的 spawned-object context 记为 ParamId 11=1，却又必须清空 Selection 才能保留这三个模块——与「11=1 会命中 #34407」相矛盾；11=1/2 的精确语义与未命中行为仍未钉死（见 §12 与 TModuleSelector 深档）。
- **克隆必须带独立公司**：`SPECIAL_CATEGORY.md:23-25` 说复制品有独立的单位、`CompanyDescriptor`、GUID、导出路径和卡组序列化 ID；`export_units`（`special_category/build.py:18-57`）每次给 Unit 与 Company 各加一条 `$/GFX/Everything` 路径（`Descriptor_Unit_...`、`Descriptor_Company_...`）；`DECK_AND_FACTIONS.md:64-65` 的 RUS 试作也记「给单位及 Company 独立 GUID、私有 CompanyUnit／TypeUnit 选择器」。本档案的克隆配方沿用这些做法（§7）。

> 以上 FPV 是运行时内存工厂的实验路径（不是普通购买/部署），用来证明引擎会读这条链；普通玩家购买的完整回调序列没有本档案的直接观察。

### 1.2 它不是什么

- 不是公司本身：公司是 `TUniteDescriptor`，本类只是引用它的 2 字段小描述符。
- 不是牌组（deck）：牌组由 `TShowRoomDeckSerializer.PactUnitIds` / `TAllUnits.PlayableUnits` 等按单位登记；公司不占 `PactUnitIds`。NDF 里也没有 battalion / 营级实体（375 类 / 1,996 属性里无该名字的类或字段；字符串里只有 28 个 deck 规则名如 `FirstBattalionMoral`，不是实体）。
- 不是「共享模板的小描述符」：**2,227 个实例每个只被 1 个 selector 和 1 个单位使用**；共享发生在下一层（公司模块）。
- 不是编成成员表：没有 `UnitList` 字段（见 §6）。

---

## 2. 全库普查

| 项目 | 数值（2026-12-21 重算） |
|---|---|
| 实例数 / 声明属性 | **2,227** / **2**（`ControllerName`、`CompanyDescriptor`；PROP #592/#593） |
| 属性填充 | `ControllerName` 2,227；`CompanyDescriptor` 2,227（100%） |
| 出边 | 2,227 条 `CompanyDescriptor` → `TUniteDescriptor`；**2,227 个不同目标**（无共享），全部存在 |
| 入边 | 2,227 条 `TModuleSelector.Default`（每个实例恰 1 条）；**无其它入边**；0 孤儿 |
| selector | 2,227 个，全 `CompanyUnitController`，全 `Selection` 长度 1 = `#34407`，全无 Descriptor 覆盖 |
| 持有单位 | `TUniteAuSolDescriptor` 2,204（全部）；`TUniteDescriptor` 23（全部 `Building_FOB_*`） |
| 公司目标 | 2,227 个 `Company_*`，全 `TUniteDescriptor`，每个恰 1 条入边 |
| 公司模块 | 18,731 条边，2,313 个不同模块对象，平均 8.41 槽/家（7 槽 23 家；8 槽 1,266 家；9 槽 938 家） |
| 类内其它属性 | 无（`n.properties` 中该类只声明 2 个） |

### 2.1 持有者与覆盖面

| 持有者 | 数量 | 槽位置 | 说明 |
|---|---:|---|---|
| `TUniteAuSolDescriptor` | 2,204 | `Modules[8].CompanyUnit`（0 基） | 2,204 / 2,204 全有；无反例 |
| `TUniteDescriptor` 的 `Building_FOB_*` | 23 | `Modules[21].CompanyUnit`（0 基） | 23 / 23 FOB 全有 |
| `Company_*` 本身 | 2,227 | — | **自身没有** CompanyUnit；不是单位 |
| 其它 `TUniteDescriptor` | 391 | — | 360 Missile + 14 Smoke + 8 Fire + 9 ghost/fake/test；无 CompanyUnit |

`TUniteDescriptor` 总数 2,641 = 2,227 公司 + 23 FOB 兵牌 + 391 其它。`TUniteAuSolDescriptor` 总数 2,204 全部有 CompanyUnit。

### 2.2 选择器三件套（入边侧）

| 项 | 数值 |
|---|---|
| selector 数量 | 2,227（每个单位恰 1 个；每个 selector 只被 1 个单位持有） |
| `ControllerName` | 2,227/2,227 `CompanyUnitController`；与 Default 描述符同名 2,227/2,227 |
| `Selection` | 长度全部 1；唯一元素 = 共享 filter `#34407` |
| `#34407` | Condition `#47302` = `ParamEquals_Integer(ParamId=11, ParamValue=1)`；无 Descriptor；**0 个覆盖** |
| `#34407` 全库 | 被 **4,927** 个不同 selector 引用：TypeUnit 2,227、CompanyUnit 2,227、GroupeCombat 372、ScannerConfiguration 97、Experience 2、Selection 1、Label 1 |

**结论：本类没有自己的条件分支**。2,227 条链全部只靠共享 `#34407` 这一个条件、且不换 Default。`#34407` 是全库最大的共享 filter 之一，**绝不能原地改**。

---

## 3. 两个声明属性（逐列）

| 属性 | 类型 | 含义 | 典型值 / 范围 | 怎么改 / 坑 |
|---|---|---|---|---|
| **`CompanyDescriptor`** | `ObjectReference` → `TUniteDescriptor` | 唯一的数据载荷：指向该单位唯一的公司实体。公司里的 Label / Orderable / StateEngine / UnitListCompany 等才是兵牌行为。 | 2,227/2,227 填；2,227 个目标全不同。T-34 `#41577` → `Company_T34_85M #53657`。公司名：`Company_`+单位后缀（2,204 个 `Unit_<X>`→`Company_<X>`；23 个 `Building_FOB_<X>`→`Company_FOB_<X>`；2,227/2,227）。目标 id 范围 47,327–113,258。 | 克隆单位就 clone 公司并改指新公司；别指向其他单位的原公司（所有公司子模块 + 运行期 UnitList 都共享/串扰）。公司是 1:1 的，没有反向指针。只改这条指针不会自动改公司标签/规模——那需要动新公司。 |
| **`ControllerName`** | `TableString` | 控制器分派键；与所属 selector 的 `ControllerName` 相同；全类一致。 | `CompanyUnitController` 2,227/2,227（全库唯一值）。 | 保持原值；若复制链路，两端的 `ControllerName` 必须仍同名。换别的值没有原版样本、未测。 |

> `schema_reference.json` 的 TCompanyUnitModuleDescriptor 条目：`objects=2227`；`CompanyDescriptor`（ObjectReference，used 2227/2227，sample `-> TUniteDescriptor`，人工释义「公司（班/排）描述符」）；`ControllerName`（TableString，2227/2227，sample `10426` = 字符串池「CompanyUnitController」）。它把公司目标自动标成「班/排」；从 `CompanyName`/`Company` 的命名和 1:1 计数看，更准确是**公司/兵牌编成实体**，不是用户牌组。

### 3.1 T-34 的选择器（selector 侧，附带）

| 对象 | 值 |
|---|---|
| 单位槽 | `Unit_T34_85M #19914` 的 `Modules["CompanyUnit"]`（0 基第 8 项 / 1 基第 9 项） |
| selector | `#28610` `TModuleSelector`（T-34 私有；2,227 个 CompanyUnit selector 各不相同） |
| `ControllerName` | `CompanyUnitController` |
| `Selection[0]` | `#34407`（共享，4,927 个 selector）→ `#47302` `ParamEquals_Integer(ParamId=11, ParamValue=1)` |
| `Default` | `#41577`（T-34 私有 `TCompanyUnitModuleDescriptor`） |
| filter 覆盖 | 无；`#34407` 不带 Descriptor |
| Default 的全部字段 | `ControllerName: "CompanyUnitController"`；`CompanyDescriptor: #53657` |

---

## 4. T-34 #41577 → `Company_T34_85M #53657` 全链

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
  NameInMenuToken 32280711575 · UnitMovingType 5 · Factory 9 · DescriptorId …0000000023070000
  └ Modules["CompanyUnit"] = #28610 TModuleSelector
       ControllerName = CompanyUnitController
       Selection[0] = #34407 → #47302 (ParamId=11, ParamValue=1)
       Default = #41577 TCompanyUnitModuleDescriptor
                   ControllerName    = "CompanyUnitController"
                   CompanyDescriptor = #53657 TUniteDescriptor Company_T34_85M
                       DescriptorId        00000000000000000300000023070000
                       _ShortDatabaseName  "Descriptor_Company_T34_85M"
                       ClassNameForDebug   "Company_T34_85M"
                       UnitMovingType      5
                       Modules            8 条 → 下表
```

### 4.1 #53657 的 8 条 Modules（完整）

| # | 槽 | 值（selector/直挂） | filter | Default 描述符 | 共享（按公司数） |
|---:|---|---|---|---|---:|
| 0 | `UnitListCompany` | `#58979` **直挂** `TUnitListCompanyModuleDescriptor` | — | 同左 | **1,520** |
| 1 | `Label` | `#70656` `TModuleSelector` | `#81169` = OR(AND(P11=2, Bool23), P11=1) | `#87907` `TWargameLabelModuleDescriptor` | 1（私有） |
| 2 | `TargetManager` | `#58981` `TModuleSelector` | `#81171` = P11=2 | `#81172` `TTargetManagerModuleDescriptor` | 2,204 |
| 3 | `StateEngine` | `#58982` `TModuleSelector` | `#34410` = OR(P11=1, P11=2) | `#81173` `TStateEngineModuleDescriptor` | 1,948 |
| 4 | `ModernWarfareOrderable` | `#58983` `TModuleSelector` | `#34410` | `#81174` `TModernWarfareOrderableModuleDescriptor` | 875 |
| 5 | `GroupableUnit` | `#58984` `TModuleSelector` | `#34410` | `#81175` `TGroupableUnitModuleDescriptor` | 2,227 |
| 6 | `IAStratModule` | `#21184` `TModuleSelector` | `#34410` | `#34723` `TIAStratModuleDescriptor` | 26 家（全库 52 次 = 公司 26 + 单位 26） |
| 7 | `Selection` | `#20882` `TModuleSelector` | `#34407` = P11=1 | `#34432` `TSelectionModuleDescriptor` | 2,227（全库 4,454 = 公司 + 单位） |

> T-34 的 8 槽里只有 **Label 链（#70656 → #87907）是 T-34 私有**；其余 7 槽的 selector/描述符都是共享对象（`UnitListCompany #58979` 共享给 1,520 家）。`#28610`、`#41577` 也是 T-34 私有，但它们的 filter `#34407` 共享给 4,927 个 selector。

### 4.2 T-34 公司模块的字段值

**UnitListCompany `#58979`（TUnitListCompanyModuleDescriptor，7 属性）**

| 属性 | 值 |
|---|---|
| `ControllerName` | `UnitListCompanyController` |
| `PorteurDescriptor` | `#81168` `TGfxDescriptorPorteur`（`_ShortDatabaseName = "GfxPorteurCompany"`） |
| `CompanyMergeRadius` | 26000.0 |
| `NbUniteInCompagnieToSpawn` | 1 |
| `NbUniteInCompagnieMax` | 4 |
| `EspaceEntreMembreCompany` | 4000.0 |
| `CanBeSupplied` | True |

**Label `#87907`（TWargameLabelModuleDescriptor，9 个属性）**

| 属性 | 值 | 说明 |
|---|---|---|
| `ControllerName` | `LabelController` | |
| `DisplayDescriptor` | `98`（TransTableReference） | 显示配置 |
| `CompanyName` | `32280711575` | = `Unit_T34_85M.NameInMenuToken`（2,227/2,227 全等） |
| `HintToken` | `935153265904` | = T-34 的 TypeUnit 模块 `#41576.TypeUnitHintToken`（2,227/2,227 全等） |
| `RTSTexture` | `#94390` | `RTS/NATO_Armored.png` |
| `NATOTexture` | `#94391` | `NATO/NATO_Armored.png` |
| `UnidentifiedNATO` | `#94112` | `RTS/NATO_Unidentified.png` |
| `UnidentifiedRTS` | `#94113` | `NATO/NATO_Unidentified.png` |
| `NATOTextureName` | `"NATO_Armored"` | |

**StateEngine `#81173`**：`InitialStateId = "CompanyInit"`，`StateEngineUpdateMode = 4`。

**ModernWarfareOrderable `#81174`**：13 个 True 字段（没有 False 字段；其余布尔未写 = 不提供）：
`CanMove`、`CanAttack`、`CanStop`、`CanFollowFormation`、`CanShoot`、`CanMerge`、`CanMoveAndAttack`、`CanSplitCompany`、`CanSpread`、`CanReverse`、`CanAskForSupply`、`CanGoGetSupply`、`CanLoadIntoTransport`。

**GroupableUnit `#81175`**：只有 `ControllerName = GroupableUnitController`（空占位，但内部状态机要用；别删）。

**IAStratModule `#34723`**：`InitStage = 2`、`ComportementIAStrat = 3`、`Fuite_IAStrat = -26.0`、`TypeForPoolSelection = 21`。

**Selection `#34432`**：`IsSelectable = True`、`IsHighlightable = True`。

**TargetManager `#81172`**：只有 `ControllerName`（空占位）。

### 4.3 T-34 链里哪些对象共享（易踩）

| 对象 | 类 | 被多少家/多少处引用 |
|---|---|---:|
| `#28610` selector | TModuleSelector | **1**（T-34 私有） |
| `#41577` 本类 | TCompanyUnitModuleDescriptor | **1**（T-34 私有） |
| `#34407` filter | TModuleSelectorFilter | **4,927 selector**（共享，别改） |
| `#58979` | TUnitListCompanyModuleDescriptor | **1,520 公司**（共享，别原地改） |
| `#70656` / `#87907` | Label selector / TWargameLabel | **1**（T-34 私有） |
| `#58981` / `#81172` | TargetManager | 2,204 公司 |
| `#58982` / `#81173` | StateEngine | 1,948 公司 |
| `#58983` / `#81174` | Orderable | 875 公司 |
| `#58984` / `#81175` | GroupableUnit | 2,227 公司 |
| `#21184` / `#34723` | IAStratModule | 26 公司 + 26 单位 = 52 |
| `#20882` / `#34432` | Selection | 2,227 公司 + 2,227 单位 = 4,454 |

---

## 5. 公司实体 `TUniteDescriptor` 上有什么

### 5.1 五个字段（2,227 家）

| 字段 | 填 / 类型 | 含义 / 典型值 |
|---|---|---|
| `DescriptorId` | 2,227；16 字节 | 唯一 GUID（6,958 个带 DescriptorId 的对象两两不同；公司 2,227 个全不同）。T-34 公司 = `00000000000000000300000023070000`；单位 = `00000000000000000000000023070000`。**2,204 对地面 unit/company 的末 4 字节相同（第 3 个 u32 公司=3、单位=0），23 个 FOB 对不满足**——像成对生成，但机制未知，别按位拼 ID。 |
| `Modules` | 2,227；List of (name→ref) pairs | 7–9 条（§5.2）。公司一切行为从这里开始。二进制必须保持 list(17)+pair(34)，不是 map(18)（rd_mod fpv.md:59）。 |
| `_ShortDatabaseName` | 2,227；TableString | `Descriptor_Company_<X>`；2,227/2,227 按单位 `_ShortDatabaseName` 的后缀改名而来。T-34 = `Descriptor_Company_T34_85M`。 |
| `ClassNameForDebug` | 2,227；TableString | `Company_<X>`；2,204 个 `Unit_<X>`→`Company_<X>`，23 个 `Building_FOB_<X>`→`Company_FOB_<X>`，2,227/2,227。T-34 = `Company_T34_85M`。 |
| `UnitMovingType` | 2,204；Int32；23 FOB 缺 | 与持有单位逐家相等 2,227/2,227。分布：1=372、2=49、3=293、5=516、6=541、7=143、8=258、9=32（4 无值）；23 个 FOB 没有。 |

**公司没有** `Factory`、`NameInMenuToken`、`MotherCountry`、`ProductionPrice`、`ShowInMenu` 等字段（这些是兵牌单位本体的）。公司名/图标/标签全部在模块里。

### 5.2 11 种模块槽（全库）

| 槽 | 公司数 | 值形态 | 不同目标描述符 | 共享 / 备注 |
|---|---:|---|---:|---|
| `UnitListCompany` | 2,227 | **直挂** `TUnitListCompanyModuleDescriptor` | **7** | `#58979`×1,520；`#77119`×279；`#74508`×247；`#59731`×142；`#81099`×23；`#74909`×15；`#113253`×1。详见 §6。 |
| `Label` | 2,227 | selector → `TWargameLabelModuleDescriptor` | 2,195 | 2,184 个 ×1、10 个 ×2、`#94085` ×23（FOB）。2,195 个 selector。 |
| `TargetManager` | **2,204** | selector → `TTargetManagerModuleDescriptor` | 1 | `#81172`；selector `#58981` 2,204 家；filter `#81171` = P11=2；23 FOB 没有。 |
| `StateEngine` | 2,227 | selector → `TStateEngineModuleDescriptor` | 2 | `#81173`×1,948（UpdateMode 4）；`#91302`×279（UpdateMode 12，279 固定翼）；两者 `InitialStateId = CompanyInit`；filter `#34410`。 |
| `ModernWarfareOrderable` | 2,227 | selector → `TModernWarfareOrderableModuleDescriptor` | **24** | `#81174`×875、`#81342`×349、`#91303`×279、`#81459`×183、`#89819`×122… 24 套命令布尔；filter `#34410`。 |
| `GroupableUnit` | 2,227 | selector → `TGroupableUnitModuleDescriptor` | 1 | `#81175` 全部 2,227 家；selector `#58984`；filter `#34410`。 |
| `IAStratModule` | 2,227 | selector → `TIAStratModuleDescriptor` | **78** | 最大 `#34474`×117、`#34661`×107、`#34576`×97、`#34681`×97、`#34449`×90、`#34694`×83；filter `#34410`。 |
| `Selection` | 2,227 | selector → `TSelectionModuleDescriptor` | 1 | `#34432`（IsSelectable/IsHighlightable 都 True）；selector `#20882` 全库 4,454 次（公司 2,227 + 单位 2,227）；filter `#34407` = P11=1。 |
| `LinkToDistrict` | 372 | **直挂** `TLinkToDistrictModuleDescriptor` | 1 | `#59208`（`RelativeScanningPosition = (0, 0, 520.0)`）；**集合恰等于有 `GroupeCombat` 的 372 个单位**。 |
| `TransporterCompany` | 287 | selector → `TTransporterCompanyModuleDescriptor` | 2 | `#81457` LoadRadius 5720×285；`#89634` LoadRadius 11440×2；filter `#81171` = P11=2；**集合恰等于有 `Transporter` 的 287 个单位**。 |
| `Airplane` | 279 | **直挂** `TAirplaneModuleDescriptor` | 1 | `#77121`（EvacuationTime 8.0）；**集合恰等于有 `AttacheAeroport` 的 279 个单位**。 |

槽位总数 18,731；组合只有三档：**7 槽（23 家 FOB）= 7 个基础槽；8 槽（1,266 家）= 基础 + 1 个额外槽；9 槽（938 家）**。2,227 个公司本体全不同，但模块对象只有 2,313 个不同（按 selector/直挂对象计；解析后的 Default 描述符也 2,313 个）。

### 5.3 能力槽与单位模块一一对应（本次重算，集合完全相等）

| 公司槽 | 家数 | 单位侧模块 | 单位数 | 相等？ |
|---|---:|---|---:|---|
| `LinkToDistrict` | 372 | `GroupeCombat` | 372 | ✅ |
| `TransporterCompany` | 287 | `Transporter` | 287 | ✅ |
| `Airplane` | 279 | `AttacheAeroport` | 279 | ✅ |
| `TargetManager` | 2,204 | （全部非 FOB 的 TUniteAuSol） | 2,204 | ✅ |

→ 拼单位时按原型（archetype）看：步兵多 `LinkToDistrict`，运输车加 `TransporterCompany`，固定翼加 `Airplane`，所有非 FOB 的 TUniteAuSol 单位都有 `TargetManager`；23 个 FOB 只有基础 7 槽。

### 5.4 公司模块的 selector 条件门

| filter | Condition | 谁用（按公司） |
|---|---|---|
| `#34410` | `OR(#47302, #47303)` = P11=1 或 2 | StateEngine 2,227、ModernWarfareOrderable 2,227、GroupableUnit 2,227、IAStratModule 2,227（filter 全库被 3,741 个不同 selector 引用） |
| `#34407` | `#47302` = P11=1 | Selection 2,227 家（全 2,227 个 company Selection selector）；23 个 FOB Label（`#81100`） |
| `#81171` | `#47303` = P11=2 | TargetManager 2,204 家 + TransporterCompany 287 家（全库 3 个 selector 用） |
| `#81169` | `#94109` = OR(AND(#47303, ParamEquals_Boolean(ParamId=23)), #47302) | 2,204 家非 FOB Label（2,194 个不同 selector）；`ParamId=23` 含义未知 |

全部 0 个 `filter.Descriptor` 覆盖（所有公司模块 filter 都只带 Condition，无 Descriptor）。→ 同一家公司里，**Selection 只在 P11=1 出现，TargetManager/TransporterCompany 只在 P11=2 出现，StateEngine/Orderable/Groupable/IAStrat 在两个上下文都有**。P11 的 1/2 是什么仍未定（TModuleSelector 深档 §3/§12）。

### 5.5 Label（兵牌名称/图标）细节

- 2,227 条公司 Label 引用（2,195 个不同 `TWargameLabelModuleDescriptor` 对象；10 个各被 2 家共用、`#94085` 被 23 个 FOB 共用）。
- 字段填充：ControllerName/DisplayDescriptor/CompanyName/HintToken/RTSTexture/NATOTexture 各 2,227；UnidentifiedNATO/UnidentifiedRTS/NATOTextureName 各 2,204；IsAltitudeDependent 541、IsTransporter 287、IsPlane 279、IsCommandementUnit 163、IsSupply 92、IsBuilding 23。
- **身份镜像（本次重算）**：`CompanyName == 单位 NameInMenuToken` **2,227/2,227**；`HintToken == 单位 TypeUnit 模块的 TypeUnitHintToken` **2,227/2,227**（单位本体没有 TypeUnitHintToken 字段，注意别比错对象）。
- **Is* 标记与单位能力集合 100% 相等**：`IsCommandementUnit` 163 ↔ 单位 `CommandManager` 163；`IsTransporter` 287 ↔ `Transporter` 287；`IsPlane` 279 ↔ `AttacheAeroport` 279；`IsSupply` 92 ↔ `Supply` 92；`IsBuilding` 23 ↔ `Building` 23；`IsAltitudeDependent` 541 ↔ `UnitMovingType=6` 541。  
  （163 个指挥单位的两边配对见 06-misc.md；本类档案重算一致。）
- **共享/同名**：除 FOB 外有 10 个 Label selector 各被 2 家共用（例：`#62796`/#83481 给 Unit_Ferret_Entac_ANZ + Unit_Ferret_Entac_SA；`#79910`/#93243 给 Unit_Mig29_POL + Unit_Mig29_RDA；`#77939`/#91868 给 Unit_F14_Tomcat + Unit_F14_Tomcat_Army）。它们 `CompanyName` 相同（同 hash）。改其中一个必须克隆 selector+描述符，否则串另一个。
- Label selector 条件：2,204 家非 FOB 用 `#81169`（上表），23 个 FOB 用 `#34407`（P11=1）的 selector `#81100` → `#94085`（CompanyName=67148）。

### 5.6 ModernWarfareOrderable（公司命令）

- 全库 24 个 `TModernWarfareOrderableModuleDescriptor`，**全部且仅仅**挂在公司（2,227 家）；每个公司 1 个。24 个不同 selector / 描述符对；filter 都是 `#34410`。
- 共享：`#81174` ×875（13 个 True，T-34 公司用它）、`#81342` ×349、`#91303` ×279（航空 13 个 True：CanAirplanePatrol/Attack/TakeOff/Evacuate/CanRefuelAirplane/CanRepairAirplane/CanRearmAirplane/CanAirplaneShoot + CanMove/CanStop/CanFollowFormation/CanShoot/CanMoveAndAttack）、`#81459` ×183、`#89819` ×122 … 全表见附录 A。
- **命令在公司而非单位**：`TUniteAuSolDescriptor` 没有任何 Orderable 槽（旧档 05 也说「2,204 地面 0 个」）；要开/关命令改公司的 Orderable 描述符（克隆 selector→Default 后改 Bool）。FPV 的实例：禁 CanLand/CanGoUp/CanGoDown/CanMerge/CanSplitCompany/CanFollowFormation/CanSpread/补给/运输；engineer 的实例：禁 CanShoot/CanAttack/CanMoveAndAttack。
- 该类声明 29 个属性 = `ControllerName` + 28 个布尔；24 套描述了这些布尔的不同子集（没出现的布尔视为不提供）。完整的 24 套见附录 A。

### 5.7 其余公司模块（速查）

- **StateEngine**：2 个描述符：`#81173`（1,948 家，UpdateMode 4）、`#91302`（279 家，UpdateMode 12，全部飞机）；都 `InitialStateId = "CompanyInit"`。共享 selector 2 个（`#58982`、`#77122`），filter `#34410`。
- **IAStratModule**：78 个描述符/78 个 selector（#34474 ×117 最大）；T-34 的 `#34723` 为 26 家共用（总 52 = 26 公司 + 26 单位）。字段：InitStage、ComportementIAStrat、Fuite_IAStrat、TypeForPoolSelection。它与单位级共用同一批 78 个 `TIAStratModuleDescriptor` 对象（例如 `#21184` 同时被 26 家公司和 26 个单位引用），不是公司专属。
- **Selection**：全公司共用 `#34432`（selector `#20882`、filter `#34407`）；和 2,227 个单位的 Selection **同一个 selector**（共 4,454 次）。改它等于改所有单位+公司。
- **GroupableUnit**：`#81175` 所有 2,227 家。**保留它**；它参与 company 状态机（FPV 删它崩溃）。
- **TargetManager**：`#81172` 2,204 家（FOB 无），空壳只有 ControllerName。是不是 FOB 故意没有？数据如此，别补。
- **LinkToDistrict #59208**：直挂 372 家，`RelativeScanningPosition (0,0,520.0)`，对应有 GroupeCombat 的步兵。
- **TransporterCompany**：2 个：`#81457` LoadRadius=5720（285 家）、`#89634` LoadRadius=11440（2 家）；对应有 Transporter 的 287 单位；filter P11=2。
- **Airplane #77121**：直挂 279 家，EvacuationTime=8.0；对应有 AttacheAeroport 的 279 单位。

---

## 6. `UnitListCompany`：7 个共享模板（不是成员表）

`TUnitListCompanyModuleDescriptor` 声明 7 个属性：`ControllerName`、`PorteurDescriptor`、`CompanyMergeRadius`、`NbUniteInCompagnieToSpawn`、`NbUniteInCompagnieMax`、`EspaceEntreMembreCompany`、`CanBeSupplied`。**没有 `UnitList` 字段**（旧浅层文档 05 说的「成员列表」是运行期 UnitList 容器）。全库 2,227 家公司只引用 **7 个**对象：

| ULC | 公司数 | CompanyMergeRadius | ToSpawn | Max | Espace | CanBeSupplied | 典型用户（Factory 分布摘要） |
|---|---:|---:|---:|---:|---:|---|---|
| `#58979` | **1,520** | 26000.0 | 1 | **4** | 4000.0 | True | **T-34 用这个**；主力车辆/坦克/炮兵/步兵（Factory 3:64, 6:294, 8:398, 9:231, 10:198, 12:12, 13:323） |
| `#77119` | 279 | 19500.0 | 1 | 1 | 8000.0 | **缺**（语义未知） | 固定翼：Factory 7:264 + 12:15；全部 UnitMovingType 6 |
| `#74508` | 247 | 19500.0 | 1 | **2** | 8000.0 | True | 直升机：Factory 11:167, 10:45, 3:27, 12:8；全部 MovingType 6 |
| `#59731` | 142 | 26000.0 | 1 | 1 | 4000.0 | True | Factory 3:112 + 12:30（支援/指挥/舰船等，Max=1） |
| `#81099` | 23 | **5720.0** | 1 | 1 | **缺** | True | 23 个 FOB（Building_FOB_*） |
| `#74909` | 15 | 19500.0 | 1 | 1 | 8000.0 | True | 15 个指挥直升机（Factory 3；MovingType 6） |
| `#113253` | 1 | 19500.0 | 1 | **4** | 4000.0 | True | 唯一 `Unit_HEMTT_E3`（Factory 9） |

- **所有 7 个模板的 `ToSpawn` 都是 1**；`Max` 分布：4 = 1,521 家、2 = 247 家、1 = 459 家。`PorteurDescriptor` 7 个全指 `#81168`（`TGfxDescriptorPorteur`，`_ShortDatabaseName = GfxPorteurCompany`）。`ControllerName` 全 `UnitListCompanyController`。
- Toolkit 的释义（`parameters/units.md` §Command and company）：`NbUniteInCompagnieMax / NbUniteInCompagnieToSpawn` = **Allowed and initial company size**；`CompanyMergeRadius` = **company-merging distance**；`EspaceEntreMembreCompany` = **distance between company members**。`CanBeSupplied`、`PorteurDescriptor` 没有社区说明。
- **单位换算未知（推测）**：若与位置字段同为 ×7/520，则 26000≈350m、19500≈262.5m、5720≈77m；4000≈53.8m、8000≈107.7m；LoadRadius 5720≈77m、11440≈154m。Toolkit 只说「distance」，本档案没有实测，仅作量级参考。
- **J20 教训（已实测）**：独立公司 `126364` 的 `ToSpawn`/`Max` 都从 4/4 改回 1/1 后，用户确认多机/残留/主预览异常都解决（`tank_model_creation.md:171`、`model.md:334`、`logs/2026-12-08-model-refinement.md:116-118`）。**至少对固定翼，两个字段都为 4 时会一次生成 4 架**（两个字段各自贡献多少需 CU-T3）；T-34 的 1/4 不等于会初始生 4 台。
- 若为飞机做克隆，按 `airborne_ew/build_data.py:31-42` 的做法：克隆公司后遍历 `Modules`，凡带 `NbUniteInCompagnieMax` 的 ULC 都设 1/1；这是通用做法，因为原版飞机都应是 1/1。
- Max=4 的 1,521 家中仍有 24 家的 Orderable 不写 `CanMerge`；Max=1 的 459 家中有 23 个 FOB 和 19 家写 `CanMerge=True`。所以 `Max`、`CanMerge`、`CanSplitCompany` 是**三份独立数据**，是否联动要测（CU-T3）。

---

## 7. 怎么用 / 怎么改

### 7.1 先读链（对象页 / 脚本）

`unit.Modules["CompanyUnit"].Default.CompanyDescriptor`，三段引用。T-34 的 #28610 → #41577 → #53657 即可。读完本类只要点开公司，即可看到 8 个公司槽（§4.1）；公司才是修改主战场。T-34 的单位模块表有 25 条，但只有第 9 条（0 基第 8）是 CompanyUnit；公司另算 8 条、别混。

### 7.2 克隆一个新单位 + 新公司（推荐流程）

1. 选同 archetype 的 donor（坦克用 T-34，固定翼用任一固定翼，FOB 用 FOB；不要拿坦克公司配飞机）。
2. `unit' = e.clone(unit, key)`；读原 `selector = unit.Modules["CompanyUnit"]`、`cu = d.read(selector).Default`、`cid = d.read(cu).CompanyDescriptor`（这一步只读，先别单独 clone selector/cu；第 4 步会成对克隆）。`e.clone` 对带 DescriptorId 的对象会生成新的 sha256-based GUID，所以新单位与后面的新公司各自拿到新 DescriptorId。
3. `company' = e.clone(cid, key+'/company')`；改 `company'.ClassNameForDebug = "Company_<新后缀>"`、`_ShortDatabaseName = "Descriptor_Company_<新后缀>"`。
4. 用 `new_selector, new_cu = e.selector(selector, key, CompanyDescriptor=e.ref(company'))`：它先克隆 Default（=new_cu）并 patch `CompanyDescriptor` 指向新公司，再克隆 selector（=new_selector）并让它 `Default` 指 new_cu；把 `mods['CompanyUnit']` 改指 new_selector。若用别的工具，等价于「克隆 selector + 克隆 cu + 设 new_selector.Default=new_cu / new_cu.CompanyDescriptor=company'」。
5. 把原公司 `Modules` 的槽位表（槽名→值）原样挂到新公司（可先沿用原引用；要改的槽按第 6 步克隆）。**所有 2,227 家共有的 7 槽**：`UnitListCompany`、`Label`、`StateEngine`、`ModernWarfareOrderable`、`GroupableUnit`、`IAStratModule`、`Selection`。TUniteAuSol 单位再加 `TargetManager`；有 GroupeCombat / Transporter / AttacheAeroport 的分别加 `LinkToDistrict` / `TransporterCompany` / `Airplane`（§5.3）。FOB 就 7 槽。
6. 只克隆要改的模块链：selector 类（Label/StateEngine/Orderable/Groupable/IAStrat/Selection/TargetManager/TransporterCompany）用 `e.selector(原 selector, key, **字段)`（一次克隆 selector + Default），直挂类（`UnitListCompany`/`LinkToDistrict`/`Airplane`）用 `e.clone(原对象, key)` 后 patch。**不要**只改共享的 Default，也不要让旧 selector 仍指旧对象。
7. 如走 rd_mod 的 EXPR 导出：给新单位与新公司各加 `$/GFX/Everything` 下的 `Descriptor_Unit_...` / `Descriptor_Company_...` 路径（`special_category/build.py:18-57` 的 `export_units`）；只把 unit 加入 `TShowRoomDeckSerializer.PactUnitIds` 和 `TAllUnits.PlayableUnits`（不加上公司）。`e.clone` 会自动给带 DescriptorId 对象新 GUID。

### 7.3 常见改动 → 改哪里

| 想改什么 | 改哪个对象 | 具体 |
|---|---|---|
| 兵牌显示名 | 公司 `Label` | `CompanyName` = 单位 `NameInMenuToken`（2,227/2,227 相等）；还要同步单位本体 `NameInMenuToken` 与 TypeUnit 模块的 `NameInMenuToken`，否则不一致。改 Label 必须 clone Label selector `#70656` 型 + Label 描述符。 |
| 兵牌提示/兵种文本 | 公司 `Label.HintToken` | = 单位 TypeUnit 模块 `TypeUnitHintToken`（2,227/2,227）。注意单位本体没有这个字段。 |
| 兵牌图标/Label 标记 | 公司 `Label` 的 RTSTexture/NATOTexture/…/Is* | T-34 的图标是 RTS/NATO 两张 `NATO_Armored`；`IsCommandementUnit` 163 与 CommandManager 163 相等，但只改它是否真给指挥资格未测（06-misc E10）。 |
| 一卡初始几台 / 可合多少 | 公司 `UnitListCompany` 的 `NbUniteInCompagnieToSpawn` / `NbUniteInCompagnieMax` | 全库 ToSpawn=1；T-34 是 1/4；固定翼 1/1。J20 已实测 4/4 会多机；改前 clone ULC（#58979 被 1,520 家共用）。 |
| 合并距离/间距/能否被补给 | 公司 `UnitListCompany` 的 `CompanyMergeRadius` / `EspaceEntreMembreCompany` / `CanBeSupplied` | 原始 float；换算未验证。 |
| 可用命令 | 公司 `ModernWarfareOrderable` 的布尔 | 24 套；T-34 #81174 13 个 True；航空 #91303 13 个航空命令。克隆 selector→Default 再 patch。不要动单位（单位没有 Orderable）。 |
| 指挥资格 | 公司 `Label.IsCommandementUnit` + 单位 `CommandManager` | 原版 163/163 成对；只改一边是否有效未测。 |
| 编队/分合状态机 | 公司 `StateEngine`（CompanyInit, UpdateMode 4/12）与 `GroupableUnit` | 别删 GroupableUnit（FPV 删 → BE4C2A 崩溃）；UpdateMode 12 只给 279 架飞机公司。 |
| AI 战略 | 公司 `IAStratModule`（78 个） | 与单位级共用同一批 78 个 `TIAStratModuleDescriptor`；T-34 公司 #34723。 |
| 编成槽位按能力 | LinkToDistrict / TransporterCompany / Airplane | 分别对应 GroupeCombat / Transporter / AttacheAeroport 的 372 / 287 / 279 家；集合完全相等。 |

### 7.4 参考代码轮廓（rd_mod Editor 风格，非本档案实跑）

```python
u = e.clone(donor, 'my/unit')                       # 新的 unit（新 DescriptorId）
mods = dict(d.read(u)['Modules'])
sel = mods['CompanyUnit']['ref']                    # 原 selector
cu  = d.read(sel)['Default']['ref']                 # 原 TCompanyUnitModuleDescriptor
company_src = d.read(cu)['CompanyDescriptor']['ref']

company = e.clone(company_src, 'my/company')        # 新 TUniteDescriptor（新 GUID）
e.patch(company, ClassNameForDebug='Company_MY_X',
        _ShortDatabaseName='Descriptor_Company_MY_X')

new_sel, new_cu = e.selector(sel, 'my/company-link',
                             CompanyDescriptor=e.ref(company))
mods['CompanyUnit'] = e.ref(new_sel)
# 公司 Modules 逐槽处理；只对要改的槽调用 e.selector / e.clone 再 patch 字段
e.patch(u, Modules=list(mods.items()))
# 导出：Descriptor_Unit_MY_X + Descriptor_Company_MY_X 都进 $/GFX/Everything；
# PactUnitIds / PlayableUnits 只加 unit。
```

（`e.selector` 的定义见 `rd_mod .../fpv/build_data.py:64-72`：克隆 Default 并 patch，克隆 selector 并把 Default 改指新 body。`e.clone` 对新 DescriptorId 的生成见 L42-54。）

---

## 8. 坑（按风险排序）

1. **只 clone 公司 ≠ 隔离**：所有公司子模块默认共享；T-34 的 8 槽里 7 槽都是共享对象（§4.3）。要改哪个槽，就克隆那个槽的 selector→Default（或直挂描述符）。
2. **UnitListCompany 模板 7 个全库共用**，`#58979` 覆盖 1,520 家（包括 T-34、M1A1、2K22 等）。只改 `ToSpawn`/`Max`/`MergeRadius` 不 clone → 1,520 家一起变。
3. **共享 filter 不能改**：`#34407` 4,927 个 selector、`#34410` 3,741 个、`#81169` 2,194 个、`#81171` 3 个。它们是 selector 的 `Selection` 引用，不是本类字段，但一改就全库乱。
4. **不要给两家单位共用一家公司**：Label / Orderable / StateEngine / ULC / Selection 全部共享；公司也没有反向指针能区分。rd_mod 的做法是每个复制单位都 clone 公司并重新登记 GUID/导出路径。
5. **不要用错原型模板**：T-34 的 1/4、26000、4000、CanBeSupplied=True 不是飞机/ FOB / 指挥直升机的值。飞机 1/1/19500/8000/无 CanBeSupplied；FOB 1/1/5720/无 spacing；指挥直升机 1/1/19500/8000。
6. **ToSpawn≠Max**：全库 ToSpawn 都是 1；Max=4 的 1,521 家不表示一张卡会一次生 4 台。J20 误把两者设 4，已实测多机/残留/预览异常；恢复 1/1 才正常。改数量先取同 archetype 的 Max。
7. **删 GroupableUnit 会崩溃**（FPV 2026-12-08，BE4C2A）；禁用命令请改公司 Orderable 的布尔，不要删模块。
8. **Label 也会共享**：10 个 selector 各 2 家、FOB 23 家共享 `#94085`。改 Label 必须 clone selector+描述符；`CompanyName` 与单位 `NameInMenuToken`、`HintToken` 与 TypeUnit `TypeUnitHintToken` 的 2,227/2,227 相等关系要保持。
9. **公司模块的上下文门不一样**：Selection 只在 P11=1（#34407），TargetManager/TransporterCompany 只在 P11=2（#81171），核心 4 槽是 OR(1,2)（#34410），Label 还有 Boolean ParamId=23 的 2,204 家特殊条件（#81169）/FOB 只用 P11=1。不要假设公司模块在两个场景都天然可用。
10. **本类的 CompanyUnit selector 只有 P11=1**：2,227 个全是 `#34407`，无 Descriptor、无 P11=2 分支。未命中时是落回 Default 还是模块消失未定；FPV 要在 spawned context 允许才清空 Selection。别把它当作「永远在场」。
11. **不要手拼 DescriptorId**：公司 GUID 16 字节、2,227 个全不同；2,204 对地面单位/公司末 4 字节相同只是观察到的成对生成，规则未明。clone 时生成新 GUID（rd_mod `Editor.clone` 用 sha256(alias)[:16]），否则运行期 GUID 查找会冲突/不能进存档。
12. **FOB 只有 7 槽且没有 UnitMovingType**；不要以 T-34 的 8 槽作「最小公司」模板。23 个 FOB 缺 TargetManager 也正常。
13. **公司不是 deck 条目**：只给 unit 加 `PactUnitIds` / `PlayableUnits`；公司需要的是 EXPR 导出路径。也不要找 battalion 层（NDF 没有）。
14. **别把 T-34 与 T-34_85M1 混淆**：Unit #19914 / Company #53657 vs Unit #19915 / Company #53662；本档案的 #41577、#28610、#70656 都是 #19914 的。

---

## 9. 证据（全部可由原库复算）

- **类**：`class_id=101` `TCompanyUnitModuleDescriptor` 2,227 个对象；声明属性仅 `ControllerName`、`CompanyDescriptor`（PROP 592/593）；两者均 2,227/2,227；所有 `ControllerName` = `CompanyUnitController`。
- **引用闭合**：全库 385,763 条对象边扫描（含 List/Map/MapList）→ 本类 2,227 个实例各 1 入边，全部 `TModuleSelector.Default`；0 Descriptor 覆盖、0 其它类入边；出边 2,227 条，2,227 个不同 TUniteDescriptor 目标；无孤儿。
- **持有者**：2,204 个 TUniteAuSolDescriptor（全）走 `Modules[8].CompanyUnit`；23 个 TUniteDescriptor（全 `Building_FOB_*`）走 `Modules[21].CompanyUnit`；公司自身和 391 个其它 TUniteDescriptor 无该槽。2,641 TUniteDescriptor = 2,227 公司 + 23 FOB + 391 其它。
- **selector/filter**：2,227 个私有 selector；全部 `Selection=[#34407]`；`#34407` 的 `#47302` = `ParamEquals_Integer(11,1)`；#34407 被 4,927 个 selector 引用（TypeUnit 2,227、CompanyUnit 2,227、GroupeCombat 372、ScannerConfiguration 97、Experience 2、Selection 1、Label 1）。
- **公司实体**：2,227 个 TUniteDescriptor，字段填充 5 项中前 4 项 2,227、UnitMovingType 2,204；名称规则 2,227/2,227；UnitMovingType == 持有单位 2,227/2,227；公司入边只有本类 2,227 条。DescriptorId：6,958 个带该字段对象两两不同，公司 2,227 个全不同；2,204 对地面 unit/company 末 4 字节相同，FOB 23 对不同。
- **公司模块**：18,731 条边、2,313 个不同直接模块对象/2,313 个不同解析后描述符；槽数分布 7/8/9 = 23/1,266/938；各槽家数见 §5.2；额外槽与单位侧 GroupeCombat 372 / Transporter 287 / AttacheAeroport 279 集合完全相等。
- **共享**：§5 / §6 表（#58979 1,520；#77119 279；#74508 247；#59731 142；#81099 23；#74909 15；#113253 1；#81172 2,204；#81173 1,948；#91302 279；#81174 875；#81175 2,227；#34432 2,227 公司；#20882 4,454 次；#21184 52 次；#59208 372；#81457 285；#89634 2；#77121 279 等）。
- **Label 镜像**：CompanyName == unit NameInMenuToken 2,227/2,227；HintToken == unit TypeUnit.TypeUnitHintToken 2,227/2,227；Is* ↔ 单位能力集合全等（163/287/279/92/23/541）。
- **T-34**：见 §4；#41577 只有 2 字段，值为 `CompanyUnitController` / `#53657`；#53657 5 字段 + 8 槽全部见 t34_snapshot。
- **社区**：Toolkit units.md §Command and company 4 行（见 §6）；Toolkit 无 CompanyUnit/UnitListCompany 专页；rd_mod 的 J20 用户实测、FPV/ENGINEER、SPECIAL_CATEGORY、RUS 试作的引用见 §1.1 与 §10。

---

## 10. 资料（查过的）

- `docs/modules/DEEP_PLAN.md` §2（深度标准与对象页目标）。
- `data/reports/schema_reference.json` — TCompanyUnitModuleDescriptor 条目。
- `docs/modules/05-identity-logic.md` §TCompanyUnitModuleDescriptor（L67–81；旧浅层；本档案修正其 UnitListCompany 成员列表说法）；`docs/modules/00-overview.md`；`docs/UNIT_AUTHORING_GUIDE.md` §3.2（L201–236）/L244/L601；`docs/NDF_DATA_GRAMMAR.md` L254、L288；`docs/UNIT_SCHEMA.md` L286、L418。
- `docs/modules/deep/TModuleSelector.md` §3（L55–81，共享 filter/#34407/#34410/#81169/#81171、6 个 condition）、L124；`docs/modules/deep/TUIResourceTexture.md` L21/L205/L229（T-34→#53657→Label #87907；标签图在公司外部对象上）；`docs/modules/06-misc.md` L120–135（CommandManager ↔ IsCommandementUnit 163/163）。
- **社区 WGRD Mod Toolkit**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md` §Command and company（L93–101）；decks.md / text-settings.md 无 company/battalion 条目（搜索过）。
- **rd_mod**：`development/docs/DATA_MODEL.md` L58/L90；`tank_model_creation.md` L171；`model.md` L334；`development/logs/2026-12-08-model-refinement.md` L116–118；`development/docs/FPV.md` L12/L22/L28–30；`fpv.md` L57/L65–67/L79–83；`development/docs/ENGINEER.md` L31/L42–43；`development/docs/SPECIAL_CATEGORY.md` L10/L23–25；`DECK_AND_FACTIONS.md` L64–65。
- **rd_mod 工具**：`development/tools/runtime/fpv/native_factory.h` L240–243/L276–284；`fpv/build_data.py` L42–72；`airborne_ew/build_data.py` L31–42；`engineer/build_data.py` L20–31；`special_category/build.py` L18–57、L91–119。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L8448–8452（TCompanyUnitModule/Descriptor）、L9179–9184（TUnitListCompanyModule/Descriptor）。
- `archive/shelved/bigmek_data/schema/Unit_T80U_full.json`（旧快照：TUnitListCompany #58979 7 字段，与当前一致）。
- 搜索关键词（未找到更多）：Toolkit 全文 `company|battalion|platoon`；`CompanyUnit|UnitListCompany|CompanyDescriptor|CompanyMergeRadius|NbUniteInCompagnie|CompanyUnitController`；NDF 类名/属性名中 `battalion|bataillon`；NDF 字符串里只有 28 个 deck 规则名（FirstBattalionMoral 等），无实体类/字段。

---

## 11. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

> 本档案没有启动游戏、没有改 NDF；下面都是待做规格。所有实验用一次性 NDF 副本；每次只动一个变量并保留原对象字节对照。

| id | 做什么 | 判据 / 预期 | 状态 |
|---|---|---|---|
| **CU-T1** | **换公司指针**：克隆 T-34 #19914 与其 CompanyUnit selector/#41577；A：CompanyDescriptor→`Company_M1A1_Abrams #51083`（同为坦克、Label 不同）；B：→`Company_AH64_Apache #55738`（直升机公司，ULC #74508、Max=2、Orderable #89819）。不改单位/外观/武器/TypeUnit。进战斗部署观察卡名/图标、标签、生成台数、命令按钮。 | A 应改读 M1A1 的 Label（与单位自身 NameInMenuToken/TypeUnit 的 T-34 名称不一致是信号）；B 若命令/规模跟随，则编制完全读公司；若跨 UnitMovingType（6 vs 5）崩溃，说明公司必须与单位 archetype 匹配。 | not_run |
| **CU-T2** | **ULC 共享边界**：A：一次性副本里只改共享 `#58979.ToSpawn` 1→3（不 clone），看 T-34、M1A1、Tunguska 等 1,520 家是否都变 3；B：clone #58979 并把新公司槽指向新 ULC，再改 ToSpawn=3，只新单位变。 | A 全 1,520 家受影响/崩溃（证明不能原地改）；B 只有新单位变（证明正确克隆）；顺带测 #81174/#81173 也同样串。 | not_run |
| **CU-T3** | **ToSpawn vs Max 解耦**：克隆 T-34 + 逐级克隆 8 槽公司模块。A ToSpawn=2,Max=4；B 1,1；C 4,4；D 1,4 原版。看首次生成台数、能否 Merge/Split、预览/切换残留。 | 已有 J20 旁证：4/4 → 多机/残留，1/1 → 正常。预期 ToSpawn 是初始生成数（A=2、C=4），Max 是合编上限；本实验钉死 Max 的语义与 CanMerge 联动。 | not_run |
| **CU-T4** | **CompanyUnit selector 门控**：克隆 T-34；A Selection=[]（FPV 做法）；B Selection 改 `#47303`（P11=2）；C 删 CompanyUnit 槽；D 原样对照。分别在军械库/战斗/FPV spawned context 看能否选中/出兵牌。 | 判 #34407 是否必需、无 Selection 是否无条件生效、未命中是落回 Default 还是模块消失；验证 FPV 的「spawned context 需允许」说法。 | not_run |
| **CU-T5** | **删公司模块后果**：克隆 T-34+公司，逐份删除：A GroupableUnit；B ModernWarfareOrderable；C Selection；D IAStratModule；E 对有 Transporter 的单位删 TransporterCompany；F 删 TargetManager。每份部署/选中/下令/分合并读错误日志。 | 已有旁证：删 GroupableUnit 在 BE4C2A 空指针崩溃（FPV 2026-12-08），恢复即正常。其余槽的缺失后果（能否加载、崩溃或静默退化）未知；本实验补全。 | not_run |
| **CU-T6** | **Label 共享与改名**：A 克隆 T-34 公司但共用 Label selector `#70656`/`#87907`，改新单位 NameInMenuToken → 看卡面是否仍 T-34；B 克隆 Label selector+Default，改 CompanyName/HintToken 并同步单位/TypeUnit 名称 → 看只新单位变；C 克隆 Label 只设 IsCommandementUnit=True（不加 CommandManager）看 HQ 资格（06-misc E10）；D 对共用 selector 的同名对（如 #62796）只改一家看另一家是否串。 | CompanyName/HintToken/图标由公司 Label 提供（2,227/2,227）；A 应不改名、B 应改名且不串；C 判 IsCommandementUnit 是否足够；D 验证 Label 共享串扰。 | not_run |
| **CU-T7** | **独立公司 GUID/导出/存档**：按 rd_mod 流程生成 T-34 变体（新单位、新 CompanyUnit selector/#41577、新公司+8 槽）。A：Unit/Company 各加 `$/GFX/Everything` 路径，只 unit 进 PactUnitIds/PlayableUnits，保存/退出/重启/读档/部署；B：故意不加 Company 的 EXPR 路径；C：把新单位 CU CompanyDescriptor 指回原 #53657（共享公司）。 | A 应能恢复并部署；B 测是否读档失败；C 测共享公司的串扰（名称/编成/命令）。rd_mod SPECIAL_CATEGORY 的 export_units 每次两者都加路径；RUS 失败是原生国家索引问题（A67F40 硬编码 23 国），不是 CompanyUnit。 | not_run |

---

## 12. 未解问题

1. **ParamId=11 的 1/2 是什么**：本类所有 selector 只挂 `#34407`（11=1）；公司内部 StateEngine/Orderable/Groupable/IAStrat 允许 11=1 或 2，Selection 仅 1，TargetManager/TransporterCompany 仅 2。未命中时落回 Default 还是模块消失未定；单位在 11=2 时是否还有 CompanyUnit？FPV 需要在 spawned context 清掉 CompanyUnit/TypeUnit/Selection 的 Selection 才不丢兵牌模块，这与「11=1 是 spawned」的猜测有张力（TModuleSelector 深档也未解）。→ CU-T4。
2. **UnitListCompany 的玩法语义**：Toolkit 只给字段名（合并距离、成员间距、最大/初始公司规模）；原始单位换算（是否 ×7/520）、`CompanyMergeRadius` 的精确判定、`CanBeSupplied` 的后果、`PorteurDescriptor #81168`（TGfxDescriptorPorteur `GfxPorteurCompany`）在编成/出生中的角色均未验证。飞机模板 #77119 没有 `CanBeSupplied`，原因未知。
3. **运行期 UnitList**：NDF 无成员表；D9AD40 在 FPV 路径里把单位加入 UnitList（`native_factory.h:281-284`）。普通购买/部署时由哪段引擎代码填充列表、能否预填或手动增员、成员资格是否必须经 CompanyUnit 建立，未从 NDF 验证。
4. **ToSpawn / Max / Orderable 的组合边界**：全 2,227 家 ToSpawn=1；Max=4 的 1,521 家中 24 家 Orderable 没写 CanMerge；Max=1 的 459 家里 23 个 FOB（#94086）与 19 家写 CanMerge=True。Max 是否真的决定合并上限、CanMerge 是显示还是硬限制、只改 ToSpawn 是否必然多生，需 CU-T3。
5. **Label Is* 标记的运行时消费**：IsCommandementUnit 163、IsTransporter 287、IsPlane 279、IsSupply 92、IsBuilding 23、IsAltitudeDependent 541 与单位功能集合 100% 相等（本次重算）；但只改 Label 或不改 Label 是否生效、哪个消费者读它，未测；IsCommandementUnit 是否足以获得指挥资格（06-misc E10）未知。
6. **ParamId=23 Boolean**：只出现在 2,194 个 Label selector 的 filter `#81169` 中（`ParamEquals_Boolean` 类没有 ParamValue 字段，只有 ParamId=23）；23 个 FOB 为什么不用它、23 的运行时含义是什么，未知。
7. **单位/公司 DescriptorId 的成对关系**：2,204 对地面 unit/company 末 4 字节相同（第 3 个 u32 公司=3、单位=0），23 个 FOB 对不符合；是否引擎/编辑器按此关联、clone 是否一定得换新 GUID（rd_mod 这么做），未证实。
8. **跨 archetype 换公司**：公司 UnitMovingType 与单位逐家相等（2,227/2,227）；若用直升机公司指向坦克/反之，引擎会按哪个移动类型、是否允许，需 CU-T1。
9. **删/省略公司模块**：仅知删 GroupableUnit 会崩溃（FPV）；删 ModernWarfareOrderable/Selection/TargetManager/Airplane/LinkToDistrict/TransporterCompany 是否可加载、是否只丢功能，没有受控结果。FOB 本来就 7 槽（无 TargetManager/UnitMovingType），说明不是统一硬性。
10. **公司导出/存档路径**：rd_mod `export_units` 给 Unit 与 Company 都加 `$/GFX/Everything` 路径，但没有公开的受控失败记录证明漏掉 Company 路径会怎样；CU-T7 应确认。
11. **battalion 层**：375 个类、1,996 个属性里没有 battalion/bataillon 类或字段（字符串里只有 28 个 deck 规则名如 FirstBattalionMoral，未挂实体）；Toolkit 也无 battalion 文档。若用户说的营级是更高层编制，应在 deck / 战役层另找，不是本类。
12. **少数异常值**：`Unit_HEMTT_E3` 独占 ULC `#113253`（1/4、merge 19500、spacing 4000）是否开发遗留；10 对 Label selector 共用（同名的国家变体）是否有意；23 个 FOB 共享同一标签 `#94085`（CompanyName=67148）是否只是本地化省略。都不影响本类接线，但改这些共享对象会串。

---

## 附录 A：24 个公司 `ModernWarfareOrderable` 描述符（按公司数）

> 全部 24 个描述符都在 2,227 家公司的 `ModernWarfareOrderable` 槽上（24 个 selector→Default 对、filter `#34410`）。`true flags` 按原对象列出（未列出的布尔 = 不提供）。同描述符被共享给多家公司，改前 clone。

| 描述符 | 公司数 | True 数 | True flags |
|---|---:|---:|---|
| `#81174` | 875 | 13 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanMoveAndAttack, CanSplitCompany, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| `#81342` | 349 | 13 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanMoveAndAttack, CanSplitCompany, CanSpread, CanAskForSupply, CanGoGetSupply, CanEnterDistrict, CanLoadIntoTransport |
| `#91303` | 279 | 13 | CanMove, CanStop, CanFollowFormation, CanShoot, CanMoveAndAttack, CanAirplanePatrol, CanAirplaneAttack, CanAirplaneTakeOff, CanAirplaneEvacuate, CanRefuelAirplane, CanRepairAirplane, CanRearmAirplane, CanAirplaneShoot |
| `#81459` | 183 | 15 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanUnloadFromTransport, CanMoveAndAttack, CanSplitCompany, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport, CanLoadUnit |
| `#89819` | 122 | 14 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanLand, CanGoUp, CanGoDown, CanMoveAndAttack, CanSplitCompany, CanSpread, CanAskForSupply, CanGoGetSupply |
| `#81744` | 71 | 11 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMoveAndAttack, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| `#89878` | 70 | 16 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanUnloadFromTransport, CanLand, CanGoUp, CanGoDown, CanMoveAndAttack, CanSplitCompany, CanSpread, CanAskForSupply, CanGoGetSupply, CanLoadUnit |
| `#81685` | 42 | 8 | CanMove, CanStop, CanFollowFormation, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| `#81594` | 41 | 11 | CanMove, CanStop, CanFollowFormation, CanMerge, CanSplitCompany, CanSpread, CanReverse, CanSupplyUnit, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| `#81833` | 28 | 12 | CanMove, CanStop, CanFollowFormation, CanMerge, CanUnloadFromTransport, CanSplitCompany, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport, CanLoadUnit |
| `#89833` | 26 | 11 | CanMove, CanStop, CanFollowFormation, CanMerge, CanLand, CanGoUp, CanGoDown, CanSplitCompany, CanSpread, CanAskForSupply, CanGoGetSupply |
| `#89871` | 26 | 12 | CanMove, CanStop, CanFollowFormation, CanMerge, CanLand, CanGoUp, CanGoDown, CanSplitCompany, CanSpread, CanSupplyUnit, CanAskForSupply, CanGoGetSupply |
| `#81330` | 23 | 11 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMoveAndAttack, CanSpread, CanAskForSupply, CanGoGetSupply, CanEnterDistrict, CanLoadIntoTransport |
| `#94086` | 23 | 5 | CanStop, CanMerge, CanSplitCompany, CanSupplyUnit, CanAskForSupply |
| `#89543` | 17 | 11 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanMoveAndAttack, CanSplitCompany, CanSpread, CanAskForSupply, CanGoGetSupply |
| `#81690` | 15 | 10 | CanMove, CanStop, CanFollowFormation, CanMerge, CanSplitCompany, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| `#90066` | 12 | 9 | CanMove, CanStop, CanFollowFormation, CanLand, CanGoUp, CanGoDown, CanSpread, CanAskForSupply, CanGoGetSupply |
| `#89596` | 11 | 9 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMoveAndAttack, CanSpread, CanAskForSupply, CanGoGetSupply |
| `#90751` | 4 | 12 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanLand, CanGoUp, CanGoDown, CanMoveAndAttack, CanSpread, CanAskForSupply, CanGoGetSupply |
| `#89534` | 2 | 11 | CanMove, CanStop, CanFollowFormation, CanMerge, CanUnloadFromTransport, CanSplitCompany, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadUnit |
| `#89636` | 2 | 13 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanUnloadFromTransport, CanMoveAndAttack, CanSplitCompany, CanSpread, CanAskForSupply, CanGoGetSupply, CanLoadUnit |
| `#89641` | 2 | 9 | CanMove, CanStop, CanFollowFormation, CanMerge, CanSplitCompany, CanSpread, CanSupplyUnit, CanAskForSupply, CanGoGetSupply |
| `#89716` | 2 | 12 | CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanMoveAndAttack, CanSplitCompany, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply |
| `#90950` | 2 | 13 | CanMove, CanStop, CanFollowFormation, CanMerge, CanUnloadFromTransport, CanLand, CanGoUp, CanGoDown, CanSplitCompany, CanSpread, CanAskForSupply, CanGoGetSupply, CanLoadUnit |

校验：公司数合计 875+349+279+183+122+71+70+42+41+28+26+26+23+23+17+15+12+11+4+2+2+2+2+2 = **2,227**；24 个不同描述符。`#91303`（279 家）是唯一带航空 8 开关的；`#94086`（23 家）是唯一含 `CanSupplyUnit` 且无 `CanMove` 的 FOB 组合。

## 附录 B：7 个 UnitListCompany — 完整值

| id | 公司数 | ControllerName | PorteurDescriptor | CompanyMergeRadius | ToSpawn | Max | EspaceEntreMembreCompany | CanBeSupplied |
|---|---:|---|---|---:|---:|---:|---:|---|
| `#58979` | 1520 | UnitListCompanyController | #81168 | 26000.0 | 1 | 4 | 4000.0 | True |
| `#77119` | 279 | UnitListCompanyController | #81168 | 19500.0 | 1 | 1 | 8000.0 | （缺） |
| `#74508` | 247 | UnitListCompanyController | #81168 | 19500.0 | 1 | 2 | 8000.0 | True |
| `#59731` | 142 | UnitListCompanyController | #81168 | 26000.0 | 1 | 1 | 4000.0 | True |
| `#81099` | 23 | UnitListCompanyController | #81168 | 5720.0 | 1 | 1 | （缺） | True |
| `#74909` | 15 | UnitListCompanyController | #81168 | 19500.0 | 1 | 1 | 8000.0 | True |
| `#113253` | 1 | UnitListCompanyController | #81168 | 19500.0 | 1 | 4 | 4000.0 | True |

`PorteurDescriptor` 都是 `#81168` `TGfxDescriptorPorteur`，`_ShortDatabaseName = "GfxPorteurCompany"`。合计公司数 1,520+279+247+142+23+15+1 = 2,227。`Max=4` 合计 1,520+1 = 1,521；`Max=2` 247；`Max=1` 279+142+23+15 = 459。

---

*档案作者：deep-companyunit · 2026-12-21 · 所有计数均回 `data/ndf/everything.ndfbin` 重算；实机项见 §11 全部 not_run。*
