# TMacroActionDescriptor_Reco · 战略 AI 宏动作描述符·侦察

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-macro-reco` · 状态 **needs_test** · 置信度 **推测**
>
> 机器可读版：[`data/modules/deep/TMacroActionDescriptor_Reco.json`](../../../data/modules/deep/TMacroActionDescriptor_Reco.json) · schema：`data/reports/schema_reference.json:28398–28498`
>
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B；126,019 对象 / 375 类 / 1,996 属性；SHA-256 `6b829a65…`）；`data/orig/WarGame3.exe.orig` 只读 pefile/capstone；`archive/shelved/reverse_engineering/re_rtti.txt`。**本次未启动游戏、未改 NDF、只写本档的两个文件。**

## 0. 一句话

**TMacroActionDescriptor_Reco 是战略 AI（IAStrat）的「侦察」宏动作描述符**：4 个对象（#120481–#120998）被 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 的 **8 个槽**引用（8 个不同生成器、4/4 对象全被引用）；其中 3 个 **Gen9 全功能对象**（Recon_Marine / Reco_neutre / Recon_Mixte）用 `PoolModelList` 从 4 个侦察兵种池（5 条引用 / 3 种 tuple）选兵，一致写 `ProdProperties=[1,6]`、`NumberOfMacro=1`、`MaintainForever=True`、`MaintainDescriptor=True`、`MaxNumberOfReco=10`；第 4 个 `#120998 Reco_Maintain` 只写 `GenerationType=4`。经 Origine 门控 **8/41** 个策略可达（其中 **7** 个被 TIASkirmishList 选中）；T-34 闭包 **0 命中**。

**关键数字**：**4** 对象 / **7** 声明属性 / 形态 **3 + 1** / 入边 **8** 槽→**8** 生成器 / 出边 **5**→**4** 池→**3** tuple / 可达 **8** 策略（**7** 被选中） / 无 0 入边 Reco / T-34 **0**。

> **先纠正三点**：① `PoolType` **不是** Reco 的声明属性（7 个声明属性里没有它；兄弟类才有）；② `MaintainDescriptor` 只在 Reco 的 NDF 声明里出现（EXE 基类给所有宏子类留了 +0x45 槽，但别的宏类 NDF 不声明）；③ `Reco` 不是 `TStrategicActionConstantsDescriptor` 的 `ReconnaissanceAerienne`，也不是 `TEnumUnitTypeForPool` 的 `Recon`（兵种索引 59）。

## 1. 数据速览

| 项 | 结果 |
|---|---|
| class index | **343**（`TMacroActionDescriptor_Reco`） |
| 实例数 / 排名 | **4**；按实例数排 **176/375**；10 个宏类里倒数第二（Harass 1 最少） |
| id | **120481, 120490, 120541, 120998**（4 段，跨度 518 个 id 中缺 514；必须按 class idx 过滤） |
| 顶层 / 导出 | **4/4 top-level**；**4/4** 有唯一 EXPR 导出；全树 15,874 条路径无重复：`$/GFX/Everything/Recon_Marine`、`Reco_neutre`、`Recon_Mixte`、`Reco_Maintain` |
| 普通名字 | **没有** `ClassNameForDebug` / `_ShortDatabaseName` / 字符串属性；辨认对象只能用 EXPR 名 |
| 声明属性 | **7**：GenerationType, ProdProperties, PoolModelList, NumberOfMacro, MaintainForever, MaintainDescriptor, MaxNumberOfReco（prop id 1880–1886） |
| 入边 / 出边 | 入 **8** 条（只来自 `GeneratorList`；8 个生成器、4 个 target）；出 **5** 条（只到 `TPoolModel`；4 个池） |
| 形态 | Gen9 全功能 **3** + Gen4 裸 Maintain **1** = 4（没有 PoolType 模式） |
| 完整签名数 | **2** 种（见 §3） |
| 填充 | GenerationType **4/4**；其余 6 个字段各 **3/4** |

数据 fingerprint：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 顶层）。2026-12-22 只读重算。

## 2. 它做什么：对象图、运行时类与证据

```text
TIAGeneralStrategy #…（41 个：FirstGenerator / TransitionList）
   → TSequenceGeneratorDescriptor_Wargame（152 个）
      → GeneratorList（1,054 项）
         → TMacroActionDescriptor_Reco（4 个对象；8 槽 / 8 生成器）
            ├─ Gen9 全功能 ×3：GenerationType=9, Prod[1,6], PoolModelList, Num1, MaintainForever, MaintainDescriptor, MaxNumberOfReco=10
            │    ├─ 120481 Recon_Marine → [120615 PoolModel_Reco_Marine_Skirmish]
            │    ├─ 120490 Reco_neutre → [120627 PoolModel_NeutralReco, 120628 PoolModel_MarineReco, 120629 PoolModel_BackupReco]
            │    └─ 120541 Recon_Mixte → [120627 PoolModel_NeutralReco]
            └─ Gen4 裸 Maintain ×1：120998 Reco_Maintain（只有 GenerationType=4）
```

**静态证据（全库 385,812 条 ObjectReference 递归扫描）**：本类 target 的入边 8 条，100% 来自 `TSequenceGeneratorDescriptor_Wargame.GeneratorList`，无其它类/属性；出边 5 条，100% 是 `PoolModelList → TPoolModel`（class index 346）。`ProdProperties` 是枚举整数列表、不产生引用。

**运行时类（RTTI，不是 NDF 实例）**：`TMacroAction_Reco`（re_rtti 12041）、`TTreeGenerator_Reco`（12078）、`TTreeGenerator_GroupReco`（12042）、`TRecoMissionManager`（11958）、`TActionIA_MultipleReco`（11765）、`TActionIA_SelectRecoPoint`（11772）、`TCondition_RecoPointIsInteresting`（11814）、`TCondition_RecoPointSelected`（11815）；描述符类 `TMacroActionDescriptor_Reco`（12010），基类 `TMacroActionDescriptor_Wargame`（12005）/`TMacroActionDescriptor`（12006）。推断：AI 在某状态（generator）里遇到 Reco 描述符时，会由“侦察任务管理器”选一个 RecoPoint、派侦察单位执行/维持侦察任务；`MaxNumberOfReco` 可能限制这类任务数量。**没有函数级数据流证实**。

**EXE 注册（只读 pefile+capstone）**：类名 VA 0x19f4de0 ← .text 0x10471b3（类注册函数 **0x1047150**；push size **0x4c**、ctor **0x10672d0**、结果存 `[0x2058d04]`）；`MaxNumberOfReco` VA 0x19f4dfc ← 0x107421c（字段注册函数 **0x1074210**，offset **+0x48**，工厂 0x544760 同 `NumberOfMacro` → Int32）。基类注册函数 **0x10742b0** 注册 10 个公共槽：GenerationType +0x0c、ProdProperties +0x10、PoolModelList +0x20、PoolType +0x30、LaunchASAP_RatioMin +0x34、RatioMax +0x38、WithdrawalFactor +0x3c、NumberOfMacro +0x40、MaintainForever +0x44、MaintainDescriptor +0x45。实例 ctor 0x10672d0 分配 0x4c、调基类 ctor 0x1023b20、写 vtable 0x19f4d10、`0x1067320: mov dword ptr [esi+0x48],0`；基类 ctor 把 +0x0c..+0x45 全部清 0。**NDF 的 Reco 只声明基类 10 个槽中的 6 个（没有 PoolType/LaunchASAP/RatioMax/WithdrawalFactor）+ 子类 MaxNumberOfReco。**

**EXE 字符串**：类属性块 0x15f41e0 `TMacroActionDescriptor_Reco` → 0x15f41fc `MaxNumberOfReco` → 之后是二进制；0x15f42e0 起是 `TMacroActionDescriptor_Supply` 的块。基类属性名块 0x15f4568 `GenerationType` … 0x15f45f8 `MaintainDescriptor` … 0x15f460b。**本类没有专属调试消息串**（没有 Reco 的报错/提示文案）。

**其它含 Reco 的 EXE 字符串（可能相关，未证）**：`OneRecoForXCaptures`（0x15b5ee8）、`OneRecoForXAttacks`（0x15b5efc）、`RetourSurPositionDesRecosActif`（0x15b5778）、`DistanceMinimumVisionBatimentReco`（0x15b508c）。它们没有 NDF 同名属性/字符串。0x15c9cbc 起 `TStrategicActionConstantsDescriptor` 的 `ReconnaissanceAerienne`（`_Prix`/`_Effect_Otan`/`_Effect_Pacte`/`_NbActionInitialInShop`）是**另一系统**（战略层的空中侦察行动），此处不混。

## 3. 两种形态（3 + 1）

| 形态 | 数量 | ids | 字段形状 | 可达策略 |
|---|---:|---|---|---|
| **Gen9 全功能 + PoolModelList** | 3 | 120481, 120490, 120541 | 7 个声明属性全写：Gen9, Prod[1,6], PoolModelList（1 或 3 池）, Num1, MaintainForever=True, MaintainDescriptor=True, MaxNumberOfReco=10 | 120481→3、120490→3、120541→2 |
| **仅 GenerationType（Gen4 Maintain 裸）** | 1 | 120998 | 只有 GenerationType=4；其余 6 字段全无 | 0 |

- **三个 Gen9 对象的标量字段完全相同**（Gen9, Prod[1,6], Num1, MaintainForever=True, MaintainDescriptor=True, MaxNumberOfReco=10）；彼此只在 id / EXE 名 / `PoolModelList` 上不同。
- 第 4 个 `#120998 Reco_Maintain` 与全族 7 个 Gen4 对象同型：**只写 GenerationType**。
- **没有 PoolType 模式**：Reco 的 NDF 声明里根本没有 PoolType（不是 4 个都缺省——是字段不存在）。本类也没有 33+14+3 那种教程/部署分支；非 Maintain 的 3/3 全带 PoolModelList。
- 属性存在签名（精确）：

