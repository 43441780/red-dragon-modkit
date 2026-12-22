# TUniteDescriptor · 通用实体 / 非地面单位描述符（公司 · 导弹 · FOB · 火烟 · 幽灵）（深度档案）

> 数据：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象），2026-12-21 只读重算；标本 `Company_T34_85M #53657`、`Building_FOB_ANZ #20835`、`Missile_SAM_9M336_salvex3 #94153`、`Fire_Incendie #34434`、`Smoke_Fumi152mm #94132`。
> 状态：`needs_test`；置信度：**确定** = 结构 / 计数 / 字段分布 / 引用图全库复算；**推测 / 未验证** = 多数玩法语义与运行时后果（§12）。
> 配套 JSON：`data/modules/deep/TUniteDescriptor.json`（另有 `subcategories` / `other_9` / `module_structure` / `snapshots` / `comparison_with_TUniteAuSolDescriptor` / `numbers_at_a_glance` 等结构化块）。
> 复核入口：`python core/ndf_explore.py object Company_T34_85M --depth 2`、`... object Building_FOB_ANZ --depth 2`、`... props TUniteDescriptor`；全表扫描脚本在 `%TEMP%`（本轮未入库）。

## 0. 一句话结论

TUniteDescriptor 是与 TUniteAuSolDescriptor 并列的通用单位/实体描述符大类：2,641 个实例 = 2,227 个 Company_* 公司对象（单位→公司编成的终点，单位本体经 CompanyUnit→TCompanyUnitModuleDescriptor.CompanyDescriptor 指入）+ 360 个 Missile_* 弹体 + 23 个 Building_FOB_* 前哨基地 + 14 个 Smoke_* + 8 个 Fire_* + 9 个幽灵/测试/胜利点/组实体。它主要靠 Modules 槽（公司 7 基础槽+最多 4 扩展槽；FOB 23 槽；导弹 8/9 槽；火/烟 5/6 槽）组装行为；全类出边 22,354 条→2,974 个不同对象（Modules 22,331→2,951 个模块目标 + TextureForInterface 23 个 TUI），入边 3,359 条←3,237 个 source objects，2,635/2,641 个实例至少被引用一次。

**最重要的 8 条：**

1. **2,641 = 2,227 Company_ + 360 Missile_ + 23 Building_FOB_ + 14 Smoke_ + 8 Fire_ + 9 OTHER**；按 `ClassNameForDebug` 与 `DescriptorId` 第 3 个 u32（0=其他,1=FOB,2=导弹,3=公司,4=烟,5=火）完全对齐。
2. **22 个声明属性里，只有 4 个是 2641/2641 全写**（DescriptorId / Modules / _ShortDatabaseName / ClassNameForDebug）；其余 18 个只在特定族写，填充率从 UnitMovingType 2,204 到 Key 2。
3. **公司不是牌**：2,227 家 `Company_*` 是单位→公司的终点（`TCompanyUnitModuleDescriptor.CompanyDescriptor` 1:1，入边仅此一种、共 2,227 条）；公司带 7 基础槽 + TargetManager（2,204 家）+ 可选 LinkToDistrict 372 / TransporterCompany 287 / Airplane 279。公司名/国别/价格/Factory 都不在公司字段，在 Label/单位/TypeUnit。
4. **FOB 23 个才是真正的「可买建筑牌」**：23 槽、Factory=3 后勤、价格 [75×5]、MaxPacks=2、MaxDeployableAmount=[1,0,0,0,0]、ShowInMenu 全 true、6 个非海军特化 token；TUniteDescriptor 同名字段与 TypeUnit/公司 Label 多处 23/23 全等。
5. **导弹 360 个是弹体实体**：8 标准槽（GuidedMissile + MouvementHandler_GuidedMissile …），被 360 个 `TAmmunition.MissileDescriptor` 1:1 引用；32 个反舰多一个 Damage 槽并同时有 flag57/flag109/Position.InGeoDb=True，其余 328 没有。ShowInMenu 全 false，无 CompanyUnit/Selection。
6. **火/烟是弹药/开火模块指向的世界特效实体**：Fire WorldIndex=7、Smoke WorldIndex=8；`TAmmunition.FireDescriptor` 568 条 / `SmokeDescriptor` 75 条 / `TFireModuleDescriptor` 11 条。Fire_Incendie 被 523 个弹药引用——改它要 clone。
7. **谁引用它已完全扫描**：3,359 条入边 / 3,237 个 source / 2,635 个 target；2,635/2,641 有入边，6 个无入边全是测试/幽灵（FireTest1–3、Smoke_FumiTest1、FakeTargetForShowRoom、WargameFireForTestIA）。出边 22,354 条→2,974 个不同对象（Modules 22,331→2,951 个模块目标 + TextureForInterface 23 个 TUI）。
8. **公司/导弹/FOB 的模块对象高度共享，改前必须 clone 整条链**：公司 18,731 条槽边只有 2,313 个对象；T-34 的 Label selector 私有但另外 7 槽顶层对象全共享。另外 `DescriptorId` 实际是 16 字节 4×u32，不是 u64；克隆必须新 GUID。

---

## 1. 它是什么：全类六族

【定位】TUniteDescriptor 是 NDF 375 类里的“单位表·其他”（core 组）：与 2,204 个地面/水面/直升机/固定翼主单位所用的 TUniteAuSolDescriptor 是两个独立 NDF 类（无继承声明，字段集也不同），不是它的子类。本类 22 个声明属性中，2641/2641 全写的只有 4 个——DescriptorId、Modules、_ShortDatabaseName、ClassNameForDebug；其余 18 个是“看实体类型才有”的稀疏字段。所有对象按 ClassNameForDebug 前缀与 DescriptorId 第 3 个 LE u32 分成六族：

① Company_* 2,227（DescriptorId kind=3）：不是可出售的卡，而是“公司/兵牌容器”。2,204 个 TUniteAuSolDescriptor 与 23 个 Building_FOB_* 的 Modules['CompanyUnit'] → TModuleSelector → TCompanyUnitModuleDescriptor.CompanyDescriptor 唯一指向它们（2,227 条入边 / 2,227 个不同目标 / 全部 Company_* 都被覆盖，1:1:1:1，无共享无孤儿）。公司自带 7 个基础槽（UnitListCompany、Label、StateEngine、ModernWarfareOrderable、GroupableUnit、IAStratModule、Selection）；非 FOB 再加 TargetManager（2,204）并按单位能力加 LinkToDistrict（372 直挂）、TransporterCompany（287 selector）、Airplane（279 直挂）。公司只写 5 个字段（4 核心 + UnitMovingType，后者 2,204 个非 FOB 公司全写、23 个 FOB 公司不写）；它没有 NameInMenuToken / MotherCountry / Factory / ProductionPrice 等，公司名、图标、提示、命令许可全在模块里。

② Missile_* 360（kind=2）：导弹弹体实体，360 个 TAmmunition.MissileDescriptor 各指 1 个、全不重复（1:1）。8 个标准槽：TypeUnit、Flags、Position、LinkTeam、Experience(selector)、ApparenceModel、GuidedMissile、MouvementHandler(TMouvementHandler_GuidedMissileDescriptor)；32 个反舰弹额外第 9 槽 Damage。它们 ShowInMenu 全 [false×5]、NameInMenuToken=15657578('vide')，无 Factory/价格/token/CompanyUnit/Selection，不是军械库卡。经核对：这 32 个恰是 (Damage=True, Flag57=True, Flag109=True, Position.InGeoDb=True)，其余 328 个是 (False,False,True,缺)——与 WEAPON_TARGET_SYSTEM 档的“32 个反舰可拦截弹”一致。

③ Building_FOB_* 23（kind=1，id #20835–#20857，每国 1 个，含 OTAN/Varsovie 两个联军 FOB）：可进牌组/军械库的前哨基地单位。23/23 都有完整牌面字段与 23 个模块槽：TypeUnit、Flags、Position、Inflammable、LinkTeam、Experience、Building、Supply、Capturable、Damage、TargetCoordinatorModule、Visibility、ScannerConfiguration、Scanner、GhostManager、ApparenceModel、Halo、Cadavre、IAStratModule、Debug、Selection、CompanyUnit、StateEngine。23/23 的牌面字段相同：NameInMenuToken=67148(FOB)、Factory=3(后勤)、MaxPacks=2、ProductionPrice=[75×5]、MaxDeployableAmount=[1,0,0,0,0]、ShowInMenu=[true×5]、UnitTypeTokens=六个非海军特化 token、Category=8、TypeForAcknow=3、HitRollSizeModifier=10.0、StickToGround=True；不同的只有 MotherCountry(23 个值)、TextureForInterface(23 个 TUIResourceTexture)、TextureMotherCountryForInterface(23 个 TRAN 索引，内容与国别对不上)、Nationalite(8 个 REDFOR=1) 与 Key(仅 ITA/OTAN=101)。FOB 的 CompanyUnit 槽 → Company_FOB_<国>（在 23 个只有 7 槽、无 UnitMovingType 的公司里）。

④ Smoke_* 14（kind=4）+ Fire_* 8（kind=5）：世界特效实体。14 个 Smoke 均写 WorldIndex=8；8 个 Fire 均写 WorldIndex=7（另 2 个 OTHER 的 TestIA/HighSpread 火也 WorldIndex=7，WargameSmokeForTestIA=8，总 10/15）。它们分别被 TAmmunition.SmokeDescriptor（75 条→9 个）、TAmmunition.FireDescriptor（568 条→6 个，含 FireWithHighSpreadProba）与 TFireModuleDescriptor.SmokeDescriptor/OverridenSpreadDescriptor（11 条→6 个目标）引用。Smoke 的 6 槽是 TypeUnit(值 36)/LinkTeam/Position/SmokeModule/ApparenceModel/FxModule（仅 10/14 有 FxModule；FumiIncendie、FumiNapalm 三种 5 槽）；Fire 的 6 槽是 TypeUnit(值 37)/Position/LinkTeam/FireModule/ApparenceModel/FxModule。

⑤ OTHER 9（kind=0）：UniteGhost #114236（1 槽 Flags）、BatimentGhost #114233（Flags+Label）、WargameGroup #114246（GroupModule+StateEngineGroup，WorldIndex=1）、FakeTargetInGeoDB #114260、FakeTargetForShowRoom #115169、VictoryPoint #114261（VictoryPosition+VictoryCapturable，WorldIndex=9）、WargameFireForTestIA #115171（WargameSmokeForTestIA 的配套）、WargameSmokeForTestIA #115176、FireWithHighSpreadProba #115188。

【引用图】出边 22,354 条：Modules 22,331（TModuleSelector 16,659 + 5,672 直挂描述符）+ TextureForInterface 23 → TUIResourceTexture。入边 3,359 条 / 3,237 个 source object：TCompanyUnitModuleDescriptor.CompanyDescriptor 2,227；TAmmunition 1,003（568 Fire / 360 Missile / 75 Smoke，935 个弹药对象）；TLimitationPerUnit 56（15 个 FOB）；TAllUnits.PlayableUnits 23（全 23 FOB，在总表末尾）；TShowRoomDeckSerializer 26（Otan 17+Pact 9，23 个 FOB）；TFireModuleDescriptor 11；TUnitSpawnInfos 5（均 OTAN）；TShowRoomNdfDeckPack 3（NK/OTAN/Varsovie）；TModernWarfareUniteDescriptorConstantes 4；TUniteDescriptorConstantes 1。2,635/2,641 个实例有入边；6 个无入边对象是 Fire_FireTest1–3、Smoke_FumiTest1、FakeTargetForShowRoom、WargameFireForTestIA（都是测试/幽灵遗留，不应作为模板）。

【边界】TUniteAuSolDescriptor = 2,204 个真正“单位”（有 Factory/ProductionYear/WeaponManager/Fuel/CriticModule/GroupeCombat 等 14 个本类没有的字段，槽名 35 个）；TUniteDescriptor = 不是那种主单位的所有东西：公司记录、弹药弹体、FOB 建筑、火烟世界实体、幽灵/测试/胜利点。两者共享 21 个字段名（Category/Factory/…/UnitTypeTokens）但填充率差很多（TUniteAuSol 几乎全写，TUniteDescriptor 只在 FOB/部分族写）。二者 23 个槽名同名，但 TUniteDescriptor 独有 17 个（Company/Building/GuidedMissile/Fire/Smoke/Test 相关），TUniteAuSol 独有 12 个（WeaponManager/Fuel/CriticModule/GroupeCombat 等）。

### 1.1 六族速查表

| 前缀 | 数量 | DescriptorId kind | id 范围 | 用途 / 槽 |
|---|---:|---:|---|---|
| `Company_` | 2227 | 3 | 47327–113258 | 公司/兵牌容器（非卡）：被 TCompanyUnitModuleDescriptor.CompanyDescriptor 1:1 指入；承载 Label/命令/StateEngine/UnitListCompany/Selection/IAStrat 等。2227 = 2204 个 TUniteAuSol 单位 + 23 个 FOB 单位各一家。 <br>槽：7 槽基础：UnitListCompany, Label, StateEngine, ModernWarfareOrderable, GroupableUnit, IAStratModule, Selection；非 FOB 全加 TargetManager→8 槽(1266 家)；另有 9 槽(938 家)加 LinkToDistrict(372)/TransporterCompany(287)/Airplane(279) 之一；FOB 公司 7 槽(23 家)。 |
| `Missile_` | 360 | 2 | 94153–113238 | 导弹弹体实体：被 360 个 TAmmunition.MissileDescriptor 1:1 引用；8 标准槽 + 32 个反舰多一个 Damage 槽；ShowInMenu 全 false，不是牌组单位。 <br>槽：TypeUnit, Flags, Position, LinkTeam, Experience, ApparenceModel, GuidedMissile, MouvementHandler；32 反舰 + Damage。 |
| `Building_FOB_` | 23 | 1 | 20835–20857 | 前哨基地建筑：每国/联军 1 个，是真正的牌组/军械库单位（Factory=3 后勤、价格 75、MaxPacks=2、仅 Rookie 1 台、6 个特化 token）；经 CompanyUnit 指向各自 Company_FOB_*，并出现在 TAllUnits/TShowRoomDeckSerializer 等。 <br>槽：23 槽全同构：TypeUnit, Flags, Position, Inflammable, LinkTeam, Experience, Building, Supply, Capturable, Damage, TargetCoordinatorModule, Visibility, ScannerConfiguration, Scanner, GhostManager, ApparenceModel, Halo, Cadavre, IAStratModule, Debug, Selection, CompanyUnit, StateEngine。 |
| `Smoke_` | 14 | 4 | 59029–113378 | 烟幕世界实体（WorldIndex=8）：被 TAmmunition.SmokeDescriptor（75 条→9 个）与 TFireModuleDescriptor.SmokeDescriptor（7 条→5 个目标，其中 4 个 Smoke）引用。TypeUnit 值 36；SmokeModule 给半径/寿命/高度。 <br>槽：TypeUnit, LinkTeam, Position, SmokeModule, ApparenceModel；FxModule 仅 10/14（4 个缺：Smoke_FumiIncendie 与 3 个 FumiNapalm* → 5 槽）。 |
| `Fire_` | 8 | 5 | 34434–113283 | 火焰世界实体（WorldIndex=7）：被 TAmmunition.FireDescriptor（568 条→6 个目标，其中 5 个 Fire_）与 TFireModuleDescriptor.OverridenSpreadDescriptor（4 条→Fire_Incendie）引用。TypeUnit 值 37；FireModule 给 TTL/蔓延/燃烧弹药等。 <br>槽：TypeUnit, Position, LinkTeam, FireModule, ApparenceModel, FxModule（全 6 槽）。 |
| `(OTHER)` | 9 | 0 | 114233–115188 | 幽灵/假目标/胜利点/组/测试实体，逐个见 other_9。 <br>槽：各 1–5 槽，见 other_9。 |

口径：`ClassNameForDebug` 前缀是运维分类（9 个 OTHER 没有前缀）；`DescriptorId` 第 3 个 u32 是类别码（0=OTHER 9, 1=FOB 23, 2=Missile 360, 3=Company 2227, 4=Smoke 14, 5=Fire 8）。2,641 个 `ClassNameForDebug` 全不重复。

### 1.2 OTHER 9（幽灵 / 测试 / 胜利点 / 组）逐个

