# TModernWarfareDamageModuleDescriptor 深度档案

> 类：`TModernWarfareDamageModuleDescriptor`（伤害模块表 / 现代战争伤害模块描述符）  
> 实例：**209**（2,204 个 `TUniteAuSolDescriptor` 可达 205 个；另 4 个被 55 个 `TUniteDescriptor` 使用）  
> 状态：**needs_test** · 置信度：**确定**（字段含义/结构有英文社区手册 + Toolkit + 全库反查互证）  
> 作者：deep-damagemodule · 更新：2026-12-21  
> 机读档案：[TModernWarfareDamageModuleDescriptor.json](../../../data/modules/deep/TModernWarfareDamageModuleDescriptor.json)

> **先纠一条旧结论。** [02-defense.md](../02-defense.md) 把 `#47204/#108789/#109238/#109370` 记作“4 个未用伤害模块 / 遗留对象”，把 `#58906/#111318` 记作“2 个未用 Common”。那是只从 2,204 个 `TUniteAuSolDescriptor` 可达的视角。全库反查（所有 126,019 个对象）证明：这 4 个模块被 **23 个 FOB 建筑 + 32 个反舰导弹** 的 `TUniteDescriptor` 使用；两个 Common 也被它们使用。**209/209 个伤害模块、152/152 个 Common 都有引用，没有遗留对象。** 见 §6。

---

## 1. 一句话 & T-34 链

**它是什么：** 每个战斗实体的 `Modules["Damage"]` 经 `TModuleSelector.Default` 指向的最终模块。它握着三件事：真实耐久 `MaxDamages`、HUD 血条 `MaxHPForHUD`、以及通往全部防御参数的入口 `CommonDamageDescriptor`；另外还有 3 个可选的行为/资格位。

**T-34 链（全部由 `data/ndf/everything.ndfbin` 实读复核）：**

```text
Unit_T34_85M #19914
 └ Modules[12] { "Damage" }
      → TModuleSelector #21116
          ControllerName  "DamageController"
          Selection       [ TModuleSelectorFilter #34410
                              → Condition #47305 OR(ParamId11==1, ParamId11==2) ]
          Default         → TModernWarfareDamageModuleDescriptor #34656
              ControllerName          "DamageController"
              MaxDamages              10.0
              MaxHPForHUD             10
              Experience              "Experience"
              AutoOrientation         True
              CommonDamageDescriptor  → TModernWarfareCommonDamageDescriptor #47511
                  MaxSuppressionDamages 800.0
                  StunDamagesToGetStunned 300.0    StunDamagesRegen 5.0
                  PaliersPhysicalDamages  [0.0, 0.5, 0.75]
                  PhysicalDamagesEffects  → #59021, #59022, #59023
                  PaliersSuppressDamages  [0.0, 0.25, 0.5, 0.75]
                  SuppressDamagesEffects  → #59016, #59017, #59018, #59019
                  SuppressDamagesRegenRatio [(1,.2),(10,.5),(30,1),(40,2),(50,3)]
                  SuppressDamagesRegenRatioOutOfRange 20.0
                  TestMoralRollRule       → #59024
                  BlindageProperties      → #59365
                      Front → #81262 (BaseBlindage 7 → 卡面 3)
                      Sides → #81198 (6 → 2)
                      Rear  → #81199 (5 → 1)
                      Top   → #81199 (5 → 1)
              (Transporter、IsTargetableAsBoat 未设置)
```

- `#34656` 被 **28** 个单位共用；`#47511` 被 `#34656` 与 **`#34677`**（5 单位：AMX13_VTT、AMX_10_P、AMX_PRI_NL、BMP1D、BTR90_URSS）共 **2 个模块 / 33 个单位**引用。
- T-34 单位自身还有 `ManageUnitOrientation=True`（单位级，和 `AutoOrientation` **不是同一个字段**）、`UnitMovingType=5`、`Factory=9`。这两个 "orientation" 的区别见 §4.2。
- 链上还有一层容易忽略的 `TModuleSelector.Selection`：209 个 Damage selector 全部共用 `#34410 → OR(ParamId11==1, ParamId11==2)`（该 filter 全库被 3,741 个 selector 使用，不是 Damage 专有）。改/克隆 selector 时只换 `Default`，别丢 `Selection`。

### 1.1 209 / 205 两个口径都成立

| 口径 | 用到的 Damage 模块 | selector | `Modules["Damage"]` 边 |
|---|---:|---:|---:|
| 2,204 个 `TUniteAuSolDescriptor`（玩家可部署的兵种/载具/飞机/舰船） | **205** | 205 | 2,204 |
| 追加 55 个 `TUniteDescriptor`（23 个 `Building_FOB_*` + 32 个反舰导弹实体） | **+4** | 4 | 55 |
| **全库** | **209 / 209** | 209 | **2,259** |

- 2,259 与 `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` 的 `Damage | TModernWarfareDamageModuleDescriptor | 2,259` 完全一致，可交叉校验。
- 全库 2,641 个 `TUniteDescriptor` 中只有 55 个有 `Damage` 槽。
- 规律：**209 个模块与 209 个 selector 严格 1:1**；指向本类的引用恰 209 条，全部是 `TModuleSelector.Default`。没有别的类直接引用它。

---

## 2. 它做什么（引擎使用方式）

