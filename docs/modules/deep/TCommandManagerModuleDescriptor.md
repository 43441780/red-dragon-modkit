# TCommandManagerModuleDescriptor · 指挥管理器模块描述符（CommandManager 槽 / 指挥单位 HQ）（深度档案）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-commandmanager` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用为只读全量重算；运行时语义为推测/未测）
>
> 机器可读版：[TCommandManagerModuleDescriptor.json](../../../data/modules/deep/TCommandManagerModuleDescriptor.json)
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8；126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + 已有深档 + WGRD Mod Toolkit / rd_mod 文档 + EXE 只读字符串与交叉引用 + 社区指南。**本次没有启动游戏、没有改 NDF；tests 全部 not_run。**

## 0. 一句话

**全库只有 2 个实例、163 个指挥单位共用的指挥模块描述符。** 它在 `Modules["CommandManager"]` 的末端，只声明 3 个属性（`ControllerName` + 两个计时）；163 个持有者与 163 个 `Company_*` 的 `Label.IsCommandementUnit=True` 按 `Unit_X ↔ Company_X` 完全配对，`Flags` 108、`Position.MustUpdateZoneIndice` 也恰好是同一批。它**不是**“指挥数值表”：指挥点、占区、收入、光环都不在类里。

## 1. 对象图：它在哪

```text
Unit_2eme_REP #18648 (TUniteAuSolDescriptor；25 条 Modules，0 基第 19 条)
 └ Modules["CommandManager"] → TModuleSelector #21002        ControllerName = CommandManagerController
      ├ Selection = [TModuleSelectorFilter #34410]
      │    Condition → #47305 TModuleSelectorCondition_OR { A:#47302, B:#47303 }
      │       #47302 ParamEquals_Integer{ ParamId=11, ParamValue=1 }
      │       #47303 ParamEquals_Integer{ ParamId=11, ParamValue=2 }
      │    （#34410 无 Descriptor；全库 3,741 个 selector 的 Selection 共用它）
      └ Default → TCommandManagerModuleDescriptor #34548
           ControllerName     = CommandManagerController
           DeploymentDuration = 0.20000000298023224   (Float32 的 0.2)
           WithdrawalDuration = 0.20000000298023224

Unit_Fremantle #20264 (ship；0 基第 18 条)
 └ Modules["CommandManager"] → TModuleSelector #30527 → Default TCommandManagerModuleDescriptor #43430
      ControllerName = CommandManagerController     （只写这一个字段）
```

- 全库 `ControllerName=CommandManagerController` 的 `TModuleSelector` **恰好 2 个**（#21002、#30527），且各自只被单位 `Modules` 引用（152、11 条）。
- 没有单位直接指向 `TCommandManagerModuleDescriptor`；只有 `TModuleSelector.Default` 2 条入边（见 §4）。
- 两个 selector 只写 ControllerName / Selection / Default 3 个属性（无 `_ShortDatabaseName`、无 `InitStage`）；两个 descriptor 都没有 `ClassNameForDebug` / `_ShortDatabaseName`，只能按对象 id 或按类枚举定位。
- T-34 没有 `CommandManager` 槽（不是指挥单位）。

## 2. 两个实例 = 两套模板（全部字段）

| 实例 | 属性 | 值 | 入边 selector | 覆盖单位 | 类别 |
|---|---|---|---|---:|---|
| **#34548** | `ControllerName` | `CommandManagerController` | #21002 | **152** | 轻轮 35 / 履带 35 / 两栖履带 27 / 步兵 23 / 两栖轮 16 / 直升机 16 |
| | `DeploymentDuration` | 0.20000000298023224（0.2） | | | |
| | `WithdrawalDuration` | 0.20000000298023224（0.2） | | | |
| **#43430** | `ControllerName` | `CommandManagerController` | #30527 | **11** | 舰（UnitMovingType=9） |
| | `DeploymentDuration` | **未写** | | | |
| | `WithdrawalDuration` | **未写** | | | |

- 只有 3 个声明属性（prop id 659 / 660 / 661）；#34548 写满 3 个，#43430 只写 1 个；没有第 4 个属性。
- #43430 的 11 艘舰：`Unit_Fremantle`、`Unit_Hatsuyuki`、`Unit_Kongo`、`Unit_Lafayette`、`Unit_Najin`、`Unit_Oliver_Hazard_Perry`、`Unit_Sovremenny`、`Unit_Type_051_Luda`、`Unit_Type_053HT_Jianghu_III`、`Unit_Type_21_Frigate`、`Unit_Udaloy_II`。
- 两个对象都没有 `ClassNameForDebug` / `_ShortDatabaseName`：`ndf_explore find` 按名字找不到，要按 id 或用 `class-objs TCommandManagerModuleDescriptor`。
- 旧转储 `archive/shelved/bigmek_data/schema/Unit_M1_Abrams_Tuto_full.json`（L3880–3909）里 `Modules[20].value.Default` 就是 #34548，三字段一致（教程 M1 正是指挥单位）。

