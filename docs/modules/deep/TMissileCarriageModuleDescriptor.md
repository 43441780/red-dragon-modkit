# TMissileCarriageModuleDescriptor · 导弹挂载模块表（深度档案）

> **状态** `needs_test` — 结构/引用/计数=确定；运行期语义=推测（所有实验 not_run）  
> **数据基准**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，Build 131544）。本轮用 `core/ndf_explore.Model` 只读重算；全部数字可复跑。  
> **机器可读版**：[TMissileCarriageModuleDescriptor.json](../../../data/modules/deep/TMissileCarriageModuleDescriptor.json) · 作者 deep-missilecarriage · 2026-12-21

## 0. 结论先行

- **它是什么**：单位 `Modules["MissileCarriage"]` 槽的模块描述符（**489** 个）。**只声明 2 个字段**：`ControllerName`（固定 `"MissileCarriageController"`）与 `Connoisseur`（→ `TMissileCarriageConnoisseur`，489 对 489 个互异对象，1:1）。Connoisseur 下才是模型可见导弹的全部描述：`MeshDescriptor`（宿主高模网格）、`PylonSet`（7 个共享挂架集之一）、`WeaponInfos`（711 条可见导弹组）。
- **它不是什么**：**不是武器数值入口**。本类、Connoisseur、WeaponInfo 都不含伤害/射程/备弹；整条链没有任何边指向 `WeaponManager` / 炮塔 / `TAmmunition`。489 个宿主 **100% 同时另有 `WeaponManager`**；`WeaponIndex`/`Count` 只是镜像玩法侧（见 §4）。RTTI 把运行时类放在 `IA` 名字空间（`TMissileCarriageModule@IA` / `TMissileCarriageModuleDescriptor@IA`），WRG-Patcher 的分类器也把这条链归入 render 子图。
- **已跑的唯一实测（EXP-02）**：只把 A-10 的 `TMissileCarriageWeaponInfo.Count` 6→5，兵工廠模型少一枚 Maverick、面板仍 x6；Count=2 时预览崩溃。**没有开火验证**；停用整条 MissileCarriage 链的 E11 仍未跑。
- **T-34 没有此模块**：`Unit_T34_85M #19914` 的 25 条 Modules 中没有 `MissileCarriage`；模板请用 A-10 `#20557`、AH-64 `#20315`、2K12 Kub `#18634`、BMP1P `#18753` 等。

```text
TUniteAuSolDescriptor.Modules["MissileCarriage"]        （489 个不同单位，每单位 1 条）
  → TModuleSelector #32307 …                              （489 个；controller=MissileCarriageController）
       Selection → TModuleSelectorFilter #34410           （共享；Condition #47305 = OR(ParamId11==1, ==2)）
       Default   → TMissileCarriageModuleDescriptor #45204
                       ControllerName = "MissileCarriageController"
                       Connoisseur    → TMissileCarriageConnoisseur #56845
                          ├ MeshDescriptor → TResourceMultiMaterialMesh #77149   （宿主高模，不是导弹 mesh）
                          ├ PylonSet       → TMultiPylonSet #59051               （7 个共享 pylon set 之一）
                          └ WeaponInfos[]  → TMissileCarriageWeaponInfo #77150   （W2, MissileType2, Count6）

（外观侧的另一条边）
宿主的 TDepictionTemplate #56838 .SubDepictionGenerators[0]
  → TMissileCarriageSubDepictionGenerator #77138
       MissileCarriageConnoisseur → #56845  （与 module.Connoisseur 同一对象）
       Pylons → #59051 （== conn.PylonSet）
       Missiles[] → 6 × TMissileCarriageSubDepictionMissileInfo #91307–#91312
            → TDepictionTemplate #100744–#100749 → TDepictionMissileSelector #105065/…
                 PhysicalProperty = "tourelle2_missile_1" … "tourelle2_missile_6"
```

## 1. 两个声明属性（全表）

| 属性 | 声明类型 | 填充 | 含义 / 典型值 | 改法 |
|---|---|---|---:|---|
| **`ControllerName`** | TableString | 489 / 489 | 控制器分派名；selector 与 module 必须一致。`unit.Modules` 的槽 key 是另一串 `"MissileCarriage"`，不是它。489/489 全为 `"MissileCarriageController"`（对应的 489 个 selector 也同名）。 | 换外观或改弹量**不要动**。若复制 selector 后改了 controller，selector 与 module 要同步；原版没有第二个取值。不要写成 `MissileCarriage` 或 `WeaponManagerController`。 |
| **`Connoisseur`** | ObjectReference → TMissileCarriageConnoisseur | 489 / 489 | 唯一实际载荷；module 与 conn 1:1（489 个目标互异）。conn 还被 382 个 `TMissileCarriageSubDepictionGenerator` 回指。A-10 `#45204→#56845`；AH-64 `#43855→#55743`；Kub `#34447→#47367`；BMP1P `#35227→#47947`。 | 克隆 module 时同时克隆 conn 及其 `WeaponInfos`/`PylonSet`，并同步主外观模板里的 generator。不要把 module.Connoisseur 指到别家 conn（否则与 generator/MeshDescriptor 不一致）。 |

> 本类**只声明这两个属性**（没有 `_ShortDatabaseName`、没有 `InitStage`、没有额外字段；489 个实例全填且只填这两个）。下面 §6 的字段都属于**下一跳的类**，不是本类属性。

## 2. 全库画像

