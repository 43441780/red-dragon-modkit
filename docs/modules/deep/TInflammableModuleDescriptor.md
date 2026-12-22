# TInflammableModuleDescriptor · 易燃模块（Inflammable 燃烧挂点）

> 状态 **needs_test** · 置信度 **推测**（结构 / 计数 / 字段确定；行为语义待 D27）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a0311…`）全库只读重算，2026-12-21。
> 旧档：`docs/modules/02-defense.md` §TInflammableModuleDescriptor（216–222）、D27（260）；`docs/modules/NEEDS_USER.md` 第 4 项。
> 配套 JSON：`data/modules/deep/TInflammableModuleDescriptor.json`（全部证据、来源与实验规格）。

## 一句话

`Modules['Inflammable']` 的最终模块描述符：全库 **1 个对象 `#34415`**，唯一字段 `ControllerName='InflammableController'`；经共享 selector **`#20863`** 被 **2,204 个可玩单位 + 23 个 FOB 建筑 = 2,227 处**引用。它没有任何可调数值，推断是引擎火焰判定的“**可着火资格挂点**”，而不是燃烧参数表。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TInflammableModuleDescriptor` |
| 实例 | **1** 个：`#34415`（无 `ClassNameForDebug`、无 `_ShortDatabaseName`） |
| 声明属性 | **1** 个：`ControllerName`（TableString，1/1 = `"InflammableController"`，字符串索引 10423） |
| 直接入边 | **1** 条：`TModuleSelector #20863.Default` |
| 间接入边 | `#20863` 被 **2,227** 处引用（2,204 单位 + 23 FOB） |
| 出边 | 0（叶子描述符，只有字符串） |
| T-34 | `#19914` → `Modules[5]{Inflammable}` → `#20863` → `#34415` |
| 旧浅层“2204 单位” | 复算一致；补上 **23 个 FOB** 才是 `TModuleSelector.md` 记的 2,227（见 §3） |
| 定位 | 与 `Damage` 平级的独立槽；**不在**伤害链上 |

## 2. 对象与全部字段

```text
TInflammableModuleDescriptor #34415
  ControllerName : TableString = "InflammableController"
```

- 只有这一个字段（`schema_reference.json` 第 9676 行起：objects = 1，ControllerName used 1/1，sample `10423`）。
- 没有数值、布尔、对象引用；没有 `_ShortDatabaseName`、`ClassNameForDebug`、`InitStage`。
- 与它配对的 selector（全库 `ControllerName='InflammableController'` 的 `TModuleSelector` 也只有这 1 个）：

```text
TModuleSelector #20863
  ControllerName : "InflammableController"
  Selection      : [ TModuleSelectorFilter #34410 ]
  Default        : -> TInflammableModuleDescriptor #34415
  （无 InitStage；无 _ShortDatabaseName）

#20863.Selection[0] = TModuleSelectorFilter #34410
  Condition -> #47305 TModuleSelectorCondition_OR
      A: #47302 ParamEquals_Integer(ParamId=11, ParamValue=1)
      B: #47303 ParamEquals_Integer(ParamId=11, ParamValue=2)
```

`#34410` 是被 **3,741 个 selector** 共用的通用 filter（不是 Inflammable 专用）；ParamId 11 的 1/2 究竟是哪两个上下文仍未钉死，见 `docs/modules/deep/TModuleSelector.md` §3。

## 3. 引用关系

### 3.1 入边（全库重算）

| 来源 | 路径 | 条数 |
|---|---|---:|
| `TUniteAuSolDescriptor`（可玩单位） | `Modules[5].Inflammable → #20863` | **2,204 / 2,204**（0 缺失，全部在 0 基索引 5） |
| `TUniteDescriptor`（FOB 建筑） | `Modules[3].Inflammable → #20863` | **23** |
| `TModuleSelector #20863` | `Default → #34415` | **1**（`#34415` 唯一入边） |

- 23 个 FOB = `Building_FOB_ANZ #20835` … `Building_FOB_YUG #20857`（ANZ、CAN、CHINE、CZ、DK、FIN、FR、HOL、ISR、ITA、JAP、NK、NOR、OTAN、POL、RDA、RFA、ROK、SA、SWE、UK、Varsovie、YUG，共 23 个）。
- 合计 selector 入边 **2,227 = 2,204 + 23**。没有任何对象直挂 `TInflammableModuleDescriptor`；也没有第二个 selector。`#20863` 与 `#34415` 没有别的引用。

