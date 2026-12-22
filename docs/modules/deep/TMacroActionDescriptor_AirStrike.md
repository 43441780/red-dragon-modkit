# TMacroActionDescriptor_AirStrike · 宏动作描述符·空袭（战略 AI）

> 状态：**needs_test** · 置信度：**推测**
> 
> 结构 / 计数 / 引用 / EXPR 命名 / EXE 注册 = 确定（2026-12-21 对 data/ndf/everything.ndfbin 与 WarGame3.exe 只读全量重算）；字段的运行时语义 = 推测（来自数据分布、EXPR 导出名、EXE 字符串/RTTI、同引擎 SD44 官方手册；未找到 AirStrike 字段级社区文档）。从未启动游戏，tests 全部 not_run。
> 
> 上游/平行深档：[TSequenceGeneratorDescriptor_Wargame](TSequenceGeneratorDescriptor_Wargame.md)（GeneratorList/策略图）、[TPoolModel](TPoolModel.md)（84 池/335 元素）、[TPoolElement](TPoolElement.md)（TypePriority/Price/Nb/…）、[TMacroActionDescriptor_Attack](TMacroActionDescriptor_Attack.md)（兄弟类，43 对象）、[TMacroActionDescriptor_Capture](TMacroActionDescriptor_Capture.md)（兄弟类，50 对象）、[TIAStratModuleDescriptor](TIAStratModuleDescriptor.md)（单位级 AI 类型）、[TEugBListPBaseClass](TEugBListPBaseClass.md)（PoolModelList_* 包裹）、[TIAGeneralStrategy](TIAGeneralStrategy.md)（策略图）。

## 一句话

TMacroActionDescriptor_AirStrike 是战略 AI 的「空袭」宏动作描述符：19 个对象全部 top-level、全部有唯一 EXPR 导出名（Strike_* / Airstrike_Maintain*）、全部被 TSequenceGeneratorDescriptor_Wargame.GeneratorList 引用（246 槽 / 112 个生成器 / 35 个策略）；14 个对象用 PoolModelList→TPoolModel→TPoolElement 选飞机池（20 条引用→9 池→10 tuple；TPoolElement.TypePriority 全是 AirSup/MultFigh/Interceptor/AntishipAircraft/SEAD/Bomber/AGM），2 个 Tuto_5 对象用 PoolType 81/82，3 个只写 GenerationType 的 Maintain 裸对象（120578、121002=GT8；120656=GT4）；字段只有 GenerationType、ProdProperties（有值全 [1]）、PoolModelList、NumberOfMacro（有值全 1）、TargetSelection（2:10/1:6）和 PoolType——没有任何 AirStrike 专属字段，也没有 Attack 的 Ratio/Withdrawal/MaintainForever。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / 位置 | `TMacroActionDescriptor_AirStrike`，class index **342**（375 类之一）；按实例数 **112/375**（10 个宏类第 4 大：Capture 50 > Attack 43 > Defense 22 > AirStrike 19） |
| 声明属性（全部） | **6** 个：`GenerationType`(1875)、`ProdProperties`(1876)、`PoolModelList`(1877)、`NumberOfMacro`(1878)、`TargetSelection`(1879)、`PoolType`(1919) |
| 实例 | **19**；id **120346–121180**（18 段、只有 120631–120632 连续；跨度内缺 **816** 个 id）；**19/19 TOPO 顶层** |
| 名字 | 无 `ClassNameForDebug` / `_ShortDatabaseName` / 普通字符串字段；**19/19 有唯一 EXPR 导出名** `$/GFX/Everything/<name>`（如 `Strike_attaque`、`Strike_defense`、`Airstrike_Maintain`）；全库 15,863 个 Everything 子节点全唯一 |
| 填充分布 | GenerationType 19/19；ProdProperties 16；PoolModelList 14；NumberOfMacro 16；TargetSelection 16；PoolType 2 |
| 形态分区 | **14** 个 PoolModelList 模式（GT 1:13 + 7:1）；**2** 个 PoolType 教程模式（121176=81、121180=82，均 Tuto_5）；**3** 个只写 GenerationType 的 Maintain 裸对象（120578、121002=GT8；120656=GT4）。PoolModelList 与 PoolType **严格互斥** |
| 出边 | `PoolModelList` → **20** 条 ObjectReference → **9** 个 `TPoolModel`（class index 346）→ **10** 种 tuple；18 个 TPoolElement；其余 5 个非引用属性；没有直接引用 TPoolElement/单位/字符串 |
| 入边 | **246** 个 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 槽位 → **19/19** 个 AirStrike 对象、**112** 个不同生成器（152 个里的 73.7%）、**188** 个去重 (generator,AirStrike) 对；含 AirStrike 的策略 **35/41**（Origine 门控可达 34/41） |
| 可达（Origine 门控假设） | 112 个含空袭的生成器：97 在 `generators_used`、89 可达、15 不在任何策略图、23 不可达；19/19 个对象都至少被 1 槽引用，但 120682 的可达策略数=0 |
| T-34 | 闭包 **295** 对象 / 107 类，**AirStrike=0**、任何 `TMacroActionDescriptor_*`=0、generator=0；`data/editor/project.json` 0 命中 |
| EXE | `WarGame3.exe`（= `data/orig/WarGame3.exe.orig`）30,103,040 B，SHA-256 `FE70…ECDE`；RTTI 有 TMacroAction_AirStrike / TTreeGenerator_GroupAerialStrike / TTreeGenerator_AerialStrike / TActionIA_MultipleAerialStrike；基类注册 0x10742b0，AirStrike 仅新增 TargetSelection +0x48（0x1074120）；类名块旁有 “Pas d'aeroport” 串 |
| 数据指纹 | `everything.ndfbin` 1,578,004 B；SHA-256 `6b829a65…9dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR |

**最容易记错的数**：**19** 个对象；**19/19** 被 GeneratorList 引用（没有闲置）；**246** 个槽位（不是对象数）；**112** 个生成器；**188** 个 (generator,AirStrike) 去重对；**35/41** 个策略含 AirStrike（门控假设下 34/41）；**20** 条 PoolModelList 引用；**9** 个池；**10** 种池 tuple；**14/2/3** 三种形态；**6** 个声明属性；**16** 种完整属性签名（3 对完全相同）。

## 2. 它做什么（机制 + 证据链）

```text
TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition.Origine|Destination
   └─ TSequenceGeneratorDescriptor_Wargame (152 个) .GeneratorList (1,054 项；AirStrike 246 项 / 112 个生成器)
        └─ TMacroActionDescriptor_AirStrike (19; 19/19 被引用; 35/41 策略有)
             ├─ PoolModelList (14 对象 / 20 条) → TPoolModel (9 池) → ModelList → TPoolElement (18)
             │      TypePriority → TEnumUnitTypeForPool（AirSup/MultFigh/Interceptor/AntishipAircraft/SEAD/Bomber/AGM）
             ├─ PoolType (2 对象; 81/82) —— Tuto_5 预置池码，没有 PoolModelList
             └─ 裸 Maintain 标记 (3 对象; 120578/121002=GT8, 120656=GT4; 只有 GenerationType)
```

TMacroActionDescriptor_AirStrike 属于战略 AI（IAStrat）的 10 个 TMacroActionDescriptor_* 子类之一（全族 193 个对象；AirStrike 19 个，按实例数 4/10 宏类、112/375 类）。数据链与 Attack/Capture 相同：TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition 选定 TSequenceGeneratorDescriptor_Wargame（152 个）→ 其 GeneratorList 的 246 个槽位（1,054 项里占 23.3%，第 2 多：Capture 266 > AirStrike 246 > Attack 160；112/152 个生成器、188 个去重 (generator,AirStrike) 对；19/19 个对象全部被引用；35/41 个策略含至少 1 个 AirStrike，若 Origine 门控假设成立则 34/41 可达）→ TMacroActionDescriptor_AirStrike。它用 PoolModelList 选机：14 个对象、20 条 ObjectReference → 9 个 TPoolModel → 10 种 tuple；9 个池全部是 2 个 TPoolElement 的飞机池（TypePriority 只有 AirSup/MultFigh/Interceptor/AntishipAircraft/SEAD/Bomber/AGM；Price 75–175，Nb 1–2，ΣPrice×Nb 225–455），所以它要的是 AI 的航空兵架次（air sortie）而非地面攻/占兵。另有 2 个 Tuto_5 对象用 PoolType 81/82（无 PoolModelList），以及 3 个只写 GenerationType 的 Maintain 裸对象（120578、121002=GT8；120656=GT4）。约束字段只有 ProdProperties（有值 16/16 都是 [1]）、NumberOfMacro（有值 16/16 都是 1）与 TargetSelection（2:10、1:6；与 Attack/Test 共享）；它没有任何专属声明属性，也没有 Attack 的 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever。T-34 闭包 295 对象 / 107 类里 0 命中本类。EXE 侧 RTTI 有 TMacroAction_AirStrike、TTreeGenerator_GroupAerialStrike、TTreeGenerator_AerialStrike、TActionIA_MultipleAerialStrike，AirStrike 类名块旁只有 TargetSelection 与法语串 “Pas d'aeroport”（无机场）；两处代码在谓词返回 false 时输出该串并返回失败，形似“无机场→不可空袭”的前置检查（未实测）。

- **不是单位模块**：没有 `ControllerName` / `InitStage` / `Selection` / `Default` / `_ShortDatabaseName` / 字符串；`Unit_T34_85M #19914` 的 ObjectReference BFS 闭包（295 对象 / 107 类）里没有本类，`data/editor/project.json` 也 0 命中。它只能在 `GeneratorList` 里被找到；/unit 的单位页点不到它。
- **数据链（已核实）**：`TSequenceGeneratorDescriptor_Wargame.GeneratorList` → `TMacroActionDescriptor_AirStrike` → `PoolModelList` → `TPoolModel` → `ModelList` → `TPoolElement`（另有 2 个对象走 `PoolType` 分支）。SD44 官方手册的 AI 节说：TSequenceGeneratorDescriptor 描述 AI 激活期间的 priorities；MacroAction 行为描述符位于 `GameData/Gameplay/Skirmish/SkirmishMacros`；每个 action 所需单位由 `TPoolModel` 描述、可自由修改。
- **上游证据**：`TSequenceGeneratorDescriptor_Wargame` 的 1,054 个 GeneratorList 项里，AirStrike 246 项（23.3%，第 2 多：Capture 266 > AirStrike 246 > Attack 160）；112/152 个生成器至少含 1 项；19/19 个对象全被用；188 个去重对。含 AirStrike 策略 35/41（34/41 门控可达）；唯一门控下掉出的是 121070（含空袭的生成器全部不在 reachable）。
- **下游证据（飞机池）**：9 个池都只被 AirStrike 宏引用，每池 2 个 TPoolElement、共 18 个；元素的 TypePriority 全部是飞机类别：MultFigh 18、SEAD 10、Bomber 10、AGM 10、AirSup 8、Interceptor 8、AntishipAircraft 8；Price 75–175、Nb 1–2、ΣPrice×Nb 225–455。也就是说它选择的是“AI 该出哪些飞机/架次”，不是地面攻占兵。TPoolModel.PoolType 全缺省（不是海上池）。
- **EXE 侧（字符串/RTTI 层，不是函数级数据流）**：RTTI 有 `TMacroActionDescriptor_AirStrike`、`TMacroAction_AirStrike`、`TTreeGenerator_GroupAerialStrike`、`TTreeGenerator_AerialStrike`、`TActionIA_MultipleAerialStrike`；AirStrike 类名块旁只有属性名 `TargetSelection` 与法语串 “Pas d'aeroport”（无机场）；该串在两处函数里于谓词 0x1030ca0 返回 false 后输出，并 `xor al,al` 返回失败。类工厂 0x1066fb0 把 +0x48 初始化为 0（即 TargetSelection）。
- **社区**：SD44 官方 Modding Manual 的 AI 节（官方、同厂、间接）；Steam「Adjusted Battle AI」只解释 LaunchASAP_RatioMin，而 AirStrike 没有该字段，只能作一般机制旁证。WGRD-Mod-Toolkit 的 units.md/decks.md、rd_mod 的 26 篇文档、wgrd-cons-tools README、精确词 web_search 都没有 AirStrike 字段级说明（详见来源）。

