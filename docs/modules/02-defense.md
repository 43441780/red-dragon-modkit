# 02 · 防御 / 伤害 / 致命伤模块（22 类）

> 数据：`data\ndf\everything.ndfbin`（375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）逐类重算；填充与样本对 `data\reports\schema_reference.json`。`#数字`=NDF object id；“**在用**”＝从 2,204 个单位的 `Modules → TModuleSelector → Default` 可达（库存数≠在用数）。`schema_reference` 的 TableString samples 是字符串索引（如 `10431`），本文用解码后的实值（`DamageController`、`Experience`）。
> 置信度：**确定**＝字段名、引用结构、实例数、取值与英文文档互证；**推测**＝结构强但未实机；**不确定**＝只能实验。粗体＝装配优先项。`Roll`/`TimeOut`/倍率均为原值。主依据：WGRD Mod Toolkit `parameters/units.md`、`movement-sensors.md`，`docs/NDF_WEAPONS.md`，及 [Eugen 官方 Damage 页](http://www.wargame-rd.com/en/rd-gameplay-damage.html)。
> 22 类合计 **699** 个实例；`TCriticalEffect_*` 13 类的 130 个对象只是全部 133 个致命效果对象的一部分（另见总览后说明）。

## 总览

| 类名 | 中文名 | 实例数（在用） | 一句话 | 置信度 |
|---|---|---:|---|---|
| `TModernWarfareDamageModuleDescriptor` | 现代战争伤害模块 | 209（205） | 耐久/HUD 血量 + 自动朝向；`CommonDamageDescriptor` 的宿主 | 确定 |
| `TModernWarfareCommonDamageDescriptor` | 通用伤害参数 | 152（150） | 护甲组、掉血/压制档位、眩晕与士气规则的公共容器 | 确定 |
| `TBlindageProperties` | 四向装甲组 | 144（143） | 前/侧/后/顶 4 个 `TArmorDescriptor` 的引用组合 | 确定 |
| `TArmorDescriptor` | 单面装甲描述符 | 35（26） | `Name` + `BaseBlindage`；卡面装甲 = max(0, 值−4) | 确定 |
| `TPhysicalDamagesEffects` | 掉血档位减益 | 3（3） | 掉血 3 档对应的速度/转向/射速倍率（全库共用一套） | 确定 |
| `TSuppressDamagesEffects` | 压制档位减益 | 8（4） | 压制 4 档对应的散布/射速/速度/命中惩罚 | 确定 |
| `TCriticalEffectModuleDescriptor` | 致命伤模块 | 9（9） | 按 9 种车型共用的受击致命效果表（前/侧/后/地形） | 确定 |
| `TCriticalEffect_ReduceSpeed` | 致命伤·减速/停车 | 37（37） | 速度 × `Multiplier`；缺 `Multiplier` 的 9 个≈0（停车） | 确定 |
| `TCriticalEffect_LoseFuel` | 致命伤·漏油 | 17（17） | `LossRatio` 损失比例；带 `TimeOut` 为泄漏速率，无则瞬间见底 | 确定 |
| `TCriticalEffect_DisableShoot` | 致命伤·停火 | 10（10） | 限时禁止开火（武器卡壳/失火/炮手伤亡…） | 确定 |
| `TCriticalEffect_DisableShootInMotion` | 致命伤·行进间停火 | 3（3） | 限时禁止行进间开火（Stabilization malfunctioning） | 推测 |
| `TCriticalEffect_AddDamages` | 致命伤·追加伤害 | 18（18） | 临界命中时立即追加固定伤害（可自毁） | 确定 |
| `TCriticalEffect_ReduceRotation` | 致命伤·旋转减速 | 3（3） | 某类转速 × `Multiplier`（车体或炮塔未定） | 推测 |
| `TCriticalEffect_RemoveAmmo` | 致命伤·损失弹药 | 10（10） | 立即按 `LossRatio` 清空备弹 | 确定 |
| `TCriticalEffect_LimitVision` | 致命伤·限制视野 | 10（10） | 视距上限压到 `MaxRange`（恒 6000.0） | 确定 |
| `TCriticalEffect_LimitPrecision` | 致命伤·限制精度 | 12（12） | 精度限制 `Limitation`（0.05/0.15），可选限制机枪 | 确定 |
| `TCriticalEffect_ReduceIdentification` | 致命伤·降低识别 | 5（5） | 限时干扰观瞄/雷达的识别 | 确定 |
| `TCriticalEffect_IncreaseFuelConsumption` | 致命伤·增加油耗 | 3（3） | 地形触发，油耗 × `Multiplier`（2.0） | 确定 |
| `TCriticalEffect_Disrupt` | 致命伤·中断（疑似失控） | 1（1） | 仅直升机尾桨：短时“中断/失控”，效果未定 | 不确定 |
| `TCriticalEffect_ReduceHelicoManiability` | 致命伤·直升机操控下降 | 1（1） | 直升机操控 × `Multiplier`（0.25，总距故障） | 确定 |
| `TInflammableModuleDescriptor` | 易燃模块（点火挂点） | 1（1） | 全单位共用的 1 个无参数标记对象 | 推测 |
| `TModernWarfareTestMoralRollRule` | 士气测试规则 | 8（7） | 伤害/连败/空武器扣概率、友军加成的士气判定规则 | 确定 |

### 主链与共享点

```text
TUniteAuSolDescriptor.Modules["Damage"] → TModuleSelector.Default → TModernWarfareDamageModuleDescriptor
  └ CommonDamageDescriptor → TModernWarfareCommonDamageDescriptor
       ├ BlindageProperties → TBlindageProperties → 4× TArmorDescriptor
       ├ PhysicalDamagesEffects[3] → TPhysicalDamagesEffects
       ├ SuppressDamagesEffects[4] → TSuppressDamagesEffects
       └ TestMoralRollRule → TModernWarfareTestMoralRollRule
TUniteAuSolDescriptor.Modules["CriticModule"] → TModuleSelector.Default → TCriticalEffectModuleDescriptor
  └ EffectsOnFront / EffectsOnSides / EffectsOnRear / EffectsFromTerrain[] → TCriticalEffect_*（Roll 区间 1–10）
TUniteAuSolDescriptor.Modules["Inflammable"] → TModuleSelector.Default → TInflammableModuleDescriptor
TMouvementHandler*.CriticalEffectModule ─────────────────→ 同一份 TCriticalEffectModuleDescriptor
```

- **全勤**：2,204/2,204 个单位都有 `Damage`、`CriticModule`、`Inflammable`（`docs/UNIT_AUTHORING_GUIDE.md` §3.3）；三者的模块值都是 `TModuleSelector`，经 `Default` 到实现类。
- **共享是常态**：209 个伤害模块只有 205 个在用（最热 `#45216` 270 单位、`#34567` 172、`#34904` 159）；152 个 Common 150 在用；9 份致命伤表按车型共用（Chenilles `#34437` **774**、ToutTerrain `#34411` 436、Infanterie `#34537` 372、Heli `#43694` 262、Airplane `#45192` 279、Roues `#35338` 49，BoatMedium/Small/Heavy = 10/12/10）；3 个物理效果共享给全部 152 个 Common，4 个在用压制效果共享给 150 个 Common。**改哪层就克隆哪层，并同时克隆它的父对象。**
- **T-34 链**：`Unit_T34_85M #19914` → Damage selector `#21116` → `#34656` → Common `#47511` → Blindage `#59365` → 前 `#81262`(7)、侧 `#81198`(6)、后 `#81199`(5)=顶 `#81199`(5)；物理 `#59021–#59023`，压制 `#59016–#59019`，士气 `#59024`。CriticModule selector `#20888` → `#34437 CriticalEffectModule_Chenilles`；Inflammable selector `#20863` → `#34415`。`#34656`/`#47511`/`#59365` 分别服务 28/33/33 个单位（Common 被 2 个伤害模块、33 单位用）。
- **不要照抄的未用对象**：4 个未用伤害模块（`#47204/#108789/#109238/#109370`）缺 `AutoOrientation`；2 个未用 Common（`#58906/#111318`）缺 `MaxSuppressionDamages`/`TestMoralRollRule`；`#81094` 四向指向缺 `BaseBlindage` 的 `#94080`；`#81090–#81093` 是未用旧压制效果表。像旧版本/模板残留。
- **范围提醒**：本组不含 `TCriticalEffect_DieDieDie`（1 个，直升机 Rear 10）、`TCriticalEffect_EvacuateAirplane`（2 个）；加上它们才是 9 份 CE 的全部 133 个效果对象，且这 133 个每个只被引用 1 次。

## TModernWarfareDamageModuleDescriptor

- **1) 作用与置信度：确定。** `Modules["Damage"]` 的最终模块：本体耐久与 HUD 血量 + 一个 `CommonDamageDescriptor` 入口，`AutoOrientation`/`Transporter`/`IsTargetableAsBoat` 为可选标记；209 实例、205 在用、覆盖 2,204 单位。
- **2) 关键属性（8）**：**`MaxDamages`**（Float32；本体耐久；1.0–300.0，10.0×165/209，T-34 10.0，Udaloy II 300）；**`MaxHPForHUD`**（UInt32；HUD 血格；1–100，10×164，T-34 10；22 个在用模块/36 个单位与 `MaxDamages` 不等，移动类型全为 9/7/8 = 海军/两栖，如 300→20）；**`CommonDamageDescriptor`**（ObjectReference；209/209 → `TModernWarfareCommonDamageDescriptor`，T-34 `#47511`）；`AutoOrientation`（Bool；185/209=True；24 个缺省 = 4 个未用模块 + 20 个在用模块，后者服务 32 艘船；T-34=True）；`Transporter`（TableString；33/209 恒 `"Transporter"`，对应 287 个运输载具单位）；`IsTargetableAsBoat`（Bool；18/209=True → 26 艘船）；`ControllerName`（TableString；209/209=`DamageController`）；`Experience`（TableString；209/209=`"Experience"`，疑为经验配置键，用途未解）。
- **3) 调用关系。** 出：`CommonDamageDescriptor` 209 条 → 152 个 Common。入：`TModuleSelector.Default` 209 条（每模块恰 1 个）；单位 `Modules["Damage"]` → selector 2,204 条（205 个 selector）。共享：`#45216` 270 单位、`#34567` 172、`#34904` 159；T-34 `#34656` 被 28 单位用。T-34：`#19914 → selector #21116 → #34656 → #47511`。
- **4) 拼装提示。** 克隆 T-34 的 `#34656`（要通用 10 血也可用 `#45216`）→ 改 `MaxDamages`/`MaxHPForHUD`（建议同步），`CommonDamageDescriptor` 指向新克隆 Common，`ControllerName` 保持 `DamageController`；用 `link 单位 DamageController <新模块>`。坑：`#34656`/`#45216` 都是共享对象，别直接改；4 个未用模块没有 `AutoOrientation` 且无单位用，不作模板。
- **5) 待验证 / 实验。** D1：复制 `Unit_T34_85M`，克隆 `#34656`，`MaxDamages 10→20`（`MaxHPForHUD` 同步 20），看军械库耐久是否显示 20、实际需两倍伤害才毁；D2：只把 `MaxHPForHUD` 10→4，看卡面/血条哪个变，分清 UI 与本体。

