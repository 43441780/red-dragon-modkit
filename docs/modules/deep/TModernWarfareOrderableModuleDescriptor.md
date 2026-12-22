# TModernWarfareOrderableModuleDescriptor · 现代战争可命令模块描述符（公司命令 / 订单许可）（深度档案）

> 数据：`data/ndf/everything.ndfbin`（375 类 / 1,996 属性 / 126,019 对象 / 385,763 条对象引用），2026-12-21 只读重算；标本 `Company_T34_85M #53657` → `ModernWarfareOrderable`。
> 状态：`needs_test`；置信度：**确定** = 结构 / 计数 / 引用 / 集合等式 / 字段名（全库重算 + EXE 字符串 + rd_mod 旁证）；**推测 / 待测** = 每个 Bool 与具体 UI 按钮的一一对应、缺省 = False 的默认值、不匹配组合的运行时行为（§9、§10 全部 not_run）。
> 配套 JSON：`data/modules/deep/TModernWarfareOrderableModuleDescriptor.json`（另有 `coverage` / `selector_wiring` / `instances` / `set_equalities` / `field_stats` / `t34_snapshot` / `exe_evidence` 结构化块）。
> 复核入口：`python core\ndf_explore.py object Company_T34_85M --depth 2`、`python core\ndf_explore.py object Unit_T34_85M --depth 3`、`python core\nest_graph.py Unit_T34_85M --selectors --depth 2`。

## 0. 一句话结论

**公司级的「命令许可表」**：全库 **24** 个 `TModernWarfareOrderableModuleDescriptor`，全部且仅仅被 **2,227 家 `Company_*`**（`TUniteDescriptor`）经 `Modules['ModernWarfareOrderable'] → TModuleSelector → Default` 各引用 1 次；`TUniteAuSolDescriptor` **0 个**持有它（T-34 的 25 条单位模块里没有）。类只声明 `ControllerName` + **28 个 Bool**，没有 ObjectReference、没有数值。28 个 Bool 是 28 个命令/订单许可；**原版 274 个写出的 Bool 值全是 True（0 个显式 False）**，缺省 = 不提供（推测）。每一组 True 都精确等于一类单位能力集合，**不是任意组合**。T-34 公司 `#53657` → selector `#58983` → 描述符 `#81174`（13 个 True），`#81174` 被 **875** 家公司共用。

**最重要的 8 条：**

1. **只在公司上**：2,227/2,227 家 `Company_*` 每家恰 1 条；2,204 个 `TUniteAuSolDescriptor` 中 0 个持有，其他类也没有。T-34 单位 `#19914` 的 25 条 `Modules` 没有它；它挂在 `Company_T34_85M #53657` 的第 5 个槽（0 基第 4）。
2. **24 个描述符全部共享**：覆盖公司数 875, 349, 279, 183, 122, 71, 70, 42, 41, 28, 26, 26, 23, 23, 17, 15, 12, 11, 4, 2, 2, 2, 2, 2 = **2,227**；最少 2 家，没有 1 家独享的实例。改前必须 clone selector + Default。
3. **24 个 selector 一对一**：全部 `ControllerName=ModernWarfareOrderableController`、`Selection=[#34410]`（`OR(P11=1, P11=2)`，无 Descriptor 覆盖）、`Default` 指向 24 个不同描述符。`#34410` 全库被 3,741 个 selector 共用，只读。
4. **T-34 全链**：`Unit_T34_85M #19914 → Modules['CompanyUnit']（0基8）→ TModuleSelector #28610 → TCompanyUnitModuleDescriptor #41577 → CompanyDescriptor #53657 Company_T34_85M → Modules['ModernWarfareOrderable']（0基4）→ TModuleSelector #58983 → Default #81174`。`#81174` 13 个 True、15 个 Bool 未写。
5. **28 个 Bool 与已深档集合 100% 逐项相等**：`CanSupplyUnit` = Supply = Capturable = `Label.IsSupply` = **92**；`CanLoadUnit` = `CanUnloadFromTransport` = Transporter = `Label.IsTransporter` = TransporterCompany = **287**；`CanLoadIntoTransport` = Transportable = **1,627**；`CanEnterDistrict` = GroupeCombat = LinkToDistrict = 步兵 **372**；`CanLand/CanGoUp/CanGoDown` = HeliApparence = 直升机 **262**；8 个 `CanAirplane*` = AttacheAeroport = `Label.IsPlane` = Airplane 公司槽 = 固定翼 **279**；`CanShoot` = `CanMoveAndAttack` = WeaponManager = **2,008**；`CanReverse` = 陆上载具 **1,259**；`CanMerge` = `CanSplitCompany` = 2,227 − 指挥 163 − 固定翼 279 = **1,785**。
6. **命令许可 ≠ 能力**：这些布尔只决定「公司/单位可不可以接这条命令」；武器、运输、补给、移动、外观、状态机都在别的模块/槽。rd_mod 的 FPV 在克隆公司上把若干 Bool 写成 False 后，**游戏实测**编组/合并/拆分/跟随/散开/升降/降落命令被禁用，同时保留内部 `GroupableUnit`（删了会 BE4C2A 空指针崩溃）。
7. **组型不是随机的**：875 的常规地面载具、349 步兵、279 固定翼、183 武装运输、122 武装直升机、71 武装指挥车、70 武装运输直升机、42 无武装指挥车、41 地面补给、28 无武装运输车、26 运输直升机、26 补给直升机、23 指挥步兵、23 FOB、17 舰、15 轻轮、12 无武装指挥直升机、11 指挥舰、4 武装指挥直升机、2 驳船、2 登陆舰、2 补给舰、2 ProtoBatal、2 运输直升机（详见 §5）。
8. **T-34 的 13 个 True**：CanStop, CanMove, CanFollowFormation, CanAttack, CanShoot, CanMoveAndAttack, CanReverse, CanMerge, CanSplitCompany, CanSpread, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport。没有 CanLand / CanGoUp / CanGoDown / CanLoadUnit / CanUnloadFromTransport / CanSupplyUnit / CanEnterDistrict / 8 个 CanAirplane*（共 15 个未写）。

---

## 1. 它做什么、挂在哪

```text
TUniteAuSolDescriptor（2,204 个单位）
  Modules["CompanyUnit"]                          ← T-34 0 基第 8 项（25 条中的第 9 条）
      └─ TModuleSelector #28610
            ControllerName = "CompanyUnitController"
            Selection[0]   = #34407（P11=1）
            Default        = TCompanyUnitModuleDescriptor #41577
                                 CompanyDescriptor ──> TUniteDescriptor #53657 "Company_T34_85M"
                                                           Modules（8 槽）:
                                                             [0] UnitListCompany         #58979（直挂）
                                                             [1] Label                   #70656 → #87907
                                                             [2] TargetManager           #58981 → #81172
                                                             [3] StateEngine             #58982 → #81173
                                                             [4] ModernWarfareOrderable  #58983 → #81174  ← 本类
                                                             [5] GroupableUnit           #58984 → #81175
                                                             [6] IAStratModule           #21184 → #34723
                                                             [7] Selection               #20882 → #34432

Company_T34_85M #53657.Modules["ModernWarfareOrderable"]
  = TModuleSelector #58983
       ControllerName = "ModernWarfareOrderableController"
       Selection[0]   = #34410  →  #47305 OR(#47302: ParamId 11 == 1, #47303: ParamId 11 == 2)
       Default        = TModernWarfareOrderableModuleDescriptor #81174
                          ControllerName = "ModernWarfareOrderableController"
                          CanStop / CanMove / CanFollowFormation / CanAttack / CanShoot /
                          CanMoveAndAttack / CanReverse / CanMerge / CanSplitCompany /
                          CanSpread / CanAskForSupply / CanGoGetSupply / CanLoadIntoTransport = True
                          （其余 15 个 Bool 未写 = 不提供，推测）
```

