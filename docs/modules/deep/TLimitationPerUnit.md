# TLimitationPerUnit · 单位数量限制表（Army General 战役战斗群编成 × 老兵等级）

> 状态 **needs_test**（3,881 实例 / 4 声明属性 / 出边 4,946 / 入边 6,457 全部来自 934 个 `TWargameNationDeck.UnitLimitations` / 共享 1,152 行 / T-34 三变体 0 条 = 回库确定；5 槽=Rookie→Elite、数量=战斗群编成名额 有社区+邻类互证，**上限还是初始/补充、999 行、4 项行、Transporter 白名单、SuperTransporter 作用 = 未实测**）  
> 数据基准：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）；全部计数为本轮只读重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TLimitationPerUnit.json](../../../data/modules/deep/TLimitationPerUnit.json) · 作者 deep-limitation · 2026-12-21

## 0. 核心结论（TL;DR）

1. **它是 Army General 战役战斗群（battlegroup）的「编成数量表」，不是联机卡组上限。** 每个 `TWargameNationDeck` 有一个 `UnitLimitations` 列表，里面每一项是一个 `TLimitationPerUnit`：`Descriptor` 指单位，`NbUnitByLevel` 是 5 个老兵等级各编多少个。联机/遭遇战「一副牌最多带几张卡」是 `TUniteAuSolDescriptor.MaxPacks`，每卡各等级可部署数是 `MaxDeployableAmount` —— 两个是别的字段。
2. **3,881 个对象，4 个声明属性全部在用：** `Descriptor` 3,881、`NbUnitByLevel` 3,881、`Transporter` 1,063（27.38%）、`SuperTransporter` 2（0.05%）。没有第 5 个属性，没有名字（`ClassNameForDebug` 0 个），全部 top=False（非顶层对象）。
3. **出边 4,946：** `Descriptor` → 3,825 条 `TUniteAuSolDescriptor`（1,008 个不同单位）+ 56 条 `TUniteDescriptor`（15 个 `Building_FOB_*`）；`Transporter` → 1,063 条 AuSol（130 个不同单位）；`SuperTransporter` → 2 条，均指 `Unit_Type_068_Yuqing #20290`（1 个）。覆盖 1,008 / 2,204 个 AuSol 单位（45.72%）+ 15 / 23 个 FOB（65.22%）；每单位可有 1–30 行。
4. **入边 6,457，只有一个来源：** 934 / 936 个 `TWargameNationDeck.UnitLimitations`（List）；每个 `TLimitationPerUnit` 至少被 1 个 deck 引用。**共享很重**：1,152 / 3,881 行（29.7%）被 2–26 个 deck 共用（最高 `#117160 Building_FOB_JAP [2,0,0,0,0]`，26 个）。就地改会波及所有引用它的战斗群。
5. **`NbUnitByLevel`：** 3,879 行长 5、2 行长 4；19,403 个 int 中 15,271 个是 0（78.7%），3,663 / 3,881 行（94.4%）只有 1 个槽非零。最常见 `[0,0,4,0,0]`×280、`[0,0,8,0,0]`×247、`[4,0,0,0,0]`×223。5 槽按与 `MaxDeployableAmount` 相同顺序读作 **[Rookie, Trained, Hardened, Veteran, Elite]**（槽 0 有社区 modding guide 的「add 20 rookie units」直证；1–4 为同序推断）。值域 0–999；除唯一全 999 行外最大 200。
6. **T-34 没有条目。** `Unit_T34B #19913`、`Unit_T34_85M #19914`、`Unit_T34_85M1 #19915` 在全部 3,881 行的 `Descriptor` / `Transporter` / `SuperTransporter` 三个字段里 **0 命中**。T-34 只通过常规卡组字段参与（`MaxPacks=2`、`MaxDeployableAmount=[0,24,18,0,0]`…）——它不在任何战役战斗群编成里。
7. **它不是卡组组成，也不是白名单。** 社区 modding guide 把这节叫 `TLimitationsPerUint`、归类「Adding new unit options for **campaign use**」；历史 BIGMEK 实验把 15 个 `TLimitationPerUnit.Descriptor` 重指后，遭遇战里的玩家卡组 M35 不变（「它控制的是限制而不是卡组组成」）。
8. **原版异常：** 2 行长度 4（`#116858`、`#117788`）、2 行全 0（`#117202`、`#118202`）、1 行全 999（`#121468`，Start Pact Deck 的 Strela-2）。全是孤例，含义未定；写脚本时必须先读长度。

## 1. 它是什么 / 不是什么

`TLimitationPerUnit` 是 **Army General 战役的战斗群编成表行**。它不挂在单位对象上，而是挂在 `TWargameNationDeck.UnitLimitations`（`TWargameNationDeck` 是 936 个顶层对象，即战役里的 battlegroup；社区称「battlegroups are in everything > TWargameNationDeck」）列表里：

