# TMountedWeaponDescriptor — 武器挂载表（深度档案）

> 类名：`TMountedWeaponDescriptor` · 4,986 个实例 · 7 个声明属性 · 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，2026-12-21 只读解析）
> 状态：`needs_test`（所有结论为静态数据 / 社区文档；本子 Agent 未启动游戏） · 置信度：结构/引用/字段取值=确定；引擎行为语义=强证据 / 待实机
> 作者：`deep-mountedweapon` · 机器可读档案：[TMountedWeaponDescriptor.json](../../../data/modules/deep/TMountedWeaponDescriptor.json)

## 1. 一句话

**炮塔到弹药之间的一条“挂载”**：选一份 `TAmmunition`，并规定开火特效标签、备弹池、卡面武器组与三个行为/表现开关。**它本身没有伤害、射程、射速数值。**

## 2. 它做什么，在链上的哪里

```
TUniteAuSolDescriptor #19914 (Unit_T34_85M)
└ Modules["WeaponManager"]  TModuleSelector #28612
   └ Default → TWeaponManagerModuleDescriptor #41579   { TurretDescriptorList, Salves[29], SalvoIsMainSalvo }
      ├ TurretDescriptorList[0] → TTurretTwoAxisDescriptor #53659  (Tag "tourelle1", TagIndex 1)
      │   └ MountedWeaponDescriptorList → TMountedWeaponDescriptor #70663, #70664   ← 本类
      │        └ Ammunition → TAmmunition #87905 (AP) / #87906 (HE)
      │             └ HitRollRule → TModernWarfareHitRollRule #94387
      └ TurretDescriptorList[1] → TTurretTwoAxisDescriptor #53660  (Tag "tourelle2", TagIndex 2)
          └ MountedWeaponDescriptorList → TMountedWeaponDescriptor #70665
               └ Ammunition → TAmmunition #81197 (12.7mm DShK)
                    └ HitRollRule → TModernWarfareHitRollRule #94136
```

- **在链中的位置**：`TUniteAuSolDescriptor.Modules["WeaponManager"]` → `TWeaponManagerModuleDescriptor.TurretDescriptorList[]` → `TTurret*.MountedWeaponDescriptorList[]` → **本类** → `TAmmunition`。本类在 T-34 上是第 4 层（单位 → 武器管理器 → 炮塔 → 挂载 → 弹药）。
- **全库实测**：4,986 个实例，**恰好 4,986 条入引用**（每个挂载只被 1 个炮塔引用，0 个多引/漏引）。引用者：`TTurretTwoAxisDescriptor` 2,728、`TTurretInfanterieDescriptor` 1,326、`TTurretUnitDescriptor` 838、`TTurretBombardierDescriptor` 94。
- 这些挂载分布在 **2,008 个 `TUniteAuSolDescriptor` 单位**、**2,008 个 `TWeaponManagerModuleDescriptor`**（每单位 1 个，没有共享 manager）。全部是 `TUniteAuSolDescriptor` 的挂载；2,641 个 `TUniteDescriptor`（导弹/烟等）不挂本类。
- **唯一出引用是 `Ammunition`**（4,986 条 → 1,794 个不同的 `TAmmunition`）。本类没有子模块、没有数值计算；它是把“弹药 + 表现/库存设置”接到炮塔上的一条**连接行**。
- 四个炮塔类（双轴、步兵、Unit、Bombardier）都只通过 `MountedWeaponDescriptorList` 引用它；本类 7 个字段无一被别的类引用。

## 3. 7 个声明属性（全表）

| 属性 | 类型 | 填充 | 准确含义（证据） | 典型值 / T-34 | 怎么改 / 坑 |
|---|---|---|---:|---|---|---|
| **`Ammunition`** | ObjectReference → `TAmmunition` | 4,986/4,986 | 本挂载的弹药；所有数值都在 TAmmunition。唯一出引用。 | 1,794 个不同弹药；最高共享 `#81464`（12.7mm M2HB，202 挂载 / 200 单位）。T-34：#70663→#87905、#70664→#87906、#70665→#81197。 | **先克隆弹药再改**（`TAmmunition` 共享严重；要改命中再克隆 `HitRollRule`）。只改库存/开关不用克隆弹药。 |
| **`EffectTag`** | TableString | 4,986/4,986 | 开火动作/特效标签，= 本单位 `TDepictionTemplate.Actions` 键的第一段。全部是 `weapon_effet_tag1..14`。 | tag1 1,936 / tag2 1,208 / tag3 1,204 / tag4 552 / tag5 45 / tag6 16 / tag7 9 / tag8 6 / tag9 4 / tag10 2 / tag11–14 各 1。T-34：tag1/tag2/tag3。 | 必须对**本单位模板** Actions 已有首段；改新 tag 不会自动生成 FX。1,326 个步兵挂载无 ApparenceModel，不适用这条匹配。 |
| **`SalvoStockIndex`** | Int32 | 2,010/4,986 | 取 `TWeaponManagerModuleDescriptor.Salves[29]` 的哪一格（0 基）；未写 = 0。**不是炮塔序号**。 | 未写 2,976；1:1,110 / 2:652 / 3:193 / 4:21 / 5:13 / 6:7 / 7:5 / 8:3 / 9:2 / 10–13 各 1；无显式 0。T-34 主炮 AP/HE 未写→`Salves[0]=38`；机枪写 1→`Salves[1]=10`。 | 同 index 的挂载**共用一个备弹池**；新武器要另设槽并写 `Salves[index]>0`。`-1` 是未用，别指。 |
| **`SalvoStockIndex_ForInterface`** | Int32 | 2,000/4,986 | 卡面/界面武器分组号（2016 手册旧名 `SalvoStock_ForInterface`）；同组 AP/HE 在卡面 stack 成一个条目；`-1` = 隐藏武器显示。不参与扣弹。 | 显式：1:1,130 / 2:656 / 3:169 / -1:45；未写 2,986。与有效 stock 不同 78 个（45 个 -1 + 33 个改号），全在 25 个海军单位。 | 只影响 UI，别当备弹；`-1` 隐藏不等于没弹（45 个 -1 的弹药 `AffichageMenu` 全 True）。 |
| **`TirEnMouvement`** | Bool | 3,638/4,986 | True = 可行进间射击；未写 = 不行进间射击（2016 手册：卡面 `[STAT]` 标签来源；True + 导弹时按 `IsFireAndForget` 得 `[F&F]`/`[SA]`）。移动命中率在 `HitRollRule.HitProbabilityWhileMoving`。 | True 3,638（73.0%），未写 1,348。双轴 1,854/2,728、步兵 865/1,326、TTurretUnit 825/838、Bombardier 94/94。T-34 仅 #70665 机枪 True。 | 门槛变量：1,035 个未写的挂载其弹药 WhileMoving 仍 >0。补 True 是待做实验（E7）。 |
| **`TirContinu`** | Bool | 1,748/4,986 | 连发/持续开火；静态上选 `Actions` 第二段：True→`tir_c`，未写→`tir`（3,657/3,660 符合，3 例外）。 | True 1,748（35.1%）；未写 3,238。双轴 1,217/2,728、步兵 229/1,326、TTurretUnit 302/838、Bombardier 0/94。T-34 #70665=True → `[tag3,tir_c,1]`。 | 改 True 必须配 `tir_c` 键；T-34 tag1/tag2 只有 `tir`。同一弹药在原版里 TirContinu 恒定（0/1,794 例外）。 |
| **`AnimateOnlyOneSoldier`** | Bool | 1,826/4,986 | 开火动画限制（Toolkit：restricts the firing animation to one soldier）；强推测纯表现。 | True 1,826（36.6%）：双轴 652、步兵 584、TTurretUnit 497、Bombardier 93。T-34 #70665=True；`Unit_CHI_85_Riflemen` #61444/#61445=True。 | **不是步兵专属**（1,242/1,826 个 True 在非步兵炮塔）；2016 手册的“仅步兵第一人”说法与现库不符。 |

