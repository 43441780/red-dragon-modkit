# TAirplanePhysicsConfiguration — 固定翼飞机物理配置（深度档案）

> 状态 **needs_test** · 置信度 **确定**（数据面：59 字段/284 实例/引用/共享/值模板全部全库回算；运行时公式与部分单位/轴按名推断，未实测，见 §10/§11）
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）；以下计数为本轮 2026-12-21 全库重算。
> 机器可读版：[TAirplanePhysicsConfiguration.json](../../../data/modules/deep/TAirplanePhysicsConfiguration.json) · 作者 deep-airplanephysics · 2026-12-21
> 未启动游戏、未改 NDF；§11 全部是 **not_run** 实验规格。

## 1. 一句话 & 数据速览

**每架固定翼一份的飞行物理参数卡**：59 个声明字段（机体几何、翼面/质量/推力、舵面尺寸与偏角、升/阻/过载、飞控增益、部件位置、调参标记），由 279 个 `TMouvementHandlerAirplaneDescriptor.PhysicsConfiguration` **一对一**引用；全库 284 个对象，另 5 个无入边孤儿。279 份在用配置只有 **45 种值模板**（克隆为主），不是逐机真实气动模型。

| 项 | 实测值（everything.ndfbin 回算） |
|---|---|
| 类 / class_id | `TAirplanePhysicsConfiguration`，class_id **153** |
| 声明属性 | **59** 个（属性 id 905–968 中 57 个 + 1625、1626）：54 Float32 + 4 Bool + 1 UInt32（`AirplaneType`）；无 ControllerName、无 ObjectReference、无 `_ShortDatabaseName`/`ClassNameForDebug` |
| 实例 | **284**；id 56843–58904 内 278 个 + 113437（`Unit_Mirage_IIIE2Z_SA`）+ 孤儿 114277–114281；id 多数间隔 7–8、不连续 |
| 填充 | 46/59 属性 284/284 有值；13 个可选（见 §3 表） |
| 入边 | **279** 条，全部来自 `TMouvementHandlerAirplaneDescriptor.PhysicsConfiguration`；279 个不同目标 = 279 个 handler（**1:1 双射**）；无其它类引用 |
| 出边 | **0** 个 ObjectReference；无字符串/无 ControllerName；不是模块，不挂 Modules |
| 覆盖单位 | 279 个 `TUniteAuSolDescriptor` 固定翼（279 个 handler → selector → `Modules['MouvementHandler']` 各 1 个） |
| 孤儿 | **5** 个：#114277–#114281；无任何入边；#114280/#114281 是在用模板的精确克隆，#114277 独立，#114278/#114279 是 3.8 m/0.05 t 的极端配置 |
| 值模板 / 共享 | 在用 **45** 种全字段值 tuple（284 个共 48 种）；最大模板 25 架（F-4/F-111/Su-24/JH-7 等）；原版无跨单位共享同一个对象，但大量“同值克隆” |
| 常量 | 284/284：`MinG=-3`、`RollAdjust=2500`、`SpeedMaxFactor=10`、`SpeedMaxDistance=100`；近常量：`CoefficientDeTrainee` 0.05（在用全）、`SpeedStrength` 0.4（278/279）、`SpeedIntegralCoefficient` 0.2（275/279） |
| T-34 | **不在链上**：T-34 用 `TMouvementHandlerLandVehicleDescriptor #36088` |

## 2. 它做什么：挂接链与 native 证据

```text
Unit_A10_Thunderbolt_II #20557  (TUniteAuSolDescriptor)
├─ Modules['MouvementHandler'] → TModuleSelector #32303
│    ├ ControllerName = "MouvementHandlerController"
│    ├ Selection = [#34410]（共享 filter）
│    └ Default → TMouvementHandlerAirplaneDescriptor #45200
│          ├ Maxspeed 26000.0 / FlyingAltitude 26000.0 / MinimalAltitude 5200.0
│          ├ PhysicsConfiguration → TAirplanePhysicsConfiguration #56843   ← 本类（53 字段有值）
│          └ CriticalEffectModule → #45192
├─ Modules['CriticModule'] → selector #32296 → #45192
└─ Modules['Position'] → selector #32297 → #45194
```

- **它是什么**：`TMouvementHandlerAirplaneDescriptor`（固定翼移动处理器）持有的“气动/飞控参数卡”。速度、巡航/最低高度、炮口初速、起落架名字都在 handler；本类存的是机体几何、质量/推力、舵面/翼面尺寸与偏角、升/阻/过载、Strength/Soft/Integral 控制增益、部件位置、AnticipationTime 与 4 个 TuningDone。它本身**没有引用、没有控制器名、没有行为脚本**——纯数值配置。
- **谁读它**：没有数据层引用，只有 native 代码。`WarGame3.exe` 只读字符串里 `TAirplanePhysicsConfigurationProxy`/`AirplanePhysicsConfiguration`/`TAirplanePhysicsConfiguration` 之后紧接全部 59 个字段名（59/59 命中，22796492–22797608）；RTTI 有 `TAbstractAirplanePhysicsConfiguration`、`TAirplanePhysicsConfigurationProxy`、`TAirplanePhysicsConfiguration` 以及 `TMouvementHandlerAirplane`/`Descriptor`。说明它是 C++ native 类，由飞机移动处理器读取；**没有函数级反汇编，公式未证**。
- **为什么这么像“模板表”**：279 份在用配置只有 45 种值 tuple，19 架 F-16C/Mirage 2000/Su-27M/Eurofighter/J-35F 只差少数几项；这说明它更像“按档位复制的飞行手感配置”，不是每架飞机独立制作的真实气动数据。
- **与 5 个孤儿的差别**：本类 284 个对象里 5 个没有任何入边；它们不是另一个使用入口，只能作为参考值或历史残留。#114280/#114281 甚至与在用组逐字段全同。

## 3. 全部 59 个声明属性（逐字段）

> 类型来自类声明；**填充** = 在用 279/全 284 实例的“已写”数；典型值默认给 **在用 279** 的频次（×=架数）。粗体是常用改动项。
> 表按功能分组，所以 `#（声明序）` 在组内不连续；编号 1–59 即类声明顺序（key_fields 也是该顺序）。字段语义以字段名 + 旧 `FIELD_GLOSSARY` 的中文名为线索、以全库统计/相关性为旁证；运行时公式未实测。

### 3.1 几何·尺寸（4 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 1 | **`AirplaneLength`** | Float32 | 279/279 · 284/284 | 机身/机体特征长度（按名，按米理解）。在用 10.0–15.7；不是真实身长的精确复制（A-10 写 13.7，真机约 16.3 m），更像引擎内部使用的尺度参数。 | 在用 279/279 填（11 种；10–15.7）：15.7×90、14.1×51、10.8×48、13.7×26、10×20 | 与同档模板整组照抄，别按真实尺寸逐架修正；它是 HeightOverLength/WidthOverLength 的乘数（两者乘它≈0.75–1.53 m / 0.96–5.18 m）。 |
| 2 | `HeightOverLength` | Float32 | 279/279 · 284/284 | “高度÷长度”的无量纲比（按名）。×AirplaneLength=0.75–1.53 m（在用中位 0.94 m）；更像机身/垂向参考高度，不是真实机高（A-10=0.06×13.7=0.82 m）。 | 在用 279/279 填（6 种；0.06–0.133）：0.06×174、0.133×48、0.075×20、0.086×18、0.132×17 | 与 AirplaneLength 联动；单独改只改垂向比例。不要直接把真实机高填进来。 |
| 3 | `WidthOverLength` | Float32 | 279/279 · 284/284 | “宽度÷长度”的无量纲比（按名）。×AirplaneLength=0.96–5.18 m（在用中位 1.97 m）；不是翼展（本类没有翼展字段，翼面用 WingSizeInM2 表示）。 | 在用 279/279 填（11 种；0.095–0.35）：0.14×144、0.131×48、0.096×20、0.188×17、0.164×15 | 常规 0.14，F-117 最大 0.35；照抄同档模板，不要凭真实翼展换算。 |
| 5 | **`WingSizeInM2`** | Float32 | 279/279 · 284/284 | 主翼面积（m²，按名）。在用 20–80：47.77（64 架）、24.17（48）、34.77（43）、60（35）、20.5（20）；A-10=47.77、F-14=60、F-117=80。 | 在用 279/279 填（14 种；20–80）：47.77×64、24.17×48、34.77×43、60×35、20.5×20 | 与 LiftQuality/DragQuality/Mass 一起决定升力与阻力（推测）；改大可能转弯更紧/失速更低但阻力上升。未实测。 |

### 3.2 质量·动力（2 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 4 | **`MassInTons`** | Float32 | 279/279 · 284/284 | 质量（吨，按名）。与真实重量同量级但不精确（F-16C 7.81、Tornado 28、MiG-31 30、F-14 35、A-10 10）。供升力/加速/爬升/过载计算（推测）。 | 在用 279/279 填（16 种；6–35）：13.31×44、7.46×43、7.81×43、8×28、35×27 | 先 clone；±10–25% 小步试飞。推重比 proxy=EnginePowerInTons/MassInTons 在用 0.48–1.88（中位 0.63）；翼载=Mass×1000/WingSize 133–628 kg/m²（中位 309）。 |
| 8 | **`EnginePowerInTons`** | Float32 | 279/279 · 284/284 | 发动机推力（吨力，按名）。量级符合真实推力：A-10=8（2×40.3 kN≈8.2 tf）、F-15=22、F-14=24、MiG-31=30、Tornado=15、F-16C=10。 | 在用 279/279 填（16 种；3.6–30）：4×43、10×31、8×28、3.6×27、22×25 | 与 MassInTons 成组调（推重比）。别当作“吨排量”或马力；单改大概率先影响加速/爬升。 |

### 3.3 舵面·尺寸（4 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 6 | `AileronSizePercent` | Float32 | 279/279 · 284/284 | 副翼尺寸百分比（按名；相对基准未标注）。在用 10.5–33.0，典型 20（50）、13（43）、14.5（37）、18.5（29）。 | 在用 279/279 填（15 种；10.5–33）：20×50、13×43、14.5×37、18.5×29、14.8×26 | 与 AileronAngularRangeInDeg、RollStrength/RollSoft 联动调滚转；原版多是档位值，不是真实比例。 |
| 7 | `ElevatorSizePercent` | Float32 | 279/279 · 284/284 | 升降舵尺寸百分比（按名；相对基准未标注）。在用 11.5–25，典型 13.4（140）、11.5（48）、18.9（21）。 | 在用 279/279 填（12 种；11.5–25）：13.4×140、11.5×48、18.9×21、19.4×19、24.35×17 | 与 ElevatorAngularRangeInDeg、PitchStrength/PitchSoft 联动。 |
| 9 | `VerticalStabilizerPercent` | Float32 | 279/279 · 284/284 | 垂直安定面（垂尾）尺寸百分比。在用 8–20.7，典型 15（141）、10.65（48）、11.9（25）。 | 在用 279/279 填（11 种；8–20.7）：15×141、10.65×48、11.9×25、12.55×20、9.25×17 | 影响偏航稳定性/侧滑（推测）；与 YawStrength、RudderSizePercent 联动。 |
| 10 | `RudderSizePercent` | Float32 | 279/279 · 284/284 | 方向舵尺寸百分比。在用 2.7–7.2，典型 6.5（114）、6.15（48）、3.2（26）。 | 在用 279/279 填（11 种；2.7–7.2）：6.5×114、6.15×48、3.2×26、4.55×20、2.7×17 | 与 RudderAngularRangeInDeg、YawStrength/YawSoft 联动。 |

