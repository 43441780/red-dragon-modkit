# TModernWarfareCommonDamageDescriptor 深度档案

> 类：`TModernWarfareCommonDamageDescriptor`（伤害公共参数表 / 通用伤害描述符）  
> 实例：**152**（152/152 在用；150 个可从 2,204 个 `TUniteAuSolDescriptor` 到达，另 2 个被 55 个 `TUniteDescriptor` 使用）  
> 状态：**needs_test** · 置信度：**确定**（结构、计数、取值 = 全库重算；公式 = WGRD Toolkit + 两本社区手册互证；未进游戏）  
> 作者：deep-commondamage · 更新：2026-12-21  
> 机读档案：[TModernWarfareCommonDamageDescriptor.json](../../../data/modules/deep/TModernWarfareCommonDamageDescriptor.json)

> **先纠四条旧说法。**
> 1. [02-defense.md](../02-defense.md) / [00-overview.md](../00-overview.md) 写 `152（150 在用）`、把 `#58906/#111318` 叫“2 个未用 Common”——那是只从 2,204 个 `TUniteAuSolDescriptor` 可达的口径。全库反查：这两个 Common 被 **23 个 FOB 建筑 + 32 个反舰弹** 的 `TUniteDescriptor` 使用，**152/152 个 Common 都在用**（与 batch1 的 `TModernWarfareDamageModuleDescriptor` 档案一致）。
> 2. 旧文说 5 个在用特例是“同形更大倍率”，不够准：**5 个舰船 Common 使用 3 种不同的船用曲线**（2 个用首项 2.0 的曲线、2 个用首项 4.0 的曲线、1 个用首项 8.0 的曲线），另有 2 个 FOB/导弹 Common 只有 `[(10,1)]`。各曲线与默认曲线之间不是单一固定倍率。
> 3. 旧文说“旧压制效果 `#81090–#81093` 是未用旧表”——它们被 `#58906/#111318` 引用，随 23 FOB + 32 反舰弹**在用**（只是不适合给普通单位抄）。
> 4. 旧文把 `SuppressDamagesRegenRatioOutOfRange` 记成“含义待验证”；本档案给出数据事实（152/152 都是 20.0，含全部舰船与 FOB/导弹，和旧手册的“例外”说法矛盾）并把真实语义留作实验项。

---

## 1. 一句话 & T-34 链

**它是什么：** 每个 Damage 模块经 `CommonDamageDescriptor` 指向的“受击后规则包”——四向装甲引用组、3 档掉血减益、4 档压制减益、压制容量与恢复曲线、眩晕阈值/恢复、士气测试规则。它**不存装甲数值，也不直接扣血**；具体数值在它引用的 `TBlindageProperties`→`TArmorDescriptor`、`TPhysicalDamagesEffects`、`TSuppressDamagesEffects`、`TModernWarfareTestMoralRollRule` 和（跨过本类查找的）经验等级描述符里。

**T-34 完整链（全部由 `data/ndf/everything.ndfbin` 实读复核）：**

```text
Unit_T34_85M #19914
 └ Modules[12] { "Damage" }
      → TModuleSelector #21116
          ControllerName  "DamageController"
          Selection       [ TModuleSelectorFilter #34410 ]
          Default         → TModernWarfareDamageModuleDescriptor #34656
              MaxDamages 10.0 · MaxHPForHUD 10 · AutoOrientation True
              CommonDamageDescriptor → TModernWarfareCommonDamageDescriptor #47511
                  MaxSuppressionDamages                    800.0
                  PaliersPhysicalDamages                   [0.0, 0.5, 0.75]
                  PhysicalDamagesEffects                   → #59021, #59022, #59023
                  PaliersSuppressDamages                   [0.0, 0.25, 0.5, 0.75]
                  SuppressDamagesEffects                   → #59016, #59017, #59018, #59019
                  SuppressDamagesRegenRatio                [(1,.2),(10,.5),(30,1),(40,2),(50,3)]
                  SuppressDamagesRegenRatioOutOfRange      20.0
                  StunDamagesToGetStunned                  300.0
                  StunDamagesRegen                         5.0
                  TestMoralRollRule                        → #59024
                  BlindageProperties                       → #59365
                      ArmorDescriptorFront → #81262 (BaseBlindage 7 → 卡面 3)
                      ArmorDescriptorSides → #81198 (6 → 2)
                      ArmorDescriptorRear  → #81199 (5 → 1)
                      ArmorDescriptorTop   → #81199 (5 → 1)
```

- **`#47511` 被 2 个 Damage 模块 / 33 个单位共用**：`#34656`（28 单位：T-34 家族、AMX-13/AMX-10、Rooikat、Ikv、M8 Buford 等）＋ `#34677`（5 单位：`Unit_AMX13_VTT`、`Unit_AMX_10_P`、`Unit_AMX_PRI_NL`、`Unit_BMP1D`、`Unit_BTR90_URSS`）。完整名单见附录 B。
- `#59365` 只被 `#47511` 引用（但随 33 个单位）；`#59024` 被 **138 个** Common 共用；`#59016–#59019` 各被 150 个 Common、`#59021–#59023` 各被 152 个 Common 共用。见 §5、§6。
- selector `#21116` 还有 `Selection=[#34410]`，换 `Default` 时别丢；NDF 的 Modules 槽键是 `"Damage"`，编辑器 `link` 的 controller 参数用 `"DamageController"`。

---

## 2. 它做什么（数据流 / 引擎何时用）

### 2.1 一次受击之后

1. **装甲面选择**：`BlindageProperties` → `TBlindageProperties` 的 4 个 `TArmorDescriptor`。命中方向（前/侧/后/顶）决定用哪一面的 `BaseBlindage` 进入伤害矩阵（`TGameplayArmeArmureContainer`，`Arme`×装甲档）。卡面装甲 = `max(0, BaseBlindage−4)`（`NDF_WEAPONS.md`、rd_mod `COMBAT_MODEL.md`/`CLU_DAMAGE_RESEARCH.md` 已核）。Common 只是装甲的“引用容器”。
2. **掉血档换挡**：物理伤害扣 `MaxDamages` 后，已损失生命比例（WGRD Toolkit：fraction of health lost）命中 `PaliersPhysicalDamages` 的某个档位，按**相同下标**取 `PhysicalDamagesEffects` 的减益包。默认：未掉血 → `#59021`（全 1.0）；已损 50% → `#59022`（车辆速度、车体转向、炮塔转向 ×0.9）；已损 75% → `#59023`（×0.8）。射速默认全 1.0。
3. **压制档换挡**：弹药 `SuppressDamages` 累加成压制值；比例 = 当前压制 ÷ 有效容量 `floor(MaxSuppressionDamages × MaxSuppressionDamagesMultiplier)`。命中 `PaliersSuppressDamages`（0/0.25/0.5/0.75）后按同下标取 `SuppressDamagesEffects`（散布、射速、速度、`HitModifier`）。默认容量 800 → 0/200/400/600，对应旧 Values Manual 的 Fine/Worried/Shaken/Panicked 四态；压制与装甲无关，是另一条量（rd_mod `DATA_MODEL.md`）。
4. **压制恢复**：停火后按 `SuppressDamagesRegenRatio` 的（经过时间 → 恢复系数）曲线，乘经验等级的 `Suppression_Regeneration`，每步扣减压制：
   `newSuppression = max(0, oldSuppression − updateDelta × recoveryFactor × Suppression_Regeneration)`
