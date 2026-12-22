# TCosmeticHingeOperatorDesc — 外观铰链操作符表（cosmetic hinge operator）

> **状态**：`needs_test`（深度静态分析 2026-12-21；全部 tests `not_run`） · **置信度**：确定（数据层；运行时语义为推断，见 §9） · **10 实例**（id 74641–77158）
> 作者：deep-hingeop · 数据源：`data/ndf/everything.ndfbin` 只读全量重算 + `data/reports/schema_reference.json`

## 0. 一句话

`TDepictionTemplate.Operators` 里的一种**纯外观「单轴骨骼铰链」**：`OperatorId` 给名字（AH-1 炮塔时也是与玩法 Tag 的字符串绑定键）、`OperatedBone` 给要转的骨架节点、`Axis` → `TInfoAxeRotation` 给轴向量与角度限位（**度**）。原版 10 个实例：

- 7 个对象（5 个 OperatorId）是**固定翼操纵面**：左右副翼、左右升降舵/鸭翼、方向舵 → **279 个模板 = 全部 279 架固定翼**（Factory 7 空军 264 + Factory 12 海军固定翼 15）。
- 3 个对象是 **AH-1 Cobra Sidewinder 的炮塔/炮管铰链** → 1 个模板（`#55675`）。
- **没有舱门 / 起落架 / 座舱盖 / 炮塔舱盖用例**——任务描述里那几个猜测在本类原版数据中不成立。
- 7/10 对象被多模板共享（最多 **279** 个）；`TInfoAxeRotation` 更共享（2 个在用轴被 4 + 6 个 hinge 引用，覆盖全部 279 架固定翼 + AH-1）。**改前必须连轴一起克隆**。

| 口径 | 数值 |
|---|---:|
| 对象 | 10（id 74641–77158） |
| 声明属性 / 填充 | 3 个，全部 10/10（`Axis`、`OperatedBone`、`OperatorId`） |
| 引用（入边） | **1,439**（全部来自 `TDepictionTemplate.Operators`） |
| 模板 / 单位 | **280 / 280**（1:1）；280/5,175 模板 = 5.4%；1,439/14,168 Operators 项 = 10.2%；10/196 operator 对象 = 5.1% |
| 覆盖 | **279/279 固定翼 = 100%**；1/262 直升机 = 0.4%（仅 `Unit_AH1_Cobra_Sidewinder #20305`） |
| 出口 | 只有 `Axis → TInfoAxeRotation`（2 个在用轴 `#89903` ×4、`#89904` ×6；`#115101` 0 入边未用） |

## 1. 它做什么 / 引擎何时用它

1. **对象位置**：不是单位 `Modules` 模块，而是 `TDepictionTemplate.Operators`（List<ObjectReference>）的列表项。入口链：`单位 → Modules['ApparenceModel'] → TApparenceModelModuleDescriptor.Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Operators[i] → 本类 → Axis → TInfoAxeRotation`。引擎实例化模板时创建运行时类 `TCosmeticHingeOperator`（RTTI 有 `TCosmeticHingeOperatorDesc` / `TCosmeticHingeOperator` 两个名字）。
2. **一个对象 = 一根骨绕一根轴**：`OperatedBone` 是模型骨架节点名；`Axis.AxeRotation` 是轴向量；`Axis.AngleMinDegree/AngleMaxDegree` 是角度限位（**度**，原版全为 −180..+180）。没有任何速度、目标、挂载、伤害字段。
3. **两种实际用法**（全库 10 个对象全部落在其中）：
   - **固定翼操纵面（279 个模板）**：238 个 5 铰链模板用 7 个共享对象——`leftWingRoll/rightWingRoll`→`Roulis_G/Roulis_D`、`leftStabilizerPitch/rightStabilizerPitch`→`Tangage_G/Tangage_D`、`backStabilizerYaw`→`Lacet`；41 个 6 铰链模板改把 `backStabilizerYaw` 同时给 `Lacet_1` + `Lacet_2`（同模板内 OperatorId 重复）。**5 个翼面名字在全库只出现在这 7 个 OperatorId 字段里——没有任何 Tag / ObjectReference / DisabledOperators 指向它们**，所以只能由引擎按名字消费（强推断）。
   - **AH-1 Cobra Sidewinder 炮塔（1 个模板）**：3 个对象——`tourelle1`→`Tourelle_01`（轴 (0,0,1)，yaw）、`tourelle1axe`→`Axe_Canon_01`（轴 (0,1,0)，pitch）、`tourelle3`→`Tourelle_03`（轴 (0,1,0)）。前两个名字与 `TTurretTwoAxisDescriptor #55676.Tag='tourelle1'` 对账；`tourelle3` 与 `TTurretUnitDescriptor #55677.Tag='tourelle3'` 对账（都是**字符串**匹配，不是指针）。`tourelle1axe` 没有任何 Tag，疑似沿 `TCosmeticTurretOperatorDesc.YAxisPhysicalPropertyName=tourelleNaxe` 的同约定与 `tourelle1` 成对。
