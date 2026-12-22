# TUnitIdleManagerDCADescriptor · 单位待机管理器·防空描述符（DCA 防空炮塔待机扫视）

| 项 | 值 |
|---|---|
| 类名 | `TUnitIdleManagerDCADescriptor`（单位待机管理器·防空描述符；DCA＝防空炮塔的待机扫视） |
| 规模 | **1** 个实例（#59048）；**5** 个声明属性（全部 Float32，id 1078–1082），无未声明属性，无 ObjectReference |
| 状态 | `needs_test`（档案完成；9 条实验规格 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（数据/引用/分布/字段布局/公式来自全量复算 + WarGame3.exe 只读静态反汇编；未实机） |
| 档案 JSON | [TUnitIdleManagerDCADescriptor.json](../../../data/modules/deep/TUnitIdleManagerDCADescriptor.json) |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-idle-dca` · 2026-12-22 |

## 0. 一句话

**防空车（高炮 / 防空导弹发射车）的炮塔“待机扫掠”配置**：全库只有 **#59048** 一个对象，5 个 Float32：`Spread=180`、`WaitMin=2`、`WaitMax=4`、`TurretRotationSpeedMultiplier=0.5`、`VerticalAngleMax=10`；被 **167 座** `TTurretTwoAxisDescriptor` / **157 个** `TWeaponManagerModuleDescriptor` / **157 个单位**（23 国）共享，覆盖全部 62 个 Anti-Aircraft Artillery、93/94 个 Anti-Aircraft Missile、1 个 ADATS、1 个 SU-57-2。

它是 `TUnitIdleManagerWatchForwardDescriptor` 的 **C++ 子类**：水平、等待、倍率沿用 WF；但默认俯仰 **不是**固定 `BasePitch`，而是在 `BasePitch..MaxPitch` 之间随机抬炮扫天；NDF 里只声明 5 个属性，**没有** `UseCustomVerticalAngles` / `VerticalAngleMin`，`VerticalAngleMax=10` 在默认分支不读。**不是雷达/探测/扫描模块**。

## 1. 它做什么、引擎何时用它

它是 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor` 引用的子对象（不是 module，不在 `TurretDescriptorList` 里），只负责**炮塔空闲时的姿态扫掠**。

```text
TUniteAuSolDescriptor.Modules["WeaponManager"]
  → TModuleSelector.Default
    → TWeaponManagerModuleDescriptor.TurretDescriptorList[i]
      → TTurretTwoAxisDescriptor
          └ UnitIdleManagerDescriptor → TUnitIdleManagerDCADescriptor #59048  ← 本类
```

**数据事实（全量复算，2026-12-22）**

- 全库 126,019 个对象里本类恰 **1** 个对象 #59048；入边 **167** 条，全部来自 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor`；**出边 0**（5 个属性全是标量）→ 本类对象页没有子模块。
- 167 座炮塔 → 157 个 `TWeaponManagerModuleDescriptor` → 157 个单位。147 个单位 1 座炮塔，10 个单位 2 座炮塔；这 10 个单位的 `Tag` 都是 `tourelle1` + `tourelle2`。
- 167/1874 座双轴炮塔（8.91%）、167/1709 座已填 idle manager 的炮塔（9.77%）、157/2204 个地面单位（7.12%）、157/2008 个有 `WeaponManager` 的地面单位（7.82%）。
- 157 个单位覆盖 23 国（URSS 13、POL 11、RDA 11、YUG 10、NK 9、TCH 9、FIN 8、US 8、SWE 7、FR/ISR/SA/CHI/UK/RFA/ITA 各 6、HOL/DAN/JAP/ROK 各 5、NOR 4、CAN 3、ANZ 2）。
- 157/157 个 WM 内的全部炮塔都指 #59048（无混合 manager、无缺失）。全部 DCA 炮塔的 `AngleRotationBase` 都缺省（=0，车体正前）。

**角色分布（用 `TTypeUnitModuleDescriptor.TypeUnitValue/HintToken`）**

| 角色（数据标签） | DCA 单位数 | 备注 |
|---|---:|---|
| `TypeUnitValue=11` Anti-Aircraft Artillery | **62 / 62** | 全部该类都用 DCA（高炮/自行高炮） |
| hint `12461993528` Anti-Aircraft Missile（无 TypeUnitValue） | **93 / 94** | 唯一例外 `Unit_Patriot #19664`（WM #40265 → turret #52436，`UnitIdleManagerDescriptor` 未填） |
| hint `49352906619565` Air Defense Anti-Tank System（无 TypeUnitValue） | **1 / 1** | `Unit_M113_ADATS` |
| `TypeUnitValue=25` Fire Support Vehicle | **1 / 41** | `Unit_ITPSV_SU_57_2 #19127`（SU-57-2 自行高炮，被数据标成 FSV） |

防空直升机（Anti-aircraft Helicopter / ATGM/AA Helicopter）**不用 DCA**（部分用 WF #59092，其余无 manager）。所以“DCA 防空”应理解为**地面防空车**的待机姿态配置，不是通用防空模块。

### 1.1 引擎怎么用它（WarGame3.exe 只读静态；未实机）

`TTurretTwoAxis` 运行时对象 +0x2A0 内嵌 `TUnitIdleManager` 子对象，初始化 `0xDABB60` 把炮塔描述符 +0x64 的 manager 指针抄到运行时 +0x2A4（WF 深档已证）。之后按描述符虚函数分派。

