# TLabelTransformVerticalQuantizedOrientation · 标签变换·垂直量化朝向（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/计数/全部字段值/入边闭包/EXE 静态为只读复算+反汇编；**视觉、单位、两个疑似死字段未实测**）
> 作者 `deep-verticalquantized` ｜ 更新 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）
> EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；Build 131544；imagebase `0x400000`）只读 pefile+capstone。
> Timeline：`tree=tree-e9f89db125b1e7f9` ・ lead 任务号 `deep-375`
> 机器可读版：[`data/modules/deep/TLabelTransformVerticalQuantizedOrientation.json`](../../../data/modules/deep/TLabelTransformVerticalQuantizedOrientation.json)
> **Camera 已按 [DEEP_ERRATA E-001](../DEEP_ERRATA.md) 重新解析为 IMPR import：raw slot 3 = `$/M3D/Scene/CameraPrincipale`，不是旧工具显示的 `TRAN[3] DefaultWorld`。**
> **未启动游戏、未改 NDF。** `tests` 只是实验规格（全部 `not_run`）。

---

## 0. 一句话

**TLabelTransformVerticalQuantizedOrientation 是 3D 浮动标签变换管线里做「竖直 4 象限量化朝向」的叶子节点**：它读 Camera 的视线水平分量，对 4 个相差 90° 的偏航候选打分、做时间低通并选最优象限，再用动画插值出的角度生成绕 Z 轴的旋转矩阵，乘到标签 4×4 矩阵的前三行（平移行不变）。全库（everything）**唯一实例 `#18612`**，只挂在 RuseChrono 的 **CommandPoint** 标签链 `#18595 → #18604 → Transformations[0]`；3 个增援 label 走 `#18609 = [#18613]`，**不含本类**。

| 问题 | 结论 |
|---|---|
| 它是什么 | `TLabelTransformationComposition.Transformations` 里的一个 **TLabelTransformation 子类节点**（不是标签描述符、不是单位模块） |
| 实例 / 属性 | **1 个**（everything `#18612`；全 12,093 个 ndfbin 也只有这 1 个）；**5 个声明属性**（prop 416–420），5/5 全填 |
| 值 | `Camera`=IMPR slot 3；`IsLabelHorizontal=True`；`DynamicOrientationTimeConstante=4.0`；`DynamicOrientationHysteresisFactor=1.4`；`DynamicOrientationAnimDuration=0.5` |
| 谁引用它 | **恰 1 条入边**：`#18604.Transformations[0]`（列表长 2 = `[#18612,#18613]`） |
| 它引用谁 | ObjectReference **0** 条；IMPR import **1** 条（Camera）；前向闭包只有自身 |
| 上游链 | `#18571 TGamePhaseManagerDescriptor` / `#115030 TWorldInterface` → 3 个 ZoneManager → 3 个 CommandPoint wrapper（#18582/#18591/#115041）→ `#18595 TRuseChronoLabelDescriptor` → `#18604` → `#18612` |
| 共享 | `#18612` 自身不共享（入度 1）；但 `#18595` 被 3 个管理器共用，所以改它会同时影响 3 个 CommandPoint 标签槽 |
| 作用（反汇编） | 每帧：4 候选分数 `raw=(-dy,+dx,+dy,-dx)` → 低通 `w=min(0.5,dt/TimeConstante)` → argmax 象限 → 动画插值 → `Rz(θ)·state`（只动 row0..2） |
| 最大坑 | ① 不是单位模块；② **只有 CommandPoint，不是增援**；③ 严格 5 字段；④ Camera 是 import 不是 TRAN；⑤ `IsLabelHorizontal`/`HysteresisFactor` 没找到读取点；⑥ 全部视觉未实测 |

---

## 1. 它做什么 / 不是什么

### 1.1 在标签管线里的位置

`TLabelTransformationComposition`（class 70，5 个实例）只有一个 `Transformations` 有序列表。容器 `apply`（`0xe67080`）按数组顺序对**同一个 4×4 矩阵状态**逐项 `call [element_vtable+0x28]`，因此**列表顺序就是执行顺序**。

```text
TGamePhaseManagerDescriptor #18571 (top, 0 入边)
├─ GamePhaseDescriptorList → #18572 TWargameGamePhaseDescriptor (CommandPhase)
│    └─ ZoneManagerDescriptor → #18574 TCommandementZoneManagerDescriptor
│         └─ CommandPointFeedbackDescriptor → #18582 TGfxDescriptorRuseChrono
│              └─ RuseChronoLabelDescriptor → #18595 TRuseChronoLabelDescriptor (top)
└─ ... → #18573 TDeploiementGamePhaseDescriptor
     └─ ZoneManagerDescriptor → #18575 TDeploiementZoneManagerDescriptor
          └─ CommandPointFeedbackDescriptor → #18591 TGfxDescriptorRuseChrono → #18595

TWorldInterface #115030 (top, 0 入边)
└─ ScriptZoneManagerDescriptor → #115036 TScriptZoneManagerDescriptor
     └─ CommandPointFeedbackDescriptor → #115041 TGfxDescriptorRuseChrono → #18595

#18595.LabelReferentiel → #18604 TLabelTransformationComposition  "RuseChronoLabelReferentiel"
   Transformations（List，长度 2）
     [0] #18612 TLabelTransformVerticalQuantizedOrientation   ← 本类（唯一实例）
     [1] #18613 TLabelTransformPostTranslateForArea           _ShortDatabaseName=LabelTranslateForArea
```

