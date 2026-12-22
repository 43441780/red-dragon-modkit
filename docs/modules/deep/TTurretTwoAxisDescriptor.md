# TTurretTwoAxisDescriptor · 双轴炮塔表（深度档案）

| 项 | 值 |
|---|---|
| 类名 | `TTurretTwoAxisDescriptor`（双轴炮塔描述符 / 双轴炮塔表） |
| 规模 | **1874** 个实例（id 47329–57746）；**13** 个声明属性，全部被使用；无未声明属性 |
| 状态 | `needs_test`（档案完成；8 条实验规格 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（结构、单位、引用、外观绑定有数据 + 社区资料互证）；推测项逐条标注 |
| 档案 JSON | `data/modules/deep/TTurretTwoAxisDescriptor.json` |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-turret2axis` · 2026-12-21 |

## 0. 一句话

**可水平旋转并俯仰的双轴炮塔**：定义一座炮塔挂哪些武器、水平**总**射界 / 俯仰限位 / 转速、绑定哪根炮塔骨骼（Tag）、开火特效槽数（NbFX）与待机扫视管理器。T-34 的 `#53659`（主炮）和 `#53660`（MG）就是它的实例。

## 1. 它是什么、引擎何时用它

`TWeaponManagerModuleDescriptor.TurretDescriptorList[]` 的一个元素（1874 座、1265 个管理器；每个管理器 1–14 座；1265/2204 个单位含本类）。一座能水平旋转 + 俯仰的火炮 / 导弹炮塔。

- **瞄准判定**：引擎用 `AngleRotationMax`（水平总弧）、`AngleRotationBase`（弧心）、`AngleRotationMinPitch` / `AngleRotationMaxPitch`（**绝对**俯仰上下限）判断目标是否在射界内；在界内以 `VitesseRotation`（rad/s）水平转向；界外时车体可转向补位——含本类的 1265/1265 个单位 `ManageUnitOrientation=True`（与旧档对无炮塔单位的观察一致；推测）。
- **挂武器**：`MountedWeaponDescriptorList`（1–4 个 `TMountedWeaponDescriptor`）。伤害/射程/射速在 `TAmmunition`；备弹池在 `TMountedWeaponDescriptor.SalvoStockIndex` → 管理器 `Salves[29]`。本类不存这些数值。
- **绑外观**：`Tag` = 单位外观模板 `TDepictionTemplate.Operators` 里同 `OperatorId` 的 `TCosmeticTurretOperatorDesc`（Z 轴 = 炮塔水平转，Y 轴 = 炮管俯仰；1874/1874 唯一匹配，其中 1 例是铰链算子）。**不是 ObjectReference**。
- **绑特效**：`NbFX` = 开火 FX 槽数。外观模板 `Actions` 的 `weapon_effet_*` 键是 3 项 `[EffectTag, 'tir'|'tir_c', 槽号]`，第 3 项 = 1..NbFX。
- **待机**：`UnitIdleManagerDescriptor` → 共享的 `TUnitIdleManager*Descriptor`（4 个对象 / 3 个具体类）。

```text
TUniteAuSolDescriptor.Modules["WeaponManager"]
  → TModuleSelector (WeaponManagerController).Default
    → TWeaponManagerModuleDescriptor #41579          (T-34)
        ├ TurretDescriptorList[] → TTurretTwoAxisDescriptor #53659 / #53660   ← 本类
        │     ├ MountedWeaponDescriptorList[] → TMountedWeaponDescriptor #70663..#70665 → TAmmunition
        │     ├ UnitIdleManagerDescriptor → TUnitIdleManagerWatchForwardDescriptor #59092（共享）
        │     └ Tag(字符串) ⇢ TDepictionTemplate #53658.Operators[].OperatorId
        │                        → TCosmeticTurretOperatorDesc #59082/#58993（骨骼/俯仰限位）
        └ Salves[29] / SalvoIsMainSalvo[4]            ← 备弹池，由挂载的 SalvoStockIndex 选格
```

### 与兄弟类的边界（同放在 TurretDescriptorList 里）

| 类 | 实例 | 有 `VitesseRotation`? | 有 `AngleRotationBase` / `BasePitch`? | 说明 |
|---|---:|---|---|---|
| **`TTurretTwoAxisDescriptor`** | 1874 | ✅ | ✅ | 能水平旋转 + 俯仰的炮塔（本类） |
| `TTurretUnitDescriptor` | 807 | ❌ | ❌（有 Max/MinPitch、`OwnerTurnHisChassisVerticallyToAttack`） | 无转速炮座/发射架；整机或车体转向瞄准 |
| `TTurretInfanterieDescriptor` | 744 | ❌ | ❌ | 步兵班武器组容器，无 Tag/角度/转速 |
| `TTurretBombardierDescriptor` | 94 | ❌ | ❌ | 曲射炮兵 |

> 全库入边只有 `TWeaponManagerModuleDescriptor.TurretDescriptorList`：1874 条、1874 个炮塔各 1 次、无别的类引用、**0 共享**。管理器组成：1198 个纯双轴，64 个混 `TTurretUnitDescriptor`，2 个混 `TTurretBombardierDescriptor`，1 个三者混用（共 1265）。

## 2. 字段全表（13 个声明属性）

> 填充数 / 分布均于 2026-12-21 用 `core/ndf.py` 对 `data/ndf/everything.ndfbin` 逐实例重算。
> `AngleRotation*` = 弧度；`VitesseRotation` = rad/s；角度换算：**° = rad × 180 / π**。