## 3. 声明属性（3 个，全部）

| 属性 | 类型 (prop id) | 填充 | 实测取值 | 含义 / 证据 |
|---|---|---:|---|---|
| `ControllerName` | TableString (659) | 2/2 | 2/2 = `CommandManagerController` | 控制器分派键，不是槽名（`CommandManager`）、不是类名。与两个 selector 的 ControllerName 逐字相同。EXE 有 `CommandManagerControllerName`（VA 0x19a6a64，xref 0xa84423）、`CommandManagerModuleName`（0x19ad420，xref 0xb1d50b）与运行时类 `TCommandManagerModule` 的 RTTI。 |
| `DeploymentDuration` | Float32 (660) | 1/2 | #34548 = 0.20000000298023224；#43430 **不写** | Toolkit units.md L98：Deploy / withdraw（`DeploymentDuration`, `WithdrawalDuration`）是 *Timing inputs for the selected behavior*——某条“被选中行为”的计时输入，未说明是哪条、单位、缺省。与 Withdrawal 总成对出现。**语义推测**。 |
| `WithdrawalDuration` | Float32 (661) | 1/2 | #34548 = 0.20000000298023224；#43430 **不写** | 撤回（withdrawal）计时输入，与 DeploymentDuration 成对。Toolkit 同一行；Supply 描述符里也成对（15/18=0.2）。**语义推测**。 |

- 类没有 ObjectReference 出边，也没有 Bool / List / 半径 / 点数 / 光环字段——**“指挥能力数值”不要在这里找**。
- Float32 的 0.2 在数据里读出来就是 `0.20000000298023224`；这**不是** 0.20000000298023224 秒已被证明，只是 IEEE-754 单精度的 0.2。
- 同名字段全库只在 **2 个类**出现：本类与 `TModuleModernWarfareSupplyDescriptor`（见 §4.4）。

## 4. 全库数据画像（只读重算）

### 4.1 selector / filter / 条件词表

- 2 个 selector：`#21002 {ControllerName, Selection:[#34410], Default:#34548}`；`#30527 {…, Default:#43430}`。全库仅此 2 个 ControllerName=CommandManagerController 的 selector。
- `#34410`：只写 `Condition=#47305`，**没有 Descriptor**。`#47305 = OR(#47302, #47303)`；`#47302 = ParamEquals_Integer(ParamId=11, ParamValue=1)`，`#47303 = …ParamValue=2`。
- 共享：`#34410` 被 **3,741** 个 selector 的 Selection 引用；`#47305` 只被 #34410 引用；`#47302` 共 19 次引用（含 OR/AND 条件内），`#47303` 共 2,231 次引用。**三个都不要原地改。**
- 两个 selector 都只挂 `#34410`、无带 Descriptor 的 filter；按原版“无 Descriptor 的 filter 走 Default”惯例，ParamId=11 取值 1 或 2（OR 覆盖）时都会落到 Default。ParamId=11 的 1/2 语义仍未钉死；若 Selection 在未命中时是门控（不是 fallback），本数据看不出（见 TModuleSelector 深档）。
- 只写 ControllerName / Selection / Default 3 个属性（无 `_ShortDatabaseName`、无 `InitStage`）；全库没有 `Selection=[]` 的 CommandManager selector。

### 4.2 覆盖：163 个 TUniteAuSolDescriptor（2,204 的 7.4%）

| UnitMovingType | 类别 | 单位数 | descriptor | Factory | 代表 |
|---:|---|---:|---|---:|---|
| 1 | 步兵 infantry | 23 | #34548 | 3 | `Unit_2eme_REP` |
| 3 | 轻轮 wheeled light | 35 | #34548 | 3 | `Unit_CMD_BJ212_CHI`、`Unit_M1025_Humvee` |
| 5 | 履带 tracked | 35 | #34548 | 3 | `Unit_CMD_Chieftain` |
| 6 | 直升机 helicopter | 16 | #34548 | 3 | `Unit_OH58D_Kiowa` |
| 7 | 两栖轮 amphibious wheeled | 16 | #34548 | 3 | `Unit_LAV_C2_US` |
| 8 | 两栖履带 amphibious tracked | 27 | #34548 | 3 | `Unit_BMD1K_URSS`、`Unit_M113A1_CP` |
| 9 | 舰 ship | 11 | #43430 | 12 | `Unit_Fremantle` |
| **合计** | | **163** | 152 + 11 | 3:152 / 12:11 | 23 个 MotherCountry |

