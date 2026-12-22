# TModernWarfareVisibilityRollRuleDescriptor — 现代战争·识别掷骰修正量表（可见性判定规则描述符）深度档案

> 类 `TModernWarfareVisibilityRollRuleDescriptor` · **1 实例（#59026）** · **12 个 NDF 声明属性（全 Float32）+ 1 个运行时隐藏 float** · **被 27 条 VisibilityRollRule / 27 个 Scanner / 2,229 个单位共享** · 状态 `needs_test`（静态深挖完成；8 条实机实验待 lead 统一通道）· 总体置信度：**推测**（结构/数值/引用 = 确定；字段语义与公式 = 本轮 EXE 静态反汇编重建，强证据；玩法效果未实测）。
> 数据：`data/ndf/everything.ndfbin`（原版，126,019 对象）2026-12-21 只读重算；T-34 链用 `Unit_T34_85M #19914`。
> EXE：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B，SHA-256 `FE70E785…ECDE`）**只读**字符串扫描 + capstone 反汇编，未改 EXE、未启动游戏。
> 机读档案：[TModernWarfareVisibilityRollRuleDescriptor.json](../../../data/modules/deep/TModernWarfareVisibilityRollRuleDescriptor.json)（本文件是它的展开版，数字同源）。

**图例：** ✅ = 本轮从 NDF 直接统计（确定）；🔬 = 本轮 EXE 只读静态反汇编（强证据，未实机）；🟡 = 社区口径（WGRD Mod Toolkit，非官方，未实测）；❓ = 仍未验证。

---

## 0. 核心结论（TL;DR）

1. **它是什么**：一张全局唯一的浮点“修正量表”，挂在识别链末端——观察者 `TModernWarfareScannerModuleDescriptor.VisibilityRollRule → TModernWarfareVisibilityRollRule → VisibilityRuleDescriptor → #59026`。它只在**目标已经被发现（spotting）之后**、判断“能不能认出具体型号”的识别掷骰里，为 `chance` 提供**加性修正项**。它不控制“多远能看见”、也不是隐蔽值；`base` 与重试间隔在 rule 上，不在本表。✅/🔬
2. **全库唯一、共享极重**：#59026 是 `TModernWarfareVisibilityRollRuleDescriptor` 的唯一实例，12/12 填充；27 条 `TModernWarfareVisibilityRollRule` 全部通过 `VisibilityRuleDescriptor` 指向它（27/27，全库仅此一种入边）。经 27 个 scanner、27 个 selector，**2,229 个单位共享这一张表**（2,204/2,204 个 `TUniteAuSolDescriptor` + 23 个 FOB + 2 个 FakeTarget；数字来自 TModernWarfareVisibilityRollRule 深档的 rule_table 求和）。原地改一个数 = 改全库识别平衡。✅
3. **12 个声明字段（NDF 值，float32）**：`ShortDistancePercent=0.1`、`MediumDistancePercent=0.5`、`ShortDistanceModifier=1.0`、`MediumDistanceModifier=0.1`、`Time1/2/3ForAlreadyIdentifyModifier=10/20/30`、`IdentifyAgainLessThanTime1/2/3Modifier=0.3/0.2/0.1`、`MovingTargetModifier=0.05`、`SeveralIdentifyModifier=0.05`。**全是加项或阈值，不是倍率**（名字里的 Modifier 有误导）。✅/🔬
4. **第 13 个隐藏 float `LongDistanceModifier`**：运行时类（大小 0x40 B）实际有 **13 个 float**（0x0c..0x3c），`LongDistanceModifier` 占 **0x1c**，夹在 MediumDistanceModifier 与 Time1 之间；类属性注册函数把它和 12 个字段一起注册（法语控件名 `ModificateurLongueDistance`），但 **NDF 类只声明 12 个属性**，#59026 不写它 → 构造器清零 → 运行时默认 **0.0**。它正是距离带 else 分支的加项：**原版远距带（>50% 有效距离）没有距离加成**。普通 NDF/编辑器 `set` 写不到它。🔬
5. **本轮 EXE 静态分析把公式钉到了字段级**（与 Toolkit 公式逐项对上）：识别 tick `0xCADEA0` → `0xCC7060`（this=rule）→ `0xCBFA60`（读 descriptor）。重建：
   `chance = clamp((base + distanceTerm + extraTerm + movingTerm + previousAttempts*SeveralIdentifyModifier + recentSightTerm) × gameMultiplier, 0, 1)`，`success = chance > randomDraw`。
   - `distanceTerm`：`ratio=a3/a4²`；`< ShortDistancePercent²` → ShortDistanceModifier；`< MediumDistancePercent²` → MediumDistanceModifier；否则 → **LongDistanceModifier**（默认 0）。
   - `recentSightTerm`：`t=a6−a7`；`t<Time1`→0.3；`<Time2`→0.2；`<Time3`→0.1；否则 0。
   - `movingTerm`：目标移动谓词为真 → MovingTargetModifier(0.05) 否则 0。
   - `previousAttempts*SeveralIdentifyModifier`：uint16 计数 ×0.05。
   - `extraTerm` = 一次对象查找的 `[obj+0x58]`（Toolkit `experienceTerm` 的候选，未证）。
   - `gameMultiplier` = 调用方状态 `[esi+0x90]`（Toolkit 名；推测来自 `TModernWarfareDistanceMultiplierRollRuleDescriptor #59027`，未追到计算函数）。