### 3.4 舵面·行程（3 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 12 | **`AileronAngularRangeInDeg`** | Float32 | 279/279 · 284/284 | 副翼最大偏转角度（度）。在用 12–18：15（172）、16（48）、12.5（47）、18（8）、12（4）。 | 在用 279/279 填（5 种；12–18）：15×172、16×48、12.5×47、18×8、12×4 | 与副翼尺寸、RollStrength 联动；改大滚转更猛（推测）。 |
| 13 | **`ElevatorAngularRangeInDeg`** | Float32 | 279/279 · 284/284 | 升降舵最大偏角（度）。在用 12.1–25：15（197）、12.1（48）、25（22）、18（8）、13（4）。 | 在用 279/279 填（5 种；12.1–25）：15×197、12.1×48、25×22、18×8、13×4 | 对应俯仰响应；先小步。 |
| 14 | **`RudderAngularRangeInDeg`** | Float32 | 279/279 · 284/284 | 方向舵最大偏角（度）。在用只有两档：10（181）、20（98）。 | 在用 279/279 填（2 种；10–20）：10×181、20×98 | 偏航/侧滑响应；原版几乎两档，改动要谨慎。 |

### 3.5 升力·阻力（5 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 15 | `LiftQuality` | Float32 | 279/279 · 284/284 | 升力品质/升力系数（无量纲，按名）。在用 2.06–5.0：4.0（92）、2.95（48）、5.0（43）、2.06（33）、3.0（26）。与机种弱相关（F-16/Mirage 2000=2.06，A-10=5）。 | 在用 279/279 填（10 种；2.06–5）：4×92、2.95×48、5×43、2.06×33、3×26 | 越大升力越强（推测）；随 Mass/WingSize/Agility 档位一起改；与 StructureLiftQuality 区分。 |
| 16 | `StructureLiftQuality` | Float32 | 69/279 · 69/284 | 结构升力品质（机体/翼身结构额外升力的系数，按名）。可选，69/284 有：5.0（35）、4.0（23）、2.9（8）、4.6（3）；与 StructureLiftProportion 69/69 成对。 | 在用 69/279 填（4 种；2.9–5）：5×35、4×23、2.9×8、4.6×3；缺省 210 | 缺省≠0 的默认值未知；要加就两项一起加。增补是否生效待 AP-T7；不要只加 Quality。 |
| 17 | `StructureLiftProportion` | Float32 | 69/279 · 69/284 | 结构升力占比（按名）。可选，69/284：0.25（52）、0.36（8）、0.4（3）、0.27（3）、0.29（2）、0.5（1）；与 StructureLiftQuality 成对。 | 在用 69/279 填（6 种；0.25–0.5）：0.25×52、0.36×8、0.4×3、0.27×3、0.29×2；缺省 210 | 同上；若是“占总升力 25–50%”则影响很大，先别大改。 |
| 18 | `DragQuality` | Float32 | 279/279 · 284/284 | 阻力品质/阻力系数（无量纲，按名）。在用 1–10：10（85）、5（57）、3.51（43）、5.77（35）、3.95（27）、4（16）、1（5）。越大阻力越强（方向未实测）。 | 在用 279/279 填（10 种；1–10）：10×85、5×57、3.51×43、5.77×35、3.95×27 | 改小可能提速/省油但降低稳定性；与 EnginePower/Mass 成组调。 |
| 19 | `CoefficientDeTrainee` | Float32 | 279/279 · 284/284 | 法文 coefficient de traînée＝阻力系数。在用 279/279 全 0.05；只有 2 个测试孤儿=0.08。与 DragQuality 是两项不同阻力参数。 | 在用 279/279 填（唯一值 0.05） | 常量；不要动（可能是基础阻力项）。别被拼写误导成“trainee”。 |

### 3.6 过载·机动（4 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 20 | **`AgilityRadiusInMeter`** | Float32 | 279/279 · 284/284 | 机动/转弯半径（米）。在用 150–600：400（112）、300（56）、350（41）、320（24）、500（20）、450（13）、200（6）、250（3）、150（2）、600（2）。A-10=150、MiG-31=500。贴吧称“转弯半径影响因素很多”；WARNO 的 AgilityRadius 也被解释为“fixed-wing 的 TempsDemiTour / turn radius”；Steam 社区指南把飞机“turn radius”列为以米计、150–500 m 的游戏内统计项。 | 在用 279/279 填（10 种；150–600）：400×112、300×56、350×41、320×24、500×20 | 调大→转弯半径更大、更笨（推测）。社区帖警告数值不合理可能弹出游戏；围绕原版 300–500 档位小步试，先备份。 |
| 23 | **`MaxDiveAngleInDegree`** | Float32 | 279/279 · 284/284 | 最大俯冲角（度）。在用 10–25：20（117）、25（77）、10（43）、15（33）、17.5（8）；A-7 的 22 是唯一 22。 | 在用 279/279 填（6 种；10–25）：20×117、25×77、10×43、15×33、17.5×8 | 可能影响对地攻击进入角/中止（推测）；改大可能提升攻击但更暴露。 |
| 24 | **`MaxG`** | Float32 | 279/279 · 284/284 | 最大正过载（G）。在用 20（259）、9（9）、17.1（8）、16（3）；A-10/CM170/N62=16，Harrier GR1 等 9 架=9。 | 在用 279/279 填（4 种；9–20）：20×259、9×9、17.1×8、16×3 | 20 是默认，偏低会限制转弯/拉起（推测）；不是血量/伤害阈值。先 20→17 小步试。 |
| 25 | `MinG` | Float32 | 279/279 · 284/284 | 最小（负）过载（G）。284/284 恒 -3.0。 | 在用 279/279 填（唯一值 -3） | 常量；不要改（除 AP-T9 探针）。 |

### 3.7 飞控·高度（2 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 21 | `AltitudeStrength` | Float32 | 279/279 · 284/284 | 高度（俯仰/爬升）控制强度（按名）。在用 0.4–0.82：0.4（180）、0.63（25）、0.82（22）、0.67（15）、0.78（11）。 | 在用 279/279 填（10 种；0.4–0.82）：0.4×180、0.63×25、0.82×22、0.67×15、0.78×11 | 与 AltitudeSoft 成对调；先 ±25%。 |
| 22 | `AltitudeSoft` | Float32 | 279/279 · 284/284 | 高度控制软度/平滑。在用 1.32–4.55：2.5（188）、1.32（22）、4.55（19）、3.22（11）、3.01（10）。 | 在用 279/279 填（11 种；1.32–4.55）：2.5×188、1.32×22、4.55×19、3.22×11、3.01×10 | 语义（软度/阻尼/时间常数）未测；与 AltitudeStrength 一起改。 |

### 3.8 飞控·滚转（3 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 26 | **`RollStrength`** | Float32 | 279/279 · 284/284 | 滚转控制强度。在用 0.81–2.5：1.97（64）、0.9（29）、0.82（27）、1.38（25）、1.59（21）、0.87（17）、1.75（17）。 | 在用 279/279 填（19 种；0.81–2.5）：1.97×64、0.9×29、0.82×27、1.38×25、1.59×21 | 与 RollSoft、RollAdjust、Aileron* 一起调；先 ±25%。 |
| 27 | **`RollSoft`** | Float32 | 279/279 · 284/284 | 滚转控制软度/平滑。在用 0.09–0.3：0.3（86）、0.09（48）、0.1（37）、0.15（30）、0.17（29）。 | 在用 279/279 填（10 种；0.09–0.3）：0.3×86、0.09×48、0.1×37、0.15×30、0.17×29 | 与 RollStrength 正相关 r=0.63（原版成组调），可能是阻尼/时间常数；别只改一边。 |
| 28 | `RollAdjust` | Float32 | 279/279 · 284/284 | 滚转调整（语义未证）。284/284 恒 2500.0。 | 在用 279/279 填（唯一值 2500） | 常量；除非 AP-T9，否则别动。 |

### 3.9 飞控·径向（2 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 29 | `RadialStrength` | Float32 | 279/279 · 284/284 | 径向（radial，按名）控制强度。在用 0.175–1.015：0.375（140）、0.175（25）、0.56（21）、0.325（19）、0.372（17）。 | 在用 279/279 填（20 种；0.175–1.015）：0.375×140、0.175×25、0.56×21、0.325×19、0.372×17 | 可能是转弯/侧向（或航向）增益，与 Yaw 系列单列；改前试飞。 |
| 30 | `RadialSoft` | Float32 | 279/279 · 284/284 | 径向控制软度。在用 0.81–2.2：1.1（76）、1.24（25）、1.46（21）、1.0（19）、1.59（19）。 | 在用 279/279 填（20 种；0.81–2.2）：1.1×76、1.24×25、1.46×21、1×19、1.59×19 | 与 RadialStrength 一起调。 |

### 3.10 飞控·俯仰（3 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 31 | **`PitchSoft`** | Float32 | 279/279 · 282/284 | 俯仰控制软度/平滑。在用 279/279（仅 #114278/#114279 两个 3.8 m 孤儿没写）：1.438（27）、0.83（25）、0.5（23）、0.75（20）、0.85（19）；范围 0.23–2.56。 | 在用 279/279 填（27 种；0.23–2.56）：1.438×27、0.83×25、0.5×23、0.75×20、0.85×19 | 与 PitchStrength 一起调；两个孤儿缺它说明缺省可能可用（默认值未知）。 |
| 32 | **`PitchStrength`** | Float32 | 279/279 · 284/284 | 俯仰控制强度。在用 0.0035–0.018：0.0095（34）、0.01238（25）、0.0127（24）、0.0096（21）、0.00954（19）。 | 在用 279/279 填（28 种；0.0035–0.018）：0.0095×34、0.01238×25、0.0127×24、0.0096×21、0.00954×19 | 小步改；与 AgilityRadius 正相关 r=0.68；只有少数机型配 PitchIntegral。 |
| 57 | `PitchIntegral` | Float32 | 9/279 · 12/284 | 俯仰控制积分项（可选，12/284：在用 9、孤儿 3）。在用 0.015（5）、0.005（4）；MiG-29K/S、MiG-31M、N62M、Su-22、Su-7 家族。 | 在用 9/279 填（2 种；0.005–0.015）：0.015×5、0.005×4；缺省 270 | 只少数机型写；疑似 PID 的 I 项；改要试飞。 |

