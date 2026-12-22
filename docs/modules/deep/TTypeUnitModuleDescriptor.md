# TTypeUnitModuleDescriptor · 单位类型 / 牌组筛选表（深度档案）

> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类），2026-12-21 只读重算；T-34 标本 `Unit_T34_85M #19914`。
> 状态：`needs_test`；置信度：**确定** = 结构/计数/取值文本；**推测** = 运行时 UI 消费位置（见 §13/§14）。
> 配套 JSON：`data/modules/deep/TTypeUnitModuleDescriptor.json`。

## 0. 一句话结论

`TTypeUnitModuleDescriptor` 是 `Modules["TypeUnit"]` 的最终描述符：**给每个单位一份类型身份（显示名/国家/职能）+ 4 轴牌组/军械库筛选 + 卡面信息条标签**。全库 **4,457** 个实例，11 个声明属性，**0 个 ObjectReference 出边**，被 **4,816** 条边全部引用。

**最重要的 5 条：**

1. **一个地面单位有两份**：selector.Default 的**主件**（2,227 个；2,204 地面 + 23 FOB，带 `Filters`/`GenerateName`/`UnitInfoJaugeType`）与 P11=2 filter 的**瘦身件**（2,204 个；只剩 5 个身份属性，没有任何 `Filters`）。
2. **`Filters` 4 轴的文本本轮全用游戏 US `.dic` 解码了**：1=50 个 unit-type 标签、2=3 个年代桶、3=7 个特化 token、4=24 个 trait/movement 标签（可重复）。
3. **`Filters[2]` 严格等于 `unit.ProductionYear` 的派生**（2163/2163，0 例外）；**`Filters[3]` 与 `unit.UnitTypeTokens` 在 2086/2163 相等，77 个只多 Naval**（而 UnitTypeTokens 全库 0 个 Naval）。
4. **`MotherCountry` / `NameInMenuToken` 是单位本体的逐字副本**（主 2,227 + 瘦身 2,204 全等）；**`Factory` 不在本类里**，它是单位本体的军械库页签，不是筛选轴；`GenerateName`/`UnitInfoJaugeType`/`Training`/`CIWS`/`Sailing` 只在主件。
5. **`ControllerName` 不是固定 TypeUnitController**：4,432 个 TypeUnitController + 15 个 SmokeTypeUnitController + 10 个 FireTypeUnitController（后 25 个全是直挂的 Smoke/Fire 实体）；另 1 个直挂空壳 `#102864` 被 360 个 `Missile_*` 共享。

## 1. 它是什么、在单位里怎么接线

`TUniteAuSolDescriptor`（地面单位，2,204 个）与 `TUniteDescriptor`（公司/建筑/FOB/导弹/烟雾/火焰等，2,204 个以外的那类）的 `Modules` 是 MapList。`Modules["TypeUnit"]` 的值通常是 `TModuleSelector`（TypeUnitController），它的 `Default` 指向一个主件；`Selection` 里的 filter 可做条件覆盖。这个描述符只装**数据**，不引用任何对象；引擎/UI 读它做身份显示、牌组/军械库筛选和卡面文字。 

```text
TUniteAuSolDescriptor (2,204 地面兵牌)
  Modules["TypeUnit"] -> TModuleSelector  (TypeUnitController)
      Default .....................> TTypeUnitModuleDescriptor 主件 (2,227 = 2,204 地面 + 23 FOB)
      Selection[0] -> filter #34407   (P11=1; 无 Descriptor; 被全库 4,927 个 selector 共用)
      Selection[1] -> filter #xxxxx   (P11=2; 每地面单位 1 个私有的; Condition 恒 #47303)
                                       └ Descriptor -> TTypeUnitModuleDescriptor 瘦身件 (2,204)
TUniteDescriptor (23 FOB / 360 Missile / 15 Smoke / 10 Fire)
  FOB: Modules["TypeUnit"] -> selector (只挂 #34407) -> Default 主件 (无瘦身件)
  Missile/Smoke/Fire: Modules["TypeUnit"] 直挂 TTypeUnitModuleDescriptor (26 个对象 / 385 条边)
```

### 1.1 三个互不相交的角色

| 角色 | 数量 | 谁指向它 | owner 类（数量） | 属性特征 |
|---|---|---|---|---|
| **主件**（Default） | 2,227 | `TModuleSelector.Default` 2,227 条 | TUniteAuSolDescriptor 2,204；TUniteDescriptor 23（FOB） | 最全：11 个属性按需；地面主件通常 8 个 + 可选 1–3 个；FOB 主件只有 6 个 |
| **瘦身件**（P11=2 Descriptor） | 2,204 | `TModuleSelectorFilter.Descriptor` 2,204 条（filter 各只用于 1 个 selector） | TUniteAuSolDescriptor 2,204 | 仅 5 个身份属性（4 或 5 个：看是否有 TypeUnitValue）；无 Filters/GenerateName/UnitInfoJaugeType/Training/CIWS/Sailing |
| **直挂件** | 26 | `TUniteDescriptor.Modules["TypeUnit"]` 385 条 | TUniteDescriptor：360 个 Missile_* + 15 Smoke_* + 10 Fire_* | #102864 只有 2 属性；25 个 Smoke/Fire 有 3 属性（含 TypeUnitValue）；没有 Name/Mother/ Filters |

校验：三类互不相交、并集 = 4,457；入边 2,227 + 2,204 + 385 = 4,816；**4,457 个全部有入边**；入度 = 4,456 个 ×1 + `#102864` ×360。

### 1.2 属性填充矩阵（all / main / slim / direct）

| 属性 | all (4457) | main (2227) | slim (2204) | direct (26) |
|---|---|---|---|---|
| `ControllerName` | 4457 | 2227 | 2204 | 26 |
| `TypeUnitValue` | 2830 | 1414 | 1391 | 25 |
| `TypeUnitHintToken` | 4457 | 2227 | 2204 | 26 |
| `NameInMenuToken` | 4431 | 2227 | 2204 | 0 |
| `GenerateName` | 2204 | 2204 | 0 | 0 |
| `Filters` | 2186 | 2186 | 0 | 0 |
| `MotherCountry` | 4431 | 2227 | 2204 | 0 |
| `UnitInfoJaugeType` | 2033 | 2033 | 0 | 0 |
| `Training` | 372 | 372 | 0 | 0 |
| `CIWS` | 32 | 32 | 0 | 0 |
| `Sailing` | 32 | 32 | 0 | 0 |

对象属性个数分布：5 个→1,391（有 value 的瘦身）；4 个→813（无 value 的瘦身）；8 个→1,265；7 个→737；9 个→184；6 个→41（无 Filters）；3 个→25（Smoke/Fire）；2 个→1（#102864）。

## 2. 全部 11 个声明属性（逐列）

| 属性 | 类型 | 含义 | 典型值 / 范围 | 编辑提示 |
|---|---|---|---|---|
| `ControllerName` | TableString | 控制器分派键，与 selector / 直挂槽的 ControllerName 配对；不是全表固定。 | TypeUnitController 4,432（主 2,227+瘦身 2,204+#102864 1）；SmokeTypeUnitController 15；FireTypeUnitController 10 | 普通单位保持 TypeUnitController；Smoke/Fire 只给直挂的 Smoke_*/Fire_*。 |
| `TypeUnitValue` | Int32 | 原生职能枚举 `TTypeUnit::Type`；值→Hint 文本一对一（附录 C）；缺失合法，≠0。 | 2,830 有值：主 1,414 + 瘦身 1,391 + 直挂 25；33 个值（30 地面 + 1=FOB + 36=Smoke + 37=Fire；1..37 缺 5/13/18/28）。top 2:394、10:240、7:212、12:180、22:152。T-34=4。 | 与 TypeUnitHintToken 配对；813/2,204 地面单位整对不写（24 种 hint），别补 0；新整数≠新原生玩法。 |
| `TypeUnitHintToken` | LocalisationHash | 职能显示文本；4,457 全有；主/瘦身/FOB/Smoke/Fire/空壳都写。 | 58 种。top Main Battle Tank 394、Rifle Team 278、APC 240、Armored recon 212；T-34=`935153265904` Cavalry Tank；FOB=`8421560901233333`；Smoke=`8953247449173034`；Fire=`139894487969258`；#102864=`15657578` vide。 | 换类型显示改 hash；新文本需在 .dic 加新 hash。与 TypeUnitValue 语义配对，不是战斗目标类型。 |
| `NameInMenuToken` | LocalisationHash | 游戏内显示名，是 unit.NameInMenuToken 的逐字副本；主/瘦身各一份；直挂 0。 | 4,431 有值，2,194 不同；T-34=`32280711575` KPz T-34/85M；23 个 FOB 全=`67148` FOB；与 owner 全等 4,431/4,431。 | 改显示名：unit + 主件 + 瘦身件三处同步；不参与筛选。 |
| `GenerateName` | Bool | 仅地面主件；全为 True；FOB/直挂没有。疑为自动生成名称开关；未证。 | 2,204/4,457，全 True；T-34=True；原版无 False 样本。 | mod 新建 TypeUnit 常显式写 False（FPV/loitering/weapon_targets/engineer）；不要把它当删除字段。 |
| `Filters` | MapList<Int32,List<LocalisationHash>> | 4 轴筛选：1 unit-type 50 标签 / 2 年代 3 桶 / 3 特化 7 token / 4 特征 24 标签（可重复）。 | 2,186 有值 = 2,163 地面（4 轴）+ 23 FOB（仅 1/2/3 轴）；41 地面无；瘦身/直挂 0。各轴长度：1、1、1–7、0–27。T-34 见 §5。 | Filters[2] ↔ ProductionYear，Filters[3] ↔ UnitTypeTokens，两处一起写；轴4 是多值 multiset；轴1 查 50 标签表，不要从 Hint 推。 |
| `MotherCountry` | TableString | 国家代码副本；与 unit 本体相等；不是 Filters 轴；直挂 0。 | 4,431 有值，23 个国家码；top URSS 411、US 347、POL 217、RDA 213、ITA 209；T-34=RDA；与 owner 全等。 | unit + 主件 + 瘦身件三处；只改它不会自动改变牌组池/旗帜/阵营可用性。 |
| `UnitInfoJaugeType` | UInt32 | 信息面板/卡面信息条类型 1–5；实测严格按兵种域分层。 | 2,033 有值（全地面主件）：1=372、2=962、3=262、4=279、5=158；缺 171（F13 炮兵 165 + F12 反舰导弹 6）。T-34=2。 | 按兵种域：1 步兵 / 2 车舰 / 3 直升机 / 4 固定翼 / 5 防空；炮兵/反舰导弹不写。效果未实测（TU-T6）。 |
| `Training` | LocalisationHash | 步兵类卡面训练等级标签；只与 372 个步兵主件、恰好=UnitInfoJaugeType 1 的集合同集。 | 372：Regular 202、Shock 89、Elite 56、Militia 19、None(6395407) 6；T-34 无。 | 只是卡面标签（Toolkit：Card labels；Experience settings control veterancy）；不控制初始经验。 |
| `CIWS` | LocalisationHash | 水面舰近防显示等级标签；与 Sailing 同 32 艘水面舰；只显示。 | 32（全 Factory12 水面舰）：None 15、Medium 6、Good 4、Very good 3、Bad 3、Exceptional 1；T-34 无。 | 只改文字；真正拦截在武器/弹药/雷达模块。None 是显式值。 |
| `Sailing` | LocalisationHash | 水面舰航行类别显示；同 32 艘；有 Filters 的 30 艘复制到 Filters[4] 的 Sailing 标签。 | 32：RIVER 12、COASTER 10、DEEP SEA 10；T-34 无。 | 是否影响可部署水域/航路未实测；改时同步 Filters[4]（有 Filters 时）。 |