6. **`IdentifyBaseProbability` 为 0（更准确：<0.0001）不是“立刻识别”，而是“根本不掷骰 → 永不识别”**。0xCC70B4 比较 `1e-4 > base`，成立时把随机数置 1.0 而 chance 保持 0 → `chance > random` 恒 false。这同时解释了缺 base 的 4 条 rule / 51 单位（货运直升机、FOB、FakeTarget）：构造器把缺字段留 0 → 它们不会通过这条通道被认出。🔬（待 VDR-T1/T8 实机）
7. **`ShortDistancePercent` 有第二个用途**：识别 tick 开头 `(ShortDistancePercent×a4)² > a3` 就置 `[esi+0xa0]=1` 并直接 return，**疑似短距内直接判为已识别**（不走掷骰）。若成立，短距带内的 ShortDistanceModifier 收益会被提前分支绕过——待 VDR-T7。🔬（推测）
8. **怎么改**：三连克隆——clone descriptor #59026、clone 对应 `TModernWarfareVisibilityRollRule`（如 T-34 的 #47333）、clone scanner module（#34426），分别改值/改两个引用并 `link` 回单位。只 clone 描述符不改 rule 引用=白改；直接改 #59026=改 2,229 个单位。只调 base/间隔则无需动本表。见 §5。
9. **与 Toolkit / 社区**：`movement-sensors.md` 的公式、`MovingTargetModifier`、`SeveralIdentifyModifier`、`Short/MediumDistancePercent`、`0→bypass` 都被静态代码证实（或基本证实）；`Time1..3ForAlreadyIdentifyModifier` 与 `IdentifyAgainLessThanTimeNModifier` 在社区文档里没有解释，本轮由反汇编补上：**TimeN 是阈值、方向为“耗时小于 TimeN”时取对应加项**。`experienceTerm`、`gameMultiplier`、有效距离定义、`TimeN` 量纲仍未闭环。🟡/🔬/❓

---

## 1. 它在单位链的哪里、谁用它

```text
Unit_T34_85M  TUniteAuSolDescriptor #19914
 └ Modules["Scanner"] → TModuleSelector #20875（ControllerName="ScannerController"；Selection=[filter #34410]）
     └ Default → TModernWarfareScannerModuleDescriptor #34426
         └ VisibilityRollRule → TModernWarfareVisibilityRollRule #47333
             ├ IdentifyBaseProbability      = 0.13333334   （0.20 偏移）
             ├ TimeBetweenEachIdentifyRoll  = 15.0         （0.14 偏移）
             ├ VisibilityRuleDescriptor     → TModernWarfareVisibilityRollRuleDescriptor #59026  ← 本表
             └ DistanceMultiplierRule       → TModernWarfareDistanceMultiplierRollRuleDescriptor #59027
```

- **数据形状（✅）**：`schema_reference.json` objects=1，props=12；本轮重算一致。12 个声明属性全是 `Float32`；#59026 12/12 填充，**无 List/Map/ObjectReference，无出边**（纯浮点叶子）。类名/属性名在全库 375 类 1,996 属性中各只出现一次（没有同名兄弟类）。
- **入边（✅）**：全库 126,019 个对象逐属性递归 walk，指向 #59026 的引用恰好 27 条，来源全部是 `TModernWarfareVisibilityRollRule.VisibilityRuleDescriptor`；没有第二种入边、没有孤儿。
  - 27 条源 rule：`47333, 47366, 47381, 47446, 47512, 47714, 47760, 47875, 48359, 52126, 55285, 55438, 55623, 55628, 55642, 55653, 55662, 55666, 55709, 55837, 56407, 56844, 56936, 57003, 57257, 58907, 113842`。
- **覆盖（✅，来自 `TModernWarfareVisibilityRollRule` 深档 rule_table）**：27 rule → 27 scanner module → **2,229 单位**（2,204 个 `TUniteAuSolDescriptor` 全部 + 25 个 `TUniteDescriptor`：23 个 Building_FOB_* + 2 个 FakeTarget）。T-34 的 `#47333` 被 232 个单位共享（40 光学档）。
- **它的邻居（✅）**：
  - 上游 `TModernWarfareVisibilityRollRule` 存 4 个 NDF 属性：`VisibilityRuleDescriptor`、`DistanceMultiplierRule`、`TimeBetweenEachIdentifyRoll`、`IdentifyBaseProbability`。运行时的 rule 实际注册 **6 个**（多出 `TimeBetweenEachSpotRoll` 0x18、`SpotBaseProbability` 0x1c，NDF 没声明），构造器 0xCC3F30 把 6 个字段全清 0。→ **缺字段在运行内存=0**。
  - 兄弟描述符 `TModernWarfareDistanceMultiplierRollRuleDescriptor #59027`（唯一，6 float，27/27 同指）：距离—概率倍率曲线（近 4×、远 1×、指数 3，另有同值 WhileMoving 组），对应公式里的 `gameMultiplier`（未逐条接线）。
  - 再往上的“多远能看见 / 是否通过光学隐蔽检定”是 `TScannerConfigurationDescriptor` 与 `TVisibilityModuleDescriptor.UnitStealthBonus` 的职责——**不要混成一层**。
- **谁识别谁（✅ 结构）**：rule/描述符挂在观察者的 Scanner 扫描器模块上；规则值按观察者 `OpticalStrength` 档位分组（40 档的 T-34 与火炮共用 #47333 等，见父类深档）。不是“自己作为靶子的被识别难度”。

---

## 2. 13 个字段逐个说（12 声明 + 1 隐藏）

> 运行时偏移来自 EXE 属性注册函数 0xCC67B0（§3.2）；NDF 值来自 #59026（✅）。float32 存储的十进制尾巴（0.10000000149011612 等）是二进制表示，编辑写 0.1 即可，比较时别用 `==`。

### 2.1 距离带（4 声明 + 1 隐藏）

