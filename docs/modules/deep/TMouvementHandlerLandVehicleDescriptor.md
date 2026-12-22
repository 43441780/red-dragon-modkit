# TMouvementHandlerLandVehicleDescriptor 深度档案（动力表 · 陆/步/舰）

> 状态：**needs_test**（结构 / 计数 / 引用 / 分布 / 共享 = 确定；`VitesseCombat` 读取优先级、`TerrainsToIgnoreMask` 位义、缺省回退、加速度绝对显示 = 未验证；全部 tests = **not_run**）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），所有计数为本轮回库重算。  
> 标本：`Unit_T34_85M #19914` → handler `#36088`。机器可读版：[TMouvementHandlerLandVehicleDescriptor.json](../../../data/modules/deep/TMouvementHandlerLandVehicleDescriptor.json) · 作者 deep-moveland · 2026-12-21

## 1. 一句话 & 它怎么挂到单位

**一句话**：211 个 `TMouvementHandlerLandVehicleDescriptor` 通过 211 个 `MouvementHandlerController` selector，为 **1,663 个 `TUniteAuSolDescriptor`** 提供基础速度、公路加成、加减速、半转时间与移动类别；类名虽叫 LandVehicle，实际也管 **372 个步兵** 与 **32 艘舰船**。

```text
Unit_T34_85M #19914   (TUniteAuSolDescriptor)
├─ UnitMovingType = 5 ; VitesseCombat = 2600.0
└─ Modules["MouvementHandler"] → TModuleSelector #22640
      ControllerName = "MouvementHandlerController"
      Selection      = [ #34410 ]      # 全库 2,204 个 MouvementHandler selector 全用这个 filter
      Default        → TMouvementHandlerLandVehicleDescriptor #36088   (83 units 共用)
            ├─ Maxspeed 2600.0              → 50 km/h
            ├─ SpeedBonusOnRoad 1.2000000   → road = 50 × (1+1.2) = 110 km/h
            ├─ TempsDemiTour 5.0
            ├─ MaxAcceleration 1300.0 ; MaxDeceleration 2600.0
            ├─ UnitMovingType 5
            └─ CriticalEffectModule → TCriticalEffectModuleDescriptor #34437
```

- **引用拓扑**：211 个 handler 各自被恰好 1 个 `TModuleSelector.Default` 引用，211 个 selector 与 211 个 handler 一一对应；这些 selector 再被 1,663 条 `unit.Modules['MouvementHandler']` 引用（可共享给多单位）。全库指向这 211 个 handler 的 ObjectReference **只有这 211 条 Default**；没有其他字段/类直引，没有 unit 直挂。
- **全部 selector**：`ControllerName` 全为 `"MouvementHandlerController"`，`Selection` 长度全 1、全为 `[#34410]`；`#34410.Condition → #47305 TModuleSelectorCondition_OR(A #47302 ParamId 11→1, B #47303 ParamId 11→2)`。这是 P11 场景条件，不区分车型。
- **全部 2,204 个 `TUniteAuSolDescriptor`** 都有 `Modules['MouvementHandler']` → `TModuleSelector` → `Default`（无直挂）：本类 **1,663** + `TMouvementHandlerAirplaneDescriptor` **279** + `TMouvementHandlerHelicopterDescriptor` **262** = 2,204。直升机/固定翼不属本类。
- **单位字段一致**：`handler.UnitMovingType == unit.UnitMovingType` 全库 **2,204/2,204**（陆上 1,663/1,663）。
- **全部 211 个 handler 都在使用**：没有无主对象可当"安全模板"；#36088 与 selector #22640 各被 83 单位共享。

## 2. 覆盖与共享（回库重算）

### 2.1 `UnitMovingType` 分布

| UnitMovingType | 含义（schema） | handler 数 | 单位数 | 速度换算 | 常见 `CriticalEffectModule` |
|---:|---|---:|---:|---|---|
| 1 | 步兵 | 4 | 372 | km/h = raw / 78 | #34537 Infanterie |
| 2 | 轮式重 | 8 | 49 | km/h = raw / 52 | #35338 Roues |
| 3 | 轮式轻 | 49 | 293 | km/h = raw / 52 | #34411 ToutTerrain |
| 5 | 履带 | 63 | 516 | km/h = raw / 52 | #34437 Chenilles |
| 7 | 两栖轮 | 24 | 143 | km/h = raw / 52 | #34411 ToutTerrain |
| 8 | 两栖履 | 35 | 258 | km/h = raw / 52 | #34437 Chenilles |
| 9 | 舰船 | 28 | 32 | 节 = raw / 520 / 1.852（km/h = raw / 520） | #43388 / #43401 / #43434 三船表 |
| **合计** | | **211** | **1,663** | | |

- 无 `UnitMovingType=4` 或 `6` 的本类 handler（6 是直升机；4 在全库无本类实例）。
- 372 步兵 + 32 舰船 = 404 个"非车辆"单位也走本类。**不能把本类当纯 "车" 表，也不能一律 ÷52。**

### 2.2 共享 Top 20（按单位数）

| handler | 单位数 | 示例单位 | MT | 基础 km/h | 公路 km/h |
|---:|---:|---|---:|---:|---:|
| #34546 | 122 | Unit_2eme_REP | 1 | 20 | — |
| #34850 | 97 | Unit_ANZ_MILAN | 1 | 15 | — |
| #36088 | 83 | Unit_CMD_Chonma_ho_NK | 5 | 50 | 110 |
| #34558 | 80 | Unit_2eme_REP_FAMAS | 1 | 25 | — |
| #34865 | 73 | Unit_ANZ_NZSAS | 1 | 30 | — |
| #34648 | 58 | Unit_AMX105_Mk61_NL | 5 | 60 | 110 |
| #35272 | 38 | Unit_BMP2 | 8 | 65 | 110 |
| #35851 | 37 | Unit_C1_Ariete_ITA | 5 | 65 | 110 |
| #34951 | 33 | Unit_ASLAV25_ANZ | 7 | 100 | 150 |
| #35101 | 28 | Unit_AufkPz_BRM1 | 8 | 60 | 110 |
| #36102 | 26 | Unit_CMD_KM113A1_CP_ROK | 8 | 65 | 110 |
| #34905 | 25 | Unit_AR59_M40A1_ITA | 3 | 70 | 150 |
| #34583 | 24 | Unit_9K33M3_Romb | 7 | 80 | 150 |
| #36446 | 24 | Unit_DAF4440_Cargo_NL | 2 | 50 | 150 |
| #34803 | 23 | Unit_AMX_PRAT_NL | 5 | 65 | 110 |
| #34753 | 21 | Unit_AMX_30B2 | 5 | 70 | 110 |
| #36513 | 20 | Unit_EOTS_Hawk | 5 | 35 | 110 |
| #36335 | 20 | Unit_Charioteer | 5 | 55 | 110 |
| #36107 | 20 | Unit_CMD_KM_111_ROK | 3 | 55 | 150 |
| #37128 | 18 | Unit_Hamer | 3 | 80 | 150 |

