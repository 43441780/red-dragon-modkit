# TSuppressDamagesEffects 深度档案

> 类：`TSuppressDamagesEffects`（压制档位减益包 / 压制效果表）  
> 实例：**8** · 声明 **9** 个 Float32 属性 · **8/8 在用** · 零出边（纯数值叶子）  
> 覆盖：**152 个 Common → 209 个 Damage 模块 → 2,259 个宿主**（2,204 个 AuSol + 23 个 FOB + 32 个反舰导弹）  
> 状态：**needs_test** · 置信度：**确定**（结构、数值、入边已实读；公式/类别/缺省语义待实机）  
> 作者：deep-suppresseffects · 更新：2026-12-21  
> 机读档案：[TSuppressDamagesEffects.json](../../../data/modules/deep/TSuppressDamagesEffects.json)

> **两处纠偏（相对旧浅层档案）**
> 1. 旧 `02-defense.md` 写“8 个实例中 4 个在用（#59016–#59019），另 4 个 #81090–#81093 只被 2 个未用 Common 引用（均未用）”。**全库口径：8/8 都在用。** #81090–#81093 被 `#58906`（23 个 FOB）与 `#111318`（32 个反舰导弹）两个 Common 引用，这两个 Common 属于 55 个 `TUniteDescriptor` 宿主，并不是未用对象。只有“只数 2,204 个 AuSol”时才只剩标准 4 件套。
> 2. `deep/TModernWarfareCommonDamageDescriptor.json` 的 evidence 写“#59019 … 无 CanonFiringRateMultiplier / InfAndCanonSpeedModifier”。重读 `#59019`：**它有 `InfAndCanonSpeedModifier=0.5`，只缺 `CanonFiringRateMultiplier`**（8 个属性而非 9）。本档案所有数值均以逐属性 dump + 二次核对为准。

---

## 1. 一句话 & T-34 链

**它是什么：** `TModernWarfareCommonDamageDescriptor.SuppressDamagesEffects`（`List<ObjectRef>`，4 项）按位置指向的“压制档位减益包”。与 Common 上同下标的 `PaliersSuppressDamages=[0.0, 0.25, 0.5, 0.75]` 配对：当 **当前压制值 ÷ 有效压制容量** 达到 25%/50%/75% 时，就选对应下标的 9 个 Float32 倍率，对被压制单位实施 **散布、射速、Inf+Canon 移动速度、命中** 惩罚（`InfDamagesMultiplier` 原版恒 1.0）。它不是模块，也不是 Common 本身；是 Common 下第 4 层的叶子。

**T-34（Unit_T34_85M #19914）实读链：**

```text
Unit_T34_85M #19914
 └ Modules["Damage"] → TModuleSelector #21116（ControllerName "DamageController"）
     └ Default → TModernWarfareDamageModuleDescriptor #34656（MaxDamages 10.0 / MaxHPForHUD 10）
         └ CommonDamageDescriptor → TModernWarfareCommonDamageDescriptor #47511
             ├ MaxSuppressionDamages 800.0   StunDamagesToGetStunned 300.0   StunDamagesRegen 5.0
             ├ PaliersSuppressDamages  [0.0, 0.25, 0.5, 0.75]             （下标 0 / 1 / 2 / 3）
             └ SuppressDamagesEffects  [ #59016, #59017, #59018, #59019 ] （与阈值同下标）
                 ├ [0] #59016  8 个字段全 1.0（HitModifier 未写）＝ 未压制中性档
                 ├ [1] #59017  散布 1.5 / 1.25 / 2.0；射速 .83 / .66 / .83；速 1.0；命中 −.05
                 ├ [2] #59018  散布 2.0 / 1.67 / 3.0；射速 .625 / .5 / .625；速 0.5；命中 −.15
                 └ [3] #59019  散布 2.5 / 2.5 / 3.0；射速 .33 / — / .33；速 0.5；命中 −.30
                                （— = CanonFiringRateMultiplier 属性缺失）
```

`#47511` 被 **2 个 Damage 模块 / 33 台 AuSol 单位**引用：`#34656`（28 台，T-34 家族 + AMX-13/AMX-10、Rooikat、Ikv、M8 Buford、Type 63-II 等）与 `#34677`（5 台：AMX13_VTT、AMX_10_P、AMX_PRI_NL、BMP1D、BTR90_URSS）。完整 33 台名字见 TPhysicalDamagesEffects 档案附录 A；两档案同一 Common。

### 1.1 标准 4 件套（#59016–#59019，T-34 用的这套）

| 对象 | 下标 / 压制阈值（T-34，容量 800） | InfAndCanonSpeedModifier | InfAndCanonDispersionMultiplier | InfDamagesMultiplier | InfFiringRateMultiplier | CanonFiringRateMultiplier | VehiculeFiringRateMultiplier | VehiculeDispersionMultiplier | ArtilleryDispersionMultiplier | HitModifier |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **#59016** | 0 / 0.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | — |
| **#59017** | 1 / 0.25 | 1.0 | 1.5 | 1.0 | 0.82999998 | 0.66000003 | 0.82999998 | 1.25 | 2.0 | −0.05 |
| **#59018** | 2 / 0.5 | 0.5 | 2.0 | 1.0 | 0.625 | 0.5 | 0.625 | 1.66999996 | 3.0 | −0.15000001 |
| **#59019** | 3 / 0.75 | 0.5 | 2.5 | 1.0 | 0.33000001 | **—** | 0.33000001 | 2.5 | 3.0 | −0.30000001 |

- 原 NDF 是 Float32：0.83 存成 `0.8299999833106995`、0.66→`0.6600000262260437`、1.67→`1.6699999570846558`、0.33→`0.33000001311302185`、−0.05→`−0.05000000074505806` 等。写 0.83/0.66/1.67/0.33/−0.05 即可。
- 4 个对象都没有 `ClassNameForDebug`/短名；只能按 class 或 id 找。
- **#59019 少一个属性**：有 8 个属性（不是 9 个），缺 `CanonFiringRateMultiplier`，但 `InfAndCanonSpeedModifier=0.5` 与 `HitModifier=−0.30` 都在。

### 1.2 另一套 4 件（#81090–#81093，FOB / 反舰导弹用的精简套）

| 对象 | 下标 / 阈值 | InfAndCanonSpeedModifier | InfAndCanonDispersionMultiplier | InfDamagesMultiplier | InfFiringRateMultiplier | CanonFiringRateMultiplier | VehiculeFiringRateMultiplier | VehiculeDispersionMultiplier | ArtilleryDispersionMultiplier | HitModifier |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **#81090** | 0 / 0.0 | — | 1.0 | — | — | — | — | 1.0 | 1.0 | — |
| **#81091** | 1 / 0.25 | — | 2.0 | — | — | — | — | 1.0 | 2.0 | — |
| **#81092** | 2 / 0.5 | — | 3.0 | — | — | — | — | 1.5 | 3.0 | — |
| **#81093** | 3 / 0.75 | — | 1.0 | — | — | — | — | 2.0 | 3.0 | — |

