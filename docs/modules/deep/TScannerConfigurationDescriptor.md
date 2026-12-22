# TScannerConfigurationDescriptor · 观瞄配置表（深度档案）

> 状态 **needs_test** · 置信度 **确定**  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TScannerConfigurationDescriptor.json](../../../data/modules/deep/TScannerConfigurationDescriptor.json) · 作者 deep-scannerconfig · 2026-12-21

**置信度说明：** 99 实例、11 个声明属性、全部入边/覆盖、数值分布与 T-34 全值是全库重算的确定事实；距离换算（×7/520）、强度=档位、字段用途有 Toolkit/社区/RTTI 支撑。运行时细节（UnitType 的分派语义、缺省/0 的 fallback、强度档位到卡面文字的阈值、公式）尚未实机验证，见 open_questions 与 tests（全部 not_run）。

## 1. 一句话 & 它做什么

**单位的观瞄参数卡：PorteeVision / DetectionTBA / PorteeVisionTBA / SpecializedDetections 决定“看多远”，OpticalStrength / OpticalStrengthAltitude / SpecializedOpticalStrengths / OpticalStrengthAntiradar 决定“光学检定多强”。全库 99 个实例，全部有单位引用（98 个 TModuleSelector.Default + 2 条 TUniteDescriptor 直挂），覆盖 2,229 个单位。它不负责识别掷骰（TModernWarfareScannerModuleDescriptor），也不存隐蔽（TVisibilityModuleDescriptor）。**

TScannerConfigurationDescriptor 是 ScannerConfigurationController 的纯数值描述符（无任何 ObjectReference 出边），在单位 Modules['ScannerConfiguration'] 槽里被消费。它按目标/平台口径给出：地面视野 PorteeVision；低空/直升机探测 DetectionTBA（TBA=très basse altitude，旧文档的“对空”是泛称，不等于固定翼）；对空/空中光学强度 OpticalStrengthAltitude；地面光学强度 OpticalStrength；对固定翼(4)和舰船(6)的覆盖距离 SpecializedDetections、对舰光学强度 SpecializedOpticalStrengths；以及 SEAD 对雷达辐射源的反雷达强度 OpticalStrengthAntiradar。消费链：unit.Modules['ScannerConfiguration'] → TModuleSelector（ControllerName='ScannerConfigurationController'）→ Default，或直接指向描述符；全库 98 个 selector Default 与 2 条直挂，覆盖 2,204 个 TUniteAuSolDescriptor + 25 个 TUniteDescriptor（23 个 FOB + 2 个 FakeTarget）。它只回答“单位能看多远/多强”，识别概率与间隔在 TModernWarfareScannerModuleDescriptor.VisibilityRollRule，隐蔽倍率在 TVisibilityModuleDescriptor.UnitStealthBonus。RTTI 显示两个 Specialized 表实际是 TFastHashMap<TVisionUnitType,float>，而 UnitType 也声明为 TVisionUnitType::Type 字段（re_rtti.txt:7576-7584），证实这些整数共用一套视觉类型枚举；但枚举完整成员没有公开定义。

### 通道速览（字段用途来自 Toolkit/社区；运行时细节仍待测）

| 目标/用途 | 距离字段 | 强度字段 | 说明 |
|---|---|---|---|
| 地面 | `PorteeVision` | `OpticalStrength` | 原始距离 ×7/520→米；强度为档位 |
| 低空 / 直升机 | `DetectionTBA`（探测）；`PorteeVisionTBA`（视距，仅空中平台写） | `OpticalStrengthAltitude`（Air detection 面板） | TBA=très basse altitude；旧文“对空”不精确 |
| 固定翼 | `SpecializedDetections[4]` | `OpticalStrengthAltitude` | 原版固定翼配置的 `SpecializedDetections[4]` 恒 2340000=31500m |
| 舰船 | `SpecializedDetections[6]` | `SpecializedOpticalStrengths[6]` | 只有键 6 的强度表；仅 4 个两栖 UnitType=6 对象未写 |
| 雷达辐射源（SEAD） | —（见 open_questions） | `OpticalStrengthAntiradar` | 只在 10 个描述符/21 个单位出现 |

> 备注：`PorteeVisionTBA` 与 `OpticalStrengthAltitude` 到底服务哪些通道，静态数据不能钉死（见 §10）。

## 2. 怎么用 / 怎么改

1) 先按平台/角色选原版模板（99 个实例全部被至少 1 个单位引用，62 个共享）。T-34 用 #36337（24 单位）；重型/主战另见 #34722（125 单位；OS 80/OSA 20）；最通用的地面配置 #34471（362 单位；OS 80/OSA 40）；步兵/轻载#34668（280；60/20）；炮兵 #34425（208；40/10）；侦察 #34559（92；170/40）；防空 #34444（101；60/250，SD{4}=780000）/#34606（56；60/120，SD{4}=780000）；固定翼 #45202（123；OSA 150、无 OS，SD{4}=2340000 =31500m）；直升机 #43704（137；OS 60/OSA 80，PVTBA 364000、UnitType 不写）；舰船 #43441（3；OS 120/OSA 120，PV 364000，SD{4}=780000）；SEAD #45520 或 #46201（OpticalStrengthAntiradar 500）；FOB #47206 是只有 ControllerName 的占位对象；FakeTarget #113843 只有 ControllerName+_ShortDatabaseName。
2) NDF 改法（以 T-34 为例）：先 clone 描述符 #36337；再 clone 它的 TModuleSelector #22899（ControllerName='ScannerConfigurationController'、Selection=[#34407]、Default=#36337），把新 selector.Default 指向新描述符，再把目标 unit.Modules['ScannerConfiguration'] 改成新 selector。不要只改 #36337：它被 24 个单位经同一个 #22899 共享。若只想改 1 个单位却改了共享 selector.Default，也会同时改到 24 个。Selection 的 filter #34407（ParamId 11 == 1）是共享对象，克隆 selector 时保留该引用即可，不要原地改。
3) /unit（project.json 扁平模型）：T-34 的 ScannerConfiguration link 是 default=tscannerconfigurationdescriptor_36337、selection=[tmoduleselectorfilter_34407]，selector 被展平成 link（没有 TModuleSelector 对象）。用 clone_module 得到 tscannerconfigurationdescriptor_<new>，用 set_prop 改它；之后必须把该 unit 的 ScannerConfiguration link 的 default 改指 clone（或给该单位重接模块），否则克隆件没人引用。
4) 写值：距离 raw = 米 × 74.285714（= m × 520/7）；3500m→260000、4900m→364000、5600m→416000、14000m→1040000。强度不是距离，是档位：地面/舰船常用 40/60/80/120/170/220；固定翼空中强度 150/300/450/900。SpecializedDetections 写 {4: … , 6: …}，SpecializedOpticalStrengths 原版只写 {6: …}（/unit 用 map 语法如 [[4,416000.0],[6,1040000.0]]）；数值同样换算距离。要“清空该通道”在原版是以显式 0 覆盖（Toolkit），要“回退”则删键（未实测）。
5) 配套和校验：ControllerName 恒为 'ScannerConfigurationController'，且要与 selector.ControllerName 一致；unit.Modules 的键名是 'ScannerConfiguration'（不是 controller 名）。保留该 selector 的条件（T-34 是 P11=1；FOB 的 #34311 用 OR(1,2)）；不要动共享 filter #34407/#34410。改完在 /unit 点“校验”，再进遭遇战看视野圈/探测距离；依赖本类的 TModernWarfareScannerModuleDescriptor（#34426）和 TVisibilityModuleDescriptor（#34418）通常不用跟着改。

