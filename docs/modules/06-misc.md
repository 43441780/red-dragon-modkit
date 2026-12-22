# 06 · 杂项模块（运输 / 残骸 / 指挥 / 步兵班 / 热焰弹 / 机场 / 补给 / 占领 / 炮塔骨架）

> 数据源：`data\ndf\everything.ndfbin`（Build 131544 原版）实测；字段与填充率对照 `data\reports\schema_reference.json`，并回原库逐类重算。`#数字` = NDF object id；实例数按 `class_id` 精确计数。`TUniteAuSolDescriptor` 2,204 个、`TUniteDescriptor` 2,641 个；本组 11 类共 826 个实例，全部被至少一个单位引用（无悬空）。2,227 个单位 = 2,204 个 `TUniteAuSolDescriptor` + 23 个 FOB `TUniteDescriptor`（GhostManager/Cadavre 恰好覆盖这 2,227 个）。换算：米 = 原值 × 7/520，角度 ° = 弧度 × 180/π。
> 置信度：**确定**＝字段/引用结构 + 计数 + 多份资料（英文 Toolkit 文档、rd_mod 逆向笔记）互证；**推测**＝命名/单侧结构支持，未实机；**不确定**＝只能实验。所有“作用”均未在本轮启动游戏验证。

## 总览

| 类名 | 中文名 | 实例数 | 一句话 | 置信度 |
|---|---|---:|---|---|
| `TTransportableModuleDescriptor` | 可运输模块描述符 | 290 | 被运载方的兼容类别、部署时可选的运输载具、乘员受击比例 | 确定 |
| `TTransporterModuleDescriptor` | 运载方模块描述符 | 3 | 运输载具能装哪一类（步兵运输 / 登陆艇）及落客伤害加成 | 确定 |
| `TGhostManagerDescriptor` | 幽灵管理器描述符 | 1 | 只有名字的占位描述符，仅被 `ParamId 11 == 2` 条件分支选中，行为不明 | 不确定 |
| `TModernWarfareCadavreModuleDescriptor` | 现代战争残骸模块描述符 | 5 | 死亡后的残骸/尸体：寿命、淡出、爆炸、FX、继承模块 | 确定 |
| `TCommandManagerModuleDescriptor` | 指挥管理器模块描述符 | 2 | 与 163 个 `Company_*` 的 `IsCommandementUnit` 一一配对的指挥单位模块 | 确定 |
| `TGroupeCombatModuleDescriptor` | 战斗班组模块描述符 | 372 | 步兵班的行为、载体外观、武器模型与四个模块槽的汇合点 | 确定 |
| `TFlareModuleDescriptor_MW` | 现代战争热焰弹模块描述符 | 2 | 自动热焰弹的激活距离、间隔、扫掠参数（机载、舰载两套） | 确定 |
| `TAttacheAeroportModuleDescriptor` | 机场挂接模块描述符 | 1 | 固定翼归场的纯控制器占位模块，无参可调 | 确定 |
| `TModuleModernWarfareSupplyDescriptor` | 现代战争补给模块描述符 | 18 | 补给车/补给机/补给舰/FOB 的容量、优先级与部署时长 | 确定 |
| `TCapturableModuleDescriptor` | 可占领模块描述符 | 2 | 后勤单位的占领半径；另 1 个专供 `VictoryPoint` 实体 | 推测 |
| `TTurretSkeletonModuleDescriptor` | 炮塔骨架模块描述符 | 130 | 给导弹/防空/舰艇等挂“炮塔骨架”网格，仅 2 个字段 | 推测 |

### 先读：条件选择器（本组一半类的入口）

| 全库事实 | 数值 |
|---|---|
| `TModuleSelector` | 10,918 个；10,912 个有 `Default`，**只有 6 个没有 `Default`** |
| 那 6 个无 `Default` 的 selector | `#20877`（GhostManager）+ `#20878 #21003 #30806 #32308 #34315`（5 个 Cadavre）——**全库仅此 6 个** |
| `TModuleSelectorFilter` | 2,248 个；只有 4 个没写 `Descriptor`：`#34407`（11=1，被 4,927 个 selector 用）、`#34410`（OR(11=1,11=2)，被 3,741 个用）、`#81169`（Label 专用）、`#81171`（11=2，3 个） |
| 条件词表 | `#47302` = ParamId 11 值 1；`#47303` = 值 2；`#47305` = OR(#47302,#47303)；另有 `#94109`（OR(AND(#47303, ParamEquals_Boolean 23),#47302)）及其子条件 `#102816/#108459`，只挂在 1 个 Label 过滤器上 |
| T-34 25 条中涉及本组 | `#19 Transportable`（直挂 `#21209`）、`#20 GhostManager`（selector `#20877`）、`#21 Cadavre`（selector `#20878`） |

`Transporter / CommandManager / AttacheAeroport / Supply / Capturable` 的 selector 都是“`Default`→描述符 + `Selection=[#34410(...无 Descriptor)]`”；`GroupeCombat` 是“`Default` + `Selection=[#34407]`”。按原版惯例，无 `Descriptor` 的过滤器=走 `Default`（T-34 的 TypeUnit 也如此）。`ParamId 11` 的 1/2 语义**全库无解释**（旧笔记只说“场景/阶段，像升级等级”）；下文只报事实，不硬指派“军械库/战场”。GhostManager 用 2、Cadavre 用 1，因此同一单位二者互斥。

## TTransportableModuleDescriptor

**1) 作用与置信度：确定。** 被运载方（步兵或车辆）挂的模块：声明自己的运输兼容组，并列出部署时可选的运输载具；全 290 个都被 `TUniteAuSolDescriptor.Modules["Transportable"]` **直接**引用（无 selector）。与 `TTransporter.Categories` 成对：372 个步兵的类别是 `["infanterie","barge"]`，1,255 个非步兵是 `["barge"]`。

