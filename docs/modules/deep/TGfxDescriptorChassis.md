# TGfxDescriptorChassis · 图形描述符·车体悬挂（弹簧/阻尼 / 地形-加速-转向耦合 / 噪声网格 / 三路姿态算子）

> **状态**：`needs_test`（结构/计数/EXE 静态已完成；运行时语义未实测；10 条 tests 全 `not_run`） · **置信度**：确定（数据与 EXE 静态） / 字段语义为高置信推断
> **数据**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串）只读全量重算；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig` 只读静态（PE32 i386，imagebase 0x400000）。**未启动游戏、未改 NDF。**
> **一句话**：车体“程序化姿态”的参数表——给 `Chassis` 骨配三轴弹簧-阻尼、地形/加速/转向耦合、噪声网格，再向三个 `TGfxDescriptorChassis_Operator` 要行程/回中/阻尼；**不是**车轮/履带/网格配置。

---

## 0. 一句话

`TGfxDescriptorChassis` 有 4 个匿名预设（#81179 / #81215 / #81229 / #81244）。它通过 `TCosmeticChassisPortingDesc`（`OperatorId='Chassis'`）挂进 1,260 个 `TDepictionTemplate.Operators`，覆盖 1,260 个地面单位（全库 2,204 个 `TUniteAuSolDescriptor` 的 57.2%；1,832 个带主外观模块的 68.8%）。**它不是“轮子/履带格式”**：不引用任何 mesh、轮/履带 operator 或逐轮配置；它只给车体骨（`SousMobileName='Chassis'`）配弹簧-阻尼姿态动画。原版只在 **high LOD** 启用，mid / low / wrecked 的 `DisabledOperators` 基本都含 `'Chassis'`。

```text
TUniteAuSolDescriptor (局内地面单位)
  └ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor
        └ Depiction → TTimelyReceiverFactoryCarrier
              └ DepictionTemplate
                    └ Operators[i] → TCosmeticChassisPortingDesc { OperatorId='Chassis', ChassisDescriptor → … }
                          └ TGfxDescriptorChassis
                                ├ Operator_Translate_Vertical → TGfxDescriptorChassis_Operator
                                ├ Operator_Rotate_Pente       → TGfxDescriptorChassis_Operator
                                └ Operator_Rotate_Roulis      → TGfxDescriptorChassis_Operator
```

结构/取值/引用/EXE 注册 = 确定；**以下语义（扭矩方向、量纲、公式）是按法文字面 + 字段分组 + EXE 结构推断的，未在游戏内验证**。凡“推测”均见 §10 `open_questions`。

---

## 1. 数据速览

| 项 | 值 |
|---|---|
| 实例 | **4**：`#81179`、`#81215`、`#81229`、`#81244` |
| 声明属性 / 填充 | **25 / 25**（20 Float32 + 1 Bool + 1 TableString + 3 ObjectReference）；4 个实例每个都 25/25 填满 |
| 命名 | 4 个 `top=True` 但**全都没有 `ClassNameForDebug`，也没有 `_ShortDatabaseName`**（只能按 id 认） |
| 出边 | **12** 条 `ObjectReference`，全指向 4 个 `TGfxDescriptorChassis_Operator`（4 + 6 + 1 + 1） |
| 入边 | **4** 条，全来自 `TCosmeticChassisPortingDesc.ChassisDescriptor`（4 个 cport 各 1 条，1:1，不共享） |
| 经 cport 覆盖的模板 | **1,260 / 5,175**（24.35%）：303 / 222 / 235 / 500 |
| 覆盖的单位 | **1,260 / 2,204** `TUniteAuSolDescriptor`（57.2%）；有主外观模块的 1,832 个中 **1,260**（68.8%） |
| 模板→载体→外观模块→单位 | 在 4 组内严格 **1:1**，合计 1,260；四组两两交集 0 |
| T-34/85M | `#81244`（经 template `#53658`，Operators[4] `#59083`） |
| Operator 类 | `TGfxDescriptorChassis_Operator`：4 实例、4 个 NDF 使用属性；`Debattement_Center`/`Offset` 是 EXE-only |
| 关键差异 | #81179 的 `Force=0.4` 而其余 3 组 =5.0（12.5×）；#81244 把 pitch/roll 拆成两个独立 operator；#81179/#81244 的弹簧数值完全同源 |

**最省事的定位**：`Unit_* → ApparenceModel → Depiction → DepictionTemplate → Operators[i] 中的 TCosmeticChassisPortingDesc（OperatorId='Chassis'）→ ChassisDescriptor → TGfxDescriptorChassis`。

---

## 2. 25 个声明属性

> `schema_reference.json` 的 `meaning` 是自动直译（如 `Force`→“强制”、`NewMethod`→“newmethod”），不能当定义。下表 meaning 的语义推断基于法文原名（pente=坡度/纵倾、roulis=侧倾、bruit=噪声、ressort=弹簧、débattement=行程、amortissement=阻尼、attraction=回中/吸引）与 EXE 字段分组。

### 2.1 四实例取值全表

顺序固定为 **#81179 / #81215 / #81229 / #81244**：