- **66** 个 handler 只服务 1 单位；**145** 个共享（2–122 单位），覆盖 **1,597** 单位。覆盖率最小 1、中位 3、最大 122。
- 若原地改共享 handler：122、97、83、80、73 单位一起变；仅 clone handler 而不 clone selector 也无效（selector 的 Default 仍指原件）。

## 3. 10 个声明属性（全表）

> 填充来自 `data/reports/schema_reference.json` + 回库重算：7 个必填 211/211；`SpeedBonusOnRoad` 176/211；`VehicleSubType` 148/211；`TerrainsToIgnoreMask` 26/211。**对象没有 `_ShortDatabaseName`、没有 `ClassNameForDebug`**；也没有 `Mass`/推力等直升机字段。

| 属性 | 类型 | 填充 | 含义 / 换算 | 典型值（T-34 实值） | 改法 / 坑 |
|---|---|---:|---|---|---|
| `ControllerName` | TableString | 211/211 | 模块分派键，恒 `"MouvementHandlerController"`；必须与 selector 的 ControllerName 配对 | `"MouvementHandlerController"` | 保持原值；别写 `Movement...`。**槽键**是 `MouvementHandler`，不是控制器名。 |
| `CriticalEffectModule` | ObjectReference → `TCriticalEffectModuleDescriptor` | 211/211 | 车型暴击后果表；与 `unit.Modules['CriticModule']`→selector→Default 是同一对象（1,663/1,663 陆上一致） | `#34437` CriticalEffectModule_Chenilles | 不是效果列表。车型→表见 §4.7；换表须克隆 CE 并同步 `CriticModule`。详见 §7 与 CE 档案。 |
| `MaxAcceleration` | Float32 | 211/211 | 加速度 raw；Toolkit：km/h/s = raw / 52；越大越快 | `1300.0` → 25 km/h/s | 先 clone；`0→V` 时间≈V/(raw/52) 未实测。见 §4.3；别用未验证的 ×131 当原版。 |
| `MaxDeceleration` | Float32 | 211/211 | 制动/减速度 raw；同 /52 | `2600.0` → 50 km/h/s | 183 个 decel>accel、16 等、12 小；别假设一定大于。见 §4.3。 |
| `Maxspeed` | Float32 | 211/211 | **基础/越野名义速度 raw**；车（MT2/3/5/7/8）km/h=raw/52；步兵 /78；舰船 /520/1.852→节。**不是公路速度** | `2600.0` → 50 km/h | 改基础速度必须同时考虑 `unit.VitesseCombat`；公路随之 = base×(1+bonus)。见 §4.1 / §4.8。 |
| `TempsDemiTour` | Float32 | 211/211 | 半转/转向时间输入，**秒**；越大越慢；不是角度/角速度 | `5.0` | 0.1 是原版步兵合法值，别设 0；别乘 180/π。见 §4.4。 |
| `UnitMovingType` | Int32 | 211/211 | 移动方式枚举：1 步兵 / 2 轮式重 / 3 轮式轻 / 5 履带 / 6 空中 / 7 两栖轮 / 8 两栖履 / 9 舰船 | `5`（履带） | 必须等于单位 `UnitMovingType`（2,204/2,204）。换车型联动见 §6.4；6 属直升机、4 无本类实例。 |
| `SpeedBonusOnRoad` | Float32 | 176/211 | 公路加成**小数**；Toolkit：roadSpeed = baseSpeed × (1 + 本值) | `1.2000000476837158` → 50×2.2 = 110 km/h | 1.2 是 +120%，不是总倍率 1.2；步兵/舰船原版不写。见 §4.2；unset≠zero。 |
| `VehicleSubType` | UInt32 | 148/211 | 粗分类：1 轮式 / 2 步兵 / 3 两栖 / 4 舰船；不是 `UnitMovingType` 替代品 | **未写**（全部履带省略） | 严格按 MT 分组（§4.5）；不要给履带补 0。运行时作用未实测。 |
| `TerrainsToIgnoreMask` | Int8 | 26/211 | "忽略地形掩码"（schema 直译）；位义未知；原版只在舰船出现 | **未写** | 仅 26/28 个舰船 handler；值 16/24/26；见 §4.6。当残骸开关/随便复制给陆地都不对。 |

## 4. 字段分布与关键交叉验证

### 4.1 `Maxspeed`

- 211 个值全部有：raw **1170–36400**，p25 2860，**median 3640**，p75 4940，mean 6445.8；T-34 2600 → 50 km/h。
- 常见 raw：`3120×24`、`3380×19`、`3640×19`、`2600×18`、`4160×17`、`2340×13`、`5200×13`、`2860×11`、`4680×9`、`4940×7`、`23400×7`、`2080×6`、`3900×5`、`1820×5`。
- 按 MT 的**换算后**范围（用正确的 /52、/78、/520/1.852）：

| MT | 含义 | handler 数 | min | median | max | 换算 |
|---:|---|---:|---:|---:|---:|---|
| 1 | 步兵 | 4 | 15 | 22.5 | 30 | km/h = raw / 78 |
| 2 | 轮式重 | 8 | 50 | 62.5 | 100 | /52 |
| 3 | 轮式轻 | 49 | 30 | 80 | 120 | /52 |
| 5 | 履带 | 63 | 30 | 55 | 100 | /52 |
| 7 | 两栖轮 | 24 | 50 | 90 | 350 | /52 |
| 8 | 两栖履 | 35 | 35 | 65 | 210 | /52 |
| 9 | 舰船 | 28 | 13.5 | 24.3 | 37.8 | 节，raw/520/1.852 |

