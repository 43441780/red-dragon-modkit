# TCriticalEffect_ReduceHelicoManiability · 致命伤·降低直升机操控性（总距故障）（深度档案）

> 状态 **needs_test**（数据面：1 个实例 / 4 个声明属性 / 唯一入边 / 262 架直升机全覆盖 / T-34 不适用 = 回库确定；**语义面 = 推测**：类名 + EXE 字段说明 + Token `Collective malfunctioning` 指向“操控倍率 0.25、60 秒”；社区对同名 crit 的描述是“随机变高度直到计时结束”，与“降低操控性”未必矛盾，但具体乘哪些运行时量没有公式、也未实测；7 条实验全部 `not_run`）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），全部计数为本次回库重算；标本 `Unit_AH1E_Cobra #20306`。  
> 机器可读版：[TCriticalEffect_ReduceHelicoManiability.json](../../../data/modules/deep/TCriticalEffect_ReduceHelicoManiability.json) · 作者 deep-helicomania · 2026-12-21

## 1. 一句话 & 在链上的位置

**直升机专属的“总距故障”后向暴击。** 全库只有 1 个实例 `#55613`，只挂在 `TCriticalEffectModuleDescriptor #43694 CriticalEffectModule_Helico` 的 `EffectsOnRear[0]`；后方受击暴击掷中 `Roll {3:6}` 后，`TimeOut 60` 秒内按 `Multiplier 0.25` 降低直升机操控性（若与同族 `ReduceSpeed` 同构：**只剩 25% 操控**）。`#43694` 被**全部 262 架直升机**共用；T-34 不在链上，不适用。

```text
Unit_AH1E_Cobra #20306  (TUniteAuSolDescriptor，262 架直升机之一)
 ├─ Modules["CriticModule"] → TModuleSelector #30794  (CriticalEffectController，Default)
 │    └─ TCriticalEffectModuleDescriptor #43694  CriticalEffectModule_Helico
 │         ├─ EffectsOnRear[0]  #55613 ReduceHelicoManiability  {3:6}  60s  ×0.25  "Collective malfunctioning"  ← 本类
 │         ├─ EffectsOnRear[1]  #55614 Disrupt                 {7:9}  10s          "Tail rotor damage"
 │         └─ EffectsOnRear[2]  #55615 DieDieDie               {10:10}            "Tail rotor destroy"
 └─ Modules["MouvementHandler"] → TModuleSelector #30897 → TMouvementHandlerHelicopterDescriptor #43796
      └─ CriticalEffectModule → #43694（同一对象）
         CyclicManoeuvrability 130 · TorqueManoeuvrability 110 · TempsDemiTour 2 · UpwardSpeed 2600 · Maxspeed 14560
```

- **全库 1 个对象**：`#55613`，类 id 149；15 个 `TCriticalEffect_*` 类共 133 个实例，本类是最少的一档（与 `Disrupt`、`DieDieDie` 同为 1 个）。
- **它是叶子**：4 个声明属性全是标量 / Map / Hash，没有 `ObjectReference`；全库递归扫描 **0 条出边**，**唯一直接入边**是 `#43694.EffectsOnRear[0]`。
- **触发概率不在本类**：在 `TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability` 等（社区手册：每次命中基础约 1% 暴击、步兵除外）。本类只是“暴击后抽中发生什么”的叶子效果。
- **字段只有 4 个**：`Roll`、`Token`、`TimeOut`、`Multiplier`（prop id 890–893，按声明顺序，实例的存储顺序完全一致，4/4 全填）。没有触发概率、叠层、目标类型或方向字段。
- 它**不是减速**：同表侧向 `#55609 ReduceSpeed`（{4:6}，60s，×0.5，`Transaxial hit`）才是减速；后向 `#55614 Disrupt` 是“尾桨受损”（社区：失控旋转 10 秒），`#55615 DieDieDie` 是即死。不要混。

## 2. 声明属性（4/4，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 唯一原值 | 改法 / 坑 |
|---|---|---:|---|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 1/1 | 在 CE 后向表里被抽中的区间 | **`{3:6}`** | 保持 1≤lo≤hi≤10、在 `Bounds {1:10}` 内；别和同表 `{7:9}`、`{10:10}` 重叠。见 §4.2 |
| **`Token`** | `LocalisationHash` | 1/1 | 暴击提示文本哈希（UI 文案） | **`59119659438218`** → `Collective malfunctioning` | 可换文本；只是文案，不要用它反推机制。见 §6 |
| **`TimeOut`** | `Float32` | 1/1 | 持续时间（秒） | **`60.0`** | 直接写秒；0/负值/缺省行为未知，不要当“立即恢复”。见 HM-T5 |
| **`Multiplier`** | `Float32` | 1/1 | 直升机操控性倍率 | **`0.25`** | 写乘数不是百分数；0.25→0.05 更重、0.5 更轻；1.0 是否中性未验。见 HM-T4 |

### 2.1 `Roll` 的实际值不是 “None”

`data/reports/schema_reference.json` 给 `Roll` 的 `samples` 是 `["None"]`，那是它对 `Map` 类型的采样展示方式，**不是字段缺失**。回库读原始值：`Map` 的 `items` 为 `[(Int32 3), (Int32 6)]` → `{3:6}`。类声明顺序是 `Roll, Token, TimeOut, Multiplier`（prop id 890–893），实例上的属性顺序也是 `[890,891,892,893]`。

