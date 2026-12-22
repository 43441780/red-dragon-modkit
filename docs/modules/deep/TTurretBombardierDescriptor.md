# TTurretBombardierDescriptor · 投弹炮塔描述符（轰炸机炸弹组，深度档案）

| 项 | 值 |
|---|---|
| 类名 | `TTurretBombardierDescriptor`（投弹炮塔描述符 / 轰炸机炸弹组；旧中文名“炮塔轰炸机描述符”） |
| 规模 | **94** 个实例（id 56851–113435）；**6** 个声明属性，全部 94/94 填充；无未声明属性 |
| 宿主 | **92** 个 `TWeaponManagerModuleDescriptor` → **92** 架固定翼飞机（`TUniteAuSolDescriptor`，Factory 7 / Category 2 / UnitMovingType 6，92/92）；**0** 地面/直升机/舰船 |
| 状态 | `needs_test`（档案完成；9 条实验规格 `BMB-E1..E9` 全部 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（结构/值/引用/共享/分布 100% 数据重算）；`FlyingAltitude`/`FlyingSpeed` 的“载机高度/速度副本、供弹道解算”为**强推断**（94/94 数值相等），引擎读取路径未实测 |
| 档案 JSON | `data/modules/deep/TTurretBombardierDescriptor.json` |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-bombardier` · 2026-12-21 |

## 0. 一句话

**固定翼飞机专用、挂在 `TurretDescriptorList` 里的第 4 种“炮塔”：它不是可转炮塔，而是一个“炸弹投放组”**——1 条炸弹挂载（`TMountedWeaponDescriptor`→`TAmmunition`，`ProjectileType=4` 航空炸弹）+ 1 个 FX 槽数 + `Tag`/`TagIndex` + **从载机 handler 抄下来的 `FlyingAltitude`/`FlyingSpeed`**。没有射界、没有转速、没有待机；**不是地面火炮，T-34 也不用**。

## 1. 它是什么、引擎何时用它

`TWeaponManagerModuleDescriptor.TurretDescriptorList[]` 的四种合法元素之一（TwoAxis 1874、Unit 807、Infanterie 744、**Bombardier 94**），全库 94 个实例只出现在 **92 架固定翼**上（Factory 7、Category 2、UnitMovingType 6 全部 92/92；0 个地面/直升机/舰船宿主）。它是飞机的**炸弹组/投弹炮塔**：`MountedWeaponDescriptorList` 恒为 1 项 → `TMountedWeaponDescriptor` → `TAmmunition`（94/94 `ProjectileType=4`、`TirIndirect=True`、无 `MissileDescriptor`、无制导）。rd_mod 把这类释放门称为 `the bombardier's ballistic release gate`（`datalink/build_data.py` L121 注释）。

- **它没有的东西**（94 例上 0 个出现）：`AngleRotationMax`/`AngleRotationMaxPitch`/`AngleRotationMinPitch`/`AngleRotationBase`/`AngleRotationBasePitch`、`VitesseRotation`、`UnitIdleManagerDescriptor`、`OwnerTurnHisChassisVerticallyToAttack`、`TargetPositionPhysicalPropertyName`/`FlyingTimeAndHitPhysicalPropertyName`。炸弹沿机头方向投放，没有射界/转速参数；本类也不引用 `TTurretSkeletonModuleDescriptor`（92 个宿主中 0 个有 TurretSkeleton）。
- **挂武器**：`MountedWeaponDescriptorList`（94/94 长度 1）→ `TMountedWeaponDescriptor`（`Ammunition`、`EffectTag`、`TirEnMouvement=True`、`SalvoStockIndex`…）→ `TAmmunition`（伤害/散布/弹数/投放节奏都在弹药上；本类不存）。
- **真正的“特色字段”**：`FlyingAltitude`、`FlyingSpeed`。**94/94 分别等于宿主 `TMouvementHandlerAirplaneDescriptor.FlyingAltitude` 与 `.Maxspeed`**；前者还与 `TPositionModuleDescriptor.LowAltitudeFlyingAltitude` **92/92 三处相等**。这两个值像“载机巡航高度/速度”的副本，应是投弹弹道/落点提前量解算的输入（**强相关推断，未实测**，见 BMB-E1）。
- **外观**：`NbFX` = 该炸弹组在宿主 `TDepictionTemplate.Actions` 里 `[EffectTag,'tir',槽]` 的最大槽号（94/94 相符；93 座是 2，A37B #56851 是 1）。**`Tag` 不是外观旋转算子入口**：92 个宿主模板树（主模板+递归 SubDepictions，185 个模板）里 0/94 命中；唯一含 tourelle 的算子 `#77397`（tourelle3）属于同管理器里的 TwoAxis。
- **软绑定**：`TagIndex` 是槽号，== `TMissileCarriageWeaponInfo.WeaponIndex` 93/93（该 info 因此知道炸弹组属于哪座炮塔），也用于逐枚炸弹模型的 `tourelle{TagIndex}_missile_{M}` 物理属性。

```text
Unit_A6_Intruder #20567  (TUniteAuSolDescriptor, Factory 7)
  → Modules["WeaponManager"] TModuleSelector #32399
    → TWeaponManagerModuleDescriptor #45297
        ├ TurretDescriptorList[0] → TTurretBombardierDescriptor #56919     ← 本类
        │     ├ MountedWeaponDescriptorList[0] → #77296 → TAmmunition #91432 'Mk 82 Snakeeye'
        │     ├ FlyingAltitude 39000 / FlyingSpeed 39000   == handler #45298; Position #45212 LowAlt 39000
        │     ├ NbFX 2  ⟷ DepictionTemplate #56918.Actions ['weapon_effet_tag3','tir','1'/'2']
        │     └ Tag 'tourelle2' / TagIndex 2  ⟷ WeaponInfo #77298.W=2；gen #77295 12 条 W=2
        └ Salves[-1,-1,1,-1,…] / SalvoIsMainSalvo [F,F,T,F]
  → Modules["MissileCarriage"] selector #32401 → module #45299
        └ Connoisseur #56921 → WeaponInfos [#77298: W2 / MissileType2 / MountingType2 / Count12]
              Count12 = Salves[2]=1 × NbTirParSalves 12
  → Modules["ApparenceModel"] #32398 → DepictionTemplate #56918
        ├ Actions: ['weapon_effet_tag3','tir','1'] / ['weapon_effet_tag3','tir','2'] → #77162
        └ SubDepictionGenerators[0] #77295 → Missiles[12] (WeaponIndex 2, MissileIndex 1..12)
```

### 与兄弟类的边界（同放在 `TurretDescriptorList` 里）

| 类 | 实例 | 有射界/俯仰? | 有 `VitesseRotation`? | 有 Tag? / Tag→外观算子 | 其他识别字段 | 用途 |
|---|---:|---|---|---|---|---|
| **`TTurretBombardierDescriptor`** | **94** | ❌ | ❌ | 有；**0/94** | `FlyingAltitude`、`FlyingSpeed` | **固定翼炸弹组**（本类） |
| `TTurretTwoAxisDescriptor` | 1874 | ✅ | ✅ | 有；1874/1874 | 角度/转速/Base/BasePitch/idle 管理器 | 可转火炮/导弹炮塔（**地面火炮全在这**） |
| `TTurretUnitDescriptor` | 807 | ✅ | ❌ | 有；仅 1/807 | `OwnerTurnHisChassisVerticallyToAttack` 576 | 固定炮座/挂架（飞机机炮/导弹） |
| `TTurretInfanterieDescriptor` | 744 | ❌ | ❌ | 无 | — | 步兵武器组容器 |

