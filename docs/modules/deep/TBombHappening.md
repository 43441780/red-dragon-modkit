# TBombHappening — 炸弹动作事件（Happening 叶子）

> **状态**：`needs_test` · **置信度**：结构/计数 **确定**（全量复算）/ 运行期语义 **推测**（未实测）
> **档案**：[TBombHappening.json](../../../data/modules/deep/TBombHappening.json) · 2026-12-21 · `deep-bombhappening`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类）全库只读重算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。本轮未启动游戏，`tests` 全部 `not_run`。
> **先校正 schema**：本类**只声明 1 个属性** `ActionDescriptor`（ObjectReference → **TActionCall**，prop id 1249，34/34 填）。它自身**没有**“等待 / 爆炸次数 / 特效名 / 声音 / 延迟 / 概率 / 条件”字段——这些词分别落在 `TActionCall` 的 `NamedParams`/`LocalVariables`〔`parWaitBetweenShot`、`parPower`、`parShotCount`、`parInitialSpeed`、`parTirPhysic`、`parTirTendu`、`parFluidFriction`、`parDestination`、`parFlyDuration`、`parTerrain`…〕或兄弟 `TSoundHappening`。类名里的 “Bomb” 也**不是“仅炸弹 / 仅 Bombardier 炮塔”**。

## 0. 一句话

**TBombHappening 是 happening 家族里的“单发弹道 / 投掷视觉”叶子**：唯一字段 `ActionDescriptor` 直接指向一个 `TActionCall`（不存在 SousMobile / MaxDuration 层），由该 call 的 Action（23 种 GFX TRAN 之一）与 12 个 NamedParams 驱动一次带弹道参数的特效调用。34 个实例只出现在 `TCompositeHappening.SubHappenings[0]`；41 个父复合体全是 `[TBombHappening, TSoundHappening]`；上游 542 条 `TDepictionTemplate.Actions` 条目全是 3 段 `[weapon_effet_tagN,'tir',slot]`，落到 208 个模板 / 207 个单位（含 1 个死模板；10 个模板→2 个 bomb）。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **34**（34 个全非 top-level；ClassNameForDebug 0 个） |
| 声明属性 | **仅 1 个**：`ActionDescriptor`（pid 1249，34/34 填） |
| 直接入边 | **41 条**，全部 `TCompositeHappening.SubHappenings[0]`（41 个 composite）；34/34 被引用，0 孤儿 |
| 入度分布 | 1:29、2:3、3:2（多父 #81698/#90324；#89845/#90330/#91332） |
| TActionCall | **34 个不同**（1:1，不共享）；每个 `Action + LocalVariables(8) + NamedParams(12)`，无 MaxDuration |
| 12 参签名 | 全库 329 个 TActionCall 里**恰这 34 个**是 12 键；其他 13 参 call 多 `parInitialShotDelay` |
| Action | 23 种；FX_Tir_Rocket_* 13 个实例、SFX_Tir_CanonAP_*_LR 9、FX_Binder_* 6、MultiRenderTypeMaterialPack_Damage 4、FX_Tir_Bullet_SFX 1、Fx_Flare 1 |
| 前向闭包 | **100 对象**：34 TBombHappening + 34 TActionCall + 14 TPinnableValue + 15 TConstantFloat + 2 TConstantBool + 1 TConstantInteger |
| 间接入口 | **542 条** Actions 条目 → 41 个 composite / **208 模板** → **207 个单位**（1 个死模板 #114918；10 个模板/单位有 2 个 bomb） |
| 键 | 全 3 段 `[weapon_effet_tag1..4,'tir',1..10]`；**26 种，只有 tir**（0 条 tir_c / 2 段 / 1 段） |
| 炮塔类别（538 条 live 条目） | **TTurretBombardierDescriptor 187 条/92 单位**；TTurretUnitDescriptor 349 条/113 单位；TTurretTwoAxisDescriptor 2 条/2 单位 |
| T-34 | **0 个**（T-34 的 295 对象闭包没有本类） |

## 1. 它在 happening 系统里做什么

```text
Unit (TUniteAuSolDescriptor) → Modules[..]{ApparenceModel} → Depiction (TTimelyReceiverFactoryCarrier)
  → TDepictionTemplate #58548 .Actions[ ['weapon_effet_tag3','tir','1' ] ]
  → TCompositeHappening #80414                 ← 只能经这一层；长度恒 2
      [0] TBombHappening #93580                ← 本类
            ActionDescriptor → TActionCall #102434
                 Action = FX_Tir_Rocket_Mk83         (TRAN[145])
                 LocalVariables(8): parShotOnGround / parDestination / parTravelDuration /
                     parShotCount / parWaitBetweenShot / parImpactOnGround /
                     parInitialSpeed / parTerrain
                 NamedParams(12): parPower→5.0, parShotOnGround→pin, parDestination→pin,
                     parTirPhysic→True, parTirTendu→空 bool, parFluidFriction→0.15,
                     parInitialSpeed→pin(30000), parFlyDuration→pin(无初值),
                     parShotCount→pin(1), parWaitBetweenShot→pin(0.2),
                     parImpactOnGround→pin(True), parTerrain→pin(1)
      [1] TSoundHappening #77638               ← 四声道全空的“静音占位”
```

* **只在 `[TBombHappening, TSoundHappening]` 复合体里**：34 个 bomb 只有 41 条入边，全部来自 `TCompositeHappening.SubHappenings[0]`；41 个复合体长度都是 2、bomb 都在 `[0]`，声音在 `[1]`。全库 ObjectReference 扫描没有第二个 owner 类/属性；`TDepictionTemplate.Actions` **不直接**指向本类（0 条）。
* **它不是计时器/伤害/爆炸逻辑**：没有 delay/duration/probability/condition/weight；所有“弹道感”来自 `TActionCall.NamedParams`。`parShotCount` 原版恒 1、`parWaitBetweenShot` 大部分 0.2，看起来像“一次调用 = 一个抛射体”，但调用粒度未实测。
* **上游只有 `tir` 键**：26 种键全部 3 段（tag1–4、slot 1–10）；**没有 tir_c、没有 2 段 `[weapon,N]`、没有 1 段键**。这把它和 `TFiringHappening`（全部 `tir_c`、5 个自身字段、13 参/9 变量）严格区分开。
* **Action 只是 TRAN 库名，不保证字面意思**：`FX_Tir_Rocket_*` 13 个；`SFX_Tir_CanonAP_*_LR` 9 个；`MultiRenderTypeMaterialPack_Damage` 4 个；`FX_Binder_*` 6 个；`FX_Tir_Bullet_SFX` 1；`Fx_Flare` 1。名字里带 Rocket 的动作也可能不是火箭、带 SFX/Bullet 的也可能落在 Bombardier 炸弹组上（见 §5 样本）。
* **引擎侧**：RTTI 只有 `.?AVTBombHappening@Eugen@@`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6147）；**找不到 `TBombHappeningInstance` / `TPoolAllocation<TBombHappening…>`**。同段有 `TFiringHappeningInstance`（L6175）、`TSequencingActionHappeningInstance`（L6174）、`THappeningInstance` 等 → 推测本类是无状态/一次性调用，但 RTTI 不能证明全部运行期行为。
* **没有公开社区实现**：见 §12“查过什么”。

## 2. 声明属性（1 个）与下游 ActionCall

### 2.1 `ActionDescriptor`（pid 1249，唯一属性）