- 163 个**全部**是 `TUniteAuSolDescriptor`（每个恰 1 条、163 个不同单位）；没有任何 `TUniteDescriptor`（公司/FOB）或其它类带该槽；全部值都是 selector，**无直挂**。
- 全库 2,204 个 `TUniteAuSolDescriptor` 中只有这 163 个（7.4%）；2,041 个没有。
- **槽位置不固定**：`Modules` 条目数 25 的 78 个、26 的 75 个、27 的 10 个；`CommandManager` 的 0 基索引 18（23 个）、19（69 个）、20（71 个）。**按 key 找，不要按固定下标。**
- 原版指挥单位全在 Factory 3（152，后勤/补给页）或 Factory 12（11，海军页）；覆盖 23 个 MotherCountry。原版没有“其他 Factory 的指挥单位”，但 Factory 只是军械库页签，不是能力字段。
- 11 艘舰的名单见 §2；完整 163 个名字见 §9。

### 4.3 163/163 配对：Company Label、Flags 108、Position MUZI

| 集合 | 计数 | 与 CommandManager 的关系 |
|---|---:|---|
| `TUniteAuSolDescriptor` 的 Modules 含 `CommandManager` | 163 | 定义集 |
| `Company_*` 的 Label selector→Default `TWargameLabelModuleDescriptor.IsCommandementUnit=True` | 163 | 后缀 `Unit_X ↔ Company_X` 完全相等（163/163，无缺无多） |
| `TUniteAuSolDescriptor` 的 `Flags.InitialFlagSet` 含 **108** | 163 | 集合相等（163/163） |
| `TUniteAuSolDescriptor` 的 `Position` Default `MustUpdateZoneIndice=True` | 163 | 集合相等（163/163） |

- 全库 2,227 家 `Company_*` 都有 Label；2,195 个不同 Label selector / descriptor（有共享）；`IsCommandementUnit` 全库只出现 **163 次且全为 True**（只在 `TWargameLabelModuleDescriptor` 上）。
- 这 163 家指挥公司的 Label selector 与 Label descriptor **各自唯一**（163/163 不共享）；但若克隆单位共用原公司，改 Label 会串到原单位。
- **Flags 四套**（全部含 108）：113 辆指挥车 `[24,43,10,22,41,50,53,57,108]`；23 指挥步兵 `[24,43,10,22,41,42,50,53,57,14,108]`；16 指挥直升机 `[24,43,10,22,41,50,53,57,99,100,107,108]`；11 指挥舰 `[24,43,10,22,41,50,53,57,55,110,21,108]`。全库含 108 的 `TUniteAuSolDescriptor` 集合 == CommandManager 集合（163/163）。
- **Position MUZI**：全库仅 6 个 `TPositionModuleDescriptor` 的 `MustUpdateZoneIndice=True`（#34539、#34965、#34910、#36053、#43423、#43939），经共享服务恰好这 163 个单位；其余 2,041 个 AuSol 都不设。
- 四个标记完全同现是“指挥能力套件”的强证据；但**哪个是真正的门控、哪个只是 UI/伴随数据未测**（§7、§11）。

### 4.4 同名字段：只在两个类出现

- `class_schema_all.json` 的 375 类中，`DeploymentDuration` / `WithdrawalDuration` 只被 `TCommandManagerModuleDescriptor` 与 `TModuleModernWarfareSupplyDescriptor` 声明。
- Supply 18 个实例：15 个写 0.2/0.2，3 个两个都不写（#43489、#43508、#47203）；**两字段总是成对**。
- 本类 #34548 写两字段、#43430 两个都不写。0.2 很可能是某种默认样式值，但引擎对“不写”的默认值未知。

## 5. 它做什么 / 为什么指挥要挂它

**可证的结构事实**

