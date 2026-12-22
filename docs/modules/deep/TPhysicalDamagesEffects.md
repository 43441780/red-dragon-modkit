# TPhysicalDamagesEffects 深度档案

> 类：`TPhysicalDamagesEffects`（掉血效果表 / 掉血档位减益）  
> 实例：**3**（全库仅一套，152 个 Common 共用） · 覆盖：**2,259 个宿主**（2,204 个 AuSol + 23 个 FOB + 32 个反舰弹）  
> 状态：**needs_test** · 置信度：**确定**（结构、取值、入边已实读；边界/叠加/射速归类待实机）  
> 作者：deep-physicaleffects · 更新：2026-12-21  
> 机读档案：[TPhysicalDamagesEffects.json](../../../data/modules/deep/TPhysicalDamagesEffects.json)

> **两处纠偏（相对旧浅层档案）**
> 1. “152 个 Common 共用 3 个对象”正确；但“150 个 Common 在用、2 个未用”只是 2,204 个 `TUniteAuSolDescriptor` 的口径——把 55 个 `TUniteDescriptor` 宿主（23 个 `Building_FOB_*` + 32 个反舰导弹）算进来后，**152/152 个 Common 全部在用**（2,259 个宿主）。
> 2. 旧文“掉 50% → 0.9、掉 75% → 0.8”按“**已损失 HP 比例 ≥ 阈值、取最高档、只取一个**”的读法；恰好边界是否含等号、75% 时是 0.8 还是 0.9×0.8=0.72，都**没有实机验证**（§6）。

---

## 1. 一句话 & T-34 链

**它是什么：** `TModernWarfareCommonDamageDescriptor.PhysicalDamagesEffects`（List<ObjectRef>）按位置指向的纯数值叶子对象——5 个 Float32、零个对象引用、没有控制器。Common 的同下标 `PaliersPhysicalDamages` 给出阈值；三者合在一起就是“按已损失 HP 比例选一档车辆减益”的表。

**T-34（Unit_T34_85M #19914）实读链：**

```text
Unit_T34_85M #19914
 └ Modules["Damage"] → TModuleSelector #21116（ControllerName "DamageController"）
     └ Default → TModernWarfareDamageModuleDescriptor #34656
         ├ MaxDamages 10.0   MaxHPForHUD 10
         └ CommonDamageDescriptor → TModernWarfareCommonDamageDescriptor #47511
             ├ PaliersPhysicalDamages  [0.0, 0.5, 0.75]          （下标 0 / 1 / 2）
             └ PhysicalDamagesEffects  [ #59021, #59022, #59023 ]（与阈值同下标）
                 ├ [0] #59021  全 1.0
                 ├ [1] #59022  VehiculeSpeedModifier 0.899999976…
                 │             VehiculeChassisRotationSpeedModifier 0.899999976…
                 │             VehiculeTurretRotationSpeedModifier 0.899999976…
                 │             VehiculeFiringRateMultiplier 1.0 / CanonFiringRateMultiplier 1.0
                 └ [2] #59023  同上三个移动/转向字段 = 0.800000012…
                               VehiculeFiringRateMultiplier 1.0 / CanonFiringRateMultiplier 1.0
```

- `#47511` 被 **2 个 Damage 模块 / 33 台 AuSol 单位**引用：`#34656`（28 台，T-34 家族与 AMX-13/AMX-10、Rooikat 等）和 `#34677`（5 台：AMX13_VTT、AMX_10_P、AMX_PRI_NL、BMP1D、BTR90_URSS）；两者 `MaxDamages` 都是 10.0。附录 A 列 33 个名字。
- **它不是单位直接引用的模块**：路径在 `Damage` 模块 → `CommonDamageDescriptor` → Common → `PhysicalDamagesEffects[i]` 三层之下；在 `unit.Modules` 里直接搜不到它。

### 1.1 唯一一套 3 个对象（全部 5 字段原值）

| 对象 | 对应下标 / 已损失 HP 阈值 | VehiculeSpeedModifier | VehiculeChassisRotationSpeedModifier | VehiculeTurretRotationSpeedModifier | VehiculeFiringRateMultiplier | CanonFiringRateMultiplier |
|---:|---|---:|---:|---:|---:|---:|
| **#59021** | 0 / 0.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| **#59022** | 1 / 0.5 | 0.8999999761581421 | 0.8999999761581421 | 0.8999999761581421 | 1.0 | 1.0 |
| **#59023** | 2 / 0.75 | 0.800000011920929 | 0.800000011920929 | 0.800000011920929 | 1.0 | 1.0 |

- 3 个对象都有 5 个字段（3/3 填充、全部 Float32），没有 `ClassNameForDebug`/`_ShortDatabaseName`，只能按 id 或 class 找。
- 0.9 / 0.8 在 NDF 里是 Float32 的 `0.8999999761581421` / `0.800000011920929`（`schema_reference.json` 的 samples 这是这么记的）——写 0.9/0.8 即可，不是数据错误。
- **全库只有这一套**：152 个 Common 的 `PaliersPhysicalDamages` 全部是 `[0.0, 0.5, 0.75]`、`PhysicalDamagesEffects` 全部恰为 `[59021, 59022, 59023]`（152/152，无其它长度/顺序/取值）。

### 1.2 T-34 的实际换档点（按“已损失 HP 比例 ≥ 阈值取最高档”的假定）

| T-34 已损失 HP（MaxDamages=10） | 已损失比例 | 下标 → 效果对象 | 速度 / 车体转向 / 炮塔转向 | 两个射速字段 |
|---|---|---|---:|---:|
| 0 ≤ d < 5.0 | 0 – <0.5 | 0 → #59021 | ×1.0 | ×1.0 |
| 5.0 ≤ d < 7.5 | 0.5 – <0.75 | 1 → #59022 | ×0.9（慢 10%） | ×1.0 |
| 7.5 ≤ d < 10.0 | ≥0.75 | 2 → #59023 | ×0.8（慢 20%） | ×1.0 |
| d ≥ 10.0 | 100% | 击毁 | — | — |

