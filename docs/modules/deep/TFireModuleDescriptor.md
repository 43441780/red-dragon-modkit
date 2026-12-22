# TFireModuleDescriptor · 开火模块描述符（火焰/燃烧区域模块）· 深度档案

> 状态：`needs_test`（静态数据 + 仓库文档 + 引擎字符串研究完成，**未进游戏**） · 置信度：**推测**（结构/计数/引用 100% 确定；运行时语义、时间单位、概率怎么掷骰为推断）
> 作者：`deep-firemodule` · 2026-12-21
> 主数据：`data/ndf/everything.ndfbin`（10 个实例，全量只读重算）＋ `data/reports/schema_reference.json` → `TFireModuleDescriptor`。
> 同链交叉档案：`TSmokeModuleDescriptor`、`TGameplayTerrain`、`TPositionModuleDescriptor`、`TAmmunition`、`TUniteDescriptor`、`TInflammableModuleDescriptor`、`TFiringHappening`。
> **没有启动游戏；tests 全部是待执行实验规格（`not_run`）。**

---

## 0. 一句话

`TFireModuleDescriptor` 是 **10 个 `WorldIndex=7` 火焰实体**（`TUniteDescriptor`：8 个 `Fire_*` + `FireWithHighSpreadProba` + `WargameFireForTestIA`）的 `Modules['FireModule']` **直挂**模块；它**不是**武器开火模块，也不是 `TFiringHappening`：

- **`TimeToLive`**：这片火活多久（10–60；实弹火全 60）；
- **`Radius`**：火场半径（raw；÷74.2857 → 17.5–210 m；10/10 等于同火单位的 `TPositionModuleDescriptor.Radius`）；
- **`TimeBetweenBurns` → `AmmunitionForBurn`**：每隔多少秒用哪份 `TAmmunition` 烧一次（5 发专属燃烧弹 `PhysicalDamages=0.5`、`SuppressDamages=50`）；
- **延烧**：`TimeBeforeSpreading` / `TimeBeforeSpreadAttempt` / `SpreadProbability` / `IsNewFireProbability` / `OverridenSpreadDescriptor`（后 2 个 / 概率字段有缺失）；
- **`SmokeDescriptor`**：火生烟的入口（7/10 → 5 个烟幕单位 → `TSmokeModuleDescriptor` → 3 个烟幕地形）；
- 分派/初始化：**`ControllerName='FireController'`**、**`InitStage=1`**。

全库 **10 个实例、13 个声明属性（prop 800–811 + 1406）、10 条入边（全来自 `TUniteDescriptor.Modules['FireModule']`，无 selector）、21 条出边到 12 个不同目标**。10 个火单位中 6 个被 568 发 `TAmmunition.FireDescriptor` 引用；另 4 个（`Fire_FireTest1–3`、`WargameFireForTestIA`）是 0 外部入边的测试火。

---

## 1. 它做什么

### 1.1 定位（确定）

- `TFireModuleDescriptor`（class_id 142）是全库仅 10 个的**火焰区域模块**。它们 1:1 地挂在 10 个 `TUniteDescriptor` 的 `Modules['FireModule']` 槽；`Modules` 是 `List<Map<TableString,ObjectReference>>`，所以是**直挂、无 `TModuleSelector`**（全库 `TModuleSelector.ControllerName='FireController'` 为 **0** 个）。
- 10 个宿主单位全部 `TUniteDescriptor → WorldIndex=7`：`Fire_Incendie`、`Fire_NapalmLeger`、`Fire_NapalmBuratino`、`Fire_Napalm`、`Fire_NapalmLourd`、`Fire_FireTest1/2/3`、`WargameFireForTestIA`、`FireWithHighSpreadProba`。它们**不是战斗单位**（不是 `TUniteAuSolDescriptor`），没有 HP/装甲/Selection/StateEngine/WeaponManager，也没有 `Inflammable` 槽。
- 10 个模块**没有 `_ShortDatabaseName` / `ClassNameForDebug`**（13 个声明属性里没有这两个；schema_reference 也如此）。宿主火单位有这两个名字。
- 入边全扫（所有对象、所有 prop 的 ObjectReference 递归 List/MapList/Map）：**只有** `TUniteDescriptor.Modules['FireModule']` 的 **10 条**，无其它类引用本类。
- 旧浅层档（`docs/UNIT_SCHEMA.md:402`、`zh_labels.json:1554`）把它写成「开火模块描述符」并只列了 6 个字段 —— 那只是字面直译，**它跟「开火」没有关系**。

### 1.2 与 `TFiringHappening` 划清界线

| | `TFireModuleDescriptor`（本类） | `TFiringHappening` |
|---|---|---|
| 是什么 | `WorldIndex=7` 火焰/燃烧区域实体的玩法模块 | 161 个连发开火动作（`tir_c` 动作）里的特效/节拍 happening |
| 挂在哪 | `TUniteDescriptor.FireModule`（火单位） | 开火动作链的 `Happening`，不是单位模块 |
| 字段 | Altitude / TimeToLive / Radius / 延烧×4 / TimeBetweenBurns / AmmunitionForBurn / SmokeDescriptor / OverridenSpreadDescriptor… | ActionDescriptor / WorldImpact / WaitBetweenShot / 两个物理属性名 |
| 管什么 | 一片火场能烧多久、烧多宽、每次烧多少、会不会延烧、生不生成烟 | 开火时的连发节拍、开火特效、命中声类别 |

两者没有引用边、也不共享字段。看到 `TFiring*` 不要联想成本类；看到本类也不要去找弹数/连发。

### 1.3 数据给出的图景

```text
TAmmunition.FireTriggeringProbability (568 发, 0.05–1.0)
TAmmunition.FireDescriptor              (568 发 → 6 个火单位)
TAmmunition.IgnoreInflammabilityConditions (44 发 Napalm, 全 1.0)
TGameplayTerrain.InflammabilityProbability (16/31, 0.05–0.8)
                       │ 命中时掷骰 / 地形参与
                       ▼
TUniteDescriptor  WorldIndex=7（10 个火单位）
   └─ Modules['FireModule'] ── 直挂，无 selector ──►  TFireModuleDescriptor（10 实例，13 属性）
         ├─ TimeToLive / Radius / Altitude / TimeBetweenBurns
         ├─ AmmunitionForBurn ─→ TAmmunition（6 发；5 专属 + M16 #87670）
         ├─ SmokeDescriptor ─→ TUniteDescriptor（WorldIndex=8, 5 个烟单位）
         │                        └─ Modules['SmokeModule'] → TSmokeModuleDescriptor（5 个）
         │                              └─ Terrain → TGameplayTerrain（Light/Medium/HeavySmoke）
         ├─ OverridenSpreadDescriptor ─→ TUniteDescriptor（#34434 Fire_Incendie ×4）
         └─ TimeBeforeSpreading / TimeBeforeSpreadAttempt / SpreadProbability / IsNewFireProbability
   └─ FxModule #47341（FireFxController）→ fx_fire ×2；ApparenceModel → fire depiction
   └─ Position.Radius（10/10 == FireModule.Radius）/ LinkTeam / TypeUnit（37）
```

### 1.4 它不是什么（快速查表）

| 你可能想找的 | 实际在哪 | 证据 |
|---|---|---|
| 武器开火/弹数/连发节拍 | `TAmmunition`、`TFiringHappening`、`TActionCall` | 本类 13 字段里没有 |
| 起火概率 | `TAmmunition.FireTriggeringProbability`（568 发 0.05–1.0） + `FireDescriptor` | TInflammable 深档 §4.1 |
| 火能烧多久 | **本类 `TimeToLive`** | 10/10；60×6 等 |
| 火场半径 | **本类 `Radius`**（另 `Position.Radius` 相等） | 10/10 相等 |
| 每跳伤害/压制 | **`AmmunitionForBurn` → `TAmmunition`** 的 `PhysicalDamages` / `SuppressDamages` / `RadiusSplash*` | 5 专属弹 0.5 / 50 |
| 每次烧的节拍 | **本类 `TimeBetweenBurns`** | 0.5–10 |
| 延烧/扩散 | **本类** `TimeBeforeSpreading` / `TimeBeforeSpreadAttempt` / `SpreadProbability` / `IsNewFireProbability` / `OverridenSpreadDescriptor` | 本类独有 8 字段 |
| 火生烟 / 灭火烟 | 本类 `SmokeDescriptor` → 烟幕单位 → `TSmokeModuleDescriptor` | 7/10 → 5 单位 |
| 火焰/黑烟的粒子 | 火单位的 `FxModule #47341`（2 个 `fx_fire` handler）与 `ApparenceModel` | 本类无 FX 字段 |
| 烟幕地形/隐蔽档 | `TSmokeModuleDescriptor.Terrain` → `TGameplayTerrain` | 火模块不直接指地形 |
| 单位“是否可被点燃” | `TInflammableModuleDescriptor`（火单位自己没有这个槽） | TInflammable 深档 §4.3 |
| 地形“可不可燃” | `TGameplayTerrain.InflammabilityProbability`（16/31） | TGameplayTerrain 深档 §4.4 |
| 残骸燃烧特效 | `TModernWarfareCadavreModuleDescriptor.FxBinderBurning` | 别与火场混淆 |

---

## 2. 10 个实例（全量）

按模块 id 升序。`m = raw × 7 / 520 = raw ÷ 74.2857142857`（与 TPosition 深档同款；520 raw = 7.0 m）。

### 2.1 身份 + 入边

| 模块 | 火单位（Class） | 槽数 | 外部入边：`TAmmunition.FireDescriptor` / `OverridenSpreadDescriptor` | 角色 |
|---:|---|---:|---:|---|
| `#47339` | `Fire_Incendie #34434` | 6 | **523 / 4** | 标准火；T-34 HE #87906 与死亡爆炸 #20901 都用它；523 发弹药、4 个 Override 指向 |
| `#103291` | `Fire_NapalmLeger #94570` | 6 | 11 / 0 | Napalm léger；**唯一缺 `SpreadProbability` + `IsNewFireProbability`**；Override→#34434 |
| `#103452` | `Fire_NapalmBuratino #94874` | 6 | 13 / 0 | Napalm Buratino（TOS 类）；105 m 火；Override→#34434 |
| `#103997` | `Fire_Napalm #95915` | 6 | 2 / 0 | Napalm；175 m 火；烟与 Buratino 共用 #108802；Override→#34434 |
| `#106742` | `Fire_NapalmLourd #100861` | 6 | 18 / 0 | Napalm lourd（重型）；210 m 火；TTB 1 s；Override→#34434 |
| `#113263` | `Fire_FireTest1 #113261` | 6 | 0 / 0 | 测试火 1（Alt 13312、TTL 40、TTB 5）；无烟、无 Override、用 M16 弹 |
| `#113272` | `Fire_FireTest2 #113269` | 6 | 0 / 0 | 测试火 2（Alt 26000、TTL 10、R 17.5 m、TTB 2）；无烟、无 Override |
| `#113286` | `Fire_FireTest3 #113283` | 6 | 0 / 0 | 测试火 3（TTL 20、TTB 10、R 70 m）；无烟、无 Override |
| `#115174` | `WargameFireForTestIA #115171` | 5 | 0 / 0 | AI 测试火；无 LinkTeam；烟→#115176（带 Fx 的可见测试烟） |
| `#115191` | `FireWithHighSpreadProba #115188` | 3 | 1 / 0 | 高蔓延测试火；只剩 TypeUnit/Position/FireModule；唯一入边 #115186（未挂载） |

