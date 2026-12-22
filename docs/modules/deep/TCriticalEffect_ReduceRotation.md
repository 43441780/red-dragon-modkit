# TCriticalEffect_ReduceRotation · 致命伤·降低旋转（深度档案）

> 状态 **needs_test**（3 实例 / 3 个声明属性 / 全部取值 / 3 条入边 / 单位覆盖 / T-34 链已回库确定；**作用对象 = 车体转向**是静态反汇编的强推测，未实测；Roll 抽签、同区间是否全部生效、叠层、TimeOut 边界均未测）  
> 数据基准：`data/ndf/everything.ndfbin`（schema wargame-rd-131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）；全部计数为本轮回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TCriticalEffect_ReduceRotation.json](../../../data/modules/deep/TCriticalEffect_ReduceRotation.json) · 作者 deep-reducerotation · 2026-12-21

## 1. 一句话 & 在链上的位置

**限时转向倍率。** 它挂在车型级 `TCriticalEffectModuleDescriptor` 的 `EffectsOnSides` 列表里；侧面暴击按 `Roll {4:6}` 抽中它后，在 `TimeOut 60` 秒内把**车体转向速率**乘以 `Multiplier 0.5`（半速）。全库只有 **3 个实例**，全部同值、全部无 Token、全部在侧表索引 `[1]`，与同表 `[0]` 的 `ReduceSpeed` 同 Roll 同数值。**不是“全在 Chenilles”**：三份陆上 CE 各 1 条——

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 ├─ Modules["CriticModule"] → TModuleSelector #20888
 │     Default → TCriticalEffectModuleDescriptor #34437  CriticalEffectModule_Chenilles
 │       ├─ EffectsOnSides[0]  #47348 ReduceSpeed     {4:6}  60s  ×0.5  Track / transaxial hit
 │       ├─ EffectsOnSides[1]  #47349 ReduceRotation  {4:6}  60s  ×0.5  （无 Token）
 │       ├─ EffectsOnSides[2]  #47350 LoseFuel        {7:8}  60s  LossRatio 0.25
 │       ├─ EffectsOnSides[3]  #47351 ReduceSpeed     {9:9}  60s  [缺 Multiplier]
 │       ├─ EffectsOnSides[4]  #47352 RemoveAmmo      {10:10} 1.0
 │       └─ EffectsOnSides[5]  #47353 AddDamages      {10:10} 2.0
 └─ Modules["MouvementHandler"] → selector #22640 → #36088 → CriticalEffectModule → #34437（同对象）
```

- **3 个实例**：`#47312`（ToutTerrain `#34411`，436 单位）、`#47349`（Chenilles `#34437`，774 单位）、`#48037`（Roues `#35338`，49 单位）。合计覆盖 **1,259 / 2,204 单位（57.1%）**。
- **3 个声明属性**：`Roll`（Map）、`TimeOut`（Float32）、`Multiplier`（Float32）（prop id 742–744，按声明顺序）。**没有 `Token`**，没有概率/叠层/加速度/炮塔字段。
- **只在 `EffectsOnSides`**：Front / Rear / FromTerrain 都是 0；只在 3 份**陆上** CE（履带 + 轮式）。Infanterie 372、Airplane 279、Helico 262、三船 32 全为 0。
- **与 ReduceSpeed 共用 Roll**：三份 CE 的侧表 `{4:6}` 同时有 `ReduceSpeed`（[0]）和 `ReduceRotation`（[1]），数值都 0.5 / 60s。若同一次暴击的区间命中“全部生效”，这就是隐藏的“半速 + 半转向”套餐；若是随机择一/取首个则只有一条。**未实测**（RR-T5）。
- **旧浅层需更正**：`docs/modules/02-defense.md` 第 154 行的“3 个实例全在 Chenilles 表”有误（同节第 156 行又写“3 个不同履带 CE 各 1 条”）。正确为 ToutTerrain / Chenilles / Roues 各 1；且 ToutTerrain、Roues 是轮式 CE，不是履带。
- **名字里的 Rotation**：数据里同时有车体半转时间 `TMouvementHandlerLandVehicleDescriptor.TempsDemiTour` 与炮塔转速 `TTurretTwoAxisDescriptor.VitesseRotation`/`TPhysicalDamagesEffects.VehiculeChassisRotationSpeedModifier`/`VehiculeTurretRotationSpeedModifier`。**静态反汇编强烈指向车体转向**（见 §5），不是炮塔转速；实机 RR-T1 待做。

## 2. 声明属性（3/3，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---|---:|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 3/3 | 在 CE 侧表里被抽中的区间 | 3/3 全为 **`{4:6}`**；与 [0] 的 ReduceSpeed 同区间。改区间须留在 `Bounds {1:10}` 内；单独测 RR 先隔离 RS。见 §2.2 / §3 |
| **`TimeOut`** | `Float32` | 3/3 | 持续时间（秒） | 3/3 全为 **60.0**（raw `0x42700000`）；全库没有第二个值。想更久加大；0/负数/缺省未测（RR-T3） |
| **`Multiplier`** | `Float32` | 3/3 | 转速倍率（乘数） | 3/3 全为 **0.5**（raw `0x3f000000`）；全库没有 1.0 或其它值。写 0.5 不是 50；RE 的钳位/上下限未实测（RR-T6） |

> schema_reference 按字母序列出 `Multiplier, Roll, TimeOut`；类**声明顺序**（prop id）是 `Roll 742`、`TimeOut 743`、`Multiplier 744`。3 个对象都只写这 3 个属性，没有 `ClassNameForDebug`、没有 `Token`、没有其它已写属性。

### 2.1 `Multiplier`：0.5 就是“转速减半”

- 3/3 都填 **0.5**，是 Float32 精确值（raw bits `0x3f000000`），没有精度尾巴；全库**没有 1.0、0.25、缺省**样本。
- 语义是“乘以多少”（不是减量/百分数）：0.5 → 转速一半。RE 证据（§5）：槽 11 读当前倍率（缺省 1.0）→ `fmul [this+0x2c]`（本字段）→ 写回；所以若在已生效时再次 apply，会再乘一次（0.5→0.25，除非引擎先去重）。
- **若按车体转向读法**（§5）：新转向率 = `min(π, F·π/TempsDemiTour)`，F=`max(0.05, 聚合倍率)`。T-34：`TempsDemiTour 5.0` → 基础 180°/5s = **36°/s**；×0.5 → **18°/s**（半转 10s）；×0.05 → **1.8°/s**（半转约 100s）。
- 受影响 1,259 单位的 `TempsDemiTour` 是 2–7 s（`2.0×152, 3.0×494, 4.0×201, 5.0×291, 6.0×69, 7.0×52`）；0.5 倍时半转 4–14 s，全部有值。
- 没有“无效果”的 1.0 原版样本，也没有缺省 Multiplier 的对象（这点和 ReduceSpeed 不同）。