| # | 字段 | 运行时偏移 | NDF 值 | 角色（🔬 静态 + 🟡 Toolkit） |
|---:|---|---:|---:|---|
| 1 | `ShortDistancePercent` | 0x0c | 0.10000000149011612 | 短距带边界（占有效距离的比例，10%）；代码把它平方后与距离比比较；另有“短距提前判定”（0xCAE01F，推测=直接识别） |
| 2 | `MediumDistancePercent` | 0x10 | 0.5 | 中距带上界（50% 有效距离）；同样平方后比较 |
| 3 | `ShortDistanceModifier` | 0x14 | 1.0 | 短距带加项（**加**到 chance，不是乘）；原版 1.0 很大 |
| 4 | `MediumDistanceModifier` | 0x18 | 0.10000000149011612 | 中距带加项 |
| — | **`LongDistanceModifier`** | **0x1c** | **无（NDF 未声明，运行时 0.0）** | 远距带（ratio ≥ MediumPercent²）的 else 分支加项；默认 0 = 远距无加成 |
| 5 | `Time1ForAlreadyIdentifyModifier` | 0x20 | 10.0 | 再次识别时间阈值 1 |
| 6 | `Time2ForAlreadyIdentifyModifier` | 0x24 | 20.0 | 再次识别时间阈值 2 |
| 7 | `Time3ForAlreadyIdentifyModifier` | 0x28 | 30.0 | 再次识别时间阈值 3 |
| 8 | `IdentifyAgainLessThanTime1Modifier` | 0x2c | 0.30000001192092896 | t < Time1 时的加项 |
| 9 | `IdentifyAgainLessThanTime2Modifier` | 0x30 | 0.20000000298023224 | Time1 ≤ t < Time2 时的加项 |
| 10 | `IdentifyAgainLessThanTime3Modifier` | 0x34 | 0.10000000149011612 | Time2 ≤ t < Time3 时的加项 |
| 11 | `MovingTargetModifier` | 0x38 | 0.05000000074505806 | 目标移动测试通过时的加项 |
| 12 | `SeveralIdentifyModifier` | 0x3c | 0.05000000074505806 | 每次先前尝试的累加项（×uint16 计数） |

> 上表把 13 个运行时 float 全列了；**NDF `schema_reference` 只列 12 个**（没有 LongDistanceModifier）。顺序即 EXE 注册顺序/内存布局顺序。

#### 2.1.1 距离带怎么选（🔬）

`0xCBFA60`（term builder）在 `0xCBFB30` 处开始：

```text
xmm1 = a3 / (a4 * a4)            ; 调用方传入的两个 float 的比值（推测 = 距离² / 有效距离²）
if xmm1 < ShortDistancePercent²   → distanceTerm = ShortDistanceModifier   ; +0x14
elif xmm1 < MediumDistancePercent² → distanceTerm = MediumDistanceModifier ; +0x18
else                              → distanceTerm = LongDistanceModifier    ; +0x1c（隐藏，默认 0）
```

- 两个 Percent **都先平方**（0xCBFB30 `mulss xmm0,xmm0` / 0xCBFB45），再与比值比。因此边界在“距离 = Percent × 有效距离”处（0.1、0.5），而不是 Percent 直接当距离。
- WGRD Mod Toolkit 的说明（按语义重述）：`ShortDistancePercent`、`MediumDistancePercent` 是距离带的边界，用有效射程的比例表示。方向/平方与本轮反汇编一致。
- `a3`/`a4` 是 `0xCADEA0` 本地构造后传入的两个 float（见 §3.4 的未闭环点）；“有效距离”具体取 Scanner 的哪个范围（PorteeIdentification / PorteeVision / DetectionTBA / …）未逐条回溯。❓

#### 2.1.2 `ShortDistancePercent` 的第二个用途：短距提前判定（🔬 推测）

`0xCADEA0` 在进入掷骰循环前有（0xCAE01F..0xCAE03D）：

```text
eax = [rule + 0x0c]          ; VisibilityRuleDescriptor #59026
xmm0 = [eax + 0x0c]          ; ShortDistancePercent
xmm0 = (xmm0 * xmm2)²        ; xmm2 = 另一个局部 float（推测 = 有效距离）
comiss xmm1, xmm0            ; xmm1 = 另一个局部 float（推测 = 距离 ）
seta al → [esi + 0xa0] = al
if al != 0 → 直接 return（不走下面的掷骰）
```

- 成功后（`chance > random`）代码也是把同一个 `[esi+0xa0]` 置 1 然后 return（0xCAE0FB）。所以推测：**在 `ShortDistancePercent × 有效距离` 内直接判为已识别**。
- 若成立：短距带里的 `ShortDistanceModifier` 会被这个提前分支绕过（进去就 return 了）。这条只能靠 VDR-T7 实机确认；也解释了为什么 Toolkit 只把 Short/MediumPercent 叫 “band boundaries”，没提自动识别。
- 编辑影响：把 ShortDistancePercent 调大 = 同时扩大带边界 + 扩大“直接识别”半径；调 0 = 两件事一起消失。

#### 2.1.3 `ShortDistanceModifier = 1.0` 意味着什么（🔬）

chance 是 0–1 尺度的加和，最后 clamp 到 [0,1]。T-34 base=0.1333，进入短距带再加 1.0 就已经 >1（但注意上面的提前判定可能先 return）。原版把它写成 1.0，等于“贴脸基本必认”；中距带只给 0.1，远距带 0（隐藏默认）。

### 2.2 再次识别：Time1..3 是阈值，IdentifyAgain* 才是加项（🔬 关键修正）

`0xCBFA60` 的 `0xCBFB64..0xCBFBAD` 段：

```text
if a7 ≈ 0 (≤1e-4) → recentSightTerm = 0        ; 没有“上次看到”的记录时
t = a6 − a7                                     ; 两个时间实参之差
if t < Time1ForAlreadyIdentifyModifier (10) → recentSightTerm = IdentifyAgainLessThanTime1Modifier (0.3)
elif t < Time2 (20)                          → ...Time2Modifier (0.2)
elif t < Time3 (30)                          → ...Time3Modifier (0.1)
else                                         → 0
```

- **命名陷阱**：`TimeNForAlreadyIdentifyModifier` 叫 “Modifier” 但代码里是**阈值**（与 Time 同量纲），真正加到 chance 的是 `IdentifyAgainLessThanTimeNModifier`。
- 方向：`TimeN > t` 才取（即 “less than TimeN”），与字段名一致；`t ≥ Time3` 就没有再识别加项了。
- `t = a6 − a7`：调用方 `0xCADEA0` 传入两个 float（a6 来自 `[ebx]`，a7 是本地 `[esp+0x1c]` 的值）。**推测是“距上次看到/识别的时间差，秒”**；量纲/起点/是否要求先前已识别过，都要实机（VDR-T3）。
- 现实含义：目标刚被认出来又丢失视线、很快重新看见，会拿到 0.3（>10s 前是 0.2，20–30s 是 0.1，更久 0）的加成。原版是递减阶梯 10→0.3、20→0.2、30→0.1。

### 2.3 移动目标 / 多次尝试（🔬 + 🟡）