> 边界是 **推测**（恰好 5.0 / 7.5 点伤害是否进下一档未实测；见 D7b）。若“逐档叠乘”，第三档会变成 0.9×0.8=0.72 而非 0.8——Toolkit 的 `select` 措辞倾向不叠加，但未证实。

---

## 2. 它做什么（引擎/数据层）

1. **零对象引用的数值叶子。** 5 个属性全是 Float32（`schema_reference`：3 objects / 5 props / 全部 used=3, total=3, fill=1.0）。出边 0；它不是模块，没有 ControllerName / Default / Selection。
2. **由 Common 按“位置”引用。** `TModernWarfareCommonDamageDescriptor.PhysicalDamagesEffects` 是 `List<ObjectRef>`，长度固定 3（152/152）；`PaliersPhysicalDamages` 是等长的 `List<Float32>`（152/152 = `[0.0, 0.5, 0.75]`）。**下标一一对应**：i=0 → #59021、i=1 → #59022、i=2 → #59023。
3. **按已损失 HP 比例选档。** WGRD Mod Toolkit `units.md`：`Damage bands (PaliersPhysicalDamages, PhysicalDamagesEffects) | Select penalties from the fraction of health lost`。Wargame Internal Values Manual：`PaliersPhysicalDamages Always the list [0, 0.5, 0.75]. Controls the percentage of the physical health total at which physical damage effects kick in.`（措辞较含混，但方向由取值自证：下标 0 是全 1.0、下标 2 是 0.8 最大减益；若按“剩余 HP 比例”则满血反而 0.8、快死反而 1.0，矛盾。）→ 读作 `已损失 HP / MaxDamages`。
4. **原版效果 = 只减机动。** 1、2 档把三个“Vehicule*”字段乘 0.9 / 0.8：`VehiculeSpeedModifier`、`VehiculeChassisRotationSpeedModifier`、`VehiculeTurretRotationSpeedModifier`。**两个射速字段三档恒 1.0**，所以原版掉血**不降射速**。
5. **射速字段是“有入口、无原版样例”的改装位。** Toolkit：`Firing-rate multipliers (InfFiringRateMultiplier, CanonFiringRateMultiplier, VehiculeFiringRateMultiplier) select the relevant weapon category's firing factor.` 公式 `firingDelay = baseDelay / (suppressionFiringFactor * damageFiringFactor)`。同名字段在 `TSuppressDamagesEffects` 里确实有非 1.0 原值（Canon 0.66/0.5、Vehicule 0.83/0.625/0.33、Inf 0.83/0.625/0.33，数值互不相同），说明是按武器类别选一列、不是别名——但具体哪些武器归 Canon / Vehicule 没有文档（见 §6 D8）。
6. **全库共享。** 3 个对象各被 152 个 Common 引用（各 152 条、共 456 条直接入边）；经 209 个 Damage 模块覆盖 2,259 个宿主。没有“某国/某车专用”的第二套。

### 2.1 “paliers + effects” 关系的关键证据

- `units.md` 明确把两者配对：`Damage bands (PaliersPhysicalDamages, PhysicalDamagesEffects)` → `Select penalties from the fraction of health lost`。
- `units.md` 的射速一段给了 `damageFiringFactor` 的含义：按武器类别选出的那个倍率；与 `suppressionFiringFactor` 相乘后作 `baseDelay` 的除数。**这是唯一一条给公式的社区文档**，它没有枚举类别、没有写阈值边界。
- 数据本身：152 个 Common 无一例外等长 3、升序 `[0.0, 0.5, 0.75]`、效果列表固定同一顺序；其它 Common 字段（压制 4 档）的对应关系同形，旧浅层/Data Model 也按“下标取用”描述。
- `PaliersPhysicalDamages` 是全库 152/152 的常量，**没有任何反例**——不能从数据证明引擎对边界/叠加/长度的容错；相关实验已列 §6。

### 2.2 它不是什么 / 容易混的类

- 不是 `TSuppressDamagesEffects`：压制有 4 档 `[0,.25,.5,.75]` → `#59016–#59019`（150 个 AuSol Common 共用；另有未用/旧的 `#81090–#81093`），含 `InfAndCanonSpeedModifier`、`InfFiringRateMultiplier`、散布/命中惩罚等；**本类没有 Inf* 字段**，也没有精度/散布字段。
- 不是 `TGameplayTerrain.SpeedModifier*`（地形速度）、不是 `TUnitIdleManager*​.TurretRotationSpeedMultiplier`（待机扫视/炮塔回位）、不是 `TCriticalEffect_ReduceRotation`（暴击限时减速）。
- 不是 `TModernWarfareCommonDamageDescriptor` 的字段本身：本文类是它 `PhysicalDamagesEffects[i]` 指向的对象，改 Common 的列表和改本类要成对做。
- 名称是法语拼写 **Vehicule**，不是 `Vehicle`；写 `VehicleSpeedModifier` 等未声明字段会违反严格 schema（`docs/NDF_DATA_GRAMMAR.md` §1.3：全库 602,046 次属性使用、越界 0 次）。

---

## 3. 全部 5 个声明属性