> RTTI：四类同属基类 `TTurretDescriptor@IA@Eugen`（`re_rtti.txt` L9135–9137、L9165–9177）；另有运行期类 `TTurretBombardier@IA@Eugen`。NDF 层字段是各类平铺声明，不继承。

### 与 `TTurretTwoAxisDescriptor` 的逐项关系

| 项 | `TTurretTwoAxisDescriptor` | `TTurretBombardierDescriptor` |
|---|---|---|
| 实例 / 宿主 | 1874 / 1265 管理器、1265 单位（大量地面车辆/舰船/直升机） | 94 / 92 管理器、92 单位（**全是 Fixed-wing**） |
| 声明字段 | 13 | 6 |
| 共有字段 | — | `MountedWeaponDescriptorList`、`NbFX`、`Tag`、`TagIndex`（4 个） |
| 独有 | 角度 5 个、`VitesseRotation`、`UnitIdleManagerDescriptor`、`TargetPosition…`、`FlyingTimeAndHit…` | `FlyingAltitude`、`FlyingSpeed` |
| 入边 | 仅 `TurretDescriptorList` 1874 条 | 仅 `TurretDescriptorList` 94 条 |
| `Tag`→外观算子 | 1874/1874 | **0/94** |
| 典型宿主 | T-34（主/副炮）、2S1、M109、BM-21、M270… | A-6、F-111、F-15E、Tornado、IL-102、A37B…（**T-34 不用**） |

**地面火炮归属核查**（本轮直接查 `WeaponManager → TurretDescriptorList`）：`Unit_2S1_Gvozdika #18640`、`Unit_M109 #19318`、`Unit_BM21_GRAD #18740`、`Unit_2S19_MstaS #18638`、`Unit_2S3 #18643`、`Unit_M270_MLRS #19399`、`Unit_BM_24M #18770` 全部是 `TTurretTwoAxisDescriptor`，**不是本类**。全库没有名字含 “Katyusha / BM-13” 的单位（搜索 0 命中）；`T-34B #19913` / `T-34_85M #19914` / `T-34_85M1 #19915` 全是两座 `TTurretTwoAxisDescriptor`。

## 2. 字段全表（6 个声明属性，全部 94/94 填充）

> 填充数 / 分布均于 2026-12-21 用 `core/ndf.py` 对 `data/ndf/everything.ndfbin` 逐实例重算。声明顺序照 NDF（prop id 959–964）。

| # | 属性 | 类型 | 填充 | 含义（★ 重点核实） | 典型值 / 范围 |
|---:|---|---|---:|---|---|
| 1 | **`MountedWeaponDescriptorList`** | List\<ObjectReference\> | 94 | ★ 唯一挂载数组；**恒为 1 项** → 94 个不同 `TMountedWeaponDescriptor`（0 共享）→ `TAmmunition` | 长度 1:94。A-6 #56919→#77296→#91432 Mk 82 Snakeye；F-111 #57242→#77926→#91860 M117；F-15E #57295→#78025→#91817 Mk 84；IL-102 #57745→#78882→#92584 FAB 500 |
| 2 | **`FlyingAltitude`** | Float32 | 94 | ★ 载机飞行高度（raw）；**94/94 == handler.FlyingAltitude**，且 92/92 == 单位 Position.`LowAltitudeFlyingAltitude` 三处相等 | 52000×36、39000×34、26000×21、78000×2、65000×1；F-111=39000、F-15E=52000、IL-102=26000 |
| 3 | **`FlyingSpeed`** | Float32 | 94 | ★ 载机飞行速度（raw）；**94/94 == handler.Maxspeed**（/52 = 600/750/900/1000 km/h）；不是弹药 FX（`FX_vitesse_de_depart`=30000）或 `VitesseCombat` | 52000×31、39000×27、46800×20、31200×16；F-111=52000、A-6=39000、A37B=31200 |
| 4 | **`NbFX`** | Int32 | 94 | ★ 该炸弹组使用的**特效槽数**；== 宿主 Actions 里 mount.EffectTag 的最大槽号 94/94（槽集合 {1}:1、{1,2}:93；全 `tir`） | 2×93；**1×1**（A37B #56851，EffectTag=weapon_effet_tag1，Actions 只有槽1） |
| 5 | **`Tag`** | TableString | 94 | ★ `tourelleN`；94/94 == `tourelle`+TagIndex；**不绑外观算子**（0/94 命中 OperatorId） | tourelle2×90、tourelle3×3、tourelle1×1（A37B #56851） |
| 6 | **`TagIndex`** | UInt32 | 94 | ★ 1 基槽号；== `TMissileCarriageWeaponInfo.WeaponIndex` 93/93；== `tourelle{W}_missile_{M}` 的 W；**≠ 列表下标**（24/94 不符）；管理器内唯一 | 2×90、3×3、1×1。A-6 #56919 在 [0] 但 TI=2；L15M #57930/#57931 TI=2/3 |

**额外取值**：
- `(FlyingAltitude, FlyingSpeed)` 14 种组合：52000|52000 18、39000|39000 12、52000|46800 12、39000|31200 11、26000|39000 9、26000|52000 8、39000|46800 6、39000|52000 5、52000|39000 4、26000|31200 3、52000|31200 2、78000|39000 2、26000|46800 1、65000|46800 1。
- 78000 的两架：`Unit_Avia_28 #20574`、`Unit_H5_NK #20672`；65000 的一架：`Unit_Mirage_F1AZ_SA #20759`。
- `TagIndex` 24 个 ≠ 下标+1 的实例/24 个管理器（例：A-6、Avia_28、F-111Cs、F4Ds、H5_NK、J2、L29、Mig17F、Mig25P…）；90 个管理器只有 1 座本类（多位于列表 [1]），2 个有 2 座。
- 所有 93 个写了 `SalvoStockIndex` 的挂载，其 `SalvoStockIndex_ForInterface` 同值（93/93）；未写的 1 个是 A37B #56851 的 mount #77163。

### 2.1 重点核实结论

#### A. 它只属于固定翼：不是“炮兵间接射击”

- 92 个宿主 92/92 `Factory=7`（空军）、`Category=2`、`UnitMovingType=6`、`ManageUnitOrientation=True`；年份 1952–1992；23 个国家。
- 0 个地面车辆/坦克/直升机/舰船宿主。旧 `docs/NDF_WEAPONS.md` L334 的“炮兵间接射击”错误；`TTurretTwoAxisDescriptor` 才是地面炮兵（2S1/M109/BM-21/2S19/2S3/M270/BM-24M）。
- 典型宿主：A-37B、A-4、A-5、A-6、A-7、AV-8、Alpha Jet、Avia 28、BAC Strikemaster、CF-18、CF-104、Canberra、Cheetah E、Etendard、F-104G、F-111 系列、F-15E、F-16 系列、F-35 Draken、F-4 系列、F-5 系列、F-86、FA-18A、G91、Harrier、Hawk 51、H5、IL-102、J22、J2、J35F、J7C、J7H、Jaguar、Kfir、L15M、L-29/L-39、Lansen、Lavi、MB339、MiG-17/21/23BN/25/29、Mirage 5/F1/III、N62、NF5、NJ22、Q5I、Saab Viggen、Su-22M4、Su-24MP、Su-7、Tornado、Vampire、Yak-38、Canadair Starfighter、Mirage IIIE2Z 等（完整 94 条见 JSON `instances`）。