## 3. 六个声明属性

### 3.1 一览表

| 属性 | prop_id | 类型（RTTI 枚举） | used/19 | fill | 值分布 |
|---|---:|---|---:|---:|---|
| `GenerationType` | 1875 | Int32（enum TMacroActionGenerationType） | 19 | 1.000 | 1×15、7×1、8×2、4×1 |
| `ProdProperties` | 1876 | List<TProdProperty（enum）> | 16 | 0.842 | [1]×16、(absent)×3 |
| `NumberOfMacro` | 1878 | Int32 | 16 | 0.842 | 1×16、(absent)×3 |
| `TargetSelection` | 1879 | Int32（enum TTargetSelectionType） | 16 | 0.842 | 2×10、1×6、(absent)×3 |
| `PoolModelList` | 1877 | List<ObjectReference→TPoolModel> | 14 | 0.737 | List[1]×12、List[4]×2、(absent)×5 |
| `PoolType` | 1919 | UInt32 | 2 | 0.105 | 81×1、82×1、(absent)×17 |

> 注：只有 `GenerationType` 是 19/19 必填；其余字段都可省略。Bool 原版只在 True 时写出（AirStrike 没有 Bool 字段）。全部 6 个字段都与兄弟类共享，AirStrike 没有专属字段。

### 3.2 `GenerationType` — Int32（enum TMacroActionGenerationType）

- prop_id **1875** · NDF 类型 `Int32 (0x02)` · 填充 **19/19**（fill 1.000）
- 分布：`1×15、7×1、8×2、4×1`
- **含义**：生成模式枚举（EXE RTTI 证实类型名 TMacroActionGenerationType）。决定这条 AirStrike 宏按哪种方式被生成/维持。AirStrike 只出现 1/4/7/8：1=常规空袭（15 个）；8=Airstrike_Maintain（120578）与 Airstrike_Maintain_DEF（121002）（2 个裸对象）；4=Airstrike_Maintain_EvenNotLaunched（120656 裸对象）；7=Strike_neutre（120584，唯一的 GT7，31 槽/12 策略，不是教程）。4/8 与 *Maintain* 导名严格对应，是最硬的语义旁证；1/7 的精确成员名/语义未证。
- **典型**：1:15、8:2（120578、121002）、4:1（120656）、7:1（120584）；fill 19/19，唯一必填字段。
- **改法/坑**：常规新建保留 donor 的 1；只有复刻 Maintain 占位对象才用 8（已发动维持）/4（未发动也维持）。AirStrike 从未出现 2/3/5/6/9。不要因为 120584 是 GT7 就把它当教程对象（它服务 12 个策略、16 个生成器）。改 GT 前先克隆（120578 被 84 个槽引用）。

### 3.3 `ProdProperties` — List<TProdProperty（enum）>

- prop_id **1876** · NDF 类型 `List (0x11) of Int32 enum values` · 填充 **16/19**（fill 0.842）
- 分布：`[1]×16、(absent)×3`
- **含义**：生产属性枚举值数组（RTTI 为 evector<W4Type@TProdProperty>），不是对象引用。AirStrike 有值的 16 个一律 [1]，从不出现 Attack 的主流 [2,4,6,8]。[1] 也见于 Deploy 13/13、Capture 25/50、Defense 1/22、Attack 2/43。枚举成员 1 的名字与作用没有文档/字符串。
- **典型**：[1]:16；缺省 3（120578、120656、121002 三个裸 Maintain）。
- **改法/坑**：保持 [1]；不要从 Attack 抄 [2,4,6,8]，也不要加 7（7 只在 Test 的 [1,7]）。它是内联 Int32 枚举列表，不是 ObjectReference。缺 PP 只出现在裸 Maintain 上，普通对象不要删。

### 3.4 `NumberOfMacro` — Int32

- prop_id **1878** · NDF 类型 `Int32 (0x02)` · 填充 **16/19**（fill 0.842）
- 分布：`1×16、(absent)×3`
- **含义**：宏动作数量（直译）：该描述符要生成/保留的空袭宏份数（推断）。AirStrike 有值的 16 个全部=1，没有 Attack（唯一 2 在 121174）/Capture（1–3）那样的 2/3。它与 GeneratorList 里同一宏重复出现几次是两件事：120340 里 120346 出现 2 次，NM 仍=1。
- **典型**：1:16；缺省 3（裸 Maintain）。
- **改法/坑**：新对象写 1。删掉字段是否等同 1、2/3 会不会生成两份空袭都未测（AST-T6）。改前克隆。

### 3.5 `TargetSelection` — Int32（enum TTargetSelectionType）

- prop_id **1879** · NDF 类型 `Int32 (0x02)` · 填充 **16/19**（fill 0.842）
- 分布：`2×10、1×6、(absent)×3`
- **含义**：目标选择类型（EXE RTTI 证实 TTargetSelectionType；与 Attack、Test 共享同名字段）。全库该枚举只观测到 1 和 2。AirStrike 中 TS=2 的 10 个有 9 个名字带 attaque/Attaque（唯一例外 121176 Strike_defense_Tuto_5）；TS=1 的 6 个全是 defense/neutre 命名（120509、120584、120608、120632、120675、120682）。强相关：2≈进攻性目标、1≈防守/中立目标，但枚举成员名/精确目标规则未知。
- **典型**：2:10（120346、120597、120606、120613、120616、120631、120670、120679、121176、121180）；1:6（120509、120584、120608、120632、120675、120682）；缺省 3 个裸 Maintain。
- **改法/坑**：按角色选 donor：Strike_attaque*→2、Strike_defense*/Strike_neutre→1（121176 教程例外写 2）。EXE 的 AirStrike 工厂 0x1066fb0 把 +0x48 的 TargetSelection 初始化为 0，所以缺省的 3 个裸对象运行时可能是 0 而不是 2——别假定“没写=2”。它是 Int32 枚举，不是对象引用，别填目标/单位 id。

### 3.6 `PoolModelList` — List<ObjectReference→TPoolModel>

- prop_id **1877** · NDF 类型 `List (0x11) of ObjectReference (0xBBBBBBBB；target class index 346)` · 填充 **14/19**（fill 0.737）
- 分布：`List[1]×12、List[4]×2、(absent)×5`
- **含义**：空袭兵种池列表（有序）：14/19 有值，共 20 条 ObjectReference → 9 个不同 TPoolModel → 10 种 tuple。12 个对象 1 项；120670 Strike_Mixte_Attaque 与 120675 Strike_Mixte_Defense 各 4 项，均为 [120722 Neutral,120653 Def,120592 ATK,120907 Marine]。9 个池全部只有 2 个 TPoolElement（共 18 个元素），Price 75–175、Nb 1（16）或 2（2）、ΣPrice×Nb 225–455；全部元素的 TypePriority 都是飞机类别：MultFigh 18、SEAD 10、Bomber 10、AGM 10、AirSup 8、Interceptor 8、AntishipAircraft 8。因此它是“AI 该出哪些飞机去空袭”的机池，不是地面进攻兵池。
- **典型**：List[1]:12、List[4]:2（120670/120675）、缺省 5（3 裸 Maintain + 2 PoolType）。9 个池全部只被 AirStrike 宏引用（macro_classes 仅 AirStrike），全部 generator_reachable=True；PoolType 字段全缺省（不是海上）。
- **改法/坑**：每项必须是 (target id, class index 346) 的 ObjectReference。先克隆 TPoolModel（改元素再克隆 TPoolElement）再改：120653 被 4 个宏（120509/120608/120670/120675）引用、120907 被 4 个、120592/120722 各 3 个、120822 2 个。不要把地面池（如 120586.. 的 ATK01..05）塞进来——TypePriority 不匹配，未测是忽略还是报错（AST-T2）。不要与 PoolType 同写。

### 3.7 `PoolType` — UInt32

- prop_id **1919** · NDF 类型 `UInt32 (0x03)` · 填充 **2/19**（fill 0.105）
- 分布：`81×1、82×1、(absent)×17`
- **含义**：池类型/教程预设池码：仅 121176 Strike_defense_Tuto_5=81、121180 Strike_attaque_Tuto_5=82，两者都是 Tuto_5 教程策略 121185 的生成器 121182 的 1 槽项；都没有 PoolModelList。各宏类的 PoolType 不是同一张表：Attack/Defense 11–13、Capture 31–34、Supply 61、Deploy 1、AirStrike 81–82；TPoolModel.PoolType 的 2（海上）是另一个类的字段，与此无关。81/82 指向哪张预设表在 NDF 里查无定义（AST-T7）。
- **典型**：81:1（121176）、82:1（121180）；缺省 17。
- **改法/坑**：只在复刻 Tuto_5 时照抄；普通遭遇战/新策略用 PoolModelList。PoolType 与 PoolModelList 在 19 个对象中从未共存。别把 TPoolModel 的 PoolType=2 填到这里；别把 81/82 填到 TPoolModel。

## 4. 19 个实例

### 4.1 id / 顶层 / EXPR 导出名

| id | EXPR 导出名（`$/GFX/Everything/…`） | 形态 |
|---|---|---|
| 120346 | `Strike_attaque` | PoolModelList |
| 120509 | `Strike_defense` | PoolModelList |
| 120578 | `Airstrike_Maintain` | 裸 Maintain |
| 120584 | `Strike_neutre` | PoolModelList |
| 120597 | `Strike_attaque_BvD` | PoolModelList |
| 120606 | `Strike_attaque_T_BvD` | PoolModelList |
| 120608 | `Strike_defense_T_BvD` | PoolModelList |
| 120613 | `Strike_attaque_marine_CN` | PoolModelList |
| 120616 | `Strike_attaque_marine_2KW` | PoolModelList |
| 120631 | `Strike_attaque_terrestre_2KW` | PoolModelList |
| 120632 | `Strike_defense_terrestre_2KW` | PoolModelList |
| 120656 | `Airstrike_Maintain_EvenNotLaunched` | 裸 Maintain |
| 120670 | `Strike_Mixte_Attaque` | PoolModelList |
| 120675 | `Strike_Mixte_Defense` | PoolModelList |
| 120679 | `Strike_Marine_Attaque` | PoolModelList |
| 120682 | `Strike_Marine_Defense` | PoolModelList |
| 121002 | `Airstrike_Maintain_DEF` | 裸 Maintain |
| 121176 | `Strike_defense_Tuto_5` | PoolType |
| 121180 | `Strike_attaque_Tuto_5` | PoolType |