| # | 属性 | 类型 | 填充 | 含义（标★为本次重点核实） | 典型值 / 范围 |
|---:|---|---|---:|---|---|
| 1 | **`AngleRotationMax`** | Float32 | 1874 | ★ **水平总射界**（总弧长，不是半角、不是度）；以 `AngleRotationBase` 为弧心 | 17 值全是整度：360°(2π)=1509、180°=86、315°=69、220°=63、15°=54、80°=34、90°=20、120°=9、45°=8、60°=6、200°=4、5°=3、340°=3、270°=2、240°=2、30°=1、345°=1；无 0、无 >2π。T-34 两座 = 6.283185 = 360° |
| 2 | **`AngleRotationMaxPitch`** | Float32 | 1874 | 最大仰角，**绝对**上限（rad） | 45°=735、75°=541、25°=502、10°=62、90°=29、30°=2、85°=1、80°=1、89°=1。T-34 主 25°(0.436332)、副 45°(0.785398) |
| 3 | **`AngleRotationMinPitch`** | Float32 | 1699 | 最小俯仰 / 最大俯角，**绝对**下限（rad，≤0）；缺省按 0（强证据） | −10°=1596、−75°=63、−30°=30、−45°=6、−20°=3、−5°=1；缺省 175（174 个 MaxPitch=75°、1 个=90°）。T-34 两座 = −10°(−0.174533) |
| 4 | `AngleRotationBase` | Float32 | 135 (7.2%) | 水平射界中心 / 基准方位（rad，0=车体正前） | 90°=54、180°=30、−90°=16、−180°=8、−45°=5、45°=4、270°=2、120°=2 …；范围 −180°..315°。T-34 未写(=0) |
| 5 | `AngleRotationBasePitch` | Float32 | 396 (21.1%) | 俯仰基准 / 静止俯仰（rad；toolkit 叫 "Pitch center"，但**不是区间中点**，更像默认仰角）【推测】 | 10°=364、85°=27、30°=2、25°=2、2°=1。T-34 未写 |
| 6 | **`VitesseRotation`** | Float32 | 1874 | ★ 炮塔**水平**角速度（rad/s）；`°/s = 原值 × 180/π`；无独立俯仰速度字段 | 150°/s=696、30°/s=424、80°/s=262、60°/s=136、40°/s=118、360°/s=90、50°/s=73、120°/s=64、100°/s=10、90°/s=1。T-34 主 0.523599=30°/s、副 2.617994=150°/s |
| 7 | **`NbFX`** | Int32 | 1874 | ★ **开火/枪口 FX 槽数**，不是挂载数、不是枪管数 | 1:1683、4:94、2:74、3:6、12:6、10:4、6:3、5:1、16:1、20:1、24:1。T-34 两座都 1（主炮塔有 2 挂载） |
| 8 | **`Tag`** | TableString | 1874 | ★ 外观算子 ID（字符串）。= 外观模板 `Operators[].OperatorId` | tourelle1 1256、tourelle2 485、tourelle3 59、4:23、5:19、6:13、7:7、8:4、9:2、10:2、11–14 各 1。T-34：#53659=`tourelle1`、#53660=`tourelle2` |
| 9 | **`TagIndex`** | UInt32 | 1874 | ★ 炮塔 1 基序号；= Tag 的数字后缀 1874/1874；= 物理属性名后缀 1025/1025（引擎具体用途未定） | 1..14（分布同 Tag）；每管理器内不重复；**41 座炮塔 ≠ 列表下标+1**（23 个管理器），如 #47937 在 [0] 但 TagIndex=2 |
| 10 | **`MountedWeaponDescriptorList`** | List\<ObjectReference\> | 1874 | ★ 挂载列表（1–4 项；数组顺序通常即卡面武器槽顺序——推测）；原版 **0 共享** | 1:1145、2:611、3:111、4:7；共 2728 条 → 2728 个不同挂载。T-34 #53659=[#70663,#70664]、#53660=[#70665] |
| 11 | `UnitIdleManagerDescriptor` | ObjectReference | 1709 (91.2%) | 待机（无目标）扫视/待机管理器；共享引用 | 4 个对象：WatchForward #59092（1010 座/702 单位）、#59363（281/201）；ArtillerieAutoMoteur #59014（251/172，无字段）；DCA #59048（167/157）。另有未引用 WatchForward #114670。T-34 两座都 #59092；缺省 165 |
| 12 | `TargetPositionPhysicalPropertyName` | TableString | 1025 (54.7%) | 目标点（命中位置）物理属性名，与下项成对；值 `TargetPositionTurret{n}`，n=TagIndex | 1:491、2:439、3:41、5:13、6:12、4:10、7:7、8:4、9:2、10:2、11–14 各 1。T-34 #53660 = `TargetPositionTurret2`；#53659 未写 |
| 13 | `FlyingTimeAndHitPhysicalPropertyName` | TableString | 1025 (54.7%) | 飞行时间/命中判定物理属性名；值 `FlyingTimeAndHit{n}`，n=TagIndex | 与上项完全成对：FlyingTimeAndHit1=491、2=439、…、14=1。T-34 #53660 = `FlyingTimeAndHit2`；#53659 未写 |

### 2.1 重点核实结论

#### A. `AngleRotationMax` = 弧度、**总射界**（不是度，不是半角）— 强证据，未实机

