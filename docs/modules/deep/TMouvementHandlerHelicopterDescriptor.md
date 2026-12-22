# TMouvementHandlerHelicopterDescriptor · 直升机移动处理器（深度档案）

> 状态 **needs_test**　·　置信度 **推测**（69 实例 / 16 属性 / 填充 / 换算 / 引用 / 共享 / 262 单位 = 确定；字段的运行时公式与部分语义 = 推测）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），以下全部计数为 2026-12-21 本次回库重算。  
> 机器可读版：[TMouvementHandlerHelicopterDescriptor.json](../../../data/modules/deep/TMouvementHandlerHelicopterDescriptor.json) · 作者 deep-moveheli · 2026-12-21  
> 未启动游戏，未改 NDF；§12 全部是 **not_run** 实验规格。

## 1. 一句话 & 数据速览

**直升机专属的移动处理器：69 个实例 → 69 个 `TModuleSelector` → 262 架直升机；它存前进/爬升/侧向速度、加减速、半转、周期变距与尾桨机动、G/倾角、质量/桨盘面积，外加暴击表引用；13 个实例还有可选的炮门（sabord）角。** 数据计数与换算确定；运行时公式未实测。

| 项 | 实测值（everything.ndfbin 回算） |
|---|---|
| 类 | `TMouvementHandlerHelicopterDescriptor`，class_id 120；声明 **16** 个属性 |
| 实例 | **69** 个，`#43702–#45159`（id 全部唯一）；没有 `_ShortDatabaseName` / `ClassNameForDebug` |
| 填充 | **15 个属性 69/69**；`WeaponSabordAngle` **13/69**（18.8%）——唯一可选属性 |
| 出引用 | 仅 `CriticalEffectModule`：69/69 → `TCriticalEffectModuleDescriptor #43694` |
| 直接入边 | 仅 `TModuleSelector.Default` **69 条**（每个 handler 恰 1 条 = 1:1；无其它类、无单位直挂） |
| selector | 69 个全部被使用；`ControllerName='MouvementHandlerController'`、`Selection=[#34410]`（OR: ParamId 11∈{1,2}）；每个 selector 服务 **1–23** 个单位 |
| 覆盖单位 | **262** 个 `TUniteAuSolDescriptor`（全部 `UnitMovingType=6`）；**262/262 同时有** `Modules['HeliApparence']→#30805` |
| 全库空中 | 2,204 个 AuSol 中 `UnitMovingType=6` 有 **541** 个 = 262 直升机 + 279 固定翼；另有 541 个 `Company_*` `TUniteDescriptor` 也写 6，但不挂 `MouvementHandler` |
| 共享 | 23 个 handler 仅 1 单位；最高 `#44228` **23** 单位（Mi-8/17 族）；31 种物理 tuple（除 Maxspeed）/ 58 种全 tuple |
| T-34 | **不在链上**（T-34 走 Land `#36088`） |

## 2. 它做什么：挂接链与引擎线索

```text
Unit_UH1H_Huey #20527  (TUniteAuSolDescriptor)
 ├─ Modules["MouvementHandler"] → TModuleSelector #30860
 │      ControllerName = "MouvementHandlerController"
 │      Selection      = [TModuleSelectorFilter #34410]   (OR: ParamId 11 = 1 | 2)
 │      Default        → TMouvementHandlerHelicopterDescriptor #43758
 │                         ├─ Maxspeed 11440 … RotorArea 153 …（15 项全填充）
 │                         ├─ WeaponSabordAngle 1.570796（可选，= 炮塔 #56694.AngleRotationBase）
 │                         └─ CriticalEffectModule → TCriticalEffectModuleDescriptor #43694
 ├─ Modules["HeliApparence"] → THeliApparenceModuleDescriptor #30805（直挂，单例）
 └─ Modules["CriticModule"]  → TModuleSelector #30794 → TCriticalEffectModuleDescriptor #43694（同一 CE！）
```

另一个例子：`Unit_MI24_Hind #20417 → Modules['MouvementHandler'] → selector #31545 → #44442`（Mi-24 族 17 单位共用）。
`Unit_AH1E_Cobra #20306 → #30897 → #43796`（AH-1 族 11 单位）；`Unit_AH64_Apache #20315 → #30955 → #43854`（5 单位）；`Unit_OH58D_Kiowa #20483 → #30869 → #43768`（9 单位）。

- **是什么**：`MouvementHandlerController` 槽的实现类。引擎按 controller 名把该描述符交给移动处理器子系统；`Modules` 的槽键 `MouvementHandler` → selector → `Default` → handler 是常规三跳（不是直挂）。它只管“怎么飞、飞多快、多灵活、撞了/被打怎么失效”，**不存**模型、武器、燃油、观瞄或飞行高度。
- **不在这里的高度**：`LowAltitudeFlyingAltitude`、`NearGroundFlyingAltitude` 在 `TPositionModuleDescriptor`（全库属性搜索确认）；`FlyingAltitude` 是固定翼类/轰击炮塔的字段。别在本类找“飞行高度/悬停高度”。
- **原生求解器线索（不是行为证明）**：`WarGame3.exe`（30,103,040 B，只读扫描未改）在 `0x15c8018–0x15c8220` 的字符串簇含本类 8 个特有字段名和 `TMouvementHandlerHelicopterDescriptor`、`WeaponSabordAngle`；`archive/shelved/reverse_engineering/re_rtti.txt:8816-8823` 有 `TMouvementHandlerHelicopter`、`TMouvementHandlerHelicopterDescriptor`、`TMethodCallbackHolder<TMouvementHandlerHelicopter>`、`TProperty<M/I…>`；相邻 RTTI 是 `TCommandSolver<THelicopterSolverNonYawState, THelicopterParamsCanHaveThrustTable<…>>` 的 `TBaseWaypointScorer` 与 `TWaypointScorer<THelicoAttitudeScorer>`。→ 存在专门的 native 直升机运动/姿态求解器；**未做函数级反汇编**，每个字段在公式里的位置未知。
- **与 THeliApparence 的关系**：两者挂在**同一批 262 个单位**上，但方式不同——`HeliApparence` 是 262 条**直挂**引用同一个单例 `#30805`（无 selector）；比的是“移动类 = 本类”100% 对得上（262/262；互斥补集为空）。所以“同时有本类 + HeliApparence + UnitMovingType=6”是可靠的直升机判定，三者任一缺失都不是原版直升机常态。