* 34/34 填；34 个不同 `TActionCall`；每个 TActionCall 入边只有 1 条（来自本 bomb），**无共享**。
* 目标类固定 `TActionCall`（不是 `TActionDescriptorLaunchEffetOnSousMobile`，不是 `TSimultaneousAction`）。每个 call 恰 3 个属性：`Action`、`LocalVariables`（恒 8）、`NamedParams`（恒 12）；无 `MaxDuration`、无 `_ShortDatabaseName`。
* `TDepictionTemplate.Actions` 键 `[EffectTag,'tir',slot]` 的首段必须等于对应挂载 `TMountedWeaponDescriptor.EffectTag`，slot ∈ 1..炮塔 `NbFX`（538/538 通过，见 §6.4）。
* 改法：逐层克隆 TDepictionTemplate → TCompositeHappening → TBombHappening → TActionCall；再改 Action/NamedParams。**任何一层共享都不能原地改**。

### 2.2 TActionCall 的 12 个 NamedParams（34/34 键集相同）

| 键 | 绑定/类型 | 值来源 | 34 实例分布 | 说明 |
|---|---|---|---|---:|
| `parPower` | float | 直引 TConstantFloat | 2.0×3、3.0×15、4.0×5、5.0×11 | Toolkit：effect-specific visual power；原版 2–5 |
| `parShotOnGround` | bool | pin #102817（True） | 34 | 恒 True，无变化 |
| `parDestination` | float3 | pin #102818（**无初值**） | 34 无初值 | 运行时填（推测）；不是常量 |
| `parTirPhysic` | bool | 直引 #103335（True） | 34/34 True | Toolkit：physical trajectory choice |
| `parTirTendu` | bool | #103335 True 或空 #106674 | True×13 / 空×21 | Toolkit：flat trajectory choice；空 bool 惯例=False，无显式 False 对象 |
| `parFluidFriction` | float | 直引 TConstantFloat | 0.01×13、0.15×1、0.2×15、0.3×4、0.45×1 | Toolkit：effect-motion friction |
| `parInitialSpeed` | float | pin #106673/#103333/#102834 | 30000×21、120000×12、180000×1 | 单位未知（推测视觉初速） |
| `parFlyDuration` | float | pin #102819（变量名 `parTravelDuration`，**无初值**） | 34 无初值 | **键≠变量名**；运行时填（推测） |
| `parShotCount` | float | pin #103332（InitialValue=TConstantInteger #102=1） | **1×34** | 不是 gameplay 弹数 |
| `parWaitBetweenShot` | float | pin 5 种（#102841/#102833/#103422/#103179/#103434） | 0.2×29、0.4×1、0.6×1、1.0×2、2.0×1 | 与匹配弹药 `TempsEntreDeuxFx` 538/538 相等 |
| `parImpactOnGround` | bool | pin #102823（True） | 34 | 恒 True |
| `parTerrain` | int | pin #102825（#102=1） | 34 恒 1 | 含义未知 |

> 无 `parInitialShotDelay`：全库 34 个 12 键 call 就是本类全部；其余 13 键 call 带 `parInitialShotDelay`。8 个 `LocalVariables` 与 NamedParams 中 8 个 TPinnableValue 引用**逐一相等**（34/34）——没有“声明了没用”的变量。

### 2.3 14 个 TPinnableValue（8 个 LocalVariables 槽；全部共享）

| 变量 `_ShortDatabaseName` | pin | 初值（对象 → 值） | 34 中用 | 全库入边 |
|---|---:|---|---:|---:|
| `parShotOnGround` | 102817 | True（#103335） | 34 | 580 |
| `parDestination` | 102818 | **无** | 34 | 580 |
| `parTravelDuration` | 102819 | **无** | 34 | 580 |
| `parShotCount` | 103332 | TConstantInteger #102 = **1** | 34 | 74 |
| `parImpactOnGround` | 102823 | True（#103335） | 34 | 580 |
| `parTerrain` | 102825 | TConstantInteger #102 = **1** | 34 | 580 |
| `parWaitBetweenShot` | 102841 | 0.2（#106698） | 29 | 116 |
| `parInitialSpeed` | 106673 | 30000（#109755） | 21 | 42 |
| `parInitialSpeed` | 103333 | 120000（#108769） | 12 | 24 |
| `parWaitBetweenShot` | 102833 | 1.0（#180） | 2 | 45 |
| `parInitialSpeed` | 102834 | 180000（#108466） | 1 | 223 |
| `parWaitBetweenShot` | 103422 | 0.6（#108790） | 1 | 59 |
| `parWaitBetweenShot` | 103179 | 2.0（#103460） | 1 | 26 |
| `parWaitBetweenShot` | 103434 | 0.4（#108795） | 1 | 33 |

* 引用量：LocalVariables 272 条 + NamedParams 272 条 = 544 条 → 14 个 pin。
* `#102834`（180000，T-34 主炮也用的那个）只被 **#90173** 一个 bomb 用；其全库入边 223。**改 pin 必须克隆**（同名多对象：`parInitialSpeed` 3 个、`parWaitBetweenShot` 5 个）。
* `parDestination`、`parTravelDuration` 在 34/34 个 call 里都没有 InitialValue；`parFlyDuration` 键绑 `parTravelDuration`。这与 `TFiringHappening` 的 9 变量表相同，但 TFiring 有一对物理属性名字段（`TargetPositionPhysicalPropertyName` / `FlyingTimeAndHitPhysicalPropertyName`）来指定运行时来源；**本类没有**——注入路径未知。

### 2.4 11 个直接常量（NamedParams 直引 136 条）

| 对象 | 类 | 值 | 用于 | 34 中用 | 全库入边 |
|---:|---|---|---|---:|---:|
| 103334 | TConstantFloat | 3.0 | parPower | 15 | 62 |
| 106709 | TConstantFloat | 5.0 | parPower | 11 | 31 |
| 106372 | TConstantFloat | 4.0 | parPower | 5 | 31 |
| 103460 | TConstantFloat | 2.0 | parPower | 3 | 74 |
| 106698 | TConstantFloat | 0.2 | parFluidFriction | 15 | 16 |
| 103336 | TConstantFloat | 0.01 | parFluidFriction | 13 | 155 |
| 106675 | TConstantFloat | 0.3 | parFluidFriction | 4 | 5 |
| 106676 | TConstantFloat | 0.45 | parFluidFriction | 1 | 1 |
| 108107 | TConstantFloat | 0.15 | parFluidFriction | 1 | 2 |
| 103335 | TConstantBool | True | parTirPhysic 34 + parTirTendu 13 | 47 | 297 |
| 106674 | TConstantBool | **空**（无 Value） | parTirTendu | 21 | 82 |

* 136 = parPower×34 + parFluidFriction×34 + parTirPhysic×34 + parTirTendu×34。
* 另有 6 个 TConstantFloat 只经 pin.InitialValue 引入（1.0 #180、0.6 #108790、0.4 #108795、30000 #109755、120000 #108769、180000 #108466），以及 TConstantInteger #102=1 → 完整闭包 15 个 TConstantFloat + 2 个 TConstantBool + 1 个 TConstantInteger。
* TConstantBool 全库只有 2 个：`#103335`（True，297 入边）与 `#106674`（0 属性，82 入边；按惯例当 False；没有显式 False）。**不要为了“显式 False”去找/造对象**。

## 3. 34 个实例全表

`入度` = 引用它的 TCompositeHappening 数；`模板(活)` 不含死模板 #114918（#90324 另有 1 个死模板的 4 条 key）；`单位` = 可达的 TUniteAuSolDescriptor 数。