- 极端值：`Unit_ProtoBatal_OTAN`（handler #43592，MT7）= 18200 → **350 km/h**；`Unit_Barge_OTAN` 9100 → 175、`Unit_Barge_PACT` / `Unit_ProtoBatal_PACT` 10920 → 210 km/h（MT8）。这些 Barge/ProtoBatal 是稀有/特殊单位，**不要拿它们当常用模板**。
- 换算来源：WGRD-Mod-Toolkit `values-and-ownership.md`（km/h=raw/52；距离用 /74.2857）、`rd_mod DATA_MODEL.md`（步兵 /78、舰船 /520/1.852、车辆 /52）。旧 `04-move-sense.md` 同。

### 4.2 `SpeedBonusOnRoad` 与实际公路速度

- 写：**176/211**（覆盖 **1,255** 单位）。范围 **0.1–2.6667**，median **0.8333**，p25 0.57895，p75 1.30769，mean 0.9937。
- 常见值：`0.8333×16`、`0.6923×14`、`1.2×13`、`0.5714×12`、`0.5×12`、`0.875×11`、`1.4444×11`、`0.6667×9`、`1.5×8`、`1.0×8`、`1.14286×7`、`2.0×6`、`1.75×6`、`2.14286×5`、`2.6667×1`（#35771 Unit_Bkan_1A：30×3.667=110）。
- **缺 35 个 handler / 408 单位**：全部 4 个 MT1（372 单位）、2 个 MT7（2 单位）、1 个 MT8（2 单位）、28 个 MT9（32 单位）；即全部步兵、全部舰船以及 4 个 Barge/ProtoBatal（#43377、#43592、#43385 的 2 单位）。按原版缺省 = 无公路加成（推断，未实测）。
- **用 `Maxspeed × (1 + bonus)` 计算**（按单位加权，不是按 handler）：1,255 个单位中 **772 → 110 km/h、482 → 150 km/h、1 → 90 km/h**。唯一的 90 是 `Unit_BRDM2U_Tuto`（handler #35404，30 基础 ×3.0）。772/482 与 `rd_mod modern data/SPEED_MODEL.md` 的原版公路统计完全一致。
- 公式来自 Toolkit：`roadSpeed = baseSpeed * (1 + roadBonus)`；同一个文档说这是 "before other caps and modifiers"，是否还有引擎上限未测（LV-T2）。
- 缺省与 0 的差别：Toolkit `values-and-ownership.md` 特别提醒 unset ≠ zero/false/empty；本类原版中步兵/舰船不写该属性，其实际回退未验证（LV-T7）。

### 4.3 加减速

| 字段 | 211 个值 min | median | max | 频次 |
|---|---:|---:|---:|---|
| `MaxAcceleration` | 910 | 1300 | 4550 | 1300×97、1950×59、2080×13、2210×12、1040×8、4550×6、910×3、4030×4、2730×4、2600×2、1560×1、1820×1、3640×1 |
| `MaxDeceleration` | 2210 | 2600 | 9100 | 2600×176、2210×30、4030×4、9100×1 |

- T-34：`MaxAcceleration 1300` → **25 km/h/s**，`MaxDeceleration 2600` → **50 km/h/s**（Toolkit：km/h/s=raw/52）。
- 4 个步兵 handler 全部 `MaxAcceleration = MaxDeceleration = 4030`（77.5 km/h/s）；MT9 舰船的 `MaxDeceleration` 全 2210（42.5 km/h/s），`MaxAcceleration` 910–4550。
- 全库：**183** 个 handler `decel > accel`、**16** 个相等、**12** 个 `decel < accel`。常见比值：2.0×（96）、1.333×（59）、1.0×（16）、1.25×（13）、2.5×（8）、0.486×（5）。别假设制动一定大于加速。
- 唯一 9100 的 `MaxDeceleration` 是 #43385 Barge_PACT（2 单位）。910 的 `MaxAcceleration` 有 #43515 Najin、#43617 Sovremenny、#43684 Udaloy II。
- 社区换算分歧：Toolkit / 旧档 = raw/52；`rd_mod modern data/SPEED_MODEL.md` 用 `Acceleration(raw) = accel_kmh_s × 131`，但那是该 mod 的自定义重平衡公式，原文没有给出处或游戏内验证。**本档案以 Toolkit 的 /52 为社区文档口径，并把绝对数值列为待测。**

### 4.4 `TempsDemiTour`

- 频次：`0.1×4`、`2×16`、`3×65`、`4×42`、`5×35`、`6×20`、`7×14`、`10×7`、`15×5`、`20×3`；范围 0.1–20，median 4，mean 4.7081；T-34 5.0。
- MT1 四个全是 0.1；MT9 5–20（20 = #43470 Kongo、#43617 Sovremenny、#43684 Udaloy II；15 = Hatsuyuki、Najin、Oliver Hazard Perry、Type 051 Luda、Type 21 Frigate）。
- 单位秒（Toolkit "Half-turn time"）；数值越大越慢。是否严格等于 180° 转向用时、是否随速度/档位变化未实测（LV-T4）。

### 4.5 `VehicleSubType`

- 写 148/211：`1×57、2×4、3×59、4×28`。
- MT × SubType（handler 数）：

| MT | handler 数 | 写的 SubType | 说明 |
|---:|---:|---:|---|
| 1 步兵 | 4 | 2 | 4/4 |
| 2 轮式重 | 8 | 1 | 8/8 |
| 3 轮式轻 | 49 | 1 | 49/49 |
| 5 履带 | 63 | **缺省** | 63/63 不写 |
| 7 两栖轮 | 24 | 3 | 24/24 |
| 8 两栖履 | 35 | 3 | 35/35 |
| 9 舰船 | 28 | 4 | 28/28 |

- 含值 148/148 严格符合这个粗分组：1=轮式（MT2+MT3）、2=步兵、3=两栖（MT7+MT8）、4=舰船；**履带=全缺省**。它比 `UnitMovingType` 粗，不能互换。
- 引擎是否拿它做通行/碰撞规则、缺省时的回退是什么，未测（LV-T8）。

### 4.6 `TerrainsToIgnoreMask`