## 3. 引用关系（入边 / 出边 / owner）

- **出边 0**：没有 ObjectReference；`relations.references` 为空。
- **入边 4,816**：`TModuleSelector.Default` 2,227；`TModuleSelectorFilter.Descriptor` 2,204；`TUniteDescriptor.Modules` 直挂 385（去重 26）。
- **selector 层面**：全库 10,918 个 TModuleSelector；`TypeUnitController` 的 2,227 个 **全部** Default→TTypeUnit（没有别的 controller 到达本类）。2,204 个地面 selector 的 Selection 恒为 2 项 = `#34407`（P11=1，无 Descriptor） + 各自私有 P11=2 filter；23 个 FOB selector 恒为 1 项 = `#34407`。
- `#34407` 的 Condition = `#47302`（ParamId=11, ParamValue=1）；全库被 **4,927** 个 selector 使用（不止 TypeUnit）。全部 2,204 个 P11=2 filter 的 Condition = `#47303`（ParamId=11, ParamValue=2）；这些 filter 只出现在 TypeUnit selector 的 Selection 里，且每条只被 1 个 selector 使用。
- **owner 类**：主件 owner = TUniteAuSolDescriptor 2,204 + TUniteDescriptor 23；瘦身件 owner = TUniteAuSolDescriptor 2,204；直挂 owner = TUniteDescriptor 385 条。
- **共享极低**：4,456 个实例入度 1；唯一 >1 的是 `#102864`（360 个 Missile_*）。但 selector 侧的 `#34407`（4,927 个 selector）与条件 `#47302/#47303` 为共享公共对象——克隆时真正要小心的是它们。

## 4. T-34-85M 的具体例子（逐 id）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor, RDA, Factory=9, ProductionYear=1969)
  NameInMenuToken = 32280711575 (KPz T-34/85M); MotherCountry = "RDA"
  UnitTypeTokens = [976660035166 Motorized, 976660060122 Support,
                    4000399501350027 Mechanized, 4000399303472732 Armored]
  Modules["TypeUnit"] = TModuleSelector #28609  (ControllerName TypeUnitController)
      Default -> TTypeUnitModuleDescriptor #41576  (主件; 8 属性; 入边只有 #28609)
      Selection[0] -> TModuleSelectorFilter #34407  (Condition #47302 = P11/1; 无 Descriptor; 共享 4,927 selectors)
      Selection[1] -> TModuleSelectorFilter #41575  (Condition #47303 = P11/2; 入边只有 #28609)
                        Descriptor -> TTypeUnitModuleDescriptor #53656 (瘦身件; 5 属性; 入边只有 #41575)
```

| #41576 主件属性 | 值（解码） |
|---|---|
| ControllerName | `TypeUnitController` |
| TypeUnitValue | `4` → **Cavalry Tank**（不是 MBT） |
| TypeUnitHintToken | `935153265904` → **Cavalry Tank** |
| NameInMenuToken | `32280711575` → **KPz T-34/85M** |
| GenerateName | `True` |
| MotherCountry | `RDA` |
| UnitInfoJaugeType | `2`（车辆域） |
| Filters[1] | `543605503591310869` → **Cavalry tank** |
| Filters[2] | `62505953911361` → **1980 and less**（与 PY 1969 一致） |
| Filters[3] | `976660035166` Motorized、`976660060122` Support、`4000399501350027` Mechanized、`4000399303472732` Armored（= UnitTypeTokens，4 个） |
| Filters[4] | `543605514563610379` Movement: Tracked、`8493836045710046` Trait: [HEAT] High Explosive Anti-Tank、`8493836048655070` Trait: [STAT] Stationary、`8493836048655070` Trait: [STAT] Stationary（**4 项，STAT 重复 2 次**） |

`#53656` 瘦身件只有 5 个属性：`ControllerName=TypeUnitController`、`TypeUnitValue=4`、`TypeUnitHintToken=935153265904`、`NameInMenuToken=32280711575`、`MotherCountry="RDA"`；**没有** `Filters`/`GenerateName`/`UnitInfoJaugeType`/`Training`/`CIWS`/`Sailing`。主/瘦身 4 个身份字段全同（原版 2,204 对全部如此）。

> T-34 的主/瘦身/selector/私有 filter 都是 1 条入边的私有对象；**不是它们共享，而是 `#34407` 与条件共享**。改 T-34 自身字段只会影响 T-34，但新单位克隆时要一并克隆这 4 个对象（见 §10）。

## 5. `Filters` 四轴（已全部解码）

| 键 | 内容 | 不同 token 数 | 每描述符项数 | 与单位字段的关系 |
|---|---|---|---|---|
| 1 | unit-type 标签（“Recon: Vehicle”“MBT: 45$ to 85$”…） | **50** | 恰 1 | 不是 `NameInMenuToken`；不是 `TypeUnitValue`/Hint 的简单映射：MBT 按价格拆 3 档，Rifle Team 拆 Rifle/Light/Reserve，一个轴1 可跨多种 hint |
| 2 | 年代桶：1980 and less / 1981 to 1985 / 1986 and later | **3** | 地面恰 1；FOB 写满 3 个 | **严格等于** unit.ProductionYear：≤1980→…361；1981–85→…366；≥1986→…425（2,163/2,163，0 例外） |
| 3 | 牌组特化：Motorized/Mechanized/Support/Armored/Airborne/Marine/Naval | **7** | 1–7（无重复） | 与 unit.UnitTypeTokens：2,086/2,163 相等；77 个仅多 Naval；FOB 的 6 个非 Naval = 其 UnitTypeTokens |
| 4 | 特征标签：Trait: [..] ×15 + Movement: ×5 + Prototype + Sailing: ×3 | **24** | 0–27，**允许重复**（multiset） | 与单位移动方式、武器/弹药特性、Prototype、Sailing 强相关；不是 Factory/MotherCountry/UnitTypeTokens |


### 5.1 轴 1（50 个 unit-type 标签）

旧浅层叫“悬停名”，实际解出来是 50 个**军械库 unit-type 筛选标签**（社区 wiki: map1 “unit types”）。例：`Recon: Vehicle` 143、`Transport: Armored Personal Carrier` 126、`Tank Destroyer` 116、`Air Defense: Missile` 93、`Infantry: Rifle` 90、`Transport: Infantry Fighting Vehicle` 83、`MBT: 45$ to 85$` 80、`Aircraft: Air Superiority` 80。它不是 `NameInMenuToken`（名字），也不能从 `TypeUnitHintToken` 自动推：如 `MBT: 40$ and less/45$ to 85$/90$ and more` 三档按价格拆；`Rifle Team` 分成 `Infantry: Rifle / Infantry: Light / Infantry: Reserve`；`Recon: Vehicle` 同时容纳 Armored recon/recon/Armored recon Prototype 三种 hint。完整 50 项见附录 A。

### 5.2 轴 2（3 个年代桶；ProductionYear 的派生）

| token | 英文标签 | 地面主件数 | FOB 主件数（含 FOB 的全件数） | ProductionYear 规则 |
|---|---|---|---|---|
| `62505953911361` | 1980 and less | 1,275 | 23（1,298） | ≤ 1980 |
| `62505953911366` | 1981 to 1985 | 325 | 23（348） | 1981–1985 |
| `62505953911425` | 1986 and later | 563 | 23（586） | ≥ 1986 |

规则逐件核对：2,163 个有 Filters 的地面主件 **全部** 精确匹配（0 例外）；41 个无 Filters 单位中有 33 个没有 ProductionYear（其余 8 个有 PY 但没有 Filters）。FOB 的 23 个主件把 3 个桶写满（所以任何年代都能用）。
`TDeckAttributes #121331`：`MapUnitCategoryToDate = {62505953911361:1980, 62505953911366:1985, 62505953911425:1990}`；`UnitTypeList = [Motorized, Armored, Support, Marine, Mechanized, Airborne, Naval]`（7 个特化）；`UnitCategoryList` 只含 366/361 两个。社区 cheat sheet 也给 `cate A/B/C`（1990/…）的同一组 hash，并提到另一个 `0C565AD652360E00`（=4000379085411852）= null (deck constraints) 不在本类里。

### 5.3 轴 3（7 个牌组特化；与 UnitTypeTokens 的 77 个差异）

| token | 英文标签 | 2163 个有 Filters 地面主件中出现次数 |
|---|---|---|
| `976660035166` | Motorized | 1711 |
| `4000399501350027` | Mechanized | 1638 |
| `976660060122` | Support | 1631 |
| `4000399303472732` | Armored | 1540 |
| `62506242979595` | Airborne | 1213 |
| `62506242455587` | Marine | 989 |
| `62506243794138` | Naval | 77 |