```text
TWargameNationDeck #115242  "5th CMBG"（BGTitleToken → .dic）
 ├─ BGTitleToken / DescriptionToken
 └─ UnitLimitations: List [ TLimitationPerUnit, ... ]
        #115243 → Descriptor=Building_FOB_CAN   NbUnitByLevel=[4,0,0,0,0]
        #115244 → Descriptor=Unit_AVGP_Grizzly_HQ NbUnitByLevel=[0,0,0,0,8]
        #115246 → Descriptor=Unit_Canadian_Rifles NbUnitByLevel=[0,28,0,0,0]  Transporter=Unit_AVGP_Grizzly
        #115250 → Descriptor=Unit_can_Blowpipe   NbUnitByLevel=[0,12,4,0,0]  Transporter=Unit_can_M35_Truck
        ...
```

- **一行 = 一个单位（+ 可选运输）在 5 个老兵等级的数量。** 同一个战斗群里一个单位可以有多行（不同 `Transporter`），同一个单位也可以有多个战斗群各一份行（对象可能共享）。
- **`TWargameNationDeck` 不等同玩家的 `TShowRoomNdfDeck`。** 前者是战役 battlegroup，后者是遭遇战/联机卡组编辑器的玩家卡组（及其预置卡包 `TShowRoomNdfDeckPack`）。`TShowRoomDeckSerializer` 的 `OtanUnitIds` / `PactUnitIds` 是常规军械库名单，与本类无直接引用。
- **也不是 `TDeckConstraints`**（672 个；按 Category / UnitType / Country / Coalition 限制牌组构建）——那是常规牌组资格层，不是数量层。
- **时间/上下文：** `TWargameNationDeck` 的 936 个对象里 914 个有 `BGTitleToken`（如 5th CMBG、22. Special Airborne Rgt.、Jyske Division），还有教程/挑战/默认牌组（`Tuto 1–5`、`Challenge 01`、`Start NATO Deck`、`Start Pact Deck`）与 5 个带 `EndOfMissionRules` 的任务牌组。`TWargameDecks #121471.DefaultDeckByNation` 正指向 121447 (`Start NATO Deck`) 与 121467 (`Start Pact Deck`)。
- **社区定义（原话）：** Modding guide 的「Adding new unit options for campaign use (TLimitationsPerUint)」说：在 everything 里新增 `TLimitationPerUnit` → 填 `Descriptor` → 填 `NbUnitByLevel`：「Here I add 20 rookie units to the instance. The new instance should now also be available in the BGM.」；又说步兵要填 `Transporter`（类型 `TUniteAuSolDescriptor`，值填一个运输单位 id）。BGM = Battlegroup Manager（社区战役战斗群编辑器）。

**它不是**：
- ❌ 联机卡组的卡数上限（= `TUniteAuSolDescriptor.MaxPacks`）
- ❌ 每卡各老兵等级的可部署数（= `TUniteAuSolDescriptor.MaxDeployableAmount`，5 项 Rookie→Elite）
- ❌ 常规卡组运输白名单（= `TTransportableModuleDescriptor.TransportListAvailableForSpawn`）
- ❌ 预置联机卡包的 `OptionalTransport` / `OptionalSuperTransport`（= `TShowRoomNdfDeckPack`，160 个）
- ❌ 联机卡组的组成（历史实验：改 Descriptor 后战斗卡组不变）

## 2. 声明属性（4/4，schema 与回库一致）

| 属性（声明序） | prop id | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---:|---|---:|---|---|
| **`Descriptor`** | 1807 | ObjectReference | 3881/3881 | 单位（主单位） | → AuSol 3,825（1,008 个）；→ TUniteDescriptor FOB 56（15 个）。T-34 = 0 条 |
| **`NbUnitByLevel`** | 1808 | List\<Int32\>（5 项；2 行 4 项） | 3881/3881 | 5 个老兵等级各多少 | `[0,0,4,0,0]`×280 最常见；[Rookie,Trained,Hardened,Veteran,Elite] |
| **`Transporter`** | 1809 | ObjectReference | 1063/3881 | 战斗群指定的运输 | → AuSol 130 个不同；步兵 797、侦察 151、后勤 86… |
| **`SuperTransporter`** | 1810 | ObjectReference | 2/3881 | 第二层（超级）运输 | 两条都 → `Unit_Type_068_Yuqing #20290` |

> 没有 `ClassNameForDebug` / `_ShortDatabaseName` / `Token` / `Id`；4 个属性之外无任何已写属性。已写属性数：2 个:2,818 行、3 个:1,061 行、4 个:2 行。

### 2.1 `Descriptor` — 这一行是哪个单位

- 3,825 条 → `TUniteAuSolDescriptor`（1,008 个不同单位）；56 条 → `TUniteDescriptor`，**全部是 FOB**（15 个：`Building_FOB_ANZ/CAN/CHINE/DK/FR/JAP/NK/NOR/OTAN/POL/RFA/ROK/SWE/UK/Varsovie`）。
- 覆盖 1,008 / 2,204 个 AuSol（45.72%）+ 15 / 23 个 FOB（65.22%）＝ 1,023 个不同目标。
- 每目标 1–30 行（均值 3.79；735 / 1,023 个目标 >1 行）。行数最多：`Unit_Motorstrelki` 30、`Unit_NK_Fagot` 27、`Unit_PZRK_Igla` 26、`Unit_NK_Riflemen` 24、`Unit_LAAD_Stinger` 23、`Unit_NK_Scouts` 22、`Unit_Razvedka` 21、`Unit_VDV` 20、`Unit_Sapery` 20、`Unit_Ural_4320` 20、`Unit_JAP_Riflemen` 20。
- **T-34 三变体零命中**（详见 §5）。
- 改法：直接改引用；改前先查共享（§4.2），共享行先 clone。FOB 行要用 `TUniteDescriptor`，不是 AuSol。