**它只做一件事**：把「公司能够接哪些命令/订单」编码为 28 个布尔。它不保存按钮布局、快捷键、订单参数、状态机、目标或 AI；也不修改任何武器/移动/装甲/补给数值。`WarGame3.exe` 的 `TModernWarfareOrderableModule` / `TModernWarfareUnitLogicOrderableModuleData` / `TModernWarfareOrderStateCustomData` RTTI 表明运行时另有订单模块/订单状态，但本类的 NDF 侧只有这 29 个内联属性。

### 1.1 运行时与引擎证据（已核对）

- **EXE 字段名块**：`0x15c4808` 是字符串 `TModernWarfareOrderableModuleDescriptor`；紧接着 `0x15c4830–0x15c49e7` 是 28 个 Bool 字段名。逐一扫描 `WarGame3.exe`（30,103,040 B，只读，未启动）确认 28 个名字全部存在（`CanMove` 与 BattleGroup 的 `CanMove` 同拼写串 `0x15bf0ac` 复用）。`0x15a5b60` 有 `ModernWarfareOrderableControllerName`。
- **EXE 订单名表**：`0x15b044c–0x15b05bf` 共 46 个订单名，与字段同名的有 `Move, Stop, Attack, Shoot, FollowFormation, Merge, UnloadFromTransport, Land, GoUp, GoDown, MoveAndAttack, SplitCompany, Spread, Reverse, SupplyUnit, AskForSupply, GoGetSupply, EnterDistrict, AirplanePatrol, AirplaneAttack, LoadIntoTransport, LoadUnit, AirplaneTakeOff, AirplaneEvacuate, AirplaneShoot` 等；另有 `DoNothing, StandBy, Attack2, Regroup, GenericLoadUnit` 等在本类没有对应 Bool。`0x15b2c04–0x15b2d54` 还有 `CompanyRefuelAirplane / GroupRefuelAirplane / CompanyRepairAirplane / GroupRepairAirplane / CompanyRearmAirplane / GroupRearmAirplane / CompanyAirplaneShoot* / GroupAirplaneShoot*` 等状态名；`CanRefuelAirplane / CanRepairAirplane / CanRearmAirplane` 三个字段名不在 0x15b044c 的 StateEngine 订单名表里（详见开放问题）。
- **没有这些字段**：`CanRequisition`、`CanDisembark` 在 NDF 属性、NDF 字符串、EXE 中都是 0 次；`CanAttack2 / CanRegroup / CanStandBy` 在 EXE 中也 0 次。不要按其它游戏/旧工具的命名往本类加字段。
- **社区实际改模**：`rd_mod` 的 `DATA_MODEL.md:92,231` 把本类记作「29 个订单布尔开关」、命令按钮决定；`FPV.md:9,67` / `fpv.md:67` 记录「编组、合并、拆分、跟随队形、散开命令已禁用」「禁编组/升降/降落实测」并强调**保留内部 GroupableUnit**。`fpv/build_data.py:190–198` 对克隆 selector 写入 `CanLand=False, CanGoUp=False, CanGoDown=False, CanMerge=False, CanSplitCompany=False, CanFollowFormation=False, CanSpread=False, CanAskForSupply=False, CanGoGetSupply=False, CanLoadIntoTransport=False`；`fpv/verify_data.py:65–68` 逐项断言这些值为 False 而 `CanMove/CanAttack/CanMoveAndAttack` 仍 True。`engineer/build_data.py:25–31` 与 `engineer/verify_data.py:32–33` 同样把 `CanShoot/CanAttack/CanMoveAndAttack` 写 False。
- **证据边界**：上述只证明「服务这些布尔被引擎消费、False 可用、部分按钮被禁」；**逐位映射到哪一个按钮/快捷键、缺省与 False 是否等价、给不匹配原型加位会怎样**，没有本档案的受控测试（见 §9）。

### 1.2 它不是什么

- 不是单位模块：`TUniteAuSolDescriptor` 0/2,204 持有；T-34 的 25 条单位 `Modules` 没有 `ModernWarfareOrderable`。不要「给 T-34 加这个模块」。
- 不是 `TModuleSelector`/filter：selector 是包装（`#58983`），filter 是 `#34410`；本类只是 `Default` 指向的描述符。
- 不是状态机：`TStateEngineModuleDescriptor` 的 `StateEngine`（公司 #58982→#81173 与单位各一份）与它分工不同；本类没有 `InitialStateId`、`StateEngineUpdateMode`。
- 不是命令参数/数值：没有射程、冷却、补给量、按钮图标、AI 权重；不是 `GroundableUnit`、不是补给 `TModuleModernWarfareSupplyDescriptor`、不是 `TCommandManagerModuleDescriptor`。
- 不是一个可独立按单位改的「单位设置」：它在公司上（`TUniteDescriptor`），与 `UnitListCompany`、`Label` 等公司模块同级。

---

## 2. 全库普查

对 `data/ndf/everything.ndfbin`（2026-12-21，126,019 对象 / 375 类 / 1,996 属性 / 385,763 条对象引用）的只读全量重算：

| 项目 | 数值 |
|---|---:|
| 本类对象 | **24**（class_id 196） |
| 声明属性 | **29**（ControllerName + 28 Bool） |
| 实际写出的 Bool 值 | **274**（全部 True；显式 False **0**） |
| 本类入边 | **24**（全部是 TModuleSelector.Default；每实例恰好 1 条入边） |
| 本类出边（ObjectReference） | **0** |
| 指向本类的 selector | **24**（24 个不同 selector，1:1） |
| 持有 selector 的公司 | **2,227**（全部 `TUniteDescriptor` 的 `Company_*`；每家恰好 1 条） |
| 公司→selector 边 | **2,227**（24 个 selector 各 2–875 家） |
| 持有本类的 TUniteAuSolDescriptor | **0** |
| 本类被别的类引用（filter.Descriptor 等） | **0** |
| 2,227 家公司中挂本类的 | **2,227 / 2,227** |
| 每公司本类条目数 | 恰好 1（无 0，无 2） |

### 2.1 selector 接线（24 条）

- 24 个 selector 都只有 `ControllerName / Selection / Default` 3 个属性；24/24 `ControllerName=ModernWarfareOrderableController`，与各自 Default 描述符的 `ControllerName` 24/24 逐字相等。
- `Selection` 长度 24/24 = 1，唯一元素都是共享 filter `#34410`。`#34410` 的 `Condition` → `#47305 TModuleSelectorCondition_OR`；A=`#47302 ParamEquals_Integer{ParamId:11, ParamValue:1}`，B=`#47303 {ParamId:11, ParamValue:2}`；**没有 `Descriptor` 覆盖**。全库 `Selection == [#34410]` 的 selector 共 **3,741** 个（本类 24 个只是其中一部分）。
- 24 个 selector 与 24 个描述符一一配对；每 selector 的公司入边 = 对应描述符的公司覆盖数。`Default=...` 是所有本类实例的唯一入边来源，故不存在「孤儿描述符」或第二个消费者。
- 24 个 `TModuleSelector` 的 id：`58983, 59221, 77123, 59378, 74510, 59824, 74599, 59733, 59614, 59982, 74527, 74589, 59209, 81101, 73852, 59741, 74911, 73938, 76126, 73836, 74035, 74048, 74241, 76498`（与 §5 表对应）。

### 2.2 共享分布

| 公司数 | 描述符个数 | 描述符 |
|---:|---:|---|
| 875 | 1 | `#81174` |
| 349 | 1 | `#81342` |
| 279 | 1 | `#91303` |
| 183 | 1 | `#81459` |
| 122 | 1 | `#89819` |
| 71 | 1 | `#81744` |
| 70 | 1 | `#89878` |
| 42 | 1 | `#81685` |
| 41 | 1 | `#81594` |
| 28 | 1 | `#81833` |
| 26 | 2 | `#89833`、`#89871` |
| 23 | 2 | `#81330`、`#94086` |
| 17 | 1 | `#89543` |
| 15 | 1 | `#81690` |
| 12 | 1 | `#90066` |
| 11 | 1 | `#89596` |
| 4 | 1 | `#90751` |
| 2 | 5 | `#89534`、`#89636`、`#89641`、`#89716`、`#90950` |
| **合计** | **24** | 公司数合计 **2,227** |