## TModernWarfareCommonDamageDescriptor

- **1) 作用与置信度：确定。** 把 4 向装甲、3 档掉血效果、4 档压制效果、眩晕/恢复曲线与士气规则打包；152 实例（150 在用）。英文教程 `units.md`：掉血档按已损失生命比例、压制档按压制值÷有效上限选择。
- **2) 关键属性（11；下表 8 个，其余见下）**：**`BlindageProperties`**（ObjectReference；152/152 → `TBlindageProperties`，T-34 `#59365`）；**`PaliersPhysicalDamages`**（List\<Float32\>；掉血档；152/152 全=`[0.0, 0.5, 0.75]`）；**`PhysicalDamagesEffects`**（List\<ObjectRef\>；3 项，与上表逐项对应；152/152 共用 `#59021/#59022/#59023`）；**`PaliersSuppressDamages`**（List\<Float32\>；152/152 全=`[0.0, 0.25, 0.5, 0.75]`）；**`SuppressDamagesEffects`**（List\<ObjectRef\>；4 项；150 个在用 Common 全用 `#59016–#59019`）；**`MaxSuppressionDamages`**（Float32；压制容量（老兵系数另乘）；150/152，800×145、2000×2、1000×2、4000×1，T-34 800）；**`StunDamagesToGetStunned`**（Float32；致晕阈值；152/152，300×145、200–2400）；**`TestMoralRollRule`**（ObjectReference；150/152 → 7 个在用规则，T-34 `#59024`）。
- **3) 调用关系。** 入：`TModernWarfareDamageModuleDescriptor.CommonDamageDescriptor` 209 条 → 152 对象。出：`BlindageProperties` 152；`PhysicalDamagesEffects` 456 条（152×3）；`SuppressDamagesEffects` 608 条（152×4）；`TestMoralRollRule` 150 条。T-34 `#47511` 被 2 个伤害模块、33 单位用。
- **4) 拼装提示。** 克隆 T-34 的 `#47511`；保留两个 paliers 的升序与长度 3/4，效果列表必须同长并按位置对应；`BlindageProperties`/`TestMoralRollRule` 指向克隆的下层。要改倍率就连 `TPhysicalDamagesEffects`/`TSuppressDamagesEffects` 一起克隆（共享对象）。坑：别直接改 `#47511`；`#58906/#111318` 缺 `MaxSuppressionDamages` 和士气规则，不用作模板。
- **5) 待验证 / 实验。** D3：复制 T-34，克隆 `#47511` 及下游，`MaxSuppressionDamages 800→100`，用榴弹/机炮扫射，看压制条是否更快顶满并提前出现减速/散布；D4：`StunDamagesToGetStunned 300→50`，连续压制是否更易触发眩晕。
- **其余属性**：`StunDamagesRegen`（Float32；5.0×147，152/152，5–40）；`SuppressDamagesRegenRatio`（List\<EugFloat2\>；秒→恢复倍率，145/152 默认 `[(1,.2),(10,.5),(30,1),(40,2),(50,3)]`，5 个在用特例是同形更大倍率，2 个未用对象只有 `[(10,1)]`）；`SuppressDamagesRegenRatioOutOfRange`（Float32；恒 20.0，152/152；曲线外恢复倍率，含义待验证）。

## TBlindageProperties