#### B. `FlyingAltitude` / `FlyingSpeed` = 载机 handler 的副本（94/94）

| 比较 | 结果 |
|---|---|
| Bombardier.FlyingAltitude == 宿主 handler.FlyingAltitude | **94/94** |
| == 单位 Position.LowAltitudeFlyingAltitude | **92/92**（`tourelle` 的 bomblet 都三处相等；本批无 JH7 例外） |
| Bombardier.FlyingSpeed == 宿主 handler.Maxspeed | **94/94** |
| FlyingSpeed vs 单位 `VitesseCombat` | 不等（A-6：39000 vs 16900） |
| FlyingSpeed vs `TAmmunition.FX_vitesse_de_depart` | 不等（70 份炸弹全 30000） |

- 分布：FlyingAltitude 5 档、FlyingSpeed 4 档，正好是 handler 的档位（`TMouvementHandlerAirplaneDescriptor` 279 架的 Maxspeed 6 档、FlyingAltitude 5 档；本批出现 4/5 档）。
- **结论（推测，未实测）**：二者是供投弹弹道/落点解算用的“载机高度/速度”副本（rd_mod 称该类为 ballistic release gate）。改高度时三处一起改（handler、Bombardier、Position）；改速度时 handler.Maxspeed 与 Bombardier.FlyingSpeed 一起改。**只改单边是否生效/是否被引擎忽略，未测（BMB-E1）**。
- 单位换算：FlyingSpeed raw /52 = km/h（31200→600、39000→750、46800→900、52000→1000；来自 handler.Maxspeed 的既有口径）；FlyingAltitude 的 /52 与 /74.2857 两说见 `TMouvementHandlerAirplaneDescriptor` 深档，别靠“米”互算。

#### C. `NbFX` = 该炸弹组的 Actions 槽上限（94/94）

- 分布 2×93、1×1。唯一 1：`Unit_A37B_ROK #20558` 的 `#56851`（`TagIndex=1`、`EffectTag=weapon_effet_tag1`、模板 #56850 只有 `['weapon_effet_tag1','tir','1']`）。
- 94/94 最大槽号 == NbFX；槽集合完整为 `{1}:1`、`{1,2}:93`；动作类型全部 **`tir`**（0 个 `tir_c`，与 94 个挂载全部没有 `TirContinu` 一致）。
- 94 座全部只有 **1 个挂载**，但 93 座 NbFX=2 → **NbFX 不是挂载数/炸弹数**。改它要同步 Actions 的 `[EffectTag,'tir',槽]` 键。
- 挂载 `EffectTag` 分布：`weapon_effet_tag3` 90、`weapon_effet_tag4` 3、`weapon_effet_tag1` 1。**不要用 TagIndex 顺推**：TagIndex=2→tag3、3→tag4、1→tag1。

#### D. `Tag`/`TagIndex`：填 tourelleN，但 **Tag 不绑外观算子**；TagIndex 是槽号

- `Tag` 94/94 == `'tourelle'+TagIndex`；同管理器内 TagIndex 不重复（92/92）。
- **Tag→外观**：92 个宿主的 ApparenceModel → Depiction → DepictionTemplate 主模板 + 递归 SubDepictions（185 个不同模板）的 Operators 里，没有任何 Bombardier Tag 命中（**0/94**）。全部 operators：92 SetToPose、469 Hinge、92 MovementSound、92 SkeletalAnimation(biped)、**3 个 `TCosmeticTurretOperatorDesc #77397`（OperatorId='tourelle3'，Avia_28/H5_NK/IL-102，属于它们的 TwoAxis #...TagIndex=3）**。与 TwoAxis 的 1874/1874 完全相反。
- 因此：改 Tag 不会换转轴/限位；本类也没有角度字段可对账。不要克隆 `TCosmeticTurretOperatorDesc`。
- **TagIndex 不是数组下标**：24/94 实例（24 个管理器） ≠ 下标+1。例：`Unit_A6_Intruder #20567` 的唯一炮塔 `#56919` 在 `TurretDescriptorList[0]` 却 `TagIndex=2`；`Unit_Avia_28 #20574` 的 `#56972` 同理；A37B 是 `[0]→1`、`[1]→2`。
- **TagIndex 是槽号**：`TMissileCarriageWeaponInfo.WeaponIndex` 93/93 命中本类某座 TagIndex；`TMissileCarriageSubDepictionMissileInfo.WeaponIndex` 与 selector 的 `PhysicalProperty='tourelle{TagIndex}_missile_{M}'` 也用它。改它要同步 `Tag`、`WeaponInfo.WeaponIndex`、generator 的 MissileInfo.WeaponIndex 与 selector 的 PP。
- 注：`data/reports/schema_reference.json` 里 `Tag` 的 samples `15233/15234/15443` 是**字符串表下标**（→tourelle1/tourelle2/tourelle3），真实值是 tourelleN。

#### E. 挂载与弹药：全是不制导航空炸弹

**94 个 `TMountedWeaponDescriptor`（本类独占）**

| 字段 | 填充 | 值 |
|---|---:|---|
| `Ammunition` | 94 | → 70 份不同 `TAmmunition`（12 份共享，36 个挂载）；全为炸弹 |
| `EffectTag` | 94 | weapon_effet_tag3 90、tag4 3、tag1 1 |
| `TirEnMouvement` | 94 | 全 True |
| `SalvoStockIndex` | 93 | 2:85、1:5、3:3；未写 1（A37B #77163 → 0） |
| `SalvoStockIndex_ForInterface` | 93 | 与 `SalvoStockIndex` 同值 93/93 |
| `AnimateOnlyOneSoldier` | 93 | 全 True；缺的 1 个 = #77163 |
| `TirContinu` | **0** | 全不写（Actions 全是 tir） |

**70 份炸弹 `TAmmunition`（94 个挂载的去重）**