### 谁引用它（全库 ObjectReference 递归扫描）

| 指针 | 数量 | 备注 |
|---|---:|---|
| `TModuleSelector.Default` → 本类 | 69 | **唯一入边类型**；69 个 selector 与 69 个 handler 一一对应，全部被使用 |
| ↳ 经 selector 的单位 `Modules['MouvementHandler']` | 262 | 每单位恰 1 条；全部 `UnitMovingType=6` |
| 其它类 / 直挂单位 | 0 | 没有 `TUniteDescriptor`（Company）或别的对象直接引用 |
| 本类 → `CriticalEffectModule` | 69 → 1 | 69/69 全指 `#43694`；#43694 另有 1 条来自 `TModuleSelector #30794`（262 个单位的 `CriticModule`） |

69 个 selector 的 `ControllerName` 全为 `MouvementHandlerController`，`Selection` 全是同一个共享 filter `#34410`（`Condition #47305` = OR(`#47302` ParamId 11=1, `#47303` ParamId 11=2)）。**filter 是共享对象，别原地改**；克隆 selector 时照抄 `Selection` 即可。`TModuleSelector` 深档：[TModuleSelector.md](TModuleSelector.md)。

## 3. 全部 16 个声明属性（全表）

> 类型取自类声明；填充为 69 实例回算。括号里是换算值。**粗体**是常用改动。

| # | 属性 | 类型 | 填充 | 含义 / 单位 | 典型值（69 实例） | 改法 / 坑 |
|---:|---|---|---:|---|---|---|
| 1 | **`ControllerName`** | TableString | 69/69 | 控制器名；69/69 = `MouvementHandlerController`，与 selector 的同名字段一致。不是槽键 `MouvementHandler`，也不是类名。 | 恒 `MouvementHandlerController` | 保持原值；写错→selector 与模块不配（未测报错） |
| 2 | **`UnitMovingType`** | Int32 | 69/69 | 移动类别，6 = 空中；必须等于单位同名字段。固定翼也是 6 → 6 不区分机种。 | 恒 6（262 单位也全 6） | 保持 6；不要按 6 选 handler 类（看类名） |
| 3 | **`Maxspeed`** | Float32 | 69/69 | 最大前进速度；**km/h = raw ÷ 52**（Toolkit / notebook / 补丁公告三重吻合） | 20 档 9360–18200 → **180–350 km/h**，中位 270；300×13、220×9、250×7、260×6、280×4；AH-64 280、Mi-24 330、UH-1H 220、最快 AH-1W 350、最慢 Mi-4 180 | 目标 km/h × 52；与 unit.VitesseCombat 两处数据要一起看（§5.1） |
| 4 | **`UpwardSpeed`** | Float32 | 69/69 | 垂直爬升速度上限；**km/h = raw ÷ 52**（Toolkit：climb speed，registered controls use km/h） | 7 档 1300–3900 → **25–75 km/h**：40×21、75×20、50×12、60×7、30×4、62.5×3、25×2；AH-64 75、UH-1H 40、UH-1B 25 | raw = km/h × 52；speed limit，不是加速度；与 LateralSpeed 同放大会崩（§8 rd_mod / MH-T2） |
| 5 | **`LateralSpeed`** | Float32 | 69/69 | 侧向平移速度输入/上限；Toolkit 说 **no km/h conversion is established**；rd_mod 称 speed limit | **69/69 恒 2600**；若 /52 恰为 50 km/h（未官方确认） | 全库常量；别当加速度/转向率；放大需克隆并单变量测 |
| 6 | **`MaxAcceleration`** | Float32 | 69/69 | 最大加速度；**km/h/s = raw ÷ 52** | 1040=20×31、2080=40×30、1560=30×8；UH-1H 20、AH-1E 40、AH-64 30 | raw = km/h/s × 52；与减速成对 |
| 7 | **`MaxDeceleration`** | Float32 | 69/69 | 最大减速度；**km/h/s = raw ÷ 52**；rd_mod 用 10400 做俯冲刹车积分 | 1040×31、2080×31、1560×7；仅 `#44404` 与加速不同（1560/2080），其余 68 个相等 | 同加速；与加速成对，0→顶速/急停距离一起测 |
| 8 | **`TempsDemiTour`** | Float32 | 69/69 | 半转/转向时间输入，**秒**（Toolkit: half-turn time；notebook 改名 TimeHalfTurn）；越小越快 | 只有 **2.0（39 个 handler）/ 5.0（30 个）**；AH-1E、AH-64、A109、OH-58 = 2；UH-1H、Mi-24、CH-47、Mi-26 = 5 | 秒，不是弧度/帧；rd_mod 在 5× 机动时 2→0.4；是否字面 180° 未证 |
| 9 | **`CyclicManoeuvrability`** | Float32 | 69/69 | 周期变距（俯仰/滚转）响应输入，无量纲（Toolkit: pitch/cyclic response input） | 7 档 40–130，中位 100：130×17、80×13、100×12、40×8、110×8、90×7、60×4；AH-1E 130、AH-64 100、A109 110、UH-1H/Mi-24 80、Mi-26 40 | 无量纲；rd_mod 130→650（×5）可飞（同批多项，未隔离） |
| 10 | **`TorqueManoeuvrability`** | Float32 | 69/69 | 尾桨/反扭矩（yaw）响应输入，无量纲（Toolkit: yaw response input） | 6 档 30–120，中位 80：60×17、100×15、120×12、80×10、30×8、110×7；AH-1E 110、AH-64 100、A109 120、UH-1H/Mi-24 60、Mi-26 30 | 无量纲；与 Cyclic 配套，改名不要写成 Torque |
| 11 | **`GFactorLimit`** | Float32 | 69/69 | 过载上限，**G**；Toolkit 把它与 MaxInclination 并列为 turning/bank constraints；WARNO 字典称同名字段作用不确定 | 1.8 / 2.2 / 2.5 / 3.0 / 3.5：2.5×22、3.5×18、1.8×12、2.2×10、3.0×7；AH-1E 3.5、AH-64 3.0、UH-1H 2.2、Mi-24 2.5、Mi-26 1.8 | G 值不是弧度；float32 存成 1.7999999523/2.2000000477，按 1.8/2.2 写；不要与倾角混 |
| 12 | **`MaxInclination`** | Float32 | 69/69 | 最大倾角/坡度，**度**；rd_mod 明说保持 89°，不要乘成 445° | 89×49、60×12、80×7、75×1；UH-1H/AH-64/Mi-24 89、Super Puma 80、Mi-26/CH-47/Mi-8 60、SA330B Puma 75 | 直接写度（不是 1.55 rad）；不随机动倍率放大 |
| 13 | **`Mass`** | Float32 | 69/69 | 机体质量，**推测 kg**（量级像最大/任务重量档）；WARNO 字典：作用形式不确定 | 15 档 1800–50000：1800×11、4100×10、12000×9、5300×6、7000×6、22000×5、3000×4、4300×3、10000×3、50000×3、3700×2、8000×2、8500×2、11000×2、2500×1；UH-1H 4100、Mi-24 11000、AH-64 8500、CH-47 22000、Mi-26 50000 | 粗档位（CH-53/Super Frelon 也 50000）；与 RotorArea 成组看；单独效果未测 |
| 14 | **`RotorArea`** | Float32 | 69/69 | 旋翼桨盘总面积，**推测 m²**（Mi-24 235≈π·8.65²；Mi-26 800≈π·16²；CH-47 双旋翼 520） | 15 档 80–800：85×11、153×10、177×8、128×6、225×5、520×5、90×4、380×4、140×3、210×3、800×3、150×2、168×2、235×2、80×1；UH-1H 153、AH-64 168、Mi-24 235、CH-47 520、Mi-26 800 | 同 Mass；别按实车面积“修正”；单独效果未测 |
| 15 | **`CriticalEffectModule`** | ObjectReference → `TCriticalEffectModuleDescriptor` | 69/69 | 直升机的暴击/受击后果表引用 | **69/69 → #43694 `CriticalEffectModule_Helico`**；262 单位的 `CriticModule`（#30794）也 → #43694 | 不要原地改 #43694；克隆 CE 与子效果，并同时改 unit CriticModule 与 handler 两路（§5.3） |
| 16 | **`WeaponSabordAngle`** | Float32（可选） | **13/69** | 炮门/侧射基方位角（法语 sabord=舷侧炮门），**弧度**；39/39 有值单位 = 其两轴炮塔 `AngleRotationBase`（射界弧心，0=正前） | π/2=90°（11 handler / 37 单位）、2π/3=120°（#44675 Mi-8P）、3π/2=270°（#43955 Alouette III KCar SA）；**56 个 handler 省略该属性** | 有就照抄炮塔 `AngleRotationBase`；没有就省略（别写 0）；不是射界宽度（`AngleRotationMax`）、不是俯仰、不是 G |