1. 163 个带 `CommandManager` 的单位 = 163 个公司 `Label.IsCommandementUnit=True` = 163 个含 Flags 108 = 163 个 Position MUZI=True；四个集合完全一致。指挥单位的“能力套件”在数据里是固定四件：**单位侧模块 + 公司 Label 标记 + Flags 位 + Position 占区索引标志**（外加 Factory 排布）。
2. rd_mod `DATA_MODEL.md` L230 明确把 `CommandManager` 归于“**能力通过模块是否存在**”的机制；其 modern data 的 mod 计划（TAXONOMY.md L49、PRICE_MODEL.md L83–86、README.md L34）直接说“给巡洋/驱逐/护卫舰加 `CommandManager` 模块”使它们成为指挥舰。社区侧把这种单位叫 CV。
3. EXE 有 `CommandManagerControllerName` / `CommandManagerModuleName` 的注册串、本类与运行时 `TCommandManagerModule` 的 RTTI，说明这不是纯注释字段。

**玩法上下文（社区/实机记录；不是字段级因果证明）**

- Wargame 的 CV 是占区与指挥点/增援/收入资产：SteamSolo 指南说 CV “capture zones … gain command points in conquest, and increase your income in destruction”，出生区要有 CV 才能增援；Wargame Fandom Wiki / wikiwiki.jp 摘要说需**静止**的 Command Unit 才能占区。`AIR_COMMAND.md` L32 的实机记录：指挥车占 JULIETT 后提示 Naval Corridor secured、开放 NAV 购买入口。另一个数据旁证：50 个 `TMacroActionDescriptor_Capture` 中 9 个写 `CommandUnitStayStill=True`（如 #121122），字段名直译“指挥单位保持静止”，与本模块无引用边。
- 本类**没有**半径、指挥点数、收入速率或占区速率字段。这些是引擎 / 场景规则：RTTI 中有 `TModernWarfareCommandPointGenerationHelper`，地图数据有 `TGameDesignAddOn_CommandPoints` / `TGameDesignAddOn_StartingCommandUnit`（rd_mod 的地图工具），还有 `TMacroActionDescriptor_Capture.CommandUnitStayStill`；它们与本模块没有静态 ObjectReference 边。
- Toolkit units.md L79–91 的士气公式含 `nearbyQualifyingUnits * BonusUniteCommandement`（该字段在 8 条 `TModernWarfareTestMoralRollRule` 上）；它*可能*是指挥光环的数值，但同名字段/范围不在本类，未证明与 CommandManager 的读取关系。

**因此最可信的定位**：它是“指挥单位”在**单位侧**的模块落点——引擎按 `Modules["CommandManager"]` → selector → `CommandManagerController` 描述符识别出该单位有指挥能力（并由公司 Label 提供 UI 标记与图标），而不是一个可以在这里调“指挥点/半径”的数值表。此定位的**结构证据确定，运行时因果待 CMD-T1/T2/T3**。

## 6. 怎么用 / 怎么改

### 6.1 读链与选模板

- 读链：`Unit_2eme_REP #18648` → `Modules['CommandManager']`（0 基 19）→ `TModuleSelector #21002` → `Default` `#34548`（0.2 / 0.2）。
- 舰：`Unit_Fremantle #20264` → 0 基 18 → `#30527` → `#43430`（只 `ControllerName`）。
- 陆/空（152）用 `#21002 → #34548`；舰（11）用 `#30527 → #43430`。原版没有“空时长的陆上模板”或“写 0.2 的舰模板”，不要混用。
- 常见指挥模板：`Unit_2eme_REP #18648`（步兵）、`Unit_CMD_Chieftain #18900`（履带）、`Unit_M1025_Humvee #19307`（轻轮）、`Unit_OH58D_Kiowa`（直升机，见 §9）、`Unit_Fremantle #20264`（舰）。T-34 不是。

### 6.2 给普通单位加指挥能力（推荐整单位克隆；全部未实测）