## 3. 11 个声明属性（全部覆盖）

### 1. `ControllerName` · TableString

- **含义**：模块分派键：必须为 'ScannerConfigurationController'，并与消费它的 TModuleSelector.ControllerName 一致；不是单位 Modules 的 key（key 是 'ScannerConfiguration'）。没有独立 controller 对象，引擎按字符串找到对应 controller。
- **典型值**：99/99，唯一值 'ScannerConfigurationController'；98 个 selector 的 ControllerName 也全是它。T-34 selector #22899。
- **怎么改 / 坑**：克隆时照抄；selector、描述符两处必须同名。不要改成 'ScannerController'（那是识别模块 TModernWarfareScannerModuleDescriptor 的 controller）。

### 2. `UnitType` · Int32

- **含义**：视觉平台/观察类型（RTTI: TPropertyFastAndDumbReadWriteField<TVisionUnitType::Type>；同一个 TVisionUnitType 枚举也用于 Specialized 表的键）。数据交叉：1=地面平台 1,626 单位、4=固定翼 279 单位、6=舰船 32 + 2 艘 Barge + 2 个 ProtoBatal 共 36 单位；不写的有 288 单位（全部 262 架直升机、23 FOB、2 FakeTarget、Unit_Trabant01）。不是 TTypeUnitModuleDescriptor.TypeUnitValue（T-34 的 TypeUnitValue=4，而本字段=1），不是 Factory，也不是战斗目标通道。
- **典型值**：41 个实例=1（1,626 单位）；20 个=6（36 单位）；17 个=4（279 单位）；21 个未写（288 单位）。T-34=1。
- **怎么改 / 坑**：抄同角色模板；不要把 T-34 的 TypeUnitValue=4 当成这里的 4，也不要给直升机补 1。未写不等于 0，默认行为未知。改它/删它/添枚举外的数没有原版样本（见 TS5）。

### 3. `DetectionTBA` · Float32

- **含义**：低空/直升机探测距离输入（Toolkit: low-altitude detection；贴吧教程：622 发现直升机；WARNO 数据字典也称直升机探测）。不是固定翼探测；原始值 ×7/520 = 名义米（÷74.285714）。
- **典型值**：97/99；364000→4900m×78、416000→5600m×18、624000→8400m×1（HEMTT_E3 #113411）。缺 FOB #47206、FakeTarget #113843（25 单位）。T-34=364000→4900m；按覆盖单位：4900m 1,941、5600m 262、8400m 1、未写 25。
- **怎么改 / 坑**：米 × 74.285714 写回（4900m=364000）。不要写 4900。它只是距离输入；改它不会改面板的光学档位文字（那是 OpticalStrengthAltitude），也不一定改 SpecializedDetections 的覆盖值。

### 4. `PorteeVision` · Float32

- **含义**：对地/通用视野（spotting）距离输入；原始值 ×7/520 = 名义米。它是“看”的距离，不是保证在任何地形/隐蔽下都能发现的硬阈值。
- **典型值**：97/99；260000→3500m×70、364000→4900m×19、312000→4200m×2、338000→4550m×2、390000→5250m×2、416000→5600m×2；最小 3500、最大 5600、中位 3500m。缺 FOB #47206、FakeTarget #113843。T-34=260000→3500m。
- **怎么改 / 坑**：米 × 74.285714 写回；原版值都是 520 的倍数。它只改视野距离；光学强度是独立档位，SpecializedDetections 的 4/6 值也是独立覆盖。固定翼配置多为 260000（3500m），也有 338000/364000/390000/416000；它们都另有 PVTBA=364000。

### 5. `OpticalStrength` · Float32

- **含义**：对地光学强度（档位，不是米/半径）：Toolkit 称“higher strength helps pass the optical detection check”。全库只取 40/60/80/120/170/220；社区（WARNO 数据字典；贴吧阈值）对应 Bad / Mediocre / Normal / Good / Very Good / Exceptional（贴吧：60–80 适中、121–170 极佳、171–220 非凡）。本作卡面文字映射未实机确认。
- **典型值**：78/99；60×21、120×19、80×17、170×11、40×5、220×5（描述符数）；按覆盖单位：60→791、80→573、40→240、170→145、120→115、220→34、未写 331。缺 21 个描述符/331 单位：全部 17 个固定翼配置（279）、#43749（26 辆运输直升机）、#113411（1）、#47206（23）、#113843（2）。T-34=40（最低档）。
- **怎么改 / 坑**：填离散档位，不要填米或百分比。T-34 40→220 应提高通过光学检定的概率/速度，而不是把 3500m 视野线性变 7 倍（TS4）。固定翼本来没有它：拿飞机模板做地面单位必须补；反之地面模板进飞机也不能直接搬 40 这种小值当空情强度。

### 6. `OpticalStrengthAltitude` · Float32

