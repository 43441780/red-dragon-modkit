# TEugBInteger · EUG-B 整数（深度档案）

> 状态 `needs_test` · 置信度：结构/计数 **确定**，运行时用途 **推测** · 作者 `deep-eugbinteger` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / 126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json` + `archive/shelved/reverse_engineering/re_rtti.txt` + `data/orig/WarGame3.exe.orig` 只读名串
> **没有启动游戏、没有改 NDF；`tests` 全部是 `not_run` 的实验规格。** 同源 JSON：`data/modules/deep/TEugBInteger.json`（字段/数组更全，含 30 个实例与 23 条入边逐项）。

## 0. 一句话

**TEugB* 动态值家族的 32 位有符号整数叶子：30 个实例只声明 `Value:Int32`（29 个有值、#123121 是空对象），17 个 top-level 恰好各有唯一 `$/GFX/Everything/<Name>` 导出名，13 个非 top 只作 TEugB dico 的 key 与默认压制恢复曲线的数值；它是全局命名常量/默认值表，不是单位模块，没有任何非 TEugB 字段引用它。**

| 项 | 值 |
|---|---|
| class_id / 声明属性 | **367** / 1 个：`Value`（prop_id **1987**，Int32，0x02 内联） |
| 实例 | **30**（29 有值；`#123121` 是 0 属性空对象）；按数量排 95/375 |
| 值域 | 1 – 86400；23 个不同值；1×3、2×3、4×2、5×2，其余 19 个值各 ×1；无显式 0 / 负数 |
| top-level / EXPR 导出 | **17 / 17**（top-level ⇔ 恰一条导出；13 个非 top 无导出） |
| 入边 / 出边 | **23** 条，来自 6 个 source 对象（dico 15 个 key + list 8 个元素）/ **0** |
| 非 TEugB 入边 | **0**；17 个导出常量中 12 个入度 0（纯常量）、5 个共享；30 个实例中 18 个有入边 |
| T-34 闭包 | 295 个对象 / 107 个类，**TEugB* = 0**（但 #47511/#47335 的内联值逐值相同） |
| 家族 | TEugB* 6 类 / **2,882** 对象；top = export = 2,846 |

## 1. 它是什么

### 1.1 TEugB* 家族与类号

`TEugBInteger` 的 RTTI 名是 `.?AVTEugBInteger@Eugen@@`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L371），与 `TEugBBase@Eugen`（L354）、`TEugBBoolean`、`TEugBFloat`、`TEugBWideString`、`TEugBListPBaseClass`、`TEugBDicoPBaseClass` 等同属 Eugen 的动态值（variant）家族。`everything.ndfbin` 里实际实例化的只有 6 类：

| 类 | class_id | 实例 | top-level | EXPR 导出 |
|---|---:|---:|---:|---:|
| TEugBWideString | 366 | 2660 | 2659 | 2659 |
| **TEugBInteger** | 367 | 30 | 17 | 17 |
| TEugBFloat | 369 | 3 | 1 | 1 |
| TEugBListPBaseClass | 370 | 187 | 167 | 167 |
| TEugBBoolean | 371 | 1 | 1 | 1 |
| TEugBDicoPBaseClass | 374 | 1 | 1 | 1 |
| **合计** | | **2882** | **2846** | **2846** |

- 同号段 366–374 里夹着 3 个**非** TEugB 的枚举单例：`TEnumResourceList`(368)、`TEnumAlertMessageType`(372)、`TEnumUnitTypeForPool`(373)，各 1 个对象（#123124 / #125790 / #125806）。
- RTTI 里另有约 28 个 TEugB* 名称（`TEugBBase`、`TEugBInteger64`、`TEugBUnsigned`、`TEugBString`、`TEugBFloat2/3/4`、`TEugBListInt/Float/String`、`TEugBInt2/3/4`、`TEugBPBaseClass`、`TEugBPairPBaseClass`、…）和 `TEugBMutable*` 可变变体；**NDF 0 实例**。TEugBBase 本身也没有 NDF class。
- 结构上：标量叶子（Integer/Float/Boolean/WideString）+ 容器（ListPBaseClass / DicoPBaseClass，元素是 `refptr<TEugBBase>`/`TBaseClass`）。实测 `TEugBListPBaseClass.Value` 的 387 个元素可指向 6 种类（TUnitSpawnInfos、TPoolModel、TEugBListPBaseClass、TEugBInteger、TEugBFloat、TEugBWideString）。`TEugBInteger` 只是其中**整数叶子**的一类。
- 家族深档：[TEugBWideString](TEugBWideString.md)（2660 实例）、[TEugBListPBaseClass](TEugBListPBaseClass.md)（187 实例，含 dico 与 #125794 的逐项拆解）。

### 1.2 Schema 与 `Value` 的物理形态

- `n.classes.index('TEugBInteger') = 367`；唯一声明属性 `prop_id = 1987`、名 `Value`、实例类型 **0x02 Int32**（4 字节有符号内联）。`schema_reference.json`：objects 30、used 29、total 30、fill 0.967、samples `['1','2','48']`。
- **29/30 有值**；`#123121` 是唯一 `props=[]` 的 0 属性对象（不是 `Value=0`，也不是空列表）。其余 29 个只含 `Value` 一个属性，没有 `T_UNSET`、没有额外属性。
- **0 个出向 ObjectReference**：30/30 个对象没有 List/MapList/Map 值，没有任何属性指向别的对象；是整棵 TEugB 值树里的**纯叶子**。没有 `ClassNameForDebug`、没有 ControllerName / _ShortDatabaseName / 槽名。
- 值：23 个不同值；min 1、max 86400、sum 90,803、mean 3,131.14。频率 `1×3、2×3、4×2、5×2`，其余 19 个值各 ×1。**没有显式 0、没有负数**（不要把“非负”当成 UInt32；schema 是 Int32）。
- `#123121` 缺值 → 资源枚举第 1 项 `Resource_CommandPoints` + `TModernWarfareResourcesAccesser` 的 Political=1 / Moral=2 令我们**强推断它读作 0**（详见 §2.1）；但缺失与显式 0 是否等价未测。

### 1.3 EXPR 导出：top-level 才有名字

EXPR 树共 **15,874** 条路径、全部唯一。本类 **17 条导出 = 17 个 top-level 对象**（无重复、无遗漏，13 个非 top 无导出）。全部以 `$/GFX/Everything/` 开头，按 id 顺序：

| id | Value | EXPR 名（省略 `$/GFX/Everything/`） |
|---|---:|---|
| 123121 | — | `Resource_CommandPoints` |
| 123122 | 1 | `Resource_PoliticPoints` |
| 123123 | 2 | `Resource_MoralPoints` |
| 123125 | 48 | `RealisationPhaseTickCount` |
| 123126 | 86400 | `RealisationPhaseSimulatedTimeDurationInSeconds` |
| 123127 | 3000 | `Cadavre_Duration_Default` |
| 123128 | 1 | `DeploiementPhase` |
| 123129 | 2 | `CommandPhase` |
| 123130 | 3 | `CampDynEnvoiOrdrePhase` |
| 123131 | 4 | `CampDynRealisationPhase` |
| 123132 | 5 | `CampDynInitPhase` |
| 125785 | 1 | `BoneOperator_Translate` |
| 125786 | 2 | `BoneOperator_PreRotate` |
| 125787 | 4 | `BoneOperator_PostRotate` |
| 125791 | 800 | `DefaultSuppressionDamages` |
| 125792 | 300 | `DefaultValueToGetStunned` |
| 125793 | 5 | `DefaultStunDamagesRegen` |

- 同一不变量在全家族成立：6 类 top-level 合计 **2,846 = 2,846 条导出**（WideString 2659、Integer 17、Float 1、List 167、Boolean 1、Dico 1）。非 top 36 个全部无导出。
- **EXPR 路径不是 ObjectReference**：它是按 oid 登记的名字（旁路注册表）。12 个导出的入度是 0 却仍有名字；13 个非 top 无名字却确实被 dico/列表引用。判断一个整数有没有被用，要同时看 入边 和 EXPR。
- 解析法：`EXPR` 是 `(u32 token, u32 oid, u32 child_count, child_count×u32 relative_offset[])` 的树，token → `n.trans`；与 [audit_j20_native.py:93–116](../../../archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py) 同法。**EXE 里 17 个导出全名 0 命中**（只有 5 个阶段名是更长 C++ 枚举名的子串）→ 没有从名串定位到消费者。

