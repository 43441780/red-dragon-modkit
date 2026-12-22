# TEugBListPBaseClass · EUG-B 列表基础类（深度档案）

> 状态 `needs_test` · 置信度：结构/计数 **确定**，运行时用途 **推测** · 作者 `deep-eugblist` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / 126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json` + `archive/shelved/reverse_engineering/re_rtti.txt` + `data/orig/WarGame3.exe.orig` 只读名串 + 仓库/社区检索。
> **没有启动游戏、没有改 NDF；`tests` 全部是 `not_run` 的实验规格。** 同源 JSON：`data/modules/deep/TEugBListPBaseClass.json`（字段/数组更全，含逐项 ID）。

---

## 0. 一句话

**TEugB* 动态值家族的列表节点：`Value` 是一个内联 `List<ObjectReference>`，可装 TUnitSpawnInfos / TPoolModel / 嵌套的 TEugB 列表 / 整数 / 浮点 / 宽字符串对象。187 个实例中，167 个 top-level 列表各有唯一 EXPR 导出名（`$/GFX/Everything/...`）；它不是单位模块，没有任何非 TEugB 字段引用它。**

| 指标 | 值 |
|---|---:|
| class_id / 唯一属性 | **370** / `Value`（prop_id **1990**） |
| 实例数 / 排名 | **187** / 56（375 类中） |
| 有 Value / 无 Value | **186** / **1**（`#125925`，props=`[]`） |
| top-level / 非 top | **167** / **20** |
| EXPR 导出 | **167**（= 全部 top-level；20 个非 top 全无） |
| Value 长度 | 1–18（元素 **387** 个，全为 ObjectReference） |
| 元素目标 | TUnitSpawnInfos 166、TPoolModel 107、TEugBListPBaseClass 103、TEugBInteger 8、TEugBFloat 2、TEugBWideString 1 |
| ObjectReference 入边 | **118**（TEugBDicoPBaseClass 15 + 本类 103） |
| 非 TEugB 入边 | **0** |
| T-34 引用闭包 | 295 对象 / 107 类，其中 TEugB* = **0** |
| 空对象 / 空列表 | 1 个无属性对象；**0** 个写出的空 List |

**187 个实例六组**：102 个 TUnitSpawnInfos 包装 + 62 个 TPoolModel 包装 + 15 个 dico 内层 outer list + 1 个 pair 父列表 #125794 与 5 个 pair 子列表 + 1 个 `["Damage"]` 列表 #123348 + 1 个空对象 #125925。

---

## 1. 它是什么

### 1.1 TEugB* 家族与类号

`TEugBListPBaseClass` 的 RTTI 名 `.?AVTEugBListPBaseClass@Eugen@@`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L374），与 `TEugBBase`（L354）、`TEugBBoolean`、`TEugBInteger`、`TEugBFloat`、`TEugBWideString`、`TEugBDicoPBaseClass` 等同属 Eugen 的动态值系统；同族 RTTI 还有 28 个 TEugB* 名（含基类）与 `TEugBMutable*`（可变）变体，如 `TInScopeMetaClass<TEugBListPBaseClass>`（L413）、`TEugBMutableListPBaseClass`（L414）。

NDF 里实际实例化的只有 6 类 / **2,882** 个对象：

| 类 | class_id | Value prop_id | 实例 | top-level | EXPR 导出 |
|---|---:|---:|---:|---:|---:|
| TEugBWideString | 366 | 1986 | 2660 | 2659 | 2659 |
| TEugBInteger | 367 | 1987 | 30 | 17 | 17 |
| TEugBFloat | 369 | 1989 | 3 | 1 | 1 |
| **TEugBListPBaseClass** | **370** | **1990** | **187** | **167** | **167** |
| TEugBBoolean | 371 | 1991 | 1 | 1 | 1 |
| TEugBDicoPBaseClass | 374 | 1995 | 1 | 1 | 1 |
| **合计** | | | **2,882** | **2,846** | **2,846** |

- `TEugBBase` 本身只有 RTTI，没有 NDF class / 实例。类表尾部 366–374 之间夹着 3 个非 TEugB 枚举类：`TEnumResourceList`(368)、`TEnumAlertMessageType`(372)、`TEnumUnitTypeForPool`(373)，它们是枚举单例，不是本家族。
- **不变量（本轮发现）**：整个 TEugB* 6 类中，`top-level` 个数与 `EXPR 导出` 个数**完全相等（2,846 = 2,846）**——每个 top-level 对象恰有 1 条唯一导出，每个非 top 对象 0 条。本类：167/167 与 20/20；TEugBWideString 唯一的非 top `#123349` 恰是唯一无导出的宽串。这强烈说明 TEugB* 值对象是被『top-level 值表 + EXPR 路径名』管理的。

### 1.2 Schema 与 Value 的物理形态

`core/ndf.py` 读出的 `class_id=370` 类只有 1 个声明属性 `Value`（prop_id 1990，`schema_reference.json:29876–29895`，fill=0.995；与 `docs/UNIT_SCHEMA.md:318` 的 187/1/Value 一致）。

- **186/186 有值的 Value 类型都是 17 = `0x11 T_LIST`**，不是 MapList、不是内联字符串、不是标量。
- **387/387 个元素都是 `0xBBBBBBBB ObjectReference`**（8 字节：u32 目标对象 id + u32 目标 class index）。逐条验证：387/387 的第二个 u32 等于目标对象的 `class_id` 索引（`TUnitSpawnInfos=332`、`TPoolModel=346`、`TEugBListPBaseClass=370`、`TEugBInteger=367`、`TEugBFloat=369`、`TEugBWideString=366`）。
- `Value` 是**内联在对象记录里的列表**，不是指向独立 list 对象的引用；增加/删除元素会改变对象记录长度。元素是弱类型的 ObjectReference，语义由父/子关系决定。
- 没有 `Name`、没有 key、没有 size/类型约束字段；**名字来自 EXPR 导出路径**。
- `PBaseClass` 大概是“指向基类对象的多态指针”（`refptr<TBaseClass>` / `refptr<TEugBBase>`；RTTI L5383–5385 有 `evector<refptr<TEugBBase>>`、`dico<TEugString, refptr<TEugBBase>>` 的 trait）。这是推断；实证是元素可指向 6 种不同类，包括非 TEugB 类。

**长度分布（186 个有值对象）**：

| 长度 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 9 | 11 | 18 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 列表数 | 105 | 44 | 14 | 7 | 3 | 5 | 4 | 2 | 1 | 1 |

