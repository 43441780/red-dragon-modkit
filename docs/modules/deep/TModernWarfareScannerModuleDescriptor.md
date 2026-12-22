# TModernWarfareScannerModuleDescriptor — 现代战争·侦测（识别判定）模块表（深度档案）

> 状态：**needs_test** · 置信度：**确定**（数据/结构；运行时公式未实测）
> 数据基准：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），2026-12-21 全库重算。
> 机器可读版：[TModernWarfareScannerModuleDescriptor.json](../../../data/modules/deep/TModernWarfareScannerModuleDescriptor.json) · 作者 deep-scannermodule · 2026-12-21
> 未启动游戏、未改 NDF；6 条 tests 全部 **not_run**。

## 1. 一句话 & 数据速览

**单位 `Modules['Scanner']`（控制器 `ScannerController`）背后的极简模块：27 个实例只有 `VisibilityRollRule` 一个行为字段，经 27 条各不相同的规则接到识别判定；它决定“目标已被发现但型号未识别时，每次掷骰识别的概率与重试间隔”，不负责视野/探测距离（那是 `TScannerConfigurationDescriptor`）。**

| 项 | 实测值（`data/ndf/everything.ndfbin` 全库回算） |
|---|---|
| 类 | `TModernWarfareScannerModuleDescriptor`，class_id **109**；声明属性恰 **3** 个 |
| 实例 | **27** 个，id `#34426–#113841`；无 `ClassNameForDebug` |
| 填充 | `ControllerName` **27/27**＝`ScannerController`；`VisibilityRollRule` **27/27**（27 个目标全不同）；`_ShortDatabaseName` **1/27**（仅 #113841＝`ScannerModuleDescriptor`） |
| 出边 | 只有 `VisibilityRollRule`：27/27 → `TModernWarfareVisibilityRollRule`，27 个不同目标＝**1:1** |
| 直接入边 | `TModuleSelector.Default` **26** 条（26 个 selector，1:1 对 26 个 module）＋ `TUniteDescriptor.Modules['Scanner']` 直挂 **2** 条（2 个 FakeTarget → #113841） |
| selector | 26 个；`ControllerName` 全 `ScannerController`；`Selection` 全为共享 filter `[#34410]`；26 个全部被使用 |
| 覆盖 owner | **2,229** ＝ 2,204 个 `TUniteAuSolDescriptor`（**全部 2,204**，每单位恰好 1 条）＋ 23 个 `Building_FOB_*`（selector #34312→#47207）＋ 2 个 FakeTarget（#114260、#115169 直挂 #113841） |
| 共享 | 25/27 个 module 被 >1 个 owner 使用；仅 #39942、#44680 各 1 个；最大 #34445=630、#34472=536、#34426=232；27/27 条 rule 共用两个全局描述符 #59026、#59027 |
| 与 ScannerConfiguration | owner 集合完全相等（2,229/2,229）；无直接对象引用；是两套独立模块 |
| T-34 | #34426→#47333（base 0.13333334 / interval 15.0），二者各被 232 个 AuSol 共用（经 selector #20875） |
| 规则参数 | 27 条 rule、**17** 个不同 (base, interval) 组合；base 有值 23/27（0.13–1.0，中位 0.30），interval 有值 24/27（1–30，中位 6） |

