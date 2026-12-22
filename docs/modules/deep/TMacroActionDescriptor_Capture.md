# TMacroActionDescriptor_Capture · 战略 AI 宏动作描述符·占领

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-macro-capture` · 状态 **needs_test** · 置信度 **推测**
>
> 机器可读版：[`data/modules/deep/TMacroActionDescriptor_Capture.json`](../../../data/modules/deep/TMacroActionDescriptor_Capture.json) · schema：`data/reports/schema_reference.json:27548–27702`
>
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B；126,019 对象 / 375 类 / 1,996 属性；SHA-256 `6b829a65…`）；`data/orig/WarGame3.exe.orig` 只读字符串 + pefile/capstone；`archive/shelved/reverse_engineering/re_rtti.txt`。**本次未启动游戏、未改 NDF、只写本档的两个文件。**

## 0. 一句话

**TMacroActionDescriptor_Capture 是战略 AI 的「占领」宏动作描述符**：50 个对象（120312–121304）被 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 的 266 个槽位引用（42 个不同对象、150/152 个生成器、64 个生成器把它放第一项）；它按 `PoolModelList`（33 个对象，55 条 → 17 个 `TPoolModel`、16 种 tuple）或 `PoolType` 预设（14 个）选兵，用 `CaptureMinPoolValue` / `ZoneCrossingFactor` / `NumberOfMacro` 等参数约束 AI 占区；另有 3 个只写 `GenerationType` 的 Maintain 对象（`Capture_Maintain` 被 108 个生成器共用）。它与单位占区模块 `TCapturableModuleDescriptor` 无关，T-34 闭包 0 命中。

**关键数字**：**50** 对象 / **10** 声明属性 / 三形态 **33 + 14 + 3** / 入边 **266** 槽 → **42** 个对象（**150**/152 生成器） / 出边 **55** → **17** 个池 → **16** tuple；按 Origine 门控假设可达 **41** 个 Capture、**40**/41 个策略含可达 Capture；T-34 闭包 **0**。

> **先纠正两点**：① `Duration` **不是**本类属性（属于 `TMacroActionDescriptor_Wait`，prop 1895）；② `TMacroActionDescriptor_Capture.PoolType`（UInt32，31–34）与 `TPoolModel.PoolType`（只有 2，偏海军池）是两个不同类的字段，不能互填。

## 1. 数据速览

| 项 | 结果 |
|---|---|
| class index | **333**（`TMacroActionDescriptor_Capture`） |
| 实例数 / 排名 | **50**；按实例数排 **81/375**；宏家族 10 类 193 个对象里最大（50，26%） |
| id | 120312–121304（**37 段**连续，跨度 993 个 id 中缺 **943**；必须按 class idx 过滤） |
| 顶层 / 导出 | **50/50 top-level**；**50/50** 有唯一 EXPR 导出，均为 `$/GFX/Everything/Capture_*`；全树 15,874 条路径无重复 |
| 普通名字 | **没有** `ClassNameForDebug` / `_ShortDatabaseName` / 字符串属性；辨认对象只能用 EXPR 名 |
| 声明属性 | **10**：GenerationType, CaptureMinPoolValue, CaptureType, ProdProperties, NumberOfMacro, PoolModelList, ZoneCrossingFactor, PoolType, CommandUnitStayStill, CaptureFearValue（prop id 1834, 1839, 1838, 1835, 1837, 1836, 1859, 1913, 1914, 1908） |
| 入边 / 出边 | 入 **266** 条（只来自 `GeneratorList`；42 个 target）；出 **55** 条（只到 `TPoolModel`；17 个池） |
| 三形态 | PoolModelList **33** + PoolType **14** + 只有 GenerationType **3** = 50 |
| 完整签名数 | 属性存在组合 8 种（见 §3） |

数据 fingerprint：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 顶层）。

## 2. 它做什么：对象图、运行时类与证据

```text
TIASkirmishList #119925 / TIASkirmishDescriptor #119948
   → 41 个 TIAGeneralStrategy（FirstGenerator / TransitionList）
      → 152 个 TSequenceGeneratorDescriptor_Wargame.GeneratorList（1,054 项）
         → TMacroActionDescriptor_Capture（50 个对象；266 个槽位 → 42 个对象；150/152 个生成器）
            ├─ PoolModelList（33 个对象，55 条）→ TPoolModel（17 个被用）→ TPoolElement（335 个，TypePriority/Price/Nb/…）
            ├─ PoolType 31–34（14 个对象，无 PoolModelList）
            └─ 数值/枚举：GenerationType / ProdProperties / NumberOfMacro / CaptureType /
                        CaptureMinPoolValue / ZoneCrossingFactor / CaptureFearValue / CommandUnitStayStill