**运行期继承链**：`TUnitIdleManagerDCADescriptor → TUnitIdleManagerWatchForwardDescriptor → TUnitIdleManagerDescriptor`（抽象基类，无 NDF 实例）。类注册 `0xDA2D80` 以 `[0x2050930]`（WF 类描述符）为父类创建 DCA 类（global `[0x2050938]`，大小 **0x28**，ctor `0xDAE720`，vtable **0x19CD978**，14 槽）。

**vtable 对照**（DCA 0x19CD978 vs WF 0x19CD908）：

| 槽（字节） | WF | DCA | 作用 |
|---|---:|---:|---|
| 0 | 0xD9E1D0 | 0xD9E0B0 | 类特定 deleting destructor |
| 2 | 0xDB69A0 | 0xDB6990 | 类描述符 getter（不是待机行为） |
| +0x28（槽 10） | 0x6DAC90 | **同 0x6DAC90** | `TurretRotationSpeedMultiplier`：`fld [this+0x18]`；基类默认 1.0（0xC9FB70） |
| +0x2C（槽 11） | 0xDB6F10 | **同 0xDB6F10** | 等待/调度：`wait = WaitMin + (WaitMax−WaitMin)×U` → 0xD949E0；type=1 经 +0x30 取角 → 0xD93B60 |
| +0x30（槽 12） | 0xDAEDD0 | **0xDAEC50** | 取待机水平+俯仰目标角 |
| +0x34（槽 13） | 0xDA9C90 | **0xDA9C70** | 俯仰基准/特例值（仅 `[arg1+8]≠0` 分支调用） |

> 槽 3–11 同地址；槽 0、2 是类特定代码，不参与待机姿态。**待机行为差异只在槽 12 与 13**。

**DCA 的 0xDAEC50 公式（指令级）**

```text
U  = 0xBB58C0()                      # 随机助手；按调用形态推测 [0,1) 均匀
# 水平（yaw）——与 WF 0xDAEDD0 逐指令同构
spread_rad = Spread × 0.017453292     # π/180 → Spread 是“度”
half       = 0.5 × min(spread_rad, AngleRotationMax)   # 见 [turret+0x7c]→[+0x50]
base_yaw   = AngleRotationBase        # +0x54，vtable+0x44 → 0xD9F730 读；缺省 0
yaw        = base_yaw + (2U − 1) × half

# 俯仰（pitch）——DCA 与 WF 的关键区别
if [this+0x24] != 0:                  # UseCustomVerticalAngles；DCA 原版恒 0
    lo = clamp(VerticalAngleMin°×π/180, MinPitch, MaxPitch)   # [this+0x1c]
    hi = clamp(VerticalAngleMax°×π/180, MinPitch, MaxPitch)   # [this+0x20]
    pitch = clamp(lo + U2×(hi−lo), MinPitch, MaxPitch)        # 与 WF 的 true 分支同构
else:                                 # DCA 原版永远走这里
    base  = AngleRotationBasePitch    # 0xDAFF80 → [turret+0x200]；缺省 0
    maxp  = AngleRotationMaxPitch     # 0xDB0020 → [turret+0x1FC]
    minp  = AngleRotationMinPitch     # 0xDB00C0 → [turret+0x1F8]
    pitch = clamp(base + U2×(maxp−base), minp, maxp)   # ★ WF 这里改成 base..base（固定）
```

要点：

- **水平与 WF 相同**：`Spread` 是度、总张角；有效半角被 `AngleRotationMax/2` 截断；中心是 `AngleRotationBase`（DCA 全部缺省 0 = 正前）。
- **默认俯仰是 DCA 的独特处**：WatchForward 在 `UseCustomVerticalAngles=False`（缺省）时俯仰固定在 `BasePitch`；DCA 在相同 flag=0 时，`pitch = ` 在 `[BasePitch, MaxPitch]` 内随机取（夹在 `MinPitch..MaxPitch`）。这就是“对空抬炮扫天”的待机行为。
- **DCA 的 NDF 没有 flag 字段**：5 个声明属性里没有 `UseCustomVerticalAngles`（+0x24）也没有 `VerticalAngleMin`（+0x1c）；ctor 0xDAE720 把 7 个槽全部清 0 → 原版 #59048 永远走 `else` 分支。它声明的 `VerticalAngleMax=10`（+0x20）**只在 `if` 分支（flag≠0）才会被读**，所以原版不生效（静态确定；DCA-T2 可证伪）。
- **槽 +0x34（DCA 0xDA9C70）**：0xDB6F10 入口 `cmp byte [ecx+8],0; jne 0xDB7062` 的分支里经 vtable+0x34 调用。DCA 的 0xDA9C70：若 `[arg1+8]≠0` 返回 `0.0`，否则调 0xDAFF80 返回 `BasePitch`；WF 的 0xDA9C90 无此判断、恒返回 `BasePitch`。`arg1` 的语义、`byte+8` 的含义与触发语境未定位（见 open questions）。
- **字段布局**（运行时）：+0x0c Spread / +0x10 WaitMin / +0x14 WaitMax / +0x18 TurretRotationSpeedMultiplier / +0x1c VerticalAngleMin / +0x20 VerticalAngleMax / +0x24 UseCustomVerticalAngles(Bool)。WF 的字段注册 0xDB06D0 只挂到 `[0x2050930]`（WF）；**没有找到 DCA 单独的字段注册函数**。DCA 的 5 个 NDF 属性（id 1078–1082）按继承/同名落入父类槽（推断）；+0x1c / +0x24 保持 ctor 默认 0。