- **1) 作用与置信度：确定。** 一个单位四向装甲的引用组：仅 4 个 ObjectReference，没有数值；144 实例（143 在用）。
- **2) 关键属性（4）**：**`ArmorDescriptorFront`**（ObjectReference；144/144 → `TArmorDescriptor`；27 个不同目标，最高 `#81198` 9 份、`#81262` 9 份；T-34 `#81262`=7）；**`ArmorDescriptorSides`**（144/144；16 个目标，`#81198` 21 份；T-34 `#81198`=6）；**`ArmorDescriptorRear`**（144/144；10 个目标，`#81198` 47 份；T-34 `#81199`=5）；**`ArmorDescriptorTop`**（144/144；8 个目标，`#81198` 49 份；T-34 `#81199`=5）。
- **3) 调用关系。** 入：`TModernWarfareCommonDamageDescriptor.BlindageProperties` 152 条 → 144 对象（1×138、2×4、3×2 共享）。出：4×144=576 条，分别是前 144→27 个、侧 144→16 个、后 144→10 个、顶 144→8 个 `TArmorDescriptor`。T-34 `#59365` 只被 `#47511` 引用（随 Common 服务 33 单位）。
- **4) 拼装提示。** 克隆 T-34 `#59365`，四个字段只换引用；原版大量复用既有 `TArmorDescriptor`（如 `#81198`=6 被 126 处引用），只换引用不会改别人数据；要改 `BaseBlindage` 必须另克隆装甲对象。坑：后/顶常同对象、前/侧常不同，不要四向填同一个新对象；144 个中的一个 `#81094` 无单位用且四向都指缺 `BaseBlindage` 的 `#94080`，别拿它做模板。
- **5) 待验证 / 实验。** D5：复制 T-34，克隆 `#59365`，把 `ArmorDescriptorFront` 从 `#81262`(7) 换为 `#82300`(17)，接回 `#47511`/`#34656`，看卡面正甲 3→13 且从正面挨 AP 弹更难被击穿；侧面保持 6 作对照。

## TArmorDescriptor

- **1) 作用与置信度：确定。** 单面装甲记录：`Name`（本地化哈希）+ `BaseBlindage`；没有倾角/复合装甲。35 实例、26 在用；在用的 `BaseBlindage` 恰为 2–27 各 1 个，1 与 28–34 存在但未被任何单位使用；`#94080` 连字段都没有（未用，数值按 0）。
- **2) 关键属性（类仅声明 2 个）**：**`BaseBlindage`**（UInt32；34/35 填；1–34 各一次；卡面 = max(0, 值−4)（`NDF_WEAPONS.md` 已对 T-80/AB.205 验证）；T-34 前 7/侧 6/后 5/顶 5 → 3/2/1/1；T-80 17/12/7/7 → 13/8/3/3；AB.205 4/4/4/4 → 0/0/0/0）；`Name`（LocalisationHash；35/35；如 `108108023986506` 7 次；.dic 查不到，纯标识/本地化，非玩法数值）。
- **3) 调用关系。** 入：`TBlindageProperties` 的 4 个字段共 576 条 → 35 对象（最高 `#81198` 126 次、`#81262` 96、`#81500` 62、`#81199` 61）；每个被引用对象被多处共用。出：无。T-34 四向：`#81262`、`#81198`、`#81199`、`#81199`（后=顶）。
- **4) 拼装提示。** 改单面装甲：克隆 T-34 前甲 `#81262`（7），只改 `BaseBlindage`，`Name` 可沿用；要“零装甲”用现有 `#81311`（4→卡面 0）。坑：`#81262` 被 96 处装甲槽引用、`#81198` 126 处，直接改会波及大量单位；`#94080` 无 `BaseBlindage`（0）且未用，不要克隆它；高值 28–34 的装甲对象存在但未用，可作模板；只有四向、无倾角/反应装甲区分。
- **5) 待验证 / 实验。** D6：复制 `Unit_T34_85M`；克隆 `#81262`，`BaseBlindage 7→34`，接回克隆的 `#59365`→`#47511`→`#34656`，看卡面正面装甲 3→30，并让敌 AP 弹打正面验证内部减伤是否随卡面变化；改回 4 应显示 0。

## TPhysicalDamagesEffects

- **1) 作用与置信度：确定。** 掉血档的“车辆减益包”：3 个对象由全部 152 个 Common 共用，按 `PaliersPhysicalDamages=[0,.5,.75]` 的**下标**取用；表现是值 1.0（无减益）→0.9（掉 50% 血）→0.8（掉 75% 血），只改速度/转向，不改射速。
- **2) 关键属性（5）**：**`VehiculeSpeedModifier`**（Float32；3/3；1.0/0.9/0.8）；**`VehiculeChassisRotationSpeedModifier`**（Float32；3/3；1.0/0.9/0.8）；**`VehiculeTurretRotationSpeedModifier`**（Float32；3/3；1.0/0.9/0.8）；`VehiculeFiringRateMultiplier`（Float32；3/3 恒 1.0）；`CanonFiringRateMultiplier`（Float32；3/3 恒 1.0）。
- **3) 调用关系。** 入：仅 `TModernWarfareCommonDamageDescriptor.PhysicalDamagesEffects`，456 条（152×3）；3 个对象各被 152 个 Common 引用，无其他入边。出：无。T-34 指向 `#59021`、`#59022`、`#59023`（依次全 1.0、0.9、0.8）。`Inf*` 字段不在此类。
- **4) 拼装提示。** 模板：整组克隆 `#59021–#59023`（若只改一档，也必须重建列表为 3 项）；列表顺序必须与 `PaliersPhysicalDamages` 一一对应。坑：全库只有这一套 3 个对象，改动直接波及 150 个在用 Common；值都是乘数，1.0=不减；`CanonFiringRateMultiplier` 与 `VehiculeFiringRateMultiplier` 对坦克主炮谁生效须实验（D8）。
- **5) 待验证 / 实验。** D7：复制 T-34，克隆 `#47511` 与 `#59023`，把 `VehiculeSpeedModifier 0.8→0.2`，打到掉血 ≥75% 后看车速是否只剩 20%；D8：把 `#59023` 的 `VehiculeFiringRateMultiplier 1.0→0.2`（再试 `CanonFiringRateMultiplier`），看坦克炮射速是否变慢，判定坦克主炮归哪一列。

## TSuppressDamagesEffects

- **1) 作用与置信度：确定。** 压制 4 档的减益包：8 个实例中 4 个在用（`#59016–#59019`，被 150 个在用 Common 共用），另 4 个 `#81090–#81093` 只被 2 个未用 Common 引用；按 `PaliersSuppressDamages=[0,.25,.5,.75]` 下标取用，内容为散布/射速/速度/命中惩罚。
- **2) 关键属性（9；列 8 个）**：**`InfAndCanonSpeedModifier`**（Float32；4/8；1.0/0.5）；`InfAndCanonDispersionMultiplier`（Float32；8/8；1.0/1.5/2.0/2.5）；`InfDamagesMultiplier`（Float32；4/8；恒 1.0）；**`InfFiringRateMultiplier`**（Float32；4/8；1.0/0.83/0.625/0.33）；**`VehiculeFiringRateMultiplier`**（Float32；4/8；1.0/0.83/0.625/0.33）；`VehiculeDispersionMultiplier`（Float32；8/8；1.0/1.25/1.67/2.5）；`ArtilleryDispersionMultiplier`（Float32；8/8；1.0/2.0/3.0）；**`HitModifier`**（Float32；3/8；−0.05/−0.15/−0.30）。**其余**：`CanonFiringRateMultiplier`（3/8；1.0/0.66/0.5）。
- **3) 调用关系。** 入：仅 `TModernWarfareCommonDamageDescriptor.SuppressDamagesEffects` 608 条（152×4）；`#59016–#59019` 各被 150 个 Common 引用；`#81090–#81093` 仅被 `#58906`/`#111318` 引用（均未用）。出：无。T-34 指向 `#59016–#59019`。
- **4) 拼装提示。** 模板用 T-34 整套 `#59016–#59019`：4 个都要，按 `PaliersSuppressDamages` 顺序排；`Inf*`/`HitModifier` 是可选字段（4/8、3/8 填），不写时推测按 1.0/0 处理。要改某档先克隆 Common 与对应效果对象。坑：不要复用旧 4 件套 `#81090–#81093`；150 个 Common 共享当前 4 个对象，在项目里 clone 后再换列表项。
- **5) 待验证 / 实验。** D9：复制 T-34，克隆 `#47511` 与 `#59019`，`HitModifier −0.3→−0.9`，被火炮压制到最高档（≥75%）后看它反击的命中率是否骤降、解除压制后恢复；D10：复制 `Unit_CHI_85_Riflemen` 同法，把 `#59018.InfAndCanonSpeedModifier 0.5→0.05`，压制到 50–75% 档看步兵是否几乎不走。