**没有任何一个描述符是 1 家独享**；最小也是 2 家（5 组）。T-34 所在 `#81174` 与 selector `#58983` 各被 875 家共用；`#81342` 349 家、`#91303` 279 家、`#81459` 183 家、`#89819` 122 家。改任何共享对象都会串到对应全部公司。

---

## 3. 全部声明属性（29）

### 3.1 `ControllerName`（TableString）

24/24 固定为 **`ModernWarfareOrderableController`**（唯一值），与 24 个 selector 的 `ControllerName` 逐链相等。它是模块控制器分派键，不是槽名（槽名 `ModernWarfareOrderable`）、不是类名。EXE 有 `ModernWarfareOrderableControllerName`（0x15a5b60）；RTTI 有 `TModernWarfareOrderableModuleDescriptor` / `TModernWarfareOrderableModule`。**保持原值**；克隆时 selector 与描述符两处都要是同一字符串。

### 3.2 28 个 Bool 总表

> 「写入」= 24 个描述符中写出该属性的个数；「True 公司」= 该属性为 True 的描述符所覆盖的公司数；Bool 一律只写 True，未写 = 不提供（推测 False）。「= 集合」列来自全量公司集合比较（§4），是逐集合相等，不只是巧合同数。

| Bool | 写入/24 | True 公司 | = 已深档集合 / 含义 |
|---|---:|---:|---|
| `CanStop` | 24 | 2,227 | 全部公司（唯一 24/24；FOB 也有）。订单 `Stop` |
| `CanMove` | 23 | 2,204 | 全部非 FOB（2,227−23；仅 `#94086` 缺）= `CanFollowFormation`。订单 `Move` |
| `CanFollowFormation` | 23 | 2,204 | 与 `CanMove` 同集。订单 `FollowFormation` |
| `CanReverse` | 9 | 1,259 | UnitMovingType∈{2,3,5,7,8} 陆上载具（= 陆上 CriticModule 组 436+774+49）。订单 `Reverse` |
| `CanSpread` | 22 | 1,925 | 非固定翼且非 FOB（2,227−279−23）= `CanGoGetSupply`。订单 `Spread` |
| `CanMerge` | 17 | 1,785 | 全部公司 − CommandManager 163 − 固定翼 279 = `CanSplitCompany`。订单 `Merge` |
| `CanSplitCompany` | 17 | 1,785 | 同 `CanMerge`。订单 `SplitCompany` |
| `CanAttack` | 12 | 1,729 | 有 WeaponManager 2,008 中排除 279 固定翼。订单 `Attack` |
| `CanShoot` | 13 | 2,008 | 有 WeaponManager 2,008 = `CanMoveAndAttack`。订单 `Shoot` |
| `CanMoveAndAttack` | 13 | 2,008 | 同 `CanShoot`。订单 `MoveAndAttack` |
| `CanSupplyUnit` | 4 | 92 | Supply = Capturable = `Label.IsSupply`（41 地面 + 26 补给直升机 + 2 补给舰 + 23 FOB）。订单 `SupplyUnit` |
| `CanAskForSupply` | 23 | 1,948 | 全部非固定翼（2,227−279；含 FOB）。订单 `AskForSupply` |
| `CanGoGetSupply` | 22 | 1,925 | 非固定翼且非 FOB = `CanSpread`。订单 `GoGetSupply` |
| `CanLoadIntoTransport` | 9 | 1,627 | 有 `TTransportable` 的全部非航空可装运单位（含 T-34、步兵）。订单 `LoadIntoTransport` |
| `CanLoadUnit` | 6 | 287 | 有 `Transporter` = `Label.IsTransporter` = TransporterCompany 槽。订单 `LoadUnit` |
| `CanUnloadFromTransport` | 6 | 287 | 同 `CanLoadUnit`。订单 `UnloadFromTransport` |
| `CanEnterDistrict` | 2 | 372 | GroupeCombat = LinkToDistrict = 全部 MT1 步兵（`#81342` 349 + `#81330` 23）。订单 `EnterDistrict` |
| `CanLand` | 7 | 262 | HeliApparence = 全部直升机（MT6 541 − 279 固定翼）。订单 `Land` |
| `CanGoUp` | 7 | 262 | 同 `CanLand`。订单 `GoUp` |
| `CanGoDown` | 7 | 262 | 同 `CanLand`。订单 `GoDown` |
| `CanAirplanePatrol` | 1 | 279 | AttacheAeroport = `Label.IsPlane` = Airplane 公司槽 = 全部固定翼；仅 `#91303`。订单 `AirplanePatrol` |
| `CanAirplaneAttack` | 1 | 279 | 同上。订单 `AirplaneAttack` |
| `CanAirplaneTakeOff` | 1 | 279 | 同上。订单 `AirplaneTakeOff` |
| `CanAirplaneEvacuate` | 1 | 279 | 同上。订单 `AirplaneEvacuate` |
| `CanRefuelAirplane` | 1 | 279 | 同上；字段 `RefuelAirplane`（EXE 有 `CompanyRefuelAirplane` 等状态名） |
| `CanRepairAirplane` | 1 | 279 | 同上；字段 `RepairAirplane`（EXE 有 `CompanyRepairAirplane` 等） |
| `CanRearmAirplane` | 1 | 279 | 同上；字段 `RearmAirplane`（EXE 有 `CompanyRearmAirplane` 等） |
| `CanAirplaneShoot` | 1 | 279 | 同上。订单 `AirplaneShoot` |

> 写入数合计 = **274**；所有写出值为 True。`CanAirplane*` 8 位原版只出现在 `#91303`，且总是 8 位同时为 True。

### 3.3 逐位编辑提示（摘要）

- **不写 False 的原版惯例**：想增加命令就给克隆描述符加 `CanX : True`；想禁用就删掉该属性或写 `CanX : False`。原版 0 个 False 样本；rd_mod FPV/工兵写 False 已在游戏/verify 中验证过「禁用按钮」。但「缺省」和「False」是否 100% 等价尚未受控比较（ORDO-T6）。
- **选模板按原型**：不要从 T-34 的 13 位复制到 FOB/固定翼/步兵身上；24 组里选同原型那组（§5）。原版真值与能力集 100% 对齐，乱组合的运行时结果未测。
- **对 T-34 改命令**：见 §7。必须克隆 selector `#58983` + Default `#81174`（共享 875 家），保 `ControllerName` 相同、Selection 仍为 `[#34410]`。

---

## 4. 集合等式（本轮核心证据）

以下均对 2,227 家有 orderable 的公司集合做「对称差为空」比较（不是仅数相等）；能力从公司 Label 与通过 `CompanyUnit` 链得到的单位模块计算。

| Bool（True 集合） | 公司数 | 完全相等的集合 | 交叉出处 |
|---|---:|---|---|
| `CanStop` | 2,227 | 全部公司 | 本档案重算 |
| `CanMove` = `CanFollowFormation` | 2,204 | 全部公司 − 23 FOB（唯一无此位 `#94086`） | 本档案重算 |
| `CanAskForSupply` | 1,948 | 全部公司 − 固定翼 279 | 本档案重算 |
| `CanSpread` = `CanGoGetSupply` | 1,925 | 全部公司 − 固定翼 279 − FOB 23 | 本档案重算 |
| `CanShoot` = `CanMoveAndAttack` | 2,008 | 有 `WeaponManager` 的单位 = 全部有武装单位（含 279 固定翼） | 本档案重算 |
| `CanAttack` | 1,729 | 有 `WeaponManager` 且非固定翼（2,008−279） | 本档案重算 |
| `CanReverse` | 1,259 | UnitMovingType∈{2,3,5,7,8} 的陆上载具 = 陆上 CriticModule 集合 | `TCriticalEffect_DisableShootInMotion.md`（436+774+49） |
| `CanMerge` = `CanSplitCompany` | 1,785 | 全部公司 − CommandManager 163 − 固定翼 279（442 家无） | `TCommandManagerModuleDescriptor.md` |
| `CanSupplyUnit` | 92 | `Supply` = `Capturable` = `Label.IsSupply` | `TModuleModernWarfareSupplyDescriptor.md:50,236`（41+2+26+23） |
| `CanLoadUnit` = `CanUnloadFromTransport` | 287 | `Transporter` = `Label.IsTransporter` = `TransporterCompany` 槽 | `TTransporterModuleDescriptor.md`、`TTransportableModuleDescriptor.md:249,350` |
| `CanLoadIntoTransport` | 1,627 | `TTransportable` 的全部非航空单位（MT 1/2/3/5/7/8） | `TTransportableModuleDescriptor.md:390` |
| `CanEnterDistrict` | 372 | `GroupeCombat` = `LinkToDistrict` = 全部 UnitMovingType=1 步兵 | `TCompanyUnitModuleDescriptor.md:245,255,278`；`TUniteAuSolDescriptor.md` |
| `CanLand` = `CanGoUp` = `CanGoDown` | 262 | `HeliApparence` = 全部直升机（MT6 541 − 固定翼 279） | `THeliApparenceModuleDescriptor.md`、`TMouvementHandlerHelicopterDescriptor.md` |
| 8 个 `CanAirplane*`（Patrol/Attack/TakeOff/Evacuate/Refuel/Repair/Rearm/Shoot） | 279 | `AttacheAeroport` = `Label.IsPlane` = `Airplane` 公司槽 = 全部固定翼；仅 `#91303` | `TAttacheAeroportModuleDescriptor.md`、`TCompanyUnitModuleDescriptor.md` |

