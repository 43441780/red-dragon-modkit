# TModernWarfareExperienceModuleDescriptor 深度档案

> 类：`TModernWarfareExperienceModuleDescriptor`（现代战争经验模块表 / 经验获取参数）  
> 实例：**2**（`#34416`、`#34811`）；覆盖 **2,587** 个单位（全部 2,204 个 `TUniteAuSolDescriptor` + 383 个 `TUniteDescriptor`）  
> 状态：**needs_test** · 置信度：**确定**（结构/全值/计数/引用 = 全库重算；XP 语义公式 = Toolkit 社区文档 + 推断，未实测）  
> 作者：deep-experience · 更新：2026-12-21  
> 机读档案：[TModernWarfareExperienceModuleDescriptor.json](../../../data/modules/deep/TModernWarfareExperienceModuleDescriptor.json)

> **先纠两条旧印象。**
> 1. [NDF_WEAPONS.md](../../NDF_WEAPONS.md) L278–280 说查了本类（只有 2 个实例）所以“**没有老兵等级 → 属性加成的机制**”。本类确实不含等级表，但同库 `TModernWarfareExperienceLevelDescriptor`（6 个 top-level 对象）明确带命中加成 `Vehicule_Chance_Toucher` 0.08→0.32、压制恢复 1→6、散布倍率 1.0→0.6 等随 `Level` 单调变化的字段，且 RTTI 有 **`TModernWarfareExperienceLevelDescriptorManager` 单例**（`re_rtti.txt:8647–8648`）。所以“没有加成机制”至少是不完整/需限定为“武器弹药本身不随等级切换”；等级表是否真正生效见 EXP-06。
> 2. 旧 [04-move-sense.md](../04-move-sense.md) 的计数复核**正确**：2,587、`#34416`=2,131、`#34811`=456（383 `TUniteDescriptor` + 73 `TUniteAuSolDescriptor`）、T-34 走 `#20865 → #34416`。其中“CanWinExperience 缺省疑为 false”本档案只标**强推测**：全库没有显式 `False` 样本，Unset 语义依字段（Toolkit `values-and-ownership.md`）。

---

## 1. 一句话 & T-34 链

**它是什么：** 单位 `Modules["Experience"]` 经 `TModuleSelector` 最终指向的**经验获取参数**：能不能涨经验（`CanWinExperience`）、每秒被动涨多少（`ExperienceGainBySecond`）、击杀按目标 XP 值的多少倍结算（`KillExperienceBonus`）。它**只有 3 个玩法参数**，没有等级表、没有阈值、没有最大等级、没有任何 ObjectReference 出边。