### 1.4 30 个实例的 4 个 id 区块

| 区块 | id 范围 | 数量 | 同区夹着的其它对象 | 角色 |
|---|---|---:|---|---|
| A | 123121–123132 | 11 | #123124 `TEnumResourceList`；#123133 `TEugBFloat 1.0` | 资源/阶段/时长/残骸默认等命名常量；前 5 个还当 dico key |
| B | 125785–125793 | 6 | #125788 `TEugBBoolean True`；#125789 位置描述符；#125790 枚举；#125794 曲线父列表；#125800/#125802 Float；#125806 枚举 | BoneOperator、伤害/眩晕默认；紧邻 #125794 |
| C | 125801–125805 | 4 | #125794 父列表、#125795–#125799 子列表、#125800/#125802 Float | 匿名：dico key10 + 默认曲线的 x（10/30/40/50） |
| D | 125938–125955 | 9 | #125932 dico、#125933–#125956 外层列表（去掉 key） | 匿名：仅 dico key 6..9,11,14,12,13,15 |

## 2. 30 个实例逐组拆解

按实际角色互斥分 5 组（30 = 12+5+1+3+9）：

| 组 | 数 | top | 入边条数 | ids |
|---|---:|---|---:|---|
| 纯命名导出常量（0 入边） | 12 | 12 top | 0 | `123121, 123125, 123126, 123127, 123128, 123129, 125785, 125786, 125787, 125791, 125792, 125793` |
| 命名导出常量 + dico key（1..5） | 5 | 5 top | 8 | `123122, 123123, 123130, 123131, 123132` |
| dico key10 + 曲线 x | 1 | 0 | 2 | `125801` |
| 仅曲线 x（匿名） | 3 | 0 | 3 | `125803, 125804, 125805` |
| 仅 dico key（匿名） | 9 | 0 | 9 | `125938, 125940, 125942, 125944, 125947, 125949, 125951, 125953, 125955` |

### 2.1 全部 30 个实例（按 id）

| id | Value | 导出名（EXPR 末段） | top | 入度 | roles（机器可读） | 语义 / 共享 |
|---:|---:|---|---|---:|---|---|
| 123121 | — | `Resource_CommandPoints` | T | 0 | named_export | Resource_CommandPoints（推断 0；枚举第 1 项） |
| 123122 | 1 | `Resource_PoliticPoints` | T | 3 | named_export, dico_key_1, pair_x_1_125795, pair_y_1_125797 | Resource_PoliticPoints=1；dico key1；曲线 (1,0.2) 的 x 与 (30,1) 的 y |
| 123123 | 2 | `Resource_MoralPoints` | T | 2 | named_export, dico_key_2, pair_y_2_125798 | Resource_MoralPoints=2；dico key2；曲线 (40,2) 的 y |
| 123125 | 48 | `RealisationPhaseTickCount` | T | 0 | named_export | RealisationPhaseTickCount=48（=#18631.GameTimeDurationInFrames） |
| 123126 | 86400 | `RealisationPhaseSimulatedTimeDurationInSeconds` | T | 0 | named_export | RealisationPhaseSimulatedTimeDurationInSeconds=86400（=#18631.RealTimeDurationInSeconds） |
| 123127 | 3000 | `Cadavre_Duration_Default` | T | 0 | named_export | Cadavre_Duration_Default=3000（=3 个残骸模块的 CadavreDuration） |
| 123128 | 1 | `DeploiementPhase` | T | 0 | named_export | DeploiementPhase=1（=#18573.GamePhaseType） |
| 123129 | 2 | `CommandPhase` | T | 0 | named_export | CommandPhase=2（=#18572.GamePhaseType；#18571.InitPhaseType） |
| 123130 | 3 | `CampDynEnvoiOrdrePhase` | T | 2 | named_export, dico_key_3, pair_y_3_125799 | CampDynEnvoiOrdrePhase=3（=#18630.GamePhaseType）；dico key3；曲线 (50,3) 的 y |
| 123131 | 4 | `CampDynRealisationPhase` | T | 1 | named_export, dico_key_4 | CampDynRealisationPhase=4（=#18631.GamePhaseType）；dico key4 |
| 123132 | 5 | `CampDynInitPhase` | T | 1 | named_export, dico_key_5 | CampDynInitPhase=5（=#18629.GamePhaseType；#18628.InitPhaseType）；dico key5 |
| 125785 | 1 | `BoneOperator_Translate` | T | 0 | named_export | BoneOperator_Translate=1（疑似位标志） |
| 125786 | 2 | `BoneOperator_PreRotate` | T | 0 | named_export | BoneOperator_PreRotate=2（疑似位标志） |
| 125787 | 4 | `BoneOperator_PostRotate` | T | 0 | named_export | BoneOperator_PostRotate=4（疑似位标志） |
| 125791 | 800 | `DefaultSuppressionDamages` | T | 0 | named_export | DefaultSuppressionDamages=800（=145/152 Common 的 MaxSuppressionDamages） |
| 125792 | 300 | `DefaultValueToGetStunned` | T | 0 | named_export | DefaultValueToGetStunned=300（=145/152 Common 的 StunDamagesToGetStunned） |
| 125793 | 5 | `DefaultStunDamagesRegen` | T | 0 | named_export | DefaultStunDamagesRegen=5（=147/152 Common 的 StunDamagesRegen） |
| 125801 | 10 | — | F | 2 | dico_key_10, pair_x_10_125796 | dico key10；曲线 (10,0.5) 的 x |
| 125803 | 30 | — | F | 1 | pair_x_30_125797 | 曲线 (30,1) 的 x |
| 125804 | 40 | — | F | 1 | pair_x_40_125798 | 曲线 (40,2) 的 x |
| 125805 | 50 | — | F | 1 | pair_x_50_125799 | 曲线 (50,3) 的 x |
| 125938 | 6 | — | F | 1 | dico_key_6 | dico key6（仅 dico） |
| 125940 | 7 | — | F | 1 | dico_key_7 | dico key7（仅 dico） |
| 125942 | 8 | — | F | 1 | dico_key_8 | dico key8（仅 dico） |
| 125944 | 9 | — | F | 1 | dico_key_9 | dico key9（仅 dico） |
| 125947 | 11 | — | F | 1 | dico_key_11 | dico key11（仅 dico） |
| 125949 | 14 | — | F | 1 | dico_key_14 | dico key14（仅 dico） |
| 125951 | 12 | — | F | 1 | dico_key_12 | dico key12（仅 dico） |
| 125953 | 13 | — | F | 1 | dico_key_13 | dico key13（仅 dico） |
| 125955 | 15 | — | F | 1 | dico_key_15 | dico key15（仅 dico） |

> 表中的“入度”是全库 126,019 对象递归扫描（含 List/MapList/Map key+value）的结果；`roles` 是 JSON 中 `instances[].roles`。

### 2.2 17 个命名导出的同库逐值对应（无字段边！）

17 个 top-level 的名字/值与同库其它类的内联字段一一对得上。**这些只是值相等，没有任何 ObjectReference 边**；对应关系在“强度”列注明。