| 签名 | 数量 | ids |
|---|---:|---|
| `(Gen,Prod,PoolList,Num,MaintainForever,MaintainDescriptor,MaxNumberOfReco)` | 3 | 120481, 120490, 120541 |
| `(Gen) only` | 1 | 120998 |

## 4. 七个声明属性

### 4.1 `GenerationType`（Int32 / enum TMacroActionGenerationType；prop 1880；4/4）

**值分布**：**9:3**（120481/120490/120541）、**4:1**（120998）。唯一 4/4 必填字段。

**语义（推断）**：生成模式枚举。9 是全库宏类里唯一只在 Reco 出现的值（3 个对象全是全功能 Reco）；4 是全族共享的 **Maintain** 值：全库 7 个 Gen4 对象全部只写 GenerationType、名字全含 Maintain（#120569 Capture_Maintain、#120570 Attack_Maintain_EvenNotLaunched、#120571 Supply_Maintain、#120630 Defense_Maintain_EvenNotLaunched、#120656 Airstrike_Maintain_EvenNotLaunched、#120998 Reco_Maintain、#120999 Supply_Maintain_DEF）。所以 9≈“常规侦察”、4≈“维持（既有任务）”是最自然的读法；**枚举成员名在 NDF/EXE 中都读不到**。

**改法**：照 donor 整份克隆。新建常规侦察用 9；要复刻 Maintain 必须照 #120998 只留 GenerationType=4 并删掉其余 6 个字段。不要给其它宏类写 9（9 全库只有这 3 个对象）。见 RECO-T1。

### 4.2 `ProdProperties`（List<TProdProperty>；prop 1881；3/4）

**分布**：`[1,6]`×3；缺省×1（仅 120998）。NDF 值是 Int32 列表（不是 ObjectReference），RTTI 类型是 `evector<W4Type@TProdProperty>`（11914–11917、12104）。

**语义（未知）**：生产属性枚举；成员名/含义不可读。跨类：Capture 常规也用 `[1,6]`（22 个）、Supply/Harass 用 `[2,6]`、Attack 主流 `[2,4,6,8]`、Test `[1,7]`、AirStrike/Deploy 多 `[1]`。Reco 只写 `[1,6]`，且 3 个 Gen9 全同。

**改法**：照 donor 抄 `[1,6]`；不要从 Attack/Supply 搬。不是 bitmask（列表能装 6 不是 2 的幂）；不是引用。见 RECO-T6。

### 4.3 `PoolModelList`（List<ObjectReference→TPoolModel>；prop 1882；3/4）

**分布**：len1×2（120481、120541）、len3×1（120490）、缺省×1（120998）。3 个对象共 **5 条引用 → 4 个不同 TPoolModel → 3 种 tuple**；target class index 346，0 个 class mismatch；无空表、无重复项、无超过 3 项。

- `120481 Recon_Marine` → `[120615 PoolModel_Reco_Marine_Skirmish]`（Σ30，1 元素 120826，TP `[10 AntishipHelicopter, 58 RECOheli]`）
- `120490 Reco_neutre` → `[120627 PoolModel_NeutralReco, 120628 PoolModel_MarineReco, 120629 PoolModel_BackupReco]`（Σ 30 / 300 / 30）
- `120541 Recon_Mixte` → `[120627 PoolModel_NeutralReco]`（Σ30）
- `120998` 无（Gen4 裸 Maintain）

**共享**：120627 被 120490 与 120541 两个宏共享；120615/120628/120629 各被 1 个宏用；4 个池的 macro_classes 都只有 Reco（是 Reco 专用池）。池内元素是 TPoolModel 的 ModelList（见 §6.3）；要改元素/价格需连 TPoolModel、TPoolElement 一起克隆。

**改法**：换引用只需克隆宏并改内联列表项（target class idx 346）；**不要填 wrapper**（TEugBListPBaseClass 125970/126009/126017 虽然 tuple 相同，但是另一个类，且入边 0）。列表长度/顺序语义未测（RECO-T3）。

### 4.4 `NumberOfMacro`（Int32；prop 1883；3/4）

**分布**：1×3；缺省×1（120998）。全族 8/10 类有它（Wait/Test 没有）；Attack/Defense 有 2 的原版样本、Capture 有 2/3；**Reco 只有 1**。

**语义（推断）**：一个描述符要生成/处理的“宏动作”份数（与 MaxNumberOfReco 不同字段）。没有样本能证明 Reco 的份数语义；不要与 GeneratorList 重复或 MaxNumberOfReco 混。见 RECO-T5。

### 4.5 `MaintainForever`（Bool；prop 1884；3/4）

**分布**：True×3；缺省×1（120998）；无 False。同名字段还在 Attack(2)、Defense(1)、Supply(6)。

**语义（推断）**：永久维持——True 表示该宏一直保持、不自动结束（名字＋兄弟类推断）。3 个 Gen9 对象全部 True。它与 `MaintainDescriptor` 在 3/3 个对象上完全同时出现，**原版数据无法分辨两者差异**。见 RECO-T4。

### 4.6 `MaintainDescriptor`（Bool；prop 1885；3/4）

**分布**：True×3；缺省×1（120998）；无 False。**全 375 类里只有 TMacroActionDescriptor_Reco 的 NDF 声明这个字段**（property 1885 唯一）。

**EXE 事实**：基类注册 0x10742b0 在 +0x45 注册了 `MaintainDescriptor` bool（所有宏子类对象都有这个槽），但其它 9 个宏类的 NDF 类属性表里没有它。

**语义（未知）**：字面“maintain descriptor”：把该描述符标成维持型/保留型。为何只在 Reco 写、为何与 MaintainForever 完全共线，未证。

### 4.7 `MaxNumberOfReco`（Int32；prop 1886；3/4）

**分布**：**10×3**；缺省×1（120998）。**全库唯一字段**：只有 TMacroActionDescriptor_Reco 声明（property 1886）。

**语义（推断）**：Reco 专属上限，最可能是“最多同时进行的侦察任务数/可选的 RecoPoint 数”。旁证：RTTI 的 `TActionIA_MultipleReco`、`TRecoMissionManager`；EXE 常量名 `OneRecoForXCaptures` / `OneRecoForXAttacks`。没有代码级证据。

**EXE 事实**：字段注册函数 0x1074210 把它注册到 **+0x48**（工厂 0x544760，与 NumberOfMacro 同一个工厂 → Int32）；类注册函数 0x1047150 的 `push 0x4c` 说明对象大小 0x4c（基类 0x48 + 本字段 4）；实例 ctor 0x10672d0 把 `[esi+0x48]` 清 **0**（基类 ctor 0x1023b20 也把所有基类标量清 0）。**若克隆后删掉该字段，内存默认是 0，不等同于原版的 10。**

## 5. 取值分布与强相关

| 属性 | 分布 | 读法 |
|---|---|---|
| GenerationType | 9:3、4:1 | 9=Gen9 全功能（Reco 专属值）；4=全族 Maintain 裸值 |
| ProdProperties | [1,6]:3、缺 1 | 3 个 Gen9 全同；Maintain 无 |
| PoolModelList | len1:2、len3:1、缺1 | 5 refs → 4 pools → 3 tuples |
| NumberOfMacro | 1:3、缺1 | 只见过 1 |
| MaintainForever | True:3、缺1 | 无 False；Gen9 全 True |
| MaintainDescriptor | True:3、缺1 | 仅 Reco 声明的字段；Gen9 全 True |
| MaxNumberOfReco | 10:3、缺1 | 只见过 10；ctor 默认 0 |

**最有用的相关**：3 个 Gen9 对象的所有标量值完全一致，**只有 id/名字/PoolModelList 不同**。所以“角色差异”只可能来自池（以及它所在的策略/生成器），不是来自数值字段。

| 对象 | 池 tuple | Σ | 可达策略（被 TIASkirmishList 选中的） |
|---|---|---|---|
| 120481 Recon_Marine | [120615] | 30 | 119945,119954,119955（全选中） |
| 120490 Reco_neutre | [120627,120628,120629] | 360 | 119946,119947（选中）,121070（0 入边） |
| 120541 Recon_Mixte | [120627] | 30 | 119952,119953（选中） |
| 120998 Reco_Maintain | — | — | 0 |

## 6. 引用、共享、可达性

### 6.1 入边：只有 GeneratorList（8 个槽 / 8 个不同生成器 / 4 个对象）

| generator | len | Reco 槽（0 基） | GeneratorList（类序） | 策略 / 角色 |
|---|---:|---:|---|---|
| 120099 | 4 | 3 | `[120480 Capture, 120315 Supply, 120315 Supply, 120481 Reco]` | 119945 AI Attack（solo[19]）；FirstGenerator；origin_only |
| 120103 | 7 | 6 | `[120487 Capture, 120322 Deploy, 120488 Defense, 120489 Attack, 120315 Supply, 120315 Supply, 120490 Reco]` | 119946 AI Attack（solo[20]）；FirstGenerator；origin_only |
| 120108 | 5 | 4 | `[120497 Capture, 120322 Deploy, 120498 Attack, 120315 Supply, 120490 Reco]` | 119947 AI Attack（solo[21]）；FirstGenerator；origin_only |
| 120290 | 8 | 7 | `[120537 Capture×3, 120538 Deploy, 120539 Attack, 120540 Supply×2, 120541 Reco]` | 119952/119953 AI Defense Progressive（cfg[1][1..4]）；FirstGenerator（first_refs 2）；origin_only |
| 120305 | 6 | 5 | `[120553 Capture×2, 120554 Attack, 120555 Supply×2, 120481 Reco]` | 119954/119955 AI Defense Progressive（cfg[2][1..4]）；FirstGenerator（first_refs 2）；origin_only |
| 121071 | 8 | 5 | `[120312 Capture, 120313 Attack×4, 120490 Reco, 120314 Deploy, 120315 Supply]` | 121070（未解析；0 入边）；FirstGenerator；first_only |
| 121072 | 5 | 2 | `[120569 Capture, 120570 Attack, 120998 Reco, 120346 AirStrike, 120571 Supply]` | 无策略；not_in_strategy_graph |
| 121073 | 6 | 2 | `[120569 Capture, 120570 Attack, 120998 Reco, 120571 Supply, 120346 AirStrike, 120312 Capture]` | 无策略；not_in_strategy_graph |

