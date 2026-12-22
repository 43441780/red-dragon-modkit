# TFiringHappening — 开火动作事件（tir_c 连发开火叶子）

> **状态**：`needs_test` · **置信度**：结构/数据 `确定`（全量复算）/ 运行期语义未测
> **档案**：[TFiringHappening.json](../../../data/modules/deep/TFiringHappening.json) · 2026-12-21 · `deep-firing`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类）全库只读重算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。本轮未启动游戏，`tests` 全部 `not_run`。
> **先校正 schema**：本类**只声明 5 个属性**（prop id 1187–1191）。它没有“弹数 / 连发次数 / 声音键 / 延迟 / 概率 / 条件”字段——这些词分别属于 `ActionDescriptor.LocalVariables`（parShotCount、parWaitBetweenShot、parInitialShotDelay…）、`TAmmunition`（NbTirParSalves、TempsEntreDeuxTirs、TempsEntreDeuxFx…）和兄弟 `TSoundHappening`。

## 0. 一句话

**TFiringHappening 是只用于 `tir_c` 连发动作的 happening 叶子**：`ActionDescriptor` 指向一套 `TActionDescriptorLaunchEffetOnSousMobile → TActionCall` 开火特效；自身另外带 `WaitBetweenShot`、一对炮塔物理属性名（目标位置 / 飞行时间命中）和可选的 `WorldImpact`。**没有弹数、连发次数、声音键、延迟、概率或条件字段。**

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **161**（全部非 top-level、无 ClassNameForDebug） |
| 声明属性 | **5 个**：ActionDescriptor(1187)、WorldImpact(1188)、WaitBetweenShot(1189)、TargetPositionPhysicalPropertyName(1190)、FlyingTimeAndHitPhysicalPropertyName(1191) |
| 填充 | 161 / 104 / 161 / 161 / 161 |
| 直接入边 | **298 条**，全部 `TCompositeHappening.SubHappenings[0]`（298 个 composite；覆盖 161/161） |
| 间接入口 | 1,695 条 `TDepictionTemplate.Actions` / **1,167 模板** → **1,167 个 TUniteAuSolDescriptor 单位**；全部 3 段键 `[weapon_effet_tagN,'tir_c',slot]` |
| ActionDescriptor | 161 个不同对象（1:1，全 TActionDescriptorLaunchEffetOnSousMobile）→ 47 个共享 TActionCall（33 共享）/ 3 个 Action TRAN / 9 个 LocalVariables（34 个不同 TPinnableValue） |
| WaitBetweenShot | 161；23 个值 0.005–2.0 s；= parWaitBetweenShot 初值 **161/161**；= 匹配弹药 TempsEntreDeuxFx **1,688/1,689** |
| WorldImpact | 104/161；只有 `['Bushmaster']`(84) 与 `['Mitrailleuse']`(20)；正好是 #113619.Happenings 的两个 MapList 键 |
| 共享 | firing 入度 1–11；49/161 被 >1 个 composite 用；#81184 被 3 composite / 249 模板 / 249 单位用 |
| 复用面 | 1,167 / 1,832 个带外观模板的 TUniteAuSolDescriptor（63.7%；占全部 2,204 个的 53.0%）；1,484 对 (unit,firing) |

## 1. 它在 happening 系统里做什么

```text
Unit → Modules['ApparenceModel'] → Depiction(TTimelyReceiverFactoryCarrier)
     → TDepictionTemplate.Actions[ ['weapon_effet_tagN','tir_c',slot] ]
  → TCompositeHappening
      [0] TFiringHappening
            ActionDescriptor → TActionDescriptorLaunchEffetOnSousMobile #94121
                 SousMobile = "Fx_tourelle2_tir_01" ; MaxDuration = 3.0 ; LocalVariables 9
                 EffetToLaunch → TActionCall #102842
                      Action = TRAN FX_Dest01_Batiment_Base_66_100_Call ; NamedParams 13
            WorldImpact = ["Mitrailleuse"]
            WaitBetweenShot = 0.2
            TargetPositionPhysicalPropertyName = "TargetPositionTurret2"
            FlyingTimeAndHitPhysicalPropertyName = "FlyingTimeAndHit2"
      [1] TSoundHappening #81185（声音在兄弟节点，不在本类）
```

