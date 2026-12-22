# TIAStratModuleDescriptor · AI 战略模块描述符表（IAStratModule 槽 / IAStratController）

> 状态 **needs_test** · 置信度 **推测**（结构 / 计数 / 枚举归属确定；`ComportementIAStrat` 的官方取值名与 `Fuite_IAStrat` 的算法语义待测）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，Build 131544）全库只读重算，2026-12-21。
> 旧档：`docs/modules/05-identity-logic.md` L181–196、`docs/modules/COVERAGE.md:99`、`docs/modules/NEEDS_USER.md:123–127`。
> 配套 JSON：`data/modules/deep/TIAStratModuleDescriptor.json`（5 属性、78 实例逐项、70 项枚举全表、共享统计、7 条实验、来源）。
> EXE：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B，SHA-256 `fe70e785…2ecde`）只读扫描，**未启动游戏**。

## 一句话

`Modules['IAStratModule']` 的默认描述符：**78 个实例 ↔ 78 个 selector（1:1）↔ 4,454 条模块引用**。它把单位/公司登记成 AI 的**兵种类型**（`TypeForPoolSelection` = `TEnumUnitTypeForPool` 的 0 基索引；T-34 = **21 = CavTank**）、**行为类别**（`ComportementIAStrat`，1..16；T-34 = **3**）、**撤退参数**（`Fuite_IAStrat`，原版恒 **−26.0**）和**初始化阶段**（`InitStage`=2），供战略 AI 的采购/宏动作池（`TPoolElement.TypePriority`）按兵种类型选兵。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TIAStratModuleDescriptor`（classes 列表第 **110** 个；prop id 631–635） |
| 实例 | **78** 个；无 `_ShortDatabaseName` / `ClassNameForDebug` |
| 声明属性 | **5** 个，全部覆盖：`ControllerName`、`InitStage`、`ComportementIAStrat`、`Fuite_IAStrat`、`TypeForPoolSelection` |
| 出边 | **0** 个 ObjectReference（只有标量/字符串） |
| 直接入边 | **78** 条 `TModuleSelector.Default` → 78 个**不同**描述符（1:1） |
| 二跳入边 | 78 个 selector 的 `Modules['IAStratModule']`：**4,454** 条 |
| 覆盖 | **2,204/2,204** `TUniteAuSolDescriptor`（全部 `Unit_*`，含空军 264 / 直升机 167 / 海军 65）＋ **2,227/2,227** `Company_*` ＋ **23/23** `Building_FOB_*` |
| 未覆盖 | 391 个 `TUniteDescriptor`：Missile 360、Smoke 14、Fire 8、其它 9（环境/测试实体） |
| 同形 selector | 78/78 都只有 4 个字段：`ControllerName=IAStratController`、`InitStage=2`、`Selection=[#34410]`、`Default→descriptor` |
| 公共 filter | `#34410`（`Condition=#47305 OR → #47302 P11=1 / #47303 P11=2`；无 `Descriptor`），78/78 共用 |
| T-34 #19914 | 第 **22** 条（1-based）`IAStratModule` → selector **#21184** → **#34723**（`3 / −26.0 / 21 CavTank / InitStage 2`）；同名公司 **#53657** 第 7 条也是 #21184 |
| 共享 | 单位/公司成对同 selector：2,204/2,204；selector 被引用 2–234 条；#21184 被 26 单位 + 26 公司 = **52** 条 |
| 缺失 | `ComportementIAStrat` 缺 1（**#47212**，FOB）；`Fuite_IAStrat` 缺 2（**#47212**、**#113257** HEMTT_E3） |
| `TypeForPoolSelection` | 78/78 有值，**61 个不同的 0 基索引**（值域 2..68），落在 `TEnumUnitTypeForPool` 的 **70** 项表内 |
| `ComportementIAStrat` | 77/78 有值，**16 个值 1..16 全部出现**；众数 3（24 个描述符） |

> **三个最容易记错的数字**：全部模块引用是 **4,454**（不是 2,204——2,204 只是 `TUniteAuSolDescriptor` 数量）；`TypeForPoolSelection` 是 **70 项枚举里的 61 个**（不是自由编号）；`ComportementIAStrat` 是 **16 个值**。

## 2. 它做什么（机制 + 证据链）

```text
Unit_T34_85M #19914  [Modules 第 22 条 (1-based)]
  └─ TModuleSelector #21184   ControllerName='IAStratController'  InitStage=2
       Selection=[#34410]      Default=#34723
            └─ TIAStratModuleDescriptor #34723
                 ComportementIAStrat = 3
                 Fuite_IAStrat      = -26.0
                 TypeForPoolSelection = 21 ──0 基索引──▶ TEnumUnitTypeForPool.Values[21] = "CavTank"
                                                              ▲ 同一套索引
TMacroActionDescriptor_Attack.PoolModelList → TPoolModel → TPoolElement.TypePriority = [50,52,51,21,66,1,38,18,17,65,4,5,40,45,35,43,25,54,61,49,68,47,29]
```

**读法。** `TModuleSelector` 用 `Default` 选中这张描述符（`Selection` 只是一条公共的条件过滤器）。描述符不引用任何对象；它把“这个单位是什么”写成几个数字：`TypeForPoolSelection` 指向 `TEnumUnitTypeForPool`（#125806，`Values` 是 70 项字符串表，**0 基**），`ComportementIAStrat` 是 EXE RTTI 里的 `TComportementIAStrat::Type` 枚举（1..16），`Fuite_IAStrat` 是浮点，`InitStage`=2。

**数据链旁的硬证据。** 战略 AI 的 8 个宏动作类（`TMacroActionDescriptor_Attack` 43 个、`Capture` 50、`Defense` 22、`AirStrike` 19、`Deploy` 13、`Supply` 10、`Harass` 1、`Reco` 4）用 `PoolModelList` 引 `TPoolModel`（84 个）→ `ModelList` 引 `TPoolElement`（335 个）；`TPoolElement.TypePriority` 出现 1..68 的整数且与 `TEnumUnitTypeForPool` 的 70 项索引**同值同义**（例：`21` 在 Attack 池里出现在 CavTank 的位置；补给池写 `[62,13]` = Supply, ArmSupply；`TransportTypePriority` 只用 3/41/67 = APC / IFV / TranspHeli）。所以 `TypeForPoolSelection` 不是“任意分组编号”，而是**AI 兵种词表的索引**——数据能确定它参与“采购池 / 宏动作选兵型”，而不是直接改火力装甲。

**社区旁证。** Steam 帖 “Modding AI and game speed” 的用户说：改单位的 IAStrat 之后 AI 的购买立刻变化（把 ASU-85M 的 IAStrat 改成坦克的，AI 开局就买它；该帖未说是哪个字段）。`The AI Cheats!!! (Details)` 说每个单位带 `AIStratModule`，社区仍在 decipher。EXE 里还有 `TIAStratEngine`、`TIAStratEngine_Strategic`、`TIAStratParameters`、`TIAStratThreadManager`、`TQueryOnIAComportementType` 等 RTTI，说明这是战略 AI 的模块；但**没有代码级证据**表明它只在战略层被读，或战术层是否也读。

**注意。** `ComportementIAStrat` 的 1..16 不是字符串枚举——NDF 只存 Int32，EXE 也无成员名。下文“炮兵/侦察/补给……”是从**同值单位的兵种池群聚**推断的，不是官方命名；引用时请标明“推断”。

## 3. 五个声明属性

| 属性 | 类型 | 填充 | 实测取值 | 一句话含义 | 改法 |
|---|---|---:|---|---|---|
| `ControllerName` | TableString | 78/78 | 全部 `IAStratController` | 模块控制器/派发键；selector 与 descriptor 同名 | 保持；两边同步 |
| `InitStage` | UInt16 | 78/78 | 全部 `2`（selector 侧也全 2） | 初始化阶段/顺序（语义未证） | 保持 2；不要改成 1 |
| `ComportementIAStrat` | Int32 | 77/78 | 1..16 全出现；3 最多（24） | AI 行为/角色枚举（见 §4） | 从同角色 donor 抄 |
| `Fuite_IAStrat` | Float32 | 76/78 | 全部 `−26.0` | “逃跑”相关浮点参数（语义未证） | 保持 −26.0 |
| `TypeForPoolSelection` | UInt32 | 78/78 | 61 个不同值（2..68） | `TEnumUnitTypeForPool` 的 0 基兵种类型索引（见 §5） | 从同兵种 donor 抄索引 |

### 3.1 `ComportementIAStrat`

- 全库 77/78 有值；**16 个值 1..16 恰好全用到**。频次：3:24、11:6、7:6、9:6、5:5、8:5、1:4、12:4、15:4、10:3、14:2、16:2、2:2、6:2、13:1、4:1。
- **只有 #47212（FOB SupplyDep）缺失**；该描述符同时也没有 `Fuite_IAStrat`。缺失说明字段可选，但“缺省=0 还是跳过”未知。
- 取值群聚见 §4 的表：例如 10 全是 `AirSup/Interceptor/MultFigh`（82 个飞机描述符里的 82 个），13 全是 `SEAD`（18 个），4/6 都是防空，7 全是侦察/特种/侦察直升机，5 全是指挥车辆/小组/直升机。
- EXE 有 `TComportementIAStrat::Type` 的 RTTI（`.?AV?$TPropertyTraits@W4Type@TComportementIAStrat@IAStrat@IA@Eugen@@@RTTI@Eugen@@`），但**没有成员名**；`CavTank` 等 70 个池名只存在 NDF 字符串表里。所以不要给 1..16 编官方英文名。

### 3.2 `TypeForPoolSelection`

- 78/78 有值；**61 个不同的 0 基索引**，全部落在 `TEnumUnitTypeForPool`（#125806）的 70 项 `Values` 里（值域 2..68，无越界）。
- `Values[21] = "CavTank"` → T-34、Charioteer、M24 Chaffee、M41、Scorpion、PT-76、M551、Type 63/82、BMP-1 obr. 685、Rooikat、AMX-13、AMX-10RC 等 26 个单位；**不是 MBT_moyen/MBT_lourd**。
- 频次：53/56/8 各 3 个描述符；13/16/2/3/31/46/55/6/60/62/9 各 2；其余各 1。
- 完整 70 项表与使用计数见 §5；未用 9 项与“单边使用”的枚举见 §5 末。
- 改它等于换 AI 的兵种归类，从而改变 `TPoolElement.TypePriority` 匹配到的采购/宏动作池；它与 `ComportementIAStrat` 是否必须一致未测（开放问题）。

### 3.3 `Fuite_IAStrat`

- 76/78 有值，**全部正好 −26.0**（Float32 存储值就是 −26.0，没有第二个值）；**无法**从数据判断它是阈值、偏移、权重还是距离。
- 缺失：#47212（FOB；同时缺 Comportement）、#113257（HEMTT_E3；Comportement=8、池=13 ArmSupply）。
- 名字 `fuite` 是法语“逃跑/撤离”。它**不是**兵种类型：社区 TK3600 cheat-sheet 写 “fuite_IAstrat = unit type category for ai”，与本库数据冲突（兵种类型是整型枚举 `TypeForPoolSelection`；`Fuite` 是常量浮点）。这很可能是字段名写混。
- 原版没有第二个值，所以它“改大/改小会怎样”完全无数据依据；只能列为实验（IAStrat-T3）。

### 3.4 `InitStage` 与 `ControllerName`

- `InitStage` 在描述符 78/78 = 2；78 个 selector 侧也 78/78 = 2。**全库仅 3 个类声明 `InitStage`**：`TFireModuleDescriptor` 10 个=1、`TSmokeModuleDescriptor` 12 个=1、`TIAStratModuleDescriptor` 78 个=2；`TModuleSelector` 侧只有这 78 个 IAStrat selector 写它（=2）。
- 说明 `InitStage` 像“模块初始化阶段/顺序号”（1 给 Fire/Smoke，2 给 AIStrat），但 2 与 1 的先后、为何 selector 与 descriptor 都写，没有代码证据。
- `ControllerName` 78/78 = `IAStratController`；selector 侧也全同。EXE ASCII 还注册了 `IAStratControllerName`、`IAStratModuleName`、`IAStratBattleGroupControllerName`（另一个 controller 名，别混）。

## 4. 78 个实例与字段分布

### 4.1 填充与频次

| 字段 | 有值/78 | 不同值 | 频次（值:描述符数） |
|---|---:|---:|---|
| `ControllerName` | 78 | 1 | `IAStratController`:78 |
| `InitStage` | 78 | 1 | `2`:78 |
| `ComportementIAStrat` | 77 | 16 | 3:24, 11:6, 7:6, 9:6, 5:5, 8:5, 1:4, 12:4, 15:4, 10:3, 14:2, 16:2, 2:2, 6:2, 13:1, 4:1, 缺:1 |
| `Fuite_IAStrat` | 76 | 1 | `−26.0`:76, 缺:2 |
| `TypeForPoolSelection` | 78 | 61 | 53:3, 56:3, 8:3；13:2, 16:2, 2:2, 3:2, 31:2, 46:2, 55:2, 6:2, 60:2, 62:2, 9:2；其余 1（完整见 §5 / 附录 A） |

### 4.2 `ComportementIAStrat` 同值群聚（推断角色，不是官方枚举名）

| 值 | 描述符数 | 单位数 | 同值单位的兵种池（枚举名） | 推断角色（非官方名） |
|---:|---:|---:|---|---|
| 1 | 4 | 140 | ArtHowit×1, MortarUni×1, AntishipVehicle×1, MLRS×1 | 间接火力（榴弹炮/MLRS/迫击炮/反舰导弹） |
| 2 | 2 | 28 | MortarUni×1, MLRS×1 | 近程火力支援（轻迫击炮 + TOS-1） |
| 3 | 24 | 1069 | TankDestr×1, LightInf×1, Inf×1, MBT_leger×1, APC×1, IFV×1, CavTank×1, MBT_moyen×1, InfAT×1, FIST×1, infEngi×1, InfAA×1, Commando×1, Support×1, Milice×1, MBT_lourd×1, Flamethr×1, InfCmd×1, ATGMheli×1, GUN_AAsh×1, GUN_ship×1, TranspHeli×1, ATG_AAhe×1, AntishipHelicopter×1 | 前线战斗（坦克/步战/步兵/武直等） |
| 4 | 1 | 90 | Aamiss×1 | 远程/要地防空导弹（SAM） |
| 5 | 5 | 150 | InfCmd×1, Command×1, ArmCmd×1, ArmTk×1, ComaHeli×1 | 指挥（CMD 车/小组/直升机） |
| 6 | 2 | 68 | Aavehicl×1, Aamiss×1 | 野战/近程防空（SPAAG、短程 SAM 车） |
| 7 | 6 | 243 | ElInfRec×1, ArmoReco×1, SpecOp×1, Recon×1, InfReco×1, RECOheli×1 | 侦察（装甲/步兵/特种/侦察直升机） |
| 8 | 5 | 65 | Supply×1, ArmSupply×2, NavalSupply×1, SupplyHeli×1 | 补给（补给车/装甲补给/直升机/补给舰） |
| 9 | 6 | 42 | APC×1, Supply×1, MLRS×1, ArtHowit×1, EscortBoat×1, Barge×1 | 运输/保障（卡车、登陆艇等；含 M77/M87/Nora B） |
| 10 | 3 | 82 | AirSup×1, Interceptor×1, MultFigh×1 | 制空战斗机（含截击机） |
| 11 | 6 | 99 | AGM×1, MultFigh×1, Bomber×1, AntishipAircraft×1, AirSup×1, SEAD×1 | 对地攻击机（攻击/轰炸/反舰/个别 SEAD） |
| 12 | 4 | 80 | AGM×1, MultFigh×1, AntishipAircraft×1, AirSup×1 | 多用途战斗轰炸机（含反舰） |
| 13 | 1 | 18 | SEAD×1 | SEAD / 电子战飞机 |
| 14 | 2 | 11 | FlagShip_light×1, FlagShip×1 | 主力水面舰 |
| 15 | 4 | 13 | EscortBoat_CWIS×1, EscortBoat×1, EscortBoat_antiship×1, EscortBoat_AA×1 | 导弹快艇 / 护航艇 |
| 16 | 2 | 6 | CostalSupport×1, CostalSupport_artillerie×1 | 岸防 / 内河火力支援 |
| 缺失 | 1 | 0 | `SupplyDep`（#47212，FOB） | 仅 FOB；无 Comportement/Fuite |

- “描述符数”和“单位数”是按 `ComportementIAStrat` 值汇总的，不是引用条数；一对 Unit+Company 计 1 个单位。
- 1 vs 2 都含 MortarUni / MLRS：1 更多是自行大口径/火箭炮/反舰，2 是 81–120mm 迫击炮 + TOS-1；这是数据上的差别，但官方定义未知。
- 9 组混有运输车/登陆艇与 M77 Oganj、M87 Orkan、Nora B——这正是 §11 的开放问题之一，不要当作“运输=9”已确定。
- 缺失值仅 #47212（FOB）：无 `ComportementIAStrat`、无 `Fuite_IAStrat`、池 63 SupplyDep、0 个 `Unit_*`、46 条公司/建筑引用。

### 4.3 缺失字段全表

| 描述符 | selector | 池 | `ComportementIAStrat` | `Fuite_IAStrat` | 备注 |
|---:|---:|---|---|---|---|
| #47212 | #34316 | 63 SupplyDep | 缺 | 缺 | FOB；23 Company_FOB + 23 Building_FOB = 46 条；无 Unit_* |
| #113257 | #113255 | 13 ArmSupply | 8 | 缺 | Unit_HEMTT_E3；单位+公司 = 2 条；id 最大、像后来加件 |

## 5. `TypeForPoolSelection` → `TEnumUnitTypeForPool`（70 项全表）

`TEnumUnitTypeForPool` #125806 只有 1 个对象、1 个属性 `Values`（`List<TableString>`，**70** 项，下标 0..69）。下表把每个索引与“被 `TIAStratModuleDescriptor` 使用的描述符数”“在 `TPoolElement.TypePriority` / `TransportTypePriority` 中的出现次数”并列；**这是全库验证过的 0 基索引，不是猜的**：

| idx | Values 名称 | 描述符数 | TypePriority 出现次数 | TransportTypePriority 出现次数 |
|---:|---|---:|---:|---:|
| 0 | `DEFAULT` | 0 | — | — |
| 1 | `ADATSveh` | 0 | 49 | — |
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
| 17 | `AtvehRR` | 0 | 30 | — |
| 18 | `Atvehicl` | 0 | 19 | — |
| 19 | `Barge` | 1 | — | — |
| 20 | `Bomber` | 1 | 15 | — |
| 21 | `CavTank` | 1 | 28 | — |
| 22 | `Cluster` | 0 | — | — |
| 23 | `ComaHeli` | 1 | 14 | — |
| 24 | `Command` | 1 | 14 | — |
| 25 | `Commando` | 1 | 38 | — |
| 26 | `CostalSupport` | 1 | 15 | — |
| 27 | `CostalSupport_artillerie` | 1 | 8 | — |
| 28 | `DEPR` | 0 | — | — |
| 29 | `ElInfRec` | 1 | 54 | — |
| 30 | `ElitInf` | 0 | 4 | — |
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
| 42 | `InSupSqd` | 0 | — | — |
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
| 69 | `squadAT` | 0 | — | — |

**核对结论。**

- 78 个描述符的 `TypeForPoolSelection` 全部在 0..69 内；用到的 61 个、**未用的 9 个**：`0 DEFAULT`、`1 ADATSveh`、`17 AtvehRR`、`18 Atvehicl`、`22 Cluster`、`28 DEPR`、`30 ElitInf`、`42 InSupSqd`、`69 squadAT`。
- `TPoolElement.TypePriority`（335/335 有）用 1..68 的 62 个不同值；未在 `TypePriority` 出现的 8 个是 0、11、19、22、28、42、67、69。
- 交叉：`1,17,18,30` **只出现在 TypePriority、没有描述符**（可能是旧兵种）；`11 AntishipVehicle`、`19 Barge`、`67 TranspHeli` **只出现在描述符、没有 TypePriority**（单边使用）。不要据此断言它们可互换。
- `TransportTypePriority`（155/335）只使用 3 个索引：**3 APC（140 次）、41 IFV（140 次）、67 TranspHeli（149 次）**——这正好说明这套索引是“兵种类型”。

## 6. AI 采购 / 宏动作池的链路（旁证）

| 项 | 数 | 说明 |
|---|---:|---|
| `TMacroActionDescriptor_Attack` | 43 | `PoolModelList` → TPoolModel（Attack 有 107 条 TPoolModel 引用） |
| `TMacroActionDescriptor_Capture` | 50 | 55 条 TPoolModel 引用 |
| `TMacroActionDescriptor_Defense` | 22 | 29 条 |
| `TMacroActionDescriptor_AirStrike` | 19 | 20 条 |
| `TMacroActionDescriptor_Deploy` | 13 | 15 条 |
| `TMacroActionDescriptor_Supply` | 10 | 12 条 |
| `TMacroActionDescriptor_Harass` | 1 | 6 条 |
| `TMacroActionDescriptor_Reco` | 4 | 5 条 |
| `TPoolModel` | 84 | `ModelList` → TPoolElement；`PoolType` 28 个写 2 |
| `TPoolElement` | 335 | `Required`、`Price`、`Nb`、`FixedNb`、`TypePriority`、`TransportTypePriority` |

- `TPoolElement.TypePriority` 里的整数和 `TEnumUnitTypeForPool` 的索引完全同值域（1..68）；例如 `#120565`（`TMacroActionDescriptor_Attack` 120313 的一个 pool）第一个 element 的 `TypePriority` 是 `[50,52,51,21,66,1,38,18,17,65,4,5,40,45,35,43,25,54,61,49,68,47,29]`——按枚举读就是 `[MBT_leger, MBT_moyen, MBT_lourd, CavTank, TankDestr, ADATSveh, Flamethr, Atvehicl, AtvehRR, Support, ATGMheli, ATG_AAhe, GUN_ship, InfAT, FIST, Inf, Commando, Milice, SpecOp, LightInf, infEngi, InfReco, ElInfRec]` 这一串优先兵种；补给宏动作 120315 的 element `TypePriority=[62,13]` = Supply, ArmSupply。
- `TPoolModel` 的入边（引用条数）：Attack 107、Capture 55、Defense 29、AirStrike 20、Deploy 15、Supply 12、Harass 6、Reco 5；另有 `TEugBListPBaseClass.Value` 107 条（通用列表包裹）。这些是**间接旁证**：本类没有任何 ObjectReference 指向 TPoolElement/TPoolModel，不要把这条链算进本类的引用图。
- EXE RTTI 另有 `TIAStratEngine`、`TIAStratEngine_Strategic`、`TIAStratParameters`、`TIAStratThreadManager`、`TQueryOnIAComportementType` 等；`IAStratTacticalResolutionConstantes` 字符串说明存在战略 AI 的常量配置，但这些都不提供 1..16 的成员名。

## 7. 引用关系、覆盖与共享（全库重算）

### 7.1 出边 / 入边

- **出边 0**：5 个字段全是标量/字符串（TableString、UInt16、Int32、Float32、UInt32）。
- **入边 1**：`TModuleSelector.Default` → 78 条，指向 78 个**不同**的描述符（1:1；每个描述符恰被 1 个 selector 引用，没有描述符被 2 个 selector 共用；没有任何其他属性指向它们）。
- **入边 2**：78 个 selector 的入边只有 `Modules['IAStratModule']` 这一条路径（`Modules` 是 List<Map>，`{IAStratModule: -> selector}`）：**4,454** 条。
- 78 个 selector 的入边只有 `Modules['IAStratModule']`；其它字段/其它 controller 0 条；78 个描述符没有其它类引用。

### 7.2 覆盖

| 来源类 | 有 IAStrat 的 / 该类总数 | 引用条数 | 说明 |
|---|---|---:|---|
| `TUniteAuSolDescriptor` | **2,204/2,204** | 2,204 | 全部 `Unit_*`；Factory：车辆 398、支援 323、步兵 294、空军 264、侦察 243、坦克 232、后勤 218、直升机 167、海军 65 |
| `TUniteDescriptor`（`Company_*`） | **2,227/2,227** | 2,227 | 每个公司都有；`Company_X` 与 `Unit_X` 用同一个 selector（2204/2204） |
| `TUniteDescriptor`（`Building_FOB_*`） | **23/23** | 23 | 与 23 个 Company_FOB 一起指向 #34316 → #47212 |
| `TUniteDescriptor`（其它） | **0/391** | 0 | Missile 360、Smoke 14、Fire 8、其它 9（FakeTargetForShowRoom、WargameFireForTestIA、WargameSmokeForTestIA、FireWithHighSpreadProba、BatimentGhost、UniteGhost、WargameGroup、FakeTargetInGeoDB、VictoryPoint 各 1） |

- **全量 4,454 = 2,204 + 2,250**（2,250 = 2,227 Company + 23 Building_FOB）。旧档的 “2,204 个地面单位”只数了 `TUniteAuSolDescriptor`，且这 2,204 里包含空军/直升机/海军，不是纯地面。
- 391 个没有 IAStrat 的 `TUniteDescriptor` 都是 Missile/Smoke/Fire/测试/幽灵实体，不是“缺数据的单位”；别给它们补。

### 7.3 共享统计

- 78 个描述符 ↔ 78 个 selector 是 1:1，但 **selector 被很多单位/公司共享**。引用条数（= 2 × 单位数，除非 FOB）= 每对 Unit+Company 各 1 条；范围 **2（9 个 selector，各 1 对）** 到 **234（1 个 selector，#34474，117 对）**。
- Top（完整 top15 见 JSON `relations.sharing`）：

| 描述符 | selector | 引用数（单位+公司） | 单位数 | Comport | 池名 |
|---:|---:|---:|---:|---:|---|
| `#34474` | `#20927` | 234 | 117 | 3 | `TankDestr` |
| `#34661` | `#21122` | 214 | 107 | 7 | `ArmoReco` |
| `#34576` | `#21035` | 194 | 97 | 3 | `Inf` |
| `#34681` | `#21142` | 194 | 97 | 3 | `APC` |
| `#34449` | `#20900` | 180 | 90 | 4 | `Aamiss` |
| `#34694` | `#21155` | 166 | 83 | 3 | `IFV` |
| `#34765` | `#21228` | 162 | 81 | 3 | `MBT_moyen` |
| `#45362` | `#32463` | 154 | 77 | 10 | `AirSup` |
| `#34430` | `#20879` | 150 | 75 | 1 | `ArtHowit` |
| `#34670` | `#21131` | 142 | 71 | 3 | `MBT_leger` |
| `#43761` | `#30863` | 142 | 71 | 3 | `TranspHeli` |
| `#45274` | `#32376` | 132 | 66 | 12 | `MultFigh` |

- **9 个单对 selector**：`#39811/#26656 ArtHowit (Nora B)`、`#113257/#113255 ArmSupply (HEMTT_E3)`、`#43398/#30493 EscortBoat_CWIS (Chamsuri)`、`#45473/#32574 AirSup (Cheetah C)`、`#43431/#30528 FlagShip_light (Fremantle)`、`#45489/#32590 SEAD (Cheetah D)`、`#41990/#29023 MLRS (TOS-1)`、`#43566/#30665 EscortBoat_AA (Paek Ku 52)`、`#46675/#33776 MultFigh (Mirage F1AZ)`。
- **单位/公司成对同 selector**：2,204/2,204 `Unit_X` 与 `Company_X` 的 `IAStratModule` 相同（0 例外）。FOB：23 Company_FOB + 23 Building_FOB = 46 条都指 #34316。#47212 没有 `Unit_*`。
- **#21184（T-34）**：52 条 = 26 个单位 + 26 个公司；共享它的 26 个单位见 §7.5。
- 公共 filter：78/78 selector 的 `Selection` 都是 `[#34410]`；`#34410` 没有 `Descriptor` 覆盖，条件为 `OR(#47302(ParamId=11,ParamValue=1), #47303(ParamId=11,ParamValue=2))`。要改条件必须克隆 `TModuleSelectorFilter` + 条件对象，别改公共件。

### 7.4 selector 的形状

78 个 `TModuleSelector` 都有且仅有：`ControllerName='IAStratController'`、`InitStage=2`、`Selection=[#34410]`、`Default→descriptor`（无 `_ShortDatabaseName`）。`InitStage` 在 10,918 个 selector 中只出现于这 78 个 IAStrat selector（全 2）。

### 7.5 T-34 全链（`#34723` / selector `#21184`）

| 层 | 对象 | 值 |
|---|---|---|
| 单位 | `Unit_T34_85M` `#19914`（`TUniteAuSolDescriptor`） | 25 条 Modules；`IAStratModule` 在 **1-based 第 22 条**（0-based 21） |
| selector | `#21184`（`TModuleSelector`） | `ControllerName=IAStratController`、`InitStage=2`、`Selection=[#34410]`、`Default=#34723` |
| filter | `#34410` | `Condition=#47305` OR → `#47302` P11=1, `#47303` P11=2；无 Descriptor |
| descriptor | `#34723`（`TIAStratModuleDescriptor`） | `ControllerName=IAStratController`、`InitStage=2`、`ComportementIAStrat=3`、`Fuite_IAStrat=−26.0`、`TypeForPoolSelection=21` → **CavTank** |
| 公司 | `Company_T34_85M` `#53657`（`TUniteDescriptor`） | 8 条 Modules 的第 **7** 条 `IAStratModule` 也是 **#21184** |
| 共享 #21184 | 52 条引用 | 26 个单位 + 26 个公司 |

**共享 #21184 的 26 个单位**：`Unit_AMX_10_RC_Surblindage`、`Unit_AMX_13_Harpon`、`Unit_BMP1_obr_685`、`Unit_Charioteer`、`Unit_FSV101_Scorpion`、`Unit_FV101_Scorpion_ANZ`、`Unit_M24_Chaffee`、`Unit_M41A1_ANZ`、`Unit_M41_JAP`、`Unit_M551_A1`、`Unit_M8_Buford`、`Unit_PT76B_Desant`、`Unit_PT76B_Yug`、`Unit_PT_76B`、`Unit_PT_90`、`Unit_Rooikat_105_SA`、`Unit_Rooikat_76_SA`、`Unit_Scorpion_Light_Tank`、`Unit_T34B`、`Unit_T34_85M`、`Unit_T34_85M1`、`Unit_T_34_NK`、`Unit_T_34_URSS`、`Unit_Type_63_II_CHI`、`Unit_Type_63_I_CHI`、`Unit_Type_82_NK`

（对应 26 个 `Company_*` 公司；#21184 的 Default #34723 不直接被单位引用，所有单位/公司通过 selector 共享它。）

## 8. 怎么用 / 怎么改

**原则：所有原版 selector/描述符都可能被许多单位、公司共享 → 先克隆再改。**

1. **选 donor**：从同兵种（同 `TypeForPoolSelection`，最好也同 `ComportementIAStrat`）找一个原版单位；T-34 可参考的同池单位见 §7.5。
2. **克隆链**：克隆单位（或整条单位链）+ 公司（`Company_X`）；克隆 `TModuleSelector`（#21184）和它的 `Default` 描述符（#34723）。不要原地改 #21184/#34723，也不要改公共 filter #34410。
3. **替换两处槽**：把克隆单位的 `Modules['IAStratModule']` 与克隆公司的同名槽都指向新 selector（原版两者同值；只改一边的后果未测）。
4. **填字段**：`ControllerName=IAStratController`；`InitStage=2`；`TypeForPoolSelection` 用 `TEnumUnitTypeForPool` 0..69 的索引（同兵种 donor）；`ComportementIAStrat` 用同角色 donor 的 1..16（T-34=3）；`Fuite_IAStrat` 保持 −26.0（或按原版缺失例省略）。
5. **验证**：兵工厂/部署 + 遭遇战 AI 对照；变更记录见实验 §10。

**常用兵种对照（从 78 个原版描述符归纳；不是官方枚举名，但池名是枚举原文）：**

| 兵种/角色 | 常用池索引 → 名称 | 常见 Comportement | 例子 |
|---|---|---|---|
| 轻/中/重型坦克 | 50 `MBT_leger` / 52 `MBT_moyen` / 51 `MBT_lourd` | 3 | AMX-30B（50）、Leopard C2（52）、Challenger（51） |
| 骑兵坦克/轻坦 | 21 `CavTank` | 3 | T-34、M41、PT-76、M551、Scorpion |
| 步战/装甲运兵 | 41 `IFV` / 3 `APC` | 3（运输车或为 9） | BMP-1（41）、AMX-13 VTT（3） |
| 步兵类 | 43 `Inf`、49 `LightInf`、45 `InfAT`、44 `InfAA`、25 `Commando`、61 `SpecOp`、68 `infEngi`、54 `Milice` | 3（侦察/特种为 7） | 90 摩步（43）、Rangers（7） |
| 侦察 | 15 `ArmoReco`、59 `Recon`、29 `ElInfRec`、47 `InfReco`、58 `RECOheli` | 7 | AMX-10RC（15）、侦察兵（59）、OH-58（58） |
| 指挥 | 24 `Command`、12 `ArmCmd`、14 `ArmTk`、46 `InfCmd`、23 `ComaHeli` | 5 | 指挥车（24）、BMD-1K（12）、指挥组（46） |
| 炮兵 | 16 `ArtHowit`、55 `MortarUni`、53 `MLRS`、11 `AntishipVehicle` | 1（近程迫击炮/TOS 为 2） | 2S19（16）、BM-21（53）、TOS-1（2） |
| 防空 | 6 `Aamiss`、7 `Aavehicl` | 4 或 6 | Kub（comp 4, pool 6）、Tunguska（comp 6, pool 7） |
| 补给 | 62 `Supply`、13 `ArmSupply`、64 `SupplyHeli`、57 `NavalSupply` | 8（陆上运输车有些为 9） | Ural 补给车（62）、HEMTT（13） |
| 固定翼 | 8 `AirSup`、48 `Interceptor`、56 `MultFigh`、20 `Bomber`、2 `AGM`、9 `AntishipAircraft`、60 `SEAD` | 10/11/12/13 | F-15（comp 10, pool 8）、A-10（comp 11, pool 2）、EA-6B（comp 13, pool 60） |
| 舰船 | 36 `FlagShip`、37 `FlagShip_light`、31/32/33/34 `EscortBoat*`、26/27 `CostalSupport*`、19 `Barge`、57 `NavalSupply` | 14/15/16/8/9 | Kongo（comp 14, pool 36）、Chamsuri（comp 15, pool 33）、Shantou（comp 16, pool 26） |
| 设施 | 63 `SupplyDep` | 缺 | FOB（#47212） |

**社区 mod 的实际写法**（`rd_mod` 的 `.wsd`）：`XJU9_ZTZ_99A_CHI` 的 IAStrat descriptor = `Comportement 3 / Fuite −26.0 / TypeForPoolSelection 51`；`Type_85_IIA_CHI` = `3 / −26 / 52`；`Type_85_III_CHI` = `3 / −26 / 51`；`XJU9_KJ2000_CHI` = `12 / −26 / 56`；`XJU9_FPV_Visual_CHI` = `7 / −26 / 58`。它们都同时写了 selector 和 descriptor 的 `InitStage 2`、`ControllerName IAStratController`。

**不推荐的做法**：直接改 #21184/#34723（会影响 26 对单位/公司）；只改单位不改公司；把 `TypeForPoolSelection` 当自由编号；把 `ControllerName` 改成别的 controller；把 `Selection` 置空来“强制生效”（原版本类没有这种样本）。

## 9. 坑（checklist）

1. **共享原件**：#21184 52 条（26 单位 + 26 公司）；最大 #34474 234 条；9 个 selector 只服务 1 对。先 clone，再改克隆件。
2. **单位 + 公司各有 IAStratModule**：2,204/2,204 对同 selector；只改一边的后果未测。FOB 只有公司+建筑（46 条 → #34316→#47212），无 Unit_*。
3. **“2,204”不是全部**：4,454 条 = 2,204 Unit_* + 2,227 Company_* + 23 Building_FOB_*；391 个 Missile/Smoke/Fire 没有 IAStrat（不是漏数据）。
4. **`TypeForPoolSelection` 是 0 基枚举索引**，只能 0..69；原版用 61 个；**T-34=21 是 CavTank，不是 MBT_moyen**。不要造数。
5. **未用/单边枚举**：0/1/17/18/22/28/30/42/69 没有描述符；1/17/18/30 仍在 TypePriority 出现；11/19/67 只出现在描述符。别推断它们等价。
6. **`ComportementIAStrat` 无官方名**：1..16 全出现、3 最多；本档角色名是群聚推断。缺省只在 FOB #47212 缺失；缺省语义未知。
7. **`Fuite_IAStrat` 恒 −26.0**：76 个有值者全同；不能从数据判断含义；它不是兵种类型（社区 cheat-sheet 的那句话是字段写混，与本库冲突）。
8. **`InitStage` 两边都=2**：全库只有 Fire/Smoke 是 1、IAStrat 是 2；别因为别的类是 1 就改 1，也别只改一边。语义/顺序未测。
9. **`ControllerName` 两边都=IAStratController**；槽名是 `IAStratModule`，类名 `TIAStratModuleDescriptor`；三个不要混。EXE 还有 `IAStratBattleGroupControllerName`，不是本类。
10. **公共 filter #34410** 被 78 个 selector 共用（OR P11=1/2，无 Descriptor）。别改公共件；要变条件就 clone filter+condition。
11. **`TEnumUnitTypeForPool` 是代码 Singleton 枚举**（对象引用图 0 条入边）；`TPoolElement/TPoolModel/TMacroActionDescriptor` 与本类没有直接 ObjectReference 边，只是共享索引。别把 `TEnumUnitTypeForPool` 的 Values 当可写表改。
12. **写回形式**：5 个字段都是标量（可 set_scalar）；但克隆/替换对象和 `Modules` 的 List<Map> 槽需要深克隆/重建，不要只改单一半。
13. **FOB #47212 与 #113257 是特例**：前者 0 Unit_*、缺 2 个字段；后者 id 最大、只 1 个单位+公司、缺 Fuite。克隆时别假定所有 FOB/HEMTT 同形。

## 10. 实验规格（全部 `not_run`；子 Agent 未启动游戏）

| ID | 目的 | 操作（克隆后） | 判读 |
|---|---|---|---|
| **IAStrat-T1** | `TypeForPoolSelection` 是否控制 AI 采购/兵种归类 | 克隆 T-34+公司（selector #21184 + descriptor #34723）：A 原版 21；B 改 53 MLRS；C 改 43 Inf；D 另克隆 ASU-85M 改成 MBT donor（comp 3 / pool 51）。同图同 AI 难度、同 deck、固定种子的 AI 对 AI 遭遇战 ≥3 局 | B/C/D 出现相应兵种池的购买/部署变化（ASU-85M 开局即买）→ 直证；无变化 → 该字段在此模式未被消费或需与 Comportement 同时匹配 |
| **IAStrat-T2** | `ComportementIAStrat` 是否决定 AI 行为 | 克隆 T-34 链，只改 Comportement：A=3、B=7 侦察、C=10 制空、D=11 对地；AI 对 AI | B/C/D 的 AI 用法向对应角色靠拢（B 多探路/避战、C/D 少买）→ 行为开关；无差异 → 可能遗留或仅影响部分模式 |
| **IAStrat-T3** | `Fuite_IAStrat` 的含义 | 克隆 T-34 链：A=−26、B=0、C=+26、D=删字段；E=给 FOB #47212 克隆补 −26。AI 对 AI 遭遇战 + Army General（可测时） | B/C 有剂量反应 → 阈值/偏移；D 同低值 → 可省；都无差异 → 可能未在该模式消费 |
| **IAStrat-T4** | 单位侧 vs 公司侧谁算数 | 克隆 T-34+公司：A 只改单位侧 selector（pool 53 / comp 7 新 selector）、B 只改公司侧、C 两侧都改、D 都不改 | 哪边改变有效 → 哪边权威；都要改 → 两处都读/需一致；都无效 → 可能读别处预计算 |
| **IAStrat-T5** | `InitStage` / `ControllerName` 一致性 | 克隆 T-34 链：A 两边 InitStage 2→1、B 只 selector 改 1、C 只 descriptor 改 1、D 两边删；E 两边 ControllerName 改 IAStratBattleGroupController/FlagsController、F 只改 descriptor 的 ControllerName。逐组加载+部署 | 能加载且行为不变 → InitStage 非必需；单边改即崩/不生效 → 必须一致；controller 不能乱填 |
| **IAStrat-T6** | 缺失字段与边界值 | A FOB #47212 克隆补 Comportement 3/Fuite −26；B HEMTT #113257 克隆补 Fuite −26；C 删 T-34 的 Comportement；D Comportement=0；E=17；F TypeForPoolSelection=0/1/69/70 | 缺失/0 被当合法默认 → 可省；越界崩溃/冻结 → 枚举封闭性验证 |
| **IAStrat-T7** | 9 号组与角色推断 | A M77 Oganj（#39226，comp 9 / pool 53）改 comp=1；B 改 pool=16 ArtHowit；C Alvis Stalwart（#35077，comp 9 / pool 3 APC）改 comp=8 | comp=1 的 M77 被正常当炮兵 → 9 组混入是历史误分；Alvis 改 8 无变化 → 9 组更接近补给/运输 |

完整 `what`/`result` 字段见 JSON `tests[]`；`status` 一律 `not_run`。

## 11. 未知项 / 开放问题

- `ComportementIAStrat` 的 16 个**官方枚举成员名/语义**：EXE 只有 `TComportementIAStrat::Type` 类型、无成员名；NDF 只有数字；本档 1≈炮兵…16≈岸防 是群聚推断。
- `Fuite_IAStrat` 到底是什么量（阈值、士气/评分偏移、权重、距离？），为何恒 −26.0；是战略 battle-group 撤退还是战术逃跑；0/正值会怎样。
- 单位侧与公司侧各有一条 IAStratModule（原版同 selector）：AI 实际读哪一侧？只改一边会怎样？
- `InitStage=2` 的语义/顺序；为什么 selector 与 descriptor 都写；去掉/改 1 的后果。
- 缺失字段的默认值：FOB #47212 无 Comportement/Fuite、#113257 无 Fuite——默认 0、跳过逻辑还是继承默认？
- 9 号组为何混入 M77 Oganj / M87 Orkan / Nora B（MLRS/SPG 与运输/登陆艇同组）；1 vs 2 都含 MortarUni / MLRS，区分是什么？
- 9 个未用枚举是否废弃；1/17/18/30 在 TypePriority 出现、11/19/67 只在描述符出现，说明什么？
- Comportement 与 TypeForPoolSelection 是否要求一致（例如 comp 3 配 CavTank 还是 MBT）；只改一个会不会被另一个覆盖？
- 这两个字段只影响战略层采购/编池，还是也影响战术层站位/交战？`TIAStratEngine` 的消费边界没有代码级证据。
- Steam 用户改 ASU-85M 的 IAStrat 后 AI 开局就买它——到底改的是哪个字段/是否整段替换，帖子没有说。
- 新增自定义单位能否用 9 个未用池枚举、AI 是否认识。
- `Fuite` 的 −26.0 是否与 `TIAStratParameters` 或 `WithdrawalFactor` 等常量配套；目前无代码/文档。

## 12. 来源 / 证据索引

- `docs/modules/DEEP_PLAN.md` §0–§2（深度标准与验收）
- `data/reports/schema_reference.json:10489` 起 › `TIAStratModuleDescriptor`（objects 78；ControllerName 78、InitStage 78、TypeForPoolSelection 78、ComportementIAStrat 77、Fuite_IAStrat 76）
- `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…dc2c8`；本轮全量重算）
- `docs/modules/05-identity-logic.md:181–196`（旧浅层 TIAStrat 节）；`docs/modules/00-overview.md:46`；`docs/UNIT_AUTHORING_GUIDE.md:229,244`；`docs/NDF_DATA_GRAMMAR.md:229–259`；`docs/UNIT_SCHEMA.md:336`
- `docs/modules/deep/TModuleSelector.md:135,214,235,257`；`docs/modules/deep/TCompanyUnitModuleDescriptor.md:155,195,293`；`docs/modules/COVERAGE.md:99`；`docs/modules/NEEDS_USER.md:28,123–127`
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:78`（IAStratModule 4,454）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/*.unit.wsd`（ZTZ99A、ZTQ15、KJ2000、J20、FPV、Type 85 IIA/III 的 IAStrat 文本）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`、`decks.md`：grep IAStrat/Comportement/Fuite/TypeForPool **无命中**（未覆盖本类）
- `archive/research/rd_mod-src/development/docs/*.md`：grep IAStrat 仅 `DATA_MODEL.md` 一处列槽
- `archive/shelved/reverse_engineering/re_rtti.txt:7188–7189,7192–7193,7209,8118–8119,11924–11929,11979–11982`（TComportementIAStrat / TIAStratModule_* / TEnumUnitTypeForPool / TPoolElement / TPoolModel）
- WarGame3.exe（30,103,040 B，SHA-256 `fe70e785…2ecde`）只读 ASCII/RTTI/反汇编扫描
- 社区：https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/ （Modding AI and game speed）；https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets （fuite / IA comportement 段，注意与数据冲突）；https://steamsolo.com/guide/the-ai-cheats-details-wargame-red-dragon/ （The AI Cheats!!!）
- 尝试取 `https://docs.google.com/document/d/1rRjeQjR8mwfssOEpy56_waRjL2MT1GtsP-Mh1uhnhqI/…`（TK3600 指向的 deciphered AI code guide）与 grep.app 搜索均超时/被拦，未取得原文（2026-12-21）
- 旧审计：`archive/shelved/docs/COMPONENT_AUDIT.md:195`；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:178`；`archive/shelved/bigmek_data/schema/component_audit.json › details.TIAStratModuleDescriptor`（旧 zh_class “AI策略模块”、numeric_range 2..68 / 1..16 / −26）
- 完整 23 条来源与 21 条 evidence 见 JSON `sources[]` / `evidence[]`

## 附录 A：78 个实例全表（按 descriptor id）

单位数 = 共享该 selector 的 `TUniteAuSolDescriptor` 数；引用数 = 单位 + 公司（FOB 例外：#47212 是 23 公司 + 23 建筑 = 46，单位 0）。`—` = 字段缺失。

| 描述符 | selector | Comport | Fuite | 池索引 | 池名（枚举） | 单位数 | 引用数 | 单位样例 |
|---:|---:|---:|---:|---:|---|---:|---:|---|
| `#34430` | `#20879` | 1 | -26.0 | 16 | `ArtHowit` | 75 | 150 | Unit_152mm_SpGH_Dana, Unit_2S19_MstaS |
| `#34449` | `#20900` | 4 | -26.0 | 6 | `Aamiss` | 90 | 180 | Unit_2K12_Kub, Unit_9K33M3_Romb |
| `#34457` | `#20909` | 6 | -26.0 | 7 | `Aavehicl` | 63 | 126 | Unit_2K22M_Tunguska_M, Unit_2K22_Tunguska |
| `#34474` | `#20927` | 3 | -26.0 | 66 | `TankDestr` | 117 | 234 | Unit_2S15_Norov, Unit_AMX_10_P_HOT |
| `#34500` | `#20954` | 1 | -26.0 | 55 | `MortarUni` | 19 | 38 | Unit_2S23_Nona_SVK, Unit_2S9_Nona |
| `#34550` | `#21004` | 5 | -26.0 | 46 | `InfCmd` | 21 | 42 | Unit_2eme_REP, Unit_ANZ_CMD_Squad |
| `#34562` | `#21019` | 7 | -26.0 | 29 | `ElInfRec` | 27 | 54 | Unit_2eme_REP_FAMAS, Unit_ANZ_Scouts |
| `#34570` | `#21027` | 3 | -26.0 | 49 | `LightInf` | 25 | 50 | Unit_75_Highlanders, Unit_ATGM_Dragon |
| `#34576` | `#21035` | 3 | -26.0 | 43 | `Inf` | 97 | 194 | Unit_90_Motorstrelki, Unit_ANZ_90_Commando |
| `#34661` | `#21122` | 7 | -26.0 | 15 | `ArmoReco` | 107 | 214 | Unit_AMX13_FL12_NL, Unit_AMX_10_RC |
| `#34670` | `#21131` | 3 | -26.0 | 50 | `MBT_leger` | 71 | 142 | Unit_AMX13_FL15_NL, Unit_AMX_30B |
| `#34681` | `#21142` | 3 | -26.0 | 3 | `APC` | 97 | 194 | Unit_AMX13_VTT, Unit_AMX_PRI_NL |
| `#34694` | `#21155` | 3 | -26.0 | 41 | `IFV` | 83 | 166 | Unit_AMX_10_P, Unit_BMD1P_URSS |
| `#34723` | `#21184` | 3 | -26.0 | 21 | `CavTank` | 26 | 52 | Unit_AMX_10_RC_Surblindage, Unit_AMX_13_Harpon |
| `#34765` | `#21228` | 3 | -26.0 | 52 | `MBT_moyen` | 81 | 162 | Unit_AMX_30Brennus, Unit_AMX_32 |
| `#34818` | `#21281` | 8 | -26.0 | 62 | `Supply` | 28 | 56 | Unit_AMX_PRVR_NL, Unit_Alvis_Stalwart |
| `#34852` | `#21325` | 3 | -26.0 | 45 | `InfAT` | 29 | 58 | Unit_ANZ_MILAN, Unit_ATGM_Milan_F1 |
| `#34859` | `#21333` | 3 | -26.0 | 35 | `FIST` | 27 | 54 | Unit_ANZ_MRAAW, Unit_B10_UNITA_SA |
| `#34866` | `#21342` | 7 | -26.0 | 61 | `SpecOp` | 22 | 44 | Unit_ANZ_NZSAS, Unit_Erikoisrajajaakari |
| `#34873` | `#21350` | 3 | -26.0 | 68 | `infEngi` | 17 | 34 | Unit_ANZ_Pioniers, Unit_Assault_Engineers |
| `#34881` | `#21359` | 3 | -26.0 | 44 | `InfAA` | 49 | 98 | Unit_ANZ_RBS70, Unit_ANZ_Redeye |
| `#34893` | `#21373` | 3 | -26.0 | 25 | `Commando` | 33 | 66 | Unit_ANZ_SASR, Unit_CHI_90_Sword |
| `#34907` | `#21390` | 3 | -26.0 | 65 | `Support` | 61 | 122 | Unit_AR59_M40A1_ITA, Unit_AR76_FIROS_ITA |
| `#34916` | `#21400` | 5 | -26.0 | 24 | `Command` | 50 | 100 | Unit_AR76_CMD_ITA, Unit_ASLAV_C |
| `#34923` | `#21407` | 7 | -26.0 | 59 | `Recon` | 36 | 72 | Unit_AR76_Carabineri_ITA, Unit_AR76_reco_ITA |
| `#35022` | `#21513` | 7 | -26.0 | 47 | `InfReco` | 6 | 12 | Unit_ATGM_Dragon_II, Unit_CAN_Scouts |
| `#35063` | `#21556` | 5 | -26.0 | 12 | `ArmCmd` | 35 | 70 | Unit_Achzarit_Pikud, Unit_BMD1K_URSS |
| `#35077` | `#21571` | 9 | -26.0 | 3 | `APC` | 31 | 62 | Unit_Alvis_Stalwart_ANZ, Unit_Alvis_Stalwart_UK |
| `#35139` | `#21638` | 1 | -26.0 | 11 | `AntishipVehicle` | 6 | 12 | Unit_BAL_SSM, Unit_Berliet_Exocet |
| `#35151` | `#21650` | 1 | -26.0 | 53 | `MLRS` | 40 | 80 | Unit_BM21_GRAD, Unit_BM27_RDA |
| `#35837` | `#22352` | 3 | -26.0 | 54 | `Milice` | 17 | 34 | Unit_Burgermag_SA, Unit_CHI_Reserve |
| `#35853` | `#22369` | 3 | -26.0 | 51 | `MBT_lourd` | 53 | 106 | Unit_C1_Ariete_ITA, Unit_Challenger_1 |
| `#35884` | `#22401` | 2 | -26.0 | 55 | `MortarUni` | 27 | 54 | Unit_CAN_Bison_81mm, Unit_K242_ROK |
| `#36058` | `#22610` | 5 | -26.0 | 14 | `ArmTk` | 28 | 56 | Unit_CMD_AMX30B, Unit_CMD_Centurion_5_2 |
| `#36569` | `#23151` | 9 | -26.0 | 62 | `Supply` | 4 | 8 | Unit_FAP_2026A, Unit_FAP_2832A |
| `#36581` | `#23164` | 8 | -26.0 | 13 | `ArmSupply` | 8 | 16 | Unit_FIAT_6602_ITA, Unit_HEMTT |
| `#36939` | `#23549` | 3 | -26.0 | 38 | `Flamethr` | 9 | 18 | Unit_FlammPz_TO55, Unit_KM132_ROK |
| `#37819` | `#24565` | 3 | -26.0 | 46 | `InfCmd` | 2 | 4 | Unit_Komandno_odeljenje, Unit_Komentojoukkue |
| `#38331` | `#25113` | 6 | -26.0 | 6 | `Aamiss` | 5 | 10 | Unit_Lvrbv_701, Unit_NM_195 |
| `#39226` | `#26008` | 9 | -26.0 | 53 | `MLRS` | 2 | 4 | Unit_M77_Oganj, Unit_M87_Orkan |
| `#39811` | `#26656` | 9 | -26.0 | 16 | `ArtHowit` | 1 | 2 | Unit_Nora_B |
| `#41990` | `#29023` | 2 | -26.0 | 53 | `MLRS` | 1 | 2 | Unit_TOS1_Buratino |
| `#43380` | `#30473` | 9 | -26.0 | 31 | `EscortBoat` | 2 | 4 | Unit_Barge_OTAN, Unit_Barge_PACT |
| `#43398` | `#30493` | 15 | -26.0 | 33 | `EscortBoat_CWIS` | 1 | 2 | Unit_Chamsuri |
| `#43410` | `#30505` | 16 | -26.0 | 26 | `CostalSupport` | 3 | 6 | Unit_Combat_Boat, Unit_Shantou |
| `#43420` | `#30515` | 15 | -26.0 | 31 | `EscortBoat` | 8 | 16 | Unit_Donghae, Unit_Nanuchka_III |
| `#43431` | `#30528` | 14 | -26.0 | 37 | `FlagShip_light` | 1 | 2 | Unit_Fremantle |
| `#43444` | `#30542` | 14 | -26.0 | 36 | `FlagShip` | 10 | 20 | Unit_Hatsuyuki, Unit_Kongo |
| `#43452` | `#30550` | 16 | -26.0 | 27 | `CostalSupport_artillerie` | 3 | 6 | Unit_Howitzer, Unit_PC_Chong_ju |
| `#43462` | `#30560` | 15 | -26.0 | 34 | `EscortBoat_antiship` | 3 | 6 | Unit_Komar, Unit_Osa |
| `#43482` | `#30580` | 9 | -26.0 | 19 | `Barge` | 2 | 4 | Unit_LCM_8, Unit_Type_068_Yuqing |
| `#43490` | `#30588` | 8 | -26.0 | 57 | `NavalSupply` | 2 | 4 | Unit_LCU1610, Unit_Muna |
| `#43566` | `#30665` | 15 | -26.0 | 32 | `EscortBoat_AA` | 1 | 2 | Unit_Paek_Ku_52 |
| `#43707` | `#30807` | 3 | -26.0 | 4 | `ATGMheli` | 25 | 50 | Unit_A109_CM_ITOW_ITA, Unit_AH64_NL |
| `#43714` | `#30815` | 7 | -26.0 | 58 | `RECOheli` | 45 | 90 | Unit_A109_EOA_1_ITA, Unit_A109_EOA_2_ITA |
| `#43733` | `#30834` | 3 | -26.0 | 39 | `GUN_AAsh` | 14 | 28 | Unit_A129_Mangusta_CBT_ITA, Unit_AH1_Cobra_Sidewinder |
| `#43741` | `#30843` | 3 | -26.0 | 40 | `GUN_ship` | 51 | 102 | Unit_A129_Mangusta_ITA, Unit_AH1_Cobra |
| `#43751` | `#30853` | 8 | -26.0 | 64 | `SupplyHeli` | 26 | 52 | Unit_AB204B_Cargo_NL, Unit_AS332_NOR |
| `#43761` | `#30863` | 3 | -26.0 | 67 | `TranspHeli` | 71 | 142 | Unit_AB204B_NL, Unit_AS565_Panther_FR |
| `#43848` | `#30949` | 3 | -26.0 | 5 | `ATG_AAhe` | 6 | 12 | Unit_AH1W_Super_Cobra, Unit_Ka_50 |
| `#43896` | `#30997` | 3 | -26.0 | 10 | `AntishipHelicopter` | 8 | 16 | Unit_AS_332F_Super_Puma, Unit_AS56MBPanther |
| `#43944` | `#31047` | 5 | -26.0 | 23 | `ComaHeli` | 16 | 32 | Unit_Alouette_III_CMD_SA, Unit_CMD_Lynx_AH1 |
| `#45207` | `#32310` | 11 | -26.0 | 2 | `AGM` | 30 | 60 | Unit_A10_Thunderbolt_II, Unit_A4M_Skyhawk_II |
| `#45220` | `#32324` | 11 | -26.0 | 56 | `MultFigh` | 7 | 14 | Unit_A37B_ROK, Unit_Cheetah_D2_SA |
| `#45231` | `#32334` | 12 | -26.0 | 2 | `AGM` | 2 | 4 | Unit_A4K_Kahu_ANZ, Unit_A4K_Skyhawk_ANZ |
| `#45257` | `#32359` | 13 | -26.0 | 60 | `SEAD` | 18 | 36 | Unit_A4N_Ayit, Unit_EA6_Prowler |
| `#45265` | `#32367` | 11 | -26.0 | 20 | `Bomber` | 56 | 112 | Unit_A4_Skyhawk_II, Unit_A6_Intruder |
| `#45274` | `#32376` | 12 | -26.0 | 56 | `MultFigh` | 66 | 132 | Unit_A5I_Nanchang_NK, Unit_AV8B_Harrier_II |
| `#45283` | `#32385` | 12 | -26.0 | 9 | `AntishipAircraft` | 10 | 20 | Unit_A5_Nanchang_NK, Unit_CF18_ASW |
| `#45292` | `#32394` | 11 | -26.0 | 9 | `AntishipAircraft` | 4 | 8 | Unit_A6F_Intruder, Unit_F104_Starfighter |
| `#45362` | `#32463` | 10 | -26.0 | 8 | `AirSup` | 77 | 154 | Unit_Avia_S105, Unit_CF18 |
| `#45465` | `#32566` | 12 | -26.0 | 8 | `AirSup` | 2 | 4 | Unit_Carver_SA, Unit_Mirage_III_CZ_SA |
| `#45473` | `#32574` | 11 | -26.0 | 8 | `AirSup` | 1 | 2 | Unit_Cheetah_C_SA |
| `#45489` | `#32590` | 11 | -26.0 | 60 | `SEAD` | 1 | 2 | Unit_Cheetah_D_SA |
| `#45649` | `#32750` | 10 | -26.0 | 48 | `Interceptor` | 4 | 8 | Unit_F14_Tomcat, Unit_F14_Tomcat_Army |
| `#46675` | `#33776` | 10 | -26.0 | 56 | `MultFigh` | 1 | 2 | Unit_Mirage_F1AZ_SA |
| `#47212` | `#34316` | — | — | 63 | `SupplyDep` | 0 | 46 | — |
| `#113257` | `#113255` | 8 | — | 13 | `ArmSupply` | 1 | 2 | Unit_HEMTT_E3 |

## 附录 B：只读复核入口

```powershell
python core\ndf_explore.py props TIAStratModuleDescriptor
python core\ndf_explore.py class-objs TIAStratModuleDescriptor --limit 80
python core\ndf_explore.py object 34723 --depth 1
python core\ndf_explore.py object 21184 --depth 2
python core\ndf_explore.py object 125806 --depth 1   # TEnumUnitTypeForPool.Values (70)
```

复核要点：`TIAStratModuleDescriptor` 78 个对象；5 个属性；`#21184.Default=#34723`；`#34410→#47305→#47302/#47303`；`ModuleSelector.Default` 入边 78 = 描述符数；`Modules['IAStratModule']` 入边 4,454 = 2,204 + 2,250。完整统计脚本在 JSON `data_snapshot` 里给出基准哈希，可重算。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://grep.app 与 Google Docs（TK3600 指向的 deciphered AI code guide）尝试取原文均超时/被拦，未取得（2026-12-21）