出现总次数 8,799；每件 1–7 项，**0 个描述符有重复 token**。分布：1 项 102、2 项 305、3 项 416、4 项 451、5 项 492、6 项 365、7 项 55。

**与 `unit.UnitTypeTokens` 的关系（逐件集合比较）：** 2,086/2,163 完全相同；**77 个只多 `Naval` 62506243794138**（missing = 0）；FOB 23 个的轴 3 = 6 个非 Naval token，与它们的 UnitTypeTokens 也相同。也就是说 `Filters[3]` 基本是 `UnitTypeTokens` 的副本，但海军类单位在原版中只在 `Filters[3]` 补了 Naval。

**77 个 Naval 例外的构成（按 Factory）：** 12→51、7→21、11→3、10→1、3→1。例：Unit_Chamsuri、Unit_AV_8B_Harrier_ITA、Unit_UH_1H_Huey_ITA、Unit_AB212_Heligulfo_ITA、Unit_AS532_Cougar_NL；既有水面舰也有舰载固定翼/直升机。**全库没有任何 `UnitTypeTokens` 含 Naval**，但 `TDeckAttributes.UnitTypeList` 含 Naval——这暗示牌组/军械库的海军资格可能读 `Filters[3]`（或另有按 Factory 的规则）；本项目前不能判定（TU-T2）。

### 5.4 轴 4（24 个 trait / movement / sailing 标签，multiset）

24 个 token = **15 个 `Trait: [...]`**（STAT, AoE, KE, FnF, HEAT, GUID, CORR, RAD, SA, SMK, NPLM, SHIP, DEF, CLUS, SEAD）+ **5 个 `Movement:`**（Tracked, Wheeled, Flying, Amphibious, Infantry）+ **1 个 `Prototype`** + **3 个 `Sailing:`**（Coastal, River, Deep sea）。

总出现 7,177 项，去重后 6,279 项；**471 个描述符有重复**，多出 898 项。重复最多的：`Trait: [STAT] Stationary` 330 个描述符、`Trait: [AoE]` 186、`Trait: [CORR] Corrected shot` 131、`Trait: [FnF] Fire & Forget` 74、`Trait: [KE]` 16、`Trait: [RAD]` 16、`Trait: [DEF]` 15、`Trait: [SHIP]` 14、`Trait: [GUID]` 7、`Trait: [SA]` 1、`Trait: [NPLM]` 1。**重复是原版常态**（T-34 的 STAT 就出现 2 次），不要当校验错误。

top：STAT 962 项（612 个描述符）、Movement: Tracked 763、AoE 715、Movement: Flying 535、KE 511、Movement: Wheeled 476、FnF 411、Movement: Amphibious 395、Movement: Infantry 359、HEAT 341、Prototype 334、GUID 306、CORR 301、RAD 224、SA 142、SMK 131、NPLM 67、SHIP 61、DEF 56、CLUS 36、SEAD 21、Sailing 三类各 10。完整 24 项见附录 B。

**轴 4 与 Sailing 字段：** 有 Filters 的 30 艘水面舰的 `Sailing` 值映射成轴 4 标签：COASTER 10↔Sailing: Coastal、RIVER 10↔Sailing: River、DEEP SEA 10↔Sailing: Deep sea；另 2 艘有 Sailing 字段却无 Filters 的 Unit_LCM_8 #20269、Unit_Type_068_Yuqing #20290 没有轴 4。CIWS/Sailing 的 32 艘是同一集合。

### 5.5 三个“例外表”

- **无 Filters 的 41 个地面主件**（28 个 no UnitTypeTokens、33 个 no ProductionYear；39/41 ShowInMenu=[False,True,True,True,True]，2 个全 False）。多为 Deprec!/Tuto/Test/旧型号：Unit_KPZ_T55AM、Unit_M113、Unit_Barge_OTAN、Unit_AH1_Cobra、Unit_Mi24_Hind、Unit_Mirage_IIIE2Z_SA 等。完整名单见附录 E。
- **FOB 23 个**：`Building_FOB_*`；主件只有 `ControllerName/Filters/MotherCountry/NameInMenuToken/TypeUnitHintToken/TypeUnitValue`（6 个），无 GenerateName/UnitInfoJaugeType；`TypeUnitValue=1`、Hint=F.O.B.、Name 全 FOB、Filters 1/2/3（轴 1=Supply: FOB `2073690441292`；轴 2 三桶全写；轴 3 六特化全写）；无瘦身件。
- **直挂 26 个 / 385 条边**：`#102864`（ControllerName TypeUnitController，Hint `15657578` vide，无 value）被 360 个 `Missile_*` TUniteDescriptor 共享；15 个 `SmokeTypeUnitController`（TypeUnitValue 36、Hint Smoke）与 10 个 `FireTypeUnitController`（37、Fire）各 1 个 owner。它们都没有 NameInMenuToken/MotherCountry/Filters。

## 6. 身份副本：MotherCountry / NameInMenuToken / Factory 的关系

| 字段 | 在哪 | 是否副本/筛选轴 | 实测 |
|---|---|---|---|
| `NameInMenuToken` | unit 本体 + TypeUnit 主件 + 瘦身件 | **副本**，不是筛选轴 | 主件 2,227/2,227、瘦身 2,204/2,204 与 owner 相等；主/瘦身 2,204 对全同；直挂无。2,194 个不同 hash。23 个 FOB 共用一个 `FOB` 67148。 |
| `MotherCountry` | unit 本体 + TypeUnit 主件 + 瘦身件 | **副本**，不是筛选轴 | 主/瘦身与 owner 全等；23 个国家码；直挂无。只改它不足以改牌组归属（社区手册：还要 PactUnitIds/OtanUnitIds/旗帜等）。 |
| `Factory` | 只在 unit 本体（TUniteAuSolDescriptor / TUniteDescriptor） | **军械库页签**，不是 TypeUnit 属性，更不是筛选轴 | 3=Logistics 6=Infantry 7=Air 8=Vehicle 9=Tank 10=Recon 11=Heli 12=Naval 13=Support。4 轴筛选里没有它。 |
| `UnitTypeTokens` | 只在 unit 本体 | 牌组特化资格（Toolkit: Deck-type eligibility） | 与 Filters[3] 在 2,086/2,163 相等，77 只多 Naval；28 个空（全在无 Filters 单位中）。 |
| `ProductionYear` | 只在 unit 本体 | 年代门槛（Toolkit: compared with era cutoff） | 与 Filters[2] 2163/2163 一致；33 个单位缺（全在无 Filters 单位中）。 |
| `ShowInMenu` | 只在 unit 本体 | 军械库可见性（5 档） | 不在 TypeUnit；社区恢复 deprecated 单位的第一步就是 ShowInMenu=True，然后才是 UnitType/UnitTypeTokens/Filters。 |

身份副本结论：**`MotherCountry` 与 `NameInMenuToken` 是纯副本（4,431/4,431 全等，0 例外）**；`Factory` 根本不在 TypeUnit 里；`TypeUnitHintToken` 不复制任何 unit 字段（58 种，独立职能词表）。

## 7. 牌组 / 军械库关系（证据分级）

**确定（Toolkit / 数据对得上）：**

- `UnitTypeTokens` = Specialization tags / Deck-type eligibility（Toolkit decks.md）；7 个 token 文本：Armored、Mechanized、Motorized、Airborne、Marine、Support、Naval。TDeckAttributes.UnitTypeList 正是这 7 个；TShowRoomDeckRuleManager.ModifiersForUnitType 也按这 7 个。
- `ProductionYear` 和所选年代上限比较（Toolkit units.md/decks.md）；`TDeckAttributes.MapUnitCategoryToDate` 给出 1980/1985/1990；本类 `Filters[2]` 是它的 3 个 token 副本。
- `Factory` = 军械库页签（Toolkit: Deck tab）；`ShowInMenu` 在单位上。
- 4,457 个实例里只有 4,431 个有 name/country；直挂 26 个没有；4 轴筛选全在 2,186 个主件上。

**推测（来自社区 wiki + 字段命名，未实测）：**

- `Filters[1]` = 军械库 unit-type 筛选（50 个标签，community: map1 unit types）；`Filters[4]` = trait/movement 显示标签（community: map4 stuff like cluster, nplm）。
- `Filters[3]` = “what spec decks get it”（community: map3）；`Filters[2]` = cate A/B/C 年代（community: map2）。
- 因此 4 轴的作用是 **牌组/军械库的筛选 token**（不是引用）；具体 UI 消费点未验证（TU-T4）。

**数据里的关键缺口 / 矛盾：** 全部 `UnitTypeTokens` 没有 Naval，但 `Filters[3]` 有 77 个 Naval；`TDeckAttributes.UnitTypeList` 有 Naval。**牌组资格到底读哪个字段必须实验**（TU-T2）；`ProductionYear` vs `Filters[2]` 也同理（TU-T3）。`TDeckAttributes` 只是数据侧常量，不是直接读本类的引用。

## 8. UnitInfoJaugeType / Training / CIWS / Sailing（本轮新发现）

这些字段只在**主件**、不参与任何引用；旧浅层只列了计数，这里给出静态分层：

### 8.1 UnitInfoJaugeType（2,033 个）

| 值 | 数量 | 实测分层（Factory / 角色） |
|---|---|---|
| 1 | 372 | 全部步兵类：Factory 6:294 + 10:55 + 3:23；与 Training 的 372 件 **集合完全一致**（0 差） |
| 2 | 962 | 车辆/舰船：8:398 + 9:232 + 10:143 + 3:153 + 12:36 |
| 3 | 262 | 直升机：11:167 + 10:45 + 3:42 + 12:8 |
| 4 | 279 | 固定翼（含舰载机）：7:264 + 12:15 |
| 5 | 158 | 防空：Factory13 的 AA Gun 62 + AA Missile 93 + 3 个无 Filters 的 AA（Unit_HN5C_Truck、Unit_NK_Kub、Unit_Type_83_spaag_NK） |
| 缺 | 171 | Factory13 炮兵 165（Howitzer 76 + MLRS 43 + Mortar 46）+ Factory12 反舰导弹发射车 6 |