| 导出名 | Value | 同库逐值对应 | 强度 |
|---|---:|---|---|
| `Resource_CommandPoints` | —（缺） | #123124 TEnumResourceList.Values[0]=Resource_CommandPoints；#19 TModernWarfareResourcesAccesser（无 command 字段；PoliticalPointResource=1, MoralPointResource=2） | 强推断 |
| `Resource_PoliticPoints` | 1 | #123124 TEnumResourceList.Values[1]=Resource_PoliticPoints；#19 TModernWarfareResourcesAccesser.PoliticalPointResource=1 | 强 |
| `Resource_MoralPoints` | 2 | #123124 TEnumResourceList.Values[2]=Resource_MoralPoints；#19 TModernWarfareResourcesAccesser.MoralPointResource=2 | 强 |
| `DeploiementPhase` | 1 | #18573 TDeploiementGamePhaseDescriptor.GamePhaseType=1 | 强 |
| `CommandPhase` | 2 | #18572 TWargameGamePhaseDescriptor.GamePhaseType=2；#18571 TGamePhaseManagerDescriptor.InitPhaseType=2 | 强 |
| `CampDynEnvoiOrdrePhase` | 3 | #18630 TWargameStrategicGamePhaseDescriptor.GamePhaseType=3 | 强 |
| `CampDynRealisationPhase` | 4 | #18631 TWargameStrategicGamePhaseDescriptor.GamePhaseType=4 | 强 |
| `CampDynInitPhase` | 5 | #18629 TWargameStrategicGamePhaseDescriptor.GamePhaseType=5；#18628 TGamePhaseManagerDescriptor.InitPhaseType=5 | 强 |
| `RealisationPhaseTickCount` | 48 | #18631 TWargameStrategicGamePhaseDescriptor.GameTimeDurationInFrames=48 | 强 |
| `RealisationPhaseSimulatedTimeDurationInSeconds` | 86400 | #18631 TWargameStrategicGamePhaseDescriptor.RealTimeDurationInSeconds=86400 | 中-强 |
| `Cadavre_Duration_Default` | 3000 | #47335 TModernWarfareCadavreModuleDescriptor.CadavreDuration=3000.0；#55624 TModernWarfareCadavreModuleDescriptor.CadavreDuration=3000.0；#56846 TModernWarfareCadavreModuleDescriptor.CadavreDuration=3000.0 | 中-强 |
| `BoneOperator_Translate` | 1 | 无 NDF 字段对照；EXE/RTTI 有 TGfxDescriptorBoneOperator / TGfxDescriptorBoneOperatorBase / BoneOperatorName | 弱（仅名/值） |
| `BoneOperator_PreRotate` | 2 | 无 NDF 字段对照；1/2/4 呈位标志模式 | 弱（仅名/值） |
| `BoneOperator_PostRotate` | 4 | 无 NDF 字段对照；1/2/4 呈位标志模式 | 弱（仅名/值） |
| `DefaultSuppressionDamages` | 800 | #47511 TModernWarfareCommonDamageDescriptor.MaxSuppressionDamages=800.0 | 中-强 |
| `DefaultValueToGetStunned` | 300 | #47511 TModernWarfareCommonDamageDescriptor.StunDamagesToGetStunned=300.0 | 中-强 |
| `DefaultStunDamagesRegen` | 5 | #47511 TModernWarfareCommonDamageDescriptor.StunDamagesRegen=5.0 | 中-强 |

**分簇说明：**

1. **资源枚举 0/1/2**（#123121/#123122/#123123）→ `TEnumResourceList #123124.Values = [Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints]`；`TModernWarfareResourcesAccesser #19` 只写 `PoliticalPointResource=1`、`MoralPointResource=2`，没有 command 字段。→ 三者读作 0/1/2，且 #123121 的缺失值很可能是 0。`TEnumResourceList` 自身 0 入边。
2. **Wargame 两个阶段**（#123128=1、#123129=2）→ `TDeploiementGamePhaseDescriptor #18573.GamePhaseType=1`、`TWargameGamePhaseDescriptor #18572.GamePhaseType=2`；`TGamePhaseManagerDescriptor #18571.InitPhaseType=2`。EXE 0x1993f38 / 0x1993f24 有 C++ 枚举名 `WargameDeploiementPhase` / `WargameCommandPhase`。
3. **战役动态阶段 3/4/5 + 时长**（#123130–#123132、#123125/#123126）→ `TWargameStrategicGamePhaseDescriptor` 三个：`#18629 GamePhaseType=5, GameTimeDurationInFrames=1`；`#18630 GamePhaseType=3, IsTimerPaused=True, NextPhase=#18631`；`#18631 GamePhaseType=4, RealTimeDurationInSeconds=86400, GameTimeDurationInFrames=48, NextPhase=#18630`；`#18628.InitPhaseType=5`。5 个阶段名与 EXE 0x1993eb8–0x1993f00 的 C++ 枚举名（`ModernWarfareCampDynInitPhase` / `…RealisationPhase` / `…EnvoiOrdrePhase` / `WargameCommandPhase` / `WargameDeploiementPhase`）同名（去掉 `Wargame`/`ModernWarfare` 前缀）。`RealisationPhaseSimulatedTimeDurationInSeconds` 的 **Simulated** 与字段名 **RealTimeDuration** 不一致，只按 86400 数值配对（强度标中-强）。
4. **残骸默认 3000**（#123127）→ 5 个 `TModernWarfareCadavreModuleDescriptor`：#47335（车）、#55624（直升）、#56846（飞机）的 `CadavreDuration=3000.0`（Float32）；另 #47439 步兵=10.0、#58911 FOB=6.0。故它是“车/机默认”，不是所有残骸。
5. **伤害/眩晕默认**（#125791=800、#125792=300、#125793=5）→ 152 个 `TModernWarfareCommonDamageDescriptor` 里 `MaxSuppressionDamages=800.0` 有 145（缺 2：#58906/#111318；另 1000×2、2000×2、4000×1）、`StunDamagesToGetStunned=300.0` 有 145（另 200×2、600×2、1200×2、2400×1）、`StunDamagesRegen=5.0` 有 147（另 10×2、20×2、40×1）。T-34 的 Common **#47511** 三项全中。
6. **BoneOperator 1/2/4**（#125785/#125786/#125787）→ 没有 NDF 字段对照。EXE/RTTI 有 `TGfxDescriptorBoneOperatorBase` / `TGfxDescriptorBoneOperator`（L5659–5660）与 `BoneOperatorName`（`TActionDescriptorSetBoneVisibility`，RTTI L9265），但 NDF 375 类里**没有这些类**（0 实例）。1/2/4 是 2 的幂 → 推测为位标志（Translate / PreRotate / PostRotate）。

### 2.3 dico #125932 的 15 个 key（MapList 存储顺序）

`TEugBDicoPBaseClass #125932`（top-level、0 入边、EXPR `Test_MissionAndUnitList`）的 `Value=MapList[15]`。key 是 TEugBInteger，value 是 15 个 `TEugBListPBaseClass` 外层列表（即 dico 的 15 个 key→mission list；与 `TIASkirmishDescriptor #119948.MissionAndUnitList_OnlyForTest` 同值但无对象引用）。

| MapList 下标 | key 对象 | key 值 | 外层 list | 长度 | key 的来源 |
|---:|---:|---:|---:|---:|---|
| 0 | #123122 | 1 | #125933 | 6 | 导出常量 #123122 `Resource_PoliticPoints`（共享） |
| 1 | #123123 | 2 | #125934 | 8 | 导出常量 #123123 `Resource_MoralPoints`（共享） |
| 2 | #123130 | 3 | #125935 | 5 | 导出常量 #123130 `CampDynEnvoiOrdrePhase`（共享） |
| 3 | #123131 | 4 | #125936 | 9 | 导出常量 #123131 `CampDynRealisationPhase`（共享） |
| 4 | #123132 | 5 | #125937 | 9 | 导出常量 #123132 `CampDynInitPhase`（共享） |
| 5 | #125938 | 6 | #125939 | 18 | dico 专用匿名整数（非 top，无导出） |
| 6 | #125940 | 7 | #125941 | 11 | dico 专用匿名整数（非 top，无导出） |
| 7 | #125942 | 8 | #125943 | 8 | dico 专用匿名整数（非 top，无导出） |
| 8 | #125944 | 9 | #125945 | 5 | dico 专用匿名整数（非 top，无导出） |
| 9 | #125801 | 10 | #125946 | 6 | 曲线 x #125801，(10,0.5)（共享） |
| 10 | #125947 | 11 | #125948 | 3 | dico 专用匿名整数（非 top，无导出） |
| 11 | #125949 | 14 | #125950 | 2 | dico 专用匿名整数（非 top，无导出） |
| 12 | #125951 | 12 | #125952 | 3 | dico 专用匿名整数（非 top，无导出） |
| 13 | #125953 | 13 | #125954 | 4 | dico 专用匿名整数（非 top，无导出） |
| 14 | #125955 | 15 | #125956 | 1 | dico 专用匿名整数（非 top，无导出） |

- **存储顺序：1..11, 14, 12, 13, 15**（按 key 值看不是升序；插入/生成顺序如此）。改 key 时别假设排序。
- 15 个 key 中 **6 个复用已有对象**：1–5 是导出常量（#123122/#123123/#123130/#123131/#123132），10 是曲线 x #125801。**9 个是 dico 专用匿名整数**（#125938=6、#125940=7、#125942=8、#125944=9、#125947=11、#125949=14、#125951=12、#125953=13、#125955=15）。
- 15 个 key 的值恰为 1..15；dico 15 条入边都是 **MapList key**（不是 value）。