| 属性 | 类型 | #81179 | #81215 | #81229 | #81244 |
|---|---|---:|---:|---:|---:|
| SousMobileName | TableString | Chassis | Chassis | Chassis | Chassis |
| Coef_Sur_Pente_Relation_Acceleration | Float32 | 30.0 | 20.0 | 20.0 | 15.0 |
| Coef_Sur_Roulis_Relation_Rotation | Float32 | 40.0 | 40.0 | 40.0 | 30.0 |
| Coef_Sur_Pente_Relation_Terrain | Float32 | 50.0 | 25.0 | 25.0 | 20.0 |
| Coef_Sur_Roulis_Relation_Terrain | Float32 | 50.0 | 25.0 | 25.0 | 20.0 |
| Coef_Bruit_Sur_Ressort | Float32 | 60.0 | 50.0 | 50.0 | 25.0 |
| Coef_Bruit_Sur_Pente | Float32 | 40.0 | 40.0 | 40.0 | 20.0 |
| Coef_Bruit_Sur_Roulis | Float32 | 40.0 | 40.0 | 40.0 | 20.0 |
| Operator_Translate_Vertical | ObjectReference | #94114 | #94114 | #94114 | #94114 |
| Operator_Rotate_Pente | ObjectReference | #94115 | #94115 | #94115 | #94185 |
| Operator_Rotate_Roulis | ObjectReference | #94115 | #94115 | #94115 | #94186 |
| NewMethod | Bool | True | True | True | True |
| SpringX | Float32 | 127.0 | 137.5 | 125.0 | 127.0 |
| SpringY | Float32 | 33.4 | 122.9 | 108.4 | 33.4 |
| SpringZ | Float32 | 63.0 | 63.0 | 63.0 | 63.0 |
| DamperX | Float32 | 8.7 | 6.7 | 6.2 | 8.7 |
| DamperY | Float32 | 6.2 | 6.2 | 6.7 | 10.15 |
| DamperZ | Float32 | 10.0 | 10.0 | 10.0 | 10.0 |
| SpringDamperMultiplier | Float32 | 3.16 | 1.86 | 2.56 | 3.16 |
| NoiseGridSize | Float32 | 16.1 | 12.1 | 11.1 | 16.1 |
| NoiseGridHeight | Float32 | 1.2 | 0.8 | 1.2 | 1.2 |
| SpringDamperMaxX | Float32 | 0.3 | 0.2 | 0.2 | 0.2 |
| SpringDamperMaxY | Float32 | 0.3 | 0.1 | 0.1 | 0.1 |
| SpringDamperMaxZ | Float32 | 0.3 | 0.3 | 0.3 | 0.3 |
| Force | Float32 | 0.4 | 5.0 | 5.0 | 5.0 |

- 浮点在存储里是 Float32：`10.15` 存成 `10.149999618530273`，`33.4` 存成 `33.400001525878906`。用十进制近似值写回即可。
- `SousMobileName` 的 schema_reference `samples` 显示的是 **`10429`（字符串表索引）**，解码后才是 **`Chassis`**。
- 4 个实例的 `SousMobileName` 都是 `Chassis`，`NewMethod` 都是 `True`；20 个 Float32 没有 NaN/Inf，值分布只有 1–3 个不同值（高度手工预设）。

### 2.2 分组读法（推测）

**A. 目标骨 — `SousMobileName='Chassis'`**
- 受程序化姿态驱动的车体子骨；与 `TApparenceModelModuleDescriptor.GameplayBBoxBoneName='Chassis'` 同名。
- EXE 侧它是基类 `TGfxDescriptorBoneOperatorBase` 的字段（+0x0c）。T-34 的 rig 文档里根骨写作小写 `chassis`，NDF 值是大写 `Chassis`；大小写敏感性未测。
- 改模型/骨架时，此名必须在新骨架存在，否则预期整段动画静默失效。

**B. 姿态耦合 7 项**

| 字段 | 输入的姿态通道 | 解释（推测） |
|---|---|---|
| Coef_Sur_Pente_Relation_Acceleration | pente（纵倾/俯仰） | 加速度（起步/刹车/转向）→ 俯仰幅度 |
| Coef_Sur_Pente_Relation_Terrain | pente | 地形坡度/颠簸 → 俯仰幅度 |
| Coef_Sur_Roulis_Relation_Rotation | roulis（侧倾） | 转向/旋转 → 侧倾幅度 |
| Coef_Sur_Roulis_Relation_Terrain | roulis | 地形横坡/颠簸 → 侧倾幅度 |
| Coef_Bruit_Sur_Ressort | 弹簧/垂向 | 叠加噪声强度 |
| Coef_Bruit_Sur_Pente | 纵倾 | 叠加噪声强度 |
| Coef_Bruit_Sur_Roulis | 侧倾 | 叠加噪声强度 |

模式：**#81179 的 7 个系数全是最大档**（30/50/50/40/60/40/40）；#81215 与 #81229 完全相同（20/25/25/40/50/40/40）；#81244 最低（15/20/20/30/25/20/20）。地形→pitch 与 地形→roll 两项的 4 组值完全一致（50/25/25/20），像是成对调的。

