# TCosmeticWheelsOperatorDesc — 外观·车轮动作操作符描述（Wheels：轮式载具的轮轴滚动 / 轮骨自转算子）

> **状态**：`needs_test`（数据 + EXE 全部只读静态；**9 条 tests 全 `not_run`**） · **置信度**：确定（结构/字段/引用拓扑/静态代码） · **作者**：`deep-wheelsop` · **更新**：2026-12-22
> **1 实例**：`#58996` · **被 487 个模板 / 487 个单位引用**
> 机读版：[TCosmeticWheelsOperatorDesc.json](../../../data/modules/deep/TCosmeticWheelsOperatorDesc.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json`；EXE 只读静态（capstone）。**未启动游戏、未改 NDF。**

## 0. 一句话

**`TCosmeticWheelsOperatorDesc` 是 `TDepictionTemplate.Operators` 里的「Wheels」外观算子：全库唯一对象 `#58996`，唯一属性 `OperatorId='Wheels'`，没有任何半径 / 轮轴 / 骨骼名 / 速度参数；被 487 个轮式（含 4 个半履带/混合式）模板各引用 1 次，对应 487 个地面单位；原版只在 high LOD 启用。** 引擎端 desc 槽 10（`0xE17050`）按 mesh 缓存构造 `0x1C` 字节的运行时 `TCosmeticWheelsOperator`，按固定骨名表找轮骨（`Roue_D*` / `Roue_G*` 等）并逐帧累计旋转角（2π 取模）——静态判读为**轮骨自转**，不是履带贴图滚动。

| 口径 | 数值 |
|---|---:|
| 对象 | **1**（`#58996`；class_id 161；top=True） |
| 声明属性 / 填充 | **1**：`OperatorId` TableString，1/1 = `'Wheels'`（字符串表 index 19805） |
| 属性值总数 | 1 |
| 入边 | **487**（全部来自 `TDepictionTemplate.Operators`，487 个不同模板，每模板恰 1 次） |
| 模板 / carrier / ApparenceModel / 单位 | **487 / 487 / 487 / 487**，全 1:1 |
| 出边 | **0** ObjectReference（只有 TableString） |
| 覆盖率 | 487/5,175 模板=9.41%；487/2,606 含 Operators 模板=18.69%；487/14,168 项=3.44%；1/196 operator 对象=0.51%；487/2,204 单位=22.10% |
| 共享 | `#58996` 一个对象 487 模板 / 487 单位；另有 4 个 LOD descriptor 被 4 个模板共享 |
| 下标 | Operators[3]=115、[4]=313、[5]=54、[6]=1、[7]=4（**不能写死**） |
| LOD | high 487/487 不禁用；486 个 6-LOD 模板的 mid/low/wrecked* 全禁 `'Wheels'`（2,430 档）；唯一例外 HEMTT_E3 只有 1 个 high |

## 1. 它做什么 / 引擎何时用它

1. **不是单位 `Modules` 模块，也不是 Controller**：它是 `TDepictionTemplate.Operators`（`List<ObjectReference>`）的列表项。入口链固定：
   `TUniteAuSolDescriptor.Modules['ApparenceModel']`（487/487 都在 `Modules[10]`，key=`ApparenceModel`）→ `TApparenceModelModuleDescriptor.Depiction` → `TTimelyReceiverFactoryCarrier.DepictionTemplate` → `TDepictionTemplate.Operators[i]` → 本类。
2. **全库 1 个对象 `#58996`**（class_id 161、top=True、无 ClassNameForDebug）：只声明 1 个属性 `OperatorId`，唯一值 `'Wheels'`（TableString，index 19805）。**0 条 ObjectReference 出边**；没有半径、轮轴、骨骼名、速度、角度等字段——这些在 NDF 层全都不存在，全部硬编码在引擎里。**「轮半径/轴/骨骼」都以 schema 为准：本类没有任何这样的属性。**
3. **覆盖**：487 条入边全部来自 `TDepictionTemplate.Operators`，来自 487 个不同模板，每模板恰 1 次。模板内下标 3=115、4=313、5=54、6=1、7=4（不固定）；Operators 长度 6:104、7:211、8:42、9:102、10:28。487 模板 ↔ 487 `TTimelyReceiverFactoryCarrier` ↔ 487 `TApparenceModelModuleDescriptor` ↔ 487 `TUniteAuSolDescriptor` 全 1:1；无共享模板/单位（对模板、carrier、module 分别递归扫全部入边，只有上一级这一个来源）。
4. **范围**：UnitMovingType 2（重轮）49/49、3（轻轮）293/293 **全覆盖**；7（两栖轮）141/143，缺 2 个（`Unit_Barge_OTAN #20259`、`Unit_ProtoBatal_OTAN #20281`，它们带 Tracks 无 Wheels）；5（履带）4/516——正好是 `Unit_OT_810 #19597`、`Unit_OT_810_APC #19598`、`Unit_OT_M5_Internacional #19599`、`Unit_Zachlam #20203` 这 4 个同时带 Tracks+Wheels 的半履带/混合车。MT1 步兵 / MT6 空中 / MT8 两栖履带 / MT9 舰艇 0 个。487 单位 Category：1=190、2=124、3=43、5=58、6=72；23 国（SA 39、URSS 38、RDA 31、YUG 28、FR 26、US 26、TCH/POL/FIN 各 25 …）。
5. **LOD**：486 个模板用共享 `TWreckageAndLodSelector #58999`（6 个替代档）；1 个例外 `Unit_HEMTT_E3 #113400` / 模板 `#113414` 用 `TDebugDepictionSelector #18562`，只有 1 个 high 档 `#113415`。high 档 487/487 **不写** `DisabledOperators` 字段；486 个模板的 mid/low/wreckedhigh/wreckedmid/wreckedlow 共 **2,430 档（486×5）全部写 `'Wheels'`**。原版只在近景 high LOD 让车轮转。
6. **引擎（EXE 静态）**：RTTI 有运行时 `TCosmeticWheelsOperator`（vtable `0x19D7EC4`，6 槽）与描述符 `TCosmeticWheelsOperatorDesc`（vtable `0x19D7EE0`，13 槽）；desc 槽 10（`0xE17050`）按 mesh 查缓存/建 `0x1C` 字节 runtime；builder `0xE154B0` 从固定骨名 token 表（3×10）与网格 bbox 建每骨 0x20 字节条目；runtime 槽 1 解析骨 token、槽 3 是每帧 update；槽 4 是空实现。**静态判读：驱动 Roue_* 轮骨自转**。详见 §4。
7. **不负责**：速度/加速度/转向（`TMouvementHandler*`）、悬挂姿态（`TCosmeticChassisPortingDesc`→`TGfxDescriptorChassis`）、履带贴图滚动（`TCosmeticCaterpillarTrackOperatorDesc`，`'Tracks'`，EXE 里是 `Chenille_Vscroll`）、雷达（`TCosmeticMvtCarouselOperatorDesc`，`'radar'`）、炮塔/铰链/骨架动画等。NDF 无任何 gameplay 字段指向本类；没有名为 `'Wheels'` 的 Actions 键 / Tag。
8. **T-34 没有 Wheels**：`Unit_T34_85M #19914` 的模板 `#53658` 8 个算子中没有 `#58996`（见 §5.2）。`docs/T34_SUSPENSION_ANALYSIS.md` §1 把它列进 T-34 是旧版本混淆；该文 §2 的 `Roue_*` 骨名仍是有效的引擎线索。

## 2. 全量实例图景

### 2.1 唯一实例 `#58996`

| 属性 | 类型 | 值 | 填充 |
|---|---|---|---:|
| `OperatorId` | TableString | `'Wheels'`（字符串表 index **19805**） | 1/1 |

- schema_reference：`objects=1`、`props=[OperatorId, TableString, used=1, total=1, fill=1.0, samples=['19805']]`；samples 是 **STRG 下标**，不是字面值。
- 对象 top=True、无 `ClassNameForDebug`；class 声明就只有 `OperatorId`（PROP 994）。
- 0 条 ObjectReference 出边。全库称 `'Wheels'` 的字符串只有 1 个（index 19805），紧挨 19804=`'Tracks'`。

### 2.2 下标、长度、共现（按类或 OperatorId 找，不要写死）

- Operators 下标：**3 = 115，4 = 313，5 = 54，6 = 1，7 = 4**。
- Operators 长度：**6 = 104，7 = 211，8 = 42，9 = 102，10 = 28**；11 种不同的 operator 类集合签名。
- 同模板共现（模板数 / 项数）：`ChassisPorting` 487/487、`StateDBWriter` 487/487、`SetToPose` 487/487、`MovementFX` 487/**627**、`MovementSound` 486/486、`Turret` 372/**428**、`PointCloud` 136/136、`MvtCarousel` 6/6（模板 49322、47758、54681、54936、52925、52929）、`CaterpillarTrack` 4/4。
- 487 个模板里唯一缺 `MovementSound` 的是 `Unit_Strop_2 #19900` / `template #53586`（7 个算子，Wheels 在 [5]）。唯一下标 6 的是 `Unit_M325_Patrol #19408` / `#51172`（3 个 Turret，Wheels 在 [6]）。

### 2.3 单位覆盖与例外

| UnitMovingType | 全库 | 带 Wheels | 覆盖率 | 备注 |
|---|---:|---:|---:|---|
| 1 | 372 | 0 | 0/372 | 步兵 |
| 2 | 49 | 49 | 49/49 | 重轮，全部 |
| 3 | 293 | 293 | 293/293 | 轻轮，全部 |
| 5 | 516 | 4 | 4/516 | OT-810、OT-810 APC、OT-M5、Zachlam（Tracks+Wheels） |
| 6 | 541 | 0 | 0/541 | 空中 |
| 7 | 143 | 141 | 141/143 | 缺 `Unit_Barge_OTAN #20259`、`Unit_ProtoBatal_OTAN #20281` |
| 8 | 258 | 0 | 0/258 | 两栖履带 |
| 9 | 32 | 0 | 0/32 | 舰艇 |

- 组合 `Category`：1=190、2=124、3=43、5=58、6=72（字段是遗留分类编号，不映射角色）；23 国，最高 SA 39 / URSS 38 / RDA 31。
- **例外意义**：4 个 MT5 是同时带 Tracks+Wheels 的混合车；2 个 MT7 反而带 Tracks 没 Wheels。按 UnitMovingType 批量套规则时务必单列这 6 个。

### 2.4 LOD 启用矩阵（487 模板）

| SelectorId | 替代档数（含 Wheels 的） | DisabledOperators 字段 | 名单长度 |
|---|---:|---|---|
| high | 487 / **0** | 全部 487 不写该字段 | — |
| mid | 486 / 486 | 486 个都有 | 11（486） |
| low | 486 / 486 | 486 个都有 | 14:433、16:47、18:6 |
| wreckedhigh | 486 / 486 | 486 个都有 | 14（486） |
| wreckedmid | 486 / 486 | 486 个都有 | 14（486） |
| wreckedlow | 486 / 486 | 486 个都有 | 14:433、16:47、18:6 |

- 合计替代档 **2,917**（486×6 + 1 TDebug）；含 `'Wheels'` 禁用 **2,430**（486×5）；high 0。
- 486 个用 `TWreckageAndLodSelector #58999`；1 个（`Unit_HEMTT_E3 #113400` / `template #113414`）用 `TDebugDepictionSelector #18562`，只有 `high` 一个档 `#113415`（无 DisabledOperators 字段）。
- **共享 LOD descriptor**（4 个模板共用）：`#68078` mid（11 名）、`#68079` low（14 名）、`#68081` wreckedmid（14 名）、`#68082` wreckedlow（14 名）；模板 `#52161` Unit_P4_Milan_2_FR #19610、`#54467` Unit_UAZ_469_Faktoria #20083、`#54475` Unit_UAZ_469_Konkurs #20085、`#54479` Unit_UAZ_469_Konkurs_M_URSS #20086。要改这些档的 DisabledOperators 先 clone。
- 所有 4 个 Tracks+Wheels 模板：`Operators[4]=#59042 Tracks`、`[7]=#58996 Wheels`（9 项，两个 `fx_deplacement`、共 9 项）；都以 MT5 计。

## 3. 字段速查（全部 1 个声明属性）

### 3.1 `OperatorId`（TableString，1/1）

| 用途 | 说明 |
|---|---|
| 值 | 唯一 `'Wheels'`（STRG index 19805）。与 `TDepictionDescriptor.DisabledOperators` 的 `'Wheels'` 配合：486 个 6-LOD 模板的 5 个非 high 档都含它。 |
| 写法 | 写字符串 `'Wheels'`，不写数字 19805。 |
| 引擎位置 | desc `+0xC`（构造器 `0xE176A0` 置 0；工厂 `0xE17050` 拷到 runtime `+4`）。 |
| 全库字符串 | `'Wheels'` 共 **9,140** 次 = 本类 OperatorId 1 + `TDepictionDescriptor.DisabledOperators` **9,139**（= 全部 9,139 个有该字段的 descriptor，各 1 次；11 个基线名之一）。**没有**同名 Actions 键 / gameplay Tag / 骨骼名字段。 |
| 同类 OperatorId | `'Tracks'`（776 模板）、`'Chassis'`（1,260）、`'fx_deplacement'` / `'fx_deplacement_Amphibious'`、`'tourelle1..14'`、`'radar'`（2 对象）、`'torso'`、`'biped'`、`'Rotors'` 等。 |
| 改名 | 必须 clone `#58996` → 改 clone.OperatorId → 替换模板引用；同时同步 5 个非 high 档 DisabledOperators 里 `'Wheels'` 的写法（否则可能低模全启用/全不匹配；机制未实测，CWO-T3）。 |

### 3.2 字符串 `'Wheels'` 的全库去向（全量重算）

| 类.字段 | 次数 |
|---|---:|
| `TCosmeticWheelsOperatorDesc.OperatorId` | 1 |
| `TDepictionDescriptor.DisabledOperators` | 9,139 |
| 其它（Actions/Tag/骨名等） | 0 |
| **合计** | **9,140** |

> 注意：`DisabledOperators` 的 9,139 = **所有**具有该字段的 TDepictionDescriptor 数量；即 `'Wheels'` 是每个 LOD 非 high 名单的 11 个基线名之一（与 `physic_impact_effect`、4 个 `weapon_effet_tag*`、`Chassis`、`Tracks`、`chaleur1..3` 一起）。**名单里有 `'Wheels'` 不能证明该模板用了本类。**

## 4. 引擎侧（EXE 静态，只读；未启动、未 patch）

EXE：`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B，imagebase `0x400000`。地址均为 VA。

### 4.1 RTTI / COL / vtable

| 类 | name VA | TD | COL | vfptr | 槽 |
|---|---:|---:|---:|---:|---:|
| `TCosmeticWheelsOperator`（runtime） | 0x1F165D8 | 0x1F165D0 | 0x1BDF8A0 | **0x19D7EC4** | 6 |
| `TCosmeticWheelsOperatorDesc` | 0x1F16604 | 0x1F165FC | 0x1BDF8EC | **0x19D7EE0** | 13 |

- runtime vtable 6 槽：`0xE15DF0, 0xE17BB0, 0x4D7EA0, 0xE164B0, 0x5C6100, 0x59DAB0`。
- desc vtable 13 槽：`0xE15E70, 0x149A260, 0xE180D0, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x55D190, 0x55D5D0, 0x563B90, 0xE17050, 0x4DE3B0, 0x9AD140`。
- 继承：runtime `TCosmeticWheelsOperator → TAbstractCosmeticMvtOperator`；desc `TCosmeticWheelsOperatorDesc → TAbstractCosmeticMvtOperatorDesc → TBaseClass@RTTI@Eugen@@ → TAbstractBaseClass@RTTI → TWeakAndRefCountableWithVirtualDestructor@RTTI → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor@RTTI`（8 基类）。
- 与 Tracks/ChassisPorting 同族（desc 槽 10 都在 `0xE170xx/0xE0F5xx`，runtime 6 槽结构相同）。

### 4.2 desc 构造器与 slot 10（per-mesh 缓存/运行时工厂）

- **构造器 `0xE176A0`**：alloc `0x18`；vtable `0x19D7EE0`；`[+0xC]=0`（OperatorId）；`[+0x10]=[+0x14]=0`（per-desc 容器）。和 Tracks desc 构造器 `0xE0FC80` 同布局。
- **slot 10 `0xE17050`**：先按 `[desc+0x10]` 容器查缓存；miss 时 alloc `0x1C` runtime + alloc `0x14` builder，调 `0xE154B0(builder, meshPtr, map)`；然后 `runtime[0]=0x19D7EC4`、`runtime[4]=[desc+0xC]`（OperatorId）、`runtime[8]=builder`；`call 0xE18170(builder+0x10)`；返回 runtime。**这就是 desc→runtime 的 lazy 工厂（每 mesh 一个 cache 项）。**
- **builder `0xE154B0`**：遍历全局名表 `[0x202E388]+0x12C / +0x140 / +0x154` 三组各 **10** 个 bone-name token（2 字节），用 `0x146DBE0` 在 mesh 的 map 里查；对命中项按 mesh bbox（`arg1[8]+0x50` 的 min/max 向量）算尺寸并向 `0x20` 字节/条的数组写入：`+0` word token、`+2` byte 标志、`+4` float（首组 0.0，后组 1.0）、`+8` π/4（`0x3F490FDB`）、`+0xC` 2π（`0x40C90FDB`）、`+0x10` 1.0、`+0x14` 10.0、`+0x18` 半尺寸、`+0x1C` 其倒数。常量 `0x194A078=0.25`、`0x194A07C=0.5`。

### 4.3 runtime 槽

| 槽 | 地址 | 静态判读 |
|---|---|---|
| 0 | 0xE15DF0 | 析构（写回基类 vtable 0x19956F0，释放 `[+0xC]`） |
| 1 | 0xE17BB0 | 逐骨 token → 骨骼索引解析（`0x146DBE0` 哈希）；循环条目数 `[+0x18]`、数组 `[+0x14]`、基础 `[+8]` |
| 2 | 0x4D7EA0 | 同族共用的基类方法 |
| 3 | **0xE164B0** | **每帧 update**：读 `[edi+0x14]` 与 `[esp+0x14]`；对 `0x1493A00(esi)` / `0x14927B0(esi)` 两个向量点积，按符号选 ±1（`[0x19407B8]` / `[0x1940818]`）；每骨 `angle += 系数 × [entry+0x1C]`，用 2π 取模后写回并 `call 0x541770` 写骨骼。→ 静态判读：车轮转角 ∝ 位移 / 轮径（半径来自 mesh bbox 的硬算，不是 NDF 字段）。 |
| 4 | **0x5C6100** | **只是 `ret 0xC` 的空实现**（与 Tracks 的 `0xE0EF90`/Chenille_Vscroll 不同） |
| 5 | 0x59DAB0 | 同族基类方法 |

- **关键区别**：Tracks 的「贴图滚动」在 runtime 槽 4（`0xE0EF90`，引用硬编码字符串 `Chenille_Vscroll`）；Wheels 的槽 4 是空实现，实际逻辑在槽 3 的骨旋转。**两不是一类。**
- **骨名**：EXE 字符串里有 `Roue_D1..D17`、`Roue_G1..G17`、`Roue_Elev_D1..D9`、`Roue_Elev_G1..G9`（`docs/T34_SUSPENSION_ANALYSIS.md` §2 同列）；`Roue_Elev_D1` 在 `0x4EE848`、`Roue_Elev_G1` 在 `0x4EE8B4` 被引用（集中名称注册）。builder 只循环 3 组×10；具体是哪 30 个名字、是否含 `Roue_Elev_*` 尚未确认（见 §9）。
- **旧崩溃记录**：`archive/shelved/docs/archive/plans/PLAN_NEWPATH.md` L116/L226–250/L422：`vfunc[10]`（`0xE17050`）→ `sub_E154B0` → `0x146DBE0`；新路径模型注入时 `TResourceMultiMaterialMesh +0x28 = NULL` → `arg2`(map)=0 → `0x146DBE0` 的 this=0 → **EIP 0x146DBE2 AV**。这是旧新路径实验的失败点，**不是正常游戏崩溃**；但自建新路径资源时要知道（同 Tracks 的那条链）。

## 5. 引用图与对账

### 5.1 出边 / 入边

- **出边**：0 条 ObjectReference；`OperatorId` 是 TableString。无子描述符（与 ChassisPorting/Rotor 不同）。
- **入边**：唯一来源 `TDepictionTemplate.Operators` 487 条 → 487 个不同模板、每模板恰 1 次；无其它类/字段（递归全扫 126,019 对象）。
- **逐级 1:1**：487 模板 ↔ 487 carrier（`DepictionTemplate`）↔ 487 `TApparenceModelModuleDescriptor`（`Depiction`）↔ 487 `TUniteAuSolDescriptor`（`Modules[10]`，key `ApparenceModel`）↔ 487 单位（全 `TUniteAuSolDescriptor`）。
- 不是引用但常共现：487 模板全部有 `ChassisPorting`、`StateDBWriter`、`SetToPose`、`MovementFX`；486 有 `MovementSound`；372 有 `Turret`；136 `PointCloud`；6 `MvtCarousel`；4 `Tracks`。

### 5.2 T-34 链（本类**不在** T-34 上；旧文档更正）

`Unit_T34_85M #19914` → `Modules['ApparenceModel'] #28611` → `Depiction #41578` → `DepictionTemplate #53658` → 8 个算子：

| i | 对象 | 类（OperatorId） |
|---:|---:|---|
| 0 | #58991 | TCosmeticSetToPoseOperatorDesc |
| 1 | #59082 | TCosmeticTurretOperatorDesc（tourelle1） |
| 2 | #58993 | TCosmeticTurretOperatorDesc（tourelle2） |
| 3 | #59334 | TCosmeticStateDBWriterOperatorDesc |
| 4 | #59083 | TCosmeticChassisPortingDesc（Chassis） |
| 5 | #59042 | TCosmeticCaterpillarTrackOperatorDesc（**Tracks**） |
| 6 | #58997 | TCosmeticMovementFXOperatorDesc |
| 7 | #59203 | TCosmeticMovementSoundOperatorDesc |

**#58996 不在 #53658 里**。`docs/T34_SUSPENSION_ANALYSIS.md` §1 第 23 行把 `TCosmeticWheelsOperatorDesc #58996` 写成 T-34 的算子，与本轮 `everything.ndfbin` 不符（该文用的是更早的 NDF 131544 版本）。T-34 用的是 `TCosmeticCaterpillarTrackOperatorDesc #59042`。但该文 §2–§3 的 `Roue_*` 骨名/权重仍有效：**T-34 有轮骨，只是没挂 Wheels 算子**（见 CWO-T7）。

### 5.3 典型样本链

| 单位（#） | 模板 | Wheels 下标 | 算子数 | 链（app 模块 → carrier） | LOD 备注 |
|---|---:|---:|---:|---|---|
| Unit_BTR_60PB_NK #18825 | 48266 | [4] | 9 | 22139 → 35638 | 6 档；high 60914 / mid 60915 / low 60916 / wrecked 60917–60919；MT7 |
| Unit_HEMTT_E3 #113400 | 113414 | [3] | 6 | 113403 → 113410 | **TDebugDepictionSelector #18562，只有 high 113415**；MT3 |
| Unit_152mm_SpGH_Dana #18633 | 47328 | [5] | 8 | 20868 → 34419 | 6 档 58985–58990；MT3 |
| Unit_OT_810 #19597 | 52100 | [7] | 9 | 26760 → 39911 | Tracks[4]+Wheels[7]；6 档 67952–67957；MT5 |
| Unit_M325_Patrol #19408 | 51172 | [6] | 9 | 25649 → 38867 | 全库唯一下标 6；3 个 Turret；6 档 66169–66174；MT3 |
| Unit_LAV_25 #19244 | 50388 | [5] | 10 | 24759 → 37990 | 10 项（PointCloud）；6 档 64629–64634；MT7 |
| Unit_Strop_2 #19900 | 53586 | [5] | 7 | 28527 → 41500 | **唯一缺 MovementSound**；6 档 70522–70527；MT3 |
| Unit_P4_Milan_2_FR #19610 | 52161 | [4] | 7 | 26836 → 39985 | mid/low/wrecked 四个 descriptor 与 3 个 UAZ 模板共享 |

## 6. 怎么用 / 怎么改

1. **找到它**：按类 `TCosmeticWheelsOperatorDesc` 或 `OperatorId='Wheels'` 在 `TDepictionTemplate.Operators` 查；不要按下标（3/4/5/6/7 都有）。`#58996` 没有 ClassNameForDebug，不能按名字 find。
2. **最稳：整模板克隆**。从 487 个现成模板里挑同族轮式单位（BTR-60PB NK #18825 / Dana #18633 / LAV-25 #19244 / UAZ-469 #20079 / HEMTT_E3 #113400 / OT-810 #19597 …），复制模板（或整个 unit）保留 Operators 的 `#58996` 引用。
3. **给别的模板补加**：在 `TDepictionTemplate.Operators` 追加 `ObjectReference` → `#58996`。**没有要填的数值**（唯一字段 OperatorId）；速度→`TMouvementHandlerLandVehicleDescriptor`，悬挂→`TCosmeticChassisPortingDesc`，烟尘/音效→MovementFX / MovementSound。
4. **模型前提**：引擎按固定骨名表找轮骨（`Roue_D1..D17`、`Roue_G1..G17`、`Roue_Elev_*`）。模型相应 LOD 的骨架要有匹配的轮骨，轮子网格要绑到旋转骨（`Roue_D*`/`Roue_G*`），轮心在轮轴中心；`rd_mod` 的 `tank_model_creation.md` L65–75 的 `Roue_Elev_D/G → Roue_D/G` 层级、`model.md` L266 的 rigid skin 到 `Roue_D1..9`/`Roue_G1..9` 就是做法。没有骨时挂上多半静默不动。
5. **LOD 照抄**：原版 486 个 6-LOD 模板是 high 不写 DisabledOperators、mid/low/wrecked* 都含 `'Wheels'`。只让某档可见：clone 那一档的 `TDepictionDescriptor`，在它的 `DisabledOperators` 里增/删 `'Wheels'`（注意 #68078/#68079/#68081/#68082 被 4 个模板共享，要先 clone）。
6. **共享与改名**：`#58996` 被 487 模板共用，**不要原地改 OperatorId**。要改：clone `#58996`→C → 改 C.OperatorId → 把目标模板 Operators 引用换 C；同时把各 LOD DisabledOperators 里 `'Wheels'` 同步改（改名后行为未实测）。
7. **停用/删除**：只停一台就克隆它的模板，从 Operators 删除 `#58996` 的引用；或在对应 high descriptor 的 DisabledOperators 里加 `'Wheels'`（先 clone descriptor）。487 条链的模板/carrier/module 都是 1:1 独占，只有 operator 和 4 个 LOD descriptor 是共享的。
8. **半履带/混合车**：只有 4 个模板同时有 Tracks 与 Wheels（OT-810 ×2、OT-M5、Zachlam），都是 `[4]=Tracks`、`[7]=Wheels`、9 项。不要当普通轮式模板照抄；分工见 CWO-T6。
9. **别做**：不接 `TTurretTwoAxisDescriptor.Tag` / Actions / gameplay；不把旧 T34 文档的 Wheels 当真；不要靠本类调轮速/换轴/改半径（没有字段）。

## 7. 坑

1. **共享重**：`#58996` 一个对象 × 487 模板（487 单位）；原地改 OperatorId 会同时影响 487 套外观和全部 LOD 匹配。先 clone。
2. **没有参数**：唯一字段 `OperatorId`。没有轮半径/轴/骨名/速度/角度——这些全在引擎/模型。别往本类加字段（strict schema 会拒）。
3. **sample 是下标**：schema 的 `'19805'` 是 STRG index；写 `'Wheels'`，不是 19805。
4. **下标不固定**：3=115、4=313、5=54、6=1、7=4；按类/OperatorId 找。
5. **`'Wheels'` 是 11 个基线禁用名之一**：9,139 个 TDepictionDescriptor.DisabledOperators **全部**含它（包括履带车、步兵模板）。不能从名单反推本对象存在。
6. **high 不写 DisabledOperators**：是**字段缺省**，不是空 List（全库 TDepictionDescriptor 无空 List 样本）；别把『没写』误读为『0 条/空』。
7. **6-LOD 规则不是全体**：`Unit_HEMTT_E3 #113414` 只有 high `#113415`（TDebugDepictionSelector #18562）。它没有非 high 档，也没有 DisabledOperators。
8. **共享 LOD**：`#68078/#68079/#68081/#68082` 被 4 模板共享（P4_Milan_2_FR #19610、UAZ_469_Faktoria #20083、UAZ_469_Konkurs #20085、UAZ_469_Konkurs_M_URSS #20086）；改它们要 clone。
9. **T-34 没有 Wheels**：旧文 `docs/T34_SUSPENSION_ANALYSIS.md` §1 的 `#58996` 是旧版；当前 `#53658` 只有 8 个算子、Tracks `#59042` 在 [5]。别信旧列表；但 §2 的 `Roue_*` 骨名是真的。
10. **别和 Tracks 混**：`TCosmeticCaterpillarTrackOperatorDesc #59042`（`'Tracks'`，776 模板）的 runtime 槽 4 才有 `Chenille_Vscroll`。两者同形仅 OperatorId；4 个模板同时有（混合车）。Wheels 不是履带贴图滚动。
11. **别和 ChassisPorting / MvtCarousel / Turret / Hinge / SetToPose 混**：同模板并列、无 ObjectReference 边。
12. **不是 gameplay**：不提供速度/加速度/转向/探测；没有同名 Actions 键/Tag。想改机动去 `TMouvementHandler*`。
13. **需要模型骨**：轮骨要匹配硬编码名表；无骨时可能静默不动；轮骨轴/父子/权重错会乱转（`model.md` 的 V2 轮轴方向问题）。`Roue_Elev_*` 是否是本算子驱动也未确认（见 §9）。
14. **旧新路径崩溃**：`0xE17050→0xE154B0→0x146DBE0`（TResourceMultiMaterialMesh +0x28 NULL → arg2=0 → 0x146DBE2 AV）是旧模型注入失败点，非正常。自建新路径网格资源要避开。
15. **移动类型例外**：4 个 MT5（履带）带 Wheels；2 个 MT7（两栖轮）没 Wheels 而带 Tracks（Barge OTAN #20259、ProtoBatal OTAN #20281）。批量规则要单列这 6 个。
16. **487 个 Wheels 模板只有 486 个有 MovementSound**：唯一 `Unit_Strop_2 #19900`（template 53586，7 项）；别假设克隆对象总有 8 项。

## 8. 测试规格（9 条，全 `not_run`；由 lead 统一测试通道执行）

| ID | 实验 | 预期 / 判读 |
|---|---|---|
| CWO-T1 | 基准 LOD：Unit_BTR_60PB_NK #18825（template 48266，[4]=#58996；alts 60914–60919），high / mid / low / wrecked 各录 ≥5 s 前行/倒车/转向。 | high 车轮转、其余不转；前行/倒车反向。若 high 不转先查 Roue_* 骨；若 low 也转说明另有机制。 |
| CWO-T2 | 克隆 #48266→T′，删 [4] #58996；carrier #35638 改指 T′；high 录移动/转向/开火。 | 轮子自转停；车体/悬挂/炮塔/烟尘照旧。若仍转 → 另有来源。 |
| CWO-T3 | clone #58996→C 改 `OperatorId='WheelsX'`，替换 Operators[4]；6 个 alternative 原样（仍禁 `'Wheels'`）；对比 high/low。 | high 转且 low 也转 → 按字符串匹配；high 转 low 不转 → 另有条件；high 也不转 → 字面/类识别必需。 |
| CWO-T4 | clone low #60916→D，从 D.DisabledOperators 删 `'Wheels'`；template low→D；low 观察。 | low 恢复滚 → 名单有效且 low 网格支持；仍不转 → 缺骨/材质或不按名匹配。 |
| CWO-T5 | clone high #60914→H，写 DisabledOperators=mid #60915 的 11 名（含 Wheels）；另 H2 只含 `['Wheels']`；high 观察。 | high 轮子停；炮塔/悬挂/烟尘不变。H2 验证一个名字够不够关。 |
| CWO-T6 | OT-810 #19597 / template #52100：A 删 [4] Tracks，B 删 [7] Wheels；high 录前行/转向。 | A：履带贴图不滚、轮子转；B：履带贴图滚、轮子不转（若 Tracks 只滚贴图）。据此判断两算子分工。 |
| CWO-T7 | 给有 Roue_* 骨的履带车 T-34 #19914 / #53658 末尾追加 #58996，carrier #41578 指克隆模板；high 录。 | 若路轮转 → 只靠硬编码 Roue_* 骨即可工作、可与 Tracks 叠加（也补回旧文档的 #58996）；若不动 → 骨不在表内/需更多条件。 |
| CWO-T8 | 给无 Roue_* 骨的模板（如固定翼 Unit_Su22M4P_Fitter 的 depiction template，先确认骨架无 Roue_*）追加 #58996，high 观察。 | 多半静默无效果；若崩溃 → 该算子假设 mesh 有可匹配的轮骨/材质条目。 |
| CWO-T9 | 克隆 #48266→T′，把 #58996 从 [4] 移到 Operators 最后（其余顺序不变）；high 重录。 | 与 T1 相同（按类/ID 找、不靠下标）。若不同 → 顺序有语义。 |

## 9. 未知项（open_questions）

- **骨名名单精确内容**：builder 0xE154B0 读全局名表 `[0x202E388]+0x12C/+0x140/+0x154` 三组各 **10** 个 token（假设 `Roue_D1..10` / `Roue_G1..10` / `Roue_Elev_*` 之类）；但 EXE 字符串还有 `Roue_D11..17`/`Roue_G11..17`，为何只循环 10 项？三组确切是什么名字需 hook 打印。
- **是否也驱动转向**（前轮打角）或只驱动轮子自转（绕局部轴）？0xE164B0 里只看到点积→角度累计→写骨，未见转向输入。
- **精确运动公式/单位/轴**：`angle += (点积×若干标量) × [entry+0x1C]` 再对 2π 取模；`[entry+0x1C]` 来自 bbox 尺寸倒数，但轮半径是否 = (bbox 三轴尺寸和)/4、轴怎么选、是否局部哪个轴都未验证。
- **DisabledOperators 匹配**：是否按 OperatorId 字符串逐字匹配（CWO-T3）；改名后 high 是否仍转、low 是否恢复。
- **low/wrecked 启用**：删 `'Wheels'` 后能否恢复（CWO-T4）；low 网格是否缺轮骨。
- **为何 486/486 的 mid/low/wrecked* 都禁 Wheels**（低模轮子没单独蒙皮？轮子少？）。
- **T-34 有 Roue_* 骨但原版不挂 Wheels**：补 #58996 会转吗（CWO-T7）？坦克路轮平时由 Tracks 还是其它机制转？
- **4 个 Tracks+Wheels 模板**：两算子是否叠加、顺序；Wheels 是否也管履带/轮子全部，Tracks 只管贴图（CWO-T6）。
- **重复**：同模板两个 #58996 或引用两次是否叠加/生效（原版 487/487 都恰 1 个）。
- **无轮骨模型**挂 Wheels 是静默无效还是崩溃（CWO-T8）。
- **为什么只有 HEMTT_E3 #113414 用 TDebugDepictionSelector** 且只有 high 一档？调试/未完成单位吗？
- **per-mesh 缓存 key 的精确来源**（arg1[4]/arg1[8]）；`TResourceMultiMaterialMesh +0x28 == NULL` 崩溃的完整因果；正常运行时缓存如何校验。
- **OperatorId 与行为触发**：改名后 0xE17050 仍会把新 OperatorId 写到 runtime[4]；是仅用于 DisabledOperators 匹配还是另有按名查找，静态看不出。
- **Category=1 有 190 个（最多）**：该字段是遗留分类编号，不应推断载具角色。
- **`Roue_Elev_*` 是否被选进骨表/是否参与旋转或只是抬升骨**：builder 3 组 token 与字符串表的关系未确认。

## 10. 证据与来源

### 10.1 全量只读重算（`%TEMP%` 脚本，不写仓库）

- `WGRD_wheels_analysis.py`：全量对象/入边/下标/共现/链/MT/字符串 'Wheels' 去向。
- `WGRD_wheels_analysis2.py`：selector/LOD/共享 descriptor/sample 链（BTR、HEMTT、Dana、OT-810、M325、LAV、Strop-2）。
- `WGRD_wheels_analysis3.py`：缺 MovementSound / index 6 / shared alt / 196 operator objects / disabled 名单长度。
- `WGRD_wheels_exe.py`：RTTI/COL/vtable；`WGRD_wheels_fstr.py`：函数字符串引用。
- `WGRD_build_wheels_dossier.py`：生成本文机读 JSON（`data/modules/deep/TCosmeticWheelsOperatorDesc.json`）。

### 10.2 EXE 静态（只读 capstone；未启动）

RTTI `re_rtti.txt` L9826–9827；`COL 0x1BDF8A0/0x1BDF8EC`；vtable `0x19D7EC4`/`0x19D7EE0`；desc ctor `0xE176A0`；desc slot 10 `0xE17050`；builder `0xE154B0`；runtime slots `0xE15DF0 / 0xE17BB0 / 0x4D7EA0 / 0xE164B0 / 0x5C6100 / 0x59DAB0`。旧崩溃：`PLAN_NEWPATH.md` L116/L226–250/L422、`PLAN_NEWPATH2.md` L28/L217–230/L263、`PLAN_B5_STATIC.md` L721–780、`README_root_old.md` L243/L264。

### 10.3 来源

- `docs/modules/DEEP_PLAN.md` §2
- `data/reports/schema_reference.json` → `TCosmeticWheelsOperatorDesc`（objects=1；OperatorId fill=1.0；samples `['19805']`）
- `docs/UNIT_SCHEMA.md` L534（1 实例 / 1 属性 OperatorId）
- `docs/modules/03-visual.md` L121；`docs/modules/00-overview.md` L55；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4、§5.1；`docs/UNIT_AUTHORING_GUIDE.md` §3.7 L355–391
- `docs/T34_SUSPENSION_ANALYSIS.md` §1–§3（§1 的 Wheels 条目按本轮数据更正；§2 的 Roue_* 硬编码名表仍有效）
- `docs/modules/deep/TCosmeticCaterpillarTrackOperatorDesc.{json,md}`、`TCosmeticChassisPortingDesc.{json,md}`、`TCosmeticMvtCarouselOperatorDesc.{json,md}`、`TCosmeticMovementFXOperatorDesc.md`、`TCosmeticMovementSoundOperatorDesc.md`、`TCosmeticTurretOperatorDesc.md`
- `docs/modules/deep/TDepictionTemplate.{json,md}`（Operators 14,168 项 / 196 对象 / 16 类）、`TDepictionDescriptor.md`（DisabledOperators 9,139、11 基线名）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` L6–18（只列 Tracks/IndexedChenilles，无 Wheels 条目）
- `archive/research/rd_mod-src/tank_model_creation.md` L65–75、`model.md` L266（Roue_Elev_* → Roue_* 层级、轮心/横向轴、rigid skin）
- `archive/shelved/docs/archive/plans/PLAN_NEWPATH.md` L116–117/L226–250/L422；`PLAN_NEWPATH2.md`；`PLAN_B5_STATIC.md` L721–780；`README_root_old.md` L243/L264
- `archive/shelved/reverse_engineering/re_rtti.txt` L9826–9827
- `archive/shelved/tools_legacy/asm.py`（只读；EXE `D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B，imagebase 0x400000）
- web_search：`TCosmeticWheelsOperatorDesc`、`Wargame Red Dragon "Wheels" operator depiction template`、`WGRD modding Wheels operator DisabledOperators`——无字段级命中（只有百科/攻略/无关）；社区 Toolkit visuals.md 也只列 Tracks 的 IndexedChenilles。
