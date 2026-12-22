# TSimultaneousAction · 同时动作（并行动作组）深度档案

> 状态：`needs_test`（静态数据/文档研究完成，未进游戏） · 置信度：**确定（结构）** · 作者：`deep-simultaneous` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + 仓库文档 + RTTI / 社区资料。
> **没有启动游戏；下文 tests 全部是待执行规格（not_run）。**

---

## 0. 一句话

**外观动作图里的并行复合描述符**：把 `Actions` 列表里的全部子动作作为一组启动；可选 `LocalVariables` 给这些子动作的 `NamedParams` 提供具名局部变量。10 个实例中 8 个各含 2 个挂点启动器，2 个各含 1 个动作调用；**它不是动作序列**。

- 实例 **10**（与 `schema_reference.json` 一致）；**2** 个声明属性：`Actions`（List，10/10 有值，共 18 条）、`LocalVariables`（List，1/10 有值，2 条）。
- 直接出边 20 条：`Actions` 18 → 16 个 `TActionDescriptorLaunchEffetOnSousMobile` + 2 个 `TActionCall`；`LocalVariables` 2 → `#94191/#94192` 两个 `TPinnableValue`。
- 全库入边 **28 条 / 28 个源对象**：`TSequencingActionHappening.ActionDescriptor` 8（8 个 TSA 各 1）+ `TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch` 20（`#94126/#94127` 各 10）。入度分布：1 × 8 个、10 × 2 个；无孤儿、无其它来源。
- 共享极重：`#94126/#94127` 各可达 **1,833 个 TDepictionTemplate / 2,194 个 TUniteAuSolDescriptor**；`#81221` 776 / 1,025；`#81193` 483 / 852。
- T-34 可达 3/10 个：`#81221`、`#94126`、`#94127`（5 个 `Actions` 键）。

---

## 1. 它做什么：引擎里的位置

`TSimultaneousAction` 属于 **Eugen::Sequencing** 动作子系统（RTTI：`TSimultaneousAction@Sequencing@Eugen`；见 `archive/shelved/reverse_engineering/re_rtti.txt` L3874）。同类 RTTI 还出现 `TBaseActionDescriptorWithSubActions`(L3866)、`TSequentialAction`(L3868)、`TRepeatSequentialAction`(L3870)、`TCompetitionAction`(L3878)、`TRepeatSimultaneousAction`(L3875)、`TSimultaneousActionWithMultiLaunchLimit`(L3876)、`TSimultaneousActionForActionCallTemplate`(L3877) 等。最关键的是 **`TActionInstance_Simultaneous<TSimultaneousAction@Sequencing@Eugen>`**（L3864）与 `<TRepeatSimultaneousAction>`（L3865）：引擎为它生成 "Simultaneous" 动作实例，与 `TActionInstance_Sequential<…>`(L3869) 相对。375 个 NDF 类里只有 `TSimultaneousAction` 这一个同族类可用。

数据上的两种挂法：

```text
TDepictionTemplate.Actions
├─ ['fx_deplacement']  → TSequencingActionHappening #59046
│      → ActionDescriptor  TSimultaneousAction #81221
│            ├─ Actions[0] TActionDescriptorLaunchEffetOnSousMobile #94149
│            │      SousMobile='FX_Fumee_Chenille_G1' → EffetToLaunch TActionCall #102863
│            └─ Actions[1] TActionDescriptorLaunchEffetOnSousMobile #94150
│                   SousMobile='FX_Fumee_Chenille_D1' → EffetToLaunch 同一 #102863
├─ ['Stress_1','fumee_bateau'] → #59006 → #81189 (Fx_Stress_01, LocalVariables=[#94124])
│      → EffetToLaunch TSimultaneousAction #94126
│            └─ Actions[0] TActionCall #102847 (FX_Batiment_Base_Dest_leger_Call；parScale→#94124)
└─ ['Stress_1','fumee_noire']  → #59007 → #81190 → #94127 → #102848
       (FX_Batiment_Base_Dest_Medium_Call；parScale→#94124)
```

- **入口 A（8 个）**：`TSequencingActionHappening.ActionDescriptor` 直接指向本类（8 个 seq 壳，1:1）。这 8 个 TSA 都是 **2 个 `TActionDescriptorLaunchEffetOnSousMobile`** 的孩子（同一条 TActionCall 挂两个模型挂点；`#89561` 例外，用两条不同 TActionCall）。
- **入口 B（2 个）**：`TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch` 指向本类（`#94126/#94127` 各被 10 个描述符引用，共 20 条）。它们各只含 1 个 `TActionCall`，构成 Stress 烟雾 `fumee_bateau / fumee_noire` 的叶子。
- 它**不是**"按顺序执行"的序列；`TSequencingActionHappening` 也只是"只包 1 个 ActionDescriptor 的 happening 壳"，不是多动作序列容器。真正决定"同时/并行"的是本类（RTTI 的 `TSequentialAction` / `TCompetitionAction` 是其它兄弟类，但 NDF 里不存在它们）。
- 它**也不负责时间/时长**：本类只有 Actions / LocalVariables；本族 10 个 TSA、36 个 LaunchEffet 子描述符与 11 个 TActionCall **都没有 MaxDuration**。

