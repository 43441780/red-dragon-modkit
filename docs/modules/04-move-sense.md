# 04 · 移动与感知模块（move-sense）

> 数据：原版 `data/ndf/everything.ndfbin`（Build 131544；375 类 / 126,019 对象）。**实例数**=该类对象数；**覆盖单位**=沿 ObjectReference 反查到 `TUniteAuSolDescriptor`（2,204）或 `TUniteDescriptor`（2,641：2,227 个 `Company_*`、360 个 `Missile_*`、23 个 `Building_*` 等）去重后的个数。
> 换算（Toolkit `values-and-ownership.md`）：距离 m = raw / 74.2857142857；速度、加速度（km/h、km/h/s）= raw / 52；角度 = 弧度 × 180/π。`DATA_MODEL.md` 另记：步兵速度 raw/78；舰船 raw/520 得 km/h 再 ÷1.852 得节。表内以 raw 为主，“→”后为换算值。
> 置信度只评“一句话作用”；逐字段作用未实测的标**推测**。`#id`=对象 id，`M{X}`=单位 `Modules` 列表里键为 X 的项，`→`=ObjectReference。

## 总览

| 类名 | 中文名 | 实例数 | 一句话 | 置信度 |
|---|---|---:|---|---|
| `TMouvementHandlerLandVehicleDescriptor` | 陆上载具移动处理器描述符 | 211 | 陆/步/舰的速度、加减速、转向、公路加成（1,663 单位） | 确定 |
| `TMouvementHandlerHelicopterDescriptor` | 直升机移动处理器描述符 | 69 | 直升机速度、爬升、机动、质量（262 单位） | 确定 |
| `TMouvementHandlerAirplaneDescriptor` | 固定翼飞机移动处理器描述符 | 279 | 固定翼速度、高度、起落架、物理配置引用（1:1） | 确定 |
| `TMouvementHandler_GuidedMissileDescriptor` | 制导导弹移动处理器描述符 | 73 | 360 个 `Missile_*` 的飞行速度、转向、失控扰动 | 确定 |
| `TFuelModuleDescriptor` | 燃料模块描述符 | 281 | 油量容量与满油可移动时长（1,730 单位） | 确定 |
| `TScannerConfigurationDescriptor` | 观瞄配置描述符 | 99 | 四通道视野/探测距离与光学强度（2,229 单位） | 确定 |
| `TModernWarfareScannerModuleDescriptor` | 现代战争·扫描器模块描述符 | 27 | 只存一个 `VisibilityRollRule` 引用，是观瞄→识别判定的桥 | 确定 |
| `TModernWarfareVisibilityRollRule` | 现代战争·可见性判定规则 | 27 | 识别基础概率 + 重试间隔 + 两个共享描述符引用 | 确定 |
| `TModernWarfareVisibilityRollRuleDescriptor` | 现代战争·可见性判定规则描述符 | 1 | 全局 12 个识别修正量（距离带、时间、移动、重复尝试） | 推测 |
| `TModernWarfareDistanceMultiplierRollRuleDescriptor` | 现代战争·距离倍率判定规则描述符 | 1 | 全局 6 个“距离→概率倍率”参数（4→1，指数 3） | 推测 |
| `TVisibilityModuleDescriptor` | 可见性（隐蔽）模块描述符 | 21 | 单个 `UnitStealthBonus` 隐蔽倍率（2,229 单位） | 确定 |
| `TModernWarfareExperienceModuleDescriptor` | 现代战争·经验模块描述符 | 2 | `CanWinExperience`、被动经验速率、击杀加成（2,587 单位） | 确定 |
| `TAirplanePhysicsConfiguration` | 飞机物理配置 | 284 | 每架固定翼一份的气动几何、舵面、发动机参数（279 个在用） | 确定 |

## TMouvementHandlerLandVehicleDescriptor

**1) 作用与置信度 · 确定** — 陆上载具/步兵/舰船共用的移动处理器：基础速度、公路加成、加减速、转向时间。证据：211 个实例全部被 `TModuleSelector(MouvementHandlerController).Default` 引用，覆盖 1,663 个单位；2,204/2,204 个单位的 `UnitMovingType` 与其 handler 的同名字段一一相等（1,663 + 直升机 262 + 固定翼 279 = 2,204）。

**2) 关键属性**（n=211）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `Maxspeed` | Float32 | 基础速度 raw；km/h=raw/52（步兵 /78；舰船 /520→km/h，/1.852→节） | 1170–36400，中位 3640（70 km/h）；T-34 2600=50 km/h |
| `UnitMovingType` | Int32 | 移动方式，必须与单位对象自身字段相同 | 5 履带 63、3 轮式轻 49、8 两栖履带 35、9 海军 28、7 两栖轮 24、2 轮式重 8、1 步兵 4 |
| `SpeedBonusOnRoad` | Float32 | 公路加成：road=base×(1+x)；176/211 写（35 个不写） | 0.1–2.667，中位 0.833；T-34 1.2 → 基速×2.2=110 km/h |
| `MaxAcceleration` | Float32 | 加速度 raw，km/h/s=raw/52 | 910–4550，中位 1300=25 km/h/s；T-34 1300 |
| `MaxDeceleration` | Float32 | 减速度 raw，换算同上 | 2600（176）、2210（30）、4030（4）、9100（1）；T-34 2600=50 km/h/s |
| `TempsDemiTour` | Float32 | 转向/半转时间（秒） | 0.1–20，中位 4；3（65）、4（42）、5（35）；T-34 5.0 |
| `VehicleSubType` | UInt32 | 车体子类 1 轮式/2 步兵/3 两栖/4 舰船；148/211 写 | 3:59、1:57、4:28、2:4；写了的 148 个与 `UnitMovingType` 严格配对 |
| `CriticalEffectModule` | ObjectReference | → `TCriticalEffectModuleDescriptor`（机动受击效果），211/211 | 7 个不同目标；T-34 → `#34437`（与其 CriticModule.Default 同一个） |