## TCriticalEffectModuleDescriptor

- **1) 作用与置信度：确定。** 车型级“受击致命伤表”：`EffectsOnFront/Sides/Rear/FromTerrain` 四个列表各存一串 `TCriticalEffect_*`，`Bounds` 限定 Roll 范围；9 份按 `_ShortDatabaseName` 分给 9 种车型，`Infanterie` 四表全空（官方说明步兵不吃暴击）。
- **2) 关键属性（8）**：`_ShortDatabaseName`（TableString；9/9；`CriticalEffectModule_ToutTerrain`、`Chenilles`、`Infanterie`、`Roues`、`BoatMedium`、`BoatSmall`、`BoatHeavy`、`Helico`、`Airplane`）；`ControllerName`（TableString；9/9=`CriticalEffectController`）；**`EffectsOnFront`**（List\<ObjectRef\>；8/9，4–7 项；T-34 5）；**`EffectsOnSides`**（8/9，3–7；T-34 6）；**`EffectsOnRear`**（8/9，3–5；T-34 5）；`EffectsFromTerrain`（List；仅 3/9：ToutTerrain/Chenilles/Roues，各 3 项；T-34 3）；`Bounds`（Map；9/9 全 `{1:10}`）；`TerrainCriticalEffectTimer`（Float32；9/9，5.0×6、1.0×3（Boat 三档））。
- **3) 调用关系。** 入：`TModuleSelector.Default` 9 条（每 CE 一个）；`TMouvementHandler*.CriticalEffectModule` 直连 559 条（Airplane 279 + LandVehicle 211 + Helicopter 69 个处理器对象；处理器也共享）。按单位计：Chenilles 774、ToutTerrain 436、Infanterie 372、Heli 262、Airplane 279、Roues 49、Boat 10/12/10，合计 2,204。出：4 个列表 → 133 个 `TCriticalEffect_*`（含本组外 DieDieDie×1、EvacuateAirplane×2），每个效果对象恰被 1 个 CE 引用。T-34：selector `#20888` → `#34437`（Chenilles）；其 `MouvementHandler.CriticalEffectModule` 也指 `#34437`。
- **4) 拼装提示。** 按车型选模板克隆：履带 T-34 `#34437`、全地形 `#34411`、轮式 `#35338`、空 `#45192`、直升机 `#43694`；步兵表 `#34537` 为空可作“无暴击”模板。克隆 CE 后：① 通过 selector 改 `Default`，② **同时改 `MouvementHandler.CriticalEffectModule`**（同一 CE 还有这条入边），否则两处可能不一致；③ 要改某个效果先克隆该效果对象；④ 四个列表的 Roll 区间保持在 `Bounds {1:10}` 内且同方向不重叠（同区间可并列多个效果），按区间升序排。坑：`#34437` 一条 CE 服务 774 单位，直接改会波及全库履带车。
- **5) 待验证 / 实验。** D11：复制 `Unit_T34_85M`；克隆 `#34437` 及其 selector/移动处理器引用，清空 `EffectsFromTerrain` → 开进森林/泥地应不再出现 `Rough ground`/`Track in the mud` 等地形暴击与掉速；D12：把 `TerrainCriticalEffectTimer 5.0→0.1`，同路线地形暴击应明显更频繁（确认它是间隔/冷却）。

## TCriticalEffect_ReduceSpeed

- **1) 作用与置信度：确定。** 限时把速度乘以 `Multiplier`。37 个实例、数量最多；缺 `Multiplier` 的 9 个 Token 全是 `Detracked` / `Engine stall` / `Stuck in the mud` / `Lost track / transaxial broke`（官方 Damage 页称这些会 immobilised），推定为 0（停车）。`Roll` 区间语义见“不确定项”。
- **2) 关键属性（4）**：**`Roll`**（Map；区间 `{lo:hi}`；37/37，全部 1–10，同方向互不重叠）；**`Multiplier`**（Float32；速度倍率；28/37，0.10–0.90；缺省 9 个≈0）；**`TimeOut`**（Float32；秒；37/37，15–120（60 最多））；`Token`（LocalisationHash；37/37，已解：`Track / transaxial hit`、`Gearbox hit`、`Detracked`、`Track in the mud`…）。
- **3) 调用关系。** 仅入 `TCriticalEffectModuleDescriptor.Effects*`：侧 13、后 12、地形 6、前 6，共 37，全为 1:1 引用。T-34 有 6 条：`#47348` 侧 {4:6}/60s/0.5、`#47351` 侧 {9:9}/60s（Lost track…）、`#47354` 后 {3:5}/120s/0.25、`#47356` 后 {8:9}/120s（Engine stall）、`#47360` 地形 {8:9}/15s/0.5、`#47361` 地形 {10:10}/60s（Detracked）。
- **4) 拼装提示。** 模板 T-34 `#47348`（侧 {4:6}/60s/0.5）或 `#47354`（后 {3:5}/120s/0.25）。同时克隆 CE `#34437` 和要改的效果对象；改 `Roll`/`TimeOut`/`Multiplier`；`Roll` 必须落在 Bounds 内且不与同向其他档重叠；缺 `Multiplier` 是“停车”而非“无效果”，要轻微减速务必写值。Token 只影响 UI 文案，可沿用/换配对。
- **5) 待验证 / 实验。** D13：复制 T-34，克隆 CE `#34437` 与 `#47348`，`Multiplier 0.5→0.05`、`TimeOut 60→30`，侧甲被机炮打出暴击后看车速是否 30 秒几乎为 0；D14：把 `EffectsOnSides` 里其余条目删掉、`Roll {4:6}→{1:10}`，若每次侧暴击都出现 `Track / transaxial hit` 与减速，即验证 Roll 是 1–10 掷骰区间。

## TCriticalEffect_LoseFuel

- **1) 作用与置信度：确定。** 漏油/油箱爆炸：`LossRatio`=损失比例；带 `TimeOut` 时是泄漏（WGRD Toolkit：速率 = 容量×`LossRatio`/`TimeOut`），无 `TimeOut` 的 7 个对象 `LossRatio` 全为 1.0，即瞬间损失全部燃料。17 个实例都用。
- **2) 关键属性（4）**：`Roll`（Map；17/17）；**`LossRatio`**（Float32；17/17；0.25×4、0.5×6、1.0×7）；**`TimeOut`**（Float32；10/17，10 或 60 秒；另 7 个缺省全配 `LossRatio=1.0`）；`Token`（LocalisationHash；17/17：`Fuel leak`、`Major fuel leak`、`Fuel tank explosion`、`Kerosene leak`、`Turbine failure`）。
- **3) 调用关系。** 仅入 `TCriticalEffectModuleDescriptor.Effects*`：后 10、侧 6、前 1，共 17。T-34 有 3 条：`#47350` 侧 {7:8}/60s/0.25（Fuel leak）、`#47355` 后 {6:7}/60s/0.5（Major fuel leak）、`#47357` 后 {10:10}/无 TimeOut/1.0（Fuel tank explosion）。
- **4) 拼装提示。** 模板 `#47350`（0.25/60s）或 `#47357`（1.0/无超时、瞬间清空）。克隆 CE + 效果；改 `LossRatio`/`TimeOut`。坑：无 `TimeOut` 在本文按“瞬间损失 `LossRatio` 比例”解——若照 WGRD Toolkit 原文“sets remaining fuel to capacity×LossRatio”字面，=1.0 会满油，与 `Fuel tank explosion` 矛盾；以 D15 为准。数值用 0–1 小数，不是百分数。
- **5) 待验证 / 实验。** D15：复制 T-34，克隆 CE `#34437` 与 `#47355`，把 `LossRatio 0.5→1.0`、`TimeOut 60→0`，从侧/后打出暴击后看油量是否瞬清；也可保留 `TimeOut 60` 看 60 秒漏光，验证速率公式。另把 `#47350` 的 `LossRatio 0.25→0`（保留 TimeOut）作“有漏油提示但不掉油”的对照。