### 2.2 `Multiplier` 是唯一的“强度”，但语义未钉死

- 类名 `ReduceHelicoManiability`；EXE 内该类旁的编辑器说明字符串是 **`Reduce helico maniability. Multiplier : `**（0x15C09B4）。这两个都是“降低直升机操控性，倍率”的直白线索。
- 同族 `TCriticalEffect_ReduceSpeed` 的 `Multiplier` 已被社区数字逐项互证为**保留系数**（0.5=半速、0.25=四分之一、0.1=10%、0.9=90%），所以 0.25 读作“剩 25% 操控（削弱 75%）”是同族最合理的读法。
- 但**本类没有任何社区数字**；0.25 是“剩 25%”还是“只削 25%”，以及它乘到哪些量，都只能列为 open question。全库没有缺省实例、没有 1.0 对照、没有其它档位。

## 3. 唯一实例 `#55613` 全字段

| 字段 | 类型 | 值 |
|---|---|---|
| 对象 | `TCriticalEffect_ReduceHelicoManiability` | `#55613`（class_id 149；无 `ClassNameForDebug`） |
| `Roll` | `Map<Int32,Int32>` | `{3:6}`（raw `Int32 3 → 6`，闭区间，4 个面） |
| `Token` | `LocalisationHash` | `59119659438218` → en **`Collective malfunctioning`**；fr `Dysfonct. collectif`；ru `Сбой управления` |
| `TimeOut` | `Float32` | `60.0` 秒 |
| `Multiplier` | `Float32` | `0.25`（精确可表示） |

**引用**：全库 126,019 个对象的 `ObjectReference / List / MapList` 递归扫描 → 只有 1 条边指向 `#55613`：`TCriticalEffectModuleDescriptor #43694` 的 `EffectsOnRear[0]`。`#55613` 没有出边。

## 4. 所在 CE `#43694`：直升机后向表与概率分区

### 4.1 `#43694` 全表

`#43694` = `TCriticalEffectModuleDescriptor`，`_ShortDatabaseName='CriticalEffectModule_Helico'`，`ControllerName='CriticalEffectController'`；`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0`、**无 `EffectsFromTerrain`**（缺省，不是空列表）；前 4 / 侧 4 / 后 3 条。

| 方向 | idx | 效果对象 | 类 | Roll | TimeOut | 数值 | Token（en） |
|---|---:|---|---|---|---|---|---|
| Front | 0 | `#55605` | `LimitPrecision` | {5:6} | 60s | Limitation 0.05 | Targeting system hit |
| Front | 1 | `#55606` | `LimitPrecision` | {5:6} | 60s | Limitation 0.05, LimitOnMG=True | （无） |
| Front | 2 | `#55607` | `RemoveAmmo` | {7:9} | — | LossRatio 0.5 | Ammo box hit |
| Front | 3 | `#55608` | `DisableShoot` | {10:10} | 60s | — | Fire control malfunctioning |
| Sides | 0 | `#55609` | `ReduceSpeed` | {4:6} | 60s | Multiplier 0.5 | Transaxial hit |
| Sides | 1 | `#55610` | `LoseFuel` | {7:9} | 60s | LossRatio 0.25 | Fuel leak |
| Sides | 2 | `#55611` | `LoseFuel` | {10:10} | — | LossRatio 1.0 | Turbine failure |
| Sides | 3 | `#55612` | `AddDamages` | {10:10} | — | Damages 2.0 | （无） |
| **Rear** | **0** | **`#55613`** | **`ReduceHelicoManiability`** | **{3:6}** | **60s** | **Multiplier 0.25** | **Collective malfunctioning** |
| Rear | 1 | `#55614` | `Disrupt` | {7:9} | 10s | — | Tail rotor damage |
| Rear | 2 | `#55615` | `DieDieDie` | {10:10} | — | — | Tail rotor destroy |

### 4.2 后向 Roll 分区（`Bounds {1:10}`）

```text
1  2  | 3  4  5  6 | 7  8  9 | 10
(空)   | #55613 本条 | #55614  | #55615
        ×0.25/60s    Disrupt   DieDieDie
                     10s
```

- **后向 1–2 空**，3–6 是本条，7–9 是 `Disrupt`，10 是 `DieDieDie`；三条互不重叠。
- 若按 CE 档案的强推测（对 1–10 均匀掷骰、命中区间即中），后向暴击约 **40% 本条 / 30% 断尾桨 / 10% 即死 / 20% 什么也没有**。Roll 的精确机制（均匀 d10？加权？重叠是否全部生效？）仍未实测。
- 想让本效果“必中”做实验：**先 clone CE，把后表另外两条删掉，只留 HE' 并把 Roll 改 `{1:10}`**；如果保留三条只把本条 Roll 改 `{1:10}`，则可能同时被分成“即死”，观察会被污染（而且重叠语义未知）。
- 所有 `Roll` 都在 `Bounds {1:10}` 内；空洞/重叠原版本来就允许（见 `TCriticalEffectModuleDescriptor` 档案）。

## 5. 覆盖：262 架直升机、69 个 handler

### 5.1 两条入边 / 70 条 CE 入边