### 3.11 飞控·偏航（2 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 33 | **`YawStrength`** | Float32 | 279/279 · 284/284 | 偏航控制强度。在用 0.2–3.66：3.0（125）、3.4（48）、1.3（26）、1.6（23）、1.8（17）。整体比滚转/俯仰大一个量级。 | 在用 279/279 填（12 种；0.2–3.66）：3×125、3.4×48、1.3×26、1.6×23、1.8×17 | 与 YawSoft、Rudder* 一起调。 |
| 34 | **`YawSoft`** | Float32 | 279/279 · 284/284 | 偏航控制软度。在用 1.0–3.4：3.0（111）、1.5（32）、1.0（30）、1.1（27）、1.4（21）。 | 在用 279/279 填（12 种；1–3.4）：3×111、1.5×32、1×30、1.1×27、1.4×21 | 与 YawStrength 一起调。 |

### 3.12 飞控·速度（4 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 35 | `SpeedStrength` | Float32 | 279/279 · 284/284 | 速度（油门）控制强度。在用 278/279=0.4；唯一 0.49 是 MiG-31 #58311。 | 在用 279/279 填（2 种；0.4–0.49）：0.4×278、0.49×1 | 几乎常量；不要乱改。 |
| 36 | `SpeedIntegralCoefficient` | Float32 | 279/279 · 284/284 | 速度控制积分系数。在用 275/279=0.2；0.23 三个（A-10、CM170、N62），0.005 一个（F-117）。 | 在用 279/279 填（3 种；0.005–0.23）：0.2×275、0.23×3、0.005×1 | 近常量；F-117 的 0.005 是显著离群值，可能特意调过。 |
| 37 | `SpeedMaxFactor` | Float32 | 279/279 · 284/284 | 速度控制最大系数。284/284 恒 10.0。 | 在用 279/279 填（唯一值 10） | 常量；语义/单位未证。 |
| 38 | `SpeedMaxDistance` | Float32 | 279/279 · 284/284 | 速度控制最大距离（按名）。284/284 恒 100.0。 | 在用 279/279 填（唯一值 100） | 常量；不是射程；单位未证（可能是速度环/距离参数）。 |

### 3.13 位置·比例（12 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 39 | `WingPositionY` | Float32 | 279/279 · 284/284 | 机翼位置 Y。在用 0.3–1.82：1.1（58）、0.68（43）、1.82（31）、1.68（30）、1.18（19）；与 AileronPositionY 相关 r=0.56、TwoRudderPositionY r=0.69。轴向/单位未证。 | 在用 279/279 填（18 种；0.3–1.82）：1.1×58、0.68×43、1.82×31、1.68×30、1.18×19 | 照抄同机型模板即可；改位置字段的玩法影响未验证。 |
| 40 | `AileronPositionX` | Float32 | 279/279 · 284/284 | 副翼位置 X。在用 0.07–0.4：0.11（118）、0.15（94）、0.3（43）、0.07（17）、0.09（3）。X/Z 可能是归一化纵向/垂向，Y 是横向（推测）。 | 在用 279/279 填（7 种；0.07–0.4）：0.11×118、0.15×94、0.3×43、0.07×17、0.09×3 | 照抄模板；别按真实坐标换算。 |
| 41 | `AileronPositionY` | Float32 | 279/279 · 284/284 | 副翼位置 Y。在用 0.3–1.78：1.1（121）、0.76（43）、1.42（20）、1.78（18）、1.0（17）。 | 在用 279/279 填（13 种；0.3–1.78）：1.1×121、0.76×43、1.42×20、1.78×18、1×17 | 同 WingPositionY。 |
| 42 | `ElevatorPositionX` | Float32 | 279/279 · 284/284 | 升降舵位置 X。在用 0.34–0.5：0.4（100）、0.5（69）、0.41（48）、0.45（27）、0.46（20）。 | 在用 279/279 填（6 种；0.34–0.5）：0.4×100、0.5×69、0.41×48、0.45×27、0.46×20 | 照抄模板。 |
| 43 | `ElevatorPositionY` | Float32 | 279/279 · 284/284 | 升降舵位置 Y。在用 0.4–0.9：0.4（142）、0.58（48）、0.55（35）、0.9（20）、0.45（15）。 | 在用 279/279 填（9 种；0.4–0.9）：0.4×142、0.58×48、0.55×35、0.9×20、0.45×15 | 照抄模板。 |
| 44 | `VerticalStabilizerPositionX` | Float32 | 279/279 · 284/284 | 垂尾位置 X。在用 0.34–0.48：0.4（191）、0.34（26）、0.44（20）、0.42（20）、0.46（18）、0.48（4）。 | 在用 279/279 填（6 种；0.34–0.48）：0.4×191、0.34×26、0.44×20、0.42×20、0.46×18 | 照抄模板。 |
| 45 | `VerticalStabilizerPositionZ` | Float32 | 279/279 · 284/284 | 垂尾位置 Z。在用 0.75–1.55：0.75（112）、1.15（31）、1.53（25）、1.21（24）、1.05（20）。与 RudderPositionZ 137/284 相等。 | 在用 279/279 填（11 种；0.75–1.55）：0.75×112、1.15×31、1.53×25、1.21×24、1.05×20 | 照抄模板。 |
| 46 | `RudderPositionX` | Float32 | 279/279 · 284/284 | 方向舵位置 X。在用 0.45–0.5：0.5（144）、0.45（110）、0.47（17）、0.49（8）。 | 在用 279/279 填（4 种；0.45–0.5）：0.5×144、0.45×110、0.47×17、0.49×8 | 照抄模板。 |
| 47 | `RudderPositionZ` | Float32 | 279/279 · 284/284 | 方向舵位置 Z。在用 0.65–1.35：0.75（67）、0.65（46）、1.15（25）、1.23（25）、0.95（23）。 | 在用 279/279 填（10 种；0.65–1.35）：0.75×67、0.65×46、1.15×25、1.23×25、1.13×24 | 照抄模板。 |
| 48 | `TwoRudderPositionY` | Float32 | 37/279 · 37/284 | 双方向舵/双垂尾的横向位置 Y（可选，在用 37/279）：1.2（25）、1.0（8）、2.5（3）、0.5（1）；A-10=2.5。 | 在用 37/279 填（4 种；0.5–2.5）：1.2×25、1×8、2.5×3、0.5×1；缺省 242 | 双垂尾才写；缺省=单垂尾（推测）。与 StructureLift 部分重合（27/37）。 |
| 56 | `TwoReactorPositionY` | Float32 | 9/279 · 9/284 | 双发横向位置 Y（可选，在用 9/279）：0.4（8）、0.5（1）；7 架 F-15 家族＋F-117＋F-16A Netz。 | 在用 9/279 填（2 种；0.4–0.5）：0.4×8、0.5×1；缺省 270 | 双发才写；F-16A Netz 是单发却写了，疑为复制痕迹；缺省=单发（推测）。 |
| 59 | `WingPositionX` | Float32 | 0/279 · 2/284 | 机翼位置 X。仅 2 个 3.8 m 孤儿写 0.48；279 架在用全部不写。 | 在用 0/279 写；仅 2 个孤儿写 0.48×2 | 原版固定翼都没有这个字段；加它是否生效未测。 |

### 3.14 时间常数（2 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 49 | **`AnticipationTime`** | Float32 | 279/279 · 284/284 | 预判时间（秒）。在用 0.372–1.28：0.55（25）、0.66（23）、0.709（22）、0.54（20）、0.65（20）、0.831（19）、0.929（17）、0.372（17）。 | 在用 279/279 填（26 种；0.372–1.28）：0.55×25、0.66×23、0.709×22、0.54×20、0.65×20 | 控制提前量/阻尼（推测）；过大或过小可能摆动。与 LiftQuality r=-0.65。 |
| 50 | **`VerticalAnticipationTime`** | Float32 | 279/279 · 284/284 | 垂直预判时间（秒）。在用 0.7–1.5：1.5（73）、1.0（70）、1.2（51）、1.4（31）、1.3（17）。 | 在用 279/279 填（12 种；0.7–1.5）：1.5×73、1×70、1.2×51、1.4×31、1.3×17 | 与 AnticipationTime 相关 r=0.72，成组调。 |

### 3.15 调参标记（4 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 51 | `GeometryTuningDone` | Bool | 234/279 · 236/284 | 几何参数是否已完成调参（编辑器/作者标记）。全 284：236 写 True、48 缺省；在用 234 写 True、45 缺省；从不 False。 | 在用 234/279 写：True×234；缺省 45（全 284 中无 False） | 不是玩法开关；照抄或省略均可。写 False 的后果未测。 |
| 52 | `GameplayTuningDone` | Bool | 270/279 · 272/284 | 玩法参数调参完成标记。全 284：272 写 True、12 缺省；在用 270 写 True、9 缺省；从不 False。 | 在用 270/279 写：True×270；缺省 9（全 284 中无 False） | 同上。 |
| 53 | `ServoControl_Pitch_TuningDone` | Bool | 270/279 · 272/284 | 俯仰伺服控制调参完成标记。全 284：272 写 True、12 缺省；在用 270 写 True、9 缺省；从不 False。 | 在用 270/279 写：True×270；缺省 9（全 284 中无 False） | 同上。 |
| 54 | `ServoControl_Final_TuningDone` | Bool | 193/279 · 195/284 | 伺服控制最终调参完成标记。全 284：195 写 True、89 缺省；在用 193 写 True、86 缺省；从不 False。 | 在用 193/279 写：True×193；缺省 86（全 284 中无 False） | 同上；缺省最多（在用 86 架未写）。 |

### 3.16 可选·扩展（2 个）

| #（声明序） | 属性 | 类型 | 填充(在用·全) | 含义 / 单位（按名，未实测） | 典型值（在用 279） | 改法 / 坑 |
|---|---|---|---|---|---|---|
| 55 | `AirplaneType` | UInt32 | 44/279 · 46/284 | 飞机类型枚举（含义未证）。全 284 中 46 个写：在用 44 架全是 1（跨 F-16、Su-27、Mirage 2000、Rafale、J-35 等，无统一机种规律）；另 2 个 3.8 m/0.05 t 孤儿写 2。 | 在用 44/279 写：1×44（缺省 235）；另 2 个孤儿 #114278/#114279=2 | 缺省为主；给自定义机写 1/2 还是省略未验证（AP-T7）。不要拿它判断机种。 |
| 58 | `BaseWingAngleInDeg` | Float32 | 0/279 · 2/284 | 机翼基准安装角（度）。仅 2 个 3.8 m 孤儿写 0.2；279 架在用全部不写。 | 在用 0/279 写；仅 2 个孤儿写 0.2×2 | 原版固定翼都没有这个字段；加它是否生效未测。 |

