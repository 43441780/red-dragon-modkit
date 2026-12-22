# TAmmunition — 弹药表（深度档案）

> 类 `TAmmunition`（弹药描述符）· **2092 实例** · **62 个声明属性** · 状态 `needs_test`（静态深挖已完成；8 条运行时实验待 lead 统一通道）· 总体置信度：确定（结构与数值），逐字段另标“确定 / 强证据 / 推测 / 不确定”
> 数据：`data/ndf/everything.ndfbin`（原版 Build 131544）2026-12-21 只读重算；社区资料见 §14。
> 机读档案：`data/modules/deep/TAmmunition.json`（本文件是它的展开版；两边的数字同源）。

---

## 0. 核心结论（TL;DR）

1. **TAmmunition 是红龙唯一的“武器数值本体”。** 没有单独的 Weapon 类；单位 → 武器管理器 → 炮塔 → `TMountedWeaponDescriptor` → **Ammunition** → TAmmunition。挂载层只负责“接哪枚弹、哪个特效标签、哪个备弹池”。2092 个实例中只有 **1794 个被 4986 条挂载边用到**；**786 个被 ≥2 个单位共用**（最多 #81464 M2 Browning：200 个单位），所以“改武器”前必须克隆。
2. **穿甲 = `(Arme − 4)`（动能）或 `(Arme − 34)`（HEAT），再 × `PhysicalDamages`。** `Arme` 是弹种/档位编码，不是 AP 数字。T-34 的 AP 实际是 HEAT：`Arme 44` → 档位 10 × PD 1.0 = **AP 10**；HE `Arme 3`、PD 3.0；机枪 `Arme 1`、PD 0.75。反舰导弹的 PD 为 2–10，把档位放大到 AP 40–200。
3. **射速公式**（Toolkit，已用原版数据复算）：`显示 r/m = trunc(AffichageMunitionParSalve × 60 ÷ ((NbTirParSalves−1) × TempsEntreDeuxTirs + TempsEntreDeuxSalves))`。T-34 主炮 = 6 r/m；DShK/NSVT = 652 r/m。**NbTirParSalves 是实际发数；AffichageMunitionParSalve 是卡面显示/扣弹**（机枪 10 倍虚标；全库比值 10 的有 424 个）。
4. **射程单位：米 = 原值 × 7/520 = 原值 ÷ 74.285714。** 五套目标通道互相独立：地面 / 舰船 / 直升机(TBA) / 固定翼(HA) / 飞行中弹丸(Projectile)。**32 个反舰导弹只有对舰射程**；1878 个 `PorteeMaximale` 里 1722 个换算后是整数米；全库无 min>max。
5. **共享最重的是 `HitRollRule`**：2092 条边 → 107 个规则；#34433 被 266 个弹药用（242 个间瞄，85 个 DEPRECATED），T-34 AP/HE 共用 #94387（66 个弹药），MG #94136（21 个）。**只克隆弹药、不克隆 HitRollRule，命中率不会隔离。**
6. **只有 8 个字段 100% 填充**（DescriptorId、Name、TypeName、TypeArme、NbrProjectilesSimultanes、FX_vitesse_de_depart、HitRollRule、Level）。**未写 ≠ 0**：`PhysicalDamages` 缺 96 个，其中 92 个非 DEPRECATED = **75 个烟幕弹 + 17 个凝固汽油炸弹**；`SuppressDamages` 缺 128 个（烟幕/反舰/CIWS 等类别）。
7. **167 个 DEPRECATED 弹药**（Name/TypeName/TypeArme 都叫 DEPRECATED）**不被任何挂载使用**，只有 16 个被死亡爆炸/燃烧复用；它们有 2,000,000 级的脏值，**不能当模板**。另有 282 个完全无人引用（151 DEPRECATED + 131 非 DEPRECATED，ID 段 112747–115186）。
8. **特殊弹**：`IsSubAmmunition`（31 个，集束标签 **并且** 会走顶甲路径）、`EfficaciteSelonPortee`（299 个，AP 随距离衰减的开关，并非所有 KE 都带）、`AffecteParNombre`（315 个，小口径按人数变射速）、`TirReflexe`（2001 个，不是 CIWS 专用）、`Guidance`（115 个，0 不等于无制导）、`InterdireTirReflexe`（32 个全是 SSM 且同时 TirReflexe=True）等。

---

## 1. 作用、调用链与引用

### 1.1 它在全链的位置

```text
TUniteAuSolDescriptor  (Unit_T34_85M #19914)
 └ Modules["WeaponManager"] → TModuleSelector #28612
     └ Default → TWeaponManagerModuleDescriptor #41579
         ├ Salves = [38, 10, -1 × 27]   ← 备弹池（29 格）
         ├ TTurretTwoAxisDescriptor #53659 (tourelle1, TagIndex 1)
         │   ├ TMountedWeaponDescriptor #70663 → TAmmunition #87905  (AP/HEAT)
         │   └ TMountedWeaponDescriptor #70664 → TAmmunition #87906  (HE)
         └ TTurretTwoAxisDescriptor #53660 (tourelle2, TagIndex 2)
             └ TMountedWeaponDescriptor #70665 → TAmmunition #81197  (DShK)
                 └ HitRollRule → TModernWarfareHitRollRule (#94387 / #94136)
```

TAmmunition 的一等子引用只有 5 个属性：`HitRollRule`、`InterfaceWeaponTexture`、`FireDescriptor`、`MissileDescriptor`、`SmokeDescriptor`。其余 57 个属性都是数字/布尔/本地化 hash。

### 1.2 入边：谁引用 TAmmunition（全库 ObjectReference 扫描）

| 引用者.属性 | 边数 | 源对象数 | 不同弹药数 | 说明 |
|---|---:|---:|---:|---|
| `TMountedWeaponDescriptor.Ammunition` | 4986 | 4986 | 1794 | 唯一正常武器入口；每个挂载 1 条，无共享挂载 |
| `TUniteAuSolDescriptor.DeathExplosionAmmo` | 2202 | 2202 | 11 | 单位死亡爆炸；**11 个全是 DEPRECATED**；#20901 被 1220 个单位使用（T-34 也指向它） |
| `TFireModuleDescriptor.AmmunitionForBurn` | 10 | 10 | 6 | 燃烧用；5 个 DEPRECATED + #87670 M16 |

除此以外**没有别的类引用 TAmmunition**。合计 1810 个不同弹药被引用：

- 1794 个被挂载用（4986 条挂载边 → 1794 个不同弹药）；
- 另外 16 个只被死亡爆炸/燃烧引用（全部 DEPRECATED）；
- **282 个完全没人引用** = 2092 − 1810（151 DEPRECATED + 131 非 DEPRECATED，后者 ID 在 112747–115186）；
- **167 个 DEPRECATED 中 0 个被挂载使用**（`Name='DEPRECATED'` 且不被 TMountedWeaponDescriptor 引用，已复算）。

### 1.3 出边：TAmmunition 引用谁

| 属性 | 边数 | 不同目标 | 目标类 | 说明 |
|---|---:|---:|---|---|
| `HitRollRule` | 2092 | **107** | TModernWarfareHitRollRule | 全填；最热 #34433=266、#94181=87、#95273=70、#94270=68、#94387=66；14 个规则只被 1 个弹药引用，107 个全被用 |
| `InterfaceWeaponTexture` | 1925 | 1924 | TUIResourceTexture | 只有 #95914 被 2 个弹药共用（ATO-200 #83580 与 #115186） |
| `FireDescriptor` | 568 | 6 | TUniteDescriptor | #34434 Fire_Incendie 523、#100861 Fire_NapalmLourd 18、#94874 Fire_NapalmBuratino 13、#94570 Fire_NapalmLeger 11、#95915 Fire_Napalm 2、#115188 FireWithHighSpreadProba 1 |
| `MissileDescriptor` | 360 | 360 | TUniteDescriptor | 每个导弹弹指向独立实体的 TUniteDescriptor；32 个反舰实体带 flag57/109/InGeoDb/Damage（可拦截） |
| `SmokeDescriptor` | 75 | 9 | TUniteDescriptor | Smoke_Fumi*：#94451 21、#94132 9、#94220 9、#94377 9、#94234 8、#94209 7、#95156 7、#94363 4、#96847 1 |

### 1.4 共享、复用与孤儿（给出改前克隆的依据）

- 1794 个挂载用弹药中：**786 个被 ≥2 个单位共用**，**804 个被 ≥2 个挂载共用**；被 1 个单位用的 1008 个。
- 最热门：#81464 M2 Browning（MMG，12.7mm）**200 个单位 / 202 个挂载**；#81260 NSVT 60 个单位；#81197 DShK 46；#87905/#87906 各 5 个单位；#82834 47；#91538 41；#91462 40。
- T-34 的三份弹药**都不是私有**（AP/HE 各 5 单位，MG 46 单位）。
- 298 个弹药不被任何挂载使用：282 个完全无人引用，16 个只被 DeathExplosionAmmo/AmmunitionForBurn 引用。
- 131 个非 DEPRECATED 孤儿都是 112xxx/115186 的较老/较新小口径与炸弹等记录（如 #112747 AAT-52、#112758 AK-74、#112836 FAB 500…），**未实机验证过“拿孤儿当模板”**；稳妥模板仍是 T-34 系列。

---

## 2. T-34-85M 链上的具体弹药（AP / HE / MG）

单位 `Unit_T34_85M` **#19914** → selector **#28612** → manager **#41579**；`TurretDescriptorList=[#53659,#53660]`；`Salves=[38,10,-1×27]`，`SalvoIsMainSalvo=[F,F,F,F]`。

| 弹药 | id | 挂载 | 挂载特征 | 池 | 共享 |
|---|---:|---|---|---:|---|
| AP（实际 HEAT） | **#87905** | **#70663** | EffectTag `weapon_effet_tag1`，未写 SalvoStockIndex → 0 | Salves[0]=38（与 HE 共用） | 5 单位 / 5 挂载 |
| HE | **#87906** | **#70664** | EffectTag `weapon_effet_tag2`，未写 → 0 | Salves[0]=38（与 AP 共用） | 5 单位 / 5 挂载 |
| 重机枪 DShK | **#81197** | **#70665** | EffectTag `weapon_effet_tag3`，SalvoStockIndex=1、ForInterface=1、TirEnMouvement/TirContinu/AnimateOnlyOneSoldier=True | Salves[1]=10 | 46 单位 / 46 挂载 |