- **3) 调用关系** — 引用 `TCriticalEffectModuleDescriptor`（211/211）。被引用：211 个 `TModuleSelector.Default`（ControllerName 全为 `MouvementHandlerController`，各带 1 个 Selection 过滤器）→ 1,663 个 `TUniteAuSolDescriptor.M{MouvementHandler}`。T-34：`Unit_T34_85M #19914` → selector `#22640`（filter `#34410` → OR `#47305`：ParamId 11 ∈ {1,2}）→ `#36088` → `#34437`；`#36088` 被 83 个单位共用。
- **4) 拼装提示** — 克隆 `#36088`（T-34）最直观；同类替补 `#34546`（步兵，122 单位）、`#34648`（履带战车，58 单位）。设 `Maxspeed`、`UnitMovingType`（与单位自身一致）、`SpeedBonusOnRoad`（无加成一般不写）、`TempsDemiTour`、`MaxAcceleration`、`MaxDeceleration`、`VehicleSubType`（配对：1→2、2/3→1、7/8→3、9→4，5/6 不写），并把 `CriticalEffectModule` 指向本单位 `CriticModule.Default`（T-34 同为 `#34437`）。坑：原件共享（83 单位）；单位自身另有 `UnitMovingType` 和 `VitesseCombat`（T-34 是 5 / 2600，1,651/1,663 个陆上单位二者相等），改 `Maxspeed` 要顺手核 `VitesseCombat`；`TerrainsToIgnoreMask`（Int8，26/211，值 16/24/26）含义未知；Selector 的 ControllerName 写 `"MouvementHandlerController"`。
- **5) 待验证 / 实验** — ① 复制 `Unit_T34_85M`，`#36088.Maxspeed 2600→3900`：看兵牌 50→75 km/h、公路 110→165 km/h；再把 `MaxAcceleration 1300→2600`，看 0→极速是否约减半。② 同单位 `SpeedBonusOnRoad 1.2→0.0`：公路速度若 110→50 km/h，即证实 `base×(1+x)`；否则另有修正。

## TMouvementHandlerHelicopterDescriptor

**1) 作用与置信度 · 确定** — 直升机专属移动处理器（`MouvementHandlerController`）：速度、爬升、周期变距/尾桨机动、过载、质量与旋翼面积。证据：69 个实例全部 `UnitMovingType=6`，被 69 个 selector.Default 引用，覆盖 262 个单位；262+279（固定翼）=541=全库 `UnitMovingType=6` 的单位数。

**2) 关键属性**（n=69）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `Maxspeed` | Float32 | 速度 raw；km/h=raw/52 | 9360–18200 → 180–350 km/h；中位 14040=270；Mi-24 `#44442` 17160=330 |
| `UpwardSpeed` | Float32 | 爬升速度；Toolkit 注明用 km/h：raw/52 | 1300–3900 → 25–75；主值 2080（40）、3900（75）、2600（50） |
| `CyclicManoeuvrability` | Float32 | 周期变距（俯仰）机动输入 | 40–130，中位 100；130（17）、80（13）、100（12） |
| `TorqueManoeuvrability` | Float32 | 尾桨/偏航机动输入 | 30–120，中位 80；60（17）、100（15）、120（12） |
| `GFactorLimit` | Float32 | 过载/转弯限制 | 1.8–3.5，中位 2.5；2.5（22）、3.5（18）、1.8（12） |
| `MaxInclination` | Float32 | 最大倾角（疑为度，未换算） | 60–89；89（49）、60（12）、80（7）、75（1） |
| `Mass` | Float32 | 质量（供升力/机动计算，单位未注明） | 1800–50000，中位 5300；Mi-24 11000 |
| `TempsDemiTour` | Float32 | 转向/半转时间（秒） | 2.0（39）、5.0（30） |

- **3) 调用关系** — 引用 `TCriticalEffectModuleDescriptor`（69/69 全指同一个 `#43694`）。被引用：69 个 `TModuleSelector.Default`（`MouvementHandlerController`）→ 262 个 `TUniteAuSolDescriptor.M{MouvementHandler}`。不在 T-34 链（T-34 走 Land `#36088`）。例：`Unit_MI24_Hind`→`#44442`（17 单位共用）、`Unit_UH1H_Huey`→`#43758`（12）、`Unit_AH1E_Cobra`→`#43796`（11）、`Unit_MI_17`→`#44228`（23）。
- **4) 拼装提示** — 克隆 `#44442`（Mi-24，17 单位）、`#44228`（Mi-8/17，23）或 `#43758`（UH-1H，12）。设 `Maxspeed`、`UpwardSpeed`、`CyclicManoeuvrability`、`TorqueManoeuvrability`、`GFactorLimit`、`MaxInclination`、`Mass`、`TempsDemiTour`，按需 `RotorArea`（80–800）、`MaxAcceleration`/`MaxDeceleration`（1040/1560/2080 三档）、`WeaponSabordAngle`（13/69，弧度：1.571/2.094/4.712=90°/120°/270°）。`CriticalEffectModule` 原版全共用 `#43694`，要独立受击表就一起克隆并改指。坑：原件共享先克隆；`LateralSpeed` 69 个全是 2600（raw/52=50 km/h，Toolkit 未确认换算）；`MaxInclination` 直接是度，别乘 180/π；selector ControllerName `"MouvementHandlerController"`，单位 `UnitMovingType=6`。
- **5) 待验证 / 实验** — ① 复制 `Unit_UH1H_Huey`：`#43758.Maxspeed 11440→15600`（220→300 km/h）、`UpwardSpeed 2080→3900`（40→75 km/h），看兵牌与爬升。② 复制 `Unit_AH1E_Cobra`：`#43796.CyclicManoeuvrability 130→40`、`GFactorLimit 3.5→1.8` 看转向/悬停是否变钝；或 `Mass 4300→12000` 看爬升是否变慢。

## TMouvementHandlerAirplaneDescriptor

**1) 作用与置信度 · 确定** — 固定翼专属：速度、飞行/最低高度、起落架骨骼名、飞行物理配置引用。证据：279 个实例被 279 个 selector.Default 引用，与 279 个固定翼 `TUniteAuSolDescriptor` 一一对应（1:1，各 1 单位）；`UnitMovingType` 恒 6。

