# TTurretUnitDescriptor · 炮塔表 · 无炮塔/固定炮座（深度档案）

| 项 | 值 |
|---|---|
| 类名 | `TTurretUnitDescriptor`（单位炮塔描述符；`docs/modules/deep_state.json` 的编辑别名“炮塔表 · 无炮塔”） |
| 规模 | **807** 个实例（id 47539–113436）；**10** 个声明属性，全部被使用；无未声明属性 |
| 状态 | `needs_test`（档案完成；8 条实验规格 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（实例/属性/引用/共享/单位分布/命名后缀 100% 数据重算）；“引擎具体什么时候读哪个字段”的部分按工具书+数据推断并标“推测” |
| 档案 JSON | `data/modules/deep/TTurretUnitDescriptor.json` |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-turretunit` · 2026-12-21 |

> 注：本子 Agent 的 team task 板里查不到 `deep-375`（`team_task_list` 为空、`team_task_get` 返回 not found）；按派工消息给出的 tree/task id 记在这里，未改动任何共享状态/其他文件。

## 0. 一句话

**没有独立转速的固定炮座**：定义“一台战斗站挂哪些武器、水平射界 / 俯仰限位、外观标签、特效槽数”，但不给 `VitesseRotation`，也不给待机扫视。绝大多数是**飞机上的固定机炮/导弹挂架**（A-10 的 `#56839` 机炮、`#56840` Maverick 就是它），另一些是直升机挂架、导弹发射车和少数舰载机。**T-34 不使用本类**（它的两座炮塔都是 `TTurretTwoAxisDescriptor`）。

## 1. 它是什么、引擎何时用它

`TWeaponManagerModuleDescriptor.TurretDescriptorList[]` 的四种元素之一（807 座、421 个管理器；每个管理器 1–3 座本类炮座；421/2204 个单位含本类）。单位 → `WeaponManager` 的 TModuleSelector → `.Default` → 管理器 → `TurretDescriptorList[i]` → 本类对象。

- **没有独立瞄准驱动**：不声明 `VitesseRotation`（双轴的水平转速）、`AngleRotationBase`（弧心）、`AngleRotationBasePitch`（俯仰基准）、`UnitIdleManagerDescriptor`（待机扫视）。它只有 `AngleRotationMax`（水平射界）与 `AngleRotationMinPitch/MaxPitch`（绝对俯仰），因此这类武器只能指向整机/车体朝向附近——目标在弧外时靠 unit/hull 转向带进来。421/421 个使用单位 `ManageUnitOrientation=True`（全库 1832/2204 True、372 未写、0 False），但该字段的语义有一处文档冲突（见 §9）。
- **挂武器**：`MountedWeaponDescriptorList`（776 座 1 项、31 座 2 项；共 838 条 → 838 个不同 `TMountedWeaponDescriptor`，**0 共享**）。伤害/射程/射速在 `TAmmunition`；备弹池走挂载 `SalvoStockIndex` → 管理器 `Salves[29]`。本类不存这些数值。
- **固定翼专属开关**：`OwnerTurnHisChassisVerticallyToAttack=True` 只出现在全部 262 架“使用本类的固定翼”上（576 座，F7 247 + F12 15）；159 个非固定翼使用单位（含 121 架 F11 直升机、8 架 F12 舰载直升机、21 个 F10、8 个 F8、1 个 F9）的 231 座 **全部不写**。工具书：`Requests chassis-based vertical aiming for the fixed-turret behavior`。rd_mod 的 F-117 数据链改型把它从 True 改 False 并放开俯仰 ±90°，因为投弹不应要求飞机朝地面坐标俯仰。
- **连发命中链**：273 座写 `TargetPositionPhysicalPropertyName=TargetPositionTurret{n}` 与 `FlyingTimeAndHitPhysicalPropertyName=FlyingTimeAndHit{n}`（n=TagIndex）。**这 273 座恰好就是“全部挂载 TirContinu=True + 动作类型 tir_c”的 273 座**（其余 534 座全是 tir / TirContinu 缺省）；这对名字由 `TFiringHappening` 同名消费（A-10 `['weapon_effet_tag1','tir_c','1']` → #77142 → TFiringHappening #91316 的 `TargetPositionTurret1` / `FlyingTimeAndHit1`）。
- **外观**：`NbFX` = 开火 FX 槽数，**807/807 等于该座挂载 EffectTag 在单位外观 Actions 里对应的最大槽号**。`Tag` = `tourelle1/2/3`，与 `TagIndex` 100% 一致；但与双轴炮塔不同，**806/807 的 Tag 在单位外观模板 Operators 里找不到同名 OperatorId**（唯一例外 AH-1 Cobra Sidewinder #55677 → 铰链算子 #74643）。所以本类基本不是“外观旋转算子绑定入口”。

```text
Unit_A10_Thunderbolt_II #20557 (TUniteAuSolDescriptor, F7)
  → Modules["WeaponManager"] TModuleSelector #32300.Default
    → TWeaponManagerModuleDescriptor #45197
        ├ TurretDescriptorList[0] → TTurretUnitDescriptor #56839  (tourelle1/1, NbFX1, 16°, −5..+8°, OwnerTurn, TF 对)
        │    ├ MountedWeaponDescriptorList[0] → #77143 → Ammunition #91317 (GAU-8 AP)
        │    └ MountedWeaponDescriptorList[1] → #77144 → Ammunition #91318 (GAU-8 HE)
        ├ TurretDescriptorList[1] → TTurretUnitDescriptor #56840  (tourelle2/2, NbFX2, 80°, −30..+30°, OwnerTurn)
        │    └ MountedWeaponDescriptorList[0] → #77145 → Ammunition #91319 (AGM-65B Maverick)
        └ Salves [3,-1,3,-1,…] / SalvoIsMainSalvo [F,F,T,F]
```

### 与兄弟类的边界（同放在 `TurretDescriptorList` 里）

| 类 | 实例 | 有转速 `VitesseRotation`? | `Tag`→外观 operator? | `OwnerTurn...` | 用途 |
|---|---:|---|---|---|---|
| **`TTurretUnitDescriptor`** | 807 | ❌ | 仅 1/807 命中（AH-1 铰链） | ✅（576 座，全是固定翼） | 固定炮座/挂架：飞机机炮、导弹发射架、部分车/直升机 |
| `TTurretTwoAxisDescriptor` | 1874 | ✅ | 1874/1874 命中 | ❌（字段不声明） | 能自己水平转 + 俯仰的炮塔 |
| `TTurretInfanterieDescriptor` | 744 | ❌ | 无 Tag/无角度 | ❌ | 步兵班武器组容器 |
| `TTurretBombardierDescriptor` | 94 | ❌ | 有 Tag（不在本档范围） | ❌ | 曲射/投弹 |