> AP 与 HE **共用索引 0 的 38 发备弹池**，所以卡面上两行各显示 38，但总只有 38 发。MG 池 1 是 10 个基数 × Affichage 100 = 卡面 1000 发（实际 NbTir 10 × 10 = 100 发，10 倍虚标）。

### 2.1 三份弹药的关键字段对比

| 字段 | AP #87905 | HE #87906 | MG #81197 |
|---|---|---|---|
| Arme | **44** → HEAT 档位 10 | **3** → HE | **1** → 重机枪 |
| PhysicalDamages | 1.0 | 3.0 | 0.75 |
| 显示 AP（推算） | **10** = 10×1.0 | — | — |
| SuppressDamages | 100 | 98 | 90 |
| RadiusSplashPhysicalDamages | 130 → 1.75m | 1664 → 22.4m | 260 → 3.5m |
| RadiusSplashSuppressDamages | 11050 → 148.75m | 5538 → 74.55m | 832 → 11.2m |
| RayonPinned | 2080 → 28m | 7800 → 105m | 260 → 3.5m |
| Puissance | 250 | 260 | 16 |
| NoiseDissimulationMalus | 1.85 | 1.85 | 1.254 |
| PorteeMaximale | 130000 → 1750m | 130000 → 1750m | 78000 → 1050m |
| PorteeMaximaleBateaux | 130000 → 1750m | 130000 → 1750m | 78000 → 1050m |
| PorteeMaximaleTBA | — | — | 65000 → 875m |
| NbTirParSalves | 1 | 1 | 10 |
| AffichageMunitionParSalve | 1 | 1 | 100 |
| TempsEntreDeuxTirs | 1.0 | 1.0 | 0.8 |
| TempsEntreDeuxSalves | 10.0 | 10.0 | 2.0 |
| TempsEntreDeuxFx | 1.0 | 1.0 | 0.2 |
| NbrProjectilesSimultanes | 1 | 1 | 1 |
| 显示射速（公式） | 6 r/m | 6 r/m | 652 r/m |
| TempsDeVisee | 1.0 | 1.4 | 1.0 |
| AngleDispersion | 0.005 | 0.005 | 0.01 |
| HitRollRule | **#94387**（.40/.05/.05/.01） | **#94387** | **#94136**（.10/.05/.05/.01） |
| FireDescriptor | — | **#34434** Fire_Incendie | — |
| FireTriggeringProbability | — | 0.1 | — |
| FX_vitesse_de_depart | 180000 | 140000 | 180000 |
| FX_frottement / FX_tir_tendu | 0.01 / True | 0.01 / True | 0.01 / True |
| Level | 2 | 3 | 3 |
| SupplyCost | 15 | 15 | 20 |
| Name | 'S-53' | 'S-53' | 'DShK' |
| Caliber（本地化） | '85mm HEAT' | **'88mm'** | '12,7mm' |
| InterfaceWeaponTexture | #99323 | #99324 | #94135 |
| DescriptorId | …000006000000**17060000** | …000006000000**21070000** | …000006000000**e9030000** |

**AP vs HE：** 共用 33 个属性名，20 个值相同（Name、TypeName、TypeArme、AffichageMenu、WeaponCursorType、TempsEntreDeuxTirs、TempsEntreDeuxFx、TempsEntreDeuxSalves、NbTirParSalves、AffichageMunitionParSalve、NbrProjectilesSimultanes、PorteeMaximale、PorteeMaximaleBateaux、AngleDispersion、TirReflexe、FX_frottement、FX_tir_tendu、NoiseDissimulationMalus、HitRollRule、SupplyCost），**15 个不同/单边**：上表标出的 Arme、PD、Suppress、两个半径、RayonPinned、Puissance、FX_vitesse、Level、TempsDeVisee、Caliber、InterfaceWeaponTexture、DescriptorId，以及 HE 独有的 FireDescriptor + FireTriggeringProbability。**AP 与 HE 的命中率是同一个对象 #94387**——想只改 AP 的命中就必须先克隆规则。

**AP vs MG：** 34 个属性名（AP 的 33 个全包含在 MG 里，MG 只多 TBA 射程），8 个值相同、26 个不同；MG 多了 TBA 射程（65000→875m），对地射程是 78000（AP 130000），并有一个独立 HitRollRule #94136。

> 细节：T-34 HE 的 `Caliber` 文本是 **88mm**，AP 是 **85mm HEAT**。这是原版本地化遗留；不影响弹道。AP/HE 的 `Name` 都是 'S-53'，说明 `Name` 是炮名不是弹种名。

---

## 3. 伤害、穿甲、压制与噪音

### 3.1 `Arme` 编码与显示 AP

| Arme | 分类 | 规则 | 现库数量 |
|---:|---|---|---:|
| 缺省（=0） | 小口径 | 走伤害矩阵第 0 行；无 AP 行 | 458（其中 20 DEPRECATED） |
| 1 | 重机枪 HMG | 重机枪伤害 | 37 |
| 3 | HE | AP=0；物理伤害 = PhysicalDamages；有 [AOE] 语义 | 969 |
| 4 | 只有压制（死亡爆炸） | 无物理伤害（旧手册） | 3（全是 DeathExplosion 弹药） |
| 5–34 | KE 动能穿甲 | **档位 = Arme − 4**；显示 AP = 档位 × PhysicalDamages | 316 |
| 35–64 | HEAT | **档位 = Arme − 34**；显示 AP = 档位 × PhysicalDamages | 309 |

- 实际用到的码：1、3、4、5–28、36–64（无 2、29–35、63）；共 55 个不同码。
- **公式证据**：`#87905` 44 → 10 × 1.0 = 10（T-34 卡面）；`#88202` 2A46M AP 20 → 16 × 1.0 = **16**；`#85864` RGM-84 Harpoon 54 → 20 × 4.0 = **80**（rd_mod 参考卡）；`#87147` P-270 Moskit 54 → 20 × 10.0 = **200**。rd_mod 编辑器 `arsenal.py` 的 `values()` 就是 `(arme − base) × damage`（base 4 或 34）。
- **重要坑**：`Arme` 不是 AP。把 44 直接当“44 穿”是错的。`PhysicalDamages` 对 KE/HEAT 不是“只给 HE 的爆炸威力”，它同时是 AP 的乘数——把 PD 从 1 改成 2 会让 AP 翻倍。`EfficaciteSelonPortee`（见 3.6）才是“AP 随距离递减”的开关。
- **非 DEPRECATED 的 576 个 KE/HEAT**：AP 范围 1–200；其中 **PD≠1 的 32 个全是 SSM（Arme 54，PD 2–10，AP 40–200）**，其余 544 个 PD=1。因此“旧手册说只有反舰弹才 AP×PD”在本库中与通用公式等价（32 个正好全是 SSM）。
- 旧内部手册说 KE 是 “Arme − 5”，与实测 −4 矛盾；本档案采信 **−4**（数据 + 多个社区来源一致）。
- 工具包 weapons.md 有一句 “AP/HEAT strength rung n has displayed peak 2*n”，与本库直接换算不一致；本档案按可直接对卡验证的 `(Arme−base)×PD`，并把 2×n 说法列为**未解**。

### 3.2 `PhysicalDamages`

- 值域（非 DEPRECATED）：**0.5–30**；总体最多 1.0（1036）、3.0（182）、4.0（136）、0.5（111）、2.0（90）、5.0（76）、7.0（51）、6.0（43）、10.0（32）。T-34：1.0 / 3.0 / 0.75。
- 对 HE：就是“爆炸威力”（卡的爆炸值）。对 KE/HEAT：是显示 AP 的乘数（见 3.1）。对反舰 SSM：4–10 的“弹头重量”把 20 档放大成 80–200 AP。
- **缺失 96 个**（1996/2092）：其中 92 个非 DEPRECATED = **75 个烟幕弹（都有 SmokeDescriptor）+ 17 个 `Napalm Bomb`**（烧而不是撞）；另外 4 个是 DEPRECATED。缺失不代表简单的 0，复制相关弹药不要硬补 PD。
- 极大值 2,000,000 全在 DEPRECATED（#112924、#112994）；不做模板。

### 3.3 压制、两套溅射半径、`RayonPinned`

| 字段 | 填充 | 分布 / 典型 | 换算 |
|---|---:|---|---|
| `SuppressDamages` | 1964 | 40:256、150:162、121:154、50:112、55:84、138:72、144:71；非 dep 2–1420；T-34 100/98/90 | 原始值（不是百分比） |
| `RadiusSplashPhysicalDamages` | 2052 | 130:456、156:233、260:157、2054:73、9100:60；非 dep max 33800；T-34 130/1664/260 | **米 = ×7/520** → 1.75 / 22.4 / 3.5m |
| `RadiusSplashSuppressDamages` | 2055 | 520:355、20800:172、2600:87、1300:84；非 dep max 67600；T-34 11050/5538/832 | ×7/520 → 148.75 / 74.55 / 11.2m |
| `RayonPinned` | 2048 | 260:471、2080:437、7800:408、26000:370；T-34 2080/7800/260 | ×7/520 → 28 / 105 / 3.5m；**语义未定** |

- `SuppressDamages` 是“单发直接命中”的压制量；`RadiusSplashSuppressDamages` 是能吃到压制的半径；单位受损上限/阈值在 `TModernWarfareCommonDamageDescriptor`（常见 800 / 300）。
- `RadiusSplashPhysicalDamages` 是爆炸的物理溅射半径（旧手册说会自动缩放冲击特效）。**T-34 HE 的物理溅射 22.4m、AP 只有 1.75m**。
- **T-34 AP 的压制半径（148.75m）反而比 HE（74.55m）大**，RayonPinned 也是 HE 大（105m）；这是原版实值，别凭“HE 才是面杀伤”想当然地改。
- 126 个非 DEPRECATED 缺 `SuppressDamages`：Howitzer 44、SSM 32、Mortar 22、MLRS 17、CIWS 7、Naval Auto-cannon 2、Smoke Rocket Pod 2。烟幕（75）通常同时缺 PD 和 Suppress。
- 未解：`RayonPinned` 的精确消费者（2016 手册：unknown；Toolkit：Pinning radius）；`Puissance` 与 `NoiseDissimulationMalus` 的公式。