## TCriticalEffect_DisableShoot

- **1) 作用与置信度：确定。** 限时禁止开火；10 个实例，`Token` 取值为 `Weapons jammed`、`Fire in arms room`、`Turret crew losses`、`Turret crew unconscious`、`Weapon system reboot`、`Fire control malfunctioning` 等，与官方“Jammed weapon: cannot be used until timer”一致。
- **2) 关键属性（3）**：`Roll`（Map；10/10）；**`TimeOut`**（Float32；10/10；10–60 秒）；`Token`（LocalisationHash；10/10）。
- **3) 调用关系。** 仅入 CE 列表：前 7、侧 3，共 10。T-34：`#47347` 前 {10:10}/60s（Weapons jammed）。
- **4) 拼装提示。** 模板 `#47347`。克隆 CE + 效果，主要调 `TimeOut`；`Roll` 保持合法区间。坑：它只禁“开火”，不禁止移动/炮塔转动（与 `DisableShootInMotion` 区分）；开火禁令覆盖哪些武器（主炮/机枪）须实验。
- **5) 待验证 / 实验。** D16：复制 T-34，克隆 CE `#34437` 与 `#47347`，`Roll {10:10}→{1:10}`、`TimeOut 60→15`（并清掉同向前向其他效果防重叠），从正面打出暴击后看 15 秒内主炮/机枪是否全都不能开火、移动是否正常。

## TCriticalEffect_DisableShootInMotion

- **1) 作用与置信度：推测。** 类名意为“禁行进间射击”，`Token` 恒 `Stabilization malfunctioning`（稳定器故障）；官方 Damage 页对 Stabilizer hit 的表述是“firing accuracy reduced in movement”，两者不完全一致，必须实验区分“不能开火”还是“移动命中大降”。
- **2) 关键属性（3）**：`Roll`（Map；3/3）；**`TimeOut`**（Float32；3/3 恒 120.0 秒）；`Token`（LocalisationHash；3/3 恒 `Stabilization malfunctioning`）。
- **3) 调用关系。** 仅入 CE 列表：前 3（`EffectsOnFront`），3 个对象各 1 次。T-34：`#47345` 前 {6:7}/120s。
- **4) 拼装提示。** 模板 `#47345`（只有这一种形状）；克隆 CE + 效果，通常改 `TimeOut`。坑：若把它误当普通禁火，会把“仅移动中”测成“原地也不能打”；需同时在原地与移动中试射；只出现在 `EffectsOnFront`。
- **5) 待验证 / 实验。** D17：复制 T-34，克隆 CE `#34437` 与 `#47345`，`Roll {6:7}→{1:10}`、`TimeOut 120→20`；正面暴击后分别停车开火、移动开火，记录是“完全不能射”还是“仅命中率下降”，20 秒后是否恢复。

## TCriticalEffect_AddDamages

- **1) 作用与置信度：确定。** 临界命中时**立即**追加固定伤害（无 `TimeOut` 属性），可把载具直接打爆；Token 如 `Explosion in ammo room`、`Fuel tank fire`、`Ammo box explosion`、`Engine fire`、`Critical incendiary`。
- **2) 关键属性（3）**：`Roll`（Map；18/18）；**`Damages`**（Float32；18/18；1.0×3、2.0×6、5.0×3、25.0×2、50.0×4，范围 1–50）；`Token`（LocalisationHash；11/18，7 个缺省）。
- **3) 调用关系。** 仅入 CE 列表：侧 8、后 7、前 3，共 18。T-34：`#47353` 侧 {10:10}/2.0；`#47358` 后 {10:10}/1.0。
- **4) 拼装提示。** 模板 `#47353`（2.0）或 `#47358`（1.0）；克隆 CE + 效果，只调 `Damages`/`Roll`/`Token`。坑：值直接扣 `MaxDamages`（T-34 10 点），`Damages≥MaxDamages` 会即时击毁；没有 `TimeOut` 就不能写它（该类未声明）；追加伤害也会再触发一次掉血档/士气？未验证，用 D18 观察。
- **5) 待验证 / 实验。** D18：复制 T-34，克隆 CE `#34437` 与 `#47353`，`Damages 2→10`、`Roll {10:10}→{1:10}`，侧甲暴击后看是否一枪自毁；降到 5.0 看是否掉半血并立刻触发掉血档减速。

## TCriticalEffect_ReduceRotation

- **1) 作用与置信度：推测。** 把某类转速乘以 `Multiplier`：3 个实例全在 `Chenilles` 表的 `EffectsOnSides`，`Multiplier` 全 0.5、`TimeOut` 全 60、无 `Token`。与 `ReduceSpeed` 同区间并列，更像车体转向而非炮塔转速，但无直接证据。
- **2) 关键属性（3；该类无 Token）**：**`Multiplier`**（Float32；3/3 恒 0.5）；`Roll`（Map；3/3）；`TimeOut`（Float32；3/3 恒 60.0）。
- **3) 调用关系。** 仅入 `TCriticalEffectModuleDescriptor.EffectsOnSides`：3 条（3 个不同履带 CE 各 1 条），无其他入边。T-34：`#47349` 侧 {4:6}/60s/0.5。
- **4) 拼装提示。** 模板 `#47349`。克隆 CE + 效果；调 `Multiplier`/`TimeOut`。坑：该类不声明 `Token`（不能照抄别的效果强加，除非改用有 Token 的类）；`Multiplier` 是乘数不是减量；只有履带表有，轮式/船/航空没有。
- **5) 待验证 / 实验。** D19：复制 T-34，克隆 CE `#34437` 与 `#47349`，`Multiplier 0.5→0.05`，侧面暴击后分别测“炮塔水平转速”和“车体转向速度”哪个变慢；若两者都变则记录比例，60 秒后恢复。

## TCriticalEffect_RemoveAmmo

- **1) 作用与置信度：确定。** 立即按 `LossRatio` 清空备弹；官方 Damage 页“Ammunition compartment hit: all remaining rounds are lost”。10 个实例全部无 `TimeOut`。
- **2) 关键属性（3）**：`Roll`（Map；10/10）；**`LossRatio`**（Float32；10/10；0.25×6、0.5×1、1.0×3）；`Token`（LocalisationHash；4/10，`Ammo box hit`、`Ammo internal explosion`；6 个缺省）。
- **3) 调用关系。** 仅入 CE 列表：侧 6、前 4，共 10。T-34：`#47352` 侧 {10:10}/1.0（Ammo internal explosion）。
- **4) 拼装提示。** 模板 `#47352`（1.0，清空）；克隆 CE + 效果，调 `LossRatio`。坑：无超时、立即生效；1.0=全清空，0.25 等是剩余弹药保留还是损失比例需 D20 确认（字段名叫 LossRatio，本文按“损失比例”解）；`Token` 可省。
- **5) 待验证 / 实验。** D20：复制 T-34，克隆 CE `#34437` 与 `#47352`，`LossRatio 1.0→0.25`，侧甲暴击后看备弹是剩 75% 还是 25%：以此锁定“损失” vs “保留”的语义，并看没有 TimeOut 是否立即生效。

## TCriticalEffect_LimitVision