4. **它不负责玩法**：实际舵面角行程在 `TAirplanePhysicsConfiguration`（`AileronAngularRangeInDeg` / `ElevatorAngularRangeInDeg` / `RudderAngularRangeInDeg` 等），炮塔玩法在 `TTurretTwoAxisDescriptor/TTurretUnitDescriptor`（`AngleRotation*`、`VitesseRotation`、`NbFX`、挂载）。**AH-1 #55676 的 220°/−75..+10°/120°/s 与 hinge 的 ±180° 不相等**——本类不像 `TCosmeticTurretOperatorDesc` 那样逐值镜像玩法角度，别做等值对账。
5. **不是舱门/起落架**：原版所有 10 个 hinge 都是固定翼操纵面或 AH-1 炮塔；起落架走 `TSubDepiction`，没有 door/hatch/canopy 用法。

## 2. 全量实例图景

### 2.1 10 个对象全表

| ID | OperatorId | OperatedBone | Axis | 向量 | 模板数 | 用途 |
|---:|---|---|---:|---|---:|---|
| 74641 | `tourelle1` | `Tourelle_01` | 89903 | (0,0,1) | 1 | AH-1 炮塔 yaw（Tag `tourelle1`） |
| 74642 | `tourelle1axe` | `Axe_Canon_01` | 89904 | (0,1,0) | 1 | AH-1 炮管 pitch（无 Tag） |
| 74643 | `tourelle3` | `Tourelle_03` | 89904 | (0,1,0) | 1 | AH-1 `TTurretUnitDescriptor`（Tag `tourelle3`） |
| 77130 | `leftWingRoll` | `Roulis_G` | 89904 | (0,1,0) | 279 | 固定翼左副翼 |
| 77131 | `rightWingRoll` | `Roulis_D` | 89904 | (0,1,0) | 279 | 固定翼右副翼 |
| 77132 | `leftStabilizerPitch` | `Tangage_G` | 89904 | (0,1,0) | 279 | 固定翼左升降舵/鸭翼 |
| 77133 | `rightStabilizerPitch` | `Tangage_D` | 89904 | (0,1,0) | 279 | 固定翼右升降舵/鸭翼 |
| 77134 | `backStabilizerYaw` | `Lacet_1` | 89903 | (0,0,1) | 41 | 双舵方向舵 1 |
| 77135 | `backStabilizerYaw` | `Lacet_2` | 89903 | (0,0,1) | 41 | 双舵方向舵 2 |
| 77158 | `backStabilizerYaw` | `Lacet` | 89903 | (0,0,1) | 238 | 单舵方向舵 |

- 10 个对象 `top=False`（内嵌）；3 个 `TInfoAxeRotation` `top=True`。10 个完整签名互不相同；**算子对象全部 3 属性填满**。
- `OperatorId`（对象数 / 按引用加权）：`backStabilizerYaw 3/320`、其余 7 个各 `1/1` 或 `1/279`（4 个翼面各 279）。
- `OperatedBone`：恰好 10 个不同值各 1 个对象；`Roulis`=滚转、`Tangage`=俯仰、`Lacet`=偏航（法文）；G=gauche 左，D=droite 右。

### 2.2 TInfoAxeRotation（3 个对象，2 个在用）

| ID | AxeRotation | AngleMinDegree | AngleMaxDegree | 被哪些 hinge 用（模板加权） |
|---:|---|---:|---:|---|
| 89903 | (0.0, 0.0, 1.0) | −180.0 | 180.0 | 74641（1）、77134（41）、77135（41）、77158（238）→ 4 对象 / **321** 项 |
| 89904 | (0.0, 1.0, 0.0) | −180.0 | 180.0 | 74642（1）、74643（1）、77130–77133（各 279）→ 6 对象 / **1,118** 项 |
| 115101 | (1.0, 0.0, 0.0) | −180.0 | 180.0 | **0 入边，未用** |

- 全库只有这 3 个 `TInfoAxeRotation`，属性集合恰好是声明的 3 个（`AxeRotation` Vector、`AngleMinDegree`/`AngleMaxDegree` Float32）；全部 −180..180。
- **角度是度**（名字带 Degree、值 ±180.0），不是 `TCosmeticTurretOperatorDesc` 的弧度。原版没有第二个角度档位。

### 2.3 模板 / 单位 / 共享

| 口径 | 数值 |
|---|---|
| 入边总数 | **1,439**，100% 来自 `TDepictionTemplate.Operators`；无其它类/字段入边 |
| 不同模板 / 单位 | **280 / 280**（1:1：每个模板 ← 1 个 carrier ← 1 个 ApparenceModel ← 1 个单位） |
| 每模板 hinge 数 | 5: **238**（纯 235 + 混炮塔 3）、6: **41**、3: **1**（AH-1） |
| 对象入度分布 | 1×3、41×2、238×1、279×4 |
| 共享 | **7/10** 对象被 ≥2 模板引用；单模板 3 个（74641–74643） |
| Operators 项数 | 7:235、8:44、5:1 |
| 位置 | `[0]`:1、`[1]`:277、`[2]`:280、`[3]`:279、`[4]`:279、`[5]`:279、`[6]`:44 |
| 选择器 / LOD | 279×`TWreckageAndLodSelector #58999`（6 LOD）+ 1×`TDebugDepictionSelector #18562`（AH-1，1 LOD high `#74640`） |
| `DisabledOperators` | 280 模板的 **1,675** 个 `TDepictionDescriptor` 中，本类 10 个 OperatorId **0 次**出现 |
| 覆盖 | 模板 280/5,175（5.4%）、含 Operators 模板 280/2,606（10.7%）、Operators 项 1,439/14,168（10.2%）、operator 对象 10/196（5.1%）、单位 280/2,204（12.7%） |