### 3.4 噪音 / 隐蔽惩罚

- **`Puissance`**（2091 填；缺的 #112926 是 DEPRECATED）：2016 内部手册说直译是 noise，是开火后**提高被发现概率的倍率**；值越大越暴露。非 DEPRECATED 范围 10–500；众数 250:425、500:363、10:333、260:224、40:185、200:148、16:144；T-34 250/260/16。**不是威力、不是穿甲**。
  - 注意工具包把 `Puissance` 与 `RayonPinned` 并列在 “Power / pinning radius” 一行；与旧手册的 noise 说法不一致（未解，见 §12）。
  - 极端值 2,000,000 只在 DEPRECATED，不要当参考。
- **`NoiseDissimulationMalus`**（1925 填）：工具包称 “firing-concealment input”；值 1.0–7.04，众数 2.0:400、2.25:169、2.05:153、1.762:152、1.9:95、6.0:79。**与 Puissance 不是简单函数**（同 Puissance=250 可见 1.4–2.25 多个值）。精确公式未解；不要当伤害。

### 3.5 伤害矩阵（为什么“穿甲”不是全部）

- 社区/EXE 调查确认：`Arme` 是 `TGameplayArmeArmureContainer` 的**行号**（65 行 0–64 × 最多 30 列，`#112746` 单例）；目标装甲档为列。伤害 = 弹药伤害 × 该格倍率 × 距离/环境等其他修正。
- 例：`Arme 40`（HEAT 6）对步兵内部装甲列 2 的倍率是 **0**，`Arme 3`（HE）是 **1**（CLU_DAMAGE_RESEARCH.md）。所以 **只加 `PhysicalDamages` 改不了“HEAT 打不动步兵”**；原生 TAmmunition 只能选一行，不能同时 HEAT+HE；把 Arme 改成 3 能按 HE 打步兵但会失去反甲曲线。
- `IsSubAmmunition=True` 会在 `0xC842C0` 起直接返回命中面 4（**顶甲**）——不是纯 UI 标签（CLU_DAMAGE_RESEARCH.md 的 EXE 反汇编证据）。
- 这解释了为什么 `Arme` 的“档位”与“显示 AP”只是入口；真正的杀伤看矩阵。社区旧帖 `伤害=[(AP−装甲)/2]+1` 只当线索，未在本版本核实。

### 3.6 `EfficaciteSelonPortee` 与 `AffecteParNombre`

- **`EfficaciteSelonPortee`**（299 个，值全是 True）：旧手册称 True 时 **AP 随距离变化**（越近 AP 越高/越容易穿）。**不是所有 KE 都带**：非 DEPRECATED KE/HEAT 576 个中约 266 个开启（46%）；还有 2 个非 KE 例外：`#82568 HVMS`（Arme 3）、`#113046 GSh-301`（Arme 38）。T-34 AP 没写。想关闭距离衰减就在克隆弹药上删掉它；想开启补 `True`。旧帖的“每近 350m AP+1”未核实。
- **`AffecteParNombre`**（315 个，值全 True）：工具包公式——开启且单位当前 count>0 时 `salvoDelay = baseSalvoDelay × 10 / count`（人越少装填越慢）。315 个**全都没有 Arme 字段**、ProjectileType 0、非间接——是小口径/步兵武器专用。别给坦克炮或导弹加。

---

## 4. 射程：五套通道 + 单位

**换算：米 = 原值 × 7/520 = 原值 ÷ 74.2857142857**（Toolkit values.md：`metres = raw / 74.2857142857`；7/520 是同一个数）。`156000 → 2100 m`，`169000 → 2275 m`，`130000 → 1750 m`。

| 通道 | 最大字段（填充） | 最小字段（填充） | 运行期判定（rd_mod EXE 调查） | 示例 / 备注 |
|---|---|---|---|---|
| 地面 | `PorteeMaximale` (1878) | `PorteeMinimale` (599) | 以上 flag 都不命中 → 类别 2 | 169000→2275m (192)、156000→2100 (159)、130000→1750、39000→525 (107) |
| 直升机 | `PorteeMaximaleTBA` (608) | `PorteeMinimaleTBA` (57) | flag98 / flag99（类别4/3） | 44200→595m (130)、117000→1575 (89)、208000→2800 (44)；T-34 MG 65000→875 |
| 固定翼 | `PorteeMaximaleHA` (295) | `PorteeMinimaleHA` (63) | flag101（类别5） | 195000→2625 (26)、260000→3500 (24)、936000→12600 (max) |
| 舰船 | `PorteeMaximaleBateaux` (1894) | `PorteeMinimaleBateaux` (624) | flag110（类别1；还查 Damage.IsTargetableAsBoat） | 32 个 SSM 只有此值；Harpoon #85864 572000→7700m |
| 飞行中弹丸 | `PorteeMaximaleProjectile` (25) | `PorteeMinimaleProjectile` (1) | flag109（类别6） | #89614 Phalanx 169000→2275；#89633 SM2 260000→3500；#89807 9M311 min 234000→3150 |

- `PorteeMinimaleHA` 全部 63 个都是 AAM，**恒 52000→700m**；`PorteeMinimaleTBA` 57 个全导弹（AAM34 + 防空23），26000–52000→350–700m。
- **32 个 SSM 只写 Bateaux（没有对地、没有 TBA/HA）**：Kh-31A、Exocet、Harpoon、Moskit、Termit、YJ-82、Penguin 等。不要“顺手”给它们补 PorteeMaximale。
- 16 个有地面无对舰：15 个 DEPRECATED + 唯一新弹 #115186（Flamethrower）。
- 7 个只有地面最小射程、没有对舰最小：M202 Flash、FHJ-84、Pallad-M、Y-2、AGI 3x40、RPO Rys、Hawk MM1。
- **没有 min>max 违规**（五套全查）。1878 个 `PorteeMaximale` 里 1722 个换算后是整数米。
- `PorteeMaximaleProjectile` 正数只是“能打弹丸”的一部分资格；还要目标 Flags（57/109）、Position.InGeoDb、Damage 等一整套（见 WEAPON_TARGET_SYSTEM.md）。25 个中有 13 个 ProjectileType=0（炮/CIWS）、12 个 =5（导弹）。
- `PorteeMaximale` 最小 130（1.75m，烟雾/榴弹发射器之类）、最大 7,800,000（105km，DEPRECATED）。非 DEPRECATED 别拿这两个极值当常规。

**常用换算表**

| raw | 130 | 13000 | 39000 | 52000 | 65000 | 78000 | 130000 | 156000 | 169000 | 208000 | 260000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m | 1.75 | 175 | 525 | 700 | 875 | 1050 | 1750 | 2100 | 2275 | 2800 | 3500 |

---

## 5. 射速、齐射、弹数

### 5.1 结构

一次“开火”由若干 **salvo** 组成：每 salvo 打 `NbTirParSalves` 次、每次 `NbrProjectilesSimultanes` 个弹体；salvo 内两次 shot 相隔 `TempsEntreDeuxTirs`，两轮 salvo 之间隔 `TempsEntreDeuxSalves`。备弹池（每个挂载用 `SalvoStockIndex` 选、缺省 0）在**管理器**的 29 格 `Salves` 里；**Displayed ammo** 用 `AffichageMunitionParSalve`，不是 `NbTirParSalves`。

### 5.2 显示射速公式（已对原版数据复算）

```text
period       = (NbTirParSalves − 1) × TempsEntreDeuxTirs + TempsEntreDeuxSalves
displayedRPM = truncate(AffichageMunitionParSalve × 60 ÷ period)      # period > 0
```

| 对象 | N | Affichage | Tirs | Salves | period | 计算 | 卡面 |
|---|---:|---:|---:|---:|---:|---|---:|
| 2A46M #82891 | 24 | 24 | 6.6 | 6.6 | 158.4 | 24×60/158.4=9.09 | **9** |
| 2A46M #88202（T-80 主炮 AP） | 28 | 28 | 6.6 | 6.6 | 184.8 | 9.09 | **9** |
| NSVT #81260 | 10 | 100 | 0.8 | 2.0 | 9.2 | 100×60/9.2=652.17 | **652** |
| T-34 AP #87905 / HE #87906 | 1 | 1 | 1.0 | 10.0 | 10.0 | 6.0 | **6** |
| T-34 MG #81197 | 10 | 100 | 0.8 | 2.0 | 9.2 | 652.17 | **652** |

- 2027 条可计算；结果多为小数（1110 条非整数），卡面按 **truncate**。最小 0.48 r/m，最大 6157.9 r/m（高射速小口径）。
- **N=1 时 `TempsEntreDeuxTirs` 永远用不上**：T-34 主炮只能靠 `TempsEntreDeuxSalves` 改节奏（10→2 就 6→30 r/m）。多连发武器（MG/机炮）才调 Tirs。
- `TempsEntreDeuxTirs` 2085 填（缺 4 DEPRECATED + **AS-11 #91600、Rb 05A #93540、9K121 Vikhr #93756** 三个现役导弹）；`TempsEntreDeuxSalves` 2034 填（缺 58 全是 DEPRECATED）；`Affichage`/`NbTir` 都 2034 填。
- `TempsEntreDeuxFx` 是**视觉**节拍（2084 填；T-34 主炮 1.0、MG 0.2），不进 ROF 公式。社区手册称 Tirs 不受士气影响、Salves 受士气影响（未实测）。
- `TempsDeVisee`（瞄准秒，1712 填）与 `TempsAnimation`（17 个，全是手榴弹 1.6s）也不是 ROF。

### 5.3 实际弹数 vs 卡面弹数

```text
实际每基数的 shot 数 = NbTirParSalves × NbrProjectilesSimultanes
卡面每基数弹数        = AffichageMunitionParSalve × NbrProjectilesSimultanes
总实际 / 总卡面       = 上式 × Salves[SalvoStockIndex]
```