- **1) 作用与置信度：确定。** 把视野压到 `MaxRange` 上限（10 个实例恒 6000.0；按 NDF 距离换算 ×7/520≈80.8 m，若同一口径，则 T-34 的 260000≈3500 m 视野会被压到约 81 m）。
- **2) 关键属性（4）**：**`MaxRange`**（Float32；10/10 恒 6000.0）；`Roll`（Map；10/10）；**`TimeOut`**（Float32；10/10，10–120 秒）；`Token`（LocalisationHash；6/10：`Radar operator killed`、`Radar antenna crippled`、`Smoke on bridge`、`Spotter crew stunned`，4 个缺省）。
- **3) 调用关系。** 仅入 CE 列表：前 7、侧 3，共 10。T-34：`#47344` 前 {5:5}/120s/6000.0（无 Token）。
- **4) 拼装提示。** 模板 `#47344`。克隆 CE + 效果，调 `MaxRange`/`TimeOut`。坑：`MaxRange` 很小（6000）不代表“6 m”，是 NDF 距离 raw；如果要完全致盲可设到极小（如 520≈10 m）；缺少 `Token` 不影响效果（6/10 有）。
- **5) 待验证 / 实验。** D21：复制 T-34，克隆 CE `#34437` 与 `#47344`，`Roll {5:5}→{1:10}`、`MaxRange 6000→520`（约 10 m），正面暴击后看视野是否几乎归零、120 秒后恢复；再把 6000 改为 260000（≈T-34 原视距）作“无感”对照。

## TCriticalEffect_LimitPrecision

- **1) 作用与置信度：确定。** 限时限制精度：`Limitation` 为 0.05（9 个）或 0.15（3 个）；是否绝对命中上限、扣减量还是乘数未从英文文档核实。`LimitOnMG` 仅 1 个实例写 True，疑为“同时限制机枪”。
- **2) 关键属性（5）**：**`Limitation`**（Float32；12/12；0.05×9、0.15×3）；`Roll`（Map；12/12）；**`TimeOut`**（Float32；12/12，20–60 秒）；`Token`（LocalisationHash；11/12：`Firing computer reset`、`HUD failure`、`Targeting system hit`、`Turret crew injured`、`Weapon officer down`、`Weapon operator injured`）；`LimitOnMG`（Bool；1/12=True，其余缺省）。
- **3) 调用关系。** 仅入 CE 列表：前 9、侧 3，共 12。T-34：`#47346` 前 {8:9}/60s/0.05（Firing computer reset）。
- **4) 拼装提示。** 模板 `#47346`。克隆 CE + 效果，调 `Limitation`/`TimeOut`，是否把 `LimitOnMG=True` 补上由你想要的行为决定；`Token` 可省。坑：`Limitation` 单位未定（0.05 是上限还是减幅，别按百分数想当然）；把 0.05 改成 0 可能等于无惩罚或必定命中，必须做 D22 的对照；只有 1 个对象写了 `LimitOnMG`，它很可能是隐藏开关。
- **5) 待验证 / 实验。** D22：复制 T-34，克隆 CE `#34437` 与 `#47346`，`Limitation 0.05→0.95`（再试 0），`Roll {8:9}→{1:10}`；正面暴击后看该车命中率是几乎归零还是照旧；随后补 `LimitOnMG=True`，看机枪是否也一起受限。

## TCriticalEffect_ReduceIdentification

- **1) 作用与置信度：确定。** 限时削弱识别/辨认可信度；`Token` 为 `Optical failure`、`Radar malfunctioning`，5 个实例均填。
- **2) 关键属性（3）**：`Roll`（Map；5/5）；**`TimeOut`**（Float32；5/5，10–120 秒）；`Token`（LocalisationHash；5/5）。
- **3) 调用关系。** 仅入 CE 列表：前 4、后 1，共 5。T-34：`#47343` 前 {5:5}/120s（Optical failure）。
- **4) 拼装提示。** 模板 `#47343`。克隆 CE + 效果，只调 `TimeOut`/`Roll`/`Token`。坑：是“识别”不是“视野”；与 `LimitVision` 同区间出现（T-34 前 {5:5} 两者并列），可同时生效；无独立强度字段，只能用时长调。
- **5) 待验证 / 实验。** D23：复制 T-34，克隆 CE `#34437` 与 `#47343`，`TimeOut 120→5`、`Roll {5:5}→{1:10}`，正面暴击后看敌军对该车的识别/图标是否快速恢复（对比 120s 的默认）；若识别机制难以观察，改为测其与 `LimitVision` 同时命中的联动。

## TCriticalEffect_IncreaseFuelConsumption

- **1) 作用与置信度：确定。** 地形型致命效果：油耗 ×`Multiplier`（3 个全为 2.0），`Token` 恒 `Rough ground`；只出现在 `EffectsFromTerrain`。
- **2) 关键属性（4）**：**`Multiplier`**（Float32；3/3 恒 2.0）；`Roll`（Map；3/3）；**`TimeOut`**（Float32；3/3，30 或 60 秒）；`Token`（LocalisationHash；3/3 恒 `Rough ground`）。
- **3) 调用关系。** 仅入 CE 的 `EffectsFromTerrain`：3 条，分别属 ToutTerrain `#34411`、Chenilles `#34437`、Roues `#35338`（三份 CE 各 1）。T-34：`#47359` 地形 {1:5}/30s/2.0。
- **4) 拼装提示。** 模板 `#47359`。克隆 CE + 效果，调 `Multiplier`/`TimeOut`；必须挂在 `EffectsFromTerrain` 里才由地形触发（航空/船/步兵 CE 的该列表为空）。坑：`Multiplier` 是“消耗倍数”不是里程倍率；气/海 CE 无地形列表，装上去也不会按地形路径生效（推测）。
- **5) 待验证 / 实验。** D24：复制 T-34，克隆 CE `#34437` 与 `#47359`，`Multiplier 2→20`（`Roll {1:5}→{1:10}`），在森林/泥地行驶触发 `Rough ground` 后看 30 秒油耗是否肉眼可见地暴增；`Multiplier 1.0` 作对照。

## TCriticalEffect_Disrupt

- **1) 作用与置信度：不确定。** 只有 1 个实例：`EffectsOnRear` of `#43694 CriticalEffectModule_Helico`，`Token`=`Tail rotor damage`，Roll {7:9}、`TimeOut`=10s，无任何数值字段。位于“操控下降(3–6)”与“直接击毁 DieDieDie(10)”之间；可能短时失控/失去行动能力，但无文档，不能确定。
- **2) 关键属性（3）**：`Roll`（Map；1/1，{7:9}）；`TimeOut`（Float32；1/1=10.0）；`Token`（LocalisationHash；1/1=`Tail rotor damage`）。
- **3) 调用关系。** 仅入 `#43694.EffectsOnRear`；不进 T-34 链。无其他引用。同表 Helico：`#43694` 被 262 个直升机单位用。
- **4) 拼装提示。** 用 `#55614` 唯一模板；克隆 CE `#43694` 与效果后再改 `Roll`/`TimeOut`；没有“强度”属性可调，只能调触发的骰区与持续。坑：语义未明，不要在没有观察前把它复制给别的 CE 当“通用控制”效果；`TimeOut` 10 秒是唯一时长采样。
- **5) 待验证 / 实验。** D25：复制任一使用 CE `#43694` 的直升机（如 `Unit_AH1_Cobra`），克隆 CE 与 `#55614`，`Roll {7:9}→{1:10}`，从后方用机炮打到暴击，记录 10 秒内该机是否失去控制/无法开火/螺旋下坠或只是减速；这是定性实验，预期先记录现象不改数值。

## TCriticalEffect_ReduceHelicoManiability