| id | ClassNameForDebug | 字段 | 模块 | 入边 | 备注 |
|---:|---|---|---|---|---|
| 114233 | `BatimentGhost` | StickToGround=True | Flags→#114234；Label→#114235（TWargameLabelModuleDescriptor） | TModernWarfareUniteDescriptorConstantes.BatimentGhostDescriptor 1 条 | 建筑幽灵显示；Label 是直挂，字段只有 ControllerName/DisplayDescriptor/IsSupply/IsBuilding/CompanyName（无 HintToken/贴图）。 |
| 114236 | `UniteGhost` | StickToGround=True | Flags→#114237（InitialFlagSet [33,41,50,53]） | TModernWarfareUniteDescriptorConstantes.UnitGhostDescriptor 1 条 | 单位幽灵预览；只有 1 个 Flags 槽，可作最小 world entity 参考。 |
| 114246 | `WargameGroup` | WorldIndex=1 | GroupModule→#114256（TGroupModuleDescriptor）；StateEngineGroup→#114257（InitialStateId=GroupIdle） | TUniteDescriptorConstantes.GroupUnitDescriptor 1 条 | 战斗群/组实体；双槽，无 UnitMovingType。 |
| 114260 | `FakeTargetInGeoDB` | StickToGround=True | Flags #114264；Position #114265（InGeoDb=True, Radius=1300, HasNearlyNullBBox=True）；Visibility #114266；ScannerConfiguration #113843；Scanner #113841（VisibilityRollRule #113842） | TModernWarfareUniteDescriptorConstantes.FakeTargetInGeoDBDescriptor 1 条 | geo 库假目标；5 槽，与 FakeTargetForShowRoom 共用 Flags/Visibility/ScannerConfig/Scanner。 |
| 114261 | `VictoryPoint` | WorldIndex=9 | Flags #114267；VictoryPosition #114268；VictoryCapturable #114269（TCapturableModuleDescriptor，ControllerName=VictoryCapturableController，无半径） | TModernWarfareUniteDescriptorConstantes.ModernWarfareVictoryPointDescriptor 1 条 | 胜利点实体；3 槽，无 UnitMovingType。 |
| 115169 | `FakeTargetForShowRoom` | StickToGround=True | Flags #114264（共享）；Position #115170；Visibility #114266（共享）；ScannerConfiguration #113843（共享）；Scanner #113841（共享） | 无入边（0） | 军械库假目标；与 FakeTargetInGeoDB 同模组，仅 Position 私有。 |
| 115171 | `WargameFireForTestIA` | WorldIndex=7 | TypeUnit #115172；Position #115173；FireModule #115174；ApparenceModel #115175；FxModule #47341（共享 Fire_Incendie 的 Fx） | 无入边（0） | AI 测试火；#115174 的 SmokeDescriptor 指向 WargameSmokeForTestIA。 |
| 115176 | `WargameSmokeForTestIA` | WorldIndex=8 | TypeUnit #115178；Position #115179；SmokeModule #115180；ApparenceModel #115181；FxModule #102854 | TFireModuleDescriptor #115174.SmokeDescriptor 1 条 | AI 测试烟；被 WargameFireForTestIA 的 FireModule 引用。 |
| 115188 | `FireWithHighSpreadProba` | WorldIndex=7 | TypeUnit #115189；Position #115190；FireModule #115191 | TAmmunition #115186.FireDescriptor 1 条 | 高蔓延概率火；3 槽（无 Apparence/Fx）。 |

---

## 2. 与 TUniteAuSolDescriptor 的区别 / 边界

- **数量 / 属性**：TUniteDescriptor 2,641 个 / 22 声明属性；TUniteAuSolDescriptor 2,204 个 / 35 声明属性。二者都是独立 NDF class（RTTI 分别登记 TUniteDescriptor 与 TUniteAuSolDescriptor），NDF 无继承声明；不是父子类关系。
- **21 个同名字段**：`_ShortDatabaseName`、`Category`、`ClassNameForDebug`、`DescriptorId`、`Factory`、`HitRollSizeModifier`、`Key`、`MaxDeployableAmount`、`MaxPacks`、`Modules`、`MotherCountry`、`NameInMenuToken`、`Nationalite`、`ProductionPrice`、`ShowInMenu`、`StickToGround`、`TextureForInterface`、`TextureMotherCountryForInterface`、`TypeForAcknow`、`UnitMovingType`、`UnitTypeTokens`
- **仅 TUniteDescriptor 有**：`WorldIndex`
- **仅 TUniteAuSolDescriptor 有**：`AcknowUnitType`、`AliasName`、`CoutEtoile`、`DeathExplosionAmmo`、`HitRollECMModifier`、`IconeType`、`IsPrototype`、`ManageUnitOrientation`、`PositionInMenu`、`ProductionTime`、`ProductionYear`、`TextureTransportForInterface`、`UpgradeRequire`、`VitesseCombat`

**填充率对照（为什么不能把它当地面单位）：**

| 字段 / 指标 | TUniteAuSolDescriptor (2,204) | TUniteDescriptor (2,641) |
|---|---|---|
| 声明属性 | 35 | 22 |
| 几乎全写 | 是（多数 2204/2204） | 否（只有 4 个核心 2641；其余 2204/383/27/23/8/2） |
| Modules | 35 种槽 / 55,916 条边 / 24–28 槽 | 40 种槽 / 22,331 条边 / 1–23 槽 |
| 共享槽名 | 23 个（ApparenceModel…Visibility） | 同左 |
| 独有槽 | 12 个（WeaponManager、Fuel、CriticModule、GroupeCombat、TurretSkeleton…） | 17 个（Airplane、Building、FireModule、FxModule、GroupModule、GroupableUnit、GuidedMissile、Label、LinkToDistrict、ModernWarfareOrderable、SmokeModule、StateEngineGroup、TargetManager、TransporterCompany、UnitListCompany、VictoryCapturable、VictoryPosition） |

**边界**：TUniteAuSolDescriptor 是“可上牌/能打”的主单位（陆/舰/直升/固定翼，有 Factory/ProductionYear/WeaponManager/Fuel/CriticModule/GroupeCombat 等）；TUniteDescriptor 是其余单位化对象：公司记录（非牌）、弹药导弹实体（非牌）、FOB 建筑（是牌）、火/烟世界实体、幽灵/测试/胜利点。很多同名字段两边都用，但语义与填充完全不同：不要看到 UnitTypeTokens/Factory/MotherCountry 就把 TUniteDescriptor 当成“地面单位”。同一个单位的两份身份：TUniteAuSolDescriptor（本体，#19914）与 Company_T34_85M 的 TUniteDescriptor（公司，#53657）是 1:1 的两类对象。TUniteAuSol 从来没有 CompanyDescriptor 字段；单位→公司只走它的 CompanyUnit 模块。

**字段填充差**：TUniteAuSol：几乎每个字段 2204/2204（只有 DeathExplosionAmmo 2202、Price 2202、MaxPacks 2193、UnitTypeTokens 2176、ProductionYear 2171、ProductionTime 1925、CoutEtoile 1835、ManageUnitOrientation 1832、StickToGround 1663、AliasName 1626、HitRollSizeModifier 1040、TextureTransport 1017、Nationalite 905、UpgradeRequire 787、IsPrototype 334、HitRollECM 221、Key 13）。TUniteDescriptor：只有 4 个核心全填；UnitMovingType 2204（仅非 FOB 公司）；ShowInMenu/NameInMenuToken 383（FOB+导弹）；FOB 的其余 13 个字段 23 个；StickToGround/WorldIndex 27；Nationalite 8；Key 2。

**关键结论**：`TUniteAuSolDescriptor` 是“能上牌/能打”的主单位（陆/舰/直升/固定翼，带 Factory、ProductionYear、WeaponManager、Fuel、CriticModule 等 14 个本类没有的字段）；`TUniteDescriptor` 是其余“单位化对象”的总类：公司记录（非牌）、导弹弹体（非牌）、FOB 建筑（是牌）、火/烟世界实体、幽灵/测试/胜利点。它不是 TUniteAuSolDescriptor 的父类/子类，两个都是独立 NDF class（RTTI 分列）。

---

## 3. 全部 22 个声明属性（逐列）

| 属性 | 类型 | 填充 | 含义 | 典型值 | 怎么改 / 坑 |
|---|---|---|---|---|---|
| `_ShortDatabaseName` | TableString | 2641/2641 | NDF 内部短数据库名/导出对象名，不是玩家可见名称。2,633/2,641 = `Descriptor_` + ClassNameForDebug；8 个历史例外：UniteGhost→Descriptor_Unit_Ghost、BatimentGhost→Descriptor_Batiment_Ghost、WargameGroup→WargameModularUnitGroupDescriptor、VictoryPoint→WargameVictoryPointUnitDescriptor、FakeTargetInGeoDB→Descriptor_Unit_FakeTargetInGeoDB、FakeTargetForShowRoom→Descriptor_Unit_FakeTargetForShowRoom、WargameFireForTestIA→ModernWarfareModularUnitFireDescriptorForTestIA、WargameSmokeForTestIA→ModernWarfareModularUnitSmokeDescriptorForTestIA。 | 'Descriptor_Company_T34_85M'（#53657）；'Descriptor_Building_FOB_ANZ'（#20835）；'Descriptor_Missile_SAM_9M336_salvex3'（#94153）；'Descriptor_Fire_Incendie'（#34434） | 克隆后改成新身份：公司用 `Descriptor_Company_<后缀>`；与 ClassNameForDebug 同步，与导出路径一致。不要填 NameInMenuToken；8 个 legacy 例外不要“纠正”成 Descriptor_+ClassName。 |
| `ClassNameForDebug` | TableString | 2641/2641 | 调试/工具识别名（2,641 个全不重复），脚本常按前缀分类：Company_、Missile_、Building_FOB_、Fire_、Smoke_；后 9 个非前缀名。不是本地化名。 | Company_T34_85M；Building_FOB_ANZ；Missile_SAM_9M336_salvex3；Fire_Incendie；Smoke_Fumi152mm；UniteGhost；WargameGroup | 新建对象时改成唯一新名并保留语义前缀；只改它不改 _ShortDatabaseName 会不一致。不要用它当 UI 名或筛选键。前缀是否被引擎硬编码未验证（rd_mod/Toolkit 脚本与本人扫描依赖它分类）。 |
| `DescriptorId` | DescriptorId (16 B; 4×LE u32; schema 标 DescriptorId(u64)) | 2641/2641 | 引擎内部唯一键。全 2,641 个 16 字节互不相同；实际结构是 4 个 LE u32：[0, second, kind, seq]。第 1 项 2641/2641=0；第 3 项是类别码：0=OTHER 9、1=FOB 23、2=Missile 360、3=Company 2227、4=Smoke 14、5=Fire 8；第 2 项多数 0、也有 1–14；第 4 项 1–4102（1,520 个不同值，局部重复但 16 B 全值唯一）。第 2/4 项的规则未知。 | Company_T34_85M #53657 = (0,0,3,1827)；Building_FOB_ANZ #20835 = (0,0,1,1000)，FOB 23 个 (0,0,1,1000..1022)；Missile_* kind=2；Smoke kind=4；Fire kind=5 | 克隆必须生成新的 16 字节值（rd_mod Editor.clone 用 sha256(alias)[:16] 生成新 GUID）；不要复制旧值，不要手工拼 seq。复制同一 DescriptorId 的后果未测（UD-T8）；把 kind 当分类线索可以，当契约不行。 |
| `Modules` | List<Map<TableString,ObjectReference>>（schema: List；每个元素是单键 Map：槽名→ref） | 2641/2641 | 模块槽列表，2641/2641 有且非空：共 22,331 条槽边 = TModuleSelector 16,659 + 直挂描述符 5,672，去重目标 2,951 个对象；40 种槽名（与 TUniteAuSol 共享 23、本类独有 17）。槽数：Company_ 7(仅23 FOB公司)/8(1266)/9(938)；Missile_ 8(328)/9(32)；Building_FOB_ 23(23)；Fire_ 6(8)；Smoke_ 5(4)/6(10)；OTHER 1–5。 | T-34 公司 #53657 8 槽；FOB #20835 23 槽；Missile_SAM_9M336_salvex3 #94153 8 槽；Fire_Incendie #34434 6 槽；Smoke_Fumi152mm #94132 6 槽 | 按槽名 key 读写，不按索引（8/9 槽与 TransporterCompany 会移动槽位：T-34 公司 Selection 第 8；TransporterCompany 公司 Label 第 3、Selection 第 9）。增删=插入/删除一条 {key:ref}。改 selector 要连 Default/Selection/Filter/Condition/Descriptor 一起克隆并重指；共享 selector（#20882/#58984/#58981 等）不可原地改。 |
| `UnitMovingType` | Int32 | 2204/2641 | 公司移动类型枚举：1 步兵 372、2 轮式重 49、3 轮式轻 293、5 履带 516、6 空中 541、7 两栖轮 143、8 两栖履带 258、9 海军 32；无 4。只写在 2,204 个非 FOB Company_ 上，与对应单位的 UnitMovingType 2227/2227 相等（含 23 对两边都缺）；公司没有 MouvementHandler。 | 5（Company_T34_85M #53657，履带）；分布 1:372,2:49,3:293,5:516,6:541,7:143,8:258,9:32 | 保持与所配单位的 UnitMovingType 相同；社区 cheat sheet 提示两栖可能由 company 模块（而非 MouvementHandler）控制，故公司级这个字段可能有实际作用（UD-T2）。FOB 公司 7 槽不写它，别补。 |
| `NameInMenuToken` | LocalisationHash (u64) | 383/2641 | 显示名 .dic 哈希。仅在 23 个 FOB + 360 个 Missile：FOB 全 67148（解为 'FOB'）；Missile 全 15657578（解为 'vide'，法语“空”）。Company_ 没有此字段（公司名在 Label.CompanyName）。 | 67148（23/23 FOB）；15657578（360/360 Missile） | 要改可见名称需改 .dic 的哈希文本；FOB 的 TUniteDescriptor.NameInMenuToken、TypeUnit.NameInMenuToken、公司 Label.CompanyName 三处原版 23/23 全等（67148），只改一处可能被另一处覆盖/不一致（UD-T1/UD-T4 判读）。导弹保持 'vide'+ShowInMenu false。 |
| `ShowInMenu` | List<bool>[5] | 383/2641 | 5 档经验（Rookie, Trained, Hardened, Veteran, Elite）是否提供/显示（Toolkit decks 'Visible levels'）。23 FOB 全 [True×5]；360 Missile 全 [False×5]。383 个有 ShowInMenu 的对象恰好 = 全部 FOB+Missile = 全部有 Experience 槽的 TUniteDescriptor。 | [True,True,True,True,True]（FOB 23/23）；[False,False,False,False,False]（Missile 360/360） | 它只是 5 档可见性，不等于可用数量：FOB 的 MaxDeployableAmount=[1,0,0,0,0]。改导弹为 True 也不会自动进牌组（缺 Factory/MotherCountry/ProductionPrice/UnitTypeTokens/Texture 等）。 |
| `StickToGround` | Bool | 27/2641 | 地面实体标记。仅 23 FOB + 4 OTHER（BatimentGhost、UniteGhost、FakeTargetInGeoDB、FakeTargetForShowRoom）写，27/27 全 True；Company/Missile/Fire/Smoke 全无。TUniteAuSol 1663/2204 写它。 | True（27/27）；T-34 公司不写 | 不是所有地面类对象都有，也不是“进菜单”的开关；缺失≠错误。不要为了“看起来是地面”随便补；改值/删值的运行时后果未测。 |
| `WorldIndex` | UInt32 | 27/2641 | 世界实体索引/分层值。7=火世界（8 个 Fire_ + WargameFireForTestIA + FireWithHighSpreadProba =10）；8=烟（14 个 Smoke_ + WargameSmokeForTestIA=15）；1=WargameGroup；9=VictoryPoint。Company/Missile/FOB 全不写。rd_mod 的 illumination marker 曾用 WorldIndex=0（游戏内可见，见 TLinkTeam 档）→ 0 可能也是合法值。 | 7（火，10 个）；8（烟，15 个）；1（WargameGroup #114246）；9（VictoryPoint #114261） | 别与 TUniteAuSol 的 PositionInMenu（遗留菜单位置）混淆；本类只此一个 WorldIndex。不要靠改它来“加入菜单”；改值后果未测（UD-T9）。 |
| `Category` | Int32 | 23/2641 | 遗留分类。仅 23 个 FOB 写，全=8；TUniteAuSol 的同名字段取 1–6（地面单位）。8 只出现在 FOB，推测是建筑分类，但 schema 标“遗留字段（无规律）”，NDF 文档无 8 的命名。 | 8（23/23 FOB） | 不要拿它做筛选/规则；无证据改它有可见效果。新建 FOB 照抄 8 即可；不要把地面单位的 Category 值搬来。 |
| `Factory` | Int32 | 23/2641 | 军械库/牌组页签（Deck tab）：3 后勤/LOG、6 步兵、7 空军、8 车辆、9 坦克、10 侦察、11 直升机、12 海军、13 支援。23 个 FOB 全=3。 | 3（23/23 FOB，后勤） | 改它会把 FOB 归到别的页签（UD-T3）；别与 TypeUnit.Filters 的 4 个轴混。公司没有这个字段（公司不是兵牌）。 |
| `HitRollSizeModifier` | Float32 | 23/2641 | 目标尺寸对命中判定的修正（Toolkit units.md：Target-size contribution to hit calculation）。FOB 全 10.0（全库本类唯一值；TUniteAuSol 范围约 -0.2…0.1，旧手册 Very Small -10%…Large +5% 的等级与精确公式未公开）。10.0 表示 FOB 是极大目标，容易被命中。 | 10.0（23/23 FOB） | 若想让 FOB 更‘硬’，克隆 FOB 后调小（例如 0.05 或 0，UD-T5）再看同等射击下命中率；别拿地面单位的 0.05 直接评估 FOB 的 10.0。 |
| `MaxDeployableAmount` | List<int>[5] | 23/2641 | 每张卡各经验档可用数量（Rookie, Trained, Hardened, Veteran, Elite）。FOB 全 [1,0,0,0,0]→只有 Rookie 档 1 台。 | [1,0,0,0,0]（23/23 FOB） | 保持 5 项；要和 ShowInMenu、ProductionPrice 同时改才看得到完整效果（UD-T3）。这是每卡可用数，不是同一卡可放几张（MaxPacks）。 |
| `MaxPacks` | UInt32 | 23/2641 | 该单位最多可放入牌组的卡数（Card limit）。FOB 全 2。 | 2（23/23 FOB） | 2→N 会改变可带 FOB 卡数（UD-T3）；不要和 MaxDeployableAmount（每卡单位数）弄反。 |
| `MotherCountry` | TableString | 23/2641 | 国家或联盟代码。23 个 FOB 的 23 个不同值：ANZ, CAN, CHI, TCH, DAN, FIN, FR, HOL, ISR, ITA, JAP, NK, NOR, US, POL, RDA, RFA, ROK, SA, SWE, UK, URSS, YUG。与类名后缀常不同（CHINE→CHI、CZ→TCH、DK→DAN、OTAN→US、Varsovie→URSS）。23/23 与对应 TypeUnit.MotherCountry 相等。 | ANZ（FOB_ANZ #20835）；URSS（FOB_Varsovie）；US（FOB_OTAN） | 改国籍要同时看 TypeUnit.MotherCountry、UnitTypeTokens（牌组特化）与 Texture 等；只改这里可能只有局部变。公司无此字段（队标等走 Label）。 |
| `ProductionPrice` | List<int>[5] | 23/2641 | 价格 5 元组；社区 decks.md：首项是军械库价格，其余为各经验档位。FOB 全 [75,75,75,75,75]；地面单位常见只第 0 项为价、其余 15 占位。 | [75,75,75,75,75]（23/23 FOB） | 改第 0 项即实际价（75→100）；其余 4 项是否读作档位价未测，UD-T3 会单独改 [0] 与改全体对照。不要改长度。 |
| `TextureForInterface` | ObjectReference → TUIResourceTexture | 23/2641 | 军械库卡片/界面贴图，23 个 FOB 各自不同（23 个 TUIResourceTexture；#34318 起步进 4 到 #34406）；不是 3D 外观（ApparenceModel）。 | #34318（Building_FOB_ANZ）；#34322（CAN）；#34406（YUG） | 换图要克隆/新建 TUIResourceTexture 并处理 TGV/PPK（见 TUIResourceTexture 档）；不要把 ApparenceModel 的 mesh 填进来。 |
| `TextureMotherCountryForInterface` | TransTableReference (int→TRAN) | 23/2641 | schema 与旧档称“卡片国旗贴图”。但实测 23 个 FOB 是 23 个不同 TRAN 串，与国别不对应：ANZ→Components、CAN→TextureSourceCaracChooser、CHINE→CommonTexture_MotherCountryFlag_ANZ、CZ→Typeface3D_TitleMono_CompensatePostProcess、DK→Flag_NK、FIN→Flag_ITA、FR→Divers、HOL→UI、ISR→Flag_CAN、ITA→Flag_TCH、JAP→Flag_SA、NK→Flag_FR、NOR→Flag_RDA、OTAN→Flag_URSS、POL→Zoom123、RDA→Flag_SWE、RFA→Flag_US、ROK→Flag_ISR、SA→Flag_HOL、SWE→TextureType_TextureAnimationUnitIcone_Asynchrone、UK→Flag_POL、Varsovie→MaterialInterface2D_Blend、YUG→Flag_UK。不是 TUI 对象（勿按 ObjectReference 写）；TUniteAuSol 同名字段也是类似乱序串（Typeface3D…、Zoom123 等）。 | TRAN[74] Components（#20835）；TRAN[82] CommonTexture_MotherCountryFlag_ANZ（#20837）；全部 23 个值唯一 | 不要改！TUIResourceTexture 档引用 2014 社区中文教程明确警告“改它会搞崩军械库”。保留原 TRAN 值；若要做实验，隔离克隆并准备回滚（UD-T4）。 |
| `TypeForAcknow` | Int32 | 23/2641 | 兵种大组（语音确认枚举，TypeForAcknow）。TUniteAuSol 的 8 个值 16/101/105/108/109/119/123/125；值 3 只出现在 23 个 FOB（建筑/前哨），公开的兵种大组表没有 3 的名字。 | 3（23/23 FOB） | 保留 3；它不是命中分类/筛选器；改它影响确认音或 UI 分组的方式未测，低优先。 |
| `UnitTypeTokens` | List<UInt64> | 23/2641 | 牌组特化资格（7 个 token：装甲=4000399303472732、机械化=4000399501350027、摩托化=976660035166、支援=976660060122、空降=62506242979595、陆战队=62506242455587、海军牌组=62506243794138）。FOB 23/23 带六个非海军 token，且与对应 TypeUnit.Filters[3] 23/23 完全相等。 | [62506242455587(陆战队), 976660035166(摩托化), 62506242979595(空降), 976660060122(支援), 4000399501350027(机械化), 4000399303472732(装甲)]（23/23 同序） | 这是特化资格，不是 Factory 页签。改它必须同步 TypeUnit.Filters[3]（原版 23/23 相等）；海军 token 62506243794138 全库 0 单位用（别加）。 |
| `Nationalite` | Int32 | 8/2641 | 阵营常量（TUniteAuSol 同名字段：NATO 不写 / PACT=1）。FOB 仅 8 个写 1：CHINE #20837、CZ #20838、FIN #20840、NK #20846、POL #20849、RDA #20850、Varsovie #20856、YUG #20857（均为 REDFOR 国家）；其余 15 个 NATO FOB 不写。 | 1（8/23 FOB）；其余 15 个 FOB 无此字段 | NATO 保持不写；不要“补齐”成 0。改变它是否影响阵营色/牌组约束未测（UD-T3）。注意与 MotherCountry（字符串）不同层。 |
| `Key` | Int8 | 2/2641 | 遗留字段（TUniteAuSol 同名字段 13 个值；schema 注“无作用”）。本类仅 Building_FOB_ITA #20844、Building_FOB_OTAN #20848 写 101。 | 101（仅 2/23 FOB：ITA、OTAN） | 当作无作用遗留；不要复制到别的 FOB 或当筛选键；改/删的可见后果未测。 |