T-34=2。该字段无法从 Toolkit 文档确认枚举名/UI 作用；数据上是极干净的兵种域分层，推测是单位信息面板/军械库卡的信息条布局类型（TU-T6）。

### 8.2 Training（372 个，纯标签）

值：Regular 202、Shock 89、Elite 56、Militia 19、`None`(6395407) 6。只在 Factory 6:294、10:55、3:23；hint 全部为步兵类：Rifle Team 139、Anti-Aircraft Team 49、Commando Squad 33、Recon Squad 30、Anti-Tank Team 29、Fire Support Squad 27、Recon team 25、Command Squad 23、Engineers Squad 17。**与 UnitInfoJaugeType=1 同集合**。Toolkit units.md 明确把 TypeUnitValue/Training 归为 Card labels，并说 Experience settings control veterancy——因此它应只影响卡面文字（TU-T7 验证）。

### 8.3 CIWS / Sailing（各 32 个，同一批水面舰）

CIWS：None 15、Medium 6、Good 4、Very good 3、Bad 3、Exceptional 1；Sailing：RIVER 12、COASTER 10、DEEP SEA 10；全是 Factory12 水面舰（共 32 艘）。其中 2 艘没有 Filters（Unit_LCM_8、Unit_Type_068_Yuqing），其余 30 艘把 Sailing 值复制到 Filters[4] 的 3 个 Sailing 标签。`CIWS=None` 是显式值，不是缺省。两者看起来是显示字段；Sailing 是否影响可部署水域/航路未测（TU-T8）。社区 cheat sheet 给出的 CIWS hash（Good=`4E96450000000000`、Medium=`D672711906000000`）与本表解出的值一致。

## 9. 特殊情况

- **#102864（空壳）**：`ControllerName=TypeUnitController`、`TypeUnitHintToken=15657578 vide`，仅 2 个属性；被 360 个 `Missile_*` TUniteDescriptor 直接引用（360 条）。无 TypeUnitValue/Name/MotherCountry/Filters。改它会改 360 个导弹实体。
- **25 个 Smoke/Fire 直挂**：15 个 Smoke（TypeUnitValue 36、Hint Smoke，ControllerName SmokeTypeUnitController，owner Smoke_*） + 10 个 Fire（37、Fire、FireTypeUnitController，owner Fire_*，含 FireTest1–3、WargameFireForTestIA、FireWithHighSpreadProba）。全部 3 属性。
- **FOB 23**：见 §5.5。它们没有瘦身件（selector 只挂 #34407），`Filters` 只有 1/2/3 轴，轴 2 写满 3 个桶、轴 3 写满 6 个非 Naval 特化 → 任何年代/任何非海军特化可见；TypeUnitValue=1、Hint F.O.B.、Name 全 FOB。
- **41 个无 Filters 的地面主件**：绝大部分是旧/隐藏/教学/测试单位；28 个也无 UnitTypeTokens、33 个无 ProductionYear。完整名单见附录 E。

## 10. 拼装 / 对象页怎么用

**T-34 模板 id**（`clone_module` / `add_ref` 时直接可用）：

| 对象 | id | 能否直接克隆/改 | 说明 |
|---|---|---|---|
| TypeUnit selector | `#28609` | 克隆（T-34 私有，入边 1） | 改 Default 到克隆主件；Selection[1] 换克隆 P11=2 filter；Selection[0] 保留 #34407 |
| 主件 | `#41576` | 克隆（入边 1） | Filters、GenerateName、UnitInfoJaugeType、可选 Training/CIWS/Sailing 都在这里 |
| 瘦身件 | `#53656` | 克隆（入边 1） | 只保留 5 个身份字段（本例有 TypeUnitValue）；不要加 Filters |
| P11=2 filter | `#41575` | 克隆（入边 1） | Condition 仍指 #47303；Descriptor 指克隆瘦身件 |
| 共享 P11=1 filter | `#34407` | **别改** | 4,927 个 selector 共用；无 Descriptor；Condition #47302 |
| 条件 | `#47302` / `#47303` | **别改** | 共享条件对象（P11=1 / P11=2） |
| FOB 示例 | selector `#34304` → main `#47202` | 可当 FOB 模板 | 只挂 #34407；无瘦身件；主件 6 属性、Filters 1/2/3 |

**推荐顺序（新地面单位）：**

1. 选一个同 archetype 的 donor（单位–selector–主件–瘦身件–P11=2 filter 都齐）；用 `clone_unit` 克隆整单位，再 `clone_module` 克隆 selector、主件、瘦身件、P11=2 filter（别只改原对象）。
2. `selector.Default` → 克隆主件；P11=2 filter 的 `Descriptor` → 克隆瘦身件；filter 的 `Condition`、selector.Selection[0] 的 `#34407` 保持原引用。
3. 身份三层一致：`unit.NameInMenuToken`、`unit.MotherCountry`、`main.NameInMenuToken/MotherCountry`、`slim.NameInMenuToken/MotherCountry`；`TypeUnitValue`/`TypeUnitHintToken` 主瘦同为一份。TypeUnitValue 缺值时保持两件都不写。
4. 筛选项：`unit.UnitTypeTokens` ↔ `main.Filters[3]`；`unit.ProductionYear` ↔ `main.Filters[2]`；`main.Filters[1]` 查 50 标签；`main.Filters[4]` 查 24 标签（可重复）。
5. 主件专属字段：`GenerateName=True`（地面）、`UnitInfoJaugeType`（按兵种域）、`Training`（步兵）、`CIWS/Sailing`（水面舰）。FOB/直挂另有模板，不要硬套。
6. 单位本体 `ShowInMenu`、`Factory`、`NameInMenuToken`、`MotherCountry`、`ProductionYear`、`UnitTypeTokens` 也要与牌组/军械库目标一致（见 §7）。
7. 新增非原版职能：不要只改 TypeUnitValue；RTTI 的 `TTypeUnit::Type` 是已编译枚举，rd_mod 的 FPV/loitering 把 #102864 克隆后改 38–48/新 Hint/GenerateName=False，只能算 mod 运行时扩展（不是原生注册）。

**FOB 拼装**：克隆 `#34304`（或任意 Building_FOB_* 的 selector）→ 主件（`#47202`）→ 改 `NameInMenuToken/MotherCountry/TypeUnitHintToken`（FOB 都有）；`TypeUnitValue` 保持 1；`Filters` 写 1/2/3 轴（可照 FOB 主件模板）；不要设 P11=2 filter / 瘦身件 / GenerateName / UnitInfoJaugeType。

## 11. 坑（17 条）

1. 不要从瘦身件克隆新地面单位：2,204 个瘦身件全都没有 Filters/GenerateName/UnitInfoJaugeType/Training/CIWS/Sailing（只剩 5 个身份属性，且 813 个连 TypeUnitValue 都没有）；只克隆 #53656 会静默丢全部筛选和卡面配置。主/瘦身成对克隆。
2. 同一地面单位的两份身份必须一致：2,204 对主/瘦身在 TypeUnitValue、TypeUnitHintToken、NameInMenuToken、MotherCountry 上 0 例外相同；主件 2,227、瘦身 2,204 的 NameInMenuToken/MotherCountry 也与 unit 本体 0 例外相同。改名字/国家/职能记得三处。
3. Filters[2] 是 ProductionYear 的派生副本：2163/2163 逐件对上 ≤1980→#...361（1,275）、1981–85→#...366（325）、≥1986→#...425（563），0 例外；FOB 23 写满 3 个年代桶。EXP-01 只证明了 ProductionYear 驱动卡面年份，没证明年代门槛读哪边——两处一起改，并跑 TU-T3。
4. Filters[3] 与 unit.UnitTypeTokens：2,086/2,163 集合完全相等；77 个 Filters[3] 恰好多一个 Naval 62506243794138（无其他差异）。unit.UnitTypeTokens 全库没有任何 Naval，但 TDeckAttributes.UnitTypeList 7 个特化里有 Naval——牌组资格到底读哪边必须实测（TU-T2）。
5. 77 个 Naval 例外全部是海军相关单位，按 Factory：12→51、7→21、11→3、10→1、3→1（例：Unit_Chamsuri、Unit_AV_8B_Harrier_ITA、Unit_UH_1H_Huey_ITA、Unit_AB212_Heligulfo_ITA、Unit_AS532_Cougar_NL）。改海军/舰载机/舰载直升机最容易漏。
6. 41 个地面主件完全没有 Filters（28 个连 UnitTypeTokens 也没有，33 个没有 ProductionYear），但 39/41 的 ShowInMenu=(False,True,True,True,True)；名字多为 Deprec!/Tuto/Test/老旧型（Unit_KPZ_T55AM、Unit_M113、Unit_Barge_OTAN、Unit_AH1_Cobra、Unit_Mirage_IIIE2Z_SA…）。缺失是原版合法状态，别把 Filters 设为必填。
7. 公共对象不能改：filter #34407（P11=1 无 Descriptor）被全库 4,927 个 selector 共用（含 2,227 个 TypeUnit）；条件 #47302（P11=1）/#47303（P11=2）是共享词表。T-34 私有可改的只有 #28609、#41576、#53656、#41575；#41575 的 Descriptor 可换，Condition 别换。
8. TypeUnit 描述符本身几乎全一对一（4,456 个入度 1），唯独 #102864 被 360 个 Missile_* TUniteDescriptor 共享（ControllerName TypeUnitController、Hint=15657578 "vide"、无 value/name/country；属性仅 2 个）；改它会改 360 个导弹实体，先克隆。
9. 直挂 26 个描述符没有 NameInMenuToken/MotherCountry/Filters/GenerateName/UnitInfoJaugeType；其中 25 个的 ControllerName 不是 TypeUnitController（15 Smoke / 10 Fire）。不要把直挂模板照搬给普通兵牌，也不要假设每个 TTypeUnit 都能取到显示名/国家。
10. ControllerName 不是“固定 TypeUnitController”：4,432 TypeUnitController（主 2,227 + 瘦身 2,204 + #102864 1）+ 15 SmokeTypeUnitController + 10 FireTypeUnitController。
11. TypeUnitValue 不是必填也不连续：33 个值（1..37 里缺 5/13/18/28）；813 个地面单位（24 种 hint：Rifle Team、SEAD、Corvette、Air Superiority fighter…）整对没有值；1 只给 FOB、36/37 只给 Smoke/Fire。别补 0、别把新整数当注册新玩法。
12. Filters[4] 是多值列表且允许重复：7,177 项 / 6,279 唯一，471 个描述符有重复、898 个重复项；T-34 的 Trait: [STAT] Stationary 在 4 个 token 里出现 2 次。重复不是脏数据；改/删按列表计数，不要用 set 判重报错。
13. NameInMenuToken 与 TypeUnitHintToken 都叫 token 但意义不同：前者是显示名（2,194 个不同值；T-34 KPz T-34/85M），后者是职能（58 种；T-34 Cavalry Tank）；不要互换。
14. Filters 轴1 不是 Hint/TypeUnitValue 的别名：它是 50 个独立 UI unit-type 标签（MBT 按价格拆三档；Rifle Team 拆 Infantry: Rifle / Infantry: Light / Infantry: Reserve；同一 hint 可跨轴1 类）。只能按 50 标签表查，不能由 Hint 自动推算。
15. Training 只是卡面标签（372 件，恰好 = UnitInfoJaugeType=1；Regular 202/Shock 89/Elite 56/Militia 19/None 6），不是起始经验（toolkit: Experience settings control veterancy）。CIWS/Sailing 是 32 艘水面舰的显示字段，不等于武器拦截/航行逻辑（均待 TU-T7/T8 实测）。
16. FOB 特例：23 个 Building_FOB_* 的 TypeUnit selector（如 #34304）只挂 #34407、没有 P11=2 filter，所以没有瘦身件；主件无 GenerateName/UnitInfoJaugeType，Filters 只有 1/2/3（轴2 三项全写、轴3 六项非 Naval 全写）、TypeUnitValue=1、Hint=F.O.B.、23 个 NameInMenuToken 全为 "FOB"(67148)。别把地面模板硬套 FOB。
17. 只改 MotherCountry 字符串不会自动把单位加入另一国/另一阵营牌组：社区手册指出还要同步 TShowRoomDeckSerializer 的 pactunitids/otanunitids、旗帜资源等，且跨红蓝阵营可能无法部署。恢复被隐藏单位也不是只改 TypeUnit：要 ShowInMenu=True + unit.UnitTypeTokens + TypeUnit 主件 Filters 四轴（社区 cheat sheet/中文手册）。