**2) 关键属性**（n=279）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `Maxspeed` | Float32 | 速度 raw，km/h=raw/52 | {52000:108, 46800:75, 39000:70, 31200:23, 57200:2, 26000:1} → 500–1100 km/h，常见 1000/900/750 |
| `FlyingAltitude` | Float32 | 巡航飞行高度；m=raw/74.2857（同距离换算） | {65000:96, 52000:76, 26000:63, 39000:36, 78000:8} → 350–1050 m；中位 700 |
| `MinimalAltitude` | Float32 | 最低高度；换算同上 | {13000:95, 10400:77, 5200:58, 7800:36, 15600:8, 2600:5} → 35–210 m；中位 140 |
| `PhysicsConfiguration` | ObjectReference | → `TAirplanePhysicsConfiguration`，279/279 各不同 | 1:1，279 个不同目标 |
| `UnitMovingType` | Int32 | 恒 6（与直升机同值） | 6（279/279） |
| `CriticalEffectModule` | ObjectReference | → `TCriticalEffectModuleDescriptor`（279 全指 `#45192`） | 1 个共享目标 |
| `GunMuzzleSpeed` | Float32 | 机炮初速；279 全 300000（不是 km/h 口径） | 常量 300000 |
| `FrontLandingGearMeshNodeName` | TableString | 前起落架骨骼名；279 全相同（另 3 个字符串见拼装提示） | `"Train_Avant"` |

- **3) 调用关系** — 引用 `TAirplanePhysicsConfiguration`（`PhysicsConfiguration`，279/279，279 个不同目标）、`TCriticalEffectModuleDescriptor`（279→`#45192`）。被引用：279 个 `TModuleSelector.Default`（`MouvementHandlerController`）→ 279 个 `TUniteAuSolDescriptor.M{MouvementHandler}`；每个实例仅 1 个单位用。不在 T-34 链。
- **4) 拼装提示** — 克隆现成飞机的 handler（如 `Unit_rfa_Tornado_IDS` 的 `#47193`；1:1，所以直接改只影响那架飞机），并克隆它的 `PhysicsConfiguration`（`#58896`）再把 `PhysicsConfiguration` 改指新副本。设 `Maxspeed`、`FlyingAltitude`、`MinimalAltitude`、`UnitMovingType=6`；4 个起落架字符串只有模型骨骼名不同才改（原版全同：前=`Train_Avant`、后=`Train_Arriere`、子外观=`Landing Gear`、物理属性=`InShowRoom`）；`GunMuzzleSpeed` 原版恒 300000。坑：漏改 `PhysicsConfiguration` 会共用供体的物理；从整机克隆时也别把原 handler/physics 一起复制——原件是 1:1；飞行高度是“高度”不是地面射程，同样 /74.2857；别把这对类挂到直升机（同为 `UnitMovingType=6`，但走 Heli 类）。
- **5) 待验证 / 实验** — ① 复制 `Unit_rfa_Tornado_IDS`：`#47193.Maxspeed 52000→57200`（1000→1100 km/h）、`FlyingAltitude 52000→78000`（700→1050 m），看兵牌速度与地图上的巡航高度。② 克隆 `#58896`：`MaxG 20→9`、`AgilityRadiusInMeter 400→600`，测盘旋半径/180° 转向；若不变说明这两个只是编辑期参数。

## TMouvementHandler_GuidedMissileDescriptor

**1) 作用与置信度 · 确定** — 制导导弹的飞行处理器：顶速、加速度、转向率上限、受控/失控时的随机扰动、推进特效键。证据：73 个实例全部被 360 个 `Missile_*`（`TUniteDescriptor`）的 `M{MouvementHandler}` 直接引用；这些导弹同时挂 `GuidedMissile`（`TModuleGuidedMissileDescriptor`，仅 3 个实例）。Toolkit `missiles.md` 有逐字段说明。

**2) 关键属性**（n=73）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `Maxspeed` | Float32 | 顶速，km/h=raw/52（Toolkit 明示） | 20800–1040000 → 400–20000 km/h；中位 208000=4000；`#102869` 780000=15000 |
| `MaxAcceleration` | Float32 | 加速度，km/h/s=raw/52 | 15600–104000，中位 65000=1250 km/h/s；104000（24）、26000（12） |
| `AutoGyr` | Float32 | 每次更新转向上限 = 值×0.2 度（Toolkit） | 11–80，中位 30；21–50 居多；`#102869` 30 |
| `TempsDemiTour` | Float32 | 转向/半转输入；73 个全为 0.1 | 0.1（常量） |
| `RangeChaos` | Float32 | 受控飞行的随机修正幅度 | 600（31）、800（34）、1000（8）；`#102869` 600 |
| `ChaosSpeed` | Float32 | 随机速度 | 5–20，中位 10；10（37）、15（30） |
| `AutoGyrWhenUncontrollable` | Float32 | 失控后每次更新转向上限，同 值×0.2 度 | 1–30；30（33）、10（32） |
| `RotationSpeedWhenUncontrollable` | Float32 | 失控旋转阶段增量 | 0.1–30；10（38）、15（29）、30（4） |

- **3) 调用关系** — 引用：无 ObjectReference 字段。被引用：360 个 `TUniteDescriptor.M{MouvementHandler}` **直挂**（无 `TModuleSelector`），73 个实例覆盖 360 个导弹单位（中位 2 个/实例）；`#103167` 被 44 个（AIM-9 系列等）、`#106665` 24 个（Maverick/Vikhr 等）。T-34 不在链上；导弹链例：`Missile_SAM_9M336_salvex3 #94153` → `M{MouvementHandler}`→`#102869`，`M{GuidedMissile}`→`#102868`。
- **4) 拼装提示** — 按用途选模板：AAM `#103167`（44 单位）、AGM `#106665`（24）、SAM `#102869`（15）、反舰 `#106173`（11）、TOW `#103237`（15）。设 `Maxspeed`、`MaxAcceleration`、`AutoGyr`、`RangeChaos`、`ChaosSpeed`、`AutoGyrWhenUncontrollable`、`RotationSpeedWhenUncontrollable`、`AngleMaxForRandomMouvUncontrollable`（1–10，中位 3.1）、`TimeMin/MaxBetweenRandomMoveWhenUncontrollable`（0.5、1.0）。`TempsDemiTour` 恒 0.1；3 个 FX token 全是字符串键（`fx_propulsion_on`、`fx_propulsion_off`、`fx_fire`）。坑：**必须直挂在 `TUniteDescriptor.Modules` 的 `MouvementHandler` 上**（这一槽没有 selector）；导弹单位是 `TUniteDescriptor` 不是 `TUniteAuSolDescriptor`，companion 是 `M{GuidedMissile}`；`AutoGyr` 是“×0.2 度/更新”的钳制，不是度/秒；73 个实例共享给 360 个单位，先克隆。
- **5) 待验证 / 实验** — ① 复制一个 SAM 导弹单位（如 `Missile_SAM_9M336_salvex3`）：`#102869.Maxspeed 780000→390000`，同距离飞行时间应约翻倍；`AutoGyr 30→80` 应转得更急、截击弧更小。② `AutoGyrWhenUncontrollable 10→30`、`ChaosSpeed 10→20`：失控（诱饵/干扰）后应漂移更快、更散，需慢放观察。

