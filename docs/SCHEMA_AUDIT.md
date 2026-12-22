# 数据语法自动审计

> 由 `python core\schema_audit.py` 自动生成，请勿手改。

数据库：375 类 / 1996 属性 / 30362 字符串 / 126019 对象；本地化：us 的 325 个 .dic、11992 个哈希键。


## 0. 结论摘要

| 项 | 状态 | 结论 |
|---|---|---|
| 单位职能 `TypeUnitValue` | ✅ 已解 | 33 个值，名称经 `.dic` 解出 |
| 弹种 `Arme` | ✅ 已解 | 55 个值 → 弹种名 |
| 模块条件系统 | ✅ 已解 | 6 个条件对象、2248 个过滤器 |
| 声音 `.ol/.ogg/.wav` → `.ess` | ✅ 已解 | 覆盖率 100.0% |
| 语音枚举 `AcknowUnitType`/`TypeForAcknow` | ✅ 已解 | 类型 26 个、动作 4 个；兵种大组 8 个 |
| TRAN vs `.dic` | ✅ 已解 | TRAN 是标识符表，人类文本走 `.dic` |
| `.spk` 分类 | ✅ 已解 | stub=69, mesh=11, skeleton=4 |
| `Category` | ✅ 已解（社区） | 1–6 的遗留字段：社区手册明确写“看不出规律、可忽略”，引擎不使用；本地数据也印证（无 4、成员混杂） |
| `UnitTypeTokens` | ✅ 已解 | = 模块 `Filters[3]`；7 个 token 对应 7 种特化（装甲/机械化/摩托化/支援/空降/陆战队/海军牌组） |
| `Nationalite` | ✅ 已解 | 常量 1，不是国家判别字段 |

## 1. 枚举字段

### 1.1 单位职能 `TypeUnitValue`（经 TypeUnitHintToken 查 .dic）

| 值 | 名称 | 数量 |
|---|---|---|
| 1 | F.O.B. | 23 |
| 2 | Main Battle Tank | 394 |
| 3 | Main Battle Tank Prototype | 14 |
| 4 | Cavalry Tank | 54 |
| 6 | Tank Destroyer Prototype | 12 |
| 7 | Armored recon | 212 |
| 8 | recon | 72 |
| 9 | Armored recon Prototype | 4 |
| 10 | Armored Personnel Carrier | 240 |
| 11 | Anti-Aircraft Artillery | 124 |
| 12 | Tank Destroyer | 180 |
| 14 | Command Vehicle | 66 |
| 15 | Supply Truck | 66 |
| 16 | Anti-Tank Team | 132 |
| 17 | Anti-Aircraft Team | 98 |
| 19 | Recon Squad | 60 |
| 20 | Engineers Squad | 34 |
| 21 | Commando Squad | 66 |
| 22 | Self-Propelled Artillery | 152 |
| 23 | Multiple Rocket Launcher Vehicle | 86 |
| 24 | Flamethrower Vehicle | 18 |
| 25 | Fire Support Vehicle | 82 |
| 26 | Mortar Carrier | 92 |
| 27 | Gunship Helicopter | 104 |
| 29 | Anti-aircraft Helicopter | 30 |
| 30 | ATGM / AA Helicopter | 12 |
| 31 | ATGM Helicopter | 62 |
| 32 | Recon Helicopter | 88 |
| 33 | Transport Helicopter | 144 |
| 34 | Supply Helicopter | 52 |
| 35 | Command Helicopter | 32 |
| 36 | Smoke | 15 |
| 37 | Fire | 10 |

### 1.2 其它整数字段分布

| 属性 | 取值数 | 分布 |
|---|---|---|
| `Nationalite` | 1 | 1:2116 |
| `IconeType` | 3 | 1:1913, 3:159, 2:132 |
| `PositionInMenu` | 62 | 6:326, 1:181, 96:143, 2:143, 3:114, 9:100, 11:91, 5:91, 100:88, 10:68 |
| `Category` | 6 | 2:850, 3:784, 1:328, 5:159, 6:83, 8:23 |
| `AcknowUnitType` | 24 | 27:353, 29:302, 22:284, 24:267, 33:219, 23:155, 30:130, 32:108, 26:79, 25:78 |
| `TypeForAcknow` | 9 | 105:541, 101:520, 125:372, 108:256, 119:172, 123:158, 109:144, 16:41, 3:23 |
| `Factory` | 9 | 8:398, 13:323, 6:294, 7:264, 10:243, 3:241, 9:232, 11:167, 12:65 |
| `UnitMovingType` | 8 | 6:1430, 5:1095, 1:748, 3:635, 8:551, 7:310, 2:106, 9:92 |
| `Arme` | 55 | 3:969, 54:56, 6:43, 1:37, 20:26, 7:26, 17:24, 60:20, 15:20, 21:20 |
| `Level` | 6 | 3:1234, 1:420, 2:392, 5:33, 4:17, -1:1 |
| `WeaponCursorType` | 7 | 6:533, 4:498, 7:266, 2:185, 3:175, 5:159, 1:99 |