---

## 2. 声明属性（全部 2 个）

| 属性 | schema 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `Actions` | List | 10/10，fill=1.0 | 并行子动作的对象引用列表；10 个实例共 18 条（长度 2×8、1×2） |
| `LocalVariables` | List | 1/10，fill=0.1 | 仅 `#89561`：`[#94191 parVehicleWidth, #94192 parVehicleLength]`；给子 TActionCall 的 NamedParams 用 |

schema_reference 的 samples：`Actions=['List[2]','List[1]']`；`LocalVariables=['List[2]']`。NDF 里两条声明 pid=1195（Actions）与 pid=1258（LocalVariables）；`ndf_dictionary.json` 的 meaning 是 auto-full 直译（"动作"/"局部变量"）。

### 2.1 `Actions`

- **含义**：并行子动作列表，每个元素是一个 `TActionDescriptor` 的对象引用（NDF 弱类型，无声明子类型）。实际落点只出现两种：`TActionDescriptorLaunchEffetOnSousMobile` 与 `TActionCall`。引擎把列表内的全部孩子作为一组启动；**不是按顺序链**。
- **典型**：10/10 有值（fill=1.0），共 **18 条**；长度 2 的 8 个（`#81193/#81221/#89561/#91315/#91391/#91537/#91866/#91900`），长度 1 的 2 个（`#94126/#94127`）。子项：16×`TActionDescriptorLaunchEffetOnSousMobile` + 2×`TActionCall`；18 个目标各不相同，18/18 全库入度 = 1。
- **16 个 LaunchEffet 再指向 9 个不同 TActionCall**（`#102849/#102863/#106159/#106160/#100784/#100776/#101277/#106996/#102754`），加上直接子项 `#102847/#102848` = **11 个 TActionCall → 11 个不同 TRAN**：

| TActionCall | Action（TRAN 下标 + 名字） | 所在 TSA / 挂点 |
|---|---|---|
| #102849 | [170] FX_Batiment_Base_Dest_Lourd_Call | #81193：FX_Fumee_Roue_G1 / _D1 |
| #102863 | [172] FX_Prod_Batiment_Base_Smoke_66_Call | #81221：FX_Fumee_Chenille_G1 / _D1 |
| #106159 | [180] FX_Binder_Degats_Bateaux | #89561：Fx_Eau |
| #106160 | [181] FX_Binder_Degats | #89561：Chassis |
| #100784 | [131] SFX_Tir_CanonAP_4_Instant_02 | #91315：FX_Reacteur_1 / _2 |
| #100776 | [130] SFX_Tir_CanonAP_4_Instant_01 | #91391：FX_Reacteur_1 / _2 |
| #101277 | [141] FX_Tir_Rocket_Snakeye | #91537：FX_Reacteur_1 / _2 |
| #106996 | [183] FX_Binder_Fire | #91866：FX_Reacteur_1 / _2 |
| #102754 | [149] FX_Tir_Rocket_FAB1000 | #91900：FX_Reacteur_1 / _2 |
| #102847 | [168] FX_Batiment_Base_Dest_leger_Call | #94126（单子项；NamedParams parScale→#94124） |
| #102848 | [169] FX_Batiment_Base_Dest_Medium_Call | #94127（单子项；NamedParams parScale→#94124） |

- **改法**：整条 TSA → 子 descriptor → TActionCall → 值来源自底向上克隆后回接；不要就地改。要加支路可 append 一个子 descriptor 克隆（见 TSIM-T2）。空列表/缺字段原版 0 样本。
- **坑**：7/8 个双支 TSA 的两个孩子共用同一个 TActionCall（`#81193→#102849`、`#81221→#102863`、`#91315→#100784`、`#91391→#100776`、`#91537→#101277`、`#91866→#106996`、`#91900→#102754`）；改一个等于改两支。只有 `#89561` 用 `#106159/#106160` 两个不同调用。每个 TSA 内部都是同质子项，没有同一列表混用两种类的样本。

### 2.2 `LocalVariables`

- **含义**：本 TSA 声明的具名局部变量（`TPinnableValue` 引用列表），供 `Actions` 子树里的 `TActionCall.NamedParams` 取值。名字/类型/初值在 `TPinnableValue` 上（`_ShortDatabaseName` / `ExpectedType` / `InitialValue`）；它本身只是作用域声明。
- **典型**：只有 **1/10** 有值：`#89561` → 长度 2：
  - `#94191`：`_ShortDatabaseName='parVehicleWidth'`，`ExpectedType='float'`，`InitialValue → #160`（无 Value 属性的 TConstantInteger，旧档按 0/0.0 解释，未实测）。
  - `#94192`：`parVehicleLength`，`float`，`InitialValue → #160`。
  - 它们被 `#106159/#106160` 的 NamedParams（`parVehicleWidth` / `parVehicleLength`）引用。
  - 两个 PV 的 **全库各 7 条入边**：`#89561.LocalVariables`、`#81248/#81249.LocalVariables`、TActionCall `#94193/#94194/#106159/#106160.NamedParams`（即它们还用于另一条链，共用）。