`#43694` 的入边 **70 条**：

| 来源 | 条数 | 说明 |
|---|---:|---|
| `TModuleSelector.Default` | 1 | `#30794` → `#43694`；`#30794` 被 **262** 个单位的 `Modules['CriticModule']` 引用；`ControllerName='CriticalEffectController'`，`Selection=[#34410]` |
| `TMouvementHandlerHelicopterDescriptor.CriticalEffectModule` | 69 | 69 个直升机 handler **全部** → `#43694`；经 69 个各自的 `TModuleSelector.Default` 覆盖 **262** 个单位 |

逐单位走两条路：`Modules['CriticModule'] → selector → Default` 与 `Modules['MouvementHandler'] → selector → Default → handler.CriticalEffectModule`，**262/262 都落到 `#43694`、0 mismatch**；这 262 个单位的 `UnitMovingType` 全为 6，恰好等于全库 262 个 helicopter handler 单位。2,204 个 `TUniteAuSolDescriptor` 的 CE 分布：`#34411` 436、`#34437` 774、`#34537` 372、`#35338` 49、`#43388` 10、`#43401` 12、`#43434` 10、**`#43694` 262**、`#45192` 279（合计 2,204）。

**接线样本（AH-1E Cobra `#20306`）**：`CriticModule → selector #30794 → #43694`；`MouvementHandler → selector #30897 → handler #43796 → CriticalEffectModule #43694`。`#30794` 服务 262 单位；`#30897` 服务 11 单位；`#43796` 服务 11 单位。要只改一架，CE、`#30794`、handler、handler selector 都要克隆并接回单位（见 §7）。

### 5.2 最可能被 `Multiplier` 作用的 handler 字段（数据分布）

69 个 handler **全部**有这些字段（262 个单位也全部有）；`#43694` 是它们的 `CriticalEffectModule`。

| handler 字段 | 档位（handler 数） | 覆盖单位数 | 说明 |
|---|---|---|---|
| `CyclicManoeuvrability` | 40×8、60×4、80×13、90×7、100×12、110×8、130×17 | 40×25、60×40、80×52、90×16、100×38、110×30、130×61 | 周期变距/俯仰-滚转响应输入（Toolkit，无量纲） |
| `TorqueManoeuvrability` | 30×8、60×17、80×10、100×15、110×7、120×12 | 30×25、60×92、80×25、100×47、110×27、120×46 | 尾桨/偏航响应输入（Toolkit，无量纲） |
| `TempsDemiTour` | 2.0s×39、5.0s×30 | 131 / 131 | 半转时间（秒） |
| `UpwardSpeed` | 7 档 1300–3900（raw；÷52=km/h） | — | 爬升速度上限 |
| `Maxspeed` | 20 档 9360–18200（÷52=km/h） | — | 最大平飞速度 |
| `MaxAcceleration` / `MaxDeceleration` | 1040 / 1560 / 2080 (raw) | — | 加减速 |
| `GFactorLimit` / `MaxInclination` | 1.8/2.2/2.5/3.0/3.5 ; 60/75/80/89° | — | 转弯/坡度约束 |
| `LateralSpeed` | 2600（69/69 常量） | 262 | 侧移速度上限 |

代表样本（Unit → handler → Cyclic / Torque / TempsDemiTour / Upward / Maxspeed / G）：
`Unit_AH1E_Cobra #20306 → #43796`：130 / 110 / 2 / 2600 / 14560 / 3.5；
`Unit_UH1H_Huey #20527 → #43758`：80 / 60 / 5 / 2080 / 11440 / 2.2；
`Unit_AH64_Apache #20315 → #43854`：100 / 100 / 2 / 3900 / 14560 / 3.0；
`Unit_MI24_Hind #20417 → #44442`：80 / 60 / 5 / 2600 / 17160 / 2.5；
`Unit_MI26 #20419 → #44453`：40 / 30 / 5 / 2080 / 15600 / 1.8。

`CyclicManoeuvrability` / `TorqueManoeuvrability` 是 **handler 的永久属性**；`#55613.Multiplier` 是 **60 秒暴击 debuff 的倍率**，两者不是同一个字段。最自然的猜测是暴击时把操控响应乘 0.25，但乘其中一个还是两个、是否也乘 `TempsDemiTour`/`UpwardSpeed`/高度控制，均未证（HM-T2）。

### 5.3 T-34 不适用

- T-34 `#19914` → `Modules['CriticModule']` → selector `#20888` → `#34437 CriticalEffectModule_Chenilles`（774 单位）；`Modules['MouvementHandler']` → `#22640` → `#36088` → `CriticalEffectModule=#34437`。
- T-34 的四张效果表（前 5 / 侧 6 / 后 5 / 地形 3，共 19 条 `#47343–#47361`）**没有任何** `TCriticalEffect_ReduceHelicoManiability`；全库唯一一条 `#55613` 只在 `#43694` 里。
- T-34 没有直升机 handler，也没有 `HeliApparence`。原版不存在把它应用到 T-34 的路径。硬把 `#55613` 加进 `#34437` 是否只是静默无效果、还是异常，未测（HM-T7）。T-34 的减速/降转向要用 `ReduceSpeed`（`#47348` 等）与 `ReduceRotation`（`#47349`）。