> 「外部入边」= 指向该 **火单位** 的 `TAmmunition.FireDescriptor` 条数 / `TFireModuleDescriptor.OverridenSpreadDescriptor` 条数。全部 10 个火单位另有 1 条 `TUniteDescriptor.Modules['FireModule']` → 本模块的入边（模块自身 `inbound=1`）。

### 2.2 全部声明值（10 行）

| 模块 | 火单位 | Radius raw→m | TTL | TBS | TBSP | SpP | INFP | TTB | Alt raw→m | AmmunitionForBurn | SmokeDescriptor | OverridenSpread |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 47339 | Fire_Incendie | 2600→35 | 60 | 10 | 2 | 0.25 | 0.65 | 4 | 5200→70 | 59028 | 59029 | — |
| 103291 | Fire_NapalmLeger | 2600→35 | 60 | 1 | 1 | — | — | 3 | 5200→70 | 108759 | 108760 | 34434 |
| 103452 | Fire_NapalmBuratino | 7800→105 | 60 | 1 | 1 | 1.0 | 0.5 | 2 | 5200→70 | 108801 | 108802 | 34434 |
| 103997 | Fire_Napalm | 13000→175 | 60 | 1 | 1 | 1.0 | 0.5 | 2 | 5200→70 | 108919 | 108802 | 34434 |
| 106742 | Fire_NapalmLourd | 15600→210 | 60 | 1 | 1 | 1.0 | 0.5 | 1 | 5200→70 | 109800 | 109801 | 34434 |
| 113263 | Fire_FireTest1 | 2600→35 | 40 | 10 | 2 | 0.25 | 0.1 | 5 | 13312→179.2 | 87670 | — | — |
| 113272 | Fire_FireTest2 | 1300→17.5 | 10 | 2 | 1 | 0.75 | 0.75 | 2 | 26000→350 | 87670 | — | — |
| 113286 | Fire_FireTest3 | 5200→70 | 20 | 10 | 2 | 0.25 | 0.1 | 10 | 5200→70 | 87670 | — | — |
| 115174 | WargameFireForTestIA | 2600→35 | 40 | 10 | 2 | 0.25 | 0.1 | 1 | 5000→67.3 | 87670 | 115176 | — |
| 115191 | FireWithHighSpreadProba | 1300→17.5 | 60 | 1 | 0.5 | 1.0 | 1.0 | 0.5 | 5200→70 | 87670 | 108802 | — |

- `ControllerName = FireController` ×10、`InitStage = 1` ×10（两列全同，表里省略）。
- 「—」= 该字段在对象里**没有写**（不是 0）。
- `TBS=TimeBeforeSpreading`，`TBSP=TimeBeforeSpreadAttempt`，`SpP=SpreadProbability`，`INFP=IsNewFireProbability`，`TTB=TimeBetweenBurns`。

### 2.3 值分布

| 字段 | 分布（按实例） |
|---|---|
| `ControllerName` | `FireController` ×10（唯一值） |
| `InitStage` | `1` ×10（唯一值） |
| `Altitude` | 5200 ×7；13312 ×1（#113263）；26000 ×1（#113272）；5000 ×1（#115174） |
| `TimeToLive` | 60 ×6（5 个实弹火 + #115191）；40 ×2（#113263、#115174）；20 ×1（#113286）；10 ×1（#113272） |
| `TimeBeforeSpreading` | 10 ×4（#47339、#113263、#113286、#115174）；1 ×5（4 个 Napalm + #115191）；2 ×1（#113272） |
| `TimeBeforeSpreadAttempt` | 2 ×4（#47339、#113263、#113286、#115174）；1 ×5（4 个 Napalm + #113272）；0.5 ×1（#115191） |
| `SpreadProbability` | 0.25 ×4；1.0 ×4；0.75 ×1；**缺 ×1（#103291）** |
| `IsNewFireProbability` | 0.65 ×1；0.5 ×3；0.1 ×3；0.75 ×1；1.0 ×1；**缺 ×1（#103291）** |
| `Radius` | 2600 ×4；1300 ×2；7800 ×1；13000 ×1；15600 ×1；5200 ×1 |
| `TimeBetweenBurns` | 4 ×1；3 ×1；2 ×3；1 ×2；5 ×1；10 ×1；0.5 ×1 |
| `AmmunitionForBurn` | 59028、108759、108801、108919、109800 各 1；**87670 ×5** |
| `SmokeDescriptor` | 59029 ×1；108760 ×1；**108802 ×3**；109801 ×1；115176 ×1；**缺 ×3（#113263/#113272/#113286）** |
| `OverridenSpreadDescriptor` | **#34434 ×4**（#103291/#103452/#103997/#106742）；**缺 ×6** |

### 2.4 三组“性格”与共享面

- **标准火（#34434）**：R 35 m、TTL 60、TBS 10/TBSP 2、SpP 0.25/INFP 0.65、TTB 4、Alt 5200、专属燃烧弹 #59028（0.5/50）、烟 #59029（LightSmoke，35 m）；无 Override。被 523 发弹药引用，是基准。
- **Napalm 四火**（#103291/#103452/#103997/#106742）：R 35 / 105 / 175 / 210 m；TTL 60；TBS 1/TBSP 1；SpP 1.0/INFP 0.5（**#103291 两个都缺**）；TTB 3 / 2 / 2 / 1；Alt 5200；各自专属燃烧弹（PD 0.5/SD 50，splash=Radius，suppress=1.17–4×）；烟 #108760 / #108802 / #108802 / #109801；**四个都 Override→#34434 Fire_Incendie**。
- **测试向（4 个 FireTest/IA + HighSpread）**：都用 M16 步枪弹 #87670 当燃烧弹（PD 1.0/SD 40/splash 130/520，与火半径不等）；无 Override；3 个缺烟（FireTest1–3）、2 个缺 LinkTeam（TestIA、HighSpread）、1 个缺 ApparenceModel/FxModule（HighSpread）；都是 0 外部入边（HighSpread 仅有未挂载的 #115186）。**不要当模板。**

**同一火单位的兄弟模块共享面（克隆时必看）**：

| 槽 | 控制器 / 类型 | 全库共享 |
|---|---|---|
| `TypeUnit` | `TTypeUnitModuleDescriptor` · `FireTypeUnitController` | `TypeUnitValue=37`、Hint token 139894487969258；10 个各私有（10 个 id） |
| `Position` | `TPositionModuleDescriptor` · `FirePositionController` | **`#47337` 被 3 个单位共用**（Incendie、NapalmLeger、FireTest1）；其余 7 个各私有；10/10 `Radius` 与 FireModule 相等；`ClampInWorld=True`、`GfxDescriptorPorteur=#18536`、`PorteurMustBeVisible=True` |
| `LinkTeam` | `TLinkTeamModuleDescriptor` · `FireLinkTeamController` | **只有一个 `#47338`，8 个单位共用**；#115171、#115188 无 |
| `ApparenceModel` | `TApparenceModelModuleDescriptor` · `FireApparenceController` | 9 个私有（#115188 无）；`DefaultVisibility=True`；`Depiction→TTimelyReceiverFactoryCarrier` |
| `FxModule` | `TModuleFxLauncherDescriptor` · `FireFxController` | **只有一个 `#47341`，9 个单位共用**（#115188 无）；`FireModuleFxLauncherDescriptor`，2 handler：`#59031 OnAddToWorld→fx_fire Action 1`、`#59032 OnRemoveFromWorld→fx_fire Action 4` |

- **本类 10 个模块本身没有共享**：所有 10 个模块入度 1（唯一火单位 1:1）。
- **共享的是**：兄弟模块（Position #47337×3、LinkTeam #47338×8、FxModule #47341×9）、燃烧弹 #87670（5 个火模块 + 3 个步兵挂载）、烟幕单位 #108802（3 个火模块）、烟幕模块 #111326（随 #108802）、OverridenSpreadDescriptor 目标 #34434（4 个模块）、`HitRollRule #34433`（5 发燃烧弹 + 很多其它弹药，共 266 发）。
- 火单位本身的引用：`#34434` 523 发弹药 + 4 Override；`#100861` 18；`#94874` 13；`#94570` 11；`#95915` 2；`#115188` 1；其余 4 个 0。

---

## 3. 13 个字段逐个（10/10 全填与否见每节）

> 属性 id 全部来自 class_id=142 的 `n.properties`：800–811 连续、`OverridenSpreadDescriptor` 是 **1406**（后加，拼写单 d）。顺序与声明序一致。

### 3.1 `ControllerName` · TableString · prop 800 · 10/10

- 值：**`FireController` ×10**（唯一）。
- 含义：模块分派键。EXE 有 `FireControllerName` / `FireModuleName` 字符串；RTTI 有 `TFireModuleDescriptor@0x1EE7978` 与 `TFireModule@0x1EE79A8`。同族火单位的模块各自是 `FireTypeUnitController`（TypeUnit）、`FirePositionController`（Position）、`FireLinkTeamController`（LinkTeam）、`FireApparenceController`（ApparenceModel）、`FireFxController`（FxModule）。
- **全库没有 `TModuleSelector.ControllerName='FireController'`**：本类从不经 selector。
- 改法/坑：**不要改**，克隆保持。是否被硬校验未测（FM-T8；低优先）。不要写成槽名 `FireModule`。

### 3.2 `InitStage` · UInt16 · prop 801 · 10/10

- 值：**1 ×10**。
- 全库只有 3 个描述符类声明 `InitStage`：`TFireModuleDescriptor` 10/10=1、`TSmokeModuleDescriptor` 12/12=1、`TIAStratModuleDescriptor` 78/78=2；`TModuleSelector` 侧只有 78 个 IAStrat selector=2（本类无 selector）。
- 推测是“世界效果实体（火/烟）的初始化阶段”；语义未证。**保持 1**（别照 TIAStrat 写 2）。

### 3.3 `Altitude` · Float32 · prop 802 · 10/10