**模板四种组成**（`OperatorId` 位置按模板而变，按类/名字找）：

| 数量 | Operators 组成 |
|---:|---|
| 235 | SetToPose `#58991` + 5 hinge（`77130..77133 + 77158`）+ MovementSound `#77136`（共 7 项） |
| 41 | SetToPose `#58991` + 6 hinge（`77130..77135`）+ MovementSound `#77136`（共 8 项） |
| 3 | SetToPose + **TCosmeticTurretOperatorDesc `#77397`** + 5 hinge（`77130..77133 + 77158`）+ MovementSound `#77136`（共 8 项） |
| 1 | **AH-1**：3 hinge（`74641..74643`）+ MovementSound `#74517` + RotorPorting `#74534`；无 SetToPose |

- **279/280 个模板 `Operators[0]` 是 SetToPose `#58991`**；只有 AH-1 `#55675` 的 `[0]` 是铰链 `74641`。不要按下标猜。
- 279 个非 AH-1 模板都带 SetToPose + MovementSound `#77136`；其中 3 个模板（`Unit_Avia_28 #20574 / #56971`、`Unit_H5_NK #20672 / #57698`、`Unit_IL_102_URSS #20678 / #57743`）在 `Operators[1]` 还有 `TCosmeticTurretOperatorDesc #77397`（OperatorId=`tourelle3`），hinge 在 `[2..6]`。

### 2.4 三组 + 一组混合

| 组 | 模板/单位 | 对象 | 例子 |
|---|---:|---|---|
| 单舵 5 铰链 | 238 | 77130、77131、77132、77133、77158 | `Unit_F16 #20623/#57325`、`Unit_J7C_CHI #20690/#57834`、`Unit_Mirage_2000 #20756/#58315`、`Unit_AV8B_Harrier_II #20569/#56931`；含 3 个混炮塔模板 |
| 双舵 6 铰链 | 41 | 77130..77135 | `Unit_A10_Thunderbolt_II #20557/#56838`、`Unit_F14_Tomcat #20614/#57252`、`Unit_F117_Nighthawk`、`Unit_Mig29_Fulcrum`、`Unit_Su27_Flanker` |
| AH-1 铰链炮塔 | 1 | 74641、74642、74643 | `Unit_AH1_Cobra_Sidewinder #20305 / #55675` |
| 混炮塔算子（含在 238 内） | 3 | 77130..77133 + 77158 | `Unit_Avia_28 #20574 / #56971`、`Unit_H5_NK #20672 / #57698`、`Unit_IL_102_URSS #20678 / #57743`（`[1]=#77397 tourelle3`） |

- 单位分布：Factory **7**:264、**12**:15（=279 固定翼）、**11**:1（AH-1）；`UnitMovingType=6` 280/280。国家前 10：US 29、URSS 27、SA 15、CHI 15、ISR 14、NK 13、UK 13、ITA/TCH/FR/YUG/POL 各 12。
- **`TwoRudderPositionY` 不是 6 铰链组判据**：41 个 6 铰链单位中 32 个有该字段；全库 37 个单位有它，5 个却是 5 铰链（`Unit_CM170`、`Unit_F16A_Block_15_DAN`、`Unit_F16A_Netz`、`Unit_N62M_SuperGaleb`、`Unit_N62_SuperGaleb`）。

## 3. 字段速查（完整版见 JSON `key_fields`）

| 字段 | 类型 | 含义 / 典型 | 改法 / 坑 |
|---|---|---|---|
| `OperatorId` | TableString | 字符串名。翼面 5 名：`leftWingRoll`/`rightWingRoll`/`leftStabilizerPitch`/`rightStabilizerPitch`/`backStabilizerYaw`（没任何 Tag）；AH-1：`tourelle1`、`tourelle1axe`、`tourelle3`。**不唯一**：`backStabilizerYaw` ×3 对象，77134+77135 同模板（41 模板） | 只改外观别动它。改炮塔名必须同步 `TTurretTwoAxisDescriptor/TTurretUnitDescriptor.Tag`；改翼面名预期通道失去驱动（未测）且无校验报错。不要 dedupe `backStabilizerYaw` |
| `OperatedBone` | TableString | 骨架节点名（不是 NDF 引用）：`Tourelle_01`、`Axe_Canon_01`、`Tourelle_03`、`Roulis_G/D`、`Tangage_G/D`、`Lacet_1/2/Lacet`（10 值各 1 对象） | 必须等于 FBX 骨架节点名（大小写/下划线严）；写错预期不转（未测）。别填 `Canon_01` 挂点。左右面共用同轴同 ±180，反向不靠本字段 |
| `Axis` | ObjectReference | → `TInfoAxeRotation`。在用：`#89903`=(0,0,1) ×4（yaw+方向舵）、`#89904`=(0,1,0) ×6（pitch+副翼）；都 −180/180。`#115101`=(1,0,0) 0 入边未用 | 改轴/角度必须先 clone 轴（89904 6 hinge、89903 4 hinge，覆盖全部 279 固定翼 + AH-1）。**角度是度**，不是弧度 |

**`TInfoAxeRotation` 子字段**（`Axis` 点进去的对象，另一个类，3 个声明属性）：

