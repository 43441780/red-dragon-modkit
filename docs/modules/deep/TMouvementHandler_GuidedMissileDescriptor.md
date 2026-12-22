# TMouvementHandler_GuidedMissileDescriptor · 制导导弹移动处理器（深度档案）

> 状态 **needs_test**　·　置信度 **确定**（73 实例 / 15 属性 / 全部填充 / 引用 / 共享 / 360 弹覆盖 / 数值分布 = `everything.ndfbin` 回库重算；字段语义主要来自 Toolkit 与 rd_mod，运行时公式、更新频率、随机项单位与实测效果 = 未验证）。
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,641 个 `TUniteDescriptor`），以下全部计数为 2026-12-21 本次回库重算。
> 机器可读版：[TMouvementHandler_GuidedMissileDescriptor.json](../../../data/modules/deep/TMouvementHandler_GuidedMissileDescriptor.json) · 作者 deep-moveguided · 2026-12-21
> 未启动游戏、未改 NDF；§10 全部是 **not_run** 实验规格。

## 1. 一句话 & 数据速览

**制导导弹的飞行处理器：73 个实例经 `TUniteDescriptor.Modules['MouvementHandler']` 的直挂 ObjectReference（无 selector）覆盖全部 360 个 `Missile_*` 弹体；管顶速、加速度、每更新转向上限、受控随机修正、失控旋转/方向扰动/计时器和 3 个推进 FX token。它不含导引方式（在 `TModuleGuidedMissileDescriptor`），也不是弹药或伤害。**

| 项 | 实测值（everything.ndfbin 回算） |
|---|---|
| 类 | `TMouvementHandler_GuidedMissileDescriptor`，class_id 227；声明 **15** 个属性 |
| 实例 | **73** 个，id **102869–108083**；无 `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId` |
| 填充 | **15/15 × 73/73 = 1,095/1,095**，无缺省；**0 个 ObjectReference 字段**（10 个数值 Float32 + TempsDemiTour + ControllerName(TableString) + 3 个 FX TableString） |
| 出引用 | **0**；FX token 是 TableString 名，不是引用 |
| 直接入边 | `TUniteDescriptor.Modules['MouvementHandler']` **360 条直挂**（索引恒为 7）；无 selector、无其它类 |
| selector | **0** 个指向本类；全库 559 个 `ControllerName='MouvementHandlerController'` 的 selector = 固定翼 279 + 陆上 211 + 直升机 69 |
| 覆盖 | **360** = 360 个 `Missile_*` 的 `TUniteDescriptor` 全部（无别的单位，0 漏挂）；360 个 `TAmmunition.MissileDescriptor` 1:1 指向这些弹体 |
| 同单位制导 | `TModuleGuidedMissileDescriptor` 3 个（277 / 68 / 15 弹）；`Guidance` 与弹药侧 360/360 一致（0/1/2 = 277/68/15） |
| 共享 | 23 个单例 handler；50 个共享（覆盖 337 弹）；最大 `#103167` **44** 弹；中位 2，均值 4.93 |
| 反舰 | 32 弹带 `Damage` 槽，仅落在 5 个 handler：106173×11、105497×8、103541×6、106189×5、103420×2 |
| T-34 | **不在链上**（T-34 → selector #22640 → `TMouvementHandlerLandVehicleDescriptor #36088`） |

**最该记住的 7 条：**

1. **挂法是直挂**：360/360 的 `TUniteDescriptor.Modules['MouvementHandler']` 直接是 ObjectReference（索引 7），没有 `TModuleSelector`。`unit_model.import_unit` 会标 `direct: true`，controller 取对象自己的 `ControllerName='MouvementHandlerController'`。不要把陆/海/空单位的三跳 selector 抄来。
2. **`GuidedMissile.Mouvement` 只是槽名字符串 `'MouvementHandler'`**（TableString），不是对象引用；换 handler 唯一入口是弹体的 Modules 槽。制导（`Guidance`）在另一个模块，3 个模块对象 277/68/15，handler 不按导引方式区分（有 9 个 handler 同时覆盖 radar+normal）。
3. **73 个 handler → 360 弹，50 个共享**：改前必须 clone handler 再指给目标弹体（弹体与弹药 1:1；handler 不是）。不要原地改 #103167（44 弹）等。
4. **`AutoGyr` / `AutoGyrWhenUncontrollable` 是“每次移动更新的转向上限 = 值 × 0.2 度”**（Toolkit），不是 °/s。30 → 6°/更新，80 → 16°/更新；更新频率未知（不能直接换 °/s 或半径）。
5. **速度有两套换算**：Toolkit/TK3600 的显示口径 `km/h = raw ÷ 52`；rd_mod 的地图位移口径 `m/s = raw ÷ (520/7) = raw×7/520`（两者差 2.52×，有 FPV 对直升机速度刻度的旁证）。780000 = 15000 km/h = 10500 m/s。`MaxAcceleration` 同理：raw÷52=km/h/s，raw÷74.2857=m/s²。
6. **`TempsDemiTour` 73/73=0.1、3 个 FX token 全常量**；73 个数值 tuple 全部互不相同。最特别的是 `#108083` Rb05（失控项 1 / 0.1 / 0.1 / 5、计时 0.5/1.0）和 `#106862` 制导炸弹（5 / 5 / 1 / 5）。
7. **数据线索**：360/360 导弹弹药的 `TAmmunition.FX_vitesse_de_depart` 数值恰好等于对应 handler 的 `MaxAcceleration`（如 #81222=65000），但两者无 ObjectReference；这是“初速/加速曲线”最值得验证的关系（GM-T7），不能直接当初始速度的证明。

## 2. 它做什么：挂接链与引擎线索

```text
Unit_2K12_Kub #18634  (TUniteAuSolDescriptor)
 ├─ Modules['WeaponManager'] → TWeaponManagerModuleDescriptor #34440
 │     └─ turret #47364 → TMountedWeaponDescriptor #59047
 │           └─ Ammunition → TAmmunition #81222
 │                 └─ MissileDescriptor → TUniteDescriptor #94153  (Missile_SAM_9M336_salvex3)
 │                       ├─ Modules['GuidedMissile'] → TModuleGuidedMissileDescriptor #102868  (Guidance=1)
 │                       │      Mouvement='MouvementHandler' / Apparence='ApparenceModel' / Position='Position'  ← 都是槽名字符串
 │                       ├─ Modules['MouvementHandler'] → TMouvementHandler_GuidedMissileDescriptor #102869
 │                       │      ← 直接 ObjectReference（无 TModuleSelector）；360/360 索引 7
 │                       ├─ Modules['TypeUnit'] #102864 · Flags #102865 · Position #102866 · LinkTeam #20864
 │                       ├─ Modules['Experience'] → TModuleSelector #21274 → …
 │                       └─ Modules['ApparenceModel'] #102867（外观链）
 └─ 其它（Fuel / Scanner / … 不在本类链上）
```

