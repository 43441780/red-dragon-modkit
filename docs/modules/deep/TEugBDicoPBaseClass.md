# TEugBDicoPBaseClass · EUG-B 词典基础类（深度档案）

> 状态 `needs_test` · 置信度：结构/计数 **确定**，运行时用途 **强推断** · 作者 `deep-eugbdicop` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / 126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json` + `archive/shelved/reverse_engineering/re_rtti.txt` + `data/orig/WarGame3.exe.orig` + 仓库/社区检索。
> **没有启动游戏、没有改 NDF；`tests` 全部是 `not_run` 的实验规格。** 同源 JSON：[`data/modules/deep/TEugBDicoPBaseClass.json`](../../../data/modules/deep/TEugBDicoPBaseClass.json)（字段/数组更全：15 个 entry 的逐槽 wrapper id、key 共享、8 条实验规格）。

---

## 0. 一句话

**TEugB* 动态值家族的字典节点：class_id 374，唯一属性 `Value` 是内联 `MapList[15]`（TEugBInteger 键 1..15 → TEugBListPBaseClass 外层列表），唯一实例 #125932 是 top-level、有唯一 EXPR 名 `$/GFX/Everything/Test_MissionAndUnitList`、0 条 ObjectReference 入边；它逐 key 精确镜像 `TIASkirmishDescriptor #119948.MissionAndUnitList_OnlyForTest`（98 wrapper 槽 / 66 不同 wrapper / 150 条引用 / 115 个共享 TUnitSpawnInfos）。不是单位模块，不在 T-34 闭包。**

| 指标 | 值 |
|---|---:|
| class_id / 唯一声明属性 | **374** / `Value`（prop_id **1995**） |
| 实例数 / 排名 | **1** / 375（并列末位；count=1 共 144 类，占第 232–375 位） |
| top-level / EXPR 导出 | **1 / 1**（`$/GFX/Everything/Test_MissionAndUnitList`） |
| Value 类型 / 条目数 | **0x12 MapList** / **15** |
| key → value | **TEugBInteger（值 1..15）→ TEugBListPBaseClass**（15 个非 top 外层列表） |
| ObjectReference 出边 / 入边 | **30**（15 key + 15 value） / **0** |
| 展开（经 value 链） | 98 wrapper 槽 / 66 个不同 wrapper / 150 条 TUnitSpawnInfos 引用 / 115 个不同 spawn |
| 键的存储顺序 | **1..11,14,12,13,15**（不是数值序） |
| 镜像 | = #119948.MissionAndUnitList_OnlyForTest（15/15 key 的嵌套序列全等） |
| T-34 闭包 | 295 对象 / 107 类，TEugB* = **0**；本类不在其中，T-34 也不在本类前向闭包里 |
| 本类前向闭包 | **2,966 对象 / 163 类**（含 115 个 TUnitSpawnInfos） |
| 全库 OREF 作 MapList key 的槽位 | 47 个：本类 15 + TWargameDeckEndOfMissionRules.ComboToRebuild 32（另 2 个 T_MAP key 是 0xFFFFFFFF 无效 id） |

---

## 1. 它是什么

### 1.1 RTTI / 家族 / 名称

- RTTI 名 `.?AVTEugBDicoPBaseClass@Eugen@@`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L358）；与 `TEugBBase`（L354）、`TEugBBoolean`、`TEugBInteger`、`TEugBFloat`、`TEugBWideString`、`TEugBListPBaseClass`（L374）、`TEugBPBaseClass`（L376）、`TEugBPairPBaseClass`（L377）等同属 Eugen 的动态值（variant）家族。同族 RTTI 还有 `TInScopeMetaClass<TEugBDicoPBaseClass>`（L411）与 `TEugBMutableDicoPBaseClass`（L412，NDF **0 实例**）。
- EXE（`data/orig/WarGame3.exe.orig`）里类名成对：`TEugBDicoPBaseClass_CPP` @0x154d640、`TEugBDicoPBaseClass` @0x154d658（紧邻 TEugBListPBaseClass/CPP）；RTTI 名 @0x19e8d94，TInScopeMetaClass @0x19e9601，可变类 `TEugBMutableDicoPBaseClass` @0x154e324 / RTTI @0x19e963c。全文件 `TEugBDicoPBaseClass` 4 次、`TEugBMutableDicoPBaseClass` 2 次。
- `Dico` 是法语「字典」。家族的结构命名（`TEugBListPBaseClass` = 基类指针的列表、`TEugBPBaseClass` = 一个基类指针、`TEugBDicoPBaseClass` = 基类指针的字典）与 RTTI 的 `dico<TEugString, refptr<TEugBBase>>` / `evector<refptr<TEugBBase>>` traits（L5383–5385）相符；**本实例可实证的是**：`Value` 是 MapList，key 是 TEugBInteger 对象、value 是 TEugBListPBaseClass 对象，都是 ObjectReference（多态指针），且键、值异构于同一家族内。至于 C++ 真实模板是 `dico<PBaseClass, PBaseClass>` 还是别的，RTTI 没有实例级 trait，未证。
- `everything.ndfbin` 里实际实例化的 TEugB* 只有 6 类 / **2,882** 个对象（top-level 2,846 = EXPR 导出 2,846）：

| 类 | class_id | Value 类型 | 实例 | top-level | EXPR 导出 |
|---|---:|---|---:|---:|---:|
| TEugBWideString | 366 | 0x08 WideString | 2660 | 2659 | 2659 |
| TEugBInteger | 367 | 0x02 Int32 | 30 | 17 | 17 |
| TEugBFloat | 369 | 0x05 Float32 | 3 | 1 | 1 |
| TEugBListPBaseClass | 370 | 0x11 List | 187 | 167 | 167 |
| TEugBBoolean | 371 | 0x00 Bool | 1 | 1 | 1 |
| **TEugBDicoPBaseClass** | **374** | **0x12 MapList** | **1** | **1** | **1** |
| 合计 | | | **2,882** | **2,846** | **2,846** |

- 同号段的 368 `TEnumResourceList`、372 `TEnumAlertMessageType`、373 `TEnumUnitTypeForPool` 是枚举单例，不是 TEugB*。**本类是 6 类里唯一用 MapList 的**；其余容器是 List，叶子是标量/WideString。

### 1.2 Schema 与物理布局