### 2.4 `DefaultSuppressDamagesRegenRatio` 的 5 对（#125794 → #125795..#125799）

`#125794`（top-level，0 入边，EXPR `DefaultSuppressDamagesRegenRatio`）`Value=List[5]` → 5 个子列表，每个 2 个元素：

| 子列表 | x（Value[0]） | y（Value[1]） | 读作 |
|---|---|---|---:|
| #125795 | #123122 TEugBInteger = 1 | #125800 TEugBFloat = 0.20000000298023224 | (1, 0.20000000298023224) |
| #125796 | #125801 TEugBInteger = 10 | #125802 TEugBFloat = 0.5 | (10, 0.5) |
| #125797 | #125803 TEugBInteger = 30 | #123122 TEugBInteger = 1 | (30, 1) |
| #125798 | #125804 TEugBInteger = 40 | #123123 TEugBInteger = 2 | (40, 2) |
| #125799 | #125805 TEugBInteger = 50 | #123130 TEugBInteger = 3 | (50, 3) |

- **后 3 对的 y 是 TEugBInteger，不是 TEugBFloat**：y=1 是 #123122、y=2 是 #123123、y=3 是 #123130（都同时是 dico key/导出常量）；只有前 2 对的 y（0.2、0.5）是 TEugBFloat #125800/#125802。不要按 `[int,float] → [int,int]` 一律处理，也别把它们统一成 Float。
- 5 对值与 T-34 **#47511** 的 `SuppressDamagesRegenRatio=[(1,0.2),(10,0.5),(30,1),(40,2),(50,3)]` 完全一致；该默认曲线在 152 个 Common 里出现 145 次（其余 7 个为 4/8/12/18/28 等变体）。
- 5 个 pair 子列表都是非 top、无导出、各 1 条入边（来自 #125794）；#125794 自己 0 入边。

### 2.5 值分布：同值但不同对象

29 个有值对象只有 23 个不同值。**只有 1/2/4/5 重复，且重复的都是不同对象**：

| 值 | 对象 | 各自含义（互不共享） |
|---:|---|---|
| 1 | #123122, #123128, #125785 | #123122 Resource_PoliticPoints / dico key1 / 曲线 x、y；#123128 DeploiementPhase；#125785 BoneOperator_Translate |
| 2 | #123123, #123129, #125786 | #123123 Resource_MoralPoints / dico key2 / 曲线 y；#123129 CommandPhase；#125786 BoneOperator_PreRotate |
| 4 | #123131, #125787 | #123131 CampDynRealisationPhase；#125787 BoneOperator_PostRotate |
| 5 | #123132, #125793 | #123132 CampDynInitPhase；#125793 DefaultStunDamagesRegen |

其余 19 个值各 1 个对象。**同值 ≠ 共享**：例如 #123128（DeploiementPhase=1）与 #123122（Resource_PoliticPoints=1）都是 1，但改一个不影响另一个。反之 **#123122 这个单对象因被多处引用而同时有三个含义**（导出资源常量 + dico key1 + 曲线 x/y）。判断“会不会连带”看入边，不看值。

## 3. 引用、共享与可达性

### 3.1 出边 = 0

30/30 个 TEugBInteger 没有任何 ObjectReference / List / MapList / Map 指向其他对象；唯一 `Value` 是标量。无子对象，无名字字段；名字仅来自 EXPR。TEugB 家族的“容器→整数”边只在**入边**一侧。

### 3.2 入边：23 条（仅 2 个 TEugB 容器类，6 个 source 对象）

| 来源类.字段 | 边数 | 不同 target | 角色 |
|---|---:|---:|---|
| `TEugBDicoPBaseClass #125932.Value` | 15 | 15 | MapList 的 key（key 1..15） |
| `TEugBListPBaseClass.Value`（#125795–#125799 5 个列表） | 8 | 7 | list 元素：x=#123122/#125801/#125803/#125804/#125805，y=#123122/#123123/#123130 |
| **合计** | **23** | **18** | 6 个 source（#125932 + 5 列表） |

- **非 TEugB 来源 0**；TEugBWideString / TEugBFloat / TEugBBoolean 对它的入边 0（只有 TEugB 容器引用它）。
- 入度分布：**0 → 12**（纯命名导出）、**1 → 14**、**2 → 3**（#123123、#123130、#125801）、**3 → 1**（#123122）。
- 入度 >1 的 4 个对象：
  - **#123122 (1)** = dico key1 + #125795.Value[0]（曲线 x）+ #125797.Value[1]（曲线 y）→ 3；
  - **#123123 (2)** = dico key2 + #125798.Value[1]（曲线 y）→ 2；
  - **#123130 (3)** = dico key3 + #125799.Value[1]（曲线 y）→ 2；
  - **#125801 (10)** = dico key10 + #125796.Value[0]（曲线 x）→ 2。
- 12 个 0 入边：`#123121,#123125,#123126,#123127,#123128,#123129,#125785,#125786,#125787,#125791,#125792,#125793`（全部是 top-level 导出常量）。完整 23 条边见 JSON `inbound_edges`。

### 3.3 共享示意（最重要的 4 个）

```
#123122  (TEugBInteger, Value=1)
  ├─ EXPR $/GFX/Everything/Resource_PoliticPoints
  ├─ TEugBDicoPBaseClass #125932.Value[0].key      (dico key 1)
  ├─ TEugBListPBaseClass #125795.Value[0]          (曲线 (1, 0.2) 的 x)
  └─ TEugBListPBaseClass #125797.Value[1]          (曲线 (30, 1) 的 y)

#123123 (2) → Resource_MoralPoints / dico key2 / 曲线 (40,2) y
#123130 (3) → CampDynEnvoiOrdrePhase / dico key3 / 曲线 (50,3) y
#125801 (10) → dico key10 / 曲线 (10,0.5) x （无导出名）
```

### 3.4 T-34 可达性

`Unit_T34_85M #19914` 出发按 ObjectReference（含 List/MapList/Map key+value）闭包 = **295 个对象 / 107 个类**，其中 TEugB* **0**、TEugBInteger **0**。但闭包内有：
- `#47511` `TModernWarfareCommonDamageDescriptor`：`MaxSuppressionDamages=800.0`、`StunDamagesToGetStunned=300.0`、`StunDamagesRegen=5.0`、默认 `SuppressDamagesRegenRatio` 5 对曲线 —— 与导出 #125791/#125792/#125793 和 #125794 数值相同；
- `#47335` `TModernWarfareCadavreModuleDescriptor`：`CadavreDuration=3000.0` —— 与 #123127 值相同。
**它们只是值相等，不是引用**。改 TEugB 常量不会改 T-34 的这些内联字段（除非上层的“缺省回退”路径被证）。

### 3.5 与其它 TEugB 类的关系

- `TEugBInteger` 不被 TEugBFloat（3）或 TEugBBoolean（1）引用；只有 `TEugBDicoPBaseClass #125932`（1）和 `TEugBListPBaseClass`（5 个 pair 子列表）引用它。
- 家族成员：`TEugBWideString` 2660、`TEugBListPBaseClass` 187、`TEugBInteger` 30、`TEugBFloat` 3、`TEugBBoolean` 1、`TEugBDicoPBaseClass` 1 = 2,882。
- RTTI 的工程语义：`TPropertyTraits<refptr<TEugBInteger>>`（L2511–2514）、`TPropertyFastAndDumbReadWriteField<refptr<TEugBInteger>>`（L2628）、裸指针 traits（L5503–5505）；`TEugBMutableInteger`（L394）与 `evector<refptr<TEugBMutableInteger>>`（L2655–2659）。选项/保存语境见 `TLoadSaveManagerOption` 的 mutable 值、`TClusterOverrideOptionEugB` 等（同族深档引用）。这些证明类型真实存在并被反射，但不证明这 17 个导出被读。

## 4. 它到底在干什么（分级结论）