## 6. 语义：类名、EXE、社区三方的说法

| 证据 | 原文 | 可信度 / 解读 |
|---|---|---|
| 类名 | `TCriticalEffect_ReduceHelicoManiability` | **确定存在**：类 id 149、RTTI `.?AVTCriticalEffect_ReduceHelicoManiability@IA@Eugen@@`（`re_rtti.txt:8464`）、EXE 字符串 0x15C098C |
| EXE 编辑器字符串 | `Reduce helico maniability. Multiplier : `（0x15C09B4） | **确定存在**；这是类旁的字段说明/工具提示，直译“降低直升机操控性。倍率：” |
| 数据 Token | `59119659438218` → en `Collective malfunctioning`；fr `Dysfonct. collectif`；ru `Сбой управления` | **确定**（11,992 条 en 字典解码；三者同哈希） |
| 社区 Fandom / zoc issue #233 | `Collective Malfunction: Affected helicopter changes altitude randomly until the timer expires.` | **社区二手文本**（2016 年前后的 wiki 转录）；是玩家对现象的描述，不是官方/源码 |
| 官方 Damage 页 | 没有 Collective 条目；有 `Turbine hit: the helicopter is slowed down`、`Faulty turbine: critical hit, the helicopter crashes` | 官方页是非穷举、偏旧；不能用来否定社区条目 |

合成读法：**它是“总距/操控故障”型暴击**——`#55613` 的 Token 把它明确叫 `Collective malfunctioning`，类名与 EXE 说明说它“降低直升机操控（×0.25）”，社区则描述成“随机变高度 60 秒”。总距（collective pitch）正是直升机控制升力/高度的总距杆，总距故障 = 高度控制与操控都失常，因此这些说法可以是同一回事的不同侧面。**“随机变高度”是否在当前 Build 成立、“0.25”具体乘哪些量，仍需 HM-T1/T2/T3。** 本档案因此把 `confidence` 标为 **推测**，而不是旧浅层的“确定”。

WGRD 的直升机只有 **3 种高度状态：地面 / 低空 / 高空**（en 字典 134488933945411 的直升机说明；命令 `Switch Altitude` 6019084512966046）。所以社区说的 “changes altitude randomly” 更可能是**低/高高度档自动切换/高度不稳定**，不一定是连续高度漂移——实验时两者都记录。

## 7. 怎么用 / 怎么改

### 7.1 NDF 级最小改法（只影响一架）

1. **clone CE**：`#43694 → CE'`；保留 `_ShortDatabaseName`、`ControllerName='CriticalEffectController'`、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0`、无 `EffectsFromTerrain`。
2. **clone 效果**：`#55613 → HE'`，改 `Roll` / `TimeOut` / `Multiplier`（`Token` 可留）；把 `CE'.EffectsOnRear[0]` 的引用换成 `HE'`。
3. **接 `CriticModule` 入边**：clone `TModuleSelector #30794 → CS'`（`Default=CE'`，其余沿 `Selection=[#34410]`、`ControllerName` 不变）；`unit.Modules['CriticModule']` 的 selector 换成 `CS'`。
4. **接 `MouvementHandler` 入边**：clone 该机 handler（AH-1E：`#43796 → H'`，**把 `H'.CriticalEffectModule` 设为 `CE'`**；不改的话 H' 仍指旧 `#43694`）与它的 selector（`#30897 → HS'`，`Default=H'`）；`unit.Modules['MouvementHandler']` 的 selector 换成 `HS'`。
5. **不要原地改** `#55613` / `#43694` / `#30794` / `#43796` / `#30897`：`#55613`、`#43694`、`#30794` 覆盖全部 262 架；`#43796`、`#30897` 各服务 11 单位。选谁做样本：`Unit_AH1E_Cobra #20306`（handler `#43796`，selector `#30897`）、`Unit_UH1H_Huey #20527`（`#43758` / `#30860`）、`Unit_AH64_Apache #20315`（`#43854` / `#30955`）都已核对。

### 7.2 调参建议

- **更重**：`Multiplier 0.25 → 0.05`（剩 5% 操控），`TimeOut` 60；想“几乎停摆”可再试 0.0。**更轻**：0.5 / 0.75；**对照**：1.0（是否真的无效果未验）。
- **时长**：`TimeOut 60 → 5 / 10 / 120`；0 / 负值 / 删除不要当“立即恢复”。
- **概率**：Roll 改宽/改窄；做“必中”实验先删后表另两条、只留 HE'、设 `{1:10}`；做概率统计要保留三条并累计 20–30 次后向暴击。
- **测试用暴击率**：基础暴击约 1%/命中（步兵除外），且要从后方打；可 clone 武器弹药→`TModernWarfareHitRollRule.MinimalCritProbability` 临时调高（只改克隆）。
- **换 Token**：可把 `59119659438218` 换成别的文本 hash；只影响提示文案（推测）。别删 `Multiplier` 或 `TimeOut` 当作“关掉”效果，原版没有缺省样本。

### 7.3 当前 project / `/unit` 页

`data/editor/project.json`（92,988 字符）是 T-34 草稿，**没有** `43694` / `55613` / `ReduceHelico` 字符串。要在 `/unit` 对象页改本类，需先把目标直升机、`CriticalEffectModule_Helico` 与 `#55613` 导入 project；否则只能在 NDF 层 clone。本档案的 `what_it_does` / `how_to_use` / `key_fields` / `pitfalls` 已按 `/unit` 说明（KB）所需字段写好。