| 类 | 实例 | 说明 |
|---|---:|---|
| **`TMissileCarriageModuleDescriptor`** | **489** | 2 属性，均 489/489 |
| `TMissileCarriageConnoisseur` | 489 | MeshDescriptor / PylonSet / WeaponInfos 各 489/489；489 个互异 |
| `TMissileCarriageWeaponInfo` | 711 | WeaponIndex / MissileType / Count 各 711；MountingType 174；711 个互异 |
| `TMissileCarriageSubDepictionGenerator` | 382 | 被 389 个模板引用；Missiles 346 个有值（36 空） |
| `TMissileCarriageSubDepictionMissileInfo` | 1,824 | 全部 3 字段 100%；指向 1,824 个不同 `TDepictionTemplate` |
| `TMultiPylonSet` | 7 | 共享；含 Default/Pod/Bomb 三套 `TDepictionPylonSet` |
| `TDepictionPylonSet` | 8 | 7 个 `IsPod=True`；`#81223` 是唯一没写 IsPod 的（7 个 `Pylons`） |
| `TDepictionMissileSelector` | 55 | 54 个被引用（`#100743` 未用）；被 1,824 条 missiles 共用 |
| `TDepictionPylonSelector` | 1 | 全库共享 1 个 |
| `TMissileCarriageConnoisseurHandler` | 1 | 单例类（RTTI），0 属性、0 引用边（NDF 里只是存在） |

**489 个宿主的 Factory 分布**（`Factory` 是兵种分区，见 NDF_DATA_GRAMMAR §4.7）：

| Factory | 页签 | 单位数 |
|---:|---|---:|
| 7 | 空军 | 261 |
| 13 | 支援 | 69 |
| 11 | 直升机 | 64 |
| 12 | 海军 | 45 |
| 8 | 车辆 | 30 |
| 10 | 侦察 | 19 |
| 9 | 坦克 | 1 |

合计 489。**不是只有飞机**：地面车辆/侦察/支援（含 SAM、反坦克导弹车）、舰船都可能有。

## 3. 引用链：谁引用它、它引用谁

### 3.1 入边：只有 `TModuleSelector.Default`

- 全对象图指向本类的边 **489 条，全部来自 `TModuleSelector.Default`**。
- 对应 **489 个不同 selector**，全是 `TUniteAuSolDescriptor.Modules` 里的 `"MissileCarriage"` 项；**489 个不同单位**，每个单位恰好 1 条，入度都为 1（selector/module 均不共享）。
- **0 个直挂**（没有单位直接把 module 描述符放进 Modules）；没有 `TModuleSelectorFilter.Descriptor` 指向本类，没有其它类引用。
- 489 个宿主 **全部**也有 `WeaponManager` 槽（489/489）；全库 2,204 个 `TUniteAuSolDescriptor` 中 489 个有本模块。
- selector 细节：489/489 `ControllerName="MissileCarriageController"`；`Selection` 均 **1 项** → 共享 filter `#34410`（无 Descriptor）；其 Condition `#47305` = `OR(#47302 ParamId=11→1, #47303 ParamId=11→2)`；`Default` 全部指回本类。`#34410` 与 2,008 个 WeaponManager selector 等共用（3,741 个 selector），**不要原地改**。
- 0 个单位有大于 1 个 `MissileCarriage` 槽；0 个空 Default。

### 3.2 出边：`Connoisseur` → conn → 三类下游

- `Connoisseur`：489 条 → 489 个互异 `TMissileCarriageConnoisseur`（1:1）。除 module 的 489 条外，conn 还收到 **382 条 `TMissileCarriageSubDepictionGenerator.MissileCarriageConnoisseur`**（见 3.3）。

| 下游字段 | 条数 | 去重 | 实际含义 |
|---|---:|---:|---|
| `MeshDescriptor` | 489 | 489 | **宿主高模网格**；489/489 等于宿主主 `TDepictionTemplate.DepictionAlternatives[0]`（`SelectorId="high"`）的 MeshDescriptor。A-10=#77149（`A10_Thunderbolt_II.Ase2NdfBin`）。 |
| `PylonSet` | 489 | 7 | 挂架集（`TMultiPylonSet`）：`#59051`×425、`#60237`×43、`#74573`×7、`#74587`×4、`#75382`×7、`#75686`×2、`#76124`×1。 |
| `WeaponInfos` | 711 | 711 | 可见导弹组；长度 `1:284, 2:194, 3:7, 4:3, 6:1`；每条恰好被 1 个 conn 引用。 |

**`MeshDescriptor` 口径校正**：`schema_reference` 的中文直译“导弹网格”不准确。数据 489/489 证明它是单位自身的高模网格；真正的导弹弹体网格在 `TMissileCarriageSubDepictionMissileInfo.Depiction → TDepictionTemplate → TDepictionDescriptor.MeshDescriptor`（如 `#109740` = `AGM_65_Maverick.Ase2NdfBin`）。A-10 conn `#56845.MeshDescriptor=#77149`，其 `FileName=GameData:/Assets/3D/Units/US/Avions/A10_Thunderbolt_II/A10_Thunderbolt_II.Ase2NdfBin`。

用户问的“引用链（Connoisseur→WeaponInfo 等）”：全链是
`module → Connoisseur → { MeshDescriptor, PylonSet, WeaponInfos[] → WeaponInfo }`，**到 WeaponInfo 为止没有对象引用出边**；玩法侧是另一条独立的 `WeaponManager → Turret → MountedWeapon → TAmmunition` 链。

### 3.3 外观侧回路：主模板 → generator → 逐枚 MissileInfo