### 1.3 `Category` 与单位职能的交叉（纯度高才算解出）

地面单位只出现 1/2/3/5/6 五个值；`Category 8` 只属于公司/建筑对象（`TUniteDescriptor`）。

| Category | 数量 | 主导职能 | 纯度 | Top 3 |
|---|---|---|---|---|
| 1 | 328 | Tank Destroyer | 0.18 | Tank Destroyer:59, Armored Personnel Carrier:49, Anti-Tank Team:37 |
| 2 | 850 | Ground Attack Aircraft | 0.11 | Ground Attack Aircraft:93, Air Superiority fighter:84, Multirole combat aircraft:83 |
| 3 | 784 | Main Battle Tank | 0.24 | Main Battle Tank:190, Rifle Team:139, Self-Propelled Artillery:73 |
| 5 | 159 | Anti-Aircraft Missile | 0.55 | Anti-Aircraft Missile:88, Anti-Aircraft Artillery:53, Fire Support Vehicle:9 |
| 6 | 83 | Supply Truck | 0.36 | Supply Truck:30, Armored Personnel Carrier:26, Multiple Rocket Launcher Vehicle:16 |

### 1.4 `UnitMovingType` 与单位职能

| 值 | 数量 | 主导职能 | 纯度 | Top 3 |
|---|---|---|---|---|
| 1 | 372 | Rifle Team | 0.37 | Rifle Team:139, Anti-Aircraft Team:49, Commando Squad:33 |
| 2 | 49 | Armored Personnel Carrier | 0.49 | Armored Personnel Carrier:24, Supply Truck:20, Anti-Aircraft Artillery:2 |
| 3 | 293 | Anti-Tank Team | 0.13 | Anti-Tank Team:37, recon:36, Multiple Rocket Launcher Vehicle:30 |
| 5 | 516 | Main Battle Tank | 0.38 | Main Battle Tank:195, Self-Propelled Artillery:62, Anti-Aircraft Missile:38 |
| 6 | 541 | Ground Attack Aircraft | 0.17 | Ground Attack Aircraft:93, Air Superiority fighter:84, Multirole combat aircraft:83 |
| 7 | 143 | Armored recon | 0.20 | Armored recon:29, Armored Personnel Carrier:23, Tank Destroyer:20 |
| 8 | 258 | Infantry Fighting Vehicle | 0.19 | Infantry Fighting Vehicle:49, Armored Personnel Carrier:36, Tank Destroyer:31 |
| 9 | 32 | Gunboat | 0.22 | Gunboat:7, Frigate:6, Corvette:6 |

### 1.4.1 `UnitMovingType` × 移动处理器 `VehicleSubType`

| UnitMovingType | VehicleSubType 分布 |
|---|---|
| 1 | 2:372 |
| 2 | 1:49 |
| 3 | 1:293 |
| 5 | None:516 |
| 6 | None:541 |
| 7 | 3:143 |
| 8 | 3:258 |
| 9 | 4:32 |

### 1.5 `Nationalite`

所有单位都等于 1：所有单位同值，不是国家判别字段；国家用 MotherCountry 字符串


### 1.6 `Arme` → 弹种（TypeArme 查 .dic）