- `Affichage / NbTir` 的比值：**1.0 → 1374；10.0 → 424；7.5 → 90；20 → 18；6.67 → 15**；其余 3×12、5×9、2.5×7…（“虚标 10 倍”是机枪/高射速类的常态）。
- T-34 MG：NbTir 10、Affichage 100、Salves[1] 10 → 实际 10×10=**100** 发，卡面 100×10=**1000** 发。T-34 主炮 NbTir=1、Affichage=1 → 实际=卡面=38（与 HE 共用池）。
- **改 `AffichageMunitionParSalve` 会同时改卡面射速（分子）与卡面弹数**；只改它不增加实战发射次数。改 `NbTirParSalves` 才改实际发数，并要同步 `Affichage` 保持显示一致。
- `NbrProjectilesSimultanes` 100% 填，1:2002、2:70、4:4、3:4、8:3、19:3（1–19）。它乘进弹数，不会增加“发射次数”。

---

## 6. 命中与散布

### 6.1 `HitRollRule`（2092 → 107）

| 规则 id | 被多少弹药用 | HitProbability | WhileMoving | MinimalHit | MinimalCrit |
|---|---:|---:|---:|---:|---:|
| #34433 | **266** | 未写 | 未写 | 0.05 | 0.01 |
| #94181 | 87 | .50 | .50 | 0.05 | 0.01 |
| #95273 | 70 | .30 | .30 | 0.05 | 0.01 |
| #94270 | 68 | .40 | .40 | 0.05 | 0.01 |
| **#94387** | **66** | **.40** | **.05** | 0.05 | 0.01 |
| #94274 | 65 | .30 | .15 | 0.05 | 0.01 |
| #94244 | 60 | .20 | .20 | 0.05 | 0.01 |
| #94202 | 55 | .15 | .05 | 0.05 | 0.01 |
| #94460 | 54 | .60 | .60 | 0.05 | 0.01 |
| #112824 | 46 | 1.0 | 1.0 | 0.05 | 0.01 |
| **#94136**（T-34 MG） | **21** | **.10** | **.05** | 0.05 | 0.01 |

- 107 个规则全部被引用；**14 个只被 1 个弹药引用**，93 个共享。规则只有 4 个 Float：`HitProbability`、`HitProbabilityWhileMoving`、`MinimalHitProbability`、`MinimalCritProbability`（全表见 `TModernWarfareHitRollRule` 档案）。
- `#34433` 少写两个主概率：266 个用户里 **242 个 TirIndirect、85 个 DEPRECATED**。推断为“间瞄不掷直接命中”的省略，未实测回退。
- 缺 WhileMoving 的 6 个规则：#34433(266)、#94645(3)、#95120(2)、#95508(1)、#95700(2)、#97906(2)。**WhileMoving > Hit** 的有 #98702、#98792（旧文档说会被按 0，未实测）。
- `MinimalHitProbability` 全是 0.05；`MinimalCritProbability` 只有 #115187 是 0.05，其余 0.01。
- 改命中**必须**：Clone `TModernWarfareHitRollRule` → 改概率 → 只让克隆弹药指向它。T-34 AP/HE 共用 #94387，只克隆弹药不够。只改伤害/射程可以继续共享原规则。

### 6.2 散布

| 字段 | 填充 | 典型 / 范围 | 单位与说明 |
|---|---:|---|---|
| `AngleDispersion` | 2045 | 0.01:985、0.005:440、0.001:182、0.02:109、0.015:82、0.002:66；0.001–0.3 | 角度散布；文档只写 angular spread。**推测弧度**（未证）；T-34 0.005。缺 47 个全是 DEPRECATED |
| `DispersionAtMinRange` | 181 | 13000:72→175m、15600:24→210m、20800:24→280m；35–350m | 火炮最小射程径向散布；raw×7/520=m |
| `DispersionAtMaxRange` | 181 | 52000:36→700m、13000:35→175m、20800:27→280m；35–700m | 火炮最大射程径向散布；同换算 |
| `CorrectedShotDispersionMultiplier` | 47 | 全 1.0 | 仅 MLRS；旧手册：对视野点亮目标的校射改善 |
| `RandomDispersion` | 5 | 39000:4、130:1 | 语义未知；4 个 DEPRECATED + #86422 ShKH-77 |

- **181 个 `DispersionAt*` 弹药**全部 `TirIndirect=True`、`ProjectileType=1`，TypeArme 仅 Howitzer 89 + MLRS 47 + Mortar 45；它们的 `AngleDispersion` 全部是 **0.001**（那是间瞄基准角，真正的散布看米制两字段）。
- 换算：`DispersionAtMinRange` 2600→35m，`DispersionAtMaxRange` 52000→700m。**不要用 `AngleDispersion` 的 0.001 去当“米”**。
- 若 `AngleDispersion` 为弧度：T-34 AP 在 1750m 的角偏差 ≈ 0.005×1750 = 8.75m；MG 0.01×1050 = 10.5m。合理性待实机。
- 47 个 `CorrectedShotDispersionMultiplier` 全是 MLRS 且全 1.0（原版没有差异）；它不是一个通用倍率。

---

## 7. 弹道、导弹、特殊弹种与 Flags

### 7.1 `ProjectileType` 与运行期目标通道

| ProjectileType | 数量 | 含义 |
|---:|---:|---|
| 缺省 0 | 1339 | 直接射击（填出 0 的没有；缺省按 0） |
| 1 | 228 | 间瞄弧线（火炮/迫击炮/MLRS） |
| 2 | 17 | 手榴弹抛射（另有 TempsAnimation=1.6） |
| 3 | 43 | 旧/废弃抛射配置 |
| 4 | 105 | 飞机炸弹 |
| 5 | 360 | 导弹（全部有 MissileDescriptor） |

- EXE 跳转表只认 0–5；填 6 不会产生第 7 种弹道。`ProjectileType` 是**自己的弹道**，不是目标分类；`Guidance` 也不是目标分类。
- 目标类别的射程选择见 §4：`TirIndirect` 不是“能不能打”的开关，它是“对地图位置间接射击”的行为。

### 7.2 导弹字段

- `MissileDescriptor`：360 条 → 360 个不同 `TUniteDescriptor`；32 个反舰实体带 flag57/109/InGeoDb/Damage（可被拦截），其余 328 不可拦截。`Guidance` 在弹药侧 115 个：1=雷达 100、2=反辐射 15；**缺省 0 是普通通道，不是“没制导”**（245 个导弹不写它）。改 Guidance 不会自动加制导模块。
- `Guidance=2` 的 SEAD 还要求目标有 radar-guided 武器且未关机（在途也会再检查）。
- `IsFireAndForget` 176 个，**全部 ProjectileType=5**；Guidance 0:133、1:28、2:15。F&F 与 Guidance 独立。
- `MissileTimeBetweenCorrections` 360 个：10.0:260、1.9:16、2.3:13、1.6:11、3.0:10；0.6–10。旧手册：在途每 N 秒重掷一次命中；慢而远的导弹会多次重骰（实际命中低于卡面）。
- `FX_tir_sans_physic` 449 个全 True，**全部 360 个导弹都带**（另有炸弹等）。`FX_tir_tendu` 1431 个全 True（142 个 DEPRECATED），主要是直接射击/弹道 FX；`FX_vitesse_de_depart` 2092 全填（180000:881、140000:252…），`FX_frottement` 1732 填（0.01:1494…）。这些是 FX/物理值，不是 m/s 显示。

### 7.3 特殊弹种与 Flags

| 标志 | 数量 | 组成 / 数据事实 | 含义与置信 |
|---|---:|---|---|
| `IsSubAmmunition` | 31 | 全 TirIndirect；Proj 4:21、1:10；Arme 40:16、42:4、37:3、41:3、44:2、39:1、38:1、54:1 | 集束/子弹药（CLUS）+ **顶甲命中面**路径；不是显示标签（EXE 证据）。改 Arme 3 可伤步兵但改反甲曲线。 |
| `EfficaciteSelonPortee` | 299 | 297 KE；例外 #82568 Arme3、#113046 Arme38；非 dep KE/HEAT 中约 266 | AP 随距离衰减开关（强证据，公式未实机） |
| `AffecteParNombre` | 315 | 全部无 Arme、Proj0、非间接；M16 9、L1A1 8… | 人数→齐射延迟（工具包公式，未实测） |
| `IgnoreInflammabilityConditions` | 44 | 全 Arme3；Proj 4:18、0:15、1:11；36 间瞄 | NAPALM 标签/可点燃性 |
| `IsFireAndForget` | 176 | 全 Proj5；G 0:133/1:28/2:15 | 射后不管 |
| `NeedModelChange` | 141 | LAW64、AA23、ATGM18、Sniper10、Flamethrower7、RocketL 5、GrenadeL 5、Recoilless 3 | 推测=发射器类换模型；90 个 LAW/ATGM 没有它 |
| `InterdireTirReflexe` | 32 | 全 Arme54、Proj5、SSM；**全部同时 TirReflexe=True** | 反舰弹的“禁止反射射击”组合；语义未解 |
| `TirReflexe` | 2001 | 全 True；缺 91 = 89 炸弹类 + 1 AGM + 1 火焰 | 反射/自动迎击（不是 CIWS 专用） |
| `TirIndirect` | 362 | 全 True；84 DEPRECATED；Arme3:300、Proj1:205/4:105 | 间瞄行为 |
| `CorrectedShotDispersionMultiplier` | 47 | 全 1.0；全 MLRS | 校射倍率（原版无差异） |
| `FX_tir_sans_physic` | 449 | 全 True；含全部 360 导弹 | 无物理弹道（FX） |
| `FX_tir_tendu` | 1431 | 全 True；142 DEPRECATED | 直线弹道物理（FX） |
| `AffichageMenu` | 1924 | 全 True；缺 167 DEPRECATED + #115186 | 菜单显示 |
| `Guidance` | 115 | 1:100、2:15；缺省 0=普通 | 制导通道，不是“开启制导” |