| 子字段 | 类型 | 原版值 | 说明 |
|---|---|---|---|
| `AxeRotation` | Vector3 | (0,0,1) 或 (0,1,0)（未用的 (1,0,0)） | 旋转轴向量；**坐标基底未知**：同一个 (0,1,0) 兼顾 pitch 与 roll，不能用世界轴解释，推测骨骼局部/绑定基底（CHT-T4） |
| `AngleMinDegree` | Float32 | 全 −180.0 | 角度下限（度） |
| `AngleMaxDegree` | Float32 | 全 +180.0 | 角度上限（度） |

## 4. 关系与对账

### 4.1 引用图

- **出边**：`Axis`（10/10）→ `TInfoAxeRotation`；仅 `#89903`、`#89904` 两个在用目标（10 条入边全部来自本类）。`#115101` 0 入边未用。**无其它 ObjectReference**。
- **入边**：唯一类 `TDepictionTemplate.Operators`——1,439 条 → 10 对象 → 280 模板 → 280 单位（1:1 主外观模板链）。无其它类/字段入边。
- 字符串目标（不在引用图）：`OperatedBone`→FBX/spk 骨架节点；`OperatorId`→引擎通道名/玩法 `Tag` 值。NDF 查不到骨架。

### 4.2 与炮塔 Tag 的字符串绑定（全库仅 2 例）

| 玩法描述符 | Tag | 单位 | 绑定的 hinge | 备注 |
|---|---|---|---|---|
| `TTurretTwoAxisDescriptor #55676` | `tourelle1` | `Unit_AH1_Cobra_Sidewinder #20305` | `#74641`（`Tourelle_01`，yaw） | 1,873/1,874 座双轴对 `TCosmeticTurretOperatorDesc`；只此 1 座走 hinge |
| `TTurretUnitDescriptor #55677` | `tourelle3` | 同上 | `#74643`（`Tourelle_03`） | 806/807 无同名外观算子；只此 1 个命中 |

- `#74642` 的 `tourelle1axe` **没有任何 Tag**（全库 Tag 0 次；它只在 DisabledOperators 158 + `TCosmeticTurretOperatorDesc.YAxisPhysicalPropertyName` 29 + 本类 1 次中出现）——推测按 `Tag+'axe'` 约定与 `#74641` 成对（CHT-T5）。
- `TTurretBombardierDescriptor` 94 个 Tag → 本类 **0** 命中（与炮塔类深档一致）。
- AH-1 的 `TagIndex` 是 **1 与 3**（没有 `tourelle2`），不是漏配。`TTurretTwoAxisDescriptor #55676` 上有 `TargetPositionPhysicalPropertyName='TargetPositionTurret1'`、`FlyingTimeAndHitPhysicalPropertyName='FlyingTimeAndHit1'`、`UnitIdleManagerDescriptor #59092`。

### 4.3 DisabledOperators / LOD

- 全库 15,909 个 `TDepictionDescriptor` 中，5 个翼面 OperatorId 出现 **0 次**；280 个 hinge 模板的 1,675 个描述符中本类 10 个 OperatorId 也 **0 次**。
- hinge 模板出现的 14 个常见禁用名：`Chassis`、`Tracks`、`Wheels`、`chaleur1..3`、`fx_deplacement`、`fx_deplacement_Amphibious`、`physic_impact_effect`、`radar`、`weapon_effet_tag1..4_physic_fire_effect`——都是别的 operator 的名字。
- 全库 `DisabledOperators` 里 `tourelle1`/`tourelle1axe`/`tourelle3` 各有 158/158/40 条，但属于 `TCosmeticTurretOperatorDesc` 的物理属性名语境，**不在** hinge 模板描述符里。
- 279 个 hinge 模板用 `TWreckageAndLodSelector #58999` 的 6 档（high/mid/low/wrecked×3）；AH-1 `#55675` 用 `TDebugDepictionSelector #18562`，只 1 条 high（`#74640`，mesh `#89902` = `.../US/Helicos/AH-1E_Cobra/AH-1S_Cobra.Ase2NdfBin`），无 DisabledOperators。

### 4.4 同词表 / 别误认

- `tourelle1axe` 只是与 `TCosmeticTurretOperatorDesc.YAxisPhysicalPropertyName` 同拼法，不是它的消费者；`TDepictionMissileSelector.PhysicalProperty` 是 `tourelleN_missile_M`，另一组名字。
- 别把 41 个 6 铰链模板的 `backStabilizerYaw` 当成重复错误；它是 **Lacet_1 + Lacet_2 两个不同对象、同一通道名**。
- 别把 `TInfoAxeRotation #115101` 当第 3 个在用轴。

### 4.5 飞行物理 / 玩法参数不是本类

- `TAirplanePhysicsConfiguration`（284 个；279 个在用）有 `Aileron/Elevator/RudderAngularRangeInDeg`、`AileronPosition*`、`TwoRudderPositionY` 等**气动/舵面角行程**；它们与本类没有任何 ObjectReference，只是同在固定翼单位链上。
- `TTurretTwoAxisDescriptor`（1,874）/`TTurretUnitDescriptor`（807）有 `AngleRotationMax/MinPitch/MaxPitch`、`VitesseRotation`、`NbFX`、`MountedWeaponDescriptorList`。
- 本类只有轴限位 ±180° 这个「外观夹紧」；**没有**与玩法角度逐值相等的规律（与 `TCosmeticTurretOperatorDesc` 相反）。

## 5. 典型样本

### 5.1 Unit_AH1_Cobra_Sidewinder `#20305`（唯一铰链炮塔）