| Arme | 弹种 |
|---|---|
| 1 | DEPRECATED:19, MMG:15, HMG:3 |
| 3 | Main Gun:202, Anti-Aircraft Battlegroup:94, Howitzer:89 |
| 4 | DEPRECATED:3 |
| 5 | DEPRECATED:8, HMG:5, Sniper Rifle:1 |
| 6 | Autocannon:25, Twin Autocannon:9, DEPRECATED:4 |
| 7 | DEPRECATED:17, Autocannon:8, Twin Autocannon:1 |
| 8 | DEPRECATED:13, Autocannon:3, Main Gun:1 |
| 9 | DEPRECATED:7, Autocannon:1 |
| 10 | Main Gun:3, Autocannon:1 |
| 11 | Main Gun:1 |
| 12 | Main Gun:8 |
| 13 | Main Gun:8 |
| 14 | Main Gun:6 |
| 15 | Main Gun:19, Autocannon:1 |
| 16 | Main Gun:11, Autocannon:1 |
| 17 | Main Gun:24 |
| 18 | Main Gun:6 |
| 19 | Main Gun:15 |
| 20 | Main Gun:26 |
| 21 | Main Gun:20 |
| 22 | Main Gun:11 |
| 23 | Main Gun:11 |
| 24 | Main Gun:10, Grenade:2 |
| 25 | Main Gun:4 |
| 26 | Main Gun:7 |
| 27 | Main Gun:11 |
| 28 | Main Gun:1 |
| 36 | Rocket Pod:2 |
| 37 | MLRS:3 |
| 38 | Autocannon:3, Main Gun:2, MLRS:1 |
| 39 | MLRS:1 |
| 40 | AT Cluster Bomb:15, MLRS:1, Autocannon:1 |
| 41 | Main Gun:4, AT Cluster Bomb:2, MLRS:1 |
| 42 | Main Gun:3, MLRS:2, AT Cluster Bomb:2 |
| 43 | Main Gun:5, LAW:1 |
| 44 | Main Gun:6, LAW:3, AT Cluster Bomb:2 |
| 45 | Main Gun:4 |
| 46 | Recoilless Rifle:7, LAW:7, Main Gun:3 |
| 47 | ATGM:6, LAW:3, Main Gun:1 |
| 48 | LAW:6, ATGM:4, Main Gun:3 |
| 49 | ATGM:8, Recoilless Rifle:4, LAW:3 |
| 50 | ATGM:6, LAW:5, Main Gun:2 |
| 51 | ATGM:11, LAW:2, Anti-Radar:1 |
| 52 | LAW:5 |
| 53 | LAW:2 |
| 54 | SSM:32, ATGM:14, LAW:4 |
| 55 | ATGM:5, LAW:3 |
| 56 | ATGM:14, LAW:1, Anti-Radar:1 |
| 57 | ATGM:3, LAW:3 |
| 58 | ATGM:6, LAW:4, Anti-Radar:2 |
| 59 | ATGM:8, LAW:1, Dual purpose missile:1 |
| 60 | ATGM:12, AGM:7, Anti-Radar:1 |
| 61 | ATGM:2 |
| 62 | Anti-Radar:4, AGM:4, ATGM:1 |
| 64 | AGM:10, Anti-Radar:1 |

## 2. 模块条件系统

模块选择器 10918 个；过滤器 2248 个；8714 个选择器带 1 个过滤器，2204 个选择器带 2 个过滤器。

| 条件对象 | 类 | 参数 | 被过滤器引用 |
|---|---|---|---|
| #47302 | `ParamEquals_Integer` | ParamId=11, ParamValue=1 | 17 |
| #47303 | `ParamEquals_Integer` | ParamId=11, ParamValue=2 | 2229 |
| #47305 | `OR` | A=-> TModuleSelectorCondition_ParamEquals_Integer #47302, B=-> TModuleSelectorCondition_ParamEquals_Integer #47303 | 1 |
| #94109 | `OR` | A=-> TModuleSelectorCondition_AND #102816, B=-> TModuleSelectorCondition_ParamEquals_Integer #47302 | 1 |
| #102816 | `AND` | A=-> TModuleSelectorCondition_ParamEquals_Integer #47303, B=-> TModuleSelectorCondition_ParamEquals_Boolean #108459 | 0 |
| #108459 | `ParamEquals_Boolean` | ParamId=23 | 0 |

带 2 个过滤器的选择器示例：

- `#20858`（Unit_152mm_SpGH_Dana）：2 个过滤器 → -> TTypeUnitModuleDescriptor #34409
- `#20886`（Unit_2K12_Kub）：2 个过滤器 → -> TTypeUnitModuleDescriptor #34436
- `#20903`（Unit_2K22M_Tunguska_M）：2 个过滤器 → -> TTypeUnitModuleDescriptor #34451
- `#20911`（Unit_2K22_Tunguska）：2 个过滤器 → -> TTypeUnitModuleDescriptor #34459
- `#20916`（Unit_2S15_Norov）：2 个过滤器 → -> TTypeUnitModuleDescriptor #34464
- `#20929`（Unit_2S19_MstaS）：2 个过滤器 → -> TTypeUnitModuleDescriptor #34476

## 3. 声音映射

`TSoundStream` 5938 条；扩展名 {'ol': 239, 'ogg': 5465, 'wav': 234}；映射到 `.ess` 覆盖率 **100.0%**。

规则：`GameData:/Assets/Sons/...` → `allplatforms\sound\assets\sons\...`，扩展名统一改 `.ess`；`.ol` 这类占位名再插一层语言目录。