- 8 个槽 → 8 个不同生成器（每生成器 1 个 Reco，无重复）；4 个 Reco 对象全被引用（无 0 入边）。8/1,054 = **0.76%** 的 GeneratorList 项；8/152 = 5.3% 的生成器含 Reco。
- **位置**：5/8 在末位（120099/120103/120108/120290/120305），0 个首位；slot idx 分布 2:2、3:1、4:1、5:2、6:1、7:1。
- **6 个在策略图内的生成器全部是各自策略的 FirstGenerator**（120099/120103/120108/120290/120305/121071），`first_refs` 1/1/1/2/2/1；Reco 从未出现在中间状态（transition Destination 之后的 generator）的列表里。
- 8 个生成器里 **6 个**属于策略图内的可达生成器（见 §6.5）；121071 属于 0 入边策略 121070；121072/121073 不在任何策略的 TransitionList（只看孤儿边）。

### 6.2 出边：只有 PoolModelList → TPoolModel（5 条 → 4 个池）

- `120481` → 1 条：120615。`120490` → 3 条：120627, 120628, 120629。`120541` → 1 条：120627。`120998` → 0。
- 5 条全部 target class index **346**（TPoolModel），0 个 mismatch；4 个不同池占全库 84 个 TPoolModel 的 4.8%；tuple 3 种：`(120615)`、`(120627,120628,120629)`、`(120627)`，各 1 个宏。
- 4 个池全部只被 Reco 宏引用（macro_classes 都是 `[Reco]`）；但还各有 1–2 个 `TEugBListPBaseClass` wrapper 引用（见 §6.4）。

### 6.3 池内容（TPoolModel → TPoolElement）

| 池 id | 导出名 | PoolType | 元素 | Price / Nb | Required / FixedNb | TypePriority（0 基枚举名） | TransportTypePriority | ΣPrice×Nb | 宏 | wrapper |
|---|---|---:|---|---|---|---|---|---:|---|---|
| 120615 | `PoolModel_Reco_Marine_Skirmish` | — | 120826 | 30 / 1 | True / True | [10 AntishipHelicopter, 58 RECOheli] | — | 30 | 120481 | 126009 |
| 120627 | `PoolModel_NeutralReco` | — | 120872 | 30 / 1 | True / True | [15 ArmoReco, 58 RECOheli, 59 Recon, 47 InfReco, 29 ElInfRec] | [41 IFV, 3 APC, 67 TranspHeli] | 30 | 120490,120541 | 125970,126017 |
| 120628 | `PoolModel_MarineReco` | **2** | 120873 | 300 / 1 | True / True | [31 EscortBoat, 26 CostalSupport, 40 GUN_ship] | — | 300 | 120490 | 125970 |
| 120629 | `PoolModel_BackupReco` | — | 120874 | 30 / 1 | True / True | [15 ArmoReco, 58 RECOheli, 59 Recon, 47 InfReco, 29 ElInfRec] | [41 IFV, 3 APC, 67 TranspHeli] | 30 | 120490 | 125970 |

- **120627 与 120629 是内容完全相同的两份池**（TPoolModel.json `content_duplicates` 的 `[120627,120629]`；120872 与 120874 六字段一致）。原版不合并；名字 BackupReco 暗示后备用途。
- 120628 是唯一 `PoolType=2` 的池，元素是海军类别（EscortBoat / CostalSupport / GUN_ship）且 Σ=300（比另 3 个贵 10 倍）。别与 `TMacroActionDescriptor_*.PoolType` 混淆——Reco 没有那个字段。
- 4 个元素都 `Required=True`、`FixedNb=True`、`Nb=1`；`TypePriority` 是 TEnumUnitTypeForPool（#125806.Values，70 项，0 基）的有序偏好；TTP 只取 3 APC / 41 IFV / 67 TranspHeli。枚举名读法见 TPoolElement 深档 §4。

### 6.4 wrapper（TEugBListPBaseClass）：同 tuple 但无入边

| wrapper id | 导出名 | Value（池 id） | 对应宏 |
|---|---|---|---|
| 125970 | `PoolModelList_RecoNeut` | [120627,120628,120629] | 120490 |
| 126009 | `PoolModelList_Recon_Marine_Standard` | [120615] | 120481 |
| 126017 | `PoolModelList_Recon_Mixte_Standard` | [120627] | 120541 |

3 个 wrapper 都是顶层、**入边 0**；宏的 `PoolModelList` 是宏对象的内联 ObjectReference 列表，**不引用 wrapper**。wrapper 只是恰好与 3 个 Gen9 宏的 tuple 相同的 `TEugBListPBaseClass` 列表（全库 62 个之一）。**不要把它填进宏的 PoolModelList**（target class 会对不上）。

### 6.5 可达性、0 入边策略与孤儿链

- **Origine 门控假设**（沿用 `TSequenceGeneratorDescriptor_Wargame` 深档；从未实测，IAGST-T2）：从每个 `TIAGeneralStrategy.FirstGenerator` 出发、只沿该策略自己的 `TransitionList` 做 BFS。
- **8/41 个策略可达 Reco**：119945, 119946, 119947, 119952, 119953, 119954, 119955, 121070。其中 **7 个被 TIASkirmishList 选中**（入边 11 槽）：119945 solo[19]、119946 solo[20]、119947 solo[21]、119952 cfg[1][1..3]、119953 cfg[1][4]、119954 cfg[2][1..3]、119955 cfg[2][4]；**121070 是 0 入边策略**（`tias_referenced=false`，hash `7948190870992734` 未解析）。
- **33/41 策略没有可达 Reco**。按名字：只有 3/10 个 AI Attack（119945–119947）与 4/9 个 AI Defense Progressive（119952–119955）带 Reco；其余命名策略都没有。
- **120998 Reco_Maintain 不可达**：它只被 121072/121073 引用；这两个生成器 `not_in_strategy_graph`、不是任何策略的 FirstGenerator、不是任何策略 TransitionList 边的端点。它们只被两条**孤儿 transition** 引用：
  - **121074**：Origine 121071 → Destination 121072；Condition 121075 `TSequenceCondition_Phase`（PhaseType=2）。
  - **121077**：Origine 121072 → Destination 121073；Condition 121076 `TSequenceCondition_Wait`（Time=240）。
  - 两条都**不在任何策略的 TransitionList** 里（全库 50 条孤儿之二；TSequenceGenerator 深档“孤儿 50 条”表 L710–711）。121074 的 Origine 121071 是 121070 的 FirstGenerator：看起来有一条 121071→121072→121073 的“AI Attack + Reco_Maintain”链，但未接线。
- **策略 121070**：`StrategyName` hash 7948190870992734（未解析）、FirstGenerator 121071、TransitionList `[119957,119958]`（与 119926 相同）、`inbound_slots=0`、`reachable_nodes_from_first=1`。121071 的 GeneratorList 是 119956 的列表 + 120490 Reco（8 项 vs 7 项）。121070 只有 FirstGenerator 本身可达；其 TransitionList 的两条边 Origine 还是 119956（不是 121071）。

### 6.6 兄弟类对照（全部 TMacroActionDescriptor_*）

| 类 | 对象 | 属性数 | GenerationType | PoolModelList 对象/引用 | PoolType | 备注 |
|---|---:|---:|---|---|---|---|
| Capture | 50 | 10 | 1:31,7:9,2:7,8:2,4:1 | 33 obj/55 refs | 31:5,32:4,33:4,34:1 | 对照；独有 CaptureType/CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CommandUnitStayStill |
| Attack | 43 | 10 | 1:37,7:3,8:1,4:1,6:1 | 29 obj/107 refs | 11:4,12:5,13:3 | LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/TargetSelection/MaintainForever；ProdProperties 典型 [2,4,6,8] |
| Defense | 22 | 9 | 1:15,8:3,5:2,4:1,7:1 | 12 obj/29 refs | 11:2,12:2,13:2 | LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever |
| AirStrike | 19 | 6 | 1:15,8:2,7:1,4:1 | 14 obj/20 refs | 81:1,82:1 | TargetSelection；ProdProperties 全 [1] |
| Wait | 17 | 2 | 7:15,1:2 | 0 | — | 只有 GenerationType+Duration |
| Test | 14 | 4 | 3:14 | 0 | — | 全部 GenerationType=3；ProdProperties [1,7]；TestType+TargetSelection |
| Deploy | 13 | 5 | 7:13 | 10 obj/15 refs | 1:3 | 全部 Gen7；ProdProperties [1] |
| Supply | 10 | 6 | 1:8,4:2 | 6 obj/12 refs | 61:2 | MaintainForever 6；ProdProperties [2,6]；Gen4 的 120571 是 Supply_Maintain |
| Reco | 4 | 7 | 9:3,4:1 | 3 obj/5 refs | — | 本档；Reco 独有 MaxNumberOfReco；MaintainDescriptor 只在本类 NDF 声明（EXE 基类槽 +0x45）；Gen9 专属；无 PoolType |
| Harass | 1 | 4 | 1:1 | 1 obj/6 refs | — | 唯一 #120995；0 次 GeneratorList 引用；ProdProperties [2,6] |

要点：**Reco 是唯一有 `MaxNumberOfReco` 的类**；`MaintainDescriptor` 只在 Reco 的 NDF 声明（EXE 基类都有槽）；`MaintainForever` 与 Attack/Defense/Supply 共享；Gen9 是 Reco 专属。Reco **没有** PoolType，没有 Capture 的 5 个专属字段，也没有 Ratio*/LaunchASAP/WithdrawalFactor/TargetSelection/TestType/Duration。Harass 唯一 1 个对象且 0 次 GeneratorList 引用。

## 7. 典型样本

### 7.1 `#120490 Reco_neutre` — 最丰富/最常用：3 池 Reco

