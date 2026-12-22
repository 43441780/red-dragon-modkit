# TAllUnits · 全部单位总表（深度档案）

> 数据：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象 / 1,996 属性 / 385,812 条 ObjectReference，含 MapList key+value）只读全量重算；**唯一实例 #18632**。
> 状态：**`needs_test`**；置信度：**确定**（结构/计数/引用/名单关系/字节布局 = 数据实证；运行时语义未测，见 §8/§9；tests 全部 `not_run`，本子 Agent 未启动游戏）。
> 配套 JSON：`data/modules/deep/TAllUnits.json`（`key_fields` 1 项，覆盖全部声明属性；含 `stats`、`raw_layout`、`samples`）。
> 记法：`#数字` = NDF object id；`List[n]` = n 项；「缺省」= 属性未写。除特别注明，所有数字均为本轮独立重算。

## 0. 一句话结论

`TAllUnits` 是 NDF 的**全局可玩单位总名册**（单例 #18632）：唯一字段 `PlayableUnits` 是一个 2,225 项的扁平 `List<ObjectReference>` = **2,202 个 `TUniteAuSolDescriptor`（#18633..#20834，连续） + 23 个 FOB（`TUniteDescriptor` 的 `Building_FOB_*`，#20835..#20857，连续）**。它不在任何对象的引用图里（**ObjectReference 入边 0**），而是一个 **EXPR 命名根 `$/GFX/Everything/AllUnits`**、TOPO 根、并对应 RTTI 的 `Eugen::IA::TAllUnits` 单例；所以 `/unit` 的单位页看不到它——它不参与 T-34 的模块闭包。它是最宽的“可玩”名单：每一项都至少在 Otan/Pact 一个池里，`PlayableUnits = (Otan ∪ Pact) − {Unit_Mirage_IIIE2Z_SA}`，但军械库可见性/牌组资格/限额另由 ShowInMenu、UnitTypeTokens、年代/国家、TDeckConstraints、TLimitationPerUnit 等控制。

**先记住这 10 条**

1. **1 个对象、1 个属性**：`TAllUnits` 仅 `#18632`（class id 80）；1 个声明属性 `PlayableUnits`（prop id 436，NDF type `0x11` List），本对象 1/1 填，长度 **2,225**。没有 `ClassNameForDebug` / `_ShortDatabaseName` / 其它字段；STRG 中也无 `TAllUnits`/`PlayableUnits` 字面量，不能按名字搜。
2. **成员 = 全体 AuSol 去掉两个隐藏单位 + 全体 FOB**：2,204 个 `TUniteAuSolDescriptor` 里 2,202 个在表内；不在的只有 **`#113400 Unit_HEMTT_E3`**、**`#113417 Unit_Mirage_IIIE2Z_SA`**。23 个 `TUniteDescriptor` 是 FOB 的 `Building_FOB_*`，全在表内（`Company_*`、`Missile_*`、`Smoke/Fire` 等 2,618 个 `TUniteDescriptor` 都不在）。
3. **刚好是一整段连续对象 id**：2,225 个目标 id 的集合 **== `set(range(18633, 20858))`**，与列表顺序严格一致（升 id）；无重复、无缺号、无悬空。列表 = 「#18633 起的所有对象依次排到 #20857」。AuSol 名字基本按字典序（少数乱序），23 个 FOB 完全按字典序；看起来顺序是源文件对象创建顺序的遗留，不是语义排序。
4. **它没有 NDF 入边，但有命名根**：全库 126,019 对象递归扫描，#18632 作为目标 **0 条**；EXPR 树 15,877 条路径中 `$/GFX/Everything/AllUnits` → #18632（唯一含 `AllUnits` 的路径），TOPO `top=True`；RTTI 有 `Eugen::IA::TAllUnits` 与 `TSingleton<…,0a>`（`re_rtti.txt` L6691-6692）。引擎按类型/命名根取它（推测，但与单例结构一致）。
5. **与 Otan/Pact 的关系（本轮重算，与旧深档一致）**：`OtanUnitIds` 1,499 = 1,482 AuSol + 17 FOB（键 1..1499）；`PactUnitIds` 982 = 973 + 9 FOB（键 1..982）。交集 **255** = 252 AuSol + 3 FOB（SWE/FIN/YUG）；并集 **2,226**。`PlayableUnits = (Otan ∪ Pact) − {#113417 Mirage}`；`PactUnitIds ⊆ PlayableUnits`；`Otan − PlayableUnits = {Mirage}`；**没有一项只在 PlayableUnits 而不在两池**。
6. **“在 PlayableUnits” ≠ “军械库可见”**：表内仍有 **27 个没有 `UnitTypeTokens`** 的单位（NDF_DATA_GRAMMAR 明说它们军械库不显示，只作战役/教程/AI 变体）与 **39 个 `ShowInMenu=(F,T,T,T,T)`** 的隐藏单位（如 `Unit_Type_69_IIA_CHI #20042`、`Unit_Type_80_II_CHI #20058`，CSDN 手册的恢复方法就是改 `ShowInMenu[0]` + TypeUnit 模块）。另外 `IsPrototype=True` 的 **334** 个全在表内（schema 旧释“不能用全局牌组”与数据不符）。
7. **两个缺席单位正是全库仅有的两个 `ShowInMenu` 全 False 单位**：`#113400 HEMTT_E3` 没有任何 ObjectReference 入边，且缺 `Nationalite`、`ProductionYear`、`UnitTypeTokens`、`MaxPacks`、`CoutEtoile`、`IsPrototype`，`ProductionPrice=[30,25,25,25,25]`、`MaxDeployableAmount` 全 0；`#113417 Mirage_IIIE2Z_SA` 只在 `OtanUnitIds` 有 1 条入边，有 6 个 token、无 `Nationalite`/`ProductionTime`。两者都还有 EXPR 路径。两者都像是被官方隐藏/废弃的内容，**别擅自补回表内当可玩**。
8. **登记要一起做**：rd_mod 的 AWACS/SPECIAL 等实测配方是「新 unit 本体 + 唯一 DescriptorId → 追加 `PlayableUnits` → 追加 `OtanUnitIds` 或 `PactUnitIds`（空闲键）→ EXPR 的 `$/GFX/Everything/Descriptor_Unit_<新>`（公司另加 `Descriptor_Company_<新>`）→ 本地化/公司等」。其 `SPECIAL_CATEGORY.md` 明说 `TAllUnits.PlayableUnits`、`PactUnitIds`、`EXPR/TRAN` 是**不同入口**，“只添加组卡 ID 不足以保证存档跨启动恢复”。
9. **重算的入边（到表项）**：对 2,225 项共有 **11,839 条**入边（8 个源类 / 15 个类+属性对 / 5,282 个源对象；其中 TAllUnits 自身 1 个源对象贡献 2,225 条）。只对全部 2,204 个 AuSol 的入边 = **11,727**（与 TUniteAuSolDescriptor 深档逐项一致）。23 个 FOB 另有 113 条（也含在 11,839 内）。
10. **原始布局**：`everything.ndfbin` 是压缩的（flags=128，zlib）；解压后 header+body 中 #18632 在 **1261614**。对象头 `[class=80][prop=436][type=0x11][count=2225]`；`+16` 起 **16 字节/项** = `[u32 9][u32 0xBBBBBBBB][u32 target id][u32 target class id]`，class 只有 81（AuSol）/82（FOB）。首项 `(9,0xBBBBBBBB,18633,81)`，索引 2202（0-based，第一个 FOB）`(…,20835,82)`，末项 `(…,20857,82)`。手改必须同时改 count、插/删 16 字节并重建 OBJE/TOC。