| #bomb | #TActionCall | Action | 入度 | 模板(活) | 单位 | 键（去重，slot 合并写法） | 单位示例（前 3） |
|---:|---:|---|---:|---:|---:|---|---|
| #81698 | #94641 | `MultiRenderTypeMaterialPack_Damage` | 3 | 9 | 9 | tag1[1,2]; tag3[1,2] | Unit_AR76_FIROS_ITA, Unit_FIAT_6614_FIROS_ITA, Unit_AS565_Panther_FR … |
| #82124 | #94888 | `MultiRenderTypeMaterialPack_Damage` | 1 | 1 | 1 | tag1[1] | Unit_BOV_Raketas |
| #82125 | #94889 | `MultiRenderTypeMaterialPack_Damage` | 1 | 1 | 1 | tag2[1] | Unit_BOV_Raketas |
| #89845 | #100178 | `SFX_Tir_CanonAP_3_Instant_03_LR` | 2 | 26 | 26 | tag1[1,2]; tag2[1–10]; tag3[1–4]; tag4[1–4] | Unit_A109_EOA_2_ITA, Unit_A129_Mangusta_ITA, Unit_AH1_Cobra … |
| #89856 | #100187 | `SFX_Tir_CanonAP_3_Instant_04_LR` | 1 | 27 | 27 | tag1[1,2]; tag2[1,2]; tag3[1–8] | Unit_A129_Mangusta_CBT_ITA, Unit_AH1E_Cobra, Unit_AH1F_Cobra … |
| #90173 | #100336 | `SFX_Tir_CanonAP_3_Instant_04_LR` | 1 | 2 | 2 | tag2[1,2] | Unit_Bushranger_ANZ, Unit_UH1M_Gunship |
| #90324 | #100372 | `MultiRenderTypeMaterialPack_Damage` | 3 | 37 | 37 | tag1[1–4]; tag2[1–4]; tag3[1,2]; tag4[1,2] | Unit_HT40, Unit_HT40_NRZ_57, Unit_KHS_MI_8TV … |
| #90330 | #100375 | `SFX_Tir_CanonAP_5_Instant_01_LR` | 2 | 3 | 3 | tag1[1–4]; tag3[1,2]; tag4[1,2] | Unit_HT40_NRZ_128, Unit_J21_Jastreb, Unit_Q5_Nanchang_CHI |
| #90564 | #100485 | `SFX_Tir_CanonAP_5_Instant_01_LR` | 1 | 4 | 4 | tag2[1–4]; tag3[1,2] | Unit_MI28A_Havoc, Unit_MI_17, Unit_MI_17_CZ … |
| #90718 | #100558 | `SFX_Tir_CanonAP_5_Instant_02_LR` | 1 | 1 | 1 | tag2[1–4] | Unit_MI_25_CZ_S24 |
| #91332 | #100767 | `SFX_Tir_CanonAP_5_Instant_04_LR` | 2 | 9 | 9 | tag1[1]; tag3[1,2] | Unit_A37B_ROK, Unit_CF18_Hornet, Unit_F111F_Aardvark … |
| #91333 | #100768 | `FX_Tir_Bullet_SFX` | 1 | 2 | 2 | tag3[1,2] | Unit_A37B_ROK, Unit_A6_Intruder |
| #91359 | #100786 | `Fx_Flare` | 1 | 7 | 7 | tag3[1,2]; tag4[1,2] | Unit_A4M_Skyhawk_II, Unit_F84F_NL, Unit_F86F_ROK … |
| #91379 | #100804 | `FX_Binder_Chaleur` | 1 | 5 | 5 | tag3[1,2] | Unit_A4_Skyhawk_II, Unit_Cheetah_E_SA, Unit_F4Ds_ROK … |
| #91394 | #100818 | `FX_Binder_Rotor` | 1 | 9 | 9 | tag3[1,2]; tag4[1,2] | Unit_A5I_Nanchang_NK, Unit_F104G_Starfighter, Unit_F16A_Block10_NL … |
| #91440 | #100857 | `FX_Tir_Rocket_FFAR_70` | 1 | 14 | 14 | tag3[1,2]; tag4[1,2] | Unit_A7_Corsair_II, Unit_Alpha_Jet, Unit_BAC_Strikemaster_ANZ … |
| #91471 | #100883 | `FX_Tir_Rocket_Hydra_70` | 1 | 9 | 9 | tag3[1,2] | Unit_AV8_Harrier, Unit_Canadair_Freedom_Fighter, Unit_Canberra_BI_SA … |
| #91496 | #100900 | `FX_Tir_Rocket_S13_122` | 1 | 5 | 5 | tag3[1,2] | Unit_Avia_28, Unit_H5_NK, Unit_J7H_CHI … |
| #91505 | #100908 | `SFX_Tir_CanonAP_3_Instant_03_LR` | 1 | 2 | 2 | tag4[1,2] | Unit_Avia_S105, Unit_F6B_Shenyang_NK |
| #91713 | #101062 | `FX_Tir_Rocket_S24` | 1 | 2 | 2 | tag3[1,2] | Unit_Etendard, Unit_Mirage_5 |
| #91816 | #101138 | `FX_Binder_Avion_Vortex` | 1 | 3 | 3 | tag3[1,2] | Unit_F111Cs_ANZ, Unit_F15E_Striker_Eagle, Unit_nor_F16 |
| #91859 | #101172 | `FX_Tir_Rocket_Rockeye` | 1 | 2 | 2 | tag3[1,2]; tag4[1,2] | Unit_F111_Aardvark, Unit_F4EJ_Kai_JAP |
| #92391 | #101580 | `FX_Binder_Avion_Reacteur_Smoky` | 1 | 5 | 5 | tag3[1,2] | Unit_F5_Shenyang_NK, Unit_L29RS_Delfin, Unit_Mig21M_RDA … |
| #92477 | #101637 | `FX_Binder_Avion_Reacteur` | 1 | 1 | 1 | tag3[1,2] | Unit_G91_R1_GINA_ITA |
| #92521 | #101667 | `FX_Tir_Rocket_Rockeye` | 1 | 3 | 3 | tag3[1,2] | Unit_Harrier_GR1, Unit_Harrier_GR5, Unit_Mig29_CZ |
| #92560 | #101695 | `FX_Tir_Rocket_Zuni` | 1 | 11 | 11 | tag3[1,2] | Unit_Hawk_51, Unit_IL_102_URSS, Unit_J7C_CHI … |
| #92616 | #101737 | `FX_Tir_Rocket_Zuni` | 1 | 5 | 5 | tag3[1,2] | Unit_J22_Orao, Unit_L29_Delfin, Unit_Mig17F_Fresco … |
| #92629 | #101744 | `FX_Binder_Avion_Reacteur_Smoky` | 1 | 1 | 1 | tag3[1,2] | Unit_J2_Jianjiji_CHI |
| #92643 | #101755 | `FX_Tir_Rocket_Mk82` | 1 | 1 | 1 | tag3[1,2] | Unit_J35F |
| #92928 | #101960 | `SFX_Tir_CanonAP_5_Instant_02_LR` | 1 | 3 | 3 | tag4[1,2] | Unit_MiG21S_POL, Unit_Su25_CZ, Unit_Su25_Frogfoot |
| #93048 | #102040 | `FX_Tir_Rocket_BL755_Cluster` | 1 | 4 | 4 | tag3[1,2] | Unit_Mig21S_Fishbed, Unit_Mig23BN_RDA, Unit_Mig25P … |
| #93341 | #102266 | `FX_Tir_Rocket_Mk77` | 1 | 1 | 1 | tag3[1,2] | Unit_Mirage_F1CT |
| #93373 | #102289 | `FX_Tir_Rocket_Mk82` | 1 | 1 | 1 | tag3[1,2] | Unit_Mirage_III |
| #93580 | #102434 | `FX_Tir_Rocket_Mk83` | 1 | 1 | 1 | tag3[1,2] | Unit_Saab_Viggen_AJS37_SWE |

* 34 个 bomb 中 29 个入度=1；2 个入度=3（#81698、#90324）；3 个入度=2（#89845、#90330、#91332）。
* `模板(活)` 与 `单位` 在这张表里数值相同（1:1），但**#90324 的 38 个模板中含 1 个死模板 #114918**（4 条 tag2 1–4 键）→ 表里写 37 个活模板 / 37 单位。
* 10 个“双 bomb 模板”并不让单位数翻倍：207 单位各恰有 1 个 bomb 模板，其中 10 个模板同时对 2 个 bomb 出键 → **单位-bomb 对 217**（197 个 1 对 + 10 个 2 对）。

