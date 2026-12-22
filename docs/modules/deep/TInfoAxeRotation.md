# TInfoAxeRotation — 信息轴旋转（外观铰链的轴向量与角度限位）

> **状态**：`needs_test`（数据层 + EXE 只读静态，2026-12-22；8 条 tests 全部 `not_run`） · **置信度**：确定（数据/EXE 静态层；运行时夹紧语义与坐标基底为推断）
> 只读源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）全量重算 + `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（pefile + capstone 静态）。**未启动游戏、未改 NDF。**

| 口径 | 数值 |
|---|---:|
| 对象 | **3**（#89903、#89904、#115101） |
| 声明属性 / 填充 | **3** / 9 次全填（每对象 3/3） |
| 完整签名 | 3 个对象完全相同，仅 `{AxeRotation, AngleMinDegree, AngleMaxDegree}` |
| 入边 / 出边 | **10** / **0** |
| 直接引用类 | 仅 `TCosmeticHingeOperatorDesc.Axis`（10/10） |
| 上游 | 10 hinge → 1,439 个 `Operators` 槽 → **280 模板** → 280 单位 |
| 模板覆盖 | #89903 = **280**；#89904 = **280**；#115101 = **0** |
| 在用轴 | 2：Z 轴 (0,0,1)=yaw；Y 轴 (0,1,0)=pitch+roll。X 轴 (1,0,0) 未用 |
| 角度 | 3/3 全是 **-180.0 / +180.0**（度） |

## 0. 一句话

`TInfoAxeRotation` 是 `TCosmeticHingeOperatorDesc.Axis` 指向的**「旋转轴信息」叶子对象**：`AxeRotation` 给三个 float 的轴向量，`AngleMinDegree` / `AngleMaxDegree` 给度制角度限位。全库只有 3 个：**#89903=(0,0,1) Z/yaw、#89904=(0,1,0) Y/pitch+roll、#115101=(1,0,0) 未用**，全部 ±180°。两个在用轴各自经铰链覆盖**全部 280 个模板 / 280 个单位**（279 架固定翼 + AH-1），改任何字段都要先 clone 轴，再 clone hinge，再改模板 `Operators[i]`。

## 1. 它做什么 / 引擎何时用它

1. **不是模块、不是算子**。它不是单位 `Modules` 里的任何 controller，也不在 `TDepictionTemplate.Operators` 里；它是外观铰链对象 `TCosmeticHingeOperatorDesc` 的 `Axis` 字段指向的**子对象**。NDF 层只有 3 个标量属性，没有行为字段。
2. **唯一入口链**：`单位 → Modules['ApparenceModel'] → TApparenceModelModuleDescriptor.Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Operators[i] → TCosmeticHingeOperatorDesc.Axis → TInfoAxeRotation`。全库唯一入边就是这个 `Axis`（10 条、10 个 hinge）。
3. **引擎用法（EXE 只读静态）**：铰链描述符实例化运行时类 `TCosmeticHingeOperator`；描述符 vtable 方法 `0x14902B0` 分配 `0x14` 字节，把 `[desc+0x14]`（= Axis 指针）抄到 `[runtime+8]`。运行时更新函数 `0x148C7B0` 取该轴对象 `+0x14` 的 3 个 float（`x,y,z`），经 `0x540EC0 → 0x540F10` 生成旋转矩阵并写骨骼（`0x979E90` / `0x6A5B50`）。`0x531F80` 用 `0.15915494 = 1/(2π)` 把角度换成圈数再算 sin/cos → 进入该处的角度是**弧度**。
4. **归一化**：`TInfoAxeRotation` 自己有 vtable（`0x1A322F4`，10 个方法）。其中 `0x1491C00` 读 `[this+0x14]/[+0x18]/[+0x1C]`，算 `sqrt(x²+y²+z²)`；若范数 ≠ 0 且 ≠ 1，就除以范数并写回 → 3 个 float 是**轴向量**，而引擎把它当单位向量处理。
5. **角度两字段**：NDF 值全是 `-180.0 / +180.0`（度）。EXE 属性 getter `0x148C630` 读 `[this+0xC]`、`0x148C620` 读 `[this+0x10]`，然后 `fmul 57.295776`（=180/π）返回 → 编辑/NDF 层以**度**暴露，内存存**弧度**（推断）。**但 `0x148C7B0` 里没有看到读 `+0xC/+0x10`，运行时到底在哪里夹紧、是不是夹紧，未定位，必须测试。**
6. **纯外观**：10 个在用 hinge 全是固定翼操纵面或 AH-1 炮塔座/炮管。实际玩法角行程/射界/转速在 `TAirplanePhysicsConfiguration`、`TTurretTwoAxisDescriptor` 等，另有其类和字段；本类不参与玩法，也无 ObjectReference 通向它们。

## 2. 三个实例全表

| ID | AxeRotation | AngleMinDegree | AngleMaxDegree | 入边 | 引用它的 hinge | 覆盖模板 | operator 槽 | 角色 |
|---:|---|---:|---:|---:|---|---:|---:|---|
| **89903** | (0.0, 0.0, 1.0) | -180.0 | 180.0 | 4 | 74641、77134、77135、77158 | 280 | 321 | Z / yaw：AH-1 tourelle1 + 方向舵 |
| **89904** | (0.0, 1.0, 0.0) | -180.0 | 180.0 | 6 | 74642、74643、77130–77133 | 280 | 1,118 | Y / pitch+roll：AH-1 tourelle1axe、tourelle3、副翼、升降舵 |
| **115101** | (1.0, 0.0, 0.0) | -180.0 | 180.0 | 0 | — | 0 | 0 | X / **未使用** |

- 3/3 `top=True`（TOPO 顶层对象）；3 个对象签名互相同一，属性集合恰好是声明的 3 个（无额外/未用属性）。
- **没有调试名**（无 `ClassNameForDebug` 等），ID 也不连续（899xx 两个、115101 在 115xxx）；只能按 ID/向量/引用认。
- 3 个对象就是全库全部的 `TInfoAxeRotation`；全库再没有其它类声明 `AxeRotation` / `AngleMinDegree` / `AngleMaxDegree`。

### 2.1 每个 hinge 指哪根轴（模板加权）

| 轴 | hinge | OperatorId | OperatedBone | 被多少模板引用 |
|---:|---:|---|---|---:|
| 89903 | 74641 | `tourelle1` | `Tourelle_01` | 1（AH-1） |
| 89903 | 77134 | `backStabilizerYaw` | `Lacet_1` | 41 |
| 89903 | 77135 | `backStabilizerYaw` | `Lacet_2` | 41 |
| 89903 | 77158 | `backStabilizerYaw` | `Lacet` | 238 |
| 89904 | 74642 | `tourelle1axe` | `Axe_Canon_01` | 1（AH-1） |
| 89904 | 74643 | `tourelle3` | `Tourelle_03` | 1（AH-1） |
| 89904 | 77130 | `leftWingRoll` | `Roulis_G` | 279 |
| 89904 | 77131 | `rightWingRoll` | `Roulis_D` | 279 |
| 89904 | 77132 | `leftStabilizerPitch` | `Tangage_G` | 279 |
| 89904 | 77133 | `rightStabilizerPitch` | `Tangage_D` | 279 |

- **#89903 的 4 个 hinge**：1 + 41 + 41 + 238 = **321 槽**，模板并集 = 1（AH-1）+ 41（六铰链）+ 238（五铰链）= **280 个不同模板**。
- **#89904 的 6 个 hinge**：1 + 1 + 279×4 = **1,118 槽**，模板并集 = AH-1 + 279 架固定翼 = **280 个不同模板**。
- 合计 1,439 个 operator 槽、280 个模板。**两个在用轴各自都到达全部 280 个模板/单位**——只是占的 `Operators` 槽不同（#89903 在 AH-1 yaw 槽和方向舵槽，#89904 在 4 个翼面槽和 AH-1 另两槽）。

### 2.2 上游 1:1 链（全量重算）

```
10 hinges → 280 TDepictionTemplate（1,439 个 Operators 项）
          → 280 TTimelyReceiverFactoryCarrier（DepictionTemplate，每个模板恰 1）
          → 280 TApparenceModelModuleDescriptor（Depiction，每个恰 1）
          → 280 TUniteAuSolDescriptor（Modules['ApparenceModel']，每个恰 1）
          = 279 架固定翼 + 1 架 AH-1（Unit_AH1_Cobra_Sidewinder #20305）