## 8. 坑

1. **共享极重**：只有一个 `#55613`，经 `#43694` 服务全部 262 架直升机。原地改 `#55613` 或 `#43694` → 全库直升机一起变。先 clone 两个对象（并 clone `#30794`）。
2. **两条入边都要接**：262/262 单位 `Modules['CriticModule']` 与 handler 的 `CriticalEffectModule` 都 → `#43694`；只 clone CE 并换其中一条（在 project 里是 `CriticalEffectController` 链接与 `MouvementHandler` handler 的 `CriticalEffectModule`），可能“没换到”或两套混用；哪条驱动受击暴击未证（CM-T1 / MH-T6）。
3. **handler 与它的 selector 也是共享的**：`#43796` / `#30897` 各 11 单位；单机隔离要连 handler、handler selector 一起 clone。
4. **只有 1 个实例、没有缺省样本**：4 个字段 1/1 全填；缺 `Multiplier` 的默认值未知（同族 `ReduceSpeed` 的缺省可以解释成 0 是因为 Token 是“断履带/熄火”且社区时长逐项吻合——本类没有这个证据）。不要假设 1.0 就是无效果。
5. **语义别说过头**：可以说“类名/字段说明 = 降低直升机操控 ×0.25，Token = 总距故障，社区描述 = 随机变高度”；**不要**说“已经证明 CyclicManoeuvrability×0.25”或“就是减速”。具体乘哪些量、高度档是否自动切换，均未测。
6. **它不是减速、不是停火**：同表侧向 `#55609 ReduceSpeed`（0.5/60s）、`#55610/#55611 LoseFuel`、正面 `#55608 DisableShoot` 是别的效果；后向 `#55614 Disrupt`（10s，尾桨受损）与 `#55615 DieDieDie`（即死）是同伴。别把 60 秒 `Collective malfunctioning` 与它们混。
7. **后向专属**：只在 `EffectsOnRear[0]`；`EffectsOnFront` / `EffectsOnSides` / `EffectsFromTerrain` 都没有。`#43694` 的 `EffectsFromTerrain` 是**缺省**（不存在），不要补空列表。别写成“全向暴击”。
8. **Roll 分区**：本条 `{3:6}`、`Disrupt {7:9}`、`DieDieDie {10:10}`，后向 1–2 空；改 Roll 到重叠区间会引入未知语义（全部生效？择一？加权？）。要测试必中，先删另两条。`Bounds {1:10}` 不要越界。
9. **T-34 / 陆地 CE 不适用**：唯一实例只在直升机 CE；`#34437` 无它。硬加进 `#34437` 大概率无效果（无直升机 handler）；会不会崩溃未测。T-34 的“减速/转向变慢”请用 `ReduceSpeed` / `ReduceRotation`。
10. **拼写**：类名是 `HelicoManiability`（**Maniability**，不是 `Manoeuvrability`）；handler 字段是 `CyclicManoeuvrability` / `TorqueManoeuvrability`（带 `oe`）。EXE 两套字符串都在（0x15C09xx 与 0x15C8018/0x15C8074），不是同一个东西。搜资料两个都试。
11. **Token 只是 UI**：en `Collective malfunctioning` / fr `Dysfonct. collectif` / ru `Сбой управления`；EXE 本体没有 `Collective` 字符串，只在 `.dic`。不要用 Token 当公式；同族同 Token 可配不同数值已证。
12. **schema_reference 的 Roll sample “None”**：Map 采样显示问题，不是缺失。回库是 `{3:6}`；别被误导。
13. **project 草稿没有本类**：`data/editor/project.json` 是 T-34 only，无 43694/55613；要编辑先导入。
14. **旧计数/旧置信度**：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:118` 的 561 units 是旧口径过计数（同表 DieDieDie/Disrupt 也写 561），本轮回库是 **262**；旧 `02-defense.md` 的“确定”是浅层直读，本档案按未实测降为“推测”。
15. **暴击很稀有、且只后方**：1%/命中、还要方向对；别打几发就下结论。同表还有 Disrupt / DieDieDie 会污染观察——必须先清空后表只留 HE'。

## 9. 证据清单

- **回库**：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）。本类类 id **149**，实例 **1** 个 `#55613`；声明属性 4 个，**prop id 890–893**，顺序 `Roll、Token、TimeOut、Multiplier`；实例属性顺序 `[890,891,892,893]`，**4/4 填充**。与 `schema_reference.json` 的 objects=1 / props=4（Multiplier、Roll、TimeOut、Token 各 used=1、fill=1.0，samples 0.25 / None / 60.0 / "Collective malfunctioning"）一致；Roll 的 sample "None" 是 Map 显示方式，实值 `{3:6}`。
- **实例 `#55613` 值**：`Roll=Map<Int32,Int32>` raw `[(3,6)]` → `{3:6}`；`Token=LocalisationHash 59119659438218`；`TimeOut=Float32 60.0`；`Multiplier=Float32 0.25`。无其它属性。
- **引用**：全库 126,019 对象所有属性递归遍历 → 指向 `#55613` 的边 **1 条**（`#43694.EffectsOnRear[0]`）；出边 **0**。15 个 `TCriticalEffect_*` 类共 133 个实例，本类 1 个（与 Disrupt、DieDieDie 同为最少）。
- **CE `#43694`**：`_ShortDatabaseName='CriticalEffectModule_Helico'`；`ControllerName='CriticalEffectController'`；Front 4（#55605/#55606/#55607/#55608）、Sides 4（#55609/#55610/#55611/#55612）、Rear 3（#55613/#55614/#55615）；无 `EffectsFromTerrain`；`Bounds {1:10}`；`TerrainCriticalEffectTimer 5.0`。后向表值：#55613 {3:6}/60s/0.25/'Collective malfunctioning'，#55614 Disrupt {7:9}/10s/'Tail rotor damage'，#55615 DieDieDie {10:10}/'Tail rotor destroy'；后向 1–2 空。
- **入边 70 条**：`TModuleSelector.Default` 1（#30794，262 个单位共用）+ `TMouvementHandlerHelicopterDescriptor.CriticalEffectModule` 69（69 个 handler 全部 → #43694）。逐单位走 `CriticModule→selector→Default` 与 `MouvementHandler→selector→Default→handler.CriticalEffectModule`，**262/262 落到 #43694，0 mismatch**；262 个单位的 UnitMovingType 全 6，等于全库全部直升机。2,204 个 AuSol 的 CE 分布 436/774/372/49/10/12/10/**262**/279。
- **覆盖统计**：69 个 handler / 262 单位。`CyclicManoeuvrability`（handler 7 档 40–130；单位 40×25、60×40、80×52、90×16、100×38、110×30、130×61）；`TorqueManoeuvrability`（handler 6 档 30–120；单位 30×25、60×92、80×25、100×47、110×27、120×46）；`TempsDemiTour` 2/5s（handler 39/30；单位 131/131）；`UpwardSpeed` 7 档 1300–3900；`Maxspeed` 20 档 9360–18200；`GFactorLimit` 1.8/2.2/2.5/3.0/3.5；`MaxInclination` 60/75/80/89；`LateralSpeed` 恒 2600。样本 AH-1E 130/110/2/2600/14560/3.5；UH-1H 80/60/5/2080/11440/2.2；AH-64 100/100/2/3900/14560/3.0；Mi-24 80/60/5/2600/17160/2.5；Mi-26 40/30/5/2080/15600/1.8。
- **接线样本**：`Unit_AH1E_Cobra #20306` → CriticModule selector `#30794` → `#43694`；MouvementHandler selector `#30897` → handler `#43796`（served 11 units）→ `CriticalEffectModule #43694`。`#30794` 服务 262 单位；`#30897` / `#43796` 各 11 单位。
- **EXE 只读扫描**（`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B）：ASCII `TCriticalEffect_ReduceHelicoManiability` @0x15C098C；`Reduce helico maniability. Multiplier : ` @0x15C09B4；RTTI `.?AVTCriticalEffect_ReduceHelicoManiability@IA@Eugen@@` @0x1AE57AC（`re_rtti.txt:8464` 的 0x01EE63AC）；属性名 `CyclicManoeuvrability` @0x15C8018、`TorqueManoeuvrability` @0x15C8074。EXE 无 `Collective` / `malfunctioning` 字符串（在 `.dic`）。**未做函数级反汇编**，公式未证。
- **Token 多语言**：59119659438218 = en `Collective malfunctioning`、fr `Dysfonct. collectif`、ru `Сбой управления`（字典 11,992 条 / 325 文件）。
- **社区**：Fandom Damage 的 List of Critical Hits 与 zoc issue #233 的全文转录：`Collective Malfunction: Affected helicopter changes altitude randomly until the timer expires.`；同列表 `Tail Rotor Hit: Affected helicopter loses control and spins until the timer expires.`、`Turbine Hit: ... reducing their speed`、`Turbine Failure: ... crash regardless of remaining hit points.`、`Ammo Box Hit: ... lose half of their remaining ammo.`。这 5 条与 NDF 的 Token 逐项对得上（Tail rotor damage→Disrupt、Turbine failure→LoseFuel 1.0、Ammo box hit→RemoveAmmo 0.5 等）。
- **官方 Damage 页**：有 Turbine hit（减速）与 Faulty turbine（坠毁）、Fuel leak 等，**无 Collective Malfunction**；Values Manual §6.6：每命中基础 1% 暴击、步兵除外（本类不在此处）。
- **游戏内高度模型**：WGRD 直升机有 3 种高度（地面 / 低空 / 高空）；en 字典 134488933945411 与 `Switch Altitude` 6019084512966046。故 “changes altitude randomly” 可能是低/高高度档自动切换。
- **旧档复核**：`02-defense.md` L208–214 的 1 实例 / 4 属性 / 0.25 / 60s / {3:6} / Token / 仅 EffectsOnRear / 262 单位 均可复现。`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:118` 的 561 units 与本次 262 不符（DieDieDie/Disrupt 也为 561，像旧口径过计数）；`zh_labels.json:1518` 译名“致命效果减少直升机机动性”。`data/editor/project.json` 无本类对象。

## 10. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

> 基础接线（HM-T1 起）：`Unit_AH1E_Cobra #20306` → clone CE `#43694→CE'`；clone `#55613→HE'`，`Roll {3:6}→{1:10}`，CE'.EffectsOnRear 只留 HE'（删 #55614/#55615）；clone selector `#30794→CS'`（Default=CE'），clone handler `#43796→H'`（CriticalEffectModule=CE'）与 selector `#30897→HS'`，unit 的 CriticModule/MouvementHandler 分别换 CS'/HS'。**不要改原版共享对象。**