### 1.2 它不是什么

- **不是雷达/探测/扫描模块**：没有 radar/detection/scan/range 字段，0 出边，不引用 `TModernWarfareScannerModuleDescriptor` / `TScannerConfigurationDescriptor` 等；所谓“扫”只是炮塔姿态。是否影响发现时间，DCA-T7 可证伪。
- **不是状态机**：`TStateEngineModuleDescriptor.InitialStateId="UnitIdle"` 是单位状态机初态；本类只是炮塔子对象。`TUniteBehaviourDescriptor.IdleLookProba=0.03` 是另一套，无引用。
- **不是 `TTurretTwoAxisDescriptor.VitesseRotation`**：那是战斗瞄准角速度（rad/s）；本类只给一个倍率（0.5）。
- **不是 `TCriticalEffect_ReduceRotation.TurretRotationSpeedMultiplier`**：同名但无关。
- **不是“增加雷达/扫描字段的新类”**：核对结果是它 5 个字段全部与 WF 的 5 个字段同名（Spread / WaitMinInSeconds / WaitMaxInSeconds / TurretRotationSpeedMultiplier / VerticalAngleMax），没有雷达/扫描字段；其“防空”来自**成员函数覆盖**（俯仰默认扫掠）与数据用途，而不是新字段。

## 2. 唯一实例与 5 个声明属性

### 2.1 唯一实例 #59048

| 属性 | 类型 | 属性 id | 值 |
|---|---|---:|---:|
| `Spread` | Float32 | 1078 | **180.0** |
| `WaitMinInSeconds` | Float32 | 1079 | **2.0** |
| `WaitMaxInSeconds` | Float32 | 1080 | **4.0** |
| `TurretRotationSpeedMultiplier` | Float32 | 1081 | **0.5** |
| `VerticalAngleMax` | Float32 | 1082 | **10.0** |

- 5/5 全填、无未声明属性；无 `ClassNameForDebug` / `_ShortDatabaseName`；无 debug 名，定位只能靠 id。
- NDF 类 index 178；没有 ObjectReference/List/Map，所以对象页没有子模块。
- 与 WF 的 7 属性相比，本类 NDF 少 `UseCustomVerticalAngles`、`VerticalAngleMin`；这 2 个在 C++ 对象里是 ctor 清 0 的槽（见 §1.1）。

### 2.2 覆盖 / 集群

| 指标 | 值 |
|---|---:|
| 总对象 / 类 / 属性 | 126,019 / 375 / 1,996 |
| 本类实例 | **1**（#59048） |
| 入边 | **167**（全部 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor`，每塔 1 次，无其它类） |
| 出边 | **0** |
| 涉及 `TWeaponManagerModuleDescriptor` | **157**（每 WM 1 个 DCA 炮塔组，1 或 2 塔） |
| 涉及 `TUniteAuSolDescriptor` | **157**（每单位 1 个 WM） |
| 地面单位占比 | 157 / 2,204 = **7.12%** |
| 双轴炮塔占比 | 167 / 1,874 = **8.91%** |
| 已填 idle 炮塔占比 | 167 / 1,709 = **9.77%** |
| 全库 idle manager 分布（塔） | #59092 WF 1010；#59363 WF 281；#59014 Artillerie 251；**#59048 DCA 167**；缺省 165 |

### 2.3 引用 DCA 的炮塔画像（167 座）

| 字段 | 分布 |
|---|---|
| `AngleRotationMax` | **360° ×166**，**180° ×1**（仅 `Unit_Stormer_HMV_UK #19887` 的 `#53520`） |
| `AngleRotationBase` | **全部缺省（0 = 车体正前）** |
| `AngleRotationMinPitch` | −10° ×166，−5° ×1（`Unit_AMX_13_DCA #18672` 的 `#47559`） |
| `AngleRotationMaxPitch` | **75° ×122、45° ×43、85° ×1（#47559）、25° ×1（`Unit_VTT_323_AA #20145` 的 `#54763`）** |
| `AngleRotationBasePitch` | **10° ×156**，**缺省（0）×11**（单位：GMC M450、Lvrbv 701×2、NASAMS、NM 195、Quadruinata ACM 52 ITA、SPADA ITA、Type 83 SPAAG NK、VTT-323 AA、Wolverine CAN×2） |
| `VitesseRotation` | 60°/s ×105、80°/s ×55、150°/s ×6、30°/s ×1 |
| `Tag` / `TagIndex` | `tourelle1` / 1 ×157；`tourelle2` / 2 ×10 |
| `NbFX` | 4×87、2×49、1×23、3×6、6×2 |
| `MountedWeaponDescriptorList` 长度 | 1 ×157、2 ×10 |
| 不同 `TMountedWeaponDescriptor` / `TAmmunition` | 177 / 110 |
| 两座 DCA 炮塔的单位 | 10 个：`Unit_Flakpanzer_Gepard_A2 #19046`（#49373/#49374）、`Unit_Hybnerit_ZU232S #19095`（#49622/#49623）、`Unit_Lvrbv_701 #19306`（#50708/#50709）、`Unit_Machbeth #19514`（#51664/#51665）、`Unit_PGZ95_CHI #19618`（#52197/#52198）、`Unit_Sopel #19868`（#53421/#53422）、`Unit_Stormer_HMV_UK #19887`（#53519/#53520）、`Unit_Strop_2 #19900`（#53587/#53588）、`Unit_VTT_323_AA #20145`（#54763/#54764）、`Unit_Wolverine_CAN #20167`（#54869/#54870） |