**值**：Gen9; Prod[1,6]; Num1; MaintainForever=True; MaintainDescriptor=True; MaxNumberOfReco=10; `PoolModelList=[120627 NeutralReco(Σ30), 120628 MarineReco(Σ300, PoolType=2), 120629 BackupReco(Σ30)]`。

**上下文**：3 槽 / 3 生成器 / 3 可达策略：`#120103` 第 7 项（119946 AI Attack 的 FirstGenerator）、`#120108` 第 5 项（119947 AI Attack）、`#121071` 第 6 项（121070）。是 4 个对象里生成器槽最多、池最全的 donor；被 wrapper 125970 同 tuple 包裹。

### 7.2 `#120481 Recon_Marine` — 海军/反舰直升机色：单池 [120615]

**值**：Gen9; Prod[1,6]; Num1; MaintainForever=True; MaintainDescriptor=True; MaxNumberOfReco=10; `PoolModelList=[120615]`；池元素 120826 Price30/Nb1/FixedNb/Required、`TypePriority=[10 AntishipHelicopter, 58 RECOheli]`、无 TTP、Σ30。

**上下文**：2 槽 / 2 生成器 / 3 可达策略：`#120305` 第 6 项（119954/119955 AI Defense Progressive 的 FirstGenerator）、`#120099` 第 4 项（119945 AI Attack 的 FirstGenerator）。同 tuple wrapper 126009。

### 7.3 `#120541 Recon_Mixte` — 单池中性 Reco；119952/119953 的 FirstGenerator 共享对象

**值**：Gen9; Prod[1,6]; Num1; MaintainForever=True; MaintainDescriptor=True; MaxNumberOfReco=10; `PoolModelList=[120627]`；元素 120872 Price30/Nb1，`TypePriority=[15 ArmoReco, 58 RECOheli, 59 Recon, 47 InfReco, 29 ElInfRec]`，`TTP=[41 IFV, 3 APC, 67 TranspHeli]`，Σ30。

**上下文**：1 槽 / 1 生成器 / 2 策略：#120290 第 8 项（末位），120290 是 119952、119953 的共享 FirstGenerator（`first_refs=2`）。名字 Mixte 但只有中性陆上侦察池（120628 不在列表里）。同 tuple wrapper 126017。

### 7.4 `#120998 Reco_Maintain` — 唯一 Gen4，0 可达策略

**值**：Gen4 only（只有 GenerationType=4）。

**上下文**：2 槽 / 2 生成器 / 0 策略：`#121072` 第 3 项、`#121073` 第 3 项；两个生成器只靠孤儿 transition 121074 / 121077 连着（121071→121072→121073），不在任何策略的 TransitionList。改它看不到正常 skirmish 效果（除非引擎全局消费孤儿 transition，未测）。

### 7.5 121071 vs 119956：只差一个 Reco 的开局清单

- 119956（119926 AI Attack 的 FirstGenerator）：`[120312 Capture, 120313 Attack×4, 120314 Deploy, 120315 Supply]`（7 项）
- 121071（121070 的 FirstGenerator）：`[120312 Capture, 120313 Attack×4, 120490 Reco, 120314 Deploy, 120315 Supply]`（8 项；插入 120490 Reco）
- 即把 Reco 插在 Attack×4 与 Deploy 之间；121070 的 TransitionList 仍抄 119926 的 `[119957,119958]`。这像是“给 AI Attack 的开局加一条 Reco”的试验/未完成策略（121070 0 入边）。

## 8. 怎么用 / 怎么改

1. **定位**：按 class index **343** 过滤（4 个 id：120481, 120490, 120541, 120998，id 不连续，跨度 518）。没有 ClassNameForDebug；用 EXPR 名 `$/GFX/Everything/Recon_Marine`、`Reco_neutre`、`Recon_Mixte`、`Reco_Maintain` 认对象。它不是单位模块：`/unit` 的 T-34 闭包（295 对象/107 类）0 命中，`data/editor/project.json` 也没有 Reco；只能走表编辑器 / NDF 脚本。
2. **选 donor**：只要陆上侦察 → `#120541 Recon_Mixte`（单池 [120627]，最干净）；陆+海 → `#120490 Reco_neutre`（3 池 [120627,120628,120629]，首选）；海军/反舰直升机色 → `#120481 Recon_Marine`（[120615]）；复刻 Gen4 裸 Maintain → `#120998`（只有 GenerationType=4）。
3. **克隆隔离**：#120490 被 3 个生成器用（120103/120108/121071）、#120481 2 个（120099/120305）、#120541 1 个（120290）、#120998 2 个（121072/121073）；生成器也被多策略共享（120290→119952/119953、120305→119954/119955）。先克隆 Reco，再克隆 `TSequenceGeneratorDescriptor_Wargame` 并替换 GeneratorList 槽；要动池再克隆 TPoolModel；要动池内容再克隆 TPoolElement。不要原地改共享的宏/生成器/池。
4. **改字段**：3 个 Gen9 对象的标量字段完全一致（Prod[1,6]、Num1、MaintainForever=True、MaintainDescriptor=True、MaxNumberOfReco=10）。照 donor 抄。`PoolModelList` 换 ObjectReference（target class idx 346）到要用/克隆的池；120627 被 120490+120541 共享。`MaxNumberOfReco` 是唯一可能调“侦察次数上限”的数值（3 个均 10；ctor 默认 0，未测）；`NumberOfMacro` 原版恒 1（语义未证）。
5. **别做的**：不要加 PoolType（Reco 的 NDF 7 个声明属性里没有它）；不要加 Capture*/Zone*/Ratio*/LaunchASAP/WithdrawalFactor/Duration/TargetSelection/TestType；不要把 Gen9 全功能对象只改 GenerationType 为 4（原版 #120998 是只写 GenerationType 的裸对象）；不要把 #120998 当普通 Reco donor——它在 Origine 门控下不可达。
6. **生效面**：8 个 Reco 槽中 5 个在列表末位、0 个在首位（每生成器只出现 1 次）；6 个在策略图内的生成器全部是各自策略的 FirstGenerator；7 个被 TIASkirmishList 选中的策略是 119945/119946/119947（AI Attack，solo[19..21]）与 119952/119953/119954/119955（AI Defense Progressive，cfg[1]/cfg[2]）；121070 是 0 入边未解析策略；121072/121073 只挂在孤儿 transition 121074/121077 上，只带 #120998。要看到效果优先改 AI Attack 的 119945/119946/119947 或 AI Defense Progressive 的 119952–119955（它们都共享生成器，记得克隆）。
7. **验证**：静态核对 class index 343、7 个 prop id（1880–1886）、PoolModelList target 346、无重复项/自环；动态按 tests（全部 not_run）跑固定种子 AI 对 AI ≥3 局。克隆出的新对象是否有 EXPORT 名、是否 top-level、引擎按 id 还是按名读，未测。

## 9. 坑（Pitfalls）