```

- 280/280 模板、载体、外观模块、单位逐级 1:1；无重复引用。
- 单位组成：279 固定翼（Factory 7 的 264 + Factory 12 的 15）+ 1 AH-1（Factory 11）；无地面/舰船单位；**T-34 完全不用本类**。
- 与 batch22 `TCosmeticHingeOperatorDesc` 深档一致；本档已用全量重算独立复核上述计数与入边。

## 3. 字段速查

| 字段 | 类型 | 含义 / 典型值 | 改法 / 坑 |
|---|---|---|---|
| `AxeRotation` | `Vector`（NDF Vector3 = 3×Float32） | 旋转轴向量。3/3 都是单位主轴：#89903=(0,0,1)、#89904=(0,1,0)、#115101=(1,0,0)。**同一个 (0,1,0) 既驱动副翼 roll 又驱动升降舵/AH-1 炮管 pitch** → 不是世界/模型坐标轴，推定骨骼局部/绑定基底。 | 改前 clone 轴。写单位向量；EXE `0x1491C00` 会归一化，但别依赖。坐标基底/符号未实机；左右翼面反向不是改向量符号（IAR-T3）。 |
| `AngleMinDegree` | `Float32` | 角度下限（度）。3/3 = **-180.0**。NDF 层以度暴露；getter `0x148C630` 读 `+0xC` ×180/π → 推断内存存弧度。运行时夹紧点未定位。 | 与 Max 成对；写度（-10 就是 -10°，不是 -0.1745）。**不要抄 TCosmeticTurretOperatorDesc 的弧度档**。设窄范围后若无效，先做 IAR-T1/T2。避免 Min>Max / 越出 ±180。 |
| `AngleMaxDegree` | `Float32` | 角度上限（度）。3/3 = **+180.0**。getter `0x148C620` 读 `+0x10` ×180/π。 | 同 `AngleMinDegree`：clone 轴后改，单位度，与 Min 成对；原版只有 ±180 一个档位，没有第二个样本可抄。 |

### 3.1 EXE 对象布局（静态反汇编所得）

| 偏移 | 内容 | 证据 |
|---:|---|---|
| `+0x00` | vtable（`0x1A322F4`，10 方法；COL `0x1C64768`） | 名字 `. ?AVTInfoAxeRotation@Eugen@@` @ `0x1FD9EA4` |
| `+0x04` / `+0x08` | 基类/标志（未逐字段定名） | 析构 `0x148BE00` 写 vtable，`0x55D190` 置位 `[this+8]` 等 |
| `+0x0C` | `AngleMinDegree`（float，**弧度**） | 注册函数 `0x1497E10` 的 getter `0x148C630`：`fld [ecx+0xC]; fmul [0x1a330e0]` |
| `+0x10` | `AngleMaxDegree`（float，**弧度**） | getter `0x148C620`：`fld [ecx+0x10]; fmul [0x1a330e0]` |
| `+0x14` | `AxeRotation.x` | 属性注册：名字 `AxeRotation` + offset 参数 `0x14`（`0x544C60`）；归一化读 `+0x14` |
| `+0x18` | `AxeRotation.y` | 归一化 `0x1491C00` |
| `+0x1C` | `AxeRotation.z` | 归一化 `0x1491C00` |

- `0x1a330e0 = 57.295776 = 180/π`。getter 以**度**返回、NDF 字段值也是度；因此内存字段是弧度（**推断**，加载器换算点未定位）。
- `0x1491C00`（TInfoAxeRotation vtable slot 7）：读 `[this+0x14]/[+0x18]/[+0x1C]` → `sqrt(x²+y²+z²)` → 若 `norm > 0` 且 `norm != 1`（常量 `0x194b460=0.0`、`0x19407b8=1.0`）则除以范数写回。**轴向量应写单位向量**。
- 常量 `0x1a330e0`、`0x1a32368`（`AxeRotation` 字符串）、`0x1a32374`（`AngleMinDegree` 字符串）都在注册函数 `0x1497E10` 附近被引用。

### 3.2 度还是弧度？

| 层 | 单位 | 证据 |
|---|---|---|
| NDF / 编辑器 / schema 字段名 | **度** | 名字 `AngleMinDegree`/`AngleMaxDegree`；3 个对象的值全是 -180.0 / 180.0 |
| 运行时内存 | **弧度**（推断） | 属性 getter `0x148C630`/`0x148C620` 读内存后 ×180/π 才返回度 |
| 铰链旋转矩阵 helper | 弧度 | `0x148C7B0` → `0x540EC0` → `0x531F80`：angle × `0.15915494 = 1/(2π)` 后做 sin/cos 范围归约 |

**写 NDF 时按度写**（-10 / +10），不要抄 `TCosmeticTurretOperatorDesc` 的 `MinYAngle=-0.1745` 这类弧度值——那是另一个类的 106 个对象。

## 4. 关系与对账

### 4.1 引用图

- **出边：0**。3 个对象都是叶子；三属性全是标量（Vector3 / Float32），没有子对象、List、MapList、字符串或资源。
- **入边：10 条 ObjectReference**，全部来自 `TCosmeticHingeOperatorDesc.Axis`（10 个不同 hinge 对象各 1 条）；无嵌套列表/Map 路径，无其它类/字段。
  - #89903：4 条（74641、77134、77135、77158）
  - #89904：6 条（74642、74643、77130、77131、77132、77133）
  - #115101：0 条
- **共享**：两个在用轴都是多模板共享，且各自覆盖全部 280 个模板/280 个单位。**没有写时复制**：直接改 #89903/#89904 就会波及全部铰链外观。只有 #115101 是零引用。

### 4.2 谁不引用本类（别混）

- `TCosmeticTurretOperatorDesc`（106 个，batch15）：有 `MinZAngle/MaxZAngle/MinYAngle/MaxYAngle` 等**弧度**字段并逐值镜像玩法 `AngleRotation*`；它是独立算子，**不引用本类**。不要拿它的角度档抄到本类。
- `TCosmeticRotorPortingDesc` / `TGfxDescriptorRotor`（batch24）：旋翼转动是另一套（RPM、RotationAxis 等）；**不引用本类**。
- `TAirplanePhysicsConfiguration` 的 `Aileron/Elevator/RudderAngularRangeInDeg`、`AileronPosition*` 等气动/舵面角行程：与本类无 ObjectReference，只是同在固定翼单位链上；不要做等值对账（AH-1 玩法 220°/−75..+10° 与 hinge 的 ±180° 也不相等）。
- `TTurretTwoAxisDescriptor` / `TTurretUnitDescriptor`：玩法炮塔；只通过字符串 `Tag` ↔ hinge 的 `OperatorId` 绑定（只在 `tourelle1`、`tourelle3` 两例），不引用 `TInfoAxeRotation`。
- **T-34 不用本类**：`Unit_T34_85M #19914` 的 295 对象全引用 BFS 中 0 个 `TInfoAxeRotation`、0 个 hinge；模板 #53658 的 8 个 Operators 是 SetToPose / 2 个 `TCosmeticTurretOperatorDesc` 等。示例用 A-10 / AH-1。

