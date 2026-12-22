# TCosmeticMvtCarouselOperatorDesc — 外观移动转盘算子描述（MvtCarousel：雷达旋转 / 扇区摆扫）

> **状态**：`needs_test`（数据 + EXE 全部只读静态；**10 条 tests 全 `not_run`**） · **置信度**：确定（结构/字段/引用拓扑/静态时序）· **作者**：`deep-carouselop-b` · **更新**：2026-12-22
> **2 实例**：`#59061` `#59544` · **被 38 个模板 / 38 个单位引用**（32 + 6）
> 机读版：[TCosmeticMvtCarouselOperatorDesc.json](../../../data/modules/deep/TCosmeticMvtCarouselOperatorDesc.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json`；EXE 只读静态（pefile + capstone）。**未启动游戏、未改 NDF。**
> 上一轮派工因 TRANSPORT 未落盘；本轮重新完成（数据/EXE 均在本轮重算、重扫）。

## 0. 一句话

**`TCosmeticMvtCarouselOperatorDesc` 是 `TDepictionTemplate.Operators` 里的「雷达旋转 / 扇区摆扫」算子：`OperatorId='radar'` + `OperatedBone='radar'`，按 `RPM` 转、`CoveragePercentage` 决定整圈还是摆扫、`WaitTimeInSeconds` 在端点停顿。** 全库仅 2 个对象、38 条入边（全部来自模板 Operators），对应 38 个地面单位（多数为防空车，另含 ASLAV-S、VAB RASIT、YP-408 PW-RDR、IBV M-80AI 等雷达/侦察车；32 个单位用 `#59061` 整圈 −20 RPM，6 个单位用 `#59544` 的 60% 扇扫 +20 RPM）。纯外观，0 条 ObjectReference 出边。

| 口径 | 数值 |
|---|---:|
| 对象 | **2**（`#59061`、`#59544`；class_id 181） |
| 声明属性 / 填充 | 5；`OperatorId` `OperatedBone` `RPM` `WaitTimeInSeconds` 各 2/2；`CoveragePercentage` **1/2**（只有 #59544） |
| 属性值总数 | 9 |
| 入边 | **38**（全部来自 `TDepictionTemplate.Operators`） |
| 模板 / 单位 | **38 / 38**（1:1 唯一；38 carrier / 38 `TApparenceModelModuleDescriptor`） |
| 出边 | **0** ObjectReference（全是 TableString / Int32 / Float32） |
| 覆盖率 | 38/5,175 模板=0.73%；38/14,168 Operators 项=0.27%；2/196 operator 对象=1.02%；38/2,204 单位=1.72% |
| 共享 | 只在 operator 层：`#59061` 32 模板 / 32 单位，`#59544` 6 模板 / 6 单位 |
| 下标 | Operators[7]=31、[8]=2、[9]=5（不能写死 7） |

## 1. 它做什么 / 引擎何时用它

1. **对象位置**：不是单位 `Modules` 模块，而是 `TDepictionTemplate.Operators`（`List<ObjectReference>`）的列表项。入口链：
   `单位 → Modules['ApparenceModel'] → TApparenceModelModuleDescriptor.Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Operators[i] → 本类`。
2. **引擎侧两个 RTTI 类**：描述符 `TCosmeticMvtCarouselOperatorDesc`（vtable `0x1A32454`，13 槽）与运行时 `TCosmeticMvtCarouselOperator`（vtable `0x1A32438`，6 槽）。desc 槽 10 的工厂 `0x1490350` 分配 `0x28` 字节 runtime，把 `OperatorId`、角速度、`WaitTime`、摆幅、骨骼 token 拷进去；runtime 槽 1（`0x1495510`）按 token 解析骨骼名，槽 3（`0x148D1E0`）是每帧 update。
3. **核心参数只有 4 个标量**（外加继承来的两个字符串）：`RPM`（Int32，×π/30 → rad/s，符号=初始转向）、`CoveragePercentage`（Float32，×0.01π → 半摆幅 rad）、`WaitTimeInSeconds`（Float32，端点停顿秒）、`OperatedBone`（骨骼名）。没有子描述符、没有轴向量字段、没有模糊 Action。
4. **两种运动模式**（EXE 静态，见 §4.4）：
   - `CoveragePercentage > 0`：在 **±(Coverage%×π/100 rad)** 之间往返扫掠，到端点停 `WaitTimeInSeconds` 秒后反向。原版 **60 → ±108°（总扫角 216° = 360°×60%）**；20 RPM、两端各停 3 s → 单程 1.8 s、周期 9.6 s。
   - `CoveragePercentage` 缺省 / 0：**整圈连续转**（正负号方向不翻转），转满 2π 归零并停 `WaitTime` 秒。原版 `#59061`：−20 RPM、停 2 s → 3.0 s 一圈 + 2.0 s 停，周期 5.0 s。
5. **范围**：38 个模板的 38 个 carrier/module/unit 全部 1:1（无共享传播），全是 `TUniteAuSolDescriptor`、全是地面车辆：多数为防空车（Shilka、Gepard、Marksman、Tunguska、Tor、Roland、ADATS、Otomatic、Type 87、VEAK、PGZ95、K30 Biho 等），另有 ASLAV-S、VAB RASIT、YP-408 PW-RDR、IBV M-80AI 等雷达/侦察车（按 `Category`：34 个=5、4 个=2；该字段是遗留字段，仅作观察）。**飞行器 / 舰艇 / 步兵 / 普通坦克 0 个用本类。**
6. **不负责**：玩法雷达/探测/制导数值（没有 gameplay 字段的连线）；不写 Actions；不引用任何对象。`OperatorId='radar'` 全库只在 2 个本类对象 + 7,312 条 `TDepictionDescriptor.DisabledOperators` 里出现，**没有同名 gameplay Tag、没有 Actions 键**。
7. **LOD 启用**：38 个模板的 high / mid 均**不**禁用 `radar`；low 与 wreckedhigh/mid/low **全部**把 `radar` 写进 `TDepictionDescriptor.DisabledOperators`（152/228 条）。即原版只在近景正常 LOD 转雷达，低模/残骸档关掉（是否按 `OperatorId` 字符串匹配见 §9）。

## 2. 全量实例图景

### 2.1 2 个实例的全部取值

| ID | OperatorId | OperatedBone | RPM | WaitTimeInSeconds | CoveragePercentage | 静态运动模式 | 模板/单位 | Operators 下标 |
|---:|---|---|---:|---:|---:|---|---:|---|
| **59061** | `radar` | `radar` | **−20** | **2.0** | *(缺省)* | 整圈，3.0 s/圈 + 2.0 s 停（周期 5.0 s） | 32 / 32 | 7:26，8:2，9:4 |
| **59544** | `radar` | `radar` | **+20** | **3.0** | **60.0** | ±108° 扇扫，单程 1.8 s + 端点停 3.0 s（周期 9.6 s） | 6 / 6 | 7:5，9:1 |

- `'radar'` 都是字符串表下标 **19808**（schema 的 samples `['19808']` 是下标，不是字面值）。
- 两对象都 `top=False`、无 `ClassNameForDebug`；`OperatorId` 与 `OperatedBone` 写同一个字符串 `radar`。
- `CoveragePercentage` 只有 #59544 有 → 缺省对象（#59061）走整圈分支（构造器把 +0x18 清零，见 §4.2）。

### 2.2 下标分布（按类找，不要写死）

- Operators 下标：**7 = 31 个，8 = 2 个，9 = 5 个**。
- 不是 [7] 的 7 个模板：

| 单位 | 模板 | 下标 | 备注 |
|---|---:|---:|---|
| Unit_Flakpanzer_Gepard_A2 #19046 | 49372 | 8 | 9 个 Operators（2× Turret） |
| Unit_PGZ95_CHI #19618 | 52196 | 8 | 9 个 Operators（2× Turret） |
| Unit_IBV_M80AI #19096 | 49626 | 9 | 10 个 Operators（MovementFX×2、PointCloud） |
| Unit_K30_Biho_ROK #19177 | 50065 | 9 | 10 个 Operators（同上） |
| Unit_VAB_RASIT_FR #20126 | 54681 | 9 | 10 个 Operators（Wheels、PointCloud） |
| Unit_YP408_PW_RDR_NL #20183 | 54936 | 9 | 10 个 Operators（Wheels、PointCloud） |
| Unit_ASLAV_S_ANZ #18711 | 47758 | 9 | 10 个 Operators（Wheels、PointCloud） |

- Operators 长度分布：8 项=31、9 项=2、10 项=5。
- 38 个模板的其它算子（模板计数）：`SetToPose` 38、`StateDBWriter` 38、`ChassisPorting` 38、`MovementSound` 38、`Turret` **40**、`MovementFX` **43**、`CaterpillarTrack` 32、`Wheels` 6、`PointCloudProvider` 5 —— 每个模板都至少带 SetToPose / Turret / StateDBWriter / ChassisPorting / MovementFX / MovementSound / 本类，再加履带(32)或轮子(6)，部分加 PointCloud(5)。

### 2.3 分组名单（38 单位）

**`#59061`（32 单位，整圈 −20 RPM / 停 2 s）**：
Unit_2K22M_Tunguska_M #18635、Unit_2K22_Tunguska #18636、Unit_AMX_13_DCA #18672、Unit_CAN_Marksman #18877、Unit_Challenger_Marksman_UK #18940、Unit_Cheetah_A1_NL #18946、Unit_Cheetah_NL #18947、Unit_Chieftain_Marksman_UK #18948、Unit_FlaRakRad_ROLAND_2 #19035、Unit_FlakPz_Shilka #19043、Unit_Flakpanzer_Gepard #19044、Unit_Flakpanzer_Gepard_A1 #19045、Unit_ITPSV_Marksman #19126、Unit_OF_40_Otomatic_ITA #19585、Unit_OTOMATIC #19596、Unit_RDA_ZSU_23_4M #19696、Unit_Rooikat_ZA_35_SA #19761、Unit_Rooikat_ZA_HVM_SA #19762、Unit_Shilka #19855、Unit_Tor_RDA #20010、Unit_Tor_URSS #20011、Unit_Tungunska_RDA #20020、Unit_Type_87_Guntank_JAP #20071、Unit_VEAK_40 #20136、Unit_ZSU_23_4M_Biryusa #20197、Unit_ZSU_23_4V1_Shilka #20198、Unit_Flakpanzer_Gepard_A2 #19046、Unit_PGZ95_CHI #19618、Unit_IBV_M80AI #19096、Unit_K30_Biho_ROK #19177、Unit_VAB_RASIT_FR #20126、Unit_YP408_PW_RDR_NL #20183。

**`#59544`（6 单位，60% 扇扫 +20 RPM / 3 s 停）**：
Unit_AMX_30_ROLAND #18678、Unit_AMX_30_ROLAND_2 #18679、Unit_M113_ADATS #19359、Unit_Marder_ROLAND_2 #19527、Unit_Marder_ROLAND_3 #19528、Unit_ASLAV_S_ANZ #18711。

> 观察：32 整圈 vs 6 扇扫很可能对应「搜索雷达」与「跟踪/火控雷达」的观感差异，但 NDF 里没有任何 gameplay 字段与它连线，仅为设计猜测（open question）。

## 3. 字段速查（全部 5 个声明属性）

> 类型/填充来自 `data/reports/schema_reference.json`；EXE 偏移来自本轮只读反汇编（名称块、字段注册、构造器、工厂）。**NDF 的属性列序（schema）与 EXE 的注册顺序不同**：EXE 是 RPM(+0x14)、CoveragePercentage(+0x18)、WaitTimeInSeconds(+0x1c)。

| 字段 | 类型 | 归属 / EXE 偏移 | 含义 / 典型 | 改法 / 坑 |
|---|---|---|---|---|
| `OperatorId` | TableString | **继承**自 `TAbstractCosmeticMvtOperatorDesc`；runtime+4（工厂拷贝） | 外观算子字符串名；2/2 = `'radar'`（str idx 19808）。全库仅 2 个本类 OperatorId + 2 个 OperatedBone + 7,312 条 DisabledOperators 用它 | 保持 `radar` 才与现有 LOD 禁用项同名；改名后果未测（CMC-T7）。不要写数字下标 |
| `OperatedBone` | TableString | **继承**自 `TAbstractCosmeticMvtBoneOperatorDesc`；+0x10（16-bit token） | 要旋转的骨骼名；2/2 = `'radar'`。runtime 用 0x146DBE0 解析成索引；找不到→-1→update 跳过（静默不转） | 写目标 LOD 骨架里真实存在的 bone 名；该档 Enabled 且不 DisabledOperators 才看得到转。不要写成节点/网格名 |
| `RPM` | Int32 | 本类自声明；**+0x14** | 每分钟圈数。EXE：desc+0x20 = RPM×π/30 rad/s；符号=初始转向。典型 −20 / +20（120°/s） | 整数；换算 rad/s=RPM×π/30；不是 °/s。RPM=0 应静止（未测）；大值无 clamp |
| `WaitTimeInSeconds` | Float32 | 本类自声明；**+0x1C** | 到扇扫端点 / 整圈归零后的**停顿秒数**（不是启动延迟、不改角速度）。典型 2.0 / 3.0 | 0/缺省 → 静态推演为无停顿立刻折返；初始 timer=0 出生即转 |
| `CoveragePercentage` | Float32 | 本类自声明；**+0x18**（1/2 填） | 扇扫覆盖的整圆百分数。EXE：A = value×0.01π rad（半摆幅）。60 → ±108°（总 216°）；缺省 0 → 整圈 | **百分数，60 不是 0.6**；0/缺省=整圈；>100、负值无样本别写；60 不是「±60°」而是「总扫 60%=±108°」 |

### 3.1 EXE 里的换算就是这两行

- 角速度：`desc+0x20 = (float)RPM × 1.04719758 × 0.1 = RPM × π/30 = RPM × 2π/60` → rad/s。
  `20 RPM = 2.0944 rad/s = 120°/s`；一圈 3.0 s。
- 半摆幅：`desc+0x24 = CoveragePercentage × 0.01 × π` → rad。
  `60% = 0.6π rad = 108°`；全摆 2A=216°=360°×60%。
- 这两个缓存值由 desc 槽 7 `0x1491A50` 算出（它先调基类 `0x55D190`），再由工厂 `0x1490350` 拷到 runtime（`rt+8` 速度、`rt+0x10` 摆幅、`rt+0xC` WaitTime、`rt+0x18`=0 角度、`rt+0x14`=0 timer、`rt+0x1C`=1.0 方向）。

## 4. 引擎侧（EXE 静态，只读；未启动、未 patch）

地址均为 VA（imagebase 0x400000）；`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B）。

### 4.1 RTTI / 继承 / vtable

- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt` L15544–15545）：
  `.?AVTCosmeticMvtCarouselOperator@Eugen@@` @`0x1FD9FBC`；`.?AVTCosmeticMvtCarouselOperatorDesc@Eugen@@` @`0x1FD9FF0`。
- desc：TD `0x1FD9FE8` → COL `0x1C649DC` → vtable **`0x1A32454`**，13 槽：
  `0x148B6B0, 0x149A260, 0x149DC10, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x1491A50, 0x55D5D0, 0x563B90, 0x1490350, 0x4DE3B0, 0x9AD140`。
- runtime：TD `0x1FD9FB4` → COL `0x1C64990` → vtable **`0x1A32438`**，6 槽：
  `0x148B680, 0x1495510, 0x4D7EA0, 0x148D1E0, 0x5C6100, 0x59DAB0`。
- 继承链（COL→CHD）：`TCosmeticMvtCarouselOperatorDesc → TAbstractCosmeticMvtBoneOperatorDesc → TAbstractCosmeticMvtOperatorDesc → TBaseClass@RTTI → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`；runtime：`TCosmeticMvtCarouselOperator → TAbstractCosmeticMvtOperator`。
- 字段归属（EXE 名称块）：`TAbstractCosmeticMvtOperatorDesc` @`0x1A32174` 后只跟 `OperatorId`；`TAbstractCosmeticMvtBoneOperatorDesc` @`0x1A321B4` 后只跟 `OperatedBone`；本类 @`0x1A32488` 后跟 `RPM`、`CoveragePercentage`、`WaitTimeInSeconds`。

### 4.2 类注册 / 构造器 / 字段偏移（逐个看过）

- 类注册 `0x148F860`（`call 0x54F140`：desc 大小 `0x28`、类名指针 `0x1A32488`、构造器 `0x1494950`）。
- 构造器 `0x1494950`：`[esi+0xc]=0`（OperatorId）、`word [esi+0x10]=0`（OperatedBone，2 字节 token）、`[esi+0x14]=[esi+0x18]=[esi+0x1c]=[esi+0x20]=[esi+0x24]=0`，vtable=`0x1A32454`。→ **缺省 Coverage 就是 0**。
- 字段注册 `0x1497A60` 起：
  - `RPM` name `0x1A324AC` → offset **0x14**（helper `0x544760`，int）；
  - `CoveragePercentage` name `0x1A324B0` → offset **0x18**（helper `0x544860`，float）；
  - `WaitTimeInSeconds` name `0x1A324C4` → offset **0x1C**（helper `0x544860`，float）。
- 工厂（desc 槽 10）`0x1490350`：
  `alloc(0x28) → rt vtable 0x1A32438`；`rt+4=desc+0xC`（OperatorId）；`rt+8=desc+0x20`（rad/s）；`rt+0xC=desc+0x1C`（WaitTime）；`rt+0x10=desc+0x24`（A，rad）；`rt+0x14=0`（timer）；`rt+0x18=0`（angle）；`rt+0x1C=1.0f`（dir）；`rt+0x20=word desc+0x10`（bone token）；`rt+0x24=0`（解析后骨索引）。
- 换算（desc 槽 7）`0x1491A50`：`desc+0x20 = (float)desc+0x14 × 1.04719758 × 0.1`；`desc+0x24 = desc+0x18 × 0.01 × π`。
  （常量：`0x19C9250=1.04719758`（π/3）、`0x194B490=0.1`、`0x19407A8=0.01`、`0x194B4DC=π`。）

### 4.3 骨骼解析（runtime 槽 1，`0x1495510`）

- 取 `word [esi+0x20]`（OperatedBone 的 16-bit token）→ 用上下文调 `0x146DBE0` 查骨骼 → 写 `rt+0x24`。
- update 开头：`mov eax,[esi+0x24]; test eax,eax; js …` → **负值（-1）跳过本帧**；也就是骨名错=静默不动。
- `OperatorId` 在 `rt+4`，是基类 `TAbstractCosmeticMvtOperator` 的字段；本类 runtime vtable 里没看到直接读它的代码（可能基类用，未追）。

### 4.4 runtime 槽 3 `0x148D1E0`：每帧 update 的伪代码（静态反汇编）

```
dt        = arg3->[0x14]                      // delta time（float，从参数对象读）
timer     = max(0, rt+0x14 - dt); rt+0x14=timer
if (timer == 0):
    rt+0x18 (angle) += rt+0x1C (dir) * rt+8 (rad/s) * dt      // 只有不在停顿才累加

A = rt+0x10 (摆幅 rad)
if (A != 0):                                  // 扇扫
    norm = angle mod 2π (归到 [0,2π))
    if (dir * angle > A):
        rt+0x14 = rt+0xC                      // timer = WaitTime
        rt+0x18 = A * dir                     // 夹到端点
        rt+0x1C = -dir                        // 反向
    // 用 norm 造旋转矩阵
else:                                         // 整圈
    if (angle > 2π): rt+0x14 = rt+0xC          // 每圈停 WaitTime
    rt+0x18 = angle mod 2π (归到 [0,2π))
    // 用归一后的 angle 造旋转矩阵

if (rt+0x24 >= 0):                            // 骨索引存在
    取骨骼矩阵 (0x6A4D60) → 旋转矩阵 (0x541130) → 相乘 → 写回骨骼 (0x6A5B50)
```

- 常量：`0x194B4EC = 6.2831855`（2π）；`0x194B0B0 = (−0.0,)×4`（符号掩码，`xorps` 翻 dir 的符号）。
- 矩阵 `0x541130` 内用 `0x531F80` 造 sin/cos；常量行 `0x194B2F0=(0,0,1,0)`、`0x194B300=(0,0,0,1)` → **推断为绕局部 Z 轴的单轴旋转**（未实测）。
- `norm` 在 A≠0 分支只是放在栈上供矩阵用，`[esi+0x18]` 保留未归一的 current angle；到端点时夹成 `A*dir`。A==0 分支才把 `[esi+0x18]` 写成归一值。

### 4.5 时序摘要（由上式直接得出）

| 参数 | 角速度 | 模式 | 单程/整圈 | 端点停顿 | 周期 |
|---|---:|---|---:|---:|---:|
| #59061，−20 RPM，Wait 2，无 Coverage | 120°/s | 整圈 | 3.0 s / 360° | 2.0 s | **5.0 s** |
| #59544，+20 RPM，Wait 3，Coverage 60 | 120°/s | ±108° 往返（总 216°） | 1.8 s / 单程 | 3.0 s 各端 | **9.6 s** |

初始 `timer=0` → **出生立即起转**；`WaitTime` 只在到端点/转完一圈后才起作用。方向翻转只发生在 `A≠0` 分支；整圈模式不翻方向（负 RPM 只是从头就反着转）。

## 5. 引用图与对账

### 5.1 出边 / 入边

- **出边 0 条**：5 个字段全是 TableString / Int32 / Float32 标量，不指向对象；`OperatedBone` 是 16-bit 名字 token（不是 ObjectReference）。
- **入边 38 条，100% 来自 `TDepictionTemplate.Operators`**：按对象 `#59061` 32、`#59544` 6；下标 7=31、8=2、9=5。无其它类/字段的 ObjectReference 入边。
- **模板→单位**：38 模板 → 38 个 `TTimelyReceiverFactoryCarrier.DepictionTemplate` → 38 个 `TApparenceModelModuleDescriptor.Depiction` → 38 个 `TUniteAuSolDescriptor.Modules['ApparenceModel']`；每个模板/载体/模块/单位恰好 1 条边，都是 1:1（没有共享模板）。全部 38 个单位都是地面车辆（多数防空，4 个是雷达/侦察车）。
- **覆盖率**：38/5,175 模板（0.73%）；38/14,168 Operators 项（0.27%）；2/196 operator 对象（1.02%）；38/2,204 `TUniteAuSolDescriptor`（1.72%）。

### 5.2 字符串 `radar` 的全库去向

- `strings[19808] == 'radar'`。全库只有：本类 `OperatorId` 2 次、`OperatedBone` 2 次、`TDepictionDescriptor.DisabledOperators` 7,312 次（全库 123,045 条的 5.9%）。
- **没有**同名 gameplay Tag、没有 `Actions` 键、没有其它类的字段值用这个字符串。
- 38 个模板的 228 个 LOD：`high` 0/38 禁、`mid` 0/38 禁、`low` 38/38 禁、`wreckedhigh` 38/38 禁、`wreckedmid` 38/38 禁、`wreckedlow` 38/38 禁（合计 152/228）。
- 全局 `radar` 禁用也**只**在 low/wrecked* 档：low 1,827、wreckedhigh 1,831、wreckedmid 1,827、wreckedlow 1,827 = 7,312。high/mid 0 条。
- **反例警告**：T-34 的 mid/low/wrecked 的 `DisabledOperators` 里也有 `'radar'`，但 T-34 **没有** carousel 对象（§5.4）。不要从禁用名单反推对象存在。

### 5.3 与其它算子类对比（别混）

| 类 | 对象数 | 与它的区别 |
|---|---:|---|
| `TCosmeticRotorPortingDesc` | 5 | 旋翼：`RotorPack → TGfxDescriptorRotorPack → TGfxDescriptorRotor`，转速/轴/叶片/骨名/BlurActionId 在下一层；本类无子对象、4 个参数内联 |
| `TCosmeticHingeOperatorDesc` | 10 | `OperatedBone + Axis → TInfoAxeRotation`，角度由 gameplay `Tag` 驱动；本类没有 Axis/Tag，角度按时间自己走 |
| `TCosmeticTurretOperatorDesc` | 106 | `ZAxisNode/YAxisNode/Min/Max` 等 9 属性；`OperatorId` 必须等于 `TTurretTwoAxisDescriptor.Tag`；本类的 `'radar'` 没有 gameplay 对应标签 |
| `TCosmeticWheelsOperatorDesc` | 1 | 只有 `OperatorId='Wheels'`（487 模板），空参数 |
| `TCosmeticCaterpillarTrackOperatorDesc` | 1 | 只有 `OperatorId='Tracks'`（776 模板），空参数 |
| `TAbstractCosmeticMvtBoneOperatorDesc` | —（抽象） | 本类的中间基类，RTTI 有；给本类贡献 `OperatedBone` |

### 5.4 T-34（不可达）

`Unit_T34_85M #19914` 的 NestGraph 全链 0 个本类；#53658 的 8 个 Operators（`#58991, #59082, #58993, #59334, #59083, #59042, #58997, #59203`）无本类。T-34 的 `DisabledOperators` 里也有 `'radar'`，但那只是模板通用名单，T-34 并没有 radar 算子。要用本类得自己确认骨架里有对应 bone。

## 6. 典型样本

### 6.1 `Unit_Shilka #19855`（#59061 组，下标 7，整圈）

```text
Unit_Shilka #19855 (TUniteAuSolDescriptor)
 └ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28261
    └ Depiction → TTimelyReceiverFactoryCarrier #41264
       └ DepictionTemplate #53348
          ├ Operators[7] → TCosmeticMvtCarouselOperatorDesc #59061
          │                 OperatorId='radar', OperatedBone='radar', RPM=-20, WaitTimeInSeconds=2.0
          └ DepictionAlternatives: high #70156 / mid #70157 / low #70158
                                   wreckedhigh #70159 / wreckedmid #70160 / wreckedlow #70161
                                   (low 与 wrecked* 的 DisabledOperators 含 'radar')
```

### 6.2 `Unit_AMX_30_ROLAND #18678`（#59544 组，下标 7，60% 扇扫）

```text
Unit_AMX_30_ROLAND #18678
 └ ApparenceModel #21232 → Depiction #34769 → DepictionTemplate #47590
    └ Operators[7] → TCosmeticMvtCarouselOperatorDesc #59544
                     OperatorId='radar', OperatedBone='radar', RPM=20,
                     CoveragePercentage=60.0, WaitTimeInSeconds=3.0
    └ LOD #59538–#59543（high/mid/low/wrecked×3）
```

### 6.3 下标不是 7 的两个例子

- `Unit_ASLAV_S_ANZ #18711` → ApparenceModel #21464 → carrier #34980 → template #47758：10 个 Operators，`[9]=#59544`（另有 `Wheels #58996`、`PointCloud #59085`、`MovementFX`×2）。
- `Unit_Flakpanzer_Gepard_A2 #19046` → template #49372：9 个 Operators（2× Turret），`[8]=#59061`。

## 7. 怎么用 / 怎么改

1. **克隆对象**：想要整圈 → clone `#59061`；想要 60% 扇扫 → clone `#59544`。不要在原地改（见下）。
2. **改参**：`OperatedBone` 写目标骨架的 bone 名（原版全 `radar`）；`RPM` 整数（负=反向）；`WaitTimeInSeconds` 秒；`CoveragePercentage` 百分数（60 = 总扫 60% = ±108°；删掉/0=整圈）。
3. **接上去**：把该单位模板 `Operators[找到的下标]` 换成 clone。不要写死下标（§2.2）。
   - 只 clone operator 后**必须重接** `TDepictionTemplate.Operators` 的对应项；如果只 clone 没接，改 clone 不生效；如果改的原件，32 / 6 个单位一起变。
   - 38 个模板/carrier/module 都对各自单位 1:1，不用克隆整条链（除非要新建单位）。
4. **LOD 名单**：照原版把 `'radar'` 加进 low / wrecked* 的 `TDepictionDescriptor.DisabledOperators`；high/mid 不要加。若只加算子不改名单，低模可能仍会转（未测）。
5. **新单位**：确认该单位的 skeleton 里有你要用的 bone（原版雷达骨叫 `radar`）；加 operator；配 LOD 禁用名单。本类不依赖任何 gameplay descriptor，所以不需要另外接模块/标签。

推荐改法（不改原件的数值示例）：

| 目的 | 克隆源 | 改什么 | 静态预期 |
|---|---|---|---|
| 更快的整圈雷达 | #59061 | `RPM -20 → -60` | 6.3 rad/s=360°/s，1 s/圈 + 2 s 停，周期 3 s |
| 反向整圈 | #59061 | `RPM -20 → +20` | 方向镜像，周期不变 |
| 小扇扫 | #59544 | `CoveragePercentage 60 → 20` | ±36°（总 72°），单程 0.6 s、停 3 s，周期 7.2 s |
| 去掉端点停顿 | #59544 | `WaitTimeInSeconds 3 → 0` | 到 ±108° 立刻折返 |
| 把整圈改成 100% 扇扫 | #59061 | 加 `CoveragePercentage=100.0` | ±180°（总 360°）：先这样一个来回，端停 2 s（和整圈不同：会反向） |

## 8. 坑

- **共享**：`#59061` 32 模板 / 32 单位、`#59544` 6 模板 / 6 单位。原地改会一夜改变 32 / 6 台防空车的雷达观感。先 clone。
- **下标**：31/38 在 `[7]`，但 `[8]` 2 个、`[9]` 5 个。在 `Operators` 里按类找，不要按下标猜。
- **EXE 字段顺序**：schema 列 `RPM, WaitTimeInSeconds, CoveragePercentage`，EXE 注册 `+0x14 RPM, +0x18 Coverage, +0x1c WaitTime`。写二进制 patch 时按后者，否则把待机时间写进覆盖率。
- **Coverage 口径**：是整圆百分数（60=±108°=总 216°），不是 0–1，也不是半角。0/缺省整圈。>100 / 负值无样本。
- **WaitTime 语义**：只是到端点（或整圈归零）后的停顿；不是启动延迟，也不影响角速度。出生立即转（timer 初值 0）。
- **OperatedBone 错 = 静默不动**：静态是「查不到→-1→跳过」，通常无报错。要确认该 LOD 的骨架真有该骨；不同 LOD 的骨名不一定一样（所以原版 low/wrecked 禁 radar）。
- **OperatorId 不是引用**：全库只出现在本类与 DisabledOperators；没有 gameplay Tag / Actions 键。别接到 `TTurretTwoAxisDescriptor.Tag` 之类。
- **DisabledOperators 的 'radar' 不是存在证据**：T-34 也有却没有对象。全库 7,312 条。
- **T-34 无本类**；别把 `TCosmeticRotorPortingDesc`（旋翼）或 `TCosmeticWheelsOperatorDesc` 的属性混进来。
- **TableString 样本是下标**：schema sample `'19808'` 是 strings 下标；NDF 写入用 `'radar'`。
- **CoveragePercentage 1/2 填充是正常**：缺省=0=整圈，不是数据缺失。
- **RPM 是 Int32**；±20 之外无样本。浮点可能被 NDF 类型拒绝。
- **运行时缓存**：`desc+0x20/+0x24` 是 slot7 算出的缓存；若热改 NDF，是否重新调用 0x1491A50 未知（需重载或重启）。
- **未钉死**：OperatorId 是否就是 DisabledOperators 的匹配键、轴是否 Z、LOD 切换后角度是否重置、多算子叠加等 —— 见 §9、§10。

## 9. 测试规格（10 条，全 `not_run`）

> 均为**实验规格**，由 lead 的统一测试通道执行。`expected` 来自 EXE 静态反推（未实测）。

| ID | 状态 | 实验（what） | 预期 / 判读（result） |
|---|---|---|---|
| CMC-T1 | not_run | 整圈基准：#59061 原值（Unit_Shilka #19855 → template #53348.Operators[7]），俯视记录雷达骨 ≥12 s | 120°/s，3.0 s 转 360° + 停 2.0 s，周期 5.0 s；出生立即转；负 RPM 反向 |
| CMC-T2 | not_run | 扇扫基准：#59544 原值（Unit_AMX_30_ROLAND #18678 → template #47590.Operators[7]），记录 ≥20 s | ±108° 往返（总 216°），单程 1.8 s，端点停 3.0 s，周期 9.6 s |
| CMC-T3 | not_run | 克隆 #59544，Coverage 60→20.0；删除/设 0；设 100.0，各接回 #18678 模板 | 20→±36°（0.6 s/腿，周期 7.2 s）；0/缺省→整圈（周期 6 s）；100→±180°（3 s/腿，周期 12 s） |
| CMC-T4 | not_run | 克隆 #59544，RPM 分别设 −20、60、0 | −20 镜像；60→360°/s（0.6 s/腿，周期 4.2 s）；0→静止 |
| CMC-T5 | not_run | 克隆 #59544，WaitTime 3→0.5→0.0；原值 3 时观察是否出生延迟 | 0.5→端点停 0.5 s（周期 4.6 s）；0→立刻折返；出生不延迟，WaitTime 只影响端点 |
| CMC-T6 | not_run | 克隆 #59544；OperatedBone 改不存在的名字；再改同车已有骨（如 Tourelle_01） | 错名→完全不转（静默）；换骨→该骨被驱动（可能和 Turret 打架） |
| CMC-T7 | not_run | (A) Shilka high #70156 的 DisabledOperators 加 'radar'；(B) clone #59544 仅把 OperatorId 改 'radarX'，接回 #47590（low 仍禁 radar） | A：high 停转 ⇒ 按 OperatorId 名匹配；B：low 恢复转 ⇒ 匹配靠 OperatorId；仍不转 ⇒ 不是按名 |
| CMC-T8 | not_run | clone #59061→C（RPM 60），只接回 Shilka #19855 的 Operators[7]；静态回读入边 | 仅 Shilka 变快；#59061 入边 32→31；其余 31 单位仍 20 RPM |
| CMC-T9 | not_run | 克隆 #59061→C1 与 #59544→C2，向 Shilka 模板追加 C2（同骨 radar）；再换到另一骨 | 验证多算子是否共存/同骨覆盖或叠加；原版无样本，只记录结果 |
| CMC-T10 | not_run | 拉远到 low（radar 被禁）再拉近 high；击毁进 wrecked；记角度/方向/timer | low/wrecked 应停转；回 high 后是继续还是重置 0（取决于 runtime 是否重建）未知 |

## 10. 未知项（open_questions）

1. **OperatorId 的消费者**：工厂只把它拷到 runtime+4；它是否就是 DisabledOperators 的匹配键？改名会不会破坏 LOD 禁用？→ CMC-T7。
2. **旋转轴**：矩阵常量像绕局部 Z 的单轴旋转；骨骼绑定姿态/朝向对观感的影响未实测。
3. **更新门控**：是否仅可见时更新、是否受玩法雷达开关/干扰/被摧毁影响？静态 update 只吃 dt，未见到读玩法状态；但 DisabledOperators 之外是否还有门控未知。
4. **32 整圈 vs 6 扇扫的现实含义**：可能对应搜索/跟踪雷达类型，但无 NDF 连线，不能当事实。
5. **边界值**：Coverage >100、负值、极小值，WaitTime 负值；原版只有 60 / 缺省 0、2.0 / 3.0。
6. **LOD / 残骸 / 重生后的状态**：angle/dir/timer 保留还是重建（0/1）？未找到重置路径；→ CMC-T10。
7. **同模板多 carousel**（不同骨/同骨）是否允许、叠加还是覆盖？原版 38 模板每模板恰 1 个。
8. **是否是全部"有雷达天线"的单位**：38 只是 2,204 个地面单位的 1.7%；没有 gameplay『有雷达』字段可全量对照。
9. **OperatedBone 16-bit token 的解析**（0x146DBE0）与缺骨时是否写日志；静态只知道 -1 会跳过。
10. **dt 的来源/单位**：从 `[arg3+0x14]` 读 float，按帧累加；是否恰为秒、暂停/时间加速如何，未实测。
11. **slot7 0x1491A50（缓存换算）何时调用**：疑似加载后一次；热改 NDF 是否重算 `desc+0x20/+0x24` 未知。
12. **视觉精确时长**：1.8 s / 3.0 s / 9.6 s 的实测需 CMC-T1/T2 视频量测（本轮全 not_run）。

## 11. 证据与来源

### 11.1 数据 / 只读重算（`%TEMP%` 脚本，不写仓库）

- 2 对象 `#59061` `#59544`（class_id 181）；9 个属性值；`OperatorId`/`OperatedBone` 全 `'radar'`；`RPM` −20 / 20；`WaitTimeInSeconds` 2.0 / 3.0；`CoveragePercentage` 仅 #59544=60.0。
- 入边 38 条全部 `TDepictionTemplate.Operators`，按对象 32/6，下标 7=31/8=2/9=5；无其它入边；0 ObjectReference 出边。
- 38 模板 → 38 carrier → 38 module → 38 unit（1:1 无共享）；38/5,175、38/14,168、2/196、38/2,204。
- `'radar'` 字符串：本类 2+2、`DisabledOperators` 7,312（low/wrecked* 档）；38 模板的 low/wrecked* 152 条禁、high/mid 0。
- 共现：Turret 40、MovementFX 43、CaterpillarTrack 32、Wheels 6、PointCloudProvider 5；Operators 长度 8:31 / 9:2 / 10:5。
- T-34 #19914 全链 0 个本类；但它的 DisabledOperators 里也有 'radar'。
- 复核脚本（`%TEMP%`，只读）：`carousel_dump.py`、`carousel_refs.py`、`carousel_refs2.py`、`carousel_units.py`、`carousel_chains.py`、`car_radar.py`、`car_lod.py`、`car_groups.py`、`car_t34.py`（数据面）；`car_rtti.py`、`car_dis.py`、`car_dis2.py`、`car_hier.py`、`car_names.py`、`car_reg.py`、`car_reg2.py`、`car_reg3.py`、`car_xr2.py`、`car_consts.py`、`car_rotmat.py`（EXE 面）。

### 11.2 EXE 静态（只读 pefile + capstone；未启动）

- RTTI / COL / vtable / 继承链（§4.1）；字段注册偏移与构造器（§4.2）；工厂 0x1490350（§4.2）；换算 0x1491A50（§4.2）；骨骼解析 0x1495510（§4.3）；update 0x148D1E0 与常量（§4.4）；旋转矩阵 0x541130（§4.4）。
- 这轮没有做游戏内/内存实测；所有「预期」都是静态推导。

### 11.3 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案字段规范）
- [schema_reference.json：TCosmeticMvtCarouselOperatorDesc](../../../data/reports/schema_reference.json)（2 对象 / 5 属性 / fill / samples）
- [TDepictionTemplate.json](../../../data/modules/deep/TDepictionTemplate.json)（Operators 14,168 项 / 196 对象 / 16 类；MvtCarousel 38）
- [TDepictionDescriptor.md](./TDepictionDescriptor.md)（DisabledOperators 的 radar 7,312；"radar 是 38 个 MvtCarousel 的 OperatorId"）
- [TCosmeticChassisPortingDesc.json](../../../data/modules/deep/TCosmeticChassisPortingDesc.json) / [TCosmeticRotorPortingDesc.md](./TCosmeticRotorPortingDesc.md) / [TCosmeticTurretOperatorDesc.json](../../../data/modules/deep/TCosmeticTurretOperatorDesc.json) / [TGfxDescriptorChassis.json](../../../data/modules/deep/TGfxDescriptorChassis.json)（同族档案格式、EXE 方法学、对比）
- `docs/modules/03-visual.md`（查过：无 Carousel/MvtCarousel 词条）
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L15544–15545（本类 / runtime RTTI 名；L15495–15500 是 operator 容器 traits）
- [DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) L258–272（Operators 列表与部分算子；未列 MvtCarousel）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/{visuals,effects,units,movement-sensors,missiles}.md`（查过：无 operator / MvtCarousel / CoveragePercentage 字段说明）
- `archive/shelved/bigmek_data/schema/Unit_Shilka_full.json`（#59061 的原样属性；BigMek 旧表另计本类 40，疑旧导出口径，以当前 everything 的 38 为准）
- 本机 `WarGame3.exe`（只读静态）与 `data/ndf/everything.ndfbin`（只读）
- web_search（多组关键词：`TCosmeticMvtCarouselOperatorDesc`、`MvtCarousel Wargame`、`WGRD MvtCarousel radar operator`、`CoveragePercentage WaitTimeInSeconds radar Wargame`、`WGRD radar dish rotates animation modding`）——**无相关命中**；只返回泛泛的红龙资料、ModdingSuite 与一个通用 Modding guide（`docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/...`，讲 NDF 路径，无本类）。
- 本档所有地址为 VA，imagebase 0x400000；EXE `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- web_search 关键词（多组）：'TCosmeticMvtCarouselOperatorDesc'、'MvtCarousel Wargame'、'WGRD MvtCarousel radar operator'、'CoveragePercentage WaitTimeInSeconds radar Wargame'、'WGRD radar dish rotates animation modding' —— 无相关命中；只返回泛泛的红龙资料/ModdingSuite 与一个通用 Modding guide（https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic，讲 NDF 路径，无本类）。