---

## 1. 唯一实例在哪

| 项 | 值 |
|---|---|
| class / class id | `TAllUnits` / **80** |
| 实例数 / id | **1** / **#18632** |
| 解压后 doc offset（含 40B 头） | 1261614（body 相对 1261574） |
| 声明属性 | **1**：`PlayableUnits`（prop id 436，type `0x11`=List，used 1 / total 1 / fill 1.0） |
| 实例实际字段 | 只有 `PlayableUnits`；没有 `ClassNameForDebug`、`_ShortDatabaseName` |
| 值 | 2,225 项，见 §2 |
| ObjectReference 入边 | **0** |
| TOPO | `top=True`（30,258 个 top 对象之一） |
| EXPR 命名路径 | **`$/GFX/Everything/AllUnits` → #18632** |
| RTTI | `Eugen::IA::TAllUnits`；`TSingleton<VTAllUnits@IA@Eugen@@,…>`（`archive/shelved/reverse_engineering/re_rtti.txt` L6691-6692） |

**邻接位置**（原文件对象顺序）：`#18628 TGamePhaseManagerDescriptor`、`#18629–#18631 TWargameStrategicGamePhaseDescriptor`（3 个阶段）、**`#18632 TAllUnits`**、`#18633 Unit_152mm_SpGH_Dana`… → 接着是 2,202 个 AuSol 的连续块（到 #20834），再是 23 个 FOB（#20835–#20857）。这说明它是源文件里放在单位块**之前**的全局表，后面紧接的单位对象就是它的列表元素——也是它“正好等于连续 id 区间”的原因。

`TAllUnits` 不属于单位层级：从 T-34 #19914 做引用闭包（295 个对象）里没有它；它 0 入边，也不可能被单位指到。**要改它只能走全局表/NDF 工具，不在 `/unit` 的单位页里。**

找不到“谁引用 #18632”是正常的：它的入口是 EXPR 名，不是 ObjectReference。类比 `TGamePhaseManagerDescriptor`（#18571/#18628 也靠 `$/GFX/Everything/gamePhaseManagerDescriptor`、`campDynGamePhaseManagerDescriptor` 取出）。

---

## 2. `PlayableUnits` 全量重算

### 2.1 组成、id 区间、顺序

| class | id 区间 | 数量 | 备注 |
|---|---|---:|---|
| `TUniteAuSolDescriptor`（class id 81） | #18633 – #20834 | **2,202** | 全部 `Unit_*`；全库该类共 2,204 |
| `TUniteDescriptor`（class id 82） | #20835 – #20857 | **23** | 全部 `Building_FOB_*` |
| **合计** | **#18633 – #20857** | **2,225** | 连续 2,225 个 id，逐个相等 |