- 值：`5200` ×7；`13312` ×1（#113263）；`26000` ×1（#113272）；`5000` ×1（#115174）。
- 换算（按 520 raw=7 m）：**70 / 179.2 / 350 / 67.3 m**。同名同型只在 `TSmokeModuleDescriptor` 有（12/12：常规 13312，测试 5000）。
- 语义未证：可能是火/烟柱的高度、粒子发射高度或遮蔽高度之一；**不控制** Radius/TimeToLive。TSmoke 深档的 SM-T3 也没跑。
- 改法：普通火保持 5200；要试高度先克隆。写 raw、别写米。改火模块的 Altitude **不会**改到 `SmokeDescriptor` 目标单位的 `TSmokeModuleDescriptor.Altitude`。

### 3.4 `TimeToLive` · Float32 · prop 803 · 10/10

- 值：**60 ×6**（5 个实弹火 + #115191）；**40 ×2**（#113263、#115174）；**20 ×1**（#113286）；**10 ×1**（#113272）。
- 含义：存活时长。单位按**秒**理解——依据：FIREFIGHTER 实测日志 5 tick/模拟秒（0.2 s/tick），并且本类全部时间值都是 0.2 的整数倍。**起算点、是否被扩散火重置、是否受 Fx 影响未测。**
- 改法：克隆后改；改小→更早熄灭，改大→更久。若实际存活不等于 TTL，检查原生消失事件/Fx 是否另定（FM-T2）。

### 3.5 `TimeBeforeSpreading` · Float32 · prop 804 · 10/10

- 值：`1` ×5（4 个 Napalm + #115191）；`10` ×4（#47339、#113263、#113286、#115174）；`2` ×1（#113272）。
- 字面「开始蔓延前的时间」：**推测**是火出生后到第一次延烧判定的延迟（秒）；与下面的 `TimeBeforeSpreadAttempt` 可能组成“先等 TBS、此后每 TBSP 试一次”。未证实。
- 改法：别和 `TimeBeforeSpreadAttempt` 搞混（两者都 10/10）。临时禁延烧可试 `TBS ≥ TTL` 或 `SpreadProbability=0`（未测）。克隆后再改。

### 3.6 `TimeBeforeSpreadAttempt` · Float32 · prop 805 · 10/10

- 值：`1` ×5（4 个 Napalm + #113272）；`2` ×4（#47339、#113263、#113286、#115174）；`0.5` ×1（#115191）。
- 字面「两次蔓延尝试之间」：**推测**是每次延烧尝试的间隔（秒）。HighSpread 的 0.5 与 SpP=1.0、INFP=1.0 成对出现。未证实。
- 改法：改小→更频繁尝试（若每次独立掷骰则延烧更快）；别把它当成唯一的等待时间。

### 3.7 `SpreadProbability` · Float32 · prop 806 · **9/10（缺 #103291）**

- 值：`0.25` ×4（#47339、#113263、#113286、#115174）；`1.0` ×4（#103452、#103997、#106742、#115191）；`0.75` ×1（#113272）；**缺 1 个（#103291 Fire_NapalmLeger）**。
- 字面「扩散概率」：推测是每次延烧尝试的掷骰概率（0..1）。
- 坑：缺字段不是 0（Mod Toolkit：Unset≠0）；缺省值/默认行为未知。若克隆 #103291，先原样保留缺省再决定（FM-T7）。
- 改法：按 0..1 写；`0` 是否=永不扩散未测。

### 3.8 `IsNewFireProbability` · Float32 · prop 807 · **9/10（缺 #103291）**

- 值：`0.65` ×1（#47339）；`0.5` ×3（Napalm 系）；`0.1` ×3（#113263、#113286、#115174）；`0.75` ×1（#113272）；`1.0` ×1（#115191）；缺同 #103291。
- 字面「是否新火概率」：推测是延烧成功时「真的生成一个新火实体」的概率（相对于旧火复燃/增强等）；**精确语义未证**。判定的主实验是 FM-T3 的 0↔1 两臂。
- 改法：按 0..1 写。1.0 与 SpP=1.0、TBSP=0.5 配对成 HighSpread。

### 3.9 `Radius` · Float32 · prop 808 · 10/10

- 值：`2600` ×4（Incendie、NapalmLeger、FireTest1、TestIA）→ **35 m**；`1300` ×2（FireTest2、HighSpread）→ **17.5 m**；`7800` ×1（Buratino）→ **105 m**；`13000` ×1（Napalm）→ **175 m**；`15600` ×1（NapalmLourd）→ **210 m**；`5200` ×1（FireTest3）→ **70 m**。
- **10/10 等于同火单位的 `TPositionModuleDescriptor.Radius`**（例：Fire_Incendie #34434 的 Position #47337=2600；Fire_NapalmLourd #100861 的 #106741=15600；FireTest2 #113269 的 #113271=1300）。
- **5/5 实弹火的 `AmmunitionForBurn.RadiusSplashPhysicalDamages` 也等于它**：59028→2600；108759→2600；108801→7800；108919→13000；109800→15600。测试火用的 #87670 不成立（130/520，与火半径 1300–5200 不等）——说明三者相等不是硬约束。
- 语义未证：可能是伤害范围、延烧搜索半径、视觉火场半径之一。另注意燃烧弹另有 `RadiusSplashSuppressDamages` = 它的 1.17–4 倍（5200/10400/10400/15600/18200）与 `RayonPinned=7800`。
- 改法：**必须同步 `Position.Radius`**（10/10 相等是直接证据）。是否还要克隆并改燃烧弹的 splash 半径、以及到底谁决定真伤害范围/视觉，FM-T1 未测。写 raw、别写米。

### 3.10 `TimeBetweenBurns` · Float32 · prop 809 · 10/10

- 值：`4` ×1（#47339）；`3` ×1（#103291）；`2` ×3（#103452、#103997、#113272）；`1` ×2（#106742、#115174）；`5` ×1（#113263）；`10` ×1（#113286）；`0.5` ×1（#115191）。
- 含义：推测每隔多少秒用 `AmmunitionForBurn` 结算一次燃烧；全部是 0.2 s tick 的整数倍。**未实测。**
- 改法：值越小单位时间伤害越高。若每跳对半径内每个目标全额结算，纸面上限见 §5.1 的「纸面」表；这只是假设（第一跳时刻、溅射衰减、装甲/掩体/命中率、TTL 被扩散重置都没有证据）。

### 3.11 `AmmunitionForBurn` · ObjectReference → `TAmmunition` · prop 810 · 10/10 → 6 目标

- 值：`59028`（#47339）、`108759`（#103291）、`108801`（#103452）、`108919`（#103997）、`109800`（#106742）各专属 1 条；`87670` ×5（#113263、#113272、#113286、#115174、#115191）。
- 5 发专属弹的 `Name` / `TypeName` / `TypeArme` 都是 localisation hash **3733148**（与 167 发 DEPRECATED 同组），**但仍在被火引用**；每个只有对应火模块的 1 条入边，**0 个挂载使用**。
- 5 发专属弹共同字段：`PhysicalDamages 0.5`、`SuppressDamages 50`、`RadiusSplashPhysicalDamages`=本火 Radius、`HitRollRule #34433`（全 5 同，共 266 发弹药共用）、`RayonPinned 7800`、`PorteeMaximale 208000`、`TempsEntreDeuxTirs 0.5`、`Puissance 260`、`Level 3`、`TirIndirect=True`、`TirReflexe=True`、`FX_tir_sans_physic=True`；**没有** `FireTriggeringProbability` / `FireDescriptor` / `SmokeDescriptor`。
- `#87670` 是**美军 M16 步枪弹**：也被 3 个 `TMountedWeaponDescriptor` 引用（#70239/#70246/#70250 → TTurretInfanterieDescriptor #53401/#53408/#53413 → WeaponManager #41317/#41322/#41327 → `Unit_Soldat_US_Leger` / `_SOLO` / `_Lourd`）；PD 1.0、SD 40、`RadiusSplashPhysicalDamages 130`、`RadiusSplashSuppressDamages 520`、`RayonPinned 260`、`HitRollRule #94268`、`TirReflexe=True`、无 `TirIndirect`、无 `FX_tir_sans_physic`。
- 改法：要改燃烧 DPS/压制 → **克隆这发弹**再改 `PhysicalDamages` / `SuppressDamages` / `RadiusSplash*` / `HitRollRule`；`AmmunitionForBurn` 只需改指针。**别原地改 #34433**。换普通弹药可能缺焚烧专用行为（未测）。

### 3.12 `SmokeDescriptor` · ObjectReference → `TUniteDescriptor`（烟幕单位） · prop 811 · **7/10 → 5 目标**

- 值：`59029`（×1；#47339）、`108760`（×1；#103291）、`108802`（×3；#103452、#103997、#115191）、`109801`（×1；#106742）、`115176`（×1；#115174）。缺：`#113263`、`#113272`、`#113286`（FireTest1–3）。
- 「火生烟」入口：目标都是 `WorldIndex=8` 的烟幕单位，**它们唯一的入边就是本字段**（没有 `TAmmunition.SmokeDescriptor` 入边，与弹药烟的两批单位互不相交）。
- 烟的参数在目标单位上：`Modules['SmokeModule']` → `TSmokeModuleDescriptor`（`Radius` / `TimeToLive` / `Altitude` / `Terrain`）。完整映射见 §4.5。
- 4 个默认火烟单位（59029、108760、108802、109801）**没有 `FxModule`**；只有测试烟 115176 带 `FxModule #102854`（4 个 `fx_smoke` / `fx_smoke_sound` handler）。按 TSmoke 深档，15 个烟单位的 `ApparenceModel` 都落到空网格 #81200 → 这 4 个可能只是“不可见的隐蔽/遮蔽区”，玩家看到的黑烟来自火自身的 `fx_fire`（TSmoke 深档 §5.2–5.3；未实测）。
- 改法：不要填 `TSmokeModuleDescriptor`（类型是 `TUniteDescriptor`）。要改这朵烟：克隆烟单位与它的 `SmokeModule`，同步 `Position.Radius`，再把 `SmokeDescriptor` 指向克隆烟单位。

### 3.13 `OverridenSpreadDescriptor` · ObjectReference → `TUniteDescriptor`（火单位） · prop 1406 · **4/10 → 1 目标**

- 值：**全部指向 `#34434 Fire_Incendie`**，出现在 4 个 Napalm 火模块：`#103291`（Leger）、`#103452`（Buratino）、`#103997`（Napalm）、`#106742`（Lourd）。缺：`#47339`（Incendie 本体）、#113263、#113272、#113286、#115174、#115191。
- 名字拼写是 **Overriden**（单 d），prop id **1406** 明显晚于 800–811（后加的字段）。
- 语义（**主假设，未测**）：延烧生成的新火用这个 `TUniteDescriptor` 的 FireModule，而不是当前火本身。证据：只有 4 个 Napalm 大火填了它，且都指向 35 m 的普通 Fire_Incendie；Incendie 自己与测试火都不填。合理效果：Napalm 大火延烧 → 普通小火，避免 105–210 m 的大火无限复制。
- 改法：目标必须是 `TUniteDescriptor` 火单位（不是 `TFireModuleDescriptor`）。要验证/改语义 → FM-T4（去掉/改指别的火单位，看新火是不是变）。

