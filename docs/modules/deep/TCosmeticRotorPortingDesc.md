# TCosmeticRotorPortingDesc — 外观旋翼挂载点描述（Rotors 外观算子入口）

> **状态**：`needs_test`（静态数据 + EXE 深档，2026-12-21 初版 / 2026-12-22 回填；7 条 tests 全 `not_run`） · **置信度**：确定（数据层；运行时语义为推断，见 §9）
> **5 实例**：`#74518 #74534 #74560 #75132 #75770` · **作者**：`deep-rotorporting`
> 机读版：[TCosmeticRotorPortingDesc.json](../../../data/modules/deep/TCosmeticRotorPortingDesc.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json`；EXE 只读静态（pefile + capstone）。**未启动游戏、未改 NDF。**
> **2026-12-22 lead 回填**：`0xE136D0`（本类 vtable，13 方法之一）= RotorPack 的运行时消费点：读 `desc+0x10` → pack `+0x34`（evector 数据指针）/`+0x38`（项数）→ 按 n×0x14 字节分配 runtime item 数组（item[0]=rotor），随后 `0xE143D0` 解骨、`0xE11AF0` 旋转。**ListeRotor 项数 n 决定旋翼通道数，不是写死 2**；确切调用时点/频率未测。

## 0. 一句话

**`TCosmeticRotorPortingDesc` 是直升机外观的「旋翼算子入口」：`OperatorId='Rotors'` + `RotorPack → TGfxDescriptorRotorPack`；包内 2 个 `TGfxDescriptorRotor` 才是转速 / 轴 / 骨骼 / 模糊键。** 全库仅 5 个对象，被 263 个 `TDepictionTemplate.Operators` 引用（62 / 177 / 8 / 15 / 1），经 ApparenceModel→carrier 对应 **262 架直升机**（全库 262 架的全部）+ **1 条无主模板 #114918**。共享发生在 operator 层（`#74534` 177 模板 / 176 架），改前必须 operator→pack→rotor 逐层克隆。

| 口径 | 数值 |
|---|---:|
| 对象 | 5（`#74518 #74534 #74560 #75132 #75770`） |
| 声明属性 / 填充 | 2 个，全部 5/5（`OperatorId`、`RotorPack`） |
| 引用（入边） | 263（全部来自 `TDepictionTemplate.Operators`） |
| 模板 / 单位 | 263 / 262（+1 孤儿模板） |
| 出口 | RotorPack→5 个 pack→10 个 rotor（各 1 入边） |
| 覆盖率 | 263/5,175 模板 = 5.1%；263/14,168 Operators 项 = 1.86%；5/196 operator 对象 = 2.55%；262/2,204 单位 = 11.9%；262/262 直升机 = 100% |

## 1. 它做什么 / 引擎何时用它

1. **对象位置**：不是单位 `Modules` 模块，而是 `TDepictionTemplate.Operators`（`List<ObjectReference>`）里的列表项。入口链：`单位 → Modules['ApparenceModel'] → TApparenceModelModuleDescriptor.Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Operators[i] → 本类 → RotorPack → TGfxDescriptorRotorPack.ListeRotor → TGfxDescriptorRotor`。引擎侧有对应的运行时类 `TCosmeticRotorPorting`（RTTI 存在）。
2. **只有两个字段**：`OperatorId`（TableString，5/5 = `'Rotors'`；**继承**自 `TAbstractCosmeticMvtOperatorDesc`，不是本类自己声明）和 `RotorPack`（ObjectReference → `TGfxDescriptorRotorPack`，5/5；本类只有这一个自声明属性）。没有 ControllerName、没有转速、没有轴、没有骨骼名。
3. **真正的旋翼参数在下一层**：5 个 pack 各 `ListeRotor` 2 项 → 10 个 `TGfxDescriptorRotor`，每个 6 属性（`NbBlade` / `RotationAxis` / `RotationSpeed` / `BladesBoneName` / `RotorBoneName` / `BlurActionId`）。转速单位 RPM（EXE ×2π/60）、`BlurActionId`↔`Actions` 键、骨骼硬约束等全在 [TGfxDescriptorRotor](TGfxDescriptorRotor.md) 深档。
4. **引擎用法（EXE 静态 + 推断）**：模板实例化时按 Operators 列表创建运行时类；`TCosmeticRotorPorting` 的 vtable slot 1 = `0xE143D0` 依每个 rotor 的 `+0x42/+0x40` 解析两根骨，slot 3 = `0xE11AF0` 做旋转更新（读的是 rotor 描述符的 `RotationSpeed +0x30` / `RotationAxis +0x34,38,3C` / `NbBlade +0x2C`，`RotationSpeed` 乘 2π/60 从 RPM 换 rad/s、对 2π 取模）。所以本类只是把 `RotorPack` 交给旋翼运行时的入口。**本轮已定位读点**：本类 vtable 的 `0xE136D0` 读 `desc+0x10` 的 RotorPack → `pack+0x34`（evector 数据指针）/+0x38（项数）→ 按 n×0x14 字节分配并逐项复制 runtime item 数组（item[0]=rotor 指针；runtime+0x10/+0x14=数据/计数；runtime+0x18=pack）；随后 `0xE143D0` 解骨、`0xE11AF0` 旋转只读复制后的数组。**ListeRotor 项数 n 决定旋翼通道数，不是写死 2**；`0xE136D0` 的确切调用时点/频率未测（推测创建运行时算子时调用一次）。`OperatorId` 是否也参与查找见 §9 / RP-T2。
5. **范围**：263 个模板全在直升机侧——262 个模板各对应 1 个 `TUniteAuSolDescriptor`（1:1），262 个单位恰好 = 全库带 `Modules['HeliApparence']` 的 262 个 `TUniteAuSolDescriptor`（262/262）；另 1 个是无单位模板 #114918。固定翼、车辆、陆战单位 0 个用本类。
6. **不负责**：玩法（机动、极速、气动、伤害）在别处；`TMouvementHandlerHelicopterDescriptor.RotorArea` 是气动面积（69 个对象，85–800），与本类无 NDF 边。`THeliApparenceModuleDescriptor` 是 262 个直升机 `Modules['HeliApparence']` 共用的单对象 `#30805`（ControllerName=`HeliApparenceController`，无旋翼参数），与本类无直接引用边；262 架同时有两者，所以「没有 HeliApparence 会不会停转」静态分不开（RP-T5）。

## 2. 全量实例图景

### 2.1 5 个实例全表（`OperatorId` 全部 = `'Rotors'`）

| ID | RotorPack | rotor[0] / rotor[1]（RotationSpeed） | 模板 / 单位 | Operators 下标 | 典型单位 |
|---:|---:|---|---:|---|---|
| 74518 | 89824 | `100161` (−242) / `100162` (968) | 62 / 62 | 2:36, 3:26 | `A109_CM_ITOW_ITA #20295`、`UH1H_Huey #20527`、`MI_17 #20432`、`Lynx_AH1 #20400` |
| 74534 | 89837 | `100172` (242) / `100173` (968) | 177 / 176 | 2:114, 3:62, 4:1 | `AH1_Cobra #20304`、`MI24_Hind #20417`、`Ka_50 #20395`、`MI26 #20419`、`Tigre_HAD_FR #20515`；含孤儿 #114918 |
| 74560 | 89851 | `100181` (−242) / `100182` (968) | 8 / 8 | 2:1, 3:7 | `AH64_Apache #20315`、`AH64D_Longbow #20316`、`MH60_DAP_US #20415`、`Rooivalk_SA #20495` |
| 75132 | 90191 | `100338` (242) / `100339` (−242) | 15 / 15 | 2:8, 3:7 | `CH147 #20353`、`CH46 #20355`、`CH47_Chinook #20358`、`CH_47C_ITA #20362`、`KV_107_JAP #20392` |
| 75770 | 90563 | `100483` (242) / `100484` (968) | 1 / 1 | 3:1 | 仅 `MI28A_Havoc #20420`（私有链） |

### 2.2 模板形态、位置、FX 覆盖

- **263 个模板每个恰有 1 个本类对象**（无 0，无 ≥2）；入边 263 条全部是 `TDepictionTemplate.Operators`。
- **位置不固定**：`Operators[2]` 159、`[3]` 103、`[4]` 1。**262/263 个模板的 `Operators[0]` 是 `TCosmeticSetToPoseOperatorDesc #58991`**；唯一例外 `Unit_AH1_Cobra_Sidewinder #20305` 的模板 `#55675` = `[3× Hinge #74641–#74643, MovementSound #74517, RotorPorting #74534]`，本类在 `[4]`。必须按类/OperatorId 找，不能按下标猜。
- **8 种 Operators 组成**（模板计数）：`SetToPose+MovementSound+RotorPorting` 98；`+Turret` 67；`+LaunchAction×2` 33；`+Turret+LaunchAction×2` 31；`+LaunchAction` 28；`+Turret+LaunchAction` 4；AH-1 Sidewinder 的 `Hinge×3+MovementSound+RotorPorting` 1；`+Turret+LaunchAction×3` 1（#56300）。按类：MovementSound 263、SetToPose 262、LaunchAction 163、Turret 103、Hinge 3（仅 #55675）。
- **Actions**：262 个有单位模板都恰有键 `['FX_Helice_1']` 和 `['FX_Helice_2']`（各 1 条；262/262）；孤儿 `#114918` 没有（16 条 Actions 全是 `weapon_effet_tag*` / `Fx_Cadavre_*` / `Stress_*`）。`Actions` 里从没有 `'Rotors'` 键。
- **速度对口径**：按单位 `(242,968)` 177、`(−242,968)` 70、`(242,−242)` 15；按模板 `(242,968)` 178、`(−242,968)` 70、`(242,−242)` 15（178 含孤儿）。**#75132 的 15 架是串列双旋翼（两个槽都是主旋翼）**，不是主旋翼+尾旋翼。

### 2.3 共享与孤儿

- **共享只在 operator 层**：`#74534` 177 模板 / 176 单位（多出的 1 条入边是孤儿模板 #114918）、`#74518` 62/62、`#75132` 15/15、`#74560` 8/8；`#75770` 1/1（Mi-28A 私有）。**4/5 个 operator 被共享**。
- 5 个 pack 各恰 **1 条入边**（来自对应 operator）；10 个 rotor 各恰 **1 条入边**。所以下游不共享——但改了原 pack/rotor 仍然影响引用它的那个共享 operator 的全部模板。
- **5 个 operator 的字段签名两两不同**（RotorPack 各不相同）；但转子取值只有 3 种速度对。`#75770` 与 `#74534` 数值完全相同，`#74518` 与 `#74560` 也是——不要从数值反推对象相同。
- **263 模板 vs 262 单位**：唯一无单位的是 `TTimelyReceiverFactoryCarrier #114917`（0 入边）→ `TDepictionTemplate #114918` → Operators `[#58991, #74559, #74517, #74534]`（rotor 在 `[3]`）→ `#89837`；`DepictionAlternatives=[#114919]`、16 Actions、无 FX_Helice。它是死链（开发遗留），**别把 263 当 263 架，也别照它省 FX 键**。

## 3. 字段速查（完整版见 JSON `key_fields`）

| 字段 | 类型 | 归属 / EXE 偏移 | 含义 / 典型 | 改法 / 坑 |
|---|---|---|---|---|
| `OperatorId` | TableString | 继承自 `TAbstractCosmeticMvtOperatorDesc`；EXE 偏移 `+0x0C`（注册存根 `0x14972F0`） | 外观算子字符串名；全库 5/5 = `'Rotors'`。全库 `'Rotors'` 字符串只出现这 5 次：无同名 Tag、无 DisabledOperators、无 Actions 键。同族名字：`tourelleN` / `Chassis` / `Tracks` / `Wheels` / `chaleurN` / `fx_deplacement` / `biped` … | 别在共享对象上改；克隆时保持 `'Rotors'`（rd_mod FPV 克隆 #74518 未改）。改成 `'RotorsX'` 的效果未知（RP-T2）。`schema_reference.samples ['19868']` 是字符串表下标（`strings[19868]=='Rotors'`），不是字面值 |
| `RotorPack` | ObjectReference → `TGfxDescriptorRotorPack` | 本类自声明；EXE 偏移 `+0x10`、类型 `refptr<TGfxDescriptorRotorPack>`（注册存根 `0xE147E0`，helper `0xE10A60`） | 用哪一包转子。5 个：`74518→89824`、`74534→89837`、`74560→89851`、`75132→90191`、`75770→90563`；每包 `ListeRotor` 恰 2 项（运行时 0xE136D0 按项数 n 动态建 item 数组，n 不写死 2） | 换包/改转子都得 clone：operator → pack → 2× rotor。只 clone operator 仍指原 pack 的话改原 pack 还是影响同组；只 clone pack 没接到 operator 上则没生效。空/缺省后果未知（原版无反例）。EXE 已确认 n 可变（0xE136D0）：增减 ListeRotor 项数=增减旋翼通道；原版全 2 项、FPV 4 项仅静态回读 |

**下游（不是本类字段，但顺带核对）**

- `TGfxDescriptorRotorPack`：5 个实例，唯一字段 `ListeRotor`（List<ObjectReference>）5/5、全为 2 项。**没有其它属性**。
- `TGfxDescriptorRotor`：10 个实例，6 属性：`NbBlade`(UInt32) 5/2、`RotationAxis`(Vector) 恒 (0,0,1)、`RotationSpeed`(Float32) −242×3 / 242×3 / 968×4、`BladesBoneName`(TableString) `Helice_LS_1/2`、`RotorBoneName`(TableString) `Bloc_Moteur_1/2`、`BlurActionId`(List<TableString>) `['FX_Helice_1']/['FX_Helice_2']`。每一 rotor 恰 1 条入边。
- **本类不改玩法**：`TMouvementHandlerHelicopterDescriptor.RotorArea`、`TAirplanePhysicsConfiguration`、`TTurret*Descriptor` 与本类无引用边。

**EXE 字段归属（本轮 PE 重扫）**：类名块 `0x15D6F98` 紧跟的唯一属性名是 `RotorPack`（`0x15D6FB4`）；`OperatorId` 位于 `TAbstractCosmeticMvtOperatorDesc` 名称块（`0x1631574/0x1631598`）。也就是说 NDF 面上 2 个属性，**本类实际只声明 RotorPack，OperatorId 是继承字段**。

## 4. 引用图与对账

### 4.1 引用图

- **出边**：`RotorPack` 5 条 → 5 个不同 `TGfxDescriptorRotorPack`；pack `ListeRotor` 10 条 → 10 个 `TGfxDescriptorRotor`。其余 **0 条 ObjectReference 出边**（OperatorId 是字符串不是引用）。每个 pack 恰 1 入边、每个 rotor 恰 1 入边。
- **入边**：唯一类 `TDepictionTemplate.Operators`——263 条 → 5 对象 → 263 模板（每模板恰 1 个本类）；无其它类/字段入边。按算子 62 / 177 / 8 / 15 / 1；下标 2=159、3=103、4=1。
- **模板→单位全链**：263 模板各自（除孤儿）← 1 个 `TTimelyReceiverFactoryCarrier.DepictionTemplate` ← 1 个 `TApparenceModelModuleDescriptor.Depiction` ← 1 个 `TUniteAuSolDescriptor.Modules`（map 键 `ApparenceModel`）。得到 263 个 carrier（除 #114917）、262 个模块/单位，每模板恰 1 单位。
- **单位对账**：262 = 全部带 `Modules['HeliApparence']` 的 `TUniteAuSolDescriptor`（262/262），全库 `TUniteAuSolDescriptor` 共 2,204 个。`ApparenceModel.Depiction` 是 262 个单位各自独有的 carrier/template。
- **其它计数**：模板 263/5,175（5.1%）；Operators 项 263/14,168（1.86%）；operator 对象 5/196（2.55%）；单位 262/2,204（11.9%）。

### 4.2 `'Rotors'` 字符串与 `OperatorId`

- 全部对象 TableString 扫描：`'Rotors'` **仅 5 次**，就是 5 个本类 `OperatorId`。**无同名 Tag、无 `DisabledOperators` 项、无 Actions 键、无其它属性**。所以它的消费者只能在 EXE 里（推断：引擎按 `OperatorId` 识别旋翼算子/或用于 LOD 禁用）。`n.strings[19868]=='Rotors'`，对应 schema 的 sample `'19868'`。
- 另一个含 `rotor` 的字符串是无关的意大利语音频文件名（`ITA_AttackHeli_Select_…tail_rotore…ogg`）。
- `DisabledOperators` 全量 123,045 条中 `'Rotors'` **0 条**（该字段的 `Chassis` / `Tracks` / `Wheels` / `chaleur1–3` / `radar` / `fx_deplacement` 等值正对应其它 operator 的 OperatorId；仅 77,218/123,045 条能对上 OperatorId，其余是 `weapon_effet_tag*` 等物理属性名）。原版所有 LOD 都没有禁用本类。

### 4.3 Actions / FX / LOD

- 262 个有单位模板都含 `['FX_Helice_1']` 与 `['FX_Helice_2']` 两个 Actions 键；对应 rotor 的 `BlurActionId` 各为 `['FX_Helice_1']` / `['FX_Helice_2']`。262/262 的 FX 目标 `SousMobile` = `Bloc_Moteur_1/2`（见 TGfxDescriptorRotor 深档）。
- 孤儿 #114918 没有这两个键（16 条 Actions 无 FX_Helice），其 rotor 的 `BlurActionId` 失配；不要照抄。
- 全库的 `TDepictionDescriptor.DisabledOperators` 从未出现 `'Rotors'`。原版所有 LOD 都启用旋翼算子（低 LOD 若没有对应骨会怎样，未测）。

### 4.4 T-34 / 别误认

- `Unit_T34_85M #19914` 引用 BFS 295 个对象：**0 个**本类 / `TGfxDescriptorRotorPack` / `TGfxDescriptorRotor`；模板 `#53658` 的 8 个 Operators（`58991, 59082, 58993, 59334, 59083, 59042, 58997, 59203`）无本类；无 `HeliApparence`。T-34 不能用。
- 别和 `THeliApparenceModuleDescriptor #30805`（单对象、262 引用、无旋翼参数）、`TMouvementHandlerHelicopterDescriptor.RotorArea`（气动面积）、`TViewVariantDescriptor`（只有 RenderLayerName）混。
- 同基类入口的对比：`TCosmeticChassisPortingDesc`（4 个，`ChassisDescriptor` + OperatorId）也是「OperatorId + 一个专用描述符指针」的包装；`TCosmeticTurretOperatorDesc`（106）、`TCosmeticHingeOperatorDesc`（10）等则直接带自己的一堆骨骼/角度字段。本类的特点是只管转子包入口。

### 4.5 EXE 静态（本轮重扫，只读）

- **RTTI / vtable**：`TCosmeticRotorPortingDesc@Eugen@@` VA `0x1F157D8`（TDR `0x1F157D0`），COL `0x1BDEF7C`，vtable COL 槽 `0x19D7B44`，13 个方法：`E11440, 149A260, E14910, 557690, 55AB50, 55AC80, 530B30, 55D190, 55D5D0, 563B90, E136D0, 501EA0, E13B20`。
- **运行时类**：`TCosmeticRotorPorting@Eugen@@` VA `0x1F15808`（TDR `0x1F15800`），COL `0x1BDEFE0`，vtable `0x19D7B7C`，6 个方法：`E113C0, E143D0, 4D7EA0, E11AF0, 5C6100, E12AE0`。slot1=`0xE143D0`（骨名→索引），slot3=`0xE11AF0`（旋转更新，RPM→rad/s 用 2π/60，见 TGfxDescriptorRotor 深档）。
- **RotorPack 运行时读点（2026-12-22 lead 回填）**：本类 vtable（`0x19D7B44`，13 方法）中的 `0xE136D0`——alloc 0x28 建 `TCosmeticRotorPorting`（vtable `0x19D7B80`）；`[runtime+4]=[desc+0xc]`（OperatorId）；`ecx=[desc+0x10]`（RotorPack）；`eax=[ecx+0x34]`（evector 数据指针）、`edi=[ecx+0x38]`（项数）；按 `edi` 分配 `0x14×edi` 字节的 runtime item 数组（`runtime+0x10` 数据、`+0x14` 计数），逐项 `[copy]=[pack_array+idx*4]`（`item[0]=TGfxDescriptorRotor*`，`item[0xc]=0`，`word item[0x10]=0`）；`[runtime+0x18]=pack`。之后 `0xE143D0` 解骨、`0xE11AF0` 旋转只读复制后的数组；`0xE12AE0` 读 rotor+0x44 `BlurActionId` 按 `item+0x10/+0x11` 切模糊。**→ ListeRotor 项数 n 决定旋翼通道数，不是写死 2**；确切调用时点/频率未测（推测每次创建运行时算子调用一次）。
- **继承链**（COL→CHD 解出）：`TCosmeticRotorPortingDesc → TAbstractCosmeticMvtOperatorDesc → TBaseClass@RTTI → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。运行时：`TCosmeticRotorPorting → TAbstractCosmeticMvtOperator`。同基类还有 Turret / Hinge / SkeletalAnimation / SetToPose / MovementSound / LaunchAction / Wheels / CaterpillarTrack / ChassisPorting 等。
- **属性**：本类只声明 `RotorPack`（偏移 +0x10，属性类型 `refptr<TGfxDescriptorRotorPack>`，`TPropertyFastAndDumbReadWriteField`，注册存根 `0xE147E0`，由类注册函数 `0xE14540` 调 `0x56D3C0` 登记到 `[0x2052584]`）。`OperatorId` 在基类 `TAbstractCosmeticMvtOperatorDesc`：偏移 +0x0C、String helper `0x9A4E70`、存根 `0x14972F0`。
- 注：`0xE11440` 等 vtable 方法的具体语义未逐个解析；本轮只为类/字段/运行时定位做了 RTTI + 注册函数 + vtable 扫描，旋转数学沿用并复核了 TGfxDescriptorRotor 深档。

## 5. 典型样本

### 5.1 `Unit_A109_CM_ITOW_ITA #20295`（#74518 组，62 架）

```text
Unit_A109_CM_ITOW_ITA #20295
 ├─ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #30797
 │    → Depiction → TTimelyReceiverFactoryCarrier #43698
 │    → DepictionTemplate → TDepictionTemplate #55619
 │         Selector #58999 (TWreckageAndLodSelector)
 │         DepictionAlternatives: #74511..#74516 (high/mid/low/wrecked×3)
 │         Operators[0] #58991 SetToPose
 │         Operators[1] #74517 MovementSound
 │         Operators[2] #74518 TCosmeticRotorPortingDesc  OperatorId='Rotors'
 │              └─ RotorPack #89824 → ListeRotor [ #100161 (−242), #100162 (968) ]
 │         Actions: ['FX_Helice_1']→#74521, ['FX_Helice_2']→#74522
 └─ Modules['HeliApparence'] → THeliApparenceModuleDescriptor #30805（全库共享单对象）
```

- A109 的 low LOD `#74513` 的 `DisabledOperators` 已含 `Chassis/Tracks/Wheels/chaleur1–3` 等 14 项，但**不含** `'Rotors'`；mid `#74512` 有 10 项。高/中/低三档的 MeshDescriptor 是 `#89820/#89822/#89823`。

### 5.2 #74534 组（176 架）与 #55675 特例

```text
Unit_AH1_Cobra #20304 → ApparenceModel #30883 → carrier #43782 → template #55669
    Operators[3] #74534 → pack #89837 → #100172 (242) / #100173 (968)

Unit_AH1_Cobra_Sidewinder #20305 → ApparenceModel #30889 → carrier #43788 → template #55675
    Operators = [ #74641 Hinge(tourelle1), #74642 Hinge(tourelle1axe), #74643 Hinge(tourelle3),
                  #74517 MovementSound, #74534 RotorPorting ]   ← rotor 在 [4]，无 SetToPose
```

- 全库 263 个含本类的模板中，唯一 `Operators[0]` 不是 SetToPose 的就是 `#55675`（3 个 hinge 打头）；它是唯一 rotor 下标 4 的模板（下标 4 总共 1 个）。

### 5.3 另外三组

- `Unit_AH64_Apache #20315 → ApparenceModel #30953 → carrier #43852 → template #55739 → Operators[3] #74560 → pack #89851 → #100181 (−242) / #100182 (968)`。
- `Unit_CH47_Chinook #20358 → ApparenceModel #31213 → carrier #44110 → template #55921 → Operators[3] #75132 → pack #90191 → #100338 (242) / #100339 (−242)`（串列双旋翼）。
- `Unit_MI28A_Havoc #20420 → ApparenceModel #31561 → carrier #44458 → template #56192 → Operators[3] #75770 → pack #90563 → #100483 (242) / #100484 (968)`（#75770 的唯一单位，私有）。

### 5.4 孤儿链

`TTimelyReceiverFactoryCarrier #114917`（0 入边）→ `TDepictionTemplate #114918` → Operators `[#58991, #74559, #74517, #74534]`（rotor 在 [3]）→ pack #89837 → #100172/#100173；`DepictionAlternatives=[#114919]`；16 条 Actions 无 FX_Helice_1/2。没有任何单位能到达它。

### 5.5 社区 WSD / rd_mod FPV 先例（不是原版）

- `archive/research/rd_mod-src/.../fpv/build_data.py` L333–345：clone `#100161` ×4（`NbBlade=3`、`RotationAxis=[0,0,1]`、`RotationSpeed=±1200` 交替、`BladesBoneName=FPV_Rotor_i`、`RotorBoneName=FPV_Motor_i`、`BlurActionId=[]`）→ clone pack `#89824` 改 `ListeRotor` 4 项 → clone operator `#74518`，`RotorPack` 指新 pack（**OperatorId 仍 'Rotors'**）→ 只让 FPV 私有模板指向它，并恢复 `HeliApparence #30805`。EXE 的 0xE136D0 已证实按 ListeRotor 项数 n 建数组（4 项结构上成立）。
- `verify_data.py` L112–120 断言 `quad-rotor-operator.RotorPack == quad-rotor-pack`、`ListeRotor` 4 项；`fpv.md` L409 明确「四个旋翼……持续匀速转动仍由用户验收」。所以它是**静态回读通过、未实机验收**的先例。

## 6. 怎么用 / 怎么改

1. **找入口**：`/unit` 面包屑：单位 → Modules['ApparenceModel'] → Depiction → carrier → TDepictionTemplate → Operators[i] → 本类 → RotorPack → pack → rotor。按 `OperatorId='Rotors'` / 类找，不按下标（2/3/4）。T-34 没有，拿 A109 / AH-1 / Apache / CH-47 / Mi-28A 当样本。
2. **只改一架（推荐完整 clone 链）**：clone 本类 operator（保持 `OperatorId='Rotors'`）→ clone `RotorPack` → clone 2 个 `TGfxDescriptorRotor` → 改转子的 `RotationSpeed` 等（见 TGfxDescriptorRotor 深档）→ 新 operator.RotorPack 指新 pack → 回接 `TDepictionTemplate.Operators[i]`。示例 A109 的 `#55619.Operators[2]`。
3. **只换包**：clone operator，把 `RotorPack` 指向另一 pack（建议先 clone 目标 pack）；不要直接改共享 operator。若只是把 A109 指向 `#89837` 这样的只读借用，会把速度对从 (−242,968) 变成 (242,968)（RP-T3）。
4. **从零新增旋翼**：rd_mod FPV 模式（4 个 rotor + pack + operator），或用单 operator + 多个 rotor（EXE 0xE136D0 已确认按 ListeRotor 项数 n 建数组；原版每个 pack 都是 2 项，n 不写死 2；4 项仅静态回读）。OperatorId 照填 `'Rotors'`；记得 template.Actions 的 FX_Helice 键（或 BlurActionId=[]）与 `HeliApparence`。
5. **不用改的东西**：玩法数据（速度/机动/RotorArea/炮塔/伤害）。`DisabledOperators` 想关旋翼时 `'Rotors'` 无原版先例，仅实验（RP-T4）。
6. **校验**：① 每模板恰 1 个本类（改前/改后一致）；② 原共享 operator 的入度不变（如 #74518 仍 62）；③ 新 operator.OperatorId 仍 `'Rotors'`；④ 转子 6 字段改后与 Actions 的 FX 键/SousMobile 对得上；⑤ 若改完旋翼不动，先查 pack/rotor 是否真的接到新 operator 上；⑥ 改完重新载入/重进遭遇战：0xE136D0 只在创建运行时算子时把 ListeRotor 复制成 item 数组（推测一次），之后旋转只读副本。

## 7. 主要坑（完整 20 条见 JSON `pitfalls`）

- **共享最重**：`#74534` 177 模板/176 架、`#74518` 62、`#75132` 15、`#74560` 8；仅 `#75770` 私有（Mi-28A）。改前 clone。
- **只 clone operator 不够**：pack 虽只 1 入边，但改原 pack 仍会改同组；要 operator→pack→rotor 三层 clone 并逐级改指。
- **263 模板 ≠ 262 单位**：多出的 1 个是孤儿模板 #114918（carrier #114917 无入边）；#74534 的 177 = 176+1。不要照抄孤儿（它缺 FX_Helice 键）。
- **`OperatorId` 不唯一**：5 个全是 `'Rotors'`，不要当 dict 键、不要去重；所有 5 个 top=False、无 ClassNameForDebug，名字 `find()` 找不到。
- **下标会骗人**：2=159、3=103、4=1；262/263 的 `[0]` 是 SetToPose #58991，唯一例外 AH-1 Cobra Sidewinder #55675（3 个 hinge 打头，rotor 在 [4]）。
- **本类无转速字段**：`RotationSpeed` / 轴 / 骨名全在 TGfxDescriptorRotor；改转子看它的深档（RPM，2π/60，负号=方向）。
- **OperatorId 是继承字段**：本类自己只声明 RotorPack（EXE 类名块后只有 RotorPack）。NDF 上看到 2 个属性不代表两个都在本类声明。
- **`'Rotors'` 无 NDF 侧消费者**：无同名 Tag / Actions 键 / DisabledOperators；改名效果未知（RP-T2），DisabledOperators 加 `'Rotors'` 效果也未知（RP-T4）。
- **DisabledOperators 原版 0 例**；262/262 个直升机模板所有 LOD 都不断言禁用本类。
- **THeliApparence 与旋翼算子互不引用**：262/262 同时有 `Modules['HeliApparence']`（#30805 单对象）和主外观链的 rotor operator；缺 HeliApparence 是否停转未知（RP-T5）。
- **Actions 键必须同名**：262 个正常模板都有 `FX_Helice_1/2`；孤儿 #114918 没有。`BlurActionId` 是字符串键不是引用；改 RotorBoneName 要同步 `SousMobile`（rotor 层约束，本类不会自动同步）。
- **速度对不等于主/尾**：`#75132` 的 15 架串列双旋翼是 (242,−242)，两个都是主旋翼；只有其它组 slot1 是尾桨。
- **数值相同 ≠ 对象相同**：#75770 与 #74534 同为 (242,968)；#74518 与 #74560 同为 (−242,968)。
- **不是玩法字段**：别用它改机动/极速/RotorArea/伤害；也不要拿它给固定翼加旋翼（原版 0 例）。
- **ListeRotor 项数不是硬编码 2**：0xE136D0 按 pack+0x38 的 n 分配 n×0x14 字节（item[0]=rotor）→ n 决定旋翼通道数；原版 5 包都是 n=2，FPV n=4 仅静态回读；n=0/1/3+ 的实机行为/上限未测。0xE136D0 只在创建运行时算子时读一次（推测），改 NDF 后需重新载入。
- **rd_mod FPV 四轴** 是单 operator + 4 项 ListeRotor，`BlurActionId=[]`；EXE 0xE136D0 已证实 4 项结构成立，但静态回读通过、**游戏内旋转未验收**（fpv.md L409）。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| ID | 改法（一次只动一处；先 clone，模板指过去） | 预期 / 判读 |
|---|---|---|
| **RP-T1** | A109 `#20295`/模板 `#55619`：clone `#74518`→C、clone `#89824`→P、clone `#100161/#100162` 放 P.ListeRotor；新 rotor0 `RotationSpeed` −242→0；C.RotorPack=P；`#55619.Operators[2]`→C（改后重新载入/重进遭遇战）。静态回读 `#74518` 入度 | 只有该 A109 主旋翼停、尾 968 仍转；其余 61 架 #74518 组不受影响，原 #74518 入度仍 62 → 证实共享面在 operator 与逐层 clone 是正确改法 |
| **RP-T2** | clone `#74518`→C，只改 `C.OperatorId 'Rotors'→'RotorsX'`（RotorPack 仍 #89824）；`#55619.Operators[2]`→C | 若停转/模糊盘消失 → 引擎按 OperatorId 字符串绑定；若照常转 → OperatorId 只是标识、按类驱动 |
| **RP-T3** | clone `#74518`→C1，只改 `C1.RotorPack` 指 `#89837`（#74534 组 242/968 包，只读）；`#55619.Operators[2]`→C1 | 主旋翼 −242 变 +242（与 AH-1 Cobra 同向）、尾 968 不变 → RotorPack 活指针；若不变 → 0xE136D0 初始化时已把 ListeRotor 复制进 item 数组，改 NDF 后需重载 |
| **RP-T4** | 在 `#55619` 的 `TDepictionDescriptor`（#74511–#74516）中 clone 一个 mid/low（如 #74513），`DisabledOperators` 追加 `'Rotors'`，相应改 Selector/DepictionAlternatives（只动一个 LOD）；进游戏切 LOD | 只有该 LOD 旋翼停转/模糊盘消失、high 正常 → DisabledOperators 可按 OperatorId 禁算子（原版 0 例）；若无效 → 该字段不认/本类不可禁 |
| **RP-T5** | clone 一架直升机整单位链（如 `#20295`），只从新 `Modules` 删掉 HeliApparence 项，保留 ApparenceModel 链与 `Operators[2]=#74518`；进游戏看悬停/移动 | 仍转 → 旋翼 operator 不依赖 THeliApparence；停转 → HeliApparenceController 是启用/驱动者（THeliApparence 深档 L66 的推测） |
| **RP-T6** | ListeRotor 项数=旋翼通道（单 operator）：clone `#74518`→C；clone pack `#89824`→P2；clone `#100161` 四份（照 FPV：NbBlade=3、±1200 交替、RotationAxis=[0,0,1]、FPV_Rotor_1..4 / FPV_Motor_1..4、BlurActionId=[]）放入 P2.ListeRotor 4 项；C.RotorPack=P2；`#55619.Operators[2]`→C（仍 1 个 operator）。改后重新载入/进遭遇战看 4 个旋翼 | 4 个旋翼都转 → 实机确认 0xE136D0 按 ListeRotor 项数建通道（不写死 2）；只转前 2 个/崩溃 → 渲染/骨骼层有隐藏上限。FPV 4 项仅静态回读（fpv.md L409 未验收） |
| **RP-T7** | 同模板多个 Rotor operator：clone `#74518`→C2（RotorPack 仍 #89824），clone TDepictionTemplate #55619 成 T2，使 Operators 同时含原 `#74518` 与 C2（都 'Rotors'）；再试仅留 C2、同一 `#74518` 追加两次 | 两个都驱动 → 可用多个 operator 拼多旋翼（与 RP-T6 的单 operator+n 项对照）；只有一个生效/冲突/崩溃 → 每模板只保留 1 个 'Rotors'（原版 263/263） |

## 9. 未确认项（11 条完整见 JSON `open_questions`）

1. **`OperatorId` 的精确消费者**：全库除 5 个字段外没有任何 `'Rotors'` 字符串（无 Tag / DisabledOperators / Actions 键 / 其它属性）；是硬编码、查表还是仅标识？改名是否停转（RP-T2）？
2. **`RotorPack` 的运行时读点（已定位）**：本类 vtable 的 `0xE136D0` 读 `desc+0x10`→pack 的 `+0x34/+0x38`，按 `ListeRotor` 项数 n 分配并复制成 runtime item 数组（item[0]=rotor；runtime+0x18=pack）；0xE143D0 解骨、0xE11AF0 旋转只读复制后的数组、不再每帧读 pack。**确切调用时点/频率未测**（推测创建运行时算子时调用一次）；改 ListeRotor 后是否需重载/能否热更新未知（RP-T3）。
3. **`DisabledOperators` 能否按 `'Rotors'` 禁本类**：全库 0 例；该字段许多值正是其它 operator 的 OperatorId（但只有 77,218/123,045 条能对上），所以只是推断。需 RP-T4。
4. **THeliApparence 是否必需**：262/262 同时有；缺它时旋翼是否停转未知（RP-T5）。THeliApparence 深档自己也标「推测」。
5. **同模板能否有 2 个 `'Rotors'` operator / 同一 operator 被放两次**：原版 263/263 恰 1 个；多个行为未测（RP-T7）。
6. **`RotorPack` 缺省 / 空引用、`ListeRotor` 为空/1 项/3+ 项** 的行为：原版恒 5 包 × 2 项；FPV 4 项仅静态回读。EXE 0xE136D0 已证明按项数 n 动态分配（n×0x14），没看到硬编码 2 或上下限；但 n=0/1/3+ 的渲染/骨骼行为与性能未实测（RP-T6）。
7. **runtime+0x18 保存的 pack 指针用途**：0xE136D0 把 RotorPack 另存到 `runtime+0x18`；0xE143D0/0xE11AF0/0xE12AE0 的可见路径没有消费它——是保引用防悬空、还是留给 blur/重建用，未知。
8. **孤儿模板 #114918 的来源**：carrier #114917 无入边、模板 4 operators（含 #74534）、1 alt、16 Actions 无 FX_Helice；为何引用 #74534 却缺 FX 键未知（开发遗留/未完成资产）。
9. **三种速度分组 / #75770 为何单独复制 Mi-28A 链**（与 #74534 数值相同）；是否按模型朝向选符号，未知。
10. **NDF/编辑器层**：继承字段 OperatorId 在 clone 后能否照常改写？`core/unit_editor.py` 的 clone-module 是否覆盖这种非模块 operator 对象？（/unit 对象页/NDF 层要手工 clone，未验证。）
11. **低 LOD 缺旋翼骨** 时是否自动不显示/不报错（`DisabledOperators` 原版全是英文名）；未知。

## 10. 来源与复核

- **数据**：`data/reports/schema_reference.json` → `TCosmeticRotorPortingDesc`（objects=5；`OperatorId`/`RotorPack` 5/5）、`TGfxDescriptorRotorPack`（5；`ListeRotor` 5/5，List[2]）、`TGfxDescriptorRotor`（10；6 属性 10/10）。`data/ndf/everything.ndfbin` 只读全量：126,019 对象 / 375 类；5 对象、263 入边、263 模板 / 262 单位（+1 孤儿）、5 pack / 10 rotor、下标分布 159/103/1、字符串 `'Rotors'` 5 次、DisabledOperators 0 次、T-34 BFS 0 次。
- **深档交叉**：`TGfxDescriptorRotorPack.{json,md}`（5 pack；唯一 ListeRotor；**0xE136D0 读点来自其 exe_evidence[4]**）；`TGfxDescriptorRotor.{json,md}`（10 rotor；3 种速度；0xE11AF0 / 0xE143D0；BlurActionId/parPaleCount；模板分布 62/177/8/15/1；孤儿）；`THeliApparenceModuleDescriptor.md` L25 / L42–43 / L66 / L126–142 / L150 / L157 / L168 / L170 / L179（5 operator → 263 模板 / 262 单位）；`TDepictionTemplate.md` L122–128（Operators 14,168 项；196 对象；16 类；RotorPorting 263）；`TCosmeticHingeOperatorDesc.md` L168–176（AH-1 Sidewinder #55675 Operators[4]=#74534）；`TCosmeticTurretOperatorDesc`（OperatorId/DisabledOperators 的关系）。
- **浅层/语法**：`docs/modules/03-visual.md` L7–11、L92–128；`00-overview.md` L55、L60；`UNIT_SCHEMA.md` L431（5 / 2 / OperatorId,RotorPack）、L432（5 / 1 / ListeRotor）、L405（10 / 6）；`NDF_DATA_GRAMMAR.md` §1/§5；`UNIT_AUTHORING_GUIDE.md` §3.7/§4。
- **社区（archive）**：`rd_mod-src/development/docs/DATA_MODEL.md` L266–273（`TCosmeticRotorPortingDesc + TGfxDescriptorRotor`、−242/968 rpm、`Helice_LS_1` 硬约束）；`fpv.md` L139–141、L409；`build_data.py` L333–345；`verify_data.py` L112–120；`fpv/README.md` L3；`WGRD-Mod-Toolkit-src/.../parameters/visuals.md`（查过：只有 Models/LODs/Animation，Rotor/OperatorId/RotorPorting **0 命中**）。
- **EXE 静态**：`WarGame3.exe`（D:/Program Files/Epic Games/WargameRedDragon/，30,103,040 B）只读 → RTTI/COL/vtable 重扫、继承链、属性注册存根（0xE147E0 / 0x14972F0）、类名/属性名块（0x15D6F98 / 0x15D6FB4 / 0x1631598）；见 §4.5 与 JSON `evidence`；**0xE136D0 读点**=2026-12-22 lead 回填 / TGfxDescriptorRotorPack 深档 exe_evidence[4]。`re_rtti.txt` L9784–9787、L9799–9800、L9805。
- **web_search 2026-12-21**：`TCosmeticRotorPortingDesc`、`TGfxDescriptorRotorPack`、`OperatorId Rotors`、`wgrd-cons-tools cosmetic operator RotorPortant` —— 无公开 schema/教程（只返回泛泛的 Red Dragon 工具页面与无关结果）。
- **实验**：7 条全 `not_run`（§8 / JSON `tests`）；本档案没改 NDF、没启动游戏。JSON 的 `lead_followup` 记录 2026-12-22 本轮回填。
- **可复算**：`%TEMP%` 只读脚本（未写入仓库）：对象表、入边/出边、模板→单位链、字符串扫描、DisabledOperators 扫描、T-34 BFS、EXE RTTI/vtable 扫描（含 0xE136D0 读点）。关键数：5 对象 / 263 入边 / 263 模板 / 262 单位 / 5 pack / 10 rotor / 下标 159+103+1 / 字符串 'Rotors' 5 / DisabledOperators 'Rotors' 0。