- `MovingTargetModifier`（0x38）：`0xCBFA60` 用 `0xA77B70 → 取对象 → 虚表 [+0x6C]` 的布尔返回决定 `0.05` 还是 0（0xCBFBDB）。Toolkit：“Added when the target's movement test passes”。**不是隐蔽惩罚**；方向是移动目标更容易被认出。谓词究竟看谁（目标在动？射手在动？）未实机；静态上它是对目标侧对象的调用。VDR-T4。
- `SeveralIdentifyModifier`（0x3c）：`0xCBFA60` 把调用方传入的 uint16（arg a5）转为 float，再 × 0.05，写入 `out+8`（0xCBFBEE..0xCBFBFA）。Toolkit 写作 `previousAttempts * SeveralIdentifyModifier`。原版 0.05：10 次累积 +0.5（命中前）。
  - 注意：这个 uint16 来自状态 `[esi+0x94]`（调用前装入），而本地循环计数是 `[esi+0x96]`，两者不同；`[esi+0x98]` 是循环上限。它到底累计“跨 tick 的先前尝试”还是别的，❓（VDR-T5）。

### 2.4 隐藏字段 `LongDistanceModifier`（🔬 本轮新发现）

- 运行时类 `TModernWarfareVisibilityRollRuleDescriptor` 构造器（0xCC3FD0）分配 **0x40 B**（0x0c 头 + 13×4），把 0x0c..0x3c **13 个 float 全清 0**；属性注册（0xCC67B0）注册了 **13** 个字段，其中 `LongDistanceModifier`（名字串 `0x19C7EEC`）占 0x1c。编辑器标签映射（0xCC68FC..）里也有它：`ModificateurLongueDistance`。
- `0xCBFA60` 的距离带 else 分支读 `[descriptor+0x1c]`；原版永远退到这里时读到的就是 0.0 → **远距带无距离加成**。
- **NDF 的类声明只有 12 个属性**（1051..1062），#59026 不写 LongDistanceModifier；`schema_reference.json` 也看不到。所以普通 `unit_editor set` 写不到它。
- 想改它：要 WSD/二进制层改类声明或内存（VDR-T6）。同类现象：rule 的 `TimeBetweenEachSpotRoll`/`SpotBaseProbability` 也只在运行时注册，NDF 未声明——**NDF schema 会隐藏运行时字段**，不要用“未声明”判定不存在。

---

## 3. EXE 静态分析：类布局、注册、字段消费、公式（🔬 本轮）

> 文件 `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）。VA=文件偏移+0x400C00；image base 0x400000。全部只读。
> 参照：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) 第 8739–8742、8772–8773、8797 行；[re_xrefs.pkl](../../../archive/shelved/reverse_engineering/re_xrefs.pkl) 字符串/调用目标 xref。

### 3.1 运行时类与工厂

| 项 | 地址 | 说明 |
|---|---|---|
| 类名串 | VA 0x19C7E60 | `TModernWarfareVisibilityRollRuleDescriptor`（RTTI .?AV… @0x1EF2B58，re_rtti:8772） |
| 类注册 | 0xCBD15F..0xCBD17A | push 0；push **0x40**（大小）；push 0x19C7E60；push **0xCC3FD0**（factory）；call 0x54F140；存 [0x204DED0] |
| 工厂/构造器 | **0xCC3FD0** | 0x556F90 分配 0x40 B；0x54EC90 构造；`[esi]=0x19C7D80`（vtable）；把 `[esi+0x0c]`..`[esi+0x3c]` 共 **13 个 dword 清 0** |
| vtable | 0x19C7D80 | 10 槽（0xCBBE20…0x563B90），都是 TBaseClass 级通用方法；无识别算法在这里 |
| 字段名串 | 0x19C7E8C..0x19C7FE8 | 12 声明 + 0x19C7EEC `LongDistanceModifier` |

### 3.2 属性注册 0xCC67B0（字段 → 偏移）

```text
0xCC67B0: push esi; mov esi,[0x204DED0]
 每字段： push <offset>; push 0; push <name-string>; call 0x544860 → push eax; call 0x5658A0
```

| offset | 字段 |
|---:|---|
| 0x0c | ShortDistancePercent |
| 0x10 | MediumDistancePercent |
| 0x14 | ShortDistanceModifier |
| 0x18 | MediumDistanceModifier |
| **0x1c** | **LongDistanceModifier**（NDF 未声明；编辑器法语名 `ModificateurLongueDistance`） |
| 0x20 | Time1ForAlreadyIdentifyModifier |
| 0x24 | Time2ForAlreadyIdentifyModifier |
| 0x28 | Time3ForAlreadyIdentifyModifier |
| 0x2c | IdentifyAgainLessThanTime1Modifier |
| 0x30 | IdentifyAgainLessThanTime2Modifier |
| 0x34 | IdentifyAgainLessThanTime3Modifier |
| 0x38 | MovingTargetModifier |
| 0x3c | SeveralIdentifyModifier |

- 0xCC68FC..0xCC6AAA 是同一函数的“字段名 → 法语控件名”映射（`PourcentageCourteDistance`、`ModificateurCourteDistance`、`Time1ForReIdentModificateur`、`ModificateurReIdentAvantTime1`、`ModificateurCibleEnMouvement`、`ModificateurPlusieursIdentSuccessive`…）。这些只是编辑器标签，不是公式。
- 相邻的 rule 类（0xCC6710..0xCC67A8）注册：VisibilityRuleDescriptor 0x0c（helper 0xCB6770，对象引用）、TimeBetweenEachIdentifyRoll 0x14、TimeBetweenEachSpotRoll 0x18、SpotBaseProbability 0x1c、IdentifyBaseProbability 0x20、DistanceMultiplierRule 0x10（helper 0xCB6670）。**NDF 只声明了 4 个**（少了两个 spot 字段）。rule 构造器 0xCC3F30 大小 0x24、6 个 float 全清 0。
- 兄弟描述符 `TModernWarfareDistanceMultiplierRollRuleDescriptor` 运行时：size 0x24（6 float @0x0c..0x20），类注册 0xC9E543、factory 0xCA0CF0、属性注册 0xCA1880..。字段偏移：0x0c MultiplierAtMaxRange、0x10 MultiplierAtMinRange、0x14 ProbabilityExponent、0x18 MultiplierAtMaxRangeWhileMoving、0x1c MultiplierAtMinRangeWhileMoving、0x20 ProbabilityExponentWhileMoving。

### 3.3 字段消费点（谁读这 13 个 float）

```
0xDB7680（外层循环；扫描一个 state 列表）
 ├ 0xDB779E call 0xCADEA0   ← 识别 tick（ecx=每目标状态对象；arg=一个 float，[ebx+8]）
 │    ├ 查 target / 算距离 / 判 flags、次数
 │    ├ 0xCAE01F 提前判定（ShortDistancePercent）
 │    └ 0xCAE0C3 call 0xCC7060（this = TModernWarfareVisibilityRollRule）
 │          ├ 0xCC70B4 base<1e-4 ？ → 0xCC717B bypass（[out]=1.0，chance 保持 0）
 │          ├ 0xCC710D call 0xCBFA60（this 无关；arg0=term 结构，arg1=descriptor #59026）
 │          │     └ 读 [descriptor+0x0c..0x3c] → 距离带 / 时间阶梯 / 移动 / 多次 / extra
 │          ├ 0xCC7112..0xCC7136 加总 6 项 × gameMultiplier
 │          ├ 0xCC713B..0xCC7151 clamp 到 1（下界 0）
 │          └ 0xCC716D 调 0xBB58C0 取随机数 → 写 out[0]
 │    ├ 0xCAE0C8: chance(out+0x20) > random(out+0) ？ → 0xCAE0FB 成功置 [esi+0xa0]=1、return
 │    └ 失败且 [esi+0x96] < [esi+0x98] → 回 0xCAE047 原地重掷（同一 tick 可多次）
 └ 0xDB787C call 0xCADCD0   ← 同状态对象的另一路判定（疑 spot 掷骰；不读本 descriptor 的 12 字段，待细查）