---

## 4. 关系（谁引用它 / 它引用谁）

### 4.1 直接出边：21 条 → 12 个不同目标

| 字段 | 边数 | 目标 | 说明 |
|---|---:|---|---|
| `AmmunitionForBurn` → `TAmmunition` | 10 | 59028、108759、108801、108919、109800 各 1；87670 ×5 | **6 个**；5 专属 DEPRECATED + 1 M16 |
| `SmokeDescriptor` → `TUniteDescriptor` | 7 | 59029 ×1；108760 ×1；108802 ×3；109801 ×1；115176 ×1 | **5 个**烟幕单位 |
| `OverridenSpreadDescriptor` → `TUniteDescriptor` | 4 | **34434 ×4** | 1 个火单位，4 个 Napalm 模块 |
| 合计 | **21** | **12** | 无其它出边（不直接指地形、FX、selector、UI） |

- 除这 3 个引用型字段外，其余 10 个都是 TableString / UInt16 / Float32；没有 List/Map 字段。
- 二跳：`SmokeDescriptor` → 烟幕单位 → `Modules['SmokeModule']` → `TSmokeModuleDescriptor` → `Terrain` → `TGameplayTerrain`（3 个烟幕地形）。

### 4.2 直接入边：10 条（全来自 `TUniteDescriptor.Modules['FireModule']`）

| 来源 | 边数 | 目标 | 形式 |
|---|---:|---|---|
| `TUniteDescriptor.Modules['FireModule']` | 10 | 10 个火单位各自的 FireModule | 直挂，**无 TModuleSelector** |

无其它类直接引用本类。全库 `TModuleSelector` 中 `ControllerName='FireController'` 的 0 个。

### 4.3 火单位的入边（二跳，指向火单位而不是本类）

| 来源字段 | 边数 | 目标数 | 目标分布 |
|---|---:|---:|---|
| `TAmmunition.FireDescriptor` | **568** | 6 | Fire_Incendie #34434 **523**；Fire_NapalmLourd #100861 18；Fire_NapalmBuratino #94874 13；Fire_NapalmLeger #94570 11；Fire_Napalm #95915 2；FireWithHighSpreadProba #115188 1 |
| `TFireModuleDescriptor.OverridenSpreadDescriptor` | 4 | 1 | #34434 ×4 |
| （模块自身）`TUniteDescriptor.Modules['FireModule']` | 10 | 10 | 每个 1 条 |

- 568 发有 `FireDescriptor` 的弹药**全部同时有** `FireTriggeringProbability`；分布：0.05:128、0.1:280、0.15:2、0.2:21、0.25:24、0.3:68、1.0:45。范围 0.05–1.0。
- 另外 44 发 `TAmmunition.IgnoreInflammabilityConditions=True` 全是 `Arme=3`、全部 `FireTriggeringProbability=1.0`、只落 4 种 Napalm 火（TInflammable 深档 §4.2）。
- **4 个火单位 0 外部入边**：Fire_FireTest1 #113261、Fire_FireTest2 #113269、Fire_FireTest3 #113283、WargameFireForTestIA #115171。它们与 `TUniteDescriptor` 深档的“6 个无入边对象”对账（另两个是 Smoke_FumiTest1、FakeTargetForShowRoom）。
- FireWithHighSpreadProba #115188 只有 1 条入边：`TAmmunition #115186`（TAmmunition 深档记作 Flamethrower 型；0 挂载 / 0 单位）。
- 5 个火烟烟幕单位（59029、108760、108802、109801、115176）只有本类 `SmokeDescriptor` 的入边（1/1/3/1/1 条）；无弹药烟入边。

### 4.4 `AmmunitionForBurn` 的 6 发弹（全量）

| 弹药 | 引用它的火模块 → 火名 | PD | SD | `RadiusSplashPhysical` | `RadiusSplashSuppress` | `RayonPinned` | 其它/备注 |
|---:|---|---:|---:|---:|---:|---:|---|
| `59028` | 47339 → Fire_Incendie | 0.5 | 50 | 2600 = 35 m | 5200 | 7800 | Name hash 3733148；`HitRollRule #34433`；`TempsEntreDeuxTirs 0.5`；`FX_tir_sans_physic=True`；`PorteeMaximale 208000`；入边=1（仅此火模块） |
| `108759` | 103291 → Fire_NapalmLeger | 0.5 | 50 | 2600 = 35 m | 10400 | 7800 | 同上；入边=1 |
| `108801` | 103452 → Fire_NapalmBuratino | 0.5 | 50 | 7800 = 105 m | 10400 | 7800 | 同上；入边=1 |
| `108919` | 103997 → Fire_Napalm | 0.5 | 50 | 13000 = 175 m | 15600 | 7800 | 同上；入边=1 |
| `109800` | 106742 → Fire_NapalmLourd | 0.5 | 50 | 15600 = 210 m | 18200 | 7800 | 同上；入边=1 |
| `87670` | 113263 / 113272 / 113286 / 115174 / 115191 → 5 个测试火 | 1.0 | 40 | 130 | 520 | 260 | **M16 步枪弹**；`HitRollRule #94268`；`Puissance 10`；`TirIndirect` 缺省；`FX_tir_sans_physic` 缺省；入边 8 = 5 火 + 3 个 TMountedWeaponDescriptor |

- 5 发专属弹的 `Name` / `TypeName` / `TypeArme` hash 都是 **3733148**（167 发 DEPRECATED 同组）；`Arme=3`；`Puissance 260`；`Level 3`；`TempsEntreDeuxTirs 0.5`；`TempsEntreDeuxSalves 5.0`；`AngleDispersion 0.1`；`TirIndirect=True`；`TirReflexe=True`；`FX_tir_sans_physic=True`；`FX_vitesse_de_depart 10000`；`FX_frottement 0.001`；`FX_tir_tendu=True`。
- 5 发专属弹**都没有** `FireTriggeringProbability` / `FireDescriptor` / `SmokeDescriptor`（所以每次燃烧不会靠这些字段再点火/生烟）。
- 87670 的 3 个非火入边：`TMountedWeaponDescriptor #70239/#70246/#70250`（分别由 TTurretInfanterieDescriptor #53401/#53408/#53413 引用 → WeaponManager #41317/#41322/#41327 → `Unit_Soldat_US_Leger` / `_SOLO` / `_Lourd`）。**不要原地改 87670**。

### 4.5 `SmokeDescriptor` 的 5 个烟幕单位 → 烟模块 → 地形

| 火模块 | 火单位 | → 烟幕单位（`WorldIndex=8`） | `TSmokeModuleDescriptor` | R raw→m | TTL | Altitude | Terrain | FxModule |
|---:|---|---|---:|---:|---:|---:|---|---|
| 47339 | Fire_Incendie #34434 | **59029** Smoke_FumiIncendie | **81207** | 2600→35 | 70 | 13312 | **LightSmoke #94138** | — |
| 103291 | Fire_NapalmLeger #94570 | **108760** Smoke_FumiNapalmleger | **111291** | 2600→35 | 70 | 13312 | **MediumSmoke #108514** | — |
| 103452 | Fire_NapalmBuratino #94874 | **108802** Smoke_FumiNapalm | **111326** | 5200→70 | 70 | 13312 | **HeavySmoke #108467** | — |
| 103997 | Fire_Napalm #95915 | **108802** Smoke_FumiNapalm | **111326** | 5200→70 | 70 | 13312 | **HeavySmoke #108467** | — |
| 106742 | Fire_NapalmLourd #100861 | **109801** Smoke_FumiNapalmlourd | **111783** | 10400→140 | 70 | 13312 | **HeavySmoke #108467** | — |
| 115174 | WargameFireForTestIA #115171 | **115176** WargameSmokeForTestIA | **115180** | 2600→35 | **40** | **5000** | **HeavySmoke #108467** | **#102854** |
| 115191 | FireWithHighSpreadProba #115188 | **108802** Smoke_FumiNapalm | **111326** | 5200→70 | 70 | 13312 | **HeavySmoke #108467** | — |

- #108802（→ #111326）被 3 个火模块共用。
- 4 个火烟单位（59029、108760、108802、109801）**没有** `FxModule`；115176 有 `#102854`（`SmokeModuleFxLauncherDescriptor`，4 handler）。5 个烟幕单位的入边都只有 `TFireModuleDescriptor.SmokeDescriptor`；没有弹药入边。
- 5 个烟幕单位都是 `WorldIndex=8`、`TypeUnitValue=36`、`SmokeController`、`InitStage=1`；其 `Position.Radius` == `SmokeModule.Radius`（TSmoke 深档 15/15 对账）。

**烟幕地形（`TGameplayTerrain`）三档**：

| 地形 | id | `StealthBonus` | `DissimulationModifierGroundGround` | `…GroundAir` | `SDBMask` | `Height` | `InflammabilityProbability` |
|---|---:|---:|---:|---:|---:|---:|---|
| LightSmoke | 94138 | 3.75 | 20 | 20 | 132 | 25 | 缺 |
| MediumSmoke | 108514 | 4.0 | 25 | 25 | 140 | 25 | 缺 |
| HeavySmoke | 108467 | 4.25 | 30 | 30 | 148 | 25 | 缺 |

> 三档只差上述几项（StealthBonus / Dissimulation 两个 / SDBMask / DebugColor）；都不写 `InflammabilityProbability`。`TSmokeModuleDescriptor.Terrain` 是唯一指向这 3 个地形的 NDF 入边（12 条，TSmoke 深档）。

### 4.6 `OverridenSpreadDescriptor`：4 个 Napalm → 1 个普通火

- 103291 / 103452 / 103997 / 106742 四个 Napalm 火模块全部 `→ #34434 Fire_Incendie`；其它 6 个模块没有字段。
- 若语义为主假设「延烧生成新火时用 override 的 FireModule」，则 Napalm 大火延烧出来的火变成普通火（R 35 m、TTB 4、SpP 0.25/INFP 0.65、带自己的烟 #59029、可继续延烧）——而原始 Napalm 火单位本身仍然是 105–210 m 的强火。
- 无法从数据证明“延烧”到底读不读它（FM-T4）。它的值必须是 `TUniteDescriptor` 火单位；`TFireModuleDescriptor` 仅是该单位的一个模块——写成模块会指错类型。

### 4.7 上游点火链（别的类，但决定火会不会出现）

```text
弹药命中 → TAmmunition.FireTriggeringProbability × (地形 InflammabilityProbability?)
        → 掷骰成功 → TAmmunition.FireDescriptor → 火单位（WorldIndex=7）
        → Modules['FireModule'] → TFireModuleDescriptor
        → 每 TimeBetweenBurns：AmmunitionForBurn → 范围内目标掉血/压制
        → 每隔 TimeBeforeSpreadAttempt / 从 TimeBeforeSpreading 起：掷 SpreadProbability / IsNewFireProbability
        → 新火（按 OverridenSpreadDescriptor 或自身）
```