> 三个 Bool 在原库**只写 True、不写 False**（全库所有类的 Bool：27,123 个 True、0 个 False；本类同样）。要“关闭”就保持未写。显式写 False 是否等价未实测。

## 4. T-34 链（具体 id）

**单位** `Unit_T34_85M` **#19914**（TUniteAuSolDescriptor，Factory 9=Tanks，Category 3，ProductionYear 1969）

```
#19914
 └ Modules["WeaponManager"]: TModuleSelector #28612 { ControllerName "WeaponManagerController", Default → #41579 }
    └ TWeaponManagerModuleDescriptor #41579  Salves = [38, 10, -1, -1, … 共 29 项；-1×27]  SalvoIsMainSalvo = [false, false, false, false]
       ├ [0] TTurretTwoAxisDescriptor #53659  Tag "tourelle1"  TagIndex 1  NbFX 1
       │    ├ #70663  Ammunition #87905  EffectTag "weapon_effet_tag1"        (只有 2 个属性)
       │    └ #70664  Ammunition #87906  EffectTag "weapon_effet_tag2"        (只有 2 个属性)
       └ [1] TTurretTwoAxisDescriptor #53660  Tag "tourelle2"  TagIndex 2  NbFX 1
            └ #70665  Ammunition #81197  EffectTag "weapon_effet_tag3"
                       SalvoStockIndex 1, SalvoStockIndex_ForInterface 1,
                       TirEnMouvement True, TirContinu True, AnimateOnlyOneSoldier True   (7 个属性全写)
```

| 挂载 | 弹药 | `Arme` / 弹种 | 数值要点 | `EffectTag` | 库存 / UI | 三个 Bool |
|---|---|---|---|---|---|---|
| **#70663** | **#87905**（85mm AP） | 44 → HEAT 10 | `PhysicalDamages` 1.0；`PorteeMaximale` 130000（1750 m）；`NbTirParSalves` 1；`HitRollRule` #94387 = .40 / .05 / .05 / .01 | `weapon_effet_tag1` | 未写→`Salves[0]`（38）/ 未写 | 全未写 |
| **#70664** | **#87906**（85mm HE） | 3 → HE | `PhysicalDamages` 3.0；`PorteeMaximale` 130000；1 发/轮；同 #94387 | `weapon_effet_tag2` | 未写→同 `Salves[0]`（38）/ 未写 | 全未写 |
| **#70665** | **#81197**（12.7mm DShK） | 1 → 重机枪 | `PhysicalDamages` .75；`PorteeMaximale` 78000（1050 m）；`NbTirParSalves` 10；`AffichageMunitionParSalve` 100；`HitRollRule` #94136 = .10 / .05 / .05 / .01 | `weapon_effet_tag3` | **1 / 1** → `Salves[1]`（10） | 全 True |

- **AP/HE 共用库存**：`#70663` 与 `#70664` 都没写 `SalvoStockIndex`，按 0 读，所以同吃 `Salves[0]=38`（不是各 38）。机枪 `#70665` 用 `Salves[1]=10`。
- **外观模板**：单位 `#19914` → `Modules["ApparenceModel"]` 直挂 `TApparenceModelModuleDescriptor #28611` → `Depiction` `TTimelyReceiverFactoryCarrier #41578` → `DepictionTemplate #53658`。`Actions` 的相关键：
  - `[weapon_effet_tag1, tir, 1]` → `TCompositeHappening #59858`
  - `[weapon_effet_tag2, tir, 1]` → `TCompositeHappening #59859`
  - `[weapon_effet_tag3, tir_c, 1]` → `TCompositeHappening #59002`
  - 其余 8 键：`Fx_Cadavre_OnCrash`、`Fx_Cadavre_Fire`、`Fx_Cadavre_Sticker`、`Stress_1/2`×`fumee_bateau/noire`、`fx_deplacement`（非武器键）。
- **面包屑**：`Unit_T34_85M #19914 › 武器管理器 #41579 › 炮塔 #53659 › 挂载 #70663 › 弹药 #87905`。

## 5. 关键机制复核

### 5.1 EffectTag ↔ TDepictionTemplate.Actions（硬匹配）——复核通过，但有覆盖边界