`schema_reference.json:29950–29967` 只有一条：`objects:1`；`Value / MapList / used 1 / total 1 / fill 1.0 / samples ["MapList[15]"]`（meaning「值」）。与 `docs/UNIT_SCHEMA.md:624` 的 `TEugBDicoPBaseClass | 1 | 1 | Value` 一致。

- **唯一声明属性 `Value`（prop_id 1995）是 0x12 MapList**，不是 0x11 List、不是 0x22 Map、不是指向独立 map 对象的引用：对象记录内联 `type=0x12 / count=15`，随后是 15 对 `0x09 Reference → 0xBBBBBBBB ObjectReference`（每个 OREF 槽实际 **16 字节**：`0x09`(4) + `0xBBBBBBBB`(4) + `oid`(4) + `class_index`(4)）。**每个 entry 32 字节**（key 16B + value 16B）。
- 唯一实例 `#125932`，`n.objects[125932].offset = 18,617,426`（去压后 body 偏移）；记录 **500 字节** = class_id 4 + prop_id 4 + `0x12` 4 + count 4 + 15×32 + END 4；`n.objects[125933].offset = 18,617,926` 正好是下一条记录。
  - 第 i 个 entry 起点 = `offset + 16 + 32*i`（i=0..14）。
  - key 槽：`0x09` @+0、`0xBBBBBBBB` @+4、**目标 oid @+8、class_index @+12**（→ 367）。
  - value 槽：`0x09` @+16、`0xBBBBBBBB` @+20、**目标 oid @+24、class_index @+28**（→ 370）。
  - 示例 entry0：key `0x09 / 0xBBBBBBBB / 123122 / 367`；value `0x09 / 0xBBBBBBBB / 125933 / 370`；END `0xABABABAB` @offset+496。
- **全部 30 个 ObjectReference 的 class_index 与目标对象 class_id 相等**（key=367、value=370）；本对象无 0xFFFFFFFF 空引用。
- **key 不是内联 int**：key 槽指向一个 TEugBInteger 对象，整数是它的 `Value`（prop 1987，0x02 Int32，4 字节）；value 槽指向 TEugBListPBaseClass 对象（class 370，其 `Value` prop 1990 是 `List<ObjectReference>` 再往下一层）。
- 没有 `Name`、`ClassNameForDebug`、`ControllerName`、`_ShortDatabaseName`、槽名、size 或类型约束字段；**名字只在 EXPR 导出树里**。

### 1.3 唯一实例、top-level、EXPR 名

- 全库只有 **1** 个 `TEugBDicoPBaseClass` 实例：**#125932**，`top=True`，0 条 ObjectReference 入边；出边 30（15 个 TEugBInteger key + 15 个 TEugBListPBaseClass value）。
- 唯一 EXPR 导出：**`$/GFX/Everything/Test_MissionAndUnitList`**（全 EXPR 树 15,874 条路径、全部唯一；本类 1 条，top-level 1 = exported 1；没有任何非 top 实例）。EXPR 解析是 `(u32 token, u32 oid, u32 child_count, child_count×u32 rel_offset)` 递归、token→TRAN（[audit_j20_native.py:93–116](../../../archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py)）。
- **0 条 ObjectReference 入边**：全库 126,019 个对象的 props 递归（List / MapList 的 key+value / Map，含顶层 OREF 字段；共 385,812 个 OREF 槽位，其中顶层 OREF 字段 118,378 个）对 #125932 的入边 = 0；反向闭包只有自身。唯一的「入口」是 EXPR 名（旁路注册表，不是 OREF 边）。
- **EXE 里搜不到这个导出名**：ASCII/UTF-16LE 的 `Test_MissionAndUnitList` 都是 0；而类型化字段名 `MissionAndUnitList_OnlyForTest` 1 处、`IATestAntiRegressionDescriptor` 1 处、`TEnumTestType` 17 处、`SKIRMISH_TEST_` 0 处。同库 `TTypeUnitTag` 深档证明过 EXPR 路径=对象库按名查找键（0x55ec40），但本档**没有定位到读取 #125932 的代码点**。→ 语义是强推断，不是实测。

---

## 2. 15 个 entry 的内容（按 key 排序；实际存储顺序 1..11,14,12,13,15）

`key_id` 是 TEugBInteger 对象；`outer list` 是 key 对应的 TEugBListPBaseClass（非 top、无 EXPR、入度 1）；`槽` 是该外层列表的 wrapper 槽数；`spawn` 是把 1–8 个 TUnitSpawnInfos 的 wrapper 全部展开后的引用条数。