## TFuelModuleDescriptor

**1) 作用与置信度 · 确定** — 燃油容量与满油可移动时长（`FuelController`）。证据：281 个实例 → 1,730 个单位（所有带 Fuel 槽的 `TUniteAuSolDescriptor`）；Toolkit 给出消耗公式；T-34 的 550/400 与手册一致。

**2) 关键属性**（n=281）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `FuelCapacity` | Float32 | 油箱容量（相对量；Toolkit 未给物理单位），消耗公式的分子 | 45–6500，中位 550（p25=300，p75=1000）；T-34 550 |
| `FuelMoveDuration` | Float32 | 满油全速可移动的**秒数**（不是公里）；消耗公式的分母 | 60–2000，中位 500（p25=400，p75=650）；T-34 400 |
| `ControllerName` | TableString | 恒 `"FuelController"` | 281/281 |

- **3) 调用关系** — 引用：无。被引用：281 个 `TModuleSelector.Default`（`FuelController`，各带 1 个 Selection）→ 1,730 个 `TUniteAuSolDescriptor.M{Fuel}`。2,204 个 `TUniteAuSolDescriptor` 中 474 个没有 Fuel：全部 372 个步兵 + 32 个舰船，另 70 个为空中/轮式/两栖。T-34：`M{Fuel}` → selector `#28607` → `#41574`（5 单位共用）。
- **4) 拼装提示** — 克隆 `#41574`（T-34，5 单位）或 `#34679`（80 单位）；设 `FuelCapacity`、`FuelMoveDuration`，selector ControllerName 写 `"FuelController"`。公式：`baseFuelUsePerUpdate = FuelCapacity / FuelMoveDuration * 0.2`（Toolkit）；满油“续航秒数”即 `FuelMoveDuration` 的尺度（rd_mod 的 FPV 记录 1800 s @200 km/h = 100 km 可印证）。坑：`FuelMoveDuration` 名字像距离，其实是秒（HANDOVER 专门提醒）；只改 `FuelMoveDuration` 会按反比改燃耗；只改 `FuelCapacity` 会按正比改总续航；原件共享；步兵/舰船原版没有 Fuel，缺省语义（无限油？）未验证。
- **5) 待验证 / 实验** — ① 复制 `Unit_T34_85M`：`#41574.FuelMoveDuration 400→200`，满油连续行驶应约 200 秒耗尽（每次更新耗 550/200×0.2=0.55）；看燃油条。② `FuelCapacity 550→1100`，同样速度下满油时长应约 ×2；或 →55 应约 40 秒耗尽。

## TScannerConfigurationDescriptor

**1) 作用与置信度 · 确定（`UnitType` 编号为推测）** — 单位的四通道观瞄配置：地面/低空视野与探测距离、光学强度、对空/对海特化。字段和距离换算有 Toolkit 支撑。`UnitType` 按所属单位交叉统计：1→1,626 个地面单位、4→279 个固定翼、6→36 个（32 舰船+4 两栖）；未写的 21 个实例对应 262 架直升机/25 个建筑等——所以“1 地/4 空/6 舰”是**推测**但拟合很齐。

**2) 关键属性**（n=99）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `PorteeVision` | Float32 | 通用/地面视野距离，m=raw/74.2857 | 260000（70）→3500、364000（19）→4900；范围 3500–5600 m；T-34 260000 |
| `DetectionTBA` | Float32 | 低空/通用探测距离（Toolkit：low-altitude detection；schema 直译“对空”） | 364000（78）→4900、416000（18）→5600、624000（1）→8400；T-34 364000 |
| `OpticalStrength` | Float32 | 地面光学强度（档位，非米）；78/99 写 | 40–220；60（21）、120（19）、80（17）、170（11）；T-34 40 |
| `OpticalStrengthAltitude` | Float32 | 空中光学强度（档位）；95/99 写 | 10–900，中位 80；常见 40/80/20；T-34 20 |
| `SpecializedOpticalStrengths` | MapList | {目标类型:强度} 特化；原版只有键 6（舰） | 93/99 写；{6:40/60/80/120/170/220}，中位 80；T-34 {6:40} |
| `SpecializedDetections` | MapList | {目标类型:距离 raw} 特化；键 4=飞机、6=舰 | 96/99 写；4: 416000–2340000→5600–31500 m；6: 364000–1040000→4900–14000 m；T-34 {4:416000, 6:1040000} |
| `UnitType` | Int32 | 观瞄类型：1 地面 / 4 固定翼 / 6 舰船（交叉统计，推测）；78/99 写 | 1:41、6:20、4:17；未写=直升机/建筑等；T-34 1 |
| `PorteeVisionTBA` | Float32 | 低空/对空视野距离；35/99 写 | 恒 364000=4900 m；T-34 未写 |