- PoolType 不是 Reco 的声明属性：本类 7 个声明属性里没有它。虽然 EXE 基类在 +0x30 留了 PoolType 槽、兄弟 Capture/Attack/Defense/AirStrike/Deploy/Supply 都声明了它，但 Reco 的 NDF schema 不认。不要从兄弟类抄 PoolType / Capture* / Ratio* / TargetSelection / Duration / TestType。
- MaintainDescriptor 只在 Reco 的 NDF 声明里出现（全库 property 1885 唯一），尽管 EXE 基类注册 0x10742b0 给所有子类都留了 +0x45 bool 槽。不要往其它宏类加它；也不要指望从原版数据分辨它和 MaintainForever 的差别（3 个对象永远同时 True，RECO-T4）。
- GenerationType=4 不只是“Reco 的一种模式”：全库 7 个 Gen4 宏对象全部只写 GenerationType、名字全含 Maintain（Capture_Maintain #120569、Attack_Maintain_EvenNotLaunched #120570、Supply_Maintain #120571、Defense_Maintain_EvenNotLaunched #120630、Airstrike_Maintain_EvenNotLaunched #120656、Reco_Maintain #120998、Supply_Maintain_DEF #120999）。把 Gen9 全功能对象改 4 而不删字段，是原版没有的形态。
- GenerationType=9 是 Reco 专属值（全族只有 3 个对象是 9，全是 Reco 的 Gen9 对象）。别给其它宏类写 9；枚举成员名在 NDF/EXE 都读不到，语义只能从名字/分布推断。
- #120998 Reco_Maintain 在 Origine 门控下不可达：只在 121072/121073 的 GeneratorList 里；这两个生成器不在任何 TIASkirmishList 选中的策略里，只被孤儿 transition 121074（121071→121072，Condition 121075 TSequenceCondition_Phase PhaseType=2）与 121077（121072→121073，Condition 121076 TSequenceCondition_Wait Time=240）引用；这两条 transition 不在任何策略的 TransitionList（全库 50 条孤儿之二）。改它多半看不到效果。
- 策略 121070 是 0 入边策略（TIASkirmishList 41 槽 / 30 不同策略里没有它；StrategyName hash 7948190870992734 未解析）；其 FirstGenerator 121071 是唯一含 #120490 的首生成器，但不属于该策略自己 TransitionList（[119957,119958]，抄自 119926）任何边的 Origine。若 Origine 门控，121070 只有 FirstGenerator 自身可达。因此“8 个可达策略”中只有 7 个是 TIASkirmishList 会选的：119945–119947、119952–119955。
- 6 个在策略图内的 Reco 生成器全部是各自策略的 FirstGenerator（first_refs 1/1/1/2/2/1）；Reco 从未出现在中间状态的 GeneratorList 里。加上 5/8 槽在末位、0 个首位，“Reco 是开局清单末尾的补充动作”是分布观感，不是已证规则。
- 8 个 Reco 槽对应 3 套互不相同的池 tuple：120481→[120615]；120490→[120627,120628,120629]；120541→[120627]。120627 被 120490 与 120541 共享（改它会同时动两个宏）；120628/120629 只被 120490 用；120615 只被 120481 用。
- 疑似冗余：120627 PoolModel_NeutralReco 与 120629 PoolModel_BackupReco 的元素（120872 vs 120874）6 个字段内容完全相同（Required=True, Price=30, Nb=1, FixedNb=True, TypePriority=[15,58,59,47,29], TransportTypePriority=[41,3,67]）。原版就是两份、不合并；名字 Backup 提示它可能是后备池，删/并前先测（RECO-T3）。
- PoolModelList 的 target class index 必须是 346（TPoolModel）。不要填 TEugBListPBaseClass wrapper（125970 / 126009 / 126017）：它们只是 Value 恰好等于同样 tuple 的顶层列表、入边 0；宏的 PoolModelList 是内联 list，不引用 wrapper。把 wrapper id 填进宏会 class mismatch。
- 4 个池全部只被 Reco 的宏引用（macro_classes 只有 Reco），但还各有 1–2 个 wrapper 引用；改池内容会先影响这 3 个 Reco 宏、也可能影响 wrapper 的显示。改元素前先克隆 TPoolModel（→TPoolElement）。TPoolElement 的 TypePriority 是 0 基 TEnumUnitTypeForPool 索引：15=ArmoReco、58=RECOheli、59=Recon、47=InfReco、29=ElInfRec、10=AntishipHelicopter、31=EscortBoat、26=CostalSupport、40=GUN_ship；TTP 41=IFV、3=APC、67=TranspHeli。别按字面把“反舰直升机”排除。
- 4 个元素都是 Required=True、FixedNb=True、Nb=1，Price 30/30/300/30（ΣPrice×Nb=30/30/300/30）。120628 是唯一 PoolType=2 的池（另外 3 个缺省）；TPoolModel.PoolType=2 与 TMacroActionDescriptor_*.PoolType 不是一回事（后者 Reco 根本没有）。
- MaxNumberOfReco 在 3 个全功能对象都是 10；但实例 ctor 0x10672d0 把 [esi+0x48] 清 0、基类 ctor 0x1023b20 也把所有基类字段清 0。克隆后删 MaxNumberOfReco 的内存默认是 0，不等同于原版 10。它的单位（同时侦察任务数？侦察单位数？侦察点上限？）未证。
- NumberOfMacro 在 3 个 Gen9 对象都是 1，但它和 MaxNumberOfReco 是不同字段；不要混。NumberOfMacro 的语义在别的类也未测；Reco 没有 2/3 的原版样本。改它先跑 RECO-T5。
- 本类没有 PoolType，也没有无池的教程/预设形态：除 #120998 裸 Maintain 外，3/3 Gen9 对象都带 PoolModelList。不要凭空造“PoolType 模式”的 Reco 对象。
- 对象 id 跨度大：120481/120490/120541/120998 跨 518 个 id，只有 4 个属于本类（相邻 id 多是其它宏/条件/生成器）。必须按 class index 343 过滤，不能按 id 邻接猜。
- 没有 ClassNameForDebug / _ShortDatabaseName / 字符串属性；唯一可读名是 EXPR 导出。拼写不统一：Recon_Marine / Recon_Mixte 用 Recon_，Reco_neutre / Reco_Maintain 用 Reco_；不能按前缀批量匹配，要用 id 表。
- T-34 闭包 0 个 Reco/宏/生成器（295 对象/107 类 BFS）；data/editor/project.json 无本类；/unit 页进不来。改它只影响 AI 的选兵/任务，不改单位属性。
- EXE 的 ReconnaissanceAerienne（0x15c9cbc 起，TStrategicActionConstantsDescriptor 的属性块）是另一系统（战略层空中侦察行动，带 Prix/Effect_Otan/Effect_Pacte/NbActionInitialInShop），本类没有指向它的 NDF 引用。TypePriority 枚举里的 Recon（59）是兵种类型名，也不是宏类。
- EXE 的 OneRecoForXCaptures / OneRecoForXAttacks / RetourSurPositionDesRecosActif 只是常量/开关名字符串（NDF 无同名属性/字符串，是否被本类读取未证）；不要把 OneRecoForX... 直接当成 MaxNumberOfReco 的公式。
- 8 个槽没有重复实例：每个生成器里 Reco 只出现 1 次；4/4 对象全被引用（无 0 入边对象）。但 8/1,054 = 0.76%，不要因为少就当成死类：7 个正常 skirmish 策略在用。
- 不要被 MaintainForever=True 的名字骗：3 个 Gen9 全功能对象全写 True，原版没有 False；在 Reco 上它与 MaintainDescriptor=True 完全共线（3/3）。想拆开只能靠克隆实验（RECO-T4）。
- EXE 基类注册 0x10742b0 给 10 个槽（含 PoolType +0x30、LaunchASAP_RatioMin +0x34、RatioMax +0x38、WithdrawalFactor +0x3c），但 Reco 的 NDF 对象里没有这些字段；构造函数也把它们清 0。不要拿基类布局当 NDF schema。
- 克隆隔离的坑：Reco 对象、generator、pool、element 全是共享 id。120490 的池 120627 同时被 120541 用；generator 120290 是 119952/119953 的 FirstGenerator，120305 是 119954/119955 的 FirstGenerator；120099/120103/120108 各是一个 AI Attack 策略的 FirstGenerator。要只改一个策略，至少克隆 generator + Reco（以及要改的 pool/element），必要时克隆 strategy。
- 本类 Gen9 的 3 个对象标量字段完全相同（Prod[1,6], Num1, MaintainForever=True, MaintainDescriptor=True, MaxNumberOfReco=10）——不要根据“2 个不同值”的直觉去找并不存在的差异。

## 10. 证据（怎么做出的结论）

