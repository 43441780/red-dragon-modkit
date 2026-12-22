# 模块覆盖清单（自动进度）

> 由 `core\module_state.py` 生成；状态存 `data\modules\state.json`。
> 状态：`pending` 未审 / `static_ok` 静态已解 / `needs_test` 待测试 / `tested` 已实测 / `needs_user` 留给用户 / `skipped`。

**进度 84 / 84** —— · wait 0 · OK static 66 · ? test 0 · ✓ tested 1 · → user 17 · – skip 0

## 01-weapons.md

| 类 | 中文名 | 状态 | 备注 |
|---|---|---|---|
| `TWeaponManagerModuleDescriptor` | 武器管理器模块描述符 | OK static | 静态确定：一个单位全部炮塔与 29 格备弹池的总入口（01-weapons.md 总览置信度=确定） |
| `TTurretTwoAxisDescriptor` | 炮塔Two轴描述符 | OK static | 静态确定：可水平/俯仰转动的炮塔：射界、转速、Tag、挂载列表（01-weapons.md 总览置信度=确定） |
| `TTurretUnitDescriptor` | 炮塔单位描述符 | OK static | 静态确定：没有转速字段的炮座/发射架（航空炮、导弹架等）（01-weapons.md 总览置信度=确定） |
| `TTurretInfanterieDescriptor` | 炮塔步兵描述符 | OK static | 静态确定：步兵班的武器组容器；无 Tag、无角度、无转速（01-weapons.md 总览置信度=确定） |
| `TMountedWeaponDescriptor` | 挂载武器描述符 | OK static | 静态确定：一条“挂载”：弹药引用 + 特效标签 + 备弹池/连发开关（01-weapons.md 总览置信度=确定） |
| `TAmmunition` | 弹药 | OK static | 静态确定：武器数值本体：伤害、射程、射速、弹种、命中规则引用（01-weapons.md 总览置信度=确定） |
| `TModernWarfareHitRollRule` | 现代战争·命中判定规则 | OK static | 静态确定：四个概率组成的规则，被 2092 个弹药共享引用（01-weapons.md 总览置信度=确定） |
| `TMissileCarriageModuleDescriptor` | 导弹挂载模块描述符 | OK static | 静态确定：模型可见导弹/挂架显示模块，不是武器数值入口（01-weapons.md 总览置信度=确定） |
| `TMissileCarriageWeaponInfo` | 导弹挂载武器信息 | ✓ tested | EXP-02：A-10 #77150.Count 6→5 → 兵工廠模型机翼下白导弹簇 6→5（面板 Maverick x6 是弹药数不变）；=2 时读 A-10 预览崩溃×2。→ Count=可见导弹枚举数，不影响备弹。 |

## 02-defense.md

