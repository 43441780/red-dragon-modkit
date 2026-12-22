# TPinnableValue · 可绑定值 / 具名局部变量声明（深度档案）

> 状态：`needs_test`（静态数据 / 文档研究完成，未进游戏） · 置信度：**确定（结构、计数、引用拓扑）** · 作者：`deep-pinnablevalue` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读解析）+ `data/reports/schema_reference.json` + `data/editor/project.json` + 仓库文档 + 社区文档。
> **没有启动游戏；下文 tests 全部是待执行规格（not_run）。**
> 配套 JSON：`data/modules/deep/TPinnableValue.json`。

---

## 0. 一句话

**Eugen::Evaluable 的具名局部变量声明**：`_ShortDatabaseName` 给变量名，`ExpectedType` 给类型（float / float3 / bool / int），可选 `InitialValue` 给常量或内嵌求值器。它在 `LocalVariables` 列表里被声明，被 `TActionCall.NamedParams` 当作值源引用——114 个实例被 **642 个对象、5,624 条边**引用，是动作/特效参数系统里高度共享的“可重绑定值源”，**不是常量类**。

- 实例 **114**（schema_reference 同）；声明属性只有 3 个：`_ShortDatabaseName` 114/114、`ExpectedType` 112/114、`InitialValue` 106/114。
- 入引用 **5,624** = LocalVariables **3,743**（descriptor 3,259 + TActionCall 482 + TSimultaneousAction 2）+ TActionCall.NamedParams **1,875** + TIntrinsicCall_2Param.Param0 **6**。
- 114/114 都有入边（无孤儿）；入度最小 2、最大 580；5 个对象各 580 条。平均 49.33 条。
- **27 个名字**；同名多对象很常见（`parWaitBetweenShot` 43 个、`parInitialSpeed` 16 个、`Radius` 11 个）。
- 被 5,624 条引用不代表 5,624 种用途：其中 **5 个 580 边的单例**（#102817/#102818/#102819/#102823/#102825）各可达 **2,194 个 TDepictionTemplate**。

---

## 1. 它做什么：引擎里的位置

RTTI 把它放在 **Evaluable** 命名空间（`archive/shelved/reverse_engineering/re_rtti.txt` L4976：`TPinnableValue@Evaluable@Eugen`），不是 Sequencing 的 action。它的直接邻居有：

- `TPinnableTypedEvaluable@Evaluable@Eugen`（L4978）
- `TPinnableTypedEvaluableRetrieveValueFromParticleSpawnContext@Evaluable@Eugen`（L4977，名字直译：从粒子生成上下文取值的可固定 typed evaluable）
- `TActionPinValue@Sequencing@Eugen`（L4979，**everything.ndfbin 里没有这个类/实例**）

所以“TPinnableValue”更准确的中文是 **具名、带类型、可重绑定的值源/局部变量**；“可固定值 / pin 值”只是 pinned 的直译，**数据里没有 isPin 字段**。本类只存声明，不存动作：

```text
TDepictionTemplate.Actions['weapon_effet_tag1','tir','1']      (T-34 #53658)
  → TCompositeHappening #59858 → TSequencingActionHappening #81182
    → TActionDescriptorLaunchEffetOnSousMobile #94119
         ├─ LocalVariables = [ #102817, #102818, #102819, #102820,
         │                     #102833, #102822, #102823, #102834, #102825 ]   ← 作用域声明
         │      每个 TPinnableValue = _ShortDatabaseName + ExpectedType + InitialValue（可省）
         │      #102820  parShotCount : float
         │        └─ InitialValue → #180 TConstantFloat = 1.0
         └─ EffetToLaunch → TActionCall #102835
                └─ NamedParams { parShotCount → & #102820,
                                  parFlyDuration → & #102819, … 13 项 }
```

**可确认的静态事实**：LocalVariables 列表里装的是 TPinnableValue 的 ObjectReference；TActionCall.NamedParams 的值也直接是它的 ObjectReference（不是字符串 key 查表）。TActionCall 被执行时按 Action 的形参去求值这些值源——这是根据字段名、`NamedParams`、RTTI（`TProperty<evector<refptr<TPinnableValue>>,TActionDescriptor>` L3747）和社区参数名推断的执行模型，**没有 exe 源码验证**。

**不是常量**：字面量在 TConstantFloat / TConstantInteger / TConstantBool 里；TPinnableValue.InitialValue 才指向它们。**不是模块**：它不出现在任何单位的 Modules 表里，只出现在动作/外观的 LocalVariables / NamedParams / 表达式里。**不只属于开火**：T-34 的 18 个可达实例里 9 个是主链开火变量，另外 9 个覆盖 tag2、tag3、受损烟、残骸/烟尘与死亡爆炸烟；全库 `TMimeticWorldDescriptor #113619` 场景链的 21 个 TActionCall 另共用 5 个变量（#113703–#113707）。

另有一条 **TIntrinsicCall_2Param.Param0 → TPinnableValue** 的入边（6 条）：6 个 `BinopCall"*"`（Intrinsic TRAN 31，名为 `ifte`）表达式把 parRadius 变量（#108475、#112713、#112714、#112731、#113278、#112728）当乘法的左操作数，乘 #109094=0.8。说明 TPinnableValue 既是 NamedParams 的值源，也能作为 Evaluable 参与嵌套表达式。

---

## 2. 声明属性（全部 3 个）

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `_ShortDatabaseName` | TableString | **114/114** | 变量名（.wsd 里冒号前的名字）；27 种 |
| `ExpectedType` | TableString | 112/114 | 期望类型：float 100 / float3 5 / bool 4 / int 3；缺 2 |
| `InitialValue` | ObjectReference | 106/114 | 初值：常量或 TIntrinsicCall_NParam；缺 8，空常量 8 |

对象形状：3 字段 106 个；2 字段（_ShortDatabaseName + ExpectedType）6 个；仅 _ShortDatabaseName 2 个（#113704/#113705）。属性顺序在数据里固定为 `_ShortDatabaseName → (InitialValue) → ExpectedType`：106 个三字段对象都是 `(name, InitialValue, ExpectedType)`，6 个两字段是 `(name, ExpectedType)`。

### 2.1 `_ShortDatabaseName`（变量名；114/114）

- **含义**：变量名 / 短数据库名。`.wsd` 导出里写作 `@object_57 parShotOnGround: bool = @object_58 TConstantBool (…)`，冒号前就是它（见 ztz99a 的 `XJU9_ZTZ_99A_CHI.unit.wsd` L375–414）。也充当“NamedParams 键 ↔ 变量名”的人工对照，但绑定本身靠对象引用。
- **典型**：27 种。
  - 多实例：`parWaitBetweenShot` 43、`parInitialSpeed` 16、`Radius` 11、`parShotCount` 6、`Density` 6、`parPower` 6、`parTerrain` 3、`Height` 3、`parShotOnGround` 2。
  - 单实例 18 种：`Par_Fumigene_Color`、`Par_Fumigene_Alpha`、`Par_Fumigene_KillSprayParticles`、`parScale`、`parVehicleWidth`、`parVehicleLength`、`parIntensite`、`parTaille`、`parColor`、`parTimeBetweenFlare`、`parSweepAngle`、`parDestination`、`parTravelDuration`、`parInitialShotDelay`、`parImpactOnGround`、`parPosition`、`parDirection`、`parRadius`。
  - 24 种是 `par*` / `Par_*` 前缀，另外 3 种是粒子几何名 `Radius` / `Height` / `Density`。
- **改法/坑**：克隆后按语义命名即可。**不要为了对齐键名去改原版**：1,875 条 `NamedParams` 值引用中有 **241 条键≠变量名**（188+20+20+11+2；见 §3.6）。同一个 LocalVariables 列表里没有重名（0 例），但跨对象重名极多——`parWaitBetweenShot` 的 43 个对象是 43 个独立变量，不能按名批量改。改名字是否影响运行时未测（数据证据指向对象引用）。

### 2.2 `ExpectedType`（期望类型；112/114）

| ExpectedType | 个数 | InitialValue 实际目标 |
|---|---:|---|
| float | 100 | TConstantFloat 86；TConstantInteger 11；无初值 3 |
| float3 | 5 | TIntrinsicCall_NParam 3；无初值 2 |
| bool | 4 | TConstantBool 3；无初值 1 |
| int | 3 | TConstantInteger 3 |
| （未写） | 2 | 无初值 2 |