- 精简套的每个对象**只有 3 个字段（全是散布倍率）**（8 个对象里只有这 3 个字段是 8/8 填）；射速/速度/伤害/命中相关 6 个字段全部未写。
- 不是单调的：#81091→#81092→#81093 的 `InfAndCanonDispersionMultiplier` 是 `2.0 → 3.0 → 1.0`（顶档回落）；`VehiculeDispersionMultiplier` 是 `1.0 → 1.5 → 2.0`；`ArtilleryDispersionMultiplier` 是 `2.0 → 3.0 → 3.0`。数据如此，**不要未测就当成笔误改**。
- 引用它的两个 Common（#58906、#111318）都只有 9 个属性，**缺 `MaxSuppressionDamages` 与 `TestMoralRollRule`**（150 个普通 AuSol 的 Common 有 11 个属性）。结构上 55 个宿主引用它，但会不会真的进压制档未知（§7）。

### 1.3 T-34 的换档点（按“比例达到阈值取最高档、边界含等号”的暂定读法，未实测）

| T-34 压制值 | 占比（有效容量 800） | 状态（2016 Values Manual） | 下标 → 对象 | 散布 Inf+Canon / Veh / Art | 射速 Inf / Canon / Veh | 速度 Inf+Canon | HitModifier |
|---|---|---:|---:|---|---|---:|---:|
| 0 – <200 | 0 – <0.25 | 0 Fine | 0 → #59016 | ×1 / ×1 / ×1 | ×1 / ×1 / ×1 | ×1.0 | 0（缺省） |
| 200 – <400 | 0.25 – <0.5 | 200 Worried | 1 → #59017 | ×1.5 / ×1.25 / ×2.0 | ×0.83 / ×0.66 / ×0.83 | ×1.0 | −0.05 |
| 400 – <600 | 0.5 – <0.75 | 400 Shaken | 2 → #59018 | ×2.0 / ×1.67 / ×3.0 | ×0.625 / ×0.5 / ×0.625 | ×0.5 | −0.15 |
| 600 – 800 | ≥0.75 | 600 Panicked；800 上限 | 3 → #59019 | ×2.5 / ×2.5 / ×3.0 | ×0.33 / **缺** / ×0.33 | ×0.5 | −0.30 |

> 边界是否含等号（≥ 还是 >）未测；表格用“达到阈值即进档”的暂定读法（SUP-01）。800 是上限；恰好 800 时超没超过上限、是否还会更差，也没有数据。
> 2016 手册的士气名（Fine/Worried/Shaken/Panicked）与官方页的 Calm/Worried/Panic/Rout 用词不同，但阈值数值 0/200/400/600 对得上。

---

## 2. 它做什么（引擎/数据层）

1. **9 个 Float32 的纯数值叶子。** `schema_reference.json` 报 objects=8、props=9；8 个对象的出边都是 0，没有 ControllerName / Default / Selection，也不是单位 `Modules` 里直接出现的模块。
2. **由 Common 按“位置”引用。** `TModernWarfareCommonDamageDescriptor.SuppressDamagesEffects` 是 `List<ObjectRef>`，152/152 长度都是 4；同对象的 `PaliersSuppressDamages` 也是 4 项且 152/152 全是 `[0.0, 0.25, 0.5, 0.75]`。**下标一一对应**：i=0 → 该 Common 列表第 0 项。全库只有两种列表：150 个 `[59016,59017,59018,59019]`、2 个 `[81090,81091,81092,81093]`。
3. **按“压制值 ÷ 有效容量”选档。** WGRD Mod Toolkit `units.md` 的说明（按语义重述）：`PaliersSuppressDamages` / `SuppressDamagesEffects` 是压制档位；具体惩罚等级按“压制值 ÷ 有效容量”选取。同一页给 `effectiveCapacity = floor(MaxSuppressionDamages * MaxSuppressionDamagesMultiplier)`；该乘数挂在 `TModernWarfareExperienceLevelDescriptor`（6 个等级全 1.0），所以**当前数据里有效容量 = `MaxSuppressionDamages`**。最常见的 800 → 阈值 0/200/400/600，与 2016 Values Manual 的 Suppression→Morale 表（0 Fine、200 Worried、400 Shaken、600 Panicked、800 ceiling）吻合；T-34 的 Common 也是 800。
4. **倍率作用在被压制单位自身。** 字段名与社区描述一致：压制会 `raise dispersion`、`lower firing rate`、`slow infantry/cannon`、`lower hit chance`。Toolkit 只公开了一个合成公式：
   `firingDelay = baseDelay / (suppressionFiringFactor * damageFiringFactor)`。
   三个 `*FiringRateMultiplier` 按“相关武器类别”选取 `suppressionFiringFactor`，再与 TPhysicalDamagesEffects 的 `damageFiringFactor` 相乘作 `baseDelay` 的除数（TPhysicalDamagesEffects 原版全 1.0，所以掉血不影响射速；本类才真正改变它）。**散布、HitModifier、速度、InfDamages 的具体合成公式没有公开文档**（§7）。
5. **原版标准档的“减益轮廓”**（见 §1.1）：
   - 0–25%：全 1.0——完全中性。
   - 25–50%：步/炮散布 ×1.5、载具 ×1.25、炮兵 ×2；射速降到 83%（Canon 66%）；速度不变；命中 −5 个百分点（暂定加性）。
   - 50–75%：步/炮散布 ×2、载具 ×1.67、炮兵 ×3；射速 62.5%（Canon 50%）；Inf+Canon 速度减半；命中 −15 个百分点。
   - ≥75%：步/炮散布 ×2.5、载具 ×2.5、炮兵 ×3（不再涨）；射速 33%（Canon **字段缺失**）；速度仍 0.5；命中 −30 个百分点。
   - `InfDamagesMultiplier` 处处 1.0：**原版不因压制降低步兵伤害**；这是一个留着的改装位。
6. **全库共享**：608 条入边全部来自 `SuppressDamagesEffects`，没有任何别的消费者；8 个对象也没有出边。标准 4 件套服务 150 个 Common / 2,204 个 AuSol；精简 4 件套服务 2 个 Common / 55 个 `TUniteDescriptor`（23 FOB + 32 反舰导弹）。**没有“某国/某车专用”的效果对象**，8/8 都在用。

### 2.1 关键证据

- `schema_reference.json`：8 objects；9 个属性均为 Float32，逐字段 used 计数 4/8、8/8、4/8、4/8、3/8、4/8、8/8、8/8、3/8；合计 46 次属性使用。
- 数据：152/152 个 Common 的 `PaliersSuppressDamages` 都是 `[0.0, 0.25, 0.5, 0.75]`，`SuppressDamagesEffects` 长度都是 4；列表组合只有两种（150 / 2），没有其它长度/顺序/重复。
- 入边：递归扫全部 126,019 个对象的 ObjectReference，指向 8 个对象的边共 608 条，来源全部是 `TModernWarfareCommonDamageDescriptor.SuppressDamagesEffects`；每个对象都被 4 个下标之一引用（§4）。
- Toolkit：units.md L25–26（Damage bands）、L52–75（Suppression/stun、effectiveCapacity 与 `firingDelay` 公式）；它没有枚举哪些武器算 Inf/Canon/Vehicule/Artillery。
- 2016 Values Manual §9：Suppression 阈值 0/200/400/600/800，最高 800；还有“Morale 命中 −20/−40/−60%、aim/reload +33/+100/+200%”“Morale malus to dispersion: Unknown”——前两组数值与本表不同（§7）。

