# TMissileCarriageConnoisseur · 导弹挂载行家（深度档案）

> **状态** `needs_test` — 结构 / 计数 / 引用 / 共享 / TOPO = 确定；运行期语义 = 推测（CC-T1…CC-T6 全部 not_run）  
> **数据基准**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，Build 131544）；本轮用 `core/ndf_explore.Model` 只读重算，全部数字可复跑。  
> **机器可读版**：[TMissileCarriageConnoisseur.json](../../../data/modules/deep/TMissileCarriageConnoisseur.json) · 作者 deep-connoisseur · 2026-12-21

## 0. 结论先行

- **它是什么**：导弹挂载外观链的**中间层 / 实际载荷**（**489** 个，与 `TMissileCarriageModuleDescriptor` 一一对应）。模块本身只有 `ControllerName` 与 `Connoisseur` 两个指针；真正的 3 个参数都在本类：**`MeshDescriptor`**（489/489 = 宿主 high/wreckedhigh 高模网格）、**`PylonSet`**（7 个共享 `TMultiPylonSet` 之一）、**`WeaponInfos`**（711 条可见武器组的列表容器）。全库没有两个 conn 共享；489 个 conn 的 3 个字段全部填写、顺序固定（`MeshDescriptor, WeaponInfos, PylonSet`），没有可选字段、没有 `ClassNameForDebug`。
- **它不是**武器数值入口：本类 0 条边指向 `WeaponManager` / 炮塔 / `TMountedWeaponDescriptor` / `TAmmunition`；489 个宿主 **全部**另有 `WeaponManager`。`WeaponIndex`/`Count` 只是玩法侧（`TagIndex`、`Salves[stock]×NbTirParSalves`）的镜像，见 `TMissileCarriageWeaponInfo` 深档。
- **新发现（本档补）**：**489/489 个 `TMissileCarriageConnoisseur` 都是 NDF 的 TOPO 顶层对象**。对比：`TMissileCarriageModuleDescriptor` 0/489、`TMissileCarriageWeaponInfo` 0/711、`TMissileCarriageSubDepictionGenerator` 0/382、`TMissileCarriageSubDepictionMissileInfo` 0/1824、`TDepictionTemplate` 0/5175。克隆 conn 的自写 patch 要把它登记进 TOPO（`core.ndf_build.clone_object` 自动加；rd_mod 的 J-20 后处理曾漏登，见 §7 坑 1）。`TMultiPylonSet` 7/7、`TDepictionPylonSet` 8/8 也全在 TOPO。
- **`MeshDescriptor` 的直译“导弹网格”是错的**：489/489 等于宿主主 `TDepictionTemplate` 的 `SelectorId='high'`（`DepictionAlternatives[0]`）与 `'wreckedhigh'` 的 `MeshDescriptor`，是**宿主高模网格**；其中 **130/489** 还等于 `TTurretSkeletonModuleDescriptor.MeshDescriptor`。导弹弹体网格在下一层 `TMissileCarriageSubDepictionMissileInfo.Depiction → TDepictionTemplate → TDepictionDescriptor.MeshDescriptor`（如 `AGM_65_Maverick.Ase2NdfBin`）。
- **一条链、两条回指边**：入边共 **871** 条 = `TMissileCarriageModuleDescriptor.Connoisseur` **489** + `TMissileCarriageSubDepictionGenerator.MissileCarriageConnoisseur` **382**；入度 **2:382、1:107**。107 个仅 module 的 conn = 100 个没有 generator 的宿主 + 7 个 HAWK 家族 conn（它们共享 generator `#63625`，而 `#63625` 只指 `#51436`）。所有 7 个 HAWK 内容相同（W1 / MissileType1 / Count3、Pylon `#59051`）。
- **T-34 没有**：`Unit_T34_85M #19914` 的 25 个模块键不含 `"MissileCarriage"`；4 跳可达的 150 个对象中 0 个本类。模板用 A-10 `#20557`、AH-64 `#20315`、2K12 Kub `#18634`、BMP1P `#18753`。
- **未实测**：本轮没有启动游戏。全部实验（TOPO 登记、mesh 同步、pylon 同步、WeaponInfos 空/重/序、module↔generator 谁是权威）均为 `not_run`；**唯一**与本链有关的实机是前轮 EXP-02（只改 A-10 `WeaponInfo.Count` 6→5 → 预览少一枚 Maverick、面板仍 x6；6→2 预览崩）。

```text
TUniteAuSolDescriptor.Modules["MissileCarriage"]        （489 个宿主，每单位恰 1 条）
  → TModuleSelector #32307  ControllerName="MissileCarriageController"
       Selection → TModuleSelectorFilter #34410（共享；Condition #47305 = OR(ParamId11=1,2)）
       Default   → TMissileCarriageModuleDescriptor #45204
                      Connoisseur → TMissileCarriageConnoisseur #56845   ← 本类（TOPO 顶层；489/489）
                         ├ MeshDescriptor → TResourceMultiMaterialMesh #77149   （宿主 high；== wreckedhigh）
                         ├ PylonSet       → TMultiPylonSet #59051               （7 个共享之一）
                         └ WeaponInfos[]  → TMissileCarriageWeaponInfo #77150   （W2 / MissileType2 / Count6）

宿主主外观 TDepictionTemplate #56838 .SubDepictionGenerators[0]
  → TMissileCarriageSubDepictionGenerator #77138
       MissileCarriageConnoisseur → #56845      （回指本 conn；382/389 宿主是同一个 conn）
       Pylons                     → #59051      （== conn.PylonSet；389/389 宿主）
       Missiles[]                 → 6 × TMissileCarriageSubDepictionMissileInfo #91307–#91312
                                       → Depiction → TDepictionTemplate → TDepictionMissileSelector
                                             PhysicalProperty = tourelle2_missile_1 … 6
```

> 链图里的 id 都是 A-10 的实例；`489/489`、`711`、`7` 等为全库计数。

## 1. 三个声明属性（全表）