**2) 关键属性**（5 个声明，全部实写 4–5 个）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名，与 selector 同名 | 290/290 = `TransportableController` |
| **`Categories`** | List\<TableString\> | 可被哪类运载方装载；与运载方的 `Categories` 对应 | 描述符：`["barge"]` 19 个（对应 1,255 个非步兵单位）、`["infanterie","barge"]` 271 个（对应 372 个步兵单位） |
| **`TransportListAvailableForSpawn`** | List\<ObjectRef→TUniteAuSolDescriptor\> | 部署时“可选运输载具”的白名单（是运输方，不是货物） | 281/290 有；长度 1:31、2:25、3:100、4:74、5:51，共 932 条引用；9 个没写 |
| `SuppressDamageRatioIfTransporterKilled` | Float32 | 运载器被毁时的乘员压制伤害比例（字段名/释义） | 290/290 = 0.75（无其他值） |
| `TransportedTexture` | ObjectRef→TUIResourceTexture | 运输标签/界面小图标 | 290/290、15 种；T-34 `#34669` = `GameData:/Assets/2D/Interface/UseInGame/LabelIcons/transport_armored.png` |

**3) 调用关系。** 出边：`TransportedTexture` → `TUIResourceTexture`（290 条、15 个不同目标）；`TransportListAvailableForSpawn` → `TUniteAuSolDescriptor`（932 条 / 281 个描述符）。入边：只有 `TUniteAuSolDescriptor.Modules["Transportable"]` 直挂，1,627 个单位（占 2,204 的 73.8%），无 selector、无其他类引用。**T-34 对应第 19 条**：直挂 `#21209`（别名 `ttransportablemoduledescriptor_21209`），`Categories=["barge"]`、0.75、texture `#34669`、无 `TransportListAvailableForSpawn`；`#21209` 被 182 个单位共享（AMX-30B、AMX-32 等），T-34 只是其中之一。

**4) 拼装提示。** ① 模板：要“仅能被登陆艇载”的车辆用 T-34 的 `#21209`；要“步兵可选运输车”用 `#21001`（`Unit_2eme_REP` 的实例，`["infanterie","barge"]` + 4 项列表：`VLRA_Transport #20139`、`VAB #20123`、`SA_330H_Puma #20498`、`AS565_Panther_FR #20326`）。② 直挂语义：`Modules["Transportable"]` 的值**直接**是描述符；本仓 `link` 只会追加 `controller/default`，不会带 `direct:true/key`，新增后要手补或克隆已有直挂项。③ 只填 `TransportListAvailableForSpawn` 的是“可选运输方”，别把被运的货填进去。④ 坑：`#21209` 被 182 个单位共享、`#20897` 被 67 个共享——**改前必克隆**；`Categories` 必须与运载方 `TTransporter.Categories` 双向对应（步兵类只配 283 个步兵运输方，`barge` 只配 4 艘登陆艇）；9 个无白名单的描述符是原版正常短缺，别硬补。

**5) 待验证 / 实验。** E1：克隆 `#21001`，把 `Categories` 改为 `["barge"]` 保留 4 项运输列表，看步兵部署时是否仍出现运输选择、是否仍能被 APC 装载（可分离“类别匹配”与“白名单”）。E2：克隆 T-34 的 `#21209`，`Categories` 改为 `["infanterie"]` 并补 1 项运输列表，看是否只改类别就能上下运输。

## TTransporterModuleDescriptor

**1) 作用与置信度：确定。** 运载方模块：声明本运输单位能装哪一类（`Categories`），并可设“载具被毁时乘员额外受伤”（`WreckUnload*`，Toolkit `units.md` 原文：*Extra passenger damage when the carrier is destroyed*）。3 个实例经 3 个共享 selector（`Default`）覆盖 287 个单位：211 个地面运输车、72 个直升机、4 艘登陆艇。

**2) 关键属性**（5 个声明，后 3 个仅 1/3 有值）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | 3/3 = `TransporterController` |
| **`Categories`** | List\<TableString\> | 能装的货物类别，必须与货物 `TTransportable.Categories` 相交 | `["infanterie"]`：`#34680`（211 个单位）+`#43760`（72 个直升机）；`["barge"]`：`#43379`（4 个：Barge_OTAN、Barge_PACT、LCM_8、Type_068_Yuqing） |
| `WreckUnloadPhysicalDamageBonus` | Float32 | 载具被毁时乘员额外物理伤害 | 仅 `#43760`=12.0（72 个直升机） |
| `WreckUnloadStunDamageBonus` | Float32 | 额外眩晕伤害 | 仅 `#43760`=500.0 |
| `WreckUnloadSuppressDamageBonus` | Float32 | 额外压制伤害 | 仅 `#43760`=1.0 |

> 211 个地面车（`#34680`）与 4 个登陆艇都没写 `WreckUnload*`；这三个字段不是“运载容量”——本类**没有**容量/人数/油耗字段，容量推断在其它模块或引擎侧。

**3) 调用关系。** 出边：无对象引用。入边：`TModuleSelector.Default` 3 条（`#21141`→`#34680`、`#30862`→`#43760`、`#30472`→`#43379`）；三个 selector 都是共享对象，各带 `Selection=[#34410(OR 1/2，无 Descriptor)]`。经 `Modules["Transporter"]` 覆盖 287 个 `TUniteAuSolDescriptor`（211+72+4）。**T-34 没有 Transporter 表项。**

**4) 拼装提示。** 模板按角色：地面 APC/IFV → `#34680`（selector `#21141`，例 `Unit_AMX13_VTT`，211 个单位共用）；直升机 → `#43760`（selector `#30862`，例 `Unit_AB204B_NL`，**唯一带 Wreck 加成**的模板）；登陆艇 → `#43379`（selector `#30472`，例 `Unit_Barge_OTAN`）。最稳的是复制带该模块的单位再克隆描述符，别改共用的 selector/描述符。坑：`Categories` 不匹配就完全装不了目标；`WreckUnload*` 只在 72 个直升机模板里出现，地面车/登陆艇写到一半就成“混合模板”；它不是 `TTransportable`（别把“我能被运”和“我能运”挂反）；无容量字段，不要想当然去调 `MaxPacks` 等无关项。

**5) 待验证 / 实验。** E3：复制 `Unit_AB204B_NL`，克隆 `#43760` 把三项 `WreckUnload*` 全改 0，再让载着步兵的该机被击毁，比较乘员伤亡/压制是否减少（验证字段确实在“机毁落客”时生效）。E4：克隆 `#34680`，把 `Categories` 从 `["infanterie"]` 改为 `["barge"]`，看原步兵运输车是否立即只能装原本只能上登陆艇的车辆。

## TGhostManagerDescriptor