| 属性 | 类型 | 填充 | #59021 | #59022 | #59023 | 一句话 |
|---|---|---:|---:|---:|---:|---|
| `VehiculeSpeedModifier` | Float32 | 3/3 | 1.0 | 0.899999976… | 0.800000012… | 车辆移动速度乘数 |
| `VehiculeChassisRotationSpeedModifier` | Float32 | 3/3 | 1.0 | 0.899999976… | 0.800000012… | 车体（底盘）转向速度乘数 |
| `VehiculeTurretRotationSpeedModifier` | Float32 | 3/3 | 1.0 | 0.899999976… | 0.800000012… | 炮塔水平旋转速度乘数 |
| `VehiculeFiringRateMultiplier` | Float32 | 3/3 | 1.0 | 1.0 | 1.0 | 车辆类武器射速倍率（原版未启用） |
| `CanonFiringRateMultiplier` | Float32 | 3/3 | 1.0 | 1.0 | 1.0 | 火炮（Canon）类武器射速倍率（原版未启用） |

### 3.1 `VehiculeSpeedModifier` —— 车辆速度倍率（原版 1.0 / 0.9 / 0.8）

- **含义**：与基础速度相乘。1.0 = 不变，0.9 = ×0.9（−10%），0.8 = ×0.8（−20%）。不是 +/−(10%) 的百分比字段，也不是“减少到 10%”。法语 `Vehicule` 不是拼写错误。
- **典型值**：`#59021=1.0`、`#59022=0.8999999761581421`、`#59023=0.800000011920929`，全库一致。
- **落点（推断，未实测）**：`TMouvementHandlerLandVehicleDescriptor.Maxspeed`（T-34 #36088 = 2600 raw → 50 km/h）。是否也乘 `SpeedBonusOnRoad`、加速度或单位级 `VitesseCombat` 未知。若乘基础速度，0.8 时 T-34 越野 50→40 km/h、公路 110→88 km/h（推演，未测）。
- **改法**：改哪一档就先克隆那个效果对象；因为效果列表在 Common 上，还要**克隆 Common** 并替换列表第 i 项；再克隆/改指 Damage 模块（完整命令见 §5）。原对象/原 Common 全库共享，直接改全库生效。

### 3.2 `VehiculeChassisRotationSpeedModifier` —— 车体转向速度倍率（原版 1.0 / 0.9 / 0.8）

- **含义**：车体（底盘）旋转速度的乘数，不是平移速度；名字里的 Chassis 指车体而非炮塔。
- **典型值**：同上（三档 1.0 / 0.9 / 0.8），全库一致。T-34 `TempsDemiTour=5.0` s 作基准。
- **落点（推断，未实测）**：最可能是 `TMouvementHandlerLandVehicleDescriptor.TempsDemiTour` 的转速（1/时间）一类。若按“转速 × 0.8 = 转得慢 20%”，T-34 半转 5.0 s → 约 6.25 s（0.9 则 5.56 s）。是乘转速还是除时间、是否影响行进间转向/倒车转向，均未知（PE-ROT）。
- **改法**：同 §5；用 PE-ROT 单独测这个字段（把 0.8→0.2），别同时动炮塔/射速，否则分不出是哪个在起作用。

### 3.3 `VehiculeTurretRotationSpeedModifier` —— 炮塔转速倍率（原版 1.0 / 0.9 / 0.8）

- **含义**：炮塔水平旋转速度的乘数；本类没有俯仰速度字段。
- **典型值**：同上；T-34 主炮 `VitesseRotation=0.523599 rad/s` = 30°/s，副塔 #53660 = `2.617994 rad/s` = 150°/s。0.8 时约 24°/s / 120°/s（推演）：主炮转 90° 由约 3.0 s → 3.75 s。
- **落点（推断，未实测）**：最可能乘 `TTurretTwoAxisDescriptor.VitesseRotation`（rad/s；见 [TTurretTwoAxisDescriptor 深度档案](TTurretTwoAxisDescriptor.md)）。`TTurretUnitDescriptor` 没有 `VitesseRotation`（无转速炮座），对它们很可能无效。多炮塔是否统一乘同一倍率、是否影响瞄准时间，未测（PE-ROT）。
- **改法**：同 §5；注意别和 `TUnitIdleManager*​.TurretRotationSpeedMultiplier`（待机动作）混。

### 3.4 `VehiculeFiringRateMultiplier` —— 车辆类射速倍率（原版恒 1.0）

- **含义**：`damageFiringFactor` 的武器类别之一。Toolkit：三个 `*FiringRateMultiplier`（Inf / Canon / Vehicule）“select the relevant weapon category's firing factor”；`firingDelay = baseDelay / (suppressionFiringFactor * damageFiringFactor)`。
- **典型值**：#59021 / #59022 / #59023 全为 **1.0**；全库没有非 1.0 样本。→ 原版物理掉血不改变射速。
- **类别未定**：不知道坦克主炮、并列机枪、机炮、导弹、舰炮各归哪一列；同名字段在 `TSuppressDamagesEffects` 中 Vehicule 0.83/0.625/0.33、Canon 0.66/0.5、Inf 0.83/0.625/0.33，三者不同。
- **改法 / 实验**：先跑 D8——0.2 → 若按 Toolkit 公式，间隔×5（主炮 10 s → 50 s）；分别记录主炮与并列机枪以判定类别。两列写同值最保险，但分不出类别。

### 3.5 `CanonFiringRateMultiplier` —— 火炮类射速倍率（原版恒 1.0）

- **含义**：Canon（法语“炮”）类武器的射速倍率；与 `VehiculeFiringRateMultiplier` 是两个独立类别，不是同一字段的别名（`TSuppressDamagesEffects` 里 Canon=0.66/0.5、Vehicule=0.83/0.625/0.33）。
- **典型值**：3/3 全 1.0；全库没有非 1.0 样本。
- **类别未定**：schema_reference 的“火炮射速倍率”只是字段名直译；具体是否覆盖坦克主炮/机炮/舰炮未知。旧 D8 就是让“坦克主炮归哪一列”见分晓的实验。
- **改法**：按 §5 克隆；每轮只改一列，分别测。

---

## 4. 引用、共享与覆盖（本轮重算）

### 4.1 引用图