## 12. 关键证据（全部对 `data/ndf/everything.ndfbin` 只读重算）

- 数据基准：data/ndf/everything.ndfbin（126,019 对象 / 375 类），本轮用 core.ndf 只读重算；TTypeUnitModuleDescriptor = 4,457 个实例、11 个声明属性、0 个未声明属性；与 data/reports/schema_reference.json 的 11 行 used/total 一致。
- 实例三分（互不相交，并集 4,457）：selector.Default 2,227（2,204 TUniteAuSolDescriptor + 23 TUniteDescriptor=Building_FOB_*）；P11=2 filter Descriptor 2,204（全地面单位）；TUniteDescriptor.Modules 直挂 26（385 条边）。入边合计 2,227+2,204+385=4,816，4,457 个全部有入边；入度 4,456×1 + #102864×360。
- selector：全库 10,918 个 TModuleSelector；TypeUnitController 2,227 个且 100% Default→TTypeUnit（没有别的 controller 到达本类）。2,204 个地面 selector 的 Selection 恒为 2 项=#34407(P11=1)+各自私有 P11=2 filter；23 个 FOB selector 恒为 1 项=#34407。2,204 个 P11=2 filter 都不重复、各只用于 1 个 selector，Descriptor 全是 TTypeUnit。
- #34407（P11=1，无 Descriptor，Condition #47302）全库被 4,927 个 selector 使用（TypeUnit 2,227 个）；TypeUnit 用到的 P11=1 filter 只有它。P11=2 filter 的 condition 全是 #47303；只在 TypeUnit selector 的 Selection 里出现。
- 属性覆盖（all/main/slim/direct 份数）：ControllerName 4457/2227/2204/26；TypeUnitValue 2830/1414/1391/25；TypeUnitHintToken 4457/2227/2204/26；NameInMenuToken 4431/2227/2204/0；GenerateName 2204/2204/0/0（全 True）；Filters 2186/2186/0/0；MotherCountry 4431/2227/2204/0；UnitInfoJaugeType 2033/2033/0/0；Training 372/372/0/0；CIWS 32/32/0/0；Sailing 32/32/0/0。属性个数分布：5:1391、4:813、8:1265、7:737、9:184、6:41、3:25、2:1。
- ControllerName：TypeUnitController 4,432、SmokeTypeUnitController 15、FireTypeUnitController 10。直挂 26 = #102864（TypeUnitController，2 属性）+ 15 Smoke（TypeUnitValue=36/Hint Smoke，3 属性）+ 10 Fire（37/Fire，3 属性）。
- Filters 键组：{1,2,3,4}=2,163（全地面主件）；{1,2,3}=23（全 FOB 主件）；无 Filters=41（全地面）。轴1 50 种、每件恰 1 项；轴2 3 种（地面 1 项，FOB 3 项）；轴3 7 种、每件 1–7 项且 0 重复；轴4 24 种、每件 0–27 项、允许重复。
- 轴2↔ProductionYear：2,163/2,163 无例外（≤1980→62505953911361，1,275；1981–85→62505953911366，325；≥1986→62505953911425，563）；FOB 23 各写满 3 项（含 FOB 全件计数 1,298/348/586）。TDeckAttributes #121331 MapUnitCategoryToDate={62505953911361:1980, 62505953911366:1985, 62505953911425:1990}；UnitTypeList=[Motorized, Armored, Support, Marine, Mechanized, Airborne, Naval]。
- 轴3↔UnitTypeTokens：2,086/2,163 集合相同；77 个只多 Naval 62506243794138（missing=0）；FOB 23 的轴3=6 个非 Naval token，与 UnitTypeTokens 相同。77 个按 Factory：12→51、7→21、11→3、10→1、3→1。例：Unit_Chamsuri、Unit_AV_8B_Harrier_ITA、Unit_UH_1H_Huey_ITA。
- unit.UnitTypeTokens 为空的 28 个单位全部落在 41 个无 Filters 的单位里；41 个无 Filters 中 33 个无 ProductionYear、39 个 ShowInMenu=(False,True,True,True,True)、2 个全 False；Factory 分布 6:9、9:6、12:6、11:5、10:4、3:4、13:3、8:3、7:1。
- 轴1 已用游戏 .dic 全解码（50 个）：top Recon: Vehicle 143、Transport: Armored Personal Carrier 126、Tank Destroyer 116、Air Defense: Missile 93、Infantry: Rifle 90、Transport: Infantry Fighting Vehicle 83、MBT: 45$ to 85$ 80、Aircraft: Air Superiority 80、Artillery: Howitzer 76、Aircraft: Multirole 73。不是 NameInMenuToken。
- 轴4 已用 .dic 全解码（24 个）= 15 个 Trait: [..]（STAT/AoE/KE/FnF/HEAT/GUID/CORR/RAD/SA/SMK/NPLM/SHIP/DEF/CLUS/SEAD）+ 5 个 Movement:（Tracked/Wheeled/Flying/Amphibious/Infantry）+ 1 Prototype + 3 Sailing:（Coastal/River/Deep sea）。总计 7,177 项 / 6,279 唯一；471 个描述符有重复、898 个重复项；top Trait: [STAT] Stationary 962 项/612 描述符、Movement: Tracked 763、Trait: [AoE] 715、Movement: Flying 535、Trait: [KE] 511。
- 轴4 重复最多的 token（含重复的描述符数）：STAT 330、AoE 186、CORR 131、FnF 74、KE 16、RAD 16、DEF 15、SHIP 14、GUID 7、SA 1、NPLM 1。T-34 的 STAT 出现 2 次。
- Sailing 字段 32 个 = Factory12 水面舰；其中 30 个有 Filters，其 Sailing 值恰好对应轴4 的 Sailing 标签（Coastal 10=COASTER、River 10=RIVER、Deep sea 10=DEEP SEA）；另 2 个有 Sailing 字段却无 Filters 的是 Unit_LCM_8 #20269、Unit_Type_068_Yuqing #20290。CIWS 与 Sailing 的 32 件是同一集合。
- TypeUnitValue：2,830 个有值（主 1,414=地面 1,391+FOB 23；瘦身 1,391；直挂 25），33 个不同值。value→hint 严格一对一（附录 C）；1=F.O.B.(23)、36=Smoke(15)、37=Fire(10)；其余 30 个地面角色。主/瘦身 2,204 对同值同缺；813 个地面单位整对缺值（24 种 hint：Rifle Team 139 对、AA Missile 94、IFV 94、Ground Attack Aircraft 93、Air Superiority 84、Multirole 83…）。
- TypeUnitHintToken：4,457/4,457、58 种。top Main Battle Tank 394、Rifle Team 278、Armored Personnel Carrier 240、Armored recon 212、Anti-Aircraft Missile 188、Infantry Fighting Vehicle 188、Ground Attack Aircraft 186、Tank Destroyer 180、Air Superiority fighter 168、Multirole combat aircraft 166。T-34=935153265904 Cavalry Tank；FOB=8421560901233333；Smoke=8953247449173034；Fire=139894487969258；#102864=15657578 vide。
- NameInMenuToken：4,431/4,457、2,194 个不同 hash；T-34=32280711575 KPz T-34/85M；23 个 FOB 全 67148 FOB。MotherCountry：4,431/4,457、23 个国家码；top URSS 411、US 347、POL 217、RDA 213、ITA 209；T-34=RDA。
- 身份副本校验：主件 2,227/2,227、瘦身 2,204/2,204 的 NameInMenuToken 与 MotherCountry 都和 owner 相等（0 例外）；主/瘦身 2,204 对之间的 TypeUnitValue、TypeUnitHintToken、NameInMenuToken、MotherCountry 全部“同值同缺”（2204 对）；直挂 26 件无 NameInMenuToken/MotherCountry。
- GenerateName：2,204 件全 True，恰好=2,204 个地面主件（不含 FOB 23、不包含直挂 26）；T-34=True；全库没有 False 样本。
- UnitInfoJaugeType：2,033 件有值，全为地面主件（2,204 中 171 缺）；1:372、2:962、3:262、4:279、5:158。1 的集合与 Training 的 372 件 100% 重合；按 Factory/角色：1=步兵域（6:294/10:55/3:23）、2=车/舰（8:398/9:232/10:143/3:153/12:36）、3=直升机（11:167/10:45/3:42/12:8）、4=固定翼（7:264/12:15）、5=防空（13:158）；缺=Factory13 炮兵 165（Howitzer 76+MLRS 43+Mortar 46）+ Factory12 反舰导弹 6。T-34=2。
- Training：372 件有值（全主件、全地面）；Regular 202、Shock 89、Elite 56、Militia 19、None 6；按 Factory 6:294/10:55/3:23；hint 全为步兵类（Rifle Team 139、AA Team 49、Commando 33、Recon Squad 30、Anti-Tank Team 29、Fire Support Squad 27、Recon team 25、Command Squad 23、Engineers Squad 17）。
- CIWS：32 件有值（全 Factory12 水面舰）：None 15、Medium 6、Good 4、Very good 3、Bad 3、Exceptional 1；Sailing：同 32 件，RIVER 12、COASTER 10、DEEP SEA 10。示例 Unit_Oliver_Hazard_Perry=Medium/DEEP SEA、Unit_Kongo=Very good/DEEP SEA、Unit_Udaloy_II=Exceptional/DEEP SEA、Unit_LCU1610=None/RIVER。
- 直挂 26：#102864 的 owner = 360 个 Missile_*（TUniteDescriptor）；15 个 SmokeTypeUnitController 各 1 个 owner（Smoke_*）；10 个 FireTypeUnitController 各 1 个 owner（Fire_*，含 Fire_FireTest1–3、WargameFireForTestIA、FireWithHighSpreadProba）。合计 385 条直挂边。
- FOB 23：Building_FOB_<国> 23 个 TUniteDescriptor；每个 TypeUnit selector 只挂 #34407（如 ANZ 的 selector #34304→main #47202）；无瘦身件。主件：TypeUnitValue 1、Hint F.O.B.、Name 全 FOB、Filters {1:[Supply: FOB 2073690441292], 2:[三个年代桶], 3:[6 个非 Naval 特化]}，无 GenerateName/UnitInfoJaugeType；owner MotherCountry 各不相同。
- T-34 链已逐 id 复核：#19914→#28609→Default #41576；#28609.Selection=#34407(P11=1,cond #47302)+#41575(P11=2,cond #47303,desc #53656)。#41576 入边 1（仅 #28609），#53656 入边 1（仅 #41575），#41575 只被 #28609 用；#41576 8 属性；#53656 5 属性；主件/瘦身 4 个身份字段全同；主件 Filters 4 轴 1+1+4+4 项（轴4 STAT×2）。
- RTTI（archive/shelved/reverse_engineering/re_rtti.txt 行 7783/7825/7829/7844/7854 等）：TTypeUnitModuleDescriptor 存在；内存类型含 TTypeUnit::Type 枚举、eset<TTypeUnitTag*>、TFastHashMap<FilterCategories, evector<TLocalisationToken>>、以及带内联存储的 FilterCategories→token 向量。NDF 的 TTypeUnitTag 11 个实例仍 0 引用、未在本类任何属性里出现（旧 05 文档亦为 0 边）。
- 字典解码：只读读取游戏安装（D:\Program Files\Epic Games\WargameRedDragon）的 325 个 .dic 文件（US，11,992 条，core.schema_audit.load_dic_index(GameData(),'us')），解出 58 个 TypeUnitHintToken、50 个轴1、24 个轴4；CIWS 值 (Good/Medium…) 与社区 cheat sheet 给出的 hash 一致。未启动游戏、未改任何游戏文件。