5. **眩晕**：旧 Values Manual：默认在 1 秒内累计 300 压制会眩晕 8 秒（老兵时长更短）；`StunDamagesToGetStunned` 是累计阈值，`StunDamagesRegen` 在**未眩晕**时削减累计。弹药没有 `StunDamages` 字段——Stun 是压制的函数，不是第二套伤害。
6. **士气测试**：`TestMoralRollRule` 给出成功概率下限、伤害/连续测试/空武器惩罚、附近友军加成与测试间隔；初始 `ChanceReussite_TestMoral` 来自当前经验等级。

### 2.2 社区资料里的公式（WGRD Toolkit `units.md`）

```text
effectiveCapacity = floor(MaxSuppressionDamages * MaxSuppressionDamagesMultiplier)
newSuppression    = max(0, oldSuppression - updateDelta * recoveryFactor * Suppression_Regeneration)
firingDelay       = baseDelay / (suppressionFiringFactor * damageFiringFactor)

score   = ChanceReussite_TestMoral
        - floor(damageTaken) * MalusPhysicalDamage
        - previousAttempts   * MalusTestsSuccessifs
        - unreadyWeapons     * MalusArmeVide
        + nearbyQualifyingUnits * BonusUniteCommandement
chance  = max(ChanceReussite_Min, score)          # 无上限
success = chance >= randomDraw                     # 组内第一个成功即停
FrequenceTestMoral 的延迟 = floor(value * 5) game ticks   # 非负时
```

- 上式的 `MaxSuppressionDamagesMultiplier`、`StunDamagesToGetStunnedMultiplier`、`Suppression_Regeneration`、`ChanceReussite_TestMoral` 都挂在 **`TModernWarfareExperienceLevelDescriptor`**（6 个对象）上，不在本类里。本数据 6 个等级的 `MaxSuppressionDamagesMultiplier` 与 `StunDamagesToGetStunnedMultiplier` **全是 1.0**，`Suppression_Regeneration` = 1..6，`ChanceReussite_TestMoral` = 0.6/0.6/0.8/1.0/1.2/1.4。详见 §4.4。
- 装甲→伤害矩阵的乘算不在 Common：rd_mod `COMBAT_MODEL.md` 给出 KE `(AP−装甲)/2+1`（装甲>AP 则 0；装甲 0 则 2×AP）、HEAT `(AP−装甲)/2+1`（AP−装甲≤0 保底 1）、HE 的装甲衰减表；这些是**接收方 `BaseBlindage`** 的下游。Common 的 `BlindageProperties` 是入口。
- **公式是社区/工具书互证，不是本库实机验证**；取整、比较符、插值等未定项见 §9。

---

## 3. 全部 11 个声明属性

> 声明顺序即下表顺序（prop id 774–784）。`schema_reference` 的 samples 为 List[3]/List[4] 等摘要，本表用逐实例计算后的值。

| # | 属性 | 类型 | 填充 | 典型值 / 全量分布（152 个实例） | 含义与改法 |
|---:|---|---|---:|---|---|
| 1 | `PaliersSuppressDamages` | List\<Float32\>（4 项） | 152/152 | **全部** `[0.0, 0.25, 0.5, 0.75]` | 压制档阈值：压制值 ÷ 有效容量 的**比例**（0.25=25%）；与 `SuppressDamagesEffects` 逐项同下标。改：clone Common，保持升序/4 项/与效果同长同序。T-34 同值。 |
| 2 | `PaliersPhysicalDamages` | List\<Float32\>（3 项） | 152/152 | **全部** `[0.0, 0.5, 0.75]` | 掉血档阈值：按**已损失生命比例**（WGRD Toolkit；旧手册措辞可被误读为剩余）；与 `PhysicalDamagesEffects` 同下标。默认 0→#59021、≥50% 损失→#59022、≥75%→#59023。改：clone Common，比例不是百分数。 |
| 3 | `SuppressDamagesRegenRatio` | List\<EugFloat2\>（时间, 系数） | 152/152 | 145 默认 `[(1,.2),(10,.5),(30,1),(40,2),(50,3)]`；5 艘船 3 种特化；2 个 FOB/导弹 `[(10,1)]` | 压制恢复曲线：上次受压后经过时间选恢复系数。5 种取值及对应 Common 见 §4.3。改：保持 (x,y) 升序；先 clone；无文档说明插值/阶跃。 |
| 4 | `SuppressDamagesRegenRatioOutOfRange` | Float32 | 152/152 | **全部 20.0**（无例外） | 曲线范围外/脱离压制状态的恢复系数（推测）。旧手册：不再受压时恢复速度，除舰船/补给外 20；数据 152/152 都 20，含舰船 → 手册的例外不在本数据集。WARNO 同名字段是“等待秒数”，不能套。 |
| 5 | `StunDamagesRegen` | Float32 | 152/152 | 5.0×147；10.0×2；20.0×2；40.0×1 | 眩晕累积的衰减（WGRD Toolkit：非眩晕时削减累计）。不是压制条恢复，也不是眩晕时长。T-34=5.0。舰船成组 10/20/40。 |
| 6 | `StunDamagesToGetStunned` | Float32 | 152/152 | 300×145；200×2；600×2；1200×2；2400×1 | 眩晕阈值（短时间内压制累计）。旧手册：默认 1 秒内 300 压制→8 秒眩晕。T-34=300。舰船 = MaxSup×0.6（600/1200/2400）；FOB/导弹=200。 |
| 7 | `SuppressDamagesEffects` | List\<ObjectReference → TSuppressDamagesEffects\>（4 项） | 152/152 | 150 个 `[59016,59017,59018,59019]`；2 个 `[81090,81091,81092,81093]` | 压制各档减益包（散布/射速/速度/HitModifier）。与 `PaliersSuppressDamages` 同下标。T-34 用标准 4 件套；改倍率先 clone 效果对象。 |
| 8 | `BlindageProperties` | ObjectReference → `TBlindageProperties` | 152/152 | 152 条 → **144** 个对象；6 个共享：`#59253×3、#73936×3、#59020×2、#60457×2、#61115×2、#73882×2` | 前/侧/后/顶四向装甲组的入口；本对象不存数值。T-34 `#59365`（仅它用）：前 `#81262`=7、侧 `#81198`=6、后/顶 `#81199`=5 → 卡面 3/2/1/1。改：clone `TBlindageProperties` + 对应 `TArmorDescriptor`。 |
| 9 | `PhysicalDamagesEffects` | List\<ObjectReference → TPhysicalDamagesEffects\>（3 项） | 152/152 | **全部** `[59021,59022,59023]`（456 条 → 3 个对象） | 掉血各档减益包（车辆速度/车体转向/炮塔转向/射速倍率）。T-34：`#59021` 全 1.0 → `#59022` 三项 0.9 → `#59023` 三项 0.8；射速字段均 1.0。与 Palier 同下标；改倍率须 clone 3 个效果对象。 |
| 10 | `MaxSuppressionDamages` | Float32 | **150/152** | 800.0×145；1000.0×2；2000.0×2；4000.0×1；缺 2 | 压制容量上限；`effectiveCapacity=floor(value×MaxSuppressionDamagesMultiplier)`，六档经验均 1.0 → 当前=该值。T-34=800.0。缺 `#58906/#111318`。改：clone Common，改小更易压制（旧 D3）。 |
| 11 | `TestMoralRollRule` | ObjectReference → `TModernWarfareTestMoralRollRule` | **150/152** | → 7 个规则：`#59024×138、#74524×3、#77147×3、#59214×1`（默认值）+ 舰用 `#73883×2、#73905×2、#73974×1`；缺 2 | 士气测试规则：成功下限、伤害/连试/空武器惩罚、附近友军加成、测试间隔（15→75 ticks）。T-34 `#59024`。`#115168` 是第 8 个无引用对象。见 §4.6。 |