| key | key_id / 导出名（若有） | outer list | 槽 | 不同 wrapper | spawn | wrapper 主题（EXPR 名去掉 SKIRMISH_TEST_） |
|---:|---|---:|---:|---:|---:|---|
| 1 | 123122 / `Resource_PoliticPoints` | 125933 | 6 | 6 | 7 | AA_LowLvl_Simple、AttackHelo_LowLvl_*、AttackHeloAndAA_LowLvl、TransportAAInfantry_LowLvl_Company、TransportHeloRecon_LowLvl_Simple |
| 2 | 123123 / `Resource_MoralPoints` | 125934 | 8 | 3 | 8 | Buratino_HighLvl_Simple、Artillery_HighLvl_Simple ×4、Howitzer_HighLvl_Simple（3 个 wrapper 复用成 8 槽） |
| 3 | 123130 / `CampDynEnvoiOrdrePhase` | 125935 | 5 | 5 | 5 | AttackHelo_HighLvl_Simple、AA_HighLvl_Simple、Tank_HighLvl_Simple/Company、TransportAAInfantry_HighLvl_Simple |
| 4 | 123131 / `CampDynRealisationPhase` | 125936 | 9 | 4 | 9 | 同 key3 的 4 个 HighLvl wrapper（5 个不同对象里去掉 TransportAAInfantry），重复成 9 槽 |
| 5 | 123132 / `CampDynInitPhase` | 125937 | 9 | 2 | 9 | Target_NoWeaponGround_Solo ×6、TransportATInfantry_HighLvl_Company ×3 |
| 6 | 125938（无） | 125939 | 18 | 15 | 18 | Tank_MixedLvl_*NextToForestTop1、Tank_LowLvl_Simple_*（InForest/NextToForest/Bridge/AlphaInZone */AlphaOutZone */BravoNextToOutZoneForest）、Tank_HighLvl_Company_NextToForestTop1/2 |
| 7 | 125940（无） | 125941 | 11 | 11 | 37 | AA_LowLvl_Simple、TransportAAInfantry_LowLvl_SeparatedSimple/Company、TransportHeloRecon_LowLvl_Separated*、TransportAAInfantry_PickTransport*、CompanyMatchMore* |
| 8 | 125942（无） | 125943 | 8 | 8 | 16 | Tank_LowLvl_NoCompany、TransportAAInfantry_LowLvl_NoCompany、AttackHelo_LowLvl_NoCompany、TransportHeloRecon_LowLvl_NoCompany、SameTransportDifferentInfantry、SameInfantryDifferentTransport、MixedTransports、MixedNoCompanies |
| 9 | 125944（无） | 125945 | 5 | 5 | 8 | Tank_LowLvl_Company、TransportAAInfantry_LowLvl_Company、AttackHelo_LowLvl_Company、TransportHeloRecon_LowLvl_Company、MixedCompanies |
| 10 | 125801（无；与曲线 x=10 共享） | 125946 | 6 | 6 | 7 | AA_LowLvl_Simple、TransportAAInfantry_LowLvl_Simple/Company、TransportHeloRecon_LowLvl_Simple/Company、Transports_Company_MixedLvl |
| 11 | 125947（无） | 125948 | 3 | 3 | 8 | Supply_Simple1、Supply_ChooseBestUnit、Supply_ChooseNearest |
| 12 | 125951（无） | 125952 | 3 | 3 | 8 | FOB_Simple1、FOB_ChooseNearest、FOB_ChooseNotEmpty |
| 13 | 125953（无） | 125954 | 4 | 4 | 4 | MoveSafely_WithoutEnemies、MoveSafely_Simple1、MoveSafely_Simple2、MoveSafely_Complexe |
| 14 | 125949（无） | 125950 | 2 | 2 | 2 | Supply_Helico、Supply_Tank |
| 15 | 125955（无） | 125956 | 1 | 1 | 4 | MixedCompanies |
| **合计** | | | **98** | **66**（union） | **150** | |

- 按 key 的**（槽, spawn）**：1:(6,7)、2:(8,8)、3:(5,5)、4:(9,9)、5:(9,9)、6:(18,18)、7:(11,37)、8:(8,16)、9:(5,8)、10:(6,7)、11:(3,8)、12:(3,8)、13:(4,4)、14:(2,2)、15:(1,4)。总和 98 / 150。
- **MapList 的实际存储顺序**（`v.items` 遍历序）是 **1,2,3,4,5,6,7,8,9,10,11,14,12,13,15**；上表按 key 数值排序只是便于阅读。**不要据此重排 entry**（是否有顺序语义见 EDC-T3）。
- 15 个 key 的整数值全部唯一（1..15，无重复；sum=120、mean=8.0）；key 对象 id 与整数一一对应（无重复对象）。
- `key_id` 的 top-level 情况：1–5 这五个 key 是 top-level 且各有 EXPR 名；其余 10 个（6..9,11..15、含 10）都非 top、无 EXPR。**key 的整数值不是内联的，不能只改字节而不动 TEugBInteger。**

### 2.1 key 共享：6 个 key 对象有 dico 以外的引用

| key | key 对象 | 值 | EXPR 名 | 入度 | dico 之外的引用 |
|---:|---:|---:|---|---:|---|
| 1 | 123122 | 1 | `Resource_PoliticPoints` | 3 | `#125795.Value[0]`（pair (1,0.2) 的 x）、`#125797.Value[1]`（pair (30,1) 的 y） |
| 2 | 123123 | 2 | `Resource_MoralPoints` | 2 | `#125798.Value[1]`（pair (40,2) 的 y） |
| 3 | 123130 | 3 | `CampDynEnvoiOrdrePhase` | 2 | `#125799.Value[1]`（pair (50,3) 的 y） |
| 4 | 123131 | 4 | `CampDynRealisationPhase` | 1 | （仅 dico；但自身是具名导出） |
| 5 | 123132 | 5 | `CampDynInitPhase` | 1 | （仅 dico；但自身是具名导出） |
| 10 | 125801 | 10 | —（非 top） | 2 | `#125796.Value[0]`（pair (10,0.5) 的 x） |

> 改 `#123122` 会一次动 4 个语义：EXPR 常量 `Resource_PoliticPoints`、dico key1、`#125795.Value[0]` 的 x=1、`#125797.Value[1]` 的 y=1。`#123123`、`#123130`、`#125801` 同理各有 2 条入边。要只动 dico 的 key，必须 clone 一个 TEugBInteger 再把 key 槽 OREF 换过去。

**按值复用已有节点（观察，未证机制）**：库里同值的 TEugBInteger 不止一个——值 1 有 `123122/123128/125785`，2 有 `123123/123129/125786`，4 有 `123131/125787`，5 有 `123132/125793`；dico 的 key 选的恰是其中 **id 最小（且值 1–5 有 EXPR 名）的那个**。值 10 用的是 `#125801`（库中唯一 10，非 top，来自 pair #125796）。值 6..9、11..15 在库里没有别的同值对象，dico 各用 1 个匿名对象。这像「按值复用/驻留（interning）已有值节点」；也可能只是生成顺序造成，未证（见 `open_questions`）。**所以不能用『搜同值的整数』来定位 key。**

### 2.2 wrapper 复用：98 槽 = 66 个不同 wrapper

- 使用次数分布：**用 1 次 48 个、2 次 9 个、3 次 6 个、4 次 2 个、6 次 1 个**（48+18+18+8+6=98；66 个不同）。
- 18 个被复用的 wrapper：