### 3.2 T-34 的哪一槽

`Unit_T34_85M #19914` 的 `Modules` 有 25 项（20 个 selector + 5 个直挂），**第 6 项（0 基索引 5）** 是 `Inflammable`：

```text
Unit_T34_85M #19914
  └ Modules[5]{Inflammable} → TModuleSelector #20863 → Default → TInflammableModuleDescriptor #34415
        （与 Damage 链 #21116 → #34656 → #47511… 平级，不在伤害链上）
```

5 个 T-34 变体全部指向 `#20863`：`Unit_T34B #19913`、`Unit_T34_85M #19914`、`Unit_T34_85M1 #19915`、`Unit_T_34_NK #19992`、`Unit_T_34_URSS #19993`。

### 3.3 谁没有这个槽（边界）

- **2,204 个 `TUniteAuSolDescriptor` 全部有**该槽，没有任何可玩单位缺槽。
- 其余 2,641 个 `TUniteDescriptor` 中只有上述 23 个 FOB 有。特别地：
  - **32 个有 `Damage` 但没有 `Inflammable` 的 `TUniteDescriptor`** 全是反舰导弹（`Missile_*`，如 `Missile_Kh35_Sol #94801`、`Missile_Harpoon_Sol_x4 #97492`、`Missile_Kh35 #100390`）。
  - **10 个 WorldIndex=7 的火焰实体**（`Fire_Incendie #34434` 等，带 `TFireModuleDescriptor`）没有 Inflammable。
  - **15 个 WorldIndex=8 的烟幕实体**（`Smoke_Fumi*` 等）没有 Inflammable。
- 数据相关：这个槽是给“地图上可被火作用的单位/建筑目标”的，有血量的导弹不算。是否故意排除、以及为何 FOB 也算，未证。

## 4. 与“火”相关的字段（不属于本类，但是语义旁证）

本类没有可调参数。真正决定燃烧的是下面这些字段；它们都**不是** `TInflammableModuleDescriptor` 的声明属性。

### 4.1 弹药：`FireTriggeringProbability` + `FireDescriptor`

- `TAmmunition` 共 2,092 个；有 `FireTriggeringProbability` 的 **568** 个：
  `0.05:128`、`0.1:280`、`0.15:2`、`0.2:21`、`0.25:24`、`0.3:68`、`1.0:45`。T-34 HE `#87906` = `0.1`。
- 有 `FireDescriptor` 的也是 **568** 个，指向 6 个 WorldIndex=7 的火焰实体：

| FireDescriptor 目标 | 被引用次数 |
|---|---:|
| `Fire_Incendie #34434` | 523 |
| `Fire_NapalmLourd #100861` | 18 |
| `Fire_NapalmBuratino #94874` | 13 |
| `Fire_NapalmLeger #94570` | 11 |
| `Fire_Napalm #95915` | 2 |
| `FireWithHighSpreadProba #115188` | 1 |

### 4.2 NAPALM：`IgnoreInflammabilityConditions`

- `TAmmunition.IgnoreInflammabilityConditions` 共 **44** 个，44/44 = True，全部 `Arme=3`；且这 44 个的 `FireTriggeringProbability` **全部 = 1.0**，`FireDescriptor` 只落 4 种 Napalm 火（`#100861:18`、`#94874:13`、`#94570:11`、`#95915:2`）。
- 另外 524 个有 `FireTriggeringProbability` 的弹药都没有该字段（唯一“无此标志但概率 1.0”的是 `#115188 FireWithHighSpreadProba`）。
- 据 ResidentMario 手册（按语义重述）：`IgnoreInflammabilityConditions` 会为武器加上 [NAPALM] 标签；`FireTriggeringProbability` 表示命中时点燃火焰的概率，手册把它视为控制凝固汽油类武器表现的关键参数。
- 字面含义是“忽略可燃性条件”；具体绕过的是地形概率、单位槽，还是别的条件，未验。

### 4.3 火焰实体：`TFireModuleDescriptor`（10 个）