- 2,225 个目标 id 的集合 **== `set(range(18633, 20858))`**；列表顺序 == id 升序；0 重复；0 悬空；元素 `(id, class)` 的 class 只出现 `{81,82}`。
- 23 个 FOB（按列表顺序）：`Building_FOB_ANZ, CAN, CHINE, CZ, DK, FIN, FR, HOL, ISR, ITA, JAP, NK, NOR, OTAN, POL, RDA, RFA, ROK, SA, SWE, UK, Varsovie, YUG`。
- **名字排序**：AuSol 不完全字典序（2,202 个相邻对里 18 处逆序，如 `Unit_ATGM_Milan_F2A`→`Unit_ATGM_Dragon`、`Unit_BMP2_No_missile`→`Unit_BMP2D`、`Unit_Challenger_1`→`Unit_Challenger2`、`Unit_T62_obr_1972`→`Unit_T62M`、`Unit_urss_T55`→`Unit_Barge_OTAN`）；23 个 FOB 恰好完全字典序。顺序看起来是源文件对象顺序的遗留；**未验证顺序有无 UI/索引语义**（rd_mod 新单位都直接追加到末尾，见 §5）。
- 典型样本：`[0]` #18633 `Unit_152mm_SpGH_Dana`；`[1281]` #19914 `Unit_T34_85M`；`[2201]` #20834 `Unit_rfa_Tornado_Marine`；`[2202]` #20835 `Building_FOB_ANZ`；`[2224]` #20857 `Building_FOB_YUG`。

### 2.2 与全部 `TUniteAuSolDescriptor` 对照：只缺 2 个

- 全库 2,204 个 AuSol；在表 **2,202**；表外 **2**：
  - **#113400 `Unit_HEMTT_E3`**：`ShowInMenu=[F,F,F,F,F]`；**0 条 ObjectReference 入边**（全库唯一一个没有被任何对象引用的 AuSol）；缺 `Nationalite`、`ProductionYear`、`UnitTypeTokens`、`MaxPacks`、`CoutEtoile`、`IsPrototype`；有 `ProductionPrice=[30,25,25,25,25]`、`MaxDeployableAmount=[0,0,0,0,0]`、`ProductionTime=2`、`Factory=9`、`MotherCountry=US`、`Category=6`、`IconeType=1`、`DeathExplosionAmmo #20901`。
  - **#113417 `Unit_Mirage_IIIE2Z_SA`**：`ShowInMenu=[F,F,F,F,F]`；**唯一入边 = `TShowRoomDeckSerializer.OtanUnitIds` 1 条**（不在 Pact）；有 `Nationalite` 缺省、`ProductionYear=1987`、`MaxPacks=1`、`Factory=7`、`CoutEtoile=3`、`ProductionPrice=[80,200,200,200,200]`、`MaxDeployableAmount=[0,3,0,2,0]`、6 个 `UnitTypeTokens`、`MotherCountry=SA`；`ProductionTime` 缺省。
- 全库 `ShowInMenu` 模式：`(T,T,T,T,T)` 1,863；`(T,F,F,F,F)` 300；`(F,T,T,T,T)` 39；`(F,F,F,F,F)` **2**（就是上面两个）。**表外 ⇔ 全 False** 在本版本完全重合（相关，不等于已验证的生成规则：39 个 F 开头仍留在表内）。
- 两个缺席者的对象号在尾部块（#113400/#113417，远离主体 18633–20857；#113397–#113399 是 TTypeUnitTag），像后来补丁/废弃块；它们都还有 EXPR 路径、但 `ShowInMenu` 全 False。**不补回、不删任何名单**（除非做 §9 实验）。
- 反例提醒：表内 27 个无 token 单位（全库 28 个，含 HEMTT）与 39 个 `(F,T,T,T,T)` 隐藏单位说明“进表”不等于“军械库显示”。

### 2.3 与 Otan/Pact 名单的集合关系（本轮重算）

| 池（`TShowRoomDeckSerializer` #122358） | 总项 | AuSol | FOB | 键 |
|---|---:|---:|---:|---|
| `OtanUnitIds` | 1,499 | 1,482 | 17 | 连续 1..1499 |
| `PactUnitIds` | 982 | 973 | 9 | 连续 1..982 |
| 交集 | 255 | 252 | 3（SWE/FIN/YUG） | — |
| 并集 | 2,226 | 2,203 AuSol（252 双列） | 23 | — |

- **`PlayableUnits = (Otan ∪ Pact) − {#113417 Unit_Mirage_IIIE2Z_SA}`**；`Pact ⊆ PlayableUnits`（982/982）；`Otan − PlayableUnits = {Mirage}`（仅 1 项）；`PlayableUnits − (Otan ∪ Pact) = ∅`。
- 23 个 FOB 全部在 Otan 或 Pact（17 + 9，SWE/FIN/YUG 双列）；没有“只在 PlayableUnits、两池都不在”的单位。
- 阵营池里的 AuSol 数（1,482 / 973）就是旧深档常引的两个数；**不是** 1,499/982（那两个含 FOB）。
- 键是 `MapList<连续整数, ObjectRef>`，追加新单位取“当前最大 + 1”（AWACS 用 `next(1..2048 not in used)`）；不是本表的索引。T-34 不在 Otan，在 Pact 的键 280。

### 2.4 表内成员构成（分布）

| 项目 | 分布 |
|---|---|
| `ShowInMenu`（2,202 AuSol） | `TTTTT` 1,863；`TFFFF` 300；`FTTTT` 39（无全 F） |
| `UnitTypeTokens` 个数 | 缺省 27；1:109；2:302；3:417；4:452；5:507；6:388（全库 2,204 另加 Mirage=6 → 6:389；HEMTT 缺省 → 28） |
| `IsPrototype` | True 334（全部在表内）；缺省 1,868；无显式 False |
| `Nationalite` | 有值 **905**（全部 = 1）；其余 1,297 缺省 |
| `Factory` | 3:218；6:294；7:263；8:398；9:231；10:243；11:167；12:65；13:323（仅这 9 种） |
| `MotherCountry` | 23 个国码，恰好 23 国（URSS 205、US 172、POL 108、RDA 106、CHI 102、NK 102、TCH 98、YUG 97、ISR 96、UK 95、ITA 104 等） |
| FOB | 23 个 `Building_FOB_*`，每国/联军 1 个；`Factory=3`、`MotherCountry` 对应国码 |