| wrapper | 名（SKIRMISH_TEST_ 省略） | 次数 | 出现于 key（按槽，显示重复） |
|---:|---|---:|---|
| 125904 | Target_NoWeaponGround_Solo | 6 | 5,5,5,5,5,5 |
| 125808 | Artillery_HighLvl_Simple | 4 | 2,2,2,2 |
| 125830 | Tank_HighLvl_Simple | 4 | 3,4,4,4 |
| 125810 | AA_LowLvl_Simple | 3 | 1,7,10 |
| 125811 | AA_HighLvl_Simple | 3 | 3,4,4 |
| 125815 | AttackHelo_HighLvl_Simple | 3 | 3,4,4 |
| 125851 | TransportATInfantry_HighLvl_Company | 3 | 5,5,5 |
| 125854 | TransportAAInfantry_LowLvl_Company | 3 | 1,9,10 |
| 125833 | Tank_HighLvl_Company | 3 | 3,4,4 |
| 125807 | Buratino_HighLvl_Simple | 2 | 2,2 |
| 125809 | Howitzer_HighLvl_Simple | 2 | 2,2 |
| 125816 | AttackHelo_LowLvl_Company | 2 | 1,9 |
| 125822 | TransportHeloRecon_LowLvl_Simple | 2 | 1,10 |
| 125823 | TransportHeloRecon_LowLvl_Company | 2 | 9,10 |
| 125838 | Tank_LowLvl_Simple_NextToForestTopLight | 2 | 6,6 |
| 125842 | Tank_LowLvl_Simple_AlphaOutZoneOutForest | 2 | 6,6 |
| 125843 | Tank_LowLvl_Simple_BravoNextToOutZoneForest | 2 | 6,6 |
| 125888 | MixedCompanies | 2 | 9,15 |

- **改一个 wrapper 会在所有出现处生效**（如 #125810 同时影响 key1/7/10 的组；#125904 在 key5 里出现 6 次，改它会让 key5 里 6 个组一起变）。
- 15 个 value 外层列表本身**不共享**（各自 1 条入边，仅来自 #125932）；它们只是共用下层 wrapper。66 个 wrapper 的公共属性：全 top-level、全有唯一 `SKIRMISH_TEST_*` EXPR 名、都是 TEugBListPBaseClass。
- 与 `#119948` 的关系：**66 个 wrapper 都不被 IAS 引用**（IAS 直接指向 spawn）；下面 §3。

---

## 3. 镜像：= `TIASkirmishDescriptor #119948.MissionAndUnitList_OnlyForTest`

- `TIASkirmishDescriptor #119948`：top-level，EXPR `$/GFX/Everything/IA_Test`；`NeverMiss=True`、`NoCrit=True`、`GeneralStrategy→TIAGeneralStrategy #120254`；三个 MapList 字段：`MissionAndUnitList_OnlyForTest`（prop 1817，MapList[15]）、`MissionAndFriendList_OnlyForTest`（1818，MapList[1]）、`MissionAndTargetList_OnlyForTest`（1819，MapList[7]）。
- 唯一入边：`TIASkirmishList #119925.IATestAntiRegressionDescriptor`（prop 1812）→ #119948。#119925 是 top=True、无 EXPR、0 入边的单例（另有 `IAStrategyListForSoloCampaign` List[22]、`IAStrategyConfiguration` MapList[3]）。名字链（`IATestAntiRegressionDescriptor`、`IA_Test`、字段 `*_OnlyForTest`、wrapper `SKIRMISH_TEST_*`）都指向 **AI 反回归测试**。
- **逐 key 等比**：把 dico 的 value 链展开（外层 TEugBList → wrapper TEugBList → TUnitSpawnInfos），在 15/15 个 key 上，**外层长度、按 wrapper 分组的组数、每组的 TUnitSpawnInfos 对象 id 序列**全部 == `#119948.MissionAndUnitList_OnlyForTest` 的对应 key（程序按序列比较，不是只比集合）。两边都展开为 **150 条引用 / 115 个不同 TUnitSpawnInfos**；key 的 MapList 存储顺序也完全相同（1..11,14,12,13,15）。
- **结构不同，只是值相等**：IAS 的值是内联 `List<List<TUnitSpawnInfos>>`（key 是 NDF `Int32`，RTTI 为 `TEnumTestType`）；dico 的 value 是 `TEugBListPBaseClass` outer list → `TEugBListPBaseClass` wrapper → TUnitSpawnInfos。**IAS 不引用任何 wrapper、outer list 或 dico**；dico 也不引用 IAS 的任何 list 对象。两者共享的只有 **115 个 TUnitSpawnInfos 叶子**。所以改 dico 的结构/指针不会传播到 IAS；改共享叶子两边都变（EDC-T6）。
- **key 语义强推断 = TEnumTestType**：RTTI L11848–11851 是 `TFastHashMap<TEnumTestType@IAStrat@IA@Eugen, evector<evector<refptr<TUnitSpawnInfos>>>>` 的 `TPropertyTraits` / `TTypedPropertyTraitsDico` / `TPropertyTraits<enum>`（L12082 为同 map 的 `TPropertyFastAndDumbReadWriteField`）。`TMacroActionDescriptor_Test.TestType` 也是同枚举（14 个对象，1..14 各一次）。dico 的 key 整数恰是 1..15、同顺序、同分组，故 dico 的 TEugBInteger 键**很可能就是**这 15 个 TEnumTestType 值；但 NDF/EXE 没有枚举成员名，`TestType` 只到 14（缺 15），n↔n 映射未证。
- **dico 只镜像 UnitList**：不镜像 `MissionAndTargetList_OnlyForTest`（61 条引用 / 26 不同）与 `MissionAndFriendList_OnlyForTest`（3 条引用 / 3 不同）。
- **不是 102 个 wrapper 的全集**：全库 unit wrapper = **102** 个（Value 全为 TUnitSpawnInfos 的 TEugBListPBaseClass；共 166 条引用 = 166 个不同 TUnitSpawnInfos）。dico 只引用 **66** 个（98 槽）；余 **36** 个不在 dico：21 个仅被 TargetList 引用、2 个仅被 FriendList 引用、13 个不在任何 OnlyForTest 列表。
- 结论：**#125932 很可能是 AI 反回归测试 Mission 名单的 generic-value 镜像/导出**（另一份是 #119948 的 typed 字段），不是单位/通用玩法配置。运行时读哪一份、`OnlyForTest` 是否只在测试构建跑，**未证**。

---

## 4. 引用、入边与共享

### 4.1 出边（30 条，全部在 Value 的 MapList 里）

| 目标类 | 边数 | 不同目标 | 说明 |
|---|---:|---:|---|
| TEugBInteger | 15 | 15 | MapList 的 key 槽（含 5 个有 EXPR 名的常量） |
| TEugBListPBaseClass | 15 | 15 | MapList 的 value 槽（15 个外层 mission list，均为非 top） |
| **合计** | **30** | **30** | 30/30 第二 u32 与目标 class_id 相等 |