共 387 元素；均值 2.0806，中位 1，最大 18（`#125939`，dico key6 的外层列表）。**没有长度为 0 的 Value**；唯一无 Value 的对象 `#125925` 是 props=[]（连属性都不写），不是写了空 List。

### 1.3 EXPR 导出：top-level 才能有名字

EXPR 解析按 `archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93–116` 的 `(u32 token, u32 oid, u32 child_count, child_count×u32 relative offset)` 递归，token 文本在 `TRAN`。全树 **15,874 条路径、全部唯一（0 碰撞）**。本类 **167 条**，正好是全部 167 个 top-level 列表；20 个非 top 列表 0 条。

| 导出路径末段 | 数量 | 对象 |
|---|---:|---|
| `SKIRMISH_TEST_*` | **103** | 102 个 unit wrapper + 空对象 `#125925`（`SKIRMISH_TEST_NoTarget_MoveSafely`） |
| `PoolModelList_*` | **59** | 59 个 pool wrapper |
| `PoolModel_Capture_*` | **3** | `#125965` / `#125966` / `#125967` |
| `DepictionMaterialTags_Damage` | **1** | `#123348`（`["Damage"]`） |
| `DefaultSuppressDamagesRegenRatio` | **1** | `#125794`（5 对默认曲线） |

全部以 `$/GFX/Everything/` 为前缀。代表路径：

| id | EXPR 导出 | 对象/值 |
|---:|---|---|
| 125794 | `$/GFX/Everything/DefaultSuppressDamagesRegenRatio` | 5 个 pair 子列表 → `[(1,0.2),(10,0.5),(30,1),(40,2),(50,3)]` |
| 123348 | `$/GFX/Everything/DepictionMaterialTags_Damage` | `[TEugBWideString #123349 "Damage"]` |
| 125807 | `$/GFX/Everything/SKIRMISH_TEST_Buratino_HighLvl_Simple` | `[TUnitSpawnInfos #120117]` |
| 125810 | `$/GFX/Everything/SKIRMISH_TEST_AA_LowLvl_Simple` | `[TUnitSpawnInfos #120110]`（→ ZSU-23-4V1 Shilka，`NbUnitByLevel=[1,0,0,0,0]`） |
| 125925 | `$/GFX/Everything/SKIRMISH_TEST_NoTarget_MoveSafely` | **props=[]**（缺 Value） |
| 125957 | `$/GFX/Everything/PoolModelList_AirStrikeNeut` | `[TPoolModel #120722]` |
| 125965 | `$/GFX/Everything/PoolModel_Capture_Marine_CN` | `[TPoolModel #120611]` |
| 125932 | `$/GFX/Everything/Test_MissionAndUnitList` | TEugBDicoPBaseClass（dico，不是本类；15 key→15 个本类外层 list） |
| 119948 | `$/GFX/Everything/IA_Test` | TIASkirmishDescriptor（含 `MissionAndUnitList_OnlyForTest`） |

非 top 的 20 个 = 15 个 dico 内层 outer list（`125933,125934,125935,125936,125937,125939,125941,125943,125945,125946,125948,125950,125952,125954,125956`）+ 5 个 pair 子列表（`125795–125799`）。它们**没有**导出名。

**EXPR 是“按名查找表”，不是字段边。** 同库 `TTypeUnitTag` 深档（`docs/modules/deep/TTypeUnitTag.md:57–68,99–107`）定位了 `0x55ec40` 的对象库按路径查表 + `dynamic_cast` 机制；本档没有定位到读这些列表的调用点。导出只证明对象被登记为可按名查找的全局资源。

### 1.4 与相邻命名默认值的关系（强旁证）

在同一段 top-level 导出里，#125794 前后是一组明显同主题的“默认值常量”：

- `#125791` `DefaultSuppressionDamages` = **800**（TEugBInteger）
- `#125792` `DefaultValueToGetStunned` = **300**
- `#125793` `DefaultStunDamagesRegen` = **5**
- `#125794` `DefaultSuppressDamagesRegenRatio` = **[(1,0.2),(10,0.5),(30,1),(40,2),(50,3)]**（本类，5 对）
- `#125788` `EnableHelpF1` = **True**（TEugBBoolean）；`#125785–787` `BoneOperator_Translate/PreRotate/PostRotate` = 1/2/4（TEugBInteger）

其中 800 / 300 / 5 分别等于 `TModernWarfareCommonDamageDescriptor` 的 `MaxSuppressionDamages=800.0`、`StunDamagesToGetStunned=300.0`、`StunDamagesRegen=5.0` 默认值；5 对曲线与 145/152 个 Common 实例内联的 `SuppressDamagesRegenRatio=[(1,.2),(10,.5),(30,1),(40,2),(50,3)]` **逐值相同**（见 `docs/modules/deep/TModernWarfareCommonDamageDescriptor.md:37,98,147`）。这基本坐实它们是“全局默认值”的命名导出——但**没有**字段从伤害 Common 指向本类。

---

## 2. 187 个实例逐组拆解

| 组 | 数量 | 每个 Value 是什么 | 元素引用数 | 目标 distinct | top-level | EXPR | 入边 |
|---|---:|---|---:|---:|---:|---|---:|
| ① unit wrapper | **102** | 1–8 个 TUnitSpawnInfos | 166 | 166 | 102 | `SKIRMISH_TEST_*` | 0（被 dico 用的 66 个有） |
| ② pool wrapper | **62** | 1–6 个 TPoolModel | 107 | 78 | 62 | 59 `PoolModelList_*` + 3 `PoolModel_Capture_*` | 0（全 0） |
| ③ dico 内层 outer list | **15** | 1–18 个 TEugBListPBaseClass（wrapper） | 98 槽 | 66 wrapper | 0 | 无 | 各 1（来自 #125932） |
| ④ pair 父列表 | **1** | 5 个 TEugBListPBaseClass（pair 子列表） | 5 | 5 | 1 | `DefaultSuppressDamagesRegenRatio` | 0 |
| ④b pair 子列表 | **5** | 2 个元素：TEugBInteger / TEugBFloat / TEugBInteger | 10 | 7 int + 2 float | 0 | 无 | 各 1（来自 #125794） |
| ⑤ `["Damage"]` | **1** | 1 个 TEugBWideString | 1 | 1（#123349） | 1 | `DepictionMaterialTags_Damage` | 0 |
| ⑥ 空对象 | **1** | props=[]，无 Value | 0 | — | 1 | `SKIRMISH_TEST_NoTarget_MoveSafely` | 0 |
| **合计** | **187** | | **387** | | **167** | **167** | |

### 2.1 102 个 TUnitSpawnInfos unit wrapper（SKIRMISH_TEST_*）

