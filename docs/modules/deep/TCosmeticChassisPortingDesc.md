# TCosmeticChassisPortingDesc — 外观车体悬挂算子入口（Chassis 外观算子 / 车体外观挂载点描述）

> **状态**：`needs_test`（数据 + EXE 只读静态，2026-12-22；7 条 tests 全 `not_run`） · **置信度**：确定（数据层）/ 推测（运行时语义）
> **4 实例**：`#58995 #59041 #59060 #59083` · **作者**：`deep-chassisport`
> 机读版：[TCosmeticChassisPortingDesc.json](../../../data/modules/deep/TCosmeticChassisPortingDesc.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json`；EXE 只读静态（pefile 扫 RTTI / COL / vtable / 名称块）。**未启动游戏、未改 NDF。**

## 0. 一句话

**`TCosmeticChassisPortingDesc` 是地面载具外观的「Chassis 悬挂算子入口」：`TDepictionTemplate.Operators` 里的 2 字段小对象，只有 `OperatorId='Chassis'`（继承字段）和 `ChassisDescriptor → TGfxDescriptorChassis`（25 字段：弹簧 / 阻尼 / 噪声网格 / 3 个位移旋转子算子）。** 全库仅 4 个对象，被 1,260 个模板的 Operators 引用（303 / 222 / 235 / 500），经 ApparenceModel → carrier 一一对应 1,260 个单位：1,259 个全部带 ApparenceModel 的地面载具 + 1 艘 `Unit_Type_62_Shangai #20292`。4 个对象全部高度共享，改前必须 operator → TGfxDescriptorChassis → 3×TGfxDescriptorChassis_Operator 逐层克隆。

| 口径 | 数值 |
|---|---:|
| 对象 | 4（`#58995 #59041 #59060 #59083`） |
| 声明属性 / 填充 | 2 个，全部 4/4（`OperatorId`、`ChassisDescriptor`；前者继承） |
| 引用（入边） | 1,260（唯一来源 `TDepictionTemplate.Operators`） |
| 模板 / 单位 | 1,260 / 1,260（1:1） |
| 出口 | `ChassisDescriptor` 4 → 4×`TGfxDescriptorChassis`；再 → 4×`TGfxDescriptorChassis_Operator`（94114/94115/94185/94186） |
| 覆盖率 | 1,260/5,175 模板 = 24.35%；1,260/14,168 Operators 项 = 8.89%；4/196 operator 对象 = 2.04%；1,260/2,204 个 TUniteAuSolDescriptor = 57.17%；1,259/1,259 个带外观的地面载具 = 100% |

## 1. 它做什么 / 引擎何时用它

1. **对象位置**：不是单位 `Modules` 模块、没有 `ControllerName`；只是 `TDepictionTemplate.Operators`（`List<ObjectReference>`）的列表项。入口链：`单位 → Modules['ApparenceModel'] → TApparenceModelModuleDescriptor.Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Operators[i] → 本类 → ChassisDescriptor → TGfxDescriptorChassis → TGfxDescriptorChassis_Operator`。含本类的 1,260 个模板每个恰 1 个本类对象，无模板含 ≥2 个。
2. **本类只有两条数据**：`OperatorId`（TableString，4/4 = `'Chassis'`，**继承**自 `TAbstractCosmeticMvtOperatorDesc`；EXE 里本类名称块 `0x19D7588` 后只跟 `ChassisDescriptor`，`OperatorId` 在基类 `TAbstractCosmeticMvtOperatorDesc` 名称块 `0x1A32174` 之后）和 `ChassisDescriptor`（ObjectReference → `TGfxDescriptorChassis`，4/4；本类唯一的 ObjectReference 出边）。没有骨骼名、角度、弹簧、速度、Controller 字段。
3. **真正的参数在下一层**：4 个 `TGfxDescriptorChassis` 每个 25 字段全填——`SousMobileName='Chassis'`、`SpringX/Y/Z`、`DamperX/Y/Z`、`SpringDamperMaxX/Y/Z`、`SpringDamperMultiplier`、`NoiseGridSize/NoiseGridHeight`、`Force`、`NewMethod`、7 个 `Coef_Sur_*` / `Coef_Bruit_*`，以及 3 个引用 `Operator_Translate_Vertical` / `Operator_Rotate_Pente` / `Operator_Rotate_Roulis` → `TGfxDescriptorChassis_Operator`（`Debattement_Min/Max`、`Attraction`、`Amortissement`）。
4. **它做什么（语义，推测）**：rd_mod 文档把它写成「弹簧/阻尼/噪声网格，纯表现」的悬挂（`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L219 / L270）。据字段名，它把坡度（Pente）、侧倾（Roulis）、加速度和地形起伏转成车体 `Chassis` 骨骼的小幅上下位移、俯仰与侧倾抖动。**精确数学、轴方向、单位未反汇编，均标「推测」**；字段名和法文直译不能代替实测。
5. **引擎侧（EXE 静态，只读）**：存在运行时类 `TCosmeticChassisPorting`（RTTI：`TCosmeticChassisPorting → TAbstractCosmeticMvtOperator`；6 个 vtable 方法 `0xE0D930, 0xE10210, 0x4D7EA0, 0xE0E360, 0x5C6100, 0x59DAB0`）；描述符类 `TCosmeticChassisPortingDesc → TAbstractCosmeticMvtOperatorDesc → TBaseClass@RTTI@Eugen@@ → …`（13 个 vtable 方法）。运行时具体哪条指令读 `ChassisDescriptor` / 怎样调三个 `_Operator` 本轮没有逐个反汇编。
6. **范围**：1,260 个模板/单位 = **1,259 个全部带 ApparenceModel 的地面载具**（`UnitMovingType` 2/3/5/7/8）+ **1 艘船** `Unit_Type_62_Shangai #20292`（`UnitMovingType=9`，模板 `#55579`，Operators[6]）。541 架固定翼/直升机（`UnitMovingType=6`）与其余 31 艘船没有本类；1,832 个带 ApparenceModel 的 `TUniteAuSolDescriptor` 中 572 个没有。
7. **不负责**：速度、加速度、转向、`RotorArea`、伤害、命中、装甲——这些在 `TMouvementHandler*` / `TPhysicalDamagesEffects` 等别处；本类没有任何 NDF 引用连到玩法，静态上只能说是视觉悬挂（未实测）。

## 2. 全量实例图景

### 2.1 4 个实例全表（`OperatorId` 全部 = `'Chassis'`）

| ID | ChassisDescriptor | 模板 / 单位 | Operators 下标（模板数） | UnitMovingType 组成（2 重轮 / 3 轻轮 / 5 履带 / 7 两栖轮 / 8 两栖履带 / 9 船） | 代表单位 |
|---:|---:|---:|---|---|---|
| **58995** | 81179 | 303 / 303 | 2:46, 3:236, 4:20, 5:1 | 2:1, 3:222, 5:12, 7:67, 8:1 → 轮式 290 / 303 | `Unit_9K33_OSA #18653`、`Unit_152mm_SpGH_Dana #18633`、`Unit_AR76_ITOW_ITA #18703`、`Unit_ASLAV_S_ANZ #18711`、`Unit_AML_60_20_Serval #18659` |
| **59041** | 81215 | 222 / 222 | 2:2, 3:164, 4:48, 5:7, 6:1 | 3:1, 5:72, 8:148, 9:1 → 履带类 220 / 222 | `Unit_BMP1 #18750`、`Unit_BMP3 #18766`、`Unit_2K12_Kub #18634`、`Unit_BMD3 #18749`、`Unit_Type_62_Shangai #20292`（唯一船） |
| **59060** | 81229 | 235 / 235 | 2:76, 3:111, 4:48 | 2:42, 3:52, 5:46, 7:63, 8:32 → 全混合（轮 157 / 履 78） | `Unit_2K22_Tunguska #18636`、`Unit_9K37_Buk #18657`、`Unit_AMX_10_P #18666`、`Unit_ASLAV25_ANZ #18706`、`Unit_Alvis_Stalwart #18726` |
| **59083** | 81244 | 500 / 500 | 2:4, 3:170, 4:307, 5:19 | 2:6, 3:18, 5:386, 7:13, 8:77 → 履带类 463 / 500 | **`Unit_T34_85M #19914`**、`Unit_T72B #19953`、`Unit_T72B1 #19954`、`Unit_2S19_MstaS #18638`、`Unit_AMX_30B #18674` |

- 4 个对象 **top=False、没有 `ClassNameForDebug`**，按名字 `find()` 找不到；按类/对象 id 或模板里的算子项定位。4 个完整签名两两不同，但 OperatorId 全都是同一个 `'Chassis'`，**不是唯一键**。
- 分配不是按 `UnitMovingType` 的一一映射：58995 组 290/303 是轮式、59041 组 220/222 是履带类，但 59060 完全混合（157 轮 / 78 履），59083 也有 37 个轮式。不要拿移动类型猜预设（见 §9）。

### 2.2 模板形态、位置、覆盖

- **1260 个模板每个恰 1 个本类**；下标 `2:128, 3:681, 4:423, 5:27, 6:1`，并不固定在某一格。4 个对象的各自分布：58995 `2:46,3:236,4:20,5:1`；59041 `2:2,3:164,4:48,5:7,6:1`；59060 `2:76,3:111,4:48`；59083 `2:4,3:170,4:307,5:19`。
- **1,259 个模板用 `TWreckageAndLodSelector #58999`（6 个 LOD）**；**1 个例外**用 `TDebugDepictionSelector #18562`：模板 **#113414**（`Unit_HEMTT_E3 #113400` → AppModel #113403 → carrier #113410 → #113414 → Operators[2]=#59060；只有 1 条 high descriptor #113415、无 `DisabledOperators`，6 个算子为 SetToPose #58991、StateDBWriter #59316、Chassis #59060、Wheels #58996、MovementFX #58997、MovementSound #59726）。
- **唯一的下标 6** 是 `Unit_Type_62_Shangai #20292` 的模板 **#55579**（`Operators[6]=#59041`，Selector #58999，6 个 LOD，10 个算子）。它也是唯一带本类的船（UnitMovingType=9，Factory 12，Category 2）。
- 1,260 个模板的其它算子共现（模板数）：SetToPose 1260、MovementFX 1260、StateDBWriter 1259、MovementSound 1259、Turret 1132、CaterpillarTrack 776、Wheels 487、PointCloudProvider 402、MvtCarousel 38、DegatFX 1。
- **模板 → 单位 1:1:1:1**：1260 模板 → 1260 个 `TTimelyReceiverFactoryCarrier`（`DepictionTemplate` 各 1）→ 1260 个 `TApparenceModelModuleDescriptor`（`Depiction` 各 1）→ 1260 个 `TUniteAuSolDescriptor`（`Modules['ApparenceModel']` 各 1，均为直挂 module，无 selector 壳）。没有多模板单位、没有模板被 2 个 carrier 引用、**没有无主模板**。
- **单位覆盖**：TUniteAuSolDescriptor 2,204；其中 1,832 有 ApparenceModel；1,260 有本类（68.78%）。带 ApparenceModel 的地面载具 1,259/1,259 全部有本类；船 1/32（只 `Unit_Type_62_Shangai`）；空中 0/541。无 ApparenceModel 的 372 个步兵另说。

### 2.3 共享（改前必读）

- **4 个 operator 对象全部被共享**：`#58995` 303 模板/303 单位、`#59041` 222/222、`#59060` 235/235、`#59083` 500/500；**没有私有实例**。
- **`TGfxDescriptorChassis` 不共享**：每个恰 1 条入边（来自对应 operator 的 `ChassisDescriptor`）。
- **它的 3 个 `TGfxDescriptorChassis_Operator` 指针共享**：`#94114` 被 4 个 descriptor 引用（4 入边；所有 `Operator_Translate_Vertical`）；`#94115` 被 81179/81215/81229 三个 descriptor 的 Pente+Roulis 引用（6 入边）；`#94185/#94186` 各 1 入边（只有 81244 的 Pente/Roulis）。所以**只 clone operator 或只 clone descriptor 都不够**。
- **8 个 `TDepictionDescriptor` 跨模板共享**（含本类的模板一共引用 7,539 个不同 descriptor，7,555 槽 → 16 条重复引用）：
  - `#68078/#68079/#68081/#68082`（mid / low / wreckedmid / wreckedlow）各被 4 个模板引用：#52161, #54467, #54475, #54479 → `Unit_P4_Milan_2_FR #19610`、`Unit_UAZ_469_Faktoria #20083`、`Unit_UAZ_469_Konkurs #20085`、`Unit_UAZ_469_Konkurs_M_URSS #20086`。
  - `#71064/#71065/#71067/#71068`（mid / low / wreckedmid / wreckedlow）各被 2 个模板引用：#53857, #53863 → `Unit_T72B #19953`、`Unit_T72B1 #19954`。
  - 这些模板没共享 high 与 wreckedhigh，但改 LOD 的 `DisabledOperators`/网格也会波及同组 2–4 架，必须 clone descriptor 并改指。
- **数值相同 ≠ 对象相同**：58995 与 59083 的 SpringX 127、SpringY 33.4、SpringZ 63、DamperX 8.7、SpringDamperMultiplier 3.16、NoiseGridSize 16.1、NoiseGridHeight 1.2 都相同，但 DamperY（6.2 vs 10.15）、SpringDamperMax、Force、7 个 Coef 与子算子阻尼不同；不要从数值反推对象可互换。

## 3. 字段速查（完整机器版见 JSON）

### 3.1 本类声明/显示的 2 个属性

| 字段 | 类型 | 含义 / 典型值 | 改法 / 坑 |
|---|---|---|---|
| `OperatorId` | TableString | 外观算子字符串名。4/4=`'Chassis'`（字符串表 `strings[10429]`；schema 的 `['10429']` 是下标不是字面值）。**继承自 `TAbstractCosmeticMvtOperatorDesc`**：EXE 类名块后只有 ChassisDescriptor，基类块 0x1A32174 后才是 OperatorId。全库 33 个 OperatorId 值/163 次中 Chassis 只有这 4 次。`'Chassis'` 也是通用骨骼名（见 §4.2） | 保持 `'Chassis'`。不要当唯一键；不要按 Actions 找（无同名键）。要停用某档：clone 模板删算子项，或 clone 该 LOD descriptor 在 `DisabledOperators` 增删 `'Chassis'`。改名效果未测（CCP-T2） |
| `ChassisDescriptor` | ObjectReference → `TGfxDescriptorChassis` | 4/4 填。`58995→81179`、`59041→81215`、`59060→81229`、`59083→81244`；4 个目标入度各 1，无共享。本类**唯一自己声明**的属性和唯一 ObjectReference 出边；所有弹簧/阻尼/噪声/骨骼参数都在下游 25 字段 | 改前必须 clone operator→clone descriptor→clone 3 个 _Operator 并逐级改指，再回接模板 `Operators[i]`。只 clone operator 不改 descriptor 等于没改；只改原 descriptor 会影响整个共享组 303/222/235/500。空/错类型未测 |

**EXE 归属**：类名块 `0x19D7588` 后唯一属性名 `ChassisDescriptor`（`0x19D75A4`）；`OperatorId` 在 `TAbstractCosmeticMvtOperatorDesc` 块（`0x1A32174`→`0x1A32198`）。RTTI 继承链 `TCosmeticChassisPortingDesc → TAbstractCosmeticMvtOperatorDesc → TBaseClass@RTTI@Eugen@@ → …`。

### 3.2 下游必读：`TGfxDescriptorChassis`（4 对象，25 字段全部 4/4）

列顺序为 `81179（58995） / 81215（59041） / 81229（59060） / 81244（59083）`；原始 Float32 有 `33.4000015`、`10.1499996` 等尾数，下表已按 ≤2 位四舍五入（JSON `values_by_descriptor` 同）。含义带「推测」者只有字段名/法文直译和 rd_mod 的一句「弹簧/阻尼/噪声网格，纯表现」，**没有公式、单位、轴方向文档**。

| 字段 | 类型 | 4 个预设的值 | 含义（推测） / 改法 |
|---|---|---|---|
| `SousMobileName` | TableString | `'Chassis'` ×4 | 作用的骨骼/挂点。与 OperatorId、AppearanceModel.GameplayBBoxBoneName 同名。保持；新模型缺这根骨（DATA_MODEL.md L273 骨骼名硬约束）可能无效 |
| `Coef_Sur_Pente_Relation_Acceleration` | Float32 | 30 / 20 / 20 / 15 | 坡度→加速度响应系数。与其它 6 个 Coef 一起调，单改未测 |
| `Coef_Sur_Roulis_Relation_Rotation` | Float32 | 40 / 40 / 40 / 30 | 侧倾→旋转响应系数 |
| `Coef_Sur_Pente_Relation_Terrain` | Float32 | 50 / 25 / 25 / 20 | 坡度→地形响应系数 |
| `Coef_Sur_Roulis_Relation_Terrain` | Float32 | 50 / 25 / 25 / 20 | 侧倾→地形响应系数 |
| `Coef_Bruit_Sur_Ressort` | Float32 | 60 / 50 / 50 / 25 | 弹簧噪声/抖幅系数（Bruit=噪声，Ressort=弹簧） |
| `Coef_Bruit_Sur_Pente` | Float32 | 40 / 40 / 40 / 20 | 坡度噪声系数 |
| `Coef_Bruit_Sur_Roulis` | Float32 | 40 / 40 / 40 / 20 | 侧倾噪声系数 |
| `Operator_Translate_Vertical` | ObjectReference | → `#94114` ×4 | 垂直位移子算子；克隆 descriptor 后要改指克隆的 #94114（原对象 4 入边共享） |
| `Operator_Rotate_Pente` | ObjectReference | → `#94115` ×3；`81244→#94185` | 俯仰（Pente）旋转子算子；81244 用独立的 #94185（Amortissement 6） |
| `Operator_Rotate_Roulis` | ObjectReference | → `#94115` ×3；`81244→#94186` | 侧倾（Roulis）旋转子算子；81244 用独立的 #94186（Amortissement 8） |
| `NewMethod` | Bool | `True` ×4 | 实现分支开关（直译）；无 False 对照，含义未知，不要盲改 |
| `SpringX` | Float32 | 127 / 137.5 / 125 / 127 | X 轴弹簧刚度（推测）。改前 clone；不是玩法参数 |
| `SpringY` | Float32 | 33.4 / 122.9 / 108.4 / 33.4 | Y 轴弹簧刚度（推测） |
| `SpringZ` | Float32 | 63.0 ×4 | Z 轴弹簧刚度（推测）；4 个预设全同 |
| `DamperX` | Float32 | 8.7 / 6.7 / 6.2 / 8.7 | X 轴阻尼（推测） |
| `DamperY` | Float32 | 6.2 / 6.2 / 6.7 / 10.15 | Y 轴阻尼（推测）；81244 明显高 |
| `DamperZ` | Float32 | 10.0 ×4 | Z 轴阻尼（推测）；4 个预设全同 |
| `SpringDamperMultiplier` | Float32 | 3.16 / 1.86 / 2.56 / 3.16 | 弹簧-阻尼整体倍率（推测）；可先试这个旋钮（CCP-T1 备选） |
| `NoiseGridSize` | Float32 | 16.1 / 12.1 / 11.1 / 16.1 | 噪声网格尺寸（推测） |
| `NoiseGridHeight` | Float32 | 1.2 / 0.8 / 1.2 / 1.2 | 噪声网格高度（推测） |
| `SpringDamperMaxX` | Float32 | 0.3 / 0.2 / 0.2 / 0.2 | X 轴最大幅度/位移限制（推测）；81179 是唯一三轴 Max 全 0.3 的 |
| `SpringDamperMaxY` | Float32 | 0.3 / 0.1 / 0.1 / 0.1 | Y 轴最大幅度/位移限制（推测） |
| `SpringDamperMaxZ` | Float32 | 0.3 ×4 | Z 轴最大幅度/位移限制（推测） |
| `Force` | Float32 | 0.4 / 5.0 / 5.0 / 5.0 | 力/作用系数（直译）；只 58995 组是 0.4、其它 5.0；含义/单位未知 |

四个预设的“人物画像”（只便于认，不是官方命名）：

| operator / descriptor | 数值画像 |
|---|---|
| 58995 / 81179 | 轮式为主（290/303）；Coef 最高（30/40/50/50/60/40/40）；**Force=0.4**、Max=.3/.3/.3；SpringX/Y=127/33.4、DamperX/Y=8.7/6.2、mult 3.16、Noise 16.1×1.2 |
| 59041 / 81215 | 履带/两栖履带为主（220/222）；SpringX=137.5 最高、SpringY=122.9、DamperX/Y=6.7/6.2、mult 1.86 最低、Noise 12.1×0.8、Force 5、Max=.2/.1/.3、Pente=Roulis=#94115（阻尼 5） |
| 59060 / 81229 | 全混合（157 轮 / 78 履）；SpringX=125、SpringY=108.4、DamperX/Y=6.2/6.7、mult 2.56、Noise 11.1×1.2、Force 5、Max=.2/.1/.3、Pente=Roulis=#94115（阻尼 5） |
| 59083 / 81244 | 履带为主（463/500，含 T-34/T-72B）；与 58995 共用 SpringX/Y/Z 和 mult/Noise，但 DamperY=10.15、Max=.2/.1/.3、Force 5、**pitch/roll 用独立 #94185/#94186（阻尼 6/8）**、Coef 最低（15/30/20/20/25/20/20） |

### 3.3 下游 `TGfxDescriptorChassis_Operator`（4 对象，4 字段，4/4 填满）

| 字段 | 类型 | 94114 / 94115 / 94185 / 94186 | 含义（推测） |
|---|---|---:|---|
| `Debattement_Min` | Float32 | −10 / −5 / −5 / −5 | 行程/摆幅下限（débattement=行程；垂直 −10、旋转 −5；单位未证） |
| `Debattement_Max` | Float32 | 10 / 5 / 5 / 5 | 行程/摆幅上限（垂直 10、旋转 5；单位未证） |
| `Attraction` | Float32 | 10 / 10 / 10 / 10 | 弹簧吸引/回正强度（推测） |
| `Amortissement` | Float32 | 5 / 5 / 6 / 8 | 阻尼（amortissement=阻尼；推测）；6 只给 81244 的俯仰、8 只给 81244 的侧倾 |

**引用归属**：`#94114` = Translate_Vertical（4 个 descriptor）；`#94115` = 81179/81215/81229 的 Pente 与 Roulis（3 descriptor × 2 字段 = 6 入边）；`#94185` = 81244 的 Pente；`#94186` = 81244 的 Roulis。**每个 `TGfxDescriptorChassis` 是 25/25；每个 `_Operator` 是 4/4。**

## 4. 引用图与对账

### 4.1 出入边

```text
TUniteAuSolDescriptor.Modules["ApparenceModel"]    (1,260 units; 1:1)
  → TApparenceModelModuleDescriptor.Depiction       (1,260 modules)
  → TTimelyReceiverFactoryCarrier.DepictionTemplate (1,260 carriers)
  → TDepictionTemplate.Operators[i]                 (1,260 templates; each exactly 1)
  → TCosmeticChassisPortingDesc  (#58995 #59041 #59060 #59083)
      ├─ OperatorId = 'Chassis'      (TableString, inherited; 4/4)
      └─ ChassisDescriptor ─────────→ TGfxDescriptorChassis
                                         (#81179 #81215 #81229 #81244; 25 fields each)
                                         ├─ SousMobileName = 'Chassis'
                                         ├─ Operator_Translate_Vertical → TGfxDescriptorChassis_Operator #94114 (4 in)
                                         ├─ Operator_Rotate_Pente      → #94115 (3 in) / #94185 (1 in)
                                         ├─ Operator_Rotate_Roulis     → #94115 (3 in) / #94186 (1 in)
                                         ├─ SpringX/Y/Z, DamperX/Y/Z, MaxX/Y/Z, Multiplier
                                         ├─ NoiseGridSize/Height, Force, NewMethod
                                         └─ 7 × Coef_Sur_*/Coef_Bruit_*
```

- **入边**：仅 `TDepictionTemplate.Operators`，1,260 条 → 4 个对象 → 1,260 模板；无任何其它类/字段的 ObjectReference 指向这 4 个对象（全库扫描 List/Map/MapList 嵌套）。
- **出边**：仅 `ChassisDescriptor` 4 条 → 4 个不同 `TGfxDescriptorChassis`；再下行 12 条（每个 descriptor 3 个 `Operator_*`）到 4 个 `TGfxDescriptorChassis_Operator`（4+6+1+1 = 12 条 operator 字段入边）。没有别的出边（OperatorId 是字符串）。
- **模板 → 单位**：1,260 模板 → 1,260 carrier → 1,260 module → 1,260 unit，全部 1:1。覆盖率见 §0 / JSON `instance_stats.coverage`。

### 4.2 `'Chassis'` 字符串与 `DisabledOperators`（重要）

全库 `'Chassis'`（strings[10429]）共 **10,701** 次，按字段：

| 字段 | 次数 | 说明 |
|---|---:|---|
| `TDepictionDescriptor.DisabledOperators[]` | 9,139 | 9,139 个不同 descriptor；mid 1827 / low 1827 / wreckedhigh 1831 / wreckedmid 1827 / wreckedlow 1827；**high 0** |
| `TApparenceModelModuleDescriptor.GameplayBBoxBoneName` | 1,553 | 碰撞盒骨骼名，与 operator 无关 |
| `TCosmeticChassisPortingDesc.OperatorId` | 4 | 本类全部 |
| `TGfxDescriptorChassis.SousMobileName` | 4 | 4 个 descriptor 全部 |
| `TActionDescriptorLaunchEffetOnSousMobile.SousMobile` | 1 | 对象 #99985，`TSimultaneousAction #89561.Actions[1]`；只是挂点名 |

- **`DisabledOperators` 的 `'Chassis'` 不能当作“有 ChassisPorting”的证据**：全部 1,831 个 6-LOD 的 `TWreckageAndLodSelector` 模板（1,259 个含本类 + 572 个不含本类的单位模板）的 5 个非 high descriptor 都写了它；high 从不写。TWreckage 模板共 1,832 个，另 1 个不含本类的孤儿 #114918 只有 1 条 high、没有 DisabledOperators。含本类的 1,260 个模板里，1,259 个 TWreckage 模板的 5 个非 high 全有（模板槽 6,295，因 8 个 descriptor 共享去重后为 6,279 个对象）；唯一 TDebug 模板 #113414 有一个 high、没有 DisabledOperators。**它更像通用骨骼/禁用通道名**，效果未测（CCP-T3）。
- 全库没有 Actions 键叫 `'Chassis'`；`'Chassis'` 没有同名 Tag/标签对象。33 个不同 `OperatorId` 值、163 次使用里 Chassis 4 次、Rotors 5 次、Tracks 1 次、Wheels 1 次、biped 27 次、tourelle1 30 次……（`OperatorId` 不是唯一键）。
- `TApparenceModelModuleDescriptor.GameplayBBoxBoneName='Chassis'` 是常见的盒骨设置，**不能拿它当本类存在的判据**。

### 4.3 T-34 的链

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
 └─ Modules['ApparenceModel'] #28611 (TApparenceModelModuleDescriptor)
     → Depiction #41578 (TTimelyReceiverFactoryCarrier)
     → DepictionTemplate #53658 (TDepictionTemplate; Selector #58999)
         Operators[4] #59083  TCosmeticChassisPortingDesc  OperatorId='Chassis'
           └─ ChassisDescriptor #81244 TGfxDescriptorChassis
                ├─ SousMobileName 'Chassis'
                ├─ Operator_Translate_Vertical #94114  (−10,10,10,5)
                ├─ Operator_Rotate_Pente      #94185  (−5,5,10,6)
                ├─ Operator_Rotate_Roulis     #94186  (−5,5,10,8)
                └─ SpringX 127, SpringY 33.4, SpringZ 63, DamperX 8.7, DamperY 10.15, DamperZ 10,
                   SpringDamperMultiplier 3.16, NoiseGrid 16.1×1.2, Max .2/.1/.3, Force 5, Coefs 15/30/20/20/25/20/20
```

- T-34 的 8 个 Operators：[0] SetToPose #58991、[1] Turret #59082 (tourelle1)、[2] Turret #58993 (tourelle2)、[3] StateDBWriter #59334、**[4] ChassisPorting #59083**、[5] CaterpillarTrack #59042 (Tracks)、[6] MovementFX #58997、[7] MovementSound #59203。**没有 Wheels operator**（见 §4.5）。
- T-34 的 6 个 `TDepictionDescriptor`：**#70657 high**（无 DisabledOperators）、**#70658 mid**（11 项，含 Chassis）、**#70659 low**（14 项，含 Chassis）、**#70660 wreckedhigh**、**#70661 wreckedmid**、**#70662 wreckedlow**（各 14 项，含 Chassis）。即高 LOD 不禁用，其余 5 档禁用 `'Chassis'`。

### 4.4 EXE 静态（只读）

- **RTTI / vtable**：`TCosmeticChassisPortingDesc@Eugen@@` 名称 VA `0x1F14C58`，COL `0x1BDE560`，vtable 基址 `0x19D7534`（+4 起 13 个方法：`0xE0D980, 0x149A260, 0xE10600, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x55D190, 0x55D5D0, 0x563B90, 0xE0F690, 0x533010, 0xE0FB40`）。
- **运行时类**：`TCosmeticChassisPorting@Eugen@@` 名称 VA `0x1F14C88`，COL `0x1BDE5C4`，vtable 基址 `0x19D756C`（+4 起 6 方法：`0xE0D930, 0xE10210, 0x4D7EA0, 0xE0E360, 0x5C6100, 0x59DAB0`）。类名/方法只证明存在与类归属；各槽语义未逐个反汇编。
- **继承链**（COL→CHD）：`TCosmeticChassisPortingDesc → TAbstractCosmeticMvtOperatorDesc → TBaseClass@RTTI@Eugen@@ → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。运行时：`TCosmeticChassisPorting → TAbstractCosmeticMvtOperator`。`TAbstractCosmeticMvtOperatorDesc` 名称块 `0x1A32174` 紧接 `OperatorId`（`0x1A32198`）。
- **字段类型**：`re_rtti.txt` L9778 有 `TPropertyFastAndDumbReadWriteField<refptr<TGfxDescriptorChassis>>`（本类 ChassisDescriptor 的属性类型）；`ChassisDescriptor` 名称串仅此 1 处（`0x19D75A4`），`OperatorId` 名称串全库仅 1 处（`0x1A32198`）。
- **下游类**：`TGfxDescriptorChassis` 名称 VA `0x1E8ABA0` / COL `0x1B81A40` / vtable `0x19900C8`（10 方法：`0x956BA0, 0x5690B0, 0x962710, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x5A0F10, 0x55D5D0, 0x563B90`）；继承 `TGfxDescriptorChassis → TGfxDescriptorBoneOperatorBase → TBaseClass@RTTI@Eugen@@ → …`。`TGfxDescriptorChassis_Operator` 名称 VA `0x1E8AB6C` / COL `0x1B819E0` / vtable `0x199009C`（10 方法：`0x956CA0, 0x5690B0, 0x94D940, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x5A0F10, 0x55D5D0, 0x563B90`）；继承 `→ TBaseClass@RTTI@Eugen@@ → …`。两者都在 NDF 375 类中（各 4 对象）；**只有 `TGfxDescriptorBoneOperator` / `TGfxDescriptorBoneOperatorBase` 不在 NDF，属于 RTTI-only 基类**。
- **注意**：`docs/modules/deep/TGfxDescriptor.md` L231 把 `TGfxDescriptorChassis_Operator` 列进「只出现在 RTTI，NDF 375 类里没有」的名单——本轮数据反证；以 `schema_reference.json` + `everything.ndfbin` 为准。

### 4.5 旧文档交叉核对（两处需改）

1. `docs/T34_SUSPENSION_ANALYSIS.md` §1 在 T-34 Operators 下列了 `TCosmeticWheelsOperatorDesc #58996`。**本轮 `everything.ndfbin` 的模板 #53658 只有 8 个算子，没有 #58996**；#58996 是唯一的 Wheels 算子对象，被 487 个其他模板引用（例子：`Unit_HEMTT_E3 #113400` 的模板 #113414.Operators[3]）。T-34 用的是 CaterpillarTrack #59042（`OperatorId='Tracks'`）。该旧文写「NDF 131544」，当前库是 126,019 对象版本，可能混用了不同版本/对象；引用旧文前按当前数据复核。
2. `docs/modules/deep/TGfxDescriptor.md` L231 的「TGfxDescriptorChassis_Operator 只在 RTTI」同样与当前数据不符（见 §4.4）。

## 5. 典型样本（各自完整链）

- **T-34（59083 / 81244）**：见 §4.3。`#59083` 被 500 个模板用；`#81244` 只被 `#59083` 用；3 个 operator：`#94114`（共享）、`#94185`、`#94186`（仅 81244）。
- **9K33_OSA #18653（58995 / 81179）**：AppModel `#21048` → carrier `#34587` → template `#47466` → Operators[3] `#58995` → `#81179` → `#94114`/`#94115`/`#94115`。
- **BMP1 #18750（59041 / 81215）**：AppModel `#21706` → carrier `#35207` → template `#47932` → Operators[3] `#59041` → `#81215` → `#94114`/`#94115`/`#94115`。
- **2K22_Tunguska #18636（59060 / 81229）**：AppModel `#20913` → carrier `#34461` → template `#47374` → Operators[3] `#59060` → `#81229` → `#94114`/`#94115`/`#94115`。
- **唯一船 Unit_Type_62_Shangai #20292（59041 / 81215）**：AppModel `#30774` → carrier `#43675` → template `#55579` → **Operators[6] `#59041`** → `#81215`；模板 6 LOD、10 算子（4 个 Turret + SetToPose/MovementSound/Chassis/MovementFX/PointCloud/DegatFX）。
- **单 high 例外 Unit_HEMTT_E3 #113400（59060 / 81229）**：AppModel `#113403` → carrier `#113410` → template `#113414` → **Operators[2] `#59060`** → `#81229`；Selector `#18562` TDebugDepictionSelector，1 个 descriptor `#113415`（high、无 DisabledOperators），6 个算子：SetToPose #58991 / StateDBWriter #59316 / ChassisPorting #59060 / Wheels #58996 / MovementFX #58997 / MovementSound #59726。
- **T-34 的数值**：`SpringX/Y/Z=127/33.4/63`、`Damper=8.7/10.15/10`、`SpringDamperMultiplier=3.16`、`Noise=16.1×1.2`、`Max=.2/.1/.3`、`Force=5`、`Coef=15/30/20/20/25/20/20`、`NewMethod=True`。

## 6. 怎么用 / 怎么改

1. **找入口**：`/unit` 面包屑：单位 → Modules['ApparenceModel'] → Depiction → carrier → TDepictionTemplate → Operators[i] → 本类 → ChassisDescriptor → TGfxDescriptorChassis → 3 个 `_Operator`。按类或 `OperatorId='Chassis'` 找，不按下标（2..6）；找不到 debug 名是正常的。
2. **只改一架（标准链）**：以 T-34 为例，clone `#59083→C` → clone `#81244→D` → clone `D` 的 3 个 `_Operator`（#94114→O1、#94185→O2、#94186→O3）→ D 的三个 `Operator_*` 指 O1/O2/O3 → C.ChassisDescriptor=D → 模板 #53658 的 Operators[4] 指 C。模板 #53658 的入边只有 carrier #41578（1 条），所以只改该 item 即可，不用再克隆 carrier/module。
3. **只换预设（借用只读）**：clone operator→C，直接让 `C.ChassisDescriptor` 指向另一套现成 descriptor（如把 81179 换成 81215）。原 descriptor 不动，只读借用；若你改原 descriptor 的字段则会影响原共享组。**不要改原 operator/原 descriptor/原 _Operator**。
4. **调哪些字段**：弹簧/阻尼/噪声/响应系数在新 D 的 25 字段；上下/俯仰/侧倾的行程与阻尼在 O1/O2/O3 的 `Debattement_*`、`Attraction`、`Amortissement`；`SousMobileName` 保持 `'Chassis'`；`NewMethod` 不要盲改。`SpringDamperMultiplier` 是相对“整体手感”的安全旋钮（未实测）。
5. **LOD 开关**：1,259 个 TWreckage 模板的 mid/low/wrecked* 已含 `'Chassis'`，high 不含。要试：clone 该 `TDepictionDescriptor`，在 `DisabledOperators` 增/删 `'Chassis'`，再把模板 `DepictionAlternatives` 对应项改为 clone。**注意 8 个跨模板共享 descriptor**（§2.3）；若目标模板是 P4 Milan / UAZ-469 / T-72B / T-72B1，必须 clone 并改指对应 descriptor，否则会波及 2–4 架。
6. **校验**：① 原对象入度仍 303/222/235/500，`TGfxDescriptorChassis` 入度仍 1；② 94114/94115/94185/94186 入度仍 4/6/1/1；③ 每个模板仍恰 1 个本类，C.OperatorId='Chassis'；④ D 仍有 25/25 字段、3 个引用指克隆后的 O；⑤ 单位/模板 1,260 对 1,260 未变；⑥ T-34 模板仍 8 算子、6 个 descriptor。
7. **不要做**：不要在共享 operator 上直接改；不要只 clone 本类而让新 descriptor 的 `_Operator` 继续指原件；不要把 4 个预设当 UnitMovingType 的函数；不要期望 `Actions` 里有 'Chassis' 键；不要拿 `GameplayBBoxBoneName` 或 `DisabledOperators` 里的 'Chassis' 反推本类存在。

## 7. 主要坑（JSON `pitfalls` 共 20 条，这里是摘要）

- 不是模块，不在 `Modules` 里、无 ControllerName；只能在 `TDepictionTemplate.Operators` 里遇到。
- **4 个实例全共享**：#58995 303、#59041 222、#59060 235、#59083 500；唯一可改的安全办法是完整 clone 链，没有私有实例。
- **只 clone 本类不够**：descriptor 不共享（各 1 入边），但其 `_Operator` 指针共享（94114 4 入边、94115 6 入边）；只 clone operator 不换 descriptor 等于没改参数；只 clone descriptor 不 clone `_Operator` 会污染别组。
- `OperatorId` 继承且不唯一（4 个全 'Chassis'）；无 debug 名；不要当字典键。
- 下标不固定（2..6 全域），不要假设 [3]/[4]；有模板只有 high（#113414）、有船在第 6 位（#55579）。
- `DisabledOperators` 的 'Chassis' 是一般 `TWreckage` 模板的固定项（1,831 个 6-LOD 模板全部 5 个非 high 都有，包含 572 个无本类模板），**不是本类专属/存在证据**；high 为 0；禁用它是否有效未测。
- 'Chassis' 是通用骨骼名：`GameplayBBoxBoneName` 1,553 次、`SousMobileName` 4 次、`SousMobile` 1 次（对象 #99985）；不要见字面就当本类。
- 4 个预设有数值相同（58995 与 59083 共享弹簧组）也有 10 倍差（Force 0.4 vs 5；DamperY 6.2 vs 10.15；Coef 最高 vs 最低；pitch/roll 子算子阻尼 5 vs 6/8）；要整组抄，不要拿一个字段归一化。
- 预设不是 UnitMovingType 的函数：58995 290/303 轮式、59041 220/222 履带类、59060 全混合、59083 463/500 履带类但也有 37 个轮式；**不要按移动类型猜**。
- 两处文档坑：T34_SUSPENSION_ANALYSIS 的 Wheels #58996 不在 T-34；TGfxDescriptor.md L231 说 `_Operator` 不在 NDF（实际 4 对象）。
- 8 个 LOD descriptor 共享（P4 Milan/UAZ-469 ×4，#68078/9/81/82；T-72B/B1 ×2，#71064/5/67/68）——动 LOD 时要 clone。
- 原版 4/4 全填且 4 个签名全不同，没有空引用、缺字段、非本类目标样本；这些未知行为不要靠猜。
- 不可能靠改它提升移动/转向/伤害——NDF 静态上只有 `TDepictionTemplate.Operators` 入边；但“纯视觉”未游戏实测。
- 选 'Chassis' 作为骨骼名是硬约束（DATA_MODEL.md L273）；新模型没有该骨，悬挂可能无效。
- T-34 用 59083/81244（最大组），最小的 59041 也有 222 模板；被共享的 operator 随便改都会影响全组。

## 8. 实验规格（7 条全部 `not_run`；由 lead 统一测试通道执行；本次未启动游戏）

| ID | 做什么 | 预期 / 判读 |
|---|---|---|
| **CCP-T1** | 从 T-34 #19914 模板 #53658.Operators[4]=#59083 出发：clone #59083→C、#81244→D、D 的 3 个 _Operator（94114→O1、94185→O2、94186→O3）；D 三个 Operator_* 指 O1/O2/O3；仅 D.SpringX 127→1270（第二版 12.7）；C.ChassisDescriptor=D；#53658.Operators[4]=C。回读原入度 500/1/4/1/1 | 只有 T-34 起步/刹车/过坡的车体姿态明显改变，其余 499 架 #59083 组不动；原 #59083 入度仍 500、#81244 仍 1、94114/94185/94186 仍 4/1/1 → 共享面在 operator、逐层 clone 正确、SpringX 参与当前悬挂。无变化→改试 SpringDamperMultiplier 3.16→0.316 |
| **CCP-T2** | clone #59083→C（ChassisDescriptor 仍 #81244），只改 C.OperatorId `'Chassis'→'ChassisX'`；#53658.Operators[4]=C | 若 T-34 悬挂抖动消失或变化 → 引擎按 OperatorId 字符串绑定；照常→按类/下标/指针驱动，OperatorId 只标识 |
| **CCP-T3** | 克隆 T-34 high #70657→Dh，在其 `DisabledOperators`（原为空）加 `'Chassis'`，把模板的 high 指 Dh；另一臂克隆 mid #70658→Dm，删掉 `'Chassis'`，mid 指 Dm。分别看 high / mid 进游戏 | 加后近景悬挂消失、删后中景恢复 → DisabledOperators 的 `'Chassis'` 真能按骨骼/算子禁用；都无变化 → 只是通用占位/其它键生效 |
| **CCP-T4** | clone #58995（9K33 Osa 组，→81179）→C，只把 C.ChassisDescriptor 改指现成 #81215（BMP1 组，只读）；Unit_9K33_OSA #18653 的模板 #47466.Operators[3] 指 C | Osa 手感变成 81215 预设而 #59041 的 222 架不变 → descriptor 指针是活引用、可只换预设；不变 → 初始化时缓存 |
| **CCP-T5** | 按 T1 完整克隆 T-34 链后，把 D.SpringX→127000、Force→500、SpringDamperMultiplier→316（极端视觉），接回 #53658.Operators[4]；对比移动/转向/开火命中/伤害，回读原 #59083 入度 500 | 车体剧烈/异常抖动，但 Maxspeed/加速度/转向/命中/伤害与未克隆组一致 → 纯表现；若玩法数值变化或崩溃 → 需重估 |
| **CCP-T6** | clone #81244→D、#94185→O2；D.Operator_Rotate_Pente=O2；只改 O2.Debattement_Max 5→0 或 Amortissement 6→60；clone #59083→C、C.ChassisDescriptor=D、#53658.Operators[4]=C | 只有 T-34 的俯仰（上坡/刹车点头）幅度归零或阻尼明显变化、侧倾仍正常（O3 未动）→ 证实子算子语义和两层分指；无变化→再试 Debattement_Min→0、Attraction→0 |
| **CCP-T7** | clone #53658→T2（或直接用私有 #53658），删掉 Operators[4] #59083，其余 7 个 operator 保留；只让 T-34 用 T2 | 不再有弹簧/阻尼悬挂抖动（炮塔/履带/音效正常）→ 本类是唯一入口；仍抖动→另有来源（骨架/引擎硬编码） |

## 9. 未确认项（15 条完整见 JSON `open_questions`）

1. **OperatorId 的消费者**：无同名 Actions/ Tag；引擎是硬编码 `'Chassis'`、按 OperatorId 查表，还是只看类？改名后是否停用（CCP-T2）？
2. **DisabledOperators 的 `'Chassis'`**：1,831 个 6-LOD TWreckage 模板的 5 个非 high 全写（包括 572 个无本类者），high 从不写；另 1 个孤儿 #114918 只有 high；它禁用骨骼还是算子、是否有效未知（CCP-T3）。
3. **SpringX/Y/Z、DamperX/Y/Z 的单位/轴方向/公式**：X/Y/Z 是局部纵向/横向/垂直哪一轴？是否物理刚度？无文档、无逐条反汇编。
4. **SpringDamperMultiplier、SpringDamperMax*、NoiseGridSize/Height、Force、NewMethod 的公式**；NewMethod 全 True 无 False 对照；Force 只有 81179 是 0.4，其余 5.0。
5. **7 个 Coef_Sur_*/Coef_Bruit_* 的公式/单位**：坡度、侧倾、加速度、地形、噪声的混合方式未知。
6. **Debattement_Min/Max 的单位**（度/厘米）、Attraction/Amortissement 精确语义；`94114` 的 ±10 与 94185/86 的 ±5 是否分别为距离和角度？
7. **4 个预设按什么分**：58995 组轮式为主且 Force=0.4/Coef 最高；59041 组履带为主；59060 混合；59083 组履带为主且 _Operator 阻尼 6/8；是否按重量、重心、车长、车型或作者偏好？无质量字段可对。
8. **为什么 58995 与 59083 多项数值相同**（SpringX/Y/Z、DamperX、Multiplier、Noise 等）却分给不同组。
9. **为什么 Unit_Type_62_Shangai #20292（UnitMovingType=9）有 59041 且在 Operators[6]**？其它 31 艘没有。
10. **为什么 Unit_HEMTT_E3 #113400 用 TDebugDepictionSelector #18562、只 high 1 条、无 DisabledOperators**？开发残留还是特意调试？
11. **删掉本类会怎样**（现在全部 1259 个地面载具都有，无自然缺失样本；CCP-T7）；给无 Chassis 骨的飞机/船加它会怎样，未测。
12. **ChassisDescriptor 空/错类目标** 的引擎行为未知（原版全有效）；是否运行时缓存未知（CCP-T4）。
13. **纯视觉是否成立**：静态无玩法引用、rd_mod 称纯表现，但未实机（CCP-T5）；是否同时驱动瞄准/摄影机抖动静态看不出。
14. **8 个共享 LOD descriptor** 是模型同源（P4 Milan/UAZ-469、T-72B/B1 共用中低模/残骸）还是复制残留？只确认引用，不知道 MeshDescriptor 是否同 mesh。
15. **旧文档/版本差异**：`T34_SUSPENSION_ANALYSIS.md` 的 Wheels 与本轮数据冲突，`TGfxDescriptor.md` 的 RTTI-only 说法也冲突；docs 提到 NDF 131544，当前 everything.ndfbin 是 126,019 对象——引用前按当前数据复核。

## 10. 来源与复核

- **数据**：`data/reports/schema_reference.json` → `TCosmeticChassisPortingDesc`（objects=4；`ChassisDescriptor` ObjectReference 4/4、`OperatorId` TableString 4/4 sample `['10429']`）、`TGfxDescriptorChassis`（4；25 props 全 4/4）、`TGfxDescriptorChassis_Operator`（4；4 props 全 4/4）。`data/ndf/everything.ndfbin` 只读全量：126,019 对象 / 375 类 / 30,362 字符串；4 实例、4 个 descriptor、4 个 _Operator、入边 1,260、模板/单位 1,260/1,260、下标 128/681/423/27/1、`'Chassis'` 10,701 次、DisabledOperators 9,139、单位覆盖 1,259/1,259 地面 + 1 艘船。
- **深档交叉**：`TDepictionTemplate.md` L126（ChassisPorting 1,260）、L181（T-34 Operators[4]=#59083）、L266（#59083 500）、L290（改动提示）、L126–128（Operators 14,168/196 对象）；`TCosmeticRotorPortingDesc.md` / `TGfxDescriptorRotor.md`（同基类入口结构、OperatorId 继承、克隆政策）；`TCosmeticHingeOperatorDesc.md`；`TGfxDescriptor.md` L231（有冲突，见 §4.4）。
- **语法/手册**：`docs/modules/03-visual.md` L7–11 / L22–46 / L92–128；`docs/modules/00-overview.md` L55 / L60；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_AUTHORING_GUIDE.md` §3.7 / §4.5；`docs/UNIT_SCHEMA.md` L440 / L431 / L405；`docs/T34_SUSPENSION_ANALYSIS.md` §1–§4（Chassis、骨骼名硬约束；Wheels 冲突见 §4.5）；`TCapturableModuleDescriptor.md` L81–88 / `TCommandManagerModuleDescriptor.md` L191–215（UnitMovingType 值：2/3 轮、5 履、6 飞、7/8 两栖、9 船）。
- **社区（archive）**：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L219（「弹簧/阻尼/噪声网格，纯表现」）、L270–273（4+4；`Chassis` 骨骼名硬约束）；`archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md` 针对 Chassis/OperatorId/suspension/Spring/Damper **0 命中**；`archive/shelved/reverse_engineering/re_rtti.txt` L5661–5662 / L6163–6164 / L9769–9778 / L15495–15500；`archive/shelved/` 历史笔记未找到更深的 Chassis 字段语义。
- **EXE 静态（只读）**：`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`（30,103,040 B）的 RTTI/vtable/名称块扫描，见 §4.4；`%TEMP%` 脚本只读分析（未写入仓库）。**本轮未启动游戏、未改 NDF。**
- **web_search 2026-12-22**：`TGfxDescriptorChassis`、`TCosmeticChassisPortingDesc`、`SpringDamperMultiplier NoiseGridSize`、`Wargame Red Dragon modding Chassis SpringX` — 没有公开 schema 或字段数值语义；只返回泛化的 mod 页面。Google Docs《Modding guide wargame red dragon》抓取超时，未引用其内容；TK3600 cheat sheet 只涉及一般外观链。
- **可复算**：全量扫描 + 入边/出边 + 模板→carrier→module→unit 映射 + 字符串与 DisabledOperators 统计 + LOD descriptor 共享 + EXE RTTI/vtable。关键数：4 对象 / 2 属性 4/4 / 入边 1,260 / 模板 1,260 / 单位 1,260（1259 地面 + 1 船） / descriptor 4 / _Operator 4（入度 4/6/1/1） / 下标 128+681+423+27+1 / 'Chassis' 10,701 次 / DisabledOperators 9,139。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- web_search 2026-12-22：'TGfxDescriptorChassis' / 'TCosmeticChassisPortingDesc' / 'SpringDamperMultiplier NoiseGridSize' / 'Wargame Red Dragon modding Chassis SpringX' → 无公开 schema 或字段数值语义；只返回泛泛 mod 页面。Google Docs《Modding guide wargame red dragon》(https://docs.google.com/document/u/0/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic) 抓取超时，未引用内容；TK3600 cheat sheet 仅一般性外观链。