| 结果 | 数量 |
|---|---|
| direct:ogg | 5465 |
| langdir | 239 |
| direct:wav | 234 |

## 4. 语音确认枚举

ack 描述符 6580 个；`TypeSpecific` / `Action` 的名称由 ack 音频文件名反推（`TankSelect1_US` → `Tank`）。

| TypeSpecific | 名称 |
|---|---|
| 12 | `LiInf` |
| 15 | `AirSup` |
| 16 | `Multirole` |
| 17 | `GroundAtk` |
| 18 | `SEAD` |
| 22 | `Tank` |
| 23 | `Vehicle` |
| 24 | `Reco` |
| 25 | `Logistic` |
| 26 | `Command` |
| 27 | `AttackHeli` |
| 28 | `Engineers` |
| 29 | `Transport` |
| 30 | `MissileAA` |
| 31 | `CanonAA` |
| 32 | `ArtShell` |
| 33 | `LiInf` |
| 34 | `SFInf` |
| 35 | `ArtRckt` |
| 36 | `ATInf` |
| 37 | `Logistic` |
| 38 | `Vehicle` |
| 39 | `Tank` |
| 40 | `LiInf` |
| 41 | `Buffalo` |
| 42 | `MissileAA` |

| Action | 名称 |
|---|---|
| 1 | `Move` |
| 5 | `Attack` |
| 22 | `Select` |
| 23 | `Damage` |

单位 `AcknowUnitType`（音频标签 + 主导职能）：

| 值 | 音频标签 | 数量 | 主导职能 |
|---|---|---|---|
| 12 | LiInf | 1 | Rifle Team |
| 15 | AirSup | 11 | Air Superiority fighter |
| 16 | Multirole | 13 | Multirole combat aircraft |
| 17 | GroundAtk | 8 | Ground Attack Aircraft |
| 18 | SEAD | 2 | SEAD |
| 22 | Tank | 284 | Main Battle Tank |
| 23 | Vehicle | 155 | Tank Destroyer |
| 24 | Reco | 267 | Armored recon |
| 25 | Logistic | 78 | Supply Truck |
| 26 | Command | 79 | Command Armor |
| 27 | AttackHeli | 353 | Ground Attack Aircraft |
| 28 | Engineers | 12 | Engineers Squad |
| 29 | Transport | 302 | Armored Personnel Carrier |
| 30 | MissileAA | 130 | Anti-Aircraft Missile |
| 31 | CanonAA | 62 | Anti-Aircraft Artillery |
| 32 | ArtShell | 108 | Self-Propelled Artillery |
| 33 | LiInf | 219 | Rifle Team |
| 34 | SFInf | 14 | Commando Squad |
| 35 | ArtRckt | 48 | Multiple Rocket Launcher Vehicle |
| 36 | ATInf | 29 | Anti-Tank Team |
| 38 | Vehicle | 25 | Gunboat |
| 40 | LiInf | 1 | Fire Support Squad |
| 41 | Buffalo | 2 | Rifle Team |
| 42 | MissileAA | 1 | Anti-Aircraft Team |

单位 `TypeForAcknow`（兵种大组，按主导职能命名）：

| 值 | 数量 | 主导职能 | 纯度 |
|---|---|---|---|
| 16 | 41 | Supply Truck | 0.81 |
| 101 | 520 | Armored Personnel Carrier | 0.23 |
| 105 | 541 | Ground Attack Aircraft | 0.17 |
| 108 | 256 | Main Battle Tank | 0.77 |
| 109 | 144 | Armored recon | 0.72 |
| 119 | 172 | Self-Propelled Artillery | 0.44 |
| 123 | 158 | Anti-Aircraft Missile | 0.59 |
| 125 | 372 | Rifle Team | 0.37 |

### 4.1 `Category` 的成员构成（按 ack 类型）

| Category | 成员（ack 类型:数量） |
|---|---|
| 1 | Vehicle:104, Reco:90, Transport:70, Command:37, ArtShell:25, MissileAA:1, Tank:1 |
| 2 | AttackHeli:353, Transport:214, Reco:104, Vehicle:63, Command:35, Logistic:26, Tank:15, Multirole:13 |
| 3 | Tank:268, LiInf:221, ArtShell:79, Reco:65, MissileAA:39, ArtRckt:30, ATInf:29, SFInf:14 |
| 5 | MissileAA:90, CanonAA:57, Reco:6, ArtRckt:4, Vehicle:2 |
| 6 | Logistic:47, Transport:16, ArtRckt:14, ArtShell:3, Reco:2, MissileAA:1 |

## 5. 单位标签 `UnitTypeTokens`

