# TUnitIdleManagerWatchForwardDescriptor · 单位待机管理器·前向观察描述符（炮塔待机环视）

| 项 | 值 |
|---|---|
| 类名 | `TUnitIdleManagerWatchForwardDescriptor`（单位待机管理器·前向观察描述符 / 炮塔待机环视） |
| 规模 | **3** 个实例（#59092、#59363、#114670）；**7** 个声明属性（6 个 Float32 + 1 个 Bool），无未声明属性 |
| 状态 | `needs_test`（档案完成；8 条实验规格 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（数据/引用/分布/字段偏移/公式来自全量复算 + WarGame3.exe 只读静态反汇编；未实机） |
| 档案 JSON | [TUnitIdleManagerWatchForwardDescriptor.json](../../../data/modules/deep/TUnitIdleManagerWatchForwardDescriptor.json) |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-watchforward` · 2026-12-22 |

## 0. 一句话

**炮塔的“待机·前向观察”配置**：单位空闲时，炮塔绕 `AngleRotationBase`（缺省 0 = 车体正前）在 **±Spread/2** 的扇面内随机选方位（**Spread 是度、总角**），随机停 `WaitMin..WaitMax` 秒后再选；待机转速用 `TurretRotationSpeedMultiplier` 缩放；可选 `VerticalAngleMin..Max` 做俯仰扫视。全库只有 3 个对象：#59092（80°/1–4 s，1,010 座塔 / 702 单位）、#59363（180°/2–4 s，281 座 / 201 单位，侦察车占绝大多数）、#114670（79°/1 s/1–25° 俯仰，0 引用，疑似遗留）。**它不是侦察/探测模块**。

## 1. 它做什么、引擎何时用它

它是 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor` 引用的子对象（不是模块、不在 `TurretDescriptorList` 里），只负责炮塔空闲时的**姿态环视**。

```text
TUniteAuSolDescriptor.Modules["WeaponManager"]
  → TModuleSelector.Default
    → TWeaponManagerModuleDescriptor.TurretDescriptorList[i]
      → TTurretTwoAxisDescriptor
          └ UnitIdleManagerDescriptor → TUnitIdleManagerWatchForwardDescriptor  ← 本类
```

**数据事实（全量复算，2026-12-22）**

- 全库 126,019 个对象里，本类恰 3 个对象；入边 **1,291** 条，全部来自 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor`（#59092 1,010；#59363 281；#114670 **0**）；**出边 0**——7 个属性全是 Float32/Bool 标量，无 `ObjectReference`，所以本类对象页没有子模块。
- 903/2,204 个单位（41.0%）使用本类；1,291/1,874 座双轴炮塔（68.9%）指向本类。全部 1,709 个已填 `UnitIdleManagerDescriptor` 的双轴炮塔里，本类占 1,291（75.5%），另 418 个是 `TUnitIdleManagerDCADescriptor`（167）与 `TUnitIdleManagerArtillerieAutoMoteurDescriptor`（251）。
- 没有一个单位同时用 #59092 与 #59363。在所有“有 ≥1 座带 idle 的双轴炮塔”的单位里，各带 idle 炮塔的目标**一定相同**（0 个混合、0 个“部分有/部分无”样本）→ 这是**单位级统一配置**，不是逐炮塔微调。
- 本类不是 NDF 继承体系的一部分；但 `WarGame3.exe` 的 MSVC RTTI 显示：`TUnitIdleManagerWatchForwardDescriptor → TUnitIdleManagerDescriptor`（抽象基类，无 NDF 类/实例），且 **`TUnitIdleManagerDCADescriptor` 的直接基类就是它**（DCA 在 NDF 里另列 5 个属性，id 1078–1082；本类是 1097–1100 / 1631–1633）。`ArtillerieAutoMoteur` 直接继承基类。

### 1.1 引擎怎么用它（WarGame3.exe 只读静态反汇编；未实机）

`TTurretTwoAxis` 运行时对象 +0x2A0 内嵌一个 `TUnitIdleManager` 子对象（vtable 0x19CD814）。初始化/刷新函数 `0xDABB60` 把炮塔描述符里的值抄到运行时：

| 描述符字段（`TTurretTwoAxisDescriptor`） | 偏移 | 抄到运行时 | 地址 |
|---|---:|---|---|
| `AngleRotationMinPitch` | +0x58 | `[this+0x1F8]` | 读 0xDABB97 / 写 0xDABB9F |
| `AngleRotationMaxPitch` | +0x5C | `[this+0x1FC]` | 读 0xDABBA7 / 写 0xDABBAC |
| `AngleRotationBasePitch` | +0x60 | `[this+0x200]` | 读 0xDABBB4 / 写 0xDABBB9 |
| **`UnitIdleManagerDescriptor`** | **+0x64** | **`[this+0x2A4]`** | 读 0xDABCB0 / 写 0xDABCB3 |

之后通过描述符虚函数分派调本类**覆盖的四个判定/取值函数**（vtable 0x19CD908，14 槽）：

| vtable 槽（字节） | 函数 | 做什么 |
|---|---|---:|
| +0x28（索引 10） | `0x6DAC90` | `fld [this+0x18]` → 返回 **TurretRotationSpeedMultiplier**。基类同槽 `0xC9FB70` 是 `fld1`（1.0）。DCA 的该槽也是 0x6DAC90。 |
| +0x2C（索引 11） | `0xDB6F10` | 待机调度：计算 `wait = WaitMin + (WaitMax−WaitMin)×U` 并交给 0xD949E0（写状态字=2、+0xc=等待秒）；type=1 分支经 vtable+0x30 调 0xDAEDD0 取两个角度，再交给 0xD93B60（写状态字=3、+4/+8=两个角度）。 |
| +0x30（索引 12） | `0xDAEDD0` | **算待机目标角**：水平 yaw（Spread）+ 俯仰 pitch（UseCustomVerticalAngles/VerticalAngle*）。 |
| +0x34（索引 13） | `0xDA9C90` | 只调 0xDAFF80 取俯仰基准量（默认垂直角来源之一）。 |

**0xDAEDD0 的公式（指令级）**

```text
U   = 0xBB58C0()            # 随机助手（按调用形态推测 [0,1) 均匀）
# 水平（yaw）
spread_rad = Spread × 0.017453292          # π/180 → Spread 是“度”
half       = 0.5 × min(spread_rad, AngleRotationMax)   # AngleRotationMax 是 TTurretTwoAxisDescriptor+0x50
base_yaw   = AngleRotationBase                        # +0x54，vtable+0x44 → 0xD9F730 读；缺省 0
yaw        = base_yaw + (2U − 1) × half
# 俯仰（pitch）
if UseCustomVerticalAngles:                # this+0x24（1 字节 Bool）
    lo = clamp(VerticalAngleMin°×π/180, AngleRotationMinPitch, AngleRotationMaxPitch)
    hi = clamp(VerticalAngleMax°×π/180, AngleRotationMinPitch, AngleRotationMaxPitch)