- 仅 **26/211**，**26 个全部是 MT9 舰船**；其余 183 个非船 handler 全部未写；还有 2 个舰船 handler 未写：**#43480 `Unit_LCM_8`、#43662 `Unit_Type_068_Yuqing`**。
- 值分布：`16×7 handlers/10 units`、`24×9/10`、`26×10/10`；都是 Int8 正数。

| 值 | handler | units | 舰名例子 |
|---:|---:|---:|---|
| 16 | 7 | 10 | Combat Boat、Howitzer、Shmel、Zippo、Komar、LCU1610、Muna、PC Chong Ju、Type 62 Shangai、Shantou |
| 24 | 9 | 10 | Chamsuri、Donghae、Fremantle、Nanuchka III、Osa、Paek Ku 52、Pegasus、Pohang、Type 037 II、Tarantul III |
| 26 | 10 | 10 | Hatsuyuki、Kongo、Lafayette、Najin、Oliver Hazard Perry、Sovremenny、Type 051 Luda、Type 053HT Jianghu III、Type 21 Frigate、Udaloy II |

- 从名字看，16 多为小艇/登陆艇，24 多为导弹艇/轻型护卫，26 多为驱护——**像按舰艇大小/角色分档（推测）**；但位义完全未映射。
- 社区 `ResidentMario/wargame-data` 笔记本对这一列的标志就是 "Undecided question / What does this mean?"；`rd_mod WRECKAGE_CLEARANCE.md` 明确说位值尚未完整映射、未发现它是按残骸身份过滤的专用开关。**不是残骸开关，也不是实际已证的"忽略某地形"表。**

### 4.7 `CriticalEffectModule` 的 7 个目标

| MT | CE | 名称 | handler | 单位 |
|---:|---:|---|---:|---:|
| 1 | #34537 | CriticalEffectModule_Infanterie | 4 | 372 |
| 2 | #35338 | CriticalEffectModule_Roues | 8 | 49 |
| 3 | #34411 | CriticalEffectModule_ToutTerrain | 49 | 293 |
| 5 | #34437 | CriticalEffectModule_Chenilles | 63 | 516 |
| 7 | #34411 | CriticalEffectModule_ToutTerrain | 24 | 143 |
| 8 | #34437 | CriticalEffectModule_Chenilles | 35 | 258 |
| 9 | #43388 | CriticalEffectModule_BoatMedium | 9 | 10 |
| 9 | #43401 | CriticalEffectModule_BoatSmall | 9 | 12 |
| 9 | #43434 | CriticalEffectModule_BoatHeavy | 10 | 10 |

- 合计：`#34437` 98 handler / 774 单位，`#34411` 73 / 436，`#34537` 4 / 372，`#35338` 8 / 49，`#43434` 10 / 10，`#43388` 9 / 10，`#43401` 9 / 12。合计 211 / 1,663。
- 逐单位与 `unit.CriticModule→selector→Default` 比较：**1,663/1,663 一致**（旧档、CE 档案称全库 2,204/2,204；本轮核对陆上）。
- 两个入口哪条在运行时被读、改一个是否生效，见 `TCriticalEffectModuleDescriptor` 档案（CM-T1）；本类只负责"指同一个 CE"。

### 4.8 单位级 `VitesseCombat` vs `Maxspeed`

- **1,651/1,663 相等**。12 个例外如下（这是 `VitesseCombat` 与 `Maxspeed` 是两份独立数据的证据）：

| 单位 | 数量 | handler | handler Maxspeed | unit.VitesseCombat | 换算 |
|---|---:|---:|---:|---:|---|
| Unit_OF_40_Mk1_ITA / Mk2_ITA / Mk2A_ITA | 3 | #34648 | 3120 (60 km/h) | 3900 (75 km/h) | VC 高 25% |
| 9 个 Ratel（Ratel 120mm/20mm/MILAN/60/81/90/FSV/CMD/ZT3_SA） | 9 | #40668 | 5460 (105 km/h) | 5720 (110 km/h) | VC 高 4.8% |

- `#34648` 共 58 单位：55 个 VC=3120、3 个 VC=3900（就是 3 个 OF-40）；`#40668` 的 9 个单位全部 VC=5720。即同一 handler 内可以有不同 VC。
- 单位对象**没有** `MaxSpeed` 字段；与 `Maxspeed` 对应且全 2,204 个单位都写的字段只有 `VitesseCombat`（Float32）。
- Toolkit 把 `VitesseCombat` 称为 "Combat/off-road speed on movement types that use it"；rd_mod 的 DATA_MODEL 说它是与 Maxspeed "两份数据，必须同步改"。**它们谁驱动兵牌/实际越野/战斗状态，仍未知；见 LV-T1。**

## 5. T-34 `#36088` 的全部值与链

**链**：`Unit_T34_85M #19914` → `Modules['MouvementHandler']` → `TModuleSelector #22640`（`ControllerName="MouvementHandlerController"`，`Selection=[#34410]`，`Default=#36088`）→ `TMouvementHandlerLandVehicleDescriptor #36088` → `CriticalEffectModule=#34437`。单位自身 `UnitMovingType=5`、`VitesseCombat=2600.0`。

### 5.1 `#36088` 的 10 个声明属性

| 属性 | 值 | 换算 / 备注 |
|---|---|---|
| `ControllerName` | `"MouvementHandlerController"` | 211/211 同 |
| `Maxspeed` | `2600.0` | ÷52 = **50 km/h** |
| `UnitMovingType` | `5` | 履带；与单位同 |
| `SpeedBonusOnRoad` | `1.2000000476837158` | 50 × (1+1.2) = **110 km/h** |
| `TempsDemiTour` | `5.0` | 秒 |
| `MaxAcceleration` | `1300.0` | ÷52 = **25 km/h/s** |
| `MaxDeceleration` | `2600.0` | ÷52 = **50 km/h/s** |
| `CriticalEffectModule` | `#34437`（CriticalEffectModule_Chenilles） | 98 handler / 774 unit 共用；与 CriticModule 同目标 |
| `VehicleSubType` | **未写** | 履带 63/63 都省略 |
| `TerrainsToIgnoreMask` | **未写** | 该字段仅舰船有 |

### 5.2 共享情况