`WeaponInfo` 只是“组”；每枚弹体的显示由单位主外观模板上的 generator 提供：

- **389 / 489** 个单位的主 `TDepictionTemplate.SubDepictionGenerators` 有值，且都恰好 **1 项**；这 389 个模板就是本类 389 个宿主的 `ApparenceModel→Depiction→DepictionTemplate`。它们引用 **382 个不同的 generator**（382 个都至少被引 1 次）。
- **仅 346 / 382** 个 generator 的 `Missiles` 非空；**36 个为空**（这 36 个 generator 所属 unit 的 info 全是 `MountingType=1`，共 41 条）。共 **1,824** 条 `TMissileCarriageSubDepictionMissileInfo`。
- generator 的 `Pylons` 与 conn.`PylonSet` **389/389 是同一对象**；`MissileCarriageConnoisseur` 等于自己 conn 的 **382/389**（另 7 个 HAWK 家族共用 #63625，见 §7）。
- 每个 MissileInfo 的 `Depiction` → `TDepictionTemplate`（1,824 个目标都不同）→ `Selector` → `TDepictionMissileSelector`（被引用 54/55 个；`#100743` 未用）。**1,824/1,824** 的 `PhysicalProperty` 恰为 `tourelle{WeaponIndex}_missile_{MissileIndex}`。该字符串在 NDF 中只出现在这 55 个 selector 上、没有别处定义——应是模型骨架/物理状态名。
- 每张 missile `TDepictionTemplate` 有 2 个 alternatives：`high`（一个网格，如 `#109740` AGM_65_Maverick）与 `none`（无网格）——显隐分支由 selector 决定。
- **有 generator 的 unit 中**：`MountingType` 缺省/省略的 412 条 + `MountingType=2` 的 92 条（=504/504 组）都在 `generator.Missiles` 中找到同 `WeaponIndex` 的 `MissileIndex=1..Count` 条目；**所有 81 条 `MountingType=1` 都不在**（71 条属有 gen 的 unit、10 条属无 gen 的 unit）。无 generator 的 100 个 unit 共 136 条 info 也全无逐枚条目。
  - 因而：`MountingType=1` 的火箭巢（AH-64 W2 等）是“整组挂架外形”，不是逐枚 MissileInfo；推测走 `TMultiPylonSet.PodPylonSet`（`IsPod=True`）。
- generator 覆盖按 Factory：空军 260/261、支援 42/69、直升机 52/64、海军 23/45、车辆 3/30、侦察 8/19、坦克 1/1（合计 389）。**100 个无 generator** 的单位分布 = 空军 1、车辆 27、侦察 11、直升机 12、海军 22、支援 27、坦克 0；例：BMP1P、Berliet Exocet、9K35 Strela10、A129 Mangusta ITA。

### 3.4 共享清单（改前必须克隆）

| 对象 | 数量 | 复用证据 |
|---|---:|---|
| `TModuleSelectorFilter #34410` + condition `#47305/#47302/#47303` | 1 套 | 3,741 个 selector 共用（WeaponManager 2,008、MissileCarriage 489、MouvementHandler 559、GroupeCombat 372…） |
| `TMultiPylonSet` | 7 | `#59051` 被 **425** 个单位用；`#60237` 43 个 |
| `TDepictionPylonSet` | 8 | 7 个 `IsPod=True`；`#81223` 被多数 Default/Bomb 子集共用 |
| `TDepictionMissileSelector` | 55（54 用） | `#105065` 被引用 253 次、`#103499` 195 次、`#105067` 246 次… |
| `TMissileCarriageSubDepictionGenerator #63625` | 1 | 8 个 HAWK 家族 unit 共用（见 §7） |
| module / selector / conn / MeshDescriptor / WeaponInfo / MissileInfo / missile Depiction | 489 / 489 / 489 / 489 / 711 / 1,824 / 1,824 | 各自互异，基本 1:1（可放心在这些上做克隆） |

## 4. 与武器系统的关系（核实）

### 4.1 `WeaponIndex` ↔ 炮塔 `TagIndex`：711/711

对每个宿主读 `WeaponManager.TurretDescriptorList[]` 取各炮塔 `TagIndex`，每条 `WeaponInfo.WeaponIndex` 都在该集合里（**711/711**；值域 1–7：1:128、2:336、3:228、4:11、5:5、6:2、7:1）。是 **`TagIndex`（tourelleN 的 N）**，不是 `TurretDescriptorList` 的 0 基下标。A-10 的 W2 对应 `TTurretUnitDescriptor #56840`、`Tag="tourelle2"`、`TagIndex=2`。

**一个例外型**：`Unit_Stormer_HMV_UK #19887` 的 `#70420/#70421` 同为 `WeaponIndex=1`（MissileType 1/2，Count 16），`Unit_Oliver_Hazard_Perry #20275` 的 `#74159/#74160` 同为 W3（Count 16）。分别对应该炮塔的两个挂载：Starstreak_air / Starstreak_sol、SM-1 / Harpoon。→ **组键要带 MissileType**，不能按 WeaponIndex 去重。

### 4.2 `Count` ↔ 总弹数：711/711

对每条 info，按其 `WeaponIndex` 取同一炮塔的 `MountedWeaponDescriptorList`，用挂载 `SalvoStockIndex`（缺省 0）读 `Salves` 槽 × 弹药 `NbTirParSalves`：