- **3) 调用关系** — 引用：无。被引用：98 个 `TModuleSelector.Default`（`ScannerConfigurationController`）+ 2 个 `TUniteDescriptor.M{ScannerConfiguration}` 直挂（FakeTargetInGeoDB `#114260`、FakeTargetForShowRoom `#115169` → 同一 `#113843`）；覆盖 2,229 单位（2,204 陆军/空勤 + 23 Building + 2 FakeTarget）。T-34：`M{ScannerConfiguration}` → selector `#22899` → `#36337`（24 单位共用）。
- **4) 拼装提示** — 克隆 `#36337`（T-34，24 单位）做坦克；按角色用 `#34471`（362 单位，OpticalStrength 80）、`#34425`（208，40）、`#45202`（123 架固定翼，`OpticalStrengthAltitude`=150、无地面强度）。设 `PorteeVision`、`DetectionTBA`、`OpticalStrength`、`OpticalStrengthAltitude`、`SpecializedDetections`（键 4 飞机/6 舰）、`SpecializedOpticalStrengths`（键 6 舰）、`UnitType`；按需 `PorteeVisionTBA`、`OpticalStrengthAntiradar`（10/99 写：300 或 500）。坑：距离 raw 才除 74.2857，强度是档位不是米；`SpecializedDetections` 写 0 会覆盖成“该通道 0 范围”（Toolkit）；固定翼配置常只有 `OpticalStrengthAltitude` 没有 `OpticalStrength`（78/99 写），拿飞机模板做陆军要补地面强度；`UnitType`/键编号与战斗目标通道不是一套；`#36337` 被 24 单位共用，先克隆；selector 用 `"ScannerConfigurationController"`。
- **5) 待验证 / 实验** — ① 复制 `Unit_T34_85M`：`#36337.PorteeVision 260000→520000`（3500→7000 m）、`DetectionTBA 364000→728000`（4900→9800 m），看视野圈/被发现距离。② `OpticalStrength 40→220`（或 `OpticalStrengthAltitude 20→900`）：应只让光学检定变强而半径不变；再把 `SpecializedDetections{4}` 由 416000 改 0，看对飞机探测是否归零（Toolkit：0 可覆盖常距）。

## TModernWarfareScannerModuleDescriptor

**1) 作用与置信度 · 确定** — 识别判定的入口，只有 `VisibilityRollRule` 一个行为字段；27 个实例的该字段与 27 条规则一一对应，覆盖 2,229 个单位。不是扫描范围配置（那是 `TScannerConfigurationDescriptor`）。

**2) 关键属性**（n=27）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `VisibilityRollRule` | ObjectReference | → `TModernWarfareVisibilityRollRule`（每条不同） | 27/27 写，27 个不同目标；T-34 → `#47333` |
| `ControllerName` | TableString | 恒 `"ScannerController"` | 27/27 |
| `_ShortDatabaseName` | TableString | 内部短名，仅 1/27 写 | `"ScannerModuleDescriptor"` |

- **3) 调用关系** — 引用 `TModernWarfareVisibilityRollRule`。被引用：26 个 `TModuleSelector.Default`（`ScannerController`）+ 2 个直挂（FakeTarget 两个对象 → `#113841`）；覆盖 2,229 单位。T-34：`M{Scanner}` → selector `#20875` → `#34426`（232 单位共用）→ `VisibilityRollRule` → `#47333`。
- **4) 拼装提示** — 克隆 `#34426`（T-34，232 单位）或常用的 `#34445`（630 单位，SHORAD）、`#34472`（536）。要定制判定，先克隆规则 `#47333`，再把 `VisibilityRollRule` 改指新规则；只换 module 不换 rule 等于没改。设 `ControllerName="ScannerController"`，selector 的 ControllerName 也是 `"ScannerController"`。坑：这一节没有别的可调字段，概率/间隔/距离修正全在 rule 与其两个描述符里；`#34426`、`#47333` 都各被 232 单位共用，先克隆。
- **5) 待验证 / 实验** — ① 复制 `Unit_T34_85M`，克隆 `#34426` 与 `#47333`，`TimeBetweenEachIdentifyRoll 15→1`：看敌方把 T-34 标成“已识别”的延迟是否约缩为 1/15。② `IdentifyBaseProbability 0.133→1.0`：首次掷骰即成功；改 0 看是立刻识别（Toolkit 的 bypass）还是永不识别。

## TModernWarfareVisibilityRollRule

**1) 作用与置信度 · 确定（公式部分推测）** — 一条识别判定规则：基础成功率、重试间隔，并引用共享的修正描述符；27 条规则与 27 个 scanner module 1:1。字段与相关公式见 Toolkit `movement-sensors.md` 的 “Identification rule”；各修正项如何相加未实测。

**2) 关键属性**（n=27）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `IdentifyBaseProbability` | Float32 | 每次识别的基础成功率（0–1）；Toolkit 的 chance 公式 base 项；恰好 0 跳过掷骰 | 23/27 写；0.13–1.0，中位 0.30；常见 0.2667/0.2/0.3；T-34 0.133 |
| `TimeBetweenEachIdentifyRoll` | Float32 | 重试间隔（秒）；Toolkit：随机重试要 > 约 0.0001 | 24/27 写；1–30，中位 6；常见 8/4/3/10/15；T-34 15 |
| `VisibilityRuleDescriptor` | ObjectReference | → `TModernWarfareVisibilityRollRuleDescriptor`（全局单例 `#59026`，12 个修正量） | 27/27 同指 `#59026` |
| `DistanceMultiplierRule` | ObjectReference | → `TModernWarfareDistanceMultiplierRollRuleDescriptor`（全局单例 `#59027`，6 个距离倍率） | 27/27 同指 `#59027` |

- **3) 调用关系** — 引用 `TModernWarfareVisibilityRollRuleDescriptor`、`TModernWarfareDistanceMultiplierRollRuleDescriptor`。被引用：`TModernWarfareScannerModuleDescriptor.VisibilityRollRule`（27 个 module ↔ 27 条 rule）。T-34：`#34426` → `#47333`（base 0.133、间隔 15，232 单位共用）→ `#59026` / `#59027`。全库 4/27 不写 `IdentifyBaseProbability`、3/27 不写 `TimeBetweenEachIdentifyRoll`（`#56407`、`#58907`、`#113842` 两项都空，`#55653` 只缺 base），缺省行为未知。
- **4) 拼装提示** — 克隆 `#47333`（T-34，232 单位）或 `#47381`（0.2667/8 秒，536 单位）、`#47366`（630 单位）。只调 `IdentifyBaseProbability`/`TimeBetweenEachIdentifyRoll` 可继续共用两个描述符；要动描述符，先把 `#59026`、`#59027` 深拷贝并把新 rule 的两个引用改指副本。坑：`IdentifyBaseProbability=0` 按 Toolkit 是“跳过掷骰”不是必败；T-34 的 0.133 是原版原值、明显低于常见的 0.2667；缺字段的默认值未知，别克隆 `#56407` 这类缺字段的规则；27 条 rule 与 27 个 module 联动，克隆时一对一起做。
- **5) 待验证 / 实验** — ① 复制 `Unit_T34_85M`，克隆 rule：`TimeBetweenEachIdentifyRoll 15→1`，看敌方识别 T-34 的延迟是否约缩到 1/15。② `IdentifyBaseProbability 0.133→1.0`：首掷必中；再试 0.0，看是立刻识别（bypass）还是永不识别，把 Toolkit 的说法钉死。