## 4. 值分布与“模板”

### 4.1 常量 vs 可变

- **284/284 真常量**：`MinG=-3.0`、`RollAdjust=2500.0`、`SpeedMaxFactor=10.0`、`SpeedMaxDistance=100.0`。
- **在用近常量**：`CoefficientDeTrainee=0.05`（279/279；仅 2 个孤儿 0.08）、`SpeedStrength=0.4`（278/279；MiG-31 #58311=0.49）、`SpeedIntegralCoefficient=0.2`（275/279；A-10 #56843、CM170 #57052、N62 #58426=0.23，F-117 #57249=0.005）。
- **随飞机变**：其余 47 个 Float 字段（有填写的那些有 2–30 种取值）；整体 59 字段中有 13 个是可选/非全写（4 Bool + 1 UInt32 `AirplaneType` + 8 Float），见 §4.3。

### 4.2 45 组值模板（在用）

按 59 字段全值（4 个 TuningDone 对分组无影响）分组，279 架 = 45 组。下表列前 15 组；完整 45 组（ids、role/country 分布、key_signature）在 JSON `clone_groups`。

| 架数 | 代表单位（前 5） | physics id（前 8） | 模板签名 L/M/W/E/A/G/LQ/DQ |
|---|---|---|---|
| 25 | Unit_Crusader、Unit_EF111_Raven、Unit_F111Cs_ANZ、Unit_F111F_Aardvark、Unit_F111G_ANZ… | 57121, 57133, 57225, 57231, 57237, 57243, 57483, 57491… | L15.7 / M35.0 / W60.0 / E22.0 / A400.0 / G20.0 / LQ5.0 / DQ5.77 |
| 22 | Unit_A5I_Nanchang_NK、Unit_A5_Nanchang_NK、Unit_Avia_S105、Unit_CL_13B_Mk_6_Sabre_SA、Unit_F100D_DAN… | 56900, 56908, 56981, 57046, 57161, 57597, 57604, 57618… | L10.8 / M7.46 / W24.17 / E3.6 / A400.0 / G20.0 / LQ2.95 / DQ3.95 |
| 19 | Unit_Carver_SA、Unit_Eurofighter_Typhoon_UK、Unit_F16AM_NO、Unit_F16A_Block15_OCU_NL、Unit_F16A_Block1_NL… | 57082, 57154, 57337, 57353, 57360, 57384, 57392, 57408… | L14.1 / M7.81 / W34.77 / E10.0 / A300.0 / G20.0 / LQ2.06 / DQ3.51 |
| 15 | Unit_A6F_Intruder、Unit_A6_Intruder、Unit_AV8B_Harrier_II、Unit_AV8C_Harrier、Unit_AV_8B_Harrier_ITA… | 56914, 56920, 56935, 56944, 56959, 57127, 57715, 57723… | L15.7 / M13.31 / W47.77 / E8.0 / A350.0 / G20.0 / LQ3.0 / DQ5.0 |
| 14 | Unit_Cheetah_D2_SA、Unit_Cheetah_D_SA、Unit_Cheetah_E_SA、Unit_Kfir_C2、Unit_Kfir_C7… | 57098, 57106, 57114, 57905, 57912, 58327, 58374, 58381… | L14.1 / M7.81 / W34.77 / E5.58 / A320.0 / G20.0 / LQ2.06 / DQ3.51 |
| 12 | Unit_A37B_ROK、Unit_Alpha_Jet、Unit_BAC_Strikemaster_ANZ、Unit_Buccaneer_S_50_SA、Unit_Canberra_BI_SA… | 56855, 56966, 56988, 56994, 57074, 57739, 57754, 57762… | L10.8 / M7.46 / W24.17 / E4.0 / A300.0 / G20.0 / LQ4.0 / DQ10.0 |
| 12 | Unit_CF_104_DAN、Unit_CF_104_NO、Unit_Canadair_Starfighter、Unit_F104G_ITA、Unit_F104G_NL… | 57032, 57039, 57067, 57169, 57176, 57184, 57191, 57198… | L10.0 / M8.0 / W20.5 / E4.0 / A450.0 / G20.0 / LQ4.0 / DQ5.0 |
| 11 | Unit_MiG23ML_NK、Unit_Mig23BN_CZ、Unit_Mig23BN_Flogger、Unit_Mig23BN_RDA、Unit_Mig23MF_RDA… | 58048, 58152, 58160, 58167, 58175, 58182, 58190, 58197… | L15.7 / M13.31 / W47.77 / E10.0 / A400.0 / G20.0 / LQ2.95 / DQ10.0 |
| 9 | Unit_A4K_Kahu_ANZ、Unit_A4K_Skyhawk_ANZ、Unit_A4M_Skyhawk_II、Unit_A4N_Ayit、Unit_A4_Skyhawk_II… | 56863, 56870, 56877, 56885, 56892, 57090, 57962, 57968… | L10.8 / M7.46 / W24.17 / E4.0 / A300.0 / G20.0 / LQ4.0 / DQ10.0 |
| 8 | Unit_Canadair_Freedom_Fighter、Unit_F5A_ROK、Unit_G91_Y_GINA_ITA、Unit_KF5E_Jegongho_ROK、Unit_L11D_Sejbr… | 57059, 57589, 57678, 57898, 57918, 58434, 58441, 58462 | L10.0 / M8.0 / W20.5 / E4.0 / A400.0 / G20.0 / LQ4.0 / DQ5.0 |
| 8 | Unit_F15A_Baz、Unit_F15C_Akef、Unit_F15C_Eagle、Unit_F15E_Striker_Eagle、Unit_F15I_Raam… | 57273, 57281, 57289, 57297, 57305, 57313, 57321, 57400 | L13.2 / M20.0 / W46.27 / E26.0 / A350.0 / G17.1 / LQ4.0 / DQ10.0 |
| 8 | Unit_F16、Unit_F16A_Block10_NL、Unit_F16A_Block5_NL、Unit_F16E_Fighting_Falcon、Unit_Lavi… | 57329, 57345, 57368, 57446, 57997, 58865, 58873, 58881 | L11.6 / M10.66 / W35.0 / E9.0 / A350.0 / G20.0 / LQ4.0 / DQ10.0 |
| 8 | Unit_F16A_Block_15_DAN、Unit_L18、Unit_MiG29_NK、Unit_Mig29_913S、Unit_Mig29_CZ… | 57376, 57948, 58056, 58266, 58274, 58282, 58290, 58298 | L14.1 / M13.31 / W47.77 / E25.0 / A300.0 / G20.0 / LQ3.0 / DQ10.0 |
| 8 | Unit_F5A_PUFF、Unit_Lansen、Unit_Su22M3_POL、Unit_Su22M4P_Fitter、Unit_Su22M4_CZ… | 57582, 57989, 58597, 58604, 58611, 58619, 58627, 58769 | L12.7 / M8.0 / W30.0 / E5.0 / A400.0 / G20.0 / LQ2.95 / DQ10.0 |
| 8 | Unit_Mig25P、Unit_Mig25PD、Unit_Mig25RB_RDA、Unit_Mig25_Foxbat、Unit_Tornado_ADV… | 58203, 58210, 58216, 58222, 58785, 58815, 58823, 58850 | L13.7 / M28.0 / W47.77 / E15.0 / A400.0 / G20.0 / LQ4.5 / DQ4.0 |

**模板内示例**：19 元组里的 F-16C Block 50/52 #57424、Mirage 2000 #58319、Su-27M #58697、Eurofighter #57154、J-35F #57800 的 `AirplaneLength=14.1`、`WingSizeInM2=34.77`、`MassInTons=7.81` 等完全相同，只差 `EnginePowerInTons`（10/10/10/10/5.58）、`LiftQuality`（2.06×4/2.56）、`AgilityRadiusInMeter`（300×4/320）、`PitchSoft`/`PitchStrength` 等少数几项。

**全部 45 组大小**：25 架×1 组、22 架×1 组、19 架×1 组、15 架×1 组、14 架×1 组、12 架×2 组、11 架×1 组、9 架×1 组、8 架×7 组、6 架×2 组、5 架×4 组、4 架×5 组、3 架×2 组、2 架×10 组、1 架×6 组；合计 279。

### 4.3 13 个可选字段：谁写、和谁一起写

| 字段 | 在用填写 | 全 284 | 值/例子 | 共现规律 |
|---|---:|---:|---|---|
| `PitchSoft` | 279/279 | 282/284 | 0.23–2.56 | 只在 2 个 3.8 m 孤儿 #114278/#114279 缺失；在用全写 |
| `GameplayTuningDone` | 270/279 | 272/284 | True | 由不写（缺省）变写；无 False |
| `ServoControl_Pitch_TuningDone` | 270/279 | 272/284 | True | 缺省集合与 GameplayTuningDone 完全一致 |
| `GeometryTuningDone` | 234/279 | 236/284 | True | 缺省 45（在用） |
| `ServoControl_Final_TuningDone` | 193/279 | 195/284 | True | 缺省最多（在用 86） |
| `StructureLiftQuality` | 69/279 | 69/284 | 5.0×35、4.0×23、2.9×8、4.6×3 | 与 `StructureLiftProportion` 69/69 成对；27 个也有 TwoRudder；仅 1 个也有 AirplaneType |
| `StructureLiftProportion` | 69/279 | 69/284 | 0.25×52、0.36×8、0.4×3、0.27×3、0.29×2、0.5×1 | 同上 |
| `AirplaneType` | 44/279 | 46/284 | 在用全 = 1；孤儿 2 个 = 2 | 44 架跨所有角色（F-16/Su-27/J-35 等）；与 StructureLift 仅 1 重合 |
| `TwoRudderPositionY` | 37/279 | 37/284 | 1.2×25、1.0×8、2.5×3、0.5×1 | 其中 27 个也带 StructureLift；9 架 TwoReactor 全部也有它 |
| `PitchIntegral` | 9/279 | 12/284 | 0.015×5、0.005×4（在用）；3 个孤儿 | MiG-29K/S、MiG-31M、N62M、Su-22、Su-7 家族 |
| `TwoReactorPositionY` | 9/279 | 9/284 | 0.4×8、0.5×1 | 7 架 F-15 家族 + F-117 + F-16A Netz（单发，疑复制痕迹） |
| `BaseWingAngleInDeg` | 0/279 | 2/284 | 0.2×2 | 只在 #114278/#114279 |
| `WingPositionX` | 0/279 | 2/284 | 0.48×2 | 只在 #114278/#114279 |