### 4.2 三种形态

| 形态 | 对象 | ids | GenerationType | 说明 |
|---|---:|---|---|---|
| PoolModelList 模式 | 14 | `120346`, `120509`, `120584`, `120597`, `120606`, `120608`, `120613`, `120616`, `120631`, `120632`, `120670`, `120675`, `120679`, `120682` | 1:13、7:1（120584） | 池列表长度 1:12、4:2；全无 PoolType |
| PoolType 模式 | 2 | `121176`, `121180` | 均 1 | 81/82；全无 PoolModelList；只在 Tuto_5 策略 121185 的生成器 121182 |
| 裸 Maintain | 3 | `120578`, `120656`, `121002` | 8:2（120578、121002）、4:1（120656） | 只有 GenerationType；120578=Airstrike_Maintain、121002=Airstrike_Maintain_DEF、120656=Airstrike_Maintain_EvenNotLaunched |

> 14+2+3=19，无交集；PoolModelList 与 PoolType 在 19 个对象中严格互斥。

### 4.3 全表（19 行；槽/生/策/可达 = 入边槽位 / 不同生成器 / 不同策略 / 门控下可达策略）

| id | EXPR | 形态 | GT | PP | TS | NM | 池 | 槽 | 生 | 策 | 可达 |
|---|---|---|---:|---|---:|---:|---|---:|---:|---:|---:|
| 120578 | `Airstrike_Maintain` | 裸 | 8 | — | — | — | — | 84 | 84 | 29 | 29 |
| 120346 | `Strike_attaque` | PML | 1 | [1] | 2 | 1 | [120592] | 66 | 39 | 22 | 21 |
| 120509 | `Strike_defense` | PML | 1 | [1] | 1 | 1 | [120653] | 37 | 21 | 18 | 18 |
| 120584 | `Strike_neutre` | PML | 7 | [1] | 1 | 1 | [120722] | 31 | 16 | 12 | 12 |
| 120606 | `Strike_attaque_T_BvD` | PML | 1 | [1] | 2 | 1 | [120801] | 3 | 3 | 2 | 2 |
| 120656 | `Airstrike_Maintain_EvenNotLaunched` | 裸 | 4 | — | — | — | — | 3 | 3 | 1 | 1 |
| 120675 | `Strike_Mixte_Defense` | PML | 1 | [1] | 1 | 1 | [120722, 120653, 120592, 120907] | 3 | 3 | 1 | 1 |
| 120682 | `Strike_Marine_Defense` | PML | 1 | [1] | 1 | 1 | [120907] | 3 | 3 | 1 | 0 |
| 121002 | `Airstrike_Maintain_DEF` | 裸 | 8 | — | — | — | — | 3 | 3 | 1 | 1 |
| 120597 | `Strike_attaque_BvD` | PML | 1 | [1] | 2 | 1 | [120784] | 2 | 2 | 1 | 1 |
| 120613 | `Strike_attaque_marine_CN` | PML | 1 | [1] | 2 | 1 | [120822] | 2 | 2 | 1 | 1 |
| 120616 | `Strike_attaque_marine_2KW` | PML | 1 | [1] | 2 | 1 | [120822] | 2 | 2 | 1 | 1 |
| 120608 | `Strike_defense_T_BvD` | PML | 1 | [1] | 1 | 1 | [120653] | 1 | 1 | 1 | 1 |
| 120631 | `Strike_attaque_terrestre_2KW` | PML | 1 | [1] | 2 | 1 | [120875] | 1 | 1 | 2 | 2 |
| 120632 | `Strike_defense_terrestre_2KW` | PML | 1 | [1] | 1 | 1 | [120876] | 1 | 1 | 2 | 2 |
| 120670 | `Strike_Mixte_Attaque` | PML | 1 | [1] | 2 | 1 | [120722, 120653, 120592, 120907] | 1 | 1 | 2 | 2 |
| 120679 | `Strike_Marine_Attaque` | PML | 1 | [1] | 2 | 1 | [120907] | 1 | 1 | 2 | 2 |
| 121176 | `Strike_defense_Tuto_5` | PT | 1 | [1] | 2 | 1 | PoolType=81 | 1 | 1 | 1 | 1 |
| 121180 | `Strike_attaque_Tuto_5` | PT | 1 | [1] | 2 | 1 | PoolType=82 | 1 | 1 | 1 | 1 |

### 4.4 池 tuple（10 种；20 条引用 / 9 个池 / 18 个 TPoolElement）

| # | tuple | 池名 | 宏（TS） | 元素 | ΣPrice×Nb |
|---|---|---|---|---:|---:|
| 1 | `120653` | PoolModel_DefAirstrike | 120509 Strike_defense (TS1)、120608 Strike_defense_T_BvD (TS1) | 2 | 265 |
| 2 | `120722, 120653, 120592, 120907` | PoolModel_NeutralAirstrike + PoolModel_DefAirstrike + PoolModel_ATKAirstrike + PoolModel_Airstrike_Marine_Skirmish | 120670 Strike_Mixte_Attaque (TS2)、120675 Strike_Mixte_Defense (TS1) | 8 | 1235 |
| 3 | `120822` | PoolModel_AirStrikeATK_M_CN1 | 120613 Strike_attaque_marine_CN (TS2)、120616 Strike_attaque_marine_2KW (TS2) | 2 | 455 |
| 4 | `120907` | PoolModel_Airstrike_Marine_Skirmish | 120679 Strike_Marine_Attaque (TS2)、120682 Strike_Marine_Defense (TS1) | 2 | 455 |
| 5 | `120592` | PoolModel_ATKAirstrike | 120346 Strike_attaque (TS2) | 2 | 225 |
| 6 | `120722` | PoolModel_NeutralAirstrike | 120584 Strike_neutre (TS1) | 2 | 290 |
| 7 | `120784` | PoolModel_ATKAirstrike_M_BvD | 120597 Strike_attaque_BvD (TS2) | 2 | 225 |
| 8 | `120801` | PoolModel_ATKAirstrike_T_BvD | 120606 Strike_attaque_T_BvD (TS2) | 2 | 225 |
| 9 | `120875` | PoolModel_ATKAirstrike_T_2KW | 120631 Strike_attaque_terrestre_2KW (TS2) | 2 | 270 |
| 10 | `120876` | PoolModel_AirStrikeDef_T_2KW | 120632 Strike_defense_terrestre_2KW (TS1) | 2 | 235 |

**池明细**（元素格式：`id [Req] P价格 Nb数量 TypePriority名`）

| 池 | 名称 | TPoolElement | Σ | 被哪些 AirStrike 宏引用 |
|---|---|---|---:|---|
| 120592 | PoolModel_ATKAirstrike | 120763 P110 Nb1 AirSup/MultFigh/Interceptor<br>120764 P115 Nb1 AntishipAircraft/SEAD/Bomber/MultFigh/AGM | 225 | 120346, 120670, 120675 |
| 120653 | PoolModel_DefAirstrike | 120887 P90 Nb1 AntishipAircraft/SEAD/Bomber/MultFigh/AGM<br>120888 P175 Nb1 AirSup/MultFigh/Interceptor | 265 | 120509, 120608, 120670, 120675 |
| 120722 | PoolModel_NeutralAirstrike | 120914 (Req) P115 Nb1 AntishipAircraft/SEAD/Bomber/MultFigh/AGM<br>120915 P175 Nb1 AirSup/MultFigh/Interceptor | 290 | 120584, 120670, 120675 |
| 120784 | PoolModel_ATKAirstrike_M_BvD | 120916 P110 Nb1 AntishipAircraft/SEAD/Bomber/MultFigh/AGM<br>120917 P115 Nb1 Bomber/MultFigh/AGM/SEAD/AntishipAircraft | 225 | 120597 |
| 120801 | PoolModel_ATKAirstrike_T_BvD | 120923 P110 Nb1 AirSup/MultFigh/Interceptor<br>120924 P115 Nb1 Bomber/MultFigh/AGM/SEAD/AntishipAircraft | 225 | 120606 |
| 120822 | PoolModel_AirStrikeATK_M_CN1 | 120951 P150 Nb2 AntishipAircraft/SEAD/Bomber/MultFigh/AGM<br>120952 P155 Nb1 Interceptor/AirSup/MultFigh | 455 | 120613, 120616 |
| 120875 | PoolModel_ATKAirstrike_T_2KW | 120957 P150 Nb1 AirSup/Interceptor/MultFigh<br>120958 P120 Nb1 Bomber/MultFigh/AGM/SEAD | 270 | 120631 |
| 120876 | PoolModel_AirStrikeDef_T_2KW | 120959 P75 Nb1 AirSup/Interceptor/MultFigh<br>120960 P160 Nb1 AGM/Bomber/MultFigh/SEAD | 235 | 120632 |
| 120907 | PoolModel_Airstrike_Marine_Skirmish | 120965 (Req) P140 Nb2 AntishipAircraft/SEAD/Bomber/MultFigh/AGM<br>120966 P175 Nb1 AirSup/MultFigh/Interceptor | 455 | 120670, 120675, 120679, 120682 |

**合计**：18 个元素、Price 75–175（mean 130.8）、Nb {1:16, 2:2}、ΣPrice×Nb 225–455；TypePriority 计数 AirSup 8、MultFigh 18、Interceptor 8、AntishipAircraft 8、SEAD 10、Bomber 10、AGM 10；Required=True 只在 120722 的 120914 与 120907 的 120965（两者 Nb=2）。

### 4.5 共享与可达

- **19/19 全被引用**（与 Attack 有 8 个闲置不同）：120578 84 槽/84 生成器/29 策略；120346 66/39/22（可达 21）；120509 37/21/18；120584 31/16/12；120606、120656、120675、120682、121002 各 3；120597、120613、120616 各 2；120608、120631、120632、120670、120679、121176、121180 各 1。
- **生成器占用**：出现次数 {1:38, 2:18, 3:54, 5:2}；每生成器的不同 AirStrike 对象数 {1:38, 2:72, 3:2}；最多的是 120349 与 120391（各 5 槽，120346×4 + 120578）。54 个 3 槽生成器中 49 个是 1 个 Maintain（120578 或 121002）+ 2 个相同 Strike；5 个例外（120492、121020、121021、121022、121056）。
- **策略**：35/41 含 AirStrike（name 计数：AI Attack 10、AI Defense Progressive 9、AI Defense Ultime 3、AI Rush 3、AI alamo 3、AI Defense 1、Neutral AI 1、Turtle AI 1，另 4 个无名：119951、121068、121070、121185）；不含的 6 个：120254（无名）、121101（AI Defense）、121130（AI Tuto 1）、121143（AI Tuto 2）、121155（AI Tuto 3）、121169（无名）。Origine 门控假设下可达 34/41（121070 掉出）。
- **不可达名单**：不在策略图（15）：`121072, 121073, 121078, 121079, 121085, 121086, 121092, 121093, 121109, 121112, 121113, 121280, 121281, 121282, 121305`；used 但不可达（8）：`120349, 120351, 120353, 120381, 120421, 120547, 120549, 120561`。120682 的 3 个生成器（120561、121281、121282）没有可达策略。
- **生成器可达性**：112 个含 AirStrike 的生成器中，97 个出现在某策略 `generators_used`，89 个出现在 `reachable_generators`；15 个不在任何策略图、8 个 used 但不可达。每个策略的 generators_used/reachable 见 TSequenceGeneratorDescriptor_Wargame 深档。共享池：120653 被 4 宏、120907 被 4、120592 被 3、120722 被 3、120822 被 2、其余各 1。