- 没有直接指向其它 TEugBFloat/WideString/Boolean、TPoolModel、TUnitSpawnInfos 或任何单位描述符的边；这些都在展开链的更深层。
- 经 value 链可达：**15 outer → 98 wrapper 槽 → 66 个不同 wrapper → 150 条 TUnitSpawnInfos 引用 → 115 个不同 spawn**。前向闭包（含自身）：**2,966 对象 / 163 类**（TModuleSelector 276、TGfxDescriptorAnimation 190、TGdcFastAccessKey 188、TDepictionDescriptor 180、TUIResourceTexture 121、TUnitSpawnInfos 115、TEugBListPBaseClass 81 = 15 outer + 66 wrapper …）。

### 4.2 入边（0 条）

- 全库 126,019 对象 / 385,812 个 ObjectReference 槽位（递归 List / MapList key+value / Map，**含顶层 OREF 字段 118,378 个**）→ #125932 = **0**。全库有 421 个 0xFFFFFFFF 无效 OREF，都不在本对象。
- 没有 `TIASkirmishDescriptor`、单位、模块、`TShowRoom*`、`TLimitationPerUnit` 等任何字段指向它；`#119948` 是值镜像而不是引用者。
- 唯一「可达入口」是 EXPR：`$/GFX/Everything/Test_MissionAndUnitList`。所以「0 入边」不等于死数据，但消费者未定位。

### 4.3 T-34 可达性

- 从 `Unit_T34_85M #19914` 按 ObjectReference（含 Map/MapList 递归）做闭包：**295 对象 / 107 类，TEugB* = 0、本类 = 0**。T-34 的伤害 Common #47511 在闭包内，其 `SuppressDamagesRegenRatio` 是内联 `List<EugFloat2>`（数值与 #125794 相同但无引用边）。
- 反向：从 #125932 的前向闭包不含 #19914。两者互不可达。
- `data/editor/project.json` 里 `TEugBDico`、`125932`、`Test_MissionAndUnitList` 均 0 命中；`unit_editor.py` 与 `/unit` 当前操作不到本类；没有 ControllerName/槽名 → **不是模块，别挂到单位上**。

### 4.4 稀有性：MapList 用对象作 key

- 全库 47 个 ObjectReference-as-MapList-key 槽位：本类 `Value` 15 个 + `TWargameDeckEndOfMissionRules.ComboToRebuild` 32 个（key 是 TUniteAuSolDescriptor）；另有 2 个 `T_MAP` key OREF 是 TWorldInterface 的 0xFFFFFFFF 无效引用（`TViewVariantDescriptor` 深档:129 记 49 处含 2 Map）。**本类是唯一以 TEugBInteger 作 MapList key 的字段**，在 NDF 的 MapList 语义里是少数派——不要把「MapList 就是 string→value」的直觉套过来。

---

## 5. 它到底在干什么（分级结论）

- **确定（数据事实）**：本类 = 唯一一个 MapList 型 TEugB* 容器；唯一实例 #125932，`Value=MapList[15]`，15 个 TEugBInteger key（值 1..15，存储 1..11,14,12,13,15）→ 15 个 TEugBListPBaseClass 外层 list；展开 98 槽 / 66 wrapper / 150 引用 / 115 个不同 TUnitSpawnInfos；top-level，唯一 EXPR `$/GFX/Everything/Test_MissionAndUnitList`，0 条 OREF 入边，30 条出边；前向闭包 2,966/163；T-34 闭包 0；与 #119948.MissionAndUnitList_OnlyForTest 逐 key 序列相等；EXE 里有 `TEnumTestType`/`MissionAndUnitList_OnlyForTest`/`IATestAntiRegressionDescriptor` 字串但没有 `Test_MissionAndUnitList`；编辑器不覆盖。
- **强推断 A（AI 反回归测试数据的 generic 镜像）**：dico 的 15 个 TEnumTestType key、逐 key 的 Mission 名单与 `IA_Test`/`IATestAntiRegressionDescriptor`/`OnlyForTest`/`SKIRMISH_TEST_*` 的命名互相印证。最合理的解释是：同一个 AI 测试 Mission 名单有两份表示（typed 的内联 MapList 与 generic 的 TEugB 字典），dico 是镜像/导出。
- **强推断 B（键值 = TEnumTestType 枚举）**：RTTI 的 typed 字段 key 类型是 TEnumTestType；dico key 值集合/顺序/分组完全一致。但枚举成员名、n↔n 对应未证。
- **中等推断 C（值节点复用/驻留）**：key 1–5 选了有 EXPR 名的现有值，10 选了唯一同值的 pair 节点，6..9/11..15 新建；像按值复用已有 TEugBInteger，未证。
- **未知**：谁/何时读 dico；读 dico 还是读 #119948；`OnlyForTest` 是否在正式构建启用；key 查找按 value 还是对象身份；重复 key 行为；存储顺序来源；该类的 C++ 真实类型；options/save 系统是否使用类（本实例是测试数据，不代表类只用于测试）；其它 NDF/DLC 是否还有实例。

---

## 6. 怎么用 / 怎么改

### 6.1 只读定位（已验证）

```python
import sys; sys.path.insert(0, 'core')
import ndf
n = ndf.load('data/ndf/everything.ndfbin')
C = n.classes.index('TEugBDicoPBaseClass')          # 374
o = [x for x in n.objects if x.class_id == C][0]     # 125932，唯一
v = dict(o.props)[1995]                              # T_MAPLIST
print(v.length)                                      # 15
for k, val in v.items:
    kid = k.value[0]; vid = val.value[0]             # k.value == (kid, 367), val.value == (vid, 370)
    key_int = dict(n.objects[kid].props)[1987].value
    outer = dict(n.objects[vid].props)[1990]         # List of wrapper TEugBListPBaseClass
    slots = [it.value[0] for it in outer.items]
    spawn = [it.value[0] for w in slots for it in dict(n.objects[w].props)[1990].items]
    print(key_int, vid, len(slots), len(spawn))
# 名字（EXPR 树）：#125932 -> $/GFX/Everything/Test_MissionAndUnitList
```

