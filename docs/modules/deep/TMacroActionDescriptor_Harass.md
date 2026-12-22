# TMacroActionDescriptor_Harass · 战略 AI 宏动作描述符·骚扰

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-macro-harass` · 状态 **needs_test** · 置信度 **推测**
>
> 机器可读版：[`data/modules/deep/TMacroActionDescriptor_Harass.json`](../../../data/modules/deep/TMacroActionDescriptor_Harass.json) · schema：`data/reports/schema_reference.json:28767–28819`
>
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B；126,019 对象 / 375 类 / 1,996 属性；SHA-256 `6b829a65…`）；`data/orig/WarGame3.exe.orig` 只读 pefile/capstone；`archive/shelved/reverse_engineering/re_rtti.txt`。**本次未启动游戏、未改 NDF、只写本档的两个文件。**

## 0. 一句话

**TMacroActionDescriptor_Harass 是战略 AI（IAStrat）的「骚扰」宏动作描述符**：全库只有 **1** 个对象 **#120995**（EXPR 导出 `$/GFX/Everything/Harrass_attaque`，双 r），4 个字段：`GenerationType=1`、`ProdProperties=[2,6]`、`NumberOfMacro=1`、`PoolModelList=[120586,120587,120588,120589,120590,120591]`。这 6 个池就是 Attack 的完整「陆战五池 + 海军池」tuple（40 个 TPoolElement，Σ Price×Nb=4,590），与 12 个 Attack 对象共用。**没有任何对象引用它**——0/152 生成器、0/1,054 个 GeneratorList 槽、0/41 策略、TIASkirmishList 0 选中、T-34 闭包 0 命中。所以从 NDF 数据流看，原版 AI 没有入口执行它（C++ 是否有硬编码路径未证）。它更像一个**有运行时类（`TMacroAction_Harass`）、有专属法文调试日志、但没接入任何策略的「攻击型骚扰」闲置预设**。

**关键数字**：**1** 对象 / **4** 声明属性（全是公共字段，无专属） / 入边 **0** / 出边 **6**→**6** 池（**40** 元素，Σ **4,590**） / 同 tuple 宏 **13**（Attack 12 + Harass 1） / 生成器槽 **0** / 可达策略 **0** / T-34 **0**。

> **先纠正四点**：① Harass 只有 4 个声明属性，没有任何专属字段；`PoolType` 等 6 个 EXE 基类槽在 NDF 里**未声明**，不能写。② 类存在 ≠ 原版在用：它在全库 ObjectReference 图中 **0 入边**。③ EXPR 导出名是 `Harrass_attaque`（Harrass 双 r），搜索时两个拼法都要试。④ 它不是英文普通词 "harass" 的证据——本档的行为语义只能到名字 / RTTI / 一条调试串为止。

## 1. 数据速览

| 项 | 结果 |
|---|---|
| class index | **351**（`TMacroActionDescriptor_Harass`） |
| 实例数 / 排名 | **1**；按实例数排 **363/375**（144 类同为 1 实例，131 个排前、12 个排后；按 -实例数、class_id 排序） |
| 10 宏类排名 | **10/10 最少**（Capture 50 > Attack 43 > Defense 22 > AirStrike 19 > Wait 17 > Test 14 > Deploy 13 > Supply 10 > Reco 4 > **Harass 1**） |
| id | **120995**（唯一；跨度只有它自己） |
| 顶层 / 导出 | **1/1 top-level**；唯一 EXPR 导出 `$/GFX/Everything/Harrass_attaque`（全树 15,874 条路径） |
| 普通名字 | **没有** `ClassNameForDebug` / `_ShortDatabaseName` / 字符串属性；辨认靠 EXPR 名 |
| 声明属性 | **4**：GenerationType（pid 1909）、ProdProperties（1910）、PoolModelList（1911）、NumberOfMacro（1912） |
| 值 | GenerationType=**1**；ProdProperties=**[2,6]**；PoolModelList=**6 池**；NumberOfMacro=**1**；4/4 有值（fill=1.0） |
| 入边 / 出边 | 入 **0**；出 **6**（只到 `TPoolModel`，6 个不同池，class 346） |
| 池 → 元素 | 6 个池 → **40 个 TPoolElement**（8/5/7/6/8/6）；Σ Price×Nb=680/635/800/420/875/1180（**4,590**） |
| 生成器 / 策略 | 0/152 生成器、0/1,054 槽、0/41 策略可达、TIASkirmishList 0 选中 |
| T-34 闭包 | 295 对象 / 107 类；Harass **0**；`data/editor/project.json` 0 命中 |
| 形态 | 只有 1 种：Gen1 + 全字段 + Attack 6 池 tuple |
| 声明属性数 | 4（与 Test 并列第 2 少；仅 Wait 的 2 个更少） |

数据 fingerprint：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 顶层）。2026-12-22 只读重算。

## 2. 它做什么：对象图、运行时类、证据边界

```text
TIAGeneralStrategy ×41（FirstGenerator / TransitionList）
   → TSequenceGeneratorDescriptor_Wargame ×152
      → GeneratorList（1,054 项）
         ├─ Capture 266 / AirStrike 246 / Attack 160 / Supply 132 / Defense 125
         ├─ Wait 70 / Deploy 33 / Test 14 / Reco 8
         └─ Harass 0  ← 没有入口指向下面这个对象
TMacroActionDescriptor_Harass #120995（唯一，0 入边）
   ├─ GenerationType = 1
   ├─ ProdProperties = [2,6]
   ├─ NumberOfMacro = 1
   └─ PoolModelList → 6 个 TPoolModel → 40 个 TPoolElement
        ├─ 120586 PoolModel_ATK01（8 元素，Σ680）
        ├─ 120587 PoolModel_ATK02（5，Σ635）
        ├─ 120588 PoolModel_ATK03（7，Σ800）
        ├─ 120589 PoolModel_ATK04（6，Σ420）
        ├─ 120590 PoolModel_ATK05（8，Σ875）
        └─ 120591 PoolModel_Attaque_Marine（6，Σ1180，PoolType=2）