- **711/711** 至少有一个挂载满足 `Count == Salves[stock] × NbTirParSalves`；其中 707 条唯一命中，4 条（Stormer、OHP 各 2 条同炮塔双 info）各命中两个同数挂载。
- 例：A-10 `#77150` Count=6 = `Salves[2]=3` × `#91319.NbTirParSalves=2`；AH-64 `#74775` 38 = `Salves[2]=2` × 19，`#74776` 8 = `Salves[0]=8` × 1；2K12 Kub `#59050` 3 = `Salves[0]=1` × 3。
- 分布：Count 1–128（31 个值）；4:224、2:220、8:53、6:45、3:27、12:27、16:15、64:14、32:10…
- 社区也强调 `Count = Number of weapon`，必须等于 weapon 的总 ammo，否则“won't work”。**它是可见弹体数、不是另一方独立的备弹**：EXP-02 改 Count 6→5 只少模型，面板仍 x6；Count=2 时预览崩（两次复现；原因未定，可能越界/与 generator 6 条失配）。**改总弹数请改 WeaponManager/Salves/挂载，并同步 Count 与 generator.Missiles。**

### 4.3 `MissileType`：1=对空 / 2=对地（社区+数据）

- 711/711 写，值只有 1:332、2:379。RTTI 有 `TPropertyTraits<W4Type@TMissileCarriage>` 枚举类型（无枚举字面量）。
- 社区（Steam help for modding）：`A2A = 1, A2G = 2`。
- 数据旁证：按炮塔挂载展开的**弹药记录**里，MissileType=1 的 **332/334** 具防空射程（PorteeMaximaleHA/TBA>0）；两个例外正是上面共享炮塔的 Starstreak_sol 与 Harpoon 条目。MissileType=2 几乎全是 AGM / ATGM / 反舰 / 火箭巢 / 炸弹（A-10 Maverick、AH-64 Hellfire、Exocet、炸弹…）。
- 若上述语义成立，则同一 `WeaponIndex` 的这两对也能对上：Stormer 的 W1 下 `#70420`(MType1) 应为 Starstreak_air、`#70421`(MType2) 为 Starstreak_sol；OHP 的 W3 下 `#74160`(MType1) 应为 SM-1、`#74159`(MType2) 为 Harpoon。注意 NDF 里同炮塔的多枚弹与多条 info 只有数量相等、没有直接引用可绑定，以上是**按语义的推断**。

### 4.4 `MountingType`：仅 174/711，且只在 MissileType=2 上

| MountingType | 条数 | 数据关联 |
|---:|---:|---|
| 未写 | 537 | 大多数制导导弹/炸弹组 |
| 1 | 81 | **全部**是火箭巢组（无 `MissileDescriptor` 的火箭弹；全是 `TTurretUnitDescriptor` 的载具，如 AH-64 W2） |
| 2 | 93 | **全部**是 `TTurretBombardierDescriptor` 的炸弹组（`ProjectileType=4`；A37B 等） |

- (MissileType,MountingType) 组合：(1,∅) 332、(2,∅) 205、(2,1) 81、(2,2) 93（故 MountingType 只在 MType2 出现）。
- 社区：Steam 帖说“Determines which pylons should be used. null = anywhere, 1 = Rocket Pods, 2 = Air to Ground”；TK3600 wiki 说“mounting type 2 = inner”。**两者对 2 的解释有冲突**；数据只证实 1↔火箭巢、2↔轰炸组。猜测它选 `TMultiPylonSet` 的子集（1→PodPylonSet 的 `IsPod=True` 集，#59051 的 Pod=#81224；2→BombPylonSet），未实机。省略时到底走 DefaultPylonSet 还是引擎自选也未知。

### 4.5 与“是否只是外观”的边界

- **支持外观定位**：本类只有 2 个指针字段，没有任何数值；module/conn 无任何到 WeaponManager、炮塔、`TMountedWeaponDescriptor`、`TAmmunition` 的引用；489 个宿主全部另有 WeaponManager；RTTI 在 IA（模块）名字空间；WRG-Patcher `RenderRules.h:225–237` 把该链列为 render 路由，`GraphEquivalence.h:432–511` 把 conn/generator 替换当渲染等价；EXP-02 证明 Count 只影响模型、不影响面板。
- **未验的部分**：没有“删/停用 selector/module 后开火与备弹是否仍正常”的实机（E11 / MC-T1）；没有开火后实际消耗。另外，`Count=Salves×NbTir` 100% 同步说明数据制作者把它当“可见镜像”；它是否有任何运行期反馈（比如耗尽触发隐藏）不知道。
- **结论（本轮核实）**：前轮“模型可见导弹/挂架显示模块，不是武器数值入口”的**定位成立**（结构/引用/RTTI/工具分类/EXP-02 均一致）；更精确叫法：`MissileCarriageController` 模块描述符，导弹可见外观链的入口。“停用后仍能开火”仍待测，别把它写成已经实测。

## 5. 逐枚外观与挂架集补充

- `TMultiPylonSet` 3 字段（DefaultPylonSet/PodPylonSet/BombPylonSet）→ `TDepictionPylonSet`（`Pylons` → `TDepictionTemplate[]`，`IsPod`）。
  - `#59051`（425 单位）：Default `#81223`（7 个 pylon 模板）、Pod `#81224`（8 个，`IsPod=True`）、Bomb `#81223`。注意 Default==Bomb。
  - `#60237`（43 单位：BMP1P、Bradley、Stormer、Exocet 等车辆/舰船）：Default `#81992`（1 个，`IsPod=True`）、Pod/Bomb 都是 `#81223`。
  - 其余 5 个（74573/74587/75382/75686/76124）都用于直升机/侦察载具，PodPylonSet 多为 1–2 个 `IsPod=True` 模板（如 AH-64 `#74573.PodPylonSet=#89863`，1 个模板 `#100195`）。