**补集关系（同一条数轴上对照）：**

- `CanReverse` 缺 945 家 = 步兵 372 + 直升机 262 + 固定翼 279 + 舰 32（945）；2,204−945=1,259。
- `CanMerge`/`CanSplitCompany` 缺 442 家 = 指挥 163（`#81744` 71 + `#81685` 42 + `#81330` 23 + `#90066` 12 + `#89596` 11 + `#90751` 4）∪ 固定翼 279（互不重叠）。**「指挥 163」并没有自己的 Bool**：它的全部公司都没有 CanMerge/CanSplitCompany，但没有任何 Bool 的 True 公司数 = 163。
- 固定翼 279 = 唯一 `#91303`：没有 `CanAttack/CanReverse/CanLand/CanGoUp/CanGoDown/CanLoadIntoTransport/CanEnterDistrict/CanSupplyUnit/CanLoadUnit/CanUnloadFromTransport`，有 `CanShoot/CanMoveAndAttack` 与 8 个 `CanAirplane*`（及 `CanMove/CanStop/CanFollowFormation`）。
- FOB 23 = 唯一 `#94086`：5 个 True（`CanStop, CanMerge, CanSplitCompany, CanSupplyUnit, CanAskForSupply`）；无 `CanMove/CanFollowFormation/CanGoGetSupply/CanSpread` 和 20 个其余位（含所有航空/升降/运输/步兵位）。

> 这些等式说明 28 个 Bool 是「按能力自动/按原型手工生成的命令许可」且与游戏能力类别完全对齐；但它们**不**证明引擎不接受不匹配组合，也不证明哪个 Bool 先被读取。需要 ORDO-T2/T4 验证。

---

## 5. 24 个描述符全表

### 5.1 描述符、selector、公司数、原型与代表公司

「原型（推断）」= 由 True 集合、公司 `UnitMovingType`、单位模块集合与代表公司名归纳的标签；不是游戏内官方分类名。

| 描述符 | selector | 公司数 | True | 原型（推断）· 代表公司 |
|---:|---:|---:|---:|---|
| `#81174` | `#58983` | 875 | 13 | **常规地面战斗载具**（坦克/装甲车/自行火炮/防空等；无步兵；T-34 所在）：`Company_T34_85M`、`Company_152mm_SpGH_Dana`、`Company_2K12_Kub` |
| `#81342` | `#59221` | 349 | 13 | **步兵班**（349/349 MT1 + GroupeCombat）：`Company_2eme_REP_FAMAS`、`Company_75_Highlanders`、`Company_90_Motorstrelki` |
| `#91303` | `#77123` | 279 | 13 | **固定翼飞机连**（279/279 有 AttacheAeroport + Airplane 槽；唯一 8 个 `CanAirplane*`）：`Company_A10_Thunderbolt_II`、`Company_A37B_ROK`、`Company_A4K_Kahu_ANZ` |
| `#81459` | `#59378` | 183 | 15 | **武装运输载具**（183/183 Transporter + WeaponManager）：`Company_AMX13_VTT`、`Company_AMX_10_P`、`Company_AMX_PRI_NL` |
| `#89819` | `#74510` | 122 | 14 | **武装直升机**（122/122 直升机 + WeaponManager）：`Company_A109_CM_ITOW_ITA`、`Company_A129_Mangusta_CBT_ITA`、`Company_AH1_Cobra` |
| `#81744` | `#59824` | 71 | 11 | **武装指挥车辆**（71/71 CommandManager + WeaponManager）：`Company_ASLAV_C`、`Company_AVGP_Grizzly_HQ`、`Company_BMD1K_URSS` |
| `#89878` | `#74599` | 70 | 16 | **武装运输直升机**（70/70 Transporter + WeaponManager）：`Company_AB204B_NL`、`Company_AS565_Panther_FR`、`Company_Anafa` |
| `#81685` | `#59733` | 42 | 8 | **无武装指挥车辆**（42/42 CommandManager，无 WeaponManager）：`Company_AR76_CMD_ITA`、`Company_Achzarit_Pikud`、`Company_BRDM2U` |
| `#81594` | `#59614` | 41 | 11 | **地面补给车**（41/41 Supply；MT 2/3/7/8）：`Company_AMX_PRVR_NL`、`Company_Alvis_Stalwart`、`Company_Amfibiebil_101` |
| `#81833` | `#59982` | 28 | 12 | **无武装运输车辆**（28/28 Transporter，无 WeaponManager）：`Company_Alvis_Stalwart_ANZ`、`Company_Amfibiebil_TRANS`、`Company_DAF4440_NL` |
| `#89833` | `#74527` | 26 | 11 | **无武装运输直升机**（26/26 Transporter，无 WeaponManager）：`Company_A109_EOA_1_ITA`、`Company_AB206_ITA`、`Company_AB212_Heligulfo_ITA` |
| `#89871` | `#74589` | 26 | 12 | **补给直升机**（26/26 Supply）：`Company_AB204B_Cargo_NL`、`Company_AS332_NOR`、`Company_AS532_Cougar_NL` |
| `#81330` | `#59209` | 23 | 11 | **指挥步兵班**（23/23 CommandManager + GroupeCombat）：`Company_2eme_REP`、`Company_ANZ_CMD_Squad`、`Company_CAN_CMD_squad` |
| `#94086` | `#81101` | 23 | 5 | **FOB 前哨基地**（23 家 Company_FOB_*；仅 5 True；无 CanMove）：`Company_FOB_ANZ`、`Company_FOB_CAN`、`Company_FOB_CHINE` |
| `#89543` | `#73852` | 17 | 11 | **非指挥武装舰船**（17 家，全 MT9）：`Company_Chamsuri`、`Company_Combat_Boat`、`Company_Donghae` |
| `#81690` | `#59741` | 15 | 10 | **无武装轻型轮式车辆**（15 家，全 MT3；无 WeaponManager/Transporter）：`Company_AR76_Carabineri_ITA`、`Company_AufklFz_UAZ`、`Company_GAZ_69A` |
| `#90066` | `#74911` | 12 | 9 | **无武装指挥直升机**（12/12 CommandManager，无 WeaponManager）：`Company_Alouette_III_CMD_SA`、`Company_CMD_Lynx_AH1`、`Company_HK41_Komandni` |
| `#89596` | `#73938` | 11 | 9 | **武装指挥舰**（11/11 CommandManager，MT9）：`Company_Fremantle`、`Company_Hatsuyuki`、`Company_Kongo` |
| `#90751` | `#76126` | 4 | 12 | **武装指挥直升机**（4/4 CommandManager + WeaponManager）：`Company_MI_4AVPK`、`Company_MI_4_CZ_HQ`、`Company_MI_4_HQ_CHI` |
| `#89534` | `#73836` | 2 | 11 | **无武装驳船**（Barge_OTAN/PACT；MT7/8，Transporter）：`Company_Barge_OTAN`、`Company_Barge_PACT` |
| `#89636` | `#74035` | 2 | 13 | **武装运输/登陆舰**（LCM_8、Type_068_Yuqing；MT9，Transporter + WeaponManager）：`Company_LCM_8`、`Company_Type_068_Yuqing` |
| `#89641` | `#74048` | 2 | 9 | **补给舰**（LCU1610、Muna；MT9，Supply）：`Company_LCU1610`、`Company_Muna` |
| `#89716` | `#74241` | 2 | 12 | **ProtoBatal 原型营公司**（ProtoBatal_OTAN/PACT；MT7/8；无特殊能力）：`Company_ProtoBatal_OTAN`、`Company_ProtoBatal_PACT` |
| `#90950` | `#76498` | 2 | 13 | **无武装运输直升机**（RFA_CH53_Trans、UH_1N_ITA；Transporter，无 WeaponManager）：`Company_RFA_CH53_Trans`、`Company_UH_1N_ITA` |