### 4.6 典型样本

| 角色 | id | EXPR | 依据 |
|---|---|---|---|
| 主攻模板（最高频非 Maintain） | 120346 | `Strike_attaque` | 66 槽 / 39 生成器 / 22 策略（21 可达）；GT1、PP[1]、TS2、NM1、PML[120592 PoolModel_ATKAirstrike]；池 2 元素：120763(P110, AirSup/Interceptor/MultFigh) + 120764(P115, AntishipAircraft/SEAD/Bomber/MultFigh/AGM)，Σ=225。 |
| 主防模板 | 120509 | `Strike_defense` | 37 槽 / 21 生成器 / 18 策略；GT1、PP[1]、TS1、NM1、PML[120653 PoolModel_DefAirstrike]；与 120578 在 120335 等生成器连用。 |
| Maintain 裸对象（全类最广） | 120578 | `Airstrike_Maintain` | 84 槽 / 84 生成器 / 29 策略；只有 GenerationType=8，无池无数值。通常紧跟 Strike_X 前（“维持空袭→空袭”）。 |
| Strike_neutre（唯一 GT7） | 120584 | `Strike_neutre` | 31 槽 / 16 生成器 / 12 策略；GT7、PP[1]、TS1、NM1、PML[120722 PoolModel_NeutralAirstrike]。不是教程对象。 |
| Maintain_EvenNotLaunched 裸对象 | 120656 | `Airstrike_Maintain_EvenNotLaunched` | 3 槽 / 3 生成器 / 1 策略（119950，AI Defense Progressive）；只有 GenerationType=4。 |
| Maintain_DEF 裸对象 | 121002 | `Airstrike_Maintain_DEF` | 3 槽 / 3 生成器 / 1 策略（121036 AI Defense）；只有 GenerationType=8；与 120578 属性完全相同。 |
| 唯一 4 池混编（攻击 TS2） | 120670 | `Strike_Mixte_Attaque` | 1 槽 / 1 生成器 120543 / 2 策略；GT1 PP[1] TS2 NM1 PML[120722,120653,120592,120907]；和 120675 属性全同（仅 EXPR 名与 TS 不同）。 |
| 唯一 4 池混编（防御 TS1） | 120675 | `Strike_Mixte_Defense` | 3 槽 / 3 生成器（120548、120549、121305）/ 1 策略 119952（仅 1 可达）；同 120670 的 4 池 tuple；TS1。 |
| PoolType 81 教程防御 | 121176 | `Strike_defense_Tuto_5` | GT1 PP[1] TS2 NM1 PoolType=81；无 PML；1 槽（生成器 121182）、1 策略（121185）；Tuto_5。 |
| PoolType 82 教程攻击 | 121180 | `Strike_attaque_Tuto_5` | GT1 PP[1] TS2 NM1 PoolType=82；无 PML；1 槽（生成器 121182）、1 策略（121185）；Tuto_5。 |
| 2KW 地面对（TS2 vs TS1） | 120631 | `Strike_attaque_terrestre_2KW` | 120631=TS2 与 120632=TS1 都只有 1 槽、同一生成器 120492、2 策略（119946/119947）；池分别 120875/120876；是同一模板的攻/防变体。 |
| BvD 攻/防对（其中一个与 120509 属性完全相同） | 120606 | `Strike_attaque_T_BvD` | 120606=3 槽/3 生成器/2 策略；120608 Strike_defense_T_BvD=1/1/1，属性与 120509 完全相同。 |
| 共享同一池、属性完全相同的两个对象 | 120616 | `Strike_attaque_marine_2KW` | 120613 Strike_attaque_marine_CN 与 120616 属性完全相同（GT1 PP[1] TS2 NM1 PML[120822]）；分别服务策略 119944 与 119945。 |
| Origine 门控下 0 可达的异常对象 | 120682 | `Strike_Marine_Defense` | 3 槽 / 3 生成器（120561 只在 generators_used 不在 reachable；121281/121282 不在策略图）/ 1 个策略（119954）；可达策略 0。说明不是所有被引用的空袭都会实际执行（若门控假设成立）。 |

### 4.7 完整属性签名（19 个对象 → 16 种；3 对完全相同）

| n | ids | 完整属性 |
|---:|---|---|
| 2 | 120509, 120608 | GT1 PP[1] TS1 NM1 PML[120653] |
| 2 | 120578, 121002 | GT8 |
| 2 | 120613, 120616 | GT1 PP[1] TS2 NM1 PML[120822] |
| 1 | 120346 | GT1 PP[1] TS2 NM1 PML[120592] |
| 1 | 120584 | GT7 PP[1] TS1 NM1 PML[120722] |
| 1 | 120597 | GT1 PP[1] TS2 NM1 PML[120784] |
| 1 | 120606 | GT1 PP[1] TS2 NM1 PML[120801] |
| 1 | 120631 | GT1 PP[1] TS2 NM1 PML[120875] |
| 1 | 120632 | GT1 PP[1] TS1 NM1 PML[120876] |
| 1 | 120656 | GT4 |
| 1 | 120670 | GT1 PP[1] TS2 NM1 PML[120722,120653,120592,120907] |
| 1 | 120675 | GT1 PP[1] TS1 NM1 PML[120722,120653,120592,120907] |
| 1 | 120679 | GT1 PP[1] TS2 NM1 PML[120907] |
| 1 | 120682 | GT1 PP[1] TS1 NM1 PML[120907] |
| 1 | 121176 | GT1 PP[1] TS2 NM1 PT81 |
| 1 | 121180 | GT1 PP[1] TS2 NM1 PT82 |

> 完全相同的 3 对：`[120509,120608]`、`[120578,121002]`、`[120613,120616]`。120670 与 120675 只差 TargetSelection（2 vs 1），其余全同——这是做 TS 干净实验的天然一对（AST-T1）。

## 5. 与 Attack / Capture 等 9 个兄弟类的共性与差异

10 个 TMacroActionDescriptor_* 共 193 个对象：Capture 50、Attack 43、Defense 22、AirStrike 19、Wait 17、Test 14、Deploy 13、Supply 10、Reco 4、Harass 1。AirStrike 的 246 个 GeneratorList 槽位排第 2（前：Capture 266；后：Attack 160）。它在 10 类里声明属性数并列第 5 少（6；与 Supply 并列；少于它的：Wait 2、Test 4、Harass 4、Deploy 5），19/19 对象全被引用（与 Test 一样，而 Attack 35/43、Capture 42/50、Defense 20/22）。

| 类 | 对象 | 声明属性 | 槽 | 被用对象 | PoolModelList | PoolType | GenerationType | TargetSelection | 备注 |
|---|---:|---:|---:|---:|---|---|---|---|---|
| `Capture` | 50 | 10 | 266 | 42 | 33 obj / 55 refs | 31×5, 32×4, 33×4, 34×1 | 1×31, 7×9, 2×7, 8×2, 4×1 | — | 最大类；独有 CaptureType/CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CommandUnitStayStill；PoolType 31–34，全教程/单机 |
| `Attack` | 43 | 10 | 160 | 35 | 29 obj / 107 refs | 12×5, 11×4, 13×3 | 1×37, 7×3, 4×1, 6×1, 8×1 | 2×31, 1×10 | 有 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever；TargetSelection 与 AirStrike/Test 共享；ProdProperties 主流 [2,4,6,8] |
| `Defense` | 22 | 9 | 125 | 20 | 12 obj / 29 refs | 11×2, 12×2, 13×2 | 1×15, 8×3, 5×2, 4×1, 7×1 | — | 有 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever；GT 独有值 5；PoolType 11–13 |
| `AirStrike` | 19 | 6 | 246 | 19 | 14 obj / 20 refs | 81×1, 82×1 | 1×15, 8×2, 4×1, 7×1 | 2×10, 1×6 | 本档；TargetSelection 1/2；ProdProperties 有值全 [1]；3 个裸 Maintain；PoolType 81–82（仅 Tuto_5） |
| `Wait` | 17 | 2 | 70 | 13 | 0 obj / 0 refs | — | 7×15, 1×2 | — | 只有 GenerationType+Duration；无池/生产字段；无 PP/NM/TS |
| `Test` | 14 | 4 | 14 | 14 | 0 obj / 0 refs | — | 3×14 | 2×14 | GT 全 3；ProdProperties 全 [1,7]；TestType；TargetSelection 全 2；无 EXPR 名 |
| `Deploy` | 13 | 5 | 33 | 10 | 10 obj / 15 refs | 1×3 | 7×13 | — | GT 全 7；ProdProperties 全 [1]；PoolType 1（3 对象） |
| `Supply` | 10 | 6 | 132 | 6 | 6 obj / 12 refs | 61×2 | 1×8, 4×2 | — | MaintainForever；ProdProperties 主流 [2,6]；PoolType 61 |
| `Reco` | 4 | 7 | 8 | 4 | 3 obj / 5 refs | — | 9×3, 4×1 | — | GT9 专属；MaxNumberOfReco；MaintainDescriptor；MaintainForever |
| `Harass` | 1 | 4 | 0 | 0 | 1 obj / 6 refs | — | 1×1 | — | 唯一对象 #120995，0 槽引用；唯一 0 使用的宏类 |

**字段共享矩阵**：

- `GenerationType`：全部 10 个宏类（每类一个不同 prop_id；1875 是本类）
- `ProdProperties`：9 个类（除 Wait 外的 Capture/Attack/Deploy/Supply/Defense/AirStrike/Reco/Test/Harass）
- `PoolModelList`：8 个类（Capture/Attack/Deploy/Supply/Defense/AirStrike/Reco/Harass）
- `NumberOfMacro`：8 个类（Capture/Attack/Deploy/Supply/Defense/AirStrike/Reco/Harass；除 Wait/Test）
- `TargetSelection`：3 个类（Attack + AirStrike + Test）
- `PoolType`：6 个宏类（Capture/Attack/Deploy/Supply/Defense/AirStrike）+ TPoolModel（7 个声明）

AirStrike 的 6 个声明属性全部是共享字段：没有任何一个只属于它。它没有的兄弟字段：LaunchASAP_RatioMin/RatioMax/WithdrawalFactor（Attack+Defense）、MaintainForever（Attack+Defense+Supply+Reco）、Capture 的 CaptureType/CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CommandUnitStayStill、Reco 的 MaxNumberOfReco/MaintainDescriptor、Wait 的 Duration、Test 的 TestType。不要把这些字段加进 AirStrike 的 NDF 对象。