- **1) 作用与置信度：确定。** 直升机专属的操控倍率：`Multiplier` 0.25（+75% 操控损失）、60 秒、`Token`=`Collective malfunctioning`（总距故障）；只出现在 `#43694` 的 `EffectsOnRear`。
- **2) 关键属性（4）**：**`Multiplier`**（Float32；1/1=0.25）；`Roll`（Map；1/1，{3:6}）；**`TimeOut`**（Float32；1/1=60.0）；`Token`（LocalisationHash；1/1=`Collective malfunctioning`）。
- **3) 调用关系。** 仅入 `#43694.EffectsOnRear`；无其他入边。T-34 无（非直升机）。`#43694` 被 262 个直升机单位使用。
- **4) 拼装提示。** 克隆 CE `#43694` 与该效果再改；模板 `#55613`。`Multiplier` 是乘数（0.25 = 只剩 25% 操控）；没有“上升/下降”之分。坑：只在直升机 CE 有意义；该类无 `Limit*` 等字段；`Roll {3:6}` 与同表 `Disrupt {7:9}`、`DieDieDie {10:10}` 不重叠，改时保持。
- **5) 待验证 / 实验。** D26：复制 `Unit_AH1_Cobra`，克隆 CE `#43694` 与 `#55613`，`Multiplier 0.25→0.05`、`Roll {3:6}→{1:10}`，从后方打出暴击后看直升机的盘旋/转向/加速是否几乎停滞 60 秒；再改回 1.0 作无感对照。

## TInflammableModuleDescriptor

- **1) 作用与置信度：推测。** 唯一属性只是 `ControllerName`=`InflammableController`，无任何数值；1 个对象被 1 个共享 selector `#20863` 指向，2,204/2,204 个单位都挂了这个模块（`Modules["Inflammable"]`）。看起来是“可着火”的开关挂点，而不是燃烧参数表；引燃概率字段在弹药 `TAmmunition.FireTriggeringProbability` 上（568/2,092 个弹药有，0.1–0.2）。
- **2) 关键属性（类仅声明 1 个）**：**`ControllerName`**（TableString；1/1=`InflammableController`；须与 selector 同名）。
- **3) 调用关系。** 入：`TModuleSelector.Default` 1 条（selector `#20863`，被全部 2,204 单位共用）；出：无。T-34：`#19914` 的 `Modules["Inflammable"]` → `#20863` → `#34415`；与 `Damage` 模块平级，不在其链上。
- **4) 拼装提示。** 不需要克隆：全库只此 1 个对象。若要新单位可沿用 `link 单位 InflammableController #34415` 或直接引用 `#20863` 的 selector（若项目模型支持复用）。**不要删/改共享 selector `#20863`**（会波及 2,204 单位）；要试“没有该模块”就在**复制品**上 `unlink 单位 InflammableController`。坑：无参数可调，不能用它调“起火概率/燃烧伤害”。
- **5) 待验证 / 实验。** D27：复制 `Unit_T34_85M`，`unlink` 其 `InflammableController`（保留原版仅作对照），用燃烧弹/火焰武器打两台车，比较是否仍起火、掉血与残骸表现；若两者相同，说明该模块只是占位或与 `FireTriggeringProbability` 另有联动。

## TModernWarfareTestMoralRollRule

- **1) 作用与置信度：确定。** 士气测试规则：`ChanceReussite_Min` 为最低成功概率，`MalusPhysicalDamage`/`MalusTestsSuccessifs`/`MalusArmeVide` 是伤害、连续失败/尝试、未就绪武器的惩罚，`BonusUniteCommandement` 是附近合格友军的加成，`FrequenceTestMoral` 是测试间隔。英文教程 `units.md` 给出：`score = ChanceReussite_TestMoral − floor(damageTaken)×MalusPhysicalDamage − previousAttempts×MalusTestsSuccessifs − unreadyWeapons×MalusArmeVide + nearbyQualifyingUnits×BonusUniteCommandement`，`chance=max(ChanceReussite_Min, score)`，无上限。
- **2) 关键属性（6）**：**`ChanceReussite_Min`**（Float32；8/8；0.10×5、1.0×3（3 个舰船规则））；`FrequenceTestMoral`（Float32；5/8=15.0；缺省的 3 个即 1.0 舰船规则）；`MalusPhysicalDamage`（Float32；5/8=0.10）；`MalusTestsSuccessifs`（Float32；5/8=−0.20，负值代表越试越容易）；`MalusArmeVide`（Float32；5/8=0.10）；`BonusUniteCommandement`（Float32；8/8=1.0）。
- **3) 调用关系。** 入：仅 `TModernWarfareCommonDamageDescriptor.TestMoralRollRule` 150 条 → 7 个在用对象（8 个实例中 `#115168` 未用）；`#59024` 被 138 个 Common 共用。出：无。T-34：`#59024`。
- **4) 拼装提示。** 模板：T-34 的 `#59024`（默认档）；要“永不难”用 3 个舰船档之一（`#73883/#73905/#73974`：`ChanceReussite_Min=1.0`，只写 `BonusUniteCommandement` 和 `ChanceReussite_Min`）；要改先克隆 `#47511` 与目标规则。坑：`ChanceReussite_Min` 是**下限**不是初始概率；`MalusTestsSuccessifs` 是负值——照公式是“越试越容易”；`FrequenceTestMoral` 缺省的 3 个规则不测（或频率=0），不要给非舰船单位抄；`#115168` 未用。
- **5) 待验证 / 实验。** D28：复制 T-34，克隆 `#47511` 与 `#59024`，`ChanceReussite_Min 0.10→1.0`，用持续炮击把士气打到最低，看是否永不溃散；D29：同法把 `MalusPhysicalDamage 0.10→1.0`，看少量伤害是否就让士气迅速崩。

## 实验候选清单

> 全部在**复制品**上做；`clone-module` 后按父→子回去重接（`Damage`/`Common`/`Blindage`/CE…）。结论里“预期”不等于已实测。