1. **数值**：17 个值全部是整度数的 rad 表示（5°→0.087266、15°→0.261799、30°→0.523599、…、360°→6.283185）；按度读 0.087–6.283° 不合常理。
2. **社区工具书**（WGRD Mod Toolkit，`mounts-loadouts.md`）：`AngleRotationMax` = **"Total gameplay traverse arc"**，`AngleRotationBase` = "Traverse center"；公式 `eligible = abs(1.1 * wrappedBearingFromBase) < AngleRotationMax / 2`。
3. **数据内证**（这次新发现）：带俯仰/方位限位的外观算子 `TCosmeticTurretOperatorDesc` 的 `MinZAngle` / `MaxZAngle` 在全部 84 个有该字段的算子上**正好 = ∓ / ± `AngleRotationMax`/2**（覆盖 364 座炮塔，0 反例）。而且与 `AngleRotationMax` **一一对应**：1509 座 360° 炮塔的算子全无 Z 限位；364 座受限弧的算子全有 Z 限位；另 1 座受限 220° 的 #55676 是直升机铰链算子（无角度字段）。
4. `TTurretTwoAxisDescriptor` 在 **WARNO**（后继作）的同名字段也写 "Maximal traverse of turret in radians"。
5. 结论：要 **30° 总弧（约 ±15°）写 0.523599**，不是 30、也不是 0.261799；要全周写 6.283185（2π）。1.1 系数未运行时验证。

#### B. 俯仰 `MinPitch` / `MaxPitch`：弧度、绝对上下限

- 全库最小值 −75°（−1.308997）、最大 90°（1.570796）；Min 只出现负值，Max 只出现正值，**全部 Max > Min**。
- 与外观算子对账：`AngleRotationMaxPitch == MaxYAngle` **1873/1873**；有值的 `MinPitch == MinYAngle` **1698/1698**；其余 175 个两边同时缺省（判 0）。
- **绝对**俯仰（不是相对 BasePitch 的偏移）：`BasePitch=85°` 配区间 `−10..90°`，`BasePitch=25°` 配 `−75..30°`，若是相对就成 175°/105° 了。`BasePitch` 也不是区间中点（toolkit 的 "Pitch center" 只是笼统叫法）——照模板抄，别自己算。
- 缺省 `MinPitch` 的 175 座里 174 座 `MaxPitch=75°`（另 1 座=90°）；它们的外观算子 `MinYAngle` 同样缺省。

#### C. `VitesseRotation`：rad/s，显示 °/s

- 10 个离散值全是整十 °/s：0.523599(30)=424、0.698132(40)=118、0.872665(50)=73、1.047198(60)=136、1.396263(80)=262、1.570796(90)=1、1.745329(100)=10、2.094395(120)=64、2.617994(150)=696、6.283185(360)=90。
- 工具书："Angular rate, displayed in degrees/s"；`values-and-ownership.md` 的换算表："Dedicated turret angles and angular speeds → degrees = radians × 180 / π"。
- rd_mod 自己的构建代码：`VitesseRotation = math.radians(rotation_deg_per_second)`、`AngleRotationMax = 2*math.pi`。
- T-34 主 30°/s、副 150°/s。

#### D. `Tag` / `TagIndex` 与 `MountedWeaponDescriptor` / Salvo 的关系

| 关系 | 事实 | 证据 |
|---|---|---|
| `Tag` ↔ 外观 | `Tag` == 单位 `TDepictionTemplate.Operators` 中某个 operator 的 `OperatorId`（**1874/1874 唯一**：1873 `TCosmeticTurretOperatorDesc` + 1 `TCosmeticHingeOperatorDesc`（炮塔 #55676）） | 全量按 Tag 查找 |
| `TagIndex` ↔ Tag | 等于 `tourelleN` 的 N，**1874/1874** | 全量比对（旧档说 6 个不一致，重算 0） |
| `TagIndex` ↔ 物理属性名 | `TargetPositionTurret{n}` / `FlyingTimeAndHit{n}` 的 n == TagIndex，**1025/1025** | 全量比对 |
| `TagIndex` ↔ 列表顺序 | **不等价**：41 座 ≠ 下标+1（23 个管理器） | 例：#47937 在 [0]、TagIndex=2 |
| `TagIndex` ↔ Salvo | **无关**：全库仅 230/2728 个挂载的 `SalvoStockIndex` 恰好 == 所在炮塔 TagIndex；T-34 主炮塔 TagIndex=1 但两挂载用池 0，副塔 TagIndex=2 用池 1 | 全量比对 |
| `TagIndex` ↔ FX 槽号 | **无关**：动作键第 3 项是 FX 槽号 1..NbFX；T-34 的 MG 在 TagIndex=2、槽号仍为 1 | 动作键 + 9K33 等例子 |
| `EffectTag` ↔ 外观 | 挂载的 `EffectTag` = `Actions` 键第 1 项（如 `weapon_effet_tag1`）；第 2 项 `tir`（普通）/ `tir_c`（连续射击，走 `TFiringHappening`） | T-34 模板 #53658 |
| Salvo | 挂载 `SalvoStockIndex`（缺省 0）→ 管理器 `Salves[29]`；`SalvoStockIndex_ForInterface` 管卡面 | T-34：主炮两挂载缺省→Salves[0]=38；MG=1→Salves[1]=10 |

#### E. `NbFX` 不是挂载数 — 确定的 FX 槽数