**C. 弹簧/阻尼/限幅/力 13 项**

- 三轴刚度：`SpringX` 125–137.5、`SpringY` 33.4–122.9、`SpringZ` 四组恒 63。
- 三轴阻尼：`DamperX` 6.2–8.7、`DamperY` 6.2–10.15、`DamperZ` 四组恒 10。
- 整体：`SpringDamperMultiplier` 3.16 / 1.86 / 2.56 / 3.16。
- 限幅：`SpringDamperMaxX/Y/Z` 只有 0.2/0.1/0.3 与 0.3/0.3/0.3 两种组合（#81179 全 0.3；其余三组 0.2/0.1/0.3）。
- 力：`Force` 只有 #81179=0.4、其余 5.0。
- **#81179 与 #81244 的 SpringX/Y/Z、SpringDamperMultiplier 3.16、NoiseGridSize 16.1、NoiseGridHeight 1.2 完全相同**；差别在 DamperY（6.2→10.15）、MaxX/MaxY、Force（0.4→5.0）、全部 7 个耦合系数，以及 operator（#81244 拆开并提高阻尼）。像是同一底盘预设按“轻轮式”与“坦克”手工派生。
- **#81215 与 #81229 的 7 个耦合系数与 Max 三值完全一致**；区别只在 SpringX/Y、DamperX/Y、Multiplier（1.86 vs 2.56）、NoiseGrid（12.1/0.8 vs 11.1/1.2）。
- 轴映射（X/Y/Z 究竟对应横/纵/垂）**未实测**；`SpringZ` 恒 63 但 `Translate_Vertical` 的行程是 ±10，量纲不同，不要按字面解释成“米/度”。

**D. 三路输出算子 3 项**

`Operator_Translate_Vertical` → 垂向位移；`Operator_Rotate_Pente` → 纵倾旋转；`Operator_Rotate_Roulis` → 侧倾旋转。指向的 4 个 `TGfxDescriptorChassis_Operator` 共享关系：

| operator | 入边 | 谁引用 | Debattement_Min/Max | Attraction | Amortissement |
|---|---:|---|---:|---:|---:|
| #94114 | 4 | 4 个 chassis 的 `Operator_Translate_Vertical` | −10.0 / +10.0 | 10.0 | 5.0 |
| #94115 | 6 | #81179/#81215/#81229 的 pitch **和** roll | −5.0 / +5.0 | 10.0 | 5.0 |
| #94185 | 1 | 仅 #81244 的 `Operator_Rotate_Pente` | −5.0 / +5.0 | 10.0 | 6.0 |
| #94186 | 1 | 仅 #81244 的 `Operator_Rotate_Roulis` | −5.0 / +5.0 | 10.0 | 8.0 |

- `TGfxDescriptorChassis_Operator` 是独立类（4 个 NDF 字段），不在本类 25 个声明属性里；它自己的 EXE 注册还有 NDF 未用的 `Debattement_Center`、`Offset`（见 §6）。
- `Attraction`=回中/吸引强度、`Amortissement`=阻尼、`Debattement`=行程（±）是词义推断；**单位未知**（旋转的 ±5 可能是度，也可能不是；垂向的 ±10 更不一定是厘米）。
- #81244 的纵倾阻尼 6、侧倾阻尼 8 分设，其他 3 组共用一个 5（pitch 与 roll 完全一样）。

**E. `NewMethod`（Bool，4/4=True）**
- 按名推测是“新方法”开关（新弹簧/噪声积分或新行为分支），全库没有 False 样本，无法对照。**保持 True**。

---

## 3. 四个实例 / 四组

| chassis | cport（入边） | 模板 | 单位 | 三算子 (translate / pitch / roll) | 代表单位 |
|---:|---:|---:|---:|---|---|
| #81179 | #58995 (303) | 303 | 303 | 94114 / 94115 / 94115 | M998 Humvee、UAZ-469、BRDM-2、M270 MLRS、9K33 OSA |
| #81215 | #59041 (222) | 222 | 222 | 94114 / 94115 / 94115 | BMP-1、BMP-2、M113A3、M727 Hawk、M901 TOW |
| #81229 | #59060 (235) | 235 | 235 | 94114 / 94115 / 94115 | Marder 1、BTR-60PB、BTR-80、Ural-375D、M2 Bradley |
| #81244 | #59083 (500) | 500 | 500 | 94114 / 94185 / 94186 | **T-34/85M**、T-55A、T-80U、Leopard 1A4、Leopard 2A5、2S19 Msta-S |