**同一批 `TRuseChronoLabelDescriptor` 里只有 CommandPoint 用本类。** 3 个增援 label 的链是：

```text
#18601 / #18602 / #18603 TRuseChronoLabelDescriptor (Reinforcement Land/Sea/Air)
  └─ LabelReferentiel → #18609 TLabelTransformationComposition "ReinforcementTextReferentiel"
       Transformations = [#18613]                     ← 只有 1 项，没有 #18612
```

也就是说：**「RuseChrono 用 VerticalQuantizedOrientation」只能理解为 RuseChrono 的 CommandPoint 标签 #18595**；增援文本不经过本类。`#18613` 被 #18604 与 #18609 共用（入度 2），#18612 只被 #18604 用。

### 1.2 `apply 0xe66f10`：先 update，再左乘 Rz

`apply`（`0xe66f10–0xe67075`，`ret 4`）很短，分两步：

```text
update(this)                              # 0xe67390，每帧至多一次（见 1.3）
θ = this[0x28] * 90°                       # this+0x28 的单位是 90°（∝ 象限索引 0..3）
R = Rz(θ)                                  # 0x540ec0(out, axis=(0,0,1), θ rad)
state = R · state                          # 对 4 行都做行线性组合
```

- `[this+0x28]` 先乘 `[0x1969220]` 的 lane0 = **90.0**，再乘 `[0x1964f04]` 的 lane0 = **0.017453**（π/180），所以是 `θ = 值 × 90°` 的弧度。
- 矩阵由 `0x540ec0` → 调用 `0x531f80`（sincos 近似）→ `0x540f10` 用 axis-angle 公式生成。`0x540f10` 的末行写 `[0x194b300]=(0,0,0,1)`，所以是纯旋转的齐次矩阵。
- 乘法的逐行读法：新 `row_i = Σ_j R[i][j] · 旧 row_j`（`i=0..3`）。因为 `R` 的 row3 = `(0,0,0,1)`，**旧 state 的 row3（平移行 `state+0x30`）原样保留**；不改缩放/文字/可见性。
- 物理意义：把当前标签方向基（row0–2）按**竖直轴（0,0,1）**旋转一个象限角度；4 个稳定象限相差 90°。它**不是完整 billboard**（FaceCam 会用相机矩阵重建整个方向基、含俯仰）；本类只做绕竖轴的量化偏航。
- 坐标/符号未实测：`Rz` 的 (0,0,1) 与 `state` 的基约定要结合标签实例构造时的矩阵初值理解（见 §9）。

### 1.3 `update 0xe67390` 的完整公式（本轮新逆出）

先看数据流（`this+0x44..0x50`、`+0x1c/+0x20/+0x24/+0x28/+0x38/+0x60` 都是**运行时字段**，不是 NDF 字段）：

```text
if this[0x60] == global[0x1fddd68]: return          # 帧戳缓存，每帧最多一次
this[0x60] = global[0x1fddd68]
cam = this[0x10]                                    # Camera 指针（IMPR slot 3）
d = ( cam[0x194], cam[0x198], cam[0x19c] )          # 相机视线向量（world）
raw[0..3] = ( -d.y, +d.x, +d.y, -d.x )              # 4 个 90° 候选的匹配分

dt = double[0x1fddd98] - double[0x1fddda0]          # 全局时间差
w  = min(0.5, dt / this[0x54])                      # 0x54 = DynamicOrientationTimeConstante
for i in 0..3:  score[i] += w * (raw[i] - score[i]) # score = this[0x44..0x50]（低通）
p = 0x7ca390(this+0x2c)                             # 动画进度（st0 → [esp+0xc]）

if this[0x38] != 0:                                 # 静止（ctor 写 1）：选象限
    this[0x28] = this[0x24]; this[0x20] = this[0x24]
    best = argmax(score)                            # 从旧索引/0 开始；只有正分才可赢
    if best != this[0x1c]:
        this[0x1c] = best                           # 当前象限索引
        this[0x20] = old this[0x24]                 # 起始角
        this[0x24] = float(best)                    # 目标角
        this[0x44 + 4*best] = raw[best]             # 新赢家的平滑槽回填 raw
        0x7cca90(this+0x2c)                         # 重启动画（word[+0xc]=0）
else:                                               # 过渡中：插值
    a = this[0x20]; b = this[0x24]
    if a==3 and b==0: b += 4                        # 0↔3 跨 360° 回绕
    if a==0 and b==3: b -= 4
    if b == ((int(a)+2) & 3):                       # 180° 对角切换
        # 比较 a 的两个相邻象限分数，选分数大的一侧旋转（±4）
        ...
    this[0x28] = a + (b - a) * p                    # 当前动画角
```