- **是什么**：`MouvementHandlerController` 槽的制导导弹实现类（native `TMouvementHandler_GuidedMissile`；RTTI 019B9DA4）。它只存“怎么飞”：顶速、最大加速度、受限更新转向、受控随机修正、失控后的扰动/计时器、推进视觉 token。它 **不存** 导引方式、射程、命中率、伤害、装填、模型、弹药库存，也没有 `DescriptorId` 之类身份字段。
- **怎么被读到**：导弹弹体 `TUniteDescriptor` 的 8 个标准槽（328 弹）或 9 个槽（32 个反舰多 `Damage`）中，`MouvementHandler` 在索引 7。`GuidedMissile` 模块的 `Mouvement` 字段只是 `'MouvementHandler'` 槽名，因此 controller 按槽名获取本处理器；真正的对象引用在弹体 Modules 里。
- **不是 Lu/Heli/Airplane 的 selector 路**：全库 `TModuleSelector` 10,918 个，其中 `ControllerName='MouvementHandlerController'` 559 个 = Airplane 279 + Land 211 + Heli 69，**没有一个 Default 指向本类**。本类 73 个对象没有入边 TModuleSelector。另一处直挂 controller 是 `TUniteDescriptorBarycentre #114238 → TMouvementHandler_BarycentreModuleDescriptor #114242`（非本类，说明直挂模式不是导弹独占）。
- **与导引方式无关**：3 个 `TModuleGuidedMissileDescriptor`：`#102891`（无 `Guidance`→0；277 弹）、`#102868`（1；68 弹）、`#106253`（2；15 弹）。这些 `Guidance` 与弹药侧 `TAmmunition.Guidance` 360/360 一致。handler 层面：normal-only 50 个、radar-only 9、radar+normal 9、antiradar-only 4、normal+antiradar 1（#106665）。例：#103167 里的 `Missile_SAM_RAPIER_FSA` 是雷达（1）而其余 43 弹为 0；#106795 里 `Missile_RS_2US` 为 0 而其余 16 弹为 1。
- **与弹药 1:1**：360 个 `TAmmunition.MissileDescriptor` → 360 个不同弹体（无重复/无漏），这些弹药 `ProjectileType=5` 360/360。每个弹体还会被 1 个弹药引用，所以“换 handler”只需改弹体的 Modules 槽，不必改弹药。
- **native 线索（不是行为证明）**：`WarGame3.exe` 只读扫描 0x15c828c = `TMouvementHandler_GuidedMissileDescriptor`；紧随其后 0x15c82b8–0x15c83c8 连续 11 个字段名（AutoGyr、FxPropulsionOnToken、FxPropulsionOffToken、FxStartPropulsionToken、AutoGyrWhenUncontrollable、TimeMax/TimeMinBetweenRandomMoveWhenUncontrollable、RangeChaos、AngleMaxForRandomMouvUncontrollable、RotationSpeedWhenUncontrollable、ChaosSpeed）。EXE 中找不到 `fx_propulsion_on/off`、`fx_fire` 字面量（FX 名由数据/外部 FX 表解析）。`archive/shelved/reverse_engineering/re_rtti.txt` L8800–8805、L8824–8825 有 `TMouvementHandler_GuidedMissile` / `TMouvementHandler_GuidedMissileDescriptor` / `TProperty<...>`；rd_mod `WEAPON_TARGET_SYSTEM.md` L100–102 给 vtable 019B00AC / 019B9E40 / 019B9DA4。**只做了字符串/RTTI 只读检查，未函数级反汇编。**
- **它不适用于**：T-34 等 `TUniteAuSolDescriptor`（无此槽）；T-34 走 `TMouvementHandlerLandVehicleDescriptor #36088`。导弹 `TUniteDescriptor` 没有 `VitesseCombat`（22 个声明字段里无），不能用它同步。

## 3. 全部 15 个声明属性（全表）

> 类型取自类声明；填充为 73 实例回算，**全部 73/73**。为便于阅读按“飞控 → 受控随机 → 失控 → 特效”排，与声明顺序不同。括号内是换算/档位。完整典型值分布见 §4；改法/坑详见 JSON `key_fields`。

| # | 属性 | 类型 | 填充 | 含义 / 单位 | 典型值（73 实例） | 改法 / 坑 |
|---:|---|---|---:|---|---|---|
| 1 | **`ControllerName`** | TableString | 73/73 | 控制器分派键。恒 `MouvementHandlerController`；与 selector 同名字段同义，但本类无 selector。不是槽键 `MouvementHandler`。 | 恒 `MouvementHandlerController` | 保持；扁平 project 的 link 用 controller 名，不要填槽键。 |
| 2 | **`Maxspeed`** | Float32 | 73/73 | 最大飞行速度 raw。**显示 km/h = raw ÷ 52**；地图位移 m/s = raw ÷ (520/7) = raw×7/520（两口径差 2.52×）。 | 22 档 20800–1040000；中位 208000（4000 km/h / 2800 m/s）。按弹加权 468000=64、780000=61。最快 #106849 1040000；最慢 #103228 20800。 | km/h 目标 ×52；世界 m/s 目标 ×74.2857。先 clone；与 MaxAcceleration 成对。GM-T1。 |
| 3 | **`MaxAcceleration`** | Float32 | 73/73 | 最大加速度 raw。**km/h/s = raw ÷ 52**；m/s² = raw ÷ 74.2857。rd_mod 说速度按加速度增长、加速度随速度衰减（不是恒定）。 | 11 档 15600–104000；中位 65000；按弹 104000=135、52000=63、26000=60。例 #102869 65000=1250 km/h/s=875 m/s²；最低 #106173 15600=300 km/h/s。 | km/h/s ×52 / m/s² ×74.2857；V/a 只是上界（0.75–30 s）。先 clone。360/360 弹药 FX_vitesse_de_depart 与它相等（未证关系）。 |
| 4 | **`TempsDemiTour`** | Float32 | 73/73 | 半转/转向时间输入（Toolkit: Turning input）。陆上车单位=秒；导弹上是否读取/是否秒未证。 | **恒 0.1**（0.10000000149，73/73） | 原版无别档；建议保持。若试 0.01/0.5/1/5 需 GM-T5；不要直接套秒语义。 |
| 5 | **`AutoGyr`** | Float32 | 73/73 | 受控阶段**每移动更新**转向上限 = **值 × 0.2 度**（不是 °/s；更新频率未知）。 | 14 档 11–80；中位 30。按弹 30=141、50=100；#103167=50、#102869=30、#103237=17、#103447=11；最大 80 #106192/#106207。折 2.2°/3.4°/6°/10°/16° per update。 | 增大更灵活；不要写 30=30°/s。0/负值语义未知，原版无样本。GM-T2。 |
| 6 | **`RangeChaos`** | Float32 | 73/73 | 受控飞行的随机修正幅度（Toolkit amplitude，无单位）。按距离 raw÷74.2857 推测：600→8.1 m、800→10.8 m、1000→13.5 m。 | 600×31、800×34、1000×8；按弹 150/182/28；中位 800。1000 的 8 个 handler 多为老弹/早期 MANPADS。 | 调大更抖/散；单位未证。GM-T4 用 600↔1200。勿与 AutoGyr 混。 |
| 7 | **`ChaosSpeed`** | Float32 | 73/73 | Toolkit: “Random speed”；无单位/基准。5–20 比 Maxspeed 小 4–5 个数量级，**不是主速度**（按 km/h 只有 0.1–0.4）。旧词汇表：内部速度。 | 10×37、15×30、20×4、5×2；按弹 192/145/14/9。20 只在 4 个旧 ATGM；5 只在 #106862、#108083。 | 不要千级放大；与 RangeChaos 成组小步（10→20）量散布。GM-T4。 |
| 8 | **`AutoGyrWhenUncontrollable`** | Float32 | 73/73 | 失控阶段转向上限，同 **值×0.2 度/更新**（Toolkit: Lost-control turn limit）。触发条件未定义。 | 30×33、10×32、25×5、5×1、20×1、1×1；中位 25；按弹 30=144、10=173。多为 SAM/AAM=10、ATGM/AGM=30；TOW #103237=25；#106862=5；#108083=1。 | 与 AutoGyr 分开调；原版最大 30。先 clone；GM-T3。 |
| 9 | **`RotationSpeedWhenUncontrollable`** | Float32 | 73/73 | 失控旋转阶段增量（Toolkit: Rotation-phase increment）；单位/性质未给。 | 10×38、15×29、30×4、5×1、0.1×1；中位 10。30 的 4 个=103228/106339/103491/103925；5=#106862；0.1=#108083。 | 调大更打转；勿与 turn cap 混。GM-T3。 |
| 10 | **`AngleMaxForRandomMouvUncontrollable`** | Float32 | 73/73 | 失控时随机方向扰动幅度（Toolkit amplitude）。像度（3.1 若弧度≈178° 不合理；推测°）。 | 3.1×65、6×4、10×1、2×1、1×1、0.1×1；中位 3.1；按弹 3.1=335。6 只在 4 个旧 ATGM；10 仅 #103216；0.1 仅 #108083。 | 调大摆动更大；与 RSU/计时器一起 GM-T4。 |
| 11 | **`TimeMinBetweenRandomMoveWhenUncontrollable`** | Float32 | 73/73 | 失控随机移动计时器下限（Toolkit: timer endpoints）。像秒，未证。 | 0.5×69、0.25×4；按弹 346/14。0.25 只在 103228/106339/103491/103925。 | 与 TimeMax 同调、保持 Min<Max；调小更频繁。GM-T4。 |
| 12 | **`TimeMaxBetweenRandomMoveWhenUncontrollable`** | Float32 | 73/73 | 失控随机移动计时器上限（Toolkit: timer endpoints）。 | 1.0×69、0.5×4；按弹 346/14。0.5 的 4 个与 TimeMin=0.25、AngleMax=6 成套。 | 与 TimeMin 同调；GM-T4。 |
| 13 | **`FxStartPropulsionToken`** | TableString | 73/73 | 发射/点火起始视觉动作名（Toolkit: launch visual action）。`fx_fire`（串表 19822）；另有 2 个 TFxHandler.Fx 写它（#59031/#59032，#47341 TFxLauncher）。 | 恒 `fx_fire` | 保持；GM-T6。不要当推速/时长。 |
| 14 | **`FxPropulsionOnToken`** | TableString | 73/73 | 推进器“开”的视觉动作名（Toolkit: motor-on）；NDF 里只有本类用此串（串表 27852）。 | 恒 `fx_propulsion_on` | 保持；外部 FX 资源按名解析。GM-T6。 |
| 15 | **`FxPropulsionOffToken`** | TableString | 73/73 | 推进器“关”的视觉动作名（Toolkit: motor-off）；串表 27853。 | 恒 `fx_propulsion_off` | 保持；GM-T6。 |