> 入边只有 `TWeaponManagerModuleDescriptor.TurretDescriptorList`：807 条、807 个不同炮座各 1 次、**0 共享**、无别的类引用。421 个管理器组合：**282 个纯本类**（591 座）、64 个 TwoAxis+本类（167 塔/101 本类）、74 个 Bombardier+本类（190/114）、1 个三类混用（3/1，IL-102）。这些管理器的总炮座数 1:85 / 2:142 / 3:194。

## 2. 字段全表（10 个声明属性）

> 填充数/分布为 2026-12-21 用 `core/ndf.py` 对 `data/ndf/everything.ndfbin` 逐实例重算；prop id = 878–884、900–901、904。
> **角度全是弧度**（° = rad × 180/π）；工具书：`dedicated turret angles and angular speeds: degrees = radians * 180 / pi`。

| # | 属性 | 类型 | 填充 | 含义（★=本轮重点核实） | 典型值 / 范围 |
|---:|---|---|---:|---|---|
| 1 | **`MountedWeaponDescriptorList`** | List\<ObjectReference\> | 807 | ★ 挂载列表（→TMountedWeaponDescriptor）；数组顺序推测是武器槽顺序；**0 共享** | 1:776、2:31；共 838 条→838 个不同挂载。A-10 #56839=[#77143,#77144]、#56840=[#77145] |
| 2 | **`AngleRotationMax`** | Float32 | 807 | ★ 水平射界（rad）；工具书称 **Total gameplay traverse arc**。本类无外观算子可对账→总弧/半角未实测 | 16°=304、80°=289、90°=109、20°=88、120°=12、10°=3、5°=2；范围 0.087266–2.094395 rad。A-10 #56839=0.279253(16°)、#56840=1.396263(80°) |
| 3 | **`AngleRotationMaxPitch`** | Float32 | 807 | 最大仰角（rad，绝对上限） | 30°=289、8°=274、20°=178、10°=35、60°=31；范围 +8°..+60°。A-10 #56839=+8°、#56840=+30° |
| 4 | **`AngleRotationMinPitch`** | Float32 | 807 | 最小俯仰/最大俯角（rad，绝对下限，负值） | −30°=399、−5°=243、−15°=87、−20°=32、−8°=31、−60°=12、−10°=3；范围 −60°..−5°。A-10 #56839=−5°、#56840=−30° |
| 5 | **`NbFX`** | Int32 | 807 | ★ 开火特效槽数（“Number of existing muzzle/effect positions used”），不是挂载数 | 1:270、2:421、3:1、4:83、6:4、8:27、10:1。A-10 #56839=1（2 挂载）、#56840=2；AH-64 #55741=8；Tigre #56545=8 |
| 6 | **`Tag`** | TableString | 807 | ★ 炮塔标签字符串。本类只有 tourelle1/2/3 = “tourelle”+TagIndex。**不是**外观 operator 的可靠入口（806/807 无同名 OperatorId） | tourelle1=316、tourelle2=253、tourelle3=238；后缀==TagIndex 807/807 |
| 7 | **`TagIndex`** | UInt32 | 807 | ★ 炮塔 1 基编号；=Tag 后缀 807/807；=TF 名后缀 273/273；同管理器唯一；**≠列表下标** | 1:316、2:253、3:238；101/807 ≠ 下标+1（81 单位）；单炮座管理器也有 2（36）或 3（14）。F-117 #57248 唯一炮座 TagIndex=2 |
| 8 | `OwnerTurnHisChassisVerticallyToAttack` | Bool | 576 | ★ 请求底盘（固定翼机身）垂直瞄准。只由固定翼写，全部 True | 576/807；全部固定翼 262 架（576 座）写；159 个非固定翼 231 座 0 写；无 False。A-10 #56839/#56840=True；Kiowa #56490 未写 |
| 9 | `TargetPositionPhysicalPropertyName` | TableString | 273 | ★ 目标点物理属性名，与下项成对；值 `TargetPositionTurret{n}`，n=TagIndex；只出现在 tir_c 连发炮座 | 273/807：Turret1=261、Turret3=11、Turret2=1。A-10 #56839=TargetPositionTurret1；#56840 无 |
| 10 | `FlyingTimeAndHitPhysicalPropertyName` | TableString | 273 | ★ 飞行时间/命中物理属性名，与上项成对；值 `FlyingTimeAndHit{n}` | 273/807：1=261、3=11、2=1。A-10 #56839=FlyingTimeAndHit1 |

**属性组合只有 4 种**（基础 7 项 = NbFX / MountedWeaponDescriptorList / Tag / TagIndex / AngleRotationMax / AngleRotationMinPitch / AngleRotationMaxPitch）：基础 7 项 196 座；+Owner 338；+TF 对 35；+Owner+TF 对 238。没有单边 TF（35/35、238/238 成对）、没有未声明属性。

### 2.1 重点核实结论

#### A. 角色不是“无炮塔战车”，而是“没有独立转速的固定炮座”——807 座几乎全在航空器上

**单位分布（使用本类的单位 / 该 Factory 全部 `TUniteAuSolDescriptor`）**：

| Factory | 含义 | 使用本类的单位 | 全部单位 | 本类炮座 |
|---|---|---:|---:|---:|
| 7 | 空军（固定翼） | **247** | 264 | **538** |
| 11 | 直升机 | **121** | 167 | **183** |
| 12 | 海军（含 15 舰载固定翼 + 8 舰载直升机） | **23** | 65 | **46** |
| 10 | 侦察（含 OH-58 等） | 21 | 243 | 30 |
| 8 | 车辆 | 8 | 398 | 9 |
| 9 | 坦克 | 1 | 232 | 1 |
| 3 / 6 / 13 | 后勤 / 步兵 / 支援 | 0 | 218 / 294 / 323 | 0 |

→ 全是固定翼的 262 架 + 直升机/侦察/车辆的固定挂架；**步兵/后勤/支援 0 个**。典型：
- 固定翼：A-10 `#56839`、`#56840`；Su-25T `#58662–#58664`；F-15E `#20619`（Unit+Unit+Bombardier）。
- 直升机：OH58C Kiowa `#56490`；AH-64 `#55741/#55742`；Tigre `#56543–#56545`。
- 车辆：AMX-10P Milan `#47539`；BOV Raketas `#48070/#48071`；Raketenjagdpanzer_1 `#52778`；BVP M80A `#48310`；T-55AI Igman `#53685`。
- **反例**：SU-100 `#19826`、ASU-85 `#18712`、Strv 103B `#18911`、FV102 Striker `#19002`、SU-122-54 `#19827` 的炮塔全部是 **`TTurretTwoAxisDescriptor`**（受限 15°/5°，有 VitesseRotation）。`docs/NDF_WEAPONS.md` 把它们放在“无炮塔/固定炮单位”段落是外观描述，**不是 class 归属**。

#### B. `AngleRotationMax`：弧度、本类只有 7 档（5/10/16/20/80/90/120°）