> 所以原版 DCA 的效果统一是：**车体正前 ±90° 水平扫掠**（167 座全部因 Spread=180 与 clamp 得 ±90°），**仰角从 BasePitch（多为 10°，11 座为 0）到本塔 MaxPitch（75° 最多，45°/85°/25° 少量）随机**。

## 3. 字段详解（5/5）

### 3.1 `Spread` — 度、总张角、绕 AngleRotationBase（id 1078）

- **含义**：待机环视的水平扇形总张角（度）。`yaw = AngleRotationBase + (2U−1) × 0.5 × min(Spread×π/180, AngleRotationMax)`（0xDAEC50 与 0xDAEDD0 的水平段一致）。
- **典型**：1/1 = **180.0** → ±90°；167 座引用塔 166 座 360°、1 座 180°，因此有效半角都恰好 90°。**全部** `AngleRotationBase` 缺省 0 → 原版 DCA 都是前方半圆。
- **改法**：写度：180→±90°，90→±45°，360→±180°（但会被 `AngleRotationMax/2` 截断）。不是弧度（写成 1.57 只会是 1.57°）；也不是半角、不是命中散布、不是射程/探测半径。
- **坑**：改宽前先看炮塔 `AngleRotationMax`；想真全向需 `AngleRotationMax=2π`。中心是 `AngleRotationBase`，不是当前炮管朝向。

### 3.2 `WaitMinInSeconds` / `WaitMaxInSeconds` — 待机停留区间（秒，id 1079/1080）

- **含义**：0xDB6F10 读 [this+0x10] / [this+0x14]，`wait = WaitMin + (WaitMax−WaitMin)×U`（0xBB58C0）→ `0xD949E0` 写状态 2 的等待秒数。是两次待机选向之间的随机停留。
- **典型**：`2.0 / 4.0` → 期望 3 s。
- **改法**：单位秒；**必须 Min ≤ Max**（无夹紧）；Min=Max 得固定节拍。想更急/更慢同步改两端。等待是“选到新方位后驻留”，实际周期还要加转动时间。
- **未证**：先转后等还是先等后转、状态标签 1/2/3 的确切含义；DCA-T5。

### 3.3 `TurretRotationSpeedMultiplier` — 待机转速倍率（×，id 1081）

- **含义**：基类槽 +0x28 的 0xC9FB70 是 `fld1; ret`（=1.0）；WF 与 DCA 都覆盖为 0x6DAC90：`fld [this+0x18]; ret`。是待机转动速度倍率（不是角速度）。
- **典型**：**0.5**。引用塔的 `VitesseRotation` 为 60/80/150/30 °/s；若按“倍率×VitesseRotation”理解 → 待机 30/40/75/15 °/s（未实机）。
- **改法**：写倍率（1.0=原速，0.25=四分之一）。不要写到 `VitesseRotation`（那里是 rad/s）。
- **未证**：具体乘法消费点（水平/俯仰/加减速/是否战斗时生效）待 DCA-T6；getter 覆盖与 0.5 值是确定的。

### 3.4 `VerticalAngleMax` — 被声明的 WF 字段，但默认 DCA 路径不读（id 1082）

- **含义**：对应 WF 的 `VerticalAngleMax`（+0x20 槽）。DCA 的 0xDAEC50 只有 `[this+0x24] != 0` 才读 `[this+0x1c]`/`[this+0x20]`；DCA 的 NDF **没有** `UseCustomVerticalAngles`，ctor 把 +0x24 清 0，因此原版对象恒走 false 分支：
  `pitch = clamp(BasePitch + U×(MaxPitch−BasePitch), MinPitch, MaxPitch)`，读的是**炮塔** `AngleRotationMaxPitch`（+0x1FC）/ `AngleRotationBasePitch`（+0x200）。**不读 VerticalAngleMax**。
- **典型**：仅 **10.0**。DCA 真正的仰角范围：BasePitch 10°（156 座）或 0（11 座）→ MaxPitch 75°/45°/85°/25°。
- **改法**：不要只改它以为能把仰角限制在 10°；默认分支不读（DCA-T2 验证）。要缩/扩 DCA 的实际待机仰角，改炮塔的 `AngleRotationMaxPitch`（上限）与 `AngleRotationBasePitch`（下限）——**会同步改变实战仰角限位**；只想改待机仰视请改用 WatchForward 类实例并设 `UseCustomVerticalAngles=True` + `VerticalAngleMin/Max`（度）。往 DCA 加 `UseCustomVerticalAngles` / `VerticalAngleMin` 会被 strict schema 拒绝（DCA 只声明 5 个属性）。
- **坑**：VerticalAngleMax=10 是“DCA 套用 WF 字段布局留下的第 5 个已声明槽”，不是 DCA 仰角上限；别把它与 WF 的 VerticalAngleMin=0/VerticalAngleMax=10 混。

## 4. 引用关系、共享

### 4.1 入边 / 出边（全库 ObjectReference 递归扫描）

| 方向 | 来源/目标 | 条数 | 说明 |
|---|---|---:|---|
| **入** | `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor` | **167** | → #59048；每座炮塔 1 次；无其它类/字段 |
| **出** | — | **0** | 5 个属性全 Float32；无 ObjectReference/List |

### 4.2 共享（非常重要）