## 13. 开放问题 / 未知

1. ParamId=11 的 1/2 语义尚未钉死：FPV 代码注释说 CreateSpawnedUnit 的 spawned-object context=1，但 FPV 又必须把 CompanyUnit/TypeUnit/Selection 的 Selection 清空（retail 克隆在 spawned context 会缺模块），与“P11=1 → 无 Descriptor → 落回 Default”的读法有张力；另外哪个值对应军械库/战斗也无实机结论。见 TU-T1。
2. 牌组特化资格到底读 unit.UnitTypeTokens 还是主件 Filters[3]（或合并）：2,086 对完全相同，77 个 Filters[3] 只多 Naval，而 UnitTypeTokens 全库 0 Naval；TDeckAttributes.UnitTypeList 却含 Naval，TShowRoomDeckRuleManager 也按 7 特化分。原版天然差异 77 个是现成对照。见 TU-T2。
3. 年代门槛读 unit.ProductionYear 还是 Filters[2]：两者 2163/2163 一致；EXP-01 只验证了 ProductionYear 改 1986 后卡面年份变 1986，没有验证年代限制筛选/牌组可见性。见 TU-T3。
4. Filters 轴1 与轴4 在 UI 里究竟怎么被消费：文本已解出（轴1=50 个 unit-type 标签；轴4=Movement/Trait/Prototype/Sailing），社区 wiki 也把它叫 unit types / cluster,nplm；但没有运行时证据说明是军械库筛选、悬停、单位信息条还是牌组编辑器。轴1 的 50 标签与 TypeUnitValue/Hint 的映射规则也未知。见 TU-T4。
5. GenerateName 的语义：2,204 个地面主件恒 True，FOB/直挂没有；为什么只有地面主件要？True 时自动生成的是什么名？mod 脚本普遍在克隆 #102864 新角色时写 False，但无人给出实测。见 TU-T5。
6. UnitInfoJaugeType 的枚举名/UI 作用未知：数据上 1–5 严格按步兵/车辆舰艇/直升机/固定翼/防空分层，缺省 171 全是炮兵/反舰导弹；但“jauge（条）”具体画什么、是否存在类型名表未查到。见 TU-T6。
7. Training、CIWS、Sailing 的 gameplay 边界：Toolkit 明确 Training 是卡面 label、Experience 才控制 veterancy；CIWS/Sailing 在 32 艘水面舰上是显示 hash；Sailing 是否同时限制可部署水域/航路（RIVER/COASTER/DEEP SEA 看起来像航行域）尚无测试。见 TU-T8。
8. 直挂 26 件无 NameInMenuToken / MotherCountry（含 360 个导弹共享的 #102864），这些 Smoke/Fire/Missile 实体在 UI 里怎么取名/国家，是否根本不显示？未知。
9. 41 个无 Filters 的地面单位与 77 个 Naval 例外的来源：是旧数据未迁移、手工维护遗漏、还是按 ShowInMenu/模式故意缺？数据管线的生成规则未知（41 个里 28 个也无 UnitTypeTokens、33 个无 ProductionYear）。
10. #102864 被 360 个 Missile_* 实体共享的空壳（Hint=vide，无 value/name/country）为何需要 TypeUnit 模块、引擎用它做什么（目标分类？弹药显示？）未知；TTypeUnitTag 的 RTTI set 也没有 NDF 连接，属于旧遗留。

## 14. 实验规格（全部 not_run，由 lead 的统一测试通道执行；本子 Agent 未启动游戏）

| id | what（改法与观察） | 预期/结果 |
|---|---|---|
| TU-T1 | 上下文分支：复制 T-34 → 克隆 selector #28609、filter #41575、主件 #41576、瘦身件 #53656。A：把克隆的 P11=2 filter.Descriptor 指向主件克隆（并在主/瘦身各用可区分的 NameInMenuToken 或 Filters[1]）；B：只把克隆的 #41575.Condition 换成 #47302(P11=1)；C：把克隆 selector.Selection 置空。分别进城械库、战斗部署、FPV spawned 三类观察：名称、单位类型筛选 chip、是否出现在军械库。 | 未执行。预期：辨认 ParamId=11 的 1/2 分别对应哪个场景、哪份描述符在军械库生效、无 Descriptor 的 #34407 是兜底 Default 还是门；C 可确定 Selection 对生效是否必要。 |
| TU-T2 | 牌组资格来源：复制 T-34（UnitTypeTokens=[Motorized,Support,Mechanized,Armored]；Filters[3] 同）。A：只在主件 Filters[3] 追加 Naval 62506243794138；B：只在 unit.UnitTypeTokens 删 Armored 4000399303472732（Filters[3] 不动）；C：只在 unit.UnitTypeTokens 加 Naval；D：只在主件 Filters[3] 删 Armored。逐一看：对应专精的牌组里卡是否可选/军械库是否显示。 | 未执行。预期确定牌组特化资格读 unit.UnitTypeTokens 还是 Filters[3]（或两者）；A/C 的差异可解释 77 个原版只多 Naval 的样本。 |
| TU-T3 | 年代门槛：复制 T-34（PY=1969，Filters[2]=1980 and less）。A：只把 unit.ProductionYear 改 1986；B：只把主件 Filters[2] 改 1986 and later 62505953911425；C：两处都改。分别建 1980/1985/1990 三档限制的牌组，看卡片可不可选、军械库年代筛选是否跟随。 | 未执行。预期判定年代门槛读 ProductionYear 还是 Filters[2]；EXP-01 已证 PY 驱动卡面年份，但未测年代筛/牌组门槛。 |
| TU-T4 | Filters 轴1/4 的 UI 消费：复制 T-34，A：主件 Filters[1] 从 Cavalry tank 换成 Infantry: Rifle 或 MBT: 45$ to 85$；B：主件 Filters[4] 删掉一个 STAT（或加 Trait: [RAD]）。看军械库的 unit-type 筛选/chip/悬停、单位信息条、牌组编辑器筛选哪项变化。 | 未执行。预期确认轴1=军械库 unit-type 标签、轴4=显示 trait 标签；若都不变，则它们只被其他界面/引擎内部使用。 |
| TU-T5 | GenerateName：复制 T-34，A：主件 GenerateName True→False（保留 NameInMenuToken）；B：删除 GenerateName；C：只改 NameInMenuToken。比较军械库卡面名、部署后兵牌名、编队/战报名、脚本生成单位名。 | 未执行。预期判定它是否控制自动生成名称；若 A/B 无差异，则原版为遗留/无消费者字段。 |
| TU-T6 | UnitInfoJaugeType：复制 T-34，把主件 UnitInfoJaugeType 2 分别改 1/3/4/5 各一份；进 军械库预览、战斗中按 I 的单位信息面板，记录信息条布局/数值行；对照不改的 2。 | 未执行。预期验证 1=步兵、3=直升机、4=固定翼、5=防空（车辆=2）的 UI 对应；若布局不变，则该字段另有所指。 |
| TU-T7 | Training 仅标签：复制一个步兵（如 Unit_75_Highlanders，Training=Regular），A：只把主件 Training 改 Elite hash（不改 Experience 模块）；B：只改 Experience 的初始等级/XP 做对照；C：只改 Training 的 6 个 None 之一。进 军械库与战斗，记录卡面标签、实际初始经验与命中/士气。 | 未执行。预期 A 只变卡面文字、战斗初始 veterancy 不变（Toolkit 说 Experience settings control veterancy）；C 可看真实 hash "None" 是否等价于无标签。 |
| TU-T8 | CIWS/Sailing：复制 Unit_Oliver_Hazard_Perry（CIWS Medium/SAILING DEEP SEA，有 Filters）。A：主件 CIWS→Exceptional；B：Sailing→RIVER，并同步/不同步 Filters[4] 的 Sailing 标签；C：把 Sailing 加到一艘陆地车辆看是否报错/出现。进 军械库、部署，看文字、可部署水域/航路是否改变。 | 未执行。预期 A 只改显示；B 可判断 Sailing 是否影响航行/可部署水域，及 Filters[4] 是否只 UI。 |

