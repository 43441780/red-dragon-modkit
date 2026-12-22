# 红龙 NDF 模块分析 · 总览

> 2026-12-21 · 6 个子 Agent 分组逐类分析（只写各自的 `docs/modules/0N-*.md`）。
> 数据：原版 `data/ndf/everything.ndfbin`（375 类 / 1,996 属性 / 126,019 对象 / 2,204 个地面单位）。
> **全部是静态数据 + 文档分析；尚未进游戏实测**（各文档里的实验是"待做"，不是结果）。
> 证据等级：确定（数据/文档直接可证）/ 推测 / 不确定——每节都标了。

## 1. 六份文档

| 文档 | 覆盖 | 类数 | 行数 | 实验条数 |
|---|---|---:|---:|---:|
| [01-weapons.md](01-weapons.md) 武器链 | 武器管理器、炮塔(双轴/单管/步兵)、挂载、弹药、命中规则、导弹挂载/武器信息 | 9 | 267 | 16 |
| [02-defense.md](02-defense.md) 伤害 / 装甲 / 致命伤 | 伤害模块、公共伤害、护甲组+护甲、掉血/压制效果、22 个致命效果、易燃、士气规则 | 22 | 275 | 28 |
| [03-visual.md](03-visual.md) 外观 / 表现 / 动作 | 外观模块、载体、外观模板、LOD 描述符、网格资源、图像资源、光环、happening / ActionCall / 开火动作 | 14+ | 298 | 12 |
| [04-move-sense.md](04-move-sense.md) 移动 / 感知 / 经验 | 陆上/直升机/飞机/导弹移动处理器、燃料、观瞄配置、侦测、隐蔽、经验、飞机物理 | 13 | 296 | 20 |
| [05-identity-logic.md](05-identity-logic.md) 身份 / 牌组 / 逻辑 | 类型模块、班组、Flags、LinkTeam、位置、目标协调、选中、调试、AI 战略、状态机、TModuleSelector(+Filter)、Orderable、TypeUnitTag | 14 | 301 | 11 |
| [06-misc.md](06-misc.md) 运输 / 残骸 / 杂项 | 可运输、运输、Ghost、Cadavre、指挥、战斗群组、干扰弹、机场、补给、可占领、炮塔骨架 | 11 | 285 | 15 |

合计：**约 83 个类 / 1,722 行 / 102 条实验候选**。

## 2. T-34-85M 的 25 条模块表项 → 看哪份文档

| # | controller | 实现类 | 文档 |
|---:|---|---|---|
| 1 | TypeUnitController | TTypeUnitModuleDescriptor | 05 |
| 2 | FlagsController | TFlagsModuleDescriptor | 05 |
| 3 | CriticalEffectController | TCriticalEffectModuleDescriptor | 02 |
| 4 | TargetCoordinatorController | TTargetCoordinatorModuleDescriptor | 05 |
| 5 | PositionController | TPositionModuleDescriptor | 05 |
| 6 | InflammableController | TInflammableModuleDescriptor | 02 |
| 7 | LinkTeamController | TLinkTeamModuleDescriptor | 05 |
| 8 | ExperienceController | TModernWarfareExperienceModuleDescriptor | 04 |
| 9 | CompanyUnitController | TCompanyUnitModuleDescriptor | 05 |
| 10 | VisibilityController | TVisibilityModuleDescriptor | 04 |
| 11 | MainApparenceController | TApparenceModelModuleDescriptor（直挂） | 03 |
| 12 | WeaponManagerController | TWeaponManagerModuleDescriptor | 01 |
| 13 | DamageController | TModernWarfareDamageModuleDescriptor | 02 |
| 14 | HaloController | THaloModuleDescriptor | 03 |
| 15 | MouvementHandlerController | TMouvementHandlerLandVehicleDescriptor | 04 |
| 16 | FuelController | TFuelModuleDescriptor | 04 |
| 17 | ScannerConfigurationController | TScannerConfigurationDescriptor | 04 |
| 18 | ScannerController | TModernWarfareScannerModuleDescriptor | 04 |
| 19 | TransportableController | TTransportableModuleDescriptor（直挂） | 06 |
| 20 | GhostManagerController | selector → TGhostManagerDescriptor（无 Default，条件） | 06 |
| 21 | CadavreController | selector → TModernWarfareCadavreModuleDescriptor（无 Default，条件） | 06 |
| 22 | IAStratController | TIAStratModuleDescriptor | 05 |
| 23 | StateEngineController | TStateEngineModuleDescriptor | 05 |
| 24 | DebugController | TDebugModuleDescriptor（直挂） | 05 |
| 25 | SelectionController | TSelectionModuleDescriptor | 05 |

链上的子对象（没直接出现在 25 条里但在调用树里）：