- **候选分数**（重要，可按寄存器严格复核）：`raw[0]=-dy`、`raw[1]=+dx`、`raw[2]=+dy`、`raw[3]=-dx`。实现上是从相机 `+0x194..+0x19c` 取 `(dx,dy,dz)`，拆出 `(dx,dy,0,0)` 后与 `(0,-1,0,0)/(1,0,0,0)/(0,1,0,0)/(-1,0,0,0)` 做点积（SSE shuffle+addps），dz 完全不参与打分。
- **低通**：`w = min(0.5, dt / TimeConstante)`；`score ← score + w·(raw−score)`（4 个槽 `this+0x44..0x50`）。初始 ctor 清 0。`w` 的 0.5 上限来自 `[0x194a07c]`。
- **选择**：分数最大者的索引就是象限；如果所有分数 ≤0，则保持旧索引（选择逻辑从旧 `this+0x1c` 起步）。
- **过渡**：`this+0x38` 是 `+0x2c` animator 子对象的 `word[+0xc]`（ctor `0x7c5640` 置 1；`0x7cca90` 清 0）。**1=静止/已到位（选象限），0=过渡中（插值）**——这是按这两处写入推断的。
- `0x7ca390` 的返回值是 animator 的当前进度；`0x7ca390/0x7ca420` 一族是通用缓动/计时器（type=2，见 §5）。**没有逐指令确认 p 是否严格 0..1 或曲线形状**。
- `this+0x1c`（当前象限）、`+0x20`（起始角）、`+0x24`（目标角）、`+0x28`（当前角，单位 90°）这些用途都是按读写位置推断的；NDF 没有这些字段。
- 关键常量：`0x1969220=[90.0,100000.0,−180.0,0.0]`；`0x1964f04=[0.017453,0.3,0.86,−2.0]`；`0x194a07c=0.5`；`0x19407b8=1.0`；`0x194b4d8=3.0`；`0x194b7d8=4.0`；`0x194b300=(0,0,0,1.0)`。

### 1.4 不是什么（邻居对照）

| 类 / 对象 | 关系 |
|---|---|
| **单位模块 / TUnite* / Modules** | 完全无关。T-34 #19914 前向闭包 295 对象 ∩ 本类 = **0**；全库入边只有这条标签链。 |
| **TLabelTransformFaceCam #113591** | 城市/山链 index 0。读相机 `+0x140..+0x16f` 的完整朝向块，转置/取负后**覆盖** state row0..2（含俯仰的 billboard）。本类只绕竖轴量化旋转，不重建完整基。 |
| **TLabelTransformVerticalFollowView #113490** | DebugIA 链 index 0。从相机矩阵 c1/c2 造竖直基，再乘 `ZOrientation`（度）的 yaw；**另有 46 张地图的 mapconstante 实例**（共 47）。本类没有地图副本。 |
| **TLabelTransformPixelConstant #113592 / FakePerspective #113491** | 只做标量缩放，不改方向；本类不读 Scene2D/FOV，无缩放。 |
| **TModernWarfareLabelTransformation #113478/#113484/#113498/#113607** | 单体类，把 billboard 朝向 + 缩放 + Pre/Post 平移内联在 apply；与本类无引用，不是同一路线。 |
| **TLabelTransformPostTranslateForArea #18613** | 本类同一列表 index 1 的兄弟（RuseChrono #18604 与 Reinforcement #18609 共用）。NDF 只声明 `_ShortDatabaseName`；native 派生自 PostTranslate、vtable apply 0xe66950，但无 Translation 字段且 ctor 清零 → 静态推断**零位移**。 |
| **TLabelTransformationComposition #18604** | 本类的**父容器**；参数全在子对象。容器 apply 0xe67080 的循环证明「列表顺序=执行顺序」。 |
| **TFeedbackLabelDescriptor 5 条** | 全走 `TModernWarfareLabelTransformation #113607`，不经过本类。 |
| **TCityLabelDescriptor / TMountainLabelDescriptor / TDebugLabelDescriptor** | 分别走 City #113590 / Mountain #113602 / Debug #113489；都不含本类。 |

### 1.5 本轮关键更正（详见 §11）

1. **Camera 的旧 `TRAN[3] DefaultWorld` 说法作废**（E-001）：原材料是 `09 00 00 00 AA AA AA AA 03 00 00 00` → IMPR slot 3 = `$/M3D/Scene/CameraPrincipale`（scene.ndfbin #1 `TCameraWithMover`）。
2. **只有 CommandPoint label**：增援 #18601/#18602/#18603 → #18609 = `[#18613]`，没有 #18612。
3. TLabelTransformationComposition 深档 `T-LTC-06` 的 A 组（`IsLabelHorizontal True→False`）是旧猜测；本轮的 apply/更新器/动画器/vtable[7] 都不读该字段，预期无效果。建议改测 TimeConstante/AnimDuration 或「删除 #18612」。

---

## 2. 数据一览

| 项 | 值 |
|---|---|
| 类名 / class 索引 | `TLabelTransformVerticalQuantizedOrientation` / **74**（0-based；1-based 75）；相邻 class 75 = `TLabelTransformPostTranslateForArea` |
| 声明属性 / prop_id | **5 个**：416 `Camera`、417 `IsLabelHorizontal`、418 `DynamicOrientationTimeConstante`、419 `DynamicOrientationHysteresisFactor`、420 `DynamicOrientationAnimDuration` |
| 实例（everything） | **1 个**：`#18612`（对象 offset 0x133bab / 1260459），`top=False`，5 字段 |
| 全量 ndfbin 扫描 | **1 个**（12,093 个 .ndfbin，`core.game_data.GameData` 有效 VFS 视图；0 解析失败）：只有 `pc\ndf\patchable\gfx\everything.ndfbin`；**没有 mapconstante 副本** |
| 属性填充 | **5 / 5 = 100%**；无 `_ShortDatabaseName`、无 `ClassNameForDebug` |
| 值 | Camera raw=3（IMPR）；IsLabelHorizontal=`True`(1)；TimeConstante=`4.0` (0x40800000)；Hysteresis=`1.399999976158142` (0x3fb33333)；AnimDuration=`0.5` (0x3f000000) |
| ObjectReference 出边 | **0**；前向闭包 `{18612}`（大小 1） |
| IMPR 出边 | **1**：Camera slot 3 → `$/M3D/Scene/CameraPrincipale` |
| 入边 | **1 条**：`#18604.Transformations[0]`（全库 126,019 对象 / 385,812 条递归引用扫描） |
| 列表位置 | #18604 的 index 0（长度 2；index 1 = #18613） |
| 祖先闭包 | **12 对象 / 10 类**；根 `#18571`、`#115030`（top=True、0 入边） |
| 在 T-34 里 | **不在**：T-34 前向闭包 295 对象 ∩ 本类 = 0 |
| schema_reference | `objects=1`；5 props `used=1/total=1/fill=1.0`；旧 sample `Camera='TRAN DefaultWorld'`（已按 E-001 作废）；`DynamicOrientationAnimDuration` 的 meaning 标 auto-partial（anim 未确认） |

