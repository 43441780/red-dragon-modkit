# TPoolElement · AI 生产池元素（战略 AI 兵种池槽位）

> 状态 **needs_test** · 置信度 **推测**（结构 / 计数 / 引用 / 枚举归属确定；`Price` / `Nb` / `FixedNb` / `Required` 的精确算法、`TPoolModel.PoolType` 的官方语义待测）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，Build 131544）2026-12-21 全量只读重算；**未启动游戏、未改 NDF**。
> 配套 JSON：`data/modules/deep/TPoolElement.json`（6 个字段、335 个实例逐项、70 项枚举全表、84 个池、28 个 T-34 元素、8 条 not_run 实验）。
> EXE：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B，SHA-256 `fe70e785…2ecde`，Build 131544）只读字符串 / capstone 反汇编（§10），未启动。
> 上游/平行深档：`TIAStratModuleDescriptor`（`TypeForPoolSelection` / 70 项枚举 / 池链）、`TEugBWideString`（TPoolModel wrapper）、`TTransportableModuleDescriptor`（运输白名单，和本类的 TTP 不是一回事）。

## 一句话

`TPoolElement` 是战略 AI 宏动作「生产池」的**叶子槽位**：335 个元素各自挂在 84 个 `TPoolModel.ModelList` 下（每元素恰好 1 个父，无孤立），用 `TypePriority`（0 基 `TEnumUnitTypeForPool` 索引，**有序**的兵种偏好）、可选的 `TransportTypePriority`（APC/IFV/TranspHeli 的先后）以及 `Price` / `Nb` / `FixedNb` / `Required` 描述一个**兵种成分**。它**不引用任何具体单位**，也没有字符串；T-34 只通过 `IAStrat` 的 `TypeForPoolSelection=21`（CavTank）与 28 个含 `21` 的元素间接相关。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TPoolElement`（class index **350**；namespace `IAStrat@IA@Eugen`） |
| 实例 | **335** 个，id 120684–121279（**29 处断档**）；**0** 个在 TOPO、0 个 `ClassNameForDebug` |
| 声明属性 | **6** 个，全部覆盖：`Required`、`Price`、`Nb`、`FixedNb`、`TypePriority`、`TransportTypePriority`（prop id 1902–1907） |
| 出边 | **0**：没有 ObjectReference；两个 List 都是 `List<Int32>`（0 基枚举索引，不是对象引用） |
| 直接入边 | **335** 条，全部来自 `TPoolModel.ModelList`；335 个元素各恰好 **1** 个父（无多父、无孤立） |
| 父池 | **84** 个 `TPoolModel`（84/84 都在 TOPO）；ModelList 长度 1–11，见 §6 |
| 二跳入边 | 8 个宏类 `PoolModelList` **249** 条（108 个宏、67 个不同池）+ `TEugBListPBaseClass.Value` **107** 条（62 个 wrapper、78 个不同池）= **356** 条 → 覆盖 **78/84** 个池；**6 个池完全无入边** |
| 三跳 | 152 个 `TSequenceGeneratorDescriptor_Wargame` 的 `GeneratorList` 1,054 条 → 163 个不同宏；108 个带池宏里只有 **86** 个被 generator 引用 |
| 元素可达 | 263/335 个元素的父池被宏用；72 个只在未被宏引用的池里 |
| `TypePriority` | 335/335；长度 1–25；**1,559** 个槽位（去重后 1,555 对）；**62** 个不同索引；119 种 tuple；3 个元素列表内有重复 |
| `TransportTypePriority` | 155/335（180 缺）；429 个槽位；只用 3/41/67；8 种 tuple |
| `Required` / `FixedNb` | True **48** / **91**；二者都 True 24、只 Required 24、只 FixedNb 67、都无 220 |
| `Price` | 335/335；31 个值，5–500，中位 **50**，均值 83.15；291/335 恰等于所列类型某单位的标准价，304/335 落在其 [min,max] 内 |
| `Nb` | 1–8：1:178、2:115、3:9、4:20、5:1、6:8、8:4 |
| 枚举 | `TEnumUnitTypeForPool` #125806，唯一属性 `Values` = **70** 项 TableString（0 基）；IAStrat 用 61 个索引（78 描述符）；本类 `TypePriority` 用 62 个、TTP 用 3 个 |
| T-34 | `Unit_T34_85M` #19914 → selector #21184 → descriptor #34723，`TypeForPoolSelection=21` = `CavTank`；**28** 个元素含 21（22 个宏可达，6 个不在） |
| 共享 | **元素不共享**（每元素 1 父）；**池共享**很常见（120586–120590 各 15 个宏，120565/120566 各 11 个）；同内容元素重复建了 123 份（77 种签名重复，涉及 200 个元素；全 335 个只有 212 种签名） |
| EXE-only 字段 | 运行时注册还含第 7 个 `IgnoredInRating`（Bool，0x19）；**NDF 里没有**（335/335 缺），见 §3.7 |

**最容易记错的数字**：335 是元素、84 是池、249 是宏的 `PoolModelList` 引用、107 是 wrapper 引用、356 是 TPoolModel 的总入边、152 是 sequence generator 个数、1,054 是 `GeneratorList` 引用、163 是它连到的不同宏数；**78/84** 池被覆盖、**6** 个池永远无入边、**86/108** 带池宏被 generator 用到。

## 2. 它做什么（机制 + 证据链）

```text
TSequenceGeneratorDescriptor_Wargame  (152 个, GeneratorList 1,054 条)
   └─ TMacroActionDescriptor_Attack / Capture / Defense / AirStrike / Deploy / Supply / Harass / Reco
        PoolModelList  (8 类共 108 个宏带池, 249 条引用, 67 个不同 TPoolModel, 52 种 tuple)
          └─ TPoolModel   (84 个; 28 个的 PoolType=2 偏海军; 56 个 PoolType 缺)
               ModelList  (84 条列表, 1–11 项, 共 335 条引用 → 335 个不同 TPoolElement)
                 └─ TPoolElement  ← 本类 (335 个, 每元素 1 父; 无出边)
                      TypePriority            List<Int32>  长度 1–25
                      TransportTypePriority   List<Int32>  155 个有, 只用 3/41/67
                      Required / Price / Nb / FixedNb     ← 只有 4 个标量
                         │  int 0..69 = TEnumUnitTypeForPool.Values 的下标
                         ▼
                    TEnumUnitTypeForPool #125806 (Values 70 项)
                         ▲  同一个 0 基索引
                    TIAStratModuleDescriptor.TypeForPoolSelection (78 个描述符, 61 个索引)
                         ▲
                    Unit_* / Company_* 的 Modules['IAStratModule'] → TModuleSelector → Default