| id | 做什么 | 判据 / 预期 |
|---|---|---|
| **HM-T1-multiplier-timeout-basic** | 复现 0.25/60s 基本语义（旧 D26）：后向机炮暴击直到 `Collective malfunctioning`（先提高暴击率或累计几十次）；记录 60s 内最大平飞速度、悬停 180° 转向时间、水平转弯、爬升率、无输入高度变化/高度档、恢复时刻；原版对照。 | 速度基本不变、转向/俯仰明显变钝 → 操控倍率；主要低/高高度档自动切换 → 社区文字；都不变 → 读法有误（回 HM-T2/T4）。 |
| **HM-T2-which-motion-channels** | 拆 `Multiplier` 乘在哪些量：悬停 180°（Torque）、低速俯仰/滚转（Cyclic）、高速转弯（GFactor/Inclination）、爬升 0→100 m（UpwardSpeed）、侧移、加减速、极速、高度保持；0.25 vs 0.05 vs 1.0 vs 未中暴击。 | 哪几项 60s 内变差 = 作用面；只 yaw 慢→只乘 Torque；yaw+俯仰都慢→Cyclic+Torque；TempsDemiTour/UpwardSpeed 也变→聚合量；仅高度保持失效→总距直读。 |
| **HM-T3-altitude-random-community-claim** | 验证“随机变高度”：稳定低/高空平飞、悬停、不按高度键，触发后连续 60s 记录低/高高度档切换、高度/垂直速度、是否需重新 `Change Altitude`；再接玩家持续发高度指令；未中暴击对照。 | 无输入自动切低/高（并被防空发现）→ 社区描述成立；只操控变慢而高度档不动 → 旧称/俗称；仅输入时高度不稳 → 总距权限下降。 |
| **HM-T4-multiplier-scale-and-1.0** | 5 臂 Multiplier=0.0/0.25/0.5/1.0/4.0，TimeOut 60、Roll {1:10}；测转向+高度。 | 1.0≈无效果 → 保留系数；0.0≈完全失控；0.5 居中 → 线性；4.0 更敏捷 → 乘响应系数；若 1.0 仍异常 → 不只是乘数。 |
| **HM-T5-timeout-duration-and-clock** | TimeOut=5/60/120 实测持续秒数；悬停静止 30s 是否照计时；暂停是否停表；TimeOut=0/−1 边界。 | 5→~5s、120→~120s → 秒数直接；静止仍计时 → 绝对时间；记录 0/−1 是否立刻恢复/永不过期。 |
| **HM-T6-repeat-refresh-or-stack** | HE'.Multiplier=0.5、60s、{1:10}；第一次生效后 20s 内再触发一次：仍 ×0.5 只重置计时 / 变 ×0.25 / 第二次无效 / 不叠加。 | 程度同第一次、恢复更晚 → 刷新；更重 → 叠乘；无变化 → 重复无效。 |
| **HM-T7-t34-cross-class-inert** | clone T-34 CE `#34437→CE'` 与 `#55613→HE'`，把 HE' 加进 CE'.EffectsOnRear 且后表只留它（Roll {1:10}），clone `#20888`/`#36088`/`#22640` 接好；后向暴击直到触发。对照空后表。 | 预期完全无效果（或仅提示）→ 只对直升机 handler 生效、T-34 不适用；出现操控/速度异常 → 引擎通用解释；崩溃 → 不能挂陆地 CE。 |