```text
TUniteAuSolDescriptor (2,204) ─┐
TUniteDescriptor (2,641 中 55 个有 Damage：23 FOB + 32 反舰弹) ─┘
   → TModuleSelector.Default (209 个 selector)
      → TModernWarfareDamageModuleDescriptor (209)
         → CommonDamageDescriptor (209 条 → 152 个 Common)
            → TModernWarfareCommonDamageDescriptor (152)
                 ├ PaliersPhysicalDamages [0.0,0.5,0.75]  (152/152 相同)
                 └ PhysicalDamagesEffects [59021,59022,59023] (152/152 相同)
                       ├─[0]→ TPhysicalDamagesEffects #59021  (1.0 / 1.0 / 1.0 / 1.0 / 1.0)
                       ├─[1]→ TPhysicalDamagesEffects #59022  (0.9 / 0.9 / 0.9 / 1.0 / 1.0)
                       └─[2]→ TPhysicalDamagesEffects #59023  (0.8 / 0.8 / 0.8 / 1.0 / 1.0)
```

**入边精确计数（全库 126,019 个对象反查）：**

| 目标 | 直接入边 | 来源类 / 字段 | 列表下标 | 不同来源对象 |
|---|---:|---|---:|---:|
| #59021 | 152 | 全为 `TModernWarfareCommonDamageDescriptor.PhysicalDamagesEffects` | 0（152 次） | 152 |
| #59022 | 152 | 同上 | 1（152 次） | 152 |
| #59023 | 152 | 同上 | 2（152 次） | 152 |
| 合计 | **456** | 无其它类/其它字段入边 | — | — |

- 出边：3 个对象都是 0（5 个标量字段，无 ObjectReference）。
- 152/152 个 Common：`PaliersPhysicalDamages` 为 Float32 `[0.0, 0.5, 0.75]`（每个值出现 152 次，无其它值），`PhysicalDamagesEffects` 恰为 `[59021, 59022, 59023]`（无其它组合/长度/重复）。
- 209 个 Damage 模块全部有 `CommonDamageDescriptor` → 152 个不同 Common（每 Common 被 1–8 个模块引用；209 条）——**没有悬空/未用 Common**。

### 4.2 “150 在用”还是“152 在用”？——两个口径

| 口径 | 宿主 | selector | Damage 模块 | 可达 Common |
|---|---:|---:|---:|---:|
| 只数 `TUniteAuSolDescriptor` | 2,204 | 205 | 205 | **150** |
| 追加 `TUniteDescriptor` 中有 Damage 的 | 55（23 FOB + 32 反舰弹） | 4 | 4 | **+2**（#58906 的 23 个 FOB；#111318 的 32 个反舰弹） |
| **全库** | **2,259** | **209** | **209** | **152 / 152** |

- 全库 2,641 个 `TUniteDescriptor` 中只有 55 个有 `Damage` 槽；其中 32 个反舰弹用的是 `TUniteDescriptor`（伪装成单位的导弹实体），23 个是 `Building_FOB_*`。
- 那 2 个特殊 Common（#58906 / #111318）缺 `MaxSuppressionDamages` 与 `TestMoralRollRule`（各有 9 个属性而不是 11 个），但**都有** `PaliersPhysicalDamages=[0,0.5,0.75]` 与 `PhysicalDamagesEffects=[59021,59022,59023]`——因此**三个效果对象也覆盖它们**（若引擎对 FOB/导弹执行掉血逻辑）。
- 旧 `02-defense.md` 的“150 个在用、2 个未用 Common”只对第一行口径成立。**不要再叫 #58906/#111318“未用对象”。**

### 4.3 2,259 个宿主都间接引用同一套 —— 分布

2,259 个宿主按 `UnitMovingType`：

| moving type | 含义（Internal Values Manual） | 宿主数 |
|---:|---|---:|
| 1 | 步兵（Foot） | 372 |
| 2 | 轮式补给车（land-only） | 49 |
| 3 | 轮式非补给车（land-only） | 293 |
| 5 | 履带（land-only） | 516 |
| 6 | 飞机 + 直升机 | 541 |
| 7 | 轮式两栖 | 143 |
| 8 | 履带两栖 | 258 |
| 9 | 舰船 | 32 |
| —（无字段） | 55 个 `TUniteDescriptor`（FOB/反舰弹） | 55 |
| **合计** | | **2,259** |

`Factory`：8=398、13=323、6=294、7=264、10=243、3=241、9=232、11=167、12=65、None=32。→ **所有兵种、所有 Factory 都通过 Common 引用这 3 个对象**，并不只坦克。

- 全库唯一“只服务 move1”的 Common 是 **#47434**（372 台全为 `UnitMovingType=1`，正好是全部 372 个步行单位；Factory 6=294、10=55、3=23）；它也指向同一套 `[59021,59022,59023]`。
- 其它可作实验样本的 Common：空中混合 **#55621**（226 台，全 move6，含 Unit_UH1H_Huey #20527→#43757→#55621）；飞机为主 **#56854**（273 台，全 move6，含 Unit_A37B_ROK）；舰 **#55284**（5 台，全 move9，含 Unit_Osa #20276→#43545→#55284）；T-80BV **#53989**（#19977→#41917→#53989，仅 1 台）。
- 共享热度：最多的是 #47434 372、#56854 273、#47463 241、#55621 226、#47365 220、#47331 111、#47751 83、#48058 82；T-34 的 **#47511 33 台**（并列第 9）。62 个 Common 只服务 1 台宿主，但 152/152 的列表都相同 → 三个对象**间接被全部 2,259 个宿主引用**。

### 4.4 T-34 与其 Common 的共享