- 11 个属性全为“有值”或“缺省”；**没有 T_UNSET**，没有 0 长度列表/空引用。150 个对象写满 11 个属性；`#58906/#111318` 只写 9 个。
- Float32 写作时用 0.2/0.5/0.9/0.8 即可；数据里的 `0.20000000298…`/`0.899999976…` 是 Float32 尾数，不是平衡值。
- 类型注：`SuppressDamagesRegenRatio` 是 `List<EugFloat2>`（NDF 类型 33，pair 的两个 Float32）。在 editor 的投影里是 `{"$pair":[x,y]}`。

---

## 4. 重点核实

### 4.1 152 与 150：两个口径都成立

| 口径 | 用到的 Common | 用到的 Damage 模块 | `Modules["Damage"]` 边 |
|---|---:|---:|---:|
| 2,204 个 `TUniteAuSolDescriptor` | **150** | 205 | 2,204 |
| 追加 55 个 `TUniteDescriptor`（23 `Building_FOB_*` + 32 反舰弹） | **+2** | +4 | 55 |
| **全库** | **152 / 152** | **209 / 209** | **2,259** |

- 全部 126,019 个对象的嵌套引用反查：指向本类的直接入边**只有 209 条**，全部来自 `TModernWarfareDamageModuleDescriptor.CommonDamageDescriptor`。没有别的类直接引用 Common。
- 152 个 Common → 209 个 Damage 模块的共享直方图：**123 个 Common 被 1 个模块用、17 个被 2 个、4 个被 3 个、5 个被 4 个、2 个被 6 个、1 个被 8 个**（`#55621`）。按覆盖单位数：`#47434` **372**、`#56854` 273、`#47463` 241、`#55621` 226、`#47365` 220、`#47331` 111、`#47751` 83、`#48058` 82、`#47511` 33、`#48358` 33、`#55641` 32、`#111318` 32……
- 因此 152 个全部有用；旧文“2 个未用”只是没算 `TUniteDescriptor`。但**不要拿这两个非 AuSol Common 做普通单位模板**：它们只有 9 属性（见 §6）。

### 4.2 五个舰船 Common：32 艘船，成组特化

32 艘 `UnitMovingType=9`、`Factory=12` 的船全部落在 5 个 Common 上；2,172 个非舰 AuSol 单位全部落在 145 个默认值 Common 上（800/300/5/默认曲线）。**没有任何非舰 AuSol 单位使用船用曲线**；FOB/导弹（非 AuSol）也不在这些里。

| Common | 单位数 | MaxSuppressionDamages | StunDamagesToGetStunned | StunDamagesRegen | RegenRatio 曲线 y（x=1,10,30,40,50） | Moral | Blindage |
|---|---:|---:|---:|---:|---|---|---|
| `#55284` | 5 | 2000 | 1200 | 20 | 4, 8, 12, 18, 28 | `#73883` | `#73882` |
| `#55313` | 10 | 1000 | 600 | 10 | 2, 4, 8, 12, 18 | `#73905` | `#73882` |
| `#55322` | 5 | 2000 | 1200 | 20 | 4, 8, 12, 18, 28 | `#73883` | `#73936` |
| `#55357` | 10 | 4000 | 2400 | 40 | 8, 12, 18, 28, 42 | `#73974` | `#73936` |
| `#55391` | 2 | 1000 | 600 | 10 | 2, 4, 8, 12, 18 | `#73905` | `#73936` |

- 三个档位 (MaxSup, Stun, Regen) 成组出现：**1000/600/10、2000/1200/20、4000/2400/40**（Stun=MaxSup×0.6、Regen=MaxSup/100）。默认陆用是 800/300/5（Stun=0.375×MaxSup）。**5 个 Common 不等于 5 套数值档**：是 3 套数值 × 2 种盲甲/士气组合。
- 3 个舰用士气规则都是“永不失败”型（`ChanceReussite_Min=1.0`，只写 `BonusUniteCommandement=1.0`，没有 `FrequenceTestMoral`）。同一组数值档的 2 个 Common 共用同一规则（73883、73905）。
- 盲甲：`#73882` = 前/侧/后 `#81198`(6) + 顶 `#81311`(4→卡面 0)；`#73936` = 前/后 `#81500`(8) + 侧 `#81198`(6) + 顶 `#81311`(4→0)。都只共享给船用 Common。
- **单位名单**（按 Common）：见附录 A。要改某型船，**先 clone 它用的 Common 及其下游**，不要把 5 个船用 Common 当“一个模板”。

### 4.3 恢复曲线与 OutOfRange（细节与冲突）

`SuppressDamagesRegenRatio` 在 152 个对象上只有 5 种值：

| 曲线（x=秒, y=系数） | Common 数 | 谁 |
|---|---:|---|
| `[(1,.2),(10,.5),(30,1),(40,2),(50,3)]` | 145 | 全部非舰 AuSol 单位（默认）；T-34 `#47511` |
| `[(1,4),(10,8),(30,12),(40,18),(50,28)]` | 2 | `#55284`、`#55322`（2000 档船） |
| `[(1,2),(10,4),(30,8),(40,12),(50,18)]` | 2 | `#55313`、`#55391`（1000 档船） |
| `[(1,8),(10,12),(30,18),(40,28),(50,42)]` | 1 | `#55357`（4000 档船） |
| `[(10,1)]` | 2 | `#58906`、`#111318`（FOB / 反舰弹；9 属性对象） |