- 分布：1:1683、4:94、2:74、3:6、12:6、10:4、6:3、5:1、16:1、20:1、24:1。
- 反例：**589** 座炮塔 `NbFX=1` 却有 **2** 个挂载；**90** 座 `NbFX=4` 却只有 **1** 个挂载。T-34 主炮塔 2 挂载仍 `NbFX=1`。
- **1198 个纯双轴单位**：外观模板 `weapon_effet_*` 动作键第 3 项的最大值 == 该单位双轴炮塔 max(NbFX) — **1198/1198，0 反例**。
  - `9K33 OSA #47467`：NbFX=4 → 动作键槽号 1,2,3,4（单炮塔）；
  - `2K22 Tunguska #47375`：NbFX=2（2 挂载）→ 槽号 1,2；
  - `BM-24M`：NbFX=12 → 槽号 1..12；
  - T-34：NbFX=1 → 三个动作键的槽号都是 1。
- 动作：`weapon_effet_tag1` 键 `['weapon_effet_tag1','tir','1']`（#59858）→ 子树 `TActionDescriptorLaunchEffetOnSousMobile.SousMobile='Fx_tourelle1_tir_01'`。
- rd_mod 先例：PHL-81 炮塔 #54367 `NbFX 20→1`，其记录明说"其他发射点因 NbFX=1 不参与轮换"。

#### F. 引用共享与 `OwnerTurnHisChassisVerticallyToAttack`

- `MountedWeaponDescriptorList`：**内存值是内联 List**（没有对象 id），列表里的 `TMountedWeaponDescriptor` 全库都只被这 2728 条引用、各自 1 次（连别的炮塔类也不共享）。→ 克隆炮塔不克隆挂载 = 两座塔共用一份挂载。
- `UnitIdleManagerDescriptor`：**共享**。4 个对象：`#59092` WatchForward（1010 座/702 个单位；Spread 80、Wait 1–4 s、TurretRotationSpeedMultiplier 0.25）、`#59363` WatchForward（281/201；Spread 180、2–4 s、0.25）、`#59014` ArtillerieAutoMoteur（251/172；无字段占位）、`#59048` DCA（167/157；Spread 180、2–4 s、0.5、VerticalAngleMax 10）。另有未被引用的 `#114670`（WatchForward，Spread 79、1–1 s、0.25、UseCustomVerticalAngles=True、VerticalAngleMin 1、Max 25）。
- `OwnerTurnHisChassisVerticallyToAttack`：**不是本类字段**。只有 `TTurretUnitDescriptor` 声明、576/807 个该实例使用；本类 1874 个实例的属性集合里 0 个有它。rd_mod `fpv.md §3.25` 记录：把只注册在 `TTurretTwoAxisDescriptor` 的 `VitesseRotation` 写到 `TTurretUnitDescriptor` 上，构建器以"未注册字段"拒绝；反向同理，别把 Unit 的字段搬进本类。双轴炮塔越界车体补位：含本类的 1265/1265 个单位 `ManageUnitOrientation=True`（推测这是车体补位的主开关）。
- 外观算子 `TCosmeticTurretOperatorDesc` 也是**共享**：106 个实例全部被引用，服务 1874 座炮塔；改前克隆。

## 3. 引用关系（全库扫描）

**出边**

| 属性 | 目标类 | 条数 | 说明 |
|---|---|---:|---|
| `MountedWeaponDescriptorList[]` | `TMountedWeaponDescriptor` | 2728 → **2728 个不同对象** | 0 共享；长度 1–4；全库只有这 2728 条引用 |
| `UnitIdleManagerDescriptor` | `TUnitIdleManagerDescriptor`（实际 3 类 4 对象） | 1709 → **4 个对象** | 共享（#59092 1010、#59363 281、#59014 251、#59048 167） |

**入边**

| 来源 | 属性 | 条数 | 说明 |
|---|---|---:|---|
| `TWeaponManagerModuleDescriptor` | `TurretDescriptorList[]` | 1874 | 1265 个管理器；每座炮塔恰好 1 次；无重复；**无别的类引用** |

**字符串绑定（不是 ObjectReference，图工具扫不到）**

- `Tag` ⇢ `TDepictionTemplate.Operators[i].OperatorId` → `TCosmeticTurretOperatorDesc`（1873）/ `TCosmeticHingeOperatorDesc`（1）
- `TagIndex` ⇢ `TargetPositionTurret{n}` / `FlyingTimeAndHit{n}` 的 n
- 挂载 `EffectTag` + 动作类型 + FX 槽 ⇢ `TDepictionTemplate.Actions` 键 `[EffectTag,'tir'|'tir_c',1..NbFX]`

## 4. T-34 链上的具体位置

```
Unit_T34_85M #19914（KPz T-34/85M，东德 RDA）
  Modules["WeaponManager"] → TModuleSelector #28612 (WeaponManagerController)
    → Default TWeaponManagerModuleDescriptor #41579
        _ShortDatabaseName = "WeaponDescriptor_Unit_T34_85M"
        TurretDescriptorList = [ #53659 , #53660 ]
        Salves = [38, 10, -1 × 27]     SalvoIsMainSalvo = [F, F, F, F]
```