- **含义**：对空/空中光学强度档位。AWACS 项目实测：游戏面板 'Air detection' 的等级取 OpticalStrengthAltitude，不是探测距离（AWACS.md:48-50、2026-12-10-awacs.md:50-51）。固定翼用 150/300/450/900，社区（Pijove）记 150=Good、300=Very Good、450=Exceptional，900 为截击机级“Exceptional+”（F-14/MiG-31）；地面/直升机/舰船是另一套 10–250 的取值，档位边界未建立。
- **典型值**：95/99；40×27、80×14、20×11、120×8、170×8、150×7、300×5、250×4、450×4、10×3、160×3、900×1。缺 4 个描述符/52 单位：#43749（26）、#113411（1）、#47206（23）、#113843（2）。T-34=20。17 个固定翼配置（279 单位）全部写它且全部没有 OpticalStrength；值只取 150/300/450/900。
- **怎么改 / 坑**：防空/空空面板的 'Air detection' 看这个，不是 DetectionTBA。改档位后观察卡面文字+实测（TS4）。不要给地面车随意填 450/900 这类固定翼值。17 个固定翼配置没有地面 OpticalStrength，不是遗漏而是原版惯例。

### 7. `SpecializedDetections` · MapList<tVisionUnitType, Float32>

- **含义**：按目标类型的探测距离覆盖表（原始值，×7/520→米）。原版只有键 4=固定翼飞机、6=舰船；与 WEAPON_TARGET_SYSTEM 的“战斗目标通道”编号不是一套（那里 6=弹丸，rd_mod 明确警告）。Toolkit：per-target-type overrides；zero can override normal range。
- **典型值**：96/99；94 个同时有 {4,6}，2 个只有 {4}（#43378 Barge×2、#43593 ProtoBatal×2）。缺 3/26 单位：#42122 Trabant01、#47206、#113843。键4：416000→5600m×53、780000→10500m×20、2340000→31500m×17、520000→7000m×5、624000→8400m×1（全部 17 个固定翼配置都是 2340000）。键6：1040000→14000m×79、520000→7000m×12、364000→4900m×2、416000→5600m×1。T-34={4:416000→5600m, 6:1040000→14000m}。
- **怎么改 / 坑**：MapList 写键值对（4 固定翼 / 6 舰）。要关闭该通道写 0 会“覆盖为 0 范围”而不是删除；不写才回退（Toolkit 说明；未见本作实测）。数值同样 ×7/520。不要加原版没有的键（3/5/…）；不要把战斗目标枚举的 6 当舰船套进来。

### 8. `SpecializedOpticalStrengths` · MapList<tVisionUnitType, Float32>

- **含义**：按目标类型的光学强度覆盖表；原版只出现键 6=舰船（即对舰/对海光学强度档位）。取值集合与 OpticalStrength 相同：0/40/60/80/120/170/220。
- **典型值**：93/99，全部只有 {6:…}。60×33、80×16、120×13、170×11、220×10、40×8、0×2。缺 6/34 单位：#42122、#43378（2）、#43481（4：LCM_8/LCU1610/Muna/Type_068_Yuqing）、#43593（2）、#47206（23）、#113843（2）。显式 0 两例：#43749（26 架运输直升机）与 #113411 HEMTT_E3（1 辆）。T-34={6:40}。
- **怎么改 / 坑**：只有键 6 有原版样本。0 是显式零强度（有 2 个原版样本），不是省略；省略的回退语义未知。它不一定等于 OpticalStrength（41/93 相等，其余不同，如 #43441 地面 120、对舰 220）。要调对舰光学强度才改这里；不要发明键 4 的强度样本。

### 9. `PorteeVisionTBA` · Float32

- **含义**：低空/直升机视野距离（Toolkit: normal / low-altitude vision；贴吧：695 直升机视野范围）；原始值 ×7/520→米。数据上只由空中平台写：全部 17 个固定翼 + 18 个直升机描述符（541 单位），且恒 364000→4900m；所有地面/舰船/建筑/Fake 都不写。
- **典型值**：35/99（=17 固定翼 + 18 直升机），541 单位，唯一值 364000=4900m；其余 64 个描述符未写（1,688 单位）。T-34 未写。
- **怎么改 / 坑**：不要把它和 DetectionTBA（探测）混淆；它看起来是空中平台看的低空/直升机视距，原版固定 4900m。给地面配置加它/给空中配置删它 0 个原版样本（TS6）。同样的 ×7/520 换算。

### 10. `OpticalStrengthAntiradar` · Float32

- **含义**：反雷达/反辐射光学强度（对雷达辐射目标的专用探测强度）。Toolkit：Specialized detection strength for eligible radar-guided targets；rd_mod：SEAD 需要平台 ScannerConfiguration.OpticalStrengthAntiradar，只有反辐射弹本身并不自动具备对雷达未知目标的搜寻表现。
- **典型值**：10/99；21 个单位：8 个描述符/19 架 SEAD 固定翼 = 500；2 个描述符/2 架 SEAD 直升机 = 300（#43846 Unit_AH1W_Super_Cobra，#44322 Unit_Ka_52_URSS）。其余 89 个描述符/2,208 单位未写。T-34 未写。
- **怎么改 / 坑**：只给 SEAD/反辐射平台配；原版飞机 500、直升机 300。不要当武器射程或 ECCM。反辐射弹在别处（TAmmunition/MissileDescriptor）；rd_mod 的实战文档说明只给武器不够，需本字段。删它/改 0 的后果待 TS7。

### 11. `_ShortDatabaseName` · TableString

- **含义**：可选内部短名/调试显示名；不是引用，不参与运行。
- **典型值**：1/99：仅 #113843（两个 FakeTarget 的占位扫描器）写了 'ScannerConfigurationDescriptor'。T-34 未写。schema_reference 的 samples 显示 '29533'，那是原始 string 索引；该索引 29533 解码就是 'ScannerConfigurationDescriptor'。
- **怎么改 / 坑**：可省略；克隆时加上便于识别，不改变行为。不要和 ControllerName 或模块键混。

## 4. 关系