**T-34 链（`data/ndf/everything.ndfbin` 逐字段实读）：**

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor, Factory=9, ProductionPrice=[15,15,15,15,15])
  └─ Modules 是 25 项 list-map；第 8 个槽（0-based 7）: { "Experience": → TModuleSelector #20865 }
       TModuleSelector #20865
         ControllerName  "ExperienceController"
         Selection       [ TModuleSelectorFilter #34407
                             └─ Condition #47302 ParamEquals_Integer{ ParamId=11, ParamValue=1 }   (无 Descriptor)
         Default         → TModernWarfareExperienceModuleDescriptor #34416
             ControllerName          "ExperienceController"
             CanWinExperience        True
             ExperienceGainBySecond  0.10000000149011612      (= float32 0.1)
             KillExperienceBonus     2.5
       (无 InitStage / _ShortDatabaseName；无任何 ObjectReference 出边)
```

- 另 4 个 T-34 变体 **#19913 `Unit_T34B`、#19915 `Unit_T34_85M1`、#19992 `Unit_T_34_NK`、#19993 `Unit_T_34_URSS`** 也是同一 selector `#20865` → `#34416`。
- 槽键三层命名：`Modules` 槽键 = `"Experience"`；selector / 描述符 `ControllerName` = `"ExperienceController"`；类名 = `TModernWarfareExperienceModuleDescriptor`。`/unit` 的 `link` 参数用 `ExperienceController`。
- 旁证：`TModernWarfareDamageModuleDescriptor.Experience`（209/209）的值是字符串 `"Experience"`——**槽键**，不是指向本类的 ObjectReference。

---

## 2. 两个实例全值对照（全库就这 2 个）

| 属性 | 类型 | `#34416` | `#34811` |
|---|---|---|---|
| `ControllerName` | TableString | `"ExperienceController"` | `"ExperienceController"` |
| `CanWinExperience` | Bool | **True** | **不写（缺省）** |
| `ExperienceGainBySecond` | Float32 | `0.10000000149011612` | `0.10000000149011612` |
| `KillExperienceBonus` | Float32 | `2.5` | `2.5` |

- **唯一差别就是 `CanWinExperience`**：`#34416` 写 True，`#34811` 完全不写该字段；另外 3 个字段的 bit 值完全相同。两个都没有 `_ShortDatabaseName` / `InitStage`，都不是 top-level 对象，都无 ObjectReference 出边。
- schema_reference：2 objects / 4 属性；填充率 `ControllerName` 2/2、`ExperienceGainBySecond` 2/2、`KillExperienceBonus` 2/2、`CanWinExperience` 1/2（fill 0.5）。**没有第 5 个可调字段。**
- 两个 selector 同构：都 `ControllerName="ExperienceController"`、`Selection=[#34407]`、没有 InitStage / `_ShortDatabaseName`；只是 `Default` 分别指向 `#34416` / `#34811`。

| selector | Default | 入边（单位） |
|---|---|---:|
| `#20865`（`TModuleSelector`） | `#34416` | 2,131 |
| `#21274`（`TModuleSelector`） | `#34811` | 456 |

- 全库 `ControllerName == "ExperienceController"` 的 selector **恰好这两个**，Default 也只指向这两个实例。入边方面：`#34416` 只有 `#20865.Default` 1 条；`#34811` 只有 `#21274.Default` 1 条；**没有任何单位的 `Modules["Experience"]` 直挂描述符**。
- 两个 selector 的 `Selection` 都是共享的 `#34407`（`ParamId=11==1`、无 Descriptor；全库 **4,927** 个 selector 在用它）。没有覆盖型分支；`#34407` 的 Condition 是 `#47302`（`ParamId=11, ParamValue=1`）。**ParamId 11=1 是哪个上下文（军械库/战场）在 TModuleSelector 档案里仍未定**（TModuleSelector TS1/TS2）。

---

## 3. 它让 XP 怎么流动（Toolkit 社区公式，未实测）

WGRD Mod Toolkit `parameters/units.md` L28–50、L79 的原文口径：

```text
damageXP = targetXPValue * acceptedDamage / targetHealth
acceptedDamage = min(incomingDamage, remainingHealth)       ; 对正血量目标
killXP   = targetXPValue * KillExperienceBonus
promotionThreshold(n) = firstProductionPrice * n * (n + 1)
```

- `CanWinExperience`：**Allows normal XP gain below the maximum level**（低于最高等级时允许正常涨 XP）。
- `ExperienceGainBySecond`：**Adds value * 0.2 per qualifying update**。
- `KillExperienceBonus`：**Additional fraction of the target's XP value on a kill**。
- “Damage XP can be earned without a kill. Promotion occurs when accumulated XP reaches the next threshold.”
- 同页 L79：**Current veterancy supplies `ChanceReussite_TestMoral`**（士气测试用的是等级表的数值）。

**读数要点 / 仍是推断的部分：**

- `ExperienceGainBySecond` 字段名是“每秒”，Toolkit 说每次合格更新加 `value × 0.2`。若 tick 是游戏常见的 0.2 s，`0.1 × 0.2 = 0.02 / 0.2 s = 0.1 XP/s`，两者一致。**“qualifying update”到底要求什么（在战斗？活着？未满级？），文档没写** → EXP-02。
- `targetXPValue` 是什么（是否 = 目标 `ProductionPrice[0]`）、`killXP` 是否在 `damageXP` 之外另加，Toolkit 没明说 → EXP-03。
- `firstProductionPrice` 几乎肯定是单位 `ProductionPrice[0]`（Toolkit decks.md：“Price — First entry is the armory price”；单位表里 `ProductionPrice` 是 5 元列表、第 0 项是实际价）。T-34 `ProductionPrice=[15,15,15,15,15]` → 若按 `n=目标等级` 推，门槛是 **30 / 90 / 180 / 300**（L1..L4）；纯挂机 0.1/s 要 5/15/30/50 分钟到 4 级。这是三级推断（公式+字段解释+tick 假设），**未测** → EXP-04。
- `CanWinExperience=True` 下到最高等级（正常等级 0..4，Elite=4）之后是否自动停止、`False` 是否连伤害 XP 都挡 → EXP-05。

---

## 4. 引用关系 & 覆盖率（全库 126,019 对象反查）

```text
[入] TUniteAuSolDescriptor.Modules["Experience"] ×2,204（全部 AuSol）
        ├─ 2,131 → TModuleSelector #20865 ─Default→ TModernWarfareExperienceModuleDescriptor #34416
        └──── 73 → TModuleSelector #21274 ─Default→ TModernWarfareExperienceModuleDescriptor #34811
     TUniteDescriptor.Modules["Experience"] ×383（2,641 个中的 383 个）
        └─ 383 → TModuleSelector #21274 ─Default→ TModernWarfareExperienceModuleDescriptor #34811
[出] （无）ObjectReference 出边 = 0；等级表 / 阈值 / 最大等级都不在本类
```

| 实例 | 覆盖单位 | 组成 |
|---|---:|---|
| `#34416` | **2,131** | 2,131 个 `TUniteAuSolDescriptor`（= 2,204 − 73） |
| `#34811` | **456** | 73 个 `TUniteAuSolDescriptor` + 360 个 `TUniteDescriptor`（全部 `Missile_*`）+ 23 个 `TUniteDescriptor`（全部 `Building_FOB_*`） |
| **合计** | **2,587** | = 2,204 个 AuSol 的**全部** + 2,641 个 `TUniteDescriptor` 中的 **383** 个 |

- **2,587 不是 2,204+2,641。** AuSol：2,204/2,204 都有 `Experience` 槽；`TUniteDescriptor`：383/2,641 有、2,258 没有。
- 383 个有 Experience 的 `TUniteDescriptor` **恰好就是有 `ShowInMenu` 的 383 个**：360 枚导弹的 `ShowInMenu` 全部是 `[False,False,False,False,False]`（牌组不可选老兵），23 个 FOB 有 `ProductionPrice` / `MaxDeployableAmount`。**有 Experience 槽 ≠ 牌组可选老兵。**
- AuSol 里无 Experience 的是 0 个。全单位对象（TUniteAuSolDescriptor + TUniteDescriptor = 4,845）覆盖率 2,587/4,845 = **53.4%**。
- **#34811 的 73 个 AuSol 是谁**：66 个 Factory=3 后勤（卡车/运输直升机）、6 个 Factory=12 海军（2 驳船 `Barge_OTAN`/`Barge_PACT`、`LCM_8`、`LCU1610`、`Muna`、`Type_068_Yuqing`）、1 个 Factory=9 的 `Unit_HEMTT_E3`。**71/73 没有 `WeaponManager`**（例外仅 `LCM_8` 与 `Type_068_Yuqing`）。完整名单见附录 A。
- **#34416 的 2,131 个 Factory 分布**：车辆 398 / 支援 323 / 步兵 294 / 空军 264 / 侦察 243 / 坦克 231 / 直升机 167 / 后勤 152 / 海军 59（8/13/6/7/10/9/11/3/12）。这 2,131 个里有 152 个后勤（有武器/战斗用途的），并非全部后勤都不涨经验。
- `TUniteAuSolDescriptor` 的 2,204 个中 2,202 个有 5 元 `ProductionPrice`；缺的 2 个是 **`Unit_Barge_OTAN #20259`、`Unit_Barge_PACT #20260`**（正好都在 #34811 的 73 里，无价格也就无需 XP 阈值）。
- 作为旁证：`#34811` 的单位 = 无武器/运输/弹药/FOB 这类“本来就不该在战斗里升老兵”的东西；`#34416` 的 2,131 个是完整可战斗单位池。这与“省略 `CanWinExperience` = false”一致，但只是相关，不是证明（EXP-01）。

---

## 5. 关系：`TModernWarfareExperienceLevelDescriptor`（6 个 top-level）

**不是本类字段，也没有 ObjectReference 连到本类。** 6 个对象 `#115161–#115166` 都是 **top-level** 对象，全库反查 **0 条入边**、无 ObjectReference 出边；但 RTTI 有：

- `TModernWarfareExperienceLevelDescriptor`（`re_rtti.txt:8646`）
- `TModernWarfareExperienceLevelDescriptorManager`（`:8647`）
- `TSingleton<TModernWarfareExperienceLevelDescriptorManager>`（`:8648`）

→ 它由**全局 manager 单例**收集/索引，而不是 selector 或本类引用。Runtime 侧还有 `TModernWarfareExperienceModule`（`:8650`）、`TModernWarfareUnitLogicExperienceModuleData`（`:8658,:14035`）。

| 列 | Fatigue_1 | Bleu | Regular | Veteran | Crack | Elite |
|---|---:|---:|---:|---:|---:|---:|
| `Level` | −1 | *(未写，推测 0)* | 1 | 2 | 3 | 4 |
| `TokenStringRepr` | EXPFATIG1 | EXPLEVEL0 | EXPLEVEL1 | EXPLEVEL2 | EXPLEVEL3 | EXPLEVEL4 |
| `Suppression_Regeneration` | 1 | 2 | 3 | 4 | 5 | 6 |
| `ChanceReussite_TestMoral` | 0.6 | 0.6 | 0.8 | 1.0 | 1.2 | 1.4 |
| `Vehicule_Chance_Toucher` | – | – | 0.08 | 0.16 | 0.24 | 0.32 |
| `Infanterie_Chance_Toucher` | – | – | 0.08 | 0.16 | 0.24 | 0.32 |
| `Avion_Chance_Toucher` | – | – | 0.10 | 0.20 | 0.30 | 0.40 |
| `Chance_Identification` / `Chance_Reperage` | – | – | 0.05 | 0.10 | 0.15 | 0.20 |
| `Artillerie_Dispersion` | −1.0 | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 |
| `DispersionMultiplier` | 1.25 | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 |
| `MargeDeReussite_Critique` | 0.05 | 0.05 | 0.07 | 0.10 | 0.15 | 0.20 |
| `Vehicule_CoefVitTourelle` / `Vehicule_CoefVitChassis` | 1.0 | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 |
| `Vehicule_Effet_Sonne` / `Infanterie_Effet_Sonne` | 10 | 10 | 8 | 6 | 4 | 2 |

- 全 6 个恒为 1.0：`MaxSuppressionDamagesMultiplier`、`StunDamagesToGetStunnedMultiplier`、`Infanterie_Coef_Dommages`、`Multiplicateur_Prix`、`Vehicule_Dispersion`；`StrategicMapMoralModifier` 全 0.1。所以“老兵加压制容量/眩晕阈值”在本数据里**没有**（钩子在、但值全 1.0）。
- 老手册 [Wargame Values Manual](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.tex) 的“Veterancy Bonus to Accuracy”给 Rookie/Trained/Hardened/Veteran/Elite = 0/+8/+16/+24/+32%，与上表 Level 0..4 的 0/0.08/0.16/0.24/0.32 **数值对齐**（手册用 Rookie/Trained/Hardened/Veteran/Elite，数据用 Bleu/Regular/Veteran/Crack/Elite；名字不一致但档数 5 档）。其 Suppression Cooldown 20/30/40/50/60 与上表 2/3/4/5/6 是 ×10 关系（和既有 CommonDamage 档案 §4.4 的结论一致）。
- `Bleu` 没写 `Level`，也没写 4 个 `*_Chance_Toucher` / 2 个 `Chance_*` 字段；是默认 0 还是继承/特殊逻辑，只能看引擎（该表另案）。`Fatigue_1`（Level −1）是低过 Rookie 的疲劳态（SuppRegen 1、散布倍率 1.25、命中加成缺失），何时用未知。
- `TShowRoomNdfDeckPack.ExperienceLevel`（131 个，值 1–4）与 `TShowRoomDeckSerializer.MaxExperienceLevel=5` 只是展示/牌组数据；`TDeckRulesModifier.ExperienceBonus`（6 个：`#121508–#121513`，值 1 或 2，工厂→初始经验/等级加成，由 `TShowRoomDeckRuleManager #121517` 引用）是牌组初始加成，**都不是本类**，也都与本类无引用链。

---

## 6. 怎么用 / 怎么改

### 6.1 选模板（NDF 原版）

| 想要 | selector | Default | 说明 |
|---|---|---|---|
| 普通可成长战斗单位 | 克隆 `#20865` | 克隆 `#34416` | 全字段：`ControllerName="ExperienceController"`、`CanWinExperience=True`、`ExperienceGainBySecond=0.1`、`KillExperienceBonus=2.5` |
| 不成长 / 纯运输/弹药/FOB | 克隆 `#21274` | 克隆 `#34811` | 同值，但**不写** `CanWinExperience` |

1. 新单位 `Modules["Experience"]` 指向克隆 selector；
2. 克隆 selector：`ControllerName="ExperienceController"`、`Selection=[#34407]`（**保留共享 filter 引用即可，不要改它**）、`Default` → 克隆描述符；原版 selector 无 `InitStage` / `_ShortDatabaseName`，不需要补；
3. 克隆描述符：`ControllerName="ExperienceController"`，然后按需改 `CanWinExperience` / `ExperienceGainBySecond` / `KillExperienceBonus`。

**要改的玩法效果与字段：**

| 目标 | 改法 | 预期（待测） |
|---|---|---|
| 完全不涨经验 | `CanWinExperience=false`（或删字段，未证等价） | 被动/伤害/击杀 XP 都停 |
| 关闭被动涨经验 | `ExperienceGainBySecond=0` | 只靠伤害/击杀拿 XP |
| 加快被动观测 | `ExperienceGainBySecond=1.0`（×10）或 `10` | 若 0.1/s 与阈值 30，5 分钟→30 秒 / 3 秒到 L1 |
| 击杀 XP ×4 | `KillExperienceBonus=2.5→10.0` | 按 `targetXPValue×bonus`，目标 XP 部分 ×4 |
| 改等级属性加成 | **不要改本类**；去 `TModernWarfareExperienceLevelDescriptor`（另案） | 命中/士气/压制恢复等在那张表 |

### 6.2 当前 `/unit` 扁平工程（`data/editor/project.json`）

该工程已导入 `Unit_T34_85M`；经验模块 id 是 `tmodernwarfareexperiencemoduledescriptor_34416`，link 为：

```json
{"controller": "ExperienceController", "default": {"$ref": "tmodernwarfareexperiencemoduledescriptor_34416"}, "selection": [{"$ref": "tmoduleselectorfilter_34407"}]}
```

安全操作序列（示例）：

```powershell
python core\unit_editor.py new-unit Unit_MyT34 --clone Unit_T34_85M
python core\unit_editor.py clone-module tmodernwarfareexperiencemoduledescriptor_34416 --id xp_custom
python core\unit_editor.py set xp_custom CanWinExperience false
# 或：set xp_custom ExperienceGainBySecond 0   /   set xp_custom KillExperienceBonus 10
python core\unit_editor.py link Unit_MyT34 ExperienceController xp_custom
python core\unit_editor.py check
```

- `link` 第 2 参数是 **controller 名**（`ExperienceController`），不是槽键 `Experience`。
- 工程是“扁平 link”模型：没有独立 `TModuleSelector` 对象；clone-module 只浅拷 JSON（本模块无子引用，足够）。要导出 NDF 时仍须按原版包 `TModuleSelector`（参见 `TModuleSelector` 档案）。

### 6.3 复制/克隆警告

**不要原地改 `#34416` / `#34811` / `#20865` / `#21274` / `#34407`。**

- `#34416`（及 `#20865`）各 2,131 单位共享，含全部 T-34 变体；
- `#34811`（及 `#21274`）各 456 单位共享；
- `#34407` 是 4,927 个 selector 共用的 filter；
- 先克隆描述符和 selector，再将新单位指向克隆对象。

---

## 7. 坑（详见 JSON `pitfalls`，这里列最要紧的）

1. **共享**：见 §6.3。改原件会波及 2,131 / 456 个单位（及 4,927 个 selector 的 filter）。
2. **`CanWinExperience` 缺省未知**：`#34811` 是不写该字段，不是写 False。Toolkit 说 Unset ≠ False / 0，回退依字段。不要直接断言“#34811 = 不可涨经验”当事实；它是**强推测**（旁证：其 456 个单位全为运输/导弹/FOB，71/73 个 AuSol 无 WeaponManager，2 驳船甚至没有 ProductionPrice）。→ EXP-01。
3. **等级表不在这里**：本类 0 出边。旧 `NDF_WEAPONS.md` 的“没有老兵加成机制”需纠正——`TModernWarfareExperienceLevelDescriptor` 有命中/士气/压制/散布等随 Level 变化的字段，且 RTTI 有 Manager 单例；但字段是否真的生效仍要测（EXP-06）。不要试图改本类来加“老兵命中”。
4. **`0.1` 不是“0.1 级/秒”**：Toolkit 是 `+value×0.2 per qualifying update`；阈值是 `firstProductionPrice×n×(n+1)`。别把每更新 0.2 系数填成 0.2 来“恢复原版 0.1/s”。
5. **`KillExperienceBonus` 不是伤害倍率**：是目标 XP 值的系数；`targetXPValue` / 是否叠加 damageXP 文档没写。2.5→10 只是“假设线性”的约 4×。
6. **Selector 的 filter**：两个经验 selector 都用 `Selection=[#34407]`（ParamId=11==1，无 Descriptor），**不是** OR(1,2) 的 `#34410`。ParamId 11=1 的上下文（军械库/战场）未定；改 `Selection` 会影响模块是否生效。不要改 `#34407`。
7. **三层命名**：`Modules` 槽键 `Experience` ≠ `ControllerName` `ExperienceController` ≠ 类名。`Damage.Experience` 是槽键字符串，不是引用。`link` 用 controller 名。
8. **别混淆**：`TDeckRulesModifier.ExperienceBonus`（工厂初始加成，6 个对象，值 1/2）、`TShowRoomNdfDeckPack.ExperienceLevel`（131 个，1–4）、`TShowRoomDeckSerializer.MaxExperienceLevel=5` 都与本类无引用关系；`TShowRoomNdfDeckPack` 的 `ExperienceLevel` 也不是 `TModernWarfareExperienceLevelDescriptor` 的引用。
9. **两个 selector 都没有 `InitStage` / `_ShortDatabaseName`**，两个描述符也没有；schema 只 4 个属性，不要照抄别的模块的 `_ShortDatabaseName`。
10. **`TModernWarfareExperienceLevelDescriptor` 的 `Bleu`** 未写 `Level`，Level 0/1 多个加成字段也缺省；Unset 语义依字段，别当 0 写死（另案）。
11. **2,587 的算法**：2,204 AuSol 全部 + 383 TUniteDescriptor；TUniteDescriptor 383 恰好= 有 ShowInMenu 的 383（360 枚导弹 ShowInMenu 全 False）。有 Experience 槽 ≠ 牌组可选老兵。
12. **73 个名单不全是车**：含运输直升机（CH-47/CH-53/Mi-6/Mi-26/SA 321 等）与 6 艘海军艇（2 驳船、LCM_8、LCU1610、Muna、Type_068_Yuqing）；别当纯陆上后勤。

---

## 8. 实验规格（全部 not_run；由 lead 统一测试通道执行）

| ID | 状态 | 改什么 | 观察什么 / 判读 |
|---|---|---|---|
| **EXP-01** canwin 缺省 vs false | not_run | 克隆 T-34 单位 + 克隆经验模块：A 原样 True；B `CanWinExperience false`；C `rm-prop CanWinExperience`（或克隆 #34811）；D 可选。分别 `link ... ExperienceController ...` | 同目标下看老兵徽记/经验条/晋升。A 涨、B 不涨；C 若同 B → 缺省=false，若同 A → 缺省=true。**也顺便测 Delete ≠ False** |
| **EXP-02** 被动速率 & qualifying | not_run | `ExperienceGainBySecond`：0 / 0.1 / 1.0（可加 10） | T-34 在角落静止若干分钟：0.1 若阈值 30 应约 5 分钟升 L1，1.0 约 30 s。若 1.0 也不升→“qualifying update”需条件；再测静止/移动、未接敌/接敌 |
| **EXP-03** 击杀系数 / targetXPValue | not_run | `KillExperienceBonus`：0 / 2.5 / 10；`ExperienceGainBySecond=0` 隔离 | 同一 Rookie T-34 对同价目标：满血一杀 vs 友军打残后补刀。看是否按目标价格缩放（再换两档目标）、击杀 XP 是否额外叠伤害 XP |
| **EXP-04** 阈值 & firstProductionPrice | not_run | 克隆 T-34，`ProductionPrice[0]` 15→30；保留 2.5 / 固定被动 | 第一次晋升所需击杀数/XP 或时间是否约 ×2；再测多级是累计 30/90/180/300 还是每级增量 |
| **EXP-05** 最高等级 & CanWinExperience=false | not_run | `KillExperienceBonus=1000`（或 `ExperienceGainBySecond=100`）快速升；在 Elite 时设 `CanWinExperience=false` | 是否停在 Level 4（Elite）；true 时满级后是否再涨；false 是否连伤害 XP 都停；非精英时 false 是否全停 |
| **EXP-06** 等级表联动 & selector 上下文 | not_run | ① 隔离副本改 `Veteran`（`#115164`）`Vehicule_Chance_Toucher` 0.16→0.5 或 `Suppression_Regeneration` 4→10；② 克隆 `#20865` 的 `Selection`→`[]` 或 `[#34410]` | ① 同 T-34 升到 Veteran 对同目标测命中/压制恢复是否显著变；证明 6 个 top-level 表真被读取。② 各上下文是否仍涨 XP → 判 ParamId 11=1 是否门控（参考 TModuleSelector TS1/TS2） |

> 执行注意：只做隔离 project / 隔离副本；不要动 `data/ndf/everything.ndfbin` 原库，不要动 `#34416/#34811/#20865/#21274/#34407`。EXP-06① 属等级表类，建议交该表负责人或单独标为 follow-up。

---

## 9. 未知项 / 开放问题（同 JSON `open_questions`）

1. `CanWinExperience` 缺省到底等于 false 还是 true（或上下文相关）？全库没有显式 False 样本。
2. “qualifying update”的条件、tick 长度（0.2 s 是类比，不是原文）、`BySecond` 与 `×0.2 per update` 的精确关系。
3. `KillExperienceBonus` 的 `targetXPValue` 定义、是否与 `damageXP` 叠加、溢出伤害/多单位/助攻规则、打无价目标（导弹/驳船）怎么算。
4. `promotionThreshold(n)` 的 n 是目标等级还是次数、累计还是增量；`firstProductionPrice` 是否 `ProductionPrice[0]`（按 T-34 15 推 30/90/180/300 未测）。
5. 等级表如何被索引（Level 字段？top-level 顺序？）、`Bleu` 未写 Level 的默认、`Fatigue_1`（−1）何时用、最高等级是否 Level 4（Elite）。RTTI 只能证明有 Manager 单例，不能证明键。
6. `CanWinExperience=False` 是只挡晋升还是挡所有 XP；满级后 XP 是否继续累计。
7. 两个 selector 的 `Selection=[#34407]`（ParamId=11==1）对应军械库还是战场；若只命中一个上下文，模块何时生效（TModuleSelector 档案未决）。
8. XP 在遭遇战/多人/战役是否保留；`TDeckRulesModifier.ExperienceBonus` 是初始等级还是 XP 倍率（Toolkit 只说 “Available veterancy adjustment”）。
9. 等级表字段的运行时生效范围（哪类单位/武器、是否真的用 Vehicule_Chance_Toucher 等）；旧 `NDF_WEAPONS.md` “无老兵加成机制”结论的冲突待 EXP-06 定性。
10. 是否有隐藏的 `TModernWarfareExperienceModuleDescriptor` 使用方式（无引用对象）：本类 2/2 都被 selector 引用；旧泛型 `TExperienceModuleDescriptor`、`TExperienceUpdaterService` 只在 RTTI 有（`re_rtti.txt:6955–6958`）而数据 0 对象，不影响本类结论。

---

## 10. 证据与来源（复核记录）

### 10.1 本轮全库重算（只读 `data/ndf/everything.ndfbin`，126,019 对象）

- `TModernWarfareExperienceModuleDescriptor` **恰 2 个**：`#34416` 四字段全；`#34811` 三字段（无 `CanWinExperience`），其余 bit 相同；均无 ObjectReference 出边。
- 入边：`#34416 ← #20865.Default`；`#34811 ← #21274.Default`（各 1 条）。两 selector 同构（ControllerName、Selection=[#34407]、无 InitStage/`_ShortDatabaseName`）；全库 ExperienceController selector 仅这 2 个。
- 入边对象：`#20865` ← 2,131 个 `TUniteAuSolDescriptor.Modules["Experience"]`；`#21274` ← 456 个（73 个 `TUniteAuSolDescriptor` + 383 个 `TUniteDescriptor`：360 个 `Missile_*` + 23 个 `Building_FOB_*`）。合计 **2,587**。
- `TUniteAuSolDescriptor` 2,204/2,204 有 Experience；`TUniteDescriptor` 383/2,641（383 = 全部有 ShowInMenu 的 383 个：导弹 360 个 ShowInMenu 全 False，FOB 23 个有 ProductionPrice）。
- 73 个 AuSol 的 Factory：3 后勤 66、12 海军 6、9 坦克页签 `Unit_HEMTT_E3` 1；71/73 无 WeaponManager（例外 LCM_8、Type_068_Yuqing）。2 艘 Barge 没有 ProductionPrice（全 AuSol 仅这 2 个缺）。
- T-34：`#19914` → selector `#20865`（Modules 第 8 槽）→ `#34416`；全部 5 个 T-34 变体同链同实例。`ProductionPrice=[15,15,15,15,15]`。
- 等级表：6 个 `TModernWarfareExperienceLevelDescriptor`（`#115161–#115166`）全 top-level、0 入边；Level/Token 见 §5；RTTI 有 `TModernWarfareExperienceLevelDescriptorManager` 单例（`re_rtti.txt:8646–8648`）与 `TModernWarfareExperienceModule` / runtime data（:8649–8650,:8658,:14035）。
- 同词无关项：`TModernWarfareDamageModuleDescriptor.Experience` 209/209 = `"Experience"`；`TDeckRulesModifier.ExperienceBonus` 6 个（`#121508–#121513`，值 1/2，被 `#121517` 引用）；`TShowRoomNdfDeckPack.ExperienceLevel` 131 个（1:85、2:21、3:14、4:11）；`TShowRoomDeckSerializer.MaxExperienceLevel=5`。

### 10.2 文档 / 社区来源

**仓库内**

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（本档案字段标准）；[04-move-sense.md](../04-move-sense.md) L235–250、L295–296（旧经验节，计数复核）；[00-overview.md](../00-overview.md) L32。
- [schema_reference.json](../../../data/reports/schema_reference.json) → `TModernWarfareExperienceModuleDescriptor`、`TModernWarfareExperienceLevelDescriptor`；`UNIT_SCHEMA.md` L54（ProductionPrice 第 0 项）、L472（本类 4 属性）；`UNIT_AUTHORING_GUIDE.md` L182、L215、L350。
- [TModuleSelector.json](../../../data/modules/deep/TModuleSelector.json) / [TModuleSelector.md](TModuleSelector.md)：`#34407` 共享 filter（4,927 条）、`ParamId 11=1` 无 Descriptor、T-34 selector 列表、ParamId 11 上下文未定。
- [TModernWarfareDamageModuleDescriptor.md](../deep/TModernWarfareDamageModuleDescriptor.md) §4.4（`Experience`="Experience" 槽键、209 个）；[TModernWarfareCommonDamageDescriptor.md](../deep/TModernWarfareCommonDamageDescriptor.md) §4.4（等级表全表、无入边）；[NDF_WEAPONS.md](../../NDF_WEAPONS.md) L278–280（被本档案订正的旧句）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) L67（稀疏实例）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L8646–8658、L14035、L6955–6958；`archive/shelved/bigmek_data/schema/property_classification.json`（objects 2 / units_using 2587）。
- `core/unit_editor.py`（命令语法）、`core/unit_model.py:95–102,116–129`（clone/link）、`data/editor/project.json`（T-34 的经验 link 现状）。

**社区（WGRD Mod Toolkit 本地镜像 `archive/research/...`）**

- `Mod-SDK-Public/src/content/docs/parameters/units.md` L28–50、L79：`CanWinExperience` / 每 update `value*0.2` / `Additional fraction` / `damageXP` / `killXP` / `promotionThreshold` / 老兵给 morale chance。
- 同目录 `values-and-ownership.md` L30–34（Unset 与 0/false/空不同，回退依字段）；`decks.md` L11–13、L28（ShowInMenu、MaxDeployableAmount、ProductionPrice、ExperienceBonus 的语义）；`movement-sensors.md` L69–73（识别概率的 experienceTerm）。
- `archive/research/rd_mod-src/.../XJU9_ZTZ_99A_CHI.unit.wsd` L144–154 等：社区作者内联的 Experience selector + 四字段，与 `#34416` 相同。
- [ResidentMario/wargame — Wargame Values Manual（.tex 原文，2026-12-21 读取）](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.tex)：Veterancy Bonus to Accuracy 0/8/16/24/32%、Suppression Cooldown 20→60、Dispersion / Stun 的老兵修正（与等级表数值对齐，可作交叉支撑）。
- 检索词：`CanWinExperience`、`ExperienceGainBySecond`、`KillExperienceBonus`、`TModernWarfareExperienceLevelDescriptor`、`veterancy`、`promotionThreshold`、`EXPLEVEL`。网页补充搜索到 [Wargame Wiki Morale and Veterancy](https://wargame.fandom.com/wiki/Morale_and_Veterancy)（本轮 fetch 超时，只读了搜索摘要：Rookie/Trained/Hardened/Veteran/Elite 的 accuracy 倍率 100/110/126/136/160%），未作为硬证据使用。

---

## 附录 A：`#34811` 的 73 个 `TUniteAuSolDescriptor`（全名单，按名字排序）

`Unit_AB204B_Cargo_NL` (#20300)、`Unit_AMX_PRVR_NL` (#18685)、`Unit_AS332_NOR` (#20322)、`Unit_AS532_Cougar_NL` (#20325)、`Unit_Alvis_Stalwart` (#18726)、`Unit_Amfibiebil_101` (#18729)、`Unit_Barge_OTAN` (#20259)、`Unit_Barge_PACT` (#20260)、`Unit_CAN_HLVW` (#18871)、`Unit_CH147` (#20353)、`Unit_CH47_Cargo_ANZ` (#20357)、`Unit_CH47_Super_Chinook` (#20360)、`Unit_CH53` (#20361)、`Unit_CH_47C_Supply_ITA` (#20363)、`Unit_Chinook_HC1` (#20365)、`Unit_DAF4440_Cargo_NL` (#18961)、`Unit_FAP_2026A` (#18982)、`Unit_FAP_2832A` (#18983)、`Unit_FIAT_6602_ITA` (#18984)、`Unit_H47J_JAP` (#20372)、`Unit_HEMTT` (#19075)、`Unit_HEMTT_E3` (#113400)、`Unit_HT40_Teretni` (#20383)、`Unit_Hkp_4A` (#20386)、`Unit_Iveco_ACM80_Cargo_ITA` (#19141)、`Unit_KM250_cargo_ROK` (#19193)、`Unit_KV_107IIA_JAP` (#20391)、`Unit_Kolos` (#19210)、`Unit_LCM_8` (#20269)、`Unit_LCU1610` (#20270)、`Unit_M35_Cargo` (#19410)、`Unit_M621_Cargo` (#19456)、`Unit_MAN_Kat1_6x6` (#19488)、`Unit_MC3_Cargo_ANZ` (#19495)、`Unit_MD_Jupiter_cargo` (#19497)、`Unit_MI26` (#20419)、`Unit_MI_4_CZ_LOG` (#20453)、`Unit_MI_4_HQ_NK` (#20455)、`Unit_MI_8P_KPI` (#20461)、`Unit_MI_8T` (#20462)、`Unit_MI_8T_LSK` (#20469)、`Unit_MTLBVM` (#19506)、`Unit_Mi_6` (#20477)、`Unit_Mi_6_CHI` (#20478)、`Unit_Mi_6_POL` (#20479)、`Unit_Muna` (#20272)、`Unit_Oshkosh` (#19609)、`Unit_P93_Scania` (#19612)、`Unit_RFA_CH53G` (#20492)、`Unit_Rio` (#19755)、`Unit_SAMIL_100_SA` (#19785)、`Unit_SAMIL_50_supply_SA` (#19787)、`Unit_SA_150` (#19792)、`Unit_SA_321_Superfrelon_SA` (#20501)、`Unit_SA_330L_Puma` (#20505)、`Unit_SX250_cargo` (#19832)、`Unit_Star_266` (#19880)、`Unit_T813` (#19980)、`Unit_T815_Kolos` (#19981)、`Unit_T815_RDA` (#19982)、`Unit_Terra_865BM_KPI` (#20001)、`Unit_Toyota_Type_73` (#20012)、`Unit_Trabant01` (#20015)、`Unit_Type_068_Yuqing` (#20290)、`Unit_Unimog_Cargo_ANZ` (#20114)、`Unit_Unimog_Cargo_DK` (#20115)、`Unit_Ural_375D_cargo` (#20117)、`Unit_Ural_4320` (#20118)、`Unit_VLRA_650` (#20137)、`Unit_Yasur` (#20546)、`Unit_ZIL_130_NK` (#20191)、`Unit_can_M35_Cargo` (#20217)、`Unit_dan_MD_Jupiter_cargo` (#20241)。

## 附录 B：`#21274` 的另外 383 个 `TUniteDescriptor`

- **360 枚 `Missile_*`**：如 `Missile_SAM_9M336_salvex3` (#94153) … `Missile_V3S_Snake` (#113238)；ShowInMenu 全 `[False,False,False,False,False]`。
- **23 个 `Building_FOB_*`**：`Building_FOB_ANZ` (#20835) … `Building_FOB_YUG` (#20857)；有 ProductionPrice / MaxDeployableAmount。

（这两组不逐一列名；用 `Modules["Experience"]` → selector `#21274` 即可复得。全库 `#21274` 入边 = 456 条。）

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://github.com/ResidentMario/wargame （Wargame Values Manual 仓库；2026-12-21 读取 .tex 原文）