- #59048 被 **157 个单位 / 157 个 WM / 167 座炮塔**共享。**没有 per-unit 副本**。
- 同单位多塔共用一个：10 个双 DCA 炮塔单位两座都指 #59048（见 §2.3 表）。
- 单位级一致性：157 个 DCA 单位中 0 个混用其它 idle manager，0 个“部分炮塔有 manager、部分没有”；157 个 WM 的全部炮塔都是 DCA。
- 克隆单位本身 **不会** 克隆 manager（仍指向原对象）；要改一辆车请克隆 #59048 → M′ → 改 → 把该单位炮塔的 `UnitIdleManagerDescriptor` 指到 M′。
- 对比：WF #59092 1010 塔/702 单位、#59363 281/201、Artillerie #59014 251/172；DCA 是地面防空专属的第四款（167/157）。

## 5. 样本链（可直接核对）

| 单位 | 单位 id | 武器管理器 selector | WM | 炮塔 | 说明 |
|---|---:|---:|---:|---|---|
| `Unit_FlakPz_Shilka` | 19043 | 23524 | 36914 | **49361** | 4 门高炮；NbFX=4；MaxPitch=75°、BasePitch=10°、Vitesse=60°/s |
| `Unit_Shilka` | 19855 | 28262 | 41265 | **53349** | 同型不同国；MaxPitch=75°、BasePitch=10° |
| `Unit_AMX_13_DCA` | 18672 | 21194 | 34733 | **47559** | MinPitch=−5°、MaxPitch=85°、BasePitch=10°、Vitesse=80°/s |
| `Unit_2K22_Tunguska` | 18636 | 20914 | 34462 | **47375** | 1 塔 2 个 mount（导弹+炮）；MaxPitch=75°、BasePitch=10° |
| `Unit_2K22M_Tunguska_M` | 18635 | — | — | — | DCA 单位（URSS） |
| `Unit_9K33_OSA` | 18653 | 21049 | 34588 | **47467** | 防空导弹发射车；BasePitch=10° |
| `Unit_Flakpanzer_Gepard_A2` | 19046 | 23540 | 36930 | **49373 / 49374** | 双 DCA 炮塔样本（tourelle1/tourelle2） |
| `Unit_M48A3_Chaparral` | 19428 | 25759 | 38977 | **51262** | SAM |
| `Unit_M163A1_VADS` | 19382 | 25503 | 38721 | **51046** | 高炮 |
| `Unit_M1097_Avenger` | 19319 | 25179 | 38397 | **50768** | SAM |
| `Unit_ITPSV_SU_57_2` | 19127 | 24063 | 37364 | **49805** | TypeUnitValue=25 Fire Support Vehicle，但用 DCA |
| `Unit_Tor_URSS` | 20011 | 29136 | 42099 | **54134** | SAM |
| `Unit_PGZ95_CHI` | 19618 | 26882 | 40028 | **52197 / 52198** | 双 DCA 炮塔（CHI） |
| `Unit_Patriot` | 19664 | — | 40265 | **52436** | AA Missile 中唯一未填 `UnitIdleManagerDescriptor` 的炮塔（不是 DCA） |

示例读取路径（/unit）：`Unit_FlakPz_Shilka #19043 → Modules['WeaponManager'] #23524 → Default #36914 → TurretDescriptorList[0] #49361 → UnitIdleManagerDescriptor #59048`。

社区先例：`archive/research/rd_mod-src/.../XJU9_ZTZ_99A_CHI.unit.wsd` L752–759/L780 等只内联了 `TUnitIdleManagerWatchForwardDescriptor`（80/1/4/0.25）并在同车第二塔用引用共享；**没有找到社区 WSD 里新建 DCA 的例子**。这符合“原版 DCA 只在防空车、mod 作者一般照抄 WF”的现状。

## 6. 怎么用 / 怎么改