### 2.2 `NbUnitByLevel` — 数值都在这里

**语义：** 所属战斗群中，该单位在各老兵等级的编制数量。5 槽顺序读作 `[Rookie, Trained, Hardened, Veteran, Elite]`：
- 槽 0=Rookie：社区 modding guide 在 `NbUnitByLevel` 里「add 20 rookie units」是**直证**。
- 槽 1–4：按 `TUniteAuSolDescriptor.MaxDeployableAmount` 的同序（Toolkit `decks.md`: Rookie, Trained, Hardened, Veteran, Elite；ResidentMario 的 wargame-data 五个同名字段同序）推断，**未实测**。

**结构/分布（本轮重算）：**

| 指标 | 值 |
|---|---:|
| 总 int 数 | 19,403 |
| 长度 5 / 4 | 3,879 / 2 |
| 0 的数量 / 占位 | 15,271 / 78.70% |
| 非零数量 | 4,132 |
| 总和 | 43,742（不含 999 行 38,747） |
| 不同元组 | 236 |
| 每行非零槽数：0/1/2/3/4/5 | 2 / 3,663 / 187 / 23 / 4 / 2 |
| 各槽非零数（0..4） | 946 / 1,143 / 1,420 / 500 / 123 |
| 各槽和 | 10,308 / 12,175 / 14,079 / 5,243 / 1,937 |
| 正数最常见 | 4(926)、8(777)、2(472)、6(445)、12(398)、1(183)、16(178)、24(121)、3(111)、32(72) |
| 值域 | 0 – 999（除 999 行外最大 200） |

最常见元组：`[0,0,4,0,0]`×280、`[0,0,8,0,0]`×247、`[4,0,0,0,0]`×223、`[0,8,0,0,0]`×218、`[0,4,0,0,0]`×216、`[8,0,0,0,0]`×168、`[0,0,6,0,0]`×151、`[0,6,0,0,0]`×149、`[0,0,12,0,0]`×134、`[0,0,2,0,0]`×124、`[0,12,0,0,0]`×103、`[0,2,0,0,0]`×96、`[12,0,0,0,0]`×91、`[0,0,0,4,0]`×90。

**典型形态：** 3,663/3,881（94.4%）只有一个槽非零，例如 `[0,0,4,0,0]` = 这个战斗群有 4 个 Hardened 该单位；剩下 216 行有 2 个以上非零槽（最高 5 槽的 2 行是 `#121454 [5,5,5,5,5]` 与 `#121468 [999×5]`，都在 Start NATO/Pact Deck）。**改法：** 直接改 5 个整数；`[0,12,0,0,0]`=12 个 Trained；0 表示该等级没有；用 5 项写回（见 §7 的长度坑）。

**不匹配 `MaxDeployableAmount`：** 4,132 个非零槽位置中 **1,933 个**对应的 `MaxDeployableAmount[i]` 是 0（2,199 个两者同时 >0）。所以本类不能读成「每卡可部署数」——「等级」在战役与常规卡组的语义可能不同（见 open_questions）。

### 2.3 `Transporter` — 战斗群里的固定运输

- 1,063 / 3,881（27.38%）有。`Descriptor` 的 Factory 分布：**6 步兵 797**、10 侦察 151、3 后勤 86、9 坦克 14、8 车辆 11、13 支援 4 → 主要是步兵，也有可运输的侦察/后勤/牵引炮单位。
- 224 个不同 `Descriptor` 单位、130 个不同运输目标。最常用：`Unit_LCM_8` 42、`Unit_Type_77_CHI` 40、`Unit_Type_068_Yuqing` 40、`Unit_Type_73_APC_JAP` 36、`Unit_BTR_60PB_NK` 33、`Unit_M998_Humvee` 30、`Unit_KM900_ROK` 27、`Unit_BTR_D` 25、`Unit_MTLB` 25、`Unit_Truck_Toyota_Type_73_JAP` 25、`Unit_BMP_1_NK` 25、`Unit_BTR60PZ` 24。
- **不是白名单**：1,063 条中只有 **485** 条在目标单位的 `TransportListAvailableForSpawn` 里，**578** 条不在。例：`#115250 Unit_can_Blowpipe` 的 `Transporter=Unit_can_M35_Truck`，而它的白名单只有 `AVGP_Grizzly / can_M113A2 / CH118`。所以战役运输是数据作者直接指定的；运行时是否查白名单未测。
- **同 deck 同单位多行：** 一个 deck 同一 `Descriptor` 最多 3 行；32 组「同 Descriptor + 同 NbUnitByLevel、不同 Transporter」（如 deck 118150 的 `Unit_NK_Riflemen` 两行 `[0,0,32,0,0]`，分别坐 `BTR80A_NK`、`BTR_60P_NK`）。改运输/数量要一起看。
- 7 个单位既是某行的 Descriptor 又是另一行的 Transporter：`Unit_BMP1P`、`Unit_BTR_ZD_Skrezhet`、`Unit_FV603_Saracen`、`Unit_Ka_29TB`、`Unit_MD_Jupiter`、`Unit_MI_24D`、`Unit_Type_89_JAP`。