**声明字段顺序**（schema）：`AngleMaxForRandomMouvUncontrollable, AutoGyr, AutoGyrWhenUncontrollable, ChaosSpeed, ControllerName, FxPropulsionOffToken, FxPropulsionOnToken, FxStartPropulsionToken, MaxAcceleration, Maxspeed, RangeChaos, RotationSpeedWhenUncontrollable, TempsDemiTour, TimeMaxBetweenRandomMoveWhenUncontrollable, TimeMinBetweenRandomMoveWhenUncontrollable`。15 个都填满，无缺省、无可选字段。

## 4. 换算口径与值分布

### 4.1 `Maxspeed`：22 档（raw → km/h 显示 → 世界 m/s）

| raw | handlers | 弹数 | km/h = raw÷52 | m/s = raw÷(520/7) |
|---:|---:|---:|---:|---:|
| 20800 | 1 | 7 | 400 | 280 |
| 31200 | 1 | 4 | 600 | 420 |
| 36400 | 2 | 6 | 700 | 490 |
| 39000 | 9 | 35 | 750 | 525 |
| 46800 | 2 | 16 | 900 | 630 |
| 52000 | 2 | 16 | 1000 | 700 |
| 62400 | 4 | 10 | 1200 | 840 |
| 72800 | 5 | 16 | 1400 | 980 |
| 78000 | 3 | 18 | 1500 | 1050 |
| 104000 | 1 | 8 | 2000 | 1400 |
| 130000 | 1 | 2 | 2500 | 1750 |
| 156000 | 3 | 8 | 3000 | 2100 |
| 182000 | 1 | 1 | 3500 | 2450 |
| 208000 | 2 | 25 | 4000 | 2800 |
| 260000 | 2 | 15 | 5000 | 3500 |
| 364000 | 2 | 8 | 7000 | 4900 |
| 390000 | 3 | 9 | 7500 | 5250 |
| 468000 | 5 | 64 | 9000 | 6300 |
| 520000 | 1 | 1 | 10000 | 7000 |
| 650000 | 7 | 23 | 12500 | 8750 |
| 780000 | 15 | 61 | 15000 | 10500 |
| 1040000 | 1 | 7 | 20000 | 14000 |

- 统计（73 handler）：min 20800、p25 62400、median 208000、p75 650000、max 1040000；均值 347,794.5。按弹加权最大档是 468000（64 弹）与 780000（61 弹），不是最高的 1040000（7 弹）。
- **双口径**：`km/h = raw÷52` 有 Toolkit (`values-and-ownership.md`)、`missiles.md` 与 TK3600 速查表“all speed are x52 compared to real speed”三方；`m/s = raw÷(520/7)` 来自 rd_mod 的 FPV/APS 世界单位口径（`FPV.md:60` 520/7 内部单位/米；`missile.md:94,573` 62400→840 m/s、468000→6300 m/s）。两者差 2.52×，`FPV.md:473` 在直升机速度上明确记录了同一现象（10400=200 km/h，但世界位移 10400 单位/秒=140 m/s）。**不要混用**。

### 4.2 `MaxAcceleration`：11 档（raw → km/h/s 显示 → 世界 m/s²）

| raw | handlers | 弹数 | km/h/s = raw÷52 | m/s² = raw÷(520/7) |
|---:|---:|---:|---:|---:|
| 15600 | 1 | 11 | 300 | 210 |
| 19500 | 3 | 5 | 375 | 262.5 |
| 20800 | 3 | 16 | 400 | 280 |
| 26000 | 12 | 60 | 500 | 350 |
| 31200 | 1 | 2 | 600 | 420 |
| 36400 | 2 | 5 | 700 | 490 |
| 39000 | 3 | 17 | 750 | 525 |
| 52000 | 11 | 63 | 1000 | 700 |
| 65000 | 2 | 17 | 1250 | 875 |
| 78000 | 11 | 29 | 1500 | 1050 |
| 104000 | 24 | 135 | 2000 | 1400 |

- 统计：min 15600（#106173，11 弹）、median 65000、max 104000（24 handler/135 弹）；按弹加权 104000=135、52000=63、26000=60。
- rd_mod `missile.md:94,590`：52000→700 m/s²、104000→1400 m/s²；:94 说“实际速度按加速度增长，不瞬间设为最大速度”，并保留原生“随速度增加而减小的加速度形式”。所以 `Maxspeed / MaxAcceleration`（0.75–30 s，中位 4.5 s）只是恒定加速的上界，**不是** 0→顶速的真实时间。
- **跨表线索**：360/360 个导弹弹药的 `TAmmunition.FX_vitesse_de_depart` 数值 == 对应 handler 的 `MaxAcceleration`（例 #81222=65000、#89633=104000）；同时 360/360 `FX_tir_sans_physic=True`，`FX_frottement` 与 `FX_tir_tendu` 全未写。无引用关系。它可能提示出膛/起始速度或只是填表约定；见 §9 与 GM-T7。

### 4.3 转向上限：`AutoGyr` 与 `AutoGyrWhenUncontrollable`

**`AutoGyr`（受控）：14 档，11–80；每档 = 值×0.2 度/更新**

| raw（度/更新） | handlers | 弹数 |
|---:|---:|---:|
| 11（2.2°） | 3 | 12 |
| 13（2.6°） | 3 | 8 |
| 15（3°） | 3 | 12 |
| 17（3.4°） | 2 | 16 |
| 20（4°） | 6 | 24 |
| 21（4.2°） | 2 | 6 |
| 25（5°） | 2 | 6 |
| 28（5.6°） | 1 | 2 |
| 30（6°） | 25 | 141 |
| 40（8°） | 5 | 11 |
| 45（9°） | 2 | 3 |
| 50（10°） | 11 | 100 |
| 60（12°） | 6 | 17 |
| 80（16°） | 2 | 2 |

**`AutoGyrWhenUncontrollable`（失控）：6 档，1–30；同 值×0.2 度/更新**