- `TAmmunition.FireTriggeringProbability`：568 发，0.05–1.0；有 `FireDescriptor` 的 568 发全部也有它。
- `TGameplayTerrain.InflammabilityProbability`：16/31 地形有值（ForetDense 0.8 … ChampFriche 0.05）。它与 `FireTriggeringProbability`、`IgnoreInflammabilityConditions`、本类的 Spread 参数如何相乘/比较**未解**（TInflammable D27c）。
- `TAmmunition.IgnoreInflammabilityConditions`：44 发，全 True、全 `FireTriggeringProbability=1.0`、只落 4 种 Napalm 火。
- `TInflammableModuleDescriptor`：火单位自身 10/10 没有该槽；有/无该槽的单位是否受火伤也不在数据里（D27）。

### 4.8 T-34（#19914）到本类的全部路径

两条可达（BFS 带 `T_MAP` 遍历确认）：

```text
1) Unit_T34_85M #19914
     └ Modules['WeaponManager'] → TModuleSelector #28612 → Default #41579 TWeaponManagerModuleDescriptor
         → TurretDescriptorList → TTurretTwoAxisDescriptor #53659
         → MountedWeaponDescriptorList → TMountedWeaponDescriptor #70664
         → Ammunition → TAmmunition #87906（HE；FireTriggeringProbability=0.1）
         → FireDescriptor → TUniteDescriptor #34434 Fire_Incendie
         → Modules['FireModule'] → TFireModuleDescriptor #47339
             ├ AmmunitionForBurn → TAmmunition #59028（0.5/50）
             └ SmokeDescriptor → TUniteDescriptor #59029 Smoke_FumiIncendie → SmokeModule #81207 …

2) Unit_T34_85M #19914.DeathExplosionAmmo → TAmmunition #20901
     → FireDescriptor → TUniteDescriptor #34434 → 同上 #47339
```

- `#87905`（AP）与 `#81197`（MG）没有 `FireDescriptor`；T-34 没有 `SmokeModule` / 没有 `SmokeDescriptor`；T-34 的 25 个直接模块键里没有 `FireModule`。
- 简言之：**T-34 不能“直接”挂本类；它是通过 HE 弹与死亡爆炸指向的 Fire_Incendie 间接可达**。

### 4.9 与 `TSmokeModuleDescriptor` 兄弟对照

| | TFireModuleDescriptor | TSmokeModuleDescriptor |
|---|---|---|
| 实例 | 10 | 12 |
| 属性 | 13 | 6 |
| 共享字段 | `ControllerName`、`InitStage`、`Altitude`、`TimeToLive`、`Radius` | 同左（值不同） |
| 火独有 | `TimeBeforeSpreading`、`TimeBeforeSpreadAttempt`、`SpreadProbability`、`IsNewFireProbability`、`TimeBetweenBurns`、`AmmunitionForBurn`、`SmokeDescriptor`、`OverridenSpreadDescriptor` | — |
| 烟独有 | — | `Terrain` |
| 宿主 | 10 个火单位（WorldIndex=7） | 15 个烟单位（WorldIndex=8，其中 5 个由本类 SmokeDescriptor 生成） |

- 共用的 5 个字段在烟里另有自己的值（例：Napalm #103997 火 Alt 5200 → 烟 #111326 Alt 13312），改一边不会改另一边。
- **烟没有扩散**：别把火的 8 个独有字段抄到 TSmoke（schema 严格，越界属性会坏对象）。

---

## 5. 典型样本

### 5.1 `Fire_Incendie #34434` → FireModule `#47339`（标准火）

```text
火单位 34434 Fire_Incendie（TUniteDescriptor, WorldIndex=7, Descriptor_Fire_Incendie）
 Modules:
   TypeUnit #47336 (FireTypeUnitController, TypeUnitValue=37)
   Position #47337 (FirePositionController, Radius=2600, ClampInWorld=True, GfxDescriptorPorteur=#18536)
   LinkTeam #47338 (FireLinkTeamController；8 单位共用)
   FireModule #47339  ← 本档案
   ApparenceModel #47340 (FireApparenceController, Depiction→#59030 TTimelyReceiverFactoryCarrier)
   FxModule #47341 (FireFxController；#59031 OnAddToWorld→fx_fire；#59032 OnRemoveFromWorld→fx_fire)

FireModule 47339（全 13 属性）:
  ControllerName 'FireController'   InitStage 1   Altitude 5200
  TimeToLive 60   TimeBeforeSpreading 10   TimeBeforeSpreadAttempt 2
  SpreadProbability 0.25   IsNewFireProbability 0.65
  Radius 2600   TimeBetweenBurns 4
  AmmunitionForBurn → 59028   SmokeDescriptor → 59029   （无 OverridenSpreadDescriptor）

燃烧弹 59028: PD 0.5 / SD 50 / splashPhysical 2600 / splashSuppress 5200 /
             RayonPinned 7800 / HitRollRule #34433 / FX_tir_sans_physic True / Name hash 3733148
烟: 59029 Smoke_FumiIncendie → SmokeModule 81207 (R2600=35m, TTL70, Alt13312, LightSmoke #94138, 无 FxModule)
```

- 入边：523 发 `TAmmunition.FireDescriptor` + 4 个 `OverridenSpreadDescriptor`；T-34 HE #87906 与死亡爆炸 #20901 都在其中。
- 纸面上限（假设每跳半径内全目标全额、从 t=0 起每 4 s 一次）：60/4 = **15 跳** × 0.5 = **7.5 物理**、× 50 = **750 压制**；平均 0.125 物理/s、12.5 压制/s。**未实测。**
- 这是克隆新火的最佳起点（完整 6 槽、6 个兄弟模块齐全、有烟、有原版平衡基准）。

### 5.2 `Fire_NapalmLourd #100861` → FireModule `#106742`（重型 Napalm）

```text
106742: Altitude 5200 | TTL 60 | TBS 1 | TBSP 1 | SpP 1.0 | INFP 0.5 | Radius 15600 (210 m) | TTB 1
        AmmunitionForBurn → 109800 (PD 0.5 / SD 50 / splash 15600 / suppress 18200 / RayonPinned 7800)
        SmokeDescriptor → 109801 Smoke_FumiNapalmlourd → SmokeModule 111783 (R10400=140 m, TTL70, HeavySmoke)
        OverridenSpreadDescriptor → 34434 Fire_Incendie
        Position #106741 Radius 15600
入边: 18 发 TAmmunition.FireDescriptor（如 #91442、#91587、#92351、#92381、#92394、#92479…）
```

- 210 m 火 / 1 s 一跳 → 纸面 60 跳 × 0.5 = **30 物理**、3000 压制（假设全额）——它是 5 个实弹火里最猛的。
- 延烧参数也最激进：TBS 1 / TBSP 1 / SpP 1.0 / INFP 0.5；同时 `OverridenSpreadDescriptor` 让它延烧出来的大概是普通 35 m 火。

### 5.3 `Fire_NapalmLeger #94570` → FireModule `#103291`（唯一缺两个概率字段）

- 缺 `SpreadProbability` 与 `IsNewFireProbability`（9/10 是它们仅有的两个缺）——不是 0。其余：TTL 60、TBS 1、TBSP 1、TTB 3、R 2600（35 m）、Alt 5200、燃弹 108759、烟 108760（MediumSmoke，35 m）、Override→#34434。
- 它是否完全不延烧、还是取引擎默认（可能 0 或 1），未知（FM-T7）。克隆时原样保留。

### 5.4 极端/测试样本（别当模板）

- **Fire_FireTest2 #113269 → #113272**：Altitude **26000**（350 m）、TTL **10**、R **1300**（17.5 m）、SpP .75 / INFP .75、TTB 2；烟缺、Override 缺。
- **Fire_FireTest3 #113283 → #113286**：TTB **10**（全库最慢）、TTL 20、R 5200、Alt 5200。
- **Fire_FireTest1 #113261 → #113263**：Alt **13312**、TTL 40、TTB 5。
- **WargameFireForTestIA #115171 → #115174**：只有 5 槽（无 LinkTeam）；Alt 5000；TTL 40；TTB 1；烟→#115176（WargameSmokeForTestIA，**带 FxModule #102854**）；用 M16。
- **FireWithHighSpreadProba #115188 → #115191**：只剩 3 槽（**无 LinkTeam/ApparenceModel/FxModule**）；SpP 1.0 / TBSP 0.5 / INFP 1.0 / TTB 0.5 / TTL 60 / R 1300（17.5 m）/ Alt 5200；烟→#108802。唯一入边是未挂载的 `TAmmunition #115186`（Arme 3、PD 2.0、SD 100、TirIndirect、FireTriggeringProbability 1.0、NbTirParSalves 20；TAmmunition 深档/ HitRollRule 深档记作 Flamethrower 型）。
- **4 个测试火（FireTest1–3、TestIA）** 外部入边 0，但内部用 M16 #87670 当燃烧弹（1.0/40，splash 130/520）——如果误当模板会得到完全不同的伤害/范围/烟/外观。

### 5.5 与兄弟类的对照样例

`Fire_Napalm #95915 → FireModule #103997`（Radius 13000、TTL 60、Alt 5200、SmokeDescriptor→#108802）→ `SmokeModule #111326`（Radius 5200、TTL 70、Alt 13312、Terrain #108467 HeavySmoke）→ `TGameplayTerrain`。火侧半径 175 m，烟侧 70 m；两个 `Altitude` 不同（5200 vs 13312）——别把火模块的字段当成烟模块的字段。

---

## 6. 怎么用 / 怎么改

### 6.1 先定位（别往单位模块表塞）

本类只在 `WorldIndex=7` 的火单位上。从弹药入手：

```text
你要改的弹（TAmmunition）
  └ FireDescriptor → 火 TUniteDescriptor（例如 Fire_Incendie #34434）
       └ Modules['FireModule'] → TFireModuleDescriptor（例如 #47339）
            ├ AmmunitionForBurn → TAmmunition（伤害/压制/溅射）
            └ SmokeDescriptor → 烟幕 TUniteDescriptor → SmokeModule → TSmokeModuleDescriptor → Terrain
```

T-34：`#19914 → HE #87906 → #34434 → #47339`；另一个入口 `#19914.DeathExplosionAmmo #20901 → #34434`。

### 6.2 只改一发弹的火（推荐，最小克隆面）

以 Fire_Incendie 链为例（在克隆库里做）：