| | 炮塔 [0] `#53659`（主炮） | 炮塔 [1] `#53660`（MG） |
|---|---|---|
| Tag / TagIndex | `tourelle1` / 1 | `tourelle2` / 2 |
| NbFX | 1 | 1 |
| AngleRotationMax | 6.283185 = 360° | 6.283185 = 360° |
| AngleRotationMinPitch | −0.174533 = −10° | −0.174533 = −10° |
| AngleRotationMaxPitch | 0.436332 = 25° | 0.785398 = 45° |
| VitesseRotation | 0.523599 = 30°/s | 2.617994 = 150°/s |
| AngleRotationBase / BasePitch | 未写（0 / 0） | 未写（0 / 0） |
| UnitIdleManagerDescriptor | #59092 WatchForward（共享） | #59092（共享） |
| TargetPosition… / FlyingTime… | 未写 | `TargetPositionTurret2` / `FlyingTimeAndHit2` |
| MountedWeaponDescriptorList | `#70663`（`weapon_effet_tag1`→Ammunition #87905）、`#70664`（`weapon_effet_tag2`→#87906）；两挂载**未写** `SalvoStockIndex`（=0）→ `Salves[0]=38` | `#70665`（`weapon_effet_tag3`→#81197；`SalvoStockIndex=1`、`SalvoStockIndex_ForInterface=1`、`TirEnMouvement=True`、`TirContinu=True`、`AnimateOnlyOneSoldier=True`）→ `Salves[1]=10` |
| 外观算子（模板 #53658） | `#59082`（OperatorId `tourelle1`；ZAxisNode `Tourelle_01`、YAxisNode `Axe_Canon_01`；MinY −10° / MaxY 25°；无 Z 限位） | `#58993`（`tourelle2`；`Tourelle_02` / `Axe_Canon_02`；MinY −10° / MaxY 45°；无 Z 限位） |
| 外观 Actions 键 | `['weapon_effet_tag1','tir','1']`→#59858；`['weapon_effet_tag2','tir','1']`→#59859 | `['weapon_effet_tag3','tir_c','1']`→#59002 → 子树 `TFiringHappening #81184`（`TargetPositionTurret2` / `FlyingTimeAndHit2`） |

- 主炮 `tag1` 动作 #59858 的子树：`TActionDescriptorLaunchEffetOnSousMobile.SousMobile = 'Fx_tourelle1_tir_01'`（`NbFX=1` → 槽 1）。
- T-34 的主炮 `tir` 动作用 SousMobile 绑 FX，不用物理属性名；MG 的 `tir_c` 才用 `TFiringHappening #81184` + `TargetPositionTurret2` / `FlyingTimeAndHit2`。
- #70663/#70664 都缺省 `TirEnMouvement`/`TirContinu`（=False）；#70665 两项都 True。

## 5. 在 /unit 对象页与拼装里怎么用

**模板选择**

| 场景 | 模板（对象 #） | 关键值 |
|---|---|---|
| 常规坦克主炮 / 通用 | T-34 `#53659`（别名 `tturrettwoaxisdescriptor_53659`） | 360°、−10..25°、30°/s、NbFX1、2 挂载（自己删/留） |
| 高速机枪/副炮 | T-34 `#53660` | 360°、−10..45°、150°/s、NbFX1、带物理属性名 |
| 多槽导弹/防空 | 9K33 OSA `#47467` | 360°、−10..45°、60°/s、NbFX4、1 挂载、BasePitch10° |
| 受限 180° 火箭炮 | BM-21 `#47893` | 180°、MinPitch 缺省、Max75°、30°/s、BasePitch10° |
| 多炮塔舰船（带弧心偏移） | Najin `#55408`–`#55421` | e.g. #55418 Base 90°/Max 180°、#55409 Base 180°/Max 315° |
| 直升机铰链特例 | AH-1 Cobra Sidewinder `#55676` | 220°、−75..10°、120°/s、外观是 TCosmeticHingeOperatorDesc，不建议照抄 |

**步骤**

1. `/unit`：单位 → `Modules['WeaponManager']` 的 selector → `Default` 的 `TWeaponManagerModuleDescriptor` → `TurretDescriptorList[i]` → 本类对象页（直属属性可改；子模块列出 `MountedWeaponDescriptorList` 的 1–4 个 `TMountedWeaponDescriptor` 与 `UnitIdleManagerDescriptor`）。
2. **克隆炮塔**；把要沿用的每个 `TMountedWeaponDescriptor` **也克隆**（原版 0 共享；不克隆会联动）。要给新炮塔换挂载：克隆挂载 → 改 `Ammunition` / `EffectTag` → 放进 `MountedWeaponDescriptorList`。
3. 新增武器：设 `TMountedWeaponDescriptor.SalvoStockIndex`（缺省 0）→ 在管理器 `Salves[29]` 的对应格写弹数（`-1`=空）；卡面计数由 `SalvoStockIndex_ForInterface` 管。数组顺序按原版惯例对应卡面武器槽顺序（推测；顺序照模板）。
4. 角度写 **弧度**：总弧 `AngleRotationMax`、弧心 `AngleRotationBase`、绝对俯仰 `AngleRotationMinPitch`/`AngleRotationMaxPitch`、静止俯仰 `AngleRotationBasePitch`；转速 `VitesseRotation` rad/s。
5. 保留 `Tag` / `TagIndex` 成对；确认单位外观模板 `Operators` 里存在同 `OperatorId` 的旋转算子。要改外观限位：克隆 `TCosmeticTurretOperatorDesc` → 改 `MinYAngle/MaxYAngle`（或 `MinZAngle/MaxZAngle = ∓/±AngleRotationMax/2`）→ 改 `DepictionTemplate.Operators` 引用（operator 是共享的）。
6. `NbFX` 照模板/模型实际 FX 槽数填；它必须与 `Actions` 里的 `weapon_effet_*` 槽号上限、模型 FX 节点一致。
7. `UnitIdleManagerDescriptor` 直接保留共享引用（别就地改）；想改扫视行为就克隆 manager 再换引用。
8. 不要加 `OwnerTurnHisChassisVerticallyToAttack`（不是本类字段）。