* **只在 `tir_c` 链里**：1,695/1,695 条 Actions 键都是 3 段 `[weapon_effet_tagN,'tir_c',slot]`。没有 `tir`、没有步兵 2 段 `['weapon',N]`、没有 1 段键；没有 `TDepictionTemplate.Actions` 直挂；没有任何来自 `TImpactHappening` / `TSelectHappening` / `TMimeticWorldDescriptor` 的入边。
* **必须经 composite**：所有 161 个 firing 都在 `TCompositeHappening.SubHappenings[0]`（298/298）；兄弟形态为 `[TFiringHappening, TSoundHappening]` 239、单 `[TFiringHappening]` 54、`[TFiringHappening, TSequencingActionHappening]` 5。没有第二个 Firing；没有把 firing 放在 index 1 的样本。
* **被用满**：161/161 有入边，0 孤儿。入度分布 1:112、2:19、3:13、4:5、5:2、6:3、7:2、9:4、11:1；最高 **#82416=11**（#81473/#81955/#82052/#82330=9，#82665/#91459=7）。
* **不做什么**：没有弹数、延迟、概率、条件、随机权重；没有声音字段。`WaitBetweenShot` 只给节拍，`WorldImpact` 只给“世界命中”类别，两个 `...PhysicalPropertyName` 只给炮塔物理属性名。声音在兄弟 TSoundHappening；弹道/特效在描述符→TActionCall。
* **引擎侧**：RTTI 有 `TAbstractHappening`、`TFiringHappening`、`TFiringHappeningInstance`、`TPoolAllocation<TFiringHappeningInstance>`、`TSingleton<...>`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6171–6175），说明引擎会按触发创建实例；无公开实现可读，触发细节未测。

## 2. 声明属性（5 个，全部）

| 属性 (id) | 类型 | 填充 | 含义 / 典型 / 改法（详见各小节） |
|---|---|---:|---|
| `ActionDescriptor` (1187) | `ObjectReference` → `TActionDescriptorLaunchEffetOnSousMobile` | 161 | 必填，**161 个不同对象（1:1）**。真正发特效的描述符：SousMobile + MaxDuration(3.0) + 9 个 LocalVariables + EffetToLaunch→TActionCall。详见 §2.1。 |
| `WorldImpact` (1188) | `List<TableString>` | 104 | 可选、1 元素列表；只有 `'Bushmaster'`(84)/`'Mitrailleuse'`(20) 两个值，正好是 #113619.Happenings 的 MapList 两键 → TContinuousSoundImpactHappening（连续命中声）。详见 §2.3。 |
| `WaitBetweenShot` (1189) | `Float32` | 161 | 连发 FX/弹道事件间隔（秒，推测）。23 个值 0.005–2.0；与 parWaitBetweenShot 初值 161/161 相等、与弹药 TempsEntreDeuxFx 1,688/1,689 相等。不是 gameplay 射速。详见 §2.2。 |
| `TargetPositionPhysicalPropertyName` (1190) | `TableString` | 161 | 软引用炮塔的“目标位置物理属性名”。14 种 `TargetPositionTurretN`，N=1–14（1:88、2:21、3:15…）。必须与下一项成对。详见 §2.4。 |
| `FlyingTimeAndHitPhysicalPropertyName` (1191) | `TableString` | 161 | 软引用炮塔的“飞行时间/命中物理属性名”。恒 `FlyingTimeAndHitN`，与上一项同后缀 161/161。详见 §2.4。 |

### 2.1 ActionDescriptor → 描述符 → TActionCall

* **161 个 firing 各指 1 个不同描述符**（161 个不同对象，1:1，无共享描述符；入边也全是各自的 firing）。161 个全是 `TActionDescriptorLaunchEffetOnSousMobile`，四个字段 161/161 全填：`SousMobile`（29 个不同值，`Fx_tourelle1_tir_01` 45、`Fx_tourelle1_tir_02` 24、`Fx_tourelle2_tir_01` 13、`Fx_tourelle3_tir_01` 12…）、`MaxDuration`（**全 3.0**）、`LocalVariables`（**每个 9 个**）、`EffetToLaunch`（全 `TActionCall`）。
* **EffetToLaunch → 47 个 TActionCall**（161 条；**33 个共享 / 14 个单用**）。共享最多的：`#103479` 16 个描述符、`#103445` 15、`#103187` 9、`#103506` 9、`#103487` 8、`#103404` 7、`#102842` 6、`#103457` 6、`#105909` 5。共享同一 call 的 firing 其 Wait 与 parWait 变量也一致（0 个不一致组）。
* **Action 只用 3 个 TRAN**（161 条）：`FX_Prod_Batiment_Base_Smoke_100_Call` 114（38 个 call）、`FX_Dest01_Batiment_Base_66_100_Call` 44（8）、`FX_Capture_Batiment_Base_Circle_Call` 3（1 个 `#103991`）。**名字像建筑烟雾/破坏，不是笔误**——是原始数据复用；别因名字改回 `FX_Tir_*`。
* **NamedParams 恒 13 键**：`parPower`、`parShotOnGround`、`parDestination`、`parTirPhysic`、`parTirTendu`、`parFluidFriction`、`parInitialSpeed`、`parFlyDuration`、`parShotCount`、`parWaitBetweenShot`、`parInitialShotDelay`、`parImpactOnGround`、`parTerrain`。4 个是常量：`parPower`=2.0×131 / 1.0×10 / 3.0×17 / 5.0×3；`parTirPhysic`=True×161；`parTirTendu`=True×158、空 TConstantBool×3；`parFluidFriction`=0.01×161。其余 9 个是 TPinnableValue。
* **9 个 LocalVariables**（161/161 同名同型；全部描述符的 LocalVariables 集合与 NamedParams 的 9 个变量引用集合逐一相等）：