与 `TTypeUnitModuleDescriptor.Filters[3]` 对比：**2086 个单位相同、77 个不同**，即 `UnitTypeTokens` 就是 Filters 的第 3 轴。

词汇共 7 个 token，组合出 50 种模式；`TDeckConstraints.UnitType` 用到其中 7 个（外加 1 个 "all"）。

| token | 单位数 | 只带该 token 的单位主导职能 |
|---|---|---|
| `976660035166` | 1699 | Armored Personnel Carrier:9, Infantry Fighting Vehicle:6, Armored recon:2 |
| `4000399501350027` | 1625 | - |
| `976660060122` | 1618 | Multiple Rocket Launcher Vehicle:4, Self-Propelled Artillery:1 |
| `4000399303472732` | 1526 | Main Battle Tank:39, Rifle Team:2, Command Tank:1 |
| `62506242979595` | 1199 | Infantry Fighting Vehicle:6, Command Armor:2, Armored Personnel Carrier:1 |
| `62506242455587` | 974 | Rifle Team:16, ATGM Helicopter:7, Armored Personnel Carrier:6 |
| `62506243794138` | 0 | - |

最常见组合：

- `976660035166, 976660060122, 62506242455587, 62506242979595, 4000399303472732, 4000399501350027` × 389
- `976660035166, 976660060122, 62506242979595, 4000399303472732, 4000399501350027` × 287
- `976660060122, 4000399303472732, 4000399501350027` × 185
- `976660035166, 976660060122, 4000399303472732, 4000399501350027` × 174
- `976660035166, 976660060122, 62506242455587, 4000399303472732, 4000399501350027` × 97
- `976660035166, 976660060122, 62506242455587, 62506242979595, 4000399501350027` × 96
- `4000399303472732, 4000399501350027` × 90
- `976660035166, 976660060122, 62506242455587, 62506242979595` × 89

## 6. TRAN vs .dic

- TRAN 条目 16219；标识符样式 16218；被引用下标 263
- 与 .dic 文本重合（前 3000 条）1
- 结论：TRAN 是资源/标识符表（TransTableReference 指它），不是人类可读文本；人类文本走 .dic + LocalisationHash
- 被引用样例：`Typeface3D_Title_CompensatePostProcess`, `CommonTexture_MotherCountryFlag_CHI`, `MultiRenderTypeMaterialPack_Damage_CampWithDistAttenuation`, `CommonTexture_MotherCountryFlag_FIN`, `MaterialInterface2D_Blend`, `CommonTexture_MotherCountryFlag_URSS`

## 7. 网格/骨架包分类

共 84 个 `.spk`：stub=69, mesh=11, skeleton=4


### mesh（11）

| 包 | 大小 | meshes | 材质段字节 |
|---|---|---|---|
| `pc\mesh\pack\gfxdescriptor\mesh_all.spk` | 149974220 | 6142 | 4069037 |
| `pc\mesh\pack\asie\modelesindustries.spk` | 8837312 | 232 | 16270 |
| `pc\mesh\pack\asie\modelesvilles.spk` | 8807752 | 309 | 11927 |
| `pc\mesh\pack\asie\landmarksasie.spk` | 6454180 | 168 | 10009 |
| `pc\mesh\pack\showroom\modelesshowroom.spk` | 6442680 | 6 | 4395 |
| `pc\mesh\pack\asie\vegetationasie.spk` | 1062204 | 83 | 1350 |
| `pc\mesh\pack\asie\propsasie.spk` | 724964 | 108 | 7244 |
| `pc\mesh\pack\gabaritmodels\modelsandstickers.spk` | 655448 | 11 | 5973 |
| `pc\mesh\pack\campagnedynamique_asiemodels.spk` | 592604 | 6 | 1358 |
| `pc\mesh\pack\basebuilding\models.spk` | 452692 | 92 | 3170 |
| `pc\mesh\pack\setleveldesigndynamiccampagn.spk` | 79012 | 5 | 1287 |

### skeleton（4）

| 包 | 大小 | meshes | 材质段字节 |
|---|---|---|---|
| `pc\mesh\pack\gfxdescriptor\skeleton_all.spk` | 21096944 | 6142 | 307 |
| `pc\mesh\pack\gfxdescriptor\skeleton_us.spk` | 12986200 | 3730 | 307 |
| `pc\mesh\pack\gfxdescriptor\skeleton_ger.spk` | 8357788 | 2209 | 307 |
| `pc\mesh\pack\gfxdescriptor\skeleton_common.spk` | 189980 | 269 | 307 |

其余 69 个是 0 网格的占位 `.spk`（532 B）。