### 4.4 派生量、相关性与“成组调参”

- **派生（在用）**：`HeightOverLength×AirplaneLength` = 0.75–1.53 m（中位 0.94）；`WidthOverLength×AirplaneLength` = 0.96–5.18 m（中位 1.97）；`EnginePowerInTons/MassInTons` = 0.483–1.878（中位 0.629）；`Mass×1000/WingSizeInM2` = 133–628 kg/m²（中位 309）。
- **相关（在用 Pearson，|r|>0.5 摘）**：Mass↔Engine 0.81；Mass↔WingSize 0.77；WingSize↔Engine 0.78；AgilityRadius↔PitchStrength 0.68；LiftQuality↔AnticipationTime −0.65；RollStrength↔RollSoft 0.63；AnticipationTime↔VerticalAnticipationTime 0.72；WingPositionY↔AileronPositionY 0.56；WingPositionY↔TwoRudderPositionY 0.69；AileronPositionY↔TwoRudderPositionY 0.85。
- **怎么读**：这些字段不是独立随机取值，原版是“几何/质量模板 + 舵面/飞控成组调参”；改一个字段容易破坏同组一致性，先跟着同档模板走。
- **速度/高度换算不适用**：Toolkit 的 ×52、÷74.2857 是 handler/弹药等字段的换算；本类数值已经在“米/度/吨/吨力”的口径（至少按名如此），**不要**再换算。

## 5. 引用 / 被引用 / 共享

| 方向 | 对象/字段 | 数量 / 关系 | 备注 |
|---|---|---:|---|
| 出 | — | 0 | 本类没有 ObjectReference；也没有任何字符串字段 |
| 入 | `TMouvementHandlerAirplaneDescriptor.PhysicsConfiguration` | 279 / 279 | 唯一入边类型；279 个不同目标 = 279 个 handler（双射），无共享 |
| 入（间接） | `TUniteAuSolDescriptor.Modules['MouvementHandler']` | 279 | handler 279 → selector 279（Default，1:1）→ 单位 279（各 1）；279/279 `UnitMovingType=6`、有 AttacheAeroport、Scanner `UnitType=4` |
| 其它 | 其它类、直挂单位、List/MapList/Map 引用 | 0 | 全库递归扫描确认 |

**共享**：原版 279 个在用 physics 对象没有任何两个单位共用同一 id（1:1）；但**同值克隆**很多（45 种 tuple）。改前 clone 仍是铁律：整机 clone / 复制对象会把引用变成共享。

**孤儿（5 个）：**

| id | 字段数 | 特征 | 说明 |
|---:|---:|---|---|
| 114277 | 48 | 14.8 m、7.16 t、Wing 39.77、Agility 600、MaxG 9、无 TuningDone | 独立 tuple；无入边 |
| 114278 | 50 | 3.8 m、0.05 t、Wing 0.32、AirplaneType=2、BaseWingAngle 0.2、WingPositionX 0.48、无 PitchSoft、无 TuningDone；Drag 3.6 | 极端测试型；独立 tuple |
| 114279 | 50 | 同 #114278，Drag 3.77、MaxDive 20（其余相同）；独立 tuple | 极端测试型 |
| 114280 | 51 | 与 11 元 MiG-23 组（58048, 58152, 58160, 58167, 58175…）逐字段全同（含 4 个 TuningDone=true） | 在用组的精确副本；无入边 |
| 114281 | 51 | 与 8 元 Su-22/Su-17 组（57582, 57989, 58597, 58604, 58611…）逐字段全同 | 在用组的精确副本；无入边 |

5 个孤儿全部没有 `ClassNameForDebug`/`_ShortDatabaseName`，也没有 RTTI 名字可查；只能靠 id。完整值在 JSON `orphan_instances`。

## 6. 典型实例（16 个；全值在 JSON `sample_instances`）

> 与 `TMouvementHandlerAirplaneDescriptor.md` 的 16 个样本同一批 handler，便于交叉核对；每条的 `values` 是 59 字段中实际写出的全值。