- `SmokeDescriptor` 75 个→9 个烟雾实体；这 75 个烟幕弹都缺 `PhysicalDamages`（另有 17 个 Napalm Bomb 也缺）。
- `FireTriggeringProbability` 568 个：0.1:280、0.05:128、0.3:68、1.0:45、0.25:24、0.2:21。**1.0 的 45 个**以 Napalm Bomb 17、MLRS 11、Flamethrower 10、Rocket Launcher 4、Rocket Pod 2、HE Bomb 1 为主。T-34 HE 是 0.1（Fire_Incendie 34434）。
- `TirReflexe` 不是 CIWS 专属：2001/2092 都 True；是否有 DEF 能力看 `PorteeMaximaleProjectile`（25 个）。`InterdireTirReflexe` 的 32 个是反舰弹且同时 TirReflexe True（rd_mod 说两个 flag 都被同一路径读）。

### 7.4 `WeaponCursorType` / `Level` 的数据画像

**WeaponCursorType**（1915 填，按 TypeArme 交叉表推断）：

| 值 | n | 最匹配的 TypeArme（Top4） | 推断 |
|---:|---:|---|---|
| 1 | 99 | LAW 52、Rocket Pod 45、Smoke Rocket Pod 2 | 直瞄火箭/反坦克火箭 |
| 2 | 185 | ATGM 104、SSM 32、AGM 24、Anti-Radar 15 | 精密制导弹（反甲/反舰/空地/反辐射） |
| 3 | 175 | Anti-Aircraft Battlegroup 94、AAM 66、Naval SAM 13、Dual purpose 2 | 防空/空空导弹 |
| 4 | 498 | Main Gun 440、Recoilless Rifle 26、LAW 16、Naval Gun 12 | 炮 |
| 5 | 159 | Autocannon 81、Twin Autocannon 50、Naval Auto-cannon 10、Quad 6 | 机炮 |
| 6 | 533 | Assault Rifles 168、Battle Rifle 75、SMG 72、SAW 62 | 轻武器 |
| 7 | 266 | Howitzer 89、MLRS 47、Mortar 45、HE Bomb 40 | 火炮/面杀伤 |

**Level**（2092 全填；4/5 全 DEPRECATED）：

| Level | n | 结构（按 Arme 族） | 解读（推测） |
|---:|---:|---|---|
| 1 | 419 | HE 225、HEAT 171、KE 14、HMG 3、unset 6；主要是 ATGM/AA/AAM/SSM | 导弹/制导类档 |
| 2 | 391 | KE 262、HE 70、HEAT 48、HMG 7、unset 4；Main Gun 240、Autocannon 70 | 坦克炮/机炮 AP 档 |
| 3 | 1233 | HE 649、unset 444、HEAT 90、KE 27、HMG 23；Assault Rifles 168、Howitzer 89… | 小口径/HE/火炮档 |
| 4 | 16 | 全 DEPRECATED | 遗留 |
| 5 | 33 | 全 DEPRECATED（含 3 个 Arme4） | 遗留 |

> 旧手册的“Level=卡片槽位 1/2/3，不显示则 null”在现库不成立（2092 全填，有 4/5）。它**不是强度**；准确消费逻辑未验证。**`Puissance` 不是 AP，`Level` 不是等级。**

---

## 8. 全部 62 个声明属性的速查表

> 填充 = 带该属性的实例数 / 2092。`×7/520` 记作 raw→m；完整逐项解释/典型/改法见同名 JSON 的 `key_fields`（62 项一一对应）。

### 8.1 身份/显示（10）

| 属性 | 类型 | 填充 | 含义 / 典型 / 改法 |
|---|---|---:|---|
| `DescriptorId` | DescriptorId(16B) | 2092 | 16 字节唯一键；#87905=…00000600000017060000；新对象要重生成（当前 clone 会复制） |
| `Name` | LocalisationHash | 2092 | 武器名 hash；'S-53'/'DShK'；879 种，DEPRECATED 167、2A46M 46；改文字要写 .dic |
| `TypeName` | LocalisationHash | 2092 | N/A 1925 + DEPRECATED 167；没有分类信息，保留 N/A |
| `TypeArme` | LocalisationHash | 2092 | 类型文本：Main Gun 440、Assault Rifles 168、Autocannon 121、ATGM 104、Howitzer 89…（41 种） |
| `Caliber` | LocalisationHash | 1926 | 口径/导弹寻的器文本：7,62mm 221、Infrared 100、SACLOS 93、Radar 74；T-34 AP '85mm HEAT' / HE '88mm' / MG '12,7mm' |
| `Level` | UInt32 | 2092 | 1:419、2:391、3:1233、4:16、5:33；4/5 全 dep；不是强度 |
| `WeaponCursorType` | Int32 | 1915 | 1:99、2:185、3:175、4:498、5:159、6:533、7:266；见 §7.4 映射（推断） |
| `AffichageMenu` | Bool | 1924 | 全 True；缺 167 dep + #115186 |
| `InterfaceWeaponTexture` | ObjectReference→TUIResourceTexture | 1925 | 1924 个纹理；#95914 共用 2 个；T-34 #99323/#99324/#94135 |
| `SupplyCost` | UInt32 | 1930 | 补给单价/发；2–6500；20:291、15:150、6:109；T-34 15/15/20 |

### 8.2 伤害/压制（11）

| 属性 | 类型 | 填充 | 含义 / 典型 / 改法 |
|---|---|---:|---|
| `Puissance` | Float32 | 2091 | 开火噪音/暴露度（不是伤害/穿甲）；250:425、500:363、10:333；T-34 250/260/16；极端值只在 dep |
| `NoiseDissimulationMalus` | Float32 | 1925 | 开火隐蔽惩罚；1.0–7.04；2.0:400、2.25:169、2.05:153；T-34 1.85/1.85/1.254；公式未解 |
| `Arme` | UInt32 | 1634 | 0/缺省=小口径、1=HMG、3=HE、4=仅压制、5–34=KE、35–64=HEAT；AP=(码−4或34)×PD；T-34 44/3/1 |
| `PhysicalDamages` | Float32 | 1996 | HE 爆炸威力；KE/HEAT 的 AP 乘数；非 dep 0.5–30；T-34 1/3/0.75；烟雾/napalm 故意缺省 |
| `SuppressDamages` | Float32 | 1964 | 单发直接命中压制量；40:256、150:162、121:154；非 dep 2–1420；T-34 100/98/90 |
| `RadiusSplashPhysicalDamages` | Float32 | 2052 | 物理溅射半径；×7/520；130:456→1.75m；T-34 130/1664/260→1.75/22.4/3.5m |
| `RadiusSplashSuppressDamages` | Float32 | 2055 | 压制溅射半径；×7/520；520:355→7m；T-34 11050/5538/832→148.75/74.55/11.2m |
| `RayonPinned` | Float32 | 2048 | pinned 半径；×7/520；260:471→3.5m、2080:437→28m；T-34 2080/7800/260；语义未定 |
| `EfficaciteSelonPortee` | Bool | 299 | AP 随距离衰减开关；297 KE + #82568/#113046；约 46% KE/HEAT 开启；T-34 无 |
| `AffecteParNombre` | Bool | 315 | 人数→齐射延迟（×10/count）；315 全无 Arme、Proj0、非间瞄 |
| `IsSubAmmunition` | Bool | 31 | 集束 + 顶甲路径；全间瞄；Arme40:16、42:4…；例 #91334、#92012 |

### 8.3 射程（10）

| 属性 | 类型 | 填充 | 含义 / 典型 / 改法 |
|---|---|---:|---|
| `PorteeMaximale` | Float32 | 1878 | 对地最大；raw×7/520；169000:192→2275m；T-34 130000→1750m |
| `PorteeMinimale` | Float32 | 599 | 对地最小；130:153→1.75m、13000:107→175m；T-34 无 |
| `PorteeMaximaleBateaux` | Float32 | 1894 | 对舰最大；32 SSM 只有它；Harpoon #85864 572000→7700m；T-34 130000 |
| `PorteeMinimaleBateaux` | Float32 | 624 | 对舰最小；32 SSM 有、7 个火箭/榴弹只有地面 min |
| `PorteeMaximaleTBA` | Float32 | 608 | 对直升机最大；44200:130→595m、117000:89→1575m；T-34 MG 65000→875m |
| `PorteeMinimaleTBA` | Float32 | 57 | 对直升机最小；全导弹；26000–52000→350–700m |
| `PorteeMaximaleHA` | Float32 | 295 | 对固定翼最大；195000:26→2625m、260000:24→3500m；全导弹 |
| `PorteeMinimaleHA` | Float32 | 63 | 对固定翼最小；全 AAM，恒 52000→700m |
| `PorteeMaximaleProjectile` | Float32 | 25 | 对飞行中弹丸最大；117000–364000→1575–4900m；Phalanx #89614 169000→2275m |
| `PorteeMinimaleProjectile` | Float32 | 1 | 仅 #89807 9M311，234000→3150m |

### 8.4 射速/齐射/瞄准（8）

| 属性 | 类型 | 填充 | 含义 / 典型 / 改法 |
|---|---|---:|---|
| `TempsEntreDeuxTirs` | Float32 | 2085 | 齐射内两发间隔 s；1.0:749、0.2:248、2.0:153；0.2–60；N=1 时无效；T-34 1.0 |
| `TempsEntreDeuxSalves` | Float32 | 2034 | 两轮齐射间隔 s；5.0:246、6.0:241、2.0:187；0.2–240；T-34 10.0 |
| `TempsEntreDeuxFx` | Float32 | 2084 | 开火 FX 节拍 s（视觉）；1.0:680、0.2:347；T-34 1.0，MG 0.2 |
| `NbTirParSalves` | UInt32 | 2034 | 每轮齐射实际发数；1:708、6:190、4:187、10:176；1–165；T-34 1/1/10 |
| `AffichageMunitionParSalve` | UInt32 | 2034 | 每轮卡面显示/扣弹数、ROF 分子；1:695、60:108、40:105、100:82；1–1200；T-34 1/1/100 |
| `NbrProjectilesSimultanes` | UInt32 | 2092 | 每 shot 同发弹体数；1:2002、2:70、4:4、19:3；1–19 |
| `TempsDeVisee` | Float32 | 1712 | 瞄准时间 s；1.0:661、0.2:254、1.4:243；0.2–35；T-34 1.0/1.4/1.0 |
| `TempsAnimation` | Float32 | 17 | 动画时长 s；17 个全 1.6，全 Proj2（14 Grenade + 3 dep） |

