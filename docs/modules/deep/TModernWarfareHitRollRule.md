# TModernWarfareHitRollRule — 现代战争命中/暴击掷骰规则（深度档案）

> 类 `TModernWarfareHitRollRule`（现代战争命中与暴击概率规则）· **107 实例** · **4 个声明属性（全 Float32）** · 状态 `needs_test`（静态深挖完成；7 条实机实验待 lead 统一通道）· 总体置信度：确定（结构/数值/共享），命中–暴击公式另标“社区口径 / 待实测”。
> 数据：`data/ndf/everything.ndfbin`（原版 Build 131544）2026-12-21 只读重算；社区资料见 §11。
> 机读档案：`data/modules/deep/TModernWarfareHitRollRule.json`（本文件是它的展开版；数字同源）。

**图例：** ✅ = 本轮从 NDF 直接统计；🟡 = 社区资料（版本多为 2016，可能过时）；❓ = 未验证/资料冲突。`—` = 属性未写（**不是 0**）。

---

## 0. 核心结论（TL;DR）

1. **四个 Float32 的纯叶子对象，零出边。** `HitProbability`（静止基础命中）、`HitProbabilityWhileMoving`（移动基础命中）、`MinimalHitProbability`（最低命中概率/下限）、`MinimalCritProbability`（最低暴击概率/概率底）。无 List、无子对象引用。
2. **全库唯一入边 = `TAmmunition.HitRollRule`：2,092 条边 / 2,092 个弹药 → 107 条规则。** 逐对象扫 126,019 个对象只找到这一种引用。93/107 条被 ≥2 个弹药共用，14 条只被 1 个弹药引用；按弹药最多的是 `#34433`（266 个弹药），按单位最多的是 `#94202`（449 个单位/498 个挂载）。
3. **T-34 用两条规则。** AP #87905 与 HE #87906 共用 `#94387`（.40/.05/.05/.01），机枪 #81197 用 `#94136`（.10/.05/.05/.01）。`#94387` 被 66 弹药/121 单位共享，`#94136` 被 21 弹药/124 单位共享；**只克隆弹药不能隔离命中**。
4. **107 条里 104 条有已挂载弹药、覆盖 2,008 个单位**；3 条 0 单位：`#112824`（46 个弹药全 DEPRECATED）、`#112808`（唯一弹药 #112806 未挂载）、`#115187`（唯一弹药 #115186 未挂载，也是唯一 `MinimalCritProbability=0.05` 的规则）。
5. **异常两张。** `#98702`（.75→.85）与 `#98792`（.40→.50）是 WhileMoving > HitProbability 的 2 条；它们的挂载全都没写 `TirEnMouvement`（原版不能移动开火），所以原版里走不到这个分支。缺 `WhileMoving` 的 6 条是 `#34433,#94645,#95120,#95508,#95700,#97906`；后 5 条所有挂载都不可移动射击，`#34433` 的 7 个可移动挂载全是间瞄。
6. **NDF 只给四个锚点，不给公式。** 社区 2016 手册描述：基础值 → 目标尺寸/ECM/直射距离（每 175m +5%）/老兵（+8%…+32%）/士气（−20%…−60%）→ 下限 `MinimalHitProbability`；每命中基础 1% 暴击，超额准确率转暴击。**但命中上限有 70%/85%/100% 三种说法，`MinimalCritProbability` 被同时称作“下限”和“实际暴击概率”**，本轮没有引擎级证据，必须实机（§9）。

---

## 1. 它在武器链的位置、引擎何时用它

```text
TUniteAuSolDescriptor  Unit_T34_85M #19914
 └ Modules["WeaponManager"] → TModuleSelector #28612
     └ Default → TWeaponManagerModuleDescriptor #41579
         ├ TTurretTwoAxisDescriptor #53659（tourelle1）
         │   ├ TMountedWeaponDescriptor #70663 → TAmmunition #87905（85mm HEAT/AP）
         │   │        └ HitRollRule → TModernWarfareHitRollRule #94387  (.40/.05/.05/.01)
         │   └ TMountedWeaponDescriptor #70664 → TAmmunition #87906（HE）
         │            └ HitRollRule → TModernWarfareHitRollRule #94387  （同一个！）
         └ TTurretTwoAxisDescriptor #53660（tourelle2）
             └ TMountedWeaponDescriptor #70665 → TAmmunition #81197（DShK）
                 └ HitRollRule → TModernWarfareHitRollRule #94136  (.10/.05/.05/.01)
```

- **数据形状（✅）**：`schema_reference.json` 报 objects=107，props=4，全部 Float32；本轮重算一致。类声明属性顺序是 `MinimalCritProbability`、`MinimalHitProbability`、`HitProbability`、`HitProbabilityWhileMoving`。实例中可按任意顺序写（稀疏对象；`#34433` 只写了两个 Minimal）。
- **入边（✅）**：全库 126,019 个对象、所有属性递归扫描，目标为这 107 个对象的引用只有 `TAmmunition.HitRollRule`：**2,092 条边、2,092 个源对象、107 个目标，107 个全被用**。没有 TWeaponManager/Turret/MountedWeapon 或其他类直接引用它。
- **出边（✅）**：0。因此“子模块”在这层不存在；对象页到它就结束。
- **引擎何时读（🟡 语义，✅ 字段命名）**：开火时从弹药的 `HitRollRule` 取本对象。`HitProbability` 是卡面 **Accuracy** 的基准（0.40 = 40%）；移动分支在挂载 `TirEnMouvement=True` 时取 `HitProbabilityWhileMoving`。命中后另行判定暴击；暴击发生什么由 `TCriticalEffectModuleDescriptor` 的四向 `EffectsOnFront/Sides/Rear/FromTerrain` 及 `Roll {1:10}` 选效果（见 `docs/modules/deep/` 的伤害/致命伤档案与官方 Damage 页），**不是本类**。
- **间瞄（推断）**：`#34433` 的 266 个弹药中 242 个 `TirIndirect=True`，其已挂载的 167 个弹药**全部**是间瞄；它又恰好缺 `HitProbability`/`HitProbabilityWhileMoving`。最自然的解释是“间瞄落地用 `DispersionAtMin/MaxRange` 决定弹着，不走直接命中掷骰”；本轮只有结构证据，没有引擎/实机证据（HRR-T5）。间瞄的 `MinimalHitProbability`/`MinimalCritProbability` 是否仍用于爆炸暴击，未解。
- **导弹重掷（🟡，属 TAmmunition）**：导引弹在飞行中以 `TAmmunition.MissileTimeBetweenCorrections`（360 个弹药有该字段）间隔重新掷命中；所以卡面的静态概率不是一枚慢速远程导弹的最终命中率。这是本类之外的修正，改命中规则时要知道有这一层。

---

## 2. 四个声明属性逐个说

| 属性 | 类型 | 填充 | 实测值域 / 众数 | 社区语义（🟡） | T-34 |
|---|---|---:|---|---|---|
| `HitProbability` | Float32 | 106/107 | 0.05–1.0；20 个不同值；.60×13、.50×11、.45×11、.55×10、.40×9 | 静止/基准命中概率，**不是最终命中** | #94387=.40；#94136=.10 |
| `HitProbabilityWhileMoving` | Float32 | 101/107 | 0.05–1.0；19 个不同值；.05×14、.10×12、.20×10、.15×9、.35×8 | 满足挂载 `TirEnMouvement=True` 时的移动基础命中，**独立值非乘数** | 两条都=.05 |
| `MinimalHitProbability` | Float32 | 107/107 | **全部 0.05** | 修正后的命中下限 | .05 |
| `MinimalCritProbability` | Float32 | 107/107 | .01×106；.05×1（#115187） | 暴击率下限/基础概率，公式未定 | .01 |

> 全部是 0–1 的 Float32。原值并非十进制整齐数：.40 存为 `0.4000000059604645`，.05 存为 `0.05000000074505806`，.01 存为 `0.009999999776482582`。编辑时按 0.4/0.05 写即可，比较时不要直接 `==`。✅
>
> **卡面 ≠ 最终。** Toolkit：`HitProbability` 0.6 就是 60% base hit probability；rd_mod DATA_MODEL 明确注“×100=面板%，但‘实际命中’不是同一概念”。✅/🟡

