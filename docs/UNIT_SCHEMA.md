# 单位/模块参数表（自动生成）

> 由 `python core\schema_reference.py` 生成，勿手改。

> 数据库：375 类 / 1996 属性 / 126019 对象；使用率 = 带该属性的实例数 ÷ 该类实例数。

> **含义口径**（1996 个属性全有说明）：
> 无标记 = 人工确认（581 条）；
> `（直译）` = 按属性名逐词直译、用途待验证（1087 条）；
> `（直译，含未确认词：…）` = 仍有词无法翻译，原词保留（328 条）。


## 重点类速查

| 类 | 实例数 | 声明属性数 |
|---|---|---|
| `TUniteAuSolDescriptor` | 2204 | 35 |
| `TModuleSelector` | 10918 | 5 |
| `TTypeUnitModuleDescriptor` | 4457 | 11 |
| `TApparenceModelModuleDescriptor` | 2263 | 7 |
| `TGroupeCombatModuleDescriptor` | 372 | 9 |
| `TWeaponManagerModuleDescriptor` | 2008 | 6 |
| `TAmmunition` | 2092 | 62 |
| `TModernWarfareDamageModuleDescriptor` | 209 | 8 |
| `TTransportableModuleDescriptor` | 290 | 5 |
| `TTransporterModuleDescriptor` | 3 | 5 |
| `TDeckRulesModifier` | 45 | 7 |
| `TShowRoomDeckRuleManager` | 1 | 9 |
| `TDeckConstraints` | 672 | 4 |

## `TUniteAuSolDescriptor`（2204 个实例，35 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `_ShortDatabaseName` | TableString | 2204/2204 | 5955; 5959; 5961 | 带 Descriptor_ 前缀的内部名 |
| `AcknowUnitType` | Int32 | 2204/2204 | 32; 30; 31 | 语音/兵种类型；旧分类，平衡后不再更新 |
| `Category` | Int32 | 2204/2204 | 3; 5; 2 | 1–6 的遗留字段，社区手册明确“无规律、可忽略” |
| `ClassNameForDebug` | TableString | 2204/2204 | 5956; 5960; 5962 | 非本地化名（调试用），军械库不显示 |
| `DescriptorId` | DescriptorId(u64) | 2204/2204 | b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x; b'\x00\x00\x00\x00\x03\x00\x00\x00\x00\x; b'\x00\x00\x00\x00\x04\x00\x00\x00\x00\x | 引擎内部唯一键（多段哈希），不要改 |
| `Factory` | Int32 | 2204/2204 | 13; 8; 3 | 军械库页签：3 后勤/6 步兵/7 空军/8 车辆/9 坦克/10 侦察/11 直升机/12 海军/13 支援 |
| `IconeType` | Int32 | 2204/2204 | 2; 3; 1 | 卡片图标类型：1 默认 / 2 火炮与反舰 / 3 防空 |
| `MaxDeployableAmount` | List | 2204/2204 | List[5] | 各经验等级可部署数（Rookie→Elite） |
| `Modules` | List | 2204/2204 | List[25]; List[27]; List[24] | 模块列表：每个 TModuleSelector 指向一个功能模块 |
| `MotherCountry` | TableString | 2204/2204 | 349; 348; 347 | 国家缩写（US/UK/FR/RFA/URSS/RDA/…） |
| `NameInMenuToken` | LocalisationHash | 2204/2204 | DANA; RZP KUB-M; 2K22 TUNGUSKA-M | 军械库显示名（.dic 哈希） |
| `PositionInMenu` | Int32 | 2204/2204 | 4; 12; 11 | 无作用（遗留） |
| `ShowInMenu` | List | 2204/2204 | List[5] | True = 真单位；导弹为 False |
| `TextureForInterface` | ObjectReference | 2204/2204 | -> TUIResourceTexture | 卡片贴图资源 |
| `TextureMotherCountryForInterface` | TransTableReference | 2204/2204 | TRAN Typeface3D_TitleMono_CompensatePostProcess; TRAN Zoom123; TRAN MaterialInterface2D_Blend | 卡片国旗贴图 |
| `TypeForAcknow` | Int32 | 2204/2204 | 119; 123; 101 | 兵种大组（按主导职能命名，见 §4.5） |
| `UnitMovingType` | Int32 | 2204/2204 | 3; 5; 8 | 移动方式：1 步兵/2 轮式重/3 轮式轻/5 履带/6 空中/7 两栖轮/8 两栖履带/9 海军 |
| `VitesseCombat` | Float32 | 2204/2204 | 4160.0; 2340.0; 3120.0 | 战斗中速度（意义不明） |
| `DeathExplosionAmmo` | ObjectReference | 2202/2204 | -> TAmmunition | 死亡爆炸引用的 TAmmunition |
| `ProductionPrice` | List | 2202/2204 | List[5] | 价格：5 元列表，第 0 项是实际价格，其余是占位 15 |
| `MaxPacks` | UInt32 | 2193/2204 | 2; 1; 3 | 每张卡最多可放入的份数 |
| `UnitTypeTokens` | List | 2176/2204 | List[2]; List[3]; List[4] | 特化可用性标签（7 种，见 NDF_DATA_GRAMMAR §4.6） |
| `ProductionYear` | UInt32 | 2171/2204 | 1977; 1976; 1986 | 卡片上的年份（只影响显示） |
| `ProductionTime` | Int32 | 1925/2204 | 10; 5; 2 | 出场时间（秒） |
| `CoutEtoile` | Int32 | 1835/2204 | 2; 3; 1 | “星级”遗留字段，无作用 |
| `ManageUnitOrientation` | Bool | 1832/2204 | True | 可否 Shift+拖拽定向；步兵为空 |
| `StickToGround` | Bool | 1663/2204 | True | 地面单位 = True |
| `AliasName` | WideString | 1626/2204 | DANA; RZP KUB-M; 2K22 TUNGUSKA-M | 备用名，多数是 NameInMenuToken 副本，无作用 |
| `HitRollSizeModifier` | Float32 | 1040/2204 | 0.05000000074505806; -0.15000000596046448; -0.05000000074505806 | 体积对命中的修正，对应卡片“大小” |
| `TextureTransportForInterface` | ObjectReference | 1017/2204 | -> TUIResourceTexture | 运输单位在卡片背后的贴图 |
| `Nationalite` | Int32 | 905/2204 | 1 | 阵营常量：NATO 空 / PACT = 1 |
| `UpgradeRequire` | ObjectReference | 787/2204 | -> TUniteAuSolDescriptor | 升级链：本单位显示在该单位右侧 |
| `IsPrototype` | Bool | 334/2204 | True | 原型单位，不能用全局牌组 |
| `HitRollECMModifier` | Float32 | 221/2204 | -0.20000000298023224; -0.4000000059604645; -0.6000000238418579 | ECM 等级，仅飞机/舰船 |
| `Key` | Int8 | 13/2204 | 104; 98; 118 | 无作用（遗留） |

## `TModuleSelector`（10918 个实例，5 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `ControllerName` | TableString | 10918/10918 | 10418; 10420; 10421 | 模块类型名（如 MainApparenceController、TypeUnitController） |
| `Selection` | List | 10918/10918 | List[2]; List[1] | 条件过滤器列表（决定该模块何时生效） |
| `Default` | ObjectReference | 10912/10918 | -> TTypeUnitModuleDescriptor; -> TCriticalEffectModuleDescriptor; -> TTargetCoordinatorModuleDescriptor | 默认指向的模块对象 |
| `InitStage` | UInt16 | 78/10918 | 2 | 初始化阶段（仅少数模块使用） |
| `_ShortDatabaseName` | TableString | 5/10918 | 10432; 10465; 12482 | 内部短名（Descriptor_ 前缀） |

## `TTypeUnitModuleDescriptor`（4457 个实例，11 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `ControllerName` | TableString | 4457/4457 | 10418; 15239; 20239 | 固定 TypeUnitController |
| `TypeUnitHintToken` | LocalisationHash | 4457/4457 | Self-Propelled Artillery; Anti-Aircraft Missile; Anti-Aircraft Artillery | 职能提示（.dic 哈希，给出职能名） |
| `MotherCountry` | TableString | 4431/4457 | 349; 348; 347 | 国家副本 |
| `NameInMenuToken` | LocalisationHash | 4431/4457 | DANA; RZP KUB-M; 2K22 TUNGUSKA-M | 游戏内显示名（区别于军械库名） |
| `TypeUnitValue` | Int32 | 2830/4457 | 22; 11; 6 | 职能枚举（33 种，见 §4.4） |
| `GenerateName` | Bool | 2204/4457 | True | 固定 True |
| `Filters` | MapList | 2186/4457 | Map[4]; Map[3] | 4 轴筛选：1 悬停名 / 2 年代 A/B/C / 3 特化 / 4 杂项标签 |
| `UnitInfoJaugeType` | UInt32 | 2033/4457 | 5; 2; 1 | 信息面板条类型 |
| `Training` | LocalisationHash | 372/4457 | Regular; Shock; Elite | 步兵训练等级哈希（仅步兵） |
| `CIWS` | LocalisationHash | 32/4457 | Good; None; Very good | 舰船 CIWS 显示等级（只影响文字） |
| `Sailing` | LocalisationHash | 32/4457 | COASTER; RIVER; DEEP SEA | 舰船航行类型显示（深水/近海/内河） |