| 变量名 | ExpectedType | InitialValue（全 161 个描述符） | 共享 |
|---|---|---|---:|
| parShotOnGround | bool | True（TConstantBool） | 1 个变量对象被 161 用 |
| parDestination | float3 | **无 InitialValue**（运行时） | 1 个共享变量 `#102818` |
| parTravelDuration | float | **无 InitialValue**（运行时；绑定键 `parFlyDuration`，名字不同） | 1 个共享变量 `#102819` |
| parShotCount | float | 空 `TConstantInteger` `#160`（无 Value，惯例当 0/未设置） | 1 个共享变量 `#102840` |
| parWaitBetweenShot | float | 23 个 TConstantFloat，同 Wait 分布（0.2×32、0.1×26、0.05×24…） | 23 个变量；0.2 用 `#102841→#106698`，32 个描述符共用 |
| parInitialShotDelay | float | 空 `TConstantInteger` `#160` | 1 个共享变量 `#102822` |
| parImpactOnGround | bool | True | 1 个共享变量 `#102823` |
| parInitialSpeed | float | 180000×132 / 300000×18 / 40000×8 / 22000×3 | 4 个变量对象 |
| parTerrain | int | 1（`#102` TConstantInteger） | 1 个共享变量 `#102825` |

* **1,449 条 LocalVariables 引用只落 34 个 TPinnableValue**：其中 7 个基础变量各 1 个、被全部 161 个 firing 描述符共用；parWait 占 23 个、parInitialSpeed 4 个。这 34 个变量在全库还被 `TActionDescriptorLaunchEffetOnSousMobile.LocalVariables` 2,760 条、`TActionCall.NamedParams` 1,325 条、`TActionCall.LocalVariables` 210 条引用（含非 Firing 的 300 个描述符）。
* **`parDestination` / `parTravelDuration` 161/161 没有初值**是重要信号：它们很可能由运行期根据两个物理属性名填入（`parDestination` 是唯一 float3、名字正合 TargetPosition；`parFlyDuration` 键绑 `parTravelDuration`、名字正合 FlyingTimeAndHit）。当前证据只到“吻合”，未实测（FI-T3）。
* 9 个变量里 `parShotCount`、`parInitialShotDelay` 的初值都是空 TConstantInteger `#160`。空常量无 Value，大概率默认 0/未设置；是否被引擎运行期覆盖（按弹药）未知（FI-T6）。**不要把它当作 gameplay 弹数**。

### 2.2 WaitBetweenShot（23 个值）

| 值(s) | 个数 | 值(s) | 个数 | 值(s) | 个数 |
|---:|---:|---:|---:|---:|---:|
| 0.005 | 1 | 0.03 | 6 | 0.15 | 3 |
| 0.01 | 1 | 0.04 | 8 | 0.2 | **32** |
| 0.012 | 2 | 0.045 | 2 | 0.25 | 4 |
| 0.015 | 4 | 0.05 | 24 | 0.3 | 3 |
| 0.02 | 5 | 0.06 | 11 | 0.4 | 12 |
| 0.025 | 4 | 0.07 | 2 | 0.5 | 1 |
| 0.026 | 4 | 0.08 | 2 | 0.6 | 2 |
| | | 0.1 | 26 | 2.0 | 2 |

* **三处镜像**：`firing.WaitBetweenShot` = 描述符 `parWaitBetweenShot.InitialValue`（161/161 浮点相等）= 对应弹药 `TAmmunition.TempsEntreDeuxFx`（1,688/1,689 个能配到挂载的 `(unit,key,firing)` 条目相等；唯一例外 `Unit_ProtoBatal_OTAN #20281`，Wait 0.3 / ammo #81730 Fx 0.2）。而 `TAmmunition.TempsEntreDeuxTirs` 只有 45/1,689 恰好相等。
* **它是演出字段，不是 gameplay 射速**：T-34 12.7mm #81184 的 Wait 0.2，而同弹药 #81197 的 `TempsEntreDeuxTirs`=0.8（每 0.8 s 一次逻辑射击；FX 以 0.2 s 节拍轮播）；A-10 #91316=0.005，其弹药 #91317/#91318 Fx=0.005、Tirs=0.2。实际命中/扣弹节奏看 `TAmmunition.TempsEntreDeuxTirs/TempsEntreDeuxSalves`（与 `TAmmunition.NbTirParSalves`、`Salves` 等）。旧文“演出长度 = 开火动作持续时间 ÷ WaitBetweenShot”未有数据验证，列为 open question。
* 典型：0.2（32 个，最多）、0.1（26）、0.05（24）、0.4（12）、0.06（11）。改它请同步三处并先克隆（见 §5/§6）。

### 2.3 WorldImpact（可选；只有两个合法值）

* **104/161 有（64.6%）**，列表长度恒 1，项是 `TableString`；`Bushmaster` **84**、`Mitrailleuse` **20**；**57/161 没有**（35.4%，多为防空炮、直升机舱门机枪、航炮、部分机炮）。按单位加权（1,484 对）：Mitrailleuse 752、Bushmaster 563、无 169。
* **不是 ObjectReference，也不是开火声**。两个值各是一个 1 元素列表，正好等于 `TMimeticWorldDescriptor #113619.Happenings`（4 键 MapList）的两个键：