- **反向变量流（重要）**：`#94126/#94127` 自己**没有** `LocalVariables`，但它们的子 `TActionCall #102847/#102848` 的 NamedParams `parScale → #94124`；`#94124` 声明在父 `TActionDescriptorLaunchEffetOnSousMobile.LocalVariables`（20 个 stress descriptor 各引用一次 `#94124`）。`#94124` = `{parScale, float, InitialValue → #102 TConstantInteger Value=1}`，全库 **26 条入边**（20 个 descriptor + `#81187.LocalVariables` + `#81186.LocalVariables` + `#81186.NamedParams.parScaleFactor` + `#94125.NamedParams.parScaleFactor` + `#102847/#102848.NamedParams.parScale`）。
- **改法**：clone `TPinnableValue`（如 `#94191`）→ 改 `_ShortDatabaseName` / `ExpectedType` / `InitialValue`（初值常量也要 clone）→ 同时把它放进 `LocalVariables`（或决定作用域的层）并让目标 `NamedParams` 键指向克隆；三步缺一不可。
- **坑**：`#94124` 被 26 处引用，不 clone 会一改波及 20 个 stress 描述符；`#94191/#94192` 各 7 条入边。`ExpectedType=float` 却指向 `TConstantInteger` 空对象是原版模式，不要擅自“修类型”（详见 TPinnableValue 档案）。

---

## 3. 10 个实例全表

### 3.1 8 个"双挂点"实例（Actions = 2 × TActionDescriptorLaunchEffetOnSousMobile）

| TSA | 子 descriptor：SousMobile → TActionCall → Action | 变量 | 入父 (seq) | 模板/单位可达 |
|---|---|---|---|---:|
| `#81193` | `#94128 FX_Fumee_Roue_G1` / `#94129 FX_Fumee_Roue_D1` → `#102849` FX_Batiment_Base_Dest_Lourd_Call [170] | — | #59010 | 483 / 852 |
| `#81221` | `#94149 FX_Fumee_Chenille_G1` / `#94150 FX_Fumee_Chenille_D1` → `#102863` FX_Prod_Batiment_Base_Smoke_66_Call [172] | — | #59046 | 776 / 1,025 |
| `#89561` | `#99984 Fx_Eau → #106159` FX_Binder_Degats_Bateaux [180]；`#99985 Chassis → #106160` FX_Binder_Degats [181] | `#94191 parVehicleWidth`、`#94192 parVehicleLength` | #73875 | 32 / 1,084 |
| `#91315` | `#100751/#100752 FX_Reacteur_1/2` → `#100784` SFX_Tir_CanonAP_4_Instant_02 [131] | — | #77141 | 65 / 67 |
| `#91391` | `#100813/#100814 FX_Reacteur_1/2` → `#100776` SFX_Tir_CanonAP_4_Instant_01 [130] | — | #77251 | 26 / 29 |
| `#91537` | `#100933/#100934 FX_Reacteur_1/2` → `#101277` FX_Tir_Rocket_Snakeye [141] | — | #77456 | 19 / 20 |
| `#91866` | `#101175/#101176 FX_Reacteur_1/2` → `#106996` FX_Binder_Fire [183] | — | #77937 | 1 / 1 |
| `#91900` | `#101204/#101205 FX_Reacteur_1/2` → `#102754` FX_Tir_Rocket_FAB1000 [149] | — | #77977 | 20 / 20 |

- 这 16 个内层 descriptor 的属性签名全部只有 `{SousMobile, EffetToLaunch}`，**没有** `LocalVariables`、**没有** `MaxDuration`。
- 只有 `#89561` 的两支用不同 TActionCall；其余 7 个双支共用同一条 TActionCall（见坑）。

### 3.2 2 个"单动作"实例（Actions = 1 × TActionCall）

| TSA | Actions[0] | NamedParams | LocalVariables | 直接入边 | 模板/单位可达 |
|---|---|---|---|---|---:|
| `#94126` | `#102847` → TRAN[168] FX_Batiment_Base_Dest_leger_Call | `parScale → #94124` | —（`#94124` 在父 descriptor） | 10 个 LaunchEffet：`#81189/#81191/#89555/#89557/#89559/#89582/#89584/#89586/#89588/#89590` | 1,833 / 2,194 |
| `#94127` | `#102848` → TRAN[169] FX_Batiment_Base_Dest_Medium_Call | `parScale → #94124` | —（同上） | 10 个 LaunchEffet：`#81190/#81192/#89556/#89558/#89560/#89583/#89585/#89587/#89589/#89591` | 1,833 / 2,194 |