### 2.2 `Roll`：全是 `{4:6}`，而且与 ReduceSpeed 重叠

- 3/3 都是 `Map{4:6}`（Int32→Int32 单对，闭区间 4、5、6）。全库只有这一种本类区间。
- 三份 CE 的 `EffectsOnSides` 结构完全同构（各 6 条）：

| index | ToutTerrain #34411 | Chenilles #34437 | Roues #35338 | 类别 / Roll / 值 |
|---:|---:|---:|---:|---|
| 0 | #47311 | #47348 | #48036 | ReduceSpeed `{4:6}` 60s ×0.5，Token `Track / transaxial hit` |
| **1** | **#47312** | **#47349** | **#48037** | **ReduceRotation `{4:6}` 60s ×0.5，无 Token** |
| 2 | #47313 | #47350 | #48038 | LoseFuel `{7:8}` 60s LossRatio 0.25 |
| 3 | #47314 | #47351 | #48039 | ReduceSpeed `{9:9}` 60s（缺 Multiplier） |
| 4 | #47315 | #47352 | #48040 | RemoveAmmo `{10:10}` LossRatio 1.0 |
| 5 | #47316 | #47353 | #48041 | AddDamages `{10:10}` 2.0 |

- 侧 1–3 空、4–6 两条（RS + RR）、7–8 一条、9 一条、10 两条。三份 CE 的 Front 5 条、Rear 5 条也同构且不含 RR（Front 1–4 空、5 两条；Rear 1–2 空、10 两条）。三份 CE 的 `Bounds` 全是 `{1:10}`、`TerrainCriticalEffectTimer` 全是 5.0。
- `Roll` 的精确语义（是否均匀 d10、空洞/重叠怎么处理）未测；同 Roll 多条是否都生效对本类尤其关键（RR-T5 / RS-T8 / CM-T3）。

### 2.3 `TimeOut`：3/3 全 60 秒

- 3/3 全 `60.0`（raw `0x42700000`），全库没有别的时长；比 ReduceSpeed 的 15–120s 分布窄。
- 被抽中后 60 秒内转向乘 Multiplier，到期恢复（推测）。无刷新/叠层字段。
- 槽 12 的“恢复”是直接把倍率容器键 2 **置 1.0**（不是除以 Multiplier）；如果同时有第二个 RR（同 key）还在生效，先到期的那条会把另一个的倍率也清掉。原版每 CE 只有 1 条，不触发这个问题（RR-T4 想叠两条时要注意）。

### 2.4 没有 `Token`：不要给它加

- 类只声明 3 个属性，**不包含 `Token`**；3/3 都不写 Token。US 字典 11,992 条里也没有“rotation reduced/turret traverse”之类的提示文案（有 `Track / transaxial hit` 等 ReduceSpeed 的）。
- 官方 Damage 页、WGRD Values Manual、韩文 wiki（转抄 WGRD Critical Hits）都没有这个状态条目 → 它是一次**无提示的隐藏副作用**。最可能的设计：与同 Roll 的 ReduceSpeed 同时中，玩家看到 `Track / transaxial hit`、车速半，**转向也被悄悄半**。
- 不给它硬加 Token：不在类声明里，编辑器 `check` 会报未声明属性；也没有引擎读它的证据。

## 3. 3 个实例全表 & 分布（全量回库）

| id | CE | `_ShortDatabaseName` | 方向 / 索引 | Roll | TimeOut | Multiplier | Token | 单位数 |
|---:|---:|---|---|---|---:|---:|---|---:|
| **47312** | 34411 | CriticalEffectModule_ToutTerrain | EffectsOnSides[1] | {4:6} | 60.0 | 0.5 | （无） | 436 |
| **47349** | 34437 | CriticalEffectModule_Chenilles | EffectsOnSides[1] | {4:6} | 60.0 | 0.5 | （无） | 774 |
| **48037** | 35338 | CriticalEffectModule_Roues | EffectsOnSides[1] | {4:6} | 60.0 | 0.5 | （无） | 49 |

- **1 个参数签名**（3 条完全同值）：没有跨实例差异可讲；差异只在所在 CE（与 id）。
- **入边 3 条**：`#34411→#47312`、`#34437→#47349`、`#35338→#48037`，全在 `EffectsOnSides[1]`。每个对象恰 1 条，**无未用、无跨 CE 共享、无其它类/属性入边、无出边**。
- **CE 覆盖**：`#34437` 774、`#34411` 436、`#35338` 49 → **1,259 / 2,204 = 57.1%**。其余 6 份：Infanterie `#34537` 372、Airplane `#45192` 279、Helico `#43694` 262、BoatSmall `#43401` 12、BoatMedium `#43388` 10、BoatHeavy `#43434` 10（合计 945），带 RR 的 CE 不含它们。
- **车型**：`#34437` = 履带 516 + 两栖履带 258；`#34411` = 轮式轻 293 + 两栖轮 143；`#35338` = 轮式重 49。**轨道/轮式都有**（这就是为什么“只在履带 CE”的说法不对）。
- **受影响单位的炮塔结构**：1,129 个单位有至少 1 个 `TTurretTwoAxisDescriptor`（1,120 个只有双轴），128 个完全无 `TurretDescriptorList`，2 个仅有 `TTurretUnitDescriptor`；含 `TTurretUnitDescriptor` 的 11 个（9 个同时还含双轴）。炮塔实例 1,606 个双轴 + 12 个 TTurretUnitDescriptor。→ **“有炮塔”不是生效前提**（RR-T9 用无炮塔单位再验证）。

## 4. T-34-85M：是哪一条

**链**：`Unit_T34_85M #19914 → Modules["CriticModule"] → TModuleSelector #20888（ControllerName='CriticalEffectController'，Selection=[#34410]）→ Default → CE #34437 CriticalEffectModule_Chenilles`（774 单位共享；同 selector 774）。同单位 `Modules["MouvementHandler"] → TModuleSelector #22640 → TMouvementHandlerLandVehicleDescriptor #36088（83 单位共享）→ CriticalEffectModule = #34437`。全库 2,204/2,204 单位这两条入边指向同一 CE（0 mismatch）。