1. **提供耐久池。** `MaxDamages` 是实际扣血的 HP，伤害、追加伤害（`TCriticalEffect_AddDamages`）等都扣它，归零死亡。WGRD Toolkit 把 `MaxDamages` 叫 **Health**；Wargame Internal Values Manual 写 “The unit's HP”。
2. **提供 HUD 血条。** `MaxHPForHUD` 是“in-game 显示的血条格数”，WGRD Toolkit 叫 **HUD health (Display-health setting)**。它**不是**第二套 HP。在全部非舰单位上两者相等，所以平时看不出区别；只在 20 个舰船模块 + 2 个登陆艇模块上不同。
3. **作为防御参数包的宿主入口。** `CommonDamageDescriptor` 指向 `TModernWarfareCommonDamageDescriptor`。这个 Common 才包含：
   - `BlindageProperties` → `TBlindageProperties` → 前/侧/后/顶 4 个 `TArmorDescriptor`（`BaseBlindage`；卡面 = `max(0, 值−4)`）；
   - `PaliersPhysicalDamages` + `PhysicalDamagesEffects`（3 档：已损失 HP 比例 → 速度/转向倍率等）；
   - `PaliersSuppressDamages` + `SuppressDamagesEffects`（4 档：压制值 ÷ 有效上限比例 → 散布/射速/速度/命中惩罚）；
   - `MaxSuppressionDamages`、`SuppressDamagesRegenRatio`、`SuppressDamagesRegenRatioOutOfRange`、`StunDamagesToGetStunned`、`StunDamagesRegen`；
   - `TestMoralRollRule`（士气判定规则）。
   伤害矩阵（`TGameplayArmeArmureContainer`：弹种 `Arme` × 命中方向装甲）与这些档位的换挡逻辑都由引擎读取这些对象；本类本身只做“入口”。（详见 [02-defense.md](../02-defense.md) 对 Common 及下游各类的逐字段分析。）
4. **自动转向。** `AutoOrientation=True` 时，单位会把它正在瞄准/攻击的目标当作朝向来自动转车体——地面单位正面通常装甲最好，所以是防御特性（详见 §4.2）。
5. **关联 Experience / Transporter 槽。** 两个固定字符串，与同单位 `Modules` 的 `"Experience"` / `"Transporter"` 槽键 100% 对应（详见 §4.4）。
6. **反舰目标资格。** `IsTargetableAsBoat=True` 使单位进入“可当舰船锁定”的分支（AShM 等）。不是所有舰船都有（详见 §4.5）。

> 仅凭本类看不出“伤害矩阵倍率”“掉血档换挡公式”“士气概率”等计算——那些在 Common 及更低层；本档案把边界说清，不外推。

---

## 3. 全部 8 个声明属性

| # | 属性 | 类型 | 填充 | 典型值 / 分布（209 个） | 含义与改法 |
|---:|---|---|---:|---|---|
| 1 | `ControllerName` | TableString | 209/209 | 全 = `"DamageController"` | 控制器名；必须等于 `TModuleSelector.ControllerName`。**单位 Modules 的槽键是 `"Damage"`，不是它。** 不要改。 |
| 2 | `CommonDamageDescriptor` | ObjectReference → `TModernWarfareCommonDamageDescriptor` | 209/209 | 152 个不同目标；T-34 `#34656`→`#47511`；引用最多 `#55621`（8 个模块） | 唯一对象引用；防御参数入口。改护甲/压制/士气时 clone Common 及下游。 |
| 3 | `MaxDamages` | Float32 | 209/209 | 10.0×165、5.0×6、8.0×5、60.0×4、100.0×3、50.0×3，…；1.0–300.0；T-34=10.0 | **真实 HP**。改它才是改血量；一般同步 `MaxHPForHUD`。 |
| 4 | `MaxHPForHUD` | UInt32 | 209/209 | 10×164、5×9、4×8、8×6、3×4、1×3，…；1–100；T-34=10；187 个与 MaxDamages 相等 | **HUD 血条格数**，不参与扣血。只在 22 个舰船/登陆艇模块上有别于 MaxDamages。 |
| 5 | `Experience` | TableString | 209/209 | 全 = `"Experience"` | 等于单位 `Modules` 的 `"Experience"` 槽键；不是 `"ExperienceController"`。原样保留。 |
| 6 | `AutoOrientation` | Bool | 185/209 | 185 个全=True；24 个缺省；**无 False** | 自动转向其瞄准/攻击的目标（正面迎敌）。地面/空中保留 True；舰船本来不写。 |
| 7 | `Transporter` | TableString | 33/209 | 33 个全=`"Transporter"`；覆盖 287 单位 | 必须是字符串 `"Transporter"`（=槽键），不是 bool，也不是 `"TransporterController"`；只在有 Transporter 槽时写。 |
| 8 | `IsTargetableAsBoat` | Bool | 18/209 | 18 个全=True；覆盖 26 单位（22 舰 + 4 登陆艇） | 是否可被当作舰船目标（AShM 资格）。不是“是舰船”的同义词，10 艘小艇没有它。 |

- 没有 `T_UNSET`（Unset 标记）的值；没有 0 长度字符串之类怪值。
- `MaxDamages` / `MaxHPForHUD` 无任何单位换算：两者都按“点/格”计数，**不存在 10→100 或 ×N 的隐藏倍率**。

---

## 4. 重点核实

### 4.1 MaxDamages vs MaxHPForHUD（含“卡面 10 吗”）

**结论：`MaxDamages` 是真实耐久；`MaxHPForHUD` 是 HUD 血条格数。** 依据：

- Wargame Internal Values Manual：`MaxDamages` = “The unit's HP”；`MaxHPForHUD` = “The number of bars of HP to display in-game; this only differs from MaxDamages for ships.”
- WGRD Toolkit `units.md`：Health (`MaxDamages`) = “Physical damage capacity”；HUD health (`MaxHPForHUD`) = “Display-health setting”。
- 中文修改教程：602 `MaxDamages` = 最大耐久；603 `MaxHPForHUD` = 最大耐久显示。
- 数据：**187/209 相等；22 个不等**，且不等者恰好是 **20 个舰船模块（32 艘 move type 9 单位，即全部舰船）+ 2 个登陆艇模块**（4 单位）。所有 2,172 个非舰 AuSol 单位两值相等。