- **references（出边）**：`[]`（无 ObjectReference——纯数值/映射表，是叶子模块）。
- **referenced_by（直接入边）**：`TModuleSelector、TUniteDescriptor`（98 个 TModuleSelector.Default + 2 条 TUniteDescriptor.Modules 直挂）。
- **transitively_used_by（间接）**：`TUniteAuSolDescriptor` 等（经 Modules → TModuleSelector 的 2,227 个单位 = 2,204 个 TUniteAuSolDescriptor + 23 个 FOB 的 TUniteDescriptor；另有 2 个 FakeTarget 直挂本类）。
- **in_t34**：

  Unit_T34_85M #19914（TUniteAuSolDescriptor）的 Modules 第 17 条 key='ScannerConfiguration' → TModuleSelector #22899（ControllerName='ScannerConfigurationController'；Selection=[#34407] → condition #47302 = ParamEquals_Integer(ParamId=11, ParamValue=1)，filter 不带 Descriptor；Default=#36337）→ TScannerConfigurationDescriptor #36337。
  #36337 全值：ControllerName='ScannerConfigurationController'；UnitType=1；PorteeVision=260000.0（3500 m）；DetectionTBA=364000.0（4900 m）；OpticalStrength=40.0；OpticalStrengthAltitude=20.0；SpecializedOpticalStrengths=[[6,40.0]]；SpecializedDetections=[[4,416000.0],[6,1040000.0]]；未写 PorteeVisionTBA、OpticalStrengthAntiradar、_ShortDatabaseName。换算：SpecializedDetections[4]=5600m、[6]=14000m。
  共享：同一描述符经同一 selector #22899 被 24 个单位引用：Unit_Charioteer、Unit_FlammPz_TO55、Unit_Kpz_T55A、Unit_M325_NumNum、Unit_M47_Paton、Unit_M47_Patton_ITA、Unit_PT76B_Yug、Unit_T34B、Unit_T34_85M、Unit_T34_85M1、Unit_T55A、Unit_T55L、Unit_T55_Fin、Unit_TO55、Unit_TO55_NK、Unit_T_34_NK、Unit_T_34_URSS、Unit_Type_59_IIA_CHI、Unit_Type_59_I_CHI、Unit_Type_59_NK、Unit_Type_69_IIA_CHI、Unit_cz_T55A、Unit_cz_TO55、Unit_pol_TO55。T-34 自己的 TTypeUnitModuleDescriptor.TypeUnitValue=4，与本表 UnitType=1 不是同一个枚举。

## 5. 坑（必读）

- 99/99 个实例都有入边，37 个只服务 1 个单位、62 个共享（最多 #34471=362 单位，#34668=280，#34425=208，#45202=123）。T-34 的 #36337 与 selector #22899 同被 24 单位共用；原地改任一个都会波及其他 23 个。NDF 里要同时克隆描述符和 selector；/unit 里 clone module 后必须把 unit link 的 default 指向克隆件。
- 距离换算：raw × 7/520 = 米（即 ÷74.285714）；raw = 米 × 74.285714。260000→3500m、364000→4900m、416000→5600m、1040000→14000m。原版距离全为 520 的倍数。不要直接填 3500/4900 这种“米”。
- 光学强度不是距离也不是半径：OpticalStrength / OpticalStrengthAltitude / SpecializedOpticalStrengths 是档位值，不能与米互换，也不是线性倍率（T-34 OpticalStrength 40→220 不应指望 3500m 视野 ×5.5）。ResidentMario 的旧导出把 OpticalStrengthAir/Ground 写成“meter radius”，与 Toolkit + AWACS 实测相冲突，不能采用。
- TBA 不是“所有空中”：DetectionTBA 是低空/直升机探测距离，PorteeVisionTBA 是低空/直升机视野距离，固定翼的专用检测主要看 SpecializedDetections[4]（键 4=固定翼）。不要沿用旧文档的“对空探测/对空视野”来推断键的用途。
- Specialized 映射的键属于 TVisionUnitType 枚举（RTTI），不是战斗目标通道：4=固定翼、6=舰船；而 rd_mod 的 WEAPON_TARGET_SYSTEM 里战斗目标 6=弹丸。SpecializedDetections 只有 4/6，SpecializedOpticalStrengths 只有 6；不要照搬另一套编号，也不要新增样本外的键。
- SpecializedDetections 的值 0 是“覆盖为 0 范围”（Toolkit 明说 zero can override normal range），不是删除/默认；不写才可能回退。SpecializedOpticalStrengths 也有两个原版显式 {6:0}（#43749 26 架运输直升机、#113411 HEMTT_E3）。字段缺失、0、与未写三者的精确 fallback 都未实机验证。
- UnitType 不是 TTypeUnitModuleDescriptor.TypeUnitValue：T-34 的 TypeUnitValue=4，而 scanner.UnitType=1；也不是 Factory/卡组分类。数据：UnitType=1→1,626 地面单位（41 描述符）；4→279 固定翼（17）；6→32 舰船 + Barge×2 + ProtoBatal×2（20）；未写→288（全部 262 直升机 + 23 FOB + 2 FakeTarget + Trabant01；21 描述符）。不要给直升机补 1。
- 98 个 selector 都带条件：97 个走共享 filter #34407（Condition #47302: ParamId=11, ParamValue=1）；只有 FOB selector #34311 走 #34410（Condition #47305 OR(11=1,11=2)）。这 98 个选择器所用的 filter 都不带 Descriptor 覆盖（只有这两个共享 filter 对象）。T-34 #22899 也是 P11=1。不要原地改共享 filter；克隆 selector 要保留 Selection。模块只在对应上下文出现（1 与 2 的场景含义仍见 TModuleSelector 未决项）。
- 原版有意义的缺省/占位：FOB #47206 只有 ControllerName（23 单位）；FakeTarget #113843 只有 ControllerName+_ShortDatabaseName（2 单位）；#43749 运输直升机 26 单位既无 OpticalStrength 也无 OpticalStrengthAltitude 与 UnitType；#113411 HEMTT_E3 无两种光学强度；#42122 无 UnitType 与两张 Specialized 表。不要把这些当作“0 距离/0 强度”来抄，也不要无脑补齐。
- OpticalStrengthAltitude 决定面板 'Air detection' 的文字等级（AWACS 实测），只改 PorteeVision/DetectionTBA 不会改档位文字。固定翼 150/300/450/900 的社区映射比地面六档更粗（150 Good/300 Very Good/450 Exceptional，900 是“Exceptional+”），地面/舰船/直升机的档位阈值没有验证。
- OpticalStrengthAntiradar 只在 10 个描述符、21 个单位出现（19 架固定翼=500，AH1W Super Cobra/Ka-52=300）；rd_mod 说只有反辐射弹不能自动获得雷达目标搜索表现。它不是武器射程、不是 ECCM，也不是“反辐射免疫”。
- schema_reference 的 _ShortDatabaseName.samples 是原始索引 '29533'，不是值；解码为 'ScannerConfigurationDescriptor'（唯一写入者 #113843）。
- 不要与相邻类混淆：识别概率/间隔/识别距离在 TModernWarfareScannerModuleDescriptor→TModernWarfareVisibilityRollRule；隐蔽乘数在 TVisibilityModuleDescriptor.UnitStealthBonus。三者覆盖同一批 2,229 个单位（本类覆盖 2,204 TUniteAuSolDescriptor + 23 FOB + 2 FakeTarget）。rd_mod 的 DATALINK 记录“只增加 ScannerConfiguration 不会供眼”：非普通团队单位（如弹药）还要注册可见性/扫描链才有效。