| #113619.Happenings 键 | → 值 | 含义（数据） |
|---|---|---|
| `['Bushmaster']` | `TContinuousSoundImpactHappening #113620` | 低节奏 #113624/#113625（SFX_Impact_Ground_Autocannon_1/2.wav）、高节奏 #113626/#113627（SFX_Impact_Bushmaster.wav）；WaitBetweenShotLimit 0.12 |
| `['Mitrailleuse']` | `TContinuousSoundImpactHappening #113621` | 四个声道全 #113628（Bullet/SFX_Impact_Ground_Bullet_1_01.wav）；WaitBetweenShotLimit 0.12 |
| `['impact']` | TCompositeHappening #113622 | = [#113623 TImpactHappening, #113629 TImpactHappening]（全局 impact 画面+声音） |
| `['impactWithoutSound']` | TImpactHappening #113623 | 无声画面层 |

* 结论（**推测**，高可信）：`WorldImpact` 是“开火期间连续命中世界/目标”的**命中声类别选择器**（选 map 里的 TContinuousSoundImpactHappening），不是视觉粒子、不是开火声。两个类别都有 `WaitBetweenShotLimit=0.12`，可能按节拍选 low/high cadence 声，但未实测。
* 字符串 `Bushmaster`/`Mitrailleuse` 在全库除本字段外只作为 #113619 的 MapList 键出现。**别发明第三个字符串**；缺省（57 个原版）合法；空列表/多元素无样本。

### 2.4 目标位置 / 飞行时间命中：成对的物理属性名

* 161/161 成对、同后缀 161/161。14 个值（N=1–14）：**1:88、2:21、3:15、4:5、5:9、6:8、7:5、8:2、9:2、10:2、11–14 各 1**。T-34 #81184 = `TargetPositionTurret2` / `FlyingTimeAndHit2`；A-10 #91316 = `...Turret1` / `...Hit1`；Chieftain #81282 = `...Turret2` / `...Hit2`。
* **与炮塔字段的对应**：全库 14 对名字**全部**出现在 `TTurretTwoAxisDescriptor`（1,025 个带 pair）；`TTurretUnitDescriptor` 273 个只覆盖 Turret1–3、`TTurretInfanterieDescriptor` 223 个只覆盖 Turret2（步兵链无 Firing）。带同名字段的车型炮塔合计 1,025+273=1,298 个。
* **逐单位校验**（1,167 单位 / 1,695 个 `(unit,key,firing)` 条目）：**1,689 条**的炮塔同名字段与 firing 两字段逐字相等；2 条失配 = `Unit_ProtoBatal_PACT #20282`（炮塔 #55487 无 pair 且 TirContinu=False）；4 条无对应 tag 挂载 = `Unit_Barge_OTAN #20259` / `Unit_Barge_PACT #20260`（tag2/tag3）。在这 1,689 条中 1,688 条的弹药 `TempsEntreDeuxFx==WaitBetweenShot`。
* **`SousMobile` 的 tourelleN 数字与后缀 N 一致 160/161**，唯一例外 **#81535**（AMX-30B2：SousMobile `Fx_tourelle3_tir_01`，但 pair 是 `TargetPositionTurret1`/`FlyingTimeAndHit1`，该单位 weapon_effet_tag4/5 挂在 tourelle1）。所以 `SousMobile` 是真实模型 FX 骨骼/挂点名，**不是**炮塔索引。
* **改动规则**：这两字段要成对一起改，并把目标炮塔描述符的同名字段改成同值（只改一侧会失配；FI-T3）。名字是纯字符串，无引用完整性检查。
* 注意：全部 161 个 firing 都在 `tir_c` 链里；`tir` 主炮（如 T-34 #53659 主炮）没有这套 pair，也没有 Firing。原版没有单边 pair（0/161）。

## 3. 分布 / 引用 / 共享（总表）