## 4. 换算口径与数值分布

### 4.1 速度 / 加速度：`raw ÷ 52`

| 字段 | 换算 | 证据 |
|---|---|---|
| `Maxspeed` | km/h = raw ÷ 52 | Toolkit `values-and-ownership.md` “Converted speed”；ResidentMario notebook `Maxspeed / 52`；官方补丁公告（Steam 2014-04 多条 + v.130278）：Mi-2 220→**200**（库 #44205/#44478 = 10400）、Mi-26 250→**300**（#44453 = 15600）、Bell 412 **260**（#44012 = 13520）、UH-1H **220**（#43758 = 11440）逐项吻合 |
| `UpwardSpeed` | km/h = raw ÷ 52 | Toolkit `movement-sensors.md`：climb speed，registered controls use km/h；notebook `UpwardSpeed / 52`；库值 1300/1560/2080/2600/3120/3250/3900 → 25/30/40/50/60/62.5/75 |
| `MaxAcceleration` / `MaxDeceleration` | km/h/s = raw ÷ 52 | Toolkit “Acceleration or braking” 同用 /52；notebook `MaxAcceleration / 52`；1040/1560/2080 → 20/30/40 km/h/s |
| `LateralSpeed` | **未确立** | Toolkit 原文 “No km/h conversion is established”；2600 若 /52 恰为 50 km/h，只能算巧合式吻合；rd_mod 把它当 speed limit |
| `MaxInclination` | **度**（不换算） | 89/80/75/60 只有按度才合理；rd_mod fpv.md:419 明说不要把 89° 乘成 445° |
| `GFactorLimit` | **G** | 1.8–3.5 G，Toolkit 与 WARNO 字典；不是弧度 |
| `WeaponSabordAngle` | **弧度** | 与 `TTurretTwoAxisDescriptor.AngleRotationBase`（rad）逐值相等（§5.2） |
| `CyclicManoeuvrability` / `TorqueManoeuvrability` | **无量纲** | Toolkit 只说 response input；无换算 |
| `Mass` / `RotorArea` | **推测 kg / m²** | 数值量级符合；没有官方换算/物理公式（§4.3） |
| `TempsDemiTour` | **秒** | Toolkit “Half-turn time”；notebook 改名 TimeHalfTurn；rd_mod 直接把 2 改为 0.4 秒 |

### 4.2 69 个实例的分布（raw）

- **`Maxspeed`** 20 档 9360–18200（180–350 km/h）：15600=300×13、11440=220×9、13000=250×7、13520=260×6、14560=280×4、10920=210×3、14040=270×3、15080=290×3、16120=310×3、16640=320×3、9360=180×2、10400=200×2、10660=205×2、12480=240×2、17160=330×2、9620=185、14300=275、14820=285、16380=315、18200=350 各 1。极值：`#43844` AH-1W 350 最快；`#44612` Mi-4 180 最慢。
- **`UpwardSpeed`**：2080=40×21、3900=75×20、2600=50×12、3120=60×7、1560=30×4、3250=62.5×3、1300=25×2。极值 `#45014` UH-1B 1300（25）。
- **机动**：`CyclicManoeuvrability` 130×17、80×13、100×12、40×8、110×8、90×7、60×4；`TorqueManoeuvrability` 60×17、100×15、120×12、80×10、30×8、110×7；`GFactorLimit` 2.5×22、3.5×18、1.8×12、2.2×10、3.0×7；`MaxInclination` 89×49、60×12、80×7、75×1。
- **`Mass` / `RotorArea`**：各 15 档；Mass 1800×11、4100×10、12000×9、5300×6、7000×6、22000×5、3000×4、4300×3、10000×3、50000×3、3700×2、8000×2、8500×2、11000×2、2500×1；RotorArea 85×11、153×10、177×8、128×6、225×5、520×5、90×4、380×4、140×3、210×3、800×3、150×2、168×2、235×2、80×1。**两者是粗档位**（CH-53/Super Frelon 也填 50000/800），详见 §4.3。
- **`TempsDemiTour`**：2.0×39、5.0×30。**`MaxAcceleration`**：1040×31、2080×30、1560×8；**`MaxDeceleration`**：1040×31、2080×31、1560×7——69 个里只有 `#44404`（MD_500_Rocket_NK）是 1560/2080 不对称。**`LateralSpeed`** 2600×69。**`CriticalEffectModule`** #43694×69。