```

**链的静态证据（全库 385,812 条 ObjectReference 递归扫描）**：本类 target 的入边 266 条，100% 来自 `TSequenceGeneratorDescriptor_Wargame.GeneratorList`，无其它类/属性；出边 55 条，100% 是 `PoolModelList → TPoolModel`（class index 346）。`ProdProperties` 是枚举整数列表，不产生引用。

**运行时类（RTTI，不是 NDF 实例）**：`TMacroAction_Capture`（re_rtti 第 12030 行），以及看上去读取/驱动它的 `TTreeGenerator_CaptureZoneMarine`（12027）、`TTreeGenerator_CaptureZone`（12028）；基类 `TMacroActionDescriptor_Wargame`（12005）。推断：AI 的树生成器在某个策略状态（generator）里遍历 `GeneratorList`，遇到 Capture 描述符后，用池在牌组里选兵、生成一支占领部队，派往/维持目标区；`NumberOfMacro` 控制要生成/处理的占领动作份数。**没有函数级数据流证实这一链**。

**EXE 字符串旁证**：Capture 的属性名块（0x15f3c60–0x15f3ce0）后面紧邻 `"Plus d'unite de commandement dans le deck."`（0x15f3ce0，牌组里不止一个指挥单位）和 `"No More Command Unit"`（0x15f3d60）；基类块有 `"Impossible d'obtenir les unites (deck vide?)"`、`"Impossible de produire l'unite de commandement"`、`"Le deck est vide, impossible de produire assez d'unite pour faire la mission"`、`"Toutes les unites sont mortes et il n'y a ni production infinie, ni renfort"`。说明宏会从牌组生产单位（包括指挥单位）并会因牌组/部队耗尽而失败；这支持 Capture 是“生产占领队”的解读，也说明 CommandUnitStayStill 与指挥单位有关。

**代表性生成器**（更能看出 Capture 的“开场占位”角色）：

- 策略 #119926 AI Attack，FirstGenerator #119956：`[120312 Capture, 120313 Attack ×4, 120314 Deploy, 120315 Supply]`
- 策略 #119927 AI Defense Progressive，FirstGenerator #119959：`[120320 Capture, 120321 Capture ×2, 120322 Deploy, 120323 Defense, 120315 Supply ×2]`
- 策略 #119951 #120275：`[120521 Capture ×5, 120322 Deploy, 120315 Supply, 120522 Attack, 120346 AirStrike, 120523 Attack]`（同一 Capture 在列表内重复 5 次）
- 策略 #121130 AI Tuto 1，gen #121126：`[121122 Capture, 121123 Defense]`

## 3. 三种形态（33 + 14 + 3）

| 形态 | 数量 | Gen 分布 | 字段形状 | ids |
|---|---:|---|---|---|
| **PoolModelList 模式** | 33 | Gen1 18 / Gen2 7 / Gen7 8 | Gen, Prod, Num, CT, Min 全有；Zone 20/33；Fear 1/33（仅 120991） | 120312, 120320, 120321, 120355, 120444, 120451, 120452, 120466, 120473, 120480, 120487, 120497, 120511, 120521, 120537, 120553, 120579, 120580, 120604, 120605, 120609, 120636, 120674, 120678, 120984, 120985, 120991, 121099, 121100, 121104, 121186, 121272, 121304 |
| **PoolType 模式** | 14 | Gen1 13 / Gen7 1 | Gen, Prod, Num(=1), CT, Min 全有；Zone 7/14（全 100.0）；PoolType 31–34；Stay 9/14；无 Fear | 121122, 121132, 121135, 121137, 121145, 121146, 121147, 121157, 121158, 121159, 121170, 121171, 121172, 121173 |
| **仅 GenerationType（Maintain）** | 3 | Gen4 1 / Gen8 2 | 只有 GenerationType：120569(4) / 120997(8) / 121001(8) | 120569, 120997, 121001 |

- **PoolModelList 模式** 33 个 + **PoolType 模式** 14 个 + **Maintain** 3 个 = 50；`PoolType` 与 `PoolModelList` **无交集**（0 个同时有），说明是互斥的两条选池路径。
- `Extra`：Zone 27 = 20 个带池（全部 Gen1/2）+ 7 个 PoolType；Prod / CT / Min 各 47（缺的 3 个正好是 Maintain）。
- 8 种属性存在签名（精确）：13× `(Gen,Prod,PoolList,Num,CT,Min)`；12× `+Zone`；7× `(Gen,Prod,PoolList,CT,Zone,Min)`（Gen2 缺 Num）；7× `(Gen,Prod,PoolType,Num,CT,Zone,Min,Stay)`；5× `(Gen,Prod,PoolType,Num,CT,Min)`；3× `(Gen)`；2× `(Gen,Prod,PoolType,Num,CT,Min,Stay)`；1× `(Gen,Prod,PoolList,Num,CT,Zone,Min,Fear)`。

## 4. 十个声明属性

### 4.1 `GenerationType`（Int32 / enum TMacroActionGenerationType；prop 1834；50/50）

**值分布**：1:31、7:9、2:7、8:2、4:1。**唯一必填字段**（50/50）。

**语义（推断）**：生成模式枚举。最强旁证是命名与取值一一对应：
- **2**（7 个）全是 `*_egalisateur`，且全部缺 `NumberOfMacro`；与对应的常规版同池（多数同阈值：120579↔120321、120580↔120355、120604↔120452、120605↔120609、120674↔120537、120678↔120553；120984↔120320 同池但 Min 是 100 vs 40）。
- **4**（1 个）= `Capture_Maintain`（120569）；**8**（2 个）= `Capture_Maintain_Launched`（120997）/ `Capture_Maintain_DEF`（121001）。这 3 个只写 GenerationType，无任何池/数值字段。
- **7**（9 个）名字是 `secteurSuite`/`1secteur`/`1secteur_2KW`/`1secteur_CN`/`ZoneSupplementaire_T55s` 等；跨类看，Gen7 还是全部 Deploy(13)、多数 Wait(15) 和部分脚本宏的取值。
- **1** 是常规（31 个）。

**跨类同值线索**（不构成本类字段定义）：3 仅 Test（14/14）；9 仅 Reco（3 个；余 1 个 Reco 是 Gen4）；5 仅 Defense（2 个）；6 仅 Attack（1 个：Defend_Sur_toute_la_ligne）；Gen7 是 Deploy/Wait 等；Gen8 全是 `*Maintain*`。因此它是**分类枚举/模式**而非权重。**枚举成员名在 NDF/EXE 中都读不到**。

**改法**：整份克隆 donor 再改，不要只改这个值却保留另一种形态的字段集；Gen2 原版没有 `NumberOfMacro`、Gen4/8 原版连 Prod/CT/Min/Pool 都没有。详见 CAP-T1。

### 4.2 `CaptureMinPoolValue`（Float32；prop 1839；47/50）

**分布**：100.0:30、40.0:7、200.0:5、500.0:5、缺省 3（仅 Maintain）。

**语义（推断）**：占领最小池值——发起/维持该占领所需的“池价值”门槛。33 个带池对象 33/33 有值，且 33/33 都 ≤ 其池列表中**最大的** Σ(Price×Nb)；角色分档非常整齐：**防御 40、中立/常规/轻/脚本 100、混合/海军 200、进攻 500**。

**数值旁证**：
- #120521 `Capture_legere`：Min=100，唯一池 #120661 `LightCapture` 的 ΣPrice×Nb=**100**（ratio 1.0）。
- #120355 `Capture_attaque`：Min=500，主池 #120593 `ATKCapture` 的 Σ=**525**（0.952）；但第二池 #120573 Σ=175 < 500 → **不可能是“每个池都要≥”**。
- #120320 `Capture_defense`：Min=40，池 #120572 Σ=170、#120573 Σ=175。
- 33 个的 Min / max(池Σ) 比值为 0.145–1.0；120480 `Capture_3secteurSuite_2KW` 的池 Σ=690 而 Min 仍是 100。

**改法**：按角色档位抄 40/100/200/500。改小更易触发、改大更难（但机制可能是等待/概率）。若要同时改池的 Price/Nb，先克隆 TPoolModel 和 TPoolElement（共享池）。与 TPoolModel 档 TPM-T7 联动。

### 4.3 `CaptureType`（Int32 / enum TCaptureType；prop 1838；47/50）

**分布**：1:38、2:9、缺省 3。**RTTI 实证**是 `TCaptureType` 枚举（`TPropertyFastAndDumbReadWriteField<W4Type@TCaptureType…>`，re_rtti 12101）。

**观察**：**CT=2 的 9 个全部是 PoolType 模式的教程/部署/分区对象**：121145, 121147, 121157, 121158, 121159, 121170, 121171, 121172, 121173；33 个带 PoolModelList 的对象全是 1。PoolType 模式里另有 5 个 CT=1（121122, 121132, 121135, 121137, 121146）。3 个 Maintain 不写。

**语义**：只知是整数枚举；1 可能是常规占领，2 可能是教程/无池/区域型特殊占领。**不能**把它等同于“所有教程”（有 5 个 CT1）或“带池”（带池全 CT1）。见 CAP-T6。

### 4.4 `ProdProperties`（List<TProdProperty>；prop 1835；47/50）

**分布**：`[1]` 25、`[1,6]` 22、缺省 3。NDF 值是 Int32 列表（不是 ObjectReference），RTTI 类型是 `evector<W4Type@TProdProperty>`。

**观察**：`[1,6]` 覆盖了全部 20 个**非 2KW 的带池常规/平衡 Capture**（Gen1+Gen2，全部 120320/120321/120355 这一家族）；`[1]` 覆盖 Gen7 的 8 个带池对象、5 个 2KW 带池对象（120480/120487/120497/120636/121186）、12 个 PoolType 对象；`[1,6]` 还在 2 个 PoolType 对象（121145、121146）出现。

**跨类同值**：Attack 常用 `[2,4,6,8]`/`[2,4,8]`/`[2,8]`，Defense 常用 `[1,4,6,8]`/`[1,6]`/`[1,8]`，Supply `[2,6]`，AirStrike/Deploy `[1]`，Reco `[1,6]`，Test `[1,7]`，Harass `[2,6]`。

**语义（未知）**：值 1..8 的 `TProdProperty` 成员名/含义都读不到（RTTI 只有类型名）。可能是生产类别/阶段/兵种类别；Capture 只用 1 和 6。**不要**当 bitmask（列表里能装 6，不是 2 的幂）。见 CAP-T8。

### 4.5 `NumberOfMacro`（Int32；prop 1837；40/50）

**分布**：1:33、2:4、3:3、缺省 10（7 个 Gen2 + 3 个 Maintain）。>1 的恰好 7 个：120312(3)、120466(3)、121104(3)、120473(2)、120480(2)、120487(2)、120497(2)。

**语义（推断）**：一个描述符要生成/处理的占领“宏动作”份数（很像要占的扇区数）。命名旁证：`Capture_3secteurSuite`=3（120312）、`Capture_3secteurs`=3（121104）、`2secteurSuite`=2（120487、120497）；**反例**：120480 `3secteurSuite_2KW`=2、120444 `_BvD`=1、120473 `_CN`=2。

**不要混淆**：GeneratorList 里同一个 Capture 可以重复出现（#120275 写了 5 次 #120521；#120321 在 8 个生成器内重复），那是另一个“多份”机制。Gen2 与 Maintain 原版没有该字段——不要硬补。见 CAP-T2。

### 4.6 `PoolModelList`（List<ObjectReference→TPoolModel>；prop 1836；33/50）

**分布**：len1 11、len2 22、缺省 17。33 个对象共 **55 条引用 → 17 个不同 TPoolModel → 16 种 tuple**；target class index 346，0 个 class mismatch。原版无空表、无重复项、无超过 2 项。

**结构**：绝大多数是 `[陆上/通用池, 海上池]` 成对：
- `[120574 NeutralCapture(Σ300), 120573 NeutralCaptureMarine(Σ175)]` ×3（120321/120511/120579）
- `[120572 DefCapture(Σ170), 120573]` ×3（120320/120984/120985）；`[120593 ATKCapture(Σ525), 120573]` ×3（120355/120580/120991）
- `[120563 Capture_Statique_Infanterie_export(Σ400), 120564 Capture_Marine(Σ250)]` ×5（120312/120444/121099/121100/121104）
- 单海上池：`[120611 Capture_Marine_CN1]` ×3、`[120614 Capture_Marine_light_2KW1]` ×1、`[120666 Capture_Marine_Skirmish01]` ×2；单陆上/轻池：`[120661 LightCapture(Σ100)]` ×1、`[120622 ... T_2KW]` ×2、`[120637 ...defense_T_2KW]` ×1、`[120610 ...T_BvD]` ×1。

**共享**：17 个被用池全部是 TPoolModel（84 个）的成员，其中 120573 被 **9** 个 Capture 引用；120563/120564/120599/120666 各 5；120574 4；120572/120593/120611/120661 各 3；120600/120622/120800 各 2；其余 5 个各 1。池内元素是 TPoolModel 的 ModelList（详情见 TPoolModel 深档）；要改元素价/件数需连 TPoolModel、TPoolElement 一起克隆。

**改法**：换引用只需克隆宏并改内联列表项（(id, 346)）；改池内容先克隆池、改槽位再克隆元素。顺序是否影响选择未测（TPM-T2 计划中）。

### 4.7 `ZoneCrossingFactor`（Float32；prop 1859；27/50）

**分布**：1.0:14、100.0:7、0.6:5（Float32=0.6000000238418579）、0.5:1、缺省 23。**Capture 独有字段**。

**与角色相关**：0.6 的 5 个是 120355/120580/120605/120609（全为进攻/attaque 家族）；0.5 唯一是 120991 `Capture_attaque_conquete`；1.0 是中立/防御/混合/常规；**100.0 只在 7 个 PoolType 教程对象**（121132/121135/121137/121145/121146/121147/121157）。

**缺省 23** = 13 个带池对象（8 个 Gen7 + 5 个 2KW 的 Gen1）+ 7 个 PoolType + 3 个 Maintain。带池 Gen1 缺 Zone 的 5 个恰好全是 `*2KW*` 名。

**语义（推断）**：区域（zone）穿越系数——大概乘在跨区占领的成本/评分上：1.0 基准，0.6/0.5 放宽，100.0 近似“别跨区”。方向（<1 是放宽还是收紧）与具体公式未测。见 CAP-T4。

### 4.8 `PoolType`（UInt32；prop 1913；14/50）

**分布**：31:5、32:4、33:4、34:1、缺省 36。**全部 14 个都无 PoolModelList、全是教程/部署对象**：
- 31：121122（Tuto_1）、121132（Tuto_2）、121145（Deploiement）、121157（Tuto_4）、121172（ZoneCentrale_Tuto_5）
- 32：121135（defense_Tuto_2）、121147（ZoneSupplementaire_T55s）、121158（defense_Tuto_4）、121173（ZoneIntermediaire_Tuto_5）
- 33：121137（attaque_Tuto_2）、121146（Deploiement_Faible）、121159（attaque_Tuto_4）、121170（ZoneDepart_Tuto_5）
- 34：121171（ZoneProcheJoueur_Tuto_5）

**按命名推断**：31≈中立/中央/部署；32≈防御/中间；33≈进攻/出发；34≈玩家附近。看起来是“**按动作族分段的预设池/区域类型**”——同名字段在 Attack/Defense 是 11–13，Deploy 是 1，Supply 是 61，AirStrike 是 81–82。与 TPoolModel.PoolType=2 完全无关。见 CAP-T7。

### 4.9 `CommandUnitStayStill`（Bool；prop 1914；9/50）

**分布**：True:9、缺省 41；无 False。9 个：121122、121132、121135、121137、121145、121146、121147、121157、121170——**全部在 PoolType 模式**（9/14）；其中 8 个 Gen1、1 个 Gen7（121147）；CT 1 有 5 个、CT 2 有 4 个。

**语义（推断）**：字面“命令单位保持静止”，即让 AI 的指挥单位（CV）在占领时原地不动。EXE 的 Capture 属性块紧邻调试串 `Plus d'unite de commandement dans le deck.`（牌组里有多于一个指挥单位）与 `No More Command Unit`，基类还有 `Impossible de produire l'unite de commandement`——Capture 逻辑确实管指挥单位。外部旁证：`TCommandManagerModuleDescriptor.md:125` 引用的 wiki 说“需静止的 Command Unit 才能占区”。见 CAP-T5。

### 4.10 `CaptureFearValue`（Float32；prop 1908；1/50）

**分布**：1000.0 ×1（仅 **#120991** `Capture_attaque_conquete`）；49 个缺省。

#120991 同时是唯一 Zone=0.5 的对象（Gen1; Prod[1,6]; Num1; CT1; Min500; pools [120593,120573]），被策略 #121068 的 gen #121055（出现 2 次）/ #121056 引用。字面是“占领恐惧值”，可能是敌军威胁/放弃阈值；**没有任何除名字外的证据**。见 CAP-T9。

## 5. 取值分布与强相关

| 属性 | 分布 | 读法 |
|---|---|---|
| GenerationType | 1:31、7:9、2:7、8:2、4:1 | 1=常规；2=egalisateur；4/8=Maintain；7=分区/脚本 |
| ProdProperties | [1]:25、[1,6]:22、缺 3 | 仅 1/6 两个枚举值；[1,6]=非2KW常规 |
| PoolModelList | 33（len1:11,len2:22）；55 refs→17 池→16 tuple | 与 PoolType 互斥 |
| NumberOfMacro | 1:33、2:4、3:3、缺 10 | >1 的 7 个多为 *secteurSuite* |
| CaptureType | 1:38、2:9、缺 3 | CT2 全在 PoolType 模式 |
| CaptureMinPoolValue | 100:30、40:7、200:5、500:5、缺 3 | 角色档位 40/100/200/500 |
| ZoneCrossingFactor | 1.0:14、100:7、0.6:5、0.5:1、缺 23 | 100 只在 7 个教程对象 |
| PoolType | 31:5、32:4、33:4、34:1、缺 36 | 仅教程/部署 |
| CommandUnitStayStill | True:9、缺 41 | 9 个全在 PoolType 模式 |
| CaptureFearValue | 1000:1、缺 49 | 仅 #120991 |

**模式—取值相关（最有用的一组）**：

| 对象家族 | Gen | Num | CT | Min | Zone | Prod | 说明 |
|---|---|---|---|---|---|---|---|
| 常规中立/防御/进攻/混合（120320/120321/120355/120537/120553…） | 1 | 1 | 1 | 40/100/200/500 | 1.0 或 0.6 | [1,6] | 标准池；Min/Zone 跟角色走 |
| `*_egalisateur`（7 个） | 2 | 缺 | 1 | 同对应常规 | 同对应常规 | [1,6] | 无 Num 的平衡变体 |
| `*Maintain*`（3 个） | 4/8 | 缺 | 缺 | 缺 | 缺 | 缺 | 只写 GenerationType |
| `*secteurSuite*`/`3secteurs`/`Zone*`（Gen7） | 7 | 1/2/3 | 1（121147=2） | 40/100 | 缺（121147=100） | [1] | 多扇区脚本；全部无 Zone |
| `*2KW*` 5 个 Gen1 带池对象 | 1 | 1/2 | 1 | 100 | 缺 | [1] | 2KW 版未补 Zone，与 Gen7 同 Prod |
| PoolType 教程/部署（14 个） | 1（121147=7） | 1 | 2:9 / 1:5 | 40/100 | 100:7 / 缺:7 | [1]:12 / [1,6]:2 | 无池列表；PT31–34；Stay 9/14 |

## 6. 引用、共享、可达性

### 6.1 入边：只有 GeneratorList

- 150/152 个 `TSequenceGeneratorDescriptor_Wargame` 至少含 1 个 Capture；每生成器内含 Capture 数：1:68、2:55、3:22、4:3、5:2；**64 个生成器的第 0 项是 Capture**、29 个末项是 Capture。
- 266 个槽位 → 42 个不同 Capture；去重 (generator,capture) = 238 对；同一 generator 里重复：120321 在 8 个生成器、120320 在 4 个，120452/120521/120537/120553/120991 各 1 个生成器。
- 266 条入边全部由 `GeneratorList` 的 ObjectReference 产生；target class index 全对；**没有**来自 TIAGeneralStrategy / Transition / wrapper 的入边。
- 8 个对象 0 入边：`120984, 120985, 120997, 121099, 121100, 121186, 121272, 121304`。

### 6.2 出边：只有 PoolModelList → TPoolModel

55 条 → 17 个不同池（全库 84 个 TPoolModel 的 20.2%）、16 种 tuple。池引用榜与 tuple 全表见 JSON `pool_usage` 与下表（§附录 B/C 可重算）。无字符串/其它引用；无 TPoolElement 直连。

### 6.3 共享（改前必看）

| id | 名字 | GeneratorList 槽 | 不同生成器 | 可达策略 |
|---|---|---:|---:|---:|
| 120569 | Capture_Maintain | 108 | 108 | 38 |
| 120321 | Capture_neutre | 34 | 19 | 17 |
| 120320 | Capture_defense | 18 | 14 | 14 |
| 120579 | Capture_neutre_egalisateur | 15 | 15 | 5 |
| 120580 | Capture_attaque_egalisateur | 15 | 15 | 9 |
| 120355 | Capture_attaque | 9 | 9 | 9 |
| 120521 | Capture_legere | 7 | 3 | 1 |
| 120678 | Capture_Marine_egalisateur | 5 | 5 | 2 |
| 120312 | Capture_3secteurSuite | 4 | 4 | 2 |
| 120537 | Capture_Mixte_leger | 4 | 2 | 2 |

共 **20** 个对象被 >1 个生成器引用；`120569 Capture_Maintain` 一个对象占 108 个槽（108 个不同生成器、39 个静态策略、38 个可达策略），是改一行会波及全局的典型。120521 则是“槽 7 / 不同生成器 3 / 策略 1”（因 #120275 内重复 5 次）。

### 6.4 可达性（沿用 TSequenceGenerator 深档的 Origine 门控假设）

- 50 个中 **41 个**在 Origine 门控 BFS 下可达；不可达 9 个 = 8 个无入边 + **120674**（只被 120547/121305 引用，两者均在不可达生成器；120674 在静态图里被引用但到不了）。
- 41 个策略中 **40 个**至少有一个可达 Capture；唯一没有的是 **#120254**（0 transition、FirstGenerator #120500=14×Test）。
- 例：#120569 在 38 个可达策略；#120321 17；#120320 14；#120355 9；#120580 9；#120579 5；#120521 1（策略 #119951）；#120991 1（#121068）；#121001 1（#121036 AI Defense）；#120312 2（AI Attack + #121070）。

### 6.5 兄弟类对照（全部 TMacroActionDescriptor_*）

| 类 | 对象 | 属性数 | GenerationType | PoolModelList 对象/引用 | PoolType 值 | 备注 |
|---|---:|---:|---|---|---|---|
| Capture | 50 | 10 | 1:31,7:9,2:7,8:2,4:1 | 33 obj/55 refs | 31:5,32:4,33:4,34:1 | 本档；独有 CaptureType/CaptureMinPoolValue/ZoneCrossingFactor/CaptureFearValue/CommandUnitStayStill |
| Attack | 43 | 10 | 1:37,7:3,8:1,4:1,6:1 | 29 obj/107 refs | 11:4,12:5,13:3 | 独有 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/TargetSelection/MaintainForever；ProdProperties 典型 [2,4,6,8] |
| Defense | 22 | 9 | 1:15,8:3,5:2,4:1,7:1 | 12 obj/29 refs | 11:2,12:2,13:2 | 独有 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever |
| AirStrike | 19 | 6 | 1:15,8:2,7:1,4:1 | 14 obj/20 refs | 81:1,82:1 | TargetSelection；ProdProperties 全 [1] |
| Wait | 17 | 2 | 7:15,1:2 | 0 | — | 只有 GenerationType+Duration（Duration 属 Wait，不属 Capture） |
| Test | 14 | 4 | 3:14 | 0 | — | 全部 GenerationType=3；ProdProperties [1,7]；TestType+TargetSelection |
| Deploy | 13 | 5 | 7:13 | 10 obj/15 refs | 1:3 | 全部 Gen7；ProdProperties [1] |
| Supply | 10 | 6 | 1:8,4:2 | 6 obj/12 refs | 61:2 | MaintainForever 6；ProdProperties [2,6] |
| Reco | 4 | 7 | 9:3,4:1 | 3 obj/5 refs | — | MaxNumberOfReco/MaintainDescriptor/MaintainForever；Gen9 专属 |
| Harass | 1 | 4 | 1:1 | 1 obj/6 refs | — | 唯一对象 #120995，0 次 GeneratorList 引用 |

要点：**Capture 独有** 5 个字段（CaptureType、CaptureMinPoolValue、ZoneCrossingFactor、CaptureFearValue、CommandUnitStayStill）；它也是唯一（最多）出 Capture 专属字段的类。`Duration` 只属 Wait；`TargetSelection`/`Ratio*`/`MaintainForever` 等属别类。

## 7. 典型样本

### 7.1 `#120321 Capture_neutre` — 最典型的中立占领模板；也是除 Maintain 外被共享最多的 Capture。