**路径**：`TUniteAuSolDescriptor.Modules["ApparenceModel"]`（可能是直挂，也可能是 TModuleSelector）→ `TApparenceModelModuleDescriptor.Depiction` → `TTimelyReceiverFactoryCarrier.DepictionTemplate` → `TDepictionTemplate.Actions`（MapList：键是 1–3 段 `TableString` 的 List，值是 ObjectRef）。

**复核结果**

- 同时有 `ApparenceModel` + `WeaponManager` 的单位 **1,636 个**，其挂载 **3,660 个**。这 3,660 个挂载的 `EffectTag` **全部**（3,660/3,660）等于其单位模板 Actions 的某个键的**第一段**。
- 全库 `TDepictionTemplate.Actions` 的键长：1 段 10,520 / 2 段 9,973 / 3 段 5,282（与前轮 `03-visual.md` 一致）；首段为 `weapon_effet_tag*` 的键 **5,282 个、全部 3 段**，第二段只有 `tir` 3,587 / `tir_c` 1,695，第三段有 24 种（1–24，其中 `1` 有 3,669 次）。
- **不能把 3,660/3,660 说成全库 4,986/4,986**：余下 **1,326 个挂载**全部来自 **372 个没有 `ApparenceModel` 的步兵单位**（全部 `TTurretInfanterieDescriptor`）。这些单位的 `GroupeCombat → GfxWeaponModels → TWeaponModelHolder` 的 3 条模板（GfxWeaponModel / GfxSecondaryWeaponModel / GroupDepiction）的 Actions 首段只有 `weapon`（2,302 次），**0/1,326 匹配**其 `EffectTag`。步兵的 `EffectTag` 是否被引擎使用、是否与 `[weapon,N]` 有关，见 §11。
- 同一挂载 unit 内，模板里完全可能**没有**对应 `tir_c` 或 `tir`（见 5.2 的 3 个例外）；不要假设存在两条动作。
- 旧 `NDF_WEAPONS.md` 把 `_physic_fire_effect` 列进 EffectTag 可取值：**不成立**。NDF 字符串里确有 `weapon_effet_tag1..4_physic_fire_effect` 四个串，但全库只作为 `TDepictionDescriptor.DisabledOperators` 的算子名出现，**不是**任何 `TMountedWeaponDescriptor.EffectTag` 的取值，也不是 Actions 键首段。

### 5.2 TirContinu → `tir_c`——3,657/3,660，符合 + 3 例外

- 在有 `ApparenceModel` 的 3,660 个挂载中：`TirContinu` 未写 2,141 个 → 其中 2,139 个模板**只有 `tir`**（没有 `tir_c`），2 个只有 `tir_c`；`TirContinu=True` 1,519 个 → 其中 1,518 个模板**只有 `tir_c`**（没有 `tir`），1 个只有 `tir`。**不存在一个 tag 同时有 tir 和 tir_c 键的挂载**。
- **3 个例外**（全部已列具体字段）：

| 单位 | 挂载 | `EffectTag` | `TirContinu` | 模板 Actions 中该 tag 的键 |
|---|---|---|---|---|
| `Unit_ProtoBatal_OTAN` #20281（manager #43590） | #74248 | `weapon_effet_tag1` | **True** | 只有 `[weapon_effet_tag1, tir, 1]`（模板 #55482） |
| `Unit_ProtoBatal_PACT` #20282（manager #43598） | #74258 | `weapon_effet_tag2` | 未写 | 只有 `[weapon_effet_tag2, tir_c, 1]`（模板 #55486） |
| `Unit_ProtoBatal_PACT` #20282 | #74259 | `weapon_effet_tag3` | 未写 | 只有 `[weapon_effet_tag3, tir_c, 1]`（模板 #55486） |

  - 这 3 个挂载的第一段都有一个命中键；**只是 tir/tir_c 与字段不匹配**。可能是回退（找不到就选另一条），也可能是这些原型营单位的动作表本来手写错/沿用旧模板；我们没有实机或 EXE 消费点，**未解**。
- 另：**同一弹药的所有挂载 `TirContinu` 状态一致**（1,794 个弹药中 0 个同时出现 True 与未写）。所以原版里它虽挂在 mount 上，实际上按弹种恒定；与 `AnimateOnlyOneSoldier`（81 个弹药两种状态都有）、`TirEnMouvement`（21 个弹药两种状态都有）不同。
- 语义：Toolkit 英文文档称 `Continuous fire — Firing behavior across salvo boundaries`；2016 手册明确写 `Unknown`。**静态确定的是“选 tir_c 动作键”**；是否还改变逻辑上的跨齐射/烧弹行为，**未实测**。

### 5.3 EffectTag 与弹药没有绑定

- `EffectTag` 只有 14 个固定字符串，全部 `weapon_effet_tag1..14`，**不是** TAmmunition 的属性。
- **157 个弹药**出现在 >1 个 EffectTag 的挂载上。例：`#81464`（M2HB，202 挂载）跨 tag1/tag2/tag3/tag4；`#81260`（NSVT）跨 tag1/3/4/5；`#81197`（DShK）跨 tag1/2/3/4。
- 同一 tag 也跨弹种：tag1 的 1,936 个挂载中 HE 605、无 `Arme` 507、KE 426、HEAT 276、HMG 122。
- 结论：**EffectTag 是“单位模型/炮位/外观模板”的标签，不是弹种枚举**。选模板时要看该单位的模板，而不是看弹药。反过来，同一个弹药可以在不同单位用不同 tag（外观不同）。

### 5.4 `SalvoStockIndex` vs `SalvoStockIndex_ForInterface`

| | `SalvoStockIndex` | `SalvoStockIndex_ForInterface` |
|---|---|---|
| 作用域 | **玩法**：从 `manager.Salves[29]` 取备弹/扣弹 | **卡面/界面**：武器显示分组 / 隐藏 |
| 取值 | 0–28（0 基，未写=0）；显式只有 1–13 | 1/2/3/-1（显式）；未写也常见 |
| 填充 | 2,010 显式 + 2,976 未写 | 2,000 显式 + 2,986 未写 |
| 与对方的关系 | 未写=0 时在 `Salves[0]>0` 的 2,976/2,976 个 | 显式 78 个与有效 stock 不同（45 个 -1 + 33 个改号） |