```text
Unit_AH1_Cobra_Sidewinder #20305
 ├─ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #30889
 │    → Depiction → TTimelyReceiverFactoryCarrier #43788
 │    → DepictionTemplate → TDepictionTemplate #55675
 │         Selector #18562 TDebugDepictionSelector（仅 1 LOD high #74640 → mesh #89902）
 │         Operators[0] #74641 TCosmeticHingeOperatorDesc  tourelle1    Tourelle_01   Axis #89903 (0,0,1) ±180
 │         Operators[1] #74642 TCosmeticHingeOperatorDesc  tourelle1axe Axe_Canon_01  Axis #89904 (0,1,0) ±180
 │         Operators[2] #74643 TCosmeticHingeOperatorDesc  tourelle3    Tourelle_03   Axis #89904 (0,1,0) ±180
 │         Operators[3] #74517 TCosmeticMovementSoundOperatorDesc
 │         Operators[4] #74534 TCosmeticRotorPortingDesc
 └─ Modules['WeaponManager'] → selector #30890 → Default TWeaponManagerModuleDescriptor #43789
      TurretDescriptorList = [#55676 TTurretTwoAxisDescriptor, #55677 TTurretUnitDescriptor]
        #55676 Tag=tourelle1 TagIndex=1: 220°, −75°..+10°, 120°/s, NbFX 1, 2 挂载 (#74644,#74645), idle #59092
        #55677 Tag=tourelle3 TagIndex=3: 90°, −30°..+20°, NbFX 2, 1 挂载 (#74646)
```

- 该模板 Operators 里 **没有**任何 `TCosmeticTurretOperatorDesc`；`tourelle1axe` 没 Tag，只按名字与 `tourelle1` 成对（推测）。
- TagIndex 1 与 3（跳过 2）；`#55676` 的 220°、`#55677` 的 90° 与两个 hinge 的 ±180° **不相等**，不要对账为等值。

### 5.2 Unit_A10_Thunderbolt_II `#20557`（6 铰链，双舵）

```text
#20557 → ApparenceModel #32299 → carrier #45196 → TDepictionTemplate #56838
  Operators[0] #58991 SetToPose
  Operators[1..6] #77130 leftWingRoll / #77131 rightWingRoll /
                  #77132 leftStabilizerPitch / #77133 rightStabilizerPitch /
                  #77134 backStabilizerYaw (Lacet_1) / #77135 backStabilizerYaw (Lacet_2)
  Operators[7] #77136 MovementSound
  Selector #58999 TWreckageAndLodSelector → 6 LOD；high mesh #77149 = .../US/Avions/A10_Thunderbolt_II/A10_Thunderbolt_II.Ase2NdfBin
  mid/low 的 DisabledOperators 11 / 14 条；无 hinge 名
```

### 5.3 单舵 5 铰链样本

- `Unit_F16 #20623 → #32810 → #45709 → #57325 → [0]#58991, [1..5]=77130/77131/77132/77133/77158, [6]#77136`；high mesh #78088 = `.../US/Avions/F16_Fighting_Falcon/F16_Fighting_Falcon.Ase2NdfBin`。
- `Unit_J7C_CHI #20690 → #33285 → #46184 → #57834` 同型；high mesh #79060 = `.../CHI/Avions/J7IIC_Chengdu/J7IIC_Chengdu.Ase2NdfBin`。
- `Unit_Mirage_2000 #20756 → #33751 → #46650 → #58315` 同型。

### 5.4 Unit_H5_NK `#20672`（5 铰链 + 炮塔算子共存）

`#20672 → #33160 → #46059 → #57698`；`Operators=[#58991, #77397, #77130,#77131,#77132,#77133,#77158, #77136]`。
`[1]` 是 `TCosmeticTurretOperatorDesc`（OperatorId `tourelle3`），5 个 hinge 在 `[2..6]`。同批：`Unit_Avia_28 #20574/#56971`、`Unit_IL_102_URSS #20678/#57743`。H5_NK 的 `TTurretTwoAxisDescriptor #57700 Tag=tourelle3` 对的是这个 turret operator（不是 hinge）。

### 5.5 社区 WSD 样本（J-20 mod，不是原版库）

`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L294–326（`XJU9_KJ2000_CHI.unit.wsd` 同段）有 5 个 `TCosmeticHingeOperatorDesc`，完全是本类的 5 铰链模式：
`leftWingRoll/Roulis_G`、`rightWingRoll/Roulis_D`、`leftStabilizerPitch/Tangage_G`、`rightStabilizerPitch/Tangage_D`（共用内联 `TInfoAxeRotation (0,1,0) −180..180`）、`backStabilizerYaw/Lacet`（内联 `(0,0,1) ±180`）。`prepare_j20.py` L199–213 把 `Roulis_G/D`、`Tangage_G/D`、`Lacet` 拆成独立控制面并保留逻辑炮塔骨 `Tourelle_01→Axe_Canon_01→Canon_01`；`logs/2026-12-08-model-refinement.md` L23/L43 记录双垂尾共用 `Lacet`，**控制面转动效果尚待游戏验证**（所以本类 wing 驱动没有实机确认证据）。

### 5.6 T-34 不用本类

`Unit_T34_85M #19914` 的 295 个对象全引用 BFS：0 个本类、0 个 `TInfoAxeRotation`；模板 `#53658` 的 8 个 Operators 是 SetToPose、2 个 `TCosmeticTurretOperatorDesc #59082/#58993` 等，无 hinge。**不要拿 T-34 当铰链模板**（对照 `Unit_A10_Thunderbolt_II` 或 `Unit_F16`）。