- 长度：70×1、16×2、10×3、3×4、1×6、2×8；共 **166** 条引用，指向 **166 个不同 TUnitSpawnInfos**——正好是库里**全部** TUnitSpawnInfos，每个被 wrapper 引用 1 次。全 top-level，全有 `SKIRMISH_TEST_*` 导出名。
- 这些名字是 AI 行为/目标选择的测试样例，例如：`SKIRMISH_TEST_AA_LowLvl_Simple`、`SKIRMISH_TEST_AttackHelo_HighLvl_Company`、`SKIRMISH_TEST_Tank_LowLvl_Simple_NextToForestTop1`、`SKIRMISH_TEST_Supply_ChooseNearest`、`SKIRMISH_TEST_MoveSafely_WithoutEnemies`、`SKIRMISH_TEST_Target_WeaponGround_VeryLight_ThreatenRoad`、`SKIRMISH_TEST_Friends_DispatchSupply`。长尾模式有 `_Simple/_Company/_NoCompany/_SeparatedSimple/_SeparatedCompany/_Double/_Triple`、森林/区域/目标/补给/运输匹配等场景。
- **不是所有 wrapper 都在 dico 里**：102 个中只有 **66 个**被 15 个外层列表引用，**36 个 0 入边**（只靠 EXPR 名存在；例如 `125812 SKIRMISH_TEST_AA_HighLvl_Company`、`125818 AttackHelo_HighLvl_Company`、`125820 TransportHeloAT_HighLvl_Company`、`125827–125829 Tank_*`、`125893 CommandementList01`、`125900+ Target_*` 等；完整清单见 JSON `relations.sharing`）。
- 典型值：`#125810`→`[TUnitSpawnInfos #120110]`；#120110 的 `Descriptor=#20198`，`_ShortDatabaseName=Descriptor_Unit_ZSU_23_4V1_Shilka`，`AliasName='ZSU-23-4V1 SHILKA'`，`NbUnitByLevel=[1,0,0,0,0]`。`#125807`→`[#120117]`（Buratino_HighLvl_Simple）；`#125904`→`[#120125]`（Descriptor_Unit_UAZ_469B / UAZ-469U；key5 里重复 6 次）。
- 背后的 `TUnitSpawnInfos`（166 个，全库都是本类 wrapper 的目标）字段用法：`Descriptor` 166/166（161 条→20 个不同 `TUniteAuSolDescriptor`，5 条→1 个 `TUniteDescriptor` FOB `#20848 Descriptor_Building_FOB_OTAN`；共 21 个描述符）；`NbUnitByLevel` 166/166 全是 **5 项整数列表**（按 5 个等级的数量，如 `[1,0,0,0,0]`、`[0,0,0,0,1]`）；`Position` 93、`SpawnInCompanies` 67（全 True）、`TransportDescriptor` 28、`FuelRatio` 12、`AmmunitionRatio` 8。不要把这些当成本类字段。

### 2.2 62 个 TPoolModel pool wrapper（PoolModelList_* / PoolModel_Capture_*）

- 长度：33×1、22×2、2×3、3×4、2×6；共 **107** 条引用、**78 个不同 TPoolModel**（全库 84 个的 78 个）；全 top-level。
- 导出名 59 个 `PoolModelList_*` + 3 个 `PoolModel_Capture_*`（`#125965 PoolModel_Capture_Marine_CN`、`#125966 PoolModel_Capture_Marine_light_2KW`、`#125967 PoolModel_Capture_Statique_Infanterie`）。名字按行为/区域组织：`AirStrikeNeut/Def/ATK`、`CaptureNeut/Legere/Def/ATK`、`Defense`、`Deploy_test`、`RecoNeut`、`SupplyATK/Neut/Def`、`Attaque_test`、`_2KW`、`_BvD`、`_CN`、`_Marine_*`、`_Mixte_*` 等。
- **60 个不同 tuple**；2 个重复 tuple：
  - `[120653]`：`#125958 PoolModelList_AirStrikeDef` 与 `#125994 PoolModelList_AirStrikeDef_T_BvD`
  - `[120575,120576]`：`#125969 PoolModelList_Deploy_test` 与 `#126016 PoolModelList_Deploy_Mixte`
- **与 AI 宏动作的关系**：`TMacroActionDescriptor_*` 8 类共 193 个对象，**108 个**写了 `PoolModelList`（内联 List→TPoolModel），249 条引用 / 67 个不同 TPoolModel / **52 个不同 tuple**。wrapper 的 60 个 tuple **包含全部 52 个**，多出 **8 个**，全部是 `_2KW` 名：

  `125975 AirStrikeATK_M_2KW (121191)`、`125977 AirStrikeDef_M_2KW (121194)`、`125984 CaptureNeut_T_2KW (121208,121214)`、`125985 CaptureDef_T_2KW (121218,121214)`、`125986 CaptureATK_T_2KW (121222,121214)`、`125989 Defense_2KW (121232,121239)`、`125990 Deploy_2KW (121248)`、`125991 SupplyNeutre_T_2KW (121251,121253)`。
- 78 个被 wrapper 引用的 TPoolModel 中，67 个也被宏动作引用，11 个只被 wrapper 引用；**6 个 TPoolModel 完全没有入边**：`120967、121197、121228、121256、121259、121268`。TPoolModel 总入边 356（wrapper 107 + macro 249），仅覆盖 78 个目标；`TPoolModel.PoolType` 28/84 全为 2，`ModelList` 84/84。
- **关键：宏动作的 PoolModelList 是内联的 TPoolModel 引用列表，不引用这 62 个 wrapper。** 值相同只是复制/并集关系，没有共享 list 对象。

### 2.3 15 个 dico 内层 outer list 与 #125932 镜像

`#125932`（TEugBDicoPBaseClass，class 374，top-level，0 入边，EXPR `Test_MissionAndUnitList`）的 `Value` 是 `MapList[15]`；key 是 TEugBInteger 对象（值 1..15；对象 id 依次 `123122,123123,123130,123131,123132,125938,125940,125942,125944,125801,125947,125949,125951,125953,125955`；**存储顺序是 1..11,14,12,13,15**，不要按 key 排序假设）。