| 属性（prop_id） | 声明类型 | 填充 | 含义 / 典型值 | 改法 |
|---|---|---:|---|---|
| **`MeshDescriptor`**（820） | `ObjectReference → TResourceMultiMaterialMesh` | 489/489 | **宿主高模网格**（2 个字段：`FileName`、`UsefulnessMask`），不是导弹网格。489/489 == 宿主主模板 `SelectorId='high'` 与 `'wreckedhigh'` 的 `MeshDescriptor`（同一个对象）；489 个 conn → 489 个互异 mesh。这批 mesh 还被 `TDepictionDescriptor` 引 978 次（high 489 + wreckedhigh 489）、被 `TTurretSkeletonModuleDescriptor.MeshDescriptor` 引 130 次 → 入度 3→359、4→130。A-10 `#56845→#77149`（`A10_Thunderbolt_II.Ase2NdfBin`，mask 262145）；Kub `#47367→#34448`（mask 131074）；BMP1P `#47947→#35228`（mask 262146）。 | 换模型要**同步**：克隆 mesh 后让 high、wreckedhigh、conn 三处都指它（130 个还有 `TTurretSkeleton` 第四处）。不要就地改共享 mesh 的 `FileName`；不要填导弹 mesh。只改 conn 不改 high 无原版先例（CC-T2）。 |
| **`PylonSet`**（822） | `ObjectReference → TMultiPylonSet` | 489/489 | **挂架集合**。`TMultiPylonSet` 3 字段：`DefaultPylonSet` / `PodPylonSet` / `BombPylonSet` → `TDepictionPylonSet`（`Pylons[]`→挂架 `TDepictionTemplate`，`IsPod`）。全库只有 **7** 个对象：`59051×425`、`60237×43`、`74573×7`、`75382×7`、`74587×4`、`75686×2`、`76124×1`。同一对象还被 generator.Pylons 引用（382 条）；入边合计 871。A-10/Kub `#59051`；AH-64 `#74573`；BMP1P/Udaloy II `#60237`。 | **7 个全是共享对象，改前克隆**（`#59051` 被 425 个 conn + 363 个 gen 用）。克隆 `TMultiPylonSet` + 要改的 `TDepictionPylonSet`/挂架模板，并把 `conn.PylonSet` 与 `generator.Pylons` 一起改（原版 389/389 同对象）。`#60237` 的 Default 反而是 `IsPod=True` 的 `#81992`，别按字段名直觉“修正”。 |
| **`WeaponInfos`**（821） | `List<ObjectReference → TMissileCarriageWeaponInfo>` | 489/489（全非空） | **可见武器组列表**。489 个列表共 **711** 条边 → 711 个互异 info，每个 info 入度恰 1；无空表、无重复、无共享。长度分布 **1:284、2:194、3:7、4:3、6:1**。205 个多 info conn 的 `WeaponIndex` 全非降序。A-10 → `[#77150]`（W2/M2/C6）；AH-64 → `[#74775 (W2/M2/M1/C38), #74776 (W3/M2/C8)]`；Kub → `[#59050]`（W1/M1/C3）。 | 加/减组要**克隆 `TMissileCarriageWeaponInfo`** 再接回（不要共用）；`WeaponIndex`=宿主炮塔 `TagIndex`（不是数组下标）；`Count`=该炮 `Salves[SalvoStockIndex]×NbTirParSalves`；同炮塔两类弹用两条 info + `MissileType` 区分。同时同步 `generator.Missiles`（非 MountingType=1 要 MissileIndex=1..Count）。空表/重复/乱序未测（CC-T4/CC-T6）。 |

**声明口径**：本类只声明这 3 个属性（类 id 144；prop_id 820/821/822；声明顺序 `MeshDescriptor, WeaponInfos, PylonSet`）。489 个对象存储顺序全是 `MeshDescriptor, WeaponInfos, PylonSet`，全部恰 3 个属性、无缺填、无额外字段、无 `ClassNameForDebug`。`schema_reference` 的 used/total（489/489 × 3）与此一致；但它对 `MeshDescriptor` 的中文直译“导弹网格”不准确（见 §2.2）。

## 2. 全库画像（本轮回库重算）

### 2.1 基本统计

| 项目 | 数值 |
|---|---:|
| `TMissileCarriageConnoisseur` 实例 | **489** |
| 对象 id | 47367–113373（除 **#113373** 外全部 47367–58905；#113373 是 `Unit_Mirage_IIIE2Z_SA #113417` 的正常 conn） |
| 声明属性 | 3（prop_id 820/821/822） |
| 三个字段全填 / 无额外字段 | 489/489 |
| TOPO 顶层成员 | **489/489** |
| 入边总数 | **871**（module 489 + generator 382） |
| 出边总数（直接 ObjectRef / List 元素） | 489 + 489 + 711 = 1689 |
| host 单位 | 489 个，1:1，每单位 1 条 `Modules["MissileCarriage"]` |
| Factory 分布 | 7 空军 261、13 支援 69、11 直升机 64、12 海军 45、8 车辆 30、10 侦察 19、9 坦克 1 |
| 有 generator 的宿主 | 389（去重 382 个 generator）；100 个没有 |

### 2.2 `MeshDescriptor`：宿主 high / wreckedhigh 高模（不是导弹网格）

- 489 条 `MeshDescriptor` 边 → **489 个互异** `TResourceMultiMaterialMesh` 对象（conn 之间 1:1，没有两个 conn 共享同一个 mesh 对象）。
- 这 489 个目标对象在全库的入边共 **1,597** 条：`TDepictionDescriptor.MeshDescriptor` **978**（`high` 489 + `wreckedhigh` 489）、本类 **489**、`TTurretSkeletonModuleDescriptor.MeshDescriptor` **130**；没有其它来源。入度分布 **3→359、4→130**。
- **489/489** 与宿主主 `TDepictionTemplate.DepictionAlternatives` 里 `SelectorId='high'`（第 0 项）的 `MeshDescriptor` 是同一个对象（对象 id 相等，不只是同路径）；同样 **489/489** 等于 `'wreckedhigh'` 的 `MeshDescriptor`。
- `FileName` 去重后 **437** 条（489 个对象、47 组同路径、覆盖 99 个 conn、最大 4 个 conn 共用同一路径）：例如 `2K12_Kub`（#18634）与 `NK_Kub`（#19554），`M727_Hawk` 系列 3 个单位。**不要用 FileName 判断对象身份**。
- `UsefulnessMask` 6 种：`262145`×342、`262146`×101、`131073`×28、`131074`×13、`2097153`×4、`2097154`×1。
- 样本：A-10 `#77149` → `GameData:/Assets/3D/Units/US/Avions/A10_Thunderbolt_II/A10_Thunderbolt_II.Ase2NdfBin`（mask 262145）；AH-64 `#74774` → `…/US/Helicos/AH-64A_Apache/AH-64A_Apache.Ase2NdfBin`（262145）；2K12 Kub `#34448` → `…/POL/2K12_Kub/2K12_Kub.Ase2NdfBin`（131074）；BMP1P `#35228` → `…/URSS/BMP-1P/BMP-1P.Ase2NdfBin`（262146）；Udaloy II `#43686` → `…/URSS/Bateaux/Udaloy_II/Udaloy_II.Ase2NdfBin`（262146）。
- **真正的导弹弹体网格**在 `TMissileCarriageSubDepictionMissileInfo.Depiction → TDepictionTemplate → TDepictionDescriptor.MeshDescriptor`（例如 A-10 的 `#109740` = `AGM_65_Maverick.Ase2NdfBin`），不是本字段。

### 2.3 `PylonSet`：7 个共享 `TMultiPylonSet`

| TMultiPylonSet | conn 数 | generator 入边 | DefaultPylonSet | PodPylonSet（模板数） | BombPylonSet | 代表宿主 |
|---:|---:|---:|---|---|---|---|
| **#59051** | **425** | 363 | #81223（7 个） | #81224（8 个，IsPod=True） | #81223 | A-10、2K12 Kub、Mirage IIIE2Z SA、大量防空/车辆/舰船 |
| **#60237** | **43** | **0** | #81992（1 个，**IsPod=True**） | #81223 | #81223 | BMP1P、Udaloy II、Bradley、Stormer、LAV-AT 等车辆/舰船 |
| **#74573** | 7 | 7 | #81223 | #89863（1 个，IsPod=True） | #81223 | AH-64 家族、A129 Mangusta CBT、Peten、Rooivalk |
| **#75382** | 7 | 6 | #81223 | #90332（1 个） | #81223 | Mi-8 家族（Mi-8TVK、HT40 等） |
| **#74587** | 4 | 3 | #81223 | #89869（2 个） | #81223 | A129 Mangusta ITA、Tigre UHT/HAD/HAP |
| **#75686** | 2 | 2 | #81223 | #90509（1 个） | #81223 | MD500 Scout、OH6D |
| **#76124** | 1 | 1 | #81223 | #90749（1 个） | #81223 | Mi-4AV |