```

**它“是什么”的硬证据只有三块：**

1. **类、实例、字段、引用**（NDF 数据，确定）。它是 10 个 `TMacroActionDescriptor_*` 之一（全族 193 个对象），属于战略 AI 的宏动作描述符：`GeneratorList` 的每一项由 `TSequenceGeneratorDescriptor_Wargame` 持有，指向一个宏动作对象；宏对象再用 `PoolModelList` 给出 `TPoolModel → TPoolElement` 的兵种 / 预算池。它自己只有一个实例、4 个公共字段、6 个出边。
2. **运行时类存在**（RTTI，确定）。`TMacroActionDescriptor_Harass`（re_rtti 12037）与 `TMacroAction_Harass`（12038）都在；EXE 里有完整类注册 / 描述符工厂 / action ctor / 两张 vtable（见 §8）。所以它不是只有数据、没有代码的空壳类。
3. **名字与唯一专属日志**（推测）。类名 `Harass` =「骚扰」；EXPR 名 `Harrass_attaque` 直读是「骚扰·进攻」；`TMacroAction_Harass` 主 vtable 第 22 槽（0 基，0x106dec0，唯一只属于 Harass 的方法之一）里的唯一法文串是 **「La mission ne s'est pas lancée... louche」**（“任务没有启动……可疑”），最终返回 `[this+0x14]==9`。这强烈暗示它是围绕「mission（任务）」状态机实现的动作，**但不能证明它就是“hit-and-run / 袭扰”或任何具体战术行为**。

**关于语义的谨慎边界**：Steel Division: Normandy 44 官方 Modding Manual 的 AI 节只解释了 `TSequenceGeneratorDescriptor` 是 AI 激活时的 priorities、`MacroAction` 描述符在 `SkirmishMacros`、`TPoolModel` 描述每个动作所需单位；没有任何地方点名 Harass 或解说它的行为。原版 6 个池又恰好是 Attack 的全套配兵，并没有为「骚扰」单独设计轻量兵种池。所以最稳妥的读法是：**Harass 是“攻击型骚扰”的宏动作类别/预设，具体行为未证；原版没有数据入口调用它。**

## 3. 唯一实例 #120995 全字段

| 项 | 值 |
|---|---|
| class | `TMacroActionDescriptor_Harass`（class index 351） |
| id / offset | `#120995` / 17981294 |
| top-level | True（在 TOPO 里） |
| EXPR 导出 | `$/GFX/Everything/Harrass_attaque`（唯一，拼写 Harrass 双 r） |
| 字符串属性 | 无 |
| GenerationType | `1`（Int32） |
| ProdProperties | `[2, 6]`（List，2 个 Int32） |
| PoolModelList | `[120586, 120587, 120588, 120589, 120590, 120591]`（List，6 个 ObjectReference，target class 346） |
| NumberOfMacro | `1`（Int32） |
| 缺失/缺省 | 无（4/4 全部写出） |
| 任何入边 | **0**（不是“除了生成器以外为 0”，是 0） |

**“Harrass_attaque” 的拼写**：类名是 `TMacroActionDescriptor_Harass`（单 r）；EXPR 导出与对象名是 `Harrass_attaque`（双 r）。NDF 的 STRG / TRAN 里搜 `harass` / `harcel` / `harassment` 都没有结果；只在 EXPR 导出路径里能看到这个拼写。**用单 r 搜 EXPR 会搜不到对象名，用双 r 搜类名也搜不到。** 这看起来像原作者笔误，也可能暗示它来自某个旧 WIP 名字，未证。

## 4. 四个声明属性

### 4.1 `GenerationType`（Int32 / enum TMacroActionGenerationType；prop 1909；1/1）

**值分布**：`1`×1（唯一值）。**全族 1..9 的分布**：1=109、2=7、3=14、4=7、5=2、6=1、7=42、8=8、9=3（共 193）。

**语义（推断）**：生成模式枚举。1 是全族最主流、跨 7/10 类的值（Attack 37、Capture 31、Defense 15、AirStrike 15、Supply 8、Wait 2、Harass 1），多数类的常规对象用它，最像“正常生成 / 执行”。EXPR 名把其它值分得很清楚：4/8 的名字带 `*Maintain*`；7 主要是 Deploy 13/13、Wait 15/17、开局教程、Capture 分区、AirStrike/Defense 各 1；3 只属 Test；9 只属 Reco；5 只属 Defense；2 只属 Capture；6 只属 Attack 的 121107。**但 `TMacroActionGenerationType` 的成员名在 NDF 和 EXE 里都读不到**（EXE 只有类型名），所以这些都是分布推断。

**改法**：照 #120995 写 `1`；不要从 Deploy 抄 7 或从 Reco 抄 9。Harass 没有 GT4/8 的 Maintain 样本，Maintain 语义未证。实验：`HARRASS-T3`。

### 4.2 `NumberOfMacro`（Int32；prop 1912；1/1）

**值分布**：`1`×1。全族 8/10 类有它（Wait/Test 没有）；有值的 139 个对象里 1=130、2=6（Capture 4 + Attack 1 + Defense 1）、3=3（Capture）。Harass 只有 1。

**语义（推断）**：名字直读“宏动作数量”。可能有“一次生成/处理的宏动作份数”的意思，但没有 Harass 的 2/3 样本，也没有代码级证据；**不要**与 Reco 的 `MaxNumberOfReco` 混（不同字段，不同类）。它也不是池数（6）、池元素数（40）或生成器槽数（0）。实验：`HARRASS-T5`。

**改法**：照 donor 写 1；改 2/3 之前先实验。

### 4.3 `PoolModelList`（List<ObjectReference→TPoolModel>；prop 1911；1/1）

**分布**：len6×1；6 条引用 → 6 个不同 `TPoolModel` → 1 种 tuple；target class 346；0 个 class mismatch；无重复；最大长度 6。

| # | 池 id | EXPR / 名字 | PoolType | 元素数 | Σ Price×Nb | 被多少宏引用 | 宏类构成 |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | 120586 | `PoolModel_ATK01` | —（缺省） | 8 | 680 | 15 | Attack 13 + Defense 1 + Harass 1 |
| 2 | 120587 | `PoolModel_ATK02` | — | 5 | 635 | 15 | Attack 13 + Defense 1 + Harass 1 |
| 3 | 120588 | `PoolModel_ATK03` | — | 7 | 800 | 15 | Attack 13 + Defense 1 + Harass 1 |
| 4 | 120589 | `PoolModel_ATK04` | — | 6 | 420 | 15 | Attack 13 + Defense 1 + Harass 1 |
| 5 | 120590 | `PoolModel_ATK05` | — | 8 | 875 | 15 | Attack 13 + Defense 1 + Harass 1 |
| 6 | 120591 | `PoolModel_Attaque_Marine` | **2** | 6 | 1180 | 13 | Attack 12 + Harass 1 |

**这个 tuple 不是 Harass 专属**：它与 12 个 Attack 对象的 `PoolModelList` 逐项相同（120345、120354、120510、120522、120585、120980、120981、120987、120988、120989、120992、120993）；13 个精确 tuple 用户 = 12 Attack + Harass。其中 5 个 Attack 被 GeneratorList 引用（共 61 槽 / 44 个不同生成器）：120345 30 槽/18 生成器、120354 9/9、120510 16/11、120522 2/2、120585 4/4。120586–120590 还额外被 Attack 120539（Attaque_Mixte）与 Defense 120676（Defense_Mixte）引用（它们用 `[120586..120590,120667]`，不含 120591）；120591 没被这两个用。因此池共享面比 tuple 面大：**15 个池用户、7 个有生成器槽、65 槽**。

**约束**：`PoolModelList` 是内联 `List<ObjectReference>`（不是 `TEugBListPBaseClass` 引用）。同 tuple 的两个 wrapper 是 `125960 PoolModelList_Attaque_test`（6 池全同）与 `126012 PoolModelList_Attaque_Mixte_Standard`（120586–120590 + 120667）；两者 top-level、入边 0，**不是** PoolModelList 的合法目标（class 370 vs 346）。

**改法**：换 tuple → 克隆 #120995，改内联列表（target 必须 class 346）。改池内容 → **先克隆 TPoolModel 再克隆它的每个 TPoolElement（class 350）**（40 个元素里 36 个不是 Required、33 个不是 FixedNb）。顺序 / 长度语义未测。实验：`HARRASS-T6`、`HARRASS-T7`、`HARRASS-T10`。

### 4.4 `ProdProperties`（List<TProdProperty>；prop 1910；1/1）