## 5. 典型样本

### 5.1 A-10 Thunderbolt II（六铰链组；`Unit_A10_Thunderbolt_II #20557`，模板 `#56838`）

```text
TDepictionTemplate #56838
  Operators[1] #77130 TCosmeticHingeOperatorDesc  leftWingRoll        Roulis_G       → Axis #89904 (0,1,0) ±180
  Operators[2] #77131 TCosmeticHingeOperatorDesc  rightWingRoll       Roulis_D       → Axis #89904 (0,1,0) ±180
  Operators[3] #77132 TCosmeticHingeOperatorDesc  leftStabilizerPitch Tangage_G      → Axis #89904 (0,1,0) ±180
  Operators[4] #77133 TCosmeticHingeOperatorDesc  rightStabilizerPitch Tangage_D     → Axis #89904 (0,1,0) ±180
  Operators[5] #77134 TCosmeticHingeOperatorDesc  backStabilizerYaw   Lacet_1        → Axis #89903 (0,0,1) ±180
  Operators[6] #77135 TCosmeticHingeOperatorDesc  backStabilizerYaw   Lacet_2        → Axis #89903 (0,0,1) ±180
```

这是典型的**双轴两用**：#89904 在同一模板里既给副翼（roll）又给升降舵（pitch），#89903 给双方向舵。改 A-10 的左副翼测试只需动 `Operators[1]`（先 clone #89904 和 #77130）。