## 6. 坑（Pitfalls）

1. **`AngleRotationMax` 是弧度总射界**：30° 总弧写 0.523599（±15°），不是 30 / 0.261799；360° 写 6.283185。工具书 + 84 个外观算子 Z 限位 = ±max/2（364 塔）+ 1509 座 360° 与无 Z 限位一一对应。
2. **俯仰同样是弧度、绝对值**：`MinPitch` 缺省 175 个按 0；`MaxPitch` 必有。`BasePitch` 不是 (min+max)/2（85° 配 −10..90、25° 配 −75..30）——别自己算中点。
3. **`MountedWeaponDescriptorList` 0 共享**：2728 个挂载全库 2728 条引用、各 1 次。克隆炮塔要逐个克隆挂载，否则两座塔的 `Ammunition`/`EffectTag`/`SalvoStockIndex` 一起变。
4. **`UnitIdleManagerDescriptor` / `TCosmeticTurretOperatorDesc` 都共享**（4 个 idle 对象服务 1709 座；#59092 一座被 1010 座用；106 个 operator 服务 1874 座）。不要就地改；克隆后改引用。
5. **`NbFX` ≠ 挂载数**：NbFX=1 且 2 挂载有 589 座；NbFX=4 且 1 挂载 90 座。动作键第 3 位 = FX 槽 1..NbFX；纯双轴单位 max 槽号 == max NbFX 1198/1198。填大没槽 → 没特效；填小 → 关掉多余开火点（PHL-81 #54367 20→1 先例）。
6. **`Tag`/`TagIndex` ≠ Salvo 索引**：只有 230/2728 个挂载的 `SalvoStockIndex` 恰好等于所在炮塔 TagIndex。备弹走挂载 `SalvoStockIndex` → `Salves[29]`。`TagIndex` 也不等列表顺序（41 座 ≠ 下标+1 / 23 管理器）。
7. **`Tag`/`TagIndex` 不能单改**：`Tag` == operator `OperatorId`（1874/1874）；`TagIndex` == Tag 数字后缀（1874/1874）== 物理属性名 n（1025/1025）。改 Tag 要同步 operator 的 `OperatorId`、`ZAxisNode`/`YAxisNode`；改 TagIndex 要同步 `TargetPositionTurret{n}` / `FlyingTimeAndHit{n}`。
8. **`OwnerTurnHisChassisVerticallyToAttack` 不属于本类**：只在 `TTurretUnitDescriptor` 声明（576/807 用）。本类 1874 例没有。rd_mod 把 `VitesseRotation`（仅本类注册）写到 `TTurretUnitDescriptor` 上被构建器以"未注册字段"拒绝 → 反向同理。含本类的 1265/1265 个单位 `ManageUnitOrientation=True`。
9. **物理属性名成对、只有 tir_c 用**：1025 对 0 单边；161 个 `TFiringHappening` 全带这对名、全部从 `weapon_effet_*` 的 `tir_c` 动作子树可达（1695 个动作键）；T-34 #81184 绑定 `TargetPositionTurret2` / `FlyingTimeAndHit2`。主炮 `tir` 用 SousMobile，不走这对名。
10. **外观算子限位要同步**：非铰链算子 `MaxYAngle` 1873/1873 == MaxPitch；有值 `MinYAngle` 1698/1698 == MinPitch（175 两边同时缺省）；84 个有 Z 限位的算子 = ±AngleRotationMax/2（364 塔）。唯一例外 #55676 是铰链算子 #74641。
11. **`AngleRotationBase` 可负、可 >π**（−180°..315°），默认 0 在车体正前；`Max` + `Base` 是"总宽+弧心"，不是两个端点。工具书公式带 `1.1` 未实测。
12. **不要共享炮塔**：原版 1874 座各只被 1 个管理器列表引用 1 次。另：加同轴机枪不会新增模型/炮口——rd_mod 同轴 MG 案例复用已有 FX 标签。

## 7. 证据（数据重算 + 文档）