**分布**：`[2,6]`×1。全族 161/193 个对象有值，分布为：`[1]`57、`[1,6]`30、`[2,4,6,8]`25、`[1,7]`14、`[2,6]`9、`[2,4,8]`7、`[1,4,6,8]`5、`[2,8]`3、`[1,8]`3、`[2,4,6]`2、`[2]`2，其余 4 种各 1。**`[2,6]` 只有 Supply（8/8 有值者）与 Harass（1/1）使用**；而 Harass 的兵种池却完全是 Attack 的。

**语义（未知）**：生产属性枚举（RTTI：`evector<TProdProperty>`）。2 与 6 各代表什么生产类别 / 阶段 / 装备组，没有任何成员名可读。它不是 bitmask（列表能装 6，不是 2 的幂）、不是引用、不是对象 id。为什么 Harass 用 Attack 的池却写 Supply 的 [2,6]，原因未知——可能只是复制 Attack 后改了这一个字段，也可能是“骚扰”需要的生产类别；无证据。

**改法**：照 donor 写 `[2,6]`；不要因为共享 tuple 就抄 Attack 的 `[2,4,6,8]`。实验：`HARRASS-T4`。

### 4.5 严格 schema：EXE 基类 10 槽 vs NDF 4 个

EXE 的基类字段注册函数 `0x10742b0` 为所有宏子类注册了 10 个槽：GenerationType +0x0c、ProdProperties +0x10、PoolModelList +0x20、PoolType +0x30、LaunchASAP_RatioMin +0x34、RatioMax +0x38、WithdrawalFactor +0x3c、NumberOfMacro +0x40、MaintainForever +0x44、MaintainDescriptor +0x45。**NDF 的 Harass 只声明其中 4 个**（GenerationType / ProdProperties / PoolModelList / NumberOfMacro）。NDF 没有继承：4 个就是全部；写 `PoolType` 等兄弟字段会违反严格 schema（全库 602,046 次属性使用 0 次越界）。EXE 的类描述符对象大小 0x48 正好到 +0x45 为止；ctor 不初始化任何额外字段（见 §8）。

## 5. 入边、可达性、T-34

- **入边 0**：对全库 **126,019** 个对象的所有属性（递归 List / MapList / Map 里的 ObjectReference）做全量扫描，**385,812 条 ObjectReference 里没有一条指向 #120995**；指向整个 Harass 类（1 个对象）的也是 0。因此不仅是“ GeneratorList 为 0”，而是普通的对象图里完全没有消费者。
- **GeneratorList**：152 个生成器 / 1,054 个槽。宏类槽数：Capture 266、AirStrike 246、Attack 160、Supply 132、Defense 125、Wait 70、Deploy 33、Test 14、Reco 8、**Harass 0**。被引用的不同宏对象 163/193（30 个闲置；120995 是其中之一）。Harass 是**唯一 0 槽的宏类**。
- **策略**：41 个 `TIAGeneralStrategy`、260 个 `TIAGeneralStrategyTransition`、1 个 `TIASkirmishList`（#119925；`IAStrategyListForSoloCampaign` 22 个 strategy）。**0/41 策略可达 Harass**（无入边，也无需做 Origine 门控 BFS）。#119929「AI Rush」等 22 个被 solo 列表选中的策略里也没有它。TIASkirmishList 的其它字段（`IATestAntiRegressionDescriptor` 8 项、`IAStrategyConfiguration` 3 项）也无 Harass 引用。
- **T-34 闭包**：`Unit_T34_85M #19914` 的 ObjectReference BFS = **295 对象 / 107 类**；其中 1 个 `TIAStratModuleDescriptor`、**0 个** `TMacroActionDescriptor_*`、0 个 `TSequenceGeneratorDescriptor_Wargame`。`data/editor/project.json` 里 grep `Harass` / `120995` → 0 命中。它不是单位模块，编辑单位时不会碰到它，只能在表编辑器 / NDF 脚本里改。

**结论**：**NDF 数据中不存在 Harass 的执行入口。** 如果某个 mod 想“让原版 AI 会骚扰”，只改 Harass 自身字段/池不会发生任何事；要么把它接进一个克隆生成器的 GeneratorList（`HARRASS-T1/T2`），要么找 C++ 里是否有硬编码（无证据）。

## 6. 兄弟类对照（10 个 `TMacroActionDescriptor_*`，193 个对象）

| 类 | 对象 | 声明属性 | 生成器槽 | 被引用对象 | PoolModelList | GenerationType 分布 | 备注 |
|---|---:|---:|---:|---:|---|---|---|
| Capture | 50 | 10 | 266 | 42 | 33 obj / 55 refs | 1:31, 7:9, 2:7, 8:2, 4:1 | 最大；独有 CaptureType/CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CommandUnitStayStill |
| Attack | 43 | 10 | 160 | 35 | 29 obj / 107 refs | 1:37, 7:3, 8:1, 4:1, 6:1 | **12 个对象共用 Harass 的 6 池 tuple（其中 5 个被引用）**；PP 主流 [2,4,6,8] |
| Defense | 22 | 9 | 125 | 20 | 12 obj / 29 refs | 1:15, 8:3, 5:2, 4:1, 7:1 | 120676 Defense_Mixte 用 120586–120590（+120667） |
| AirStrike | 19 | 6 | 246 | 19 | 14 obj / 20 refs | 1:15, 8:2, 7:1, 4:1 | PP 全 [1] |
| Wait | 17 | 2 | 70 | 13 | 0 | 7:15, 1:2 | 只有 GenerationType+Duration |
| Test | 14 | 4 | 14 | 14 | 0 | 3:14 | 只在生成器 120500；PP 固定 [1,7]；与 Harass 并列 4 字段 |
| Deploy | 13 | 5 | 33 | 10 | 10 obj / 15 refs | 7:13 | 全 GT7；PP 全 [1] |
| Supply | 10 | 6 | 132 | 6 | 6 obj / 12 refs | 1:8, 4:2 | **唯一与 Harass 同用 PP=[2,6]**；带 MaintainForever/PoolType |
| Reco | 4 | 7 | 8 | 4 | 3 obj / 5 refs | 9:3, 4:1 | 独有 MaxNumberOfReco / MaintainDescriptor；Gen9 专属 |
| **Harass** | **1** | **4** | **0** | **0** | **1 obj / 6 refs** | **1:1** | 本档；最小类；唯一 0 槽；无专属字段 |

**要点**：Harass 的 4 个字段全是公共字段（`shared_property_matrix`：GenerationType 10/10 类、ProdProperties 9/10、PoolModelList 8/10、NumberOfMacro 8/10），没有任何专属字段。它的全部特殊性在**没有入边**，以及**“Attack 的 6 池 + Supply 的 PP”这个组合**。

## 7. 事件 / 共享 / 典型样本

唯一典型样本就是 #120995 自己（全类唯一）。若需要“对照样本”，请看共享 tuple 的 5 个被引用 Attack：

| id | EXPR | PP | 槽 / 生成器 |
|---|---|---|---:|
| 120345 | `Attaque_attaque_ATK` | [2,4,6,8] | 30 / 18 |
| 120354 | `Attaque_neutre_ATK` | [2,4,6,8] | 9 / 9 |
| 120510 | `Attaque_attaque` | [2,4,6,8] | 16 / 11 |
| 120522 | `Attaque_conquete` | [2,4,8] | 2 / 2 |
| 120585 | `Attaque_attaque_DEF` | [2,4,6,8] | 4 / 4 |