- 武器：`TTurretTwoAxisDescriptor` → `TMountedWeaponDescriptor` → `TAmmunition` → `TModernWarfareHitRollRule`（01）
- 防护：`TModernWarfareCommonDamageDescriptor` → `TBlindageProperties` → `TArmorDescriptor`（×4）、`TPhysicalDamagesEffects`、`TSuppressDamagesEffects`、`TModernWarfareTestMoralRollRule`（02）
- 外观：`TTimelyReceiverFactoryCarrier` → `TDepictionTemplate` → `TDepictionDescriptor` → `TResourceMultiMaterialMesh`；`TUIResourceTexture`；`TCompositeHappening` → `TSequencingActionHappening` → `TActionDescriptorLaunchEffetOnSousMobile` → `TActionCall`（03）
- 移动/感知：`TModernWarfareScannerModuleDescriptor` → `TModernWarfareVisibilityRollRule` → 规则描述符（04）

## 3. 跨组结论（最该记住的）

1. **共享是常态，改前必须克隆**：T-34 的 20 个 selector 里只有 3 个私有（TypeUnit #28609 / CompanyUnit #28610 / WeaponManager #28612），其余 17 个共享；`#34437` 致命伤模块被 774 个单位共用、`#36088` 移动模块 83 个、`#36337` 观瞄 24 个；786/1794 个被挂载的弹药被 ≥2 单位共用，107 个命中规则被 2,092 个弹药共用。**只改克隆副本（拼装页的 clone_module）**。
2. **不要把"未用/遗留"对象当模板**：4 个未用伤害模块、2 个未用 Common、`#94080` 没有 BaseBlindage、旧压制效果 `#81090–93`、`TTypeUnitTag`（全库 0 入边/0 出边）、`TPositionModuleDescriptor #125789` 未用。
3. **GhostManager / Cadavre 的 Unset 警告是正常的**：全库 10,918 个 selector 里只有 6 个无 Default，正是这 1+5 个；它们靠 Selection 条件的 Descriptor 选中。**不要补 Default**。
4. **同一字段可能在两处**：`MotherCountry`/`NameInMenuToken` 在单位和 TypeUnit 模块里各一份（2204/2204 全等）；`UnitTypeTokens` 与 TypeUnit `Filters[3]` 在 2,086/2,163 个主件里集合相同（77 个只多海军 token）；改归属要两边一起看。
5. **`ParamId=11` 是场景上下文（1/2），不是"升级等级"**；条件词表是封闭的（ParamEquals_Integer 2,246 个 + 2 个 OR）。谁是军械库/战场还没钉死（实验 E1）。
6. **`Factory`、`MotherCountry` 不是牌的筛选轴**；4 轴 = 悬停名 / 年代(3 token,随 ProductionYear ≤1980 / 1981–85 / ≥1986) / 特化 / 杂项。
7. **单位换算**：距离 米=raw÷74.2857；速度 km/h=raw÷52；T-34 `Maxspeed 2600=50 km/h`、公路 ×2.2=110；高度 `52000=700 m`；探测 `364000=4900 m`；角度是弧度（`AngleRotationMax 6.283185=360°`）。
8. **口径校正（schema_reference 的直译/人工注有误处）**：`TTurretTwoAxisDescriptor.AngleRotationMax` 标注"度"不对（是弧度、且是总射界）；`HasMainSalvo`/`SalvoIsMainSalvo`、`MissileType`、`MountingType` 的语义仍有未定项；`TTypeUnitModuleDescriptor.Filters` 的轴 1/4 文本 hash 未解码。后续可用页面的译文校准改。
9. **`TWeaponManagerModuleDescriptor.Salves` 是 29 槽备弹池**：由挂载 `SalvoStockIndex` 选槽位；2,976 个未写该字段的挂载全部落在 Salves[0] 正值上（缺省等价索引 0）；T-34 AP/HE 共用 `Salves[0]=38`、机枪 `Salves[1]=10`。**不是每炮塔一组独立池**。
10. **`EffectTag ↔ Actions` 硬匹配**：1,636 个同时有外观+武器管理器的单位、3,660 个挂载，EffectTag 第一段 3,660/3,660 在模板 Actions 里命中；3,657/3,660 符合 `TirContinu=True → tir_c，否则 tir`。换效果/加挂载要同步 `TDepictionTemplate.Actions`。
11. **导弹挂载是外观链**：`TMissileCarriageModuleDescriptor`(489) → `TMissileCarriageConnoisseur` 1:1；`WeaponIndex` 711/711 匹配同单位炮塔的 `TagIndex`（不是列表下标）。
12. **TTypeUnit 4,457 = 2,227 selector Default + 2,204 个 P11=2 Filter.Descriptor 覆盖 + 26 直挂**；2,204 个"瘦身件"没有 Filters。`TModernWarfareOrderableModuleDescriptor` 24 个不在 T-34 的 25 条里（挂在公司 `Company_T34_85M` 的 `ModernWarfareOrderable` 条目）。