1. 最稳：整单位克隆一个**同类指挥单位**及其 `Company_*`，保留它的 selector 链、Flags、Position、Factory 与公司 Label。这直接绕开“哪个标记需要同步”的坑。
2. 若从普通单位改造（例如 T-34）：在克隆单位的 `Modules` 表增加一条 **key = `CommandManager`** 的条目，值指向**克隆的** `TModuleSelector`（克隆 #21002），其 `Default` 指向**克隆的** `TCommandManagerModuleDescriptor`（克隆 #34548；`ControllerName` 保持 `CommandManagerController`，两个时长按需写）。不要改原共享的 #21002/#30527/#34548/#43430。
3. 克隆对应公司 `Company_<X>` 与其 `Label` 链；在该公司 Label selector 的 Default `TWargameLabelModuleDescriptor` 上写 `IsCommandementUnit = True`。原版 163 家指挥公司的 Label selector/descriptor 都各自唯一；`IsCommandementUnit` 在**公司** Label，不在单位 Modules。
4. 按原版 163/163 同现补齐：`Flags.InitialFlagSet` 加 **108**（克隆 `Flags` 模块；全库只有这 163 个单位有 108）；`Position` 的 Default 设 `MustUpdateZoneIndice=True`（克隆 Position；全库仅 6 个共享 Position 服务这 163 单位）。原版指挥单位在 Factory 3（152，后勤页）或 Factory 12（11，海军页）。
5. 校验：槽 key 是 `CommandManager`；selector.ControllerName 与 descriptor.ControllerName 都是 `CommandManagerController`；公司 Label.IsCommandementUnit=True；Flags 含 108；Position MUZI=True；无未克隆的共享引用。
6. 若用 `/unit` 当前 `add_unit_module`（`core/assemble_model.py:275-297`）：它会 clone 模板并追加 `{controller, default:{$ref}, selection:[]}` 的扁平 link。原版这条 selector 是 `Selection=[#34410]`。要 1:1 还原，需要把 selection 指向 #34410（复制则连 #34410 一起 clone）或在导出层重建 `TModuleSelector`；留空是否仍走 Default 未测。这是当前编辑器的已知缺口。

### 6.3 只调时长

- 克隆 selector（如 #21002）及其 Default（#34548），改 `DeploymentDuration` / `WithdrawalDuration`（Float32，原值 0.2）。直接改共享 #34548 会同时影响 152 个单位；改写 #43430 会影响 11 艘舰。
- 想测试“是不是秒”：0.2→2.0（CMD-T4/T5），在部署/撤回相关行为上计时。**未测前不要把 0.2 当秒、不要把不写当 0。**
- 想测“缺失默认”：克隆 #43430 加 0.2/0.2；克隆 #34548 删两字段（CMD-T6）。

### 6.4 移除 / 变体

- 删单位 `Modules` 的 `CommandManager` 条目、和/或去掉公司 Label.IsCommandementUnit、Flags 108、Position MUZI；各半改的后果均未测（CMD-T1/T2/T8）。不要原样改共享对象。
- 只改 `ControllerName`、`Flags`、`Label` 单独会怎样尚未知；见 §11。

## 7. 实验规格（全部 not_run，待 lead 统一测试通道）

| ID | 优先级 | 规格（详见 JSON tests） |
|---|---|---|
| `CMD-T1-remove-commandmanager-keep-label` | P0 | 克隆 `Unit_2eme_REP`+公司；只删 `CommandManager` 槽，保留 Label IsCommandementUnit=True、Flags 108、MUZI；看 ★/HQ、占区、指挥点/增援、收入。 |
| `CMD-T2-toggle-label-only` | P0 | 克隆公司 Label descriptor 把 IsCommandementUnit 改 False（保留 CommandManager/108/MUZI）；另在 T-34 克隆 Label 设 True（无模块）；看 ★/占区/指挥点。 |
| `CMD-T3-add-full-command-suite-to-t34` | P0 | T-34 克隆 4 组递进：只模块 → +Label True → +Flags 108 → +MUZI True（可选 Factory=3）；定位最低充分集合。 |
| `CMD-T4-deployment-duration` | P1 | clone #21002/#34548，DeploymentDuration 0.2→2.0；在部署/落地/下运输/进白区/增援计时等处找 2 秒差。 |
| `CMD-T5-withdrawal-duration` | P1 | 只改 WithdrawalDuration 0.2→2.0；找撤回/离开白区/上运输相关的延迟差。 |
| `CMD-T6-missing-vs-explicit-duration` | P1 | 舰模板 #43430 补 0.2/0.2；陆模板 #34548 删两字段；对比默认是否 0.2。 |
| `CMD-T7-controller-name-mismatch` | P2 | clone 链改一处/两处 ControllerName 名字；看加载失败/静默无效果/是否仍可命令。 |
| `CMD-T8-flags108-muzi-ablation` | P2 | 保留模块与 Label，分别删 Flags 108 / 设 MUZI=False；另测只给 T-34 加 108；看占区/占区索引/★。 |

## 8. 坑（详见 JSON pitfalls）