### 5.2 AH-1 Cobra Sidewinder（唯一同时用两个在用轴的模板；`#20305`，模板 `#55675`）

```text
TDepictionTemplate #55675
  Operators[0] #74641  tourelle1     Tourelle_01   → Axis #89903 (0,0,1) ±180   （炮塔座 yaw；Tag 'tourelle1'）
  Operators[1] #74642  tourelle1axe  Axe_Canon_01  → Axis #89904 (0,1,0) ±180   （炮管 pitch；无 Tag）
  Operators[2] #74643  tourelle3     Tourelle_03   → Axis #89904 (0,1,0) ±180   （Tag 'tourelle3'）
```

- 这里是官方数据里 `(0,1,0)` 同时当 pitch 的又一例（另两个是副翼 roll）——**基底不是世界 Y**。
- 同模板另外两项是 MovementSound #74517、RotorPorting #74534；和本类无关。

### 5.3 社区 rd_mod 里的同一格式（J-20 / KJ-2000）

`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L294–326（`XJU9_KJ2000_CHI.unit.wsd` 同段）在自建模型上内联了同样的写法：

```text
@object_43 TInfoAxeRotation toplevel (
    AxeRotation : t0b = ( 0.0, 1.0, 0.0 )
    AngleMinDegree : t05 = -180.0
    AngleMaxDegree : t05 = 180.0
)
```

副翼/升降舵用 `(0,1,0)`、方向舵用 `(0,0,1)`，全部 ±180——与官方 3 轴/±180 一致。说明该对象的文本语法与主流值已被社区用过；**但社区只做了静态/模型验证，控制面转动效果仍待实机**（见铰链深档 §5.5）。

## 6. 怎么用 / 怎么改

1. **入口**：`/unit` 下钻 `单位 → Modules['ApparenceModel'] → Depiction → TTimelyReceiverFactoryCarrier → TDepictionTemplate → Operators[i] → TCosmeticHingeOperatorDesc → Axis → 本对象`。只读脚本可直接找 `TDepictionTemplate.Operators` 里的 `TCosmeticHingeOperatorDesc`，再读其 `Axis`。
2. **只读辨认**（3 个对象没有名字）：`#89903=(0,0,1)` Z/yaw（方向舵+AH-1 tourelle1）；`#89904=(0,1,0)` Y/pitch+roll（四个翼面+AH-1 另两铰链）；`#115101=(1,0,0)` X 未用（0 入边）。
3. **只改一个单位的一条铰链**（推荐）：
   - clone `TInfoAxeRotation` → 改 `AxeRotation`（单位向量）与 `AngleMinDegree`/`AngleMaxDegree`（度）；
   - clone 引用它的 `TCosmeticHingeOperatorDesc` → 把 `hinge.Axis` 指向新轴；
   - 只把目标模板的 `Operators[i]` 换成新 hinge。
   - **原轴 #89903/#89904 不能动**（分别 4/6 个 hinge、各自 280 模板）。