| 优先级 | 类 / 字段 | 改法（复制 T-34 或指定单位后） | 预期观察 |
|---|---|---|---|
| **P0 · D1** | `TModernWarfareDamageModuleDescriptor.MaxDamages` | 复制 `Unit_T34_85M`，克隆 `#34656`，`MaxDamages 10→20`（`MaxHPForHUD` 同步 20） | 卡面耐久 20，需约两倍伤害才毁；确认 `MaxDamages` 直接驱动耐久 |
| **P0 · D3** | `TModernWarfareCommonDamageDescriptor.MaxSuppressionDamages` | 克隆 `#47511` 与下游，`800→100` | 压制条更快顶满；减速/散布/命中惩罚提前出现 |
| **P0 · D5** | `TBlindageProperties.ArmorDescriptorFront` | 克隆 `#59365`，前甲 `#81262`(7)→`#82300`(17) | 卡面正甲 3→13；AP 弹正面更难穿透，侧甲不变 |
| **P0 · D6** | `TArmorDescriptor.BaseBlindage` | 克隆 `#81262`，`7→34`；重接 `#59365`→`#47511`→`#34656` | 卡面正甲 3→30（验证 −4 偏移）；正面 AP 实际减伤增加 |
| **P0 · D7** | `TPhysicalDamagesEffects.VehiculeSpeedModifier` | 克隆 `#47511` 与 `#59023`，`0.8→0.2` | 掉血≥75% 后车速只剩 20%；掉血档按 `PaliersPhysicalDamages` 下标取用 |
| **P0 · D13** | `TCriticalEffect_ReduceSpeed.Multiplier` / `TimeOut` | 克隆 CE `#34437` 与 `#47348`，`0.5→0.05`、`60→30` | 侧甲暴击后 30 秒车速近乎为 0；暴击效果按方向表生效 |
| **P0 · D14** | `TCriticalEffect_ReduceSpeed.Roll` | 清空 `EffectsOnSides` 其余项，`#47348.Roll {4:6}→{1:10}` | 若每次侧暴击都出 `Track / transaxial hit`，则 Roll 是 1–10 掷骰区间 |
| **P0 · D15** | `TCriticalEffect_LoseFuel.LossRatio` / `TimeOut` | 克隆 `#47355`，`0.5→1.0`、`TimeOut 60→0` | 侧/后暴击后油量瞬清；锁定 LossRatio 是“损失比例”还是“保留比例” |
| **P0 · D28** | `TModernWarfareTestMoralRollRule.ChanceReussite_Min` | 克隆 `#47511` 与 `#59024`，`0.10→1.0` | 持续挨打也永不溃散；确认下限确实钳住成功概率 |
| **P1 · D2** | `TModernWarfareDamageModuleDescriptor.MaxHPForHUD` | 只把克隆的 `MaxHPForHUD 10→4` | 看军械库耐久/血条哪个变化，区分 UI 与本体 |
| **P1 · D8** | `TPhysicalDamagesEffects.VehiculeFiringRateMultiplier` | 克隆 `#59023`，`1.0→0.2`（再试 `CanonFiringRateMultiplier`） | 坦克炮射速是否变慢，判定坦克主炮归哪一列 |
| **P1 · D9** | `TSuppressDamagesEffects.HitModifier` | 克隆 `#47511` 与 `#59019`，`−0.3→−0.9` | 被压到最高档后反击命中率骤降；解压后恢复 |
| **P1 · D11** | `TCriticalEffectModuleDescriptor.EffectsFromTerrain` | 克隆 `#34437`，清空地形列表 | 林/泥地行驶不再出现 `Rough ground`/`Track in the mud` 等地形暴击 |
| **P1 · D12** | `TCriticalEffectModuleDescriptor.TerrainCriticalEffectTimer` | `5.0→0.1` | 同路线地形暴击明显更频繁，确认它是间隔/冷却 |
| **P1 · D16** | `TCriticalEffect_DisableShoot.Roll` / `TimeOut` | 克隆 CE+`#47347`，`Roll {10:10}→{1:10}`、`60→15` | 正面暴击后 15 秒不能开火，移动正常；看是否同时禁机枪 |
| **P1 · D18** | `TCriticalEffect_AddDamages.Damages` | 克隆 CE+`#47353`，`2→10`，`Roll→{1:10}` | 侧甲暴击直接击毁（MaxDamages=10）；无倒计时（即时） |
| **P1 · D19** | `TCriticalEffect_ReduceRotation.Multiplier` | 克隆 CE+`#47349`，`0.5→0.05` | 侧暴击后炮塔水平转速/车体转向哪个变慢，确定“Rotation”对象 |
| **P1 · D20** | `TCriticalEffect_RemoveAmmo.LossRatio` | 克隆 CE+`#47352`，`1.0→0.25` | 侧暴击后备弹是剩 25% 还是 75%：确认 LossRatio 方向 |
| **P1 · D21** | `TCriticalEffect_LimitVision.MaxRange` | 克隆 CE+`#47344`，`6000→520`（约 10 m） | 正面暴击后视距几乎归零，120 秒恢复；确认 6000 的距离换算 |
| **P1 · D22** | `TCriticalEffect_LimitPrecision.Limitation` / `LimitOnMG` | 克隆 CE+`#47346`，`0.05→0.95`，补 `LimitOnMG=True` | 正面暴击后主炮命中率变化；机枪是否也被限；确定 Limitation 语义 |
| **P1 · D25** | `TCriticalEffect_Disrupt`（直升机） | 复制 `Unit_AH1_Cobra`，克隆 `#43694`+`#55614`，`Roll {7:9}→{1:10}` | 后方暴击后 10 秒：失控/停火/下坠？先定性记录 Disrupt 的真实效果 |
| **P1 · D26** | `TCriticalEffect_ReduceHelicoManiability.Multiplier` | 复制 AH-1，克隆 `#43694`+`#55613`，`0.25→0.05` | 后方暴击后直升机机动近乎停滞 60 秒；确认是操控不是速度 |
| **P1 · D27** | `TInflammableModuleDescriptor`（挂点） | 复制 T-34，`unlink InflammableController`；原版做对照 | 两车都用燃烧弹打：无该模块的车是否不再起火/残骸不同 |
| **P2 · D4** | `TModernWarfareCommonDamageDescriptor.StunDamagesToGetStunned` | 克隆 `#47511`，`300→50` | 连续压制更易眩晕（若游戏内可观察）；确认致晕阈值 |
| **P2 · D10** | `TSuppressDamagesEffects.InfAndCanonSpeedModifier` | 复制 `Unit_CHI_85_Riflemen`，克隆 Common+`#59018`，`0.5→0.05` | 压制 50–75% 档时步兵几乎不走；确认 Inf 字段作用于步兵 |
| **P2 · D17** | `TCriticalEffect_DisableShootInMotion.Roll` / `TimeOut` | 克隆 CE+`#47345`，`Roll→{1:10}`、`120→20` | 正面暴击后停车能射、移动不能射（或移动命中骤降），20 秒恢复 |
| **P2 · D23** | `TCriticalEffect_ReduceIdentification.TimeOut` | 克隆 CE+`#47343`，`120→5` | 正面暴击后的识别异常/图标丢失状态只持续 5 秒 |
| **P2 · D24** | `TCriticalEffect_IncreaseFuelConsumption.Multiplier` | 克隆 CE+`#47359`，`2→20` | 森林/泥地触发 `Rough ground` 后 30 秒油耗暴增；`1.0` 作对照 |

## 口径与不确定项

- **`Roll` 是区间不是概率**：133 个 `TCriticalEffect_*` 的 Roll 全为 1–10 内的 `{lo:hi}`，同方向互不重叠（同区间可并列多个效果），9 份 CE 的 `Bounds` 全是 `{1:10}`；没有英文/源码说明，故标“强推测”。D14 可直接验证。
- **缺 `Multiplier` 的 ReduceSpeed 按 0 处理**：9 个缺省对象的 Token 全为 `Detracked`/`Engine stall`/`Stuck in the mud`/`Lost track / transaxial broke`，官方 Damage 页称这些会 immobilised；但也可能引擎另有缺省（如 1.0），用 `#47351` 缺省对象做 D13 组对照。
- **LoseFuel 零超时的英文原文有歧义**：Toolkit `movement-sensors.md` 写 “Zero timeout sets remaining fuel to `capacity * LossRatio`”，但全库无 `TimeOut` 的 7 个对象 LossRatio 全是 1.0（含 `Fuel tank explosion`）——按字面会满油，矛盾。本文按“LossRatio=损失比例；无超时=瞬间损失该比例”记，D15 分辨。
- **`Limitation`/`MaxRange` 的公式未定**：`Limitation` 0.05/0.15 是命中率上限、减量还是乘数没有文档；`MaxRange` 6000 按 ×7/520≈80.8 m 的距离读法未实测（原文只见于 4–5 个词的 Auto 含义）；`DisableShootInMotion` 与官方页 “Stabilizer hit: firing accuracy reduced in movement” 的措辞也不完全一致。
- **`ReduceRotation` 作用对象**：3 个对象只在 Chenilles 的 `EffectsOnSides`、无 Token，与 `ReduceSpeed` 同一 Roll 区间；更像车体转向而非炮塔转速。D19 分辨。
- **`Disrupt`、`TInflammableModuleDescriptor` 未定**：Disrupt 仅 1 例（直升机 Rear 7–9，`Tail rotor damage`，10s），行为无任何教程依据；Inflammable 只有 `ControllerName`，是否“移除/不引用即不燃”未知。两者都只能实验。
- **`AutoOrientation` 与 `Experience`**：`AutoOrientation` 185/209=True，24 个缺省 = 4 个未用模块 + 20 个在用模块（32 艘船）；schema_reference 释为“自动朝向目标（正面装甲）”但无公式；`Experience` 209/209 恒 `"Experience"`，用途未解。另注意 `TUniteAuSolDescriptor.ManageUnitOrientation` 是单位级字段，别与 `AutoOrientation` 混淆。