> 关于 `Nationalite`：905 全为 1、只在部分国家单位上显式写；不要拿“Nationalite 缺省”推断不可玩（多数可玩单位都缺省）。`UnitTypeTokens` 缺省 27 个亦在表内（战役/教程/AI 变体）。

### 2.5 顺序

- 列表顺序 = 目标 id 升序（`[0]=#18633` … `[2224]=#20857`）；这同时是连续对象块的自然顺序。
- 名字顺序只是近似字典序（AuSol 有 10 处逆序）；FOB 完全字典序。**不得从名字排序推导索引**。
- rd_mod 的 AWACS / SPECIAL / DATALINK / ENGINEER / FIREFIGHTER / EWR 等构建脚本都直接 `PlayableUnits + [ref(uid)]` **追加到末尾**，并同时追加阵营池；旧深档也记 `2225→2226` 成功。故“末尾追加”是可用的；中间插入/排序未测（见 ALLU-T4）。

---

## 3. 声明属性（逐项）

`TAllUnits` 只有 1 个声明属性，`key_fields` 已 1:1 覆盖（无多、无漏）。

### `PlayableUnits` — List（`0x11`）

- **含义**：全局可玩单位（可出场单位描述符）的扁平 `List<ObjectReference>`；每个元素是 `(目标对象 id, 目标 class id)`，没有 key、没有 ExperienceLevel、没有数量。目标 class 只能 81（AuSol）或 82（TUniteDescriptor 的 FOB）。
- **典型值**：唯一实例上 `List[2225]`；2,202 AuSol + 23 FOB；id 连续段 18633..20857；无重复/悬空。分布见 §2.4。
- **改法**：新单位 append `ref(new_unit)`（见 §5.2）；别放 Company/模块（本表只收 unit/FOB）；别复制整个 TAllUnits 对象；删/移条目时别删 unit 本体。原始改要改 obj+12 的 count 并插入 16 字节（见 §5.4）。
- **它不是**：不是牌组（阵营池是 `OtanUnitIds`/`PactUnitIds`）、不是限额（`TLimitationPerUnit`）、不是“军械库可见开关”（`ShowInMenu`/token）、不是单位父子关系（`UpgradeRequire` 等）。

> 本类没有其它声明属性，也没有身份字段（无 `ClassNameForDebug`/`_ShortDatabaseName`）。`data/reports/schema_reference.json`：objects=1，PlayableUnits used/total=1/1、fill=1.0、samples=`["List[2225]"]`；`docs/UNIT_SCHEMA.md` L522 一行同样只列 `PlayableUnits`。

---

## 4. 引用关系（全库扫描）

### 4.1 出边（TAllUnits → 谁）

| 目标 class | 条数 | 目标数 | 备注 |
|---|---:|---:|---|
| `TUniteAuSolDescriptor` | 2,202 | 2,202 | #18633–#20834，全 1:1 |
| `TUniteDescriptor` | 23 | 23 | 全 `Building_FOB_*`，#20835–#20857 |
| 其它 | 0 | 0 | — |

全类出边 **2,225** 条，全部来自 `PlayableUnits`；无去重损失（distinct=2,225）。没有悬空引用，没有指向自己。

### 4.2 入边（谁 → TAllUnits / 谁 → 表项）

**A. 对单例 #18632 本身：0 条。** 126,019 个对象的所有属性（包括 MapList 的 key 与 value）递归扫描，零命中。所以任何只做 ObjectReference 反查的工具都会说“没人用”。

**B. 命名根 / 根表：**

| 入口 | 值 |
|---|---|
| EXPR | `$/GFX/Everything/AllUnits` → 18632（EXPR 路径里名称含 `AllUnits` 的仅此 1 条；全树 15,877 条路径） |
| TOPO | 含 18632，top=True（30,258 个 top 之一；所有单位也 top） |
| RTTI | `Eugen::IA::TAllUnits` + `TSingleton<…>`（`re_rtti.txt` L6691-6692） |

**C. 对 2,225 个表项的入边合计：11,839 条 / 5,282 个源对象（含 TAllUnits 自身 1 个源对象 / 2,225 条，另 7 个源类）/ 15 个「类+属性」对：**

| 源类 | 属性 | 边数 | 源对象 | 目标数 |
|---|---|---:|---:|---:|
| `TLimitationPerUnit` | `Descriptor` | 3,881 | 3,881 | 1,023 |
| `TAllUnits` | `PlayableUnits` | 2,225 | 1 | 2,225 |
| `TShowRoomDeckSerializer` | `OtanUnitIds` | 1,498 | 1 | 1,498 |
| `TLimitationPerUnit` | `Transporter` | 1,063 | 1,063 | 130 |
| `TShowRoomDeckSerializer` | `PactUnitIds` | 982 | 1 | 982 |
| `TTransportableModuleDescriptor` | `TransportListAvailableForSpawn` | 932 | 281 | 189 |
| `TUniteAuSolDescriptor` | `UpgradeRequire` | 787 | 787 | 787 |
| `TUnitSpawnInfos` | `Descriptor` | 166 | 166 | 21 |
| `TShowRoomNdfDeckPack` | `MainUnit` | 160 | 160 | 139 |
| `TWargameDeckEndOfMissionRules` | `ComboToRebuild` | 64 | 5 | 13 |
| `TShowRoomNdfDeckPack` | `OptionalTransport` | 28 | 28 | 21 |
| `TUnitSpawnInfos` | `TransportDescriptor` | 28 | 28 | 2 |
| `TWargameDeckEndOfMissionRules` | `TransportsNotToSave` | 21 | 5 | 6 |
| `TShowRoomNdfDeckPack` | `OptionalSuperTransport` | 2 | 2 | 2 |
| `TLimitationPerUnit` | `SuperTransporter` | 2 | 2 | 1 |