## 6. 怎么用 / 怎么改

1. **入口**：`/unit` 下钻 `单位 → Modules['ApparenceModel'] → Depiction → carrier → TDepictionTemplate → Operators[i] → 本类 → Axis → TInfoAxeRotation`。或只读 NDF 脚本找。先在 `Operators` 里按 `OperatorId`/类定位（279 个模板 `[0]=SetToPose`；AH-1 的 `[0]` 就是 hinge）。
2. **只看不改**：注意 7/10 对象共享、轴全共享；`leftWingRoll` 等不是唯一键（`backStabilizerYaw` 重复）。
3. **只改一个单位的一个面**：克隆 hinge；若改轴/角度再克隆 `TInfoAxeRotation`；改 `OperatedBone`、`Axis.AxeRotation`、`Axis.AngleMinDegree/AngleMaxDegree`；把该模板 `Operators[i]` 的指针换成克隆体。模板是 280 模板 ↔ 280 单位 1:1，所以换模板内指针只影响该单位；但**原 hinge/轴不能动**。
4. **改外观限位**：先克隆轴（89904 被 6 个 hinge、89903 被 4 个 hinge 用）。角度写**度**（如 −10/+10；±180 是原版唯一档位）。不要改玩法。
5. **换/加骨**：`OperatedBone` 必须与 FBX/骨架节点名一致。原版/社区命名：`Tourelle_01 → Axe_Canon_01 → Canon_01`；`Roulis_G/D`（副翼）、`Tangage_G/D`（鸭翼/升降舵）、`Lacet`/`Lacet_1`/`Lacet_2`（方向舵）。FBX 根/局部基底错误会让面转错平面（社区 `prepare_j20.py`、`DATA_MODEL.md §10`）。
6. **AH-1 式炮塔**：`TTurretTwoAxisDescriptor.Tag='tourelle1'` 配 `OperatorId=tourelle1` 的 yaw hinge（Z 轴）+ `OperatorId=tourelle1axe` 的 pitch hinge（Y 轴）；`TTurretUnitDescriptor.Tag='tourelle3'` 配 `tourelle3` hinge（Y 轴）。名字不要动；TagIndex 可为 1/3 跳号。只有这 3 个先例，不要当通用替换法。
7. **不要改**玩法射界/转速/挂载/AI（`TTurret*Descriptor`、`TAirplanePhysicsConfiguration`）或 `DisabledOperators`（本类 0 次命中）。
8. **校验**：`core/unit_editor.py check` 只覆盖导入模块；外观链要在 `/unit` 或 NDF 只读脚本里查：克隆后的模板 `Operators[i]` 是否指新对象、原共享对象入度是否没变、`Axis` 是否指新轴。数据校验拦不住错骨名/错名字。

## 7. 主要坑（完整 18 条见 JSON `pitfalls`）