### 3.1 23 个 Action 的分布（按名字，不按语义）

| Action | 实例数 | bomb id | 模板(活) | 单位 |
|---|---:|---|---:|---:|
| `MultiRenderTypeMaterialPack_Damage` | 4 | #81698, #82124, #82125, #90324 | 47 | 47 |
| `SFX_Tir_CanonAP_3_Instant_03_LR` | 2 | #89845, #91505 | 28 | 28 |
| `SFX_Tir_CanonAP_3_Instant_04_LR` | 2 | #89856, #90173 | 29 | 29 |
| `SFX_Tir_CanonAP_5_Instant_01_LR` | 2 | #90330, #90564 | 7 | 7 |
| `SFX_Tir_CanonAP_5_Instant_02_LR` | 2 | #90718, #92928 | 4 | 4 |
| `SFX_Tir_CanonAP_5_Instant_04_LR` | 1 | #91332 | 9 | 9 |
| `FX_Tir_Bullet_SFX` | 1 | #91333 | 2 | 2 |
| `Fx_Flare` | 1 | #91359 | 7 | 7 |
| `FX_Binder_Chaleur` | 1 | #91379 | 5 | 5 |
| `FX_Binder_Rotor` | 1 | #91394 | 9 | 9 |
| `FX_Binder_Avion_Vortex` | 1 | #91816 | 3 | 3 |
| `FX_Binder_Avion_Reacteur_Smoky` | 2 | #92391, #92629 | 6 | 6 |
| `FX_Binder_Avion_Reacteur` | 1 | #92477 | 1 | 1 |
| `FX_Tir_Rocket_FFAR_70` | 1 | #91440 | 14 | 14 |
| `FX_Tir_Rocket_Hydra_70` | 1 | #91471 | 9 | 9 |
| `FX_Tir_Rocket_S13_122` | 1 | #91496 | 5 | 5 |
| `FX_Tir_Rocket_S24` | 1 | #91713 | 2 | 2 |
| `FX_Tir_Rocket_Rockeye` | 2 | #91859, #92521 | 5 | 5 |
| `FX_Tir_Rocket_Zuni` | 2 | #92560, #92616 | 16 | 16 |
| `FX_Tir_Rocket_Mk82` | 2 | #92643, #93373 | 2 | 2 |
| `FX_Tir_Rocket_Mk77` | 1 | #93341 | 1 | 1 |
| `FX_Tir_Rocket_Mk83` | 1 | #93580 | 1 | 1 |
| `FX_Tir_Rocket_BL755_Cluster` | 1 | #93048 | 4 | 4 |

* `SFX_Tir_CanonAP_3_Instant_04_LR` 全库共 10 个 TActionCall：这 2 个在 TBombHappening；另 8 个在 `TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch`（普通开火序列）。其余 22 个 Action 名只出现在本类 34 个 call 上。
* 分组只是“命名族”，例如 `FX_Tir_Rocket_Zuni` 2 个实例参数不同（#92560 parPower 5.0、#92616 parPower 3.0）；要按参数选样本，别只按 Action 名。

### 3.2 26 种键（全部 3 段 `[tag,'tir',slot]`）

`tag` 合计：tag1 64、tag2 133、tag3 311、tag4 34；`slot` 合计：1:219、2:213、3:47、4:45、5–8 各 4、9:1、10:1。

```text
tag3 tir 1:142   tag3 tir 2:142   tag2 tir 1:38   tag2 tir 2:36   tag2 tir 3:27   tag2 tir 4:26
tag1 tir 1:24    tag1 tir 2:20    tag4 tir 1:15   tag4 tir 2:15   tag1 tir 3:10   tag1 tir 4:10
tag3 tir 3:8     tag3 tir 4:7     tag3 tir 5:3    tag3 tir 6:3    tag3 tir 7:3    tag3 tir 8:3
tag4 tir 3:2     tag4 tir 4:2     tag2 tir 5:1    tag2 tir 6:1    tag2 tir 7:1    tag2 tir 8:1
tag2 tir 9:1     tag2 tir 10:1
```

* 542 条条目 / 25,775 条 TDepictionTemplate.Actions = **2.10%**；208 / 3,017 个有 Actions 的模板 = **6.89%**。
* 26 种键去重后每种键的条目数 = 使用该键的模板数（没有模板在同一键上重复写）。
* **所有键第二段都是 `tir`**；0 条 `tir_c`、0 条 2 段（`weapon,N`）、0 条 1 段（`fx_*`）。
* 键的 `tagN` 必须在该模板对应单位的 WeaponManager 里找到 `EffectTag=tagN` 的挂载；slot 必须 ≤ 该炮塔的 `NbFX`。

### 3.3 参数分布

```text
parPower         2.0×3   3.0×15  4.0×5   5.0×11
parShotOnGround  True×34
parDestination   无初值×34
parTirPhysic     True×34
parTirTendu      True×13 / 空 TConstantBool #106674×21（≈False）
parFluidFriction 0.01×13 0.15×1 0.2×15 0.3×4 0.45×1
parInitialSpeed  30000×21 120000×12 180000×1
parFlyDuration   无初值×34（pin 变量名 parTravelDuration）
parShotCount     1×34
parWaitBetweenShot 0.2×29 0.4×1 0.6×1 1.0×2 2.0×1
parImpactOnGround True×34
parTerrain       1×34
```

* 成组规律（观察，不保证因果）：`parTirTendu=True` 的 13 个 = friction 0.01 + initialSpeed 120000×12/180000×1；`parTirTendu=空` 的 21 个 = friction 0.15–0.45 + initialSpeed 30000。像“直射 / 抛物线”两组；**True 到底对应哪边未测**（Toolkit 只说 “Physical/flat trajectory choices”）。
* `parInitialSpeed` 180000 只出现一次：#90173（Bushranger、UH-1M Gunship 的 SFX_Tir_CanonAP_3_Instant_04_LR）；用的 pin 是 #102834（T-34 主炮同一 pin）。
* `parWaitBetweenShot` 异常值：1.0→#82124/#82125（BOV Raketas）；0.6→#90564（Mi-28A/Mi-17 族）；2.0→#90718（Mi-25 CZ S24）；0.4→#92928（MiG-21S POL、Su-25 CZ、Su-25）。
* **`parWaitBetweenShot` 与匹配弹药 `TempsEntreDeuxFx` 538/538 相等**；与 `TempsEntreDeuxTirs` 536/538 相等（仅 BOV Raketas 的 2 个例外：Fx 1.0 vs Tirs 0.2）。相关性很强，但 `parShotCount=1`，是否被消费未测。

## 4. 引用关系 / 共享 / 全覆盖

### 4.1 出边（唯一：ActionDescriptor）

* 34 条 → 34 个 TActionCall（1:1；0 共享）；无其它属性、无出边到模板/其他 happening。
* 每个 call：`Action`(1/1)、`LocalVariables`(8/8)、`NamedParams`(12/12)，无 MaxDuration。
* 前向闭包 100 对象 = 34 bomb + 34 call + 14 pin + 15 TConstantFloat + 2 TConstantBool + 1 TConstantInteger（无其它类）。
* Action 23 种；34 个 call 中无共享 Action 的对象（每个 call 自带 Action TRAN 值）。

### 4.2 入边（唯一：TCompositeHappening.SubHappenings[0]）