> 计数含 MapList 的 **key 和 value**（`ComboToRebuild` 的 key 是单位引用，必须算；只算 value 会把它算成 32 而非 64，全 AuSol 总数会差 32 对不上旧深档）。合计 11,839 = 上表全部行。

**D. 与旧 AuSol 深档对账（只算 2,204 个 `TUniteAuSolDescriptor` 目标，11,727 条）：** TLimitationPerUnit 3,825+1,063+2；TAllUnits.PlayableUnits 2,202；TShowRoomDeckSerializer 1,482+973；TTransportableModuleDescriptor 932；UpgradeRequire 787；TUnitSpawnInfos 161+28；TShowRoomNdfDeckPack 157+28+2；TWargameDeckEndOfMissionRules 64+21。与本轮逐项一致。对 2,202 个“表内 AuSol”是 11,726 条（比全 AuSol 少 Mirage 的 1 条 Otan）；对 23 个 FOB 另有 113 条：TLimitationPerUnit 56、TAllUnits 23、Otan 17、Pact 9、TUnitSpawnInfos 5、TShowRoomNdfDeckPack.MainUnit 3。11,726 + 113 = 11,839。

**E. 没有的关系：** `TUniteAuSolDescriptor` 的 35 个字段里没有任何指向 TAllUnits 的字段；没有 `TAllUnits` 的其他实例；没有任何 `TShowRoomDeckSerializer`/`TLimitationPerUnit`/公司/模块引用单例对象。

### 4.3 EXPR 的细节

- 单例路径：`$/GFX/Everything/AllUnits`。
- **全部 2,225 个表项各自有直接 EXPR 路径**：2,202 个是 `$/GFX/Everything/Descriptor_<ClassNameForDebug>`（如 Unit_T34_85M → `$/GFX/Everything/Descriptor_Unit_T34_85M`）；23 个 FOB 是 `$/GFX/Everything/Descriptor_Building_FOB_<国家>`。
- 表外两个单位也有路径：`Descriptor_Unit_HEMTT_E3`、`Descriptor_Unit_Mirage_IIIE2Z_SA`。所以**不能拿“EXPR 有路径”反推它在本表**（全库 `Descriptor_Unit_*` 共 2,207 条 = 2,202 表内 + 2 表外 + 3 个非 AuSol：`UniteGhost #114236`、`UnitBarycentre #114238`、`FakeTargetForShowRoom #115169`）。
- `TShowRoomDeckSerializer #122358` 本身**没有** EXPR 路径（不是所有重要表都是根），其可达性来自别处；本表是 EXPR 根。

### 4.4 三个“单位名册”入口不是一回事

| 入口 | 对象 | 结构 | 本轮的定位 |
|---|---|---|---|
| `TAllUnits.PlayableUnits` | **#18632** | 扁平 List，2,225 | 全局可玩总名册；EXPR `AllUnits` 根 |
| `TShowRoomDeckSerializer.OtanUnitIds` | #122358 | MapList key→unit，1,499 | 蓝方军械库/卡组可选池；键 1..1499 |
| `TShowRoomDeckSerializer.PactUnitIds` | #122358 | MapList，982 | 红方池；键 1..982 |
| `TLimitationPerUnit` | 3,881 行，在 `TWargameNationDeck.UnitLimitations` 下 | list | Army General 编成/上限，**不是**本表 |
| EXPR `$/GFX/Everything/Descriptor_Unit_*` | 2,207 条 | 命名树 | 存档/导出按对象路径解析；和本表独立 |

---

## 5. 怎么用 / 怎么改

### 5.1 找到它

- `python core\ndf_explore.py object 18632 --depth 1`（会显示 `PlayableUnits List` + 前几项）。
- `python core\ndf_explore.py class-objs TAllUnits --limit 3` → `#18632`。
- 或任何按 class/对象的表编辑器。**不能**从 `/unit` 的 T-34 页面顺着模块点进去（0 入边/不在闭包）。
- 需要 raw 结构时看 §5.4；不要按字符串 “TAllUnits” 找（STRG 0 命中）。

### 5.2 新单位登记（实测配方，按顺序）

1. **克隆/新建单位对象**：`TUniteAuSolDescriptor`（新 `DescriptorId`、新 `ClassNameForDebug`/`_ShortDatabaseName`、私有 CompanyUnit/Company 等）或 FOB 走 `TUniteDescriptor`。详见 `TUniteAuSolDescriptor` 深档 §7 与 `TCompanyUnitModuleDescriptor` 深档。
2. **追加本表**：`PlayableUnits = PlayableUnits + [ObjectReference(new_unit)]`。位置：末尾（原版块后）。
3. **追加阵营池**：`TShowRoomDeckSerializer.OtanUnitIds` 或 `PactUnitIds` = 原 MapList + `[next_free_key, ref(new_unit)]`；当前可用 key 1500 / 983（旧记录里 1499/982→1500/983）。键必须连续/唯一，不要重复已有 key。
4. **EXPR 导出**：在 EXPR 的 `$/GFX/Everything` 下加 `Descriptor_Unit_<新>`（以及 `Descriptor_Company_<新>`）；rd_mod 的 `special_category/build.py:18-57` 是 `export_units()` 的参考。`SPECIAL_CATEGORY.md` L23-25 强调这是与 PlayableUnits/PactUnitIds 不同的入口。
5. **其余**：本地化（`unites.dic` 的 hash/名称）、`NameInMenuToken`、`TypeUnit` 主/瘦身件、`Company.Label`、国旗（`TextureMotherCountryForInterface`）、`TLimitationPerUnit`（若走 Army General）等，按对应深档。
6. **验证**：重新解析后 `len(PlayableUnits)` 增加、无重复/无悬空；新单位各引用 class id 对；再走统一游戏测试通道（本子 Agent 不启动游戏）。