16°=304、80°=289、90°=109、20°=88、120°=12、10°=3、5°=2（0.087266–2.094395 rad）。
- 固定翼：16°（机炮/30mm 类）259 + 80°（导弹架）267 + 120° 10 + 10° 2 = 538。
- 直升机：20° 75 + 90° 84 + 16° 22 + 5° 2 = 183。

工具书 `mounts-loadouts.md` 的 Turret gameplay limits 表把 `AngleRotationMax` 列为 **"Total gameplay traverse arc"**，`AngleRotationMinPitch, AngleRotationMaxPitch` = Lower/upper pitch limits，`OwnerTurn...` = "Requests chassis-based vertical aiming for the fixed-turret behavior"，`NbFX` = "Number of existing muzzle/effect positions used"；同页的公式 `eligible = abs(1.1 * wrappedBearingFromBase) < AngleRotationMax / 2` 明写是“**ordinary restricted two-axis turrets**”。**本类没有一件外观算子带 MinZ/MaxZ/MaxY/MinY 限位（因为 Tag 通常找不到 operator），所以“总弧而非半角”在本类无法用数据内证**；按同名字段的工具书语义暂按总弧理解，实验 TTU-E2 检验（若要 30° 总弧写 0.523599，不是 30）。
- 弧度换算：16°→0.279253，80°→1.396263，90°→1.570796，120°→2.094395，5°→0.087266，10°→0.174533。
- 俯仰全填、无缺省：Min −60..−5°（−30 399、−5 243、−15 87、−20 32、−8 31、−60 12、−10 3）；Max 8..60°（30 289、8 274、20 178、10 35、60 31）。
- 常见三元组 `(Max, MinPitch, MaxPitch)`：`(80,−30,+30) 289`、`(16,−5,+8) 243`、`(90,−30,+20) 90`、`(20,−15,+20) 87`、`(16,−8,+8) 31`、`(16,−20,+10) 30`、`(90,−30,+60) 19`、`(120,−60,+60) 12`、`(10,−10,+10) 3`、`(5,−20,+10) 2`、`(20,−30,+20) 1`。

#### C. `OwnerTurnHisChassisVerticallyToAttack`：固定翼专属，原版 576 个写出全 True

- 写出 576/807，**全部 True**；未写 231。没有 False。
- **按单位**：F7 247 + F12 15 = **262 架固定翼全部写**（538+38 = 576 座）；其余 159 个使用单位（F11 121、F12 8、F10 21、F8 8、F9 1）的 231 座**全部不写**。无“单位内一部分写一部分不写”。
- 工具书：`Requests chassis-based vertical aiming for the fixed-turret behavior`（固定炮座请求用底盘做垂直瞄准）。
- rd_mod 的 F-117 数据链改型（`datalink/build_data.py` L120–127、`datalink_revision/build_data.py` L22–28、日志 2026-12-10 L42）：把 F-117 的 Unit 投弹炮座（克隆自 `#57248` 这类模板）的 `OwnerTurnHisChassisVerticallyToAttack` 改 **False**，并把 `AngleRotationMinPitch/MaxPitch` 放到 ±90°；注释大意（按语义重述）：投下的炸弹不应要求战机的导弹挂架为了对准地面坐标而俯仰飞机，应保持其水平包线。 → 说明它为 True 时飞机会以机身俯仰来对准目标；投弹不需要这种俯仰。
- 因此：**固定翼模板保留 True**；直升机/车辆模板不要补（原版 0 例）；要关闭就**删字段**，不要写 False（原库 0 个 False；False 是否等价未测）。不要在 TTurretTwoAxisDescriptor 上写这个字段（它不声明）。

#### D. `Tag` / `TagIndex`：本类 `Tag` 基本不绑外观算子（与双轴 1874/1874 相反！）

这是本轮最重要的更正（旧 `01-weapons.md` / `DATA_MODEL.md` 把双轴的结论套到了本类）：

- 递归检查 **421 个使用单位的 ApparenceModel → Depiction → TDepictionTemplate** 主模板及全部 `SubDepictions → Depiction` 模板里的全部 `Operators`：**只有 1/807** 的 `Tag` 能找到同名 `OperatorId`。
  - 唯一命中：`Unit_AH1_Cobra_Sidewinder #20305`（manager #43789）的 `#55677`（`Tag='tourelle3'`）→ `TCosmeticHingeOperatorDesc #74643`（`OperatorId='tourelle3'`, `OperatedBone='Tourelle_03'`）。同单位 #55676 是 TwoAxis（tourelle1→#74641 铰链算子）。
  - 其余 806 座的 Tag 不在任何 OperatorId 里（如 A-10 #56839 的 tourelle1：模板 #56838 的 Operators 是 1 个 SetToPose + 5 个机翼/尾翼铰链 + 1 个音效算子，没有任何 tourelle*）。对照组：TTurretTwoAxisDescriptor 1874/1874 命中。
- **所以不要**：为改本类射界/外观去克隆 `TCosmeticTurretOperatorDesc`，或期待改 Tag 等于换转轴/限位。本类没有与 `AngleRotation*` 对应的外观角度字段可对账。
- `Tag` 与 `TagIndex` 仍 100% 成对：Tag='tourelle'+TagIndex 807/807；同一 manager 内 TagIndex（混四类炮塔）没有任何重复；**TagIndex 不是 TurretDescriptorList 下标**：101/807 座（81 管理器/81 单位）≠ 下标+1；单炮座管理器也有 TagIndex=2（36 个）或 3（14 个）。例子：F-117 #57248 唯一炮座在列表[0]，但 TagIndex=2；T-55AI Igman #53685 在列表[1] 但 TagIndex=3；IL-102 `[Unit #57744(1), Bombardier #57745(2), TwoAxis #57746(3)]` 恰按 TagIndex 排，但不是通例。
- `TagIndex` 的软绑定：TF 属性名后缀 273/273；也是 `TMissileCarriageWeaponInfo.WeaponIndex` 对齐的槽号（跨类深档 711/711；A-10 的 Maverick W2=2 ↔ #56840 TagIndex=2）。

#### E. TF 物理属性名：273 座，精确等于 `TirContinu=True` + `tir_c` 动作的连发炮座

- `TargetPositionPhysicalPropertyName` / `FlyingTimeAndHitPhysicalPropertyName` 各 273/807，**成对 273/273（0 单边）**，值 `TargetPositionTurret{n}` / `FlyingTimeAndHit{n}`，n=TagIndex 273/273。分布：Turret1 261、Turret3 11、Turret2 1（`Unit_MH60_DAP_US #20415` 的 `#56169`，TagIndex=2）。
- 与挂载/动作的 **100% 相关**：
  - 273 座有 TF 的 → 其全部挂载 `TirContinu=True`（302 条挂载），EffectTag 在单位外观 Actions 里**只有 tir_c 动作**（273/273）。
  - 534 座无 TF 的 → 挂载全部无 `TirContinu`，Actions 只有 tir 动作（534/534）。
  - 本类全部 807 座：534 座 tir、273 座 tir_c（无混合动作类型）。