- 旧版文字“5 个在用特例同形更大倍率”在这里落实为：**5 个船用 Common 使用 3 种 5 点曲线**，形状都是 x=1,10,30,40,50 的递增，但绝对倍率不是单一比例；`[(10,1)]` 是 2 个非 AuSol 对象的退化曲线。
- WGRD Toolkit 只说“Time since the last suppression hit selects a recovery factor”；x 是否真的是秒、取值是阶跃还是插值，没写。旧 Internal Manual 甚至说“values don't look quite right”。本档案只把它记成 (经过时间, 恢复系数) 并标“推测”；CMD-05 可测。
- **`SuppressDamagesRegenRatioOutOfRange` = 20.0 ×152**：旧 Internal Manual 说它“How quickly the unit recovers from suppression when not actively receiving suppression damage. Always 20, except in the case of some combination of ships and supply vehicles.” 本数据没有任何例外（含船、FOB、导弹），**没有补给车例外样本**。它最可能是“越过曲线最后一段（>50 s）后使用的恢复系数 20.0”；WARNO 同名/近名字段被社区读作“恢复开始前的等待秒数”，但那是另一部作品的字段（旧 WGRD Values Manual 另有 20/s 的“固定恢复率”说法）。**语义未定，不要按 WARNO 直接当秒数写**；CMD-06 可测。
- 经验等级 `Suppression_Regeneration` 的 1..6 与旧手册的“恢复 20/30/40/50/60 每秒”按 ×10 对得上（Bleu→Elite：2,3,4,5,6 ⇒ 20,30,40,50,60），可交叉支撑“等级越高恢复越快”。

### 4.4 经验等级常量：钩子都在，但容量/阈值乘数全为 1.0

6 个 `TModernWarfareExperienceLevelDescriptor`（按 `Name`/`Level` 识别；**这 6 个对象没有任何 ObjectReference 入边**——全库反查为 0，只能按字段名和 Level 推断被引擎全局使用，尚未被引用链证实）：

| Name | Level | Suppression_Regeneration | ChanceReussite_TestMoral | MaxSuppressionDamagesMultiplier | StunDamagesToGetStunnedMultiplier |
|---|---|---:|---:|---:|---:|
| Fatigue_1 | −1 | 1.0 | 0.60 | 1.0 | 1.0 |
| Bleu | (默认 0) | 2.0 | 0.60 | 1.0 | 1.0 |
| Regular | 1 | 3.0 | 0.80 | 1.0 | 1.0 |
| Veteran | 2 | 4.0 | 1.00 | 1.0 | 1.0 |
| Crack | 3 | 5.0 | 1.20 | 1.0 | 1.0 |
| Elite | 4 | 6.0 | 1.40 | 1.0 | 1.0 |

- 结论：**压制恢复速度随等级提高**（Suppression_Regeneration；旧手册 20→60/s 一致）；**有效压制容量和眩晕阈值在本数据里没有随老兵变化**（两个 Multiplier 全 1.0）。“Supression capacity adjusted by veterancy”在本数据只体现为钩子存在/可能为旧版本说法；别改 Common 想实现老兵加成。
- 这 6 个对象没有入边，常规的 `TModernWarfareExperienceModuleDescriptor`（2 个；#34416 T-34 用）只有 `CanWinExperience/ExperienceGainBySecond/KillExperienceBonus`，**不持有等级表**。等级如何被索引未解（可能是代码全局表或别的 ndfbin）。

### 4.5 眩晕：不是独立伤害，来自压制；`StunFreezesUnits` 在本数据里不存在

- 旧 **Wargame Values Manual**（ResidentMario）“Morale → Stunning”：**“If a unit takes 300 suppression damage within the space of a second it will be stunned for 8 seconds”**；眩晕会打断当前动作，结束后要重新瞄准（不必重装填）；老兵眩晕时长递减（Rookie 8s → Elite 1.6s）；眩晕中不恢复士气；直升机仍可移动（会打转）。
- WGRD Toolkit：`StunDamagesToGetStunned` = “Accumulation needed to trigger stun”；`StunDamagesRegen` = “Reduces accumulation while not actively stunned”。所以本类两个字段分别是**累计阈值**与**非眩晕时衰减**。默认 300/5；船 600/10、1200/20、2400/40；FOB/导弹 200/5。
- **弹药类（TAmmunition）没有 StunDamages 字段**（全部 1,996 个属性里也搜不到 `StunDamages`/`StunFreezesUnits`）。WGRD Toolkit 的表格提到 `StunFreezesUnits`（“Stops applicable movement during stun”），但 `everything.ndfbin` 里无此属性——它可能是引擎内建/新版本工具字段，别在 NDF 里找它。眩晕期间的“冻结”行为目前只能引用旧手册。
- 精确机制（窗口长度、每秒怎么累计/衰减、`StunDamagesToGetStunnedMultiplier` 的参与）未实测：见 §9 与 CMD-03/04。

### 4.6 士气规则：4 个同值默认规则 + 3 个舰用规则

- 150 条 `TestMoralRollRule` → 7 个在用规则；`#115168` 是第 8 个对象、全库 **0 入边**。
- 4 个默认型规则 `#59024/#59214/#74524/#77147`（引用数 138/1/3/3）**数值完全相同**：`FrequenceTestMoral=15.0`、`ChanceReussite_Min=0.10`、`MalusPhysicalDamage=0.10`、`MalusTestsSuccessifs=−0.20`、`MalusArmeVide=0.10`、`BonusUniteCommandement=1.0`。未用的 `#115168` 也是这套。共覆盖 145 个非舰默认 Common（138+1+3+3）。
- 3 个舰用规则 `#73883×2、#73905×2、#73974×1` 只写 `ChanceReussite_Min=1.0` 与 `BonusUniteCommandement=1.0`，**没有 `FrequenceTestMoral`**——与“舰船不溃散”的数据一致（5 个舰船 Common 全指向它们）。
- 公式见 §2.2；注意 `MalusTestsSuccessifs` 是 **−0.20**（负值，在“− previousAttempts×MalusTestsSuccessifs”里变成 +0.2×次数 → 越试越容易），不要改成正 0.2 除非确认方向。`ChanceReussite_Min` 是下限不是初始概率；`ChanceReussite_TestMoral` 来自经验等级（0.6–1.4，无上限钳制）。
- 改士气规则：clone 目标规则；只改 `#59024` 不会覆盖其它 3 个同值默认规则的 Common。

### 4.7 出边 / 共享一览

| 出边字段 | 引用条数 | 不同目标数 | 共享事实 |
|---|---:|---:|---|
| `BlindageProperties` | 152 | 144 | 138 个 1 次；6 个共享：`#59253`3、`#73936`3、`#59020`2、`#60457`2、`#61115`2、`#73882`2 |
| `PhysicalDamagesEffects` | 456（152×3） | 3 | 152 个 Common 全是 `#59021–#59023` |
| `SuppressDamagesEffects` | 608（152×4） | 8 | `#59016–#59019` 各 150 次；`#81090–#81093` 各 2 次 |
| `TestMoralRollRule` | 150 | 7 | 138/3/3/1 默认 + 2/2/1 舰用；另有 `#115168` 0 次 |