> 2026-11 旧实验（存档级，非本轮实测）：增加 `DescriptorId` 唯一 + PlayableUnits + OtanUnitIds 后，军械库可用单位 2186→2187、搜索 ASSAULT 出现克隆变体（`PLAN_COMPONENT_LIBRARY.md` L57-90）；同轮也出现“追加成功但按新显示名搜索返回 0”的记录（`PLAN_COMPONENT_BUILDER_V4.md` L341，归因于本地化/其它入口未做）。BIGMEK_PLAN L725-740 记录 2225→2226、Otan 1499→1500、Pact 982→983。说明本表参与登记，但**不能**从此断言“单加本表就够”。

### 5.3 隐藏 / 恢复 / 删除

- **隐藏**一个原版单位：社区（CSDN 手册）做法是改 `TUniteAuSolDescriptor.ShowInMenu[0]` False→True 的反向（还要注意 `UnitTypeTokens`、`TypeUnit` 模块）；不要先删本表。表内 39 个 `(F,T,T,T,T)` 就是这种隐藏但仍登记的单位。
- **恢复**被隐藏的原版单位：社区步骤 = `ShowInMenu` 第 1 项 True + 给 `TypeUnit` 套用一个未取消的同类单位的值（CSDN 手册）。它没提 PlayableUnits；本表两个表外单位则同时是全 False 且不登记，是否也要补表未测（ALLU-T3）。
- **删除**一个可玩单位：从 `PlayableUnits` 去掉那一项（并检查阵营池是否也去）；不要删除 unit 对象本身（它在 TLimitationPerUnit/UpgradeRequire 等还有大量入边）。仅在表内删会怎样见 ALLU-T2。
- **不要**把公司（`Company_*`，TUniteDescriptor）或模块加进本表：本表元素 class 只 81/82；公司不属于单位名册（`TCompanyUnitModuleDescriptor.md`：只给 unit 加 PactUnitIds/PlayableUnits，公司不进）。

### 5.4 原始字节布局（要手改时）

`everything.ndfbin` 是 zlib 压缩的 CNDF（flags=128，header 40B，解压后 21,188,634B）。以下 offset 是**解压后 header+body 的 doc offset**（不是压缩文件 seek）：

| 位置 | 值 |
|---|---|
| 对象 #18632 | doc offset **1261614**（body relative 1261574） |
| +0 | u32 class id = **80** |
| +4 | u32 prop id = **436**（PlayableUnits） |
| +8 | u32 type = **0x11**（List，17） |
| +12 | u32 **count = 2225** |
| +16 | 第 0 项起，**16 字节/项** |
| 项内 +0 / +4 / +8 / +12 | u32 `9` / u32 `0xBBBBBBBB`（objectref tag）/ u32 target id / u32 target class id |
| 首项 / 索引 2202（第一个 FOB）/ 末项 | `(9, 0xBBBBBBBB, 18633, 81)` / `(9, 0xBBBBBBBB, 20835, 82)` / `(9, 0xBBBBBBBB, 20857, 82)` |

- 全 2,225 项 prefix 均为 9、tag 均为 0xBBBBBBBB、class 只有 81/82（本轮验证）。
- 追加 = 在列表末尾插 16B、把 `obj+12` 的 count +1，并**更新 OBJE 区偏移/所有受影响 offset 与 TOC**。旧的 `archive/shelved/tools_legacy/add_playable.py` 用「16B 模板插入 + TOC/OBJE 重建 + 重载校验」演示过；rd_mod 的 `Editor.patch(catalog, PlayableUnits=…)` 是结构化做法。
- 解析器注意：`ndf_edit.NdfEditor.find(...,'PlayableUnits').off` 指向列表尾部（不是元素起点），`length` 语义也不是字节数；请用 §5.4 的对象 offset/count 或结构化 API。
- 改前备份；改后重载：`len(items)==count`、目标 id 存在、无重复、class 正确。

### 5.5 共享 / 克隆

- 全类 1 个对象、0 入边、2,225 条出边：它是**全局共享根**，不是模块；没有“每个单位一份”。旧文档（`UNIT_PROPERTY_RESEARCH.md`、`PLAN_UNIT_PROPERTY_CLONE.md`）明确把 `TAllUnits`/DeckSerializer 这类全局静态表列进 `deep_clone` 共享白名单，不随单位图复制。
- 2,225 个目标单位彼此是独立对象；本表只是引用它们。克隆一个单位后，新的 unit 不会自动进表——要手动 append（§5.2）。
- 新单位/新公司不要占两池的 `OtanUnitIds`/`PactUnitIds` 以外的表；**公司**不进本表。
- 本表对象 #18632 无 `ClassNameForDebug`（不能靠名字）；它属于 TOPO 根，且 EXPR 名 `AllUnits` 是命名入口。要“复制一份 TAllUnits”只能做成新对象 + 新 EXPR 名（未测是否可行，见 ALLU-T6）。

