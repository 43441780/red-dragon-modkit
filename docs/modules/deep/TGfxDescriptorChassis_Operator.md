# TGfxDescriptorChassis_Operator — 图形描述符·车体悬挂子算子（行程 / 回中 / 阻尼）

> 状态：`needs_test`　·　置信度：**数据/引用/EXE 注册 = 确定；字段运行时语义 = 强推测**　·　作者：`deep-chassisop`　·　更新：2026-12-22
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串）全量只读重算；`data/orig/WarGame3.exe.orig` 只读静态反汇编。没有启动游戏、没有改 NDF。

## 0. 一句话

`TGfxDescriptorChassis_Operator` 是 `TGfxDescriptorChassis` 的**单通道姿态参数块**：每个对象只有 4 个 `Float32`（行程下限 / 上限、回中吸引、阻尼），被 chassis 的 3 个字段分别用来设定车体骨**垂向位移、纵倾、侧倾**三路程序化摆动的幅度与回稳。全库仅 **4 个实例**，全部匿名、全部被引用，自身不引用任何对象；间接覆盖 **1,260 个地面单位**。

## 1. 速览

| 项 | 值 |
|---|---|
| 实例数 | **4**：`#94114`、`#94115`、`#94185`、`#94186` |
| 声明属性 | **4**：`Debattement_Min`、`Debattement_Max`、`Attraction`、`Amortissement`（property id 1299–1302） |
| 类型 | 全 `Float32`（无 Bool / 字符串 / 枚举 / 引用） |
| 填充 | 4 × 4 = **16/16** 全填；0 缺失、0 Unset；每个实例的 4 属性集合完全相同 |
| 命名 | 全部**无** `ClassNameForDebug`、无 `_ShortDatabaseName`，只能按 id 认 |
| TOPO | 4/4 **top=False**（纯被引用子对象，不是根对象） |
| 出边 | **0**（4 个字段全是标量） |
| 入边 | **12**，全部来自 `TGfxDescriptorChassis` 的 3 个 `ObjectReference` 字段；入度 4 / 6 / 1 / 1 |
| 间接覆盖 | 4 个 chassis → 4 个 cport → **1,260** 个 TDepictionTemplate → **1,260** 个 TUniteAuSolDescriptor |
| 旧统计 | `units_using=1621`（archive 旧表）与当前重算 1,260 不符，**已作废** |

**是**：车体整体姿态的三路（上下 / 俯仰 / 侧倾）限幅、回中、阻尼参数；纯外观表现层。
**不是**：模块、模板、网格、骨骼 rig、逐轮悬挂定义；不是 `TGfxDescriptorChassis` 的父/子类，也没有引用它的其它类。

## 2. 四个字段

schema_reference 的 `meaning` 是自动直译（`amortissement`、`attraction`、`debattement` 都标了“未确认词”），不能当定义。下表语义按法文词义 + EXE 近亲 `TGfxDescriptorBoneOperator` 的同名字段族推断。

| 字段 | 类型 | 含义（推断） | 4 实例原值（#94114 / #94115 / #94185 / #94186） | 怎么改 |
|---|---|---|---|---|
| `Debattement_Min` | Float32 | 行程/摆幅**下限**（débattement=行程；clamp 下界） | −10 / −5 / −5 / −5 | 与 Max 成对改，保持 Min<0<Max；别反转区间。改前 clone |
| `Debattement_Max` | Float32 | 行程/摆幅**上限**（clamp 上界） | 10 / 5 / 5 / 5 | 原版全对称；先 ±5→±1 试摆幅是否变小（GCO-T1/2） |
| `Attraction` | Float32 | **回中/吸引强度**：把通道拉回静止位的恢复项（推测） | 10 / 10 / 10 / 10 | 4/4 唯一值，无原生对照；试 0 / 1 / 100（GCO-T4） |
| `Amortissement` | Float32 | **阻尼**：衰减往复振荡、决定回稳快慢（推测） | 5 / 5 / 6 / 8 | **唯一有原生差异的调参维度**；优先改它（GCO-T5） |

要点：