- `TFiringHappening`（161 个实例）全部带这对值（Turret1..14 分布），全部只能从 `weapon_effet_*` 的 `tir_c` 动作子树到达（见 TTurretTwoAxisDescriptor 深档的 1695 键结果；本轮对 A-10 验证：`['weapon_effet_tag1','tir_c','1']` → `TCompositeHappening #77142` → `TFiringHappening #91316`，`TargetPositionTurret1` / `FlyingTimeAndHit1`，`WaitBetweenShot=0.005`）。
- 意义：这对名不是随手写的字段；它们把炮座的“目标点/飞行时间物理属性”接到 TFiringHappening 的同名参数上，属于**连发武器命中链**。给 tir（非连续）炮座硬加没有对应的 TFiringHappening 可配（推测无效）；给 tir_c 炮座删名会不会坏需 TTU-E5。

#### F. `NbFX` = 该座 FX 槽数（不是挂载数），逐座对账 807/807

- 分布：1:270、2:421、3:1、4:83、6:4、8:27、10:1；范围 1–10（旧档只写了 1/2/4/8，漏 3:1、6:4、10:1）。
- 每座炮座用自己挂载的 `EffectTag` 去匹配单位外观模板 Actions 的 3 项键 `[EffectTag, 'tir'|'tir_c', 槽号]`：**该座涉及的最大槽号 == NbFX，807/807**；没有超界、没有缺槽。282 个纯本类管理器的“模板 max 槽号 == max NbFX”也 282/282。
- 与挂载数无关：(挂载数, NbFX) 频率 `(1,1)246、(2,1)24、(1,2)416、(2,2)5、(2,3)1、(1,4)82、(2,4)1、(1,6)4、(1,8)27、(1,10)1`。A-10 #56839 有 2 个挂载但 NbFX=1（tag1/tag2 都映射到槽1）；AH-64 #55741 只有 1 个挂载但 NbFX=8。
- 工具书：Number of existing muzzle/effect positions used。改大/改小的失败模式未测（见 TTU-E6）。

#### G. 引用与共享

- 入边仅 `TWeaponManagerModuleDescriptor.TurretDescriptorList`（807 条 → 807 个不同本类对象、每个 1 次）；421 个管理器 ↔ 421 个单位 1:1；0 共享。
- 出边仅 `MountedWeaponDescriptorList`：838 条 → 838 个不同 `TMountedWeaponDescriptor`（每个 1 次，0 共享；全库对这批挂载只有这 838 条引用）。
- 挂载级（838 条）：`TirEnMouvement=True` 825/838；`TirContinu=True` 302/838；`AnimateOnlyOneSoldier=True` 497/838；`SalvoStockIndex` 写了 462（1:77、2:223、3:162），未写 376；`Ammunition` 838 条 → **270** 个不同 `TAmmunition`（共享最热 `#91538` 41 条挂载、`#91462` 40、`#90326` 31、`#92674` 27）→ 改弹药一定要克隆。

## 3. 引用关系（本类在所有对象中的位置）

- **入边（谁引用本类）**：全库 ObjectReference 递归扫描：仅 `TWeaponManagerModuleDescriptor.TurretDescriptorList`，807 条、807 个不同目标、each 1 次、0 共享、无其它类。421 个管理器/421 个单位（2204 个 `TUniteAuSolDescriptor` 的 19.1%）。管理器组合：282 纯本类；74 Bombardier+本类；64 TwoAxis+本类；1 三者混（IL-102 #20678）。
- **出边（本类引用谁）**：仅 `MountedWeaponDescriptorList` → `TMountedWeaponDescriptor` 838 条 / 838 个不同对象。
- **软绑定（非 ObjectReference）**：`Tag`/`TagIndex`（字符串/编号）；`TargetPosition.../FlyingTime...` → `TFiringHappening` 同名字段；`EffectTag`（挂在挂载上）+ 槽号 ↔ 外观 Actions；`TagIndex` ↔ `TMissileCarriageWeaponInfo.WeaponIndex`。
- **没有** `UnitIdleManagerDescriptor`（无待机扫视），没有 `AngleRotationBase/BasePitch`；无任何 `ObjectReference` 以外的字段指到本类之外。

### 421 个管理器里的混编（manager 组成）

| 组成 | 管理器 | 其中全部炮塔数 | 其中本类炮座 |
|---|---:|---:|---:|
| 仅 TTurretUnit | 282 | 591 | 591 |
| TTurretTwoAxis + TTurretUnit | 64 | 167 | 101 |
| TTurretBombardier + TTurretUnit | 74 | 190 | 114 |
| Bombardier + TwoAxis + TTurretUnit | 1 | 3 | 1 |
| **合计** | **421** | **951** | **807** |

每管理器本类炮座数：1:147、2:162、3:112。全部 421 个管理器总炮座 1:85、2:142、3:194。

## 4. T-34 与具体实例链

### T-34：不用本类

`Unit_T34_85M #19914` → `Modules["WeaponManager"]` 的 selector `#28612` → `.Default` `TWeaponManagerModuleDescriptor #41579`（`_ShortDatabaseName='WeaponDescriptor_Unit_T34_85M'`）→ `TurretDescriptorList=[#53659, #53660]`，**两座都是 `TTurretTwoAxisDescriptor`**：`#53659` tourelle1/1、360°、−10..+25°、VitesseRotation 0.523599；`#53660` tourelle2/2、360°、−10..+45°、VitesseRotation 2.617994。T-34 的 3 个挂载 `#70663/#70664/#70665` 与 3 份弹药都不在本类下。要在 `/unit` 里看到本类，请从 A-10（#20557）或下面任一单位进入；**T-34 的 WeaponManager 页只会看到双轴炮塔**。

### 具体样本（全部从 `everything.ndfbin` 直接读出）