- `/unit` 式对象页如要支持它：把 `Value` 渲染成 15 行「键整数（来自 TEugBInteger.Value）→ 外层 TEugBList 链接 → wrapper 链接 → TUnitSpawnInfos」；键 1–5 是具名常量，点击 key 应提示「共享位置」；不要把它当模块挂到单位。
- 数据快照校验：`n.objects[125932].offset=18617426`；`v.off`（读完 items 后）应为 `18617922`；下一对象 `#125933` 在 `18617926`。

### 6.2 编辑（只在副本上）

仓库的 `core/ndf_edit.NdfEditor.set_scalar` 只支持数值/Bool，**不支持 MapList/ObjectReference**；没有 List/MapList 写入器。`core/ndf_build` 只有 `rebuild` 与 `clone_object`。

1. **等长替换一个 key / value 指针**：按 §1.2 的字节布局 patch（record 起点 = `n.objects[125932].offset`）。
   - key 槽目标 oid：`offset + 24 + 32*i`（cid 在 `+28`，必须 = 367）
   - value 槽目标 oid：`offset + 40 + 32*i`（cid 在 `+44`，必须 = 370）
   - 每个槽还带 `0x09`/`0xBBBBBBBB` 前缀，**不是 8 字节**；不要覆盖前缀。改完 `NdfEditor.to_bytes()` / `ndf_container` 重打包，再用 `ndf.load` 读回校验。
2. **增删 entry / 改 count**：重写 #125932 的 OBJE 记录（count 在 `offset+12`），把新 OBJE section blob 交给 `core/ndf_build.rebuild`（重排 TOC/偏移）。**CHNK 只有 8 字节 `(0, 126019)`、没有 per-object offset 表（已验）**；对象数不变时 TOPO 不用动。没有现成序列化器，要自己写并做 round-trip（EDC-T3）。
3. **clone / 新对象**：`ndf_build.clone_object(cont, doc, 125932)` 原样复制 500B 记录、新 id = 126019（自动进 TOPO），但**不**新增 EXPR/TRAN，也不改任何父指针；`Value` 仍指原 keys/values。要按名访问必须同步 TRAN token + EXPR 节点（无工具、EXPR 变长要重建）。克隆出来的对象不是「新 dico 名」。
4. **改 key 值 / 改共享成员**：改 key 整数值 = 改 TEugBInteger 的 Value（会在共享位置连锁）；要独立就 clone TEugBInteger（或新建对象并修 OREF cid=367）再只换 key 槽。改 wrapper = 改所有出现它的 key/槽（表见 §2.2）。**改前先看入边**（`relations.sharing`）。
5. **要改实际玩法 / AI 测试**：
   - 普通单位/平衡/军械库：**不要改本类**（不是单位图的一部分）。
   - AI 反回归测试名单：真实 typed 字段在 `TIASkirmishDescriptor #119948.MissionAndUnitList_OnlyForTest`（内联 List<List<TUnitSpawnInfos>>）；改 spawn / wrapper 清单 / Descriptor 见 `TUnitSpawnInfos` 深档。dico 只覆盖 UnitList 的 66 个 wrapper，且运行时读哪份未知；要维持两份一致必须同时改（结构不共享，只有 115 个叶子共享）。
   - 在 EDC-T1 出结果之前，不要把「改了 dico」当作会改变 AI 测试行为。

### 6.3 实验规格（全部 `not_run`，交 lead 统一测试通道）

| id | 问题 | 做法（简述） | 判读 |
|---|---|---|---|
| EDC-T1-dico-vs-ias-read | 运行时读 dico 还是 #119948 | A：只在 #125932 的 key1 外层 #125933 把槽 0 的 #125810→#125808（等长 OREF；IAS 不动）；B：只改 #119948.MissionAndUnitList_OnlyForTest[key1] 第一组 #120110→#120117（dico 不动）；跑启用 IA_Test/反回归的 AI 对 AI（固定图/种子/难度） | A 变 B 不变→读 dico；B 变 A 不变→读 #119948；都变→共享叶子/两处都读；都不变→不读这套 OnlyForTest |
| EDC-T2-key-value-vs-identity | key 按 TEugBInteger.Value 还是对象身份 | A：只把 #125938（key6，入度 1）Value 6→16；B：6→7（与 #125940=7 重复）；不改 #119948/wrapper；跑同一 AI 场景，看 key6 组（18 wrapper/18 spawn）与 key7 组（11/37） | A 变 key16/失效→按值取键；A 不变→按身份或遍历顺序；B 报错/覆盖→有唯一性假设 |
| EDC-T3-maplist-writer-roundtrip | MapList 写入/重建；entry 顺序语义 | 自写：复制 500B 记录，count 15→14 删 key15（或交换 entry0/1），拼回 OBJE，`ndf_build.rebuild`；`ndf.load` 读回校验；另做只交换 entry 顺序的副本跑 EDC-T1 场景 | 读回一致→可写；交换顺序行为不变→key 查表；变→迭代有语义 |
| EDC-T4-shared-key-hazard | 共享 key 的连锁 | #123122（Value 1，入度 3）Value→2，观察 dico key1、#125795/#125797 曲线、Resource_PoliticPoints；对照：clone 新 TEugBInteger 只换 #125932 的 key OREF | 三处同变→共享；clone 后只 dico 变→独立 |
| EDC-T5-wrapper-reuse | wrapper 复用传播 | 只改 #125810.Value 一条 spawn（如 #120110），#119948 与三个外层列表不动；跑 AI 场景看 key1/7/10 的同组是否一起变；对照只改 #125933 槽 0 的 wrapper 指针 | wrapper 变→三个 key 同变；只改槽→只 key1 变 |
| EDC-T6-shared-leaf-parity | 共享叶子 | 选共享 TUnitSpawnInfos（如 #120110）改 Descriptor/NbUnitByLevel（原地等长）；从 dico 与 #119948 两链展开确认都变；跑 AI 场景 | 两链同变→共享叶；只一变→不是同对象（与数据矛盾） |
| EDC-T7-expr-name-dependency | 是否按 EXPR 名查 dico | 只把 EXPR 树 `$/GFX/Everything/Test_MissionAndUnitList` 叶子的 oid 改成 0xFFFFFFFF，`rebuild` 替换 EXPR；对象/Value/IAS 全不动；跑 AI 场景 | 断名后有差异→按 EXPR 名读；无差异→不读 dico 或名不参与 |
| EDC-T8-clone-and-newname | clone 路径 | `clone_object(cont,doc,125932)` → id 126019、top=True；读回确认 Value 相同、原对象不变、无 EXPR；接入需改父/EXPR | 读回一致→clone 可行；无新名→需 TRAN+EXPR 同步 |