- 10 个 `TUniteDescriptor`（WorldIndex=7，带 `FireModule`）各有 1 个 `TFireModuleDescriptor`；其中 6 个被 `FireDescriptor` 引用，另 4 个是 `Fire_FireTest1–3`、`WargameFireForTestIA`。
- 字段：`ControllerName='FireController'`、`InitStage=1`、`Altitude`、`TimeToLive`（10–60）、`TimeBeforeSpreading`、`TimeBeforeSpreadAttempt`、`SpreadProbability`、`IsNewFireProbability`、`Radius`、`TimeBetweenBurns`（0.5–10）、`AmmunitionForBurn`（10/10 → `TAmmunition`）、`SmokeDescriptor`（7/10）、`OverridenSpreadDescriptor`（4/10）。
- 例：`#47339`（`Fire_Incendie #34434` 的 FireModule）`Radius=2600`、`TimeToLive=60`、`TimeBetweenBurns=4`、`TimeBeforeSpreading=10`、`TimeBeforeSpreadAttempt=2`、`SpreadProbability=0.25`、`IsNewFireProbability=0.65`、`AmmunitionForBurn=#59028`、`SmokeDescriptor=#59029`；`#59028` 的 `PhysicalDamages=0.5`、`SuppressDamages=50`。
- rd_mod 的 FIREFIGHTER 实测（2026-12-10）：World7 的火焰是基础 `TUnite` + `TFireModule`（vtable `199D9A8` / `19B3A84`），不是战斗单位；可被原生消失事件熄灭并生成烟幕。**火焰实体自身没有 Inflammable 槽**。

### 4.4 地形：`TGameplayTerrain.InflammabilityProbability`

- 31 个 `TGameplayTerrain` 里 **16 个** 有 `InflammabilityProbability`：

| 值 | 地形 |
|---:|---|
| 0.8 | `ForetDense` |
| 0.7 | `BocageLourd` |
| 0.6 | `RocherForet` |
| 0.5 | `BocageMoyen` |
| 0.4 | `ForetLegere` |
| 0.3 | `BocageLeger` |
| 0.2 | `Batiment`、`Batiment2..Batiment5`（5 个） |
| 0.1 | `ChampCereales`、`ChampCultures`、`Rocher`、`SousLesPonts`（4 个） |
| 0.05 | `ChampFriche` |

- `Eau`、`HauteMer`、`Littoral`、`DefaultTerrain` 等 15 个不填。
- 同引擎 WARNO 的 `Terrains.ndf` 里同名字段被社区注释为“**可燃性概率** = 0.8”（`ForetDense` 也是 0.8）；WGRD Wiki 的“ナパーム活用法”也提到森林可延烧、市区较难蔓延。它与 `FireTriggeringProbability` 如何合成未解。

### 4.5 残骸燃烧特效（别混淆）

`TModernWarfareCadavreModuleDescriptor.FxBinderBurning`（3/5：地面车辆 `#47335`、直升机 `#55624`、飞机 `#56846`）= `'Fx_Cadavre_Fire'`，是**残骸**燃烧特效，随 `Cadavre` 模块，不是 `Inflammable` 模块。

### 4.6 语义假设（未实测）

```text
弹药命中 → 以 FireTriggeringProbability 掷骰 → 生成 FireDescriptor 指定的火焰实体
火焰实体（TFireModule）→ 每 TimeBetweenBurns 用 AmmunitionForBurn 结算 + 按概率延烧 → TGameplayTerrain.InflammabilityProbability
单位/建筑能否被火作用 → ？Inflammable 槽？（D27 要验证的就是这个问号）
```

## 5. EXE / RTTI 证据（只读扫描，未运行游戏）

- 文件：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B，SHA-256 前 20 位 `fe70e785b8961a4f579f`（`Data\PC\130278\WarGame3.exe` 同串）。
- ASCII 串：`InflammableControllerName` @VA `0x19a66f0`、`InflammableModuleName` @`0x19ad5b8`、`TInflammableModuleDescriptor` @`0x19c321c`；RTTI `.?AVTInflammableModule@IA@Eugen@@` @`0x1ee90b4`、`.?AVTInflammableModuleDescriptor@IA@Eugen@@` @`0x1ee90e0`；另有 `fx_brulure` @`0x19c31c0`（紧邻描述符名）、`InflammabilityProbability` @`0x19a9844`、`FireTriggeringProbability` @`0x19bedc4`、`IgnoreInflammabilityConditions` @`0x19bee0` 的 NDF 属性注册串。`archive/shelved/reverse_engineering/re_rtti.txt:8574-8575` 也见这两个 RTTI 名。
- 含义：不是纯 NDF 占位，有运行期 `TInflammableModule` 类与 controller 名；`fx_brulure` 的紧邻是“燃烧特效/状态”的弱证据。
- 局限：没有可读日志或符号说明 `TInflammableModule` 的函数行为；EXE 不能证明“删槽 = 不着火”。