## 11. 未决问题

1. **Multiplier 乘哪些运行时量？** handler 的 `CyclicManoeuvrability` / `TorqueManoeuvrability` 是两个候选，还有 `TempsDemiTour`、`UpwardSpeed`、`GFactorLimit`、`MaxInclination`；没有公开公式、没有函数级反汇编。→ HM-T2。
2. **0.25 是保留 25% 还是只削 25%？** 按同族 `ReduceSpeed` 的已知数值应为“保留系数 0.25”；但本类无社区数字互证；1.0 是否中性、0.0 是否失控也没样本。→ HM-T4。
3. **“随机变高度”在当前 build 是否成立？** WGRD 只有地面/低/高三种高度档；是档位自动切换、连续漂移，还是“操控下降”的通俗说法？是旧版文本残留吗？→ HM-T3。
4. **“Maniability”是聚合量还是指某个字段？** EXE 只有 `CyclicManoeuvrability`/`TorqueManoeuvrability` 两个带 Manoeuvr 的字符串，没有第三个叫 Maniability 的运行时字段（类名除外）。
5. **两条入边分工**：262/262 单位 `CriticModule→#30794→#43694` 与 69 个 `handler.CriticalEffectModule→#43694` 同指；哪条驱动受击暴击、只改一条克隆时哪条生效，未证（CM-T1 / MH-T6）。
6. **重复触发**：60s 内再吃暴击是刷新、叠乘（0.25²=0.0625）、取最严还是无效？是否只保留一个实例？→ HM-T6。
7. **TimeOut 边界**：0/负数/缺省/极大值；悬停、停火、游戏暂停是否照计时；降落到地面（landed）或离开战场后是否仍计？无样本。
8. **对战斗输出的连带影响**：操控下降会不会影响炮塔/挂载瞄准、对地/对空命中、导弹规避，还是只影响手感？官方/社区都只说“高度/操控”，未测。
9. **挂到陆地 CE / 固定翼 / 船会怎样**：静默忽略、只提示、报错还是有效？决定“T-34 不适用”是数据事实还是引擎硬限制。→ HM-T7。
10. **Roll 的精确语义**：均匀 d10/加权/重叠时全部生效还是择一，继承自 CE 档案，未实测；本条 4/10 也是推测。
11. **版本史**：英文 Token 是 `Collective malfunctioning`，内部类名是 `ReduceHelicoManiability`；旧版（ALB/EE）行为是否不同、文本是否沿用？当前 build 只有一条 NDF 记录，无版本史线索。