- 4 个实例都是 `top=True`、无名、无 `_ShortDatabaseName`；没有官方“类别名”可从数据读。
- 按可达单位的观察（**不是官方分类**）：#81179 以轮式轻装甲/侦察/轮式防空为主；#81215 以履带轻装甲/IFV 为主；#81229 轮履混编（BTR、Marder、卡车、Bradley）；#81244 为主战坦克/自行火炮/重装甲（含 T-34/85M）。
- 与 Wheels/Tracks 共现（同一模板的其它 Operators，不是引用）：1,260 个模板中 **487 个有 Wheels、776 个有 Tracks**，恰等于全库这两类 operator 的总数 → **所有带轮/履带算子的模板都有 ChassisPorting**。4 个模板两者同时有（`Unit_OT_M5_Internacional #52108`、`Unit_Zachlam #55018`、`Unit_OT_810 #52100`、`Unit_OT_810_APC #52104`），1 个两者都无（`Unit_Type_62_Shangai #55579`）。
- 唯一 `TDebugDepictionSelector` 例外：`Unit_HEMTT_E3 #113400 → app #113403 → carrier #113410 → template #113414`（Operators[2] → #59060 → #81229）；它只配 high 备选，所以 mid/low 的 Chassis 禁用统计少 1。
- 全库 1,832 个带主外观模块的单位中，1,260 个有本类；其余 572 个有主外观模块但无本类；另 372 个单位无主外观模块（合计 2,204）。

---

## 4. 引用关系

### 4.1 出边：12 条，全是 `TGfxDescriptorChassis_Operator`

- `Operator_Translate_Vertical` → **#94114 ×4**
- `Operator_Rotate_Pente` → **#94115 ×3**（#81179/#81215/#81229）+ **#94185 ×1**（#81244）
- `Operator_Rotate_Roulis` → **#94115 ×3**（同上，**同 6 条入边**）+ **#94186 ×1**（#81244）

除此之外**没有**出边：没有 mesh / LOD / 模板 / cport / Wheels / Tracks / Happening / 模块引用。

### 4.2 入边：4 条，只有 `TCosmeticChassisPortingDesc.ChassisDescriptor`

| cport | OperatorId | ChassisDescriptor | 被多少 TDepictionTemplate.Operators 引用 |
|---:|---|---:|---:|
| #58995 | Chassis | #81179 | 303 |
| #59041 | Chassis | #81215 | 222 |
| #59060 | Chassis | #81229 | 235 |
| #59083 | Chassis | #81244 | 500 |

- 全库扫描（含 List/MapList/Map 的键与值）后，本类入边只有这 4 条，每个 chassis 的入度 = 1。
- 1,260 条模板→cport 边、1,260 个互不重叠模板；**没有模板同时含 2 个 ChassisPorting**。
- **不能**把 `TGfxDescriptorChassis` 直接放进 `TDepictionTemplate.Operators`：这个位置的该类型是 `TCosmeticChassisPortingDesc`，它再经 `ChassisDescriptor` 指向本类。

### 4.3 往上的 1:1 链（在本类 4 组内实测）

1,260 个 `TDepictionTemplate` → 1,260 个 `TTimelyReceiverFactoryCarrier` → 1,260 个 `TApparenceModelModuleDescriptor`（`Depiction`）→ 1,260 个 `TUniteAuSolDescriptor`（Modules 里的直接 `ApparenceModel` 模块）。每一步每层对象都恰被 1 条引用。

- 例：`Unit_M998_Humvee #19487 → app #26098 → carrier #39315 → template #51545 Operators[3] → #58995 → #81179`
- 例：`Unit_BMP1 #18750 → #21706 → #35207 → #47932 Operators[3] → #59041 → #81215`
- 例：`Unit_Marder_1 #19521 → #26286 → #39494 → #51701 Operators[3] → #59060 → #81229`
- 例：`Unit_T34_85M #19914 → #28611 → #41578 → #53658 Operators[4] → #59083 → #81244`

### 4.4 共享矩阵（改前必看）

| 层 | 共享程度 | 影响面 |
|---|---|---|
| TGfxDescriptorChassis 自身 | 每个入度 1，**不共享**；但一个 chassis 被整组所有模板共用 | 原地改一个 chassis = 改整组 303 / 222 / 235 / 500 个单位 |
| TCosmeticChassisPortingDesc | 303 / 222 / 235 / 500 | 原地改 cport = 改整组 |
| TDepictionTemplate / carrier / ApparenceModel / unit | 本组内 1:1（各 1,260 个） | 模板 Operators[i] 可原地改（只影响该单位） |
| Operator #94114 | 4 个 chassis（1,260 单位） | 全库所有有本类的车 |
| Operator #94115 | 3 个 chassis × pitch+roll（6 条入边，760 单位） | #81179/#81215/#81229 全受影响，pitch 与 roll 一起变 |
| Operator #94185 / #94186 | 仅 #81244（各 1 条入边，但仍服务 500 单位） | T-34 所在组全部 |

### 4.5 LOD 里的 `'Chassis'`

- 1,260 个模板中：**high 描述符的 `DisabledOperators` 全部不含 `'Chassis'`**；mid / low / wreckedhigh / wreckedmid / wreckedlow 各有 **1,259** 个模板含 `'Chassis'`。唯一例外见 §3 的 #113414（只有 high）。
- T-34：high `#70657` 的 `DisabledOperators` 空；mid `#70658`（11 个名字里含 `Chassis`/`Tracks`/`Wheels`/`chaleur…`）、low `#70659` 与 3 个 wrecked 描述符（14 个）都禁用它。
- 这说明**原版程序化悬挂只在最高 LOD 运行**；`OperatorId='Chassis'` 与 `DisabledOperators` 里的同名项按字符串配对（推测）。要让 mid/low 也动，删对应描述符的 `'Chassis'`（GFC-T8）。