### 8.5 精度/散布（6）

| 属性 | 类型 | 填充 | 含义 / 典型 / 改法 |
|---|---|---:|---|
| `HitRollRule` | ObjectReference→TModernWarfareHitRollRule | 2092 | 命中规则；2092→107；#34433 266、#94387 66、#94136 21；T-34 AP/HE #94387 |
| `AngleDispersion` | Float32 | 2045 | 角度散布（推测弧度）；0.001–0.3；0.01:985、0.005:440；T-34 0.005；缺 47 全 dep |
| `DispersionAtMinRange` | Float32 | 181 | 火炮最小射程散布；×7/520；13000:72→175m；35–350m；全间瞄 |
| `DispersionAtMaxRange` | Float32 | 181 | 火炮最大射程散布；52000:36→700m；35–700m |
| `CorrectedShotDispersionMultiplier` | Float32 | 47 | 校射倍率；47 全 1.0、全 MLRS |
| `RandomDispersion` | Float32 | 5 | 随机散布；39000:4、130:1；4 dep + #86422；语义未解 |

### 8.6 弹道/导弹（10）

| 属性 | 类型 | 填充 | 含义 / 典型 / 改法 |
|---|---|---:|---|
| `ProjectileType` | UInt32 | 753 | 0/缺省=直接、1=间瞄、2=榴弹、3=旧、4=炸弹、5=导弹；5:360、1:228、4:105、3:43、2:17 |
| `TirIndirect` | Bool | 362 | 间接射击；362 全 True（84 dep）；T-34 无 |
| `Guidance` | Int32 | 115 | 0/缺=普通通道、1=雷达、2=反辐射；1:100、2:15；T-34 无 |
| `IsFireAndForget` | Bool | 176 | 射后不管；176 全 Proj5；G 0:133/1:28/2:15 |
| `MissileDescriptor` | ObjectReference→TUniteDescriptor | 360 | 导弹实体；360→360 distinct；32 个反舰可拦截；T-34 无 |
| `MissileTimeBetweenCorrections` | Float32 | 360 | 在途命中重掷间隔 s；10.0:260、1.9:16；0.6–10 |
| `FX_vitesse_de_depart` | Float32 | 2092 | 弹丸初速（FX 引擎值）；180000:881、140000:252；T-34 180000/140000/180000 |
| `FX_frottement` | Float32 | 1732 | 空气阻力；0.01:1494、0.001:151；T-34 0.01 |
| `FX_tir_tendu` | Bool | 1431 | 直线弹道 FX 标记；1431 全 True（142 dep） |
| `FX_tir_sans_physic` | Bool | 449 | 无物理弹道 FX；449 全 True（含全部 360 导弹） |

### 8.7 特效/标志（7）

| 属性 | 类型 | 填充 | 含义 / 典型 / 改法 |
|---|---|---:|---|
| `FireDescriptor` | ObjectReference→TUniteDescriptor | 568 | 火焰实体；568→6（#34434 Fire_Incendie 523；…）；T-34 HE #34434 |
| `FireTriggeringProbability` | Float32 | 568 | 点燃概率 0–1；0.1:280、0.05:128、0.3:68、1.0:45；T-34 HE 0.1 |
| `SmokeDescriptor` | ObjectReference→TUniteDescriptor | 75 | 烟幕实体；75→9（#94451:21…）；T-34 无；75 个烟幕弹都缺 PD |
| `IgnoreInflammabilityConditions` | Bool | 44 | NAPALM/忽略可燃条件；44 全 Arme3 |
| `TirReflexe` | Bool | 2001 | 反射/反应射击；2001 全 True；缺 91 = 89 炸弹 + 1 AGM + 1 火焰 |
| `InterdireTirReflexe` | Bool | 32 | 禁止反射射击；32 全 Arme54/Proj5/SSM，且全 TirReflexe=True；语义未解 |
| `NeedModelChange` | Bool | 141 | 需要切换模型（推测）；LAW64、AA23、ATGM18、Sniper10…；90 个 LAW/ATGM 无它 |

---

## 9. 怎么在拼装 / 编辑器里用

### 9.1 入口与层级

`/unit` 页：单位 `Unit_T34_85M` → 模块 `WeaponManager`（TModuleSelector #28612）→ 管理器 #41579 → 炮塔 #53659 → 挂载 #70663 → 弹药 #87905（TAmmunition）→ 子页 `HitRollRule` #94387 / `InterfaceWeaponTexture` #99323。面包屑一路可点；TAmmunition 的属性直接改，引用子对象必须单独点。

想“换一门武器”= 改变挂载的 `Ammunition` 引用（指向现有或克隆弹药）。想“改数值”= 先克隆弹药，再改克隆。

### 9.2 用 CLI（`unit_editor.py`）做一条最小改动

```powershell
# 1) 从 T-34 主炮 AP 克隆弹药（33 个属性）
python core\unit_editor.py clone-module tammunition_87905 --id g_ammo
python core\unit_editor.py set g_ammo Arme 20              # HEAT 档位10 -> KE 档位16 (需 PD=1.0)
# 或用 assemble_model 的 op: clone_module / set_prop

# 2) 克隆挂载并改 Ammunition 指向新弹
python core\unit_editor.py clone-module tmountedweapondescriptor_70663 --id g_gun
python core\unit_editor.py set g_gun Ammunition '@g_ammo'

# 3) 若命中也要改：克隆 #94387，改 HitProbability，再接回
python core\unit_editor.py clone-module tmodernwarfarehitrollrule_94387 --id g_hit
python core\unit_editor.py set g_hit HitProbability 0.8
python core\unit_editor.py set g_ammo HitRollRule '@g_hit'

# 4) 炮塔 / 管理器 / 挂回（保留其它挂载时用 refs:...）
python core\unit_editor.py clone-module tturrettwoaxisdescriptor_53659 --id g_turret
# set g_turret MountedWeaponDescriptorList refs:g_gun,...  # 照抄原列表并替换
python core\unit_editor.py clone-module tweaponmanagermoduledescriptor_41579 --id g_wm
python core\unit_editor.py set g_wm TurretDescriptorList refs:g_turret
python core\unit_editor.py link Unit_GuideTank WeaponManagerController g_wm
```

> 以上是 `docs/UNIT_AUTHORING_GUIDE.md` §4.4 的既定流程；`assemble_model.AssembleModel.op` 的等价操作是 `clone_module`、`set_prop`、`add_ref`、`remove_ref`、`clone_unit`（保存后自动校验）。注意这个编辑器只在设计项目 `data/editor/project.json` 里工作，尚不能导出 .ndfbin。

### 9.3 选模板（按用途）

| 要做的弹 | 推荐模板 | 理由 |
|---|---|---|
| 坦克主炮 AP | #87905（T-34, 33 属性）或 #88202（2A46M, 更全） | 直射、HEAT、小半径低溅射；#88202 的 2A46M 是 16 AP 的典型 |
| 坦克主炮 HE | #87906 / #88203 | Arme 3；带 FireDescriptor+概率；有面溅射 |
| 重机枪/通用 MG | #81197（DShK）或 #81260（NSVT） | Arme1、10 连发；TirContinu/AnimateOnlyOneSoldier 在挂载层；注意它本身没有 AffecteParNombre |
| 高射速机炮 | #81233（Twin 2A38M，Caliber '30mm Radar'） | 30 连发、ROF 约 2777 r/m，但先看它的 ProjectileType/散布 |
| 导弹 | #89633（SM2）、#91319（Maverick）、#81588（TOW） | 带 MissileDescriptor；不要从炮弹改，缺整套导弹实体/制导模块 |
| 间瞄火炮/迫击炮 | #81194（ShKH-77 HE）、#81917（M-21OF） | 有 DispersionAtMin/MaxRange、TirIndirect、Arme3 |
| 集束弹 | #91334（Mk 20 Rockeye II） | IsSubAmmunition 模板 |
| 烟幕弹 | #81195（ShKH-77 烟幕，SmokeDescriptor #94132） | 自带 SmokeDescriptor，没有 PhysicalDamages（不造成物理伤害） |

> 模板只是起点。导弹、集束、烟幕、制导需要同步克隆/接好一整套子对象与模块，不是改 TAmmunition 几个数就完事。

### 9.4 新增/替换弹药的检查单

1. `clone_module` 弹药（不要改原件）→ 重新生成 DescriptorId（导出前；当前 clone 会照抄）。
2. 定弹种：`Arme` + `PhysicalDamages`（+ 按需 `EfficaciteSelonPortee`）→ 确认显示 AP 和 HE 威力符合预期。
3. 定射程：`PorteeMaximale`(+Bateaux/TBA/HA) 与对应 `PorteeMinimale*`，raw = 米×74.2857；纯反舰弹只写 Bateaux。
4. 定节奏：`NbTirParSalves`、`NbrProjectilesSimultanes`、`TempsEntreDeuxTirs`、`TempsEntreDeuxSalves`、`AffichageMunitionParSalve`；检查 ROF 公式与卡面弹数（N=1 只改 Salves）。
5. 定效果：`SuppressDamages` + `RadiusSplashSuppressDamages`、`RadiusSplashPhysicalDamages`、`Puissance`、`NoiseDissimulationMalus`、`RayonPinned`；`PhysicalDamages` 别当压制。
6. 定命中：能复用就复用原 `HitRollRule`（不改它）；要改就 clone 规则 → 只接克隆弹药；`AngleDispersion`/`DispersionAt*` 按间瞄/直射分别调。
7. 定特殊：`ProjectileType` + `MissileDescriptor`/`Guidance`/`IsFireAndForget`（导弹）；`IsSubAmmunition`（集束）；`SmokeDescriptor`（烟）；`FireDescriptor`+`FireTriggeringProbability`（火）；`IgnoreInflammabilityConditions`（napalm）；`NeedModelChange`（步兵发射器）。
8. 回到挂载：`Ammunition` 指向新弹；必要时改 `SalvoStockIndex`（0–28，缺省=0）并在管理器 `Salves[pool]` 留 >0；`EffectTag` 要在模型 Actions 里存在。
9. `check` 看 errors/warnings（未声明属性、未接上的引用）；导出前再处理 DescriptorId / 本地化 / 资源。