> 说明：上表 type/填充为本轮重算；`DescriptorId` 的 schema 标 `DescriptorId(u64)` 但磁盘值是 16 字节；`Modules` 的 schema 标 `List`，物理是 `T_LIST` of 单键 `T_MAP`（见 §4.1）。

---

## 4. Modules 结构

### 4.1 物理类型与总量

Modules 是 NDF List（0x11），由 1–23 个元素组成；每个元素是一个 NDF Map（0x22）的单键 {TableString: ObjectReference}；不是一整张 Map。

22,331 条 Modules 边：TModuleSelector 16,659 + 直挂 5,672；40 种槽名（TUniteAuSol 有 35 种；共享 23、本类独有 17）。去重目标 2,951 个对象。

### 4.2 各族槽位计数

**Company_**：`UnitListCompany`×2227、`Label`×2227、`StateEngine`×2227、`ModernWarfareOrderable`×2227、`GroupableUnit`×2227、`IAStratModule`×2227、`Selection`×2227、`TargetManager`×2204、`LinkToDistrict`×372、`TransporterCompany`×287、`Airplane`×279

**Missile_**：`TypeUnit`×360、`Flags`×360、`Position`×360、`LinkTeam`×360、`Experience`×360、`ApparenceModel`×360、`GuidedMissile`×360、`MouvementHandler`×360、`Damage`×32

**Building_FOB_**：`TypeUnit`×23、`Flags`×23、`Position`×23、`Inflammable`×23、`LinkTeam`×23、`Experience`×23、`Building`×23、`Supply`×23、`Capturable`×23、`Damage`×23、`TargetCoordinatorModule`×23、`Visibility`×23、`ScannerConfiguration`×23、`Scanner`×23、`GhostManager`×23、`ApparenceModel`×23、`Halo`×23、`Cadavre`×23、`IAStratModule`×23、`Debug`×23、`Selection`×23、`CompanyUnit`×23、`StateEngine`×23

**Fire_**：`TypeUnit`×8、`Position`×8、`LinkTeam`×8、`FireModule`×8、`ApparenceModel`×8、`FxModule`×8

**Smoke_**：`TypeUnit`×14、`LinkTeam`×14、`Position`×14、`SmokeModule`×14、`ApparenceModel`×14、`FxModule`×10

**OTHER**：`Flags`×5、`Position`×5、`TypeUnit`×3、`Visibility`×2、`ScannerConfiguration`×2、`Scanner`×2、`FireModule`×2、`ApparenceModel`×2、`FxModule`×2、`Label`×1、`GroupModule`×1、`StateEngineGroup`×1、`VictoryPosition`×1、`VictoryCapturable`×1、`SmokeModule`×1

### 4.3 公司：7 基础槽 + 4 扩展

| 基础槽（2,227 家全有） | 类型 / 目标 | 数量 | 作用 / 值 |
|---|---|---:|---|
| `UnitListCompany` | TUnitListCompanyModuleDescriptor（直挂） | 2227 | 编成规模/间距/合并半径；1,520 家公司共用 #58979。T-34 #58979: PorteurDescriptor #81168, CompanyMergeRadius=26000, NbUniteInCompagnieToSpawn=1, NbUniteInCompagnieMax=4, EspaceEntreMembreCompany=4000, CanBeSupplied=True。修改 ToSpawn/Max 会真影响实例生成（rd_mod 歼-20 案）。 |
| `Label` | TModuleSelector→TWargameLabelModuleDescriptor | 2227 | 名称/图标/提示。T-34 #70656→#87907: CompanyName=32280711575, HintToken=935153265904, RTSTexture #94390, NATOTexture #94391, DisplayDescriptor=TRAN[98]。2227/2227 的 CompanyName=单位 NameInMenuToken、HintToken=单位 TypeUnitHintToken（本人重算）。 |
| `StateEngine` | TModuleSelector→TStateEngineModuleDescriptor | 2227 | #58982→#81173（CompanyInit/mode 4，1,948 家）；#77122→#91302（CompanyInit/mode 12，279 家航空连公司）。 |
| `ModernWarfareOrderable` | TModuleSelector→TModernWarfareOrderableModuleDescriptor | 2227 | 24 套命令许可；#58983→#81174 被 875 家使用（T-34 是其一，13 个 True）；航空连用 8 个航空开关的 #91303。仅公司有，地面单位 0。 |
| `GroupableUnit` | TModuleSelector→TGroupableUnitModuleDescriptor | 2227 | #58984→#81175 全公司共用；删槽/共享改动的后果未测（rd_mod FPV 观察到删 GroupableUnit 会崩，引 TCompanyUnit 档）。 |
| `IAStratModule` | TModuleSelector→TIAStratModuleDescriptor | 2227 | #21184→#34723（InitStage=2, ComportementIAStrat=3, Fuite_IAStrat=-26, TypeForPoolSelection=21；全库 52 条引用（本类 26 条，另 26 条来自 TUniteAuSol）；FOB 用 #34316→#47212, TypeForPoolSelection=63）。 |
| `Selection` | TModuleSelector→TSelectionModuleDescriptor | 2227 | #20882→#34432（IsSelectable=True, IsHighlightable=True）；#20882 全库 4,454 引用（2,204 AuSol + 2,250 TUniteDescriptor，含全部 2,227 公司 + 23 FOB）。 |

| 扩展槽 | 类型 | 公司数 | 作用 |
|---|---|---:|---|
| `TargetManager` | TModuleSelector→TTargetManagerModuleDescriptor | 2204 | 非 FOB 公司 2204/2204 全有；#58981→#81172（仅 ControllerName）。FOB 公司 0。 |
| `LinkToDistrict` | TLinkToDistrictModuleDescriptor（直挂） | 372 | #59208，372 家（与单位 GroupeCombat 372 同数同集合体现）；绑定地形区。 |
| `TransporterCompany` | TModuleSelector→TTransporterCompanyModuleDescriptor | 287 | #59376→#81457（285 家）+ #74033→#89634（2 家）；运输连。 |
| `Airplane` | TAirplaneModuleDescriptor（直挂） | 279 | #77121，279 家航空连；航空命令/归场的真实落点（不是飞机本体）。 |

**槽数与分布**：公司 7 槽 23 家（全是 `Company_FOB_*`，无 TargetManager、无 UnitMovingType）、8 槽 1,266 家（7 基础 + TargetManager）、9 槽 938 家（再加 LinkToDistrict / TransporterCompany / Airplane 之一：372/287/279）。合计 2,227。**顺序会变**：`TransporterCompany` 插在 Label 之前，使 Label 变第 3、TargetManager 第 4、Selection 第 9；其他 9 槽公司的 Selection 为第 9，8 槽 T-34 为第 8。按 key，不按索引。

### 4.4 selector vs 直挂（各族的 shape）

- **Company_**：15,853 selector / 2,878 直挂（UnitListCompany 2227 + LinkToDistrict 372 + Airplane 279）；18,731 条边。全部 15,853 个 selector 有 Default、Selection 长度 1、Filter 没有 Descriptor 覆盖（仅条件）。
- **Missile_**：392 selector（Experience 360 + Damage 32）/ 2,520 直挂；2,912 条边。
- **Building_FOB_**：414 selector（18 槽×23）+ 5 个直挂类×23=115（Flags, Position, LinkTeam, Building, Debug）；529 条边。46 个 selector 没有 Default：GhostManager #20877×23（配 #34428 P11=2→TGhostManager #47334 无条件 Default）与 Cadavre #34315×23（配 #47211 P11=1→#58911，无 Default）；其余 368 个 selector 有 Default+1 filter。
- **Fire_**：0 selector / 48 直挂（6 槽×8）。
- **Smoke_**：0 selector / 80 直挂（6 槽×10 + 5 槽×4）。
- **OTHER**：0 selector / 31 直挂（1–5 槽）。

### 4.5 条件门与共享

- **shared_objects**：#47302=ParamId11==1；#47303=ParamId11==2；#47305=OR(#47302,#47303)；#94109=OR(#102816,#47302)（#102816=AND(#47303,#108459(ParamEquals_Boolean ParamId=23)））；#34407=filter(Condition#47302)；#34410=filter(Condition#47305)；#34428=filter(Condition#47303)；#81169/#81171=Label/TargetManager 用 filter；#81171=Condition#47303；#47211/47208=仅 FOB 私有 filter。
- **company_use**：Label 2227 用 filter #81169(Condition #94109) ；TargetManager 2204 与 TransporterCompany 287 用 #81171(Condition #47303)；StateEngine/Orderable/Groupable/IAStrat 各 2227 用 #34410(Condition #47305)；Selection 2227 用 #34407(Condition #47302)。15,853/15,853 个 filter 均无 Descriptor（命中时落回 Default）。
- **fob_use**：TypeUnit #34304/#34407(P11=1)；Inflammable #20863/#34410；Experience #21274/#34407；Supply #34308/#34410；Capturable #21279/#34410；Damage #34309/#34410；TargetCoordinator #20861/#34410；Visibility #34310/#34410；ScannerConfiguration #34311/#34410；Scanner #34312/#34410；GhostManager #20877/#34428(P11=2→#47334，无 Default)；ApparenceModel #34313：Default #47209 + Selection #47208(P11=2→#58908)；Halo #34314/#34410；Cadavre #34315/#47211(P11=1→#58911，无 Default)；IAStrat #34316/#34410；Selection #20882/#34407；CompanyUnit #34317/#34407；StateEngine #20880/#34410。