---

## 3. 五个声明属性（含义 / 典型值 / 改法）

> 所有「偏移」都是 **native 对象字段**偏移（EXE 字段注册 0xe65aa0），不是 NDF 文件偏移。**strict schema**：NDF 只声明下面 5 个，不要加 `ZOrientation` 或其它类字段。

| # | 属性 | 类型 | prop | 值 | 一句话 |
|---:|---|---|---:|---|---|
| 1 | `Camera` | TransTableReference（实为 IMPR import） | 416 | raw 3 | 相机 import → `$/M3D/Scene/CameraPrincipale`；更新器读其 `+0x194..0x19c` 的方向向量 |
| 2 | `IsLabelHorizontal` | Bool | 417 | `True` | 字面「标签是否水平」；**静态没找到读取点** |
| 3 | `DynamicOrientationTimeConstante` | Float32 | 418 | `4.0` | 4 个候选分数的低通时间常量；`w=min(0.5,dt/本值)` |
| 4 | `DynamicOrientationHysteresisFactor` | Float32 | 419 | `≈1.4` | 字面「滞回系数」；**静态没找到读取点** |
| 5 | `DynamicOrientationAnimDuration` | Float32 | 420 | `0.5` | 象限切换偏航过渡的动画时长（Vtable[7] setter 写 animator） |

### 3.1 `Camera`（TransTableReference = 0x09+0xAAAAAAAA + import slot 3；EXE +0x10）

- **含义**：IMPR import，不是 TRAN token。everything 的 IMPR slot 3 = `$/M3D/Scene/CameraPrincipale` → `pc\ndf\nonpatchable\system3d\scene.ndfbin` 的 `#1 TCameraWithMover`（`InitialDataRecord → #2 TCameraDataRecordRTTI`：Position=(-1.01,-1.01,200000)、Direction=(0.70710677,0.70710677,0)、Up=(0,0,1)、Fov=0.785398、FrontClipping=1000、BackClipping=5000000、Aspect=1.0）。
- **运行时用法**：`0xe67390` 的 `mov eax,[esi+0x10]` 后只读 `+0x194/+0x198/+0x19c` 三个 float（相机视线向量）；与 FakePerspective/PixelConstant 算 depth 的 Camera Direction 同组。**不读**相机位置、FOV、+0x140 朝向矩阵。
- **典型**：raw slot 3（唯一）。everything 24 个类 114 个 Camera 字段全是 slot 3；旧 `n.trans[3]='DefaultWorld'` 只是巧合。
- **改法/坑**：只能写 raw u32 slot（3）；不是 `@id`、不是 `tran:3` 显示值；不要走 $tran 写回（E-001 §4）。全库没有第二个可用相机 import，换 token 未测且有崩溃/不可见风险。调朝向请改三个 float。

### 3.2 `IsLabelHorizontal`（Bool；EXE +0x18）

- **含义**：字面直译「标签是否水平」，唯一值 True。EXE 字段注册（helper 0x545460），ctor `0xe642a0` 写 byte 0。
- **读取点**：**没有找到**。apply `0xe66f10`、更新器 `0xe67390`（所有 ESI 偏移访问已列）、动画器 `0x7c5640/0x7c6e50/0x7ca390/0x7cca90`、vtable[7] `0xe62d50` 都不读 `[this+0x18]`。同一注册模板还给 VerticalFollowView（其 NDF 不声明、取不到）与 native-only VerticalFollowCam。
- **典型**：True。
- **改法/坑**：Bool，可写 True/False。基于静态结果，改它可能完全无视觉变化（T-VQO-04）；不要把它当「是否水平朝向」的确定开关。

### 3.3 `DynamicOrientationTimeConstante`（Float32；EXE +0x54）

- **含义**：对 4 个候选分数做低通的时间常量。`0xe67390` 计算 `dt = double[0x1fddd98] − double[0x1fddda0]`，`w = min(0.5, dt / this[0x54])`，`score[i] += w·(raw[i]−score[i])`（4 槽 `this+0x44..0x50`）。`w` 的 0.5 上限为常量 `[0x194a07c]`。
- **典型**：4.0。若 dt 为秒，60 fps 时 w≈0.0042，跟镜头很慢（秒级时间常数）。
- **改法**：0.25/0.5 → 切换更快；100 → 更迟钝。单位推定为秒但未证。**与 AnimDuration 分工**：TimeConstante 管「选哪个象限」的分数平滑；AnimDuration 管「选好后角度怎么转过去」。

