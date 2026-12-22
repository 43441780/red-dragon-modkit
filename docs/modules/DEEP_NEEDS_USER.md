# DEEP_NEEDS_USER — 待用户实测清单

**生成时间**：2026-12-22 09:12（北京时间） · **范围**：`data/modules/deep_state.json` 全部 375 个 NDF 类

> **状态**：375/375 深度档案已验收，`deep_state` 全部为 **`needs_user`**（原 `needs_test`）。
> 本轮白天 09:00–12:00 休止前完成全库收尾；自动定时任务已停用。

## 为什么留给用户

每一类的结构、实例、字段、引用图、共享、EXE 静态证据与社区资料都写在 `data/modules/deep/<Class>.json` 与 `docs/modules/deep/<Class>.md`；
但要让 **运行时行为** 从“静态推断”变成“实测结论”，需要实际进游戏或用调试器/内存读值验证。共 **2869 条实验**：`passed` **1** 条（`TMissileCarriageWeaponInfo` EXP-02）、`not_run` **2868** 条，其余未执行。子 Agent 被要求不启动游戏，本轮也没有统一的自动游戏测试通道逐条跑完这 ~2,869 条实验。

## 一页统计

- 类总数：**375**（核心 62 + 其他 313）；`needs_user` 375 / 其他状态 0。
- 置信度：**确定 268 · 推测 105 · 不确定 2**（不确定：`TGhostManagerDescriptor`、`TFloatArmeArmureContainer`）。
- 实验：**2869 条**（`passed` 1，`not_run` 2868）；0 tests 的类：0 个。
- 档案中 open_questions 合计 **4678** 条；sources 合计 **7269** 条；evidence 合计 **6190** 条。
- 逐类 `status` 也写为 `needs_user`（`data/modules/deep/<Class>.json` 顶部）。

## 使用方式

1. 打开本表定位类：`data/modules/deep/<Class>.json` 的 `tests[]` 是实验规格（每项含 `id`、`status`、`what`、`result`（预期观察/判据））。
2. 优先挑 `confidence` 为 推测/不确定、或涉及全局共享对象/会影响很多单位的类。
3. 读 `docs/modules/DEEP_ERRATA.md`（E-001 系列）再看结果：旧档中的 `TRAN[n]` 名多为 IMPR import 误读，不能凭旧 name 判断语义。
4. 写回与测试通道：见 `docs/modules/TEST_PLAN.md`、`docs/modules/EXPERIMENT_LOG.md`、`docs/modules/TEST_PROTOCOL.md`（若名不同以目录为准）；旧 EXP-01/02 是已执行样本。
5. 每跑通一条，就把对应 JSON 的 `tests[i].status` 改为 `passed`/`failed` 并把 `result` 换成实际结果；如整类充分实测，`deep_state.py set <Class> tested "…"`。

## 建议优先（实验数最多 / 影响面大）

| 类 | 中文名 | tests |
|---|---|---:|
| `TUniteBehaviourDescriptor` | 步兵班行为描述符 | 16 |
| `TUniteAuSolDescriptor` | 单位本体表（兵牌主描述符；陆/空/海全在内） | 15 |
| `TWreckageAndLodSelector` | 残骸与LOD选择器 | 14 |
| `TCosmeticMovementSoundOperatorDesc` | 外观移动声音操作符表（cosmetic movement sound operator） | 14 |
| `TCosmeticMovementFXOperatorDesc` | 外观移动特效算子表（MovementFX：履带/车轮扬尘 与 两栖水花） | 14 |
| `TGameplayTerrain` | 玩法地形表（战场地形参数） | 13 |
| `TUIResourceTexture` | UI 贴图资源表（TUIResourceTexture） | 12 |
| `TResourceMultiMaterialMesh` | 多材质网格资源表（TResourceMultiMaterialMesh） | 12 |
| `TModuleModernWarfareSupplyDescriptor` | 补给模块表（补给车 / 补给机 / 补给舰 / FOB 的补给库存、优先级与部署时长） | 12 |
| `TModernWarfareUnitDescriptorResource` | 现代战争单位描述符资源 | 12 |
| `TModernWarfareSupplyDescriptor` | 现代战争补给描述符（补给速率 / 成本 / 默认射程规则） | 12 |
| `TModernWarfareExperienceLevelDescriptor` | 现代战争经验等级描述符（老兵/疲劳 6 档属性修正表） | 12 |
| `TMacroActionDescriptor_Deploy` | 宏动作描述符·部署（战略 AI） | 12 |
| `TMacroActionDescriptor_Defense` | 宏动作描述符·防御（战略 AI） | 12 |
| `TLodSelector` | 细节层级（LOD）选择器 | 12 |

- 已执行并 `passed` 的唯一一条：`TMissileCarriageWeaponInfo` 的 EXP-02（Carriage Count 6→5 生效，=2 预览崩溃；见 `docs/modules/EXPERIMENT_LOG.md`）。
- 其他高风险全局类：`TWorldInterface`、`TWorldConstantes`、`TBaseUniteConstantes`、`TBase_Apparence_Constante`、`TGfxDescriptorPath*`、`TModernWarfareUniteDescriptorConstantes`、`TStrategicActionConstantsDescriptor`、`TEnumUnitTypeForPool`；它们一个改动会波及大量单位/UI。

## 全部 375 类（按 `deep_state.queue_order`，点 JSON 看全部 tests）