## 6. 证据（全库重算 + 文档/社区）

- 全库重算（data/ndf/everything.ndfbin，Build 131544，375 类 / 126,019 对象）：TScannerConfigurationDescriptor 99 个（类索引 108）。11 个声明属性及出现次数：ControllerName 99、UnitType 78、DetectionTBA 97、PorteeVision 97、OpticalStrength 78、OpticalStrengthAltitude 95、SpecializedOpticalStrengths 93、SpecializedDetections 96、PorteeVisionTBA 35、OpticalStrengthAntiradar 10、_ShortDatabaseName 1；与 schema_reference.json / class_schema_all.json 一致。属性 id 依次 621/622/623/624/625/626/627/628/697/702/1527。
- 入边（全部对象 ObjectReference 递归扫描）：100 条 = 98 个 TModuleSelector.Default（ControllerName 全部 'ScannerConfigurationController'，98 个 selector 与 98 个描述符 1:1）+ 2 条 TUniteDescriptor.Modules 直挂（FakeTargetInGeoDB #114260、FakeTargetForShowRoom #115169 → 同一 #113843）。99/99 个描述符有入边；98 个仅经 selector，1 个（#113843）仅直挂；无其它类别引用。
- 覆盖：2,229 个不同单位 = 2,204 个 TUniteAuSolDescriptor + 25 个 TUniteDescriptor（23 个 FOB + 2 个 FakeTarget）；2,227 个单位的 Modules['ScannerConfiguration'] 指 TModuleSelector，2 个直指描述符 #113843。每个描述符至少覆盖 1 个单位（99/99），单位覆盖次数总和 = 2,229（无重复计数）。
- 单位覆盖直方图（描述符数 × 每个描述符覆盖单位数）：1×37、2×14、3×9、4×7、5×4、6×3、7/9/10/11/14 各 1、16×2、23×2、24/26/46/49/56/65/70/92/101/123/125/137/178/208/280/362 各 1；即 37 个仅 1 单位，62 个共享。Top 16（累计 1,942/2,229）：#34471 362、#34668 280、#34425 208、#34700 178、#43704 137、#34722 125、#45202 123、#34444 101、#34559 92、#34659 70、#45314 65、#34606 56、#34879 49、#45383 46、#43749 26、#36337 24。
- 模板取值（用于核对角色）：#34471 362单位 UT1 PV260000 DT364000 OS80 OSA40 SD{4:416000,6:1040000} SOS{6:80}；#34668 280 UT1 260000/364000 60/20 同SD SOS60；#34425 208 UT1 260000/364000 40/10 同SD SOS40；#34700 178 UT1 260000/364000 60/40 同SD SOS60；#43704 137 直升机 UT未写 260000/416000 PVTBA364000 60/80 同SD SOS60；#34722 125 UT1 260000/364000 80/20 同SD SOS80；#45202 123 固定翼 UT4 260000/364000 PVTBA364000 OS无 OSA150 SD{4:2340000,6:520000} SOS{6:60}；#34444 101 UT1 260000/364000 60/250 SD{4:780000,6:1040000} SOS60；#34559 92 UT1 260000/364000 170/40 SD{4:416000,6:1040000} SOS170；#45314 65 固定翼 UT4 260000/364000 OSA300 SD{4:2340000,6:520000}。
- T-34：Unit_T34_85M #19914 → Modules 中 key='ScannerConfiguration' 的值 #22899（TModuleSelector）→ Default #36337。selector #22899 的 Selection=[#34407]，#34407 的 Condition=#47302：ParamId=11, ParamValue=1；无 Descriptor。全值：#36337={ControllerName:'ScannerConfigurationController', UnitType:1, PorteeVision:260000.0, DetectionTBA:364000.0, OpticalStrength:40.0, OpticalStrengthAltitude:20.0, SpecializedOpticalStrengths:[[6,40.0]], SpecializedDetections:[[4,416000.0],[6,1040000.0]]}，无 PVTBA/Antiradar/_ShortDatabaseName。
- #36337 的 24 个单位：Unit_Charioteer、Unit_FlammPz_TO55、Unit_Kpz_T55A、Unit_M325_NumNum、Unit_M47_Paton、Unit_M47_Patton_ITA、Unit_PT76B_Yug、Unit_T34B、Unit_T34_85M、Unit_T34_85M1、Unit_T55A、Unit_T55L、Unit_T55_Fin、Unit_TO55、Unit_TO55_NK、Unit_T_34_NK、Unit_T_34_URSS、Unit_Type_59_IIA_CHI、Unit_Type_59_I_CHI、Unit_Type_59_NK、Unit_Type_69_IIA_CHI、Unit_cz_T55A、Unit_cz_TO55、Unit_pol_TO55。selector #22899 的入边也是这 24 个单位。
- PorteeVision：97 个，分布 260000×70、364000×19、312000×2、338000×2、390000×2、416000×2 → 3500/4900/4200/4550/5250/5600 m（别为 70/19 等描述符数）。DetectionTBA：97 个，364000×78、416000×18、624000×1 → 4900/5600/8400m（624000 只属 #113411 HEMTT_E3）。两者都只在 #47206 与 #113843 缺失（共 25 单位）。
- PorteeVisionTBA：35 个描述符 / 541 单位，全部为 364000（4900m）；恰好=全部 17 个固定翼配置（279 单位）+全部 18 个直升机配置（262 单位），其它描述符均无。按单位覆盖：有 541、无 1,688。
- OpticalStrength：78 个，40×5、60×21、80×17、120×19、170×11、220×5；T-34=40。缺 21 个/331 单位：全部 17 个固定翼配置（279）、#43749（26）、#113411（1）、#47206（23）、#113843（2）。OpticalStrengthAltitude：95 个，10×3、20×11、40×27、80×14、120×8、150×7、160×3、170×8、250×4、300×5、450×4、900×1；缺 4 个/52 单位：#43749（26）、#113411（1）、#47206（23）、#113843（2）。固定翼 17 个配置（279 单位）的 OSA 只取 150/300/450/900。
- OpticalStrengthAntiradar：10 个描述符 / 21 单位。500 的 8 个描述符覆盖 19 架固定翼：#45255(4: A4N Ayit、EF-101B、F-5A PUFF、Su22M4P_Fitter)、#45487(1: Cheetah D)、#45511(1: EA-6B)、#45520(1: EF-111A Raven)、#45882(2: Kurnass 2000、Sea Harrier FA.2)、#45939(1: F-4G Wild Weasel)、#46201(5: JH-7A、MiG-25、KF-16C、Tornado ECR×2)、#46224(4: Jaguar A、Su-22M、Su-24、Su-7B)。300 的 2 个描述符：#43846 Unit_AH1W_Super_Cobra、#44322 Unit_Ka_52_URSS。
- SpecializedDetections：96 个描述符。键 4 共 96 个值：416000×53、780000×20、2340000×17、520000×5、624000×1；键 6 共 94 个：1040000×79、520000×12、364000×2、416000×1。仅有键 4 的 #43378（Barge_OTAN/PACT）与 #43593（ProtoBatal_OTAN/PACT）。17 个固定翼配置全部是键 4=2340000（31500m）。缺 3 个/26 单位：#42122、#47206、#113843。
- SpecializedOpticalStrengths：93 个，全部只有键 6：60×33、80×16、120×13、170×11、220×10、40×8、0×2（0 是 #43749 与 #113411，合计 27 单位）。缺 6 个/34 单位：#42122、#43378(2)、#43481(4)、#43593(2)、#47206(23)、#113843(2)。例：#34471 OS80/SOS[6]80；#43441 OS120/SOS[6]220；#43704 OS60/SOS[6]60；#34425 OS40/SOS[6]40。
- UnitType 交叉（按覆盖单位）：1=1,626 个地面单位（UnitMovingType 1 步兵 372、2 轮式重 49、3 轮式 292、5 履带 516、7 轮式两栖 141、8 履带两栖 256；含 HEMTT_E3），41 个描述符；4=279 个固定翼（全部 UnitMovingType 6），17 个描述符；6=36 个（32 艘 UnitMovingType 9 舰船 + Barge_OTAN/PACT 2 + ProtoBatal_OTAN/PACT 2，UnitMovingType 7/8），20 个描述符；未写=288（262 直升机 + 23 FOB + 2 FakeTarget + Unit_Trabant01），21 个描述符。
- 按站点原版 selector 的条件：98 个使用扫描器的 selector 中 97 个 Selection = 一个共享 filter #34407（condition #47302，ParamId 11==1）；只有 #34311（Default=#47206 FOB）使用 #34410（condition #47305 = OR(#47302, #47303)，即 11∈{1,2}）。这些选择器用到的 2 个共享 filter 都不带 Descriptor。项目 /unit 的 project.json 只有 206 个模块，其中 1 个 TScannerConfigurationDescriptor（tscannerconfigurationdescriptor_36337）；T-34 的 ScannerConfiguration link={controller:'ScannerConfigurationController', default:{'$ref':'tscannerconfigurationdescriptor_36337'}, selection:[{'$ref':'tmoduleselectorfilter_34407'}]}，没有 TModuleSelector 对象（已展平）。
- RTTI：re_rtti.txt:7576-7584 有 TScannerConfigurationDescriptor 与其两个 TProperty<TFastHashMap<TVisionUnitType,float>>（对应 Specialized 表）、TPropertyFastAndDumbReadWriteField<TVisionUnitType::Type>。解释：Specialized 表的键类型与 UnitType 的枚举类型一致（TVisionUnitType），不是普通 int/无关枚举；枚举成员名称/数值没有在仓库中定义。
- AWACS 项目实测：rd_mod 的 AWACS.md:48-50 与 development/logs/2026-12-10-awacs.md:50-51 记录（用户先指出面板仍为 Good）——原生面板 'Air detection' 的等级取 OpticalStrengthAltitude，不是最大探测距离；初版只改距离，后来同时增大 OpticalStrengthAltitude 才改到档位文字。可证强度字段与距离字段是两个独立通道。
- 社区/文档：WGRD Mod Toolkit movement-sensors.md:46-57 逐项列出 11 个字段的用途（low-altitude vision, low-altitude detection, optical strength, anti-radar optics, specialized ranges/optics）；values-and-ownership.md:8-19 给出 converted distance = raw/74.2857142857。rd_mod DATA_MODEL.md:191-205 给出四通道表与 ×7/520 换算，并说强度无单位、面板是分档；WEAPON_TARGET_SYSTEM.md:161-163 明确 Scanner 的 4/6 与战斗目标编号不同（6=舰 vs 战斗 6=弹丸）。
- schema_reference 复核：objects=99、props=11；其中 `_ShortDatabaseName` 的 samples=['29533'] 是原始 string 索引；n.strings[29533]=='ScannerConfigurationDescriptor'（#113843 唯一写入）。其余数值/类型与原始 ndf 重算完全一致。
- 社区数值旁证（不是本库数据）：WARNO-DATA Data-Dictionary 给 OpticalStrength 档位 40 Bad/60 Mediocre/80 Normal/120 Good/170 Very Good/220 Exceptional——与 WGRD 本库取值集合完全一致（跨作旁证）；Pijove SEAD（WGRD）记 OpticalStrengthAir/Air Detection 150 Good、300 Very Good、450 Exceptional，OpticalStrengthAntiradar 全部 500（其 n=18 架 SEAD 机；本库 19 架+2 直升机，多一架属可核对差异）；Pijove 说该字段用于 SEAD；TK3600 wiki 给 vision 模板对、并写 'plane good/very good/exceptional/exceptional+'；WGRD 旧社区帖把 DetectionTBA 写为“发现直升机”、PorteeVisionTBA 写为“直升机视野范围”。这些只支撑语义方向，不算本作实测。