- **float3 5 个**：#99988 `parInitialSpeed`、#99989 `parColor`、#102818 `parDestination`、#113706 `parRadius`、#18567 `Par_Fumigene_Color`。
- **bool 4 个**：#102817 `parShotOnGround`、#102823 `parImpactOnGround`、#112704 `parShotOnGround`、#18569 `Par_Fumigene_KillSprayParticles`。
- **int 3 个**：#102825 `parTerrain`、#112705 `parShotCount`、#112706 `parTerrain`。
- **未写 2 个**：#113704 `parPosition`、#113705 `parDirection`（场景调用变量；只有 `_ShortDatabaseName` 一个属性）。
- **改法/坑**：照原版用小写 `float` / `float3` / `bool` / `int`。**原版不是严格类型**：11 个 float PV 指向 TConstantInteger（#102822、#102840、#94124、#99986、#99987、#99991、#94191、#94192、#103332、#111315、#113703），3 个 float3 指向 TIntrinsicCall_NParam。给 #113704/#113705 补类型、或改任意 ExpectedType 的运行时后果都未测。

### 2.3 `InitialValue`（可选初值；106/114）

- **含义**：初值/默认求值器的 ObjectReference → TConstantFloat（86）、TConstantInteger（14）、TConstantBool（3）、TIntrinsicCall_NParam（3）。缺省 8 个：`#18567–#18569`（Fumigene 3 项）、`#102818 parDestination`、`#102819 parTravelDuration`、`#113704 parPosition`、`#113705 parDirection`、`#113707 parTerrain`。
- **106 条指向 79 个不同对象**（72 TConstantFloat + 3 TConstantInteger + 2 TConstantBool + 2 TIntrinsicCall_NParam）。
- **空常量（8 条）**：`TConstantInteger #160` ×6（#94191、#94192、#99991、#102822、#102840、#112706）、`TConstantBool #106674` ×1（#112704）、`TConstantFloat #194` ×1（#113305）。它们没有 `Value` 属性；可能是 0 / 0.0 / False 的省略写法（rd_mod `missile.md` 称 #160 为“缺省 float 零”），未实测。**不要给空常量补 Value。**
- **95 条具体常量 + 3 条 intrinsic**。具体值：
  - `parWaitBetweenShot` 42 个数值（0.005–15.0，另有 1 个空）——常见用量较大的值：0.6、0.2、0.1667、0.1、0.4、0.05、2.0、1.0；
  - `parInitialSpeed` 15 个数值 250 / 2750 / 12000 / 15000 / 22000 / 30000 / 36000 / 40000 / 43000 / 55000 / 100000 / 120000 / 140000 / 180000 / 300000（另有 1 个 float3 intrinsic）；
  - `Radius` 260–15600；`parShotCount` 1 / 5 / 空；`parPower` 1–5（#113703 是 int 5）；`Density` 0.1–1.0；`Height` 5200 / 13312 / 26000。
- **3 个 intrinsic**：
  - #99988 `parInitialSpeed` → #106161，TIntrinsicCall_NParam，Params=[#160,#160,#160] → (0,0,0)；
  - #99989 `parColor` → #106162，Params=[#102,#102,#102] → (1,1,1)；
  - #113706 `parRadius` → #106161（与 #99988 共用对象）；
  - 两者 `Intrinsic` 都是 TRAN[182] **`FX_Binder_Deplacement_Roues`**（名字是“车轮位移”绑定器，却在这里作为 flare 的速度/颜色和场景半径的向量求值器；未测）。
- **改法**：clone PV + clone/新建常量或 intrinsic，再改 clone.InitialValue。**不要就地改共享初值目标**（见 §2.4）。缺少 InitialValue 的变量是运行时填，别硬塞常量。

### 2.4 初值目标共享（改一个常量会波及多少 PV）

| InitialValue 目标 | 值 | 使用它的 PV（名） |
|---|---:|---|
| #102 TConstantInteger | 1 | #94124 parScale、#99986 parIntensite、#99987 parTaille、#102825 parTerrain、#103332 parShotCount、#112705 parShotCount |
| #160 TConstantInteger | 空 | #94191 parVehicleWidth、#94192 parVehicleLength、#99991 parSweepAngle、#102822 parInitialShotDelay、#102840 parShotCount、#112706 parTerrain |
| #180 TConstantFloat | 1.0 | #102820 parShotCount、#102833 parWaitBetweenShot、#112700 Density、#112724 parPower |
| #106163 TConstantFloat | 0.5 | #99990 parTimeBetweenFlare、#103926 parWaitBetweenShot、#108477 Density |
| #106709 TConstantFloat | 5.0 | #102895 parWaitBetweenShot、#111229 parShotCount、#112717 parPower |
| #184 TConstantInteger | 5 | #111315 parShotCount、#113703 parPower |
| #103334 TConstantFloat | 3.0 | #103212 parWaitBetweenShot、#112709 parPower |
| #103335 TConstantBool | True | #102817 parShotOnGround、#102823 parImpactOnGround |
| #103460 TConstantFloat | 2.0 | #103179 parWaitBetweenShot、#112712 parPower |
| #106161 TIntrinsicCall_NParam | (0,0,0) | #99988 parInitialSpeed、#113706 parRadius |
| #106372 TConstantFloat | 4.0 | #102918 parWaitBetweenShot、#112703 parPower |
| #108782 TConstantFloat | 0.1 | #103403 parWaitBetweenShot、#111895 Density |
| #108790 TConstantFloat | 0.6 | #103422 parWaitBetweenShot、#112721 Density |
| #109094 TConstantFloat | 0.8 | #104671 parWaitBetweenShot、#112732 Density（也是 6 个 TIntrinsicCall_2Param.Param1 的值） |
| #111221 TConstantFloat | 5200 | #108476 **Height**、#112728 **Radius**（跨参数名！） |

> 注意 #111221：同一个“5200”常量既被 Height 又被 Radius 当初值；这不是同一个语义参数，但对象被复用了。

---

## 3. 数据全景（114 个实例，2026-12-21 只读重算）

### 3.1 填充与形状

- `class_id=61`；对象数 **114**；声明属性 3 个（pids 341 / 342 / 1305）。与 `schema_reference.json` 的 used 计数 114 / 112 / 106 完全一致。
- 形状：3 属性 106 个；2 属性 6 个（#18567–#18569、#102818、#102819、#113707）；1 属性 2 个（#113704、#113705）。
- 对象中出现的全部属性都在 schema 声明里（无未声明属性）。

### 3.2 名字分布

27 种 —— 完整 27 行表见附录 B。Top：`parWaitBetweenShot` 43、`parInitialSpeed` 16、`Radius` 11、`parShotCount` 6、`Density` 6、`parPower` 6、`parTerrain` 3、`Height` 3、`parShotOnGround` 2。其余 18 种各 1。所有名称不重复、且都非空。

### 3.3 入引用（5,624 条）——按来源类.字段

| 来源类.字段 | 条数 | 不同 PV | 不同源对象 |
|---|---:|---:|---:|
| `TActionDescriptorLaunchEffetOnSousMobile.LocalVariables` | **3,259** | 74 | 383 |
| `TActionCall.NamedParams`（值引用） | **1,875** | 111 | 252 |
| `TActionCall.LocalVariables` | **482** | 55 | 90 |
| `TIntrinsicCall_2Param.Param0` | **6** | 6 | 6 |
| `TSimultaneousAction.LocalVariables` | **2** | 2 | 1（#89561） |
| **合计** | **5,624** | **114（并集）** | **642（并集）** |

- 642 = 383 descriptor + 252 TActionCall（含 NamedParams/LocalVariables 的并集）+ 1 TSimultaneousAction + 6 TIntrinsicCall_2Param。
- 只被 NamedParams 以外的引用也全部有线：直接出现在 NamedParams 的 PV 有 111 个；没出现在 NamedParams 的 3 个是 #112731 `Radius`、#99989 `parColor`、#113278 `Radius`，它们仍被 LocalVariables 引用（#99989 为 2 条 descriptor.LocalVariables；两个 Radius 各 1 条 TActionCall.LocalVariables + 1 条 TIntrinsicCall_2Param.Param0）。**全 114 个至少 2 条入边，无孤儿。**
- `TActionCall.NamedParams` 的 1,875 条值引用全部是 TPinnableValue（占 NamedParams 全部 2,766 项值的 67.8%）；另 891 项是直接常量/表达式。
- TIntrinsic 的 6 个来源对象是 #108478、#112727、#112729、#112733、#113280、#113292；每个都是 `_ShortDatabaseName='BinopCall"*"'`、`Intrinsic=TRAN[31] ifte`、Param1=#109094(0.8)，Param0 是 6 个 Radius PV。
- TSimultaneousAction 只来自 #89561：`LocalVariables[0]=#94191 parVehicleWidth`、`[1]=#94192 parVehicleLength`；这两者又被它的子 descriptor 的 TActionCall 使用（跨层作用域）。
- 入度分布（按边数）：**2–580**，均值 49.33。`580×5`、`512×1`、`290×1`、`223×1`、`216×1`、`124×1`、`116×1`、`74×1`、`70×1`、`59×1`、`56×1`、`45×1`、`42×6`、`34×1`、`33×1`、`30×1`、`28×1`、`26×3`、`25×1`、`24×1`、`16×1`、`14×4`、`12×2`、`11×1`、`10×7`、`9×2`、`8×4`、`7×5`、`6×5`、`5×6`、`4×6`、`3×9`、`2×31`。≥100 条的 11 个 PV。