- 社区手册（2016）：“`SalvoStockIndex` = `Salves` 列表里的位置；null 等同第 0 个”；`SalvoStock_ForInterface` = “卡面上哪个位置；HE 和 AP 两条可写同一个值，于是堆叠显示成一个武器条目”。
- **数据证据 1（不是炮塔号）**：`SalvoStockIndex` 与 `turret_index` 相等 3,895、不等 1,091。例如 T-34 的两座炮塔 0/1 与 stock 0/1 恰好重合，但 A-10、AH-64、2S19 等就不重合。
- **数据证据 2（同池共享）**：`（manager, 有效 index）` 共 3,845 个库存组，**1,140 个**被 >1 挂载共用（最多 3 条）。**跨炮塔共用 0 个**；全是同炮塔内共用（T-34 的 AP/HE 就是同 `Salves[0]=38`）。4,986 个有效索引**全部**落在 `Salves>0` 的槽上（0 个坏索引）；`Salves` 2,008 个全部长度 29，未用 `-1`。所以“新增武器要同时设 Salves 和 SalvoStockIndex”是对的。
- **UI 别名 78 个不一致**：全部在 **25 个海军单位**（`Factory=12`，`Category=2`，`TTurretTwoAxisDescriptor`）。45 个是 `-1`；33 个是正数改号。**45 个 `-1` 的弹药 `AffichageMenu` 全部为 True**，证明它们不是“弹药菜单关掉”，而就是靠这个字段隐藏。——把同一个武器的多个炮位合并成一个卡面组：`Unit_Chamsuri`：#73878（stock1）与 #73879（stock3）两座 Sea Vulcan 都 UI=1；#73880（stock2）与 #73881（stock4）两座双联 M2HB 都 UI=2；主炮 #73877 stock 未写 / UI 未写。`Unit_Najin`：两个 100mm 主炮（#74111 stock0、#74112 stock5）都不写 UI；P15 导弹 stock1/6→UI1（#74113/#74114）；57mm stock2/7→UI2（#74115/#74116）；25mm 与 CIWS（stock3/4/8/9/10/11/12/13）全 UI=-1。
- **旧 88 的口径**：旧 `01-weapons.md` 的“全库 88 个挂载与库存索引不同” = **78 个显式 ForInterface 与有效 stock 不等** + **10 个 stock 有值而 ForInterface 未写**（10 个例如 `Unit_Najin #74112` stock5、`Unit_Type_051_Luda #74383` stock3、`Unit_Osa #74174/#74175/#74176` stock 2/3/4）。按“有效 UI（未写默认组）vs 有效 stock”比较是 78。旧文的 88 可由这一分解解释（两种口径混在一起）。
- **运行期旁证**：rd_mod 的 `fpv.md` 第 479 行记录其运行时代码遍历 0x70 字节的挂载记录、用 CE0F00 解析 `SalvoStockIndex` 并按库存索引匹配武器开关——这说明 `SalvoStockIndex` 确实被引擎读取，而不只是编辑器字段。
- **未写的默认组（反推）**：若把未写记作组 `0`、`-1` 排除，manager 内有 703 个只有 `(0)`、649 个 `(0,1)`、348 个 `(0,1,2)`、137 个 `(0,2,3)`…最大组号 3。T-34（主炮未写、机枪=1）和 Najin/Chamsuri 都吻合“**0 基的卡面武器组，未写=第 0 组，-1 隐藏**”这个模型。**这是数据反推，不是源码证明**；组号不连续（如 `(0,2,3)`）也说明不是简单按顺序的数组下标。
- 分组行为：1,173 个 UI 组含 >1 挂载，其中 **1,132 个含 >1 种弹药**（典型就是 AP+HE 堆叠；T-34 两条主炮挂载都不写→同 0 组）；有 UI 组跨多个 stock（**未写→0 组口径 37 组**，如 Chamsuri 的 UI1={stock1,stock3}、Najin 的 UI1={stock1,stock6}）。所以它确实在“合并/堆叠显示”，而不是分配备弹。

### 5.5 TirEnMouvement 与 `HitRollRule.HitProbabilityWhileMoving`

- `TirEnMouvement` 3,638 True（73.0%）/ 1,348 未写。**2016 手册**：`Whether or not this weapon can be fired on the move. Null if no (grants the [STAT] tag), True is yes (…if MissileDescriptor + IsFireAndForget → [F&F]; + not F&F → [SA]; no MissileDescriptor → no extra tag).` 以及“实际移动命中率在 `HitRollRule` 里，两级之下”。2016 版原文如此，当前版本未实机核对标签。
- **它不是移动命中率本身**：True=3,638 个中 3,631 个其弹药 `HitProbabilityWhileMoving>0`，7 个无该字段（全部 `HitRollRule #34433` 的间接火力：Fremantle 迫击炮/烟雾、Howitzer、PC_Chong_ju、Shmel、Type_068_Yuqing 等）；未写=1,348 个中 **1,035 个仍有 >0 的 WhileMoving**、18 个有 `HitProbability` 但无 `WhileMoving`、295 个两者都无。
  - 所以 **1,035 个“未写 TirEnMouvement 但弹药移动命中率>0”**（T-34 主炮就是 #94387 的 0.05）说明：只改弹药 WhileMoving 不会让炮能边走边打；**`TirEnMouvement` 是门控**，通过后引擎再读取 `HitProbabilityWhileMoving` 作为命中率（强证据，未实机）。