| raw（度/更新） | handlers | 弹数 |
|---:|---:|---:|
| 1（0.2°） | 1 | 1 |
| 5（1°） | 1 | 8 |
| 10（2°） | 32 | 173 |
| 20（4°） | 1 | 1 |
| 25（5°） | 5 | 33 |
| 30（6°） | 33 | 144 |

- Toolkit `missiles.md:15,23`：`AutoGyr` = “Positive values cap a movement update at value * 0.2 degrees”，`AutoGyrWhenUncontrollable` = “Lost-control turn limit, with the same value * 0.2 degree cap per update”。**不是度/秒**；更新频率未写（若刚好 200 ms/次，30 才=30°/s，未验）。
- 用途（按单位名归纳，不是数据枚举）：近程 AAM/点防空 #103167 AutoGyr=50；AGM #106665=30；中程 SAM #102869=30；TOW #103237=17；重型 ATGM #103447=11；制导炸弹 #106862=15；最大 80 只在 #106192 SAN-5 与 #106207 Kashtan。

### 4.4 随机/失控参数：档位与配套

| 字段 | 档位（handlers / 弹数） | 备注 |
|---|---|---|
| `RangeChaos` | 600×31 / 150 弹；800×34 / 182 弹；1000×8 / 28 弹 | Toolkit：受控随机修正幅度；单位未写（按距离 raw 推测 600=8.1 m、800=10.8 m、1000=13.5 m） |
| `ChaosSpeed` | 5×2 / 9 弹；10×37 / 192 弹；15×30 / 145 弹；20×4 / 14 弹 | Toolkit：Random speed；5–20 不是主速度（÷52 仅 0.1–0.4 km/h）；单位/作用未知 |
| `RotationSpeedWhenUncontrollable` | 0.1×1 / 1 弹；5×1 / 8 弹；10×38 / 193 弹；15×29 / 144 弹；30×4 / 14 弹 | Toolkit：Rotation-phase increment；单位未知 |
| `AngleMaxForRandomMouvUncontrollable` | 0.1×1 / 1 弹；1×1 / 8 弹；2×1 / 1 弹；3.1×65 / 335 弹；6×4 / 14 弹；10×1 / 1 弹 | Toolkit：随机方向扰动幅度；3.1 像度，未证 |
| `TimeMin…` / `TimeMax…` | (0.5, 1.0)×69 / 346 弹；(0.25, 0.5)×4 / 14 弹 | 4 个 0.25/0.5 的 handler = 103228、106339、103491、103925（同时 AngleMax=6、部分 ChaosSpeed=20） |

- 1000 档 RangeChaos 的 8 个 handler：103679、103228、106339、103310、103491、103925、106481、106192（28 弹）。
- 旧 `archive/shelved/docs/FIELD_GLOSSARY.md` 把 RangeChaos 叫“混乱半径/米”、AngleMax 叫“度”、ChaosSpeed 叫“内部速度”；Toolkit 只给含义名不给单位。本档案把“米/度/秒”标为**推测**（量级 + 旧译名），不是实测结论。

### 4.5 常量与唯一性

- `ControllerName='MouvementHandlerController'` 73/73；`TempsDemiTour=0.10000000149011612` 73/73；`FxPropulsionOnToken='fx_propulsion_on'`、`FxPropulsionOffToken='fx_propulsion_off'`、`FxStartPropulsionToken='fx_fire'` 各 73/73。
- **73 个 handler 的 11 个数值字段 tuple 全部互不相同**（没有两个完全相同的 handler）；共享不等于同值——共享只说明多枚弹用同一个对象。
- `#108083` Rb05 是失控参数最低档：AGU=1、RSU=0.1、Angle=0.1、ChaosSpeed=5、计时 0.5/1.0；`#106862` LGB：AGU=5、RSU=5、Angle=1、ChaosSpeed=5、AutoGyr=15；`#103216` HOT_1_AMX10 Angle=10（全类唯一）；AutoGyr=80 只在 #106192、#106207。

## 5. 引用 / 被引用 / 共享

### 5.1 它引用谁（出引用）

**0 条 ObjectReference。** 15 个字段类型：11 个 Float32 + ControllerName(TableString) + 3 个 FX TableString。`Fx*Token` 是字符串名，不是对象引用；全库只有本类 73 个对象使用 `fx_propulsion_on` / `fx_propulsion_off`（`fx_fire` 另有 2 个 TFxHandler.Fx，见 §3）。

### 5.2 谁引用它（入边，全库递归扫描）

| 指针 | 数量 | 备注 |
|---|---:|---|
| `TUniteDescriptor.Modules['MouvementHandler']` → 本类 | **360** | **直挂 ObjectReference**；360 个不同 `Missile_*` 弹体，索引 7；无 selector/Selection/Default |
| `TModuleSelector.Default` → 本类 | **0** | 同 controller 的 559 个 selector = Airplane 279 + Land 211 + Heli 69；无一指本类 |
| 其它类/字段（TUniteAuSol、Company、…） | **0** | 全部 73 个 handler 都被使用；无孤儿、无未用 |
| 经 `TAmmunition.MissileDescriptor`（不是直接指向 handler） | 360 弹药→360 弹体 1:1 | 弹体是弹药 `MissileDescriptor` 的唯一目标；`ProjectileType=5` 360/360 |

### 5.3 共享（73 个 handler → 360 弹）

- 23 个 handler 只服务 1 枚弹（23 弹）；**50 个共享，覆盖 337 弹**。中位 2 弹/handler，均值 4.93，最大 44。
- 分布 `{1:23, 2:14, 3:8, 4:3, 5:4, 6:5, 7:2, 8:3, 10:3, 11:1, 13:1, 15:2, 16:1, 17:1, 24:1, 44:1}`。

| handler | 弹数 | 代表弹体（前 5） |
|---:|---:|---|
| `#103167` | 44 | `Missile_AAM1`、`Missile_AIM9B_Sidewinder`、`Missile_AIM9E_Sidewinder`、`Missile_AIM9F_Sidewinder` … |
| `#106665` | 24 | `Missile_9K121_Vikhr`、`Missile_AGM12`、`Missile_AGM65B_Maverick`、`Missile_AGM65C_Maverick` … |
| `#106795` | 17 | `Missile_AIM7E_Sparrow`、`Missile_AIM7F_Sparrow`、`Missile_AIM7M_Sparrow`、`Missile_Aspide_1A` … |
| `#103231` | 16 | `Missile_QW_2`、`Missile_SAM_GROM`、`Missile_SAM_GROMx2`、`Missile_SAM_Igla` … |
| `#102869` | 15 | `Missile_SAM_9M336M4_salvex3`、`Missile_SAM_9M336_salvex3`、`Missile_SAM_9M38M1_salvex4`、`Missile_SAM_9M38_salvex4` … |
| `#103237` | 15 | `Missile_BGM71C_ITOW_Bradley`、`Missile_BGM71C_ITOW_jaguar`、`Missile_BGM71D_TOW2_Bradley`、`Missile_BGM71D_TOW2_x4` … |
| `#103455` | 13 | `Missile_9M14_Malyutka_2M_helico`、`Missile_9M14_Malyutka_2M_x6`、`Missile_9M14_Malyutka_2T_x2`、`Missile_9M14_Malyutka_P` … |
| `#106173` | 11 | `Missile_AGM119_Penguin`、`Missile_AGM119_Penguin_SeaHawk`、`Missile_AM39_Exocet`、`Missile_AM39_Exocet_Puma` … |
| `#103218` | 10 | `Missile_DRUG`、`Missile_M47_Dragon`、`Missile_M47_Dragon_HE`、`Missile_M47_Dragon_II` … |
| `#103679` | 10 | `Missile_SAM_Blowpipe`、`Missile_SAM_Blowpipe_SAS`、`Missile_SAM_HN5A`、`Missile_SAM_SA7_Grail` … |
| `#106346` | 10 | `Missile_PL7`、`Missile_R550_Magic`、`Missile_R550_Magic_II`、`Missile_R60M_Helico` … |
| `#103447` | 8 | `Missile_9M117M_Arkan`、`Missile_9M117_Bastion`、`Missile_9M118_Sheksna`、`Missile_LAHAT` … |
| `#105497` | 8 | `Missile_AGM84_Harpoon`、`Missile_AS34_Kormoran_2`、`Missile_MM40_Exocet_block2`、`Missile_P120_Malakhit` … |
| `#106862` | 8 | `Missile_Bomb_GBU10_MK84_x1`、`Missile_Bomb_GBU12_MK82_x1`、`Missile_Bomb_GBU16_MK83_x2`、`Missile_Bomb_GCS1_M117` … |
| `#103228` | 7 | `Missile_9M14_Malyutka_BMP`、`Missile_9M14_Malyutka_BRDM2`、`Missile_HJ73_BMP`、`Missile_HJ73_BRDM1` … |