- `#36088` 与 selector `#22640` 各被 **83 个不同单位**共用，包括 `Unit_T34B #19913`、`Unit_T34_85M #19914`、`Unit_T34_85M1 #19915`，以及 T-55/T-62 系、M109 等。"T-34 移动表"其实是 50 km/h / 公路 110 的通用履带模板。
- 这 83 单位中的大多数 `VitesseCombat=2600`；无 OF-40/Ratel 例外，所以 83/83 与 `Maxspeed` 相等（已包含在 1,651 中）。
- 同单位的 `CriticModule`：`#20888`→`Default #34437`（与 handler 的 `CriticalEffectModule` 同表）；`#34437` 也被 98 个 handler / 774 个单位使用。

## 6. 怎么用 / 怎么改

### 6.1 选模板（按 UnitMovingType）

| 用途 | handler | 单位数 | MT | 基础 km/h | 公路 km/h | 半转 | 加速 / 制动 | CE |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| 步兵 20 km/h | #34546 | 122 | 1 | 20 | — | 0.1 | 4030 / 4030 | #34537 |
| 步兵 15 km/h | #34850 | 97 | 1 | 15 | — | 0.1 | 4030 / 4030 | #34537 |
| 履带 50 / 110 | **#36088** | 83 | 5 | 50 | 110 | 5.0 | 1300 / 2600 | #34437 |
| 履带 60 / 110 | #34648 | 58 | 5 | 60 | 110 | 5.0 | 1300 / 2600 | #34437 |
| 轮式轻 70 / 150 | #34905 | 25 | 3 | 70 | 150 | 2.0 | 2080 / 2600 | #34411 |
| 轮式重 50 / 150 | #36446 | 24 | 2 | 50 | 150 | 4.0 | 1300 / 2600 | #35338 |
| 两栖轮 100 / 150 | #34951 | 33 | 7 | 100 | 150 | 3.0 | 1950 / 2600 | #34411 |
| 两栖履 65 / 110 | #35272 | 38 | 8 | 65 | 110 | 3.0 | 1300 / 2600 | #34437 |

- 舰船 `MT9` 多数是 1 单位 1 handler（#43470 Kongo、#43406 Combat Boat、#43395 Chamsuri 等）；选同类舰，别拿 Barge/ProtoBatal 的 175–350 km/h 当普通值。
- 注意 #34648 的 58 单位里有 3 个 OF-40 `VitesseCombat=3900`；若克隆这些单位，别把 VC 一律当 3120（§4.8）。

### 6.2 只改一个单位：原始 NDF 步骤

1. **clone handler**（如 `#36088` → H'）。**还要 clone selector** `#22640` → S'：原件 83 单位共用；只 clone handler 时 S'.Default 仍会指回原件，而且改 S.Default 会影响 83 单位。 
2. `S'.Default → H'`；`unit.Modules['MouvementHandler'] → S'`。`Selection=[#34410]` 是共享 filter（全库 2,204 个 MouvementHandler selector 都用它），只读保留，不要改它。
3. 设 H' 的 `Maxspeed`、`MaxAcceleration`、`MaxDeceleration`、`TempsDemiTour`、`SpeedBonusOnRoad`、`UnitMovingType`。
4. 同步单位：`UnitMovingType`（必等）、`VitesseCombat`（原版通常等；12 例外已知但含义未测）。
5. 换车型时再改 `VehicleSubType` 与 `CriticalEffectModule`（CE 也常共享：`#34437` 774 单位；要 clone CE，并同步 `unit Modules['CriticModule']` 的 selector/Default，详见 `TCriticalEffectModuleDescriptor.md`）。
6. 要整批改 83 单位才改共享 `#36088`/`#22640`；否则永远 clone。

### 6.3 当前扁平 `data/editor/project.json` / 对象页

project 里**没有 TModuleSelector 对象**；T-34 的链接形状是：

```json
"modules": {
  "tmouvementhandlerlandvehicledescriptor_36088": {
    "class": "TMouvementHandlerLandVehicleDescriptor",
    "props": {"ControllerName": {"$str": "MouvementHandlerController"}, "Maxspeed": 2600.0, "UnitMovingType": 5,
              "SpeedBonusOnRoad": 1.2000000476837158, "TempsDemiTour": 5.0,
              "MaxAcceleration": 1300.0, "MaxDeceleration": 2600.0,
              "CriticalEffectModule": {"$ref": "tcriticaleffectmoduledescriptor_34437"}}
  }
},
"units": {
  "Unit_T34_85M": {
    "props": {"UnitMovingType": 5, "VitesseCombat": 2600.0},
    "modules": [{"controller": "MouvementHandlerController",
                 "default": {"$ref": "tmouvementhandlerlandvehicledescriptor_36088"},
                 "selection": [{"$ref": "tmoduleselectorfilter_34410"}]}]
  }
}
```

- `Project.clone_module('tmouvementhandlerlandvehicledescriptor_36088')` → `mid`；`Project.set_prop(mid,'Maxspeed',3900.0)` 等；`Project.link('Unit_T34_85M','MouvementHandlerController',mid)`。`link` 只换该条 link 的 `default`，`selection` 保留；因此只改本单位，不伤共享原件。
- 改 `unit.UnitMovingType`/`VitesseCombat` 用 `Project.set_prop('unit:Unit_T34_85M','VitesseCombat',3900.0)` 等。
- 如果只改 1 个单位而在 project 里直接改 `tmouvementhandlerlandvehicledescriptor_36088`，因为 project 是单位模块图的一份拷贝，它只影响当前 project 内的这一对象（不是全局原始 NDF）；如果要分享/导出给其他单位/NDF，仍应 clone。**对象页若显示"共享"提示，务必照做。**
- 改 CE：clone CE 成 `tcriticaleffectmoduledescriptor_…`，`set_prop(mid,'CriticalEffectModule',{'$ref':...})`，并另把 unit 的 `CriticalEffectController` link（对应 NDF 的 `CriticModule` 槽）的 default 一起指向克隆 CE。当前 project 只有一个单位，实际怎么显示以对象页为准。
- `_ShortDatabaseName` 与 `ClassNameForDebug` 不在本类；不要往 props 里加。

### 6.4 换车型联动清单

