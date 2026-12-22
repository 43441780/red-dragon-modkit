# 全量 375 类 · 深度分析进度（DEEP_COVERAGE）

> `core\deep_state.py` 生成；状态在 `data\modules\deep_state.json`。
> 状态：pending / researching / dossier_ok(待验收) / needs_test / tested / deep_done / needs_user / skipped

**进度 375 / 375** —— · wait 0 · … agent 0 · ? review 0 · ? test 0 · ✓ tested 0 · ✓ deep 0 · → user 375 · – skip 0

- **needs_user (375)**：`TWeaponManagerModuleDescriptor`、`TTurretTwoAxisDescriptor`、`TTurretUnitDescriptor`、`TTurretInfanterieDescriptor`、`TMountedWeaponDescriptor`、`TAmmunition`、`TModernWarfareHitRollRule`、`TMissileCarriageModuleDescriptor`、`TModernWarfareDamageModuleDescriptor`、`TModernWarfareCommonDamageDescriptor`、`TBlindageProperties`、`TArmorDescriptor`、`TPhysicalDamagesEffects`、`TSuppressDamagesEffects`、`TCriticalEffectModuleDescriptor`、`TInflammableModuleDescriptor`、`TApparenceModelModuleDescriptor`、`THeliApparenceModuleDescriptor`、`TTimelyReceiverFactoryCarrier`、`TDepictionTemplate`、`TDepictionDescriptor`、`TResourceMultiMaterialMesh`、`TUIResourceTexture`、`THaloModuleDescriptor`、`TCompositeHappening`、`TSequencingActionHappening`、`TActionCall`、`TActionDescriptorLaunchEffetOnSousMobile`、`TMouvementHandlerLandVehicleDescriptor`、`TMouvementHandlerHelicopterDescriptor`、`TMouvementHandlerAirplaneDescriptor`、`TFuelModuleDescriptor`、`TScannerConfigurationDescriptor`、`TModernWarfareScannerModuleDescriptor`、`TModernWarfareVisibilityRollRule`、`TVisibilityModuleDescriptor`、`TModernWarfareExperienceModuleDescriptor`、`TTypeUnitModuleDescriptor`、`TCompanyUnitModuleDescriptor`、`TFlagsModuleDescriptor`…

- 核心表 core：62 / 62
- 其他表 other：313 / 313

## 按文档的队列（前 60 显示，完整见 JSON）