完整 73 行（15 字段值 + 全部弹名）在 JSON `all_instances`；360 个弹→handler/ammo/guidance 的索引在 `unit_index`。

### 5.4 同单位的 `GuidedMissile` 与弹药侧

| GuidedMissile 对象 | Guidance | 弹数 | 说明 / 代表 |
|---|---:|---:|---|
| `#102891` | 0 | 277 | 普通（缺省 0）；例：`Missile_9K111M_Faktoriya`、`Missile_9K111_Fagot`、`Missile_9K115_Metys`、`Missile_9K115_MetysM`、`Missile_9K121_Vikhr`、`Missile_9K121_Vikhr_Helico` |
| `#102868` | 1 | 68 | 雷达（1）；例：`Missile_AIM120A_AMRAAM`、`Missile_AIM54_Phoenix`、`Missile_AIM7E_Sparrow`、`Missile_AIM7F_Sparrow`、`Missile_AIM7M_Sparrow`、`Missile_Aspide_1A` |
| `#106253` | 2 | 15 | 反辐射（2）；例：`Missile_AGM122`、`Missile_AGM45_Shrike`、`Missile_AGM45_Shrike_salvex2`、`Missile_AGM78_Standard`、`Missile_AGM88_HARM`、`Missile_AGM88_HARM_salvex2` |

- `TModuleGuidedMissileDescriptor` 的 5 个字段：`ControllerName='GuidedMissileController'`、`Mouvement='MouvementHandler'`、`Apparence='ApparenceModel'`、`Position='Position'`、`Guidance`（仅 #102868=1、#106253=2 写；#102891 省略→0）。前三个是槽名字符串，**不是引用**。
- 弹药侧（TAmmunition，非本类）：360 个导弹弹药中 `Guidance` 未写 277 / 1=68 / 2=15，与弹体模块 360/360 一致；`IsFireAndForget` 未写 184 / True 176；`MissileTimeBetweenCorrections` 18 档 0.6–10.0 s（10.0×260、1.9×16、2.3×13、1.6×11、3.0×10、1.7×9、1.2×9、2.1×7、1.1×6、1.5×5、1.3×4，余 1–2；Toolkit 说调度与单位未确认）。改导引/射后不理/修正间隔在弹药和 GuidedMissile 模块，不在本 handler。
- 360 个导弹弹药的 `FX_vitesse_de_depart` 数值全等于对应 handler 的 `MaxAcceleration`（360/360；无引用）；`FX_tir_sans_physic=True` 360/360；`FX_frottement` / `FX_tir_tendu` 360/360 未写。

### 5.5 反舰 32 与 5 个 handler

- 32 个带 `Damage` 槽的反舰弹仅落在 5 个 handler：`#106173` 11、`#105497` 8、`#103541` 6、`#106189` 5、`#103420` 2。其余 328 弹无 Damage。
- 反舰资格不只看 handler：TUniteDescriptor 档案记录 32 弹同时有 Flags flag57/flag109、`Position.InGeoDb=True`、Damage；handler 自身不编码反舰/可拦截。32 个反舰与 50 个共享 handler 是两套统计（例如 #103420 只有 2 弹，却是反舰用）。

### 5.6 样本全链（发射方 → 弹药 → 弹体 → 本类）

- `Unit_2K12_Kub #18634` → `TWeaponManagerModuleDescriptor #34440` → turret `#47364` → `TMountedWeaponDescriptor #59047` → `TAmmunition #81222` → `TUniteDescriptor #94153 Missile_SAM_9M336_salvex3`（8 槽，Guidance=1 模块 #102868）→ `TMouvementHandler_GuidedMissileDescriptor #102869`。
- `#81222` 被 5 个 `TMountedWeaponDescriptor` 引用（2K12_Kub 五个国别版）；`#94153` 只被 `#81222` 一个弹药引用；`#102869` 被 15 个弹体共享（Hawk/HQ61/V600/9M38 等）。
- 反向：`TAmmunition.MissileDescriptor` → `TUniteDescriptor.Modules['MouvementHandler']`（索引 7，直接 ObjectReference）→ 本类。

## 6. 典型实例（样本全值）

### 6.1 样本 `#102869`（中远程 SAM 档；15 弹共用）15 字段全值

- 弹体：`Missile_SAM_9M336_salvex3 #94153`（同组 15 弹：9M336/9M38、Hawk、HQ61、V600、EOTS/HEOS 等）；弹药 `#81222`（Guidance=1）；`GuidedMissile #102868`。
- 本组 guidance 构成：normal 3 / radar 12；无 antiradar；无反舰。

| 字段 | 原值 | 换算 / 说明 |
|---|---|---|
| ControllerName | `MouvementHandlerController` | 常量 |
| Maxspeed | 780000.0 | 15000 km/h；世界 10500 m/s |
| TempsDemiTour | 0.10000000149011612 | 全类常量 0.1 |
| MaxAcceleration | 65000.0 | 1250 km/h/s；世界 875 m/s² |
| AutoGyr | 30.0 | 6°/次移动更新 |
| FxPropulsionOnToken | `fx_propulsion_on` | 常量 |
| FxPropulsionOffToken | `fx_propulsion_off` | 常量 |
| FxStartPropulsionToken | `fx_fire` | 常量 |
| AutoGyrWhenUncontrollable | 10.0 | 2°/次移动更新 |
| TimeMaxBetweenRandomMoveWhenUncontrollable | 1.0 | 计时器上限（像秒） |
| TimeMinBetweenRandomMoveWhenUncontrollable | 0.5 | 计时器下限 |
| RangeChaos | 600.0 | 若距离口径：8.08 m（未证） |
| AngleMaxForRandomMouvUncontrollable | 3.0999999046325684 | 推测度 |
| RotationSpeedWhenUncontrollable | 10.0 | 单位未知 |
| ChaosSpeed | 10.0 | 单位/语义未知；不是主速度 |

同组对应的弹药 `#81222`：`FX_vitesse_de_depart=65000`（= handler.MaxAcceleration）、`Guidance=1`、`MissileTimeBetweenCorrections=10.0`、`PorteeMaximaleTBA=182000`/`PorteeMaximaleHA=286000`、`ProjectileType=5`、`IsFireAndForget` 未写、`TirReflexe=True`。

### 6.2 18 个样本（简表；全 15 字段值在 JSON `sample_instances`）