**控件实验建议**：把 120345 换成 #120995（B）；把 120345 换成只改 PP→[2,6] 的 120345 克隆（C）；把 #120995 换成只改 PP→[2,4,6,8] 的克隆（D）。三者比较才能把“类的行为”与“PP 差异”分开（`HARRASS-T2`）。

全部 13 个 tuple 用户（12 Attack + Harass）见 Appendix B。

## 8. 运行时与 EXE 逆向证据（只读 pefile/capstone）

### 8.1 RTTI

`archive/shelved/reverse_engineering/re_rtti.txt`：

- **12037** `.?AVTMacroActionDescriptor_Harass@IAStrat@IA@Eugen@@`
- **12038** `.?AVTMacroAction_Harass@IAStrat@IA@Eugen@@`
- 12039 `.?AVTTreeGenerator_GroupAttackSafely@IAStrat@IA@Eugen@@`（**相邻，不是 Harass 专属行为树；未证关联**）
- 12005 `TMacroActionDescriptor_Wargame`（基类）、12006 `TMacroActionDescriptor`（更上层）
- 搜 `Harass` 在 RTTI 全文只有 12037 / 12038 两行 → **没有 `TTreeGenerator_Harass`**。

### 8.2 类注册与描述符工厂（NDF 看到的描述符类）

- 类名串 `0x19f4cb4` = `TMacroActionDescriptor_Harass`，xref `0x1047104`（在类注册函数 **0x10470a0** 内）。
- `0x10470a0`：`alloc 0xac` → `call 0x54f140([0x2058ce8] 基类, factory=0x1067250, name=0x19f4cb4, size=0x48, 0)` → 存入 **`[0x2058cf4]`**。即描述符类对象大小 **0x48**。
- 描述符工厂 / ctor **0x1067250**：`push 0x48` → `call 0x556f90`（分配）→ `call 0x1023b20`（基类 ctor）→ `mov [esi],0x19f4be4`；返回。**没有初始化任何 +0x48 的字段**，也没有子类字段注册函数（对照：Reco 有 0x1074210 注册 MaxNumberOfReco +0x48）。`[0x2058cf4]` 的 xrefs 是 `0x1029c27 / 0x102dbcd / 0x10470d2 / 0x104711b / 0x1047131 / 0x1067276 / 0x1091f41`（类生命周期/工厂/类表），无字段注册。
- 描述符 vtable **0x19f4be4**（RTTI COL `0x1c115dc` → type descriptor `0x1f6edf4`），共 **12** 项：`0x102db90, 0x5690b0, 0x1091f40, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0x55d190, 0x55d5d0, 0x563b90, 0x1046350, 0x501ea0`。

**结论**：Harass 描述符与其它宏子类一样只带基类 10 个槽；NDF 只声明 4 个公共字段，没有隐藏的 Harass 专属字段。

### 8.3 运行时动作类 `TMacroAction_Harass`

- ctor **0x1023cc0**：`call 0x1023d80`（基类 ctor）→ `mov [esi],0x19f4c18` → `mov [esi+0x20],0x19f4c84` → `mov word ptr [esi+0xc8],0`。
- 对象大小 **0xcc**（分配它的函数是 **0x1046360**：分配 0xcc、call 0x1023d80、写双 vtable、零 `[edi+0xc8]`、把对象追加进 `[ebx+0x70]` 的 vector；函数入口可能早于 0x1046360，未直接命名）。
- **主 vtable 0x19f4c18**（RTTI COL `0x1c11644`）：26 个函数指针（`0x19f4c18–0x19f4c7c`）。
- **次 vtable 0x19f4c84**（COL `0x1c1169c`）：1 项 `0x107cf90`（adjustor thunk）。

**26 个槽中 12 个是 Harass 专属**（其它 9 个 TMacroAction_* 类没有任何一个用同函数）：槽 0–7（ctor/dtor 一族，地址各不相同）与行为槽 **10=0x1091a30、14=0x1070470、21=0x106f930、22=0x106dec0**。槽 16=0x106ca50 与 AirStrike/Reco/Test 共用；其余 13 个槽与若干兄弟类共享。

### 8.4 主 vtable 第 22 槽（0 基）0x106dec0 与法文调试串

- 串地址 **0x19f4ce0**：`La mission ne s'est pas lancée... louche`（“任务没有启动……可疑”），全 EXE 只出现 1 次；xref **`0x106df24`**（`push 0x19f4ce0`，在 0x106dec0 内）。
- `0x106dec0` 的大意：
  1. `call 0x106e0f0`；返回 al==0 就直接 return。
  2. 在 `[eax+0x78]` 所指数组（`[ecx+0x70]` 起、`[ecx+0x74]` 个）里找 `this`；**找不到就 push 0x19f4ce0** 构造/记录这条警告；末尾 `cmp dword [edi+0x14],9; sete al; ret`。
  3. 找到时还有几项判断（`[eax+0x14]==3`、`[edi+0x30]`、`[edi+0xc8]`、`[eax+0x3c]` 的目标方法等），部分分支 `mov dword [edi+0x14],7`；之后 `call 0x10889b0`、`0x10881d0` 等。
- 解释：这是一个 **action 对象**上的方法（ecx=this，0xcc 对象），不是描述符上的；`[this+0x14]` 是状态码（部分分支置 7，末尾比较 9）；有「mission」概念和“没有启动”的警告。**没有反编译 helper，不知道方法名、状态枚举和列表含义；不能把它当游戏行为证据。** 它只说明 Harass 运行时类确实围绕一个「mission」状态机写。

### 8.5 字符串命中

EXE 里 ASCII `Harass` 只有 3 处：`0x19f4cb4`（类名）、`0x1f6ee17` 与 `0x1f6ee4d`（RTTI mangled names）。`Harrass` / `HARC` 等为 0；UTF-16 也为 0。除 0x19f4ce0 外没有别的 Harass 专属消息。NDF 的 STRG / TRAN 也没有 `harass` / `harcel` / `harassment`（EXPR 的 `Harrass_attaque` 是 TRAN 路径，不在字符串表）。

### 8.6 解读

- **类是真的**：两类 RTTI、类注册、描述符 ctor、运行时 ctor、26 槽 vtable 都完整。
- **行为是未知的**：没有反编译出算法，也没有任何 NDF 数据引用。`TTreeGenerator_GroupAttackSafely` 与 Harass 的地址相邻、都可能被某个上层 AI 调用，但没有 xref 证明它消费 Harass；**不要因为地址相邻就下结论**。
- **“闲置”是数据事实，“为什么闲置”是猜测**：可能是废弃原型、被移除入口的实验性动作、或 C++ 另有入口；都不能确定。

## 9. 怎么用 / 怎么改