```

**读法。** `TPoolElement` 是给宏动作备料用的「兵种成分表」。它不指向某个 unit，而是用 `TypePriority` 写一串 **兵种类型索引**（例如 `[50,52,51,21,66,1,38,18,17,65,4,5,40,45,35,43,25,54,61,49,68,47,29]`），按先后给出偏好的兵种（这里是 MBT_leger、MBT_moyen、MBT_lourd、CavTank、TankDestr、ADATSveh、Flamethr…）。`TypePriority` 的整数、`TypeForPoolSelection` 的整数和 `TEnumUnitTypeForPool.Values` 的条目**同值同域**：78 个 `TypeForPoolSelection` 全部落在 0..69，`TPoolElement.TypePriority` 取 1..68 的 62 个值，`TransportTypePriority` 只取 3/41/67（APC/IFV/TranspHeli）——这三处只有这一套词表可对上，是数据层硬证据，不是猜的。`TIAStratModuleDescriptor` 深档已把单位侧（2,204 个 `Unit_*`、2,227 个 `Company_*`、23 个 FOB）与这条池链写全。

**元素里有哪些“旋钮”。** 每个元素恰好 6 个 NDF 属性（另有 1 个 EXE-only）：`Required`（是否必选）、`Price`（单件价格档）、`Nb`（件数）、`FixedNb`（是否固定件数）、`TypePriority`（兵种优先顺序）、`TransportTypePriority`（运输工具优先顺序）。它们全是数值/Bool/整数型 List，**没有字符串、没有对象引用**，所以这是个纯数据槽位。`Required` 的例子：Capture #120563 的 #120684 号令槽 `[14,12,24,23,46]`（ArmTk/ArmCmd/Command/ComaHeli/InfCmd），`Price=200, Nb=1, FixedNb=True, Required=True, TTP=[41,3,67]`；`Supply` 池 #120567 的 #120705 `[62,13]=Supply,ArmSupply`，`Price=20, Nb=2, Required=True`；旗舰/Recon/AirStrike 也有必选项。`Price` 的例子：Attack 主池 #120565 的 6 个元素依次 25/120/50/60/40/5，像“8 个 25 档合成兵、1 个 120 档重坦、2 个 50 档反坦克、2 个 60 档火炮、2 个 40 档防空、1 个 5 档侦察”的编组模板（推断，名字+数据共振，无函数级证据）。

**引擎何时/如何用它（推断）。** 结合字段名与用值：宏动作决定要生成一支编组时，按 `PoolModelList` 里的池 → 池的 `ModelList` 每一项 → 在 AI 的 deck 里按 `TypePriority` 的次序找对应 `TypeForPoolSelection` 的兵种类型，用 `Price` 作为价格档（单件）、`Nb` 作为件数、`Required`/`FixedNb` 作为必须/精确约束，需要运输时按 `TransportTypePriority` 选 APC/IFV/TranspHeli。数据侧的旁证：`Price` 与所辖类型单位的标准价 `ProductionPrice[0]` 高度重合（291/335 精确命中、304/335 在区间内），且 Capture 的 `CaptureMinPoolValue`（40/100/200/500）都不高于该宏池的 `Σ Price×Nb`（例：120521 的池 120661 三个元素 Price×Nb 合计正好 100 = `CaptureMinPoolValue=100`）。**没有**函数级跟踪、没有游戏内实测；所以“确切算法”仍在 `open_questions`。

**池的分域。** `TPoolModel.PoolType` 只出现缺省（56 池 / 244 元素）和 **2**（28 池 / 91 元素）。PoolType=2 的池的 `TypePriority` 并集几乎是海军：FlagShip 32、EscortBoat 28、EscortBoat_AA 27、EscortBoat_CWIS 23、EscortBoat_antiship 17、CostalSupport 15、FlagShip_light 8、CostalSupport_artillerie 8、AntishipHelicopter 7、NavalSupply 4（另夹 ATG_AAhe 4、GUN_AAsh 4、GUN_ship 1、Supply 1）。像“海军池”，但**不是纯海军**，值 2 的官方枚举名未证。别把它和 `TMacroActionDescriptor_*.PoolType` 混了：后者是另一字段（1、11–13、31–34、61、81–82，带池宏里这个字段全缺，另有 39 个**不带池**宏写了 1/11…/82 之类）。PoolType=None 的池也能含 GUN_ship（27 次）。

**更上层的连接（只读核算，供定位改动）。** 152 个 `TSequenceGeneratorDescriptor_Wargame` 的 `GeneratorList` 共 1,054 条 → 163 个不同宏（Capture 42、Attack 35、Defense 20、AirStrike 19、Test 14、Wait 13、Deploy 10、Supply 6、Reco 4；**没有 Harass**）。108 个带池宏里 **86** 个被 generator 引用（527 条），22 个没有（§6）。`TEugBListPBaseClass` 还有 62 个**无入边、顶层**的 wrapper，`Value` 107 条指向 78 个不同池（含全部 52 种宏 tuple + 8 种额外 tuple）；它像另一份静态池表，谁读它未知。

## 3. 六个 NDF 声明属性（+ 1 个 EXE-only）

| 属性 | 类型 | 填充 | 实测 | 含义（字段名 + 分布推断） | 改法 / 坑 |
|---|---|---:|---|---|---|
| `Required` | Bool | 48/335（14.3%） | 只有 True；缺 287 | 该槽位是否必须满足（必选成分） | 要强制出现才设 True；缺省应删字段；与 FixedNb 不同义 |
| `Price` | Int32 | 335/335 | 5..500，中位 50，31 值 | 单件价格档 / 预算，与 `ProductionPrice[0]` 同量纲；非硬上限 | 5 的倍数；先看所辖类型的单位价；不是军费 |
| `Nb` | Int32 | 335/335 | 1..8；1:178、2:115 | 该槽位要买的件数 / 填充数 | 小改后看池值与 AI 购买数（TPE-T3） |
| `FixedNb` | Bool | 91/335（27.2%） | 只有 True；缺 244 | 数量是否固定（推测“恰好 Nb”） | 与 Required 交互未测；别写显式 False |
| `TypePriority` | `List<Int32>` | 335/335 | 1–25 项，1,559 槽位，62 个索引 | 有序兵种类型优先表（0 基 `TEnumUnitTypeForPool` 索引） | 只能 0..69；按 donor 抄；首位优先；共享池改动会扩散 |
| `TransportTypePriority` | `List<Int32>` | 155/335（46.3%） | 1–3 项，429 槽位，只 3/41/67 | 运输工具类型的优先表（APC/IFV/TranspHeli） | 只填 3/41/67；不写=不指定；不是货物类型 |

### 3.1 `Required`（Bool，48/335）

- **分布**：True 48、未写 287；**没有**显式 False（原版 Bool 只在 True 时序列化）。=> 读取时把“缺”当缺省（推测 false）。
- **和 FixedNb 的交叉**：二者都 True **24**；只 Required **24**；只 FixedNb **67**；都无 **220**。名字相近但不是同义词。
- **典型对象**：Capture 的令槽（#120684, #120708, #120716, #120768, #120786, #120795, #120806, #120812, #120823, #120831, #120877, #120893, #120921, #121213, #121220, #121226 等）：`[ArmTk, ArmCmd, Command, ComaHeli, InfCmd]`，Price 100–200、Nb 1、多带 FixedNb；`Supply` 池 #120705/#120798/#120977/#121252 的 `[Supply,ArmSupply]` 20×2；Reco 的侦察槽；AirStrike（#120914 115×1、#120965 140×2）；Attack/Defense 的合成槽（#120723 60×3、#120737 120×2、#120838 60×3 等）。
- **推断**：必选，不能因预算/余量跳过；是否“至少 1 个”未测。改它可能让 AI 在不划算时也强买该成分。

### 3.2 `Price`（Int32，335/335）

- **分布**：31 个值，5..500，中位 **50**，均值 **83.15**；众数 50×46、40×41、75×31、20×30、100×22、60×21、120×17、200×14。
- **与单位价的关系**（本轮只读比对）：把 2,202 个有 `ProductionPrice` 的 `TUniteAuSolDescriptor` 按 `TypeForPoolSelection` 分组，取 `ProductionPrice[0]`（5 元组首项；T-34 的 `[15,15,15,15,15]`）。335 个元素：**291** 个 Price 恰等于所列类型某单位的标准价；**304** 个落在所列类型的 [min,max] 内；**21** 个高于 max；**7** 个低于 min（#120697、#120775、#120820、#120825、#120893、#120963、#121238）。→ 同量纲，但**不是硬上限**。
- **典型**：重坦 120 / 旗舰 500、EscortBoat 200、AA 75、侦察 5、步兵合成 25–60。注意 #120692 的 Price=25 但包含 MBT_lourd 等昂贵类型——说明 Price 不是“所有可列类型的价格下限”，更像预算档/目标档（可能只影响最终选哪个单位）。
- **改法**：按 5 的整数倍改；先把所辖类型的单位标准价分布列出来（例如 MBT_lourd 85..180、FlagShip 120..500、Inf 10..30、CavTank 10..55）。调低/调高预期收紧/放宽档位，但可能只是权重。与 EXE 字符串 `RatioMargeForUnitSelectionInPool`（“池内单位选择的 margin 比率”）的关系未知。

### 3.3 `Nb`（Int32，335/335）

- **分布**：1:178、2:115、3:9、4:20、5:1、6:8、8:4（1–2 占 87.5%）。典型大值：#120692 `Nb=8`、#120731 `Nb=6`、#120969 `Nb=5`。
- **推断**：槽位要买的件数。若 `FixedNb=True`，可能是“必须恰好”；否则可能是“最多”。TPE-T3 改 2/4/16 对比。

### 3.4 `FixedNb`（Bool，91/335）

- **分布**：True 91，未写 244。**True 的 Nb**：1×74、2×15、3×2 ⇒ 只用在低件数（集中在高单价特化槽：旗舰 500、AA 75、侦察 5、反坦克 2 等）。
- **典型**：#120697（侦察，Price 5，Nb 1，FixedNb=True，TTP [67,3,41]）；#120698（FlagShip/EscortBoat，500，Nb 1，Fixed）；#120701（AA/CWIS 75，Nb 1，Fixed）。
- **推断**：数量不随预算缩放/“恰好 Nb”。与 `Required` 联合出现 24 次（多为令槽/旗舰）；单 Fixed 67 次多为专精槽。

### 3.5 `TypePriority`（`List<Int32>`，335/335）

- 长度 1–25 的分布：1:46、2:68、3:65、4:18、5:37、6:38、7:16、8:3、9:7、10:17、11:8、13:1、15:1、17:4、23:3、25:3。**1,559** 个槽位 / 去重后 **1,555** 个 (元素, 索引) 对；**62** 个不同索引；**119** 种 tuple（说明有很多重复内容）。
- **重复项**（原版瑕疵，别照抄）：#120770 的列表重复 35 与 49；#121204、#121264 都重复 66（列表 `[66,21,66,38,17,65]`）。
- **最高频索引**：ATG_AAhe 69、LightInf 60、SpecOp 56、InfAT 55、ElInfRec 54、FIST 53、InfReco 53、Support 48、TankDestr 45、Inf 43、GUN_AAsh 42、InfAA 41。完整 70 项见 §4。
- **首项最多的类型**：Inf 30、Aavehicl 19、RECOheli 19、EscortBoat_CWIS 18、MBT_lourd 16、EscortBoat 15、InfAA 14、FlagShip 12……（同一个类型可同时出现在不同 tuple 的不同位置）。
- **读法示例**：Attack 主池 #120565 的 #120692（23 项）＝兵种从轻/中/重坦、CavTank、TankDestr 开始，再接防空/支援/火炮/步兵/侦察；#120590 的 #120753 把 **21 CavTank 排第 1**（9 项）。
- **改法**：0 基整数；顺序按同兵种 donor；`TypePriority` 只认索引，不认名字。把 `21` 提前/加入目标池，会让该池更偏好 CavTank 类（T-34 等 26 个单位）；删除则会少一个类别。注意“同一池被多个宏共享”的扩散（§8）。

### 3.6 `TransportTypePriority`（`List<Int32>`，155/335）

- **分布**：155 个有、180 个缺；长度 1:15、2:6、3:134；429 个槽位。只用 **3=APC（140 次）、41=IFV（140 次）、67=TranspHeli（149 次）**。8 种 tuple：缺=180、(41,3,67)×90、(3,41,67)×25、(67,3,41)×16、(67)×15、(41,3)×4、(67,41,3)×3、(3,41)×2。
- **谁有 TTP**：155 个带 TTP 元素的 `TypePriority` 里出现最多的兵种是 LightInf 60、ATG_AAhe 58、SpecOp 56、InfAT 55、ElInfRec 54、FIST 53、InfReco 53、Inf 43、InfAA 41、ADATSveh 40、Support 39……（步兵/防空白/特战居多）；180 个缺的则集中在装甲、舰船、飞机、炮兵、防空等。**149/155 带 TTP 的元素的 TypePriority 不含 3/41/67 本身**——佐证 TTP 是“给该槽位的可运输兵选运输工具”的偏好，而不是货物兵种。另有 4 个元素的 TypePriority 含运输类型但没有 TTP（#120737、#120858、#120939、#120969）；反过来 6 个含运输类型且带 TTP 的元素是 #120731、#120736、#120849、#120857、#120933、#120938。
- **典型 tuple**：`(41,3,67)`×90（IFV→APC→直升机）；`(3,41,67)`×25；`(67,3,41)`×16；`(67,)`×15（只要直升机）；`(41,3)`×4；`(67,41,3)`×3；`(3,41)`×2。
- **改法**：只填 3/41/67 的排列。把 `[41,3,67]` 改 `[67,41,3]` 就是“优先直升机运输”（TPE-T5）。缺省语义“不用运输/无偏好”未知。不要与 `TTransportableModuleDescriptor.Categories`（运输白名单）或 `MaxNbTransports`（上限）混。

### 3.7 `IgnoredInRating`（EXE-only，Bool，0x19；NDF 无此属性）

- 在 `WarGame3.exe` 的 `TPoolElement` 属性注册函数（VA `0x10743C0`）里，除 NDF 的 6 个字段外还注册了第 7 个：`IgnoredInRating`（字符串 `0x19f53a8`，字段偏移 `0x19`）。**`everything.ndfbin` 里没有这个字符串/属性，335 个实例也没有**（prop id 1902–1907 只有 6 个）。
- 推断：运行时第 7 个 Bool 字段，**默认 false**（因为没有任何实例写它）；名字直译“评级时忽略”，可能是 AI 池/兵力评分时跳过该槽位，未证。**不要用当前 NDF 编辑器去写它**（没有声明/属性名/属性 id；要写需重建 STRG/PROP 等元数据，本档未试）。

## 4. `TEnumUnitTypeForPool`（#125806）：70 项索引全表

`TEnumUnitTypeForPool` 只有一个对象 #125806、一个属性 `Values`（`List<TableString>`，**70** 项，**0 基**，下标 0..69）。`TPoolElement.TypePriority` / `TransportTypePriority` 与 `TIAStratModuleDescriptor.TypeForPoolSelection` 用的都是这套下标。**下表是本轮全库重算**：`IAStrat 描述符数` = 78 个 `TIAStratModuleDescriptor` 中 `TypeForPoolSelection` 等于该索引的个数；`TypePriority 出现` = 335 个元素的 `TypePriority` 中该索引的出现次数（按槽位计，含列表内重复）；`TransportTypePriority 出现` 同理。

| idx | 名称 | IAStrat 描述符数 | TypePriority 出现 | TransportTypePriority 出现 |
|---:|---|---:|---:|---:|
| 0 | `DEFAULT` | — | — | — |
| 1 | `ADATSveh` | — | 49 | — |
| 2 | `AGM` | 2 | 15 | — |
| 3 | `APC` | 2 | 6 | 140 |
| 4 | `ATGMheli` | 1 | 33 | — |
| 5 | `ATG_AAhe` | 1 | 69 | — |
| 6 | `Aamiss` | 2 | 33 | — |
| 7 | `Aavehicl` | 1 | 33 | — |
| 8 | `AirSup` | 3 | 9 | — |
| 9 | `AntishipAircraft` | 2 | 13 | — |
| 10 | `AntishipHelicopter` | 1 | 9 | — |
| 11 | `AntishipVehicle` | 1 | — | — |
| 12 | `ArmCmd` | 1 | 14 | — |
| 13 | `ArmSupply` | 2 | 5 | — |
| 14 | `ArmTk` | 1 | 14 | — |
| 15 | `ArmoReco` | 1 | 18 | — |
| 16 | `ArtHowit` | 2 | 20 | — |
| 17 | `AtvehRR` | — | 30 | — |
| 18 | `Atvehicl` | — | 19 | — |
| 19 | `Barge` | 1 | — | — |
| 20 | `Bomber` | 1 | 15 | — |
| 21 | `CavTank` | 1 | 28 | — |
| 22 | `Cluster` | — | — | — |
| 23 | `ComaHeli` | 1 | 14 | — |
| 24 | `Command` | 1 | 14 | — |
| 25 | `Commando` | 1 | 38 | — |
| 26 | `CostalSupport` | 1 | 15 | — |
| 27 | `CostalSupport_artillerie` | 1 | 8 | — |
| 28 | `DEPR` | — | — | — |
| 29 | `ElInfRec` | 1 | 54 | — |
| 30 | `ElitInf` | — | 4 | — |
| 31 | `EscortBoat` | 2 | 28 | — |
| 32 | `EscortBoat_AA` | 1 | 27 | — |
| 33 | `EscortBoat_CWIS` | 1 | 23 | — |
| 34 | `EscortBoat_antiship` | 1 | 17 | — |
| 35 | `FIST` | 1 | 53 | — |
| 36 | `FlagShip` | 1 | 32 | — |
| 37 | `FlagShip_light` | 1 | 8 | — |
| 38 | `Flamethr` | 1 | 16 | — |
| 39 | `GUN_AAsh` | 1 | 42 | — |
| 40 | `GUN_ship` | 1 | 28 | — |
| 41 | `IFV` | 1 | 10 | 140 |
| 42 | `InSupSqd` | — | — | — |
| 43 | `Inf` | 1 | 43 | — |
| 44 | `InfAA` | 1 | 41 | — |
| 45 | `InfAT` | 1 | 55 | — |
| 46 | `InfCmd` | 2 | 14 | — |
| 47 | `InfReco` | 1 | 53 | — |
| 48 | `Interceptor` | 1 | 9 | — |
| 49 | `LightInf` | 1 | 60 | — |
| 50 | `MBT_leger` | 1 | 26 | — |
| 51 | `MBT_lourd` | 1 | 28 | — |
| 52 | `MBT_moyen` | 1 | 26 | — |
| 53 | `MLRS` | 3 | 20 | — |
| 54 | `Milice` | 1 | 32 | — |
| 55 | `MortarUni` | 2 | 16 | — |
| 56 | `MultFigh` | 3 | 24 | — |
| 57 | `NavalSupply` | 1 | 4 | — |
| 58 | `RECOheli` | 1 | 22 | — |
| 59 | `Recon` | 1 | 18 | — |
| 60 | `SEAD` | 2 | 15 | — |
| 61 | `SpecOp` | 1 | 56 | — |
| 62 | `Supply` | 2 | 6 | — |
| 63 | `SupplyDep` | 1 | 3 | — |
| 64 | `SupplyHeli` | 1 | 1 | — |
| 65 | `Support` | 1 | 48 | — |
| 66 | `TankDestr` | 1 | 45 | — |
| 67 | `TranspHeli` | 1 | — | 149 |
| 68 | `infEngi` | 1 | 31 | — |
| 69 | `squadAT` | — | — | — |

**口径提醒：**

- `TypePriority` 用了 **62** 个索引，**未用** 8 个：`0 DEFAULT`、`11 AntishipVehicle`、`19 Barge`、`22 Cluster`、`28 DEPR`、`42 InSupSqd`、`67 TranspHeli`、`69 squadAT`。
- `TIAStrat` 78 个描述符用了 **61** 个索引，未用 9 个：`0, 1, 17, 18, 22, 28, 30, 42, 69`。
- 交叉：**1/17/18/30** 只在 `TypePriority` 出现、无描述符（可能是旧兵种/遗留）；**11/19/67** 只在描述符出现、不在 `TypePriority`（67 只在 `TransportTypePriority`）。**不要据此断言它们等价**。
- `TEnumUnitTypeForPool` 是代码 Singleton（RTTI：`TSingleton<TEnumUnitTypeForPool>`），对象图里**没有** ObjectReference 指向它（0 入边）；它是只读词表，别改 `Values`。
- 拼写照原样：`CostalSupport`（少一个 s）、`Aavehicl`、`AntishipHelicopter`、`infEngi`、`squadAT` 等。

## 5. 335 实例的取值分布

### 5.1 Price（31 个值）

| 值 | 个数 | 值 | 个数 | 值 | 个数 |
|---:|---:|---:|---:|---:|---:|
| 5 | 5 | 65 | 3 | 150 | 11 |
| 10 | 3 | 70 | 2 | 155 | 1 |
| 15 | 8 | 75 | 31 | 160 | 1 |
| 20 | 30 | 80 | 10 | 170 | 2 |
| 25 | 14 | 90 | 3 | 175 | 4 |
| 30 | 14 | 100 | 22 | 200 | 14 |
| 35 | 4 | 110 | 3 | 300 | 3 |
| 40 | 41 | 115 | 4 | 450 | 1 |
| 45 | 6 | 120 | 17 | 500 | 9 |
| 50 | 46 | 140 | 1 |  |  |
| 60 | 21 | 145 | 1 |  |  |

其余：`5` 只出现在侦察/补给/小件槽；最高 `500` 出现在 FlagShip 槽（9 个）。

### 5.2 `Nb`、`FixedNb`、`Required`

- `Nb`：1:178、2:115、3:9、4:20、5:1、6:8、8:4。
- `FixedNb` True 时 `Nb` 只 1（74）/2（15）/3（2）；`Required` 与 `FixedNb` 四种组合 24 / 24 / 67 / 220（都 / 只 Required / 只 Fixed / 都无）。
- 3 个 `TypePriority` 有重复的元素见 §3.5；**内容完全相同**：335 个对象只有 **212** 种完整签名（135 种只出现 1 次；77 种重复，涉及 200 个元素，多出来的副本 123 份）。最常重复的 8 种：

| 次数 | Required | Price | Nb | FixedNb | TypePriority | TransportTypePriority |
|---:|---|---:|---:|---|---|---|
| 6 | — | 75 | 1 | T | `33,32` | `—` |
| 5 | T | 200 | 1 | T | `14,12,24,23,46` | `41,3,67` |
| 5 | — | 500 | 1 | T | `36,31` | `—` |
| 5 | — | 50 | 2 | — | `16,55,53` | `—` |
| 4 | T | 20 | 2 | — | `62,13` | `—` |
| 4 | T | 100 | 1 | T | `37,36` | `—` |
| 4 | — | 75 | 1 | T | `32` | `—` |
| 4 | — | 75 | 2 | T | `33,32` | `—` |

### 5.3 `TypePriority` 的重复 tuple（前 10）

| 排名 | TypePriority tuple | 次数 |
|---:|---|---:|
| 1 | `33,32` | 15 |
| 2 | `43,25,54,61,49,35,68,45,47,29` | 12 |
| 3 | `58,59,15,47,29,61` | 10 |
| 4 | `44` | 9 |
| 5 | `9,60,20,56,2` | 9 |
| 6 | `37,36` | 8 |
| 7 | `16,55,53` | 7 |
| 8 | `7,1,44,39,6,5` | 7 |
| 9 | `40,4,5` | 7 |
| 10 | `36` | 7 |

> 119 种 tuple / 335 个元素；相同的 `TypePriority` 往往配合不同的 Price/Nb/TTP 使用，不能只按 tuple 去重。完整 335 项逐字段见 JSON `instances`。

### 5.4 首项（最高优先兵种）Top 10

Inf 30、Aavehicl 19、RECOheli 19、EscortBoat_CWIS 18、MBT_lourd 16、EscortBoat 15、InfAA 14、FlagShip 12、InfAT 11、TankDestr 11

## 6. 84 个 `TPoolModel`、覆盖与共享

- **结构**：84 个 `TPoolModel` 全部是 TOPO 顶层对象；`ModelList` 84/84 有、1–11 项（1:17、2:17、3:13、4:2、5:8、6:9、7:7、8:8、9:1、10:1、11:1），共 **335** 条引用，指向 335 个不同元素；**每个元素恰好 1 个父**，无元素共享、无孤立。`PoolType` 只有 2（**28** 个池 / 91 个元素）或缺失（56 个池 / 244 个元素）。
- **被谁用**：8 个宏类 `PoolModelList` 共 249 条（如下表）+ 62 个 `TEugBListPBaseClass` wrapper 的 107 条 `Value`；合计 **356** 条，覆盖 **78/84** 个池。

| 宏类 | 对象数 | 带 `PoolModelList` | 引用条数 | 不同 TPoolModel |
|---|---:|---:|---:|---:|
| `TMacroActionDescriptor_Attack` | 43 | 29 | 107 | 26 |
| `TMacroActionDescriptor_Capture` | 50 | 33 | 55 | 17 |
| `TMacroActionDescriptor_Defense` | 22 | 12 | 29 | 14 |
| `TMacroActionDescriptor_AirStrike` | 19 | 14 | 20 | 9 |
| `TMacroActionDescriptor_Deploy` | 13 | 10 | 15 | 9 |
| `TMacroActionDescriptor_Supply` | 10 | 6 | 12 | 7 |
| `TMacroActionDescriptor_Reco` | 4 | 3 | 5 | 4 |
| `TMacroActionDescriptor_Harass` | 1 | 1 | 6 | 6 |
| `TMacroActionDescriptor_Wait` | 17 | 0 | 0 | 0 |
| `TMacroActionDescriptor_Test` | 14 | 0 | 0 | 0 |
| **合计** | **193** | **108** | **249** | **67** |

- 249 条引用落在 **67** 个不同池、**52** 种不同 tuple；`PoolModelList` 内无重复、无空列表，长度 1–6。最多复用：`(120586,120587,120588,120589,120590,120591)` → **13** 个宏；`(120565,120566)` → 11；`(120563,120564)`、`(120595,120596)` 各 5；`(120612,)` 4。**改这些共享池的任意元素，等于同时改该 tuple 的所有宏**（最多 15 个宏引用单个池）。
- 池被宏引用的次数直方图：0 宏:17、1 宏:27、2 宏:9、3 宏:10、4 宏:5、5 宏:7、9 宏:1、11 宏:2、13 宏:1、15 宏:5。

**6 个完全无入边的池**：#120967、#121197、#121228、#121256、#121259、#121268。它们在宏和 wrapper 里都找不到（72 个元素只在其中）。另 **11 个池只被 wrapper 包、未被宏用**（wrapper-only）：#121191、#121194、#121208、#121214、#121218、#121222、#121232、#121239、#121248、#121251、#121253；全部 **17 个宏未用的池**（wrapper-only + 完全无入边）：#120967、#121191、#121194、#121197、#121208、#121214、#121218、#121222、#121228、#121232、#121239、#121248、#121251、#121253、#121256、#121259、#121268。**22 个带池宏没有被任何 generator 引用**：#120980、#120981、#120983、#120984、#120985、#120987、#120988、#120989、#120990、#120992、#120993、#120994、#120995、#121099、#121100、#121186、#121187、#121190、#121272、#121273、#121274、#121304。→ 改了“无入边池 / 未被 generator 引用的宏”可能看不到效果，先查可达性。

- **元素可达**：263/335 个元素的父池被至少一个宏使用；72 个不在（列表见 JSON `pool_model_stats.elements_not_macro_reachable`）。
- **TEugB wrapper**：62 个 `TEugBListPBaseClass`（顶层、0 入边）`Value` 共 107 条 → 78 个不同 `TPoolModel`；包含全部 52 种宏 tuple + 8 种额外 tuple（52 种是覆盖子集）。它们是否被谁读、是否只是静态副本，未证。
- **SequenceGenerator**：152 个 `TSequenceGeneratorDescriptor_Wargame`，`GeneratorList` 1,054 条 → 163 个不同宏（Capture 42、Attack 35、Defense 20、AirStrike 19、Test 14、Wait 13、Deploy 10、Supply 6、Reco 4；无 Harass）；带池的 108 宏中 **86** 个被引用（527 条），22 个没有。
- **84 个池的逐项表**见附录 A。

## 7. T-34 链（28 个含 `21` 的 TPoolElement）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor; ProductionPrice=[15,15,15,15,15]; ProductionYear=1969)
  └─ Modules['IAStratModule'] (25 条模块表中第 22 条, 1-based) → TModuleSelector #21184
       ControllerName=IAStratController, InitStage=2, Selection=[#34410], Default=#34723
         └─ TIAStratModuleDescriptor #34723: ComportementIAStrat=3, Fuite_IAStrat=−26.0,
              TypeForPoolSelection = 21  ── 0 基索引 ──▶ TEnumUnitTypeForPool.Values[21] = "CavTank"
                                                    ▲ 同一个词表
TMacroActionDescriptor_Attack #120313.PoolModelList
   → TPoolModel #120565 (主池, PoolType 缺)
        → TPoolElement #120692 (Price 25, Nb 8, TTP [41,3,67])
             TypePriority = [50,52,51,21,66,1,38,18,17,65,4,5,40,45,35,43,25,54,61,49,68,47,29]
                                  ^ 21 = CavTank 在第 4 位 / 共 23 项
```