* 41 条 → 34 bomb；41 个不同 parent composite。其它 owner 类/属性 = 0。
* 入度 1:29、2:3（#89845、#90330、#91332）、3:2（#81698、#90324）；**无孤儿**。
* 41 个 parent 全是 `[TBombHappening, TSoundHappening]`；**没有** bomb 在 index 1、没有单子项、没有 2 个 bomb 同 composite。
* 声音兄弟：`#77638`（空）21；`#59045` 8；`#59285` 7；`#81699` 2；`#60087` 2；`#89784` 1。20 个 bomb 只配空 #77638；14 个 bomb 至少有一个真实声音兄弟。
  * 有真实声音的 14 个：#81698、#82124、#82125、#89845、#89856、#90173、#90324、#90330、#90564、#90718、#91332（其中一条 parent 用 #81699，另一条用 #77638）、#91359、#91505、#92928。
  * 空 #77638 是 TSoundHappening 里四声道全空的对象（TSoundHappening 深档：21 条 composite + 16 Actions + 5 select = 42 入边）；“是否真静音”未测。

### 4.3 间接入口：模板 / 单位

```text
TDepictionTemplate.Actions 542 条
  ├─ 208 个不同模板
  │    ├─ 207 个 live 模板 ↔ 207 个 TUniteAuSolDescriptor 单位（1:1）
  │    └─ #114918 dead 模板：4 条 tag2 tir1–4（bomb #90324），carrier #114917 无入引用
  ├─ 10 个模板各有 2 个 bomb（10 个单位也各用 2 个）→ 单位-bomb 对 217
  └─ 218 个 (模板, EffectTag) 组（live），槽号集合全部 == 1..NbFX
```

* 全库 `TDepictionTemplate.Actions` 25,775 条 / 3,017 个有 Actions 的模板；本类 542 条 = 2.10%，208 模板 = 6.89%。
* **模板↔单位 1:1**（207 个 live 模板，每模板经 carrier→ApparenceModel 唯一对应 1 个 TUniteAuSolDescriptor）；10 个双 bomb 模板见 §5。
* `#114918`：在 TDepictionTemplate 深档已有记录（carrier #114917 无入引用、Selectors 6 key 只有 high）。它有 4 条 bomb 条目（全是 #90324 的 tag2 1–4）；不计入 live 模板/单位覆盖。
* 模板共被 **208** 个（含 dead），单位 **207**；单位-bomb 对 **217**；单位每单位 bomb 数：1 个 197、2 个 10。
* 10 个双 bomb 单位见：BOV Raketas #18777；AH-1J ROK #20309、AH-1J US #20310、AH-1S Cobra #20311、Tzefa B #20517；A37B #20558；J21 Jastreb #20680；L15M #20703；MB-339 #20715；Saab Draken J35F #20784。

### 4.4 炮塔类别 / 弹药（538 条 live 条目）

| 炮塔类 | 命中条目 | 不同单位 | 弹药 |
|---|---:|---:|---|
| `TTurretBombardierDescriptor` | **187** | **92** | 全部 `ProjectileType=4`（炸弹） |
| `TTurretUnitDescriptor` | **349** | **113** | 弹药无 ProjectileType 字段（火箭类/发射巢） |
| `TTurretTwoAxisDescriptor` | **2** | **2** | #18702 AR76 FIROS、#18987 FIAT 6614 FIROS |
| 合计 | 538 | 207 | |

* **全库 92 个拥有 TTurretBombardierDescriptor 的单位全部在这 207 个里**（94 座 Bombardier 炮塔：2 个单位各有 2 座 → 92 单位）。
* 其余 115 个非 Bombardier 单位：113 个 TTurretUnitDescriptor（直升机火箭巢/固定翼上的 Unit 炮塔等）、2 个 TwoAxis 火箭车。
* 每个 live 条目对应 1 个 EffectTag 相同的挂载（538/538，0 无法解析）；每个 (模板,EffectTag) 组（218 组）的 slot 集合 == 1..NbFX（0 越界、0 缺口）。
* 187 个 Bombardier 条目全部 → `ProjectileType=4` 弹药；349+2 的弹药无该字段。
* **wait 与弹药**：`parWaitBetweenShot` 初值 == 匹配弹药 `TempsEntreDeuxFx`（538/538）；== `TempsEntreDeuxTirs`（536/538；仅 BOV Raketas #82124/#82125 的 Fx=1.0/Tirs=0.2 例外）。

### 4.5 共享排行

* **bomb 本身（入度）**：#81698、#90324 = 3；#89845、#90330、#91332 = 2；其余 29 个 = 1。
* **父 composite（模板条目数）**：`#75368` **120**、`#74563` **74**、`#74547` **45**、`#75501` **32**、`#77309` **28**、`#78863` **22**、`#77253` **18**、`#77355` **18**、`#77161` **15**、`#75771` **14**、`#77209` **14**、`#74886` **12**。
* **模板条目最多的模板**（按 bomb 键计）：#56701 10 条（tag2 slot 1–10）、#55637 8（tag3 1–8）、#55739 8、#55752 8、#55698 6、#56650 6、#57916 6、#55833 4、#56008 4、#56012 4、#55705 4、#55713 4。
* **pin/常量**：见 §2.3 / §2.4。高入边（>100）对象：五个 pin 各 580、#103335 297、#102834 223、#103336 155、#102841 116；其后 #103332 74、#103460 74、#103334 62、#103422 59、#102833 45、#106673 42、#103434 33、#106709 31、#106372 31。全部共享，改前克隆。
* **TActionCall 完全不共享**：34/34 独享；因此改 Action/参数时真正需要小心的是它的父 composite 和 pin/常量，不是 call 本身。
* 模板/复合体在同模板内还会被多条键共用（例：#80414 同时被 Viggen 模板的 tag3 tir1 与 tag3 tir2 用；#75368 同时被 Mi-24 的 tag2 slot 1–4 用）。

### 4.6 T-34 对照

* `Unit_T34_85M #19914` 的 295 个可达对象里 **TBombHappening = 0**；happening 类只有 TCompositeHappening 3、TSequencingActionHappening 12、TFiringHappening 1、TSoundHappening 3。
* T-34 的 3 个开火 composite：#59858（tag1 tir1，Seq+Sound）、#59859（tag2 tir1，Seq+Sound）、#59002（tag3 tir_c1，Firing+Sound）；没有 `[TBombHappening, TSoundHappening]`。
* 要给 T-34 一类坦克炮加本类视觉，只能克隆 composite 把形状换成 bomb 复合体（原版 0 样本，属新组合；见 BH-T1/BH-T8）。**不要在 T-34 里找本类**。

## 5. 典型样本（全链）

### 5.1 最小样本：Saab Viggen AJS37 的 Mk83（#93580）

`#20787 Unit_Saab_Viggen_AJS37_SWE → 模板 #58548 → ['weapon_effet_tag3','tir','1'] 与 ['weapon_effet_tag3','tir','2'] → 同一个 TCompositeHappening #80414 → [0] TBombHappening #93580 → TActionCall #102434 → Action=FX_Tir_Rocket_Mk83（TRAN[145]）；[1] TSoundHappening #77638（空）`

参数：parPower 5.0；parTirPhysic True；parTirTendu 空（≈False）；parFluidFriction 0.15；parInitialSpeed 30000（pin #106673）；parShotCount 1；parWaitBetweenShot 0.2；parShotOnGround True；parImpactOnGround True；parTerrain 1；parDestination / parFlyDuration 无初值。键：tag3 的 slot1、slot2 共 2 条都指 #80414。挂载：Bombardier TI2、NbFX2、ammo #93581（ProjectileType=4）。此 bomb 仅被 #80414 引用（入度 1）、1 模板 1 单位。

### 5.2 真实声音：AH-1E Cobra 的 SFX_Tir_CanonAP 链（#89856）

`#20306 Unit_AH1E_Cobra → 模板 #55680 → ['weapon_effet_tag3','tir','1'] 与 ['weapon_effet_tag3','tir','2'] → #74563 → [0] TBombHappening #89856（Action=SFX_Tir_CanonAP_3_Instant_04_LR） / [1] TSoundHappening #59285（真实声音）`

参数：parPower 3.0；parTirTendu True；friction 0.01；parInitialSpeed 120000（pin #103333）；parShotCount 1；parWait 0.2。挂载 TTurretUnitDescriptor（直升机火箭巢，NbFX2）。#74563 共 74 条模板条目（27 模板 / 27 单位），不是 Cobra 专属；改它会影响 27 个单位。