| 单位（id, Factory） | manager | 本类炮座（Tag/TagIndex、角度、NbFX、OwnerTurn、TF） | 挂载 → 弹药 |
|---|---|---|---|
| `Unit_A10_Thunderbolt_II` #20557, F7 | #45197 | **#56839**（tourelle1/1、16°、−5..+8°、NbFX1、OwnerTurn=T、TF=1）；**#56840**（tourelle2/2、80°、−30..+30°、NbFX2、OwnerTurn=T、无 TF） | #56839→[#77143→#91317 GAU-8 AP, #77144→#91318 GAU-8 HE]；#56840→#77145→#91319 AGM-65B Maverick（SalvoStockIndex=2） |
| `Unit_OH58C_Kiowa` #20481, F10 | #44784 | **#56490**（tourelle1/1、16°、−20..+10°、NbFX1、无 OwnerTurn、TF=1） | #76399→#84927 |
| `Unit_Raketenjagdpanzer_1` #19731, F8 | #40622 | **#52778**（tourelle1/1、90°、−30..+20°、NbFX1、无 OwnerTurn、无 TF）；同管理器还有 TwoAxis #52779（tourelle2/2） | #69100→#87043 |
| `Unit_AMX_10_P_Milan` #18668, F8 | #34705 | **#47539**（tourelle2/2、列表[1]、90°、−30..+20°、NbFX1）；列表[0] 是 TwoAxis #47538（tourelle1/1） | #59425→#81483（SalvoStockIndex=1） |
| `Unit_BOV_Raketas` #18777, F8 | #35368 | **#48070**（tourelle1/1）、**#48071**（tourelle2/2），两座均 20°、−15..+20°、NbFX1、无 OwnerTurn、无 TF | #60485→#82126、#60486→#82127 |
| `Unit_T55AI_Igman` #19919, F9 | #41605 | **#53685**（tourelle3/3、列表[1]、90°、−30..+20°、NbFX1、无 OwnerTurn、无 TF）；列表=[TwoAxis #53684(1), #53685(3), TwoAxis #53686(2)] → TagIndex 非顺序 | #70715→#82417（SalvoStockIndex=1） |
| `Unit_F117_Nighthawk` #20613, F7 | #45638 | **#57248**（tourelle2/2、唯一炮座列表[0]、80°、−30..+30°、NbFX2、OwnerTurn=T、无 TF） | #77938→#91867（SalvoStockIndex=2） |
| `Unit_AH64_Apache` #20315, F11 | #43853 | **#55741**（tourelle2/2、20°、−15..+20°、NbFX8）；**#55742**（tourelle3/3、90°、−30..+20°、NbFX2）；#55740 是 TwoAxis（tourelle1/1） | #55741→#74772→#89861；#55742→#74773→#89966 |
| `Unit_AH1_Cobra_Sidewinder` #20305, F11 | #43789 | **#55677**（tourelle3/3、90°、−30..+20°、NbFX2、无 OwnerTurn）；#55676 是 TwoAxis（tourelle1/1）。**#55677 是全库唯一 Tag→Operator 命中**：#74643 TCosmeticHingeOperatorDesc（OperatedBone Tourelle_03） | #55677→#74646→#89905 |

其它：`Unit_Su25T_Frogfoot #20802` 三座全是本类（`#58662–#58664`，tag 1/2/3，16°/80°/80°）；`Unit_IL_102_URSS #20678` 是三类炮塔混用（#57744 本类 / #57745 Bombardier / #57746 TwoAxis）；`Unit_A5_Nanchang_NK #20565` 等 F12 的 15 架舰载固定翼全写 OwnerTurn。

## 5. 在 /unit 对象页与拼装里怎么用

**查看路径**：单位 → `Modules['WeaponManager']`（TModuleSelector）→ `.Default`（TWeaponManagerModuleDescriptor）→ `TurretDescriptorList[i]` → 本类对象页。子模块区只有 `MountedWeaponDescriptorList`（每个挂载再点进 `Ammunition`→TAmmunition）。**没有** `UnitIdleManagerDescriptor` 子模块。给本类“接引用”时只有挂载列表有意义。

**模板选择（按对象类型）**

| 用途 | 模板（炮座 id） | 关键数值 | 备注 |
|---|---|---|---|
| 固定翼机炮（通用） | A-10 `#56839` | 16°、−5..+8°、NbFX1、2 挂载、OwnerTurn=T、TF 对 | 挂载 #77143/#77144 → GAU-8 AP/HE |
| 固定翼导弹架 | A-10 `#56840` | 80°、±30°、NbFX2、1 挂载、OwnerTurn=T、无 TF | #77145 → AGM-65B；SalvoStockIndex=2 |
| 直升机机炮 | Kiowa `#56490` | 16°、−20..+10°、NbFX1、无 OwnerTurn、TF 对 | 1 挂载 #76399→#84927 |
| 直升机火箭/导弹（多槽） | AH-64 `#55741` / `#55742` | 20°、−15..+20°、NbFX8 / 90°、−30..+20°、NbFX2 | 混在 TwoAxis #55740 旁边，正好演示混编 |
| 地面反坦克导弹 | Raketenjagdpanzer `#52778` / AMX-10P `#47539` / BOV `#48070` | 90°/90°/20°，无 OwnerTurn、无 TF、NbFX1 | AMX-10P #47539 是列表[1] TagIndex=2 |
| 投弹/轰炸（参考） | F-117 `#57248` | 80°、±30°、NbFX2、OwnerTurn=T | 数据链改型把它改 ±90° + OwnerTurn=False |

**拼装步骤**

1. 克隆炮座（不要直接改原对象）。**逐个克隆** `MountedWeaponDescriptorList` 里要沿用的 `TMountedWeaponDescriptor`（838 个原生挂载 0 共享）。
2. 克隆挂载后改 `Ammunition`（伤害/射程/射速在 TAmmunition；它被 270 个本类挂载共享地引用，改原弹药会波及别处，必须先克隆弹药并改挂载引用）与 `EffectTag`（必须对应外观 Actions 的键）。
3. 把克隆的挂载引用放回 `MountedWeaponDescriptorList`；按需设 `SalvoStockIndex`（0 可省略）并在管理器 `Salves[29]` 对应格给弹；`SalvoStockIndex_ForInterface` 可设 1–3 或 -1。
4. 角度写弧度（见 §2.1B）；`Tag`/`TagIndex` 成对保留（改 TagIndex 时同步 TF 名后缀和 MissileCarriage WeaponIndex）。常规无需改外观 operator（本类通常没有）。
5. `OwnerTurnHisChassisVerticallyToAttack`：固定翼模板保留 True；直升机/地面不要补。要关闭时删字段，别写 False。
6. 只在挂载为 `TirContinu=True` + `tir_c` 动作时写 `TargetPosition.../FlyingTime...` 对（值后缀=TagIndex），并保证单位外观里确有同名的 TFiringHappening（照模板整链克隆最稳）。
7. `NbFX` 照模板 Actions 的槽号上限 / 模型 FX 槽写，不要按挂载数写。
8. 不要往本类加 `VitesseRotation` / `AngleRotationBase` / `AngleRotationBasePitch` / `UnitIdleManagerDescriptor`——它们是别的类（主要是双轴）的字段，本库 rd_mod 实测写 VitesseRotation 被构建器以“未注册字段”拒绝。
9. 替换炮座后重新接回管理器的 `TurretDescriptorList`（编辑器“添加引用”/“替换引用”）；管理器本身也克隆（避免共享）；Salves 的 29 位不能缩、`SalvoIsMainSalvo` 的 4 位照旧。

## 6. 坑（Pitfalls）