**值**：Gen1; Prod[1,6]; Num1; CT1; Min100; Zone1.0; pools [120574 NeutralCapture(Σ300), 120573 NeutralCaptureMarine(Σ175)]。

**上下文**：19 个不同生成器 / 34 个槽位 / 17 个可达策略（AI Attack/Defense Progressive/Rush/alamo 等）；被 generator #119959（AI Defense Progressive 开局，列表 [120320,120321,120321,120322,120323,120315,120315]）引用 2 次。

### 7.2 `#120355 Capture_attaque` — 进攻型模板：高门槛 500、Zone 0.6、Prod[1,6]。

**值**：Gen1; Prod[1,6]; Num1; CT1; Min500; Zone0.6; pools [120593 ATKCapture(Σ525), 120573 NeutralCaptureMarine(Σ175)]。

**上下文**：9 个生成器 / 9 个可达策略（AI Attack、Defense Progressive、alamo 等）。与 #120580 attaque_egalisateur（Gen2）同池同值。

### 7.3 `#120320 Capture_defense` — 防御型模板：最低门槛 40、Zone 1.0。

**值**：Gen1; Prod[1,6]; Num1; CT1; Min40; Zone1.0; pools [120572 DefCapture(Σ170), 120573 NeutralCaptureMarine(Σ175)]。

**上下文**：14 个生成器 / 14 个策略；生成器列表开头（#119959）常有 1 次 #120320 + 2 次 #120321。

### 7.4 `#120521 Capture_legere` — 最小池值样本：唯一池 ΣPrice×Nb=100 恰好等于 CaptureMinPoolValue=100；且展示了 GeneratorList 重复引用。

**值**：Gen1; Prod[1,6]; Num1; CT1; Min100; Zone1.0; PoolModelList=[120661 LightCapture]（len1，Σ=100，3 元素）。

**上下文**：3 个生成器 / 1 个可达策略（#119951）：#120275 的 GeneratorList 把 #120521 连续写 5 次（[120521×5,120322,120315,120522,120346,120523]），#120526/#120532 各 1 次。是 TPoolModel 档 TPM-T7 的首选样本。

### 7.5 `#120569 Capture_Maintain` — 全类最热、最特殊的对象：只有 GenerationType=4，无任何其它字段。

**值**：Gen4 only。

**上下文**：108 个不同生成器 / 108 个槽位 / 39 个静态策略 / 38 个可达策略（几乎每个策略都有）；被 AI Attack、Defense、Rush、Neutral AI、Turtle AI、AI Tuto 等引用。改它必炸全场——先克隆。

### 7.6 `#120579 Capture_neutre_egalisateur` — Gen2（egalisateur）模板：没有 NumberOfMacro，其余与 #120321 同池同阈值。

**值**：Gen2; Prod[1,6]; Num 缺省; CT1; Min100; Zone1.0; pools [120574,120573]。

**上下文**：15 个生成器 / 15 个槽位 / 5 个可达策略（AI Defense Progressive、Neutral AI 等）。7 个 Gen2 对象全是 *_egalisateur。

### 7.7 `#120312 Capture_3secteurSuite` — Gen7 + NumberOfMacro=3 + Prod[1] + 无 Zone：多扇区脚本式占领的代表。

**值**：Gen7; Prod[1]; Num3; CT1; Min100; Zone 缺省; pools [120563 Capture_Statique_Infanterie_export(Σ400), 120564 Capture_Marine(Σ250)]。