- 8 个 `TDepictionPylonSet` 里只有 `#81223` 没写 `IsPod`；其余 7 个 `IsPod=True`。pylon 模板示例：`#94154` → high 网格 `Pylone_1.Ase2NdfBin`；Pod `#94161` → `Pylone_Roquettes_4.Ase2NdfBin`（`#89863` 的模板 `#100195` 亦是 Pod 类）。`TDepictionPylonSelector` 全库只有 1 个 `#102871`（共享）。
- 1,824 条 MissileInfo 与 Depiction 模板一一对应（1,824 个不同模板；共享 generator 的 3 条经同一对象被 8 家共用），但**它们引用的 selector 只有 54 个**（按 `tourelle{W}_missile_{M}` 共享，最多的 `tourelle2_missile_1` 被引用 253 次）；要改 selector 属性（HighLimit 等）必须克隆。

## 6. 下一跳字段速查（这些不是本类声明属性）

| 对象.字段 | 类型 | 含义 / 典型 | 改法 |
|---|---|---|---|
| `TMissileCarriageConnoisseur.MeshDescriptor` | → TResourceMultiMaterialMesh | **宿主高模**；489/489 等于主模板 high 的 MeshDescriptor。A-10=#77149。 | 换模型改这里；不是导弹网格。 |
| `…PylonSet` | → TMultiPylonSet | 7 个共享（59051×425）；子集见 §5。A-10 #59051；AH-64 #74573；BMP1P #60237。 | 先克隆；generator.Pylons 同对象。 |
| `…WeaponInfos` | List → WeaponInfo | 711 条；长度 1:284,2:194,3:7,4:3,6:1。 | 逐条克隆接回。 |
| `WeaponInfo.WeaponIndex` | UInt32 | = 炮塔 TagIndex（1–7；A-10=2）；711/711。 | 不是列表下标；与 MissileType 一起才唯一。 |
| `WeaponInfo.MissileType` | Int32 | 1:332 / 2:379；1=对空、2=对地。 | 只用 1/2；改前实测。 |
| `WeaponInfo.Count` | UInt32 | 1–128；= Salves[stock]×NbTirParSalves（711/711）。A-10=6；AH-64 38/8。 | 只改它只改模型；同步 generator.Missiles。 |
| `WeaponInfo.MountingType` | Int32 可选（174） | 1:81 火箭巢；2:93 炸弹；537 省略。 | 不明确就沿用/省略；只在 MType2。 |
| `SubDepictionGenerator.MissileCarriageConnoisseur` | → conn | 回指；382/389 与自己的 conn 相同（7 个 HAWK 例外）。 | 与 conn 同步；共享 #63625 先克隆。 |
| `SubDepictionGenerator.Pylons` | → TMultiPylonSet | 389/389 = conn.PylonSet。 | 同步改。 |
| `SubDepictionGenerator.Missiles` | List → MissileInfo | 1,824 条；346/382 个 gen 有值。A-10 6 条；AH-64 8 条 W3；Kub 3 条。 | 与 Count 一致（非 MType1 504/504 组）。 |
| `MissileInfo.WeaponIndex` | UInt32 | 同组 info.WeaponIndex。 | 照抄。 |
| `MissileInfo.MissileIndex` | UInt32 | 组内 1..Count；社区说对应发射顺序。 | 连续、不重复。 |
| `MissileInfo.Depiction` | → TDepictionTemplate | 每枚的模板（high/none 两 alternatives，selector 读物理状态）。 | 换外观要换这里。 |
| `TDepictionMissileSelector.PhysicalProperty` | TableString | 1,824/1,824 = `tourelle{W}_missile_{M}`。 | 自建骨架要同名或改 string；selector 54 个共享，改前克隆。 |

## 7. 典型实例

| 单位 | unit id | selector | module | conn | Conn 关键字段 | 外观侧 generator / 备注 |
|---|---:|---:|---:|---:|---|---|
| **A-10A THUNDERBOLT II** | #20557 | #32307 | #45204 | #56845 | Mesh #77149；Pylon #59051；`WeaponInfos=[#77150]`（W2、MType2、Count6） | 主模板 #56838 → gen #77138 → 6 条 #91307–#91312 → #100744–#100749 / selector #105065…，PhysicalProperty `tourelle2_missile_1..6`。WeaponManager #45197、turret #56840(tourelle2)、mount #77145、ammo #91319；Salves[2]=3 × NbTir 2 = 6。 |
| **AH-64 Apache** | #20315 | #30956 | #43855 | #55743 | Mesh #74774；Pylon #74573；`WeaponInfos=[#74775, #74776]`：W2/M2/**MountingType1**/Count38（火箭巢）；W3/M2/Count8（地狱火） | 主模板 #55739 → gen #74768 → 8 条 W3 #89955–#89962（#100232–#100239；`tourelle3_missile_1..8`）。W2 火箭巢不在 Missiles；`PodPylonSet #89863`（1 个 IsPod=True 模板）。WM #43853。 |
| **2K12 Kub** | #18634 | #20898 | #34447 | #47367 | Mesh #34448；Pylon #59051；`WeaponInfos=[#59050]`（W1、MType1、Count3） | gen #59044 → #81216–#81218（#94143–#94145；`tourelle1_missile_1..3`）。WM #34440、turret #47364（`tourelle1`）、mount #59047、ammo #81222；Salves[0]=1 × NbTir 3 = 3。 |
| **BMP1P**（无 generator 的反例） | #18753 | #21726 | #35227 | #47947 | Mesh #35228；Pylon #60237；`WeaponInfos=[#60236]`（W1、MType2、Count4） | 主模板 #47945 无 `SubDepictionGenerators`（100 个无 gen 单位之一）；单管 `#60237.DefaultPylonSet=#81992`（1 个，IsPod=True）。WM #35226。 |
| **Berliet Exocet** | #18847 | #22271 | #35764 | #48376 | #61139（W1、MType2、Count4）；Pylon #59051；无 gen | 舰载反舰导弹车，无逐枚 generator。 |