**“MaxDamages 10 → 卡面 10”成立吗？** 对非舰单位，是。卡面/数据库的耐久/Strength 读的是 `MaxDamages`；因为非舰 `MaxHPForHUD` 恰与它同值，视觉上无法区分，但：
- 舰船卡面“Strength”是 `MaxDamages`：Donghae = 100（数据 100/7）、Perry = 175（175/11）、Udaloy II = 300（300/20）；
- `MaxHPForHUD` 是另外的 7/11/20 格血条。
- 这属于**强证据**（社区手册 + 社区卡面数据 + 数据吻合），不是本库实机截图验证。只改 `MaxHPForHUD` 是否真的只影响 UI，待实验 D2。

**22 个“不相等”模块完全表（按 MaxDamages→MaxHPForHUD 分组）：**

| MaxDamages → MaxHPForHUD | 模块（单位数） | 单位 |
|---|---|---|
| 10 → 1 | `#43376`×2、`#43591`×2 | Barge_OTAN/PACT；ProtoBatal_OTAN/PACT（两栖登陆艇，4 艘） |
| 40 → 3 | `#43405`×6 | Combat_Boat、Howitzer、Komar、PC_Chong_ju、Shantou、Zippo |
| 40 → 4 | `#43479`×1 | LCM_8 |
| 50 → 3 | `#43545`×1 | Osa |
| 50 → 4 | `#43394`×1、`#43611`×2 | Chamsuri；Shmel、Type_62_Shangai |
| 60 → 4 | `#43487`×1、`#43572`×1 | LCU1610；Pegasus |
| 60 → 5 | `#43625`×1、`#43661`×1 | Tarantul_III；Type_068_Yuqing |
| 80 → 4 | `#43524`×1 | Nanuchka_III |
| 80 → 5 | `#43427`×2 | Fremantle、Paek_Ku_52 |
| 100 → 7 | `#43417`×2、`#43506`×1 | Donghae、Type_037_II；Muna |
| 120 → 8 | `#43581`×1 | Pohang |
| 150 → 10 | `#43496`×4 | Lafayette、Type_051_Luda、Type_053HT_Jianghu_III、Type_21_Frigate |
| 175 → 11 | `#43534`×1 | Oliver_Hazard_Perry |
| 180 → 12 | `#43514`×1 | Najin |
| 200 → 13 | `#43439`×1 | Hatsuyuki |
| 250 → 17 | `#43469`×2 | Kongo、Sovremenny |
| 300 → 20 | `#43683`×1 | Udaloy_II |

**不是统一换算 / 不是统一倍数。** 反例：`40→3`（#43405）与 `40→4`（#43479）；`50→3`（#43545）与 `50→4`（#43611）；`60→4`（#43487）与 `60→5`（#43625）；`80→4`（#43524）与 `80→5`（#43427）。比值从 10 倍（10→1，40→4）到 20 倍（80→4）都有，按舰种手工调，不能计算反推。**要改舰船显示就手动写 MaxHPForHUD；要改血量就改 MaxDamages。**

**典型分布：**

- `MaxDamages`：`10.0×165`（79%）、`5.0×6`、`8.0×5`、`60.0×4`、`100.0×3`、`50.0×3`，`15.0/2.0/3.0/4.0/40.0/6.0/80.0` 各 2，`1.0/30.0/120.0/150.0/175.0/180.0/200.0/250.0/300.0` 各 1。AuSol 实际范围 2.0–300.0；`1.0` 只在反舰弹 #108789；`300.0` 只在 Udaloy II；非舰唯一 `100.0` 是 **Unit_Trabant01 #42120**（彩蛋？数据如此）。
- `MaxHPForHUD`：`10×164`、`5×9`、`4×8`、`8×6`、`3×4`、`1×3`，`15/2/6/7` 各 2，`11/12/13/17/20/30/100` 各 1。

### 4.2 AutoOrientation（自动转向）

**语义（社区手册原文）：** “Whether or not the unit automatically rotates itself to face forward against any units that it is targeting. For ground units the unit's best armor is in front, so AutoOrientation is a defensive trait thereof.” 即：**当单位为某个目标瞄准/开火时，车体会转向目标，让正面装甲面对它**；不是让玩家任意旋转，也不是“被打了就转向攻击者”。

**数据吻合：**

- `AutoOrientation`：185/209 = True，24 个缺省；**没有任何显式 False**。
- 缺省的 24 个 = 20 个舰船模块（恰好服务全部 **32 艘** `UnitMovingType=9` 舰船）+ 4 个非 AuSol 模块（FOB / 反舰弹）。
- 2,172 个非舰 AuSol 单位全部 True（包括步兵）。
- 例：`#43405` 同时被 Combat_Boat、Howitzer、Komar、PC_Chong_ju、Shantou、Zippo 6 个水上单位共用且缺这一位。wargame-data notebook 说“exceptions are mostly boats, and the Zippo flame tank?”——Zippo 的“例外”正是因为它共享了这个舰船模块，不是 Zippo 单独没有。

**口径冲突（要写清）：**
- `wargame-data` 的 README 说 AutoOrientation 是 “Whether or not the unit can be oriented using Ctrl+Drag… True for all non-infantry units”。
- 同仓库的 notebook 却说 “Whether or not a unit turns to face the target it is firing at (front armor is best armor). Exceptions are mostly boats…”。
- Wargame Internal Values Manual 与 notebook/数据一致；README 那句更像把单位级 **`ManageUnitOrientation`** 的语义写到了 AutoOrientation 上：Manual 说 `ManageUnitOrientation` 是 “null for infantry, True otherwise… believed to control whether the unit can be given a position orientation command (Shift+Drag) in-game”。T-34 的这两个字段都是 True，只是数值巧合。**本档案采用“自动转向目标”的语义。**

**编辑：** 地面/空中单位从 T-34 克隆时保留 `True`；舰船/非 AuSol 的正常做法是不写。要关闭可尝试改 `False` 或删除（D-AO1，未实测）。没有 False 样本，所以“显式 False 与缺省等价”只是合理推测。