### 2.1 `HitProbability` — 基础（静止）命中率

- **填充/分布 ✅**：106/107，唯一缺省 `#34433`。20 个不同现值，众数见上表；最小 .05（#96177），最大 1.0；**1.0 只在 `#112824`**（46 个弹药全 DEPRECATED，0 挂载/0 单位，不能当模板）。活动规则的最大值是 `#95006` 的 .95（13 弹药/18 挂载/15 单位，Bedouins、CAN_Scouts、Spetsnaz GRU/VMF 等侦察/狙击类）。
- **语义 🟡**：2016 手册：静态基础 Accuracy；Toolkit：基础命中概率，0.5=50%。它只是起点——同样 .40，T-34 在 1750m 打远处与近距离、对手尺寸/ECM/士气不同时，真实命中率不同。
- **典型值**：T-34 AP/HE .40、机枪 .10；`#95006` .95；`#96177` .05（8 弹药/9 单位的最差档）；`#94202` .15×55 弹药/449 单位是“最广泛低精度档”。
- **改法**：先 clone 规则 → 用 `unit_editor.py set <g_hit> HitProbability 0.8` 之类的命令或对象页改 → clone 该单位用的弹药并把 `HitRollRule` 指过去。不要写 40；不要写 >1.0（无原版样本）。改后卡面显示是 ×100 的 base，不会显示最终修正值。

### 2.2 `HitProbabilityWhileMoving` — 移动基础命中（门槛在挂载）

- **填充/分布 ✅**：101/107，19 个不同现值；.05×14、.10×12、.20×10、.15×9、.35×8；范围 .05–1.0。T-34 两条都 .05。
- **关系 ✅**：同时有 Hit 与 Move 的 101 条中，Move < Hit 81 条、= 18 条、> 2 条。18 条相等的例：`#94181`（.50/.50）、`#94270`（.40/.40）、`#94460`（.60/.60）、`#94555`（.80/.80）、`#102594`（.85/.85，Su-27K Flanker）。2 条大于：`#98702`、`#98792`（下）。
- **语义（强证据/有争论）**：2016 Internal Manual：“HitProbabilityWhileMoving 是武器在单位移动时的命中概率（只在非静止时用）”；同书 Stabilizers 节：“Red Dragon 把旧的整体命中乘法改成移动时的平直命中率”。Toolkit 写 “Base probability while the shooter moves”。但 Steam 玩家讨论说“Stabilizer 是移动时可用的准确率百分比，提高准确率会提高移动命中”。本轮数据无法裁决平直值 vs 比例（HRR-T3）。
- **门槛（✅ 挂载结构，🟡 引擎行为）**：只有挂载 `TMountedWeaponDescriptor.TirEnMouvement=True` 才能行进间射击，之后才读 `WhileMoving`；该字段**本身**不能让一门炮边走边打。T-34 主炮挂载 #70663/#70664 都没有 `TirEnMouvement`，所以虽然规则里有 .05，它仍不能移动射击；T-34 机枪挂载 #70665 有 `True`，所以移动时按 .05。另见 `TMountedWeaponDescriptor` 档案 §5.5（1,035 个未写 `TirEnMouvement` 的挂载其弹药仍有 WhileMoving>0）。**别从本字段反推可行进间射击。**
- **缺省 6 条（✅）**：`#34433`（266 弹药/171 单位，Hit 也缺）、`#94645`（3/3）、`#95120`（2/3）、`#95508`（1/2）、`#95700`（2/2）、`#97906`（2/1）。后 5 条的所有挂载都没有 `TirEnMouvement=True`，所以原版不会走移动分支；`#34433` 有 7 个 `TirEnMouvement=True` 的挂载，但全是 `TirIndirect=True`（Fremantle、Howitzer、PC_Chong_ju、Shmel 等）。缺省在引擎里到底回退到什么——0、MinHit .05、还是无效——**未测**。

| 规则 | Hit | Move | 弹药 | 单位 | 挂载 | 其中 TirEnMouvement=True |
|---|---:|---:|---:|---:|---:|---:|
| #34433 | — | — | 266 | 171 | 302 | 7（全 TirIndirect=True） |
| #94645 | .25 | — | 3 | 3 | 4 | 0 |
| #95120 | .60 | — | 2 | 3 | 6 | 0 |
| #95508 | .70 | — | 1 | 2 | 2 | 0 |
| #95700 | .45 | — | 2 | 2 | 4 | 0 |
| #97906 | .50 | — | 2 | 1 | 2 | 0 |

**WhileMoving > HitProbability 的 2 条异常（✅ 数据；行为❓）：**

| 规则 | Hit → Move | 弹药（已挂载/总数） | 单位 | 挂载 | 挂载的 TirEnMouvement=True 数 |
|---|---|---:|---|---:|---:|
| #98702 | .75 → .85 | #87147（1/1；Arme 54=SSM，PD 10，ProjectileType 5） | Unit_Redut_SSM | 1 | **0** |
| #98792 | .40 → .50 | #87300、#88627（2/3；#113172 未挂载；Arme 54/56，Proj 5） | Unit_Rubezh_SSM、Unit_Type_75_HJ_8_CHI | 2 | **0** |

- 旧仓库文档 `docs/NDF_WEAPONS.md §9`/旧编辑器注释说“若 WhileMoving > HitProbability，游戏按 0 计算”；**本轮在 Toolkit、2016 手册、Steam 摘要里都没有找到出处**，原版这两条又正好都在不能移动开火的武器上，所以静态数据既不能证实也不能证伪。**要启用移动开火（克隆挂载补 `TirEnMouvement=True`）时，先把 WhileMoving 降回 ≤ Hit；想验证就用 HRR-T4（.40/.85 vs .40/.40）。**

### 2.3 `MinimalHitProbability` — 最终命中下限

- **数据 ✅**：107/107，**全部 0.05**。T-34 两条都 .05；所有有 Hit/Move 的规则的值都 ≥ .05（无低于自身下限）。
- **语义（强证据 🟡）**：2016 Internal Manual 明确：“最低命中概率，通常 0.05；它给一次射击准确率能降到的下限设限（0.05 usual）”。Modding guide：“最低可能准确度 a weapon has after status effects are applied”。不是额外命中加成；它作用于各种修正之后（目标尺寸、ECM、失去士气、距离等），不是卡面显示的基础 Accuracy。
- **改法**：保留 .05 最稳。把 .05 改成 .30 会让所有“被压到多低”的命中至少 30%（是否直接抬高平静基础未测）；改 0 则允许命中归零。它不会把低精度枪的“基础 .10”改成 .05——它只是地板。改前 clone，且用 HRR-T2 验证。

### 2.4 `MinimalCritProbability` — 暴击率的下限 / 基础（语义未定）

- **数据 ✅**：107/107；`0.01` 有 106 条，唯一 `0.05` 是 `#115187`。T-34 两条都 .01。全库没有另一个独立的暴击率字段；它是唯一候选。
- **两种社区口径（🟡❓）**：
  - 2016 Internal Manual：“Minimal crit probability，设一个下限，让 crit chance 不得低于它（0.01 是通常值）”。
  - Modding guide（Google Docs，搜索摘要）：“MinimalCritProbability，武器对目标造成 critical damage 的概率（%）”。
  - 2016 Values Manual：**每次命中（hit）有基础 1% 概率暴击**——与 106/107 条 .01 完全对上；又说任何超过（该文写 85%）的准确率会加到暴击率上（原文自标 **POSSIBLY WRONG**）。Steam 200-Page Guide 与俄语新手指南说超过 **100%** 的部分加暴击；Steam 讨论有多人说全准确率封顶 **70%**、超出加暴击（“听说”）。三者互斥。
- **暴击是什么（✅ 官方语义）**：Eugen 官方 Damage 页列的是具体系统故障：Stabilizer hit（移动命中下降）、Fuel leak、Critical hit（额外伤害）、Ammunition hit（弹药架殉爆）、Jammed weapon、Crew KO、Turbine hit 等。这里的“暴击”是命中后触发 `TCriticalEffectModuleDescriptor` 四向效果表的选择（`Roll {1:10}` + `TimeOut` 等），不是通用 ×2。手册作者称“步兵免疫、即使没造成伤害也能暴击”；本轮未验证。
- **#115187 异常 ✅**：.05 的唯一持有者，只被未挂载的 `#115186` 引用。TAmmunition 档案记为 Flamethrower（`Arme=3`、`PhysicalDamages=2.0`、`TirIndirect=True`、`AffichageMenu` 缺省、`WeaponCursorType=6`；0 挂载/0 单位）。它更像被裁或测试残留，**不是“高暴击武器模板”**。
- **改法**：模板保持 .01；把它 .01→.50 看暴击发生率是否飙升（HRR-T6）。它不决定暴击效果类型，也不是暴击伤害倍率。不要用 #115187 做模板。