1. **定位**：class index **351**；唯一对象 **#120995**，top-level，EXPR `$/GFX/Everything/Harrass_attaque`（Harrass 双 r）；没有短名/字符串。表编辑器按类或 id 找；它不是单位模块，不在 `/unit` 的 T-34 闭包（295 对象 / 107 类），`data/editor/project.json` 0 命中。
2. **判断目标**：原版**没有任何对象引用它**（0 入边，0 个 GeneratorList 槽）。原样保留不会改变原版 AI；要研究或启用，克隆隔离整条策略链（`TIAGeneralStrategy` → `FirstGenerator`/`TransitionList` → `TSequenceGeneratorDescriptor_Wargame` → `GeneratorList`），**不要改共享的生成器 / 策略 / transition**。
3. **最小激活路径**：选一个可达且简单的策略，例如 **119929「AI Rush」**（FirstGenerator **119979**；TIASkirmishList #119925 的 solo 列表包含 119929）。克隆 119929 与 119979，在克隆生成器的 GeneratorList 里**追加或替换**一项为 `ObjectReference → #120995`，原对象一律不动。是否被泛型消费、是否报错只能靠 `HARRASS-T1/T2` 实测。
4. **改 Harass 自身**：先克隆 #120995。四个声明属性照 donor 写：`GenerationType=1`、`ProdProperties=[2,6]`、`NumberOfMacro=1`、`PoolModelList=[120586..120591]`。**不要写** `PoolType / MaintainForever / LaunchASAP_RatioMin / RatioMax / WithdrawalFactor / TargetSelection` 等兄弟字段（NDF 严格 schema，写了越界）。
5. **改配兵**：不要动原版 6 个池——它们全是共享池（120586–120590 各 15 宏、120591 13 宏；含 5 个被引用的 tuple Attack + Attack 120539 + Defense 120676）。要改池内容先克隆 `TPoolModel`（346）→ 再克隆它 `ModelList` 里的每个 `TPoolElement`（350）→ 再改；或者给克隆 Harass 换另一组 `TPoolModel` 引用。`PoolModelList` 是内联 `List<ObjectReference>`，不是 `TEugBListPBaseClass` wrapper（125960/126012）。
6. **验证**：写回后回表核对 (id, class_id)：Harass 351、TPoolModel 346、TPoolElement 350、TSequenceGeneratorDescriptor_Wargame 330、TEugBListPBaseClass 370；`PoolModelList` 必须仍是 `ObjectReference` 列表且目标 class=346；克隆对象要保持 top-level 与 EXPR 名。进游戏只按下面的实验规格；本档**没有跑过游戏**。

> **想复现 Harass 的行为**：先做 T1（能否被 GeneratorList 消费）与 T2（类差异还是 PP 差异），两者都过再进行 T3–T10 的参数扫描。仅改 #120995 自身的字段，对原版 AI 的预期影响是 0。

## 10. 坑（Pitfalls）

1. **EXPR 名是 `Harrass_attaque`（双 r）**；类名 `Harass` 是单 r。搜 `Harass` 找不到 EXPR 名，搜 `Harrass` 才找得到。
2. **0 入边**：全库 126,019 对象 / 385,812 条 ObjectReference 递归扫描，没有任何对象引用 #120995；不是“只有 GeneratorList 没写”。
3. **0/152 生成器、0/1,054 槽、0/41 策略、0 个 TIASkirmishList 选中的策略** → 原版数据没有 Harass 的入口。改它不会改变原版 AI（C++ 硬编码未证）。
4. **6 个池全是共享池**：120586–120590 各 15 宏（Attack 13 + Defense 1 + Harass 1）、120591 13 宏（Attack 12 + Harass 1）；其中 15 个池用户有 7 个被 GeneratorList 引用、**65 槽 / 48 个不同生成器**。改池内容会波及它们；必须克隆 `TPoolModel` + 所有 `TPoolElement`。
5. **tuple 不是 Harass 专属**：与 12 个 Attack 对象完全相同（5 个被引用：120345/120354/120510/120522/120585，共 61 槽 / 44 生成器）。12 个对象里 7 个（120980/120981/120987/120988/120989/120992/120993）也是 0 槽——不是所有同 tuple 对象都在用。
6. **唯一显式字段差异是 PP**：Harass `[2,6]`，12 个 Attack 是 `[2,4,6,8]`（或 [2,4,8]、[2,4,6]、[2,8]）——不要因为共享池就抄 Attack 的 PP。
7. **严格 schema**：Harass 只有 4 个声明属性（pid 1909–1912）；不能写 PoolType / MaintainForever / LaunchASAP_RatioMin / RatioMax / WithdrawalFactor / MaintainDescriptor / TargetSelection / Duration / TestType。EXE 基类给所有宏留了 10 个槽（到 +0x45），不代表 NDF 能写。
8. **不要以为写进 GeneratorList 就一定生效**：泛型消费与否、是否报错，必须实测（T1/T2）。可能被接受 / 被忽略 / 加载错误 / 崩溃。
9. **GeneratorList 属于 `TSequenceGeneratorDescriptor_Wargame`**，不是 Harass 的字段；激活改的是生成器（克隆 strategy → generator → 换入引用）。
10. **生成器共享严重**：152 生成器 / 41 策略 / 1,054 槽 / 163 个宏被引用；改一个 reachable 生成器可能改多个策略。克隆策略 + transition + 生成器。
11. **PoolModelList 是内联 ObjectReference 列表**；不要填 `TEugBListPBaseClass` wrapper：125960（6 池全同）、126012（120586–120590+120667）都 top-level、入边 0、class 370，填进去 target class 不匹配。
12. **TPoolModel（346）是顶层；TPoolElement（350）是子对象**（40 个）。只克隆池而不克隆元素，元素仍共享。
13. **120591 是唯一 PoolType=2（PoolModel_Attaque_Marine）**；其余 5 个缺省。**Harass 自己没有 PoolType 字段**——不要臆造。
14. **GenerationType=1 是主流默认（109/193）但不是唯一语义**；不要从 Deploy 抄 7、从 Reco 抄 9，也不要把 4/8 当 General。枚举成员名不存在于 EXE/NDF。
15. **ProdProperties 是 List<Int32>**：不是 bitmap（6 不是 2 的幂）、不是对象引用；不要填池 id / 字符串。2 与 6 的含义未证。
16. **NumberOfMacro=1 不是池数（6）/元素数（40）/槽数（0）**；全族 1/2/3 都有，但 Harass 只有 1 样本。
17. **对象没有字符串名**：别找 `_ShortDatabaseName` / `ClassNameForDebug`；用 class 351 + id 120995 + EXPR 名定位。
18. **class 核对**：Harass 351；TPoolModel 346；TPoolElement 350；TSequenceGeneratorDescriptor_Wargame 330；TEugBListPBaseClass 370。ObjectReference 带 (id, class_id)。
19. **NDF 字符串/TRAN 里搜不到 Harass**（只有 EXPR `Harrass_attaque`）；不要把英文 harass、TEnumUnitTypeForPool 索引或 UI 字符串当本类。
20. **RTTI 只有 TMacroActionDescriptor_Harass / TMacroAction_Harass；没有 TTreeGenerator_Harass**。相邻的 `TTreeGenerator_GroupAttackSafely`（12039）不能因为地址相邻就认定被 Harass 使用。
21. **0x106dec0 的「La mission ne s'est pas lancée... louche」是调试警告**，不是已观测的游戏行为；该函数是运行时对象方法，不在 NDF 数据里。
22. **EXE 里 Harass 只有 3 处 ASCII 命中**（类名 + 2 个 RTTI 名），没有可读的枚举成员名/行为文本；不要拿普通英文词当证据。
23. **本档只读 `everything.ndfbin`**；没查其它文件/存档/脚本/别处 NDF，如果别处有引用须重核。
24. **没有原版生成器引用** → 任何“改 Harass 参数 → AI 行为变化”的断言在实测前都是空话；先过 T1/T2。
25. **旧深档只有对照行**（TSequenceGenerator/TPoolModel/TPoolElement/各宏兄弟）；没有任何 Harass 行为结论可引用。计数一致：1 对象 / 0 槽 / 6 池 / PP [2,6] / GT 1。
26. **E-001 不适用**：Harass 的 4 个字段全是 Int32 或 List（Int32 / ObjectReference），没有 0x09+0xAAAAAAAA import 值，也没有 TRAN 下标作为值。（EXPR 导出路径是另一回事。）