### 2.2 它不是什么 / 容易混的类

- 不是 `TPhysicalDamagesEffects`：后者是**掉血 3 档** `[0,.5,.75]` → `#59021–#59023`，只有 3 个 Vehicule 速度/转向字段和 2 个射速字段（原版全 1.0）；本类是**压制 4 档**，还带散布、Inf 射速/伤害、Inf+Canon 速度、HitModifier。别把 `VehiculeSpeedModifier`（后者的字段）与 `InfAndCanonSpeedModifier`（前者的字段）混。
- 不是 `TModernWarfareCommonDamageDescriptor` 的字段本身：阈值 `PaliersSuppressDamages`、容量 `MaxSuppressionDamages` 在 Common 上；只改本类不换 Common 列表引用 = 无效。
- 不是 `TGameplayTerrain.SpeedModifier*`（地形速度）、`TModernWarfareExperienceLevelDescriptor.DispersionMultiplier`（经验等级的散布修正）、不是 `TModernWarfareTestMoralRollRule`（士气测试）、不是 `TSuppressDamagesRegenRatio`（恢复曲线）。
- 不是 `TAmmunition` 的 `AngleDispersion`/`DispersionAtMin/MaxRange` 基础值；本类是乘在它们上面的“抑制剂”。
- 名字是法语拼写 **Vehicule**（不是 Vehicle），且是 **InfAndCanon**（不是 Infantry）。写未声明字段会被严格 schema 拒（`docs/NDF_DATA_GRAMMAR.md` §1.3：全库越界 0 次）。

---

## 3. 全部 9 个声明属性

| # | 属性 | 类型 | 填充 | 标准套 #59016→#59019 | 精简套 #81090→#81093 | 一句话 |
|---:|---|---|---:|---|---|---|
| 1 | `InfAndCanonSpeedModifier` | Float32 | 4/8 | 1.0 / 1.0 / 0.5 / 0.5 | 全缺 | 步兵+Canon 移动速度乘数 |
| 2 | `InfAndCanonDispersionMultiplier` | Float32 | 8/8 | 1.0 / 1.5 / 2.0 / 2.5 | 1.0 / 2.0 / 3.0 / 1.0 | 步兵+Canon 武器散布乘数 |
| 3 | `InfDamagesMultiplier` | Float32 | 4/8 | 1.0 / 1.0 / 1.0 / 1.0 | 全缺 | 步兵伤害倍率（原版未启用） |
| 4 | `InfFiringRateMultiplier` | Float32 | 4/8 | 1.0 / 0.83 / 0.625 / 0.33 | 全缺 | 步兵武器射速倍率 |
| 5 | `CanonFiringRateMultiplier` | Float32 | 3/8 | 1.0 / 0.66 / 0.5 / **缺** | 全缺 | Canon 武器射速倍率（顶档缺） |
| 6 | `VehiculeFiringRateMultiplier` | Float32 | 4/8 | 1.0 / 0.83 / 0.625 / 0.33 | 全缺 | 载具武器射速倍率 |
| 7 | `VehiculeDispersionMultiplier` | Float32 | 8/8 | 1.0 / 1.25 / 1.67 / 2.5 | 1.0 / 1.0 / 1.5 / 2.0 | 载具武器散布乘数 |
| 8 | `ArtilleryDispersionMultiplier` | Float32 | 8/8 | 1.0 / 2.0 / 3.0 / 3.0 | 1.0 / 2.0 / 3.0 / 3.0 | 炮兵散布乘数 |
| 9 | `HitModifier` | Float32 | 3/8 | **缺** / −0.05 / −0.15 / −0.30 | 全缺 | 命中修正器（负数） |

> 顺序 = 类声明顺序（`ndf_explore.py props TSuppressDamagesEffects` 的 9 行）。填充数：4/8 说明标准套 4 个对象都有、精简套 4 个都没有；8/8 两套都有；3/8 的只有标准套写：`CanonFiringRateMultiplier` 缺第 4 档（#59019），`HitModifier` 缺第 1 档（#59016）。

### 3.1 速度：`InfAndCanonSpeedModifier`（4/8，1.0/1.0/0.5/0.5）

- **含义**：与基础移动速度相乘的倍率。1.0=不减，0.5=半速。是乘数，不是“−50% 的加法字段”。
- **谁受影响**：字段名把 **Inf 与 Canon** 放在一起。NDF 的队形类别里确有独立的 `CanonAT`（`TFormationConstantes #3.OrdreCategory = [Char, Infanterie, CanonAT, Reco, DCA, Artillerie, …]`），所以“Canon”较可能指拖曳/反坦克炮一类，与步兵同属慢速（因此共用一个速度倍率）；**没有引擎/社区枚举证明这个归类**。
- **典型值**：标准套 25–50% 仍 1.0（无速度惩罚），**50% 以上才 0.5**。#81090–#81093 完全不写该字段。
- **改法/实验**：旧 D10 用 `Unit_CHI_85_Riflemen`（#18880，Common #47434，Maxspeed 1560→30 km/h）把 #59018 的 0.5 改 0.05，压到 50–75% 看它是否几乎不动。注意它**不会**改载具/炮兵速度（本类没有这类字段）。

### 3.2 散布三列：`InfAndCanonDispersionMultiplier` / `VehiculeDispersionMultiplier` / `ArtilleryDispersionMultiplier`（8/8）

- **含义**：被压制单位武器的散布倍率，**>1 表示更散、精度变差**。标准档分别把步兵+炮 / 载具 / 炮兵从 1.0 抬到 **2.5 / 2.5 / 3.0**；炮兵在 50–75% 就达到 3.0 且顶档不变。
- **典型值**：见上表。标准套与精简套的差别很大：精简套 `Vehicule` 的 25–50% 档是 1.0（不惩罚），`Artillery` 与标准套相同，`InfAndCanon` 顶档却回到 1.0。
- **与手册的呼应**：2016 Values Manual 的 “Morale Malus to Dispersion” 一栏写着 **Unknown**；本表现成的 3 组倍率就是那一栏的数据来源（推断，非文档明说）。
- **落点未知**：乘 `AngleDispersion` 还是 `DispersionAtMinRange`/`DispersionAtMaxRange`，或按武器类型选；是否与老兵 `DispersionMultiplier` 叠乘；`CorrectedShotDispersionMultiplier` 是否也在其中——都未验证（SUP-08）。
- **改法**：倍率写法；2.5=×2.5，不是 +2.5。<1 会变准（未测，不建议）。精简套的非单调值（#81093 Inf=1.0）可能是有意或历史值，要改先 clone。