1. **不是“所有无炮塔/固定战斗室车”**：SU-100 #19826、ASU-85 #18712、Strv 103B #18911、FV102 Striker #19002、SU-122-54 #19827 的炮塔是 **TTurretTwoAxisDescriptor**（15°/5° 受限弧，有 VitesseRotation）。本类集中在航空器（F7 247 + F11 121 + F12 23）与少量侦察/车辆（F10 21、F8 8、F9 1）。别按“模型看起来有没有炮塔”选类。
2. **没有** `VitesseRotation` / `AngleRotationBase` / `AngleRotationBasePitch` / `UnitIdleManagerDescriptor`。往本类写 VitesseRotation 会被构建器拒绝（rd_mod fpv.md §3.25 的 Kiowa 记录）；反向也别把 OwnerTurn 等本类字段搬到双轴。
3. **角度是弧度**：16°→0.279253、80°→1.396263、90°→1.570796、−5°→−0.087266、+8°→0.139626。本类只有 7 档 Max（5/10/16/20/80/90/120°），别写 360 或 16。
4. **`OwnerTurnHisChassisVerticallyToAttack` 是固定翼专属**：576 座（262 架固定翼）全 True，231 座非固定翼全不写，0 个 False。要关闭请省略；不要以为 False 与省略一定等价（未测）。rd_mod 的 F-117 改型为投弹把它改 False —— 它会影响飞机俯仰姿态。
5. **`Tag` 不绑外观旋转算子（本类与双轴最大的不同）**：806/807 座的 Tag 在单位的全部外观 Operators 里没有同名 OperatorId（含子模板）；仅 AH-1 Cobra Sidewinder #55677→#74643 铰链算子一例。不要照双轴去同步 `MinYAngle/MaxYAngle/MinZAngle/MaxZAngle`；本类没有对照算子。
6. **`TagIndex` 不是列表下标**：101/807 座（81 管理器）≠ 下标+1；单炮座管理器也有 2（36）或 3（14）。必须 = Tag 后缀 = TF 名后缀；同管理器内唯一（跨四类）。不要拿它当列表顺序、SalvoStockIndex 或 FX 槽号。
7. **TF 对不是随便填**：273/807，与 TirContinu=True+tir_c 100% 对齐；534 座全是 tir 无 TF。TargetPositionTurret1 261 / Turret3 11 / Turret2 1；FlyingTime 对应。给 tir 炮座补 TF 名没有对应的 TFiringHappening（无意义，是否报错未测）；给 tir_c 炮座删名可能打断命中/着弹（TTU-E5）。
8. **NbFX ≠ 挂载数**：807/807 座 NbFX == 该座挂载 EffectTag 在外观 Actions 里的最大槽号；NbFX1 配 2 挂载 24 座，1 挂载配 NbFX8 27 座、NbFX4 82 座、NbFX6 4 座。别按挂载数改。
9. **挂载不共享、弹药高度共享**：本类 838 个挂载各 1 次引用；838 条挂载只引 270 个弹药（最热 #91538 41 条）。克隆单位/炮座后若不深克隆挂载，会两座共用挂载并联动改 Ammunition/EffectTag/SalvoStockIndex；改弹药必须先克隆 TAmmunition。
10. **备弹不在本类**：看挂载 `SalvoStockIndex`（本类 838 挂载：未写 376、1:77、2:223、3:162）→ 管理器 `Salves[29]`（A-10 #45197 = [3,-1,3,-1,…]）。`TagIndex` 不是 SalvoStockIndex，也不是 SalvoStockIndex_ForInterface。
11. **属性组合只有 4 种**：基础7项 196、+Owner 338、+TF 35、+Owner+TF 238；TF 永远成对（0 单边）；无未声明属性。克隆后只加 Owner 或只加 TF 对的前提是知道各自适用条件（Owner=固定翼；TF=tir_c）。
12. **不要把 `Tag` 当作可随意删除**：数据中 807/807 都填；虽然它多数不改外观，仍与 TagIndex 构成管理器内唯一编号，TF 命名和 MissileCarriage WeaponIndex 也按它对齐；删掉是否可接受未测。

## 7. 证据（数据重算 + 文档）

- **规模/结构**：807 实例（id 47539–113436）；10 个声明属性（prop id 878–884、900–901、904），实例上实际出现的恰是这 10 个（0 未声明）。属性数组合 7:196、8:338、9:35、10:238（基础7=NbFX/Mounted/Tag/TagIndex/Max/MinPitch/MaxPitch；+Owner 576；+TF 对 273；+两者 238）。0 个单边 TF。
- **引用扫描**：全库 ObjectReference 递归 → 本类入边仅 `TWeaponManagerModuleDescriptor.TurretDescriptorList` 807 条、807 个不同目标各 1 次、0 共享；出边仅 `MountedWeaponDescriptorList` 838 条→838 个不同 `TMountedWeaponDescriptor` 各 1 次、0 共享。无别的类引用。
- **单位/管理器**：421 个管理器 =421 个单位（1:1；2204 总单位的 19.1%）。组合 282 纯 Unit（591 塔）、64 TwoAxis+Unit（167/101）、74 Bombardier+Unit（190/114）、1 三者（3/1）；每管理器本类炮座 1:147、2:162、3:112。421/421 单位 `ManageUnitOrientation=True`（全库 True 1832、缺 372、无 False）。
- **Factory 分布**：F7 247/264、F11 121/167、F12 23/65、F10 21/243、F8 8/398、F9 1/232、F3 0/218、F6 0/294、F13 0/323；炮座 538/183/46/30/9/1。F12 的 23 = 15 舰载固定翼 + 8 舰载直升机。
- **OwnerTurn**：576/807 写、全部 True；未写 231。按单位 = 固定翼 262 架（F7 247 + F12 15）576 座全写；159 个非固定翼单位（F11 121、F12 8、F10 21、F8 8、F9 1）231 座全不写。无 partial。工具书解释 + rd_mod F-117 False 先例（见 §2.1C）。
- **角度**：Max 16°304、80°289、90°109、20°88、120°12、10°3、5°2；Min −30°399、−5°243、−15°87、−20°32、−8°31、−60°12、−10°3；MaxPitch 30°289、8°274、20°178、10°35、60°31。三元组见 §2.1B；全 Max>Min。
- **NbFX**：1:270、2:421、3:1、4:83、6:4、8:27、10:1；逐座“该座挂载 EffectTag 的 Actions 最大槽号 == NbFX”807/807；动作类型 534 座 tir、273 座 tir_c。挂载数 vs NbFX 表见 §2.1F。挂载数 1:776、2:31。
- **Tag/TagIndex**：tourelle1 316、tourelle2 253、tourelle3 238；后缀==TagIndex 807/807，TF 后缀==TagIndex 273/273；同管理器内 TagIndex 0 重复；≠下标+1 101/807（81 单位/81 管理器；tourelle3:56、tourelle2:39、tourelle1:6）；单炮座管理器 1:97、2:36、3:14。Tag→OperatorId 仅 1/807：`#55677→#74643`（TCosmeticHingeOperatorDesc，`Tourelle_03`）；其余 806 在 421 单位的 ApparenceModel 模板图（主模板+递归 SubDepictions）全部 Operators 里找不到同名。全库含 tourelle1–3 字符串的字段：TTurretTwoAxis 1800、本类 807、TTurretBombardier 94、TCosmeticTurretOperatorDesc.OperatorId 66、TCosmeticHingeOperatorDesc.OperatorId 2。
- **TF 对**：TargetPositionPhysicalPropertyName 273（1:261、3:11、2:1），FlyingTime 同；成对 273/273。与 TirContinu/tir_c 100% 对齐（273 座全为 TirContinu=True + 仅 tir_c；534 座全无 TirContinu + 仅 tir）。TF 炮座挂载数 1:244、2:29（302 条 TirContinu）；非 TF 1:532、2:2。TFiringHappening 161 个全部带这对值；A-10 #91316 见 §2.1E。
- **挂载侧（838）**：TirEnMouvement True 825 / 缺 13；TirContinu True 302 / 缺 536；AnimateOnlyOneSoldier True 497 / 缺 341；SalvoStockIndex 1:77、2:223、3:162、未写 376；Ammunition →270 个不同弹药，最热 #91538(41)、#91462(40)、#90326(31)、#92674(27)。
- **A-10 链**：Unit #20557 → selector #32300 → manager #45197（Salves [3,-1,3,-1,…]，SalvoIsMainSalvo [F,F,T,F]）→ [#56839, #56840]。#56839：tourelle1/1、NbFX1、16°/ −5°..+8°、OwnerTurn=T、TF=TargetPositionTurret1/FlyingTimeAndHit1；挂载 #77143(tag1→#91317 GAU-8 AP)、#77144(tag2→#91318 GAU-8 HE)，均 TirContinu=True。#56840：tourelle2/2、NbFX2、80°、−30..+30°、OwnerTurn=T、无 TF；#77145(tag3→#91319 AGM-65B，SalvoStockIndex=2)。外观模板 #56838；Actions tag1/tag2 tir_c 槽1、tag3 tir 槽1/2。
- **其它样本**：见 §4 表（Kiowa #56490、Raketenjagdpanzer #52778、AMX-10P #47539、BOV #48070/#48071、T-55AI #53685、F-117 #57248、AH-64 #55741/#55742、AH-1 #55677）。
- **旧档勘误**：(a) `01-weapons.md` 的“Tag/TagIndex 仍按外观骨骼标签绑定”不是本类通例（806/807 无 OperatorId）；(b) 旧 NbFX 分布漏 3:1、6:4、10:1；(c) `NDF_WEAPONS.md` 把 SU-100 等放“无炮塔/固定炮单位”但它们是 TTurretTwoAxisDescriptor；(d) `DATA_MODEL.md` §4 “Tag/TagIndex→外观 operator 的 id”只对双轴通例成立，本类仅 1 例外。