- **T-34 与 TPoolElement 没有直接对象引用**；它是通过 `TypeForPoolSelection=21` 与 `TypePriority` 中的整数 `21` 相交的。TPoolElement 侧没有任何 unit 名、id 或引用。
- **28 个**元素含 21：其中 **22** 个的父池被宏使用，**6** 个只在未被宏使用的池里（#120969、#120973 → 池 #120967；#121204 → #121197；#121227 → #121222；#121233 → #121232；#121264 → #121259）。后 6 个的 `21` 出现在 `120967/121197/121222/121232/121259` 这些未入宏的池；改它们不会影响现行宏（除非别处读）。
- **T-34 的典型位次**：Attack 主池 #120565 的 #120692 第 **4**/23 位；Capture 主池 #120563 的 #120689 第 **4**/9 位；#120590（15 个 Attack/Defense/Harass 宏用）的 #120753 第 **1**/9 位；#120586–#120590 这 5 个池每个都有 15 个宏用，且都含 21 的元素（同组 #120591 是海军池，13 个宏用）。
- **影响面**：`21 = CavTank` 被 **26** 个 `Unit_*` 与同名 `Company_*` 共用 selector #21184（52 条）；这 26 个单位并非只有 T-34（还有 PT-76、BMP1_obr_685、M24、M41、Type 63 等，见 `TIAStratModuleDescriptor` 深档）。改 `TypePriority` 里的 21 或改 T-34 的 `TypeForPoolSelection` 都绕不开这一层共享。

