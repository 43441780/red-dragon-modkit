# TCosmeticLaunchActionDesc — 外观发射动作（chaleur 排气热浪算子）

> **状态**：`needs_test`（静态数据 + 只读 EXE 分析，2026-12-22；7 条 tests 全 `not_run`） · **置信度**：推测（数据 / 拓扑 / 字段映射确定；触发条件与部分语义推断，见 §9）
> **3 实例**：`#74535 #74561 #75998` · **作者**：`deep-launchaction`
> 机读版：[TCosmeticLaunchActionDesc.json](../../../data/modules/deep/TCosmeticLaunchActionDesc.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性）只读全量重算 + `data/reports/schema_reference.json`；EXE 只读静态（pefile + capstone；`WarGame3.exe` 30,103,040 B，SHA256 `FE70E785…ECDE`）。**未启动游戏、未改 NDF。**

## 0. 一句话

**`TCosmeticLaunchActionDesc` 是 `TDepictionTemplate.Operators` 里的 chaleur（尾气 / 排焰热浪）外观发射算子：`OperatorId` 给算子命名，`ActionId` 是待发射动作名列表（3/3 等于 `[OperatorId]`）。** 同名 Actions 键在模板里指向 `TSequencingActionHappening #73966/#73967` → `TActionDescriptorLaunchEffetOnSousMobile #89609/#89610`（挂点 `FX_Chaleur_01/02`）→ 共享 `TActionCall #100022`。3 个对象被 **97 个直升机模板（97 架）** 共享；`chaleur3` 只在 Mi-24W `#56300` 且没有 Actions 键，是悬空实例。

| 口径 | 数值 |
|---|---:|
| 对象 | 3（`#74535 #74561 #75998`） |
| 声明属性 / 填充 | 2 / 3/3（`OperatorId`、`ActionId`） |
| ObjectReference 出边 | 0 |
| 入边 | 163，全部 `TDepictionTemplate.Operators`；97 个不同模板 |
| 模板 / 单位 | 97 / 97（全是 `TUniteAuSolDescriptor`，UnitMovingType=6） |
| 覆盖率 | 97/262 直升机 = 37.0%；163/14,168 Operators 项 = 1.15%；3/196 operator 对象 = 1.53% |
| 使用模板中命中 Actions 键 | chaleur1 73/97、chaleur2 46/65、chaleur3 0/1 |
| DisabledOperators 同名次数 | chaleur1/2/3 各 9,139 个描述符（通用名单，不等于有算子） |

## 1. 它做什么 / 引擎何时用它

1. **位置**：不是单位和 `Modules` 的模块，而是 `TDepictionTemplate.Operators`（`List<ObjectReference>`）中的一个列表项。入口链：`TUniteAuSolDescriptor.Modules['ApparenceModel'] → TApparenceModelModuleDescriptor.Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Operators[i] → 本类`。它没有 ObjectReference 出边。
2. **只有两个字段**：`OperatorId`（TableString，**继承**自 `TAbstractCosmeticMvtOperatorDesc`，EXE desc 偏移 +0x0C）与 `ActionId`（`List<TableString>`，本类自声明，EXE desc +0x10）。没有 `Property`、没有 `ControllerName`、没有对象引用。3 个对象都 `top=True`、无 `ClassNameForDebug`。
3. **ActionId 是动作名列表**：3/3 长度 1 且与 `OperatorId` 相同（`[chaleur1]` 等）。引擎拿它去 `TDepictionTemplate.Actions` 找**单元素字符串键** `[chaleurN]`——是字符串匹配，不是 ObjectReference。命中时的值为 `TSequencingActionHappening`：`#73966`（chaleur1）/ `#73967`（chaleur2）→ `TActionDescriptorLaunchEffetOnSousMobile #89609/#89610`（`SousMobile` = `FX_Chaleur_01` / `FX_Chaleur_02`）→ 共享 `TActionCall #100022`（只有 `Action=TRAN[121] SFX_Tir_CanonAP_3_Instant_01_LR`，无 `NamedParams` / `LocalVariables`）。
4. **覆盖**：97 个模板全部是 `TWreckageAndLodSelector` 的 6 LOD 模板（582 个 descriptor），1:1 属于 97 个 `TUniteAuSolDescriptor`；它们 `UnitMovingType=6`、都带 `HeliApparence`，`MouvementHandler = TMouvementHandlerHelicopterDescriptor` → 262 架带 `HeliApparence` 的直升机中的 97 架（**97/262 = 37.0%**）。没有任何 T-34 / 地面车辆 / 固定翼模板使用它。
5. **运行时（EXE 只读静态）**：RTTI 有运行时类 `TCosmeticLaunchAction`，继承 `TAbstractCosmeticMvtOperator`。描述符→运行时工厂 `0xE0F8A0` 把 `desc+0xC` 的 `OperatorId` 拷到 `runtime+4`，把 `&desc+0x10` 的 `ActionId` 容器挂到 `runtime+0xC`，状态字 `runtime+8` 清零。相对基类 vtable，`TCosmeticLaunchAction` 只覆写析构与最后方法 **`0xE0EF00`**：它取一个 float 与 0 比较；状态翻转时用 `[esi+0xC]`（ActionId 容器）调 `0x14944F0` / `0x149A170`，之后置 `[esi+9]=1` 永久早退（一次性）。这把“ActionId = 条件翻转时要发射的动作名列表”落到了字段级。**触发条件来自的 float 是哪个外观属性、谁写入，尚未钉死。**
6. **chaleur 的语义**：`chaleur` 法语“热”。`SousMobile` 的 `FX_Chaleur_01/02` 也在 EXE 自带的 FX 锚点名表里出现（与 `FX_Chaleur_03` 连排），rd_mod 的 ZTZ99A 外观卡把 `fx_chaleur_01` 标成 `role=exhaust`。所以这是**排气 / 排焰热浪**一类的表现，不是武器开火主特效。`TFiringHappening` / `TActionCall` / `TCompositeHappening` 与本类**没有任何 ObjectReference 边**，只是同挂在 Depiction / Actions 两个体系里，靠字符串名碰头。

## 2. 全量实例图景

### 2.1 3 个实例全表

| ID | OperatorId | ActionId | 入边模板 | Operators 下标 | 有同名 Actions 键的模板 | 命中的动作链 |
|---:|---|---|---:|---|---:|---|
| 74535 | `chaleur1`（strings[18567]） | `["chaleur1"]` | 97 | [3]×61 / [4]×36 | 73 / 97 | `['chaleur1']`→#73966→#89609(`FX_Chaleur_01`)→#100022 |
| 74561 | `chaleur2`（18568） | `["chaleur2"]` | 65 | [4]×33 / [5]×32 | 46 / 65 | `['chaleur2']`→#73967→#89610(`FX_Chaleur_02`)→#100022 |
| 75998 | `chaleur3`（19806） | `["chaleur3"]` | 1 | [6]×1 | **0 / 1** | 无 `['chaleur3']` 键 → 死实例 |

- 3 个对象各恰 2 个 prop，无其它 set prop；`ActionId` 的 List 元素类型是 `TableString`，3/3 长度 1。
- Operators 列总入边 163 = 97 + 65 + 1。入边全是 `TDepictionTemplate.Operators`，无其它类、无其它字段。
- 模板的 operator 组合只有三种：仅 `#74535` 的 32 个、`#74535+#74561` 的 64 个、三件套 `#74535+#74561+#75998` 的 1 个（`#56300`，Unit_MI_24W）；1+2 至少之一的模板 = 97。

### 2.2 97 个模板 / 97 架直升机

- **97 个不同模板**全是 `TWreckageAndLodSelector`、6 个 `DepictionAlternatives` → **582 个 TDepictionDescriptor**。Operators 列表长度：4→28、5→37、6→31、7→1。
- 这 97 个模板的 Operators 按类：`TCosmeticLaunchActionDesc` 163、`TCosmeticSetToPoseOperatorDesc` 97、`TCosmeticMovementSoundOperatorDesc` 97、`TCosmeticRotorPortingDesc` 97、`TCosmeticTurretOperatorDesc` 36（合计 490 项）。
- 97 个模板 1:1 解析到 **97 个不同单位**（无共享/无孤儿模板），全部 `TUniteAuSolDescriptor`：`UnitMovingType=6`、`Modules['HeliApparence']` 存在、`MouvementHandler` 的 Default 类为 `TMouvementHandlerHelicopterDescriptor`。全库带 `HeliApparence` 的 262 个单位中 97 个使用本类。
- 代表：`Unit_AH64_Apache #20315`（#55739）、`Unit_AH64D_Longbow #20316`、`Unit_MI_24W #20441`（#56300，唯一 chaleur3）、`Unit_A109_EOA_1_ITA #20296`（#55627，仅 chaleur1）、`Unit_Ka_52_URSS #20396`、`Unit_Tigre_HAD_FR #20515`、`Unit_Rooivalk_SA #20495`、`Unit_Z9_CHI #20551` 等。完整 97 个模板 ID / 97 个单位（id,name）在 JSON 的 `instance_stats.templates_97` / `units_97`。
- 97 个模板**没有孤儿**。另有 9 个模板有 `chaleur1/2` Actions 键却没有任何本类算子（见 2.3），那 9 个是别的单位（8 架直升机 + Hatsuyuki）。

### 2.3 Actions 键、LOD 禁用与缺口（对账的关键）

| 单元素 Actions 键 | 全库模板数 | 其中是本类算子模板 | 值 | SousMobile |
|---|---:|---:|---|---|
| `['chaleur1']` | 82 | 73 / 97 | #73966 TSequencingActionHappening | FX_Chaleur_01 |
| `['chaleur2']` | 54 | 46 / 65 | #73967 TSequencingActionHappening | FX_Chaleur_02 |
| `['chaleur3']` | **0** | 0 / 1 | — | —（EXE 锚点名里有 FX_Chaleur_03，但 NDF 0 使用） |

- **缺口双向存在**：
  - 26 个模板有本类算子却缺同名 Actions 键：18 个同时缺 1+2、6 个只缺 1、1 个只缺 2、1 个只缺 3（#56300）。
  - 9 个模板有 `chaleur1/2` 键却完全没有本类算子：`Unit_Hatsuyuki #20265`（#55350）、`Unit_AH1J_ROK #55698`、`Unit_AH1T_ROK #55719`、`Unit_AH1T_Sea_Cobra_IP #55725`、`Unit_Bo105CB_Rkt_NL #55866`、`Unit_MI_8P #56402`、`Unit_MI_8P_KPI #56406`、`Unit_MI_8T_Fin #56433`、`Unit_MI_8T_KT #56437`。它们是模板级遗留还是另有触发通道，未明（§9）。
- **`TDepictionDescriptor.DisabledOperators`**（只是按名字的软名单，不是对象引用）：
  - 全库 `chaleur1` / `chaleur2` / `chaleur3` 各出现 **9,139** 次；按 SelectorId：mid 1,827、low 1,827、wreckedhigh 1,831、wreckedmid 1,827、wreckedlow 1,827、**high 0**。
  - 这 97 个模板的 582 个 descriptor：**high 97 个都无禁用**；其余 485 个（mid/low/wrecked×3）**全部**同时含 `chaleur1`、`chaleur2`、`chaleur3`。即使模板只有 chaleur1 算子，名单也写全三名；所以不能反过来用名单推断算子存在。
  - 该名单是全库 20 个通用禁用名的一部分；全库绝大多数 mid 描述符都带这 3 个名字，与模板有没有本类无关。

### 2.4 共享链（改前必读）

| 层 | 对象 | 被谁引用 | 次数 |
|---|---|---|---:|
| operator | #74535 / #74561 / #75998 | TDepictionTemplate.Operators | 97 / 65 / 1 |
| happening | #73966 / #73967 | TDepictionTemplate.Actions['chaleur1'/'chaleur2'] | 82 / 54 |
| descriptor | #89609 / #89610 | TSequencingActionHappening | 1 / 1 |
| TActionCall | #100022 | #89609 + #89610 | 2 |

- 3 个 operator 之间没有互相引用；各自被模板共享。
- **改热浪外观**要 clone `#73966`（或 `#73967`）→ clone `#89609`（或 `#89610`）→（按需）clone `#100022`；只改 `TDepictionTemplate.Actions` 的值而不 clone 链，会改到多到 82 / 54 个模板。
- **改 operator 字段**要 clone operator；只改模板的 Operators 列表项指针或 clone 模板不够，除非你也换了 operator。

## 3. 字段速查（完整版见 JSON `key_fields`）

| 字段 | 类型 | 含义 | 典型 / 数据 | 改法 / 坑 |
|---|---|---|---|---|
| `OperatorId` | TableString（继承自 `TAbstractCosmeticMvtOperatorDesc`，EXE desc +0x0C） | 外观算子字符串名；`DisabledOperators` 也是按它按 LOD 压制 | 3/3：`chaleur1`/#74535、`chaleur2`/#74561、`chaleur3`/#75998；163 条 Operator 项。全库 OperatorId 163 次（163 个对象、33 个名字）；196 个 operator 对象里 162 个带 OperatorId | clone 后再改。改名要同步 `ActionId[0]`、模板 Actions 键、目标 LOD 的 `DisabledOperators` 旧名→新名。改名是否有效见 CLA-T3 |
| `ActionId` | List（元素 TableString；运行时为名字注册表索引数组） | 待发射动作名列表。名字匹配本模板 `Actions` 的单元素键；不是 ObjectReference，不直接指向 TActionCall | 3/3 有值，长度 1，元素 == OperatorId：[chaleur1]/[chaleur2]/[chaleur3]。命中 73/97、46/65、0/1。无 >1 长度样本 | 改表现要 clone 模板 + Actions 的整条链（#73966/#73967→#89609/#89610→#100022），不要直接改 ActionId。二进制补丁里元素必须是名字注册表索引（rd_mod：4E8800），不能用 4E6B00 共享字符串指针，否则崩 4FDEB0/4FE070 |

> 说明：`schema_reference` 的 `ActionId` 标 `List`；本轮读元素为 `TableString`。`OperatorId` 在 schema 里列在本类名下，但 EXE 继承链与属性注册块显示它属于基类 `TAbstractCosmeticMvtOperatorDesc`（和 RotorPorting / ChassisPorting 一样）；本类自己只声明 `ActionId`。

## 4. 引用图与对账

### 4.1 引用图（典型 Apache）

```text
Unit_AH64_Apache #20315 (TUniteAuSolDescriptor, UnitMovingType 6)
└ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #30953
  └ Depiction → TTimelyReceiverFactoryCarrier #43852
    └ DepictionTemplate → TDepictionTemplate #55739  (Selector #58999, 6 LOD, 6 Operators, 23 Actions)
      ├ Operators[4] → TCosmeticLaunchActionDesc #74535 { OperatorId "chaleur1", ActionId ["chaleur1"] }
      │     └(软名) Actions['chaleur1'] → TSequencingActionHappening #73966
      │           └ ActionDescriptor → TActionDescriptorLaunchEffetOnSousMobile #89609
      │                 SousMobile "FX_Chaleur_01" · EffetToLaunch → TActionCall #100022
      │                       Action = TRAN[121] SFX_Tir_CanonAP_3_Instant_01_LR (无 NamedParams/LocalVariables)
      └ Operators[5] → TCosmeticLaunchActionDesc #74561 { chaleur2 }
            └(软名) Actions['chaleur2'] → TSequencingActionHappening #73967
                  └ #89610 { SousMobile "FX_Chaleur_02", EffetToLaunch → 同一个 #100022 }
```

- 反查：全库递归扫描含 List / Map / MapList 的所有 ObjectReference，指向 3 个对象的入边只有上表的 163 条 `TDepictionTemplate.Operators`；**出边 0 条**。
- `TActionCall #100022` 被 `#89609`、`#89610` 各引用一次（2 入边）；它只有 `Action` 属性（没有 `NamedParams`、没有 `LocalVariables`）。`TRAN[121]` 在全库只有这 1 个 TActionCall 使用。
- 反向：`TActionCall` / `TFiringHappening` / `TCompositeHappening` / `TImpactHappening` 等不直接引用本类；它们只与 Actions 图谱一方相连。
- 没有别的类/字段引用这 3 个 operator；也没有 orphan（97 模板都接 97 个单位，1:1）。

### 4.2 `chaleur` 字符串出现位置（逐值扫描）

| 字符串 | TDepictionDescriptor.DisabledOperators | TDepictionTemplate.Actions 键 | OperatorId | ActionId 元素 |
|---|---:|---:|---:|---:|
| `chaleur1` | 9,139 | 82 | 1（#74535） | 1（#74535） |
| `chaleur2` | 9,139 | 54 | 1（#74561） | 1（#74561） |
| `chaleur3` | 9,139 | **0** | 1（#75998） | 1（#75998） |

- 除上述外，`chaleur` 相关的只有 `FX_Binder_Chaleur`（TRAN 133，见 4.5）和 EXE 的 `FX_Chaleur_01..03` 锚点名；`strings[23691]='FX_Chaleur_01'`、`[23692]='FX_Chaleur_02'` 各只被 #89609/#89610 的 `SousMobile` 使用一次。
- `chaleur3` 无 Actions 键，`FX_Chaleur_03` 无任何 NDF 使用（只在 exe 名字表里）；所以 #75998 现在等于死实例。

### 4.3 动作链逐项

| 对象 | 类 | 关键字段 | 入边 |
|---|---|---|---:|
| #73966 | TSequencingActionHappening | ActionDescriptor → #89609 | 82 个模板（Actions['chaleur1']） |
| #73967 | TSequencingActionHappening | ActionDescriptor → #89610 | 54 个模板（Actions['chaleur2']） |
| #89609 | TActionDescriptorLaunchEffetOnSousMobile | SousMobile `FX_Chaleur_01`；EffetToLaunch → #100022 | 1（#73966） |
| #89610 | TActionDescriptorLaunchEffetOnSousMobile | SousMobile `FX_Chaleur_02`；EffetToLaunch → #100022 | 1（#73967） |
| #100022 | TActionCall | Action = TRAN[121] `SFX_Tir_CanonAP_3_Instant_01_LR`；无 NamedParams/LocalVariables | 2（#89609/#89610） |

- #89609/#89610 都是 4 字段版本里少见的 **2 字段** `TActionDescriptorLaunchEffetOnSousMobile`（只有 EffetToLaunch + SousMobile；全库 94 个这种 2 字段对象）。
- 全库有 10 个无 `NamedParams` 的 TActionCall（#100022 是其一；按 477 个 `TActionDescriptorLaunchEffetOnSousMobile` 描述符口径则是 22 条）。#100022 的 Action 名与热浪挂点的搭配按字面看很怪，见 §9。
- 动作链的共享面：任何「clone #73966 并把 SousMobile 改掉」的编辑都会同时影响 82 个模板；要单架生效必须同时 clone 模板的 Actions 值。

### 4.4 EXE 静态（本轮只读，不是运行实测）

- **RTTI**：`TCosmeticLaunchActionDesc@0x1F14D90`（COL `0x1BDE7EC`，vtable `0x19D7708`，13 个方法，描述符对象尺寸 0x24）；`TCosmeticLaunchAction@0x1F14DC0`（COL `0x1BDE850`，vtable `0x19D7740`，6 个方法，运行时尺寸 0x10）。
- **继承链**（COL class hierarchy）：`TCosmeticLaunchActionDesc → TAbstractCosmeticMvtOperatorDesc → TBaseClass@RTTI → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`；运行时 `TCosmeticLaunchAction → TAbstractCosmeticMvtOperator`。
- **字段归属**：类注册块 `0xE0F4F4` 引用类名块 `0x19D775C`；`0xE0F505` 调 `0x54F140` 传体积 0x24、类名和构造 `0xE0FED0`。`ActionId` 属性名在 `0xE104B0` 注册（名字块 `0x19D7778`，类型大小 0x10）。`OperatorId` 在基类名块（见 `TCosmeticChassisPortingDesc.md` / `TCosmeticRotorPortingDesc.md` 的同基类分析）。
- **工厂 `0xE0F8A0`**（desc vtable 第 11 个方法项，0 起 slot 10）：分配 0x10 字节 → `[eax]=0x19D7744`（vtable）→ `[eax+4]=desc[+0xC]`（OperatorId）→ `word[eax+8]=0` → `[eax+0xC]=&desc[+0x10]`（ActionId 容器）。这条指令序列是字段偏移与“ActionId 被运行时使用”的直接证据。
- **更新 `0xE0EF00`**（基类 vtable 0x19956EC 的 6 个方法为 0x9A7DD0 / 0x4D7EA0 ×2 / 0x5C6100 ×2 / 0x59DAB0；本类只覆写析构 0xE0DC60 与最后这个方法）：`if [esi+9] != 0 return;` 先读一个 float（调用 `0x1492C50`；该函数按 key 查外观数值表，时间语义与 `TCosmeticHaloDesc` 的 active 同族），与 0.0 比较；`[esi+8]==0` 且值 ≤ 0 → 用 `[esi+0xC]`（ActionId 容器）调 `0x14944F0`（向 vector 追加一条 0x20 字节记录），置 `[esi+8]=1`；在状态 1 下值 > 0 → 用同一容器调 `0x149A170`（按 key 查表 → 逐个回调 vtable+0x34 → 移除），置 word `[esi+8]=0x100`（低字节 0、`[esi+9]=1`）→ 之后永久早退。**静态判读：一次性（one-shot）条件发射器，ActionId 列表就是它登记/触发的动作名。** 详情与未定项见 §9。
- **锚点名**：EXE 的 FX 锚点字符串区（文件偏移 0x1536FB4 起）连续含 `FX_Chaleur_01`、`FX_Chaleur_02`、`FX_Chaleur_03`（同区还有 `FX_Fumee_Chenille_D1` 等）。NDF 只用 01/02；03 0 次。
- **EXE 版本**：本机 `WarGame3.exe` 的 SHA256 是 `FE70E785…ECDE`；rd_mod 的 `verify_data.py` 期待 `5eaa6d61…`（另一版）。因此 rd_mod 的运行时地址不逐一对得上本 exe；本段全部结论以本机 exe 重扫为准。

### 4.5 别混淆：`FX_Binder_Chaleur`

- `FX_Binder_Chaleur` 是 **TRAN[133]**，全库只有 `TActionCall #100804` 使用它（8 LocalVariables / 12 NamedParams）；#100804 是 `TBombHappening #91379` 的 ActionDescriptor（`TBombHappening.md` 有 5 个模板的条目）。
- 这条炸弹链与 `chaleur1/2` 的 `TActionDescriptorLaunchEffetOnSousMobile` 链没有对象边。名字里都有 Chaleur，但改它不会影响本类的 chaleur1/2 尾巴；同样改 #73966 也不会影响爆炸热浪。
- 不要按 `TActionCall.Action` 的字面分类（`TActionCall.md` 明确警告：SFX_Tir_CanonAP_* / FX_Binder_Rotor 等会出现在非开火链上）。

## 5. 典型样本

### 5.1 Unit_AH64_Apache #20315 — 双 chaleur（#55739）

`Unit_AH64_Apache #20315 → ApparenceModel #30953 → carrier #43852 → TDepictionTemplate #55739`。
- Operators（6）：`#58991` SetToPose、`#74559` Turret、`#74517` MovementSound、`#74560` RotorPorting、**`#74535` chaleur1 [4]**、**`#74561` chaleur2 [5]**；`SubDepictionGenerators [#74768]`、`Selector #58999`、6 个 LOD、23 个 Actions。
- Actions 23 个：`chaleur1`→#73966、`chaleur2`→#73967，其余是 `weapon_effet_tag1..4`、`Fx_Cadavre_*`、`Stress_*`、`FX_Helice_1/2` 等。
- 也挂 `HeliApparence` 模块（共享 #30805）。

### 5.2 Unit_MI_24W #20441 — 唯一三件套（#56300）

`Unit_MI_24W #20441 → ApparenceModel #31672 → carrier #44569 → template #56300`。
- Operators（7）：`#58991`、`#74559`、`#74517`、`#74534` RotorPorting、**`#74535` [4]**、**`#74561` [5]**、**`#75998` chaleur3 [6]**。
- Actions 22 个，含 `['chaleur1']→#73966`、`['chaleur2']→#73967`，**没有 `['chaleur3']`**。
- 6 档 LOD：high 无禁用；mid/low/wrecked 5 档的 DisabledOperators 都含 `chaleur1..3`。`FX_Chaleur_03` 在全库没有 SousMobile 使用 → 这个实例是死实例。

### 5.3 Unit_A109_EOA_1_ITA #20296 — 单 chaleur（#55627）

`Unit_A109_EOA_1_ITA #20296 → ApparenceModel #30812 → carrier #43711 → template #55627`。Operators（4）= SetToPose、MovementSound、RotorPorting、**`#74535` chaleur1 [3]**；Actions 10 个，只有 `['chaleur1']→#73966`，没有 chaleur2。`SubDepictions` 有 2 项（与 chaleur 无关）。这是「只有 chaleur1」的代表。

### 5.4 Unit_Hatsuyuki #20265 — 有 chaleur 键、无本类算子（#55350）

`Unit_Hatsuyuki #20265 → ApparenceModel #30535 → carrier #43437 → template #55350`。Operators 11 个（SetToPose、6×Turret、MovementSound、MovementFX、PointCloudProvider、DegatFX），**没有 TCosmeticLaunchActionDesc**；Actions 里却有 `['chaleur1']→#73966`、`['chaleur2']→#73967`。它和另外 8 个模板（8 架直升机）共同说明「Actions 键存在不等于有本类算子」，也说明这 9 个键目前没人从本类触发（是遗留还是另有入口未定）。

## 6. 怎么用 / 怎么改

1. **先定位正确单位**：本类不在 `Modules`，也不在 T-34 上。选一架 Apache（`Unit_AH64_Apache #20315`），按 `ApparenceModel → carrier → template → Operators` 走；`data/editor/project.json` 当前没有 `74535/74561/75998/55739` 或本类，`/unit` 的 T-34 页看不到它（先导入 Apache 链或直接 NDF 克隆）。
2. **只改“热浪长什么样”**：`clone #73966 → H`；`clone #89609 → D`；把 D.SousMobile 从 `FX_Chaleur_01` 改成 `FX_Chaleur_02` 或另一个模型上确实存在的 FX 挂点；如需改动作再 `clone #100022 → C` 并换 `C.Action`。最后 clone 模板 #55739 → T，`T.Actions['chaleur1']=H`。**不要**直接改 #73966/#73967（82/54 个模板共用）或 #100022（2 个描述符共用）。
3. **改/新增名字**：clone operator（如 #74535）→ 同时改 `OperatorId` 与 `ActionId[0]`；clone 模板 → 把 Actions 的键 `['chaleur1']` 改成新名；涉及 LOD 禁用时把相关 `TDepictionDescriptor.DisabledOperators` 的旧名也改成新名（这 97 模板的 5 个非 high 档都含 3 个 chaleur 名）。改名是否真正生效、字段分工见 CLA-T3/T4。
4. **启用 chaleur3**：clone #56300（Mi-24W）→ clone #73966 与 #89609 → 把 SousMobile 改成 `FX_Chaleur_03`（或 01）→ 给模板 Actions 增加 `['chaleur3']` 指向克隆的 happening；Operators 里已有 #75998。**全库 0 个 `['chaleur3']` 键、0 个 FX_Chaleur_03 使用**，现在是未完成实例。
5. **从零加新算子的检查单**：clone 模板 → clone Operators → clone operator → 核对 `Actions` 有没有对应单元素键（没有就补，值指向自建 happening 链）→ 核对 `DisabledOperators` 的 mid/low/wrecked 是否要加入新名字（否则原版 11 名基线不含它）。如果新名字不是引擎已有的外观属性名，运行时是否会被触发是未知的（先做 CLA-T3）。
6. **不要做的**：不要改共享的 3 个 operator；不要把 `ActionId` 当 ObjectReference 去连 TActionCall/TFiringHappening；不要动 `FX_Binder_Chaleur`/TActionCall #100804 的炸弹链；不要把 `SFX_Tir_CanonAP_3_Instant_01_LR` 按字面当“机炮开火”去替换（见 §9）。

## 7. 主要坑（完整 14 条见 JSON `pitfalls`）

- **共享面大**：3 个 operator 被 97 / 65 / 1 个模板共享（= 97 架直升机）；要改必须先 clone operator，再 clone 模板。
- **ActionId 不是对象指针**：`List<TableString>`，靠字符串匹配 `TDepictionTemplate.Actions` 的单元素键。不要试图把它指向 TActionCall/TFiringHappening。
- **动作链也共享**：#73966 被 82 个模板引用、#73967 被 54 个；#100022 被两个描述符共用。只改 Actions 值而不 clone 会改到成批直升机。
- **三处名字要一致**：`OperatorId` / Actions 键 / `DisabledOperators` 名。`ActionId` 元素也等于 `OperatorId`。只改一处会断链。
- **chaleur3 是悬空实例**：只在 Mi-24W #56300 的 Operators[6]，模板没有 `Actions['chaleur3']`，FX_Chaleur_03 全库 0 使用。不要因为看到 3 个对象就以为三条路都有效。
- **有 operator 不等于有动作 / 有键不等于有算子**：26 个模板有 operator 缺键；9 个模板有键没 operator（8 直升机 + Hatsuyuki）。
- **DisabledOperators 三名是通用名单**：每个名字 9,139 个描述符，high 从不禁用；不能用来判断模板有没有本类 operator。新增名字要手工补名单。
- **大小写/拼写**：Actions 键小写 `chaleur1`，SousMobile 大写 `FX_Chaleur_01`，DisabledOperators 小写 `chaleur1`。别改错。
- **别把 `FX_Binder_Chaleur`（TRAN 133 / TActionCall #100804 / TBombHappening #91379）当本类**；它是另一条炸弹链。
- **Action 名不可按字面猜**：本链用 `SFX_Tir_CanonAP_3_Instant_01_LR`（像机炮音效）却挂在热浪挂点。
- **二进制补丁**：ActionId 的元素必须是名字注册表索引（rd_mod 用 4E8800；用 4E6B00 共享字符串指针会崩在 render 侧 ActionId 比较 4FDEB0/4FE070）。
- **/unit 里看不到**：`project.json` 无本类对象、无 55739；T-34 不用本类。要先选直升机链。
- **rd_mod 的经验**：往自定义单位塞本类很难（需要缺失的外观数值属性，记录称 `dead`；Constants 补 dead 也不够）。离线回读通过 ≠ 游戏里能用。
- **交叉核对**：`docs/modules/deep/TDepictionTemplate.md:237` 把 chaleur3 Actions 计 1，与本轮全量回读（0 键）不符；以回读为准。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | 实验 | 预期 / 判读 |
|---|---|---|
| **CLA-T1** | 基线观察（不改 NDF）：Apache #20315（chaleur1+2）、A109 EOA 1 #20296（仅 chaleur1）、AH-1 Cobra #20304（无本类，阴性对照）、Mi-24W #20441（有 chaleur3 无键）；怠速/开火/停火，近距录屏。 | 先确认热浪可观察、何时出现；A109 与 Apache 对比区分 1/2；看不到时先排除相机/画质，不把“没看到”当字段无效。 |
| **CLA-T2** | 算子必要性：clone #55739，删掉 Operators 里 #74535/#74561（保留 Actions 键）；另 clone 无本类的 AH-1 模板，追加克隆 operator #74535 + Actions['chaleur1']→#73966。 | A 组热浪消失 + B 组出现 → 本类是必要触发算子；A 组仍在 → 还有别的触发通道；B 组不出 → 查骨骼/字段条件。 |
| **CLA-T3** | OperatorId 分工：clone #74535，改 OperatorId=`chaleur1X`（ActionId 与 Actions 键都不动）；clone #55739 的 Operators[4]→该克隆；单位换模板。 | 热浪照常 → OperatorId 不参与触发；消失 → OperatorId 是运行时查找/属性名，改名要同步。 |
| **CLA-T4** | ActionId 分工：clone #74535，改 ActionId=`['chaleur1X']`（OperatorId 不动）；clone #55739，把 Actions 的 `['chaleur1']` 改名 `['chaleur1X']`（值仍 #73966）；Operators[4]→克隆。 | 热浪照常 → ActionId 是 Actions 键查找名；消失 → 还有一致性校验或与 OperatorId 绑定。 |
| **CLA-T5** | 共享隔离 + SousMobile：clone #73966→H、clone #89609→D；D.SousMobile 改成 `FX_Chaleur_02`（或已有挂点 `Fx_tourelle1_tir_01`）；模板 #55739 的 Actions['chaleur1']→H；不 clone #100022。 | 热浪换挂点 / 其它 #73966 用户不变 → SousMobile 是模型挂点骨、clone 链隔离成功；否则查模型骨骼。回读 #73966 入度仍 82。 |
| **CLA-T6** | chaleur3：clone #56300，clone #73966→H、clone #89609→D，D.SousMobile 改 `FX_Chaleur_03`（或 01），T.Actions 增 `['chaleur3']`→H（#75998 不动）。 | 能出现 → chaleur3 只是缺键；无效/崩 → 模型无第三路/引擎不支持。 |
| **CLA-T7** | LOD 禁用名：clone #55739 及 6 个描述符；删掉克隆描述符 mid/low/wrecked×3 的 DisabledOperators 中 `chaleur1`/`chaleur2`；单位换模板。 | 中低模也出现热浪 → DisabledOperators 按名生效；无差异 → 该效果在非 high 本来就不明显或名单无实际作用。 |

## 9. 未确认项（13 条完整见 JSON `open_questions`）

1. **触发时机**：chaleur1/2 在何时亮起（开火？怠速？发动机启动？受损？死亡/dead？）没有实测。`0xE0EF00` 并不直接读 `OperatorId`（只用 `[esi+0xC]` 的 ActionId 容器）；条件来自 `0x1492C50` 查的一个 float。
2. **条件属性名**：`0x1492C50` 查的 key 在当前 exe 没钉死。rd_mod 另一版 exe 的记录（`missile.md:897-928`）称是固定属性 **`dead`**（`native.h:118`：without the absent dead property）；跨版本无法复核。
3. **OperatorId 的运行时角色**：是外观数值属性的 key（改名会断）还是仅算子名 / DisabledOperators 名？CLA-T3 未跑。
4. **ActionId 列表语义**：List 但 3/3 长度 1 且 == OperatorId；多元素时同时/顺序？无样本。
5. **chaleur3**：只有 1 operator、0 Actions 键、`FX_Chaleur_03` 全库 0 使用（仅 EXE 锚点名里有）——未完成实例还是引擎内置第三路？CLA-T6。
6. **26 个缺键模板**：是复制遗留导致热浪不生效，还是另有回退匹配？
7. **9 个有键无算子的模板**：Hatsuyuki + 8 架直升机，这些键由谁触发/是不是死键？
8. **`SFX_Tir_CanonAP_3_Instant_01_LR` 为什么配 `FX_Chaleur`**：名字像机炮音效；实际可能只是任意存在的事件名，也可能陈旧错配。本数据看不到 gamefx/sound NDF 里的定义。换 Action 是否改变热浪外观未测。
9. **模型骨骼**：97 架直升机是否都真有 `FX_Chaleur_01/02` 骨骼？NDF 只给字符串挂点名；rd_mod 的 ztz99a 卡片只有 `fx_chaleur_01` 的 exhaust（那是坦克模组，不是这 97 架直升机）。
10. **DisabledOperators 是否真的隐藏**非 high 档热浪，还是只是性能提示（CLA-T7）。
11. **其它 NDF**（gamefx / sound 等）里是否还有本类对象/更多字段；本轮只有 everything.ndfbin。
12. **EXE 静态解释**：0x14944F0=追加、0x149A170=查 key、回调/删除 属反汇编推断；调用频率未测。
13. **WSD 往返**：rd_mod 导出的 ZTZ99A/85IIA WSD 只有 DisabledOperators 的 chaleur 名、没有本类；本类在 Toolkit 往返中是否会被保留未测。

## 10. 来源与复核

- `docs/modules/DEEP_PLAN.md` §2（格式）；`data/reports/schema_reference.json` → `TCosmeticLaunchActionDesc`（3 对象、2 字段）；`data/schema/unit_schema/class_schema_all.json`。
- `data/ndf/everything.ndfbin` 全量只读重算（core/ndf.py；126,019 对象 / 375 类 / 1,996 属性 / 30,362 strings / 16,219 trans）。
- `docs/UNIT_SCHEMA.md:459`；`docs/NDF_DATA_GRAMMAR.md:48-80`；`docs/UNIT_AUTHORING_GUIDE.md:355-388`；`docs/modules/03-visual.md:92-127,186-241`；`docs/modules/00-overview.md`。
- `docs/modules/deep/TDepictionTemplate.md:117,167,237-238,324`；`TDepictionDescriptor.md:120-126`；`TActionCall.md:122,189`；`TActionDescriptorLaunchEffetOnSousMobile.md:110,152`；`TSequencingActionHappening.md:105`；`TBombHappening.md:144,182,383`；`TCosmeticRotorPortingDesc.md:63,75,107-108`；`TCosmeticChassisPortingDesc.md:25,72,75,195`。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:272`；`archive/research/rd_mod-src/missile.md:897-928,1104-1132`；`archive/research/rd_mod-src/development/tools/runtime/loitering/native.h:114-131`；`.../loitering/verify_data.py:21-24`；`.../mod/model_sources/ztz99a_chi/source/units/_effect_bindings.card.wsd:45-48`。
- `archive/shelved/reverse_engineering/re_rtti.txt:9776-9777`（TCosmeticLaunchActionDesc / TCosmeticLaunchAction RTTI 名）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`、`visuals.md`（查过；无本类/字段；只讲泛效果与模型参数）。
- 本机 EXE 只读静态：`WarGame3.exe`（30,103,040 B，SHA256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；RTTI、COL、vtable、0xE0F8A0 / 0xE0EF00 / 0x1492C50 / 0x14944F0 / 0x149A170 反汇编）。
- `data/editor/project.json`（无 74535/74561/75998/55739/本类；`/unit` 未载入）。
- web_search（2026-12-22）：`Wargame Red Dragon chaleur1 FX_Chaleur_01 operator`、`TCosmeticLaunchActionDesc`、`FX_Chaleur`、`Eugen Systems NDF cosmeticLaunchAction chaleur`、`Wargame Red Dragon modding Operators ActionId NDF` → 无公开字段/schema 资料。

> 本轮只写 `data/modules/deep/TCosmeticLaunchActionDesc.json` 与 `docs/modules/deep/TCosmeticLaunchActionDesc.md`；未启动游戏、未改 NDF、未写其它文件。实验全部为规格（`not_run`），待 lead 的统一测试通道执行。