1. **看**：单位 → `Modules['WeaponManager']` → selector.Default → `TWeaponManagerModuleDescriptor` → `TurretDescriptorList[i]` → `UnitIdleManagerDescriptor` → 本类对象页（5 个标量，无子模块）。
2. **选模板**：要地面防空车待机 = DCA #59048；普通车辆/侦察 = WF #59092/#59363；自行火炮 = Artillerie #59014。要“待机固定仰角”的默认行为，用 WF 的 #59092（DCA 会默认扫仰角）。
3. **只改一辆车**：
   - ① clone 目标炮塔（或整单位），不要动原对象；
   - ② clone #59048 → M′（5 个 Float32 的叶对象，无子对象要 clone）；
   - ③ 改 M′：Spread / WaitMin / WaitMax / TurretRotationSpeedMultiplier（VerticalAngleMax 改了不影响默认俯仰）；
   - ④ 把目标 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor` 指到 M′（双 DCA 炮塔单位两座都换，保持统一）；
   - ⑤ 校验 → 保存。
4. **常见目标**：
   - 更窄前景：Spread=90（±45°）或 40（±20°）；
   - 全向：Spread=360（±180°；炮塔需 360°）；
   - 更慢：TurretRotationSpeedMultiplier=0.25；
   - 更久停留：WaitMin/WaitMax=4/6（Min≤Max）；
   - 更窄仰角扫掠：改**炮塔** `AngleRotationMaxPitch`（上限）/ `AngleRotationBasePitch`（下限）——会同时改实战瞄准仰角；
   - 只想改待机俯仰而不动战斗射界：改用 WatchForward 类实例，设 `UseCustomVerticalAngles=True` + `VerticalAngleMin`/`VerticalAngleMax`（度）；见下文坑 4。
5. **不要**：就地改 #59048（影响 157 单位）；把它当弧度；只写 VerticalAngle* 不设 flag（在 DCA 里 flag 根本未声明）；加未声明字段/雷达字段；把它当状态机/侦察模块；给 DCA 添 `VerticalAngleMin`（strict 校验拒）。

## 7. 坑（15 条）

1. **共享不可就地改**：#59048 → 157 单位 / 167 座塔（全部 DCA 防空车）。先 clone #59048 → M′ → 改 → 换目标炮塔引用；clone 单位不会 clone manager。
2. **NDF 只有 5 个属性，不是 7 个**：没有 `UseCustomVerticalAngles`、`VerticalAngleMin`；加它们会被 strict schema 拒。它并不是“WF + 新字段”，而是独立 NDF 类 + 运行期子类。
3. **别把 DCA 当 WF**：默认俯仰明显不同——WF flag=0 固定 `BasePitch`；DCA 0xDAEC50 在 `BasePitch..MaxPitch` 随机仰扫。把 DCA 换成 #59092 会把抬炮扫天变成固定 10°（多数塔）。
4. **VerticalAngleMax=10 不是有效仰角上限**：DCA 默认分支不读它；读的是炮塔 `AngleRotationMaxPitch`（0xDB0020）与 `AngleRotationBasePitch`（0xDAFF80）。原版实际扫 10°..75°（或 0..45° 等）；不要用 10 推断。
5. **要改 DCA 的实际仰角**：改炮塔的两个 pitch 字段（BasePitch→MaxPitch）；这会同步改实战瞄准/射界。若只想待机限制，换 WF 类并用 flag+VerticalAngleMin/Max；不要只改 DCA 的 VerticalAngleMax。
6. **11 座塔缺 BasePitch（按 0）**：GMC M450、Lvrbv 701（两塔）、NASAMS、NM 195、Quadruinata ACM 52 ITA、SPADA ITA、Type 83 SPAAG NK、VTT-323 AA、Wolverine CAN（两塔）。不能假设它们从 10° 起扫。
7. **Spread 是度、总角**：180⇒±90°，不是 ±180°、不是弧度；有效半角=0.5×min(Spread°,AngleRotationMax°)。167 座塔 166 座 360°、1 座 180°；全部 Base=0 → 都是前方 ±90°。
8. **WaitMin/WaitMax 无夹紧**：必须 Min≤Max；单位秒；等待是停留而非周期（要加转动时间）。Min=Max 是固定节拍。
9. **倍率不是角速度**：TurretRotationSpeedMultiplier 是 0.5（×）；`VitesseRotation` 是 rad/s（60°/s=1.0472、80°/s=1.3963、150°/s=2.6180、30°/s=0.5236）。别混写。
10. **无出边 / 无子模块 / 无雷达**：5 个 Float32，不看 Scanner/Visibility；不要从它接子对象或通过它改探测。
11. **不是全部防空单位**：157 个 DCA 单位 = 62 AAA + 93 AA Missile + 1 ADATS + 1 SU-57-2（标 FSV）；Patriot 是唯一有 AA Missile 提示却未填 manager 的；防空直升机用 WF/无，不用 DCA。
12. **10 个双塔单位**都要两座一起换；只换一座会造原版没有的混合配置（未测）。
13. **11 座缺 BasePitch 列表、10 个双塔单位列表**见 §2.3；不要以为全库 DCA 是单一炮塔画像。
14. **NDF 没有继承声明**：DCA 与 WF 各自重复声明同名属性且 id 不同（1078–1082 vs 1097–1100/1631–1633）；数据工具上看不到父类。只有 RTTI/类注册显示 DCA→WF。改数据时按 DCA 的 5 个属性而不是 7 个。
15. **别混**：`TStateEngineModuleDescriptor` 的 UnitIdle 状态机、`TUniteBehaviourDescriptor.IdleLookProba`（0.03）、`TCriticalEffect_ReduceRotation` 的同名字段、`TTurretTwoAxisDescriptor.VitesseRotation` 都与本类无关。#59048 没有 debug 名；全库只此 1 个实例，没有“某国专属 DCA”副本。

## 8. 静态证据（WarGame3.exe.orig，只读）

二进制：`data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。数据：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 串）。

**RTTI / 类注册**

- `archive/shelved/reverse_engineering/re_rtti.txt` L9169–9174：`TUnitIdleManagerDescriptor`（0x1F01000）、`TUnitIdleManagerWatchForwardDescriptor`（0x1F0108C）、`TUnitIdleManagerArtillerieAutoMoteurDescriptor`（0x1F010D0）、`TUnitIdleManagerDCADescriptor`（0x1F01118；TD 0x1F01110）。DCA vtable **0x19CD978**（14 槽）；WF vtable 0x19CD908；基类 0x19CD8D4。
- **0xDA2D80 = DCA 类注册**：以 parent `[0x2050930]`（WF 类）→ class global **0x2050938**，大小 **0x28**（40 B），ctor **0xDAE720**，类名字串 0x19CDDB8。同区：0xDA2EE0 = WF 注册（parent `[0x205092c]`，global [0x2050930]，ctor 0xDAE840）；0xDA2E30 = 抽象基类注册（0x0c，ctor 0xDae7C0）。0xDB6990 是 DCA 类描述符 getter（对照 WF 0xDB69A0）。
- **ctor 0xDAE720**：清零 [esi+0x0c]..[esi+0x20]（6 个 dword）与 byte [esi+0x24]，写 vtable 0x19CD978。所以虽然 NDF 只有 5 字段，运行时对象仍占 0x28 字节、7 个槽。
- **字段注册 0xDB06D0**（挂 [0x2050930]=WF）：偏移 +0x0c Spread、+0x10 WaitMin、+0x14 WaitMax、+0x18 TurretRotationSpeedMultiplier、+0x1c VerticalAngleMin、+0x20 VerticalAngleMax、+0x24 UseCustomVerticalAngles(byte)。引用字段名串 0x19B10F4（Spread，另一个类也复用）/0x19CDD30/0x19CDD44/0x19CDD58/0x19CDD78/0x19CDD90/0x19CDDA4。**未找到 DCA 单独的字段注册函数**——它的 5 个 NDF 属性（id 1078–1082）按继承/同名用父类槽（推断）。