- 全部：`ProjectileType=4`、`TirIndirect=True`、`PorteeMaximale=260000`（/74.2857 = 3500 m）、`WeaponCursorType=7`、`Level=3`；无 `MissileDescriptor`、无 `Guidance` → **全为非制导炸弹**。
- 类别（按 `TypeArme`）：**HE Bomb 32 份**、**AT Cluster Bomb 20 份**（20/20 `IsSubAmmunition=True`）、**Napalm Bomb 16 份**（`PhysicalDamages` 缺省）、**Retarded HE Bomb 2 份**（Mk 82 Snakeye）。
- `Arme`（= `TGameplayArmeArmureContainer` 的行号，不是 AP）：3×50（HE/Napalm/Retarded）、40×15、41×2、42×2、44×1（AT Cluster：Rockeye II、RBK-500、BL-755、CBU-24、CBU-87、250-1、TAL-2、BK90 Mjölner、BLG-66 Beluga、IBL-755）。
- `NbTirParSalves`：1–30（按 94 挂载：2×28、4×26、8×11、6×10、12×4、1×4、5×4、3×3、25/14/10/30 各 1）；`NbrProjectilesSimultanes` 1–7（1×46、2×41、3×3、4/5/6/7 各 1）；`AffichageMunitionParSalve == NbTirParSalves` 70/70。
- `TempsEntreDeuxTirs=0.2` 70/70、`TempsEntreDeuxSalves=5.0` 70/70、`AngleDispersion=0.01` 69/0.02 1、`SuppressDamages` 600×34 / 300×20 / 150×16；`PhysicalDamages`：HE 10–30（Mk 84 / FAB 1000=20，3000-2=30）、Napalm 缺省；`IsSubAmmunition=True` 的 20 份全是 AT Cluster Bomb。
- 代表性弹药：`#91432 Mk 82 Snakeye`（Retarded HE，PD10，NbTir12，NPS4，#91334 Mk 20 Rockeye II 集群弹 PD1、IsSub=True）、`#91860 M117`（PD12、12/2）、`#91817 Mk 84`（PD20、4/2）、`#92584 FAB 500`（PD15、14/7）、`#92513 3000-2`（PD30、1/1）、`#92561 FAB 500`（最热共享，7 个挂载）。
- **共享**：94 个挂载 → 70 份弹药，12 份共享：`#92561` 7、`#91442` 5、`#91745` 4、`#91762` 3、`#92394` 3，`#91380/#91817/#91834/#92150/#92381/#92617/#93242` 各 2。**改弹药（含其内 HitRollRule/FireDescriptor）必须克隆**。
- 这些炸弹弹药也**只被这 94 个 Bombardier 挂载使用**（没有别的炮塔类挂载引用它们）。

#### F. `TMissileCarriageWeaponInfo.MountingType=2` 的镜像：93 条 / 91 单位 / 93 座炮塔

- 全库 `MountingType=2` 的 `TMissileCarriageWeaponInfo` 恰 **93** 条，全部 `MissileType=2`；分布在 **91 个单位**（A37B 与 L15M 各 2 条 → 2 个双 Bombardier 单位）。
- **93/93** `WeaponIndex` 都能在宿主 `TurretDescriptorList` 里匹配到一座 Bombardier 的 `TagIndex`；**93/93** `Count == Salves[SalvoStockIndex（缺省 0）] × NbTirParSalves`。例：A-6 `#77298` C12 = `Salves[2]1 × 12`；J35F `#78990` C8 = `Salves[2]2 × 4`（唯一 Salves 不为 1 的 Bombardier）；其余 91 条 Salves[stock]=1。
- 91 个有 MissileCarriage 的单位中 **90** 个有 `SubDepictionGenerators`；被覆盖的 **92 条** MT2 info 的 generator `Missiles` 都含同 `WeaponIndex` 的 `MissileIndex=1..Count`（92 条 Count 合计 463；90 个生成器共 555 条 MissileInfo，含非炸弹组）。
- **缺口 1**：`Unit_Canberra_BI_SA #20588` 有 info `#77597`（W2 M2 MT2 C8），但模板 `#57071` 没有 generator → 无逐枚炸弹模型。
- **缺口 2**：`Unit_H5_NK #20672` 的 `#57699` 没有 `MissileCarriage` 模块（92 个宿主中唯一；其 Modules 少 MissileCarriage 键，共 26 keys）→ **没有 MT2 info、没有 generator**。因此 94 座 Bombardier − 93 条 info = 这一座；93 条 info 的宿主是 91 个单位（不是 93）。
- `MissileCarriage` 不是本类的 ObjectReference；`WeaponInfo.WeaponIndex` 是软连接；`Count` 是玩法弹数的镜像（不是备用弹池）。`Count` **不包含** `NbrProjectilesSimultanes`。

#### G. 引用与共享

- **入边**（全库 ObjectReference 递归）：仅 `TWeaponManagerModuleDescriptor.TurretDescriptorList` 94 条 → 94 个不同实例各 1 次、0 共享；列表下标 [1]68/[0]20/[2]6；92 个管理器 ↔ 92 单位（1:1）。无其它类/字段引用。
- **出边**：仅 `MountedWeaponDescriptorList` 94 → 94 个不同 `TMountedWeaponDescriptor`（各 1 次、0 共享）。
- **共享**：本类实例 0 共享；挂载 0 共享；弹药 12 份共享（见上）；`Tag`/`TagIndex` 是值不是引用。
- 管理器混编（92 个 = 212 座炮塔，本类 94）：纯 Bombardier 15（15 座）；+Unit 74（190 座，本类 76）；+TwoAxis 2（4 座，本类 2：Avia_28 #20574、H5_NK #20672）；+TwoAxis+Unit 1（IL-102 #20678，3 座）。每管理器本类 1:90、2:2（A37B #20558、L15M #20703）。

## 3. 引用关系（全库扫描）

```
入边（指向本类）：
  TWeaponManagerModuleDescriptor.TurretDescriptorList[]  94 条 → 94 座（每座 1 次，0 共享）
     ├ 92 个 TWeaponManagerModuleDescriptor → 92 个 TUniteAuSolDescriptor（1:1）
     └ 无其它类 / 无 TMissileCarriageWeaponInfo 的 ObjectReference 边

出边（本类指向）：
  MountedWeaponDescriptorList[] → TMountedWeaponDescriptor  94 条 → 94 个不同挂载（每挂载 1 次，0 共享）
     └ TAmmunition  94 条 → 70 份不同弹药（12 份共享）

软绑定（不是 ObjectReference，图工具扫不到）：
  TagIndex  ⇄  TMissileCarriageWeaponInfo.WeaponIndex（93/93）
  TagIndex  ⇄  TMissileCarriageSubDepictionGenerator.Missiles[].WeaponIndex / MissileIndex=1..Count
            ⇄  TDepictionMissileSelector.PhysicalProperty = 'tourelle{TagIndex}_missile_{M}'
  TagIndex  ⇄  Tag 字符串后缀（94/94）
  mount.EffectTag + 槽  ⇄  TDepictionTemplate.Actions 键 [EffectTag,'tir',槽]（最大槽==NbFX 94/94）
  FlyingAltitude/FlyingSpeed  ⇄  TMouvementHandlerAirplaneDescriptor.FlyingAltitude/Maxspeed（94/94）
                              ⇄  TPositionModuleDescriptor.LowAltitudeFlyingAltitude（FlyingAltitude 92/92）
  Tag  ⇄  Operators[].OperatorId：0/94（不绑定）
```

## 4. 具体样本链（均从 everything.ndfbin 直接读出）