### 4.6 不要误连

- `TCosmeticWheelsOperatorDesc`（487）/ `TCosmeticCaterpillarTrackOperatorDesc`（776）：同模板的另外算子，**不被本类引用**。
- `TGfxDescriptorBoneOperator`（BoneOperator，EXE 里的另一个类；字段 Elastic/Operation/Axe/Debattement_Min/Center/Max/Offset/Bruit/Attraction/Amortissement）与 `TGfxDescriptorBoneOperatorBase`：EXE 继承线，**NDF 无引用边**。本类 EXE 基类是 **BoneOperatorBase**；`TGfxDescriptorChassis_Operator` 的 EXE 基类是 **TBaseClass**。
- `TGfxDescriptor`（GFx 反馈标签族）/ `TGfxDescriptorPorteur`（载体）/ `TGfxDescriptorRotor`：同名前缀族，与本类无引用关系。
- `TCosmeticChassisPortingDesc` 的深档本轮尚未交付（开始时文件名不存在），本档所有 cport 事实来自 NDF 重算 + `TDepictionTemplate` 深档交叉，未与它逐字段核对。

---

## 5. 典型样本链（T-34/85M）

`Unit_T34_85M #19914`（`TUniteAuSolDescriptor`，`Modules['ApparenceModel']` 直挂 `#28611`）：

```text
#19914 Unit_T34_85M
  → TApparenceModelModuleDescriptor #28611 { ControllerName MainApparenceController,
       Depiction → #41578, PickableObject True, GameplayBBoxBoneName 'Chassis',
       DefaultMultiRenderTypeMaterialPack → TRAN CommonTexture_MotherCountryFlag_CHI }
  → TTimelyReceiverFactoryCarrier #41578 { DepictionTemplate → #53658 }
  → TDepictionTemplate #53658
       Operators[8] = [SetToPose #58991, Turret #59082, Turret #58993, StateDBWriter #59334,
                       **ChassisPorting #59083**, CaterpillarTrack #59042,
                       MovementFX #58997, MovementSound #59203]
  → TCosmeticChassisPortingDesc #59083 { OperatorId 'Chassis', ChassisDescriptor → #81244 }
  → TGfxDescriptorChassis #81244
       SousMobileName 'Chassis'
       7 个耦合系数 = 15 / 30 / 20 / 20 / 25 / 20 / 20
       Spring = (127.0, 33.4, 63.0)   Damper = (8.7, 10.15, 10.0)   Multiplier 3.16
       NoiseGridSize 16.1 / NoiseGridHeight 1.2
       SpringDamperMax = (0.2, 0.1, 0.3)   Force 5.0   NewMethod True
       Operator_Translate_Vertical → #94114  (−10..10, Attraction 10, Amortissement 5)
       Operator_Rotate_Pente       → #94185  (−5..5,  Attraction 10, Amortissement 6)
       Operator_Rotate_Roulis      → #94186  (−5..5,  Attraction 10, Amortissement 8)
```

- #94114 是 4 个 chassis 共用的；#94185/#94186 只属于 #81244。
- #53658 的入边只有 #41578（1 条）；#41578 入边只有 #28611；#28611 被 #19914 的 Modules 引用。沿链 1:1。
- T-34 的 high LOD descriptor `#70657` 的 `DisabledOperators` 为 0；mid `#70658`/low `#70659` 等含 `Chassis`。所以**只有 high 会跑这套悬挂**。
- 单位 NDF 里没有逐轮定义；T-34 的轮组（`roue_elev_d1..d7` / `roue_d1..d6`）是引擎按硬编码骨骼名 + 骨架父子/权重决定的（`docs/T34_SUSPENSION_ANALYSIS.md`）。本类只驱动车体整体姿态。

另外三个组各一个样本链见 §4.3。全量数值矩阵见 `data/modules/deep/TGfxDescriptorChassis.json` 的 `value_matrix`。

---

## 6. EXE 静态证据（未启动游戏）

**类名/注册路径**

- `TGfxDescriptorChassis` 字符串 VA `0x1990114`（file 0x158f514），唯一 xref `0x958723`（class factory push）。getter `0x9586c0`，alloc **0x70 B**，类描述符/typeinfo `0x95e010`。ctor thunk `0x95f360` → 属性注册函数 **`0x960150`**（0x960150–0x9603ae 逐个 push 字段名）。
- `TGfxDescriptorChassis_Operator` 字符串 VA `0x19900f4`（file 0x158f4f4），xref `0x9587d3`；getter `0x958770`，alloc **0x24 B**，class descriptor `0x95e0d0`；ctor thunk `0x95f3a0` → 注册 **`0x9603c0`**（0x9603c0–0x96045e）。
- **继承**：`TGfxDescriptorChassis` 的基类是 `TGfxDescriptorBoneOperatorBase`（getter 0x958610，alloc 0x10 B，注册 0x960120；唯一字段 `SousMobileName` @0x0c）；`TGfxDescriptorChassis_Operator` 的基类是 `TBaseClass`（getter 0x557e30）。`TGfxDescriptorBoneOperator`（getter 0x958560，注册 0x960010）同基类但与本类无关。