- 与 **Attack** 的差异：AirStrike 没有 `LaunchASAP_RatioMin` / `RatioMax` / `WithdrawalFactor` / `MaintainForever`；有 `TargetSelection`（Attack 也有）但 TS 主向相反：Attack 2:31、1:10；AirStrike 2:10、1:6，且 AirStrike 的 1 全部落在 defense/neutre 命名上（Attack 的 1 混有 neutre/defense/attaque_DEF）。Attack 的 PP 主流 [2,4,6,8]；AirStrike 有值全 [1]。Attack 有 8 个闲置对象；AirStrike 19/19 在用。Attack 的槽 160/43 对象=3.72；AirStrike 246/19=12.95，且 120578 一个对象占了 84 槽（Attack 最高 120523 是 34 槽）。
- 与 **Capture** 的差异：Capture 50 个、10 属性、266 槽；独有的 `CaptureType`/`CaptureMinPoolValue`/`ZoneCrossingFactor`/`CaptureFearValue`/`CommandUnitStayStill` 在 AirStrike 中全不存在；Capture 的 PoolType 31–34 vs AirStrike 81–82；Capture 的 PP 主流 [1]（25）与 [1,6]（22），AirStrike 全 [1]；Capture 有 8 个闲置对象。
- 与 **Test**：同有 `TargetSelection`（Test 14 个全 2，无池），Test 的 PP 全 [1,7]、GT 全 3、TestType；AirStrike 的 TS 有 1 与 2。
- 与 **Deploy/Supply**：Deploy GT 全 7、13 个、PoolType 1；Supply 132 槽（6 个对象在用）、MaintainForever 6、PP [2,6]、PoolType 61。二者都没有 TargetSelection。AirStrike 的 6 个字段一个不独有；它的“家族特征”是：只用飞机池（18 元素全是航空类别）+ PoolType 81/82 + 3 个裸 Maintain + 120578 超高频。

## 6. 怎么用 / 怎么改

① 定位：按 class index 342 或类名 TMacroActionDescriptor_AirStrike 过滤；19 个 id 120346–121180（跨 835 个 id 只有 19 个对象、816 个缺口，切勿按 id 区间遍历）。没有 ClassNameForDebug/_ShortDatabaseName/字符串，认对象用唯一 EXPR 导出名 $/GFX/Everything/<name>（19/19，如 120346→Strike_attaque、120509→Strike_defense、120578→Airstrike_Maintain、120584→Strike_neutre、121176→Strike_defense_Tuto_5）。它不是单位模块，不在 /unit 的 T-34 闭包（295 对象）里，data/editor/project.json 也 0 命中；只能在表编辑器或 NDF 脚本里改。

② 先选形态/模板：PoolModelList 模式 14 个——主攻 120346 Strike_attaque（66 槽/39 生成器/22 策略）、主防 120509 Strike_defense（37/21/18）、Maintain 裸对象 120578 Airstrike_Maintain（84/84/29，全类使用最广）与 121002 Airstrike_Maintain_DEF（3/3/1）、中立 120584 Strike_neutre（31/16/12，唯一 GT7）、EvenNotLaunched 120656（3/3/1，GT4）；两对同一 tuple 的对照 120670/120675（TS2/TS1，4 池混编）与 120613/120616（属性完全相同）；BvD 120597/120606/120608，2KW 120631/120632，海军 120679/120682。PoolType 模式 2 个（121176/121180，仅 Tuto_5）；裸 Maintain 3 个。整份字段集从 donor 抄走，不要跨形态拼。

③ 先隔离再改：所有 19 个 AirStrike 对象都被 GeneratorList 至少引用 1 次（没有闲置模板），且共享极重：120578 被 84 个槽/84 个生成器/29 个策略引用，120346 66/39/22，120509 37/21/18，120584 31/16/12。改任何属性前克隆宏对象，并在“克隆的生成器”里把对应项换成克隆体（要隔离策略就一起克隆 TSequenceGeneratorDescriptor_Wargame / TIAGeneralStrategy）。GeneratorList 里的一条 AirStrike 就是一个空袭动作模板。

④ 改池：只改 PoolModelList 的引用（或克隆 TPoolModel/TPoolElement 后改内容）。9 个池都被其它 AirStrike 宏共享（120653×4、120907×4、120592×3、120722×3、120822×2）。池是飞机类别池：TypePriority 的 7 个枚举名（AirSup/MultFigh/Interceptor/AntishipAircraft/SEAD/Bomber/AGM）来自 TEnumUnitTypeForPool；不要塞地面池。改完用 check 校验。

⑤ 保持原版编排：典型生成器是“Airstrike_Maintain → Strike_X → Wait 120583 → Strike_X”，例如 120340=[Capture,Supply,Airstrike_Maintain 120578,Attack 120585,Strike_attaque 120346,Wait 120583,Strike_attaque 120346]；120335=[Defense,Capture,Supply,Defense,120578,Strike_defense 120509,Wait,Strike_defense 120509]。120578 在各生成器里位于槽 0–8（最多 4/3 槽），不固定；不要随手删 Wait、调序或去掉 Maintain；是否会影响次数/间隔未测（AST-T4）。

⑥ 参数：普通新建保持 GenerationType=1、ProdProperties=[1]、NumberOfMacro=1，TargetSelection 按角色 2（attaque）/1（defense/neutre）；只有复刻 Maintain 才用 GT 8/4 并只留 GenerationType；只有复刻 Tuto_5 才用 PoolType 81/82。别从 Attack 搬 RatioMax/LaunchASAP_RatioMin/WithdrawalFactor/MaintainForever（AirStrike 没有这些声明属性）。

## 7. 坑（pitfalls）

1. 不是单位模块：没有 ControllerName / InitStage / Selection / Default / _ShortDatabaseName / ClassNameForDebug / 任何字符串字段；Unit_T34_85M #19914 的 ObjectReference BFS 闭包是 295 对象 / 107 类，AirStrike=0、任何 TMacroActionDescriptor_*=0；data/editor/project.json 0 命中。只能在表编辑器或 NDF 脚本里改，/unit 单位页点不到它。
2. 不是没有名字：19/19 有唯一 EXPR 导出路径 $/GFX/Everything/<name>（全库 15,863 个 Everything 子节点全唯一）；名字是 Strike_attaque、Strike_defense、Strike_neutre、Airstrike_Maintain、Strike_Mixte_Attaque、Strike_defense_Tuto_5 …。不要按 ClassNameForDebug 找（没有）；注意 “Airstrike_Maintain” 的拼写是 Airstrike 而不是 AirStrike。
3. id 不连续：120346–121180 跨度 835 只有 19 个对象（816 个缺口；18 段，只有 120631–120632 连续）。必须按 class index 342 或类名过滤，绝不要按 id 区间列举。
4. 三种形态不是漏填：14 个 PoolModelList 模式（GT1:13 + GT7:1）、2 个 PoolType 教程模式（121176/121180，均 Tuto_5）、3 个只写 GenerationType 的 Maintain 裸对象（120578/121002 GT8、120656 GT4）。PoolModelList 与 PoolType 严格互斥。把裸对象“补全”成普通空袭、或给教程对象补池，都是改语义。
5. 所有 19 个对象都已被引用（没有闲置模板）：120578 84 槽/84 生成器/29 策略、120346 66/39/22、120509 37/21/18、120584 31/16/12。任何原地改动都至少影响 1 个生成器/策略；改前必须克隆宏，最好连生成器/策略一起克隆做隔离。
6. 别把 AirStrike 池当攻击兵池：9 个池全被 AirStrike 独占，每池 2 个 TPoolElement，18 个元素的 TypePriority 100% 是飞机类别（MultFigh 18、SEAD 10、Bomber 10、AGM 10、AirSup 8、Interceptor 8、AntishipAircraft 8）；不是地面 ATK01–05 等兵池。把地面池塞进 PoolModelList 未测（AST-T2）。
7. 池共享：120653 被 4 个宏（120509、120608、120670、120675）引用；120907 被 4 个（120670、120675、120679、120682）；120592 被 3 个（120346、120670、120675）；120722 被 3 个（120584、120670、120675）；120822 被 2 个（120613、120616）。要改 TPoolElement 就先克隆 TPoolModel（元素每个只属于一个池，但共享池会串扰）。
8. 同名字段 PoolType 是两个不同的类：AirStrike.PoolType 只有 81/82（Tuto_5 两个对象）；TPoolModel.PoolType 只有 2（28/84 个海上型池）。别把 2 填进 AirStrike，也别把 81/82 填进 TPoolModel；本类 14 个 PoolModelList 对象全部没有 PoolType，2 个 PoolType 对象全没有池。
9. PoolType 81/82 只在 Tuto_5：121176（Strike_defense_Tuto_5，81）与 121180（Strike_attaque_Tuto_5，82）都只被生成器 121182 / 策略 121185 引 1 次；它们的 NDF 里查不到预设池内容。普通策略用 PoolModelList，不要照抄 81/82。
10. TargetSelection 的缺省不是 2：EXE 的 AirStrike 工厂 0x1066fb0 把 +0x48 置 0，3 个裸 Maintain 没写 TargetSelection，运行时很可能是 0 而不是 2（若加载器不覆写）。别写“空=默认2”。删字段/写 0 的结果未测。
11. TargetSelection 的 1/2 不是“强弱”：TS2 的 10 个有 9 个是 attaque/Attaque 命名，TS1 的 6 个全 defense/neutre；但 121176 Strike_defense_Tuto_5 写的是 2（教程例外），而且成员名/精确目标规则未知。按 donor 角色抄（攻 2、防/中立 1），不要把它当攻击力或优先级数字。
12. ProdProperties 有值 16/16 全是 [1]：不要从 Attack 抄 [2,4,6,8]（AirStrike 从未出现），也不要加 7（7 只在 Test 的 [1,7]）。缺 PP 的 3 个正是裸 Maintain；普通对象不要删。值是内联 Int32 枚举，不是引用。
13. NumberOfMacro 有值 16/16 全是 1：没有 Attack 的 2、Capture 的 2/3。GeneratorList 里同一宏重复出现几次是另一回事（120340 里 120346 出现 2 次，NM 仍 1）。别以为把字段写成 2 就等于“把生成器里的重复项合并”。
14. 没有 AirStrike 自己的字段：6 个声明属性全部与兄弟共享；它没有 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever（这些是 Attack/Defense 的字段），也没有 Capture 的 5 个专属字段。给 AirStrike 对象写这些属性不在它的 schema 里（引擎会不会忽略未知字段未测）；不要拿 Attack 的整份模板。
15. GenerationType=7 不是“教程”证据：AirStrike 的唯一 GT7 是 120584 Strike_neutre（31 槽/16 生成器/12 策略，全是遭遇战）；Attack 里的 GT7 才是教程/无增援。4/8 与 *Maintain* 导名对应很强，但 1/7 含义未知；别按 Attack 的经验推断。
16. 生成器编排不要乱：典型是 Airstrike_Maintain 120578 在 Strike_X 之前，Strike_X 之间夹 Wait 120583（120340：[Capture,Supply,Maintain,Attack,Strike,Wait,Strike]；120335：[Defense,Capture,Supply,Defense,Maintain,Strike_defense,Wait,Strike_defense]）。54/112 个含空袭的生成器恰有 3 个空袭槽：其中 49 个是 1 个 Maintain（120578 或 121002）+ 2 个相同 Strike；5 个例外（120492=[120578,120631,120632]；121020/121021/121022=[121002, 相同 Strike×2]；121056=[120578,120509,120584]）。2 个生成器有 5 个槽（120349、120391，均为 120346×4 + 120578）。删 Wait/调序/去 Maintain 的后果未测（AST-T4）。
17. 可达性别当成全部 246 槽都生效：112 个含空袭的生成器中 97 个在策略图、89 个在 Origine 门控假设下可达；15 个不在任何策略图（121072、121073、121078、121079、121085、121086、121092、121093、121109、121112、121113、121280、121281、121282、121305），8 个 used 但不可达（120349、120351、120353、120381、120421、120547、120549、120561）；120682 的可达策略数为 0。35/41 个策略包含空袭、34/41 门控可达（121070 只在其不可达生成器里）。“在 GeneratorList 里”≠“实战必跑”。
18. “Pas d'aeroport” 可能让空袭失败：EXE 中 AirStrike 类名块旁有该串，两处 xref 在谓词 false 时输出它并返回失败（0x106e42d、0x1070a5d）。推测没有可用的己方机场时 AI 不能空袭 / 该宏不行动；没有实测，别把 AirStrike 放进无机场场景期待它工作（AST-T8）。
19. 13 个名字含 AirStrike 的 TEugBListPBaseClass 包裹对象（125957、125958、125959、125974、125975、125976、125977、125992、125993、125994、126003、126005、126011）不是宏成员：它们只是 Value=[TPoolModel...] 的顶层导出列表（都是 0 入边），2 个（125975/125977→121191/121194）还指向没有任何宏引用的池。改它们不会改宏的 PoolModelList；不要混淆。
20. 只出现 1 与 2 的 TargetSelection、只出现 1 的 ProdProperties、只出现 1 的 NumberOfMacro 都是“样本里观测到的值域”，不是官方枚举全集；不要因为没看到就往里写 0/3 等未验证值（除了裸对象缺省可能为 0 的机制推断）。