---

## 3. 命中与暴击是怎样算出来的（社区公式拼图 + 边界）

> **这一节的数值公式全部是社区口径，不是从 NDF 读出的，也没有本轮实测。** NDF 只给四个锚点；“怎么组合”要从 2016 手册/指南拼，但它们彼此有冲突，且 2026 年的原版是否仍完全一样未知。

### 3.1 命中：社区手册的拼法

2016 `Wargame_Values_Manual.tex`（Resident Mario）的可操作口径：

| 步骤 | 来源 | 社区描述 | 等级 |
|---|---|---|---|
| 起点 | 本类 | 静止 `HitProbability`；移动且 `TirEnMouvement=True` 时 `HitProbabilityWhileMoving` | 🟡 |
| 老兵 | 单位经验 → 命中修正 | Rookie +0%、Trained +8%、Hardened +16%、Veteran +24%、Elite +32%；手册示例 T-80U 基础 40% → Trained 43.2%、Veteran 49.6%（即 ×1.08/×1.24，而非 +8/+24 个百分点） | 🟡 乘性证据 |
| 直射距离 | 弹药 `PorteeMaximale` 等 + 射程几何 | **仅直射武器**：从最大射程每靠近 175m，+5% 绝对命中；手册例 BMP-3 2450m → `floor(2450/175)−1 = 13` 步 → 近距离最多 +65 个百分点。导弹不吃距离加成 | 🟡 |
| 目标尺寸 | 单位 `HitRollSizeModifier`（-0.2…0.1；不是本类） | “目标尺寸对命中的贡献”。旧手册表：Very Small −10%、Small −5%、Medium 0、Large +5%；现库实际值延伸到 ±0.2/±0.15，精确算子未公开 | 🟡/❓ |
| ECM | 单位 `HitRollECMModifier`（-0.1…-0.6） | 手册：Bad −10%…Exceptional −60%；Steam 讨论有人称是**除**准确率而非减；精确算子未公开 | 🟡/❓ |
| 士气 | 压制/恐慌 | Worried −20%、Shaken −40%、Panicked −60% | 🟡 |
| 下限 | 本类 | `p = max(p, MinimalHitProbability)`（0.05） | 🟡 |
| 导弹重掷 | 弹药 `MissileTimeBetweenCorrections` | 每 N 秒重掷；慢速远程导弹多次掷→实际命中低于静态 | 🟡 |
| 上限/溢出 | 社区，冲突 | 70% / 85% / 100% 三种；超出的准确率“加到暴击率” | ❓ |

**仅作示意的伪代码**（乘法顺序、是否封顶都没有确证，别当规范）：

```text
base = firing_move && mount.TirEnMouvement ? HitProbabilityWhileMoving : HitProbability
p = base × (1 + veterancy)                 # 这一项有 T-80U 示例支持
p = p + 5% × floor((max_range − target_range) / 175)   # 仅直射；方向上“越近越准”
p = p 再受目标尺寸(单位 HitRollSizeModifier)、ECM(单位 HitRollECMModifier)、士气修正
p 最终 = max(p, MinimalHitProbability)     # 至少 0.05；clamp 位置未实测
# 暴击率未定：社区只给“基础 1% + 命中溢出百分比”，阈值 70/85/100% 说法不一
```

**可见后果与提醒**：一张卡写 Accuracy 40% 只表示 `HitProbability=.40`；在近距离、精英、目标很大时，实际命中可显著高于 40%，甚至社区称能 >100%（溢出转暴击）。这也解释了“为什么同一把枪洗数据时不要拿卡面 × 发数直接估击杀”。**精确的最终命中率要由实机录样本（HRR-T7）反推，不应由本档案给出一个未经证实的等式。**

### 3.2 暴击：已知与未知

```text
每次“命中”（不是每次开火；是否每弹片/每爆炸伤害也掷，未证实）
  ├─ 社区基础：1% → 与 MinimalCritProbability=0.01 的 106 条吻合
  ├─ 社区额外：超过“命中上限”的准确率百分比加到暴击率
  │     2016 手册：上限 85%（原文标 POSSIBLY WRONG）
  │     Steam 指南：上限 100%
  │     Steam 讨论：“听说 70%”
  └─ 触发后：按被击中单位的 TCriticalEffectModuleDescriptor（前/侧/后/地形 4 张表）
        Roll {1:10} 选一个 TCriticalEffect_*；TimeOut/多轮效果/额外伤害……
```

- `MinimalCritProbability` 到底是“暴击率地板”还是“这个概率本身”：无解。数据上 .01×106、.05×1 的分布不可能区分。
- 官方 Damage 页和 `02-defense.md`：暴击是 **系统故障** 不是通用双倍伤害；具体包括 Stabilizer hit、Fuel leak、Critical hit、Ammunition hit、Jammed weapon、Crew KO、Turbine hit、Track/Transaxial、Gearbox 等。**本类只管触发概率，不改效果。**
- 暴击是否要在“造成伤害”的前提下（手册说“即使不能造成伤害的武器也能暴击”）、是否全体非步兵单位都行（手册说步兵免疫）、对建筑/飞机/舰船怎样——都属 `TCriticalEffect*` 的范畴，本轮未重测。

---

## 4. 共享与扇出（改前必看）

### 4.1 共享总览（✅）

- **107/107 全被引用**：2,092 个 `TAmmunition` 每个恰好 1 条 `HitRollRule` 边；每条规则被引用数 = 使用它的弹药数（不是挂载数）。
- **93 条被 ≥2 个弹药共用；14 条只被 1 个弹药引用**：`#94800, #95508, #96558, #97454, #98702, #99675, #100415, #100477, #100524, #100727, #102594, #102812, #112808, #115187`（其中后 2 条是未挂载孤儿）。
- 每规则弹药数：中位数 **13**，均值 19.55，范围 1–266；单位数：中位数 **16**，均值 35.5，范围 0–449；挂载数：中位数 22，均值 46.6，范围 0–498。
- 集中度：Top1 弹药 `#34433` 占 12.7%；**Top10 共 837/2,092 = 40.0%**。
- 单位并集 = **2,008**（所有有 `WeaponManager` 的单位）。同一个规则可以覆盖多类单位：#94387 的 121 单位里既有坦克/装甲车也有 MILAN 步兵；#94136 同时覆盖 T-55/BTR 与 UH-1、AH-1J 等航空机枪。改一处会波及不同兵种。
- 只有 **104/107** 条规则通过正常挂载链到达单位；3 条 0 单位见 §4.3。

### 4.2 按弹药 Top 10（同时是 40% 弹药的命中表）

| 规则 | Hit | Move | 弹药（已挂载） | 挂载 | 单位 | 间瞄 / DEPRECATED | 备注 |
|---:|---:|---:|---:|---:|---:|---:|---|
| #34433 | — | — | 266（167） | 302 | 171 | 242 / 85 | 最大共享；全部已挂载=间瞄 |
| #94181 | .50 | .50 | 87（69） | 173 | 142 | 11 / 13 | 静止=移动 |
| #95273 | .30 | .30 | 70（54） | 186 | 141 | 8 / 2 | 静止=移动 |
| #94270 | .40 | .40 | 68（61） | 208 | 181 | 3 / 2 | 静止=移动；按单位数第3 |
| #94387 | .40 | .05 | 66（63） | 161 | 121 | 0 / 0 | **T-34 AP/HE** |
| #94274 | .30 | .15 | 65（61） | 278 | 156 | 0 / 0 | |
| #94244 | .20 | .20 | 60（43） | 113 | 96 | 18 / 12 | |
| #94202 | .15 | .05 | 55（48） | 498 | **449** | 0 / 0 | **按单位/挂载最多** |
| #94460 | .60 | .60 | 54（51） | 116 | 99 | 0 / 2 | |
| #112824 | 1.00 | 1.00 | 46（0） | 0 | 0 | 19 / 46 | **全 DEPRECATED，别用** |