- 语义强度来自三处：① 法文词义（débattement=行程、attraction=吸引、amortissement=阻尼）；② EXE 里 `TGfxDescriptorBoneOperator` 注册了同一组字段名（另有 `Elastic`/`Operation`/`Axe`/`Bruit`/`Center`/`Offset`，是通用骨骼弹簧算子）；③ 3 个字段按“垂直 / 纵倾 / 侧倾”三路分别指向它。
- **量纲未知**：旋转通道的 ±5 是不是 5°、垂直通道的 ±10 是不是 10 cm，均未实测；不要拿两路数值直接换算。
- **4/4 只有 `Amortissement` 在变**（5/5/6/8）；`Attraction` 恒 10。原版唯一“按通道调阻尼”的样本是 `#81244`（T-34 组）：pitch 6、roll 8，而且用了两个独立 operator。

### 2.1 EXE 注册了 6 个字段，NDF 只暴露 4 个

`0x9603c0–0x96045e` 的注册代码（`0x544860` = Float32 helper）依次注册：

| 偏移 | 字段 | NDF 属性名？ |
|---|---|---|
| 0x0c | `Debattement_Min` | ✅ |
| 0x10 | `Debattement_Center` | ❌ EXE-only（1,996 个 NDF 属性名里 0 命中） |
| 0x14 | `Debattement_Max` | ✅ |
| 0x18 | `Offset` | ❌ EXE-only（0 命中） |
| 0x1c | `Attraction` | ✅ |
| 0x20 | `Amortissement` | ✅ |

对象大小 `0x24` B = 0x0c 头 + 6×4 float。`Debattement_Center` / `Offset` 在 NDF 实例中完全不可见（4 个实例都只有 4 字段），**严格 schema 写不进去**，不要加到编辑器或 JSON。其默认值大概率是 0，但未验证；语义未知（见 §9）。

## 3. 四个实例与取值

| 对象 | Debattement_Min | Debattement_Max | Attraction | Amortissement | 角色 | 谁引用（字段） | 入度 | 模板 | 单位 |
|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| `#94114` | −10.0 | 10.0 | 10.0 | 5.0 | **垂直位移** | `#81179`/`#81215`/`#81229`/`#81244` 的 `Operator_Translate_Vertical` | 4 | 1,260 | 1,260 |
| `#94115` | −5.0 | 5.0 | 10.0 | 5.0 | **俯仰 + 侧倾**（同一对象填两路） | `#81179`/`#81215`/`#81229` 的 `Operator_Rotate_Pente` 与 `Operator_Rotate_Roulis` | 6 | 760 | 760 |
| `#94185` | −5.0 | 5.0 | 10.0 | 6.0 | **俯仰** | `#81244` 的 `Operator_Rotate_Pente` | 1 | 500 | 500 |
| `#94186` | −5.0 | 5.0 | 10.0 | 8.0 | **侧倾** | `#81244` 的 `Operator_Rotate_Roulis` | 1 | 500 | 500 |

- **4 个完整签名两两不同**（distinct=4）：(−10,10,10,5)、(−5,5,10,5)、(−5,5,10,6)、(−5,5,10,8)。
- distinct 计数：`Debattement_Min` 2、`Debattement_Max` 2、`Attraction` 1、`Amortissement` 3。
- 用户数：`#94114` = 4 chassis / 1,260；`#94115` = 3 chassis / 760（303+222+235）；`#94185`、`#94186` 各 1 chassis（#81244）/ 500（同一组单位）。
- 4 个 chassis 组（cport → chassis → 单位数）：`#58995→#81179` 303；`#59041→#81215` 222；`#59060→#81229` 235；`#59083→#81244` 500。覆盖全库 2,204 个 `TUniteAuSolDescriptor` 的 57.2%（有外观模块的 1,832 个里 68.8%）。

## 4. 引用图、共享与 LOD

### 4.1 出边：0

4 个字段全部是 `Float32`，没有 `ObjectReference`、List、Map。本类不引用任何对象。

### 4.2 入边：12 条，全部来自 `TGfxDescriptorChassis`

| 来源字段 | 边数 | 指向 |
|---|---:|---|
| `TGfxDescriptorChassis.Operator_Translate_Vertical` | 4 | `#94114` ×4（#81179 / #81215 / #81229 / #81244） |
| `TGfxDescriptorChassis.Operator_Rotate_Pente` | 4 | `#94115` ×3（#81179 / #81215 / #81229）+ `#94185` ×1（#81244） |
| `TGfxDescriptorChassis.Operator_Rotate_Roulis` | 4 | `#94115` ×3 + `#94186` ×1（#81244） |

全库 126,019 个对象所有属性（含 List/Map 内嵌引用）扫描后，没有其它类/字段引用这 4 个对象。入度 = 4 / 6 / 1 / 1。