- `UnitMovingType`（unit 与 handler）：使用 schema 的 1/2/3/5/7/8/9 七个值，不能写 4/6；换车型时两份一起改。
- `VehicleSubType`：MT1→2；MT2/3→1；MT5→**省略**；MT7/8→3；MT9→4。
- `CriticalEffectModule`：MT1→#34537；MT2→#35338；MT3/7→#34411；MT5/8→#34437；MT9→#43388/#43401/#43434。
- `SpeedBonusOnRoad`：按目标公路速度反算 `road/base - 1`；例：50→110 需 1.2；60→110 需 0.8333；70→150 需 1.1429；50→150 需 2.0。
- `VitesseCombat` 与 `Maxspeed` 成对改；`TempsDemiTour`/加速/制动按角色另调。

## 7. 坑

1. **共享重**：145/211 个 handler 被 2–122 单位共享（1,597 单位）；#36088 与 #22640 各 83，另有 122/97/80/73 的共用模板。改前 clone handler **和** selector。
2. **`Maxspeed` 与 `VitesseCombat` 两份速度**：1,651/1,663 相等，12 个例外（3 OF-40、9 Ratel）。哪一个驱动兵牌/实际未知；建议同步并用 LV-T1 验证。只在 handler 改最大速度可能不够。
3. **`UnitMovingType` 双份**：handler 与单位各一份，2,204/2,204 相同；只改一边是高风险。4 值无实例，6 是直升机。
4. **不是只有车**：372 步兵 + 32 舰船也走本类；换算分别 /78、/520→km/h→/1.852 节，不能全 /52。
5. **`SpeedBonusOnRoad` 是 bonus**：1.2 = +120%；road=base×(1+x)。1,255 个带值单位按公式得到 772/482/1 的 110/150/90；缺省 408 单位（全部步兵、舰船、4 个 Barge/ProtoBatal）无加成。unset 是否严格等于 0 未被证实（Toolkit: unset ≠ zero）。
6. **加速度换算分歧**：Toolkit 与旧档 /52；rd_mod 的自定义 SPEED_MODEL 用 ×131（未证）。不要混用。原版 decel 不一定 > accel（183 大 /16 等 /12 小）。
7. **`TempsDemiTour` 是秒**：不是 180°/π，不是角速度；0.1 是合法值（步兵），不要设 0；越大越慢。
8. **`TerrainsToIgnoreMask` 只在舰船上**：26/28 个舰船有，值 16/24/26，2 个船没有，全部非船没有；位义未知（社区也暂未解），不是残骸过滤开关；不要复制给陆地。值可能是位组合，不是 16<24<26 的等级。
9. **`CriticalEffectModule` 双入口**：与 unit `CriticModule` 的 selector.Default 同表（1,663/1,663）；只改 handler 字段是否生效未验证。换车型时 #34437 774 单位、#34411 436 单位都要一起克隆/同步。
10. **`VehicleSubType` 不是 `UnitMovingType`**：它是个粗分类（1 轮式/2 步兵/3 两栖/4 舰船），全部 63 个履带 handler 省略。别补 0；运行时作用未测（LV-T8）。
11. **命名/拼写**：`Mouvement` 不是 `Movement`；槽 `Modules['MouvementHandler']`；控制器 `MouvementHandlerController`；handler 字段 `CriticalEffectModule`；unit 槽 `CriticModule`。`TModuleSelector.Selection=[#34410]` 是 P11 场景条件，不是车型条件。
12. **本类没有 `_ShortDatabaseName`/`ClassNameForDebug`/`Mass`**；211 个对象只有 7 个必填（211/211），可选属性缺失是常态：`SpeedBonusOnRoad` 缺 35 个、`VehicleSubType` 缺 63 个、`TerrainsToIgnoreMask` 缺 185 个（211−26）。
13. **异常值**：`Unit_ProtoBatal_OTAN` 350 km/h、`Unit_Barge_*` 175/210 km/h、教程 BRDM2U_Tuto 公路 90；别拿它们当常规模板。
14. **`CriticalEffectModule` 不是效果列表**：具体伤害/减速在 `TCriticalEffect_*`；本类只存表引用。

## 8. 证据复核（本轮回库）

- `data/ndf/everything.ndfbin`：375 类 / 126,019 对象；本类 211 个。声明 10 属性：7 个 ×211 必填；SpeedBonusOnRoad 176、VehicleSubType 148、TerrainsToIgnoreMask 26。
- 全库 385,763 条 ObjectReference 边中，指向 211 个 handler 的只有 211 条 `TModuleSelector.Default`；211 个 selector 与 211 个 handler 一一对应；211 个 selector 的 ControllerName 全为 `MouvementHandlerController`、Selection 全为长度 1 的 `[#34410]`。
- 2,204 个 `TUniteAuSolDescriptor` 全部有 `Modules['MouvementHandler']` → selector → Default（无直挂）：本类 1,663 + Airplane 279 + Helicopter 262；本类覆盖 1,663 个不同单位。handler 覆盖 1–122（中位 3）；66 个仅 1 单位，145 个共享（1,597 单位）。
- MT 分布（handler/单位）：1=4/372、2=8/49、3=49/293、5=63/516、7=24/143、8=35/258、9=28/32；无 4/6。`handler.UnitMovingType` 与单位值 **2,204/2,204** 相等。
- `Maxspeed` 重算：1170–36400，median 3640，mean 6445.8；常见 3120×24、3380×19、3640×19、2600×18、4160×17；T-34 2600→50 km/h。
- `SpeedBonusOnRoad` 176；0.1–2.6667，median 0.8333；缺 35 handler/408 unit（MT1 4/372、MT7 2/2、MT8 1/2、MT9 28/32）。按公式用 Maxspeed 算：772×110、482×150、1×90 km/h；缺省无加成。
- `MaxAcceleration` 1300×97 等；`MaxDeceleration` 2600×176 等；decel>accel 183、=16、<12。`TempsDemiTour` 3×65、4×42、5×35、6×20、2×16；min 0.1、max 20、median 4。
- `VehicleSubType`：1×57、2×4、3×59、4×28；MT1→2×4、MT2→1×8、MT3→1×49、MT5→缺省×63、MT7→3×24、MT8→3×35、MT9→4×28。`TerrainsToIgnoreMask` 26 个全为 MT9：16×7/10、24×9/10、26×10/10；2 个船未写。
- `CriticalEffectModule`：#34437 98/774、#34411 73/436、#43434 10/10、#43388 9/10、#43401 9/12、#35338 8/49、#34537 4/372（handler/unit）；`unit.CriticModule.Default` 与 handler 值 1,663/1,663 一致。
- `VitesseCombat` 与 `Maxspeed`：1,651/1,663 相等；12 例外 = 3 OF-40（#34648：3120 vs 3900）＋9 Ratel（#40668：5460 vs 5720）。#34648 58 单位中 55 个 VC=3120、3 个 VC=3900；#40668 的 9 个全 VC=5720。
- T-34 全值见 §5；#36088 与 #22640 各 83 单位；#34437 与其 CriticModule selector #20888（同一 CE）被 774 单位使用。
- 本轮新增/细化：TerrainsToIgnoreMask 全在舰船、VitesseCombat 12 例外、1,255 单位公路 110/150/90、145 个共享 handler 覆盖 1,597 单位、全 211 个 selector 的 Selection 均为 `[#34410]`、全 2,204 个 UnitMovingType 双份相等。