else:
    lo = hi = AngleRotationBasePitch        # 0xDAFF80 连调两次得同一个量 → 不扫俯仰
pitch = clamp(lo + U2 × (hi − lo), AngleRotationMinPitch, AngleRotationMaxPitch)
# 等待（0xDB6F10）
wait = WaitMinInSeconds + U3 × (WaitMaxInSeconds − WaitMinInSeconds)
# 待机转动的速度倍率（getter 已证）
idle_speed_factor = TurretRotationSpeedMultiplier   # 基类 1.0；本类字段值；0.25 三例
```

要点：

- **“前向” = `AngleRotationBase`**（TTurretTwoAxisDescriptor 的射界中心，rad；未写 = 0 = 车体正前），**不是当前炮管朝向**。
- **Spread 是“度”和“总张角”**：0xDAEDE5 先乘 `0x1964F04 = 0.017453292`（π/180），0xDAEDF2 取 `AngleRotationMax` 取 min，0xDAEE20 再乘 `0x194A07C = 0.5`。所以 80 ⇒ ±40°，180 ⇒ ±90°；并且有效半角被 `AngleRotationMax/2` 夹住。
- **UseCustomVerticalAngles=False/缺省时**，`VerticalAngleMin/Max` 根本不读，俯仰固定在 `AngleRotationBasePitch`（一般 0°）；只有 True 才按 `[clamp(Min), clamp(Max)]` 随机。
- **常量证据**：0x1964F04 = 0.017453292（π/180）；0x194A07C = 0.5；0x194B4D0 = 2.0；0x19407B8 = 1.0；0x194B4EC = 6.283185（2π，用于与 AngleRotationMax 比）。

### 1.2 它不是什么

- **不是侦察/探测模块**：没有视野/探测/命中/射速字段，也不被 Scanner/Visibility 模块引用。待机“观察”只是炮塔姿态扫视。是否影响发现时间，WF-T5 可证伪。
- **不是状态机**：`TStateEngineModuleDescriptor.InitialStateId="UnitIdle"` 是单位状态机初态（#34431 等）；本类只是炮塔子对象。名字都带 “Idle”，别混。
- **不是 `TUniteBehaviourDescriptor.IdleLookProba`**：那是单位行为表里 372/372 全为 0.03 的另一个参数（步兵/单位动画概率），不引用本类。
- **不是 `TTurretTwoAxisDescriptor.VitesseRotation`**：那个是战斗瞄准转速（rad/s）；本类只供给一个倍率。
- **不是 `TCriticalEffect_ReduceRotation`**：它有自己的 `TurretRotationSpeedMultiplier` 同名概念；别混。

## 2. 3 个实例与 7 个声明属性

### 2.1 实例

| id | Spread | WaitMin | WaitMax | 转速× | UseCustomVerticalAngles | VerticalAngleMin | VerticalAngleMax | 入边（塔） | 管理器 | 单位 | 备注 |
|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| **59092** | 80.0 | 1.0 | 4.0 | 0.25 | — | — | — | **1,010** | 702 | 702 | 主力；T-34 两塔都用它 |
| **59363** | 180.0 | 2.0 | 4.0 | 0.25 | — | — | — | **281** | 201 | 201 | 宽扫；侦察车占绝大多数 |
| **114670** | 79.0 | 1.0 | 1.0 | 0.25 | **True** | **1.0** | **25.0** | **0** | 0 | 0 | 无引用、孤例；唯一启用俯仰 |

> “—” = 该对象未写该属性（构造器 0xDAE840 把 +0x0c..+0x20 与 byte +0x24 全清 0 → 缺省 0 / False）。

### 2.2 7 个声明属性与填充

| # | 属性 | 类型 | 属性 id | 填充 | 取值分布（3 实例） |
|---:|---|---|---:|---:|---|
| 1 | `Spread` | Float32 | 1097 | 3/3 | 80.0 / 180.0 / 79.0 各 1 |
| 2 | `WaitMinInSeconds` | Float32 | 1098 | 3/3 | 1.0 ×2（#59092、#114670）、2.0 ×1（#59363） |
| 3 | `WaitMaxInSeconds` | Float32 | 1099 | 3/3 | 4.0 ×2（#59092、#59363）、1.0 ×1（#114670） |
| 4 | `TurretRotationSpeedMultiplier` | Float32 | 1100 | 3/3 | **全部 0.25** |
| 5 | `UseCustomVerticalAngles` | Bool | 1631 | 1/3 | True ×1（仅 #114670）；其余未写=缺省 False |
| 6 | `VerticalAngleMin` | Float32 | 1632 | 1/3 | 1.0（仅 #114670） |
| 7 | `VerticalAngleMax` | Float32 | 1633 | 1/3 | 25.0（仅 #114670） |

- 声明顺序按属性 id 是 `Spread, WaitMin, WaitMax, TurretRotationSpeedMultiplier, UseCustomVerticalAngles, VerticalAngleMin, VerticalAngleMax`；但**内存偏移顺序不同**（见 §8）。全库无第 8 个未声明属性。
- 3 个对象都**没有 `ClassNameForDebug`**（无 debug 名），`_ShortDatabaseName` 也没有——定位只能靠 id。

### 2.3 覆盖与分布（全库）

| 指标 | 值 |
|---|---:|
| 双轴炮塔总数（`TTurretTwoAxisDescriptor`） | 1,874 |
| 指向本类的炮塔 | **1,291（68.9%）** → #59092 1,010（53.9%）+ #59363 281（15.0%） |
| 使用本类的单位 | **903（41.0% of 2,204）** → 702 + 201 |
| 使用任一 idle manager 的单位 | 1,232（55.9%）＝ WatchForward 903 + DCA 157 + Artillerie 172 |
| 一个单位混用 #59092/#59363 | **0** |
| 单位内带 idle 炮塔目标不一致 / 部分覆盖 | **0 / 0** |
| 引用塔的 `AngleRotationMax`（度）分布 #59092 | 360°×880、220°×63、80°×34、15°×19、180°×4、90°×3、5°×2、45°×2、120°×2、30°×1 |
| 引用塔的 `AngleRotationMax`（度）分布 #59363 | 360°×264、180°×13、200°×2、15°×1、120°×1 |
| 有非零 `AngleRotationBase` 的引用塔 | #59092：44/1,010（37 座 +90°、3 座 −180°，另有 315°/45°/270°/120° 各 1）；#59363：2/281（+90°、270°） |

> 注意 59092 并不是“给全周炮塔的”：有 63 座 220°、34 座 80°、19 座 15° 等的炮塔用它；对它们 Spread=80 会被 `AngleRotationMax` 截断（15° 的塔只有 ±7.5°）。

### 2.4 角色分布：59363 是侦察款（新发现）

用 `TTypeUnitModuleDescriptor.TypeUnitValue`（按 TTypeUnitModuleDescriptor 深档附录 C 的标签）：

| #59363（201 单位） | 数量 | #59092（702 单位） | 数量 |
|---|---:|---|---:|
| 无 TypeUnitValue | 67 | 无 TypeUnitValue | 98 |
| 7 Armored recon | **104** | 2 Main Battle Tank | 197 |
| 8 recon | **20** | 10 APC | 89 |
| 9 Armored recon Prototype | **2** | 12 Tank Destroyer | 89 |
| 14 Command Vehicle | 4 | 33 Transport Helicopter | 54 |
| 10 APC | 3 | 25 Fire Support Vehicle | 38 |
| 6 Tank Destroyer Prototype | 1 | 16 Anti-Tank Team | 37 |
| | | 27 Gunship Helicopter | 33 |
| | | 4 Cavalry Tank | 27 |
| | | 其它（24/3/29/6/35/7/8/30/31/32…） | 137 |

有 TypeUnitValue 的 134 个 #59363 单位中，**126 个是侦察类（94%）**；#59092 的 604 个有值单位里几乎全是各式主战/支援/直升机/运输/反坦克（侦察类只 3 个）。结合 59363 的抽样单位（AMX-13 FL-12、AMX-10 RC、ASLAV、BRDM-2、AufklFz、B1 Centauro reco），可以很有把握地说：**180° 宽扫是给侦察车用的**。这是数据相关，不是官方标签。

国别：#59092 覆盖全部 23 国（URSS 84、US 62、TCH 35、POL 34、NK 34、RDA 34、ISR 32、CHI 32、RFA 31、YUG 28…）；#59363 也 23 国（US 16、URSS 15、RDA 12、TCH 11、HOL 11、ITA 10、UK 10…）。

## 3. 字段详解（7/7）

### 3.1 `Spread` — 度、总张角、绕 AngleRotationBase

- **含义**：待机环视的水平扇形总张角（度）。`yaw = AngleRotationBase + (2U−1) × 0.5 × min(Spread×π/180, AngleRotationMax)`（0xDAEDE5 / 0xDAEDEA / 0xDAEDF2 / 0xDAEDFC / 0xDAEE20 / 0xDAEE35 / 0xDAEE49；随机来自 0xBB58C0）。
- **典型**：80.0（#59092 ⇒ ±40°，1,010 座）、180.0（#59363 ⇒ ±90°，281 座）、79.0（#114670 ⇒ ±39.5°，0 引用）。
- **改法**：写**度**。80→±40°、40→±20°、180→±90°。别写弧度（1.57 会被当 1.57°）。上限受炮塔 `AngleRotationMax` 夹：有效半角 = 0.5×min(Spread°,AngleRotationMax°)；想扫满先看塔的弧。中心是 AngleRotationBase，不是当前炮管朝向。
- **坑**：不是命中散布（`TTurretTwoAxisDescriptor.AngleDispersion` / 弹药散布是另一回事）；也不是“半角”。

### 3.2 `WaitMinInSeconds` / `WaitMaxInSeconds` — 待机停留区间（秒）

- **含义**：0xDB6F10 读 [this+0x10] / [this+0x14]，算 `wait = WaitMin + (WaitMax−WaitMin)×U`（0xBB58C0 随机）→ 调 0xD949E0 写入 `[ecx]=2`、`[ecx+0xc]=wait`。是待机动作之间的**随机停留时长**（秒）。
- **典型**：`1.0 / 4.0`（#59092）、`2.0 / 4.0`（#59363）、`1.0 / 1.0`（#114670，固定 1 秒）。期望分别是 2.5 s / 3.0 s / 1.0 s。
- **改法**：单位秒，Float32，可写 0.5。**必须 Min ≤ Max**（0xDB6F10 无夹紧代码，Min>Max 得负区间）。Min=Max 得固定节拍。想更急/更慢就同步改两端。
- **未证**：先转后等还是先等后转、状态标签 1/2/3 的确切含义；WF-T2 测。

### 3.3 `TurretRotationSpeedMultiplier` — 待机转速倍率（×）

- **含义**：基类 `TUnitIdleManagerDescriptor` 的 vtable 槽 +0x28 函数 `0xC9FB70` 是 `fld1; ret`（=1.0）；本类覆盖为 `0x6DAC90: fld [ecx+0x18]; ret`，直接返回这个字段。DCA 的 vtable 该槽也复用 0x6DAC90。用途 = **待机转动速度的倍率**（不是角速度）。
- **典型**：3/3 全 0.25（统一 1/4 速）。T-34 主炮塔 VitesseRotation=30°/s → 估算待机 7.5°/s；副塔 150°/s → 37.5°/s（待实测）。
- **改法**：倍率值：1.0=原速；0.05=很慢。不要写到 `VitesseRotation`（那是 rad/s，会变成 0.25 rad/s 战斗转速）。倍率具体乘在哪些轴（水平/俯仰）、是否也影响加减速，未追到消费点（WF-T3 验证）。

### 3.4 `UseCustomVerticalAngles` + `VerticalAngleMin` / `VerticalAngleMax` — 可选俯仰扫视

- **含义**：`UseCustomVerticalAngles`（Bool，byte +0x24）为真时，0xDAEDD0 才读 `VerticalAngleMin`（+0x1c）与 `VerticalAngleMax`（+0x20），各自 ×π/180 后夹到炮塔的 `AngleRotationMinPitch..AngleRotationMaxPitch`（运行时 +0x1F8/+0x1FC，初值来自 descriptor +0x58/+0x5C），得 [lo, hi]，再随机取 `lo+U×(hi−lo)` 并夹到同一俯仰范围。为假/缺省时上下界都取 0xDAFF80 的返回（运行时 +0x200，来自 `AngleRotationBasePitch`）→ 固定俯仰（通常 0°）。
- **典型**：#114670 是唯一 True：VerticalAngleMin=1.0、VerticalAngleMax=25.0（度，绝对仰角）。#59092/#59363 未写 → False。
- **改法**：必须 `UseCustomVerticalAngles=True` + 两个角度一起。单位是度、绝对俯仰（0=水平、负=俯角）。可写 1..25（T-34 MaxPitch=25 恰好顶格）。超出俯仰限位会被夹回（如 −30 夹到 −10）。如果只看水平待机，不要开。
- **别混**：`TUnitIdleManagerDCADescriptor.VerticalAngleMax=10` 是另一个 NDF 类（属性 id 1082）的字段，不是本类默认值。

## 4. 引用关系、分布与共享

### 4.1 入边 / 出边（全库 ObjectReference 递归扫描）

| 方向 | 来源/目标 | 条数 | 说明 |
|---|---|---:|---|
| **入** | `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor` | **1,291** | → #59092 1,010 / #59363 281 / #114670 0；每座炮塔恰好 1 次；无其它类/字段 |
| **出** | — | 0 | 7 个属性全是标量；无 ObjectReference/List |

全库只扫 `data/ndf/everything.ndfbin`（126,019 对象、375 类、1,996 属性），没扫其它 DLC/ndfbin 数据层。

### 4.2 共享（非常重要）

- #59092 被 **702 个单位 / 1,010 座炮塔** 共享；#59363 被 **201 个单位 / 281 座炮塔** 共享；**不是每辆车一个副本**（全库总共只有 3 个本类对象）。
- 同单位的多座炮塔共用一个：T-34 85M 的 #53659、#53660 都是 #59092；#59092 参考塔的 TagIndex 分布 1:693、2:289、3:28（多塔车都共用一个 manager）。
- 单位级一致性：903 个使用本类的单位中 0 个混用 #59092/#59363，0 个出现部分炮塔有 idle、部分没有。改一辆车请 clone manager 再改引用（见 §6）。
- 克隆单位本身**不会**克隆这个共享 manager（仍指向原对象）——要么 clone manager，要么接受全单位统一值。

### 4.3 #114670：孤例

- **0 条入边**（全库没有任何对象引用它）；**唯一**填了 3 个垂直属性（UseCustomVerticalAngles=True、1.0、25.0）的实例；Spread=79（不是 80）、Wait=1/1。
- 它的 id 夹在 `TResourceMultiMaterialMesh` 区间中：114660–114669、114671–114680 都是 `TResourceMultiMaterialMesh`；而早期 idle 管理器 59014/59048/59092/59363 是成组的。**推测是后期补丁追加但未接线的对象/试验参数**（未证实）。
- 它是“字段模板”的最佳来源（唯一要学垂直扫视的原版样本）；能否直接挂到游戏里用见 WF-T6。

## 5. 样本与链路

```text
样本 A（#59092）T-34 85M
Unit_T34_85M #19914 (RDA)
  → Modules["WeaponManager"] #28612 TModuleSelector
    → Default #41579 TWeaponManagerModuleDescriptor
      ├ TurretDescriptorList[0] #53659（tourelle1，2 挂载）→ UnitIdleManagerDescriptor #59092
      └ TurretDescriptorList[1] #53660（tourelle2，1 挂载）→ UnitIdleManagerDescriptor #59092