- **direct_targets**：2,951 个不同目标；其中 2,738 个只被 1 条 TUniteDescriptor 槽引用、213 个被 ≥2 条引用；最大：#20882 Selection selector 2,250（2,227 公司+23 FOB）；#58984 2,227；#58981 2,204；#58982 1,948；#58979 1,520；#58983 875；#20864 383；#21274 383；#59208 372；#102864 360；#59221 349；#102865 328；#102866 328；#59376 285；#77119 279；#77121 279；#77122 279；#77123 279；#102891 277；#74508 247；#59378 183；#59731 142；#74510 122；#20927 117；#21122 107。
- **by_category**：Company_ 2,313 个目标（18,731 边）；Missile_ 446（2,912 边）；Building_FOB_ 89（529 边）；Fire_ 32（48 边）；Smoke_ 50（80 边）；OTHER 27（31 边）。
- **company_examples**：T-34 公司 #53657 的 8 个槽里 Label selector #70656 与 #87907 是私有（入边 1/1）；其余 7 个槽的顶层对象全部共享（6 个 selector + 直挂 UnitListCompany）：#58979 1520、#58981 2204、#58982 1948、#58983 875、#58984 2227、#21184 52（本类 26）、#20882 4454（全库）/2250（本类）。
- **fob_examples**：#20835 的 23 槽。全库入边 >1 的共享对象：Selection #20882(4454)、TargetCoordinator #20861(2227)、LinkTeam #20864(2587)、Inflammable #20863(2227)、Experience #21274(456)、Capturable #21279(92)、GhostManager #20877(2227)、Halo #34314(23)、StateEngine #20880(1948)、IAStrat #34316(46)、Debug #20881(2227)、Flags #34305(23)、Position #34306(23)、Building #34307(23)、Supply selector #34308(23)、Damage selector #34309(23)、Visibility #34310(24)、ScannerConfiguration #34311(23)、Scanner #34312(23)、Cadavre selector #34315(23)。全库入边=1 的私有链：TypeUnit #34304→#47202、ApparenceModel #34313→Default #47209 / FilterDesc #58908、CompanyUnit #34317→#47213、Cadavre FilterDesc #58911。

> 全库 selector 语义（Default / Selection→Filter→Condition / 无 Default 6 个）见 `docs/modules/deep/TModuleSelector.md`。本类的 selector 形态：Missile 392、FOB 414（368 有 Default + 46 无 Default = GhostManager 23 + Cadavre 23）、Company 15,853，全部为 1 个 Selection 元素；Fire/Smoke/OTHER 没有 selector（全直挂）。

---

## 5. 谁引用它 / 它引用谁

### 5.1 入边（3,359 条 / 3,237 个 source / 2,635 个 target）

| 来源.字段 | 边数 | 命中目标 | 说明 |
|---|---:|---|---|
| `TCompanyUnitModuleDescriptor.CompanyDescriptor` | 2,227 | 2,227 个 Company_*（1:1） | 唯一命中全部公司；覆盖 2,204 个 TUniteAuSolDescriptor + 23 个 FOB 单位 |
| `TAmmunition.FireDescriptor` | 568 | 6 个 | Fire_Incendie #34434×523、Fire_NapalmLourd×18、Fire_NapalmBuratino×13、Fire_NapalmLeger×11、Fire_Napalm×2、FireWithHighSpreadProba×1 |
| `TAmmunition.MissileDescriptor` | 360 | 360 个 Missile_*（1:1） | 每个弹药→独立弹体 |
| `TAmmunition.SmokeDescriptor` | 75 | 9 个 Smoke_* | #94451×21、#94132×9、#94220×9、#94377×9、#94234×8、#94209×7、#95156×7、#94363×4、#96847×1 |
| `TLimitationPerUnit.Descriptor` | 56 | 15 个 FOB | SWE 8、Varsovie 10、OTAN 6、NK 5、CHINE 4、CAN/FR/ROK 3、ANZ/DK/JAP/NOR/POL/RFA/UK 2；另有 8 个 FOB 无此入边 |
| `TAllUnits.PlayableUnits[]` | 23 | 23 个 FOB | 总表 2,225 条 = 2,202 AuSol + 23 FOB；FOB 占末尾 indices 2202–2224 |
| `TShowRoomDeckSerializer` #122358 | 26 | 23 个 FOB | OtanUnitIds 17 + PactUnitIds 9；SWE/FIN/YUG 同时在两边 |
| `TFireModuleDescriptor` | 11 | 6 个 | SmokeDescriptor 7 条（5 个目标）+ OverridenSpreadDescriptor 4 条（Fire_Incendie） |
| `TUnitSpawnInfos.Descriptor` | 5 | Building_FOB_OTAN | 5 个 TUnitSpawnInfos 全指它 |
| `TShowRoomNdfDeckPack.MainUnit` | 3 | FOB_NK / FOB_OTAN / FOB_Varsovie | 160 个 DeckPack 中的 3 条 |
| `TModernWarfareUniteDescriptorConstantes` | 4 | UniteGhost / BatimentGhost / FakeTargetInGeoDB / VictoryPoint | 4 个幽灵/胜利点常量 |
| `TUniteDescriptorConstantes.GroupUnitDescriptor` | 1 | WargameGroup #114246 | 组常量 |
| **合计** | **3,359** | **2,635 / 2,641** | 6 个无入边见下 |

**6 个无入边对象**（全是测试/幽灵遗留，不要当模板）：`Fire_FireTest1` #113261、`Fire_FireTest2` #113269、`Fire_FireTest3` #113283、`Smoke_FumiTest1` #113378、`FakeTargetForShowRoom` #115169、`WargameFireForTestIA` #115171。

按族入边：Company_ 2,227；Missile_ 360；Building_FOB_ 113（=23+26+56+3+5）；Fire_ 571；Smoke_ 81；OTHER 7。**没有 TGameplayUnit 这一 NDF 类**（375 类只有 TGameplayArmeArmureContainer、TGameplayTerrain）；运行时 RTTI 有 TCommonGameplayUnitModuleLogic、TCompanyUnitModule、TUnitListCompanyModule 等，它们不是 NDF 引用边。

### 5.2 出边（22,354 条 → 2,974 个不同对象）

- 直接出边 = `Modules` 22,331 条 + `TextureForInterface` 23 条 → TUIResourceTexture（23 个不同）。
- `Modules` 目标：`TModuleSelector` **16,659** + 5,672 条直挂到 22 个描述符类：
  - TUnitListCompanyModuleDescriptor 2,227；TPositionModuleDescriptor 411；TLinkTeamModuleDescriptor 405；TFlagsModuleDescriptor 388；TTypeUnitModuleDescriptor 385；TApparenceModelModuleDescriptor 384；TLinkToDistrictModuleDescriptor 372；TModuleGuidedMissileDescriptor 360；TMouvementHandler_GuidedMissileDescriptor 360；TAirplaneModuleDescriptor 279；TBuildingModuleDescriptor 23；TDebugModuleDescriptor 23；TModuleFxLauncherDescriptor 20；TSmokeModuleDescriptor 15；TFireModuleDescriptor 10；TVisibilityModuleDescriptor 2；TScannerConfigurationDescriptor 2；TModernWarfareScannerModuleDescriptor 2；TWargameLabelModuleDescriptor 1；TGroupModuleDescriptor 1；TStateEngineModuleDescriptor 1；TCapturableModuleDescriptor 1。
- 其余 19 个字段是内联数值/字符串/hash/列表/TRAN 索引；0 条 TUniteDescriptor→TUniteDescriptor 自引用，TModuleSelectorFilter.Descriptor 不指向本类。
- Modules 的 2,951 个目标中 2,738 个只被本类引用 1 次；213 个 ≥2。共用最大：#20882 2,250（本类）/4,454（全库）、#58984 2,227、#58981 2,204、#58982 1,948、#58979 1,520、#58983 875、#20864 383、#21274 383、#59208 372、#102864 360…

---

## 6. 典型对象（全值 / 全链）

### 6.1 T-34 公司 `Company_T34_85M #53657`（TUniteDescriptor）

读链：`Unit_T34_85M #19914`（TUniteAuSolDescriptor）→ `Modules['CompanyUnit']`（0 基第 8 项）= TModuleSelector #28610 → Default #41577 TCompanyUnitModuleDescriptor → `CompanyDescriptor`=**#53657**。

```text
id 53657  class TUniteDescriptor  ClassNameForDebug Company_T34_85M
_ShortDatabaseName  Descriptor_Company_T34_85M
DescriptorId (4×LE u32) = (0, 0, 3, 1827); bytes 00000000 00000000 03000000 23070000
UnitMovingType = 5
props = 5 (DescriptorId, Modules, _ShortDatabaseName, ClassNameForDebug, UnitMovingType)  ← 没有 NameInMenuToken/MotherCountry/Factory/…
```

| # | 槽 | 目标 | 细节 |
|---:|---|---|---|
| 0 | `UnitListCompany` | TUnitListCompanyModuleDescriptor #58979 (直挂; 全库 1520 家共用) | PorteurDescriptor→TGfxDescriptorPorteur #81168; CompanyMergeRadius=26000.0; NbUniteInCompagnieToSpawn=1; NbUniteInCompagnieMax=4; EspaceEntreMembreCompany=4000.0; CanBeSupplied=True |
| 1 | `Label` | TModuleSelector #70656 (Refs=1) → Default TWargameLabelModuleDescriptor #87907 (Refs=1) | Filter #81169: Condition #94109=OR(#102816 AND(#47303,#108459), #47302); #87907: CompanyName=32280711575, HintToken=935153265904, DisplayDescriptor=TRAN[98] MultiRenderTypeMaterialPack_Damage_CampWithDistAttenuation, RTSTexture #94390, NATOTexture #94391, UnidentifiedNATO #94112, UnidentifiedRTS #94113, NATOTextureName='NATO_Armored' |
| 2 | `TargetManager` | TModuleSelector #58981 (Refs=2204) → #81172 TTargetManagerModuleDescriptor | ControllerName=TargetManagerController; Filter #81171: Condition #47303 (P11==2); Default #81172 |
| 3 | `StateEngine` | TModuleSelector #58982 (Refs=1948) → #81173 TStateEngineModuleDescriptor | Filter #34410: Condition #47305=OR(#47302,#47303); InitialStateId='CompanyInit'; StateEngineUpdateMode=4 |
| 4 | `ModernWarfareOrderable` | TModuleSelector #58983 (Refs=875) → #81174 TModernWarfareOrderableModuleDescriptor | Filter #34410 (#47305); 13 True: CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanMoveAndAttack, CanSplitCompany, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport |
| 5 | `GroupableUnit` | TModuleSelector #58984 (Refs=2227) → #81175 TGroupableUnitModuleDescriptor | Filter #34410 (#47305); Default 仅 ControllerName |
| 6 | `IAStratModule` | TModuleSelector #21184 (本类 26 / 全库 52 条引用) → #34723 TIAStratModuleDescriptor | Filter #34410 (#47305); InitStage=2, ComportementIAStrat=3, Fuite_IAStrat=-26.0, TypeForPoolSelection=21 |
| 7 | `Selection` | TModuleSelector #20882 (Refs=4454 全库) → #34432 TSelectionModuleDescriptor | Filter #34407: Condition #47302 (P11==1); IsSelectable=True, IsHighlightable=True |

**共享**：8 槽里 Label selector #70656 / Default #87907 是 T-34 私有（全库入边各 1）；其余 7 槽顶层对象全共享（#58979 1,520、#58981 2,204、#58982 1,948、#58983 875、#58984 2,227、#21184 52（本类 26）、#20882 4,454（全库）/2,250（本类））。

### 6.2 FOB `Building_FOB_ANZ #20835`（23 槽全值）

```text
id 20835  class TUniteDescriptor  ClassNameForDebug Building_FOB_ANZ
DescriptorId (4×LE u32) = (0, 0, 1, 1000)
StickToGround = True
HitRollSizeModifier = 10.0
NameInMenuToken = 67148
Category = 8
TypeForAcknow = 3
MotherCountry = ANZ
MaxPacks = 2
Factory = 3
ProductionPrice = [75, 75, 75, 75, 75]
MaxDeployableAmount = [1, 0, 0, 0, 0]
ShowInMenu = [True, True, True, True, True]
TextureForInterface = → TUIResourceTexture #34318
TextureMotherCountryForInterface = TRAN[74] Components
UnitTypeTokens = [62506242455587, 976660035166, 62506242979595, 976660060122, 4000399501350027, 4000399303472732]
Nationalite = (缺)
Key = (缺)
```

| # | 槽 | 目标 | 细节 |
|---:|---|---|---|
| 0 | `TypeUnit` | #34304 TModuleSelector (Refs=1) → Default #47202 TTypeUnitModuleDescriptor (Refs=1) | Filter #34407 (#47302 P11=1); #47202: TypeUnitValue=1, TypeUnitHintToken=8421560901233333, NameInMenuToken=67148, MotherCountry=ANZ, Filters={1:[2073690441292], 2:[62505953911361,62505953911366,62505953911425], 3:[6 个 token]}. |
| 1 | `Flags` | #34305 TFlagsModuleDescriptor (Refs=23) | InitialFlagSet=[4,10,58,24,43,41,50,53]. |
| 2 | `Position` | #34306 TPositionModuleDescriptor (Refs=23) | InGeoDb=True; ClampInWorld=True; GfxDescriptorPorteur→#18535; Radius=13000.0; AddToHexagonMap=True; PorteurMustBeVisible=True; RelativeScanningPosition=(0,0,520). |
| 3 | `Inflammable` | #20863 TModuleSelector (Refs=2227) → #34415 TInflammableModuleDescriptor |  |
| 4 | `LinkTeam` | #20864 TLinkTeamModuleDescriptor (Refs=2587) |  |
| 5 | `Experience` | #21274 TModuleSelector (Refs=456) → #34811 TModernWarfareExperienceModuleDescriptor (ExperienceGainBySecond=0.1, KillExperienceBonus=2.5) |  |
| 6 | `Building` | #34307 TBuildingModuleDescriptor (Refs=23) | BatimentPaths→#47; Margin=750.0; DistanceToRoad=5000.0; BuildPolicy=1; TypeBatiment=16. |
| 7 | `Supply` | #34308 TModuleSelector (Refs=23) → #47203 TModuleModernWarfareSupplyDescriptor | SupplyCapacity=16000.0; SupplyDescriptor→TModernWarfareSupplyDescriptor #21. |
| 8 | `Capturable` | #21279 TModuleSelector (Refs=92) → #34816 TCapturableModuleDescriptor | RadiusCapture=52000.0. |
| 9 | `Damage` | #34309 TModuleSelector (Refs=23) → #47204 TModernWarfareDamageModuleDescriptor | CommonDamageDescriptor→#58906; MaxDamages=30.0; MaxHPForHUD=30; Experience='Experience'. |
| 10 | `TargetCoordinatorModule` | #20861 TModuleSelector (Refs=2227) → #34412 TTargetCoordinatorModuleDescriptor |  |
| 11 | `Visibility` | #34310 TModuleSelector (Refs=24) → #47205 TVisibilityModuleDescriptor |  |
| 12 | `ScannerConfiguration` | #34311 TModuleSelector (Refs=23) → #47206 TScannerConfigurationDescriptor |  |
| 13 | `Scanner` | #34312 TModuleSelector (Refs=23) → #47207 TModernWarfareScannerModuleDescriptor (VisibilityRollRule→#58907) |  |
| 14 | `GhostManager` | #20877 TModuleSelector (Refs=2227; 无 Default) → Filter #34428 (#47303 P11=2) → Descriptor #47334 TGhostManagerDescriptor |  |
| 15 | `ApparenceModel` | #34313 TModuleSelector (Refs=1) → Default #47209 TApparenceModelModuleDescriptor (GfxDescriptor→#58909, PickableObject=True); Filter #47208 (P11=2) → Descriptor #58908 (GfxDescriptor→#81095, PickableObject=True) |  |
| 16 | `Halo` | #34314 TModuleSelector (Refs=23) → #47210 THaloModuleDescriptor (Depiction→#58910) |  |
| 17 | `Cadavre` | #34315 TModuleSelector (Refs=23; 无 Default) → Filter #47211 (#47302 P11=1) → Descriptor #58911 TModernWarfareCadavreModuleDescriptor (KillAsBatiment=True; CadavreDuration=6.0; FadingDuration=6.0; BatimentShader→#18570) |  |
| 18 | `IAStratModule` | #34316 TModuleSelector (Refs=46) → #47212 TIAStratModuleDescriptor (InitStage=2; TypeForPoolSelection=63) |  |
| 19 | `Debug` | #20881 TDebugModuleDescriptor (Refs=2227) |  |
| 20 | `Selection` | #20882 TModuleSelector (Refs=4454) → #34432 TSelectionModuleDescriptor |  |
| 21 | `CompanyUnit` | #34317 TModuleSelector (Refs=1) → Default #47213 TCompanyUnitModuleDescriptor (Refs=1) → CompanyDescriptor #58912 Company_FOB_ANZ |  |
| 22 | `StateEngine` | #20880 TModuleSelector (Refs=1948) → #34431 TStateEngineModuleDescriptor (InitialStateId=UnitIdle; StateEngineUpdateMode=4) |  |