**上下文**：4 个生成器 / 2 个策略：AI Attack #119926 的 FirstGenerator #119956 的列表第 0 项（[120312, Attack×4, Deploy, Supply]），以及 #121070/#121073 一系。

### 7.8 `#121122 Capture_neutre_Tuto_1` — PoolType 教程模式模板：PT31、Stay True、无 PoolModelList、无 Zone。

**值**：Gen1; Prod[1]; Num1; CT1; Min100; Zone 缺省; PoolType31; Stay True; pools 无。

**上下文**：1 个生成器 #121126 / 策略 AI Tuto 1（121130），列表 [121122 Capture, 121123 Defense]。

### 7.9 `#120991 Capture_attaque_conquete` — 唯一带 CaptureFearValue（1000.0）与唯一 Zone=0.5 的对象。

**值**：Gen1; Prod[1,6]; Num1; CT1; Min500; Zone0.5; Fear1000.0; pools [120593,120573]。

**上下文**：3 个槽位 / 2 个生成器 / 1 个可达策略（#121068）：#121055 里出现 2 次（[Defense,120569,120571,AirStrike,120579,120991,120991,Defense,AirStrike]），#121056 里 1 次。

### 7.10 `#121001 Capture_Maintain_DEF` — Gen8 Maintain 变体，只有 GenerationType=8。

**值**：Gen8 only。

**上下文**：3 个生成器 / 1 个策略（AI Defense 121036 的 #121020/#121021/#121022）；同份列表还含 121000 Defense_Maintain_DEF 等。

### 7.11 `#120997 Capture_Maintain_Launched` — Gen8 的另一变体，全类“无入边”的代表。

**值**：Gen8 only。

**上下文**：0 个生成器、0 个策略；完全没人引用。

### 7.12 `#121304 Capture_Mixte_Standard` — 名字最“标准”的混合池（陆+海）模板，却 0 引用。

**值**：Gen1; Prod[1,6]; Num1; CT1; Min200; Zone1.0; pools [120574,120666]。

**上下文**：0 个生成器；与 #120537 Mixte_leger 用同一对池但阈值/名字不同。

### 7.13 `#121157 Capture_neutre_Tuto_4` — CT=2 的教程代表（Tuto_4；PT31、Stay True、Zone100）；#121145 也有 CT2+PT31+Stay+Zone100 的相似组合。

**值**：Gen1; Prod[1]; Num1; CT2; Min100; Zone100.0; PT31; Stay True。

**上下文**：2 个生成器 #121165、#121166 / 1 个可达策略 #121169（#121165 列表 [Deploy,121157,121158,121159]）。

## 8. 怎么用 / 怎么改

1. **定位**：按 class index 333 过滤；id 120312–121304（37 段，不连续）。没有 ClassNameForDebug；用 EXPR 名 `$/GFX/Everything/Capture_*` 认对象。它不是单位模块：`/unit` 的 T-34 闭包（295 对象/107 类）0 命中，`data/editor/project.json` 无 Capture；只能走表编辑器 / NDF 脚本。
2. **选 donor**：PoolModelList 模式 33 个（首选 #120321 中立 / #120320 防御 / #120355 进攻 / #120521 轻 / #120537、#120553、#121304 混合海军 / #120312 多扇区）；PoolType 模式 14 个（#121122 等教程）；Maintain 3 个（#120569 唯一被用）。**整份字段形态照 donor 抄**，不要跨模式拼。
3. **克隆隔离**：宏对象与生成器都共享。改字段先克隆宏，再把目标 generator 的 GeneratorList 那一项换新宏；若 generator 被多个策略共用（如 #120335 被 11 个策略），还需克隆 generator 或策略/Transition。`instances[*].generator_ids` 有每个对象的生成器清单；可达策略数在 `reachable_strategies_if_origine_gated`。
4. **改池**：`PoolModelList` 是内联引用列表；换项改宏上的引用即可，target class index 必须 346。要改池内容 → 先克隆 TPoolModel；要改槽位字段 → 再克隆 TPoolElement（每元素恰好 1 父、非 top-level）。别原地改共享池（120573×9 等）。
5. **值照档位抄**：Min 40/100/200/500；Zone 1.0/0.6/0.5/100.0；Num 1/2/3；CT 1/2；Stay 只写 True 或省略；Fear 仅 120991 的 1000.0。Float32 的 0.6 会显示成 0.6000000238418579，写 0.6。
6. **模式纪律**：PoolType（14）与 PoolModelList（33）原版互斥；另 3 个只有 GenerationType。不要把 TPoolModel.PoolType=2 抄进 Capture.PoolType；不要把 Duration 加进 Capture。
7. **验证**：所有原版对象 50/50 在 TOPO 且 50/50 有唯一 EXPR 名；克隆后新对象是否自动有 EXPORT/EXPR 名、没有时是否影响加载，未测。测试规格见 §10 与 TPoolModel 档 TPM-T7/T8。

## 9. 坑（Pitfalls）

- Duration 不是 Capture 的属性：Capture 10 个声明属性里没有 Duration。Duration（prop 1895）属于 TMacroActionDescriptor_Wait（17 个 Wait 对象：60–480 等）；把 Duration 写进 Capture 不会成为已声明字段。
- 同名 PoolType 是两个不同类的不同字段：TMacroActionDescriptor_Capture.PoolType 是 UInt32 取值 31–34（14 个教程对象，全部无 PoolModelList）；TPoolModel.PoolType 取值 2（28/84 海上型池）。别把 2 填到 Capture.PoolType，也别把 31–34 填到池。
- PoolType 与 PoolModelList 在原版严格互斥：33 个有池列表的对象全部无 PoolType；14 个有 PoolType 的全部无池列表；另有 3 个两者都无（Maintain）。不要把一个模式的对象随手“补全”成另一个模式。
- 三种形态不是漏填：33 个 PoolModelList 模式（Gen1/2/7）、14 个 PoolType 教程/部署模式（Gen1/7）、3 个只有 GenerationType 的 Maintain 模式（120569 Gen4；120997/121001 Gen8）。Gen2 的 7 个全部没有 NumberOfMacro；Gen4/8 的 3 个没有任何其他字段——缺省本身是数据模式。
- 共享极重，别原地改：120569 Capture_Maintain 被 108 个不同生成器、39 个静态策略（38 个可达）引用；120321 19 个生成器/17 策略；120320 14/14；120579 与 120580 各 15 个生成器；120355 9/9；120521 7 槽/3 生成器；120678 5/5；120312 4/4；120537 4/2。改字段前先克隆宏；要只影响一条策略还得克隆 generator（#120335 被 11 个策略共用）乃至策略。
- 池也共享：17 个被 Capture 用的 TPoolModel 中，120573 被 9 个 Capture 引用，120563/120564/120599/120666 各 5，120574 4，120572/120593/120611/120661 各 3，120600/120622/120800 各 2。原地改池会波及其它 Capture（及别的 AI 宏，TPoolModel 是被 108 个宏共用的）。改元素字段还要克隆 TPoolElement（共 335 个、每个恰 1 父、全非 top-level）。
- 8 个 Capture 对象没有任何生成器入边：120984、120985、120997、121099、121100、121186、121272、121304；改它们看不到效果。另有 120674 被 2 个 generator 引用但这两个生成器都在 Origine 门控下不可达（120547、121305）。没有任何入边也可能只是场景/硬编码按名读取的遗留，不可断言绝对死数据。
- 别把“42 个被引用对象”与“50 个对象”“266 条边”混：42 个不同 target、266 条槽位（其中同一 generator 内重复：120321 在 8 个生成器里重复、120320 在 4 个，120452/120521/120537/120553/120991 各 1）。“266”是槽位数不是对象数；“150/152”是有 Capture 的生成器数；“238”是去重后的 (generator,capture) 对数。
- 不要把同 GeneratorList 里重复的 Capture 与 NumberOfMacro 混：gen #120275 把 #120521 写了 5 遍（该宏 Num=1）；而 #120312（3secteurSuite）Num=3 而列表里只出现 1 次。两者都可能是“多份”的乘数，未测。
- 枚举成员名无数据可读：TMacroActionGenerationType（1/2/4/7/8 在本类）、TProdProperty（1/6）、TCaptureType（1/2）只有 RTTI 的类型名；NDF 里没有 TEnum 对象、EXE 里没有枚举成员名字符串。本档的“normal / equalizer / maintain / scripted”等只是从命名/分布推断，不能当官方标签。Capture 里 0/3/5/6/9 从未出现在 GenerationType；Capture 外 3=Test、5=Defense、6=Attack、9=Reco。
- CaptureType=2 不是“所有教程/部署对象”的同义词：14 个 PoolType 教程对象里只有 9 个是 2，另外 5 个（121122/121132/121135/121137/121146）是 1；33 个带池对象全部 1。3 个 Maintain 没写。
- CaptureMinPoolValue 只与池 ΣPrice×Nb 有相关：33 个带池对象全 ≤ 其列表中最大的池 Σ（120521 的 min=100 恰等于唯一池 120661 的 Σ=100）；但 120355 min=500 大于第二池 120573 的 Σ=175、小于 120593 的 525。不知道它是对单池、对列表中某池、还是对全部池求和。不要把它写成新字段当“池值”。
- ZoneCrossingFactor 的 100.0 是 7 个教程对象的真实原值（121132/121135/121137/121145/121146/121147/121157），不是脏数据；整族缺省 23 个（13 带池 + 7 PoolType + 3 Maintain）。别把 100.0 归一化成 1.0。方向（<1 是放宽还是收紧）未测。
- CommandUnitStayStill 只有 True（9 个）与缺省（41 个），没有 False；这 9 个全在 PoolType 模式（9/14）。它不是通用 Capture 开关。写 False 是否等于缺省、是否被支持都未测。
- 本类没有 ClassNameForDebug / _ShortDatabaseName / 字符串字段；50/50 唯一的可读名是 EXPR 导出路径 $/GFX/Everything/Capture_*（50 条全不重复）。无调试名不等于无名字。克隆出的新宏/池是否自动拿到 EXPR 名未知，不要假设引擎靠导名或 id 访问（静态图只靠 ObjectReference）。
- id 不连续：120312–121304，37 段连续、跨度内缺 943 个 id（中间夹着别的宏/条件/生成器等）。必须按 class index 333 过滤，不要按 id 邻接猜。
- 全库对本类的 ObjectReference 入边只有 TSequenceGeneratorDescriptor_Wargame.GeneratorList 一种（266 条）；没有来自 TIAGeneralStrategy / Transition / TEugBListPBaseClass wrapper / TPool* 的入边。没有 wrapper 版 Capture 列表。出边只有 PoolModelList→TPoolModel（55）；ProdProperties/枚举/数值不产生引用。
- 它与“占领”的另一套系统无关：TCapturableModuleDescriptor（单位被占/俘获，EXE CanCapturePawn / IsCapturablePawn / TimeNeededToCapture，动态事件 #122360 “Capture Pawn”）是单位模块；本类是战略 AI 宏。两者无 NDF 引用边（TCapturableModuleDescriptor 深档 :205/:279 已注明）。
- File/scheme：本类不是单位模块，/unit 页从 T-34 进不来（闭包 295 对象 0 命中），data/editor/project.json 无 Capture；只能走表编辑器 / NDF 脚本。改完想观察要跑 AI 对 AI，不能靠单位页。
- TMacroActionDescriptor_* 的 10 个具体类各自重新声明同名字段（prop id 不同：Capture.GenerationType=1834，Attack=1840……）。NDF 中没有 TMacroActionDescriptor_Wargame 这个类的对象；别拿一个 prop id 跨类写。