- 本类出边对象引用合计 **1,366 条**；没有其他属性含引用。
- 装甲下游共享（同属其他类）：`#81198` 126 处、`#81262` 96 处、`#81500` 62 处、`#81199` 61 处；`#59365` 仅 `#47511` 一处但随 33 单位。这再次说明“换引用的 Common”和“改 armor 对象”是两种完全不同的改动波及面。
- 6 个共享 `TBlindageProperties` 的归属：`#59020`←`#47331,#58656`；`#59253`←`#47463,#55621,#111318`；`#60457`←`#48058,#56064`；`#61115`←`#48358,#55641`；`#73882`←`#55284,#55313`；`#73936`←`#55322,#55357,#55391`。

---

## 5. 引用关系图

```text
[入] TModernWarfareDamageModuleDescriptor.CommonDamageDescriptor  (209 条 → 152 个)
        │  (间接：TModuleSelector.Default ×209 ← Modules["Damage"] ×2,259 ← 2,204 AuSol + 55 TUniteDescriptor)
        ▼
TModernWarfareCommonDamageDescriptor  (152 个；150 满属性 / 2 缺属性)
        ├── BlindageProperties      (152) ──────────────→ TBlindageProperties (144)
        │                                                   └── 4× TArmorDescriptor
        ├── PhysicalDamagesEffects  (152×3 = 456) ──────→ TPhysicalDamagesEffects (3: 59021–59023)
        ├── SuppressDamagesEffects  (152×4 = 608) ──────→ TSuppressDamagesEffects (8: 59016–59019 / 81090–81093)
        └── TestMoralRollRule       (150) ───────────────→ TModernWarfareTestMoralRollRule (7 在用 + 115168 无引用)
```

- 入边 209 条全部来自一个类/一个字段；出边 1,366 条到 4 个类。
- **间接但跨类**：`TModernWarfareExperienceLevelDescriptor` 的 `MaxSuppressionDamagesMultiplier`、`StunDamagesToGetStunnedMultiplier`、`Suppression_Regeneration` 参与本类字段的最终计算（公式），但与本类没有 ObjectReference 相连（经验等级本身 0 入边）。别把它当成 Common 的子对象。

---

## 6. 缺字段、旧对象与“未用”辨误

| 对象 | 谁引用它 | 属性/特化 | 说明 |
|---|---|---|---|
| `#58906` | `#47204` → **23 个 `Building_FOB_*`**（TUniteDescriptor） | 9 属性；缺 MaxSuppressionDamages/TestMoralRollRule；Stun 200、Regen 5、curve `[(10,1)]`、effects `#81090–93`、Blindage `#81094`（四向 `#94080`，无 BaseBlindage→按 0？） | 是 FOB 的**在用** Common；不能当普通单位模板。 |
| `#111318` | `#108789/#109238/#109370` → **32 个反舰弹**（30+1+1） | 9 属性，同上；Blindage `#59253`（四向 `#81311`=4→卡面 0） | 反舰弹的**在用** Common；不能当普通单位模板。 |
| `#81090–#81093` | 仅 `#58906/#111318` | 0/2/3/1 档的压制效果（旧 4 件套；多个字段缺） | 不是“未用”，是 FOB/导弹的旧式效果；不要给新单位抄。 |
| `#81094` | 仅 `#58906` | 四向 `#94080`（TArmorDescriptor 只有 Name，无 BaseBlindage） | 旧式空装甲组；不要当“零装甲模板”随便用。 |
| `#115168` | **无**（0 入边） | TModernWarfareTestMoralRollRule，数值 = 默认规则 | 全库中真正的无引用对象；但删不删都没有任何单位受影响。 |

- 152 个 Common 全部被直接引用（入边 209）；旧“未用 Common”结论作废。只有 `#115168` 这个**下游规则对象**是真正无引用的。旧 `02-defense.md` 的 `#58906/#111318`“像旧版本/模板残留”与旧 00-overview 的“不要当模板”后一半仍对，前一半（未用）不对。
- 若没有 `MaxSuppressionDamages`/`TestMoralRollRule`，两个 FOB/反舰弹 Common 仍在被实际使用，说明引擎至少能容忍缺失；但**fallback 是 0、默认值还是特判，无数据**（CMD-09）。Unset 与 0 不同（WGRD Toolkit `values-and-ownership.md`）。
- `#58906` 的 23 个 FOB 单位与 `#111318` 的 32 枚导弹名单、Damage 模块链在 batch1 的 `TModernWarfareDamageModuleDescriptor` 档案有全表（`#47204`、`#108789/#109238/#109370` 分别 23/30/1/1 个宿主）；本档案只复核 Common 侧。

---

## 7. 拼装：怎么用 / 怎么改

### 7.1 只改压制/眩晕数值（常见）

```powershell
# 1) 克隆 T-34 的 Common 与 Damage 模块；不要改原对象 #47511/#34656
python core\unit_editor.py clone-module tmodernwarfarecommondamagedescriptor_47511 --id g_cd
python core\unit_editor.py clone-module tmodernwarfaredamagemoduledescriptor_34656 --id g_dmg
python core\unit_editor.py set g_dmg CommonDamageDescriptor '@g_cd'

# 2) 改 Common 的标量（例：旧 D3 / D4）
python core\unit_editor.py set g_cd MaxSuppressionDamages 100.0
python core\unit_editor.py set g_cd StunDamagesToGetStunned 50.0

# 3) 在复制出来的单位上把 Damage 槽接到新模块（controller = selector.ControllerName）
python core\unit_editor.py link <你的复制单位> DamageController g_dmg

# 4) 校验
python core\unit_editor.py check
```

- `#47511` 被 `#34656`、`#34677` 两个模块/33 单位共用；复制品里也要 clone `#34656`，否则改的是全库 28 单位的模块。
- `/unit` 对象页同样：从单位 → `DamageController` → 模块页 → `CommonDamageDescriptor` 子对象 → 改直属属性；列表项是子对象引用，可点开/替换。

### 7.2 改装甲（`BlindageProperties`）

```powershell
python core\unit_editor.py clone-module tblindageproperties_59365 --id g_blind
python core\unit_editor.py clone-module tarmordescriptor_81262 --id g_front
python core\unit_editor.py set g_front BaseBlindage 17
python core\unit_editor.py set g_blind ArmorDescriptorFront '@g_front'
python core\unit_editor.py set g_cd BlindageProperties '@g_blind'
```

- 若只换一面（例如前甲），其它三面继续引用原 armor 对象（`#81198/#81199`）即可，不要改它们。
- `TBlindageProperties` 的四个字段都填；不要四向都指到一个共享 `TArmorDescriptor` 再改它（会波及全库）。