| 等级 | 结论 |
|---|---|
| **确定（数据事实）** | class 367、prop 1987 `Value:Int32`、30 实例（29 值 + #123121 空）、0 出边、23 入边全来自 TEugB 的 dico key 与 5 个 list、17 top-level = 17 EXPR 导出、13 非 top 无导出、17 与其它类的值对应、T-34 闭包 0。 |
| **强推断 A（全局命名默认/枚举常量表）** | 17 个 top-level 是 `$/GFX/Everything/*` 里的全局枚举/默认值：资源序号 0/1/2、Wargame/战役阶段 1–5、阶段 48 tick / 86400 s、残骸默认 3000、默认压制 800 / 眩晕阈值 300 / 眩晕恢复 5、BoneOperator 位 1/2/4。与本库其它类字段逐值全对，不像巧合；最合理的解释是引擎/编辑器读的全局默认值或按名常量（读取点未定位）。 |
| **强推断 B（#123121 = 0）** | 资源枚举三项的顺序 + ResourcesAccesser 的 1/2 对应 Political/Moral → 第一项 Command 为 0；#123121 缺 Value 是省略 0 的写法（但显式 0 是否等价未测）。 |
| **推测 C（BoneOperator 是位标志）** | 1/2/4 = 2 的幂，名字是三种骨骼操作；对应 EXE/RTTI 的 TGfxDescriptorBoneOperator*（NDF 无实例）与 BoneOperatorName 字段。无值对照。 |
| **未定** | 谁按 EXPR 名读这些常量；读不读；会不会在运行时改；`RealTime` vs `Simulated` 的 86400 是否同义；缺 Value 与显式 0 是否等价；dico key 是按 Value 还是对象身份。→ `tests`/`open_questions`。 |
| **反证/边界** | 它**不是**单位模块、不是任何单位/武器的字段（T-34 闭包 0；非 TEugB 来源 0）；不要把它当改玩法数值的入口。 |

## 5. 怎么用 / 怎么改

### 5.1 读法（只读，已验证）

```python
import sys, collections, struct
sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
C = n.classes.index('TEugBInteger')                 # 367
L = sorted([o for o in n.objects if o.class_id == C], key=lambda o: o.id)
vals = {o.id: (o.props[0][1].value if o.props else None) for o in L}
print(len(L), sum(o.top for o in L))                # 30 17
print(vals[123121], vals[123122], vals[123126])     # None 1 86400
# EXPR 名：见 §7.1 的 visit() 片段；exp[123121] = '$/GFX/Everything/Resource_CommandPoints'
# 入边：遍历所有对象 props 的 ObjectReference（List/MapList/Map 递归），target 在 set(L.id)
```

- 对象本身没有名字字段；要显示名必须解析 EXPR 树。`core/ndf_explore.py class-objs TEugBInteger` 可列对象但默认不显示 Value/EXPR 名。
- **项目未覆盖**：`data/editor/project.json` grep `TEugBInteger` / `TEugB` / `123121` / `123122` / `125932` 均 0 → `/unit` 与 `unit_editor.py` 当前操作不到；它不是可挂载模块。

### 5.2 编辑（只在备份副本/临时 NDF 上）

1. **29 个有值对象**：`core/ndf_edit.NdfEditor.set_scalar(obj, 'Value', new_int)` 直接原地改 4 字节 Int32；读回验证。
2. **先查入边**：只有 12 个 0 入边（见 §3.2）是“纯导出常量”，可原地改而不会通过 ObjectReference 波及其它字段；但可能仍被 EXPR 名消费者读到。
3. **共享对象不可直接改**：#123122/#123123/#123130/#123131/#123132 同时是 dico key；#123122/#123123/#123130 还是曲线 y；#125801 是 dico key10 + 曲线 x。改它们会一次改多处（dico key 变值可能撞 key，曲线变坐标）。正确方法：`core/ndf_build.clone_object(cont, doc, oid)` → 新 id（追加进 TOPO，**不新增 EXPR/TRAN 名**）→ 改 clone 的 Value → 把目标父容器里的 OREF（8 字节 id+class index）指到新 id。**当前没有现成 List/MapList 重写 helper**，要自写等长 OREF patch（`it.off`/记录内偏移）或重建记录。
4. **#123121 缺 Value**：`set_scalar` 会 KeyError；现有工具不能添加属性。要试只能手拼对象 record：class_id(4) + prop_id(4) + type 0x02(4)+int32(4) + `END_MARK 0xABABABAB`，同 id 替换 + `core/ndf_build.rebuild` 重排 OBJE/TOC。**不建议在未测前补值。**
5. **改 EXPR 名/新增导出**：没有工具；EXPR 树是相对偏移的 token/oid/child_count 节点，必须自写重建；clone 不会自动注册新名字。

### 5.3 要改真实玩法数值，改哪里（不要改这些常量）

| 想改的东西（这些导出名暗示的） | 真正该改的对象/字段（有字段边、有档案） |
|---|---|
| 压制容量 / 眩晕阈值 / 眩晕恢复 | `TModernWarfareCommonDamageDescriptor`（T-34 #47511；800×145/152、300×145/152、5×147/152）：`MaxSuppressionDamages`、`StunDamagesToGetStunned`、`StunDamagesRegen`（clone Common 再改；见 TModernWarfareCommonDamageDescriptor 深档） |
| 默认压制恢复曲线 | 同一个 Common 的 `SuppressDamagesRegenRatio`（内联 `List<EugFloat2>`，不是 #125794）；改 #125794 是否有效未证 |
| 残骸存在时长（车/机 3000 s） | `TModernWarfareCadavreModuleDescriptor.CadavreDuration`（#47335/#55624/#56846 等；步兵 #47439=10、FOB #58911=6） |
| 阶段类型 / 初始阶段 / 阶段时长 | `TGamePhaseManagerDescriptor`（#18571/#18628）的 `InitPhaseType`/`GamePhaseDescriptorList`；`TWargameGamePhaseDescriptor` #18572、`TDeploiementGamePhaseDescriptor` #18573、`TWargameStrategicGamePhaseDescriptor` #18629–#18631 的 `GamePhaseType`/`GameTimeDurationInFrames`/`RealTimeDurationInSeconds`/`NextPhase` |
| 资源编号 | `TModernWarfareResourcesAccesser #19` 的 `PoliticalPointResource` / `MoralPointResource`（没有 command 字段） |
| dico 的 15 个 key / 对应 mission 列表 | `TEugBDicoPBaseClass #125932.Value` 及各外层列表（见 TEugBListPBaseClass 深档）；改 key 值=dico key（未证行为） |
| 默认曲线的 5 对 | 若真要看效果，先跑 EBI-T2/T3；最直接是 Common 的内联曲线 |

### 5.4 实验规格（全部 `not_run`，由 lead 的统一测试通道做）