**1) 作用与置信度：不确定。** 全库只有 1 个实例 `#47334`，只有 `ControllerName` 与 `_ShortDatabaseName` 两个纯标识字段、**没有任何可调数值**；唯一入边来自 1 个条件过滤器（`ParamId 11 == 2`）。名字建议它是某种“幽灵管理器”，但 NDF 里看不出具体职责（战场未侦察占位、军械库幽灵预览、还是其它），不能从字段命名下定论。

**2) 关键属性**（本类只有 2 个声明，全列；控制字段在 selector 上，不在本类）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | 1/1 = `GhostManagerController` |
| `_ShortDatabaseName` | TableString | 内部短名 | 1/1 = `GhostManagerDescriptor` |
| （属 selector）`TModuleSelector.Default` | ObjectRef | 本 selector **没有 Default** | 缺失（全库仅 6 个缺 Default 的 selector 之一） |
| （属 filter）`TModuleSelectorFilter.Condition` / `Descriptor` | ObjectRef | 11=2 时选中本描述符 | `#34428`：Condition `#47303`（ParamId 11=2）→ Descriptor `#47334` |

**3) 调用关系。** 出边：无。入边：`TModuleSelectorFilter.Descriptor` 1 条（过滤器 `#34428`）← selector `#20877` ← `Modules["GhostManager"]`，**2,227 个单位**（2,204 个 `TUniteAuSolDescriptor` + 23 个 FOB `TUniteDescriptor`）共享同一个 selector `#20877`。**T-34 对应第 20 条**：selector `#20877`、`Default` 空、`Selection=[11==2 → #47334]`；工程里的对应对象是 `tmoduleselectorfilter_34428`、`tmoduleselectorcondition_paramequals_integer_47303`、`tghostmanagerdescriptor_47334`。

**4) 拼装提示。** 克隆模板：T-34 已带（`tghostmanagerdescriptor_47334` + `tmoduleselectorfilter_34428` + 条件 `…_47303`）。它 2,227 个单位共用一个 selector，**不要原地改**。要新增只能造“无 Default + Selection 过滤器→描述符”的完整链；本仓 `unit_editor` 的 `link` 只写 `controller/default`（会把条件旁路成无条件默认），`Selection` 又是只读保留，因此要么整单位克隆、要么直接改工程 JSON 的 `selection` 引用。坑：`check` 会对它报 “GhostManagerController 没有默认模块（Unset）”，T-34 原版就如此，**别补 Default 去消警**；没有 `Default` 时“模块存在”完全取决于条件是否命中（11=2），而 11/2 的语义未知。

**5) 待验证 / 实验。** E5：复制 T-34，克隆 `#34428`，把 Condition 的 `ParamValue` 2 改为 1（复制整套 filter 重指）——若 11=1 是“实际战场”分支，就会与 Cadavre 同时命中；看是否两者并存、谁生效或出现异常。E6：给一个没有 GhostManager 的单位手加一条 `Default→#47334`（无 Selection）的条件旁路版，分别在军械库/战斗中看有无可见变化，用以反推它属于哪个场景。

## TModernWarfareCadavreModuleDescriptor

**1) 作用与置信度：确定。** 死亡后生成的独立残骸/尸体实体的配置：存活秒数、淡出、爆炸、按单位类型选类型位、坠毁/燃烧 FX、继承哪些模块。rd_mod 逆向笔记明确：车辆残骸寿命 3000 秒、`ModulesToSteal` 含移动模块；步兵死亡配置含 `GroupeCombat`、寿命 10 秒。5 个实例由 5 个共享 selector 条件选中，共覆 2,227 个单位。

**2) 关键属性**（14 个声明，列 8 行；5 个实例的取值全表）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | 5/5 = `CadavreController` |
| **`CadavreDuration`** | Float32 | 残骸存活秒数 | 车辆 `#47335`=3000、步兵 `#47439`=10、直升机 `#55624`=3000、固定翼 `#56846`=3000、建筑 `#58911`=6 |
| `FadingDuration` | Float32 | 淡出时长（秒） | 四个作战单位=1.0，建筑=6.0 |
| `ExplodeAtEnd` | Bool | 到期时是否爆炸 | 4/5 = True（建筑 `#58911` 没写） |
| `KillAsVehicule` / `KillAsInfanterie` / `KillAsHelico` / `KillAsAirplane` / `KillAsBatiment` | Bool | 单位类型位；每个实例**恰好一个** True | 依次 `#47335` / `#47439` / `#55624` / `#56846` / `#58911` |
| **`ModulesToSteal`** | List\<TableString\> | 残骸继承的**模块键**（不是对象引用） | 4/5 有：车/直升机/固定翼=[`WeaponManager`,`MouvementHandler`,`Transporter`]；步兵=[`GroupeCombat`,`MouvementHandler`,`Transporter`]；建筑无 |
| `FxBinderStartCrashing` / `FxBinderOnCrash` / `FxBinderBurning` | TableString | 坠毁开始/坠毁/燃烧的 FX 绑定名 | 3/5 有：`Fx_Cadavre_Crashing` / `Fx_Cadavre_OnCrash` / `Fx_Cadavre_Fire`（车、直升机、固定翼） |
| `BatimentShader` | ObjectRef→TParamShaderModifierAnimatedDescriptor | 建筑残骸专用着色器 | 仅 `#58911` → `#18570` |

**3) 调用关系。** 出边：`BatimentShader` → `TParamShaderModifierAnimatedDescriptor`（1 条，#18570）。入边：`TModuleSelectorFilter.Descriptor` 5 条 → 5 个 selector（全部无 `Default`、Condition 均为 `#47302` 11=1）：`#20878`→`#47335`（1,291 个单位，车辆）、`#21003`→`#47439`（372，步兵）、`#30806`→`#55624`（262，直升机）、`#32308`→`#56846`（279，固定翼）、`#34315`→`#58911`（23，FOB 建筑）；合计 2,227，覆盖全部 `Modules["Cadavre"]`。**T-34 对应第 21 条**：selector `#20878`（filter `#34429`）→ `#47335`，即 3000 秒车辆模板。