### 3.3 射速三列：`InfFiringRateMultiplier` / `CanonFiringRateMultiplier` / `VehiculeFiringRateMultiplier`（4/4/3 of 8）

- **含义**：WGRD Mod Toolkit 的说明（按语义重述）：`InfFiringRateMultiplier`、`CanonFiringRateMultiplier`、`VehiculeFiringRateMultiplier` 是所对应武器类别的射速倍率系数。 公式 `firingDelay = baseDelay / (suppressionFiringFactor * damageFiringFactor)`。所以倍率**不是**卡面 RPM，而是延迟的除数：
  - 0.83 → 延迟 ×1.205（射速 83%）
  - 0.66 → 延迟 ×1.515（射速 66%）
  - 0.625 → 延迟 ×1.6（射速 62.5%）
  - 0.5 → 延迟 ×2（射速 50%）
  - 0.33 → 延迟 ×3.03（射速 33%）
- **典型值**：Inf 与 Vehicule 完全同值（1.0 / 0.83 / 0.625 / 0.33）；Canon 更低且更早在 #59018 到 0.5，#59019 **属性缺失**。
- **缺口**：#59019 只有 8 个属性，`CanonFiringRateMultiplier` 未写。若引擎缺省=1.0，则 ≥75% 压制时 **Canon 类武器射速反而恢复**（从 50% 回到 100%）；若缺省=0，则停火；若是“沿用上档/最近值”，则仍 0.5。**没有数据能区分**，这是本类第一个要实测的点（SUP-03）。
- **类别未定**：坦克主炮、并列机枪、机炮、导弹、舰炮各归 Inf/Canon/Vehicule 哪一列，Toolkit 也没有枚举。SUP-02 用互异倍率去测。
- **哪一段延迟**：`TempsEntreDeuxTirs`（齐射内）还是 `TempsEntreDeuxSalves`（装填/轮间隔）或两者都乘，未知；`firingDelay` 在 Toolkit 里是单数。

### 3.4 `HitModifier`（3/8，−0.05 / −0.15 / −0.30）

- **出现位置**：只有 #59017、#59018、#59019；#59016 没有（预期=0）。精简套 4 个对象都没有。
- **含义**：按命名与数值，读作“命中概率的直接加性修正”：−0.05 = −5 个百分点、−0.15 = −15、−0.30 = −30（**是否加性未实测**，若为乘性则是 ×0.95/×0.85/×0.70）。例：T-34 主炮基础 40%（`#94387`）在 ≥75% 压制下 −0.30 → 约 10%（假设加性合成），若把 −0.30 改成 −0.90 就会撞上 `MinimalHitProbability=0.05` 的下限（这是 D9 设计的陷阱）。
- **≠ 手册的士气命中**：2016 Values Manual 的 Worried/Shaken/Panicked 是 **−20% / −40% / −60%**（不同数值、不同写法）。两者是否同时叠加、谁取代谁、是否一个描述旧版一个描述新版，资料没有说明。**不要用手册数字代替本字段**（§7）。
- **改法**：写负数（`-0.3`），不要写 `0.3` 或 `-30`；测试时用高基础命中武器，或对比 0.0 与 −0.30。

### 3.5 `InfDamagesMultiplier`（4/8，恒 1.0）

- **含义**：步兵伤害倍率。从“这是受压制方自己的减益包”的位置看，最可能乘“被压制步兵打出的伤害”；但也可能是“步兵受到的伤害”。**方向未证实**。
- **典型值**：4 个标准对象全 1.0，精简套未写 → 原版**没有**任何压制减伤样例；属于“有入口、无样例”的改装位。
- **改法**：clone 后再设（0.5=伤害减半）；要测就做 SUP-07（分别看被压方打出 vs 承受的伤害）。是否只乘物理伤害、是否连压制伤害一起乘未知。

---

## 4. 引用、共享与覆盖（本轮重算）

### 4.1 引用图

```text
TUniteAuSolDescriptor (2,204) ────────────────────────────────┐
TUniteDescriptor (2,641 中 55 个有 Damage：23 FOB + 32 反舰弹) ─┤
   → TModuleSelector.Default (209 个 selector)                 │
      → TModernWarfareDamageModuleDescriptor (209)             │
         → CommonDamageDescriptor (209 条 → 152 个 Common)      │
            → TModernWarfareCommonDamageDescriptor (152)       │
                 ├ PaliersSuppressDamages [0.0,0.25,0.5,0.75] (152/152 相同)
                 └ SuppressDamagesEffects [4 项] (152/152)
                       ├─[0]→ TSuppressDamagesEffects  (150× #59016 | 2× #81090)
                       ├─[1]→ ...                       (150× #59017 | 2× #81091)
                       ├─[2]→ ...                       (150× #59018 | 2× #81092)
                       └─[3]→ ...                       (150× #59019 | 2× #81093)
```

**入边精确计数（全库 126,019 个对象反查）：**

| 目标 | 直接入边 | 来源类 / 字段 | 列表下标 | 不同来源对象 |
|---|---:|---|---:|---:|
| #59016 | 150 | `TModernWarfareCommonDamageDescriptor.SuppressDamagesEffects` | 0（150 次） | 150 |
| #59017 | 150 | 同上 | 1（150 次） | 150 |
| #59018 | 150 | 同上 | 2（150 次） | 150 |
| #59019 | 150 | 同上 | 3（150 次） | 150 |
| #81090 | 2 | 同上 | 0（2 次） | 2（#58906、#111318） |
| #81091 | 2 | 同上 | 1（2 次） | 2 |
| #81092 | 2 | 同上 | 2（2 次） | 2 |
| #81093 | 2 | 同上 | 3（2 次） | 2 |
| **合计** | **608**（152×4） | 只有这一个类/字段 | — | — |

- 出边：8 个对象都是 0（9 个标量全是 Float32，无 ObjectReference）。
- 152/152 个 Common 的 `PaliersSuppressDamages` = Float32 `[0.0,0.25,0.5,0.75]`，`SuppressDamagesEffects` 长度都是 4；只有两种列表：`[59016,59017,59018,59019]`×150、`[81090,81091,81092,81093]`×2。
- 209 个 Damage 模块都有 `CommonDamageDescriptor` → 152 个不同 Common（每 Common 被 1–8 个模块引用，共 209 条）；**没有悬空/未用 Common**。

### 4.2 “4 个在用”还是“8 个在用”？——两个口径

| 口径 | 宿主 | selector | Damage 模块 | 可达 Common | 可达效果对象 |
|---|---:|---:|---:|---|---|
| 只数 `TUniteAuSolDescriptor` | 2,204 | 205 | 205 | 150 | #59016–#59019（4 个） |
| 追加 `TUniteDescriptor` 中有 Damage 的 | 55（23 FOB + 32 反舰弹） | 4 | 4 | +2（#58906、#111318） | #81090–#81093（4 个） |
| **全库** | **2,259** | **209** | **209** | **152 / 152** | **8 / 8** |