## 4. 优先实验（从 102 条里挑）

> 方法：克隆单位/模块，**一次只动一个字段**，接回原引用；进游戏对照看数值/行为。
> 完整清单见每份文档末尾（都有优先级、字段、改法、预期观察）。

| 文档 | 首推实验（P0 节选） |
|---|---|
| 01 | E1 `Salves[0]` 38→4：主炮 AP/HE 两行同变 4 → 证明是一个池；E2 `Arme` 44→20 → 卡面穿甲 10→16；E4 `HitProbability` 0.40→0.80 → 多弹药一并变准（先克隆规则） |
| 02 | D1 `MaxDamages` 10→20（同步 MaxHPForHUD）→ 耐久翻倍；D5/D6 前甲 `BaseBlindage` 7→17/34 → 卡面正甲 3→13/30；D15 `LoseFuel.LossRatio` 0.5→1.0, TimeOut 60→0 |
| 03 | EffectTag 改成不存在的 `weapon_effet_tag9` → 开火 FX/声消失；`FileName` 换 `T-34_MID` → 近景变中模；`Actions` 的 tir/tir_c 与 `TirContinu` 的对应 |
| 04 | `Maxspeed` 2600→3900 → 50→75 km/h；`SpeedBonusOnRoad` 1.2→0.0 → 公路 110→50；`PorteeVision 260000→520000`、`DetectionTBA 364000→728000` → 3500→7000 m / 4900→9800 m |
| 05 | P11=2 的 Filter.Descriptor 指到主件副本 / 改 P11=1 → 判定谁是军械库；只改 Filters[3] 追加海军 token ↔ 只删 UnitTypeTokens → 牌组/军械库跟哪边；只改 Filters[2] vs 只改 ProductionYear → 年代读哪边 |
| 06 | `CadavreDuration` 3000→20 → 残骸约 20 秒消失；删 `CommandManager` → 是否失去指挥资格；`SupplyCapacity` 800→2000 → 补给池变大 |

**尚未做**：这些实验一个都还没进游戏跑（本轮全是静态分析/数据统计）。
要执行还需要一条"写回 NDF → 进游戏"的链路：拼装页目前只改 `data/editor/project.json`（草稿），
不能导出回 `.ndfbin`；早期有 `ndf_edit.py` / `deep_clone.py` / `edat_write.py` / `restore_orig.py`（同尺寸标量补丁 + 整对象克隆 + 回写），
但还没有做到"改完能稳定进游戏验证"的端到端流程。下一步建议：先挑 3–5 个 P0 实验、用最少改动跑通一次，再逐个推进。

## 5. 各文档里明确标出的"不确定"（摘要）

- 01：`HasMainSalvo`/`SalvoIsMainSalvo` 的 UI 用途、`MissileType`/`MountingType` 枚举、`HitProbabilityWhileMoving > HitProbability` 的异常规则、TMissileCarriage 是否只影响可见弹体。
- 02：`Roll` 是否 1–10 掷骰区间（强推测）；`LoseFuel` 零超时语义与 Toolkit 原文矛盾；`Disrupt`、`TInflammable` 的实际行为；`AutoOrientation`/`Experience`。
- 03：`THeliApparence` 真实效果、`DefaultMultiRenderTypeMaterialPack` 全同值是否占位、`UsefulnessMask` 位义、Selector 阈值单位、`SousMobile` 与骨架挂点的精确关系、Actions 键第三段语义。
- 04：两个规则描述符的插值公式/WhileMoving 何时生效、Scanner UnitType 枚举、缺字段的回退、`VitesseCombat` 的读取优先级。
- 05：Filters[1]/[4] 的 hash 文本、P11 的 1/2 对应哪个场景、`Selection` 是门控还是兜底、Flags 的位义、TargetCoordinator/Selection/Debug 的实际行为。
- 06：ParamId=11 的 1/2 语义、GhostManager 运行时作用、Capturable/TurretSkeleton 的玩法语义、`WreckUnload*` 等未实测。

## 6. 方法说明

- 每组从 `data/reports/schema_reference.json` 拿类/属性/使用率/样例/含义，从 `data/ndf/everything.ndfbin` 用脚本重算实例数、引用数、共享数和 T-34 链上的具体 id；对照英文社区文档（WGRD Mod Toolkit docs、rd_mod docs）和 `docs/UNIT_AUTHORING_GUIDE.md`。
- 数字可复核：每个"实例数/引用数/覆盖单位数"都是对原库的统计（脚本写在 `%TEMP%`，未进仓库；需要可重跑）。
- 本目录只读分析，**没有改游戏目录、没有改 NDF、没有进游戏测试**；对照实验是下一步。