| key | 外层 list id | 外层长度 | 展开后 TUnitSpawnInfos 条数 |
|---:|---:|---:|---:|
| 1 | 125933 | 6 | 7 |
| 2 | 125934 | 8 | 8 |
| 3 | 125935 | 5 | 5 |
| 4 | 125936 | 9 | 9 |
| 5 | 125937 | 9 | 9 |
| 6 | 125939 | 18 | 18 |
| 7 | 125941 | 11 | 37 |
| 8 | 125943 | 8 | 16 |
| 9 | 125945 | 5 | 8 |
| 10 | 125946 | 6 | 7 |
| 11 | 125948 | 3 | 8 |
| 12 | 125952 | 3 | 8 |
| 13 | 125954 | 4 | 4 |
| 14 | 125950 | 2 | 2 |
| 15 | 125956 | 1 | 4 |
| **合计** | | **98 槽** | **150 条** / 115 distinct TUnitSpawnInfos |

- 15 个 outer list 都是非 top、无 EXPR 名，入边各 1（来自 #125932 的 MapList 值）。
- **98 个 wrapper 槽位只有 66 个不同 wrapper**（即 102 个 unit wrapper 中的 66 个）：48 个出现一次、9 个 2 次、6 个 3 次、2 个 4 次、1 个 6 次（`#125904` 在 key5 内重复 6 次）。跨 key 共享的有：`#125810`（key1/7/10）、`#125822`（1/10）、`#125816`（1/9）、`#125854`（1/9/10）、`#125830`/`#125833`/`#125811`/`#125815`（3/4）、`#125888`（9/15）、`#125823`（9/10）。同 key 内重复：key2 的 `125807×2,125808×4,125809×2`；key4 的 `125815×2,125811×2,125830×3,125833×2`；key5 的 `125904×6,125851×3`；key6 的 `125838×2,125842×2,125843×2`。
- **与 `TIASkirmishDescriptor #119948.MissionAndUnitList_OnlyForTest` 完全同值**：IAS 的值是内联的 `MapList[15]`，每个 value 是 `List[List[TUnitSpawnInfos]]`（key 顺序同样 1..11,14,12,13,15）。逐 key 比较：外层长度、内层分组、每组内的 TUnitSpawnInfos 对象 id 序列 **15/15 完全相等**；两边都展开成 150 条引用 / **115 个不同 TUnitSpawnInfos**，集合相同。**IAS 不引用任何 TEugBListPBaseClass**（它直接持有内联的 List[List[...]]）；共享的是叶子对象（115 个 TUnitSpawnInfos），不是 wrapper。
- IAS 的另外两张表：`MissionAndTargetList_OnlyForTest` MapList[7]（61 条 / 26 distinct）、`MissionAndFriendList_OnlyForTest` MapList[1]（3 条 / 3 distinct）；三表合计 214 条 / 144 distinct；`NeverMiss=True`、`NoCrit=True`、`GeneralStrategy→#120254`。166 个 TUnitSpawnInfos 全都在 wrapper 里（各 1 次）；144 个被 IAS 引用：115 个同时在 dico 与 IAS，29 个在 IAS 但不在 dico；另 22 个不在 IAS（也不在 dico，只在 wrapper）。
- **测试语境**：`#119948` 的唯一入边是 `TIASkirmishList #119925.IATestAntiRegressionDescriptor`（#119925 top-level、**0 入边**、**无 EXPR 导出**；还有 `IAStrategyListForSoloCampaign` 22 个 TIAGeneralStrategy 与 `IAStrategyConfiguration` MapList[3]）。名字 `IATestAntiRegressionDescriptor`、字段 `_OnlyForTest` 与导出 `IA_Test` 都指向 AI 反回归测试。

> **修正旧档**：`TEugBWideString` 深档说“两边共享 102 个 unit wrapper”。逐边重算：dico 只用了 66 个 wrapper（98 槽）；36 个 wrapper 无入边；IAS 不引用 wrapper。共享的是 115 个 TUnitSpawnInfos 叶子。

### 2.4 #125794 与 5 个 pair 子列表（DefaultSuppressDamagesRegenRatio）

`#125794` 是 top-level 列表（5 个 TEugBListPBaseClass 子列表），EXPR `DefaultSuppressDamagesRegenRatio`，0 入边。5 个子列表各 2 个元素：

| 子列表 | 第 0 个元素 | 第 1 个元素 | 读作 |
|---:|---|---|---|
| 125795 | `#123122` TEugBInteger = 1 | `#125800` TEugBFloat = 0.2 | (1, 0.2) |
| 125796 | `#125801` TEugBInteger = 10 | `#125802` TEugBFloat = 0.5 | (10, 0.5) |
| 125797 | `#125803` TEugBInteger = 30 | `#123122` TEugBInteger = 1 | (30, 1) |
| 125798 | `#125804` TEugBInteger = 40 | `#123123` TEugBInteger = 2 | (40, 2) |
| 125799 | `#125805` TEugBInteger = 50 | `#123130` TEugBInteger = 3 | (50, 3) |

**注意后 3 个 y 是 TEugBInteger 而不是 TEugBFloat**（旧档写成 `[int,float] pair` 不准确）；而且 `#123122/#123123/#123130/#125801` 同时被 dico 当 key 用（见 §3.5）。该 5 对与 `TModernWarfareCommonDamageDescriptor.SuppressDamagesRegenRatio` 的 145/152 默认值逐值相同；T-34 的 Common `#47511` 也是这个值。**没有字段边**——伤害 Common 是内联 `List<EugFloat2>`，不引用 #125794。

### 2.5 #123348 `["Damage"]`（DepictionMaterialTags_Damage）

- top-level，0 入边，EXPR `DepictionMaterialTags_Damage`；`Value=[TEugBWideString #123349]`，`#123349.Value="Damage"`。
- `#123349` 非 top、无 EXPR 导出，是**全库唯一有 ObjectReference 入边的 TEugBWideString**（1 条来自 #123348）；#123348 自己也是 0 入边。
- 与全库 373 处 `TableString "Damage"`（如 DamageModule）、Damage 模块/Depiction 描述符**没有**关系（`TEugBWideString` 深档 §3.5）；只有 1 个 `DepictionMaterialTags_*` 导出，用途未定位。

### 2.6 #125925 空对象（SKIRMISH_TEST_NoTarget_MoveSafely）

- top-level，EXPR `SKIRMISH_TEST_NoTarget_MoveSafely`，`props=[]`（没有 Value 属性），0 入边。
- **另外 186 个有值对象中没有一个是 `Value=[]`**。名字 `NoTarget_MoveSafely` 与“无目标列表”语义自洽，但无法证明缺失 == 空列表；不要补成 `[]` 或 `[wrapper]`。它是第 103 个 `SKIRMISH_TEST_*` 导出（102 个 wrapper + 它）。

---

## 3. 引用、分发与共享

### 3.1 出边（387 条，全部是 Value 列表元素）