### 4.3 CommonDamageDescriptor（真正的防御参数在下一层）

- 209 条 `CommonDamageDescriptor` 引用 → **152** 个 `TModernWarfareCommonDamageDescriptor`；152 个全部有人用。被最多 Damage 模块引用的是 `#55621`（8 个模块）；T-34 用 `#47511`。
- Common 有 11 个属性：`PaliersSuppressDamages`、`PaliersPhysicalDamages`、`SuppressDamagesRegenRatio`、`SuppressDamagesRegenRatioOutOfRange`、`StunDamagesRegen`、`StunDamagesToGetStunned`、`SuppressDamagesEffects`、`BlindageProperties`、`PhysicalDamagesEffects`、`MaxSuppressionDamages`、`TestMoralRollRule`。
- 它把“受击后的所有防御计算”拆给：
  - **装甲**：`BlindageProperties` → `TBlindageProperties` → 4 个 `TArmorDescriptor`（`Name` + `BaseBlindage`）。T-34：`#59365` → 前 `#81262`=7（卡面 3）、侧 `#81198`=6（2）、后/顶 `#81199`=5（1）。卡面 = `max(0, BaseBlindage−4)`。
  - **掉血档**：`PaliersPhysicalDamages=[0,.5,.75]` → `PhysicalDamagesEffects`（T-34 `#59021–#59023`；全库 152 个 Common 共用这 3 个）。
  - **压制档**：`PaliersSuppressDamages=[0,.25,.5,.75]` → `SuppressDamagesEffects`（T-34 `#59016–#59019`；150 个在用 Common 共用）。
  - **压制/眩晕数值**：`MaxSuppressionDamages`（T-34=800）、`StunDamagesToGetStunned`（300）、`StunDamagesRegen`（5）、恢复曲线。
  - **士气**：`TestMoralRollRule`（T-34 `#59024`）。
- 普通单位不要拿 FOB/导弹的 `#58906` 或 `#111318` 做模板：它们各只有 9 个属性，**缺 `MaxSuppressionDamages` 与 `TestMoralRollRule`**。它们只被 4 个非 AuSol 模块引用（见 §6）。
- 改 armor / suppression / morale 必须从 `CommonDamageDescriptor` 往下整链 clone；只改 HP 不用动 Common。共享：`#47511` 被 `#34656` 与 `#34677` 两个模块、33 个单位共用；`#34656` 被 28 个单位共用。

### 4.4 Experience / Transporter / ControllerName：三个“字符串”的精确关系

| 字段 | 209 个里的值 | 等的是什么 | 该槽真正的控制器名 | 数据证据 |
|---|---|---|---|---|
| `ControllerName` | `"DamageController"` | `TModuleSelector.ControllerName` 同名 | `DamageController` | 209 个模块、209 个 selector 全同 |
| `Experience` | `"Experience"` | 单位 `Modules` 的**槽键** `"Experience"` | `ExperienceController`（`TModernWarfareExperienceModuleDescriptor`） | 2,259/2,259 个宿主都有 Experience 槽；全库只有本类声明 `Experience` 属性 |
| `Transporter` | `"Transporter"` | 单位 `Modules` 的**槽键** `"Transporter"` | `TransporterController`（`TTransporterModuleDescriptor`） | 33 个模块覆盖 287 单位，与“有 Transporter 槽”的 287 单位集合**完全相等**（差集 0/0） |

- **`Experience`**：固定 "Experience"（Manual: “Always set to Experience”）。它等于槽键而不是控制器名（两者差一个 `Controller` 后缀），所以别写错。推测用途：伤害/击杀时读取目标 Experience 模块的数值（WGRD Toolkit `units.md` 给了 `damageXP=targetXPValue×acceptedDamage/targetHealth`、`killXP=targetXPValue×KillExperienceBonus`）。数据只能证明相关性，见 open_questions。
- **`Transporter`**：固定 "Transporter"；它也不是 bool。Manual 的描述就是“是否运输单位：不是则 null，是则 'Transporter'”。准确地说，它与“有无 Transporter 模块”完全重合（33 模块 → 287 单位 = 211 车辆 + 72 直升机 + 4 船；Factory 8/11/12 = 211/72/4）。`TTransporterModuleDescriptor` 有 `WreckUnloadPhysicalDamageBonus / Suppress / Stun`（被毁时对乘员的附加伤害），推测 Damage 模块用它查到 Transporter 槽以来结算 WreckUnload*；同样未在代码层证实。
- **`ControllerName`**：`TModuleSelector.ControllerName` 是模块选择器层面的控制器名；本类同名字段必须与它一致。NDF `Modules` 是 `List<Map>`：`{"Damage": selector, "Experience": selector, ...}`，map 键是 `"Damage"` 而不是 `"DamageController"`。**三个命名层别混**：槽键 `Damage` / 控制器名 `DamageController` / 类名 `TModernWarfareDamageModuleDescriptor`。在 `/unit` 编辑器里 `link` 的 controller 参数用的是 selector 的 `ControllerName`（`DamageController`），见 `unit_model.py:116`。

### 4.5 IsTargetableAsBoat

- Manual：`IsTargetableAsBoat` = “Whether or not the unit is targetable as a ship (e.g. by AShMs). Set to null if not and True if so.”
- rd_mod 反汇编记录：`DA5B90` 在目标分类时对船类读取 `Damage.IsTargetableAsBoat`；并特别提醒“**两栖车辆移动能力与反舰弹资格不能画等号**”。它还指出反舰弹的资格链先看 `Flags`/`Position` 等，不是只看这一个 Bool。
- 数据：18/209 模块 = True，覆盖 **26** 个单位：
  - 22 艘 `UnitMovingType=9` 舰船；
  - 4 艘**两栖登陆艇**：Unit_Barge_OTAN、Unit_Barge_PACT（move 7/8）、Unit_ProtoBatal_OTAN、Unit_ProtoBatal_PACT（move 7/8）。
  - 10 艘舰船**没有**这一位：Combat_Boat、Howitzer、Komar、LCM_8、PC_Chong_ju、Shantou、Shmel、Type_068_Yuqing、Type_62_Shangai、Zippo。它们多是小型艇/火力艇。