## 7. 来源

- docs/modules/DEEP_PLAN.md §2（深度档案字段标准）
- data/reports/schema_reference.json → TScannerConfigurationDescriptor（99 对象、11 属性）；data/schema/unit_schema/class_schema_all.json → TScannerConfigurationDescriptor；data/reports/schema_classes.json
- docs/modules/04-move-sense.md §TScannerConfigurationDescriptor（L125-144，浅层参考；其中对空/字段直译以本档案为准）
- docs/modules/00-overview.md（L41 模块表 #17、L60 共享统计、L66 换算）
- docs/UNIT_AUTHORING_GUIDE.md §3.2（L224 ScannerConfiguration 行）、§3.6（L347 T-34 实值）
- docs/NDF_WEAPONS.md §4（L129-131 视野/对空探测/光学强度）
- docs/NDF_DATA_GRAMMAR.md §4.2（L238-259 TModuleSelector/Modules 结构）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md（L46-57 Scanner configuration 全字段表）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md（L8-19 距离换算与 Unset 语义）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md（L191-205 侦察四通道/档位与 ×7/520；L88 槽与 2,229 单位）
- archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md（L161-163 编号语境不同；L180-182 SEAD 需要 OpticalStrengthAntiradar）
- archive/research/rd_mod-src/development/docs/AWACS.md（L48-50 Air detection 等级取 OpticalStrengthAltitude）与 development/logs/2026-12-10-awacs.md（L50-51）
- archive/research/rd_mod-src/development/README.md（L119 强度与距离分开处理）与 development/docs/DATALINK.md（L14、L48-53 仅加 ScannerConfiguration 不会供眼）
- archive/shelved/reverse_engineering/re_rtti.txt（L7576-7584 TScannerConfigurationDescriptor、TVisionUnitType 的 TFastHashMap 属性与 enum 字段）
- data/editor/project.json（T-34 ScannerConfiguration link 的 default/selection；206 模块里仅 1 个 TScannerConfigurationDescriptor；无 TModuleSelector 对象）
- https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary —— 跨作旁证：OpticalStrength 六档文字（40 Bad/60 Mediocre/80 Normal/120 Good/170 Very Good/220 Exceptional）
- https://intrepidtoad.com/pijove/articles/SEAD.html —— WGRD 社区 SEAD 统计：OpticalStrengthAir 150/300/450 = Good/Very Good/Exceptional；OpticalStrengthAntiradar=500；18 架 SEAD 飞机 + 2 架直升机
- https://intrepidtoad.com/pijove/projects/wgrd-collection.html —— 检测/隐蔽机制与光学强度、隐蔽关系难以直接量化的说明
- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets —— vision 模板 id 对；'plane good / very good / exceptional / exceptional+'；movement type 编号
- https://raw.githubusercontent.com/ResidentMario/wargame-data/master/README.md —— 旧数据字典：自述 vision 机制了解有限，并把 OpticalStrengthAir/Ground 称作 "meter radius"（与 Toolkit/AWACS 冲突，仅作反例）
- https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/313 —— 玩家社区：每档 optics 约影响 700m 的视距圈；optics 同时影响 chance-to-detect / identify
- https://steamcommunity.com/sharedfiles/filedetails/?id=589975255 —— 大型 WGRD 指南：每个单位有对地与对空两套 optics（搜索摘要；本机 fetch steam 超时，未全文打开）
- https://steamcommunity.com/sharedfiles/filedetails/?id=247884292 —— 200-Page Guide：只有一项 optics 显示在卡上，防空单位显示 Air Detection（搜索摘要）
- http://c.tieba.baidu.com/p/5304514963?pid=119749880992&see_lz=1 —— 红龙修改教程：字段 id 622 发现直升机 / 623 PorteeVision 视野范围 / 624 OpticalStrength 光学系统 / 625 空中侦察 / 626 专用光学优势 / 627 专用视野 / 695 PorteeVisionTBA 直升机视野范围；档位阈值片段（页面 403，仅搜索摘要）
- https://wargame.fandom.com/wiki/F-14_Tomcat —— F-14 卡面 Air Detection Exceptional、Optics Bad（搜索摘要；与 #45646 的 OSA=900 对应）
- https://search.brave.com/search?q=wargame%3A%20red%20dragon%20aircraft&source=relatedQueries —— 社区讨论摘要：Exceptional Air Detection 有两档，截击机型的值是普通 ASF 的两倍（对应 450 vs 900；原帖未定位，仅作旁证）