样本 B（#59363）侦察车
Unit_AMX13_FL12_NL #18662 (HOL) → #21115 → WM #34655 → #47509 / #47510 → 都 #59363
Unit_BRDM2 #18781 (URSS)      → #21895 → WM #35394 → #48089 → #59363
Unit_AMX_10_RC #18669 (FR)    → #21171 → WM #34710 → #47543 / #47544 → 都 #59363
Unit_ASLAV25_ANZ #18706 (ANZ) → #21434 → WM #34950 → #47735 / #47736 → 都 #59363
Unit_AufkPz_BRM1 #18732 (RDA) → #21595 → WM #35099 → #47855 → #59363
（#59092 还有 Unit_AH64_Apache #20315 → #30954/#43853 → 主塔 #55740 → #59092；
  Unit_M1A1HA_Abrams_US #19388 → #25535/#38753 → 3 塔 #51072–#51074 都 → #59092）
```

**社区先例（rd_mod WSD 源码）**：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` 把对象直接内联在炮塔里，并在同车第二塔用 `&object_142` 共享：

```text
UnitIdleManagerDescriptor : t09 = @object_142 TUnitIdleManagerWatchForwardDescriptor toplevel (
    Spread : t05 = 80.0
    WaitMinInSeconds : t05 = 1.0
    WaitMaxInSeconds : t05 = 4.0
    TurretRotationSpeedMultiplier : t05 = 0.25
)
...
UnitIdleManagerDescriptor : t09 = &object_142
```