- 这 20 个父 `TActionDescriptorLaunchEffetOnSousMobile` 的签名都是 `{LocalVariables=[#94124], EffetToLaunch, SousMobile}`，无 `MaxDuration`；`SousMobile` 从 `Fx_Stress_01` 到 `Fx_Stress_10` 每两个一对（`#81189/#81190` = 01、`#81191/#81192` = 02 … `#89590/#89591` = 10）。
- 它们的 20 个直接父是 20 个不同 `TSequencingActionHappening`（`#59006–#59009`、`#73869–#73874`、`#73922–#73931`），每个 seq 恰被 1 个 `TDepictionTemplate.Actions` 键引用。
- `#94126` 与 `#94127` 的反向可达**模板集、单位集完全相同**（各 1,833 / 2,194）；它们是同一批 1,833 个模板的 fumee_bateau / fumee_noire 两个键。

### 3.3 入口键（TDepictionTemplate.Actions → seq）

| TSA | seq | TDepictionTemplate.Actions 键 | 模板数 |
|---|---|---|---:|
| #81193 | #59010 | `[fx_deplacement]` | 483 |
| #81221 | #59046 | `[fx_deplacement]` | 776 |
| #89561 | #73875 | `[fx_deplacement_Amphibious]` | 32 |
| #91315 | #77141 | `[reactor]` | 65 |
| #91391 | #77251 | `[reactor]` | 26 |
| #91537 | #77456 | `[reactor]` | 19 |
| #91866 | #77937 | `[reactor]` | 1 |
| #91900 | #77977 | `[reactor]` | 20 |
| #94126 | #59006–#59009、#73869–#73874、#73922–#73931（10 个，bateau 组） | `[Stress_1..10, fumee_bateau]` | 1,833（并集） |
| #94127 | 同上 10 个 seq 的 noire 组 | `[Stress_1..10, fumee_noire]` | 1,833（并集） |

Stress 键的每键模板数：`Stress_1/2` 四键各 1,833；`Stress_3/4/5` 六键各 23；`Stress_6..10` 十键各 14。全部 10 个 TSA 的模板并集 = 1,833。

---

## 4. 引用关系与共享

**出边（20 条 → 20 个不同目标）**

- `Actions` → `TActionDescriptorLaunchEffetOnSousMobile` 16（不同 16；每个入度 1）
- `Actions` → `TActionCall` 2（`#102847/#102848`；每个入度 1）
- `LocalVariables` → `TPinnableValue` 2（`#94191/#94192`）
- 间接闭包合计 **42 个对象**：10 TSA + 16 LaunchEffet + 11 TActionCall + 3 TPinnableValue（`#94124/#94191/#94192`）+ 2 TConstantInteger（`#102` Value=1、`#160` 空）。
- 单棵闭包大小：`#81193/#81221/#91315/#91391/#91537/#91866/#91900` = 4；`#89561` = 8；`#94126/#94127` = 4。

**入边（28 条 → 28 个不同源对象）**

- `TSequencingActionHappening.ActionDescriptor` 8 条（1:1）：`#59010→#81193`、`#59046→#81221`、`#73875→#89561`、`#77141→#91315`、`#77251→#91391`、`#77456→#91537`、`#77937→#91866`、`#77977→#91900`。
- `TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch` 20 条：10 进 `#94126`、10 进 `#94127`（父描述符见 §3.2）。
- 入度分布：8 个实例 = 1；`#94126/#94127` = 10。无其他类/字段入边，无孤儿。

**共享（反向 BFS，不截断）**

| TSA | 可达 TDepictionTemplate | 可达 TUniteAuSolDescriptor |
|---|---:|---:|
| #81193 | 483 | 852 |
| #81221 | 776 | 1,025 |
| #89561 | 32 | 1,084 |
| #91315 | 65 | 67 |
| #91391 | 26 | 29 |
| #91537 | 19 | 20 |
| #91866 | 1 | 1 |
| #91900 | 20 | 20 |
| #94126 | 1,833 | 2,194 |
| #94127 | 1,833 | 2,194 |

全库：`TDepictionTemplate` 5,175 个、`TUniteAuSolDescriptor` 2,204 个、`TApparenceModelModuleDescriptor` 2,263 个、`TTimelyReceiverFactoryCarrier` 2,968 个。`#94126` 与 `#94127` 的可达模板集/单位集完全相等；T-34 模板 `#53658` 在 `#81221/#94126/#94127` 的可达集中（不在其它 7 个）。

---

## 5. 怎么用 / 怎么改

**定位（T-34 示例）**：`Unit_T34_85M #19914 → Modules['ApparenceModel'] #28611 → Depiction #41578 → TDepictionTemplate #53658`。进入本类的 5 个键：

| Actions 键 | T-34 链 |
|---|---|
| `['fx_deplacement']` | `#59046 → #81221 → [#94149 FX_Fumee_Chenille_G1, #94150 FX_Fumee_Chenille_D1] → #102863 (TRAN 172)` |
| `['Stress_1','fumee_bateau']` | `#59006 → #81189 → #94126 → #102847 (TRAN 168)` |
| `['Stress_1','fumee_noire']` | `#59007 → #81190 → #94127 → #102848 (TRAN 169)` |
| `['Stress_2','fumee_bateau']` | `#59008 → #81191 → #94126` |
| `['Stress_2','fumee_noire']` | `#59009 → #81192 → #94127` |