- **共享最重**：`77130–77133` 各 **279** 模板、`77158` **238**、`77134/77135` 各 **41**；轴 `#89904` 被 6 hinge / 1,118 项、`#89903` 被 4 hinge / 321 项用。直接改会改 238–279 架飞机。
- **不是模块、下标会骗人**：在 `TDepictionTemplate.Operators`，不在 `Modules`；`[0]` 279/280 是 SetToPose，AH-1 的 `[0]` 是 hinge。
- **角度是度**：±180.0，不是弧度；不要抄 `0.436…`。所有轴同值，无逐机档位。
- **无舱门/起落架/座舱盖用例**；只有固定翼操纵面和 AH-1 炮塔。
- **`OperatorId` 不唯一**：`backStabilizerYaw` ×3（77134+77135 同模板出现 41 次）——别 dedupe、别做字典键。
- **翼面名字没有 NDF 消费者**：5 个名字只在 OperatorId；改名字/改骨无结构报错，只能实机看。
- **`tourelle1axe` 无 Tag**：只有 2 个 Tag→hinge 实例（#55676→74641、#55677→74643）；不要补 tourelle2。
- **左右面共用同一轴、同 ±180**：反向不来自本类字段；坐标基底未定（(0,1,0) 同时给 roll 和 pitch），别当世界轴。
- **`DisabledOperators` 0 命中**：全库 5 个翼面名/本类 10 个 OperatorId 均未在 hinge 模板的描述符出现；那 14 个通用名是别的算子。
- **玩法不在本类**：`TTurret*Descriptor` 的 220°/−75..+10°/120°/s 与 ±180 不等值；`TAirplanePhysicsConfiguration` 的角行程是另一回事。
- **3 个混炮塔模板**：`Operators[1]=#77397`（turret3），hinge 在 `[2..6]`；别假设所有模板都同构。
- **LOD/选择器**：279 个用 `#58999` 6 档；AH-1 用 `#18562` 1 条 high（同 selector 也被 MI-24 Hind 等用）；不要照抄 6 档结构。
- **`#115101` 未用**：第 3 个 `TInfoAxeRotation`（X 轴）0 入边，不是样例。
- **`TwoRudderPositionY` 非判据**：6 铰链组 41 中 32 有；全库 37 有，另 5 个是 5 铰链。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| ID | 改法（一次只动一处；都先克隆再改模板指针） | 预期 / 判据 |
|---|---|---|
| **CHT-T1** | 克隆 `#77130`，`OperatorId leftWingRoll→leftWingRollX`；A-10 `#56838.Operators[1]` → 克隆 | 左副翼不再随滚转、右副翼照常 → 证明引擎按 OperatorId 名找通道；若仍动 → 名字不是键 |
| **CHT-T2** | 克隆 `#77130`，`OperatedBone Roulis_G→Roulis_G_NoSuch`；A-10 `#56838.Operators[1]` → 克隆 | 左副翼不转、其余正常、不崩溃 → 证明 OperatedBone 是骨架节点查找键 |
| **CHT-T3** | 克隆 `#77130` + `#89904`；新轴 `AngleMinDegree −5`/`AngleMaxDegree +5`；A-10 `[1]` → 克隆 | 左副翼被夹在 ±5° 内、玩法不变 → 证明度 & clamp；若原幅度 → 字段不夹紧；若 ±5 rad 量级 → 单位不是度 |
| **CHT-T4** | 克隆 `#77130` + `#89904`；`AxeRotation (0,1,0)→(1,0,0)`；A-10 `[1]` → 克隆 | 左副翼转轴明显错平面（或变化）→ 读出轴在骨骼局部还是模型坐标；记录是否穿模，别预设世界 Y |
| **CHT-T5** | 克隆 `#74642`，`OperatorId tourelle1axe→tourelle1axeX`；AH-1 `#55675.Operators[1]` → 克隆 | yaw 仍跟、pitch 停但照常开火 → 证明 `xxxaxe` 是俯仰配对名约定；若仍跟 → 另有配对机制 |
| **CHT-T6** | 克隆 `#74643`，`OperatorId tourelle3→tourelle3X`；AH-1 `#55675.Operators[2]` → 克隆 | 只有 `tourelle3` 炮座不再跟瞄准、该武器照常射击 → 证明 TTurretUnitDescriptor Tag 字符串绑定 hinge |
| **CHT-T7** | 克隆 `#77130`→C；只把 A-10 `#56838.Operators[1]` 指 C（原对象与 `#89904` 不动）；静态复算 + 进游戏 | 原 `#77130` 仍 279 模板、C 1 模板；其他 278 架不受影响 → 验证安全改法（与 T1/T2 同批） |
| **CHT-T8** | 观察：① A-10 的 mid/low LOD（`DisabledOperators` 11/14 条都不含 hinge 名）下 6 个面是否仍动；② `Unit_H5_NK #20672/#57698`：`[1]` turret operator + `[2..6]` hinge 共存 | ① 反映低模是否还有这些骨（DisabledOperators 之外的隐性失效）；② 尾炮塔照常、操纵面照常 → 两类算子共存 |
| **CHT-T9** | F-14 `#20614/#57252.Operators[5]` 是 `#77134(Lacet_1)`、`[6]` 是 `#77135(Lacet_2)`，都 `backStabilizerYaw`；克隆 `#77134` 改 `OperatorId backStabilizerYawX`，`[5]` 指克隆 | 若 Lacet_1 停、Lacet_2 仍跟 → 两个同名对象都驱动、可单侧拆；若两片一起停/都不动 → 引擎只取一个或整体处理 |

## 9. 未确认项（15 条完整见 JSON `open_questions`）

1. **翼面 5 个 OperatorId 的精确消费者**：全库无 Tag/引用，推定引擎按名驱动；是否硬编码、通道正负/左右镜像规则、是否受驾驶输入与自动驾驶驱动，未测。
2. **`AxeRotation` 坐标系**：同一 (0,1,0) 同时给 pitch（`Axe_Canon_01`、`Tangage_G/D`）和 roll（`Roulis_G/D`）；是骨骼局部、父骨还是绑定基底？左右共用同轴 ±180 时如何反向？
3. **AngleMin/Max 语义**：夹紧、wrap 还是动画范围？越界/Min>Max 行为？全库只有 ±180，没边界样本。
4. **`tourelle1axe` 的配对规则**：无 Tag；是否必须叫 `<yaw名>axe`？删/改名是否只失去俯仰？
5. **AH-1 #55677（TTurretUnitDescriptor）**：唯一 Tag→hinge 的固定炮座；单轴（Y）hinge 如何消费 90° 绕塔 + −30..+20° 俯仰的两轴瞄准？为何 TagIndex 跳 2。
6. **外观/玩法角度关系**：#55676 的 220°、−75..+10°、120°/s 与 hinge ±180 不相等；实际偏转/限位谁来定？
7. **低 LOD hinge**：280 模板的 1,675 个描述符 DisabledOperators 从未提 hinge；低模没这些骨时是否自动失效？把 hinge 名写进 DisabledOperators 能否禁用？
8. **41 个模板的同名双 `backStabilizerYaw`**：两个都驱动？同角/镜像？还是只取第一个？
9. **`OperatedBone` 拼错/找不到骨**时的表现（静默/日志/模型消失/崩溃）；低/中 LOD 的 spk 骨架是否含这些骨（spk 未解析）。
10. **自定义 OperatorId 是否可行**：新增非 5 个通道/非 Tag 的名字是否有人驱动？door/hatch 由谁驱动？
11. **`TInfoAxeRotation #115101`（X 轴、0 入边）**：为什么存在/曾属什么？不影响现有数据。
12. **左右语义**：`leftStabilizerPitch` 实际是升降舵还是鸭翼/全动尾翼（J-20 mod 用 Tangage 给鸭翼）是命名近似，NDF 判不了。
13. **物理配置与 ±180 的最终视觉幅度关系**未测；279 架固定翼与本类只是同单位间接共存，没有引用边。
14. **数据编辑**：hinge `top=False`、`TInfoAxeRotation top=True`；克隆回写时 top/TOPO 状态是否要保持未验证。
15. **舱门/舱盖/起落架**：0 个原版先例；引擎是否会用同样通道驱动这类骨未知。