### 7.3 改掉血/压制倍率（`PhysicalDamagesEffects` / `SuppressDamagesEffects`）

```powershell
# 例：掉血 >=75% 档车速 0.8 -> 0.2（要三件都 clone 再重建列表）
python core\unit_editor.py clone-module tphysicaldamageseffects_59021 --id g_pe0
python core\unit_editor.py clone-module tphysicaldamageseffects_59022 --id g_pe1
python core\unit_editor.py clone-module tphysicaldamageseffects_59023 --id g_pe2
python core\unit_editor.py set g_pe2 VehiculeSpeedModifier 0.2
python core\unit_editor.py set g_cd PhysicalDamagesEffects refs:g_pe0,g_pe1,g_pe2

# 压制同法：clone tsuppressdamageseffects_59016..59019 为 g_se0..3，重建 4 项列表
```

- 顺序 = `Paliers` 下标顺序：`PhysicalDamagesEffects[3]` 对应 `[0, .5, .75]`；`SuppressDamagesEffects[4]` 对应 `[0, .25, .5, .75]`。**不要只 clone 改一个对象后留下原列表**——引用不改，效果不变。
- 列表项是 ObjectReference；CLI 的 `refs:` 语法只改引用列表，不深拷贝目标。

### 7.4 改士气规则（`TestMoralRollRule`）

```powershell
python core\unit_editor.py clone-module tmodernwarfaretestmoralrollrule_59024 --id g_moral
python core\unit_editor.py set g_moral ChanceReussite_Min 1.0
python core\unit_editor.py set g_cd TestMoralRollRule '@g_moral'
```

- 舰用永不失败规则：`#73883/#73905/#73974`（只写 `ChanceReussite_Min=1.0` 与 `BonusUniteCommandement=1.0`，无 `FrequenceTestMoral`）；直接复用还是 clone，视是否要改。
- 缺 `TestMoralRollRule` 的 Common（#58906/#111318）已有实例在用；普通单位不要照抄。

### 7.5 拼装检查表

- [ ] 改的是克隆 Common（以及要改的下游对象），不是 `#47511`、`#59016–#59024`、`#59365` 等共享原对象。
- [ ] 两个 `Paliers*` 与对应 Effects 列表 **同长、同序、升序**（3/4 项）。
- [ ] `MaxSuppressionDamages` / `StunDamagesToGetStunned` / `StunDamagesRegen` 写的是数值不是字符串/百分比。
- [ ] 改装甲时只 clone `TBlindageProperties` + 要改的 `TArmorDescriptor`，其余引用保留；后/顶可以同对象。
- [ ] 改效果时，克隆了效果对象并在 Common 列表里换引用；顺序对。
- [ ] 回填 `g_dmg.CommonDamageDescriptor` → 新 Common；selector `Default` → 新 Damage（`Selection` 与 `ControllerName` 保留）。
- [ ] 若动到 `TestMoralRollRule`，确认 4 个默认规则的其它副本是否也需要一起改。
- [ ] 跑 `python core\unit_editor.py check`；T-34 原链不变视为通过。

---

## 8. 实验规格（全部 not_run；子 Agent 不启动游戏）

> 前 4 条对应旧 `02-defense.md` 的 D3（MaxSup）、D4（Stun）、D7/D8（掉血档/射速）；新增 CMD-02/05/06/09/10 用于钉死“下标配对、恢复曲线、OutOfRange、缺省 fallback、经验倍率”。所有实验只在复制品上做。