---

## 6. 典型样本

| 列表索引 | object id | class | 名称 | 说明 |
|---:|---:|---|---|---|
| 0 | 18633 | `TUniteAuSolDescriptor` | `Unit_152mm_SpGH_Dana` | 列表第一项；紧跟 TAllUnits 的对象 |
| 1 | 18634 | `TUniteAuSolDescriptor` | `Unit_2K12_Kub` | |
| 1281 | 19914 | `TUniteAuSolDescriptor` | `Unit_T34_85M` | 本档的 T-34；PactUnitIds key 280；不在 Otan |
| 2201 | 20834 | `TUniteAuSolDescriptor` | `Unit_rfa_Tornado_Marine` | 最后一个 AuSol |
| 2202 | 20835 | `TUniteDescriptor` | `Building_FOB_ANZ` | 第一个 FOB；class 82 |
| 2224 | 20857 | `TUniteDescriptor` | `Building_FOB_YUG` | 列表末项 |
| — | 113400 | `TUniteAuSolDescriptor` | `Unit_HEMTT_E3` | **不在表**；ShowInMenu 全 False；0 入边；字段残缺 |
| — | 113417 | `TUniteAuSolDescriptor` | `Unit_Mirage_IIIE2Z_SA` | **不在表**；只在 Otan（1 入边）；ShowInMenu 全 False |

---

## 7. 坑（先看 JSON 的 pitfalls，12 条）

1. **不是单位子模块**：0 入边；只能按 class/id/EXPR 根找；不要随单位 clone。
2. **全局共享单例**：改一处影响整库；改前备份。不是每单位一份。
3. **别只改本表**：Otan/Pact、EXPR/TRAN、DescriptorId、本地化、Company 是不同入口（rd_mod 文档明说只加组卡 ID 不足以跨启动恢复存档）。
4. **两表不是互为子集**：Mirage 在 Otan 不在本表；不能拿本表顶替阵营池/牌组资格判断。
5. **在表 ≠ 军械库可见**：27 个无 token，39 个 `(F,T,T,T,T)`；可见性看 ShowInMenu/token 等。
6. **IsPrototype 334 个全在表内**：旧释“不能用全局牌组”与数据矛盾，别用它过滤。
7. **两个缺席者 = 全 False 隐藏单位**：HEMTT 0 入边且字段残缺；Mirage 只在 Otan。两者都有 EXPR 路径；别擅自补回。
8. **顺序/id**：原表 = 连续 id 块（升序）；AuSol 名字基本字典序、FOB 完全字典序；追加末尾可行，是否排序敏感未测。
9. **元素带 class id（81/82）且 16B/项**：raw 编辑必须带上正确 class id；改 count + 重建 OBJE/TOC；`val.off` 不是元素起点。
10. **不是所有 TUniteDescriptor**：只有 23 个 FOB；2,227 Company、360 Missile、Smoke/Fire 等不在。
11. **无 ClassNameForDebug/字符串**：按 class 80 或 id 18632 或 EXPR `AllUnits` 找；不要搜索 “TAllUnits”。
12. **0 入边不代表没用**：TOPO 根 + EXPR 名；`TShowRoomDeckSerializer` 反例（无 EXPR 但仍可用）。找消费者不能只反查引用。

---

## 8. 不确定 / open questions（详见 JSON）

1. **运行时消费者到底是谁**：军械库枚举、存档/卡组校验、AI/战役加载、还是全部？只有 0 入边、EXPR 根、TOPO、RTTI 单例、两个旧“军械库 +1”记录，没有代码 xref/单变量实验。
2. **为什么恰好缺 HEMTT_E3 与 Mirage_IIIE2Z_SA**：都是全 False + 尾部对象号；HEMTT 0 入边且字段残缺，Mirage 仍在 Otan。官方隐藏/废弃/预购奖励？补回是否可用？未测。
3. **成员规则**是否就是“所有 AuSol 除全 False + 所有 FOB”？（本版本 100% 吻合；39 个 F 开头仍留在表内。）是人工维护还是生成器？未知。
4. **顺序/索引有语义吗**：原表=id 连续段；rd_mod 只做 append。UI 排序是否只看别处字段未测。
5. **只从本表删（留 Otan/Pact）会怎样**：Mirage 是“Otan 有、本表无”的活例子，但它同时全 False，无法区分。
6. **只加 PlayableUnits 而不加 Otan/Pact** 是否只进军械库？两个入口各自的必要性未隔离。
7. **27 个无 token 单位也在本表**：所以 “playable” 到底是不是“所有可实例化单位”而非“军械库可选”？TUnitSpawnInfos 目标 21/21 在表内，但表外单位也没被它引用，不能区分。
8. **EXPR 名称 vs class 查找**：`$/GFX/Everything/AllUnits` 改名/删除后引擎是否按 class 找唯一实例？RTTI 只证明类/单例存在。需 ALLU-T6。
9. **“最小登记集合”**：本表 + Otan/Pact + EXPR + DescriptorId + Company + 本地化，每个入口的因果作用待统一测试通道。
10. **重复/错类型条目**会被去重、忽略还是崩溃？需 ALLU-T4/T5。
11. **其它层/模式**是否也有 TAllUnits/等价表？本轮只做了 data/ndf/everything.ndfbin。

---

## 9. 实验规格（全部 `not_run` — 本轮只读，不启动游戏）