**属性偏移（0x960150 注册的 push 顺序）**

| 属性 | 偏移 | 属性 | 偏移 |
|---|---:|---|---:|
| SousMobileName（基类） | 0x0c | DamperX | 0x3c |
| Coef_Sur_Pente_Relation_Acceleration | 0x10 | DamperY | 0x40 |
| Coef_Sur_Roulis_Relation_Rotation | 0x14 | DamperZ | 0x44 |
| Coef_Sur_Pente_Relation_Terrain | 0x18 | SpringDamperMultiplier | 0x48 |
| Coef_Sur_Roulis_Relation_Terrain | 0x1c | SpringDamperMaxX | 0x4c |
| Coef_Bruit_Sur_Ressort | 0x20 | SpringDamperMaxY | 0x50 |
| Coef_Bruit_Sur_Pente | 0x24 | SpringDamperMaxZ | 0x54 |
| Coef_Bruit_Sur_Roulis | 0x28 | NoiseGridSize | 0x58 |
| NewMethod | 0x2c | NoiseGridHeight | 0x5c |
| SpringX | 0x30 | Force | 0x60 |
| SpringY | 0x34 | Operator_Translate_Vertical | 0x64 |
| SpringZ | 0x38 | Operator_Rotate_Pente | 0x68 |
| | | Operator_Rotate_Roulis | 0x6c |

**Operator（0x9603c0）字段偏移**：Debattement_Min 0x0c、**Debattement_Center 0x10**、Debattement_Max 0x14、**Offset 0x18**、Attraction 0x1c、Amortissement 0x20。

- 类型注册 helper（按调用处与 NDF 类型对照）：0x544860=Float32、0x545460=Bool、0x94eb80=ObjectReference、0x94e600=TableString。
- **EXE-only**：`Debattement_Center`、`Offset` 只被注册，不在 `everything.ndfbin` 的 1,996 个属性名中（全库 0 使用）；`Elastic`/`Operation`/`Axe`/`Bruit` 属无关的 BoneOperator。NDF 严格 schema 写不进这些字段，不要加到编辑器属性表里。
- EXE 注册的 24 个自有字段名 + 基类 1 个 `SousMobileName`，与 NDF 的 25 个使用属性完全一致 → 没有 EXE-only 的“本类专属”字段（operator 有 2 个）。
- 类注册函数地址在可执行文件里以 `push imm` 等常量形式出现，被 `re_xrefs.pkl` 收录；`re_rtti.txt` 有对应 `.?AVTGfxDescriptorChassis@Eugen@@` / `.?AVTGfxDescriptorChassis_Operator@Eugen@@` 条目。RTTI 的 mangled 名在 .data 的另一处（file offset 0x1A89FA0 / 0x1A89F98，即 RVA 0x1A8ABA0 / 0x1A8AB98），不要和 .rdata 的属性名字符串混。

**还没做**：没有反汇编定位“谁读这些 `+0x30..+0x60` 字段、谁更新 `Chassis` 骨”，所以 **公式/单位/轴映射仍是推断**（见 §10）。这与 TGfxDescriptorRotor 深档中做到的“更新函数级”分析不同。

---

## 7. 怎么用 / 怎么改

### 7.1 找到它

`Unit_* → TUniteAuSolDescriptor.Modules['ApparenceModel']（TApparenceModelModuleDescriptor）→ Depiction → TTimelyReceiverFactoryCarrier → DepictionTemplate → Operators[] 里 TCosmeticChassisPortingDesc（OperatorId='Chassis'）→ ChassisDescriptor → TGfxDescriptorChassis → 3 个 operator`。查找时用对象 id（chassis 名字为空）。

### 7.2 单改一辆车（以 T-34 为例）

1. clone `#59083`（TCosmeticChassisPortingDesc）：**cport 是第一个共享层**（被 500 个模板用）。
2. #53658 的 `Operators[4]` 从 #59083 改指 clone cport（模板/carrier/appmodule/unit 在组内 1:1，可只改指针；想完全保险可整链 clone）。
3. clone `#81244` → clone cport 的 `ChassisDescriptor` 指它。
4. 要改 operator：clone `#94114`（4 组共享，必 clone）/`#94185`/`#94186`（只有 #81244，但也覆盖 500 单位；想只改 T-34 也要 clone）；把 clone chassis 的 3 个 `Operator_*` 指向 clone。
5. 改字段（一次一个），进高 LOD 看效果。

### 7.3 想改什么 → 候选字段（都要实测）