| 单位（id） | manager | Bombardier（Tag/TI、列表位置、NbFX、alt/spd） | 挂载 → 弹药 | MissileCarriage / generator |
|---|---|---|---|---|
| **A-6 Intruder** #20567 | #45297 | #56919（tourelle2/2，[0]，NbFX2，39000/39000） | #77296 → #91432 Mk 82 Snakeye（PD10，NbTir12，NPS4） | info #77298 W2/M2/MT2/C12；gen #77295 12 条 W2 |
| **F-111_Aardvark** #20612 | #45631 | #57242（tourelle2/2，[0]，NbFX2，39000/52000） | #77926 → #91860 M117（PD12，NbTir12，NPS2） | info #77928 W2/M2/MT2/C12；gen #77924 12 条 |
| **F-15E** #20619 | #45682 | 列表 = [Unit #57294(1), **#57295 Bomb(2)**, Unit #57296(3)]；alt/spd 52000/52000 | #78025 → #91817 Mk 84（PD20，NbTir4，NPS2） | info #78028 W2/M2/MT2/C4（另有 #78029 W3/M1/C4）；gen #78023 = W2×4 + W3×4 |
| **IL-102_URSS** #20678 | #46101 | 列表 = [Unit #57744(1), **#57745 Bomb(2)**, TwoAxis #57746(3)]；NbFX2，26000/39000 | #78882 → #92584 FAB 500（PD15，NbTir14，NPS7） | info #78885 W2/M2/MT2/C14；gen #78878 14 条；模板 Operators 有 tourelle3（属 TwoAxis） |
| **A37B_ROK** #20558 | #45215 | **#56851**（tourelle1/1，[0]，**NbFX1**，无 stock→0，39000/31200）；**#56852**（tourelle2/2，[1]，NbFX2，stock2） | #56851→#77163→#91334 Mk 20 Rockeye II（PD1，NbTir2）；#56852→#77164→#91335 Mk 82 Snakeye（PD10，NbTir2） | 两条 MT2 info：#77168 W1/C2、#77169 W2/C2（另有 #77170 W3/M1/C2）；gen #77160 6 条 = W1×2+W2×2+W3×2 |
| **L15M** #20703 | #46278 | 列表 = [Unit #57929(1), **#57930 Bomb(2)**, **#57931 Bomb(3)**]；39000/52000 | #57930→#79236→#92561 FAB 500（NbTir2）；#57931→#79237→#91762 BL-755（NbTir2） | info #79239 W2/C2、#79240 W3/C2；gen #79234 4 条；SalvoIsMainSalvo 两个 True |
| **H5_NK** #20672 | #46060 | #57699（tourelle2/2，[0]，NbFX2，78000/39000） | #78792 → #92513 `3000-2`（PD30，NbTir1） | **无 MissileCarriage、无 info、无 generator**（94 座中唯一无 info） |
| **Canberra_BI_SA** #20588 | #45455 | 列表 = [Unit #57072(1), **#57073 Bomb(2)**]；NbFX2，39000/39000 | #77595 → #91623 Mk 83（PD15，NbTir8，NPS2） | info #77597 W2/M2/MT2/C8；**无 generator**（模板 #57071） |

- 其它典型：**F-16** #20623、**F-16A Netz** #20632、**Tornado IDS** #20823、**Su-24MP** #20799、**Mirage F1CT** #20760、**MiG-29_CZ** #20750、**F-4EJ Kai** #20645（TagIndex3）、**CF-104 NO** #20583（TagIndex3）、**Avia 28** #20574（78000，TwoAxis 同管理器）、**Mirage F1AZ SA** #20759（65000）。
- **T-34 不用本类**：`Unit_T34_85M #19914` → `WeaponManager #41579` → `[#53659, #53660]` 两座 `TTurretTwoAxisDescriptor`；T-34B #19913、T-34_85M1 #19915 同样。

## 5. 在 `/unit` 对象页与拼装里怎么用

**查看路径**：单位 → `Modules['WeaponManager']`（TModuleSelector）→ `.Default`（`TWeaponManagerModuleDescriptor`）→ `TurretDescriptorList[i]` → 本类对象页。子模块只有 `MountedWeaponDescriptorList[1]` → `TMountedWeaponDescriptor` → `Ammunition` → `TAmmunition`。没有 `UnitIdleManagerDescriptor`、没有角度子对象。

**模板选择**

| 目的 | 模板（对象 #） | 关键值 |
|---|---|---|
| 单炸弹组（最干净） | **A-6 Intruder #56919**（manager #45297） | tourelle2/2、NbFX2、39000/39000、mount #77296→#91432 Mk 82 Snakeye |
| 单炸弹组（HE 大弹） | **F-111 #57242**（manager #45631） | NbFX2、39000/52000、mount #77926→#91860 M117 |
| 混编示例（Unit+Bomb+Unit） | **F-15E #57295** | 列表 [Unit1, Bomb2, Unit3]；Bomb TI=2 |
| 两座炸弹组 | **A37B #56851/#56852**；**L15M #57930/#57931** | TI 1/2 与 2/3；各自 mount/ammo/WeaponInfo |
| 不要照抄（边界） | A37B **#56851**（NbFX1/无stock）、H5_NK **#57699**（无 MC/generator）、Canberra **#57073**（无 generator） | 见坑 |

**步骤**

1. `/unit`：单位 → WeaponManager → 管理器 → `TurretDescriptorList[i]` → 本类页面（直属 6 属性可改）。
2. **克隆**：炮塔 → 每个 `TMountedWeaponDescriptor`（94 挂载 0 共享，但克隆单位/炮塔时不克隆挂载会共用）→ `Ammunition`（94 挂载 → 70 份，12 份共享；最热 #92561 7 处）。改伤害/散布/弹数/投放节奏都在 `TAmmunition`（`NbTirParSalves`、`NbrProjectilesSimultanes`、`TempsEntreDeuxTirs/Salves`、`PhysicalDamages`、`Arme`、`IsSubAmmunition`、`FireDescriptor`…），并记得它内部的共享引用（HitRollRule 等）也要克隆。
3. 设 `mount.EffectTag`：必须是宿主 `DepictionTemplate.Actions` 里已有键 `[EffectTag,'tir',槽]`；`NbFX` 填该 EffectTag 的最大槽号（原版 94/94；93 个 2、1 个 1）。**不要按挂载数或炸弹数填 NbFX**。本类没有 `TirContinu`，动作全是 `tir`。
4. `Tag` 写 `tourelle{TagIndex}`（94/94）；`TagIndex` 取管理器内跨四类炮塔唯一的槽号（≠ 列表下标；A-6 #56919 在 [0] 却是 2）。常用 2。同步 `TMissileCarriageWeaponInfo`：`WeaponIndex=TagIndex`、`MissileType=2`、`MountingType=2`、`Count=Salves[stock]×NbTirParSalves`（93/93）；再同步 generator `Missiles[]`：同 `WeaponIndex`、`MissileIndex=1..Count`（92/93）。改 `TagIndex` 还要改 selector 的 `tourelle{W}_missile_{M}`。
5. 备弹：挂载 `SalvoStockIndex`（缺省 0）→ 管理器 `Salves[29]`；原版 93 个写了（2:85、1:5、3:3），1 个未写（A37B #56851→Salves[0]）。`SalvoStockIndex_ForInterface` 同值 93/93。多数池 `Salves[2]=1`，所以 Count 通常 == NbTirParSalves（例外 J35F：Salves[2]=2×NbTir4=Count8）。**改 Salves/NbTir 要同步 Count 与 generator 的 Missiles 条数**；Count 不含 `NbrProjectilesSimultanes`。
6. `FlyingAltitude`/`FlyingSpeed`：照抄 handler 的 `FlyingAltitude`/`Maxspeed`（94/94 原版等值）。改高度时 handler.FlyingAltitude + Bombardier.FlyingAltitude + 单位 `Position.LowAltitudeFlyingAltitude` 三处一起改（92/92 原版等值；Position 是共享对象，先克隆）；改速度时 handler.Maxspeed + Bombardier.FlyingSpeed 一起改。别把它们当弹药 FX/弹速。
7. 不要往本类加 TwoAxis 的角度/转速/待机字段或 `OwnerTurnHisChassisVerticallyToAttack`（94 例 0 个有；别类未注册字段在 rd_mod 构建器会被拒）。不要为改 Tag 去克隆 `TCosmeticTurretOperatorDesc`。
8. 要加第二种炸弹：开第二座 Bombardier（学 A37B TI1+2 或 L15M TI2+3），不要往单座的 `MountedWeaponDescriptorList` 塞第二项（原版 0 例；BMB-E4 未测）。
9. 要加制导炸弹/导弹：**不要用本类**（rd_mod：Bombardier 不能发射 type-5 制导弹药），用 `TTurretUnitDescriptor`（F-117 #57248 模板：80°、±30°、NbFX2、OwnerTurn=True；改 ±90° 时把 OwnerTurn 关掉）。
10. 替换回管理器的 `TurretDescriptorList`，保存/校验；同步（或确认）该机 `MissileCarriage.WeaponInfos` 与 generator。原版 `Count` 与模型数不一致会出问题（EXP-02 的经验只适用于导弹组；炸弹组同链）。