按**单位数**的 Top 10 次序不同：`#94202` 449 → `#94292` 240（.20/.10，38 弹药/299 挂载） → `#94270` 181 → `#34433` 171 → `#94274` 156 → `#94181` 142 → `#95273` 141 → `#94268` 126（.30/.20） → **`#94136` 124（T-34 机枪）** → `#94387` 121。**“按弹药最多”≠“按单位最多”**：#34433 的 266 弹药只有 167 个已挂载（这 167 个全是间瞄；另有 14 个非弃用间瞄未挂载、85 个 DEPRECATED），单位 171；#94202 只有 55 个弹药但 498 挂载/449 单位。

### 4.3 零单位的三条规则（别当模板 ✅）

| 规则 | Hit/Move/MinHit/MinCrit | 弹药 | 说明 |
|---|---|---:|---|
| #112824 | 1.0 / 1.0 / .05 / .01 | 46 | 46 个全部 `Name=DEPRECATED`，0 挂载、0 单位；1.0 的来源，不是可用武器 |
| #112808 | .45 / .40 / .05 / .01 | 1 | 仅 #112806：未挂载、0 单位；`PhysicalDamages 1.0`、`PorteeMaximale 33800`≈455m、无 `Arme`、光标 6、`AffecteParNombre=True`（小口径疑似残留） |
| #115187 | .30 / .20 / .05 / **.05** | 1 | 仅 #115186（Flamethrower、Arme 3、PD 2.0、TirIndirect=True，未挂载/0 单位）；唯一 MinCrit=.05 的来源 |

其余 104 条都至少有 1 个已挂载弹药 / 1 个单位。单弹药的 14 条里，除 #112808/#115187 之外，规则（#94800/#95508/#96558/#97454/#98702/#99675/#100415/#100477/#100524/#100727/#102594/#102812）都恰好挂到 1 个弹药身上。

---

## 5. T-34 链的具体 id 与值（✅）

| 炮塔 | 挂载 | 弹药 | 弹种（Ta 档案） | 规则 | Hit / Move / MinHit / MinCrit |
|---|---|---|---|---:|---|
| `TTurretTwoAxisDescriptor #53659` | `#70663` | `#87905` | 85mm HEAT/AP，Arme 44，PD 1.0，射程 130000≈1750m | **#94387** | **.40 / .05 / .05 / .01** |
| `TTurretTwoAxisDescriptor #53659` | `#70664` | `#87906` | HE，Arme 3，PD 3.0 | **#94387** | 同上（共用） |
| `TTurretTwoAxisDescriptor #53660` | `#70665` | `#81197` | DShK 重机枪，Arme 1，PD .75，射程 78000≈1050m | **#94136** | **.10 / .05 / .05 / .01** |

- 链：`Unit_T34_85M #19914 → selector #28612 → manager #41579 → turret #53659/#53660 → mount #70663/#70664/#70665 → ammo #87905/#87906/#81197 → rule #94387/#94136`。
- **#94387**：66 弹药（63 已挂载）/ 161 挂载 / 121 单位；含 T-34 系、M24 Chaffee、M36 ROK、M47/M48、AMX-13/90、大量 MILAN/ATGM 步兵等。**#94136**：21 弹药（20 已挂载）/ 181 挂载 / 124 单位；含 T-55/T-62 系、BRDM/BTR、Mi-2、UH-1 等。两个都不是 T-34 私有。
- T-34 主炮在 1,750m 的最大射程下卡面 Accuracy 40%，移动 5%（但主炮挂载没写 TirEnMouvement，不能移动开火）；机枪 10%，移动 5%（#70665 有 TirEnMouvement=True）。
- **改动关系**：AP #87905 与 HE #87906 共享 #94387；只改 AP 的命中需只克隆 #87905 并让它指向新规则；要两行一起 80% 可共指同一个新规则；机枪是独立的 #94136，不受影响。

---

## 6. 拼装 / 编辑器里怎么用

### 6.1 选模板

| 用途 | 模板（规则） | 值 | 共享/单位 | 备注 |
|---|---|---|---:|---|
| 直射坦克炮/火炮 | `#94387`（T-34 AP/HE） | .40/.05/.05/.01 | 66 弹药 / 121 单位 | 最常用“主炮/ATGM”模板之一，AP/HE 共规则本身示范 |
| 机枪/高射速小口径 | `#94136`（T-34 DShK） | .10/.05/.05/.01 | 21 / 124 | 高射速、低基础；21 弹药但 181 挂载 |
| 广泛低精度机炮/小口径 | `#94202` | .15/.05/.05/.01 | 55 / 449 | 按单位最多 |
| 高精度狙击/侦察 | `#95006` | .95/.20/.05/.01 | 13 / 15 | 活动最高 Hit；见 §2.1 |
| 静止=移动的稳定武器 | `#94270` | .40/.40/.05/.01 | 68 / 181 | 只示范可行走射击的同值对；要同值先确认挂载有 TirEnMouvement |
| 间瞄火炮/迫击炮 | `#34433` | **无 / 无** / .05/.01 | 266 / 171 | 原版缺两个主概率；别直接填 .40（HRR-T5 未做前） |
| 高移动的导弹载机 | `#102594` | .85/.85/.05/.01 | 1 / 1（Su-27K） | 仅示例；不是通用推荐 |

> 模板只是“起点数据”。要换角色（炮→导弹、直射→间瞄、地面→飞机）时优先找**同角色原版规则** clone；不要因为某值顺眼就套。#102594 是飞机反舰导弹，不是通用直射模板；#112824/#115187/#112808 绝不要用（§4.3）。

### 6.2 对象页 / CLI 的最小流程（以 T-34 把 AP/HE 命中改 80% 为例）

```powershell
# 1) 克隆规则（在 data/editor/project.json 里变成独立模块；前缀 tmodernwarfarehitrollrule_）
python core\unit_editor.py clone-module tmodernwarfarehitrollrule_94387 --id g_hit
python core\unit_editor.py set g_hit HitProbability 0.8

# 2) 克隆需要改的弹药（AP 与 HE 想一起变就各克隆一份，并共指同一新规则）
python core\unit_editor.py clone-module tammunition_87905 --id g_ammo_ap
python core\unit_editor.py clone-module tammunition_87906 --id g_ammo_he
python core\unit_editor.py set g_ammo_ap HitRollRule '@g_hit'
python core\unit_editor.py set g_ammo_he HitRollRule '@g_hit'

# 3) 克隆挂载（#70663 指 AP、#70664 指 HE），改 Ammunition 指向克隆弹药
python core\unit_editor.py clone-module tmountedweapondescriptor_70663 --id g_gun_ap
python core\unit_editor.py clone-module tmountedweapondescriptor_70664 --id g_gun_he
python core\unit_editor.py set g_gun_ap Ammunition '@g_ammo_ap'
python core\unit_editor.py set g_gun_he Ammunition '@g_ammo_he'

# 4) 继续向上：克隆炮塔 #53659，改 MountedWeaponDescriptorList 指 g_gun_ap / g_gun_he；
#    克隆管理器 #41579 改 TurretDescriptorList → 新炮塔；克隆 selector 或按单位链重接。
#    编辑器自带的 Unit_T34_85M 副本可只跑关键改动，但原弹药/规则都是共享的，必须深克隆到自己的链。
```

- **对象页路径**：`Unit_T34_85M` → `WeaponManager`（TModuleSelector #28612）→ `#41579` → 炮塔 `#53659` → 挂载 `#70663` → 弹药 `#87905` → `HitRollRule #94387`。此页直接改四个字段；要换引用需在弹药/挂载页的引用槽里选择新克隆（页面的“克隆此对象”会分配新对象 id）。
- **只改数值不改命中**：不要克隆本类；继续共享原规则。只改命中：规则 + 弹药都必须克隆；挂载的 `Ammunition` 也要指向克隆弹药；若还要隔离整单位，再克隆炮塔/管理器。
- **克隆规则本身不会改变弹药的引用**；必须显式 `set <clone_ammo> HitRollRule '@g_hit'`。反过来说，只克隆弹药而不重接规则，就是“改了白改”（仍是共享原规则）。
- **移动命中**：只改 `WhileMoving` 不够；验证时先克隆该挂载，`set g_gun TirEnMouvement True`（原本没写的才写），再接回 #94136/#94387 的克隆规则。注意原版没有任何 Bool=False 的 `TirEnMouvement`（False 与原版稀疏惯例相反）。
- **新属性**：本类只允许这 4 个；不要塞 `Visibility...`、`MoralRoll...` 等；严格 schema 会校验。
- **落地状态**：当前 `core/unit_editor.py` / `assemble_model.py` 只写 `data/editor/project.json` 草稿，尚不导出 `.ndfbin`；本轮未进游戏。所有测试条目只是规格。