- #47511 被 **2 个 Damage 模块、33 台 AuSol 单位**使用：#34656 = 28 台（T-34 家族 + AMX-13 系列、AMX-10 系列、Rooikat、Ikv、M8 Buford、Type 63-II 等）；#34677 = 5 台（AMX13_VTT、AMX_10_P、AMX_PRI_NL、BMP1D、BTR90_URSS）。完整名单见附录 A。
- 33 台全部是地面载具：move type 5=18、8=8、3=5、7=2；Factory 8=13、9=11、10=6、13=2、3=1。
- T-34 的关联基准值（写实验预期时用）：`TMouvementHandlerLandVehicleDescriptor` #36088（selector #22640）`Maxspeed=2600.0`（÷52=50 km/h）、`SpeedBonusOnRoad=1.2000000476837158`、`TempsDemiTour=5.0`、`MaxAcceleration=1300.0`、`MaxDeceleration=2600.0`；炮塔 #53659 `VitesseRotation=0.5235987901687622`（30°/s，挂载 #70663/#70664 → 弹药 #87905/#87906）与 #53660 `VitesseRotation=2.6179938316345215`（150°/s，挂载 #70665 → 弹药 #81197）；主炮弹药 `TempsEntreDeuxSalves=10.0`、`NbTirParSalves=1`，副机枪 `TempsEntreDeuxTirs=0.8`、`TempsEntreDeuxSalves=2.0`、`NbTirParSalves=10`。

---

## 5. 拼装：怎么用 / 怎么改

### 5.1 标准流程：改某档某字段（在默认项目 `data/editor/project.json` 上）

> ⚠ **共享对象必须整链克隆**：`clone-module` 只浅拷贝对象自身属性，**被引用对象仍共享**（core/unit_model.py:95-102）。克隆 Common 不会克隆 3 个效果；克隆效果也不会自动进 Common 的列表。两处都改才算数。

下面以“第 3 档 `VehiculeSpeedModifier` 0.8→0.2”为例（编号与 `how_to_use` 一致）。clone-module 的目标 id 是默认项目里的 **小写类名_id**。

```powershell
# 0) 先克隆单位（只复制单位对象自身的属性；模块仍共享）
python core\unit_editor.py new-unit Unit_PE1 --clone Unit_T34_85M

# 1) 克隆第 3 档效果对象并改字段
python core\unit_editor.py clone-module tphysicaldamageseffects_59023 --id g_pde
python core\unit_editor.py set g_pde VehiculeSpeedModifier 0.2

# 2) 克隆 Common，并把 PhysicalDamagesEffects 换成 3 项新列表（不能只有 1 项）
python core\unit_editor.py clone-module tmodernwarfarecommondamagedescriptor_47511 --id g_common
python core\unit_editor.py set g_common PhysicalDamagesEffects refs:tphysicaldamageseffects_59021,tphysicaldamageseffects_59022,g_pde

# 3) 克隆 Damage 模块，把 Common 引用换到新 Common，再挂回新单位
python core\unit_editor.py clone-module tmodernwarfaredamagemoduledescriptor_34656 --id g_dmg
python core\unit_editor.py set g_dmg CommonDamageDescriptor '@g_common'
python core\unit_editor.py link Unit_PE1 DamageController g_dmg

# 4) 校验
python core\unit_editor.py check
```

- `set ... '@g_common'` 在 PowerShell 里必须带单引号（`@` 会被当数组展开）。`refs:a,b,c` 是无空格的逗号列表。
- 如果也想改第 2 档：再 clone `tphysicaldamageseffects_59022`，把它放在列表第 2 位；**3 项的顺序必须是阈值升序对应的 [0]=#59021 或副本、[1]=#59022 或副本、[2]=#59023 或副本**。
- `check` 的预期输出只有原版本来就有的 4 条 Unset 警告（每单位 1 条 GhostManagerController、1 条 CadavreController）；**errors 必须为 0**。
- **本轮干跑**（只在 `%TEMP%` 的项目副本上）：上述步骤实跑成功，回读 `g_common.PhysicalDamagesEffects = [tphysicaldamageseffects_59021, tphysicaldamageseffects_59022, g_pde]`、`g_pde.VehiculeSpeedModifier = 0.2`，`check: errors: 0, warnings: 4`。**没有启动游戏**；实机效果仍未验证。

### 5.2 只改阈值（不改效果）

- clone Common，改 `PaliersPhysicalDamages` 同位置的值（例：把第 3 档从 0.75 改成 0.6 → `nums:0.0,0.5,0.6` 或 `json:[0.0,0.5,0.6]`；然后按 §5.1 把 Common 接回 Damage）。
- 阈值必须是**升序、与效果列表等长**。原版只有长度 3 的样例；换长度/乱序的安全性未知（PE-LEN）。按语义，阈值是已损失 HP 比例（0–1），不是 HP 绝对值；T-34 的 0.5/0.75 对应 5.0/7.5 HP。
- 若要“单独某个单位不同阈值”只需改新 Common；若只改效果不换列表引用，则仍是原来的 Shared 对象（无效）。

### 5.3 想只改射速 / 转向

- 射速：把 `g_pde.VehiculeFiringRateMultiplier` 或 `g_pde.CanonFiringRateMultiplier` 从 1.0 改成你想要的倍率。**先按 D8 判类别**；原版这两列没有任何非 1.0 样本，属于未验证领域。
- 转向：单独改 `VehiculeChassisRotationSpeedModifier`（车体）或 `VehiculeTurretRotationSpeedModifier`（炮塔），按 PE-ROT 的测法分离验证。它们是乘数（0.8=转速的 80%）。
- 要更狠的减速：0.8→0.2 即“只留 20% 速度”（旧 D7）；也可以逐档分别设不同倍率。不要写 20（那是 20 倍）。

### 5.4 拼装检查表

