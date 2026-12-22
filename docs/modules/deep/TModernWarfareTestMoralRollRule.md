# TModernWarfareTestMoralRollRule · 现代战争·士气判定规则（深度档案）

> 状态 **needs_test**（8 实例全值 / 6 个声明属性 / 引用 / 覆盖 / T-34 的 `#59024` = 确定；公式来自 WGRD Mod Toolkit 社区文档，运行时语义尚未进游戏实测）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）；本篇所有计数均为本轮只读回库重算。  
> 机器可读版：[TModernWarfareTestMoralRollRule.json](../../../data/modules/deep/TModernWarfareTestMoralRollRule.json) · 相关：[TModernWarfareCommonDamageDescriptor.md](TModernWarfareCommonDamageDescriptor.md) · 作者 deep-moralroll · 2026-12-21

## 1. 一句话 & 它在单位里怎么接

**它是伤害表最末端的一张“士气测试参数表”：6 个 Float32，没有指针、没有名字。** 每个单位从 `Modules['Damage']` 一路走到 `TModernWarfareCommonDamageDescriptor.TestMoralRollRule`，最后落到 8 个对象之一。引擎（按 WGRD Mod Toolkit 公开的公式）拿当前老兵等级的 `ChanceReussite_TestMoral` 当基础成功率，用伤害、此前测试次数、未就绪武器、附近合格单位修正，再用 `ChanceReussite_Min` 封底，和随机数比较决定本次士气测试成败。**它不保存当前士气/士气等级**，也不决定成功后怎样恢复；那些是引擎状态。

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor，UnitMovingType=5 履带)
 └─ Modules["Damage"]                 → TModuleSelector #21116
        ControllerName = "DamageController"
        Selection      = [ #34410 ]   （Condition=OR(P11=1, P11=2)，但 Descriptor 未写）
        Default        → TModernWarfareDamageModuleDescriptor #34656
                            MaxDamages=10.0, MaxHPForHUD=10, AutoOrientation=True
                            CommonDamageDescriptor → TModernWarfareCommonDamageDescriptor #47511
                                TestMoralRollRule → TModernWarfareTestMoralRollRule #59024
                                    FrequenceTestMoral      = 15.0
                                    ChanceReussite_Min      = 0.10
                                    MalusPhysicalDamage     = 0.10
                                    MalusTestsSuccessifs    = −0.20
                                    MalusArmeVide           = 0.10
                                    BonusUniteCommandement  = 1.0
```

- **唯一入边是 `TModernWarfareCommonDamageDescriptor.TestMoralRollRule`**：全库 385,763 条 `ObjectReference` 中只有 150 条命中本类，150 条全部来自 Common 的这一个字段（150 个不同 Common）。`TCriticalEffectModuleDescriptor` 以及任何其它类都**没有**引用本类。
- **8 个对象、7 个在用**：4 个“六字段默认型”数值完全相同，按兵种覆盖 2,204 个 `TUniteAuSolDescriptor`；3 个“两字段舰用型”只写 `ChanceReussite_Min=1.0` 与 `BonusUniteCommandement=1.0`，覆盖 32 艘船；`#115168` 是第 8 个对象，**0 入边**。
- **出边为 0**：本类 6 个属性全是 Float32，没有任何 ObjectReference。公式里的其它输入（经验等级、武器是否就绪、附近指挥单位）都是运行时读取，NDF 里没有指针。

## 2. 8 个实例全表（全值）

| # | 范围（覆盖单位类别） | Common | Damage 模块 | 单位 | `FrequenceTestMoral` | `ChanceReussite_Min` | `MalusPhysicalDamage` | `MalusTestsSuccessifs` | `MalusArmeVide` | `BonusUniteCommandement` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **#59024** | 地面车辆：履带/轮式/两栖（2/3/5/7/8） | 138 | 162 | 1,259 | 15.0 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |
| **#59214** | 步兵（UnitMovingType=1） | 1 | 4 | 372 | 15.0 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |
| **#74524** | 直升机（UnitMovingType=6） | 3 | 15 | 262 | 15.0 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |
| **#77147** | 固定翼飞机（UnitMovingType=6） | 3 | 4 | 279 | 15.0 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |
| **#73883** | 舰·2000 档（Common #55284/#55322；Stun 1200 / MaxSup 2000） | 2 | 8 | 10 | — | 1.0 | — | — | — | 1.0 |
| **#73905** | 舰·1000 档（Common #55313/#55391；Stun 600 / MaxSup 1000） | 2 | 6 | 12 | — | 1.0 | — | — | — | 1.0 |
| **#73974** | 舰·4000 档（Common #55357；Stun 2400 / MaxSup 4000） | 1 | 6 | 10 | — | 1.0 | — | — | — | 1.0 |
| **#115168** | **未使用（0 入边）** | 0 | 0 | 0 | 15.0 | 0.10 | 0.10 | −0.20 | 0.10 | 1.0 |

> **“—” = 该属性未写（Unset），不是 0**（`values-and-ownership.md`：Unset 与 0/False/空文本不同，回退值依字段而定）。
> Float32 精确可读值：`0.1` 存为 `0.10000000149011612`，`−0.2` 存为 `−0.20000000298023224`，`1.0`/`15.0` 精确。全库没有第 3 套数值、没有中间档。

**全表一目了然：**

- **六字段默认型**（`#59024/#59214/#74524/#77147/#115168`）：值逐项全同，共 5 个对象，其中 4 个在用（145 个 Common：138+1+3+3），覆盖 **2,204 / 2,204** 个 `TUniteAuSolDescriptor`。
- **两字段舰用型**（`#73883/#73905/#73974`）：只写 `ChanceReussite_Min=1.0`、`BonusUniteCommandement=1.0`，用 5 个舰船 Common、32 艘船。三个档恰好对应船用 Common 的 `StunDamagesToGetStunned`/`MaxSuppressionDamages` 三档（1200/2000、600/1000、2400/4000）。
- **合计** 150 个 Common → **205** 个 Damage 模块 → **2,204** 个单位；全库共 209 个 Damage 模块 / 152 个 Common，其余 4 个 Damage 模块 / 2 个 Common 没有写 `TestMoralRollRule`，对应 55 个 FOB/反舰弹 `TUniteDescriptor`（见 §6）。
- 单位类别分布（本次重算）：`#59024` = UnitMovingType 5 履带 516、3 轮式轻 293、8 两栖履带 258、7 两栖轮 143、2 轮式重 49；`#59214` = 1 步兵 372；`#74524` = 6 空中 262（直升机）；`#77147` = 6 空中 279（固定翼）；三舰用 = 9 海军 10/12/10。合计 2,204。

## 3. 六个声明属性（全表）

类声明 6 个属性（prop id 1045–1050，全部 Float32，没有 TableString/引用）；`ChanceReussite_Min` 与 `BonusUniteCommandement` 8/8 写，其余 5/8 写（3 个舰用规则未写）。

| 属性 | 类型 | 填充 | 含义 / 公式位置 | 典型值 | 改法 / 注意 |
|---|---|---:|---|---|---|
| **`FrequenceTestMoral`** | Float32 | 5/8 | 士气测试的频率/间隔。WGRD Toolkit：对非负值，延迟 = `floor(value × 5)` game ticks；旧 FIELD_GLOSSARY 标“秒”（15.0 → 75 ticks）。 | 15.0 ×5；舰用 3/8 未写 | 想更频繁→3–5；更少→30–60。想“不测”参照舰用规则**省略**该属性；不要写 0（延迟=0，语义未知）。旧口径说无频率=不测，未实测。 |
| **`ChanceReussite_Min`** | Float32 | 8/8 | **成功概率下限**，`chance = max(该值, score)`；不是基础概率。Toolkit：无上限 clamp。 | 非舰 0.10 ×5；舰用 1.0 ×3 | 1.0 = 永不失败（按公式）；但它也把 Malus 被 max 抬回去，测惩罚时要先降回 0.1。 |
| **`MalusPhysicalDamage`** | Float32 | 5/8 | 每点物理伤害扣的成功率：`− floor(damageTaken) × 该值`。 | 0.10 ×5；舰用未写 | 0.10 下 Regular 损失 7 HP 即跌到 0.1 下限；更脆→0.3–1.0；不敏感→0.0。 |
| **`MalusTestsSuccessifs`** | Float32 | 5/8 | 此前测试次数的修正：`− previousAttempts × 该值`。原版 **−0.20** → 每次此前测试 **+0.20** 成功率。 | −0.20 ×5；舰用未写 | 负值使“越试越容易”；不要看到 Malus 就改成正 0.2（那会变成越试越难）。取消→0.0。 |
| **`MalusArmeVide`** | Float32 | 5/8 | 未就绪武器数（Toolkit 变量 `unreadyWeapons`）的惩罚：`− unreadyWeapons × 该值`。法语 arme vide = 空武器。 | 0.10 ×5；舰用未写 | 0.0 忽略；0.3–0.5 加重。计数只算“没弹”还是连装填/被压制/损坏都算，未证。 |
| **`BonusUniteCommandement`** | Float32 | 8/8 | 每个附近“合格”单位（`nearbyQualifyingUnits`）的**加法**加成：`+ 数量 × 该值`。字段名 = 指挥单位加成，推测指附近 `IsCommandementUnit` 单位。 | 1.0 ×8（含全部舰用） | **1.0 = +100 个百分点，不是 ×1.0 倍**；一个 Nearby 合格单位即可把 Regular 0.8 顶到 1.8 → 按公式必过。弱化→0.1–0.3；取消→0.0。半径/叠加规则不在本类。 |

## 4. T-34 的 `#59024` 与整条链

- **单位**：`Unit_T34_85M #19914`，`TUniteAuSolDescriptor`，`UnitMovingType=5`（履带）。
- **Damage 槽**：`Modules['Damage']` 是 25 条模块表中的第 13 条；值是 `TModuleSelector #21116`，`ControllerName="DamageController"`。
  - `Default → TModernWarfareDamageModuleDescriptor #34656`：`MaxDamages 10.0`、`MaxHPForHUD 10`、`AutoOrientation=True`、`CommonDamageDescriptor → #47511`、`Experience="Experience"`。
  - `Selection=[#34410]`：`TModuleSelectorFilter #34410 → Condition #47305 TModuleSelectorCondition_OR → A/B = ParamEquals_Integer(ParamId=11, ParamValue=1 / 2)`。**但 #34410 没有 `Descriptor`。** 这不是 T-34 独有：全库 **2,259 / 2,259** 个有 Damage 槽单位的 `Selection` 过滤器都没有 Descriptor，所以 **`Default` 是实际唯一入口**。
- **Common**：`TModernWarfareCommonDamageDescriptor #47511`（11 个属性，完整值见 [Common 文档 §4.6](TModernWarfareCommonDamageDescriptor.md)）。本类只看其中的 `TestMoralRollRule → #59024`。
- **值**：`FrequenceTestMoral=15.0`、`ChanceReussite_Min=0.10`、`MalusPhysicalDamage=0.10`、`MalusTestsSuccessifs=−0.20`、`MalusArmeVide=0.10`、`BonusUniteCommandement=1.0`。
- **共享**：`#47511` 被 2 个 Damage 模块共用（`#34656` 28 个单位 + `#34677` 5 个单位，共 33 单位）；`#34656` 被 28 个单位用。`#59024` 被 **138 个 Common → 162 个 Damage 模块 → 1,259 个单位**共用。所以 T-34 的士气规则不能直接改；要 clone 所在链。

## 5. 公式（WGRD Mod Toolkit）与算术示例

来源：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md` L77–91（“Actual morale calculation”）。

```text
score = ChanceReussite_TestMoral
      - floor(damageTaken) * MalusPhysicalDamage
      - previousAttempts * MalusTestsSuccessifs
      - unreadyWeapons * MalusArmeVide
      + nearbyQualifyingUnits * BonusUniteCommandement
chance = max(ChanceReussite_Min, score)
success = chance >= randomDraw
```

- **`ChanceReussite_TestMoral` 不在本类**：来自 `TModernWarfareExperienceLevelDescriptor`（6 个对象 `#115161–#115166`，运行时按老兵等级取；6 个对象都没有 ObjectReference 入边，是引擎全局表）。值：`Fatigue_1`(Level −1) 0.6、`Bleu`(Level 未写) 0.6、`Regular`(1) 0.8、`Veteran`(2) 1.0、`Crack`(3) 1.2、`Elite`(4) 1.4。
- **没有上限 clamp**（Toolkit 原文）；`success = chance >= randomDraw`；Toolkit 还补充：**群体测试在第一个成功成员处停止**（group 如何构成未说明）。
- **频率**：非负 `FrequenceTestMoral` 的延迟 = `floor(value×5)` game ticks；15.0 → 75 ticks（旧 FIELD_GLOSSARY 标 15 秒）。否定/缺省值的行为 Toolkit 没写。
- 以上是**社区逆向整理**，未进游戏验证。下表为按公式的纯算术示例（`Regular` 基础 0.8）：

| 情形 | score | chance |
|---|---:|---:|
| 满血、武器就绪、无指挥、0 次此前测试 | 0.80 | 0.80 |
| 损失 1 HP | 0.70 | 0.70 |
| 损失 3 HP | 0.50 | 0.50 |
| 损失 7 HP | 0.10 | 0.10 |
| 损失 8 HP | 0.00 | **0.10**（下限） |
| 损失 3 HP + 1 件武器未就绪 | 0.40 | 0.40 |
| 损失 3 HP + 1 次此前测试（−0.2 负负得正） | 0.70 | 0.70 |
| 损失 3 HP + 1 个附近合格单位（+1.0） | 1.50 | **1.50**（按公式必过） |
| `Elite`、满血、无惩罚 | 1.40 | **1.40**（按公式必过） |

读法：默认六值下 Regular 车只有 10 HP，掉 7 点就触底 10%；`ChanceReussite_Min=1.0` 的船用规则下，任何 Malus 都被 `max` 抬成 1.0；`Elite` 的 1.4 本身 >1，按“无上限 clamp + chance>=randomDraw”也是恒过。

## 6. 引用关系、覆盖与共享（全库重扫）

```text
TModernWarfareCommonDamageDescriptor.TestMoralRollRule     (150 条)
   ├─ 138 → #59024 ─→ 162 Damage 模块 ─→ 1,259 TUniteAuSolDescriptor（地面车辆）
   ├─   1 → #59214 ─→   4 Damage 模块 ─→   372 步兵
   ├─   3 → #74524 ─→  15 Damage 模块 ─→   262 直升机
   ├─   3 → #77147 ─→   4 Damage 模块 ─→   279 固定翼
   ├─   2 → #73883 ─→   8 Damage 模块 ─→    10 舰（2000 档）
   ├─   2 → #73905 ─→   6 Damage 模块 ─→    12 舰（1000 档）
   ├─   1 → #73974 ─→   6 Damage 模块 ─→    10 舰（4000 档）
   └─   0 → #115168（未用）
Unit.Modules['Damage'] → TModuleSelector.Default → TModernWarfareDamageModuleDescriptor
   → CommonDamageDescriptor → TModernWarfareCommonDamageDescriptor → TestMoralRollRule → 本类
```

- **入边**：全库 385,763 条 ObjectReference 里命中本类的 **150 条，全部**是 `TModernWarfareCommonDamageDescriptor.TestMoralRollRule`；没有其它类、其它字段的引用。尤其 **`TCriticalEffectModuleDescriptor` 不引用本类**：它的 4 个 `Effects*` 只指向 `TCriticalEffect_*`；T-34 的 `CriticModule → #34437` 与本链完全平行。
- **下游**：150 个 Common → 205 个 Damage 模块 → **2,204 个 TUniteAuSolDescriptor**（全是 AuSol，每个恰 1 条规则；全库共 2,204 个 AuSol）。
- **没有规则的单位**：全库 209 个 Damage 模块 / 152 个 Common / **2,259** 个有 Damage 槽的单位（2,204 AuSol + 55 `TUniteDescriptor`）。剩下 4 个 Damage 模块（`#47204/#108789/#109238/#109370`）与 2 个 Common（`#58906/#111318`）没写 `TestMoralRollRule`：对应 55 个 `TUniteDescriptor` = 23 个 `Building_FOB_*` + 32 个 `Missile_*`（反舰弹）。这些是活对象（FOB/导弹在用），不是损坏；不要假定缺字段的 fallback。
- **指挥单位交叉核对**：163 个公司 Label 的 `IsCommandementUnit=True`（与带 `TCommandManagerModuleDescriptor` 的 163 个单位一一配对）。按规则：`#59024` 113、`#59214` 23、`#74524` 16、`#73883` 1、`#73974` 10、`#73905` 0、`#77147` 0（合计 163）。这支持 `BonusUniteCommandement` 的“附近指挥单位”读法，但资格/半径仍未证。
- **共享**：`#59024` 138 个 Common / 1,259 单位；`#59214` 1/372；`#74524` 3/262；`#77147` 3/279；`#73883` 2/10；`#73905` 2/12；`#73974` 1/10。没有只被 1 个单位用的规则。

## 7. 怎么用 / 怎么改

### 7.1 选模板

| 单位类别 | 模板 | 说明 |
|---|---|---|
| 地面车辆（履带/轮式/两栖） | `#59024` | 138 Common、1,259 单位；默认六值 |
| 步兵 | `#59214` | 1 Common、372 单位；数值同 `#59024` |
| 直升机 | `#74524` | 3 Common、262 单位；数值同 `#59024` |
| 固定翼 | `#77147` | 3 Common、279 单位；数值同 `#59024` |
| 舰船 | `#73883/#73905/#73974` | 与所属 Common 档一致；只写 2 字段，永不失败型 |
| 备用 | `#115168` | 0 入边，六字段默认值；可以 clone 作私人模板，但不要直接改 |

**按“这个单位原本用哪条规则”选**最稳；4 条非舰规则数值相同，不要照名字（没有名字）猜类别。

### 7.2 只改一个单位：整条链 clone

以 T-34 为例（`data/editor/project.json` 设计层；当前 project 只有 `Unit_T34_85M` 与部分克隆对象，未写回 NDF）：

```powershell
python core\unit_editor.py clone-module tmodernwarfaretestmoralrollrule_59024 --id g_moral
python core\unit_editor.py clone-module tmodernwarfarecommondamagedescriptor_47511 --id g_cd
python core\unit_editor.py clone-module tmodernwarfaredamagemoduledescriptor_34656 --id g_dmg

python core\unit_editor.py set g_cd TestMoralRollRule @g_moral
python core\unit_editor.py set g_dmg CommonDamageDescriptor @g_cd
python core\unit_editor.py link Unit_T34_85M DamageController g_dmg
```

- `/unit` 对象页上的等价动作：在 `#59024` 点“克隆此模块”→ 在 `#47511` 点“克隆此模块”→ 在 `#34656` 点“克隆此模块”→ 逐级“接引用”（Common 的 `TestMoralRollRule` → 新 rule，Damage 的 `CommonDamageDescriptor` → 新 Common，单位 `DamageController` 槽 → 新 Damage）。`set/link` 的 ref 语法是 `@模块id`（见 UNIT_AUTHORING_GUIDE §4.4）。
- 原版 NDF 形态里还要记得 selector：T-34 的 `Damage` 槽是 `TModuleSelector #21116`，它的 `Default` 必须指到新 `TModernWarfareDamageModuleDescriptor`；project 的 25 条模块表把这一层简化成 `{"controller":"DamageController","default":{...}}`，所以 `link ... DamageController g_dmg` 就是在改它。
- 若只改值、不 clone 直接改原件：`#47511` 33 个单位、`#34656` 28 个、`#59024` 1,259 个会被一起改。`#59024` 只改它还漏掉其他 3 条默认规则（步兵/直升机/固定翼）及舰用规则。

### 7.3 常用改法（全部在 clone 的 `g_moral` 上）

| 目的 | 改法 | 说明 |
|---|---|---|
| 更易溃散 | `MalusPhysicalDamage 0.10→0.30~1.0` | 每点伤害扣更多；Regular 掉 1 点 = −0.3 起。 |
| 永远通过测试 | `ChanceReussite_Min 0.10→1.0` | 按 Toolkit 公式恒过（含所有减益）；旧 D28 / MOR-01。 |
| 取消伤害惩罚 | `MalusPhysicalDamage→0.0` | 物理伤害不再影响成功率。 |
| 取消“越试越易” | `MalusTestsSuccessifs→0.0` | 变回无补偿；若要“越试越难”写 +0.2（反向）。 |
| 空武器更伤 / 无影响 | `MalusArmeVide 0.10→0.5 / 0.0` | 见 MOR-05。 |
| 弱化 / 取消指挥光环 | `BonusUniteCommandement 1.0→0.2 / 0.0` | 1.0 是加法百分点，不是倍率。 |
| 提高 / 降低测试频率 | `FrequenceTestMoral 15→3 / 60` | Toolkit 延迟=floor(value×5) ticks；0 的语义未验证。 |
| 完全不测（推测） | 克隆舰用 `#73883`（无 FrequenceTestMoral、下限 1.0） | 同时把下限设成 1.0；是否“不测”需 MOR-07。 |

> 当前 `/unit` 仅编辑 `data/editor/project.json` 的设计层，**未写回 `.ndfbin`、未进游戏**。改后 `python core\unit_editor.py tree Unit_T34_85M` / `show g_moral` / `check` 核对；实测交 lead 的统一测试通道。

## 8. 坑（先看）

1. **共享大**：`#59024` 138 Common / 162 DM / 1,259 单位；`#59214` 372 步兵；`#74524` 262 直升机；`#77147` 279 飞机；`#47511` 33 单位；`#34656` 28 单位。不要原地改。
2. **4 条默认规则同值但不同对象**：只改 `#59024` 不会改变步兵/直升机/固定翼；要统一改需处理 4 条规则（+ 各自的 Common 链）。
3. **舰用规则只有 2 个字段**：`ChanceReussite_Min=1.0` + `BonusUniteCommandement=1.0`；其余 4 个未写，不是 0。不要当普通模板抄给陆战单位（否则“永不失败”且可能不测）。
4. **`ChanceReussite_Min` 是下限不是初始概率**；无上限 clamp。设 1.0 会完全架空 Malus* 的效果。
5. **`MalusTestsSuccessifs = −0.20`** 是负值，公式里变成 `+0.20 × previousAttempts`（越试越容易）。不要“修正”成正数。
6. **`BonusUniteCommandement = 1.0` 是加法**（+100 个百分点），不是 ×1.0 倍。旧 FIELD_GLOSSARY 标“倍率”是误标。
7. **`MalusArmeVide` 的乘数是 unreadyWeapons**（未就绪武器数），不是“是否空武器”的 0/1；是否只算没弹、装填中/被压制算不算，未证。
8. **缺 `FrequenceTestMoral` 的语义未知**：Unset≠0。旧口径说“没写频率=不测”；别为了“不测”给标准规则直接写 0（0×5=0）。
9. **不是 `TCriticalEffectModuleDescriptor` 的引用**：改士气不要动 `CriticModule`/`TCriticalEffect_*`；唯一入口 `CommonDamageDescriptor.TestMoralRollRule`。
10. **FOB / 反舰弹没有本字段**：`#58906/#111318` 仍是活对象（23 FOB + 32 反舰弹）；不能断言缺字段=默认规则，也不能擅自补上宣称无影响。
11. **T-34 的 Damage selector `Selection` 有 Condition 无 Descriptor**（全库 2,259/2,259 如此）；别误以为有第二个 Damage 表。实际走 `Default`。
12. **基础概率来自 `TModernWarfareExperienceLevelDescriptor`**（6 个等级 0.6–1.4），不在本类；要改基础概率会牵动等级表（另案），本类只调修正量/下限/频率。
13. **本类无名字**：没有 `Name` / `_ShortDatabaseName`；只能按 id 或它覆盖的单位类别识别。

## 9. 未解 / open_questions

1. **测试的触发与结果**：是每个 `FrequenceTestMoral` 周期测、受伤时测、还是受压/受火时测？失败后士气状态怎么走（社区五档 Calm→Worried→Shaken→Panicked→Rout）？成功是否重置 `previousAttempts`？Toolkit 的“group test stops at the first successful member”中 group 是什么、结果如何共享？
2. **`damageTaken` 的口径**：自上次测试以来？自上次成功以来？累计损失 HP？**`previousAttempts`** 是连续失败次数还是此前测试总数？**`unreadyWeapons`** 指空弹武器数、装填中挂载数，还是全部未就绪（含被压制/故障）？
3. **`nearbyQualifyingUnits` 的资格与几何**：是否就是 `IsCommandementUnit=True` 的 163 个指挥单位？半径多少、能否叠加、是否限同公司/同阵营/同类型？Toolkit 只说“qualifying nearby units”。
4. **舰用规则缺 `FrequenceTestMoral`**：引擎把 Unset 当“不周期测试”、0、还是回退 15？其余 4 个未写 Malus 字段的 fallback 又是什么？
5. **随机数分布与上限**：`randomDraw` 是 [0,1] 浮点、百分比整数还是 d100？`chance>1` 是否真的必过（Toolkit 说无上限 clamp）？
6. **为何 4 条默认规则按兵种分开放、3 条舰用规则按 Common 档分开放**：纯复制/历史原因，还是引擎按对象 id/类别还有别的读取？
7. **单位当前经验档**如何选（`Bleu` 的 Level 未写、`Fatigue_1` 是 −1）属于经验系统，本类看不到，另案。

## 10. 实验规格（全部 `status=not_run`；lead 的统一测试通道执行）

| ID | 状态 | 设计 / 预期 |
|---|---|---|
| **MOR-01** | not_run | **地板值（旧 D28）**：复制 T-34，clone `#59024/#47511/#34656` 为 `g_moral/g_cd/g_dmg`，只把 `g_moral.ChanceReussite_Min 0.10→1.0`，重接链。低伤害持续火力 60 秒，对照原版 T-34；记录士气状态/是否溃散。预期：克隆车恒过士气测试；若仍降士气，说明另有来源（压制/眩晕）。 |
| **MOR-02** | not_run | **伤害惩罚（旧 D29）**：同链只改 `MalusPhysicalDamage 0.10→0.50`，留 0.10 对照。小口径造成 1–3 点伤害，记录首次士气状态下降时点。预期：更早变差。 |
| **MOR-03** | not_run | **测试频率**：克隆 `g_moral`，`FrequenceTestMoral 15→3`（另 15→60）。低强度持续火力 90 秒，记录状态变化次数/时点。预期随频率改变；否则周期项另有条件。 |
| **MOR-04** | not_run | **连试补偿**：`MalusTestsSuccessifs −0.20→0.00`（另 +0.20 反向）。固定中等伤害下持续受击，比较多次测试后状态变化。预期：−0.20 越试越抗压，0 无补偿，+0.2 越试越易崩。 |
| **MOR-05** | not_run | **空武器**：`MalusArmeVide 0.10→0.50`（另 0.0）。把 T-34 主炮 38 发打光（或只打空同轴机枪）后再受测；预期更早变差。检验 `unreadyWeapons` 是挂载数还是空弹/未就绪状态。 |
| **MOR-06** | not_run | **指挥加成**：T-34 旁放指挥单位（如 `Unit_2eme_REP`/`Unit_BMD1K_URSS`）vs 普通非指挥坦克；再试 `BonusUniteCommandement 1.0→0.2`。预期：指挥单位 +1.0 使成功率>1；普通友军不算；0.2 只加 0.2。同时看半径/叠加。 |
| **MOR-07** | not_run | **舰用规则/缺 Frequence**：T-34 的 `TestMoralRollRule` 换成 `#73883`（下限 1.0、无 Frequence 与 4 个 Malus）；或删掉 `g_moral.FrequenceTestMoral`。持续火力 60 秒。预期：1.0 恒过；缺频率→可能不测。与 Common 档案 **CMD-08** 重叠。 |
| **MOR-08** | not_run | **经验档位**：同型 T-34，Regular vs Elite（或 Fatigue_1/Rookie 低档），同伤害/同站位，对比士气状态变化。预期 Elite 基础 1.4 更难失败；无差异则基础源另有覆盖。 |

## 11. 来源

- 规格 / 数据：
  - [docs/modules/DEEP_PLAN.md §2](../DEEP_PLAN.md) · [data/reports/schema_reference.json](../../../data/reports/schema_reference.json) › `TModernWarfareTestMoralRollRule`（objects=8，6 props，fill/samples）
  - [data/ndf/everything.ndfbin](../../../data/ndf/everything.ndfbin)（本轮全库只读重算：8 实例全值、150 入边、205 Damage 模块、2,204 单位覆盖、55 无规则单位、163 指挥单位；脚本在 `%TEMP%`，未写库）
  - 旧浅层：[docs/modules/02-defense.md L224–230](../02-defense.md)（本节）、L104–110（`TCriticalEffectModuleDescriptor`，用于排除引用）、L66–68（Common）；[00-overview.md L54](../00-overview.md)
  - 深度交叉：[TModernWarfareCommonDamageDescriptor.md](TModernWarfareCommonDamageDescriptor.md) §4.6 / 附录 C；[TModernWarfareCommonDamageDescriptor.json](../../../data/modules/deep/TModernWarfareCommonDamageDescriptor.json)；[TModernWarfareExperienceModuleDescriptor.md](TModernWarfareExperienceModuleDescriptor.md) §5 L118–146；[TCriticalEffectModuleDescriptor.json](../../../data/modules/deep/TCriticalEffectModuleDescriptor.json) 与 [.md](TCriticalEffectModuleDescriptor.md)
  - [docs/UNIT_AUTHORING_GUIDE.md L316–339, L455–486](../../UNIT_AUTHORING_GUIDE.md) · [docs/NDF_DATA_GRAMMAR.md §1.2–1.3 L39–70, §4.2 L229–272](../../NDF_DATA_GRAMMAR.md) · [docs/UNIT_SCHEMA.md L413](../../UNIT_SCHEMA.md)
- 社区 / 归档：
  - [WGRD Mod Toolkit `parameters/units.md` L77–91](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md)（**Actual morale calculation**：公式、无上限 clamp、group test、`FrequenceTestMoral`→ticks）· 同页 L93–101（Command unit 字段）· [`values-and-ownership.md`](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)（Unset 与 0 不同）
  - [rd_mod `development/docs/DATA_MODEL.md`](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md)（CommonDamageDescriptor 树；无士气公式）
  - [archive/shelved/docs/FIELD_GLOSSARY.md](../../../archive/shelved/docs/FIELD_GLOSSARY.md)（旧字段中文/单位）、[COMPONENT_AUDIT.md](../../../archive/shelved/docs/COMPONENT_AUDIT.md)（8/6 旧审计）、[`reverse_engineering/re_rtti.txt`](../../../archive/shelved/reverse_engineering/re_rtti.txt)（`TModernWarfareTestMoralRollRule` RTTI）
  - [Steam 200-Page Guide to Wargame: Red Dragon](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292)（五档士气 Calm/Worried/Shaken/Panicked/Rout；受火/伤害/友军死亡降士气，溃散失控）；[Wargame Fandom · Morale and Veterancy](https://wargame.fandom.com/wiki/Morale_and_Veterancy)；[Wikipedia · Wargame: Red Dragon](https://en.wikipedia.org/wiki/Wargame:_Red_Dragon)；[ResidentMario 旧 WGRD Values Manual](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.tex)（士气对命中的旧版 −20/−40/−60% 口径，仅背景）
  - 检索关键词：`TModernWarfareTestMoralRollRule`、`TestMoralRollRule`、`FrequenceTestMoral`、`ChanceReussite_Min`、`MalusArmeVide`、`MalusTestsSuccessifs`、`BonusUniteCommandement`、`ChanceReussite_TestMoral`、`Morale`；除 units.md / 旧手册外未找到官方逐字段说明或源码注释。

## 12. 复核记录（数字从哪来）

- 加载 `data/ndf/everything.ndfbin`：126,019 个对象、375 类；筛 `TModernWarfareTestMoralRollRule` 得 8 个对象，id 恰为 `59024 / 59214 / 73883 / 73905 / 73974 / 74524 / 77147 / 115168`；并集属性 6 个（声明 1045–1050）。
- 遍历全库所有 ObjectReference（385,763 条）：指向 8 个规则的 150 条**全部**是 `TModernWarfareCommonDamageDescriptor.TestMoralRollRule`；无 `TCriticalEffect*`、无 `TModernWarfareDamageModuleDescriptor` 直连、无其它入边。
- 从 `Common.TestMoralRollRule` 反向走 `Common ← Damage ← selector ← unit Modules['Damage']`：逐单位取 `Modules['Damage'].Default → TModernWarfareDamageModuleDescriptor → CommonDamageDescriptor → TestMoralRollRule`；2,259 个有 Damage 槽单位的覆盖为 `#59024` 1259、`#59214` 372、`#74524` 262、`#77147` 279、`#73883` 10、`#73905` 12、`#73974` 10、`#115168` 0；剩 55 个 `TUniteDescriptor` 无规则。`1259+372+262+279+10+12+10 = 2,204`。
- 全库 `TModernWarfareDamageModuleDescriptor` 总数 209：205 个在有规则的 150 个 Common 下；4 个（`#47204/#108789/#109238/#109370`）对应无规则的 `#58906/#111318` 与 55 个 `TUniteDescriptor`（23 FOB + 32 反舰弹）。
- 163 个 `IsCommandementUnit=True`（`TWargameLabelModuleDescriptor`，来自 163 个 `Company_*` 的 `Label`）与 163 个带 `TCommandManagerModuleDescriptor` 的单位按名字一一配对；其规则分布：`#59024` 113、`#59214` 23、`#74524` 16、`#73883` 1、`#73974` 10，`#73905` 与 `#77147` 为 0。
- 2,259/2,259 个 Damage selector 的 `Selection` 过滤器无 `Descriptor`；`TModuleSelector #21116` 的 `Selection=[#34410]` 只含 `Condition=#47305 OR(P11=1,2)`。
- 对照：旧 `02-defense.md L224–230`、深度 Common §4.6/附录 C 的计数与值一致；本轮新增了 per-rule 单位数、类别分布、指挥单位交叉、无规则单位、Selection 过滤器见空。

*本档案是静态数据 + 社区文档分析；没有启动游戏、没有改 NDF、没有写回 project。*