## 9. 实验规格（全部 not_run）

1. **LV-T1-maxspeed-vs-vitessecombat** — `not_run`。复制 `Unit_T34_85M`；clone `#36088` 与 `#22640`（原件 83 单位共用），clone selector.Default→clone handler，`unit.Modules['MouvementHandler']`→clone selector。A 组只改 handler.Maxspeed 2600→3900（unit.VitesseCombat 留 2600）；B 组两者都 3900；C 组只改 unit.VitesseCombat 3900（handler 留 2600）；另设原版对照。在平坦无路直道做普通移动与公路 fast move：记录兵牌越野/公路数值、0→极速时间、固定距离用时。  
   *预期*：A 不动而 C 全变→VitesseCombat 优先；A 变、C 不变→handler 优先；B 与 A 不同→两者共同参与。Toolkit 只把 VC 称 "combat/off-road speed on movement types that use it"，未给读取优先级。
2. **LV-T2-roadbonus-formula** — `not_run`。clone `#36088` 与 `#22640` 并接回 `Unit_T34_85M`；只改 clone.SpeedBonusOnRoad 1.2→0.0（再试 0.5、2.0）；对照原版。在长直铺装公路 fast move 读兵牌公路值并计时，同车在无路平地做对照。  
   *预期*：按 base×(1+x)：0.0→110 变 50 km/h；0.5→75；2.0→150。若 0 仍 110→另有下限/公路 cap 或还读别处；若只兵牌变而实际不变→显示/物理分离。
3. **LV-T3-accel-decel-scaling** — `not_run`。clone `#36088`/`#22640`；A 只把 MaxAcceleration 1300→2600；B 只把 MaxDeceleration 2600→1300；C 两者同改。平坦无路直线逐帧/日志测 0→50 km/h 用时、50→0 km/h 距离与用时（普通/快速两档）。  
   *预期*：按 Toolkit raw/52，1300=25 km/h/s→约 2.0 s 到 50；2600=50→1.0 s；MaxDecel 2600=50→约 1.0 s 停；1300→约 2.0 s。看相对时间是否随 raw 比例变；绝对值若不符请记录，不要用 rd_mod 的 ×131 当原版。
4. **LV-T4-tempsdemitour** — `not_run`。clone `#36088`/`#22640`；只改 TempsDemiTour 5.0→10.0（或 2.5）。命令原地/低速掉头 180°，录屏量掉头用时、半径与角速度；对照原版 5.0。  
   *预期*：10.0 掉头时间约 5.0 的两倍、角速度约减半。若不变或只影响某一速度段，则不是全状态生效的半转时间。
5. **LV-T5-unitmovingtype-mismatch** — `not_run`。复制 `Unit_T34_85M` 并 clone handler+selector。A：只把 handler.UnitMovingType 5→3（轮式轻），unit 仍 5；B：两者都改 3。在公路、草地、森林/泥地、桥/水边分别移动，观察兵牌速度、通行、寻路、转向/加速差异。  
   *预期*：B 改用 MT3 的轮式口径/规则；A 若出现模块拒绝、回退或只读 handler 的情况，可判定两份同名数据哪份被使用。若 A 正常按轮式走，则 unit 字段是 UI/分类用途。
6. **LV-T6-terrains-ignore-mask** — `not_run`。克隆 3 个有 mask 的舰船 handler：16 组 `#43406 Unit_Combat_Boat`、24 组 `#43395 Unit_Chamsuri`、26 组 `#43470 Unit_Kongo`（各自 selector 也克隆）。每组分别保留 / 删除属性 / 置 0 / 换档 16↔24↔26 做对照；沿海岸、浅水、河滩、陆地边缘下达接近/穿越命令，记录可通行性、速度、碰撞或搁浅差异。对照无 mask 的 `#43480 Unit_LCM_8`、`#43662 Unit_Type_068_Yuqing`。  
   *预期*：若 mask 是忽略地形位掩码，改档/删除会改变哪些浅滩/岸边可通行；若都不变，可能是占位或无运行时作用。位义 16/24/26 当前未知，不预设有具体地图禁区。
7. **LV-T7-unset-vs-zero-roadbonus** — `not_run`。取缺 SpeedBonusOnRoad 的步兵 `Unit_2eme_REP`（handler `#34546`，122 单位）与舰船（如 `Unit_Kongo` `#43470`）克隆 handler：A 保持未写、B 显式 0.0、C 写 0.5；测兵牌与实际公路速度。再对 `Unit_Barge_OTAN`（#43377）重复。  
   *预期*：A 与 B 相同（无加成）→未写回退 0；若 B 变→unset≠0。C 检验给无加成车型加公路 bonus 是否生效；Toolkit 特别提醒 unset 与 zero 不同。
8. **LV-T8-vehiclesubtype-semantics** — `not_run`。clone T-34 handler：A 只加 VehicleSubType=1（轮式）且 UnitMovingType 仍 5；B 给 MT3 handler `#34905` 改 VehicleSubType=3 或删除；C 给 T-34 handler 加 VehicleSubType=1 并把 UnitMovingType 改 2 同步。测兵牌、草地/森林/公路通行、寻路、转向（炮塔不动）。  
   *预期*：只改 VehicleSubType 若不改变任何行为→它可能是显示/编辑分类或仅作校验；若改变通行/速度→它与 MT 一起参与规则。可解释为何 63/63 履带原版全部省略。