（L752–759、L780；Type_85_III_CHI.unit.wsd L763–770/L791、XJU9_ZTQ15_CHI.unit.wsd L763–770/L791 也是 80/1/4/0.25。）即**照抄 #59092 的值、多塔共享**是既有做法。

## 6. 怎么用 / 怎么改

1. **看**：单位 → `Modules['WeaponManager']` → selector.Default → TWeaponManagerModuleDescriptor → `TurretDescriptorList[i]` → `UnitIdleManagerDescriptor` → 本类对象页（7 个标量字段，无子模块）。
2. **选模板**：通用 80°/1–4 s → #59092（T-34、M1A1HA 用）；侦察 180°/2–4 s → #59363；要俯仰扫视 → 借 #114670 的 3 个字段（它本体 0 引用，不保证能用）。
3. **只改一辆车**：
   - ① clone 目标炮塔（或整单位；别动原对象）；
   - ② clone 它指向的 `UnitIdleManagerDescriptor`（#59092 或 #59363）→ 新对象 M′（叶子；没有子对象要跟着 clone）；
   - ③ 在 M′ 上改 Spread / WaitMin / WaitMax / TurretRotationSpeedMultiplier（/ 3 个垂直字段）；
   - ④ 把目标炮塔的 `UnitIdleManagerDescriptor` 指向 M′（同单位多座带 idle 的炮塔要统一行为就都指 M′）；
   - ⑤ 校验 → 保存。