## 2. 它做什么：观瞄 → 识别的桥

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
├─ Modules["ScannerConfiguration"] → TModuleSelector #22899 → TScannerConfigurationDescriptor #36337
│     PorteeVision / DetectionTBA / OpticalStrength / OpticalStrengthAltitude / Specialized…   （看多远、看多清）
├─ Modules["Visibility"]          → … TVisibilityModuleDescriptor（UnitStealthBonus，目标有多隐蔽）
└─ Modules["Scanner"]             → TModuleSelector #20875
       ControllerName = "ScannerController"
       Selection      = [TModuleSelectorFilter #34410]      ← 共享 filter（Condition #47305）
       Default        → TModernWarfareScannerModuleDescriptor #34426
            ControllerName    = "ScannerController"
            VisibilityRollRule → TModernWarfareVisibilityRollRule #47333
                 IdentifyBaseProbability = 0.13333334028720856
                 TimeBetweenEachIdentifyRoll = 15.0
                 VisibilityRuleDescriptor → #59026（12 个 Float32）
                 DistanceMultiplierRule  → #59027（6 个 Float32）
```

- **模块本身没有“数值”。** 它只是一个引用结点：`ScannerController` 拿到本 module，再从 `VisibilityRollRule` 取到那条识别规则。概率、重试间隔、距离带/时间/移动修正全在 rule 和它的两个描述符里。
- **“发现/探测”与“识别”是两步。** 社区口径：地图上能看到一个单位（处于视野内），但它的具体 model/type 可能尚未识别；观察者的光学/老兵影响识别（[Quarter To Three #313](https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/313)）。本类只挂在第二步；第一步由 `TScannerConfigurationDescriptor`（距离、光学强度、通道）和 `TVisibilityModuleDescriptor`（隐蔽）负责。
- **Toolkit 的识别公式（未实测，仅社区文档）：**

```text
chance = (base + distanceTerm + experienceTerm + movingTerm
          + previousAttempts * SeveralIdentifyModifier + recentSightTerm)
          * gameMultiplier
success = clamp(chance, 0, 1) > randomDraw
```

  `base`＝`IdentifyBaseProbability`；`previousAttempts` 每多一次先前尝试加 `SeveralIdentifyModifier`（原版 0.05）；`MovingTargetModifier`（原版 0.05）在目标移动测试通过时加入；恰好为 0 的 `IdentifyBaseProbability` 会 **bypass the identification roll**（是跳过掷骰还是直接识别未测）。两个描述符确切的乘入方式、`WhileMoving` 谁移动、时间阈值事件均未证实。
- **引擎侧存在原生类**：`archive/shelved/reverse_engineering/re_rtti.txt:8684` 有 `TModernWarfareScannerModuleDescriptor@IA@Eugen`，`:8773` 有 `TModernWarfareVisibilityRollRule@IA@Eugen`，`:8772` 有其描述符；`:8699`、`:8797–8798` 是 `TPropertyFastAndDumbReadWriteField<refptr<…VisibilityRollRule…>>` 等 refptr 属性类型。只证明类/指针字段存在，未做函数级反汇编。
- **归属方尚未实测。** rule base 与本单位自己的光学强度高度同步（见 §8），且社区说观察者的光学/老兵影响识别、“Scanner”也表示本单位的扫描器 → **按观察者本单位的识别能力理解**；但字段名 `VisibilityRollRule` 也可能被读成目标侧。SM-T2 用“交换观察者/目标并只改一方规则”来钉死。

## 3. 全部 3 个声明属性

> 类型取自类声明与 `data/reports/schema_reference.json`；填充为 27 个实例回算。括号内是≈float32 读值。

| # | 属性 | 类型 | 填充 | 含义 / 用法 | 典型值（27 实例） | 怎么改 / 坑 |
|---:|---|---|---:|---|---|---|
| 1 | **`ControllerName`** | TableString | 27/27 | 控制器分派名，不是槽键 `Scanner`、不是类名。与 `TModuleSelector.ControllerName` 同名同值；引擎按 controller token 交给扫描/识别子系统。 | 27/27 = `ScannerController`；26 个 selector 也全相同。 | 保持原值；selector 与 module 两边都写 `ScannerController`。写错后的失配行为未测。 |
| 2 | **`VisibilityRollRule`** | ObjectReference → `TModernWarfareVisibilityRollRule` | 27/27 | 唯一行为字段。27 个目标互不相同＝1:1；每条 rule 的唯一入边就是某个 module 的此字段。把本模块接到 27 条识别规则之一。 | T-34 #34426→#47333（0.13333334 / 15 秒，232 单位）；其它：→#47366（0.2/10，630）、→#47381（0.266667/8，536）、→#55623（0.2/10，157）、→#56844（0.3/6，142）。全量见 §5。 | 改引用=该 module 全部 owner 一起变（#34426 是 232 个）。单单位隔离：clone selector＋module＋rule 并逐层重指。只调 base/interval 时改 rule；改修正先 clone #59026/#59027。 |
| 3 | **`_ShortDatabaseName`** | TableString | **1/27** | 内部短名，不是类名/槽键。仅 #113841 写 `ScannerModuleDescriptor`；该实例恰是唯一无 selector、被 2 个 FakeTarget 直挂的 module（rule #113842 也缺 base/interval）。 | 1/27：`ScannerModuleDescriptor`；26/27 未写。 | 可选（26 个正常模块都不写），推测是调试/旧数据短名。不要拿它当 ControllerName 或类名。 |

无 `ClassNameForDebug`；无 List/Map 或其它 ObjectReference 字段。

## 4. 引用关系与入边（全库递归扫 ObjectReference / List / Map）

| 方向 | 边 | 数量 | 备注 |
|---|---|---:|---|
| 本类 → | `VisibilityRollRule` → `TModernWarfareVisibilityRollRule` | 27 | 27 个不同目标；本类唯一出边 |
| 下一层 → | `VisibilityRuleDescriptor` → `TModernWarfareVisibilityRollRuleDescriptor #59026` | 27/27 | 全库仅这 27 条入边；仅 1 个对象（12 个 Float32） |
| 下一层 → | `DistanceMultiplierRule` → `TModernWarfareDistanceMultiplierRollRuleDescriptor #59027` | 27/27 | 全库仅这 27 条入边；仅 1 个对象（6 个 Float32） |
| ← 本类 | `TModuleSelector.Default` | 26 条 | 26 个不同 selector，1:1 对应 26 个 module；全部被使用；全部 ControllerName=`ScannerController`、Selection=[#34410] |
| ← 本类 | `TUniteDescriptor.Modules['Scanner']`（直挂，无 selector） | 2 条 | #114260 FakeTargetInGeoDB、#115169 FakeTargetForShowRoom → #113841 |
| ← 本类 | 其它类/其它属性 | 0 | 全库无其它入边 |

**Owner 拆分（合计 2,229，等于旧文档的 2,229）：**

| 来源 | 数量 | 说明 |
|---|---:|---|
| `TUniteAuSolDescriptor.Modules['Scanner']` → selector → module | **2,204** | 全部 2,204 个 AuSol 都挂，每单位恰好 1 条；使用 25 个不同 module（selector 各不同） |
| `TUniteDescriptor`，23 个 `Building_FOB_*`（#20835–#20857） | 23 | 经 selector #34312 → module #47207 → rule #58907（缺 base/interval） |
| `TUniteDescriptor`，2 个 FakeTarget（#114260、#115169） | 2 | Modules['Scanner'] **直接**指向 module #113841（无 selector）→ rule #113842（缺 base/interval） |
| **合计** | **2,229** | 27 个 module 全部至少被 1 个 owner 使用，无悬空 |

**selector 层：** 26 个 selector 的 `ControllerName` 全 `ScannerController`，`Selection` 全为共享 filter `[#34410]`（Condition=#47305，OR: ParamId 11=1|2；全库 3,741 个 selector 共用它），26 个 selector 全被使用。`#113841` 没有 selector（FakeTarget 直挂）；`#34312` 只服务 23 个 FOB。**不要假设每个 module 都有 selector，或每个 selector 都服务普通单位。**

**规则层：** 27 个 module ↔ 27 条不同 rule（1:1）；27 条 rule 都指 #59026、#59027，但**参数有重复**：27 条 rule 只有 17 个不同 (base, interval) 组合——例如 0.2/10 同时出现在 #47366 和 #55623，0.266667/8 同时出现在 #47381 和 #55642；它们是不同对象，共享按对象算。

**与 ScannerConfiguration 的关系（重点）：**

- 两类的 owner 集合**完全相等**：2,229 = 2,229（2,204 AuSol + 23 FOB + 2 FakeTarget 都有二者）。
- 没有相互 ObjectReference；是不同的 controller / 不同对象集合。`TScannerConfigurationDescriptor` 有 99 个实例，字段是 `PorteeVision`、`PorteeVisionTBA`、`DetectionTBA`、`OpticalStrength`、`OpticalStrengthAltitude`、`SpecializedDetections`、`SpecializedOpticalStrengths`、`OpticalStrengthAntiradar`、`UnitType` 等。
- 23 个 FOB 的 ScannerConfiguration 走 selector `#34311`（23/23 共用）；2 个 FakeTarget 直挂 `#113843`。T-34 的 ScannerConfiguration 走 selector #22899 → #36337。
- 所以要改**发现距离/光学强度**去 `TScannerConfigurationDescriptor`；要改**识别概率/重试间隔**来这里（`VisibilityRollRule`）。不要把 2,229 个同 owner 当成同一个模块。

## 5. T-34 的完整链（#19914 → #34426 → #47333）

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
  └─ Modules["Scanner"]  值 = TModuleSelector #20875
       ControllerName = "ScannerController"
       Selection      = [TModuleSelectorFilter #34410]   （Condition #47305；共享，3,741 个 selector 用）
       Default        → TModernWarfareScannerModuleDescriptor #34426
            ControllerName      = "ScannerController"
            VisibilityRollRule  → TModernWarfareVisibilityRollRule #47333
                 IdentifyBaseProbability = 0.13333334028720856
                 TimeBetweenEachIdentifyRoll = 15.0
                 VisibilityRuleDescriptor → TModernWarfareVisibilityRollRuleDescriptor #59026
                 DistanceMultiplierRule  → TModernWarfareDistanceMultiplierRollRuleDescriptor #59027
            _ShortDatabaseName  = 未写（Unset）
  └─ Modules["ScannerConfiguration"] 值 = TModuleSelector #22899 → Default TScannerConfigurationDescriptor #36337
```

- `#20875`、`#34426`、`#47333` 各被 **232** 个 `TUniteAuSolDescriptor` 共用（不是 T-34 私有）；Dana、Msta-S、Gvozdika 等自行火炮也在此组。
- 232 是 T-34 系列所在组的共享单位数；T-34 的 base 0.13333334 是低档（同组规则 #48359 有更低的 0.13/15，仅 8 单位）。
- T-34 的 `ScannerConfiguration` 是另一个类 #36337；不要把 #36337 或 #22899 填进本类的 `VisibilityRollRule`。

## 6. 27 个实例全表（按 owner 数降序）

> owner 数=所有 `TUniteAuSolDescriptor` + FOB + FakeTarget（经 selector 或直挂）之和。base/interval 显示至约 8 位 float32 读值；`—`＝该字段未写（Unset）。前 5 大 module 的 owner 合计 1,697（76.1%）。

| module | selector | rule | base | interval (s) | owners | 例 |
|---:|---:|---:|---:|---:|---:|---|
| 34445 | 20896 | 47366 | 0.2 | 10 | 630 | Unit_2K12_Kub、Unit_2K22_Tunguska |
| 34472 | 20925 | 47381 | 0.26666668 | 8 | 536 | Unit_2S15_Norov、Unit_2eme_REP |
| **34426** | **20875** | **47333** | **0.13333334** | **15** | **232** | **Unit_T34_85M**、Unit_152mm_SpGH_Dana |
| 43705 | 30804 | 55623 | 0.2 | 10 | 157 | Unit_AH1E_Cobra、Unit_AB204B_NL |
| 45203 | 32306 | 56844 | 0.3 | 6 | 142 | Unit_A10_Thunderbolt_II、Unit_A37B_ROK |
| 34660 | 21120 | 47512 | 0.4 | 5 | 97 | Unit_AMX_10_RC、Unit_AMX13_FL12_NL |
| 34560 | 21017 | 47446 | 0.56666666 | 4 | 96 | Unit_2eme_REP_FAMAS、Unit_ANZ_NZSAS |
| 45315 | 32417 | 56936 | 0.6 | 3 | 74 | Unit_AV8B_Harrier_II、Unit_CF18_ASW |
| 45384 | 32485 | 57003 | 0.9 | 2 | 59 | Unit_CF18、Unit_Eurofighter_Typhoon_UK |
| 43770 | 30871 | 55662 | 0.56666666 | 4 | 38 | Unit_AB206_ITA、Unit_AS350_NOR |
| 43750 | 30852 | 55653 | — | 30 | 25 | Unit_AB204B_Cargo_NL、Unit_CH47_Cargo_ANZ |
| 47207 | 34312 | 58907 | — | — | 23 | Building_FOB_ANZ、Building_FOB_RDA（23 个 FOB 共用） |
| 43397 | 30492 | 55285 | 0.2 | 7 | 22 | Unit_Chamsuri、Unit_Combat_Boat |
| 34983 | 21467 | 47760 | 0.73333335 | 3 | 17 | Unit_ASLAV_S_ANZ、Unit_BRM1 |
| 43731 | 30832 | 55642 | 0.26666668 | 8 | 17 | Unit_AH64_Apache、Unit_Ka_50 |
| 43778 | 30879 | 55666 | 0.73333335 | 3 | 15 | Unit_AH64D_Longbow、Unit_Ka_52_URSS |
| 35124 | 21623 | 47875 | 0.27 | 8 | 14 | Unit_B1_Centauro_ITA、Unit_Olifant_Mk1B_Optimal_SA |
| 35748 | 22251 | 48359 | 0.13 | 15 | 8 | Unit_Bateleur_SA、Unit_G6_Renoster_SA |
| 34922 | 21406 | 47714 | 0.57 | 4 | 6 | Unit_AR76_Carabineri_ITA、Unit_ITA_Bersaglieri |
| 43821 | 30922 | 55709 | 0.4 | 5 | 6 | Unit_AH1J_US、Unit_OH6D_JAP |
| 45647 | 32748 | 57257 | 1.0 | 1 | 4 | Unit_F14_Tomcat、Unit_Mig31_Foxhound |
| 43537 | 30636 | 55438 | 0.3 | 6 | 3 | Unit_Oliver_Hazard_Perry、Unit_Pohang |
| 43713 | 30814 | 55628 | 0.57 | 4 | 2 | Unit_A109_EOA_1_ITA、Unit_A109_EOA_2_ITA |
| 43993 | 31096 | 55837 | 0.27 | 8 | 2 | Unit_Atlas_XTP1_Beta_SA、Unit_Atlas_XTP1_Beta_90_SA |
| 113841 | **—（无）** | 113842 | — | — | 2 | FakeTargetInGeoDB、FakeTargetForShowRoom（直挂；short=`ScannerModuleDescriptor`） |
| 39942 | 26791 | 52126 | 0.2 | 8 | 1 | Unit_Olifant_Mk1A_SA |
| 44680 | 31783 | 56407 | — | — | 1 | Unit_MI_8P_KPI |

- **共享/唯一性**：27 个 module 全部被使用；25/27 被 >1 个 owner（25 个 selector-module 里 23 个有多个 AuSol 单位，另 #47207=23 FOB、#113841=2 FakeTarget）；仅 #39942（单值 1）与 #44680（单值 1）是 singleton。规则对象本身 27 条不共享，但两个描述符是全局单例（27/27 条 rule 共用）。
- **参数缺省分布**：4 条无 `IdentifyBaseProbability`：#55653（只缺 base，interval=30）、#56407、#58907、#113842；3 条同时无 `TimeBetweenEachIdentifyRoll`：#56407、#58907、#113842。缺省行为未知，不要当 0 用。
- **参数重复**：8 对 + 1 组三条（0.2/10：#47366/#55623；0.266667/8：#47381/#55642；0.27/8：#47875/#55837；0.3/6：#55438/#56844；0.4/5：#47512/#55709；0.566667/4：#47446/#55662；0.57/4：#47714/#55628；0.733333/3：#47760/#55666；缺失/缺失：#56407/#58907/#113842）；但这是 27 个不同对象。

## 7. 怎么用 / 怎么改

1. **只调识别概率/间隔（最常见）**：在 `/unit` 对象页打开单位 → `Modules['Scanner']` → selector → module → rule。按“先 clone 叶子、再逐层改指”的顺序：
   - clone rule（如 T-34 #47333）→ set `IdentifyBaseProbability` / `TimeBetweenEachIdentifyRoll`；
   - clone module（#34426）→ set `VisibilityRollRule` 指向新 rule；
   - clone selector（#20875，ControllerName 保留 `ScannerController`，Selection 仍 `[#34410]`）→ set `Default` 指向新 module；
   - 改 `unit.Modules['Scanner']` 指向新 selector。
   **三层都要 clone**，否则共享的 232 个单位会一起变（或你的新 module 没人用）。
2. **接受整组一起变**：只 clone rule 并把共享 module #34426 的 `VisibilityRollRule` 改指新 rule → 232 单位一起变；直接改 #47333 的字段也同样是 232 单位一起变。这不是“单单位”改法。
3. **改修正量表**：clone #47333 → 深拷贝 `TModernWarfareVisibilityRollRuleDescriptor #59026`（12 字段）或 `DistanceMultiplierRule #59027`（6 字段）→ 改副本字段 → 把新 rule 的两个引用改为副本。**不要原地改 #59026/#59027**，它们被 27 条 rule、2,229 个 owner 共享。
4. **选模板**：最通用档 0.2/10 用 #34445→#47366（630 单位，防空/雷达车辆多）；0.266667/8 用 #34472→#47381（536）；T-34 同档 0.133333/15 用 #34426→#47333（232，火炮/坦克多）；高感知侦察/攻击机可用 #45384→#57003（0.9/2，59 架战斗机）、#43778→#55666（0.733333/3，15，AH-64D/Ka-52 等）；截击机 #45647→#57257（1.0/1，4 架 F-14/MiG-31）。FOB 用 #47207→#58907（23 座，缺省），FakeTarget 用直挂 #113841→#113842，不要拿这两条做概率实验模板。
5. **加/替换模块**：槽键 `Scanner`；原版普通单位用 `TModuleSelector` 包装（`ControllerName='ScannerController'`，`Default` 指本类 module，`Selection` 照抄 `[#34410]`），把 `unit.Modules['Scanner']` 指 selector。直接挂本类 module 仅见于 2 个 FakeTarget，不建议作为普通单位先例。全部 AuSol 已有此槽，所以“新增”通常只是替换 module 引用（或 clone 整个单位后改）。
6. **配套调整**：要改单位“看不看得见/看多远/光学强度”时去 `TScannerConfigurationDescriptor`（T-34 selector #22899→#36337）；要改隐蔽去 `TVisibilityModuleDescriptor`。本类只管识别掷骰。
7. **不要**：不要拿 `_ShortDatabaseName` 当 controller 名；不要改共享 filter #34410；不要把 `VisibilityRollRule` 指向 `TModernWarfareVisibilityRollRuleDescriptor`（描述符不是规则，rule 才是 0.1333/15 的持有者）。

## 8. 数据规律与社区旁证

### 8.1 rule base 与本单位光学强度高度同步（推断：观察者侧）

| 地面 `OpticalStrength` | 该档最常配的 base | 对应 rule（owner 数） | 备注 |
|---:|---:|---|---|
| 40 | 0.1333；另有 0.13 | #47333（232）、#48359（8） | T-34 档；低感知 |
| 60 | 0.2 | #47366/#55623/#55285 等 | 大量防空/雷达车辆 |
| 80 | 0.2667；另有 0.27 | #47381（536）、#55642（17）/ #47875（14）、#55837（2） | 多用途主力档 |
| 120 | 0.4（少数 0.2/0.3） | #47512（97）等 | 侦察车辆/部分单位 |
| 170 | 0.5667；另有 0.57 | #47446（96）、#55662（38）、#47714（6）、#55628（2） | 侦察/精锐 |
| 220 | 0.7333 | #47760（17）、#55666（15） | 侦察/攻击直升机等 |

- 固定翼的 279 架完全落在 `OpticalStrengthAltitude` 150→0.3（142 架）、300→0.6（74）、450→0.9（59）、900→1.0（4）四组。
- 大多数点可由粗式 `ground base ≈ OpticalStrength/300`、`air base ≈ OpticalStrengthAltitude/500`（超过 1 时钳到 1）拟合；也有例外（例如 9 个 `OpticalStrength=120` 的单位 base 仍 0.2；0.13 与 0.1333、0.27 与 0.2667、0.57 与 0.5667 两套近似值并存）。
- 同一趋势下 interval 大体随光学档升高而缩短（0.1333/15、0.2/10、0.2667/8、0.4/5、0.5667/4、0.9/2、1.0/1）。
- **这是统计相关，不是官方公式/引擎证明**。但它与“观察者本单位的扫描能力”解释吻合，且比“目标侧可见性”解释更说得通（T-34 组感知低、侦察/战斗机高 base）。仍需 SM-T2 交换实验验证归属。

### 8.2 两个描述符的实际值（全局唯一，27/27 共享）

| `TModernWarfareVisibilityRollRuleDescriptor #59026` | 值 | | `TModernWarfareDistanceMultiplierRollRuleDescriptor #59027` | 值 |
|---|---:|---|---|---:|
| ShortDistancePercent | 0.1 | | MultiplierAtMinRange | 4.0 |
| MediumDistancePercent | 0.5 | | MultiplierAtMaxRange | 1.0 |
| ShortDistanceModifier | 1.0 | | ProbabilityExponent | 3.0 |
| MediumDistanceModifier | 0.1 | | MultiplierAtMinRangeWhileMoving | 4.0 |
| Time1ForAlreadyIdentifyModifier | 10.0 | | MultiplierAtMaxRangeWhileMoving | 1.0 |
| Time2ForAlreadyIdentifyModifier | 20.0 | | ProbabilityExponentWhileMoving | 3.0 |
| Time3ForAlreadyIdentifyModifier | 30.0 | | | |
| IdentifyAgainLessThanTime1Modifier | 0.3 | | | |
| IdentifyAgainLessThanTime2Modifier | 0.2 | | | |
| IdentifyAgainLessThanTime3Modifier | 0.1 | | | |
| MovingTargetModifier | 0.05 | | | |
| SeveralIdentifyModifier | 0.05 | | | |

这些值在 27 条 rule 上完全相同，因为描述符对象是全局单例。Toolkit 只给出 formula 的字段名/部分语义；`DistanceMultiplierRule` 的曲线公式、时间阈值触发、WhileMoving 方向未实测。原版 WhileMoving 组与静止组数值完全相同（4/1/3），静态数据分辨不出差异。

### 8.3 外部社区与仓库资料

- WGRD Mod Toolkit `parameters/movement-sensors.md` §Identification rule and band tables（L59–76）：识别公式、`IdentifyBaseProbability` 基础项、`TimeBetweenEachIdentifyRoll` 重试（随机重试需 >约 0.0001）、`MovingTargetModifier`、`SeveralIdentifyModifier`、距离带百分比，以及“Exactly zero IdentifyBaseProbability bypasses the identification roll”。§Scanner configuration（L46–57）：范围/光学强度/隐蔽是另一套。
- rd_mod：`development/docs/DATA_MODEL.md:89`（槽 `Scanner`，识别判定规则，2,229）、`:200`（`VisibilityRollRule`：0.2667、每 8 秒一次、`DistanceMultiplierRule`）；`modern data/SENSOR_MODEL.md:15,75`（识别 0.2667 / 8 秒基线，不改）；WSD 样本 `XJU9_ZTZ_99A_CHI.unit.wsd:1072–1092` 展示同一条 selector→module→rule→descriptors 链（base 0.26666668 / interval 8.0）。
- [WARNO Data Dictionary](https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)（同厂后继引擎的字段字典，Guess 口径）：`IdentifyBaseProbability`＝单位能被 uniquely identified 的概率；`TimeBetweenEachIdentifyRoll`＝两次尝试唯一识别的间隔。只作语义旁证，不是 WGRD 证据。
- [Quarter To Three 论坛 #313（2014-04-19）](https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/313)：可见单位但具体型号未识别；观察者老兵影响识别；光学等级/视野；SEAD 例外。
- [Ground Recon Guide](https://intrepidtoad.com/pijove/articles/Ground-Recon.html)：optics 与 stealth 的通用侦察语境（没有 identification 字段/公式）。
- 未找到 WGRD 本类的独立社区说明：本地全文 grep（`ScannerModule|VisibilityRollRule|ScannerController|IdentifyBaseProbability|TimeBetweenEachIdentifyRoll|Identification`）只在上述文件命中；web search `TModernWarfareScannerModuleDescriptor`、`TModernWarfareVisibilityRollRule`、`VisibilityRollRule Wargame`、`IdentifyBaseProbability Wargame` 没有 WGRD 类级文档。

完整来源列表（含行号与检索记录）在 JSON 的 `sources`。

## 9. 实验规格（全部 not_run；lead 的统一测试通道执行）

| id | 做什么 | 判据 |
|---|---|---|
| **SM-T1-rule-base-interval-zero** | 克隆 T-34 的 selector＋module＋rule；四臂：A 原样（base .13333334 / interval 15）、B interval→1、C base→1.0、D base→0.0。在“已发现但未识别”的距离记录未识别→型号确认时间，≥10 次/臂。 | B 延迟≈A/15；C 首掷即中；D 立即识别→bypass 是直接识别，永不识别→跳过/禁用；发现时刻不变。 |
| **SM-T2-observer-vs-target-side** | T-34（低 base）与 F-14（#45647，base 1.0/1）互相观察。A F-14 看 T-34；B T-34 看 F-14；C T-34 作观察者，只改 T-34 的 Scanner 链 base/interval；D T-34 观察者原样，只改目标 F-14 的 Scanner 链。 | C 变快、D 不变→观察者侧；C 不变、D 变→目标侧；两者都变→双方参与。 |
| **SM-T3-clone-isolation-shared-chain** | A 只 clone rule #47333→r′ 并把共享 module #34426 指 r′（不 clone selector/module），观察 232 单位是否全变；B 还原后 clone selector #20875＋module #34426＋rule #47333 三层，只把 T-34 接上并 base=1.0，看是否仅 T-34 变、Dana #18633 不变。 | A 232 全变；B 仅 T-34 变。若 B 不变，查 unit.Modules['Scanner']/selector.Default/module.VisibilityRollRule 是否漏换。 |
| **SM-T4-descriptors-distance-time-modifiers** | 克隆链并深拷贝 #59026→d′、#59027→dm′。A 原样；B d′.ShortDistanceModifier 1.0→0.0；C d′.MovingTargetModifier 0.05→0.5；D dm′.ProbabilityExponent 3→1；E 直接改原 #59026.ShortDistanceModifier（测后还原）看是否全库变。 | B 近距优势消失；C 移动目标更快被识别；D 曲线由陡变直；E 27 条 rule/2,229 owner 全变。无变化→字段未接入/公式不同。 |
| **SM-T5-missing-field-defaults** | 把克隆 T-34 的 rule 引用依次换成缺字段规则 #55653（缺 base/interval 30）、#56407、#58907、#113842；另补 base-only 与 interval-only 看默认。 | 不识别→可能 0/禁用；立即识别→缺 base 走 bypass；有节奏→由耗时反推默认 interval；给 #58907/#113842/#56407 的缺省语义定性。 |
| **SM-T6-scanner-vs-scannerconfiguration-and-missing-scanner** | A 原样；B 只把 Scanner rule base→1.0/interval→1；C 只 clone T-34 的 ScannerConfiguration（#22899→#36337）并大幅降 PorteeVision/DetectionTBA 或改光学强度，Scanner 不动；D clone T-34 后移除 Modules['Scanner']（或让其 selector.Default 悬空）。 | B 只缩短识别；C 改变发现/未识别出现→范围在 ScannerConfiguration；D 若永不识别→Scanner 必经，若仍识别→有默认/回退路径待找。 |

## 10. 未知项（详见 JSON `open_questions`）

1. **观察者侧 vs 目标侧**：数据相关与社区说法支持观察者侧（本单位的识别能力），但未实测；SM-T2 必做。若属目标侧，所有 base/interval 的解释与配平方向要反过来。
2. **精确公式**：Toolkit 的 chance 公式只是社区文档；各项来源、加减/乘顺序、clamp 前后、`gameMultiplier` 来源、experienceTerm 与 `TModernWarfareExperienceModuleDescriptor`/老兵的关系未证。
3. **DistanceMultiplierRule 六字段**如何接入；`ProbabilityExponent=3` 的插值式；`WhileMoving` 指目标还是射手。原版两组数值相同，静态无法区分。
4. **时间阈值**：`Time1/2/3ForAlreadyIdentifyModifier`（10/20/30）与 `IdentifyAgainLessThanTime1/2/3Modifier`（.3/.2/.1）从哪个事件起算、单位是否秒；`Short/MediumDistancePercent`（.1/.5）是相对哪个“有效距离”（视野？探测？）。
5. **识别候选范围哪来**：Toolkit 提到 `PorteeIdentification`，但本库 `TScannerConfigurationDescriptor`（99 实例）的 schema 没有该字段；可能是 Toolkit 对应的别的版本/另一个概念，也可能映射到 `PorteeVision`/`DetectionTBA`。未定位。
6. **缺字段默认值**：4/27 无 base、3/27 无 interval；#58907（23 FOB）、#113842（2 FakeTarget）、#56407（Mi-8P）的缺省是 0、1、随机重试还是继承？这些 owner 是否根本不参与识别？
7. **base 恰好 0 的 bypass 语义**：Toolkit 的字面是 bypasses the identification roll；是直接识别、忽略该次、还是永不识别未测。
8. **相关但未接线的类**：`TCriticalEffect_ReduceIdentification`（RTTI 有）、`TReverseScannerWithIdentification`（RTTI 相邻）、`TVisibilityModuleDescriptor`、`TModernWarfareExperienceModuleDescriptor` 与识别的运行时关系未追；数据引用边里没有它们。
9. **为何 27 条 rule 只有 17 组参数**、为何 23 个 FOB 共用 #47207（缺 base）、2 个 FakeTarget 直挂 #113841（缺 base）；是否刻意设计成“不参与识别/占位”，无注释。
10. **近似值/例外**：0.13 与 0.1333、0.27 与 0.2667、0.57 与 0.5667 两套值；9 个光学 120 的单位 base 仍 0.2——是旧版遗留、手工覆盖还是取整，未知；`base≈optics/300` 只是统计规律，勿当硬换算。
11. `_ShortDatabaseName` 仅 #113841 有值：调试名、旧序列化遗留还是引擎会读？未知。

## 11. 来源（完整见 JSON `sources`）

- [`docs/modules/DEEP_PLAN.md`](../DEEP_PLAN.md) §2（档案标准）
- [`data/reports/schema_reference.json`](../../../data/reports/schema_reference.json) → `TModernWarfareScannerModuleDescriptor`（27 objects、3 props）/ `TModernWarfareVisibilityRollRule`（27）/ 两个描述符（各 1）/ `TScannerConfigurationDescriptor`（99）
- [`docs/modules/04-move-sense.md`](../04-move-sense.md) §TModernWarfareScannerModuleDescriptor、§TModernWarfareVisibilityRollRule、§TScannerConfigurationDescriptor（旧浅层；本轮用全库重算重写覆盖口径）
- [`docs/modules/00-overview.md`](../00-overview.md) §1/§3；[`docs/UNIT_AUTHORING_GUIDE.md`](../../UNIT_AUTHORING_GUIDE.md) §3.2–3.3；[`docs/NDF_DATA_GRAMMAR.md`](../../NDF_DATA_GRAMMAR.md) §4.2–4.3；[`docs/UNIT_SCHEMA.md`](../../UNIT_SCHEMA.md)
- [`docs/modules/deep/TModuleSelector.md`](TModuleSelector.md)、[`docs/modules/deep/TModernWarfareHitRollRule.md`](TModernWarfareHitRollRule.md)（同类深度体例、T-34 selector 表与共享统计）
- [`archive/research/WGRD-Mod-Toolkit-src/.../parameters/movement-sensors.md`](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md) §Identification rule and band tables、§Scanner configuration
- [`archive/research/rd_mod-src/development/docs/DATA_MODEL.md`](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md):89,200；[`.../modern data/SENSOR_MODEL.md`](../../../archive/research/rd_mod-src/modern%20data/SENSOR_MODEL.md) §1/§4；`XJU9_ZTZ_99A_CHI.unit.wsd:1072–1092`
- [`archive/shelved/reverse_engineering/re_rtti.txt`](../../../archive/shelved/reverse_engineering/re_rtti.txt):8684、8772–8773、8699、8797–8798、8457
- [`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md`](../../../archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md):157；`FIELD_GLOSSARY.md`:37,58–59
- [WARNO-DATA Data Dictionary](https://raw.githubusercontent.com/wiki/dreamfarer/WARNO-DATA/Data-Dictionary.md)（语义旁证，Guess）
- [Quarter To Three WGRD 帖 #313](https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/313)
- [Ground Recon Guide](https://intrepidtoad.com/pijove/articles/Ground-Recon.html)

---

**一句话交付**：`TModernWarfareScannerModuleDescriptor` 是 `Scanner` 槽的纯桥模块（27 个、3 字段、无范围数值），`VisibilityRollRule` 一字段 1:1 接到 27 条识别规则；2,229 个 owner 中 2,204 个是 AuSol、23 个 FOB、2 个 FakeTarget。T-34 链是 `#19914 → selector #20875 → module #34426 → rule #47333（base 0.13333334 / interval 15）→ #59026/#59027`，三层各被 232 单位共享，改单单位必须三层都 clone。公式、字段作用与观察者/目标侧归属均为未测项。