## 8. 证据（evidence）

- 数据 fingerprint：data/ndf/everything.ndfbin 1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR 路径。全部本轮只读重算。
- 类身份：TMacroActionDescriptor_AirStrike = classes[342]，19 对象（按实例数 112/375；10 个宏类第 4 大：Capture 50 > Attack 43 > Defense 22 > AirStrike 19）；19/19 TOPO 顶层；6 个声明属性 pid 1875 GenerationType、1876 ProdProperties、1877 PoolModelList、1878 NumberOfMacro、1879 TargetSelection、1919 PoolType；对象里没有第 7 个属性、没有字符串。
- 填充：GenerationType 19/19；ProdProperties 16；PoolModelList 14；NumberOfMacro 16；TargetSelection 16；PoolType 2。与 data/reports/schema_reference.json:28310 的 objects=19 / used 计数完全一致。
- GenerationType 分布 {1:15, 8:2, 4:1, 7:1}；非 1 名单：8→120578 Airstrike_Maintain、121002 Airstrike_Maintain_DEF；4→120656 Airstrike_Maintain_EvenNotLaunched；7→120584 Strike_neutre。4/8 恰是 3 个裸 Maintain 中的 2+1，反过来唯一非裸的 GT≠1 是 120584。
- 形态分区：14 个 PoolModelList 模式（GT 1:13 + 7:1）、2 个 PoolType 模式（均 GT1；121176=81、121180=82）、3 个裸 Maintain（120578 GT8、121002 GT8、120656 GT4）。PoolModelList 与 PoolType 在所有 19 个对象上严格互斥，14+2+3=19。
- 实例：19 个 id 120346–121180（排序 [120346,120509,120578,120584,120597,120606,120608,120613,120616,120631,120632,120656,120670,120675,120679,120682,121002,121176,121180]）；18 段、只有 120631–120632 连续，跨度内缺 816 个 id；19/19 TOPO 顶层、19/19 唯一 EXPR 导出（$/GFX/Everything/<name>）；0 个 ClassNameForDebug/_ShortDatabaseName、0 个字符串型属性。
- 实例名：120346 Strike_attaque、120509 Strike_defense、120578 Airstrike_Maintain、120584 Strike_neutre、120597 Strike_attaque_BvD、120606 Strike_attaque_T_BvD、120608 Strike_defense_T_BvD、120613 Strike_attaque_marine_CN、120616 Strike_attaque_marine_2KW、120631 Strike_attaque_terrestre_2KW、120632 Strike_defense_terrestre_2KW、120656 Airstrike_Maintain_EvenNotLaunched、120670 Strike_Mixte_Attaque、120675 Strike_Mixte_Defense、120679 Strike_Marine_Attaque、120682 Strike_Marine_Defense、121002 Airstrike_Maintain_DEF、121176 Strike_defense_Tuto_5、121180 Strike_attaque_Tuto_5。
- 出边：PoolModelList → 20 条 ObjectReference，全为 TPoolModel（class index 346），9 个不同目标、10 种 tuple；无悬空/class index 不符/重复。14 个有 PML 对象中 12 个长度 1、2 个（120670、120675）长度 4。20 条之外没有任何 ObjectReference（其余 5 字段都是标量/枚举/列表 enum）。
- 9 个池：120592 ATKAirstrike、120653 DefAirstrike、120722 NeutralAirstrike、120784 ATKAirstrike_M_BvD、120801 ATKAirstrike_T_BvD、120822 AirStrikeATK_M_CN1、120875 ATKAirstrike_T_2KW、120876 AirStrikeDef_T_2KW、120907 Airstrike_Marine_Skirmish。每池 2 个 TPoolElement，共 18 个；Price 75–175、Nb {1:16,2:2}、ΣPrice×Nb {225,265,290,225,225,455,270,235,455}；TPoolModel.PoolType 全缺省、macro_classes 全 AirStrike、generator_reachable 全 True。
- 18 个元素的 TypePriority 计数：MultFigh 18、SEAD 10、Bomber 10、AGM 10、AirSup 8、Interceptor 8、AntishipAircraft 8（7 个枚举名来自 TEnumUnitTypeForPool）；Required=True 只在 120722 的 120914 与 120907 的 120965；元素 120951 与 120965 的 Nb=2（其余 16 个 Nb=1）。
- 池共享：TPoolModel.macro_refs 显示 120653 被 4 个（120509、120608、120670、120675）、120907 被 4 个（120670、120675、120679、120682）、120592 被 3 个（120346、120670、120675）、120722 被 3 个（120584、120670、120675）、120822 被 2 个（120613、120616）；120784/120801/120875/120876 各 1 个（120597/120606/120631/120632）。
- 入边：246 条 ObjectReference 全部来自 TSequenceGeneratorDescriptor_Wargame.GeneratorList（全库只有这一种来源）；源 112 个生成器（152 个的 73.7%）、目标 19/19、去重 (generator,AirStrike) 对 188；每生成器出现次数 {1:38,2:18,3:54,5:2}、不同对象数 {1:38,2:72,3:2}。246 / 1,054 个 GeneratorList 项 = 23.3%，类排名第 2（Capture 266 > AirStrike 246 > Attack 160）。
- 生成器 Top：120349 与 120391 各 5；120335、120338、120340、120342 各 3；其余 3 槽生成器 50 个、2 槽 18、1 槽 38。120340 布局 [Capture,Supply,AirStrike_Maintain 120578,Attack 120585,AirStrike 120346,Wait 120583,AirStrike 120346]；120335 布局 [Defense,Capture,Supply,Defense,120578,Strike_defense 120509,Wait,Strike_defense 120509]。
- 可达（Origine 门控假设）：112 个含空袭的生成器中 97 在策略图、89 可达；15 个不在任何策略图（121072、121073、121078、121079、121085、121086、121092、121093、121109、121112、121113、121280、121281、121282、121305）；23 个门控下不可达（上列 15 + 120349、120351、120353、120381、120421、120547、120549、120561）；35/41 个策略的 generators_used 含空袭、34/41 reachable；唯一 used-but-unreachable 策略是 121070；120682 的 3 个生成器（120561、121281、121282）可达策略数 0。
- 策略名：含空袭的 35 个包括 AI Attack 10、AI Defense Progressive 9、AI Defense Ultime 3、AI Rush 3、AI alamo 3、AI Defense 1、Neutral AI 1、Turtle AI 1，另 4 个无名的 119951/121068/121070/121185（121185=Tuto_5）。不含空袭的 6 个：120254（无名）、121101（AI Defense）、121130（AI Tuto 1）、121143（AI Tuto 2）、121155（AI Tuto 3）、121169（无名）。
- 每对象槽数：120578 84（29 策略）、120346 66（22 策略、21 可达）、120509 37（18）、120584 31（12）、120606/120656/120675/120682/121002 各 3、120597/120613/120616 各 2、120608/120631/120632/120670/120679/121176/121180 各 1。19/19 都至少 1 槽（与 Attack 8 个 0 入边不同）。
- 属性签名：19 个对象产生 16 种完整签名；完全相同的 3 对：[120509,120608]（GT1、PP[1]、TS1、NM1、PML[120653]）、[120578,121002]（只有 GT8）、[120613,120616]（GT1、PP[1]、TS2、NM1、PML[120822]）。120670 与 120675 只差 TargetSelection（2 vs 1），其余全同。
- 共享字段：GenerationType 10 个宏类；ProdProperties 9 个类（除 Wait）；PoolModelList 8 个类；NumberOfMacro 8 个类（除 Wait/Test）；TargetSelection 3 个类（Attack/AirStrike/Test）；PoolType 6 个宏类 + TPoolModel。AirStrike 没有任何专属声明字段；缺失的兄弟字段包括 Ratio*/Withdrawal*/MaintainForever/5 个 Capture 专属等。
- EXE：WarGame3.exe（= data/orig/WarGame3.exe.orig，30,103,040 B，SHA-256 fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde）；RTTI 有 TMacroActionDescriptor_AirStrike（re_rtti.txt:12021）、TMacroAction_AirStrike（12022）、TTreeGenerator_GroupAerialStrike（12023）、TTreeGenerator_AerialStrike（12062）、TActionIA_MultipleAerialStrike（11742）、TTargetSelectionType（11908–11909,12100）、TMacroActionGenerationType（11912–11913,12103）、TProdProperty（11914–11917,12104）。
- EXE 注册：0x1046d93 push 0x19f45ac 类名；类工厂 0x1066fb0 分配 0x4c 字节、vtable=0x19f44dc、[esi+0x48]=0；0x1074120 为 [0x2058ccc] 注册 TargetSelection→+0x48（AirStrike 唯一新增字段）；0x10742b0 为基类注册 GenerationType +0xC、ProdProperties +0x10、PoolModelList +0x20、PoolType +0x30、LaunchASAP +0x34、RatioMax +0x38、WithdrawalFactor +0x3C、NumberOfMacro +0x40、MaintainForever +0x44、MaintainDescriptor +0x45；Attack 的 TargetSelection 也注册在 +0x48（0x1074150），Test 是 TestType +0x48 + TargetSelection +0x4c（0x1074240）。
- EXE 字符串：类名块 0x15f39ac → TargetSelection 0x15f39d0 → “Pas d'aeroport” 0x15f39e0；该串 xref 0x106e42d 与 0x1070a5d，两处都在 call 0x1030ca0 后 test al、false 分支输出消息并 xor al,al 返回失败。EXE 里没有枚举成员名，只有类型名。
- T-34：Unit_T34_85M #19914 闭包 295 对象/107 类里 AirStrike=0、generator=0；TIAStratModuleDescriptor #34723.TypeForPoolSelection=21（CavTank）与 28 个 TPoolElement 的 TypePriority 相交，但 AirStrike 没有直接的单位引用。data/editor/project.json 0 命中。
- TEugB 包裹：62 个 TEugBListPBaseClass PoolModelList 包裹里 13 个名字含 AirStrike（125957、125958、125959、125974、125975、125976、125977、125992、125993、125994、126003、126005、126011），每个 Value 是 TPoolModel 列表、顶层导出，0 入边；125975→121191、125977→121194 这两个池没有任何宏引用。包裹的 tuple 统计见 TEugBListPBaseClass 深档。
- 社区：SD44 官方手册说 AI 用 TSequenceGeneratorDescriptor + TPoolModel；Steam Adjusted Battle AI 讨论只说 LaunchASAP_RatioMin（AirStrike 无此字段）。WGRD-Mod-Toolkit 的 units.md/decks.md、rd_mod 的 26 篇文档、wgrd-cons-tools README 都没有 AirStrike/TargetSelection/PoolModelList 字段说明。web_search 对 TMacroActionDescriptor_AirStrike、TMacroActionGenerationType、TTargetSelectionType、Airstrike_Maintain 等精确词无有效技术结果。