4. **常见改法**：更窄 Spread=40（±20°）或 20（±10°）；更宽 180（±90°，注意炮塔弧）；更快 1.0、更慢 0.05；等待同步改（Min ≤ Max）；加俯仰扫视 `UseCustomVerticalAngles=True` + `VerticalAngleMin`/`Max`（度，如 1/25）。
5. **给 165 座没有 idle 的双轴炮塔补 manager**：clone #59092 → M′ → 把该塔的 `UnitIdleManagerDescriptor` 设为 M′。
6. **不要**：就地改 #59092/#59363（影响 702/201 单位）；把它当弧度；只写 VerticalAngle* 不设 flag；加未声明属性（严格 schema）；把它当状态机/侦察模块。

## 7. 坑（14 条）

1. **共享不可就地改**：#59092 → 702 单位 / 1,010 座塔；#59363 → 201 / 281；T-34 主副塔都指 #59092。先 clone 再换引用；clone 单位不会 clone manager。
2. **Spread 是度、总角、不是弧度**：80 ⇒ ±40°、180 ⇒ ±90°。别照 AngleRotationMax 的弧度写法（1.57 只是 1.57°）。
3. **Spread 被 AngleRotationMax 截断**：有效半角=0.5×min(Spread°,AngleRotationMax°)。参考塔有 15°/80°/220° 弧的；窄弧塔写 180 不会转 ±90°。
4. **中心是 AngleRotationBase**（+0x54，rad；缺省 0=正前），不是当前炮管朝向；59092 参考塔 44 座、59363 2 座有非零 Base。
5. **默认不扫俯仰**：缺省 False → 固定 AngleRotationBasePitch；要扫必须 True+两个角。
6. **VerticalAngleMin/Max 是度、会被夹到炮塔 Min/MaxPitch**；1/25 是 #114670 的值，不是全局默认。DCA 的同名 VerticalAngleMax=10 是另一类（id 1082），别抄混。
7. **转速倍率 0.25 不是 VitesseRotation**，也不是暴击减速；基类默认 1.0。别把 0.25 写进 VitesseRotation。
8. **WaitMin/Max 无夹紧代码**，必须 Min ≤ Max；单位秒，可写小数。
9. **#114670 是孤儿**（0 入边、79/1–25°、id 夹在 TResourceMultiMaterialMesh 区间），不要假定可用；可借 3 个垂直字段当模板（WF-T6 验证）。
10. **本类无 ObjectReference** → 无子模块；“接引用”只能从 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor` 接进来。加未声明属性会被校验拒绝。
11. **不要与** `TStateEngineModuleDescriptor` 的 UnitIdle 状态机、`TCriticalEffect_ReduceRotation`、`VitesseRotation`、`TUniteBehaviourDescriptor.IdleLookProba`（0.03）混；它们同车出现但无关。
12. **只有 3 个实例**：165 座双轴炮塔没填 idle；1,709 座有 idle 不全是本类（去掉 DCA 167 + Artillerie 251 才是 1,291）。
13. **同单位一致性**：原版有 idle 的双轴塔全指同一个 manager；只换一座的 manager 会造出原版没有的混合配置（未测）。
14. **字段类型别弄错**：UseCustomVerticalAngles 是 Bool（1 字节，+0x24），其余 6 个是 Float32（+0x0c/+0x10/+0x14/+0x18/+0x1c/+0x20）。

## 8. 静态证据（WarGame3.exe.orig，只读；未运行）

二进制：`data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。数据：`data/ndf/everything.ndfbin`，1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 串）。