| 元素 | 父池 | PoolType | `21` 位次 / 长度 | 父池宏数 | 父池宏类 | 宏可达 |
|---:|---:|---:|---:|---:|---|---|
| 120689 | 120563 | — | 4 / 9 | 5 | Capture | 是 |
| 120692 | 120565 | — | 4 / 23 | 11 | Attack, Defense, Deploy | 是 |
| 120723 | 120586 | — | 4 / 23 | 15 | Attack, Defense, Harass | 是 |
| 120724 | 120586 | — | 4 / 8 | 15 | Attack, Defense, Harass | 是 |
| 120731 | 120587 | — | 4 / 25 | 15 | Attack, Defense, Harass | 是 |
| 120736 | 120588 | — | 4 / 25 | 15 | Attack, Defense, Harass | 是 |
| 120737 | 120588 | — | 4 / 9 | 15 | Attack, Defense, Harass | 是 |
| 120753 | 120590 | — | 1 / 9 | 15 | Attack, Defense, Harass | 是 |
| 120769 | 120593 | — | 4 / 11 | 3 | Capture | 是 |
| 120770 | 120595 | — | 4 / 25 | 5 | Attack, Defense, Deploy | 是 |
| 120811 | 120610 | — | 4 / 6 | 1 | Capture | 是 |
| 120838 | 120623 | — | 4 / 13 | 3 | Attack, Defense | 是 |
| 120839 | 120623 | — | 4 / 5 | 3 | Attack, Defense | 是 |
| 120849 | 120624 | — | 4 / 17 | 3 | Attack, Defense | 是 |
| 120857 | 120625 | — | 4 / 17 | 3 | Attack, Defense | 是 |
| 120858 | 120625 | — | 4 / 6 | 3 | Attack, Defense | 是 |
| 120922 | 120800 | — | 4 / 6 | 2 | Capture | 是 |
| 120925 | 120802 | — | 4 / 15 | 1 | Attack | 是 |
| 120926 | 120802 | — | 4 / 5 | 1 | Attack | 是 |
| 120933 | 120803 | — | 4 / 17 | 1 | Attack | 是 |
| 120938 | 120804 | — | 4 / 17 | 1 | Attack | 是 |
| 120939 | 120804 | — | 4 / 6 | 1 | Attack | 是 |
| 120969 | 120967 | — | 4 / 9 | 0 | （未引用） | 否 |
| 120973 | 120967 | — | 1 / 9 | 0 | （未引用） | 否 |
| 121204 | 121197 | — | 2 / 6 | 0 | （未引用） | 否 |
| 121227 | 121222 | — | 4 / 6 | 0 | （未引用） | 否 |
| 121233 | 121232 | — | 4 / 23 | 0 | （未引用） | 否 |
| 121264 | 121259 | — | 2 / 6 | 0 | （未引用） | 否 |