| id | 规格 | 预期/目的 |
|---|---|---|
| **ALLU-T1** | 克隆 T-34 为新单位（新 DescriptorId、私有 CompanyUnit/Company）。A 只 append PlayableUnits；B 只 append PactUnitIds（键 983）+ 新 EXPR；C 两表都加（+EXPR）；D 两表都加但不加 EXPR。看军械库计数/搜索、组卡可选、保存→退出→重启→读档→部署。 | C 走通全链；A 可能只进军械库不可组卡；B 可能可组卡但军械库不列；D 检验 EXPR 是否也是读档必需。 |
| **ALLU-T2** | 从 PlayableUnits 单删 T-34 #19914（保留 Pact 键 280）；另一份两表都删。看军械库是否还有 T-34、旧卡组加载/部署、新卡组可选、启动报错。 | 判断本表是否只影响军械库枚举；与 Mirage 对照。 |
| **ALLU-T3** | 把表外两个补回：A 只 append HEMTT_E3；B 只 append Mirage_IIIE2Z_SA；C 两者都 append 且 ShowInMenu 全 True；D C + 给 HEMTT 补 token/year/MaxPacks。 | 判断缺席单位是“名单遗漏的隐藏内容”还是废弃对象；补回是否可见/可用。 |
| **ALLU-T4** | 复制列表：A 末尾重复 append T-34 ref；B 末尾 append 一个假新 ref；C 把 T-34 ref 放 index 0；D 按字母序插入。看军械库条目数/排序、重复是否去重/报错、启动是否正常。 | 顺序/重复语义及 append 是否安全。 |
| **ALLU-T5** | 末尾 append 一个 Company/模块对象；再改一条现有 ref 的 class id（FOB 的 82 写成 81）做坏类型副本。启动并看加载/军械库/报错。 | 验证只接受 AuSol(81)/FOB(82)；错 class 是否崩溃。 |
| **ALLU-T6** | 副本里把 EXPR 路径 `$/GFX/Everything/AllUnits` 改名/删除（保留 #18632 与表）；另一份把该路径指向一个空 TAllUnits 克隆。看启动、军械库是否空、是否回退按 class 查找。 | 确认引擎是否靠 EXPR 名取单例，是否存在 class 备用查找。 |

---

## 10. 来源 / 复现

**数据与脚本**
- `data/ndf/everything.ndfbin`；`data/reports/schema_reference.json` → `TAllUnits`；`docs/UNIT_SCHEMA.md` L522。
- 复现命令：`python core\ndf_explore.py object 18632 --depth 1`、`class-objs TAllUnits`。全量统计用 `core/ndf_explore.py` 的 `Model`（`core/ndf.py`），EXPR/TRAN 解析与 `archive/research/rd_mod-src/development/tools/runtime/special_category/build.py` 中 `read(offset)` 一致。
- 相关深档：`docs/modules/deep/TUniteAuSolDescriptor.json`/.md §4.4、`TUniteDescriptor.json`、`TUniteDescriptor.md`、`TCompanyUnitModuleDescriptor.md`、`TTransportableModuleDescriptor.md`、`TLimitationPerUnit.md`、`TUnitSpawnInfos.*`、`TShowRoomNdfDeckPack.json`。

**仓库内文档 / 历史记录**
- `docs/modules/DEEP_PLAN.md` §2；`docs/NDF_DATA_GRAMMAR.md` L400-410（28 个无 token 单位、23 FOB）。
- `archive/research/rd_mod-src/development/docs/SPECIAL_CATEGORY.md` L23-25（三入口不同；只加组卡 ID 不足以跨启动恢复）；`DECK_AND_FACTIONS.md` L65/L92。
- `archive/research/rd_mod-src/development/tools/runtime/awacs/build_data.py` L74-78（append PactUnitIds + PlayableUnits）；`special_category/build.py` L18-57（EXPR 导出）。
- `archive/shelved/docs/archive/BIGMEK_PLAN_rounds1-24.md` L725-740；`archive/shelved/docs/PLAN_COMPONENT_LIBRARY.md` L57-90；`PLAN_COMPONENT_BUILDER_V4.md` L341。
- `archive/shelved/tools_legacy/add_playable.py`；`archive/shelved/projects/opensource/red-dragon-modkit/docs/HOW_WE_UNPACKED.md` L177。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6691-6692（TAllUnits RTTI / TSingleton）。

**社区资料（查过）**
- WGRD-Mod-Toolkit 文档：`parameters/decks.md` L45-53（Listed in deck selector / Deck-code slot）、`tutorials/units/change-membership.mdx`、`troubleshooting/missing-unit.md`。**全套 Toolkit 文档 grep `TAllUnits|PlayableUnits|OtanUnitIds|PactUnitIds` 0 命中**——说明 Toolkit 用“Showroom/单位资格链”的说法，没有提这张 NDF 级表。
- CSDN《[战争游戏红龙修改手册](https://blog.csdn.net/fengmao31/article/details/109278075)》：恢复隐藏单位 = `ShowInMenu` 第 1 项 False→True + `TypeUnit` 套用未取消的同类单位；跨阵营改 `MotherCountry` 要同步 `TShowRoomDeckSerializer.PactUnitIds`。全文未提 TAllUnits。
- web_search（2026-12-22）`TAllUnits` / `PlayableUnits` Wargame 无相关命中（结果多为 Arma、OpenXcom 等）；故本档 TAllUnits 证据全部来自仓内数据与项目文档。

---

*作者：deep-allunits · 2026-12-22 · 全量只读重算，未启动游戏*