### 5.2 24 组的完整 True 集合

| 描述符 | 公司数 | True = 以下全部字段（其余 Bool 未写） |
|---:|---:|---|
| `#81174` | 875 | CanStop, CanMove, CanFollowFormation, CanReverse, CanSpread, CanMerge, CanSplitCompany, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| `#81342` | 349 | CanStop, CanMove, CanFollowFormation, CanSpread, CanMerge, CanSplitCompany, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport, CanEnterDistrict |
| `#91303` | 279 | CanStop, CanMove, CanFollowFormation, CanShoot, CanMoveAndAttack, CanAirplanePatrol, CanAirplaneAttack, CanAirplaneTakeOff, CanAirplaneEvacuate, CanRefuelAirplane, CanRepairAirplane, CanRearmAirplane, CanAirplaneShoot |
| `#81459` | 183 | CanStop, CanMove, CanFollowFormation, CanReverse, CanSpread, CanMerge, CanSplitCompany, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport, CanLoadUnit, CanUnloadFromTransport |
| `#89819` | 122 | CanStop, CanMove, CanFollowFormation, CanSpread, CanMerge, CanSplitCompany, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply, CanLand, CanGoUp, CanGoDown |
| `#81744` | 71 | CanStop, CanMove, CanFollowFormation, CanReverse, CanSpread, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| `#89878` | 70 | CanStop, CanMove, CanFollowFormation, CanSpread, CanMerge, CanSplitCompany, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply, CanLoadUnit, CanUnloadFromTransport, CanLand, CanGoUp, CanGoDown |
| `#81685` | 42 | CanStop, CanMove, CanFollowFormation, CanReverse, CanSpread, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| `#81594` | 41 | CanStop, CanMove, CanFollowFormation, CanReverse, CanSpread, CanMerge, CanSplitCompany, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport, CanSupplyUnit |
| `#81833` | 28 | CanStop, CanMove, CanFollowFormation, CanReverse, CanSpread, CanMerge, CanSplitCompany, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport, CanLoadUnit, CanUnloadFromTransport |
| `#89833` | 26 | CanStop, CanMove, CanFollowFormation, CanSpread, CanMerge, CanSplitCompany, CanAskForSupply, CanGoGetSupply, CanLand, CanGoUp, CanGoDown |
| `#89871` | 26 | CanStop, CanMove, CanFollowFormation, CanSpread, CanMerge, CanSplitCompany, CanAskForSupply, CanGoGetSupply, CanLand, CanGoUp, CanGoDown, CanSupplyUnit |
| `#81330` | 23 | CanStop, CanMove, CanFollowFormation, CanSpread, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport, CanEnterDistrict |
| `#94086` | 23 | CanStop, CanMerge, CanSplitCompany, CanSupplyUnit, CanAskForSupply |
| `#89543` | 17 | CanStop, CanMove, CanFollowFormation, CanSpread, CanMerge, CanSplitCompany, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply |
| `#81690` | 15 | CanStop, CanMove, CanFollowFormation, CanReverse, CanSpread, CanMerge, CanSplitCompany, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| `#90066` | 12 | CanStop, CanMove, CanFollowFormation, CanSpread, CanAskForSupply, CanGoGetSupply, CanLand, CanGoUp, CanGoDown |
| `#89596` | 11 | CanStop, CanMove, CanFollowFormation, CanSpread, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply |
| `#90751` | 4 | CanStop, CanMove, CanFollowFormation, CanSpread, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply, CanLand, CanGoUp, CanGoDown |
| `#89534` | 2 | CanStop, CanMove, CanFollowFormation, CanReverse, CanSpread, CanMerge, CanSplitCompany, CanAskForSupply, CanGoGetSupply, CanLoadUnit, CanUnloadFromTransport |
| `#89636` | 2 | CanStop, CanMove, CanFollowFormation, CanSpread, CanMerge, CanSplitCompany, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply, CanLoadUnit, CanUnloadFromTransport |
| `#89641` | 2 | CanStop, CanMove, CanFollowFormation, CanSpread, CanMerge, CanSplitCompany, CanAskForSupply, CanGoGetSupply, CanSupplyUnit |
| `#89716` | 2 | CanStop, CanMove, CanFollowFormation, CanReverse, CanSpread, CanMerge, CanSplitCompany, CanAttack, CanShoot, CanMoveAndAttack, CanAskForSupply, CanGoGetSupply |
| `#90950` | 2 | CanStop, CanMove, CanFollowFormation, CanSpread, CanMerge, CanSplitCompany, CanAskForSupply, CanGoGetSupply, CanLoadUnit, CanUnloadFromTransport, CanLand, CanGoUp, CanGoDown |

### 5.3 每组的 UnitMovingType 分布（公司层，重算）

| 描述符 | MT/FOB 分布 | 合计 |
|---|---|---:|
| `#81174` | 2:5, 3:200, 5:444, 7:82, 8:144 | 875 |
| `#81342` | 1:349 | 349 |
| `#91303` | 6:279 | 279 |
| `#81459` | 2:1, 3:25, 5:37, 7:37, 8:83 | 183 |
| `#89819` | 6:122 | 122 |
| `#81744` | 3:8, 5:34, 7:11, 8:18 | 71 |
| `#89878` | 6:70 | 70 |
| `#81685` | 3:27, 5:1, 7:5, 8:9 | 42 |
| `#81594` | 2:20, 3:16, 7:3, 8:2 | 41 |
| `#81833` | 2:23, 3:2, 7:3 | 28 |
| `#89833` | 6:26 | 26 |
| `#89871` | 6:26 | 26 |
| `#81330` | 1:23 | 23 |
| `#94086` | FOB:23（无 UnitMovingType） | 23 |
| `#89543` | 9:17 | 17 |
| `#81690` | 3:15 | 15 |
| `#90066` | 6:12 | 12 |
| `#89596` | 9:11 | 11 |
| `#90751` | 6:4 | 4 |
| `#89534` | 7:1, 8:1 | 2 |
| `#89636` | 9:2 | 2 |
| `#89641` | 9:2 | 2 |
| `#89716` | 7:1, 8:1 | 2 |
| `#90950` | 6:2 | 2 |

> MT 6 的 541 = 279 固定翼 + 262 直升机：固定翼全部走 `#91303`（8 个 CanAirplane*）；262 架直升机分布到 7 个直升机组（`#89819` 122、`#89878` 70、`#89833` 26、`#89871` 26、`#90066` 12、`#90751` 4、`#90950` 2 = 262）。

---

## 6. T-34 链与全值

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor; UnitMovingType=5; 25 modules; NO ModernWarfareOrderable)
  Modules["CompanyUnit"]  [0-based 8]
    -> TModuleSelector #28610 (CompanyUnitController; Selection=[#34407])
       Default -> TCompanyUnitModuleDescriptor #41577
         CompanyDescriptor -> #53657 Company_T34_85M (TUniteDescriptor; 8 modules)
           Modules["ModernWarfareOrderable"] [0-based 4 / 5th of 8]
             -> TModuleSelector #58983 (ModernWarfareOrderableController; Selection=[#34410])
                Default -> TModernWarfareOrderableModuleDescriptor #81174