9. **LV-T9-critical-effect-link** — `not_run`。从 `Unit_T34_85M` 克隆，clone `#36088`/`#22640`，仅把 clone handler.CriticalEffectModule 由 `#34437` 改为 `#34537`（Infanterie，Effects 全缺省）；unit 的 CriticModule 仍 `#20888`→`#34437`。让敌机炮正面/侧面打并累积暴击，并在森林/泥地行驶，看故障/地形效果是否消失。反向组：只把 CriticModule 的 selector 改指 `#34537`，handler 保持 `#34437`。  
   *预期*：判定两条入口谁驱动受击暴击/地形；只改 handler 不变→CriticModule 优先；只改 CriticModule 不变→handler 优先；两路都变→都读。详 `TCriticalEffectModuleDescriptor` 的 CM-T1。

## 10. 不确定项 / open questions

1. **`VitesseCombat` vs `Maxspeed` 谁驱动什么？** 1,651/1,663 相等；12 例外为 3 个 OF-40（#34648：3120 vs 3900）、9 个 Ratel（#40668：5460 vs 5720）。Toolkit 只称 VC 为 "combat/off-road speed on movement types that use it"，未说明是显示值、实际越野、战斗状态还是旧字段。需 LV-T1。
2. **`TerrainsToIgnoreMask` 位义**：26 个全部在舰船（16/24/26），2 个舰船未写；与船型大小/角色的对应只是推测。社区数据笔记本也写 "Undecided question"；数值是位组合，数据本身推不出每位地形。需 LV-T6。
3. **`VehicleSubType` 运行时用途与缺失回退**：148 个值严格按 MT 分组（1 轮式、2 步兵、3 两栖、4 舰船，履带省略），但它是选通行/碰撞表，还是只作显示/分类？全部履带省略时引擎回退是什么？需 LV-T8。
4. **加速度换算/显示分歧**：Toolkit 和旧档给 km/h/s=raw/52（T-34 1300→25）；rd_mod SPEED_MODEL 用 Acceleration(raw)=accel_kmh_s×131 的未验证自定义公式。原版实际 0→V 时间是否按 raw/52？TempsDemiTour 是否正好是 180°掉头时间、是否随速度/档位变化？需 LV-T3 / LV-T4。
5. **缺省语义**：SpeedBonusOnRoad 35 个未写（全部 4 步兵、28 舰船、3 个 Barge/ProtoBatal handler=4 单位）、VehicleSubType 63 个未写（全部履带）、TerrainsToIgnoreMask 大量缺省；Toolkit 强调 unset≠zero。只能推断 SpeedBonus 缺省=无加成、其余缺省=无特殊规则；需 LV-T7 / LV-T8。
6. **CriticalEffectModule 双入口**：handler 字段与 `unit.Modules['CriticModule']` 的 selector.Default 在 1,663/1,663 陆上（旧档全库 2,204/2,204）指向同一 CE；仅改 handler 字段是否生效、谁驱动受击暴击与地形效果，未实测（与 CE 档案 CM-T1 共享）。
7. **公路速度上限/其他修正**：用 Maxspeed×(1+bonus) 计算，1,255 个带值单位 100% 落在 110/150/90；Toolkit 明说公式 "before other caps and modifiers"。大于 150 的合法组合（或修改到更高 bonus）是否会被硬上限截断？需 LV-T2 的高 bonus 组。
8. **异常速度的意图**：`Unit_ProtoBatal_OTAN` 350 km/h（MT7）、`Unit_Barge_OTAN` 175 / `Unit_Barge_PACT` 210 / `Unit_ProtoBatal_PACT` 210 km/h、`Unit_BRDM2U_Tuto` 公路 90；是测试/战役脚本或特殊漂浮单位的设计，还是遗留数据？本档案按原始数据统计，不把它们当典型。

## 11. 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案规格）
- [04-move-sense.md](../04-move-sense.md) §TMouvementHandlerLandVehicleDescriptor（旧浅层参考；本轮逐项重算）
- [00-overview.md](../00-overview.md)（换算、模块链、未验证项）
- [UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.1–3.3、§3.6（T-34 实值、25 条模块、换算）
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) 的 `TMouvementHandlerLandVehicleDescriptor` 行（211 / 10 属性 / 填充）
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §4.1–4.2（T-34 Modules / `VitesseCombat` / `UnitMovingType` 实值）
- [movement-sensors.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md)（Ground movement：`roadSpeed = baseSpeed*(1+roadBonus)`；Maxspeed / VitesseCombat / TempsDemiTour / UnitMovingType）
- [values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)（raw 换算：km/h=raw/52、加速度=raw/52；roadBonus = roadSpeed/baseSpeed - 1；unset≠zero）
- [DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md)（速度口径：车辆 ÷52、步兵 ÷78、舰船 ÷520÷1.852；VitesseCombat 与 Maxspeed 两份数据必须同步）
- [WRECKAGE_CLEARANCE.md](../../../archive/research/rd_mod-src/development/docs/WRECKAGE_CLEARANCE.md)（TerrainsToIgnoreMask 位值尚未完整映射；不是已证实的残骸过滤开关）
- [SPEED_MODEL.md](../../../archive/research/rd_mod-src/modern%20data/SPEED_MODEL.md)（原版公路 772×110 / 482×150；acceleration ×131 是该 mod 的自定义公式）
- [ResidentMario/wargame-data 02 clean-it-up notebook](https://github.com/ResidentMario/wargame-data/blob/master/notebooks/02%20clean-it-up.ipynb)（社区数据笔记本对 `TerrainsToIgnoreMask` 写 "Undecided question / What does this mean?"）
- [Wargame Red Dragon 新手指南（steamsolo）](https://steamsolo.com/guide/wargame-red-dragon-wargame-red-dragon/)（社区指南：单位显示速度是越野速度；公路 fast move）

---

## 审计补录 · 数据依据（2026-12-22）

- 数据依据（本地从正版游戏提取的 data/ndf/everything.ndfbin，SHA-256 6b829a65…9dc2c8；2026-12-22 来源审计补录）：data/ndf/everything.ndfbin 重算：375 类 / 126,019 对象；本类 211 个对象。声明 10 个属性：7 个必填×211；SpeedBonusOnRoad 176/211、VehicleSubType 148/211、TerrainsToIgnoreMask 26/211。对象没有 _ShortDatabaseName、没有 ClassNameForDebug。