## 12. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）
- `data/reports/schema_reference.json` → `TCriticalEffect_ReduceHelicoManiability`（objects 1 / props 4 / samples；Roll 的 sample None 已回库更正为 `{3:6}`）
- `docs/modules/02-defense.md` §TCriticalEffect_ReduceHelicoManiability（L208–214，旧浅层参考；本轮复核并降置信度）、§TCriticalEffectModuleDescriptor、§口径与不确定项（L269–274）
- `docs/modules/deep/TCriticalEffectModuleDescriptor.json` / `.md`（#43694 完整表、两条入边、Roll/Bounds、CM-T1）
- `docs/modules/deep/TMouvementHandlerHelicopterDescriptor.json` / `.md`（69 handler / 262 单位、Cyclic/Torque/TempsDemiTour 等与换算、CriticalEffectModule 69/69→#43694）
- `docs/modules/deep/TCriticalEffect_ReduceSpeed.json` / `.md`（同族 Multiplier 语义、Token 仅 UI 的论证、格式模板）
- `docs/modules/00-overview.md` §3（共享是常态、只改克隆；#34437 774 单位）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.2 L210（CriticModule → CriticalEffectController）、§3.6 L351（CE 表说明）
- `docs/NDF_DATA_GRAMMAR.md` §4.2（`Modules` → `TModuleSelector` → 模块；L265 CriticModule → TCriticalEffectModuleDescriptor）
- `docs/UNIT_SCHEMA.md` L531（`TCriticalEffect_ReduceHelicoManiability | 1 | 4 | Multiplier, Roll, TimeOut, Token`）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` L19–27（`CyclicManoeuvrability`=俯仰/周期变距响应输入、`TorqueManoeuvrability`=偏航响应输入；L41–44 只有 Fuel 的 LossRatio/TimeOut 公式，无本类）
- `.../parameters/units.md`（查过：只有 health/armor/experience/morale 等，无 Critical Effects 段）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`（CriticModule → TCriticalEffectModuleDescriptor）；`fpv.md` §3.25–3.26 L419–433（Cyclic/Torque 等 5× 机动实验）
- `archive/shelved/reverse_engineering/re_rtti.txt:8464`（`?AVTCriticalEffect_ReduceHelicoManiability@IA@Eugen@@`）
- `D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`（只读字符串：0x15C098C 类名、0x15C09B4 `Reduce helico maniability. Multiplier : `、0x1AE57AC RTTI、0x15C8018/0x15C8074 属性名）
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:118`（旧 561 units，已以本轮 262 更正）；`archive/shelved/projects/editor/zh_labels.json:1518`（中文译名）
- Wargame Fandom「Damage」List of Critical Hits: <https://wargame.fandom.com/wiki/Damage>（含 “Collective Malfunction: Affected helicopter changes altitude randomly until the timer expires.”；本机 fetch 超时，文字由搜索摘要与下条全文转录互证）
- GitHub ozkriff/zoc issue #233 comment 244720655: <https://github.com/ozkriff/zoc/issues/233#issuecomment-244720655>（全文转录 WGRD Critical Hits 列表）
- Eugen 官方 Damage system 页: <http://www.wargame-rd.com/en/rd-gameplay-damage.html>（非穷举，无 Collective 条目）
- Wargame: Red Dragon Values Manual: <https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf>（§6.6 Critical Hits：基础 1% 暴击、步兵除外）
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `ndf_explore.py` / `schema_reference.py` / `schema_audit.py.load_dic_index`（本轮 `%TEMP%` 只读全库重算：类/实例/引用/覆盖/Token/exe 扫描）
- 搜索关键词（未找到本类的专门文档/源码语义）：`TCriticalEffect_ReduceHelicoManiability`、`ReduceHelicoManiability`、`HelicoManiability`、`Collective malfunctioning`、`Collective Malfunction helicopter`、`WGRD critical hits collective`、`Tail Rotor Hit`、`Turbine Failure`、`WGRD Critical Hits Google Doc`、`战争游戏 红龙 总距 故障/暴击` —— 只得到 Fandom/zoc 的定性一句与通用 critical hit 资料；rd_mod / Mod Toolkit 无本类说明。