| 统计 | 数值 |
|---|---|
| firing 入边（仅 composite[0]） | 298 条 / 298 composite；覆盖 161/161；入度 1:112、2:19、3:13、4:5、5:2、6:3、7:2、9:4、11:1 |
| 被 Actions 间接引用 | 1,695 条 / 1,167 模板（5,175 模板的 22.6%）/ 1,167 单位；平均 1.45 条/模板 |
| Actions 键 | 全 3 段 `[weapon_effet_tagN,'tir_c',slot]`；tag1 838、tag3 402、tag2 292、tag4 90、tag5 36、tag6 13、tag7 8、tag8 6、tag9 4、tag10 2、tag11–14 各 1；slot1 1,524、slot2 119、slot3 22、slot4 22、slot5–8 各 2 |
| composite 共享 | top #59002 220 条 Actions、#59139 106、#59386 95、#60681 79、#77308 59、#60045 42、#77339 37…；140 个 composite 只被 1 条用 |
| 单位 | 1,167 / 1,832 个带外观模板的 TUniteAuSolDescriptor（63.7%）；1,167 模板 = 1,167 单位（1 单位 1 模板，0 模板多单位）；1,484 对 (unit,firing) |
| 每单位 firing 数 | 1:967、2:145、3:20、4:27、5:3、8:3、10:2（最大 Najin / MH60_DAP_US 各 10） |
| 每 firing 单位数 | 1:67、2:23、3:16、4:6、5:4、6:9、7:9、8:3、9:3、12:2、14/15/16/18/20 各1、21:2、23/31/35/37/41/49/62/72/98/106/159/249 各1 |
| 用量 Top（单位/模板） | #81184 249、#81282 159、#81463 106、#81821 98、#91459 72（Mirage 系）、#91439 62、#81473 49、#91367 41、#81872 37、#82236 35、#81955 31 |
| 共享大节点 | firing #81184 3 composite/249；TActionCall #103479 16、#103445 15；TPinnableValue：7 个基础变量各 161、parWait 0.2 变量 #102841 32 个描述符 |

* **没有其它引用者**：全库 ObjectReference 递归扫描中，指向 TFiringHappening 的只有 `TCompositeHappening.SubHappenings`（298 条，均在 index 0）。`TDepictionTemplate.Actions` 值全是 TCompositeHappening（不是 Firing 直挂）；没有 TImpactHappening/TSelectHappening/TMimeticWorldDescriptor 入边。
* **所有 161 个都有效**（0 孤儿），所有 298 个 firing-composite 都从模板 Actions 可达；所有 1,167 个模板都从单个 TUniteAuSolDescriptor 的 ApparenceModel→Depiction→carrier→template 链可达。
* **“TUniteDescriptor 2,641 个不用”**：步兵/其他类（TUniteDescriptor）无 Firing；1167 个使用者全部是 TUniteAuSolDescriptor。
* **composite 兄弟**：239 `[Firing, Sound]`、54 单 `[Firing]`、5 `[Firing, Seq]` → 多数是“特效+声音”，54 个是**无声**形态（没有 TSoundHappening，不要误以为 Firing 自己会发声）。

## 4. 典型样本

### 4.1 T-34/85M（12.7mm 连发 MG，tag3）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28611
  └ Depiction → TTimelyReceiverFactoryCarrier #41578
    └ DepictionTemplate → TDepictionTemplate #53658
      └ Actions['weapon_effet_tag3','tir_c','1'] → TCompositeHappening #59002（220 条 Actions 用）
        ├ [0] TFiringHappening #81184（3 个 composite / 249 模板 / 249 单位）
        │     ActionDescriptor → #94121 TActionDescriptorLaunchEffetOnSousMobile
        │       SousMobile "Fx_tourelle2_tir_01"，MaxDuration 3.0，LocalVariables 9
        │       EffetToLaunch → #102842 TActionCall
        │         Action = TRAN[167] FX_Dest01_Batiment_Base_66_100_Call；NamedParams 13
        │     WaitBetweenShot 0.2 ; WorldImpact ["Mitrailleuse"]
        │     TargetPositionTurret2 / FlyingTimeAndHit2
        └ [1] TSoundHappening #81185（12.7mm 声，不在本类）
炮塔 #53660（TagIndex 2）同 pair；挂载 #70665 tag3 / TirContinu=True
弹药 #81197: TempsEntreDeuxFx 0.2 ; TempsEntreDeuxTirs 0.8 ; NbTirParSalves 10
```

**T-34 的三个武器键只有 tag3（12.7mm MG）用本类**：tag1/tag2 主炮的 `tir` 是 `TSequencingActionHappening → TActionDescriptorLaunchEffetOnSousMobile`（见 §4.1 的 tag1 = #59858/#81182/#94119/#102835）；烟雾、残骸、移动等键也不是 TFiringHappening（全模板 Actions 0 个 Firing 直挂或非 tir_c 键）。不要把主炮或烟雾接到本类；本类只负责连发机枪/机炮的 `tir_c`。

### 4.2 A-10 Thunderbolt II（30mm/25mm 机炮，tag1/tag2）

```text
Unit_A10_Thunderbolt_II #20557
 → ApparenceModel #32299 → Depiction #45196 → TDepictionTemplate #56838
   Actions ['weapon_effet_tag1','tir_c','1'] 和 ['weapon_effet_tag2','tir_c','1'] 都 → TCompositeHappening #77142
     [0] TFiringHappening #91316 → ActionDescriptor #100753 → TActionCall #106663
         Action = FX_Prod_Batiment_Base_Smoke_100_Call
         WaitBetweenShot 0.005 ; WorldImpact ["Bushmaster"] ; TargetPositionTurret1 / FlyingTimeAndHit1
         SousMobile "Fx_tourelle1_tir_01"
     [1] TSoundHappening #89804
   tag3/tir 仅 → TSoundHappening #59045（导弹声，无 Firing）