- **T-34 的 RR = `#47349`**：`#34437.EffectsOnSides[1]`，Roll `{4:6}`，`TimeOut 60.0`，`Multiplier 0.5`，无 Token。
- 它的前面 `[0]` 就是 **`#47348` ReduceSpeed**（`{4:6}`、60s、0.5、Token `Track / transaxial hit`）→ T-34 侧 4–6 是“一样的区间、一样的值、两条不同类的效果”。
- **T-34 的两种“转速”参数**（都在数据里）：
  - 车体：`#36088.TempsDemiTour = 5.0` 秒（半转时间；越大越慢）。若按 RE 公式：基础 180°/5s = 36°/s；RR 0.5 → 18°/s（半转 10s）；0.05 → 1.8°/s（约 100s）。
  - 炮塔：`WeaponManager selector #28612 → #41579` 的 `TurretDescriptorList = [#53659, #53660]`，都是 `TTurretTwoAxisDescriptor`：
    - `#53659` `Tag='tourelle1'`，`VitesseRotation = 0.5235987901687622 rad/s` = **30°/s**
    - `#53660` `Tag='tourelle2'`，`VitesseRotation = 2.6179938316345215 rad/s` = **150°/s**
  - 如果 RR 走炮塔，预期是 30→15 与 150→75（若全部炮塔）；如果走车体，两炮塔不变、车体 36→18。**这正是 RR-T1 要分辨的。**
- `data/editor/project.json` 里 T-34 的 RR 也在：`tcriticaleffect_reducerotation_47349`（3 个 props：Roll `{$map:[[4,6]]}`、TimeOut 60.0、Multiplier 0.5），CE `tcriticaleffectmoduledescriptor_34437.EffectsOnSides[1]` 的 `$ref` 指向它。

## 5. 到底减哪种“转速”？——数据线索 + 静态反汇编

旧档案与社区都没有答案（§7）。本章把数据里可能被“Rotation”指代的量摆在一起，然后给出本 session 对 `WarGame3.exe`（Build 131544）的只读静态分析结果。

### 5.1 数据里同时存在两套“转速”

| 候选 | 字段 | 宿主类 | 规模 / 值 | 是否本效果的写入对象 |
|---|---|---|---|---|
| 车体转向（半转时间） | `TempsDemiTour`（秒；越大越慢） | `TMouvementHandlerLandVehicleDescriptor`（211 个；`TMouvementHandlerHelicopterDescriptor` 69 个也有） | 211/211；0.1–20s，T-34=5.0，受影响 1,259 单位 2–7s | **RE 指向它**（的 π/TempsDemiTour 转向率） |
| 炮塔转速 | `VitesseRotation`（弧度/秒） | `TTurretTwoAxisDescriptor`（1,874 个；全部被 1,265 个 WeaponManager 各引用 1 次） | 0.5236–6.2832 rad/s；常见 150°×696、30°×424、80°×262…；T-34 两个炮塔 30°/150°/s | RE 的写入路径里没有出现 |
| 掉血档“车体转向 / 炮塔转速”修正 | `VehiculeChassisRotationSpeedModifier` / `VehiculeTurretRotationSpeedModifier` | `TPhysicalDamagesEffects`（3 个共用） | 各 3/3，1.0 / 0.9 / 0.8 | 另一套系统（与 RR 怎么叠未测） |
| 待机扫视的炮塔转速倍率 | `TurretRotationSpeedMultiplier` | `TUnitIdleManagerDCADescriptor`（1 个，0.5）、`TUnitIdleManagerWatchForwardDescriptor`（3 个，0.25） | 4 个 | 同名但只是 idle 行为，不是这一类 |

**仅从 NDF 能说的**：`TempsDemiTour` 是“半转时间（秒）”（WGRD Mod Toolkit 的 movement-sensors.md 写 `Turning-time input`；`docs/modules/deep/TMouvementHandlerLandVehicleDescriptor.md §4.4` 也如此解），`VitesseRotation` 是“炮塔水平旋转速度（弧度/秒）”（mounts-loadouts.md 写 `Angular rate, displayed in degrees/s`）。类名 `ReduceRotation` 不含“Turret/Chassis”，单看名字不能定对象。旧浅层说“更像车体转向”，只是猜。

### 5.2 静态反汇编证据（只读，未运行）

对象：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（Build 131544），用 capstone/pefile 在 `%TEMP%` 脚本里静态分析；RTTI 列表见 `archive/shelved/reverse_engineering/re_rtti.txt:8460`。**这不是实机测试**，但代码路径非常具体：

1. **类 vtable**：RTTI 名 `0x01EE62D4`（TD `0x01EE62CC`）→ COL `0x01BC0AC4` → vtable **`0x019C1020`**（17 槽）。槽 11 = `0x00C5F760`、槽 12 = `0x00C5A2B0`、槽 13 = `0x00C582D0`（比较 this+0x2c 的大小）、槽 10 = `0x00C517D0`。
2. **槽 11（apply）**：先 `call 0xB04460 → 0xA77B70` 得到 **`TMouvementHandlerLandVehicle`** 实例 `esi`（与后续它调 `[eax+0x90]` 回调的 vtable 槽 36 = `0xB1BEF0` 对上）；然后 `push 2; call 0xB1A1D0` 读 **handler+0x14c 的倍率容器**（键 2，缺省 1.0），`fmul dword ptr [edi+0x2c]`（**本类 Multiplier 字段**），再 `push 2; call 0xB1F640` 写回同容器同键。
3. **槽 12（restore）**：`push 0x3f800000 (1.0); push 2; call 0xB1F640` → 同键直接 set 1.0。
4. **对照组 ReduceSpeed**：其槽 11 `0x00C5F7A0` 用的是**另一个**容器 **handler+0x138**（`0xB1A1C0 → 0xB19FA0`，键 2；写 `0xB1F4F0`）；槽 12 `0x00C5A2E0` 复位 `0xB1F4F0`。→ 引擎里“速度倍率”和“第二套（Rotation）倍率”是两个独立容器。
5. **第二套容器是什么**：`TMouvementHandlerLandVehicle` vtable `0x19ADF18`；它在 `+0x138`（内嵌容器 0x138，数据 `+0x140`、计数 `+0x144`）和 `+0x14c`（数据 `+0x154`、计数 `+0x158`）各有一个 12 字节条目容器（key / flag / float），修改后回调 `[vtable+0x90]/[+0x94]`（`0xB1BEF0`）。重算函数 **`0xB1DD90`** 直接读 `[ecx+0x15c]`（第二套容器的缓存聚合值 F；`0xB1DE7A`），做 `maxss 0.05`（`0x197A740` = 0.05）→ `mulss π`（`0x194B4DC` = π）→ `divss [ebx+0x24]` → `minss π` → 写 **`[ecx+0x1e4]`**。即 **`[0x1e4] = min(π, max(0.05, F) · π / [0x24])`**。
6. **`[ebx+0x24]` 就是 `TempsDemiTour`**：属性注册代码 `0xB1DB25` 是 `push 0x24; push 0; push "TempsDemiTour"; call …`；同段还注册 `0x20=SpeedBonusOnRoad`、`0x28=MaxAcceleration`、`0x2c=MaxDeceleration`、`0x30=Maxspeed`。因此 F=1 时 T-34 得 π/5 = 0.6283 rad/s = **36°/s**（正好是 180° 半转/5 s）；F=0.5 → 18°/s（半转 10s）；F=0.05 → 1.8°/s（半转 100s）。
7. **它确实被用于“车体掉头/转向”**：`0xB1C606` 处在 `UnitMovingType` 7/8 分支里计算 `π / [esi+0x1e4] / 0.2`（180° 所需时间的意义），用于路径/掉头时间；重算里 `[0x1d0]` 是速度侧、`[0x1dc]/[0x1e0]` 与加/减速对应、`[0x1e4]` 是旋转率。
8. **没有找到它碰炮塔转速**：`TTurretTwoAxis` 的 vtable（`0x19CD834`）方法、`TTurretTwoAxisDescriptor`（`0x19CD8A4`）里没有读 `handler+0x15c` 的指令；对全 `.text` 的 `0x15c` 非栈内存引用逐条筛浮点读取，只见上述 `0xB1DE7A` 一处。`VitesseRotation` 不在这条代码路径上。