1. **克隆火单位** `#34434 → U′`（clone `TUniteDescriptor`）。它的 `Modules` 6 个值都要换成克隆件，因为多数共享：
   - `TypeUnit #47336 → clone`（私有但建议克隆）；
   - `Position #47337 → P′`（**3 单位共用**，必须 clone；`Radius` 同步）；
   - `LinkTeam #47338 → clone`（8 共用）；
   - `FireModule #47339 → M′`（clone `TFireModuleDescriptor`，改参数）；
   - `ApparenceModel #47340 → clone`（私有；`Depiction` 可共用 #59030）；
   - `FxModule #47341 → clone`（9 共用；或共用，不改 FX）。
2. **改身份**：`U′._ShortDatabaseName`（如 `Descriptor_Fire_MyFire`）、`ClassNameForDebug`（`Fire_MyFire`）、`DescriptorId` 重新生成（不要照抄；旧 DescriptorId 是 16 字节 GUID 风格）。
3. **燃烧弹**：要改伤害就 clone `#59028 → B′`，并对 `M′.AmmunitionForBurn` 指 B′；不改伤害可继续共用 #59028。`PhysicalDamages` / `SuppressDamages` / `RadiusSplash*` 在 B′ 上。
4. **烟**：要改烟就 clone 烟单位 `#59029 → S′`、它的 `SmokeModule #81207 → SM′`（以及 `Position #81206` 若改半径）；否则共用 #59029。
5. **源头弹药**：clone `TAmmunition #87906 → a′`，`FireDescriptor → U′`，`FireTriggeringProbability` 保持 0.1 或为测试设 1.0；接到克隆的 `TMountedWeaponDescriptor #70664`（或换到另一个挂载）上，并把 T-34 的 `WeaponManager` 备弹/挂载指向 a′（或做独立测试单位）。
6. **别忘**：`U′.Modules` 的 `FireModule` 值指 M′，`Position` 值指 P′；若只改 M′ 而共用原 U（`#34434`）会波及 523 发弹药。

### 6.3 改火场参数（配方）

| 目标 | 改哪里 | 备注 |
|---|---|---|
| 更久/更短燃烧 | `TimeToLive` | clone；按秒（推断） |
| 更宽/更窄 | `Radius` + `Position.Radius`；视 FM-T1 结果同步 `AmmunitionForBurn.RadiusSplashPhysicalDamages`（与可选的 `RadiusSplashSuppressDamages`） | 三处原版相等（5 实弹火） |
| 更痛/更弱 | clone `AmmunitionForBurn`，改 `PhysicalDamages` / `SuppressDamages` / `RadiusSplash*` | 别改 #34433（266 发共用） |
| 更快/更慢的伤害节奏 | `TimeBetweenBurns` | 0.5–10；改小更强 |
| 更容易/更不易延烧 | `SpreadProbability`、`IsNewFireProbability`、`TimeBeforeSpreading`、`TimeBeforeSpreadAttempt` | 语义未证；做 FM-T3 |
| 改变延烧出来的火 | `OverridenSpreadDescriptor`（→ 另一个火单位）或去掉 | 未证；做 FM-T4 |
| 换烟/改烟范围时长 | `SmokeDescriptor` → 烟单位；改烟单位的 `SmokeModule`（`TSmokeModuleDescriptor`）与 `Position.Radius` | 火单位 4 个无 Fx；测试烟 #115176 可见 |

### 6.4 全局 vs 单发

- **直接改 `#34434` / `#47339`**：改的是所有 523 发 `FireDescriptor→#34434` 的弹药 + 4 个 Napalm 的延烧覆盖 + 所有经 `OverridenSpreadDescriptor` 生成的火。作为“全游戏标准火烧”改可以，但要清楚影响面。
- **只想改一发弹**：clone 火链 + clone 那发弹，改它的 `FireDescriptor`。**不要** clone `#34434` 后还让别的地方共用它的模块。
- **改 `#87670` 要停手**：它是美军 M16 步枪弹，同时被 3 个步兵挂载用；5 个测试火也只是借用它当燃烧弹。

### 6.5 延烧/禁延烧的候选实验臂

- `SpreadProbability=0`：若它是总开关 → 永不扩散；若它是乘数（0.25 标准火只有 25%）→ 也许仍会偶尔扩散。
- `TimeBeforeSpreading ≥ TimeToLive`：在第一次尝试前火已到期 → 等价于不延烧（如果 TBS 是首次延迟）。
- 删字段：未测（Toolkit: Unset≠0），**不要**在原版上试。
- 以上都要做 FM-T3 的两臂对照（0 vs 原值、1 vs 原值）来确认。

### 6.6 写对象时的检查单

- [ ] U′ 的 6/5/3 个槽是否完整；共享兄弟件（Position #47337、LinkTeam #47338、FxModule #47341）是否 clone。
- [ ] `M′.Radius == P′.Radius`（并且是否要同步 B′ 的 splash）。
- [ ] `SmokeDescriptor` 指 `TUniteDescriptor`（烟单位）不是 TSmoke 模块；改了烟半径/时长是否 clone 了烟单位的 SmokeModule + Position。
- [ ] `OverridenSpreadDescriptor` 指 `TUniteDescriptor`（火单位）不是 TFireModuleDescriptor；Napalm 四火保留它，标准火没有。
- [ ] `SpreadProbability` / `IsNewFireProbability` 缺失（#103291）不要填 0。
- [ ] `ControllerName='FireController'`、`InitStage=1` 不改。
- [ ] 不用 FireTest1–3 / TestIA / HighSpread 当模板；不用 87670 的数值当平衡基线。
- [ ] clone 前确认目标对象的引用计数（#34434 523+4、#59028 专属 1、#87670 8 条、#108802 3 条、#111326 3 条）。

---

## 7. 坑（按踩到概率排序）

1. **名字陷阱**：`TFireModuleDescriptor` 不是武器开火模块，也不是 `TFiringHappening`。旧浅层翻成「开火模块描述符」是望文生义。
2. **不是发射器**：不会生成第一团火；第一团火来自 `TAmmunition.FireDescriptor`（568 发）命中后按 `FireTriggeringProbability` 生成火单位。不要把它加进 T-34 的模块表。
3. **不是伤害源**：伤害/压在 `AmmunitionForBurn` 的 TAmmunition 上。要调 DPS：clone B′ + 改 `PhysicalDamages` / `SuppressDamages` + 调 `TimeBetweenBurns` / `TimeToLive`。
4. **共享雷区**：#34434 Fire_Incendie 被 523 发弹药 + 4 Override 引用；改 #34434 / #47339 会波及全部。克隆火单位时把 6 个兄弟模块也 clone（Position #47337×3 / LinkTeam #47338×8 / FxModule #47341×9 共享）。
5. **Radius 三处**：FireModule.Radius == Position.Radius（10/10）== 专属燃烧弹 RadiusSplashPhysicalDamages（5/5）。少同步一处是否生效未测（FM-T1）。燃烧弹另有 `RadiusSplashSuppressDamages`（1.17–4×）与 `RayonPinned 7800`。
6. **5 发专属燃烧弹叫 DEPRECATED 但必须用**：名字是 hash 3733148（167 发同组），0 挂载，却正是 5 个实弹火的唯一 `AmmunitionForBurn`。不要“清理”成普通弹药。
7. **测试火 / HighSpread 不能当模板**：FireTest1–3、TestIA 用 M16 #87670（1.0/40，splash 130/520），外部 0 入边；HighSpread 只剩 3 槽（无 LinkTeam/Apparence/Fx），唯一引用是未挂载的 #115186。
8. **缺字段不是 0**：#103291 缺 `SpreadProbability` 与 `IsNewFireProbability`；Unset≠0（Toolkit）。不要补默认后保存；FM-T7 未跑。
9. **OverridenSpreadDescriptor 拼写是 Overriden（单 d）、prop 1406（后加）**；目标必须是 `TUniteDescriptor` 火单位，不是 TFireModuleDescriptor。只有 Napalm 4 个填；语义（延烧新火用它）是主假设、未测（FM-T4）。
10. **SmokeDescriptor 的目标是烟幕单位 `TUniteDescriptor`，不是 `TSmokeModuleDescriptor`**；火烟 5 个与弹药烟 9 个互不相交。4 个火烟单位没有 FxModule（很可能是不可见隐蔽区）；只有测试烟 #115176 有 `FxModule #102854`。
11. **四个“概率”不是一个东西**：`TAmmunition.FireTriggeringProbability`（点火）≠ `SpreadProbability`（本类扩散）≠ `IsNewFireProbability`（本类“新火”）≠ `TGameplayTerrain.InflammabilityProbability`（地形）。
12. **时间单位未实测**：TTL/TBS/TBSP/TTB 只有「0.2 s tick 的整数倍」+ FIREFIGHTER 日志 5 tick/s 的旁证。没测前别把 60 当硬结论。
13. **别改 ControllerName / InitStage**：全库唯一值；无 TModuleSelector；本类从不经 selector。
14. **极端输入未测**：TTL=0、负值、超大半径、删字段、把 `AmmunitionForBurn` 换成别的弹 —— 只在克隆库里做。
15. **10 个火单位没有 Inflammable 槽**：它们本身不是可被点燃的“单位”；别加这个槽来“让它能被烧”。火/烟单位的兄弟模块与 `Position.Radius` 的关系见 §2.4 与 TPosition 深档。
16. **烟幕地形不是火模块直接引用**：`Terrain` 在烟单位的 `TSmokeModuleDescriptor` 上（3 个烟幕地形）；改火模块的字段不会改地形。
17. **T-34 可达不等于直接挂**：路径是 HE 弹 #87906 与 DeathExplosionAmmo #20901 → #34434 → #47339；T-34 的 `Modules` 里没有 FireModule。
18. **旧档案/标签里的 `TimeBeforeSpreadAttempt=时间扩散`、`TimeBetweenBurns=时间间隔` 并非权威**（`zh_labels.json`）；它们只是中文旧标签。

---

## 8. 证据（全量只读重算，2026-12-21）