### 4.3 Mass / RotorArea：像 kg / m² 的粗档位，不是精确实车表

- 量级相符：UH-1H 4100 kg / 153 m²；AH-1 4300 / 140；AH-64 8500 / 168；Mi-24 11000 / 235（D≈17.3 m → π·8.65² ≈ 235）；Mi-8 12000 / 380；CH-47 22000 / 520（两个 D≈18.3 m 旋翼合计 ≈526）；Mi-26 50000 / 800（D=32 m → π·16²≈804）；Mi-4 12000 / 380。
- 反例：**CH-53 与 Super Frelon 也填 50000 / 800**（实车远小于此）→ 明显是“重型档”占位；`#43728` A129/Tigre 与 Mi-8 都 Mass 12000，但 RotorArea 分别 225 与 380。
- 69 个 handler 去掉 `Maxspeed` 后只有 **31 种** (Mass, RotorArea, MaxAccel, MaxDecel, Cyclic, Torque, GFactor, MaxInclination, TempsDemiTour, UpwardSpeed, LateralSpeed) tuple；含 Maxspeed 后 **58 种**全 tuple；有 23 个 handler 只服务 1 个单位。说明原版是「少量预置物理档位 + 个别调参」。
- 这两个字段是否是升力/惯性计算的真实输入，还是仅为设计标注，**未测**（WARNO 字典同样只说“controls movement in some way, uncertain”）；rd_mod FPV 没改它们。实验 MH-T4。

## 5. 三个专项发现

### 5.1 单位上的第二份速度：`VitesseCombat`（不在本类，但改速必看）

- 262 个直升机单位的 `TUniteAuSolDescriptor.VitesseCombat` **只有 3 个值**：`13000`×130（250 km/h）、`20800`×114（400 km/h）、`16900`×18（325 km/h）。
- 与本类 `Maxspeed`：**相等仅 32/262**（恰好是 6 个 Maxspeed=13000 的 handler 族），**不等 230/262**。例：UH-1H `#43758` Maxspeed 11440（220）vs VC 13000（250）；Mi-24 `#44442` 17160（330）vs 13000（250）；AH-64 `#43854` 14560（280）vs 16900（325）；AH-1E `#43796` 14560（280）vs 20800（400）。
- **卡面/补丁按 Maxspeed 走**（§4.1 的 Steam 补丁逐项吻合）。VC 的实际用途没有任何一手说明：3dmgame 旧 moddingSuite 指南写 “CombatSpeed: determine a unit's locomotion speed? Might be useless since a proper module already take care of this”；WARNO In-Depth Guide 对 land 的 `VitesseCombat`/`RealRoadSpeed` 直接说 “not being used”；ResidentMario 的清洗脚本最后**删掉**了 `VitesseCombat`。
- 但 rd_mod 的 FPV 改装把 `Maxspeed` 与 `VitesseCombat` **都**设为 `speed × 52`（build_data.py:219,289；DATA_MODEL.md:130 说“两份数据必须同步改”），fpv.md:473 也说 native 直升机这两个字段都按每 km/h×52 的尺度。→ **改速度请两处一起改，并把“只改 Maxspeed 会不会被 VC 限速”留实验 MH-T1。**

### 5.2 本轮新发现：`WeaponSabordAngle` = 两轴炮塔 `AngleRotationBase` 的副本（39/39）

- 13 个 handler 有该属性（1.570796=90° ×11 handler/37 单位；2.094395=120° ×1 `#44675` Mi-8P；4.712389=270° ×1 `#43955` Alouette III KCar SA）；其余 56 个 handler **省略**该属性（不是 0）。
- 对 **39/39** 个有值单位，其 `WeaponManager` 里恰有 **1 个**带 `AngleRotationBase` 的 `TTurretTwoAxisDescriptor`，且该值 == handler.WeaponSabordAngle（误差 <1e-4）；其余 64 个有 TwoAxis 炮塔的直升机单位该字段全缺省、159 个没有 TwoAxis 炮塔。→ 该字段就是 **“侧射炮位的基方位/弧心（rad）”** 在移动处理器里的副本。
- 对应炮塔也确实朝侧面：UH-1H 的炮塔 `#56694`：`AngleRotationMax=1.396263`（80° 总弧）、`AngleRotationBase=1.570796`（弧心 90°）、pitch −30°..+45°、`VitesseRotation=2.617994`（150°/s）→ 可射弧 ≈ 50°–130°（机身一侧 80° 窗）。Mi-8P 炮塔 `#56403`：总弧 120°、弧心 120°；Alouette KCar 炮塔 `#55810`：80° 弧、弧心 270°。13 个有值 handler 里 11 个是 80° 总弧（10 个弧心 90°、#43955 弧心 270°），#44675 是 120°/120°，只有 `#44868`（S70/UH-60JA）是 360° 全周、弧心仍写 90°。
- **推断**（未测）：移动处理器用这个角决定“侧炮对准目标的机身朝向/转向”，或只是生成时从炮塔复制的冗余。法语 *sabord* = 舷侧炮门。**它≠射界宽度**（宽度是炮塔的 `AngleRotationMax`）、也≠俯仰。实验 MH-T5；要点：改炮塔 `AngleRotationBase` 时同步改它。

`TTurretTwoAxisDescriptor.AngleRotationBase` 的语义来自深档 [TTurretTwoAxisDescriptor.md](TTurretTwoAxisDescriptor.md)（135/1874 个炮塔有值，rad，0=车体正前；toolkit 叫 “Traverse center”）。

### 5.3 `CriticalEffectModule`：69 个 handler 与 262 个单位共用同一张表