| 目标类 | 边数 | distinct 目标 | source 列表数 | 说明 |
|---|---:|---:|---:|---|
| TUnitSpawnInfos | 166 | 166 | 102 | 每个恰好被 wrapper 引 1 次 |
| TPoolModel | 107 | 78 | 62 | 6 个 TPoolModel 未用 |
| TEugBListPBaseClass | 103 | 71 | 16 | 98 条 outer→66 wrapper；5 条 #125794→5 pair 子列表 |
| TEugBInteger | 8 | 7 | 5 | #123122,#123123,#123130,#125801,#125803,#125804,#125805 |
| TEugBFloat | 2 | 2 | 2 | #125800=0.2、#125802=0.5 |
| TEugBWideString | 1 | 1 | 1 | #123349 "Damage" |
| **合计** | **387** | | | |

### 3.2 入边（118 条；无任何非 TEugB 来源）

逐对象扫描 126,019 个对象的全部属性（递归 List / MapList / Map，含 T_MAP 的 key/value；全库 385,812 个 ObjectReference 槽位）：

- **TEugBDicoPBaseClass #125932.Value 的 MapList 值 → 15 个 outer list**：15 条。
- **TEugBListPBaseClass 自引用**：103 条（98 条 15 个 outer→66 个不同 wrapper，重复引用；5 条 #125794→5 个 pair 子列表）。
- 其它类（TUniteAuSolDescriptor、module descriptor、TIASkirmishDescriptor、TMacroActionDescriptor_* 等）→ 本类：**0 条**。
- 入度分布：`0→101, 1→68, 2→9, 3→6, 4→2, 6→1`（共 187 个列表）。
- 101 个 0 入边：**62 pool wrapper + 36 个未被 dico 使用的 unit wrapper + #123348 + #125794 + #125925**。
- `#125932` 本身 0 入边；`#125794` 0 入边；`#125925` 0 入边；`#123348` 0 入边。
- 对照：TUnitSpawnInfos 总入边 380 条（wrapper 166 + IAS 214），144 个 distinct 被 IAS 引用；TPoolModel 总入边 356 条（wrapper 107 + macro 249），78 个 distinct 有入边。

### 3.3 T-34 可达性

从 `Unit_T34_85M #19914` 按 ObjectReference（含 List/Map/MapList）做闭包：**295 个对象 / 107 个类；TEugB* = 0、TUnitSpawnInfos = 0**。T-34 的 `#47511` 伤害 Common 里的 `SuppressDamagesRegenRatio` 是内联值，与 #125794 数值相同但**无引用边**。所以本类对单位是“不可达的全局值表”，不是模块参数。

### 3.4 EXPR 导出总表 / 非 top

- 全树 15,874 条唯一路径；本类 167 条。类别：SKIRMISH_TEST_* 103（102 wrapper + 空对象）、PoolModelList_* 59、PoolModel_Capture_* 3、DepictionMaterialTags_Damage 1、DefaultSuppressDamagesRegenRatio 1。合计 167。
- 非 top 的 20 个（无导出）：125795–125799（5 个 pair 子列表）、125933,125934,125935,125936,125937,125939,125941,125943,125945,125946,125948,125950,125952,125954,125956（15 个 outer list）。
- 同族 6 类 top-level 2,846 条 = 导出 2,846 条（双向精确）；非 top 共 36 个全部无导出。

### 3.5 共享与“值相等 ≠ 同一对象”

1. **dico key 和 pair 数值共用 TEugBInteger 对象**（同对象多入边）：

   | 对象 | 值 | 导出 | 入边（source.field） | 入度 |
   |---:|---:|---|---|---:|
   | 123122 | 1 | `Resource_PoliticPoints` | 125932 key1；125795.Value[0]；125797.Value[1] | 3 |
   | 123123 | 2 | `Resource_MoralPoints` | 125932 key2；125798.Value[1] | 2 |
   | 123130 | 3 | `CampDynEnvoiOrdrePhase` | 125932 key3；125799.Value[1] | 2 |
   | 125801 | 10 | —（非 top） | 125932 key10；125796.Value[0] | 2 |
   | 125803 / 125804 / 125805 | 30 / 40 / 50 | —（非 top） | 各 #125797/#125798/#125799.Value[0] | 1 |

   改 `#123122` 会连环改：`Resource_PoliticPoints` 导出的值、dico key1、两处 pair 数值。#123123/#123130/#125801 同理。
2. **wrapper 复用**：dico 的 98 个槽只含 66 个不同 wrapper；#125810 被 key1/7/10 用；key5 里 #125904 同对象出现 6 次。改一个 wrapper 会波及所有引用它的 key/位置。
3. **值重复的 pool wrapper 是不同对象**：#125958/#125994（tuple `[120653]`）、#125969/#126016（tuple `[120575,120576]`）互不共享。
4. **TUnitSpawnInfos 叶子共享**：166 个中 115 个同时在 dico（via wrapper）与 IAS `MissionAndUnitList` 中；这 115 个叶子是 dico 与 IAS 唯一的对象级共享（51 个不共享：29 个在 IAS 但不在 dico（都在 wrapper 里），22 个不在 IAS（也不在 dico，只在 wrapper 里））。
5. **dico 与 IAS 之间没有共享任何 list 对象**：#119948 不引用 wrapper，也不引用 15 个 outer；改动 dico 的列表结构只影响 dico。

---

## 4. 它到底在干什么（分级结论）

- **确定（数据事实）**：它是 TEugB* 动态值列表节点；唯一属性 `Value` 是内联 `List<ObjectReference>`；187 个实例分六种结构；无任何单位模块字段引用它；167 个 top-level 列表有唯一 EXPR 名、20 个非 top 无；入边只有 dico 和自身嵌套；dico 15 key 与 IAS MissionAndUnitList 逐项同值；#125794 的 5 对与伤害默认曲线相同；62 pool wrapper 覆盖全部 52 种 macro tuple + 8 种 2KW。
- **强推断 A（全局默认值/命名常量）**：#125794、#123348 与 167 个 top-level 列表属于“全局命名值表”。#125794 与相邻的 `DefaultSuppressionDamages=800` 等正好组成 TEugB 默认参数簇，数值与 `TModernWarfareCommonDamageDescriptor` 默认一致；TEugBInteger 的命名导出还包括 `Resource_PoliticPoints`、`Resource_MoralPoints`、`DeployementPhase`、`CampDynInitPhase`、`BoneOperator_*` 等全局枚举/常量。因此 TEugB* 很可能就是引擎的“全局选项/动态值表”，列表是其中的全局数组默认值。
- **强推断 B（AI 反回归测试）**：102 个 `SKIRMISH_TEST_*` 的名称都是 AI 目标选择/补给/移动/运输测试场景；#125932 的 15 key 与 `TIASkirmishDescriptor #119948`（`IA_Test`，`_OnlyForTest` 字段）逐项相同；#119948 由 `TIASkirmishList #119925.IATestAntiRegressionDescriptor` 引用（#119925 是 0 入边的 TIASkirmishList 单例）。所以整套 `Test_MissionAndUnitList`/`SKIRMISH_TEST_*` 很可能是**AI 反回归测试数据**（可能是静态导出的 test scenario 表）。
- **中等推断 C（AI 池的命名模板）**：62 个 pool wrapper 的全集覆盖 52 种 macro tuple + 8 种 2KW 变体，名称按 AI 宏行为组织（Attack/Capture/Defense/AirStrike/Supply…）。它更像按名导出的“AI 池命名表/模板集合”，不一定被运行时直接读取。
- **未知**：具体读取代码点、dico 与 IAS 哪个被读、OnlyForTest 是否在正式构建运行、36 个未用 wrapper 的调用者、#123348 的用途。`tests` 给出可执行的判别实验。