- **按炮塔**：双轴 1,854/2,728、步兵 865/1,326、`TTurretUnit` 825/838、Bombardier 94/94。
- **与弹种**：未写 1,348 = 无导弹 973 + 有 `MissileDescriptor` 非 F&F 312 + F&F 63；True 3,638 = 无导弹 3,142 + 有导弹非 F&F 144 + F&F 352。有导弹的挂载 871 个（True 496 / 未写 375）。`TirIndirect=True` 416 个中 109 个仍写 True。
- **21 个弹药**同时被 True 与未写挂载使用（如 #81464、#82617、#82618）→ `TirEnMouvement` 是挂载/平台属性，不是弹药属性。
- T-34：#70665 机枪 True；#70663/#70664 主炮未写。旧 P1 E7（给 #70663 补 True）尚未跑。

### 5.6 AnimateOnlyOneSoldier 与“三个 Bool”的组合

- 1,826 True（36.6%）/ 3,160 未写。按炮塔：双轴 652、**步兵 584/1,326**、`TTurretUnit` 497、Bombardier 93。
- **1,242/1,826（68%）个 True 在非步兵炮塔**。2016 手册说“null if not infantry; if infantry and weapon limited only to first man in the squad → True”，与现库明显不符，应视为过时描述。Toolkit 文档只说 “restricts the firing animation to one soldier”；本类里没有 1:1 步兵的限制，**语义以“限制为一名士兵的开火动画”为准，是否为纯表现未实测**。
- 三个 Bool 的 8 种组合次数：`(TirEnMouvement, TirContinu, AnimateOnlyOneSoldier)` = (T,T,T) 692、(T,T,F) 875、(T,F,T) 632、(T,F,F) 1,439、(F,T,T) 108、(F,T,F) 73、(F,F,T) 394、(F,F,F) 773。全 True 仅 692 个，说明三者不是同一个“机枪开关”的别名，而是单独字段。
- 按 `Arme` 的 `TirContinu` 分布：重机枪 425/426 为 True（99.8%）；HE 576/1,965；KE 212/521；HEAT 9/811；无 Arme 526/1,264。可见 `TirContinu` 在机枪上几乎是默认，但不是“只有机枪”。

### 5.7 “未写”与 False

- 全库对象里 **Bool 值只有 True（27,123 次），False 0 次**（包括本类三个布尔）。NDF 的 Bool 序列化是稀疏的：实际只写 True，缺省就是不写。**未写≈False** 是强推断；Toolkit 的 `values-and-ownership.md` 又提醒 “Unset 与 zero/false 不同，游戏回退取决字段”，所以严格说“引擎在未写时取何默认值”没有源码/实测证明。原版没有任何本类的 False 样例，所以 **写 False 是不符合原版惯例的**；要关闭用删属性（`rm-prop`）。
- 同理，`SalvoStockIndex` 没有显式 0；`SalvoStockIndex_ForInterface` 没有显式 0；`TirContinu=False` 不存在。写这些值的游戏行为需实验。

### 5.8 Ammunition 共享（为什么“先克隆”是铁律）

- 4,986 条 `Ammunition` 引用 → **1,794** 个 `TAmmunition`。**990** 个弹药只被 1 个挂载用，**804** 个被 ≥2 挂载用，**786** 个被 ≥2 个单位用。单个弹药最高被 **202 个挂载 / 200 个单位** 用（`#81464`，12.7mm M2HB）。
- Top 共享：#81464 202/200、#81260 61/60、#81287 49/49、#82834 47/47、#81197 46/46（DShK，T-34 的机枪弹药）、#91538 41/41（M60 Vulcan 20mm）、#91462 40/40（AIM-9L 同名图标）、#81450 35/29、#81628 34/34、#90326 31/31…（mounts/units）。
- 因此改伤害/射程/命中/图标等，**只克隆 `TAmmunition` + 必要时 `TModernWarfareHitRollRule`**，不要直接动 `#87905`（T-34 AP 被多个单位共享；#94387 被 66 个弹药共用）。只动挂载的库存/表现字段不影响共享弹药。

## 6. 可视化拼装怎么用（`/unit` 对象页 + CLI）

**对象页路径（DEEP_PLAN §5）**：打开 `Unit_T34_85M #19914` → 模块表 `WeaponManager`（显示为 TModuleSelector #28612，可点开）→ `TWeaponManagerModuleDescriptor #41579` → `TurretDescriptorList` 的两座炮塔 #53659 / #53660 → `MountedWeaponDescriptorList` 的 #70663 / #70664 / #70665（当前对象的直属属性 + 子模块/引用）→ `Ammunition` 的 #87905 / #87906 / #81197。面包屑：`Unit_T34_85M › 武器管理器 #41579 › 炮塔 #53659 › 挂载 #70663 › 弹药 #87905`。

**干不同的事，改哪几个字段**

| 目标 | 操作（全部在克隆上） |
|---|---|
| 改主炮伤害/射程/穿甲/命中/射速 | 克隆 `TAmmunition #87905`（改命中再克隆 `#94387`），克隆 `#70663` 并把 `Ammunition` 指向新弹药；挂载其余属性不用动。 |
| 加一条新武器/新炮 | 克隆弹药 → 克隆挂载并接新弹药 → 克隆炮塔把新挂载追加进 `MountedWeaponDescriptorList` → 克隆 manager 把它对应的 `Salves[index]` 写 >0 → 新挂载设 `SalvoStockIndex=index`（不要和别的武器混用池，除非你就要共享）→ 新挂载的 `EffectTag` 必须在本单位模板 `Actions` 中有首段（没有就克隆模板、补 `[tag,tir|tir_c,n]` 的链）→ 按需设 `SalvoStockIndex_ForInterface`。 |
| 让一门炮可行进间开火 | 克隆该挂载设 `TirEnMouvement=True` 并接回；命中自动走 `HitRollRule.HitProbabilityWhileMoving`。T-34 主炮 E7 待跑。 |
| 改开火特效/动作 | 改 `EffectTag` 到本单位 Actions 已有首段；需新效果就克隆 `TDepictionTemplate` 并在 `Actions` 加键（值 = 现有/克隆的 TCompositeHappening 链）。仅换 tag 不会生成新 FX。 |
| 隐藏一条武器栏 | 克隆该挂载设 `SalvoStockIndex_ForInterface=-1`；备弹/开火不变。 |
| 把 AP/HE 合并成一条卡面 | 两条挂载写同一个 `SalvoStockIndex_ForInterface`（T-34 的 AP/HE 是都未写→同 0 组）；也可以保持不写。 |
| 让两条武器共享备弹 | 两条挂载写同一个 `SalvoStockIndex`，并确认 `Salves[index]>0`（T-34 AP/HE 已共享 38）；要独立计数就选新槽写新值。 |
| 关掉连发/行进射击/单人动画 | 删掉对应 Bool 属性（`rm-prop`），保持未写；不要写 False。 |
| 只改显示弹数 | 这是 `TAmmunition.AffichageMunitionParSalve` 的事，不是本类；本类只管选弹药、选池与选动作。 |