## 11. 证据清单

- **类身份**：classes[351] = `TMacroActionDescriptor_Harass`；声明属性 4 个（pid 1909–1912）；对象数 1；rank 363/375；10 宏类里最小。
- **对象 #120995**：top-level；offset 17981294；无字符串；唯一 EXPR `$/GFX/Everything/Harrass_attaque`；全树 15,874 条路径。
- **原始值**：GenerationType=1；ProdProperties=[2,6]；PoolModelList=[120586..120591]；NumberOfMacro=1；4/4 有值。
- **入边 = 0**：385,812 条 ObjectReference 全扫，零命中（类级也是 0）。
- **GeneratorList**：152 生成器 / 1,054 槽：Capture 266、AirStrike 246、Attack 160、Supply 132、Defense 125、Wait 70、Deploy 33、Test 14、Reco 8、Harass 0；163/193 宏被引用；30 个未用（含 120995）。
- **策略**：41 策略 / 260 transition / TIASkirmishList #119925（22 solo strategy）；Harass 0 可达、0 选中。
- **出边**：6 → 6 池（120586–120591）→ 40 元素；Σ 680/635/800/420/875/1180 = 4,590；PoolType=2 仅 120591。
- **共享**：120586–120590 各 15 宏；120591 13 宏；15 个池用户中 7 个有生成器槽 = 65 槽 / 48 个不同生成器。
- **tuple**：13 个精确用户 = 12 Attack + Harass；5 个被引用的同 tuple Attack 共 61 槽 / 44 生成器；7 个 Attack 0 槽。
- **wrapper**：125960 PoolModelList_Attaque_test（6 池全同）、126012 PoolModelList_Attaque_Mixte_Standard（前 5 池 + 120667）；都 top-level、入边 0。
- **T-34**：闭包 295 对象 / 107 类；Harass 0；project.json 0。
- **EXE**：类注册 0x10470a0；描述符工厂 0x1067250；descriptor vtable 0x19f4be4（12 项）；runtime ctor 0x1023cc0；主 vtable 0x19f4c18（26 项）；次 vtable 0x19f4c84（1 项）；槽 22 = 0x106dec0；串 0x19f4ce0 xref 0x106df24；ASCII Harass 3 处；无 TTreeGenerator_Harass。
- **数据快照**：1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 顶层。
- **一致性**：schema_reference 28767 起（1 object / 4 props; used 1/1×4; fill 1.0×4）；旧 bigmek schema 1 objects/4 props；TSequenceGenerator 档 Harass 0 occurrences；TPoolModel 档 6 refs/13 tuple；TEnumUnitTypeForPool 档 Harass 1/1 PML。

## 12. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

**统一建议**：固定地图/难度/种子，AI 对 AI ≥3 局；每臂只改一个变量；所有克隆在原对象不变的前提下进行；记录加载错误、崩溃、日志与可量化的 AI 行为（采购、首次进攻时间、损失、得分、是否打了就走）。

| id | 要验什么 | 摘要 |
|---|---|---|
| `HARRASS-T1-activate-in-generatorlist` | 0 入边的 Harass 能否被 GeneratorList 泛型消费 | 119929/119979 克隆；B 追加 #120995，C 放最前，D 替换一项；看报错/日志/行为是否变。 |
| `HARRASS-T2-class-vs-attack-twin` | 类差异还是 PP 差异 | 119929 的 120345 槽：A 原版；B→#120995；C→只改 PP 的 120345；D→PP 改 [2,4,6,8] 的 #120995；比较行为。 |
| `HARRASS-T3-generationtype` | GT1 的作用 | 克隆 #120995 改 GT=4/8/7/3 或删字段，放进 120345 槽；看是否执行/维持/只在开局。 |
| `HARRASS-T4-prodproperties` | PP [2,6] 的作用 | 改 [2,4,6,8]/[1,6]/[1]/[]/删字段；看采购兵种类别与错误。 |
| `HARRASS-T5-numberofmacro` | NumberOfMacro 份数 | 改 2/3/0/删；看并发动作或波次是否成倍。 |
| `HARRASS-T6-pool-selection-and-order` | 6 池语义/顺序 | 去海军池、只海军、倒序、单池、换 Mixte tuple；有/无海地图各跑，记录采购类型。 |
| `HARRASS-T7-pool-content-edit-isolation` | 改共享池的隔离 | 克隆 120586 + 全部 TPoolElement → 改一个 TypePriority 接到克隆 Harass；与原版 120345/120539/120676 对照。 |
| `HARRASS-T8-activation-side-effects-and-logs` | 0x106dec0 日志 | 接入后注意日志有无「La mission ne s'est pas lancée... louche」；测空/只含 Harass 的列表。 |
| `HARRASS-T9-clone-exports-and-topology` | 克隆写回形状 | 克隆 #120995 + 接到克隆 119979，查新 id/top-level/EXPR、class mismatch、原版是否不变。 |
| `HARRASS-T10-wrapper-and-invalid-target` | 目标类型硬约束 | 把 PoolModelList 指到 wrapper 125960 / TPoolElement / 不存在 id，看是否加载失败。 |

**T1 的判读**：若接入后出现可观测的新行为 → GeneratorList 按泛型宏消费 Harass；若加载失败或与原版行为完全一致 → 它不被数据路径消费，或需要特定条件/另有入口。**T2 的判读**：B 显著异于 C/D → Harass 类本身带不同行为；B≈C≈D → 只是 PP 的差异（Harass 行为等价于同 PP 的 Attack）。**T8** 的读法：日志出现 → 该 action 方法被调用且与“mission 未启动”状态相关；不出现 → 可能没被实例化。**没有任何一项已执行**。

完整 `what` 见 JSON 的 `tests` 数组（每项含固定策略/克隆步骤/判读标准）。

## 13. 开放问题

