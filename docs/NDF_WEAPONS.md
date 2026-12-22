# NDF 武器 / 弹药 / 单位 —— 字段对照与标定记录

> 目标：把"游戏卡片上那个数字到底来自哪个字段、什么单位"钉清楚，
> 明确区分**已验证**、**社区资料**、**未解**。
>
> 标定基准（全部对着游戏截图逐项核对）：
> - `Unit_T80` 兵工厂卡片（`exported/ui_ctrl_t80.png`）
>   → 2A46M：2275 m / 40% / 30% / 穿甲16 / 爆炸4 / 压制144 / 9 r/m；
>     NSVT：1050 m 地面 / 875 m 直升机 / 15% / 5% / 0.75 / 90 / 652 r/m
> - `Unit_Bell_205A`（AB.205 CMD）卡片（`exported/ui_v8u_t80uk.png` 同一张）
>   → 耐久 4 / 装甲 0-0-0-0 / 速度 220 公里/时
> - `Unit_CHI_85_Riflemen` vs `Unit_CHI_90_Marines`（Type-81 对比）

---

## 一、调用树（实测）

```
TUniteAuSolDescriptor                                   单位
 ├ Modules["WeaponManager"] -> TWeaponManagerModuleDescriptor
 │   ├ TurretDescriptorList[i] -> TTurretTwoAxisDescriptor        炮塔
 │   │   │  Tag / TagIndex / VitesseRotation / AngleRotationMin|MaxPitch
 │   │   └ MountedWeaponDescriptorList[j] -> TMountedWeaponDescriptor
 │   │       │  只有 3 个字段：Ammunition(引用) / EffectTag / TirEnMouvement
 │   │       └ Ammunition -> TAmmunition      ← **全部武器数值都在这里**
 │   │           └ HitRollRule -> TModernWarfareHitRollRule  ← 命中率/移动命中率
 │   ├ Salves[29]                 ← **按炮塔索引**：这个炮塔带几个基数的弹药
 │   └ SalvoIsMainSalvo[4]
 ├ Modules["Damage"] -> TModernWarfareDamageModuleDescriptor
 │   ├ MaxDamages                 ← **耐久值**
 │   └ CommonDamageDescriptor -> TModernWarfareCommonDamageDescriptor
 │       ├ BlindageProperties -> 4× TArmorDescriptor(BaseBlindage)  ← 装甲
 │       ├ MaxSuppressionDamages / StunDamagesToGetStunned
 │       └ PaliersSuppressDamages[4] / PaliersPhysicalDamages[3]
 ├ Modules["MouvementHandler"] -> TMouvementHandlerLandVehicleDescriptor
 │   └ Maxspeed / UnitMovingType / SpeedBonusOnRoad / TempsDemiTour …
 ├ Modules["ScannerConfiguration"] -> TScannerConfigurationDescriptor
 │   └ PorteeVision / DetectionTBA / OpticalStrength / OpticalStrengthAltitude
 ├ Modules["Visibility"] -> TVisibilityModuleDescriptor → UnitStealthBonus
 ├ Modules["Fuel"] -> TFuelModuleDescriptor → FuelCapacity / FuelMoveDuration
 ├ Modules["Experience"] -> TModernWarfareExperienceModuleDescriptor
 ├ Modules["TypeUnit"] -> TTypeUnitModuleDescriptor → MotherCountry / TypeUnitValue
 └ Modules["ApparenceModel"] -> TApparenceModelModuleDescriptor → 6 个 LOD 槽位
```

**没有独立的"武器数值对象"**：`TMountedWeaponDescriptor` 只是一条链接，
数值全在 `TAmmunition`。改"武器参数" = 改弹药（或它引用的 `HitRollRule`）。

`TAmmunition` 2092 个，被 2204 个单位通过 4986 个挂载点使用；
**786 个被 >1 个单位共用**（最多一个被 200 个单位共用）。

---

## 二、武器卡片字段（全部已验证）