### 4.3 向上 1:1 链（已复核）

```
TUniteAuSolDescriptor (1,260 个不同单位)
  └ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor (1,260，每个单位 1 个)
      └ Depiction → TTimelyReceiverFactoryCarrier (1,260)
          └ DepictionTemplate → TDepictionTemplate (1,260)
              └ Operators[] 中 1 个 TCosmeticChassisPortingDesc（OperatorId='Chassis'；303/222/235/500）
                  └ ChassisDescriptor → TGfxDescriptorChassis（4）
                      ├ Operator_Translate_Vertical → TGfxDescriptorChassis_Operator
                      ├ Operator_Rotate_Pente      → TGfxDescriptorChassis_Operator
                      └ Operator_Rotate_Roulis     → TGfxDescriptorChassis_Operator
```

4 个 chassis 与 cport 一一对应：`#58995→#81179`、`#59041→#81215`、`#59060→#81229`、`#59083→#81244`；每个模板恰有 1 个 ChassisPorting。

### 4.4 共享矩阵（改前必看）

| 对象 | 被几个 chassis 用 | 被几个字段引用 | 影响的单位 | 风险 |
|---|---:|---:|---:|---|
| `#94114` | 4 | 4（全 Translate_Vertical） | **1,260** | 改这一项 = 改所有走 chassis 悬挂的车 |
| `#94115` | 3 | 6（Pente + Roulis 各 3） | **760** | 同时修改 3 个 chassis 的俯仰与侧倾 |
| `#94185` | 1 | 1（#81244 Pente） | 500 | 只影响 #81244 组 |
| `#94186` | 1 | 1（#81244 Roulis） | 500 | 只影响 #81244 组 |

### 4.5 LOD：原版只有 high 生效

全库 1,260 个 ChassisPorting 模板里：**1,259 个**各有 6 个 `DepictionAlternatives` 描述符——1 个 high 的 `DisabledOperators` 不含 `'Chassis'`，其余 5 个（mid / low / wrecked*）都含；剩 **1 个**模板只有 1 个描述符，也不含 `'Chassis'`。

T-34：high `#70657` 不含；mid `#70658`、low `#70659`、wrecked `#70660–#70662` 均含 `'Chassis'`。→ 改算子数值后只有在**高 LOD**才应看到差异；低/中模视角没变化是预期（GCO-T8）。

### 4.6 别连错

- `TGfxDescriptorChassis_Operator` 是 **EXE 基类 `TBaseClass`**；`TGfxDescriptorChassis` 的基类是 `TGfxDescriptorBoneOperatorBase`（`SousMobileName`）。二者是引用关系，不是继承关系。
- `TGfxDescriptorBoneOperator`（以及 `...BoneOperatorBase`）是 EXE 里另一个类，NDF **0 实例、0 引用**；它的字段（`Elastic`/`Operation`/`Axe`/`Debattement_*`/`Center`/`Offset`/`Bruit`/`Attraction`/`Amortissement`）只是同名近亲，不能当成父类或数据来源。
- `TCosmeticChassisPortingDesc` 是模板侧入口（2 字段：`OperatorId` + `ChassisDescriptor`），不是本类；`OperatorId='Chassis'` 字符串和 LOD 屏蔽在那一层。
- 旧 `docs/modules/deep/TGfxDescriptor.md` L231 说本类“只在 RTTI、NDF 375 类里没有”——当前 NDF 有 **4 个实例**，该说法已过时（batch25 的 `TCosmeticChassisPortingDesc` 档案已纠正）。

### 4.7 EXE 静态证据（只读，未运行）

| 项 | 值 |
|---|---|
| 类名字符串 | `TGfxDescriptorChassis_Operator` @ VA `0x19900f4`（file `0x158f4f4`）；`re_xrefs.pkl` 唯一 xref `0x9587d3` |
| getter | `0x958770`：`0x95879c` 调 `0x557e30`（TBaseClass）；`0x9587d1` push `0x24`（对象大小）；`0x9587d3` push 类名；`0x9587d8` push `0x95e0d0`；`0x9587e5` call `0x54f140` 注册，结果写 `[0x202ce0c]` |
| 构造/工厂 | `0x95e0d0` 内 `0x95e0fa` push `0x24`、call `0x556f90` 分配 0x24 B |
| 注册函数 | `0x9603c0–0x96045e`，6 个 Float32 字段，偏移见 §2.1；helper `0x544860`，每条后 call `0x5658a0` |
| vtable | `0x199009c`（batch25 记录）；本轮读出 10 个代码指针，首 `0x956ca0` … 末 `0x563b90` |
| RTTI | `re_rtti.txt` L5661（`0x1E8AB6C`）、L5687 等；traits 名 L5596–5599、L9759–9761 |
| 近亲注册 | `TGfxDescriptorBoneOperator` @ `0x960010`：Elastic / Operation / Axe / Debattement_Min / Center / Max / Offset / Bruit / Attraction / Amortissement |