## 10. 证据（怎么做出的结论）

- 数据 fingerprint：data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 顶层）。2026-12-21 本轮只读重算。
- 类身份：class index 333；50 个对象（ids 120312–121304，37 段连续，跨度 993 个 id 中缺 943）；按实例数排 81/375；50/50 top-level；50/50 有唯一 EXPR 路径且全树 15,874 条路径无重复；全为 $/GFX/Everything/Capture_*（如 120321→…/Capture_neutre、120569→…/Capture_Maintain）。没有 ClassNameForDebug/_ShortDatabaseName/其它字符串属性。
- 声明属性 10 个（prop ids 1834 GenerationType、1835 ProdProperties、1836 PoolModelList、1837 NumberOfMacro、1838 CaptureType、1839 CaptureMinPoolValue、1859 ZoneCrossingFactor、1908 CaptureFearValue、1913 PoolType、1914 CommandUnitStayStill）；schema_reference.json:27548–27702 与此一致（objects=50；used 50/47/47/47/40/33/27/14/9/1）。属性存在签名 8 种。
- 分布（全量 50 只读重算）：GenerationType 1:31/7:9/2:7/8:2/4:1；ProdProperties [1]:25/[1,6]:22/缺 3；PoolModelList 33 个（len1:11、len2:22，55 refs→17 pools→16 tuples）；NumberOfMacro 1:33/2:4/3:3/缺 10；CaptureType 1:38/2:9/缺 3；CaptureMinPoolValue 100:30/40:7/200:5/500:5/缺 3；ZoneCrossingFactor 1.0:14/100.0:7/0.6:5/0.5:1/缺 23；PoolType 31:5/32:4/33:4/34:1/缺 36；CommandUnitStayStill True:9/缺 41；CaptureFearValue 1000.0:1/缺 49。
- 三形态：PoolModelList 模式 33 个（120312,120320,120321,120355,120444,120451,120452,120466,120473,120480,120487,120497,120511,120521,120537,120553,120579,120580,120604,120605,120609,120636,120674,120678,120984,120985,120991,121099,121100,121104,121186,121272,121304）；PoolType 模式 14 个（121122,121132,121135,121137,121145,121146,121147,121157,121158,121159,121170,121171,121172,121173）；只有 GenerationType 的 3 个（120569,120997,121001）。33+14+3=50；Zone 出现 27=20 带池（全部 Gen1/2）+7 PoolType；Prod/CT/Min 各 47（缺的 3 个正好是 Maintain）；PoolType 与 PoolModelList 无交集。
- 入边：递归扫描全库 385,812 条 ObjectReference（LIST/MAPLIST/MAP 也展开）→ target 为本类 266 条，100% 来自 TSequenceGeneratorDescriptor_Wargame.GeneratorList，target class index 0 不匹配；42 个不同 target；150/152 个生成器至少含 1 个 Capture；每生成器 Capture 数 1:68、2:55、3:22、4:3、5:2；64 个生成器的第 0 项是 Capture；29 个的末项是 Capture；去重 (generator,capture) 238 对；同生成器内重复：120321 在 8 个生成器、120320 在 4 个，120452/120521/120537/120553/120991 各 1。无其它类/属性入边。
- 出边：55 条全部 PoolModelList→TPoolModel（target class 346）；17 个不同池（84 个 TPoolModel 的 20.2%）；池引用榜 120573=9，120563/120564/120599/120666=5，120574=4，120572/120593/120611/120661=3，120600/120622/120800=2，120598/120610/120614/120637=1；16 种 tuple，最高频 (120563,120564)×5；池元素数 1–7，ΣPrice×Nb 100–690。
- 池与阈值数值旁证：33/33 带池对象的 CaptureMinPoolValue ≤ 其列表中最大的池 ΣPrice×Nb；120521 min=100 而唯一池 120661 的 Σ=100（ratio 1.0）；120355/120580/120605/120609 min=500 而池 120593/120800 Σ=525（0.952）；120320 min=40 而 120572 Σ=170、120573 Σ=175；120355 min=500 却 > 第二池 120573 的 175，说明阈值不是“每个池都要 ≥”。仅相关，无代码。
- 命名/模式相关：Gen2 的 7 个全叫 *_egalisateur 且全缺 NumberOfMacro；Gen4/8 的 3 个全叫 *Maintain* 且只有 GenerationType；Gen7 的 9 个 Capture 为 3secteurSuite/1secteur/1secteur_2KW/ZoneSupplementaire_T55s/CN 等；Num>1 的 7 个中 5 个名含 secteurSuite/3secteurs（120480=2、120444=1、120473=2 是反例）；CT2 的 9 个全在 PoolType 模式且全名含 Tuto_4/5、Deploiement、Zone*；Stay 9 个全在 PoolType 模式。
- 策略可达（沿用 TSequenceGenerator 深档 Origine 门控假设）：41/50 个 Capture 可达；9 个不可达 = 8 个无生成器入边 + 120674（仅被 120547/121305 引用，两者只在不可达生成器）；40/41 个策略至少有一个可达 Capture；唯一没有 Capture 的策略 #120254（0 transition、FirstGenerator #120500=14×Test）。共享：120569 108 槽/108 生成器/39 静态策略/38 可达策略；120321 34/19/17；120320 18/14/14；120579 15/15/5；120580 15/15/9；120355 9/9/9。
- RTTI（archive/shelved/reverse_engineering/re_rtti.txt）：TMacroActionDescriptor_Capture:12029、TMacroAction_Capture:12030、TTreeGenerator_CaptureZoneMarine:12027、TTreeGenerator_CaptureZone:12028、TMacroActionDescriptor_Wargame:12005；TCaptureType traits 11910–11911/12101、TMacroActionGenerationType 11912–11913/12103、TProdProperty list 11914–11917/12104、vector<refptr<TPoolModel>> 12105。
- EXE 属性注册（data/orig/WarGame3.exe.orig 30,103,040 B；SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE；pefile+capstone 只读）：子类注册函数 VA 0x1074180 依次注册 CaptureType(+0x48)、ZoneCrossingFactor(+0x4c)、CaptureMinPoolValue(+0x50)、CaptureFearValue(+0x54)、CommandUnitStayStill(+0x58)；基类注册函数 VA 0x10742b0 注册 GenerationType(+0x0c)、ProdProperties(+0x10)、PoolModelList(+0x20)、PoolType(+0x30)、LaunchASAP_RatioMin(+0x34)、RatioMax(+0x38)、WithdrawalFactor(+0x3c)、NumberOfMacro(+0x40)、MaintainForever(+0x44)、MaintainDescriptor(+0x45)；对象大小 0x5c。字符串 xref：CaptureType VA 0x19f4880←.text 0x107418c 等。
- EXE 字符串：类属性名块 0x15f3c60(TMacroActionDescriptor_Capture)、0x15f3c80 CaptureType、0x15f3c8c ZoneCrossingFactor、0x15f3ca0 CaptureMinPoolValue、0x15f3cb4 CaptureFearValue、0x15f3cc8 CommandUnitStayStill；紧接 0x15f3ce0 'Plus d'unite de commandement dans le deck.' 与 0x15f3d60 'No More Command Unit'；基类块有 0x15f4660 “Impossible d'obtenir les unites (deck vide?)”、0x15f4690 “Impossible de produire l'unite de commandement”、0x15f46c0 “Le deck est vide, impossible de produire assez d'unite pour faire la mission”、0x15f4710 “Toutes les unites sont mortes et il n'y a ni production infinie, ni renfort”。
- T-34：Unit_T34_85M #19914 的 ObjectReference BFS 闭包 = 295 对象 / 107 类；TMacroActionDescriptor_* 0、TSequence* 0、TIAGeneralStrategy* 0、TPoolModel 0。data/editor/project.json 含 'Capture' = False。
- 交叉检查：TSequenceGeneratorDescriptor_Wargame.json 的 macro_action_anatomy Capture (objects 50, referenced 42, occurrences 266) 与本轮一致；TPoolModel.json macro_class_stats Capture (50 objects, 33 with_poolmodellist, 55 refs, 17 pools, 16 tuples, len1 11/len2 22) 一致；docs/UNIT_SCHEMA.md:343（50 实例/10 属性）一致；archive/shelved/bigmek_data/schema/class_schema_all.json 的 TMacroActionDescriptor_Capture (50 objects, 10 props) 一致。
- 本轮脚本：%TEMP%\wgr_cap_audit1..6.py、wgr_cap_stats.py、wgr_cap_derive.py、wgr_cap_build*.py（只读，未入库）；EXE 分析用 pefile+capstone 只读。
- 社区/外部：WGRD Mod Toolkit units.md/decks.md、rd_mod docs 对 CaptureMinPoolValue/ZoneCrossingFactor/TMacroActionGenerationType/PoolModelList 0 直接命中；web_search（2026-12-21，TMacroActionGenerationType / TProdProperty / CaptureMinPoolValue / ZoneCrossingFactor / CommandUnitStayStill）无 Wargame 专页；Steel Division: Normandy 44 官方 Modding Manual（经 TSequenceGenerator 深档引用）确认 IAStrat 的 TSequenceGeneratorDescriptor/MacroAction/TPoolModel 概念，但没有本类字段。

## 11. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

> 子 Agent 未启动游戏、未改 NDF。以下只是规格；建议先对照 TPoolModel 档 TPM-T7/T8。

### CAP-T1-generationtype-modes

- **status**：`not_run`
- **what**：验证 GenerationType 的五个原版值（1/2/4/7/8）是不是“生成模式”开关。先做隔离：克隆一个策略的生成器（推荐 AI Attack 的 #119956/策略 #119926，或 AI Tuto 1 的 #121126），把 GeneratorList 里的 Capture 换成克隆自 #120321 的对象。A=原 Gen1（Prod[1,6],Num1,CT1,Min100,Zone1.0,pools[120574,120573]）；B=仅把 GenerationType 改 2 并删 NumberOfMacro（照 7 个 *_egalisateur 的形态）；C=改 7（照 #120312 的形态：Prod[1]、去掉 Zone）；D=改 4 并删光其它所有字段（照 #120569）；E=改 8 并删光其它字段（照 #121001）。固定地图/难度/种子 AI 对 AI 每臂 ≥3 局，记录是否生成占领部队、第一次占领时间、同时/累计占区数、是否只维持既有占区、是否报错。判读：B 变成更“均衡/少量”的占领→Gen2≈egalisateur；D/E 只维持旧占区不派新队→Maintain；C 一次生成多扇区→Gen7≈脚本/分区；全无差别则 GenerationType 在该情形不是行为开关。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### CAP-T2-numberofmacro