- 全库 2,641 个 `TUniteDescriptor` 中只有 55 个有 `Damage` 槽：23 个 `Building_FOB_*`（#20835–#20857）与 32 个反舰导弹（`Missile_*`）。
- **#58906**（9 属性，缺 `MaxSuppressionDamages`/`TestMoralRollRule`）→ 唯一 Damage 模块 `#47204` → selector `#34309` → 23 个 FOB；其 `SuppressDamagesEffects=[81090,81091,81092,81093]`。
- **#111318**（9 属性，同样缺那两项）→ 3 个 Damage 模块 `#108789`（30 台）/ `#109238`（1 台：Missile_S35_Sol）/ `#109370`（1 台：Missile_P120_Malakhit）→ selectors `#103421`/`#105498`/`#106182` → 32 个反舰导弹；列表也是 `[81090..81093]`。
- 旧 `02-defense.md` 的“4 个在用、4 个未用”只对第一行口径成立。**不要再叫 #81090–#81093 或 #58906/#111318 “未用对象”。**

### 4.3 容量与阈值（决定何时进档）

`MaxSuppressionDamages` 在 150 个标准 Common 上：**800×145、1000×2、2000×2、4000×1**；另 2 个（#58906/#111318）缺失。6 个 `TModernWarfareExperienceLevelDescriptor` 的 `MaxSuppressionDamagesMultiplier` 全是 1.0 → 有效容量 = 该字段。

| MaxSuppressionDamages | Common 数 | 例子 | 4 个阈值（×[0,.25,.5,.75]） |
|---:|---:|---|---|
| 800 | 145 | T-34 #47511 | 0 / 200 / 400 / 600 |
| 1000 | 2 | #55313、#55391 | 0 / 250 / 500 / 750 |
| 2000 | 2 | #55284、#55322（舰船） | 0 / 500 / 1000 / 1500 |
| 4000 | 1 | #55357 | 0 / 1000 / 2000 / 3000 |
| 缺失 | 2 | #58906、#111318 | 未知（fallback 未测） |

- T-34 的 Common #47511：`MaxSuppressionDamages=800`、`StunDamagesToGetStunned=300`、`StunDamagesRegen=5`；这些是“从受击到被压制/晕”的相邻参数，不属于本类字段。
- 2016 手册说压制上限 800、护甲与压制无关；WGRD 数据里 5 个船用 Common 把容量设到 1000–4000，说明“上限 800”只是多数值。

### 4.4 T-34 与共享

- #47511 被 **2 个 Damage 模块、33 台 AuSol** 使用：#34656 = 28 台、#34677 = 5 台（AMX13_VTT、AMX_10_P、AMX_PRI_NL、BMP1D、BTR90_URSS）；33 台全部是地面载具。
- 共享热度（按 AuSol 单位数）与 TPhysicalDamagesEffects 相同的一批：最多的 Common 是 #47434（372，全步兵 move1）、#56854（273，飞机为主）、#47463（241）、#55621（226，空中混合）、#47365（220）、#47331（111）、#47751（83）、#48058（82）；#47511 33 台。62 个 Common 只服务 1 台。
- 2,204 个 AuSol 的 `UnitMovingType` 分布：1=372（步兵）、2=49、3=293、5=516、6=541（飞机+直升机）、7=143、8=258、9=32（舰船）；加上 55 个无该字段的 TUniteDescriptor = 2,259。**所有兵种共用同标准 4 件**，但各兵种到底吃哪列未知。

---

## 5. 拼装：怎么用 / 怎么改

### 5.1 标准流程：改某档某字段（默认项目 `data/editor/project.json`）

> ⚠ **共享对象必须整链克隆**：`clone-module` 只浅拷贝对象自身属性，被引用对象仍共享（core/unit_model.py:95-102）。克隆 Common 不会克隆 4 个效果；克隆效果也不会自动进 Common 的列表。两处都改才算数。

以“第 4 档 #59019 的 `HitModifier` −0.30→−0.90”为例（编号与 JSON `how_to_use` 一致）：

```powershell
# 0) 克隆单位（只复制单位对象自身；模块仍共享）
python core\unit_editor.py new-unit Unit_PE_SUP --clone Unit_T34_85M

# 1) 克隆第 4 档效果对象并改字段
python core\unit_editor.py clone-module tsuppressdamageseffects_59019 --id g_sup_fx
python core\unit_editor.py set g_sup_fx HitModifier -0.9

# 2) 克隆 Common，并把 SuppressDamagesEffects 换成 4 项新列表（不能只有 1 项）
python core\unit_editor.py clone-module tmodernwarfarecommondamagedescriptor_47511 --id g_sup_common
python core\unit_editor.py set g_sup_common SuppressDamagesEffects refs:tsuppressdamageseffects_59016,tsuppressdamageseffects_59017,tsuppressdamageseffects_59018,g_sup_fx

# 3) 克隆 Damage 模块，把 Common 引用换到新 Common，再挂回新单位
python core\unit_editor.py clone-module tmodernwarfaredamagemoduledescriptor_34656 --id g_sup_dmg
python core\unit_editor.py set g_sup_dmg CommonDamageDescriptor '@g_sup_common'
python core\unit_editor.py link Unit_PE_SUP DamageController g_sup_dmg

# 4) 校验
python core\unit_editor.py check
```

- `set ... '@g_sup_common'` 在 PowerShell 里必须带单引号（`@` 会被当数组展开）；`refs:a,b,c` 是无空格逗号列表。
- **本轮干跑**（只在 `%TEMP%` 项目副本上）：上述 9 条命令实跑成功，回读 `g_sup_fx.HitModifier=-0.9`、`g_sup_common.SuppressDamagesEffects=[tsuppressdamageseffects_59016, tsuppressdamageseffects_59017, tsuppressdamageseffects_59018, g_sup_fx]`、`g_sup_dmg.CommonDamageDescriptor=g_sup_common`、单位 Damage 槽 → `g_sup_dmg`；`check: errors: 0, warnings: 4`（4 条全是原版 GhostManager/Cadavre 的 Unset）。**只证明命令与引用链正确，不是游戏内验证。**
- 如果也想改第 2 档：再 clone `tsuppressdamageseffects_59018`，放列表第 3 位；4 项的顺序必须是 `[0]=#59016 或副本、[1]=#59017 或副本、[2]=#59018 或副本、[3]=#59019 或副本`。
- `check` 的预期：errors 必须 0；warnings 4 是原版本来就有的每单位 2 条 Unset（共 2 单位）。

### 5.2 只改阈值 / 容量（不改效果）

- clone Common 后改 `PaliersSuppressDamages`：例 `set g_common PaliersSuppressDamages nums:0.0,0.05,0.10,0.15`（或 `json:[0.0,0.05,0.10,0.15]`）；再按 §5.1 把 Common 接回 Damage。必须**升序、与效果列表等长（4）**；原版只有 `[0,.25,.5,.75]` 一个样例，换长度/乱序的容错未知。
- 阈值是比例（0–1），不是压制绝对值：T-34 的 0.25/0.5/0.75 对应 200/400/600；0.05→40。要单位更易被压制就改小阈值或改小 `MaxSuppressionDamages`（容量）。要调容量也 clone Common。
- 不能把 `PaliersSuppressDamages` 写进本类：本类没有这个属性（严格 schema）。