```

关键读取地址（0xCBFA60）：

| 字段 | 读取地址 |
|---|---|
| ShortDistancePercent / MediumDistancePercent（平方比较） | 0xCBFB30 / 0xCBFB45 |
| ShortDistanceModifier / MediumDistanceModifier / LongDistanceModifier | 0xCBFB3E / 0xCBFB53 / 0xCBFB5A |
| Time1..3 | 0xCBFB77 / 0xCBFB88 / 0xCBFB99 |
| IdentifyAgainLessThanTime1..3 | 0xCBFB81 / 0xCBFB92 / 0xCBFBA3 |
| MovingTargetModifier | 0xCBFBDB（虚表谓词通过才取） |
| SeveralIdentifyModifier | 0xCBFBF5（×uint16 计数） |

- 0xCC7060 的 base 读取在 0xCC7131（`[edi+0x20]`）；gameMultiplier 在 0xCC7136（`[esi+0x1c]`，由调用方先写入 arg a8）。
- `0xCADEA0` 的调用方 0xDB7680 对同一批 state，先跑 `0xCADEA0`（识别），再跑 `0xCADCD0`（另一路）——两者成对，但本表只进前者。
- 没追到的：`gameMultiplier` 的算法（它来自状态 `[esi+0x90]`，推测由 #59027 的距离倍率算出来，但函数未定位）；`extraTerm` 的对象类型；`a3/a4` 的精确来源；`TimeBetweenEachIdentifyRoll` 怎么限速（在 0xCADEA0 的循环里没看到 rule+0x14）。

### 3.4 静态重建的完整公式（与 Toolkit 对照）

工具链：`0xCADEA0` 先做短距提前判定 + flags/次数检查 + 距离计算；`0xCC7060` 汇总；`0xCBFA60` 逐项取字段。

```text
chance = clamp( ( IdentifyBaseProbability                       ; rule+0x20 → 0xCC7131
                + distanceTerm                                  ; 0xCBFA60 → out+0x10
                + extraTerm                                     ; out+0xc  （[obj+0x58]，experienceTerm 候选）
                + movingTerm                                    ; out+0x14（MovingTargetModifier）
                + previousAttempts * SeveralIdentifyModifier    ; out+8
                + recentSightTerm )                             ; out+4
                * gameMultiplier,                               ; out+0x1c（arg a8 = [state+0x90]）
                0, 1 )