### 6.4 未决问题（摘自 JSON `open_questions`）

- 按 EXPR 名读 #125932 的代码在哪？0 条 OREF 入边、EXE 无 `Test_MissionAndUnitList`/`SKIRMISH_TEST_` 字串；是否被读、何时读未知。
- dico 与 #119948.MissionAndUnitList_OnlyForTest 值全等：读哪份、两份都读，还是 OnlyForTest 只在内部构建跑？
- key 查找按 TEugBInteger.Value 还是对象身份？重复 key 覆盖/报错/先到先得？存储顺序 1..11,14,12,13,15 从哪来？
- 15 个 key 的语义（TEnumTestType 强推断）与枚举成员名；TMacroActionDescriptor_Test 只 1..14（缺 15=MixedCompanies）如何对应？
- dico 是自动生成的吗？谁维护和 #119948 的同步？为什么只镜像 UnitList、为什么只用 66/102 个 wrapper？
- key 1..5 为什么选有导出的同值对象、10 为什么是 #125801？是否 TEugB 值节点按值 interning？
- C++ 真实类型 / `PBaseClass` 的准确含义；TInScopeMetaClass / TEugBMutableDicoPBaseClass（NDF 0 实例）的运行时关系；options/save 是否也用该类？
- 对象 id 的交错生成顺序（key 整数 123xxx/125938…、outer 125933…、wrapper 125807…）；其它 NDF/DLC 是否还有实例或别的 key 类型。

---

## 7. 坑（按严重度）

1. **不是模块**：没有 ControllerName/槽名；不在任何单位 Modules；不在 T-34 的 295 对象闭包；`data/editor/project.json` 无本类/无 #125932。不要用 `unit_editor.py link` 或在单位页找它。
2. **Value 是 MapList，不是 List**：15 个 entry × (key,value) 两个 ObjectReference；不是内联整数，也不是 `Map`（0x22）。别把它当 TEugBListPBaseClass 的 List 来改。
3. **key 是 TEugBInteger 对象**（class 367）；整数在它的 Value（prop 1987）。改 key 值会共享连锁；换 key 必须改对象或 OREF。
4. **存储顺序不是数值序**：1..11,14,12,13,15。不要重排；顺序是否有语义未知（EDC-T3）。
5. **共享 key 常量**：1 `#123122`（3 入边：EXPR Resource_PoliticPoints、#125795.Value[0]、#125797.Value[1]）、2 `#123123`（2，含 #125798 y）、3 `#123130`（2，含 #125799 y）、10 `#125801`（2，含 #125796 x）、4 `#123131`/5 `#123132`（各 1 但都有 EXPR 名）。直接改会连着默认压制恢复曲线/具名常量一起变——要动先 clone。
6. **同值 TEugBInteger 不止一个**（值 1 有 123122/123128/125785；2 有 123123/123129/125786；4 有 123131/125787；5 有 123132/125793）。dico 用的是 id 最小/有导出的那个；按数值搜再改可能改错对象。
7. **wrapper 复用**：98 槽只含 66 个不同 wrapper；#125904 在 key5 出现 6 次；#125810 key1/7/10；#125808 key2 ×4；#125830 key3/4 ×4；#125854 key1/9/10；改一个 wrapper 多处同变。
8. **0 入边 ≠ 死数据**：top-level + EXPR 名存在；同库 TTypeUnitTag 已证按 EXPR 路径查对象库。但读取点未定位（EXE 无该名）。
9. **镜像不是共享树**：dico 与 #119948 逐项同值；IAS 直接内联 List<List<TUnitSpawnInfos>>，不引用 wrapper/outer/dico。改 dico 结构不传播；共享的只有 115 个 TUnitSpawnInfos 叶子。
10. **dico 只覆盖 66/102 个 unit wrapper**（98 槽）；余 36 个（21 target-only、2 friend-only、13 无列表）不在 dico。它不是全部 wrapper 的镜像。
11. **测试数据，不是玩法数据**：Test_MissionAndUnitList / *_OnlyForTest / IA_Test / IATestAntiRegressionDescriptor / SKIRMISH_TEST_* 都指向 AI 反回归；改它对普通单位/平衡不应有影响，是否正式构建启用未证。
12. **别和 TEugBListPBaseClass / TEugBPBaseClass / TEugBBase / TEugBPairPBaseClass 混**，也别和 `TTypedPropertyTraitsDico<...>` 通用字典 trait / TMap(0x22) / TFastHashMap 混。Dico 类是唯一的 MapList 容器。
13. **key 查找语义未知**：按 TEugBInteger.Value 还是对象身份；重复 key 覆盖/报错未知。改 key 值可能整组失效（EDC-T2 / EBI-T5）。
14. **二进制写入坑**：每个 OREF 槽 16 字节（0x09 + 0xBBBBBBBB + oid + cid），不是 8 字节；cid 必须=目标 class_id（367/370）；`ndf_edit.set_scalar` 不支持；增删 entry 必须重写记录并 rebuild；无 MapList 写入器。
15. **只 clone 不命名**：`ndf_build.clone_object` 可复制 #125932（新 id 126019、top=True），但不生成 TRAN/EXPR，父对象不指向它；要按名访问需同步 TRAN + EXPR 节点（无工具）。
16. **15 个 key ≠ 14 个 Test 宏**：TestType 1..14 各一次，Mission key 有 15（key15 MixedCompanies）；同枚举不证明 n↔n 对应；不要把 key 当通过/失败标志或官方枚举名。
17. **没有入边不等于可以放心删/补**：整个对象只靠 EXPR 名登记；删改可能毫无影响，也可能只影响未定位的读取路径——先做实验。
18. **T-34 的默认曲线不是它的下游**：#47511 的 SuppressDamagesRegenRatio 是内联 List<EugFloat2>，数值与 #125794 相同但无引用边。

---

## 8. 证据、来源与复现

### 8.1 数据指纹与重算