1. **共享**：`#34548`+`#21002` 服务 152 个单位；`#43430`+`#30527` 服务 11 艘舰；`#34410` 被 3,741 个 selector 共用。先 clone selector+descriptor，不要原地改。
2. **这里没有指挥数值**：没有半径/点数/收入/光环字段。不要在本类找“指挥能力值”；这些是引擎/场景或其它类。
3. **不是只挂模块就完**：原版 163/163 同时有公司 Label IsCommandementUnit、Flags 108、Position MUZI。哪个是门控未测；补齐更接近原版。
4. **两种模板别混**：`#34548` 有 0.2/0.2（152 个陆/空），`#43430` 不写（11 舰）。0.2 的 Float32 实际是 0.20000000298023224；缺失 ≠ 0，默认未知。
5. **槽 key 不是 ControllerName，槽位置也不固定**：key=`CommandManager`，值=TModuleSelector；0 基索引 18–20 都有。`Modules` 是条目的 key→value 表（当前解析为 List<Map>）。
6. **`IsCommandementUnit` 在公司 Label 上**：不是单位的 Modules 槽，单位没有 Label 槽。克隆单位别忘克隆/改公司 Label。
7. **163 个指挥公司 Label 都各自唯一**（不共享）；共用原公司会串 Label。
8. **Flags 108 / MUZI 与 CommandManager 完全同现**，但只是数据等价；只改一边可能半成品（另见 TFlags 深档 T7、TPosition 深档 TP-T5）。
9. **两个 descriptor 没有调试名**：`ndf_explore find` 找不到；按 id/`class-objs`。id 仅 Build 131544 有效。
10. **`add_unit_module` 写 selection=[]**：与原版 `[#34410]` 不同；见 §6.2 第 6 条。
11. **不要混淆**：`TCompanyUnitModuleDescriptor`（CompanyUnit 槽）、`TCommandementZoneManagerDescriptor`、`TMacroActionDescriptor_Capture`、`TModuleModernWarfareSupplyDescriptor` 的无引用关系字段。
12. **社区“加 CommandManager 就够了”** 未写是否同步 Label/Flags/MUZI；不能视为单独加模块已足够。
13. 数据基准仅 Build 131544（SHA-256 6B82…C2C8）；换版本要重算。

## 9. 附：163 个覆盖单位完整名单（按 UnitMovingType 分组）

### 9.1 步兵（UnitMovingType=1，23 个，#34548）

`Unit_2eme_REP`、`Unit_ANZ_CMD_Squad`、`Unit_CAN_CMD_squad`、`Unit_CHI_CMD_squad`、`Unit_CMD_Squad_SA`、`Unit_CZ_CMD_squad`、`Unit_DK_CMD_squad`、`Unit_Hapak`、`Unit_ITA_CMD_squad`、`Unit_JAP_CMD_squad`、`Unit_Komandno_odeljenje`、`Unit_Komentojoukkue`、`Unit_NK_CMD_squad`、`Unit_NOR_CMD_squad`、`Unit_POL_CMD_squad`、`Unit_RDA_CMD_squad`、`Unit_RFA_CMD_squad`、`Unit_ROK_CMD_squad`、`Unit_SWE_CMD_squad`、`Unit_Staf_Eenheid_NL`、`Unit_UK_CMD_squad`、`Unit_URSS_CMD_squad`、`Unit_US_CMD_squad`

### 9.2 轻轮（UnitMovingType=3，35 个，#34548）

`Unit_AR76_CMD_ITA`、`Unit_BRDM2U_Tuto`、`Unit_BTR40_Pikud`、`Unit_Buffel_CMD_SA`、`Unit_CAN_Iltis_CP`、`Unit_CMD_BJ212_CHI`、`Unit_CMD_KM_111_ROK`、`Unit_CMD_Type_82_CCV_JAP`、`Unit_CMD_UAZ_469_NK`、`Unit_Casspir_Command_SA`、`Unit_Fuhrungs_UAZ`、`Unit_GAZ_69_KOPA`、`Unit_Iltis_Fukow`、`Unit_JAP_BDX10_HQ`、`Unit_Kyu_JAP`、`Unit_Land_Rover_S3`、`Unit_Land_Rover_S3_UK`、`Unit_M1025_Humvee`、`Unit_M151A1_CP`、`Unit_M325_Pikud`、`Unit_M38A1CND3`、`Unit_MRC108`、`Unit_P4_PC_FR`、`Unit_Ratel_CMD_SA`、`Unit_Rover_CP_ANZ`、`Unit_Rover_CP_SA`、`Unit_Rover_Cmd_NL`、`Unit_Saxon_CP_UK`、`Unit_Stabstgb_1313`、`Unit_UAZ_469B`、`Unit_XA_186NO_KPV`、`Unit_YP408_PWCO_NL`、`Unit_Zastava_MKSk`、`Unit_cz_UAZ_469B`、`Unit_pol_UAZ_469B`