**23 个 FOB**（`Building_FOB_*`，id #20835–#20857；mother country / Nationalite / Key 的差异）：

| id | ClassNameForDebug | MotherCountry | Nationalite | Key |
|---:|---|---|---:|---:|
| 20835 | `Building_FOB_ANZ` | ANZ |  |  |
| 20836 | `Building_FOB_CAN` | CAN |  |  |
| 20837 | `Building_FOB_CHINE` | CHI | 1 |  |
| 20838 | `Building_FOB_CZ` | TCH | 1 |  |
| 20839 | `Building_FOB_DK` | DAN |  |  |
| 20840 | `Building_FOB_FIN` | FIN | 1 |  |
| 20841 | `Building_FOB_FR` | FR |  |  |
| 20842 | `Building_FOB_HOL` | HOL |  |  |
| 20843 | `Building_FOB_ISR` | ISR |  |  |
| 20844 | `Building_FOB_ITA` | ITA |  | 101 |
| 20845 | `Building_FOB_JAP` | JAP |  |  |
| 20846 | `Building_FOB_NK` | NK | 1 |  |
| 20847 | `Building_FOB_NOR` | NOR |  |  |
| 20848 | `Building_FOB_OTAN` | US |  | 101 |
| 20849 | `Building_FOB_POL` | POL | 1 |  |
| 20850 | `Building_FOB_RDA` | RDA | 1 |  |
| 20851 | `Building_FOB_RFA` | RFA |  |  |
| 20852 | `Building_FOB_ROK` | ROK |  |  |
| 20853 | `Building_FOB_SA` | SA |  |  |
| 20854 | `Building_FOB_SWE` | SWE |  |  |
| 20855 | `Building_FOB_UK` | UK |  |  |
| 20856 | `Building_FOB_Varsovie` | URSS | 1 |  |
| 20857 | `Building_FOB_YUG` | YUG | 1 |  |

23 个 FOB 的其余字段 23/23 相同：`NameInMenuToken=67148`、`ShowInMenu=[true×5]`、`StickToGround=True`、`Category=8`、`TypeForAcknow=3`、`Factory=3`、`HitRollSizeModifier=10.0`、`MaxDeployableAmount=[1,0,0,0,0]`、`MaxPacks=2`、`ProductionPrice=[75×5]`、`UnitTypeTokens=[62506242455587, 976660035166, 62506242979595, 976660060122, 4000399501350027, 4000399303472732]`。`TextureForInterface` 23 个唯一 TUI（#34318…#34406 步进 4）；`TextureMotherCountryForInterface` 23 个不同 TRAN（但对不上国别，见 §12）。

23/23：`TUniteDescriptor.NameInMenuToken = TypeUnit.NameInMenuToken`、`MotherCountry = TypeUnit.MotherCountry`、`UnitTypeTokens = TypeUnit.Filters[3]`；对应 TypeUnit #47202：TypeUnitValue=1、HintToken=8421560901233333、Filters {1:[2073690441292], 2:[62505953911361,62505953911366,62505953911425], 3:[6 token]}。

### 6.3 FOB 的公司 `Company_FOB_ANZ #58912`（7 槽）

只有 4 个核心字段（DescriptorId / _ShortDatabaseName / ClassNameForDebug / Modules），**没有 UnitMovingType、没有 TargetManager**。7 槽：

- `UnitListCompany` → #81099 TUnitListCompanyModuleDescriptor (Refs=23)
- `Label` → #81100 TModuleSelector (Refs=23) → Default #94085 TWargameLabelModuleDescriptor (Refs=1)
- `GroupableUnit` → #58984 TModuleSelector (Refs=2227) → #81175
- `StateEngine` → #58982 TModuleSelector (Refs=1948) → #81173
- `ModernWarfareOrderable` → #81101 TModuleSelector (Refs=23) → Default #94086 TModernWarfareOrderableModuleDescriptor (Refs=1)
- `IAStratModule` → #34316 (Refs=46) → #47212
- `Selection` → #20882 (Refs=4454) → #34432

23 个 `Company_FOB_*` 都是 7 槽公司（#58912–#58978，步进 3）；它们也是 23 个无 UnitMovingType 的公司。

### 6.4 导弹 `Missile_SAM_9M336_salvex3 #94153`（8 槽）

除核心 4 字段外：`NameInMenuToken=15657578('vide')`、`ShowInMenu=[False×5]`；**无** Factory/Country/Price/Token/Texture/CompanyUnit/Selection。

| # | 槽 | 目标 / 值 |
|---:|---|---|
| 0 | `TypeUnit` | #102864 TTypeUnitModuleDescriptor（360 导弹共用；只有 ControllerName+TypeUnitHintToken=15657578，无 TypeUnitValue/Filters） |
| 1 | `Flags` | #102865 TFlagsModuleDescriptor（328 共用；InitialFlagSet 无 57、有 109；具体 [102,24,103,67,109,78]） |
| 2 | `Position` | #102866 TPositionModuleDescriptor（328 共用；Radius=130.0，无 InGeoDb） |
| 3 | `LinkTeam` | #20864 TLinkTeamModuleDescriptor（全库 2587） |
| 4 | `Experience` | #21274 TModuleSelector（456 引用）→ #34811 |
| 5 | `ApparenceModel` | #102867 TApparenceModelModuleDescriptor（私有） |
| 6 | `GuidedMissile` | #102868 TModuleGuidedMissileDescriptor（雷达配置，68 引用；Guidance=1） |
| 7 | `MouvementHandler` | #102869 TMouvementHandler_GuidedMissileDescriptor（15 引用；Maxspeed=780000, ...） |

**32 个反舰 vs 328 个普通**：32 个反舰弹：TypeUnit #102864；Flags #103417（328 个普通用 #102865）；Position #103418（InGeoDb=True）；多 Damage selector；flag 57/109/InGeoDb/Damage 四件齐（32/32）；328 个普通弹：无 flag57、无 InGeoDb、无 Damage、有 flag109（328/328）。32 个名字里有 Missile_Kh35_Sol #94801、Missile_Harpoon_Sol_x4 #97492、Missile_Pinguin 等反舰/岸舰/空舰型。

### 6.5 火 `Fire_Incendie #34434` 与 烟 `Smoke_Fumi152mm #94132`

**Fire_Incendie #34434**（WorldIndex=7；最被引用的火，523 个 TAmmunition.FireDescriptor + 4 个 TFireModule.OverridenSpreadDescriptor）：

| 槽 | 目标 / 值 |
|---|---|
| `TypeUnit` | #47336 TTypeUnitModuleDescriptor（FireTypeUnitController；TypeUnitValue=37；TypeUnitHintToken=139894487969258） |
| `Position` | #47337 TPositionModuleDescriptor（Radius=2600, ClampInWorld=True, GfxDescriptorPorteur #18536, PorteurMustBeVisible=True） |
| `LinkTeam` | #47338 TLinkTeamModuleDescriptor |
| `FireModule` | #47339 TFireModuleDescriptor（InitStage=1, Altitude=5200, TimeToLive=60, TimeBeforeSpreading=10, TimeBeforeSpreadAttempt=2, SpreadProbability=0.25, IsNewFireProbability=0.65, Radius=2600, TimeBetweenBurns=4, AmmunitionForBurn→TAmmunition #59028, SmokeDescriptor→Smoke_FumiIncendie #59029） |
| `ApparenceModel` | #47340 TApparenceModelModuleDescriptor（Depiction→#59030, DefaultVisibility=True, DefaultMultiRenderTypeMaterialPack=TRAN[90]） |
| `FxModule` | #47341 TModuleFxLauncherDescriptor（Handlers→[#59031,#59032], Position=Position, Apparence=ApparenceModel） |

**Smoke_Fumi152mm #94132**（WorldIndex=8；9 个 TAmmunition.SmokeDescriptor）：

| 槽 | 目标 / 值 |
|---|---|
| `TypeUnit` | #102850 TTypeUnitModuleDescriptor（SmokeTypeUnitController；TypeUnitValue=36；HintToken=8953247449173034） |
| `LinkTeam` | #81205 TLinkTeamModuleDescriptor（14 烟共用） |
| `Position` | #102851 TPositionModuleDescriptor（Radius=9100；ClampInWorld=True；GfxDescriptorPorteur #18536） |
| `SmokeModule` | #102852 TSmokeModuleDescriptor（InitStage=1, Altitude=13312, TimeToLive=70, Radius=9100, Terrain→#108467） |
| `ApparenceModel` | #102853 TApparenceModelModuleDescriptor（Depiction→#108468） |
| `FxModule` | #102854 TModuleFxLauncherDescriptor（4 个 handlers；10/14 烟共享） |

第 7 槽之外的共同规律：14 烟里 10 个有 `FxModule`（6 槽），4 个缺（Smoke_FumiIncendie #59029、Smoke_FumiNapalmleger #108760、Smoke_FumiNapalm #108802、Smoke_FumiNapalmlourd #109801 → 5 槽）。8 火全部 6 槽。Smoke 的 TypeUnit 值 36（SmokeTypeUnitController）、Fire 的 TypeUnit 值 37（FireTypeUnitController）。

---

## 7. 怎么用 / 怎么改

【1 先会读链（/unit 对象页 / NDF 编辑都按这个走）】

· 地面 → 公司：Unit_T34_85M #19914（TUniteAuSolDescriptor）→ Modules['CompanyUnit']（0 基第 8 项）= TModuleSelector #28610 → Default=TCompanyUnitModuleDescriptor #41577 → CompanyDescriptor=**#53657 Company_T34_85M**（TUniteDescriptor，只有 5 字段：DescriptorId=(0,0,3,1827)、Modules=8 槽、_ShortDatabaseName='Descriptor_Company_T34_85M'、ClassNameForDebug='Company_T34_85M'、UnitMovingType=5）。

· FOB → 公司：Building_FOB_ANZ #20835 → Modules['CompanyUnit']（0 基第 21 项）→ selector #34317 → TCompanyUnitModuleDescriptor #47213 → CompanyDescriptor=**#58912 Company_FOB_ANZ**（7 槽：UnitListCompany #81099 / Label #81100→#94085 / GroupableUnit #58984 / StateEngine #58982 / ModernWarfareOrderable #81101→#94086 / IAStratModule #34316→#47212 / Selection #20882；无 TargetManager、无 UnitMovingType）。

· 导弹：TAmmunition.MissileDescriptor → Missile_*（如 #94153 Missile_SAM_9M336_salvex3）；它没有 CompanyUnit 入边，不挂在任何单位上。

· 火/烟：TAmmunition.FireDescriptor / SmokeDescriptor（或 TFireModuleDescriptor.SmokeDescriptor / OverridenSpreadDescriptor）→ 对应 Fire_* / Smoke_*。T-34 的 HE 弹药 → FireDescriptor → Fire_Incendie #34434；T-34 没有 Missile/SmokeDescriptor。



【2 新建/克隆一个单位 + 公司（最常用）】

① 从同 archetype 的现成单位起手（T-34 = Unit_T34_85M #19914）。克隆单位、它的 CompanyUnit selector #28610、TCompanyUnitModuleDescriptor #41577、公司 #53657；四件套各得新 GUID（rd_mod Editor.clone 用 sha256(alias)[:16] 自动生成；不要抄旧 DescriptorId）。

② 改公司 `_ShortDatabaseName`='Descriptor_Company_<新后缀>'、`ClassNameForDebug`='Company_<新后缀>'、`UnitMovingType`=单位同值（原版 2204/2204 相等；FOB 公司两边都不写）。若用 rd_mod 的 EXPR 导出，给新单位与新公司各登记 `$/GFX/Everything` 路径（Descriptor_Unit_... 与 Descriptor_Company_...）。

③ 新 selector.Default → 新 TCompanyUnitModuleDescriptor；其 CompanyDescriptor → 新公司。单位 Modules['CompanyUnit'] 指向新 selector。绝不把新单位指向别单位原公司（会共享 Label/ULC/Orderable/StateEngine）。

④ 公司 7 基础槽全部照抄：UnitListCompany（直挂）+ Label / StateEngine / ModernWarfareOrderable / GroupableUnit / IAStratModule / Selection（selector）。非 FOB 公司再加 TargetManager（#58981→#81172，2204/2204）；有运输能力加 TransporterCompany（#59376→#81457，285 家；#74033→#89634，2 家）；有 GroupeCombat 加 LinkToDistrict（直挂 #59208，372 家）；有 AttacheAeroport 加 Airplane（直挂 #77121，279 家）。FOB 公司只有 7 槽，不要强行补 TargetManager。

⑤ 只克隆要改的模块链：selector 克隆时连 Default（及 Selection 的 Filter→Condition/Descriptor，如要改）一起克隆并重指；单改 Default 而 selector 还指旧对象=白改。公司大多数 selector 的 filter 没有 Descriptor 覆盖（15,853/15,853）；所以改 Default 即可改变生效描述符。

⑥ 与单位互校：公司的 UnitMovingType = 单位 UnitMovingType（2227/2227，含 23 对都缺）；公司 Label.CompanyName = 单位 NameInMenuToken（2227/2227）；公司 Label.HintToken = 单位 TypeUnit.TypeUnitHintToken（2227/2227）；公司名后缀 = 单位后缀（Unit_<X>↔Company_<X> 2,204 对；Building_FOB_<X>↔Company_FOB_<X> 23 对）。UnitListCompany 的 NbUniteInCompagnieMax/ToSpawn 会真影响实例生成（rd_mod 歼-20 案：误设 4/4 导致选择时多出机体、切单位仍残留；改回 1/1 后才正常）。



【3 改公司牌面/行为（TCompany 读链上的 8 槽）】

· 名字/图标/标签：公司 Label（TModuleSelector → TWargameLabelModuleDescriptor；T-34 #70656→#87907）：CompanyName=单位 NameInMenuToken、HintToken=单位 TypeUnit.TypeUnitHintToken、DisplayDescriptor=TRAN 98、RTSTexture #94390、NATOTexture #94391、Unidentified 两张、NATOTextureName='NATO_Armored'。公司 Label 是私有链（T-34 的 selector #70656 与 #87907 都只被 1 个对象引用）；在地图标签/卡面所见名字与“单位 NameInMenuToken 还是公司 Label”请用 UD-T1 判读。

· 命令许可：ModernWarfareOrderable（24 套；T-34 公司 #58983→#81174，13 个 True）；StateEngine（#58982→#81173，InitialStateId=CompanyInit，mode=4，1,948 家；#77122→#91302 mode=12 给 279 家航空连公司）；UnitListCompany（合并/间距/初始数与上限/CanBeSupplied；#58979 被 1,520 家共用）；GroupableUnit（#58984，2227 家全挂）；IAStratModule（#21184→#34723，52 家；FOB 用 #34316→#47212）；Selection（#20882→#34432，全库 2250 个 TUniteDescriptor 含 23 FOB + 2227 公司，另 2204 个 TUniteAuSol 也用它）。

· 模块共享：公司模块对象 18,731 条边去重仅 2,313 个对象；#58984 被 2,227 家、#20882 被 2,227 家、#58981 被 2,204 家、#58982 被 1,948 家、#58979 被 1,520 家、#58983 被 875 家、#59208 被 372 家共用。只改这些共享对象会让一片公司一起变；要单改先 clone 整条链。



【4 改 FOB（23 个 Building_FOB_*，以 #20835 FOB_ANZ 为例）】

· 牌面：MaxPacks 2→N；ProductionPrice[0] 是实际价（全 75），[1..4] 本档 75；MaxDeployableAmount=[1,0,0,0,0] 只 Rookie 1 台；ShowInMenu 全 true 只表示 5 档都“显示”，不表示都有量；Factory=3 把卡放后勤页签；MotherCountry 与 TypeUnit.MotherCountry 23/23 相等；UnitTypeTokens 与 TypeUnit.Filters[3] 23/23 相等；HitRollSizeModifier=10.0 是 FOB 独有高值（常规单值 ±0.2）；NameInMenuToken=67148 与 TypeUnit.NameInMenuToken、公司 Label.CompanyName 23/23 相等。改国籍/特化/名字要同步 TypeUnit（Filters、NameInMenuToken、MotherCountry）与 Label，不能只改一处。