| handler | 用途（据单位名） | 弹数 | MS raw→km/h | MA raw→km/h/s | AutoGyr | AGU/RSU/AM/CS | RC | TimeMin/Max | N/R/A |
|---:|---|---:|---|---|---:|---|---:|---|---|
| `#103167` | 近程 AAM / 点防空 | 44 | 468000→9000 | 104000→2000 | 50 | 10/10/3.1/10 | 800 | 0.5 / 1 | 43/1/0 |
| `#106665` | AGM / 反坦克 | 24 | 208000→4000 | 104000→2000 | 30 | 30/15/3.1/15 | 600 | 0.5 / 1 | 23/0/1 |
| `#106795` | 中远距雷达 AAM | 17 | 780000→15000 | 52000→1000 | 30 | 10/10/3.1/10 | 800 | 0.5 / 1 | 1/16/0 |
| `#103231` | MANPADS / 近程 SAM | 16 | 468000→9000 | 104000→2000 | 50 | 10/10/3.1/10 | 600 | 0.5 / 1 | 14/2/0 |
| `#102869` | 中远程 SAM | 15 | 780000→15000 | 65000→1250 | 30 | 10/10/3.1/10 | 600 | 0.5 / 1 | 3/12/0 |
| `#103237` | TOW / HOT 线导 | 15 | 46800→900 | 39000→750 | 17 | 25/15/3.1/15 | 800 | 0.5 / 1 | 15/0/0 |
| `#103455` | 短程 ATGM | 13 | 52000→1000 | 26000→500 | 30 | 30/15/3.1/15 | 800 | 0.5 / 1 | 13/0/0 |
| `#106173` | 反舰（一组） | 11 | 78000→1500 | 15600→300 | 30 | 30/15/3.1/15 | 600 | 0.5 / 1 | 8/3/0 |
| `#103218` | Dragon / MILAN | 10 | 39000→750 | 26000→500 | 20 | 25/15/3.1/15 | 800 | 0.5 / 1 | 10/0/0 |
| `#103679` | 早期 MANPADS | 10 | 260000→5000 | 52000→1000 | 50 | 10/10/3.1/10 | 1000 | 0.5 / 1 | 10/0/0 |
| `#106346` | 红外格斗弹 | 10 | 650000→12500 | 104000→2000 | 50 | 10/10/3.1/10 | 800 | 0.5 / 1 | 10/0/0 |
| `#103447` | 重型 ATGM | 8 | 72800→1400 | 52000→1000 | 11 | 30/15/3.1/15 | 600 | 0.5 / 1 | 8/0/0 |
| `#105497` | 反舰（二组） | 8 | 104000→2000 | 20800→400 | 30 | 30/15/3.1/15 | 600 | 0.5 / 1 | 4/4/0 |
| `#106862` | 制导炸弹 | 8 | 39000→750 | 52000→1000 | 15 | 5/5/1/5 | 600 | 0.5 / 1 | 8/0/0 |
| `#103228` | 第一代 ATGM | 7 | 20800→400 | 26000→500 | 30 | 30/30/6/20 | 1000 | 0.25 / 0.5 | 7/0/0 |
| `#106849` | 主动雷达 AAM | 7 | 1040000→20000 | 78000→1500 | 30 | 10/10/3.1/10 | 800 | 0.5 / 1 | 0/7/0 |
| `#106192` | SAN-5 SAM | 1 | 780000→15000 | 104000→2000 | 80 | 10/10/3.1/10 | 1000 | 0.5 / 1 | 1/0/0 |
| `#108083` | Rb05 | 1 | 182000→3500 | 78000→1500 | 15 | 1/0.1/0.1/5 | 600 | 0.5 / 1 | 1/0/0 |

> 列：`AGU/RSU/AM/CS` = AutoGyrWhenUncontrollable / RotationSpeedWhenUncontrollable / AngleMaxForRandomMouvUncontrollable / ChaosSpeed；`RC`=RangeChaos；`N/R/A`=normal/radar/antiradar 弹数。`#102869` 详见 §6.1 全 15 字段。18 个样本含全部 top 共享档与极端档；**完整 73 个 handler 的 15 字段值与全部 360 弹名在 JSON `all_instances`**，不要只看样本就以为覆盖全集。

## 7. 怎么用 / 改法清单

【先认清挂法】本类只出现在 TUniteDescriptor（360 个 Missile_*）的 Modules['MouvementHandler']，且是**直挂 ObjectReference**，没有 selector、没有 Selection/Default。`unit_model.import_unit` 会把该 link 标为 direct:true、key='MouvementHandler'，controller 取对象自己的 ControllerName 'MouvementHandlerController'。不要照抄陆/海/空的 selector 三跳，也不要往这个槽塞 TModuleSelector。

【找链】发射方：单位 → WeaponManager → turret → TMountedWeaponDescriptor → TAmmunition.MissileDescriptor → 弹体（TUniteDescriptor）；弹体 Modules['GuidedMissile'] → TModuleGuidedMissileDescriptor（只管 Guidance/外观/位置槽名）；弹体 Modules['MouvementHandler'] → 本类。弹药→弹体 360/360 为 1:1。示例：Unit_2K12_Kub #18634 → WeaponManager #34440 → turret #47364 → TMountedWeaponDescriptor #59047 → TAmmunition #81222 → Missile_SAM_9M336_salvex3 #94153 → handler #102869（15 弹共享；该组还含 Hawk/HQ61/V600/9M38 等）。

【选模板】按角色挑原版 handler（id：弹数；Maxspeed/MaxAcceleration/AutoGyr 主值）：
- 通用近程 AAM / 点防空：#103167（44 弹；468000/104000/50；AIM-9、R-73、PL-8、Stinger、Rapier 等）；#106346（10 弹；650000/104000/50；Magic/R-60/PL-7）。
- 中远距雷达弹：#106795（17 弹；780000/52000/30）；#106849（7 弹；1040000/78000/30；AMRAAM/R-77/Derby）；#107006（3 弹；780000/26000/20；Phoenix/R-33/R-37）。
- 中远程 SAM：#102869（15 弹；780000/65000/30）；#103231（16 弹；468000/104000/50）；#103163（5 弹；390000/78000/40）；#106186（5 弹；650000/104000/60）。
- 空对地 / 反坦克：#106665（24 弹；208000/104000/30；Maverick/Kh-29/Vikhr）；#103237（15 弹；46800/39000/17；TOW/HJ-8/HOT）；#103455（13 弹；52000/26000/30；Malyutka/早期 TOW/HOT）；#103447（8 弹；72800/52000/11；Arkan/LAHAT/Spike NLOS）。
- 反舰：#106173（11 弹；78000/15600/30）、#105497（8 弹；104000/20800/30）、#103541（6 弹；78000/20800/30）、#106189（5 弹；156000/26000/30）、#103420（2 弹；156000/20800/30）；这 5 个 handler 覆盖全部 32 个反舰弹。
- 制导炸弹：#106862（8 弹；39000/52000/15；失控参数低 5/5/1/5/CS5）。
- 反辐射：#106254（6 弹；780000/104000/30）、#106890（6 弹；780000/104000/60）、#106869（1 弹；780000/104000/20）、#106411（1 弹；156000/78000/30）。
完整 73 条与 360 弹映射见 JSON all_instances / unit_index。

【NDF 层改一个弹】① 先 clone handler（例 #102869→新对象；15 字段照抄）；② 改 clone 的数值；③ 只改目标弹体（如 #94153）的 Modules['MouvementHandler'] 指 clone。每个弹体被 1 个弹药引用（1:1），其余 14 个共享 #102869 的弹不受影响。不要原地改 handler（#103167 会波及 44 弹）。若要换弹体以外的东西（Guidance/外观/位置/Flags/Damage）→ clone 整个 TUniteDescriptor（新 DescriptorId）并改 TAmmunition.MissileDescriptor，保留 8/9 槽顺序（328 个 8 槽；32 个反舰第 9 槽 Damage）。

【扁平 project】目前 data/editor/project.json 只有 T-34；在 core/unit_model.py 里 `import_unit(model, 'Missile_SAM_9M336_salvex3')` 可导入整张模块图（本次在内存中验证，未存盘）：unit 的 direct link 为 controller='MouvementHandlerController'、key='MouvementHandler'，handler 模块 id 如 `tmouvementhandler_guidedmissiledescriptor_102869`；`mid=proj.clone_module(...)` → `proj.set_prop(mid,'Maxspeed',390000.0)` → `proj.link('Missile_SAM_9M336_salvex3','MouvementHandlerController',mid)`。原 handler 不动；project 里没有 TAmmunition/MissileDescriptor，改弹药链要回到 NDF 层。