### 9.3 履带（UnitMovingType=5，35 个，#34548）

`Unit_Achzarit_Pikud`、`Unit_CMD_AMX30B`、`Unit_CMD_Centurion_5_2`、`Unit_CMD_Chieftain`、`Unit_CMD_Chonma_ho_NK`、`Unit_CMD_Leo_C1`、`Unit_CMD_Leopard_2`、`Unit_CMD_M48A3_ROK`、`Unit_CMD_M48A5_NOR`、`Unit_CMD_M60A1`、`Unit_CMD_T55`、`Unit_CMD_T72`、`Unit_CMD_T72_RDA`、`Unit_CMD_T80UK`、`Unit_CMD_Type_69_IIB_CHI`、`Unit_CMD_Type_74_JAP`、`Unit_CMD_cz_T55`、`Unit_FV105_Sultan`、`Unit_FV511_Warrior_CP_UK`、`Unit_LEOPARD_1A2_CMD_ITA`、`Unit_Leopard1_Cmd_NL`、`Unit_Leopard_1_A3`、`Unit_Leopard_AS1_1982_ANZ`、`Unit_M1_Abrams_Tuto`、`Unit_M84AK`、`Unit_Merkava_I_Pikud`、`Unit_Olifant_Mk1_CMD_SA`、`Unit_Stripbv_90`、`Unit_T55AK`、`Unit_T55_KOPA`、`Unit_T72M1D`、`Unit_T72M1K_CZ`、`Unit_T72_KOPA`、`Unit_Type_74`、`Unit_VBK_M60PK`

### 9.4 直升机（UnitMovingType=6，16 个，#34548）

`Unit_Alouette_III_CMD_SA`、`Unit_CMD_Lynx_AH1`、`Unit_HK41_Komandni`、`Unit_MI2D_NK`、`Unit_MI2D_Przetacznik`、`Unit_MI_4AVPK`、`Unit_MI_4_CZ_HQ`、`Unit_MI_4_HQ_CHI`、`Unit_MI_4_KOPA`、`Unit_OH58D_Kiowa`、`Unit_SA_330B_Puma`、`Unit_Sayfan_Pikud`、`Unit_UH14_Cmd_NL`、`Unit_UH1A`、`Unit_UH1A_ROK`、`Unit_UH_1H_CMD_ITA`

### 9.5 两栖轮（UnitMovingType=7，16 个，#34548）

`Unit_ASLAV_C`、`Unit_AVGP_Grizzly_HQ`、`Unit_BRDM2U`、`Unit_BTR70_obr_1982`、`Unit_BY5020TSL_CHI`、`Unit_FIAT_6614_CMD_ITA`、`Unit_Fuchs_Fufu_RFA`、`Unit_KOT_BRDM2U`、`Unit_LAV_C2_US`、`Unit_RFA_Fufu`、`Unit_SKOT1`、`Unit_SPW_60`、`Unit_VAB_PC`、`Unit_VSOT64A`、`Unit_XA180_KOPA`、`Unit_cz_SKOT1`

### 9.6 两栖履带（UnitMovingType=8，27 个，#34548）

`Unit_BMD1K_URSS`、`Unit_BMD2K_URSS`、`Unit_BMP1K_KOPA`、`Unit_BMP1_Sp2`、`Unit_BTR_50YVI`、`Unit_BVP1K`、`Unit_CMD_APC_NK`、`Unit_CMD_K277_ROK`、`Unit_CMD_KM113A1_CP_ROK`、`Unit_CMD_Strv_103B`、`Unit_CMD_Type_73_JAP`、`Unit_LVTC_7_ITA`、`Unit_M113A1_CP`、`Unit_M114A1`、`Unit_M577`、`Unit_M577A1_ANZ`、`Unit_M577A2_ITA`、`Unit_M577G`、`Unit_M577_kmdpvgn`、`Unit_Mugaf`、`Unit_SPW_50PU`、`Unit_SPZ_BMP2K`、`Unit_Stripbv_3021`、`Unit_TOPAS_R2M`、`Unit_WZ701_CHI`、`Unit_YPR765_PRCOC_NL`、`Unit_can_M577`

### 9.7 舰（UnitMovingType=9，11 个，#43430）

`Unit_Fremantle`、`Unit_Hatsuyuki`、`Unit_Kongo`、`Unit_Lafayette`、`Unit_Najin`、`Unit_Oliver_Hazard_Perry`、`Unit_Sovremenny`、`Unit_Type_051_Luda`、`Unit_Type_053HT_Jianghu_III`、`Unit_Type_21_Frigate`、`Unit_Udaloy_II`