## 6. 坑（Pitfalls）

1. **误作地面炮兵/“曲射炮”**：92/92 宿主是 Factory 7 固定翼；2S1/M109/BM-21/2S19/2S3/M270/BM-24M 全部是 `TTurretTwoAxisDescriptor`；T-34 两座也全是 TwoAxis。旧 `NDF_WEAPONS.md` L334 已纠正。
2. **拿本类投 type-5 制导弹药**：rd_mod 2026-12-10 日志 L19 与 `datalink/build_data.py` L112–127 明说 IL-102 原生 Bombardier 炮塔不能投放 type-5 制导弹药，改用 F-117 的 `TTurretUnitDescriptor #57248`（同 `tourelle2`/`weapon_effet_tag3` 锚点，±90°、OwnerTurn=False）。
3. **搬双轴/固定炮座的字段**：本类没有射界/俯仰/转速/Base/BasePitch/idle/OwnerTurn/TF 对；94 例 0 个出现。rd_mod 实测往别的炮塔类写未注册字段会被构建器拒绝（VitesseRotation→TTurretUnit 先例）。
4. **只改 FlyingAltitude/FlyingSpeed 一边**：原版 94/94 等于 handler；FlyingAltitude 还 92/92 与 Position 三处相等。高度三处一起改、速度连同 handler.Maxspeed 一起改；只改一边效果未知（BMB-E1）。
5. **把 FlyingSpeed 当弹速/FX**：`TAmmunition.FX_vitesse_de_depart` 70 份炸弹全是 30000；`VitesseCombat` 如 A-6 16900；FlyingSpeed=31200–52000 只等于 handler.Maxspeed。旧 FIELD_GLOSSARY 的“炮兵/飞机弹丸飞行速度”没有数据支持。
6. **把 Tag 当外观算子入口**：94/94 不命中任何 OperatorId；唯一 tourelle3 算子 #77397 属于 TwoAxis（IL-102/Avia_28/H5_NK）。改 Tag 不会转炮塔；也不要照双轴去同步 `TCosmeticTurretOperatorDesc` 的限位。
7. **把 TagIndex 当数组下标/乱填**：24/94 不符（A-6 #56919 在 [0] 但 TI=2）。它是 `WeaponInfo.WeaponIndex`（93/93）与 `tourelle{W}_missile_{M}` 的槽号；管理器内跨四类炮塔唯一。改它要连带 Tag / WeaponInfo / generator.WeaponIndex / selector PP。
8. **凭 TagIndex 推 EffectTag**：TI=2→`weapon_effet_tag3`、TI=3→`tag4`、TI=1→`tag1`。照模板 Actions 实测，别猜 `tourelle2→tag2`。
9. **凭挂载数填 NbFX**：94 座全是 1 挂载，93 座 NbFX=2；NbFX == Actions 最大槽号 94/94。唯一 1 是 A37B #56851（Actions 只有槽1）。
10. **以为一架只有一座 Bombardier**：A37B（TI1+2）、L15M（TI2+3）各两座；各自 mount/ammo/WeaponInfo/generator 分组。加多种炸弹优先加第二座（原版 0 个双挂载先例）。
11. **直接改共享炸弹弹药**：94 挂载→70 份，12 份共享、36 挂载受影响（#92561 7、#91442 5、#91745 4、#91762/#92394 3，其余 7 份各 2）。克隆挂载后必须克隆 Ammunition（以及它内部的 HitRollRule/FireDescriptor 等）再改。
12. **只改 Salves 不改 Count/generator（或反之）**：Count = Salves[stock]×NbTirParSalves（93/93），不是备用池，也不含 NPS。例 A-6 #56919：1×12=12，gen 12 条；改 Salves/NbTir 要同步 Count 和 generator 的 MissileIndex 1..Count（若 W 变了还要改 selector PP）。
13. **拿 H5_NK 或 Canberra 当标准模板**：H5_NK #57699 没有 MissileCarriage（92 宿主唯一无 MC）、无 info、无 generator；Canberra #57073 有 info #77597 但模板 #57071 无 generator。可能是原版漏配或特例；复刻炸弹显示请用 A-6/F-111/F-15E。
14. **照 A37B #56851 抄可选字段**：mount #77163 未写 SalvoStockIndex / SalvoStockIndex_ForInterface / AnimateOnlyOneSoldier，默认走 Salves[0]=1；它是全库唯一 TagIndex=1/NbFX=1 的 Bombardier。其余 93 座都写 stock、AnimateOnlyOneSoldier=True，NbFX=2。
15. **乱给炸弹挂载补 TirContinu=True / tir_c**：94 挂载全无 TirContinu（0/94），Actions 全是 `tir`。改前先确认 Actions 有 tir_c 键（原版攻击机机炮/导弹才有）。

## 7. 证据（数据重算）