| 类 | 中文名 | 状态 | 备注 |
|---|---|---|---|
| `TModernWarfareDamageModuleDescriptor` | 现代战争伤害模块描述符 | OK static | 静态确定：耐久/HUD 血量 + 自动朝向；`CommonDamageDescriptor` 的宿主（02-defense.md 总览置信度=确定） |
| `TModernWarfareCommonDamageDescriptor` | 现代战争Common伤害描述符 | OK static | 静态确定：护甲组、掉血/压制档位、眩晕与士气规则的公共容器（02-defense.md 总览置信度=确定） |
| `TBlindageProperties` | 装甲属性 | OK static | 静态确定：前/侧/后/顶 4 个 `TArmorDescriptor` 的引用组合（02-defense.md 总览置信度=确定） |
| `TArmorDescriptor` | 装甲描述符 | OK static | 静态确定：`Name` + `BaseBlindage`；卡面装甲 = max(0, 值−4)（02-defense.md 总览置信度=确定） |
| `TPhysicalDamagesEffects` | 物理伤害效果 | OK static | 静态确定：掉血 3 档对应的速度/转向/射速倍率（全库共用一套）（02-defense.md 总览置信度=确定） |
| `TSuppressDamagesEffects` | 压制伤害效果 | OK static | 静态确定：压制 4 档对应的散布/射速/速度/命中惩罚（02-defense.md 总览置信度=确定） |
| `TCriticalEffectModuleDescriptor` | 致命效果模块描述符 | OK static | 静态确定：按 9 种车型共用的受击致命效果表（前/侧/后/地形）（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_ReduceSpeed` | 致命效果·降低速度 | OK static | 静态确定：速度 × `Multiplier`；缺 `Multiplier` 的 9 个≈0（停车）（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_LoseFuel` | 致命效果·失去燃料 | OK static | 静态确定：`LossRatio` 损失比例；带 `TimeOut` 为泄漏速率，无则瞬间见底（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_DisableShoot` | 致命效果·禁用射击 | OK static | 静态确定：限时禁止开火（武器卡壳/失火/炮手伤亡…）（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_DisableShootInMotion` | 致命效果·禁止行进间射击 | → user | 已知：Token=Stabilization malfunctioning/TimeOut/Roll/3实例；未决：是不能开火还是仅移动命中下降。需战斗里正面暴击后对比停车/行进开火（克隆CE #34437+#47345，Roll→1:10，TimeOut 120→20）。 |
| `TCriticalEffect_AddDamages` | 致命效果·添加伤害 | OK static | 静态确定：临界命中时立即追加固定伤害（可自毁）（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_ReduceRotation` | 致命效果·降低旋转 | → user | 已知：3实例均在 Chenilles EffectsOnSides，Multiplier .5 TimeOut 60；未决：作用于车体转向还是炮塔转速。需战斗里侧面暴击后量两者（D19）。 |
| `TCriticalEffect_RemoveAmmo` | 致命效果·移除弹药 | OK static | 静态确定：立即按 `LossRatio` 清空备弹（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_LimitVision` | 致命效果·限制视野 | OK static | 静态确定：视距上限压到 `MaxRange`（恒 6000.0）（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_LimitPrecision` | 致命效果·限制精度 | OK static | 静态确定：精度限制 `Limitation`（0.05/0.15），可选限制机枪（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_ReduceIdentification` | 致命效果·降低识别 | OK static | 静态确定：限时干扰观瞄/雷达的识别（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_IncreaseFuelConsumption` | 致命效果·提高燃料消耗 | OK static | 静态确定：地形触发，油耗 × `Multiplier`（2.0）（02-defense.md 总览置信度=确定） |
| `TCriticalEffect_Disrupt` | 致命效果·扰乱 | → user | 不确定：唯一实例在直升机尾桨(#43694/#55614, Token Tail rotor damage, Roll 7:9, TimeOut 10s, 无数值)；未决：失控/无法开火/坠机？需后向来袭打到暴击看10秒（D25）。 |
| `TCriticalEffect_ReduceHelicoManiability` | 致命效果·降低直升机操控性 | OK static | 静态确定：直升机操控 × `Multiplier`（0.25，总距故障）（02-defense.md 总览置信度=确定） |
| `TInflammableModuleDescriptor` | Inflammable模块描述符 | → user | 已知：只有一个 ControllerName，1个对象/共享selector #20863，2204单位全挂；未决：是否只是'可着火'开关、与 FireTriggeringProbability 关系。需克隆T-34删槽后用燃烧弹对比（D27）。 |
| `TModernWarfareTestMoralRollRule` | 现代战争·士气判定规则 | OK static | 静态确定：伤害/连败/空武器扣概率、友军加成的士气判定规则（02-defense.md 总览置信度=确定） |

## 03-visual.md

| 类 | 中文名 | 状态 | 备注 |
|---|---|---|---|
| `TApparenceModelModuleDescriptor` | 外观模型模块描述符 | OK static | 静态确定：单位外观总入口：ControllerName + Depiction（03-visual.md 总览置信度=确定） |
| `THeliApparenceModuleDescriptor` | Heli外观模块描述符 | → user | 已知：单实例 #30805、仅 ControllerName，262架直升机共用，它们也都有 ApparenceModel；未决：实际作用。需克隆直升机删/改名该槽看旋翼/起落架/专属表现。 |
| `TTimelyReceiverFactoryCarrier` | TimelyReceiver工厂/页签载体 | OK static | 静态确定：只装一个 `DepictionTemplate` 引用（03-visual.md 总览置信度=确定） |
| `TDepictionTemplate` | 外观Template | OK static | 静态确定：LOD 列表 + Selector + Operators + Actions 的外观总表（03-visual.md 总览置信度=确定） |
| `TDepictionDescriptor` | 外观描述符 | OK static | 静态确定：SelectorId → 一个网格资源（03-visual.md 总览置信度=确定） |
| `TResourceMultiMaterialMesh` | 资源多材质网格 | OK static | 静态确定：FileName（`.ase2ndfbin`）+ UsefulnessMask（03-visual.md 总览置信度=确定） |
| `TUIResourceTexture` | UI资源贴图 | OK static | 静态确定：单位卡图/武器图标等 2D 贴图路径（03-visual.md 总览置信度=确定） |
| `THaloModuleDescriptor` | 光环模块描述符 | OK static | 静态确定：选中/高亮/补给光环；实际靠 TCosmeticHaloDesc 绘制（03-visual.md 总览置信度=确定） |
| `TCompositeHappening` | Composite动作事件 | OK static | 静态确定：1–2 个子 happening 的包（多为 效果+声音）（03-visual.md 总览置信度=确定） |
| `TSequencingActionHappening` | Sequencing动作动作事件 | OK static | 静态确定：只包 1 个 ActionDescriptor（03-visual.md 总览置信度=确定） |
| `TActionCall` | 动作调用 | OK static | 静态确定：Action TRAN + NamedParams 的一次调用（03-visual.md 总览置信度=确定） |
| `TActionDescriptorLaunchEffetOnSousMobile` | 动作描述符发射效果在…上SousMobile | → user | 结构已明（SousMobile挂点+EffetToLaunch+MaxDuration）；未决：SousMobile 是否字面即模型挂点名。需改 SousMobile→FX_Stress_01 或 MaxDuration 3→0.2，看开火点/特效时长。 |
| `TPinnableValue` | 可固定值（pin 值） | OK static | 静态确定：名字+类型+初值，被引用 5,624 次（03-visual.md 总览置信度=确定） |
| `TConstantFloat` | 浮点常量 | OK static | 静态确定：包一个 Float32 的常量对象（03-visual.md 总览置信度=确定） |
| `TSoundHappening` | 声音动作事件 | OK static | 静态确定：SoundDesc/SoundDescLR(List) 声音事件（03-visual.md 总览置信度=确定） |

## 04-move-sense.md

| 类 | 中文名 | 状态 | 备注 |
|---|---|---|---|
| `TMouvementHandlerLandVehicleDescriptor` | 移动处理器陆地车辆描述符 | OK static | 静态确定：陆/步/舰的速度、加减速、转向、公路加成（1,663 单位）（04-move-sense.md 总览置信度=确定） |
| `TMouvementHandlerHelicopterDescriptor` | 移动处理器Helicopter描述符 | OK static | 静态确定：直升机速度、爬升、机动、质量（262 单位）（04-move-sense.md 总览置信度=确定） |
| `TMouvementHandlerAirplaneDescriptor` | 移动处理器飞机描述符 | OK static | 静态确定：固定翼速度、高度、起落架、物理配置引用（1:1）（04-move-sense.md 总览置信度=确定） |
| `TMouvementHandler_GuidedMissileDescriptor` | 移动处理器·制导导弹描述符 | OK static | 静态确定：360 个 `Missile_*` 的飞行速度、转向、失控扰动（04-move-sense.md 总览置信度=确定） |
| `TFuelModuleDescriptor` | 燃料模块描述符 | OK static | 静态确定：油量容量与满油可移动时长（1,730 单位）（04-move-sense.md 总览置信度=确定） |
| `TScannerConfigurationDescriptor` | 扫描器配置描述符 | OK static | 静态确定：四通道视野/探测距离与光学强度（2,229 单位）（04-move-sense.md 总览置信度=确定） |
| `TModernWarfareScannerModuleDescriptor` | 现代战争扫描器模块描述符 | OK static | 静态确定：只存一个 `VisibilityRollRule` 引用，是观瞄→识别判定的桥（04-move-sense.md 总览置信度=确定） |
| `TModernWarfareVisibilityRollRule` | 现代战争·可见性判定规则 | OK static | 静态确定：识别基础概率 + 重试间隔 + 两个共享描述符引用（04-move-sense.md 总览置信度=确定） |
| `TModernWarfareVisibilityRollRuleDescriptor` | 现代战争·可见性判定规则描述符 | → user | #59026 全局唯一、12个 Float32 识别修正量（距离带/时间/移动/重复）；未决：Time1..3确切公式。需克隆 rule+descriptor：ShortDistanceModifier 1.0→0.0 或 MovingTargetModifier .05→.5，在实战比识别耗时。 |
| `TModernWarfareDistanceMultiplierRollRuleDescriptor` | 现代战争·距离倍率判定规则描述符 | → user | #59027 全局唯一、6个'距离→概率倍率'参数（近4×远1×、指数3）；未决：确切公式。需克隆：MultiplierAtMinRange 4→1 或 ProbabilityExponent 3→1，实战三距离比识别耗时。 |
| `TVisibilityModuleDescriptor` | 可见性模块描述符 | OK static | 静态确定：单个 `UnitStealthBonus` 隐蔽倍率（2,229 单位）（04-move-sense.md 总览置信度=确定） |
| `TModernWarfareExperienceModuleDescriptor` | 现代战争经验模块描述符 | OK static | 静态确定：`CanWinExperience`、被动经验速率、击杀加成（2,587 单位）（04-move-sense.md 总览置信度=确定） |
| `TAirplanePhysicsConfiguration` | 飞机物理配置 | OK static | 静态确定：每架固定翼一份的气动几何、舵面、发动机参数（279 个在用）（04-move-sense.md 总览置信度=确定） |

## 05-identity-logic.md

| 类 | 中文名 | 状态 | 备注 |
|---|---|---|---|
| `TTypeUnitModuleDescriptor` | 类型单位模块描述符 | OK static | 静态确定：身份副本 + 4 轴牌组筛选 + 职能 / 名称 token；每个地面单位有主、瘦身两份（05-identity-logic.md 总览置信度=确定） |
| `TCompanyUnitModuleDescriptor` | 连队单位模块描述符 | OK static | 静态确定：指向唯一 `Company_*` 实体的入口；2,227 个单位各有 1 个，公司互不共享（05-identity-logic.md 总览置信度=确定） |
| `TFlagsModuleDescriptor` | Flags模块描述符 | → user | 已知：20套 InitialFlagSet 小整数模板，12套供2204地面单位；T-34 #20917 同套626单位、base 8个[24,43,10,22,41,50,53,57]；未决：各位含义。需克隆 #20917 删57/55或加109，看反舰弹拦截资格/目标分类（E1/E2）。 |
| `TLinkTeamModuleDescriptor` | 链接队伍模块描述符 | → user | 已知：3实例各仅 ControllerName（LinkTeam/FireLinkTeam/SmokeLinkTeam），2204地面单位用 LinkTeam控制器；未决：行为。需克隆T-34改 ControllerName→FireLinkTeamController 或删槽，看齐射/编组。 |
| `TPositionModuleDescriptor` | 位置模块描述符 | OK static | 静态确定：占地半径、相对扫描位置、geo 注册、相机跟随、飞行高度（05-identity-logic.md 总览置信度=确定） |
| `TTargetCoordinatorModuleDescriptor` | 目标Coordinator模块描述符 | → user | 已知：全库唯一 #34412、仅 ControllerName，2204地面+23 FOB 全都有；未决：实际职责。需从克隆T-34删掉该槽进战斗看目标选择是否失效/崩溃（全部单位都有暗示核心）。 |
| `TSelectionModuleDescriptor` | 选择模块描述符 | → user | 已知：唯一 #34432，IsSelectable=True、IsHighlightable=True，被共享selector #20882 用于4454条槽；未决：两bool是否控制点选/悬停高亮。需克隆T-34+#20882+#34432，设 IsHighlightable=False→悬停框消失？IsSelect |
| `TDebugModuleDescriptor` | 调试模块描述符 | → user | 已知：唯一 #20881，Modules=[Damage,Position,Scanner,Visibility] 槽名清单，2204地面+23 FOB直挂；未决：是否只影响调试显示。需克隆改 Modules 或删槽进战斗看调试信息。 |
| `TIAStratModuleDescriptor` | AI战略模块描述符 | → user | 已知：78实例1:1 selector，T-34 #21184→#34723(InitStage2,ComportementIAStrat/TypeForPoolSelection封闭枚举,Fuite_IAStrat=-26)；未决：具体AI行为/阈值。需克隆 #21184+#34723 改 ComportementI |
| `TStateEngineModuleDescriptor` | 状态Engine模块描述符 | OK static | 静态确定：`InitialStateId` + 更新模式；地面 / 飞机 / 公司 / 组 5 选 1（05-identity-logic.md 总览置信度=确定） |
| `TModuleSelector` | 模块选择器 | OK static | 静态确定：条件包装器：`ControllerName` + `Selection` + `Default`；33 种控制器（05-identity-logic.md 总览置信度=确定） |
| `TModuleSelectorFilter` | 模块选择器Filter | OK static | 静态确定：`Condition` + 可选 `Descriptor`；条件几乎全是 `ParamId=11` 的 1/2（05-identity-logic.md 总览置信度=确定） |
| `TModernWarfareOrderableModuleDescriptor` | 现代战争可命令模块描述符 | OK static | 静态确定：28 个 bool 决定公司可用命令；挂公司，**不在** T-34 的 25 条里（05-identity-logic.md 总览置信度=确定） |
| `TTypeUnitTag` | 类型单位标签 | OK static | 静态复核：11 个实例，全库 ObjectReference 0 入边/0 出边（子Agent 字节扫描 0 命中），不在单位/公司的模块表 → 遗留标签表，不可从 NDF 拼装锚定。 |

## 06-misc.md

| 类 | 中文名 | 状态 | 备注 |
|---|---|---|---|
| `TTransportableModuleDescriptor` | Transportable模块描述符 | OK static | 静态确定：被运载方的兼容类别、部署时可选的运输载具、乘员受击比例（06-misc.md 总览置信度=确定） |
| `TTransporterModuleDescriptor` | 运输方模块描述符 | OK static | 静态确定：运输载具能装哪一类（步兵运输 / 登陆艇）及落客伤害加成（06-misc.md 总览置信度=确定） |
| `TGhostManagerDescriptor` | 幽灵管理器描述符 | → user | 不确定：唯一 #47334、只有 ControllerName+_ShortDatabaseName；仅被 ParamId11==2 的条件filter选中；未决：ghost manager 具体做什么（未侦察占位？军械库预览？）。需克隆 #34428 条件值2→1 与 Cadavre 同时命中看表现（E5/E6）。 |
| `TModernWarfareCadavreModuleDescriptor` | 现代战争Cadavre模块描述符 | OK static | 静态确定：死亡后的残骸/尸体：寿命、淡出、爆炸、FX、继承模块（06-misc.md 总览置信度=确定） |
| `TCommandManagerModuleDescriptor` | 指挥管理器模块描述符 | OK static | 静态确定：与 163 个 `Company_*` 的 `IsCommandementUnit` 一一配对的指挥单位模块（06-misc.md 总览置信度=确定） |
| `TGroupeCombatModuleDescriptor` | 组Combat模块描述符 | OK static | 静态确定：步兵班的行为、载体外观、武器模型与四个模块槽的汇合点（06-misc.md 总览置信度=确定） |
| `TFlareModuleDescriptor_MW` | 照明弹模块描述符·MW | OK static | 静态确定：自动热焰弹的激活距离、间隔、扫掠参数（机载、舰载两套）（06-misc.md 总览置信度=确定） |
| `TAttacheAeroportModuleDescriptor` | AttacheAeroport模块描述符 | OK static | 静态确定：固定翼归场的纯控制器占位模块，无参可调（06-misc.md 总览置信度=确定） |
| `TModuleModernWarfareSupplyDescriptor` | 模块现代战争补给描述符 | OK static | 静态确定：补给车/补给机/补给舰/FOB 的容量、优先级与部署时长（06-misc.md 总览置信度=确定） |
| `TCapturableModuleDescriptor` | Capturable模块描述符 | → user | 已知：#34816 RadiusCapture=52000(≈700m)，selector覆盖92个单位与Supply同一集合(69补给车+23 FOB)；未决：占领语义与半径。需克隆改半径 52000→13000(≈175m)派步兵靠近看提示；或删槽看是否无法占领（E20/E21）。 |
| `TTurretSkeletonModuleDescriptor` | 炮塔骨架模块描述符 | → user | 已知：130实例直挂130单位、结构极短(MeshDescriptor等，mesh与主模型同名)；未决：驱动什么。需克隆如 Unit_2K12_Kub 删槽→看发射架是否不转/不抬；或换 MeshDescriptor 看错位（E22/E23）。 |

## 最近记录

- 2026-12-21 02:45 — 初筛完成：65 static_ok（置信度=确定），19 needs_test（推测/不确定/混合）。
- 2026-12-21 02:41 — EXP-01 写回链路实测通过：Unit_T34_85M.ProductionYear 1969→1986，兵工廠卡面显示1986；已还原。初筛：65 static_ok / 19 needs_test。见 docs/modules/EXPERIMENT_LOG.md
- 2026-12-21 02:50 — 第2轮：EXP-02 成功（TMissileCarriageWeaponInfo.Count 6→5 模型少一枚→tested；Count=2会崩）；TTypeUnitTag→static_ok（0引用）；其余17 needs_user→NEEDS_USER.md。84/84终态。