## `TApparenceModelModuleDescriptor`（2263 个实例，7 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `ControllerName` | TableString | 2263/2263 | 10428; 15243; 20243 | 固定 ApparenceModelController |
| `DefaultMultiRenderTypeMaterialPack` | TransTableReference | 2216/2263 | TRAN CommonTexture_MotherCountryFlag_CHI | 多渲染类型材质包 |
| `Depiction` | ObjectReference | 2216/2263 | -> TTimelyReceiverFactoryCarrier | 外观载体（模型/贴图引用链） |
| `PickableObject` | Bool | 1878/2263 | True | 可点选对象 |
| `GameplayBBoxBoneName` | TableString | 1553/2263 | 10429 | 玩法包围盒骨骼名 |
| `GfxDescriptor` | ObjectReference | 47/2263 | -> TGfxDescriptorModifyLevelBuild; -> TGfxDescriptor | 外观/模型描述符引用 |
| `DefaultVisibility` | Bool | 24/2263 | True | 默认可见性 |

## `TGroupeCombatModuleDescriptor`（372 个实例，9 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `BehaviourDescriptor` | ObjectReference | 372/372 | -> TUniteBehaviourDescriptor | 行为描述符 |
| `CadavreModule` | TableString | 372/372 | 5950 | 尸体模型模块 |
| `ControllerName` | TableString | 372/372 | 10466 | 模块控制器名 |
| `DamageModule` | TableString | 372/372 | 5942 | 伤害/护甲模块 |
| `GfxPorteur` | ObjectReference | 372/372 | -> TGfxDescriptorPorteur | 步兵载体名称 |
| `GfxPorteurGhost` | ObjectReference | 372/372 | -> TGfxDescriptorPorteur | 幽灵载体外观 |
| `GfxWeaponModels` | ObjectReference | 372/372 | -> TWeaponModelHolder | 步兵武器模型（TWeaponModelHolder 列表） |
| `PositionModule` | TableString | 372/372 | 5934 | 位置/朝向模块 |
| `WeaponManagerModule` | TableString | 372/372 | 5941 | 武器管理器模块 |

## `TWeaponManagerModuleDescriptor`（2008 个实例，6 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `_ShortDatabaseName` | TableString | 2008/2008 | 13052; 13060; 13063 | 内部短名 |
| `ControllerName` | TableString | 2008/2008 | 10430 | 固定 WeaponManagerController |
| `Salves` | List | 2008/2008 | List[29] | 各武器备弹/连发数（按 SalvoStockIndex 取） |
| `SalvoIsMainSalvo` | List | 2008/2008 | List[4] | 主武器标记 |
| `TurretDescriptorList` | List | 2008/2008 | List[2]; List[1]; List[3] | 炮塔描述符列表 |
| `HasMainSalvo` | Bool | 301/2008 | True | 是否有主武器 |

## `TAmmunition`（2092 个实例，62 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `DescriptorId` | DescriptorId(u64) | 2092/2092 | b'\x00\x00\x00\x00\x00\x00\x00\x00\x06\x; b"\x00\x00\x00\x00\x00\x00\x00\x00\x06\x; b'\x00\x00\x00\x00\x03\x00\x00\x00\x06\x | 内部唯一键 |
| `FX_vitesse_de_depart` | Float32 | 2092/2092 | 10000.0; 55000.0; 180000.0 | 出膛速度（仅视觉） |
| `HitRollRule` | ObjectReference | 2092/2092 | -> TModernWarfareHitRollRule | 命中率规则（基础/移动命中、临界） |
| `Level` | Int32 | 2092/2092 | 5; 3; 2 | 卡片武器槽 1/2/3（null = 不显示） |
| `Name` | LocalisationHash | 2092/2092 | DEPRECATED; ShKH-77; DShK | 武器名（.dic 哈希） |
| `NbrProjectilesSimultanes` | UInt32 | 2092/2092 | 1; 2; 4 | 同时发射弹丸数 |
| `Puissance` | Float32 | 2091/2092 | 500.0; 450.0; 600.0 | 开火噪音（暴露度倍率） |
| `TypeArme` | LocalisationHash | 2092/2092 | DEPRECATED; Howitzer; Main Gun | 武器类型哈希（主炮/ATGM/机枪…，见社区手册表） |
| `TypeName` | LocalisationHash | 2092/2092 | DEPRECATED; N/A | 武器显示类型 |
| `TempsEntreDeuxTirs` | Float32 | 2085/2092 | 0.5; 10.0; 1.0 | 点射内间隔（秒） |
| `TempsEntreDeuxFx` | Float32 | 2084/2092 | 0.5; 10.0; 1.0 | 两次开火动画间隔（视觉） |
| `RadiusSplashSuppressDamages` | Float32 | 2055/2092 | 52000.0; 78000.0; 104000.0 | 压制溅射半径 |
| `RadiusSplashPhysicalDamages` | Float32 | 2052/2092 | 10400.0; 45500.0; 39000.0 | 爆炸半径（HE 溅射） |
| `RayonPinned` | Float32 | 2048/2092 | 20800.0; 13000.0; 26000.0 | 压制半径（意义不明） |
| `AngleDispersion` | Float32 | 2045/2092 | 0.10000000149011612; 0.0010000000474974513; 0.004999999888241291 | 散布角 |
| `AffichageMunitionParSalve` | UInt32 | 2034/2092 | 1; 10; 100 | 每次齐射显示的弹药消耗 |
| `NbTirParSalves` | UInt32 | 2034/2092 | 1; 10; 3 | 每轮齐射发数 |
| `TempsEntreDeuxSalves` | Float32 | 2034/2092 | 5.0; 30.0; 15.0 | 齐射间隔（秒） |
| `TirReflexe` | Bool | 2001/2092 | True | 允许反射射击（CIWS 拦截） |
| `PhysicalDamages` | Float32 | 1996/2092 | 5.0; 80.0; 50.0 | 单发 HE 伤害 |
| `SuppressDamages` | Float32 | 1964/2092 | 180.0; 540.0; 240.0 | 单发压制伤害 |
| `SupplyCost` | UInt32 | 1930/2092 | 483; 30; 20 | 补给单价（升/发） |
| `Caliber` | LocalisationHash | 1926/2092 | 152mm; 152mm HEAT; 12,7mm | 口径显示哈希 |
| `AffichageMenu` | Bool | 1924/2092 | True | 菜单显示标记 |
| `InterfaceWeaponTexture` | ObjectReference | 1925/2092 | -> TUIResourceTexture | 卡片武器图标 |
| `NoiseDissimulationMalus` | Float32 | 1925/2092 | 2.009999990463257; 2.5199999809265137; 1.253999948501587 | 噪音消散惩罚（拼写变体） |
| `WeaponCursorType` | Int32 | 1915/2092 | 7; 4; 6 | 光标类型 1 炮/2 导弹/3 防空 |
| `PorteeMaximaleBateaux` | Float32 | 1894/2092 | 208000.0; 1404000.0; 143000.0 | 对舰最大射程 |
| `PorteeMaximale` | Float32 | 1878/2092 | 208000.0; 1404000.0; 143000.0 | 对地最大射程（单位 13000≈1750 m） |
| `FX_frottement` | Float32 | 1732/2092 | 0.0010000000474974513; 0.009999999776482582; 0.30000001192092896 | 空气阻力（物理） |
| `TempsDeVisee` | Float32 | 1712/2092 | 30.0; 15.0; 1.0 | 瞄准时间（秒） |
| `Arme` | UInt32 | 1634/2092 | 4; 3; 41 | AP 数值编码：5–34 动能、35–64 化学能、3 高爆 |
| `FX_tir_tendu` | Bool | 1431/2092 | True | 直射物理参数 |
| `ProjectileType` | UInt32 | 753/2092 | 3; 1; 5 | 弹种：5 导弹/1 间瞄/4 专用轰炸 |
| `PorteeMinimaleBateaux` | Float32 | 624/2092 | 140400.0; 215800.0; 111800.0 | 对舰最小射程 |
| `PorteeMaximaleTBA` | Float32 | 608/2092 | 65000.0; 182000.0; 208000.0 | 对直升机最大射程 |
| `PorteeMinimale` | Float32 | 599/2092 | 140400.0; 215800.0; 111800.0 | 对地最小射程 |
| `FireDescriptor` | ObjectReference | 568/2092 | -> TUniteDescriptor | 开火描述符 |
| `FireTriggeringProbability` | Float32 | 568/2092 | 0.15000000596046448; 0.10000000149011612; 0.20000000298023224 | 引燃概率（燃烧/凝固汽油） |
| `FX_tir_sans_physic` | Bool | 449/2092 | True | 无物理开火参数 |
| `TirIndirect` | Bool | 362/2092 | True | 是否间瞄射击 |
| `MissileDescriptor` | ObjectReference | 360/2092 | -> TUniteDescriptor | 导弹外观描述符引用 |
| `MissileTimeBetweenCorrections` | Float32 | 360/2092 | 10.0; 1.899999976158142; 2.0999999046325684 | 导弹修正间隔（秒） |
| `AffecteParNombre` | Bool | 315/2092 | True | 受数量影响 |
| `EfficaciteSelonPortee` | Bool | 299/2092 | True | AP 随距离衰减（KE 弹） |
| `PorteeMaximaleHA` | Float32 | 295/2092 | 286000.0; 195000.0; 182000.0 | 对固定翼最大射程 |
| `DispersionAtMaxRange` | Float32 | 181/2092 | 15600.0; 13000.0; 20800.0 | 最大射程散布 |
| `DispersionAtMinRange` | Float32 | 181/2092 | 15600.0; 13000.0; 20800.0 | 最小射程散布 |
| `IsFireAndForget` | Bool | 176/2092 | True | 发射后不管（F&F 标签） |
| `NeedModelChange` | Bool | 141/2092 | True | 是否需要切换模型 |
| `Guidance` | Int32 | 115/2092 | 1; 2 | 制导：0/空 无、1 雷达、2 反辐射 |
| `SmokeDescriptor` | ObjectReference | 75/2092 | -> TUniteDescriptor | 烟雾描述符（SMK 标签） |
| `PorteeMinimaleHA` | Float32 | 63/2092 | 52000.0 | 对固定翼最小射程 |
| `PorteeMinimaleTBA` | Float32 | 57/2092 | 36400.0; 41600.0; 39000.0 | 对直升机最小射程 |
| `CorrectedShotDispersionMultiplier` | Float32 | 47/2092 | 1.0 | 校射散布倍率 |
| `IgnoreInflammabilityConditions` | Bool | 44/2092 | True | 忽略可燃条件（NAPALM 标签） |
| `InterdireTirReflexe` | Bool | 32/2092 | True | 禁止反射射击（CIWS 相关） |
| `IsSubAmmunition` | Bool | 31/2092 | True | 集束弹药（CLUS 标签） |
| `PorteeMaximaleProjectile` | Float32 | 25/2092 | 117000.0; 208000.0; 169000.0 | 反导拦截最大射程（DEF 标签） |
| `TempsAnimation` | Float32 | 17/2092 | 1.600000023841858 | 动画时间 |
| `RandomDispersion` | Float32 | 5/2092 | 130.0; 39000.0 | 随机散布 |
| `PorteeMinimaleProjectile` | Float32 | 1/2092 | 234000.0 | 反导拦截最小射程 |