**4) 拼装提示。** 按单位域选模板：车 `#47335`（T-34，1,291 个单位共用）、步兵 `#47439`（`Unit_2eme_REP`，372 个）、直升机 `#55624`（262 个）、固定翼 `#56846`（279 个）、建筑 `#58911`（23 个 FOB）。克隆时**描述符与 filter 都要克隆并重指**（filter 也是共享的，改 `#34429` 会让 1,291 个单位一起变）：新 filter 的 `Condition` 保持 `#47302`、`Descriptor` 改指新描述符，再在该单位的 `Cadavre` selector `selection` 中指向它。坑：`KillAs*` 类型位必须与域一致；`ModulesToSteal` 的键必须在本单位 `Modules` 真存在（否则无模块可继承）；5 个 Cadavre selector 的 `Default` 都是空，`check` 的 Unset 警告正常；建筑模板没有 `ModulesToSteal`/Fx/`ExplodeAtEnd`，不能拿去套车辆；`FxBinder*` 名字必须能在 FX 里解析。

**5) 待验证 / 实验。** E7：复制 T-34，克隆 `#34429` 与 `#47335`，`CadavreDuration` 3000→20 并接回；击毁后看残骸是否约 20 秒消失（反向验证字段就是寿命）。E8：复制 `Unit_2eme_REP`，把步兵模板 `#47439` 的 `ModulesToSteal` 去掉 `GroupeCombat`；看尸体是否失去原有模型/被工程车判定为可清理残骸。E9：克隆车辆模板，把 `KillAsVehicule` 改 False、`KillAsInfanterie` 改 True，看类型选择到底由哪个字段决定（或用错模块时是否根本不生成残骸）。

## TCommandManagerModuleDescriptor

**1) 作用与置信度：确定。** 指挥单位（HQ）模块。强证据：带本模块的 **163 个 `TUniteAuSolDescriptor`** 与 163 个 `Company_*`（`TUniteDescriptor`）的 `TWargameLabelModuleDescriptor.IsCommandementUnit=True` 逐一同名配对（`Unit_2eme_REP`↔`Company_2eme_REP`，163/163 无缺无多）；英文 Toolkit 的 `units.md` 也把 `DeploymentDuration/WithdrawalDuration` 归为指挥行为的部署/撤回时间输入。2 个实例：`#34548`（带 0.2/0.2 时长，152 个单位）、`#43430`（11 艘舰用，只有 ControllerName）。

**2) 关键属性**（3 个声明，全部；含外部配对字段）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | 2/2 = `CommandManagerController` |
| `DeploymentDuration` | Float32 | 部署时长（选定的指挥行为） | 仅 `#34548`=0.2；152 个单位使用；`#43430` 未写 |
| `WithdrawalDuration` | Float32 | 撤回时长 | 仅 `#34548`=0.2；`#43430` 未写 |
| （非本类）`TWargameLabelModuleDescriptor.IsCommandementUnit` | Bool | 配对公司在 `Company_*` 上的指挥资格标记 | 163/163 与带本模块的单位同名配对，全部 True；只带本模块而没有该标记的 0 个 |

**3) 调用关系。** 出边：无。入边：`TModuleSelector.Default` 2 条：`#21002`→`#34548`（152 单位：35 轮式轻、35 履带、27 两栖履带、23 步兵、16 两栖轮、16 直升机）、`#30527`→`#43430`（11 艘舰：Fremantle、Hatsuyuki、Kongo、Lafayette、Najin、Oliver_Hazard_Perry、Sovremenny、Type_051_Luda、Type_053HT_Jianghu_III、Type_21_Frigate、Udaloy_II）。两 selector 都用 `#34410`（OR 1/2，空 Descriptor→Default）。经 `Modules["CommandManager"]` 共 163 个 `TUniteAuSolDescriptor`。**T-34 没有。**

**4) 拼装提示。** 模板：普通指挥车/指挥班用 `#34548`（selector `#21002`，例 `Unit_2eme_REP`；152 单位共用）；舰艇用 `#43430`（selector `#30527`，例 `Unit_Fremantle`）。要造“真指挥单位”，最稳是克隆指挥单位（`Unit_2eme_REP` 或指挥坦克 `Unit_CMD_Chieftain` 等）并保留对应的 `Company_*`，因为 `IsCommandementUnit` 在 `Company_*` 的 `Label` 上、不在 `TUniteAuSolDescriptor`；只 `link CommandManagerController` 而公司没有该标记是否足够，未验证。坑：不要把它和 `CompanyUnit`/`Company_*` 或 `TUnitSpawnInfos` 的指挥字段混为一谈；`#34548` 的 0.2/0.2 两字段是唯一调参点；`#43430` 未写时长，别从舰模板抄给车（反之亦然）。

**5) 待验证 / 实验。** E10：复制 `Unit_2eme_REP`，删其 `CommandManager` selector（保留 `Company_2eme_REP.IsCommandementUnit=True`），看是否失去指挥资格（指挥点、指挥光环、部署指挥栏）。E11：克隆 `#34548`，`DeploymentDuration` 0.2→2.0（Withdrawal 同理），在战斗里下指挥单位的部署/撤回命令，看动作是否延迟 2 秒。

## TGroupeCombatModuleDescriptor

**1) 作用与置信度：确定。** 步兵班的主模块：9 个字段把“兵员行为（含 `NbSoldatInGroupeCombat`）、载体外观、幽灵外观、每名成员武器模型”和 4 个模块槽键名缝在一起。**372/372 全部是 `UnitMovingType=1` 的步兵**（每个步兵单位恰好一个、互不共享）；步兵没有 `MainApparenceController`，模型走 `GfxWeaponModels→TWeaponModelHolder→…/Infanterie/…Ase2NdfBin`（`UNIT_DATABASE.md`）。

**2) 关键属性**（9 个声明，全表；粗体为主）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | 372/372 = `GroupeCombatController` |
| **`BehaviourDescriptor`** | ObjectRef→TUniteBehaviourDescriptor | 步兵班行为/散布/开火概率；兵员数 **`NbSoldatInGroupeCombat` 在它身上**（不是本类） | 372 个各不同；`#47436`（`Unit_2eme_REP`）人数 5。全库 {2:79, 5:85, 10:172, 15:36} |
| `GfxPorteur` | ObjectRef→TGfxDescriptorPorteur | 步兵“载体”外观基座 | 372/372 全指向**同一个** `#47437`（`GfxPorteurUniteTerrestreInfanterie`） |
| `GfxPorteurGhost` | ObjectRef→TGfxDescriptorPorteur | 幽灵/占位载体外观 | 372/372 全指向**同一个** `#18532`（`GfxPorteurUniteTerrestreGhost`） |
| **`GfxWeaponModels`** | ObjectRef→TWeaponModelHolder | 班内每个成员的武器/身体模型与副武器模型、组外观 | 372 个各不同；`#47438`（`Unit_2eme_REP`） |
| `PositionModule` / `WeaponManagerModule` / `CadavreModule` / `DamageModule` | TableString | 四个**模块键名**：班组在实例化成员时取哪几个槽 | 372/372 恒为 `Position` / `WeaponManager` / `Cadavre` / `Damage`，无例外 |