### 3.4 共享排行（Top 22，按入边）

`DLV` = TActionDescriptorLaunchEffetOnSousMobile.LocalVariables；`CLV` = TActionCall.LocalVariables；`NP` = TActionCall.NamedParams；`模板` = 可达的 TDepictionTemplate 数（反向 BFS，见 3.5）。

| PV | 名字 | 初值 | 入边 | DLV | CLV | NP | 模板 |
|---:|---|---|---:|---:|---:|---:|---:|
| #102817 | `parShotOnGround` | bool True | 580 | 358 | 34 | 188 | 2194 |
| #102818 | `parDestination` | float3 —（无） | 580 | 358 | 34 | 188 | 2194 |
| #102819 | `parTravelDuration` | float —（无） | 580 | 358 | 34 | 188 | 2194 |
| #102823 | `parImpactOnGround` | bool True | 580 | 358 | 34 | 188 | 2194 |
| #102825 | `parTerrain` | int 1 | 580 | 358 | 34 | 188 | 2194 |
| #102822 | `parInitialShotDelay` | float 空 int #160 | 512 | 358 | 0 | 154 | 2149 |
| #102820 | `parShotCount` | float 1.0 | 290 | 190 | 0 | 100 | 1340 |
| #102834 | `parInitialSpeed` | float 180000 | 223 | 164 | 1 | 58 | 1828 |
| #102840 | `parShotCount` | float 空 int #160 | 216 | 161 | 4 | 51 | 1201 |
| #102824 | `parInitialSpeed` | float 55000 | 124 | 96 | 0 | 28 | 130 |
| #102841 | `parWaitBetweenShot` | float 0.2 | 116 | 44 | 31 | 41 | 877 |
| #103332 | `parShotCount` | float int 1 | 74 | 0 | 37 | 37 | 292 |
| #105911 | `parWaitBetweenShot` | float 0.1667 | 70 | 35 | 3 | 32 | 804 |
| #103422 | `parWaitBetweenShot` | float 0.6 | 59 | 48 | 1 | 10 | 39 |
| #102902 | `parInitialSpeed` | float 140000 | 56 | 32 | 0 | 24 | 459 |
| #102833 | `parWaitBetweenShot` | float 1.0 | 45 | 17 | 9 | 19 | 770 |
| #106673 | `parInitialSpeed` | float 30000 | 42 | 0 | 21 | 21 | 92 |
| #113703 | `parPower` | float int 5 | 42 | 0 | 21 | 21 | 0 |
| #113704 | `parPosition` | 无类型/无初值 | 42 | 0 | 21 | 21 | 0 |
| #113705 | `parDirection` | 无类型/无初值 | 42 | 0 | 21 | 21 | 0 |
| #113706 | `parRadius` | float3 intrinsic (0,0,0) | 42 | 0 | 21 | 21 | 0 |
| #113707 | `parTerrain` | float 无初值 | 42 | 0 | 21 | 21 | 0 |

> 其余 8 条边（Param0 6 + TSimultaneous 2）都不在 Top 22：受影响的 PV 是 #108475、#112713、#112714、#112731、#113278、#112728（Radius）与 #94191、#94192（parVehicleWidth/Length）。完整 114 行见附录 A。

### 3.5 模板层可达性（反向 BFS 至 TDepictionTemplate，5,175 个）

- 桶：0 个 **7**、1 个 22、2–5 个 16、6–20 个 15、21–100 个 20、101–500 个 20、>500 个 14。**≥1000 个的 10 个**。
- 最高：`#102817/#102818/#102819/#102823/#102825` 各 **2,194**；#102822 **2,149**；#94124 **1,833**；#102834 **1,828**；#102820 **1,340**；#102840 **1,201**；#102841 877；#105911 804；#111229 786；#102833 770。
- **7 个无模板可达**：
  - 5 个场景变量 **#113703–#113707**：`TMimeticWorldDescriptor #113619 → TImpactHappening #113623 → TCompositeHappening #113622 → TSequencingActionHappening #113630` 下的 21 个 TActionCall；每个 PV 42 条边 = 21 条 LocalVariables + 21 条 NamedParams。它们的 `parPower=int 5`、`parPosition` (无类型/初值)、`parDirection` (无类型/初值)、`parRadius` (float3→intrinsic #106161)、`parTerrain` (float，无初值)。
  - 2 个 **#113318**（parInitialSpeed 12000）、**#113324**（parInitialSpeed 15000）：只被 13 个无父 `TCompositeHappening` 根下的 descriptor / TActionCall 使用（7 条和 6 条 descriptor.LocalVariables）。
- 解释：一个 PV 可以有入边却没有任何 TDepictionTemplate 祖先（场景调用、孤立链）。**不要把“模板不可达”当成“对象无引用”。**

### 3.6 键名 ≠ 变量名（NamedParams 值引用的全量对照）

| NamedParams 键 | PV `_ShortDatabaseName` | 条数（1,875 条中） |
|---|---|---:|
| `parFlyDuration` | `parTravelDuration` | 188 |
| `parHeight` | `Height` | 20 |
| `parDensity` | `Density` | 20 |
| `parRadius` | `Radius` | 11 |
| `parScaleFactor` | `parScale` | 2 |
| 同名（其余） | — | **1,634** |
| 不同名合计 | — | **241** |

- 绑定看的是 `NamedParams` 值里的 **ObjectReference**；名字可以不同而原版正常工作。**不要把变量名/键名“修正”为相同**（未实测，且会改原版数据）。这是 TActionCall 深档的同一结论，本档案逐条复算。
- **口径提醒**：旧 `TActionCall` 深档写“5 组、309 次错位”；188+20+20+11+2 = **241**，不是 309。旧 `TActionDescriptorLaunchEffetOnSousMobile` 深档的 358+1=359 是**按 descriptor 计数**的口径（同一个被多个 descriptor 共用的 TActionCall 会被重复计），与对象级 241 不矛盾。
- 键名与变量名“应否相等”的新变量写法：目标 Action 的形参名决定键；变量名可以沿用目标参数的惯例。例如 #102835 的 `parFlyDuration` 键指向 `parTravelDuration`。如果拿不准，从同 Action 的其他调用抄 13 行键表（#102835 / #104752 均有 13 项）。

### 3.7 空初值、缺初值、空类型速查

| 状况 | 对象 / PV | 备注 |
|---|---|---|
| 缺 InitialValue（8 个） | #18567、#18568、#18569、#102818、#102819、#113704、#113705、#113707 | 运行时填；包含 parDestination/parTravelDuration/parPosition/parDirection/Fumigene 三项/场景 parTerrain |
| InitialValue → 空常量（8 个） | #94191、#94192、#99991、#102822、#102840、#112706 → #160；#112704 → #106674；#113305 → #194 | 无 Value；可能为 0/0.0/False 的省略写法 |
| 缺 ExpectedType（2 个） | #113704、#113705 | 场景 parPosition/parDirection，只有名字 |
| float 指向 int 常量（11 个） | #94124、#94191、#94192、#99986、#99987、#99991、#102822、#102840、#103332、#111315、#113703 | 原版容忍；不要扩大 |
| float3 → intrinsic（3 个） | #99988、#99989、#113706 | TIntrinsicCall_NParam（向量三元组） |

---