**共享异常：HAWK 家族 8 个单位共用 generator `#63625`**

`#63625` 的 `MissileCarriageConnoisseur` 固定指向 **#51436**（`Unit_M727_I_Hawk #19465` 的 conn），但被以下 8 家的主模板引用：`Unit_I_Hawk_III_ITA #19128`（conn 49810）、`Unit_M727_Hawk_P3_US #19461`（51416）、`Unit_M727_Hawk_PIP1_NL #19462`（51421）、`Unit_M727_Hawk_PIP_ROK #19464`（51431）、`Unit_M727_I_Hawk #19465`（51436）、`Unit_M727_I_Hawk_ROK #19467`（51446）、`Unit_Shenav #19853`（53340）、`Unit_Shenav_II #19854`（53345）。后 7 家的 gen→conn 与自己不一致。

但这 8 家 `WeaponInfos` 都是 `{WeaponIndex=1, MissileType=1, Count=3}`、PylonSet 都是 #59051，所以内容等价；共享 generator 的 3 条 MissileInfo 及其 Depiction 模板（#96554–#96556）也被 8 家共用。**改任何一处必须克隆 generator（含 Missiles、Depictions），不要原地改 `#63625`**；也别把 gen.conn 指针当成本 unit conn 的必然检查失败。

## 8. 拼装怎么用（推荐步骤）

1. **选模板**：飞机 A-10 `#20557`（单组 Maverick，链最干净）；直升机组 AH-64 `#20315`（同时有火箭巢 + 地狱火，两套：MountingType=1 与无）；地面 SAM 用 2K12 Kub `#18634`（有 generator）；无 generator 的反例看 BMP1P `#18753`。
2. **深克隆链**（以 A-10 为例）：克隆 selector `#32307`、module `#45204`、conn `#56845`、WeaponInfo `#77150` → 改 `conn.WeaponInfos` 指向克隆。若要换弹种数，克隆后把新信息填进这条。
3. **保留 selector 包装**：`Modules['MissileCarriage']` 指向克隆后的 TModuleSelector；`ControllerName` 保持 `MissileCarriageController`；`Default` 指克隆 module；`Selection` 保留共享 `#34410`（**不要改 #34410 / #47305**）。不要把 module 直接塞进 Modules。
4. **选择视觉组**：`WeaponIndex` 填宿主某炮塔的 **TagIndex**（不是 0 基下标）；`MissileType` 1=对空 / 2=对地；`Count` 按 `Salves[stock]×NbTirParSalves` 算出的总弹数（原版 711/711）。`MountingType` 不明确就省略；1 只给火箭巢组，2 只给 Bombardier 炸弹组。
5. **外观同步**：
   - 换宿主模型：`conn.MeshDescriptor` 改成该单位的 high-LOD mesh（不是导弹 mesh）。
   - 挂架：`conn.PylonSet` 与 `generator.Pylons` 指同一个 `TMultiPylonSet`；原对象 7 个共享（#59051 影响 425 单位），要改先克隆。
   - 每枚弹：主 `TDepictionTemplate.SubDepictionGenerators[0]` 的 generator 指回新 conn（`MissileCarriageConnoisseur`）；`Missiles` 按同 `WeaponIndex` 从 1 连续到 Count（无 MountingType1）；每条 `Depiction` 的 `TDepictionTemplate→TDepictionMissileSelector.PhysicalProperty` 要等于 `tourelle{WeaponIndex}_missile_{MissileIndex}`（原版 1,824/1,824）；自定义骨架要暴露这个名字或同步改字符串。
6. **核对**：① selector 与 module 的 ControllerName 一致；② module.Connoisseur 是本机 conn；③ generator 回指同一 conn；④ WeaponIndex 属于 TagIndex 集；⑤ Count == Salves×NbTir；⑥ gen.Missiles 覆盖非 MType1 组的 1..Count；⑦ 没动共享对象（PylonSet/#34410/54 个在用的 TDepictionMissileSelector/#81223 等）。
7. **当前 /unit 编辑器的注意**：project.json 是扁平 link（link.controller/default/selection），`add_unit_module` 只 append `{controller, default, selection: []}`，没有 TModuleSelector 对象。它用于 UI 拼装可，但写回 NDF 时必须恢复原版的 `TModuleSelector` 包装（或直接克隆原 selector）；否则像 J-20 旧脚本那样绕过选择器/场景条件。

## 9. 坑（按踩中概率排序）