- 合计 489 个 conn 分派；generator 入边 382（363+0+7+6+3+2+1 = 382）。
- 每个 `TMultiPylonSet` 的 3 个字段全部 → `TDepictionPylonSet`（全库 **8** 个，7 个 `IsPod=True`，只有 `#81223` 没写 IsPod；`Pylons` 列表长度 7 / 8 / 1 / 2）。**7 个 `TMultiPylonSet` 与 8 个 `TDepictionPylonSet` 全部在 TOPO**。
- `#60237` 的 `DefaultPylonSet=#81992`（单挂架、IsPod=True）而 Pod/Bomb 都是 `#81223`——字段名与直觉相反，是原版数据，不要“修正”。
- **挂架子集按什么字段选用未实机**：推测与 `MountingType` 相关（1 火箭巢 / 2 炸弹 / 缺省），但 Steam 与 TK3600 对 2 的解释相冲突（见 §9）。本档只确认数值与共享关系。

### 2.4 `WeaponInfos`：711 条可见武器组

| 列表长度 | conn 数 | 说明 |
|---:|---:|---|
| 1 | 284 | 单组（A-10、Kub、BMP1P…） |
| 2 | 194 | AH-64 等 |
| 3 | 7 | |
| 4 | 3 | |
| 6 | 1 | `Unit_Udaloy_II #20293` → conn `#55594`（W2 M2 C8、W3 M2 C8、W4 M1 C64、W5 M1 C64、W6 M1 C32、W7 M1 C32） |
| **合计** | **489** | **711 条边 → 711 个互异 info；入度全 1** |

- 205 个多 info conn 的 `WeaponIndex` **全部非降序**。常见序列：`(2,3)`×187、`(2,3,4)`×5、`(1,2)`×3、`(2,3,4,5)`×2、`(3,4)`×2、`(1,2,3)`×2，其余 4 例；`(1,1)`×1 与 `(3,3)`×1 是唯一的同 W 并列。
- 同 `WeaponIndex` 的两对：`Unit_Stormer_HMV_UK #19887`（conn `#53521`）：`#70420` W1/MissileType1、`#70421` W1/MissileType2；`Unit_Oliver_Hazard_Perry #20275`（conn `#55439`）：`#74159` W3/M2、`#74160` W3/M1。→ **组键是 `(宿主, WeaponIndex, MissileType)`**，不能只按 `WeaponIndex` 去重。
- 711 条 info 的汇总（值域/分布）：`WeaponIndex` 2:336、3:228、1:128、4:11、5:5、6:2、7:1（= 宿主炮塔 `TagIndex`，711/711）；`MissileType` 1:332 / 2:379；`Count` 1–128 共 31 个值；`MountingType` 省略 537 / 1:81 / 2:93（只与 MissileType=2 同现）。详表见 `TMissileCarriageWeaponInfo` 深档。
- 无空列表、无重复项、无跨 conn 共享（原版 0 例）。`WeaponInfos` 是内联 List，不存在"共享 List 对象"的问题。

### 2.5 宿主、Factory 与 generator 覆盖

| Factory | 页签 | 宿主数 | 其中有 generator |
|---:|---|---:|---:|
| 7 | 空军 | 261 | 260 |
| 13 | 支援 | 69 | 42 |
| 11 | 直升机 | 64 | 52 |
| 12 | 海军 | 45 | 23 |
| 8 | 车辆 | 30 | 3 |
| 10 | 侦察 | 19 | 8 |
| 9 | 坦克 | 1 | 1 |
| **合计** | | **489** | **389** |

- 489/489 宿主另有 `WeaponManager`。无 generator 的 100 个：支援 27、车辆 27、海军 22、直升机 12、侦察 11、空军 1。
- 389 个宿主主 `TDepictionTemplate.SubDepictionGenerators[0]` 各恰 1 个 generator（去重 **382** 个）。346 个 generator 有 `Missiles`（共 **1,824** 条 MissileInfo），36 个为空（全是 MountingType=1 火箭巢组）。
- 7 个 HAWK 家族宿主共享 generator `#63625`（见 §3.4 与 §7）。

### 2.6 TOPO（本档新发现，克隆时最易漏）

`n.top_objects`（NDF `TOPO` 段，全库 **30,258** 个 id）：

| 类 | 在 TOPO / 总数 |
|---|---:|
| **`TMissileCarriageConnoisseur`** | **489 / 489** |
| `TMultiPylonSet` | 7 / 7 |
| `TDepictionPylonSet` | 8 / 8 |
| `TResourceMultiMaterialMesh` | 6,277 / 10,871 |
| `TMissileCarriageModuleDescriptor` | **0 / 489** |
| `TMissileCarriageWeaponInfo` | **0 / 711** |
| `TMissileCarriageSubDepictionGenerator` | **0 / 382** |
| `TMissileCarriageSubDepictionMissileInfo` | **0 / 1,824** |
| `TDepictionTemplate` | 0 / 5,175 |
| `TModuleSelector` | 5 / 10,918 |

- 也就是说：**conn 是顶层对象，而它的 module、info、generator、逐枚 info 都不是**。这不是“所有外观类都顶层”的规则（`TDepictionTemplate` 为 0）。
- rd_mod 2026-12-08 日志 L106：原版 `TMissileCarriageConnoisseur` **#57425**（`Unit_F16C_Block_50_52_US #20635` 的 conn）为顶层对象，J-20 的克隆 **#127430** 未登记；补齐后**只有 TOPO 改变**。L112/L132 记录该 TOPO-only 候选没有解决当时报告的“场景残留”，后来确诊根因是编队数量；但这不否定 TOPO 差异本身——运行期影响待 CC-T1。
- `core/ndf_build.clone_object` / `deep_clone.clone_unit_deep` 会把克隆对象 append 进 TOPO；**手写字节 patch 若只复制 OBJE/CHNK 不扩 TOPO，就会重现 #127430 的状态**。

## 3. 引用关系

### 3.1 入边：全库只有 2 个类、2 个字段

全库 126,019 个对象递归扫描（含 List/Map/MapList 与 map 键）→ 指向本类的边 **871** 条：

| 来源类.字段 | 边数 | 不同源 | 说明 |
|---|---:|---:|---|
| `TMissileCarriageModuleDescriptor.Connoisseur` | **489** | 489 | 1:1；每个 module 1 条；489 个目标互异 |
| `TMissileCarriageSubDepictionGenerator.MissileCarriageConnoisseur` | **382** | 382 | 382 个 generator；无重复；389 个宿主里有 7 个共享 `#63625` |
| 其它类 / 字段 | **0** | — | 无 filter.Descriptor、无直挂、无其它 |

- **入度分布：2→382，1→107，0→0**。107 个“仅 module” = 100 个无 generator 宿主 + 7 个 HAWK 家族 conn（`49810 / 51416 / 51421 / 51431 / 51446 / 53340 / 53345`）；`#51436`（`Unit_M727_I_Hawk #19465`）是共享 generator 指向的 conn，入度 2。
- **间接宿主链（非直接引用）**：`TUniteAuSolDescriptor.Modules["MissileCarriage"]` → `TModuleSelector`（489）→ `Default` → `TMissileCarriageModuleDescriptor`（489）→ `Connoisseur` → 本类；489 个不同单位、每单位恰 1 条。SELECTOR 的 `Selection` 都是共享 filter `#34410`（Condition `#47305` = OR(ParamId11=1,2)）； **#34410 被 3,741 个 selector 共用，不要原地改**。
- gen 的宿主侧：389 个宿主主模板各恰 1 个 `SubDepictionGenerators` 项（去重 382 个 generator）；`gen.Pylons == conn.PylonSet` **389/389（宿主口径） / 382/382（对象口径）**；`gen.MissileCarriageConnoisseur == 自己 conn` **382/389**（7 个 HAWK 例外，§3.4）。
- **TOPO**：见 §2.6（489/489）。

### 3.2 出边：3 个字段 → 3 类目标