| id | 做法（摘要） | 判读 |
|---|---|---|
| `EBI-T1-empty-command-points` | 验证 #123121（Resource_CommandPoints，props=[]）的缺失 Value 是否等于显式 0。在备份副本中把 #123121 的 OBJE 记录替换为同 id、class_id 367、仅含一个 Value(prop_id 1987, type 0x02 Int32) = 0 的记录（record = class_id 4B + prop_id 4B + 0x00000002 4B + int32 4B + END 0xABABABAB；需自写 record 拼接并用 core/ndf_build.rebuild 重排 OBJE/CHNK/TOC，EXPR 仍指该 id）。副本 A=原样缺失；B=显式 0；C=显式 1。分别启动进入会显示/使用 Resource/CommandPoints 的界面（战役/战略结算或相关 HUD），比较加载日志与可观察数值；若找不到该显示，至少记录三份是否都能加载。 | 未执行（不启动游戏）。判读：B≈A 且 C 不同 → 缺 Value 读作 0 且该导出被消费；A 与 B 行为不同/出现异常 → 缺省（Unset）≠ 0；三者都无差异 → 该导出未被运行时按路径读取，或没有可观察消费者。 |
| `EBI-T2-named-defaults-vs-common-fields` | 验证三个导出默认值是否真的被伤害系统读取：不改任何 TModernWarfareCommonDamageDescriptor 字段，只把 #125791 DefaultSuppressionDamages 800→100、#125792 DefaultValueToGetStunned 300→30、#125793 DefaultStunDamagesRegen 5→1（三者均 0 入边）；#125794 曲线暂不动。对照：T-34 的 #47511（显式 800/300/5）与缺 MaxSuppressionDamages/TestMoralRollRule 的两个 Common #58906/#111318（FOB/导弹）。实验：固定地图/种子，用机炮或火箭短点射，读打压条与实际眩晕；记录加载是否报错。 | 未执行。判读：显式 #47511 不变、缺字段对象变 → 导出常量是缺字段时的回退默认；显式对象也变 → 导出被全局读取或覆盖；都不变 → 与运行时无关（编辑器默认/死副本/旧名）。 |
| `EBI-T3-cadavre-default-vs-inline` | 验证 #123127 Cadavre_Duration_Default=3000 与 TModernWarfareCadavreModuleDescriptor.CadavreDuration 的关系：只改 #123127 3000→20（0 入边），不动 #47335（3000.0）。用 T-34 击毁后计残骸消失时刻（与未改副本对照）；另克隆 #47335 并去掉 CadavreDuration 属性（需手拼/重写 OBJE 记录）看该缺字段残骸是否回退为 20 秒。 | 未执行。判读：原版单位仍 3000 → 内联字段优先、导出只是默认副本；若变 20 → 导出被读；若缺字段克隆回退 20 → 证明缺省回退来自该导出。 |
| `EBI-T4-phase-constants-vs-descriptors` | 验证阶段/时长导出是否被读：在副本中只改 #123129 CommandPhase 2→7、#123128 DeploiementPhase 1→8、#123125 RealisationPhaseTickCount 48→5、#123126 …SimulatedTimeDurationInSeconds 86400→60（均 0 入边），保留 #18571/#18572/#18573/#18628–#18631 的 GamePhaseType/InitPhaseType/GameTimeDurationInFrames/RealTimeDurationInSeconds 不动。跑一局 AI 对 AI（战役/战略阶段可及的话）或普通 skirmish，记录加载、首阶段切换与阶段时长、日志异常；与未改副本比。 | 未执行。判读：完全不变 → 阶段逻辑读描述符内联数字，不读 TEugB 常量；出现加载错/阶段异常/时序改变 → 有按名/按值查找这些常量的路径，或存在校验。 |
| `EBI-T5-dico-key-value-semantics` | 验证 TEugBDicoPBaseClass #125932 的 key 是按 TEugBInteger.Value 还是按对象身份解释：#125938（值 6，仅被 #125932 当第 6 个 key，入度 1）Value 6→16，不动 IAS #119948/wrapper/外层列表；另做 6→7 撞 #125940 的副本。启用 IA_Test/OnlyForTest 的 AI 反回归设置（固定图/种子/难度）跑 AI 对 AI，看 key6 对应的 18-wrapper 场景是否仍被调用/是否出现 key16 组；并观察重复 key 是否报错。 | 未执行。判读：key6 组失效或变 key16 → dico key 按 Value 读（key 的数值即语义）；行为完全不变 → 按对象身份或该数据未运行时读取；重复 key 报错 → 引擎有唯一性校验。 |
| `EBI-T6-shared-123122-cascade` | 演示共享连锁：#123122（Resource_PoliticPoints=1；dico key1；#125795.Value[0] 曲线 x；#125797.Value[1] 曲线 y）Value 1→7；应同时看到 4 处：EXPR 导出 Resource_PoliticPoints 值变 7、dico 第 1 个 key 变 7（与 key7 撞）、曲线第 1 对变 (7,0.2)、第 3 对变 (30,7)。只做读回与加载/启动，跑同一 AI 反回归与压制观察。另做隔离副本：clone #123122 得新整数（Value=7）→ 仅把 #125795.Value[0] 的 OREF 指向克隆，原对象其他 3 处不变（需自写等长 OREF patch）。 | 未执行。用于确认改共享整数会连锁，以及隔离必须 clone+只改目标 OREF。若值变 7 后加载失败 → dico key/曲线有唯一性/合法性校验；若运行行为如预期变化 → 相关读取路径存在。 |
| `EBI-T7-int32-boundaries` | 验证 Value 的 Int32 有符号范围与可写性：在副本里对 0 入边的 #123128（DeploiementPhase=1）依次改 Value=0、-1、2147483647（用 core/ndf_edit.NdfEditor.set_scalar 或手写 4 字节 '<i'）；用 core/ndf.py 读回，再启动看是否加载（若阶段逻辑不受影响则只看加载/日志）。 | 未执行。预期：0/负数/INT32_MAX 都能写入并读回（schema 为 Int32，原版只是没样本）；若加载失败或行为异常 → 说明该常量有取值域约束/被当枚举使用。 |
| `EBI-T8-boneoperator-bits` | 验证 BoneOperator_* 的三个值是否被消费：#125785 Translate 1→8、#125786 PreRotate 2→0、#125787 PostRotate 4→0（各自 0 入边，可分别做但建议同副本）；进入训练场用带骨骼动画的载具/炮塔（如 T-34 炮塔或旋翼/轮式单位），观察骨骼/炮塔/轮子运动是否异常或静止，与未改副本对照；同时查 %TEMP% 日志。 | 未执行。判读：出现骨骼操作异常 → 这些导出被骨骼操作路径按名读取且值含义非任意；完全不变 → 未被运行时读取（相关 TGfxDescriptorBoneOperator 类在 NDF 无实例），或测试单位不经过该路径。 |
| `EBI-T9-export-name-path-dependence` | 验证引擎是否按 EXPR 路径名读常量：A）在 EXPR 树把 Resource_PoliticPoints 节点的 token 改成另一个已存在的无关 TRAN token（路径改名，oid 不变）；B）给匿名 #125803（值 30）新增一条 $/GFX/Everything/Test_Integer_30 导出（oid=125803），EXPR/TRAN 都没有现成写入工具，需按 token/oid/child_count 的树格式自写重建。分别启动，观察加载/日志与 (若 A 有错) 哪个导出被查。 | 未执行。判读：A 出现加载错/命名查找失败 → 按路径名查对象库存在；B 改变了行为或可查 → 新导出能被按名消费；都不变 → 路径名只供工具/编辑器或消费者根本没查这些名字。 |

（完整 `what`/`result` 见 JSON `tests`，共 9 条；本档没有启动游戏、没有改 NDF。）

### 5.5 未决问题（摘要，完整 11 条见 JSON）

- **`TEugB` 的 B 是什么缩写**？RTTI 有 TEugBBase 与 28 个 TEugB* 名 + `TEugBMutable*`，没有源码语义。
- **#123121 读作 0 吗**？显式 0 是否合法？缺失 vs 显式 0 是否等价？
- **17 个 EXPR 路径谁读**？全名在 EXE 0 命中（除 5 个阶段名子串）、非 TEugB 入边 0、T-34 不可达 → 是编辑器默认/旧副本/按名查找还需实测。
- **默认值与 Common / 阶段描述符的内联字段**：是引擎的缺省回退（例如缺 MaxSuppressionDamages 的 Common）还是数值巧合？EBI-T2/T3/T4。
- **dico key 是按 Value 还是对象身份**？key 6..9、11..15 为什么是专用匿名整数而 1..5、10 复用？EBI-T5/T6。
- **y=1/2/3 是 Int 的混合曲线**：有意还是遗留？int 能当 float 读吗？
- **BoneOperator 1/2/4**：位标志？对应 TGfxDescriptorBoneOperator 的 Operation（NDF 无实例）。
- **Resource_CommandPoints 在哪里用**？ResourcesAccesser 没有 command 字段。
- 只读了 `everything.ndfbin`；其它 NDF 未检查。

## 6. 坑（按严重度）