1. **直接塞描述符**：489/489 都用 `TModuleSelector`。J-20 旧脚本直挂 module 被日志点名（rd_mod 2026-12-08:65）；当前扁平 link 模型也容易照抄成直挂。
2. **原地改共享**：PylonSet（#59051×425、#60237×43…）、`TDepictionPylonSet` 8 个、`TDepictionMissileSelector` 54 个在用（#105065 253 次）、`TDepictionPylonSelector` 1 个、filter `#34410`+条件（3,741 selector）、generator #63625（8 家 HAWK）。
3. **以为 `MeshDescriptor` 是导弹网格**：它 489/489 是宿主 high mesh（A-10 #77149）；导弹 mesh 在 MissileInfo 的 Depiction 下（#109740 AGM_65）。
4. **只改 Count 或只改 Salves**：`Count` 是镜像（711/711 = Salves[stock]×NbTir）；EXP-02 改 Count 只少模型、面板不变；Count=2 预览崩。该改总弹数时要一起改 WeaponManager，并同步 Count 与 generator.Missiles。
5. **忽略 generator 的另一半**：generator 挂在宿主的**外观模板**（SubDepictionGenerators），不在 module 对象上。只换 conn 不改 generator → 生成器还指旧 conn/旧 Missiles；反之亦然。
6. **HAWK 的共享生成器**：8 家共用 #63625，其中 7 家的 gen.conn 指 #51436，不是自己的 conn；内容等价（W1/MType1/Count3）。要改先克隆 #63625 的整条，别被 `gen.conn != own conn` 吓到或随手“修正”。
7. **没有 generator 不等于坏档**：100/489 无 generator（BMP1P、Berliet Exocet、Strela10…）；36/382 gen 的 Missiles 空（全是 MType1 火箭巢）；1 个 TDepictionMissileSelector 未用（#100743）；别自动补齐。
8. **火箭巢不要塞进 Missiles**：81/81 条 `MountingType=1` 都不在 Missiles 中；有 gen 的非 MType1 组 504/504 才严格是 1..Count。推测火箭巢外形走 `PodPylonSet`（IsPod=True）。
9. **WeaponIndex 去重**：Stormer HMV UK #19887 与 OHP #20275 各有两条同 WeaponIndex 的 info（Starstreak air/sol；SM-1/Harpoon）；用 `(WeaponIndex, MissileType)` 当组键。
10. **枚举别乱填**：`MissileType` 只见过 1/2（社区 A2A/A2G），`MountingType` 只见过 1/2（1 火箭巢、2 炸弹；另有 Steam/TK3600 两种冲突说法）；0/3 无原版样本，是否 Default 视情况。
11. **两套索引 + 物理状态名**：WeaponInfo.WeaponIndex↔炮塔 TagIndex；MissileInfo.WeaponIndex/MissileIndex↔`tourelle{W}_missile_{M}`；都不是数组下标。PhysicalProperty 字符串是模型骨架状态名，自建骨架（J-20 用 AA_1_1…）要同步。
12. **把 T-34 当模板**：T-34 #19914 没有 MissileCarriage；它连任何 TMissileCarriage* 对象都没有。
13. **ParamId=11 的 1/2 场景**：MC selector 与 WeaponManager 共用 filter `#34410`/condition `#47305`（OR 11==1, 11==2）；具体哪个上下文尚未定（见 TModuleSelector 档案）；不要删 Selection 或改条件。

## 10. 实验规格（全部 not_run）

| id | 变量 | 做法（摘要） | 预期 / 判读 |
|---|---|---|---|
| **MC-T1**（=E11） | 模块存在性 | 复制 A-10，克隆全链。A 组：selector.Default 置空/删 Modules['MissileCarriage']；B 组：module.ControllerName 改错。进兵工廠+对局，看 6 枚 Maverick 是否消失、机炮/Maverick 是否仍能开火、Salves[2] 是否照扣。 | A：可见弹/挂架子外观消失而开火不变（纯外观）；若开火也失效→有隐藏联动。B：模块不被接上（报错/无外观）。 |
| **MC-T2** | `MissileType` | A-10 #77150（M2）2→1；AH-64 #74776（M2）2→1；只改 info，gen 不动。看对地弹（Maverick/Hellfire）外形是否消失/改道。 | 若社区 A2A=1/A2G=2 成立，改 1 后逐枚外观走另一分支；无变化则只是内部索引。 |
| **MC-T3** | `MountingType` | AH-64 #74775（M1）1→删/2；A37B #77168/#77169（M2）2→1/删。保持 gen/PylonSet 不变。看挂架是火箭巢模板还是普通/炸弹挂架。 | 预期 1→PodPylonSet、2→BombPylonSet、省略→DefaultPylonSet；判 Steam vs TK3600 的 2 含义。 |
| **MC-T4** | Count 与 Missiles 一致性 | 复制 A-10：A 组 gen #77138.Missiles 6→5（删 #91312），Count 仍 6；B 组 Count 6→5，Missiles 仍 6。对照 EXP-02；发射看最后一枚是否不消失/崩。 | 预期原版 1..Count 是硬约束；失配→错位/不消失；解释 Count=2 崩溃可能是越界/失配。 |
| **MC-T5** | 共享 generator | #19461（#63625 的非指向 host）克隆后不改 generator 直接删 1 条 missile，看 8 家是否一起变；再克隆 generator 只改自己。 | 共享：不克隆→8 家一起变；克隆后隔离。顺带确认 7 家 gen.conn 指别家是否真无后果。 |
| **MC-T6** | PylonSet 子集 | AH-64 PodPylonSet #89863（1 个）与 A-10 #81224（8 个）；克隆后换 Pylons 或换到别的模板，看火箭巢外观；再改 Default/Bomb 对比。 | 预期 PodPylonSet 是 MType1 火箭巢来源（`Pylone_Roquettes`）；PylonSet 原对象共享，只能克隆上验证。 |