`data/editor/project.json` 已导入这 3 个 TSA 模块：`tsimultaneousaction_81221`、`tsimultaneousaction_94126`、`tsimultaneousaction_94127`（206 模块中的 3 个）；其余 7 个不在当前工程，需要从 NDF 全库找。

**改法步骤**

1. **先克隆入口**：克隆 `TDepictionTemplate`（或整个单位 / carrier+template），不要改共享模板；不改原 NDF。
2. **沿链逐层 clone**：TSA → `Actions` 中每个子 descriptor → `EffetToLaunch` 的 TActionCall → `NamedParams` 里的 `TPinnableValue` / 常量 → 若改初值也 clone `InitialValue` 常量；每层回接克隆引用。clone 工具若只浅拷贝 props（`clone-module`）仍会指向原共享子对象，必须手工逐层。
3. **改挂点**：改子 `TActionDescriptorLaunchEffetOnSousMobile.SousMobile`（如 T-34 可用 `Fx_Fumee_Chenille_G1` / `Fx_Fumee_Chenille_D1`、`Fx_tourelle1_tir_01`、`Fx_Stress_01/02` 等）。挂点必须真在目标模型 skeleton 上（T-34 模型有 `fx_fumee_chenille_g1/d1`、`fx_tourelle1_tir_01`、`fx_stress_01/02` 等）。
4. **改效果**：改 TActionCall.Action（选已知存在的 TRAN）并同步检查 `NamedParams` 签名。
5. **加并行支路**：在克隆 TSA 的 `Actions` 末尾 append 一个子 descriptor 克隆（例：clone `#94149` 改 SousMobile → 追加；见 TSIM-T2）。
6. **加/改变量**：clone `TPinnableValue` → 改名字/类型/初值（初值常量也 clone）→ 同时更新 `LocalVariables` 与 `NamedParams` 引用。搬动整条 TSA 时要把变量声明随链一并带上并实测；别把仅用于 `#94126` 的 `parScale` 留在原父 descriptor 不搬。

**两栖样例**：`Actions['fx_deplacement_Amphibious']`（32 个模板）→ `#73875 → #89561 → #99984(Fx_Eau→#106159 FX_Binder_Degats_Bateaux)` / `#99985(Chassis→#106160 FX_Binder_Degats)`。这是唯一在 TSA 级放 `LocalVariables` 的样本：`[#94191 parVehicleWidth, #94192 parVehicleLength]`。

---

## 6. 共享与坑（必读）

1. **它不是序列**：`TSimultaneousAction` 是并行动作组；`TSequencingActionHappening` 也只是壳，不是序列容器。别用它表达先后。
2. **10 个全部是共享对象**：`#94126/#94127` 各 1,833 模板 / 2,194 单位；`#81221` 776/1,025；`#81193` 483/852；`#94124` 26 条入边。改任何原对象都会影响大批单位。
3. **双支共用 TActionCall**：7/8 个双支 TSA 的两个子 descriptor 指向同一个 TActionCall；要分别改就各 clone 一条（`#89561` 是唯一双 call 样本）。
4. **变量作用域双向**：`#89561`（TSA 的 LocalVariables 给子 TActionCall 用）与 `#94126/#94127`（父 LaunchEffet 的 LocalVariables 给 TSA 子 TActionCall 用）两种方向都存在。作用域解析规则未测（TSIM-T4）；搬动或删层可能让 `parScale` / `parVehicleWidth/Length` 失联。
5. **1 元素 TSA 合法且常见**：`#94126/#94127` 各 1,833 模板；不要假设 Actions 必须 ≥2，也不要未经测试把单元素 TSA 改成直接 TActionCall。反过来，57 个 `TSequencingActionHappening` 也直指 TActionCall，说明两种形式都有先例。
6. **不要往 TSA 上塞字段**：只有 `Actions` 与 `LocalVariables` 两个声明属性；没有 `MaxDuration`、没有时间/开关、没有 `_ShortDatabaseName`、没有 `ClassNameForDebug`。本族所有 10 TSA + 36 个 LaunchEffet 子描述符 + 11 个 TActionCall 都没填 MaxDuration。
7. **不要就地改 `#94124`**（26 入边，20 个 stress descriptor 共享）；`#94191/#94192` 各 7 入边（还做 `#81248/#81249` 的子调用变量）。初值类型 `float→TConstantInteger` 是原版模式，别“修正”为 TConstantFloat。
8. **空/悬挂/错类无样本**：原版 10/10 合法、无空列表、无悬挂；失败形态未知（TSIM-T5 只建议在草稿模板做）。
9. **名称/调试**：10 个 TSA 都无 ClassNameForDebug，全部 `top=False`；靠 id 或路径引用，不要靠名字。
10. **别混淆脚本 DSL**：`docs/SCRIPT_DSL.md` 的 `DescriptorSimultaneous`（112 实例，动态战役 effect-map，字段 `NbExecutions` / `SubActions`）是另一套对象，不是 NDF 的 `TSimultaneousAction`。
11. **只统计 everything.ndfbin**：地图 `ndfscripting.ndfbin` 与 `.wsd` 源里也有本类（`Type_85_IIA_CHI.unit.wsd` L660–717 等，TSA 有 1 个 TActionCall 或 2 个 LaunchEffet 子项），不在 10 个计数内；不要把 10 当全游戏所有文件的总数。
12. **RTTI 里存在 ≠ NDF 类可用**：`TSequentialAction`、`TCompetitionAction`、`TRepeatSimultaneousAction` 等只在 RTTI 中；375 个 NDF 类只有 `TSimultaneousAction`。