**vtable（直接读取 0x19CD978）**

`0xD9E0B0, 0x5690B0, 0xDB6990, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x5A0F10, 0x55D5D0, 0x563B90, 0x6DAC90, 0xDB6F10, 0xDAEC50, 0xDA9C70`

- 与 WF vtable 0x19CD908 差异：槽 0/2 是类特定（析构/类 getter）；待机相关槽 12=0xDAEC50、槽 13=0xDA9C70；其余 3–11 同地址（含 +0x28=0x6DAC90、+0x2C=0xDB6F10）。

**行为函数**

- **0xDAEC50**（槽 +0x30）：yaw 同 WF 0xDAEDD0（Spread×π/180、min AngleRotationMax、×0.5、(2U−1)×half+AngleRotationBase；常量 0x1964F04=π/180、0x194A07C=0.5、0x194B4D0=2.0、0x19407B8=1.0；AngleRotationBase 经 vtable+0x44→0xD9F730 读 [desc+0x54]）。pitch：`[this+0x24]==0` 时用 0xDB00C0（MinPitch，turret+0x1F8）、0xDB0020（MaxPitch，turret+0x1FC）、0xDAFF80（BasePitch，turret+0x200）→ **base + U×(max−base)**，夹到 min..max；`[this+0x24]!=0` 时才读 [this+0x1c]/[this+0x20]（同 WF true 分支）。WF 0xDAEDD0 的 false 分支改成两界都 = BasePitch。
- **0xDA9C70**（槽 +0x34）：进函数取 [esp+4] 的 `byte +8`；若 ≠0 返回 `0.0`，否则 `ecx=[esp+8]` 调 0xDAFF80 返回 BasePitch。调用点：0xDB6F10 在 `[arg1+8]≠0` 时跳 0xDB7062 经 vtable+0x34 调用（0xDB7061 前 cmp）。WF 0xDA9C90 无判断、恒 BasePitch。
- **0xDB6F10**（槽 +0x2C，共用）：[this+0x10]/[this+0x14] → `Min+(Max−Min)×U` → 0xD949E0；type=1 经 vtable+0x30 取 yaw/pitch → 0xD93B60。**0x6DAC90**（槽 +0x28）：`fld [ecx+0x18]`；基类 0xC9FB70=`fld1`。
- 反汇编常量：0x1964F04=0.017453292（π/180）；0x194A07C=0.5；0x194B4D0=2.0；0x19407B8=1.0。运行时加载：TTurretTwoAxis 的 +0x2A4 来自 TTurretTwoAxisDescriptor+0x64（0xDABCB0 读/写 0xDABCB3），pitch 边界 +0x1F8/+0x1FC/+0x200 来自 +0x58/+0x5C/+0x60（WF 深档 §1.1）。

**未细读 / 未定位**：0xBB58C0 的分布；0xDB6F10 `[arg1+8]` 分支的 arg1 语境；0xDA9C70 返回 0 的实际后果；VerticalAngleMax 是否有 vtable 之外的消费者；倍率的具体乘法点。

**社区/文档检索**：WGRD Mod Toolkit（`mounts-loadouts.md`：AngleRotationMax/Base/MinPitch/BasePitch/VitesseRotation 的社区释义；`movement-sensors.md`：无 idle 条目）；rd_mod docs/source 只有 `TUnitIdleManagerWatchForwardDescriptor` 的 WSD 内联/共享（XJU9_ZTZ_99A_CHI.unit.wsd 等），无 DCA 实例；WARNO-DATA Data-Dictionary 无 UnitIdleManager 条目；web_search 类名/四个字段名无有效社区结果（只找到无关的 ModdingSuite 中文教程）。**本类的主要证据是 NDF 全量数据 + WarGame3.exe 只读静态反汇编。**

## 9. 待验证实验（全部 `not_run`；详情见 JSON `tests`）