---

## 7. 坑（按事故概率排序）

1. **只克隆弹药 = 命中没隔离。** 2,092 个弹药 → 107 个规则。clone 规则 → 改 → 重接克隆弹药 → 重接挂载，顺序不能省。T-34 直接改 #94387 会动 66 弹药/121 单位。
2. **T-34 AP 与 HE 共用一个规则。** 只重接 AP 的克隆弹药，HE 仍 40%；不要以为克隆了 #87905 就同时隔离了 #87906。
3. **WhileMoving 是命中值，不是“稳定器百分比”的乘数（社区口径）；并且挂载 `TirEnMouvement` 才是门槛。** T-34 主炮规则有 .05 但挂载没写 → 不能行进间射击。改 WhileMoving 不会自动获得移动开火能力。
4. **“WhileMoving > Hit → 按 0”是旧仓库说法，没有外部来源。** 两个反例 #98702/#98792 的挂载全不能移动开火；要启用移动开火，先改回 ≤ Hit，或做 HRR-T4。不要把旧注释当定论。
5. **缺省不是 0。** #34433 缺 Hit 与 Move（266 弹药）；另外 5 条缺 Move（#94645/#95120/#95508/#95700/#97906）。后 5 条的挂载无移动射击；#34433 的 7 个 `TirEnMouvement=True` 挂载全为间瞄。不要给它们随便补 .40/.05。
6. **卡面 40% 不是最终命中率。** 还有距离、目标尺寸、ECM、老兵、士气、下限、导弹重掷。反过来也不能把卡面 40% 兜底成“永远不会超过 40%”（社区称超额转暴击）。精确公式在本档案只到 §3 的社区近似。
7. **暴击≠双倍伤害，本类不控制暴击效果。** 官方 Damage 页列的是系统故障；选择哪条故障在 `TCriticalEffectModuleDescriptor` 四向 Roll 表。改本类只动概率。
8. **`MinimalCritProbability` 语义/溢出是冲突区，不是定论。** 70/85/100% 上限、floor vs 实际概率，来源矛盾；别在 KB/UI 里写成唯一公式。先 HRR-T6/T7。
9. **#112824 / #115187 / #112808 是异常孤儿。** #112824=1.0/1.0 但 46 弹药全 DEPRECATED；#115187=唯一 .05 暴击但只连未挂载 #115186；#112808 只连未挂载 #112806。活动最高 Hit 是 #95006 的 .95。
10. **#34433 不是“纯间瞄模板”。** 266 弹药里 242 间瞄、85 DEPRECATED、167 已挂载（**全是间瞄**）；有 24 个非间瞄准 DEPRECATED 但未挂载。不要在它上面补直射概率。
11. **数值必须是 0–1 的 Float32。** `.40` 实际存 `.4000000059604645`；`40` / `"0.4"` / 带逗号字符串不可。`.23` 这种怪值存在（#95334 Hit=.23、#95059 Move=.23）；比较 Hit 与 Move 时别用显示字符串或格式化值。没有 schema 硬限，但大于 1.0/负数没有原版样本。
12. **只读静态分析 ≠ 实测。** 本档案所有公式、战斗行为均未进游戏；`tests` 全部 `not_run`。编辑器的克隆也不产生 `.ndfbin` 导出。

---

## 8. 证据、复算方法

- **规模**：`TModernWarfareHitRollRule` 107 个对象；类声明 4 个属性，全部 `Float32`；无 List/Map/ObjectReference。✅
- **填充率**：`MinimalHitProbability` 107/107；`MinimalCritProbability` 107/107；`HitProbability` 106/107；`HitProbabilityWhileMoving` 101/107。✅
- **入边**：全库逐对象递归 walk 所有属性值，得到唯一 label `TAmmunition.HitRollRule`，共 2,092 条边；无其他引用；无出边。这和 `docs/modules/deep/TAmmunition.md §6.1` 的 2,092→107 一致。✅
- **共享复算**：用 `TAmmunition → TMountedWeaponDescriptor → *Turret*.*MountedWeaponDescriptorList → TWeaponManagerModuleDescriptor.TurretDescriptorList → TModuleSelector(Default/Selection) → TUniteAuSolDescriptor.Modules` 贴标签/去重，得到每条规则的弹药、已挂载弹药、挂载、单位数；单位并集 2,008；每条规则的明细见附录全部 107 行。✅
- **T-34**：`Unit_T34_85M #19914` 的 25 项 Modules；WeaponManager selector #28612→manager #41579；两炮塔 #53659/#53660；3 挂载 #70663/#70664/#70665；3 弹药 #87905/#87906/#81197；2 规则 #94387/#94136；与 `docs/modules/01-weapons.md`/`TAmmunition.md` 的既有值一致。✅
- **异常/缺省**：见 §2.2、§4.3 表格；逐条核对 `HitProbability`/`HitProbabilityWhileMoving` 缺失与 `TirEnMouvement=True`。✅
- **只读脚本**（都在 `%TEMP%`，未入库、未写 NDF）：`hitrule_analyze.py`（全 107 规则表、共享、值分布）、`hitrule_anomaly.py`（缺省/异常/移动门控）、`hitrule_summary.py`（集中度/单位并集/中位数）、`hitrule_classify.py`（#34433 间瞄/DEPRECATED 分类）、`mk_hitrule_table.py`（附录表）。临时输出 `hitrule_rows.json` 含每条规则的全部弹药 id 与单位 id，可复核。
- **统计口径提醒**：`n_deprecated` 按弹药 `Name` 的 LocalisationHash 3733148（=DEPRECATED）统计，107 条合计 167，与 `TAmmunition.md` 的 167 一致；`n_indirect` 按 `TirIndirect` 存在且真统计，合计 362，与全库 362 一致。#34433 分类已单独用 `TirIndirect/Name/已挂载` 三维重算。

---

## 9. 待做实验（全部 not_run；lead 统一通道）