1. 不是单位模块，也不是 TModuleSelector 的目标：没有 ControllerName / Selection / _ShortDatabaseName / 槽名，不能挂进单位 Modules。Unit_T34_85M #19914 的 295 对象闭包中 TEugB* = 0；data/editor/project.json 不含 TEugBInteger 或任何相关 id，/unit 与 unit_editor.py 当前都操作不到它。别在单位编辑器里找它。
2. 共享最多的是 #123122（值 1，3 条入边）：它同时是 EXPR 常量 Resource_PoliticPoints、TEugBDicoPBaseClass #125932 的 key1、曲线 #125795.Value[0]=(1,0.2) 的 x、曲线 #125797.Value[1]=(30,1) 的 y。直接改它的 Value 会一次改四处；#123123=2（dico key2 + 曲线 y=2）、#123130=3（dico key3 + 曲线 y=3）、#125801=10（dico key10 + 曲线 x=10）同样各 2 条入边。先 clone 新 TEugBInteger，再只改要改的那条 OREF。
3. 只有 17/30 个 top-level 有名字（EXPR 导出）；13 个非 top 没有任何名字（9 个 dico-only + 3 个 pair-only + 1 个 dico+pair）。不要给匿名值硬编一个 EXPR 名或当成 named constant；top-level ⇔ 恰有一条导出（17=17）在整个 TEugB* 家族（2,846=2,846）也成立。
4. #123121（导出 Resource_CommandPoints）是 0 属性空对象（props=[]），不是 Value=0，也不是 Value=[]。它是全类唯一缺 Value 的实例。资源枚举 [Resource_CommandPoints, Resource_PoliticPoints, Resource_MoralPoints] + ResourcesAccesser 的 Political=1 / Moral=2 强推断它读作 0，但『缺 Value』与『显式 0』是否等价未测；不要擅自补 Value（现有 NdfEditor.set_scalar 也会 KeyError，要手拼 OBJE 记录）。
5. 同值 ≠ 共享、共享 ≠ 同义：#123122=1、#123128=1、#125785=1 是 3 个不同对象（分别是 Resource_PoliticPoints、DeploiementPhase、BoneOperator_Translate）；2 也有 3 个（#123123/#123129/#125786）、4 有 2 个（#123131/#125787）、5 有 2 个（#123132/#125793）。改其中一个同值对象不会改到另一个；相反 #123122 这个单对象因被多处引用而具备资源常量/dico key/曲线坐标三重含义。
6. dico 的 key 是 15 个 TEugBInteger 对象，MapList 直接存 (key OREF, value OREF)。15 个 key 的值 1..15 恰好与 key 序号相同；改一个 key 的 Value 可能制造重复（例如 #125938 6→7 与 #125940 撞）或打乱查找；存储顺序本来就不是升序（1..11,14,12,13,15），不要假设按 key 排序。无现成 dico/MapList 写工具。
7. 默认恢复曲线 #125794（EXPR DefaultSuppressDamagesRegenRatio）的 5 对子列表里，后 3 对的 y（1/2/3）是 TEugBInteger（#123122/#123123/#123130），不是 TEugBFloat；只有前 2 对 y（0.2/0.5）是 TEugBFloat。不要把 5 对都当 [int,float] 或都改 Float；也不要把它与 TModernWarfareCommonDamageDescriptor.SuppressDamagesRegenRatio（内联 List<EugFloat2>，145/152 个 = 默认曲线）混为一谈——没有字段边。
8. Value 的声明类型是 Int32（0x02，有符号）；29 个原版值全部 ≥1，没有显式 0 / 负值样本。不要因为它非负就当 UInt32，也别把 schema 的 samples（1,2,48）当全部值。数值范围 1–86400。
9. 不要把 TEugBInteger 与 TConstantInteger（另一套 Evaluable 常量，72 实例、被 TActionCall/TPinnableValue/TIntrinsicCall 引用）混：两者都叫『整数常量』且都有 Value:Int32，但 class_id 不同（367 vs 24），本类不参与动作/表达式参数，TConstantInteger 不在 TEugB 族。也别与 TEugBInteger64/TEugBUnsigned/TEugBListInt 等只有 RTTI、NDF 0 实例的兄弟混淆。
10. 17 个导出名是精确拼写（法语/CamelCase）：DeploiementPhase（不是 DeploymentPhase）、Cadavre_Duration_Default（不是 Cadaver…）、RealisationPhaseSimulatedTimeDurationInSeconds、DefaultValueToGetStunned（不是 …ToGetStun）。按 EXPR 名查表时不要拼错；这些全名在 EXE 的 ASCII/UTF-16 搜索中都不存在（只有 5 个阶段名作为 C++ 枚举名的子串出现），所以别指望 EXE 名串能定位消费者。
11. 这些命名默认常量与其它类的内联字段逐值相等，但没有任何字段/引用边（#123122 等被引用的只是 dico/曲线）。若想改 T-34 的压制容量或眩晕阈值，请改 #47511 的 MaxSuppressionDamages / StunDamagesToGetStunned / StunDamagesRegen 等真实字段；改 #125791/#125792/#125793 是否能改到缺字段回退（仅 #58906/#111318 缺 MaxSuppressionDamages/TestMoralRollRule）未知，见 EBI-T2。
12. EXPR 路径名只注册名字，不是 ObjectReference：12 个导出常量入度 0 仍可能被按路径查找读（未定位）；反之 13 个非 top 没有名字但确实被 dico/列表引用（是活的对象引用）。判断某个整数有没有被用，要同时看 ObjectReference 入边与 EXPR 名，不能只看其中一项。
13. clone_object 会把新对象追加进 TOPO（变成 top-level）但不改 CHNK 的 EXPR/TRAN，也不改父引用；新的克隆对象没有 EXPR 名（父仍指旧 id）。若只 clone 不重指父引用，等于多了一个无名常量。要增改 EXPR 节点（改 oid 或加路径）当前没有现成工具。
14. TEugBInteger 是纯叶子，没有 List/Map；想改 dico key 或曲线项必须改父容器（TEugBDicoPBaseClass #125932 / TEugBListPBaseClass #125794..#125799）内的 OREF；这两个类的档案在 docs/modules/deep/TEugBListPBaseClass.md（187 实例 / 118 条入边）。

## 7. 证据、复现与来源

### 7.1 关键数字与复现

```python
import sys, collections, struct; sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin'); C = n.classes.index('TEugBInteger')  # 367
L = sorted([o for o in n.objects if o.class_id == C], key=lambda o: o.id); print(len(L), sum(o.top for o in L))  # 30 17
vals = {o.id: (o.props[0][1].value if o.props else None) for o in L}; print(vals[123121], vals[123122], vals[123126])  # None 1 86400
print(collections.Counter(v for v in vals.values() if v is not None))  # Counter({1:3,2:3,4:2,5:2,48:1,86400:1,3000:1,3:1,800:1,300:1,...})
# EXPR path: visit(off, prefix): token, oid, cnt = struct.unpack_from('<III', tree, off); path=prefix+[n.trans[token]]; if oid!=0xffffffff: exp[oid]='/'.join(path); recurse off+12+rel
print(exp.get(123121), exp.get(125785), exp.get(125801))  # $/GFX/Everything/Resource_CommandPoints ...BoneOperator_Translate None
# inbound: walk every object prop with T_OBJECTREF/T_LIST/T_MAPLIST/T_MAP; role: 15 dico MapList key + 8 TEugBList elements = 23; indeg: 12 objects have 0
byid = {o.id:o for o in n.objects}; pname = {p.id:p.name for p in n.properties}; d = dict(byid[125932].props)[1995]; print([(k.value[0], vals[k.value[0]]) for k,v in d.items])
# dico key ids/values in storage order: [(123122,1),(123123,2),(123130,3),(123131,4),(123132,5),(125938,6),(125940,7),(125942,8),(125944,9),(125801,10),(125947,11),(125949,14),(125951,12),(125953,13),(125955,15)]
# pair lists: for lid in 125795..125799: list of (target id, class name, int/float value) -> [[123122,1],[125800,0.2]], ..., last 3 y are TEugBInteger
```

- 数据指纹：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 30,362 STRG / 16,219 TRAN / 30,258 top；EXPR 15,874 路径全唯一；全库 385,812 个 ObjectReference 槽位。全部为本轮只读重算。
- Schema：`data/reports/schema_reference.json:29818–29837`；`docs/UNIT_SCHEMA.md:356`；`core/class_gloss.py:129`（旧译名“EUG-B 整数”）。
- 事实汇总见 JSON `data_snapshot`（含 rank 95/375、fill 0.966667、id_range [123121,125955]、23 入边/18 target/6 source、12 零入度、T-34 295/107/0、家族 2882）与 `field_distributions`（频率、重复值、missing id）。
- 23 条入边逐项见 JSON `inbound_edges`（source/field/role/position/target），dico 15 项见 `dico_key_map`，曲线 5 项见 `pair_curve_default_suppress_damages_regen_ratio`，30 实例见 `instances`。

### 7.2 主要来源