success = chance > randomDraw                                   ; 0xCAE0C8
```

- 对照 Toolkit：`chance = (base + distanceTerm + experienceTerm + movingTerm + previousAttempts * SeveralIdentifyModifier + recentSightTerm) * gameMultiplier`；`success = clamp(chance,0,1) > randomDraw`。**逐项都能对上**：distanceTerm↔三档 Modifier、movingTerm↔MovingTargetModifier、previousAttempts↔uint16×SeveralIdentifyModifier、recentSightTerm↔IdentifyAgain 阶梯、base↔rule.IdentifyBaseProbability、gameMultiplier↔state[0x90]；只有 `experienceTerm` 仍是候选映射（[obj+0x58]）。
- **bypass 的准确含义（本轮钉住）**：`0xCC70B4` 比较 `[0x194BE70]`（float 0.0001）与 `[rule+0x20]`（base）；若 `1e-4 > base`（即 **base < 0.0001，包含 0**），跳到 0xCC717B：把 `out+0` 置 1.0、`out+0x20`（chance）保持 0。调用方比较 `0 > 1.0` → 恒 false → 不成功。**结论：base=0 是“跳过掷骰”，效果是“永远不能通过识别”，不是“立刻识别”。** 缺 base 的 4 条 rule/51 单位在内存里就是 0。VDR-T1/T8 待实机。
- **短距提前判定**见 §2.1.2：`(ShortDistancePercent×a4)² > a3` 时 `[esi+0xa0]=1` 并 return（与成功掷骰后的置位相同）→ 推测短距直接识别。VDR-T7。
- **失败后原地重掷**：0xCAE0CE `inc word [esi+0x96]`；若没成功且 `[esi+0x96] < [esi+0x98]` → 0xCAE0E6 回 0xCAE047 再来一轮（同一 tick 最多还能掷 `[esi+0x98]` 次）。所以“重试间隔”不是唯一的尝试频率来源。

### 3.5 仍未闭环（见 §8）

- `experienceTerm` ↔ `[obj+0x58]` 未证。
- `gameMultiplier` 与 #59027 的接线未证。
- 有效距离/距离的定义（a3/a4 的源）未逐项回溯。
- TimeN 的秒量纲未证。
- `TimeBetweenEachIdentifyRoll` 在哪一层限速未证。
- a5 计数（[esi+0x94]）与本地循环计数（[esi+0x96]）的区别未证。
- 短距提前判定是否=直接识别（VDR-T7）。
- LongDistanceModifier 能否从 WSD/数据层加回（VDR-T6）。

---

## 4. 社区资料与旧结论的对照

- **WGRD Mod Toolkit**（`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` L59–76）：
  - “Identification rule and band tables”：`IdentifyBaseProbability`、`TimeBetweenEachIdentifyRoll`（随机重试需 >约 0.0001）、`MovingTargetModifier`（目标移动测试通过时加）、`SeveralIdentifyModifier`（每次先前尝试加）、`ShortDistancePercent`/`MediumDistancePercent`（distance-band boundaries as fractions of effective range）。
  - 公式文本（见 §3.4 对照）与 “Exactly zero IdentifyBaseProbability bypasses the identification roll”。
  - 它**没有**解释 `Time1..3ForAlreadyIdentifyModifier`、`IdentifyAgainLessThanTimeNModifier`、两个 DistanceModifier 的归属、LongDistanceModifier；本轮静态代码补上了这些。
- **rd_mod** `development/docs/DATA_MODEL.md` L191–204：把 `VisibilityRollRule` 列为独立于 stealth 的“判定”通道，例子 `IdentifyBaseProbability 0.267、每 8 秒一次、DistanceMultiplierRule`。没说 12 字段。
- **rd_mod WSD 实例**：`development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd` L1067–1099（以及同目录多个 WSD）把整张 12 字段表**内联复制**进单位（12 值与原版逐项相同）。这是 mod 作者避免共享的做法（per-unit 副本）；也旁证 12 字段是“可整组抄”的配置表。
- **旧浅层文档**（`docs/modules/04-move-sense.md` §TModernWarfareVisibilityRollRuleDescriptor）：称“没有任何文档解释其字段；含义来自字段名 + Toolkit”。本轮把这句话升级：EXE 静态代码已给出字段级读取与公式；同时发现旧文没提的隐藏字段 LongDistanceModifier 与短距提前判定。
- **旧 NEEDS_USER #7**：列“每个字段的确切公式/含义”未决、建议克隆 rule+descriptor 改 ShortDistanceModifier / MovingTargetModifier 实战比耗时——本档 VDR-T2/T4 已给出更精确的版本。
- **公开网络检索**（web_search：`Time1ForAlreadyIdentifyModifier`、`IdentifyAgainLessThanTime1Modifier`、Wargame Red Dragon identification VisibilityRollRule formula）：只返回无关页面，**没有比 Mod Toolkit 更细的公开来源**。社区口径仍只有 Toolkit 那一段。

---

## 5. 怎么用 / 怎么改

### 5.1 T-34 对象页路径

`Unit_T34_85M #19914 → Modules['Scanner']（TModuleSelector #20875，ControllerName='ScannerController'）→ Default #34426 TModernWarfareScannerModuleDescriptor → VisibilityRollRule #47333 → VisibilityRuleDescriptor #59026`（#47333 的 `DistanceMultiplierRule` 是 #59027，别混）。

### 5.2 只改 base / 重试间隔（不动本表）

```bat
python core\unit_editor.py clone-module tmodernwarfarevisibilityrollrule_47333 --id g_vis
python core\unit_editor.py set g_vis IdentifyBaseProbability 0.2
python core\unit_editor.py set g_vis TimeBetweenEachIdentifyRoll 10
python core\unit_editor.py clone-module tmodernwarfarescannermoduledescriptor_34426 --id g_scanner
python core\unit_editor.py set g_scanner VisibilityRollRule '@g_vis'
python core\unit_editor.py link Unit_T34_85M ScannerController g_scanner
```

### 5.3 改本表的 12 个修正量：三连克隆

```bat
python core\unit_editor.py clone-module tmodernwarfarevisibilityrollrule_47333 --id g_vis
python core\unit_editor.py clone-module tmodernwarfarevisibilityrollruledescriptor_59026 --id g_vrd
python core\unit_editor.py set g_vrd ShortDistanceModifier 0.0
python core\unit_editor.py set g_vis VisibilityRuleDescriptor '@g_vrd'
python core\unit_editor.py clone-module tmodernwarfarescannermoduledescriptor_34426 --id g_scanner
python core\unit_editor.py set g_scanner VisibilityRollRule '@g_vis'
python core\unit_editor.py link Unit_T34_85M ScannerController g_scanner
```

- 顺序不能省：**descriptor 副本 → rule 副本指过去 → scanner 副本指 rule 副本 → link**。只 clone 描述符不改 rule 引用 = 没生效；只改 rule 不 clone scanner = 别人仍然用旧 module（虽然 rule 对象被共享）。
- `clone-module` 是浅拷贝：clone rule 后两个 ObjectReference 仍指 #59026 / #59027；要改 12 字段必须显式再 clone #59026 并 `set g_vis VisibilityRuleDescriptor '@g_vrd'`。要改 #59027 同理（那是另一类）。
- 原版 `#47333`、`#34426`、`#20875` 各被 232 单位共享；#59026/#59027 被 27 rule / 2,229 单位共享。**就地改任何原件都会改全库**（AI 也受影响）。
- 若用手写 NDF/TModuleSelector：selector #20875 也被 232 单位共享，记得 clone；`link` 替换的是 unit 的 controller→default 链接，selector 的 Selection（filter #34410，无 Descriptor）保留。

### 5.4 只换档（不写数值）

clone scanner module 后把 `VisibilityRollRule` 指到原版档位 rule（OS40→#47333、60→#47366、80→#47381、120→#47512、170→#47446、220→#47760；飞机档见父类深档）。这不会改 12 个全局修正量。

### 5.5 想动隐藏 LongDistanceModifier