| 卡片显示 | NDF 字段 | 换算 | 证据 |
|---|---|---|---|
| 射程·地面 | `PorteeMaximale` | **× 7/520 = 米** | 169000→**2275** ✓、78000→**1050** ✓ |
| 射程·直升机 | `PorteeMaximaleTBA` | 同上 | 65000→**875** ✓ |
| 射程·飞机 | `PorteeMaximaleHA` | 同上 | 社区资料：130000→1750 m |
| 射程·舰船 | `PorteeMaximaleBateaux` | 同上 | 同名模式 |
| 最小射程 | `PorteeMinimale` / `…TBA` / `…HA` / `…Bateaux` | 同上 | — |
| 准确度 | `HitRollRule.HitProbability` | ×100 = % | 0.40→**40%** ✓、0.15→**15%** ✓ |
| 稳定系统 | `HitRollRule.HitProbabilityWhileMoving` | ×100 = % | 0.30→**30%** ✓、0.05→**5%** ✓ |
| 爆炸威力 | `PhysicalDamages` | 直接 | 4 ✓、0.75 ✓ |
| 压制 | `SuppressDamages` | 直接 | 144 ✓、90 ✓ |
| **穿甲** | **`Arme`**（不是 `Puissance`！） | 见 §三 | 20→**16** ✓、50→**16**(HEAT) ✓ |
| **每轮弹数** | `NbTirParSalves` | 直接 | 28 ✓ / 10 ✓（**一次瞄准可攻击次数**，用户确认） |
| **总弹数** | `Salves[炮塔] × AffichageMunitionParSalve × NbrProjectilesSimultanes` | 乘法 | 1×28×1=**28** ✓、10×100×1=**1000** ✓ |
| 短装填 | `TempsEntreDeuxTirs` | 秒 | 6.6 / 0.8 |
| 长装填 | `TempsEntreDeuxSalves` | 秒 | 6.6 / 2.0 |
| 瞄准时间 | `TempsDeVisee` | 秒 | 1.0 / 1.4 |
| 散布 | `AngleDispersion` | 弧度？ | 0.005 / 0.01 |