- 数据 fingerprint：data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 顶层）。2026-12-22 只读重算。
- 类身份：class index 343；4 个对象 ids 120481, 120490, 120541, 120998（4 段、跨度 518、缺 514）；按实例数排序 176/375；4/4 top-level；4/4 有唯一 EXPR 路径、全树 15,874 条路径无重复：$/GFX/Everything/Recon_Marine、Reco_neutre、Recon_Mixte、Reco_Maintain。
- 声明属性 7 个（prop ids 1880–1886，按序）：GenerationType、ProdProperties、PoolModelList、NumberOfMacro、MaintainForever、MaintainDescriptor、MaxNumberOfReco；schema_reference.json:28398–28498 的 objects=4、used 4/3/3/3/3/3/3、fill 1.0/0.75×6 与本轮一致。
- 对象签名 2 种：3× (GenerationType,ProdProperties,PoolModelList,NumberOfMacro,MaintainForever,MaintainDescriptor,MaxNumberOfReco) + 1× (GenerationType)。
- 填充分布（全量 4）：GenerationType 9:3,4:1；ProdProperties [1,6]:3/(absent):1；PoolModelList len1:2,len3:1/(absent):1；NumberOfMacro 1:3/(absent):1；MaintainForever True:3/(absent):1；MaintainDescriptor True:3/(absent):1；MaxNumberOfReco 10:3/(absent):1。
- 全 375 类属性名扫描：MaxNumberOfReco (prop 1886) 与 MaintainDescriptor (1885) 只在 TMacroActionDescriptor_Reco 声明；MaintainForever 在 Supply/Reco/Attack/Defense 4 类；GenerationType 在 10 个宏类各有一条。
- 跨类 GenerationType：9 只 Reco(3)；4 在全族 7 个对象（6 个类）全部是只写 GenerationType 的 Maintain 裸对象：#120569 Capture_Maintain、#120570 Attack_Maintain_EvenNotLaunched、#120571 Supply_Maintain、#120630 Defense_Maintain_EvenNotLaunched、#120656 Airstrike_Maintain_EvenNotLaunched、#120998 Reco_Maintain、#120999 Supply_Maintain_DEF。
- 入边：全库 126,019 个对象、385,812 条 ObjectReference 槽递归扫描 → target 本类 8 条，100% 来自 TSequenceGeneratorDescriptor_Wargame.GeneratorList；4 个 target 全被引用；8 个不同源 generator；target class index mismatch 0；没有其它类/属性入边。
- 8 个生成器/槽：120099 [idx3/len4]→120481；120103 [6/7]→120490；120108 [4/5]→120490；120290 [7/8]→120541；120305 [5/6]→120481；121071 [5/8]→120490；121072 [2/5]→120998；121073 [2/6]→120998。5 个末位、0 个首位；每个生成器内 Reco 只出现 1 次，无重复。
- 8 个生成器角色（TSequenceGenerator 深档）：120099/120103/120108 origin_only（first/origin/dest=1/1/0）；120290/120305 origin_only（2/2/0）；121071 first_only（1/0/0）；121072/121073 not_in_strategy_graph（0/0/0；all_origin_refs 1/0、all_destination_refs 1/1）。6 个在策略图内的 Reco 生成器全部是各自策略的 FirstGenerator。
- 出边：5 条全部 PoolModelList→TPoolModel（class index 346，0 mismatch）：120481→120615；120490→120627,120628,120629；120541→120627。4 个不同池、3 种 tuple、list 长度 1:2、3:1。
- 4 个池：120615 PoolModel_Reco_Marine_Skirmish（1 元素 120826，Σ30，TP=[10 AntishipHelicopter,58 RECOheli]）；120627 PoolModel_NeutralReco（120872，Σ30，TP=[15 ArmoReco,58 RECOheli,59 Recon,47 InfReco,29 ElInfRec]，TTP=[41 IFV,3 APC,67 TranspHeli]）；120628 PoolModel_MarineReco（120873，Σ300，PoolType=2，TP=[31 EscortBoat,26 CostalSupport,40 GUN_ship]）；120629 PoolModel_BackupReco（120874，Σ30，字段与 120872 完全相同）。4 元素全部 Required=True、Nb=1、FixedNb=True。
- 池引用：120627 被 120490 与 120541 两个宏引用；120615/120628/120629 各被 1 个宏引用；4 个池的 macro_classes 都只有 Reco。TPoolModel.json 的 content_duplicates 列出 [120627,120629] 同内容；macro_class_stats 的 Reco=objects 4/with_poolmodellist 3/refs 5/pools 4/tuples 3/len1:2,len3:1 一致。
- wrapper：TEugBListPBaseClass 125970 PoolModelList_RecoNeut→[120627,120628,120629]；126009 PoolModelList_Recon_Marine_Standard→[120615]；126017 PoolModelList_Recon_Mixte_Standard→[120627]。3 个 wrapper 与 3 个 Gen9 宏的 tuple 一一相同；wrapper 入边 0、都 top-level；宏不引用 wrapper。
- 可达性（沿用 TSequenceGenerator 深档的 Origine 门控假设）：8/41 策略可达 Reco——119945,119946,119947,119952,119953,119954,119955,121070；其中 7 个被 TIASkirmishList 选中（inbound_slots 1,1,1,3,1,3,1=11 槽；entry solo[19..21]/cfg[1][1..4]/cfg[2][1..4]）；121070 0 入边（tias_referenced=false，hash 7948190870992734 未解析）。33/41 策略无 Reco。
- 120998 不可达：只被 121072/121073 引用；两者不在策略图、不是任何策略的 FirstGenerator；只被孤儿 transition 121074（121071→121072；Condition 121075 TSequenceCondition_Phase PhaseType=2）与 121077（121072→121073；121076 TSequenceCondition_Wait Time=240）引用；这两条 transition 不在任何策略 TransitionList（50 条孤儿之二）。121074 的 Origine 121071 正是 121070 的 FirstGenerator。
- 策略 121070：StrategyName 7948190870992734（未解析）、FirstGenerator 121071、TransitionList [119957,119958]（与 119926 完全相同）、inbound_slots 0、reachable_nodes_from_first 1、distinct_nodes 4；121071 的 GeneratorList 与 119956 逐项相同、只在第 6 位多了 120490 Reco（8 项 vs 7 项）。
- T-34 闭包：Unit_T34_85M #19914 的 ObjectReference BFS = 295 对象 / 107 类；TMacroActionDescriptor_* 0、TSequenceGeneratorDescriptor 0、TIAGeneralStrategy 0、TPoolModel 0；data/editor/project.json 不含 TMacroActionDescriptor_Reco。
- RTTI（archive/shelved/reverse_engineering/re_rtti.txt）：12010 TMacroActionDescriptor_Reco、12041 TMacroAction_Reco、12042 TTreeGenerator_GroupReco、12078 TTreeGenerator_Reco、11958 TRecoMissionManager、11765 TActionIA_MultipleReco、11772 TActionIA_SelectRecoPoint、11814 TCondition_RecoPointIsInteresting、11815 TCondition_RecoPointSelected；基类 12005 TMacroActionDescriptor_Wargame、12006 TMacroActionDescriptor；Traits 11912–11923、12103–12105。
- EXE（data/orig/WarGame3.exe.orig，30,103,040 B，SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE）只读 pefile+capstone：类名 VA 0x19f4de0 ← .text 0x10471b3（类注册函数 0x1047150；push size 0x4c、ctor 0x10672d0、结果存 [0x2058d04]）；MaxNumberOfReco VA 0x19f4dfc ← 0x107421c（字段注册函数 0x1074210，offset +0x48，工厂 0x544760 同 NumberOfMacro）；基类注册 0x10742b0：GenerationType +0x0c、ProdProperties +0x10、PoolModelList +0x20、PoolType +0x30、LaunchASAP_RatioMin +0x34、RatioMax +0x38、WithdrawalFactor +0x3c、NumberOfMacro +0x40、MaintainForever +0x44、MaintainDescriptor +0x45；实例 ctor 0x10672d0 分配 0x4c、写 vtable 0x19f4d10、0x1067320 把 [esi+0x48] 清 0；基类 ctor 0x1023b20 把 +0x0c..+0x45 清 0。
- EXE 字符串块：0x15f41e0 类名 → 0x15f41fc MaxNumberOfReco → 0x15f4200 起是二进制/指针 → 0x15f42e0 开始是 Supply；基类属性块 0x15f4568（GenerationType）…0x15f45f8（MaintainDescriptor）…0x15f460b。本类没有专属调试文案。
- EXE 其它含 Reco 的字符串：0x15b5ee8 OneRecoForXCaptures、0x15b5efc OneRecoForXAttacks、0x15b5778 RetourSurPositionDesRecosActif、0x15b508c DistanceMinimumVisionBatimentReco；0x15c9cbc 起 TStrategicActionConstantsDescriptor 的 ReconnaissanceAerienne 系列为另一系统（无 NDF 引用边）。
- 兄弟类（全量重算）：10 个 TMacroActionDescriptor_* 共 193 对象：Capture 50/10、Attack 43/10、Defense 22/9、AirStrike 19/6、Wait 17/2、Test 14/4、Deploy 13/5、Supply 10/6、Reco 4/7、Harass 1/4。Reco 是唯一有 MaxNumberOfReco/MaintainDescriptor 的类；无 PoolType；没有 Capture 的 5 个专属字段、没有 Ratio*/LaunchASAP/WithdrawalFactor/TargetSelection/TestType/Duration。
- 交叉检查：TSequenceGeneratorDescriptor_Wargame.json 的 macro_action_anatomy Reco（objects 4, objects_referenced_by_generatorlist 4, occurrences_in_generatorlists 8）一致；TSequenceGenerator 深档 Reco 行 8 slots/4 objects/lists 8；TPoolModel.json 的 Reco 统计一致；docs/UNIT_SCHEMA.md:448 行 4 对象/7 属性（该表只列了 6 个属性名，缺 ProdProperties，非计数矛盾）。

## 11. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

> 子 Agent 未启动游戏、未改 NDF。以下只是规格；每项都写 `status=not_run`。

### RECO-T1-generationtype-9-vs-4

- **status**：`not_run`
- **what**：GenerationType 9 与 4 的差别。用 AI Attack 策略 119945（FirstGenerator 120099，末位是 #120481）克隆隔离出一套 strategy/generator（不动原版）：A=原 #120481（Gen9 全字段）；B=克隆 #120481 只改 GenerationType=4 且保留其它 6 字段（原版没有的形态）；C=克隆 #120481 改 4 并按 #120998 删光其余字段；D=直接克隆 #120998 换进该槽。固定地图/种子 AI 对 AI 每臂 ≥3 局，记录是否还会发起侦察、是否只维持已有行为、是否直接跳过、加载是否报错。判读：D 静默、A 才发起侦察→9=正常侦察生成、4=Maintain 占位；B 与 C 的差别说明 Gen4 是否必须配裸字段。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T2-maxnumberofreco

- **status**：`not_run`
- **what**：MaxNumberOfReco 的作用与上限。用 #120490（Gen9，MaxNumberOfReco=10）克隆出 0/1/2/5/10/20 六臂（其余同 donor），替换 119946 的 FirstGenerator 120103 的 Reco 槽（或 119947 的 120108），固定种子 ≥3 局。记录：同时活跃的侦察任务数、派出的侦察单位数、选中的 reco point 数、是否出现多余重复侦察；也测 Gen4 #120998 克隆补 MaxNumberOfReco=10 与 0 的差异。判读：调小→同时侦察次数成比例减少/上限更早饱和→这是并发上限；0 与 10 相同→0 可能=无限/默认。注意 ctor 默认 0。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T3-pool-selection-and-order

- **status**：`not_run`
- **what**：三池语义/顺序：用 #120490（[120627 NeutralReco, 120628 MarineReco, 120629 BackupReco]）做 A 原版；B 删 120628；C 删 120629；D 删 120627；E 顺序反转 [120629,120628,120627]；F 克隆 #120541（[120627]）补 120628。无海/有海地图各 ≥3 局，记录每次 Reco 实际采购兵种（按 TypePriority 类）、来自哪池、顺序是否有影响、多池是否并用/首选后补、BackupReco 是否只在主池失败时用。判读：反序无差→池顺序不敏感；删 MarineReco 后海上分支消失→池是分域并集。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T4-maintainforever-vs-maintaindescriptor

- **status**：`not_run`
- **what**：MaintainForever 与 MaintainDescriptor 的分别作用。克隆 #120490 做 2×2：A 原版（两者 True）、B 仅删 MaintainDescriptor、C 仅删 MaintainForever、D 两者都删。固定种子 ≥3 局，记录任务是否在完成一次侦察后继续/重复、是否自动结束、侦察单位是否原地保持、是否报错。判读：只有 B 变短命→MaintainDescriptor 是保持描述符的门；只有 C 变短命→MaintainForever 才是寿命开关；都无差→两者只是别的用途/只影响某策略。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T5-numberofmacro

- **status**：`not_run`
- **what**：NumberOfMacro=1 是否=要生成的侦察动作份数。克隆 #120490 出 NumberOfMacro=2、3 两臂（其它不变），分别放进隔离后的 120103/120108 的 Reco 槽；固定种子 ≥3 局。记录同一时间发起的 Reco 动作/任务数、是否并行多侦察点、总派兵量。原版 8 个槽都只出现 1 次 Reco，所以 Num 是唯一“份数”候选。若没变化→也许只对别的 GenerationType 有效。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T6-prodproperties

- **status**：`not_run`
- **what**：ProdProperties=[1,6] 的作用。克隆 #120490 做 A [1,6]；B [1]；C [6]；D 空表；E [1,7]（Test 常见）；F [2,6]（Supply/Harass 常见）。固定种子 ≥3 局，记录侦察兵种采购分布（哪些 TypePriority 消失）、是否报生产/资源不可用。判读：去掉 1 或 6 后某些侦察兵种消失→映射到生产类别；无差→可能与池选择无关（Reco 三个全 [1,6]，和 Capture 常规同值）。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T7-reachability-121070-orphans