【改后检查】handler.ControllerName 仍 'MouvementHandlerController'；弹体 Modules['MouvementHandler'] 指 clone；弹体仍是 TUniteDescriptor 且 8/9 槽齐全；TAmmunition.MissileDescriptor 仍 1:1 指它；若改 Guidance，TAmmunition.Guidance 与弹体 GuidedMissile.Guidance 同步。最后做 GM-T1/T2 实测。
【不要】不要给导弹找 TModuleSelector；不要改 GuidedMissile.Mouvement 字符串；不要把 ChaosSpeed 当主速度；不要用陆地类公式/字段（SpeedBonusOnRoad、VitesseCombat 等）套导弹；不要原地改共享的 handler 或共享弹体链。

## 8. 坑（精简清单）

1. 73 个 handler 覆盖 360 枚弹；50 个 handler 被 ≥2 弹共享（337 弹），#103167 44 弹、#106665 24、#106795 17、#103231 16、#102869/#103237 15。原地改会串弹：先 clone handler，再只改目标弹体的 Modules['MouvementHandler']。
2. 导弹槽是 TUniteDescriptor.Modules['MouvementHandler'] 的直挂 ObjectReference（索引 7，360/360），没有 TModuleSelector、Selection、Default。全库 559 个同 ControllerName 的 selector 没有 1 个指向本类；照抄陆/海/空的三跳会挂错。
3. 四个名字别混：controller 名 'MouvementHandlerController'、槽键 'MouvementHandler'、数据类 TMouvementHandler_GuidedMissileDescriptor、native 类 TMouvementHandler_GuidedMissile；扁平 project 的 link 用 controller，import_unit 的 direct link 另有 key='MouvementHandler'。
4. TModuleGuidedMissileDescriptor.Mouvement='MouvementHandler' 是 TableString 槽名，不是对象引用；改它不能换 handler。GuidedMissile 只负责 Guidance/外观/位置列名（3 个实例），别把制导字段串到本类。
5. Guidance 不在本类：GuidedMissile.Guidance 缺省=0 普通 / 1 雷达 / 2 反辐射（277/68/15）。同一 handler 可跨导引方式（radar+normal 9 个；#106665 跨 normal+antiradar；#103167 内 Rapier 为 1、其余 43 为 0）；不要按 handler 猜导引头，也不要为改制导改 handler。
6. 速度双口径：raw÷52 = 显示 km/h（Toolkit/TK3600）；raw÷(520/7)=raw×7/520 = rd_mod 世界 m/s（位置 520/7 单位/米；FPV.md:473 证明显示 km/h 与地图位移差 2.52 倍）。780000=15000 km/h=10500 m/s；两口径不能混算。
7. MaxAcceleration 是 raw÷52 km/h/s 或 raw÷74.2857 m/s²，不是 m/s² 直读；rd_mod 明言加速度随速度增加而衰减、且速度不瞬间到 Maxspeed。V/a 只是上界（0.75–30 s，中位 4.5 s），别当预测。
8. AutoGyr / AutoGyrWhenUncontrollable 是**每次移动更新**的转向上限=值×0.2 度，不是 °/s；30=6°/更新、50=10°/更新、80=16°/更新。更新频率未文档化（若 200 ms 一次才是 ×5 得 °/s，未证）。
9. AutoGyr 与 AutoGyrWhenUncontrollable 分开：增大前者不改变失控行为；原版多数失控上限(10/25/30)小于受控上限(30–80)。0/负值的“无上限”语义 Toolkit 没说。
10. TempsDemiTour 73/73=0.1（Float32 0.10000000149）；导弹上是否读取、是否仍按秒未证。别照搬陆上车“秒”的语义；别因它是常量就删掉（未设≠0）。
11. 随机项单位都没被官方文档化：RangeChaos 若按距离 raw÷74.2857=8.1/10.8/13.5 m；AngleMax… 像度（3.1 若弧度≈178°）；TimeMin/Max 像秒；RotationSpeed…、ChaosSpeed 无单位。旧词汇表“米/度/内部速度”仅为推测。
12. ChaosSpeed 5–20 与 Maxspeed 差 4–5 个数量级，不能当主/顶速（÷52 只有 0.1–0.4 km/h）。与 RangeChaos 成组小步改并量散布。
13. 反舰 32 弹全部带 Damage 槽，且仅落在 5 个 handler（106173/105497/103541/106189/103420）；handler 本身不编码“反舰/可拦截”。反舰资格还看 Flags/57、109、Position.InGeoDb、Damage（TUniteDescriptor 档案）。
14. 360 弹体 328 个 8 槽 + 32 个 9 槽（+Damage）；#106173 等 5 个 handler 的共享统计与反舰 32 是两套覆盖。切勿因为 handler 共享就把弹体/Flags/Position 也共享改掉。
15. FX 三 token 是 TableString 名，不是 ObjectReference；全库只有本类用 fx_propulsion_on/off。改 FX 名等于改外部 FX 查找键，可能只是没特效/回退；fx_fire 还在两个 TFxHandler.Fx 上（#59031/#59032，TFxLauncher #47341）。
16. 本类 15 个属性没有 DescriptorId / ClassNameForDebug / _ShortDatabaseName；不能用名字找，只能靠 id。clone 后新对象 id 由序列化分配；不要在它身上找 GUID。
17. T-34 不在链上（T-34 → selector #22640 → TMouvementHandlerLandVehicleDescriptor #36088）；360 个导弹单位是 TUniteDescriptor 不是 TUniteAuSolDescriptor，没有 VitesseCombat 可同步，也没有 Land 的 SpeedBonusOnRoad/VehicleSubType/CriticalEffectModule 字段。
18. 360/360 弹药 FX_vitesse_de_depart 数值 == 对应 handler.MaxAcceleration，且 FX_tir_sans_physic=True；两者没有引用关系。改 MaxAcceleration 是否要同步弹药 FX 初速未知（别把它当真实初速的证明）。

## 9. 未知 / open questions

1. AutoGyr / AutoGyrWhenUncontrollable 的“per movement update”频率：Toolkit 只说 value×0.2 度/更新，没给每秒更新次数。若按 0.2 s 仿真 tick 才是 30→30°/s；不能直接换算成 °/s 或转弯半径。需要 GM-T2 同时采样航向变化。
2. AutoGyr 的 turn 约束如何进入 3D 制导（是先限制目标方位变化，还是直接钳每步航向？俯仰/偏航是否分别受它限？）以及 TempsDemiTour 是否参与、是否只是遗留默认值？GM-T2/GM-T5。
3. TempsDemiTour 73/73=0.1 的精确语义/单位：是半转时间吗？导弹求解器是否读取？没有原版可对比档位（只能给 0.01/0.5/1/5 做实验）。
4. RangeChaos、ChaosSpeed、RotationSpeedWhenUncontrollable、AngleMaxForRandomMouvUncontrollable、TimeMin/MaxBetweenRandomMoveWhenUncontrollable 的官方单位：Toolkit 只有“amplitude / random speed / increment / timer endpoints”。本档案的 m/度/秒只是按量级与旧词汇表推测；需要 GM-T3/T4。
5. 进入 'uncontrollable' 的精确触发：是目标消失、被 ECM/干扰吊舱/诱饵/热焰弹骗走、SEAD 关雷达，还是导引头失去视线？什么状态算失控？不确定前，任何“失控参数”实验都可能根本没触发。
6. ChaosSpeed 的语义：5–20 与 Maxspeed（20800–1040000）相差 4–5 个数量级；是每次随机修正的速度增量（世界单位/秒？）、百分比、角速度还是别的系数？无法从字段名或数值判定。
7. 速度换算口径：Toolkit 明确 km/h=raw/52；rd_mod 以 raw/(520/7)=m/s 计算世界位移/拦截时间，并以 FPV 的 520/7 单位/米与“10400=200 km/h 但世界位移 140 m/s”作证。本类没有直接实测。AI 提前量、碰撞/拦截时间用哪套？GM-T1。
8. MaxAcceleration 的加速曲线：rd_mod 说原生随速度增加而减小，但曲线公式/初速未知。360/360 弹药 FX_vitesse_de_depart == MaxAcceleration 是最大线索：是否实际初速=MaxAcceleration（或 FX 初速也取它）？#106862(39000/52000)、#103228(20800/26000) 的 FX 值还大于 Maxspeed；如何 clamp？GM-T7。
9. Maxspeed 与 MaxAcceleration 的极端组合：#107006（780000/26000，常加速上界 30 s）与 #106862（39000/52000，0.75 s）；在有限射程/时间下是否能达到 Maxspeed？Maxspeed 是否只是上限或直接初始速度？GM-T1/T7。
10. FX token 的解析：fx_propulsion_on/off 在 NDF 中没有其他对象、EXE 中也没有该字面量（fx_fire 有 2 个 TFxHandler）；这些名字在哪个 FX/资源表解析？有哪些合法名称可以替换？空串/不存在名字会怎样？
11. 为何 73 个数值 tuple 全不相同但 50 个 handler 被多弹共享？共享是跨型号的“同一飞行档”，但各 handler 微调；没有字段标注角色。本档案的用途分组（AAM/SAM/ATGM/反舰/炸弹）是按单位名归纳，不是数据枚举，可能有误分组。
12. AutoGyr=0 或负值、未设字段的 fallback 完全未知：73/73 全填、原版无 0/负；Toolkit 仅说 positive values cap。删字段/置 0 的后果不要猜。
13. 轨迹/AI/命中率层面的影响完全未测：改 Maxspeed/AutoGyr 是否影响导弹命中率/被拦截概率/首发有效射程/多枚 salvo 的扩散？本类只显示“飞得怎样”的参数，不等于全部战斗结果。

