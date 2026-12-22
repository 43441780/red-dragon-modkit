# TSequenceGeneratorDescriptor_Wargame · 战略 AI 序列生成器（AI 宏观行动清单）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-seqgen` · 状态 **needs_test** · 置信度 **推测**
>
> 机器可读版：[`data/modules/deep/TSequenceGeneratorDescriptor_Wargame.json`](../../../data/modules/deep/TSequenceGeneratorDescriptor_Wargame.json) · schema：`data/reports/schema_reference.json:27343–27393`
>
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B；126,019 对象 / 375 类 / 1,996 属性；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`，Build 131544）；`data/orig/WarGame3.exe.orig` 只读字符串；`archive/shelved/reverse_engineering/re_rtti.txt`。**本次未启动游戏、未改 NDF / 游戏文件、未执行测试。**

## 0. 一句话

战略 AI 的“状态 / 宏观行动清单”描述符：每个对象持有一张 GeneratorList（1–14 个 TMacroActionDescriptor_*：Capture/Attack/AirStrike/Supply/Defense/Wait/Deploy/Reco/Test），由 TIAGeneralStrategy.FirstGenerator 选中或 TIAGeneralStrategyTransition 的 Origine→Destination 切换；全库 152 个、共 1,054 项、连到 163 个不同宏对象，另有 47 个对象带成对的 FrontLineType=1 与 ForcedFrontlineRatio（0.3–1.0）。

**关键数字**：**152** 个生成器 / **3** 个声明属性 / **1,054** 个 GeneratorList 项 → **163** 个不同宏对象（193 个宏对象，10 类宏，9 类被用）；**561** 个入边槽 = FirstGenerator **41** + Origine **260** + Destination **260** → **149** 个生成器被直接引用、**3** 个 0 入边；策略图内 **137** 个（假定 Origine 门控机械可达 **129** 个）；**47** 个带 FrontLineType=1 + ForcedFrontlineRatio（0.3–1.0）。

> **先纠正一个常见误读**：`FirstGenerator` **不是本类属性**（它属于 `TIAGeneralStrategy`）；`TransitionList` 也不是。本类只有 `GeneratorList`、`FrontLineType`、`ForcedFrontlineRatio` 三个字段，全部由 `schema_reference.json:27343–27393` 与 152 个实例穷举确认。

## 1. 它是什么：对象图里的位置

```text
TIASkirmishList #119925 ···选择入口···→ 41 个 TIAGeneralStrategy（如 #119926 “AI Attack”）
   ├─ FirstGenerator ─────────────→ TSequenceGeneratorDescriptor_Wargame #119956
   │                                  GeneratorList → [ Capture #120312, Attack #120313 ×4, Deploy #120314, Supply #120315 ]
   └─ TransitionList [ #119957, #119958 ]
        #119957  Origine #119956 —Condition Phase(2)─→ Destination #120317
                   GeneratorList → [ Capture #120569, Attack #120570, AirStrike #120346, Supply #120571 ]
        #119958  Origine #120317 —Condition Wait(240)─→ Destination #120319
                   GeneratorList → [ Capture #120569, Attack #120570, Supply #120571, AirStrike #120346, Capture #120312 ]

TSequenceGeneratorDescriptor_Wargame #119956
   └─ GeneratorList → TMacroActionDescriptor_*（Capture / Attack / …）
        ├─ PoolModelList → TPoolModel → TPoolElement（兵种组成：TypePriority / Price / Nb…）
        └─ 自身参数（如 Wait.Duration、Attack.NumberOfMacro、Capture.CaptureMinPoolValue…）
```

**判断依据。** ① 字段名和类型：一个列表指向 9 个实际使用的 `TMacroActionDescriptor_*` 子类（Capture / Attack / Defense / AirStrike / Supply / Deploy / Wait / Reco / Test；Harass 存在但未用），宏对象再挂 PoolModelList 或自己的参数。② 41 个策略的 `FirstGenerator` 全指向本类、41 个策略的 `TransitionList` 所有边两端也都是本类——它是这套状态机的唯一「状态」对象。③ Steel Division: Normandy 44 的官方 Modding Manual（同厂 Eugen、同一套 IAStrat 数据模型）的 AI 节直接写：“**The AI navigates from one TSequenceGeneratorDescriptor to another depending on TIAGeneralStrategyTransition. A TSequenceGeneratorDescriptor describes the AI's priorities while it is active.**” 并说 MacroAction behavioral descriptors 在 `GameData/Gameplay/Skirmish/SkirmishMacros`，所需单位由 `TPoolModel` 描述。④ RTTI 有 `TSequenceGeneratorDescriptor` 与 `TSequenceGeneratorDescriptor_Wargame` 两个类名；EXE 的类描述串把 GeneratorList 列在基类后、FrontLineType / ForcedFrontlineRatio 列在 Wargame 后，附近还有多个 `TTreeGenerator_*`（Test / Wait / CaptureZone / GroupAerialStrike / Defense / ManageSupply / GroupReco / GroupAttackSafely …）——像是宏类对应的行为树生成器。⑤ **运行时语义没有代码级证据**：顺序/重复怎么消费、FL 字段的确切含义、Origine 是否硬门控都只能靠实验（§6 / §7）。

**邻居表**（别混）

| 类 | 实例 | 作用 | 与本类的关系 |
|---|---:|---|---|
| **`TSequenceGeneratorDescriptor_Wargame`** | **152** | 本类：AI 状态的宏观行动清单（GeneratorList）+ 可选战线两字段 | — |
| `TIAGeneralStrategy` | 41 | 通用策略：StrategyName + FirstGenerator + TransitionList | 唯一通过 `FirstGenerator` 直接指向本类的类（41 条 → 39 个生成器） |
| `TIAGeneralStrategyTransition` | 260 | 有向状态转移：Origine / Condition / Destination | 唯一通过 `Origine`/`Destination` 指向本类的类（260+260 条 → 136/103 个生成器） |
| `TMacroActionDescriptor_*` | 193（10 个子类） | 宏动作：Capture/Attack/… 的参数 + 采购池入口 | 本类 `GeneratorList` 的唯一目标类（1,054 项 → 163 个不同宏） |
| `TSequenceCondition_*` | 195 | 条件树（Compare/Phase/Wait/And/Or/Not/CmdInDeck） | 只被 TIAGeneralStrategyTransition.Condition 引用；**不在本类里** |
| `TPoolModel` / `TPoolElement` | 84 / 335 | 宏动作的采购池 / 池元素 | 经宏的 PoolModelList 三跳；`GeneratorList` 不直接指向它们 |
| `TIASkirmishList` / `TIASkirmishDescriptor` | 1 / 1 | 选择入口：solo 列表/配置 + anti-regression 测试 | 只间接指向 TIAGeneralStrategy（30 个不同策略），不直接指向本类 |
| `TIAStratModuleDescriptor` | 78 | 单位级 AI 偏好（TypeForPoolSelection / ComportementIAStrat / Fuite…） | **无任何引用边**；T-34 的 IAStratModule 是它，不是本类 |

**不是单位模块。** T-34 的 25 条模块表里没有本类：从 `Unit_T34_85M #19914` 沿 ObjectReference 递归 BFS 295 个对象，本类 / TIAGeneralStrategy* / TMacroActionDescriptor* 全 0 命中，唯一的 IAStrat 名字是 `TIAStratModuleDescriptor #34723`。这套对象（Wargame 子类）挂在遭遇战/多人模式的战略 AI 通用策略数据链上（是否用于其它模式未证），不在 `/unit` 的 T-34 链里。

## 2. 全库数据画像（只读重算）

### 2.1 声明属性：3 个，属性 id 1823 / 1870 / 1871

| # | 属性 | NDF 类型 | 填充 | 值域 / 值类型 | 含义（本档判断） |
|---:|---|---|---:|---|---|
| 1 | `GeneratorList` | List（项均为 ObjectReference → TMacroActionDescriptor_*） | 152/152（100%） | 长度 1–14；1,054 项；无空、无 null | AI 本状态的宏观行动清单；必填 |
| 2 | `FrontLineType` | Int32（RTTI: TFrontLineType 枚举） | 47/152（30.9%） | 47/47 = 1 | 战线模式；推测“强制前线”，语义未证；与下一项成对 |
| 3 | `ForcedFrontlineRatio` | Float32 | 47/152（30.9%） | 0.3 / 0.6 / 0.8 / 0.85 / 0.9 / 1.0；47/47 与 FrontLineType 共现 | “强制前线比例”；单位/基数未证 |

- **类**：class index **330**；实例 **152**，id **119956–121305**（有空洞；与策略 119926–121185、transition 119957–121330 交错）。属性 id：GeneratorList **1823**、FrontLineType **1870**、ForcedFrontlineRatio **1871**。
- **实例稀疏**：105 个只写 GeneratorList；47 个写 GeneratorList + FrontLineType + ForcedFrontlineRatio。**没有**第 4 个属性，没有 ClassNameForDebug / _ShortDatabaseName / LocalisationHash / GUID——无法按名字查找，只能按 id 或从 TIAGeneralStrategy / transition 关系进入。
- **TOPO**：151/152 是顶层对象；**#120500 是唯一 non-top**（TOPO 不含），只有 GeneratorList 14×Test，仍被 #120254.FirstGenerator 引用。
- **真值**：3 个属性的对象级填充与 `schema_reference.json` 的 used/total 完全一致（152 / 47 / 47）；在 152 个对象 × 全部属性上，没有出现未声明的属性。

### 2.2 GeneratorList 解剖：1,054 项 → 163 个宏对象

- 总项数 **1,054**；152 个列表，长度 1–14，**均值 6.93 / 中位 7 / 众数 8（31 个）**。直方图：1→2、2→1、3→4、4→12、5→21、6→25、7→28、8→31、9→10、10→7、11→6、12→2、13→1、14→2。
- 极端：长度 1 = #121102（Capture）、#121106（Attack）；长度 14 = #120500（14×Test）、#121182。无空列表。
- 85 种不同「类序」（只按宏类名，不看具体宏对象）。前 10 种覆盖 44 个列表（下表）：

| 出现次数 | 宏类序列（省略 `TMacroActionDescriptor_` 前缀） |
|---:|---|
| 8 | Capture, Attack, Attack, Supply, AirStrike, AirStrike, Wait, AirStrike |
| 5 | Defense, Capture, Supply, Defense, AirStrike, AirStrike, Wait, AirStrike |
| 4 | Capture, Capture, Capture, Deploy, Defense, Supply, Supply |
| 4 | Capture, Attack, Supply, AirStrike, Capture |
| 4 | Defense, Capture, Supply, AirStrike, Capture |
| 4 | Defense, Capture, Supply, AirStrike, Capture, Capture |
| 4 | Defense, Defense, Capture, Supply, AirStrike, AirStrike, Wait, AirStrike |
| 4 | Capture, Supply, AirStrike, Attack, AirStrike, Wait, AirStrike |
| 4 | Attack, Capture, Supply, AirStrike, Capture, AirStrike, Wait, AirStrike |
| 3 | Capture, Attack, Attack, Attack, Attack, Deploy, Supply |

**类计数 / 对象数**（152 列表合计 1,054 项；193 个宏对象）：

| 宏类 | 列表项次数 | 总对象数 | 被引用对象数 | 未用对象数 | 声明属性（简） |
|---|---:|---:|---:|---:|---|
| Capture | 266 | 50 | 42 | 8 | GenerationType, ProdProperties, PoolModelList, NumberOfMacro, CaptureType, CaptureMinPoolValue, ZoneCrossingFactor, CaptureFearValue, PoolType, CommandUnitStayStill |
| AirStrike | 246 | 19 | 19 | 0 | GenerationType, ProdProperties, PoolModelList, NumberOfMacro, TargetSelection, PoolType |
| Attack | 160 | 43 | 35 | 8 | GenerationType, ProdProperties, PoolModelList, LaunchASAP_RatioMin, RatioMax, WithdrawalFactor, NumberOfMacro, TargetSelection, MaintainForever, PoolType |
| Supply | 132 | 10 | 6 | 4 | GenerationType, ProdProperties, PoolModelList, NumberOfMacro, MaintainForever, PoolType |
| Defense | 125 | 22 | 20 | 2 | GenerationType, ProdProperties, PoolModelList, LaunchASAP_RatioMin, RatioMax, NumberOfMacro, WithdrawalFactor, MaintainForever, PoolType |
| Wait | 70 | 17 | 13 | 4 | GenerationType, Duration |
| Deploy | 33 | 13 | 10 | 3 | GenerationType, ProdProperties, PoolModelList, NumberOfMacro, PoolType |
| Test | 14 | 14 | 14 | 0 | GenerationType, ProdProperties, TestType, TargetSelection |
| Reco | 8 | 4 | 4 | 0 | GenerationType, ProdProperties, PoolModelList, NumberOfMacro, MaintainForever, MaintainDescriptor, MaxNumberOfReco |
| Harass（未用） | 0 | 1 | 0 | 1 | GenerationType, ProdProperties, PoolModelList, NumberOfMacro |

- **163 / 193** 个宏对象被引用；**30** 个未用：Attack 8、Capture 8、Supply 4、Wait 4、Deploy 3、Defense 2、Harass 1。
- **共享很重**：单对象最多被引用 **108 次**（#120569 Capture：108 个生成器各 1 次）；#120578 AirStrike 84；#120571 Supply 78；#120346 AirStrike 66（39 个生成器）；#120577 Defense 58；#120583 Wait 53（47 个生成器）；#120315 Supply 44（29 个生成器）；#120509 AirStrike 37（21 个生成器）；#120321 Capture 34（19 个生成器）；#120523 Attack 34（34 个生成器）。
- **列表内重复**：89 个列表重复引用同一宏对象，多出 **152** 个槽位。重复最多的是 #120349（12 项，重复 5 槽）、#120391（12 项，重复 5 槽）、#121108（9 项，重复 5 槽）；#119956 的 4×Attack 全部是同一个 #120313。**不要按“类序”去重或排序**。
- **只在 #120500 出现**：14 个 Test 宏对象（#120639–#120652）全在这一个列表；Harass 从未出现；Reco 只出现在 8 个列表。
- **位置统计（只作观察，不是规则）**：首项类分布：Capture 64、Defense 48、Deploy 18、Attack 15、AirStrike 6、Test 1；尾项：AirStrike 61、Supply 32、Capture 29、Attack 12、Defense 8、Reco 5、Wait 4、Test 1。平均相对位置：Capture 0.45、Attack 0.48、Defense 0.40、Deploy 0.38、Supply 0.67、AirStrike 0.75、Wait 0.78、Reco 0.86。**像是“开局占领/部署/防御 → Supply/AirStrike/Wait”的模板，但只是分布，不应外推成硬约束。**

### 2.3 FrontLineType / ForcedFrontlineRatio：47 个成对出现

- 47/152 有值；**47/47 两字段同时有**，105/105 同时缺，没有只写一个的实例。FrontLineType 全部等于 **1**；ForcedFrontlineRatio 只有 6 个值：

| ForcedFrontlineRatio | 个数 | 生成器 id |
|---:|---:|---|
| 0.3 | 5 | 120353, 120395, 120435, 121113, 121140 |
| 0.6 | 28 | 120327, 120340, 120351, 120357, 120365, 120375, 120385, 120393, 120397, 120405, 120407, 120415, 120425, 120433, 120437, 120459, 120502, 120543, 120557, 121022, 121040, 121078, 121085, 121092, 121109, 121112, 121152, 121182 |
| 0.8 | 5 | 120359, 120367, 120399, 120439, 120504 |
| 0.85 | 2 | 121165, 121166 |
| 0.9 | 1 | 121042 |
| 1.0 | 6 | 120348, 120349, 120391, 120431, 121108, 121110 |

- **分布与使用**：47 个里 41 个在策略图内，若假定 Origine 门控则 38 个可达；41 个策略中 **27** 个用到至少一个 FL 生成器。6 个 FL 生成器不在任何策略图：121078、121085、121092、121109、121112、121113。
- **相关性（不是因果）**：FL 生成器平均 **8.45** 项 vs 非 FL **6.26** 项；每生成器平均 AirStrike 2.55 vs 1.20、Attack 1.83 vs 0.70、Wait 1.06 vs 0.19、Defense 0.51 vs 0.96、Deploy 0.04 vs 0.30、Capture 1.70 vs 1.77、Supply 0.74 vs 0.92。看起来更像“进攻型阶段启用”，但没有文档/实测。
- **未知**：1 的枚举成员名、0/2 是否存在、缺省行为、ratio 的基数与单位均未证；RTTI 里只有 `TFrontLineType` 类型名，没有成员名。

### 2.4 入边 / 出边：只来自 FirstGenerator 与 Transition 的两端

| 来源属性 | 槽位 | 不同生成器 | 说明 |
|---|---:|---:|---|
| `TIAGeneralStrategy.FirstGenerator` | 41 | 39 | 41/41 策略都有；#120290→(119952,119953)、#120305→(119954,119955) 各被 2 个策略共用 |
| `TIAGeneralStrategyTransition.Origine` | 260 | 136 | 全 260 条 transition（含 50 条孤儿）；最大出边 #120546 9、#120543 8、#120549 7、#121281 6、#120557/#120560 5 |
| `TIAGeneralStrategyTransition.Destination` | 260 | 103 | 最大入边 #120335 52、#120543 9、#120546 8、#121281 6、#120325/#120373/#120413/#120457/#120528/#120548/#120557/#120561 各 5 |
| **合计** | **561** | **149** | 全库扫描（126,019 对象 × 全部属性，递归 List/Map/MapList）只有这三种来源；**无其它类/属性**；**3 个 0 入边**：121109、121112、121113 |

**出边**：只有 `GeneratorList` 的 1,054 项 → `TMacroActionDescriptor_*`；无标量/字符串/本地化字段；1,054 项全部能解析到存在的对象。

**策略图统计**（把 41 个策略的 FirstGenerator 和 TransitionList 当节点/边）：

| 指标 | 值 |
|---|---:|
| TIAGeneralStrategy 总数 | 41 |
| 有 TransitionList 的策略 | 40（#120254 无） |
| TransitionList 槽位 / 不同 transition | 221 槽 / 210 条（199×1 + 11×2） |
| 全库 transition（含孤儿） | 260（其中 50 条 0 入边） |
| FirstGenerator 槽位 / 不同生成器 | 41 / 39 |
| 全部 260 条 transition 的 Origine / Destination / 并集 | 136 / 103 / 148 |
| 全部 transition 端点 ∪ FirstGenerator | 149（仅 #120500 是只出现于 FirstGenerator 的） |
| 只算策略列表内 210 条边：Origine / Destination / 并集 | 121 / 95 / 135 |
| 策略图内生成器（边端点 ∪ FirstGenerator） | **137** |
| 若 Origine 是门控：从 FirstGenerator 可达的生成器并集 | **129** |
| 只在策略图的不可达边出现（若门控） | 8：120349, 120351, 120353, 120381, 120421, 120547, 120549, 120561 |
| 只在孤儿 transition 出现 / 全库 0 入边 / 从不在策略图 | 12 / 3 / 15 |

**角色分类**（152 个生成器，以策略图为准）：Origin 与 Destination 都出现 **81**；只 Origine **40**；只 Destination **14**；只有 FirstGenerator 角色 **2**（#120500、#121071）；不在策略图 **15**。按被多少策略使用：0 个 15、1 个 123、2 个 12、3 个 1、11 个 1。

**注意可达性的口径**：上表的“137 / 129”不同——137 = 出现在某个策略的 FirstGenerator 或其 TransitionList 的边端点（不管边本身是否从 FirstGenerator 可达）；129 = 假定 Origine 是当前状态门控、从 FirstGenerator 沿各策略自己的边做 BFS 的可达并集。若 Origine 不是门控，8 个不可达的也应有作用；若 Origine 是门控，则原版有 15 条列表内边（6 个策略）不可达（见 TIAGeneralStrategyTransition 深档 §2.5 / IAGST-T2）。

### 2.5 共享：改之前先看影响半径

**被多个策略使用的生成器（14 个）**：

| 生成器 | 项数 | FL | 策略数 | 策略 id（括号内可解析名） |
|---|---:|---|---:|---|
| **120335** | 8 | - | 11 | 119927 AI Defense Progressive；119930 AI alamo；119931 AI Attack；119932 AI Defense Progressive；119935 AI alamo；119936 AI Attack；119937 AI Defense Progressive；119940 AI alamo；119942 AI Defense Progressive；119949 AI Attack；121036 AI Defense |
| **120333** | 6 | - | 3 | 119927 AI Defense Progressive；119932 AI Defense Progressive；119937 AI Defense Progressive |
| **119956** | 7 | - | 2 | 119926 AI Attack；121070 |
| **120290** | 8 | - | 2 | 119952 AI Defense Progressive；119953 AI Defense Progressive |
| **120305** | 6 | - | 2 | 119954 AI Defense Progressive；119955 AI Defense Progressive |
| **120317** | 4 | - | 2 | 119926 AI Attack；121070 |
| **120319** | 5 | - | 2 | 119926 AI Attack；121070 |
| **120348** | 9 | 1.0 | 2 | 119929 AI Rush；121121 Turtle AI |
| **120492** | 9 | - | 2 | 119946 AI Attack；119947 AI Attack |
| **120495** | 6 | - | 2 | 119946 AI Attack；119947 AI Attack |
| **120543** | 6 | 0.6 | 2 | 119952 AI Defense Progressive；119953 AI Defense Progressive |
| **120546** | 5 | - | 2 | 119952 AI Defense Progressive；119953 AI Defense Progressive |
| **120557** | 6 | 0.6 | 2 | 119954 AI Defense Progressive；119955 AI Defense Progressive |
| **120560** | 6 | - | 2 | 119954 AI Defense Progressive；119955 AI Defense Progressive |

**#120335**（最热）：8 项 `Defense,Capture,Supply,Defense,AirStrike,AirStrike,Wait,AirStrike`；被 11 个策略使用；全 260 条 transition 中有 **52** 条 Destination（其中 37 条属于策略列表里的 210 条）。**#120333** 被 3 个策略使用；12 个生成器各被 2 个策略使用。`#120290` / `#120305` 各是 2 个策略的 FirstGenerator。

**宏对象共享**：163/193 个被引用的宏对象里，单对象最多引用 108 次（#120569 Capture，108 个生成器各 1 次）；前 16 名：

| 宏对象 | 类 | 被列表引用次数 | 出现在多少个生成器 |
|---:|---|---:|---:|
| #120569 | Capture | 108 | 108 |
| #120578 | AirStrike | 84 | 84 |
| #120571 | Supply | 78 | 78 |
| #120346 | AirStrike | 66 | 39 |
| #120577 | Defense | 58 | 58 |
| #120583 | Wait | 53 | 47 |
| #120315 | Supply | 44 | 29 |
| #120509 | AirStrike | 37 | 21 |
| #120321 | Capture | 34 | 19 |
| #120523 | Attack | 34 | 34 |
| #120584 | AirStrike | 31 | 16 |
| #120345 | Attack | 30 | 18 |
| #120322 | Deploy | 23 | 23 |
| #120570 | Attack | 19 | 19 |
| #120320 | Capture | 18 | 14 |
| #120594 | Defense | 18 | 9 |

生成器本身只有 14 个被多策略共享，**宏对象共享更广**；改 `GeneratorList` 的引用不一定要克隆宏，但改宏的字段（NumberOfMacro / PoolModelList / Duration 等）必须先克隆宏，并继续处理 #120569 这类被 100+ 生成器引用的对象。

## 3. 每个声明属性（key_fields 摘要）

### 3.1 `GeneratorList` — 宏观行动清单（List → TMacroActionDescriptor_*，152/152）

- **含义**：该生成器激活时交给 AI 的宏观行动描述符清单（List 有顺序，运行时是否按该顺序依次执行未证）。项指向 TMacroActionDescriptor_*：Capture / Attack / Defense / AirStrike / Supply / Deploy / Wait / Reco / Test（Harass 存在但未用）。
- **典型**：1,054 项；长度 1–14（均值 6.93、中位 7、众数 8：31 个）；Capture 266、AirStrike 246、Attack 160、Supply 132、Defense 125、Wait 70、Deploy 33、Test 14、Reco 8；85 种类序，首名 `Capture,Attack,Attack,Supply,AirStrike,AirStrike,Wait,AirStrike` ×8；163 个不同宏对象（单对象最多 108 次）；89 个列表含重复宏对象（多出 152 槽）。
- **怎么改**：唯一必填属性。克隆 generator 后可直接改 List：换序、增删、重复；复用未改的宏对象不需要克隆。要改宏内部字段（NumberOfMacro、Duration、PoolModelList、TargetSelection…）先克隆宏，并深克隆它引用的 TPoolModel / TPoolElement。不要填本类、条件或池；不要默认排序/去重。原版没有空列表，新长度/类序属未测行为。

### 3.2 `FrontLineType` — 战线模式（Int32 / TFrontLineType，47/152）

- **含义**：该生成器激活时的战线模式枚举。47 个有值且全为 **1**；105 个不写。1 的枚举名/语义没有文档（推测和“强制/指定前线”有关）；总与 ForcedFrontlineRatio 成对出现。
- **典型**：47/152（30.9%），全部 = 1（0/2 等无样本）；41 个在策略图、38 个假设门控可达；27/41 个策略用到 FL 生成器；6 个 FL 生成器完全不在策略图。
- **怎么改**：照抄 donor 的成对值（1 + ratio），或两个字段一起不写；不要只写一个，不要自造枚举。FL 生成器平均更长、AirStrike/Attack/Wait 更多——只是相关性。

### 3.3 `ForcedFrontlineRatio` — 强制前线比例（Float32，47/152）

- **含义**：“强制前线比例”；推测表示该状态激活时多大比例的部队被强制分配到前线。单位/基数/是否百分比未证。缺省（105 个）行为未测。
- **典型**：47 个有值且 47/47 与 FrontLineType=1 共现；0.6×28、1.0×6、0.3×5、0.8×5、0.85×2、0.9×1。Float32 存储值：0.6 → 0.6000000238418579、0.3 → 0.30000001192092896、0.8 → 0.800000011920929、0.85 → 0.8500000238418579、0.9 → 0.8999999761581421。
- **怎么改**：只选观测集合里的 6 个值，首选 0.6。与 FrontLineType=1 一起改/一起删；不要只改一个或写 0 / 0.5 / 1.2 等未出现值；Float32 不是百分比整数。想验证语义用 SGEN-T3。

## 4. 典型样本（全值）

**AI Attack #119926 的最短链（#119956 → #120317 → #120319）**

| 生成器 | 长度 | GeneratorList（类×次数） | FL |
|---|---:|---|---|
| **#119956** | 7 | Capture, Attack×4, Deploy, Supply | - |
| **#120317** | 4 | Capture, Attack, AirStrike, Supply | - |
| **#120319** | 5 | Capture, Attack, Supply, AirStrike, Capture | - |

- #119956：`#119926` 的 FirstGenerator，也被 `#121070` 用；入边 First 1、Origine 2、Destination 0。宏对象：[120312 Capture, 120313 Attack, 120313 Attack, 120313 Attack, 120313 Attack, 120314 Deploy, 120315 Supply]。
- #120317：`#119957.Destination`（Phase(2) 之后），4 项 [120569 Capture, 120570 Attack, 120346 AirStrike, 120571 Supply]。
- #120319：`#119958.Destination`（Wait(240) 之后），5 项 [120569 Capture, 120570 Attack, 120571 Supply, 120346 AirStrike, 120312 Capture]。

**其他代表样本**

| 生成器 | 备注 | 长度 | GeneratorList | FL / ratio | First/O/D（全库） |
|---|---|---:|---|---|---|
| **#120335** | 最热共享状态：11 个策略共用；全库 52 条 Destination（策略列表内 37 条） | 8 | Defense, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike | - | 0/0/52 |
| **#120375** | 带战线强制：FrontLineType=1, ForcedFrontlineRatio=0.6；7 项含 2×AirStrike | 7 | Capture×2, Defense, Supply, AirStrike×2, Attack | 0.6 | 0/2/1 |
| **#120543** | 两策略共用（119952/119953），FL=1 ratio=0.6；6 项，3×Attack + 2×AirStrike | 6 | Capture, AirStrike, Attack×3, AirStrike | 0.6 | 0/8/9 |
| **#121071** | #121070 的 FirstGenerator（与 #119956 只差一个 Reco）；图内仅 FirstGenerator | 8 | Capture, Attack×4, Reco, Deploy, Supply | - | 1/1/0 |
| **#120500** | 唯一非 TOPO；#120254（anti-regression test）的 FirstGenerator；14×Test | 14 | Test×14 | - | 1/0/0 |
| **#121108** | Turtle AI 的 FL 生成器（FL=1, ratio=1.0，9 项，Deploy 开头，重复 Defense/Supply） | 9 | Deploy, Capture×4, Defense, Supply, Defense, Supply | 1.0 | 1/1/0 |
| **#121102** | 最短列表之一：1 项 Capture（AI Defense 的开场） | 1 | Capture | - | 1/1/0 |
| **#121106** | 最短列表之一：1 项 Attack（AI Defense 的后续状态） | 1 | Attack | - | 0/0/1 |

- #120335 的 8 项实际是 [120577 Defense, 120569 Capture, 120571 Supply, 120336 Defense, 120578 AirStrike, 120509 AirStrike, 120583 Wait, 120509 AirStrike]：同一类可以来自两个不同宏对象（AirStrike 用了 120578 与 120509），类序不等于对象序列。
- #120375 = [120580 Capture, 120569 Capture, 120577 Defense, 120571 Supply, 120578 AirStrike, 120346 AirStrike, 120510 Attack]；#120543 = [120569 Capture, 120578 AirStrike, 120570 Attack, 120539 Attack, 120669 Attack, 120670 AirStrike]；#121071 = [120312 Capture, 120313 Attack ×4, 120490 Reco, 120314 Deploy, 120315 Supply]。
- #120500 = [120639..120652 各一个 Test]（14 个 Test 宏对象全在这里），是唯一 non-top；它是 #120254（TIASkirmishDescriptor #119948.GeneralStrategy 的 anti-regression 测试策略，0 transition）的 FirstGenerator。
- #121108 = Turtle AI 的 FL=1/ratio=1.0 样本（9 项：Deploy, Capture×4, Defense, Supply, Defense, Supply）；#121102 = [Capture] 与 #121106 = [Attack] 是最短列表。
- 其他 FL 样本：#120348（AI Rush / Turtle AI 共用，FL=1.0，9 项，Attack×2+AirStrike×2+Wait）；#120543（119952/119953 两个策略共用，0.6）；#120375（119932 的攻势分支，0.6）。完整 152 行见附录 A 与 JSON `instances`。

## 5. 怎么改（操作手册）

1. **进入**：表编辑器 → `TIAGeneralStrategy`（41 个；#119926 AI Attack、#119932 AI Defense Progressive 等）→ 它的 `FirstGenerator`，或 `TransitionList` 里 transition 的 `Origine` / `Destination`。本类没有名字，只能按 id 或关系找；**不要从 `/unit` 的 T-34 找**（0 命中）。
2. **定策略/模板**：最短完整链 = #119926/#119956/#120317/#120319；防守回退 = #120335（11 个策略共享）；带战线 = #120375 或 #120543（FL=1, 0.6）；带 Reco = #121071；测试 = #120500（14×Test，non-top）。只想要“一个状态”就从对应 donor 克隆 generator。
3. **克隆顺序**（共享很重，不能只改原对象）：`TIAGeneralStrategy` → 要改的 `TIAGeneralStrategyTransition`（`Condition` 根与整棵树一起克隆）→ 要改的 `TSequenceGeneratorDescriptor_Wargame` → `GeneratorList` 里要改的 `TMacroActionDescriptor_*`（并继续克隆 `PoolModelList → TPoolModel → TPoolElement`）。只把克隆 strategy 的 `FirstGenerator`，或克隆 transition 的 `Origine` / `Destination` 改到新 generator id；原版对象不动。
4. **填 GeneratorList**：保持 `List<ObjectReference>` 形状和非空；项只能是 `TMacroActionDescriptor_*`；可换序/增删/重复；未改字段的宏对象可直接复用；改宏参数才需克隆宏。原版长度 1–14，9 类用到的宏；Harass 未用。不要填 generator / condition / pool。
5. **可选 FL 两字段**：要么一起写 `FrontLineType=1` + `ForcedFrontlineRatio`（只从 0.3/0.6/0.8/0.85/0.9/1.0 选，最热 0.6），要么两个都不写。原版 47/47 共现、105/105 共缺；没有单写样本。不要写 0/2 等未出现枚举或 no-op ratio。
6. **让它生效**：如果改的是 `FirstGenerator`，保留一条从它的 Phase(2) 转移在 TransitionList 里（38/40 策略如此；#121070 是反例）；如果改的是边 `Destination`，确认该边的 `Condition` 真正可达。新策略/新入口要在 `TIASkirmishList #119925` 的 `IAStrategyListForSoloCampaign` / `IAStrategyConfiguration` 里换槽（按 EXE 调试串，脚本按导出的 TIAGeneralStrategy 对象名/索引找）；`StrategyName` 只是本地化 hash，不负责选择。
7. **校验与测试**：静态检查——所有 `GeneratorList` 项是宏、非空、指向非共享的克隆链；策略图里新 generator 至少有一条可达入口；FL 两字段成对；新对象 class index 330 且只带 3 个属性。再做 AI 对 AI 对照（§6）。在没做之前，不宣称某种顺序/FL 值有特定行为。

```text
要改的状态（示例：AI Attack #119926 的 FirstGenerator）
  TIAGeneralStrategy #119926（克隆 → new_strategy）
    ├─ FirstGenerator ──→ new_generator（克隆自 #119956，改过 GeneratorList / FL）
    │                        └─ GeneratorList → 克隆要改的宏对象（如 120313 Attack → new_attack）
    │                                            └─ PoolModelList → 克隆 TPoolModel → 克隆 TPoolElement
    └─ TransitionList → 克隆要改的 transition → 克隆它的 Condition 树；Destination 指 new_generator2
  最后：把 new_strategy 放进 TIASkirmishList #119925 的 solo/配置槽（或使用既有策略槽）。
```

## 6. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

### SGEN-T1 `SGEN-T1-generatorlist-order` — `not_run`

GeneratorList 是否按顺序消费。用 solo campaign 入口把 #119926（AI Attack）的克隆放入策略槽。A=原版；B=克隆 FirstGenerator #119956 并把它的 GeneratorList 整体反转；C=把末尾 Deploy,Supply 移到最前；D=只保留第 1 项 Capture。同地图、同难度、同种子 AI 对 AI 每档≥3 局，记录前 5 分钟购买/占领/空袭/等待行为序列及进入 #120317 的时点。判读：B/C 的前期行为随次序改变→有序；D 只剩 Capture 行为→可截断；都无差异→不是顺序消费或另有选择逻辑。

**结果**：not_run（未启动游戏；按 DEEP_PLAN §2 由 lead 的统一测试通道执行）。

### SGEN-T2 `SGEN-T2-repeat-and-macro-params` — `not_run`

#119956 的 GeneratorList 有 4 个相同 #120313 Attack。A=原版；B=克隆 #119956，把 4 个 #120313 缩成 1 个；C=把 4 个全部换成另一个 Attack 对象 #120570（同类、参数不同）；D=把 4 个换成 4 个不同 Attack 对象。记录开局进攻/空袭的节奏、规模、进入 #120317 的时点。判读：B 的进攻次数/持续时间改变→重复项是次数；C/D 与 A 有差异→宏对象内部参数被消费（不只看类）；无差异→重复/参数只作权重或被忽略。

**结果**：not_run（未启动游戏）。

### SGEN-T3 `SGEN-T3-frontline-ratio` — `not_run`

FrontLineType=1 + ForcedFrontlineRatio 是否“强制前线比例”。克隆 #119926 并用它的 FirstGenerator #119956。A=原版（无 FL 字段）；B=克隆并加 FrontLineType=1, ForcedFrontlineRatio=0.6；C=加 1, 1.0；D=加 1, 0.3；E=克隆 #120375（原版 1/0.6）把两字段一起删。同图同难度同种子，每 60s 记录 AI 单位的前线比例/距前线距离与总体行为。另做只写 FrontLineType 不写 ratio、只写 ratio 不写 FrontLineType 的加载测试。判读：前线比例随 ratio 0.3→0.6→1.0 上升→“比例”成立；E 放开→字段确实被消费；无差异→字段未生效或语义不同；单写报错→两字段必须成对。

**结果**：not_run（未启动游戏）。

### SGEN-T4 `SGEN-T4-shared-generator-clone` — `not_run`

共享生成器 #120335 的克隆隔离。#120335 被 11 个策略引用，全库 52 条 Destination（策略列表内 37 条，共用它的 11 个策略见 JSON sharing.most_shared_generator）。A=原版 #119932（AI Defense Progressive）；B=克隆 #119932、克隆 #120335 并把克隆的 GeneratorList 只留 Defense，再把克隆策略里指向 #120335 的 Destination 改为克隆；C=不改策略、直接在独立 mod 原位改 #120335。用 #119932 与 #119927 两条 solo 可选策略对局，观察回退到防守状态时的行为。判读：B 只改变 #119932、C 同时改变 #119927→共享半径确认（必须深克隆）；B 也无变化→原版引用或入口另有规则。

**结果**：not_run（未启动游戏）。

### SGEN-T5 `SGEN-T5-macro-class-swap-and-harass` — `not_run`

未用/少用宏类是否可被泛型消费：Harass #120995 存在但 0 引用、Test 14 个只在 #120500、Reco 只在 8 个列表。A=#119926 原版；B=克隆 #119956 把第一个 Capture 换成 Harass #120995；C=换成 Reco #120490；D=换成 Test #120639；E=换成 Wait #120583。记录是否正常开局、是否报错、是否出现相应动作。判读：任一可运行→宏类按泛型分发；某个卡死/报错→存在可用类白名单；都无差异→这一类被忽略或不是从 GeneratorList 直接触发。

**结果**：not_run（未启动游戏）。

### SGEN-T6 `SGEN-T6-nontop-test-120500` — `not_run`

#120500（唯一非 TOPO）与 #120254（TIASkirmishDescriptor #119948.GeneralStrategy 的 anti-regression 测试策略，0 transition、FirstGenerator #120500、14×Test）。A=原版；B=把 #120500.GeneratorList 截成 1 个 Test；C=把它改成 14 个 Capture 的克隆；D=把 FirstGenerator 换成一个普通 top 生成器克隆。走 IATestAntiRegressionDescriptor 路径（若入口不可走，则只做加载/编辑器校验并记录）。判读：B/C 有可观察差异→#120500 确实被消费；D 加载失败或找不到→非 TOPO 对象可能不被脚本/导出看见；A 与 B/C 都无差异→测试策略可能不走真实 AI 流程。

**结果**：not_run（未启动游戏）。

## 7. 未解 / 待验证（open_questions）

- GeneratorList 的运行时语义：是严格按序依次执行的脚本、每轮重新评估的优先级列表，还是带权/带计数的候选？官方 SD44 手册用 priorities，类名却是 SequenceGeneratorDescriptor；同顺序下不同长度/重复的影响只能实测（SGEN-T1/T2）。
- GeneratorList 中同一宏对象的重复（89 个列表、多 152 槽；#119956 有 4 个 #120313 Attack）究竟表示次数、权重、并发还是循环。
- 一个宏项“完成”的判定：是执行一次后立刻下一项、等条件（等待/占领/补给完成）后再推进，还是所有项并行？GeneratorList 本身没有延迟/条件/权重字段。
- FrontLineType=1 的枚举成员名与语义；0/2 等其它值是否存在；缺省（105 个无字段）默认是什么；它是否就是“强制前线”。RTTI 只有 TFrontLineType 类型名，无成员名。
- ForcedFrontlineRatio 的单位/基数：是全军比例、某类兵种比例、还是对前线的距离/数量因子？0.3–1.0 是否是完整范围？是否一个字段就能生效？只写一个属性会加载失败吗？（SGEN-T3）
- 为什么带 FL 的生成器在类别分布上更像“进攻型”（AirStrike/Attack/Wait 更多、Defense 更少）？是设计意图（进攻阶段强制推前线）还是长度/模板混杂的巧合？
- 非 TOPO 的唯一对象 #120500（14×Test）能否被引擎加载？TOPO/EXPORT 的确切含义是什么？只列顶层对象的脚本/工具是否会漏掉它？它只被 #120254（TIASkirmishDescriptor 的 anti-regression 策略）引用。
- 3 个全库 0 入边生成器（121109,121112,121113）与 12 个仅孤儿 transition 端点生成器为何保留？另有 8 个仅在（Origine 门控下）不可达边上的生成器是否有实际作用？它们合计 23 个“非机械可达”：是旧版本/未来内容/未打包，还是引擎还会按其它路径消费？
- Harass #120995 存在但 0 引用；30 个未用宏（Attack 8、Capture 8、Supply 4、Wait 4、Deploy 3、Defense 2、Harass 1）是废弃原型还是可供 modder 使用？把 Harass/Test/Reco 等未用类放进 GeneratorList 会被泛型执行吗（SGEN-T5）？
- TSequenceGeneratorDescriptor_Wargame 的“Wargame”后缀相对 RTTI 基类 TSequenceGeneratorDescriptor 的含义（GeneratorList 在 EXE 类描述串里跟在基类名后）：是否仅用于 skirmish/Wargame 模式，Army General 另有一套？本 NDF 只有 Wargame 子类实例。
- 本类与 TMacroActionDescriptor_* 的边界：宏对象内部字段（GenerationType、NumberOfMacro、ProdProperties、PoolModelList、TargetSelection、WithdrawalFactor、MaintainForever 等）如何被消费、其对 TPoolModel/TPoolElement 的引用如何选择实际单位（相邻类深档仍未全量做完）。
- 为什么 152 个生成器只有 47 个带 FL 两字段、为什么 ratio 是 0.3–1.0 的 6 个离散值、为什么 FL 生成器平均更长；没有数据说明是手工配置还是工具生成。
- 共享第一生成器 120290→(119952,119953) 与 120305→(119954,119955)：两策略共用同一初始清单但 TransitionList 不同，引擎会不会把两个策略的边混在一起（全局 generator 索引 vs strategy 内局部索引）？
- GeneratorList 的 85 种类序里，类序相同但宏对象 id 不同（参数可能不同）的列表是否行为完全一致？引擎是按类分派还是按对象字段；更改宏对象的一个字段会只影响引用它的列表吗（在克隆的前提下）？
- 6 个策略的 StrategyName hash 未解析（119951、121068、120254、121070、121169、121185，对应 5 个 hash；us 字典只解析出 35/41）；其中 121070 的 TransitionList 抄自 119926，但 FirstGenerator=121071 不是任何列表内边的 Origine：引擎按 Origine 门控时它是死列表吗？
- 47 个 FL 中 41 在策略图、38 机械可达（假设 Origine 门控）；带 FL 的 6 个未用生成器（121078,121085,121092,121109,121112,121113）是否有隐藏的 0 入边之外的注册路径？

## 8. 证据与来源

### 8.1 关键证据

- 数据基准：data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6B829A65…C2C8）；core/ndf.py 全量只读解析 126,019 对象 / 375 类 / 1,996 属性。本类 class index 330；152 个实例 id 119956–121305（有空洞）；151 个 top、唯一 non-top #120500。
- schema_reference.json:27343–27393 › TSequenceGeneratorDescriptor_Wargame：objects=152；props 3 条 GeneratorList（used 152, fill 1.0）、ForcedFrontlineRatio（47, 0.309）、FrontLineType（47, 0.309）；与本次重算一致。NDF 属性 id 1823 / 1870 / 1871；实例上没有任何第 4 个属性，也没有名字/调试/本地化字段。
- 全库 ObjectReference 递归扫描（126,019 个对象 × 全部属性，含 List / Map / MapList）：指向本类的槽位恰 561 = TIAGeneralStrategy.FirstGenerator 41 + TIAGeneralStrategyTransition.Origine 260 + Destination 260；无任何其它类/属性来源。覆盖 149 个不同生成器，3 个 0 入边（121109, 121112, 121113）。
- GeneratorList：152/152 有值，共 1,054 项；长度分布 1:2, 2:1, 3:4, 4:12, 5:21, 6:25, 7:28, 8:31, 9:10, 10:7, 11:6, 12:2, 13:1, 14:2（均值 6.93、中位 7、众数 8）。最短 1 项（121102 Capture、121106 Attack），最长 14 项（120500 14×Test、121182 14 项）。
- GeneratorList 类计数：Capture 266、AirStrike 246、Attack 160、Supply 132、Defense 125、Wait 70、Deploy 33、Test 14、Reco 8（合计 1,054）；Harass 0。85 种不同类序；最多是 Capture,Attack,Attack,Supply,AirStrike,AirStrike,Wait,AirStrike（8 个列表）。163 个不同宏对象被引用（共 193 个；30 个未用）；单个对象最多 108 次（#120569 Capture）；89 个列表含重复宏对象（多出 152 槽）。
- FrontLineType + ForcedFrontlineRatio：47/152 有值且 47/47 共现；FrontLineType 全 1；ForcedFrontlineRatio 0.6×28、1.0×6、0.3×5、0.8×5、0.85×2、0.9×1（Float32；0.6 存为 0.6000000238418579）。带 FL 的 47 个中 41 个在策略图（27 个策略含 FL 生成器）；若 Origine 门控，可达 38 个；6 个 FL 生成器完全不在策略图（见 frontline 节）。
- 策略图（把 41 个 TIAGeneralStrategy 的 FirstGenerator 和 TransitionList 当节点/边）：TransitionList 共 221 槽 → 210 条不同 transition（40 个策略有列表；#120254 无）；另有 50 条 0 入边 transition；全库 260 条。FirstGenerator 41 条 → 39 个不同生成器（120290、120305 各 2 次）。全 260 条 transition 的端点：Origine 136 个、Destination 103 个、并集 148 个；加 FirstGenerator 后全库共 149 个生成器被引用。只用 TransitionList 已收录的 210 条边：端点并集 135 个；加 FirstGenerator 后 137 个（= 策略图内生成器）。
- 可达性（假定 Origine 为当前状态门控）：从每个策略的 FirstGenerator 只沿它自己的 TransitionList 做 BFS，可达生成器并集 129 个；137 个“在策略图里”的生成器有 8 个只因不可达边出现（120349, 120351, 120353, 120381, 120421, 120547, 120549, 120561）；另有 15 个完全不在任何策略图（12 孤儿-only + 3 零入边）。Origine 是否门控尚未实测（IAGST-T2）。
- 共享：120335 被 11 个策略图引用，全库 52 条 Destination（策略列表内 37 条），GeneratorList 8 项；120333 3 个策略；另 12 个生成器各 2 个策略（完整列表见 relations.sharing）；120290 / 120305 各是 2 个策略 FirstGenerator。宏对象共享更重（见上）。
- 非 TOPO 的 #120500：14 项全部是 TMacroActionDescriptor_Test（14 个 Test 宏对象都只出现在这一个列表），是 #120254 的 FirstGenerator；#120254 是 TIASkirmishDescriptor #119948.GeneralStrategy 的 anti-regression 测试策略（0 transition）。#120500 无 transition 入边。
- T-34 隔离：从 Unit_T34_85M #19914 沿 ObjectReference 递归 BFS 295 个对象，只命中 1 个 TIAStratModuleDescriptor（#34723，经 selector #21184）；TSequence* / TIAGeneralStrategy* / TIAGeneralStrategyTransition / TMacroActionDescriptor_* 均 0 命中。
- RTTI（archive/shelved/reverse_engineering/re_rtti.txt）：L12058–12059 TSequenceGeneratorDescriptor_Wargame 与基类 TSequenceGeneratorDescriptor；L11938–11939、L12110 TFrontLineType 属性 traits；L12145–12155 TMacroActionDescriptor 的 evector/refptr traits 与属性字段；L12130 TIAGeneralStrategy 的 FirstGenerator 字段 trait；L12132 TransitionList；L12005 TMacroActionDescriptor_Wargame、L12029 Capture、L12025 Attack……（每个宏类周围都有 TTreeGenerator_*，如 TTreeGenerator_CaptureZone、TTreeGenerator_Test、TTreeGenerator_Wait）。
- EXE 只读字符串（data/orig/WarGame3.exe.orig，30,103,040 B，SHA-256 FE70E785…ECDE）：0x15f499c 起 TSequenceGeneratorDescriptor_Wargame / FrontLineType / ForcedFrontlineRatio；0x15f627c GeneratorList（紧邻 TSequenceGeneratorDescriptor 基类与 TSequenceCondition_*）；0x15f58e0 FirstGenerator；0x15f58f0 TransitionList。未反汇编执行，未启动游戏。
- 社区资料：Eugen Systems 的 Steel Division: Normandy 44 Modding Manual 的 AI 节（仅 web_search 索引摘要，未能取得 PDF 正文）：按索引摘要的说明，AI 会依据 `TIAGeneralStrategyTransition` 在不同 `TSequenceGeneratorDescriptor` 之间切换，而一个 `TSequenceGeneratorDescriptor` 描述 AI 处于该状态时的优先级清单。→ 支持“状态 + active 时优先级清单”的解释；原 PDF URL 直接 web_fetch 返回 404（仅索引摘录）。WGRD 本地 WGRD-Mod-Toolkit 的 parameters/*.md 与 rd_mod-src 的 development/docs/*.md 搜 SequenceGenerator / GeneratorList / FirstGenerator / GeneralStrategy / FrontLineType 全 0 命中；WGRD modding wiki 与 Steam 帖只谈 unit IAStrat，未涉及本类。
- 交叉深档：docs/modules/deep/TIAGeneralStrategyTransition.md §2.4–2.5 / §5（152 生成器、1,054 项、85 类序、137 在策略图、15 不在、3 零入边、47 FL、120335 被 11 策略）与本档重算一致；TPoolElement.md §2（1,054 项 → 163 宏；108 带池宏中 86 被 generator 用）一致；TIAStratModuleDescriptor.json 的 78 个对象 0 引用本类。

### 8.2 来源清单

- docs/modules/DEEP_PLAN.md §2（L27–L47 深度档案格式）与 §3（子 Agent 只读边界）
- docs/modules/DEEP_QA.md（14 个必填键、key_fields 必须覆盖全部声明属性、tests 全 not_run）
- data/reports/schema_reference.json:27343–27393（TSequenceGeneratorDescriptor_Wargame：152 对象 / 3 属性 / fill 152, 47, 47）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8；126,019 对象 / 375 类 / 1,996 属性；只读 core/ndf.py 全量解析）
- docs/UNIT_SCHEMA.md:324（TSequenceGeneratorDescriptor_Wargame 152 / 3 属性）
- docs/modules/deep/TIAGeneralStrategyTransition.md §2.4–2.5（L177–214，生成器上下文/图结构）、§5（共享）、附录 A（41 策略表）；同名 JSON 的 generator_context / relations.graph_stats
- docs/modules/deep/TPoolElement.md §2（L38–67，上游 GeneratorList → 宏 → TPoolModel → TPoolElement 的连接与计数）；TPoolElement.json
- docs/modules/deep/TIAStratModuleDescriptor.json（单位级 IAStrat 78 个；与本类 0 引用）
- docs/UNIT_AUTHORING_GUIDE.md §1.3–1.4（L75–94 四条硬规则与标识）、§4.2–4.4（L420–487 克隆与深克隆）
- docs/NDF_DATA_GRAMMAR.md §1.2–1.4（L39–86，对象/值类型/硬规则）
- docs/modules/05-identity-logic.md:19, 181–196（旧浅档 TIAStratModuleDescriptor；与本类无关）；docs/modules/00-overview.md:46（T-34 第 22 槽 IAStratController → TIAStratModuleDescriptor）
- archive/shelved/reverse_engineering/re_rtti.txt L11938–11939, L12005–12059, L12110, L12114–12117, L12130–12132, L12145–12155（TSequenceGeneratorDescriptor_* / TFrontLineType / TMacroActionDescriptor / TTreeGenerator_*）
- data/orig/WarGame3.exe.orig（30,103,040 B；SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE）；只读字符串：0x15f499c 类与 FrontLineType/ForcedFrontlineRatio；0x15f627c GeneratorList；0x15f58e0 FirstGenerator；0x15f58f0 TransitionList
- https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf（Eugen Systems · Steel Division: Normandy 44 Modding Manual · AI 节；2026-12-21 web_search 索引摘录；直接 web_fetch 返回 404）
- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（WGRD modding wiki cheat sheet：AI 条目只提 unit IAStrat，无本类字段）
- https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/（Modding AI and game speed；只谈 unit IAStrat，与本类无引用边）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md 等参数文档：grep SequenceGenerator / GeneratorList / FirstGenerator / GeneralStrategy / FrontLineType 0 命中；archive/research/rd_mod-src/development/docs/*.md 同 0 命中
- archive/shelved/docs/COMPONENT_AUDIT.md:188；archive/shelved/bigmek_data/schema/class_schema_all.json（objects=152, 3 props）；data/reports/ndf_dictionary.json（自动直译，无语义）
- 2026-12-21 web_search：TSequenceGeneratorDescriptor_Wargame / FrontLineType / ForcedFrontlineRatio / GeneratorList / TIAGeneralStrategy / Wargame Red Dragon AI strategy modding —— 除 SD44 手册 AI 节与通用 AI 帖外无本类/字段专页
- 本机只读重算：%TEMP%\seqg_analyze.py、%TEMP%\seqg_extra.py、%TEMP%\seqg_derive.py、%TEMP%\seqg_build_json.py；数据源仅 data/ndf/everything.ndfbin、data/orig/WarGame3.exe.orig、仓库内文档（未启动游戏、未改 NDF）

### 8.3 方法 / 边界

- **只读重算**：%TEMP%\seqg_analyze.py 用 core/ndf.py 全量载入 everything.ndfbin；%TEMP%\seqg_extra.py 做可达性/FL/宏共享；%TEMP%\seqg_derive.py 生成逐实例终表；%TEMP%\seqg_build_json.py / seqg_build_md.py 生成两份档案。只读 everything.ndfbin、WarGame3.exe.orig、re_rtti.txt、本地 .dic 与仓库内文档；**未启动游戏、未改 NDF、未执行测试**。
- **口径**：所有引用计数是 126,019 个对象的所有属性（递归 List / Map / MapList / Map）中的 ObjectReference 槽位。`all_origin_refs` / `all_destination_refs` 含 50 条孤儿 transition；`origin_refs` / `dest_refs` 只含 41 个策略的 TransitionList 收录的 210 条。`strategy_ids` 是 FirstGenerator 或策略列表内 transition 端点所触及的策略；`reachable_strategy_ids` 才假定 Origine 门控。
- **不验证**：引擎在何时/以什么顺序消费 GeneratorList、FL 字段、Origine 门控、宏字段的精确算法；这些在 §7 与 tests。结构/计数/类型是确定的。

## 附录 A：152 个 TSequenceGeneratorDescriptor_Wargame 全表

> 列：`id` / 长度 / GeneratorList（类×次数，连续重复合并）/ FL ratio / **F**=FirstGenerator 槽位 / **O**、**D**=全部 260 条 transition 的 Origine、Destination 槽位 / **策略数（可达数）**（策略图内引用；括号是假定 Origine 门控的机械可达策略数）。`†` = 唯一 non-top #120500。

| id | n | GeneratorList | FL/ratio | F | O | D | 策略（可达） |
|---:|---:|---|---|---:|---:|---:|---|
| 119956 | 7 | Capture, Attack×4, Deploy, Supply | - | 1 | 1 | 0 | 2（1） |
| 119959 | 7 | Capture×3, Deploy, Defense, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 119973 | 5 | Deploy, Capture×2, Defense, Supply | - | 1 | 1 | 0 | 1（1） |
| 119979 | 6 | Deploy, Capture, Attack×2, AirStrike, Supply | - | 1 | 1 | 0 | 1（1） |
| 119983 | 7 | Deploy, Capture×2, Attack, Capture, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 119992 | 6 | Deploy, Capture×3, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 120001 | 7 | Capture×3, Deploy, Defense, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 120015 | 5 | Deploy, Capture×2, Defense, Supply | - | 1 | 1 | 0 | 1（1） |
| 120021 | 6 | Deploy, Capture, Attack×2, AirStrike, Supply | - | 1 | 1 | 0 | 1（1） |
| 120025 | 7 | Deploy, Capture×2, Attack, Capture, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 120034 | 7 | Deploy, Capture×3, Attack, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 120043 | 7 | Capture×3, Deploy, Defense, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 120057 | 5 | Deploy, Capture×2, Defense, Supply | - | 1 | 1 | 0 | 1（1） |
| 120063 | 6 | Deploy, Capture, Attack×2, AirStrike, Supply | - | 1 | 1 | 0 | 1（1） |
| 120067 | 7 | Deploy, Capture×2, Attack, Capture, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 120076 | 7 | Capture, Attack×4, Deploy, Supply | - | 1 | 1 | 0 | 1（1） |
| 120079 | 7 | Capture×3, Deploy, Defense, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 120093 | 7 | Capture, Attack×4, Deploy, Supply | - | 1 | 1 | 0 | 1（1） |
| 120096 | 5 | Capture, Attack×2, Deploy, Supply | - | 1 | 1 | 0 | 1（1） |
| 120099 | 4 | Capture, Supply×2, Reco | - | 1 | 1 | 0 | 1（1） |
| 120103 | 7 | Capture, Deploy, Defense, Attack, Supply×2, Reco | - | 1 | 1 | 0 | 1（1） |
| 120108 | 5 | Capture, Deploy, Attack, Supply, Reco | - | 1 | 1 | 0 | 1（1） |
| 120255 | 6 | Deploy, Capture×3, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 120264 | 7 | Capture, Deploy, AirStrike, Capture, Attack, Capture, Supply | - | 1 | 2 | 0 | 1（1） |
| 120275 | 10 | Capture×5, Deploy, Supply, Attack, AirStrike, Attack | - | 1 | 1 | 0 | 1（1） |
| 120290 | 8 | Capture×3, Deploy, Attack, Supply×2, Reco | - | 2 | 1 | 0 | 2（2） |
| 120305 | 6 | Capture×2, Attack, Supply×2, Reco | - | 2 | 1 | 0 | 2（2） |
| 120317 | 4 | Capture, Attack, AirStrike, Supply | - | 0 | 1 | 1 | 2（1） |
| 120319 | 5 | Capture, Attack, Supply, AirStrike, Capture | - | 0 | 0 | 1 | 2（1） |
| 120325 | 5 | Defense, Capture, Supply, AirStrike, Capture | - | 0 | 4 | 5 | 1（1） |
| 120327 | 7 | Capture×2, Defense, Supply, AirStrike×2, Attack | 0.6 | 0 | 2 | 1 | 1（1） |
| 120329 | 6 | Capture, Defense, Capture, Supply, AirStrike×2 | - | 0 | 2 | 1 | 1（1） |
| 120333 | 6 | Defense, Capture, Supply, AirStrike, Capture×2 | - | 0 | 4 | 4 | 3（3） |
| 120335 | 8 | Defense, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike | - | 0 | 0 | 52 | 11（11） |
| 120338 | 8 | Defense×2, Capture, Supply, AirStrike×2, Wait, AirStrike | - | 0 | 2 | 3 | 1（1） |
| 120340 | 7 | Capture, Supply, AirStrike, Attack, AirStrike, Wait, AirStrike | 0.6 | 0 | 1 | 1 | 1（1） |
| 120342 | 8 | Defense, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike | - | 0 | 1 | 1 | 1（1） |
| 120348 | 9 | Attack, Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 1.0 | 0 | 1 | 2 | 2（2） |
| 120349 | 12 | AirStrike, Wait, AirStrike, Attack, Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 1.0 | 0 | 2 | 0 | 1（0） |
| 120351 | 8 | Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 0.6 | 0 | 2 | 1 | 1（0） |
| 120353 | 8 | Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 0.3 | 0 | 1 | 1 | 1（0） |
| 120357 | 10 | Attack, Defense, Attack, Capture, Supply, AirStrike, Capture, AirStrike, Wait, AirStrike | 0.6 | 0 | 3 | 3 | 1（1） |
| 120359 | 10 | Defense, Attack, Capture, Supply, AirStrike, Attack, AirStrike, Wait, AirStrike, Capture | 0.8 | 0 | 2 | 1 | 1（1） |
| 120361 | 9 | Defense, Attack, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike | - | 0 | 2 | 1 | 1（1） |
| 120365 | 8 | Attack, Defense, Attack, Capture, AirStrike×2, Capture, AirStrike | 0.6 | 0 | 3 | 3 | 1（1） |
| 120367 | 8 | Defense, Attack, Capture, AirStrike×2, Attack, AirStrike, Capture | 0.8 | 0 | 2 | 1 | 1（1） |
| 120369 | 7 | Defense, Attack, Capture, AirStrike×2, Defense, AirStrike | - | 0 | 2 | 1 | 1（1） |
| 120373 | 5 | Defense, Capture, Supply, AirStrike, Capture | - | 0 | 4 | 5 | 1（1） |
| 120375 | 7 | Capture×2, Defense, Supply, AirStrike×2, Attack | 0.6 | 0 | 2 | 1 | 1（1） |
| 120377 | 6 | Capture, Defense, Capture, Supply, AirStrike×2 | - | 0 | 2 | 1 | 1（1） |
| 120381 | 6 | Defense, Capture, Supply, AirStrike, Capture×2 | - | 0 | 4 | 1 | 1（0） |
| 120383 | 8 | Defense×2, Capture, Supply, AirStrike×2, Wait, AirStrike | - | 0 | 2 | 3 | 1（1） |
| 120385 | 7 | Capture, Supply, AirStrike, Attack, AirStrike, Wait, AirStrike | 0.6 | 0 | 1 | 1 | 1（1） |
| 120387 | 8 | Defense, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike | - | 0 | 1 | 1 | 1（1） |
| 120391 | 12 | AirStrike, Wait, AirStrike, Attack, Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 1.0 | 0 | 2 | 1 | 1（1） |
| 120393 | 8 | Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 0.6 | 0 | 2 | 1 | 1（1） |
| 120395 | 8 | Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 0.3 | 0 | 1 | 1 | 1（1） |
| 120397 | 10 | Attack, Defense, Attack, Capture, Supply, AirStrike, Capture, AirStrike, Wait, AirStrike | 0.6 | 0 | 3 | 3 | 1（1） |
| 120399 | 10 | Defense, Attack, Capture, Supply, AirStrike, Attack, AirStrike, Wait, AirStrike, Capture | 0.8 | 0 | 2 | 1 | 1（1） |
| 120401 | 9 | Defense, Attack, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike | - | 0 | 2 | 1 | 1（1） |
| 120405 | 9 | Attack, Defense, Attack, Capture, AirStrike×2, Capture, AirStrike, Attack | 0.6 | 0 | 3 | 3 | 1（1） |
| 120407 | 8 | Defense, Attack, Capture, AirStrike×2, Attack, AirStrike, Capture | 0.6 | 0 | 2 | 1 | 1（1） |
| 120409 | 7 | Defense, Attack, Capture, AirStrike×2, Defense, AirStrike | - | 0 | 2 | 1 | 1（1） |
| 120413 | 5 | Defense, Capture, Supply, AirStrike, Capture | - | 0 | 4 | 5 | 1（1） |
| 120415 | 7 | Capture×2, Defense, Supply, AirStrike×2, Attack | 0.6 | 0 | 2 | 1 | 1（1） |
| 120417 | 6 | Capture, Defense, Capture, Supply, AirStrike×2 | - | 0 | 2 | 1 | 1（1） |
| 120421 | 6 | Defense, Capture, Supply, AirStrike, Capture×2 | - | 0 | 4 | 1 | 1（0） |
| 120423 | 8 | Defense×2, Capture, Supply, AirStrike×2, Wait, AirStrike | - | 0 | 2 | 3 | 1（1） |
| 120425 | 7 | Capture, Supply, AirStrike, Attack, AirStrike, Wait, AirStrike | 0.6 | 0 | 1 | 1 | 1（1） |
| 120427 | 8 | Defense, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike | - | 0 | 1 | 1 | 1（1） |
| 120431 | 11 | Attack, Capture, Attack×2, Supply, AirStrike×2, Wait×3, AirStrike | 1.0 | 0 | 2 | 1 | 1（1） |
| 120433 | 8 | Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 0.6 | 0 | 2 | 1 | 1（1） |
| 120435 | 8 | Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 0.3 | 0 | 1 | 1 | 1（1） |
| 120437 | 10 | Attack, Defense, Attack, Capture, Supply, AirStrike, Capture, AirStrike, Wait, AirStrike | 0.6 | 0 | 3 | 3 | 1（1） |
| 120439 | 10 | Defense, Attack, Capture, Supply, AirStrike, Attack, AirStrike, Wait, AirStrike, Capture | 0.8 | 0 | 2 | 1 | 1（1） |
| 120441 | 9 | Defense, Attack, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike | - | 0 | 2 | 1 | 1（1） |
| 120448 | 4 | Capture, Attack, AirStrike, Supply | - | 0 | 1 | 1 | 1（1） |
| 120450 | 5 | Capture, Attack, Supply, AirStrike, Capture | - | 0 | 0 | 1 | 1（1） |
| 120457 | 5 | Defense, Capture, Supply, AirStrike, Capture | - | 0 | 4 | 5 | 1（1） |
| 120459 | 7 | Capture, Defense, Supply, AirStrike, Capture, AirStrike, Attack | 0.6 | 0 | 2 | 1 | 1（1） |
| 120461 | 6 | Defense, Capture, Supply, AirStrike, Capture, AirStrike | - | 0 | 2 | 1 | 1（1） |
| 120465 | 6 | Defense, Capture, Supply, AirStrike, Capture×2 | - | 0 | 4 | 2 | 1（1） |
| 120470 | 4 | Capture, Attack, Supply, AirStrike | - | 0 | 1 | 1 | 1（1） |
| 120472 | 5 | Capture, Attack, Supply, AirStrike, Capture | - | 0 | 0 | 1 | 1（1） |
| 120477 | 4 | Capture, Attack, AirStrike, Supply | - | 0 | 1 | 1 | 1（1） |
| 120479 | 5 | Capture, Attack, Supply, AirStrike, Capture | - | 0 | 0 | 1 | 1（1） |
| 120483 | 6 | AirStrike, Capture, AirStrike, Attack, Capture, Supply | - | 0 | 1 | 1 | 1（1） |
| 120485 | 8 | AirStrike, Capture, Attack, Supply, AirStrike, Attack×3 | - | 0 | 1 | 2 | 1（1） |
| 120492 | 9 | AirStrike, Capture, Defense, Attack, Supply, AirStrike×2, Attack, Supply | - | 0 | 2 | 4 | 2（2） |
| 120495 | 6 | AirStrike, Capture, Defense, Attack, Supply, Capture | - | 0 | 1 | 1 | 2（2） |
| †120500 | 14 | Test×14 | - | 1 | 0 | 0 | 1（1） |
| 120502 | 8 | Attack, Defense, Attack, Capture, AirStrike×2, Capture, AirStrike | 0.6 | 0 | 3 | 3 | 1（1） |
| 120504 | 8 | Defense, Attack, Capture, AirStrike×2, Attack, AirStrike, Capture | 0.8 | 0 | 2 | 1 | 1（1） |
| 120506 | 7 | Defense, Attack, Capture, AirStrike×2, Defense, AirStrike | - | 0 | 2 | 1 | 1（1） |
| 120513 | 4 | Capture, Attack, AirStrike, Attack | - | 0 | 2 | 2 | 1（1） |
| 120515 | 6 | Capture, Attack, AirStrike, Attack×2, Capture | - | 0 | 3 | 4 | 1（1） |
| 120517 | 3 | Capture, AirStrike, Defense | - | 0 | 2 | 2 | 1（1） |
| 120518 | 4 | Capture, Attack, AirStrike, Attack | - | 0 | 2 | 3 | 1（1） |
| 120525 | 4 | Defense, Capture, AirStrike×2 | - | 0 | 3 | 1 | 1（1） |
| 120526 | 6 | Defense, Capture, Supply, AirStrike, Capture, AirStrike | - | 0 | 4 | 4 | 1（1） |
| 120528 | 6 | Capture, Supply, AirStrike, Attack×2, AirStrike | - | 0 | 3 | 5 | 1（1） |
| 120532 | 7 | Capture, Supply, AirStrike, Defense, Capture, Defense, AirStrike | - | 0 | 3 | 4 | 1（1） |
| 120543 | 6 | Capture, AirStrike, Attack×3, AirStrike | 0.6 | 0 | 8 | 9 | 2（2） |
| 120546 | 5 | Defense, Attack, Capture, AirStrike, Capture | - | 0 | 9 | 8 | 2（2） |
| 120547 | 4 | Defense, Capture, AirStrike, Capture | - | 0 | 4 | 3 | 1（0） |
| 120548 | 4 | Capture, Defense, AirStrike, Defense | - | 0 | 1 | 5 | 1（1） |
| 120549 | 3 | Defense, Capture, AirStrike | - | 0 | 7 | 5 | 1（0） |
| 120557 | 6 | Capture, AirStrike, Attack×2, Capture, AirStrike | 0.6 | 0 | 5 | 5 | 2（2） |
| 120560 | 6 | Defense, Attack, Capture, AirStrike, Capture×2 | - | 0 | 5 | 3 | 2（2） |
| 120561 | 4 | Capture, Defense, AirStrike, Defense | - | 0 | 1 | 5 | 1（0） |
| 121019 | 8 | Deploy, Capture×3, Defense, Supply×3 | - | 1 | 1 | 0 | 1（1） |
| 121020 | 7 | Defense, Capture, Supply, AirStrike×2, Wait, AirStrike | - | 0 | 3 | 3 | 1（1） |
| 121021 | 8 | Defense, Capture, Supply, Defense, AirStrike×2, Wait, AirStrike | - | 0 | 2 | 1 | 1（1） |
| 121022 | 7 | Capture, Supply, AirStrike, Attack, AirStrike, Wait, AirStrike | 0.6 | 0 | 2 | 1 | 1（1） |
| 121039 | 6 | Deploy, Capture×3, Defense, Supply | - | 1 | 1 | 0 | 1（1） |
| 121040 | 9 | Defense, Attack, Capture, Supply, AirStrike, Capture, AirStrike, Wait, AirStrike | 0.6 | 0 | 2 | 3 | 1（1） |
| 121041 | 8 | Defense×2, Capture, Supply, AirStrike×2, Wait, AirStrike | - | 0 | 1 | 1 | 1（1） |
| 121042 | 9 | Capture, Attack×3, Supply, AirStrike×2, Wait, AirStrike | 0.9 | 0 | 1 | 1 | 1（1） |
| 121054 | 6 | Capture×3, Deploy, Supply×2 | - | 1 | 1 | 0 | 1（1） |
| 121055 | 9 | Defense, Capture, Supply, AirStrike, Capture×3, Defense, AirStrike | - | 0 | 1 | 1 | 1（1） |
| 121056 | 8 | Attack, Defense, Capture, Supply, Capture, AirStrike×3 | - | 0 | 1 | 2 | 1（1） |
| 121071 | 8 | Capture, Attack×4, Reco, Deploy, Supply | - | 1 | 1 | 0 | 1（1） |
| 121072 | 5 | Capture, Attack, Reco, AirStrike, Supply | - | 0 | 1 | 1 | 0（0） |
| 121073 | 6 | Capture, Attack, Reco, Supply, AirStrike, Capture | - | 0 | 0 | 1 | 0（0） |
| 121078 | 8 | Attack, Capture, Supply, AirStrike, Capture, AirStrike, Wait, AirStrike | 0.6 | 0 | 1 | 0 | 0（0） |
| 121079 | 11 | Defense, Capture, Defense×4, Supply, AirStrike×2, Wait, AirStrike | - | 0 | 1 | 0 | 0（0） |
| 121085 | 8 | Attack, Capture, Supply, AirStrike, Capture, AirStrike, Wait, AirStrike | 0.6 | 0 | 1 | 0 | 0（0） |
| 121086 | 11 | Defense, Capture, Defense×4, Supply, AirStrike×2, Wait, AirStrike | - | 0 | 1 | 0 | 0（0） |
| 121092 | 8 | Attack, Capture, Supply, AirStrike, Capture, AirStrike, Wait, AirStrike | 0.6 | 0 | 1 | 0 | 0（0） |
| 121093 | 11 | Defense, Capture, Defense×4, Supply, AirStrike×2, Wait, AirStrike | - | 0 | 1 | 0 | 0（0） |
| 121102 | 1 | Capture | - | 1 | 1 | 0 | 1（1） |
| 121106 | 1 | Attack | - | 0 | 0 | 1 | 1（1） |
| 121108 | 9 | Deploy, Capture×4, Defense, Supply, Defense, Supply | 1.0 | 1 | 1 | 0 | 1（1） |
| 121109 | 8 | Attack, Capture, Supply, AirStrike, Capture, AirStrike, Wait, AirStrike | 0.6 | 0 | 0 | 0 | 0（0） |
| 121110 | 7 | Capture, Wait, Capture×4, Defense | 1.0 | 0 | 1 | 1 | 1（1） |
| 121111 | 11 | Capture×2, Defense×2, Supply, AirStrike×2, Wait, AirStrike, Defense×2 | - | 0 | 1 | 2 | 1（1） |
| 121112 | 8 | Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 0.6 | 0 | 0 | 0 | 0（0） |
| 121113 | 8 | Capture, Attack×2, Supply, AirStrike×2, Wait, AirStrike | 0.3 | 0 | 0 | 0 | 0（0） |
| 121126 | 2 | Capture, Defense | - | 1 | 1 | 0 | 1（1） |
| 121127 | 7 | Capture, Defense, Wait, Defense, Wait, Defense, Wait | - | 0 | 0 | 1 | 1（1） |
| 121139 | 4 | Deploy, Capture×3 | - | 1 | 1 | 0 | 1（1） |
| 121140 | 5 | Defense, Capture, Attack×3 | 0.3 | 0 | 0 | 1 | 1（1） |
| 121151 | 3 | Deploy, Capture×2 | - | 1 | 1 | 0 | 1（1） |
| 121152 | 11 | Defense, Capture, Wait, Capture, Wait, Attack, Wait, Attack, Wait, Attack, Wait | 0.6 | 0 | 0 | 1 | 1（1） |
| 121165 | 3 | Deploy, Capture×2 | 0.85 | 1 | 1 | 0 | 1（1） |
| 121166 | 13 | Capture×2, Wait, Attack, Wait, Capture, Wait, Defense, Wait, Attack, Wait, Defense, Wait | 0.85 | 0 | 0 | 1 | 1（1） |
| 121181 | 5 | Capture×4, Attack | - | 1 | 1 | 0 | 1（1） |
| 121182 | 14 | Attack, Capture, Supply, Wait, Attack, Wait, Attack, Wait, Attack, Wait, AirStrike, Wait, AirStrike, Wait | 0.6 | 0 | 0 | 1 | 1（1） |
| 121280 | 5 | Defense, Attack, Capture, AirStrike, Capture | - | 0 | 2 | 1 | 0（0） |
| 121281 | 5 | Defense, Capture, Defense, Capture, AirStrike | - | 0 | 6 | 6 | 0（0） |
| 121282 | 5 | Defense, Capture×2, AirStrike, Defense | - | 0 | 1 | 1 | 0（0） |
| 121305 | 5 | Defense, Capture×2, AirStrike, Defense | - | 0 | 1 | 1 | 0（0） |

## 附录 B：41 个 TIAGeneralStrategy（只列与生成器相关的部分）

| id | StrategyName（us） | FirstGenerator | TransitionList 项数 | 策略图生成器数 | 可达生成器数 | FL 生成器数 |
|---:|---|---:|---:|---:|---:|---:|
| 119926 | AI Attack | 119956 | 2 | 3 | 3 | 0 |
| 119927 | AI Defense Progressive | 119959 | 13 | 6 | 6 | 1 |
| 119928 | AI Defense Ultime | 119973 | 5 | 4 | 4 | 1 |
| 119929 | AI Rush | 119979 | 3 | 5 | 2 | 4 |
| 119930 | AI alamo | 119983 | 8 | 5 | 5 | 2 |
| 119931 | AI Attack | 119992 | 8 | 5 | 5 | 2 |
| 119932 | AI Defense Progressive | 120001 | 13 | 7 | 6 | 1 |
| 119933 | AI Defense Ultime | 120015 | 5 | 4 | 4 | 1 |
| 119934 | AI Rush | 120021 | 3 | 4 | 4 | 3 |
| 119935 | AI alamo | 120025 | 8 | 5 | 5 | 2 |
| 119936 | AI Attack | 120034 | 8 | 5 | 5 | 2 |
| 119937 | AI Defense Progressive | 120043 | 13 | 7 | 6 | 1 |
| 119938 | AI Defense Ultime | 120057 | 5 | 4 | 4 | 1 |
| 119939 | AI Rush | 120063 | 3 | 4 | 4 | 3 |
| 119940 | AI alamo | 120067 | 8 | 5 | 5 | 2 |
| 119941 | AI Attack | 120076 | 2 | 3 | 3 | 0 |
| 119942 | AI Defense Progressive | 120079 | 13 | 6 | 6 | 1 |
| 119943 | AI Attack | 120093 | 2 | 3 | 3 | 0 |
| 119944 | AI Attack | 120096 | 2 | 3 | 3 | 0 |
| 119945 | AI Attack | 120099 | 3 | 3 | 3 | 0 |
| 119946 | AI Attack | 120103 | 4 | 3 | 3 | 0 |
| 119947 | AI Attack | 120108 | 4 | 3 | 3 | 0 |
| 119949 | AI Attack | 120255 | 8 | 5 | 5 | 2 |
| 119950 | AI Defense Progressive | 120264 | 10 | 5 | 5 | 0 |
| 119951 | ∅（hash 未解析） | 120275 | 14 | 5 | 5 | 0 |
| 119952 | AI Defense Progressive | 120290 | 10 | 6 | 4 | 1 |
| 119953 | AI Defense Progressive | 120290 | 5 | 3 | 3 | 1 |
| 119954 | AI Defense Progressive | 120305 | 6 | 4 | 3 | 1 |
| 119955 | AI Defense Progressive | 120305 | 5 | 3 | 3 | 1 |
| 120254 | ∅（hash 未解析） | 120500 | 0 | 1 | 1 | 0 |
| 121036 | AI Defense | 121019 | 8 | 5 | 5 | 1 |
| 121053 | Neutral AI | 121039 | 5 | 4 | 4 | 2 |
| 121068 | ∅（hash 未解析） | 121054 | 3 | 3 | 3 | 0 |
| 121070 | ∅（hash 未解析） | 121071 | 2 | 4 | 1 | 0 |
| 121101 | AI Defense | 121102 | 1 | 2 | 2 | 0 |
| 121121 | Turtle AI | 121108 | 4 | 4 | 4 | 3 |
| 121130 | AI Tuto 1 | 121126 | 1 | 2 | 2 | 0 |
| 121143 | AI Tuto 2 | 121139 | 1 | 2 | 2 | 1 |
| 121155 | AI Tuto 3 | 121151 | 1 | 2 | 2 | 1 |
| 121169 | ∅（hash 未解析） | 121165 | 1 | 2 | 2 | 2 |
| 121185 | ∅（hash 未解析） | 121181 | 1 | 2 | 2 | 1 |

> 选择/条件/边的全量细节见 [`TIAGeneralStrategyTransition.md`](TIAGeneralStrategyTransition.md)。本表只用于定位生成器所在的策略与数量。