- **status**：`not_run`
- **what**：121070（0 入边策略）与 121071/121072/121073 是否真会被用。A=原版；B=把 119945 的入口/相关 Transition 克隆改指到 121070/121071（不动原版）；C=克隆 121070，把它的 TransitionList 改成真正从 121071 出发的孤儿边 [121074,121077]；D=把 121073 设为某可达生成器的 Destination（克隆并接 Condition）。固定种子 AI 对 AI / 遭遇战，记录是否进入 121071 的清单、#120490 的 Reco 是否出现、121070 是否被忽略、121072→121073 的 Wait(240) 链与 #120998 Reco_Maintain 是否生效。判读：只有 FirstGenerator 可达而其余边不可达→Origine 门控是硬规则，孤儿 transition 不算。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T8-remove-reco-and-effect-in-attack-vs-defense

- **status**：`not_run`
- **what**：Reco 在 AI Attack 与 AI Defense Progressive 的开局清单里分别干什么。对 119945（[120480 Capture,120315 Supply×2,120481 Reco]）、119952 的 120290（[…,120541 Reco]）各做：A=原版；B=删掉末尾 Reco 槽（克隆 generator）；C=把它换成无关宏（如等长 Wait）。固定种子 ≥3 局，记录：AI 是否还派侦察单位/选侦察点、侦察单位采购量、占点/攻击成功率、是否某分支静默。判读：删 Reco 后侦察行为消失→它是侦察任务入口；仍侦察→另有触发源/Reco 只是补充。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T9-clone-and-defaults

- **status**：`not_run`
- **what**：克隆隔离与缺省：A=克隆 #120490 宏 + 克隆 generator 120103（119946 的 FirstGenerator），只换该槽，确认原版行为不变、新对象是否 top-level/有 EXPR 名（原版 4/4 有）；B=克隆 #120490 后删 MaxNumberOfReco 看是否等同原版（ctor 默认 0）；C=分别删 ProdProperties / NumberOfMacro / MaintainForever / MaintainDescriptor / PoolModelList 的单臂，看加载与行为；D=克隆 #120998 把 GenerationType 改 9 并补齐 #120490 的全套字段（或反向 #120490→4 并删字段），看是否可互换。判读：B/C 等价→缺省安全；D 能跑→字段形态可互换，不能→严格形态。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T10-pool-element-edit

- **status**：`not_run`
- **what**：改池元素会不会改变买的侦察兵种。克隆 120627 + 它的元素 120872（Price30, Nb1, Required, FixedNb, TP=[15,58,59,47,29], TTP=[41,3,67]）：A 原版；B 删 ArmoReco(15)；C 只留 Recon(59)；D 删 TTP；E Price 改 300/Nb 改 2；F 改 120628 的 120873 的 TP/TTP。用 #120490 或 #120541（只用 120627）的克隆宏。固定种子 ≥3 局，记录实际采购的单位类型/数量。判读：改 TP 后采购类别变化→TypePriority 生效；Price/Nb 影响预算与组队。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### RECO-T11-wrapper-not-target

- **status**：`not_run`
- **what**：TEugBListPBaseClass wrapper 125970/126009/126017 是否被 AI 读，以及误填 wrapper 的后果。A=原版；B=克隆并删掉一个 wrapper（例如 125970）看原版行为是否变化；C=把宏的 PoolModelList 改指 wrapper 125970（预期 class mismatch/加载失败），记录报错；D=克隆 wrapper 并改 Value。原版 wrapper 入边 0、宏不引用 wrapper。判读：B 无变化→wrapper 只是编辑器/导名注册表；C 失败→PoolModelList 必须填 TPoolModel（class idx 346）。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

## 12. 开放问题（Open Questions）

- Reco 宏的运行时到底做什么？RTTI 有 TRecoMissionManager、TActionIA_MultipleReco、TActionIA_SelectRecoPoint、TCondition_RecoPointIsInteresting / RecoPointSelected、TTreeGenerator_Reco / GroupReco、TMacroAction_Reco，但无函数级数据流：它是派一小队去侦察点、维持已派侦察队，还是为攻击/防守提供视野？
- “RecoPoint”是什么？是战术地图上的点、战略层的区、还是玩家可选的侦察目标？“interesting”/“selected” 的判定条件是什么？本档没有任何 NDF 对象叫 RecoPoint（全部 NDF 字符串无 RecoPoint）。
- MaxNumberOfReco 的语义/单位：同时进行的侦察任务数？可选的侦察点数？侦察单位的数量上限？为何 3 个 Gen9 对象都写 10？谁读 +0x48？它与 EXE 的 OneRecoForXCaptures / OneRecoForXAttacks 是否有关（例如“每 X 次占领/攻击给 1 次侦察”）？默认（ctor 0）是什么意思？
- MaintainForever 与 MaintainDescriptor 的差别：为何只在本类同时声明、3 个对象全 True？前者“永远保持”、后者“描述符类型为维持”各是什么行为？为何其它宏类 NDF 不声明 MaintainDescriptor（虽然 EXE 基类有 +0x45）？
- GenerationType=9 的官方语义是什么？为什么只有 Reco 用 9？它与 Gen1（普通）/Gen4（Maintain）的关系？枚举成员名无法从 NDF/EXE 读到（只有 RTTI 类型名）。
- 为何只有 3 个 Gen9 全功能对象且标量字段完全相同、只差池 tuple？为什么没有 Reco_defense / Reco_attaque / Reco_tuto 这类变体？是这一版只给 AI Attack/Defense Progressive 的开局用，还是未做完？
- Reco 只出现在 6 个可达生成器的 FirstGenerator 清单（且从未在中间状态出现，5/8 末位）。这是“开局侦察一次”的设计，还是 Reco 只在状态机入口被消费？GeneratorList 的顺序语义本身未测。
- 8 个槽里 7 个属于被 TIASkirmishList 选中的策略；121070 是 0 入边未解析策略（hash 7948190870992734）。121070 是否由脚本/战役/教程按 EXPR 名或硬编码读取？它的 StrategyName 是什么？
- 孤儿 transition 121074（121071→121072, Phase(2)）/121077（121072→121073, Wait(240)）看起来是一条 121071→121072→121073 的链（其中 121072/121073 的清单都带 #120998 Reco_Maintain）；但两条都不在任何策略的 TransitionList 里。引擎是否全局消费 260 条 transition（含 50 条孤儿）？若会，Reco_Maintain 链就会生效；若只读策略自己的列表，则完全不可达。
- 121072/121073 是不是未接线的原型（或旧版本遗留）？它们的清单都从 120569 Capture / 120570 Attack 开头，121073 末尾又有 120312 Capture；为何与其它 AI Attack 的模板不同？
- 120627 与 120629 的内容完全相同（同名元素 120872 vs 120874，六字段一致），但一个是 NeutralReco、一个是 BackupReco。Backup 是不是仅在主池失败/无可用单位时才用？还是历史复制粘贴？删掉会怎样？
- 池顺序/组合语义：120490 的 [120627,120628,120629] 是并集、按序优先、还是按兵种域（陆/海）挑选？为什么 120541 “Recon_Mixte” 只用 [120627]（不含 120628 海池），而 120490 “Reco_neutre” 反而有海池？名字与内容看起来不一致。
- 120615 PoolModel_Reco_Marine_Skirmish 的元素只给 [10 AntishipHelicopter, 58 RECOheli]，120628 PoolModel_MarineReco 给 [31 EscortBoat, 26 CostalSupport, 40 GUN_ship] 且 PoolType=2：海军 Reco 到底用反舰直升机还是水面舰艇？CostalSupport/GUN_ship 是“侦察”还是保护/火力？为什么它们归类在 Reco 池？
- TPoolElement 的 TypePriority 顺序/TransportTypePriority [41 IFV,3 APC,67 TranspHeli] 在实际采购里怎么用？为什么 120615/120873 没有 TTP？
- NumberOfMacro=1 是什么：侦察任务份数、同时侦察点数、重试次数？Gen4 裸对象省略它；省略时 ctor 默认 0。
- ProdProperties [1,6] 的 1 和 6 分别代表什么生产属性/类别？为何与 Capture 常规同值 [1,6]？为什么 Attack 家族不这么用？TProdProperty 枚举成员名不可读。
- 本类没有 PoolType：是因为 Reco 没有教程/预设池需求，还是该字段在该子类未暴露？EXE 基类有 +0x30 PoolType 槽但 NDF Reco 不声明；强行写 PoolType 会不会被忽略/报错/生效？
- EXE 里的 OneRecoForXCaptures / OneRecoForXAttacks / RetourSurPositionDesRecosActif / DistanceMinimumVisionBatimentReco 是不是这个 Reco 系统的常量？本类没有引用，NDF 字符串也没有它们；无法确认。
- ReconnaissanceAerienne（TStrategicActionConstantsDescriptor，Prix/Effect_Otan/NbActionInitialInShop…）是 Army General 战略层的空中侦察行动，与本类 Reco 有没有隐藏关系（例如本类是否在战役里触发它）？没有 NDF 引用边。
- TEugBListPBaseClass wrapper 125970 / 126009 / 126017 为什么正好复制了 3 个 Gen9 宏的 tuple、又全无入边？它们是默认池注册表/编辑器模板/场景按名读取的备份？改 wrapper 会不会影响 AI？
- 克隆出的新 Reco 对象（没有 EXPORT 名/可能不是 top-level）能否被引擎使用？原版 4/4 有唯一 EXPR、top-level；引擎按 ObjectReference id 读还是还看导出名？
- 若把 Gen9 对象省略 MaxNumberOfReco/ProdProperties 等，加载后是按 ctor 默认（0/空）还是“属性不存在就 fallback”？原版没有删字段的样本。
- Reco 与 TIAStratModuleDescriptor（单位侧的 TypeForPoolSelection）有没有直接关系？池的 TypePriority 用的是 TEnumUnitTypeForPool（同域），但 Reco 只到 TPoolElement；是否影响具体侦察单位选择/可用性？
- 为什么 Reco 的 slot 总在 GeneratorList 尾部（5/8 末位，0 首位），且全在 FirstGenerator（初始清单）？是“先出占领/攻击/补给、最后补侦察”？GeneratorList 顺序是否被引擎按顺序消费？

## 13. 来源（Sources）