- 结论：`IsTargetableAsBoat` 是“能否进入反舰弹的舰船目标类”，不是“是不是船”。想给新船装反舰资格时写 `True`；不要因为 `UnitMovingType=9` 就以为已经能锁。反过来 4 艘两栖艇说明它不是只给海军的。
- 反舰弹自己也有 `Damage`：`#108789`（1.0/1）→ Common `#111318` → selector `#103421`，被 30 个反舰弹 TUniteDescriptor 使用；`#109238`（3.0/3）→ Missile_S35_Sol；`#109370`（2.0/2）→ Missile_P120_Malakhit。这就是它们可被 CIWS/其他反舰弹击落的耐久来源。（没有 `IsTargetableAsProjectile` 这种本类字段；见 WEAPON_TARGET_SYSTEM.md。）

### 4.6 缺省 / 缺失会怎样

- **必填 5 个**（`ControllerName`、`CommonDamageDescriptor`、`MaxDamages`、`MaxHPForHUD`、`Experience`）在 209/209 全填，**没有缺失样本**。删掉/置空会怎样（崩溃、0 血、无护甲、读错）没有数据可证；D-CORE 是隔离实验，未跑。
- **可选 3 个**：
  - `AutoOrientation` 缺省 = 24 个（全部舰船 + 4 个非 AuSol）。按 Bool 缺省语义和舰船行为，应是 False；无显式 False 样本。
  - `Transporter` 缺省 = 176 个；`IsTargetableAsBoat` 缺省 = 191 个。Manual 明确“不是则 null”，所以缺省/未设置 = 否。
- **Unset ≠ 0 / False / 空串**：WGRD Toolkit `values-and-ownership.md` 说 Unset 是“移除显式值，fallback 依字段而定”；本类没有 Unset 值。
- 实践：别拿本类做“删属性看默认”的实验；要试就用克隆对象 + 隔离 project（D-CORE）。

---

## 5. 引用关系、共享与“热”对象

### 5.1 图

```text
入：TModuleSelector.Default (209) ─┐
     └ 由 TUniteAuSolDescriptor.Modules["Damage"] ×2,204 条 / TUniteDescriptor ×55 条 指向 selector
出：TModernWarfareDamageModuleDescriptor.CommonDamageDescriptor (209) → 152 个 TModernWarfareCommonDamageDescriptor
```

- 反查全库 126,019 个对象：本类入边只有 **209 条 `TModuleSelector.Default`**，无其他直接引用；**209 个 selector 全被某个单位使用**（205 个 AuSol selector + 4 个 TUniteDescriptor selector），所以 209 个模块全都在用。
- 209 个 selector 的 `ControllerName` 全为 `DamageController`；`Selection` 全指向同一个 `TModuleSelectorFilter #34410` → `OR(ParamId11==1, ParamId11==2)`（全库 3,741 个 selector 共用该 filter，并非 Damage 专有）。
- 出边：209 条 → 152 个 Common；没有别的 ObjectReference。

### 5.2 共享最热的 Damage 模块（按 2,204 个 AuSol 单位计）

| 模块 id | 单位数 | 备注 |
|---:|---:|---|
| `#45216` | **270** | 最常见；MaxDamages 10/10，Common `#56854`；A-4/A-5 等多国飞机 |
| `#34567` | 172 | MaxDamages 10；多为步兵（Highlanders、Motorstrelki…） |
| `#34904` | 159 | MaxDamages 10；多为步兵（AR76 等） |
| `#34441` | 155 | 自行火炮/防空等（2S1、2S3、2S9、Buk…） |
| `#34421` | 90 | 火炮/防空（Dana、Tunguska…） |
| `#34543` | 85 | — |
| `#34848` | 79 | — |
| `#43746` | 76 | — |
| `#35351` | 68 | — |
| `#35043` | 64 | 多为运输车（BTR/BMP 等）之一 |
| `#34656` | **28** | T-34 链；T-34 家族/AMX 等 |
| `#34677` | 5 | 与 T-34 共享 Common `#47511` |

- 205 个 AuSol 在用模块里，**91 个只服务 1 个单位**，125 个 ≤2 个单位；剩下若干是通用模板。改任何 >1 单位的模块前先 clone。
- 共享是常态不是例外：`#45216` 270、`#34567` 172、`#34904` 159、`#34441` 155。

### 5.3 Common 共享

- 209 条引用 → **152 个** Common，152 个全在入边里（无未用）；被最多模块引用的是 `#55621`（8 个模块）。
- 按使用单位数：`#47434` 372、`#56854` 273、`#47463` 241、`#55621` 226、`#47365` 220、`#47331` 111、`#47751` 83、`#48058` 82、`#47511` 33。
- T-34 `#47511` 的额外引用：`#34677`（5 单位）→ 总 33 单位（见 §1）。直接改 `#47511` 会波及这些单位以及它们下游共享的 armor/effects/morale 对象（`#59365`/#81262 等更热）。

---

## 6. “未用 / 遗留对象”辨误（本轮重要修正）

按 2,204 个 `TUniteAuSolDescriptor` 可达口径，4 个模块碰不到；但全类反查（所有 126,019 个对象）发现它们走 `TUniteDescriptor`：