- **类/属性**：class_id=154；声明 6 属性（prop id）：NbFX 959 Int32、MountedWeaponDescriptorList 960 List、Tag 961 TableString、TagIndex 962 UInt32、FlyingAltitude 963 Float32、FlyingSpeed 964 Float32。94 实例（56851–113435），每个恰有 6 属性，填充 94/94，0 未声明/0 未用。与 `schema_reference.json` objects=94/props=6 一致；Tag samples 15233/15234/15443 是字符串表下标。
- **入边**：全库递归 ObjectReference → 94 条，全来自 `TWeaponManagerModuleDescriptor.TurretDescriptorList`（[1]68/[0]20/[2]6），94 目标各 1 次、0 共享、92 管理器、92 单位；无其它类。
- **出边**：仅 `MountedWeaponDescriptorList` 94 → 94 个不同挂载（各 1 次、0 共享），长度全 1；这 94 挂载入边仅本类。
- **宿主**：92 个单位，Factory7 92/92、Category2 92/92、UnitMovingType6 92/92、ManageUnitOrientation=True 92/92；年份 1952–1992；23 国（US10/URSS8/TCH6/ANZ5/SA5/RDA5/FR4/HOL4/ISR4/UK4/YUG4/CHI4/ROK3/NK3/FIN3/NOR3/ITA3/DAN3/POL3/RFA2/CAN2/JAP2/SWE2）。
- **混编**：纯 B 15（15 座）；B+Unit 74（190 座，B76）；B+TwoAxis 2（4 座，B2）；B+TwoAxis+Unit 1（3 座，B1）。合计 92 管理器/212 座/本类 94；每管理器 1:15、2:34、3:43；B 数 1:90、2:2。
- **Tag/TagIndex**：tourelle2×90、tourelle3×3、tourelle1×1（TI 同）；Tag='tourelle'+TI 94/94；TI 唯一 92/92；TI≠下标+1 24/94（24 管理器）。
- **Tag→算子**：92 宿主模板树 185 模板 Operators 中 Bombardier Tag 命中 0/94；tourelle3 #77397 3 次（Avia_28/H5_NK/IL-102 的 TwoAxis）。其它 operator：92 SetToPose、469 Hinge、92 MovementSound、92 SkeletalAnimation(biped)。
- **NbFX**：94/94 == Actions[EffectTag,'tir',槽] 最大槽号；槽集合 {1}:1、{1,2}:93；全 tir。
- **挂载**：Ammunition94、EffectTag94（tag3 90/tag4 3/tag1 1）、TirEnMouvement=T 94、SalvoStockIndex 93（2:85/1:5/3:3/未写1）、ForInterface 同、AnimateOnlyOneSoldier=T 93、TirContinu 0。
- **弹药**：94→70 份，全 ProjectileType=4、TirIndirect=T、PorteeMaximale=260000、无 MissileDescriptor/Guidance；类型 HE32/AT Cluster20（IsSub=True）/Napalm16（PD 缺）/Retarded HE2；Arme 3×50、40×15、41×2、42×2、44×1；Tir 1–30、NPS 1–7；Affichage==NbTir 70/70；Temps 0.2/5.0；dispersion 0.01×69/0.02×1；Suppress 600×34/300×20/150×16。
- **共享弹药**：36 挂载落在 12 份共享弹药：92561 7、91442 5、91745 4、91762 3、92394 3，其余 7 份各 2；58 份独占。全部 70 份只被这 94 挂载引用。
- **MT2**：全库 93 条（全 MissileType2），91 单位；93/93 WeaponIndex↔TagIndex、93/93 Count==Salves×NbTir；90/91 MC 单位有 generator；92 条 info 被 generator 1..Count 覆盖（Count 合计 463；90 gen 共 555 MissileInfo）；缺 Canberra；H5_NK 无 MC→无 info（94 座/93 info）。
- **FlyingAltitude/Speed**：94/94 == handler.FlyingAltitude/Maxspeed；FlyingAltitude 92/92 与 Position 三处相等；分布 5 档/4 档；78000=Avia_28/H5_NK；65000=Mirage_F1AZ_SA。
- **TwoAxis/Unit 对照**：TwoAxis 1874（Tag→operator 1874/1874、有角度/转速/idle）；Unit 807（OwnerTurn 576、Tag→operator 1/807）；本类 94 全无角度/转速/OwnerTurn、Tag→operator 0/94。
- **rd_mod**：datalink 日志 L19；build_data.py L112–127 注释（bombardier's ballistic release gate cannot launch type-5 guided munitions；克隆 #57248）；configure_kj2000_source.py L24–29（KJ-2000 删 2 座 TTurretBombardier 供体）。
- **RTTI**：re_rtti.txt L9135–9137 / 9165–9177（TTurretDescriptor 基类、TTurretBombardierDescriptor、TTurretBombardier、4 类 sibling）。
- **旧档**：NDF_WEAPONS L334 “炮兵间接射击”被订正；01-weapons L3 本类不在范畴（只出现入边）；00-overview/02-defense 0 命中；FIELD_GLOSSARY L316 释义无数据支持。

## 8. 实验规格（全部 `not_run`；子 Agent 不启动游戏）

| id | 改法（摘要） | 预期 / 判读 |
|---|---|---|
| **BMB-E1** | 复制 `Unit_F111_Aardvark #20612`：A 只改 Bombardier #57242.FlyingAltitude 39000→78000；B 只改 FlyingSpeed 52000→31200；C 只改 handler #45632 的 Maxspeed 与 FlyingAltitude 并同步 Position #45212.LowAltitude；D 原样。投弹记落点提前量/释放点 | 若 A/B 改变落点/提前量 → 本字段参与弹道；若只 C 变 → 引擎读 handler。当前强相关但未实测 |
| **BMB-E2** | 复制 A-6 #20567（#56919、info #77298 W2、gen #77295 12 条 W2）：A 只改炮塔 TagIndex 2→3、Tag→tourelle3；B 只改 info.WeaponIndex 2→3；C 两者 + generator 12 条 W 也改 3（PP 另一组再改） | 只改一半 → 面板/模型对不上；全同步 → 正常。验证 TagIndex 是 WeaponInfo/generator 的槽号键 |
| **BMB-E3** | F-15E #57295 NbFX 2→1；A37B #56851 NbFX 1→2（Actions 只有 tag1 槽1）；投弹 | 2→1 只留槽1特效；1→2 无槽2动作→只出槽1/无新特效。NbFX 是特效槽上限，不是弹数 |
| **BMB-E4** | F-15E #57295 的列表加第二条 clone 挂载（换另一炸弹、不同 stock），先不改 WeaponInfo/generator，再试同步 | 原版 0 个多挂载样本；只投第一挂载/只显示一种 → 单挂载是硬约束，应开第二座 Bombardier（A37B/L15M） |
| **BMB-E5** | 复制 IL-102 #57745/#78882，把 ammo #92584 换成带 MissileDescriptor/制导的 type-5 弹药，试投放；对照挂到 F-117 的 Unit 炮塔 #57248 | rd_mod 日志 L19 已记录：Bombardier 不能投 type-5 制导弹，改用 F-117 Unit 炮塔后成功。本实验复现门槛 |
| **BMB-E6** | A-6：A 只改 manager #45297.Salves[2] 1→3；B 同步 info.Count 12→36、gen #77295 补到 36 条；C 只改 mount.SalvoStockIndex 2→1（Salves[1]=-1） | 验证 Count 是 Salves×NbTir 的镜像：A 可能“实际 36/面板 12”；B 一致；C 空池。NPS 是否乘进实际弹数另数 |
| **BMB-E7** | 直接观察 H5_NK #20672（无 MC/无 gen）与 Canberra #20588（有 info 无 gen）的兵工厂面板/投弹；再给 Canberra 克隆 A-6 gen、给 H5_NK 补 MC | 判断这两个缺口是否让炸弹条目/模型不可见，是否适合做瘦身模板 |
| **BMB-E8** | A-6 #56919：A 只改 Tag→tourelle1；B Tag+TagIndex 都改 1 并同步 info.W=1、gen 12 条 W=1（PP 仍 tourelle2_missile_N）；C 再同步 PP→tourelle1_missile_N | 只改 Tag 无变化（0/94 算子）；TagIndex 不改 PP → 逐枚模型消失/错位；全同步恢复 |
| **BMB-E9** | A37B #56851（mount #77163 缺 stock/ForInterface/AnimateOnlyOneSoldier，默认 Salves[0]=1）：A 原样；B 给 mount 补 stock2/ForInterface2/AnimateOnlyOneSoldier=True；C Canberra #77595.ForInterface→−1 | 验证缺省语义与 ForInterface 的 UI 作用（Toolkit：-1 hides）；预计 A 用 Salves[0]×NbTir2=2 发 |