### 5.3 最大共享 + 空声音：Mi-24 Hind 的 MultiRenderTypeMaterialPack_Damage（#90324）

`#20417 Unit_MI24_Hind → 模板 #56177 → 4 条 ['weapon_effet_tag2','tir',1..4] → #75368 → [0] TBombHappening #90324（Action=MultiRenderTypeMaterialPack_Damage；parPower 2.0；tendu True；friction 0.01；v0 120000；wait 0.2） / [1] TSoundHappening #59285（真实声音）`

* #75368 是全库被模板条目引用最多的 bomb composite：**120 条 / 32 个模板**（`#90324` 的 37 个 live 模板中多数走它）；#90324 自身入度 3（另有 #78926、#78956 两个 composite）。
* 同 Action 的 #81698 用 parPower 3.0、#82124 也用 3.0、#82125 用 2.0 → 同一 Action 不同实例参数不同。
* `#90324` 的 dead 模板 #114918 有 4 条 tag2 tir1–4（无单位）；#90324 的 37 个 live 模板 = 37 个单位（HT40、Mi-8TV、MD500 Rocket、Mi-24 族、Mi-2 URN、Mi-24A/D…）。

### 5.4 Fx_Flare：F-84F 的 #91359（7 个旧机）

`#20661 Unit_F84F_NL → 模板 #57615 → tag3 tir1/2 → #77209 → [0] TBombHappening #91359（Action=Fx_Flare，TRAN[132]） / [1] TSoundHappening #59045（真实声音）`

* parPower 4.0；tendu True；friction 0.01；v0 120000。7 个单位：A4M Skyhawk II、F-84F NL、F-86F ROK、J35FS、MB-339 ITA、Northrop Freedom Fighter、Saab Draken J35F。
* **不是干扰弹链**：TFlareModuleDescriptor_MW 的干扰弹（fx_leurre）走 `FX_Tir_Rocket_S5`，与这个 `Fx_Flare` 无关（见 TFlare 深档 L183/L253）。

### 5.5 名字与挂载错位：A37B 的两个 Bombardier（#91332 / #91333）

`#20558 Unit_A37B_ROK → 模板 #56850：`
* `['weapon_effet_tag1','tir','1'] → #77161 → [0] #91332（Action=SFX_Tir_CanonAP_5_Instant_04_LR；parPower 3.0；tendu 空；friction 0.3；v0 30000） / [1] #77638（空）；` 挂载为 **TTurretBombardierDescriptor TI1**（Ammo #91334，ProjectileType=4，NbTirParSalves=2）。
* `['weapon_effet_tag3','tir','1' 和 '2'] → #77162 → [0] #91333（Action=FX_Tir_Bullet_SFX；parPower 3.0；tendu 空；friction 0.45；v0 30000） / [1] #77638`；挂载也是 **Bombardier TI2**（Ammo #91335，ProjectileType=4，NPS1/NbTirParSalves2）。
* 两个“听上去像机炮/子弹”的动作实际都在炸弹组上 → **不要凭 Action 名分类**。A37B 的 tag4 才是 TTurretUnitDescriptor（AIM-9B 导弹），它的 tag4 键只指 TSoundHappening #59045，不是本类。
* A37B 是同模板双 bomb 的例子之一（另一个是 BOV、AH-1J×2、AH-1S、Tzefa B、J21、L15M、MB-339、Draken J35F）。

### 5.6 BOV Raketas 的双 bomb + wait 例外（#82124 / #82125）

`#18777 Unit_BOV_Raketas → 模板 #48069：['weapon_effet_tag1','tir','1'] → #60483 → [82124 (MR_Damage, pow3.0, tendu True, v0 120000, wait 1.0), 59285]；['weapon_effet_tag2','tir','1'] → #60484 → [82125 (MR_Damage, pow2.0, wait 1.0), 59285]`。
两个挂载是 TTurretUnitDescriptor（火箭巢）；弹药 TempsEntreDeuxFx=1.0、TempsEntreDeuxTirs=0.2 → 这是 `wait == Fx` 的 2 个例外，也是 `wait != Tirs` 的唯一 2 个样本。

### 5.7 非炸弹名、落在 Bombardier：F-15E 的 FX_Binder_Avion_Vortex（#91816）

`#20619 Unit_F15E_Striker_Eagle → 模板 #57293 → tag3 tir1/2 → #77888 → [0] #91816（FX_Binder_Avion_Vortex；pow 5.0；tendu 空；friction 0.2；v0 30000） / [1] #77638`；挂载 TTurretBombardierDescriptor TI2，弹药 ProjectileType=4。说明 `FX_Binder_*` 也可以落在炸弹组。

## 6. 怎么用 / 怎么改（推荐顺序）

1. **找到链**：`Unit → Modules[...]{ApparenceModel} → Depiction(TTimelyReceiverFactoryCarrier) → TDepictionTemplate.Actions[ ['weapon_effet_tagN','tir',slot] ] → TCompositeHappening → SubHappenings[0] TBombHappening → ActionDescriptor TActionCall`。不要直接搜 `TDepictionTemplate.Actions` 的值找 TBombHappening——值永远是 composite（或 sound 等），bomb 在复合体里。
2. **先克隆整条链**：TDepictionTemplate（至少 Actions 全表） → TCompositeHappening → TBombHappening → TActionCall。若要改参数，再克隆对应 pin / 常量。原因：bomb 入度 1–3、父 composite 最高 120 条模板条目、pin/常量全库 24–580 入边。
3. **换动作 / 换外观**：把克隆的 `TActionCall.Action` 换成 23 个原版 Action 之一（或已有 12 参 call 的 Action），保留 12 个 NamedParams 键；参考与原武器最接近的样本（§3.1/§5）。若想要更简单的替换，可只改 `Action` 并保留原参数；是否生效见 BH-T1。
4. **改“弹道”参数**：`parTirTendu`、`parFluidFriction`、`parInitialSpeed` 原版成组出现（True 组 = 0.01 + 120000/180000；空组 = 0.15–0.45 + 30000）；改之前先确认你想模拟哪组。直接常量 clone `TConstantFloat` / `TConstantBool`；`parInitialSpeed` 还要 clone pin（见 §2.3）。
5. **改“节奏 / 数量”参数**：`parShotCount`（pin #103332，恒 1）、`parWaitBetweenShot`（pin 之一，0.2–2.0）都先 clone pin + InitialValue 常量，再同时改 `LocalVariables` 和 `NamedParams` 的引用。`parWaitBetweenShot` 与弹药 `TempsEntreDeuxFx` 538/538 相等，若你要改武器射速，优先改弹药 `TempsEntreDeuxTirs`/`TempsEntreDeuxSalves`，别只改这个视觉参数。
6. **接回键**：
   * 键必须是 3 段 `[EffectTag,'tir',slot]`；`EffectTag` = `TMountedWeaponDescriptor.EffectTag`；slot 覆盖 1..炮塔 `NbFX`（原版 538/538 全覆盖）。
   * 对已有 bomb 的槽，把它的 composite 值换成你的新 composite；多个 slot 共用同一 composite 是原版常态（如 Viggen 的 slot1/2 都指 #80414）。
   * 目标武器当前若是 `tir_c`（TFiringHappening）或根本没有对应 `tir` 键，不要硬塞；原版无 `tir_c` 样本（BH-T8-B）。
7. **声音**：`SubHappenings[1]` 的 TSoundHappening——21/41 是空 #77638，20/41 是真实声音。想静音就保留/克隆 #77638 的形状（四声道全空）或按 TSoundHappening 深档克隆一个真实声音；**不要删掉 [1]**（原版无单子项）。
8. **自检**：`TActionCall` 是 TActionCall 且 12 个键齐全；LocalVariables 8 个与 NamedParams 的 8 个 pin 引用一致；没有 `parInitialShotDelay`；没有 `MaxDuration`；父 composite 长度 2 且 bomb 在 [0]；slot 全；tag 与挂载匹配；所有引用可解析（`core/assemble_model.py check`/编辑器校验）。