### 5.3 结论与置信边界

- **强推测（静态 RE）**：`TCriticalEffect_ReduceRotation` 减的是**车体转向速率**（由 `TempsDemiTour` 推得的 π/`TempsDemiTour`），不是炮塔转速。0.5 就是车体转向角速度减半（T-34：36→18°/s，半转 5→10s）。
- 仍**不是“确定”**：没有实机测量；RE 中的对象布局/聚合方式 F 的语义（是否就是乘积）、`+0x14c` 容器是否只服务车体转向、是否还叠加别的键（key 0/9 也会写这个容器）都还没有运行时验证。RR-T1 必须同时量车体掉头时间与两个炮塔的转向时间。
- 本档案据此把 `confidence` 写为“推测”（结构事实是确定的），把 `status` 写为 `needs_test`。

## 6. 引用关系与共享

- **出边 0**：3 个属性都不是 ObjectReference；没有指向别的对象的字段。
- **入边 3 条**：递归扫全库 ObjectReference，命中 3 个 id 的边正好 3 条；每个对象恰 1 条；全部来自 `TCriticalEffectModuleDescriptor.EffectsOnSides[1]`（三份 CE 各 1）。无其它类/属性入边。
- **对象级无共享、表级共享重**：3 个 RR 对象各自只服务所在 CE（一个 436 单位、一个 774、一个 49）。三份 CE 的单位共享数是 774 / 436 / 49；`#34437` 和 selector `#20888` 都服务 774 单位，MH `#36088`/`#22640` 各 83 单位。
- **三份 CE 的其它部分**：Front 5 条、Rear 5 条、Terrain 3 条（仅陆上三 CE）；三份 CE 的侧/前/后列表同构，Terrain 数值各不相同但不含 RR。全库带 RR 的 CE 覆盖 **1,259/2,204** 单位。
- **对应位不是“唯一”**：每份 CE 侧 4–6 有两条（RS+RR），其它 Roll 也有重叠（10–10 两条）；不要为了“消除重复”删掉 RR。
- **相关字段规模**：`TTurretTwoAxisDescriptor` 1,874 个，全部写 `VitesseRotation`，全部被 1,265 个 WeaponManager（挂在 1,265 个有双轴炮塔的单位上）各引用 1 次（全库 3,519 条 turret-list 引用，含其它炮塔类）；VitesseRotation 取值 °/s：150×696、30×424、80×262、60×136、40×118、360×90、50×73、120×64、100×10、90×1。

## 7. 社区资料对照：查过什么、有没有

**结论：没有一篇社区/官方资料提到 `ReduceRotation` 或“暴击导致转速/转向变慢”的状态。** 具体查过：

| 来源 | 查到的内容 | 与 RR 的关系 |
|---|---|---|
| Eugen 官方 Damage 页（<https://www.wargame-rd.com/en/rd-gameplay-damage.html>） | Stabilizer hit、Jammed/Faulty optics、Gearbox hit、Track/Transaxial stuck、Detracked、Engine stall、Muddy/Arduous ground 等非穷举清单 | **无** rotation/turn-rate 条目 |
| 읽기전용위키（나무위키 미러）「워게임 시리즈」§4.6 상태이상（<https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88>，据 WGRD Critical Hits 文档转抄） | 陆/直升机/固定翼/舰船的完整状态表：光学 120s、稳定器 120s、Gearbox 120s→1/4、Track/Transaxial 60s→1/2、Lost track 60s 不能动、Mud 30s×1/2、Track in mud 15s×1/2、Detracked 60s；船 10%/90%/半速 等 | 逐项对上 ReduceSpeed，但**没有 RR / 转向减速**这一条（它转抄的 Google Doc 本次打不开） |
| Wargame: Red Dragon Values Manual（ResidentMario/wargame，24 页 PDF，本次 pypdf 抽取） | §6.6 Critical Hits 只讲基础 1% 概率 + 额外伤害；§7 Turrets 提到 unit's and turret's turn rate 重要 | 无 RR 字段/状态 |
| WGRD Mod Toolkit `parameters/movement-sensors.md`、`mounts-loadouts.md`、`units.md` | TempsDemiTour = Turning-time input；VitesseRotation = Angular rate（degrees/s）；units.md 本快照无 Critical Effects 段 | 只能证明两个候选字段的含义，无 RR |
| rd_mod `development/docs/DATA_MODEL.md:93` | `CriticModule → TCriticalEffectModuleDescriptor`（2,204） | 无 RR 说明 |
| 游戏本地化 US 字典（`core/schema_audit.load_dic_index` → 11,992 条） | `Track / transaxial hit`、`Lost track / transaxial broke`、`Transaxial hit`、`Turret crew …` 等 | **没有** “rotation/转向变慢”提示文本；RR 无 Token 对得上 |
| RTTI `re_rtti.txt:8460` | `.?AVTCriticalEffect_ReduceRotation@IA@Eugen@@` 真实存在 | 运行时子类，仅此 |