- **总览**：1874 实例（id 47329–57746）；13 个声明属性（prop id 762–773、886）；实例上实际出现的属性恰为这 13 个（无未声明、无声明未用）。
- **填充率**：7 个字段 1874/1874（NbFX / MountedWeaponDescriptorList / Tag / TagIndex / VitesseRotation / AngleRotationMax / AngleRotationMaxPitch）；UnitIdleManagerDescriptor 1709（91.2%）；AngleRotationMinPitch 1699（90.7%）；Target/FlyingTime 各 1025（54.7%）；BasePitch 396（21.1%）；Base 135（7.2%）。
- **入边**：全库 ObjectReference 扫描 → 仅 `TWeaponManagerModuleDescriptor.TurretDescriptorList` 1874 条、1874 个不同炮塔各 1 条；1265 个管理器（1198 纯双轴 / 64 混 Unit / 2 混 Bombardier / 1 混两者）；1265/2204 单位。无别的类引用。
- **出边**：MountedWeaponDescriptorList 2728 → 2728 个不同挂载（0 共享；全库只有本类这 2728 条引用）；长度 1:1145 / 2:611 / 3:111 / 4:7。UnitIdle 1709 → 4 对象（#59092 1010、#59363 281、#59014 251、#59048 167）；165 未写；另有未引用 #114670。
- **AngleRotationMax**：17 值 / 全整度；2π=1509、180°=86、315°=69、220°=63、15°=54、80°=34、90°=20、120°=9、45°=8、60°=6、200°=4、5°=3、340°=3、270°=2、240°=2、30°=1、345°=1；无 >2π、无 0。T-34 = 6.283185482 = 360°。
- **俯仰**：Min −10° 1596、−75° 63、−30° 30、−45° 6、−20° 3、−5° 1（缺省 175）；Max 45° 735、75° 541、25° 502、10° 62、90° 29、30° 2、85° 1、80° 1、89° 1；全 Max>Min。BasePitch 10° 364、85° 27、30° 2、25° 2、2° 1。Base 135：90° 54、180° 30、−90° 16、−180° 8、−45° 5、45° 4、270° 2、120° 2…；范围 −180°..315°。
- **VitesseRotation**：10 值（见 §2.1C）。T-34 主 0.523599=30°/s、副 2.617994=150°/s。
- **Tag/TagIndex**：14 值 tourelle1..14（1256/485/59/23/19/13/7/4/2/2/1/1/1/1）；后缀==TagIndex 1874/1874；无明显重复；41 座 ≠ 列表下标+1（23 管理器）。Tag↔OperatorId 1874/1874 恰好 1 个（1873 TCosmeticTurretOperatorDesc + 1 铰链算子，对应炮塔 #55676 `Unit_AH1_Cobra_Sidewinder`）。
- **算子对账**：MaxYAngle == MaxPitch 1873/1873；MinYAngle（有值）== MinPitch 1698/1698，另 175 两边同缺省；84 operator 的 MinZ/MaxZ = ∓/±Max/2（364 塔）；**360° ↔ 无 Z**：1509 座 360° 算子全无 Z 限位；364 受限弧全有；另 1 座受限 220° #55676 为铰链算子。
- **NbFX**：见 §2.1E；1198 个纯双轴模板中 max 动作槽号 == max NbFX（1198/1198）；9K33 #47467=4→1..4、2K22 #47375=2→1,2、BM-24M=12→1..12。
- **物理属性名**：各 1025、成对 0 例外；suffix == TagIndex 1025/1025；TFiringHappening 161 个全带这对、全部只在 `weapon_effet_*` 的 `tir_c` 动作子树里（1695 个动作键，非武器动作 0）。
- **OwnerTurn / 车体**：`OwnerTurnHisChassisVerticallyToAttack` 仅 `TTurretUnitDescriptor` 声明（576/807 用）；本类 1874 例 0 个有；1265/1265 含本类单位 `ManageUnitOrientation=True`。
- **T-34**：见 §4（全部对象 id 都从 `everything.ndfbin` 直接读出）。
- **旧档复核**：`docs/modules/01-weapons.md` 写"Tag 后缀与 TagIndex 仅 6/1874 不一致"→ 逐实例重算 **0/1874**；旧说法不再引用。

## 8. 实验规格（全部 `not_run`）

| id | what | 预期 / 判读 |
|---|---|---|
| TTA-E1（旧 E5） | 克隆 `Unit_T34_85M` 主炮塔 `#53659`，`AngleRotationMax` 6.283185→0.523599；分别攻击相对车体正前 ±10°/±20°/±30° 的静止目标；对照设 `AngleRotationBase=0.523599` | ±15° 内炮塔可跟、±20° 外转车体 → 总弧；±30° 内仍可跟 → 半角语义（现证据指向总弧） |
| TTA-E2（旧 E6） | `#53659` `VitesseRotation` 0.523599→2.617994；测转 90° 耗时 | 约 3.0 s→0.6 s（5 倍） |
| TTA-E3 | `#53659` Max=1.570796(90°)、Base=1.570796(90°) → 射界 45..135°（以右方 90° 为中心）；再设 BasePitch=0.436332(25°) | 验证弧心语义与 BasePitch 是否静止仰角 |
| TTA-E4 | 克隆 `#53660`，只改 `Tag='tourelle1'`、`TagIndex=1`（不改 operator） | 观察是否改用 tourelle1 骨骼/限位或失去外观旋转；再对照同步改 operator 的一组 |
| TTA-E5 | `Unit_9K33_OSA #47467`（NbFX4）改 NbFX=1；`#47375`（NbFX2、2 挂载）改 1；开火 | 预期只剩槽 1；PHL-81 #54367 20→1 已有"其他发射点不参与轮换"记录，但未做图像验收 |
| TTA-E6 | 克隆 T-34，替换 `UnitIdleManagerDescriptor`（#59092 Spread80 ↔ #59363 180 ↔ #59048 DCA）或删除；看无目标扫视 | 验证 Spread 是否角度、WaitMin/Max 是否停顿、multiplier 是否速度倍率、缺省是否无扫视 |
| TTA-E7 | 克隆 `#53660`，改 `TargetPosition…='TargetPositionTurret1'` / `FlyingTime…='FlyingTimeAndHit1'`，保留 TFiringHappening #81184 旧名；对 MG 开火 | 看命中点/起点是否错位；验证 n 的绑定和成对 |
| TTA-E8 | 向 `#53659` 加 `OwnerTurnHisChassisVerticallyToAttack=True` 后重打包 | 预期校验器报"未注册字段"/不生效（rd_mod 的 VitesseRotation 先例） |