NDF 属性名表（1,996 个）里 `Debattement_Center`、`Offset` 0 命中；4 个实例也没有它们。→ EXE 注册但 NDF 数据不暴露。

## 5. 典型样本

### 5.1 T-34/85M（#81244 组，独立 pitch/roll 算子）

```
Unit_T34_85M #19914
 └ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28611
    └ Depiction → TTimelyReceiverFactoryCarrier #41578
       └ DepictionTemplate → TDepictionTemplate #53658
          └ Operators[4] → TCosmeticChassisPortingDesc #59083（OperatorId='Chassis'）
             └ ChassisDescriptor → TGfxDescriptorChassis #81244
                ├ Operator_Translate_Vertical → #94114  (−10,+10; Attraction 10; Amortissement 5)
                ├ Operator_Rotate_Pente       → #94185  (−5,+5;  Attraction 10; Amortissement 6)
                └ Operator_Rotate_Roulis      → #94186  (−5,+5;  Attraction 10; Amortissement 8)
```

### 5.2 另外 3 个组的样本（均共用 #94115）

| 单位 | Unit id | Apparence 模块 | carrier | template | Operators[i] | cport → chassis | 算子 |
|---|---:|---:|---:|---:|---|---|---|
| `Unit_M998_Humvee` | 19487 | 26098 | 39315 | 51545 | `[3]` | 58995 → 81179 | #94114 + #94115（pitch & roll） |
| `Unit_BMP1` | 18750 | 21706 | 35207 | 47932 | `[3]` | 59041 → 81215 | 同上 |
| `Unit_Marder_1` | 19521 | 26286 | 39494 | 51701 | `[3]` | 59060 → 81229 | 同上 |

（4 条链都已用 `core/ndf.py` 逐层核对；单位 id、模块 id、模板 id、Operators 下标均为实测。）

## 6. 怎么用 / 怎么改

### 6.1 找到它

```
Unit_* → ApparenceModel → Depiction → DepictionTemplate
       → Operators[] 里 OperatorId='Chassis' 的 TCosmeticChassisPortingDesc
       → ChassisDescriptor → TGfxDescriptorChassis
       → Operator_Translate_Vertical / Operator_Rotate_Pente / Operator_Rotate_Roulis
       → TGfxDescriptorChassis_Operator（对象 id）
```

### 6.2 只改一个单位（以 T-34 为例）

1. `clone` `TCosmeticChassisPortingDesc #59083` → `C`；把 `#53658.Operators[4]` 从 `#59083` 改为 `C`。
2. `clone` `TGfxDescriptorChassis #81244` → `D`；把 `C.ChassisDescriptor` 改为 `D`。
3. `clone` 要改的 operator（例如 `#94185` → `O`）；把 `D.Operator_Rotate_Pente` 改为 `O`。
4. 只改 `O` 的 4 个数值；高 LOD 对照。
5. 未改的字段继续指向原共享对象（`#94114`/`#94186`）即可。

> 三层缺一不可。只 clone operator 而没有 chassis 指向它 = 不生效；只 clone chassis 而 cport 还指原 chassis、或模板还指原 cport = 仍走原共享链；原地改 operator = 波及成百上千单位。

### 6.3 想改什么 → 候选字段（全部待测）

| 目标（推测） | 字段 | 建议第一刀 |
|---|---|---|
| 车体上下起伏幅度 | `#94114.Debattement_Min/Max`（±10） | → ±1 / ±2（GCO-T1） |
| 俯仰/侧倾摆幅 | `#94185/#94186.Debattement_*`（±5） | → ±1（GCO-T2） |
| 回中快慢/回弹阻尼 | `#94185/#94186.Amortissement`（6/8） | 8→0 / 20 / 40（GCO-T5） |
| 回中强度 | `.Attraction`（全 10） | 10→0 / 1 / 100（GCO-T4） |
| 整体软硬 | chassis 的 `Spring* / Damper* / SpringDamperMultiplier`（另一层） | 先 clone chassis；本类不碰 |