---

## 7. 证据摘要

- **schema_reference**：objects=10；`Actions` List 10/10 fill=1.0（samples `List[2]`、`List[1]`）；`LocalVariables` List 1/10 fill=0.1（sample `List[2]`）；meaning=auto-full（动作/局部变量）。`ndf_dictionary.json` 同：o=10、100%/10%。
- **只读重算**：`core/ndf.py` + `core/ndf_explore.Model` 加载 `data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串）：class_id=201，两属性 pid=1195/1258；10 个 id = `81193, 81221, 89561, 91315, 91391, 91537, 91866, 91900, 94126, 94127`；全 top=False、全无 debug；属性个数 1×9 + 2×1。
- **分布**：Actions 10/10（18 条：2×8 + 1×2）；子项 16 LaunchEffet + 2 TActionCall，18 个目标各自入度=1；LocalVariables 仅 `#89561` 的 2 条。直接出边 20 条 → 20 个不同目标。闭包 42 个对象（10 + 16 + 11 + 3 PV + 2 常量）。
- **入边**：全库递归扫描 385,763 条 ObjectReference 边，只有 28 条指向本类：TSequencingActionHappening.ActionDescriptor 8（`#59010/#59046/#73875/#77141/#77251/#77456/#77937/#77977`）+ TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch 20（`#94126`/`#94127` 各 10）；源对象 28 个全不同。入度：1×8 + 10×2。
- **入口键**：`[fx_deplacement]` 483（#59010）/ 776（#59046）；`[fx_deplacement_Amphibious]` 32（#73875）；`[reactor]` 65/26/19/1/20（#77141/#77251/#77456/#77937/#77977）；Stress 20 seq 的键 `[Stress_1..10, fumee_bateau|noire]`：1833/23/14 每键，合计 1,833 个不同模板。
- **可达性**：模板数 = 483 / 776 / 32 / 65 / 26 / 19 / 1 / 20 / 1833 / 1833（按 §3 顺序）；单位数 = 852 / 1025 / 1084 / 67 / 29 / 20 / 1 / 20 / 2194 / 2194。并集模板 1,833；#94126 与 #94127 的模板集/单位集相等；T-34 的 #53658 只命中 #81221/#94126/#94127。
- **16 子 descriptor 的 SousMobile 对**：`94128/94129` FX_Fumee_Roue_G1/D1→`#102849`；`94149/94150` FX_Fumee_Chenille_G1/D1→`#102863`；`99984 Fx_Eau`→`#106159`、`99985 Chassis`→`#106160`；`100751/100752`、`100813/100814`、`100933/100934`、`101175/101176`、`101204/101205` 都是 FX_Reacteur_1/2 → `#100784/#100776/#101277/#106996/#102754`。16 个都无 LocalVariables、无 MaxDuration。
- **20 个 stress LaunchEffet**：`{LocalVariables=[#94124], EffetToLaunch, SousMobile}`，无 MaxDuration；`SousMobile` = Fx_Stress_01..10，成对依次为 01…10；`#94126` 和 `#94127` 各 10 个，父 seq 20 个（`#59006–#59009`, `#73869–#73874`, `#73922–#73931`），每个父描述符全库入度=1。
- **PV 细节**：`#94124` 26 条入边（20 descriptor.LocalVariables + `#81187.LocalVariables` + `#81186.LocalVariables` + `#81186.NamedParams.parScaleFactor` + `#94125.NamedParams.parScaleFactor` + `#102847/#102848.NamedParams.parScale`）；`#94191/#94192` 各 7 条入边（`#89561.LocalVariables` + `#81248/#81249.LocalVariables` + `#94193/#94194/#106159/#106160.NamedParams`）。TPinnableValue 全库 5,624 入边中本类占 2 条。
- **RTTI**（`archive/shelved/reverse_engineering/re_rtti.txt`）：L3861–3863 `TPropertyTraits<TActionDescriptor*>`；L3864 `TActionInstance_Simultaneous<TSimultaneousAction@Sequencing@Eugen>`；L3865 `<TRepeatSimultaneousAction>`；L3866 `TBaseActionDescriptorWithSubActions`；L3868 `TSequentialAction`；L3869 `TActionInstance_Sequential<TSequentialAction>`；L3870 `TRepeatSequentialAction`；L3872 `TSequentialActionWithDebuggingAbilities`；L3874 `TSimultaneousAction@Sequencing@Eugen`；L3875 `TRepeatSimultaneousAction`；L3876 `TSimultaneousActionWithMultiLaunchLimit`；L3877 `TSimultaneousActionForActionCallTemplate`；L3878 `TCompetitionAction`；L4940 出现 `TSpecializedTimeServerTask<TActionInstance_Simultaneous<TRepeatSimultaneousAction>>`。375 个 NDF 类里只有 `TSimultaneousAction`。
- **文本 NDF**：`archive/research/rd_mod-src/development/mod/model_sources/ztz85iia_model_probe/source/units/Type_85_IIA_CHI.unit.wsd` L660–717：`[Stress_1,'fumee_bateau'] → TSequencingActionHappening → TActionDescriptorLaunchEffetOnSousMobile(LocalVariables=[&object_114], EffetToLaunch=TSimultaneousAction(Actions=[TActionCall(FX_Binder_Degats_Bateaux, NamedParams parScale)]), SousMobile='Fx_Stress_01')`；L702–717 `[fx_deplacement] → TSequencingActionHappening.ActionDescriptor=TSimultaneousAction(Actions=[LaunchEffet … FX_Binder_Deplacement_Chenilles, FX_Fumee_Chenille_G1/D1])`。其它模型源（ztz85iia_axis_probe、ztz99a_chi 下 Type_85_IIA/III、XJU9 等）有同形结构。
- **编辑器**：`data/editor/project.json` 有 3 个 TSA 模块（`tsimultaneousaction_81221/94126/94127`），可直接 /unit 查看。
- **社区/文档**：`effects.md` 只讲 parPower/parShotCount/parWaitBetweenShot 等特效参数，无本类；`weapon-editor.md` L8/30/57–59 讲 Happening Composite / Firing effect / Group 的 UI 概念（无类名）；`archive/research/rd_mod-src/development/docs/*` grep 无本类；web_search 3 个关键词无有效命中。