### 2.4 `SuperTransporter` — 只有 2 条的「超级运输」

| 限制 id | Descriptor | NbUnitByLevel | Transporter | SuperTransporter | 所属 deck |
|---:|---|---|---|---|---|
| #119310 | `Unit_Morskaya_Pehota` | `[0,0,18,0,0]` | `Unit_MTLB` | `#20290 Unit_Type_068_Yuqing` | 119301、119314（Jyske Division） |
| #121466 | `Unit_ATGM_Dragon` | `[5,0,10,2,1]` | `Unit_FV603_Saracen` | `#20290 Unit_Type_068_Yuqing` | 121447（Start NATO Deck） |

- 两条都有 `Transporter` **和** `SuperTransporter`；唯一目标 `#20290 Unit_Type_068_Yuqing`（1 个）。
- 同 deck 121447 的 `#121465 Unit_M1_Abrams [5,0,10,2,1]` 把 Yuqing 当普通 `Transporter`（没有 SuperTransporter）——说明两个槽不同。
- 推测是第二层载运（super transport：载运输的那一层，如登陆艇/登陆舰），类比 `TShowRoomNdfDeckPack.OptionalSuperTransport`、`TShowRoomDeckSerializer.MaxNbSuperTransports=16`；**未实测**（LIM-T5）。

## 3. 3881 行的分布与结构

### 3.1 属性组合

- 2 个属性：2,818 行（`Descriptor` + `NbUnitByLevel`）。
- 3 个属性：1,061 行（+`Transporter`）。
- 4 个属性：2 行（+`Transporter` + `SuperTransporter`）。
- 全部 top=False；0 个 `ClassNameForDebug`；全库没有其它类引用本类，只有 `TWargameNationDeck.UnitLimitations`。

### 3.2 异常行（原版 8 条要单列）

| id | Descriptor | NbUnitByLevel | 额外 | deck | 异常 |
|---:|---|---|---|---|---|
| #116858 | `Unit_Type_56_CHI` | `[0,0,8,0]` | — | 116856 | 长度 4 |
| #117788 | `Unit_NK_Riflemen` | `[0,24,0,0]` | T=`Unit_VTT_323_NK` | 117785 | 长度 4 |
| #117202 | `Unit_CMD_Type_82_CCV_JAP` | `[0,0,0,0,0]` | — | 117200 | 全 0 |
| #118202 | `Building_FOB_RFA` | `[0,0,0,0,0]` | — | 118200 | 全 0；目标是 TUniteDescriptor |
| #121468 | `Unit_PZRK_Strela_2` | `[999,999,999,999,999]` | T=`Unit_BMP1` | 121467 | 全 999（Start Pact Deck） |
| #121448 | `Unit_ATGM_Dragon` | `[5,0,10,2,1]` | T=`Unit_CH47_Chinook` | 121447 | 4 槽非零 |
| #121450 | `Unit_PZRK_Strela_2` | `[1,5,6,5,0]` | T=`Unit_CH47_Chinook` | 121447 | 4 槽非零 |
| #121454 | `Unit_M3_Bradley` | `[5,5,5,5,5]` | — | 121447 | 5 槽全非零 |

> 非零槽数 ≥4 的 6 行全部在 `Start NATO Deck` / `Start Pact Deck`（121447 / 121467），看起来不像普通战役战斗群的填法。`#121465 Unit_M1_Abrams`（T=Yuqing）也是 4 槽非零、#121466 亦同。

### 3.3 结构与共享

- ID 范围 115,243–121,470，全部为内部对象（非顶层导出）。按 id 连续性切成 **854 段**：783 段（3,736 对象）的「公共引用者∩」恰 1 个 deck；71 段（145 对象）的公共引用者 >1（成段被多个 deck 共享）。336 个 deck 的整张 `UnitLimitations` 的 id 连续 → 新行通常是随 deck 整块生成的。
- **共享（对象级复用）：** 2,729 行（70.3%）只被 1 个 deck 引用；**1,152 行（29.68%）被 ≥2 个 deck 引用**。

| 入度 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 19 | 20 | 25 | 26 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 行数 | 2729 | 645 | 239 | 114 | 44 | 31 | 22 | 10 | 7 | 7 | 7 | 3 | 7 | 1 | 2 | 4 | 3 | 2 | 2 | 1 | 1 |