## 6. 怎么用 / 怎么改

1. **沿用，不要克隆**：从现有单位克隆新单位时，`Modules` 的 `Inflammable` 项原样保留。不要为了“调燃烧”克隆 `#34415` 或 `#20863`：描述符没有字段可调，selector 被 2,227 处共用。
2. **从零拼装**：`TUniteAuSolDescriptor.Modules` 是键→值列表；加一项 `Inflammable`：
   - 值 = `TModuleSelector`：`ControllerName='InflammableController'`（须与描述符同名）、`Selection=[#34410]`、`Default → #34415`；
   - 或直接复用共享 selector `#20863`（社区导出的 `.wsd` 把两者内联：同名 `TModuleSelector` + 只有 `ControllerName` 的 `TInflammableModuleDescriptor`，如 `XJU9_ZTZ_99A_CHI.unit.wsd:136-142`）。
3. **要对燃烧下手**：改 `TAmmunition.FireTriggeringProbability` / `FireDescriptor` / `IgnoreInflammabilityConditions`（克隆弹药后）、`TFireModuleDescriptor`（`Radius`、`TimeToLive`、`TimeBetweenBurns`、`SpreadProbability`、`IsNewFireProbability`、`AmmunitionForBurn`…）或 `TGameplayTerrain.InflammabilityProbability`。
4. **要实验“没有该槽”**：复制 `Unit_T34_85M #19914`，在**复制品**的 `Modules` 里 `unlink` 掉 `Inflammable` 项，共享 `#20863/#34415` 不动；原版/未删克隆作对照。见 §8 的 D27。
5. **`/unit` 编辑器提醒**：`project.json` 把模块表存成扁平 link，没有 `TModuleSelector` 对象；落盘 NDF 时按原版保留/构造 selector，不要把 `TInflammableModuleDescriptor` 直接塞进 `Modules`（除非专门做 D27b 直挂实验）。

## 7. 坑

- 全库只有 1 个描述符 `#34415` + 1 个 selector `#20863`，被 **2,227** 处共用。**不要原地改/删 `#20863` 或 `#34415`**；一动就是所有 2,204 单位 + 23 FOB。
- 本类**没有**起火概率、燃烧伤害、燃烧时长的字段。别在这里找旋钮。
- 2,204/2,204 个可玩单位都有该槽（都在 `Modules` 索引 5）。不要用“有没有这个槽”解释某单位是否耐火。
- `TModuleSelector.md` 的 2,227 条 = 2,204 可玩单位 + 23 FOB 建筑（`TUniteDescriptor #20835–#20857`），不是 2,227 个单位。
- 32 个反舰导弹（有 `Damage`）和所有火焰/烟幕实体都没有这个槽；“故意排除”只是数据相关，未证。
- selector 的 `Selection` 用共享 filter `#34410`（OR：ParamId11=1/2）；`#34410` 被 3,741 个 selector 用，不要写坏它。ParamId11 的 1/2 含义未钉死。
- 无 `InitStage`、`_ShortDatabaseName`、`ClassNameForDebug`；克隆时不要凭空补。
- EXE 只证明类/名存在，D27 未跑前不要把“删掉就不着火”当结论。

## 8. 实验规格（全部 not_run，待 lead 统一测试通道）

- **D27 · Unlink**：复制 `Unit_T34_85M #19914` 两份：A = 原样对照；B = 在复制品的 `Modules` 里 unlink 整个 `Inflammable` 项（指向 `#20863` 的 `TModuleSelector`）。在 `ForetDense` 与无可燃性地形（如 `DefaultTerrain`）各一组，用同一武器打 A/B 与附近地面：
  1. 普通燃烧弹：T-34 HE `#87906`（`FireTriggeringProbability=0.1`，`FireDescriptor=#34434 Fire_Incendie`）；
  2. NAPALM：44 个 `IgnoreInflammabilityConditions=True`、概率 1.0 之一（如 TOS Buratino 弹药）；
  3. 克隆 `#87906` 把概率改 1.0 的确定性火源。
  
  用 Fire position / 直接命中地表造火；记录是否生成 World7 火焰实体、A/B 的血量/压制随时间变化、燃烧状态/特效（`fx_brulure`）、被毁残骸是否显示 `Fx_Cadavre_Fire`。判读：B 与 A 完全无差别 → 该槽不是可着火开关（或只是运行期必需项）；B 不再被点燃/不受火焰影响 → 支持“可着火资格挂点”。**区分“地面是否起火”（弹药+地形）与“单位是否受火”（本模块）。**