## 8. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

### TS1-sharing-and-clone-chain · `not_run`

- **怎么做 / 看什么**：在克隆的测试库（不动基线）里验证共享：A) 直接改 #36337.PorteeVision 260000→520000（不克隆），进遭遇战看 Unit_T34_85M 等 24 个共用单位是否全部变成 7000m；B) 恢复基线，克隆 #36337→X、克隆 selector #22899→Y（保持 ControllerName='ScannerConfigurationController'、Selection=[#34407]、Default=X），只把 Unit_T34_85M 的 Modules['ScannerConfiguration'] 改指 Y，再设 X.PorteeVision=520000；预期只有 Unit_T34_85M 变成 7000m，其余 23 个仍 3500m。
- **结果**：未运行（not_run）。

### TS2-range-fields · `not_run`

- **怎么做 / 看什么**：克隆 T-34 的 #36337 与 #22899 并接到 Unit_T34_85M。A 组只改 PorteeVision 260000→520000（3500→7000m）；B 组只改 DetectionTBA 364000→728000（4900→9800m）；C 组两者都改。进遭遇战用静止敌方地面单位与悬停敌方直升机测首次被发现的距离/视野圈：A 应只增对地视野圈，B 应只增直升机的发现距离，C 两者都增；同时确认光学强度文字不变（不改 OpticalStrength/Altitude 时）。
- **结果**：未运行（not_run）。

### TS3-specialized-detections-zero-vs-missing · `not_run`

- **怎么做 / 看什么**：克隆 T-34 扫描器：A 组把 SpecializedDetections 的 {4:416000} 改 0（保留键）；B 组删掉键 4；C 组把 {6:1040000} 改 0；D 组删键 6。分别用敌方固定翼/敌方舰船在多个距离飞/停，观察是否在 0 范围下完全不可见（Toolkit 的 zero override），删键是否回退到 DetectionTBA/PorteeVision。另用 #43378 只有 {4} 的 Barge 扫描器对照 key 6 缺失的回退。
- **结果**：未运行（not_run）。

### TS4-optics-strength-tier-and-panel · `not_run`

- **怎么做 / 看什么**：克隆 T-34 扫描器：#36337 原值 OpticalStrength=40、OpticalStrengthAltitude=20。A 组 OpticalStrength 40→220、B 组 OpticalStrengthAltitude 20→450/900；分别看军械库/单位卡的文字是否从 Bad 档升到 Exceptional/'Air detection' 高亮（AWACS 证据只证明 Altitude 驱动 Air detection 文字）。再在固定距离用隐蔽步兵/飞机观察发现延迟或能否发现，期望强度只影响检定概率/速度而不改视野圈半径。
- **结果**：未运行（not_run）。