> 不管用途如何，**它不是调整单位/武器/伤害/采购池的入口**：改变量请改真实字段（见 §6）。

---

## 5. 怎么用 / 怎么改

### 5.1 读法（只读，已验证）

```python
import sys; sys.path.insert(0, 'core')
import ndf, collections
n = ndf.load('data/ndf/everything.ndfbin')
C = n.classes.index('TEugBListPBaseClass')        # 370
L = [o for o in n.objects if o.class_id == C]       # 187
pid = next(p.id for p in n.properties if p.class_id == C)   # 1990
v = dict(L[0].props).get(pid)                      # T_LIST; v.items[i].value == (target_id, target_class_id)
# 元素目标类：
for it in v.items:
    oid, cid = it.value
    print(oid, n.classes[cid], n.classes[n.objects[oid].class_id])
```

- 取名字：按 §1.3 的 EXPR 解析（token/oid/count），只有 top-level 有路径；导出名末段即 `DefaultSuppressDamagesRegenRatio`、`SKIRMISH_TEST_*`、`PoolModelList_*`。
- 对象页/编辑器：当前 `data/editor/project.json` **没有** TEugBListPBaseClass（也没有 125932/125794/123348/125957 等），`unit_editor.py` 与 `/unit` 操作不到它。若要显示，应把 `Value` 当“子模块/引用列表”渲染：dico→外层 list→wrapper→TUnitSpawnInfos/TPoolModel；对象本身没有 Name，名字只能取 EXPR 末段。它不是模块，不要挂到单位。

### 5.2 编辑（只改副本；仓库无现成 List 写入器）

`Value` 是对象记录里的内联 T_LIST，**不是独立对象引用**：

1. **等长替换元素**：可在解压 body 里 patch 元素 8 字节 `(target_id, target_class_index)`（从 `val.items[i].off - 8` 起）；仓库无现成命令（`core/ndf_edit.py` 的 `set_scalar` 只支持 Bool/整数/Float，不支持 List/ObjectReference），需自写并处理重压缩/重建。
2. **增删元素 / 改长度**：必须重写该对象的 OBJE 记录并 `core/ndf_build.rebuild` 重排 section；仓库**没有列表值序列化器/写入器**（无 set_list）。
3. **新加对象**：`core/ndf_build.clone_object(cont, doc, oid)` 原样复制记录并扩 CHNK/TOPO，返回新 id（从 126,019 起追加即 126019）；它总是把新对象加入 TOPO（top-level），但**不会**新增 EXPR/TRAN 名，原父容器也不会自动指向它——还要重写父列表/MapList 的引用。`#125925` 的 prop=[] 克隆仍为空；别忘了改。
4. **新命名项**：要同步 TRAN token + EXPR 树节点（无现成工具；变长要重建）；只 clone/改 Value 不会获得按名查找名。
5. **OREF 完整性**：第二个 u32 必须是目标 class index（387/387 实测）；写错会类型不符。
6. **共享常量**：改 `#123122`(=1) 会同时改 `Resource_PoliticPoints`、dico key1、#125795.Value[0]、#125797.Value[1]（3 入边）；`#123123`、`#123130`、`#125801` 同理。先 clone 一个独立整数盒子再改，只留给一个引用。
7. **wrapper 复用**：#125810 一个对象被 dico key1/7/10 用；要只改一个 key，先 clone wrapper 并改外层列表的 OREF。

### 5.3 要改实际玩法数值，改哪里（不要改这些命名列表）

- 伤害/压制恢复：改具体 `TModernWarfareCommonDamageDescriptor.SuppressDamagesRegenRatio`（内联 `List<EugFloat2>`，145/152 用默认；T-34 Common `#47511`），以及 `MaxSuppressionDamages`、`StunDamagesToGetStunned`、`StunDamagesRegen`。不要指望改 `#125794` 会传播。
- AI 宏动作采购池：改 `TMacroActionDescriptor_*.PoolModelList`（193 个对象中 108 个有值；249 条引用、67 个 TPoolModel、52 tuple），不要改 62 个 pool wrapper（无字段边）。
- AI 反回归测试数据：改 `TIASkirmishDescriptor #119948.MissionAndUnitList_OnlyForTest`（内联 List[List[TUnitSpawnInfos]]），或 dico `#125932`；两者**不共享 list 对象**，只共享 115 个 TUnitSpawnInfos 叶子。要同时影响两边就改共享叶子；只改列表结构就只影响单边。

### 5.4 实验规格（全部 not_run，由 lead 的统一通道做）