4. **只改一个单位的外观角度**：clone 轴（不要只 clone hinge；hinge 仍指原轴时改新轴没效果，改原轴会泄漏）；把角度写为度（如 -10/+10）；再按上一步改 hinge 和模板指针。原版只有 ±180 一个档，收窄后必须实测（IAR-T1/T2）。
5. **换旋转平面 / 增加新轴**：clone 轴，改 `AxeRotation` 为另一个单位向量（X 轴可直接借用未引用且只读的 #115101，或用 clone 的新轴），同步改 hinge.Axis 与模板指针。`OperatedBone`/`OperatorId` 仍决定转哪根骨/走哪个通道（属于铰链类，不归本类）；只改向量不等于换骨骼。
6. **不要改**：玩法射界/转速/挂载/AI（`TTurret*Descriptor`、`TAirplanePhysicsConfiguration`）；`DisabledOperators` 对 wing/舵名的效果未测；不要把 `TInfoAxeRotation` 加到 `Modules`。
7. **校验**：原轴入度应保持 #89903=4 / #89904=6 / #115101=0；新轴入度 = 接到它的 hinge 数；新 hinge 只被目标模板 `Operators[i]` 引用；没改动其它模板。NDF/schema 不校验向量长度、角度范围或 Min≤Max；`core/unit_editor.py check` 只覆盖导入模块，外观链要用 `/unit` 或只读脚本查。
8. **如果改完没效果**：先看是不是忘了改 `hinge.Axis` 指针，或改的是没人引用的 #115101；再按 IAR-T1/T2 确认 `AngleMin/Max` 到底夹不夹紧；最后才怀疑向量/基底（IAR-T3）。