- docs/modules/DEEP_PLAN.md §2（L27–L47 深度档案格式）与 §3（只读边界）
- docs/modules/DEEP_QA.md（如存在；14 必填键、key_fields 全覆盖、tests not_run）
- data/reports/schema_reference.json:28398–28498（TMacroActionDescriptor_Reco：4 对象、7 属性、fill；本次重算一致）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65…；126,019 对象 / 375 类 / 1,996 属性；只读 core/ndf.py 全量解析）
- docs/UNIT_SCHEMA.md:448（TMacroActionDescriptor_Reco 4 实例 / 7 属性，表只显示 6 个名字）；docs/NDF_DATA_GRAMMAR.md §1.2–1.4（NDF 类型与硬规则）；docs/UNIT_AUTHORING_GUIDE.md §1.3–1.4、§4.2–4.4（克隆与只读边界）
- docs/modules/05-identity-logic.md、docs/modules/00-overview.md、docs/UNIT_AUTHORING_GUIDE.md：grep TMacroActionDescriptor_Reco / MaxNumberOfReco / MaintainDescriptor / GenerationType → 0 命中（旧浅档 84 类没有覆盖本类）
- docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json & .md（152 生成器 / 1,054 项；macro_action_anatomy Reco 4 objects / 4 referenced / 8 occurrences；§6 位置统计：Reco 平均相对位置 0.86、末项 5、首项 0；strategy_table）
- docs/modules/deep/TIAGeneralStrategy.md（41 个策略、121070 0 入边/未解析 hash §2.2、§5.5；121070→121071 的说明）；docs/modules/deep/TIAGeneralStrategyTransition.md（50 条孤儿；121074/121077 表格 L710–711；121072/121073 不在策略图 L191、L213）
- docs/modules/deep/TMacroActionDescriptor_Capture.md/.json（兄弟对照、GenerationType 跨类分布、Macro 家族 193 对象）；docs/modules/deep/TMacroActionDescriptor_Attack.md（EXE 注册总览 L402；Reco 注册 0x1074210；MaintainDescriptor +0x45）；Defense/AirStrike/Wait/Test/Deploy/Supply 的 .md/.json（兄弟对照）
- docs/modules/deep/TPoolModel.json & .md（84 池/335 元素；120615/120627/120628/120629 的池内容；macro_class_stats Reco；content_duplicates [120627,120629]；wrapper TEugBListPBaseClass 的说明）；docs/modules/deep/TPoolElement.json & .md（元素字段、TEnumUnitTypeForPool 70 项枚举表、TypePriority 读法）
- archive/shelved/reverse_engineering/re_rtti.txt:11765,11772,11814–11815,11912–11923,11958,12005–12006,12010,12041–12042,12078,12103–12105
- data/orig/WarGame3.exe.orig（30,103,040 B；SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE）；只读 pefile+capstone 类注册 0x1047150 / 字段 0x1074210 / 基类 0x10742b0 / ctor 0x10672d0,0x1023b20；字符串 0x15f41e0–0x15f460b、0x15b5ee8、0x15b5efc、0x15b5778、0x15c9cbc
- archive/shelved/bigmek_data/schema/class_schema_all.json（旧统计：TMacroActionDescriptor_Reco 4 objects / 7 properties；property occurrences 均 3 或 4）与 component_audit.json（sample_ids [120481,120490,120541,120998]）；archive/shelved/projects/editor/zh_labels.json（旧自动中文名：动作描述符；不可靠）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md、decks.md、index.md（grep TMacroActionDescriptor_Reco / MaxNumberOfReco / MaintainDescriptor / GenerationType / PoolModelList → 0 命中；只有 Recon 单位分类/Recon 选项卡等无关词）
- archive/research/rd_mod-src/development/docs/*.md（grep 同上 → 0 命中）；WGRD-Mod-Manager-src、WRG-Patcher-src、lzplus 也无本类字段
- 2026-12-22 web_search："TMacroActionDescriptor_Reco" / "MaxNumberOfReco" / "TRecoMissionManager" / "TActionIA_MultipleReco" / "TMacroActionGenerationType" / "TProdProperty" / "Wargame Red Dragon AI reconnaissance macro" → 无 Wargame 专页或枚举成员表；唯一相关的是 Steel Division: Normandy 44 Modding Manual 的 AI 节（TSequenceGeneratorDescriptor / TIAGeneralStrategyTransition / TPoolModel 概念），未提 Reco
- https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf（Eugen · Steel Division: Normandy 44 Modding Manual；AI 节）
- https://steamcommunity.com/app/251060/discussions/0/35222218945401841（How is the A.I.? — 只谈战术 AI 视野，无宏字段）
- 本轮只读脚本（未入库）：%TEMP%\wgr_reco_audit1.py、wgr_reco_audit2b.py、wgr_reco_facts.py、wgr_reco_exe1..3.py、wgr_reco_rtti*.py、wgr_reco_build_json.py

## 附录 A：4 个 Reco 实例全表

图例：`—`=缺省；Pools 写 `池id(ΣPrice×Nb)`；`refs/gens/reach` = GeneratorList 槽位 / 不同生成器 / Origine 门控可达策略数。

| id | 导出名 | Gen | Prod | Num | MaintainForever | MaintainDescriptor | MaxNumberOfReco | Pools(Σ) | refs/gens/reach |
|---|---|---:|---|---:|---|---|---:|---|---|
| 120481 | Recon_Marine | 9 | [1,6] | 1 | True | True | 10 | 120615(30) | 2/2/3 |
| 120490 | Reco_neutre | 9 | [1,6] | 1 | True | True | 10 | 120627(30),120628(300),120629(30) | 3/3/3 |
| 120541 | Recon_Mixte | 9 | [1,6] | 1 | True | True | 10 | 120627(30) | 1/1/2 |
| 120998 | Reco_Maintain | 4 | — | — | — | — | — | — | 2/2/0 |

## 附录 B：4 个被 Reco 使用的 TPoolModel 与元素

| 池 id | 导出名 | PoolType | 元素 | Price | Nb | Required | FixedNb | TypePriority | TTP | Σ | 宏用户 | wrapper |
|---|---|---:|---|---:|---:|---|---|---|---|---:|---|---|
| 120615 | PoolModel_Reco_Marine_Skirmish | — | 120826 | 30 | 1 | True | True | [10 AntishipHelicopter, 58 RECOheli] | — | 30 | 120481 | 126009 |
| 120627 | PoolModel_NeutralReco | — | 120872 | 30 | 1 | True | True | [15 ArmoReco, 58 RECOheli, 59 Recon, 47 InfReco, 29 ElInfRec] | [41 IFV, 3 APC, 67 TranspHeli] | 30 | 120490, 120541 | 125970, 126017 |
| 120628 | PoolModel_MarineReco | 2 | 120873 | 300 | 1 | True | True | [31 EscortBoat, 26 CostalSupport, 40 GUN_ship] | — | 300 | 120490 | 125970 |
| 120629 | PoolModel_BackupReco | — | 120874 | 30 | 1 | True | True | [15 ArmoReco, 58 RECOheli, 59 Recon, 47 InfReco, 29 ElInfRec] | [41 IFV, 3 APC, 67 TranspHeli] | 30 | 120490 | 125970 |

注：120627 与 120629 的两个元素六字段完全相同（content duplicate）；120628 是唯一 PoolType=2。

## 附录 C：8 个 GeneratorList 槽（按生成器）

| generator | len | Reco 槽 | Reco id | 角色 | first/origin/dest | 策略 | 策略名 |
|---|---:|---:|---|---|---|---|---|
| 120099 | 4 | 3 | 120481 | origin_only | 1/1/0 | 119945 | AI Attack |
| 120103 | 7 | 6 | 120490 | origin_only | 1/1/0 | 119946 | AI Attack |
| 120108 | 5 | 4 | 120490 | origin_only | 1/1/0 | 119947 | AI Attack |
| 120290 | 8 | 7 | 120541 | origin_only | 2/2/0 | 119952, 119953 | AI Defense Progressive |
| 120305 | 6 | 5 | 120481 | origin_only | 2/2/0 | 119954, 119955 | AI Defense Progressive |
| 121071 | 8 | 5 | 120490 | first_only | 1/0/0 | 121070 | (未解析 hash) |
| 121072 | 5 | 2 | 120998 | not_in_strategy_graph | 0/0/0 | — | — |
| 121073 | 6 | 2 | 120998 | not_in_strategy_graph | 0/0/0 | — | — |

## 附录 D：与上游/相邻档的关系

- 上游：[`TSequenceGeneratorDescriptor_Wargame.md`](TSequenceGeneratorDescriptor_Wargame.md)（152 生成器 / 1,054 项；Reco 8 槽 / 4 对象 / 4 引用 / 0 未用）；[`TIAGeneralStrategy.md`](TIAGeneralStrategy.md)（41 策略、121070 0 入边/未解析 hash、121071 的 Reco）；[`TIAGeneralStrategyTransition.md`](TIAGeneralStrategyTransition.md)（50 条孤儿 transition；121074/121077 表格 L710–711）。
- 下游：[`TPoolModel.md`](TPoolModel.md)（84 池/335 元素；4 个 Reco 专用池；120627=120629 内容重复；wrapper 62 个）；[`TPoolElement.md`](TPoolElement.md)（元素字段、TEnumUnitTypeForPool、TypePriority 读法）。
- 兄弟：[`TMacroActionDescriptor_Attack.md`](TMacroActionDescriptor_Attack.md)（EXE 注册总览、Reco 注册 0x1074210）；[`TMacroActionDescriptor_Capture.md`](TMacroActionDescriptor_Capture.md)、Defense、AirStrike、Wait、Test、Deploy、Supply 的 .md/.json。
- 外部（同名/近名防误）：`TStrategicActionConstantsDescriptor` 的 `ReconnaissanceAerienne`（战役战略层空中侦察，不是本类）；`TEnumUnitTypeForPool` 的 `Recon` 索引 59（兵种类型，不是本类）。