· 数值/功能：补给容量在 Supply 槽（#34308→#47203，SupplyCapacity=16000；社区 ModDB 教程就是改这个）；可占领半径在 Capturable（#21279→#34816，RadiusCapture=52000）；耐久在 Damage（#34309→#47204，MaxDamages=30，Common #58906）；建筑放置限制在 Building（#34307，BatimentPaths #47、Margin=750、DistanceToRoad=5000、BuildPolicy=1、TypeBatiment=16）；占地/geo 在 Position（#34306，InGeoDb=True、Radius=13000、AddToHexagonMap=True）；这些都要改就 clone 对应对象。

· FOB 的 23 个槽大多 23 家共用同一对象；**逐 FOB 不同的只有 TypeUnit、ApparenceModel、CompanyUnit 三槽**（2026-12-22 全量重算：TypeUnit selector #34304→#47202，其余 22 家为 #34319/#34323/…/#34403；ApparenceModel #34313→Default #47209 / P11=2 #58908，其余 #34320/…/#34404；CompanyUnit #34317→#47213，其余 #34321/…/#34405）。**23 家共用（同一 id，不能原地改）**：#34305 Flags、#34306 Position、#34307 Building（→TBatimentPaths #47 → ByPass #48/FactoryEntry #49；见 TNdfVectorList 深档）、#34308 Supply selector、#34309 Damage selector、#34310 Visibility、#34311 ScannerConfig、#34312 Scanner、#34314 Halo、#34315 Cadavre selector、#34316 IAStratModule、#20882 Selection、#20861 TargetCoordinator、#20863 Inflammable、#20864 LinkTeam、#21274 Experience、#21279 Capturable、#20877 GhostManager、#20880 StateEngine、#20881 Debug。**注意**：#34315 Cadavre selector 是 23 家共用，其下游 filter/descriptor 也随之共用（旧稿把它当“私有”是误判）。#20835 的 TypeUnit(Default #47202)、ApparenceModel(Default #47209 / P11=2 覆盖 #58908)、Cadavre(P11=1 覆盖 #58911，无 Default)、GhostManager(P11=2 覆盖 #47334，无 Default) 都各有条件分支；改 FOB 的 TypeUnit/外观须连 selector/Filter/Descriptor 一起 clone。

· FOB 的可达性：TAllUnits.PlayableUnits 末尾 23 个（indices 2202–2224）都是 FOB；TShowRoomDeckSerializer #122358 的 OtanUnitIds 17 / PactUnitIds 9 也含全部 23（SWE/FIN/YUG 同时出现在两边）；TLimitationPerUnit 引用 15 个 FOB；TShowRoomNdfDeckPack 只引 NK/OTAN/Varsovie；TUnitSpawnInfos 只引 OTAN。新 FOB 若要像原版一样进牌组，除了公司/TypeUnit 外还要考虑这些 deck/限制表（克隆 FOB 整链时先核对）。



【5 改导弹 / 火 / 烟实体】

· 导弹：克隆 TAmmunition 的 MissileDescriptor 目标（TUniteDescriptor）+ 需要改的模块链，然后把那一个 TAmmunition.MissileDescriptor 指到克隆体；不要原地改（#20864 LinkTeam 360 导弹+23 FOB 共用；#102864 TypeUnit 360 导弹共用；#21274 Experience 383；#102865 Flags/#102866 Position 各 328 共用；#102891 GuidedMissile 277 共用）。想让普通导弹成为可拦截反舰：照 32 个反舰的配置（Flags 加 57/109、Position.InGeoDb=True、加 Damage 槽——32/32 全满足；328/328 是缺 57/InGeoDb/Damage 而保留 109）。不要只加 Damage 就宣称可拦截（WEAPON_TARGET_SYSTEM 说的充分条件未钉死）。

· 火/烟：改 TAmmunition.FireDescriptor/SmokeDescriptor 的指向（弹药的对应字段）或 TFireModuleDescriptor.SmokeDescriptor/OverridenSpreadDescriptor；改弹体本体/模块要 clone 整个 TUniteDescriptor（如 Fire_Incendie 被 523 个弹药引用，任何原地改都会全场串）。火/烟槽里改半径/寿命的是 FireModule/SmokeModule（如 FireModule #47339 Radius=2600、TimeToLive 60；SmokeModule #102852 Radius=9100、TimeToLive 70），不是 TUniteDescriptor 直属字段。导弹/火/烟的“身份”主要靠模块组合，不能只看 TUniteDescriptor 类名——360 导弹、火、烟都是同一个类。

· rd_mod 自建先例：loitering 迫击炮弹体用原生 TUniteDescriptor 生成，带 Damage、Position、Flags、LinkTeam、Experience、TypeUnit、Scanner/ScannerConfiguration、Visibility、ApparenceModel，无 CompanyUnit/Selection/GuidedMissile/MouvementHandler；经 kind=9 的工厂生成，整队归属由 LinkTeam UID 等解决（missile.md §0.22, L873–889）。



【6 编辑器现状（2026-12-21）】data/editor/project.json 只有 units={'Unit_T34_85M'}, modules 206 个, external 仅 3 个（ext_Company_T34_85M、ext_Fire_Incendie、ext_Fire_Incendie_2）。公司 #53657 的 8 个模块 #58979/#70656/#58981–#58984/#21184/#20882 与 FOB 全链一个都不在 project.modules 里，只是 external 名字引用；/unit 当前直接点不到公司/FOB 模块页。要直接用本档案时应等 /unit 把 external/TUniteDescriptor 对象页接出来（对象页=直属属性+模块表）；在它接好前只能在 NDF/rd_mod 里按编号读写。修改 project.json 只是草稿，没有 NDF 写回。



---

## 8. 坑

1. 类 ≠ 用途：TUniteDescriptor 里 360 导弹、23 FOB、8 火、14 烟、2,227 公司、9 幽灵/测试共用一个类。不能用类名判断它是不是“可打的单位”，必须看 Modules 与牌面字段（尤其 FOB 才是可买的牌，Company_ 不是）。
2. 别把公司指向单位或把 CompanyDescriptor 指向 TUniteAuSolDescriptor：2,227/2,227 公司的唯一入边来自 TCompanyUnitModuleDescriptor.CompanyDescriptor，目标全为 TUniteDescriptor；公司字段也没有 NameInMenuToken/MotherCountry/Factory/ProductionPrice/ShowInMenu，这些在单位/TypeUnit 或 Label 上。
3. 单位—公司四件套 1:1：单位 ↔ 私有 CompanyUnit selector ↔ TCompanyUnitModuleDescriptor ↔ 公司，2,227 组全部唯一；克隆单位只复制单位而共用原公司，会让 Label/Orderable/StateEngine/UnitListCompany 共享（TCompanyUnit 档）。
4. 共享是常态：公司 18,731 条槽边只有 2,313 个对象；#58984 被 2,227 家、#20882 被 2,227 家、#58981 2,204、#58982 1,948、#58979 1,520、#58983 875 共用；T-34 的 Label selector #70656/#87907 虽是私有，但 8 槽里另外 7 个槽的顶层对象全是共享的（6 个 selector + UnitListCompany #58979）。原地改共享 = 一片单位一起变，且不一定报错。
5. 克隆 selector 要连 Default（及要改的 Filter→Condition/Descriptor）一起克隆并重指：只 clone Default、selector 仍指旧 Default = 白改；只改 #20882/#58984 等共享 selector = 灾难。T-34 公司 #70656→#87907 是私有链可作模板。
6. 槽按 key 不按索引：公司 7/8/9 槽分布 23/1266/938，9 槽 = 加 TransporterCompany 或 LinkToDistrict/Airplane 不同，槽位顺序会移动（TransporterCompany 公司 Label 第 3、TargetManager 第 4、Selection 第 9；同类 T-34 是第 2/3/8）。改槽请按字符串 key 找。
7. FOB 公司只有 7 槽，没有 TargetManager、没有 UnitMovingType；地面单位公司是 7 基础 + TargetManager（+可选）。不要把一个 archetype 的槽结构硬抄给另一个；FOB 的 23 个 TUniteDescriptor 与 23 个 Company_FOB_* 及 Company_FOB_* 的 7 槽不能混。
8. 公司 UnitMovingType 必须 = 所属单位的 UnitMovingType（重算 2,227/2,227，含 23 对都缺）；不要只改一边。社区 cheat sheet 明确怀疑两栖由 company 模块控制而非 MouvementHandler，改这个字段的后果未测（UD-T2）。
9. FOB 的 23 家共享同一批模块对象：#34305 Flags、#34306 Position、#34307 Building、#34308 Supply selector、#34309 Damage selector、#34310–#34312、#34314 Halo、#34315 Cadavre、#34316 IAStrat、#20863 Inflammable、#20864 LinkTeam、#21274 Experience、#21279 Capturable、#20877 GhostManager、#20861 TargetCoordinator、#20880 StateEngine、#20882 Selection、#20881 Debug 等都有 23 家或全库共享的引用数。只改 FOB 的直属字段不会串；改模块必须 clone。FOB_ANZ 的私有链是 TypeUnit #34304/#47202、Apparence #34313/#47209/#58908、CompanyUnit #34317/#47213、Cadavre FilterDesc #58911。注意 FOB 公司（如 Company_FOB_ANZ #58912）的 Label #81100→#94085 是 23 家共享的，不是 FOB 本体模块。
10. FOB 的 ShowInMenu 全 True 但 MaxDeployableAmount=[1,0,0,0,0]：5 档都“显示”不等于 5 档都有量；MSP 只写 1 台。改 ShowInMenu 或只改 MaxDeployableAmount 一项都看不到完整的效果（UD-T3）。
11. FOB 的同一个显示名有 3 份 67148（TUniteDescriptor.NameInMenuToken、TypeUnit.NameInMenuToken、公司 Label.CompanyName）；MotherCountry 2 份（TUniteDescriptor 与 TypeUnit）；UnitTypeTokens 与 TypeUnit.Filters[3] 23/23 相等。只改一处就会互相打架——改国籍/特化/名字要成套改；用 UD-T1/UD-T4 判读哪个 UI 读哪份。
12. TextureMotherCountryForInterface 不是 TUIResourceTexture 也不是国别旗：23 个 TRAN 串与国别对不上（ANZ→Components、CHINE→Flag_ANZ 等），TUniteAuSol 同名字段也是乱序串。TUIResourceTexture 档引用社区中文教程警告改它会使军械库崩溃；不要改（保留原值）。
13. Nationalite 为空 = NATO，不是“没阵营”；FOB 中 8 个 REDFOR（CHINE,CZ,FIN,NK,POL,RDA,Varsovie,YUG）写 1，其余 15 个不写。不要为了“完整”给 NATO 补 0；它和 String MotherCountry 不是同一层。
14. Key 只有 FOB_ITA #20844 与 FOB_OTAN #20848 是 101；Category=8 只有 FOB。两者都是遗留/弱语义字段，不要复制到其它 FOB/单位或用来做筛选逻辑；TypeForAcknow=3 也是 FOB 专属值，公开枚举表没有它的名字。
15. 导弹不要当可售单位：360 个 Missile_* 的 ShowInMenu 全 false、无 Factory/价格/Country/Token/Texture/CompanyUnit/Selection；它们只有 8/9 槽且类型是 TUniteDescriptor。只有 32 个反舰同时有 Damage+flag57+flag109+Position.InGeoDb；328 个没有 57/InGeoDb/Damage。只加 Damage 不等于可拦截（WEAPON_TARGET_SYSTEM 未给充分条件）。
16. 360 个导弹共享一堆实体：#102864 TypeUnit（360 家）、#20864 LinkTeam（360 导弹+23 FOB）、#21274 Experience（360+23）、#102865 Flags / #102866 Position（各 328）、#102891 GuidedMissile（277）等。改导弹链先确认是不是共享对象；不能只改 TUniteDescriptor 本体直属字段。
17. 火/烟是共用弹药目标：Fire_Incendie #34434 被 523 个 TAmmunition.FireDescriptor 引用（568 条中的 523），Smoke_Fumi155mm #94451 被 21 个 SmokeDescriptor 引用。直接改它们会波及大量弹药；clone TUniteDescriptor + 改单个弹药字段才行。火/烟的数值在 FireModule/SmokeModule 里；Fire/Smoke 的 TypeUnit 值分别是 37/36，且 LinkTeam/Position 的 ControllerName 是变体。
18. 6 个无入边对象（Fire_FireTest1–3 #113261/#113269/#113283、Smoke_FumiTest1 #113378、FakeTargetForShowRoom #115169、WargameFireForTestIA #115171）不是“未用模板”：不要拿它们做新对象；而 3 个 FireTest 与 SmokeTest 自己内部还可能互指（不形成入边）。这 6 个正是全类 2,641−2,635 的差。
19. WorldIndex=7/8/1/9 只是取值分布，官方没有命名表；世界实体分层/排序的语义未解。别改它来“加入菜单/改排序”；TUniteAuSol 没有 WorldIndex，不要与 PositionInMenu 混。rd_mod 的 illumination marker 用 WorldIndex=0 且游戏内可见，说明 0 可能合法，但这不等于任何值都有定义。
20. Metadata 写反：_ShortDatabaseName 对 8 个特殊对象不等于 Descriptor_+ClassName（如 UniteGhost→Descriptor_Unit_Ghost、WargameGroup→WargameModularUnitGroupDescriptor）；不要“修正”这些东西（它们属于原版惯例）；克隆时按同类原值照抄。
21. DescriptorId 是 16 B 不是 u64 数值：4 个 LE u32 结构为 (0, second, kind, seq)，kind 与 6 类吻合（0/1/2/3/4/5）。不要把 kind、seq 当可改写字段来手工拼新 ID；新对象必须新 16B GUID（UD-T8 未测）。
22. TUniteDescriptor 不是“能生成/出场”的保证：TAllUnits.PlayableUnits 的 2,225 条=2,202 AuSol + 23 FOB，缺 2 个 AuSol（Unit_HEMTT_E3 #113400、Unit_Mirage_IIIE2Z_SA #113417）；TShowRoomDeckSerializer 26 条 FOB 覆盖 23 国但有 3 国同时在 Otan/Pact；TUnitSpawnInfos 只引 FOB_OTAN，#ShowroomNdfDeckPack 只引 NK/OTAN/Varsovie，TLimitationPerUnit 只覆盖 15 个 FOB。原型可见性/出场要同时看这些表，不是只看本类。
23. 编辑器现在点不到：project.json 的 units 只有 Unit_T34_85M，external 只有 3 个 TUniteDescriptor 名字桩，没有任何公司模块对象（#58979…）；修改 project.json 也还不会写回 NDF。要改公司/FOB 得等对象页接出或走 rd_mod/Toolkit 的 NDF 写回。
24. 不要拿类 TUniteDescriptorBarycentre 或 TUniteDescriptorConstantes 当本类：它们是另外的类（Barycentre 1 实例；Constantes 3 个引用属性），schema 里只是同名前缀。/全库 375 类扫描按 class_id，不合并。

---

## 9. 证据（全部可回原库复算）