## 7. 主要坑

- **共享最重**：每个在用轴都覆盖全部 **280 模板 / 280 单位**。#89904 被 6 个 hinge 引用（1,118 槽）、#89903 被 4 个 hinge（321 槽）。原地改任一轴 = 影响全部 279 架固定翼 + AH-1 的舵面/炮塔外观。必须 clone 轴 → clone hinge → 改模板指针。
- **不是模块/算子**：不在单位 `Modules` 里；不要给它找 controller，也不要当「轴旋转模块」。
- **#115101 不是第三个可用轴**：零入边，不接 hinge 什么也不影响；直接改它无效果。需要 X 轴必须显式克隆 hinge 再指向它。
- **两个在用轴的模板集合都是全部 280**（仅槽不同）：别以为 #89903 只给 AH-1 或 #89904 只给某个机型。
- **单位是度**：本类 ±180.0 是度；不要抄 `TCosmeticTurretOperatorDesc` 的弧度档（-0.1745、0.4363…）。EXE getter ×180/π 推断内存弧度，但 NDF 仍写度。
- **同一个 (0,1,0) 既 roll 又 pitch**：不能按世界 Y 解释，也不能靠改向量符号让左右翼面反向（左右同轴同 ±180）。基底待 IAR-T3。
- **别写非单位/零向量**：EXE 有归一化方法（`0x1491C00`，范数 0 或 1 时跳过），但何时调用/零向量后果未知；NDF 不校验。稳妥只写单位基向量。
- **±180 是唯一档位**：数据无法证明 `AngleMin/Max` 真被运行时夹紧；先测（IAR-T1/T2/T7）再依赖。Min>Max、越出 ±180、Min=Max 全未测。
- **无调试名、ID 不连续**：#89903/#89904 在前、#115101 在 115xxx；只能按 ID/向量认，别按 ID 猜。
- **只 clone 轴不改 hinge.Axis = 没效果；只 clone hinge 不改 Axis = 仍共享原轴**。要改的是「轴对象 + hinge.Axis 指针 + 模板 `Operators[i]` 指针」三处。
- **别与 TurretOperator / RotorPorting 混**：它们各有角度/转子字段（弧度/RPM），全库对 `TInfoAxeRotation` 零引用。
- **`TAirplanePhysicsConfiguration` 的 `*AngularRangeInDeg` 不是判据**：与本类无引用，数值也不相等（AH-1 玩法 220°/−75..+10° vs hinge ±180°）。
- **T-34 不用本类**：0 实例 / 0 hinge。用 A-10（#20557/#56838）或 AH-1（#20305/#55675）。
- **属性名唯一**：`AxeRotation`/`AngleMinDegree`/`AngleMaxDegree` 全库只由本类声明；不要去找「另一个 AngleMinDegree」。
- **改完静态回读**：原轴入度 4/6/0 不变；新轴入度 = 指向它的 hinge 数；目标模板的 `Operators[i]` 已换；其它模板的入度不变。NDF 不校验向量/角度合法性，校验器不会报这类错。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | 做什么 | 预期 / 判读 |
|---|---|---|
| **IAR-T1** | clone #89904→A（保持 (0,1,0)）设 Min=-5、Max=+5；clone #77130→H，H.Axis→A；A-10 #56838.Operators[1]→H（右副翼仍指原轴）。滚转看左右副翼。 | 若按度夹紧：左副翼只 ±5°、右副翼照常；若不变→本路径不靠这俩字段；若幅度像把 5 当弧度→单位/换算不符。记录崩溃/反向。 |
| **IAR-T2** | clone #89904→A 设 Min=-10、Max=+20；clone #77130→H；A-10 #56838.Operators[1]→H。 | 若 clamp：左副翼两个方向分别约 10°/20°；若仍对称/全行程→另有规则或未参与夹紧。记录上下偏方向。 |
| **IAR-T3** | clone #77130→H，H.Axis→原版未用的 #115101（(1,0,0)，0 入边）；A-10 #56838.Operators[1]→H；可另用 clone 轴 (0,0,1) 对照。 | 左副翼绕 X 扭转/换平面 → 向量被原样当轴、非世界 Y；若仍绕 Y 或不动→可能只接受某些轴或另有基底。确认 #115101 可只读借用。 |
| **IAR-T4** | clone #89904→A 设 (0,2,0)；clone #77130→H；A-10 #56838.Operators[1]→H；与原 (0,1,0) 比。 | 同幅度 → 运行时归一化（EXE 有 `0x1491C00`）；若幅度/方向改变 → 该路径不归一化，只能写单位向量。 |
| **IAR-T5** | clone #89904→A 设 (0,0,0)；clone #77130→H；A-10 #56838.Operators[1]→H。 | 预期不转/变形或报错；若崩溃/NaN 扩散 → 零向量危险。记录归一化跳过时的实际行为。 |
| **IAR-T6** | **仅在一次性 NDF 副本/沙盒**：把原 #89903.AxeRotation (0,0,1)→(1,0,0)，不 clone 不改指针；看 A-10 #20557 方向舵与 AH-1 #20305 tourelle1。 | 两处同时换平面 → 证实原地修改影响全部 280 模板/单位；若不变→另有缓存/未用该轴。不要在实际存档做。 |
| **IAR-T7** | clone #89904→A1 设 Min=-200/Max=+200；clone→A2 设 Min=+10/Max=-10；各 clone #77130→H，A-10 #56838.Operators[1]→对应 H。 | 记录越界是夹到 ±180、绕回 360°、原样接受还是不动；Min>Max 是交换、无动作、NaN 还是崩溃。无保证，只摸边界。 |
| **IAR-T8** | clone #89904→A 删除 AngleMinDegree、AngleMaxDegree（只留 AxeRotation）；clone #77130→H；A-10 #56838.Operators[1]→H；另做一组两字段都设 0。 | 缺省若走全行程则照常动；若被锁死则默认 0；若崩溃则两属性运行时必填。记录缺省 vs 0。 |