| id | 优先级 | 测什么 | 预期（若静态结论成立） |
|---|---|---|---|
| **DCA-T1** | P0 | `Unit_FlakPz_Shilka #19043` 炮塔 #49361（Base10/Max75）停火待机采样俯仰；对照换 #59092 | DCA：yaw ±90°、pitch 在 10°..75° 随机；#59092：yaw ±40°、pitch 固定 10° |
| **DCA-T2** | P0 | clone #59048 改 VerticalAngleMax=0/60/10 挂 Shilka 塔克隆；另用 WF 克隆设 flag=True、Min0、Max10 作正对照；离线试加 flag 看 schema 拒 | A/B/C 俯仰不变（10..75）；WF 对照 0..10；DCA 加未声明字段被拒 |
| **DCA-T3** | P1 | Spread 90/180/360 挂 Shilka（360°弧）与 Stormer #53520′（180°弧） | 90→±45、180→±90、360→±180；180°弧两种都 clamp 到 ±90 |
| **DCA-T4** | P1 | 克隆 Shilka 塔改 BasePitch 10→20、MaxPitch 75→40、删 BasePitch | 预期 20..75、10..40、0..75（DCA 读炮塔字段） |
| **DCA-T5** | P1 | clone #59048：Wait 2/4、5/5、0.5/2、1/1，测停稳间隔 | uniform[Min,Max]；5/5 固定 5 s、1/1 固定 1 s |
| **DCA-T6** | P1 | 倍率 0.5/1.0/0.25，Shilka Vitesse=60°/s，测待机角速度与战斗跟踪 | 30/60/15 °/s；战斗仍 60°/s |
| **DCA-T7** | P1 | 同一 Shilka 克隆换 #59048 / #59092 / 删 manager，测探测发现时间 | 三组相同（DCA 无扫描字段）；若变→推翻“纯姿态” |
| **DCA-T8** | P2 | clone #59048′ Spread40 只挂一部 Shilka 炮塔；Gepard A2 只换一塔 | 只有克隆塔 ±20°；#59048 其它 166 塔不变 |
| **DCA-OFF1** | P0 离线 | 克隆 #59048、改 5 字段、重打包/校验；加 UseCustomVerticalAngles 等未声明字段 | 5 字段仍 Float32、原对象/167 入边不变；未声明字段报错 |

## 10. 未知项（open questions）

1. 随机助手 0xBB58C0 的分布/范围未细读（推测 [0,1) 均匀）。
2. **0xDB6F10 的 `[arg1+8]≠0` 分支**与 DCA 0xDA9C70（返回 0.0 而不是 BasePitch）的语义、arg1/byte+8 的含义、触发状态均未定位；DCA 在这一分支的实际后果未知。
3. DCA 的 5 个 NDF 属性如何绑定到运行期 WF 继承布局未在加载代码中定位；`+0x1c/+0x24` 恒 0 是“ctor 清 0 + NDF 无字段 + 0xDAEC50 读槽”的强推断，未实机。
4. VerticalAngleMax=10 是否还有 vtable 之外的消费者未知；原版为何是 10（疑似 WF 模板残留）未知。
5. 为什么 DCA 的 Spread=180（前方 ±90°）而 166/167 座炮塔可 360° 转？设计意图未知。
6. DCA 的 yaw/pitch 各调用一次 0xBB58C0；二者是否独立随机、是否同一次循环共享，未实证。
7. TurretRotationSpeedMultiplier 的乘法消费点未逐条追到（只证 getter 0x6DAC90 被覆盖；基类 1.0）；乘 yaw 还是也乘 pitch、是否影响加减速/战斗，待 DCA-T6。
8. 待机触发条件（是否只无目标+静止、移动中是否生效、Hold Fire/掩蔽/角色影响、何时回正）未实机。
9. 俯仰边界 getter 0xDB0020/0xDB00C0 还包含 0xD93C10 引入的动态微调（同 WF）；描述符静态 10°/75° 与实际动态值可能略差。
10. “DCA”常为法语 Défense Contre Aéronefs/Avions（防空）缩写；游戏/官方未给显式定义，属语义推断。
11. `Unit_Patriot #19664` 是唯一 AA Missile 提示却未填 manager 的；`Unit_ITPSV_SU_57_2` 标 FSV 却用 DCA（实为 SU-57-2 高炮）；两者设计原因未知。
12. 只扫了 `data/ndf/everything.ndfbin`（+ WarGame3.exe）；其它 DLC/ndfbin/脚本未扫。

## 11. 来源

- [docs/modules/DEEP_PLAN.md §2](../DEEP_PLAN.md)（深度档案格式/验收）
- `data/reports/schema_reference.json` → `TUnitIdleManagerDCADescriptor`（1 instance / 5 props；本轮逐字段复算一致）
- `docs/UNIT_SCHEMA.md` L539（DCA 1 实例/5 属性）、L457（WF 3/7）
- `docs/modules/01-weapons.md` L76/L82（TTurretTwoAxis.UnitIdleManagerDescriptor 与 3 种 TUnitIdleManager* 的旧浅层摘要）
- `docs/modules/deep/TUnitIdleManagerWatchForwardDescriptor.json` / `.md`（直接父类深档：RTTI、类注册/字段布局、0xDAEDD0/0xDB6F10 等；本档逐项对照）
- `docs/modules/deep/TTurretTwoAxisDescriptor.json` / `.md`（父链深档：idle 四对象分布、AngleRotationMax/BasePitch 等）
- `docs/NDF_DATA_GRAMMAR.md` L59/L65（ObjectReference 语义；NDF 无继承声明）
- `docs/modules/04-move-sense.md`（通读，无 UnitIdleManager/DCA 条目）
- `archive/shelved/reverse_engineering/re_rtti.txt` L9169–9174（TUnitIdleManager* RTTI 名字）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md`（AngleRotation*/VitesseRotation 社区释义；无 UnitIdleManager 条目）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md`（通读，无 idle 条目）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L752–759/L780 等（社区先例只有 WatchForward 内联/共享，无 DCA 实例）
- web：https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary （读过的社区数据字典无 UnitIdleManager 条目）；web_search `TUnitIdleManagerDCADescriptor` / `UnitIdleManagerDescriptor` Wargame / `TurretRotationSpeedMultiplier` `WaitMinInSeconds`（无有效社区资料）
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…9DC2C8`）+ `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）：2026-12-22 全量复算 + 只读静态反汇编