**射程常数 `7/520`（≈0.0134615）**：用 169000→2275、78000→1050、65000→875
三个独立数字反解，三者都整除；社区资料也独立给出同一个常数
（["拿 52000/74.285…（520/7）就是游戏内的距离"](https://tieba.baidu.com/p/5304514963)）。

### 2.1 `Salves` 按炮塔索引（实测）

```
Unit_T80      Salves = [1, 10]      炮塔0(主炮)=1 基数，炮塔1(NSVT)=10 基数
Unit_2S19     Salves = [7, 11, 4]
```
`Salves` 固定 29 项，`-1` = 未使用。总弹数验证：T-80 主炮 1×28=28（卡片 28 ✓）、
NSVT 10×100=1000（卡片 1000 ✓）。**注意**：`Salves` 是每**炮塔**一个数，
同一炮塔上的多门武器共享它。

---

## 三、`Arme` —— 穿甲编码（社区资料 + 数据验证）

来源：[TK3600 的 Wargame 改派笔记](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)

```
Arme = 0          小口径（对 1 装甲 10% 伤害）
Arme = 1          重机枪（对 1 装甲 50% 伤害）
Arme = 3          HE（高爆，穿甲用 PhysicalDamages 算爆炸）
Arme = 5  … 34    动能弹(KE)，穿甲 = Arme - 4   → 1 … 30
Arme = 35 … 64    破甲弹(HEAT)，穿甲 = Arme - 34 → 1 … 30
                     （30 穿以上一律用 HEAT 编码）
HE 也可以是反舰穿甲
```

数据验证：

| 弹药 | `Arme` | 解码 | 卡片 |
|---|---|---|---|
| 2A46M AP (#88202) | 20 | 动能 **16** | 穿甲 **16** ✓ |
| 2A46M HE (#88203) | 3 | HE | 无穿甲行 ✓ |
| NSVT 12.7mm (#81260) | 1 | 重机枪 | 穿甲 N/A ✓ |
| 2S19 `Canon_AP_2A64_152mm_HEAT` | 50 | 破甲 **16** | — |
| Type-691 RPG | 54 | 破甲 **20** | — |
| 85 步枪 Type-81 | 无该字段 | 小口径 | 穿甲 N/A ✓ |

**`Puissance` 不是穿甲、也不是"威力"**：同一门炮 AP=250、HE=260，NSVT=16，步枪=10。
它更像内部强度编码，**改数值时不要动它**（改 `Arme` 才能改穿甲）。

---

## 四、单位属性卡片（全部已验证）

| 卡片显示 | NDF 位置 | 换算 | 证据 |
|---|---|---|---|
| 耐久值 | `Damage.MaxDamages` | 直接 | T-80 **10** ✓、AB.205 **4** ✓ |
| 装甲·前/侧/后/顶 | `Damage→Common→BlindageProperties→4×TArmorDescriptor.BaseBlindage` | **− 4** | T-80 17/12/7/7→**13/8/3/3** ✓；AB.205 4/4/4/4→**0/0/0/0** ✓ |
| 速度 | `MouvementHandler.Maxspeed` | **÷ 52** = 公里/时 | 3640→**70** ✓、11440→**220** ✓ |
| 移动类型 | `MouvementHandler.UnitMovingType` | 1 步行 3 轮式 5 履带 6 飞行 7 轮式两栖 8 履带两栖 9 舰船 | 社区资料 + T-80=5 履带 |
| 视野 | `ScannerConfiguration.PorteeVision` | × 7/520 = 米 | 260000→**3500 m** |
| 对空探测 | `ScannerConfiguration.DetectionTBA` | × 7/520 = 米 | 364000→**4900 m** |
| 光学强度 | `ScannerConfiguration.OpticalStrength` | 卡片显示的是**文字等级**（如"标佳"），数值到文字的映射未解 | T-80=60、AB.205=60 |
| 隐蔽 | `Visibility.UnitStealthBonus` | 越小越难被发现 | 坦克 1.0、步兵 2.0 |
| 压制上限 / 昏迷阈值 | `CommonDamageDescriptor.MaxSuppressionDamages` / `StunDamagesToGetStunned` | 直接 | 800 / 300 |
| 油箱 / 续航 | `Fuel.FuelCapacity` / `FuelMoveDuration` | 升 / 秒 | 2040 / 500 |
| 价格（5 档老兵等级） | 单位本体 `ProductionPrice[5]` | 直接 | T-80 **65**/110/110/110/110（卡片显示 65 ✓） |
| 可出击数（5 档） | 单位本体 `MaxDeployableAmount[5]` | 直接 | T-80 0/12/8/0/0 |
| 卡组上限 | `MaxPacks` | 直接 | T-80 = 2 |
| 兵牌分类 | `Category` | 3 后勤 / 6 步兵 / 7 飞机 / 8 载具 / 9 坦克 / 10 侦察 / 11 直升机 / 12 海军 / 13 支援 | 社区资料 |
| 生产年份 | `ProductionYear` | 直接 | 1976 ✓ |
| 国家 | `TypeUnit.MotherCountry` | 字符串（不是数字索引！） | URSS ✓ |
| 经验 | `Experience.ExperienceGainBySecond` / `KillExperienceBonus` | 直接 | 0.1 / 2.5 |

**装甲 `−4` 是常数偏移**：两个差得很远的单位（全 0 的直升机、13/8/3/3 的坦克）
都严格差 4，所以 UI 显示 = `max(0, BaseBlindage - 4)`。

---

## 五、射速 / 扣弹 / "演出打多少发"（用户情报 + 数据核对）

### 5.1 卡片射速是**虚标**

红龙卡片上的 `r/m` 不是真实射速，只是数据里填的一个数。实测：

- 2A46M：`60 / 短装填(6.6s) = 9.09` → 卡片 **9 r/m** —— 恰好等于按短装填算
- NSVT：`60 / 0.8 = 75` → 卡片 **652 r/m** —— 差 8.7 倍，任何字段都凑不出来

编辑器里 `60/短装填` 只作为 `?` 推算值显示，并注明"卡片射速与真实射速无关"。
**要改真实射击节奏应该改 `TempsEntreDeuxTirs`（短装填）。**

### 5.2 扣弹 / "虚标"：实际弹数与卡片弹数是两个数

用户说明："机枪 1000 发弹，但每枪扣 10 发，攻击 10 次却扣 100 发"。
社区数据手册（[ResidentMario/wargame-data](https://github.com/ResidentMario/wargame-data)）写得更加直接：

> `DisplayedAmmunition` — 大口径武器的弹药数如实显示，
> **小口径武器在游戏里只按卡片数字的十分之一来模拟**；
> 真正的弹药数看 `ShotsPerSalvo` 和 `NumberOfSalvos`。

对照到 NDF 字段就是：

```
实际弹数   = NbTirParSalves × Salves × NbrProjectilesSimultanes
卡片弹数   = AffichageMunitionParSalve × Salves × NbrProjectilesSimultanes
放大倍数   = Affichage / NbTir
```

| 武器 | NbTir | Affichage | Salves | 实际弹数 | 卡片弹数 | 倍数 |
|---|---|---|---|---|---|---|
| 2A46M 主炮 | 28 | 28 | 1 | **28** | **28** | 1× |
| NSVT 机枪 | 10 | 100 | 10 | **100** | **1000** | **10×** |

**所以"机枪 1000 发"是卡片虚标，真实只有 100 发**，每次攻击（瞄准锁定后的一轮）
消耗 `NbTir`(10)... 或者说一轮打完 10 发、10 轮共 100 发。
全库 `Affichage/NbTir` 比值分布正好印证：**1.0 → 1374 个**（炮/单发）、
**10.0 → 424 个**（机枪/高射速）、7.5 → 90、20 → 18、6.67 → 15。

编辑器现在同时显示「实际弹数」和「卡片显示弹数」两个值。

### 5.3 演出（FX）打多少发：**没有"发数"字段**，是 FX 循环 + 节拍

查遍全库属性名，没有任何 `NbBullet`/`NbShot`/`Burst` 之类的"演出发数"字段。
实际控制演出的是一组 FX/动作对象：

| 字段 | 所在类 | 作用 | 实测 |
|---|---|---|---|
| `TFiringHappening.WaitBetweenShot` | `TFiringHappening`(161) | **两发特效之间的间隔** | NSVT 的 0.2 s；最快的 0.005 s |
| `TFiringHappening.WorldImpact` | 同上 | 弹着特效名 | NSVT = `'Mitrailleuse'`（机枪） |
| `TargetPositionPhysicalPropertyName` | 同上 | 绑定哪个炮塔 | `TargetPositionTurret2` ↔ 炮塔2（NSVT）✓ |
| `FlyingTimeAndHitPhysicalPropertyName` | 同上 | 飞行时间/命中绑定 | `FlyingTimeAndHit2` |
| `TAmmunition.TempsEntreDeuxFx` | 弹药 | FX 节拍（和上面同值） | NSVT 0.2 s、主炮 6.6 s |
| `TMountedWeaponDescriptor.TirContinu` | 挂载 | **连发标记**（1748 个 true） | 机枪/机炮 |
| `TMountedWeaponDescriptor.EffectTag` | 挂载 | 选哪套开火动作/FX | `weapon_effet_tag1..14`（+`_physic_fire_effect`） |
| `TTurretTwoAxisDescriptor.NbFX` | 炮塔 | 这个炮塔有几个**枪口/特效点** | 1（1683 个）、4（94）、12（6）、24（1…） |
| `TUniteBehaviourDescriptor.NbBullet` | 步兵行为 | 步兵班的**子弹起点数** = 班人数 | 全部 7 |
| `TUniteBehaviourDescriptor.TirEmptyFrames` / `GrenadeFXDelay` | 同上 | 空帧、手雷延迟 | 4 / 1.8 s |

**结论**：演出长度 = 开火动作持续时间 ÷ `WaitBetweenShot`，没有独立的"发数"参数。
所以"看上去打了很多发"是 FX 以 0.2 s 左右的节拍循环播放，
而游戏逻辑上一轮只记 10 次攻击、扣 100 发弹（见 §5.2）。
`EffectTag` 只决定用哪套动作，不决定数量。

---

## 五bis、其它已摸清的机制

### 运输

| 字段 | 类 | 含义 |
|---|---|---|
| `Categories` | `TTransportableModuleDescriptor` / `TTransporterModuleDescriptor` | 运载类别（谁能运谁），是**对象引用列表**不是数字 |
| `SuppressDamageRatioIfTransporterKilled` | Transportable | 运输车被击毁时乘员受压制比例（0.75） |
| `TransportListAvailableForSpawn` | Transportable | 出生时可选的运输工具列表 |
| `WreckUnloadPhysicalDamageBonus` / `…Suppress…` / `…Stun…` | Transporter | 运载单位死亡时对周围的影响（12 / 1 / 500） |
| `IsTransporter` | 单位本体 | 是不是运输工具 |

**注意**：卡片上的"800 L"是**加油量**（`FuelModuleDescriptor.FuelCapacity`），不是运输能力；
"300 公里"是 `FuelMoveDuration`（字段名叫 Duration 但实际是**公里数**，
AB.205 300、T-80 500 都与卡片一致）。

### 导弹/炸弹挂载（飞机、直升机）

```
TMissileCarriageModuleDescriptor -> Connoisseur -> TMissileCarriageConnoisseur
   ├ MeshDescriptor / PylonSet
   └ WeaponInfos[] -> TMissileCarriageWeaponInfo { WeaponIndex, MissileType, Count }
```
`Count` 就是某个武器槽挂几发导弹（编辑器已按"挂载 武器槽N = X 发"显示）。

### 直升机专用（移动描述符是 `TMouvementHandlerHelicopterDescriptor`）

`CyclicManoeuvrability`(机动) / `TorqueManoeuvrability` / `GFactorLimit` /
`UpwardSpeed`(爬升) / `LateralSpeed` / `Mass` / `RotorArea` / `MaxInclination`。

### 步兵班

`TUniteBehaviourDescriptor`：`NbBullet`(7) / `TirEmptyFrames`(4) / `GrenadeFXDelay`(1.8) /
`ProbaTireDeplacement` / `ProbaTirUp` / `ProbaTirDown`。
`TGroupeCombatModuleDescriptor`：`NbSoldatInGroupeCombat` / `GfxWeaponModels`（班内每个成员的武器外观）。

---

## 六、"同一个武器，数值为什么不一样" —— 已查清

用户观察到 `Unit_CHI_85_Riflemen` 和 `Unit_CHI_90_Marines` 游戏里都显示 **Type_81**，
但编辑器里一个是 `Arme_Type81_longue_portee`、一个是 `Arme_Type81_Elite_longue_portee`。
**两件事叠在一起：**

### 6.1 每把枪有"远/近两个弹道档案"

```
85 Riflemen (#18880)：
  #82683  Arme_Type81_longue_portee      Portee=39000 (525 m)   Arme 无  Hit=0.30 Move=0.15
  #82684  Arme_Type81_courte_portee      Portee=130   (1.8 m)   Arme 无  Hit=0.30 Move=0.15
  #82685  Type_691_RPG                   Portee=52000 (700 m)   Arme 54  Hit=0.40
  #82686  Arme_Type67_LMG_longue_portee  Portee=65000 (875 m)   Arme 无  Hit=0.20
```
`longue_portee` / `courte_portee` = 同一门枪的远/近档案，卡片只显示远的射程。
所以"一把枪"在数据里经常是 2 条弹药。

### 6.2 菁英变体是**另一条弹药记录**，不是运行时加成

```
85 Riflemen (#18880)  Arme_Type81_longue_portee        #82683  Hit=0.30 Move=0.15  补给4
90 Marines  (#18881)  Arme_Type81_Elite_longue_portee  #82691  Hit=0.45 Move=0.23  补给6
```
同样的显示名 "Type_81"，**准确度 30% vs 45%，稳定 15% vs 23%**。

查了 `TModernWarfareExperienceModuleDescriptor`（全库只有 2 个，字段仅
`ExperienceGainBySecond` / `KillExperienceBonus`）—— **没有"老兵等级 → 属性加成"的机制**。
结论：**菁英单位的额外属性是数据里就写好的独立弹药，不存在自动加成。**

---

## 七、未解项与已排除项

| 项 | 现状 | 结论 |
|---|---|---|
| `TGameplayArmeArmureContainer.Values` | 全库**只有 1 个**该对象（#112746），**没有任何对象引用它**（0 处）——引擎按类型取的单例。结构：`Values` = **65 行**（= `Arme` 0..64），**锯齿数组**：64 行是 30 列、第 62 行只有 25 列。行 1..36 的值随行号递增（20/22/24/26/38/50/52…），行 64 是 0.05~0.65 的小数（像倍率） | **结构定位完成，语义未定**。<br>已排除：①列不是"装甲等级"（`Arme=0` 与 `Arme=1` 在"装甲 1"列都是 0，与社区"10%/50% vs 1 装甲"矛盾）；②不是固定矩阵 —— `.text` 里**没有任何 `imul ..., 0x1e`**（乘 30），说明行是**变长列表**（`Values[i]` 各自独立），列不是统一维度。<br>下一步只能靠运行时实验（战斗里下断点看伤害计算怎么读这张表），静态没法再推 |
| `AngleDispersion` | **游戏卡片根本不显示散布**（卡片行只有 射程×3 / 准确度 / 稳定系统 / 穿甲 / 爆炸 / 压制 / 射速） | **已排除**：不做换算，只显示弧度原值 |
| `OpticalStrength` → 卡片文字 | 全库只有 **6 档**：40 / 60 / 80 / 120 / 170 / 220。社区手册说卡片上的 `Optics` 只会是 `Good / Very Good / Exceptional` 三种文字之一 | 阈值**未标定**，编辑器只显数值并标注 |
| `Level` | 与弹种强相关：动能→2、HE→3、破甲→1；同一武器只有 5 个家族不一致。社区笔记说它决定"开火动画" | **`Level` = 开火动画/音效档位，不是游戏数值** |
| 可出击数 `MaxDeployableAmount[5]` | 75 种不同元组。最常见 `(0,12,8,0,0)`×206、`(0,6,4,0,0)`×179、`(24,20,16,12,8)`×123（等差 4） | 顺序按社区手册：**新兵/训练/老兵/精锐/菁英**；很多单位只有中间两档有值 |

### 7.1 社区数据手册给的其它更正

- `MaxDeceleration`：导出值要 **×52** 才是真实值（再次印证 52 是引擎速度比例）
- `Fuel.FuelMoveDuration` = **Autonomy（满油可移动秒数）**，不是公里数
- `Visibility.UnitStealthBonus` 是**引擎内部倍率**，不是卡片上显示的隐蔽等级
- `ScannerConfiguration.PorteeVision/DetectionTBA` 是**探测半径**，需要 ×7/520 才是米
- `TMissileCarriageWeaponInfo.WeaponIndex / MissileType / Count` 对应挂载的导弹槽
- 单发武器 `NbrProjectilesSimultanes`(=ProjectilesPerShot) 一般是 1，多管武器才 >1

---

## 八、参考来源

- [TK3600 的 Wargame 改派笔记（Arme 编码、装甲、光学、速度、距离换算）](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)
- [百度贴吧：红龙修改教程（`520/7` 距离换算、补给模块 id）](https://tieba.baidu.com/p/5304514963)
- [百度贴吧：武器管理器 `Salves` 语义（"打完所有短装填算一轮"）](https://jump2.bdimg.com/p/7218891474?pn=2)
- [WARNO 数据字典（后继作品，字段名大量沿用）](https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)

---

## 附：炮塔/射界字段（2026-11-27 新发现，补全 TurretDescriptorList）

`TTurretTwoAxisDescriptor` 全字段（1874 个 mount）：
`NbFX / MountedWeaponDescriptorList / Tag / TagIndex / VitesseRotation / AngleRotationMax /
AngleRotationMaxPitch / AngleRotationMinPitch / AngleRotationBasePitch / AngleRotationBase /
UnitIdleManagerDescriptor / TargetPositionPhysicalPropertyName / FlyingTimeAndHitPhysicalPropertyName`

| 字段 | 含义 | 单位/取值 |
|---|---|---|
| `Tag` | 炮塔骨骼名 | `tourelle1..tourelle8`（对应骨架 `tourelle_01..08`） |
| `TagIndex` | 炮塔序号 | 1..8 |
| `VitesseRotation` | 水平转速 | 弧度/秒（0.524=30°/s，2.618=150°/s） |
| **`AngleRotationMax`** | **水平射界（关键字段，旧文档遗漏）** | 弧度；2π=360° 全周（1509 个），受限：180°(86)、220°(63)、315°(69)、**15°(54)**、80°(34)、90°(20)、120°(9)、45°(8)、60°(6)、5°(3) |
| `AngleRotationMaxPitch` / `AngleRotationMinPitch` | 俯仰上下限 | 弧度 |
| `AngleRotationBasePitch` | 俯仰基准 | 弧度 |
| `AngleRotationBase` | 多联装/多炮塔的基准方位（仅 135 个） | 弧度，如 270°/90°/315° |

其他炮塔类：
- `TTurretUnitDescriptor`（807 个）：**无 VitesseRotation**，用于导弹发射架等（MILAN 载车、Raketenjagdpanzer、BOV Raketas），只有 Tag/AngleRotationMax/俯仰；
- `TTurretInfanterieDescriptor`（744 个）：步兵武器，无 Tag/角度（步兵整体转身）；
- `TTurretBombardierDescriptor`（94 个）：炮兵间接射击。

**无炮塔/固定炮单位**：模型骨架里仍有 `tourelle_01` 骨骼（SU-100/Kanonenjagdpanzer/Strv103 实测都有），
射界由 `AngleRotationMax` 限制，目标出界时引擎转车体（`TUniteAuSolDescriptor.ManageUnitOrientation=True`，1832/2204）。
实例：SU-100 / Kanonenjagdpanzer / SU-122-54 / ASU-85 / Strv 103 = **15°**；FV102 Striker = **5°**；
Raketenjagdpanzer = 90°（无转速）；BM-21 等 = 180°；T-80/M1A2 主炮 = 360°。


---

## 九、编辑器展示约定（2026-12-01）

### 装甲
- 单位编辑器同时显示：
  - 内部 `BaseBlindage`
  - 游戏卡面装甲 = `max(0, BaseBlindage - 4)`
- `TBlindageProperties` 按 front/side/rear/top 展开四个 `TArmorDescriptor`。
- 组件页也有独立“装甲机制”表，避免用户把 1 甲和 5 甲混淆。

### 弹药
- `Arme` 以“穿甲编码”展示，不再叫“武器”：
  - 0 小口径；1 重机枪；3 HE；5–34 动能（穿甲=Arme−4）；35–64 破甲 HEAT（穿甲=Arme−34）。
- `PhysicalDamages` 展示为“爆炸威力（游戏内‘爆炸’）”。
- `Puissance` 明确标注“内部威力编码，勿当伤害改”。
- `ProjectileType`：
  - 未设置 = 普通直射弹；
  - 1 间接射击炮弹；2 手榴弹/抛掷物；3 爆炸/无飞行弹道；4 航空炸弹；5 制导导弹。
- 所有射程字段显示“原始值”并换算米：原始值×7/520。
- 制导导弹额外读出 `MissileDescriptor` 指向的导弹单位：
  - `TMouvementHandler_GuidedMissileDescriptor.Maxspeed / MaxAcceleration / AutoGyr / ChaosSpeed`
  - `MissileTimeBetweenCorrections`
  - 速度按 /52 估算 km/h，同时保留原始值。
- `FX_vitesse_de_depart` / `FX_frottement` 明确标注为 FX 参数，不是真实弹速。
- `TModernWarfareHitRollRule` 四项全部展示并换算百分比：
  - `HitProbability` 基础/静止命中率
  - `HitProbabilityWhileMoving` 移动命中率；独立判定，不是基础命中率乘法；
    若 > 基础命中率，游戏按 0 计算
  - `MinimalHitProbability` 最小命中概率
  - `MinimalCritProbability` 最小暴击概率
- 弹药 `Name` / `TypeName` / `TypeArme` / `Caliber` 的 `.dic` token 存在重名/错配，界面显示原始 token 并注明“以组件 label 为准”。

### 使用单位统计修正
- 计算“使用单位”时跳过 `UpgradeRequire` 等升级关系。
- 例：WZ-550 通过 `UpgradeRequire` 指向 BRDM-1 HJ-73，并不直接使用 `HJ73 BRDM1` 弹药；
  修正后该弹药使用单位只显示 BRDM-1 HJ-73。