- 最高共享：`#117160 Building_FOB_JAP [2,0,0,0,0]` 26 个 deck；`#115262 Building_FOB_Varsovie [4,0,0,0,0]` 25；`#117578 Building_FOB_NK [2,0,0,0,0]` 20；`#117830 Unit_UAZ_469_NK [0,0,2,0,0]` 20；`#115350 FOB_Varsovie` 19；`#115775 FOB_SWE` 19；`#115463 Unit_Ural_4320` 17；`#117813 CMD_UAZ_469_NK` 17；`#117820 PT_76_NK` 17。
- **无内容重复**：3,881 行的 `(Descriptor, NbUnitByLevel, Transporter, SuperTransporter)` 签名互不相同（0 组重复）。共享仅仅是同一对象被多个 deck 引用。

### 3.4 持有它的 934 个 `TWargameNationDeck`

`TWargameNationDeck` 共 936 个；934 个有 `UnitLimitations`（2 个没有：`#116924 Jyske Division`、`#118625 75. Gds Tank Rgt.`）。列表长 1–65，均值 6.91，总 6,457；长度众数 1（162 个）。

| 类别 | deck 数 | 说明 |
|---|---:|---|
| 有 `BGTitleToken` 的战役战斗群 | 912 | 如 `5th CMBG`、`22. Special Airborne Rgt.`、`Jyske Division` |
| 无标题但有 `UnitLimitations` | 9 | ids 115349、115435、115460、115482、115494、115499、115505、115511、115516；部分含 `Unit_BRDM2U_Tuto` 等教学单位 |
| `TitleToken` 的挑战/教程/起始牌组 | 8 | `Challenge 01`（121332）、`Tuto 1–5`（121342/121343/121346/121349/121352）、`Start NATO Deck`（121447）、`Start Pact Deck`（121467） |
| `TitleToken` + `EndOfMissionRules` 的 mission 牌组 | 5 | 121357、121368、121383、121403、121435（TitleToken 哈希 419808747316056214…） |

> 912+9+8+5 = 934；另有 2 个有 `BGTitleToken` 但无 `UnitLimitations`（116924、118625）→ 合计 `BGTitleToken` 914、`TitleToken` 13、`EndOfMissionRules` 5。  
> **`BGTitleToken` 去重后只有 54 个文本**：`Jyske Division` 801、`75. Gds Tank Rgt.` 41、`1,/101st Air Assault` 18、`199th Light Brigade` 4，其余 1 个 → 不能当唯一 ID。  
> `TWargameDecks #121471`：`DefaultDeckByNation {0→121447 Start NATO Deck, 1→121467 Start Pact Deck}`；`DecksByMission` 12 条→11 个不同 deck（121332 出现两次）。全库仅有 14 条指向 `TWargameNationDeck` 的入边。

单个战斗群 `NbUnitByLevel` 总和（编制总数）：均值 66.4、中位 39、最大 5,007（含 999 行）；把 999 行按 0 后均值 61.1、中位 39、最大 458、最小 2。

## 4. 引用关系

### 4.1 出边 → 单位（4,946 条）

| 字段 | 目标类 | 条数 | 不同目标 |
|---|---|---:|---:|
| Descriptor | TUniteAuSolDescriptor | 3,825 | 1,008 |
| Descriptor | TUniteDescriptor（FOB） | 56 | 15 |
| Transporter | TUniteAuSolDescriptor | 1,063 | 130 |
| SuperTransporter | TUniteAuSolDescriptor | 2 | 1 |

- `Descriptor` 只指 AuSol 单位与 FOB（15 个 `Building_FOB_*`）；没有 Company_* 或模块对象。
- 7 个单位同时是 Descriptor 与 Transporter 目标（见 §2.3）。
- 无其它出边。

### 4.2 入边 ← `TWargameNationDeck.UnitLimitations`（唯一来源，6,457 条）

- 934 个 deck，全部 3,881 行至少 1 条入边；没有孤儿对象。
- **全库 126,019 个对象全部属性递归扫描**：只有 `TWargameNationDeck.UnitLimitations` 一个 (类, 属性) 对命中。`TAllUnits`、`TShowRoomDeckSerializer`、`TShowRoomNdfDeckPack`、各模块类、公司类都 **不** 引用它。
- 每 deck 1–65 行、均值 6.91。列表是普通 `List`（对象引用；没有键）。
- 共享/入度见 §3.3。全库 `UnitLimitations` 列表长度分布（压缩）：1:162、2:101、3:100、4:90、5:65、6:51、7:42、8:46、9:35、10:32、11:33、12:29、13:30、14:12、15:17、16:10、17:7、18:11、19:8、20:7、21:7、22:7、23:4、24:4、25:3、26:4、27:7、28:4、29:2、32:2、56:1、65:1。

### 4.3 反查与对照（不是本类）

| 你以为是 | 实际类 / 字段 |
|---|---|
| 联机卡组最多带几张卡 | `TUniteAuSolDescriptor.MaxPacks`（T-34 = 2） |
| 每张卡各老兵等级能部署多少 | `TUniteAuSolDescriptor.MaxDeployableAmount`（T-34 `[0,24,18,0,0]`） |
| 某单位能坐哪些运输 | `TTransportableModuleDescriptor.TransportListAvailableForSpawn`（281/290 模块有，932 条） |
| 预置联机卡包含运输 | `TShowRoomNdfDeckPack.OptionalTransport`（28）/ `OptionalSuperTransport`（2） |
| 牌组按年代/国家/特化约束 | `TDeckConstraints`（672） |
| 联机卡组名单 | `TAllUnits.PlayableUnits`、`TShowRoomDeckSerializer.OtanUnitIds/PactUnitIds` |