- 类计数（data/ndf/everything.ndfbin，126,019 对象 / 375 类；2026-12-21 用 core/ndf.py + 自写脚本重算）：TUniteDescriptor class 2,641 个对象；schema_reference objects=2641，声明属性 22 个（_ShortDatabaseName, ClassNameForDebug, DescriptorId, Modules, UnitMovingType, NameInMenuToken, ShowInMenu, StickToGround, WorldIndex, Category, Factory, HitRollSizeModifier, MaxDeployableAmount, MaxPacks, MotherCountry, ProductionPrice, TextureForInterface, TextureMotherCountryForInterface, TypeForAcknow, UnitTypeTokens, Nationalite, Key）。
- 六族计数（按 ClassNameForDebug 前缀 + DescriptorId 第 3 个 u32）：Company_ 2,227 (kind=3，id 47327–113258)，Missile_ 360 (2，94153–113238)，Building_FOB_ 23 (1，20835–20857)，Smoke_ 14 (4，59029–113378)，Fire_ 8 (5，34434–113283)，OTHER 9 (0，114233–115188)。2,641 个 ClassNameForDebug 全不重复。
- 字段填充重算：DescriptorId/Modules/_ShortDatabaseName/ClassNameForDebug 2,641；UnitMovingType 2,204 (全 Company_ 非 FOB)；NameInMenuToken & ShowInMenu 383 (23 FOB + 360 Missile)；StickToGround 27 (23 FOB + 4 OTHER)；WorldIndex 27 (8 Fire + 14 Smoke + 5 OTHER)；Category/Factory/HitRollSizeModifier/MaxDeployableAmount/MaxPacks/MotherCountry/ProductionPrice/TextureForInterface/TextureMotherCountryForInterface/TypeForAcknow/UnitTypeTokens 各 23 (仅 FOB)；Nationalite 8 (FOB)；Key 2 (FOB_ITA/FOB_OTAN)。与 schema_reference 的 used/total 全一致。
- 24 个直挂目标类与条数（TUniteDescriptor.Modules + TextureForInterface，共 22,354 条 → 2,974 个不同对象；其中 Modules 22,331→2,951，Texture 23→23）：TModuleSelector 16,659; TUnitListCompanyModuleDescriptor 2,227; TPositionModuleDescriptor 411; TLinkTeamModuleDescriptor 405; TFlagsModuleDescriptor 388; TTypeUnitModuleDescriptor 385; TApparenceModelModuleDescriptor 384; TLinkToDistrictModuleDescriptor 372; TModuleGuidedMissileDescriptor 360; TMouvementHandler_GuidedMissileDescriptor 360; TAirplaneModuleDescriptor 279; TBuildingModuleDescriptor 23; TDebugModuleDescriptor 23; TUIResourceTexture 23; TModuleFxLauncherDescriptor 20; TSmokeModuleDescriptor 15; TFireModuleDescriptor 10; TVisibilityModuleDescriptor 2; TScannerConfigurationDescriptor 2; TModernWarfareScannerModuleDescriptor 2; TWargameLabelModuleDescriptor 1; TGroupModuleDescriptor 1; TStateEngineModuleDescriptor 1; TCapturableModuleDescriptor 1。
- 槽名与结构：Modules 物理类型 = T_LIST(0x11) of T_MAP(0x22)，每个 Map 为 1 个 TableString key → ObjectReference；不是单张 MapList。TUniteDescriptor 40 种槽、22,331 条 Modules 边；TUniteAuSolDescriptor 35 种槽、55,916 条、24–28 槽/单位。共享槽名 23、本类独有 17、仅 AuSol 12（明细见 comparison）。
- 公司槽（2,227 公司 / 18,731 条边 / 2,313 个不同目标）：7 个基础槽全部 2,227（UnitListCompany, Label, StateEngine, ModernWarfareOrderable, GroupableUnit, IAStratModule, Selection）；TargetManager 2,204；LinkToDistrict 372；TransporterCompany 287；Airplane 279；槽数 7:23 / 8:1266 / 9:938。15,853 个 selector（全部有 Default、Selection=1、Filter 无 Descriptor）+ 2,878 个直挂。
- 公司模块共享（TUniteDescriptor 内引用次数）：#58984 2,227；#20882 2,227（全库 4,454，含 2,204 AuSol+2,250 TUniteDescriptor）；#58981 2,204；#58982 1,948；#58979 1,520；#58983 875；#59208 372；#59221 349；#59376 285。T-34 公司 #53657 的 8 槽中私有：Label selector #70656 和 Default #87907（全库各 1 条入边）；其余 7 槽顶层对象共享（6 个 selector + 直挂 #58979）。
- 公司 ↔ 单位一致性（自写脚本沿 CompanyUnit 链）：2,227 个单位→2,227 个不同公司（2204 AuSol + 23 FOB），无孤儿；UnitMovingType 2227/2227 相同（2204 有值全等，23 对都缺）；Label.CompanyName = 单位 NameInMenuToken 2227/2227；Label.HintToken = 单位 TypeUnit.TypeUnitHintToken 2227/2227；名称映射 Unit_<X>→Company_<X> 2204 对 + Building_FOB_<X>→Company_FOB_<X> 23 对。
- FOB 牌面（23 个 23/23 相同）：NameInMenuToken 67148；ShowInMenu [true×5]；StickToGround True；Category 8；TypeForAcknow 3；Factory 3；HitRollSizeModifier 10.0；MaxDeployableAmount [1,0,0,0,0]；MaxPacks 2；ProductionPrice [75×5]；UnitTypeTokens 6 token。不同：MotherCountry 23 个不同值；TextureForInterface 23 个唯一 TUI（34318..34406 步进 4）；Nationalite=1 仅 8 个（CHINE 20837, CZ 20838, FIN 20840, NK 20846, POL 20849, RDA 20850, Varsovie 20856, YUG 20857）；Key=101 仅 ITA 20844, OTAN 20848。23/23 的 TUniteDescriptor.NameInMenuToken=TypeUnit.NameInMenuToken、MotherCountry=TypeUnit.MotherCountry、UnitTypeTokens=TypeUnit.Filters[3]。
- FOB 模块链（#20835）：23 槽；默认 #47202 TypeUnit value=1, Hint=8421560901233333, Filters {1:[2073690441292], 2:[3 年代 token], 3:[6 token]}；Building #34307 (BatimentPaths #47, Margin 750, DistanceToRoad 5000, BuildPolicy 1, TypeBatiment 16)；Supply #34308→#47203 (SupplyCapacity 16000, SupplyDescriptor #21)；Capturable #21279→#34816 (RadiusCapture 52000)；Damage #34309→#47204 (Common #58906, MaxDamages 30, MaxHPForHUD 30)；GhostManager #20877→#34428(P11=2)→#47334（无 Default）；Cadavre #34315→#47211(P11=1)→#58911（无 Default，KillAsBatiment=True, CadavreDuration 6, FadingDuration 6, BatimentShader #18570）；ApparenceModel #34313→Default #47209 / P11=2 #58908。
- FOB 公司（#58912 Company_FOB_ANZ）：只有 4 个核心字段，Modules 7 槽（UnitListCompany #81099、Label #81100→#94085、GroupableUnit #58984、StateEngine #58982、ModernWarfareOrderable #81101→#94086、IAStratModule #34316→#47212、Selection #20882→#34432）；无 TargetManager、无 UnitMovingType。23 个 Company_FOB_*（#58912–#58978，步进 3）恰好是 23 个无 UnitMovingType 的公司；7 槽公司也恰好 23 个。
- 导弹（360）：Module 边 2,912；槽分布 TypeUnit/Flags/Position/LinkTeam/Experience/ApparenceModel/GuidedMissile/MouvementHandler 各 360、Damage 32；目标去重 446。360/360 被 TAmmunition.MissileDescriptor 1:1 引用。自算四元组：32 个 (Damage,flag57,flag109,InGeoDb)=(T,T,T,T)，328 个=(F,F,T,缺)。Missile #94153 8 槽：TypeUnit #102864（360 共用，只有 HintToken=15657578）、Flags #102865（328 共用）、Position #102866（328 共用，Radius 130）、LinkTeam #20864（2587）、Experience #21274→#34811、ApparenceModel #102867（私有）、GuidedMissile #102868（68 引用）、MouvementHandler #102869（15 引用）。
- 火/烟（Fire 8 + Smoke 14）：Fire 6 槽全 8 个；Smoke 6 槽 10 个 / 5 槽 4 个（缺 FxModule：Smoke_FumiIncendie #59029 + 3 个 FumiNapalm*）。WorldIndex：Fire 全 7、Smoke 全 8；OTHER 中 WargameFireForTestIA/HighSpread=7，WargameSmokeForTestIA=8，WargameGroup=1，VictoryPoint=9。TAmmunition.FireDescriptor 568→6 目标（#34434 523、#100861 18、#94874 13、#94570 11、#95915 2、#115188 1）；SmokeDescriptor 75→9；MissileDescriptor 360→360。TFireModuleDescriptor → 11 条 6 目标。
- 入边扫描（全部对象所有 props 递归 List/Map/MapList）：3,359 条 / 3,237 source objects / 2,635 distinct targets；分类明细见 relations.referenced_by。关键源：TCompanyUnitModuleDescriptor 2,227 条全部 → Company_*（每个 target 1 条）；TAmmunition 1,003 条/935 个弹药对象→375 个目标；TLimitationPerUnit 56→15 FOB；TAllUnits.PlayableUnits 23（全 FOB，indices 2202–2224，总 2225=2202 AuSol+23 FOB）；TShowRoomDeckSerializer #122358 26→23 FOB（Otan 17/Pact 9，SWE/FIN/YUG 双列）；TFireModuleDescriptor 11；TUnitSpawnInfos 5→FOB_OTAN；TShowRoomNdfDeckPack 3→NK/OTAN/Varsovie；常量 4+1。
- 无入边 6 个：Fire_FireTest1 #113261、Fire_FireTest2 #113269、Fire_FireTest3 #113283、Smoke_FumiTest1 #113378、FakeTargetForShowRoom #115169、WargameFireForTestIA #115171。2,635 = 2,641−6。其余 2,635 全部至少 1 条入边。
- DescriptorId 结构（自写 4×LE u32）：2,641/2,641 第 1 项=0；第 3 项分配 {0:9,1:23,2:360,3:2227,4:14,5:8} 与六族一一对应；第 2 项多数 0 但有 1–14；第 4 项 1–4102 只有 1,520 个不同值；全 16 字节 2,641 个全不同。T-34 公司 (0,0,3,1827)、FOB_ANZ (0,0,1,1000)、FOB_CAN (0,0,1,1001)。
- 编辑器实测：data/editor/project.json = {meta, modules:206, units:{Unit_T34_85M}, external:3}；TUniteDescriptor 仅 3 个 external 名桩 ext_Company_T34_85M / ext_Fire_Incendie / ext_Fire_Incendie_2；搜索 #58979/#70656/#58981/#58982/#58983/#58984/#21184/#20882/#34304/#47202/#34307/#34317/#47213 在 project.json 全 0 命中。
- 社区/Toolkit 核对：units.md 'Deck tab (Factory)'、'Country / side'、'Target-size contribution (HitRollSizeModifier)'；decks.md 'Card limit (MaxPacks)'、'Availability (MaxDeployableAmount) Rookie..Elite'、'Visible levels (ShowInMenu)'、'Price (ProductionPrice) first entry'、'Specialization tags (UnitTypeTokens)'；TK3600 cheat sheet：ShowInMenu→True + UnitTypeTokens + TTypeUnit.Filters 4 轴恢复隐藏单位；CompanyUnit>CompanyDescriptor>Modules 加 TransporterCompany，Label>IsTransporter；'deck categories 3-LOG ... 13-SUP'；'amphib not controlled by mouvementhandler, but in company module?'；Factory 3 LOG。
- rd_mod 证据：DATA_MODEL.md L56/78–115/217/228–236（2,641 TUniteDescriptor、52 槽、GuidedMissile 360、Airplane 279 为航空连、Building 23 FOB、Smoke/Fire 实体作用）；WEAPON_TARGET_SYSTEM.md L12–26/51–95（360 导弹 8 槽/32 反舰四件套/109 与 57/InGeoDb/Damage）；missile.md L856–901（loitering 用原生 TUniteDescriptor，必须带 LinkTeam/Experience，不带 Company/Selection/GuidedMissile；首次崩溃 EAX=0、经验初始化按公司 UID 解析失败，后改 kind=9+LinkTeam UID）；FPV.md L12（company 是 TUniteDescriptor / vtable 19A8CC8 的内部容器）；2026-12-08-model-refinement.md L116–118（J-20 公司 UnitListCompany 的 ToSpawn/Max=4 导致多机体，改回 1/1 恢复）。
- RTTI（archive/shelved/reverse_engineering/re_rtti.txt）：L6405/6406 TUniteDescriptor/TUniteAuSolDescriptor；L6825 TCommonGameplayUnitModuleLogic；L8448/8451 TCompanyUnitModule/TCompanyUnitModuleDescriptor；L9179–9184 TUnitListCompanyModuleDescriptor/TUnitListCompanyModule/IATo3D；L14037 TModernWarfareUnitLogicUnitListCompanyModuleData。无 TGameplayUnit NDF 类（schema_classes 375 只含 TGameplayArmeArmureContainer、TGameplayTerrain）。

---

## 10. 来源（查过的）

- docs/modules/DEEP_PLAN.md §2（深度档案字段/验收标准）
- data/reports/schema_reference.json → TUniteDescriptor（objects=2641，22 props，used/total）与 TUniteAuSolDescriptor（objects=2204，35 props）对照
- data/ndf/everything.ndfbin（1,578,004 B；375 类 / 126,019 对象）用 core/ndf.py、core/ndf_explore.py 及本轮 %TEMP% 只读脚本全库重算（所有计数/入边/出边/共享/字段分布）
- docs/modules/00-overview.md §2（T-34 25 条模块表）、§3 结论 1/4/12（共享/双写/数量）
- docs/modules/05-identity-logic.md §TCompanyUnitModuleDescriptor（L67–81）、§TModuleSelector（L216–251）、§TTypeUnitModuleDescriptor、§TModernWarfareOrderable、§TStateEngine、§TSelection
- docs/modules/06-misc.md（TModuleSelector GhostManager/Cadavre L89/112–114、Supply L200–215、Capturable L221–231）
- docs/modules/deep/TCompanyUnitModuleDescriptor.json/.md（2,227 四件套、公司 8 槽、Label/ULC/Orderable/StateEngine 快照、rd_mod 公司可写/克隆证据）
- docs/modules/deep/TModuleSelector.json/.md（selector 语义、无 Default 6 个、4,927/3,741 等 filter 统计）
- docs/modules/deep/TTypeUnitModuleDescriptor.json/.md（4,457 拆分、FOB TypeUnit #47202 的 Filters、UnitTypeTokens 7 种特化）
- docs/modules/deep/TApparenceModelModuleDescriptor.json/.md（FOB ApparenceModel 两个变体、23 个 FOB 均 2 模块）
- docs/modules/deep/TAmmunition.json/.md（FireDescriptor 568 / MissileDescriptor 360 / SmokeDescriptor 75 的分布；32 反舰）
- docs/modules/deep/TBlindageProperties.md、TArmorDescriptor.md、TModernWarfareDamageModuleDescriptor.md（FOB #34309→#47204→#58906→#81094→#94080 与 32 反舰 Damage 链）
- docs/modules/deep/TModernWarfareExperienceModuleDescriptor.md（383 有 Experience=383 有 ShowInMenu；ShowInMenu 全 false 导弹）
- docs/modules/deep/TUIResourceTexture.md L265–272、L336（TextureMotherCountryForInterface 警告；社区中文教程）
- docs/modules/deep/TInflammableModuleDescriptor.md L82–114（WorldIndex=7/8 火烟计数）
- docs/modules/deep/TLinkTeamModuleDescriptor.md L170、L184（导弹/火烟 LinkTeam、WorldIndex=0 的 illumination marker 先例）
- docs/modules/deep/TStateEngineModuleDescriptor.md L201（WargameGroup 双槽）
- docs/modules/deep/ 同批已存在档案全文检索：TCompanyUnitModuleDescriptor、TModuleSelector、TTypeUnitModuleDescriptor、TAmmunition、TApparenceModelModuleDescriptor、TBlindageProperties、TArmorDescriptor、TModernWarfareExperienceModuleDescriptor、TModernWarfareDamageModuleDescriptor、TUIResourceTexture、TInflammableModuleDescriptor、TLinkTeamModuleDescriptor、TStateEngineModuleDescriptor 等；TBuilding/TSmoke/TFire 无单列时以 NDF 真值
- docs/UNIT_AUTHORING_GUIDE.md L193–196、L201–244、L510–549、L601（TUniteAuSolDescriptor/TUniteDescriptor 一句话、T-34 槽表）
- docs/NDF_DATA_GRAMMAR.md L214–224（T-34 字段例）、§4.5 TypeForAcknow（L340–365）、§4.6 UnitTypeTokens 7 token（L395–420）、§4.7 Factory 9 页签
- docs/UNIT_SCHEMA.md L175/179/189（TAmmunition 三个 Descriptor 字段）、L284（TUniteDescriptor 2641/22 行）、L447（TModularUnitDescriptor）
- docs/SCHEMA_AUDIT.md L16/L72/L285–340（TypeForAcknow 值、UnitTypeTokens 分布、Category）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md（Identity/Deck tab/Country/HitRollSizeModifier）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md（MaxPacks/MaxDeployableAmount/ShowInMenu/ProductionPrice/UnitTypeTokens）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md（搜索 experience/unit type，未给 TUniteDescriptor 专属字段）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md L56、78–115、217、227–236（TUniteDescriptor 2,641、52 槽与 GuidedMissile/Airplane/Building/Smoke/Fire/Company）
- archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md L12–26、51–95（导弹 360/32 反舰/flag 57/109/InGeoDb/Damage）
- archive/research/rd_mod-src/missile.md L856–901（loitering 原生 TUniteDescriptor 生成与崩溃修复）
- archive/research/rd_mod-src/development/docs/FPV.md L12（TUniteDescriptor / vtable 19A8CC8；company 内部容器）
- archive/research/rd_mod-src/development/logs/2026-12-08-model-refinement.md L116–118（UnitListCompany ToSpawn/Max=4 的 J-20 多机体事故）
- archive/shelved/reverse_engineering/re_rtti.txt L6405–6406、L6825、L8448–8451、L9179–9184、L14037（TUniteDescriptor/TUniteAuSolDescriptor/TCommonGameplayUnitModuleLogic/TCompanyUnitModule/TUnitListCompanyModule 等）
- data/editor/project.json（units/modules/external 的实测；TUniteDescriptor 仅 3 个 external 名字桩，无公司模块）
- 社区：https://www.moddb.com/mods/soubi4 —— 2016《The modding suite for WARGAME RED DRAGON》教程：在 everything.ndfbin 找 TModuleModernWarfareSupplyDescriptor，改 FOB 的 SupplyCapacity=16000→99999（说明 FOB 数值改在 Supply 模块，不在 TUniteDescriptor 直属字段）；已 fetch
- 社区：https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets —— TUniteAuSolDescriptor ShowInMenu→True + UnitTypeTokens + TTypeUnit filters 4 轴；CompanyUnit>CompanyDescriptor>Modules>TransporterCompany/Label IsTransporter；deck categories 3=LOG…13=SUP；'amphib not controlled by mouvementhandler, but in company module?'；已 fetch
- 社区：https://github.com/mathieujaumain/IrisZoomDataAPI —— 文档示例路径 'TUniteDescriptor > Modules.WeaponManager.Default.Turrets...'（证明 TUniteDescriptor 是含 Modules 的通用单位类；这是 Act of Aggression 的示例，只作 API 佐证）
- 社区：https://www.codeprj.com/zh/blog/d439431.html 《戰爭游戲紅龍修改手冊》—— 搜索摘要：ShowInMenu 第一项 False→True，再套同型 TypeUnit 恢复隐藏单位（web_fetch 超时，仅搜索摘要可读）
- 社区：https://download.csdn.net/download/weixin_35747785/86353713 《红龙修改数据文档 v2.81》—— 搜索结果摘要列 '458（MaxDeployableAmount）单位等级与数量'（未下载，仅搜索摘要）
- web_search（2026-12-21）关键词："TUniteDescriptor" Wargame Red Dragon / Building_FOB modding / MaxPacks ShowInMenu MaxDeployableAmount UnitTypeTokens —— 没有字段级 TUniteDescriptor 英文教程；命中 Act of Aggression 的 TUniteDescriptor 结构帖、ModDB FOB supply 教程、TK3600 cheat sheet、IrisZoomDataAPI。未发现 TUniteDescriptor.Field 的官方文档。