## 10. 实验规格（全部 `not_run`；未启动游戏）

| id | 目的 / 做法（摘要） |
|---|---|
| **GM-T1-maxspeed-world-vs-display** | clone #102869；Maxspeed 390000/780000/1560000 三组，同距离测飞行时间 → 验证 raw/52（显示）还是 raw÷(520/7)（位移）以及 Maxspeed 是否驱动实际飞行。 |
| **GM-T2-autogyr-turn-cap** | clone #102869；AutoGyr 30→80/10/0；横穿目标或偏轴发射，量每 200 ms 航向变化 → 验证 0.2°/更新 cap 与更新频率。 |
| **GM-T3-uncontrollable-turn-and-rotation** | 失锁后比较 AGU 10→30、RSU 10→30、#108083 极低对照 → 验证失控 turn cap 与 rotation increment。 |
| **GM-T4-controlled-chaos-and-random-move** | RangeChaos 600→1200、ChaosSpeed 10→20、计时器/AngleMax 改档，N≥20 发落点散布/轨迹抖动 → 验证随机项。 |
| **GM-T5-tempsdemitour** | TempsDemiTour 0.1→1/5/0.01，对横穿目标 → 是否读取、是否秒。 |
| **GM-T6-fx-tokens** | FX token 改空串/复用 fx_fire → 观察发射、尾焰、熄火视觉；是否外部按名解析。 |
| **GM-T7-acceleration-curve-and-fx-departure** | 长射程弹按 200ms 采样速度；MaxAcceleration×0.5/×2 及弹药 FX_vitesse_de_depart 同步改 → 加速曲线/初速是否=FX/加速度是否随速度衰减。 |

全部 `status="not_run"`。每个实验的完整 `what` / 判据 `result` 在 JSON `tests`（7 条）；实验预算/复制链与预期判据都已写清，由 lead 的统一测试通道执行。

## 11. 来源（本轮查过）

- docs/modules/DEEP_PLAN.md §2（深度档案规格）
- data/reports/schema_reference.json → TMouvementHandler_GuidedMissileDescriptor（73 objects / 15 props / fill=1.0；初版中文义）
- docs/modules/04-move-sense.md L88–107 §TMouvementHandler_GuidedMissileDescriptor（旧浅层；本轮逐项重算）
- docs/modules/00-overview.md §1–§3（全局换算/共享/模块链；旧档仅参考）
- docs/UNIT_AUTHORING_GUIDE.md §3.2 L201–238（模块表/TModuleSelector/直挂）、§3.6 L341–354、§4.4（克隆流程）
- docs/NDF_DATA_GRAMMAR.md §4.2 L229–271（Modules MapList 两形态；import_unit 的 direct:true）、§4.4（UnitMovingType）
- docs/UNIT_SCHEMA.md L337（本类 73/15）；L461（TModuleGuidedMissileDescriptor 3/5）；L134–200（TAmmunition 62 字段）
- docs/NDF_WEAPONS.md L353–366（ProjectileType 5=制导导弹；MissileDescriptor；速度按 /52 估算；FX 非真实弹速）
- docs/modules/deep/TUniteDescriptor.md L31、L140、L203、L351–366、L396–460、L480–482（360 弹体、8/9 槽、1:1、改法）
- docs/modules/deep/TMouvementHandlerLandVehicleDescriptor.md / TMouvementHandlerHelicopterDescriptor.md / TMouvementHandlerAirplaneDescriptor.md（同类三类 selector 机制对照）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/missiles.md L8–38（逐字段说明；主要社区文档）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md L6–29；.../values-and-ownership.md L8–19（换算；unset≠0）
- archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md L12–26、L85–136、L219–231（360 弹、3 个 GuidedMissile 模块、Guidance 0/1/2、反舰 32、类边界）
- archive/research/rd_mod-src/missile.md L94、L573、L590（Maxspeed/加速度的世界单位口径）
- archive/research/rd_mod-src/fpv.md L60、L473（520/7 单位/米；km/h×52 与地图位移的 2.52 倍差）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md L101、L217（360 GuidedMissile / 导弹 MouvementHandler）
- archive/research/rd_mod-src/development/README.md L113（FX_vitesse_de_depart 为初速参数；提醒不要外推到所有导弹阶段）
- archive/shelved/reverse_engineering/re_rtti.txt L8800–8805、L8824–8825（native RTTI）
- D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe 只读字符串扫描 0x15c828c–0x15c83d0（未改）
- https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/missiles/（Toolkit 在线页）
- https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（社区速查；all speed are x52）
- https://github.com/ResidentMario/wargame （Wargame_Internal_Values_Manual；背景核对，未找到 AutoGyr 专项）
- https://github.com/ResidentMario/wargame-data（社区数据导出；背景核对）
- archive/shelved/docs/FIELD_GLOSSARY.md L204–252（旧中文名“混乱半径/度/内部速度”；本轮降级为推测）

- 另检索 `GuidedMissile` / `AutoGyr` / `ChaosSpeed` / `AngleMaxForRandomMouvUncontrollable` / `RangeChaos` / `TMouvementHandler_GuidedMissile`（本地 + web）：可靠逐字段说明只找到 Toolkit `missiles.md`；web 对 AutoGyr/ChaosSpeed 无其他专门资料。

## 12. 结构化 JSON 速查

`data/modules/deep/TMouvementHandler_GuidedMissileDescriptor.json` 顶层：

- 必填：`class` / `title_zh` / `status` / `confidence` / `confidence_note` / `summary` / `what_it_does` / `how_to_use` / `key_fields`(15) / `relations` / `pitfalls`(18) / `evidence`(23) / `sources`(24) / `tests`(7, 全 not_run) / `open_questions`(13) / `dossier_author` / `updated`。
- 扩展：`coverage` / `sharing` / `value_distributions` / `conversions_and_formulas` / `ammunition_linkage` / `sample_chain` / `native_clues` / `sample_instances`(18) / `all_instances`(73) / `unit_index`(360)。
- 复核入口（本次用 `%TEMP%` 脚本，未入库）：`core/ndf_explore.py props TMouvementHandler_GuidedMissileDescriptor`（15 属性）；`core/ndf_explore.py object Missile_SAM_9M336_salvex3 --depth 2`（8 槽）；`data/reports/schema_reference.json` 的 73/15 条目。