| 想要 | 先试（推测） | 说明 |
|---|---|---|
| 整体弹动更小/更硬 | `SpringDamperMultiplier` ↓ 或 `Spring*` ↑、`Damper*` ↑ | 倍率是最“全局”的候选；无单位，先用 ±50% 步进 |
| 回稳更快/少余震 | `DamperX/Y/Z` ↑ | X/Y/Z 轴向映射未测；先动最大的一组 |
| 刹停点头更少 | `Coef_Sur_Pente_Relation_Acceleration` ↓ | |
| 越野时车体更稳 | `Coef_Sur_Pente_Relation_Terrain`、`Coef_Sur_Roulis_Relation_Terrain` ↓ | 两项原版总是同值 |
| 转向侧倾更小 | `Coef_Sur_Roulis_Relation_Rotation` ↓ | |
| 怠速抖动更小/没有 | `Coef_Bruit_Sur_*` ↓、`NoiseGridHeight` ↓、`Force`? | 先 3 个 Coef_Bruit 一起归零；NoiseGridSize 管尺度 |
| 俯仰/侧倾摆幅 | operator 的 `Debattement_Min/Max`（±5） | 单位未知；先 ±1 |
| 俯仰/侧倾回中速度/阻尼 | operator 的 `Attraction`/`Amortissement` | #81244 的 pitch=6、roll=8 可分开调 |
| mid/low LOD 也有悬挂 | 删对应 `TDepictionDescriptor.DisabledOperators` 的 `'Chassis'` | 其它 10–13 个名字保留；GFC-T8 |
| 换新模型/骨架 | `SousMobileName` 必须对上骨名，`GameplayBBoxBoneName` 同步 | 两者同名 'Chassis' |

### 7.4 不要这么做

- 别直接改 #94114/#94115（影响 1,260 / 760 个单位）。
- 别把 `TGfxDescriptorChassis` 直接塞进 `TDepictionTemplate.Operators`。
- 别把 25 个字段以外的名字写进本类（NDF 严格 schema）；`Debattement_Center`/`Offset` 是 operator 的 EXE-only 字段，写不进。
- 别在没 clone 的情况下改 cport / chassis（#59083 被 500 个模板共用）。
- 别指望它改逐轮悬挂（那是骨架+硬编码骨名）；别把它和 `TCosmeticWheelsOperatorDesc`/`TCosmeticCaterpillarTrackOperatorDesc` 混为一谈。

---

## 8. 坑（精简；完整 18 条见 JSON `pitfalls`）

1. **不是轮/履带/网格配置**：25 个字段无任何轮、履带、mesh、LOD、FX 名称；轮/履带是同一模板里另两个 operator。
2. **4 个实例都没有名字**（无 `ClassNameForDebug`，无 `_ShortDatabaseName`），只能记 id；别拿 WSD 的 `GfxDescriptorChassis_HeavyTank` 去查（NDF/EXE 均无此串）。
3. 必须经 `TCosmeticChassisPortingDesc`（OperatorId='Chassis'）接入；**不能直接放入 Operators**。
4. **共享从 cport 开始**：303/222/235/500 个模板；#94114 全 4 组、#94115 3 组 pitch+roll、#94185/#94186 只 #81244 但各服务 500 单位。改前 clone。
5. 模板/载体/外观模块/单位在 1,260 组内是 1:1，可改模板的 Operators[i] 指针；cport 必须 clone。
6. `'Chassis'` 在 1,259 个模板的 mid/low/wrecked 里被 `DisabledOperators` 禁用 → 原版只 high 生效；#113414 例外（只有 high）。
7. `SousMobileName`='Chassis' vs T-34 rig 文档小写 `chassis`：大小写敏感性未测；骨架没有该骨则动画不生效。
8. `Debattement_Center`/`Offset` 是 EXE-only；NDF 1,996 个属性名里没有，写不进。
9. `SousMobileName` 的 schema_reference 样本 `10429` 是字符串索引，真实值 `Chassis`。
10. 只有 `NewMethod=True` 的样本；不要为“省性能”改 False（未验）。
11. 浮点是 Float32 存储（10.15→10.1499996）；用近似十进制写回。
12. 不要让 `Debattement_Min > Debattement_Max`；原版 min<0<max。`Attraction`/`Amortissement` 归零的后果未知（可能发散）。
13. `SpringDamperMultiplier`、`Force` 都像全局增益；一次只改一个，否则无法归因。
14. 四组只是手工预设，**不是按轮/履带自动分配**：所有带 Wheels/Tracks 的模板都另有 ChassisPorting，但四组内既有轮式也有履带（#81244 有 37 个轮式模板）。不要自动推导“轮式=#81179”。

---

## 9. 实验规格（全部 `not_run`，由 lead 统一测试通道执行；本子 Agent 未启动游戏）