### 5.3 只改射速 / 散布 / 速度

- 射速：先按 SUP-02 判清武器类别；再把对应列从原值改成目标倍率。`Inf` 与 `Vehicule` 原版同值但列不同；`Canon` 顶档缺失，要显式写（0.5 或 0.33 等）。
- 散布：三列分别对应 Inf+Canon / Vehicule / Artillery；倍率 >1 变差。**想“更准”不建议写 <1**（无原版样例）。
- 速度：`InfAndCanonSpeedModifier` 只在 50%+ 压制档变 0.5；若想 25–50% 就减速，clone #59017 后把它从 1.0 改小。载具速度不归本类管（走 TPhysicalDamagesEffects）。
- `InfDamagesMultiplier`：原版恒 1.0；要试就 clone，先做方向测试。

### 5.4 拼装检查表

- [ ] 效果对象 clone 了吗？Common clone 了吗？Damage 模块 clone 了吗？（三者缺一不可，除非你就是要全库改）
- [ ] `SuppressDamagesEffects` 仍是 **4 项**、顺序 `[0]=#59016类、[1]=#59017类、[2]=#59018类、[3]=#59019类` 对？没有只写 1 项或错位？
- [ ] 新 Damage 的 `CommonDamageDescriptor` 指向新 Common，并且 `link <单位> DamageController <新Damage>` 了？（selector 的 ControllerName 是 `DamageController`，不是 `CommonDamageDescriptor`）
- [ ] 数值是乘数/修正：1.0 不变；0.33 是 33% 射速；2.5 是散布 ×2.5；HitModifier 写负数（−0.3）。
- [ ] 没有写出 `Vehicle*`、`Infantry*` 之类未声明字段？（Vehicule / InfAndCanon / Canon 是原拼写）
- [ ] 改的是目标档的副本；原档对象还在列表原位（没把整个列表换成 1 个 ref）？
- [ ] 没有把精简套 #81090–#81093 塞进普通单位的 Common？普通单位用标准 4 件套。
- [ ] `python core\unit_editor.py check` errors = 0？
- [ ] 要测的档位能实际打到：默认 800 的 T-34 阈值 200/400/600 压制值（边界待 SUP-01）。

---

## 6. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

> 子 Agent 不启动游戏。D9/D10 沿用旧浅层 `02-defense.md` 编号（补了下限陷阱/具体单位）；SUP-01…08 为本轮新增。完整文字见 JSON `tests[]`。

| ID | 改动（clone 链） | 观测 | 预期 / 判定 |
|---|---|---|---|
| **D9** | T-34；clone #47511→g_c、#59019→g_fx；`g_fx.HitModifier −0.30→−0.90`；g_c 列表第 4 项→g_fx；clone #34656→g_d、Common=@g_c、link 回。另做 `HitModifier=0.0` 与未改克隆。 | 压到 ≥75%（≥600/800）后打固定靶，同距离 30–50 发命中比例；压满前也记一组 | 若加性：基础 .40 时 −.30≈.10、−.90 贴 .05 下限；0.0 不减；解除后恢复。−.90 与 −.30 无差 → 下限/无效。建议用基础 .6+ 武器复测 |
| **D10** | Unit_CHI_85_Riflemen #18880（Common #47434，30 km/h）；clone #47434 与 #59018；`InfAndCanonSpeedModifier 0.5→0.05`；clone 其 Damage #34567 换 Common 并 link | 压到 50–75%（400–600/800），测 100 m 直路通过时间；对照未改/未压/75%+ | 若乘速度：原 0.5≈15 km/h，改 0.05≈1.5 km/h（时间 ×20）；无效果 → 不作用于步兵或仅特定兵种 |
| **SUP-01** | clone #47511，把 3 档设可区分射速（g1=0.5、g2=0.25、g3=0.1），阈值试 [0,0.05,0.10,0.15]（800→40/80/120）；用单发压制量可控的武器推到阈值两侧 | 40±1 / 80±1 / 120±1 时的射击间隔 | 单档不叠加 → 120+ 是 0.1× 不是 0.5×0.25×0.1；边界含等号则 =40 即生效。若换档点不符 → 查容量/比例 |
| **SUP-02** | #59018 clone：散布列设 5 / 2 / 1.2，射速列设 0.8 / 0.4 / 0.2（Inf/Canon/Veh）；对步兵、T-34、牵引炮/高炮、M109 各自压到 50–75% | 哪类武器的散布/射速变了；T-34 主炮（10 s/发）vs 并列机枪 | 每类宿主只吃一列 → 得类别映射；特别判坦克主炮是 Canon 还是 Vehicule；全列都变 → 非互斥宿主池 |
| **SUP-03** | 只改 #59019 的 clone g_fx，Common 换第 4 项；测 (a) 原样缺 CanonFiringRateMultiplier、(b) 补 0.5、(c) 补 1.0；先在确认吃 Canon 的武器上测 #59018=0.5 基准，再 ≥75% | 主炮/炮类射击间隔、是否停火 | 原样恢复原速→缺省 1.0；仍 0.5→沿用上档；不开火→缺省≈0；补 0.5 与 (a) 不同→原版数据缺口 |
| **SUP-04** | #59018 clone 接 T-34；分轮删除 InfFiringRateMultiplier / VehiculeDispersionMultiplier / HitModifier，或设 0、设 2.0/10.0；另删 #59017 的 HitModifier（−0.05） | 压到 50–75% 的效果 vs 基线 | 删除后中性→缺省 1.0（HitModifier 0）；变 0/停火→默认 0；看是否 clamp |
| **SUP-05** | clone #47511：Paliers 改 [0,.05,.10,.15]（不改效果）；另 clone 一版 MaxSuppressionDamages 800→100；接 T-34 | 换档点是否变 40/80/120；或 25/50/75 | 若 Toolkit effectiveCapacity 公式成立则如左；不变→阈值/容量不来自这两个字段或有缓存 |
| **SUP-06** | 用火炮/航弹压 FOB（Building_FOB_FR #20841，Common #58906）与反舰弹（Missile_Kh35_Sol #94801，Common #111318）；再 clone #58906 把 #81091 VehiculeDispersionMultiplier 1.0→5.0；必要时给 g_c 补 MaxSuppressionDamages=800 与 TestMoralRollRule | 是否出现压制状态/减益；改了准不准 | 判断精简套是“活的专属效果”还是“只有引用没有作用”；两 Common 缺 MaxSuppressionDamages/TestMoralRollRule 的 fallback |
| **SUP-07** | clone #59018 给 Unit_CHI_85_Riflemen；`InfDamagesMultiplier 1.0→0.1`，压到 50–75%，测被压步兵对软目标每发伤害（5–10 发）；反向：未压步兵打被压目标 | 谁打谁的伤害变了 | 仅被压方输出降 10% → 输出倍率；对方打被压方变 → 承伤倍率；都不变 → 未接/仅某些弹种 |
| **SUP-08** | clone #59019，三散布列设 4 / 2 / 1.2；T-34 与 M109 压到 ≥75%，fire-pos 测散布半径 vs 无压基线；另在 #59018 档用 Veteran（经验 DispersionMultiplier 0.8）测叠乘 | 落点散布半径、是否 4×；经验是否叠乘 | 半径 ×4 → 直接乘 AngleDispersion/DispersionAt*；若部分弹药才变→看被乘的入口 |