| # | 类 | 中文名 | 置信度 | tests | 首条实验（id：what 截取） |
|---:|---|---|---|---:|---|
| 1 | `TWeaponManagerModuleDescriptor` | 武器管理器表 | 确定 | 7 | WM-T1：共享池语义（对应旧 E1）：复制 Unit_T34_85M #19914（全部私有链），克隆 WeaponManager #41579，把 Salves[0] 38→4，经 selector |
| 2 | `TTurretTwoAxisDescriptor` | 双轴炮塔表 | 确定 | 8 | TTA-E1 (old E5)：AngleRotationMax 是否总弧：克隆 Unit_T34_85M 主炮塔 #53659，把 6.283185→0.523599（30°）；分别攻击相对车体正前偏 ±10°、±20° |
| 3 | `TTurretUnitDescriptor` | 炮塔表 · 无炮塔/固定炮座 | 确定 | 8 | TTU-E1 (old E12)：OwnerTurn 语义：复制 Unit_A10_Thunderbolt_II #20557（/unit 链 → manager #45197 → #56839），克隆 #56839；A 组 |
| 4 | `TTurretInfanterieDescriptor` | 步兵炮塔表（步兵武器组容器） | 确定 | 8 | TTI-T1（旧 E14）：复制 Unit_CHI_85_Riflemen #18880；克隆 TTI #48543，把 MountedWeaponDescriptorList 从 [#61444,#61445] 减为 |
| 5 | `TMountedWeaponDescriptor` | 武器挂载表（挂载武器描述符） | 确定 | 8 | MWD-T1：EffectTag↔Actions 硬匹配：复制 T-34，克隆 #70663，把 EffectTag 从 weapon_effet_tag1 改成模板 #53658 里不存在的 weapo |
| 6 | `TAmmunition` | 弹药表 | 确定 | 8 | AMM-T1：AP 公式：复制 T-34，克隆 AP 弹药 #87905，先把 Arme 44→20（PD=1.0）；再克隆一份把 PD 1.0→2.0 保持 Arme 44。观察卡面与对固定装甲靶的伤害 |
| 7 | `TModernWarfareHitRollRule` | 现代战争命中与暴击概率规则表 | 确定 | 7 | HRR-T1：基础命中与共享隔离：复制 Unit_T34_85M；clone TModernWarfareHitRollRule #94387 → g_hit，仅把 HitProbability 0.40 |
| 8 | `TMissileCarriageModuleDescriptor` | 导弹挂载模块表（模型可见导弹/挂架外观入口） | 确定 | 6 | MC-T1：E11 / 模块存在性：复制 Unit_A10_Thunderbolt_II #20557（克隆 selector #32307、module #45204、conn #56845、info |
| 9 | `TModernWarfareDamageModuleDescriptor` | 现代战争伤害模块描述符（Damage；耐久·HUD 血量·行为标记） | 确定 | 7 | D1：复制 Unit_T34_85M，clone #34656 为 g_dmg，MaxDamages 10→20、MaxHPForHUD 10→20，link 回原 selector。用同一武器/ |
| 10 | `TModernWarfareCommonDamageDescriptor` | 伤害公共参数表（受击规则公共容器：四向装甲·掉血档·压制档与恢复·眩晕·士气） | 确定 | 10 | CMD-01：复制 Unit_T34_85M；克隆 #47511 为 g_cd、克隆 #34656 为 g_dmg，把 g_dmg.CommonDamageDescriptor 指向 g_cd，selec |
| 11 | `TBlindageProperties` | 护甲组表（四向装甲引用组） | 确定 | 6 | BLD-E1 (old D5)：正面引用与卡面/伤害：克隆 T-34 链 #59365→#47511→#34656（selector #21116 指克隆模块）；仅把克隆组 ArmorDescriptorFront 从 # |
| 12 | `TArmorDescriptor` | 单面装甲描述符表（护甲表） | 确定 | 6 | ARM-T1：T-34 卡面基线 + 改值回读：import Unit_T34_85M；按 how_to_use 克隆前甲 #81262 与上链，把 BaseBlindage 7→11；看军械库卡面装甲是 |
| 13 | `TPhysicalDamagesEffects` | 掉血档位减益（掉血效果表） | 确定 | 7 | D7：复制 Unit_T34_85M；clone #47511→g_common、clone #59023→g_pde，g_pde.VehiculeSpeedModifier 0.8→0.2；g_ |
| 14 | `TSuppressDamagesEffects` | 压制档位减益包（压制效果表） | 确定 | 10 | D9：沿用旧 D9（补充下限问题）。复制 Unit_T34_85M；克隆 #47511→g_c、#59019→g_fx 并把 HitModifier −0.30→−0.90；g_c.Suppres |
| 15 | `TCriticalEffectModuleDescriptor` | 致命伤模块表（车型级暴击结果表） | 确定 | 9 | CM-T1-two-incoming-edges-which-wins：两条入边谁驱动受击暴击：复制 Unit_T34_85M。A 组：clone selector #20888 与 CE #34437→CE'，把 CE' 的 EffectsOnFront 换成 |
| 16 | `TInflammableModuleDescriptor` | 易燃模块（Inflammable 燃烧挂点） | 推测 | 3 | D27-inflammable-unlink：复制 Unit_T34_85M #19914 两份：A=原样对照；B=在复制品的 Modules 里 unlink 整个 'Inflammable' 项（指向 #20863 的 TModul |
| 17 | `TApparenceModelModuleDescriptor` | 外观模型模块表（ApparenceModel） | 确定 | 11 | T-APP-01：从 T-34 克隆：只把 high 的 MeshDescriptor 指向 T-34 自己的 mid mesh（#87909），其余 5 条不动；另一组把 6 条 descriptor 的  |
| 18 | `THeliApparenceModuleDescriptor` | 直升机外观控制器模块（HeliApparence） | 推测 | 7 | T-HELI-01：删除槽 A/B：克隆 Unit_A109_CM_ITOW_ITA #20295 两份，A=原样，B=在 B 的 Modules 里只删整个 `HeliApparence` 键（保留 Appa |
| 19 | `TTimelyReceiverFactoryCarrier` | 外观载体表（单字段 DepictionTemplate 中转壳） | 确定 | 10 | T-CAR-01：战斗内 vs 军械库：克隆 T-34 的 ApparenceModel #28611 与 carrier #41578；新建 carrier 只把 DepictionTemplate 改指另 |
| 20 | `TDepictionTemplate` | 外观模板表（depiction template） | 确定 | 10 | DPT-T1：克隆 #53658→新 template；把 DepictionAlternatives 改为只有一条克隆的 #70657(high)（其余 5 条移除），接回 T-34 克隆的 carri |
| 21 | `TDepictionDescriptor` | 外观 LOD 描述符（DepictionDescriptor / 单状态外观条目） | 确定 | 9 | T-DEP-01：克隆 T-34 6 条 descriptor + 3 个 TResourceMultiMaterialMesh，只把 high（原 #70657）的 MeshDescriptor 改指克隆的 |
| 22 | `TResourceMultiMaterialMesh` | 多材质网格资源表（TResourceMultiMaterialMesh） | 确定 | 12 | T-MESH-01：克隆 T-34 high mesh #87908（保留 UsefulnessMask=262146），只把克隆体 FileName 改为 mid 路径 GameData:/Assets/3D |
| 23 | `TUIResourceTexture` | UI 贴图资源表（TUIResourceTexture） | 确定 | 12 | T-UI-01：克隆 T-34 卡图 #28613（保留 UsefulnessMask 131074、AsynchronousTextureSourceCarac），FileName 改成 PACT/T34 |
| 24 | `THaloModuleDescriptor` | 光环模块描述符（选中 / 高亮 / 补给圈） | 确定 | 11 | HALO-01：半径（选中圈）：clone T-34 整条 Halo 链（TModuleSelector #20871 → THaloModuleDescriptor #34422 → carrier #4 |
| 25 | `TCompositeHappening` | 复合 Happening（开火动作的“效果 + 声音”容器） | 确定 | 5 | CH-T1：拆半（T-34 主炮）：克隆 Unit_T34_85M 的完整外观链和 #59858。A 组在克隆模板 [weapon_effet_tag1,tir,1] 的 composite 的 Sub |
| 26 | `TSequencingActionHappening` | 序列动作表（单 ActionDescriptor 的 Sequencing happening 适配壳） | 确定 | 5 | TSAH-T1：测壳的 payload 通用性：克隆 T-34 模板 #53658 及 [weapon_effet_tag1,tir,1] 链（#59858→#81182→#94119→#102835 及  |
| 27 | `TActionCall` | 动作调用表 | 确定 | 7 | T-AC-01：克隆 #102835→call2、克隆 TConstantFloat #103460(2.0)→pow2 改 20.0，把 call2.NamedParams.parPower 指 pow2 |
| 28 | `TActionDescriptorLaunchEffetOnSousMobile` | 挂点触发特效描述符（在 SousMobile 模型挂点启动 EffetToLaunch） | 确定 | 8 | LFX-T1：SousMobile = 模型节点：复制 T-34，深克隆 template #53658→TComposite #59858→TSequencing #81182→descriptor # |
| 29 | `TMouvementHandlerLandVehicleDescriptor` | 陆上载具移动处理器描述符（动力表·陆/步/舰） | 确定 | 9 | LV-T1-maxspeed-vs-vitessecombat：复制 Unit_T34_85M；clone #36088 与 #22640（原件 83 单位共用），clone selector.Default→clone handler，unit.Mod |
| 30 | `TMouvementHandlerHelicopterDescriptor` | 直升机移动处理器描述符（MouvementHandler · Helicopter） | 推测 | 7 | MH-T1-maxspeed-vs-vitessecombat：检验 Maxspeed 与 unit.VitesseCombat 谁决定实战/卡面速度。复制 Unit_UH1H_Huey #20527；clone selector #30860 与 ha |
| 31 | `TMouvementHandlerAirplaneDescriptor` | 固定翼飞机移动处理器描述符（MouvementHandler · Airplane） | 确定 | 7 | MA-T1-maxspeed-vs-vitessecombat：检验 Maxspeed 与 unit.VitesseCombat（全 279 单位 =16900=325 km/h）哪个决定固定翼实际速度/卡面。复制 Unit_A10_Thunderbol |
| 32 | `TFuelModuleDescriptor` | 燃料表（油量容量 / 满油可行驶秒数） | 确定 | 9 | T1-fuel-duration-half-t34：复制 Unit_T34_85M（或只 clone #41574 + selector #28607 并重接），只把 clone 的 FuelMoveDuration 400→200；满油、平 |
| 33 | `TScannerConfigurationDescriptor` | 观瞄配置表（视野/探测距离、光学强度、Specialized 表） | 确定 | 8 | TS1-sharing-and-clone-chain：在克隆的测试库（不动基线）里验证共享：A) 直接改 #36337.PorteeVision 260000→520000（不克隆），进遭遇战看 Unit_T34_85M 等 24 个共用单位是 |
| 34 | `TModernWarfareScannerModuleDescriptor` | 现代战争·侦测（识别判定）模块表 | 确定 | 6 | SM-T1-rule-base-interval-zero：只变 rule 两字段验证它们管“识别”而非“发现”。复制 Unit_T34_85M #19914 的链：clone selector #20875（ControllerName 保留 Sc |
| 35 | `TModernWarfareVisibilityRollRule` | 现代战争·可见性规则表（识别掷骰） | 确定 | 7 | VRR-T1：基础概率与隔离（T-34 当观察者，不是靶子）。复制 Unit_T34_85M；clone-module tmodernwarfarevisibilityrollrule_47333→g_v |
| 36 | `TVisibilityModuleDescriptor` | 可见性（隐蔽）模块描述符 | 确定 | 6 | TV1-stealth-direction-and-magnitude：复制 Unit_T34_85M #19914：A=原样 1.0 对照；B=克隆 selector #20867 + 描述符 #34418，UnitStealthBonus=3.0；可加 C= |
| 37 | `TModernWarfareExperienceModuleDescriptor` | 现代战争经验模块表（经验获取参数） | 确定 | 6 | EXP-01-canwin-omission-vs-false：隔离工程里 new-unit 克隆 Unit_T34_85M，克隆经验模块（tmodernwarfareexperiencemoduledescriptor_34416）为三份。A 原样 C |
| 38 | `TTypeUnitModuleDescriptor` | 单位类型 / 牌组筛选表（TypeUnit 模块） | 确定 | 8 | TU-T1：上下文分支：复制 T-34 → 克隆 selector #28609、filter #41575、主件 #41576、瘦身件 #53656。A：把克隆的 P11=2 filter.Descr |
| 39 | `TCompanyUnitModuleDescriptor` | 单位—公司（编成/兵牌）链接模块表 | 确定 | 7 | CU-T1：换公司指针验证唯一编制入口：在一次性 NDF 副本里克隆 Unit_T34_85M #19914 及其私有 CompanyUnit selector #28610 / 本类 #41577（保 |
| 40 | `TFlagsModuleDescriptor` | 标志位表（初始 Flag 位集合） | 推测 | 9 | T1-remove57-from-t34：克隆 #20917 为 F_no57，从 InitialFlagSet 删 57（→[24,43,10,22,41,50,53,55]）；克隆 #19914 Unit_T34_85M，把 M |
| 41 | `TLinkTeamModuleDescriptor` | 队伍链接（LinkTeam）模块表 | 确定 | 6 | LT-T1：换 controller：克隆 Unit_T34_85M #19914 及其私有链（company/TypeUnit/WeaponManager 等），把 #20864 克隆成新对象，分别把 |
| 42 | `TPositionModuleDescriptor` | 位置模块描述符表（占位半径 / 扫描点 / 空间索引 / 相机 / 飞行高度） | 确定 | 11 | TP-T1-p11-context-and-override：克隆 T-34 的 Position 全链（selector #21125 / filter #34635 / Default #34664 / 覆盖 #47498，并克隆 #18536、# |
| 43 | `TTargetCoordinatorModuleDescriptor` | 目标协调模块表（Modules['TargetCoordinatorModule'] 槽） | 推测 | 5 | TC1-remove-slot：克隆 Unit_T34_85M #19914 两份：A=原样对照，B=在克隆品的 Modules 里 unlink 整个 'TargetCoordinatorModule' 项（值是 sel |
| 44 | `TSelectionModuleDescriptor` | 选中模块表（Selection 槽：可选中 / 可高亮开关） | 推测 | 8 | SEL-01-selectable-false-unit：克隆 Unit_T34_85M #19914 作对照 A（含公司）。B：在克隆单位内克隆 selector #20882→S1 与描述符 #34432→D1；S1.ControllerNam |
| 45 | `TDebugModuleDescriptor` | 调试模块表（Debug 槽 / DebugController） | 推测 | 4 | DBG-T1：白名单/单槽贡献：在克隆的 T-34（Unit_T34_85M #19914）上做 4 组对照（每组都克隆 #20881，并把克隆单位 Modules['Debug'] 从 #20881 换 |
| 46 | `TIAStratModuleDescriptor` | AI 战略模块描述符表（IAStratModule 槽 / IAStratController） | 推测 | 7 | IAStrat-T1-pool-swap-ai-purchase：TypeForPoolSelection 是否控制 AI 兵种归类/采购：克隆 T-34 #19914 + 公司 #53657 的链（selector #21184 与 descriptor |
| 47 | `TStateEngineModuleDescriptor` | 状态机入口表（StateEngine 状态机描述符） | 确定 | 7 | SE-T1-updmode-4-12：一次性副本内克隆 Unit_T34_85M 与 Company_T34_85M 的两条 StateEngine 链（#20880+#34431、#58982+#81173），先只改 Upda |
| 48 | `TModuleSelector` | 模块选择器表（Modules 槽的条件包装器） | 确定 | 6 | TS1-param11-context-and-override：克隆 T-34 的 TypeUnit selector #28609 + 私有 filter #41575/#53656，保留或克隆 #34407/#41576。A 组：把 #41575 的 |
| 49 | `TModuleSelectorFilter` | 选择器过滤器表（模块选择器的条件分支） | 确定 | 6 | TF1-descriptor-override-and-param11：验证「命中带 Descriptor → 取代 Default」及 P11 1/2 的场景分配。克隆 Unit_T34_85M 的 TypeUnit selector #28609 为独立 s |
| 50 | `TTransportableModuleDescriptor` | 可运输（被运载方）模块表 | 确定 | 10 | TT-T1：白名单 vs 类别分离（barge 合法目标）：克隆 Unit_T34_85M 及其私有链，克隆 #21209；给克隆件加 `TransportListAvailableForSpawn=[ |
| 51 | `TTransporterModuleDescriptor` | 运输表（运载方模块：可装类别 + 残骸卸载伤害加成） | 确定 | 10 | T-TR1-heli-wreck-zero-three：克隆 Unit_AB204B_NL #20301 的整条 Transporter 链：clone selector #30862 + clone descriptor #43760（新 se |
| 52 | `TGhostManagerDescriptor` | 幽灵管理器描述符（GhostManagerController · 无参条件模块） | 不确定 | 5 | GHM-T1：条件翻转（11=2→11=1，与 Cadavre 同场）：克隆 Unit_T34_85M #19914；克隆 selector #20877、filter #34428、condition  |
| 53 | `TModernWarfareCadavreModuleDescriptor` | 现代战争残骸模块描述符（残骸表） | 确定 | 8 | CD1-cadavre-duration-t34：复制 Unit_T34_85M #19914 两份（A 原样对照，B 实验）；B 自底向上克隆链：#47335→改 CadavreDuration=20.0（FadingDuration=1 |
| 54 | `TCommandManagerModuleDescriptor` | 指挥管理器模块描述符（CommandManager 槽 / 指挥单位 HQ 能力模块） | 确定 | 8 | CMD-T1-remove-commandmanager-keep-label：克隆 Unit_2eme_REP #18648 + 其 Company_2eme_REP（以及必要私有模块）；在克隆单位 Modules 中只删 `CommandManager` 这一条，保 |
| 55 | `TGroupeCombatModuleDescriptor` | 战斗班组模块表（步兵班主模块） | 确定 | 10 | GC-T1（旧 E12）：复制 Unit_2eme_REP #18648；克隆 selector #20999、GC #34545、BehaviourDescriptor #47436、holder #47438；把 |
| 56 | `TFlareModuleDescriptor_MW` | 现代战争热焰弹（干扰弹）模块描述符 | 确定 | 8 | FLR-T1-time-sweep：克隆 Unit_A10_Thunderbolt_II #20557 及其 FlareModule #32312（clone）；把 clone 描述符 TimeBetweenFlare 0.4 |
| 57 | `TAttacheAeroportModuleDescriptor` | 机场挂接模块（AttacheAeroport，固定翼归场控制器占位） | 确定 | 6 | AEP-T1-remove-attache-a10：旧 E16 的直接复刻。克隆 Unit_A10_Thunderbolt_II #20557（若项目流程需要，连同 Company_A10_Thunderbolt_II #56837 一起克隆 |
| 58 | `TModuleModernWarfareSupplyDescriptor` | 补给模块表（补给车 / 补给机 / 补给舰 / FOB 的补给库存、优先级与部署时长） | 确定 | 12 | SUP-T1：Capacity=库存总量：clone Unit_Alvis_Stalwart 的模块 #35069 + selector #21562（或直接克隆整单位），只把 SupplyCapacit |
| 59 | `TCapturableModuleDescriptor` | 可占领模块描述符（Capturable 槽：补给单位/FOB 的占领半径；另有 VictoryPoint 专用件） | 确定 | 9 | CAP-T1-radius-shrink：验证 RadiusCapture 就是俘获半径与 7/520 换算。克隆 Unit_Alvis_Stalwart #18726（或 Unit_AMX_PRVR_NL #18685）整机做 A |
| 60 | `TTurretSkeletonModuleDescriptor` | 炮塔骨架模块表 | 推测 | 6 | TS-T1 (旧 E22)：删槽：复制 Unit_2K12_Kub #18634 为隔离副本（含 deep clone），只删除 Modules 的 {"TurretSkeleton": #20899} 项；保留 We |
| 61 | `TUniteAuSolDescriptor` | 单位本体表（兵牌主描述符；陆/空/海全在内） | 确定 | 15 | UNITSOL-T1：价格槽位：克隆 T-34；A 只改 ProductionPrice[0] 15→35；B 只改 [1..4] 15→200；C 全改。分别看军械库显示价、实际扣点、以及其他任何界面（老兵价/ |
| 62 | `TUniteDescriptor` | 通用实体 / 非地面单位描述符（公司 · 导弹 · FOB · 火烟 · 幽灵） | 确定 | 9 | UD-T1：公司 Label vs 单位名/提示的读取权：克隆 Unit_T34_85M #19914 + CompanyUnit selector #28610 + TCompanyUnitModul |
| 63 | `TMissileCarriageWeaponInfo` | 导弹挂载武器信息（模型可见导弹组） | 确定 | 6 | EXP-02 (E9)：A-10A THUNDERBOLT II #20557 的 TMissileCarriageWeaponInfo #77150（W2、MissileType2、Count6；conn #56 |
| 64 | `TCriticalEffect_ReduceSpeed` | 致命伤·降低速度（减速/停车） | 确定 | 11 | RS-T1-multiplier-timeout-basic：基本乘数与时长（对应旧 D13）：复制 Unit_T34_85M；clone CE #34437→CE'、clone #47348→RS'，只把 RS'.Multiplier 0.5→0.0 |
| 65 | `TCriticalEffect_LoseFuel` | 致命伤·漏油（燃油损失 / 燃料箱爆炸） | 确定 | 12 | LF-T1-zero-timeout-branch：（旧 D15 / 燃料 T6 的 LoseFuel 部分）复制 Unit_T34_85M；clone CE #34437→CE′、clone #47357→LF′，把 CE′.Effects |
| 66 | `TCriticalEffect_DisableShoot` | 致命伤·禁用射击（限时停火） | 确定 | 9 | DS-T1-basic-timeout-t34：基本停火与 TimeOut（更新旧 D16）：复制 Unit_T34_85M；clone CE #34437→CE′、clone #47347→DS′，只改 DS′.TimeOut 60→1 |
| 67 | `TCriticalEffect_DisableShootInMotion` | 致命伤·稳定器故障（禁止行进间射击） | 推测 | 9 | DSM-T1-move-vs-stop-core：核心语义（旧 D17 的修正版）：选主炮可行进间射击、CE=34437 的车（Unit_Leopard_2A5 #19295 / Unit_M1A1_Abrams #19390 / Unit |
| 68 | `TCriticalEffect_AddDamages` | 致命伤·追加伤害（临界命中时立即扣固定 HP） | 确定 | 10 | AD-T1-basic-immediate-fixed-damage：基本追加伤害与即时性（旧 D18 的基础）：复制 Unit_T34_85M；按 how_to_use 建 unit 本地 CE′（clone #34437、selector #20888、M |
| 69 | `TCriticalEffect_ReduceRotation` | 致命伤·降低旋转（限时车体转向减速） | 推测 | 10 | RR-T1-hull-vs-turret (D19)：决定“Rotation”是哪种转速（旧 D19）。复制 Unit_T34_85M；clone CE #34437→CE′、clone #47349→RR′，RR′.Multiplier 0. |
| 70 | `TCriticalEffect_RemoveAmmo` | 致命效果·移除弹药（清空/按比例扣减备弹） | 确定 | 10 | RM-T1-lossratio-direction-rounding：LossRatio 是损失还是保留 + 取整（旧 D20 的加强版）。复制 Unit_T34_85M；clone CE #34437→CE′、clone #47352→RA′；把 CE′.E |
| 71 | `TCriticalEffect_LimitVision` | 致命伤·限制视野（限时视野上限） | 确定 | 12 | LV-T1-basic-cap-duration：基本效果与时长（对应旧 D21）：复制 Unit_T34_85M；clone CE #34437→CE'、#47344→LV'；CE'.EffectsOnFront 清到只剩 LV'，LV' |
| 72 | `TCriticalEffect_LimitPrecision` | 致命伤·限制精度（命中率封顶） | 确定 | 9 | LP-T1-limitation-cap-levels：Limitation 是命中率上限（封顶）还是减幅/乘数：复制 Unit_T34_85M；clone CE #34437→CE'、clone #47346→LP'；CE'.EffectsOn |
| 73 | `TCriticalEffect_ReduceIdentification` | 致命伤·降低识别（限时无法识别） | 确定 | 10 | RI-T1-basic-block-duration：基本效果与时长（旧 D23 的加强版）。复制 Unit_T34_85M。为避免 T-34 原版识别本来就慢（#47333：base 0.13333334、每 15 s 一次，期望≈112 s |
| 74 | `TCriticalEffect_IncreaseFuelConsumption` | 致命效果·提高燃料消耗（Rough ground / 崎岖地面） | 确定 | 11 | IFC-T1-multiplier-basic-t34：基本乘数与时长（对应旧 D24）：复制 Unit_T34_85M；clone CE #34437→CE′、clone #47359→IFC′；CE′.EffectsFromTerrain 只 |
| 75 | `TCriticalEffect_Disrupt` | 致命伤·扰乱 / 直升机尾桨受损（短时失控） | 推测 | 7 | DR-T1-basic-tailrotor-spin-10s：基本定性（替代旧 D25）。复制 Unit_AH1E_Cobra #20306：clone CE #43694→CE'；clone #55614→D'；CE'.EffectsOnRear 清 |
| 76 | `TCriticalEffect_ReduceHelicoManiability` | 致命伤·降低直升机操控性（总距故障） | 推测 | 7 | HM-T1-multiplier-timeout-basic：复现并测 0.25 / 60 秒基本语义（对应旧 D26）：复制 Unit_AH1E_Cobra #20306。clone CE #43694→CE'；clone #55613→HE'，Ro |
| 77 | `TModernWarfareTestMoralRollRule` | 现代战争·士气判定规则 | 确定 | 8 | MOR-01：地板值验证（旧 D28）：复制 Unit_T34_85M；克隆 #59024 为 g_moral、#47511 为 g_cd、#34656 为 g_dmg；g_cd.TestMoralRol |
| 78 | `TPinnableValue` | 可绑定值 / 具名局部变量声明 | 确定 | 7 | TPV-T1：克隆 T-34 tag1 整链（template #53658→comp #59858→seq #81182→descriptor #94119→call #102835→9 个 PV→常量 |
| 79 | `TConstantFloat` | 浮点常量 | 确定 | 6 | T-CF-01：克隆 T-34 主炮链到独立副本（#102835→TActionCall、#94119 描述符、#81182、#59858、克隆模板 Actions 键），只把副本 NamedParams[ |
| 80 | `TSoundHappening` | 声音动作事件（Happening 叶子） | 确定 | 9 | SH-T1：改音频是否只靠 TheSoundStream.FileName：克隆 #81412→tsh2、#94350→sd2、#103182→st2（FileName 改为 GameData:/Ass |
| 81 | `TMouvementHandler_GuidedMissileDescriptor` | 制导导弹移动处理器描述符（飞控·转向上限·失控扰动·推进特效） | 确定 | 7 | GM-T1-maxspeed-world-vs-display：复制 Missile_SAM_9M336_salvex3 #94153 的链（弹体只被 ammo #81222 引用；handler #102869 被 15 弹共享）：clone hand |
| 82 | `TModernWarfareVisibilityRollRuleDescriptor` | 现代战争·识别掷骰修正量表（可见性判定规则描述符） | 推测 | 8 | VDR-T1：base 阈值/bypass 语义（验证静态发现 1e-4 门限）。三者都从 T-34 克隆：clone #47333→g_vis、clone #59026→g_vrd、clone #344 |
| 83 | `TModernWarfareDistanceMultiplierRollRuleDescriptor` | 现代战争·距离倍率判定规则描述符（识别概率的距离曲线） | 推测 | 5 | DMR-T1：距离端点倍率是否生效（与 VisibilityRollRule 档案 VRR-T6 同一实验，可合并执行）。先按 VisibilityRollRule how_to_use clone 链： |
| 84 | `TAirplanePhysicsConfiguration` | 固定翼飞机物理配置（气动几何/舵面/发动机） | 确定 | 11 | AP-T1-agilityradius-turn：检验 AgilityRadiusInMeter 是否决定固定翼实际盘旋半径。复制 Unit_A10_Thunderbolt_II #20557；克隆 selector #32303 + ha |
| 85 | `TModernWarfareOrderableModuleDescriptor` | 现代战争可命令模块描述符（公司命令/订单许可表） | 确定 | 8 | ORDO-T1：T-34 命令按钮 → Bool 的因果：一次性副本里 clone Company_T34_85M #53657 及其 orderable 链（selector #58983 + Defau |
| 86 | `TTypeUnitTag` | 类型单位标签（旧 Wargame 单位类型标签 / UnitTag_*） | 推测 | 4 | TUT-T1：最小字段改动：备份后只把 #113392 的 DebugTagName 从 `Airborne` 改成 `Airborne_X`（EXPR 路径仍是 $/GFX/Everything/Uni |
| 87 | `TAcknowUnitDescriptor` | 单位语音应答描述符 | 确定 | 11 | AUD-T1：查表键 (MotherCountry × AcknowUnitType)：US 单位（如 Unit_M1A1HA_Abrams_US，AcknowUnitType=22）克隆后只把 Ackn |
| 88 | `TSoundDescriptor` | 声音描述符 | 确定 | 8 | SD-T1：确认 SoundSettingsForLoading 指向的对象是否真控制音量/距离：在 T-34 独立克隆链上克隆 #94350→sdA、#97061→setA、#103182→stA；s |
| 89 | `TSoundStream` | 声音流（逻辑音频资源指针） | 确定 | 8 | TS-T1：FileName 是否唯一换音频入口（T-34 主炮）：克隆 #81412→tsh2、#94350→sd2、#103182→st2，把 st2.FileName 从 GameData:/As |
| 90 | `TLimitationPerUnit` | 单位数量限制表（Army General 战役战斗群编成 × 老兵等级） | 确定 | 10 | LIM-T1-level-slots：NbUnitByLevel 的 5 槽 ↔ 老兵等级：以 115242 '5th CMBG' 的 115252 Unit_can_M125_A1（原 [0,12,0,0,0]）为对象，5 臂 |
| 91 | `TEugBWideString` | EUG-B 宽字符串（动态值叶子） | 确定 | 6 | EWS-T1-top-level-sentinel：在备份副本里对 #123111 的 Value 做等长 UTF-16LE 字节 patch（LANG → 例如 LNGX，8 字节；Value.off 由 core/ndf.py 给出），保 |
| 92 | `TWargameLabelModuleDescriptor` | 战争游戏标签模块描述符（公司兵牌名 / 兵种图标 / Is* 能力标记） | 确定 | 8 | WL-T1：名字来源仲裁：克隆 Unit_T34_85M #19914 + 公司 + 私有 CompanyUnit/TypeUnit/Label 链（一次性 NDF 副本）。A 只改 company.L |
| 93 | `TMissileCarriageSubDepictionMissileInfo` | 导弹挂载子外观导弹信息（逐枚可见导弹槽位） | 确定 | 7 | SDMI-T1：PhysicalProperty 是不是显隐钥匙：复制 A-10 #20557 整链；克隆 selector #105065（不改共享）把 PP `tourelle2_missile_1`  |
| 94 | `TResourceAnimationMapHolder` | 动画资源映射持有者（步兵动画状态 → 片段叶子表） | 确定 | 7 | T-RAMH-01：单单位状态换片：在副本中克隆 Unit_CHI_85_Riflemen #18880 的 Behaviour→accessor #61446→TMultiple #82687→叶子 #952 |
| 95 | `TWargameNationDeck` | 战争游戏国家牌组（预置战斗群 / 战役牌组模板） | 确定 | 9 | NATIONDECK-T1：NbUnitByLevel 的五槽顺序与效果：克隆 Deck_RDA_Arm_Panzerregiment21（#115683）用的 #115698（KPz T-72M，NbUnitByLe |
| 96 | `TDeckConstraints` | 牌组约束表（合法性组合矩阵：owner × 特化 × 年代） | 确定 | 6 | TDC-01-row-gate-add-remove：用可回滚的克隆包做 A/B：A 克隆 #121541（US×Motorized×All），只把 Category 改成 62505953911361（1980 and less），appen |
| 97 | `TMissileCarriageConnoisseur` | 导弹挂载行家（导弹挂载外观中间层） | 确定 | 6 | CC-T1：TOPO 顶层登记：复制 Unit_A10_Thunderbolt_II #20557 全链（clone selector #32307、module #45204、conn #56845、 |
| 98 | `TMultipleResourceAnimationMapHolder` | 多资源动画映射持有者（动画叶表 List 容器） | 确定 | 7 | T-MRAMH-01：槽位顺序/四槽假设：克隆 Unit_CHI_85_Riflemen #18880 的 Behaviour #48544→accessor #61446→multiple #82687 整条（ |
| 99 | `TUnite_Gdc_AnimationFastAccessor` | 单位 GDC 动画快速访问器（单字段指针：Behaviour / 外观 operator → 多动画映射容器） | 确定 | 5 | T-ANIMFA-01：单班 accessor 指针是否被运行时读取：克隆 Unit_CHI_85_Riflemen #18880 的 accessor #61446 为 #61446a；仅把它的 Resource |
| 100 | `TMissileCarriageSubDepictionGenerator` | 导弹挂载子外观生成器（挂架集 + 逐枚弹体子外观容器） | 确定 | 8 | SDG-T1：generator 存在性/外观边界：复制 A-10 #20557 整链；A 组把主模板 #56838 的 SubDepictionGenerators 清空（或删字段），module/co |
| 101 | `TSubDepiction` | 子外观（附加件） | 确定 | 10 | TSD-01：克隆 A-10 #20557 的宿主模板 #56838（连 carrier 接回），从 SubDepictions 删掉 #77137（Landing Gear）保留 Pilot #7451 |
| 102 | `TUniteBehaviourDescriptor` | 步兵班行为描述符 | 确定 | 16 | UB-T1：复制 Unit_CHI_85_Riflemen #18880（含 GroupeCombat 链），克隆 Behaviour #48544 并接回；A: FiringUnitRatio 0.6 |
| 103 | `TWeaponModelHolder` | 武器模型持有者 | 确定 | 9 | TWMH-T1：主模型换皮（克隆全链）：在 Unit_CHI_85_Riflemen #18880 的副本上，克隆 holder #48545 → carrier #61447 → 模板 #82688 →  |
| 104 | `TStrategicMapEventPopupDescriptor` | 战略地图事件弹窗描述符 | 确定 | 7 | TSME-T1：基线与触发身份：进 Army General 战役，先走一个早期可复现的弹窗（建议集团军被消灭，或天气链），记录实际弹出的是 #122364/#122365/#122366 中的哪一条；核对 |
| 105 | `TPoolElement` | AI 生产池元素（战略 AI 兵种池槽位） | 推测 | 8 | TPE-T1-typepriority-order：TypePriority 是否真是“有序优先级”以及 21 的位次是否影响 AI 采购：克隆 Attack 主池 #120565（6 个元素、11 个宏共享）及其元素 #120692，只把  |
| 106 | `TGfxDescriptorAnimation` | 图形描述符动画（GDC 步兵动画片段描述符） | 确定 | 8 | T-GFXA-01：FileName 换 clip（只改克隆 gfx）：克隆 Unit_CHI_85_Riflemen #18880 的 Behaviour #48544→accessor #61446→mul |
| 107 | `TIAGeneralStrategyTransition` | AI 通用策略过渡（AI 战略状态转移边） | 推测 | 8 | IAGST-T1-initial-phase-transition：首条 Phase(2) 是否被求值：用 solo campaign / 使用 IAStrategyListForSoloCampaign 的入口把 AI Attack #119926 的克隆 |
| 108 | `TGdcFastAccessKey` | GDC 快速访问键（动画状态查找键：Key × Mask × Variant × Version） | 确定 | 6 | T-GDCKEY-01：Key 字段是否参与运行时查找：克隆 Unit_CHI_85_Riflemen #18880 的 Behaviour 链（#48544→#61446→#82687→叶 #95221），克隆叶 |
| 109 | `TAcknowHQIntelDescriptor` | 总部/情报事件语音播报描述符 | 确定 | 11 | HQI-T1：查表键：选 HQ_Order_Move_All（#231–#238，Faction 缺省/0、PrimaryType 11 Order、State 26 Move、TypeSpecific  |
| 110 | `TEugBListPBaseClass` | EUG-B 列表基础类（TEugB* 动态值列表容器） | 确定 | 8 | EBL-T1-default-curve-live：验证 #125794（DefaultSuppressDamagesRegenRatio）是否是引擎读取的全局默认。备份副本里把 #125794 的子列表 #125795 的 y 元素 #12 |
| 111 | `TIntrinsicCall_2Param` | 二元内建调用（Evaluable 表达式节点） | 确定 | 4 | intr2_t01_which_field_drives_eval：在测试副本里验证引擎读哪个字段：对 VictoryLevelXPEvaluator #60 的 Code #76 保持操作数不变，仅把 `_ShortDatabaseName` 从 `Bin |
| 112 | `TUnitSpawnInfos` | AI 测试场景 · 单位生成信息（TUnitSpawnInfos） | 确定 | 7 | SPAWN-T1-scope：作用域：在副本里改 S120110（SKIRMISH_TEST_AA_LowLvl_Simple，Shilka [1,0,0,0,0]）的 Descriptor→Unit_M1_Abrams |
| 113 | `TFiringHappening` | 开火动作事件（tir_c 连发开火叶子） | 确定 | 8 | FI-T1：WaitBetweenShot 还是 parWaitBetweenShot 驱动节拍：克隆 T-34 tag3 全链（#59002 → #81184 → #94121 → #102842 + |
| 114 | `TShowRoomNdfDeckPack` | 展示厅 NDF 牌组包（预置牌组卡项：主单位 + 经验等级 + 可选运输 + 可选二级运输） | 确定 | 6 | SPK-01-experience-level-mapping-and-omission：用可回滚的克隆工程改 T-34 包 #122250（或复制该 deck 的 UnitPacks 成新 deck）做 A/B/C：A 原样 ExperienceLevel=1；B 改成 4；C |
| 115 | `TSequenceGeneratorDescriptor_Wargame` | 战略 AI 序列生成器（AI 宏观行动清单） | 推测 | 6 | SGEN-T1-generatorlist-order：GeneratorList 是否按顺序消费。用 solo campaign 入口把 #119926（AI Attack）的克隆放入策略槽。A=原版；B=克隆 FirstGenerator # |
| 116 | `TIntrinsicCall_3Param` | 三元内建调用（Evaluable 三目条件 ifte） | 确定 | 9 | intr3_t01_ifte_branch_semantics：验证三目分支：测试副本里把 GameDurationXPEvaluator #57（Code #74）的 #74.Param1 指向新建的 TConstantInteger 200（不改共享 |
| 117 | `TCosmeticTurretOperatorDesc` | 外观炮塔操作符表（cosmetic turret operator） | 确定 | 8 | CTO-T1：只把外观 MaxYAngle 改小：克隆 T-34 的 #59082 → 新对象 MaxYAngle 0.4363323→0.1745329（25°→10°），保留 TTurretTwoAx |
| 118 | `TSequenceCondition_Compare` | 序列条件·比较（AI 通用策略转移条件叶） | 推测 | 7 | CMP-T1-operator-enum：Operator 1–5 的语义映射。基线 AI Defense Progressive #119932：#120003.Condition=#120374 {v1=5,v2=6,op2,m |
| 119 | `TTurretBombardierDescriptor` | 投弹炮塔描述符（轰炸机炸弹组） | 确定 | 9 | BMB-E1：FlyingAltitude/FlyingSpeed 是不是载机高度/速度的弹道输入。复制 Unit_F111_Aardvark #20612（manager #45631，Bombardi |
| 120 | `TPoolModel` | AI 生产池模型（战略 AI 宏动作的兵种池容器） | 推测 | 8 | TPM-T1-pooltype2-marine-gate：PoolType=2 是否=海上/海军子池，缺省/1 是什么。以主防御池对 (120565 缺省, 120566=2) 为模板：A=原版；B=克隆 120566 并删 PoolType；C= |
| 121 | `TConstantInteger` | 整数常量 | 确定 | 7 | T-CI-01：空 #160 对显式 0 / 1 / 缺 Init 的等价性（最优先）：克隆 T-34 tag1 链的 #94119 → #102822(parInitialShotDelay, float |
| 122 | `TSoundDescriptorList` | 声音描述符列表（随机声音集合） | 确定 | 8 | SDL-T1：验证 True 是否真的从 Items 随机抽一条：在 T-34 独立克隆链上克隆单位 #19914、模板 #53658、TCompositeHappening #59858、TSoundH |
| 123 | `TDepictionMissileSelector` | 外观导弹选择器 | 确定 | 11 | MS-T01：PP 是否为显示闸门：克隆 A-10 #20557 的 M1 模板 #100744 与 selector #105065；克隆 selector 的 PhysicalProperty 改 N |
| 124 | `TMacroActionDescriptor_Capture` | 宏动作描述符·占领 | 推测 | 10 | CAP-T1-generationtype-modes：验证 GenerationType 的五个原版值（1/2/4/7/8）是不是“生成模式”开关。先做隔离：克隆一个策略的生成器（推荐 AI Attack 的 #119956/策略 #11992 |
| 125 | `TGfxDescriptorModifyLevelBuild` | 图形描述符修改等级建造（LevelBuild 关卡建造视图修改） | 确定 | 10 | T-MLB-01：克隆 Building_FOB_ANZ #20835 的 ApparenceModel Default 链（selector #34313→app #47209→target #58909→ |
| 126 | `TGfxLevelBuildGeoDatabaseModification` | 关卡建造地理数据库修改（FOB 关卡建造外观） | 推测 | 7 | T-GLBGEO-01：克隆 Building_FOB_ANZ 整条 ApparenceModel 链（Default+filter 两分支）；把两条分支的本类 SymbolName 与 Default 的 Sta |
| 127 | `TDeckRulesModifier` | 牌组规则修正器（激活点 / 可用量 / 卡位 / 卡费 / 经验 / 海军标记） | 确定 | 8 | DRM-01-activation-points-sum-and-scope：A 原版在组牌器读预算：US×All(no bonus)×All 期望 60；US×All×1980 and less 期望 70；US×All×1981 to 1985 期望 65；EUR |
| 128 | `TMacroActionDescriptor_Attack` | 宏动作描述符·攻击（战略 AI） | 推测 | 11 | TATK-T1-launchasap-ratio-min：验证 LaunchASAP_RatioMin = 任务单位集结比例门槛（社区说法）。以 120313 Attaque_Anywhere（PML [120565,120566]、LAS 0.4 |
| 129 | `TAlias` | 求值参数别名（具名类型化函数形参） | 确定 | 8 | alias_t01_name_binding：验证 _ShortDatabaseName 是否参与运行时绑定：测试副本只把 #77 inGameDurationXP 的 _ShortDatabaseName 由 inGameDurati |
| 130 | `TIAGeneralStrategy` | AI 通用策略（战略 AI 状态机根对象） | 推测 | 7 | GS-T1-solo-list-selection：IAStrategyListForSoloCampaign（#119925，22 条）是否真的决定 solo / 遭遇战 AI 选哪个策略、以及怎么选？A=原版；B=克隆 #119925 把 |
| 131 | `TDepictionAnimationTreeNode` | 外观动画树节点（Fusilier 的 AI 状态 → 上/下半身动画 DAG） | 确定 | 5 | T-DATN-01：是否被游戏消费（最直接）：备份 everything.ndfbin → 只把树专用 gfx #114582（Fusilier_tir TOP，被 #114573/#114574/#11457 |
| 132 | `TSequenceCondition_Phase` | 序列条件·阶段（AI 通用策略的阶段门） | 推测 | 6 | PHASE-T1-firstgate：验证 Phase(2) 是否真的充当首条入场门（而不是死字段）。基线 AI Attack #119926：FirstGenerator #119956；TransitionList[0] # |
| 133 | `TBombHappening` | 炸弹动作事件（Happening 叶子） | 确定 | 11 | BH-T1：Action 是否直接决定视觉：克隆 Unit_Saab_Viggen_AJS37_SWE #20787 的整条链（模板 #58548 → Actions[tag3,tir,1/2] → c |
| 134 | `TSequenceCondition_And` | 序列条件·与（AI 通用策略转移的 AND 复合条件） | 推测 | 7 | AND-T1-truth-table：布尔与真值表（用 Wait 当已知时长的布尔量；前提：先单测 Wait 的计时语义）。克隆 AI Defense Progressive #119927 及 root #120332 的两条 |
| 135 | `TGameplayTerrain` | 玩法地形表（战场地形参数） | 推测 | 13 | TT-01-map-binding：证明地图格真的读 this TGameplayTerrain 对象：在改包副本里只把 ForetDense.SpeedModifierTrack 0.6→0.1（或 ForetDense.S |
| 136 | `TEugBInteger` | EUG-B 整数（TEugB* 动态值家族整数叶子） | 确定 | 9 | EBI-T1-empty-command-points：验证 #123121（Resource_CommandPoints，props=[]）的缺失 Value 是否等于显式 0。在备份副本中把 #123121 的 OBJE 记录替换为同 id、 |
| 137 | `TGetFromContext_Float` | 从上下文获取·浮点（Evaluable 求值上下文取值器） | 确定 | 8 | gfcf_t01_name_vs_sdn_optics：在测试副本里只改 #114009 的 Name：parStabilizer → parOptics（_ShortDatabaseName 保持 parOptics）；再反向只把 SDN 改成 |
| 138 | `TLocalisationDicoResource` | 本地化词典资源（localisation dictionary resource） | 确定 | 6 | LDR-T1：阳性对照（改文本不改本类）：备份后，只在 `pc\localisation\us\localisation\unites.dic` 把 key 32280711575 的文本从 `KPz T |
| 139 | `TViewVariantDescriptor` | 视图变体描述符（渲染层选择器 / RenderLayerName） | 确定 | 9 | VV-T1：换到已有层：克隆 T-34 的完整 Halo 链（selector→descriptor→carrier→template→TCosmeticHaloDesc→drawer→VVD；或至少  |
| 140 | `TCosmeticSkeletalAnimationOperatorDesc` | 外观骨骼动画操作符表（cosmetic skeletal animation operator） | 确定 | 9 | CSA-T1：验证 DefaultAnimationKey 的语义：克隆 #94255 → 新 operator，DefaultAnimationKey 'STAND'→'COURSE'，其余字段不变；把 |
| 141 | `TAreaEffect` | 区域效果（战略层区域材质） | 推测 | 6 | AE-T1：单个行动材质替换：everything.ndfbin 中 #25（BombardementAerien_Effect_Otan→TRAN[8] GFX）只有 #23.Bombardement |
| 142 | `TGfxDescriptor` | 图形描述符（3D 反馈标签基类） | 推测 | 11 | T-GFXD-01：实验版 NDF：把 UnitBarycentre 的 ApparenceModel #114241.GfxDescriptor 从 #113507 改指一份克隆的 TGfxDescripto |
| 143 | `TGfxDescriptorInfoPanelEtiquette3D` | 图形描述符信息面板标签3D（3D 浮动信息面板/目标标签样式） | 确定 | 7 | T-ETIQ3D-01：未映射的 24 个匿名预设（#113510,#113514,#113517,#113520,#113523,#113526,#113529,#113532,#113535,#113538,# |
| 144 | `TSoundSettings` | 声音播放设置（3D / 距离淡入淡出 / 音量 / 音高） | 确定 | 11 | SS-T1：VolumeRef 是否控制音量：在 T-34 独立克隆链（#81412→#94350→#103182→#97061，连同 #59858/#53658）上整体克隆；把克隆 settings（ |
| 145 | `TGfxBuilder` | 图形构建器（3D 浮动信息面板预设的顶层构建入口） | 推测 | 8 | T-GFXB-01：检验 builder.GfxDescriptor 是否实时决定该预设所用样式：独立副本中克隆 #113535 的 panel 为 Pnew（BackgroundColor 改 (255,0, |
| 146 | `TGfxLevelBuildStateGeoDatabaseModification` | FOB 关卡建造状态地理数据库修改（图形） | 推测 | 8 | T-GLBSTATE-01：基线对照：在 %TEMP% 副本克隆 Building_FOB_ANZ 的 Default 外观链（app #47209 → GfxDescriptor #58909 → State #81 |
| 147 | `TMacroActionDescriptor_Defense` | 宏动作描述符·防御（战略 AI） | 推测 | 12 | TDEF-T1-launchasap-ratio-min：验证 LaunchASAP_RatioMin 在 Defense 中是否也是「按比例集结后再出发」。模板 120323 Defense_neutre_DEF（PML [120565,1205 |
| 148 | `TMacroActionDescriptor_AirStrike` | 宏动作描述符·空袭（战略 AI） | 推测 | 11 | AST-T1-targetselection-clean-pair：用唯一一对“除 EXPR 名外全同”的对象做 TargetSelection 干净对照：120670 Strike_Mixte_Attaque（TS2，1 槽/1 生成器 120543/2  |
| 149 | `TTextStyle` | 文本样式（字号 / 上下字色 / 描边 / 小字号） | 确定 | 8 | T-TEXTSTYLE-01：验证 ColorUp/ColorBottom 是否是竖向渐变的上/下两色以及 RGBA 通道顺序。在独立测试副本里选一个易见的样式：#113601（TCityLabelDescriptor  |
| 150 | `TFunctionCall` | 求值函数调用（Evaluable 函数调用节点） | 确定 | 8 | fc_t01_function_pointer_selects_body：测试副本里只改 TFunctionCall #113884.Function：#113913 SpeedEvaluator → #113927 FuelCapacityIndexColorE |
| 151 | `TFunctionDeclaration` | 求值函数声明（Evaluable 具名表达式函数：名 + 形参表 + 单根函数体） | 确定 | 6 | fndecl_t01_code_pointer_and_empty_const：验证 `Code` 是函数体且空 TConstantInteger #160 当 0：测试副本中 (a) 克隆 #160 为显式 `TConstantInteger{Value=0}`，把  |
| 152 | `TMacroActionDescriptor_Wait` | 宏动作描述符·等待（战略 AI） | 推测 | 10 | WAIT-T1-duration-seconds-basic：验证 Duration 单位=秒且 Wait 会推迟下一个宏。用单策略 AI Rush 119934 的生成器 120391（[AirStrike, Wait10, AirStrike, A |
| 153 | `TCosmeticMovementSoundOperatorDesc` | 外观移动声音操作符表（cosmetic movement sound operator） | 确定 | 14 | MS-T1：淡入/淡出速度值：clone #59203 → 新对象 RunInFadeVelocity 2.0→0.05、RunOutFadeVelocity 4.0→0.05；只把 T-34-85M  |
| 154 | `TSelectHappening` | 选择动作事件（Criteria 索引的 happening 分发器） | 确定 | 5 | SEL-T1：把 TSelectHappening 挂进 T-34 开火链，检验“是否只限 TImpactHappening”+ parPower=2.0 的索引公式：克隆 Unit_T34_85M 的外 |
| 155 | `TSequenceCondition_Wait` | 序列条件·等待（AI 通用策略转移的计时条件叶） | 推测 | 8 | WAIT-T1-seconds-dose：Time 的单位（秒）与剂量响应。基线 AI Attack #119941（FirstGenerator #120076，TransitionList [120077,120078]）：#1 |
| 156 | `TGfxDescriptorPorteur` | 图形载体描述符（位置 / 幽灵 / 编成 GFx 载体配置） | 推测 | 11 | T-GFXP-01：现成带贴片载体替换（Plaque+Aligne）：在克隆的 Unit_T34_85M 链上克隆 Position selector/默认/覆盖，把 #34664、#47498 的 GfxDe |
| 157 | `TMacroActionDescriptor_Test` | 宏动作描述符·测试（战略 AI 反回归） | 推测 | 8 | TMT-T1-testtype-mission-key-map：验证 TestType n ↔ TIASkirmishDescriptor #119948.MissionAndUnitList_OnlyForTest[key=n] 是否同义（同为 TEn |
| 158 | `TGfxDescriptorPath` | 图形描述符路径（3D 路径/箭头样式描述符） | 确定 | 8 | T-GFXPATH-01：主移动路径/幽灵路径：在实验版 NDF 中 clone TGfxDescriptorPath #18542 与 #18543（可各改一个显眼的 Color，如 #18542→纯洋红、#185 |
| 159 | `TMacroActionDescriptor_Deploy` | 宏动作描述符·部署（战略 AI） | 推测 | 12 | TDEP-T1-generationtype-7：验证 GenerationType=7 在 Deploy 上的含义。以只服务一个策略的首生成器 121019（AI Defense；唯一 Deploy 120322）或 121039（Neu |
| 160 | `TConstantLocalisationToken` | 常量本地化哈希（本地化令牌常量） | 确定 | 7 | T-CLT-01：单档换标签（Value 决定文案）：测试副本克隆 #114012（Poor，Value=6919772；仅被 Optics #113964.Param1 引用），把克隆 Value 改成 4 |
| 161 | `TCosmeticHaloDesc` | 外观光环描述（脚下圆环算子） | 确定 | 11 | CHD-01：三 Property 的分工：clone T-34 全链（tdepictiontemplate_59025 + 81201/81202/81203），A 组模板 Operators 只留 [ |
| 162 | `TGfxDescriptorCameraFollower` | 图形描述符·摄像机跟随（跟拍相机参数） | 推测 | 7 | CF-T1：只读基线：在遭遇战与军械库中对原版 T-34 #19914（HeavyTank, 4300）和 A-10 #20557（Airplane, 8600）开游戏自带跟拍/聚焦相机；分别在静止、朝 |
| 163 | `TGfxDescriptorRuseChrono` | 图形描述符诡计计时（RuseChrono 计时标签句柄） | 确定 | 8 | T-RUSECHRONO-01：识别 CommandPoint 计时标签 + TextStyleName / TextStyleTimer 分工：在实验副本里 A) 把 TTextStyle #18606 的 ColorU |
| 164 | `TParamShaderModifierAnimatedDescriptor` | 参数着色器修正器动画描述符（时间动画 / 起止四通道值） | 推测 | 6 | PSM-T1：FOB 残骸 BatimentShader 颜色：备份后克隆 #18570 为 #new70，把 #58911.BatimentShader 由 #18570 改指 #new70（#5891 |
| 165 | `TSmokeModuleDescriptor` | 烟雾模块描述符（烟幕云的半径/时长/高度/地形档） | 推测 | 10 | SM-T1：半径双写归因：克隆 TSmokeModuleDescriptor #103193 为 M′（Radius 3900→7800），同步克隆 TPositionModuleDescriptor  |
| 166 | `TUICursorDefinition` | UI 光标定义（战术瞄准光标槽） | 确定 | 7 | T-UICURSOR-01：验证 HardwareMouseCursorAnimation 的 ObjectReference 分支在非 0 槽是否可用：克隆 #115050（TUICursorDefinition，键 |
| 167 | `TGetFromContext_I32` | 从上下文获取·I32（Evaluable 求值上下文整数取值器） | 确定 | 10 | gfi32_t01_name_vs_sdn_parnumber：测试副本：克隆 #113985（原 Name=SDN=parNumber）为两个变体 A 只把 SDN 改成 parCapacity (Name 仍 parNumber)、B 只把 Name |
| 168 | `TGetFromContext_U32` | 从上下文获取·U32（Evaluable 的无符号 32 位整数取值器） | 确定 | 9 | ctxu32_t01_name_is_context_key：在测试副本里克隆 #56（InGameDuration，call #51.EffectiveParams[0]），把克隆 Name 改为同函数可辨识的另一个现有键（如 InPercent 或 |
| 169 | `TCosmeticHingeOperatorDesc` | 外观铰链操作符表（cosmetic hinge operator） | 确定 | 9 | CHT-T1：验证翼面 OperatorId 是引擎驱动名：克隆 #77130 → 新对象；只改 OperatorId leftWingRoll→leftWingRollX（OperatedBone Ro |
| 170 | `TFireModuleDescriptor` | 开火模块描述符 · 火焰/燃烧区域模块（FireModule） | 推测 | 8 | FM-T1：半径三处归因（P0）。在克隆库复制 Fire_Incendie 全链：U′=clone #34434（其 Position #47337→P′ 必 clone、LinkTeam/Fx 也 c |
| 171 | `TGfxDescriptorRotor` | 图形描述符·旋翼（旋翼叶片 / 转速 / 旋转轴 / 模糊 FX） | 确定 | 11 | ROTOR-T1：停转/槽位：克隆 Unit_A109_CM_ITOW_ITA #20295 的链：clone 操作符 #74518→pack #89824→两个rotor #100161/#100162；只 |
| 172 | `TMacroActionDescriptor_Supply` | 宏动作描述符·补给（战略 AI） | 推测 | 11 | SUP-T1-poollist-typepriority-defines-supply-units：验证 PoolModelList→TPoolElement.TypePriority 是否真的决定 AI 生产的补给兵种。用单策略 AI Attack #119926 的 FirstGene |
| 173 | `TMouseCursorAnimation` | 鼠标光标动画（硬件光标帧动画描述符） | 确定 | 9 | T-MCA-01：HotSpot 原点/单位：克隆 #113826→A、#113827→B；A.TextureList→B；克隆 #115049→D、D.HardwareMouseCursorAnimatio |
| 174 | `TResourceDescriptorTextureAnimation` | 资源描述符贴图动画 | 确定 | 7 | T-TEXANIM-01：验证 FileNameList 是否是“按列表顺序循环的帧序列”。克隆 #113826（TMouseCursorAnimation）→ A、#113827（本类）→ B；B.FileName |
| 175 | `TSimultaneousAction` | 同时动作（并行动作组） | 确定 | 6 | TSIM-T1：并行时序：克隆 T-34 #53658 的 [fx_deplacement] 链（#59046→#81221→#94149/#94150→#102863）到独立模板；分别观察移动时 FX_F |
| 176 | `TConstantWideString` | 宽字符串常量（Evaluable 字符串字面量） | 确定 | 9 | cws_t01_baseline_dispatch：基线（不改 NDF）：在现代战争模式单位的 UI 中记录 9 种 ammo 的 Range/AmmoCapacity 色阶读数，对照 Range 阈值（ATGM 6500/7000/7500 |
| 177 | `THudSoundDescriptor` | HUD 声音描述符（HUD 警报提示音配置） | 确定 | 10 | HUD-T1：端到端触发（用于确认 key 对应关系）：在可复现的遭遇战/剧本中分别触发 9 个 key 对应事件——己方单位被毁、己方单位受损、己方占区、失区、敌占区、敌方俘获补给、发烟、空中走廊失守、 |
| 178 | `TDepictionPylonSet` | 外观挂架组 | 确定 | 11 | DPS-T01：IsPod 在现成 Pod 集上是不是有效渲染开关：先 clone AH-64 #20315 的共享链（#74573 → #89863，及需同步的 conn.PylonSet / gen.P |
| 179 | `TMouseCursorAnimationSoftware` | 鼠标光标动画（软件武器光标动画描述符） | 确定 | 6 | T-MCAS-01：链与键4换图（T-34 主炮）：测试副本里 clone #115064（TUIWeaponCursorDefinition）→D、clone #115076（本类）→A、clone #115 |
| 180 | `TUIWeaponCursorDefinition` | UI 武器光标定义（战术射击·软件武器光标槽） | 确定 | 6 | T-WEAPONCURSOR-01：验证「TAmmunition.WeaponCursorType 数值 → WeaponCursorList 同号 key → 对应图标」。用 T-34 #19914 的弹药 #87905（T |
| 181 | `TMetaCircleDrawer` | 元圆绘制器（Halo 圆环的绘制参数包） | 确定 | 8 | MCD-01-color-bgra-alpha：clone T-34 的 Halo 全链（或至少 clone #81201 + template #59025 + 其上游并重接），再 clone drawer #6 做三组：A 保持 Co |
| 182 | `TMultiPylonSet` | 多挂架设置（Default / Pod / Bomb 三套挂架外观子集容器） | 确定 | 9 | MP-T1：PodPylonSet 是否由 MountingType=1 选中：克隆 AH-64 #20315 的 #74573 为 multiM（不克隆 DPS，只交换指针）；令 clone.Defa |
| 183 | `TUnitListCompanyModuleDescriptor` | 公司单位列表模块（UnitListCompany）：编成规模 / 间距 / 合并半径 | 确定 | 8 | ULC-T1：共享边界：一次性 NDF 副本。A：不 clone，直接把 #58979 的 NbUniteInCompagnieToSpawn 1→2（或 CanBeSupplied→False），部署  |
| 184 | `TFxHandler` | 特效处理器（FxModule 的“事件→FX 动作条目”） | 确定 | 6 | FXH-T1：Fx token 是否按单位 ApparenceModel 模板 Actions 查表（P0）。克隆 Smoke_Fumi60mm #94363 的整链：TUniteDescriptor U |
| 185 | `THierarchicalASEModelSkeletonMask` | 层级 ASE 模型骨架掩码（GDC 动画分层骨骼蒙版） | 确定 | 7 | T-MASK-01：Weights 是否真被运行时消费（全零法）：在实验副本克隆 Unit_CHI_85_Riflemen #18880 的动画链（或最小 clone 叶 #95221 → t_stand gf |
| 186 | `TModernWarfareExperienceLevelDescriptor` | 现代战争经验等级描述符（老兵/疲劳 6 档属性修正表） | 确定 | 12 | XPL-01-level-key-and-bleu-default：隔离副本（整表克隆/仅修改原版 6 对象并回滚）验证 Level 是 manager 的键而非数组顺序，以及 Bleu 未写 Level 的默认值。① 在 Bleu #115162 加显式  |
| 187 | `TParagraphStyle` | 段落样式（NDF 只导出水平/垂直对齐 2 个 Int32） | 确定 | 8 | T-PARAGRAPHSTYLE-01：解码 Alignment（推测=水平对齐）。用入度 1 的 #115069（TUITacticalShootingCursorResource #115047.ParagraphStyle； |
| 188 | `TShowRoomNdfDeck` | 展示厅 NDF 预置牌组（牌组头：显示名 / 阵营 / 国家 / 特化 / 年代 / UnitPacks） | 确定 | 6 | SND-01-deck-identity-consumer：验证 6 副预置牌组由谁/在哪出现，以及 manager→deck→NameToken 的显示链。A 原样；B 把 #122232 REDFOR Starter Deck 的 NameTok |
| 189 | `TAreaColor` | 区域颜色 | 推测 | 5 | TAC-01-all-recolor：整体存在性：备份后把 5 个 TAreaColor.Color 全部改成高对比不透明色（BGRA 写法：红 (0,0,255,255)、蓝 (255,0,0,255)、绿 (0,255,0, |
| 190 | `TCosmeticRotorPortingDesc` | 外观旋翼挂载点描述（Rotors 外观算子 / cosmetic rotor porting desc） | 确定 | 7 | RP-T1：标准克隆链 + 共享隔离：从 Unit_A109_CM_ITOW_ITA #20295 的模板 #55619（Operators[2]=#74518）出发：clone #74518→C、cl |
| 191 | `TDynamicCampaignEventDescriptor` | 动态战役事件描述符 | 推测 | 5 | DCD-T1：调试名是否被消费：备份 everything.ndfbin 并在隔离副本中只把 #122360.StringForDebug 从 'Capture Pawn' 改成 'Capture Paw |
| 192 | `TFeedbackLabelDescriptor` | 反馈标签描述符（全局反馈浮字的 5 个样式/动画槽位） | 确定 | 8 | T-FBL-01：槽位→文案映射：先备份 everything.ndfbin。依次把 #113608/#113611/#113613/#113615/#113617 各自独享的 TextStyle 的 Col |
| 193 | `TGfxDescriptorRotorPack` | 图形描述符·旋翼包（ListeRotor 列表容器） | 确定 | 8 | PACK-T1：空 ListeRotor（0 项）：从 Unit_A109_CM_ITOW_ITA #20295 的模板 #55619（Operators[2]=#74518）出发，clone #74518 |
| 194 | `TLabelTransformationComposition` | 标签变换组成（3D 浮动标签的变换管线容器） | 确定 | 6 | T-LTC-01：验证 PostTranslate 的 Translation 是否控制城市标签位置且 clone 隔离成立。备份 everything.ndfbin；clone #113590→g_city |
| 195 | `TTFSCommand_UISymbol` | TFS 指挥·UI 符号（文本格式脚本内嵌图标命令） | 确定 | 6 | T-UISYMBOL-01：验证 command 键 → #18615 → Texture 的替换：在实验副本里 clone #18622（保留 UsefulnessMask 81920），把 FileName 改到一 |
| 196 | `TWargameDeckEndOfMissionRules` | 战争游戏牌组结束的任务规则 | 确定 | 6 | EOM-T1：基线 + 字段必要性：进入 O1M 任务链（先试 O1M2b→O1M3），记录任务结束时/下一任务里可保留的单位与运输。对照 A 原样；B 删除 Deck_O1M2b #121383 的 E |
| 197 | `TAdditionalMaterialTags` | 附加材质标签（Additional material tags / 材质渲染标签列表） | 确定 | 7 | AMT-T01：HasReflection 对非直升机网格的作用：克隆 T-34 的 high 描述符 #70657 → 克隆 #18565 成 TAdditionalMaterialTags {Tags: |
| 198 | `TCosmeticChassisPortingDesc` | 外观车体悬挂算子入口（Chassis 外观算子 / cosmetic chassis porting desc） | 确定 | 7 | CCP-T1：共享隔离 + 弹簧参数是否生效：从 Unit_T34_85M #19914 的模板 #53658.Operators[4]=#59083 出发；clone #59083→C，clone #8 |
| 199 | `TDebugLabelDescriptor` | 调试标签描述符（4 个全局 3D 调试浮字的样式/绘制参数） | 确定 | 10 | T-DBG-01：标签识别/触发：备份 everything.ndfbin。给 #113480（AdjustedArtilleryShot）的独享 #113481 改 ColorUp/ColorBottom  |
| 200 | `TGfxDescriptorChassis` | 图形描述符·车体悬挂（弹簧/阻尼 / 地形-加速-转向耦合 / 噪声网格 / 三路姿态算子） | 确定 | 10 | GFC-T1：整体倍率：克隆 T-34 链（#59083→#81244，及需要的 operator #94114/#94185/#94186）——把 #53658 的 Operators[4] 从 #59 |
| 201 | `TGfxDescriptorChassis_Operator` | 图形描述符·车体悬挂算子（三通道 行程/吸引/阻尼） | 确定 | 8 | GCO-T1：垂直摆幅限幅（#94114，必须 clone）。在 Unit_T34_85M 链上做：clone #81244→D、clone #94114→O、D.Operator_Translate_V |
| 202 | `TGfxDescriptorDebugLabel` | 图形描述符·调试标签（4 条全局 3D 调试浮字的 GFx 描述符壳） | 确定 | 7 | T-GFXDDL-01：VisibilityRange 语义（2+2 两档）。备份 everything.ndfbin。A) clone #113479 → g_dbgdesc（只克隆本层），把 g_dbgdesc |
| 203 | `TGfxDescriptorPathZonePortee` | 图形描述符路径区域射程（视野圈 / 最大射程圈 / 带射线检测的最大射程圈 / 散布圈的全局 3D 圈样式） | 确定 | 7 | T-ZP-01-color-width-vision：克隆 TGfxDescriptorPathZonePortee #18539（GfxCercleZoneVision）→ ZP1，先只改 Color=(255,0,255,255)，再（第二 |
| 204 | `TGracePeriodStepForDeploiementTimer` | 部署计时器·宽限步长 | 推测 | 6 | TGRACE-01-baseline-countdown：基线（不改 NDF）：开一局本地 skirmish（1 人类 + 低 AI 即可，部署阶段有 launch battle 按钮）。记录部署阶段开始后 e<60 s 时按 launch 后 U |
| 205 | `TMacroActionDescriptor_Reco` | 宏动作描述符·侦察 | 推测 | 11 | RECO-T1-generationtype-9-vs-4：GenerationType 9 与 4 的差别。用 AI Attack 策略 119945（FirstGenerator 120099，末位是 #120481）克隆隔离出一套 strate |
| 206 | `TModernWarfareLabelTransformation` | 现代战争标签变换（3D 标签单体参照系） | 确定 | 8 | T-MWT-01：验证 PostTranslate.z 是否控制竖直位置：先备份 everything.ndfbin。只改 #113484.PostTranslate.z 800→1600（其余不动），进游戏 |
| 207 | `TModularUnitDescriptor` | 模块化单位描述符（队伍/联盟/战略层级模块宿主） | 推测 | 7 | MOD-T1：WorldIndex 层号实验：在一次性副本中只把 #114244.WorldIndex 2→3，分别启动经典 Wargame 遭遇战与 Army General；观察队伍层是否建立、Tea |
| 208 | `TRuseChronoLabelDescriptor` | 诡计计时标签描述符（3D 计时标签：CommandPoint + 增援陆/海/空） | 确定 | 9 | T-RUSECHRONOLABEL-01：验证 Name/Timer 两段样式分工（CommandPoint）：在实验副本 clone #18606→g_nm 并把 ColorUp/ColorBottom 改 (255,0,255, |
| 209 | `FxEvent_OnAddToWorld` | 特效事件·加入世界（FxEvent_OnAddToWorld） | 确定 | 4 | FXEA-T1：事件类切换是否决定触发时刻（P0）。克隆 Smoke_Fumi60mm #94363 整链：U′ 及 ApparenceModel→Depiction→…→TDepictionTemplat |
| 210 | `FxEvent_OnRemoveFromWorld` | 特效事件·在…上移除来自世界（OnRemoveFromWorld） | 确定 | 3 | EOR-T1：删掉 OnRemove handler 后，实体移除时是否仍停止：基于克隆烟链（Smoke_Fumi60mm #94363 → clone launcher L′ 自 #102854；U′. |
| 211 | `TCosmeticDegatFXOperatorDesc` | 外观损伤特效算子表（舰船受损冒烟） | 确定 | 7 | DFX-T1：只改 Scale：在独立克隆的 Unit_Donghae 上，把模板 #55317.Operators[8] 的 #73917 克隆为 #newOp（Scale 10.0→1.0，其余不动） |
| 212 | `TCosmeticLaunchActionDesc` | 外观发射动作（chaleur 排气热浪算子） | 推测 | 7 | CLA-T1：基线观察（不改 NDF）：进遭遇战或观战 Unit_AH64_Apache #20315（模板 #55739，chaleur1+2）、Unit_A109_EOA_1_ITA #20296（模 |
| 213 | `TCosmeticStateDBWriterOperatorDesc` | 外观状态数据库写入器操作符描述（cosmetic state DB writer operator） | 推测 | 8 | SW-T1：删/还原本类：克隆 T-34 的外观模板 #53658（必要时 clone carrier #41578、app #28611 并逐层重接），A=保留 #59334；B=从 Operator |
| 214 | `TEugBFloat` | EUG-B 浮点（TEugB* 动态值家族 Float32 叶子） | 确定 | 4 | EF-T1-infantry-transition-live：验证 #123133（$/GFX/Everything/InfanterieTransitionTime=1.0）是否被运行期按名读取、以及它控制哪种『步兵过渡』。在备份副本中只把 #123 |
| 215 | `TGFxInstanceDirectRenderHandler` | GFX 实例直接渲染处理器（3 实例的 GFx 3D 标签/路径 Scene 句柄） | 确定 | 7 | T-GFXIDRH-01：换 handler 身份但 Scene 不变：#18548 → #115099（同为 Scene=TRAN[1] M3D、top=True、入度 0）。备份 everything.ndfbi |
| 216 | `TGetFromContext_String` | 从上下文获取·字符串（Evaluable 求值上下文取值器） | 确定 | 10 | ctxstr_t01_name_is_lookup_key：测试副本：克隆 #113892（Range 字段的 String getter），只把克隆的 Name 改成不存在的 parNoSuchAmmoType，把 TFunctionCall #1 |
| 217 | `TInfoAxeRotation` | 信息轴旋转（外观铰链的轴向量与角度限位） | 确定 | 8 | IAR-T1：AngleMin/Max 是否夹紧、单位是不是度：clone #89904→A（保持 AxeRotation=(0,1,0)），设 A.AngleMinDegree=-5、A.AngleMa |
| 218 | `TLabelTransformPostTranslate` | 标签变换·后平移 | 确定 | 5 | T-PT-01：验证 Translation.z 是竖直偏移及其量级。先备份 everything.ndfbin。clone #113590→g_city，clone #113593→g_post；把 g_ |
| 219 | `TModuleGuidedMissileDescriptor` | 模块制导导弹描述符（弹体制导模块） | 确定 | 7 | TG-T1-guidance-two-sides：Guidance 两侧读写权与失配：以 Unit_2K12_Kub #18634 的雷达 SAM 链（ammo #81222 → 弹体 #94153 → GuidedMissile #102 |
| 220 | `TPiggyBankDescriptor` | 存钱罐描述符（队伍货币池） | 推测 | 7 | PGB-01-missing-currencytype-default：验证 #114258 缺 CurrencyType 的缺省值。备份 everything.ndfbin 后做三份一次性副本：A 原样；B 给 #114258 补 CurrencyType=0 |
| 221 | `TUnitIdleManagerWatchForwardDescriptor` | 单位待机管理器·前向观察描述符（炮塔待机环视） | 确定 | 8 | WF-T1 (P0) spread-total-degrees：验证 Spread 是度、总张角、绕 AngleRotationBase 中心。克隆 Unit_T34_85M 及炮塔链；克隆 #59092 → M′（其它字段不变）；四臂 A=Spread |
| 222 | `TWargameStrategicGamePhaseDescriptor` | 战争游戏·战略游戏阶段描述符（Army General 战役动态阶段） | 推测 | 7 | TWSP-01-baseline-campaign-cycle：不改 NDF，开一场 Army General 战役（如中国战役/釜山），记录进入战略层后的阶段顺序：开局是否短暂 Init，然后进入可下命令、可点结束回合的阶段；点结束回合后是否进入推演/ |
| 223 | `TCityLabelDescriptor` | 城市标签描述符（战略地图城市名 3D 标签的 2 套全局风格） | 确定 | 7 | T-CITYLABEL-01：两 descriptor 各自对应哪种城市标签（分类/距离档）。备份 everything.ndfbin；只改 #113597（#113594 的 TextStyle）ColorUp/Col |
| 224 | `TConstantBool` | 布尔常量 | 确定 | 6 | T-CB-01：空 #106674 是否 = False（T-34 全链克隆）。克隆 T-34 主炮 tag1 全链（Unit_T34_85M #19914→#28611→#41578→#53658→#59 |
| 225 | `TContinuousSoundImpactHappening` | 持续命中声动作事件（连发命中声） | 确定 | 9 | CSIH-T1：验证 WorldImpact 字符串 → #113619.Happenings → 本类 的查表路由。备份 everything.ndfbin；用 T-34/85M 的 tag3 克隆链（# |
| 226 | `TCosmeticMovementFXOperatorDesc` | 外观移动特效算子表（MovementFX：履带/车轮扬尘 与 两栖水花） | 确定 | 14 | MFX-T1：FXName 是否真是 Actions 触发键：clone #58997，只把 clone.FXName 改成 'fx_deplacement_missing'（OperatorId 保持  |
| 227 | `TCosmeticMvtCarouselOperatorDesc` | 外观移动转盘算子描述（MvtCarousel：雷达旋转 / 扇区摆扫） | 确定 | 10 | CMC-T1：整圈模式基准（#59061）：Unit_Shilka #19855 → Modules['ApparenceModel'] #28261 → carrier #41264 → templat |
| 228 | `TCriticalEffect_EvacuateAirplane` | 致命伤·撤离飞机（固定翼涡轮失效 → 强制撤离） | 确定 | 10 | EV-T1-forced-evac-basic：基本定性（侧/后 → 强制撤离）：复制 Unit_A10_Thunderbolt_II #20557。clone CE #45192 → CE′；把 CE′.EffectsOnSides 清 |
| 229 | `TGamePhaseManagerDescriptor` | 游戏阶段管理器描述符（全局阶段机总表） | 推测 | 7 | TGPM-01-baseline-classic：不改 NDF，开一局普通遭遇战（AI 对 AI 或 skirmish），记录加载后最先出现的阶段：是否先有部署阶段（launch battle / 倒计时）、再进入战斗；加载是否正常。判读： |
| 230 | `TImpactHappening` | 命中动作事件（投射物 × 表面 的二维命中矩阵） | 确定 | 5 | IMP-T1：触发场景 + 两半分工。备份/克隆 TMimeticWorldDescriptor #113619 的 impact 子树，仅改 #113619.Happenings['impact'] 的 |
| 231 | `TIntrinsicCall_NParam` | 固有调用·N参数（Evaluable · ToVector 向量构造） | 确定 | 7 | intrn_t01_tovector_semantics_order：验证 ToVector 的语义、分量顺序与是否被消费：在测试副本里克隆一个单位的 fx_flare 链（Unit_Chamsuri/Unit_F16A_Netz 等；至少克隆 TSequen |
| 232 | `TLevelBuildFXEntryRemapper` | 等级建造特效条目重映射器 | 推测 | 7 | T-LBFXR-01：clone 基线（%TEMP% 工程 import-unit Building_FOB_ANZ）：克隆 #94082→v'、#102814→r1'、#102815→r2'（字段原样）；v'. |
| 233 | `TModernWarfareSupplyDescriptor` | 现代战争补给描述符（补给速率 / 成本 / 默认射程规则） | 确定 | 12 | TMWSD-01：不改 NDF，#21 四通道基线：常规遭遇战用 Unit_Alvis_Stalwart #18726（#35069，800）分别给空油、受伤、空弹的 T-34 #19914 与另一辆空补给车 |
| 234 | `TModuleFxLauncherDescriptor` | 模块特效发射器描述符（FxModule：火/烟实体的生命周期特效） | 确定 | 7 | FXL-T1：【P0】FxModule / Handlers 的必需性。用 Smoke_Fumi60mm #94363 整链：clone TUniteDescriptor U′（含 TypeUnit/Li |
| 235 | `TModuleSelectorCondition_OR` | 模块选择器条件·或（filter 条件树的二元 OR 复合节点） | 确定 | 5 | OR-T1-union-vs-leaves：验证 #47305 = OR(11==1, 11==2) 是两支的并集（「两场景都生效」）并区分 1/2。克隆 Unit_T34_85M 与 T-34 的 WeaponManager sel |
| 236 | `TModuleSelectorCondition_ParamEquals_Integer` | 模块选择器条件·参数等于·整数 | 确定 | 3 | TPEQ-01-param11-context-map：验证 ParamValue=1/2 与运行时上下文的对应、并确认比较由这个叶子的 ParamValue 决定（可与 TModuleSelectorFilter 的 TF1 合并执行）。用 U |
| 237 | `TNdfVectorList` | NDF向量列表 | 确定 | 5 | TVL-01-bypass-footprint：备份后，用 everything.ndfbin 副本把 #48.VectorList 的 4 点缩成明显更小的方形（如 x/y 均 ±2000，z=0）；在遭遇战选 FOB（至少看 Buil |
| 238 | `TResourceTexture` | 资源贴图（基础纹理叶子；路径/区域填充用的虚拟纯色纹理） | 确定 | 9 | T-RTEX-01：只换宿主指针：在可回滚副本中，把 TGfxDescriptorPath #113502（GfxReinforcementPath）.Texture 从 #113504 改为 #18550，其 |
| 239 | `TSequenceCondition_Not` | 序列条件·非（AI 通用策略转移条件树的一元逻辑 NOT） | 推测 | 6 | NOT-T1-boolean-inversion-loop：NOT 是否真的取反（用 #119950 的互补回路）。基线：AI Defense Progressive #119950（EXPR Strategie_IA_Eco，FirstGenera |
| 240 | `TTFSCommand_StyleChange` | TFS 指挥·样式变化（文本格式脚本内嵌样式切换命令） | 确定 | 7 | T-TFSSTYLE-01：验证 StyleChange 真的作用于 CommandPoint 文本。在测试副本里把 #18621 的 ColorUp/ColorBottom 改成亮红 (255,0,0,255)，#1 |
| 241 | `TTeamCurrencyManagerModuleDescriptor` | 队伍货币管理器模块描述符 | 推测 | 6 | TCM-01-controller-swap-classic：一次性副本只把 #114248.ControllerName 的 STRG 索引 29590→29619（改成 StrategicTeamCurrencyManagerController） |
| 242 | `TTransporterCompanyModuleDescriptor` | 运输方连队模块描述符（公司侧 Company.TransporterCompany 模块；ControllerName + LoadRadius） | 确定 | 7 | TC-T1：LoadRadius 阈值是否决定装载交互距离：克隆 Unit_AMX13_VTT + Company_AMX13_VTT 及其 selector#59376→descriptor#8145 |
| 243 | `TAcknowHQIntelContainerDescriptor` | 总部情报语音应答容器描述符 | 确定 | 8 | HQIC-T1：验证内容成员关系：基线记录下达 Move 指令时 HQ_Order_Move_All（#231–#238）播放；在备份副本上把这 8 个引用从 #206.Content 移除（对象仍保留）， |
| 244 | `TAcknowManagerDescriptor` | 语音管理器描述符（Acknow 应答语音总管） | 确定 | 6 | AM-T1：整体换 manager：克隆 #926（以及 #206/#927 的克隆容器，Content 浅拷贝即可）→ 把 #18514.AcknowManagerDescriptor 改指新 man |
| 245 | `TAcknowUnitContainerDescriptor` | 单位语音应答容器描述符 | 确定 | 8 | AUC-T1：Content 增行（最核心）：克隆 RDA Tank Select v1 行 #1828（连同 SD #8264 / stream #13728；把 FileName 改到新的独特 .og |
| 246 | `TAirplaneConstantesModernWarfareDescriptor` | 现代战争·飞机常量描述符（飞机全局常量单例） | 确定 | 7 | ACMW-T1-evac-angle-25-vs-45：备份 everything.ndfbin 后，在隔离副本里把 #1.EvacuationAngle 从 0.4363323（25°）改为 0.7853982（45°）作 A、0.087266 |
| 247 | `TAirplaneModuleDescriptor` | 飞机模块描述符（公司 Airplane 槽 / 航空连） | 确定 | 6 | EA-T1-evacuationtime-8-vs-25：克隆 Company_A10_Thunderbolt_II #56837 的整条公司链并连带克隆 Unit_A10_Thunderbolt_II #20557 成新单位（新 Descript |
| 248 | `TAllUnits` | 全部单位总表（全局可玩单位名册） | 确定 | 6 | ALLU-T1：登记入口隔离：克隆 Unit_T34_85M 组成新单位（新 DescriptorId、私有 CompanyUnit/Company），分 A 只 append PlayableUnits； |
| 249 | `TAllianceDescriptionModuleDescriptor` | 联盟描述模块描述符（经典 Wargame 联盟层） | 推测 | 5 | AD-T1：删模块：一次性副本中把 TModularUnitDescriptor #114245 的 Modules[0]（键 'AllianceDescription'→#114255）删掉，其余字段 |
| 250 | `TBaseClass` | 基础类（空对象 / EXPR 命名空间锚点） | 确定 | 5 | TBC-T1：验证 everything 的 LocalisationConstantes TBaseClass 节点是否真是引擎本地化按名查找的锚点：三臂 A=原版；B=只把 EXPR 树中 #1231 |
| 251 | `TBaseUniteConstantes` | 基础单位常量（全局单位视觉常量单例：Gfx 载体 / 路径 / 视野圈 / 烟幕 / 步兵可见范围） | 确定 | 5 | T-BUC-01：字段→圈绑定（只交换 #18529 的指针，不改目标）：实验 NDF 把 GfxCercleZoneVision 与 GfxCercleCheminPorteeMax 两个字段互换（Zone |
| 252 | `TBase_Apparence_Constante` | 外观全局常量（材质包 / 畏缩阈值 / 不透明渲染层） | 推测 | 7 | BAC-T1：全局渲染层：备份 everything.ndfbin 的副本 A，只把 #18515.ViewVariantDescriptor 从 #18516 改指 #18555（TViewVarian |
| 253 | `TBatimentPaths` | 建筑路径 | 确定 | 6 | BP-T1-bypass-footprint：备份后只改 #48（最安全是先用 BP-T5 的单 FOB 克隆链）：A 把 VectorList 缩成 4 点 (-2000,-2000,0)、(2000,-2000,0)、(2000,2 |
| 254 | `TBuildingModuleDescriptor` | 建筑模块描述符 | 确定 | 8 | TBMD-01-distance-road-sweep：先备份并在测试档做原版基线：选一张有明确道路的地图，用 FOB（Building_FOB_ANZ #20835 或 RDA #20850）进入部署阶段，沿道路一侧逐点试放，记录原版禁止放置的 |
| 255 | `TCommandementZoneManagerDescriptor` | 指挥区（CommandPhase）管理器描述符 | 推测 | 10 | T-CZONEMGR-01：不改 NDF：开一局普通遭遇战，分别停在部署阶段与指挥阶段，录屏/截图并记录：指挥区（CommandPoints 区域）的默认/受阻叠层样子、3D CommandPoint 标签文字与数值、 |
| 256 | `TCosmeticCaterpillarTrackOperatorDesc` | 外观·履带行动作操作符描述（Tracks：高模履带贴图滚动 / 履带行走算子） | 确定 | 8 | CCT-T1：基准 LOD：Unit_T34_85M #19914 原样（template #53658，Operators[5]=#59042）。近景 high、强制 mid、low 与 wrecked |
| 257 | `TCosmeticSetToPoseOperatorDesc` | 外观·设置姿态操作符描述（0 属性、姿态复位算子） | 确定 | 7 | CSP-T1：删除实验（必要性）：备份 NDF；把 Unit_T34_85M #19914 的主模板 #53658.Operators 第 0 项 #58991 删掉（其余 7 项顺序不动）。#53658 |
| 258 | `TCosmeticTorsoTwisterOperatorDesc` | 外观躯干扭转操作符描述（cosmetic torso twister operator） | 确定 | 8 | TT-T1：验证 Torso 指针是激活条件：在 Unit_2eme_REP #18648 的独立副本链上克隆主 SA 算子 #94255 → A，去掉/置空 A.Torso（保留 accessor # |
| 259 | `TCosmeticWheelsOperatorDesc` | 外观·车轮动作操作符描述（Wheels：轮式载具的轮轴滚动 / 轮骨自转算子） | 确定 | 9 | CWO-T1：基准 LOD：Unit_BTR_60PB_NK #18825（template 48266，Operators[4]=#58996；alts 60914 high / 60915 mid / |
| 260 | `TCriticalEffect_DieDieDie` | 致命伤·即死（直升机尾桨摧毁） | 确定 | 8 | DD-T1-basic-instant-kill-fullhp：基本定性：复制 Unit_AH1E_Cobra #20306；clone CE #43694 → CE′、clone #55615 → D′；把 CE′.EffectsOnRear 清到只剩 |
| 261 | `TCurrentProductionFeedbackManager` | 当前生产反馈管理器 | 推测 | 6 | T-CPFM-01：SpawnLocationFeedback 的角色：备份 everything.ndfbin；clone #113502→A，A.Color=(255,0,0,255)、A.Width=30 |
| 262 | `TCurrentSavingVersion` | 当前保存版本号（全局保存版本常量单例） | 确定 | 4 | TCSV-T1-version-32-vs-33-save：备份 everything.ndfbin；隔离副本里把 #0.VersionNum 32→33（只改 4 字节 UInt32）。原版=32 作对照。新版启动后分别：（A）新建一个战役存档/快 |
| 263 | `TCurrentSelectionFeedbackManager` | 当前选择反馈管理器（全局「当前选中单位」的战术瞄准反馈 + 生成位置箭头路径资源管理器） | 推测 | 6 | T-CSFM-01：SpawnLocationFeedback 的角色：备份 everything.ndfbin；clone #113505→A，A.Color=(255,0,0,255)、A.Width=30 |
| 264 | `TDebugDepictionSelector` | 调试外观选择器（零字段 / 单档 high 选择器） | 确定 | 5 | DBG-T1：TDebug 对多档模板的返回值（P0）。在 disposable NDF 副本里：clone T-34_85M 链（#53658 模板 + #41578 carrier；或只 clone  |
| 265 | `TDeckAttributes` | 牌组属性单例（阵营→国家/联盟、特化/年代词表与年代上限） | 确定 | 8 | TDA-01-faction-country-menu：验证 MapFactionToCountry 是否决定每方可见的国家菜单。A 基线：新建牌组，记录 REDFOR 可选国家（应无 SWE）与 BLUFOR 可选国家（应有 SWE）。B 只把 |
| 266 | `TDepictionPylonSelector` | 外观挂架选择器 | 确定 | 10 | TPS-T01：HighLimit 是否是 high 档距离上限：克隆 #102871（HighLimitFar=60000、Camera/CMMW 原样），只改 HighLimit 20000→2000； |
| 267 | `TDeploiementGamePhaseDescriptor` | 部署游戏阶段描述符（经典 Wargame 战斗 · 部署阶段） | 推测 | 9 | TDPH-01-baseline-grace-windows：不改 NDF。本地 skirmish（1 人类 + AI）；分别在部署阶段开始后约 e≈30、90、150、200 s 时按 launch battle（每次重开；e=0.2×tick−In |
| 268 | `TDeploiementZoneManagerDescriptor` | 部署区（DeploiementPhase / 部署阶段）管理器描述符 | 推测 | 12 | T-DZONEMGR-01：不改 NDF：开一局普通遭遇战，分别停在部署阶段与指挥阶段，录屏/截图并记录：部署阶段边界/默认区域叠层、CommandPoint 3D 标签文字与数值、陆/空/海增援入口箭头与文字、部署计 |
| 269 | `TDynamicPathDrawerDescriptor` | 动态路径绘制器描述符 | 确定 | 7 | T-DPD-01：在实验版 NDF 中 clone #115039（及必要时 #115045/#115046 先不动），把 TPathDrawingManager #115032.PathDrawerBank |
| 270 | `TEnumAlertMessageType` | 警报消息类型枚举（AlertMessage_Enum，17 项 HUD 警报词表） | 确定 | 7 | EAM-T1-reorder-values：只读实验（克隆备份）：交换 everything.ndfbin #125790.Values[4]（AlertMsg_Zone_SecuredByPlayer）与 [5]（AlertMsg_ |
| 271 | `TEnumResourceList` | 枚举资源列表 | 推测 | 7 | ERL-T1-swap-values-0-1：验证 TEnumResourceList.Values 的下标顺序是否被运行时按序消费。备份 everything.ndfbin 的独立副本；只把 #123124.Values[0] 与 [ |
| 272 | `TEnumUnitTypeForPool` | 池用单位类型枚举（战略 AI 兵种池词表） | 推测 | 6 | TUTP-T1-values-label-rename：在备份/临时副本中只改 Values[21] 的字符串 `CavTank` → `ZZ_CavTank`（不动任何整数）；载入并跑同一 AI 遭遇战场景，观察能否只读加载/存档、AI 采购是 |
| 273 | `TEugBBoolean` | EUG-B 布尔（TEugB* 动态值家族 Bool 叶子） | 确定 | 5 | EBB-T1-f1-help-toggle-live：验证 EnableHelpF1 是否控制「F1 帮助」。在备份副本里只把 #125788 的 Value 从 True 改为 False（core/ndf_edit.NdfEditor.se |
| 274 | `TEugBDicoPBaseClass` | EUG-B 词典基础类（TEugB* 动态值字典节点） | 确定 | 8 | EDC-T1-dico-vs-ias-read：验证运行时读 dico #125932 还是读 TIASkirmishDescriptor #119948。副本 A：只在 #125932.Value 里把 key1 的外层列表 #1259 |
| 275 | `TEvaluationMenaceConstantesDescriptor` | 威胁评估常量描述符（全局威胁圈 / Threat-evaluation constants） | 确定 | 5 | TELM-T1-radius-shift-avoidance：备份 everything.ndfbin；隔离副本 A 把 #18.CercleMenace 26000→52000（≈700 m），B 改 104000（≈1400 m），C 改 0，D  |
| 276 | `TFeedbackTextManager` | 反馈文本管理器（全局 HUD 屏幕反馈浮字的 5 槽位表） | 确定 | 5 | T-FTM-01：入口指针是否权威 / manager 能否克隆：备份 everything.ndfbin。clone #115033→M2（其 FeedbackDescriptors 先保持原 5 个 id |
| 277 | `TFloatArmeArmureContainer` | 浮点武器-装甲系数容器（9×25 稀疏浮点矩阵） | 不确定 | 4 | F1：隔离副本只改 #113377.Values：把 key=3（HE）行 col=5 的 0.3 改为 0.0（TGameplay 同行列=1.0，可明显区分乘算）。用任一 Arme=3 的 H |
| 278 | `TFormationConstantes` | 队形常量 | 确定 | 11 | FNC-T1-espace-section-scale：备份 everything.ndfbin；隔离副本 A：把 #3.EspaceEntreSection 的 10 个值统一 18275→9137.5（半）；B：→36550（双）；C=原版。 |
| 279 | `TGameplayArmeArmureContainer` | 玩法武器装甲容器（Arme × 装甲伤害倍率表） | 确定 | 9 | GAC-01：行=Arme 码的端到端验证：复制 Unit_T34_85M，克隆 #87905 为 g_ap（保留 PD1.0），Arme 44→54（HEAT n10→n20），在固定距离、同一射手/目 |
| 280 | `TGetFromContext_Bool` | 从上下文获取·布尔（Evaluable 求值上下文布尔取值器） | 确定 | 11 | ctxbool_t01_name_is_context_key：测试副本：克隆 #66（只改副本），Name 由 InTheMoreTheBest 改成不存在的 InNoSuchBoolKey；把 #54.EffectiveParams[3] 重指克隆体 |
| 281 | `TGfxDescriptorPorteurGroupHelper` | 图形描述符载体组辅助 | 确定 | 5 | T-PGH-01：低风险 clone 验证：在克隆链/测试副本里 clone #18538（保持 TGfxDescriptorPorteurGroupHelper，class_id=44）并给唯一新短名，把  |
| 282 | `TGfxDescriptorTexte` | 图形描述符文本（光标信息 3D 文字） | 确定 | 8 | GFXT-01：颜色/字号是否生效、Color 通道序。测试副本 clone #115038→D1，仅把 Color=(255,0,0,255)、FontSize=28（其余 7 字段保留），把 TWorl |
| 283 | `TGfxDescriptorUnderCursor` | 图形描述符下光标（光标下单位 GFx 描述符） | 确定 | 3 | T-GFXUC-01：基线录像 + 短名改名对照：在实验 NDF 副本（不要动原版）里把 #115037._ShortDatabaseName 从 'GfxPorteurUnderCursor' 改为唯一值（如  |
| 284 | `TGfxProperties` | 图形属性（GFx 全局单例 / 默认 3D 世界上下文） | 确定 | 8 | GPR-T1：World 换成本文件已有 token：在 everything.ndfbin 隔离副本里把 #113589.World 从 TRAN[0] '$' 改成 TRAN[3] 'DefaultW |
| 285 | `TGroupModuleDescriptor` | 组模块描述符（WargameGroup 的 GroupModule 槽） | 确定 | 7 | GRP-T1-remove-groupmodule：隔离副本改 everything.ndfbin：从 #114246.Modules 删掉 `GroupModule`→#114256 这一项（保留 #114257 StateEngineGr |
| 286 | `TGroupableUnitModuleDescriptor` | 可编组单位模块描述符 | 确定 | 6 | GU-T1：复现“删 GroupableUnit ⇒ 公司逻辑崩溃”（rd_mod FPV 的已归档旁证）。一次性 NDF 副本；克隆 T-34 单位→公司链，让公司 8 槽及各 selector/De |
| 287 | `THelperVisibility` | 辅助可见性 | 推测 | 6 | T-HV-01：备份实验 NDF；clone #18559 → hv1（World/Camera/RangeList 三值原样复制，不递归）。只把 TDynamicPathDrawerDescriptor  |
| 288 | `TIASkirmishDescriptor` | AI 反回归测试描述符（IA_Test / AI 遭遇战描述符） | 推测 | 8 | IAS-T1-entry-and-scope：验证 #119948/#119925 是否只在 IA 反回归测试路径被读取。A=原版；B=clone_object(#119948) 得 D*，把 #119925.IATestAntiReg |
| 289 | `TIASkirmishList` | AI 遭遇战列表（全局 AI 策略清单 / 反回归测试入口） | 推测 | 6 | TSL-T1-solo-index-and-fallback：验证 IAStrategyListForSoloCampaign 是否按索引决定 solo/战略战役所选 AI 策略，以及越界回退。A=原版；B=clone #119925 的副本（或只改副 |
| 290 | `TInterfaceInGameResources` | 局内 UI 资源入口（GFX 层 → UI 层 管理层 / HUD / 警报资源） | 确定 | 6 | IIGR-T1-manager-import-to-logic：克隆/备份 everything.ndfbin，仅把 #115141.UIWargame2InGameManagerHandler 的 import slot 从 296 改为 299（IM |
| 291 | `TIntrinsicCall_1Param` | 固有调用·1参数（Evaluable 一元内建 · round） | 确定 | 5 | intr1_t01_round_vs_identity：在测试副本验证 #196 是 round 而不是恒等/分组：把 #120.EffectiveParams[0]（原 #146）逐次改指新建的 TConstantFloat 常量 p=0.4、 |
| 292 | `TLabelDrawer` | 标签绘制器（旧 TText3D 地图标签的绘制配置 / RenderLayersManager 桥） | 确定 | 6 | T-LABELDRAWER-01：克隆隔离是否可行：备份 everything.ndfbin；用 core/ndf_build.py 的 clone_object 复制 #113596→g_drawer（2 个字段原样保留） |
| 293 | `TLabelManager` | 标签管理器（旧 TText3D 地图标签的全局排序/更新管理器） | 确定 | 6 | T-LABELMGR-01：SortLabelsMode 1→0 是否关闭排序、影响重叠标签的覆盖次序。备份 everything.ndfbin；只改 #113595.SortLabelsMode 1→0；进战略地图， |
| 294 | `TLabelRenderLayersManager` | 标签渲染层级管理器（旧 TText3D 地图标签的渲染层与投影相机上下文） | 确定 | 5 | T-TLRM-01：RenderLayerArray 的名字到底能不能按名解析到 TRenderLayerArray。备份 everything.ndfbin；只改 #113599.RenderLayerArr |
| 295 | `TLabelTransformFaceCam` | 标签变换·朝向镜头 | 确定 | 5 | T-FC-01：验证 FaceCam 是否就是城市/山标签的 billboard 朝向来源及克隆隔离。备份 everything.ndfbin；clone #113590→g_city（保留 Transfo |
| 296 | `TLabelTransformFakePerspective` | 标签变换·伪透视（DebugIA 3D 标签的混合缩放节点） | 确定 | 7 | T-FP-01：验证 ScalePerAltitudeConstReso 控制『按相机高度』候选的权重/幅度。备份 everything.ndfbin；clone #113489→g_dbg，clone # |
| 297 | `TLabelTransformPixelConstant` | 标签变换·像素恒定缩放（City/Mountain 3D 标签的屏幕像素缩放节点） | 确定 | 7 | T-PXC-01：基线：不改数据。在战略视图/大地图找可见的城市标签（#113594 / #113600 链）与山标签（#113604 链），固定角度、UI 缩放、分辨率，把相机从近到远至少 3 档（都在 M |
| 298 | `TLabelTransformPostTranslateForArea` | 标签变换·区域后平移 | 确定 | 4 | T-PTFA-01：验证 #18613 在当前数据下是零位移（no-op）/ 删除它不变。A（增援文本）：备份 everything.ndfbin；clone #18609→g_reinf（Transforma |
| 299 | `TLabelTransformPreTranslate` | 标签变换·预平移 | 确定 | 7 | T-PRE-01：验证 Translation.y 的位移方向/幅度（主值 -50）。备份 everything.ndfbin；clone #113489→g_dbg，clone #113493→g_pre， |
| 300 | `TLabelTransformScaleAsInterface` | 标签变换·随界面缩放 | 确定 | 6 | T-SAI-01：验证 #113494 是否/何时影响城市标签，以及是否只改尺寸不改锚点。备份 everything.ndfbin；clone #113590→g_city（保留原 4 个元素引用），从 g_ |
| 301 | `TLabelTransformVerticalFollowView` | 标签变换·垂直跟随视图（3D 标签的竖直公告板朝向节点） | 确定 | 5 | T-VFF-01：ZOrientation 是绕竖轴的度制偏航。备份；clone #113489→g_dbg、clone #113490→g_vff；g_dbg.Transformations[0] 仍指 g |
| 302 | `TLabelTransformVerticalQuantizedOrientation` | 标签变换·垂直量化朝向（绕竖轴的 4 向量化偏航 + 平滑/动画） | 确定 | 6 | T-VQO-01：验证 AnimDuration 是象限切换的过渡时长，和 clone 隔离。备份 everything；clone #18604→g_cp（保留列表）、clone #18612→g_or 并 |
| 303 | `TLinkAllianceModuleDescriptor` | 链接联盟模块描述符（LinkAlliance · 队伍→联盟链接） | 推测 | 6 | LKA-T1：删模块（经典一侧）：一次性副本只删 #114244.Modules[7]{LinkAlliance→#114254}（其余 7 槽及所有其它对象不动），保留 #114262 原样；同时跑原版 |
| 304 | `TLinkToDistrictModuleDescriptor` | 城镇街区链接模块描述符（District link module） | 确定 | 6 | LTD-T1-scan-offset：只克隆 #59208 为 #59208s（RelativeScanningPosition 从 (0,0,520)→(0,0,0)），把 Unit_2eme_REP_FAMAS #18649 |
| 305 | `TLodSelector` | 细节层级（LOD）选择器 | 确定 | 12 | LOD-T01：确认阈值顺序与切换方向：clone #94256（S）与 #82688（T，连同 4 个 descriptor 和 3 个 mesh）；给 T 的 mid/low 各换一个可区分的现有 .A |
| 306 | `TMacroActionDescriptor_Harass` | 宏动作描述符·骚扰（战略 AI） | 推测 | 10 | HARRASS-T1-activate-in-generatorlist：0 入边的 Harass 能否被 GeneratorList 泛型消费。A=原版 119929 AI Rush（FirstGenerator 119979，TIASkirmishList s |
| 307 | `TMimeticWorldDescriptor` | 拟态世界描述符（Mimetic World 全局单例） | 确定 | 8 | MIM-T1：软键路由：备份 everything.ndfbin；以 T-34/85M tag3 连发链为模板（克隆 TDepictionTemplate.Actions→TCompositeHappen |
| 308 | `TMissileCarriageConnoisseurHandler` | 导弹挂载行家处理器 | 确定 | 8 | MCH-T1-remove-topo-or-object：验证 NDF #113372 是否是创建 handler 单例的必要来源。备份 everything.ndfbin 的独立副本；用 NDF 容器工具只把 TOPO 里的 #113372 条目 |
| 309 | `TModernWarfareArrivalFormationConstantes` | 现代战争到达队形常量 | 确定 | 8 | AF-T1-baseline-arrival-layout：备份 everything.ndfbin；原版 #2 不变。在训练/遭遇战里调用一个 ≥4 辆的 company（如 Company_T34_85M），让它从集结点/增援处到达，录屏并在到达 |
| 310 | `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` | 现代战争动态战役队伍描述模块描述符（Army General 战略队伍 TeamDescription） | 推测 | 6 | TMWD-T1：删模块/模块必需性：一次性副本中把 TModularUnitDescriptor #114262 的 Modules[2]（键 'TeamDescription'→#114272）删掉，其余 |
| 311 | `TModernWarfarePlayerXPCalculatorDescriptor` | 现代战争玩家经验计算器描述符 | 确定 | 6 | PXP-T01：结局档倍率是否被消费。一次性 test copy：只把 #50 的 7 个结局倍率 XPMultiplier{TotalVictory,MajorVictory,MinorVictory,T |
| 312 | `TModernWarfareResourcesAccesser` | 现代战争资源访问器（资源编号单例） | 推测 | 8 | MWRA-T1-swap-political-moral：验证 1=政治点、2=士气点的运行语义（最优先）。备份 everything.ndfbin 的独立一次性副本；用 NdfEditor 对 #19 只做 set_scalar('Politic |
| 313 | `TModernWarfareStrategicTeamInviteModeModuleDescriptor` | 现代战争战略队伍邀请模式模块描述符（Army General 战略队伍 InviteMode） | 推测 | 6 | MWSTI-T1：删槽/必需性：一次性副本删除 #114262.Modules[3]（键 'ModernWarfareStrategicTeamInviteMode'→#114273），其余 4 个模块与所有 |
| 314 | `TModernWarfareTacticalGameRulesHelper` | 现代战争·战术游戏规则辅助（TSingleton 全局常量） | 推测 | 8 | TGRH-T01：宽限/单位：用 table_edits 只把 #46.EconomyTimeOfGraceInMinutes 5→1（其余不动），Economy 模式、同一张图/时间/分数设置/AI，固定随 |
| 315 | `TModernWarfareTeamAirportModuleDescriptor` | 现代战争队伍机场模块描述符（队伍级 TeamAirport / 固定翼整备规则入口） | 推测 | 8 | MWTA-01-baseline-airport-rearm：原版、不改 NDF：在经典 Wargame 遭遇战（有航空/机场面板的地图）里取固定翼，分别做「打空弹药」「掉燃油」「受伤」后按 EVAC 的三组单通道测试，读机场面板的整备时间与恢复后的状 |
| 316 | `TModernWarfareTechnologieManagerDescriptor` | 现代战争技术管理器描述符（队伍级科技/解锁管理器 · controller-only） | 推测 | 4 | TTM-T1：删槽 / 禁模块：一次性副本 A 只删 #114244.Modules[4]{ModernWarfareTechnologieManager→#114251}（其余 7 槽及所有其它对象不动 |
| 317 | `TModernWarfareUnitDescriptorResource` | 现代战争单位描述符资源 | 确定 | 12 | udr_t01_range_threshold_clone：副本：克隆 TConstantFloat #112738（6500.0）→ 设 4000，只把 #114071（ATGM 支的 `parRange < 6500` TIntrinsicCal |
| 318 | `TModernWarfareUnitRatioDescriptor` | 现代战争单位比率描述符（单位信息面板色阶阈值表） | 推测 | 8 | URD-T1：备份 everything.ndfbin；只改 #115160.StrengthColorStep 为 [100, 200, 300, 400]（同时观察原值 [1,5,10,15]）。进入 |
| 319 | `TModernWarfareUniteDescriptorConstantes` | 现代战争单位描述符常量 | 推测 | 8 | MWU-T1-unit-ghost-flags：备份 everything.ndfbin。隔离副本 A：只把 #114237.InitialFlagSet 从 [33,41,50,53] 改为 [41,50,53]（删 33）；B：改为  |
| 320 | `TModuleSelectorCondition_AND` | 模块选择器条件·与（filter 条件树的二元 AND 节点） | 确定 | 5 | AND-T1-operand-truth：验证 #102816 是否真为布尔与（A、B 都真才真）、A/B 是否可交换、是否幂等。克隆 Company_T34_85M #53657 的 Label selector #70656 与 |
| 321 | `TModuleSelectorCondition_ParamEquals_Boolean` | 模块选择器条件·参数等于·布尔（filter 条件树的布尔参数叶） | 确定 | 3 | PEQB-T1-bool23-through-label-chain：验证 #108459 是否真的作为 Bool(P23) 的布尔叶工作、它是否只在 P11==2 分支影响公司 Label。克隆 Company_T34_85M #53657 的完整 Labe |
| 322 | `TMountainLabelDescriptor` | 山地标签描述符（战略地图山名 3D 标签的唯一全局风格 + 外框） | 确定 | 8 | T-MOUNTAIN-01：确认山标签是否可见及归属。备份 everything.ndfbin；只改 #113606（TTextStyle，1 入边）的 ColorUp/ColorBottom→(255,0,255,2 |
| 323 | `TMouvementHandler_BarycentreModuleDescriptor` | 移动处理器·重心模块描述符（UnitBarycentre 的控制器空壳 / 坐标平均） | 确定 | 6 | BARY-T1：重心=位置平均（脚本/运行时）：在支持脚本的动态战役或场景副本用 TVariableUnitGroup 放 2–4 个可移动单位，调用 CreateUniteBarycentre()（实际签 |
| 324 | `TNewObjectiveManager` | 新目标管理器（任务目标通知标签的 IExecutor 队列管理器） | 确定 | 8 | T-NEWOBJ-01：删掉单个 info panel clone 的 ObjectiveManager：备份后用 mod 副本 clone TGfxDescriptorInfoPanelEtiquette3D # |
| 325 | `TOrderDescriptorManager` | 命令描述符管理器（OrderDescriptors 映射全局单例） | 推测 | 10 | ODM-T1-key1-value0：备份后只把 #113840.OrderDescriptors 中 key=1 的 value 从 1 改为 0（其余 12 条不动）；启动遭遇战/看单位命令栏与订单按钮（Move/Stop/ |
| 326 | `TParamShaderModifier_Constante` | 参数着色器修正器·常量（全局外观状态 → 动画参数描述符 的绑定表） | 推测 | 6 | PSMC-T1：Forest 槽是否真被消费：复制 everything.ndfbin 为测试副本（不改原件），只把 #18520.ColorStart 与 #18520.ColorEnd 从 (0,0,0 |
| 327 | `TPathAndArrowSizeMultiplierHelper` | 路径与箭头尺寸倍率辅助 | 确定 | 6 | T-SIZE-01：备份 NDF；clone #18551→g_size（保持 LineSizeMultiplierParam 原值），clone #18559→g_hv；g_size.HelperVisibi |
| 328 | `TPathDrawingManager` | 路径绘制管理器（PathDrawerBank 命名绘图模板注册表） | 确定 | 7 | T-PDM-01：实验版 everything：只改 #115032.PathDrawerBank 的唯一 key：'direct_path_order' → 'direct_path_order_x'（va |
| 329 | `TPathGroupManager` | 路径组管理器（全局路径分组根：PathDrawingManager + HelperVisibility + 两个屏幕空间拆分阈值） | 推测 | 6 | T-PGM-01：实验版 everything：原版在不改任何东西时先建立稳定对比基线（多选单位/单个单位下移动与攻击命令、或任何能看到路径/箭头组的场景，固定镜头与时间）。随后只把 #115102.Dist |
| 330 | `TPathStateDescriptorStraight` | 直线路径状态描述符（GradientLength） | 确定 | 5 | T-PSS-01：实验版 NDF：clone #115045→pss_a（复制原值 1000.0），只改 pss_a.GradientLength（Float32）并只把 #115039.PathStateD |
| 331 | `TPointCloudProviderOperatorDesc` | 点云提供者算子表（ShadowPointCloudProvider / 阴影点云） | 确定 | 6 | PCP-T1：基线自然对照（不改 NDF）：遭遇战/观战观察 Unit_2S15_Norov #18637（模板 #47379，有 #59085 且有 ['fx_Amphibious_Splash']）、 |
| 332 | `TScriptZoneManagerDescriptor` | 脚本区域管理器描述符（TWorldInterface / ScriptZoneManagerProxy） | 推测 | 6 | T-SZM-01：激活条件：在调试器对 0xbe4cb0、0xd0b590（CreateManager）、0xd0cf70（manager 槽 12）下断点，分别进入标准遭遇战（指挥/部署）、单人战役任务、教 |
| 333 | `TSelectionDisplayOrderWargame` | 选择显示顺序（Wargame）· NATO 兵种图标全局排序表 | 推测 | 6 | T-SDO-01：换位探针：备份 everything.ndfbin 的副本；只改 #115154.NATOIconOrder，交换 0 基下标 2 的 NATO_Command_Armored（STRG 2 |
| 334 | `TSequenceCondition_CmdInDeck` | 序列条件·命令在牌组中 | 推测 | 6 | CMD-T1-deck-presence：牌组是否含指挥单位（CV）对触发的影响。基线用 119946 `Strategie_IA_Attaque_2KW`（FirstGenerator 120103；120104 Phase(2) |
| 335 | `TSequenceCondition_Or` | 序列条件·或（AI 通用策略转移的 OR 复合条件） | 推测 | 6 | OR-T1-union-vs-intersection：布尔语义：克隆 #119950（strategy + 10 transitions + 全部条件节点），用同一替换 V 覆盖克隆里所有指向 #120516 的引用（#120269.Condi |
| 336 | `TShowRoomDeckRuleManager` | 展示厅牌组规则管理器（玩家组牌全局规则单例：默认预算 / 卡位 / 卡费 + 5 张奖励映射 + 合法性白名单总表） | 确定 | 9 | SRM-01-defaults-activation-and-slot：A 原版读回：DefaultActivationPoints=45、DefaultSlotMatrix 全 5、DefaultCostMatrix 每条 9 项。B 改 #121517.De |
| 337 | `TShowRoomDeckSerializer` | 展示厅牌组序列化器（组牌码槽位表 + 单位编号池） | 确定 | 10 | SRS-01-code-slot-roundtrip：验证 5 组词表就是牌组码槽位。用只读解码器/游戏：正常组牌器新建 A BLUFOR 国家牌组(US, 无特化, Era All)；B CMW 联盟牌组；C 1985 限制牌组；D 1980 |
| 338 | `TShowRoomNdfDeckManager` | 展示厅 NDF 牌组管理器 | 确定 | 5 | MGR-01-consumer-and-starter-list：验证谁读 DecksByNation。A 原样：打开 Deck 菜单，记录 6 个名字是否出现在 Starter Decks 筛选/列表、是否白名/只读（不可删、可 Copy），并记录数量（ |
| 339 | `TSoundAndMusicSwitchDescriptor` | 声音与音乐切换描述符 | 确定 | 6 | TSM-T1-trigg-enabled-off：实验副本 everything.ndfbin：只把 #18514.TriggMusicDynamicEventEnabled 从 1（解压偏移 1,250,853）改为 0；在相同地图/模式 |
| 340 | `TSoundManager` | 声音管理器（HUD 警报事件键 → THudSoundDescriptor 查找表） | 确定 | 10 | SNDMGR-T1：克隆 NDF，把 #18436.SoundDescriptors{akcnow_zone_lost} 的 value 从 #18440 改为 #18443（fumigene 的 THudSo |
| 341 | `TStrategicActionConstantsDescriptor` | 战略行动常量描述符（Army General / 动态战役战略层全局动作常量） | 推测 | 8 | SAC-T1-duration-airraid：一次性副本中把 #23.BombardementAerien 24.0→2.0（其余不动）。在 Army General 任一有 Otan 的战役里对含敌方战斗群的格子发动一次空袭，记录其基 |
| 342 | `TStrategicAllianceDescriptionModuleDescriptor` | 战略联盟描述模块描述符（Army General 战略联盟层的 AllianceDescription 控制器模块） | 推测 | 7 | SAD-T1：删槽/必需性：一次性副本中删除 TModularUnitDescriptor #114263 的 Modules[0]（键 'StrategicAllianceDescription'→#1 |
| 343 | `TStrategicMapAutoResolveCalculatorDescriptor` | 战略地图自动解析计算器描述符 | 确定 | 8 | TSARC-T01：基线与调用身份：在 Army General 选一场可自动结算的战斗前，用调试器在 #113 单例的 7 个 TFunctionCall 求值处（或 #147 TotalEvaluator  |
| 344 | `TStrategicMapZoneManagerDescriptor_MW` | 战略地图区域管理器描述符·MW（Army General 动态战役 · Campagne Dynamique） | 推测 | 8 | T-MWZM-01：激活条件：调试器断 0xbe4b10 / 0xd65720 / 0xb727a0 / 0xd6a460；分别进入 Army General 动态战役、标准遭遇战（部署/指挥）、教程；记录是否 |
| 345 | `TTacticalMapScreenShotGenerationHelper` | 战术地图截图生成辅助（TSingleton 全局单例） | 推测 | 7 | TMSH-T01：触发/基线：在测试副本上按 TKeySceneScreenShoot 的 SNAPSHOT（#3）+ Shift+SNAPSHOT（#2），或进入任一 campdyn 战役触发地图截图/缩略 |
| 346 | `TTargetManagerModuleDescriptor` | 目标管理器模块描述符 | 推测 | 6 | TM-T1-remove-company-slot：克隆 T-34 单位→公司链（使公司 #53657 的 8 槽和 selector 可改，但共享 #81172/#58981/#81171/#47303 不动）：A 原样；B 只从克隆公司的 |
| 347 | `TTeamDeckModuleDescriptor` | 队伍牌组模块描述符（经典 Wargame 队伍 TeamDeckModule · controller-only） | 推测 | 7 | TTD-T1：删槽试验（经典）：一次性副本只删 #114244.Modules[2] 这一条 {TeamDeckModule→#114249}，其余 7 槽及所有其它对象不动；保留原版对照。启动经典 Wa |
| 348 | `TTeamStrategicActionModuleDescriptor` | 队伍战略动作模块描述符 | 推测 | 9 | TTSA-01-controller-unknown：一次性副本：用 core/ndf_build.add_string 新增 'NoSuchTeamStrategicActionController'，把 #114270.Controller |
| 349 | `TTextFormatScript` | 文本格式脚本（#哈希标签命令字典） | 确定 | 7 | T-TFS-01：验证 Commands 的 key 解析与克隆链：测试副本 clone #18608→g_tfs；clone #18615→g_icon、clone #18622→g_tex 并把 File |
| 350 | `TTypeListForPlane` | 飞机类型列表（固定翼四类角色短名词表：AirSup / MultFigh / GAA / SEAD） | 推测 | 5 | TLFP-T1-same-length-rename：备份 everything.ndfbin；只把 #115155 的四个 WideString 原地改成等长、唯一的新串：AirSup→QirSup（6 字符）、MultFigh→QultFi |
| 351 | `TUICadreDrawer` | UI 框（cadre / cartouche）绘制器 | 确定 | 4 | T-UICADRE-01：备份 everything.ndfbin。只把 #113605.CartoucheMaterial 的 raw u32 import slot 203 改成 everything 内另一个真 |
| 352 | `TUITacticalShootingCursorResource` | UI 战术射击光标资源（瞄准准星总资源） | 确定 | 8 | T-SHOOTINGCURSOR-01：解码 6 个 CursorColor_*。备份后 clone #115040→B、clone #115047→C；把 C 的 6 个颜色改成互不相同显眼色：Default=(255,0,0, |
| 353 | `TUITacticalShootingLoSResource` | UI 战术射击视野（LoS）资源 | 确定 | 6 | T-LOS-01：五状态颜色映射 + 通道序。备份；clone #115040→B、clone #113876→C。把 C 的五色改成五个互异的不透明色（BGRA 写法：Blocked=(0,0,255,25 |
| 354 | `TUIWargame2TacticalShootingFeedbacksResource` | UI战争游戏2战术射击反馈资源（战术准星/LoS 总资源） | 推测 | 3 | T-W2TSF-01：解耦选择侧与生产侧（共享证明 + 可拆性）。备份 everything.ndfbin；clone #115040→B、clone #115047→C；把 C 的六个 CursorColor_ |
| 355 | `TUIWargameDeckConstraintManager` | UI 战争游戏牌组约束管理器（组牌约束四轴的奖励/限制文案与图标资源单例） | 确定 | 6 | UDC-01-locate-display-and-axis-mapping：先备份。把 `pc/localisation/us/localisation/interface_outgame.dic` 的 4 个 MalusToken 文本分别改成唯一标记（如 UDC |
| 356 | `TUnitIdleManagerArtillerieAutoMoteurDescriptor` | 单位待机管理器炮兵自动引擎描述符（自行火炮/间瞄炮兵待机） | 确定 | 8 | AR-T1 (P0) idle-no-random-scan-and-yaw-hold：基线 #59014 的空闲姿态：选 2S19 Msta-S / M109A6（主塔 BasePitch=10°）和一辆 2 塔车；进入无敌人、无攻击指令、静止的待机 ≥60 s；录屏/定时截 |
| 357 | `TUnitIdleManagerDCADescriptor` | 单位待机管理器·防空描述符（DCA 防空炮塔待机扫视） | 确定 | 9 | DCA-T1 (P0) default-pitch-sweep：用原始 Unit_FlakPz_Shilka #19043（sel #23524 → WM #36914 → turret #49361 → #59048；该塔 BasePitch=10°、 |
| 358 | `TUnitLevelBuildViewDescriptor` | 单位关卡建造视图描述符 | 确定 | 10 | T-ULBVD-01：克隆基线：%TEMP% 副本工程 import-unit Building_FOB_ANZ 后 clone tunitlevelbuildviewdescriptor_94082→v'（18 |
| 359 | `TUniteDescriptorBarycentre` | 重心单位描述符（UnitBarycentre 专用 / 脚本重心实体） | 确定 | 6 | TUDB-T1：名字→查找依赖：在副本把 #114238._ShortDatabaseName 改为 'Descriptor_Unit_UnitBarycentre_Test'（ClassNameForDe |
| 360 | `TUniteDescriptorConstantes` | 单位描述符常量 | 推测 | 8 | UC-T1-team-entry-clone-swap：备份 everything.ndfbin。隔离副本：clone #114244 得 X（保留原模块指针），删掉或改坏 X 的一个可观察槽（例如 Modules[7] LinkAlliance |
| 361 | `TVisibilityRangeContainer` | 可见性范围容器 | 推测 | 6 | VRC-T1：备份 everything.ndfbin；只改 #115031.ItemList 的 raw import slot（保持 09 00 00 00 aa aa aa aa 结构）：A 组把  |
| 362 | `TVisionCircle3Renderer` | 视野圆 3D 渲染器（VisionCircle3 圆环渲染后端） | 确定 | 5 | T-VC3-01-min-radius：备份 everything.ndfbin。clone #18552→g_vc（6 字段原值复制）。先把 #18539.VisionCircleRenderer 临时指向 g_vc、g_vc. |
| 363 | `TWargameDecks` | 战争游戏牌组 | 确定 | 8 | WGD-T1：回退默认牌组（按阵营）：备份 everything；把 DefaultDeckByNation[1] 从 #121467 改指到一个可识别的新/克隆 TWargameNationDeck（例 |
| 364 | `TWargameEventInfoManagerDescriptor` | 战争游戏事件信息管理器描述符（经典队伍 EventInfoManager 模块） | 确定 | 11 | WEIM-T1：HudSoundManager 消费验证（模块路径）：一次性副本克隆 TSoundManager #18436 及闭包（9 个 THudSoundDescriptor、5 个 TSoundD |
| 365 | `TWargameGamePhaseDescriptor` | 经典 Wargame 指挥（战斗）阶段描述符（WargameCommandPhase） | 推测 | 6 | TGWGP-01-baseline-classic：不改 NDF，开一场经典 Wargame 普通遭遇战（非 Army General）。部署完成后观察是否进入指挥阶段：指挥区叠层、CommandPoint 计时标签、增援/走廊路径箭头等出现 |
| 366 | `TWargameIALogicAccesser` | 战争游戏 AI 逻辑访问器（InGame / Strategic / ShowRoom 三模式 LogicIATo3D 入口） | 推测 | 5 | IALA-T1-mode-selection-trace：不改 NDF，只读调试/日志：在 0x1315750（选择函数）、0x1315220（TCurrentGameplayLogicIATo3DManager ctor）、0x1333CA0 / |
| 367 | `TWargameInGameLogicIATo3D` | 战争游戏·局内逻辑 AI→3D（Wargame 局内 IA→3D 逻辑根；唯一字段是 UI 层 LogicManagerHandler 的 import 引用） | 推测 | 7 | TIGLIA-T1-slot299-to-300：备份 everything + logicmanagers；把 #115157 的 import slot 0x1095E97 从 299 改为 300（$/UI/LogicManagers |
| 368 | `TWargameResourcesAccesser` | 战争游戏资源访问器（经典 Wargame 指挥点资源编号单例） | 推测 | 9 | WRA-T1-runtime-zero-read：只读调试（不改文件）：启动经典 Wargame 遭遇战（如 Fulda Gap），断在 0xBD10C1 的 mov eax,[0x0204BC78] 与 0xBD10C6 的 push [ |
| 369 | `TWargameShowRoomLogicIATo3D` | 战争游戏·展示厅逻辑 AI→3D（Wargame ShowRoom＝军械库/组牌界面的 IA→3D 逻辑根；唯一字段是 UI 层 ShowRoomLogicManagerHandler 的类型化 import 引用） | 推测 | 8 | SRLIA-T1-mode-selector-trace：不改 NDF、只读调试：在 0x1315750（选择函数）、0x131584D（fallback push ShowRoom 字段）、0x1315220（TCurrentGameplayLo |
| 370 | `TWargameStrategicLogicIATo3D` | 战争游戏·战略逻辑 AI→3D（Wargame 战略模式 IA→3D 逻辑根 → UI LogicManagerHandler） | 推测 | 6 | SGLIA-T1-breakpoints-strategic-read-sites：只读调试（不改 NDF）：在 [0x204BA1C]+0x20 的 4 个消费点设断点——0xC1203C（TQuitCampaignAndLaunchOutGame 槽 14）、0xC13 |
| 371 | `TWargameTacticalBattleTeamDescriptionModuleDescriptor` | 战争游戏战术战斗队伍描述模块描述符（经典 Wargame 队伍 TeamDescription） | 推测 | 7 | WTTD-T1：删模块/必需性：一次性副本中把 TModularUnitDescriptor #114244 的 Modules[6]（键 'TeamDescription'→#114253）删掉，其余 7 |
| 372 | `TWargameTeamProductionModuleDescriptor` | 战争游戏队伍生产模块描述符（经典 Wargame 队伍 TeamProductionModule · controller-only） | 推测 | 8 | TTP-T1：删槽试验（经典）：一次性副本只删 #114244.Modules[3] 这一条 {TeamProductionModule→#114250}，其余 7 槽及所有其它对象不动，保留原版对照。启 |
| 373 | `TWorldConstantes` | 世界常量 | 确定 | 7 | T-WC-01：GfxText* 四个入口是否都由字段指针驱动（静态只见 Adjusted 被直读）：备份 everything.ndfbin；只在 #115029 上交换 GfxTextCritic 与  |
| 374 | `TWorldInterface` | 世界界面（全局 UI / 世界服务聚合根） | 确定 | 8 | T-WI-01：副本：clone #115038 TGfxDescriptorTexte（保留 9 字段），改 Color=(255,0,0,255)/FontSize=24，把 #115030.GfxAf |
| 375 | `TWreckageAndLodSelector` | 残骸与LOD选择器 | 确定 | 14 | TWR-T01：存活三档：clone #58999 得 S；clone T-34 主模板链（T：template #53658 + 6 descriptors + 3 meshes，保留三个不同 FileN |

## 相关文件

- `docs/modules/DEEP_FINAL_REPORT.md` — 本轮总报告
- `docs/modules/DEEP_ERRATA.md` — 全局勘误（E-001 / E-001b…f / E-002 / E-003 / E-004）
- `docs/modules/DEEP_COVERAGE.md` — 状态/覆盖表（由 deep_state render 生成）
- `data/modules/deep_state.json` — 375 类状态（全部 needs_user）
- `docs/modules/DEEP_QA.md` — 早期静态 QA 记录（batch1–40）