- 搜索关键词：`TCriticalEffect_ReduceRotation`、`WGRD ReduceRotation`、`wargame critical hit turret rotation`、`wargame "transaxial" turret rotation`、`wargame red dragon hull traverse critical`、`战争游戏 红龙 暴击 炮塔转速/转向`、`워게임 상태이상 회전` 等；没有该类专页/源码语义说明。数值只能以 NDF 与静态 RE 为准。

## 8. 怎么用 / 怎么改

### 8.1 选模板

| 需求 | 模板实例 | 说明 |
|---|---|---|
| 履带/T-34（默认半转向 60s） | **`#47349`**（Chenilles #34437 侧[1]，{4:6}，0.5，60s） | T-34 用法；与 #47348 ReduceSpeed 重叠 |
| ToutTerrain（轮式轻+两栖轮） | **`#47312`**（#34411 侧[1]） | 与 #47311 ReduceSpeed 重叠 |
| Roues（轮式重） | **`#48037`**（#35338 侧[1]） | 与 #48036 ReduceSpeed 重叠 |
| 更强/更短 | clone 上述任一，改 `Multiplier` / `TimeOut`（例 0.5→0.05、60→30） | 先隔离 RS 再测 |
| 让其它方向/车型也有 | clone CE，在对应 Effects* 里加/换引用 | 陆地以外是否生效未测 |
| 想调“车体半转基础值” | 改 `TMouvementHandlerLandVehicleDescriptor.TempsDemiTour`（5.0→10.0 更慢） | 这是基础输入，与本效果独立；参考 LV-T4 |

### 8.2 NDF 级：只改 T-34 一台（推荐流程）

1. **clone CE** `#34437` → CE′（保留 `ControllerName='CriticalEffectController'`、`_ShortDatabaseName`、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0`、4 个列表顺序）。
2. **clone RR** `#47349` → RR′，改 `Multiplier` / `TimeOut` / `Roll`；把 CE′.EffectsOnSides[1] 的旧引用换成 RR′。
3. **clone selector** `#20888` → S′，`S′.Default = CE′`，把 `Unit_T34_85M.Modules["CriticModule"]` 的 selector 换 S′。
4. **另一条入边也接 CE′**：clone `TMouvementHandlerLandVehicleDescriptor #36088` → MH′，`MH′.CriticalEffectModule = CE′`；clone 它的 selector `#22640`，把 unit 的 `MouvementHandler` 换到新 selector。全库原版 2,204/2,204 两条入边同 CE；别只改一边。
5. `python core/unit_editor.py check`。（细节同 [TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) §6/§8。）

### 8.3 在 `project.json` / `/unit` 页改（当前仓库）

`data/editor/project.json`（meta.schema=`wargame-rd-131544`，1 单位 / 206 模块）已包含 `tcriticaleffect_reducerotation_47349`，CE `tcriticaleffectmoduledescriptor_34437.EffectsOnSides[1]` 的 `$ref` 指向它。命令示例：

```powershell
python core\unit_editor.py clone-module tcriticaleffect_reducerotation_47349 --id g_rr
python core\unit_editor.py set g_rr Multiplier 0.05
python core\unit_editor.py set g_rr TimeOut 30

python core\unit_editor.py clone-module tcriticaleffectmoduledescriptor_34437 --id g_ce
# 用 /unit 的 CE 模块页「接引用 / 移除引用」把 EffectsOnSides[1] 的旧 #47349 换成 g_rr；
# 或 set g_ce EffectsOnSides 'json:[{"$ref":"tcriticaleffect_reducespeed_47348"},{"$ref":"g_rr"}, ...]'（保留其它条目）
python core\unit_editor.py clone-module tmouvementhandlerlandvehicledescriptor_36088 --id g_mh
python core\unit_editor.py set g_mh CriticalEffectModule '@g_ce'
# 再把 Unit_T34_85M 的 CriticalEffectController → g_ce、MouvementHandlerController → g_mh
python core\unit_editor.py check    # 原项目 0 errors / 2 warnings（GhostManager / Cadavre 缺 Default）
```

- `/unit` 页：`Unit_T34_85M` → CE `#34437` 模块页 → 点 `EffectsOnSides[1]` 的 `#47349` 进入 ReduceRotation 对象页 →「克隆此模块」→ 改属性 → 回 CE 页替换引用。右侧 KB 就是本档案。
- project 只是编辑草稿，**未导出回 NDF**；要进游戏仍需导出器/社区工具。2 条 warnings 是原版既有现象。

### 8.4 常见需求速查

| 想要 | 改什么 | 提示 |
|---|---|---|
| 半转向 60s 更狠（旧 D19） | `#47349.Multiplier 0.5→0.05`（`TimeOut 60` 不动） | 预期车体 36→1.8°/s（半转 100s）；先隔离 RS #47348 |
| 转得只慢一点 | 显式 `Multiplier 0.9` | 原版没有 0.9 的 RR 样本，但类支持 |
| 时间更长/更短 | `TimeOut 60→120/30/10` | 0/负数未测；全库原版只有 60 |
| 更容易被侧击抽中 | `Roll {4:6}→{1:10}`（并处理同表其它条目） | 与 RS 共用 4–6；要单测就清表 |
| 让其它方向也减速转向 | 复制对象，加入克隆 CE 的 Front/Rear/Terrain 列表 | 原版 RR 只在 Sides |
| 让别的 CE（直升机等）也有 | clone RR 加进那个 CE 的列表 | 全库原版只在 3 份陆上 CE；未验证跨 CE |
| 掉头基础速度本身更快/更慢 | `MH.TempsDemiTour`（5.0→2.5/10.0） | 不是 RR；影响所有转向，参考 LV-T4 |
| 给 RR 加提示文案 | 不能：类不声明 Token | 要文案只能换有 Token 的类/另加机制（不建议） |

## 9. 坑（必须记住）