## 11. 未决问题（open_questions）

1. **停用/删链的实机后果**（E11/MC-T1）：module 与主模板 SubDepictionGenerators 是两条同指 conn 的边；删 module 后 generator 可能仍让导弹显示。是否纯外观、开火/扣弹是否完全不变，未实机。
2. **Count 是否只影响视觉**：EXP-02 没开火；改 Count 后实际发射/耗尽是否仍按 Salves 计算？Count=2 崩溃根因（越界/与 gen 6 条失配）未定。
3. **MissileType 的枚举名/语义**：RTTI 类型 `TMissileCarriage::Type`，只 1/2；社区 A2A/A2G，数据强相关但混合（1 几乎 AA，2 含火箭/炸弹）；改值/新增行为未知。
4. **MountingType 与 pylon 子集映射**：1↔火箭巢、2↔炸弹组是相关性；Steam vs TK3600 对 2 的解释冲突；缺省是 Default 还是引擎自选、0/3 的后果未知。
5. **100 个无 generator、36 个空 Missiles 的原因**：是设计（固定发射架/火箭巢只用 PylonSet）还是缺口？这些 unit 的逐枚显隐到底由什么负责，未实机。
6. **#63625 共享 8 家**：gen.MissileCarriageConnoisseur 在运行期起什么作用（若用，7 家读到别人的 conn）；是偷懒复用还是 bug；克隆这些机种怎么处理。
7. **`TMultiPylonSet` 子集选用机制**（Default/Pod/Bomb，与 MountingType/MissileType 的关系；#60237 的 1-pylon IsPod 默认集为何给 43 个车/舰）。
8. **Handler 单例 / TMissileCarriageModule@IA 的职责**：NDF 只有 1 个 0 属性 handler，无入边；是它做生成还是纯 C++ 运行时；module.Connoisseur 与 generator 谁先驱动。
9. **PhysicalProperty 的注册机制**：`tourelle{W}_missile_{M}` 只在 55 个 selector 里出现，NDF 无骨骼定义；自定义骨架（J-20 的 AA_1_x）该怎么对应。
10. **ParamId=11 的 1/2 上下文语义**与 MC 激活时机（与 WeaponManager 共用 #34410/#47305），见 TModuleSelector 档案，未定。
11. **MeshDescriptor 的更多用途**：为何 module 要重复一份 high mesh、是否还用于挂点/材质/骨骼 lookup，未知。

## 12. 证据与来源

- **数据重算**：`core/ndf_explore.Model(data/ndf/everything.ndfbin)`（126,019 对象 / 375 类）；全部计数、入边/出边、宿主 Factory 分布、TagIndex/Count 对照、generator 覆盖与 PhysicalProperty 模式均为本轮只读脚本重算。另有 `data/reports/schema_reference.json` 逐项对照（489 / 711 / 382 / 1,824 等均一致）。
- **EXP-02**：`docs/modules/EXPERIMENT_LOG.md` L37–52——Count 6→5 模型少一枚、面板 x6 不变；Count=2 预览崩溃两次（未开火）。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L8546–8559、L8586–8603——`TMissileCarriageModuleDescriptor@IA` / `TMissileCarriageModule@IA` / `TMissileCarriageConnoisseurHandler` 单例；`TMissileCarriage::Type` 与 `TMissileCarriageMounting` 枚举。
- **分类器旁证**：`archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h` L225–237、`GraphEquivalence.h` L432–511——该链被归入 render 子图/渲染等价。
- **rd_mod**：`archive/research/rd_mod-src/development/logs/2026-12-08-model-refinement.md` L31/L65/L106——可见弹体由 MissileCarriage 链协作生成；`TDepictionMissileSelector` 读 `tourelleN_missile_M`；J-20 直接塞 module 的结构差异与 TOPO 注册问题。
- **社区**：Steam“help for modding”帖（Modules > MissileCarriage > … > WeaponInfos；WeaponIndex↔TagIndex；A2A=1/A2G=2；Count 必须=总 ammo；MountingType null/1 Rocket Pods/2 Air to Ground；共享 ObjectReference 先克隆）与 TK3600 Wargame-Red-Dragon modding wiki（only “mounting type 2 = inner”）。WGRD Mod Toolkit 的 `parameters/missiles.md|weapons.md|mounts-loadouts.md|visuals.md` 都查过：grep `MissileCarriage` 0 命中（它们不覆盖这层）。
- **前轮浅层**：`docs/modules/01-weapons.md` L199–237、`docs/modules/00-overview.md` L70——本轮复核其 489/1:1/711/7 共享/T–34 无等结论均成立；把 `MeshDescriptor` 叫“导弹网格”、把 Count 仅称推测等已在本档案校正/补充。

**本轮口径**：本档案所有计数以 `data/ndf/everything.ndfbin` 为准；`schema_reference` 的 used/total 只作对照。任何“会/不会影响开火”的句子都明确分成结构推断（未测）与已经 EXP-02 实测的部分。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://steamcommunity.com/app/251060/discussions/0/558752450924292432/ （Steam 社区 ‘help for modding’：Modules > MissileCarriage > … > WeaponInfos；WeaponIndex↔TagIndex；MissileType A2A=1/A2G=2；Count=Number of weapon 需等于总 ammo；MountingType=null/1 Rocket Pods/2 Air to Ground；共享引用要克隆）
- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets （TK3600 速查：'missile stuff mounting type 2 = inner'）