**字符串与注册**

- 类名串 `TUnitIdleManagerWatchForwardDescriptor`：file 0x15CD108 / **VA 0x19CDD08**；其后的字段名串 0x19CDD30..0x19CDDA4（WaitMin/WaitMax/TurretRotationSpeedMultiplier/UseCustomVerticalAngles/VerticalAngleMin/VerticalAngleMax）；`Spread` 复用 0x19B10F4。
- 类注册函数 **0xDA2EE0**：以父类 global `[0x205092C]`（TUnitIdleManagerDescriptor）创建，类描述符 global **0x2050930**，大小 **0x28**（40 B），构造器 **0xDAE840**。
- 字段注册 **0xDB06D0**：内存偏移 **Spread +0x0c / WaitMin +0x10 / WaitMax +0x14 / TurretRotationSpeedMultiplier +0x18 / VerticalAngleMin +0x1c / VerticalAngleMax +0x20 / UseCustomVerticalAngles +0x24（byte）**；float 工厂 0x544860、bool 工厂 0x545460。ctor 0xDAE840 清零全部 7 槽。
- **RTTI**：TD 0x1F01084（`.?AVTUnitIdleManagerWatchForwardDescriptor@IA@Eugen@@`）、COL 0x1BD0708、vtable **0x19CD908（14 槽）**。基类 `TUnitIdleManagerDescriptor` TD 0x1F00FF8 / vtable 0x19CD8D4；`DCA` TD 0x1F01110 / vtable 0x19CD978；`Artillerie` TD 0x1F010C8 / vtable 0x19CD944。解析 CHD：WatchForward 基链 8 项（含 TUnitIdleManagerDescriptor…）；**DCA 基链 9 项，第 2 项就是 TUnitIdleManagerWatchForwardDescriptor**；Artillerie 直接接基类。见 `archive/shelved/reverse_engineering/re_rtti.txt` L9143–9174。
- 类注册函数邻近关系：`0xDA2D80` = DCA（父类取 [0x2050930]）；`0xDA2CE0` = Artillerie（父类 [0x205092C]）；`0xDA2E30` = 基类。

**行为函数**