- **status**：`not_run`
- **what**：NumberOfMacro 是否=要生成的占领宏/扇区份数。用 #120321（Num1）克隆出 Num=2、Num=3 两臂；用 #120312（Num3）克隆出 Num=1 臂；都只放进隔离后的 generator（不要动原共享对象）。固定种子 AI 对 AI ≥3 局，记录同一时刻需要占领的目标区数量、各波次/扇区顺序、总派兵量、是否并行。判读：Num 增大→同时要求更多扇区/更多占领动作 → 数量=份数/扇区数；不变→另有所指（也许只在某些 GenerationType 或战役里用）。另对照 GeneratorList 把同一 #120521 写 5 次的 #120275，确认“列表重复”与 Num 是否叠加。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### CAP-T3-captureminpoolvalue

- **status**：`not_run`
- **what**：CaptureMinPoolValue 是否是“池价值 ≥ 阈值才发起占领”的门槛。以 #120521（Min100；唯一样本池 #120661 的 ΣPrice×Nb=100）和 #120355（Min500；主池 #120593 Σ=525、副池 #120573 Σ=175）两组做：A 原版；B 把 Min 降半（50/250）；C 把 Min 抬高（200/600）；D 深克隆对应池与元素，把元素 Price/Nb 调到 Σ=50（120521）或 250/700（120355），Min 不变。固定种子观察 Capture 是否触发/延迟/彻底不触发、目标选择与派兵量。判读：C/D 更难触发、B 更易→阈值是池价值；只看时间不看池价→不是价值门槛。注意 120355 的 min=500 大于副池 175，所以“整组池逐个都≥”不成立；需分“单池价值 / 某主池 / 全池求和”三种公式验证。与 TPoolModel 档 TPM-T7 联合。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### CAP-T4-zonecrossingfactor

- **status**：`not_run`
- **what**：ZoneCrossingFactor 如何影响跨区选择。用 #120355（Zone0.6；9 个生成器/9 策略共享，必须克隆宏+generator 或整套策略）克隆出 0.6/1.0/100.0/0.0（及可测的 5.0）多臂；用 #120320（Zone1.0）作对照。在带明显前线/多分区的地图上，固定种子 AI 对 AI 每臂 ≥3 局，记录占领目标位于己方区/相邻区/敌后区的比例、首占时间、是否越区派兵、失败率。判读：100.0 时不再越区→高值=禁止/重罚；0.6 比 1.0 更常越区→低值=放宽（乘数）；反之（0.6 更保守）→它是保守度阈值。再验证它是否改变 CaptureMinPoolValue 的有效门槛。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### CAP-T5-commandunitstaystill

- **status**：`not_run`
- **what**：CommandUnitStayStill=True 是否锁住 AI 的指挥单位（CV）/禁止它去占区。用 AI Tuto 1 的 #121122（Stay=True，gen #121126）或其同族的 #121132：A=原版；B=克隆 #121122 删 Stay（或用 121132 的克隆改 False）；C=克隆一个带 PoolModelList 的常规 Capture（如 #120321）加 Stay=True。跑对应教程/遭遇战固定种子，记录指挥单位是否离开出生区、是否跟随占领队、是否跑到目标区、占区是否成功/是否卡住、是否报“没有更多指挥单位”。判读：B 中 CV 开始移动/占区失败→True 确实是“让指挥单位原地待命”；无变化→字段未被此路径读取或只影响选 CV。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### CAP-T6-capturetype

- **status**：`not_run`
- **what**：CaptureType 1↔2 的差别。用 PoolType 教程对象：#121157（CT2，AI Tuto 4 的 gen #121165）、#121122（CT1，AI Tuto 1 的 gen #121126），各自克隆出 CT 翻转臂（2→1、1→2），其余字段不变。跑对应教程/固定种子，记录占区目标/先后顺序、是否要等条件、是否生成兵、是否报错。也可克隆 #120321（CT1）改 CT2 放进普通遭遇战。判读：CT 改变触发/占区方式→是类型开关；无差→只是分类/校验或与场景绑定。重点看 33 个带池的对象全是 CT1、CT2 全在 PoolType 模式这一强相关。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### CAP-T7-pooltype-preset

- **status**：`not_run`
- **what**：PoolType 31–34 是否=按动作族分段的“预设池/目标区类型”，以及它与 PoolModelList 的优先级。用 AI Tuto 1 的 #121122（PoolType31，无池列表，StayTrue）：A=31 原版；B=32；C=33；D=34；E=克隆后删 PoolType 并加 PoolModelList=[120574,120573]；F=保留 PoolType 又加 PoolModelList。跑对应教程/固定种子，记录目标区选择（中立/防御/进攻/近玩家？）、是否派兵、派出哪些兵种、是否报错/退回。判读：改 PoolType 就换目标区或池预设→PoolType 是预置选择器；E 仍可跑→两模式可互换；F 只有其一被读→看优先级。跨类旁证：Attack/Defense 11–13、Deploy 1、Supply 61、AirStrike 81–82。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### CAP-T8-prodproperties

- **status**：`not_run`
- **what**：ProdProperties 里的 1/6 分别影响什么。克隆 #120321（Prod[1,6]；pools[120574,120573]）出：A 原版；B 删 6 只留 [1]；C 改成 [1,8] 或空表（若加载）；D 克隆 #120312（Prod[1]；pools[120563,120564]）加 6→[1,6]。隔离到克隆的 generator/策略，固定种子 AI 对 AI ≥3 局，记录来自海上池 #120573 的单位占比、总采购兵种分布、派兵量、是否报“无法生产”。判读：去掉 6 后海上/某类产线消失→6 对应某类生产属性；无差→ProdProperties 是别的用途或不影响 Capture 选兵。它也恰好与 2KW/Gen7 全 [1] 强相关，注意混杂因素。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### CAP-T9-capturefearvalue

- **status**：`not_run`
- **what**：CaptureFearValue=1000 是什么阈值。用 #120991（唯一 Fear1000、Zone0.5、Min500，属策略 #121068 的 gen #121055/#121056；#121055 重复引用它 2 次）：A=原版；B=克隆后删 Fear；C=改 0；D=克隆 #120355（无 Fear）加 Fear=1000。隔离到克隆 generator（两处引用都要换）与固定种子，选“敌方在占区附近”的场景。记录是否放弃/推迟该次占领、目标是否换、派兵数、是否撤退。判读：Fear 高→更早放弃/绕开→是恐惧/威胁阈值；无差→可能只影响别的模式/只是试验遗留。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

### CAP-T10-clone-and-defaults

- **status**：`not_run`
- **what**：克隆隔离与缺省语义。A=克隆 #120321 宏 + 克隆 generator #119959（注意它被策略 #119927 等用），只换 GeneratorList 中对应项，确认原版行为不变、克隆只在目标策略生效；记录新对象是否 top-level、有无 EXPR 名（原版 50/50 有）；B=克隆 #120321 后删 ZoneCrossingFactor（原 1.0）看是否等价；C=分别删 CaptureType、ProdProperties、NumberOfMacro、CaptureMinPoolValue（每个单独克隆）看默认是否等价于原值；D=克隆 #120321 把 PoolModelList 指到新建/克隆的空池或 clone 池，看加载与占区是否正常。判读：B/C 等价→缺省是安全值，可用于理解 Maintain 的缺省；不等价→从行为反推默认。D 可验证空列表/新对象是否被引擎接受。
- **result**：not_run（未启动游戏；本 Agent 只写实验规格）

## 12. 开放问题（Open Questions）

- TMacroActionGenerationType 的成员名/官方语义：EXE 里只有 RTTI 类型名（和模板 traits），NDF 没有枚举对象，EXE 没有枚举成员字符串。Capture 的 1/2/4/7/8 目前只按命名/分布解释为 常规 / egalisateur / Maintain / 分区脚本 / Maintain变体——确切定义与边界未证；0/3/5/6/9 在 Capture 中从未出现（3=Test、5=Defense、6=Attack、9=Reco 是跨类同值相关，不是官方标签）。
- ProdProperties（TProdProperty）的 1..8 各是什么？为何 Capture 只用 [1] 与 [1,6]？为何 2KW/Gen7/多数教程全 [1]，常规/平衡 Capture 全 [1,6]？6 是否=海上/某类产线？它是否与 TPoolModel 的兵种槽位、单位生产条件/可用性、或“production infini / renfort”有关？
- CaptureType（TCaptureType）1 与 2 的行为差别：2 只见于 9 个 PoolType 教程/部署/分区对象，但同一族另有 5 个 CT=1；带池对象 33/33 是 1。它决定触发条件、占区方式、是否等待玩家，还是只是场景分类/校验标签？
- PoolType 31–34 的含义：是否按动作族分段的“预置池类型/目标区类型”（31 中立/中央/部署，32 防御/中间，33 进攻/出发，34 玩家附近）？它是否是从硬编码表里选预设兵种池？与 PoolModelList 的优先级/并存时谁生效？为何 Capture 的值域是 31–34（Attack/Defense 11–13、Supply 61、AirStrike 81–82）？
- CaptureMinPoolValue 的确切算法：比较对象是 ΣPrice×Nb？单池、主（第一）池、某一阈值池，还是 PoolModelList 全池求和/最大？是“达到才发动”、“低于就放弃”、“等待积累到”还是概率权重？除 120521（min=100=唯一池Σ=100）外，120355 的 min=500 大于副池 175、小于主池 525，说明至少不是“每个池都要 ≥”。缺省（3 个 Maintain）时的默认值是 0 还是其它？
- ZoneCrossingFactor 的确切公式与方向：是成本/评分乘数、阈值系数还是概率；<1（0.5/0.6）表示更愿意跨区（惩罚小）还是更保守（门槛低）？100.0 是否近似“禁止跨区”（7 个教程对象）？缺省（23 个）是 1.0 还是别的？它与 zone 图/前线 TFrontLineType 如何交互？
- CaptureFearValue 的语义：唯一 #120991 的 1000.0，“Fear”是敌军威胁评估、损失厌恶、还是放弃阈值？是否与战斗/损失计算里的 fear 值有关？为什么只在 Capture_attaque_conquete 有、是否只影响 conquest 策略 #121068？缺省时的默认值是什么？
- CommandUnitStayStill 的确切行为：是强制指挥单位（CV）原地不动、只让其它单位占区，还是让 AI 不再产 CV/不派 CV？如何与“牌组里多个指挥单位”（EXE 串 'Plus d'unite de commandement dans le deck.'）和 'No More Command Unit' 交互？写 False 是否等于缺省？为什么只在 9 个 PoolType 教程对象上写 True？
- NumberOfMacro 的语义：是每个描述符要创建的 Capture 宏动作数（=扇区数）、要同时占的目标数，还是生成重试次数？它如何与 GeneratorList 中同一 Capture 的重复出现相乘/相加（#120521 在 #120275 中出现 5 次但 Num=1；#120312 Num=3 只出现 1 次）？为什么 Gen2 及 Gen4/8 的 10 个对象省略它，缺省是 0 还是 1？
- 缺省属性的默认值：Game 读取“未写的属性”时使用构造默认值（本类有 3 个只写 GenerationType 的 Maintain 对象，其余 9 个字段全部缺省）。EXE 反汇编只确认了注册/offset，没有追到构造函数；Zone 缺省是否=1.0、CT 缺省、Num 缺省、Min 缺省、Prod 缺省、Pool 缺省均未知（CAP-T10）。
- 多个池的组合/顺序语义：PoolModelList 1–2 个池（陆+海）时，是并集供选、按顺序优先、还是按地图/阵营只取一个？是否要所有池都达到 CaptureMinPoolValue，还是按主池？#120537（LightCapture + Marine_Skirmish01）与 #120304 的 [NeutralCapture + Marine_Skirmish01] 怎样合并？原版列表 1–2 项、无重复；顺序有语义吗？能否加第 3 项或空表？
- 8 个无生成器入边的对象（120984、120985、120997、121099、121100、121186、121272、121304）和 120674（只被不可达生成器引用）：是废弃/未启用模板、被场景/战役按导出名硬编码读取，还是将来版本预留？尤其 #120997 Capture_Maintain_Launched 与 #121304 Capture_Mixte_Standard（名字像模板却没人用）。
- 静态图之外是否还有读取路径：本类 266 条入边只来自 GeneratorList，但引擎是否按 EXPR 名（Capture_legere 等）加载默认宏、或在 Army General/教程脚本里用 ID 直接引用？克隆出的新对象没有 EXPORT 名是否可被 AI 使用（原版 50/50 有 EXPR 名）？
- 运行时消费者究竟是哪段代码：RTTI 有 TMacroAction_Capture 与 TTreeGenerator_CaptureZone / TTreeGenerator_CaptureZoneMarine，但从描述符到这些类的函数级数据流未跟踪；字段由谁读取、在哪个阶段（生成前/每 tick）读取、改了是否需重开遭遇战/重新生成策略，均未证（未启动游戏）。
- 与 Groupe de combat / 单位级 TIAStratModuleDescriptor 的关系：宏选池→TPoolElement→TypePriority 与单位的 TIAStratModuleDescriptor.TypeForPoolSelection 用同一个 TEnumUnitTypeForPool；但 Capture 宏是否直接引用单位级模块、其 CommandUnitStayStill 是否与单位的行为/士气/命令字段配合，未知。
- 2KW/BvD/CN 等场景变体（Gen7、无 Zone、Prod[1]；5 个 2KW Gen1 也缺 Zone）与基础版（Gen1、Zone∈{0.5,0.6,1.0}、Prod[1,6]）的差异，是历史补丁遗留、地图版本差异，还是 ZoneCrossingFactor/ProdProperties 后加字段时这些变体没补？
- 枚举 TProdProperty 的其他值（2/3/4/5/7/8）在别的宏类中的语义，以及 TMacroActionGenerationType 在 Wait/Deploy/Test/Reco 上（7/3/9 等）是否与 Capture 同义；本档只从跨类分布旁证，无可读标签。
- 同名 PoolType 是否来自同一个 C++ 枚举但按动作使用不同子域（1/11–13/31–34/61/81–82），还是多个不同字段巧合同名？TPoolModel.PoolType=2 与此毫无关系；如果知道原枚举成员表能解决 31–34 的命名。