**只改 T-34 的更局部做法（推断）：**克隆 T-34 的 selector #21184 与 descriptor #34723（不要改共享的 #21184/#34723），只改克隆 descriptor 的 `TypeForPoolSelection`（例如换成一个已经在目标池里的索引，或换到别的兵种分类）；池侧不用动。这个会影响该克隆单位的 `IAStrat` 归类/行为，仍要实测；比直接改 21 的 28 个元素影响面小得多。

## 8. 怎么用 / 怎么改

**读：** 先找宏（`TMacroActionDescriptor_*.PoolModelList`）→ `TPoolModel` → `ModelList` → `TPoolElement`。没有名字，只有 id；本档 JSON 的 `pool_models`（84 项：每池元素/宏/wrapper/可达性/ΣPrice×Nb）与 `instances`（335 项全字段）能当索引。示例解剖 Attack 主池 #120565：

| 元素 | Price | Nb | FixedNb | Required | TTP | TypePriority（读作） | 角色（推断） |
|---:|---:|---:|---|---|---|---|---|
| 120692 | 25 | 8 | 缺 | 缺 | 41,3,67 | 23 类：MBT_leger→MBT_moyen→MBT_lourd→CavTank→TankDestr→…→ElInfRec | 8 个低价合成兵（池中第 1 项） |
| 120693 | 120 | 1 | 缺 | 缺 | — | MBT_lourd | 1 个重坦特化 |
| 120694 | 50 | 2 | 缺 | 缺 | 41,3,67 | TankDestr, Atvehicl, ADATSveh, ATGMheli, ATG_AAhe, InfAT, FIST, LightInf, AtvehRR | 2 个反坦克/反甲 |
| 120695 | 60 | 2 | 缺 | 缺 | — | MLRS, ArtHowit, MortarUni | 2 个火炮 |
| 120696 | 40 | 2 | 缺 | 缺 | 41,3,67 | Aavehicl, InfAA, GUN_AAsh, ATG_AAhe, Aamiss, ADATSveh, Support | 2 个防空 |
| 120697 | 5 | 1 | **True** | 缺 | 67,3,41 | RECOheli, Recon, ArmoReco, InfReco, ElInfRec, SpecOp, LightInf | 1 个侦察（固定，直升机优先） |

> 读法：每行是“池要的一份成分”，不是单位。Attack #120313 的 PoolModelList = [#120565, #120566(#PoolType 2 海军池)]——陆上+海军两份。`Σ Price×Nb` = 625（120565）+ 1180（120566 的 7 个元素）= 1805——若 Price×Nb 是池值，它们就是该宏的目标价值（未实测）。

**改（最常用三个动作）：**

1. **改某池的兵种偏好（单一元素）**：改它的 `TypePriority` 数字，例如把 `21` 从第 4 位移到第 1；或删掉/加入某索引。**先克隆** `TPoolModel`（及被改的 `TPoolElement`），把使用宏的 `PoolModelList` 中那项换成新池；否则会波及用原池的所有宏（如 #120565 被 11 个宏用；#120586–120590 被 15 个用）。
   - 克隆时：新 `TPoolModel` 是顶层对象（原版 84/84 在 TOPO），新 `TPoolElement` 不是（0/335）；用仓库已有克隆工具（`core/ndf_build.clone_object` / `deep_clone` 等，本轮没运行）并按原样维护 TOPO。
2. **改数量/价格/必选**：调 `Nb`、`Price`、`FixedNb`、`Required`。这四个字段的算法只从名称/分布推断；建议一次只改一个，先用 TPE-T2/T3/T4 做对照。Bool 的缺省写法是**删字段**（原版 0 个显式 False）。
3. **改运输偏好**：`TransportTypePriority` 里只放 3/41/67 的排列；不写=未指定。看到 `TTP=[41,3,67]` 就读“IFV 优先，其次 APC，再直升机”。

**让 AI 更爱买 T-34 类的几条路线（按影响面从小到大）：**

- A. 克隆 T-34 的 `IAStrat` 链并改 `TypeForPoolSelection`（不改池；只影响该克隆单位，但 T-34 的 26 个同类仍共享 21）。
- B. 克隆目标 `TPoolModel` + 把 `21` 提到某元素的 `TypePriority` 首位（可参考 #120590 的 #120753 本来就把 21 排第 1），只把目标宏指过去（克隆池只给该宏用，除目标宏外不影响别的宏）。
- C. 在目标池新加一个以 21 为首的元素或把 `Nb` 调大（最激进；会改整个池的总量/池值）。
- 任何一条都要先做 TPE-T1/T2/T3 对照；别直接改共享的 #120565/#120586–120590/#34723/#21184。

**不要做：**在未克隆的情况下改共享池；把 `TypePriority` 写成字符串；把 `TransportTypePriority` 当运输白名单；把 `TPoolModel.PoolType` 当 `TMacroActionDescriptor_*.PoolType`；用未用过的枚举索引“试试”（0/11/19/22/28/42/67/69 未出现在任何 TypePriority）；把 `Price` 当真实单位价或军费；试图用 NDF 表编辑器写 `IgnoredInRating`。**不要按 id 连续遍历**（120684–121279 有 29 个断档，中间夹着别的类对象）。

## 9. 坑（Pitfalls）