- 69/69 → `TCriticalEffectModuleDescriptor #43694`，`_ShortDatabaseName = CriticalEffectModule_Helico`，`ControllerName = CriticalEffectController`。`#43694` 的**全部入边**只有两条：69 个 `TMouvementHandlerHelicopterDescriptor.CriticalEffectModule` + 1 个 `TModuleSelector #30794.Default`；而 `#30794` 被 **262 个**直升机的 `Modules['CriticModule']` 引用。也就是 **每个单位的 `CriticModule` 与 handler 的 `CriticalEffectModule` 同指 #43694**（与全库 2,204 单位 0 mismatch 的规律一致；见 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md)）。
- `#43694` 内容（7 props）：`EffectsOnFront` 4 条：`#55605/#55606 LimitPrecision`（Limitation 0.05，60 s；#55606 另有 `LimitOnMG=True`）、`#55607 RemoveAmmo`（LossRatio 0.5）、`#55608 DisableShoot`（60 s）；`EffectsOnSides` 4 条：`#55609 ReduceSpeed`（Multiplier 0.5，60 s）、`#55610/#55611 LoseFuel`（LossRatio 0.25/60 s 与 1.0）、`#55612 AddDamages`（2.0）；`EffectsOnRear` 3 条：`#55613 ReduceHelicoManiability`（Multiplier 0.25，60 s，Token 对应 “Collective malfunctioning”）、`#55614 Disrupt`（10 s，Token 对应 “Tail rotor damage”）、`#55615 DieDieDie`；`Bounds {1:10}`；`TerrainCriticalEffectTimer 5.0`；无 `EffectsFromTerrain`。
- **两条路哪条驱动战斗暴击/地形/其它，未证实**（`TCriticalEffectModuleDescriptor` 深档的 CM-T1 与实验 MH-T6）。改暴击表：clone `#43694` 与被改的 `TCriticalEffect_*`（别原地改 262 单位共享的 #43694），然后**同时**把 unit `Modules['CriticModule']` 的 selector 与 handler `CriticalEffectModule` 接过去（或都克隆）。只改一边可能“换表没生效”或两路不一致。

## 6. 典型实例：全值（16 个 handler）

> 速度/加速度列已 ÷52 换成 km/h（km/h/s）；Cyclic/Torque、G、倾角、Mass、RotorArea、Temps 是 raw；`—` = 该 handler 省略 `WeaponSabordAngle`（不是 0）。`Accel/Decel` 已换算。全 16 字段的 raw 值在 JSON `sample_instances`。