### 3.4 `DynamicOrientationHysteresisFactor`（Float32；EXE +0x58）

- **含义**：字面「动态朝向滞回系数」，值 1.4（0x3FB33333）。EXE 字段注册到 +0x58，ctor 清 0。
- **读取点**：**没有找到**（同上 1.2 的全部函数）。按名字猜是「新候选要超过当前分数 ×1.4 才切换」，但**没有代码证据**，不能当数据事实。
- **典型**：1.4。
- **改法**：Float32；按现状改它可能无效果（T-VQO-04 B/C 组）；不要写 140/百分比。若实测有变化，说明有未定位的读取路径。

### 3.5 `DynamicOrientationAnimDuration`（Float32；EXE +0x5c）

- **含义**：象限切换时偏航角过渡的动画时长。vtable[7] 的 setter `0xe62d50` 读 `[this+0x5c]`，调 `0x7c6e50` 写入 `+0x2c` animator 的 duration（clamp ≥0.001，斜率取倒数）；更新器路径 B 用 `0x7ca390` 的进度 `p` 在起止角间插值。
- **重要细节**：ctor 先用 **duration=1.0**（type=2, delay=0）构造 animator（`0x7c5640`），NDF 的 0.5 是之后 setter 改的；**vtable[7] 何时被调用未定位**（若未被调用，实际为 1.0）。
- **典型**：0.5。
- **改法**：0.5→3.0 过渡更慢；→0.001 几乎瞬切。看过渡过程而非稳态角度。

---

## 4. 唯一实例 `#18612`、链路与共享

### 4.1 祖先闭包（反向 BFS 含自身：12 对象 / 10 类）

```text
#18571 TGamePhaseManagerDescriptor (top, 0 入边)
 ├─ GamePhaseDescriptorList[0] → #18572 TWargameGamePhaseDescriptor
 │     └─ ZoneManagerDescriptor → #18574 TCommandementZoneManagerDescriptor
 │           └─ CommandPointFeedbackDescriptor → #18582 TGfxDescriptorRuseChrono
 │                 └─ RuseChronoLabelDescriptor → #18595 TRuseChronoLabelDescriptor (top)
 └─ GamePhaseDescriptorList[1] → #18573 TDeploiementGamePhaseDescriptor
       └─ ZoneManagerDescriptor → #18575 TDeploiementZoneManagerDescriptor
             └─ CommandPointFeedbackDescriptor → #18591 TGfxDescriptorRuseChrono → #18595
#115030 TWorldInterface (top, 0 入边)
 └─ ScriptZoneManagerDescriptor → #115036 TScriptZoneManagerDescriptor
       └─ CommandPointFeedbackDescriptor → #115041 TGfxDescriptorRuseChrono → #18595
#18595.LabelReferentiel → #18604 TLabelTransformationComposition (top)
 └─ Transformations[0] → #18612  ← 本类（唯一入边）
```

- 入边（全库扫描）：**恰 1 条**，来自 `#18604.Transformations[0]`。
- `#18604` 的入边：**1 条**（`#18595.LabelReferentiel`）。
- `#18595` 的入边：**3 条**（`#18582`、`#18591`、`#115041` 的 `RuseChronoLabelDescriptor`）。
- 祖先共 12 对象 / 10 类；根为 `#18571` 与 `#115030`（都 top=True、0 入边）。

### 4.2 为什么只影响 CommandPoint（3 个阶段共享）

`TGfxDescriptorRuseChrono` 是单字段 wrapper，只有 `RuseChronoLabelDescriptor` 一个引用。12 个 wrapper 中：
- `#18582`、`#18591`、`#115041` → **#18595**（CommandPoint）；
- 其余 9 个 → #18601/#18602/#18603（3 个增援 label）→ #18609（`[#18613]`）。

三个 ZoneManager 的 `CommandPointFeedbackDescriptor` 分别指 #18582/#18591/#115041，所以改 `#18595`（或其下游 `#18604/#18612`）→ **3 个阶段的 CommandPoint 标签一起变**。要一次只改一个阶段，按 `how_to_use` 的 clone 链把 `CommandPointFeedbackDescriptor` 改指 clone 的 wrapper。

### 4.3 在 T-34 里 / 地图里

- `Unit_T34_85M #19914` 的前向闭包 **295** 对象 ∩ `#18612` = 0；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含 TLabel*。
- **不是 `mapconstante` 局部对象**：全 12,093 个 ndfbin 里只有 everything 的 1 个实例。这与 VerticalFollowView（1 everything + 46 地图）不同。

---

## 5. EXE 静态证据（只读 pefile+capstone）