**3) 调用关系。** 出边：`BehaviourDescriptor`→`TUniteBehaviourDescriptor` 372 条（372 个不同）；`GfxPorteur`→`TGfxDescriptorPorteur` 372 条（1 个目标）；`GfxPorteurGhost`→`TGfxDescriptorPorteur` 372 条（1 个目标）；`GfxWeaponModels`→`TWeaponModelHolder` 372 条（372 个不同）。入边：`TModuleSelector.Default` 372 条（372 个 selector，各自只被 1 个单位用；如 `#20999`→`#34545` = `Unit_2eme_REP`）；每个 selector 都有 `Default` 且 `Selection=[#34407]`（11=1、空 Descriptor）。**T-34 没有。**

**4) 拼装提示。** 模板：`Unit_2eme_REP` 的 `#34545`（selector `#20999`）；同类的每个步兵单位都有一套。克隆家族：克隆单位或克隆 selector 的 default 后，**`BehaviourDescriptor` 与 `GfxWeaponModels` 是本单位独有，要一起克隆**，否则改人数/模型会波及其它班（那 372 个 Behaviour 虽各不同，但被谁引用要查）；`GfxPorteur #47437`、`GfxPorteurGhost #18532` 是 372 个班**全局共用**的，绝对别原地改。要改人数改 `BehaviourDescriptor.NbSoldatInGroupeCombat`（2/5/10/15），不是本类字段。四个模块键名必须与单位里真实存在的 `Modules` 键一致（372/372 恒为四个默认键）；自定义模块键结构时这 4 个字符串也要同步。步兵模型不在 `MainApparenceController`，换模型要动 `TWeaponModelHolder` 链。T-34 是坦克，不能套。

**5) 待验证 / 实验。** E12：复制 `Unit_2eme_REP`，克隆 `#47436`（并视需要克隆 `#47438`），`NbSoldatInGroupeCombat` 5→2，看模型/开火人数是否变成 2、武器数量与散布怎么跟。E13：克隆 `#34545`，把 `GfxWeaponModels` 改指另一步兵班的 holder（或删 `CadavreModule` 键字符串），看成员模型是否互换 / 是否失去尸体对应模块。

## TFlareModuleDescriptor_MW

**1) 作用与置信度：确定。** 自动热焰弹（对来袭导弹的干扰）参数：3D 激活半径、基础/最小间隔、每多发弹的间隔递减、视觉扫掠/发射向量。2 个实例被 **315 个单位直挂**（无 selector）：`#32312` 覆盖全部 279 架固定翼，`#30474` 覆盖全部 36 艘舰艇/两栖驳船。Toolkit `movement-sensors.md` 给出 `interval = max(TimeBetweenFlare − (N−1)×BonusTimeBetweenFlareByProjectile, MinimalTimeBetweenFlare)`（N=激活数）。

**2) 关键属性**（7 个声明）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | 2/2 = `FlareController` |
| **`DistanceActivation`** | Float32 | 正值为被跟踪目标周围的 3D 激活半径（原始距离单位） | 2/2 = 208000.0 ≈ 2800 m |
| **`TimeBetweenFlare`** | Float32 | 基础间隔（秒） | 舰船 `#30474`=0.1；固定翼 `#32312`=0.4 |
| `MinimalTimeBetweenFlare` | Float32 | 间隔下限（秒） | 2/2 = 0.05 |
| `BonusTimeBetweenFlareByProjectile` | Float32 | 每多一枚激活弹，间隔减少值 | 2/2 = 0.05 |
| `SweepAngle` | Float32（弧度） | 视觉扫掠角 | 舰船 0.698132 = 40°；固定翼 0.087266 = 5° |
| `ProjectileSpeed` | Vector | 视觉发射向量/速度 | 仅 `#30474` = (20000, 20000, 20000)；`#32312` 未写 |

**3) 调用关系。** 出边：无。入边：`TUniteAuSolDescriptor.Modules["FlareModule"]` **直挂** 315 个单位：`#32312`（279 个，全部固定翼：Factory 7=264 + Factory 12=15，`UnitMovingType=6`，例 `Unit_A10_Thunderbolt_II`）；`#30474`（36 个，全部 Factory 12：32 艘 `UnitMovingType=9` + 4 个两栖 `7/8`，例 `Unit_Chamsuri`、`Unit_Barge_OTAN`）。**T-34 没有。**

**4) 拼装提示。** 直挂模板：固定翼用 `#32312`（`Unit_A10_Thunderbolt_II`，279 个单位共用），舰载用 `#30474`（`Unit_Chamsuri`，36 个共用）。`Modules["FlareModule"]` 的值直接是描述符（无 selector）；用 `link FlareController …` 会多一层 selector（原版 0 个该 controller 的 selector），能工作但形态与全库不一致，严谨做法是手改 unit 的 modules 表项或整单位克隆。坑：两个模板一个**有** `ProjectileSpeed`、一个**没有**，舰/机模板别互抄；`SweepAngle` 是弧度（40° vs 5°）；热焰弹是自动触发，不是点击技能（Toolkit 只把它当“flare effect”参数）；2 个描述符支撑 315 单位 → 要改必克隆。

**5) 待验证 / 实验。** E14：把 `#32312` 克隆后直挂到一辆坦克（无原版热焰弹的单位），被 ATGM 锁定时看是否自动放热焰弹（验证是否仅凭这个模块就是全部条件）。E15：克隆 `#30474`，`TimeBetweenFlare` 0.1→0.5 且 `SweepAngle` 40°→5°，看舰载热焰弹是否变慢/变窄，确认这两个字段就是视觉节奏。

## TAttacheAeroportModuleDescriptor