- [ ] 效果对象 clone 了吗？Common clone 了吗？Damage 模块 clone 了吗？（三者缺一不可，除非你就是要全库改）
- [ ] `PhysicalDamagesEffects` 仍是 **3 项**、顺序 [阈值下标 0/1/2] 对？没有把 list 写成一个 `$ref`？
- [ ] 新 Damage 模块的 `CommonDamageDescriptor` 指向新 Common，并且 `link <单位> DamageController <新Damage>` 了？（selector 的 ControllerName 是 `DamageController`，不是 `CommonDamageDescriptor`）
- [ ] 数值是 0–1 的乘数（0.9 = −10%），不是 90/80？
- [ ] 没有写 `VehicleSpeedModifier`（少 i）之类未声明字段？
- [ ] `python core\unit_editor.py check` errors = 0？
- [ ] 要测的档位能实际打到：T-34 10 HP，阈值 5.0 / 7.5 点已损失 HP（边界待 D7b 确认）。

---

## 6. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

> 子 Agent 不启动游戏。以下 ID D7 / D8 沿用旧浅层 `02-defense.md` 的编号，D7b 及 `PE-*` 为本轮新增。完整文字见 JSON `tests[]`。

| ID | 改动（clone 链） | 观测 | 预期 / 判定 |
|---|---|---|---|
| **D7** | T-34；clone #47511→g_common、#59023→g_pde；`g_pde.VehiculeSpeedModifier 0.8→0.2`；g_common 列表 = [#59021,#59022,g_pde]；clone #34656→g_dmg、Common=@g_common、link 回。另做“未改克隆”对照。 | 满血 / 已损 40% / 50% / 74% / 75% / 90% 的固定距离用时（公路 + 越野） | <50% 基线；50–<75% = 0.9×；≥75% = 0.2×。若 0.72×=叠乘；若仍 0.8×=链未接通/第 3 档未取。 |
| **D7b** | clone #47511 + #59022/#59023；设 g_pde1 速度 0.5、g_pde2 速度 0.1（区别明显）；用 `TCriticalEffect_AddDamages` 或改 MaxDamages 把已损失比例停在 恰好 50%、50%+ε、75%、75%+ε、90%；另把阈值改 [0,0.25,0.75] 复测。 | 换档发生的精确点；≥75% 时是 0.1× 还是 0.05×（叠加）；阈值表是否被读取 | 若下界含等号：=50%→0.5×、=75%→0.1×；若边界仍取上一档 → 严格 >。叠加待测。 |
| **D8** | clone #47511/#59023；分两轮：① 只把 `VehiculeFiringRateMultiplier 1.0→0.2`；② 只把 `CanonFiringRateMultiplier 1.0→0.2`。T-34 打到 ≥75% 损失。 | 主炮 #87905/#87906（`TempsEntreDeuxSalves=10.0`，1 发/轮）与并列机枪 #81197（`TempsEntreDeuxTirs=0.8`、`TempsEntreDeuxSalves=2.0`、10 发/轮）的节奏；`TempsDeVisee` 与首发。 | 若该列属于该武器且按 Toolkit 公式：间隔×5（主炮 50 s）。2×2（Vehicule/Canon × 主炮/机枪）定类别；两列都不变 → 此入口本作未接。 |
| **PE-ROT** | clone #47511/#59023/#34656；① 只把 Chassis 转向 0.8→0.2，量车体原地 180°（T-34 TempsDemiTour=5.0 s）；② 另一轮只把 Turret 转速 0.8→0.2，量主炮 90°（30°/s→约 3.0 s）与副塔 #53660（150°/s）。 | 车体半转用时、主/副炮塔转速、行进间转向、俯仰 | 若乘转速：车体 5.0→25 s、主炮 3.0→15 s（0.2）；炮塔不变=不乘 VitesseRotation；副塔不慢=只作用主炮塔。 |
| **PE-INF** | 分别 clone 步行单位 Common #47434（372 台，如 Unit_2eme_REP）、空中混合 #55621（如 Unit_UH1H_Huey #20527→#43757→#55621）、飞机为主 #56854（如 Unit_A37B_ROK）、舰 #55284（Unit_Osa #20276→#43545→#55284）及第 3 档 #59023，把 3 个 Vehicule* 全改 0.2，对比满血 vs ≥75% 损失。 | 步兵/飞机/直升机/舰/FOB/反舰弹是否也变慢 | 预计只对地面载具生效（字段名 Vehicule*，本类无 Inf*）；若步兵也变慢，则是“全单位通用”的历史命名。 |
| **PE-LEN** | clone #47511：试 (a) 2 项阈值+2 项效果；(b) 4 项阈值+4 项效果（第 4 项重复 #59023）；(c) 阈值乱序或长度≠效果长度。接 T-34 测。 | 加载报错 / 换档是否正常 | 原版仅长度 3 升序。等长 2/4 可能可用；不等长/乱序可能忽略、错取或崩溃。 |
| **PE-CORE** | clone #59023 + Common（隔离副本）：(a) 删 VehiculeSpeedModifier 或 VehiculeFiringRateMultiplier；(b) 设 0；(c) 设 1.5/2.0；(d) 删/清空两条列表（最后做，可能 crash）。 | fallback 是 1.0 还是 0；0 是否停住；>1 是否 clamp | 原版 3/3 全填、无 0/>1 样本；Unset ≠ 0（values-and-ownership.md）。 |

---

## 7. 不确定 / 开放问题