普通 `set` 写不到（NDF 类没声明）。只能试 WSD/二进制层把类声明/对象扩出该属性，或运行时内存改；当前通道未验证（VDR-T6）。原版行为 = 远距带加 0。

---

## 6. 坑（务必看）

1. **一个实例、全场共享**：改 #59026 = 改 2,229 个单位。先三连克隆。
2. **只 clone 描述符无效**：rule 的 `VisibilityRuleDescriptor` 是 ObjectReference，clone 后仍指旧 #59026，要 `set` 到副本。
3. **名字里的 Modifier 多是加项**：`ShortDistanceModifier=1.0` 是 +1.0 概率，不是 ×1。chance 最后才 × gameMultiplier 并 clamp。
4. **`Time1..3ForAlreadyIdentifyModifier` 是阈值不是加项**；真正加概率的是 `IdentifyAgainLessThanTimeNModifier`。三档必须升序（10/20/30）。
5. **`ShortDistancePercent` 一字段两职**：带边界 + 疑似短距自动识别门槛。设 0 / 调大要预想到双效应。
6. **`LongDistanceModifier` 在 NDF 不可见**：运行时 0x1c，默认 0（远距无加成）。别以为“原版远距有距离惩罚”；也别以为 schema 的 12 个就是运行时全部。
7. **`IdentifyBaseProbability < 0.0001`（含 0）= 永远识别不了**（bypass 分支 chance 0 / random 1.0），不是必中。不要用 base=0 来“更容易”。
8. **缺字段 ≠ 有别的默认**：rule 构造器把 6 个字段全清 0。缺 base 的 4 条 rule（#55653 25 单位、#56407 1、#58907 23、#113842 2）→ base 0 → 不识别；缺 Time 的 3 条（#56407/#58907/#113842）→ 间隔 0（行为未测）。别clone 这种规则做模板。
9. **它不是隐蔽/探测**：让单位更难被看见用 `TVisibilityModuleDescriptor.UnitStealthBonus`；探测距离/光学在 `TScannerConfigurationDescriptor`。本表只管“已发现→认型号”。
10. **`MovingTargetModifier` 不是惩罚**：移动测试通过才 +0.05（让移动靶更容易被认），不是“移动靶更隐蔽”。
11. **不要混用 rule 的隐藏 spot 字段**：`TimeBetweenEachSpotRoll`(0x18)/`SpotBaseProbability`(0x1c) 在运行时存在但 NDF 没声明；与 `IdentifyBaseProbability`(0x20) 差一个字段，别按 NDF 的 4 字段布局去推算运行时偏移（那会全错：NDF 顺序≠内存顺序）。
12. **静态重建未实机**：TimeN 单位、experienceTerm、gameMultiplier、有效距离定义都还有缺口；别把 §3 当已实测。

---

## 7. 实验规格（全部 `not_run`，lead 统一通道执行）

> 所有实验都从 T-34 的三连克隆开始（§5.3），每次只改一个字段；对照用未改 T-34 / 同图另一辆；观察目标为“被发现后多久出现具体型号名”。要记录基线（原版）耗时。

| ID | 改什么 | 怎么测 | 静态预测 / 判读 |
|---|---|---|---|
| **VDR-T1** | `IdentifyBaseProbability` 0.1333 / 0.0002 / 0.00005 / 0 | 三连克隆；用 ShortDistanceModifier=1.0 或短距带让正常分支 chance≈1；看 0.00005 与 0 是否永不识别 | 静态：≥1e-4 正常路径（快），<1e-4 走 bypass → chance=0、random=1.0 → 永败。若 0 也能识别则 §3.4 的 bypass 解读错 |
| **VDR-T2** | MediumDistanceModifier 0.1→0；ShortDistanceModifier 1.0→0 | 目标放 30%（中带）与 7%（短带）；各≥10 次 | 静态：中带变慢（失去 +0.1），短带不变；若短距提前判定成立，7% 处两臂都很快（改测 11–15% 看边界） |
| **VDR-T3** | IdentifyAgainLessThanTime1Modifier 0.3→0；Time1 10→1；Time2 20→60 | 先认出目标 → 断视线 N=0/5/15/40s → 重新看见，记重认耗时 | 静态：t<Time1 才拿 0.3；改 0 变慢；Time1→1 关掉 >1s 的窗口；Time2→60 把 20–60s 档从 0.1 升到 0.2。无变化→Time 不是秒或 t 定义不同 |
| **VDR-T4** | MovingTargetModifier 0.05→0.5 / →0 | 静止 vs 行驶目标（观察者静止/移动两种对照），~30% 距离 | 静态：只移动靶变快（+0.05→+0.5），静止不变；观察者移动不影响。若只跟观察者有关，改写“目标移动测试”的主语 |
| **VDR-T5** | SeveralIdentifyModifier 0.05→0.5 / →0 | 30% 距离，同目标，≥15 次，看长尾 | 静态：每次尝试累积；改大压缩长尾，改 0 拉长。注意 a5 计数与本地循环计数不同（§2.3） |
| **VDR-T6** | 隐藏 LongDistanceModifier 0→0.5（WSD/二进制层） | 先 WSD 内联一个带 LongDistanceModifier 的 descriptor，看工具链接受/丢弃/报错；如能写入，看 >50% 距识别变化 | 预期 NDF 载入器忽略/报错（类未声明）；若能生效，远距带 +0.5。不能写→记录该字段仅运行内存可改 |
| **VDR-T7** | ShortDistancePercent 0.1→0.5；Short=0.5+base=0 组合 | 目标 7% 与 30%；观察是否发现即出型号 | 静态（0xCAE01F 提前判定）：0.5 时 7% 与 30% 都立刻认出；base=0+Short=0.5 时 30% 也立刻认出（提前判定在 base 门限之前）。若 base=0 永不识别 → 提前判定不是“识别成功” |
| **VDR-T8** | 缺 base 组（#55653 等）补 IdentifyBaseProbability 0.3；#47333 rm-prop base 对照 | 看货运直升机/FOB/FakeTarget 原版是否永不显示型号；补 base 是否恢复 | 静态：缺字段→构造器 0→bypass→不识别；补 base 恢复；rm-prop 后永不识别。若原版缺 base 仍能认出→载入器有别的缺省填充 |