## 10. 证据与来源（要点；完整列表见 JSON evidence / sources）

- 全库重算：2 实例；声明 3 属性；2 条 selector→descriptor 入边；163 条 `Modules["CommandManager"]`；152/11 分流；163/163 配对；Flags 108、Position MUZI 集合相等；同名字段仅 2 个类（Supply 15/18=0.2）。脚本在 `%TEMP%` 只读运行，未写 NDF。
- 旧浅档 `docs/modules/06-misc.md` L118–135 的 2 实例 / 0.2 / 152+11 / 163 配对全部复现；本轮新增：实例无调试名、四套 Flags、6 个 MUZI Position、Label 唯一性、Supply 同名字段、EXE 字符串/xref/RTTI、社区 CV 玩法证据。
- 文档：`docs/UNIT_AUTHORING_GUIDE.md` §3.2；`docs/NDF_DATA_GRAMMAR.md` §4.2–4.3；`docs/UNIT_SCHEMA.md` L473；深档 `TModuleSelector.md`、`TCompanyUnitModuleDescriptor.md`、`TFlagsModuleDescriptor.md`、`TPositionModuleDescriptor.md`。
- 社区/归档：WGRD Mod Toolkit `parameters/units.md` L93–101（Command unit / Deploy-withdraw timing inputs）、L79–91（BonusUniteCommandement）；rd_mod `development/docs/DATA_MODEL.md` L107/L230、`modern data/TAXONOMY.md` L39–49、`PRICE_MODEL.md` L83–86、`README.md` L34、`development/docs/AIR_COMMAND.md` L32。
- 外部（玩法旁证，未作为字段证据）：SteamSolo 指南 [An Updated Guide to Unspec Deckbuilding](https://steamsolo.com/guide/2024-meta-and-beyond-an-updated-guide-to-unspec-deckbuilding-wargame-red-dragon/)；[Wargame Wiki Zones](https://wargame.fandom.com/wiki/Zones)（搜索摘要，fetch 超时）；[wikiwiki.jp ユニット解説](https://wikiwiki.jp/wargame-rd/%E3%83%A6%E3%83%8B%E3%83%83%E3%83%88%E8%A7%A3%E8%AA%AC)（搜索摘要，403）。
- EXE 只读：`WarGame3.exe`（SHA-256 FE70E785…2ECDE）含 `CommandManagerControllerName` / `CommandManagerModuleName` / `TCommandManagerModuleDescriptor` / 两属性名 / `IsCommandementUnit` 字符串与 RTTI；xref 仅到属性名登记，未定位读取字段的消费者（详见 JSON exe_evidence）。

## 11. 不确定项（详见 JSON open_questions）

1. `DeploymentDuration` / `WithdrawalDuration`：是哪条“selected behavior”、单位是否秒、0.2 是否 0.2s、缺省多少、为什么 11 舰不写而 152 个陆/空写 0.2？同名字段在 Supply 类中成对出现（15/18=0.2）是否复用同一逻辑？
2. 指挥资格的必要/充分条件：CommandManager 模块 / Label.IsCommandementUnit / Flags 108 / Position MUZI 四个同现标记，哪个是真正的门控？只加模块够不够？UI ★ 读哪一个？
3. 指挥点、收入、占区速率、光环范围不在本类；它们具体在何处、与本模块有无直接读取关系（`TModernWarfareCommandPointGenerationHelper`、`TGameDesignAddOn_*`、`CommandUnitStayStill`、`BonusUniteCommandement`）？
4. `TModernWarfareTestMoralRollRule.BonusUniteCommandement` 是否就是指挥光环数值？
5. ParamId=11 的 1/2 语义；OR 覆盖下是否始终激活；若 Selection 是门控会怎样？
6. ControllerName 配错/改名后的行为；没有原版非 `CommandManagerController` 样本。
7. 两个实例没有调试名，编辑器/导出链是否依赖对象名；id 的版本稳定性。
8. RTTI 只有 `TCommandManagerModule` 名字，无方法/消费者证据；需要动态调试或 CMD-T1..T8 实测才能钉死运行时。

---

## 审计补录 · 数据依据（2026-12-22）

- 数据依据（本地从正版游戏提取的 data/ndf/everything.ndfbin，SHA-256 6b829a65…9dc2c8；2026-12-22 来源审计补录）：数据基准：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8；core/ndf.py 重载：126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 翻译。只读扫描在 %TEMP% 脚本完成，未写回 NDF。