| handler | 代表单位（unit id） | 单位数 | Maxspeed | Upward | Cyclic/Torque | G | Incl.° | Mass | RotorArea | Temps | Accel/Decel | Sabord |
|---:|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|
| `#43758` | `Unit_UH1H_Huey` (#20527) | 12 | 220 | 40 | 80/60 | 2.2 | 89 | 4100 | 153 | 5 | 20/20 | 90° |
| `#43796` | `Unit_AH1E_Cobra` (#20306) | 11 | 280 | 50 | 130/110 | 3.5 | 89 | 4300 | 140 | 2 | 40/40 | — |
| `#43854` | `Unit_AH64_Apache` (#20315) | 5 | 280 | 75 | 100/100 | 3.0 | 89 | 8500 | 168 | 2 | 30/30 | — |
| `#44228` | `Unit_MI_17` (#20432) | 23 | 250 | 40 | 60/60 | 1.8 | 60 | 12000 | 380 | 5 | 20/20 | — |
| `#44442` | `Unit_MI24_Hind` (#20417) | 17 | 330 | 50 | 80/60 | 2.5 | 89 | 11000 | 235 | 5 | 20/20 | — |
| `#43768` | `Unit_OH58D_Kiowa` (#20483) | 9 | 220 | 40 | 130/110 | 2.5 | 89 | 3000 | 90 | 2 | 40/40 | — |
| `#44313` | `Unit_Ka_50` (#20395) | 3 | 330 | 75 | 100/100 | 3.0 | 89 | 12000 | 225 | 2 | 30/30 | — |
| `#44453` | `Unit_MI26` (#20419) | 4 | 300 | 40 | 40/30 | 1.8 | 60 | 50000 | 800 | 5 | 20/20 | — |
| `#43702` | `Unit_A109_CM_ITOW_ITA` (#20295) | 3 | 285 | 75 | 110/120 | 3.5 | 89 | 1800 | 85 | 2 | 40/40 | — |
| `#43844` | `Unit_AH1W_Super_Cobra` (#20314) | 1 | 350 | 50 | 130/110 | 3.5 | 89 | 4300 | 140 | 2 | 40/40 | — |
| `#44612` | `Unit_MI_4` (#20448) | 14 | 180 | 40 | 60/60 | 1.8 | 60 | 12000 | 380 | 5 | 20/20 | — |
| `#44081` | `Unit_CH47_Super_Chinook` (#20360) | 5 | 320 | 30 | 40/30 | 1.8 | 60 | 22000 | 520 | 5 | 20/20 | — |
| `#44404` | `Unit_MD_500_Rocket_NK` (#20411) | 1 | 260 | 75 | 130/120 | 3.5 | 89 | 1800 | 85 | 2 | 30/40 | — |
| `#44675` | `Unit_MI_8P` (#20460) | 1 | 250 | 40 | 60/60 | 1.8 | 60 | 12000 | 380 | 5 | 20/20 | 120° |
| `#43955` | `Unit_Alouette_III_KCar_SA` (#20331) | 1 | 210 | 60 | 130/120 | 3.5 | 89 | 1800 | 85 | 2 | 40/40 | 270° |
| `#45014` | `Unit_UH1B_ROK` (#20523) | 1 | 220 | 25 | 80/60 | 2.2 | 89 | 4100 | 153 | 2 | 40/40 | 90° |

- 族谱示例：`#43758` 服务 UH-1H / UH-1N / Bell 204/205 / CH-118 / CH-135 / AB204 / Dornier 205 等 12 个；`#43796` 服务 AH-1E/F/J/S/T、Sea Cobra、Tzefa 等 11 个；`#43854` 服务 AH-64A/D、AH-64 NL/Escort、Peten 5 个；`#44313` 服务 Ka-50、Mi-28A、Lynx 3 三个；`#44081` 是 CH-47 运输型（Super Chinook / CH147 / H47J 等，Upward 30、Mass 22000/520）；`#44404` 是唯一加速≠减速的 MD500 火箭型（30/40）。**同「族」不一定同 handler**（AH-1W 单独 `#43844` 350 km/h；`#43854` 的 AH-64 与 #44313 的 Mi-28A 不同 handler）。
- 262 架在 `data/schema/units.json` 里：Factory 11 直升机 167、10 侦察 45、3 后勤 42、12 海军 8；role：Transport 72、Gunship 52、Recon 44、ATGM 31、Supply 26、Command 16、AA 15、ATGM/AA 6；23 国（US 28、URSS 23、POL 18、FR 15、ITA 14、NK 12、CHI 12、UK 12、RDA 11、ISR 11、ROK 10、SA 10、YUG 10、TCH 10、HOL 10…）。

## 7. 共享统计（69 个 handler → 262 个单位）

| 单位数/ handler | 1 | 2 | 3 | 4 | 5 | 6 | 9 | 11 | 12 | 13 | 14 | 15 | 17 | 23 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| handler 个数 | 23 | 13 | 12 | 7 | 4 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

- 合计 69 个 handler / 262 个单位；**23 个 handler 是单单位专用**。共享最多的：`#44228` 23（Mi-8/17 族）、`#44442` 17（Mi-24 族）、`#43880` 15（MD500/Bo105/AH-6C 等轻侦察）、`#44612` 14（Mi-4）、`#44205` 13（Mi-2）、`#43758` 12（UH-1H 族）、`#43796` 11（AH-1 族）、`#43768` 9（OH-58/206 族）、`#44179` 9（Gazelle 族）。
- 每个 handler 的 selector 是**专属的**（1:1），没有两个 handler 共用一个 selector，也没有一个 handler 多个 selector。共享来自“一个 selector 被多单位 `Modules` 引用”：所以**改共享 handler 或共享 selector.Default 都会影响全组**。
- 原版的“模板化”很强：69 个里 23 个单用，但 31 种物理 tuple / 58 种全 tuple；常见的编组是轻型（Mass 1800、Rotor 85、Cyclic 130、Torque 120、GF 3.5）与重型（Mass 22000/50000、Rotor 520/800、Cyclic 40、Torque 30、GF 1.8）。完整数值见 [JSON](../../../data/modules/deep/TMouvementHandlerHelicopterDescriptor.json) `sample_instances` 与证据（69 个分布都在 `evidence`）。

## 8. 证据：社区资料 / rd_mod / EXE

- **WGRD Mod Toolkit** `movement-sensors.md` §Aircraft and helicopters：`UpwardSpeed` = climb speed（registered controls use km/h）；`LateralSpeed` = lateral-motion input（**no km/h conversion established**）；`CyclicManoeuvrability`/`TorqueManoeuvrability` = pitch/cyclic and yaw response inputs；`GFactorLimit`/`MaxInclination` = aircraft turning and bank constraints。`values-and-ownership.md`：converted speed `km/h = raw/52`；acceleration/braking 同；缺省（Unset）与 0 不同。
- **WARNO-DATA Data Dictionary**（后继作同名字段）：`GFactorLimit`、`CyclicManoeuvrability`、`TorqueManoeuvrability`、`MaxInclination`、`RotorArea`、`Mass` 全部只写 “Controls movement in some way, though in what way is uncertain.” → 社区也没有公式。
- **ResidentMario/wargame-data**：README 把 `CyclicManoeuvrability/GFactorLimit/LateralSpeed/Mass/MaxInclination/RotorArea/TorqueManoeuvrability/UpwardsSpeed` 列为直升机专属；`notebooks/05`：`Maxspeed/52`、`UpwardSpeed/52`、`MaxAcceleration/52`，`TempsDemiTour` 改名 `TimeHalfTurn`，最后**删掉 `VitesseCombat`**。其数据字典没有给出这些字段的物理量纲。
- **官方补丁公告（Steam 2014-04 多条 + v.130278）**：与库值吻合的 `Maxspeed` 例子：Mi-2 220→200（#44205/#44478 = 10400）、Mi-26 250→300（#44453 = 15600）、Bell 412 260（#44012 = 13520）、UH-1H 220（#43758 = 11440）；玩家维基 TACOM/OH-1 页也给 UH-1H 220、UH-1A 205、OH-1 280（=#44777 Maxspeed 14560）。
- **rd_mod FPV（`fpv.md` §3.25–3.26）**：把 `MaxAcceleration/MaxDeceleration` 2080→10400、`Cyclic` 130→650、`Torque` 110→550、`LateralSpeed` 2600→13000、`UpwardSpeed` 2080→10400、`GFactor` 2.5→12.5、`TempsDemiTour` 2→0.4 s，`MaxInclination` 保持 89°、`Mass/RotorArea/Maxspeed` 不动 → **出生时原生速度 NaN / C++ Runtime Error（bad_alloc/地址空间）**；只把 `LateralSpeed/UpwardSpeed` 恢复 2600/2080 后 PID12332 正常完成 25→80 m 爬升和后续移动。`build_data.py:207-212` 注释：**“LateralSpeed/UpwardSpeed are speed limits, not acceleration or turning rates. Multiplying them caused NaN native launch physics (fpv.md 3.26).”** 同文件 :219/:289 两处 speed 都设；`:212` `TempsDemiTour / 5`。未分别证明两项中哪一个单独致错。
- **EXE**：`WarGame3.exe` 只读扫描（未改）在 0x15c8018–0x15c8220 列 `CyclicManoeuvrability/GFactorLimit/LateralSpeed/Mass/MaxInclination/RotorArea/TorqueManoeuvrability/UpwardSpeed/TMouvementHandlerHelicopterDescriptor/WeaponSabordAngle`；`re_rtti.txt` 8816–8823 的 `TCommandSolver<THelicopterSolverNonYawState, THelicopterParamsCanHaveThrustTable<…>>` / `TWaypointScorer<THelicoAttitudeScorer>` / `TMouvementHandlerHelicopter` 等证明有 native 直升机姿态/航路求解器。
- **旧浅层校正**：旧 `04-move-sense` 的数字（69/262/69 selector、CriticalEffectModule 全 #43694、LateralSpeed 恒 2600）全部复现。本轮新增/改正：MaxInclination 的度证据；`WeaponSabordAngle = AngleRotationBase`（39/39）；`VitesseCombat` 三档、230/262 不等；共享分布；31 种物理 tuple；`UnitMovingType=6` 的固定翼也含在内。

## 9. 怎么用 / 改法清单（按顺序）

1. **选模板**：同档位、同职能找下表（`#handler / 族 / 单位数 / 速度 km/h / Cyclic, Torque / 备注`）：
   - 轻侦察/通用：`#43768` OH-58/206 族（9；220；130/110；Mass 3000/Rotor 90）；`#43880` MD500/Bo105/AH6C/拉哈图夫（15；260；130/120；GF 3.5、UpW 75、Mass 1800）；`#43702` A109（3；285；110/120；Mass 1800）。
   - 攻击：`#43796` AH-1E/F/J/S/T 族（11；280；130/110；GF 3.5）；`#43854` AH-64A/D/Peten（5；280；100/100；GF 3.0）；`#44442` Mi-24 族（17；330；80/60）；`#44313` Ka-50/Mi-28A/Lynx3（3；330；100/100）；`#43728` A129/Tigre（4；280；100/100）。
   - 运输：`#43758` UH-1H 族（12；220；80/60）；`#44228` Mi-8/17 族（23；250；60/60）；`#44006` UH-1D/Bell 204/205 等（3；205；80/60；带 90° sabord）；`#44081` CH-47 运输族（5；320；40/30）；`#44453` Mi-26/Mi-6（4；300；40/30）；`#44125` CH-53/Yasur（5；320；40/30）；`#43985` Super Puma/Oryx（2；300；90/80）。
2. **要动就克隆两条**：`clone` handler → `clone` 单位 `Modules['MouvementHandler']` 的 selector（保留 `Selection=[#34410]` 和 `ControllerName='MouvementHandlerController'`）→ 新 selector `Default` 指向新 handler → 该单位 `Modules['MouvementHandler']` 改指新 selector。只 clone handler 或只改共享 selector.Default 都会连带/无效。
3. **改值**：`Maxspeed = km/h×52`、`UpwardSpeed = km/h×52`、`MaxAcceleration/MaxDeceleration = km/h/s×52`；`MaxInclination` 写度；`TempsDemiTour` 写秒；`Mass/RotorArea` 用现有档位（不要按实车精确换算）；`GFactorLimit` 按 1.8/2.2 写（float32 噪声）。
4. **核速度另一处**：同一单位的 `VitesseCombat`（3 档 250/325/400）按 rd_mod 经验一起改为目标速度×52；并留意它原本可能低于或高于 Maxspeed。实验 MH-T1。
5. **调机动**：先只改 `CyclicManoeuvrability` 或 `TorqueManoeuvrability`；`GFactorLimit` 与 `MaxInclination` 分开（后者保持度）；`TempsDemiTour` 单独试时长；不要直接把 LateralSpeed/UpwardSpeed 同放大（MH-T2/T3）。
6. **调受击**：clone `#43694` 与相关 `TCriticalEffect_*`，同时改 `unit.Modules['CriticModule']`（selector #30794 或其 clone）和 handler.`CriticalEffectModule`。参考 `TCriticalEffectModuleDescriptor.md`；别原地改。
7. **炮门角**：`WeaponSabordAngle` 只在有侧射炮塔时报，值 = 单位两轴炮塔 `AngleRotationBase`（rad）；改炮塔弧心要同步；无炮塔则省略。实验 MH-T5。
8. **验证**：`UnitMovingType=6` 两处一致；selector/ handler `ControllerName` 一致；`CriticalEffectModule` 两条路一致；`Modules['HeliApparence']→#30805` 仍在（若整机复制）；所有改动对象不共享原版引用。

## 10. 坑（浓缩清单）

- **先克隆 handler + selector**；共享 1–23 单位；光 clone handler 不改 selector 无效。
- **Maxspeed 与 unit.VitesseCombat 是两处数据**（230/262 不等）；只改一处是否被另一处限速未证。
- **LateralSpeed / UpwardSpeed 是 speed limit**；两者同时 ×5 在 rd_mod 触发过出生 NaN/崩溃（未隔离单项）。一次一个，小步。
- **MaxInclination 是度**（89 不是 1.55 rad）；**GFactorLimit 是 G**。
- **WeaponSabordAngle 是弧度弧心副本**，不是射界宽度；可选；没有就省略（别写 0）；与炮塔 `AngleRotationBase` 同步。
- **CriticalEffectModule 与 CriticModule 是两条路、同一个 #43694**；别原地改 #43694；要改两条都改。
- **四个名字别混**：槽键 `MouvementHandler` / controller `MouvementHandlerController` / 类 `TMouvementHandlerHelicopterDescriptor` / 字段 `CriticalEffectModule`（不是 CriticModule）。
- **filter #34410 是共享的**（OR ParamId 11∈{1,2}）；别原地改；克隆 selector 照抄 Selection。
- **UnitMovingType=6 也是固定翼**（541 = 262+279）；按 handler 类选，不要按 6。
- **Mass / RotorArea 是粗档位**（CH-53、Super Frelon 也 50000/800）；别按实车“修正”。
- **无 `_ShortDatabaseName` / `ClassNameForDebug`**：只能 id/族/单位认。
- **高度不在这里**：`LowAltitudeFlyingAltitude` / `NearGroundFlyingAltitude` 在 `TPositionModuleDescriptor`。
- **TempsDemiTour 是秒**；**float32 的 GFactor 噪声**（1.8 = 1.79999995）。
- 旧浅层中 `MaxInclination 疑为度`、`WeaponSabordAngle 语义待确认` 已被本轮证据取代。

## 11. 未知 / open questions

1. **运行时公式**：Cyclic / Torque / GFactor / MaxInclination / Mass / RotorArea 在 native solver 里是线性系数、上限还是查表？EXE 有 `THelicopterSolverNonYawState`/`THelicopterParamsCanHaveThrustTable` RTTI，但未函数级反汇编。
2. **Mass / RotorArea 的量纲与作用**：像 kg/m² 且多数符合实机，但 CH-53/Super Frelon 也 50000/800 → 粗档位；是否真进升力/惯性求解，未测（MH-T4）。
3. **VitesseCombat 用途**：仅 250/325/400 三档，230/262 与 Maxspeed 不等；卡面按 Maxspeed；是战斗中速度/上限/仅显示/AI 用途未知（MH-T1）。
4. **WeaponSabordAngle 的实际作用**：39/39 = `AngleRotationBase`，但它是移动求解器用来转机身对准侧射弧心，还是只作炮塔数据的冗余副本？省略时缺省多少？90° 是左还是右？MH-T5。
5. **LateralSpeed 的换算/上限**：Toolkit 说没有 km/h 换算；2600(/52=50) 只是数值巧合式吻合；它与 UpwardSpeed 谁导致 ×5 的 NaN/C++ 崩溃未隔离（MH-T2）。
6. **CriticalEffectModule 双路径**：handler 字段与 unit.CriticModule 都→#43694；哪条驱动战斗暴击、哪条驱动地形/其它？只改一条会怎样？MH-T6 / CM-T1。
7. **GFactorLimit 与 MaxInclination、TempsDemiTour 的具体合成**：是否分别限制高速转弯/坡度/半转，无公开公式（MH-T3）。
8. **TempsDemiTour 是否字面 180° 秒数**：只有 2/5 两值，rd_mod 用过 ÷5=0.4 s，但没官方公式（MH-T3）。
9. **rd_mod 的 5× 机动配置**（Cyclic/Torque/GFactor ×5、Temps ÷5）在回退 Lateral/Upward 后能飞，但未分字段验证、未验证其它地图/天气/联机差异。
10. **#44404 的 1560/2080 不对称**是刻意还是数据纰漏？69 个里唯一一例，未测（MH-T7）。

## 12. 实验规格（全部 not_run，未启动游戏）

| id | 目的 / 做法（摘要） | 判据（详见 JSON） |
|---|---|---|
| **MH-T1** `maxspeed-vs-vitessecombat` | 克隆 UH-1H #20527 的 selector #30860 + handler #43758；A 只改 Maxspeed 11440→15600；B 再改 VC 13000→15600；C 只改 VC→26000；D 原样。读卡面/固定距离用时。 | 卡面 300→卡面=Maxspeed；A 卡 250 而 B 达 300→VC 是上限；C 变→VC 也参与显示/限速。 |
| **MH-T2** `lateral-upward-crash-isolation` | 同族克隆：#43758 的 A 只 Upward 2080→10400；B 只 Lateral 2600→13000；C 两者；D 原样。看出生 NaN/C++ 错误与爬升用时。 | 定位元凶；A 快爬不崩→Upward 是爬升上限；只 C 崩→组合交互。 |
| **MH-T3** `turning-fields` | 克隆 AH-1E #20306 的 #30897/#43796；A Cyclic 130→65；B Torque 110→55；C GFactor 3.5→1.75；D Temps 2→4；E 全改；F 原样。测悬停 180° 与全速转弯。 | 区分俯仰/偏航/G 限/半转秒数；D 翻倍→Temps=秒。 |
| **MH-T4** `mass-rotorarea-physics` | 克隆 AH-1E #20306 的 #30897/#43796（与 MH-T1/T2 同法）；A Mass 4300→12000；B RotorArea 140→300；C 两者；D 原样。测加速/爬升/转弯。 | A 变慢→Mass 参与；B 变快→面积参与升力；都不变→仅档位。 |
| **MH-T5** `sabord-angle` | 克隆 UH-1H #20527 的 #43758/#30860（炮塔 #56694 弧心 90°）；A 只把 WeaponSabordAngle→0；B→π；C 同时把 clone 炮塔弧心→0；D 只改炮塔弧心。侧面/前方开火看姿态/可射界。 | 哪项改变侧射→ field 是否被读、是否必须与炮塔一致。 |
| **MH-T6** `critical-dual-path` | A 只改 clone handler 的 CriticalEffectModule→CE'（#43694 克隆，rear 的 #55614 TimeOut 10→120）；B 只改 unit CriticModule→同一 CE'；C 原样。尾后攻击看暴击症状。 | A 生效→handler 路；B 生效→unit 路；都生效→并行。 |
| **MH-T7** `accel-decel-independent` | 克隆 #43758：A 只 MaxAcceleration→2080；B 只 MaxDeceleration→2080；C 两者；D 原样；另核 #44404（1560/2080）。测 0→220 用时与停距。 | 是否独立；不对称是否真实生效。 |

## 13. 来源（本轮查过）

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → 本类；`docs/modules/04-move-sense.md` §本类；`docs/modules/00-overview.md` §1/§3。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.2（模块表）/§3.4 要点（km/h=raw÷52 等换算）/§3.6；`docs/NDF_DATA_GRAMMAR.md` §4.2（selector）/§4.3（filter）/§4.4（UnitMovingType 6=541）；`docs/UNIT_SCHEMA.md`（类速查 69/16）。
- 深档：[THeliApparenceModuleDescriptor.md](THeliApparenceModuleDescriptor.md)（262/262 同集合、#30805 直挂）、[TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md)（#43694、两条入边、CM-T1）、[TModuleSelector.md](TModuleSelector.md)、[TTurretTwoAxisDescriptor.md](TTurretTwoAxisDescriptor.md)（AngleRotationBase 是弧心 rad）。
- Toolkit：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` §Aircraft and helicopters / §Ground movement；`…/values-and-ownership.md`；GitHub: https://github.com/BlackTeaRemos/WGRD-Mod-Toolkit 。
- rd_mod：`archive/research/rd_mod-src/fpv.md` §3.25–3.26（第 419–435 行）、473/477 行；`development/docs/DATA_MODEL.md:130`；`development/tools/runtime/fpv/build_data.py:206-220,289`；`new schema.md:115`；`modern data/SPEED_MODEL.md`。
- 旧档：`archive/shelved/docs/FIELD_GLOSSARY.md`（旧字段词典）；`archive/shelved/reverse_engineering/re_rtti.txt:8816-8823`；`WarGame3.exe` 只读字符串/RTTI 扫描（0x15c8018–0x15c8220；0x1af4a88–0x1af4d82）。
- 网页：https://github.com/ResidentMario/wargame-data （README + notebooks/05）；https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary ；https://bbs.3dmgame.com/thread-4176597-2-1.html ；Steam 2014-04 补丁公告：https://store.steampowered.com/news/posts?appids=222750%2c58610%2c251060&enddate=1397838178&feed=steam_community_announcements ；v.130278 补丁：https://wargame.fandom.com/wiki/Red_Dragon_v.130278_patch_notes （Bell 412 260）；https://wargame.fandom.com/wiki/TACOM 、https://wargame.fandom.com/wiki/OH-1_Ninja （UH-1H 220 / OH-1 280 对照）。

完整结构化证据（69 个分布、16 个 sample_instances 的 raw 全值、全部来源、7 条实验规格）在 [JSON](../../../data/modules/deep/TMouvementHandlerHelicopterDescriptor.json)。