1. Harass 为什么有类、有 RTTI、有 1 个完整对象，却没有任何 GeneratorList 引用？废弃内容、开发中预设，还是另有入口？
2. EXE 有 `TMacroAction_Harass` 的 vtable/ctor/factory-like 函数 0x1046360，是否存在不通过 GeneratorList 的 AI 代码路径创建它？
3. EXPR `Harrass_attaque`（双 r）是笔误还是旧名遗留？是否暗示被砍掉的「harass attack」行为？
4. GenerationType=1 的官方枚举成员名是什么？1 是否真是「正常生成/执行」？
5. `ProdProperties=[2,6]` 的 2 与 6 各是什么？为什么 Harass 用 Attack 的池却写 Supply 的 [2,6]？
6. `NumberOfMacro` 的语义：并发动作数、一次生成份数、还是别的？Harass 只有 1 样本。
7. 6 个池在 AI 眼里是什么关系：并集搜索、顺序 fallback、陆/海分队、不同波次编组？Σ 680/635/800/420/875/1180 是预算还是权重？
8. 六池为什么恰好是 Attack 的整套 tuple？Harass 是否是 Attack 的克隆版，只改了 PP 和类名？
9. 120591 的 PoolType=2 是「海军池」还是别的维度？Harass 若被启用是否根本不看海池？
10. 12 个 Harass 专属 vtable 函数（0x1091a30 / 0x1070470 / 0x106f930 / 0x106dec0 等）各做什么？未反编译出算法。
11. 0x106dec0 的「La mission ne s'est pas lancée... louche」何时打印？`[this+0x14]==9` 是什么状态？`+0x18/+0x30/+0xc8` 各是什么？该函数是否在正常 Harass 执行路径上？
12. `0x106dec0` 在 `[this+8]+0x78` 的数组（`[ecx+0x70]` 起）里查 this——这是「已启动任务列表」还是别的？Harass 的 mission 与其他宏的 action 是否同一状态机？
13. 运行时对象 0xcc 字节，除 ctor 写 vtable 和 +0xc8 外其余字段未映射；能否从构造/使用代码恢复？
14. RTTI 相邻的 `TTreeGenerator_GroupAttackSafely`（12039）是否会生成 Harass 宏？没有调用关系证明。
15. 是否曾存在 `TTreeGenerator_Harass`？当前 RTTI 没有；若合并进 GroupAttackSafely，原设计是什么？
16. 把 #120995 接进 GeneratorList 后 AI 真的会执行吗？报错、忽略、还是正常？（T1/T2 的核心未知）
17. 若 GeneratorList 不消费它，是否有别的方式（其它宏类引用、AI 条件、脚本）让 Harass 生效？数据扫描没有发现入口。
18. #120995 的 top-level EXPR 导出（唯一）是否意味着它本来是为编辑器/模板准备的，而不是运行时策略？
19. 22 个 solo 策略里没有任何 Harass 槽，是否有某个策略（如 119929 AI Rush）「应有而漏了」？没有文档可证。
20. 是否还有别处 NDF（非 everything.ndfbin）/存档/脚本引用 Harass？本档只扫了 everything。
21. 其它类的 GenerationType 语义（4/8 Maintain、7 部署、9 侦察）都是分布推断；Harass 若启用应归哪种「常规」值？
22. Harass 的 6 个池是否是为高侵略策略预备的配兵，后来被 Attack 对象顶替？无版本差异数据。

## 14. 来源

- `docs/modules/DEEP_PLAN.md` §2（L27–L47）/ §3；`docs/modules/DEEP_QA.md`；`docs/modules/DEEP_ERRATA.md` E-001（不适用于本对象的字段）
- `data/reports/schema_reference.json:28767–28819`；`data/ndf/everything.ndfbin`（SHA-256 `6b829a65…`，全量只读解析）
- `docs/UNIT_SCHEMA.md:614`；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4、§4.2–4.4
- `docs/modules/05-identity-logic.md`、`docs/modules/00-overview.md`（grep Harass → 0）
- `docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json` / `.md`（macro_action_anatomy Harass 1/0/0；named_anomalies.harass_macro；unused 30）
- `docs/modules/deep/TMacroActionDescriptor_Reco.json` / `.md`（同族模板与 Harass 对照）；`TMacroActionDescriptor_Attack`、`Defense`、`AirStrike`、`Wait`、`Test`、`Deploy`、`Supply` 的 JSON / MD
- `docs/modules/deep/TPoolModel.json` / `.md`（84 池；120586–120591；15/13 宏；wrapper 125960/126012）；`docs/modules/deep/TPoolElement.json` / `.md`（元素字段、TEnumUnitTypeForPool 70 项）
- `docs/modules/deep/TEnumUnitTypeForPool.json` / `.md`
- `archive/shelved/reverse_engineering/re_rtti.txt:12005–12006, 12037–12039, 11912–11923, 12103–12105`
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`）：只读 pefile+capstone；`archive/shelved/tools_legacy/re_pe.py`；%TEMP% `wgr_harass_*.py` 复核脚本（未入库）
- `archive/shelved/bigmek_data/schema/class_schema_all.json:6629–6666`；`component_audit.json:7428 / 53347 起`；`archive/shelved/projects/editor/zh_labels.json:1643`
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/*.md`、`archive/research/rd_mod-src/development/docs/*.md`（grep → 0）
- web_search（2026-12-22）：`TMacroActionDescriptor_Harass` / `TMacroAction_Harass` / `SkirmishMacros Harass` / `TSequenceGeneratorDescriptor Harass` / `Eugen TMacroAction` → 无直接命中；唯一相关是 Steel Division: Normandy 44 Modding Manual 的 AI 节摘要（`TSequenceGeneratorDescriptor` / `TIAGeneralStrategyTransition` / `SkirmishMacros` / `TPoolModel` 概念，未点名 Harass）
- https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf （2026-12-22 直接 fetch 仍 404，仅能引 web_search 摘要）
- https://steamcommunity.com/app/251060/discussions/0/617329505862295184/ 、https://steamcommunity.com/app/251060/discussions/0/35222218945401841/ （玩家层面的 AI 观察，不涉及宏字段）

## 附录 A：6 个池的 40 个 TPoolElement（原始值）

`Required` / `FixedNb` 仅在对象里出现且为 True 时写 True；缺省按缺省读。完整的 TypePriority/TransportTypePriority 名称列表见 JSON `pool_usage.pools[*].elements`。