1. **阈值边界**：恰好已损失 50% / 75% 时是否立刻进 1/2 档（`>=` 还是 `>`）？本文按“最高不超过已损失比例的档位”写作，未实测（D7b）。
2. **叠加与否**：≥75% 损失时是只取 #59023（0.8）还是 0.9×0.8=0.72？Toolkit 的 `select` 与单一 `damageFiringFactor` 倾向不叠加，但未证实。
3. **VehiculeSpeedModifier 落点**：只乘 `Maxspeed` 还是也乘公路速度/加速度/单位级 `VitesseCombat`？0.8 时公路 110→88 还是只有越野 50→40？（D7）
4. **车体转向**：是乘转速（1/TempsDemiTour）还是除 TempsDemiTour？是否影响行进间转向、倒车转向？T-34 的 5.0 s 究竟定义为半转还是整转，要实机看（PE-ROT）。
5. **炮塔转向**：是否只乘 `TTurretTwoAxisDescriptor.VitesseRotation`（水平）？主炮 30°/s 与副塔 150°/s 是否统一乘？是否影响俯仰/瞄准时间？`TTurretUnitDescriptor`（无 VitesseRotation）是否真的无效？
6. **射速类别**：`CanonFiringRateMultiplier` 与 `VehiculeFiringRateMultiplier` 各覆盖哪些武器（坦克主炮 / 并列机枪 / 机炮 / 导弹 / 舰炮）？Toolkit 只说“select the relevant weapon category's firing factor”，没有枚举（D8）。
7. **作用在哪个延迟**：`damageFiringFactor` 是作用在 `TempsEntreDeuxSalves`（轮/装填）还是 `TempsEntreDeuxTirs`（齐射内间隔）或两者？与士气/经验系数如何复合（Toolkit 只给 `firingDelay = baseDelay / (suppressionFiringFactor * damageFiringFactor)`）？
8. **适用对象**：`Vehicule*` 是否只对地面载具生效？全部 152 个 Common（含 372 个步行单位的 #47434、飞机/空中混合/舰/FOB/导弹）都引用同一套对象，而本类没有 `Inf*` 字段（TSuppressDamagesEffects 才有）。步兵等是否 no-op 未实测（PE-INF）。
9. **缺省语义**：5 字段 3/3 全填，没有 Unset 样本。删字段 fallback 是 1.0 还是 0（0 就可能速度/射速=0 或停转）？0 或 >1 是否 clamp / 崩溃？（PE-CORE）
10. **两列表契约**：长度必须都是 3 吗？2/4 项是否可用？是否必须等长且升序？只有 152/152 的 `[0,.5,.75] ↔ [59021,59022,59023]` 一份样例（PE-LEN）。
11. **按什么 HP 取比例**：`已损失 HP / MaxDamages` 还是 `MaxHPForHUD`？T-34 两者都是 10 无法区分；舰船（如 Udaloy II 300/20）若受影响会分叉。
12. **特殊宿主**：2 个缺 `MaxSuppressionDamages`/`TestMoralRollRule` 的 Common（#58906 FOB 23 台、#111318 反舰弹 32 台）也引用这套对象；引擎对非 AuSol 宿主是否真的执行掉血档未知。
13. **游戏内表现无实机资料**：卡面是否不显示这些动态倍率（推测）；Wargame 官方 Damage 页只讲装甲/暴击，Internal Values Manual 也只是一句“effects … not as extreme as suppression”；没找到任何拆包/实测文章给出 0.9/0.8 的实际观感。

---

## 8. 证据与来源

### 8.1 本轮重算（只读 `data/ndf/everything.ndfbin`；126,019 对象 / 375 类）

- **计数**：`TPhysicalDamagesEffects` = 3（#59021/#59022/#59023）；5 个声明属性全部 3/3 填充、类型 Float32；无 debug 名/短名。与 `schema_reference.json`（3 objects、5 props、used=3/total=3、fill=1.0）和 `UNIT_SCHEMA.md` L456（3 | 5）一致。
- **原值**：见 §1.1 表（#59022 的三个移动/转向字段 = 0.8999999761581421；#59023 的 = 0.800000011920929；两个射速字段 3 个对象全 1.0）。
- **入边**：3 个对象各 152 条直接入边、合计 456；来源全部是 `TModernWarfareCommonDamageDescriptor.PhysicalDamagesEffects`，分别为下标 0/1/2；152 个来源对象互不相同；无其它类/字段入边；出边 0。
- **共同结构**：152/152 个 Common 的 `PaliersPhysicalDamages` = Float32 `[0.0, 0.5, 0.75]`；`PhysicalDamagesEffects` = `[59021, 59022, 59023]`；两列表长度都 3。
- **可达性**：209 个 Damage 模块 → 152 个 Common（209 条）；2,204 个 AuSol 单位 → 205 selector → 205 模块 → 150 Common；55 个 TUniteDescriptor（23 FOB → #58906；32 反舰弹 → #111318）→ 4 selector → 4 模块 → 另 2 Common。并集 152/152、2,259 个宿主。
- **覆盖**：宿主 moving type 分布 6=541、5=516、1=372、3=293、8=258、7=143、None=55、2=49、9=32（共 2,259）。全体 move1=#47434（372 台；Factory 6=294 / 10=55 / 3=23）；空中混合 #55621（226 台）、飞机为主 #56854（273 台）、舰 #55284（5 台）、T-80BV #53989（1 台）。
- **T-34 链**：见 §1；#47511 被 #34656（28 台）与 #34677（5 台）共 2 个模块 / 33 台引用；关联基准值见 §4.4。
- **共享热度**：#47434 372、#56854 273、#47463 241、#55621 226、#47365 220、#47331 111、#47751 83、#48058 82、#47511 33；62 个 Common 只服务 1 台。
- **干跑**：§5.1 的命令在 `%TEMP%` 项目副本上实跑成功（回读列表与 0.2 值正确；`check` errors 0、warnings 4 全是原版 Unset）——**仅证明拼装命令/引用改写正确，不是游戏内验证**。

复算入口：`python core\ndf_explore.py class-objs TPhysicalDamagesEffects --depth 2`、`python core\ndf_explore.py object Unit_T34_85M --depth 1`，以及对 `E.Model()` 的全部对象递归遍历 ObjectReference（本轮用 `%TEMP%` 脚本完成，未写入工作区）。