### 9.5 想改“T-34 的 AP 到 16”？

只求显示 AP 16、且尽量不换族：克隆 #87905，`Arme` 44→50（HEAT 档位 16），`PhysicalDamages` 保持 1.0 → 显示 16；换的是 HEAT 矩阵行（10→16 行）。若照 AMM-T1 做 `Arme` 44→20（KE 档位 16）也能显示 16，但会把族从 HEAT 换成 KE（伤害矩阵行/标签都变），只适合做公式实验，不建议当实际改法。千万不要改 `Puissance`：它不是 AP。若同时把 `PhysicalDamages` 改成 2.0，显示 AP 也会翻倍（AP=（Arme−base）×PD），别忘了一起算。

---

## 10. 坑（按重要性）

1. **改共享弹药**：1794 个挂载用弹药中 786 个被 ≥2 单位共用，最多 200；T-34 AP/HE 各 5 单位、MG 46 单位。先 clone，改完再 `check` 是否还有旧引用。
2. **改共享 `HitRollRule`**：2092→107，T-34 #94387=66 个弹药、MG #94136=21。克隆弹药不会隔离命中率；必须 clone 规则。
3. **把 `Arme` 当 AP**：AP=(Arme−4/34)×PD；`Arme 44`≠44 穿。`Puissance` 不是威力；`Level` 不是等级。
4. **PD 与 AP 联动**：KE/HEAT 改 PD 会同时改显示 AP；反舰 SSM 的 PD 2–10 是 80–200 AP 的来源。非 dep 的 KE/HEAT 里 PD≠1 的 32 个全 SSM。
5. **缺失≠0**：PD 缺 96（92 非 dep = 75 烟 + 17 napalm）；Suppress 缺 128；Arme 缺 458（=0 小口径）；不要机械补。`TempsEntreDeuxTirs` 缺 3 个现役导弹；`AngleDispersion` 缺 47 全 dep。
6. **DEPRECATED 有毒**：167 个（Name/TypeName/TypeArme=DEPRECATED）无挂载引用；16 个只被死亡爆炸/燃烧用；含 2,000,000 级 PD/Puissance、4,000,000 Suppress、AP 1500。别当模板。
7. **`DescriptorId`**：2092 个全唯 16B；当前 clone 深拷会复制；导出到 NDF 前必须重生成。
8. **`Level` / `Puissance`**：Level 1–5 是显示/类型相关（4/5 全 dep），不是强度；Puissance 是 noise。
9. **`Guidance` 0 ≠ 无制导**：导弹 360 个里只有 115 个写；要制导还要 `MissileDescriptor` → GuidedMissile 模块。
10. **`IsSubAmmunition` 是玩法**：顶甲路径 + 步兵列倍率 0；不是标签。把 Arme 改 3 才能 HE 打步兵，但同时失去反甲曲线。
11. **`EfficaciteSelonPortee` 不是 KE 自动带**：只有约 46% 的 KE/HEAT 有；两个非 KE 例外。
12. **ROF**：N=1 只改 Salves；Tirs 只管连发内间隔；Affichage 只显示/扣弹/算 ROF；别只改 NbTir 或只改 Affichage。
13. **射程五通道**：32 SSM 仅舰；不要拿 PorteeMaximale 给它们补地；改对地时 Bateaux 常需同改；min≤max；所有是 ×7/520。
14. **单位混用**：AngleDispersion 大概弧度；DispersionAt* / RandomDispersion 是米制 raw；FX_* 不是米/秒。
15. **`TirReflexe` 不是 CIWS 开关**（2001 全 True）；DEF 看 `PorteeMaximaleProjectile`；`InterdireTirReflexe` 32 个全反舰 SSM 且同时 TirReflexe True。
16. **挂载/管理器要同步**：改 `Affichage`、`NbTir` 后 Salves pool 与 SalvoStockIndex 要一致；`EffectTag` 要能在模型 Actions 找到；新增弹要选池 >0。
17. **本地化文本**：Name/TypeArme/Caliber 是 hash；改文字要写 12 份 .dic；T-34 HE 的 '88mm' 是原版遗留；Caliber 对 ATGM 是寻的器名。
18. **当前编辑器不导出**：clone 出的模块只是 project 里的对象；不能直接进游戏；导出器/DescriptorId/字典仍待做。

---

## 11. 证据与复算

**方法**：`core/ndf_explore.Model` 只读加载 `data/ndf/everything.ndfbin`（2092 个 TAmmunition）；用 `%TEMP%` 下临时脚本（`ammo_a2.py` 逐字段统计、`a4` 入边/标志、`a5` HitRule/ROF、`a7` Level/离群、`a8` 共享/T-34 换算、`a9` 缺字段组成、`a10` 贴图/例外）重算；用 `game_data.GameData()` + `schema_audit.load_dic_index` 解 LocalisationHash；与 `schema_reference.json` 的 62 行 used/total **逐项一致**。

- **总量**：2092 实例 / 62 声明属性。8 个 100% 填充字段：DescriptorId、Name、TypeName、TypeArme、NbrProjectilesSimultanes、FX_vitesse_de_depart、HitRollRule、Level。
- **关键填充率**：Arme 1634（458 缺=默认 0，其中 20 dep）、PhysicalDamages 1996、SuppressDamages 1964、TempsEntreDeuxTirs 2085、TempsEntreDeuxSalves 2034、NbTirParSalves 2034、AffichageMunitionParSalve 2034、AngleDispersion 2045、TempsDeVisee 1712、ProjectileType 753、TirIndirect 362、SupplyCost 1930、AffichageMenu 1924、HitRollRule 2092。
- **Arme 分布**：3:969、54:56、6:43、1:37、20:26、7:26、17:24、60:20、15:20、21:20、46:18、8:18…；KE 316、HEAT 309、HE 969、HMG 37、code4 3、unset 458。无 2；29–35、63 空。
- **AP 对卡验证**：(20−4)×1=16（#88202 卡面 16）；(44−34)×1=10（T-34 卡面 10）；(54−34)×4=80（Harpoon 参考卡 80）；(54−34)×10=200（#87147）。625 个 KE/HEAT 全部算出整数。
- **射程**：7/520=1/74.285714；PorteeMaximale 1878 个里 1722 个换算为整数米；169000→2275（192）、156000→2100（159）、130000→1750（T-34）、39000→525（107）。五套射程 min>max 0 违规。
- **ROF**：#82891 24/24/6.6/6.6 → 9.09→9；#81260 10/100/0.8/2 → 652.17→652；#87905 1/1/1/10 → 6.0；#81197 → 652.17。2027 条可算；最大 6157.9。
- **Affichage/NbTir 比**：1.0=1374、10.0=424、7.5=90、20.0=18、6.67=15；MG 10× 虚标。
- **HitRollRule 共享**：2092→107；最热 #34433 266（242 间瞄、85 dep）、#94181 87、#95273 70、#94270 68、#94387 66、#94274 65、#94244 60；T-34 MG #94136=21；14 个规则只用 1 次。#34433 缺 HitProbability/WhileMoving；6 个规则缺 WhileMoving；2 个 move>hit；MinimalCrit 只有 #115187=0.05。
- **共享**：4986 挂载边→1794 弹药；≥2 单位 786、≥2 挂载 804；#81464 M2 Browning 200 单位/202 挂载；T-34 #87905/#87906=5 单位、#81197=46 单位。282 个无人引用（151 dep + 131 非 dep）；16 个只被死亡爆炸/燃烧用。
- **入边**：挂载 4986→1794；DeathExplosionAmmo 2202→11（全 dep；#20901 1220 次）；AmmunitionForBurn 10→6（5 dep + #87670）。其余无。
- **出边**：HitRollRule 2092→107；InterfaceWeaponTexture 1925→1924；FireDescriptor 568→6；MissileDescriptor 360→360；SmokeDescriptor 75→9。
- **T-34 三弹**：见 §2 全表；AP/HE 各 33/35 属性、20 同 15 不同；HE 多 FireDescriptor+概率；共享 #94387、Name 'S-53'；AP/HE 池 0=38，MG 池 1=10。
- **标志**：见 §7.3 表（Efficacite 299、Affecte 315、IsSub 31、IsFireAndForget 176、Ignore 44、Interdire 32、TirReflexe 2001、NeedModelChange 141、Guidance 115、Corrected 47、TirIndirect 362）；`FireTriggeringProbability` 568 个（0.1:280、0.05:128、0.3:68、1.0:45…）。
- **缺字段**：PhysicalDamages 缺 92 个非 dep = 75 烟幕（SmokeDescriptor）+ 17 Napalm Bomb；SuppressDamages 缺 126 非 dep（Howitzer 44、SSM 32、Mortar 22、MLRS 17、CIWS 7、Naval AC 2、Smoke Rocket Pod 2）；AngleDispersion 缺 47 全 dep。
- **DescriptorId**：2092 全唯 16B；首 4 字节全 0、字节 8–11 恒 `06000000`。
- **外部证据**：rd_mod 的 EXE 调查（WEAPON_TARGET_SYSTEM.md）确认目标→射程字段映射、Guidance 语义、ProjectileType 0–5 跳转表、IsSubAmmunition 顶甲路径；CLU_DAMAGE_RESEARCH.md 确认 Arme 40/42 步兵列倍率 0、Arme 3=1；arsenal.py 给出 AP 与 ROF 公式。

---

## 12. 不确定 / 未验证（按主题）