| id | 做什么 | 预期 / 判据 | 状态 |
|---|---|---|---|
| **CMD-01**（旧 D3） | 复制 T-34；clone `#47511`（g_cd）与 `#34656`（g_dmg），selector #21116 的 Default → g_dmg，g_dmg.Common → g_cd；`g_cd.MaxSuppressionDamages 800→100`。同一门迫击炮/机炮短点射，记录压制条到 25/50/75% 的弹数/时间与减益出现时点 | 到档所需压制值降为 1/8，更快顶满/出现减益；若仍 800 档则字段未读或有 fallback | not_run |
| **CMD-02** | (a) 只改 `g_cd.PaliersSuppressDamages` 为 `[0,0.05,0.10,0.15]`，看减益是否提前；(b) 交换 `SuppressDamagesEffects` 下标 1 与 2 的引用（不改 Paliers），看 25–50% 档是否变成原第 3 档 `#59018` 的更大减益 | (a) 门槛=比例×有效容量；(b) 按**同下标**取效果，交换会错位；可顺带观察长度不匹配的报错 | not_run |
| **CMD-03**（旧 D4） | clone `#47511`+`#34656`，`StunDamagesToGetStunned 300→50`；机炮/火箭炮短点射，记录是否更易眩晕 | 约 1 秒内累计 50 压制即可眩晕（默认 300） | not_run |
| **CMD-04** | 同上，`StunDamagesRegen 5→0` 与 `5→50` 两副本；间歇短 burst 制造低于阈值的压制，看累计是否衰减、眩晕是否更难/更易触发 | 0 时累积不消退；50 时消退快。确认它是累计衰减而非压制条恢复 | not_run |
| **CMD-05** | clone 两份：把 `SuppressDamagesRegenRatio` 的 5 个 y 全改 0.1 / 全改 10；一次点到 50% 压制马上停火，每 1 秒采样压制条/首次退回 0 档的时间 | 恢复速度随 y 增大而变快；可判 x 单位是否秒、取值是阶跃/插值 | not_run |
| **CMD-06** | clone 两份：`SuppressDamagesRegenRatioOutOfRange 20→0` 与 `20→1`；一次把压制打到高档后停火 60–90 秒，比较 50 秒之后的恢复速度 | 若是曲线末点之后的系数：改 0 卡住末尾、改 1 变慢；若是“等待秒数”：改小反而更早恢复。以结果定性 | not_run |
| **CMD-07**（旧 D7/D8 扩） | 复制 T-34；① 原版阈值下用受控伤害打到剩 75/50/25% HP，测最高车速与炮塔转速，判“已损失 vs 剩余”与 >=/> 边界；② `PaliersPhysicalDamages→[0,0.25,0.5]` 看减益是否提前；③ clone `#59023`，`VehiculeSpeedModifier 0.8→0.2` 验证引用（旧 D7） | 已损 50%→0.9 档、已损 75%→0.8 档；改低阈值会提前；实际档位由 Paliers 与同下标效果共同决定 | not_run |
| **CMD-08**（旧 D28） | clone `#47511`+`#34656`，`TestMoralRollRule` 换成舰用 `#73883`（或 clone `#59024` 把 `ChanceReussite_Min 0.10→1.0`）；持续炮击把士气打到最低，看是否永不溃散、是否仍做士气测试 | 永不失败/不再溃散；若仍溃散则引用不是唯一入口 | not_run |
| **CMD-09** | clone `#47511`+`#34656`；副本 A 删 `MaxSuppressionDamages`，副本 B 删 `TestMoralRollRule`；用 800 压制值的整轮炮击看压制档位是否出现、士气是否仍判定 | 判定缺省 = fallback 默认/0/功能关闭；解释 #58906/#111318 能否给普通单位用 | not_run |
| **CMD-10** | 隔离环境：把经验等级 `Regular`(#115163) 的 `MaxSuppressionDamagesMultiplier 1.0→0.5`（另一次 `Suppression_Regeneration 3→30`）；让 Regular T-34 与同型对照，测有效容量是否减半/恢复是否变快 | 若 Toolkit 公式有效：容量/恢复按常量变化。**全局风险**（无入边，可能影响所有同等级单位），只隔离做 | not_run |

---

## 9. 不确定 / 开放问题

1. **Paliers 的比较符与基准**：已损失（Toolkit）还是剩余（旧手册措辞）？`>=` 还是 `>`？边界取哪个档？→ CMD-07。
2. **Paliers 与 Effects 的列表约束**：长度不等/空列表/阈值重复乱序时如何处理（跳过、默认、报错、越界）没有样本。→ CMD-02。
3. **SuppressDamagesRegenRatio 的精确读法**：x 是否秒？取值阶跃还是插值？从“上次受压”起算还是每次更新重置？超出 50 s 之后由谁接管？→ CMD-05/06。
4. **OutOfRange = 20.0 的真实语义**：旧手册“不再受压时的恢复速度（除舰船/补给例外）”与数据（152/152 全 20，包括全部船与 FOB/导弹）矛盾；WARNO 同名字段是“恢复开始前等待秒数”。是曲线外系数、脱离交战系数还是别的，尚无定论。→ CMD-06。
5. **Stun 的完整机制**：旧手册“1 秒内 300 压制→8 秒眩晕、老兵更短”粗糙且未覆盖舰船；`StunDamagesRegen` 的单位/更新步长、累计的滑动窗口、`StunDamagesToGetStunnedMultiplier` 的参与方式皆未实测。→ CMD-03/04。
6. **经验等级常量如何被读取**：6 个 `TModernWarfareExperienceLevelDescriptor` 无任何 ObjectReference 入边；`MaxSuppressionDamagesMultiplier`、`StunDamagesToGetStunnedMultiplier` 全 1.0，`Suppression_Regeneration` 1..6、`ChanceReussite_TestMoral` 0.6–1.4、`Level` −1..4。Toolkit 说容量受老兵调整，本数据看不到；1..6 与旧手册 20..60/s 的 ×10 关系是推断。→ CMD-10。
7. **缺 MaxSuppressionDamages / TestMoralRollRule 时的 fallback**：`#58906/#111318` 被 FOB/导弹正常使用，引擎能容忍缺失，但缺省是 0、默认值还是特判无数据。→ CMD-09。
8. **FOB/导弹 Common 的低配值是否“有意占位”**：Stun 200、curve `[(10,1)]`、legacy suppress `#81090–93`、`#81094→#94080`（无 BaseBlindage）的设计意图没有文档；#94080 是否按 0 处理也未实测。
9. **Blindage 共享与舰船分组的原因**：6 个共享 `TBlindageProperties`、5 个船用 Common 的 3 个数值档，像按吨位/舰种手调的旧表；没有设计说明或验证。
10. **运行时结论边界**：上述“确定”只覆盖结构、计数、取值与社区资料互证；所有动态行为待统一测试通道（tests 全部 not_run）。

---

## 10. 证据与来源

### 10.1 本轮重算（只读 `data/ndf/everything.ndfbin`）

- 实例 **152**；11 属性：9 个字段 152/152，`MaxSuppressionDamages` 150/152，`TestMoralRollRule` 150/152；150 个对象写满 11 属性，2 个（`#58906`、`#111318`）各 9 属性；无 T_UNSET。
- 入边：全库 126,019 对象扫描 → 209 条，全来自 `TModernWarfareDamageModuleDescriptor.CommonDamageDescriptor`；209/209 个 Damage 模块与 152/152 个 Common 都在用（2,259 个 `Modules["Damage"]` 槽 = 2,204 AuSol + 55 TUniteDescriptor）。
- Common 共享：123/17/4/5/2/1 个 Common 分别被 1/2/3/4/6/8 个 Damage 模块引用（`#55621` 8 个）；按单位 `#47434` 372、`#56854` 273、`#47463` 241、`#55621` 226、`#47365` 220、`#47331` 111、`#47751` 83、`#48058` 82、`#47511` 33。
- 出边：Blindage 152→144（6 个共享）；Physical 152×3=456→3；Suppress 152×4=608→8；Moral 150→7；总 1,366。
- Paliers 全库唯一值：Suppress `[0,.25,.5,.75]`、Physical `[0,.5,.75]`（各 152/152）。
- 数值分布：MaxSup 800×145 / 1000×2 / 2000×2 / 4000×1 / 缺 2；Stun 300×145 / 200×2 / 600×2 / 1200×2 / 2400×1；StunRegen 5×147 / 10×2 / 20×2 / 40×1；OutOfRange 20.0×152。
- 恢复曲线 5 种：145 默认 + 2×(4,8,12,18,28) + 2×(2,4,8,12,18) + 1×(8,12,18,28,42) + 2×`[(10,1)]`；前 3 种特化只落在 32 艘 `Factory=12, UnitMovingType=9` 船的 5 个 Common 上。
- 士气规则 7 个在用：`#59024`138、`#74524`3、`#77147`3、`#59214`1（同一默认值）＋ `#73883`2、`#73905`2、`#73974`1（舰用，ChanceReussite_Min=1.0）；`#115168` 0 入边。
- 经验等级 6 个：Suppression_Regeneration=1..6，ChanceReussite_TestMoral=0.6..1.4，两个 Multiplier 全 1.0；0 ObjectReference 入边。
- T-34 链（全部实读）：#19914 → selector #21116 → #34656 → #47511；#47511 的 11 值见 §1；#59365 四向 #81262=7 / #81198=6 / #81199=5 / #81199=5；`#47511` 33 单位 = #34656 28 + #34677 5。
- 两个“未用”Common 的真归宿：#58906←#47204（23 FOB）、#111318←#108789/#109238/#109370（32 反舰弹）；均 9 属性、Stun200/Regen5/curve[(10,1)]/effects #81090–93；#58906→#81094→#94080 无 BaseBlindage，#111318→#59253→#81311=4。

### 10.2 文档 / 社区来源

**仓库内**
- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（本档案字段规格）；[02-defense.md](../02-defense.md) › TModernWarfareCommonDamageDescriptor（63–70；旧浅层，已逐项复核）；[00-overview.md](../00-overview.md)（旧“未用 Common”见 §6 更正）。
- [schema_reference.json](../../../data/reports/schema_reference.json) › `TModernWarfareCommonDamageDescriptor`；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md)（152 实例 / 11 属性）；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.5（316–339）、§4.4（455–486）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.3。
- WGRD Toolkit：[units.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md)（Suppression and stun / Applied effect fields / Actual morale calculation）；[weapons.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md)（Damage and suppression）；[values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)（Unset）。
- rd_mod：[DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) §5（CommonDamageDescriptor 树、BaseBlindage−4）；[COMBAT_MODEL.md](../../../archive/research/rd_mod-src/modern%20data/COMBAT_MODEL.md) §2（KE/HEAT/HE 公式）；[CLU_DAMAGE_RESEARCH.md](../../../archive/research/rd_mod-src/development/docs/CLU_DAMAGE_RESEARCH.md)（TGameplayArmeArmureContainer 65×30、装甲档）。
- 数据文件：[everything.ndfbin](../../../data/ndf/everything.ndfbin)；[schema_reference.json](../../../data/reports/schema_reference.json)。