## TModernWarfareVisibilityRollRuleDescriptor

**1) 作用与置信度 · 推测** — 识别判定的“修正量表”：全局唯一 `#59026`，12 个 Float32，被 27 条规则全部引用。没有任何文档解释其字段；含义来自字段名 + Toolkit 对距离带比例和两个“modifier”的说明，Time 系列与确切公式归属未实测。

**2) 关键属性**（n=1）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `ShortDistancePercent` | Float32 | 近距离带边界，占有效距离的比例（Toolkit） | 0.1（10%） |
| `MediumDistancePercent` | Float32 | 中距离带边界（同上） | 0.5（50%） |
| `ShortDistanceModifier` | Float32 | 近距离概率修正项（Toolkit：distance term） | 1.0 |
| `MediumDistanceModifier` | Float32 | 中距离概率修正项 | 0.1 |
| `Time1ForAlreadyIdentifyModifier` | Float32 | 已识别后再判的时间阈值（秒？推测）；另有 Time2、Time3 | 10（Time2=20、Time3=30） |
| `IdentifyAgainLessThanTime1Modifier` | Float32 | 落在对应时间阈值内的再识别概率修正（推测）；另有 2、3 | 0.3（2=0.2、3=0.1） |
| `MovingTargetModifier` | Float32 | 目标移动测试通过时的加项（Toolkit） | 0.05 |
| `SeveralIdentifyModifier` | Float32 | 每次先前识别尝试的累加项（Toolkit） | 0.05 |

- **3) 调用关系** — 引用：无。被引用：`TModernWarfareVisibilityRollRule.VisibilityRuleDescriptor`（27/27 → `#59026`）；经 27 条 rule → 27 个 scanner module 覆盖 2,229 单位。T-34：`#47333.VisibilityRuleDescriptor` → `#59026`。
- **4) 拼装提示** — 全库唯一实例 `#59026`，没有同类可抄：克隆它（12 个字段全有值）并把新 rule 的 `VisibilityRuleDescriptor` 改指副本。只改 rule 级概率/间隔时不必动它。坑：原地改 `#59026` 会一次改掉 2,229 个单位的识别；时间字段量纲（疑为秒）与 `IdentifyAgainLessThanTime…` 的触发条件未证实；`MovingTargetModifier` 按 Toolkit 是给“移动测试通过的目标”加概率，不是隐蔽惩罚。
- **5) 待验证 / 实验** — ① 复制 `Unit_T34_85M`，克隆 rule + 本描述符；`ShortDistanceModifier 1.0→0.0`：比较目标在约 1/3 与 2/3 有效距离处被识别的耗时，近距加成应消失。② `MovingTargetModifier 0.05→0.5`：行驶车辆应比静止时明显更快被识别；无差别则说明没走这条链。

## TModernWarfareDistanceMultiplierRollRuleDescriptor

**1) 作用与置信度 · 推测** — 识别概率的“距离倍率曲线”：近端 4×、远端 1×、指数 3；另有一组移动时用的同值参数。全库唯一 `#59027`，被 27 条规则共享。Toolkit 只列出 `DistanceMultiplierRule` 引用，没给公式；字段含义按名推断。

**2) 关键属性**（n=1）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `MultiplierAtMinRange` | Float32 | 最小距离端的概率倍率 | 4.0 |
| `MultiplierAtMaxRange` | Float32 | 最大距离端的概率倍率 | 1.0 |
| `ProbabilityExponent` | Float32 | 距离插值指数（推测：越大越偏向近距） | 3.0 |
| `MultiplierAtMinRangeWhileMoving` | Float32 | “移动时”最小距离端倍率（谁移动未注明） | 4.0 |
| `MultiplierAtMaxRangeWhileMoving` | Float32 | “移动时”最大距离端倍率 | 1.0 |
| `ProbabilityExponentWhileMoving` | Float32 | “移动时”插值指数（推测） | 3.0 |

- **3) 调用关系** — 引用：无。被引用：`TModernWarfareVisibilityRollRule.DistanceMultiplierRule`（27/27 → `#59027`）；覆盖 2,229 单位。T-34：`#47333.DistanceMultiplierRule` → `#59027`。
- **4) 拼装提示** — 全库唯一 `#59027`：深拷贝后把新 rule 的 `DistanceMultiplierRule` 改指副本；设两端倍率与指数。`WhileMoving` 那组原版与静止值完全相同，无法对比出何时生效。坑：单例原地改全局生效；`ProbabilityExponent=3` 的插值式（`min+(max-min)*t^e` 还是别的）未证实，别当线性；移动分支的“移动”指目标还是射手未注明。
- **5) 待验证 / 实验** — ① 复制 `Unit_T34_85M`，克隆 rule 与描述符；`MultiplierAtMinRange 4.0→1.0`：贴脸与 3500 m 处识别概率应变成同一水平，近距优势消失。② `ProbabilityExponent 3.0→1.0`：在 3 个距离测识别耗时，曲线应由陡变直；若无变化，字段可能没启用或公式不同。

## TVisibilityModuleDescriptor

**1) 作用与置信度 · 确定** — 单位的光学隐蔽倍率（`VisibilityController`）：越高越难被光学发现，0 当 1（Toolkit）。证据：21 个实例、19 个带值（0.05–3.0），覆盖 2,229 单位；T-34 的 `#34418`（1.0）被 1,631 个单位共用。