### TS5-unittype-semantics · `not_run`

- **怎么做 / 看什么**：克隆 T-34 扫描器，分别把 UnitType 改成 4、6、删掉，并在另组给 SpecializedDetections/SpecializedOpticalStrengths 添 5 等原版没有的键。进遭遇战观察：加载/卡面/对地视野/对空和反辐射探测是否变化，日志是否报错。对照 T-34 的 TypeUnitValue=4 与 scanner.UnitType=1（证明不是同一字段）。
- **结果**：未运行（not_run）。

### TS6-portee-vision-tba · `not_run`

- **怎么做 / 看什么**：A) 给 T-34 克隆扫描器新增 PorteeVisionTBA 364000（再单独试 728000）；B) 克隆直升机配置 #43704（其 PVTBA=364000），分别删掉 PVTBA 与改 0；C) 给地面模板 T-34 加 PVTBA 后观察对直升机/固定翼的视角变化。目标：确认 PVTBA 是否是“空中平台看低空目标的视距”、地面单位缺失时的回退值，以及它与 DetectionTBA 的独立关系。
- **结果**：未运行（not_run）。

### TS7-antiradar-sead · `not_run`

- **怎么做 / 看什么**：克隆 Unit_EF111_Raven（扫描器 #45520）与 Unit_F14_Tomcat（#45646，原版没有该字段）：A 组 EF-111A 的 OpticalStrengthAntiradar 500→0 / 删除；B 组 F-14 加 500；C 组把 F-14 加 300（直升机档）。用一台开雷达的敌方防空车作目标，看 SEAD 反辐射弹是否能自动发现/接管该雷达目标。检验 rd_mod 的“平台需要该字段，只有反辐射弹不够”及 300/500 的强度差异。
- **结果**：未运行（not_run）。

### TS8-specialized-optical-zero-and-missing-defaults · `not_run`

- **怎么做 / 看什么**：A) 克隆 T-34 扫描器把 SpecializedOpticalStrengths {6:40} 改 {6:0}、再删键 6：看对敌方舰船的发现/识别是否有差异（原版 #43749、#113411 已是 0）。B) 把只带 ControllerName 的 #47206 克隆进 T-34 的扫描器槽：看是否完全无视野/无探测或得到默认；C) 克隆 #43749（缺两种光学强度，SpecializedOpticalStrengths{6:0}）与 #113411 到 T-34，分别观察缺失字段的 fallback。
- **结果**：未运行（not_run）。

## 9. 未决项

- UnitType 的运行时语义：是观察平台的视觉类型、决定读哪套强度/探测通道，还是另有用途？为什么 262 架直升机全部不写、FOB/FakeTarget/Unit_Trabant01 也不写？缺省是 0、按 None 处理还是按默认档？TVisionUnitType 枚举除 1/4/6 之外的成员与新增值是否安全未知。
- PorteeVisionTBA 的真实用途：它只出现在 17 个固定翼+18 个直升机描述符且恒 364000（4900m）；它是否表示“空中平台看低空/直升机的视距”？地面单位缺失它时的默认回退是什么？与 DetectionTBA 的 4900m 是两套距离还是历史复制？需 TS6。
- OpticalStrength 的数值→卡面文字（Bad…Exceptional）的阈值只来自 WARNO 数据字典与贴吧教程片段，未在本作验证；OpticalStrengthAltitude 的 150/300/450 对应 Good/Very Good/Exceptional 来自 Pijove，900 疑似第二档 Exceptional+（拦截机）但未找到原始定义。地面/舰船/直升机的 Altitude 10–250 那套阈值也未知。
- 缺失字段的 fallback：全部 17 个固定翼配置没有 OpticalStrength、#43749 与 #113411 没有两种光学强度、#42122/#47206/#113843 没有 UnitType、3 个描述符没有 SpecializedDetections、6 个没有 SpecializedOpticalStrengths。缺失等于 0、默认值还是“无该通道”？FOB/fake 的极简对象是否只是占位不参与感知？见 TS8。
- SpecializedDetections 的 0 是否确实“覆盖为 0 范围”（Toolkit）；SpecializedOpticalStrengths 的 {6:0} 是否等于该通道完全不可见？缺省与 0 的差别、以及只有键 4 的 Barge 配置对舰船目标是否回退，均未实机验证。
- 全部 98 个扫描器 selector 都带条件：97 个是 P11=1，只有 FOB 的 selector #34311 用 OR(11=1,11=2)。如果 1/2 是军械库/战场一类场景，扫描器配置在另一场景是否缺席？这是否影响军械库的 optics 显示或实战数据？TModuleSelector 的 ParamId=11 语义仍未定论，需与 TModuleSelector 联合测试。
- 探测/发现的完整公式（PorteeVision/DetectionTBA/两套强度与 UnitStealthBonus、地形、噪声如何相乘、识别概率与间隔如何接入）没有静态数据可完全推出；Toolkit 只给出定性说明（强度越高越容易通过光学检定），Pijove 提到其具体关系难量化。
- OpticalStrengthAntiradar 的 300（AH1W/Ka-52）与 500（固定翼 SEAD）是否是强度档而非阈值；rd_mod 说只有反辐射弹不够，但无受控测试；为什么本库有 19 架带 500 的固定翼而 Pijove 的 SEAD 表只列 18 架（可能是版本差异/多一架变体）？
- 4 个 UnitType=6 的两栖平台（Barge_OTAN/PACT、ProtoBatal_OTAN/PACT）为什么只有 SpecializedDetections{4}、没有键 6 与 SpecializedOpticalStrengths？它们对舰船的专用通道是缺省回退还是本来就不适用？
- TScannerConfigurationDescriptor 的 RTTI 中 Specialized 表是 TFastHashMap<TVisionUnitType,float>；枚举注册表不在仓库。向表里添加未知键、向 UnitType 写新值是否被加载器接受（忽略/崩溃）没有原版样本。

---
*本文件与同名 JSON 同源生成；仅使用静态数据（data/ndf/everything.ndfbin）、仓库文档/社区资料与既有逆向/RTTI 笔记，未启动游戏、未修改 NDF。*