**社区 / 网络（本轮读过）**
- [Wargame Internal Values Manual](https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex)（CommonDamageDescriptor 各字段英文说明；旧版）。原始 tex：<https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex>。
- [Wargame Values Manual](https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.tex)（Morale → Suppression / Suppression Cooldown / Stunning / Veterancy against Stun Time）。原始 tex：<https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.tex>。
- [Eugen 官方 Damage 页](https://www.wargame-rd.com/en/rd-gameplay-damage.html)（四向装甲/暴击；无 Common 字段公式）。
- [ResidentMario/wargame-data](https://github.com/ResidentMario/wargame-data)（字段导出/README；StunDamageRegen 等）。
- [WARNO-DATA In-Depth Guide](https://github-wiki-see.page/m/dreamfarer/WARNO-DATA/wiki/In-Depth-Guide)（同名字段在 WARNO 的 `[...OutOfRange]=等待恢复秒数`；只作对照，不同游戏，**不是** WGRD 证据）。
- [Steam 200-Page Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292)（suppression 是 morale damage，越高越易 stun）。
- 检索关键词：`TModernWarfareCommonDamageDescriptor`、`SuppressDamagesRegenRatioOutOfRange`、`StunDamagesToGetStunned`、`PaliersPhysicalDamages`、`PaliersSuppressDamages`、`MaxSuppressionDamages`、`TestMoralRollRule`；未找到 WGRD 的逐字段官方说明/源码级注释，均以社区手册 + 数据反查互证。

---

## 附录 A：5 个舰船 Common = 32 艘船

| Common | 单位（均带 `Unit_` 前缀） |
|---|---|
| `#55284`（5） | Chamsuri、Fremantle、Osa、Paek_Ku_52、Pegasus |
| `#55313`（10） | Combat_Boat、Howitzer、Komar、LCM_8、PC_Chong_ju、Shantou、Shmel、Type_068_Yuqing、Type_62_Shangai、Zippo |
| `#55322`（5） | Donghae、Nanuchka_III、Pohang、Tarantul_III、Type_037_II |
| `#55357`（10） | Hatsuyuki、Kongo、Lafayette、Najin、Oliver_Hazard_Perry、Sovremenny、Type_051_Luda、Type_053HT_Jianghu_III、Type_21_Frigate、Udaloy_II |
| `#55391`（2） | LCU1610、Muna |

全部 `Factory=12`、`UnitMovingType=9`。三档：1000/600/10（#55313、#55391）、2000/1200/20（#55284、#55322）、4000/2400/40（#55357）。

## 附录 B：#47511 的 33 个单位

`#34656` 的 28 个：`Unit_AMX13_FL12_NL`、`Unit_AMX13_FL15_NL`、`Unit_AMX_10_P_HOT`、`Unit_AMX_10_P_Milan`、`Unit_AMX_10_RC`、`Unit_AMX_13_90`、`Unit_AMX_13_Harpon`、`Unit_AMX_PRAT_NL`、`Unit_AMX_PRVR_NL`、`Unit_Ikv_105`、`Unit_Ikv_91`、`Unit_Jaguar_2`、`Unit_Kanonjagdpanzer`、`Unit_M113A1_MRV_ANZ`、`Unit_M41_DK`、`Unit_M8_Buford`、`Unit_Rooikat_105_SA`、`Unit_Rooikat_76_SA`、`Unit_Rooikat_CMD_SA`、`Unit_Rooikat_ZA_35_SA`、`Unit_Rooikat_ZA_HVM_SA`、`Unit_Sturmi`、`Unit_T34B`、`Unit_T34_85M`、`Unit_T34_85M1`、`Unit_T_34_NK`、`Unit_T_34_URSS`、`Unit_Type_63_II_CHI`。

`#34677` 的 5 个：`Unit_AMX13_VTT`、`Unit_AMX_10_P`、`Unit_AMX_PRI_NL`、`Unit_BMP1D`、`Unit_BTR90_URSS`。

## 附录 C：8 个 TModernWarfareTestMoralRollRule

| 规则 | 引用数 | FrequenceTestMoral | ChanceReussite_Min | MalusPhysicalDamage | MalusTestsSuccessifs | MalusArmeVide | BonusUniteCommandement |
|---|---:|---:|---:|---:|---:|---:|---:|
| `#59024` | 138 | 15 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |
| `#59214` | 1 | 15 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |
| `#74524` | 3 | 15 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |
| `#77147` | 3 | 15 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |
| `#115168` | 0 | 15 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |
| `#73883` | 2 | — | 1.0 | — | — | — | 1.0 |
| `#73905` | 2 | — | 1.0 | — | — | — | 1.0 |
| `#73974` | 1 | — | 1.0 | — | — | — | 1.0 |

（“—”= 该属性未写，不是 0；旧手册说缺 `FrequenceTestMoral` 的规则不测。）

## 附录 D：数值全分布（152 个 Common）

| 字段 | 分布 |
|---|---|
| `MaxSuppressionDamages` | 800×145；1000×2（#55313、#55391）；2000×2（#55284、#55322）；4000×1（#55357）；缺 2（#58906、#111318） |
| `StunDamagesToGetStunned` | 300×145；200×2（FOB/导弹）；600×2；1200×2；2400×1 |
| `StunDamagesRegen` | 5×147；10×2；20×2；40×1 |
| `SuppressDamagesRegenRatioOutOfRange` | 20.0×152 |
| `PaliersSuppressDamages` | `[0.0,0.25,0.5,0.75]`×152 |
| `PaliersPhysicalDamages` | `[0.0,0.5,0.75]`×152 |
| `SuppressDamagesEffects` | `[59016..59019]`×150；`[81090..81093]`×2 |
| `PhysicalDamagesEffects` | `[59021,59022,59023]`×152 |
| `BlindageProperties` | 144 个目标（138×1 + 6 个共享）；见 §4.7 |
| `TestMoralRollRule` | 7 个在用 + 缺 2；见附录 C |

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://github.com/dreamfarer/WARNO-DATA/wiki/In-Depth-Guide（WARNO 同名字段的旁证：OutOfRange=恢复开始前等待秒数；不同作品，只用于对照、不作 WGRD 证据）