- **0xDAEDD0**（vtable+0x30）：水平+俯仰待机角。0xDAEDE5 读 Spread [this+0x0c] ×0x1964F04（0.017453292）；0xDAEDF2 读 [desc+0x50]（AngleRotationMax；TTurretTwoAxisDescriptor 注册见 0xDB05B0）；0xDAEDFC min；0xDAEE14 调 0xBB58C0；0xDAEE20 ×0.5；0xDAEE35 (×2−1)×half+base；base 来自 vtable 槽 0x44 → **0xD9F730：fld [desc+0x54] = AngleRotationBase**；写 out1 [ebp+0x10]。
- 俯仰：0xDAEE5E 调 0xDB0020（读 turret+0x1FC，来自 desc+0x5C AngleRotationMaxPitch）；0xDAEE69/0xDAEE74 调两次 0xDAFF80（turret+0x200，来自 desc+0x60 AngleRotationBasePitch）；0xDAEE79 判 [this+0x24]；true → 读 [this+0x1c]/[this+0x20] ×π/180 并夹到 Min/MaxPitch 区间；false → lo=hi=BasePitch；0xDAEEFA 取随机、0xDAEF05..0xDAEF3D 算并夹；写 out2 [ebp+0x14]。俯仰边界 V1/V2 = 0xDB00C0（turret+0x1F8，来自 desc+0x58 AngleRotationMinPitch）/0xDB0020。
- **0xDB6F10**（vtable+0x2C）：0xDB6FB6 读 [this+0x10]/[this+0x14]，0xDB6FD2 调 0xBB58C0，0xDB6FEA..0xDB6FF0 算 `Min+(Max−Min)×U`，0xDB6FFB 调 **0xD949E0**（写 `[ecx]=2`、`[ecx+0xc]=wait`）。type=1 分支 0xDB7039 经 vtable+0x30 调 0xDAEDD0 → 0xDB7058 调 **0xD93B60**（`[ecx]=3`、`[ecx+4]=yaw`、`[ecx+8]=pitch`）。
- **0x6DAC90**（vtable+0x28）：`fld [ecx+0x18]; ret` = TurretRotationSpeedMultiplier；基类同槽 0xC9FB70 = `fld1; ret`。
- **0xDA9C90**（vtable+0x34）：仅 `call 0xDAFF80` 返回俯仰基准量。
- 运行时装载：TTurretTwoAxis vtable 0x19CD834（27 槽），TUnitIdleManager vtable 0x19CD814（7 槽）；TTurretTwoAxis 析构 0xD9DE70 写 [esi+0x2a0]=0x19CD814；初始化 0xDABB60 把 desc+0x58/+0x5c/+0x60/+0x64 抄到运行时 +0x1F8/+0x1FC/+0x200/+0x2A4（读 0xDABB97/DABBA7/DABBB4/DABCB0；写 0xDABB9F/DABBAC/DABBB9/DABCB3）。
- TTurretTwoAxisDescriptor 字段偏移（0xDB04FD 起注册）：VitesseRotation +0x48、AngleRotationMax +0x50、AngleRotationBase +0x54、AngleRotationMinPitch +0x58、AngleRotationMaxPitch +0x5c、AngleRotationBasePitch +0x60、UnitIdleManagerDescriptor +0x64（大小 0x68）。
- 未细读：0xBB58C0 随机助手的范围/分布；`TurretRotationSpeedMultiplier` 具体乘法消费点。

**社区/文档检索**：WGRD Mod Toolkit（mounts-loadouts.md / movement-sensors.md）无 UnitIdleManager 条目（只解释 AngleRotationMax/AngleRotationBase/VitesseRotation 等母字段）；rd_mod docs 无 idle 条目；WARNO-DATA Data-Dictionary 也没有；web_search 该四个字段名/类名无有效社区结果。**唯一社区先例是 rd_mod 的 WSD 源码**（见 §5）。

## 9. 待验证实验（全部 `not_run`；详情见 JSON `tests`）

| id | 优先级 | 测什么 | 预期（若静态结论成立） |
|---|---|---|---|
| **WF-T1** | P0 | Spread 度/总角/中心：clone #59092 → Spread 80/40/160/360，停火待机 60 s+，量炮塔极限。另加受限 15° 塔对照 clamp。 | 80→±40°、40→±20°、160→±80°、360→±180°；15° 塔 ±7.5°。若 80 实测 ±80° 则是半角（与 0xDAEDD0 ×0.5 矛盾，需复核）。 |
| **WF-T2** | P0 | WaitMin/Max 的停留随机区间：1/4、1/1、0.5/2、5/5，量换向间隔。 | 停留 ~Uniform[Min,Max] 秒；1/1 固定 1 s；5/5 固定 5 s。 |
| **WF-T3** | P1 | 转速倍率：0.25 / 1.0 / 0.05；同时测战斗跟踪。 | 待机转速 ≈ VitesseRotation×倍率（T-34 主塔 7.5°/s@0.25）；战斗仍 30°/s 不受影响。 |
| **WF-T4** | P1 | 俯仰：无 flag / flag+1..25 / flag False 但字段在 / 越界 −30..60。 | 无 flag 固定 BasePitch；True 在 1..25° 扫；False 同无 flag；越界被夹到 −10..25°。 |
| **WF-T5** | P0/P1 | 删/换 manager 的后果 & 是否影响侦察：删 #53659 的引用 / 改指 #59014 / 改指 #59363；比较战斗瞄准、命中、以及“侦察范围内但不在炮塔指向”的发现时间。 | 删除后待机可能不动；战斗表现不变；发现时间只由 Scanner/Visibility 决定，与 Spread 无关。若发现时间变 → “纯姿态”被推翻。 |
| **WF-T6** | P1 | #114670 能否直接用：主塔指向 #114670（不改它）→ 观察 ±39.5°、1 s、1..25°。 | 可加载则证明它是有效对象；若报错/无动作则说明未完成。 |
| **WF-T7** | P2 | 共享/克隆独立性：同车两塔指不同 manager（M′ 40° vs 原 80°）是否各自生效。 | M′ 塔 ±20°、原塔 ±40°；#59092 不变。原版无混合样本，结果未知。 |
| **WF-OFF1** | P1 离线 | clone #59092 → 改 Spread 40 → 打包/重解析/校验；check 不报未声明属性。 | 7 字段/类型/值保持；原对象不变；strict schema 通过。 |