---

## 7. 不确定 / 开放问题

1. **HitModifier 的数学**：加性百分点还是乘性？是直接加 `HitProbability` 还是命中掷骰修正？与目标尺寸、ECM、距离、老兵、士气（−20/−40/−60%）、`MinimalHitProbability` 下限的顺序？超过 1 或负值是否截断？第 0 档不写是否隐含 0？
2. **四类别映射**：Inf / Canon / Vehicule / Artillery 怎么落到武器/单位类型？坦克主炮、并列机枪、机炮、导弹、舰炮、飞机武器各归哪列？Canon 是否就是拖曳/反坦克炮（NDF 有 `CanonAT`），还是所有直射炮？InfAndCanon 共用同倍率说明什么？
3. **档位叠加与边界**：是“不超过比例的最高档、只取一个、不叠乘”吗？恰 25/50/75% 是否含等号？掉档是否立即回上一档、是否每帧刷新？
4. **缺省语义**：#59019 缺 CanonFiringRateMultiplier → 1.0（恢复原速）/ 0（停火）/ 沿用前档？#59016 缺 HitModifier 是否=0？精简套只有 3 个散布字段，其余 6 个是 1.0 还是 0？`Unset ≠ 0`（Toolkit）但引擎 fallback 未知。
5. **#59019 与精简套的异常**：为什么顶档缺 Canon 射速？为什么 #81093 的 InfAndCanon 散布回 1.0 而 Vehicule/Artillery 仍升？是专属设计还是旧数据残留？
6. **散布落点**：乘 `AngleDispersion` 还是 `DispersionAtMinRange`/`DispersionAtMaxRange`（或按武器选）？`CorrectedShotDispersionMultiplier` 是否也乘？经验层 `DispersionMultiplier` 是否叠乘？
7. **射速落点**：作用在 `TempsEntreDeuxTirs`（齐射内）、`TempsEntreDeuxSalves`（装填）、`TempsDeVisee`（瞄准）还是全部？影响 burst 长度吗？Toolkit 的 `firingDelay` 是单数。
8. **速度落点**：只乘 Maxspeed，还是加速度/转向/乘员步行速度也乘？载具/炮兵完全不受本类速度字段影响吗（本类无 Vehicule 速度字段）？
9. **InfDamagesMultiplier 方向与范围**：乘输出还是承伤？只乘物理伤害还是也乘压制/HE/AP？为什么恒 1.0？
10. **HitModifier 单位**：−0.30 = −30 个百分点还是 −30%？是士气命中修正的另一层，还是独立叠加？没有文档。
11. **阈值分母**：Toolkit 的 `effectiveCapacity = floor(MaxSuppressionDamages × MaxSuppressionDamagesMultiplier)` 在 WGRD 是否原样成立？现在 6 个经验等级的乘数全 1.0，无法用数据区分；缺该字段的 FOB/反舰弹 Common 用什么容量？
12. **精简套宿主是否有效**：23 FOB + 32 反舰弹的 Common 缺 `MaxSuppressionDamages`/`TestMoralRollRule`；它们会不会真的进压制档（结构在用 ≠ 玩法有效）？
13. **与 2016 手册士气数值的关系**：手册是 Worried −20% / Shaken −40% / Panicked −60% 命中、aim/reload +33/+100/+200%；本表是 HitModifier −5/−15/−30、射速 0.83/0.625/0.33。两套同时生效、不同版本，还是本表只是其中一层？没找到引擎说明。
14. **跨兵种**：2,204 个 AuSol 共用同一 4 件（含 372 步兵、541 飞机/直升机、32 舰），本类三列散布与三列射速对飞机/舰船/导弹是否同一套分类生效？5 个不同容量（800/1000/2000/4000）的 Common 仍引用相同 4 个对象，按比例换档是否都成立？

---

## 8. 证据与来源

### 8.1 本轮重算（只读 `data/ndf/everything.ndfbin`；126,019 对象 / 375 类）

- **计数**：`TSuppressDamagesEffects` = 8 个对象，声明 9 个属性（全 Float32）；逐字段填充 4/8、8/8、4/8、4/8、3/8、4/8、8/8、8/8、3/8；8 个对象均无 debug 名，出边 0。与 `schema_reference.json` 的 objects=8 / 9 props 一致；`UNIT_SCHEMA.md` L412 的 8 | 9 一致。
- **原值矩阵**：见 §1.1 与 §1.2（逐属性 dump；已二次核对 #59019 的字段集合 = 8 个，含 `InfAndCanonSpeedModifier`，缺 `CanonFiringRateMultiplier`）。
- **入边**：608 条，全部来自 `TModernWarfareCommonDamageDescriptor.SuppressDamagesEffects`；下标 0/1/2/3 各 150 条（标准）与 2 条（精简），无其它类/字段入边。
- **共同结构**：152/152 个 Common `PaliersSuppressDamages` = `[0.0,0.25,0.5,0.75]`；列表长度 152/152 = 4；只有两种组合（150 / 2）；152/152 个 Common 都有宿主。
- **可达性**：209 个 Damage 模块 → 152 Common（209 条）；2,204 个 AuSol → 205 selector → 205 模块 → 150 Common；55 个 TUniteDescriptor → 4 selector → 4 模块 → 另 2 Common。并集 152/152、2,259 宿主。
- **容量**：800×145 / 1000×2 / 2000×2 / 4000×1 / 缺 2；6 个经验等级的 MaxSuppressionDamagesMultiplier 全 1.0。T-34 #47511=800，`StunDamagesToGetStunned=300`、`StunDamagesRegen=5`。
- **T-34 链**：见 §1；#47511 被 #34656（28 台）与 #34677（5 台）共 2 模块 / 33 台引用；与本轮同 Common 的重算一致。
- **干跑**：§5.1 命令在 `%TEMP%` 项目副本上实跑成功（回读列表/字段/引用正确；`check` errors 0、warnings 4）。**仅证明拼装命令/引用改写正确，不是游戏内验证。**

复算入口：`python core\ndf_explore.py class-objs TSuppressDamagesEffects --limit 10`、`python core\ndf_explore.py object Unit_T34_85M --depth 1`、以及对 `E.Model()` 全对象递归遍历 ObjectReference（本轮用 `%TEMP%` 只读脚本完成，未写入工作区）。