```

- **#81174 的 13 个 True**（按对象）：
  `CanStop, CanMove, CanFollowFormation, CanAttack, CanShoot, CanMoveAndAttack, CanReverse, CanMerge, CanSplitCompany, CanSpread, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport`。
  另外注意对象中字段顺序是 `CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanMoveAndAttack, CanSplitCompany, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport`（同集合）。
- **未写的 15 个 Bool**：`CanGoUp, CanGoDown, CanLand, CanLoadUnit, CanUnloadFromTransport, CanSupplyUnit, CanEnterDistrict, CanAirplanePatrol, CanAirplaneAttack, CanAirplaneTakeOff, CanAirplaneEvacuate, CanRefuelAirplane, CanRepairAirplane, CanRearmAirplane, CanAirplaneShoot`。
- **共享**：#58983 / #81174 均被 **875** 家公司使用（T-34 只是 1/875）。同组代表：`Company_152mm_SpGH_Dana`、`Company_2K12_Kub`、`Company_2K22M_Tunguska_M`、`Company_2S15_Norov`、`Company_2S19_MstaS`。其他 874 家改动会与 T-34 一起串，除非先克隆。
- **T-34 公司其他 7 槽**（不改 orderable 时的上下文）：UnitListCompany `#58979`（1,520 家共享；ToSpawn=1/Max=4/merge 26000/spacing 4000）、Label `#70656→#87907`（CompanyName 32280711575、HintToken 935153265904）、TargetManager `#58981→#81172`、StateEngine `#58982→#81173`（CompanyInit/UpdateMode 4）、GroupableUnit `#58984→#81175`（2,227 家）、IAStratModule `#21184→#34723`、Selection `#20882→#34432`。
- **T-34 单位 25 条**（`docs/UNIT_AUTHORING_GUIDE.md` §3.2）：TypeUnit, Flags, CriticModule, TargetCoordinatorModule, Position, Inflammable, LinkTeam, Experience, CompanyUnit, Visibility, ApparenceModel, WeaponManager, Damage, Halo, MouvementHandler, Fuel, ScannerConfiguration, Scanner, Transportable, GhostManager, Cadavre, IAStratModule, StateEngine, Debug, Selection。**无 ModernWarfareOrderable**；T-34 的 `Transportable` 正是它 13 个 True 中 `CanLoadIntoTransport` 的能力来源。

---

## 7. 怎么用 / 怎么改

### 7.1 读链（对象页 / KB 面包屑）

`Unit_T34_85M #19914` → `Modules[*].CompanyUnit` → `TModuleSelector #28610` → `TCompanyUnitModuleDescriptor #41577` → `CompanyDescriptor` → `Company_T34_85M #53657` → `Modules['ModernWarfareOrderable']` → `TModuleSelector #58983` → `Default` → `#81174`（属性页）。在单位页的 25 条里找不到本类，要从公司页进；公司页上它是第 5 项（0 基 4）。

### 7.2 改 T-34 命令（推荐：克隆公司 + 克隆 selector/descriptor 链）