### 8.2 文档 / 社区来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）。
- `data/reports/schema_reference.json` › `TPhysicalDamagesEffects`（L16439 起）、`TModernWarfareCommonDamageDescriptor`（L12486 起）。
- `docs/modules/02-defense.md` › `TPhysicalDamagesEffects`（L88–94）、`TModernWarfareCommonDamageDescriptor`（L63–70）、主链总览（L34–53）。
- `docs/modules/deep/TModernWarfareDamageModuleDescriptor.md`（T-34 链、2,259 宿主、152/152 Common 口径；本档案独立重算一致）。
- `docs/UNIT_SCHEMA.md` L456、L323；`docs/UNIT_AUTHORING_GUIDE.md` §3.5（L316–339）、§4.4（L455–475）、§4.6（L499–519）；`docs/NDF_DATA_GRAMMAR.md` §1.3（L61–69）、§4.2（L229–245）；`docs/modules/00-overview.md` L54。
- [WGRD Mod Toolkit › Unit parameters](https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/units/)（本地镜像 `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`）：L25 Damage bands；L69–75 Applied effect fields 与 firingDelay 公式。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md`（Maxspeed / TempsDemiTour）；`.../values-and-ownership.md`（Unset ≠ 0/False；速度换算 km/h = raw/52）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §5（L166–178，毁伤分级 → 分级特效）。
- [Wargame Internal Values Manual（ResidentMario）](https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex)：`TModernWarfareCommonDamageDescriptor` 的 `PaliersPhysicalDamages` / `PhysicalDamagesEffects` 节（该手册没有 `TPhysicalDamagesEffects` 的单独字段节）。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`、`component_audit.json`（TPhysicalDamagesEffects：3 objects × 5 Float32；仅作计数互证，其 zh_label 为直译，不作语义依据）。
- `docs/modules/deep/TTurretTwoAxisDescriptor.md`（VitesseRotation = rad/s；T-34 主 30°/s、副 150°/s）；`docs/modules/04-move-sense.md`（TempsDemiTour / Maxspeed；T-34 5.0 s / 50 km/h）。
- [Eugen 官方 Damage 页](http://www.wargame-rd.com/en/rd-gameplay-damage.html)：只讲四向装甲与暴击，**未提**掉血档倍率（查过）。
- 搜索过但未找到专门拆解：`web_search` 关键词 `TPhysicalDamagesEffects`、`PaliersPhysicalDamages`、`VehiculeSpeedModifier`、`VehiculeTurretRotationSpeedModifier`、`VehiculeFiringRateMultiplier`、`CanonFiringRateMultiplier`、`InfAndCanonSpeedModifier`、`WARNO PhysicalDamagesEffects`；GitHub code search 需登录（401）、grep.app 429、Sourcegraph 403。**WGRD 侧唯一直接文字是 WGRD Mod Toolkit `units.md` 的两句**（已引）；WARNO 的 In-Depth Guide 不覆盖旧作这套掉血档。

---

## 附录 A：T-34 Common #47511 的 33 台单位（AuSol）

**#34656 使用（28 台）**：AMX13_FL12_NL、AMX13_FL15_NL、AMX_10_P_HOT、AMX_10_P_Milan、AMX_10_RC、AMX_13_90、AMX_13_Harpon、AMX_PRAT_NL、AMX_PRVR_NL、Ikv_105、Ikv_91、Jaguar_2、Kanonjagdpanzer、M113A1_MRV_ANZ、M41_DK、M8_Buford、Rooikat_105_SA、Rooikat_76_SA、Rooikat_CMD_SA、Rooikat_ZA_35_SA、Rooikat_ZA_HVM_SA、Sturmi、T34B、T34_85M、T34_85M1、T_34_NK、T_34_URSS、Type_63_II_CHI（均带 `Unit_` 前缀）。

**#34677 使用（5 台）**：AMX13_VTT、AMX_10_P、AMX_PRI_NL、BMP1D、BTR90_URSS。

**移动类型**：5=18、8=8、3=5、7=2。**Factory**：8=13、9=11、10=6、13=2、3=1。

## 附录 B：相关换算与基准（T-34，均为实读）

| 量 | 源字段（对象） | 原值 | 说明 |
|---|---|---:|---|
| 越野极速 | `Maxspeed`（#36088 动力模块） | 2600.0 | ÷52 = 50 km/h |
| 公路加成 | `SpeedBonusOnRoad` | 1.2000000476837158 | 公路 = 基速×(1+1.2)=110 km/h |
| 车体半转时间 | `TempsDemiTour` | 5.0 | 秒（手册称 half-turn time；实测定名未做） |
| 主炮塔转速 | `VitesseRotation`（#53659） | 0.5235987901687622 | rad/s → 30°/s |
| 副炮塔转速 | `VitesseRotation`（#53660） | 2.6179938316345215 | rad/s → 150°/s |
| 主炮装填 | `TempsEntreDeuxSalves`（#87905/#87906） | 10.0 | 秒；`NbTirParSalves=1` |
| 并列机枪 | `TempsEntreDeuxTirs` / `TempsEntreDeuxSalves` / `NbTirParSalves`（#81197） | 0.8 / 2.0 / 10 | 10 发/轮，轮内 0.8 s |
| 阈值（已损失 HP） | `PaliersPhysicalDamages` | 0.0 / 0.5 / 0.75 | ×MaxDamages 10 → 0 / 5.0 / 7.5 点 |

> 若把 `VehiculeSpeedModifier` 的 0.8 当真实倍率，**推演**（非实测）：T-34 越野 50→40 km/h、公路 110→88 km/h；主炮塔 30→24°/s；半转 5.0→6.25 s。若 `VehiculeSpeedModifier` 只乘越野基速，则公路也会随基速变（因为公路 = base×(1+bonus)）。D7 就是验证这些推演。