1. **TPoolElement 不是具体单位**：无 unit 名、无引用、无字符串。改 `TypePriority` 是改“兵种类别偏好”，不是改 T-34 的火力/装甲；定位单位要走 `TIAStratModuleDescriptor.TypeForPoolSelection`。
2. **元素不共享，池共享**：335 个元素各 1 个父；但 84 个池被宏共享（120586–120590 各 15 个、120565/120566 各 11 个、120573 9 个）。直接改池成员 → 所有使用宏生效。只改一宏就先克隆池。
3. **`TypePriority` 顺序大概率是优先级**（首位优先），不要当集合；无官方排序文档，TPE-T1 验证。
4. **3 个元素列表内有重复**（#120770 的 35/49；#121204、#121264 的 66）：原版有 ≠ 合理，别照抄。
5. **枚举词表封闭**：`TypePriority` 只能填 0..69；不能写名字；未在 TypePriority 出现的 8 个索引（0、11、19、22、28、42、67、69）不要用；1/17/18/30 没有 IAStrat 描述符。
6. **`TransportTypePriority` ≠ 运输白名单**：只放 3/41/67；90+25+16 个列表是不同顺序的同一组三元素，顺序有意义。它也不是 `TTransportableModuleDescriptor.Categories`、`MaxNbTransports`。
7. **两个 `PoolType` 同名字段**：`TPoolModel.PoolType`（28 个=2，偏海军）≠ `TMacroActionDescriptor_*.PoolType`（1、11–13、31–34、61、81–82）。别混。
8. **`Required` / `FixedNb` 只在 True 时序列化**（48/91）；未写=缺省（推断 False）。不要写显式 `Bool=False`。两者不同义：只 Required 24 个（如 #120723）、只 FixedNb 67 个。
9. **`Price` 不是硬上限，也不是真实价格/军费**：291/335 恰等于某单位标准价、304/335 在区间内，但 7 个低于 min、21 个高于 max。单位标准价是 5 元组（T-34 `[15,15,15,15,15]`），本档只比 `[0]`。
10. **没有名字，只有 id**；id 120684–121279 不连续（29 处断档）；别按 id 遍历或以为 335=区间长度+1。
11. **6 个池永远无入边**（#120967、#121197、#121228、#121256、#121259、#121268；72 个元素只在其中）；宏未用的池共 17 个（其中 11 个只被 wrapper 包、未被宏用）；22 个带池宏未被 generator 引用（108→86）。改到它们可能完全没效果：先看 §6 的可达性。
12. **wrapper ≠ 宏**：62 个 `TEugBListPBaseClass`（107 条 Value、78 个池）是无入边顶层对象；内容与宏 tuple 不完全相同（52 种宏 tuple 都有 + 8 种额外），读它的是谁未知。
13. **别把数字记混**：84 池 / 335 元素 / 249 宏引用（67 个不同池）/ 107 wrapper 引用（78 个不同池）/ 356 池总入边 / 152 个 sequence generator / 1054 条 GeneratorList 引用 / 163 个不同宏。以本档 `relations.breakdown` 为准。
14. **EXE-only `IgnoredInRating`**（Bool 0x19）不在 NDF 的 6 属性里；NDF 无字符串/属性 id；不要用当前表编辑器写/读。
15. **克隆链**：TPoolElement 非 TOPO（0/335），TPoolModel 全 TOPO（84/84）；只 clone TPoolElement 而不挂进 `ModelList` 会变孤立。克隆后确认 `ModelList` 指向新元素、宏 `PoolModelList` 指向新池。

## 10. 证据（怎么做出的结论）

**数据（全量只读，126,019 个对象全扫）**：`data/ndf/everything.ndfbin` → `core/ndf.py` + `core/ndf_explore.Model`；SHA-256 见头。脚本在 `%TEMP%`（`poolelement_analyze*.py`、`build_poolelement_json.py`），未入仓库，未改 NDF。关键结果：

- 类：class index 350；335 实例；6 prop id 1902–1907 按序 `Required(Bool)、Price(Int32)、Nb(Int32)、FixedNb(Bool)、TypePriority(List<Int32>)、TransportTypePriority(List<Int32>)`；每个对象只写这 6 个，0 个 `ClassNameForDebug`、0 个 TOPO、0 个未声明属性。与 `schema_reference.json:28676`（objects=335；used 按 NDF 声明序：Required 48、Price 335、Nb 335、FixedNb 91、TypePriority 335、TransportTypePriority 155）逐项一致。
- 分布：`Required` 48；`FixedNb` 91；二者 24/24/67/220；`Price` 31 值 5..500（中位 50，均值 83.15）；`Nb` 1:178、2:115、3:9、4:20、5:1、6:8、8:4；`TypePriority` 长 1..25、1,559 槽位、62 索引、119 tuple；`TransportTypePriority` 155 个、429 槽位、3 索引、8 tuple。
- 引用：递归扫 126,019 个对象的 ObjectReference（含 T_MAP/T_MAPLIST 嵌套）→ TPoolElement 仅 335 条入边，全来自 `TPoolModel.ModelList`，335 个不同元素各恰好 1 条；TPoolModel 356 条入边 = 249 宏 + 107 wrapper；覆盖 78/84。TPoolElement 出边 0；与 `TEnumUnitTypeForPool` 无 ObjectReference 边。
- 宏：193 个 `TMacroActionDescriptor_*`（10 类）；108 个带 `PoolModelList`，249 条 → 67 池 / 52 tuple；池引用次数直方图 0:17,1:27,2:9,3:10,4:5,5:7,9:1,11:2,13:1,15:5。152 个 SG / 1,054 条 / 163 宏；带池 108 里 86 个被 generator 引用、527 条。
- 枚举：`TEnumUnitTypeForPool #125806`，`Values` 70 项，0 基；TypePriority 62 个、IAStrat 描述符 61 个、TTP 3 个（逐项见 §4）。数值与 `TIAStratModuleDescriptor.json › type_for_pool_enum`、`TEugBWideString.json` 的 wrapper 计数一致。
- 价格旁证：2,202/2,204 个 `TUniteAuSolDescriptor` 有 `ProductionPrice`（5 元组）；对 335 个元素：291 个 Price 精确命中、304 个在 min..max、21 个 > max、7 个 < min。另 33 个带池 Capture 的 `CaptureMinPoolValue` 全部 ≤ 该宏 `Σ Price×Nb`。
- T-34：`Unit_T34_85M #19914` 的 `IAStratModule` 第 22 条 → #21184 → #34723，`TypeForPoolSelection=21`（CavTank），`Comportement=3`、`Fuite=−26.0`；28 个元素含 21（表见 §7）；#21184 被 26 单位 + 26 公司共用。

**EXE（只读字符串 + capstone 反汇编；未启动游戏）** — `WarGame3.exe` 30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，PE32，ImageBase `0x400000`；文件偏移到 VA 约 +`0x400C00`（.text）：

- **属性注册函数**：VA `0x10743C0` 起依次 push `Required`(0x19f5390, size 0xc) / `Price`(0x19a771c, size 0x10) / `Nb`(0x19f539c, 0x14) / `FixedNb`(0x19f53a0, 0x18) / `IgnoredInRating`(0x19f53a8, 0x19) / `TypePriority`(0x19f53b8, 0x1c) / `TransportTypePriority`(0x19f53c8, 0x2c)，每项由一个 property traits 构造器（bool `0x545460`、Int32 `0x544760`、List `0xb23c50`）后 `call 0x5658a0` 注册。→ **证明 Price 和 IgnoredInRating 都是运行时字段**；`Price` 字符串 `0x19a771c` 因为字符串去重不在 `0x15f47xx` 的簇里，单看字符串表会误判“EXE 没有 Price”。`IgnoredInRating` 是 NDF 没有的第 7 字段。
- **TPoolModel 注册**：VA `0x1074480`：`ModelList`(0x19f53ec, 0xc, list)/`PoolType`(0x19f5198, 0x1c, enum) —— 与 NDF 的 2 属性一致。
- **RTTI**（`re_rtti.txt` 11918–11929、11981–11982、12105–12106 与 EXE 互证）：`TPoolElement@IAStrat@IA@Eugen`、`TPoolModel@IAStrat@IA@Eugen`、`TPropertyTraits<evector<refptr<TPoolElement>>>`、`TPropertyFastAndDumbReadWriteField`、`TEnumUnitTypeForPool@IA@Eugen`、`TSingleton<TEnumUnitTypeForPool>`、`TIAStratEngine`、`TIAStratParameters`、`TProductionChooser`、`TTransportAssigner`、`TQueryOnIAComportementType`。
- **其它字符串**：`TPoolElement`、`TPoolModel`、`Required`、`Price`、`Nb`、`FixedNb`、`IgnoredInRating`、`TypePriority`、`TransportTypePriority`、`ModelList`、`PoolType`、`PoolModelList`、`CaptureMinPoolValue`、`RatioMargeForUnitSelectionInPool`（AI 池选单位的 margin 常量字符串，不是 NDF 属性）。
- **未做的**：没有 vtable 函数级数据流追踪（不知道 Price/Nb 的读写点与算法）；没有启动游戏/读内存/改 NDF；EXE 行号/地址基于本机 Build 131544 的哈希。