| 字段 | 目标类 | 边数 | 去重目标 | 说明 |
|---|---|---:|---:|---|
| `MeshDescriptor` | `TResourceMultiMaterialMesh` | 489 | 489 | 无两个 conn 共享；见 §2.2 |
| `PylonSet` | `TMultiPylonSet` | 489 | **7** | 59051×425、60237×43、74573×7、75382×7、74587×4、75686×2、76124×1 |
| `WeaponInfos[]` | `TMissileCarriageWeaponInfo` | **711** | 711 | 每个 info 恰 1 入边、0 出边 |

- 1 跳之后：`TResourceMultiMaterialMesh` 是叶子（`FileName` 是 TableStringFile 字符串、`UsefulnessMask` 是 UInt32，不再有对象引用）；`TMultiPylonSet` → `TDepictionPylonSet` → `Pylons[]` → `TDepictionTemplate`（挂架模板）→ 网格；`WeaponInfo` 无 ObjectReference 出边。
- 全库没有从本类到 `TWeaponManagerModuleDescriptor` / 炮塔 / `TMountedWeaponDescriptor` / `TAmmunition` 的边（直接或间接）。

### 3.3 共享清单（改前必须克隆）

| 对象 | 数量 | 复用证据 | 备注 |
|---|---:|---|---|
| `TMissileCarriageConnoisseur` | 489 | 各自只被 1 个 module + 0/1 个 generator 引；conn 之间不共享 | 克隆它本身安全，但要管 TOPO |
| `TResourceMultiMaterialMesh`（conn 用的 489 个） | 489 个对象 / 437 条 FileName | 每个都被 high、wreckedhigh（+130 个 TTurretSkeleton）共享 | 不能按 conn 独占；换模型四处同步 |
| `TMultiPylonSet` | **7** | #59051×425 conn + 363 gen；#60237×43 conn | 7/7 在 TOPO |
| `TDepictionPylonSet` | **8** | 被 7 个 TMultiPylonSet 引用；#81223 是 6 套的 Default/Bomb | 8/8 在 TOPO |
| `TModuleSelectorFilter #34410` + conditions `#47305/#47302/#47303` | 1 套 | 3,741 个 selector 共用（WeaponManager 2,008、MissileCarriage 489、…） | 不要动 |
| `TMissileCarriageSubDepictionGenerator #63625` | 1 | 8 个 HAWK 家族宿主共享；只指 `#51436` | 克隆整条再改 |
| `TDepictionMissileSelector` | 55（54 用） | 1,824 条 MissileInfo 共用（如 `#105065` 253 次） | 不在本类，但改逐枚外观要查 |
| `TDepictionPylonSelector` | 1（#102871） | 全局共享 | 不要动 |
| module / conn / WeaponInfo / MissileInfo / 弹体 Depiction 模板 | 489 / 489 / 711 / 1,824 / 1,824 | 各自 1:1（WeaponInfo 入度 1、MissileInfo 1:1） | 克隆可放心在这些上做 |

### 3.4 HAWK 家族的共享 generator（上游例外）

`TDepictionTemplate.SubDepictionGenerators` 里有 8 个模板引用同一个 `TMissileCarriageSubDepictionGenerator #63625`；它的 `MissileCarriageConnoisseur` 固定指 **#51436**（`Unit_M727_I_Hawk #19465` 的 conn），但另 7 家的 conn 不是 #51436：

| 单位 | unit # | 自己的 conn # | gen #63625 指向 |
|---|---:|---:|---:|
| Unit_I_Hawk_III_ITA | 19128 | 49810 | 51436 |
| Unit_M727_Hawk_P3_US | 19461 | 51416 | 51436 |
| Unit_M727_Hawk_PIP1_NL | 19462 | 51421 | 51436 |
| Unit_M727_Hawk_PIP_ROK | 19464 | 51431 | 51436 |
| Unit_M727_I_Hawk | 19465 | 51436 | 51436（一致） |
| Unit_M727_I_Hawk_ROK | 19467 | 51446 | 51436 |
| Unit_Shenav | 19853 | 53340 | 51436 |
| Unit_Shenav_II | 19854 | 53345 | 51436 |

- 8 家的 `WeaponInfos` 都是 `{WeaponIndex=1, MissileType=1, Count=3}`，`PylonSet` 都是 `#59051`，内容等价；共享 generator 的 3 条 MissileInfo（`#84004–#84006`）及模板也被 8 家共用。
- **不要原地改 `#63625`**；不要以为 `gen.MissileCarriageConnoisseur` 永远等于自己 conn 的地址（382/389 才相等）。若只把这 7 家的 gen 指针“修正”而不改内容，有没有运行期效果未测（CC-T5）。

## 4. 典型样本（全值）