## 15. 来源

- docs/modules/DEEP_PLAN.md §2（本档案结构/验收标准）
- data/reports/schema_reference.json → TTypeUnitModuleDescriptor（11 行 used/total，与本轮重算一致）
- docs/modules/05-identity-logic.md → TTypeUnitModuleDescriptor / TModuleSelector / TModuleSelectorFilter / TTypeUnitTag 节（旧浅层档案；本轮更正：ControllerName 不固定、直挂 26 含 15 Smoke+10 Fire+1 共享空壳、TypeUnitValue 分布、UnitInfoJaugeType/Training 等新发现）
- docs/modules/00-overview.md §3 跨组结论 4/6/12（身份副本/4 轴/4,457 拆分）
- docs/UNIT_AUTHORING_GUIDE.md §4 牌组与筛选器、T-34 例（§7 附近）
- docs/NDF_DATA_GRAMMAR.md §4.6 单位标签 UnitTypeTokens 的 7 个特化 token
- docs/UNIT_SCHEMA.md → TTypeUnitModuleDescriptor（fill 与样本对照）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md — Specialization tags (UnitTypeTokens)=Deck-type eligibility；ProductionYear=era cutoff；MaxPacks/MaxDeployableAmount 等
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md — Deck tab (Factory)；TypeUnitValue/Training=Card labels；Experience settings control veterancy；Displayed name/Country 释义
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/text-settings.md — 翻译字段
- archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md → “装备本身的类型是否能扩展”（TypeUnitValue=2/11/19/27/32 示例；SEAD 与部分舰船未设 value；Smoke=36/Fire=37；TTypeUnit::Type 原生已编译，加整数≠注册新玩法；TypeUnitValue/Hint/战斗目标通道互不等同）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md — 4,457 行；Factory=3/6/7/8/9/10/11/12/13 军械库页签；TypeUnit 2,612 条引用
- archive/research/rd_mod-src/development/docs/DECK_AND_FACTIONS.md — MotherCountry 与旗帜/Deck lists（PactUnitIds/OtanUnitIds）不同层、只改字符串不够
- archive/research/rd_mod-src/fpv.md L67（CompanyUnit/TypeUnit/Selection 的 selector 条件与 spawned context）；development/tools/runtime/fpv/build_data.py L215–233（spawned context ParamId 11=1；TypeUnit Selection=[]；NameInMenuToken、GenerateName=False）；loitering/build_data.py L80（clone 102864，TypeUnitValue=48，GenerateName=False）；weapon_targets/build_data.py L43–55（38–48 等角色）；engineer/build_data.py L33
- archive/shelved/reverse_engineering/re_rtti.txt 行 7783/7825–7854（TTypeUnitModuleDescriptor、TTypeUnit::Type、TTypeUnitTag set、FilterCategories map）
- archive/shelved/bigmek_data/schema/component_audit.json、archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md（legacy 计数/分类；无额外字段语义）
- 只读字典：core/game_data.py + core/schema_audit.load_dic_index(GameData(),'us')（US 11,992 条 .dic；解出全部 hint/轴1/轴4 文本；未改游戏目录）
- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets — “TTypeUnit filter related”: map1 unit types / map2 categories (A/B/C 1990/…/null) / map3 what spec decks get it / map4 stuff like cluster, nplm；UnitTypeTokens 7 hash；CIWS hash；恢复 deprecated 单位的 ShowInMenu→UnitTypeTokens→Filters 四步
- https://www.cnblogs.com/fengmao31/p/13908291.html — 战争游戏红龙修改手册（恢复隐藏单位：ShowInMenu 置 True + TypeUnit 套用同型单位；UnitTypeTokens 六个分专精 hash；只改 MotherCountry 牌组无法出兵的警告）
- https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/decks/ 与 /units/ — Mod Toolkit 发布页（本地副本见上）

## 附录 A · 轴 1：50 个 unit-type 标签（全）

| token | 标签（US dic） | 主件数 |
|---|---|---|
| `543605519759573970` | Recon: Vehicle | 143 |
| `2073690420877` | Transport: Armored Personal Carrier | 126 |
| `8493836281373661` | Tank Destroyer | 116 |
| `2073690493655` | Air Defense: Missile | 93 |
| `543605510247662545` | Infantry: Rifle | 90 |
| `2073690453024` | Transport: Infantry Fighting Vehicle | 83 |
| `8493836278793539` | MBT: 45$ to 85$ | 80 |
| `543605501576992730` | Aircraft: Air Superiority | 80 |
| `132716186945443` | Artillery: Howitzer | 76 |
| `543605514661651676` | Aircraft: Multirole | 73 |
| `543605522124604559` | Helicopter: Transport | 69 |
| `8493836278793538` | MBT: 40$ and less | 67 |
| `8493836265894609` | Air Defense: Gun | 62 |
| `543605521105159122` | Fire Support | 61 |
| `543605501726610894` | Command: Tracked | 61 |
| `543605509021865420` | Aircraft: Bomber | 56 |
| `8493836278793540` | MBT: 90$ and more | 53 |
| `2073690428878` | Command: Wheeled | 49 |
| `8493836065932431` | Helicopter: Gunship | 49 |
| `8493836097618635` | Infantry: Anti-Aircraft | 48 |
| `543605514562560732` | Artillery: Mortar | 46 |
| `543605519759516630` | Recon: Helicopter | 45 |
| `132716190066461` | Artillery: MLRS | 43 |
| `543605513485936415` | Supply: Vehicle | 39 |
| `132716187448217` | Infantry: Commando | 33 |
| `2073690420311` | Aircraft: Anti-Tank | 32 |
| `543605501758862745` | Helicopter: Anti-Tank | 31 |
| `8493836097618654` | Infantry: Anti-Tank | 29 |
| `8493836097668045` | Recon: Infantry | 29 |
| `132716188219230` | Infantry: Fire Support | 27 |
| `543605503591310869` | Cavalry tank | 26 |
| `543605513485886422` | Supply: Helicopter | 26 |
| `132716189791760` | Infantry: Light | 24 |
| `543605510247601614` | Command: Infantry | 23 |
| `2073690441292` | Supply: FOB | 23 |
| `543605521018361501` | Recon: Special Forces | 22 |
| `8493836048593614` | Aircraft: SEAD | 19 |
| `543605505952921104` | Infantry: Engineer | 17 |
| `543605514460279631` | Infantry: Reserve | 17 |
| `543605503787869142` | Command: Helicopter | 16 |
| `543605501576991891` | Aircraft: Anti-Ship | 14 |
| `543605501440095641` | Helicopter: Anti-Aircraft | 13 |
| `543605506035520222` | Ship: Escort | 11 |
| `543605503787861779` | Ship: Command | 11 |
| `543605506991552402` | Flamethrower | 9 |
| `543605509024502931` | Helicopter: Anti-Ship | 8 |
| `543605524055839891` | Artillery: Anti-Ship | 6 |
| `543605503892772826` | Ship: Coastal support | 6 |
| `543605510251280141` | Aircraft: Interceptor | 4 |
| `543605515402438225` | Ship: Supply | 2 |

## 附录 B · 轴 4：24 个 trait/movement 标签（全，按出现次数）

| token | 标签（US dic） | 出现次数（含重复） |
|---|---|---|
| `8493836048655070` | Trait: [STAT] Stationary | 962 |
| `543605514563610379` | Movement: Tracked | 763 |
| `132716188187919` | Trait: [AoE] Area of Effect | 715 |
| `2073690441123` | Movement: Flying | 535 |
| `2073690441039` | Trait: [KE] Kinetic | 511 |
| `543605514563622031` | Movement: Wheeled | 476 |
| `132716188208336` | Trait: [FnF] Fire & Forget | 411 |
| `8493835963180179` | Movement: Amphibious | 395 |
| `543605514563565072` | Movement: Infantry | 359 |
| `8493836045710046` | Trait: [HEAT] High Explosive Anti-Tank | 341 |
| `8493836216145817` | Prototype | 334 |
| `8493836045513934` | Trait: [GUID] Guided | 306 |
| `8493836044441372` | Trait: [CORR] Corrected shot | 301 |
| `132716188254926` | Trait: [RAD] Radar | 224 |
| `2073690441547` | Trait: [SA] Semi-Active | 142 |
| `132716188259797` | Trait: [SMK] Smoke | 131 |
| `8493836047328663` | Trait: [NPLM] Napalm | 67 |
| `8493836043913042` | Trait: [SHIP] Anti-ship | 61 |
| `132716188197840` | Trait: [DEF] Anti-missile Defense | 56 |
| `8493836044429277` | Trait: [CLUS] Cluster | 36 |
| `543605507130454734` | Trait: [SEAD] Suppression of Enemy Air Defenses | 21 |
| `132716187210699` | Sailing: Coastal | 10 |
| `132716187472843` | Sailing: River | 10 |
| `132716186948555` | Sailing: Deep sea | 10 |