## 5. T-34 的条目 / 值

**T-34 没有 `TLimitationPerUnit` 条目（0 条）。**

- 三个变体 `#19913 Unit_T34B`、`#19914 Unit_T34_85M`、`#19915 Unit_T34_85M1` 在全部 3,881 行的 `Descriptor`、`Transporter`、`SuperTransporter` 三个字段里 **0 命中**。
- 因此 T-34 不在任何战役战斗群（`TWargameNationDeck`）的 `UnitLimitations` 编成里。它的人口完全由常规牌组字段决定：`MaxPacks=2`、`MaxDeployableAmount=[0,24,18,0,0]`、`ProductionPrice=[15,15,15,15,15]`、`ProductionYear=1969`、`Factory=9`、`ShowInMenu=[T,T,T,T,T]`（30/35 属性）。
- 对照：`Unit_T80 #19974` 被 3 个战斗群收录：`#115521 [32,0,0,0,0]`（deck 115516）、`#118838 [0,0,0,8,0]`（deck 118836 Jyske Division）、`#119169 [0,0,16,0,0]`（deck 119165 Jyske Division）。
- 结论：想在 Army General 用 T-34 → 只能新建行/改一行的 `Descriptor` 再挂到目标 deck 的 `UnitLimitations`（LIM-T8）；改 `MaxPacks` 只会影响遭遇战/联机卡组。

## 6. 怎么用 / 怎么改（对象页 / 工具视角）

`TLimitationPerUnit` 不是单位模块；对它的操作要从 **反方向的 `TWargameNationDeck.UnitLimitations`** 进入（本库 `/unit` 对象页目前没有它的直达链接，这是可以补的一个入口：单位页 → 「作为战役战斗群限额（N）」→ 各 deck 的 limit 行）。

1. **判定目标。** 联机/遭遇战卡组上限 → 改 `TUniteAuSolDescriptor.MaxPacks` / `MaxDeployableAmount`；战役战斗群编成 → 本类。
2. **找战斗群。** `TWargameNationDeck` 无 `ClassNameForDebug`。用 `BGTitleToken` 的 .dic 文本（`5th CMBG`、`Jyske Division`）或 `TWargameDecks.DefaultDeckByNation/DecksByMission`，或在 BGM 里选「战役 → 战斗群」。`BGTitleToken` 重名很多（§3.4），不要拿文本当 id。
3. **读一行。** `deck.UnitLimitations[i]` → `Descriptor`（单位）、`NbUnitByLevel`（`[Rookie,Trained,Hardened,Veteran,Elite]` 的个数）、可选 `Transporter` / `SuperTransporter`。
4. **改数量。** 直接改 `NbUnitByLevel` 的对应槽；0=该等级没有。例：把 `#115252 Unit_can_M125_A1` 的 `[0,12,0,0,0]` → `[0,0,2,0,0]` 变 2 个 Hardened。量级参考：常见 4/8/12/24；原版除 999 行外最大 200。
5. **换/加单位。** 先查该行入度：共享行先 **clone**（`core/deep_clone.py` 或 /unit 的 clone 通道）；把 clone 的 `Descriptor` 改成目标 `TUniteAuSolDescriptor`；把引用追加到目标 deck 的 `UnitLimitations`。若是步兵，给 `Transporter` 指一辆 AuSol 运输车（社区说必需）。
6. **新克隆单位。** 复制原版单位后，原版的 `TLimitationPerUnit` 行仍指原版：要么把 donor 的行 `Descriptor` 改指 clone（只改单 deck 时先 clone 行），要么给 clone 新建行。若原版单位本来就 0 行（如 T-34），只能新建。
7. **保存/验证。** 社区指南：「Do not forget to save once done and test the changes by launching the game to see if it crashes or not.」本库由 lead 的统一测试通道执行（tests 全部 `not_run`，本子 Agent 未启动游戏）。

## 7. 坑（17 条摘要；完整 18 条见 JSON `pitfalls`）