- **实例**：class_id=142；10 个对象 `47339, 103291, 103452, 103997, 106742, 113263, 113272, 113286, 115174, 115191`；13 个声明属性（prop 800–811、1406）；填充：ControllerName/InitStage/Altitude/TimeToLive/TimeBeforeSpreading/TimeBeforeSpreadAttempt/Radius/TimeBetweenBurns/AmmunitionForBurn 10/10，SpreadProbability/IsNewFireProbability 9/10，SmokeDescriptor 7/10，OverridenSpreadDescriptor 4/10。与 `schema_reference.json` objects=10、13 props 逐项吻合。
- **入边**：全对象所有 prop 的 ObjectReference 递归扫描（List / MapList / Map）；`TFireModuleDescriptor` 只被 `TUniteDescriptor.Modules['FireModule']` 引用 10 条 → 10 个火单位各 1；`TModuleSelector.ControllerName='FireController'` 0 个；无其它类。
- **火单位**：10 个 `TUniteDescriptor` 全 `WorldIndex=7`；8 个 6 槽（TypeUnit/Position/LinkTeam/FireModule/ApparenceModel/FxModule），#115171 5 槽（无 LinkTeam），#115188 3 槽（无 LinkTeam/ApparenceModel/FxModule）；10/10 都没有 `Inflammable` 槽。
- **出边**：AmmunitionForBurn 10 → 6 个 TAmmunition；SmokeDescriptor 7 → 5 个 TUniteDescriptor（烟）；OverridenSpreadDescriptor 4 → 1 个 TUniteDescriptor（#34434）；合计 21 条 → 12 个不同目标。
- **Radius 相等**：10/10 `FireModule.Radius == Position.Radius`；5/5 专属燃烧弹 `RadiusSplashPhysicalDamages == FireModule.Radius`；#87670 否（130/520）。
- **AmmunitionForBurn 入边**：59028←47339、108759←103291、108801←103452、108919←103997、109800←106742 各 1 条且只有这条；87670 入边 8 条 = 5 火 + TMountedWeaponDescriptor #70239/#70246/#70250（owner：#53401/#53408/#53413 → WeaponManager #41317/#41322/#41327 → Unit_Soldat_US_Leger / _SOLO / _Lourd）。
- **专属燃烧弹数值**：PD 0.5 / SD 50（全 5）；`RadiusSplashSuppressDamages` 5200 / 10400 / 10400 / 15600 / 18200；HitRollRule #34433；RayonPinned 7800；PorteeMaximale 208000；TempsEntreDeuxTirs 0.5；Puissance 260；Level 3；TirIndirect/TirReflexe: True；FX_tir_sans_physic: True；没有 FireTriggeringProbability/FireDescriptor/SmokeDescriptor。#87670：PD 1.0、SD 40、splash 130/520、RayonPinned 260、HitRollRule #94268。
- **SmokeDescriptor 7 → 5 烟单位**：59029→SmokeModule 81207（LightSmoke #94138，R2600=35 m，TTL70，Alt13312）；108760→111291（MediumSmoke #108514，R2600）；108802→111326（HeavySmoke #108467，R5200=70 m；3 个火模块共用）；109801→111783（HeavySmoke，R10400=140 m）；115176→115180（HeavySmoke，R2600，TTL40，Alt5000，FxModule #102854）。59029/108760/108802/109801 均无 FxModule。5 个烟单位入边仅本字段。
- **OverridenSpreadDescriptor**：4/10 只在 103291（Leger）、103452（Buratino）、103997（Napalm）、106742（Lourd）；全 → #34434 Fire_Incendie；其余 6 个（含 Incendie 本体）没有。
- **火单位入边**：`TAmmunition.FireDescriptor` 568 条 → 6 火（523/18/13/11/2/1）；有 FireDescriptor 的 568 发同时全部有 FireTriggeringProbability（0.05:128、0.1:280、0.15:2、0.2:21、0.25:24、0.3:68、1.0:45）；Override 4 条；4 个火单位 0 外部入边（113261、113269、113283、115171）；#115188 只有 #115186（未挂载）。
- **InitStage**：声明者只有 TFireModuleDescriptor（10/10=1）、TSmokeModuleDescriptor（12/12=1）、TIAStratModuleDescriptor（78/78=2）、TModuleSelector（78 selector=2，仅 IAStrat）。
- **T-34 链**：BFS 含 T_MAP：#19914→DeathExplosionAmmo #20901→FireDescriptor #34434→Modules→#47339→{AmmunitionForBurn #59028, SmokeDescriptor #59029}；#19914→Modules→#28612→Default #41579→TurretDescriptorList #53659→MountedWeaponDescriptorList #70664→Ammunition #87906→FireDescriptor #34434。#87905/#81197 无 FireDescriptor。
- **EXE**：`TFireModuleDescriptor` RTTI 0x1EE7978、`TFireModule` 0x1EE79A8、`TFireDatabase` 0x1EE78E0、`TFireDatabaseImpl` 0x1EE794C、`TFireSparseDatabase` 0x1EE79CC、`TFireSparseDatabaseImpl` 0x1EE7A44（`archive/shelved/reverse_engineering/re_rtti.txt:8520–8527`；字节扫描复现）。属性名字符串块 TFireModuleDescriptor 在 WarGame3.exe 文件偏移 0x15C1780（含 Altitude / TimeToLive / TimeBeforeSpreading / TimeBeforeSpreadAttempt / SpreadProbability / IsNewFireProbability / TimeBetweenBurns / AmmunitionForBurn / OverridenSpreadDescriptor）；FireControllerName 0x15A59C0；FireModuleName 0x15AC950；另有 `CanSpread`、`SpreadKey` 字符串。
- **运行时旁证**：rd_mod FIREFIGHTER（2026-12-10 实测，日志 `archive/research/rd_mod-src/development/logs/2026-12-10-firefighter.md`）——World7 火焰 = 基础 TUnite vtable 199D9A8 + TFireModule vtable 19B3A84，不是战斗单位；原生消失事件（AFEB30，原因 0xFFFFFFFF）可熄灭；消失后可用 CreateUnit 生成烟幕；游戏 5 tick/模拟秒（0.2 s/tick，日志表 50 tick=10 秒）；到期分支 C71A10..C71A30。native.h 0x2037d34+7*0x50 是火单位表。
- **0.2s tick 对照**：所有 TimeToLive / TimeBeforeSpreading / TimeBeforeSpreadAttempt / TimeBetweenBurns 都是 0.2 的整数倍 → 与“秒”相容。
- **旧浅层**：`docs/UNIT_SCHEMA.md:402` 列 10 实例 / 13 属性但只展示 6 个名字；`docs/modules/01-weapons.md:172` 只统计 AmmunitionForBurn 入边 10→6；`zh_labels.json:1554` 中文名“开火模块描述符”——均只作索引，不作语义证据。
- **社区**：WGRD-Mod-Toolkit `weapons.md:87–89` 把 `Sets fires` / `Lays smoke` 列成弹药的 gameplay 开关，并称 `FireTriggeringProbability` 是 fire-chance input；`effects.md`、`units.md` 查过**无本类字段**。rd_mod DATA_MODEL.md:114 只一句「FireModule | TFireModuleDescriptor | 10 | 火焰蔓延/燃烧弹」。WGRD Wiki“ナパーム活用法”（403）与 ResidentMario 手册只有一般性说明，未给出本类字段语义。

---

## 9. 实验规格（全部 `not_run`；由 lead 统一测试通道执行）

> 通用底座：在克隆库里复制 `Fire_Incendie` 全链（U′/M′/P′/B′/烟 S′+SM′），克隆 `TAmmunition #87906→a′`（`FireDescriptor→U′`，`FireTriggeringProbability→1.0`）接到克隆挂载/单位；原版不动。除特别说明，读数为每 0.2 s 的 HP/压制、World7 火单位出现/消失、以及画面/UI。

| id | 优先级 | 核心操作 | 想回答 / 预期 |
|---|---|---|---|
| **FM-T1** | P0 | 五臂：A 只改 M′.Radius 2600→5200；B 只改 P′.Radius；C 只改 B′.RadiusSplashPhysicalDamages（可同改 suppress）；D 三处同改；E 基线。目标静止在距中心 20/30/40/60 m，记掉血/压制与可见火范围。 | 谁决定**真实伤害范围**：若只有 C 扩大 35–70 m 内掉血 → 弹药 splash 说话；A/B 也变 → 对应字段被读。同时看视觉/选择圈跟谁。 |
| **FM-T2** | P0 | A 基线；B M′.TimeToLive 60→10；C M′.TimeBetweenBurns 4→1；D B′ PD 0.5→5.0 & SD 50→500；E TTL10+TTB1。记掉血跳数/间隔与火消失 tick。 | TTL 是否寿命（B 应 ~10 s/50 tick 后消失）、TTB 是否结算间隔（C 应 ~每 1 s 一次）、B′ 数值是否被读（D 每跳变大）。 |
| **FM-T3** | P0 | 标准火在 ForetDense（0.8）只造一处火；A 基线（TBS10/TBSP2/SpP.25/INFP.65）；B SpP→1.0；C SpP→0.0；D TBS→1；E TBSP→1（或 0.5）；F INFP→0.0；G INFP→1.0。统计 60 s 内新火数/距离。 | 判定 SpreadProbability / IsNewFireProbability 的精确角色：B 增 C 无；D 首次更早；E 尝试更密；F/G 改变新火数 → INFP=生成新火概率。 |
| **FM-T4** | P1 | A：克隆 Fire_Napalm #95915 链（M′=103997）保留 Override→#34434，起火后看新火是 35 m Fire_Incendie 还是 175 m Napalm。B：去掉 Override（或指回自身）。C：把 Override→Fire_FireTest1 #113261。 | 证明 OverridenSpreadDescriptor 是否「延烧出来的新火用谁的 FireModule」。A 预期普通火；B 预期保持 Napalm 大火；C 预期 FireTest1 参数（35 m、TTL40、TTB5）。 |
| **FM-T5** | P1 | A 默认 SmokeDescriptor→59029；B 去掉 SmokeDescriptor；C 改→115176（带 Fx 的可见烟）；D clone 59029/SM 81207 把 SM′.Radius 2600→10400、TTL 70→20 并同步 Position。纯读采样（WorldIndex=8 单位出现/消失 tick、半径、隐蔽/发现距离）。 | SmokeDescriptor 何时生烟（火生成时/燃烧中/熄灭时）、生的是不是独立烟幕单位；TSmoke 的 Radius/TTL/Terrain 是否决定其效果。C 应肉眼可见。 |
| **FM-T6** | P1 | 克隆链里：A 基线 B′；B PD→5.0；C SD→500；D splash 2600→5200 & suppress→10400；E M′.AmmunitionForBurn→#87670；F 换 clone 的普通 HE #87906。看 20/30/40/60 m 目标每跳掉血/压制。 | 确认燃烧伤害确实在 TAmmunition 的哪些字段（PD/SD/splash）；E 预测变 1.0/40 且范围骤降（130=1.75 m 物理 / 520=7 m 压制）；F 变普通 HE。 |
| **FM-T7** | P2 | Fire_NapalmLeger 链（U′=clone #94570，M′=clone #103291，A′→U′）：A 原样缺 SpP/INFP；B 补 0.25/0.65；C 补 0/0；D 补 1/1。60 s 新火数。 | 缺字段的真实默认：A≈C→默认 0；A≈B/D→引擎另定；B/C/D 变化 → 可补字段控制。 |
| **FM-T8** | P3 | 克隆 #47339：A ControllerName→乱串/'FireModule'；B InitStage→2；C 删 InitStage；D 原样。看起火是否正常、是否报错。 | 是否硬校验、InitStage 是否被消费。低优先，除非 FM-T1/T2 发现读不到字段。 |

---

## 10. 开放问题（未解决）