- `data/ndf/everything.ndfbin`：1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 30,362 STRG / 16,219 TRAN / 30,258 top-level；EXPR 15,874 条路径唯一；全库 385,812 个 OREF 槽位（含顶层字段 118,378；421 个 0xFFFFFFFF 空引用）。
- 本类：class_id 374；声明属性仅 prop_id 1995（Value）；唯一实例 #125932；top=True；记录 offset 18,617,426、长度 500 B；Value 0x12 MapList[15]；30 个 OREF 全部 class_index 合法；0 入边。
- key/值/展开/镜像/闭包数字见 §0 表与 §2–§4；全部由只读脚本重算，脚本片段见 JSON `reproduction`。

### 8.2 主要来源

- `docs/modules/DEEP_PLAN.md` §2（字段/验收）；`data/reports/schema_reference.json:29950–29967`；`docs/UNIT_SCHEMA.md:624`；`core/class_gloss.py:132`。
- [`docs/NDF_DATA_GRAMMAR.md`](../../NDF_DATA_GRAMMAR.md):39–84（0x12 MapList、0xBBBB ObjectReference、弱类型指针）、229–248（MapList 的 key→value 另一例）。
- [`core/ndf.py`](../../../core/ndf.py):269–292（T_MAPLIST 解析）、336–337（OREF）；[`core/ndf_edit.py`](../../../core/ndf_edit.py):56–85（只标量）；[`core/ndf_build.py`](../../../core/ndf_build.py):52–136（rebuild/clone）。
- [`archive/shelved/reverse_engineering/re_rtti.txt`](../../../archive/shelved/reverse_engineering/re_rtti.txt):354–377（家族；L358 本类、L374 ListPBaseClass）、411–414（InScope/Mutable）、5383–5385（evector<refptr<TEugBBase>>、dico<TEugString, refptr<TEugBBase>> traits）、10296–10311（EugB options/save 语境）、11848–11851（TEnumTestType → evector<evector<refptr<TUnitSpawnInfos>>> 的 dico trait）。
- `data/orig/WarGame3.exe.orig`：名称块 0x154d640/0x154d658、RTTI 0x19e8d94、0x19e9601、0x19e963c、0x154e324；字符串计数见 §1.3 / JSON `exe_evidence`。
- 同库深档：[`TEugBListPBaseClass.md`](TEugBListPBaseClass.md):150–177,220–230（dico 的 15 key/镜像/入边）；[`TEugBInteger.md`](TEugBInteger.md):172,235,253–271,334,357（key 共享/EBI-T5）；[`TEugBWideString.md`](TEugBWideString.md):234–239,302（镜像节）；[`TUnitSpawnInfos.md`](TUnitSpawnInfos.md):214–224,346,375；[`TMacroActionDescriptor_Test.md`](TMacroActionDescriptor_Test.md):57–58,88–91,159–164；[`TViewVariantDescriptor.md`](TViewVariantDescriptor.md):129（49 处 OREF key）。
- EXPR 解析法：[`audit_j20_native.py`](../../../archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py):93–116。
- 社区检索（2026-12-22）：`archive/research/{WGRD-Mod-Toolkit-src,rd_mod-src,WRG-Patcher-src,WGRD-Mod-Manager-src}` 对 EugB / TEugBDicoPBaseClass / DicoPBaseClass / PBaseClass / MapList / Test_MissionAndUnitList / TEnumTestType 均 **0 命中**；web_search 上述关键词无 WGRD 相关字段资料。旧浅层 `docs/modules/00-overview.md`、`05-identity-logic.md` 对 EugB/Dico 0 命中。

### 8.3 对旧档的修正

- **`TEugBWideString.md` §4.4（约 L238）仍写「两边共享 102 个 unit wrapper」**：102 是全部 unit wrapper 数；dico 只引用 **66** 个不同 wrapper（98 槽），36 个未用；两边共享的是 **115 个 TUnitSpawnInfos 叶子**（结构值相等），不是 wrapper 对象（IAS 不引用 wrapper）。`TEugBListPBaseClass.md` §2.3 已改正，本档再确认。
- `TEugBListPBaseClass` 深档的 15 key 表、顺序、98/66/150/115、15/15 镜像与本轮逐项重算一致；本档补充 MapList 二进制布局、key 共享、wrapper 复用矩阵与 EXE/RTTI 证据。
- 旧浅层 00-overview / 05-identity-logic 没有本类条目；archive 浅审计只记录 count=1 / sample #125932 / Value 未释义。

### 8.4 核心复现

```python
import sys, struct, collections; sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
C = n.classes.index('TEugBDicoPBaseClass')              # 374
L = [o for o in n.objects if o.class_id == C]           # [125932]
o = L[0]; v = dict(o.props)[1995]
print(o.top, hex(v.type), v.length)                     # True 0x12 15
print([(dict(n.objects[k.value[0]].props)[1987].value, val.value[0]) for k,val in v.items])
# [(1, 125933), (2, 125934), ..., (11, 125948), (14, 125950), (12, 125952), (13, 125954), (15, 125956)]
outer = [dict(n.objects[val.value[0]].props)[1990] for k,val in v.items]
print([len(x.items) for x in outer])                    # [6,8,5,9,9,18,11,8,5,6,3,2,3,4,1]
ws = [it.value[0] for x in outer for it in x.items]
print(len(ws), len(set(ws)))                            # 98 66
spawn = [it.value[0] for w in ws for it in dict(n.objects[w].props)[1990].items]
print(len(spawn), len(set(spawn)))                      # 150 115
# EXPR: off,size=n.sections['EXPR']; 按 (tok,oid,cc) 递归 -> exp[125932]=='$/GFX/Everything/Test_MissionAndUnitList'
# raw: s=o.offset; struct.unpack_from('<4I', n.data, s) -> (374, 1995, 0x12, 15)
#      key oid @ s+24+32*i, value oid @ s+40+32*i, END 0xABABABAB @ s+496
# mirror: ias=dict(n.objects[119948].props)[1817]; group 序列比较 -> True (15/15)
```

- 15 个 key 共享/inbound 与 18 个复用 wrapper 的完整表在 JSON `relations.sharing`；15 个 entry 的逐槽 wrapper id 在 `dico_entries`。
- 更多证据（18 条）+ 4 条社区检索 + 6 条 EXE 证据 + 8 条实验规格在 JSON；`tests` 全部 `not_run`，未启动游戏、未改 NDF。

---

*档案作者：deep-eugbdicop · 2026-12-22 · 只读分析；两套表示的值镜像关系为强推断，运行时读取路径未实测。*