**1) 作用与置信度：确定。** 固定翼飞机的“机场挂接/归场”模块：纯 `ControllerName=AttacheAeroportController` 的 1 个实例 `#45206`，没有可调字段；**279/279 架固定翼全部有**（Factory 7=264 + Factory 12=15，`UnitMovingType=6`），经 1 个共享 selector `#32309` 的 `Default` 挂载。`DATA_MODEL.md` 记载：固定翼全部靠 `AttacheAeroport` 归场、从地图外起飞/返场，不占用地图内的机场。

**2) 关键属性**（本类只声明 1 个；其余为入口字段）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 唯一字段；控制器名 | 1/1 = `AttacheAeroportController` |
| （属 selector）`TModuleSelector.Default` | ObjectRef | 本 selector 的默认模块就是 `#45206` | selector `#32309`；279 个单位共享 |
| （属 filter）`TModuleSelectorFilter` | ObjectRef | 唯一过滤器 `#34410`：OR(11=1,11=2)、无 Descriptor→走 Default | 无专属条件参数 |

**3) 调用关系。** 出边：无。入边：`TModuleSelector.Default` 1 条：`#32309`→`#45206`；selector 被 279 个 `TUniteAuSolDescriptor` 共享，键 `Modules["AttacheAeroport"]`。这 279 个与 `TFlareModuleDescriptor_MW #32312` 的 279 个固定翼完全同一集合。**T-34 没有。**

**4) 拼装提示。** 模板 `#45206`，从任意一架固定翼（如 `Unit_A10_Thunderbolt_II`）整单位克隆最省事：此模块没有字段，克隆描述符本身无意义，关键是别丢 selector/表项。坑：只对固定翼；262 架直升机都没有它（直升机用 `HeliApparence` 等另一套），别挂到直升机上指望能“归场”；它没有任何参数，不要试图调；`#34410` 与 `#32309` 是共享对象，不要改；没有它固定翼是否能返场只在 `DATA_MODEL` 有文字结论，未实机。

**5) 待验证 / 实验。** E16：复制 `Unit_A10_Thunderbolt_II`，移除 `Modules["AttacheAeroport"]` 整项，出动并点返场/整备，看是否无法回机场/重挂弹（验证它是否为归场必需）。E17：给一架直升机（如 `Unit_AB204B_NL`）加 `AttacheAeroport` 表项，看出动后是否出现固定翼的归场行为（预期多数为没有效果）。

## TModuleModernWarfareSupplyDescriptor

**1) 作用与置信度：确定。** 补给能力入口：初始/最大补给池（`SupplyCapacity`）、优先级（`SupplyPriority`）、部署/撤回时长，并经 `SupplyDescriptor` 指向全库共用的补给规则对象 `TModernWarfareSupplyDescriptor #21`。18 个实例覆盖 92 个单位：69 个 `TUniteAuSolDescriptor`（补给车/补给直升机/2 艘补给舰等） + 23 个 FOB `TUniteDescriptor`；这 92 个与 `Capturable` 的 92 个**完全同一集合**。

**2) 关键属性**（6 个声明；附共用规则对象）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | 18/18 = `ModernWarfareSupplyController` |
| **`SupplyCapacity`** | Float32 | 初始/最大补给库存（点数） | 500–16000（13 种值）：500、800、1000×2、1100×2、1500、1750×2、2400×2、2500、3700×2、6000、10000、15000、16000 |
| **`SupplyDescriptor`** | ObjectRef→TModernWarfareSupplyDescriptor | 全 18 个共用 `#21`：补给速率/射程规则 | `#21`：Fuel 30/s（耗 5）、Health 0.1/s（耗 5）、Ammo 25/s（耗 25）、Supply 50/s（耗 50）、`DefaultSupplyRange` 52000（700 m） |
| `SupplyPriority` | UInt32 | 优先级；Toolkit：**供方 priority 须低于受方** 才能输送 | 17/18 有：10–34（33×3、30×2、24×2、31/32/34、23/22/21/20、11/10）；`#42121`=4294967295（-1 哨兵）；`#47203` 未写 |
| `DeploymentDuration` | Float32 | 部署时长（秒） | 15/18=0.2；`#43489`(LCU1610)、`#43508`(Muna)、`#47203`(FOB) 未写 |
| `WithdrawalDuration` | Float32 | 撤回时长（秒） | 15/18=0.2；缺的同上 3 个 |

**3) 调用关系。** 出边：`SupplyDescriptor`→`TModernWarfareSupplyDescriptor` 18 条，全指 `#21`（别与 TModule 版本混淆）。入边：`TModuleSelector.Default` 18 条（18 个 selector，全用 `#34410`：OR 1/2、空 Descriptor→Default）→ 92 个 `Modules["Supply"]` 使用者：69 个 `TUniteAuSolDescriptor`（移动类型：6=26、2=20、3=16、7=3、8=2、9=2；含 2 辆舰船 LCU1610/Muna）+ 23 个 FOB `TUniteDescriptor`（`Building_FOB_*`，用 `#47203`，16,000 容量）。**T-34 没有。**

**4) 拼装提示。** 模板：最小的地面补给车 `#34815`（容量 500，selector `#21278`，例 `Unit_AMX_PRVR_NL`，7 个单位）；常用 800 容量 `#35069`（selector `#21562`，例 `Unit_Alvis_Stalwart`，15 个）；FOB 用 `#47203`（selector `#34308`，23 个，16,000）。要改流速/射程必须克隆共用的规则 `#21` 再改（18 个模块全指它，原地改牵连所有补给）；只改 `SupplyCapacity` 只需克隆本模块并重指 selector 的 Default。坑：FOB 模板缺 `SupplyPriority` 与两个时长，别拿来抄给车辆；`SupplyPriority=4294967295` 是哨兵（#42121），不能当普通数值调；10000/15000 的是 LCU1610/Muna 两舰；`SupplyCapacity` 只是库存，范围在 `#21.DefaultSupplyRange`；本组 92 个补给单位必带 `Capturable`，加/删时两边要同步。

**5) 待验证 / 实验。** E18：复制 `Unit_Alvis_Stalwart`，克隆 `#35069`，`SupplyCapacity` 800→2000，用一个高耗弹单位打光看能补的总量是否变 2.5 倍。E19：克隆 `#35069` 的 `SupplyPriority` 33→5（或改 `#21.DefaultSupplyRange` 52000→104000），看能否给其它补给单位补、补给圈是否翻倍。

## TCapturableModuleDescriptor