| 项 | 值 |
|---|---|
| 类注册 | `0xe61ca0–0xe61d43`：父 `[0x2053e6c]`（TLabelTransformation，`0xe61e00` 注册）；size **0xac**；ctor **0xe642a0**；name `0x19dde88`；类描述符 `[0x2053e84]` |
| RTTI | `archive/shelved/reverse_engineering/re_rtti.txt` L10245 `.?AVTLabelTransformVerticalQuantizedOrientation@Eugen@@` |
| ctor | `0xe642a0`：基类 `0x54ec90`；vtable **0x19ddae8**；清 +0xc、+0x10(Camera)、+0x14(EXE-only ZOrientation)、byte+0x18(IsLabelHorizontal)；在 +0x2c 以 `0x7c5640(dur=1.0,type=2,delay=0)` 构造 animator；清 +0x1c..0x28、+0x44..0x60 |
| 字段注册 | `0xe65aa0`（class desc `[0x2053e84]`）：Camera@0x10、**ZOrientation@0x14（EXE-only，NDF 不声明）**、IsLabelHorizontal@0x18、TimeConstante@0x54、Hysteresis@0x58、AnimDuration@0x5c |
| vtable | `0x19ddae8`（14 项）：[0]=0xe60490 dtor、[2]=0xe679b0 getClass、**[7]=0xe62d50**（读 +0x5c→0x7c6e50）、**[10]=0xe66f10 apply**、[12]=0xe5fd60；其余通用 thunk |
| apply | `0xe66f10–0xe67075`：`call 0xe67390`；θ=`[esi+0x28]`×90×π/180；axis=(0,0,1)；`0x540ec0`→`0x531f80`+`0x540f10`；R 左乘 state 四行写回 |
| 更新器 | `0xe67390–0xe6768e`：帧戳 `[esi+0x60]` vs `[0x1fddd68]`；Camera `[esi+0x10]`；`+0x194/+0x198/+0x19c`；raw=(-dy,+dx,+dy,-dx)；`w=min(0.5,dt/[esi+0x54])`；score `[esi+0x44..0x50]`；按 byte `[esi+0x38]` 分支；argmax/过渡按 §1.3 |
| 动画器 | ctor `0x7c5640`（+4=duration，+8=1/duration，word+0xc=1，+0x10=type=2，+0x14=delay=0）；`0x7c6e50` 改 duration（clamp≥0.001）；`0x7ca390` 返回进度；`0x7cca90` 清 word[+0xc]=0 并重置 |
| 关键常量 | 0x1969220 lane0=90.0；0x1964f04 lane0=0.017453；0x194a07c=0.5；0x19407b8=1.0；0x194b4d8=3.0；0x194b7d8=4.0；0x194b300=(0,0,0,1) |

**`IsLabelHorizontal` / `HysteresisFactor` 的读取验证**：对 `0xe66f10` 与 `0xe67390` 全指令范围内的 ESI 偏移访问做过枚举，只有 `+0x10`(Camera)、`+0x54`、`+0x44..0x50`、`+0x1c..0x28`、`+0x38`、`+0x60` 等；没有 `+0x18` 或 `+0x58`。对 vtable[7] `0xe62d50` 也只读到 `+0x5c`。全 `.text` 的 `[reg+0x58]` 访问很多，但无法把任何一处自动归属到本类；因此结论是「**apply 路径未见读取**」，不是「整个二进制绝对没有」。

---

## 6. 怎么用、怎么改

1. **入口不在 `/unit`**：T-34 前向闭包与它交集 0。按 id 进入：`#18571/#115030 → ... → #18595 → #18604 → #18612`（§1.1/§4.1 图）。
2. **先 clone 再改**（隔离 3 个管理器）：`#18604→g_cp`（保留 Transformations）、`#18612→g_orient` 并写 `g_cp.Transformations[0]=g_orient`、`#18595→g_label` 并写 `g_label.LabelReferentiel=g_cp`、目标 wrapper `#18582→g_w` 并写 `g_w.RuseChronoLabelDescriptor=g_label`，最后 `#18574.CommandPointFeedbackDescriptor=g_w`；`#18575/#115036` 仍用原 wrapper 作对照。
3. **先试 float，一次一个**：
   - `DynamicOrientationAnimDuration` 0.5→2.0（过渡更慢）/ 0.001（瞬切）；
   - `DynamicOrientationTimeConstante` 4.0→0.2（选象限更快）/ 100（更迟钝）；
   - `DynamicOrientationHysteresisFactor` 1.4→0.2/8.0、`IsLabelHorizontal` True→False：**静态预测无变化**（没找到读取点）。
4. **Camera 只能写 raw import slot 3**（→ CameraPrincipale），不能写 @id 或 tran:3。
5. **列表顺序**：`[#18612 (index 0), #18613 (index 1)]` 不要重排。要停用量化朝向可从 `g_cp.Transformations` 删除 `#18612`（保留 `#18613`；静态看 #18613 零位移）；不保证删掉后不报错（未测）。
6. **验证**：进指挥/部署阶段，让镜头 yaw 转过 90° 的整数倍，观察 CommandPoint 标签是否在 4 个稳定朝向间切换；确认增援文本 #18601–#18603 不变。
7. **没有专门编辑器**；改动是全局的、要备份 everything 副本；热加载/重启生效时机未知。

---

## 7. 坑