## 13. 来源（Sources）

- docs/modules/DEEP_PLAN.md §2（L27–L47 深度档案格式）与 §3（只读边界）
- docs/modules/DEEP_QA.md（14 必填键、key_fields 全覆盖、tests not_run）
- data/reports/schema_reference.json:27548–27702（TMacroActionDescriptor_Capture：50 对象、10 属性、fill；本次重算一致）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65…；126,019 对象 / 375 类 / 1,996 属性；只读 core/ndf.py 全量解析）
- docs/UNIT_SCHEMA.md:343（TMacroActionDescriptor_Capture 50 / 10）；docs/NDF_DATA_GRAMMAR.md §1.2–1.4（L39–86 类型与硬规则）；docs/UNIT_AUTHORING_GUIDE.md §1.3–1.4（L75–94）、§4.2–4.4（L420–487 克隆）
- docs/modules/05-identity-logic.md:181–196（旧浅档 TIAStratModuleDescriptor；grep Capture/MacroAction/PoolModelList 0 命中）；docs/modules/00-overview.md（同 0 命中）
- docs/modules/deep/TPoolModel.json & TPoolModel.md（84 池 / 335 元素 / 249 宏引用；Capture 33 宏/55 refs/17 池/16 tuple；TPM-T7 阈值实验）；docs/modules/deep/TPoolElement.json & TPoolElement.md（元素字段、ΣPrice×Nb）
- docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json & .md（152 生成器 / 1,054 项 / 163 宏；Capture 50 objects/42 used/266 occurrences；strategy_table 与 reachability）；docs/modules/deep/TIAGeneralStrategyTransition.json
- docs/modules/deep/TCommandManagerModuleDescriptor.md:125（提到 9 个 Capture 的 CommandUnitStayStill=True 与 CV 占区要静止的外部说法；无引用边）；docs/modules/deep/TCapturableModuleDescriptor.md:205,279（另一套 capture 概念，无数据边）
- archive/shelved/reverse_engineering/re_rtti.txt:11910–11917,12005,12027–12030,12101–12105（TCaptureType/TMacroActionGenerationType/TProdProperty 与 Capture 类）
- data/orig/WarGame3.exe.orig（30,103,040 B；SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE）；只读 pefile+capstone 属性注册 0x1074180/0x10742b0 与字符串 0x15f3c60–0x15f3d60,0x15f4610–0x15f4710
- archive/shelved/bigmek_data/schema/class_schema_all.json（旧统计：TMacroActionDescriptor_Capture 50 / 10 properties）；archive/shelved/bigmek_data/schema/component_audit.json（同）；archive/shelved/projects/editor/zh_labels.json（CaptureMinPoolValue 自动标签「最小值」等，不可靠）
- https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf（Eugen · Steel Division: Normandy 44 Modding Manual 的 AI 节，经 TSequenceGenerator 深档引文；本类字段未提）
- https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/（Modding AI and game speed；只谈 unit IAStrat，无本类字段）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md、decks.md（grep CaptureMinPoolValue/ZoneCrossingFactor/TMacroActionGenerationType/PoolModelList 无直接条目；units.md 只有 LoadRadius/RadiusCapture）
- archive/research/rd_mod-src/development/docs/*（0 命中）与 development/mod/model_sources/*/source/units/*.unit.wsd（无 Capture macro 字段）
- 2026-12-21 web_search："TMacroActionGenerationType" / "TProdProperty" / "CaptureMinPoolValue" / "ZoneCrossingFactor" / "CommandUnitStayStill" / "TMacroActionDescriptor_Capture" → 无 Wargame 专页（仅其它游戏同名名或通用工具页）；Steel Division 官方手册是唯一相关的同引擎概念来源
- 本轮只读脚本：%TEMP%\wgr_cap_audit1..6.py、wgr_cap_stats.py、wgr_cap_derive.py、wgr_cap_build_json.py、wgr_cap_build_md.py（未入库）

## 附录 A：50 个 Capture 实例全表

图例：形态 `池`=PoolModelList、`类型`=PoolType、`仅Gen`=只写 GenerationType；`—`=缺省。Pools 列写 `池id(ΣPrice×Nb)`。`refs/gens/reach` = GeneratorList 槽位 / 不同生成器 / Origine 门控可达策略数。

| id | 导出名 | 形态 | Gen | Prod | Num | CT | Min | Zone | PT | Stay | Fear | Pools(Σ) | refs/gens/reach |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| 120312 | Capture_3secteurSuite | 池 | 7 | [1] | 3 | 1 | 100 | — | — | — | — | 120563(Σ400), 120564(Σ250) | 4/4/2 |
| 120320 | Capture_defense | 池 | 1 | [1,6] | 1 | 1 | 40 | 1 | — | — | — | 120572(Σ170), 120573(Σ175) | 18/14/14 |
| 120321 | Capture_neutre | 池 | 1 | [1,6] | 1 | 1 | 100 | 1 | — | — | — | 120574(Σ300), 120573(Σ175) | 34/19/17 |
| 120355 | Capture_attaque | 池 | 1 | [1,6] | 1 | 1 | 500 | 0.6 | — | — | — | 120593(Σ525), 120573(Σ175) | 9/9/9 |
| 120444 | Capture_3secteurSuite_BvD | 池 | 7 | [1] | 1 | 1 | 100 | — | — | — | — | 120563(Σ400), 120564(Σ250) | 2/2/1 |
| 120451 | Capture_defense_T_BvD | 池 | 1 | [1,6] | 1 | 1 | 40 | 1 | — | — | — | 120598(Σ170), 120599(Σ225) | 1/1/1 |
| 120452 | Capture_neutre_T_BvD | 池 | 1 | [1,6] | 1 | 1 | 100 | 1 | — | — | — | 120600(Σ300), 120599(Σ225) | 2/1/1 |
| 120466 | Capture_3secteurSuite_T_BvD | 池 | 7 | [1] | 3 | 1 | 100 | — | — | — | — | 120610(Σ400) | 2/2/1 |
| 120473 | Capture_3secteurSuite_CN | 池 | 7 | [1] | 2 | 1 | 100 | — | — | — | — | 120611(Σ325) | 2/2/1 |
| 120480 | Capture_3secteurSuite_2KW | 池 | 1 | [1] | 2 | 1 | 100 | — | — | — | — | 120614(Σ690) | 2/2/1 |
| 120487 | Capture_2secteurSuite_2KW_terrestre | 池 | 1 | [1] | 2 | 1 | 100 | — | — | — | — | 120622(Σ420) | 1/1/1 |
| 120497 | Capture_2secteurSuite_2KW_defense | 池 | 1 | [1] | 2 | 1 | 100 | — | — | — | — | 120637(Σ620) | 1/1/1 |
| 120511 | Capture_neutre_eco | 池 | 1 | [1,6] | 1 | 1 | 100 | 0.6 | — | — | — | 120574(Σ300), 120573(Σ175) | 1/1/1 |
| 120521 | Capture_legere | 池 | 1 | [1,6] | 1 | 1 | 100 | 1 | — | — | — | 120661(Σ100) | 7/3/1 |
| 120537 | Capture_Mixte_leger | 池 | 1 | [1,6] | 1 | 1 | 200 | 1 | — | — | — | 120661(Σ100), 120666(Σ325) | 4/2/2 |
| 120553 | Capture_Marine_Standard | 池 | 1 | [1,6] | 1 | 1 | 200 | 1 | — | — | — | 120666(Σ325) | 3/2/2 |
| 120569 | Capture_Maintain | 仅Gen | 4 | — | — | — | — | — | — | — | — | — | 108/108/38 |
| 120579 | Capture_neutre_egalisateur | 池 | 2 | [1,6] | — | 1 | 100 | 1 | — | — | — | 120574(Σ300), 120573(Σ175) | 15/15/5 |
| 120580 | Capture_attaque_egalisateur | 池 | 2 | [1,6] | — | 1 | 500 | 0.6 | — | — | — | 120593(Σ525), 120573(Σ175) | 15/15/9 |
| 120604 | Capture_neutre_egalisateur_T_BvD | 池 | 2 | [1,6] | — | 1 | 100 | 1 | — | — | — | 120600(Σ300), 120599(Σ225) | 3/3/1 |
| 120605 | Capture_attaque_egalisateur_T_BvD | 池 | 2 | [1,6] | — | 1 | 500 | 0.6 | — | — | — | 120800(Σ525), 120599(Σ225) | 1/1/1 |
| 120609 | Capture_attaque_T_BvD | 池 | 1 | [1,6] | 1 | 1 | 500 | 0.6 | — | — | — | 120800(Σ525), 120599(Σ225) | 1/1/1 |
| 120636 | Capture_1secteur_2KW_terrestre | 池 | 1 | [1] | 1 | 1 | 100 | — | — | — | — | 120622(Σ420) | 1/1/2 |
| 120674 | Capture_Mixte_egalisateur | 池 | 2 | [1,6] | — | 1 | 200 | 1 | — | — | — | 120661(Σ100), 120666(Σ325) | 2/2/0 |
| 120678 | Capture_Marine_egalisateur | 池 | 2 | [1,6] | — | 1 | 200 | 1 | — | — | — | 120666(Σ325) | 5/5/2 |
| 120984 | Capture_defense_egalisateur | 池 | 2 | [1,6] | — | 1 | 100 | 1 | — | — | — | 120572(Σ170), 120573(Σ175) | 0/0/0 |
| 120985 | Capture_defense_ATK | 池 | 1 | [1,6] | 1 | 1 | 40 | 1 | — | — | — | 120572(Σ170), 120573(Σ175) | 0/0/0 |
| 120991 | Capture_attaque_conquete | 池 | 1 | [1,6] | 1 | 1 | 500 | 0.5 | — | — | 1000 | 120593(Σ525), 120573(Σ175) | 3/2/1 |
| 120997 | Capture_Maintain_Launched | 仅Gen | 8 | — | — | — | — | — | — | — | — | — | 0/0/0 |
| 121001 | Capture_Maintain_DEF | 仅Gen | 8 | — | — | — | — | — | — | — | — | — | 3/3/1 |
| 121099 | Capture_1secteur | 池 | 7 | [1] | 1 | 1 | 100 | — | — | — | — | 120563(Σ400), 120564(Σ250) | 0/0/0 |
| 121100 | Capture_1secteur_BvD | 池 | 7 | [1] | 1 | 1 | 100 | — | — | — | — | 120563(Σ400), 120564(Σ250) | 0/0/0 |
| 121104 | Capture_3secteurs | 池 | 7 | [1] | 3 | 1 | 100 | — | — | — | — | 120563(Σ400), 120564(Σ250) | 1/1/1 |
| 121122 | Capture_neutre_Tuto_1 | 类型 | 1 | [1] | 1 | 1 | 100 | — | 31 | True | — | — | 1/1/1 |
| 121132 | Capture_neutre_Tuto_2 | 类型 | 1 | [1] | 1 | 1 | 100 | 100 | 31 | True | — | — | 1/1/1 |
| 121135 | Capture_defense_Tuto_2 | 类型 | 1 | [1] | 1 | 1 | 40 | 100 | 32 | True | — | — | 1/1/1 |
| 121137 | Capture_attaque_Tuto_2 | 类型 | 1 | [1] | 1 | 1 | 100 | 100 | 33 | True | — | — | 1/1/1 |
| 121145 | Capture_Deploiement | 类型 | 1 | [1,6] | 1 | 2 | 100 | 100 | 31 | True | — | — | 1/1/1 |
| 121146 | Capture_Deploiement_Faible | 类型 | 1 | [1,6] | 1 | 1 | 100 | 100 | 33 | True | — | — | 1/1/1 |
| 121147 | Capture_ZoneSupplementaire_T55s | 类型 | 7 | [1] | 1 | 2 | 40 | 100 | 32 | True | — | — | 1/1/1 |
| 121157 | Capture_neutre_Tuto_4 | 类型 | 1 | [1] | 1 | 2 | 100 | 100 | 31 | True | — | — | 2/2/1 |
| 121158 | Capture_defense_Tuto_4 | 类型 | 1 | [1] | 1 | 2 | 40 | — | 32 | — | — | — | 1/1/1 |
| 121159 | Capture_attaque_Tuto_4 | 类型 | 1 | [1] | 1 | 2 | 100 | — | 33 | — | — | — | 1/1/1 |
| 121170 | Capture_ZoneDepart_Tuto_5 | 类型 | 1 | [1] | 1 | 2 | 100 | — | 33 | True | — | — | 1/1/1 |
| 121171 | Capture_ZoneProcheJoueur_Tuto_5 | 类型 | 1 | [1] | 1 | 2 | 100 | — | 34 | — | — | — | 1/1/1 |
| 121172 | Capture_ZoneCentrale_Tuto_5 | 类型 | 1 | [1] | 1 | 2 | 100 | — | 31 | — | — | — | 1/1/1 |
| 121173 | Capture_ZoneIntermediaire_Tuto_5 | 类型 | 1 | [1] | 1 | 2 | 40 | — | 32 | — | — | — | 1/1/1 |
| 121186 | Capture_1secteur_2KW | 池 | 1 | [1] | 1 | 1 | 100 | — | — | — | — | 120611(Σ325) | 0/0/0 |
| 121272 | Capture_1secteur_CN | 池 | 7 | [1] | 1 | 1 | 100 | — | — | — | — | 120611(Σ325) | 0/0/0 |
| 121304 | Capture_Mixte_Standard | 池 | 1 | [1,6] | 1 | 1 | 200 | 1 | — | — | — | 120574(Σ300), 120666(Σ325) | 0/0/0 |

## 附录 B：17 个被 Capture 使用的 TPoolModel

| 池 id | 导出名 | 元素数 | ΣPrice×Nb | Capture 引用数 | Capture users |
|---|---|---:|---:|---:|---|
| 120573 | PoolModel_NeutralCaptureMarine | 2 | 175 | 9 | 120320, 120321, 120355, 120511, 120579, 120580, 120984, 120985, 120991 |
| 120563 | PoolModel_Capture_Statique_Infanterie_export | 6 | 400 | 5 | 120312, 120444, 121099, 121100, 121104 |
| 120564 | PoolModel_Capture_Marine | 2 | 250 | 5 | 120312, 120444, 121099, 121100, 121104 |
| 120599 | PoolModel_NeutralCaptureMarine_T_BvD | 3 | 225 | 5 | 120451, 120452, 120604, 120605, 120609 |
| 120666 | PoolModel_Capture_Marine_Skirmish01 | 3 | 325 | 5 | 120537, 120553, 120674, 120678, 121304 |
| 120574 | PoolModel_NeutralCapture | 5 | 300 | 4 | 120321, 120511, 120579, 121304 |
| 120572 | PoolModel_DefCapture | 3 | 170 | 3 | 120320, 120984, 120985 |
| 120593 | PoolModel_ATKCapture | 5 | 525 | 3 | 120355, 120580, 120991 |
| 120611 | PoolModel_Capture_Marine_CN1 | 3 | 325 | 3 | 120473, 121186, 121272 |
| 120661 | PoolModel_LightCapture | 3 | 100 | 3 | 120521, 120537, 120674 |
| 120600 | PoolModel_NeutralCapture_T_BvD | 5 | 300 | 2 | 120452, 120604 |
| 120622 | PoolModel_Capture_Statique_Infanterie_T_2KW | 7 | 420 | 2 | 120487, 120636 |
| 120800 | PoolModel_ATKCapture_T_BvD | 5 | 525 | 2 | 120605, 120609 |
| 120598 | PoolModel_DefCapture_T_BvD | 3 | 170 | 1 | 120451 |
| 120610 | PoolModel_Capture_Statique_Infanterie_T_BvD | 6 | 400 | 1 | 120466 |
| 120614 | PoolModel_Capture_Marine_light_2KW1 | 3 | 690 | 1 | 120480 |
| 120637 | PoolModel_Capture_Statique_Infanterie_defense_T_2KW | 7 | 620 | 1 | 120497 |

## 附录 C：16 种 PoolModelList tuple（按复用次数降序）

| tuple（池 id） | 次数 | 池名 | Σ 池值 | 例 Capture（Min） |
|---|---:|---|---|---|
| (120563, 120564) | 5 | PoolModel_Capture_Statique_Infanterie_export / PoolModel_Capture_Marine | [400, 250] | #120312 (Min 100) |
| (120572, 120573) | 3 | PoolModel_DefCapture / PoolModel_NeutralCaptureMarine | [170, 175] | #120320 (Min 40) |
| (120574, 120573) | 3 | PoolModel_NeutralCapture / PoolModel_NeutralCaptureMarine | [300, 175] | #120321 (Min 100) |
| (120593, 120573) | 3 | PoolModel_ATKCapture / PoolModel_NeutralCaptureMarine | [525, 175] | #120355 (Min 500) |
| (120611,) | 3 | PoolModel_Capture_Marine_CN1 | [325] | #120473 (Min 100) |
| (120600, 120599) | 2 | PoolModel_NeutralCapture_T_BvD / PoolModel_NeutralCaptureMarine_T_BvD | [300, 225] | #120452 (Min 100) |
| (120622,) | 2 | PoolModel_Capture_Statique_Infanterie_T_2KW | [420] | #120487 (Min 100) |
| (120661, 120666) | 2 | PoolModel_LightCapture / PoolModel_Capture_Marine_Skirmish01 | [100, 325] | #120537 (Min 200) |
| (120666,) | 2 | PoolModel_Capture_Marine_Skirmish01 | [325] | #120553 (Min 200) |
| (120800, 120599) | 2 | PoolModel_ATKCapture_T_BvD / PoolModel_NeutralCaptureMarine_T_BvD | [525, 225] | #120605 (Min 500) |
| (120598, 120599) | 1 | PoolModel_DefCapture_T_BvD / PoolModel_NeutralCaptureMarine_T_BvD | [170, 225] | #120451 (Min 40) |
| (120610,) | 1 | PoolModel_Capture_Statique_Infanterie_T_BvD | [400] | #120466 (Min 100) |
| (120614,) | 1 | PoolModel_Capture_Marine_light_2KW1 | [690] | #120480 (Min 100) |
| (120637,) | 1 | PoolModel_Capture_Statique_Infanterie_defense_T_2KW | [620] | #120497 (Min 100) |
| (120661,) | 1 | PoolModel_LightCapture | [100] | #120521 (Min 100) |
| (120574, 120666) | 1 | PoolModel_NeutralCapture / PoolModel_Capture_Marine_Skirmish01 | [300, 325] | #121304 (Min 200) |

## 附录 D：与上游/相邻档的关系

- 上游：[`TSequenceGeneratorDescriptor_Wargame.md`](TSequenceGeneratorDescriptor_Wargame.md)（152 生成器 / 1,054 项 / 42 个 Capture（266 槽）/ 策略表）；[`TIAGeneralStrategyTransition.md`](TIAGeneralStrategyTransition.md)（Origine 门控是否硬规则）。
- 下游：[`TPoolModel.md`](TPoolModel.md)（84 池、PoolType=2、共享）、[`TPoolElement.md`](TPoolElement.md)（335 元素、TypePriority、ΣPrice×Nb）。
- 外部：`TCommandManagerModuleDescriptor.md:125`（提到本类 CommandUnitStayStill 与 CV 占区静止；无引用边）；`TCapturableModuleDescriptor.md:205,279`（另一套 capture，无数据边）。