炮塔 #56839 同 pair；挂载 #77143（tag1）/ #77144（tag2）都 TirContinu=True；
弹药 #91317（Arme 40，NbTirParSalves 10）/#91318（Arme 3）TempsEntreDeuxFx 0.005
#91316 只被 2 个单位用（A-10、AV-8B Harrier II）
```

### 4.3 Chieftain Mk 10（共用 firing #81282 的第二大样本）

`Unit_Chieftain_Mk_10 #18949` → template `#48906` → key `['weapon_effet_tag3','tir_c','1']` → composite `#59139` → firing `#81282`（Wait 0.2、`['Mitrailleuse']`、Turret2/Hit2、`Fx_tourelle2_tir_01`）→ descriptor `#94215` → TActionCall `#102920`。炮塔 `#48908` 同 pair；挂载 `#62089` tag3 TirContinu=True；弹药 `#81720` Fx 0.2 / Tirs 0.8 / NbTirParSalves 10。**#81282 被 159 个单位/模板共用**。

## 5. 怎么用 / 怎么改（可操作清单）

1. **先找键，不搜类**：`Unit → Modules['ApparenceModel'] → Depiction → DepictionTemplate → Actions`。只找 3 段 `[EffectTag,'tir_c',slot]` 的键；值进 `TCompositeHappening`，`SubHappenings[0]` 就是 TFiringHappening。`tir` 键（T-34 主炮 tag1/tag2）没有本类。
2. **整树克隆**：从 T-34 `#59002` 或 A-10 `#77142` 克隆。递归包含：composite、firing、ActionDescriptor、9 个 LocalVariables 中要改的变量、变量指向的 TConstant*、EffetToLaunch 的 TActionCall（共享时必须克隆）、改声音时的 [1] TSoundHappening→TSoundDescriptor→TSoundStream，以及模板/单位链（Depiction→carrier→template）。
3. **改连发节奏**：同步改 `firing.WaitBetweenShot`、克隆描述符的 `parWaitBetweenShot.InitialValue`、该挂载 `Ammunition.TempsEntreDeuxFx`（原版 161/161 与 1,688/1,689 一致）。不要改 `TempsEntreDeuxTirs/TempsEntreDeuxSalves` 来调演出。到底哪一个被引擎读，未测（FI-T1/T2）。
4. **改特效**：克隆描述符上改 `SousMobile`、`MaxDuration`；克隆 TActionCall 上改 `Action` 或 `NamedParams`。`Action` 原版只用 3 个“建筑/烟雾”名，别被名字误导。`NamedParams` 有 13 键，9 个变量 + 4 常量，整表写回。
5. **改目标/命中绑定**：`TargetPosition…` 与 `FlyingTime…` 成对同后缀 N；同时改炮塔描述符的这两字段。只改 firing 或炮塔一侧会失配（FI-T3）。`SousMobile` 别用索引反推。
6. **WorldImpact**：从 `['Bushmaster']` / `['Mitrailleuse']` 选一个，或像 57/161 那样不写；不要发明值。它选的是 #113619 的连续命中声类别，不是开火声。
7. **弹数/首延迟看变量，不看本类**：演出变量 `parShotCount`、`parInitialShotDelay`、`parWaitBetweenShot`、`parInitialSpeed` 在 LocalVariables；原版 `parShotCount`/`parInitialShotDelay` 初值为空 `#160`，`parDestination`/`parTravelDuration` 无初值。要改就克隆变量+常量，并改克隆 TActionCall.NamedParams 的引用。真正逻辑弹数 = `TAmmunition.NbTirParSalves × Salves × NbrProjectilesSimultanes`。
8. **换/加/删结构**：新连发武器复制整条 `[Firing, Sound]` 的 `tir_c` 链（如 #59002），在模板 Actions 新增 `[EffectTag,'tir_c',slot]`；挂载 `EffectTag` 与键首段一致、`TirContinu=True`、slot ≤ 炮塔 NbFX（原版 slot 1..8）。静音可照原版 54 个单 Firing composite 只留 [0]；要出声在 [1] 加 TSoundHappening。不要用在 `tir` 或步兵 2 段键（原版 0 例）。
9. **别动共享**：firing #81184 被 3 composite/249 模板/249 单位；TActionCall #103479 16 个描述符；0.2 的 parWait 变量 #102841（常量 #106698）32 个描述符；7 个基础变量各被 161 个共享。全部先克隆再改，否则连累供体单位。不要动全局 #113619/#113620/#113621/#113622/#113623。

## 6. 坑（易错）