1. **不是单位模块**：T-34 闭包 0、`/unit` 没有它；别到 Modules/Depiction 里找。
2. **只服务 CommandPoint**：**不要**把「RuseChrono 的 3 个增援 label」算进来——#18601–#18603 → #18609=[#18613]，没有 #18612。
3. **共享 #18595**：3 个 ZoneManager 的 CommandPoint 槽共用它；改 #18612 会同时改三处。
4. **严格 schema 5 字段**：不要加 `ZOrientation`（EXE 注册了但 NDF 不声明、实例 0/1 填充）、`Translation`、`_ShortDatabaseName` 等。
5. **Camera 是 import 不是 TRAN**：旧档 `TRAN[3] DefaultWorld` 是误读；不要写 `tran:3`，不要写 `@id`。写回要保留 raw u32 并保护 IMPR 树。
6. **只绕竖轴旋转**：不改平移/缩放/文字/可见性；不是 FaceCam（无俯仰），不含 PixelConstant/FakePerspective。
7. **列表只有两步**：没有 FaceCam/PixelConstant/ScaleAsInterface；不要按 City/Debug 模板补项。
8. **d 水平分量为 0 时** 4 个 raw 全 0；低通与起始索引会让它保持旧象限——不要把这当字段无效。
9. **HysteresisFactor / IsLabelHorizontal 很可能无效**（没找到读取点）；别把 1.4 当切换阈值、别把 True 当「只水平」。
10. **AnimDuration 先从 ctor 的 1.0 起步**：0.5 是 vtable[7] setter 改的；调用时机未定位。
11. **单位未证**：`this+0x28` 明确是 90° 单位；dt/TimeConstante/AnimDuration 推定为秒但没有实测。
12. **没有地图副本**：与 VerticalFollowView 的 46 个地图实例不同；不要照抄 mapconstante 改法。
13. **视觉/单位全部需要实测**（tests 都 not_run）。

---

## 8. 实验规格（全部 `not_run`，由 lead 统一测试通道执行）

| id | 状态 | 做什么 | 判读 |
|---|---|---|---|
| **T-VQO-01** | not_run | 隔离链 clone `#18604→g_cp`、`#18612→g_or`（g_cp[0]=g_or）、`#18595→g_label`（LabelReferentiel=g_cp）、`#18582→g_w`（RuseChronoLabelDescriptor=g_label）并让 `#18574.CommandPointFeedbackDescriptor=g_w`。A 组 g_or.AnimDuration=2.0；B=0.001；基线 0.5。进指挥阶段，镜头 yaw 转 90°/180° 观察过渡。 | A 明显更长、B 瞬切、终态相同 → AnimDuration 控过渡且隔离成立；三组无差 → vtable[7] 没被调用（ctor 默认 1.0）或动画器未驱动。 |
| **T-VQO-02** | not_run | 同上隔离；A=TimeConstante 4.0；B=0.2；C=100。固定位置快速左右摆镜头 / 一次转 45°，看切换到新象限的时间。 | B 更快跟随、C 更迟钝 → 低通模型 `w=min(0.5,dt/T)` 成立；完全无变化 → 字段/相机来源不符。 |
| **T-VQO-03** | not_run | clone `#18604→g_cp`，把 `g_cp.Transformations` 置为 `[#18613]` 或 `[]`；`#18595.LabelReferentiel=g_cp`（三管理器）。旋转镜头过 4 个 yaw 象限截图对比。 | 删 #18612 后标签不再随镜头 4 象限转向 → 它是量化转向源；照转 → 另有朝向步骤。 |
| **T-VQO-04** | not_run | 隔离链下 A: `IsLabelHorizontal=False`；B: Hysteresis=0.2；C: =8.0；固定镜头缓慢/快速扫过切换点。 | 静态预测三组与基线无差别；若有差别 → 有未定位读取路径，记录。 |
| **T-VQO-05** | not_run | 原地只改 `#18612.TimeConstante=0.02`（或删 #18612）；同时触发 CommandPoint 与陆/海/空增援文本。 | 仅 CommandPoint 朝向/跟随速度变、增援不变 → 引用链成立；增援若变 → 引擎路径与静态数据不符。 |
| **T-VQO-06** | not_run | 不改数据；相机 yaw 0→45→90→135→180→270→360，多次少量/录像，记录 CommandPoint 标签的左右朝向。 | 只有 4 个稳定朝向（间隔 90°）+过渡动画 → 量化模型；连续平滑面向相机 → 本类不生效或另有 billboard。 |

---

## 9. 未知项 / open questions

1. **`IsLabelHorizontal`(+0x18) 与 `DynamicOrientationHysteresisFactor`(+0x58) 谁在读？** NDF 有值、EXE 注册并清零，但 apply/更新器/动画器/vtable[7] 没有读取。是遗留死字段，还是更高层在别处消费？1.4 = 滞回乘数？True = 只量化水平？都未证。
2. **EXE-only `ZOrientation`(+0x14)**：NDF 不声明、实例 0/1 填充；为什么会注册（Vertical 家族共用模板）？是否引擎别处会读？
3. **vtable[7] 0xe62d50 的调用时机**：谁在加载/属性变更/热重载时调它？若不调，AnimDuration 实际是 ctor 默认 1.0 而非 0.5。
4. **单位**：`this+0x28` 是 90° 单位确定；dt 的 double 差是否秒、TimeConstante/AnimDuration 是否秒、全局 `[0x1fddd68]` 是帧号还是时间戳，未证实。
5. **动画曲线**：animator type=2 的进度 p 是否 0..1、是否线性/缓动、word[+0xc] 何时回 1，未逐指令确认。
6. **坐标系/符号**：Rz 轴 (0,0,1) 在标签 state 的局部基里；state 之前是否被别处设置（标签实例初值）、4 个象限对应世界的哪四个朝向、raw=(-dy,+dx,+dy,-dx) 的符号为何如此排，需要和 RuseChrono LabelInstance 的矩阵初值一起符号化（未做）。
7. **`#18613 TLabelTransformPostTranslateForArea` 是否真为零位移**、能否安全删/留（composition 深档 T-LTC-05）。
8. **Hysteresis 到底来自哪**：代码可见的是分数低通 + 新赢家槽回填 raw + 180° 邻边选向；没有读 HysteresisFactor。是名不副实，还是未识别路径？
9. **换 Camera import / 改 IsLabelHorizontal 是否会崩溃或不可见**：没有第二个相机样本，未测。
10. **没有第二个实例**，无法比较「不改动时朝哪」或四象限全出现；一切视觉/单位需要统一测试通道。