---

## 8. 实验规格（全部 `not_run`，由 lead 统一通道执行；子 Agent 未启动游戏）

| id | 做什么 | 预期 / 要看什么 |
|---|---|---|
| **TSIM-T1** | 克隆 T-34 `[fx_deplacement]` 链（`#59046→#81221→#94149/#94150→#102863`）；观察移动时 `FX_Fumee_Chenille_G1/D1` 两股烟是否同帧开始；交换 `Actions[0]/[1]` 再试；可把一支换成明显长寿命/不同效果做并存对照。 | 预期两支同帧、交换顺序不变（并行无序）；若见可见先后/顺序改变外观，说明并非严格并行或列表序有语义。 |
| **TSIM-T2** | 克隆 T-34 `[fx_deplacement]` 链；clone `#94149`，仅改 `SousMobile`→`Fx_tourelle1_tir_01`（T-34 模型已有），append 到克隆 `#81221.Actions` 末尾（长度 2→3）。 | 预期移动时在左右履带烟之外、炮塔挂点多第 3 股同 TRAN 172 的烟；若第 3 条不触发，说明长度/位置有限制。 |
| **TSIM-T3** | 克隆 `[Stress_1,fumee_bateau]` 链（`#59006→#81189→#94126→#102847`）；把克隆 `#81189.EffetToLaunch` 直接指到克隆 `TActionCall #102847`（绕过 `#94126`），与旁路链对照；`#94127` 同理。 | 预期两链外观相同（单元素 TSA 只是多态包装）；若无效/报错，说明 `EffetToLaunch` 对类型有行为差异（注意原版 457 条直指 TActionCall）。 |
| **TSIM-T4** | 克隆 `[Stress_1,fumee_bateau]` 链；clone `#94124` 为 `#newPS`，改 `InitialValue` 1→2.0（clone 常量）；把克隆 `#94126.LocalVariables=[#newPS]`、`#102847.NamedParams.parScale→#newPS`，并从克隆 `#81189.LocalVariables` 删 `#94124`（变量只能由 TSA 层提供）；触发。 | 烟效尺度随 parScale=2.0 变化且仍出现 → 证明子 TActionCall 能解析 TSA 层 LocalVariables；若不变/失败，可能只从父 LaunchEffet 取 `#94124`。 |
| **TSIM-T5** | 克隆 `[fx_deplacement]` 链做三组：A `Actions=[]`；B 交换 `Actions[0]/[1]`；C 只留 `Actions[0]`。草稿模板、先备份。 | A 预期无烟或加载/运行报错（原版无空列表样本，拒绝/崩溃/静默 no-op 未知）；B 预期不变；C 预期只剩 G1 一侧烟。 |
| **TSIM-T6** | 从 32 个用 `[fx_deplacement_Amphibious]` 的模板取一个（如 `#55278→#73875→#89561→#99984/#99985→#106159/#106160`）克隆；clone `#94191/#94192`，把初值从空 `#160` 改成可读 TConstantFloat（如 2.0→5.0 的克隆），同步改 `#89561.LocalVariables` 与 `#106159/#106160.NamedParams` 引用；触发两栖移动对照。 | 预期 `#106159`（Fx_Eau→FX_Binder_Degats_Bateaux）与 `#106160`（Chassis→FX_Binder_Degats）的宽度/长度尺度随参数变化；若完全不变，可能变量是占位/被覆盖或该参数不决定可见尺度。 |