* **schema 只有 5 字段**：没有“弹数/连发次数/声音键”。不要凭字段名想象出 `ShotCount`/`SoundKey`/`Burst`——它们不存在；`parShotCount` 只是 ActionDescriptor 的局部变量。
* **WaitBetweenShot 是三处镜像**，与 `parWaitBetweenShot` 161/161、与弹药 `TempsEntreDeuxFx` 1,688/1,689 同值；只改一处易无效/不一致。不要把它当逻辑射速（T-34 MG 0.2 vs 0.8）。
* **T/F 名字是软字符串**：成对、同后缀、与炮塔字段逐字一致（1,689/1,691）。只改一边会错配；2 个原版已知失配（ProtoBatal_PACT）不要学。
* **SousMobile 不是炮塔索引**：160/161 巧合一致；#81535 AMX-30B2 用 `Fx_tourelle3_tir_01` 配 `TargetPositionTurret1`。找真实 FX 骨骼；slot 号在 Actions 键第 3 段。
* **WorldImpact 不是开火声**：可选 List<TableString>，只有 Bushmaster/Mitrailleuse 两个值；对应 #113619.Happenings 的连续命中声（TContinuousSoundImpactHappening）。开火声在兄弟 TSoundHappening。
* **声音在兄弟节点**：239 个 [Firing, Sound]；54 个单 Firing 是无声的。换开火声要改 [1] TSoundHappening，不是本类。
* **共享重灾区**：49/161 firing 被多 composite；298 composite 被 1,695 条 Actions 用（#59002 220 条）；33/47 TActionCall 共享；34 个变量中 7 个被 161 描述符共享、0.2 的 parWait 变量被 32 共享。整树克隆（含变量、常量、TActionCall）。
* **描述符 1:1 但字段不能省**：161/161 有 9 LocalVariables / MaxDuration 3.0 / EffetToLaunch / SousMobile；LocalVariables 集合恰等于 NamedParams 的 9 个变量引用，删变量或换引用会破坏绑定。
* **变量名 ≠ NamedParams 键**：`parTravelDuration` ↔ 键 `parFlyDuration`；`parDestination` 无初值、`parTravelDuration` 无初值、`parShotCount`/`parInitialShotDelay` 初值为空 `#160`。不要随意给它们设常量。
* **只在 tir_c 用**：1,695 条全 `tir_c`；`tir`、步兵 2 段、直挂、全局 impact 都是 0。不要给主炮 `tir` 硬塞 Firing。
* **异常数据不要当模板**：`Unit_ProtoBatal_OTAN #20281`（0.3 vs 0.2）、`Unit_ProtoBatal_PACT #20282`（无 pair/TirContinu=False）、`Unit_Barge_OTAN #20259` / `Unit_Barge_PACT #20260`（无匹配挂载）、`#81535`（SousMobile 例外）。克隆用 T-34 #59002 / A-10 #77142 / Chieftain #59139。
* **别改全局** #113619.Happenings / #113620 / #113621；也别把全局 `impact` 复合（#113622，含 TImpactHappening #113623/#113629）与 weapon effect 混为一谈。

## 7. 实验规格（全部 `not_run`，详见 JSON `tests`）

| id | 内容 | 预期 / 判读 |
|---|---|---|
| FI-T1 | 克隆 T-34 tag3：A 只改 Wait；B 只改 parWait 初值；C 两者都改 0.05；D 原样 | 判断 Wait 还是 parWait 驱动节拍；若都无效→还要 TempsEntreDeuxFx |
| FI-T2 | 只改 ammo TempsEntreDeuxFx→0.05；另组三者同改；原样对照 | 判断弹药字段是否才是节拍；检查逻辑命中/弹药是否变化 |
| FI-T3 | 克隆 A-10，分别只改 firing pair / 两边都改 / 只改炮塔 / 只改 FlyingTime | 验证 T/F 软绑定与 parDestination/parFlyDuration 的运行时填充 |
| FI-T4 | WorldImpact：Mitrailleuse→Bushmaster；删；写非法/空列表；原样 | 验证命中声类别；合法值只有 Bushmaster/Mitrailleuse；不改变开火声 |
| FI-T5 | 删 Firing 只留声音 / 清空 composite / 换 Seq / 原样，比较伤害与 FX | 验证 Firing 是否仅演出；若删后命中/伤害下降则参与命中链 |
| FI-T6 | parShotCount→3.0；parInitialShotDelay→1.0；ammo NbTirParSalves→3；原样 | 找“弹数/首延迟”到底在哪；看空常量 #160 的默认 |
| FI-T7 | 改共享 TConstantFloat #106698 vs 完整克隆变量+常量改；原样 | 验证 32 个描述符共用 0.2 组时的联动；证明要克隆到底 |
| FI-T8 | 克隆 T-34 firing，把 ActionDescriptor 换成 A-10 #100753 / 只换 EffetToLaunch | 验证整条描述符才是特效来源、Firing 只是包壳 |

## 8. 未确定 / open questions