| 模块 | MaxDamages / MaxHPForHUD | Common | selector | 宿主（TUniteDescriptor） |
|---:|---|---:|---:|---|
| `#47204` | 30.0 / 30 | `#58906` | `#34309` | **23** 个 `Building_FOB_*`（ANZ、CAN、CHINE、CZ、DK、FIN、FR、HOL、ISR、ITA、JAP、NK、NOR、OTAN、POL、RDA、RFA、ROK、SA、SWE、UK、Varsovie、YUG） |
| `#108789` | 1.0 / 1 | `#111318` | `#103421` | **30** 个反舰导弹（Harpoon、Exocet、Kh-35、Termit、Penguin…） |
| `#109238` | 3.0 / 3 | `#111318` | `#105498` | `Missile_S35_Sol`（1） |
| `#109370` | 2.0 / 2 | `#111318` | `#106182` | `Missile_P120_Malakhit`（1） |

- 合计 **55** 个 TUniteDescriptor 宿主。
- 4 个模块都**没有** `AutoOrientation` / `Transporter` / `IsTargetableAsBoat`；Common `#58906`/`#111318` 都缺 `MaxSuppressionDamages` 与 `TestMoralRollRule`（9 个属性）。
- 所以旧 `02-defense.md` 的“不要照抄的未用对象”结论应改为：**它们有专门的用途（FOB 建筑、反舰弹的耐久/被击落资格），不是可按普通单位套用的模板，但也不是遗留物，不能删。** 对普通单位模板仍建议 T-34 `#34656` + `#47511`（10 HP、完整 Common）。
- 旧“2 个未用 Common”同样有归属：`#58906` ← `#47204`；`#111318` ← `#108789/#109238/#109370`。
- 剩余的 150 个 Common 由 205 个 AuSol 模块用；加这 2 个 = 152 个全部在用。

---

## 7. 拼装：怎么用 / 怎么改

### 7.1 最常用：只改耐久

```powershell
# 1) 克隆 T-34 的 Damage 模块（不要改原对象 #34656）
python core\unit_editor.py clone-module tmodernwarfaredamagemoduledescriptor_34656 --id g_dmg

# 2) 改真实 HP + HUD 血条（非舰同步；数值用点，不是百分比/倍率）
python core\unit_editor.py set g_dmg MaxDamages 20.0
python core\unit_editor.py set g_dmg MaxHPForHUD 20

# 3) 接回单位（link 的 controller 参数 = selector 的 ControllerName，而不是 map 键 "Damage"）
python core\unit_editor.py link Unit_GuideTank DamageController g_dmg

# 4) 校验
python core\unit_editor.py check
```

- 若单位当前 Damage 的 selector 的 `Default` 指向一个共享模块（例如 `#34656`），`link` 会改该 selector 的 `Default`（`unit_model.link` 按 controller 匹配后替换 `default`），单位自己的 selector 和 `Selection` 保留。
- 若在 `/unit` 对象页编辑器里点“添加模块/接引用”，最终语义相同：找到 `DamageController` 槽 → 把 `Default` 指向新模块。
- 给**新单位**克隆时，推荐整个单位复制再改；若只搬模块，至少带上 `CommonDamageDescriptor` 指向的 Common（可共享）。

### 7.2 要改护甲 / 压制 / 眩晕 / 士气：分层 clone

```powershell
# 先克隆 Common，再改其下游
python core\unit_editor.py clone-module tmodernwarfarecommondamagedescriptor_47511 --id g_common
python core\unit_editor.py set g_dmg CommonDamageDescriptor '@g_common'

# 例：要改前甲，clone #59365 → clone #81262，再改 BaseBlindage
python core\unit_editor.py clone-module tblindageproperties_59365 --id g_blind
python core\unit_editor.py clone-module tarmordescriptor_81262 --id g_front
python core\unit_editor.py set g_front BaseBlindage 17
python core\unit_editor.py set g_blind ArmorDescriptorFront '@g_front'
python core\unit_editor.py set g_common BlindageProperties '@g_blind'
```

- 只改 `MaxDamages` 时**不必**克隆 Common；一旦碰 Common 里的字段（包括给 `BlindageProperties` 换引用）就先 clone。
- 只改某一档效果（`TPhysicalDamagesEffects` / `TSuppressDamagesEffects`）也要 clone 该效果对象并重建 Common 的列表（3/4 项顺序别乱）。
- Common 的其余字段与档位语义见 [02-defense.md](../02-defense.md)；不要直接改 152 个 Common 共享的 `#59021–#59023`、`#59016–#59019`。

### 7.3 行为/资格位的写法

| 目的 | 字段 | 值 | 备注 |
|---|---|---|---|
| 地面/空中保持自动转向 | `AutoOrientation` | `True` | 克隆 T-34 自带；别删 |
| 舰船（本来不写） | — | 缺省 | 要显式关可试 `False`（未实测） |
| 让单位可被 AShM 当船锁 | `IsTargetableAsBoat` | `True` | 参考 #43534/#43683 等 18 个模块；单独写不保证进目标集（Flags/Position 等另查） |
| 让单位成为运输者 | `Transporter` | `"Transporter"` | 必须同时有 `Modules["Transporter"]` 槽（TTransporterModuleDescriptor）；不是 bool |
| Experience 槽 | `Experience` | `"Experience"` | 原样保留，别写 `ExperienceController` |
| 控制器 | `ControllerName` | `"DamageController"` | 不要改 |

### 7.4 拼装检查表

- [ ] 改的是克隆对象，不是共享 `#34656` / `#45216` / `#47511`。
- [ ] `MaxDamages`（Float32）与 `MaxHPForHUD`（UInt32）都写了；非舰同步。
- [ ] `CommonDamageDescriptor` 指向自己的 Common（若改了下层）；别指向 `#58906/#111318`。
- [ ] `ControllerName="DamageController"`；`Experience="Experience"`。
- [ ] 只在有 Transporter 槽时写 `Transporter="Transporter"`。
- [ ] 仅对需要反舰资格的单位写 `IsTargetableAsBoat=True`。
- [ ] selector 的 `Default` 已换，`Selection`（#34410）还在。
- [ ] 跑过 `check`；T-34 的 Damage id/线路没被顺手改掉。

---

## 8. 实验规格（全部 not_run；子 Agent 不启动游戏）