---

## 9. 未解问题

1. **精确运行时序**：Actions 的子动作是否同一帧全部 begin？完成是否等所有子动作结束？并行实例怎样计时/结束？本类无时间字段，只能靠引擎实现。
2. **Actions 顺序语义**：列表求值顺序/先后是否影响结果（副作用、覆盖、实例复用）未知；单元素与双元素对照未测。
3. **LocalVariables 作用域**：是沿父链词法传递、扁平全局查名，还是最近声明遮蔽？同时存在（a）TSA 声明、子调用用（`#89561`）与（b）父 LaunchEffet 声明、TSA 子调用用（`#94126/#94127`→`#94124`）两条路径；同名多层谁生效未测。
4. **为何单元素 TSA 要包一层**：`#94126/#94127` 只有一个 TActionCall，却不直接挂；是历史导出、接口约束、为扩多支路预留，还是别的原因？无代码证据；它们各被 1,833 模板用，显然不是死数据。
5. **同 TSA 能否混两种子类型**：本库每个 TSA 内部同质；引擎允许的类型集合/接口约束未知（NDF 弱引用）。
6. **空/缺/悬挂/错类**：原版 10/10 合法、无负样本；失败形态（加载拒绝/崩溃/静默）未知。
7. **共用同一 TActionCall 的 7 组双支**：同一帧用不同 SousMobile 调同一调用两次，是否产生实例/状态竞争或复用？未测；`#89561` 是唯一双 call 样本。
8. **MaxDuration 缺省生命周期**：本族全无 MaxDuration；默认持续/销毁、与父 happening 的完成关系未知。
9. **`#94191/#94192` 的 TSA 层声明是否运行时必需**：这两个 PV 还出现在 `#81248/#81249.LocalVariables` 与 `#94193/#94194.NamedParams`；TSA 那一次声明是必需还是冗余？未测（TSIM-T4 是间接检验）。
10. **两种变量放置习惯**（`#89561` 放 TSA 层 vs `#94126/#94127` 依赖父 descriptor）是作者随意还是引擎版本/工具导出差异？未知。
11. **top / debug 语义**：全部 10 个 top=False 均可达；TOPO 的 top 标记用途仍未解（与其它档案同类）。
12. **只统计 `everything.ndfbin`**：地图 `ndfscripting.ndfbin` 及 `.wsd` 源（Type_85_IIA_CHI 等）也有本类；这些实例是否同语义、全游戏总数多少，未重算。
13. **`ExpectedType=float` 用空 `TConstantInteger #160` 初值**：隐式转换/实际数值（旧档按 0/0.0）与改为非零常量后的可见效果未测。
14. **同族类**：`TRepeatSimultaneousAction`、`TSimultaneousActionWithMultiLaunchLimit`、`TCompetitionAction`、`TSequentialAction` 只在 RTTI；它们是否在别的 NDF/场景文件有实例、与 `TSimultaneousAction` 的调度区别未知。

---

## 10. 来源

- `data/reports/schema_reference.json` · TSimultaneousAction；`data/reports/ndf_dictionary.json`、`docs/ndf_dict.html`
- `docs/modules/DEEP_PLAN.md` §2、§3；`docs/UNIT_SCHEMA.md` L404；`docs/modules/03-visual.md` §TSequencingActionHappening / §TActionDescriptorLaunchEffetOnSousMobile / §TActionCall / §TPinnableValue
- 同批深档：`data/modules/deep/TActionCall.json`、`TSequencingActionHappening.json`、`TActionDescriptorLaunchEffetOnSousMobile.json`、`TPinnableValue.json`（及对应 `docs/modules/deep/*.md`）
- `docs/SCRIPTING.md` §1.6 / §2.1；`docs/SCRIPT_DSL.md` L144（区分 `DescriptorSimultaneous`）
- `archive/shelved/reverse_engineering/re_rtti.txt` L3861–3878、L4940
- `archive/research/rd_mod-src/development/mod/model_sources/ztz85iia_model_probe/source/units/Type_85_IIA_CHI.unit.wsd` L660–717 等 WSD 模型源
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`；`.../tutorials/weapons/weapon-editor.md` L8/30/57–59
- `archive/research/rd_mod-src/development/docs/*`（grep 无本类）；`archive/shelved/projects/editor/zh_labels.json`（“同时动作”）；`archive/shelved/bigmek_data/schema/component_audit.json`
- `data/ndf/everything.ndfbin`（只读）；`data/editor/project.json`（3 个 TSA 模块）
- web_search `"TSimultaneousAction" Wargame Red Dragon`、`"TSimultaneousAction" Eugen NDF`、`"TSequentialAction" "TSimultaneousAction" Eugen`：无有效命中（无社区字段级资料）。