## 11. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 要验证 | 改法 / 观察 | 判读 |
|---|---|---|---|
| `TPE-T1-typepriority-order` | 顺序是否有效、21 的位次是否影响采购 | 克隆 Attack 主池 #120565 与其 #120692，只把 Attack #120313 的 PoolModelList 第 1 项换克隆池；A=原版（21 第 4）、B=21 第 1、C=21 移末、D=删 21。AI 对 AI ≥3 局，记 CavTank 类（T-34 等）购买数与出现时点 | B 增多、C/D 减少 → 顺序有效；无差异 → 其他约束主导 |
| `TPE-T2-price-budget` | Price 是上限、目标档还是权重 | 克隆 #120565+#120692：Price 25→10/50/100；再克隆单类槽 #120693（120）→90/180。比较 AI 买到的单位 `ProductionPrice[0]` 分布与件数 | 买的单位价格随 Price 升降/有 cutoff → 价格预算或上限；无规律 → 权重/池值 |
| `TPE-T3-nb-fixednb` | Nb 是目标数还是上限；FixedNb 是否“恰好” | 克隆 #120565+#120692：A=原 Nb 8（Fixed 缺）、B=Nb 2、C=Nb 16、D=Nb 4+FixedNb=True、E=Nb 8+FixedNb=True；≥3 局记件数与波动 | B/C 近似随 Nb 缩放 → 目标数；D 稳定 4 → Fixed=exact |
| `TPE-T4-required` | Required 是否强制出现 | 克隆 #120565+#120692 加 Required=True（原缺），低预算反复跑；另删 #120705（Supply 池 #120567）的 Required 看 Supply 是否还会买 | 加后必出现/删后不买 → 必选；无变化 → 未被消费 |
| `TPE-T5-transportpriority` | TTP 的顺序是否决定运输选择 | 克隆 #120565+#120692：A=[41,3,67]、B=[67,41,3]、C=[3,41,67]、D=删字段；≥3 局，记用该槽位步兵时买到的运输类别（APC/IFV/TranspHeli） | B 的直升机比例上升 → 有效且有序；无差异 → 未用/仅特定模式 |
| `TPE-T6-pooltype-naval` | TPoolModel.PoolType=2 是否“海军池” | 克隆 Attack #120313 的 (120565,120566)：B=删 120566 的 PoolType；C=给 120565 设 2；D=把 120566 的 2 改 1。海上/普通地图 AI 对 AI 记舰船采购 | B 后舰船不买/异常 → 2=海军池；D 等价 1 → 缺省=0/1 |
| `TPE-T7-clone-shared-pool` | 共享扩散与克隆是否按预期工作 | A=直接删原池 #120565 的 #120692 中的 21；B=克隆 #120565+#120692，只让 Attack #120313 指向克隆池；C=不改。分别看 Attack/Defense(#120323)/Deploy(#120314) 的 CavTank 采购；验证加载不崩、TOPO 正确 | A 三类宏都变、B 只 Attack 变 → 必须克隆池；加载异常 → TOPO/克隆链有坑 |
| `TPE-T8-ignoredinrating` | EXE-only IgnoredInRating 的语义 | 当前 NDF 无此属性（无字符串/声明/值），表编辑器写不了；需先重建 STRG/PROP 元数据（本次不做）。若未来可写：给 #120692 设 True，看是否在池评分/CaptureMinPoolValue 里被忽略 | True 后该槽位不影响评级 → 名称成立；预计 blocked |

## 12. 开放问题（Open Questions）

1. **`Price` 的精确算法**：单件价格上限？目标价（配 `RatioMargeForUnitSelectionInPool` 的 margin 取最近）？权重？还是只用于算池价值？7 个原版槽的 Price 低于其类型所有单位的最低价（120697、120775、120820、120825、120893、120963、121238），21 个高于最高价 → 不是硬 cap；选择规则无代码证据。
2. **`Nb` / `FixedNb` / `Required` 的精确语义与交互**：Nb 是目标数还是上限？FixedNb 是否“恰好 Nb/不随预算缩放”？Required 是否保证至少 1 个？与宏的 `NumberOfMacro`、`ProdProperties`、`CaptureMinPoolValue` 如何运算？未跟踪代码、未实测。
3. **`TypePriority` 的顺序是否严格优先级**（前面的类型先被选）？还是只当候选集合、优先级由别处（`ComportementIAStrat` 等）决定？119 种 tuple 的原作者意图无文档。
4. **`TransportTypePriority` 何时被调用**：只对可运输兵种生效？155 个列表里 149 个的 TypePriority 不含 3/41/67；4 个元素含运输类型却没有 TTP — 怎么给“运输工具槽”选工具？缺省如何回退？
5. **`TPoolModel.PoolType` 的枚举**：只有缺省与 2。2 是否=海军池？为何无 1/0？PoolType=2 里含 ATG_AAhe/GUN_AAsh/GUN_ship/Supply 等跨域类型，PoolType 缺省的池也含 GUN_ship；5 个 PoolType=2 池没有任何宏/wrapper 引用（121214、121228、121239、121253、121268），是遗留吗？
6. **`IgnoredInRating`（EXE-only Bool，0x19）** 的语义/默认值：NDF 335 个全无。它是否参与“rating”（AI 池评分）？为什么原版数据没有？如何安全添加未证。
7. **6 个完全无入边的池**（120967、121197、121228、121256、121259、121268，72 个元素）：旧池/测试池/被按 id 硬编码读？宏未用的池共 17 个（其中 11 个只被 wrapper 包）、22 个带池宏未被任何 generator 引用（108→86）：未启用内容还是另一条消费路径？
8. **TEugB wrapper**（62 个、107 条、78 池，无入边，含 52 种宏 tuple + 8 种额外）：谁读？备用/测试池集合或另一份静态查找表？
9. **22 个带池宏没进任何 `TSequenceGeneratorDescriptor_Wargame`**（列表见 §6）以及唯一的 Harass 宏 #120995（也不在 generator 里）：废弃/开发中？改它们可能不影响遭遇战 AI。
10. **3 个元素 `TypePriority` 列表内有重复**（#120770 35/49；#121204、#121264 66）：录入重复（无害）还是有语义？克隆该不该保留？
11. **8 个从未在 TypePriority 出现的枚举**（0、11、19、22、28、42、67、69）：废弃/保留/可用？其中 11/19/67 有 IAStrat 描述符（67 还用于 TTP），1/17/18/30 反向只在 TypePriority 有。
12. **deck 无匹配单位时的回退**：若 AI deck 里没有任何 `TypePriority` 所列类型/价格合适的单位，跳过该槽？放宽到最便宜的？跨类型？池选兵是否只看 `TIAStrat`，还是也看生产建筑/公司/年份/国家？
13. **运行时可见性**：池何时被读取（开战前一次 / 每宏动作一次 / 动态）？改共享池是否立刻影响已生成部队？要重启/新开遭遇战吗？
14. **TPoolElement 是否也用于 Army General 动态战役 AI**（`TSequenceGeneratorDescriptor_Wargame` 在 everything 里，动态战役可能另读别的 NDF），还是只用于遭遇战？
15. **`RatioMargeForUnitSelectionInPool` 与 Price 的关系**：是否是 Price×(1±margin) 的容差？`CaptureMinPoolValue` 与 ΣPrice×Nb 只有分布旁证（33 个 Capture 全部 Min≤和），无代码级验证。
16. **单位 `ProductionPrice` 用哪个位置**：本档只用了 [0]（5 元组；T-34=[15,15,15,15,15]）；后 4 个值（多与 [0] 不同，常见 10/15/20 的“经济档”）是否参与 AI 池预算未知。
17. **EXE 中 TPoolElement 的 vtable/方法**：是否还有其它运行时字段/方法影响行为？只反汇编了属性注册函数（0x10743C0）与 TPoolModel（0x1074480），没做函数级数据流。