（建议优先 VDR-T1、VDR-T2、VDR-T7：它们验证本轮最关键的三条静态发现——bypass 语义、距离带归属、短距提前判定。）

---

## 8. 未知项 / 待验证

1. **experienceTerm**：0xCBFA60 的 extraTerm = 通过全局 `[0x203689C]` 查找并取 `[obj+0x58]`，查找失败=0；是不是 Toolkit 的 experienceTerm（老兵/经验？）未证。
2. **有效距离定义**：`a3/a4²` 与 Percent² 比较；a3、a4 由 0xCADEA0 本地构造（有一个来自调用返回值）。哪个是距离²、哪个是有效距离（PorteeIdentification？PorteeVision？DetectionTBA？SpecializedDetections？）未回溯。Toolkit 只说 “effective range”。
3. **TimeN 量纲**：10/20/30；t=a6−a7 来自两个 float；推测秒。VDR-T3。
4. **gameMultiplier ↔ #59027**：a8=state[0x90]；未追到它由 6 个字段算出；WhileMoving 三字段何时启用/插值式未知（属 #59027 档案）。
5. **0xCADEA0 的原地重掷**：上限 [esi+0x98]；`TimeBetweenEachIdentifyRoll` 在哪限速没追到。
6. **a5 计数口径**：[esi+0x94]（传入的 uint16） vs [esi+0x96]（本地循环计数）不同；哪个才对应 Toolkit 的 previousAttempts 未证。
7. **短距提前判定是否=直接识别**（VDR-T7）。若成立，短带内 ShortDistanceModifier 会被绕过。
8. **LongDistanceModifier 能否数据层加回**（VDR-T6）。
9. **缺 Time 的 3 条 rule（26 单位）**：runtime=0 时是立刻重试还是禁用，未知。
10. **spot 通道**：rule 隐藏的 TimeBetweenEachSpotRoll/SpotBaseProbability、函数 0xCADCD0 是否仍在用；本表字段是否也参与 spot，未逐条确认。
11. **所有静态结论都未实机**；最终以 lead 的统一测试通道为准。

---

## 9. 证据与来源

### 9.1 数据（✅ 本轮重算）

- `data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性）：类 1 实例 #59026；12 属性 12/12 填充（全 Float32，无出边）；#59026 的 12 值见 §2.1；入边 27 条全是 `TModernWarfareVisibilityRollRule.VisibilityRuleDescriptor`；27 个源 rule id 见 §1。
- `data/reports/schema_reference.json` → TModernWarfareVisibilityRollRuleDescriptor（objects=1，12 props）。
- 覆盖：引用父类深档 `rule_table` 求和 = 2,229 单位（T-34 的 #47333 = 232）。
- 12 个属性名在 375 类属性中只出现一次（无同名兄弟）。
- 运行时隐藏字段与 EXE 证据见 §3（本轮 %TEMP% 只读脚本）。

### 9.2 文档 / 社区

- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` §Identification rule and band tables（L59–76）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L191–204；`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd` L1067–1099（内联 12 字段表）。
- [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2；[docs/modules/04-move-sense.md](../04-move-sense.md) §TModernWarfareVisibilityRollRuleDescriptor 等；[docs/modules/00-overview.md](../00-overview.md) L41–42/56/97；[docs/modules/NEEDS_USER.md](../NEEDS_USER.md) §7；[docs/UNIT_SCHEMA.md](../../UNIT_SCHEMA.md):536；[docs/UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §1.3–1.4/§3.3/§3.6/§4.4；[docs/NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.3–1.4/§5.2。
- 同库深档：[TModernWarfareVisibilityRollRule](TModernWarfareVisibilityRollRule.md)、[TModernWarfareScannerModuleDescriptor](TModernWarfareScannerModuleDescriptor.md)、[TScannerConfigurationDescriptor](TScannerConfigurationDescriptor.md)、[TVisibilityModuleDescriptor](TVisibilityModuleDescriptor.md)。
- 公开检索：web_search 三个查询（字段名/公式）只得到无关结果，未找到比 Toolkit 更细的来源。

### 9.3 EXE（🔬 只读静态）

- `WarGame3.exe` 30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。
- RTTI：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) 8739–8742、8772–8773、8797；字符串 xref 索引 [re_xrefs.pkl](../../../archive/shelved/reverse_engineering/re_xrefs.pkl)。
- 地址清单：类名 0x19C7E60；类注册 0xCBD15F；factory 0xCC3FD0；vtable 0x19C7D80；属性注册 0xCC67B0；标签映射 0xCC68FC；识别 tick 0xCADEA0；term builder 0xCBFA60；chance 0xCC7060；bypass 0xCC70B4→0xCC717B；成功比较 0xCAE0C8；随机 0xBB58C0；短距提前判定 0xCAE01F；外层 0xDB7680/0xDB779E。

---

## 10. 一页速查

| 想做的事 | 改哪个字段 | 建议值 / 做法 |
|---|---|---|
| 让近距识别更快/更慢 | ShortDistanceModifier（+ ShortDistancePercent 提前判定） | 1.0→0.3/0；先 clone 描述符+rule+scanner |
| 让中距识别更快/更慢 | MediumDistanceModifier | 0.1→0/0.3 |
| 让远距识别有加成 | LongDistanceModifier（NDF 不可见） | 需 WSD/二进制；默认 0 |
| 加/减“刚看过再认”的红利 | IdentifyAgainLessThanTime1/2/3Modifier | 0.3/0.2/0.1；窗口由 Time1/2/3 定 |
| 扩/缩再识别时间窗口 | Time1/2/3ForAlreadyIdentifyModifier | 10/20/30（秒？）；保持升序 |
| 让移动靶更容易被认 | MovingTargetModifier | 0.05→0.5 |
| 让反复尝试更容易成功 | SeveralIdentifyModifier | 0.05→0.2 |
| 关掉某单位识别（=永不认出） | rule.IdentifyBaseProbability | 0 或 <0.0001 → bypass 永败（别当“必中”） |
| 让识别更频繁 | rule.TimeBetweenEachIdentifyRoll | 15→8（不动本表） |