1. **不是“全在 Chenilles”**：3 条分属 ToutTerrain #34411（#47312）、Chenilles #34437（#47349）、Roues #35338（#48037）的 `EffectsOnSides[1]`，各 1。三份 CE 也不都是履带：ToutTerrain = 轮式轻+两栖轮，Roues = 轮式重，Chenilles = 履带+两栖履带。
2. **和 ReduceSpeed 共用 `{4:6}` 且同值 0.5/60s**：一次侧击 4–6 可能同时中 RS 与 RR → 速度与车体转向一起减半。要单独测 RR 必须把 CE′ 的侧表清到只剩 RR′（或删 [0] 的 RS）并设 `{1:10}`；要单独测 RS 也要移走 RR（RS-T8）。
3. **它是“车体转向”而不是“炮塔转速”（强 RE 证据，待实测）**：别拿炮塔转速做验收指标；用 T-34 做 D19 要同时量车体 180° 掉头时间与 #53659/#53660 两个炮塔的转身时间。只看到“游戏里转身变慢”不能区分，必须分项。
4. **无 Token / 无 UI**：类不声明 Token，3/3 没有；US 字典里没有对应文案。它靠同 Roll 的 RS 提示“隐身”。别硬加 Token、别以“屏幕没提示”当成没生效。
5. **共享**：对象各 1 条入边、不共享，但 CE 服务 774/436/49 个单位。原地改 #47349 会波及 774 单位；必须 clone CE + RR。T-34 的 CE selector #20888 与 MH #36088/#22640 也共享（774/83 单位）。
6. **两条入边一起改**：原版 2,204/2,204 单位 CriticModule→selector→Default 与 MH.CriticalEffectModule 同 CE；只改 selector 不接 MH 会留下旧表。
7. **只有 EffectsOnSides**：Front/Rear/Terrain 为 0，别把 RR 当成“受击就会减速转向”；也别把 ReduceRotation 与全局的 TPhysicalDamagesEffects 修正搞混。
8. **不要猜缺省**：全库 3/3 都有 3 个属性、都是 0.5/60/{4:6}；没有缺 Multiplier 或 1.0 的原版样本。“删属性=无效果/永久/报错”均未测（RR-T8）。
9. **RE 的钳位**：车体转向重算把聚合倍率 F 钳到 ≥0.05，转向率 ≤π rad/s（180°/s）；写 0.01 可能只是 0.05 的效果，写 >1 也不能超过 180°/s。未实测（RR-T6）。
10. **RE 的叠加/复位**：apply 是“读当前倍率 × Multiplier → 写回”，到期是“直接 set 1.0”。重复同一条可能把 0.5 乘成 0.25（若引擎不去重）；同 CE 放两条 RR 时先到期的会把另一条的倍率也清掉。原版每 CE 只 1 条，别自己加第二条还期望叠加。
11. **它影响的是转向率，不是 T-34 的 TempsDemiTour 字段本身**：后者仍是 5.0；别把 5.0 改成 10.0 冒充 RR。
12. **别与炮塔链的两个 `TurretRotationSpeedMultiplier` 混**：TUnitIdleManager 的 4 个对象是待机扫视/回位倍率（0.5/0.25），不是暴击；TTurretTwoAxisDescriptor.VitesseRotation 跟 RR 的 RE 路径无关。
13. **T-34 有两个转速差异很大的炮塔**（30°/s、150°/s）：如果 Turret 真被减半，两个值都会变；如果只看到其中一个变要查是不是别的机制。
14. **在 project 里只有 T-34 的一个 RR**（`tcriticaleffect_reducerotation_47349`）与 CE #34437：其它 CE 的 RR（#47312/#48037）不在项目里，要测它们得先 import；clone-module 后再 set，改完 check。
15. **Float32 精确值**：0.5 = 0x3f000000、60.0 = 0x42700000；不像 0.1/0.9 有 0.10000000149 尾巴。

## 10. 实验规格（全部 **not_run**；由 lead 的统一测试通道执行）

| id | 要回答的问题 | 怎么测（简） | 预期 / 判定 |
|---|---|---|---|
| **RR-T1**（=D19） | 减车体转向还是炮塔转速？ | clone T-34 CE+#47349，Multiplier 0.5→0.05、60s；CE′ 侧表只留 RR′、Roll {1:10}；两入边接 CE′；侧击暴击后量①车体 180° 掉头用时 ②#53659/#53660 两炮塔转 90° 用时 | RE：车体 36→1.8°/s（半转 ~100s），炮塔仍 30/150°/s；若车体不变、炮塔 30→1.5、150→7.5 → 炮塔；两者都变 → 记录 |
| **RR-T2** | 原版 0.5 / 60s 的基本效果 | 隔离 RR′ 不改值（Roll {1:10}），切后量车体半转是否 5→10s；~60s 后是否恢复；静止/暂停是否计时 | 半转 10s→恢复；若走炮塔则 30→15/150→75，60s |
| **RR-T3** | TimeOut 边界/计时 | 隔离 RR′，TimeOut 设 10 / 0 / −1 / 删 / 3600；触发后看即刻恢复/永久/10s 恢复 | 10s→约 10s 恢复；0/负/缺省未知，不能当“立即恢复” |
| **RR-T4** | 重复触发叠乘还是刷新；到期复位 | 隔离 RR′，Multiplier 0.9（或 0.5），20s 内再暴击；另 CE′ 放两 RR（0.5+0.5，一 30s 一 60s）看先后到期 | RE：再乘→0.81（或 0.25），到期直接 1.0；若仍 0.9 并重置 60s → 刷新/去重 |
| **RR-T5** | 同 Roll 的 RS+RR 是否都生效 | CE′ 侧表只留 clone RS + clone RR，均 {1:10}、0.5/60s；一次侧击后同测速度与车体转向；对照只留 RS / 只留 RR | 都生效 → 半速+半转向；只中一种 → 择一/按顺序；对照确认互不误伤 |
| **RR-T6** | Multiplier 0、钳位、>1 | 隔离 RR′，Multiplier = 0 / 0.01 / 0.05 / 0.5 / 1.0 / 2.0 / 10.0；量车体转向 | RE：0.01≈0.05（1.8°/s）；2.0→72°/s；10→被 π 截到 180°/s（半转 1s）；0.5→18°/s、0.05→1.8°/s |
| **RR-T7** | 与掉血档转向修正复合 | 把 T-34 打到 ≥50%/≥75%（chassis 0.9/0.8）后触发隔离 RR 0.5/60s，量半转；对照同血线不触发 | 乘算 → 0.8×0.5=0.4 倍，半转 12.5s；若只取最严/覆盖则不同 |
| **RR-T8** | 删 Multiplier / TimeOut | 隔离 RR′ 做三臂：删 Multiplier、删 TimeOut、都删；Roll {1:10}；侧击后量转向/是否恢复/是否报错 | 未知：可能 1.0=无效果 / 0 / 永久 / 加载失败；本类无缺省样本 |
| **RR-T9** | 无炮塔单位是否也生效 | 选 CE #34411 里无 TurretDescriptorList 的单位（如 Unit_Alvis_Stalwart #18726 / Unit_Amfibiebil_101 #18729），clone CE + #47312→RR′（0.05/60s，Roll {1:10}），侧击后量车体掉头 | RE：无炮塔也慢 → 车体；若无效果 → 反证 RE 或需炮塔 |
| **RR-T10** | Roll 抽样频率 / 跨 CE | ①隔离 RR′ 0.5/60s，Roll {1:10} 与 {4:6} 各侧击 ≥30 次暴击看触发率；②把 clone RR′ 加进 Helico CE #43694 侧表（Roll {1:10}），看直升机会不会慢 | ①约 100% vs 30% 验证闭区间；②未验证：直升机也有 TempsDemiTour（2–5s），有效则类可跨 movement handler |