## `TModernWarfareDamageModuleDescriptor`（209 个实例，8 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `CommonDamageDescriptor` | ObjectReference | 209/209 | -> TModernWarfareCommonDamageDescriptor | 护甲/生命/压制参数 |
| `ControllerName` | TableString | 209/209 | 10431 | 模块控制器名 |
| `Experience` | TableString | 209/209 | 5937 | 经验（固定字符串） |
| `MaxDamages` | Float32 | 209/209 | 10.0; 5.0; 2.0 | 生命值 |
| `MaxHPForHUD` | UInt32 | 209/209 | 10; 5; 2 | HUD 血量格数 |
| `AutoOrientation` | Bool | 185/209 | True | 自动朝向目标（正面装甲） |
| `Transporter` | TableString | 33/209 | 6022 | 运输工具标记 |
| `IsTargetableAsBoat` | Bool | 18/209 | True | 可被反舰武器锁定 |

## `TTransportableModuleDescriptor`（290 个实例，5 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `Categories` | List | 290/290 | List[1]; List[2] | 被运载类别：["infanterie"] 或 ["barge"]（登陆舰） |
| `ControllerName` | TableString | 290/290 | 10438 | 模块控制器名 |
| `SuppressDamageRatioIfTransporterKilled` | Float32 | 290/290 | 0.75 | 运输工具被毁时的压制伤害比例 |
| `TransportedTexture` | ObjectReference | 290/290 | -> TUIResourceTexture | transported贴图（直译，含未确认词：transported） |
| `TransportListAvailableForSpawn` | List | 281/290 | List[1]; List[4]; List[3] | 可乘载具单位列表 |

## `TTransporterModuleDescriptor`（3 个实例，5 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `Categories` | List | 3/3 | List[1] | 运载方类别：infanterie / barge |
| `ControllerName` | TableString | 3/3 | 10488 | 模块控制器名 |
| `WreckUnloadPhysicalDamageBonus` | Float32 | 1/3 | 12.0 | 残骸卸载物理伤害加成（直译） |
| `WreckUnloadStunDamageBonus` | Float32 | 1/3 | 500.0 | 残骸卸载眩晕伤害加成（直译） |
| `WreckUnloadSuppressDamageBonus` | Float32 | 1/3 | 1.0 | 残骸卸载压制伤害加成（直译） |

## `TDeckRulesModifier`（45 个实例，7 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `ActivationPoints` | Int32 | 36/45 | 15; 10; 5 | 激活点数（直译） |
| `Availability` | MapList | 34/45 | MapList[9] | availability（直译，含未确认词：availability） |
| `Texture` | TransTableReference | 9/45 | TRAN Wargame2InGameHUDResource; TRAN UIWargame2InGameAlertMessagesResource; TRAN LogicManagers | 贴图 |
| `ActivationCost` | MapList | 6/45 | Map[1]; Map[2]; Map[3] | 各工厂激活费修正（-1 = 少 1 点） |
| `ExperienceBonus` | MapList | 6/45 | Map[1]; Map[3]; Map[2] | 各工厂初始经验加成（装甲=坦克 +2） |
| `SlotsAvailable` | MapList | 6/45 | Map[1]; Map[2]; Map[3] | 各工厂卡位加成（装甲=坦克 +4） |
| `IsNavalDeck` | Bool | 1/45 | True | 海军牌组标记 |

## `TShowRoomDeckRuleManager`（1 个实例，9 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `DefaultActivationPoints` | UInt32 | 1/1 | 45 | 默认激活点数（直译） |
| `DefaultCostMatrix` | MapList | 1/1 | MapList[9] | 各工厂默认激活费（9×9） |
| `DefaultSlotMatrix` | MapList | 1/1 | MapList[9] | 各工厂默认卡位数（9×5） |
| `ModifiersForAlliance` | MapList | 1/1 | Map[2] | 修正器联盟（直译） |
| `ModifiersForCoalition` | MapList | 1/1 | MapList[11] | 修正器联盟（直译） |
| `ModifiersForCountry` | MapList | 1/1 | MapList[23] | 修正器国家（直译） |
| `ModifiersForUnitCategory` | MapList | 1/1 | Map[2] | 修正器单位类别（直译） |
| `ModifiersForUnitType` | MapList | 1/1 | MapList[7] | 7 个 UnitTypeToken → 特化修正器 |
| `ValidCombinations` | List | 1/1 | List[672] | 672 条 国家/联盟 × 特化 × 年代 合法性组合 |

## `TDeckConstraints`（672 个实例，4 个属性）

| 属性 | 类型 | 使用率 | 样例 | 含义 |
|---|---|---|---|---|
| `Category` | LocalisationHash | 672/672 | All (no bonus); 1981 to 1985; 1980 and less | 年代类别 A/B/C（或 all） |
| `UnitType` | LocalisationHash | 672/672 | All (no bonus); Motorized; Armored | 特化 token（或 all） |
| `Country` | TableString | 449/672 | 29885; 343; 344 | 国家（或 DC_ALL_NB） |
| `Coalition` | TableString | 223/672 | 29874; 29878; 29879 | 联盟 |

## 其余类