| ID | 怎么测 | 判读 |
|---|---|---|
| GFC-T1 | clone T-34 链；只把 clone chassis 的 `SpringDamperMultiplier` 3.16→6.32（2×）；高 LOD 行驶/过坎对比 | 有变化=该字段生效；无变化=不是总倍率/被别的东西主导 |
| GFC-T2 | 同 clone；逐项：SpringY 33.4→122.9；DamperY 10.15→6.2；MaxY 0.1→0.3；Force 5→0.4 | 看哪项主控幅度/回稳/限幅 |
| GFC-T3 | clone #94185/#94186；A: Debattement ±5→±1；B: Amortissement 6/8→30；C: 非对称 [−1,+2]；D: Attraction 10→0/100 | 验证行程单位、阻尼、钳制；A 无效则说明不是简单限幅 |
| GFC-T4 | 备份后改共享 #94114 Attraction 10→0；看 T-34 / Humvee / BMP1 / Marder 四车是否都变；再改 #94115 Amortissement→20 看前 3 组变、T-34 不变 | 证实共享范围 |
| GFC-T5 | clone T-34 chassis；SousMobileName 改 `chassis`（小写）与 `ChassisX`（不存在） | 证骨骼绑定 + 大小写敏感性 |
| GFC-T6 | clone；NewMethod True→False；另 Force→0、MaxZ→0、SpringZ→126 | 探新方法分支/极端值行为 |
| GFC-T7 | clone；A: NoiseGridHeight→0 且 3 个 Coef_Bruit→0；B: NoiseGridSize→1 或 50；C: 只把 Coef_Bruit_Sur_Ressort→0 | 看静止怠速抖动是否消失/变尺度 |
| GFC-T8 | 备份后从 T-34 mid #70658 的 DisabledOperators 删 'Chassis'；mid 距离看是否恢复悬挂；对照原版 mid 无 | 证 DisabledOperators 按 OperatorId 关算子 + 原版仅 high |
| GFC-T9 | 把 #81179 的 20 个 Float32 套到 T-34 clone；把 #81244 的套到 Humvee clone | 看有无类别校验/是否会穿地过冲 |
| GFC-T10 | （需 EXE patch，不在 NDF）把 operator 的 Debattement_Center/Offset 改非 0 | NDF 不能写；仅记录 |

---

## 10. 不确定项（完整 15 条见 JSON `open_questions`）

1. **量纲/公式未知**：SpringX/Y/Z、DamperX/Y/Z 是否标准弹簧-阻尼；`SpringDamperMultiplier` 和 `Force` 如何参与；X/Y/Z 轴向映射未测。
2. `Coef_Sur_Pente_Relation_Acceleration` 的 acceleration 定义（加速度/车速/变化率）、正负、阈值、是否与 Terrain 相加后 clamp。
3. `Coef_Sur_Roulis_Relation_Rotation` 的 rotation 指转向输入/角速度/yaw 速度；归一化未知。
4. `Coef_Bruit_*` 与 NoiseGrid/Force 的关系；噪声的时间/空间域机制。
5. `NewMethod=False` 的差别（无样本）。
6. `Force` 的角色（最大力/增益/滤波）与 #81179=0.4 的特殊性。
7. Operator 的 `Attraction`/`Amortissement` 确义与 `Debattement` 单位；±5 是度吗？±10 是厘米吗？
8. `Debattement_Center`、`Offset`（EXE-only）的默认值/语义；#81244 拆成两个 operator 是否与它们有关。
9. 四组的官方名称/分类；WSD 的 `GfxDescriptorChassis_HeavyTank` 映射到哪个 id（无法确认）。
10. 为什么 #81179 与 #81244 的弹簧/倍率/噪声尺寸完全同源。
11. T-34 rig 写小写 `chassis`、NDF 写 `Chassis`：大小写敏感性。
12. `DisabledOperators` 的 `'Chassis'` 匹配规则；#113414 例外是否有意。
13. 本类是否影响 GameplayBBox/命中判定（同名的 `GameplayBBoxBoneName='Chassis'` 只是线索）。
14. Operators 列表顺序/index 是否有语义（未验）。
15. 新骨架换装时除 `SousMobileName` 外还需哪些同步。

---

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json#TGfxDescriptorChassis`；`data/schema/unit_schema/class_schema_all.json`；`docs/UNIT_SCHEMA.md` L441–443
- `docs/modules/00-overview.md` L14/L55；`docs/modules/03-visual.md` L25–34/L59/L93–127；`docs/UNIT_AUTHORING_GUIDE.md` §3.7 L355–391；`docs/NDF_DATA_GRAMMAR.md` §1/§4
- `docs/modules/deep/TDepictionTemplate.json`/`.md`（Operators 16 类、ChassisPorting 1,260、Wheels 487、Tracks 776、#59083 500）；`docs/modules/deep/TGfxDescriptor.json`/`.md` L231；`TGfxDescriptorPorteur.json`/`.md`；`TGfxDescriptorRotor.json`/`.md`（方法对照）
- `docs/T34_SUSPENSION_ANALYSIS.md` L17–29/L33–76；`docs/T34_BONE_HIERARCHY.md` L8/L58；`docs/TANK_WHEEL_HIERARCHY_COMPARISON.md`
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L219/L270（“TGfxDescriptorChassis（弹簧/阻尼/噪声网格，纯表现）+ TCosmeticChassisPortingDesc”）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（1,399 B，无本类命中）
- `archive/research/rd_mod-src/development/mod/model_sources/**.unit.wsd`（8 个文件只有 `GfxDescriptorChassis_HeavyTank`，真实 NDF 无此名）
- `archive/shelved/reverse_engineering/re_rtti.txt` L5661–5662/L9759–9778；`re_xrefs.pkl`；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md` L228–229
- `data/orig/WarGame3.exe.orig` 只读静态（注册函数 0x960150 / 0x9603c0；字段偏移见 §6；未运行）
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py` Model：本轮全量只读重算
- web_search（2026-12-22）三组关键词无相关社区结果（只返回 Wargame 修改器/其它游戏文档等无关项）