## 11. 未决问题（open_questions 摘要）

1. **运行时到底减哪种转速**？静态 RE 指向车体转向（TempsDemiTour 的 π/t × Multiplier），不碰 VitesseRotation；没有实测 → RR-T1。
2. **同 Roll {4:6} 的 RS 与 RR 是否都生效**？还是随机择一/取首个？→ RR-T5（同 RS-T8/CM-T3）。
3. **重复触发**：刷新 TimeOut、再乘一次（0.5→0.25）、还是第二次无效？同 CE 两条 RR 到期会不会互相清 1.0？→ RR-T4。
4. **TimeOut 边界/计时**：0 / 负数 / 缺省；静止/暂停是否计时；到期瞬时还是渐变；缺 TimeOut 是否永久？→ RR-T3。
5. **Multiplier 合法范围与钳位**：RE 的 F≥0.05、转向率≤π rad/s 是否在运行时成立？0/负数/缺省如何处理？→ RR-T6/RR-T8。
6. **与其它转向修正的复合**：TPhysicalDamagesEffects 的 0.9/0.8、TSuppressDamagesEffects、地形/待机等怎么乘或覆盖？→ RR-T7。
7. **缺属性**：删 Multiplier / 删 TimeOut / 都删的行为（本类无原版缺省样本）→ RR-T8。
8. **RE 的“转向率”字段是否就是玩家可见的掉头速度**：TempsDemiTour 是否正好 180° 原地掉头时间、随速度/倒车/移动中如何变（LV-T4 仍未测）。
9. **为什么没有 Token/任何 UI 反馈**？是否纯隐藏、靠 RS 的文案？还是另有图标/状态显示？
10. **跨 CE/其它 movement handler 是否有效**？Helico 也有 TempsDemiTour（2–5s）；全库 RR 只在 3 份陆上 CE。→ RR-T10。
11. **T-34 两个不同转速的炮塔**（30/150°/s）与车体半转 5s：如果实测只有部分变慢，要分项记录（是否只影响车体、只某一个炮塔、还是全部乘）。
12. **静态 RE 的置信边界**：只做了静态（非运行）检查，没验证聚合函数 `0xB1F0A0` 是否就是“所有条目相乘”、容器里 key 0/9 等其它来源怎么互乘，也没验证运行时的对象布局；“F=乘积”“F≥0.05 钳位”仍是待实测推断。
13. **设计意图**：3 条数值完全相同、且和 ReduceSpeed 同 Roll 同值——是不是“同命中附带转向减速”的刻意套餐？没有设计文档，只能推测。

## 12. 证据 & 来源

### 12.1 回库重算（本轮）

- 全库：`data/ndf/everything.ndfbin`，schema `wargame-rd-131544`，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`。
- 类 id **131**，3 个对象 `#47312 / #47349 / #48037`；声明属性 id **742 Roll、743 TimeOut、744 Multiplier**（3 个，按声明顺序）。3/3 全填：`Roll=Map{4:6}`、`TimeOut=60.0`（raw `0x42700000`）、`Multiplier=0.5`（raw `0x3f000000`）；均无 `ClassNameForDebug`、无 Token（类不声明）、无 ObjectReference 出边。与 `data/reports/schema_reference.json` 的 3 objects / 3 props 完全一致。
- 入边：递归扫全库 ObjectReference，命中 3 个 id 的边 **3 条**：`#34411.EffectsOnSides[1]→#47312`、`#34437.EffectsOnSides[1]→#47349`、`#35338.EffectsOnSides[1]→#48037`。每个对象 1 条、无未用、无跨 CE、无其它入边。
- 三份 CE 的侧表同构（6 条）：RS {4:6}/60s/0.5 → **RR {4:6}/60s/0.5** → LoseFuel {7:8}/60s/0.25 → RS {9:9}/60s 缺省 → RemoveAmmo {10:10}/1.0 → AddDamages {10:10}/2.0。Front(5)/Rear(5) 同构且无 RR；`Bounds` 全 {1:10}、`TerrainCriticalEffectTimer` 全 5.0。
- 单位覆盖：`CriticModule→selector→Default` 与 `MH.CriticalEffectModule` 两路分别统计、0 mismatch：`#34437` 774、`#34411` 436、`#35338` 49（**1,259/2,204 = 57.1%**）；其它 `#34537` 372、`#45192` 279、`#43694` 262、`#43401` 12、`#43388` 10、`#43434` 10。三 CE 的 MT：34437=5:516,8:258；34411=3:293,7:143；35338=2:49。
- 受影响单位：`TempsDemiTour` 全有（2.0×152、3.0×494、4.0×201、5.0×291、6.0×69、7.0×52）；有双轴炮塔的单位 1,129（其中只有双轴的 1,120），无炮塔 128，仅 TTurretUnitDescriptor 2；炮塔实例 1,606 双轴 + 12 TTurretUnitDescriptor。
- 全库 `TTurretTwoAxisDescriptor` 1,874 个（全写 VitesseRotation，全被 1,265 个 WeaponManager 各引用 1 次；全库 turret-list 引用 3,519 条）；VitesseRotation °/s：150×696、30×424、80×262、60×136、40×118、360×90、50×73、120×64、100×10、90×1（0.5236–6.2832 rad/s）。受影响单位里用的 1,606 个双轴炮塔只 30–150°/s。
- T-34 `#19914`：CriticModule selector `#20888` → CE `#34437` → `EffectsOnSides[1] = #47349`；MH selector `#22640` → `#36088` → CE `#34437`。`#36088.TempsDemiTour=5.0`；炮塔 `#53659` 30°/s、`#53660` 150°/s（`WeaponManager #41579`，selector #28612）。
- `data/editor/project.json`：`tcriticaleffect_reducerotation_47349` 存在（Roll `$map [[4,6]]`、TimeOut 60.0、Multiplier 0.5），CE `#34437.EffectsOnSides[1]` 引用它（[0] → `tcriticaleffect_reducespeed_47348`）。
- `TPhysicalDamagesEffects`（3 个，152 个 Common 共用）同时有 `VehiculeChassisRotationSpeedModifier` 与 `VehiculeTurretRotationSpeedModifier`（3/3，1.0/0.9/0.8）→ 引擎分开命名车体与炮塔转向修正。`TMouvementHandlerLandVehicleDescriptor` 有 TempsDemiTour 211/211，无炮塔转速字段。