### 6.4 不要这么做

- 不要原地编辑 `#94114`（1,260 单位）或 `#94115`（760 单位、两路共用）。
- 不要把本类直接放进 `TDepictionTemplate.Operators`：该列表放的是 operator porting 对象（这里是 `TCosmeticChassisPortingDesc`）。
- 不要写 `Debattement_Center` / `Offset`（NDF 拒收）；不要把 `TGfxDescriptorBoneOperator` 的字段混进来。
- 不要用 `Min > Max` 或非对称区间做“试试看”而不备份（未测）。
- 不要在低/中 LOD 下判断数值“没效果”——先切 high LOD。

## 7. 坑（摘要，完整 16 条见 JSON `pitfalls`）

1. **共享**：`#94114` 4 入边 / 1,260 单位；`#94115` 6 入边 / 760 单位（pitch+roll）；`#94185/#94186` 各 1 入边 / 500 单位。
2. **clone 不足**：必须 cport → chassis → operator 三层都接好；改共享算子前尤其注意。
3. **匿名 + top=False**：4 个实例没有 debug 名，只能按 id 找。
4. **EXE-only**：`Debattement_Center@0x10`、`Offset@0x18` 只存在 EXE 注册表，NDF 1,996 个属性名 0 命中。
5. **单位未知**：±5 / ±10 的含义（度？厘米？归一化？）没有实测。
6. **对称原版**：四例全是 Min<0<Max；非对称/反转未测。
7. **全 10 的 Attraction**：没有第二个取值；看不到变化不等于字段无效。
8. **high LOD only**：1,259 个模板的 mid/low/wrecked 都屏蔽 `'Chassis'`。
9. **不是逐轮悬挂**：T-34 的逐轮绑定由骨架父子关系决定（`docs/T34_SUSPENSION_ANALYSIS.md`）。
10. **旧资料过时**：RTTI-only 说法错误；旧 `units_using=1621` 与当前 1,260 不符。
11. **自动直译不可当定义**：`schema_reference` 的 meaning 是 auto-partial；旧 zh_labels 只把 Debattement 译作“最小/最大”。

## 8. 实验规格（全部 `not_run`；由 lead 统一测试通道执行；本子 Agent 未启动游戏）

| id | 实验 | 判读 |
|---|---|---|
| **GCO-T1** | clone T-34 链（#59083→#81244）+ clone #94114；只把 Min/Max 从 ±10 改 ±1；高 LOD 过坎 | 摆幅变小 → Debattement 是限幅；无变化 → 可能不是 clamp |
| **GCO-T2** | clone #81244 + #94185/#94186；A 只改 pitch 的 Min/Max→±1，B 只改 roll 的 | 只对应轴变化 → 独立接线 |
| **GCO-T3** | BMP1：clone #81215 + clone #94115 两份（O1=pitch、O2=roll）；只改 O1.Min/Max→±1 | 只俯仰变 → 证明 #94115 双角色可拆 |
| **GCO-T4** | Attraction 10→0 / 1 / 100（#94185 clone，各独立） | 回中速度/稳态偏置是否变 |
| **GCO-T5** | Amortissement：roll 8→0/20/40；pitch 6→0/20 对照 | 振荡次数/回稳时间是否单调变化 |
| **GCO-T6** | 边界：[−1,+2]、[0,+5]、[+5,−5]（备份） | 静止姿态偏置 / 单侧钳制 / 异常 |
| **GCO-T7** | EXE-only `Center`/`Offset`（NDF 不可达；仅列作将来补丁实验） | 默认值与语义未知 |
| **GCO-T8** | 高 LOD vs 中/低 LOD；另 clone mid/low 描述符删 `'Chassis'` | 验证 LOD 门控 |

## 9. 不确定项（完整 14 条见 JSON `open_questions`）