**1) 作用与置信度：推测。** 名字+`RadiusCapture` 表明是“可被占领/交互”的模块；`#34816`（`CapturableController`，`_ShortDatabaseName=CapturableModule`，半径 52000≈700 m）经 selector `#21279` 的 `Default` 覆盖 **92 个单位，与 Supply 的 92 个完全同一集合**（69 辆补给 + 23 FOB），强烈暗示常规补给资产的占领。另一个 `#114269`（`VictoryCapturableController`，无半径字段）只被 `TUniteDescriptor` 的 `VictoryPoint #114261` 以 `Modules["VictoryCapturable"]` **直挂**，是胜利点实体专用。具体“由谁、如何占领”未在 NDF 中体现，故标推测。

**2) 关键属性**（3 个声明，全表）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`ControllerName`** | TableString | 控制器名（两个实例不同） | `#34816`=`CapturableController`；`#114269`=`VictoryCapturableController` |
| `_ShortDatabaseName` | TableString | 内部短名（仅常规实例有） | `#34816`=`CapturableModule`；`#114269` 未写 |
| **`RadiusCapture`** | Float32 | 占领/交互半径（原始距离） | 仅 `#34816`=52000.0（700 m）；`#114269` 未写 |

**3) 调用关系。** 出边：无。入边：`TModuleSelector.Default` 1 条（`#21279`→`#34816`，`Selection=[#34410]` 空 Descriptor→Default；selector 被 92 个单位共享）；另有 `TUniteDescriptor.Modules["VictoryCapturable"]` 直挂 1 条（`VictoryPoint #114261`→`#114269`；VictoryPoint 的 3 个模块是 Flags / VictoryPosition / VictoryCapturable）。**T-34 没有。**

**4) 拼装提示。** 常规占领模板：`#34816`，从已有补给单位（如 `Unit_AMX_PRVR_NL`）复制整单位或克隆 `#34816` 后 `link CapturableController`；要改半径就克隆，`RadiusCapture=52000`（700 m）。坑：第二个实例的 controller 是 `VictoryCapturableController`，**不能**挂到普通单位上，也别给它补 `RadiusCapture`；`RadiusCapture` 虽与 `LoadRadius` 同被 Toolkit 归为“交互距离”，但不是装载半径；92 个补给单位都带 Capturable——若新做补给车不挂它，会与“全部后勤=可占”的规律不一致；只能确定它是半径，是否还依赖单位类型/阵营未验证。

**5) 待验证 / 实验。** E20：复制 `Unit_Alvis_Stalwart`，克隆 `#34816`，`RadiusCapture` 52000→13000（约 175 m），派步兵靠近，看可占领提示/动作是否只在约 175 m 内出现（验证半径含义与换算）。E21：从该补给车删除 Capturable 表项，看它是否再也无法被占领；是否能从 Supply 集合里独立出来。

## TTurretSkeletonModuleDescriptor

**1) 作用与置信度：推测。** 名称、非常短的 2 字段结构、以及 `MeshDescriptor` 的文件名与本单位主模型同名，指向“给带可动炮塔/发射架/雷达的单位挂的骨架网格”。130 个实例**直挂** 130 个 `TUniteAuSolDescriptor.Modules["TurretSkeleton"]`：Factory 13（支援/防空）69、Factory 8（车辆）30、Factory 12（海军）22、Factory 10（侦察）8、Factory 9（坦克）1；典型是 `2K12_Kub`、`9K35_Strela10`、`9K37_Buk`、`I_Hawk`、`Crotale`、`Roland`、`Patriot`、`Type_88_SSM` 及部分现代舰艇，不是所有带炮塔的单位（T-34 就没有）。“具体驱动哪个骨骼动画”未实机。

**2) 关键属性**（2 个声明，全表；附入口）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | 130/130 = `TurretSkeletonController` |
| **`MeshDescriptor`** | ObjectRef→TResourceMultiMaterialMesh | 炮塔骨架所用的网格资源（`FileName` 与本单位主模型同名） | 130/130；**118 个不同** mesh；`#34448` = `GameData:/Assets/3D/Units/POL/2K12_Kub/2K12_Kub.Ase2NdfBin` |
| （非本类）`TUniteAuSolDescriptor.Modules["TurretSkeleton"]` | ObjectRef | 原版是**直挂**（值直接是描述符，无 selector） | 130 个单位，每个 1 个描述符；`TTurretSkeletonModuleDescriptor` 130 个 |

**3) 调用关系。** 出边：`MeshDescriptor`→`TResourceMultiMaterialMesh` 130 条、118 个不同目标（部分 mesh 被复用，如 M727_I_Hawk 同文件 4 次）。入边：只有 `TUniteAuSolDescriptor.Modules["TurretSkeleton"]` 直挂 130 条，无 selector、无其他类。**T-34 没有。**（T-34 的炮塔是 `WeaponManager→TurretDescriptorList→TTurretTwoAxisDescriptor`，与本类不是同一回事。）

**4) 拼装提示。** 模板：`Unit_2K12_Kub` 的 `#20899` → mesh `#34448`（文件名与它的主模型路径一致；想沿用的模型就找同模型的现成实例，130 个里 118 个不同 mesh）。`MeshDescriptor` 必须是 `TResourceMultiMaterialMesh` 对象引用，不能填文件名字符串；骨架文件名要跟当前模型一致，否则没有骨骼可驱动。坑：`TResourceMultiMaterialMesh` 全库 10,871 个、跨单位共享 → 改前必克隆；它是直挂项（`link TurretSkeletonController` 会生成 selector，形态与全库不符）；它不是炮塔射界/挂载/武器——那些仍在 `TTurretTwoAxisDescriptor`/`TTurretUnitDescriptor` 里，这里只是骨架网格；不要因为“有炮塔”就加，原版只有 130/2204 个有。

**5) 待验证 / 实验。** E22：复制 `Unit_2K12_Kub`，删掉 `Modules["TurretSkeleton"]`（保留双轴炮塔/导弹链），开火并转动/抬升发射架，看发射架是否不再抬升/转动或模型异常（反推它驱动什么）。E23：克隆 `#20899`，把 `MeshDescriptor` 从 `#34448`（Kub）换成 Strela-10 的 `#34608`，看动画是否错位/失效，以确认 mesh 必须对应当前模型。

## 口径校正与不确定项