| 池 | 元素 | Req | Price | Nb | Fixed | TypePriority | TTP |
|---|---:|---|---:|---:|---|---|---|
| 120586 ATK01 | 120723 | T | 60 | 3 | | 52,50,51,21,66,1,38,17,18,65,4,5,40,43,25,54,61,49,35,68,45,47,29 | 41,3,67 |
| 120586 | 120724 | | 120 | 1 | | 51,52,50,21,66,1,18,17 | — |
| 120586 | 120725 | | 50 | 2 | | 66,4,5,45,35,17,18,1 | 41,3,67 |
| 120586 | 120726 | | 60 | 1 | | 16,55,53 | — |
| 120586 | 120727 | | 40 | 1 | | 7,1,44,39,5,6,65 | 41,3,67 |
| 120586 | 120728 | | 20 | 4 | | 43,25,54,61,49,35,68,45,47,29,65 | 41,3,67 |
| 120586 | 120729 | | 40 | 1 | T | 58,59,15,47,29,61 | 67,3,41 |
| 120586 | 120730 | | 60 | 1 | | 29,47,61,49,35,68 | 67,41,3 |
| 120587 ATK02 | 120731 | | 70 | 6 | | 52,50,51,21,66,38,17,65,41,3,4,5,40,43,25,54,61,49,35,68,45,47,29,18,1 | 41,3,67 |
| 120587 | 120732 | | 35 | 1 | | 7,6,1,44,39,5,65 | 3,41,67 |
| 120587 | 120733 | | 20 | 4 | | 43,25,54,61,49,35,68,45,47,29,65 | 41,3,67 |
| 120587 | 120734 | | 40 | 1 | | 58,59,15,47,29,61,30 | 67,3,41 |
| 120587 | 120735 | | 60 | 1 | | 55,16,53 | — |
| 120588 ATK03 | 120736 | | 50 | 4 | | 52,50,51,21,66,38,17,65,41,3,4,5,40,43,25,54,61,49,35,68,45,47,29,18,1 | 41,3,67 |
| 120588 | 120737 | T | 120 | 2 | | 51,52,50,21,66,41,18,1,17 | — |
| 120588 | 120738 | | 45 | 1 | | 7,1,44,39,6,5 | 41,3 |
| 120588 | 120739 | | 50 | 2 | | 16,55,53 | — |
| 120588 | 120740 | | 25 | 4 | | 43,25,54,61,49,35,68,45,47,29 | 41,3,67 |
| 120588 | 120741 | | 40 | 1 | | 58,59,15,47,29,61,30 | 67,3,41 |
| 120588 | 120742 | | 75 | 1 | | 40,4,5 | — |
| 120589 ATK04 | 120743 | T | 60 | 2 | | 10,5,40,39,4 | 67 |
| 120589 | 120744 | T | 50 | 1 | | 4,5,45,35 | 67 |
| 120589 | 120745 | | 50 | 1 | | 40 | — |
| 120589 | 120746 | | 40 | 1 | | 39,5,44 | 67 |
| 120589 | 120747 | | 40 | 3 | | 43,25,54,61,49,35,68,45,47,29,44 | 67 |
| 120589 | 120748 | | 40 | 1 | T | 58,47,29,61 | 67 |
| 120590 ATK05 | 120749 | | 45 | 1 | | 7,1,44,39,6,5 | 41,3,67 |
| 120590 | 120750 | | 50 | 2 | | 16,55,53 | — |
| 120590 | 120751 | | 50 | 6 | | 43,25,54,61,49,35,68,45,47,29 | 41,3,67 |
| 120590 | 120752 | | 30 | 2 | | 45,35,66,18,1,17 | 41,3,67 |
| 120590 | 120753 | | 50 | 2 | | 21,50,66,1,38,18,17,65,52 | — |
| 120590 | 120754 | | 30 | 2 | | 44 | 41,3,67 |
| 120590 | 120755 | | 40 | 2 | | 58,59,15,47,29,61,30 | 67,3,41 |
| 120590 | 120756 | | 65 | 2 | | 40,4,5 | — |
| 120591 Marine | 120757 | | 500 | 1 | T | 36 | — |
| 120591 | 120758 | | 200 | 2 | | 31,34,36 | — |
| 120591 | 120759 | | 75 | 1 | T | 33,32 | — |
| 120591 | 120760 | | 75 | 1 | T | 32,33 | — |
| 120591 | 120761 | | 50 | 1 | T | 27,26 | — |
| 120591 | 120762 | | 80 | 1 | T | 10,5,39 | — |

**常用 TypePriority 索引（TEnumUnitTypeForPool #125806，70 项，0 基）**：1 ADATSveh、3 APC、4 ATGMheli、5 ATG_AAhe、6 Aamiss、7 Aavehicl、10 AntishipHelicopter、15 ArmoReco、16 ArtHowit、21 CavTank、25 Commando、26 CostalSupport、27 CostalSupport_artillerie、29 ElInfRec、30 ElitInf、31 EscortBoat、32 EscortBoat_AA、33 EscortBoat_CWIS、34 EscortBoat_antiship、35 FIST、36 FlagShip、38 Flamethr、39 GUN_AAsh、40 GUN_ship、41 IFV、43 Inf、44 InfAA、45 InfAT、47 InfReco、49 LightInf、50 MBT_leger、51 MBT_lourd、52 MBT_moyen、53 MLRS、54 Milice、55 MortarUni、58 RECOheli、59 Recon、61 SpecOp、65 Support、66 TankDestr、67 TranspHeli、68 infEngi。**TransportTypePriority** 只出现 3 APC / 41 IFV / 67 TranspHeli。

## 附录 B：13 个精确使用 Harass 6 池 tuple 的宏

| id | 类 | EXPR | PP | GT | 槽 | 不同生成器 |
|---:|---|---|---|---:|---:|---:|
| 120345 | Attack | `Attaque_attaque_ATK` | [2,4,6,8] | 1 | 30 | 18 |
| 120354 | Attack | `Attaque_neutre_ATK` | [2,4,6,8] | 1 | 9 | 9 |
| 120510 | Attack | `Attaque_attaque` | [2,4,6,8] | 1 | 16 | 11 |
| 120522 | Attack | `Attaque_conquete` | [2,4,8] | 1 | 2 | 2 |
| 120585 | Attack | `Attaque_attaque_DEF` | [2,4,6,8] | 1 | 4 | 4 |
| 120980 | Attack | `Attaque_neutre` | [2,4,6,8] | 1 | 0 | 0 |
| 120981 | Attack | `Attaque_neutre_DEF` | [2,4,6,8] | 1 | 0 | 0 |
| 120987 | Attack | `Attaque_defense` | [2,4,6] | 1 | 0 | 0 |
| 120988 | Attack | `Attaque_defense_DEF` | [2,4,6,8] | 1 | 0 | 0 |
| 120989 | Attack | `Attaque_defense_ATK` | [2,4,6,8] | 1 | 0 | 0 |
| 120992 | Attack | `Attaque_prev_conquete` | [2,8] | 1 | 0 | 0 |
| 120993 | Attack | `Attaque_conquete_big` | [2,4,8] | 1 | 0 | 0 |
| **120995** | **Harass** | **`Harrass_attaque`** | **[2,6]** | **1** | **0** | **0** |

**额外的池用户**（不是精确 tuple，但引用其中 120586–120590）：Attack 120539 `Attaque_Mixte`（2 槽，生成器 120290/120543）、Defense 120676 `Defense_Mixte`（2 槽，生成器 120548/121305）。两者的 tuple 都是 `[120586,120587,120588,120589,120590,120667]`。15 个池用户合计 65 槽 / 48 个不同生成器。

## 附录 C：与相邻深档的衔接

- **上游**：[`TSequenceGeneratorDescriptor_Wargame`](TSequenceGeneratorDescriptor_Wargame.md) —— 152 生成器 / 1,054 槽 / 163 个宏被引用；Harass 0 槽。要激活先读它的“克隆策略链”写法。
- **上游**：[`TIAGeneralStrategy`](TIAGeneralStrategy.md) / [`TIAGeneralStrategyTransition`](TIAGeneralStrategyTransition.md) —— 41 策略、260 条 transition；Harass 0 可达（无入边，不需要门控）。
- **中游**：[`TMacroActionDescriptor_Attack`](TMacroActionDescriptor_Attack.md) —— 共享 tuple 的 12 个对象与 5 个被引用对照；[`TMacroActionDescriptor_Supply`](TMacroActionDescriptor_Supply.md) —— 唯一同用 PP=[2,6] 的类；[`TMacroActionDescriptor_Reco`](TMacroActionDescriptor_Reco.md) —— 同族但 Gen9/MaintainDescriptor 的对比；[`TMacroActionDescriptor_Deploy`](TMacroActionDescriptor_Deploy.md) —— Deploy 的 EXE 类注册方法（本档复用了其地址审计模式）。
- **下游**：[`TPoolModel`](TPoolModel.md) / [`TPoolElement`](TPoolElement.md) —— 6 个池 40 个元素、TEnumUnitTypeForPool；`TEnumUnitTypeForPool`。
- **单位侧**：[`TIAStratModuleDescriptor`](TIAStratModuleDescriptor.md) —— 单位如何用 `TypeForPoolSelection` 与 `TEnumUnitTypeForPool` 对齐（Harass 的池元素引用的就是同一套 70 项索引）；T-34 闭包无本类。