| 样本 | unit # | selector # | module # | conn # | MeshDescriptor（#；FileName；mask） | PylonSet # | WeaponInfos #（W / MType / Count / 可选 MountingType） | 主模板 # → generator # |
|---|---:|---:|---:|---:|---|---:|---|---|
| **A-10A THUNDERBOLT II** | 20557 | 32307 | 45204 | **56845** | 77149；…/US/Avions/A10_Thunderbolt_II/A10_Thunderbolt_II.Ase2NdfBin；262145 | 59051 | 77150（2 / 2 / 6） | 56838 → 77138（6 条 Missiles 91307–91312） |
| **AH-64 Apache** | 20315 | 30956 | 43855 | **55743** | 74774；…/US/Helicos/AH-64A_Apache/AH-64A_Apache.Ase2NdfBin；262145 | 74573 | 74775（2 / 2 / 38 / **MountingType 1**）；74776（3 / 2 / 8） | 55739 → 74768（8 条 Missiles 89955–89962，全为 W3） |
| **2K12 Kub** | 18634 | 20898 | 34447 | **47367** | 34448；…/POL/2K12_Kub/2K12_Kub.Ase2NdfBin；131074 | 59051 | 59050（1 / 1 / 3） | 47363 → 59044（3 条 Missiles 81216–81218） |
| **BMP1P**（无 generator 反例） | 18753 | 21726 | 35227 | **47947** | 35228；…/URSS/BMP-1P/BMP-1P.Ase2NdfBin；262146 | **60237** | 60236（1 / 2 / 4） | 47945 → **无 generator** |
| **Udaloy II**（6 组） | 20293 | 30784 | 43685 | **55594** | 43686；…/URSS/Bateaux/Udaloy_II/Udaloy_II.Ase2NdfBin；262146 | 60237 | 74478（2/2/8）、74479（3/2/8）、74480（4/1/64）、74481（5/1/64）、74482（6/1/32）、74483（7/1/32） | 55586 → **无 generator** |
| **Mirage IIIE2Z SA**（id 异常） | 113417 | 113423 | 113431 | **113373** | 113374；…/SA/Avion/Mirage_III_E2Z_SA/Mirage_III_E2Z_SA.Ase2NdfBin；262145 | 59051 | 113375（2/2/4/**MountingType 2**）；113376（3/1/2） | — |

### A-10A THUNDERBOLT II `#20557`（单组 Maverick，链最干净）

- 单位 `#20557` → `Modules["MissileCarriage"]` selector `#32307`（`ControllerName="MissileCarriageController"`, `Selection=[#34410]`）→ `Default` module `#45204` → `Connoisseur` **conn `#56845`**。
- 3 个字段全值：`MeshDescriptor=#77149`（`A10_Thunderbolt_II.Ase2NdfBin`, mask 262145）；`PylonSet=#59051`；`WeaponInfos=[#77150]`，`#77150 = {WeaponIndex:2, MissileType:2, Count:6}`（无 MountingType）。
- 主模板 `#56838` 的 alternatives：high/wreckedhigh 都 → `#77149`；`SubDepictionGenerators[0]=#77138` → `MissileCarriageConnoisseur=#56845`, `Pylons=#59051`, `Missiles` 6 条 `#91307–#91312`（W2 / MissileIndex 1..6）。
- `WeaponInfo` 的验证（前轮深档）：W2 命中炮塔 `#56840`（`tourelle2`，TagIndex 2）；Count 6 = `Salves[2]=3` × 弹药 `#91319.NbTirParSalves=2`。
- 该 mesh 入度 3（conn + high + wreckedhigh；**没有** `TTurretSkeleton` 边）。

### AH-64 Apache `#20315`（火箭巢 + Hellfire 两套）

- conn `#55743`：`MeshDescriptor=#74774`（mask 262145）；`PylonSet=#74573`（Pod `#89863`, 1 个 IsPod=True 模板）；`WeaponInfos=[#74775, #74776]`：
  - `#74775 = {WeaponIndex:2, MissileType:2, MountingType:1, Count:38}`（火箭巢，整组挂架外形；不在 generator.Missiles 中）；
  - `#74776 = {WeaponIndex:3, MissileType:2, Count:8}`（Hellfire）。
- 主模板 `#55739` → generator `#74768`（conn `#55743`, Pylons `#74573`, Missiles 8 条 `#89955–#89962`，W3/MissileIndex 1..8）；**W2 火箭巢组没有逐枚 MissileInfo**（MountingType=1，原版 81/81 条皆如此）。
- 该 mesh 入度 3（无 TTurretSkeleton）。

### 2K12 Kub `#18634`（地面 SAM 的代表）

- conn `#47367`：`MeshDescriptor=#34448`（mask 131074）；`PylonSet=#59051`；`WeaponInfos=[#59050]`（W1 / MissileType1 / Count3）。
- 主模板 `#47363` → generator `#59044` → Missiles `#81216–#81218`（W1/MissileIndex 1..3）。
- 与 A-10 共用 `#59051` 与同一 mesh 族（`#34448` 入度 4，含炮塔骨架）；Count 3 = `Salves[0]=1 × NbTir 3`。

### BMP1P `#18753`（无 generator 的反例）

- conn `#47947`：`MeshDescriptor=#35228`（mask 262146）；`PylonSet=#60237`（`DefaultPylonSet=#81992` 单挂架 IsPod=True）；`WeaponInfos=[#60236]`（W1/M2/C4）。
- 主模板 `#47945` 没有 `SubDepictionGenerators`（100 个无 generator 宿主之一）；本 conn 仅被 module 入边（入度 1）。只靠 conn + PylonSet 显示什么、如何显示，未实机。
- 有 `TTurretSkeletonModuleDescriptor` 与它共用 `#35228`（入度 4）。

### Udaloy II `#20293`（info 最多：6 条；id 仍 2 字段 module）

- conn `#55594`：Mesh `#43686`（mask 262146）；Pylon `#60237`；`WeaponInfos=[#74478..#74483]`（W2/W3 M2 C8；W4/W5 M1 C64；W6/W7 M1 C32）。
- 主模板 `#55586` 无 generator（海军 22 个无 gen 之一）；6-info 的 `WeaponIndex` 跨 W2–W7。注意 711 条中 W4–W7 的 19 条 info 全部落在无 generator 的宿主上（详见 MissileInfo 深档）。其 mesh `#43686` 入度 4（另有 `TTurretSkeletonModuleDescriptor` 边）。

### Mirage IIIE2Z SA `#113417`（id 异常但字段正常）

- conn **#113373**（全库唯一 > 100000 的 conn）：Mesh `#113374`（`…/SA/Avion/Mirage_III_E2Z_SA/Mirage_III_E2Z_SA.Ase2NdfBin`, mask 262145）；Pylon `#59051`；`WeaponInfos=[#113375 (W2/M2/MountingType2/C4), #113376 (W3/M1/C2)]`。→ 原版后期追加的对象，结构与普通 conn 无异。

## 5. 与相邻类的关系核对

- **`TMissileCarriageModuleDescriptor`（489）**：2 字段 `ControllerName`（489/489 = `"MissileCarriageController"`）与 `Connoisseur`（489 → 本类 1:1）。`Modules["MissileCarriage"]` → `TModuleSelector`（489 个，**不是直挂**）→ `Default` → module。selector 的 `Selection` 都 1 项→共享 filter `#34410`；`ControllerName` 与 module 同名；`Selection` 不要改。详见 `TMissileCarriageModuleDescriptor` 深档。
- **`TMissileCarriageWeaponInfo`（711）**：4 个标量字段（`WeaponIndex`/`MissileType`/`Count`/可选 `MountingType`），0 出边；入边只来自本类 `WeaponInfos[]`（711 条，入度全 1）。`WeaponIndex`=宿主炮塔 `TagIndex`（711/711），`Count`=`Salves[SalvoStockIndex]×NbTirParSalves`（711/711）。EXP-02 只动 `Count`：6→5 模型少一枚、面板 x6 不变；6→2 预览崩。详见 `TMissileCarriageWeaponInfo` 深档。
- **`TMissileCarriageSubDepictionGenerator`（382）**：3 字段 `MissileCarriageConnoisseur`（→本类）/`Pylons`（→`TMultiPylonSet`）/`Missiles[]`（→`TMissileCarriageSubDepictionMissileInfo`）。被 389 个宿主主 `TDepictionTemplate.SubDepictionGenerators` 各 1 项引用（去重 382 个）；346 个有 Missiles（1,824 条），36 个空；`gen.Pylons == conn.PylonSet` 389/389；`gen.conn == own conn` 382/389（7 HAWK）。本类 `PylonSet` 与它共享同一批 7 个 `TMultiPylonSet`。
- **`TMissileCarriageSubDepictionMissileInfo`（1,824）**：逐枚 `WeaponIndex`/`MissileIndex`/`Depiction`；每个 `(generator, WeaponIndex)` 组精确 1..Count（非 Mt1 的 504/504 组）；`Depiction → TDepictionTemplate → TDepictionMissileSelector.PhysicalProperty = "tourelle{W}_missile_{M}"`（1,824/1,824）。与 `WeaponInfo` 仅软对齐（无对象引用）。
- **`TResourceMultiMaterialMesh`（10,871）**：本类 `MeshDescriptor` 的 489 个目标（489 个互异；等 high/wreckedhigh；130 个等 TTurretSkeleton）。`FileName` 是路径、`UsefulnessMask` 是 UInt32；是叶子，无对象出边。
- **`TMultiPylonSet`（7）/`TDepictionPylonSet`（8）**：全部 TOPO。`TMultiPylonSet` 3 个 → `TDepictionPylonSet`（`Pylons[]`→挂架 `TDepictionTemplate`，`IsPod`）。`#81223`（7 个模板，无 IsPod）是 6 套的 Default/Bomb，`#81992`（1 个，IsPod=True）是 `#60237` 的 Default。
- **RTTI / 分类器旁证**：`re_rtti.txt` 有 `TMissileCarriageConnoisseur`（L8587）、`TMissileCarriageConnoisseurHandler` 单例（L8588–8589）、`TMissileCarriageWeaponInfo`（L8586）、`refptr<VTPylonSet>`（L8550–8553）、`evector<refptr<const TMissileCarriageWeaponInfo>>`（L8554–8559、L8603）。WRG-Patcher `RenderRules.h` L232–233 把 `conn.MeshDescriptor` / `conn.PylonSet` 列入 render 路由；`GraphEquivalence.h` L486–548 的 `Carriage()` 要求 conn 恰 3 个属性、逐个比较 `MeshDescriptor`/`PylonSet`/`WeaponInfos` → 该链整体按渲染等价处理。

## 6. 拼装怎么用（推荐步骤）

1. **选模板**：不要从 T-34 找（没有）。A-10 `#20557`（单组 Maverick、有 generator）；AH-64 `#20315`（火箭巢 + Hellfire、Pod 挂架）；2K12 Kub `#18634`（地面 SAM、有 generator）；BMP1P `#18753`（无 generator 的反例）；Udaloy II `#20293`（6 组、无 generator）。
2. **克隆链**：克隆 `TModuleSelector`（保留 `Selection` 的共享 `#34410`，不要改）→ `TMissileCarriageModuleDescriptor`（`ControllerName` 保留）→ `TMissileCarriageConnoisseur` → 每条 `TMissileCarriageWeaponInfo`。把克隆 module 的 `Connoisseur` 指新 conn，克隆 conn 的 `WeaponInfos[]` 指新 info。**克隆用 `core.ndf_build.clone_object` 或 `deep_clone.clone_unit_deep`（会自动把新 id 加 TOPO）；自写 patch 要自己把新 conn 加进 TOPO**。
3. **设 `MeshDescriptor`**：新宿主应让它 = 新单位主 `TDepictionTemplate` 的 `high`（和 `wreckedhigh`）的 `MeshDescriptor` **同一对象**（不是同路径）。不换模型就沿用供体的；换模型时克隆 `TResourceMultiMaterialMesh`，让 `high`、`wreckedhigh`、`conn` 三处都指新对象（若该单位有 `TTurretSkeletonModuleDescriptor` 也一起，见其深档）。
4. **设 `PylonSet`**：先沿用供体。需要改挂架时克隆 `TMultiPylonSet`（+ 相关 `TDepictionPylonSet` / 挂架 `TDepictionTemplate`），然后**同时**把 `conn.PylonSet` 和 `generator.Pylons` 指到克隆（原版 389/389 同对象）。
5. **定 `WeaponInfos`**：每条 info 克隆后填：`WeaponIndex` = 宿主 `WeaponManager.TurretDescriptorList` 中目标炮塔的 **`TagIndex`**（不是数组下标）；`MissileType` 1=A2A / 2=A2G；`Count` = 该炮挂载 `Salves[SalvoStockIndex（缺省 0）] × TAmmunition.NbTirParSalves`；`MountingType`：普通制导导弹省略，火箭巢=1、炸弹=2（有争议，见 §9）。列表按 `WeaponIndex` 非降序；同一 `WeaponIndex` 两类弹要两条 info，靠 `MissileType` 区分。
6. **同步宿主外观**：主 `TDepictionTemplate.SubDepictionGenerators[0]` → `TMissileCarriageSubDepictionGenerator`：`MissileCarriageConnoisseur` 回指新 conn、`Pylons` 指向同一 `PylonSet`、`Missiles[]` 按同 `WeaponIndex` 的 `MissileIndex=1..Count` 重建（非 `MountingType=1` 组；原版 504/504 严格如此，`MountingType=1` 71/81 条有 gen 的也不在 Missiles 中）。每条 MissileInfo 的 `Depiction` 指向 `TDepictionTemplate` → `TDepictionMissileSelector.PhysicalProperty = "tourelle{W}_missile_{M}"`（自建骨架要对应）。100 个宿主没有 generator、36 个 gen 的 Missiles 为空——是原版现状，别自动补齐。
7. **避坑**：不要动共享对象（7 个 PylonSet、8 个 TDepictionPylonSet、#34410/条件、54 个在用的 TDepictionMissileSelector、#63625、#102871）；不要动 `#63625`，克隆 HAWK 时整条复制；不要以为 7 家 gen 指 #51436 是坏档。
8. **验收清单**：① 新 conn 恰 3 个字段（`MeshDescriptor, WeaponInfos, PylonSet`）全填；② `conn.MeshDescriptor` == 宿主 high == wreckedhigh（+TTurretSkeleton 若有）；③ `conn.PylonSet` == `generator.Pylons`；④ `WeaponInfos` 非空、每条 info 仅被本 conn 引用 1 次、按 W 非降序；⑤ 每个 `WeaponIndex` ∈ 宿主炮塔 `TagIndex` 集；⑥ `Count` == `Salves[stock]×NbTirParSalves`；⑦ 每个非 M1 组在 `generator.Missiles` 中的 `MissileIndex` 连续 1..Count；⑧ 新 conn 在 TOPO；⑨ 没动共享；⑩ 先进兵工廠预览（EXP-02 提示 Count 改小会崩）。

## 7. 坑（按踩中概率排序）

1. **TOPO 漏登记**：489/489 个 conn 都是 TOPO 顶层对象（module/WeaponInfo/generator/MissileInfo 都不是）。`core.ndf_build.clone_object` / `deep_clone.clone_unit_deep` 会自动 append 新 id 到 TOPO；手写 patch 若只克隆对象/CHNK 不加 TOPO，就会像 rd_mod J-20 的克隆 #127430 一样（原版 #57425 在 TOPO）。注意 rd_mod 的 TOPO-only 候选最终没有解决当时症状（后证实是编队数量），所以"漏 TOPO 会怎样"仍需 CC-T1；但**保持与原版一致的注册状态**是明确的。
2. **把 `MeshDescriptor` 当导弹网格**：它是宿主 high/wreckedhigh 的高模（A-10 `#77149`），不是 Maverick 弹体（`#109740` 在 MissileInfo 层）。`schema_reference` 的中文直译“导弹网格”是错的；改错这里会改整个单位外观或出问题。
3. **只改一处 mesh 引用**：原版 489/489 high == wreckedhigh == conn（同一对象），130 个还 == TTurretSkeleton。换模型要克隆 mesh 并同步 `high`、`wreckedhigh`、`conn`（+TTurretSkeleton 第四处）。不要就地改共享 `TResourceMultiMaterialMesh.FileName`（同一 mesh 还被外观、炮塔骨架用）；注意 437 条不同路径对应 489 个对象（47 组同路径、99 个 conn，最大 4 个共用路径），**对象身份 ≠ FileName**。
4. **原地改 PylonSet**：只有 7 个 `TMultiPylonSet`（`#59051` 425 个 conn + 363 个 gen = 788 条入边；`#60237` 43 个 conn）和 8 个 `TDepictionPylonSet`（`#81223` 6 套 Default/Bomb 共用）。改前克隆 `TMultiPylonSet` + `TDepictionPylonSet` + 挂架模板，并同步 `conn.PylonSet` 与 `generator.Pylons`（原版 389/389 同对象）。
5. **以为 conn 是武器数值**：它没有到 WeaponManager/炮塔/弹药的边；489 个宿主全部另有 `WeaponManager`；EXP-02 只改 info.Count 6→5 时面板仍 x6、模型少一枚 Maverick。删/停用整条链后是否仍能开火（E11/MC-T1）**未实机**。
6. **把 1:1 理解成只有 module 入边**：还有 382 条 generator 回指 → 入度 2:382、1:107。107 = 100 个无 generator 宿主 + 7 个 HAWK 家族 conn（它们共享 #63625，而 #63625 只指 #51436）。不要因为 gen 回指不是本 conn 就判定坏档；反之也不要以为每个 conn 都有 gen 边。
7. **共享/重复 WeaponInfo**：711 个 info 全库互异、每个入度 1，没有共享；加组要克隆。原版列表 1:284、2:194、3:7、4:3、6:1，**无空表、无重复**；205/205 多 info conn 非降序（同 W 只有 Stormer/OHP 两对）。空表/重复/反序的后果未测（CC-T4/CC-T6）。
8. **WeaponIndex 当数组下标**：它是宿主炮塔 `TagIndex`（A-10 的 W2 ↔ 炮塔 #56840 / `tourelle2` / `TagIndex=2`，列表下标是 1）；`Count` 是 `Salves[SalvoStockIndex]×NbTirParSalves` 的镜像（711/711）。照抄 conn 换单位却不改 W/Count 会对不上新宿主。
9. **只改 conn 不接 generator**：generator 是同一体的另一条边（回指 conn、Pylons、Missiles）。只改一边会出现生成器读旧 conn/旧 pylons/旧 Missiles。389 个宿主有 gen（去重 382 个）、100 个没有；36 个 gen 的 Missiles 为空（全 MountingType=1）。没有 generator 不等于坏档（BMP1P、Berliet Exocet、Strela10…），别自动补。
10. **HAWK 共享 generator #63625**：8 家（I_Hawk_III_ITA #19128、M727_Hawk_P3_US #19461、M727_Hawk_PIP1_NL #19462、M727_Hawk_PIP_ROK #19464、M727_I_Hawk #19465、M727_I_Hawk_ROK #19467、Shenav #19853、Shenav_II #19854）；它只指 #51436（#19465 的 conn）。8 家内容等价（W1/M1/C3、Pylon #59051），要改先克隆整条（Missiles #84004–84006 + Depiction 模板 + 若改 PP 还要克隆 selector）。
11. **按字段名推断 PylonSet 子集**：6 套的 Default/Bomb 都是 #81223（无 IsPod），Pod 是各自的 IsPod=True 子集；但 `#60237` 的 Default=#81992（1 个、IsPod=True）、Pod/Bomb=#81223。`MountingType` 与 Default/Pod/Bomb 的映射未实机；别把 #60237 的 Default 当异常“修正”。
12. **用 T-34 做模板**：T-34 #19914 的 25 个模块键无 `MissileCarriage`；4 跳可达 150 个对象里 0 个本类。用 A-10 / AH-64 / 2K12 Kub / BMP1P。
13. **按 id 顺序/对象数量推断**：除 #113373（Mirage IIIE2Z SA #113417）外 conn id 全在 47367–58905；#113373 正常。对象 ID 顺序不是语义顺序。空 `WeaponInfos`、shared info、重复项在原版均无样本。

## 8. 实验规格（全部 not_run；由 lead 统一测试通道执行）

| id | 变量 | 做法（摘要） | 预期 / 判读 |
|---|---|---|---|
| **CC-T1** | TOPO 登记 | 复制 A-10 `#20557` 全链。A：克隆 conn 保留在 TOPO；B：只把克隆 conn 从 TOPO 移除（对象与引用不变）。进兵工廠 A-10 预览 + 对局，看加载、6 枚 Maverick、日志/崩溃。 | 原版 489/489 conn 在 TOPO；rd_mod J-20 曾漏登。B 若正常→TOPO 只是导出惯例；B 若缺外观/不加载/报错→克隆 conn 必须登记 TOPO。 |
| **CC-T2** | MeshDescriptor 的权威与同步 | 复制 A-10 全链并克隆 high/wreckedhigh/conn。A：只把 conn.MeshDescriptor → AH-64 `#74774`；B：high、wreckedhigh、conn 都 → `#74774`；C：只 high/wreckedhigh → `#74774`。兵工廠预览+对局。 | 原版 489/489 三处同对象。A 变→conn 字段参与显示；A 不变而 C 变→由 high 决定；B 应整体改 AH-64 模型。失配若有崩溃/报错→更须三处同步。 |
| **CC-T3** | PylonSet 的权威与同步 | 复制 AH-64 `#20315` 全链（conn `#55743`、gen `#74768`）。A：只 conn.PylonSet `#74573→#59051`；B：conn.PylonSet 与 gen.Pylons 都 → `#59051`；C：只 gen.Pylons → `#59051`。预览+日志。 | 389/389 宿主口径同对象。A 变→conn 字段也参与；A 不变 C 变→gen.Pylons 权威；B 正常 #59051 挂架；失配可能缺挂架/carriage generation failure。 |
| **CC-T4** | WeaponInfos 边界 | 复制 A-10 全链（gen 6 条 Missiles 不动）。A：克隆 conn.WeaponInfos=[]；B：列表放两份同一 `#77150`；C：克隆 `#77150` 一份再 append。预览+对局；能开火则看消失与 Salves 扣减。 | 原版无空表、无重复。A 若只少可见弹→纯视觉；A/B 崩溃→硬错误；C 多一组可见弹/面板不变→列表影响组枚举；若全无变化→列表不直接驱动显示。 |
| **CC-T5** | module.conn 还是 gen.conn 被读 | 复制 A-10 全链、克隆 module/conn/gen。A：只 module.Connoisseur → `#55743`（AH-64 conn，只读）；B：只 gen.MissileCarriageConnoisseur → `#55743`。预览：AH-64 conn 是 2 组（W2 M2 C38 M1 + W3 M2 C8）+ Pylon #74573，A-10 1 组。 | 原版 382/389 两边同 conn（7 HAWK 内容等价）。A 变→module 边被读；B 变→gen 边被读；都变→混合/崩溃，说明两边都参与。 |
| **CC-T6** | WeaponInfos 顺序 | 复制 AH-64 全链；只把连接 conn.WeaponInfos 从 `[#74775,#74776]` 反成 `[#74776,#74775]`（字段不动，gen Missiles 不动）。预览并发射 W2/W3。 | 原版 205/205 非降序。若反序无影响→按 WeaponIndex 分组；若错组/错弹→列表顺序有语义，应保持非降序。 |

## 9. 未决问题

1. **TOPO 的意义**：为什么只有 conn 是顶层（489/489）而 module/WeaponInfo/generator/MissileInfo 都 0？是 IA 载荷的导出惯例、加载必需，还是单纯根资源标记？漏登记会不会不加载/无外观？CC-T1 未跑；rd_mod 的 TOPO-only 候选未解决当时的场景残留，不能反推 TOPO 无用。
2. **哪条边是权威**：module.Connoisseur 与 generator.MissileCarriageConnoisseur 在 7 家 HAWK 不一致却内容等价；谁驱动挂架、谁驱动可见组、谁驱动宿主网格？CC-T3/CC-T5 未跑。
3. **conn.MeshDescriptor 为什么存在**：重复一份宿主 high（且等于 wreckedhigh）是渲染/材质/挂点/骨骼 lookup，还是导出镜像？只改它不改 high 会怎样（CC-T2）？
4. **WeaponInfos 是否运行期被读**：它不接炮塔/弹药，W/Count 只是镜像；空表/重复/增删组会怎样（CC-T4）；与 generator.Missiles 的 1..Count 一致性是硬约束还是数据约定。
5. **100 个无 generator 宿主**（支援 27、车辆 27、海军 22、直升机 12、侦察 11、空军 1）是否只靠 conn + PylonSet 显示？36 个 gen 的 Missiles 为空（全 MountingType=1）是否表示火箭巢只走 PodPylonSet？BMP1P、Berliet Exocet、Strela10 的可见导弹如何显示未实机。
6. **PylonSet 子集选择**：Default/Pod/Bomb 由什么字段选？MountingType 1/2/缺省与三套子集的映射（`#60237` 的 Default=IsPod=True 单挂架是反例）；缺省是回 Default 还是引擎自选？MC-T3/MC-T6 未跑。
7. **HAWK #63625**：8 家共享 generator（gen.conn=#51436）是复用还是 bug？若 gen.conn 参与运行期，7 家读别人的 conn 是否无后果（内容等价）？要改一家应克隆哪几层？
8. **info 能否复用**：原版 711 个全入度 1；把同一 info 接给两个 conn 会怎样未测。
9. **TOPO 规则**：7 个 TMultiPylonSet、8 个 TDepictionPylonSet 全在 TOPO；mesh 6277/10871 在 TOPO。TOPO 是否“资源型对象”标记？克隆 conn 时其 mesh/pylon 目标必须保持原 TOPO 状态吗？
10. **#113373 异常**：唯一 id > 100000 的 conn（Mirage IIIE2Z SA #113417）。为何后期追加在末尾、有无行为差异未知。
11. **空/重/乱序/同 W 两条 info** 的后果：原版无样本（除 Stormer/OHP 原版先例）。
12. **UsefulnessMask**：489 个 conn 的 mesh 有 6 种 mask（262145 占 342 等）；本类语境下是否还有 LOD/场景/用途含义、改它影响什么（TResourceMultiMaterialMesh 深档也说不是 LOD 位）。
13. **自建对象无 ClassNameForDebug**：本类 489 个全部没有名字；clone 不写名字是否有影响未实机。

## 10. 证据与来源

- **规模与字段**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）；`TMissileCarriageConnoisseur` 489 个（类 id 144）；prop_id 820 `MeshDescriptor`、821 `WeaponInfos`、822 `PylonSet`；489/489 恰 3 属性、顺序全同、无缺填/无额外字段、无 ClassNameForDebug；id 47367–113373（除 113373 外 47367–58905）。
- **MeshDescriptor**：489 条 → 489 个互异 `TResourceMultiMaterialMesh`；全库对这批目标 1,597 条入边（TDepictionDescriptor 978 = high 489 + wreckedhigh 489；本类 489；TTurretSkeleton 130），入度 3→359、4→130；489/489 == 宿主主模板 high 与 wreckedhigh 的 MeshDescriptor。File 去重 437 条 / 47 组 / 99 个 conn / 最大 4；use mask 262145:342、262146:101、131073:28、131074:13、2097153:4、2097154:1。
- **PylonSet**：489 → 7 个 TMultiPylonSet：59051×425、60237×43、74573×7、75382×7、74587×4、75686×2、76124×1；全库对 7 个目标入边 871 = 本类 489 + gen.Pylons 382；per target 59051:788、60237:43、74573:14、74587:7、75382:13、75686:4、76124:2；7 个 TMultiPylonSet + 8 个 TDepictionPylonSet 全 TOPO。
- **WeaponInfos**：489 个非空列表、711 条边、711 个互异 info、入度全 1；长度 1:284、2:194、3:7、4:3、6:1；无重复；205 个多 info conn 的 W 全非降序；同 W 对 = Stormer #53521（#70420 W1 M1、#70421 W1 M2）与 OHP #55439（#74159 W3 M2、#74160 W3 M1）；6 条 = Udaloy II conn #55594。
- **入边**：全库递归扫描 871 条 = module.Connoisseur 489（489 源）+ generator.MissileCarriageConnoisseur 382（382 源）；入度 2:382、1:107、0:0；无其它类/字段。
- **宿主**：489 个不同 `TUniteAuSolDescriptor`，每单位 1 槽；Factory 7:261、13:69、11:64、12:45、8:30、10:19、9:1；489/489 另有 WeaponManager；389 个宿主主模板带 generator（去重 382），100 个不带。
- **generator**：389 个宿主主模板各恰 1 个 `SubDepictionGenerators` 项；去重 382；346 有 Missiles（1,824 条）、36 空；gen.Pylons == conn.PylonSet 389/389（宿主口径）/382/382（对象口径）；gen.conn == own conn 382/389；7 个 HAWK 例外（conn 49810/51416/51421/51431/51446/53340/53345）共用 #63625 → #51436。
- **TOPO**：30,258 个顶层 id；本类 489/489；module 0/489、WeaponInfo 0/711、generator 0/382、MissileInfo 0/1824、TDepictionTemplate 0/5175、TModuleSelector 5/10,918；TMultiPylonSet 7/7、TDepictionPylonSet 8/8、mesh 6277/10871。rd_mod 2026-12-08 日志 L106（#57425 顶层 / 克隆 #127430 未登记；补齐只改 TOPO）、L112/L132（该候选未解决当时症状，根因是编队数量）。
- **T-34**：#19914 的 25 个模块键无 `MissileCarriage`；4 跳可达 150 个对象中 0 个本类。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L6086–6089（refptr<VTMissileCarriageConnoisseur> traits）、L8546–8559（Type/Mounting 枚举 traits、WeaponInfo evector、refptr<VTPylonSet>）、L8585–8603（TMultiPylonSet、TMissileCarriageWeaponInfo、TMissileCarriageConnoisseur、Handler 单例、module@IA）。
- **WRG-Patcher**：`RenderRules.h` L225–237（SubDepictionGenerators→generator、conn→MeshDescriptor/PylonSet 等 render 路由）；`GraphEquivalence.h` L432–444、L486–548（Carriage/WeaponInfos 渲染等价）。
- **rd_mod**：`development/logs/2026-12-08-model-refinement.md` L27/31/33（复制 conn 并把 MeshDescriptor 改 J-20 高模、整链协作）、L65（J-20 旧脚本直挂 module 的坑）、L106/112/132（TOPO）。
- **旧浅层**：`docs/modules/01-weapons.md` L199–237（复核 489/1:1/711/7/T-34 无成立；本档校正“导弹网格”与“推测”）；`docs/modules/03-visual.md` L137；`docs/modules/00-overview.md` L70。
- **仓库文档**：`docs/UNIT_SCHEMA.md` L297（489 / 3 属性：MeshDescriptor, PylonSet, WeaponInfos）；`docs/UNIT_AUTHORING_GUIDE.md` L201–260（Modules、ApparenceModel 直挂、MissileCarriage 489、共享先克隆）；`docs/NDF_DATA_GRAMMAR.md` L43–79、L231–240、L506–534。
- **前轮深档**：`TMissileCarriageModuleDescriptor`、`TMissileCarriageWeaponInfo`、`TMissileCarriageSubDepictionMissileInfo`、`TResourceMultiMaterialMesh`、`TTurretSkeletonModuleDescriptor`、`TDepictionTemplate`（本档核对一致；TOPO 为本轮新增）。
- **社区**：Steam “help for modding” https://steamcommunity.com/app/251060/discussions/0/558752450924292432/ （web_search 2026-12-21 摘录确认 `Modules > MissileCarriage > TMissileCarriageModuleDescriptor > TMissileCarriageConnoisseur > WeaponInfos > TMissileCarriageWeaponInfo`；本轮直接 web_fetch 超时）；TK3600 wiki 只提 `mounting type 2 = inner`。
- **已查但无针对本层内容**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/{missiles,visuals,weapons,mounts-loadouts}.md` 4 篇读过标题和开头，全文 grep `WeaponInfos|MissileCarriage|PylonSet|MeshDescriptor|Connoisseur` **0 命中**（只覆盖制导飞行/材质/武器数值/挂载通用字段）。仓库内 `docs/modules/01-weapons.md`、`03-visual.md` 有浅层记录（引在上）；`TMultiPylonSet`/`TDepictionPylonSet`/`TMissileCarriageSubDepictionGenerator` 的独立深档本轮尚未见到（若后续交付，以各自档案为准）。
- **EXP-02**：`docs/modules/EXPERIMENT_LOG.md` L37–52（只改 A-10 `#77150.Count` 6→5 → 预览少一枚、面板 x6 不变；6→2 预览崩两次）。未测本类、未开火。

**口径**：本档所有数字以 `data/ndf/everything.ndfbin` 为准，`schema_reference` 只作对照。任何“会/不会影响开火”的判断都分成结构推断（未测）与已实测（仅 EXP-02，且不直接测本类）。未启动游戏、未改 NDF。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets （TK3600 速查：仅 ‘missile stuff mounting type 2 = inner’，未提 Connoisseur；与前轮一致）