| id | 问题 | 做法（简述） | 判读 |
|---|---|---|---|
| EBL-T1-default-curve-live | #125794 是否被运行时当全局默认 | 副本里 patch #125800（0.2→0.1，等长 Float32；#125800 只被 #125795 引用）或全改 5 个 y；用默认伤害 Common（如 #47511）做压制恢复采样，与基准比 | 恢复曲线变→引擎读 #125794 默认；不变→实际走 Common 内联值 |
| EBL-T2-dico-vs-ias-read | dico 与 IAS 哪个被读 | A：只把 #125933[0] #125810→#125808（等长 OREF）；B：只改 #119948.MissionAndUnitList key1 对应内层；跑 IA_Test/anti-regression 固定种子的 AI skirmish | A 变/B 不变→dico 被读；B 变/A 不变→IAS 被读；都不变→OnlyForTest 不读 |
| EBL-T3-skirmish-wrapper-shared-leaf | wrapper 是否按名被读、共享叶子 | 改 #125810 的 Value[0]（#120110→#120117）；另做一份改共享 TUnitSpawnInfos #120110 的 Descriptor，比较 | 只改 wrapper→IAS 同序列不变但行为变→wrapper/dico 被读；改叶子两边变→共享叶子 |
| EBL-T4-orphan-wrapper-name-probe | 36 个未用 wrapper 是否按名消费 | 取 #125812（SKIRMISH_TEST_AA_HighLvl_Company，值 [125813]）换 Value[0]；跑任何 AI 测试场景集 | 变化→按名读；不变→导出遗留/此构建不读 |
| EBL-T5-pool-wrapper-no-static-link | pool wrapper 是否影响 AI 池 | 改 #125957 的值（[120722]→另一 TPoolModel），宏 PoolModelList 不动；固定种子空袭场景；另做改宏列表的对照 | 改 wrapper 不变/改宏变→无静态链接；wrapper 也变→引擎按名读池 |
| EBL-T6-empty-object-semantics | #125925 缺 Value vs [] | A clone 后加空 Value；B 给 #125925 加 Value=[#125810]；C 原样；触发该测试场景 | A≈C→缺省≈空表；B 变→按名读；A≠C→缺省特殊 |
| EBL-T7-depiction-tags-damage-purpose | #123348 用途 | 先只读（EXE/NDF 已 0）；副本把 #123349 "Damage"→"DamagX"（#123349 只有 #123348 一条入边），开局看受击/外观材质日志 | 有异常→按名查材质标签；无变化→遗留/开发用 |
| EBL-T8-list-writer-roundtrip | 列表写入器/重建可行性 | 自写脚本给 #125810 Value 克隆并追加 #120117（先 clone）；ndf_build.rebuild；再用 ndf.py 读回（对象数 +1、len=2、OREF 第二 u32=332；clone 进 TOPO、EXPR 不变、dico 仍指旧 id） | 读回一致→可写；错位→修序列化/长度/偏移 |

### 5.5 待解问题（摘自 JSON `open_questions`）

- 按 EXPR 名读这些列表的消费者代码点在哪？EXE 名串搜索 0 命中（SKIRMISH_TEST / PoolModelList_AirStrikeNeut / IA_Test / DefaultSuppress / DepictionMaterialTags / Test_MissionAndUnit 全 0；仅 1 处属性名 `PoolModelList`）。只知道 TTypeUnitTag 深档证明的按路径查表机制存在。
- dico #125932 与 `TIASkirmishDescriptor #119948` 值相同，运行时读哪一份？`OnlyForTest` 是否只在 QA/内部构建运行？`#119925` 内部有无调用？
- 36 个未用 unit wrapper 由谁调用（名称像 AI 行为测试）？`#125925` 的缺省是空列表还是未填？
- #125794 是否真的被初始化/回退读取？`#123348` 为什么只有一个 `Damage`？8 个 wrapper-only `_2KW` tuple 的来源？2KW 是 DLC/单位包还是别的变体？
- “B”/“PBaseClass” 的准确 C++ 语义；`TEugBMutable*`（RTTI 有、NDF 0 实例）是否运行时改写这些值？
- 6 个未用的 TPoolModel 是死数据还是别处按 PoolType 选用？top-level wrapper 是活数据还是仅导出遗留？

---

## 6. 坑（按严重度）

1. **不是模块**：无 ControllerName/槽名，不进 T-34 闭包；`/unit` 与 unit_editor 当前都碰不到它。不要用 `unit_editor.py link`。
2. **类型别混**：`Value` 是 0x11 List + 0xBBBB ObjectReference；不是 TEugBWideString 的 0x08 内联宽串、不是 MapList、不是内联字符串。字符串只作为 `TEugBWideString` 对象的元素出现（#123348→#123349）。
3. **元素异构**：6 种目标类；166 个 TUnitSpawnInfos + 107 个 TPoolModel 不是 TEugB*。不要假定额外类型约束。
4. **缺 Value ≠ Value=[]**：#125925 是 props=[]，全库 0 个空 List；不要补值或当空模板。
5. **名字只给 top-level**：167 top 全有唯一 EXPR、20 非 top 全无。clone_object 自动进 TOPO 但不给 EXPR/TRAN 名；只改 Value/只 clone 不会可按名查找。
6. **dico 与 IAS 是值镜像，不是共享树**：IAS 直接内联 List[List[TUnitSpawnInfos]]、0 条指向本类；改 dico 结构不传播到 IAS。旧档“共享 102 wrapper”是错的；dico 只覆盖 66/102，共享叶子 115 个 TUnitSpawnInfos。
7. **dico 内大量复用**：98 槽 / 66 wrapper；#125810 被 key1/7/10 用；key5 的 #125904 重复 6 次；key2 的 #125808 重复 4 次。改一个 wrapper 多 pointer 变。
8. **整数常量被多处共用**：#123122=1 同时是 `Resource_PoliticPoints`、dico key1、两处 pair 值；#123123=2、#123130=3、#125801=10 同样共享。改一个数连环改。
9. **pair 子列表的类型不统一**：最后 3 个 y 是 TEugBInteger（1/2/3 还共用 dico key 常量），不是 Float；5 个 pair 不是全 `[int,float]`。
10. **pool wrapper 与宏动作无字段边**：52 种 macro tuple 全被值复制进 wrapper（+8 种 2KW）；宏内联存 TPoolModel。改 wrapper 不自动改 AI 采购。
11. **#125794 数值 == 伤害默认 != 引用**：要改伤害改具体 Common 的 `SuppressDamagesRegenRatio`（145/152 默认、5 舰船、2 FOB 特化）；#125794 没有入边。
12. **`Damage` 不是 Damage 模块**：#123348 的 `[TEugBWideString #123349 \"Damage\"]` 是 `DepictionMaterialTags_Damage`，0 入边；全库 373 处 TableString \"Damage\" 无关。
13. **dico key 顺序不是 1..15**：存储顺序 1..11,14,12,13,15；不要排序/去重理解重复 wrapper。
14. **0 入边 ≠ 死数据**：101 个列表 0 入边，但 167 个 top-level 有 EXPR 名；TTypeUnitTag 深档证明按名查表机制；不过本类消费者仍未定位。
15. **二进制写入**：Value 内联，改长度必须重写/重建；`ndf_edit.set_scalar` 不支持 List；OREF 第二 u32 = class index；需处理压缩与 TOCTOU；仓库没有列表写入器。
16. **别把测试数据当玩法数据**：`_OnlyForTest` / `IATestAntiRegressionDescriptor` / `IA_Test` / `Test_MissionAndUnitList` / `SKIRMISH_TEST_*` 都带测试/反回归语境，正式构建是否读未证；改它不要期待直接影响常规对战数值。