**2) 关键属性**（n=21）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `UnitStealthBonus` | Float32 | 隐蔽/隐身倍率，越大越难被光学发现；0 当 1（Toolkit） | 19/21 写；0.05–3.0，19 个互异值；1.0（1,631 单位）、2.0（250）、1.5（166）、2.5（115）、3.0（10：F-117、狙击/蛙人）；T-34 1.0 |
| `ControllerName` | TableString | 恒 `"VisibilityController"` | 21/21 |
| `_ShortDatabaseName` | TableString | 仅 1/21 写 | `"VisibilityModuleDescriptor"` |

- **3) 调用关系** — 引用：无。被引用：20 个 `TModuleSelector.Default`（`VisibilityController`，各带 1 个 Selection）+ 2 个 `TUniteDescriptor.M{Visibility}` 直挂（FakeTargetInGeoDB `#114260`、FakeTargetForShowRoom `#115169` → `#114266`）；覆盖 2,229 单位。T-34：`M{Visibility}` → selector `#20867` → `#34418`（1,631 单位共用）。
- **4) 拼装提示** — 克隆 `#34418`（T-34，1.0，1,631 单位）做普通单位；潜行/侦察用 `#34541`（2.0，250 单位）、`#34653`（1.5，166）、`#34555`（2.5，115）、`#35959`（3.0，10：F-117、狙击/蛙人）。只设 `UnitStealthBonus` + `ControllerName="VisibilityController"`（selector 同名）。坑：这是**乘数**不是百分比，2.0 ≠“+2%”；原版最大 3.0，>3 未验证；`#47205`（24 个单位，多为建筑）与 `#114266` 不写该字段——缺省不是 0（0 会当 1），缺省实际取什么未知；`#34418` 被 1,631 单位共用，先克隆。
- **5) 待验证 / 实验** — ① 复制 `Unit_T34_85M`，克隆 `#34418`：`UnitStealthBonus 1.0→3.0`，记录敌方侦察车在多远发现 T-34；若约缩到 1/3，隐蔽是乘在发现距离上。② `1.0→0.0`：按 Toolkit 应回到 1.0 的行为（不是完全隐形）。

## TModernWarfareExperienceModuleDescriptor

**1) 作用与置信度 · 确定** — 单位的经验获取与晋升参数（`ExperienceController`）：是否可涨经验、被动速率、击杀加成。证据：全库只有 2 个实例——`#34416`（2,131 单位，`CanWinExperience=True`）与 `#34811`（456 单位，不写该布尔）；字段与 Toolkit `units.md` 的经验公式一致。

**2) 关键属性**（n=2）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `CanWinExperience` | Bool | 允许正常经验获取/晋升；缺省疑为 false | 仅 1/2 写（`#34416`=True）；T-34 True |
| `ExperienceGainBySecond` | Float32 | 被动经验速率；Toolkit：每次合格更新 +value×0.2 | 2/2 都是 0.1（若 5 次/秒即 0.1/s） |
| `KillExperienceBonus` | Float32 | 击杀经验 = 目标 XP 值 × 此系数（Toolkit） | 2/2 都是 2.5 |
| `ControllerName` | TableString | 恒 `"ExperienceController"` | 2/2 |

- **3) 调用关系** — 引用：无。被引用：2 个 `TModuleSelector.Default`（`ExperienceController`）→ 2,587 单位（2,204 `TUniteAuSolDescriptor` + 383 个有 Experience 的 `TUniteDescriptor`：360 Missile + 23 Building）。`#34416` 2,131 单位；`#34811` 456 单位（383 `TUniteDescriptor` + 73 `TUniteAuSolDescriptor`）。T-34：`M{Experience}` → selector `#20865` → `#34416`。
- **4) 拼装提示** — 克隆 `#34416` 做可涨经验的单位；要“不晋升”就克隆 `#34811`（没有 `CanWinExperience`），或在副本上显式设 false（未验证等价）。设 `ExperienceGainBySecond`、`KillExperienceBonus`、`CanWinExperience`。无任何 ObjectReference 字段，selector ControllerName 用 `"ExperienceController"`。坑：全库仅 2 个实例、被 2,131 / 456 单位共享，改原件会波及上千单位；`CanWinExperience` 缺省语义未测；`×0.2` 是 Toolkit 的 per-update 系数，别把 `0.1` 当“每秒 0.1 级”。
- **5) 待验证 / 实验** — ① 复制 `Unit_T34_85M`，克隆 `#34416`：`CanWinExperience true→false`，击杀几个单位后看经验条/晋升是否停止。② `KillExperienceBonus 2.5→10.0`、`ExperienceGainBySecond 0.1→0`：击杀应给约 4 倍 XP，待机不再涨经验。

## TAirplanePhysicsConfiguration

**1) 作用与置信度 · 确定（逐字段作用推测）** — 每架固定翼一份的飞行物理配置：机身/翼面积/质量/推力、舵面角行程、气动与控制增益；由 `TMouvementHandlerAirplaneDescriptor.PhysicsConfiguration` 引用。引用结构 279/279 一一对应是确定的；逐字段作用主要按名推断。

**2) 关键属性**（n=284；括号内为该值频次）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围 |
|---|---|---|---|
| `AirplaneLength` | Float32 | 机身长度，米 | 3.8–15.7，中位 14.1；15.7（91）、14.1（51）、10.8（48） |
| `MassInTons` | Float32 | 质量（吨） | 0.05–35，中位 10.66；Tornado IDS `#58896`=28 |
| `WingSizeInM2` | Float32 | 机翼面积（m²） | 0.32–80，中位 34.77；Tornado 47.77 |
| `EnginePowerInTons` | Float32 | 发动机推力（字段名“吨”，疑为吨力） | 2–30，中位 8；Tornado 15 |
| `AgilityRadiusInMeter` | Float32 | 机动半径（米） | 150–600，中位 400；400（114）、300（56）、350（41）；Tornado 400 |
| `MaxG` | Float32 | 最大过载（MinG 恒 −3） | 20（261）、9（12）、17.1（8）、16（3） |
| `AileronAngularRangeInDeg` | Float32 | 副翼角行程（度）；另有 Elevator、Rudder 同族字段 | 12–18，中位 15；15（173）、12.5（49）、16（48）；Tornado 15 |
| `LiftQuality` | Float32 | 升力品质（无量纲）；DragQuality 另计 | 2.06–5，中位 4；4.0（92）、2.95（53）、5.0（43）；Tornado 4.5 |