| ID | 测什么 | 改法与对照 | 判定 / 预期 |
|---|---|---|---|
| **HRR-T1** | 基础命中 & 共享隔离 | 复制 T-34；clone #94387→ g_hit，Hit .40→.80；clone #87905/#87906 → g_ap/g_he，两者 HitRollRule→g_hit，clone 挂载 #70663/#70664 重接；MG 不动。镜像只重接 AP | 卡面 AP/HE 40%→80%、MG 仍 10%；原 #94387/#94136 使用者的值不变。若只克隆弹药就全变 → 未隔离。 |
| **HRR-T2** | MinHit 是否最终下限 | clone #94387 两臂：Hit=.10、MinHit=.05（对照） vs .30（处理）；高射速/多轮静止射击：先 calm 满距做基线，再在 panicked（−60% → 约 .04，低于 .05）下对比；记录命中率 | 处理臂被压低时最终命中仍约 30%（卡面基础仍 .10）；对照臂 calm 约 10%、panicked 被 .05 钳到约 5% → 下限成立。若处理臂 calm 就被抬到 30% 则钳所有最终命中；若 calm 仍 10% 而 panicked 才 30%，也属“修正后下限”。若无效/更复杂，回写 open_questions |
| **HRR-T3** | TirEnMouvement 门槛 + 独立值 | clone #94387 Move .05→.20，clone AP 弹药/挂载 #70663 并补 TirEnMouvement=True；对比移动/静止命中；另设 Move=.40 臂；不改 TirEnMouvement 的挂载作对照 | 原挂载不能移动开火；补 True 后移动命中按 .20（.40 臂按 .40）而非 base×比例；静止仍 .40。否则社区“平直值”说法要改 |
| **HRR-T4** | WhileMoving>Hit 的运行分支 | clone #94387：Hit=.40、Move=.85、MinHit=.05；clone #87905/#70663 重接并补 TirEnMouvement=True；对照 Move=.40 | ~0% → 旧“按 0”说法；~85% → 直接取值；~40% → 被 base 钳/回退。也可复制 #98702 的 Redut_SSM 并补 True 复测 |
| **HRR-T5** | 缺字段回退 | A：clone #87905 为 AP 弹药，HitRollRule 指 clone 的 #34433（两主概率缺省）；读卡面并打静止靶。B：clone #94645（Hit=.25/Move 缺）接到补了 TirEnMouvement=True 的挂载 | A：分清默认 0 / .05 floor / 间瞄不走掷骰；B：分清缺 Move=0 / 用 Hit / 用 MinHit。原值不要提前填 |
| **HRR-T6** | MinimalCritProbability 作用 | clone #94387 MinCrit .01→.50，Hit 保持 .40；clone AP 弹药/挂载；打高血量靶记录 ≥200 命中中的暴击飘字/故障；另做 .01 对照与 Hit=.10 臂 | 暴击率约 50% → 它是实际概率/基础；仍约 1% → 只是下限；更低/异常 → 另有算法。暴击效果类型应只随靶的 TCriticalEffect 表变化 |
| **HRR-T7** | 溢出准确率→暴击 & 修正粗检 | 用 T-34 AP 克隆比较原 #94387（.40/.05）与 Hit=.95/Move=.95 的克隆；近距/精英/大尺寸目标尽量推高命中；记录实际命中率与暴击率；做 rookie/远/小靶 与 elite/近/大靶 对照 | 若高精度臂实际命中不超 cap 而暴击率升高 → 支持“超额转暴击”；70/85/100% 哪个对、修正是否 +5%/175m、×1.08 等一起看曲线。不符则保留公式未知 |

> 旧实验 E4（基础 .40→.80）≈ HRR-T1；旧 E13（#98702 的 .85→.75 比移动命中）≈ HRR-T4 的变体。**本档案没有启动游戏，七项全未执行。**

---

## 10. 开放问题（不确定项及已查范围）

1. **最终命中公式/顺序/上限**：查过 Toolkit `weapons.md`/`units.md`（只有语义）、rd_mod 文档（无公式）、2016 两本社区手册（近似）、Steam 搜索（冲突）；没有引擎反编译或本轮采样。需要 HRR-T2/T3/T7。
2. **准确率上限/溢出**：85%（2016 手册自标 POSSIBLY WRONG） vs 100%（200-Page Guide、俄语指南） vs 70%（Steam 讨论帖“听说”）。无代码出处。
3. **`MinimalCritProbability`** 是“下限”还是“实际暴击率/基础”：2016 手册说下限，Modding guide 说实际概率；数据没有第二个字段，无法从静态区别；溢出是 `max`/相加/相乘未知。需 HRR-T6/T7。
4. **WhileMoving>Hit 行为**：旧仓库“按 0”说法无外部出处；两个异常规则的挂载都不能移动开火。需 HRR-T4。
5. **缺字段回退**：#34433 缺 Hit 与 Move（266 弹药，已挂载 167 个全间瞄）；5 条缺 Move 的规则所有挂载不可移动开火；#34433 的 7 个可移动挂载全间瞄。是 0、MinHit、另有默认，还是间瞄根本不用，未测（HRR-T5）。
6. **WhileMoving 是平直值还是基础×百分比**：2016 Internal Manual 说 Red Dragon 已改成 flat hit chance while moving；Steam 玩家说 stabilizer 是“移动时可使用的准确率百分比”。两说并存；需 HRR-T3 的 .20/.40 对照。
7. **间瞄是否完全不掷直接命中**：仅由 #34433 缺两值 + 242/266 间瞄 + 已挂载 167 全间瞄推断。间接爆炸/压制能否暴击、MinHit/MinCrit 对间瞄是否有效，未知。
8. **#115187（MinCrit=.05）来历**：只连未挂载 #115186（Flamethrower 型、PD2、TirIndirect、0 单位）；#112808 只连未挂载 #112806；#112824 的 46 弹药全 DEPRECATED。无本地/社区文档说明，疑为测试/裁减残留，不能当模板。
9. **暴击触发边界**：官方说“critical blows”是系统故障，2016 手册说命中即掷、即使没造成伤害也能暴击、步兵免疫；本类与 `TCriticalEffectModuleDescriptor` 的交接条件（是否要造成伤害/穿透、每发或每片）未在本轮重测。
10. **编辑器/回写**：没有 `.ndfbin` 导出链路，Float32 写入精度与游戏显示/重读未验证；卡面实时刷新未验证；全部为后续实验前置风险。

---

## 11. 来源

**本项目数据与笔记（本地）**
- `data/ndf/everything.ndfbin` + `core/ndf_explore.py`、`core/nest_graph.py`：本轮 `%TEMP%` 只读重算（107 实例、2,092 入边、共享/单位覆盖、T-34 链、全部 107 表）。
- `data/reports/schema_reference.json` → `TModernWarfareHitRollRule`（objects=107；4 props；used/total 106/101/107/107；samples）。
- `docs/modules/01-weapons.md` §TModernWarfareHitRollRule（旧浅层参考；其中“WhileMoving>Hit 按 0”只是旧笔记，未证）、§总览、实验候选清单。
- `docs/modules/00-overview.md` §3.3、§5（共享、异常、待验证项）。
- `docs/modules/deep/TAmmunition.md` §6.1（2,092→107，#34433/#94387/#94136 的先前统计；#112806/#115186 孤儿；DEPRECATED）。
- `docs/modules/deep/TMountedWeaponDescriptor.md` §5.5（TirEnMouvement 是移动射击门槛；1,035 个未写挂载仍有 WhileMoving>0）、§6（T-34 挂载）。
- `docs/UNIT_AUTHORING_GUIDE.md` §1.3–1.4、§3.4、§4.4、§5（T-34 链、克隆步骤、`HitRollRule → tmodernwarfarehitrollrule_94387`）。
- `docs/NDF_DATA_GRAMMAR.md` §1.3–1.4、§5.2（严格 schema、稀疏实例、Float32、弱类型引用、链）。
- `docs/NDF_WEAPONS.md` §9（旧“WhileMoving > Hit 按 0”说法；本轮查无外部出处，保留为未验证）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md`（Accuracy / Moving accuracy / Minimum hit & critical chance；0.5=50%；Mount 的 fire while moving；Indirect fire）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`（Size modifier / ECM modifier 是 hit calculation 的贡献项；无公式）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md`（Unset 不同于 0/false；删除字段≠清零）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md`（HitProbability 是比例 0.6=60%；GUIDANCE→hit-roll rule 编辑位置）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §命中（四字段；“×100=面板%，与‘实际命中’不是同一概念”）；`archive/research/rd_mod-src/development/README.md`（0–1 比例；共享命中规则应独立克隆）。