- **`ParamId 11` 的 1/2 语义未解**：全库只有 `#47302`（=1）与 `#47303`（=2）两个轴值（另 1 个 Boolean 23 只挂在 1 个 Label 组合上）。旧文档只说是“场景/阶段，像升级等级”，没有实机。GhostManager 选 2、Cadavre 选 1 是数据事实，**不能**直接写成“军械库=2、战场=1”。
- **`TGhostManagerDescriptor`**：唯一实例、2 个纯标识字段、无参；运行时作用完全未知（“幽灵/占位”只是名字）。130 个 `TurretSkeleton` 与 `Capturable` 同理属于“结构清楚、语义待实机”。
- **`TCapturable` 的占领者/流程**：只有 `RadiusCapture` 与“与 Supply 92 个完全相同”两条证据，不能断言一定由步兵占领或就是 FOB 的占领点。
- **`TTransportable.Categories` 与 `TransportListAvailableForSpawn` 的优先级**：Toolkit 说列表是“部署时可选的运输”；实测 372 个步兵（`["infanterie","barge"]`）对 283 个 `["infanterie"]` 运载方 + 4 个 `["barge"]` 登陆艇，1,255 个非步兵（`["barge"]`）只对后者。但“只改类别是否就够”只能实验（E1/E2）。
- **`TCommandManager`**：163↔163 对 `Company_*` 的 `IsCommandementUnit` 一对一配对是实测；但 `DeploymentDuration/WithdrawalDuration` 究竟作用于哪条指挥行为、缺省时长是多少，Toolkit 只有 “timing inputs for the selected behavior”。
- **`WreckUnload*` / `SuppressDamageRatioIfTransporterKilled`** 的触发时机只据英文 Toolkit 的 “when the carrier is destroyed” 与字段名；未实机。`TTransportable` 的 0.75 是全部 290 个的统一值。
- 以上全部为**只读 NDF 数据**（未改工作区其它文件、未启动游戏、未碰服务/端口）。

## 实验候选清单

> 均为在副本/新单位上做，勿改共享对象。优先级 P0 = 能直接证伪本文的解释；P1 = 验证玩法；P2 = 细化参数。

| 优先级 | 类 / 字段 | 改法（克隆后） | 预期观察 |
|---|---|---|---|
| **P0** | `TModernWarfareCadavreModuleDescriptor.CadavreDuration` | 复制 T-34；克隆 `#34429` + `#47335`，3000→20 并接回 Cadavre selector | 击毁后残骸约 20 秒消失（原 3000）；验证字段就是残骸寿命 |
| **P0** | GhostManager 条件轴 | 复制 T-34，克隆 `#34428`，Condition 的 `ParamValue` 2→1，重接 filter | 幽灵与残骸同时命中 11=1：看并存/谁优先/是否异常；反推 1/2 语义 |
| **P0** | `TCommandManagerModuleDescriptor` 有无 | 复制 `Unit_2eme_REP`，删除 `CommandManager` 整条 selector（保留 `Company_2eme_REP.IsCommandementUnit=True`） | 是否失去指挥资格（指挥点/指挥光环/部署指挥栏）；区分 CommandManager 与 Company 标记 |
| **P0** | `TModuleModernWarfareSupplyDescriptor.SupplyCapacity` | 复制 `Unit_Alvis_Stalwart`，克隆 `#35069`，800→2000，重接 Supply selector | 补给池初始/上限变大；高耗弹单位能被补给的量随之增加 |
| **P1** | `TTransportableModuleDescriptor.Categories` | 克隆 `#21001`（步兵），把 `Categories` 改为 `["barge"]`；保留 4 项列表 | 是否仍出现 APC/直升机运输选项、是否只能上登陆艇；分清类别 vs 列表 |
| **P1** | `TTransporterModuleDescriptor.WreckUnload*` | 克隆 `Unit_AB204B_NL` 的 `#43760`，三项改 0 | 载员直升机被击毁时乘员额外伤/压制/眩晕消失 |
| **P1** | `TFlareModuleDescriptor_MW` 加到地面单位 | 克隆 `#32312`，直挂到一辆坦克的 `Modules["FlareModule"]` | 被 ATGM 锁定时是否自动放热焰弹；验证是否仅此模块即足够 |
| **P1** | `TFlareModuleDescriptor_MW.TimeBetweenFlare` / `SweepAngle` | 克隆 `#30474`，0.1→0.5、40°→5° | 舰载热焰弹间隔变慢、视觉扫掠变窄（按 Toolkit 公式） |
| **P1** | `TAttacheAeroportModuleDescriptor` 删除 | 复制 `Unit_A10_Thunderbolt_II`，删 `Modules["AttacheAeroport"]` 整项 | 出动后能否返场/重挂弹；无它是否“不归场” |
| **P1** | `TGroupeCombatModuleDescriptor.BehaviourDescriptor.NbSoldatInGroupeCombat` | 复制 `Unit_2eme_REP`，克隆 `#47436` 与 `#47438`，5→2 | 班内模型/开火人数变 2？武器与散布如何跟随 |
| **P1** | `TCapturableModuleDescriptor.RadiusCapture` | 复制补给车，克隆 `#34816`，52000→13000（≈175 m） | 步兵的占领/交互提示距离是否只有约 175 m；验证半径换算 |
| **P1** | `TTurretSkeletonModuleDescriptor` 有无 | 复制 `Unit_2K12_Kub`，删 `Modules["TurretSkeleton"]`（保留武器链） | 发射架/雷达是否不再抬升/转动或模型异常；确认与 TTurretTwoAxis 的分工 |
| **P2** | `TModuleModernWarfareSupplyDescriptor.SupplyPriority` | 克隆 `#35069`，33→5；让两台补给单位互近 | 能否给其它补给单位输送（Toolkit：供方 priority 低于受方）；确认数值方向 |
| **P2** | `TModuleModernWarfareSupplyDescriptor.SupplyDescriptor` | 克隆 `#35069` 与共用 `#21`，`DefaultSupplyRange` 52000→104000（≈1400 m） | 只该克隆单位的补给圈翻倍；验证 `#21` 共享与射程换算 |
| **P2** | `TTurretSkeletonModuleDescriptor.MeshDescriptor` | 克隆 `#20899`，Mesh `#34448`→`#34608`（Strela-10 的 mesh） | 在 Kub 上骨架错位/炮塔动画失效；确认 mesh 必须对应当前模型 |