## 8. 实验规格（全部 `not_run`）

| id | what | 预期 / 判读 |
|---|---|---|
| **TTU-E1**（旧 E12） | 复制 `Unit_A10_Thunderbolt_II #20557`，克隆 `#56839`；A 组保留 `OwnerTurnHisChassisVerticallyToAttack=True`，B 组删除该字段；攻击仰角 +20°（超 +8° 限位）的静止目标 | A 组机身/机头上仰把炮带进射界；B 组不俯仰。可判该布尔是“垂直瞄准请求” |
| TTU-E2 | 克隆 `Unit_OH58C_Kiowa #20481` 的 `#56490`（16°→40°=0.698132），悬停，在 ±15/±25/±35° 放目标；再试 AMX-10P Milan `#47539`（90°→20°）±8/±15/±25° | 若 ±15° 可打、±25° 不可 → 40° 是总弧（±20°）；若 ±25° 仍可 → 半角语义。工具书说总弧但本类无算子内证 |
| TTU-E3 | 克隆 `#56840`，只改 Tag='tourelle1'、TagIndex=1（不动外观模板）看有无变化；复制 AH-1 #20305，克隆 `#55677` 改 Tag='tourelle1'/TagIndex=1 | A 组预期无变化（无同名 operator）；B 组若 Tourelle_03 铰链动画/导弹表现变化 → 该 1 例是真正 operator 绑定 |
| TTU-E4 | 克隆 A-10 `#56839`：A 组 Tag/TagIndex 1→3 且同步 TF 名后缀→3；B 组只把 TF 名改为后缀 2 而 TagIndex 留 1；对软目标连发 30mm | B 组与 TFiringHappening 的 Turret1 名失配 → 命中/曳光异常或不开火；A 组正常。验证 n=TagIndex 与成对要求 |
| TTU-E5 | 克隆 `#56839`，删 `TargetPositionPhysicalPropertyName`/`FlyingTimeAndHitPhysicalPropertyName`（保留 TirContinu=True+tir_c）；对照删 TirContinu；连发打软目标 | 删 TF 对→ TFiringHappening 无同名目标/飞行时间，可能命中失效；删 TirContinu → 动作可能选 tir。验证这对名字是连发命中链必需 |
| TTU-E6 | 克隆 AH-64 `#55741`（NbFX8→2）发射火箭；克隆 `#56840`（NbFX2→1）发 Maverick；克隆 `#56839`（NbFX1→4） | 预期 1..NbFX 槽按 Actions 槽号取用：改小关掉多余槽（伤害/弹数不变）；改大无动作/节点→无新特效或异常 |
| TTU-E7 | 向 `#56840` 加 `VitesseRotation=0.523599` / `AngleRotationBase=0.785398` / `UnitIdleManagerDescriptor=#59092`；向 TwoAxis `#53659` 加 `OwnerTurnHisChassisVerticallyToAttack=True`，离线重校验/重打包 | 预期构建器报“未注册字段”（rd_mod 的 VitesseRotation 先例）；离线可验 |
| TTU-E8 | 克隆 AMX-10P `#18668` 的 `#47539`、Kiowa `#56490`，加 `OwnerTurnHisChassisVerticallyToAttack=True`；另把 `#56839` OwnerTurn 改 False 看对地/投弹行为 | 原版 159 个非固定翼 0 例写它，可能被忽略或行为不适用；若出现车体仰俯则字段不限于固定翼 |

> 以上**均未执行**：子 Agent 不启动游戏、不改 NDF。建议按 `docs/modules/EXPERIMENT_LOG.md` 的统一测试通道执行并回填。

## 9. 未决问题