## 9. 来源（sources）

- docs/modules/DEEP_PLAN.md §2（L27–48 深度档案字段）与 §3（L54–63 只读边界）
- data/reports/schema_reference.json:28310 起（TMacroActionDescriptor_AirStrike：objects 19、6 props、fill；本轮重算一致）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65…dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 15,874 条 EXPR 路径；只读 core/ndf.py 全量解析）
- docs/UNIT_SCHEMA.md:373（TMacroActionDescriptor_AirStrike 19 / 6）；docs/NDF_DATA_GRAMMAR.md:59,79（ObjectReference/class index 硬规则）；docs/UNIT_AUTHORING_GUIDE.md:229（IAStratModule 槽位）、§4（克隆/拼装流程 L420 起）
- docs/modules/05-identity-logic.md:19,181–196（TIAStratModuleDescriptor；AirStrike/TargetSelection/PoolModelList grep 0）；docs/modules/00-overview.md（grep AirStrike 0）
- docs/modules/deep/TMacroActionDescriptor_Attack.json 与 TMacroActionDescriptor_Attack.md（兄弟类 43 对象/10 属性；同法迁移的字段口径与测试格式）
- docs/modules/deep/TMacroActionDescriptor_Capture.json 与 TMacroActionDescriptor_Capture.md（兄弟类 50 对象/10 属性；Capture 专属字段对照）
- docs/modules/deep/TPoolModel.json 与 TPoolModel.md（84 池/335 元素；9 个 AirStrike 池的内容、macro_refs、wrapper 列表）
- docs/modules/deep/TPoolElement.json 与 TPoolElement.md（TypePriority 枚举表、Price/Nb/Required/FixedNb 统计）
- docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json 与 .md（152 生成器/1,054 项；AirStrike 246 槽；strategy_table/reachable）
- docs/modules/deep/TIAGeneralStrategy.json 与 .md（41 个策略的 FirstGenerator/Transition 图）
- docs/modules/deep/TEugBListPBaseClass.json 与 .md（13 个 AirStrike 名 pool wrapper 的 Value / 0 入边）
- archive/shelved/reverse_engineering/re_rtti.txt:11742,11908–11917,12005–12006,12021–12024,12062,12100–12104（TTargetSelectionType/TMacroActionGenerationType/TProdProperty/TMacroActionDescriptor_AirStrike/TMacroAction_AirStrike/TTreeGenerator_GroupAerialStrike/TTreeGenerator_AerialStrike/TActionIA_MultipleAerialStrike）
- archive/shelved/reverse_engineering/re_xrefs.pkl + WarGame3.exe 只读 pefile+capstone 反汇编（字符串偏移转 VA、xref 到 0x1046d93/0x1074120/0x106e42d/0x1070a5d；工厂 0x1066fb0；基类注册 0x10742b0）；data/orig/WarGame3.exe.orig 同 SHA-256 fe70e785…ecde
- archive/shelved/bigmek_data/schema/class_schema_all.json 的 TMacroActionDescriptor_AirStrike 条目（objects 19 / 6 props / types；与 schema_reference 一致）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md 与 decks.md（grep AirStrike/TargetSelection/PoolModelList/TMacroActionDescriptor=0；未覆盖 AI 宏）
- archive/research/rd_mod-src/development/docs/*.md（26 篇；AIR_COMMAND/AIRBORNE_EW/AWACS/DATA_MODEL 等均无 AirStrike/TargetSelection/PoolModelList 命中）
- Steel Division: Normandy 44 Modding Manual（Eugen Systems 官方，AI 节）https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf（web_search 摘要；直接 fetch 404）
- Steam「Adjusted Battle AI」讨论 https://steamcommunity.com/workshop/filedetails/discussion/3045754605/4343229540500480648/（LaunchASAP_RatioMin 的社区解释；AirStrike 无此字段）
- https://github.com/ev1313/wgrd-cons-tools（WGRD XML/解析工具 README；未含 AI 宏字段语义）
- web_search 2026-12-21：查询 TMacroActionDescriptor_AirStrike / TMacroActionGenerationType / TTargetSelectionType / "ProdProperties" "PoolModelList" / "NumberOfMacro" "PoolModelList" / SkirmishMacros / Airstrike_Maintain —— 无直接字段级结果

## 10. 实验规格（tests；全部 not_run，未启动游戏）

### AST-T1-targetselection-clean-pair

- 状态：**not_run**
- 规格：用唯一一对“除 EXPR 名外全同”的对象做 TargetSelection 干净对照：120670 Strike_Mixte_Attaque（TS2，1 槽/1 生成器 120543/2 策略）与 120675 Strike_Mixte_Defense（TS1，3 槽/3 生成器/1 策略）；两者 GT1、PP[1]、PML[120722,120653,120592,120907]、NM1 完全一样。A：在克隆的生成器 120543 里把 120670 换成 120675 的克隆（只把 TS 2→1）；B：在克隆的生成器 120548/120549 里把 120675 换成 120670 克隆（TS 1→2）；C：120340 里把 120346（TS2）克隆后 TS→1；D：120335 里把 120509（TS1）克隆后 TS→2。固定地图/难度/种子各 ≥3 局，记录首次空袭时间、目标类型（敌方装甲/防空/指挥/舰船/静态据点）、目标位置（敌后/接触线/争夺区/己方区）、是否重复空袭同一目标。判读：若 TS2 只打进攻目标、TS1 只打防守/中立目标 → 证实命名相关性；若目标集相同只权重不同 → 只是优先级。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T2-poolmodellist-is-aircraft

- 状态：**not_run**
- 规格：验证 PoolModelList 是“选要出的飞机”而非“目标清单”。以 120346（PML[120592]，2 个 2 元素飞机池：AirSup/Interceptor 与 Antiship/SEAD/Bomber/AGM）为 donor，放进 120340 的槽 4（保留 120578/Attack/Wait 结构）：A 原版 120592；B 换成地面池 120586（PoolModel_ATK01，8 个地面元素）或 120565/120566；C 换成 120653 DefAirstrike；D 删除 PML；E 换成 120784/120822 等海军向池。克隆所有被改对象，避免共享。固定种子 ≥3 局，记录：AI 出的单位型号/类型（飞机 vs 地面）、是否发生空袭、是否报错/卡死/无动作。判读：B 若照常出飞机或以失败告终 → Pool 是待产机种列表且要求飞机 TypePriority；若出地面单位 → 并非飞机专属。附注：EXE 有 “Pas d'aeroport” 前置串，可和 AST-T8 联测。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T3-maintain-generationtypes-4-7-8

- 状态：**not_run**
- 规格：GenerationType 4/8/7 与 Maintain 语义。以 120335 生成器（[Defense,Capture,Supply,Defense,Airstrike_Maintain 120578,Strike_defense 120509,Wait,Strike_defense 120509]）为基线：A 原版；B 删掉 120578 槽；C 把 120578 换成 120509；D 把 120578 换成 121002（同 GT8 同 props）；E 把 120578 克隆后仅改 GT 8→4；F 把 120578 的 GT 8→1；G 把 120346 克隆后删所有属性只留 GT8（裸）。固定种子 ≥3 局，记录：每次生成器激活能发动几次空袭、是否继续补飞机、已起飞/待起飞空袭是否被取消、生成器是否推进、空袭间隔。判读：8=已发动维持、4=未发动也维持、7=别的模式；观察删 Maintain 是否导致只打一轮。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T4-generator-sequence-order

- 状态：**not_run**
- 规格：Airstrike_Maintain → Strike → Wait → Strike 的顺序是否有意义。基于 120340（[Capture,Supply,120578,Attack,120585,120346,Wait 120583,120346]）：A 原版；B 删掉 Wait 槽；C 删掉 120578 槽；D 只保留 1 个 120346；E 把第二个 120346 换成 120509；F 把 120578 移到最后。用克隆的生成器/策略隔离共享。固定种子 ≥3 局，记录两次空袭的间隔、是否同时起飞、是否有空档、空袭总数。判读：若保留 Wait 时两次之间有等待、删 Wait 后连发 → 顺序/等待有语义。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T5-prodproperties-1

- 状态：**not_run**
- 规格：ProdProperties=[1] 的作用。克隆 120346（PP[1]）放进 120340 槽 4：A [1]；B [2,4,6,8]（Attack 典型）；C [2,6]（Supply 典型）；D [1,7]（Test 典型）；E 交付空列表 [] 或删除字段；F 加 [1,4,6,8]（Defense 常见）。固定地图/seed ≥3 局，记录能否继续出飞机、机型/架次/间隔是否变化、是否报错。判读：PP 是否生产属性过滤器/可用性标签；[1] 是否 AirStrike 唯一合法值。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T6-numberofmacro

- 状态：**not_run**
- 规格：NumberOfMacro 的语义（=1）。克隆 120346：A NM1；B NM2；C NM3；D 删除 NM；E NM0（若可加载）。在 120340 里只替换一处 120346 槽（原版另有一处 120346），固定种子 ≥3 局，记录一次生成器激活期间同时存在的空袭宏数量、同时/累计飞机数与架次、是否超过可用机数。另把 120340 里两处 120346 的 NM 分别设为 2 观察是否相乘。判读：NM 是份数还是生成计数；删字段是否默认 1。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T7-pooltype-81-82-tuto5

- 状态：**not_run**
- 规格：PoolType 81/82 是 Tuto_5 的预置池码吗。以教程 5（策略 121185，生成器 121182，含 121176/121180）为对象：A 原版（121176 PT81、121180 PT82）；B 121176 的 PT81→82；C 121180 的 PT82→81；D 删掉 PoolType 只留其它字段；E 给 121176 加 PML[120653]（删/留 PT 两种）；F 给 121180 加 PML[120592]。克隆策略/生成器。完成 Tuto_5 对应阶段，记录 AI 空袭的机型/数量、空袭是否发生、是否卡关/报错。判读：互换后仍出但机型变 → 是预置池码；删掉后不发生 → 该教程阶段必需。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T8-no-airport-precondition

- 状态：**not_run**
- 规格：验证 EXE “Pas d'aeroport” 前置条件。选无机场/机场被敌占的地图（或编辑器造图）；把 120346 所在的克隆生成器（如 120340）加入克隆策略 119926/119930 之类：A 己方无机场；B 己方有机场；C 机场被占/被毁；D 无机场但空袭目标为海面。记录：是否出现 “No airport”/对应本地化消息，是否不派飞机，其它宏是否照常运行；夺回机场后再看是否恢复。判读：空袭宏是否要求己方机场可用；消息是否本类触发。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T9-mixed-4-pool-tuple

- 状态：**not_run**
- 规格：120670/120675 的 4 池 tuple [120722 Neutral,120653 Def,120592 ATK,120907 Marine] 的含义与顺序。克隆 120670（TS2）或 120675（TS1）并放入单策略克隆生成器：A 原版 4 池；B 只留 [120592]；C 只留 [120907]；D 只留 [120722]；E 只留 [120653]；F 把 120722 与 120592 顺序互换；G 重复 120592 两次。固定地图/seed ≥3 局，记录出的机型组成、目标类型（舰船/地面）、飞机来自哪个池的类别。判读：四池是按目标类型选池、按顺序尝试、还是全都要（“Mixte”=混合编成）。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T10-pool-element-price-nb

- 状态：**not_run**
- 规格：TPoolElement.Price/Nb 在 AirStrike 里是否就是“飞机采购价/架数”。以 120592 为 donor（2 元素：P110 Nb1 + P115 Nb1；ΣPrice×Nb=225）：A 原版；B 给首元素 Nb 1→2（Σ×Nb=335）；C 把 Price 110→220；D 克隆第二个元素（列表 3 项）；E 删除一个元素。克隆 120592 与 120346 的 PoolModelList 指向克隆池，避免影响其它 2 个宏。固定种子 ≥3 局，记录单次空袭出机数、飞机型号、是否因预算不足减少架次、是否报错。判读：Price 是生产预算/权重、Nb 是架数还是权重；ΣPrice×Nb 是否等于满编价格。
- 结果：not_run（未启动游戏；仅实验规格）

### AST-T11-reachability-120682

- 状态：**not_run**
- 规格：Origine 门控假设与“引用≠被执行”。120682 Strike_Marine_Defense 被 3 个生成器引用：120561（在 119954 的 generators_used 里但不在 reachable）、121281/121282（不在任何策略图）；在现有 41 个策略的 reachable 集合中 0 个包含它。用 WGLive 日志/录像/调试输出观察 AI Defense Progressive 119954 与含 121281/121282 的策略（若可触发）是否曾执行 120682 的空袭。判读：从未执行 → 支持 Origine 硬门控假设并说明 120682 是可达性死数据；若执行过 → 说明 strategy_table 的 reachable 只是静态近似，转场还有其它进入路径。
- 结果：not_run（未启动游戏；仅实验规格）

## 11. 未知项（open_questions）

1. TMacroActionGenerationType 的成员名/官方语义：EXE 只有 RTTI 类型名与 trait，无成员字符串。AirStrike 出现的 1/4/7/8 中只有 4/8 能靠 *Maintain* 导名解释（4=未发动也维持，8=已发动维持）；1 的常规模式含义、7 的精确意义（为何 120584 Strike_neutre 是唯一 GT7 且活跃于 12 个策略）完全不知道；0 是否为合法值/默认值也未证。
2. TTargetSelectionType 的 1 与 2 到底选什么目标：命名相关性（2 对应攻击 9/10，1 对应防御/中立 6/6）很强，但 121176 Strike_defense_Tuto_5 是 TS2 的例外；它可能是“按敌/我目标类型”“按目标价值/威胁”“按最近/最弱”或完全不同的开关。AST-T1 的 120670/120675 干净对照未跑。
3. TProdProperty 枚举的 1 叫什么、控制什么：AirStrike 有值全 [1]（16/16），但 [1] 也出现在 Deploy 13/13 以及 Capture/Defense/Attack 的少数对象；它可能是“生产属性/可用性标签/老兵属性集合”之一，无文档无实验（AST-T5）。
4. NumberOfMacro 的精确语义与缺省：AirStrike 全是 1；没写时引擎默认 0 还是 1？它和生成器里同一宏重复出现次数是否相乘（120340 的 120346 ×2，NM=1）？为什么 AirStrike 没有任何 2/3，而 Attack/Capture 有？
5. 缺省 TargetSelection 的运行时值：类工厂把 +0x48 初始化为 0，3 个裸 Maintain 不写该属性；若加载器不覆写，则它们的 TS=0 而非 2。0 是否代表“无目标选择/沿用池/无效”未知。
6. PoolType 81/82 指向的预设表在哪：NDF 里没有定义；81/82 是全局码还是按宏类划分的分段（Attack/Defense 11–13、Capture 31–34、Supply 61、Deploy 1、AirStrike 81–82）？81/82 不写 PoolModelList 时引擎如何知道预置飞机池？AST-T7 可解。
7. 120670/120675 的 4 池 tuple [Neutral,Def,ATK,Marine]：是“按目标/局势四选一”“依次尝试”还是“四种一起混合编成”（Mixte）？顺序有语义吗？为何这两个唯一 4 池对象恰好 TS 2/1 成对？
8. TPoolModelList 选的是飞机类别类别（AirSup/MultFigh/Interceptor/AntishipAircraft/SEAD/Bomber/AGM），但每个池只有 2 个元素、每元素一个不同类型优先级数组；它怎样从类别落到实际机型（结合玩家/AI 卡组的哪些卡、TIAStratModuleDescriptor.TypeForPoolSelection？）池中 Price/Nb 是否就等于飞机采购价/架数？
9. “Pas d'aeroport” 检查的确切条件：是“没有己方机场”、“目标没有机场”还是“机场被摧毁”？两处 xref 所在函数各是什么类/方法（静态无法命名）；它是不是 AirStrike 的前置硬门槛，还是其它航空行为的共享消息？AST-T8 未跑。
10. RTTI 的 TTreeGenerator_GroupAerialStrike、TTreeGenerator_AerialStrike、TActionIA_MultipleAerialStrike 与 TMacroAction_AirStrike 的调用关系：哪个负责单次空袭、哪个负责多次/成组空袭、哪个是别的宏也用；没有函数级数据流证据。
11. 可达性：15 个含空袭生成器不在任何策略图、8 个 used 但 Origine 门控下不可达、120682 的 3 个生成器可达策略 0。是这些生成器真是死数据（废弃/模板），还是 Origine 门控假设过严（还有别的方式进入）？AST-T11 未跑。
12. 为什么 AirStrike 19/19 全部被引用、没有闲置对象，而 Attack 有 8 个闲置、Capture 有 8 个、Defense 2 个？是 AirStrike 对象全部是从某批策略实际调参留下的，还是设计上不允许未使用对象？120578 被 84 个生成器使用（全类最多），是否说明它其实是“空袭能力开关/状态标记”而不是普通动作？
13. 为什么 AirStrike 没有 Attack/Defense 的 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor，也没有 MaintainForever？空袭的发起时机/维持/结束是否完全由 TTreeGenerator_GroupAerialStrike / TTreeGenerator_AerialStrike 的硬编码条件决定？这会怎样影响“提前策划空袭”的 mod 可能性？
14. 120578 Airstrike_Maintain 与 120346 Strike_attaque 在 30 个生成器里同时出现，其中 20 个的 AirStrike 子序列正是 (120578,120346,120346)（“Maintain→Strike→Wait→Strike”）；这是普适模板还是个例？去掉 Maintain 是否让空袭只打一轮？Maintain 到底维持的是“宏存在”“生成器状态”还是“机场/空袭能力”？AST-T3/T4 未跑。
15. 120682 Strike_Marine_Defense 只在 119954 的 generators_used 的 120561 以及不在策略图的 121281/121282 里出现：它在实际 AI Defense Progressive 对局中是否真的一次都不执行？需要有运行时日志验证。
16. 13 个 AirStrike 名 TEugBListPBaseClass 包裹对象（含 2 个指向无宏引用池的 125975/125977）是谁在用？它们 0 入边，是编辑器/场景模板还是导出残留？给它们改名/改 Value 会不会影响任何运行时？
17. Strike_neutre 的“neutre”指什么：中立区、中立目标、无偏好还是“neutral”第三阵营？为何它是唯一 GT7、且活跃于 12 个策略（AI Attack、AI Defense、Neutral 等都有，不是纯防御/教程）？
18. 各宏类共享的 PoolType 值段与 TPoolModel.PoolType=2 的关系：是同一枚举的不同域还是两套完全独立的字段？为什么 AirStrike 的池都缺省 PoolType（不是 2），却用飞机（含 AntishipAircraft）去执行海上/混合空袭？

## 12. 复核步骤（reproduction）

- 1) core/ndf.py load data/ndf/everything.ndfbin（只读）；按 class index 342（或 n.classes.index('TMacroActionDescriptor_AirStrike')）过滤 19 个对象；用 n.properties 把 pid 1875..1919 映射到名字，raw props 即得到本档 field_distributions。
- 2) 入边：递归展开所有对象的 T_LIST / T_MAPLIST / T_MAP / T_OBJECTREF（T_MAPLIST 项是 (key, value) 对），对 target id ∈ 19 的引用收集 source class/property/path；得到恰好 246 条 TSequenceGeneratorDescriptor_Wargame.GeneratorList 边，source 112 个不同生成器（无其它来源）。
- 3) 出边：遍历 19 个对象的 PoolModelList 项，读 ObjectReference 第一字段 target id 与第二字段 class index（346）；统计 20 条 / 9 池 / 10 tuple / 18 元素。
- 4) EXPR：n.sections['EXPR'] 原始树，节点 u32 token、u32 oid、u32 count；子节点偏移 = 当前偏移 +12 + relative；字符串表为 n.trans；根 $/GFX/Everything 的 15,863 个叶子中 oid 匹配本类 19 个 id；19/19 有唯一导出名。
- 5) 生成器/策略可达：读 data/modules/deep/TSequenceGeneratorDescriptor_Wargame.json 的 strategy_table（41 行）与 instances（152 个生成器）；把 AirStrike 的 generator_refs 与 generators_used / reachable_generators 取交集：97 个生成器在 generators_used、89 个在 reachable、35/34 个策略。
- 6) 池内容：读 TPoolModel.json pool_models 的 9 个池（elements、sum_price_x_nb、macro_refs、wrapper_refs）与 TPoolElement.json instances（Price、Nb、Required、TypePriority → type_priority_enum_table 的名字映射）。
- 7) EXE：只读 pefile+capstone 反汇编 WarGame3.exe（与 data/orig/ 同哈希）；文件偏移→RVA→VA（.rdata: file 0x1520400↔VA 0x1521000）；re_xrefs.pkl 查 0x19f45ac/0x19f45d0/0x19f45e0/0x19f5168/0x19f5188 等；反汇编 0x1046d40、0x1066fb0、0x1074120、0x10742b0、0x106e3e0–0x106e460、0x1070a10–0x1070a95。
- 8) 本档生成脚本：%TEMP%\airdeep\dump.py、stats.py、strat.py、reach.py、tuples.py、prio.py、exe 探针与 build_json.py；所有数字可用上述步骤独立复算。

---

档案作者：`deep-macro-air` · 更新：2026-12-21 · 数据快照：`everything.ndfbin` `6b829a65…9dc2c8`（只读重算）