- **未解语义**：`Puissance`（noise vs pinning power）、`RayonPinned`、`NoiseDissimulationMalus` 公式、`Level`、`NeedModelChange`、`TempsAnimation`、`RandomDispersion`、`InterdireTirReflexe` 与 TirReflexe 的组合。
- **`EfficaciteSelonPortee`**：距离→AP 的具体曲线与阈值（旧帖“每近 350m AP+1”、伤害 `[(AP−AC)/2]+1` 未在当前版验证）；两个非 KE 例外疑似脏数据。
- **`HitRollRule` 缺字段时的回退**：#34433 没有 hit/move 概率；WhileMoving>Hit 的 #98702/#98792 是否按 0；间接炮是否完全不掷直接命中——均未测。
- **`AffecteParNombre`** 的 `baseDelay×10/count` 只来自工具包，未实机；count 精确定义（HP? 存活人数?）未核。
- **`AngleDispersion` 单位**：推测弧度（0.005×1750=8.75m 合理），未证；若是弧度，0.3 就很大。
- **`IsSubAmmunition` 改 Arme=3** 的完整行为（顶甲/散布/目标资格/伤害归属等）只有静态/EXE 局部证据，未实机；注释也提醒上游分支未穷尽。
- **`Guidance`=0 的 245 个导弹是否全都真能被制导模块正常制导**：rd_mod 说 360 组弹药/导弹模块的 Guidance 配置一致（0 即普通），但本轮未逐枚核对。
- **`DescriptorId` 重复**的后果未验证；导出器如何生成新值未实现。
- **旧资料冲突**：2016 手册的 `Arme−5`、`Level=null`、`Guidance=0 没有制导` 与本库/EXE 调查相矛盾，本档案以数据 + 新版调查为准；Toolkit 的 “rung n → 2n” 与本库直接换算不一致，未解。
- **死亡爆炸 / 燃烧弹药**只确认结构与引用，未实测伤害/压制数值。

---

## 13. 实验规格（全部 `not_run`，交给 lead 的统一测试通道）

> 所有实验都在**复制品**上做（整单位复制或克隆弹药+挂载+炮塔+管理器），不改原版 NDF、不动原版单位。

| ID | 状态 | 改法（复制 T-34/指定单位后） | 预期观察 |
|---|---|---|---|
| **AMM-T1** | not_run | 克隆 #87905：① Arme 44→20（PD 1.0）；② 另一份保持 Arme 44、PD 1.0→2.0 | ① AP 10→16；② AP 10→20。对照 #88202 卡面 16、#85864 Harpoon 卡面 80。若 PD 不改 AP，则公式需改 |
| **AMM-T2** | not_run | 克隆 #87905，PorteeMaximale 与 PorteeMaximaleBateaux 130000→260000；另一份只把 TBA 从无写成 130000 | 对地/对舰 1750→3500m；另一份只多出对直升机 1750m 行，对地仍 1750 |
| **AMM-T3** | not_run | 克隆 #87905，TempsEntreDeuxSalves 10→2（N=1）；另克隆 #81197，NbTir 10→6、Tirs 0.8→0.5、Salves 2→3、Affichage 100→6 | ① 6→30 r/m、实际等待 10→2s；② 周期 5.5s → 65 r/m，一轮 6 发。验证公式与截断 |
| **AMM-T4** | not_run | 克隆 #94387（Hit .40→.80）与两枚克隆弹药，只让 AP 指向克隆规则，HE 仍 #94387 | AP 准确度 40→80%，HE 仍 40%，机枪仍 10%；原规则 66 个用户不变 |
| **AMM-T5** | not_run | 克隆带 `EfficaciteSelonPortee=True` 的 #81250（2A15 Norov），(a) 保留 (b) 删除；300m / 1000m / 最大射程打同一装甲靶 | 若旧帖有理：(a) 近距 AP/伤害更高， (b) 全距离恒定。同时记录卡面是否变 |
| **AMM-T6** | not_run | 克隆带 `AffecteParNombre=True` 的小口径弹；满员 10 人 vs 5 人，比较两次齐射间隔；另删 Bool 对照 | True：5 人时延迟约为 10 人的 2 倍（×10/count）；删掉后固定 |
| **AMM-T7** | not_run | 克隆 #91334 Mk 20 Rockeye II（Arme40/PD1/IsSub=True），Arme 40→3，保持 PD 与 IsSub；打步兵与装甲靶 | 对步兵伤害 0→非 0；对装甲曲线改变；CLUS 仍生效。证明 Arme 行决定矩阵、不能“保留反甲+额外反步兵” |
| **AMM-T8** | not_run | 克隆 #87905，AngleDispersion 0.005→0.05（10×），1750m 打空地；另对 #81194 改 DispersionAtMaxRange 15600→156000 | 前者落点散布明显增大（若弧度：≈8.75m→87.5m@1750m）；后者散布 210→2100m（若米换算） |

额外可选：给 #88202 加 `EfficaciteSelonPortee=True` 看 AP 是否随距离下降；克隆 #87905 改 `SuppressDamages` 100→200 与 `RadiusSplashSuppressDamages` 11050→22100，测压制范围；对 #87906 的 `FireTriggeringProbability` 0.1→1.0 测点燃概率。

---

## 14. 来源

**仓库内/本机**
- `data/ndf/everything.ndfbin` + `core/ndf_explore.py`（本轮 2092 个实例、62 属性、引用图、T-34 链的只读重算）
- `data/reports/schema_reference.json` → `TAmmunition`（62 属性 used/total；本轮一致）
- `docs/modules/01-weapons.md` §TAmmunition（上一轮浅层档案；本轮在它上面补全 62 字段与多项纠错）
- `docs/NDF_WEAPONS.md` §二/§三/§五（Arme 编码表、×7/520、ROF 实例与标本）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.4 / §4.4 / §5（T-34 链、拼装步骤、共享/换算）
- `docs/modules/DEEP_PLAN.md` §2（本档案结构）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md`（ROF 公式、伤害/散布/齐射、AffecteParNombre）
- `…/parameters/values-and-ownership.md`（raw/74.2857142857；Unset 语义）
- `…/parameters/mounts-loadouts.md`（Salves/SalvoStockIndex/EffectTag）
- `…/tutorials/weapons/ammunition.md`、`weapon-editor.md`
- `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md`（目标→射程通道；Guidance/ProjectileType/TirReflexe；EXE 调查）
- `archive/research/rd_mod-src/development/docs/CLU_DAMAGE_RESEARCH.md`（IsSubAmmunition 顶甲；Arme40/42 步兵列 0；Arme3=1）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（TGameplayArmeArmureContainer 65×30）
- `archive/research/rd_mod-src/development/tools/editor/arsenal.py`（ap=(arme−base)×damage 与 ROF 计算）
- `archive/research/rd_mod-src/development/tools/editor/README.md`（Harpoon 80 的穿甲预览对照）
- `archive/research/rd_mod-src/development/docs/FPV.md`（HE Arme3/PD5、HEAT Arme44/PD1=HEAT10）
- `archive/shelved/docs/archive/handover/HANDOVER.md` §12.7–12.9（旧标定；部分已被更新）

**社区网页**
- [WGRD Mod Toolkit — Weapon parameters](https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/weapons/)（ROF 公式等）
- [WGRD Mod Toolkit — Value controls](https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/values-and-ownership/)（换算）
- [WGRD Mod Toolkit — Mounts and loadouts](https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/mounts-loadouts/)
- [ResidentMario — Wargame Internal Values Manual（.tex）](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex)（2016 手册：Arme、Puissance=noise、TempsEntreDeuxTirs/Salves/Fx、Level、Dispersion、FireTriggeringProbability、MissileTimeBetweenCorrections 等；其 −5、Level=null、Guidance=0 说法被本库/EXE 否定）
- [ResidentMario — wargame-data README](https://raw.githubusercontent.com/ResidentMario/wargame-data/master/README.md)（FireTriggeringProbability、RayonPinned unknown、Noise、MissileTimeBetweenCorrections 释义）
- [jeuxvideo 论坛 “Blindage” 帖](https://www.jeuxvideo.com/forums/1-29515-7250-1-0-1-0-blindage.htm)（AP 每 350m +1、伤害 [(AP−AC)/2]+1 的旧帖说法；**未核实**，仅作 AMM-T5 的线索）

**查过但没找到**：没有独立的 “TAmmunition” 逐字段社区文档；grep `TAmmunition` / `Arme` / `PhysicalDamages` / `PorteeMaximale` / `HitRollRule` / `TempsEntreDeuxTirs` / `FireTriggeringProbability` 后，以 Toolkit 的 weapons/mounts/values 文档、rd_mod 的 EXE 调查和 2016 内部手册为最完整的公开信息。

---

## 附：与旧资料/工具包的口径校正

| 说法 | 出处 | 本档案的判断 |
|---|---|---|
| `Arme` 5–34 → AP = Arme−5 | 2016 内部手册 | **错/旧**；实测 Arme−4（#88202 20→16、T-34 44→HEAT10、多个社区标定一致） |
| `Level` 1–3 卡片槽位、不显示=null | 2016 手册 | **与本库不符**：2092 全填 1–5，4/5 只在 DEPRECATED；用途重标为“显示/类型档（推测）” |
| `Guidance` 0 = 没制导 | 2016 手册 | **不对**：0=普通通道；360 个导弹多数 0，rd_mod EXE 调查证实 |
| AP/HEAT strength rung n → displayed peak 2×n | Toolkit weapons.md | 与本库直接换算不符；本档案取 `(Arme−base)×PD`（有卡面对照）；2n 的含义待确认 |
| `Puissance` = 威力 | 旧编辑器的早期误解 | **错**：是 noise/暴露；`PhysicalDamages` 才是爆炸威力 |
| `Salves` 按炮塔索引 | 旧 NDF_WEAPONS | 已被 01-weapons 纠正：是挂载 `SalvoStockIndex`（缺省 0）选池；本档案沿用后者的实测 |
| “共 298 个未被挂载使用，282 完全无人引用” | 旧 01-weapons | **复算一致**；另补 16 个只被死亡爆炸/燃烧用、167 dep 分布 |

---

*档案作者：deep-ammunition（子 Agent）· 2026-12-21 · 只写 `data/modules/deep/TAmmunition.json` 与 `docs/modules/deep/TAmmunition.md`；未启动游戏、未改 NDF；实验状态全部 `not_run`。*