| 类 | 实例数 | 属性数 | 主要属性 |
|---|---|---|---|
| `TDepictionDescriptor` | 15909 | 5 | MeshDescriptor, SelectorId, AdditionalMaterialTags, DisabledOperators, RequireOthersSkeleton |
| `TResourceMultiMaterialMesh` | 10871 | 2 | FileName, UsefulnessMask |
| `TAcknowUnitDescriptor` | 6580 | 9 | Action, FXName, MotherCountry, Priority, TimeBeforeLooping, TypeSpecific |
| `TSoundDescriptor` | 6117 | 4 | Settings_Identifier, TheSoundStream, SoundSettingsForLoading, UseSpecialLoop |
| `TSoundStream` | 5938 | 1 | FileName |
| `TDepictionTemplate` | 5175 | 7 | DepictionAlternatives, Selector, Actions, Operators, SubDepictions, SubDepictionGenerators |
| `TUIResourceTexture` | 5063 | 3 | FileName, UsefulnessMask, AsynchronousTextureSourceCarac |
| `TMountedWeaponDescriptor` | 4986 | 7 | Ammunition, EffectTag, TirEnMouvement, SalvoStockIndex, SalvoStockIndex_ForInterface, AnimateOnlyOneSoldier |
| `TLimitationPerUnit` | 3881 | 4 | Descriptor, NbUnitByLevel, Transporter, SuperTransporter |
| `TTimelyReceiverFactoryCarrier` | 2968 | 1 | DepictionTemplate |
| `TEugBWideString` | 2660 | 1 | Value |
| `TUniteDescriptor` | 2641 | 22 | _ShortDatabaseName, ClassNameForDebug, DescriptorId, Modules, UnitMovingType, NameInMenuToken |
| `TModuleSelectorFilter` | 2248 | 2 | Condition, Descriptor |
| `TCompanyUnitModuleDescriptor` | 2227 | 2 | CompanyDescriptor, ControllerName |
| `TWargameLabelModuleDescriptor` | 2196 | 15 | CompanyName, ControllerName, DisplayDescriptor, HintToken, NATOTexture, RTSTexture |
| `TTurretTwoAxisDescriptor` | 1874 | 13 | AngleRotationMax, AngleRotationMaxPitch, MountedWeaponDescriptorList, NbFX, Tag, TagIndex |
| `TMissileCarriageSubDepictionMissileInfo` | 1824 | 3 | Depiction, MissileIndex, WeaponIndex |
| `TResourceAnimationMapHolder` | 1149 | 1 | ResourceAnimations |
| `TWargameNationDeck` | 936 | 5 | UnitLimitations, BGTitleToken, DescriptionToken, TitleToken, EndOfMissionRules |
| `TTurretUnitDescriptor` | 807 | 10 | AngleRotationMax, AngleRotationMaxPitch, AngleRotationMinPitch, MountedWeaponDescriptorList, NbFX, Tag |
| `TTurretInfanterieDescriptor` | 744 | 4 | MountedWeaponDescriptorList, NbFX, FlyingTimeAndHitPhysicalPropertyName, TargetPositionPhysicalPropertyName |
| `TCompositeHappening` | 742 | 1 | SubHappenings |
| `TMissileCarriageWeaponInfo` | 711 | 4 | Count, MissileType, WeaponIndex, MountingType |
| `TMissileCarriageModuleDescriptor` | 489 | 2 | Connoisseur, ControllerName |
| `TMissileCarriageConnoisseur` | 489 | 3 | MeshDescriptor, PylonSet, WeaponInfos |
| `TActionDescriptorLaunchEffetOnSousMobile` | 477 | 4 | EffetToLaunch, SousMobile, LocalVariables, MaxDuration |
| `TMultipleResourceAnimationMapHolder` | 400 | 1 | ResourceAnimationsList |
| `TUnite_Gdc_AnimationFastAccessor` | 399 | 1 | ResourceAnimationHolder |
| `TMissileCarriageSubDepictionGenerator` | 382 | 3 | MissileCarriageConnoisseur, Pylons, Missiles |
| `TSubDepiction` | 382 | 3 | Depiction, IdName, Anchor |
| `TUniteBehaviourDescriptor` | 372 | 46 | AnimationFastAccessor, CoeffRepositionement, DeathOnExplosionDuration, DecalageSeFire, DeltaDistance, Dispersion |
| `TWeaponModelHolder` | 372 | 4 | DefaultMultiRenderTypeMaterialPack, GfxWeaponModel, GroupDepiction, GfxSecondaryWeaponModel |
| `TSequencingActionHappening` | 365 | 1 | ActionDescriptor |
| `TStrategicMapEventPopupDescriptor` | 365 | 4 | ButtonListToken, DescriptionToken, TitleToken, Texture |
| `TPoolElement` | 335 | 6 | Nb, Price, TypePriority, TransportTypePriority, FixedNb, Required |
| `TActionCall` | 329 | 5 | Action, NamedParams, LocalVariables, MaxDuration, _ShortDatabaseName |
| `TGfxDescriptorAnimation` | 309 | 6 | FastAccesKey, FileName, Mask, UsefulnessMask, PlayInLoop, ForceDuree |
| `TAirplanePhysicsConfiguration` | 284 | 59 | AgilityRadiusInMeter, AileronAngularRangeInDeg, AileronPositionX, AileronPositionY, AileronSizePercent, AirplaneLength |
| `TFuelModuleDescriptor` | 281 | 3 | ControllerName, FuelCapacity, FuelMoveDuration |
| `TMouvementHandlerAirplaneDescriptor` | 279 | 12 | BackLandingGearMeshNodeName, ControllerName, CriticalEffectModule, FlyingAltitude, FrontLandingGearMeshNodeName, GunMuzzleSpeed |
| `TIAGeneralStrategyTransition` | 260 | 3 | Condition, Destination, Origine |
| `TGdcFastAccessKey` | 254 | 4 | Key, Mask, Version, Variant |
| `TAcknowHQIntelDescriptor` | 239 | 11 | FXName, LifeDuration, Priority, TimeBeforeLooping, Version, Volume |
| `TSoundHappening` | 225 | 7 | SoundDesc, SoundDescLR, SoundDescLRList, SoundDescList, RepetitionPeriod, InfiniteLoop |
| `TMouvementHandlerLandVehicleDescriptor` | 211 | 10 | ControllerName, CriticalEffectModule, MaxAcceleration, MaxDeceleration, Maxspeed, TempsDemiTour |
| `TEugBListPBaseClass` | 187 | 1 | Value |
| `TIntrinsicCall_2Param` | 177 | 4 | _ShortDatabaseName, Intrinsic, Param0, Param1 |
| `TUnitSpawnInfos` | 166 | 7 | Descriptor, NbUnitByLevel, Position, SpawnInCompanies, TransportDescriptor, FuelRatio |
| `TFiringHappening` | 161 | 5 | ActionDescriptor, FlyingTimeAndHitPhysicalPropertyName, TargetPositionPhysicalPropertyName, WaitBetweenShot, WorldImpact |
| `TShowRoomNdfDeckPack` | 160 | 4 | MainUnit, ExperienceLevel, OptionalTransport, OptionalSuperTransport |
| `TModernWarfareCommonDamageDescriptor` | 152 | 11 | BlindageProperties, PaliersPhysicalDamages, PaliersSuppressDamages, PhysicalDamagesEffects, StunDamagesRegen, StunDamagesToGetStunned |
| `TSequenceGeneratorDescriptor_Wargame` | 152 | 3 | GeneratorList, ForcedFrontlineRatio, FrontLineType |
| `TBlindageProperties` | 144 | 4 | ArmorDescriptorFront, ArmorDescriptorRear, ArmorDescriptorSides, ArmorDescriptorTop |
| `TTurretSkeletonModuleDescriptor` | 130 | 2 | ControllerName, MeshDescriptor |
| `TIntrinsicCall_3Param` | 124 | 5 | _ShortDatabaseName, Intrinsic, Param0, Param1, Param2 |
| `TConstantFloat` | 115 | 1 | Value |
| `TPinnableValue` | 114 | 3 | _ShortDatabaseName, ExpectedType, InitialValue |
| `TModernWarfareHitRollRule` | 107 | 4 | MinimalCritProbability, MinimalHitProbability, HitProbability, HitProbabilityWhileMoving |
| `TCosmeticTurretOperatorDesc` | 106 | 9 | MaxYAngle, OperatorId, YAxisNode, YAxisPhysicalPropertyName, ZAxisNode, ZAxisPhysicalPropertyName |
| `TSequenceCondition_Compare` | 103 | 6 | Multiplicator, Operator, Value1, Value2, AddToValue2, AddToValue1 |
| `TScannerConfigurationDescriptor` | 99 | 11 | ControllerName, DetectionTBA, PorteeVision, SpecializedDetections, OpticalStrengthAltitude, SpecializedOpticalStrengths |
| `TTurretBombardierDescriptor` | 94 | 6 | FlyingAltitude, FlyingSpeed, MountedWeaponDescriptorList, NbFX, Tag, TagIndex |
| `TPoolModel` | 84 | 2 | ModelList, PoolType |
| `TIAStratModuleDescriptor` | 78 | 5 | ControllerName, InitStage, TypeForPoolSelection, ComportementIAStrat, Fuite_IAStrat |
| `TMouvementHandler_GuidedMissileDescriptor` | 73 | 15 | AngleMaxForRandomMouvUncontrollable, AutoGyr, AutoGyrWhenUncontrollable, ChaosSpeed, ControllerName, FxPropulsionOffToken |
| `TConstantInteger` | 72 | 1 | Value |
| `TMouvementHandlerHelicopterDescriptor` | 69 | 16 | ControllerName, CriticalEffectModule, CyclicManoeuvrability, GFactorLimit, LateralSpeed, Mass |
| `TSoundDescriptorList` | 65 | 2 | Items, PlayInRandomOrder |
| `TPositionModuleDescriptor` | 61 | 15 | ControllerName, GfxDescriptorPorteur, PorteurMustBeVisible, Radius, ClampInWorld, RelativeScanningPosition |
| `TDepictionMissileSelector` | 55 | 5 | Camera, CameraMoverManagerModernWarfare, HighLimit, HighLimitFar, PhysicalProperty |
| `TMacroActionDescriptor_Capture` | 50 | 10 | GenerationType, CaptureMinPoolValue, CaptureType, ProdProperties, NumberOfMacro, PoolModelList |
| `TGfxDescriptorModifyLevelBuild` | 46 | 2 | LevelBuildGeoDatabaseModification, LevelBuildStateGeoDatabaseModification |
| `TGfxLevelBuildGeoDatabaseModification` | 46 | 3 | DefaultMultiRenderTypeMaterialPack, Descriptor, SymbolName |
| `TMacroActionDescriptor_Attack` | 43 | 10 | GenerationType, ProdProperties, TargetSelection, NumberOfMacro, RatioMax, LaunchASAP_RatioMin |
| `TAlias` | 41 | 2 | _ShortDatabaseName, ExpectedType |
| `TIAGeneralStrategy` | 41 | 3 | FirstGenerator, StrategyName, TransitionList |
| `TDepictionAnimationTreeNode` | 39 | 3 | IAStates, Animations, Childs |
| `TSequenceCondition_Phase` | 38 | 1 | PhaseType |
| `TCriticalEffect_ReduceSpeed` | 37 | 4 | Roll, TimeOut, Token, Multiplier |
| `TArmorDescriptor` | 35 | 2 | Name, BaseBlindage |
| `TBombHappening` | 34 | 1 | ActionDescriptor |
| `TSequenceCondition_And` | 34 | 2 | Condition1, Condition2 |
| `TGameplayTerrain` | 31 | 30 | DamageModifierAPVehicle, DamageModifierBulletInfantry, DamageModifierHEInfantry, DamageModifierHEVehicle, DebugColor, DissimulationSliceSizeInGameUnits |
| `TEugBInteger` | 30 | 1 | Value |
| `TGetFromContext_Float` | 29 | 3 | Name, Variability, _ShortDatabaseName |
| `TViewVariantDescriptor` | 28 | 1 | RenderLayerName |
| `TLocalisationDicoResource` | 28 | 2 | DicoToken, FileName |
| `TModernWarfareScannerModuleDescriptor` | 27 | 3 | ControllerName, VisibilityRollRule, _ShortDatabaseName |
| `TModernWarfareVisibilityRollRule` | 27 | 4 | DistanceMultiplierRule, VisibilityRuleDescriptor, TimeBetweenEachIdentifyRoll, IdentifyBaseProbability |
| `TCosmeticSkeletalAnimationOperatorDesc` | 27 | 5 | AnimationFastAccessor, Camera, DefaultAnimationKey, OperatorId, Torso |
| `TAreaEffect` | 26 | 1 | MeshMaterial |
| `TGfxDescriptorInfoPanelEtiquette3D` | 25 | 10 | BackgroundColor, GFxInstanceDirectRenderHandler, Layer, TextColor, TitleBackgroundColor, TitleColor |
| `TSoundSettings` | 25 | 13 | FadeOut_3D_DistanceMax, FadeOut_3D_DistanceMin, Fader_Link, Identifier, Looping, Pitch |
| `TGfxDescriptor` | 25 | 2 | SousElements, _ShortDatabaseName |
| `TModernWarfareOrderableModuleDescriptor` | 24 | 29 | CanStop, ControllerName, CanAskForSupply, CanFollowFormation, CanMove, CanGoGetSupply |
| `TGfxBuilder` | 24 | 1 | GfxDescriptor |
| `TGfxLevelBuildStateGeoDatabaseModification` | 23 | 6 | LevelBuildHierarchyTag, LevelBuildStateGeoDatabaseProxy, LevelBuildSymbolDatabaseProxy, Mode, SymbolName, Undoable |
| `TMacroActionDescriptor_Defense` | 22 | 9 | GenerationType, NumberOfMacro, ProdProperties, RatioMax, PoolModelList, LaunchASAP_RatioMin |
| `TVisibilityModuleDescriptor` | 21 | 3 | ControllerName, UnitStealthBonus, _ShortDatabaseName |
| `TFlagsModuleDescriptor` | 20 | 2 | ControllerName, InitialFlagSet |
| `TMacroActionDescriptor_AirStrike` | 19 | 6 | GenerationType, NumberOfMacro, ProdProperties, TargetSelection, PoolModelList, PoolType |
| `TTextStyle` | 18 | 6 | FontSize, ColorBottom, ColorStroke, ColorUp, Stroke, AllowSmallFont |
| `TModuleModernWarfareSupplyDescriptor` | 18 | 6 | ControllerName, SupplyCapacity, SupplyDescriptor, SupplyPriority, DeploymentDuration, WithdrawalDuration |
| `TCriticalEffect_AddDamages` | 18 | 3 | Damages, Roll, Token |
| `TFunctionCall` | 17 | 3 | _ShortDatabaseName, EffectiveParams, Function |
| `TFunctionDeclaration` | 17 | 3 | _ShortDatabaseName, Code, Params |
| `TCriticalEffect_LoseFuel` | 17 | 4 | LossRatio, Roll, Token, TimeOut |
| `TMacroActionDescriptor_Wait` | 17 | 2 | Duration, GenerationType |
| `TCosmeticMovementSoundOperatorDesc` | 16 | 10 | IdleAndStopOutFadeVelocity, RunInFadeVelocity, RunOutFadeVelocity, RunOutPitchToGo, RunOutPitchVelocity, RunSound |
| `TSelectHappening` | 16 | 2 | Criteria, SubHappenings |
| `TSequenceCondition_Wait` | 16 | 1 | Time |
| `TGfxDescriptorPorteur` | 14 | 5 | _ShortDatabaseName, CreeSoundSlot, AlwaysTeleportASAP, PlaqueSurLeSol, AligneSurLeSol |
| `TMacroActionDescriptor_Test` | 14 | 4 | GenerationType, ProdProperties, TargetSelection, TestType |
| `TGfxDescriptorPath` | 13 | 20 | _ShortDatabaseName, AngularPrecision, ArrowLength, ArrowWidth, Color, EndPathShapeMode |
| `TMacroActionDescriptor_Deploy` | 13 | 5 | GenerationType, NumberOfMacro, ProdProperties, PoolModelList, PoolType |
| `TParamShaderModifierAnimatedDescriptor` | 12 | 8 | DureeIn, ColorStart, ColorEnd, Lissage, Priority, DureeOut |
| `TGfxDescriptorRuseChrono` | 12 | 1 | RuseChronoLabelDescriptor |
| `TCriticalEffect_LimitPrecision` | 12 | 5 | Limitation, Roll, TimeOut, Token, LimitOnMG |
| `TGfxDescriptorCameraFollower` | 12 | 2 | _ShortDatabaseName, MinAltitudeWhileMovingTowardTarget |
| `TCosmeticHaloDesc` | 12 | 5 | CircleDrawer, DefaultRadius, Property, IsFlyer, Progressive |
| `TSmokeModuleDescriptor` | 12 | 6 | Altitude, ControllerName, InitStage, Radius, Terrain, TimeToLive |
| `TConstantLocalisationToken` | 12 | 1 | Value |
| `TUICursorDefinition` | 12 | 2 | HardwareMouseCursorAnimation, RelativeTextPlacement |
| `TGetFromContext_U32` | 11 | 2 | Name, Variability |
| `TGetFromContext_I32` | 11 | 3 | Name, Variability, _ShortDatabaseName |
| `TTypeUnitTag` | 11 | 2 | DebugTagName, DescriptorId |
| `TCriticalEffect_LimitVision` | 10 | 4 | MaxRange, Roll, TimeOut, Token |
| `TCriticalEffect_DisableShoot` | 10 | 3 | Roll, TimeOut, Token |
| `TCriticalEffect_RemoveAmmo` | 10 | 3 | LossRatio, Roll, Token |
| `TFireModuleDescriptor` | 10 | 13 | Altitude, AmmunitionForBurn, ControllerName, InitStage, Radius, TimeBeforeSpreadAttempt |
| `TCosmeticHingeOperatorDesc` | 10 | 3 | Axis, OperatedBone, OperatorId |
| `TSimultaneousAction` | 10 | 2 | Actions, LocalVariables |
| `TGfxDescriptorRotor` | 10 | 6 | BladesBoneName, BlurActionId, NbBlade, RotationAxis, RotationSpeed, RotorBoneName |
| `TMouseCursorAnimation` | 10 | 5 | AnimationCycleTime, HotSpotX, HotSpotY, TextureList, IgnoreContent |
| `TResourceDescriptorTextureAnimation` | 10 | 2 | FileNameList, UsefulnessMask |
| `TMacroActionDescriptor_Supply` | 10 | 6 | GenerationType, NumberOfMacro, ProdProperties, MaintainForever, PoolModelList, PoolType |
| `THudSoundDescriptor` | 9 | 4 | Duration, Priority, SoundDescriptor, Latency |
| `TCriticalEffectModuleDescriptor` | 9 | 8 | _ShortDatabaseName, Bounds, ControllerName, TerrainCriticalEffectTimer, EffectsOnFront, EffectsOnRear |
| `TConstantWideString` | 9 | 1 | Value |
| `TSuppressDamagesEffects` | 8 | 9 | ArtilleryDispersionMultiplier, InfAndCanonDispersionMultiplier, VehiculeDispersionMultiplier, InfAndCanonSpeedModifier, InfDamagesMultiplier, InfFiringRateMultiplier |
| `TModernWarfareTestMoralRollRule` | 8 | 6 | BonusUniteCommandement, ChanceReussite_Min, FrequenceTestMoral, MalusArmeVide, MalusPhysicalDamage, MalusTestsSuccessifs |
| `TDepictionPylonSet` | 8 | 2 | Pylons, IsPod |
| `TUIWeaponCursorDefinition` | 8 | 2 | OverrideRelativeTextPlacement, SoftwareMouseCursorAnimation |
| `TMouseCursorAnimationSoftware` | 8 | 3 | RelativeTargetPointerPlacement, TextureList, AnimationDuration |
| `TMetaCircleDrawer` | 7 | 20 | Camera, Color, GeometrySubTiling_OneCircle, MaxRadiusExpander, MaxRange, MaxStepCount |
| `TUnitListCompanyModuleDescriptor` | 7 | 7 | CompanyMergeRadius, ControllerName, NbUniteInCompagnieMax, NbUniteInCompagnieToSpawn, PorteurDescriptor, CanBeSupplied |
| `TMultiPylonSet` | 7 | 3 | BombPylonSet, DefaultPylonSet, PodPylonSet |
| `TParagraphStyle` | 6 | 2 | VerticalAlignment, Alignment |
| `TFxHandler` | 6 | 3 | Action, Event, Fx |
| `THierarchicalASEModelSkeletonMask` | 6 | 4 | MaskUnionCode, DefaultWeight, Weights, AnimationSlot |
| `TModernWarfareExperienceLevelDescriptor` | 6 | 26 | Artillerie_Dispersion, ChanceReussite_TestMoral, DispersionMultiplier, Infanterie_Coef_Dommages, Infanterie_Effet_Sonne, MargeDeReussite_Critique |
| `TShowRoomNdfDeck` | 6 | 6 | ConstraintUnitType, NameToken, UnitPacks, ConstraintCategory, Nationality, ConstraintCountry |
| `TLabelTransformationComposition` | 5 | 2 | _ShortDatabaseName, Transformations |
| `TTFSCommand_UISymbol` | 5 | 5 | BBMax, BBMin, ShaderDescriptor, Texture, UseTextColor |
| `THaloModuleDescriptor` | 5 | 3 | ControllerName, Depiction, IsFlyer |
| `TStateEngineModuleDescriptor` | 5 | 4 | ControllerName, InitialStateId, StateEngineUpdateMode, _ShortDatabaseName |
| `TCriticalEffect_ReduceIdentification` | 5 | 3 | Roll, TimeOut, Token |
| `TModernWarfareCadavreModuleDescriptor` | 5 | 14 | CadavreDuration, ControllerName, FadingDuration, ExplodeAtEnd, ModulesToSteal, FxBinderBurning |
| `TCosmeticRotorPortingDesc` | 5 | 2 | OperatorId, RotorPack |
| `TGfxDescriptorRotorPack` | 5 | 1 | ListeRotor |
| `TAreaColor` | 5 | 1 | Color |
| `TFeedbackLabelDescriptor` | 5 | 11 | FinalOffset, LabelReferentiel, ParagraphStyle, TextStyle, TextTypeface, TotalTime |
| `TWargameDeckEndOfMissionRules` | 5 | 2 | ComboToRebuild, TransportsNotToSave |
| `TDynamicCampaignEventDescriptor` | 5 | 4 | ClientType, ColorForDebug, DescriptorId, StringForDebug |
| `TGfxDescriptorPathZonePortee` | 4 | 35 | _ShortDatabaseName, AlphaExpansionMax, AlphaExpansionMin, AlphaMax, AlphaMin, AngularPrecision |
| `TGracePeriodStepForDeploiementTimer` | 4 | 2 | GracePeriodMultiplicator, TimeMaxInSecond |
| `TRuseChronoLabelDescriptor` | 4 | 12 | FadeDuration, LabelReferentiel, OpacityControlByFloat, ParagraphStyleName, ParagraphStyleTimer, TextStyleName |
| `TCosmeticChassisPortingDesc` | 4 | 2 | ChassisDescriptor, OperatorId |
| `TGfxDescriptorChassis` | 4 | 25 | Coef_Bruit_Sur_Pente, Coef_Bruit_Sur_Ressort, Coef_Bruit_Sur_Roulis, Coef_Sur_Pente_Relation_Acceleration, Coef_Sur_Pente_Relation_Terrain, Coef_Sur_Roulis_Relation_Rotation |
| `TAdditionalMaterialTags` | 4 | 1 | Tags |
| `TGfxDescriptorChassis_Operator` | 4 | 4 | Amortissement, Attraction, Debattement_Max, Debattement_Min |
| `TModernWarfareLabelTransformation` | 4 | 7 | _ShortDatabaseName, Camera, ConstnessFactor, PostTranslate, ScalePerAltitudeConstReso, Scene2D |
| `TGfxDescriptorDebugLabel` | 4 | 4 | _ShortDatabaseName, DebugLabelDescriptor, GFxInstanceDirectRenderHandler, VisibilityRange |
| `TDebugLabelDescriptor` | 4 | 10 | DefaultColor, DefaultLineColor, LabelReferentiel, Margins, ParagraphStyle, TextStyle |
| `TModularUnitDescriptor` | 4 | 4 | _ShortDatabaseName, DescriptorId, Modules, WorldIndex |
| `TMacroActionDescriptor_Reco` | 4 | 7 | GenerationType, MaintainDescriptor, MaintainForever, MaxNumberOfReco, NumberOfMacro, PoolModelList |
| `TGFxInstanceDirectRenderHandler` | 3 | 1 | Scene |
| `TWargameStrategicGamePhaseDescriptor` | 3 | 5 | GamePhaseType, NextPhase, GameTimeDurationInFrames, IsTimerPaused, RealTimeDurationInSeconds |
| `TLinkTeamModuleDescriptor` | 3 | 1 | ControllerName |
| `TCriticalEffect_DisableShootInMotion` | 3 | 3 | Roll, TimeOut, Token |
| `TCriticalEffect_ReduceRotation` | 3 | 3 | Multiplier, Roll, TimeOut |
| `TCriticalEffect_IncreaseFuelConsumption` | 3 | 4 | Multiplier, Roll, TimeOut, Token |
| `TCosmeticStateDBWriterOperatorDesc` | 3 | 4 | LevelBuildStateGeoDatabaseProxy, Mask, Radius, Value |
| `TPhysicalDamagesEffects` | 3 | 5 | CanonFiringRateMultiplier, VehiculeChassisRotationSpeedModifier, VehiculeFiringRateMultiplier, VehiculeSpeedModifier, VehiculeTurretRotationSpeedModifier |
| `TUnitIdleManagerWatchForwardDescriptor` | 3 | 7 | Spread, TurretRotationSpeedMultiplier, WaitMaxInSeconds, WaitMinInSeconds, UseCustomVerticalAngles, VerticalAngleMax |
| `TCosmeticDegatFXOperatorDesc` | 3 | 4 | FXBoxCount, FXKey1Name, FXKey2Name, Scale |
| `TCosmeticLaunchActionDesc` | 3 | 2 | ActionId, OperatorId |
| `TInfoAxeRotation` | 3 | 3 | AngleMaxDegree, AngleMinDegree, AxeRotation |
| `TModuleGuidedMissileDescriptor` | 3 | 5 | Apparence, ControllerName, Mouvement, Position, Guidance |
| `TLabelTransformPostTranslate` | 3 | 1 | Translation |
| `TGetFromContext_String` | 3 | 2 | Name, Variability |
| `TPiggyBankDescriptor` | 3 | 1 | CurrencyType |
| `TEugBFloat` | 3 | 1 | Value |
| `TModernWarfareSupplyDescriptor` | 2 | 10 | AmmunitionSupplyBySecond, AmmunitionSupplyCostBySecond, FuelSupplyBySecond, FuelSupplyCostBySecond, HealthSupplyBySecond, HealthSupplyCostBySecond |
| `TNdfVectorList` | 2 | 1 | VectorList |
| `TResourceTexture` | 2 | 2 | FileName, UsefulnessMask |
| `TGamePhaseManagerDescriptor` | 2 | 2 | GamePhaseDescriptorList, InitPhaseType |
| `TTFSCommand_StyleChange` | 2 | 1 | Style |
| `TFlareModuleDescriptor_MW` | 2 | 7 | BonusTimeBetweenFlareByProjectile, ControllerName, DistanceActivation, MinimalTimeBetweenFlare, SweepAngle, TimeBetweenFlare |
| `TModernWarfareExperienceModuleDescriptor` | 2 | 4 | ControllerName, ExperienceGainBySecond, KillExperienceBonus, CanWinExperience |
| `TCommandManagerModuleDescriptor` | 2 | 3 | ControllerName, DeploymentDuration, WithdrawalDuration |
| `TCapturableModuleDescriptor` | 2 | 3 | ControllerName, _ShortDatabaseName, RadiusCapture |
| `TModuleSelectorCondition_ParamEquals_Integer` | 2 | 2 | ParamId, ParamValue |
| `TModuleSelectorCondition_OR` | 2 | 2 | A, B |
| `TModuleFxLauncherDescriptor` | 2 | 5 | _ShortDatabaseName, Apparence, ControllerName, Handlers, Position |
| `TCriticalEffect_EvacuateAirplane` | 2 | 2 | Roll, Token |
| `TCosmeticMovementFXOperatorDesc` | 2 | 3 | FXName, OperatorId, OnWater |
| `TCosmeticMvtCarouselOperatorDesc` | 2 | 5 | OperatedBone, OperatorId, RPM, WaitTimeInSeconds, CoveragePercentage |
| `TTransporterCompanyModuleDescriptor` | 2 | 2 | ControllerName, LoadRadius |
| `TLevelBuildFXEntryRemapper` | 2 | 1 | ActionDescriptorMap |
| `TConstantBool` | 2 | 1 | Value |
| `TIntrinsicCall_NParam` | 2 | 2 | Intrinsic, Params |
| `TCityLabelDescriptor` | 2 | 9 | Camera, FadeTime, LabelDrawer, LabelManager, LabelReferentiel, MaxDistance |
| `TContinuousSoundImpactHappening` | 2 | 5 | SoundDescHighCadence, SoundDescHighCadenceLR, SoundDescLowCadence, SoundDescLowCadenceLR, WaitBetweenShotLimit |
| `TImpactHappening` | 2 | 1 | Happenings |
| `TTeamCurrencyManagerModuleDescriptor` | 2 | 2 | ControllerName, PiggyBanks |
| `TSequenceCondition_Not` | 2 | 1 | Condition |
| `TCurrentSavingVersion` | 1 | 1 | VersionNum |
| `TAirplaneConstantesModernWarfareDescriptor` | 1 | 5 | EvacuationAltitude, EvacuationAngle, EvacWinchesterToutesLesArmesPrincipales, TargetLostTimeInSeconds, TempsEntreDeuxDecollagesEnSecondes |
| `TModernWarfareArrivalFormationConstantes` | 1 | 6 | CompanySpacingDepth, CompanySpacingDepthBoats, CompanySpacingWidth, CompanySpacingWidthBoats, FrontLineMinimalSize, UnitSpacingWidth |
| `TFormationConstantes` | 1 | 9 | DistanceCategorySuivante, EspaceEntreSection, EspaceEntreSectionEnMouvement, EspaceEntreSectionProfondeur, EspaceEntreSectionProfondeurEnMouvement, LargeurLigne |
| `TEvaluationMenaceConstantesDescriptor` | 1 | 1 | CercleMenace |
| `TModernWarfareResourcesAccesser` | 1 | 2 | MoralPointResource, PoliticalPointResource |
| `TStrategicActionConstantsDescriptor` | 1 | 43 | ArmeChimique, ArmeChimique_Effect_Otan, ArmeChimique_Effect_Pacte, ArmeChimique_PenaltieCohesion, BombardementAerien, BombardementAerien_Effect_Otan |
| `TModernWarfareTacticalGameRulesHelper` | 1 | 6 | ConquestModeStepMessageInPercent, ConquestTimeToShowMessageInSecond, EconomyBleedConstante, EconomyModeStepMessageInPercent, EconomyTimeOfGraceInMinutes, EconomyTimeToShowMessageInSecond |
| `TBatimentPaths` | 1 | 4 | ByPass, FactoryEntry, Height, Radius |
| `TModernWarfarePlayerXPCalculatorDescriptor` | 1 | 16 | BonusEvaluable, GameDurationXPEvaluable, TotalXPEvaluable, VictoryLevelXPEvaluable, WinstreakMultiplierEvaluable, XPMultiplierCampaign |
| `TGetFromContext_Bool` | 1 | 2 | Name, Variability |
| `TStrategicMapAutoResolveCalculatorDescriptor` | 1 | 7 | CohesionEvaluable, DeckValueEvaluable, MoralEvaluable, PartialResultEvaluable, SupportBonusEvaluable, TotalEvaluable |
| `TIntrinsicCall_1Param` | 1 | 3 | _ShortDatabaseName, Intrinsic, Param |
| `TAcknowHQIntelContainerDescriptor` | 1 | 1 | Content |
| `TAcknowManagerDescriptor` | 1 | 2 | AcknowHqIntelContainer, AcknowUnitContainer |
| `TAcknowUnitContainerDescriptor` | 1 | 1 | Content |
| `TSoundManager` | 1 | 1 | SoundDescriptors |
| `TSoundAndMusicSwitchDescriptor` | 1 | 4 | AcknowManagerDescriptor, SoundServiceVolumesDescriptor, TriggMusicDynamicEventDelay, TriggMusicDynamicEventEnabled |
| `TBase_Apparence_Constante` | 1 | 12 | Cowering_SeuilActivation, Cowering_Show, DeactivateAllMultiRenderTypeMaterialPack, MultiRenderTypeMaterialPack_Forest, MultiRenderTypeMaterialPack_ForestStealth, MultiRenderTypeMaterialPack_GhostBuilding |
| `TParamShaderModifier_Constante` | 1 | 12 | Cowering, DeactivateAllMode, DeactivateAllMultiRenderTypeMaterialPack, ForceRevealed, Forest, InBuilding |
| `TBaseUniteConstantes` | 1 | 19 | GfxCercleCheminPorteeMax, GfxCercleCheminPorteeMaxRaytrace, GfxCercleDispersion, GfxCercleZoneVision, GfxChemin, GfxCheminGhost |
| `TGfxDescriptorPorteurGroupHelper` | 1 | 1 | _ShortDatabaseName |
| `TPathAndArrowSizeMultiplierHelper` | 1 | 2 | HelperVisibility, LineSizeMultiplierParam |
| `TVisionCircle3Renderer` | 1 | 6 | Camera, MeshMaterial, MinRadiusToBeVisible, ViewVariantDescriptor, World, WorldFloorProxy |
| `THelperVisibility` | 1 | 3 | Camera, RangeList, World |
| `TWargameGamePhaseDescriptor` | 1 | 2 | GamePhaseType, ZoneManagerDescriptor |
| `TDeploiementGamePhaseDescriptor` | 1 | 4 | GamePhaseType, GracePeriodForTimer, StepList, ZoneManagerDescriptor |
| `TCommandementZoneManagerDescriptor` | 1 | 20 | AerialCorridorLocationFeedbackDescriptor, AerialCorridorLocationFeedbackSize, AreaBlockedZoneEffect, AreaDefaultEffect, AreaManagerProxy, CommandPointFeedbackDescriptor |
| `TDeploiementZoneManagerDescriptor` | 1 | 19 | AerialCorridorLocationFeedbackDescriptor, AerialCorridorLocationFeedbackSize, AreaDefaultEffect, AreaManagerProxy, CommandPointFeedbackDescriptor, EnemyAerialCorridorLocationFeedbackDescriptor |
| `TTextFormatScript` | 1 | 1 | Commands |
| `TLabelTransformVerticalQuantizedOrientation` | 1 | 5 | Camera, DynamicOrientationAnimDuration, DynamicOrientationHysteresisFactor, DynamicOrientationTimeConstante, IsLabelHorizontal |
| `TLabelTransformPostTranslateForArea` | 1 | 1 | _ShortDatabaseName |
| `TAllUnits` | 1 | 1 | PlayableUnits |
| `TDebugModuleDescriptor` | 1 | 3 | _ShortDatabaseName, ControllerName, Modules |
| `THeliApparenceModuleDescriptor` | 1 | 1 | ControllerName |
| `TBuildingModuleDescriptor` | 1 | 6 | BatimentPaths, BuildPolicy, ControllerName, DistanceToRoad, Margin, TypeBatiment |
| `TTargetCoordinatorModuleDescriptor` | 1 | 1 | ControllerName |
| `TInflammableModuleDescriptor` | 1 | 1 | ControllerName |
| `TSelectionModuleDescriptor` | 1 | 3 | ControllerName, IsHighlightable, IsSelectable |
| `TAttacheAeroportModuleDescriptor` | 1 | 1 | ControllerName |
| `TGhostManagerDescriptor` | 1 | 2 | _ShortDatabaseName, ControllerName |
| `TCriticalEffect_ReduceHelicoManiability` | 1 | 4 | Multiplier, Roll, TimeOut, Token |
| `TCriticalEffect_Disrupt` | 1 | 3 | Roll, TimeOut, Token |
| `TCriticalEffect_DieDieDie` | 1 | 2 | Roll, Token |
| `TCosmeticWheelsOperatorDesc` | 1 | 1 | OperatorId |
| `TWreckageAndLodSelector` | 1 | 14 | Camera, CameraMoverManagerModernWarfare, CommandNameWhenOptionChanges, HighKey, HighMidLimit, LowKey |
| `TModernWarfareVisibilityRollRuleDescriptor` | 1 | 12 | IdentifyAgainLessThanTime1Modifier, IdentifyAgainLessThanTime2Modifier, IdentifyAgainLessThanTime3Modifier, MediumDistanceModifier, MediumDistancePercent, MovingTargetModifier |
| `TModernWarfareDistanceMultiplierRollRuleDescriptor` | 1 | 6 | MultiplierAtMaxRange, MultiplierAtMaxRangeWhileMoving, MultiplierAtMinRange, MultiplierAtMinRangeWhileMoving, ProbabilityExponent, ProbabilityExponentWhileMoving |
| `TCosmeticCaterpillarTrackOperatorDesc` | 1 | 1 | OperatorId |
| `TUnitIdleManagerDCADescriptor` | 1 | 5 | Spread, TurretRotationSpeedMultiplier, VerticalAngleMax, WaitMaxInSeconds, WaitMinInSeconds |
| `TPointCloudProviderOperatorDesc` | 1 | 3 | Camera, OperatorId, PointCloudProvider |
| `TLinkToDistrictModuleDescriptor` | 1 | 2 | ControllerName, RelativeScanningPosition |
| `TAirplaneModuleDescriptor` | 1 | 2 | ControllerName, EvacuationTime |
| `TTargetManagerModuleDescriptor` | 1 | 1 | ControllerName |
| `TGroupableUnitModuleDescriptor` | 1 | 1 | ControllerName |
| `TUnitLevelBuildViewDescriptor` | 1 | 18 | Camera, CaseInfoKey, DefaultFxRemapper, FxMode, ImposteurSystemProxy, JobPriority |
| `TLodSelector` | 1 | 9 | Camera, CameraMoverManagerModernWarfare, HighKey, HighMidLimit, LowKey, LowNoneLimit |
| `TModuleSelectorCondition_AND` | 1 | 2 | A, B |
| `TDepictionPylonSelector` | 1 | 4 | Camera, CameraMoverManagerModernWarfare, HighLimit, HighLimitFar |
| `TCosmeticTorsoTwisterOperatorDesc` | 1 | 2 | OperatedBone, OperatorId |
| `TModuleSelectorCondition_ParamEquals_Boolean` | 1 | 1 | ParamId |
| `TGameplayArmeArmureContainer` | 1 | 1 | Values |
| `TFloatArmeArmureContainer` | 1 | 1 | Values |
| `TLabelTransformVerticalFollowView` | 1 | 2 | Camera, ZOrientation |
| `TLabelTransformFakePerspective` | 1 | 4 | Camera, ConstnessFactor, ScalePerAltitudeConstReso, Scene2D |
| `TLabelTransformPreTranslate` | 1 | 1 | Translation |
| `TNewObjectiveManager` | 1 | 1 | SceneForCallbacks |
| `TGfxProperties` | 1 | 1 | World |
| `TLabelTransformFaceCam` | 1 | 1 | Camera |
| `TLabelTransformPixelConstant` | 1 | 2 | Camera, Scene2D |
| `TLabelManager` | 1 | 3 | Camera, SceneForCallbacks, SortLabelsMode |
| `TLabelDrawer` | 1 | 2 | RenderLayersManager, ShaderDescriptorTextureColorOverlay |
| `TLabelRenderLayersManager` | 1 | 2 | Camera, RenderLayerArray |
| `TMountainLabelDescriptor` | 1 | 13 | Camera, FadeTime, LabelDrawer, LabelManager, LabelReferentiel, MaxDistance |
| `TUICadreDrawer` | 1 | 2 | CartoucheMaterial, RenderLayersManager |
| `TMimeticWorldDescriptor` | 1 | 3 | CameraMoverProxyForDebug, Happenings, World |
| `TOrderDescriptorManager` | 1 | 1 | OrderDescriptors |
| `TTacticalMapScreenShotGenerationHelper` | 1 | 8 | Camera, CameraMoverClient, InterfaceLayerArraysToHide, InterfaceLayersToHide, InterfaceValuesToHide, Scene3D |
| `TUITacticalShootingLoSResource` | 1 | 8 | DashedLineSize, MeshMaterialLine, RenderLayerLine, VisionLineBlockedColor, VisionLineInefficientColor, VisionLineOutOfRangeColor |
| `TModernWarfareUnitDescriptorResource` | 1 | 32 | AccuracyAndHEAPPowerAndArmorIndexColorEvaluable, AccuracyEvaluable, AmmoCapacityIndexColorEvaluable, ArmorsToken, AutonomyIndexColorEvaluable, BombsToken |
| `TUniteDescriptorBarycentre` | 1 | 5 | _ShortDatabaseName, ClassNameForDebug, DescriptorId, GfxDescriptorPorteur, Modules |
| `TMouvementHandler_BarycentreModuleDescriptor` | 1 | 1 | ControllerName |
| `TUniteDescriptorConstantes` | 1 | 3 | AllianceUnitDescriptor, GroupUnitDescriptor, TeamUnitDescriptor |
| `TModernWarfareTeamAirportModuleDescriptor` | 1 | 2 | ControllerName, SupplyDescriptor |
| `TTeamDeckModuleDescriptor` | 1 | 1 | ControllerName |
| `TWargameTeamProductionModuleDescriptor` | 1 | 1 | ControllerName |
| `TModernWarfareTechnologieManagerDescriptor` | 1 | 1 | ControllerName |
| `TWargameEventInfoManagerDescriptor` | 1 | 4 | ControllerName, HudSoundManager, SoundAcknowUnitDuration, SoundAcknowUnitPriority |
| `TWargameTacticalBattleTeamDescriptionModuleDescriptor` | 1 | 1 | ControllerName |
| `TLinkAllianceModuleDescriptor` | 1 | 1 | ControllerName |
| `TAllianceDescriptionModuleDescriptor` | 1 | 1 | ControllerName |
| `TGroupModuleDescriptor` | 1 | 2 | _ShortDatabaseName, ControllerName |
| `TModernWarfareUniteDescriptorConstantes` | 1 | 6 | BatimentGhostDescriptor, FakeTargetInGeoDBDescriptor, ModernWarfareStrategicAllianceDescriptor, ModernWarfareStrategicTeamDescriptor, ModernWarfareVictoryPointDescriptor, UnitGhostDescriptor |
| `TTeamStrategicActionModuleDescriptor` | 1 | 1 | ControllerName |
| `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` | 1 | 1 | ControllerName |
| `TModernWarfareStrategicTeamInviteModeModuleDescriptor` | 1 | 1 | ControllerName |
| `TStrategicAllianceDescriptionModuleDescriptor` | 1 | 1 | ControllerName |
| `TWorldConstantes` | 1 | 5 | GfxTextAdjustedArtilleryShot, GfxTextCritic, GfxTextDebugIA, GfxTextStun, HelperVisibility |
| `TWorldInterface` | 1 | 17 | AcknowHQ, Damage, DeadUnit, FeedbackTextManager, GfxAffichageInfoCurseur, GfxPorteurUnderCursor |
| `TVisibilityRangeContainer` | 1 | 1 | ItemList |
| `TPathDrawingManager` | 1 | 1 | PathDrawerBank |
| `TFeedbackTextManager` | 1 | 1 | FeedbackDescriptors |
| `TCurrentSelectionFeedbackManager` | 1 | 3 | SpawnLocationFeedback, TacticalFeedbackResource, UnitsToken |
| `TCurrentProductionFeedbackManager` | 1 | 3 | SpawnLocationFeedback, TacticalFeedbackResource, UnitsToken |
| `TScriptZoneManagerDescriptor` | 1 | 11 | AreaDefaultEffect, AreaManagerProxy, CommandPointFeedbackDescriptor, ReinforcementLocationFeedbackDescriptor, ReinforcementLocationFeedbackSize, ReinforcementTextAirFeedbackDescriptor |
| `TGfxDescriptorUnderCursor` | 1 | 1 | _ShortDatabaseName |
| `TGfxDescriptorTexte` | 1 | 9 | _ShortDatabaseName, Calque, Camera, Color, FontSize, FreeTypeGenerator |
| `TDynamicPathDrawerDescriptor` | 1 | 9 | FadingOffDuration, FarClipOffset, GfxPath, GrowingDuration, HelperVisibility, NearClipOffset |
| `TUIWargame2TacticalShootingFeedbacksResource` | 1 | 2 | CursorResource, LoSResource |
| `TPathStateDescriptorStraight` | 1 | 1 | GradientLength |
| `TUITacticalShootingCursorResource` | 1 | 29 | BlankHardwareCursor, BlinkInterval, BonusDisplayWaitDuration, BonusDisplayWriteDuration, Camera, CursorColor_Blocked |
| `TStrategicMapZoneManagerDescriptor_MW` | 1 | 4 | AreaDefaultEffect, AreaManagerProxy, MoveOrderManagerProxy, ReinforcementArrowManagerProxy |
| `TPathGroupManager` | 1 | 4 | AngleScreenSpaceInDegreesSplitCeil, DistanceScreenSpaceSplitCeil, HelperVisibility, PathDrawingManager |
| `TInterfaceInGameResources` | 1 | 3 | UIWargame2InGameAlertMessagesResource, UIWargame2InGameHUDResource, UIWargame2InGameManagerHandler |
| `TSelectionDisplayOrderWargame` | 1 | 1 | NATOIconOrder |
| `TTypeListForPlane` | 1 | 1 | TypeListForPlane |
| `TWargameIALogicAccesser` | 1 | 3 | InGameLogicIATo3D, ShowRoomLogicIATo3D, StrategicLogicIATo3D |
| `TWargameInGameLogicIATo3D` | 1 | 1 | LogicManagerHandler |
| `TWargameStrategicLogicIATo3D` | 1 | 1 | LogicManagerHandler |
| `TWargameShowRoomLogicIATo3D` | 1 | 1 | LogicManagerHandler |
| `TModernWarfareUnitRatioDescriptor` | 1 | 11 | DiscretionColorStep, JaugeColorStepScore, JaugeColorStepUnitInfo, MaxAccuracyRatio, OptiqueAirColorStep, OptiqueBoatColorStep |
| `TIASkirmishList` | 1 | 3 | IAStrategyConfiguration, IAStrategyListForSoloCampaign, IATestAntiRegressionDescriptor |
| `TIASkirmishDescriptor` | 1 | 6 | GeneralStrategy, MissionAndFriendList_OnlyForTest, MissionAndTargetList_OnlyForTest, MissionAndUnitList_OnlyForTest, NeverMiss, NoCrit |
| `TSequenceCondition_Or` | 1 | 2 | Condition1, Condition2 |
| `TMacroActionDescriptor_Harass` | 1 | 4 | GenerationType, NumberOfMacro, PoolModelList, ProdProperties |
| `TDeckAttributes` | 1 | 6 | MapCoalitionToCountry, MapFactionToCoalition, MapFactionToCountry, MapUnitCategoryToDate, UnitCategoryList, UnitTypeList |
| `TWargameDecks` | 1 | 2 | DecksByMission, DefaultDeckByNation |
| `TUIWargameDeckConstraintManager` | 1 | 4 | ResourcesForCategory, ResourcesForCoalition, ResourcesForCountry, ResourcesForUnitType |
| `TShowRoomNdfDeckManager` | 1 | 1 | DecksByNation |
| `TShowRoomDeckSerializer` | 1 | 11 | Categories, Coalitions, CountriesNATO, CountriesPACT, MaxExperienceLevel, MaxNbSuperTransports |
| `TEnumResourceList` | 1 | 1 | Values |
| `TEugBBoolean` | 1 | 1 | Value |
| `TEnumAlertMessageType` | 1 | 1 | Values |
| `TEnumUnitTypeForPool` | 1 | 1 | Values |
| `TEugBDicoPBaseClass` | 1 | 1 | Value |