## 4. T-34 实例链（逐 id）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28611
  └ Depiction → TTimelyReceiverFactoryCarrier #41578
    └ DepictionTemplate → TDepictionTemplate #53658
      ├ Actions[weapon_effet_tag1,tir,1] → TCompositeHappening #59858
      │    └ [0] TSequencingActionHappening #81182 → TActionDescriptorLaunchEffetOnSousMobile #94119
      │          LocalVariables = 9 个 PV [#102817, #102818, #102819, #102820,
      │                                  #102833, #102822, #102823, #102834, #102825]
      │          EffetToLaunch → TActionCall #102835
      │            NamedParams 13 项：9 个 PV + parPower #103460 / parTirPhysic、parTirTendu #103335 /
      │                              parFluidFriction #103336
      ├ Actions[weapon_effet_tag2,tir,1] → #59859 → #81760 → #94674 → TActionCall #103352
      ├ Actions[weapon_effet_tag3,tir_c,1] → #59002 → TFiringHappening #81184 → #94121 → TActionCall #102842
      ├ Fx_Cadavre_OnCrash → #59003 → #81186（自带 #94124）; Stress_*/fx_deplacement → #81187/#81189–#81192/#94149/#94150
      └ DeathExplosionAmmo #20901 → TAmmunition.FireDescriptor #34434
           ├ ApparenceModel #47340 → … → TActionCall #102856（自带 #108475–#108477）
           └ FireModuleDescriptor #47339 → SmokeDescriptor #59029 → … → TActionCall #111217（#108475/#111894/#111895）
```

T-34 可达对象 **295** 个、其中 **18 个 TPinnableValue**（旧浅档只列了 #94119 的 9 个，这里补齐）：

| 分支 | PV | 名字 | ExpectedType | InitialValue | 入边 | 模板 |
|---|---|---:|---|---|---:|---:|
| 主链 #94119 | #102817 | parShotOnGround | bool | TConstantBool True #103335 | 580 | 2194 |
| 主链 #94119 | #102818 | parDestination | float3 | —（无） | 580 | 2194 |
| 主链 #94119 | #102819 | parTravelDuration | float | —（无） | 580 | 2194 |
| 主链 #94119 | #102820 | parShotCount | float | TConstantFloat 1.0 #180 | 290 | 1340 |
| 主链 #94119 | #102833 | parWaitBetweenShot | float | TConstantFloat 1.0 #180 | 45 | 770 |
| 主链 #94119 | #102822 | parInitialShotDelay | float | 空 TConstantInteger #160 | 512 | 2149 |
| 主链 #94119 | #102823 | parImpactOnGround | bool | TConstantBool True #103335 | 580 | 2194 |
| 主链 #94119 | #102834 | parInitialSpeed | float | TConstantFloat 180000 #108466 | 223 | 1828 |
| 主链 #94119 | #102825 | parTerrain | int | TConstantInteger 1 #102 | 580 | 2194 |
| tag2 #94674 | #102902 | parInitialSpeed | float | TConstantFloat 140000 #108506 | 56 | 459 |
| tag3 #94121 | #102840 | parShotCount | float | 空 TConstantInteger #160 | 216 | 1201 |
| tag3 #94121 | #102841 | parWaitBetweenShot | float | TConstantFloat 0.2 #106698 | 116 | 877 |
| stress #81187/#81189–#81192 | #94124 | parScale | float | TConstantInteger 1 #102 | 26 | 1833 |
| 爆烟 #102856 | #108475 | Radius | float | TConstantFloat 2600 #111220 | 8 | 5 |
| 爆烟 #102856 | #108476 | Height | float | TConstantFloat 5200 #111221 | 12 | 6 |
| 爆烟 #102856 | #108477 | Density | float | TConstantFloat 0.5 #106163 | 14 | 7 |
| 爆烟 #111217 | #111894 | Height | float | TConstantFloat 13312 #112324 | 26 | 13 |
| 爆烟 #111217 | #111895 | Density | float | TConstantFloat 0.1 #108782 | 10 | 5 |

补充：`#108475` 同时被 #102856 与 #111217 两个 TActionCall 的 LocalVariables 引用；#111217 的 NamedParams 里 `parRadius` 直接指向 #108475，而 #102856 的 `parRadius` 指向表达式 #108478（Param0=#108475）。T-34 的烟效实际上从 `DeathExplosionAmmo` 的 `FireDescriptor` 单位（#34434）再分叉到两条 ApparenceModel 模板。

### #102835 的 13 项 NamedParams（T-34 tag1 的“读法”）

| 键 | 值源 | 说明 |
|---|---|---|
| parPower | #103460 TConstantFloat | 2.0（直接常量，不在 PV） |
| parShotOnGround | #102817 TPinnableValue | bool，True |
| parDestination | #102818 TPinnableValue | float3，无初值 |
| parTirPhysic | #103335 TConstantBool | True |
| parTirTendu | #103335（同一个） | True |
| parFluidFriction | #103336 TConstantFloat | 0.01（直接常量） |
| parInitialSpeed | #102834 TPinnableValue | float，180000 |
| parFlyDuration | #102819 TPinnableValue | **变量名是 parTravelDuration**（键名不同） |
| parShotCount | #102820 TPinnableValue | float，1.0（与 #102833 初值共用 #180） |
| parWaitBetweenShot | #102833 TPinnableValue | float，1.0 |
| parInitialShotDelay | #102822 TPinnableValue | float，初值空 #160 |
| parImpactOnGround | #102823 TPinnableValue | bool，True |
| parTerrain | #102825 TPinnableValue | int，1 |

- **tag2 #94674** 的 LocalVariables 与 #94119 相同，只把第 9 个 `parInitialSpeed` 换成 #102902（140000）；其 TActionCall #103352 的 `parInitialSpeed` 指向 #102902。
- **tag3 #94121** 的 LocalVariables 改为 #102840（parShotCount，空 #160）与 #102841（parWaitBetweenShot，0.2），对应 TActionCall #102842；其余沿用 #102817/#102818/#102819/#102822/#102823/#102825/#102834。
- **stress/cadaver**：#81187（Fx_Cadavre_Fire，#94125 Action=Value，NamedParams 键 parScaleFactor）、#81189–#81192（Stress_1/2，#94126/#94127），5 个 descriptor 的 LocalVariables 都是 [#94124 parScale]；#81186（#59003→…）也自带 [#94124] 且 NamedParams parScaleFactor→#94124。
- **#94149/#94150**（fx_deplacement，Fx_Fumee_Chenille_G1/D1 → #102863）**没有** LocalVariables，不贡献 PV。
- **当前 `data/editor/project.json`（206 模块）导入的 13 个 PV**：tpinnablevalue_102817、102818、102819、102820、102833、102822、102823、102834、102825、102902、102840、102841、94124。**缺 5 个烟效变量**（108475/108476/108477/111894/111895）。13 个 PV 全部属于 T-34 可达的 18 个之内。

---

## 5. 怎么用 / 怎么改（推荐顺序）

1. **读**：`python core\unit_editor.py list --modules --class TPinnableValue`（当前 13 个）；`show tpinnablevalue_102820` 看三字段。`/unit` 对象页是 T-34 → ApparenceModel → Depiction → DepictionTemplate → Actions → happenings → descriptor #94119 → LocalVariables → PV。
2. **定位作用域**：T-34 tag1 的 9 个变量在 **#94119** 的 LocalVariables，不在 #102835 自己身上（#102835.LocalVariables 不存在）。变量可以被 descriptor、TActionCall 自己、或父 TSimultaneousAction（#89561 的 #94191/#94192）声明；只查一层会漏。
3. **隔离**：先 clone 整条 T-34 链：template #53658 → comp #59858 → seq #81182 → descriptor #94119 → TActionCall #102835 → 9 个 PV → 5 个不同初值常量（#103335、#180、#160、#108466、#102）；然后逐层把指针改到 clone（happening 的 SubHappenings、ActionDescriptor、EffetToLaunch、LocalVariables 列表、NamedParams 的值与键）。`clone-module` 只浅拷贝本模块 props，**引用者仍共享**；`core/deep_clone.py` 的 CLONE_CLASSES 不含 TPinnableValue/TActionCall/TConstant*。
4. **只改某个参数的默认值**（如 parShotCount 1.0→3.0）：
   - 新建常量：`python core\unit_editor.py new-module TConstantFloat --id cf_shot3 --prop Value=3.0`；
   - clone PV：`clone-module tpinnablevalue_102820 --id pv_shot3`；
   - `set pv_shot3 InitialValue @cf_shot3`；
   - 在 clone descriptor 的 LocalVariables 列表里把 `tpinnablevalue_102820` 换成 `pv_shot3`（整列表 `refs:`/`json:` 写回）；
   - 在 clone TActionCall 的 NamedParams 里把 `parShotCount` 的值改为 @pv_shot3（MapList 整表 `json:{"$map":[["$str":...]]}` 或改 project.json）。
   - 若数值目标常量本身也共享（#180 被 4 个 PV），必须新建常量或 clone 之后再改。
5. **新增变量**：
   - `python core\unit_editor.py new-module TPinnableValue --id pv_x --prop _ShortDatabaseName=str:parX --prop ExpectedType=str:float --prop InitialValue=@cf_x`（InitialValue 可省；_ShortDatabaseName 必须给）；
   - 加到目标层的 LocalVariables 列表（`refs:...,pv_x` 或 json 整表）；
   - 在目标 TActionCall.NamedParams 增加一行 `(key, @pv_x)`；**key = 目标 Action 的形参名**，不必等于 `_ShortDatabaseName`；
   - 若目标 Action 是 13 参开火模板，可从 #102835 抄键表（见 §4）；如果 A 有 13 参但 B 不是，要按 A 现有键表。
6. **改初值类型/缺省**：不要“修”原版里 float←TConstantInteger、空常量 #160、无 ExpectedType 的 #113704/#113705 等现象；它们原版如此。新数据保持类型一致；实验走统一测试通道。
7. **验证**：`python core\unit_editor.py check`（当前项目 0 errors / 2 warnings）；语义测试用 §9 的规格，由 lead 统一执行。本档案**未**进游戏、**未**写回 NDF、**未**改 `data/editor/project.json`。

---

## 6. 坑（浓缩版）

1. **共享比你以为的重**：5 个 PV 各 580 条入边并可达 2,194 个模板；#102822 512 条；#94124 1,833 模板。只改一个字段可能改到上百个单位/上千模板。改前整链 clone。
2. **初值对象也共享**：#102 被 6 个 PV 用，#160 被 6 个，#180 被 4 个；#111221=5200 同时被 Height 与 Radius 用。改常量之前先 clone/新建。
3. **键≠变量名不是 bug**：241 条 NamedParams 边键名与变量名不同，原版正常。不要“修正”。旧 TActionCall 深档的 309 是算术笔误，逐项为 241。
4. **“3 个未用”仅指未直接出现在 NamedParams**：全 114 个都有 ≥2 条入边，无孤儿；别删 #112731/#99989/#113278。
5. **缺 InitialValue 与空常量不同**：8 个缺初值（运行时填）、8 个指向空常量（可能 0/0.0/False 的省略写法）。别给它们随便补值。
6. **ExpectedType 原版不严格**：11 个 float→int 常量、3 个 float3→intrinsic；还有 2 个没类型。不要扩大这种不一致。
7. **Intrinsic 不是常量**：3 个 float3 PV 指向 TIntrinsicCall_NParam #106161/#106162（FX_Binder_Deplacement_Roues，3 个整型参数 → 向量），不能换成标量常量。
8. **作用域由容器决定**：descriptor.LocalVariables、TActionCall.LocalVariables、TSimultaneousAction.LocalVariables 三种；一个 PV 可以是多个容器的成员（3 个角色都有）。只删一处引用不清空它。
9. **T-34 的 9 个主变量不在 #102835 的 LocalVariables**（该字段没写），在 #94119；tag2 #94674 用 #102902 换 #102834，tag3 #94121 用 #102840/#102841 换 #102820/#102833；不要 copy 错 9 元组。
10. **T-34 可达 18 个 PV，不是 9 个**；当前 project.json 只有 13 个（缺 5 个烟效变量）。烟效变量在 DeathExplosionAmmo #20901 → FireDescriptor #34434 的两条外观链里，不在主模板 #53658。
11. **7 个 PV 无模板可达**（5 个 TMimeticWorld 场景 #113703–#113707；2 个孤儿 #113318/#113324），不能用“被 TDepictionTemplate 引用”判断对象是否有效。
12. **同一名字的多个 PV 是不同对象**：parWaitBetweenShot 43 个、parInitialSpeed 16 个、parShotCount 6 个（其中 1 个 ExpectedType=int）；不能按名字批量改。
13. **isPin 不存在**：schema 只有 3 个字段；STRINGS 无 isPin；RTTI 虽有 TActionPinValue，但 everything 没有该类/实例。
14. **NamedParams / LocalVariables 要整值写回**：MapList/List 不能在 `unit_editor set` 里只改单键/单项。NamedParams 键值要用 `json:{"$map":[[{"$str":"parShotCount"},{"$ref":"pv_shot3"}],...]}`（实际 JSON 转义时注意 PowerShell 单引号）或直接改 project.json。
15. **编辑器 clone-module 是浅拷贝**；`deep_clone.py` 不覆盖 CLONE_CLASSES 外的这个类。要克隆外观动作链得自己逐层 clone/repoint。

---

## 7. 数据证据（关键计数）

- 对象 114；声明 3 属性；填充 114 / 112 / 106；形状 3 字段 106、2 字段 6、1 字段 2；属性顺序固定，无未声明属性。
- 27 名；全部有值；Top：43/16/11/6/6/6/3/3/2；其余 18 名单例（各 1）。
- ExpectedType：float 100、float3 5、bool 4、int 3、缺 2。InitialValue：TConstantFloat 86、TConstantInteger 14、TConstantBool 3、TIntrinsicCall_NParam 3、缺 8；其中空常量 8 条。106 条指向 79 个不同对象。
- 5,624 入边 = 3,259（descriptor.LocalVariables / 383 源 / 74 目标）+ 1,875（TActionCall.NamedParams / 252 / 111）+ 482（TActionCall.LocalVariables / 90 / 55）+ 6（TIntrinsicCall_2Param.Param0 / 6 / 6）+ 2（TSimultaneousAction.LocalVariables / 1 / 2）。源对象并集 642；目标并集 114。
- 全图对象引用边 385,763 条；指向 TPinnableValue 的 5,624 条。
- 入度 2–580，均值 49.33；最高 5 个 580；≥100 的 11 个。
- 模板：可达 0 个的 7、1 个 22、2–5 个 16、6–20 个 15、21–100 个 20、101–500 个 20、>500 个 14；≥1000 的 10 个；最高 2,194×5。
- NamedParams 键≠变量名 241（188/20/20/11/2），同 1,634；旧文档 309 为笔误。
- T-34：295 对象可达、18 PV；主链 9（#94119.LocalVariables：#102817/#102818/#102819/#102820/#102833/#102822/#102823/#102834/#102825）、tag2 + #102902、tag3 #102840/#102841、#94124、#108475–#108477、#111894/#111895；project.json 13 个。
- RTTI 行：4976–4979（TPinnableValue、TPinnableTypedEvaluable...、TPinnableTypedEvaluableRetrieveValueFromParticleSpawnContext、TActionPinValue）；3714–3748（evector<refptr<TPinnableValue>> 作为 TActionDescriptor 的属性模板）；4996（TPropertyFastAndDumbReadWriteField<refptr<TPinnableValue>>）。
- 社区参数文档：`effects.md` L53–61（parPower/parShotCount/parWaitBetweenShot/parInitialShotDelay/parFluidFriction/parTirPhysic/parTirTendu 编辑器释义）；`values-and-ownership.md` L30–34（Unset 与 zero/false 不同）；`visuals.md` 无 PV；rd_mod `missile.md` L576–583（#160 缺省零）。

---

## 8. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）；`data/reports/schema_reference.json` TPinnableValue 条目（L5280–5329）。
- `data/ndf/everything.ndfbin`（2026-12-21 只读全量解析：126,019 对象 / 375 类）；`data/reports/schema_classes.json`；`data/editor/project.json`（206 模块，13 个 PV）。
- `docs/modules/03-visual.md` L19、L22–46（T-34 链）、L231–245（TPinnableValue 浅档）；`docs/modules/00-overview.md` L55、L69。
- 同级深档：`docs/modules/deep/TActionCall.json` / `.md`；`docs/modules/deep/TActionDescriptorLaunchEffetOnSousMobile.json` / `.md`（74 个 PV / 3,259 条 / 作用域 / 358×parFlyDuration）；`TSequencingActionHappening.md`；`TFlareModuleDescriptor_MW.md`（#99986–#99991 的初值）。
- `docs/SCRIPTING.md` §2.1–2.3（L178–264：动作图、campdyn_debug 的 TPinnableValue 示例——文档称 ×8，列 #65–#69/#71/#72 共 7 个；key 来自 _ShortDatabaseName）；`docs/SCRIPT_DSL.md`（grep：无 Pinnable/LocalVariables 条目）。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7 L355–391；`docs/UNIT_SCHEMA.md` L329；`docs/NDF_DATA_GRAMMAR.md`（grep 无 TPinnableValue 条目）。
- **社区/归档**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md` L53–61；`parameters/values-and-ownership.md` L30–34；`parameters/visuals.md`（无 PV 条目）；`tutorials/weapons/weapon-editor.md` §1/§5；发布 URL：<https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/effects/>。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L373–430（PV 的 `.wsd` 序列化：名字/类型/初值、无值行、空常量、&object_58 复用）。
- `archive/research/rd_mod-src/missile.md` L576–583（#160 空常量=缺省 float 零；MaxDuration 是特效生命周期）；`archive/research/rd_mod-src/development/docs/*.md` 全 grep 无 TPinnableValue 词条。
- `archive/shelved/reverse_engineering/re_rtti.txt` L3714–3748、L4976–4979、L4996（类、TProperty、Evaluable 邻居、TActionPinValue）；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md` L275、`archive/shelved/docs/COMPONENT_AUDIT.md` L191（旧 schema 审计：114 / 3 字段 / 可共享）。
- `core/unit_editor.py` L33–70、L119–121、L143–145（clone-module/set 的浅拷贝、取值语法）；`core/unit_model.py` L95–102（clone_module 仅 json deepcopy 本对象）；`core/deep_clone.py` L19–32（CLONE_CLASSES 不含本类）。
- `archive/shelved/bigmek_data/schema/Unit_T80_full.json`、`Unit_T80U_full.json`（另一些有/无单位路径的 TPinnableValue 路径统计，仅作交叉参考）。
- **网络检索**（2026-12-21）：`"TPinnableValue" Wargame Red Dragon`、`"TPinnableValue" Eugen NDF`、`"PinnableValue" Wargame Red Dragon modding`、`"parWaitBetweenShot" "parShotCount" Wargame Red Dragon`、`"TActionPinValue" Eugen` —— 没有字段级相关结果；只出现一般 WGRD 数据/工具页（ResidentMario/wargame、ev1313/wgrd-cons-tools 等）。**有效语义旁证只来自仓库内归档的 WGRD-Mod-Toolkit / rd_mod 文档与 .wsd。**
- 旧 `archive/` 的 `docs/COMPONENT_AUDIT.md`/`UNIT_PROPERTY_SCHEMA.md` 仅用于交叉核对数量，未作为语义来源。

---

## 9. 实验规格（全部 not_run，交 lead 的统一测试通道）

| id | 改法（先克隆，再改） | 预期观察 |
|---|---|---|
| TPV-T1 | 克隆 T-34 tag1 整链（#53658→#59858→#81182→#94119→#102835→9 PV→常量）；clone #102820→pv_shot3，新建 Value=3.0 的 TConstantFloat（或 clone #180），clone PV.InitialValue 指新常量；父 descriptor.LocalVariables 与 clone call.NamedParams 的 parShotCount 都改指 pv_shot3；保留 1.0 的对照 clone | 每次开火出现 3 发/3 簇炮口效果（effects.md 的 Shot-count input）；若无变化，parShotCount 只是占位或需同 Action 的其它参数 |
| TPV-T2 | 在 TPV-T1 的独立 T-34 克隆链上：A）parShotCount 的 NamedParams 值从 PV 改为直接 TConstantFloat 3.0；B）把 parPower 的直接常量 #103460 改为新 TPinnableValue(parPower,float,InitialValue=2.0)，挂进 LocalVariables 与 NamedParams | A、B 若与对照等价→PV 只是可重绑定的值源包装；若不等价→可能需要 LocalVariables 声明或取值时机不同。判定是否必须走 LocalVariables |
| TPV-T3 | 克隆 T-34 tag1 链；把无初值的 #102819 clone 分别：A）加 InitialValue=TConstantFloat 5.0；B）保持无值；C）加 InitialValue=0.0；对照弹道/飞行特效时长 | A/C 改变或打断→缺省值由运行时/粒子上下文提供，显式初值会覆盖或冲突；若都不变→可能仍被运行时覆盖，或该参数未生效 |
| TPV-T4 | 克隆 T-34 tag1 链，只把 clone PV #102819 的 _ShortDatabaseName 改成 parTravelDuration_z（NamedParams 键仍 parFlyDuration，引用该 clone）；另一 clone 只把键 parFlyDuration 改成 parTravelDuration（变量名不动） | 预期 A 无变化（按对象引用绑定；241 条键≠名原版在跑）；B 可能解析失败/特效异常（键是 Action 形参名）。反证键≠名不是数据错误 |
| TPV-T5 | 克隆 stress/cadaver 的 #94124 parScale 链（#81187 或 #81189→…）：A）ExpectedType float→int（初值仍 TConstantInteger 1）；B）InitialValue 改 TConstantFloat 1.0。触发受损烟/残骸烟 | A 无变化→ExpectedType 对已绑定的 int 初值不严格（原版 11 例 float→int 常量）；A 报错/无烟→类型会被校验。B 验证 int/float 常量是否等价 |
| TPV-T6 | 克隆 T-34 tag1 链的 #102822（ExpectedType=float，InitialValue=空 TConstantInteger #160）；把 clone.InitialValue 依次换为 TConstantFloat 0.0、TConstantFloat 2.0、TConstantInteger 2；与空 #160 对照开火起始延迟 | 空 #160 等价 0/缺省？显式 0.0 与它视觉一致→空常量是零值省略；2.0 造成首轮延迟→能证实该参数被消费 |
| TPV-T7 | 克隆 fx_leurre 链（#89562/#91901→TActionCall #99992）与 6 个 PV #99986–#99991：A）把 clone #99988 parInitialSpeed 的 #106161 IntrinsicCall Params 由 #160×3（0,0,0）改成三个较大的 float 常量（如 clone #108466=180000）或 #102×3（1,1,1）；B）给 clone #99992 的 NamedParams 加一行 parColor→clone #99989（原版 #99989 已声明但不在 NamedParams），先 (1,1,1) 再改 (0,0,0)。触发干扰弹 | 未执行。A 若速度改变→TIntrinsicCall_NParam 的 Params 按向量三元组求值，FX_Binder_Deplacement_Roues 是通用向量源；若不变→intrinsic 依赖粒子上下文或该 Action 不消费。B 若颜色改变→parColor 是原版漏接的声明；若不变→该键不被 Action 接受，与 parColor 未用一致 |

> 以上全部 `not_run`；本档案未启动游戏、未写回 NDF、未改动 `data/editor/project.json`。数值/结果栏只写机制预判，不是实测。

---

## 10. 未决问题

1. **绑定规则**：NamedParams 是否只按 ObjectReference 绑定，还是仍会按 `_ShortDatabaseName` 做名称匹配/校验？241 条键≠名的原版数据说明键不必相等，但改 PV 名是否完全无影响要进游戏验证（TPV-T4）。
2. **缺省初值的来源**：8 个无 InitialValue 的变量（parDestination、parTravelDuration、parPosition、parDirection、Par_Fumigene_* 等）由什么运行时上下文填？RTTI 有 `TPinnableTypedEvaluableRetrieveValueFromParticleSpawnContext`（粒子生成上下文取值），但不知是否全都走它、也不知道给它们加 InitialValue 会被覆盖还是生效。
3. **空常量语义**：无 Value 的 TConstantInteger #160、TConstantBool #106674、TConstantFloat #194 是否等价 0 / False / 0.0（rd_mod 说 #160 是缺省 float 零），还是 Unset/错误？8 个 PV 的初值依赖这个约定。
4. **ExpectedType 执行方式**：float 变量指向 TConstantInteger 有 11 例、float3 指向 TIntrinsicCall_NParam——引擎是自动换算/按消费者类型解释还是只做声明？改错类型会静默、报错还是回退？
5. **TIntrinsicCall_NParam**：3 个 TConstantInteger #160/#102 怎么变成 float3 的 (0,0,0)/(1,1,1)？Intrinsic TRAN 名叫 FX_Binder_Deplacement_Roues（TRAN[182]，“车轮位移”），为何能作 flare 的 parInitialSpeed/parColor 与场景 parRadius 的向量求值器？是否随粒子生成上下文变化，未测。
6. **作用域/遮蔽**：LocalVariables 既有 descriptor、TActionCall 自己的，也有 TSimultaneousAction #89561 的；若同名变量同时在父子层会谁覆盖谁？数据中同一列表无重名，但跨层同名未专门统计/未测。
7. **7 个无模板可达的 PV**：5 个场景 #113703–#113707（TMimeticWorldDescriptor #113619，21 个 TActionCall）与 2 个 #113318/#113324（13 个无父 TCompositeHappening 根下的 descriptor/TACall）到底谁在消费、是否已废弃？本库无法验证主菜单/展示场景的实际触发。
8. **TActionPinValue 的语义**：RTTI 有 `TActionPinValue@Sequencing@Eugen`，没有 NDF 类/实例；TPinnableValue 的 “pin” 对应什么动作（绑定/固定/回写？）无字符串、脚本或反编译证据。schema 无 isPin 标志。
9. **名字与语义的对应**：parPower 6 个（含 1 个 int 初值 5）、parShotCount 6 个（含 int 1 与空 #160）、parInitialSpeed 16 个（含 1 个 float3）；哪些 Action 真正消费哪个变量没有 Action 签名表（TActionSignature 只有 RTTI 类型名）。
10. **原版不一致**：parInitialShotDelay 的 ExpectedType=float 却指向空 TConstantInteger #160，为什么不统一成 TConstantFloat 0.0？是模板复制遗留还是引擎要求未知。
11. **编辑器覆盖**：T-34 的 18 个可达 PV 中 5 个烟效变量不在当前 project.json 的 13 个导入里；要用对象页改它们，需要先打通 `DeathExplosionAmmo #20901 → FireDescriptor #34434` 链的导入。
12. **旧档口径**：“3 个 PV 声明未用”只针对 NamedParams；它们仍被 LocalVariables / TIntrinsic 引用。当前项目没有语义级作用域校验；编辑器应把 LocalVariables 视为作用域声明还是引用容器，未定。

---

## 附录 A — 114 个实例全表（按 id 升序）

> `InitialValue` 列：`TConstantFloat=1 #180` 表示 `Value` 属性为 1 的 TConstantFloat #180；`空 TConstantInteger #160` 表示无 Value 属性的 TConstantInteger #160；`TIntrinsicCall_NParam …` 表示内嵌求值器；`—（无）` 表示没有 InitialValue 属性。`入边` = 5,624 条 TPinnableValue 入边中指向该对象的边数；`模板` = 可达的 TDepictionTemplate 数（反向 BFS）。

| id | `_ShortDatabaseName` | `ExpectedType` | `InitialValue` | 入边 | 模板 |
|---:|---|---|---|---:|---:|
| 18567 | `Par_Fumigene_Color` | float3 | —（无） | 2 | 1 |
| 18568 | `Par_Fumigene_Alpha` | float | —（无） | 2 | 1 |
| 18569 | `Par_Fumigene_KillSprayParticles` | bool | —（无） | 2 | 1 |
| 94124 | `parScale` | float | TConstantInteger=1 #102 | 26 | 1833 |
| 94191 | `parVehicleWidth` | float | 空 TConstantInteger #160 | 7 | 436 |
| 94192 | `parVehicleLength` | float | 空 TConstantInteger #160 | 7 | 436 |
| 99986 | `parIntensite` | float | TConstantInteger=1 #102 | 3 | 307 |
| 99987 | `parTaille` | float | TConstantInteger=1 #102 | 3 | 307 |
| 99988 | `parInitialSpeed` | float3 | TIntrinsicCall_NParam #106161（FX_Binder_Deplacement_Roues；0,0,0） | 3 | 307 |
| 99989 | `parColor` | float3 | TIntrinsicCall_NParam #106162（FX_Binder_Deplacement_Roues；1,1,1） | 2 | 307 |
| 99990 | `parTimeBetweenFlare` | float | TConstantFloat=0.5 #106163 | 3 | 307 |
| 99991 | `parSweepAngle` | float | 空 TConstantInteger #160 | 3 | 307 |
| 102817 | `parShotOnGround` | bool | TConstantBool=True #103335 | 580 | 2194 |
| 102818 | `parDestination` | float3 | —（无） | 580 | 2194 |
| 102819 | `parTravelDuration` | float | —（无） | 580 | 2194 |
| 102820 | `parShotCount` | float | TConstantFloat=1 #180 | 290 | 1340 |
| 102821 | `parWaitBetweenShot` | float | TConstantFloat=10 #107 | 10 | 30 |
| 102822 | `parInitialShotDelay` | float | 空 TConstantInteger #160 | 512 | 2149 |
| 102823 | `parImpactOnGround` | bool | TConstantBool=True #103335 | 580 | 2194 |
| 102824 | `parInitialSpeed` | float | TConstantFloat=55000 #108460 | 124 | 130 |
| 102825 | `parTerrain` | int | TConstantInteger=1 #102 | 580 | 2194 |
| 102833 | `parWaitBetweenShot` | float | TConstantFloat=1 #180 | 45 | 770 |
| 102834 | `parInitialSpeed` | float | TConstantFloat=180000 #108466 | 223 | 1828 |
| 102840 | `parShotCount` | float | 空 TConstantInteger #160 | 216 | 1201 |
| 102841 | `parWaitBetweenShot` | float | TConstantFloat=0.2 #106698 | 116 | 877 |
| 102886 | `parWaitBetweenShot` | float | TConstantFloat=0.012 #108499 | 3 | 3 |
| 102895 | `parWaitBetweenShot` | float | TConstantFloat=5 #106709 | 10 | 8 |
| 102902 | `parInitialSpeed` | float | TConstantFloat=140000 #108506 | 56 | 459 |
| 102904 | `parWaitBetweenShot` | float | TConstantFloat=6 #108507 | 16 | 19 |
| 102906 | `parInitialSpeed` | float | TConstantFloat=43000 #108508 | 11 | 31 |
| 102918 | `parWaitBetweenShot` | float | TConstantFloat=4 #106372 | 9 | 23 |
| 102928 | `parWaitBetweenShot` | float | TConstantFloat=12 #108517 | 2 | 3 |
| 102930 | `parWaitBetweenShot` | float | TConstantFloat=15 #108518 | 4 | 19 |
| 103179 | `parWaitBetweenShot` | float | TConstantFloat=2 #103460 | 26 | 37 |
| 103180 | `parInitialSpeed` | float | TConstantFloat=36000 #108739 | 6 | 26 |
| 103186 | `parWaitBetweenShot` | float | TConstantFloat=0.06 #108740 | 14 | 77 |
| 103206 | `parWaitBetweenShot` | float | TConstantFloat=8 #108742 | 2 | 6 |
| 103212 | `parWaitBetweenShot` | float | TConstantFloat=3 #103334 | 12 | 15 |
| 103223 | `parWaitBetweenShot` | float | TConstantFloat=0.045 #108746 | 3 | 1 |
| 103232 | `parWaitBetweenShot` | float | TConstantFloat=7.5 #108750 | 8 | 24 |
| 103332 | `parShotCount` | float | TConstantInteger=1 #102 | 74 | 292 |
| 103333 | `parInitialSpeed` | float | TConstantFloat=120000 #108769 | 24 | 114 |
| 103339 | `parWaitBetweenShot` | float | TConstantFloat=3.4 #108771 | 2 | 1 |
| 103344 | `parWaitBetweenShot` | float | TConstantFloat=0.3 #106675 | 6 | 26 |
| 103398 | `parWaitBetweenShot` | float | TConstantFloat=6.6 #108780 | 8 | 39 |
| 103403 | `parWaitBetweenShot` | float | TConstantFloat=0.1 #108782 | 34 | 178 |
| 103422 | `parWaitBetweenShot` | float | TConstantFloat=0.6 #108790 | 59 | 39 |
| 103429 | `parWaitBetweenShot` | float | TConstantFloat=0.08 #108793 | 3 | 32 |
| 103434 | `parWaitBetweenShot` | float | TConstantFloat=0.4 #108795 | 33 | 27 |
| 103435 | `parInitialSpeed` | float | TConstantFloat=40000 #108796 | 25 | 456 |
| 103456 | `parWaitBetweenShot` | float | TConstantFloat=0.03 #108805 | 7 | 10 |
| 103478 | `parWaitBetweenShot` | float | TConstantFloat=0.05 #108818 | 28 | 120 |
| 103484 | `parWaitBetweenShot` | float | TConstantFloat=0.026 #108820 | 5 | 2 |
| 103486 | `parWaitBetweenShot` | float | TConstantFloat=0.04 #108821 | 9 | 26 |
| 103700 | `parWaitBetweenShot` | float | TConstantFloat=0.15 #108107 | 5 | 5 |
| 103763 | `parWaitBetweenShot` | float | TConstantFloat=8.5 #108887 | 6 | 17 |
| 103926 | `parWaitBetweenShot` | float | TConstantFloat=0.5 #106163 | 2 | 7 |
| 103987 | `parWaitBetweenShot` | float | TConstantFloat=0.015 #108916 | 5 | 7 |
| 103990 | `parInitialSpeed` | float | TConstantFloat=22000 #108918 | 6 | 34 |
| 104671 | `parWaitBetweenShot` | float | TConstantFloat=0.8 #109094 | 4 | 3 |
| 104739 | `parWaitBetweenShot` | float | TConstantFloat=0.25 #109102 | 6 | 3 |
| 104744 | `parWaitBetweenShot` | float | TConstantFloat=7 #109104 | 2 | 1 |
| 104757 | `parWaitBetweenShot` | float | TConstantFloat=0.07 #109110 | 3 | 4 |
| 104779 | `parWaitBetweenShot` | float | TConstantFloat=4.5 #109128 | 4 | 1 |
| 105044 | `parWaitBetweenShot` | float | TConstantFloat=6.5 #109168 | 2 | 1 |
| 105080 | `parWaitBetweenShot` | float | TConstantFloat=0.025 #109177 | 5 | 3 |
| 105911 | `parWaitBetweenShot` | float | TConstantFloat=0.166667 #109333 | 70 | 804 |
| 106198 | `parWaitBetweenShot` | float | TConstantFloat=2.4 #109380 | 2 | 1 |
| 106203 | `parWaitBetweenShot` | float | TConstantFloat=0.02 #109383 | 7 | 8 |
| 106661 | `parWaitBetweenShot` | float | TConstantFloat=0.005 #109746 | 2 | 2 |
| 106662 | `parInitialSpeed` | float | TConstantFloat=300000 #109747 | 30 | 234 |
| 106673 | `parInitialSpeed` | float | TConstantFloat=30000 #109755 | 42 | 92 |
| 107559 | `parWaitBetweenShot` | float | TConstantFloat=0.01 #103336 | 2 | 9 |
| 108475 | `Radius` | float | TConstantFloat=2600 #111220 | 8 | 5 |
| 108476 | `Height` | float | TConstantFloat=5200 #111221 | 12 | 6 |
| 108477 | `Density` | float | TConstantFloat=0.5 #106163 | 14 | 7 |
| 109275 | `parInitialSpeed` | float | TConstantFloat=250 #111664 | 2 | 8 |
| 111229 | `parShotCount` | float | TConstantFloat=5 #106709 | 14 | 786 |
| 111315 | `parShotCount` | float | TConstantInteger=5 #184 | 2 | 65 |
| 111894 | `Height` | float | TConstantFloat=13312 #112324 | 26 | 13 |
| 111895 | `Density` | float | TConstantFloat=0.1 #108782 | 10 | 5 |
| 112699 | `Radius` | float | TConstantFloat=9100 #112734 | 2 | 1 |
| 112700 | `Density` | float | TConstantFloat=1 #180 | 8 | 4 |
| 112703 | `parPower` | float | TConstantFloat=4 #106372 | 2 | 66 |
| 112704 | `parShotOnGround` | bool | 空 TConstantBool #106674 | 10 | 360 |
| 112705 | `parShotCount` | int | TConstantInteger=1 #102 | 10 | 360 |
| 112706 | `parTerrain` | int | 空 TConstantInteger #160 | 10 | 360 |
| 112709 | `parPower` | float | TConstantFloat=3 #103334 | 2 | 44 |
| 112712 | `parPower` | float | TConstantFloat=2 #103460 | 2 | 88 |
| 112713 | `Radius` | float | TConstantFloat=7800 #112735 | 4 | 2 |
| 112714 | `Radius` | float | TConstantFloat=13000 #112736 | 4 | 2 |
| 112717 | `parPower` | float | TConstantFloat=5 #106709 | 2 | 115 |
| 112718 | `Radius` | float | TConstantFloat=3900 #112737 | 2 | 1 |
| 112719 | `Radius` | float | TConstantFloat=6500 #112738 | 2 | 1 |
| 112721 | `Density` | float | TConstantFloat=0.6 #108790 | 2 | 1 |
| 112724 | `parPower` | float | TConstantFloat=1 #180 | 2 | 47 |
| 112726 | `Density` | float | TConstantFloat=0.7 #112741 | 4 | 2 |
| 112728 | `Radius` | float | TConstantFloat=5200 #111221 | 7 | 4 |
| 112731 | `Radius` | float | TConstantFloat=15600 #112743 | 2 | 1 |
| 112732 | `Density` | float | TConstantFloat=0.8 #109094 | 2 | 1 |
| 112744 | `Radius` | float | TConstantFloat=10400 #112745 | 2 | 1 |
| 113278 | `Radius` | float | TConstantFloat=1300 #113281 | 2 | 1 |
| 113279 | `Height` | float | TConstantFloat=26000 #113282 | 2 | 1 |
| 113299 | `parInitialSpeed` | float | TConstantFloat=100000 #113301 | 2 | 1 |
| 113305 | `parWaitBetweenShot` | float | 空 TConstantFloat #194 | 5 | 1 |
| 113306 | `parInitialSpeed` | float | TConstantFloat=2750 #113308 | 5 | 1 |
| 113318 | `parInitialSpeed` | float | TConstantFloat=12000 #113320 | 14 | 0 |
| 113324 | `parInitialSpeed` | float | TConstantFloat=15000 #113326 | 10 | 0 |
| 113387 | `Radius` | float | TConstantFloat=260 #113388 | 2 | 1 |
| 113703 | `parPower` | float | TConstantInteger=5 #184 | 42 | 0 |
| 113704 | `parPosition` | — | —（无） | 42 | 0 |
| 113705 | `parDirection` | — | —（无） | 42 | 0 |
| 113706 | `parRadius` | float3 | TIntrinsicCall_NParam #106161（FX_Binder_Deplacement_Roues；0,0,0） | 42 | 0 |
| 113707 | `parTerrain` | float | —（无） | 42 | 0 |

---

## 附录 B — 27 个名字汇总

> `入边合计` = 该名字所有实例的入边总和；`最大入边` / `最大模板` 为该名字下单个实例的最大值。

| 名字 | 实例数 | ExpectedType | 入边合计 | 最大入边 | 最大模板 |
|---|---:|---|---:|---:|---:|
| `parWaitBetweenShot` | 43 | float×43 | 606 | 116 | 877 |
| `parInitialSpeed` | 16 | float3×1 / float×15 | 583 | 223 | 1828 |
| `Radius` | 11 | float×11 | 37 | 8 | 5 |
| `Density` | 6 | float×6 | 40 | 14 | 7 |
| `parPower` | 6 | float×6 | 52 | 42 | 115 |
| `parShotCount` | 6 | float×5 / int×1 | 606 | 290 | 1340 |
| `Height` | 3 | float×3 | 40 | 26 | 13 |
| `parTerrain` | 3 | int×2 / float×1 | 632 | 580 | 2194 |
| `parShotOnGround` | 2 | bool×2 | 590 | 580 | 2194 |
| `Par_Fumigene_Alpha` | 1 | float×1 | 2 | 2 | 1 |
| `Par_Fumigene_Color` | 1 | float3×1 | 2 | 2 | 1 |
| `Par_Fumigene_KillSprayParticles` | 1 | bool×1 | 2 | 2 | 1 |
| `parColor` | 1 | float3×1 | 2 | 2 | 307 |
| `parDestination` | 1 | float3×1 | 580 | 580 | 2194 |
| `parDirection` | 1 | —×1 | 42 | 42 | 0 |
| `parImpactOnGround` | 1 | bool×1 | 580 | 580 | 2194 |
| `parInitialShotDelay` | 1 | float×1 | 512 | 512 | 2149 |
| `parIntensite` | 1 | float×1 | 3 | 3 | 307 |
| `parPosition` | 1 | —×1 | 42 | 42 | 0 |
| `parRadius` | 1 | float3×1 | 42 | 42 | 0 |
| `parScale` | 1 | float×1 | 26 | 26 | 1833 |
| `parSweepAngle` | 1 | float×1 | 3 | 3 | 307 |
| `parTaille` | 1 | float×1 | 3 | 3 | 307 |
| `parTimeBetweenFlare` | 1 | float×1 | 3 | 3 | 307 |
| `parTravelDuration` | 1 | float×1 | 580 | 580 | 2194 |
| `parVehicleLength` | 1 | float×1 | 7 | 7 | 436 |
| `parVehicleWidth` | 1 | float×1 | 7 | 7 | 436 |