| id | 做什么 | 预期 / 判据 | 状态 |
|---|---|---|---|
| **D1** | clone Unit_T34_85M，`#34656` 克隆后 `MaxDamages 10→20`、`MaxHPForHUD 10→20`，link 回原 selector；同武器同距离对比致死命中数/伤害，并看军械库耐久是否显示 20 | 真耐久约 ×2，卡面/军械库读 20；确认 MaxDamages 驱动 HP | not_run |
| **D2** | 只把克隆的 `MaxHPForHUD 10→4`（MaxDamages 保持 10）；看军械库/战斗 HUD 血条与卡面 Strength/HP 哪个变、致死伤害是否不变。再在 Udaloy II（300/20）把 20→30 做舰船对照 | 只动显示、不动真耐久；舰船卡面仍读 MaxDamages | not_run |
| **D-AO1** | clone `#34656`，`AutoOrientation=True→False`（或删），侧/后受击后让它反击，看车体是否仍自动转向目标；原版为对照 | True 时正面迎目标；False 时不再自动转 | not_run |
| **D-BOAT** | clone 无 `IsTargetableAsBoat` 的小艇模块设 True（如 Osa #43545 / Zippo 的 #43405），看 AShM 是否可锁；反向 clone Perry #43534 设 False 看是否不再被 AShM 选 | True 才进 AShM 目标类；还要保留其他资格 | not_run |
| **D-TRANS** | 给非运输车 clone 模块加 `Transporter="Transporter"`（不加槽）；另 clone BMP1 的模块删掉 Transporter；看是否报错/异常、乘员上下车与 WreckUnload* 伤害是否变 | 预期是槽查找键，缺槽/多字段可能无效或找不到模块 | not_run |
| **D-XP** | clone `#34656`，把 `Experience` 改成 `"ExperienceController"`/空串或删掉；造成伤害/击杀，看伤害 XP、击杀 XP 是否还按 Toolkit 公式增长并记录是否报错 | 错值应让 Experience 槽查不到、经验结算失效 | not_run |
| **D-CORE** | （隔离副本，高危）clone `#34656`，逐项删除 `CommonDamageDescriptor`、`MaxDamages`、`MaxHPForHUD`、`ControllerName`，各测一次加载/进战斗 | 无现存样本；观察崩溃/加载错误/0 血/无甲等 | not_run |

---

## 9. 不确定 / 开放问题（也见 JSON open_questions）

1. **AutoOrientation 的运行时细节**：触发时机（开火才转还是瞄准就转）、转速上限、直升机/飞机是否同样生效、显式 `False` 与缺省是否等价——都没实测。
2. **MaxHPForHUD 的真实渲染**：社区手册称 HUD 血条格数，本库未实机；1 格=多少像素/是否影响别的 AI 读数未知；“只改它只影响显示”是强推测。
3. **核心字段缺失的 fallback**：`MaxDamages`、`MaxHPForHUD`、`CommonDamageDescriptor` 等 100% 填充，无缺失样本；VALUE 为 0/空引用会怎样无数据。
4. **Experience / Transporter 的引擎调用点**：它们与 `Modules` 槽键 100% 重合、极像槽键，而且 Manual 的语义与“槽键存在性”一致；但“Damage 代码拿它查 Experience 模块 / Transporter 模块”是推理，未在代码层证实。前者可能影响伤害/击杀 XP，后者可能与 WreckUnload* 有关——待实验。
5. **IsTargetableAsBoat 的完整资格链**：rd_mod 已确认 DA5B90 读这一位，但还要 Flags/Position/Scanner 等；为什么恰好这 10 艘小艇不标 True，官方无说明。
6. **ParamId11**：所有 209 个 Damage selector 共用的过滤条件 `OR(ParamId11==1, ParamId11==2)` 表示什么阶段/模式？WEAPON_TARGET_SYSTEM.md 也未定。属 TModuleSelector 域，但会影响本模块“何时生效”。
7. **缺 MaxSuppressionDamages/TestMoralRollRule 的 #58906/#111318**：它们确实被 FOB/导弹模块使用，说明引擎至少在这些对象上容错；具体 fallback 值未验证。
8. **AutoOrientation 全为 True（含步兵）**：wargame-data README 的“non-infantry”说法与本数据不符；可能是 README 把 `ManageUnitOrientation`（步兵为 null）混了进来。需要时以数据为准。

---

## 10. 证据与来源

### 10.1 本轮重算（只读 `data/ndf/everything.ndfbin`）