## 10. 来源与复核

- **数据**：`data/reports/schema_reference.json` → `TCosmeticHingeOperatorDesc`（objects=10；`Axis`/`OperatedBone`/`OperatorId` 均 10/10）、`TInfoAxeRotation`（objects=3；`AngleMaxDegree`/`AngleMinDegree`/`AxeRotation` 均 3/3，样本 ±180.0）；`data/ndf/everything.ndfbin` 只读全量重算（`core/ndf.py` + `core/ndf_explore.Model`；126,019 对象 / 375 类）：10 对象、1,439 入边、280 模板、280 单位、轴 4+6 入边、`#115101` 0 入边、DisabledOperators 0 命中、T-34 BFS 0 命中。
- **旧浅层**：`docs/modules/03-visual.md` §TDepictionTemplate（Operators：2,606 模板 / 14,168 项 / 16 类）、§TDepictionDescriptor（DisabledOperators）；`docs/modules/00-overview.md` §2（T-34 链）、§3（共享常态）。
- **深档**：`data/modules/deep/TDepictionTemplate.json` + `docs/modules/deep/TDepictionTemplate.md`（196 operator 对象 / 16 类；Hinge 1,439）；`docs/modules/deep/TCosmeticTurretOperatorDesc.{json,md}`（1,873/1,874 双轴对 turret operator；AH-1 例外 `#74641`/`#74643`；`tourelleNaxe`）；`TTurretTwoAxisDescriptor.{json,md}`（1,874 座，1 例外）；`TTurretUnitDescriptor.{json,md}`（807 个，1 命中）；`TDepictionDescriptor.{json,md}`；`TApparenceModelModuleDescriptor.md`（入口链）。
- **手册/语法**：`docs/UNIT_AUTHORING_GUIDE.md` §3.7、§4.1–4.5；`docs/NDF_DATA_GRAMMAR.md` §1（TableString / ObjectReference / Vector / Float32）、§5；`docs/UNIT_SCHEMA.md` L403（`TCosmeticHingeOperatorDesc | 10 | 3 | Axis, OperatedBone, OperatorId`）、L460（`TInfoAxeRotation | 3 | 3 | ...`）；`docs/modules/04-move-sense.md`（279 固定翼；`TAirplanePhysicsConfiguration` 的 Aileron/Elevator/RudderAngularRangeInDeg）。
- **社区（archive）**：
  - `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` L39（查过：只讲 Animation binding `FileName`，**无 hinge/operator 字段**）；同目录 `mounts-loadouts.md` L38–42 §Cosmetic rotation（只讲 `TCosmeticTurretOperatorDesc` 的 ZAxisNode/YAxisNode 与 visual traverse 概念）。
  - `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L266–273 §10（本类 10 个；`OperatedBone "Tourelle_01"`/`"Axe_Canon_01"`，「由 Tag 驱动炮塔/火炮俯仰」——只覆盖 AH-1 炮塔用法；骨骼命名硬约束）。
  - `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L294–326 与 `XJU9_KJ2000_CHI.unit.wsd` L294–326（5 个 hinge 的 WSD 实例）。
  - `archive/research/rd_mod-src/development/tools/model_probe/prepare_j20.py` L199–213（拆 Roulis/Tangage/Lacet + 保留逻辑炮塔骨）；`development/logs/2026-12-08-model-refinement.md` L23、L43（双垂尾共用 Lacet，转动效果**待游戏验证**）。
  - `archive/shelved/reverse_engineering/re_rtti.txt` L15538–15541、L15573（`TInfoAxeRotation`、`TCosmeticHingeOperatorDesc`、`TCosmeticHingeOperator` 运行时类、`TProperty<...TInfoAxeRotation>`、`TPropertyFastAndDumbReadWriteField<refptr<VTInfoAxeRotation>>`）。
  - `archive/shelved/bigmek_data/schema/component_audit.json` `/classes/147`、`/details/TCosmeticHingeOperatorDesc`（zh_class「装饰铰链操作符」；count 10；documented_props 0）；`class_schema.json` L221。
  - `web_search` 2026-12-21（`TCosmeticHingeOperatorDesc`、`Wargame Red Dragon modding hinge operator`、`leftWingRoll backStabilizerYaw Wargame`）：无有效公开 schema/教程；读过 TK3600 Wargame-Red-Dragon modding wiki cheat sheet，无 hinge 内容。社区依据取本仓库 archive 的 Toolkit / rd_mod 文档与 WSD。
- **实验**：全部 `not_run`（规格见 §8 与 JSON `tests`）；本档案没有改 NDF、没有启动游戏。
- **可复算**：临时只读脚本（`%TEMP%`，不写入仓库）：对象表/入边/出边、模板→单位 BFS、字符串递归扫描、Tag 对账、DisabledOperators 扫描、T-34 BFS。关键数：10 对象 / 1,439 入边 / 280 模板 / 280 单位 / 轴 89903×4、89904×6 / 1,675 描述符 0 hinge 命中 / 279 固定翼 100% / 1 直升机。