- docs/modules/DEEP_PLAN.md §2（深度档案字段与验收标准）；§1–§3 子 Agent 规则
- data/reports/schema_reference.json:29818–29837（TEugBInteger：objects 30 / Value Int32 / used 29 / fill 0.967 / samples 1,2,48）；data/reports/schema_classes.json（375 类清单）
- docs/UNIT_SCHEMA.md:356（TEugBInteger | 30 | 1 | Value）；core/class_gloss.py:129（『EUG-B 整数』）；archive/shelved/bigmek_data/schema/component_audit.json 与 class_schema_all.json（旧审核：numeric_range 1–86400 / missing Value / documented 0）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 30,362 STRG / 16,219 TRAN / 30,258 top）只读全量解析（core/ndf.py）
- core/ndf.py:67–110,238–310（Value/ObjectReference：0xBBBBBBBB→<II>、0x02 Int32）；core/ndf_edit.py:56–85（set_scalar 仅 Bool/整数/Float；无法加缺失属性）；core/ndf_build.py:52–136（rebuild / clone_object / object_record；clone 自动加 TOPO，不写 EXPR/TRAN）
- docs/NDF_DATA_GRAMMAR.md:50–59,79（0x02 Int32 / 0x11 List / 0xBBBB ObjectReference 8 字节与类型表）；docs/UNIT_AUTHORING_GUIDE.md:44,80,90（ObjectReference=对象 id + 类 id、弱类型指针；对象图）
- docs/modules/deep/TEugBWideString.json/.md（batch12：同族 6 类 2,882 对象、RTTI 28 个 TEugB* 名、EXPR 15,874 路径、§4.3 对 30 个 TEugBInteger 的概述；本档确认并细化）
- docs/modules/deep/TEugBListPBaseClass.json/.md（batch14：§1.1 类号表 L41–45、§3.2 入边 L220–230、§3.5 共享 L242–254、§2.4 pair/#125794 L181–191、§6 坑 L304/L346；本档逐条复核）
- docs/modules/deep/TConstantInteger.json/.md、TPinnableValue.json/.md（对照：TConstantInteger 是 Evaluable 常量族的类（class_id 24，72 实例），被 TActionCall/PV 引用；与 TEugBInteger 不可混）
- docs/modules/deep/TModernWarfareCommonDamageDescriptor.md（§3.3 字段表 L101/L105、§4.3 默认值：MaxSuppressionDamages 800/145、StunDamagesToGetStunned 300/145、StunDamagesRegen 5/147、SuppressDamagesRegenRatio 默认曲线 145/152；T-34 #47511）；docs/modules/deep/TModernWarfareCadavreModuleDescriptor.md（L26,67：CadavreDuration 3000×3 / 10 / 6）
- docs/modules/deep/TSequenceCondition_Phase.md（38 个 PhaseType=2）与 docs/modules/deep/TIAGeneralStrategyTransition.md:172,393（PhaseType=2 不是战略 GamePhaseType 3/4/5）；仅供辨明同值不等于同一枚举
- docs/modules/deep/TModernWarfareDamageModuleDescriptor.md（Common 152 个/11 属性、缺字段 FOB/导弹 #58906/#111318 的上下文）
- archive/shelved/reverse_engineering/re_rtti.txt:354–436（TEugBBase L354、TEugBInteger L371、TInScopeMetaClass L393、TEugBMutableInteger L394、TEugBInteger64 L370）；L2511–2514、L2628、L5503–5505（refptr/裸指针 traits）；L2655–2659（evector<refptr<TEugBMutableInteger>> traits）；L5659–5660、L9265（TGfxDescriptorBoneOperator*、TActionDescriptorSetBoneVisibility）
- archive/shelved/projects/_ref/tk/moddingSuite-master/ndfbin_reversing.txt:48（moddingSuite 旧逆向把 {TEugBMutableInt2}: Value 列为 0x1F 的示例 → TEugB* 是值包装；无 TEugBInteger 细节）
- data/orig/WarGame3.exe.orig（只读名串：子串 TEugBInteger 18 处，其中 4 处属于 TEugBInteger64；含 _CPP 注册名/RTTI；5 个阶段名只作 C++ 枚举串子串；全部 17 个导出全名均 0 命中）
- archive/research/WGRD-Mod-Toolkit-src、rd_mod-src（development/docs）、WRG-Patcher-src、WGRD-Mod-Manager-src：对 EugB / TEugBInteger / 导出名 0 命中（检索记录）
- web_search 2026-12-21："TEugBInteger"、"Wargame Red Dragon EUG-B TEugB modding"、"EugBListPBaseClass" OR "EugBDicoPBaseClass"、"Wargame Red Dragon DefaultSuppressionDamages OR Resource_PoliticPoints" → 无 WGRD 相关文档；仅有 Act of War: High Treason ParNDF 手册摘要（https://actofwar.fandom.com/wiki/Archives/High_Treason_Modding_Wiki/The_ParNDF_language_reference_manual，fetch 超时；摘要出现 TEUGBBoolean 的 Value=TRUE 语法）与 https://github.com/ev1313/wgrd-cons-tools（WGRD 解析工具，无本类文档）

### 7.3 社区检索与旧档

- 未找到 WGRD 社区对 TEugBInteger 的字段级说明。archive/research/WGRD-Mod-Toolkit-src、rd_mod-src（全仓 + development/docs）、WRG-Patcher-src、WGRD-Mod-Manager-src 对 EugB / TEugBInteger / Resource_PoliticPoints / DefaultSuppressionDamages / BoneOperator_Translate 均 0 命中；TEugB 家族的全部命中只见于 archive/shelved 的 re_rtti 与旧工具笔记。
- archive/shelved/projects/_ref/tk/moddingSuite-master/ndfbin_reversing.txt:48 把 {TEugBMutableInt2}: Value 列为 0x1F 类型的例子；这是旧 moddingSuite 的逆向笔记，说明 TEugB* 是带 Value 的值包装，没有 TEugBInteger 细节。
- web_search 2026-12-21：仅找到 Act of War: High Treason 的 ParNDF 手册搜索摘要含 `MyBoolean is TEUGBBoolean ( Value = TRUE )`（另一款 Eugen/NDF 系游戏；语法旁证，不能当 WGRD 字段证据）；其余为无关结果。WGRD 的 wgrd-cons-tools（github ev1313）是通用解析工具，未提供本类文档。
- 旧浅层资料：docs/modules/03-visual.md 与 00-overview.md 无 TEugB 条目；只有 core/class_gloss.py:129 的译名『EUG-B 整数』、docs/UNIT_SCHEMA.md:356 的计数行、旧 bigmek schema 的基本统计（30 对象 / 1 属性 Value Int32 / 29 值 / 范围 1–86400 / missing Value / 0 documented）。

**对旧档的增量 / 复核（没有改旧文件）：**

- TEugBWideString 深档 §4.3 / TEugBListPBaseClass 深档 §3.5 已确认『TEugBInteger 30、17 top-level、17 export』；本档复核一致。补充：17 个 top-level 的完整导出名与值、13 个非 top 的完整角色、#123121 的导出名 Resource_CommandPoints 及其与 TEnumResourceList #123124 + TModernWarfareResourcesAccesser #19 的 0 位对应（缺失 Value 强推断为 0）。
- TEugBListPBaseClass 深档 L110 说『800 / 300 / 5 分别等于 TModernWarfareCommonDamageDescriptor 的 MaxSuppressionDamages=800.0、StunDamagesToGetStunned=300.0、StunDamagesRegen=5.0 默认值』——逐值正确，但后二者并非全部 Common 的默认（StunDamagesToGetStunned 300×145、StunDamagesRegen 5×147，其它有 200/600/1200/2400 与 10/20/40）；本档补了准确分布。
- TEugBListPBaseClass 深档 L185–191 已纠正 pair 后三对 y 为 TEugBInteger；本档确认并补充：这 3 个 y 分别复用 #123122(1)/#123123(2)/#123130(3)，x=10 的 #125801 同时是 dico key10；五对与 145/152 个 Common 的默认 SuppressDamagesRegenRatio 完全相同（另有 7 个变体）。
- 旧 bigmek / schema_reference 只给基本计数（30/1/Value/29）没有语义；本档首次给出：17 个 EXPR 名→值→同库对应对象、15 个 dico key 的完整对象/值/顺序、8 条 list 元素边、23 条入边全表、4 个 value=1/2/4/5 的多对象事实、资源零值线索。
- 本档没有改任何其它档案文件；建议 lead 在 TEugBWideString/TEugBListPBaseClass 深档需要时引用本档（尤其资源 0 与 17 导出全表）。

---

*本档由 `deep-eugbinteger` 生成（2026-12-21）；所有数据结论可用 `data/modules/deep/TEugBInteger.json` 的 `reproduction` 复算。未启动游戏、未改任何 NDF；测试均为 not_run 规格。*