| 代表单位 (unit id) | physics | role | 国 | L / Mass | Wing | Engine | Agility | MaxG | LiftQ | DragQ | RollStr/Soft | PitchStr/Soft |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Unit_A10_Thunderbolt_II (#20557) | 56843 | Ground Attack Aircraft | US | 13.7 / 10 | 47.77 | 8 | 150 | 16 | 5 | 3.89 | 1.5/0.1 | 0.0035/0.545 |
| Unit_rfa_Tornado_IDS (#20833) | 58896 | Multirole combat aircraft | RFA | 13.7 / 28 | 47.77 | 15 | 400 | 20 | 4.5 | 4 | 1.99/0.23 | 0.01452/1.14 |
| Unit_F16C_Block_50_52_US (#20635) | 57424 | Air Superiority fighter | US | 14.1 / 7.81 | 34.77 | 10 | 300 | 20 | 2.06 | 3.51 | 1.97/0.3 | 0.00954/0.85 |
| Unit_Su25_Frogfoot (#20804) | 58681 | Ground Attack Aircraft | URSS | 15.7 / 13.31 | 47.77 | 7.08 | 200 | 20 | 5 | 1 | 1.18/0.21 | 0.00728/1.17 |
| Unit_F14_Tomcat (#20614) | 57256 | Air Superiority fighter | US | 15.7 / 35 | 60 | 24 | 400 | 20 | 5 | 5.77 | 2.47/0.3 | 0.0127/0.97 |
| Unit_F117_Nighthawk (#20613) | 57249 | Ground Attack Aircraft | US | 14.8 / 10.66 | 80 | 10 | 350 | 20 | 4 | 9 | 1.3/0.15 | 0.0073/0.25 |
| Unit_Mig31_Foxhound (#20755) | 58311 | Air Superiority fighter | URSS | 15.7 / 30 | 47.77 | 30 | 500 | 20 | 4 | 5 | 2.5/0.3 | 0.01515/1.86 |
| Unit_Mirage_2000 (#20756) | 58319 | Air Superiority fighter | FR | 14.1 / 7.81 | 34.77 | 10 | 300 | 20 | 2.06 | 3.51 | 1.97/0.3 | 0.00954/0.85 |
| Unit_Tornado_IDS (#20823) | 58823 | Multirole combat aircraft | UK | 13.7 / 28 | 47.77 | 15 | 400 | 20 | 4.5 | 4 | 1.99/0.23 | 0.01452/1.14 |
| Unit_JH7_CHI (#20693) | 57862 | Multirole combat aircraft | CHI | 15.7 / 35 | 60 | 22 | 400 | 20 | 5 | 5.77 | 1.38/0.17 | 0.01238/0.83 |
| Unit_J35F (#20685) | 57800 | Ground Attack Aircraft | FIN | 14.1 / 7.81 | 34.77 | 5.58 | 320 | 20 | 2.56 | 3.51 | 1.97/0.3 | 0.0077/2.56 |
| Unit_Harrier_GR1 (#20673) | 57707 | Ground Attack Aircraft | UK | 12.9 / 7.76 | 21.27 | 7.08 | 300 | 9 | 3.78 | 9.43 | 1.03/0.17 | 0.0099/1.24 |
| Unit_Mirage_IIIE2Z_SA (#113417) | 113437 | Multirole combat aircraft | SA | 14.1 / 7.81 | 34.77 | 5.58 | 320 | 20 | 2.06 | 3.51 | 1.97/0.3 | 0.0095/1.84 |
| Unit_Su27M_Flanker (#20806) | 58697 | Multirole combat aircraft | URSS | 14.1 / 7.81 | 34.77 | 10 | 300 | 20 | 2.06 | 3.51 | 1.97/0.3 | 0.00954/0.85 |
| Unit_Eurofighter_Typhoon_UK (#20599) | 57154 | Air Superiority fighter | UK | 14.1 / 7.81 | 34.77 | 10 | 300 | 20 | 2.06 | 3.51 | 1.97/0.3 | 0.00954/0.85 |
| Unit_Mig25PD (#20741) | 58210 | Air Superiority fighter | URSS | 13.7 / 28 | 47.77 | 15 | 400 | 20 | 4.5 | 4 | 1.99/0.23 | 0.01452/1.14 |

**A-10A `#56843` 全部 53 个已写字段（raw 值；未写的 6 个：`BaseWingAngleInDeg`、`WingPositionX`、`AirplaneType`、`PitchIntegral`、`TwoReactorPositionY`、`ServoControl_Final_TuningDone`）**：

| 字段 | 值 |
|---|---|
| `AirplaneLength` | 13.7 |
| `HeightOverLength` | 0.06 |
| `WidthOverLength` | 0.14 |
| `MassInTons` | 10 |
| `WingSizeInM2` | 47.77 |
| `AileronSizePercent` | 33 |
| `ElevatorSizePercent` | 13.4 |
| `EnginePowerInTons` | 8 |
| `VerticalStabilizerPercent` | 8 |
| `RudderSizePercent` | 7.2 |
| `PositionLiftCenterFromGravityCenterInMeter` | -0.45 |
| `AileronAngularRangeInDeg` | 15 |
| `ElevatorAngularRangeInDeg` | 15 |
| `RudderAngularRangeInDeg` | 20 |
| `LiftQuality` | 5 |
| `StructureLiftQuality` | 4.6 |
| `StructureLiftProportion` | 0.4 |
| `DragQuality` | 3.89 |
| `CoefficientDeTrainee` | 0.05 |
| `AgilityRadiusInMeter` | 150 |
| `AltitudeStrength` | 0.4 |
| `AltitudeSoft` | 2.52 |
| `MaxDiveAngleInDegree` | 20 |
| `MaxG` | 16 |
| `MinG` | -3 |
| `RollStrength` | 1.5 |
| `RollSoft` | 0.1 |
| `RollAdjust` | 2500 |
| `RadialStrength` | 0.2 |
| `RadialSoft` | 1.33 |
| `PitchSoft` | 0.545 |
| `PitchStrength` | 0.0035 |
| `YawStrength` | 0.2 |
| `YawSoft` | 1 |
| `SpeedStrength` | 0.4 |
| `SpeedIntegralCoefficient` | 0.23 |
| `SpeedMaxFactor` | 10 |
| `SpeedMaxDistance` | 100 |
| `WingPositionY` | 1.68 |
| `AileronPositionX` | 0.09 |
| `AileronPositionY` | 1.58 |
| `ElevatorPositionX` | 0.4 |
| `ElevatorPositionY` | 0.4 |
| `VerticalStabilizerPositionX` | 0.44 |
| `VerticalStabilizerPositionZ` | 1.05 |
| `RudderPositionX` | 0.5 |
| `RudderPositionZ` | 1.05 |
| `TwoRudderPositionY` | 2.5 |
| `AnticipationTime` | 0.94 |
| `VerticalAnticipationTime` | 1.5 |
| `GeometryTuningDone` | True |
| `GameplayTuningDone` | True |
| `ServoControl_Pitch_TuningDone` | True |

> 对照：A-10 的 handler #45200 字段 `Maxspeed=26000`（500 km/h）、`FlyingAltitude=26000`、`MinimalAltitude=5200`、`PhysicsConfiguration=56843`；单位 `Unit_A10_Thunderbolt_II #20557`，`UnitMovingType=6`、`AttacheAeroport` 有。

## 7. 怎么用 / 改法清单

1. **定位**：本类不是模块。入口是 `Unit → Modules['MouvementHandler'] → TModuleSelector（ControllerName='MouvementHandlerController'，Selection=[#34410]）→ Default → TMouvementHandlerAirplaneDescriptor → PhysicsConfiguration → TAirplanePhysicsConfiguration`。
2. **clone 链**：先 clone 单位（`unit_editor.py new-unit ... --clone`）或至少 clone selector + handler；再 clone 本类对象；新 handler 的 `PhysicsConfiguration` 改指新对象。若只改速度/高度/起落架，不用动本类。
3. **选模板**：A-10 #56843（最慢最低，Agility 150/MaxG 16）；Tornado IDS #58896（1000 km/h 打击，Agility 400）；F-16C #57424（1000 km/h，Agility 300，Lift 2.06）；MiG-31 #58311（Agility 500、Engine 30、SpeedStrength 0.49）；F-117 #57249（Wing 80、Drag 9、SpeedIntegral 0.005）；F-14 #57256（Mass 35、Wing 60）；Su-25 #58681（低空攻击，Agility 200）。
4. **改数值**：几何/质量/推力先整组；舵面 Size%/AngularRange 成组；手感用 `AgilityRadiusInMeter`、`MaxG`、`MaxDiveAngleInDegree` 与 `Roll/Pitch/Yaw/Radial` 的 `Strength/Soft`；`AnticipationTime` / `VerticalAnticipationTime` 一起。小步（±25% 以内）并保留原档。
5. **可选字段**：`StructureLiftQuality` + `StructureLiftProportion` 成对加（原版 69 架）；`TwoRudderPositionY` 双垂尾才写；`PitchIntegral` 少数苏系；`TwoReactorPositionY` 双发；`AirplaneType` 44 架=1 但含义未知——不要为了“填满 59 字段”而乱写。
6. **不要改写常量**：`MinG=-3`、`RollAdjust=2500`、`SpeedMaxFactor=10`、`SpeedMaxDistance=100`；`CoefficientDeTrainee=0.05` 几乎全同。除非 AP-T9 探针。
7. **validate**：handler.PhysicsConfiguration 指新对象；unit 的 selector/handler 链完整；unit `UnitMovingType=6`；handler 的 `TMouvementHandlerAirplaneDescriptor` 12 字段未被破坏；不要突然把 handler 的 `CriticalEffectModule`/起落架字符串改没。
8. **不要**：不要把本类挂到直升机（`UnitMovingType=6` 也可能是直升机，走 Helicopter handler）；不要原地改共享模板原件；不要把 `TuningDone` 当开关；不要拿 `MaxG` 当血量；不要把本类数值当 handler 的 km/h/raw 高度去 /52 /74.2857。

## 8. 坑

- 原版 279 个在用 physics 与 279 个 handler 是 1:1（每架一份），但整机 clone / 复制对象会变共享；改前 clone handler + physics（还有 selector），并把 handler.PhysicsConfiguration 改指新对象。只 clone handler 不够。
- 不要原地改原版对象（即使它当前只被一架用）；也不要把 284 当 279——5 个孤儿 #114277–#114281 没有任何入边，不能当“另一架飞机”的模板。
- 它不是模块：没有 ControllerName，不挂 TModuleSelector；把它塞进 Modules 表或写 ControllerName 是错的。入口字段是 `TMouvementHandlerAirplaneDescriptor.PhysicsConfiguration`。
- 单位是直读：米/度/吨/吨力——不要再 /74.2857、/52 或乘 180/π。换算只适用于 handler 的 Maxspeed/FlyingAltitude 等；位置字段的轴与单位尚未证实。
- 45 种值模板、大量克隆（最大 25 架同值）：F-16C、Mirage 2000、Su-27M、Eurofighter、J-35F 等 19 架几乎逐字段相同（只差 EnginePower/LiftQuality/AgilityRadius 等少量）。不要按真实飞机逐项“修正”，也别以为每架都独立手工调过。
- 59 个声明字段里只有 46 个 284/284 有值；13 个可选：PitchSoft 282（缺 2 个孤儿）、GameplayTuningDone/ServoControl_Pitch_TuningDone 各 272、GeometryTuningDone 236、ServoControl_Final_TuningDone 195、StructureLiftProportion/StructureLiftQuality 各 69、AirplaneType 46、TwoRudderPositionY 37、PitchIntegral 12、TwoReactorPositionY 9、BaseWingAngleInDeg/WingPositionX 各 2（仅孤儿）。缺省 ≠ 0，默认值未知。
- 两个 3.8 m / 0.05 t 的孤儿 #114278/#114279 极值明显（VerticalStabilizerPercent 99.95、AileronSizePercent 33.7、Agility 270、AirplaneType=2、带 BaseWingAngleInDeg/WingPositionX/PitchIntegral，缺 PitchSoft），像开发测试残留；别当正常飞机模板。
- 4 个 `*TuningDone` Bool 在原版只写 True 或完全不写（从无 False）：在用 GeometryTuningDone 234/279、GameplayTuningDone 270、ServoControl_Pitch_TuningDone 270、ServoControl_Final_TuningDone 193。是作者/编辑器工作流标记，不是玩法开关；别靠改它“启用物理”。
- 常量/近常量：MinG=-3、RollAdjust=2500、SpeedMaxFactor=10、SpeedMaxDistance=100（284/284）；CoefficientDeTrainee=0.05（在用 279/279；孤儿 0.08）；SpeedStrength=0.4（278/279；MiG-31 0.49）；SpeedIntegralCoefficient=0.2（275/279；A-10/CM170/N62=0.23，F-117=0.005）。不确认就别动。
- `AgilityRadiusInMeter` 被社区/后作指为“转弯半径/机动性”；贴吧帖警告“转弯半径影响因素很多，数值不合理，可能弹出游戏”。改动请小步（300→350/400 这类原版档位）并备份。
- `MaxG` 20 占 259/279；9、16、17.1 是少数。20 可能是默认/软上限而非真实 20 g 结构限制；不要把它当血量或伤害阈值。
- `AirplaneType` 只有 46/284（在用 44 个全=1；2 个孤儿=2）；不是机种/角色枚举（44 架跨 F-16、Su-27、J-35 等）；不要靠它判模板。
- `EnginePowerInTons` 的 tons 是吨力（推力），不是排量/马力；量级与真实推力吻合（A-10 8≈2×40.3 kN、F-15 22、F-14 24、MiG-31 30）。推重比 proxy=EnginePower/Mass 在用 0.48–1.88（中位 0.63）。
- `CoefficientDeTrainee` 是法文“阻力系数”，不是 trainee/人员；和 `DragQuality` 是两项不同的阻力参数，原版在用基本恒 0.05。
- `PositionLiftCenterFromGravityCenterInMeter` 的符号约定未知：A-10=-0.45、F-117=+0.29、多数为负；不要把正负直接当“前/后”。
- `SpeedMaxDistance` 不是射程；`AnticipationTime`/`VerticalAnticipationTime` 不是冷却；`RollSoft`/`PitchSoft`/`YawSoft` 也不是弹药软伤。字段名容易误读。
- `WingPositionY` / `AileronPositionY` / `TwoRudderPositionY` 的相关性（0.56/0.69/0.85）说明它们是配套模板；轴/单位未证，不是真实米制坐标，不建议为了配模型去改。
- 5 个孤儿里 #114280/#114281 是在用模板的精确克隆（11 元 MiG-23 组 / 8 元 Su-22/Su-17 组），#114277 独立；它们全部没有 ClassNameForDebug / _ShortDatabaseName，找对象只能靠 id 或 handler→unit。
- `PitchSoft` 只缺 #114278/#114279（3.8 m 孤儿），在用 279/279；不要以为它全库可选。
- `TAirplanePhysicsConfiguration` 与 `TMouvementHandlerAirplaneDescriptor` 别混：Maxspeed、FlyingAltitude、MinimalAltitude、GunMuzzleSpeed、起落架字符串都在 handler；本类只有气动/飞控卡。

## 9. 证据（数据 / 社区 / rd_mod / EXE）

- 类：`TAirplanePhysicsConfiguration`，class_id=153；声明 59 个属性（属性 id 905–968 内 57 个 + 1625、1626）。类型：54 个 Float32 + 4 个 Bool + 1 个 UInt32（AirplaneType）。无 ControllerName、无 ObjectReference 属性、无 _ShortDatabaseName/ClassNameForDebug（284 个都没有）。
- 实例：284 个；id 56843–58904 内 278 个 + 113437（Unit_Mirage_IIIE2Z_SA）+ 孤儿 114277–114281；id 不连续（多数间隔 7–8）。
- 填充：46/59 属性 284/284 有值；13 个可选属性：PitchSoft 282、GameplayTuningDone 272、ServoControl_Pitch_TuningDone 272、GeometryTuningDone 236、ServoControl_Final_TuningDone 195、StructureLiftProportion 69、StructureLiftQuality 69、AirplaneType 46、TwoRudderPositionY 37、PitchIntegral 12、TwoReactorPositionY 9、BaseWingAngleInDeg 2、WingPositionX 2。所有已写 Bool 均为 True（无 False）。
- 引用：全库递归扫 ObjectReference/List/MapList/Map，指向本类的边共 279 条，全部来自 `TMouvementHandlerAirplaneDescriptor.PhysicsConfiguration`；279 个不同目标 = 279 个不同 handler（1:1 双射）；无其它类引用。本类没有任何向外的 ObjectReference。
- 覆盖：279 个 handler → 279 个 TModuleSelector.Default → 279 个 TUniteAuSolDescriptor.Modules['MouvementHandler']（每个单位恰 1 个；1 个 unit/配置）。5 个 orphan #114277–#114281 无任何入边；全库无跨单位共享的原版 physics。
- 共享/克隆：279 在用 physics 只有 45 种全字段值 tuple（284 个共 48 种，多出的 3 种是 #114277、#114278、#114279 三个孤儿各自独立）。最大模板：25 架（F-4/F-111/Su-24/JH-7 等）、22 架（A-5/F-5/F-86/MiG-17/19/Q-5 等）、19 架（F-16/Mirage 2000/Rafale/Su-27/Eurofighter/Gripen 等）、15 架（A-6/AV-8B/Harrier/J-22 等）、14 架（Mirage III/5/Kfir/Cheetah 等）、12/12/11/9。
- #114280 与 11 元 MiG-23 组（58048, 58152, 58160, 58167, 58175…）全字段（含 4 个 TuningDone）完全相同；#114281 与 8 元 Su-22/Su-17 组（57582, 57989, 58597, 58604, 58611…）完全相同。两者无入边，像备用/替换副本。
- 常量（284/284）：MinG=-3、RollAdjust=2500、SpeedMaxFactor=10、SpeedMaxDistance=100。在用近常量：CoefficientDeTrainee=0.05（279/279）、SpeedStrength=0.4（278/279，MiG-31 #58311=0.49）、SpeedIntegralCoefficient=0.2（275/279；A-10 #56843、CM170 #57052、N62 #58426=0.23，F-117 #57249=0.005）。
- 在用可变字段：AirplaneLength 11 种（10.0–15.7）、MassInTons 16 种（6–35）、WingSizeInM2 14 种（20–80）、AgilityRadiusInMeter 10 种（150–600）、MaxG 4 种（20×259、9×9、17.1×8、16×3）、RollStrength 19 种、RollSoft 10 种、PitchStrength 28 种、PitchSoft 27 种、AnticipationTime 26 种、VerticalAnticipationTime 12 种。
- 可选组共现：StructureLiftQuality 与 StructureLiftProportion 69/69 成对（只有 1 架也带 AirplaneType，27 架带 TwoRudder）；TwoReactorPositionY 9/9 全带 TwoRudderPositionY；TwoRudderPositionY 37 架中 27 架带 StructureLift 两项；PitchIntegral 12 个中 9 在用、3 孤儿。
- AirplaneType：在用 44/279 全=1（F-16 家族、Mirage 2000、Rafale、Su-27/30、Eurofighter、Gripen、J-35、F-117 等，跨所有角色）；2 仅出现在 #114278/#114279；未见 0 或其它值。
- TwoReactorPositionY 9 架 = 7 架 F-15 家族 + F-117 + F-16A Netz（F-16A Netz 是单发，疑复制痕迹）。PitchIntegral 在用 9 架 = MiG-29K、MiG-29S、MiG-31M、N62M、Su-22、Su-7B/BKL/Fitter-A 等。
- BaseWingAngleInDeg 与 WingPositionX 只在 #114278/#114279 两个 3.8 m 孤儿出现（0.2 / 0.48），279 架在用都不写；#114277 是独立的 14.8 m / 7.16 t 配置；#114278/#114279 仅 DragQuality（3.6 vs 3.77）与 MaxDiveAngleInDegree（10 vs 20）不同。
- 派生（在用）：HeightOverLength×AirplaneLength = 0.75–1.53 m（中位 0.94）；WidthOverLength×AirplaneLength = 0.96–5.18 m（中位 1.97）；EnginePowerInTons/MassInTons = 0.483–1.878（中位 0.629）；Mass×1000/WingSizeInM2 = 133–628 kg/m²（中位 309）。
- 相关性（在用，Pearson）：Mass↔Engine 0.81、Mass↔WingSize 0.77、WingSize↔Engine 0.78、AgilityRadius↔PitchStrength 0.68、LiftQuality↔AnticipationTime -0.65、RollStrength↔RollSoft 0.63、WingPositionY↔AileronPositionY 0.56、AileronPositionY↔TwoRudderPositionY 0.85 → 成组调参/模板复用，不是独立随机字段。
- 模板内差异示例：19 元组含 F-16C Block 50/52 #57424、Mirage 2000 #58319、Su-27M #58697、Eurofighter #57154、J-35F #57800：它们的 AirplaneLength=14.1、WingSize=34.77、Mass=7.81 等完全相同，仅 EnginePowerInTons（10/10/10/10/5.58）、LiftQuality（2.06/2.06/2.06/2.06/2.56）、Agility（300/300/300/300/320）、PitchSoft/PitchStrength 等少数不同。
- EXE（只读）：`WarGame3.exe` 中 `TAirplanePhysicsConfigurationProxy`@22796392、`AirplanePhysicsConfiguration`@22796428、`TAirplanePhysicsConfiguration`@22796460，其后 22796492–22797608 连续放全部 59 个字段名字符串（59/59 命中），证明 59 个字段都在 native 类里（仅存在性证明，未反汇编）。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` 8308–8340 有 `TAbstractAirplanePhysicsConfiguration`、`TAirplanePhysicsConfigurationProxy`、`TAirplanePhysicsConfiguration` 与 `TPropertyTraits<refptr<TAbstractAirplanePhysicsConfiguration>>`；8808–8815 有 `TMouvementHandlerAirplane` 及其 descriptor → native 侧确有抽象基类/Proxy 与飞机移动处理器。
- 社区：百度贴吧《战争游戏红龙-V16.08.23中文版+修改教程》(c.tieba.baidu.com/p/5304514963) 的搜索摘要列出 `121 TMouvementHandlerAirplaneDescriptor → 707(physicConfiguration) → 923(AgilityRadiusInMeter)`，并写“转弯半径影响因素很多，数值不合理，可能弹出游戏”（页面直接访问返回 403，只能取搜索摘要）。
- 社区：dreamfarer/WARNO-DATA Data Dictionary → Special to Planes → AgilityRadius：“I believe it to be the equivalent of TempsDemiTour for planes; states the turn radius. Certainly determines the agility of the plane in question.”（WARNO 后继字段，只能语义旁证）。
- 社区：Steam 指南《Wargame Red Dragon основы механики для новичков (гайд)》（EN0Tik，2020-11-02；Steam id 801941489）的“Радиус поворота самолета / 飞机转弯半径”一节：半径以米计、范围 150–500 m，是带对地攻击能力飞机的重要统计项、给战斗机很大优势——与本类 `AgilityRadiusInMeter` 的在用 150–600（400 最常见）和 A-10=150、MiG-31=500 相合，进一步支持它就是游戏内显示的转弯半径。
- 社区：TK3600 cheat sheet：all speed are ×52；78000=1050 m HA。WGRD Mod Toolkit `movement-sensors.md` 的 Aircraft and helicopters 一节没有 TAirplanePhysicsConfiguration 任何字段；`values-and-ownership.md` 的 ÷52、÷74.2857 只是通用换算且提醒“不是所有相近名字都适用”。
- rd_mod：`XJU9_J20_CHI.unit.wsd:1378-1435` 与 `XJU9_KJ2000_CHI.unit.wsd:1328-1385` 在文本源码里内联了整份 TAirplanePhysicsConfiguration（50 字段、3 个 TuningDone=true），50 个字段的值与在用的 MiG-21 组（15.7/20.0/12.0/7.0）逐字段相同 → 模组作者确实会整份照抄/内联该配置。
- 旧档校正：04-move-sense §TAirplanePhysicsConfiguration 的 284/279 在用/5 孤儿、Agility 400×114、MaxG 20×261/9×12、`CoefficientDeTrainee`=阻力系数等在本轮复现；旧表的属性表只列了 8 个字段（正文另提到若干），远未覆盖 59 个（尤其 13 个可选、4 个 TuningDone、位置字段与 control gain），4 个常量也未成表；本档补齐并给出在用/全库两套统计。
- 完整 279 条 handler↔selector↔unit↔physics 索引在 JSON all_instances；16 个样本全值在 sample_instances；5 个孤儿全值在 orphan_instances；45 组模板在 clone_groups；59 字段的 all/in-use 频次、range、fill 在 key_fields[].stats。

## 10. 未知 / open questions

1. 运行时公式：native `TMouvementHandlerAirplane` 如何组合这 59 个字段（哪些实时读、哪些只是编辑器/继承字段）没有函数级反汇编或实测；本档的字段语义主要是按名+旧表+统计推断。
2. 单位/量纲未全部证实：AirplaneLength 按米？为何 A-10=13.7 而真机约 16.26 m；WingSizeInM2 像真实翼面积（47.77≈47、F-14 60≈52）但不精确；HeightOverLength/WidthOverLength 的比例基、位置字段的 X/Y/Z 轴及单位均未证。
3. `AgilityRadiusInMeter` 是半转半径、盘旋直径还是控制目标半径？与 handler.Maxspeed 如何共同决定实际转弯？150–600 的 4 倍档差是否按比例影响手感？Steam 指南说游戏内 turn radius 是 150–500 m，而数据在用有 2 架（Avia 28、H5）是 600——是 UI 封顶/显示四舍五入还是版本差异？
4. `MaxG` 20 是否只是默认/软上限？16/17.1/9 是机型结构限制还是平衡？是否也会影响结构损伤/机炮射击/机动可用性？
5. `AirplaneType`（在用 44 个=1，孤儿 2=2）是什么枚举？为什么只有 44 架写、为什么 2 只在 3.8 m 孤儿里？1 与 2 差别是什么？
6. 5 个孤儿来源与用途：#114277 独立 48 字段；#114278/#114279 极端 3.8 m；#114280/#114281 是在用组精确克隆。是删除残留、占位还是未来内容/开发测试？
7. 13 个可选字段的缺省语义：不写=0 还是硬编码默认？StructureLiftQuality/Proportion 的 69/69 成对出现是否强制、是否真被读取？BaseWingAngleInDeg/WingPositionX 只在孤儿里，是否已成死字段？
8. TuningDone 的真实作用：是作者/编辑器标记，还是 native 校验“这份物理已调参、可启用”？为什么从不写 False？缺省与 True 有区别吗？
9. 常量/近常量是否真的参与运算：RollAdjust=2500、SpeedMaxFactor=10、SpeedMaxDistance=100、MinG=-3 是否硬编码默认；SpeedMaxDistance 的单位是什么？
10. `CoefficientDeTrainee` 与 `DragQuality` 的分工：前者是否只是基础阻力系数、是否被硬编码/覆盖；为何在用 279 全 0.05？
11. `RadialStrength/RadialSoft` 中 radial 指哪一轴（偏航/倾斜/径向过载）？Strength/Soft/Integral/Adjust 是否真是 PID/阻尼参数？PitchIntegral 只有 9 架在用，是否侧面证实是 I 项？
12. `PositionLiftCenterFromGravityCenterInMeter` 的正负方向约定；若改成 +0.3/−0.45 是否改变俯仰配平与盘旋。
13. `MaxDiveAngleInDegree` 是否影响对地攻击进入/中止（类似 WARNO AltitudeMin 的 break-off），还是只约束 AI 俯冲动画？
14. 速度控制环（SpeedStrength / SpeedIntegralCoefficient / SpeedMaxFactor / SpeedMaxDistance）与 handler.Maxspeed 的交互；90% 飞机全同值是否代表默认参数。
15. 为什么 279 架只有 45 种 tuple、AirplaneType/StructureLift*/TwoRudder*/PitchIntegral 集中在少数模板？是后期补丁的渐进调参吗？能否用模板组反向识别飞机代际？
16. EXE 字段表顺序与 NDF 声明顺序不同（EXE 顺序：AirplaneType, AirplaneLength, …, BaseWingAngleInDeg 在 Rudder 之后，PitchIntegral 在 PitchStrength 之后，WingPositionX 在 WingPositionY 之前，TwoRudder 在 TwoReactor 之前）；是否就是 C++ 内存布局？是否还有未声明/只读字段？
17. RTTI 有 TAbstractAirplanePhysicsConfiguration/Proxy：是否有编辑器专用代理字段或另一套默认值？为何 WGRD 需要 Proxy？
18. WARNO 把 AgilityRadius 等搬到 unit descriptor，WGRD 这里的 physics 字段在续作如何演化/合并？未做跨作比对。

## 11. 实验规格（全部 not_run；未启动游戏）

| id | status | 做法（摘要） | 判据 |
|---|---|---|---|
| AP-T1-agilityradius-turn | not_run | 检验 AgilityRadiusInMeter 是否决定固定翼实际盘旋半径。复制 Unit_A10_Thunderbolt_II #20557；克隆 selector #32303 + handler #45200 + physics #56843（三件都 clone，handler.PhysicsConfiguration 改指 clones）。A：AgilityRadius 150→300；B：150→600；C：原样。平地图、无武器，手动/自动盘旋 180° 与 360°，量转弯直径与用时。 | 未执行（not_run）。判据：直径/180°时间随数值单调变大 → 字段生效；不变 → 编辑期/被覆盖。贴吧警告数值不合理可能弹出游戏：先备份，300/600 小步试，异常即停。 |
| AP-T2-maxg-limit | not_run | 检验 MaxG 是否限制转弯/拉起。A-10 physics clone：A MaxG 16→9；B 16→20；C Tornado #58896：20→9；D 原样。持续满杆转弯与俯冲拉起，看是否被限、失速、改出或攻击中断。 | 未执行（not_run）。判据：MaxG 小 → 拉杆/转弯受限或提前改出 → 参与实时飞行；无变化 → 只是展示/未用。 |
| AP-T3-mass-engine | not_run | 检验质量与推力。A-10 physics clone：A MassInTons 10→20；B 10→5；C EnginePowerInTons 8→16；D 8→4；E 原样。同一起点同油量：平飞 500→1000 km/h 用时、爬升到固定高度用时。 | 未执行（not_run）。判据：Mass 加倍加速/爬升变慢，推力加倍变快 → 字段参与；都没变化 → 被其它逻辑覆盖/未读取。 |
| AP-T4-roll-response | not_run | 检验滚转增益。A-10 physics clone：A RollStrength 1.5→0.3；B RollSoft 0.1→0.3；C AileronAngularRangeInDeg 15→18；D RollAdjust 2500→0（另组）；E 原样。录屏量 180° 滚转时间与超调。 | 未执行（not_run）。判据：Strength 小→滚转慢；Soft 大→更钝/更平滑；角行程大→更快；RollAdjust 若影响→不是死字段。 |
| AP-T5-pitch-yaw-anticipation | not_run | 检验俯仰/偏航控制与 AnticipationTime。A-10 physics clone：A AnticipationTime 0.94→0.2；B →2.0；C VerticalAnticipationTime 1.5→0.5；D PitchStrength 0.0035→0.014；E YawStrength 0.2→3.0；F 原样。观察松杆回中、超调、振荡。 | 未执行（not_run）。判据：时间/增益改变→响应与摆动变化；完全无变化→需要更精细量测或字段僵死。 |
| AP-T6-aero-geometry | not_run | 检验气动几何/升阻系数。A-10 physics clone：A WingSizeInM2 47.77→95.54；B LiftQuality 5.0→2.5；C DragQuality 3.89→10；D AirplaneLength 13.7→27.4（孤立）；E 原样。量极速衰减、盘旋半径、俯冲加速/减速。 | 未执行（not_run）。判据：翼面积/升力大→转弯更紧/失速更低；阻力大→极速/加速下降；无变化→只是展示或被覆盖。 |
| AP-T7-optional-fields | not_run | 检验 13 个可选字段的缺省语义。以 Tornado #58896（缺 StructureLift*、TwoRudderPositionY、AirplaneType、PitchIntegral、TwoReactorPositionY）clone physics：A 加 StructureLiftQuality=5.0 + StructureLiftProportion=0.25；B 加 TwoRudderPositionY=1.2；C 加 PitchIntegral=0.015；D 加 AirplaneType=1；E 加 TwoReactorPositionY=0.4；F 只加 StructureLiftQuality（不成对）；G 原样。另用 A-10 删除 StructureLift 两项/TwoRudder 做反向。看加载报错与飞行差异。 | 未执行（not_run）。判据：成对加→行为变化→缺省有引擎默认值；单加→报错/不变→必须成对；全不变→可能多为遗留/仅编辑器字段。 |
| AP-T8-tuning-flags | not_run | 检验 4 个 TuningDone 是否纯编辑器标记。A-10 physics clone（原件有 Geometry/Gameplay/Servo_Pitch=true、无 Final）：A 全部改 False；B 全删；C 补 ServoControl_Final_TuningDone=True；D 原样。看加载、飞行与界面是否变化。 | 未执行（not_run）。判据：全部组无行为变化→纯元数据；若 False 导致不加载/拒绝编辑→是校验标记。 |
| AP-T9-constants-perturb | not_run | 探针常量/近常量是否真被读取。A-10 physics clone：A MinG -3→-10；B RollAdjust 2500→0；C SpeedMaxFactor 10→1；D SpeedMaxDistance 100→10；E CoefficientDeTrainee 0.05→0.5；F SpeedStrength 0.4→0.1。逐项飞行至少 5 分钟。 | 未执行（not_run）。判据：任何操控/速度变化→不是装饰常量；全无变化→可能是硬编码/未用。用于识别死字段。 |
| AP-T10-orphans-as-template | not_run | 查 5 个孤儿能否当模板。把 #114277（14.8 m、7.16 t、600 m）、#114278/#114279（3.8 m、0.05 t、AirplaneType=2）、#114280（MiG-23 组克隆）、#114281（Su-22 组克隆）分别作为 PhysicsConfiguration 指向一个克隆的 A-10 handler，载入后看崩溃/能否起飞/性能异常。 | 未执行（not_run）。判据：能正常飞→只是无单位引用；3.8 m 两份极端值崩溃/异常→测试残留；114280/114281 与在用组全同→备用副本。 |
| AP-T11-speed-loop | not_run | 检验速度环参数。F-117 #57249 clone（SpeedIntegralCoefficient 0.005）→改成 0.2；A-10 #56843 clone（0.23）→0.2；MiG-31 #58311 clone（SpeedStrength 0.49）→0.4；对比加速到极速的曲线/超调与极速值。 | 未执行（not_run）。判据：曲线/超调变化→这些速度环字段生效；无变化→与 handler.Maxspeed 的交互另算。 |

## 12. 来源（本轮查过）

- docs/modules/DEEP_PLAN.md §2（深度档案字段标准）
- data/reports/schema_reference.json → TAirplanePhysicsConfiguration（284 / 59 属性 / 填充与初版中文义）
- docs/modules/04-move-sense.md §TAirplanePhysicsConfiguration（旧浅层档案，本轮逐项校正/补齐）
- docs/modules/00-overview.md §1/§3（换算口径；没有单列本类字段）
- docs/modules/deep/TMouvementHandlerAirplaneDescriptor.md 与 data/modules/deep/TMouvementHandlerAirplaneDescriptor.json（279 个 1:1 引用、5 孤儿、45 种值 tuple、MA-T5 实验）
- docs/UNIT_AUTHORING_GUIDE.md §3.2（模块表）/ §4.2（克隆底稿）/ §4.4（clone-module 流程）
- docs/NDF_DATA_GRAMMAR.md §1.2–1.4（对象/ObjectReference/共享/五种标识）
- docs/UNIT_SCHEMA.md（TAirplanePhysicsConfiguration 284 / 59）
- data/schema/units.json（单位 role/country/year/price 的连接；用于样本/模板与角色统计）
- archive/shelved/docs/FIELD_GLOSSARY.md:195-291（旧自动中文字段表；只作按名释义线索，未当实证）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md §Aircraft and helicopters（查过：无本类字段）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md（÷52、÷74.2857142857 的通用换算；带“不适用于所有相似字段”警告）
- https://github.com/BlackTeaRemos/WGRD-Mod-Toolkit （Toolkit 仓库）
- archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd:1372-1435
- archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_KJ2000_CHI.unit.wsd:1322-1385
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md:68,216（表清单与固定翼行）
- archive/shelved/reverse_engineering/re_rtti.txt:8308-8340,8808-8815
- D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe 只读字符串扫描（22796392–22797608；未改）
- http://c.tieba.baidu.com/p/5304514963?pid=119749880992&see_lz=1 （百度贴吧修改教程；搜索摘要引用，直接访问 403）
- https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary （AgilityRadius 条目）
- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets （速度×52、高度换算）
- https://steamsolo.com/guide/wargame-red-dragon-wargame-red-dragon/ （Steam 指南俄文镜像；『Радиус поворота самолета』：转弯半径以米计、150–500 m）
- https://steamcommunity.com/sharedfiles/filedetails/?id=801941489 （Steam 指南原文 id 801941489，EN0Tik，2020-11-02）
- Web 搜索查过："TAirplanePhysicsConfiguration"、"AgilityRadiusInMeter"、"AileronAngularRangeInDeg"、"StructureLiftProportion"、"GameplayTuningDone"、"AirplaneLength" "WingSizeInM2"、wgrd-cons-tools 等；没有找到 WGRD 该 physics 类的逐字段公开文档（WGRD Mod Toolkit movement-sensors 未列本类字段；grep.app 连接超时）。社区证据仅贴吧帖、WARNO 词典、TK3600 表和 Steam 指南的转弯半径/换算。
- data/ndf/everything.ndfbin（Build 131544；class 153；本档所有计数/分布/引用均本轮重算）

完整结构化证据（25 条 evidence）、59 字段逐项 stats、45 组模板、16 个样本全值、5 个孤儿全值、279 条 physics↔handler↔selector↔unit 索引在 [JSON](../../../data/modules/deep/TAirplanePhysicsConfiguration.json)。