- **D27b · Selector / 直挂**：在 T-34 复制品上：A = `Modules['Inflammable']` 的值从 selector `#20863` 换成直挂 `#34415`；B = 克隆 `#20863` 把 `Selection` 清空 `[]`；C = 克隆 `#20863` 把 `Selection` 改 `[#34407]`（仅 ParamId11=1）。原版对照，分别进军械库（P11=1）与实战（P11=2）场景，重复 D27 的造火观察。检验：槽是否必须经 selector 才生效；空 Selection 是否 = 模块不加载；ParamId11 的 1/2 是否影响 Inflammable。
- **D27c · 地形概率轴**：固定同一无 Inflammable 槽的 T-34 复制品与同一弹药，在 `ForetDense`（0.8）、`ChampFriche`（0.05）、`DefaultTerrain`（不填）三点 Fire position；对比带 `Ignore` 的 NAPALM 火（概率 1.0）与不带 `Ignore` 的 `#115188 FireWithHighSpreadProba`（概率 1.0）。看地形概率是否只影响无 `Ignore` 的弹药、`Ignore` 绕过的是地形还是单位条件。

## 9. 未知项（open questions，详见 JSON）

1. 删除/停用 `Inflammable` 槽后是否仍会被点燃、仍受火焰伤害（D27 未跑）。**“资格挂点”是强推断，不是实测结论。**
2. `TInflammableModule` 的运行期函数行为没有可读证据（只有类名/controller 名/RTTI 与紧邻的 `fx_brulure`）。
3. `FireTriggeringProbability` × `InflammabilityProbability` × `IgnoreInflammabilityConditions` × Inflammable 槽如何合成（乘积？阈值？）未知。
4. 32 个有 `Damage` 的反舰导弹与火焰/烟幕实体为什么没有该槽；23 个 FOB 为什么有（FOB 是否真会被点燃）——未证。
5. `#34410` 的 ParamId11=1/2 是哪两个上下文（`TModuleSelector.md` 也未钉死）。
6. `Selection=[]`、直挂、克隆描述符、补未知字段时引擎如何反应——D27b 未跑。
7. 本对象无 `_ShortDatabaseName`/`ClassNameForDebug`；克隆描述符是否会被接受未测。

## 10. 来源（完整列表见 JSON `sources`，共 23 条）

- 仓内：`data/reports/schema_reference.json`（9676 行起）、`docs/modules/02-defense.md`、`docs/UNIT_AUTHORING_GUIDE.md §3.2`、`docs/UNIT_SCHEMA.md:527`、`docs/NDF_DATA_GRAMMAR.md`、`docs/modules/deep/TModuleSelector.md`、`docs/modules/deep/TAmmunition.md`、`docs/modules/deep/TModernWarfareDamageModuleDescriptor.json`。
- 社区/工具：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/weapons.md:87-89`；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md`、`FIREFIGHTER.md`、`logs/2026-12-10-firefighter.md`；`archive/.../XJU9_ZTZ_99A_CHI.unit.wsd:136-142`；`archive/shelved/reverse_engineering/re_rtti.txt:8574-8575`。
- 外部：[ResidentMario · Wargame Internal Values Manual](https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex)、[ResidentMario · wargame-data](https://github.com/ResidentMario/wargame-data)、[WARNO-DATA Data Dictionary](https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)、[WGRD Wiki「コラム／ナパーム活用法」](https://wikiwiki.jp/wargame-rd/%E3%82%B3%E3%83%A9%E3%83%A0)（仅搜索摘要可读，页面 403）、[3DM · WARNO 地形修改（InflammabilityProbability=0.8 注释「可燃性概率」）](https://bbs.3dmgame.com/archiver/tid-6595302.html)、[3DM · WARNO 弹药修改（注释「忽略可燃条件：是」）](https://bbs.3dmgame.com/archiver/tid-6559930.html?page=5)。
- **查过但没找到**：`TInflammableModuleDescriptor` / `InflammableController` / `TInflammableModule` / `InflammabilityProbability` 的多语种 web_search、archive 全量 grep，均无针对本类的社区说明、官方文档或函数级反编译资料。