1. **克隆公司**：新 `TUniteDescriptor`，新 `DescriptorId`；`_ShortDatabaseName='Descriptor_Company_<新后缀>'`、`ClassNameForDebug='Company_<新后缀>'`；`UnitMovingType=5`；拷贝 8 个 `Modules` 槽（UnitListCompany/Label/TargetManager/StateEngine/ModernWarfareOrderable/GroupableUnit/IAStratModule/Selection）。若只做命令修改，也可以沿用原公司并全克隆（rd_mod 的做法是 e.clone(cid, key+'/company')，再 e.patch 新对象）。
2. **克隆 selector + Default**：不要原地改 `#58983` 或 `#81174`（各 875 家）。rd_mod 的 `e.selector(原 selector, key, **fields)` 会同时克隆 selector 与 Default 并 patch；在 `fields` 里写 `CanX=False`（或加 True）。等价的 NDF 操作：新 `TModuleSelector`（ControllerName=`ModernWarfareOrderableController`，Selection=[#34410] 共享 filter 保持原引用）→ Default=新描述符；新描述符 29 个属性原样复制后改需要的 Bool。
3. **改公司槽指向**：`newCompany.Modules['ModernWarfareOrderable'] = newSelector`。**只 clone Default 而 selector 仍在旧 Default** = 无效；**只 clone selector 而 Default 仍旧** = 改旧 875 家。
4. **增/删 Bool**：增加=加 `CanX : True`；禁用=删属性或写 `CanX : False`（原版只写 True；False 在 rd_mod FPV/工兵有实测配方）。建议改完对照 §4 的能力集合：新命令若与原型能力不匹配，先当作实验（ORDO-T2/T4）。
5. **校验**：selector/descriptor 的 `ControllerName` 都 `ModernWarfareOrderableController`；`Selection=[#34410]`；`per-company` 的 orderable 条目仍恰好 1 条；只改了目标新公司；原 `#81174/#58983` 与其他 874 家字节不变；新公司 8 槽齐全；公司 `Label.CompanyName` 等同步（若整单位克隆）。

### 7.3 选模板速查

- 常规地面战斗载具：`#81174`（13 True，T-34）；步兵班：`#81342`（能进 District）；固定翼：`#91303`（8 个 CanAirplane*）；武装运输：`#81459`；武装直升机：`#89819`；武装指挥车：`#81744`；武装运输直升机：`#89878`；无武装指挥车：`#81685`；地面补给车：`#81594`；无武装运输车：`#81833`；无武装运输直升机：`#89833`/`#90950`；补给直升机：`#89871`；指挥步兵班：`#81330`；FOB：`#94086`（5 True、无 CanMove）；非指挥武装舰：`#89543`；无武装轻型轮式：`#81690`；无武装指挥直升机：`#90066`；武装指挥舰：`#89596`；武装指挥直升机：`#90751`；驳船：`#89534`；武装运输/登陆舰：`#89636`；补给舰：`#89641`；ProtoBatal：`#89716`。
- **不要**：把 T-34 的 13 位直接复制到 FOB/步兵/固定翼/直升机公司；不要在 `TUniteAuSolDescriptor.Modules` 加本类；不要改 `#34410` filter；不要删 `GroupableUnit` 模块来禁用编组。

### 7.4 对象编辑器 UI 建议

- 单位页：T-34 的 25 条模块表中点击 `CompanyUnit` → 公司对象页。
- 公司页：显示 `ModernWarfareOrderable` 的模态（selector → Default），点开后按 Bool 分组展示「命令许可」：基础机动 / 攻击 / 编组 / 补给 / 运输 / 步兵 / 直升机 / 固定翼；每个 Boolean 旁给含义和对应能力集合（§3.2）。未写的 Bool 可视作 False（标注「推测」）。
- 编辑：提供「克隆公司 + 克隆 orderable 链」按钮；提示 #81174/#58983 的 875 家共享；「新增命令」= 设为 True，「禁用」= 设 False 或删除属性；校验器检查 ControllerName、Selection、8 槽、以及和能力集的差异 warning。

---

## 8. 坑（清单）

1. **T-34 单位 25 条里没有本类**：它挂在公司 `Company_T34_85M #53657`，不在 `Unit_T34_85M #19914`。不要给 `TUniteAuSolDescriptor` 加它（原版 0/2,204）；对象页从 `CompanyUnit` 钻公司。
2. **#81174 / #58983 都不是私有**：各 875 家共享（T-34 只是 1/875）；24 个描述符全部 ≥2 家、最多 875 家。原地改会串所有引用公司（2S19、2K22 等）。
3. **克隆链要成对**：改 `Default` 但 selector 仍是旧引用 = 没生效；只改 selector 而 Default 共享 = 串改。用 `e.selector(原 selector, key, **fields)`（selector+Default 一起 clone）或手工两件都 clone。最后把新公司槽指向新 selector。
4. **`ControllerName` 两处要一致**：selector 和描述符都 `ModernWarfareOrderableController`（24/24）。不是类名 `TModernWarfareOrderableModuleDescriptor`、不是槽名 `ModernWarfareOrderable`。原版别无取值。
5. **`Selection` 不能动**：24/24 = `[#34410]`（OR(P11=1, P11=2)，无 Descriptor 覆盖）。#34410 全库 3,741 个 selector 共用，只读；不要按 FPV 的 spawned-context 特例清空本类 Selection。
6. **原版只写 True**：274 个布尔值全是 True，0 个 False。『缺省=False』是推测；`False` 写入在 rd_mod FPV/工兵测试里有效，但缺省 vs False 的等价性需 ORDO-T6。
7. **`CanAttack` / `CanShoot` / `CanMoveAndAttack` 不是同一件事**：`CanShoot=CanMoveAndAttack=WeaponManager 2,008`；`CanAttack=1729=再排除固定翼`。固定翼 `#91303`：CanShoot=True、CanMoveAndAttack=True、CanAttack=False、CanAirplaneAttack=True。
8. **`CanLoadIntoTransport`（1,627，含 T-34/步兵）不是“运输方”**：运输方是 287 家的 `CanLoadUnit` / `CanUnloadFromTransport`（`Transporter` / `TransporterCompany` / `IsTransporter`）。FOB 与固定翼/直升机都没有 `CanLoadIntoTransport`。
9. **补给三位别混**：`CanSupplyUnit`（4 描述符/92 家 = Supply/Capturable/IsSupply）；`CanAskForSupply`（23/1,948 = 非固定翼）；`CanGoGetSupply`（22/1,925 = 非固定翼非 FOB）。CanAskForSupply 不是补给能力。
10. **FOB 特例 `#94086`**：5 True（CanStop, CanMerge, CanSplitCompany, CanSupplyUnit, CanAskForSupply）；没有 CanMove/CanFollowFormation/CanGoGetSupply/CanSpread；FOB 公司 7 槽、无 UnitMovingType。别套 #81174。
11. **CanReverse 只给 1,259 家陆上载具**（MT 2/3/5/7/8，= 陆上 CriticModule 三组）；不是全部「车」：步兵 372（MT1）、直升机 262、固定翼 279、舰 32 都没有。
12. **CanLand/CanGoUp/CanGoDown 只给 262 家直升机**；固定翼虽也是 MT6 但用 8 个 `CanAirplane*`。UnitMovingType=6 共 541 = 262 直升机 + 279 固定翼，别用 6 判机种。
13. **8 个 `CanAirplane*` 只在 `#91303`**（279 家固定翼），原版总是 8 个一起；不要和升降/降落位互串。给 T-34 公司加航空位只是待测实验（ORDO-T2）。
14. **CanMerge/CanSplitCompany = 1,785**：缺的 442 = 指挥 163 ∪ 固定翼 279。指挥资格没有专属 Bool，别想找一个『CanCommand』字段。
15. **别删 GroupableUnit**：FPV 实测删它在 BE4C2A 崩溃；要禁止合并/拆分/跟随/散开，保留 GroupableUnit 模块，改公司 orderable 的 CanMerge/CanSplitCompany/CanFollowFormation/CanSpread 等为 False（FPV 已做成）。
16. **许可 ≠ 能力**：开 `CanSupplyUnit` 不会造出 Supply；开 `CanLoadUnit` 不会造出 Transporter；开 `CanEnterDistrict` 不会造出 GroupeCombat；开 `CanAirplane*` 不会造出 AttacheAeroport。原版集合 100% 对齐，单开后果未测（ORDO-T4）。
17. **“几乎全开”的位不是装饰**：CanStop 24/24（2,227）；CanMove=CanFollowFormation 2,204（仅无 FOB）；CanAskForSupply 1,948（仅无固定翼）；CanSpread=CanGoGetSupply 1,925（无固定翼+FOB）。删这些会动所有公司的基础命令栏，需先 clone。
18. **本类只管命令许可**：不改变武器、伤害、射程、速度、补给量、状态机、AI、外观。`TStateEngineModuleDescriptor` 是另一类（状态/订单执行）；EXE 订单名表还有 DoNothing/StandBy/Attack2/Regroup/GenericLoadUnit 等本表没有对应字段，别硬造。
19. **24 个“原型”标签是推断**（按 True 集合 + 能力集合 + 代表名），不是官方分类；不要把它当硬编码 enum。
20. **旧浅层文档/实验**：`05-identity-logic.md` L250–270 的旧数字本轮确认，但旧说法不完整；其 P1 建议（克隆 #58983+#81174，删 CanReverse/CanAttack；给 T-34 公司加 8 个 CanAirplane*）这里保留为 ORDO-T1/T2 实验，不是已验证配方。
21. **别混 T-34 变体**：`Unit_T34_85M #19914` / 公司 `#53657`，`Unit_T34_85M1 #19915` / 公司 `#53662` 等是不同对象；改前确认 `ClassNameForDebug` 与 DescriptorId。

---

## 9. 实验规格（全部 `not_run`；由 lead 统一测试通道执行）

| id | 状态 | 做什么 | 判读 |
|---|---|---|---|
| **ORDO-T1** | not_run | 克隆 T-34 公司链（selector #58983 + Default #81174）分 A 删 CanReverse、B 删 CanAttack、C 把 CanMove 写 False、D 原版对照。只改克隆，部署看命令栏/右键与日志。 | A 少倒车、B 少 Attack、C 不能动/无 Move；无变化或崩溃则记录 → 证明 Bool↔UI。 |
| **ORDO-T2** | not_run | 克隆 #91303 链给一架固定翼公司，删 CanAirplanePatrol 或 CanAirplaneTakeOff；另克隆 T-34 公司并给 8 个 CanAirplane* 全 True。 | 飞机侧巡逻/起飞消失；T-34 侧若出现航空命令=只看布尔，不出现=还需 AttacheAeroport/Airplane。 |
| **ORDO-T3** | not_run | clone Company_FOB_ANZ #58912 / #81101 / #94086：A 加 CanMove+CanFollowFormation；B 只删 CanSupplyUnit；C 给 T-34 克隆删 CanStop。 | A 是否出 Move 按钮、FOB 是否可动还是仍固定；B 补给是否失效；C 是否无 Stop 仍可停。 |
| **ORDO-T4** | not_run | T-34 克隆加 CanSupplyUnit（不加 Supply）；#81594 补给车克隆把 CanSupplyUnit=False；#81459 运输车克隆分别删 CanLoadUnit / CanUnloadFromTransport；T-34 克隆删 CanLoadIntoTransport（保留 Transportable）。 | 无支持模块时是否只出现按钮/不生效；去掉许可后按钮与行为是否都变。 |
| **ORDO-T5** | not_run | 克隆 T-34 三组：只 CanShoot=False、只 CanAttack=False、只 CanMoveAndAttack=False；再克隆飞机 #91303 只 CanShoot=False（保留 CanAirplaneShoot=True）。 | 逐组记录哪些按钮消失；飞机是否失直射相关但不失航空攻击/巡逻。 |
| **ORDO-T6** | not_run | 同一 T-34 克隆 orderable 三份：A 删 CanReverse；B 写 CanReverse=False；C 写 True。回读并部署。 | A/B 都禁用 → 缺省=False；A 仍能倒车而 B 不能 → 缺省不等于 False。 |
| **ORDO-T7** | not_run | 从 T-34 克隆公司的 Modules 删整个 ModernWarfareOrderable 条目（或 selector.Default 为空）后部署。 | 是否只命令栏空/单位不动、AI 是否仍动、加载/选择是否崩。对应 TCompanyUnit CU-T5。 |
| **ORDO-T8** | not_run | A 一次性副本原地删 #81174.CanReverse，看 875 家（T-34、2S19、2K22 等）是否一起变；B 克隆链只改克隆公司；C 改克隆 selector.ControllerName 为别的串。 | A 应 875 家同时变；B 只有目标变；C 模块绑定是否失效。 |

**判读注意**：所有测试只在一次性 NDF 副本；不启动游戏由本档案负责，由 lead 的统一通道执行。若 ORDO-T1/T2 结果与集合等式推断不一致，优先怀疑「引擎还要 AttacheAeroport/Airplane/其他模块」或「按钮由多字段或其它类消费」，不要改本档案的结构结论。

---

## 10. 未知项（open questions）

1. 28 个 Bool 与具体按钮/快捷键/右键命令的一一对应未逐位实测；尤其 `CanAttack`/`CanShoot`/`CanMoveAndAttack`、`CanAskForSupply`/`CanGoGetSupply`/`CanSupplyUnit`、`CanLoadUnit`/`CanUnloadFromTransport` 的 UI 层次、`CanEnterDistrict` 的 District 实际指代。
2. 缺失 Bool 的引擎默认值是否 100% 等于 False：原版 0 个显式 False、274 个 True；rd_mod 写 False 有效只证明「写 False 可禁用」。缺省 vs False 需 ORDO-T6。
3. `CanRequisition` / `CanDisembark` 在 NDF 属性/字符串与 EXE 均 0 命中；若用户/旧工具以这两个名字称呼本类字段，需要来源/版本确认，不可硬加。
4. 引擎是否有白名单/校验禁止不匹配组合（T-34 公司 + 8 个 CanAirplane*、T-34 + CanSupplyUnit、步兵 + CanReverse）？集合等式只证明原版相关。
5. `CanAskForSupply` / `CanGoGetSupply` / `CanSupplyUnit` 精确行为差异；FOB 有 CanAskForSupply 但无 CanGoGetSupply/CanMove，其按钮/补给逻辑是否与地面/直升机不同。
6. `CanSupplyUnit` 与 `Supply`/`Capturable` 的界线：按钮由布尔控制，补给量/半径/范围在哪些模块/代码；FOB 与补给车是否同一入口。
7. `CanLand`/`CanGoUp`/`CanGoDown` 是否对应三个独立按钮；原版三者总同值（262 家），无法知道是否引擎只读其一或派生。
8. `CanRefuelAirplane`/`CanRepairAirplane`/`CanRearmAirplane` 的订单入口：它们不在 `0x15b044c` StateEngine 订单名表，只找到字段名与 `CompanyRefuelAirplane` 等状态名；是否与机场/航母/补给范围/航空基地界面相关未测。
9. `CanAirplaneShoot` 与 `CanShoot` 的层级：固定翼两者都 True，而 `CanAttack=False`；空战射击、对地攻击、巡逻分别由哪个位/哪些位决定未测。
10. 多个位总是同值（CanShoot=CanMoveAndAttack；CanMerge=CanSplitCompany；CanLand=CanGoUp=CanGoDown；8 个 CanAirplane*；CanSpread=CanGoGetSupply；CanLoadUnit=CanUnloadFromTransport）是数据作者手写同步，还是引擎只读其中一个/派生，静态数据无法区分。
11. 删除整个 ModernWarfareOrderable 条目、Default 空、Selection 变更后的加载/选择/AI/崩溃行为未测（ORDO-T7；对应 TCompanyUnit CU-T5）。
12. ControllerName 写成不一致字符串/类名/槽名时的后果未测。
13. 给本类添加第 30 个字段、或把本类挂到单位/其它对象的后果未测（原版 0 样本）。
14. 24 个组合是否是原型枚举的完整集、是否允许新组合？没有官方 enum/DDL 注释；24 只是原版数据的现有取值。
15. FOB 的 CanMerge/CanSplitCompany 为什么与 CanMove=False 并存（不能移动但可合并/拆分？）；未实测。

---

## 11. 资料、证据与检索边界

**本轮全量重算（`data/ndf/everything.ndfbin`，2026-12-21）**：

- 类 196 = TModernWarfareOrderableModuleDescriptor，24 对象；29 属性（填充数见 §2/§3）；Bool 274 个值全 True、False 0。
- TModuleSelector 指向本类 24 个（每个只写 ControllerName/Selection/Default）；Default → 24 个不同描述符；Selector 与描述符 ControllerName 24/24 相等；Selection=[#34410] 24/24；#34410 全库被 3,741 个 selector 用（且全部只 [34410]）。
- 公司持有者 2,227、每公司恰好 1；公司→selector 合计 2,227；selector 各 2–875；TUniteAuSolDescriptor 0；其他类 0；本类入边 24（全部 selector.Default）、出边 0。
- T-34 链、#81174 13 个 True、875 家共享（§6）；T-34 单位 25 条无本类。
- 全部集合等式（§4）逐集合相等，不是同数偶合：Supply/Capturable/IsSupply 92；Transporter/IsTransporter/TransporterCompany 287；Transportable 1,627；GroupeCombat/LinkToDistrict/MT1 372；HeliApparence/MT6−固定翼 262；AttacheAeroport/IsPlane/Airplane/固定翼 279；WeaponManager 2,008；陆上载具 1,259；CommandManager 163。

**EXE 静态字符串（只读，未启动游戏）**：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B）：`0x15c4808` = 类名；`0x15c4830–0x15c49e7` = 28 字段名；`0x15a5b60` = `ModernWarfareOrderableControllerName`；`0x15b044c–0x15b05bf` = 46 个订单名；`0x15b2c04–0x15b2d54` = 航空 refuel/repair/rearm/shoot 状态名。NDF/EXE 中 `CanRequisition`、`CanDisembark` 0 次；EXE 中 `CanAttack2/CanRegroup/CanStandBy` 0 次。RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L8184、L8676–8679、L14040。

**社区 / 仓库文档**：

- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:92,231`：ModernWarfareOrderable 2,227 个、29 个订单布尔开关、24 种组合、只有 #91303 带航空开关挂 279 家。
- `archive/research/rd_mod-src/development/docs/FPV.md:9,67`、`archive/research/rd_mod-src/fpv.md:67`：禁编组/升降/降落实测、GroupableUnit 必须保留。
- `archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py:190–198`、`verify_data.py:65–68`（写 False 的配方/断言）；`engineer/build_data.py:25–31`、`verify_data.py:32–33`（CanShoot/CanAttack/CanMoveAndAttack=False）。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:1272–1289`：社区 mod 源里 13 个 True 的完整 orderable（与 T-34 #81174 同集合）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md` §Command and company：只有 CompanyMergeRadius / NbUniteInCompagnieToSpawn/Max / EspaceEntreMembreCompany；没有 orderable 字段专页。
- [TK3600's cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)：有 `tmodernwarfareorderablemoduledescriptor` 标题但正文为空；transport 段用旧 ID（53758、53756），在当前构建分别解析成 TTypeUnitModuleDescriptor、TTurretTwoAxisDescriptor，不能照抄。
- 旧浅层：`docs/modules/05-identity-logic.md:250–270`、`docs/modules/00-overview.md:71`；本轮确认数字并补全 24 组与集合等式。
- 深档互证：`TCompanyUnitModuleDescriptor.md`（§5.6、附录 A，24 组/2,227 家/T-34 链）、`TUniteDescriptor.md:157,249,345`、`TModuleSelector.md:51,124,172`、`TStateEngineModuleDescriptor.md:221`、`TCommandManagerModuleDescriptor.md`、`TModuleModernWarfareSupplyDescriptor.md:50,236`、`TTransportableModuleDescriptor.md:249,350,394`、`TCapturableModuleDescriptor.md`、`TTransporterModuleDescriptor.md`、`TAttacheAeroportModuleDescriptor.md`、`THeliApparenceModuleDescriptor.md`、`TMouvementHandlerHelicopterDescriptor.md`、`TUniteAuSolDescriptor.md`。
- 检索过但未找到：workspace/doc 全库 grep `ModernWarfareOrderable|OrderableModule|CanRequisition|CanDisembark|CanMove|CanAttack|CanSupplyUnit|CanAirplane|CanGoGetSupply`；web_search `TModernWarfareOrderableModuleDescriptor`、`ModernWarfareOrderable CanMove`、`CanAirplanePatrol`、`CanGoGetSupply` 无相关社区专页。

---

*档案作者：deep-orderable · 2026-12-21 · 所有计数均回 `data/ndf/everything.ndfbin` 重算；实验全部 not_run（未启动游戏、未改 NDF）。*