**CLI 对应（`core/unit_editor.py`，见 `docs/UNIT_EDITOR.md`）**：`clone-module tammunition_87905 --id my_ammo` → `clone-module tmountedweapondescriptor_70663 --id my_gun` → `set my_gun Ammunition @my_ammo` → 按需 `set my_gun SalvoStockIndex 1`、`set my_ammo PhysicalDamages 1.2`，或用 `rm-prop` 删 Bool；`check` 校验。`/unit` 页的“＋接引用 / 删除引用 / 直属属性修改”就是这些命令的按钮化（详见 `docs/UNIT_EDITOR.md` 与 DEEP_PLAN §5）。

**模板选择**：最省字段的主炮模板 = `#70663`（只有 `Ammunition` + `EffectTag`，2 个属性）；要“7 个属性全写”的机枪模板 = `#70665`；步兵用 `Unit_CHI_85_Riflemen` 的 `#61444`/`#61445`（4 个挂载）。克隆 ≠ 改原对象：克隆链条是“弹药→挂载→炮塔→武器管理器→单位 selector”。

## 7. 坑（Top 12）

1. **先克隆弹药**：786 个弹药被 ≥2 单位共享；`#81464` 被 202 个挂载/200 单位用。克隆顺序：`TAmmunition`（+`HitRollRule`）→ `TMountedWeaponDescriptor` → 炮塔的 list → manager → selector/unit。
2. **EffectTag 不是任意字符串**：必须是本单位 `TDepictionTemplate.Actions` 已有首段；T-34 模板只有 tag1/2/3，改 tag9 不会自动生成 FX（预期开火动画/声消失，E8 未跑）。
3. **TirContinu=True 要有 `tir_c` 键**：T-34 的 tag1/tag2 只有 `tir`；直接把主炮设 True 可能没动作。3 个 `ProtoBatal` 例外说明这不是绝对规律，新组合要实测。
4. **EffectTag 与弹药无关**：157 个弹药跨多个 tag，#81464 用 tag1/2/3/4；同 tag 也跨 KE/HE/HEAT/HMG。换单位/模型要重新看模板。
5. **别从 HitRollRule 反推行进射击**：1,035 个未写 `TirEnMouvement` 的挂载，其弹药 `HitProbabilityWhileMoving` 仍 >0（T-34 正是 .05）。`TirEnMouvement` 才是门槛；命中率是命中规则里的值。
6. **`SalvoStockIndex` 不是炮塔号**：与 turret_index 相等仅 3,895/4,986；未写=0。按 `Salves` 槽位选，不按第几个炮塔填。
7. **共享池**：同 `SalvoStockIndex` 的挂载共用一池（T-34 AP/HE=38）；想独立计数就新槽并写 `Salves[index]>0`。`Salves=-1` 是未用。
8. **`SalvoStockIndex_ForInterface` 只画 UI**：`-1` 隐藏不等于没弹（45 个 -1 的 `AffichageMenu` 都 True）；它不改实际消耗。两个字段都叫“SalvoStock”但职责完全不同。
9. **未写 ForInterface 不是 -1**（也不是等于有效 stock）：2,976 个两者都未写、主炮常如此；数据更像“未写=0 组”。把 AP/HE 设同组可合并卡面。
10. **Bool 只写 True**：全库 27,123 True / 0 False；关闭就删属性，不要照别的游戏写 False（未实测写 False 的等价性）。
11. **`AnimateOnlyOneSoldier` 不是步兵专属**：1,242/1,826 True 在非步兵炮塔；2016 手册“仅步兵第一人”已过时。
12. **3,660 不是全库**：1,326 个步兵挂载（372 单位，无 ApparenceModel）的模板只有 `[weapon,N]` 键；不要拿 3,660/3,660 声称 4,986 覆盖。另有：旧 88 = 78 显式不等 + 10 个 stock 有值/UI 未写；`_physic_fire_effect` 是 `TDepictionDescriptor.DisabledOperators` 算子名，不是 EffectTag。

## 8. 统计快照（可复核）

- 类：4,986 实例；7 个声明属性；字段数组合（2 字段 692 = 只写 Ammunition+EffectTag；7 字段 684；3 字段 1,476；4 字段 883；5 字段 444；6 字段 807；无未声明属性）。
- 入引用：恰好 4,986 条、1:1。双轴 2,728 / 步兵 1,326 / Unit 838 / Bombardier 94；2,008 单位、2,008 manager。
- 出引用：唯一 `Ammunition` 4,986 → 1,794 个弹药。
- 标签：14 个 `weapon_effet_tag1..14`；Actions 首段匹配 3,660/3,660（1,636 单位）；`TirContinu` 规则 3,657/3,660。
- 库存：`Salves` 2,008×29；有效 `SalvoStockIndex` 全部 >0 的槽；1,140 个共享库存组、0 跨炮塔；78 个显式 ForInterface 与有效 stock 不同（45=-1 + 33 改号），都是海军。
- 布尔：`TirEnMouvement` 3,638 True；`TirContinu` 1,748 True；`AnimateOnlyOneSoldier` 1,826 True。全库 Bool=False 0 条。
- 覆盖：4,986 挂载中 3,660 有 ApparenceModel 可查 Actions；1,326 个是步兵且无 ApparenceModel。

## 9. 复核过的旧口径与差异