1. `TWeaponManagerModuleDescriptor` — 武器管理器表 · core — → user 档案已验收：深（6声明属性、2008=2008唯一对应、四类炮塔含 Bombardier 94、Salves 29槽/同池共享、HasMainSalvo 仅飞机舰船、ForInterface 显示组）。行为语义待实测；tests 7 条 n
2. `TTurretTwoAxisDescriptor` — 炮塔表 · core — → user 档案已验收：深（13属性、1874实例0共享、AngleRotationMax弧度总射界实测公式、Tag↔外观算子、TagIndex≠Salvo、NbFX槽数、T-34两塔）。8条实验 not_run。
3. `TTurretUnitDescriptor` — 炮塔表 · 无炮塔 · core — → user 档案已验收：深（807实例/421单位、0共享、OwnerTurn仅固定翼262架576座、Tag基本不绑外观算子(仅1/807)更正、TF对273座=tir_c、NbFX逐座对账、T-34不用本类）。8条实验 not_run。
4. `TTurretInfanterieDescriptor` — 炮塔表 · 步兵 · core — → user 档案已验收：深（744实例4属性0共享/372步兵单位、EffectTag后缀↔[weapon,N]新发现、物理名对223/744无消费者推断、NbFX恒1、步兵链GroupeCombat→WeaponModelHolder、deep_cl
5. `TMountedWeaponDescriptor` — 武器挂载表 · core — → user 档案已验收：深（7字段/4986样本/EffectTag 3660边界/TirContinu 3657/3660/两库存字段区分）。行为语义待实测；tests 8 条 not_run。
6. `TAmmunition` — 弹药表 · core — → user 档案已验收：深（62/62 属性、AP 公式、射速公式、五套射程、HitRollRule 共享、167 DEPRECATED 陷阱；681 行 MD）。8 条实验 not_run。
7. `TModernWarfareHitRollRule` — 命中规则表 · core — → user 档案已验收：深（4属性、107规则/2092弹药入边、93共享、T-34 #94387 .40/.05/.05/.01 与 #94136、2 异常 WhileMoving>Hit 均不可触发、107条全表附录）。7条实验 not_run。
8. `TMissileCarriageModuleDescriptor` — 导弹挂载表 · core — → user 档案已验收：深（489实例2属性、Connoisseur 1:1、WeaponIndex=TagIndex 711/711、Count=Salves×NbTirParSalves、纠正MeshDescriptor=宿主高模、SubDepic
9. `TModernWarfareDamageModuleDescriptor` — 伤害模块表 · core — → user 档案已验收：深（209 全部在用纠正旧说；MaxDamages=HP/MaxHPForHUD=格；AutoOrientation；T-34链 #34656→#47511→#59365）。7 条实验 not_run。
10. `TModernWarfareCommonDamageDescriptor` — 伤害公共参数表 · core — → user 档案已验收：深（11属性、152全在用无
11. `TBlindageProperties` — 护甲组表 · core — → user 档案已验收（已修正）：深（144/144 在用：FOB #81094→#94080 23单位 + 反舰 #111318→#59253 32单位；T-34 [7,6,5,5]；−4显示层；共享深）。6条实验 not_run。
12. `TArmorDescriptor` — 护甲表 · core — → user 档案已验收：深（2属性、35实例/27在用+8无入边、576入边全来自Blindage四字段、T-34 [7,6,5,5] 卡面3/2/1/1、−4是显示层非伤害矩阵列、Name非ID、FOB #94080也在用→144/144）。6条实验
13. `TPhysicalDamagesEffects` — 掉血效果表 · core — → user 档案已验收：深（3实例5属性全填、1.0/0.9/0.8 三档、152/152 Common 全引用、T-34 #47511→#59021/22/23、射速倍率恒1）。7条实验 not_run。
14. `TSuppressDamagesEffects` — 压制效果表 · core — → user 档案已验收：深（8实例全在用纠正旧'4在用'、608入边/152 Common/2259宿主、9 Float32数值轮廓、T-34 #59016-19、缺字段#59019 Canon倍率、阈值在Common）。8条实验 not_run。
15. `TCriticalEffectModuleDescriptor` — 致命伤模块表 · core — → user 档案已验收：深（9 CE 覆盖2204单位、8属性、133效果对象、双入边selector+MH 568条、T-34 #34437 前5/侧6/后5/地形3完整Roll表、地形概率仅5地形、Roll有空洞重叠）。9条实验 not_run。
16. `TInflammableModuleDescriptor` — 易燃表 · core — → user 档案已验收：深（唯一#34415/仅ControllerName；#20863→2204单位+23FOB=2227；'可着火资格'挂点强推断；火焰链TAmmunition.FireTriggering→6火焰→TFireModuleDesc
17. `TApparenceModelModuleDescriptor` — 外观模块表 · core — → user 档案已验收：深（7属性、2263实例、Depiction链 #28611→#41578→#53658→6descriptor→3mesh；47无Depiction走Gfx支路；THeliApparence全带普通外观）。11 条实验 not
18. `THeliApparenceModuleDescriptor` — 直升机外观表 · core — → user 档案已验收：深（唯一#30805仅ControllerName、262直升机直挂1:1、262都有普通ApparenceModel/旋翼在模板、EXE RTTI、rd_mod FPV 集成线索、5个共享rotor operator）。7条实
19. `TTimelyReceiverFactoryCarrier` — 外观载体表 · core — → user 档案已验收：深（1属性DepictionTemplate、2968实例/2964模板、3336入边5类父、唯一共享#59219→#81340 372步兵、3孤儿、T-34 #41578→#53658 1:1、deep_clone不含）。10
20. `TDepictionTemplate` — 外观模板表 · core — → user 档案已验收：深（5175实例7属性全被引用、5族Selector用途、Actions全词表25775对/146键、T-34 #53658 6descriptor/8ops/11actions、共享重、deep_clone不含）。10条实验 
21. `TDepictionDescriptor` — 外观描述表 · core — → user 档案已验收：深（15909实例5属性、唯一入边Template、SelectorId 7字面量、T-34六条#70657-62、共享陷阱26 descriptor/5503 mesh、schema samples疑似采样bug、Disabl
22. `TResourceMultiMaterialMesh` — 网格资源表 · core — → user 档案已验收：深（10871实例2属性、FileName/UsefulnessMask 10值分布、16525入边3来源、包内6025路径全命中有历史实测、不是LOD选择器、T-34三张mesh原文路径、大小写敏感崩）。12条实验 not_r
23. `TUIResourceTexture` — 图像资源表 · core — → user 档案已验收：深（5063实例3属性、UsefulnessMask 8值按UI家族、14620入边9类、T-34 9张TUI含卡图#28613、5063路径全部命中实际TGV、AsynchronousTextureSourceCarac疑点）
24. `THaloModuleDescriptor` — 光环表 · core — → user 档案已验收：深（5实例5共享分支覆盖2227单位、3字段、5模板均空模型+算子haloSelect/Highlight/Supply、半径换算、haloSupply≈补给黄圈、5 selector top=True）。11条实验 not_r
25. `TCompositeHappening` — 复合语句表 · core — → user 档案已验收：深（742实例1属性、7种形态、入边5959+1、727被引/15孤儿、角色=多路分发非排序、T-34 #59858/#59859/#59002 链、impact复合例）。tests not_run。
26. `TSequencingActionHappening` — 序列动作表 · core — → user 档案已验收：深（365实例仅1属性、1:1投递3类目标、23549入边来自4类、不是顺序而是Sequencing命名空间包1动作、330/365可达、T-34 10个本类、共享重）。5条实验 not_run。
27. `TActionCall` — 动作调用表 · core — → user 档案已验收：深（329实例5属性、84 TRAN名、550入边4来源、T-34 #102835 等11个、共享高、MaxDuration改#94119非#102835、NamedParams键错位309）。7条实验 not_run。
28. `TActionDescriptorLaunchEffetOnSousMobile` — 挂点开火动作表 · core — → user 档案已验收：深（477实例4属性、入边1条/明确祖先、SousMobile=83种模型骨骼名强证据、LocalVariables 9项/错位绑定、MaxDuration 恒3.0、T-34 #94119 等10个、共享重）。8条实验 not
29. `TMouvementHandlerLandVehicleDescriptor` — 动力表 · 陆上载具 · core — → user 档案已验收：深（211 handler→1663单位含372步兵32舰、10属性、换算/T-34全值、共享145/211、CriticalEffect双入口、VitesseCombat 12例外、TerrainsToIgnoreMask仅舰
30. `TMouvementHandlerHelicopterDescriptor` — 动力表 · 直升机 · core — → user 档案已验收：深（69实例→262直升机、16属性、换算、WeaponSabordAngle=炮塔AngleRotationBase 39/39、CriticalEffectModule #43694、rd_mod ×5崩溃教训、Vitess
31. `TMouvementHandlerAirplaneDescriptor` — 动力表 · 固定翼 · core — → user 档案已验收：深（279实例12属性全填、1:1链、Maxspeed 6档/高度换算冲突、FlyingAltitude与Position 278/279、Physics 1:1、CriticalEffect #45192、VitesseCom
32. `TFuelModuleDescriptor` — 燃料表 · core — → user 档案已验收：深（281对象→1730单位、3属性、FuelMoveDuration满油秒数/FuelCapacity升、单独改Capacity不改续航纠正旧说、T-34 #41574 全值、共享194、卡面Autonomy是Duration
33. `TScannerConfigurationDescriptor` — 观瞄配置表 · core — → user 档案已验收：深（99实例11属性全被引、覆盖2229单位、T-34 #22899→#36337 全值、单位换算/档位、UnitType枚举1/4/6、条件接线、FOB/FakeTarget缺省变体）。8条实验 not_run。
34. `TModernWarfareScannerModuleDescriptor` — 侦测规则表 · core — → user 档案已验收：深（27实例3属性、VisibilityRollRule 1:1、覆盖2229 owner含23FOB+2FakeTarget、T-34 #20875→#34426→#47333 232单位共享、27 rule共用全局#5902
35. `TModernWarfareVisibilityRollRule` — 可见性规则表 · core — → user 档案已验收：深（27实例4属性、1:1 scanner、覆盖2229、T-34 #47333 base.1333/15s、base≈Optics/300等拟合1872/1873、Top10占92.5%、缺字段4+3条、公式社区口径）。7条实
36. `TVisibilityModuleDescriptor` — 隐蔽表 · core — → user 档案已验收：深（21实例3属性、覆盖2229对象、UnitStealthBonus方向纠正越大越难被发现、19个值分布/T-34=1.0、20selector+2直挂、#20867/#34418各被1631单位共享、地形烟幕独立）。6条实验
37. `TModernWarfareExperienceModuleDescriptor` — 经验表 · core — → user 档案已验收：深（仅2实例差异CanWinExperience；T-34 #20865→#34416；#34416 2131单位/#34811 456；共享重/过滤器#34407 4927；等级表独立manager、有命中/士气加成线索）。6
38. `TTypeUnitModuleDescriptor` — 类型表 · core — → user 档案已验收：深（11属性、4457=2227主+2204瘦+26直挂、Filters 四轴用US .dic全解码、Name/MotherCountry 4431全等）。8条实验 not_run。
39. `TCompanyUnitModuleDescriptor` — 班组表 · core — → user 档案已验收：深（2227实例/2属性、严格1:1公司、T-34 #41577→#53657、公司18,731模块边/子模块高度共享、UnitListCompany不是成员表、兵牌逻辑在公司、克隆配方/rd_mod GroupableUnit
40. `TFlagsModuleDescriptor` — 标志位表 · core — → user 档案已验收：深（20实例/2593入边直挂、T-34 #20917 [24,43,10,22,41,50,53,57,55]/626单位、编号→128位位集(非位掩码)、EXE 指令证 flag57/109等、集合等价表、flag_glos
41. `TLinkTeamModuleDescriptor` — 编队链接表 · core — → user 档案已验收：深（3实例仅ControllerName直挂、#20864 入边2587=2204+383、T-34 Modules[6]、语义纠偏为team实体UID非编队、rd_mod FPV 崩溃/修复实录、EXE三串）。6条实验 not
42. `TPositionModuleDescriptor` — 位置表 · core — → user 档案已验收：深（61实例15属性全覆盖、24 Default+11覆盖+25直挂+1未用#125789、T-34 #21125→#34664/#47498、飞行高度278/279、指挥163、克隆成套、P11=1上下文未定）。11条实验 n
43. `TTargetCoordinatorModuleDescriptor` — 目标协调表 · core — → user 档案已验收：深（唯一#34412/#20861覆盖2227=2204+23FOB、与TargetManager(公司)区分、EXE运行期类0x28B/两容器/构造vtable、T-34 Modules[3]）。5条实验 not_run。
44. `TSelectionModuleDescriptor` — 选中表 · core — → user 档案已验收：深（唯一#34432、3属性、#20882→4454槽=2204地面+2227公司+23FOB、#34407 4927共享、T-34 单位/公司同指、EXE RTTI、bool行为未测）。8条实验 not_run。
45. `TDebugModuleDescriptor` — 调试表 · core — → user 档案已验收：深（唯一#20881/3属性、2227入边全部直挂=2204+23FOB、Modules 4槽名真实key、T-34 Modules[23]、EXE RTTI/调试设施、疑白名单）。4条实验 not_run。
46. `TIAStratModuleDescriptor` — AI 战略表 · core — → user 档案已验收：深（78实例1:1、覆盖4454槽=2204单位+2227公司+23FOB、TypeForPoolSelection枚举解出70项/T-34=21 CavTank、Comportement 1..16 推断、Fuite恒-26、
47. `TStateEngineModuleDescriptor` — 状态机表 · core — → user 档案已验收：深（5实例4属性、4selector 4454+group 1、T-34 #34431 UnitIdle/4+公司#81173 CompanyInit/4、UpdateMode 4/12 未定、EXE 状态名表/RTTI、共享重
48. `TModuleSelector` — 模块选择器表 · core — → user 档案已验收：深（10918全部在用、61797槽边、Selection/Default 覆盖语义、6无Default、T-34 20selector+5直挂；项目 add_unit_module 是扁平link不生成selector）。6条
49. `TModuleSelectorFilter` — 选择器过滤器表 · core — → user 档案已验收：深（2248实例2属性、13122入边、9共享含4公共无Descriptor、条件词表4类6对象、Descriptor 5类2257边、T-34 21链接→6 filter、P11=1/2未定）。6条实验 not_run。
50. `TTransportableModuleDescriptor` — 可运输表 · core — → user 档案已验收：深（290实例5属性、直挂1627单位、类别仅infanterie/barge、白名单932条189目标、T-34 #21209 全值/182单位共享、0.75压制比例、无AllowedTransporters）。10条实验 n
51. `TTransporterModuleDescriptor` — 运输表 · core — → user 档案已验收：深（3实例、287单位=211车+72直升机+4登陆艇、Categories infanterie/barge、白名单在货物侧、WreckUnload仅#43760有值、只读反汇编旁证、无容量字段）。10条实验 not_run。
52. `TGhostManagerDescriptor` — 幽灵表 · core — → user 档案已验收：深（唯一#47334仅2标识字段、#20877无Default→#34428→#47334 覆盖2227、与Cadavre互斥、与Company/TGroupableUnit无关、EXE RTTI+epingle 军械库线索、g
53. `TModernWarfareCadavreModuleDescriptor` — 残骸表 · core — → user 档案已验收：深（5实例14属性、5条1:1链覆盖2227、T-34 #20878无Default→#34429→#47335 全值、ModulesToSteal旧坑纠正、FX晚绑定、rd_mod 逆向寿命与数据一致）。8条实验 not_ru
54. `TCommandManagerModuleDescriptor` — 指挥管理表 · core — → user 档案已验收：深（2实例3属性：#34548 0.2/0.2→152单位、#43430→11舰；163/163与IsCommandementUnit/Flags108/MUZI配对；无指挥点数字段；EXE RTTI；rd_mod 能力=模块存
55. `TGroupeCombatModuleDescriptor` — 战斗群组表 · core — → user 档案已验收：深（372实例9属性全填、四集合相等、Behaviour 44常值、4槽Position/WeaponManager/Cadavre/Damage、EffectTag↔[weapon,N]闭合、GfxPorteur非模型、NbS
56. `TFlareModuleDescriptor_MW` — 干扰弹表 · core — → user 档案已验收：深（2实例7属性、315单位直挂=279固定翼+32舰+4驳船、T-34无、参数量/公式、fx_flare链、flag21 315全等、UNIT_SCHEMA漏列ProjectileSpeed）。8条实验 not_run。
57. `TAttacheAeroportModuleDescriptor` — 机场附着表 · core — → user 档案已验收：深（唯一#45206仅ControllerName、#32309→279固定翼、集合=Flare279/Handler279/Flags2,101/公司Airplane/Label IsPlane、T-34无、EXE RTTI+
58. `TModuleModernWarfareSupplyDescriptor` — 补给模块表 · core — → user 档案已验收：深（18实例6属性全在用、覆盖92单位=69地面(41车26直升2舰)+23FOB、与Capturable/IsSupply/CanSupplyUnit同集合、SupplyDescriptor全指#21、Stalwart #35
59. `TCapturableModuleDescriptor` — 可占领表 · core — → user 档案已验收：深（2实例3属性、#34816 52000≈700m→92单位=Supply同集合、#114269 VictoryPoint直挂、EXE AlertMsg_* 线索、T-34无）。9条实验 not_run。
60. `TTurretSkeletonModuleDescriptor` — 炮塔骨架表 · core — → user 档案已验收：深（130实例2属性全直挂0共享、=全部130个非空/非直MC宿主、Mesh同一对象(high/wreckedhigh/conn/TS四入边)、非炮塔数值表、EXE RTTI、旧118mesh纠正130对象）。6条实验 not_
61. `TUniteAuSolDescriptor` — 单位表 · core — → user 档案已验收：深（2204实例35属性、Modules55916边、T-34 30/35填、ProductionPrice[0]才是价格纠正旧说、派生/引用/共享全表、TRAN 国旗+8偏移线索）。15条实验 not_run。
62. `TUniteDescriptor` — 单位表 · 其他 · core — → user 档案已验收：深（2641=2227公司+360导弹+23FOB+14烟+8火+9其它、22属性、公司四件套1:1、FOB可买建筑、导弹弹体、入边3359、与TUniteAuSol区别）。9条实验 not_run。
63. `TMissileCarriageWeaponInfo` — 导弹挂载武器信息 · other — → user 档案已验收：深（711实例4属性、WeaponIndex=TagIndex 711/711、Count=Salves×NbTir 711/711、MissileType/MountingType、EXP-02 passed(Count6→5
64. `TCriticalEffect_ReduceSpeed` — 致命效果·降低速度 · other — → user 档案已验收：深（37实例4属性、Multiplier 28/37缺9、T-34 6条含#47348等、方向分布、1553单位经CE覆盖、缺省≈0停车强推测、Roll重叠坑、37条逐实例目录）。11条实验 not_run。
65. `TCriticalEffect_LoseFuel` — 致命效果·失去燃料 · other — → user 档案已验收：深（17实例4属性、LossRatio损失比例、7条无TimeOut全1.0疑瞬空、T-34 #47350/.25 #47355/.5 #47357/1.0无时限、覆盖1730燃油单位、零TimeOut矛盾待测）。12条实验 n
66. `TCriticalEffect_DisableShoot` — 致命效果·禁用射击 · other — → user 档案已验收：深（10实例3属性Roll/Token/TimeOut、覆盖1553/2204、T-34 #47347 正面[4] {10:10}/60s Weapons jammed、CE表共享重、Crew KO冲突待测）。9条实验 not_
67. `TCriticalEffect_DisableShootInMotion` — 致命效果·禁止行进间射击 · other — → user 档案已验收：深（3实例同字段Roll{6:7}/TimeOut120s/Token Stabilization malfunctioning、仅三陆地CE正面[2]、覆盖1259、T-34 #47345、T-34主炮不能当试验台）。9条实验
68. `TCriticalEffect_AddDamages` — 致命效果·添加伤害 · other — → user 档案已验收：深（18实例3属性Roll/Damages/Token无TimeOut、覆盖1832、T-34 #47353 2.0/#47358 1.0、16/18与RemoveAmmo/LoseFuel配对、满血仅2条可自毁纠正旧说）。10
69. `TCriticalEffect_ReduceRotation` — 致命效果·降低旋转 · other — → user 档案已验收：深（3实例3属性全同Roll{4:6}/60s/0.5、覆盖1259、T-34 #47349 与RS #47348 共用Roll、只读反汇编→乘车体第二倍率容器0x14c/不改炮塔转速，置信度推测）。10条实验 not_run。
70. `TCriticalEffect_RemoveAmmo` — 致命效果·移除弹药 · other — → user 档案已验收：深（10实例3属性Roll/Token/LossRatio无TimeOut、覆盖1553、T-34 #47352 侧面[4]{10:10}/1.0 与[5]AddDamages成对、9/10与AddDamages同Roll成对、
71. `TCriticalEffect_LimitVision` — 致命效果·限制视野 · other — → user 档案已验收：深（10实例4属性、MaxRange恒6000.0=80.77m（纠正旧换算笔误）、覆盖1570、T-34 #47344 正面[1]{5:5}/120s、共享774、与Scanner视距对照）。12条实验 not_run。
72. `TCriticalEffect_LimitPrecision` — 致命效果·限制精度 · other — → user 档案已验收：深（12实例5属性全在用、Limitation=命中率上限0.05/0.15、LimitOnMG唯一True、T-34 #47346 0.05/60s 非禁火、覆盖1832/2204、官方页冲突）。9条实验 not_run。
73. `TCriticalEffect_ReduceIdentification` — 致命效果·降低识别 · other — → user 档案已验收：深（5实例3属性Roll/TimeOut/Token、覆盖1538、T-34 #47343 正面[0] {5:5}/120s/Optical failure、限时无法识别、与LimitVision配对不同格、Roll是区间）。1
74. `TCriticalEffect_IncreaseFuelConsumption` — 致命效果·提高燃料消耗 · other — → user 档案已验收：深（3实例全在 EffectsFromTerrain[0]、×2.0、Roll/TimeOut 各异、Rough ground、覆盖1259、T-34 #47359 {1:5}/30s、EXE 描述串+反汇编、官方社区说减速 v
75. `TCriticalEffect_Disrupt` — 致命效果·扰乱 · other — → user 档案已验收：深（唯一#55614 Roll{7:9}/10s/Tail rotor damage、#43694.EffectsOnRear[1]→262直升机、EXE 反汇编：置 Damage+0x1D1=1/到期清0、直升机状态机读取→失
76. `TCriticalEffect_ReduceHelicoManiability` — 致命效果·降低直升机操控性 · other — → user 档案已验收：深（唯一#55613 Roll{3:6}/60s/0.25/Collective malfunctioning、*#43694* 后[0]、覆盖262直升机、EXE字符串、总距故障随机变高度推测）。7条实验 not_run。
77. `TModernWarfareTestMoralRollRule` — 现代战争·士气判定规则 · other — → user 档案已验收：深（8实例6属性、5默认同值+3舰用只写2字段、唯一入边Common.TestMoralRollRule 150条→2204单位、T-34 #59024 1259单位共享、士气公式逐项、Bonus=+100pp）。8条实验 no
78. `TPinnableValue` — 可固定值（pin 值） · other — → user 档案已验收：深（114实例3属性、5624入边5来源、27种变量名/类型/初值、T-34可达18个PV、NamedParams错位应为241纠正、空常量/共享坑）。7条实验 not_run。
79. `TConstantFloat` — 浮点常量 · other — → user 档案已验收：深（115实例仅Value、114值互异、556入边4来源、空常量#194疑0.0、T-34实际12个常量、共享重、用于GFX与数值求值）。6条实验 not_run。
80. `TSoundHappening` — 声音动作事件 · other — → user 档案已验收：深（225实例7属性、入边2418、LR=Long-range声道、直挂Actions仅11个#59045占1383、重复字段只服务连发、T-34 3个含烟雾、下游descriptor/settings共享）。9条实验 not_
81. `TMouvementHandler_GuidedMissileDescriptor` — 移动处理器·制导导弹描述符 · other — → user 档案已验收：深（73实例15属性全填、360导弹直挂0selector、23单例50共享、AutoGyr×0.2度、双口径换算、FX_vitesse_de_depart==MaxAcceleration 360/360、TX-34无）。7条
82. `TModernWarfareVisibilityRollRuleDescriptor` — 现代战争·可见性判定规则描述符 · other — → user 档案已验收：深（唯一#59026 12/12填、27 rule共用覆盖2229、反汇编定位第13隐藏float LongDistanceModifier、公式与Toolkit逐项吻合、base<.0001=永不识别、ShortDistanc
83. `TModernWarfareDistanceMultiplierRollRuleDescriptor` — 现代战争·距离倍率判定规则描述符 · other — → user 档案已验收：深（唯一#59027六float全填 4↔1 指数3、27/27 rule共用、覆盖2229、T-34 #47333→#59027、与#59026相邻互不引用、WhileMoving同值、Toolkit无公式）。5条实验 not
84. `TAirplanePhysicsConfiguration` — 飞机物理配置 · other — → user 档案已验收：深（284=279在用+5孤儿、59字段全覆盖、45种模板、1:1 handler、AgilityRadius=转弯半径、TuningDone无False、单位直读不加换算）。11条实验 not_run。
85. `TModernWarfareOrderableModuleDescriptor` — 现代战争可命令模块描述符 · other — → user 档案已验收：深（24实例29属性=Controller+28Bool全True无False、2,227公司全挂/单位0、T-34 #58983→#81174 13True 875家共享、28Bool与能力集合逐项全等、rd_mod FPV 
86. `TTypeUnitTag` — 类型单位标签 · other — → user 档案已验收：深（11实例2属性DescriptorId16B、NDF 0引用但EXE有RTTI+8项名字表查UnitTag_、TOPO/EXPR路径、Naval/Air_Airport/Air_Carrier无入口、纠旧浅层）。4条实验 n
87. `TAcknowUnitDescriptor` — 单位语音应答描述符 · other — → user 档案已验收：深（6580行9属性、MotherCountry×TypeSpecific×Action×Version→SD→ogg、21国/26型/1570组合、Action 23含Event+Damage、788共享SD、T-34 17行
88. `TSoundDescriptor` — 声音描述符 · other — → user 档案已验收：深（6117实例仅4属性、93.2%语音确认、373开火/命中、5938stream/ogg+wav+ol全存在、21/25 settings、T-34 8个descriptor、订正List去重160）。8条实验 not_ru
89. `TSoundStream` — 声音流 · other — → user 档案已验收：深（5938实例仅FileName、全部互异、唯一入边SoundDescriptor.TheSoundStream 6117、131共享、.ogg/.wav/.ol、6416 .ess命中、T-34 8个stream、schem
90. `TLimitationPerUnit` — 每单位数量限制 · other — → user 档案已验收：深（3881行/4属性、是 Army General 战役战斗群 UnitLimitations 不是联机卡组上限、唯一入边934 deck、1152行共享、NbUnitByLevel 5槽、T-34无条目、Transporte
91. `TEugBWideString` — EUG-B 宽字符串 · other — → user 档案已验收：深（2660实例仅Value内联UTF-16LE、2658有值、2647为模型路径+10 dico、2659 EXPR导出名、唯一对象引用1条、按名具名常量注册表强推断、不是本地化文本表）。8条实验 not_run。
92. `TWargameLabelModuleDescriptor` — 战争游戏标签模块描述符 · other — → user 档案已验收：深（2196实例15属性在公司上、4图标8778边、CompanyName/Hint 2227全等、六Is*镜像精确相等但全True无False、T-34 #87907 9字段无Is*、IsMultiRole不存在）。8条实验 
93. `TMissileCarriageSubDepictionMissileInfo` — 导弹挂载子外观导弹信息 · other — → user 档案已验收：深（1824实例3字段 WeaponIndex/MissileIndex/Depiction、无PhysicalProperty、唯一入边Generator.Missiles、Count↔MissileIndex 504/504
94. `TResourceAnimationMapHolder` — 资源动画映射持有者 · other — → user 档案已验收：深（1149实例仅 ResourceAnimations MapList、70598条 t_/b_ 键、7份内容、步兵链 Behaviour→Accessor→Multiple→本类、gfx 91.4%共享、T-34不用）。7条
95. `TWargameNationDeck` — 战争游戏国家牌组 · other — → user 档案已验收：深（936预置战斗群模板5属性、934 deck→6457条TLimitationPerUnit、唯一直连入边TWargameDecks14条、场景按名引用701/936另有235未知、BGTitleToken 801 Dani
96. `TDeckConstraints` — 牌组约束 · other — → user 档案已验收：深（672行白名单3字段Country/Coalition×UnitType×Category、唯一入边ShowRoomDeckRuleManager.ValidCombinations、数值在别处(45点+修正)、缺85格、I
97. `TMissileCarriageConnoisseur` — 导弹挂载行家 · other — → user 档案已验收：深（489实例3属性全填、MeshDescriptor=宿主高模(含130同TS)、PylonSet仅7共享、WeaponInfos 711、489/489 conn是TOPO顶层(克隆要登记)、入边871=module489+
98. `TMultipleResourceAnimationMapHolder` — 多资源动画映射持有者 · other — → user 档案已验收：深（400实例仅 ResourceAnimationsList、1525槽=1149叶+376NULL、375×4项+25×1项、仅6种内容、唯一入边 accessor 399、覆盖1122单位、T-34不用）。7条实验 not
99. `TUnite_Gdc_AnimationFastAccessor` — 单位·GDC·动画快速访问器 · other — → user 档案已验收：深（399实例仅1指针→399个不同Multiple、入边仅Behaviour372+operator27、对象不共享但operator上游共享、覆盖1122单位、T-34不用、名称混淆(真正FastAccesKey在下游)）。
100. `TMissileCarriageSubDepictionGenerator` — 导弹挂载子外观生成器 · other — → user 档案已验收：深（382实例3字段 Pylons/Missiles/Connoisseur、唯一入边 Template.SubDepictionGenerators[0] 389条、346非空1824 MissileInfo/36缺省、与We
101. `TSubDepiction` — 子外观 · other — → user 档案已验收：深（382实例3属性、279起落架+103Anchor、唯一入边Template.SubDepictions、出边Depiction→Template、737宿主/724单位、25共享、T-34无）。10条实验 not_run。
102. `TUniteBehaviourDescriptor` — 单位行为描述符 · other — → user 档案已验收：深（372实例46属性全覆盖、44/46字段全同值只NbSoldat+AnimationFastAccessor变、唯一入边GC.BehaviourDescriptor、动画链对象新内容全同、T-34不用、NbBullet=7非
103. `TWeaponModelHolder` — 武器模型持有者 · other — → user 档案已验收：深（372holder=372步兵1:1、4属性 GfxWeaponModel/GfxSecondaryWeaponModel/GroupDepiction(全Rien空)/MaterialPack(全FIN)、subdepic
104. `TStrategicMapEventPopupDescriptor` — 战略地图事件弹窗描述符 · other — → user 档案已验收：深（365实例4属性、全库入边0、ButtonListToken嵌套结构、996 token都在event_popup.dic、362配图154TUI、EXE PostEventPopup线索、非DynamicCampaignE
105. `TPoolElement` — 池元素 · other — → user 档案已验收：深（335实例6属性、只被TPoolModel.ModelList引用、TypePriority=70项枚举0基、28个元素含T-34的21=CavTank、Price≈单位价、EXE多出IgnoredInRating、池层共享
106. `TGfxDescriptorAnimation` — 图形描述符动画 · other — → user 档案已验收：深（309实例6属性、70647入边=holder70598+tree49、254 fastkey全用、46个Ase2NdfBin→46 .baf匹配、91.4%共享、仅194/309可达、T-34不用）、8条实验 not_ru
107. `TIAGeneralStrategyTransition` — AI通用策略过渡 · other — → user 档案已验收：深（260条转移Origine→Condition→Destination、唯一入边40策略的TransitionList、210在用50孤儿、Condition 6类、38/40首条Phase(2)、共享重、15不可达/26自
108. `TGdcFastAccessKey` — GDC快速访问键 · other — → user 档案已验收：深（254实例4属性 Key/Mask/Variant/Version无出边、唯一入边309 gfx.FastAccesKey、188键可达/66不可达、变体↔后缀2/3、Version2↔_replace、纠正108520/1
109. `TAcknowHQIntelDescriptor` — 总部情报语音应答描述符 · other — → user 档案已验收：深（239行=74组、Faction 0 HQ/1 Intel、枚举从EXE解出、缺省=枚举0、唯一入边Container#206、1:1音频链239 .ol→717 .ess全在、2处Priority异常、与Unit语音对照）
110. `TEugBListPBaseClass` — EUG-B 列表基础类 · other — → user 档案已验收：深（187实例仅Value List共387元素、入边118全来自TEugB dico/嵌套、6组用途、修正dico只66/102 wrapper、102 wrapper覆盖166 spawn、62 pool wrapper）。
111. `TIntrinsicCall_2Param` — 固有调用·2参数 · other — → user 档案已验收：深（177实例4属性=AST二元中缀10种运算符、Intrinsic TRAN名与真实运算固定错位/以_ShortDatabaseName为准、入边219出边354、T-34只可达#108478）。4条实验 not_run。
112. `TUnitSpawnInfos` — 单位生成信息 · other — → user 档案已验收：深（166实例7属性、是AI反回归测试spawn指令非单位模块、唯一上游TIASkirmishDescriptor 3个Mission列表+TEugBList、21目标、TransportDescriptor 0/28白名单、-
113. `TFiringHappening` — 开火动作事件 · other — → user 档案已验收：深（161实例5属性仅演出层、只出现在[weapon_effet_tagN,'tir_c',slot]链、WaitBetweenShot=parWait 161/161非射速、WorldImpact两键=连续命中声、T-34只有
114. `TShowRoomNdfDeckPack` — 展示厅 NDF 牌组包 · other — → user 档案已验收：深（160包挂6副牌4属性、MainUnit 160→139单位、ExperienceLevel 1-4缺29、OptionalTransport 21/28白名单7越、OptionalSuperTransport 2条两层运输
115. `TSequenceGeneratorDescriptor_Wargame` — 战争游戏·序列生成器描述符 · other — → user 档案已验收：深（152状态/行动清单3属性 GeneratorList1054项163宏/FrontLineType 47/ForcedFrontlineRatio 47、只被First/Origine/Destination 561槽引用
116. `TIntrinsicCall_3Param` — 固有调用·3参数 · other — → user 档案已验收：深（124实例5属性全填、全是 ifte 三目 BinopCall_[]、枚举内码30=ifte…、127入边/372出边、只#114040/#114151共享、T-34闭包0、纠正2Param错位说/1Param#196疑ro
117. `TCosmeticTurretOperatorDesc` — 外观炮塔操作符描述 · other — → user 档案已验收：深（106外观炮塔算子9标量0引用、1876引用1267模板1266单位、Tag匹配1873/1874、角度镜像1873/1873、T-34 #59082/#58993、48独用58共享、不匹配94 Bombardier）。8条
118. `TSequenceCondition_Compare` — 序列条件·比较 · other — → user 档案已验收：深（103实例6属性 Value1/2 List<Int32>、Operator 1..5频次、Multiplicator 10种、AddToValue、193入边100对象、共享#120334被60边/12策略、T-34不可达
119. `TTurretBombardierDescriptor` — 炮塔轰炸机描述符 · other — → user 档案已验收：深（94实例6属性全填、是固定翼炸弹组不是火炮(炮兵全是TwoAxis)、TagIndex=MissileInfo.WeaponIndex 93/93、Flying*=载机副本、Tag不绑外观、T-34不用、旧NDF_WEAPO
120. `TPoolModel` — 池模型 · other — → user 档案已验收：深（84实例仅ModelList/PoolType、335元素、入边356=宏249+wrapper107、PoolType=2强证据Marine、6无入边池、共享重53/108宏被多generator、T-34闭包无池）。8条
121. `TConstantInteger` — 整数常量 · other — → user 档案已验收：深（72实例仅Value、71值互异-5..100000无显式0、空#160疑0、283入边4来源、T-34只可达#102=1与#160、NamedParams 3整数键）。7条实验 not_run。
122. `TSoundDescriptorList` — 声音描述符列表 · other — → user 档案已验收：深（65实例仅Items+PlayInRandomOrder全True、99入边全TSH、206项=196引用去重160+10 TRAN、3 TRAN-only、6重复列表、T-34 0个）。8条实验 not_run。
123. `TDepictionMissileSelector` — 外观导弹选择器 · other — → user 档案已验收：深（55实例5属性、2103入边全Template.Selector、54导弹 tourelle{W}_missile_{M} 1824/1824、#100743是279起落架selector非未用、共享重、T-34无）。11条
124. `TMacroActionDescriptor_Capture` — 宏动作描述符·占领 · other — → user 档案已验收：深（50实例10属性、266槽被42对象使用150/152生成器、三形态33+14+3、PoolModelList 55条17池、GenerationType枚举、MinPoolValue 33/33≤ΣPrice×Nb、#12
125. `TGfxDescriptorModifyLevelBuild` — 图形描述符修改等级建造 · other — → user 档案已验收：深（46=23FOB×2、2属性、入边仅ApparenceModel.GfxDescriptor 46条、Default含State+Geo/Selection P11=2仅Geo、LevelBuild关卡场景非等级、T-34不
126. `TGfxLevelBuildGeoDatabaseModification` — 图形等级建造地理数据库修改 · other — → user 档案已验收：深（46=23FOB×2分支、3属性全填 SymbolName/Descriptor#94082/MaterialPack TRAN97、入边仅 GfxDescriptorModifyLevelBuild、LevelBuild=
127. `TDeckRulesModifier` — 牌组规则修正器 · other — → user 档案已验收：深（45实例7属性/5组合、45/45被DeckRuleManager五张map引用、ActivationPoints=预算增量基线45、Availability 34国、6特化、与DeckConstraints分离）。8条实验
128. `TMacroActionDescriptor_Attack` — 宏动作描述符·攻击 · other — → user 档案已验收：深（43实例10属性、160槽92生成器35对象、三形态29池/12教程预设/2 Maintain、LaunchASAP_RatioMin 社区硬旁证、8个0入边、与Capture字段对照、T-34 0命中）。11条实验 not
129. `TAlias` — 别名 · other — → user 档案已验收：深（41实例2属性、具名形参+表达式叶子、137入边、17函数45槽41别名逐位对齐45/45、3个死形参、T-34闭包0、5种ExpectedType）。8条实验 not_run。
130. `TIAGeneralStrategy` — AI通用策略 · other — → user 档案已验收：深（41实例3属性 StrategyName/FirstGenerator/TransitionList、唯一非top 120254 14×Test、41入边槽30策略11零入边、名称16hash、图异常、T-34不可达）。7条
131. `TDepictionAnimationTreeNode` — 外观动画树节点 · other — → user 档案已验收：深（39节点3属性 Childs/Animations/IAStates、DAG 47边、0单位可达仅root TOPO、38 gfx 36树专用2共用、IAStates 17个2的幂由clip反推、T-34不可达）。5条实验 
132. `TSequenceCondition_Phase` — 序列条件·阶段 · other — → user 档案已验收：深（38实例仅PhaseType全=2、40条Condition入边全根条件、39在用1孤儿、38个首条 Origine==FirstGenerator、3共享叶、T-34不可达、RTTI无Instance_Phase）。6条实
133. `TBombHappening` — 炸弹动作事件 · other — → user 档案已验收：深（34实例仅1属性ActionDescriptor→TActionCall、12 NamedParams+8 LocalVariables、41入边全Composite[0]、542模板Actions/207单位、实为火箭/机
134. `TSequenceCondition_And` — 序列条件·与 · other — → user 档案已验收：深（34实例仅Condition1/2、62入边、260树中81次/31对象、52 transition含And、#120658/#120533共享风险、T-34不可达、RTTI TSequenceConditionInstan
135. `TGameplayTerrain` — 玩法地形 · other — → user 档案已验收：深（31实例30属性0出边、仅12入边TSmoke.Terrain→3烟幕、其余28零入边、地图层不在NDF、CriticalEffectProbability仅5/31、T-34无直接链、EXE多BloqueFoW）。13条实
136. `TEugBInteger` — EUG-B 整数 · other — → user 档案已验收：深（30实例仅Value、29有值1..86400、#123121空疑0、23入边全TEugB dico/list、17 top有EXPR名、16常量逐值对应资源/阶段/时间/压制默认、T-34无）。9条实验 not_run。
137. `TGetFromContext_Float` — 从上下文获取·浮点 · other — → user 档案已验收：深（29实例3属性 Name/Variability System/_ShortDatabaseName 9个、0出边、64入边、3个顶层宿主、20 EffectiveParams对齐、9直连、#114009 Name parS
138. `TLocalisationDicoResource` — 本地化词典资源 · other — → user 档案已验收：深（28 everything+全VFS 1120/276 NDF、2属性 DicoToken/FileName、0引用、40 DicoToken↔40 CSV、covers us 325 .dic 11语言=3575（旧21语
139. `TViewVariantDescriptor` — 视图变体描述符 · other — → user 档案已验收：深（28实例仅RenderLayerName 11层名、入边26/5父类、scene.ndfbin有200 TRenderLayer及同名双场景、EXE反射/报错串证按层名查数组、T-34 Halo 3个VVD）。9条实验 no
140. `TCosmeticSkeletalAnimationOperatorDesc` — 外观骨骼动画操作符描述 · other — → user 档案已验收：深（27实例5属性 OperatorId biped/STAND/Camera DefaultWorld、2共享步兵+25乘员、767模板Operators[0]、direct 1050/all 1122、27 accessor
141. `TAreaEffect` — 区域效果 · other — → user 档案已验收：深（26实例仅MeshMaterial、非战斗AoE是战略区域覆盖材质、27入边5拥有者、全VFS 306个、22字段按声明顺序映射错位、材质解析未闭环）。6条实验 not_run。
142. `TGfxDescriptor` — 图形描述符 · other — → user 档案已验收：深（25实例2属性、24 builder info_panel+1 UnitBarycentre #113507、RTTI InfoPanel/DebugLabel/RuseChrono、普通单位0、下游handler/mana
143. `TGfxDescriptorInfoPanelEtiquette3D` — 图形描述符信息面板标签3D · other — → user 档案已验收：深（25实例10属性、24匿名预设由GfxBuilder三连+sousElements info_panel、#18545烟雾文字全局样式、共享#18548/#113511、24预设3组配色、RTTI/脚本旁证目标3D浮签、T-
144. `TSoundSettings` — 声音设置 · other — → user 档案已验收：深（25实例13属性、369入边/21被用4孤儿、#100637 57共享、7字段恒定、Fade/VolumeRef变化、T-34可达6个settings、Fade语义社区）。11条实验 not_run。
145. `TGfxBuilder` — 图形构建器 · other — → user 档案已验收：深（24实例仅GfxDescriptor、全top 0入边、24条1:1→24 TGfxDescriptor、三连链、Lua _gfx.TGfxBuilder.Create 反汇编、单位闭包0、改样式在链末panel）。8条实验
146. `TGfxLevelBuildStateGeoDatabaseModification` — 图形等级建造状态地理数据库修改 · other — → user 档案已验收：深（23实例6属性全填无引用、值恒Undoable/Proxy92,96/Mode2048/Tag1仅SymbolName异、入边仅 ModifyLevelBuild.State 23=各FOB Default、与Geo无指针只
147. `TMacroActionDescriptor_Defense` — 宏动作描述符·防御 · other — → user 档案已验收：深（22实例9属性、三形态12池/6教程/4裸Maintain、125入边84生成器29策略、共享120577 58槽、14池全与Attack共用、GT5仅Defense、9字段全同Attack无专有、T-34 0）。12条实验
148. `TMacroActionDescriptor_AirStrike` — 宏动作描述符·空袭 · other — → user 档案已验收：深（19实例6属性、246槽112生成器35策略、三形态14池/2教程/3裸Maintain、飞机池18元素、无专属字段、GT7唯一活跃120584、EXE Pas d'aeroport、T-34 0）。11条实验 not_ru
149. `TTextStyle` — 文本样式 · other — → user 档案已验收：深（18实例6属性字体大小/颜色/描边、28入边7类19对象、5共享、单位不可达、无字体族、EXE多4未声明字段 Bold/Italic/Sub/Super/Offset、T-34 0）。8条实验 not_run。
150. `TFunctionCall` — 函数调用 · other — → user 档案已验收：深（17实例3属性、入边全来自3顶层宿主、Function 17:17→声明、ShortDB 全BinopCall_[]不是函数名、EffectiveParams 45 getter 与Params 45/45对齐、无嵌套、T-
151. `TFunctionDeclaration` — 函数声明 · other — → user 档案已验收：深（17实例3属性 函数名/Code/Params、调用严格1:1、45槽41别名、Code根 3Param9/2Param7/#1601、三宿主5/7/5、全17公式重建、T-34 0）。6条实验 not_run。
152. `TMacroActionDescriptor_Wait` — 宏动作描述符·等待 · other — → user 档案已验收：深（17实例2属性 GenerationType/Duration秒、70槽50生成器13对象23策略、120583 Wait10sec 53槽、Duration 10-480名值17/17匹配、无一在首位、强指动作间延时、EX
153. `TCosmeticMovementSoundOperatorDesc` — 外观移动声音操作符描述 · other — → user 档案已验收：深（16实例10属性、1833入边全Template.Operators、覆盖2203/2204、RunSound14/Idle8→22 descriptor、T-34 Operators[7] #59203、#77136固定翼
154. `TSelectHappening` — 选择动作事件 · other — → user 档案已验收：深（16实例2属性 Criteria/SubHappenings、parPower12+parTerrain4、72槽=60 Sound+12 Sequencing、唯一入边Impact.Happenings 101/14 se
155. `TSequenceCondition_Wait` — 序列条件·等待 · other — → user 档案已验收：深（16实例仅Time:Int32秒 16全top有EXPR、30入边、54条transition含Wait、19策略、#120582 7And→16 transition、同值不等于共享、无Or/Not、T-34 0）。8条实
156. `TGfxDescriptorPorteur` — 图形描述符载体 · other — → user 档案已验收：深（14实例4Bool+1短名、零mesh引用、819入边5源类、7可达/5仅常量/2孤立、T-34命中#18536与#81168、EXE多5未声明字段、全True无False）。11条实验 not_run。
157. `TMacroActionDescriptor_Test` — 宏动作描述符·判定 · other — → user 档案已验收：深（14实例id连续、全non-top无EXPR、4字段全填GT3/PP[1,7]/TS2/TestType1-14、唯一入边#120500.GeneratorList→1策略#120254 anti-regression、EX
158. `TGfxDescriptorPath` — 图形描述符路径 · other — → user 档案已验收：深（13实例20属性纯样式无时间轴、3组、入边16/7源出边52、T-34不可达、共享#18548等、EXE继承PathBase另有8未声明字段、Material TRAN281异常）。8条实验 not_run。
159. `TMacroActionDescriptor_Deploy` — 宏动作描述符·部署 · other — → user 档案已验收：深（13实例5属性全GT7/PP1/NM1、10池+3教程PoolType1、33槽全在首生成器覆盖34/41策略、120322占23槽、EXE证部署阶段守卫、3个0入边、无专属字段、T-34 0）。12条实验 not_run。
160. `TConstantLocalisationToken` — 常量本地化哈希 · other — → user 档案已验收：深（12实例仅Value、30入边全3Param→5条ifte链、12 hash/11种us文案含两个Medium、.dic全命中11语言、裸hash另有50次外部使用、T-34 0）。7条实验 not_run。
161. `TCosmeticHaloDesc` — 外观光环描述 · other — → user 档案已验收：深（12对象5属性、5分支覆盖2227单位、Property haloSelect/Highlight/Supply、半径520-52000、共享drawer、EXE有6属性名多3未用、rd_mod active钩子证据、旧各模
162. `TGfxDescriptorCameraFollower` — 图形描述符摄像机跟随 · other — → user 档案已验收：深（12实例2属性、全top 0出边、入边Position.CameraFollower 27→8目标/2565实体、4孤立、T-34 #47514 HeavyTank 4300、覆盖件全缺、EXE有NDF无MinAltitud
163. `TGfxDescriptorRuseChrono` — 图形描述符诡计计时 · other — → user 档案已验收：深（12实例仅1指针→TRuseChronoLabelDescriptor、3 ZoneManager×4槽、4 label各被3 wrapper共享、单位不可达、下游TextStyle等40闭包、EXE目标类多TFSTimer
164. `TParamShaderModifierAnimatedDescriptor` — 参数着色器修正器动画描述符 · other — → user 档案已验收：深（12实例8属性0出边、11入边来自全局 TParamShaderModifier_Constante#18517 状态槽 + #18570←Cadavre.BatimentShader 23FOB、无参数名由父槽定、无T-3
165. `TSmokeModuleDescriptor` — 烟雾模块描述符 · other — → user 档案已验收：深（12实例6属性全填、15入边=15烟幕单位直挂、源=弹药Smoke 9单位+Fire 5单位、T-34不可达、Radius 15/15==Position.Radius、无扩散/伤害/颜色字段、TGameplayTerrai
166. `TUICursorDefinition` — UI光标定义 · other — → user 档案已验收：深（12实例2属性、唯一入口ShootingCursorResource.CursorList键0-11、HardwareMouseCursorAnimation 1对象+11 TRAN、#113826Blank、纹理/热点在下
167. `TGetFromContext_I32` — 从上下文获取·I32 · other — → user 档案已验收：深（11实例3属性 Name/Variability/SDN仅1、0出边15入边、10 EffectiveParams+1直连parNumber、两top宿主、10/10 alias真用、T-34 0、无冲突）。10条实验 no
168. `TGetFromContext_U32` — 从上下文获取·U32 · other — → user 档案已验收：深（11实例2属性Name/Variability、0出边0 top、11 EffectiveParams→6函数6call、9 XP+2战略、11/11槽名对齐、无SDN无直连、T-34 0）。9条实验 not_run。
169. `TCosmeticHingeOperatorDesc` — 外观铰链操作符描述 · other — → user 档案已验收：深（10对象3属性全填、是固定翼7操纵面+AH-1 3炮塔铰链不是舱门、覆盖279/279固定翼+1直升机、1439入边、2轴±180、2个Tag绑定、重共享、T-34不用）。9条实验 not_run。
170. `TFireModuleDescriptor` — 开火模块描述符 · other — → user 档案已验收：深（10实例13属性全填 WorldIndex=7 火单位直挂、TTL10-60、Radius 10/10==Position.Radius、燃烧弹、延烧概率/Override#34434、SmokeDescriptor 7/1
171. `TGfxDescriptorRotor` — 图形描述符旋翼 · other — → user 档案已验收：深（10 rotor→5 pack→5 operator Rotors→263模板/262直升机、零共享在rotor层、两节点形状3 speed配对、RotationSpeed=RPM（EXE×2π/60）、NbBlade非真实
172. `TMacroActionDescriptor_Supply` — 宏动作描述符·补给 · other — → user 档案已验收：深（10实例6属性无专属字段、132槽113生成器6对象35策略、出边12→7池7元素全补给类、6带池GT1+2 Maintain GT4+2 Tuto PoolType61、120571 78槽、无T-34）。11条实验 no
173. `TMouseCursorAnimation` — 鼠标光标动画 · other — → user 档案已验收：深（10实例everything/全VFS 34个、5属性、只有#113826有2入边、9零入边、TextureList 10→1:1 72帧、EXE vtable读cycle÷帧数、T-34 0、旧TGV 128×128已纠错
174. `TResourceDescriptorTextureAnimation` — 资源描述符贴图动画 · other — → user 档案已验收：深（10实例仅2属性 FileNameList/UsefulnessMask、72 TGV全核实 67×32px+5×64px A8R8G8B8 1mip、入边仅 TMouseCursorAnimation.TextureLis
175. `TSimultaneousAction` — 同时动作 · other — → user 档案已验收：深（10实例仅Actions18条+1 LocalVariables、并行动作组、8 seq直挂+2 LaunchEffet、28入边、#94126/27覆盖2194单位、T-34可达3个、变量跨层双向、无MaxDuration
176. `TConstantWideString` — 宽字符串常量 · other — → user 档案已验收：深（9实例仅Value=
177. `THudSoundDescriptor` — HUD声音描述符 · other — → user 档案已验收：深（9实例4属性 SoundDescriptor/Latency/Priority/Duration、唯一入口TSoundManager #18436 9条MapList、→5 SD/5 wav、EXE 0xA99180读Pri
178. `TDepictionPylonSet` — 外观挂架设置 · other — → user 档案已验收：深（8实例2属性 Pylons/IsPod、22挂架模板共享#102871/#94254且22网格独有、21入边来自7 MultiPylonSet三字段×7、489单位可达、#81223入度14、T-34无、TOPO不对称）。1
179. `TMouseCursorAnimationSoftware` — 鼠标光标动画软件 · other — → user 档案已验收：深（8实例3属性、WeaponCursorList键1-8→TUIWeaponCursorDefinition→Software→8×TUIResourceTexture 146×146、仅#115080 AnimationDu
180. `TUIWeaponCursorDefinition` — UI武器光标定义 · other — → user 档案已验收：深（8实例2属性、WeaponCursorList键1-8 1:1、Software→8个不同动画、OverridePlacement 1-7=(.5,1.1)/8=(.5,.95)、WeaponCursorType 1-7映射
181. `TMetaCircleDrawer` — 元圆绘制器 · other — → user 档案已验收：深（7实例20属性、Halo.Drawer→5在用2孤儿、12入边、5覆盖2227单位、#4补给/6白50%、1唯一VVD出边、EXE额外SeparateItemsByColor、rd_mod复用实例）。8条实验 not_run
182. `TMultiPylonSet` — 多挂架设置 · other — → user 档案已验收：深（7实例3属性 Default/Pod/Bomb→TDepictionPylonSet、871入边=Connoisseur489+Generator382、#59051:425、6/7 Default==Bomb #60237
183. `TUnitListCompanyModuleDescriptor` — 单位列表连队模块描述符 · other — → user 档案已验收：深（7实例7属性不是UnitList成员表、2227公司全部 Modules[0] 直挂、PorteurDescriptor全→#81168、ToSpawn恒1/Max/半径/Espace/CanBeSupplied分布、Max
184. `TFxHandler` — 特效处理器 · other — → user 档案已验收：深（6实例3属性 Event/Fx/Action、2共享launcher Fire#47341(9单位)+Smoke#102854(11单位)、3事件对、Fx落点20/20对齐、T-34仅经Fire_Incendie间接、EXE
185. `THierarchicalASEModelSkeletonMask` — 层级ASE模型骨架掩码 · other — → user 档案已验收：深（6实例4属性、#108520上半0xFF00/#108522下半0x00FF/#112363乘员全身0xFFFF、3孤实例、唯一入边gfx.Mask 309=153/150/6、Weights互补40键、T-34 0、共享大
186. `TModernWarfareExperienceLevelDescriptor` — 现代战争经验等级描述符 · other — → user 档案已验收：深（6实例26属性全用、Level −1/0/1..4（Veteran名冲突）、0引用全局查表63 callers、EXE钉死Chance_Identification等字段语义、T-34=Level1 Regular #115
187. `TParagraphStyle` — 段落样式 · other — → user 档案已验收：深（6实例2属性 Alignment/VerticalAlignment、21入边17对象6类、#113598 7入度、单位不可达、EXE 7字段 NDF只导出2、ColorBGRA旁证供TTextStyle）。8条实验 not
188. `TShowRoomNdfDeck` — 展示厅 NDF 牌组 · other — → user 档案已验收：深（6实例6属性、唯一入边Manager.DecksByNation、UnitPacks→160不共享包30/9/31/9/43/38、Constraint*标签非筛选、Nationality=阵营、T-34在REDFOR St
189. `TAreaColor` — 区域颜色 · other — → user 档案已验收：深（5实例仅Color、全VFS仅everything、0入0出孤立top、5色BGRA推测、VTAreaColor邻VTAreaManager→区域叠层调色板推断、非TAreaEffect、T-34不可达）。5条实验 not_
190. `TCosmeticRotorPortingDesc` — 外观旋翼挂载点描述 · other — → user 档案已验收：深（5实例2属性 OperatorId继承+Rotors全/RotorPack→5 pack→10 rotor、263模板262直升机+1孤儿、262=全HeliApparence、#74534 177模板176架、共享在ope
191. `TDynamicCampaignEventDescriptor` — 动态战役事件描述符 · other — → user 档案已验收：深（5实例4属性全填、ClientType1-5映射+调试色、DescriptorId16B kind7、全库0入0出TOPO-only无EXPR、17,751文件扫描0命中、EXE TDynamicCampaignEventS
192. `TFeedbackLabelDescriptor` — 反馈标签描述符 · other — → user 档案已验收：深（5实例11属性、唯一入边FeedbackTextManager.FeedbackDescriptors[0..4]、5独享TTextStyle、空/共享ParagraphStyle、LabelReferentiel#1136
193. `TGfxDescriptorRotorPack` — 图形描述符旋翼包 · other — → user 档案已验收：深（5实例仅ListeRotor、各2 rotor、唯一入边RotorPorting.RotorPack、经Operators 263→262直升机+孤儿、共享在上层、EXE 0xE136D0 消费pack项数决定通道数、EXE
194. `TLabelTransformationComposition` — 标签变换组成 · other — → user 档案已验收：深（5实例2属性、Transformations16项→11对象9类、8入边4类标签、EXE apply按数组顺序=执行顺序、共享重、TFeedback不用本类、T-34不可达）。6条实验 not_run。
195. `TTFSCommand_UISymbol` — TFS指挥·UI符号 · other — → user 档案已验收：深（5实例5属性、TTextFormatScript.Commands 5 键 command/DLC2_*、无Name/Color、UseTextColor仅#18615、ShaderDescriptor Typefaces、
196. `TWargameDeckEndOfMissionRules` — 战争游戏牌组结束的任务规则 · other — → user 档案已验收：深（5实例2属性、O1M Deck O1M1..O1M4、TransportsNotToSave 21条6单位、ComboToRebuild 32对64端点→8步兵→5运输、非升级表、入边仅NationDeck.EndOfMis
197. `TAdditionalMaterialTags` — 附加材质标签 · other — → user 档案已验收：深（4实例仅Tags、3非空标签 HasReflection/UseTriplanarMappingForDamage/dualquaternion + 空#18565、13767入边全DepictionDescriptor.A
198. `TCosmeticChassisPortingDesc` — 外观车体挂载点描述 · other — → user 档案已验收：深（4实例Chassis→4个25字段TGfxDescriptorChassis、1260入边模板/单位1:1、覆盖1259/1259地面载具+1船、4 operator共享303/222/235/500、Chassis骨骼名全
199. `TDebugLabelDescriptor` — 调试标签描述符 · other — → user 档案已验收：深（4实例10属性全填、TGfxDescriptorDebugLabel→本类、4入边、ParagraphStyle全#113482、TextStyle 1独享3共享、EXE update 0x973230 读Margins、不
200. `TGfxDescriptorChassis` — 图形描述符车体 · other — → user 档案已验收：深（4实例25属性、车体程序化悬挂参数表、4 cport覆盖1260模板/单位、T-34 #59083→#81244、算子共享、只在high LOD启用、EXE 25字段吻合+算子2 EXE-only、T-34命中）。10条实验
201. `TGfxDescriptorChassis_Operator` — 图形描述符车体·操作符 · other — → user 档案已验收：深（4实例4float、3 chassis 12入边、#94114 −10/10 1260单位/#94115 760/#94185 D6/#94186 D8、Attraction恒10、EXE 6字段有Center/Offset
202. `TGfxDescriptorDebugLabel` — 图形描述符调试标签 · other — → user 档案已验收：深（4实例4属性全填、唯一入边TWorldConstantes.GfxText* 4、GFxInstanceDirectRenderHandler→#18548、DebugLabelDescriptor 4互不共享、EXE构造T
203. `TGfxDescriptorPathZonePortee` — 图形描述符路径区域射程 · other — → user 档案已验收：深（4实例35属性、唯一入边TBaseUniteConstantes #18529 四字段、只管圈样式半径来自Scanner/武器、RayTrace/#18541等4配置、共享#18548/#18550/#18551/#1855
204. `TGracePeriodStepForDeploiementTimer` — 部署计时器·宽限步长 · other — → user 档案已验收：深（4实例2 Int32 TimeMaxInSecond/GracePeriodMultiplicator、唯一消费者DeploiementGamePhase.StepList[0..3]、EXE 选择0xBD2350×基准Gr
205. `TMacroActionDescriptor_Reco` — 宏动作描述符·侦察 · other — → user 档案已验收：深（4实例7属性、3 Gen9全功能+1 Gen4裸Maintain、8槽8生成器全用、5池4专用、Gen9仅Reco、MaxNumberOfReco10 Reco独有、7/41策略可达、T-34 0、EXE TRecoMiss
206. `TModernWarfareLabelTransformation` — 现代战争标签变换 · other — → user 档案已验收：深（4实例7属性、#113607被5反馈共用+另3 Debug、8入边、PreTranslate(0,-50,0)仅调试、Post.z 200/800/200/1000、EXE apply 0xe670b0+RefResolut
207. `TModularUnitDescriptor` — 模块化单位描述符 · other — → user 档案已验收：深（4实例4属性、Wargame Team/Alliance+Strategic Team/Alliance、入边仅2常量单例、Modules 15直挂→14对象13类12Controller、DescriptorId 16B、
208. `TRuseChronoLabelDescriptor` — 诡计计时标签描述符 · other — → user 档案已验收：深（4实例12属性、12 wrapper=3 ZoneManager×4槽、#18595 CommandPoint 3共享/#18601-03增援、EXE构造器证实 Name/Timer 字段、多 TFSTimer 未导出、TF
209. `FxEvent_OnAddToWorld` — 特效事件·在…上添加到世界 · other — → user 档案已验收：深（3零属性实例#81210/111213/111215、0属性key_fields[]、入边3全TFxHandler.Event、Action1、Fire/Smoke launcher 9/11单位、T-34只可达#81210
210. `FxEvent_OnRemoveFromWorld` — 特效事件·在…上移除来自世界 · other — → user 档案已验收：深（3零属性实例#81211/111214/111216、0属性key_fields为[]、入边3全来自FxHandler.Event、Action4、经Fire/Smoke launcher 9/11单位、T-34仅间接#81
211. `TCosmeticDegatFXOperatorDesc` — 外观伤害特效操作符描述 · other — → user 档案已验收：深（3实例4属性、32入边全Template.Operators末项→32/32 UnitMovingType=9 舰、FXBoxCount=maxStress_n、EXE ctor拼Stress_i/随机激活+Scale、T-
212. `TCosmeticLaunchActionDesc` — 外观发射动作描述 · other — → user 档案已验收：深（3实例2属性 OperatorId chaleur1/2/3+ActionId、163入边→97直升机模板/单位、chaleur1/2软链#73966/#73967、chaleur3死实例、T-34不用、EXE runtim
213. `TCosmeticStateDBWriterOperatorDesc` — 外观状态数据库写入器操作符描述 · other — → user 档案已验收：深（3实例4属性 Radius390/520/780、Proxy raw92/Value32/Mask32、入边1259全Template.Operators、覆盖1259/1259地面载具、T-34 Operators[3]=
214. `TEugBFloat` — EUG-B 浮点 · other — → user 档案已验收：深（3实例仅Value 1.0/0.2/0.5、2入边来自TEugBList pair、#123133 top EXPR InfanterieTransitionTime、#125794曲线与SuppressDamagesReg
215. `TGFxInstanceDirectRenderHandler` — GFX 实例直接渲染处理器 · other — → user 档案已验收：深（3实例仅Scene、#18548确为本类实例、47入边5类 InfoPanel25+Path13+PathZone4+Debug4+Texte1、#115099/#115100零入边、Scene TRAN1/TRAN192、
216. `TGetFromContext_String` — 从上下文获取·字符串 · other — → user 档案已验收：深（3实例2属性 Name全parAmmoType/Variability System、0出边、3 EffectiveParams[0]→3 UI评估器、经TAlias #113931与9个WideString比较、T-34 
217. `TInfoAxeRotation` — 信息轴旋转 · other — → user 档案已验收：深（3实例3属性 AxeRotation/±180度、唯一入边hinge.Axis 10条、Z#89903 4hinge/Y#89904 6hinge/X#115101未用、两轴各覆盖280单位、EXE向量归一化/弧度、T-34
218. `TLabelTransformPostTranslate` — 标签变换·后平移 · other — → user 档案已验收：深（3实例仅Translation、z=1000/18000/100、各1入边 composition[2]、EXE 0xe66950 直接加平移行、后接ScaleAsInterface、#113593 2城市共享、T-34 0
219. `TModuleGuidedMissileDescriptor` — 模块制导导弹描述符 · other — → user 档案已验收：深（3实例5属性、Guidance0/1/2 对应277/68/15弹、360/360直挂无selector、四字符串槽名非引用、与TAmmunition.Guidance 360/360一致、0非无制导、T-34不在链）。7条
220. `TPiggyBankDescriptor` — 存钱罐描述符（开发用） · other — → user 档案已验收：深（3实例仅CurrencyType、入边3全TeamCurrencyManager.PiggyBanks、CurrencyType 0/1/2强推断 Command/Politic/Moral、#114258未写按0、非开发用
221. `TUnitIdleManagerWatchForwardDescriptor` — 单位待机管理器·前向观察描述符 · other — → user 档案已验收：深（3实例7属性、炮塔待机环视配置非侦察、唯一入边TTurretTwoAxis.UnitIdleManagerDescriptor 1291、Spread度总角/等待秒/0.25倍率/垂直角、#59092 702单位 T-34用
222. `TWargameStrategicGamePhaseDescriptor` — 战争游戏战略游戏阶段描述符 · other — → user 档案已验收：深（3实例5属性、#18629 Init(5)/#18630 EnvoiOrdre(3)/#18631 Realisation(4)、GamePhaseManager #18628 0入边、EXE CreatePhase 0xC
223. `TCityLabelDescriptor` — 城市标签描述符 · other — → user 档案已验收：深（2实例9属性全填、0入边top、6字段同4共享，TextStyle/TextTypeface/MaxDistance差异 340000 vs 2^31、共享Transform z18000/#113598、EXE 9字段一致
224. `TConstantBool` — 布尔常量 · other — → user 档案已验收：深（2实例仅Value、#103335=True 297入边/#106674空82入边疑=False、379入边全NamedParams parTirPhysic/parTirTendu+PV、全库无显式False、T-34可达
225. `TContinuousSoundImpactHappening` — 持续声音命中动作事件 · other — → user 档案已验收：深（2实例5属性、#113619.Happenings 键Bushmaster/Mitrailleuse、WaitBetweenShotLimit 0.12、4 SoundDesc→5 SD→wav、WorldImpact 10
226. `TCosmeticMovementFXOperatorDesc` — 外观移动特效操作符描述 · other — → user 档案已验收：深（3实例3属性 OperatorId/FXName/OnWater、#58997 1259地面载具、#59084 433 amphibious/船、覆盖1291单位、2字符串对账100%、履带/轮式/两栖链、4模板重复、T-3
227. `TCosmeticMvtCarouselOperatorDesc` — 外观移动转盘操作符描述 · other — → user 档案已验收：深（2实例5属性 radar旋转/扇扫、38入边全Operators→38地面雷达单位、#59061 32模板 RPM−20/Wait2/#59544 6模板 RPM+20/Coverage60/Wait3、EXE槽7换算速度/
228. `TCriticalEffect_EvacuateAirplane` — 致命效果·撤离飞机 · other — → user 档案已补齐（JSON+MD 363行）：深（2实例 Roll/Token、#56829侧[1] {7:9}/#56833后[2] {8:9} Turbine failure、仅#45192 侧7-9/后8-9、覆盖279固定翼、T-34不在
229. `TGamePhaseManagerDescriptor` — 游戏阶段管理器描述符 · other — → user 档案已验收：深（2实例2属性 #18571 init2 [#18572,#18573] / #18628 init5 [#18629-31]、0入边靠EXPR取、EXE 0xAA6970读InitPhaseType按GamePhaseTyp
230. `TImpactHappening` — 命中动作事件 · other — → user 档案已验收（TRANSPORT 中断后落盘完整）：深（2实例1属性 Happenings、TSelectHappening 101入边、2 owner #113623/#113629、5 tests not_run）。
231. `TIntrinsicCall_NParam` — 固有调用·N参数 · other — → user 档案已验收：深（2实例2属性 Intrinsic raw182=ToVector/Params长度3、#106161 ToVector(#160×3)=(0,0,0)、#106162 ToVector(#102×3)=(1,1,1)、3入边
232. `TLevelBuildFXEntryRemapper` — 等级建造特效条目重映射器 · other — → user 档案已验收：深（2实例仅 ActionDescriptorMap 15/8 条、唯一入边TUnitLevelBuildViewDescriptor #94082 两个字段、8键子集、值TRAN150-164 vs *_Call 162-17
233. `TModernWarfareSupplyDescriptor` — 现代战争补给描述符 · other — → user 档案已验收：深（2实例10属性 #21 被18模块/92单位、Fuel30/5 Health0.1/5 Ammo25/25 Supply50/50 DefaultRange52000、#22 TeamAirport 仅固定翼 Fuel80 
234. `TModuleFxLauncherDescriptor` — 模块特效发射器描述符 · other — → user 档案已验收：深（2实例5属性 #47341 Fire/#102854 Smoke、20入边全Modules['FxModule']直挂无selector、Handlers 6条全TFxHandler、Position/Apparence槽名
235. `TModuleSelectorCondition_OR` — 模块选择器条件·或 · other — → user 档案已验收：深（2实例属性 A/B 非Condition1/2、#47305→filter#34410 覆盖3741 selector/4486单位、#94109→filter#81169 覆盖2194 Label/2204公司、分别37/
236. `TModuleSelectorCondition_ParamEquals_Integer` — 模块选择器条件·参数等于·整数 · other — → user 档案已验收：深（2实例仅ParamId/ParamValue #47302(11,1)/#47303(11,2)、入边19与2231、覆盖全部2248 filter含至少一个P11叶、T-34 21 Selection全命中、语义P11==
237. `TNdfVectorList` — NDF向量列表 · other — → user 档案已验收：深（2实例仅VectorList：4点正方形#48/2点同一(0,0,-1)#49、链FOB×23→TBuilding#34307→TBatimentPaths#47→ByPass/FactoryEntry、被23FOB共享、T
238. `TResourceTexture` — 资源贴图 · other — → user 档案已验收：深（2实例2属性 FileName/UsefulnessMask 81920、#18550 VirtualData:/ToutBlanc/#113504:/ToutVert、17入边=Path.Texture13+PathZon
239. `TSequenceCondition_Not` — 序列条件·非 · other — → user 档案已验收：深（2实例仅Condition、#120520唯一在用 Not(Or(#120657,And(...))) 3条transition、#121062只死分支、共享#120516覆盖5 transition、T-34 0、纠正TS
240. `TTFSCommand_StyleChange` — TFS指挥·样式变化 · other — → user 档案已验收：深（2实例 #18614/#18616，仅属性Style→#18621/#18623 TTextStyle（35000黄/灰蓝渐变）、#18608.Commands default/DLC2_NOBODY、TTextFormat
241. `TTeamCurrencyManagerModuleDescriptor` — 队伍货币管理器模块描述符 · other — → user 档案已验收：深（2实例2属性 ControllerName/PiggyBanks、#114248 Wargame Team→#114258、#114271 Strategic→#114275/#114276、只配置控制器+池无金额、T-34
242. `TTransporterCompanyModuleDescriptor` — 运输方连队模块描述符 · other — → user 档案已验收：深（2实例2属性 ControllerName/LoadRadius 5720 285家+11440 2家、287公司=287运输单位集合全等、入边仅2 selector→Default、2个11440正是OptionalSup
243. `TAcknowHQIntelContainerDescriptor` — 总部情报语音应答容器描述符 · other — → user 档案已验收：深（唯一#206仅Content List239→#207..#445、链#115030→#18514→#926.AcknowHqIntelContainer→#206、闭包718全1:1无共享、T-34 0、字段拼写Ackno
244. `TAcknowManagerDescriptor` — 语音管理器描述符 · other — → user 档案已验收：深（唯一#926仅2引用→HQ容器#206 239行+Unit容器#927 6580行、唯一入边#18514、闭包18228/7类、两子树0交集、T-34 295闭包不含但按值查表到17行RDA语音、EXE偏移+0x10/+0x
245. `TAcknowUnitContainerDescriptor` — 单位语音应答容器描述符 · other — → user 档案已验收：深（唯一#927仅Content List6580→#928..#7507连续双射、唯一入边#926.AcknowUnitContainer、链#115030→#18514→#926→#927、T-34 Content[900.
246. `TAirplaneConstantesModernWarfareDescriptor` — 现代战争·飞机常量描述符 · other — → user 档案已验收：深（唯一#1 5属性全填、0入0出、靠top+EXPR AirplaneConstantesWargame、EvacAngle25°/Altitude910000/TargetLost −1/Temps .6/EvacWinch
247. `TAirplaneModuleDescriptor` — 飞机模块描述符 · other — → user 档案已验收：深（唯一#77121仅ControllerName/EvacuationTime=8.0、279入边全公司Modules[3]{Airplane}直挂0selector、279集合=AttacheAeroport=IsPlane
248. `TAllUnits` — 全部单位 · other — → user 档案已验收：深（唯一#18632仅PlayableUnits 2225=2202 AuSol+23 FOB 连续无重、0对象入边但TOPO+EXPR AllUnits、Otan1499/Pact982/并集2226=Playable+Mir
249. `TAllianceDescriptionModuleDescriptor` — 联盟描述模块描述符 · other — → user 档案已验收：深（唯一#114255仅ControllerName AllianceDescriptionController、无文本字段、唯一入边 TModularUnit #114245 Modules[0]、exe RTTI TAlli
250. `TBaseClass` — 基础类 · other — → user 档案已验收：深（零属性类 class365 #123110 top、唯一身份EXPR LocalisationConstantes下10WideString、everything中0入出边、全包1294实例主要EXPR容器、shaders中
251. `TBaseUniteConstantes` — 基础单位常量 · other — → user 档案已验收：深（唯一#18529 19属性全填 18OREF+1TRAN、0入边TSingleton、目标#18530–47 连续含9 Porteur/4 ZonePortee/2 Path等、闭包41、目标共享入度373/36/18、EX
252. `TBase_Apparence_Constante` — 基础·外观·常量 · other — → user 档案已验收：深（唯一#18515 12属性全填、0入边TSingleton、9 TRAN材质包名错位、唯一出边ViewVariant→#18516、EXE 15字段多4材质包、T-34不可达）。7条实验 not_run。
253. `TBatimentPaths` — 建筑路径 · other — → user 档案已验收：深（唯一#47 4属性 ByPass[#48]/FactoryEntry[#49]/Radius7847.5/Height2150、唯一入边#34307、23 FOB共享、#48逆时针方形15695、#49退化、EXE字段偏移与
254. `TBuildingModuleDescriptor` — 建筑模块描述符 · other — → user 档案已验收：深（唯一#34307 6属性全填、23条入边全FOB Modules[6]{Building}直挂、#47 BatimentPaths→#48/#49、Margin750/DistanceToRoad5000/BuildPoli
255. `TCommandementZoneManagerDescriptor` — 指挥区域管理器描述符 · other — → user 档案已验收：深（唯一#18574 20属性全填 11OREF→9目标 +TRAN55 +8 Float、唯一入边#18572.ZoneManagerDescriptor、路径 #18571→#18572→#18574、闭包49、EXE 0x
256. `TCosmeticCaterpillarTrackOperatorDesc` — 外观·履带行动作操作符描述 · other — → user 档案已验收：深（唯一#59042仅OperatorId='Tracks'、776入边全Template.Operators→776模板/单位、仅516 MT5+258 MT8、下标3-6四种、mid/low/wrecked全禁用Tracks
257. `TCosmeticSetToPoseOperatorDesc` — 外观·设置姿态操作符描述 · other — → user 档案已验收：深（零属性#58991 top、1832入边全Template.Operators[0]、1832模板=1831在用主外观+1孤儿、1:1 1831单位、EXE槽3 0x6A5C40把姿态缓冲每48B条目3×4矩阵写单位阵→姿态
258. `TCosmeticTorsoTwisterOperatorDesc` — 外观躯干扭转操作符描述 · other — → user 档案已验收：深（唯一#103130仅OperatorId='torso'/OperatedBone='Bip01 Spine'、2入边→SA #94255/#94263 Torso、742模板/372步兵、EXE torso_rotatio
259. `TCosmeticWheelsOperatorDesc` — 外观·车轮操作符描述 · other — → user 档案已验收：深（唯一#58996仅OperatorId='Wheels'、487入边全Template.Operators→487地面单位、MT2 49+MT3 293+MT7 141+MT5 4混合、含HEMTT_E3 Debug模板、h
260. `TCriticalEffect_DieDieDie` — 致命效果·即死 · other — → user 档案已验收：深（唯一#55615仅Roll{10:10}+Token Tail rotor destroy、唯一入边CE#43694 Helicopter.EffectsOnRear[2] 262直升机共享、后向d10 10%即死、EXE 
261. `TCurrentProductionFeedbackManager` — 当前生产反馈管理器 · other — → user 档案已验收：深（唯一#115035 3属性 #115040共享/RDF_UNITS/SpawnLocationFeedback→#113502 GfxReinforcementPath、唯一入边TWorldInterface#115030、
262. `TCurrentSavingVersion` — 当前保存版本 · other — → user 档案已验收：深（全库唯一#0/class0/仅VersionNum=32 UInt32、top+EXPR CurrentSavingVersion、0入0出、EXE apply 0xB5CED0写全局0x1DB5440、18个存档写点、非构
263. `TCurrentSelectionFeedbackManager` — 当前选择反馈管理器 · other — → user 档案已验收：深（唯一#115034 3属性 TacticalFeedback→#115040共享/LocalisationHash RDF_UNITS/SpawnLocation→#113505 GfxAirplaneMissionPath
264. `TDebugDepictionSelector` — 调试外观选择器 · other — → user 档案已验收：深（零属性#18562 top、390入边全Template.Selector、390模板单high 390/390、覆盖365 descriptor/88文件名、3个AuSol单位+384特效实体、T-34仅Halo、名称De
265. `TDeckAttributes` — 牌组属性 · other — → user 档案已验收：深（唯一#121331 TSingleton 6属性全填、0入0出、MapFactionToCountry 0=NATO15/1=PACT8、7+4联盟25成员ISR/SA/ITA/URSS无联盟、UnitTypeList 7项
266. `TDepictionPylonSelector` — 外观挂架选择器 · other — → user 档案已验收：深（唯一#102871 4属性 HighLimit20000/HighLimitFar60000/Camera/CameraMoverManager...、22入边全22模板=8 PylonSet全部元素、上游7 MultiPy
267. `TDeploiementGamePhaseDescriptor` — 部署游戏阶段描述符 · other — → user 档案已验收：深（唯一#18573 4属性：ZoneManager→#18575/Type1/GracePeriodForTimer20/StepList[#18576–79]、唯一入边#18571列表[1]、闭包53、EXE CreateP
268. `TDeploiementZoneManagerDescriptor` — 部署区域管理器描述符 · other — → user 档案已验收：深（唯一#18575 19属性全填=17自有+2基类、唯一入边#18573.ZoneManager→#18575、闭包48、无AreaBlocked、4 wrapper私有#18591–94、CommandPoint +0x14
269. `TDynamicPathDrawerDescriptor` — 动态路径绘制器描述符 · other — → user 档案已验收：深（唯一#115039 9属性全填、唯一入边TPathDrawingManager #115032.PathDrawerBank['direct_path_order']、3出边→#115045/#115046/#18559、E
270. `TEnumAlertMessageType` — 枚举警报消息类型 · other — → user 档案已验收：深（唯一#125790 仅Values 17 TableString、0入0出、EXPR AlertMessage_Enum、与UI components.ndfbin 17条同序对应、HUDSound 3条、EXE push 
271. `TEnumResourceList` — 枚举资源列表 · other — → user 档案已验收：深（唯一#123124 top EXPR ResourceList_Enum、仅Values 3 TableString Command/Politic/MoralPoints、0入0出、无TEugBInteger引用、0/1/
272. `TEnumUnitTypeForPool` — 池用单位类型枚举 · other — → user 档案已验收：深（唯一#125806 仅Values 70 TableString 0基、0入0出、三类消费者 IAStrat 78/PoolElement TypePriority 335/Transport 155、T-34值21 Cav
273. `TEugBBoolean` — EUG-B 布尔 · other — → user 档案已验收：深（唯一#125788 仅Value=True、17B记录、EXPR EnableHelpF1、0入0出、T-34 0、与TConstantBool无互换、NdfEditor可写False）。5条实验 not_run。
274. `TEugBDicoPBaseClass` — EUG-B 词典基础类 · other — → user 档案已验收：深（唯一#125932 仅Value MapList15→TEugBInteger keys/ TEugBList values、30出边、EXPR Test_MissionAndUnitList、与TIASkirmish #1
275. `TEvaluationMenaceConstantesDescriptor` — 评估威胁常量描述符 · other — → user 档案已验收：深（唯一#18 仅CercleMenace=26000、0入0出EXPR、EXE apply 0xA97E80写全局0x1DB44B8、读点0xA9A85E=CercleMenace+7槽Float表→空间查询半径、≈350m威
276. `TFeedbackTextManager` — 反馈文本管理器 · other — → user 档案已验收：深（唯一#115033 仅FeedbackDescriptors 5有序→#113608/611/613/615/617、唯一入边TWorldInterface #115030、闭包14、EXE impl 按index取desc
277. `TFloatArmeArmureContainer` — 浮点武器装甲容器 · other — → user 档案已验收：深（唯一#113377 仅Values 9×25=225格 键缺4 值仅0/.2/.3/.8/1、0入0出、无TSingleton、与TGameplay重叠225格89同136异、非第二张伤害表、用途未证）。4条实验 not_r
278. `TFormationConstantes` — 队形常量 · other — → user 档案已验收：深（唯一#3 9属性全填、0入0出top EXPR、OrdreCategory 9→EXE码、7个浮点数组按码索引长10/11、EXE apply 0xAA5770、多PositionTyranProfondeur隐藏字段、6个
279. `TGameplayArmeArmureContainer` — 玩法武器装甲容器 · other — → user 档案已验收：深（唯一#112746 仅Values MapList 65行×30列=1945格、0入0出TSingleton、KE公式900格0错/HEAT 10格特例、列=BaseBlindage、T-34 AP行44 4.5/5/10、
280. `TGetFromContext_Bool` — 从上下文获取·布尔 · other — → user 档案已验收：深（唯一#66 Name=InTheMoreTheBest/VariabilitySystem、唯一入边TFunctionCall #54.EffectiveParams[3]→BonusEvaluator→TIntrinsic
281. `TGfxDescriptorPorteurGroupHelper` — 图形描述符载体组辅助 · other — → user 档案已验收：深（唯一#18538 仅_ShortDatabaseName=GfxPorteurGroupHelperInfanterie、唯一入边TBaseUniteConstantes#18529、非Porteur子类直接TGfxDesc
282. `TGfxDescriptorTexte` — 图形描述符文本 · other — → user 档案已验收：深（唯一#115038 9属性全填、唯一入边TWorldInterface #115030.GfxAffichageInfoCurseur、唯一出边→#18548 DirectRenderHandler、EXE 8字段多Deca
283. `TGfxDescriptorUnderCursor` — 图形描述符下光标 · other — → user 档案已验收：深（唯一#115037 仅_ShortDatabaseName=GfxPorteurUnderCursor、唯一入边TWorldInterface#115030.GfxPorteurUnderCursor、无可调样式字段、EXE
284. `TGfxProperties` — 图形属性 · other — → user 档案已验收：深（唯一#113589 仅World=TRAN[0] '$'、0入0出TSingleton、EXE全局0x202d600字段+0x1c、约20函数读世界指针、NDF未声明+0x20槽、T-34 0、clone不可替代）。8条实验
285. `TGroupModuleDescriptor` — 组模块描述符 · other — → user 档案已验收：深（唯一#114256 仅2 TableString _ShortDatabaseName/ControllerName GroupController、唯一入边 WargameGroup#114246.Modules[0]、与
286. `TGroupableUnitModuleDescriptor` — 可编组单位模块描述符 · other — → user 档案已验收：深（唯一#81175 仅ControllerName、0出边、唯一入边selector#58984.Default；2227/2227公司共用；selector Selection #34410 OR(P11 1/2)、3,74
287. `THelperVisibility` — 辅助可见性 · other — → user 档案已验收：深（唯一#18559 3属性 World/Camera/RangeList TRAN、0OREF出边、5直接入边(#18551/#115029/#115030/#115039/#115102)、间接13Path+4ZonePor
288. `TIASkirmishDescriptor` — AI遭遇战描述符 · other — → user 档案已验收：深（唯一#119948 6属性全填/EXPR IA_Test、唯一入边TIASkirmishList#119925、UnitList15 key→98组150引用115 spawn=#125932镜像、TargetList7→5
289. `TIASkirmishList` — AI遭遇战列表 · other — → user 档案已验收：深（唯一#119925 3属性、IAStrategyListForSoloCampaign 22策略、IAStrategyConfiguration 3×4矩阵12格、IATestAntiRegression→#119948、E
290. `TInterfaceInGameResources` — 界面·局内资源 · other — → user 档案已验收：深（唯一#115141 仅3个 import 字段→InGameManagerHandler/InGameHUDResource/AlertMessagesResource，非TRAN/非17字段总表，0 OREF；重大发现0x
291. `TIntrinsicCall_1Param` — 固有调用·1参数 · other — → user 档案已验收：深（唯一#196 3属性 Intrinsic raw37=round/Param→#174 partialEvaluation/_ShortDatabaseName=BinopCall、3入边同AutoResolve公式 cla
292. `TLabelDrawer` — 标签绘制器 · other — → user 档案已验收：深（唯一#113596 2属性 RenderLayersManager→#113599 / ShaderDescriptorTextureColorOverlay、3入边城市2+山1、EXE update 只读+0x14不读+0
293. `TLabelManager` — 标签管理器 · other — → user 档案已验收：深（唯一#113595 3属性 SceneForCallbacks M3D/Camera DefaultWorld/SortLabelsMode=1、3入边2城市+山、EXE维护标签数组排序回调、SortLabelsMode 0
294. `TLabelRenderLayersManager` — 标签渲染层级管理器 · other — → user 档案已验收：深（唯一#113599 2属性 RenderLayerArray/Camera、0OREF出边、2入边 #113596/#113605、EXE 0x70大小+0x28/+0x6c字段、0xe63130投影、47文件47实例含46
295. `TLabelTransformFaceCam` — 标签变换·朝向镜头 · other — → user 档案已验收：深（唯一#113591 仅Camera、2入边 #113590/#113602 Transformations[0]、EXE apply 0xe66550 相机旋转块转置+后两行取负 w=0 billboard、必须index0
296. `TLabelTransformFakePerspective` — 标签变换·伪透视 · other — → user 档案已验收：深（唯一#113491 4属性1.5 DefaultWorld/Fx_Deplacement_Boat_Front/0.5、唯一入边#113489.Transformations[1] DebugIA链、EXE apply 0x
297. `TLabelTransformPixelConstant` — 标签变换·像素常量 · other — → user 档案已验收：深（唯一#113592 仅2 import 字段 Camera→CameraPrincipale/Scene2D→Scene_2D_Interface、2入边#113590/#113602.Transformations[1]、
298. `TLabelTransformPostTranslateForArea` — 标签变换·区域后平移 · other — → user 档案已验收：深（唯一#18613 仅_ShortDatabaseName=LabelTranslateForArea、EXE继承PostTranslate apply 0xe66950且Translation清零→零位移、入边2(#1860
299. `TLabelTransformPreTranslate` — 标签变换·预平移 · other — → user 档案已验收：深（唯一#113493 仅Translation(0,−50,0)、唯一入边#113489.Transformations[3] DebugIA、EXE apply 0xe66ad0 row3 += x·row0+y·row1+
300. `TLabelTransformScaleAsInterface` — 标签变换·随界面缩放 · other — → user 档案已验收：深（零属性#113494 3 composition共用末尾、EXE apply 0xe66b20 s=[TUIManager+0x118] 仅行0-2乘s行3保持1.0 s==1跳过→非四行同乘；修正旧档；T-34 0）。6条
301. `TLabelTransformVerticalFollowView` — 标签变换·垂直跟随视图 · other — → user 档案已验收：深（everything唯一#113490 2属性 Camera/ZOrientation−9°+47实例含46 mapconstante、唯一入边#113489.Transformations[0]；E-001确认 Camer
302. `TLabelTransformVerticalQuantizedOrientation` — 标签变换垂直量化朝向 · other — → user 档案已验收：深（唯一#18612 5属性、唯一入边#18604.Transformations[0] CommandPoint、3增援label不走、Camera import→CameraPrincipale、EXE apply 0xe6
303. `TLinkAllianceModuleDescriptor` — 链接联盟模块描述符 · other — → user 档案已验收：深（唯一#114254 仅ControllerName=LinkAllianceController、2入边 #114244.Modules[7]/#114262.Modules[4] 共享、唯一被两宿主共享模块、非联盟宿主槽、
304. `TLinkToDistrictModuleDescriptor` — 链接到区域模块描述符 · other — → user 档案已验收：深（唯一#59208 2属性 ControllerName=LinkToDistrictController/RelativeScanningPosition(0,0,520)、372入边全372步兵公司 Modules[3]{
305. `TLodSelector` — LOD选择器 · other — → user 档案已验收：深（唯一#94256 9属性阈值20000/125000/250000+4keys+Camera/CMMW、828入边→828模板=742 TWeaponModelHolder+86 SubDepiction、1050直接宿主、
306. `TMacroActionDescriptor_Harass` — 宏动作描述符·骚扰 · other — → user 档案已验收：深（唯一#120995 4字段 GenerationType1/ProdProperties[2,6]/NumberOfMacro1/6池=40元素4590、EXPR Harrass_attaque、0入边0/152生成器0/4
307. `TMimeticWorldDescriptor` — 拟态世界描述符 · other — → user 档案已验收：深（唯一#113619 TSingleton top 0入边闭包201/15类、Happenings4键 Bushmaster/Mitrailleuse/impact/impactWithoutSound(#113623双入)、
308. `TMissileCarriageConnoisseurHandler` — 导弹挂载行家处理器 · other — → user 档案已验收：深（零属性#113372 top、0入0出、EXE TSingleton 0x0204BFA4 0x30B、conn向量+0x1C/+0x24/+0x28、conn.apply注册/析构清零、0xC88A40一次性初始化、T-3
309. `TModernWarfareArrivalFormationConstantes` — 现代战争到达队形常量 · other — → user 档案已验收：深（唯一#2 6 Float 全填 21500/8600/43000/17200/4300/10750、0入0出 top EXPR、EXE apply 0xC85FC0 仅>0写入且6全局、多1未声明 DefaultFrontL
310. `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` — 现代战争动态战役队伍描述模块描述符 · other — → user 档案已验收：深（唯一#114272 仅ControllerName=TeamDescriptionController、唯一入边TModularUnitDescriptor#114262.Modules[2]{TeamDescription
311. `TModernWarfarePlayerXPCalculatorDescriptor` — 现代战争玩家经验计算器描述符 · other — → user 档案已验收：深（唯一#50 16属性=11 Float倍率+5 Evaluable、EXPR WargamePlayerXPCalculatorDescriptor、5公式重建、闭包63/11类、EXE 0x84大小12键12/12、重要修
312. `TModernWarfareResourcesAccesser` — 现代战争资源访问器 · other — → user 档案已验收：深（唯一#19 两UInt32 PoliticalPointResource=1/MoralPointResource=2、0入0出EXPR也无、EXE TSingleton 0x0204CBE8、17处字段读取当资源key传0
313. `TModernWarfareStrategicTeamInviteModeModuleDescriptor` — 现代战争战略队伍邀请模式模块描述符 · other — → user 档案已验收：深（唯一#114273 仅ControllerName=ModernWarfareStrategicTeamInviteModeController、入边TModularUnit#114262.Modules[3]、上游#114
314. `TModernWarfareTacticalGameRulesHelper` — 现代战争战术游戏规则辅助 · other — → user 档案已验收：深（唯一#46 6属性全填 两个[70,80,90]/两个5s/宽限5min/Bleed100、0入0出TSingleton 0x0204CDE0、EXE偏移、经济公式、反直觉Conquest列表未找到读者、T-34 0）。8条
315. `TModernWarfareTeamAirportModuleDescriptor` — 现代战争队伍机场模块描述符 · other — → user 档案已验收：深（唯一#114247 2属性 ControllerName=TeamAirportController/SupplyDescriptor→#22、唯一入边TModularUnit#114244.Modules[0]{TeamA
316. `TModernWarfareTechnologieManagerDescriptor` — 现代战争技术管理器描述符 · other — → user 档案已验收：深（唯一#114251 仅ControllerName=ModernWarfareTechnologieManagerController、唯一入边 TModularUnit#114244.Modules[4]、world.nd
317. `TModernWarfareUnitDescriptorResource` — 现代战争单位描述符资源 · other — → user 档案已验收：深（唯一#113877 TSingleton 32/32属性=14OREF(5 TFunctionCall+9 3Param ifte)+4 Float+12 LocalisationHash+2 MapList、闭包374/1
318. `TModernWarfareUnitRatioDescriptor` — 现代战争单位比率描述符 · other — → user 档案已验收：深（唯一#115160 11属性=10 List<Float32> + MaxAccuracyRatio0.65、47 float、0入0出 TSingleton 0x204CF8C、座舱信息面板颜色分档阈值8查询函数、Jaug
319. `TModernWarfareUniteDescriptorConstantes` — 现代战争单位描述符常量 · other — → user 档案已验收：深（唯一#114259 6字段全OREF 0入边无EXPR TSingleton 0x204B40C、→Ghost Unit#114236/Bat#114233/FakeTarget#114260/Victory#114261/
320. `TModuleSelectorCondition_AND` — 模块选择器条件·与 · other — → user 档案已验收：深（唯一#102816 2属性 A=#47303(11==2)/B=#108459 Bool(23)、唯一入边 OR #94109.A、无filter直挂、链→filter#81169→2194 Label selector→2
321. `TModuleSelectorCondition_ParamEquals_Boolean` — 模块选择器条件·参数等于·布尔 · other — → user 档案已验收：深（唯一#108459 仅ParamId=23 无ParamValue、唯一入边AND#102816.B→OR#94109→filter#81169→2194 Label selector→2204公司、条件((P11==2)A
322. `TMountainLabelDescriptor` — 山地标签描述符 · other — → user 档案已验收：深（唯一#113604 13属性 6OREF+2IMPR+Float等、0OREF入边闭包12、EXE vtable 0xe7ed90→TMountainLabelInstance update 0xe7f9e0 距离6000–
323. `TMouvementHandler_BarycentreModuleDescriptor` — 移动处理器·重心模块描述符 · other — → user 档案已验收：深（唯一#114242 仅ControllerName=MouvementHandlerController、唯一挂点TUniteDescriptorBarycentre#114238.Modules[3]直挂、EXE TMou
324. `TNewObjectiveManager` — 新目标管理器 · other — → user 档案已验收：深（唯一#113511 仅SceneForCallbacks=IMPR[1] JustAfterShadingScene→scene TScene3D#11、24入边全TGfxDescriptorInfoPanelEtiquet
325. `TOrderDescriptorManager` — 命令描述符管理器 · other — → user 档案已验收：深（唯一#113840 仅OrderDescriptors MapList 13对 Int32→Int32 值全1 key0-7,9-12,15缺8/13/14、0入0出无EXPR、EXE TSingleton 0x204E44
326. `TParamShaderModifier_Constante` — 参数着色器修正器·常量 · other — → user 档案已验收：深（唯一#18517 12属性 11 OREF→#18518–28 AnimatedDescriptor + DeactivateAll... raw45=IMPR $/M3D/Scene/ShootVideoModeDisab
327. `TPathAndArrowSizeMultiplierHelper` — 路径与箭头尺寸倍率辅助 · other — → user 档案已验收：深（唯一#18551 2属性 LineSizeMultiplierParam(0.3,7.0,16000) Vector+HelperVisibility→#18559、17入边 13Path+4ZonePortee、EXE 0
328. `TPathDrawingManager` — 路径绘制管理器 · other — → user 档案已验收：深（唯一#115032 仅PathDrawerBank MapList 1项 direct_path_order→#115039、2入边 TWorldInterface#115030/TPathGroupManager#1151
329. `TPathGroupManager` — 路径组管理器 · other — → user 档案已验收：深（唯一#115102 4属性 HelperVisibility#18559/PathDrawingManager#115032/DistanceSplitCeil0.075/AngleSplitCeil36、0入边2出边闭包1
330. `TPathStateDescriptorStraight` — 路径状态描述符直 · other — → user 档案已验收：深（唯一#115045 仅GradientLength=1000.0、唯一入边#115039.PathStateDescriptor、链PathDrawingManager→direct_path_order、EXE 0xb48
331. `TPointCloudProviderOperatorDesc` — 点云提供者操作符描述 · other — → user 档案已验收：深（唯一#59085 3属性 OperatorId=ShadowPointCloudProvider/PointCloudProvider IMPR95→scene#229 TFromGroundPointCloudProvid
332. `TScriptZoneManagerDescriptor` — 脚本区域管理器描述符 · other — → user 档案已验收：深（唯一#115036 11属性=基类2+自有9、唯一入边TWorldInterface#115030、闭包40、无AreaBlocked只1条ReinforcementLocationFeedback、E-001 AreaMa
333. `TSelectionDisplayOrderWargame` — 选择显示命令战争游戏 · other — → user 档案已验收：深（唯一#115154 top 仅NATOIconOrder 55 TableString、0入0出无EXPR TSingleton 0x1996700 +0x1c、55词与Label.NATOTextureName同词表47在
334. `TSequenceCondition_CmdInDeck` — 序列条件·命令在牌组中 · other — → user 档案已验收：深（零属性#120665 top EXPR Condition_cmd_left、唯一入边And#120533.Condition2、活路径4在途 transition/3策略、语义牌组仍有指挥单位、0出、T-34 0、sche
335. `TSequenceCondition_Or` — 序列条件·或 · other — → user 档案已验收：深（唯一#120516 2属性 Condition1→Compare#120657/Condition2→And#120658、EXPR Condition_Disavantage_To_Advantage_ECO_MODE、3
336. `TShowRoomDeckRuleManager` — 展示厅牌组规则管理器 · other — → user 档案已验收：深（唯一#121517 TSingleton 9属性全填、0入边717出边全1:1 ValComb672→DeckConstraints+45 Modifiers→DeckRulesModifier、DefaultActivat
337. `TShowRoomDeckSerializer` — 展示厅牌组序列化器 · other — → user 档案已验收：深（唯一#122358 11属性全填 TSingleton、0 OREF入边 2481出→2226目标、Otan1499/Pact982键1..n、3上限32/16/5、牌组码26bit槽位表与rd_mod实证、0xc121a0
338. `TShowRoomNdfDeckManager` — 展示厅 NDF 牌组管理器 · other — → user 档案已验收：深（唯一#122357 top TSingleton 仅DecksByNation MapList 2 key（TWargameNationalite 0/1）×3 deck=6 deck、0入0import无EXPR、6目标入
339. `TSoundAndMusicSwitchDescriptor` — 声音与音乐切换描述符 · other — → user 档案已验收：深（唯一#18514 4属性 Acknow#926/SoundServiceVolumes→IMPR $/SoundServiceVolumes/soundServicesVolumesDescriptor→soundservi
340. `TSoundManager` — 声音管理器 · other — → user 档案已验收：深（唯一#18436 仅SoundDescriptors MapList[9]→THudSoundDescriptor #18437–45、2入边 TWorldInterface#115030/EventInfoManager#
341. `TStrategicActionConstantsDescriptor` — 战略动作常量描述符 · other — → user 档案已验收：深（唯一#23 43字段=11行动时长(小时)+6惩罚+情报时长+22 TAreaEffect引用+2颜色+速度、0入边22出边、EXE apply 0xD4C530 61属性18 EXE-only、时长×3600、22 Eff
342. `TStrategicAllianceDescriptionModuleDescriptor` — 战略联盟描述模块描述符 · other — → user 档案已验收：深（唯一#114274 仅ControllerName=AllianceDescriptionController、唯一入边TModularUnit#114263.Modules[0]、世界3 #76 Controllers只有
343. `TStrategicMapAutoResolveCalculatorDescriptor` — 战略地图自动解析计算器描述符 · other — → user 档案已验收：深（唯一#113 7 OREF→TFunctionCall #114–120、0入边闭包94/129边、七公式 Moral/Cohesion/DeckValue×3/TypeValue恒0/SupportBonus/Partia
344. `TStrategicMapZoneManagerDescriptor_MW` — 战略地图区域管理器描述符·MW · other — → user 档案已验收：深（唯一#115089 4属性、0入边 top EXPR、闭包2对象无交集、AreaManagerProxy→IMPR CampagneDynamiqueZoneManagerProxy/scenerydatabaseproxi
345. `TTacticalMapScreenShotGenerationHelper` — 战术地图屏幕射击生成辅助 · other — → user 档案已验收：深（唯一#113869 8属性全填41 import/37 slot 0OREF、EXPR TacticalMapScreenShotGenerationHelper、CameraMoverClient→CameraMoverT
346. `TTargetManagerModuleDescriptor` — 目标管理器模块描述符 · other — → user 档案已验收：深（唯一#81172 仅ControllerName=TargetManagerController、2204入边全公司TUniteDescriptor Modules['TargetManager']（索引2:1917/3:2
347. `TTeamDeckModuleDescriptor` — 队伍牌组模块描述符 · other — → user 档案已验收：深（唯一#114249 仅ControllerName=TeamDeckController、唯一入边TModularUnit#114244.Modules[2]{TeamDeckModule}→#114243、world TG
348. `TTeamStrategicActionModuleDescriptor` — 队伍战略动作模块描述符 · other — → user 档案已验收：深（唯一#114270 仅ControllerName=TeamStrategicActionController、唯一入边TModularUnit#114262.Modules[0]→#114259、world #131 Co
349. `TTextFormatScript` — 文本格式脚本 · other — → user 档案已验收：深（everything唯一#18608 仅Commands 7键=5 UISymbol+2 StyleChange、唯一入边RuseChrono #18595.TFSName、EXE单字段hashmap、全包修正277 TFS
350. `TTypeListForPlane` — 飞机类型列表 · other — → user 档案已验收：深（唯一#115155 仅TypeListForPlane List4 WideString [AirSup,MultFigh,GAA,SEAD]、0入0出无EXPR、四类对应279固定翼 TypeUnitHint Air Su
351. `TUICadreDrawer` — UI框绘制器 · other — → user 档案已验收：深（everything唯一#113605 2属性 CartoucheMaterial→MaterialText_Cartouche.../RenderLayersManager→#113599、唯一入边TMountain#11
352. `TUITacticalShootingCursorResource` — UI战术射击光标资源 · other — → user 档案已验收：深（唯一#115047 29/29 字段全填、唯一入边#115040.CursorResource（选择+生产共用）、E-001 Camera/UILayer/TextureDrawer/TypeFace/DefaultHard
353. `TUITacticalShootingLoSResource` — UI 战术射击视野(LoS)资源 · other — → user 档案已验收：深（唯一#113876 8/8字段、唯一入边#115040.LoSResource（选择/生产共享）、EXE vtable slot7 0x1304240→TTriangleBag 构造、五态颜色映射 state0–4→+0x1
354. `TUIWargame2TacticalShootingFeedbacksResource` — UI战争游戏2战术射击反馈资源 · other — → user 档案已验收：深（唯一#115040 2字段 CursorResource→#115047/LoSResource→#113876、2入边 #115034/#115035共用、EXE vtable slot10 0x1303870 建0xB4
355. `TUIWargameDeckConstraintManager` — UI战争游戏牌组约束管理器 · other — → user 档案已验收：深（唯一#122190 TSingleton 4属性 Country/Coalition/UnitType/Category 全是IMPR slot322–325→components #2371–2374 UI资源、0引用边/
356. `TUnitIdleManagerArtillerieAutoMoteurDescriptor` — 单位待机管理器炮兵自动引擎描述符 · other — → user 档案已验收：深（零属性#59014 top?、251入边全TTurretTwoAxis.UnitIdleManagerDescriptor→172单位251炮塔、TypeUnitValue22/23/26 76/43/46全用、EXE唯一 
357. `TUnitIdleManagerDCADescriptor` — 单位待机管理器防空描述符 · other — → user 档案已验收：深（唯一#59048 5 Float：Spread180/Wait2–4/0.5倍率/VerticalAngleMax10、167入边→157单位167炮塔覆盖全部62 AAA/93-94 AAM、DCA继承WF但俯仰随机抬炮用
358. `TUnitLevelBuildViewDescriptor` — 单位等级建造视图描述符 · other — → user 档案已验收：深（唯一#94082 18/18属性 396B EXPR DefaultUnitLevelBuildViewDescriptor、46入边全TGfxLevelBuildGeoDatabaseModification.Descri
359. `TUniteDescriptorBarycentre` — 单位描述符重心 · other — → user 档案已验收：深（唯一#114238 5属性全填、4模块直挂 Flags[97]/Position#114240/Appearance#114241/Mouvement#114242 无selector、0入边 top EXPR Descri
360. `TUniteDescriptorConstantes` — 单位描述符常量 · other — → user 档案已验收：深（唯一#114243 3 OREF→Team#114244/Alliance#114245/Group#114246、0入边无EXPR TSingleton 0x20349D0、3字段都有读点、闭包37/20类含9 HudSD
361. `TVisibilityRangeContainer` — 可见性范围容器 · other — → user 档案已验收：深（唯一#115031 仅ItemList 4项 IMPR[198,274–276]→$/GFX/Visibility/AllRanges/Zoom1..4→visibility.ndfbin #3/#4/#6/#8、唯一入边T
362. `TVisionCircle3Renderer` — 视野圆3渲染器 · other — → user 档案已验收：深（唯一#18552 top 6/6字段、4入边全TGfxDescriptorPathZonePortee.VisionCircleRenderer→BaseUniteConstantes#18529 4 GfxCercle*、
363. `TWargameDecks` — 战争游戏牌组 · other — → user 档案已验收：深（唯一#121471 2属性 DefaultDeckByNation MapList[2] key 阵营0→#121447 US DEV/1→#121467 Allemagne DEV、DecksByMission MapLi
364. `TWargameEventInfoManagerDescriptor` — 战争游戏事件信息管理器描述符 · other — → user 档案已验收：深（唯一#114252 4属性 ControllerName=EventInfoManagerController/HudSoundManager→#18436/SoundAcknowUnitPriority1/Duration
365. `TWargameGamePhaseDescriptor` — 战争游戏游戏阶段描述符 · other — → user 档案已验收：深（唯一#18572 2属性 GamePhaseType=2/ZoneManagerDescriptor→#18574、唯一入边#18571列表[0]、前向闭包50、vtable槽10 0xC01380 CreatePhase→
366. `TWargameIALogicAccesser` — 战争游戏AI逻辑访问器 · other — → user 档案已验收：深（唯一#115156 top 3 OREF→#115157/#115158/#115159、0入边3出边无EXPR、EXE TSingleton 0x204BA1C、TGameplayServices按模式三选一→0x2032
367. `TWargameInGameLogicIATo3D` — 战争游戏·局内逻辑 AI→3D · other — → user 档案已验收：深（唯一#115157 仅LogicManagerHandler=IMPR[299] $/UI/LogicManagers/InGameLogicManagerHandler→logicmanagers #0 TWargameI
368. `TWargameResourcesAccesser` — 战争游戏资源访问器 · other — → user 档案已验收：深（零属性#20 class8 8B top、0入0出无EXPR、EXE TSingleton 0x0204BC78 有唯一注册属性 CommandPointResource +0x1C 默认0、26处引用=21读+5生命周期、
369. `TWargameShowRoomLogicIATo3D` — 战争游戏展示厅逻辑AI到3D · other — → user 档案已验收：深（唯一#115159 仅LogicManagerHandler=IMPR[301]→$/UI/LogicManagers/ShowRoomLogicManagerHandler→logicmanagers#3、唯一入边#115
370. `TWargameStrategicLogicIATo3D` — 战争游戏战略逻辑AI到3D · other — → user 档案已验收：深（唯一#115158 仅LogicManagerHandler IMPR300→$/UI/LogicManagers/StrategicLogicManagerHandler→logicmanagers#5、唯一入边#1151
371. `TWargameTacticalBattleTeamDescriptionModuleDescriptor` — 战争游戏战术战斗队伍描述模块描述符 · other — → user 档案已验收：深（唯一#114253 仅ControllerName=TeamDescriptionController、唯一入边#114244.Modules[6]{TeamDescription}→#114243、world #63 Co
372. `TWargameTeamProductionModuleDescriptor` — 战争游戏队伍生产模块描述符 · other — → user 档案已验收：深（唯一#114250 仅ControllerName=TeamProductionController、唯一入边#114244.Modules[3]{TeamProductionModule}→#114243、world#63
373. `TWorldConstantes` — 世界常量 · other — → user 档案已验收：深（唯一#115029 5属性全OREF→4 GfxTextDebugLabel #113479/85/95/99 + HelperVisibility#18559、0入边 TSingleton0x2036854、闭包27、EX
374. `TWorldInterface` — 世界界面 · other — → user 档案已验收：深（唯一#115030 class297 top 17/17=11OREF+3Map+2IMPR+1Bool、0入边 EXPR WorldInterface、闭包18364/49类（含18365哨兵口径）、6导入 World3D
375. `TWreckageAndLodSelector` — 残骸与LOD选择器 · other — → user 档案已验收：深（唯一#58999 14属性全填、6档 not5（1,831模板六档+孤儿#114918仅high）、1832入边全Template.Selector、1,829主外观单位+3孤儿、阈值 20000/45000、残骸 1000

## 最近记录

- 2026-12-22 08:47 — TWargameIALogicAccesser → needs_test 档案已验收：深（唯一#115156 top 3 OREF→#115157/#115158/#115159、0入边3出边无EXPR、EXE TSingleton 0x204BA1C、TGameplayServices按模式三选一→0x20327A8、3子对象LogicManagerHandler IMPR299–301→
- 2026-12-22 08:56 — batch47 派工（7 类，最后一批）：TWargameShowRoomLogicIATo3D, TWargameStrategicLogicIATo3D, TWargameTacticalBattleTeamDescriptionModuleDescriptor, TWargameTeamProductionModuleDescriptor, TWorldConstantes, TWorldInterface, TWreckageAndLodSelector
- 2026-12-22 08:47 — TWargameDecks → needs_test 档案已验收：深（唯一#121471 2属性 DefaultDeckByNation MapList[2] key 阵营0→#121447 US DEV/1→#121467 Allemagne DEV、DecksByMission MapList[12] 16B TGUID→11 deck/challenge双GUID、
- 2026-12-22 08:52 — TVisibilityRangeContainer → needs_test 档案已验收：深（唯一#115031 仅ItemList 4项 IMPR[198,274–276]→$/GFX/Visibility/AllRanges/Zoom1..4→visibility.ndfbin #3/#4/#6/#8、唯一入边TWorldInterface#115030.VisibilityRangeZoo
- 2026-12-22 08:56 — TWargameShowRoomLogicIATo3D → needs_test 档案已验收：深（唯一#115159 仅LogicManagerHandler=IMPR[301]→$/UI/LogicManagers/ShowRoomLogicManagerHandler→logicmanagers#3、唯一入边#115156.ShowRoomLogicIATo3D、handler #3→#1 Ou
- 2026-12-22 08:58 — TWargameStrategicLogicIATo3D → needs_test 档案已验收：深（唯一#115158 仅LogicManagerHandler IMPR300→$/UI/LogicManagers/StrategicLogicManagerHandler→logicmanagers#5、唯一入边#115156.StrategicLogicIATo3D、handler #5→#1 Ou
- 2026-12-22 09:00 — TWorldConstantes → needs_test 档案已验收：深（唯一#115029 5属性全OREF→4 GfxTextDebugLabel #113479/85/95/99 + HelperVisibility#18559、0入边 TSingleton0x2036854、闭包27、EXE读点+0x1c/+0x2c 仅2个、旧VisibilityRangeInfan
- 2026-12-22 09:01 — TWorldInterface → needs_test 档案已验收：深（唯一#115030 class297 top 17/17=11OREF+3Map+2IMPR+1Bool、0入边 EXPR WorldInterface、闭包18364/49类（含18365哨兵口径）、6导入 World3D/PositionEventsManager/3伤害死亡Map/Fleche_O
- 2026-12-22 09:02 — TWargameTacticalBattleTeamDescriptionModuleDescriptor → needs_test 档案已验收：深（唯一#114253 仅ControllerName=TeamDescriptionController、唯一入边#114244.Modules[6]{TeamDescription}→#114243、world #63 Controllers[9]→#73 与 #131 Controllers[0]→#
- 2026-12-22 09:03 — TWargameTeamProductionModuleDescriptor → needs_test 档案已验收：深（唯一#114250 仅ControllerName=TeamProductionController、唯一入边#114244.Modules[3]{TeamProductionModule}→#114243、world#63 Controllers[5]→#69、EXE工厂0xc1ca10 vtable
- 2026-12-22 09:05 — TWreckageAndLodSelector → needs_test 档案已验收：深（唯一#58999 14属性全填、6档 not5（1,831模板六档+孤儿#114918仅high）、1832入边全Template.Selector、1,829主外观单位+3孤儿、阈值 20000/45000、残骸 10000/25000、OptionalLimit→IMPR $/GraphicOpti
- 2026-12-22 09:12 — 收尾：375/375 深度档案已验收（268 确定/105 推测/2 不确定）；2869 实验 2868 not_run+1 passed；全部 needs_test → needs_user，写 DEEP_NEEDS_USER.md 与 DEEP_FINAL_REPORT.md；定时任务停用。