1. **名字陷阱**：它不是卡组上限（`MaxPacks`），也不是每卡可部署数（`MaxDeployableAmount`）。
2. **共享**：1,152/3,881 行被 2–26 个 deck 引用；就地改会同时改所有战斗群，先 clone。
3. **没有名字**：无 `ClassNameForDebug` / `_ShortDatabaseName`，全 top=False；只导顶层对象的流程会漏掉整个类。
4. **长度不齐**：两行长度 4（`#116858`、`#117788`）；两行全 0；一行全 999。别按 5 项定长硬读。
5. **Transporter 不在白名单**：578/1,063 条不在目标的 `TransportListAvailableForSpawn` 里；别用白名单判数据好坏。
6. **同单位多行**：每 deck 同 Descriptor 最多 3 行、32 组同数量不同运输；只改一行不代表整个单位。
7. **可选引用缺省=无运输**：不要填空引用；删属性本身。
8. **`SuperTransporter` 仅 2 条**：都是 Yuqing；同 deck 121465 把 Yuqing 当普通 Transporter——两个槽不是一回事。
9. **FOB 也在本类**：56 条指向 `TUniteDescriptor` 的 15 个 `Building_FOB_*`；只处理 AuSol 的脚本会漏。
10. **T-34 无行**：以为「每单位都有 limit 行」会踩空；想让它进战役得新建行。
11. **换 Descriptor 别忘 Transporter**：旧运输可能不匹配（原版本来就有越界）。
12. **克隆单位不补表**：clone 不出现在任何战斗群（旧 UNIT_PROPERTY_RESEARCH 说过）。
13. **别乱删行**：社区提醒保存后启动游戏确认是否崩溃；先备份。
14. **别混相邻机制**：`TDeckConstraints`、`TShowRoomNdfDeckPack.OptionalTransport/OptionalSuperTransport` 都不同。
15. **`BGTitleToken` 不唯一**：去重 54 个，`Jyske Division` 801 个。
16. **不是每个 TWargameNationDeck 都有限制表**：2 个没有（116924、118625），9 个没有 BGTitleToken 却有。
17. **999/0/4 项都是孤例**；不要拿它们当语义范本。

## 8. 实验规格（tests，全部 `not_run`，由 lead 的统一测试通道执行）

| id | 要验证什么 | 关键操作 | 状态 |
|---|---|---|---|
| LIM-T1 | 5 槽 ↔ Rookie…Elite | 115252 五臂 `[12,0,0,0,0]`…`[0,0,0,0,12]`；BGM/战场看等级与数量 | not_run |
| LIM-T2 | 数量=上限/初始/补充池 | 115252 → `[0,0,2,0,0]`；初始量、补给、超 2 是否可能；全 0 组 | not_run |
| LIM-T3 | 只影响战役、不影响常规牌组 | 改 Start NATO Deck 的 M1/F-117 行；联机卡组编辑器 vs Army General 对照 | not_run |
| LIM-T4 | Transporter vs 运输白名单 | `#115250 can_Blowpipe`（T=M35 Truck 不在白名单）→ 白名单内 CH118 / 白名单外 T80；看能否部署 | not_run |
| LIM-T5 | SuperTransporter 作用 | 121466 / 119310 的 ST 删/换 LCM8/T↔ST 互换；看第二层搭载 | not_run |
| LIM-T6 | 异常值 999 / 0 / 4 项 | 121468→`[1,0,0,0,0]`；117202、118202→`[4,0,0,0,0]`；116858、117788 补第 5 项对照 | not_run |
| LIM-T7 | 共享行波及面 & clone | 117160（26 deck）就地改 `[8,0,0,0,0]`；再 clone 只改一个 deck | not_run |
| LIM-T8 | 给无条目的 T-34 加行 / 删行 | 115242 追加 T-34-85M `[0,0,4,0,0]`；另删 115252 的引用看有无/无限 | not_run |
| LIM-T9 | 克隆单位后重指 Descriptor | Unit_T80 的 3 行（115521/118838/119169）改指 clone，单改 vs 全改 | not_run |
| LIM-T10 | 生效时机 + 追加流程 | 旧存档/新战役/只重开游戏；community 手动新增一行（BGM 是否显示） | not_run |

## 9. 开放问题（13 条摘要；完整 14 条见 JSON `open_questions`）

1. **数量语义**：编制上限、初始数还是补充池？损失后补充怎么消耗它？部署会让数量下降吗？
2. **等级顺序**：槽 0=Rookie 有社区直证；1–4 按 `MaxDeployableAmount` 同序推断。`TShowRoomNdfDeckPack.ExperienceLevel` 用 1–4 而 `MaxExperienceLevel=5`，编号可能 1-based。
3. **全 0 / 4 项 / 999 行** 的来历与引擎行为（LIM-T6）。
4. **为何 1,933 个非零槽的 `MaxDeployableAmount[i]` 为 0**：两套「等级」是否同概念？
5. **Transporter 的运行时**：强制以该载具出现吗？每 transport 计数还是合计？受白名单约束吗（578/1,063 越界）？
6. **SuperTransporter** 的作用、为何只有 2 条、为何 121465 把 Yuqing 当普通 Transporter。
7. **同名 battlegroup / 9 个无标题 / 2 个无 UnitLimitations** 的 deck 到底是什么；用什么键区分。
8. **未覆盖单位**（如 T-34）在 Army General 是「不可用」还是另有机制；未列是否=不限。
9. **`TLimitationPerUnit` 是不是 Army General 编成的唯一来源**；战役脚本/存档（ndfscripting）是否还有一份。
10. 旧帖的 **`TransportLimitationsByUnits`**（当前 build 已不存在）曾经是什么。
11. 56 条 **FOB 行** 在 Army General 里如何被消费（与 23 个 FOB 名单、TAllUnits 的关系）。
12. **保存/生效边界**：已有战役存档是否已固化编成；改 NDF 后要不要新开战役。
13. **多等级混合行** 的设定来源；游戏内升级/老兵等级变化是否影响 `NbUnitByLevel`。