## 9. 未知 / open questions

1. **AngleMin/Max 的运行时夹紧语义未定位**：`0x148C7B0`（铰链更新）只见轴向量路径，没看到读轴对象 `+0xC/+0x10`。它是 clamp、wrap、缓动范围还是仅编辑器/动画元数据，未知。
2. **AxeRotation 坐标基底/符号**：同一个 (0,1,0) 同时是 roll/pitch；是骨骼局部、父骨还是绑定基底？右手定则还是相反？左右翼面反向从哪来？需 IAR-T3。
3. **归一化调用时机与零向量**：EXE 有 `0x1491C00`，但何时调用（NDF 加载/校验/每次旋转前）未知；范数 0 跳过后矩阵如何未知（IAR-T4/T5）。
4. **NDF 度 ↔ 内存弧度的换算点**：getter ×180/π 只是反推；加载器哪个函数写 `+0xC/+0x10`、写的是弧度还是度，未定位。NDF 侧字段/数值是度是确定的（IAR-T1 可终证）。
5. **合法域**：Min>Max、±180 之外、Min=Max=0 全无原版样本（IAR-T7/T8）。
6. **#115101 为什么存在**：X 轴对象 top=True、0 入边，在 115xxx 区间；是历史残留、被删铰链，还是留给未来的 X 轴？谁创建、原指什么，NDF 查不到。
7. **X 轴/任意向量能否真用于铰链**：原版只见 Y/Z。引擎是否只接受主轴、会拒绝还是夹取，未知（IAR-T3）。
8. **是否纯外观无玩法副作用**：本类无玩法字段，但改轴/限位后是否影响命中盒、AI、发现、后坐、物理，未测（预期纯外观）。
9. **运行时更新频率与驱动源**：`0x148C7B0` 用 runtime+4 的 token 经 `0x1492B20` 从某个动画/状态对象取 float，再以弧度算 sin/cos；该 float 的语义（输入/气动/炮塔瞄准/仅状态动画）未实测。
10. **低 LOD / DisabledOperators**：1,675 个描述符的 `DisabledOperators` 从未提到这些 wing/yaw 名；低模缺骨时自失效还是报错未知（沿铰链深档未测项）。
11. **其它潜在消费者**：全量 ObjectReference 扫描只有 `TCosmeticHingeOperatorDesc.Axis`；代码/脚本是否按字符串/反射另读本类（如编辑器）未知。
12. **Angle 限位与玩法角行程谁优先**：`TAirplanePhysicsConfiguration.*AngularRangeInDeg` 与本类无引用，但最终可见幅度谁限制谁，未测。