- **3) 调用关系** — 引用：无。被引用：`TMouvementHandlerAirplaneDescriptor.PhysicsConfiguration`（279/279，279 个不同目标，1:1）；另有 5 个无引用实例 `#114277`–`#114281`（48–51 个属性，含两个 3.8 m / 0.05 t 的小型配置）。T-34 不在链上。
- **4) 拼装提示** — 先克隆某型飞机的 handler（如 `Unit_rfa_Tornado_IDS` 的 `#47193`），再克隆其 `PhysicsConfiguration`（`#58896`）并改指。先设 `AirplaneLength`、`MassInTons`、`WingSizeInM2`、`EnginePowerInTons`、`AgilityRadiusInMeter`、`MaxG`、三组舵面角（`ElevatorAngularRangeInDeg` 11–25、`RudderAngularRangeInDeg` 10–20；Tornado 15/15/10）；`DragQuality` 1–10（中位 5）。手感用 `RollStrength`/`RollSoft`（0.271–2.5 / 0.003–0.3）、`PitchStrength`/`PitchSoft`、`YawStrength`/`YawSoft`、`AltitudeStrength` 0.4–0.82、`AltitudeSoft` 1.32–4.55、`SpeedStrength` 0.4、`SpeedIntegralCoefficient` 0.2、`SpeedMaxFactor` 10、`SpeedMaxDistance` 100；`RollAdjust` 恒 2500。坑：每架固定翼的 handler 与 physics 都是 1:1，克隆后不改 `PhysicsConfiguration` 就会动到原飞机；`GeometryTuningDone`/`GameplayTuningDone`/`ServoControl_*_TuningDone` 像编辑器标记，不要当玩法开关；`Position*` 坐标与 `*OverLength` 系数可能依赖模型尺寸；这里的数值已是米/吨/度，**不要**再 /74.2857 或乘 180/π。
- **5) 待验证 / 实验** — ① 复制 `Unit_rfa_Tornado_IDS`，克隆 `#58896`：`MassInTons 28→14`（或 `EnginePowerInTons 15→30`）看加速/爬升；`MaxG 20→9`、`AgilityRadiusInMeter 400→600` 测盘旋半径/转向。② `AileronAngularRangeInDeg 15→18`、`RollStrength 1.99→0.5` 看滚转响应，对比 180° 滚转时间。

## 实验候选清单

| 优先级 | 类 / 字段 | 改法 | 预期观察 |
|---|---|---|---|
| P0 | `TMouvementHandlerLandVehicleDescriptor.Maxspeed` | T-34 `#36088`：2600→3900 | 兵牌 50→75 km/h；公路 110→165 km/h |
| P0 | `TMouvementHandlerLandVehicleDescriptor.SpeedBonusOnRoad` | T-34：1.2→0.0 | 公路 110→50 km/h，检验 `base×(1+x)` |
| P0 | `TMouvementHandlerLandVehicleDescriptor.MaxAcceleration` | T-34：1300→2600 | 0→极速约减半（25→50 km/h/s） |
| P0 | `TFuelModuleDescriptor.FuelMoveDuration` | T-34 `#41574`：400→200 | 满油行驶时长约减半，油条掉得更快 |
| P1 | `TFuelModuleDescriptor.FuelCapacity` | T-34：550→1100 | 同速下满油续航约 ×2 |
| P0 | `TScannerConfigurationDescriptor.PorteeVision` / `DetectionTBA` | T-34 `#36337`：260000→520000；364000→728000 | 3500→7000 m；4900→9800 m，视野/被发现距离随之变化 |
| P1 | `TScannerConfigurationDescriptor.OpticalStrength` | T-34：40→220 | 半径不变，对地光学检定变强/更快 |
| P1 | `TScannerConfigurationDescriptor.SpecializedDetections{4}` | T-34：416000→0 | 对飞机探测强制归零（Toolkit：0 覆盖常距） |
| P1 | `TVisibilityModuleDescriptor.UnitStealthBonus` | T-34 `#34418`：1.0→3.0 | 被发现距离大致缩为 1/3（记录实测） |
| P1 | `TModernWarfareVisibilityRollRule.TimeBetweenEachIdentifyRoll` | 克隆 T-34 的 `#47333`：15→1 | 识别标签出现快约 15 倍 |
| P1 | `TModernWarfareVisibilityRollRule.IdentifyBaseProbability` | 0.133→1.0（或 0） | 首掷必中；0 检验“跳过掷骰”语义 |
| P1 | `TModernWarfareVisibilityRollRuleDescriptor.ShortDistanceModifier` | 克隆 `#59026`：1.0→0.0 | 近距离识别加项消失 |
| P2 | `TModernWarfareDistanceMultiplierRollRuleDescriptor.MultiplierAtMinRange` | 克隆 `#59027`：4.0→1.0 | 近距倍率优势消失，全距离同倍率 |
| P2 | `TMouvementHandlerHelicopterDescriptor.Maxspeed` / `UpwardSpeed` | UH-1H `#43758`：11440→15600；2080→3900 | 220→300 km/h；爬升 40→75 km/h |
| P2 | `TMouvementHandlerAirplaneDescriptor.Maxspeed` / `FlyingAltitude` | Tornado IDS `#47193`：52000→57200；52000→78000 | 1000→1100 km/h；活动高度 700→1050 m |
| P2 | `TAirplanePhysicsConfiguration.MaxG` / `AgilityRadiusInMeter` | Tornado `#58896`：20→9；400→600 | 转弯半径变大、盘旋变钝 |
| P2 | `TMouvementHandler_GuidedMissileDescriptor.Maxspeed` / `AutoGyr` | `#102869`：780000→390000；30→80 | 同距离飞行时间约 ×2；转弯更急 |
| P2 | `TMouvementHandler_GuidedMissileDescriptor.AutoGyrWhenUncontrollable` / `ChaosSpeed` | `#102869`：10→30；10→20 | 失控后乱飞更快（需慢放） |
| P1 | `TModernWarfareExperienceModuleDescriptor.CanWinExperience` | 克隆 `#34416`：true→false | 击杀后 XP/晋升停止 |
| P2 | `TModernWarfareExperienceModuleDescriptor.KillExperienceBonus` | 2.5→10.0 | 击杀 XP 约 4 倍（按 Toolkit 公式） |