> 以上**均未执行**：子 Agent 不启动游戏、不改 NDF。脚本在 `%TEMP%`（只读），未落库。

## 9. 未决问题

1. **FlyingAltitude/FlyingSpeed 的引擎消费路径**：94/94 与 handler 相等（前者还 92/92 与 Position 相等），但引擎是读本类还是读 handler、或两者读取时机不同？改单边会怎样？是瞄准提前量、释放包线还是纯副本？BMB-E1 未跑。
2. **投弹行为/目标选择**：无射界/角度字段，`TirIndirect=True`、`PorteeMaximale=260000`（3500 m）。飞机飞越时如何算释放点、是否靠 `FlyingAltitude/FlyingSpeed`、是否有最小投弹高度/距离？本档只确定数据结构，未反汇编运行时。
3. **Tag 的消费端**：94/94 与 TagIndex 一致但 0/94 命中外观 OperatorId（92 宿主 185 模板，主+SubDepictions 递归）——是编号/调试/遗留，还是对应骨架骨名（tourelle_02）？未查骨架文件/运行时。
4. **A37B #56851 的特例**：唯一 TagIndex=1、NbFX=1、未写 SalvoStockIndex/ForInterface/AnimateOnlyOneSoldier；是特意做的第二炸弹组还是早期遗留？它为什么不用 Salves[2] 主池？
5. **单挂载是否硬约束**：94/94 长度为 1，是否支持 2 个弹药挂载未测（BMB-E4）。2 座 Bombardier 的显示/投放是否与 1 座等价？未测。
6. **H5_NK / Canberra 缺口**：H5_NK 无 MissileCarriage（92 宿主唯一），Canberra 有 info 无 generator；是原版漏配还是有意？游戏里它们的炸弹是否显示/可投？需 BMB-E7。
7. **NbTir/NPS 与 Count 的关系**：静态 Count=Salves×NbTir 不含 NPS，而 TAmmunition 文档说实际弹数=NbTir×Salves×NPS；炸弹组的一次 salvo NPS>1 时到底落几枚？需 BMB-E6 数弹体。
8. **type-5 门槛的精确范围**：ProjectileType=5 一律拒绝，还是带 Guidance/MissileDescriptor 即拒绝？是否全部 94 座 Bombardier 都这样，还是只有 IL-102？rd_mod 仅测 IL-102；BMB-E5 未跑。
9. **基类多态逻辑**：RTTI 有 `TTurretDescriptor` 基类与 `vector<refptr<TTurretDescriptor>>`，NDF 字段平铺；运行期 `TTurretBombardier` 与 4 类共享哪些引擎逻辑无符号级证据。
10. **Tag/TagIndex 是否参与命中/关键部位**：92 宿主无 TurretSkeleton；本类无 CriticModule 链接。是否影响炸弹舱被击毁等未查。
11. **档位来源**：FlyingAltitude 5 档、FlyingSpeed 4 档是否只是这 92 架的取值子集（handler 279 架有 6 个速度档）？94/94 全等，未发现例外；为什么 78000/65000 极少（Avia_28/H5_NK 78000，Mirage F1AZ SA 65000）未解释。
12. **TirIndirect 对炸弹的含义**：与地面间瞄的区别；`TempsEntreDeuxTirs=0.2`/`TempsEntreDeuxSalves=5.0` 是否就是实际投放间隔未测。

## 10. 来源

**仓库内（已读 / 已重算）**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → TTurretBombardierDescriptor（objects 94；6 props；used 94/94）
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.Model`（2026-12-21 只读全量重算，脚本在 `%TEMP%`；未改库、未启动游戏）
- `docs/modules/01-weapons.md` L3/L41/L47/L147（旧浅层；本类未设专节，只出现在入边）；`docs/NDF_WEAPONS.md` L314–339（旧“炮兵间接射击”，已纠）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.4；`docs/NDF_DATA_GRAMMAR.md` §T-34 武器链；`docs/UNIT_SCHEMA.md` L334
- 深档：`TTurretTwoAxisDescriptor`、`TTurretUnitDescriptor`、`TTurretInfanterieDescriptor`、`TTurretSkeletonModuleDescriptor`（130 个非空中 MC 宿主；本批 0）
- 深档：`TMissileCarriageWeaponInfo`、`TMissileCarriageModuleDescriptor`、`TMissileCarriageSubDepictionGenerator`、`TMissileCarriageSubDepictionMissileInfo`（MountingType=2、WeaponIndex=TagIndex、Count 公式、逐枚显示）
- 深档：`TAmmunition`（ProjectileType=4 炸弹、Arme 行号、IsSubAmmunition、PD 缺省）、`TMountedWeaponDescriptor`（7 字段/4 类炮塔 4986 边）、`TWeaponManagerModuleDescriptor`、`TMouvementHandlerAirplaneDescriptor`、`TPositionModuleDescriptor`、`TDepictionTemplate`、`TApparenceModelModuleDescriptor`、`TSubDepiction`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md` L8–30（SalvoStockIndex、NbFX、Salves）；`weapons.md` L59–71（NbTirParSalves/ROF）；`values-and-ownership.md`
- `archive/research/rd_mod-src/development/docs/DATALINK.md` L55–57；`logs/2026-12-10-datalink.md` L19；`tools/runtime/datalink/build_data.py` L112–127；`tools/model_probe/configure_kj2000_source.py` L24–29；`development/docs/DATA_MODEL.md` L138/L147
- `archive/shelved/reverse_engineering/re_rtti.txt` L9135–9137 / 9165–9177；`archive/shelved/docs/FIELD_GLOSSARY.md` L316（旧词表，未采用）

**社区 / 外部**

- 百度贴吧《战争游戏 mod 制作基础教程》<https://jump2.bdimg.com/p/7218891474?pn=2> — 搜索摘要：“投弹炮塔描述器（TTurretBombardierDescriptor）常见于轰炸机”（直取 403，只读摘要）
- Steam 『help for modding』<https://steamcommunity.com/app/251060/discussions/0/558752450924292432/> — WeaponIndex=TagIndex、MountingType（直连超时；经 `TMissileCarriageWeaponInfo` 深档与搜索摘要转引）
- ResidentMario/wargame-data <https://github.com/ResidentMario/wargame-data> — README：`MaxSpeed` is flight speed for planes; `AirplaneFlyingAltitude` airplanes fly at this altitude（旁证 FlyingSpeed/FlyingAltitude 是载机值）
- WARNO Data Dictionary <https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary> — 无 TTurretBombardierDescriptor/FlyingSpeed 条目（只旁证 TwoAxis 字段）
- 已搜未果：`TTurretBombardierDescriptor`、`TTurretBombardier`、`FlyingAltitude FlyingSpeed Bombardier`、`wargame red dragon bomb turret`、`投弹炮塔描述器`、`投弹炮塔`（grep.app 429、Sourcegraph 403；无字段级社区文档）