## 附录 C · TypeUnitValue → TypeUnitHintToken（33 个值，全）

| 值 | hint token | 英文标签 | 件数（主+瘦身+直挂/FOB） |
|---|---|---|---|
| 1 | `8421560901233333` | F.O.B. | 23 |
| 2 | `95006` | Main Battle Tank | 394 |
| 3 | `102012366573172` | Main Battle Tank Prototype | 14 |
| 4 | `935153265904` | Cavalry Tank | 54 |
| 6 | `514285044` | Tank Destroyer Prototype | 12 |
| 7 | `52212649863732` | Armored recon | 212 |
| 8 | `480939315` | recon | 72 |
| 9 | `126075356012020` | Armored recon Prototype | 4 |
| 10 | `46733` | Armored Personnel Carrier | 240 |
| 11 | `51053919136305` | Anti-Aircraft Artillery | 124 |
| 12 | `52359589194289` | Tank Destroyer | 180 |
| 14 | `950039899369` | Command Vehicle | 66 |
| 15 | `32125705342` | Supply Truck | 66 |
| 16 | `332313310` | Anti-Tank Team | 132 |
| 17 | `332313291` | Anti-Aircraft Team | 98 |
| 19 | `1361159825972` | Recon Squad | 60 |
| 20 | `3216582327086` | Engineers Squad | 34 |
| 21 | `32038880885` | Commando Squad | 66 |
| 22 | `52219601996729` | Self-Propelled Artillery | 152 |
| 23 | `6121245` | Multiple Rocket Launcher Vehicle | 86 |
| 24 | `73777650834295` | Flamethrower Vehicle | 18 |
| 25 | `2056045153785` | Fire Support Vehicle | 82 |
| 26 | `6706464309509358` | Mortar Carrier | 92 |
| 27 | `76923499895733` | Gunship Helicopter | 104 |
| 29 | `76923487960621` | Anti-aircraft Helicopter | 30 |
| 30 | `50458973223786` | ATGM / AA Helicopter | 12 |
| 31 | `50458747382894` | ATGM Helicopter | 62 |
| 32 | `124190484507758` | Recon Helicopter | 88 |
| 33 | `556083770487909486` | Transport Helicopter | 144 |
| 34 | `538979897679981678` | Supply Helicopter | 52 |
| 35 | `60802346953838` | Command Helicopter | 32 |
| 36 | `8953247449173034` | Smoke | 15 |
| 37 | `139894487969258` | Fire | 10 |

## 附录 D · 无 TypeUnitValue 的 25 个 hint（含 vide）

| hint token | 英文标签 | 件数（含直挂） |
|---|---|---|
| `30781029611` | Rifle Team | 278 |
| `12461993528` | Anti-Aircraft Missile | 188 |
| `78880` | Infantry Fighting Vehicle | 188 |
| `70347` | Ground Attack Aircraft | 186 |
| `12597452469` | Air Superiority fighter | 168 |
| `105194373442349` | Multirole combat aircraft | 166 |
| `12747070633` | Command Armor | 98 |
| `199174064` | Command Tank | 62 |
| `87099702631849` | Fire Support Squad | 54 |
| `69359220148904` | Recon team | 50 |
| `14844288425` | Command Squad | 46 |
| `7664334` | SEAD | 38 |
| `3341585401470078` | Armored Supply Truck | 16 |
| `1231374207417` | Gunboat | 14 |
| `3115863` | Anti-Ship Missile Launcher | 12 |
| `1159350873706` | Frigate | 12 |
| `60808074337898` | Corvette | 12 |
| `818118579996` | Anti-Tank Team (RR) | 10 |
| `1008124525886` | Destroyer | 10 |
| `60808074334923` | Air-Defense Corvette | 6 |
| `211516202` | Landing Craft Mechanized | 4 |
| `211355212` | Logisitic support vessel | 4 |
| `49352906619565` | Air Defense Anti-Tank System | 2 |
| `78807949271755` | Air-Defense Gunboat | 2 |
| `15657578` | vide | 1 |

## 附录 E · 41 个无 Filters 的地面主件（owner unit debug 名）

`Unit_2eme_REP_FAMAS`, `Unit_ATGM_Dragon`, `Unit_BRDM2U_Tuto`, `Unit_CAN_85_Pathfinders`, `Unit_CMD_Type_74_JAP`, `Unit_HN5C_Truck`, `Unit_ITA_Bersaglieri_90`, `Unit_JAP_90_Rangers`, `Unit_KPZ_T55AM`, `Unit_Kpz_T72G`, `Unit_M113`, `Unit_NK_Kub`, `Unit_PZRK_Strela_2`, `Unit_Pinzgauer_ANZ`, `Unit_RFA_Fufu`, `Unit_SU_60_Jyu_MAT_JAP`, `Unit_Soldat_Allemand_Leger`, `Unit_Soldat_Allemand_Leger_SOLO`, `Unit_Soldat_Allemand_Lourd`, `Unit_Soldat_US_Leger`, `Unit_Soldat_US_Leger_SOLO`, `Unit_Soldat_US_Lourd`, `Unit_T55AM1`, `Unit_Trabant01`, `Unit_Type_69_IIA_CHI`, `Unit_Type_80_II_CHI`, `Unit_Type_83_spaag_NK`, `Unit_UK_85_Green_Jacket`, `Unit_Barge_OTAN`, `Unit_Barge_PACT`, `Unit_LCM_8`, `Unit_ProtoBatal_OTAN`, `Unit_ProtoBatal_PACT`, `Unit_Type_068_Yuqing`, `Unit_AH1_Cobra`, `Unit_AH1_Cobra_Sidewinder`, `Unit_KHS_MI_8TV`, `Unit_MI24_Hind`, `Unit_Mi40_URSS`, `Unit_HEMTT_E3`, `Unit_Mirage_IIIE2Z_SA`

## 附录 F · 77 个 Filters[3] 只多 Naval 的单位（owner unit debug 名）

`Unit_Chamsuri`, `Unit_Combat_Boat`, `Unit_Donghae`, `Unit_Fremantle`, `Unit_Hatsuyuki`, `Unit_Howitzer`, `Unit_Komar`, `Unit_Kongo`, `Unit_LCU1610`, `Unit_Lafayette`, `Unit_Muna`, `Unit_Najin`, `Unit_Nanuchka_III`, `Unit_Oliver_Hazard_Perry`, `Unit_Osa`, `Unit_PC_Chong_ju`, `Unit_Paek_Ku_52`, `Unit_Pegasus`, `Unit_Pohang`, `Unit_Shantou`, `Unit_Shmel`, `Unit_Sovremenny`, `Unit_Tarantul_III`, `Unit_Type_037_II`, `Unit_Type_051_Luda`, `Unit_Type_053HT_Jianghu_III`, `Unit_Type_21_Frigate`, `Unit_Type_62_Shangai`, `Unit_Udaloy_II`, `Unit_Zippo`, `Unit_AB212_Heligulfo_ITA`, `Unit_AS_332F_Super_Puma`, `Unit_AS532_Cougar_NL`, `Unit_AS56MBPanther`, `Unit_Ka_27PLP`, `Unit_Lynx_HAS2`, `Unit_Mi14PL`, `Unit_SH_60F_Sea_Hawk`, `Unit_SuperPuma_Plan`, `Unit_UH_1H_Huey_ITA`, `Unit_UH_1N_ITA`, `Unit_UH_1N_MG_ITA`, `Unit_A5_Nanchang_NK`, `Unit_A6F_Intruder`, `Unit_AV_8B_Harrier_ITA`, `Unit_Buccaneer_S_50_SA`, `Unit_CF18_ASW`, `Unit_CF_104_NO`, `Unit_CL_13B_Mk_6_Sabre_SA`, `Unit_Canberra_BI_SA`, `Unit_Carver_SA`, `Unit_Cheetah_C_SA`, `Unit_Cheetah_D2_SA`, `Unit_Cheetah_D_SA`, `Unit_Cheetah_E_SA`, `Unit_F104G_ITA`, `Unit_F104S_ASA1_ITA`, `Unit_F104_Starfighter`, `Unit_F111G_ANZ`, `Unit_FA18E_Super_Hornet_US`, `Unit_G91_R1_GINA_ITA`, `Unit_G91_Y_GINA_ITA`, `Unit_Impala_Mk_II_SA`, `Unit_JH7_Xian_CHI`, `Unit_Mig29K_Fulcrum`, `Unit_Mirage_F1AZ_SA`, `Unit_Mirage_F1CZ_SA`, `Unit_Mirage_IIIEZ_SA`, `Unit_Mirage_III_CZ_SA`, `Unit_Q5_Marine_CHI`, `Unit_Su27K_Flanker`, `Unit_Super_Etendard_SEM`, `Unit_Tornado_A200_ITA`, `Unit_Tornado_GR1B`, `Unit_Vampire_FB_52_SA`, `Unit_nor_F16_Block15`, `Unit_rfa_Tornado_Marine`

## 附录 G · 其它可复核事实

- 轴1/轴2/轴3/轴4 各轴长度分布：轴1=1（2186）；轴2=1（2163）+3（23）；轴3=1:102,2:305,3:416,4:451,5:492,6:365,7:55；轴4=0:23,1:344,2:502,3:527,4:418,5:140,6:72,7:43,8:55,9:27,10:8,11:14,12:1,13:3,14:2,17:3,21:2,27:2。
- Filters 键组：{1,2,3,4}=2,163；{1,2,3}=23；无=41。
- 逐属性 fill：见 §1.2 与 JSON key_fields。
- 所有 4,457 个实例的 11 个属性均无未声明属性；值类型与 schema 一致（ControllerName TableString、TypeUnitValue Int32、Hint/Name/Training/CIWS/Sailing LocalisationHash、GenerateName Bool、Filters MapList、MotherCountry TableString、UnitInfoJaugeType UInt32）。
- 游戏 .dic 只读解码：US 325 文件 11,992 条；全部 58 个 hint、50 个轴1、24 个轴4 都命中；未启动游戏、未改任何文件。