| 旧文/旧说 | 本次复核 |
|---|---|
| `03-visual.md`：1,636 单位、3,660 挂载、首段 3,660/3,660、TirContinu 3,657/3,660、Actions 键长 10,520/9,973/5,282 | **全部复现一致**。但请明确它只覆盖有 ApparenceModel 的 3,660 个，不是全库 4,986。 |
| `01-weapons.md`：88 个挂载与库存索引不同 | 拆成 **78 个显式 ForInterface 与有效 stock 不等**（45 个 -1 + 33 个正数改号） **+ 10 个 stock 有值/UI 未写** = 88。若只比有效值，用 78。 |
| `01-weapons.md`：“全库 88”/“全部 4,986 个 1:1” | 1:1 正确（4,986 条→4,986 个不同对象）；88 按上条分解。 |
| `NDF_WEAPONS.md`：EffectTag 可为 `weapon_effet_tag1..14`（+`_physic_fire_effect`） | 14 个正确；**`_physic_fire_effect` 不是 EffectTag 取值**（只出现在 `TDepictionDescriptor.DisabledOperators` 的算子名）。 |
| 2016 手册：`AnimateOnlyOneSoldier` 仅步兵、第一人 | 与现库不符：1,242/1,826 True 在非步兵炮塔（双轴 652、Unit 497、Bombardier 93）。以现库数据为准。 |
| schema_reference 的 EffectTag 样例 `15218/15221/15222` | 那是 TableString 的索引，实际值是 `weapon_effet_tag1..14` 字符串。 |
| `01-weapons.md`：TirEnMouvement 未写推测不启用 | 正确方向；但有 1,035 个未写者弹药 WhileMoving>0，说明不能把弹药字段当 gate。 |
| `01-weapons.md`：`TirContinu` “跨齐射边界的持续射击” | 来自 Toolkit 的英文描述；2016 手册 Unknown。静态只能证明“选 tir_c 键”，实际逻辑未实测。 |

## 10. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| ID | 状态 | 改法（复制品） | 预期 / 判据 |
|---|---|---|---|
| **MWD-T1** | not_run | 复制 T-34，克隆 #70663，`EffectTag` tag1→tag9（#53658 无此键）；对照克隆模板 #53658 补 `[weapon_effet_tag9,tir,1]`→克隆 #59858。 | 前者弹药/弹道不变、开火 FX/声消失或回退；后者恢复。用来验证硬匹配。 |
| **MWD-T2** | not_run | 克隆 T-34 模板 #53658 加 `[weapon_effet_tag1,tir_c,1]`→克隆 #59858；克隆 #70663 设 `TirContinu=True`；对照只改字段不加键。 | 加键组走 tir_c 连续动作，不加键组找不到 tir_c（无 FX 或回退）；观察连发是否真变。 |
| **MWD-T3** | not_run | 复制 T-34，克隆 #70663 补 `TirEnMouvement=True`（弹药 #87905、规则 #94387 不动）；移动中攻击。 | 可边走边打；命中按 0.05；卡面 [STAT] 标签应消失。若仍不可，查单位/运动层门槛。 |
| **MWD-T4** | not_run | 复制 T-34，克隆 #70665 设 `SalvoStockIndex_ForInterface=-1`；另一组把 #70663 设 1（与机枪同 UI 组）。观察卡面/计数与开火。 | -1 隐藏武器行/计数但 MG 仍能开火、仍扣 Salves[1]；同组分组合并显示、库存仍分开。 |
| **MWD-T5** | not_run | 复制 T-34，克隆 #70663 设 `SalvoStockIndex=1`（与 MG 共用 Salves[1]=10）；另一组给 manager 新槽 `Salves[5]=5` 并把挂载指向 5；再对比显式 0 vs 未写。 | 主炮/机枪共享 10 发池；新槽独立 5 发；显式 0 与未写行为同。 |
| **MWD-T6** | not_run | 复制 `Unit_CHI_85_Riflemen`，克隆 #61444（原 `AnimateOnlyOneSoldier=True`）并删除该属性；对照原版/#61445。 | 删除后多名士兵播开火动画而数值/备弹不变 → 纯表现。 |
| **MWD-T7** | not_run | 复制 `Unit_CHI_85_Riflemen`，克隆 #61442 将 EffectTag tag1→tag9（不存在）；另一组改 tag4。观察 FX。 | 若步兵不用 EffectTag → 无变化；若后缀映射 [weapon,N] → FX 变/错位。填写 1,326 步兵挂载的空白。 |
| **MWD-T8** | not_run | 复制 `Unit_Najin`，克隆 #74112（stock5、UI 未写）；保持未写 / 显式 0 / 显式 1 三份，与 #74111（主炮 UI 未写）/#74113/#74114（UI1）对照卡面分组。 | 未写=0 组则与 #74111 并组；显式 1 则与 P15 并组。验证未写默认组模型。 |

## 11. 未解项

1. **引擎消费点**：EffectTag→Actions 首段与 TirContinu→tir_c 只有静态相关 + 手册；无 EXE 消费点/实机。3 个 ProtoBatal 例外是回退还是根本没 FX？
2. **Actions 第三段 1–24**（1 出现 3,669 次）的含义（弹数、齐射序号、FX 变体）未解。
3. **1,326 个步兵挂载的 EffectTag**：其 GroupeCombat 武器模板 Actions 只有 `[weapon,1..4]` 首段，0/1,326 匹配；346/372 个单位的 EffectTag 后缀恰为 1..n（n=挂载数），是否与 `[weapon,N]` 对应未证实；这些挂载的 EffectTag 是否被引擎忽略未知。
4. **`AnimateOnlyOneSoldier` 在非步兵（1,242/1,826 True）的作用**未实测，2016 手册的“`null if not infantry`”已被现库否定。
5. **ForInterface 未写 = 0 组？** 该模型符合 T-34/Najin/Chamsuri 的分组，但无源码或 UI 证据；为什么组号不连续（(0,2,3) 等）也不懂；1–3 是 0 基第 2–4 组还是别的排序？
6. **显式 0 / False / 指向 `Salves=-1` 或越界 index** 的行为：原版没有先例，游戏可能接受也可能拒绝/无弹。写 False 是否等同未写未测。
7. **TirContinu 的玩法作用**：只选 `tir_c` 动画，还是真的改变跨齐射、烧弹/射速？Toolkit 说“behavior across salvo boundaries”，但 2016 手册 Unknown，未实机。
8. **TirContinu 按弹种恒定的原因**（0/1,794 例外）以及单独翻转一条挂载是否有副作用，未查作者/引擎规则。
9. **TirEnMouvement 的额外门槛**（单位移动类型/状态/炮塔）与 2016 手册的 `[STAT]/[SA]/[F&F]` 标签推导在当前版本是否仍成立；E7 未跑。
10. **EffectTag 同弹药多 tag（157 个）的规律**（模型/炮位）与是否还有除 FX 外的第二作用（未发现）；14 个 tag 的序号是否只代表模板内索引。
11. **未写 bool 的引擎默认值**：全库 Bool=False 0 条、未写大概率=False，但 NDF 的 unset 与 false 未必在其它字段等价（Toolkit 提示），缺源码确认。
12. **`_physic_fire_effect` 串** 只出现在 `TDepictionDescriptor.DisabledOperators`；它是否影响开火物理效果、与挂载 EffectTag 有无运行时联系，未查。