- 实例 209；8 属性填充：209/209、209/209、209/209、209/209、209/209、185/209、33/209、18/209；无 T_UNSET。
- 入边 209 条，全为 `TModuleSelector.Default`；209 个 selector 全 = `DamageController`；全被使用。
- 2,259 条 `Modules["Damage"]` 关系（2,204 AuSol + 55 TUniteDescriptor）；与 `DATA_MODEL.md` 的 Damage 2,259 吻合。
- 209 个 selector 的 Selection 全为 `#34410`（该 filter 全库被 3,741 个 selector 引用，并非 Damage 专有）；Condition `#47305` = OR(#47302: ParamId11=1, #47303: ParamId11=2)。
- 187/209 个 `MaxDamages==MaxHPForHUD`；22 个不等（20 个舰船模块/32 船 + 2 个登陆艇模块/4 船）；无统一换算。
- AutoOrientation 185 True / 24 缺省；24 = 20 舰船模块（32 艘 move 9 全集）+ 4 个非 AuSol；无 False。
- Transporter 33 模块 = 287 单位 ↔ 有 Transporter 槽的 287 单位（集合相等）；Factory 8/11/12=211/72/4。
- IsTargetableAsBoat 18 模块 = 26 单位（22 舰 + 4 登陆艇）；10 艘小艇未设。
- T-34 链：#19914 Modules[12] → selector #21116 → #34656 → Common #47511 → Blindage #59365；`#34656` 28 单位，`#47511` 2 模块/33 单位。
- 4 个“旧未用”模块：#47204→23 FOB；#108789→30 导弹；#109238→1；#109370→1；合计 55 个 TUniteDescriptor。

### 10.2 文档 / 社区来源

**仓库内**
- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（本档案字段规格）。
- [schema_reference.json](../../../data/reports/schema_reference.json) › `TModernWarfareDamageModuleDescriptor`（第 9917 行起）。
- [02-defense.md](../02-defense.md) › `TModernWarfareDamageModuleDescriptor`（55–61、238、247、275）；Common/Blindage/Armor/Effects 的逐字段细节见同文。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md)（205–211）；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.5 伤害与护甲（316–339）、§4.4 link 示例（452–474）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md)。
- WGRD Toolkit：[units.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md)（Health / HUD health / 经验公式 / 压制档公式）；[values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)（Unset）。
- rd_mod：[WEAPON_TARGET_SYSTEM.md](../../../archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md)（`Damage.IsTargetableAsBoat`、#108789、ParamId11）；[DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) §5（伤害模型、Damage 2,259）；`development/tools/editor/model.py:530`（非舰同步 MaxHPForHUD）；`development/tools/audit/channels.py` 的舰船耐久笔记（Perry 175 vs HUD 11）。
- 旧标签：[FIELD_GLOSSARY.md](../../../archive/shelved/docs/FIELD_GLOSSARY.md)（自动朝向、经验控制器、运输控制器、可被当作舰船锁定）。

**社区 / 网络（本轮读过）**
- [Wargame Internal Values Manual](https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex) — 本类各字段英文语义的主要来源（Manual 的 TModernWarfareDamageModuleDescriptor 节）。
- [ResidentMario/wargame-data](https://github.com/ResidentMario/wargame-data) 与 [notebook 01 basic-data-exploration](https://github.com/ResidentMario/wargame-data/blob/master/notebooks/01%20basic-data-exploration.ipynb) — AutoOrientation 的社区观察；README 与 notebook 的措辞冲突已在 §4.2 说明。
- [Eugen 官方 Damage 页](http://www.wargame-rd.com/en/rd-gameplay-damage.html) — 四向装甲/暴击；无 HP/HUD/AutoOrientation 公式。
- [中文修改教程（贴吧）](http://c.tieba.baidu.com/p/5304514963) — 602 MaxDamages 最大耐久 / 603 MaxHPForHUD 最大耐久显示。
- [Wargame Red Dragon Modding guide](https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic) — “MaxDamages decides the HP”。
- [Donghae 社区数据页](https://sgo48.vn/donghae-1664297873) — Strength=100 = MaxDamages 100（不是 MaxHPForHUD 7）的交叉例。
- 检索关键词：`MaxDamages`、`MaxHPForHUD`、`AutoOrientation`、`CommonDamageDescriptor`、`MaxDamages`、`IsTargetableAsBoat`、`TModernWarfareDamageModuleDescriptor`；未找到官方代码级说明 AutoOrientation / Experience 的文件。

---

## 附录 A：MaxDamages 全分布（209）

| MaxDamages | 模块数 |
|---:|---:|
| 10.0 | 165 |
| 5.0 | 6 |
| 8.0 | 5 |
| 60.0 | 4 |
| 100.0 | 3 |
| 50.0 | 3 |
| 15.0 / 2.0 / 3.0 / 4.0 / 40.0 / 6.0 / 80.0 | 各 2 |
| 1.0 / 30.0 / 120.0 / 150.0 / 175.0 / 180.0 / 200.0 / 250.0 / 300.0 | 各 1 |

## 附录 B：MaxHPForHUD 全分布（209）

| MaxHPForHUD | 模块数 |
|---:|---:|
| 10 | 164 |
| 5 | 9 |
| 4 | 8 |
| 8 | 6 |
| 3 | 4 |
| 1 | 3 |
| 15 / 2 / 6 / 7 | 各 2 |
| 11 / 12 / 13 / 17 / 20 / 30 / 100 | 各 1 |

## 附录 C：使用 #34656 的 28 个单位

`Unit_AMX13_FL12_NL`、`Unit_AMX13_FL15_NL`、`Unit_AMX_10_P_HOT`、`Unit_AMX_10_P_Milan`、`Unit_AMX_10_RC`、`Unit_AMX_13_90`、`Unit_AMX_13_Harpon`、`Unit_AMX_PRAT_NL`、`Unit_AMX_PRVR_NL`、`Unit_Ikv_105`、`Unit_Ikv_91`、`Unit_Jaguar_2`、`Unit_Kanonjagdpanzer`、`Unit_M113A1_MRV_ANZ`、`Unit_M41_DK`、`Unit_M8_Buford`、`Unit_Rooikat_105_SA`、`Unit_Rooikat_76_SA`、`Unit_Rooikat_CMD_SA`、`Unit_Rooikat_ZA_35_SA`、`Unit_Rooikat_ZA_HVM_SA`、`Unit_Sturmi`、`Unit_T34B`、`Unit_T34_85M`、`Unit_T34_85M1`、`Unit_T_34_NK`、`Unit_T_34_URSS`、`Unit_Type_63_II_CHI`。

使用同一 Common `#47511` 的另一个模块 `#34677`（5 单位）：`Unit_AMX13_VTT`、`Unit_AMX_10_P`、`Unit_AMX_PRI_NL`、`Unit_BMP1D`、`Unit_BTR90_URSS`。

## 附录 D：没有 IsTargetableAsBoat 的 10 艘舰船

`Unit_Combat_Boat`、`Unit_Howitzer`、`Unit_Komar`、`Unit_LCM_8`、`Unit_PC_Chong_ju`、`Unit_Shantou`、`Unit_Shmel`、`Unit_Type_068_Yuqing`、`Unit_Type_62_Shangai`、`Unit_Zippo`。