## 7. 坑（浓缩）

| # | 坑 / 事实 |
|---:|---|
| 1 | **不是只给炸弹**：538 条 live 条目 → Bombardier 187（92 单位）/ Unit 349（113 单位）/ TwoAxis 2（2 单位）。全库 92 个 Bombardier 单位全在内；另有 115 个非 Bombardier 单位也用本类。 |
| 2 | **ActionDescriptor → TActionCall，不是 TActionDescriptorLaunchEffetOnSousMobile**：无 SousMobile / MaxDuration / WorldImpact；不要照抄 T-34 的 Seq→LaunchEffet 链。 |
| 3 | **12 参签名 + 8 变量是本类专属**（329 个 TActionCall 里恰 34 个），没有 `parInitialShotDelay`。不要从 13 参 call 拷 NamedParams。 |
| 4 | **只在 composite 的 `[0]`**：41/41 = `[TBombHappening, TSoundHappening]`；不能直接写进 Actions 值，不能单子项，不能 bomb 在 [1]。 |
| 5 | **只挂 `tir` 键**：26 种 3 段键，0 条 `tir_c` / 0 条 2 段 / 0 条 1 段；别挂到连发或步兵键上。 |
| 6 | **slot 覆盖 1..NbFX**：218 个 (模板,EffectTag) 组全满足，0 越界/缺口；首段必须等于挂载 `EffectTag`。 |
| 7 | **共享重**：bomb 入度最高 3；父 composite 最高 120 模板条目（#75368）、#74563 74、#74547 45、#75501 32、#77309 28、#78863 22…；同一模板内多槽常共用 composite。先克隆。 |
| 8 | **pin 共享且同名多对象**：5 个基础 pin 各 580 入边；#102834 223、#102841 116、#103332 74、#103422 59、#102833 45、#106673 42、#103434 33、#103179 26、#103333 24。parInitialSpeed 3 个 pin、parWaitBetweenShot 5 个 pin。 |
| 9 | **直常量共享**：#103335 297、#103336 155、#103460 74、#103334 62、#106709/#106372 各 31、#106698 16、#106674 82…；改前克隆 TConstant*。 |
| 10 | **键 ≠ 变量名**：`parFlyDuration`→pin `parTravelDuration`(#102819)；#102818/#102819 无初值；不要改名、不要加初值。 |
| 11 | **空 bool 当 False**：`parTirTendu` 21 个用 0 属性 TConstantBool #106674（没有显式 False 对象）；`parTirPhysic` 全 #103335 True。别“修复”成显式 False。 |
| 12 | **parShotCount 恒 1**：pin #103332 → TConstantInteger #102=1；不是 NbTirParSalves / NbrProjectilesSimultanes（在弹药）。 |
| 13 | **wait 强相关但不证明因果**：=`TempsEntreDeuxFx` 538/538、=`TempsEntreDeuxTirs` 536/538；2 个例外是 BOV Raketas #82124/#82125。 |
| 14 | **参数成组**：True 组 0.01+120000/180000；空组 0.15–0.45+30000。别只改 tendu 或只改 friction（BH-T3）。 |
| 15 | **名字不可靠**：SFX_Tir_CanonAP_*_LR / FX_Tir_Bullet_SFX 在 Bombardier 炸弹组上；FX_Binder_Rotor/Chaleur/Avion_Vortex 也在 Bombardier 条目上。不要按 Action 字面分类。 |
| 16 | **Fx_Flare 不是干扰弹**：TFlareModuleDescriptor_MW 走 fx_leurre / FX_Tir_Rocket_S5；#91359 只是 7 个旧机的 bomb 动作。 |
| 17 | **声音不在本类**：兄弟 TSoundHappening；21/41 是空 #77638，20/41 是 6 个真实声音。不要从 TBombHappening 找 SoundDesc。 |
| 18 | **208 模板 ≠ 208 可用**：#114918 是死模板（4 条 #90324 的 tag2 1–4，carrier #114917 无入引用）；live = 207 模板 ↔ 207 单位。 |
| 19 | **10 个模板/单位双 bomb**：BOV #48069；AH-1J ROK #55698、AH-1J US #55705、AH-1S #55713、Tzefa B #56650；A37B #56850；J21 #57758；L15M #57928；MB-339 #58015；Draken J35F #58525。别假设一模板一 bomb。 |
| 20 | **无名字**：34/34 无 ClassNameForDebug，全非 top-level；按 id 或链定位，不能按名搜。 |
| 21 | **运行期未知**：RTTI 只有 TBombHappening，无 *Instance；是否每发/每槽调用、parDestination/parFlyDuration 如何注入、参数真正视觉后果都未测（见 §10）。 |
| 22 | **T-34 不用它**（闭包 0 个）；所有坦克炮无原版样本。给它们加 bomb 是新组合，先做 BH-T1/T8。 |

## 8. 实验规格（全部 `not_run`，交 lead 统一测试通道）

| id | 怎么改（先克隆） | 预期观察 |
|---|---|---|
| **BH-T1** | Viggen #20787 链：#58548 → #80414 → #93580 → call #102434 全克隆；只把 call2.Action 改成 `FX_Tir_Rocket_Mk82` 或 `FX_Tir_Rocket_Zuni`，12 参数不动；投弹。 | 视觉换成 Mk82/Zuni → Action 直接决定视觉；若不变 → 另有映射/缓存。 |
| **BH-T2** | 同上克隆链；clone pin #106673(30000)→60000（并 clone #109755），LocalVariables+NamedParams 同时改；再试 120000。 | 60000 落得更快/更早；若不变 → parInitialSpeed 只影响粒子初速或不生效。 |
| **BH-T3** | 在 #93580 链独立改 3 组：A parTirTendu 空→#103335(True)；B friction 0.2→0.01；C v0 30000→120000；D 三者都改。 | True 组是否直射/即时；单独改一项是否无感（成组依赖）。 |
| **BH-T4** | clone #103332(1) 与 TConstantInteger 成 3，两侧引用改新 pin；投一次；再试 0/5。 | 出现 3 个视觉抛射体/3 倍视觉 → 视觉次数；伤害不变；只 1 个 → 固定 1。 |
| **BH-T5** | BL755 #93048 或 FFAR #91440 克隆链；clone #102841(0.2)→1.0（clone #106698），两侧改；再配 parShotCount=4 对比。 | 抛射体间隔变长 → parWait 被消费；无差 → 只是与 TempsEntreDeuxFx 同步的副本。 |
| **BH-T6** | Viggen 克隆链：A 删 NamedParams.parFlyDuration；B 删 parDestination；C 改 #102819 的 `_ShortDatabaseName` 为 zz_renamed（键不动）；D 键改 parTravelDuration。 | A/B 坏 → 无初值 pin 由运行时填；C 不变 → 按对象绑定；D 坏 → 键是形参名。 |
| **BH-T7** | Viggen 克隆链：A 把 [1] #77638 换真实声音（如 #59285 克隆）；B 删 [1] 只留 bomb；C 交换 [0]/[1]。 | A 出声；B 若仍正常 → 单子项可（原版 0 例）；C 若异常 → 顺序硬约束。 |
| **BH-T8** | A A-4 Skyhawk #20563（NbTirParSalves4/NPS2/NbFX2；tag3 slot1–2→#77237→#91379）投一次，数抛射体；B AH-1 Cobra #20304 某个 tir_c 键换成 bomb composite，连射。 | A 每发/每槽几次；B 若连发也响 → tir_c 也可用（无原版样本），只响一次 → 本类限 tir。 |
| **BH-T9** | #90324 克隆链 parPower 2.0→20.0（clone #103460）；#93580 克隆链把 parShotOnGround / parImpactOnGround 的 True 换空 #106674、parTerrain #102 换 0。 | parPower 视觉强度/尺寸是否变；bool/int 是否把生成点从地面改到空中。 |
| **BH-T10** | 复现 #114918 死链：clone 一个单位把 ApparenceModel.Depiction 的 carrier 改成 #114917（或 clone carrier 指 #114918），投弹。 | 若生效 → 死链只是无引用、数据可用；若坏 → 废弃改动。 |
| **BH-T11** | L15M #20703 / A37B #20558 双 bomb 模板投一次，记 tag3 vs tag4、tag1 vs tag3 各自触发；再把两个 tag 的 composite 换成同一 bomb 克隆，看叠加。 | 不同 EffectTag 各自触发、不会互相吞；同 tag 多 slot 按每发选槽还是全部。 |

## 9. 未决问题

1. **执行路径**：TBombHappening 自己执行 ActionCall，还是引擎特判本类并注入射击上下文？没有 `*Instance` RTTI。
2. **`parDestination` / `parTravelDuration` 谁来填**？34/34 无初值；本类没有 TFiringHappening 的物理属性名字段；注入时机/回退未知。
3. **`parTirTendu` 真假语义**：True 是直射（tendu）还是 physical？数据上 True 组 0.01+120000/180000、空组 0.15–0.45+30000；未实测。
4. **速度/摩擦单位与作用**：120000/180000/30000 是否是 cm/s？是否只影响视觉粒子？friction 的公式？
5. **`parShotCount` 恒 1**：引擎每调用一次生成 1 个抛射体？改成 2/3 会多视觉还是被覆盖？与 NbTirParSalves/NPS/NbFX 的对应关系？
6. **`parWaitBetweenShot` 是否被消费**：与弹药 TempsEntreDeuxFx 538/538 相等，是行为输入还是复制来的副本？parShotCount=1 时它还有用吗？
7. **`parShotOnGround` / `parImpactOnGround` / `parTerrain=1`** 全恒定；是占位签名还是控制“地面生成 / 落地触发 / 地形层”？
8. **`parPower` 2–5 的差异**（同 Action 不同值）：亮度/尺寸/数量？为何 #90324 用 2.0 而 #81698 用 3.0、两处 Mk82 3.0/5.0？
9. **为什么 SFX_Tir_CanonAP_*_LR / FX_Tir_Bullet_SFX 会落在 Bombardier 炸弹组**（A37B 等）？是有意的视觉复用还是遗留错配？同一 SFX_Tir_CanonAP_3_Instant_04_LR 还被 8 个 LaunchEffet 正常开火链用。
10. **Fx_Flare 到底画什么**：不是 TFlare 模块（后者 fx_leurre / FX_Tir_Rocket_S5）；是否只是爆炸闪光？
11. **调用粒度**：每 shot / 每 FX slot / 每抛射体 / 每 salvo 一次？A-4（4 发、2 并发、NbFX2）可测（BH-T8）。
12. **能否用于 tir_c / 其他 happening 节点**（原版 0 条 tir_c；也无 TSequencing/TImpact/TSelect/TMimetic 入口）。
13. **21/41 空声 #77638 是否真静音**（TSoundHappening 的 SH-T6 也未测）；换成真实声音是否直接生效。
14. **#114918 的 4 条 bomb 条目**是可运行但无引用还是废弃数据？carrier #114917 无入引用。
15. **RTTI 缺失 `TBombHappeningInstance`** 是否说明无状态/同步，还是 RTTI 名单不全？
16. **10 个双 bomb 模板** 的触发是都出还是按槽/按发轮换？L15M 的 tag3=Zuni、tag4=FX_Binder_Rotor；A37B 的 tag1/tag3 都 Bombardier。

## 10. 来源 / 查过什么

* `docs/modules/DEEP_PLAN.md` §2（深度档案格式与验收标准）、§3（必读清单）。
* `data/reports/schema_reference.json` → TBombHappening（objects 34；1 attr ActionDescriptor → TActionCall；used 34/34；fill 1.0）；`data/ndf/everything.ndfbin` 全量只读复算（`core/ndf_explore.py` 的 `Model`；SHA-256 见页首）。
* `docs/modules/deep/TCompositeHappening.md` L57（41 条 / 34 对象 / 全为 TActionCall）、L68（[TBombHappening, TSoundHappening] 41 / 542）、L99（3 段 tir 1,909 中 Bomb+Sound 542）；同名 JSON。
* `docs/modules/deep/TSoundHappening.md` L36/L53/L180（#77638 四声道全空；21 composite 引用）；`TFiringHappening.md` L10/L49–79（5 属性、tir_c、13 参、9 变量、TempsEntreDeuxFx）；`TActionCall.md` L170（34 条）、L237（12 参 #94641）、L119/L252（常量共享）；`TActionDescriptorLaunchEffetOnSousMobile.md` L124/L220；`TPinnableValue.md`；`TConstantFloat.md` L72–78/L257；`TConstantInteger.md`；`TDepictionTemplate.md` L80（#114918 死链）；`TFlareModuleDescriptor_MW.md` L183/L253。
* `docs/UNIT_AUTHORING_GUIDE.md` §3.7（L355–388：EffectTag == Actions 键首段）；`docs/NDF_DATA_GRAMMAR.md` L33/L80（TRAN）；`docs/UNIT_SCHEMA.md` L353；`docs/SCRIPTING.md` §2.3（L223–264：effect-map 参数/局部变量）；`docs/modules/00-overview.md` L55。
* `archive/shelved/docs/COMPONENT_AUDIT.md` L210、`UNIT_PROPERTY_SCHEMA.md` L266（旧审计 34 / 1 / share_optional）；`archive/shelved/reverse_engineering/re_rtti.txt` L6147（TBombHappening）与 L6174–6175 对照。
* **社区文档**（WGRD Mod Toolkit 仓库）：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md` L53–61（Weapon firing-effect overrides：parPower / parShotCount / parWaitBetweenShot / parInitialShotDelay / parFluidFriction / parTirPhysic / parTirTendu）；`parameters/weapons.md` L55–76、L87–91（NbTirParSalves / NbrProjectilesSimultanes / TempsEntreDeuxTirs / TempsEntreDeuxSalves / FX_vitesse_de_depart / FX_frottement / FX_tir_tendu / FX_tir_sans_physic）；`tutorials/weapons/weapon-editor.md` L8、L57–59（Happening Composite / Firing effect）。
* **rd_mod 源码**：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_KJ2000_CHI.unit.wsd` L879–910 与 `XJU9_J20_CHI.unit.wsd` L929–960（TBombHappening 的 WSD 样本：FX_Tir_Rocket_FAB500、8 变量、12 参数、空 TConstantBool parTirTendu、空 TSoundHappening；mod 源，不计入原版 34）。
* **已搜未果**：web_search 查 `TBombHappening`、`Wargame Red Dragon NDF BombHappening`、`"TBombHappening" Eugen NDF`、`Wargame Red Dragon modding Fx_Flare FX_Tir_Rocket` —— 无类名/字段级社区资料（只返回一般 WGRD 页面）；`archive/research/rd_mod-src/development/docs/*.md` 与 `archive/research` 全量 grep 无 TBombHappening 说明（只有 Toolkit 的 effects/weapons 参数页）；`archive/shelved` 只有旧审计计数；本机无 effects 定义库可反查 TRAN 视觉细节。
* 旧浅层：`docs/modules/03-visual.md` L179（SubHappenings → TBombHappening 41）、L210（TActionCall 入边 34）；`docs/modules/01-weapons.md`（grep Bomb 只有 Bombardier 炮塔术语，无本类）。**旧文未给出本类任何字段/语义细节，本档全部数字以全量复算为准。**