## 12. 来源 / 证据

### 数据（只读，可复核）

- 数据口径：`data/ndf/everything.ndfbin` 全量 126,019 对象 / 375 类；用 `core/ndf.py` 读。所有统计由 `%TEMP%\mw_analyze.py` / `%TEMP%\mw_analyze2.py` 只读脚本重算（不入仓库）；核心数字见上。
- **入边**：全对象图递归扫所有 ObjectReference → 4,986 条命中的值/路径；所有目标的类都是本类；每个 mount 的入引用次数 = 1；聚合见 §2。
- **链条**：从 2,204 个 `TUniteAuSolDescriptor` 的 `Modules`（List of Map）解析 → `WeaponManager` 的 TModuleSelector.Default → manager → 4 种炮塔 → `MountedWeaponDescriptorList`；2008 个 manager、4,986 mounts 全部到达；0 漏、0 重复。
- **Actions**：从 `ApparenceModel.Depiction.DepictionTemplate.Actions` 解析 MapList（键 List<TableString>，值 ObjectRef）；1,636 单位有 ApparenceModel+WeaponManager，3,660 mounts 可匹配，1,326 步兵（372 单位）无 ApparenceModel，改走 GroupeCombat→GfxWeaponModels 检查（0 匹配）。
- **T-34 全链**：#19914 → selector #28612 → manager #41579（Salves 38/10/-1…）→ 炮塔 #53659/#53660 → 挂载 #70663/#70664/#70665 → 弹药 #87905/#87906/#81197；模板 #53658；Actions 键见 §4。

### 社区资料 / 仓库内文档

- [mounts-loadouts.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md)（WGRD Mod Toolkit，Mounted-weapon fields）— 社区发布页：<https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/mounts-loadouts/>
- [weapons.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md)（Moving accuracy、salvo timing）— <https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/weapons/>
- [values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)（Unset ≠ zero/false 的提醒）
- [rd_mod DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md)（139–149 行：挂载链与 7 字段）；[WEAPON_TARGET_SYSTEM.md](../../../archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md)（112 行：挂载 TirEnMouvement 与制导）
- rd_mod 日志 [ztz100-smoke-restore/NOTES.md](../../../archive/research/rd_mod-src/development/logs/2026-12-06/ztz100-smoke-restore/NOTES.md)（28/46 行：ForInterface=-1 先例、隐藏武器栏）；[controller-restore-repair/NOTES.md](../../../archive/research/rd_mod-src/development/logs/2026-12-05/controller-restore-repair/NOTES.md)（34 行：Perry #74158 stock3/UI -1）；[fpv.md](../../../archive/research/rd_mod-src/fpv.md)（479 行：运行时读 0x70 字节挂载记录、解析 SalvoStockIndex）
- ResidentMario, *Wargame: Red Dragon Internal Mechanics Manual*（2016，v510049986）：<https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex> — `SalvoStockIndex=null→0`、`SalvoStock_ForInterface` 卡面位置与 AP/HE 堆叠、`TirEnMouvement`/`[STAT]`/`[SA]`/`[F&F]`、`AnimateOnlyOneSoldier` 旧说（现库不符处已标）
- ResidentMario/wargame-data README：<https://github.com/ResidentMario/wargame-data>（显示弹数/实际弹数等背景）
- 仓库内：[03-visual.md](../03-visual.md)（T-34 外观链、前轮 3,660/3,660 的 L47/L284）、[01-weapons.md](../01-weapons.md)（浅层 TMountedWeaponDescriptor 节）、[NDF_WEAPONS.md](../../NDF_WEAPONS.md) §五、[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.4/§3.7、[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) L184/L529、[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L280、[UNIT_EDITOR.md](../../UNIT_EDITOR.md)
- 后继作品旁证：WARNO DATA Dictionary：<https://github-wiki-see.page/dreamfarer/WARNO-DATA/wiki/Data-Dictionary>（Salves=多弹药池；SalvoStockIndex=选池。非 WGRD 证据）

### 未采用的“证据”

- 没有任何本类的实机测试或 EXE 消费点；`tests` 全部是 `not_run` 的规格。文中标“预期”的均为待验证，不是已确认行为。

---

## 审计补录 · 数据依据（2026-12-22）

- 数据依据（本地从正版游戏提取的 data/ndf/everything.ndfbin，SHA-256 6b829a65…9dc2c8；2026-12-22 来源审计补录）：数据（全库）：data/ndf/everything.ndfbin 126,019 对象 / 375 类；TMountedWeaponDescriptor 4,986 个实例、7 个声明属性（Ammunition, EffectTag, SalvoStockIndex, SalvoStockIndex_ForInterface, TirEnMouvement, TirContinu, AnimateOnlyOneSoldier）；对象内无未声明属性；字段数分布 2:692、3:1,476、4:883、5:444、6:807、7:684。