## 10. 证据（要点；全 16 条见 JSON `evidence`）

- 回库：class id 326，3,881 对象，id 115,243–121,470；top=False；0 个 `ClassNameForDebug`；4 属性（1807–1810）。与 `schema_reference` 的 `objects=3881 / 4 props` 一致。
- 出边 4,946；入边 6,457 / 934 deck（唯一来源 `TWargameNationDeck.UnitLimitations`）；1,152 行共享（最高 26）；目标 1,023（1,008 AuSol + 15 FOB）。
- `NbUnitByLevel`：19,403 int / 15,271 零 / 4,132 非零 / 和 43,742 / 236 元组 / 3,663 行单槽非零 / 值域 0–999（除 999 行最大 200）；各槽非零 946/1,143/1,420/500/123。
- 异常：`#116858 [0,0,8,0]`、`#117788 [0,24,0,0]`、`#117202 [0×5]`、`#118202 [0×5]`、`#121468 [999×5]`。
- Transporter：1,063 → 130 个不同运输；485 在白名单 / 578 不在；32 组同 Descriptor+同数量不同运输；同 deck 同 Descriptor 最多 3 行。
- SuperTransporter 2 条 → `#20290 Unit_Type_068_Yuqing`（#119310、#121466）。
- T-34 三变体 0 条；对照 T-80 3 条（115521、118838、119169）。
- `TWargameDecks #121471`：DefaultDeckByNation {0→121447, 1→121467}；DecksByMission 12 条→11 deck。
- 旧实验：BIGMEK 轮 5 改 15 个 `TLimitationPerUnit.Descriptor` → 战斗卡组 M35 不变（「限制而不是卡组组成」）；旧 UNIT_PROPERTY_RESEARCH：T-80 被 3 个限制引用、克隆缺 3 条；旧计数 1146/4846 与本次 1,023/2,204 不同（口径/版本），以本次为准。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → TLimitationPerUnit；`data/ndf/everything.ndfbin`（全量只读重算）。
- 深档互证：`docs/modules/deep/TUniteAuSolDescriptor.json/.md`（入边 3,825+1,063+2；1,008 AuSol；最多 30 条）、`TUniteDescriptor.json/.md`（56→15 FOB）、`TTransportableModuleDescriptor.md/.json`（TransportListAvailableForSpawn、SuperTransporter→Yuqing、OptionalSuperTransport 2）。
- `docs/UNIT_SCHEMA.md`、`docs/UNIT_AUTHORING_GUIDE.md`、`docs/NDF_DATA_GRAMMAR.md` §4.1/§4.8、`docs/SCRIPTING.md` L102（BattleGroupName 与 TWargameNationDeck 同名）；旧 `00-overview.md` / `05-identity-logic.md` grep Limitation 0 命中（未覆盖本类）。
- Toolkit：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md`（MaxPacks / MaxDeployableAmount 的 Rookie…Elite 五档 / ShowInMenu）。
- rd_mod：`development/docs/DATA_MODEL.md` L54、L328；`development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L1326–1348；`.../XJU9_FPV_Visual_CHI.unit.wsd` L7–13（@membership）。
- 旧档：`archive/shelved/docs/UNIT_PROPERTY_RESEARCH.md` L13/70–76/99/194；`UNIT_PROPERTY_SCHEMA.md` L582–589；`archive/shelved/docs/archive/BIGMEK_PLAN_rounds1-24.md` L796–800/844–871。
- 社区（本轮搜索/抓取）：
  - [Modding guide wargame red dragon](https://docs.google.com/document/u/0/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic)（Google Docs；只拿到搜索摘要，全文 fetch 超时）——「Adding new unit options for campaign use (TLimitationsPerUint)」；「Here I add 20 rookie units … available in the BGM」；infantry→Transporter。
  - [SomethingAwful WGRD 帖 p158](https://forums.somethingawful.com/showthread.php?threadid=3626494&userid=0&perpage=40&pagenumber=158)（搜索摘要；页面 403）——TWargameNationDeck → Unit Limitations → TLimitationPerUnit → Transporter。
  - [ModDB · Vanilla Campaigns+ page 4](https://www.moddb.com/mods/vanillacampaignsplus/page/4)（已抓取）——BGM 编辑战役战斗群；LimitationPerUnit filter list 的 BTR-D/BMP 不一致。
  - [Airland Dragon · NexusMods](https://www.nexusmods.com/wargamereddragon/mods/1?tab=posts)（摘要）——battlegroups 在 everything > TWargameNationDeck，BGTitleToken 对照 battlegroup.dic。
  - [TK3600 WGRD modding wiki](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（已抓取）——BGM 不能新增/删除 battle group；battlegroup 名字在 ZZ_Win.dat。
  - [ResidentMario/wargame-data README](https://raw.githubusercontent.com/ResidentMario/wargame-data/master/README.md)（已抓取）——Rookie/Trained/Hardened/Veteran/EliteDeployableAmount 五个字段；MaxPacks=最多卡数。