### 8.2 文档 / 社区来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）。
- `data/reports/schema_reference.json` › `TSuppressDamagesEffects`、`TModernWarfareCommonDamageDescriptor`。
- `docs/modules/02-defense.md` › `TSuppressDamagesEffects`（L96–102，旧浅层 4/8 口径已纠正）、`TModernWarfareCommonDamageDescriptor`（L66–68）。
- `docs/modules/deep/TModernWarfareCommonDamageDescriptor.json` / `.md`（L61、L96–105、L199、L218；清单、152/152 口径）；`docs/modules/deep/TModernWarfareDamageModuleDescriptor.md`（T-34 链、209 模块/2,259 宿主）；`docs/modules/deep/TPhysicalDamagesEffects.md` / `.json`（掉血档对照、D8 类别问题、共享/缺省写法）。
- `docs/UNIT_SCHEMA.md` L323、L412；`docs/UNIT_AUTHORING_GUIDE.md` L316–339（伤害/护甲层级）、L455–475（clone-module/set/link）、L499–519（check）；`docs/NDF_DATA_GRAMMAR.md` §1.3、§4.2；`docs/modules/00-overview.md` L54。
- [WGRD Mod Toolkit › Unit parameters](https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/units/)（本地镜像 `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`）：L25–26 Damage bands；L52–75 Suppression/stun、`effectiveCapacity` 与 `firingDelay` 公式；`.../values-and-ownership.md` L30–34（Unset ≠ 0/False）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §5 L166–178（压制分级/分级特效）。
- [Wargame: Red Dragon Mechanics Manual（ResidentMario，2016 `.tex`）](https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.tex)：§9 Morale（Suppression 阈值表 0/200/400/600/800；Worried/Shaken/Panicked 命中 −20%/−40%/−60%；aim/reload +33%/+100%/+200%；“Morale Malus to Dispersion: Unknown”）；§10 Dispersion。
- [wargame-data README](https://github.com/ResidentMario/wargame-data)：`SuppressionCeiling — Usually 800`。
- [Eugen 官方 Morale 页](http://www.wargame-rd.com/en/rd-gameplay-morale.html)：Calm / Worried / Panic / Rout 的定性描述（降低瞄准/射速/精度；未给具体数值）。
- [Steam › 200-Page Guide to Wargame: Red Dragon](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292)：士气降低 aim time/accuracy；步兵 lower morale 吃速度惩罚。
- [WARNO-DATA › In-Depth Guide](https://github-wiki-see.page/m/dreamfarer/WARNO-DATA/wiki/In-Depth-Guide)：同类系统的“每压制档带 HitRollModifier / EffectsPacks”概念（**仅类比，非 WGRD 证据**）。
- `archive/shelved/bigmek_data/schema/component_audit.json` / `class_schema_all.json`（8 objects、9 props、逐字段计数；zh_label 仅直译，不作语义依据）。
- 搜索过但未找到专门拆解：`web_search` 关键词 `TSuppressDamagesEffects`、`PaliersSuppressDamages`、`SuppressDamagesEffects`、`InfAndCanonSpeedModifier`、`InfAndCanonDispersionMultiplier`、`VehiculeDispersionMultiplier`、`ArtilleryDispersionMultiplier`、`HitModifier`、`CanonFiringRateMultiplier`、`WGRD suppression dispersion firing rate`；GitHub code search 401、grep.app 429、Sourcegraph 403。

---

## 附录 A：精简套 #81090–#81093 的 55 个宿主（全库口径）

**23 个 FOB（`#58906` → `#47204` → selector `#34309`）**：Building_FOB_ANZ、Building_FOB_CAN、Building_FOB_CHINE、Building_FOB_CZ、Building_FOB_DK、Building_FOB_FIN、Building_FOB_FR、Building_FOB_HOL、Building_FOB_ISR、Building_FOB_ITA、Building_FOB_JAP、Building_FOB_NK、Building_FOB_NOR、Building_FOB_OTAN、Building_FOB_POL、Building_FOB_RDA、Building_FOB_RFA、Building_FOB_ROK、Building_FOB_SA、Building_FOB_SWE、Building_FOB_UK、Building_FOB_Varsovie、Building_FOB_YUG。

**32 个反舰导弹（`#111318` → `#108789` 30 台 / `#109238` 1 台 / `#109370` 1 台）**：Missile_Kh35_Sol、Missile_AM39_Exocet_Sol、Missile_Harpoon_Sol_x4、Missile_P15_Termit_Sol、Missile_Harpoon_Sol_x6、Missile_RGM84_Harpoon、Missile_P15_Termit、Missile_RGM84_Harpoon_salvex4、Missile_MM40_Exocet_block2、Missile_P270_Moskit、Missile_C802_Yingji_82、Missile_HaiYing_1J、Missile_MM40_Exocet、Missile_AM39_Exocet_Puma、Missile_AS15TT、Missile_Kh35、Missile_Sea_Skua、Missile_AGM119_Penguin_SeaHawk、Missile_C701R、Missile_YJ1、Missile_AGM84_Harpoon、Missile_AS34_Kormoran、Missile_YJ82K、Missile_Kh31A、Missile_YJ8、Missile_P270_3M80、Missile_AM39_Exocet、Missile_Sea_Eagle、Missile_AGM119_Penguin、Missile_AS34_Kormoran_2、Missile_S35_Sol、Missile_P120_Malakhit。

> 这 55 个宿主就是“#81090–#81093 在用”的全部证据；两个 Common 都缺 MaxSuppressionDamages/TestMoralRollRule，所以“被引用”不等于“压制档一定在游戏里生效”。

## 附录 B：换算与基准（实读 + Toolkit 公式）

| 量 | 原值 | 换算 / 说明 |
|---|---:|---|
| T-34 主炮装填 | `TempsEntreDeuxSalves=10.0` s（#87905/#87906，`NbTirParSalves=1`） | 若 0.5 → 20 s；若 0.33 → 30.3 s（按 `baseDelay / factor`） |
| 并列机枪 | `TempsEntreDeuxTirs=0.8`、`TempsEntreDeuxSalves=2.0`、`NbTirParSalves=10`（#81197） | 射速倍率作用在哪个间隔未知（SUP-02/07） |
| 主炮基础命中 | `HitProbability=0.40`（#94387，AP #87905 与 HE #87906 共用） | 加性 −0.30 → .10；−0.90 会被 .05 下限截断（D9） |
| 老兵经验层散布 | `DispersionMultiplier`：Bleu 1.0、Regular 0.9、Veteran 0.8、Crack 0.7、Elite 0.6（`TModernWarfareExperienceLevelDescriptor`） | 是否与压制散布倍率叠乘未知 |
| MaxSuppressionDamagesMultiplier | 6 个经验等级全 1.0 | 有效容量 = MaxSuppressionDamages |
| 射速倍率 → 延迟 | 0.83→×1.20；0.66→×1.52；0.625→×1.6；0.5→×2.0；0.33→×3.03 | `firingDelay = baseDelay / factor`（Toolkit） |
| 压制阈值（800） | 0 / 200 / 400 / 600 | `[0,.25,.5,.75]×800`；状态 0 Fine / 200 Worried / 400 Shaken / 600 Panicked |
| 步兵样例的步速 | Unit_CHI_85_Riflemen `Maxspeed=1560`（÷52=30 km/h） | #59018 的 0.5 → 15 km/h；D10 改 0.05 → 1.5 km/h（推演） |