---

## 10. 证据与来源

### 10.1 数据复算（everything.ndfbin，只读）

- 文件 1,578,004 B，SHA-256 `6B829A65…9DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top。
- class 索引 74；声明属性 416–420（5 个）；实例恰 1 个 `#18612`，top=False，5/5 填充；无短名/调试名。
- 入边 1 条 `#18604.Transformations[0]`（全库 385,812 条递归 ObjectReference 扫描）；`#18604=[#18612,#18613]`；`#18609=[#18613]`（无 #18612）。
- 祖先闭包 12 对象 / 10 类（§4.1）；T-34 前向闭包 295 ∩ 本类 = 0。
- **全量 ndfbin**：`core.game_data.GameData()` 有效 VFS 共 12,093 个 .ndfbin（0 解析失败）；本类只在 `pc\ndf\patchable\gfx\everything.ndfbin` 出现 1 次。
- IMPR：everything 328 个 slot；ReferenceTree 解析 slot 3 = `$/M3D/Scene/CameraPrincipale`（slot 192=`$/M3D/Scene/Scene_2D_Interface`）。scene.ndfbin #1=`TCameraWithMover`，#2=`TCameraDataRecordRTTI`。

### 10.2 EXE 静态（data/orig/WarGame3.exe.orig，未运行）

- 类注册 `0xe61ca0`、ctor `0xe642a0`、字段注册 `0xe65aa0`、vtable `0x19ddae8`、apply `0xe66f10`、更新器 `0xe67390`、旋转 `0x540ec0/0x540f10`+sincos `0x531f80`、动画器 `0x7c5640/0x7c6e50/0x7ca390/0x7cca90` 均已只读反汇编（详见 JSON `exe_evidence` 与 §5）。
- 全部关键常量与公式见 §1.3。

### 10.3 文档 / 社区

- 必读参考：`docs/modules/DEEP_PLAN.md` §2、`docs/modules/DEEP_ERRATA.md` E-001、`data/reports/schema_reference.json` L6384–L6457、`docs/UNIT_SCHEMA.md` L520、`docs/NDF_DATA_GRAMMAR.md`、`docs/UNIT_AUTHORING_GUIDE.md`、`docs/modules/00-overview.md`、`docs/modules/03-visual.md`（后三者 grep 0 命中）。
- 同族深档：`TLabelTransformationComposition.json/.md`（batch25）、`TRuseChronoLabelDescriptor.json/.md`（batch26）、`TLabelTransformFaceCam.json/.md`、`TLabelTransformFakePerspective.json/.md`（batch37）、`TLabelTransformVerticalFollowView.json/.md`、`TLabelTransformPreTranslate.md`（batch38 同期）、`TGfxDescriptorRuseChrono.md`、`TCommandementZoneManagerDescriptor.md`、`TDeploiementZoneManagerDescriptor.md`。
- `archive/shelved/reverse_engineering/re_rtti.txt` L10245；`archive/shelved/projects/editor/zh_labels.json` L1629（“标签垂直朝向”）；`archive/shelved/bigmek_data/schema/component_audit.json`（count=1、prop_count=5、documented_props=0）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（3D 浮动标签族，未提本类）；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（grep 0）。
- web_search（2026-12-22）4 组查询（类名 / DynamicOrientationHysteresisFactor / DynamicOrientationTimeConstante Wargame / 类名+NDF）→ 无相关社区资料。

---

## 11. 与前档的关系 / 更正

1. **E-001**：旧档（TLabelTransformationComposition、TRuseChronoLabelDescriptor、TLabelTransformFaceCam、TLabelTransformFakePerspective 等）的 `Camera=TRAN[3] DefaultWorld` 全部作废；本类 `#18612.Camera` raw slot 3 = `$/M3D/Scene/CameraPrincipale`。
2. **「RuseChrono 的 3 个增援 label 用 VerticalQuantizedOrientation」不成立**：增援 #18601–#18603 → #18609（`[#18613]`）没有本类；只有 CommandPoint #18595 → #18604（`[#18612,#18613]`）。TLabelTransformFaceCam.md / VFV 档里的笼统说法应限定为 CommandPoint。
3. **T-LTC-06 的 A 组 `IsLabelHorizontal True→False`** 是旧猜测，静态无读取点；建议改测 TimeConstante/AnimDuration 或删除 #18612。
4. **公式补齐**：旧档只说「VerticalQuantizedOrientation 做朝向量化/平滑（细节未逆完）」；本档给出 `raw=(-dy,+dx,+dy,-dx)`、低通 `w=min(0.5,dt/TC)`、四象限 argmax、`0↔3` 回绕、180° 邻边选向、`Rz(θ)·state`（row3 不变）。
5. **实例数确认**：everything 只有 1 个；全 12,093 ndfbin 也仅此 1 个（无 mapconstante 副本）。
6. **`IsLabelHorizontal`/`DynamicOrientationHysteresisFactor` 是疑似死字段**：NDF/EXE 有，但 apply 路径不读。不要沿用旧档把它们当确定参数。