## 10. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式；key_fields 覆盖全部声明属性；tests 只写实验规格）。
- `data/reports/schema_reference.json` → `TInfoAxeRotation`（objects=3；`AngleMaxDegree` Float32 3/3、`AngleMinDegree` Float32 3/3、`AxeRotation` Vector 3/3）。
- `data/ndf/everything.ndfbin` 只读全量重算（`core/ndf.py`；126,019 对象 / 375 类；本类 3 对象 / 10 入边 / 0 出边 / 280 模板 / 280 单位 / 1,439 槽）。
- `data/modules/deep/TCosmeticHingeOperatorDesc.json`、`docs/modules/deep/TCosmeticHingeOperatorDesc.md`（batch22 深档：10 hinge、2 在用轴、±180、T-34 不用、CHT-T1..T6；本轮独立重算核对）。
- `docs/modules/deep/TCosmeticTurretOperatorDesc.md`（batch15：该类的角度是弧度、逐值镜像玩法 AngleRotation*；与本类无引用，不要混）。
- `docs/modules/deep/TCosmeticRotorPortingDesc.md`（batch24：同族外观算子运行时的 EXE 静态反汇编格式参照；与本类无引用）。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（Vector3=0x0B、Float32=0x05、ObjectReference=0xBB..；严格 schema、无继承、弱类型引用）。
- `docs/UNIT_SCHEMA.md` L460（`TInfoAxeRotation | 3 | 3 | AngleMaxDegree, AngleMinDegree, AxeRotation`）。
- `docs/modules/00-overview.md`（外观链 TTimelyReceiverFactoryCarrier → TDepictionTemplate → TDepictionDescriptor；无本类单独条目）。
- `docs/modules/03-visual.md`（grep `InfoAxeRotation`/`AxeRotation`/`AngleMinDegree`/`AngleMaxDegree`：0 命中；只确认 TDepictionTemplate.Operators 是 16 类外观算子列表）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（已读全文：Materials / Texture alpha / Models and LODs / Animation；无 hinge 或本类条目）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（浏览：OperatorId/外观算子；无本类专门条目）。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L294–326 与 `XJU9_KJ2000_CHI.unit.wsd` 同段（社区内联 TInfoAxeRotation：(0,1,0)/(0,0,1) ±180）。
- `data/orig/WarGame3.exe.orig` 只读静态（pefile + capstone，非启动游戏）：属性注册 `0x1497E10`、getter `0x148C630`/`0x148C620`、归一化 `0x1491C00`、vtable/COL `0x1A322F4`/`0x1C64768`、desc→runtime `0x14902B0`、update `0x148C7B0`、矩阵 helper `0x540EC0`/`0x540F10`、sin/cos 归约 `0x531F80`、常量 `0x1a330e0=180/π`。
- `archive/shelved/reverse_engineering/re_rtti.txt` L15477–15480、L15538–15541、L15573（`TInfoAxeRotation` / `TCosmeticHingeOperatorDesc` / `TCosmeticHingeOperator` / `TProperty<MVTInfoAxeRotation>` / `refptr<TInfoAxeRotation>` property traits）。
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md`（旧浅层表：`TInfoAxeRotation | 3 | 280 | 3 | share_optional`，与本次 3/280/3 一致）。
- `%TEMP%` 只读 Python 重算（`core/ndf.py`；无写入 NDF）；方法见 `docs/NDF_DATA_GRAMMAR.md` 与 `core/ndf_explore.py`。