---

## 11. 实验规格（全部 `not_run`，由 lead 统一测试通道执行）

| id | 状态 | 做什么 | 判读 / 结果 |
|---|---|---|---|
| UD-T1 | `not_run` | 公司 Label vs 单位名/提示的读取权：克隆 Unit_T34_85M #19914 + CompanyUnit selector #28610 + TCompanyUnitModuleDescriptor #41577 + Company_T34_85M #53657（保留共享 filter #34407）。三份独立克隆：A 只把公司 Label（clone #70656→#87907）的 CompanyName 改成另一可见单位的 NameInMenuToken，HintToken 改成另一 Hint；B 只改单位 NameInMenuToken 与 TypeUnit.NameInMenuToken；C 只改公司 Label.CompanyName（对照 A）。分别看军械库卡名、悬停、地图标签、单位信息面板。原版对照。 | not_run（未启动游戏）。判读：若卡名/面板跟 unit.NameInMenuToken/TypeUnit 而地图标签跟公司 Label.CompanyName → 二者作用域不同；若改 Label 无变化 → 需要看哪份才是权威；预期 2227/2227 全等所以原版看不出来，只能靠 `UD-T1` 分叉。 |
| UD-T2 | `not_run` | 公司级 UnitMovingType 是否被引擎读取：克隆 T-34 单位+公司整链。A 只把公司 #53657.UnitMovingType 5→9（或 1、6），单位本体/MouvementHandler 不动；B 反向只改单位 UnitMovingType（同时看 MouvementHandler 是否要求同步）。进遭遇战看编队面板、移动速度、两栖过河/上船、命令按钮、是否报错；原版对照。 | not_run（未启动游戏）。判读：若只改公司就改变编队速度/两栖门槛或造成异常 → 公司 UnitMovingType 有独立作用（社区 cheat sheet 怀疑两栖由 company 模块控制）；若完全无感 → 仅编队/显示用途。不得拿它替代单位移动处理器。 |
| UD-T3 | `not_run` | FOB 牌面四组字段的独立效果（每次只改一组，克隆 FOB #20835 + 公司 #58912/CompanyUnit 链）：A MaxPacks 2→4；B ProductionPrice 只改 [0] 75→100（再另做一份只改 [1..4]）；C MaxDeployableAmount [1,0,0,0,0]→[2,2,2,2,2]；D ShowInMenu 全 true→[true,false,false,false,false]；E Factory 3→9（看页签）。进牌组编辑器/军械库看可带卡数、价格、每档可用数、可见等级、页签。 | not_run（未启动游戏）。判读：A 卡数按 MaxPacks 变；B 只有 [0] 是实际价（其余无感或为档位价）；C/D 同看才看经验档；E 页签 3→9。 |
| UD-T4 | `not_run` | FOB 三份名字/两份国籍的读取权 + TextureMotherCountryForInterface 不可动：克隆 Building_FOB_ANZ #20835 + 公司链。A 只改 TUniteDescriptor.NameInMenuToken 67148→另一 FOB 之外的有效名 hash；B 只改 TypeUnit.NameInMenuToken；C 只改公司 Label.CompanyName；分别看军械库卡名与地图标签。D 只改 TUniteDescriptor.MotherCountry（ANZ→CAN）而不改 TypeUnit.MotherCountry，看卡面旗帜/牌组归属哪边。E（隔离/可回滚）克隆 FOB 与它的一条共用 Texture 链，只换 TextureMotherCountryForInterface 的 TRAN（如 74→82），看军械库是否崩/贴图怎么变（保留恢复副本）。 | not_run（未启动游戏）。判读：三份名字谁是卡名、谁是地图标签/提示；D 判定国家是否读 TUniteDescriptor 还是 TypeUnit；E 验证 TextureMotherCountry 的改动风险（现有 TUI 档警告会崩军械库）——若崩，确认只可保留原值。 |
| UD-T5 | `not_run` | FOB 的 HitRollSizeModifier=10.0：克隆 FOB_ANZ 整链两份，A 原 10.0；B 只改为 0.05（或 0）。同一武器/距离对 FOB 打固定多发（如 T-34 85M 主炮 100 发），统计命中率/伤害；再各做 10 次重复。 | not_run（未启动游戏）。判读：若 B 命中率显著低于 A，证明该字段真实参与命中，量级按公式未知；若两者相同，可能是 10.0 被 clamp 或另有分支。 |
| UD-T6 | `not_run` | 把普通导弹变成可拦截反舰的成套条件（或反之）：在一次性副本克隆 Missile_SAM_9M336_salvex3 #94153 及其链；A 加 Damage 槽（clone 自 #94801 的 Damage selector/描述符）、B 只给 Flags 克隆加 57、C 只把 Position #102866 克隆为 InGeoDb=True、D A+B+C 全做。把对应 TAmmunition.MissileDescriptor 指向克隆体；在防空/反舰测试场景看是否被 CIWS/SAM 当弹丸目标、是否被拦截、日志有无异常。 | not_run（未启动游戏）。判读：确认 32 个反舰的 (Damage, flag57, flag109, InGeoDb) 四件套是必要/充分还是仅相关；预期四件套齐才走弹丸目标通道（WEAPON_TARGET_SYSTEM 的未钉死点）。不改原 32 个/328 个任何对象。 |
| UD-T7 | `not_run` | 烟/火实体是“弹药字段指向的数据载荷”：克隆一个带烟弹的发射单位/弹药（如 152mm 烟弹 TAmmunition #85771 的 SmokeDescriptor→Smoke_Fumi152mm #94132），把克隆弹药的 SmokeDescriptor 改指 Smoke_Fumi203mm #94234（或克隆的 152mm 但改 SmokeModule.Radius=9100→15000、TimeToLive 70→20）；发射后测落点烟幕半径、持续时间、是否按新实体/模块生效。火同理：克隆一个只改 FireDescriptor→Fire_NapalmLeger。 | not_run（未启动游戏）。判读：烟/火的几何/寿命由 TUniteDescriptor 的 SmokeModule/FireModule 决定；只改 TAmmunition.SmokeDescriptor 指针就换整套效果 → 证明 TUniteDescriptor 是世界特效的数据载体（弹药/开火模块只是引用者）。 |
| UD-T8 | `not_run` | DescriptorId 重复与克隆命名底线：克隆 T-34 公司链并新生成 GUID（纳入 A：新 16B 随机；B：故意复制 #53657 的 16B；C：仅改 _ShortDatabaseName 不改 ClassNameForDebug 的混合；D：只改 DescriptorId 的 seq 手工递增）。把克隆公司接入 T-34 克隆（只改 CompanyDescriptor 指向它）后进游戏加载/军械库/战斗，看 4 份分别是否稳定、报错、串数据或被日志拒绝。另核对二进制里 B 是否只在内存撞表。 | not_run（未启动游戏，可能崩/需回滚）。判读：A 应正常（唯一）；B 若冲突说明 DescriptorId 是硬键，若无事说明有容错——二者都说明不能拿旧 ID；C/D 检查 _ShortDatabaseName/ClassName/导出路径是否影响加载。 |
| UD-T9 | `not_run` | WorldIndex 的合法值/作用：在一次性副本里克隆 Fire_Incendie #34434 及其链（含 clone 弹药引用或用新弹药指向它），A 原 WorldIndex=7；B 克隆改 WorldIndex=8；C 改 0；D 删该字段。在可控场景放火/打烟看渲染层、是否仍可被 Mouse/脚本当火、排序/遮挡/搜索是否变化。 | not_run（未启动游戏）。判读：确认 7/8 是否就是火/烟世界层；0 是否合法（rd_mod illumination marker 先例）；删字段的回退未知。 |

---

## 12. 未决问题 / 不确定项

1. TextureMotherCountryForInterface 到底是什么：字段名/schema 是“卡片国旗贴图”，但 23 个 FOB 的 TRAN 串与国别逐一对不上（ANZ→Components、CHINE→Flag_ANZ、OTAN→Flag_URSS 等），TUniteAuSol 同名字段也是同类乱序。它是 2014 遗留的 trans 引用/占位，还是读法/表索引另有门道？为何改它会崩军械库（TUI 档引用社区）？未知。
2. WorldIndex 的值语义/完整合法集合未知：7=火、8=烟、1=WargameGroup、9=VictoryPoint 是分布推断；0（rd_mod illumination marker）可能合法；是否还有 2–6/10+？删掉字段/改值会怎样？无官方文档。
3. TypeForAcknow=3 的兵种大组名未知：3 只出现在 23 FOB，公开表只列 16/101/105/108/109/119/123/125；它对确认音/界面有什么用？
4. Category=8 的语义未知（仅 FOB）：schema 说“遗留无规律”；是建筑/防御分类吗？改了有影响吗？
5. Key=101 为什么只在 FOB_ITA #20844 与 FOB_OTAN #20848？同库其他单位 Key 也不统一；无文档，疑为旧遗留/模板复制痕迹。
6. FOB 的 HitRollSizeModifier=10.0 的量级与公式：社区只给普通单位 -10%～+5% 的旧手册档，10.0 是否被夹到某上限、是否仅对直射/炮击/所有命中都生效，未测（UD-T5）。
7. FOB 的 ShowInMenu 全 true 但 MaxDeployableAmount 仅 Rookie=1：为何显示 5 档而 4 档 0 可用？UI 怎么处理“可见但 0 可用”的档位？
8. FOB 的 ProductionPrice 5 项全是 75：首项是卡价（decks.md）；其余 4 项是占位/档位价？地面单位余项常见 15，这里为何 75？只改 [0] 够不够？
9. UnitMovingType 放在公司上的真实作用：它 2,204 个公司全写并与单位值完全相等；公司没有 MouvementHandler。社区 cheat sheet 把两栖归到 company 模块，故公司级此字段可能影响两栖/编队；未实机（UD-T2）。它和单位的 UnitMovingType 谁实际被读？
10. DescriptorId 的 4×u32 里第 2 项（多为 0，也有 1–14）和第 4 项（1–4102，只有 1520 个不同值）分别是什么？是否国家/单位索引/表内序号？复制同一 ID 或只改 seq 会怎样（UD-T8）？
11. TUniteDescriptor 与 TUniteAuSolDescriptor 在 C++ 里是同一继承树、vtable 不同（19A8CC8 vs ?），还是仅 NDF 类型名？NDF 无继承声明；两种类 21 个同名字段是复制/模板产物还是共享基类属性？
12. 6 个无入边对象（FireTest1–3、SmokeTest1、FakeTargetForShowRoom、WargameFireForTestIA）原版为什么保留？是开发者调试残留、加载器按名找，还是只是无法从 NDF 引用？
13. 328/360 导弹没有 Damage/flag57/InGeoDb 是否就是“不可被拦截”的充分条件，还是仍受武器/目标类型/代码分支影响？只加 Damage 是否足够（UD-T6）？32 个反舰的 flags 具体含义（除 57/109 外）未全解。
14. FOB 的 23 个模块里共用与私有的边界是按国家/加载批次生成的吗？为什么有的 selector 私有（TypeUnit #34304、Apparence #34313、CompanyUnit #34317）而多数模块 selector 共享（Experience #21274、Halo #34314、StateEngine #20880）？是否与每个 FOB 的 Apparence 不同有关？
15. TUniteDescriptor.NameInMenuToken/TypeUnit.NameInMenuToken/公司 Label.CompanyName 同为 67148 时到底谁主卡面、谁主地图标签？UD-T1/UD-T4 尚未跑。
16. TAllUnits.PlayableUnits 全表 2,225 条含 23 FOB 但缺 2 个 TUniteAuSol（Unit_HEMTT_E3 #113400、Unit_Mirage_IIIE2Z_SA #113417）；TShowRoomDeckSerializer 的 26 条 FOB 中有 3 国同时在 Otan/Pact。这些列表的生成规则/重复语义不明；改 FOB 时要保持哪些列表一致，未测。
17. 国家/阵营层面：TUniteDescriptor.MotherCountry 与 TypeUnit.MotherCountry 23/23 相同，但 Nationalite 仅 8 REDFOR 写 1、15 NATO 不写；MotherCountry 与 Nationalite 谁被用于颜色/牌组/UI 的哪一层？未测。
18. TUniteDescriptor 的通用字段（ShowInMenu 等）对导弹设为 true 会不会让引擎把导弹当卡（没有 Factory 等）而出错？未测，不建议。
19. 56 条 TLimitationPerUnit 只连 15 个 FOB（另有 8 个 FOB 无限制）；它是卡组数量上限的作用点吗？为什么 3 个 FOB 进 ShowRoomNdfDeckPack、5 条 TUnitSpawnInfos 只指 OTAN？这些表与 TUniteDescriptor 的哪层玩法是强绑定，未知。

---

## 13. 数字速查

| 指标 | 值 |
|---|---:|
| `objects` | 2641 |
| `declared_props` | 22 |
| `full_core_props` | 4 |
| `subcategories` | Company_=2227, Missile_=360, Building_FOB_=23, Smoke_=14, Fire_=8, OTHER=9 |
| `module_edges` | 22331 |
| `module_selectors` | 16659 |
| `module_direct` | 5672 |
| `distinct_module_targets` | 2951 |
| `outbound_edges` | 22354 |
| `outbound_distinct_targets` | 2974 |
| `inbound_edges` | 3359 |
| `inbound_source_objects` | 3237 |
| `targets_with_inbound` | 2635 |
| `unreferenced` | 6 |
| `slot_names` | 40 |
| `shared_slot_names_with_AuSol` | 23 |
| `companies_total` | 2227 |
| `companies_with_TargetManager` | 2204 |
| `companies_with_LinkToDistrict` | 372 |
| `companies_with_TransporterCompany` | 287 |
| `companies_with_Airplane` | 279 |
| `fob_total` | 23 |
| `missile_total` | 360 |
| `missile_anti_ship` | 32 |
| `TUniteAuSol_count` | 2204 |
| `TUniteAuSol_props` | 35 |
| `TUniteAuSol_slots` | 35 |
| `TUniteAuSol_module_edges` | 55916 |

> 本地档案只读分析；没有改 NDF、没有启动游戏。所有 `tests` 是待执行的实验规格（`not_run`）。