### 12.2 静态反汇编（WarGame3.exe，Build 131544；只读、未运行）

- RTTI `0x01EE62D4`（TD `0x01EE62CC`，COL `0x01BC0AC4`）→ vtable `0x019C1020`（17 槽）。槽 10 `0xC517D0`、槽 11 **`0xC5F760`**、槽 12 **`0xC5A2B0`**、槽 13 `0xC582D0`（比较 `[this+0x2c]`）。
- 槽 11：`call 0xB04460 → 0xA77B70` 得 `TMouvementHandlerLandVehicle`（后续 `[vtable+0x90]` = `0xB1BEF0` 对上）；`push 2; call 0xB1A1D0` 读 **handler+0x14c** 容器键 2（缺省 1.0）；`fmul [edi+0x2c]`；`fstp`；`push 2; call 0xB1F640` 写回。槽 12：`push 1.0; push 2; call 0xB1F640`。
- 对照 ReduceSpeed：槽 11 `0xC5F7A0` 用 **handler+0x138** 容器（`0xB1A1C0 → 0xB19FA0`，键 2；写 `0xB1F4F0`）；槽 12 `0xC5A2E0` 复位 `0xB1F4F0`。
- `TMouvementHandlerLandVehicle` vtable `0x19ADF18`；容器 `+0x138`（数据 +0x140、计数 +0x144）与 `+0x14c`（数据 +0x154、计数 +0x158），12 字节条目；修改后回调 `[vtable+0x90]/[+0x94]=0xB1BEF0`。
- 重算 `0xB1DD90`：`0xB1DE7A movss xmm1,[ecx+0x15c]`（第二次容器缓存聚合 F）→ `maxss` 0.05（`0x197A740`）→ `0xB1DF0A mulss π` → `0xB1DF21 divss [ebx+0x24]` → `0xB1DF4C minss π` → `0xB1DF57 movss [ecx+0x1e4]`。即 `[0x1e4]=min(π, max(0.05,F)·π/[0x24])`。
- `0xB1DB25`：`push 0x24; push 0; push 0x19AE09C "TempsDemiTour"` 注册属性 → `[0x24]=TempsDemiTour`；同段 `0x20=SpeedBonusOnRoad`、`0x28=MaxAcceleration`、`0x2c=MaxDeceleration`、`0x30=Maxspeed`。T-34 F=1 → π/5=36°/s（半转 5s）；F=0.5 → 18°/s（半转 10s）。
- `0xB1C606`（MT 7/8 分支）：`π/[esi+0x1e4]/0.2` 的掉头时间计算；`.text` 中 `0x15c` 的浮点读取只见 `0xB1DE7A`；TTurretTwoAxis vtable `0x19CD834` 无该偏移读取。
- RTTI 表：`archive/shelved/reverse_engineering/re_rtti.txt:8453–8460`（TCriticalEffect 基类、ReduceSpeed、…、ReduceRotation）；xref 索引 `re_xrefs.pkl`。

### 12.3 来源清单

- [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案字段标准）
- [docs/modules/02-defense.md](../02-defense.md) §TCriticalEffect_ReduceRotation（L152–158）、§TCriticalEffectModuleDescriptor（L104–110）、口径（L273）、D19（L254）——旧浅层；本轮更正“全在 Chenilles”
- [docs/modules/deep/TCriticalEffectModuleDescriptor.md](TCriticalEffectModuleDescriptor.md) / [.json](../../../data/modules/deep/TCriticalEffectModuleDescriptor.json)（CE 8 属性、133 条效果、T-34 四向全表、两条入边）
- [docs/modules/deep/TCriticalEffect_ReduceSpeed.md](TCriticalEffect_ReduceSpeed.md) / [.json](../../../data/modules/deep/TCriticalEffect_ReduceSpeed.json)（同族：Roll {4:6} 重叠、隔离测试 RS-T8、共享与 clone）
- [docs/modules/deep/TMouvementHandlerLandVehicleDescriptor.md](TMouvementHandlerLandVehicleDescriptor.md) §4.4（TempsDemiTour 秒、半转/转向时间；T-34 5.0；LV-T4）
- [docs/modules/deep/TPhysicalDamagesEffects.md](TPhysicalDamagesEffects.md)（Chassis 与 Turret 两个 RotationSpeedModifier 分开命名）
- [docs/modules/00-overview.md](../00-overview.md) §3（共享是常态、#34437 774 单位、#36088 83 单位、只改克隆）
- [docs/UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.2/§3.5/§3.6/§4（CriticModule、T-34 CE、unit_editor 命令）
- [docs/NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §4.2（Modules→TModuleSelector→模块对象）；UnitMovingType 枚举（2 轮式重 / 3 轮式轻 / 5 履带 / 7 两栖轮 / 8 两栖履带）
- [docs/UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L453（`TCriticalEffect_ReduceRotation | 3 | 3 | Multiplier, Roll, TimeOut`）
- [docs/UNIT_EDITOR.md](../../UNIT_EDITOR.md) §2（clone-module / set / link / check；`@ref`、`json:` 值语法）
- [archive/research/WGRD-Mod-Toolkit-src/…/parameters/movement-sensors.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md)（TempsDemiTour = Turning-time input）、[mounts-loadouts.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md)（VitesseRotation = angular rate）、units.md（本快照无 Critical Effects 段）
- [archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md)（CriticModule → CE，2,204）
- Eugen 官方 Damage 页：<https://www.wargame-rd.com/en/rd-gameplay-damage.html>（无 rotation 条目）
- 읽기전용위키（나무위키 미러）「워게임 시리즈」§4.6：<https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88>（完整状态表，无 RR/转向减速）
- Wargame: Red Dragon Values Manual：<https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf>（§6.6 Critical Hits、§7 Turrets；无 RR）
- `archive/shelved/reverse_engineering/re_rtti.txt:8453–8460`；`re_xrefs.pkl`；`WarGame3.exe`（Build 131544）静态分析（本 session，%TEMP% 只读 capstone/pefile 脚本）
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py`（本轮全库重算）；`data/editor/project.json`；`core/game_data.py` + `core/schema_audit.py`（US 字典 11,992 条）
- 搜索关键词（未找到该类专页）：`TCriticalEffect_ReduceRotation`、`WGRD ReduceRotation`、`wargame critical hit turret rotation`、`wargame "transaxial" turret rotation`、`wargame red dragon hull traverse critical`、`战争游戏 红龙 暴击 炮塔转速/转向`、`워게임 상태이상 회전`；WGRD Critical Hits Google Docs 本次打不开（readonly wiki 转抄里没有本类）。