---

## 7. 证据、复现与来源

### 7.1 数据指纹与复现

- `data/ndf/everything.ndfbin`：1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 30,362 STRG / 16,219 TRAN。
- `class_id=370`，唯一声明属性 `prop_id=1990`（Value）；187 实例，rank 56/375，id 范围 **123348–126018**（123348 单独 1 个；125794–126018 内 186 个，中间穿插别的类）。
- 属性填充 186/187；有值对象 186/186 的 Value 是 0x11 List；387/387 元素 0xBBBB ObjectReference 且第二 u32 = 目标 class index。长度分布见 §1.2。schema_reference 的 samples `List[1], List[5], List[2]` 与重算一致。
- 全库 385,812 个 ObjectReference 槽位（含 T_MAP/MapList/List 递归）→ 到本类 118 条；非 TEugB 0 条。EXPR 15,874 条路径全唯一；本类 167 条 = 167 top-level。T-34 闭包 295 对象 / 107 类 / TEugB 0。
- 关键重算脚本（只读，未写任何仓库文件）：`$TEMP` 下的 `eugblist_scan*.py` 系列；其中集合/入边/EXPR 的复现片段见 JSON `reproduction`。要在本机重跑：`$env:PYTHONIOENCODING='utf-8'; python -c \"...\"` 或直接参考 JSON 中的 python 片段。

**核心复现（节选）**：

```python
import sys; sys.path.insert(0, 'core')
import ndf, collections, struct
n = ndf.load('data/ndf/everything.ndfbin')
C = n.classes.index('TEugBListPBaseClass')                       # 370
L = [o for o in n.objects if o.class_id == C]                    # 187
print(len(L), sum(o.top for o in L))                             # 187 167
pid = next(p.id for p in n.properties if p.class_id == C)        # 1990
vals = [dict(o.props).get(pid) for o in L]
print(sum(v is not None for v in vals))                          # 186
print(collections.Counter(len(v.items) for v in vals if v))     # {1:105,2:44,...}
# EXPR：token/oid/child_count 树 → oid→path
off, size = n.sections['EXPR']; t = n.data[off:off+size]; exp = {}
def visit(off, prefix):
    tok, oid, cnt = struct.unpack_from('<III', t, off)
    p = prefix + [n.trans[tok]]
    if oid != 0xffffffff: exp[oid] = '/'.join(p)
    for rel in struct.unpack_from('<' + 'I' * cnt, t, off + 12):
        visit(off + 12 + rel, p)
visit(0, [])
print(len(exp), sum(o.id in exp for o in L))                     # 15874 167
print(exp[125794], exp[123348], exp[125957], exp[125810])
```

### 7.2 主要来源

- `docs/modules/DEEP_PLAN.md` §2（字段/验收标准）；`data/reports/schema_reference.json:29876–29895`（本类）、`:29950–29967`（TEugBDicoPBaseClass）；`docs/UNIT_SCHEMA.md:318,624`；`core/class_gloss.py:128`（“EUG-B 列表基础类”）。
- `core/ndf.py:67–110,238–310`（ObjectReference/List/Map 解析）；`core/ndf_build.py:52–136`（rebuild/clone_object，clone 追加 TOPO 不写 EXPR/TRAN）；`core/ndf_edit.py:56–85`（set_scalar 仅标量）；`archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93–116`（EXPR 树 visit）。
- `docs/NDF_DATA_GRAMMAR.md:39–84`；`docs/UNIT_AUTHORING_GUIDE.md:75–91,116–146`。
- 同族/上下文深档：`docs/modules/deep/TEugBWideString.md`（L224–249,302,372）与 `.json`；`docs/modules/deep/TModernWarfareCommonDamageDescriptor.md:37,62,98,147`；`docs/modules/deep/TIAStratModuleDescriptor.md:225–241`；`docs/modules/deep/TUniteAuSolDescriptor.md:317–343`；`docs/modules/deep/TTypeUnitTag.md:57–68,99–107`。
- `archive/shelved/reverse_engineering/re_rtti.txt:354–436`（TEugBListPBaseClass L374、TInScopeMetaClass L413、TEugBMutableListPBaseClass L414、TEugBDicoPBaseClass L358、TEugBListInt/ListFloat/ListString/PBaseClass/PairPBaseClass L372–377）；L5383–5385（evector<refptr<TEugBBase>> / dico<TEugString, refptr<TEugBBase>> trait）；L10296、10300–10311、1625、2696（options/save 的 EugB 语境，引自 TEugBWideString 深档）。
- `data/orig/WarGame3.exe.orig` 只读名串：TEugBListPBaseClass 4 处（0x154d66c、0x154d684、0x19e8fb4、0x19e9682），TEugBMutableListPBaseClass 2 处（0x154e378、0x19e96ac），TEugBDicoPBaseClass 4 处；EXE 中 SKIRMISH_TEST / PoolModelList_AirStrikeNeut / IA_Test / DefaultSuppress / DepictionMaterialTags / Test_MissionAndUnit / ModelFile_ 全 0；仅 1 处 `PoolModelList`（属性名）。**没有**从 EXE 定位消费者。
- `data/editor/project.json`：无 TEugBListPBaseClass/125932/125794/123348/125957 → 现有 `/unit`、`unit_editor.py` 不覆盖本类。
- 社区检索（2026-12-21）：`archive/research/{WGRD-Mod-Toolkit-src,rd_mod-src,WRG-Patcher-src,WGRD-Mod-Manager-src}` 与 rd_mod docs 对 `EugBList/EugB/TEugBListPBaseClass`、`SKIRMISH_TEST`、`PoolModelList_`、`DefaultSuppressDamagesRegenRatio`、`MissionAndUnitList` 均 **0 命中**；web_search 上述关键词无相关公开文档（结果为百科/商店/无关噪声）。
- 旧档修正（3 处）：① `nested` 拆分为 15 outer + 1 pair 父列表，另有 5 个 pair 子列表；② 5 个 pair 不全是 `[int,float]`（y=1/2/3 是 TEugBInteger）；③ “共享 102 个 unit wrapper”应为“dico 用 66/102 个 wrapper（98 槽）、IAS 不引用 wrapper；共享 115 个 TUnitSpawnInfos 叶子”。其余 166/107/78/60/52/8/6 计数复核一致。本档未改旧档文件，建议 lead 同步修改 `TEugBWideString` 深档中的相关表述。

---

*档案作者：deep-eugblist · 2026-12-21 · 只读分析，未启动游戏、未改 NDF。*