**社区/官方（外部，按本轮查阅方式）**
- [Wargame: Red Dragon Mechanics Manual（Wargame_Values_Manual.tex，Resident Mario，2016）](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.tex) — Base Accuracy / Size / ECM / Distance（+5%/175m、仅直射）/ Veterancy（+8/16/24/32%）/ Critical Hits（基础 1%、超过 85% 转暴击、原文 POSSIBLY WRONG）/ Stabilizers（Red Dragon 改为 flat hit chance while moving）/ Morale（−20/−40/−60%）。**本轮通过网络抓到全文并逐节读取。**
- [Wargame: Red Dragon Internal Mechanics Manual（Wargame_Internal_Values_Manual.tex，2016）](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex) — HitRollRule 四变量定义：MinimalHitProbability 是 floor、MinimalCritProbability 是 crit floor、HitProbability 是基础、WhileMoving 是移动命中且只在非静止时用；TirEnMouvement 的 [STAT]/[F&F]/[SA] 标签说明。**本轮抓到全文并查阅。**
- [Eugen 官方 Damage system 页](http://www.wargame-rd.com/en/rd-gameplay-damage.html) — 暴击=具体系统故障列表，不提供概率公式。**本轮抓到。**
- [Modding guide wargame red dragon（Google Docs）](https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic) — 搜索摘要：MinimalHitProbability 是状态效果后最低可能准确度、MinimalCritProbability 写作“% chance to deal critical damage”、HitProbability 基准、HitProbabilityWhileMoving 需稳定器、建议 copy module。**页面抓取超时，只读到搜索摘要，未读到全文。**
- [200-Page Guide to Wargame: Red Dragon（Steam）](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292) — 搜索摘要：高老兵近距命中可 >100%，多余命中加暴击率；稳定器是移动命中。**只读到搜索摘要（Steam 页面抓取超时）。**
- [Wargame Red Dragon 新手机制指南（俄语，Steam）](https://steamcommunity.com/sharedfiles/filedetails/?id=801941489) — 搜索摘要：超过 100% 的多余命中每个百分点增加暴击伤害概率。**只读到搜索摘要。**
- [Steam “How does ECM work”](https://steamcommunity.com/app/251060/discussions/0/2534848209927014345)（玩家传闻准确率封顶 70%→超出转暴击；另有 ECM 除准确率）、[“Do Stabilizer increase with Veterancy?”](https://steamcommunity.com/app/251060/discussions/0/541907867778114846)（stabilizer 是移动时可用的准确率百分比）、[“Real accuracy”](https://steamcommunity.com/app/251060/discussions/0/620695877293175647)（影响项清单） — **均只读到搜索摘要/片段，属玩家讨论，不是权威。**
- [ResidentMario/wargame](https://github.com/ResidentMario/wargame) / [wargame-data](https://github.com/ResidentMario/wargame-data) — 2016 手册与数据导出仓库（字段映射：HitProbability=Accuracy、HitProbabilityWhileMoving=Stabilizer、Minimal=MinimalAccuracy；不含引擎公式）。

---

## 附录 A · 全部 107 条规则速查（按弹药数降序）

> 口径：`弹药（已挂载）` = 引用该规则的 TAmmunition 数，括号内为至少被 1 个 `TMountedWeaponDescriptor` 引用的弹药数；`挂载` = 去重后的 `TMountedWeaponDescriptor` 数；`单位` = 沿正常武器链可达的 `TUniteAuSolDescriptor` 数；`间瞄 / DEPRECATED` = 其弹药中 `TirIndirect=True` 的个数 / `Name=DEPRECATED`（hash 3733148）的个数。`—` = 该属性未写，**不是 0**。全部数据由本轮只读脚本重算（✅）。

| id | Hit | Move | MinHit | MinCrit | 弹药（其中已挂载） | 挂载 | 单位 | 间瞄 / DEPRECATED |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| #34433 | — | — | 0.05 | 0.01 | 266（167） | 302 | 171 | 242 / 85 |
| #94181 | 0.5 | 0.5 | 0.05 | 0.01 | 87（69） | 173 | 142 | 11 / 13 |
| #95273 | 0.3 | 0.3 | 0.05 | 0.01 | 70（54） | 186 | 141 | 8 / 2 |
| #94270 | 0.4 | 0.4 | 0.05 | 0.01 | 68（61） | 208 | 181 | 3 / 2 |
| #94387 | 0.4 | 0.05 | 0.05 | 0.01 | 66（63） | 161 | 121 | 0 / 0 |
| #94274 | 0.3 | 0.15 | 0.05 | 0.01 | 65（61） | 278 | 156 | 0 / 0 |
| #94244 | 0.2 | 0.2 | 0.05 | 0.01 | 60（43） | 113 | 96 | 18 / 12 |
| #94202 | 0.15 | 0.05 | 0.05 | 0.01 | 55（48） | 498 | 449 | 0 / 0 |
| #94460 | 0.6 | 0.6 | 0.05 | 0.01 | 54（51） | 116 | 99 | 0 / 2 |
| #112824 | 1 | 1 | 0.05 | 0.01 | 46（0） | 0 | 0 | 19 / 46 |
| #94240 | 0.2 | 0.05 | 0.05 | 0.01 | 44（39） | 104 | 95 | 0 / 0 |
| #94246 | 0.4 | 0.2 | 0.05 | 0.01 | 44（34） | 84 | 80 | 0 / 0 |
| #94361 | 0.3 | 0.05 | 0.05 | 0.01 | 40（38） | 134 | 96 | 0 / 0 |
| #94667 | 0.6 | 0.3 | 0.05 | 0.01 | 39（37） | 60 | 36 | 0 / 0 |
| #94292 | 0.2 | 0.1 | 0.05 | 0.01 | 38（36） | 299 | 240 | 0 / 0 |
| #94555 | 0.8 | 0.8 | 0.05 | 0.01 | 37（30） | 39 | 39 | 1 / 5 |
| #94430 | 0.45 | 0.05 | 0.05 | 0.01 | 35（33） | 55 | 38 | 0 / 0 |
| #94647 | 0.6 | 0.4 | 0.05 | 0.01 | 32（27） | 52 | 47 | 0 / 0 |
| #95059 | 0.45 | 0.23 | 0.05 | 0.01 | 30（30） | 70 | 35 | 0 / 0 |
| #94268 | 0.3 | 0.2 | 0.05 | 0.01 | 29（28） | 136 | 126 | 0 / 0 |
| #94311 | 0.5 | 0.05 | 0.05 | 0.01 | 29（29） | 66 | 56 | 0 / 0 |
| #94176 | 0.5 | 0.35 | 0.05 | 0.01 | 28（28） | 69 | 45 | 0 / 0 |
| #100024 | 0.25 | 0.25 | 0.05 | 0.01 | 27（25） | 45 | 38 | 18 / 0 |
| #95412 | 0.6 | 0.5 | 0.05 | 0.01 | 24（24） | 44 | 27 | 0 / 0 |
| #100860 | 0.1 | 0.1 | 0.05 | 0.01 | 24（19） | 27 | 27 | 21 / 0 |
| #94290 | 0.4 | 0.1 | 0.05 | 0.01 | 23（23） | 121 | 98 | 0 / 0 |
| #94476 | 0.3 | 0.1 | 0.05 | 0.01 | 23（20） | 56 | 40 | 7 / 0 |
| #94424 | 0.35 | 0.05 | 0.05 | 0.01 | 23（22） | 72 | 38 | 0 / 0 |
| #96128 | 0.15 | 0.15 | 0.05 | 0.01 | 22（21） | 37 | 25 | 12 / 0 |
| #95524 | 0.65 | 0.5 | 0.05 | 0.01 | 22（22） | 44 | 24 | 0 / 0 |
| #94136 | 0.1 | 0.05 | 0.05 | 0.01 | 21（20） | 181 | 124 | 0 / 0 |
| #95021 | 0.7 | 0.7 | 0.05 | 0.01 | 21（21） | 36 | 31 | 0 / 0 |
| #94790 | 0.65 | 0.6 | 0.05 | 0.01 | 21（21） | 32 | 16 | 0 / 0 |
| #94196 | 0.5 | 0.25 | 0.05 | 0.01 | 20（20） | 49 | 33 | 0 / 0 |
| #94272 | 0.6 | 0.05 | 0.05 | 0.01 | 19（19） | 70 | 65 | 0 / 0 |
| #94178 | 0.65 | 0.65 | 0.05 | 0.01 | 19（16） | 29 | 24 | 0 / 0 |
| #94324 | 0.55 | 0.55 | 0.05 | 0.01 | 18（16） | 28 | 27 | 0 / 0 |
| #94134 | 0.25 | 0.05 | 0.05 | 0.01 | 18（15） | 21 | 19 | 0 / 0 |
| #94458 | 0.45 | 0.3 | 0.05 | 0.01 | 17（16） | 26 | 26 | 0 / 0 |
| #94335 | 0.5 | 0.4 | 0.05 | 0.01 | 17（17） | 42 | 25 | 0 / 0 |
| #95409 | 0.6 | 0.45 | 0.05 | 0.01 | 17（17） | 26 | 19 | 0 / 0 |
| #95123 | 0.65 | 0.55 | 0.05 | 0.01 | 17（17） | 22 | 12 | 0 / 0 |
| #94557 | 0.4 | 0.25 | 0.05 | 0.01 | 16（14） | 21 | 19 | 0 / 0 |
| #97459 | 0.55 | 0.45 | 0.05 | 0.01 | 16（15） | 15 | 7 | 0 / 0 |
| #94329 | 0.35 | 0.35 | 0.05 | 0.01 | 15（15） | 35 | 32 | 0 / 0 |
| #94584 | 0.45 | 0.45 | 0.05 | 0.01 | 15（14） | 30 | 29 | 0 / 0 |
| #95248 | 0.5 | 0.3 | 0.05 | 0.01 | 15（14） | 24 | 23 | 0 / 0 |
| #94501 | 0.6 | 0.15 | 0.05 | 0.01 | 15（15） | 24 | 21 | 0 / 0 |
| #95511 | 0.45 | 0.15 | 0.05 | 0.01 | 15（15） | 27 | 14 | 0 / 0 |
| #94670 | 0.7 | 0.5 | 0.05 | 0.01 | 14（14） | 39 | 38 | 0 / 0 |
| #94434 | 0.65 | 0.05 | 0.05 | 0.01 | 14（13） | 13 | 10 | 0 / 0 |
| #94856 | 0.4 | 0.3 | 0.05 | 0.01 | 13（11） | 33 | 23 | 0 / 0 |
| #97114 | 0.45 | 0.35 | 0.05 | 0.01 | 13（11） | 29 | 16 | 0 / 0 |
| #95006 | 0.95 | 0.2 | 0.05 | 0.01 | 13（13） | 18 | 15 | 0 / 0 |
| #94427 | 0.35 | 0.1 | 0.05 | 0.01 | 12（11） | 31 | 26 | 0 / 0 |
| #94409 | 0.55 | 0.05 | 0.05 | 0.01 | 12（12） | 18 | 12 | 0 / 0 |
| #95556 | 0.6 | 0.35 | 0.05 | 0.01 | 12（12） | 12 | 6 | 0 / 0 |
| #94836 | 0.15 | 0.1 | 0.05 | 0.01 | 11（11） | 37 | 26 | 0 / 0 |
| #94538 | 0.7 | 0.05 | 0.05 | 0.01 | 11（11） | 26 | 17 | 0 / 0 |
| #94859 | 0.45 | 0.1 | 0.05 | 0.01 | 11（10） | 16 | 15 | 0 / 0 |
| #95521 | 0.7 | 0.65 | 0.05 | 0.01 | 11（11） | 14 | 7 | 0 / 0 |
| #95438 | 0.4 | 0.15 | 0.05 | 0.01 | 10（10） | 39 | 20 | 0 / 0 |
| #97019 | 0.5 | 0.15 | 0.05 | 0.01 | 10（10） | 22 | 11 | 0 / 0 |
| #94402 | 0.5 | 0.1 | 0.05 | 0.01 | 9（8） | 16 | 15 | 0 / 0 |
| #94854 | 0.45 | 0.25 | 0.05 | 0.01 | 9（7） | 22 | 12 | 0 / 0 |
| #94901 | 0.5 | 0.2 | 0.05 | 0.01 | 9（9） | 10 | 6 | 0 / 0 |
| #94826 | 0.25 | 0.1 | 0.05 | 0.01 | 8（8） | 32 | 16 | 0 / 0 |
| #96177 | 0.05 | 0.05 | 0.05 | 0.01 | 8（7） | 9 | 9 | 1 / 0 |
| #95041 | 0.7 | 0.4 | 0.05 | 0.01 | 7（7） | 9 | 5 | 0 / 0 |
| #95941 | 0.6 | 0.1 | 0.05 | 0.01 | 6（6） | 7 | 6 | 0 / 0 |
| #94817 | 0.45 | 0.2 | 0.05 | 0.01 | 5（5） | 26 | 25 | 0 / 0 |
| #96235 | 0.8 | 0.2 | 0.05 | 0.01 | 5（5） | 9 | 9 | 0 / 0 |
| #99553 | 0.55 | 0.4 | 0.05 | 0.01 | 5（4） | 9 | 8 | 0 / 0 |
| #99092 | 0.25 | 0.15 | 0.05 | 0.01 | 5（5） | 11 | 6 | 0 / 0 |
| #97501 | 0.55 | 0.35 | 0.05 | 0.01 | 5（5） | 5 | 4 | 0 / 0 |
| #96125 | 0.6 | 0.55 | 0.05 | 0.01 | 5（5） | 5 | 3 | 0 / 0 |
| #95334 | 0.23 | 0.1 | 0.05 | 0.01 | 4（4） | 6 | 3 | 0 / 0 |
| #95563 | 0.55 | 0.3 | 0.05 | 0.01 | 4（4） | 4 | 2 | 0 / 0 |
| #94645 | 0.25 | — | 0.05 | 0.01 | 3（3） | 4 | 3 | 0 / 0 |
| #94445 | 0.65 | 0.3 | 0.05 | 0.01 | 3（3） | 4 | 2 | 0 / 0 |
| #95514 | 0.55 | 0.25 | 0.05 | 0.01 | 3（3） | 3 | 2 | 0 / 0 |
| #96851 | 0.55 | 0.15 | 0.05 | 0.01 | 3（3） | 3 | 2 | 0 / 0 |
| #98792 | 0.4 | 0.5 | 0.05 | 0.01 | 3（2） | 2 | 2 | 0 / 0 |
| #94152 | 0.4 | 0.35 | 0.05 | 0.01 | 2（2） | 7 | 7 | 0 / 0 |
| #97143 | 0.8 | 0.4 | 0.05 | 0.01 | 2（2） | 4 | 4 | 0 / 0 |
| #95120 | 0.6 | — | 0.05 | 0.01 | 2（2） | 6 | 3 | 0 / 0 |
| #95700 | 0.45 | — | 0.05 | 0.01 | 2（2） | 4 | 2 | 0 / 0 |
| #94848 | 0.65 | 0.35 | 0.05 | 0.01 | 2（2） | 2 | 1 | 0 / 0 |
| #94957 | 0.2 | 0.15 | 0.05 | 0.01 | 2（2） | 2 | 1 | 0 / 0 |
| #96882 | 0.5 | 0.45 | 0.05 | 0.01 | 2（2） | 2 | 1 | 0 / 0 |
| #97906 | 0.5 | — | 0.05 | 0.01 | 2（2） | 2 | 1 | 0 / 0 |
| #99316 | 0.6 | 0.2 | 0.05 | 0.01 | 2（2） | 2 | 1 | 0 / 0 |
| #99319 | 0.6 | 0.25 | 0.05 | 0.01 | 2（2） | 2 | 1 | 0 / 0 |
| #100524 | 0.35 | 0.2 | 0.05 | 0.01 | 1（1） | 6 | 6 | 0 / 0 |
| #96558 | 0.55 | 0.5 | 0.05 | 0.01 | 1（1） | 4 | 4 | 0 / 0 |
| #97454 | 0.65 | 0.45 | 0.05 | 0.01 | 1（1） | 3 | 3 | 0 / 0 |
| #95508 | 0.7 | — | 0.05 | 0.01 | 1（1） | 2 | 2 | 0 / 0 |
| #94800 | 0.85 | 0.6 | 0.05 | 0.01 | 1（1） | 1 | 1 | 0 / 0 |
| #98702 | 0.75 | 0.85 | 0.05 | 0.01 | 1（1） | 1 | 1 | 0 / 0 |
| #99675 | 0.55 | 0.1 | 0.05 | 0.01 | 1（1） | 1 | 1 | 0 / 0 |
| #100415 | 0.7 | 0.35 | 0.05 | 0.01 | 1（1） | 1 | 1 | 0 / 0 |
| #100477 | 0.35 | 0.25 | 0.05 | 0.01 | 1（1） | 1 | 1 | 0 / 0 |
| #100727 | 0.7 | 0.6 | 0.05 | 0.01 | 1（1） | 1 | 1 | 0 / 0 |
| #102594 | 0.85 | 0.85 | 0.05 | 0.01 | 1（1） | 1 | 1 | 0 / 0 |
| #102812 | 0.75 | 0.75 | 0.05 | 0.01 | 1（1） | 1 | 1 | 0 / 0 |
| #112808 | 0.45 | 0.4 | 0.05 | 0.01 | 1（0） | 0 | 0 | 0 / 0 |
| #115187 | 0.3 | 0.2 | 0.05 | 0.05 | 1（0） | 0 | 0 | 1 / 0 |