## 13. 来源（Sources）

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）。
- `data/reports/schema_reference.json:28676–28750`（TPoolElement，objects=335，6 属性 used 计数）；`:28550`（TPoolModel，objects=84，PoolType 28）。
- `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65…9DC2C8`；126,019 对象 / 375 类 / 1,996 属性，Build 131544）本轮全量只读重算；脚本在 `%TEMP%`。
- `docs/UNIT_SCHEMA.md:307`（TPoolElement 335/6）、`:335`（TPoolModel 84/2）；`docs/NDF_DATA_GRAMMAR.md:229–259`；`docs/UNIT_AUTHORING_GUIDE.md:229,244`（T-34 第 22 槽）。
- `docs/modules/05-identity-logic.md:181–196`（旧浅层）；`docs/modules/00-overview.md:46`；`docs/modules/COVERAGE.md:99,120`；`docs/modules/DEEP_COVERAGE.md:120`。
- `docs/modules/deep/TIAStratModuleDescriptor.md` §5–§6（:143–241，70 项枚举 + 池链）；`docs/modules/deep/TIAStratModuleDescriptor.json › type_for_pool_enum`。
- `docs/modules/deep/TEugBWideString.md` §4.5（:241–244，62 wrapper / 107 / 78 / 6）；`TEugBWideString.json › relations`。
- `docs/modules/deep/TTransportableModuleDescriptor.md`（:349,383，提醒 TTP 未解、别与白名单混）。
- `archive/shelved/reverse_engineering/re_rtti.txt:11918–11929, 11981–11982, 12105–12106`（TPoolElement/TPoolModel RTTI、evector<refptr<TPoolElement>> traits、TEnumUnitTypeForPool 等）。
- `WarGame3.exe`（`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读 ASCII/字符串/capstone 反汇编：TPoolElement 注册 VA 0x10743C0、TPoolModel 0x1074480；未启动游戏。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`、`decks.md`、`mounts-loadouts.md` 等：grep `PoolElement`/`PoolModel`/`TypePriority`/`TransportTypePriority` 0 命中（社区手册未覆盖）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:78`（仅 IAStratModule 槽）；其它 docs 0 命中。
- `archive/shelved/bigmek_data/schema/component_audit.json › details.TPoolElement`（旧统计 335/6、numeric_range Price 5..500 / Nb 1..8、无文档）；`class_schema_all.json:9790–9832`。
- 社区背景（无本类字段直述，仅间接）：[Steam “Modding AI and game speed”](https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/)、[The AI Cheats!!! (Details)](https://steamsolo.com/guide/the-ai-cheats-details-wargame-red-dragon/)、[TK3600 cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)。
- `web_search`（2026-12-21）`"TPoolElement" Wargame Red Dragon` / `"FixedNb" "TypePriority" game` / `"RatioMargeForUnitSelectionInPool"` / `"TMacroActionDescriptor_Attack"` → 无相关公开文档（仅无关结果）；如实记录。

## 附录 A：84 个 TPoolModel 逐项

`Σ P×N` = Σ Price×Nb（本档计算的假设池值，未实测）；“宏数” = 引用它的 TMacroActionDescriptor 个数；“wrapper” = 被 TEugBListPBaseClass 引用次数；“gen” = 宏数中能否经 generator 到达（是/否）。完整 335 个元素逐字段在 JSON `instances`。

| 池 id | PoolType | 元素数 | Σ Price×Nb | 宏数 | wrapper | generator可达 | 宏类（去重） |
|---:|---:|---:|---:|---:|---:|---|---|
| 120563 | — | 6 | 400 | 5 | 1 | 是 | Capture |
| 120564 | 2 | 2 | 250 | 5 | 1 | 是 | Capture |
| 120565 | — | 6 | 625 | 11 | 1 | 是 | Attack, Defense, Deploy |
| 120566 | 2 | 7 | 1180 | 11 | 1 | 是 | Attack, Defense, Deploy |
| 120567 | — | 1 | 40 | 2 | 2 | 是 | Supply |
| 120568 | 2 | 1 | 200 | 4 | 4 | 是 | Supply |
| 120572 | — | 3 | 170 | 3 | 1 | 是 | Capture |
| 120573 | 2 | 2 | 175 | 9 | 3 | 是 | Capture |
| 120574 | — | 5 | 300 | 4 | 2 | 是 | Capture |
| 120575 | — | 2 | 175 | 2 | 2 | 是 | Deploy |
| 120576 | 2 | 3 | 225 | 2 | 2 | 是 | Deploy |
| 120586 | — | 8 | 680 | 15 | 2 | 是 | Attack, Defense, Harass |
| 120587 | — | 5 | 635 | 15 | 2 | 是 | Attack, Defense, Harass |
| 120588 | — | 7 | 800 | 15 | 2 | 是 | Attack, Defense, Harass |
| 120589 | — | 6 | 420 | 15 | 2 | 是 | Attack, Defense, Harass |
| 120590 | — | 8 | 875 | 15 | 2 | 是 | Attack, Defense, Harass |
| 120591 | 2 | 6 | 1180 | 13 | 1 | 是 | Attack, Harass |
| 120592 | — | 2 | 225 | 3 | 2 | 是 | AirStrike |
| 120593 | — | 5 | 525 | 3 | 1 | 是 | Capture |
| 120595 | — | 6 | 625 | 5 | 1 | 是 | Attack, Defense, Deploy |
| 120596 | 2 | 8 | 1270 | 5 | 1 | 是 | Attack, Defense, Deploy |
| 120598 | — | 3 | 170 | 1 | 1 | 是 | Capture |
| 120599 | 2 | 3 | 225 | 5 | 3 | 是 | Capture |
| 120600 | — | 5 | 300 | 2 | 1 | 是 | Capture |
| 120601 | — | 2 | 175 | 1 | 1 | 是 | Deploy |
| 120602 | — | 1 | 40 | 1 | 1 | 是 | Supply |
| 120603 | 2 | 1 | 200 | 1 | 1 | 是 | Supply |
| 120610 | — | 6 | 400 | 1 | 1 | 是 | Capture |
| 120611 | 2 | 3 | 325 | 3 | 1 | 是 | Capture |
| 120612 | 2 | 7 | 1075 | 4 | 1 | 是 | Attack, Deploy |
| 120614 | 2 | 3 | 690 | 1 | 1 | 是 | Capture |
| 120615 | — | 1 | 30 | 1 | 1 | 是 | Reco |
| 120622 | — | 7 | 420 | 2 | 1 | 是 | Capture |
| 120623 | — | 11 | 1050 | 3 | 1 | 是 | Attack, Defense |
| 120624 | — | 8 | 720 | 3 | 1 | 是 | Attack, Defense |
| 120625 | — | 9 | 1095 | 3 | 1 | 是 | Attack, Defense |
| 120626 | — | 6 | 420 | 3 | 1 | 是 | Attack, Defense |
| 120627 | — | 1 | 30 | 2 | 2 | 是 | Reco |
| 120628 | 2 | 1 | 300 | 1 | 1 | 是 | Reco |
| 120629 | — | 1 | 30 | 1 | 1 | 是 | Reco |
| 120637 | — | 7 | 620 | 1 | 1 | 是 | Capture |
| 120638 | 2 | 3 | 760 | 1 | 1 | 是 | Attack |
| 120653 | — | 2 | 265 | 4 | 3 | 是 | AirStrike |
| 120661 | — | 3 | 100 | 3 | 2 | 是 | Capture |
| 120666 | 2 | 3 | 325 | 5 | 3 | 是 | Capture |
| 120667 | 2 | 7 | 1385 | 5 | 2 | 是 | Attack, Defense |
| 120668 | 2 | 1 | 200 | 2 | 2 | 是 | Supply |
| 120722 | — | 2 | 290 | 3 | 2 | 是 | AirStrike |
| 120784 | — | 2 | 225 | 1 | 1 | 是 | AirStrike |
| 120800 | — | 5 | 525 | 2 | 1 | 是 | Capture |
| 120801 | — | 2 | 225 | 1 | 1 | 是 | AirStrike |
| 120802 | — | 8 | 680 | 1 | 1 | 是 | Attack |
| 120803 | — | 5 | 635 | 1 | 1 | 是 | Attack |
| 120804 | — | 7 | 800 | 1 | 1 | 是 | Attack |
| 120805 | — | 6 | 420 | 1 | 1 | 是 | Attack |
| 120822 | — | 2 | 455 | 2 | 1 | 是 | AirStrike |
| 120827 | 2 | 1 | 500 | 1 | 1 | 是 | Attack |
| 120828 | 2 | 1 | 120 | 1 | 1 | 是 | Attack |
| 120829 | 2 | 1 | 290 | 1 | 1 | 是 | Attack |
| 120830 | 2 | 1 | 120 | 1 | 1 | 是 | Attack |
| 120875 | — | 2 | 270 | 1 | 1 | 是 | AirStrike |
| 120876 | — | 2 | 235 | 1 | 1 | 是 | AirStrike |
| 120906 | 2 | 4 | 320 | 1 | 1 | 是 | Attack |
| 120907 | — | 2 | 455 | 4 | 2 | 是 | AirStrike |
| 120967 | — | 8 | 2010 | 0 | 0 | 否 | — |
| 120976 | — | 1 | 40 | 1 | 1 | 否 | Supply |
| 120978 | — | 1 | 150 | 1 | 1 | 否 | Supply |
| 121191 | — | 2 | 270 | 0 | 1 | 否 | — |
| 121194 | — | 2 | 270 | 0 | 1 | 否 | — |
| 121197 | — | 10 | 925 | 0 | 0 | 否 | — |
| 121208 | — | 5 | 300 | 0 | 1 | 否 | — |
| 121214 | 2 | 3 | 625 | 0 | 3 | 否 | — |
| 121218 | — | 3 | 170 | 0 | 1 | 否 | — |
| 121222 | — | 5 | 525 | 0 | 1 | 否 | — |
| 121228 | 2 | 3 | 735 | 0 | 0 | 否 | — |
| 121232 | — | 6 | 625 | 0 | 1 | 否 | — |
| 121239 | 2 | 8 | 1270 | 0 | 1 | 否 | — |
| 121248 | — | 2 | 175 | 0 | 1 | 否 | — |
| 121251 | — | 1 | 40 | 0 | 1 | 否 | — |
| 121253 | 2 | 1 | 200 | 0 | 1 | 否 | — |
| 121256 | — | 2 | 265 | 0 | 0 | 否 | — |
| 121259 | — | 8 | 875 | 0 | 0 | 否 | — |
| 121268 | 2 | 3 | 735 | 0 | 0 | 否 | — |
| 121275 | 2 | 4 | 1250 | 1 | 1 | 否 | Deploy |

---

*档案作者：deep-poolelement（子 Agent） · 2026-12-21 · 数据全量只读重算；所有 tests 为 not_run；未启动游戏、未改 NDF；配套机器可读版 `data/modules/deep/TPoolElement.json`。*