1. **TimeBeforeSpreading / TimeBeforeSpreadAttempt 的确切计时语义**：#47339 是 10 / 2，Napalm 是 1 / 1，HighSpread 是 1 / 0.5。是“首次延迟 + 重复间隔”还是别的？从何时起算？单位真是秒吗？（所有值是 0.2 tick 整数倍，但不证明。）FM-T3 未跑。
2. **SpreadProbability 与 IsNewFireProbability 各管哪一段**：前者是“这次尝试会否延烧”、后者是“延烧出来的是新火实体还是旧火复燃/增强”？为什么标准火 0.25/0.65（≈16.25% 每次尝试），Napalm 1.0/0.5，HighSpread 1/1？缺字段的 #103291 默认是什么？（FM-T7）
3. **OverridenSpreadDescriptor 的消费语义**：主假设=延烧生成新火用该 `TUniteDescriptor` 的 FireModule（4 个 Napalm → 普通 35 m 火）。也可能是别的（覆盖自身、只影响动画/提示）。指到非火单位/模块会怎样？为什么只有 Napalm 4 个填、prop id 1406 是后加的？（FM-T4）
4. **Radius 到底控制哪件事**：FireModule.Radius、Position.Radius（10/10 相等）、AmmunitionForBurn.RadiusSplashPhysicalDamages（5/5 相等）三者相同；另有 RadiusSplashSuppressDamages（1.17–4×，5200/10400/10400/15600/18200）、RayonPinned 7800。伤害判定/延烧搜索/视觉火焰/选择范围各看谁？测试火 #87670 的 130/520 与火半径不等说明不是硬约束。（FM-T1/T6）
5. **SmokeDescriptor 何时生成烟、烟是否独立**：火一生成即在中心生成？燃烧中反复生成？还是熄灭时（FIREFIGHTER 的自制逻辑是消失后生成 60mm 烟）？烟 TTL 70 > 火 TTL 60，谁先走？4 个默认火烟无 FxModule → 很可能只是不可见的隐蔽区，黑烟来自火自身 fx_fire？115176 是带 Fx 的可见测试烟。是否真的增加隐蔽？（FM-T5）
6. **Altitude 控制什么**：TSmoke / TFire 共有的 5200/13312/26000/5000（÷74.2857 = 70/179.2/350/67.3 m）。烟柱高？粒子发射高度？遮蔽高度？仅渲染？FireTest2 的 26000 在测什么？改它会影响半径/遮挡/命中吗？TSmoke 深档 SM-T3 也未跑。
7. **AmmunitionForBurn 的逐跳结算细节**：每 TTB 真的对半径内每个目标“打一发”吗？它自己的 TempsEntreDeuxTirs=0.5、PorteeMaximale=208000、TirIndirect=True、HitRollRule #34433 是否被读？伤害随距离衰减吗？打友军/建筑吗？吃装甲/掩体吗？纸面 DPS 只是假设。
8. **燃烧时间与延烧边界**：扩散出来的新火是否重新拿满 TTL？旧火会被延烧刷新吗？TTL 是否受天气/水/雨影响？火单位没有 Inflammable 槽会不会互相伤害？TGameplayTerrain.InflammabilityProbability 与 SpreadProbability / IsNewFireProbability 是乘法还是别的合成？
9. **5 发专属燃烧弹为什么叫 DEPRECATED（hash 3733148）、0 挂载却又被强制使用**：有 28 个字段、缺 WeaponCursorType/Caliber 等；换成普通 HE 当 AmmunitionForBurn 会丢什么（FX_tir_sans_physic=True 是不是“只结算伤害不发弹”的关键）？
10. **4 个测试火 + HighSpread 的意图**：FireTest1–3、TestIA 的 TUniteDescriptor 外部入边 0，用 M16 弹、无烟/无 Override；HighSpread 只有 3 槽、被未挂载的 #115186 引用。是开发残留、还是被 scenario/脚本/硬编码使用（非 ObjectReference 不被 NDF 扫描看到）？TIntrinsicCall_2Param 深档里 #113268 与 Fire_FireTest1 有关，但不是 TUniteDescriptor 的入边。
11. **InitStage / ControllerName 是否硬校验**：Fire/Smoke=1、IAStrat=2；本类无 selector。改成别的会怎样？不测也无大碍（FM-T8）。
12. **HighSpread 为什么只剩 3 槽**（无 LinkTeam/ApparenceModel/FxModule）：是没有可见外观、仍然生效的纯逻辑火，还是被裁到不能运行？它会被引擎渲染成什么？
13. **火生烟的“可见效果”**：4 个火烟单位无 FxModule 且烟单位 ApparenceModel 落到空 mesh（TSmoke 深档 §5.3）。若只是不可见隐蔽地形，SmokeDescriptor 对玩家到底表现为什么？——本档案不把“火生烟”当已证视觉现象。
14. **T-34 的 DeathExplosionAmmo #20901 用 0.1 概率 → 34434**：死亡爆炸时是否真按概率生成火场？它和 HE 命中共用同一火；想只改“被打中起火”还是“被打爆起火”需要拆 FireDescriptor 的克隆。

---

## 11. 来源

**仓库内**

- `docs/modules/DEEP_PLAN.md` §2（深度标准）
- `data/reports/schema_reference.json` → `TFireModuleDescriptor`（10 objects / 13 props / fill / samples）
- `docs/modules/00-overview.md`（T-34 链、距离换算）、`docs/modules/01-weapons.md:170–172`（旧浅层只统计 AmmunitionForBurn 10→6）、`docs/UNIT_SCHEMA.md:175,393,402`、`docs/NDF_DATA_GRAMMAR.md` §4.2
- `docs/modules/deep/TInflammableModuleDescriptor.md` §4.1–4.6 + `.json`（FireTriggeringProbability 568、FireDescriptor 568→6、Napalm 44、地形 16/31、D27c）
- `docs/modules/deep/TSmokeModuleDescriptor.md` §4.3, §5.2, §6 + `.json`（火→烟 7→5、火烟无 Fx、三档地形、与火对照）
- `docs/modules/deep/TPositionModuleDescriptor.md:26,153,187,320` + `.json`（25 个火/烟 Radius==模块 Radius；控制器/共享）
- `docs/modules/deep/TUniteDescriptor.md:35–39,50–51,66–68,202–208,370–377,452,507` + `.json`
- `docs/modules/deep/TLinkTeamModuleDescriptor.md:168–174,262` + `.json`（3 个无 LinkTeam 的测试火/烟）
- `docs/modules/deep/TAmmunition.md:39–64,475,589–590` + `.json`（FireDescriptor 568→6、DEPRECATED 5 + M16 87670）
- `docs/modules/deep/TGameplayTerrain.md:229,275` + `.json`（InflammabilityProbability 16/31）
- `docs/modules/deep/TFiringHappening.md` + `.json`（对照）
- `docs/modules/deep/TTypeUnitModuleDescriptor.md:237,311`（火/烟 TypeUnit 36/37）
- `docs/modules/deep/TApparenceModelModuleDescriptor.md`（烟/火 Apparence 共用特征）
- `archive/research/rd_mod-src/development/docs/FIREFIGHTER.md` + `development/logs/2026-12-10-firefighter.md`（World7、vtable、原生消失、50 tick=10 s）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:114`（FireModule | TFireModuleDescriptor | 10 | 火焰蔓延/燃烧弹）
- `archive/research/rd_mod-src/development/tools/runtime/firefighter/native.h`（0x19b3a84、AFEB30、C71A10）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md:87–89`（Sets fires / Lays smoke、FireTriggeringProbability）；`effects.md`、`units.md`（查过：无本类字段）
- `archive/shelved/reverse_engineering/re_rtti.txt:8520–8527`（TFireModuleDescriptor/TFireModule/TFireDatabase/TFireSparseDatabase）
- `archive/shelved/bigmek_data/schema/class_schema_all.json` → TFireModuleDescriptor（旧数据 10/13，与现库一致）
- `archive/shelved/projects/editor/zh_labels.json:385–390,1554`（旧中文标签）

**社区/外部**

- WGRD Wiki「コラム」ナパーム活用法：<https://wikiwiki.jp/wargame-rd/%E3%82%B3%E3%83%A9%E3%83%A0>（web_search 摘要：Napalm 持续伤害/压制/遮视；直接 fetch 403）——没有逐字段语义。
- ResidentMario · Wargame Internal Values Manual：<https://github.com/ResidentMario/wargame>（web_search 返回 PDF 片段；通用距离 ÷74.285714 与 FireTriggeringProbability/IgnoreInflammabilityConditions 旧释义）——**没有** TFireModuleDescriptor 的字段表。
- 查过没找到：web_search `TFireModuleDescriptor` / `IsNewFireProbability` / `TimeBeforeSpreadAttempt` / `OverridenSpreadDescriptor`（无 WGRD 相关命中）；archive 全量 grep；WGRD-Mod-Toolkit units.md / effects.md / weapons.md 无本类字段；rd_mod docs 无本类字段说明。

---

## 12. 复算（只读）

用 `core/ndf.py` 即可重现全部计数（临时脚本不入仓库）：

```python
import sys, collections
sys.path.insert(0, r"D:\DeepSeek Harnees\WarGame Red Dragon\core")
import ndf
n = ndf.load(r"D:\DeepSeek Harnees\WarGame Red Dragon\data\ndf\everything.ndfbin")
cn = lambda o: n.classes[o.class_id]
pn = {p.id: p.name for p in n.properties}
fires = [o for o in n.objects if cn(o) == "TFireModuleDescriptor"]
print(len(fires))                                   # 10
for o in fires:
    d = {pn.get(pid): v for pid, v in o.props}
    print(o.id, d["Radius"].value, d["TimeToLive"].value,
          d.get("SpreadProbability").value if d.get("SpreadProbability") else None,
          d.get("SmokeDescriptor").value[0] if d.get("SmokeDescriptor") else None)
```

验证点（本档案已复算）：`TFireModuleDescriptor` 10 个；13 个声明属性；10 条直接入边全来自 `TUniteDescriptor.Modules['FireModule']`；出边 21 条（AmmunitionForBurn 10 / SmokeDescriptor 7 / OverridenSpreadDescriptor 4）；`Radius == Position.Radius` 10/10；5 发专属燃烧弹 `RadiusSplashPhysicalDamages == Radius`；568 发 `TAmmunition.FireDescriptor` → 6 火（523/18/13/11/2/1）；`SmokeDescriptor` 7 条 → 5 个烟单位；`OverridenSpreadDescriptor` 4 条 → 只有 #34434；4 个火单位 0 外部入边。

---

### 变更记录

- 2026-12-21 · deep-firemodule · 初版深档（data/modules/deep/TFireModuleDescriptor.json + 本文件）。全部数据由 `data/ndf/everything.ndfbin` 只读重算；未进游戏、未改 NDF；tests 全 `not_run`。