## 10. 未知项（open questions）

1. 随机助手 0xBB58C0 的分布/范围未细读（按调用形态推测 [0,1) 均匀）。
2. 待机状态机完整时序（先转后等？状态标签 1/2/3 的精确定义？一次循环是否选一个目标？会否重复抽到同一方位？）只从 0xDB6F10 / 0xD949E0 / 0xD93B60 的写入推断，未运行验证。
3. 触发条件：只在“无目标 + 静止”？移动中是否也跑？何时回正？是否受 Hold Fire / 掩蔽 / 角色影响？`TUniteBehaviourDescriptor.IdleLookProba=0.03` 是否与它联动？
4. 纯表现 vs 实际影响（探测/先发/命中/反应）——静态上未发现探测字段被引用；WF-T5 可证伪。
5. TurretRotationSpeedMultiplier 的乘法消费点未逐条追到；它乘水平还是也乘俯仰、是否影响加减速/战斗，待 WF-T3。
6. 0xDB00C0/0xDB0020 从运行时 +0x1f8/+0x1fc 的俯仰边界里还减去了 0xd93c10 引入的微调——“绝对度数=实际俯仰”只在初始值上确定。
7. Spread=0/负数/NaN/>AngleRotationMax：正数超限会被 min 夹；0 按公式半角=0（应只留基准角）；负数为负半角（疑似无效）；原版无样本、未测。
8. Wait=0、负数、Min>Max（代码无夹紧）未测；相等是否固定节拍待验。
9. #114670 为何 0 引用、为何 79/1–25°、原属哪个单位、是否 DLC/其他数据层还会引用——未知。
10. DCA 在 C++ RTTI 是本类子类（同 0x28 布局、共用 0x6DAC90），但 NDF 只列 5 个属性（id 1078–1082，无 UseCustomVerticalAngles/VerticalAngleMin）——数据层与运行期如何对齐、DCA 的 VerticalAngleMax=10 是否在另一偏移被读，未深究（超出本类）。
11. 只扫了 `everything.ndfbin`；其它 DLC/ndfbin/场景脚本里是否还有本类实例或按名引用，未扫。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式/验收）
- `data/reports/schema_reference.json` → `TUnitIdleManagerWatchForwardDescriptor`（3 objects / 7 props；本轮逐字段复算一致）
- `docs/modules/01-weapons.md` §TTurretTwoAxisDescriptor（旧浅层：三型 idle、WatchForward 1291、T-34 #59092）
- `docs/modules/deep/TTurretTwoAxisDescriptor.md` / `.json`（父链深档：13 属性、idle 四对象分布、T-34 两塔 #59092、#114670 未引用）
- `docs/modules/deep/TStateEngineModuleDescriptor.md`（边界：UnitIdle 状态机 ≠ 本类）
- `docs/UNIT_AUTHORING_GUIDE.md` L279（T-34 链 → `tunitidlemanagerwatchforwarddescriptor_59092`）
- `docs/UNIT_SCHEMA.md` L457 / L539（3 实例 / 7 属性；DCA 另列）
- `docs/NDF_WEAPONS.md` §附：炮塔/射界字段
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md`（AngleRotationMax/Base/VitesseRotation 的社区释义；无 idle 条目）；同目录 `movement-sensors.md`（通读，无 idle 条目）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L752–759、L780；`Type_85_III_CHI.unit.wsd` L763–770/L791；`XJU9_ZTQ15_CHI.unit.wsd` L763–770/L791（内联 80/1/4/0.25 + 共享）
- `archive/shelved/reverse_engineering/re_rtti.txt` L9143–9174（TUnitIdleManager* RTTI）
- `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785…ECDE`）只读静态：类/字段注册、vtable、RTTI、0xDAEDD0 / 0xDB6F10 / 0x6DAC90 / 0xD9F730 / 0xD949E0 / 0xD93B60 等（见 §8；本 session 脚本 `%TEMP%\wf_exe*.py`，未写仓库）
- web：`https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary`（读过，无 UnitIdleManager）；web_search `TUnitIdleManagerWatchForwardDescriptor` / `UnitIdleManagerDescriptor` / `TurretRotationSpeedMultiplier` / `UseCustomVerticalAngles` 无有效社区结果（查过）
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…9DC2C8`；126,019 对象 / 375 类）全量复算（2026-12-22）