> 以上**均未执行**：子 Agent 不启动游戏。建议按 `docs/modules/EXPERIMENT_LOG.md` 的统一测试通道执行并回填。

## 9. 未决问题

1. **`TagIndex` 的引擎用途**：与 Tag 后缀、物理属性名后缀 100% 一致，但 41 例 ≠ 列表下标；已排除"FX 槽号"和"SalvoStockIndex"。可能只是编号/调试或影响关键部位索引，需运行时/反汇编。
2. **1.1 系数** 的来源 / 是否真的缩小 9%；`AngleRotationBase` 的正负方向约定、>π 是否取模，未实测。
3. **缺省值**：`MinPitch` 缺省=0、`BasePitch`/`Base` 缺省=0 是数据 + 外观算子一致的强推断，未引擎验证。`BasePitch` 真正用途（静止仰角 vs 俯仰中点）未定。
4. **`UnitIdleManagerDescriptor` 字段语义 / 单位**（Spread 是否角度/半角、WaitMin/Max 是否停顿、UseCustomVerticalAngles 的 1–25° 怎么用）无文档/运行时证据；165 个未填炮塔的行为、#114670 为何未被引用也不知道。
5. **物理属性名的引擎消费**：只确认 161 个 `TFiringHappening` 都在 `tir_c` 动作、带同名对；为什么只有 1025/1874 座炮塔设值、其余默认是什么未定。
6. **NbFX 超出已有槽/节点时的失败模式**（崩溃/静默跳过/轮换）未实测；`VitesseRotation` 是否也作用于俯仰（类内没有俯仰速度字段）未实测。
7. **越界车体补位**是否完全由 `ManageUnitOrientation` 控制、是否还有别机制，未实测。

## 10. 来源

**仓库内（已读）**

- `docs/modules/01-weapons.md` §TTurretTwoAxisDescriptor（旧浅层档案，本次复核并纠正）
- `docs/NDF_WEAPONS.md` §附：炮塔/射界字段（2026-11-27）
- `docs/UNIT_AUTHORING_GUIDE.md` L272（手册项目别名 `tturrettwoaxisdescriptor_53659`）
- `docs/UNIT_SCHEMA.md`（`TUnitIdleManager*` 字段清单）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md` §Turret gameplay limits / §Cosmetic rotation
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md` §Display units versus stored units
- `archive/research/rd_mod-src/fpv.md` §3.25（写错类被构建器拒绝；克隆 Ratel 双轴、180°/−90..90°/31.4159 rad/s）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §4 武器链
- `archive/research/rd_mod-src/development/tools/runtime/weapon_targets/aps.py` L54–60, 67, 103；`verify_data.py` L142–147
- `archive/research/rd_mod-src/development/logs/2026-12-05/two-unit-trial-0.2.0/NOTES.md` L11（NbFX 20→1）
- `archive/research/rd_mod-src/development/README.md` L170–172（NbFX 20→1；同轴 MG 复用 FX 标签）
- `archive/shelved/docs/FIELD_GLOSSARY.md` §炮塔（旧人工词表）
- 本次重算：`data/ndf/everything.ndfbin` via `core/ndf.py`（只读脚本在 `%TEMP%`）

**社区 / 外部**

- WGRD Mod Toolkit 参数页（本地已存档，同上 mounts-loadouts.md / values-and-ownership.md）
- WARNO Data Dictionary（后继作、同名字段；已抓镜像全文）— <https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary>：`AngleRotationMax` 单位弧度、`angle_degrees = angle_radians*180/pi`；`AngleRotationMaxPitch` = maximum turret elevation；`AngleRotationMinPitch` = minimum turret depression；`VitesseRotation` = traverse speed, presumably radians per second
- WARNO Modding Steam 讨论（改同轴 MG 的例子：同名 `TTurretTwoAxisDescriptor`，`AngleRotationMax=0.0174532925`、`VitesseRotation=0.6*1.5707963`；仅搜索片段，整页抓取超时）— <https://steamcommunity.com/app/1611600/discussions/1/3415432483395492555/>
- 百度贴吧《战争游戏 mod 制作基础教程》（称 `TTurretTwoAxisDescriptor` 为"双轴炮塔描述器"、按下属武器判断炮塔；页面 403，仅搜索摘要）— <https://jump2.bdimg.com/p/7218891474?pn=2>
- 搜过但未找到 WGRD 官方 schema 文档：关键词 `TTurretTwoAxisDescriptor` / `AngleRotationMax` / `AngleRotationMinPitch` / `VitesseRotation` / `NbFX` / `TagIndex` / `UnitIdleManagerDescriptor` / `wrappedBearingFromBase` / `turret traverse`

---

## 审计补录 · 数据依据（2026-12-22）

- 数据依据（本地从正版游戏提取的 data/ndf/everything.ndfbin，SHA-256 6b829a65…9dc2c8；2026-12-22 来源审计补录）：数据总览（2026-12-21 用 core/ndf.py 重算 data/ndf/everything.ndfbin）：TTurretTwoAxisDescriptor 1874 个实例，id 47329–57746；13 个声明属性（prop id 762–773、886）；实例上实际出现的属性恰为这 13 个（无未声明、无声明未用）。