1. 节拍到底读 `WaitBetweenShot`、`parWaitBetweenShot` 还是 `TempsEntreDeuxFx`？三者原版一致但权威不明；为什么要三处重复写未解。
2. Firing 仅做视觉，还是参与曳光/命中/伤害计算？（删 Firing 是否影响伤害未测。）
3. T/F 物理属性名是否就是给 `parDestination`/`parTravelDuration`（161/161 无初值）赋值的运行时键？两个变量在 161 个描述符间完全共享（各 1 个对象），多个单位同时开火会不会互相污染？
4. WorldImpact 怎么被引擎读取：直接拿 List<TableString> 做 #113619.Happenings 的键去选 TContinuousSoundImpactHappening，还是另有滤镜/表面语义？57 个缺省回退是什么？空/多元素会怎样？
5. `parShotCount`/`parInitialShotDelay` 初值都是空 `#160`（可能默认 0）——是否被引擎按弹药覆盖？MaxDuration=3.0 与 Wait=0.005/0.2 实际产生多少 FX 弹数？旧文“时长÷Wait”未证。
6. `parInitialSpeed` 的 4 档值（180000/300000/40000/22000）物理单位未知；只影响视觉粒子还是弹道？parFluidFriction 恒 0.01、parTirPhysic 恒 True 的实际作用未测。
7. Firing 能否合法用于 `tir`（原版 0 例）、与 TSequencingActionHappening 是否能互换？放入 `tir` 键会怎样？
8. 已知异常数据（ProtoBatal ×2、Barge ×2、AMX-30B2 SousMobile）是否引擎容忍的遗留、是否造成 bug/无声，未知。
9. WorldImpact 两个 TContinuousSoundImpactHappening 都有 WaitBetweenShotLimit=0.12 与 low/high cadence；它如何与 firing.Wait（0.005 等）互动？Mitrailleuse 的四个声道全指同一个 #113628 是否代表机枪只有一种命中声？
10. Action 的 3 个 TRAN 名（FX_Prod_Batiment…/FX_Dest01_Batiment…/FX_Capture_Batiment…）为何被用作开火弹道；它们与 13 个 par* 参数如何产生曳光/落点，TRAN 定义/签名在 NDF 里不可见。

## 9. 来源与证据

* **数据**：[everything.ndfbin](../../../data/ndf/everything.ndfbin) 全库只读重算（core/ndf.py + %TEMP% 脚本，2026-12-21）；[schema_reference.json](../../../data/reports/schema_reference.json) 的 TFiringHappening 条目；`component_audit.json`（bigmek 旧结构：5 props，2 个旧中文说明）。
* **同族深档**：[TCompositeHappening.md](TCompositeHappening.md) §2.2/§3/§4/§5（SubHappenings、T-34 三链、#113619 map、#113620/#113621）、[TActionDescriptorLaunchEffetOnSousMobile.md](TActionDescriptorLaunchEffetOnSousMobile.md) §2（4 字段：161 个绑定）、[TActionCall.md](TActionCall.md) §2（13 NamedParams、9 变量、键≠变量名、空常量）、[TTurretTwoAxisDescriptor.md](TTurretTwoAxisDescriptor.md)、[TTurretUnitDescriptor.md](TTurretUnitDescriptor.md) §2.1（273 对、TF 与 tir_c 对齐）、[TSoundHappening.md](TSoundHappening.md)（开火声在兄弟节点、连发不用 Repetition）。
* **浅层/总览**：[03-visual.md](../03-visual.md) L15–21/L35–47/L177–182/L226；[NDF_WEAPONS.md](../../NDF_WEAPONS.md) L189–210（Wait=两发间隔、WorldImpact 旧称“弹着特效名”、无 NbShot、演出长度猜测）；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.7（Actions 键 = EffectTag、tir/tir_c）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.2–3.3（声音走 TSoundHappening→TSoundDescriptor→TSoundStream）。
* **社区/实作**：rd_mod [aps.py](../../../archive/research/rd_mod-src/development/tools/runtime/weapon_targets/aps.py) L54–58/L88–100（克隆 #127002 TFiringHappening 作为 native bridge、patch 5 字段、配 [Firing, Sound #59045]）；[verify_data.py](../../../archive/research/rd_mod-src/development/tools/runtime/weapon_targets/verify_data.py) L176–182（断言两 pair==炮塔两字段、ActionDescriptor==launch、SousMobile==anchor）；[missile.md](../../../archive/research/rd_mod-src/missile.md) L447（第三炮塔同时写炮塔和 TFiringHappening）；[XJU9_ZTZ_99A_CHI.unit.wsd](../../../archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd) L548–590（WSD 中 @object_98 TFiringHappening 5 字段实作）。
* **Toolkit 文档**：[effects.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md) L53–61（parPower/parShotCount/parWaitBetweenShot/parInitialShotDelay/parFluidFriction/parTirPhysic/parTirTendu 的编辑器语义——只说明参数，未提类名/WorldImpact）；[weapons.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md) L55–76（NbTirParSalves/TempsEntreDeuxTirs/TempsEntreDeuxSalves）。
* **RTTI**：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6171–6175（TFiringHappening / Instance / 池）。
* **web_search**：查过 `"TFiringHappening" Wargame Red Dragon`、`"WaitBetweenShot" Wargame`、`Wargame Red Dragon "WorldImpact" "Mitrailleuse"`、`"TCompositeHappening" "TFiringHappening"` —— 未找到直接讲解 TFiringHappening 的公开资料；只找到 WARNO modding 帖的 TCompositeHappening 例子（Steam）与 Wargame modding wiki 的通用 TCompositeHappening 笔记，未作为语义依据。