1. **`Tag` 的引擎消费端**：807/807 与 TagIndex 一致，但 806/807 在单位外观模板 Operators 中无同名 OperatorId，仅 #55677 一例。是索引/编号/调试/遗留，还是对应骨架骨名（tourelle_01）？NDF 看不到骨架；需运行时/反汇编或 TTU-E3。
2. **`AngleRotationMax` 在本类是否总弧/半角、是否有 1.1 系数、出界是否转车体**：无外观算子可对账，公式文档只写“two-axis turrets”；本类没有 AngleRotationBase，射界是否只以正前对称也未知。
3. **`OwnerTurnHisChassisVerticallyToAttack` 的精确行为**：只证固定翼 576 座全 True、非固定翼 0 例；rd_mod 改 False 后投弹不再俯冲（非受控实验）。触发条件（仅超俯仰限位？）、与 ManageUnitOrientation 的交互、在直升机/车辆上强写是否生效均未测。
4. **`ManageUnitOrientation` 语义冲突**：`UNIT_SCHEMA`/手册说“可否 Shift+拖拽给单位方向”，`NDF_WEAPONS` 说“目标出界转车体”；本类 421/421 True（全库 1832/2204），无法区分它是不是“本类靠车体转向”的主开关。
5. **`TagIndex` 的引擎用途**：与 Tag 后缀、TF 后缀 100% 一致，但 101/807 ≠ 列表下标；单炮座管理器也有 2/3。是否被引擎当武器槽/关键部位/轮换序号未定（跨类 WeaponInfo.WeaponIndex 对齐 TagIndex 是布局链，不证明本类玩法）。
6. **TF 对是否是硬要求**：与 TirContinu/tir_c 100% 相关，但删掉是否“打不中/没伤害”未实测；TFiringHappening 的 `WaitBetweenShot=0.005`、WorldImpact 等如何与本类互动未展开。
7. **NbFX 的失败模式**：超过实际槽号、2 挂载共用一个 EffectTag（A-10 #56839 两挂载同用槽1）时的槽号分配/轮换、改大/改小；未测。
8. **Tag 是否还需要在非 ApparenceModel 模板（HeliApparence 等）或骨架里匹配**：本轮递归 421 单位主+子模板仅 1 例；没有逐模型核对骨架文件。
9. **本类与 `TTurretSkeletonModuleDescriptor`/`TurretSkeletonController`**：421 个使用单位中仅 5 个有 TurretSkeleton（BOV Raketas、BVP M80A/A1/M96、IBV M80AI）；本类不引用它，是否共用/排斥未查。
10. **为何本类值域只有少数整度档/组合**（Max 5 个档、俯仰 11 种三元组）：是手工 archetype 还是引擎允许值/硬编码限制，未定。

## 10. 来源

**仓库内（已读/已重算）**

- `docs/modules/DEEP_PLAN.md` §2（深度档案结构；必须覆盖全部声明属性）
- `data/reports/schema_reference.json` → TTurretUnitDescriptor（objects 807；10 props；used 807/576/273）
- `data/ndf/everything.ndfbin`（2026-12-21 用 `core/ndf.py` 只读重算；脚本在 `%TEMP%`；未改库）
- `docs/modules/01-weapons.md` §TTurretUnitDescriptor L86–108（旧浅层档案；本轮复核并纠正 Tag 绑定、NbFX 分布、类归属）
- `docs/modules/deep/TTurretTwoAxisDescriptor.json` / `.md`（兄弟类对照；1874/1874 Tag→Operator；OwnerTurn 不是它的字段；角度/射界证据）
- `docs/modules/deep/TWeaponManagerModuleDescriptor.json` / `.md`（TurretDescriptorList 组成；Salves；A-10 管理器 #45197）
- `docs/modules/deep/TMountedWeaponDescriptor.json` / `.md`（4,986 挂载、本类 838；TirContinu/TirEnMouvement 分布；EffectTag↔Actions）
- `docs/NDF_WEAPONS.md` §附：炮塔/射界字段 L314–339（注意“无炮塔/固定炮单位”按 class 查是 TTurretTwoAxisDescriptor）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.4 武器链 L262–315
- `docs/UNIT_SCHEMA.md` L292（TTurretUnitDescriptor 807/10 字段）、L40/L60（Factory、ManageUnitOrientation）
- `docs/NDF_DATA_GRAMMAR.md` §T-34 武器链 / TModuleSelector→Default 形状
- `docs/modules/00-overview.md`（模块链与共享惯例）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md` L20–36（Turret gameplay limits：AngleRotationMax=Total gameplay traverse arc；OwnerTurn=Requests chassis-based vertical aiming for the fixed-turret behavior；NbFX=Number of existing muzzle/effect positions used；1.1 公式段落明写 ordinary restricted two-axis turrets）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md` L10–17（degrees=radians*180/pi；Unset≠zero/false）
- `archive/research/rd_mod-src/fpv.md` §3.25 L421（Kiowa 挂载 #56502 为 TTurretUnitDescriptor；写 VitesseRotation 被构建器以未注册字段拒绝；改双轴 180°/−90..90°/31.4159 rad/s）
- `archive/research/rd_mod-src/development/logs/2026-12-10-datalink-revision.md` L42（F-117 Unit 投弹器俯仰 ±90° 并关闭 OwnerTurnHisChassisVerticallyToAttack）
- `archive/research/rd_mod-src/development/tools/runtime/datalink/build_data.py` L120–127、`datalink_revision/build_data.py` L22–28（克隆 57248、±90、OwnerTurn=False 与“A falling bomb…”注释）
- `archive/research/rd_mod-src/development/tools/runtime/datalink/verify_data.py` L26–29（断言 class==TTurretUnitDescriptor、pitch、OwnerTurn False）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §4 L134–145（武器链；“Tag/TagIndex→外观 operator 的 id”通用说法，本类仅 1 例外，已更正）
- `archive/shelved/docs/FIELD_GLOSSARY.md` §炮塔（旧人工词表：OwnerTurn 描述“目标在射界外时是否让车体竖直转向目标”；AngleRotationMax 弧度）
- `archive/shelved/reverse_engineering/re_rtti.txt` L9176–9177（RTTI 有 `TTurretUnit@IA@Eugen` 与 `TTurretUnitDescriptor@IA@Eugen`）
- `archive/shelved/projects/editor/zh_labels.json` L1778（旧中文名“单位炮塔描述符”）

**社区 / 外部（web_search；抓取受限处已注明）**

- 百度贴吧《战争游戏 mod 制作基础教程》<https://jump2.bdimg.com/p/7218891474?pn=2> — 搜索摘要：“单位炮塔描述器（TTurretUnitDescriptor）常见于飞机上的固定机炮/导弹‘炮塔’”；整页抓取 HTTP 403，只读摘要。
- WARNO Data Dictionary <https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary>（镜像 <https://github-wiki-see.page/m/dreamfarer/WARNO-DATA/wiki/Data-Dictionary>）— 搜索摘要：`AngleRotationMax` 单位弧度、`angle_degrees = angle_radians*180/pi`；页面抓取超时，只读摘要。
- 关键词已查：`TTurretUnitDescriptor`、`OwnerTurnHisChassisVerticallyToAttack`、`TagIndex`、`NbFX`、`AngleRotationMax`、`Wargame Red Dragon turret`、`TTurretUnitDescriptor 炮塔`；未找到 WGRD 官方 schema 文档。搜索到的 `wargame-data` notebook 只说明旧 schema 把 TTurretUnitDescriptor 当 TurretOne/Two 类型，无新语义。