1. **公式**：`Attraction` / `Amortissement` 是否就是单自由度弹簧-阻尼项？时间基/单位？与 chassis 的 `Spring*` / `Damper*` / `SpringDamperMultiplier` 谁主导、是否叠加？
2. **量纲**：旋转 ±5 是度吗？垂直 ±10 是 cm / 引擎单位 / 归一化？两路是否同量纲？
3. **Attraction=10 全库唯一**：可调范围？归零是否发散？
4. **EXE-only 字段**：`Debattement_Center` / `Offset` 默认是否 0？用途（中点、偏置）？为何 NDF 不暴露？
5. **为何 #81244 拆成 #94185(6)/#94186(8)**：重型载具专门调过阻尼，还是历史遗留？
6. **边界行为**：对称性是否被引擎假定？非对称 / 不含 0 / Min>Max 会 clamp 还是异常（NaN、抖动）？
7. **非法值**：Attraction / Amortissement 为 0、负数、极大值是否有校验？
8. **必填性**：3 个 operator 字段能否缺失/置空？只 clone 不接线会怎样？
9. **LOD**：低/中模屏蔽是纯性能，还是低模骨架没有可动 Chassis 骨？删掉屏蔽后是否生效？
10. **是否纯视觉**：会不会影响 GameplayBBox（`GameplayBBoxBoneName='Chassis'`）、命中或底盘物理？
11. **共享状态**：同一 operator 被多个 chassis 引用时是否无状态、按 chassis 独立求值？能否运行时热替换引用？
12. **与 `TGfxDescriptorBoneOperator` 的关系**：其 `Elastic`/`Operation`/`Axe`/`Bruit`/`Center`/`Offset` 能否反推本类公式？
13. **旧 `units_using=1621`** 的统计口径/版本；旧文档要整体废弃吗？
14. **中文术语**：旧 zh_labels 未翻译 Attraction/Amortissement；官方 UI 的准确译名未知。

## 10. 来源与复核

**数据/工具**
- `data/ndf/everything.ndfbin` —— `core/ndf.py` 全量只读重算（126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串）；统计脚本在 `%TEMP%`，未入库。
- `data/reports/schema_reference.json#TGfxDescriptorChassis_Operator`（objects=4；4 个 Float32 均 used=4 / total=4 / fill=1.0；samples 与实测一致）。
- `data/orig/WarGame3.exe.orig` —— PE32 i386，只读 `pefile` + `capstone` 静态反汇编（getter `0x958770`、注册 `0x9603c0`、vtable `0x199009c`）；**未运行**。
- `archive/shelved/reverse_engineering/re_rtti.txt` L5596–5599、L5661、L5687、L9759–9761；`re_xrefs.pkl`（类名 → `0x9587d3`；注册字段名 → `0x9603cb` 等）。
- `archive/shelved/projects/editor/zh_labels.json`（类名“图形底盘操作符”；Debattement_Min='最小'、Max='最大'）。
- `archive/shelved/bigmek_data/schema/editor_property_map.json`、`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md` L228（旧 `units_using=1621`，已作废）。

**仓库文档**
- `docs/modules/DEEP_PLAN.md` §2（档案结构）。
- `docs/UNIT_SCHEMA.md` L443（4 实例 / 4 属性）。
- `docs/modules/00-overview.md` L14、L35、L55；`docs/modules/03-visual.md` L25–34、L59、L121（T-34 外观链、Operators、DisabledOperators）。两文 grep `Chassis_Operator` 均无命中——旧浅层文档没有单列本类。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7 L360–381（T-34 ApparenceModel→…→Operators[8]、`GameplayBBoxBoneName='Chassis'`）。
- `docs/NDF_DATA_GRAMMAR.md` §1/§4（严格 schema、值类型、ObjectReference）。
- `docs/modules/deep/TGfxDescriptorChassis.json` / `.md`（batch25；§4 引用图、§6 EXE 证据、§7 怎么改）。
- `docs/modules/deep/TCosmeticChassisPortingDesc.json` / `.md`（batch25；§3.3 算子表、§4.3 T-34 链）。
- `docs/T34_SUSPENSION_ANALYSIS.md` L17–29、L33–77（逐轮悬挂由骨架决定）。

**社区/研究资料（查过，无本类专文）**
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（全文 1,399 B：只讲材质/贴图/LOD/动画；搜 `Chassis`/`Spring`/`Suspension`/`Debattement`/`Attraction`/`Amortissement` 无命中）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L219、L270、L273（悬挂=`TGfxDescriptorChassis` 纯表现 + `TCosmeticChassisPortingDesc`；Chassis 骨名硬约束）。
- `.../*.unit.wsd`（8 个 WSD 只有外部名 `GfxDescriptorChassis_HeavyTank`，不是 NDF 对象名）。
- `web_search` 2026-12-22：`"TGfxDescriptorChassis_Operator"`、`"GfxDescriptorChassis" WarGame Red Dragon`、`"Debattement_Min" "Attraction" "Amortissement"`、`WarGame Red Dragon chassis suspension modding` —— 无相关结果。
