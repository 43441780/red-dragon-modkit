# 01 · 武器链九类 NDF 模块分析

> 数据源：`data\ndf\everything.ndfbin`（原版）实测；字段填充/样本来自 `data\reports\schema_reference.json`，并回原库逐类重算。`#数字` 是 NDF object id；`List[n]` 是值列表。实例数按 `class_id` **精确计数、不合并子类**（`TTurretBombardierDescriptor` 94 个不在本文范围，只在调用关系里出现）。
> 置信度：**确定**＝字段/引用结构、计数与多份资料互证；**推测**＝命名/单侧结构支持但缺实机验证；**不确定**＝只能实验。粗体＝装配时优先关心的属性。
> “必需/关键”是经验口径（全库 100% 填充或链上不可缺少），**不是引擎 schema 强制**；稀疏对象里漏写字段通常取零值/默认行为。“填充”抄 schema_reference 的 used/total。`docs/NDF_WEAPONS.md` 与社区 WGRD Mod Toolkit（`weapons.md`、`mounts-loadouts.md`）的换算为：米 = 原始值 × 7/520，角度为弧度，转速为 rad/s。

## 总览

| 类名 | 中文名 | 实例数 | 一句话 | 置信度 |
|---|---|---:|---|---|
| `TWeaponManagerModuleDescriptor` | 武器管理器模块 | 2008 | 一个单位全部炮塔与 29 格备弹池的总入口 | 确定 |
| `TTurretTwoAxisDescriptor` | 双轴炮塔描述符 | 1874 | 可水平/俯仰转动的炮塔：射界、转速、Tag、挂载列表 | 确定 |
| `TTurretUnitDescriptor` | 单轴/固定炮座描述符 | 807 | 没有转速字段的炮座/发射架（航空炮、导弹架等） | 确定 |
| `TTurretInfanterieDescriptor` | 步兵炮塔描述符 | 744 | 步兵班的武器组容器；无 Tag、无角度、无转速 | 确定 |
| `TMountedWeaponDescriptor` | 挂载武器描述符 | 4986 | 一条“挂载”：弹药引用 + 特效标签 + 备弹池/连发开关 | 确定 |
| `TAmmunition` | 弹药描述符 | 2092 | 武器数值本体：伤害、射程、射速、弹种、命中规则引用 | 确定 |
| `TModernWarfareHitRollRule` | 现代战争命中掷骰规则 | 107 | 四个概率组成的规则，被 2092 个弹药共享引用 | 确定 |
| `TMissileCarriageModuleDescriptor` | 导弹挂载模块描述符 | 489 | 模型可见导弹/挂架显示模块，不是武器数值入口 | 确定 |
| `TMissileCarriageWeaponInfo` | 导弹挂载武器信息 | 711 | 一条可见导弹组：`WeaponIndex`/`MissileType`/`Count` 等 | 推测 |

### 主链与全库不变量

```text
TUniteAuSolDescriptor ─ Modules["WeaponManager"] → TModuleSelector ─Default→ TWeaponManagerModuleDescriptor
  └ TurretDescriptorList[] → TTurretTwoAxisDescriptor | TTurretUnitDescriptor | TTurretInfanterieDescriptor
       └ MountedWeaponDescriptorList[] → TMountedWeaponDescriptor ─Ammunition→ TAmmunition ─HitRollRule→ TModernWarfareHitRollRule
TUniteAuSolDescriptor ─ Modules["MissileCarriage"] → TModuleSelector ─Default→ TMissileCarriageModuleDescriptor
  └ Connoisseur → TMissileCarriageConnoisseur ─WeaponInfos[]→ TMissileCarriageWeaponInfo
```

- 全库 2204 个 `TUniteAuSolDescriptor`，2008 个有 `WeaponManager`（196 个无），489 个有 `MissileCarriage` 且这 489 个也都有 `WeaponManager`。2008 个管理器各属唯一单位；炮塔 3519 个（1874+807+744+94）和挂载 4986 个也都**每个只被引用一次**（没有共享炮塔/挂载）。
- **弹药与命中规则才是共享点**：挂载只碰到 1794 个弹药（2092−1794=298 个没被任何挂载用；其中 282 个完全无人引用）。1794 个中被 ≥2 个挂载共用的有 804 个、被 ≥2 个单位共用的有 786 个；最共享 `#81464`（202 个挂载、200 个单位）。107 个 `HitRollRule` 全被引用，最共享 `#34433`（266 个弹药、171 个单位）。
- **所有 2008 个 WeaponManager selector 与 489 个 MissileCarriage selector 都有 1 个 `Selection`，且共用同一个 `TModuleSelectorFilter #34410`**；其 Condition `#47305` 是 `OR(ParamEquals_Integer(ParamId=11, 1), ParamEquals_Integer(ParamId=11, 2))`。共享 filter/condition 不要改；原版**没有任何**武器管理器/导弹挂载是直接挂描述符的。另：5 种直挂模块（Flags 等）是别的控制器，与本链无关。
- `T-34` 链速查（`Unit_T34_85M #19914`）：selector `#28612` → manager `#41579`；`TurretDescriptorList=[#53659, #53660]`；`Salves=[38,10,-1×27]`、`SalvoIsMainSalvo=[F,F,F,F]`（无 `HasMainSalvo`）。
  - 炮塔 0 `#53659`（`tourelle1`、TagIndex 1、NbFX 1）→ 挂载 `#70663`→弹药 `#87905`（Arme 44，HEAT 码→穿甲 10）、`#70664`→弹药 `#87906`（Arme 3、HE）；两挂载都**没写** `SalvoStockIndex`，共用 `Salves[0]=38`。
  - 炮塔 1 `#53660`（`tourelle2`、TagIndex 2、NbFX 1）→ 挂载 `#70665`→弹药 `#81197`（Arme 1、重机枪、`SalvoStockIndex=1`、`SalvoStockIndex_ForInterface=1`）。
  - 命中规则：`#87905` 与 `#87906` 共用 `#94387`（.40/.05/.05/.01）；`#81197` 用 `#94136`（.10/.05/.05/.01）。

## TWeaponManagerModuleDescriptor

**1) 作用与置信度：确定。** 武器管理器：单位 `Modules["WeaponManager"]` 的最终描述符，持有全部炮塔和备弹池；2008 个实例全部唯一对应 1 个单位。使用它的单位中，1265 个含双轴炮塔、421 个含 Unit 炮座、372 个含步兵炮塔、92 个含 Bombardier 炮塔；141 个管理器混用 ≥2 种炮塔类（其中 1 个混 3 种）。

**2) 关键属性**（6 个声明；除 `HasMainSalvo` 外 5 个全填）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`TurretDescriptorList`** | List\<ObjectRef\> | 炮塔/武器组列表；各项依次引用 2 轴/Unit/Infanterie/Bombardier 的炮塔。**至少 1 项** | 长度 `1:822, 2:935, 3:228, 4:4, 5:6, 6:6, 7:3, 8:2, 10:1, 14:1`；T-34 为 2 |
| **`Salves`** | List\<Int32\> | 29 格备弹池（0 基）；每格是“基数/弹数”，`-1`=未用。由挂载的 `SalvoStockIndex` 选格，不是按炮塔下标自动编号 | 恒 29 项；`-1` 54,387 格、正值 3,845 格、无 0，范围 1–400；正值众数 10(495)、4(451)、1(441)。T-34 `[38,10,-1×27]` |
| `SalvoIsMainSalvo` | List\<Bool\> | “主齐射”4 位标记；只知名称和位图 | 恒 4 项；True 437 / False 7595；T-34 全 False |
| `HasMainSalvo` | Bool | 主齐射摘要；写出的全是 True，且与 `SalvoIsMainSalvo` 有 True **完全一致**（301 个有 True；1707 个无） | 301/2008；这 301 个 = 258 个固定翼 + 43 个舰船。T-34 未写 |
| **`ControllerName`** | TableString | 管理器控制器的固定名；selector 与描述符同名 | 2008/2008 = `WeaponManagerController` |
| **`_ShortDatabaseName`** | TableString | 唯一短名/调试用途，跟随单位命名 | 2008 个值全部不同；T-34 = `WeaponDescriptor_Unit_T34_85M` |

> `Salves` 不是“按炮塔序号”：A-10 第 2 炮塔显式 `SalvoStockIndex=2`、AH-64 第 1 炮塔显式 1 而第 3 炮塔缺省读 0；同一个 T-34 主炮的 AP/HE 两条挂载又共用 0 格。索引默认规则见 `TMountedWeaponDescriptor` 一节的 2976/2976 实测。

**3) 调用关系。** 直接引用者只有一个：`TModuleSelector.Default`（2008 条、2008 个 selector、2008 个目标）；selector 再位于 `TUniteAuSolDescriptor.Modules` 的 `"WeaponManager"` 表项。出边只有 `TurretDescriptorList`，合计 3519 条：→ 双轴 1874、→ Unit 807、→ 步兵 744、→ Bombardier 94。T-34 管理器 `#41579` 在第 3 层：单位 → selector `#28612` → manager → 两座炮塔 → 三条挂载 → 三份弹药。

**4) 拼装提示。** 模板用 T-34 的 `#41579`（手册项目别名 `tweaponmanagermoduledescriptor_41579`）。克隆后：① `ControllerName` 保持 `WeaponManagerController`；② 换唯一 `_ShortDatabaseName`；③ `TurretDescriptorList` 指向克隆的炮塔；④ 保留 `Salves` 的 **29 项**与 `SalvoIsMainSalvo` 的 **4 项**（长度不能随炮塔数缩）；⑤ 不要直接塞进单位 Modules，要用 `link 单位 WeaponManagerController 新管理器`（或克隆 selector 改 `Default`）；⑥ `HasMainSalvo` 不是必写，只在与 4 位标记一致时保留，别当成“有主武器”的开关随便设 True。管理器本身原版不共享，但复制整个单位后不深克隆就会共享。

**5) 待验证 / 实验。** E1：克隆 `#41579`，`Salves[0] 38→4`，看 AP/HE 两行是否一起变 4、是否打 4 发后主炮就空。E16：对 `Unit_Chamsuri`（4 位 `[T,T,F,F]`、`HasMainSalvo=T`）清空标记并删 `HasMainSalvo`，看军械库/炮术 UI 是否有“主齐射”相关变化。

## TTurretTwoAxisDescriptor

**1) 作用与置信度：确定。** 可转动的双轴炮塔，也是 T-34 两座炮塔的类型：1874 个实例分布在 1265 个管理器，结构 13 字段全部公开。关键角度是**弧度总量**，不是度。

**2) 关键属性**（13 个声明，下表 8 行；粗体为必需/主字段）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`MountedWeaponDescriptorList`** | List\<ObjectRef\> | 本炮塔的挂载列表；1–4 项 | `1:1145, 2:611, 3:111, 4:7`；T-34 主炮 `[#70663,#70664]`、副炮 `[#70665]` |
| **`Tag`** / **`TagIndex`** | TableString / UInt32 | 外观骨骼/operator 标签与 1 基序号；必须与模型/开火 FX 对齐 | 全填；`tourelle1` 1256、`tourelle2` 485 … `tourelle14`；TagIndex 1–14，与 Tag 后缀仅 6/1874 不一致（模板内一致） |
| **`AngleRotationMax`** | Float32（弧度） | **水平总射界**；限制公式 `abs(1.1*wrappedBearingFromBase) < AngleRotationMax/2`（WGRD Mod Toolkit），2π=360° | 5°–360°；360°1509、180°86、315°69、220°63、15°54、80°34、90°20。T-34=6.283185（360°） |
| **`AngleRotationMinPitch` / `MaxPitch`** | Float32（弧度） | 俯仰下限/上限；Min 少 175 个未写（按 0 处理），Max 全填 | Min −75°…−5°（−10° 1596）；Max 10°–90°（45° 735、75° 541、25° 502）。T-34 −10°…+25°（主）/ −10°…+45°（副） |
| **`VitesseRotation`** | Float32（rad/s） | 炮塔水平转速。显示 °/s = 原值×180/π | 10 种值；30°/s 424、150°/s 696、80°/s 262、60°/s 136、360°/s 90。T-34 30°/s（主）、150°/s（副） |
| **`NbFX`** | Int32 | 可用的炮口/开火特效槽数量；**不等于挂载数** | 1–24；1:1683、4:94、2:74。T-34 两座都是 1，尽管主炮塔有 2 个挂载 |
| `UnitIdleManagerDescriptor` | ObjectRef | 待机动作管理器；建议保留模板引用 | 1709/1874 (91.2%)；三型：WatchForward 1291（T-34 `#59092`）、ArtillerieAutoMoteur 251、DCA 167 |

> 可选字段（不进表）：`AngleRotationBase` 135/1874（7.2%，水平中线，如 1.5708=90°、3.14159=180°）；`AngleRotationBasePitch` 396/1874（21.1%，多为 0.17453=10°）；`TargetPositionPhysicalPropertyName` 与 `FlyingTimeAndHitPhysicalPropertyName` 各 1025/1874（54.7%，成对形如 `TargetPositionTurret1`/`FlyingTimeAndHit1`）。**schema_reference 对 `AngleRotationMax` 写的“度”是错的，原值是弧度。**

**3) 调用关系。** 只被 `TWeaponManagerModuleDescriptor.TurretDescriptorList` 引用（1874 条、1265 个管理器；每个炮塔恰好 1 个引用者）。出边：`MountedWeaponDescriptorList` 2728 条 → `TMountedWeaponDescriptor`；`UnitIdleManagerDescriptor` 1709 条 → 三种 TUnitIdleManager*。T-34 的两座炮塔就是本节实例：`#53659`（主炮塔）与 `#53660`（副炮塔）。

**4) 拼装提示。** 最稳的模板是 T-34 主炮塔 `#53659`（手册别名 `tturrettwoaxisdescriptor_53659`）。克隆后设 `MountedWeaponDescriptorList` 指向克隆的挂载，保留 `Tag= tourelle1`/`TagIndex=1`（只有换模型且模型有对应骨骼时才改，Tag/TagIndex 成对改）；`NbFX` 按模型实际 FX 槽保留（不要按武器数填，T-34 主炮塔 2 挂载仍为 1）；角度都写弧度；只限制 30° 总射界就写 0.523599（约 ±15°）而非 30；要偏移射界才设 `AngleRotationBase`。`UnitIdleManagerDescriptor #59092` 是共享的，别改它；一般照抄。一个管理器可混用不同炮塔类（全库 141 个管理器混用 ≥2 种，含 Bombardier），但同一炮塔内挂载数组顺序要与模型/动作兼容。

**5) 待验证 / 实验。** E5：克隆 `#53659`，`AngleRotationMax 6.283185→0.523599`，看是否真为“总弧 30°”（约 ±15°），还是表现为 ±30°。E6：克隆 `#53659`，`VitesseRotation 0.523599→2.617994`，看炮塔跟踪是否从 30°/s 变 150°/s。

## TTurretUnitDescriptor

**1) 作用与置信度：确定。** 没有 `VitesseRotation` 的炮座/固定炮塔，常见于航空炮架、导弹发射架和部分装甲车辆；807 个实例分布在 421 个管理器。结构（10 字段）与 A-10、导弹车实例证实了用途。

**2) 关键属性**

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`MountedWeaponDescriptorList`** | List\<ObjectRef\> | 挂载列表；多数只有 1 项 | 807/807；`1:776, 2:31`。A-10 炮塔 1（`#56839`）有 2 项，炮塔 2（`#56840`）有 1 项 |
| **`Tag`** / **`TagIndex`** | TableString / UInt32 | 仍按外观骨骼标签绑定，但只出现 1–3 | `tourelle1` 316、`tourelle2` 253、`tourelle3` 238；TagIndex 一一对应（807/807 后缀一致） |
| **`AngleRotationMax`** | Float32（弧度） | 水平总射界；**本类最大只有 120°** | 5°–120°；16°304、80°289、90°109、20°88、120°12、10°3、5°2。A-10 炮塔 1=16°（0.27925），炮塔 2=80°（1.39626） |
| **`AngleRotationMinPitch` / `MaxPitch`** | Float32（弧度） | 俯仰上下限；全填 | Min −60°…−5°；Max +8°…+60°。A-10 塔 1 = −5°…+8°，塔 2 = −30°…+30° |
| **`NbFX`** | Int32 | FX 槽数，非挂载数 | 1–10；2:421、1:270、83 个 4、27 个 8；A-10 塔 1=1（2 挂载）、塔 2=2 |
| `OwnerTurnHisChassisVerticallyToAttack` | Bool | 固定炮座是否要求车体垂直对准目标 | 576/807（71.4%），写出的全是 True；A-10 两塔都 True。未写 231 个 |
| `TargetPositionPhysicalPropertyName` / `FlyingTimeAndHitPhysicalPropertyName` | TableString | 可选物理属性名；各 273/807，成对 | 多为 `TargetPositionTurret1` / `FlyingTimeAndHit1`（261） |

> 本类**没有** `VitesseRotation`、`AngleRotationBase`、`AngleRotationBasePitch`、`UnitIdleManagerDescriptor`。往本类加这些未声明属性会被校验工具报“未声明”，改了也不生效。

**3) 调用关系。** 只被 `TWeaponManagerModuleDescriptor.TurretDescriptorList` 引用（807 条、421 个管理器，1:1 不共享）；出边只有 `MountedWeaponDescriptorList` 838 条 → `TMountedWeaponDescriptor`。T-34 **不用**本类。A-10 用两座：`#56839`（30mm 炮座）、`#56840`（Maverick 发射架）。

**4) 拼装提示。** 按角色选模板：固定机炮/小射界 → A-10 炮塔 1 `#56839`（16°、−5…+8°、NbFX1、`OwnerTurn=true`）；导弹发射架 → A-10 炮塔 2 `#56840`（80°、±30°、NbFX2）或 2K12 Kub 的双轴炮塔（它不是 Unit 类，别混）。克隆后只改 `MountedWeaponDescriptorList` 和必要的 `Tag/TagIndex`；保持 Tag 与模型骨骼匹配（本类只有 1..3）；不要补 `VitesseRotation`。`OwnerTurnHisChassisVerticallyToAttack=True` 在航空/导弹车模板里很常见，是否保留取决于你要不要车体参与垂直瞄准。若从 T-34 这类双轴炮塔改成本类，是换炮塔机制（不是只改数值），外观 tag 与 FX 也要核对。

**5) 待验证 / 实验。** E12：复制 A-10，克隆 `#56839`，把 `OwnerTurnHisChassisVerticallyToAttack` 从 True 改为未写/False，瞄准超出俯仰限位的目标，看车体是否还自动上仰。

## TTurretInfanterieDescriptor

**1) 作用与置信度：确定。** 步兵班的武器组容器：没有 Tag/TagIndex、角度和转速，只能挂 `MountedWeaponDescriptorList`；`NbFX` 恒为 1。步兵整体转身，所以不存在独立炮塔射界。

**2) 关键属性**（共 4 个，全表如下）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`MountedWeaponDescriptorList`** | List\<ObjectRef\> | 步兵班的全部武器组入口 | 744/744；`1:162, 2:582`。`Unit_CHI_85_Riflemen` 有两个步兵炮塔 `#48542`（无物理名）与 `#48543`（有物理名），各 2 个挂载 |
| **`NbFX`** | Int32 | FX 槽数；**恒 1**，即便 2 个挂载也如此 | 744/744 全 1 |
| `TargetPositionPhysicalPropertyName` | TableString | 可选物理属性名，只出现 `TargetPositionTurret2` | 223/744（30%），全部同一值 |
| `FlyingTimeAndHitPhysicalPropertyName` | TableString | 可选物理属性名，只出现 `FlyingTimeAndHit2` | 223/744，全部同一值 |

**3) 调用关系。** 只被 `TWeaponManagerModuleDescriptor.TurretDescriptorList` 引用（744 条、372 个管理器）；出边只有 `MountedWeaponDescriptorList` 1326 条 → `TMountedWeaponDescriptor`。T-34 不用。例：`Unit_CHI_85_Riflemen` 的两个步兵炮塔即 `#48542`、`#48543`，各 2 个挂载（共 4 个）。

**4) 拼装提示。** 模板用 `Unit_CHI_85_Riflemen` 的 `#48542`/`#48543`（推荐克隆后者以保留成对物理属性名）。克隆后 `MountedWeaponDescriptorList` 指向克隆的挂载；`NbFX` 保持 1；不要加 Tag/TagIndex/角度/Vitesse（不是本类字段）。大多数 2 挂载（582/744）不是错误；只放 1 个也可（162/744）。步兵单位通常有 2 个此类炮塔，需要与单位的外观/班组人数配置配合，但不是由本类控制班组人数。

**5) 待验证 / 实验。** E14：复制 `Unit_CHI_85_Riflemen`，克隆 `#48543`，`MountedWeaponDescriptorList` 从 2 项减到 1 项，看对应武器栏/开火是否消失，验证“步兵炮塔只是武器组容器”。

## TMountedWeaponDescriptor

**1) 作用与置信度：确定。** 一条挂载链接：把弹药、开火特效标签、备弹池索引与连发/行进射击等开关连到炮塔。4986 个实例每个只出现在一个炮塔列表里。它本身没有伤害、射程或命中数值。

**2) 关键属性**（7 个声明，全表）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`Ammunition`** | ObjectRef→TAmmunition | 本挂载使用的弹药；多条挂载可共享同一弹药 | 4986/4986；只指向 1794 个不同弹药。T-34 #70663→#87905、#70664→#87906、#70665→#81197 |
| **`EffectTag`** | TableString | 开火动画/特效标签，须与外观 `TDepictionTemplate.Actions` 的键一致 | 4986/4986；10 种：`weapon_effet_tag1`1936、`tag2`1208、`tag3`1204、`tag4`552、`tag5`45、`tag6`16… T-34 用 tag1/2/3 |
| `SalvoStockIndex` | Int32 | 备弹池索引（0–28）；**写出的**只有 1–13，缺省（未写）按 0 用——2976 个缺省挂载全部落在 `Salves[0]` 正值上，2010 个显式值也全落在正值上 | 1:1110、2:652、3:193、4:21…13:1；缺省 2976；**无显式 0**。T-34 机枪=1，主炮 AP/HE 未写→0 |
| `SalvoStockIndex_ForInterface` | Int32 | 卡面/界面计数用的别名，可与库存组不同；`-1`=隐藏计数 | 2000/4986；`-1` 45、1:1130、2:656、3:169；T-34 机枪写 1，主炮未写。全库 88 个挂载与库存索引不同 |
| `TirEnMouvement` | Bool | 行进间射击能力；写出的全为 True，未写 1348 个（推测为不启用） | 3638/4986（73.0%）；T-34 仅机枪写 True，主炮未写 |
| `TirContinu` | Bool | 跨齐射边界的持续射击；写出的全为 True | 1748/4986（35.1%）；T-34 机枪 True |
| `AnimateOnlyOneSoldier` | Bool | 只让一名士兵播开火动画（步兵常用） | 1826/4986（36.6%）；T-34 机枪 True；`Unit_CHI_85_Riflemen` 的 #61445 等也写 True |

> 三个 Bool 在原库**只出现 True、不出现 False**（均为稀疏省略），装配时“要关闭”就保持未写，不要写 False 去对抗原版惯例。

**3) 调用关系。** 入边来自四类炮塔的 `MountedWeaponDescriptorList`，合计 4986 条、4986 个不同目标（每个挂载恰被一处引用）：双轴 2728、步兵 1326、Unit 838、Bombardier 94。出边只有 `Ammunition` 4986 条（指向 1794 个弹药）。T-34 三条挂载 `#70663`（AP）、`#70664`（HE）、`#70665`（机枪）处在第 4 层（单位→manager→炮塔→挂载→弹药）。

**4) 拼装提示。** 最简模板用 `#70663`（手册别名 `tmountedweapondescriptor_70663`，只有 `Ammunition`+`EffectTag`）；要全套开关的示例用机枪 `#70665`（7 个属性）。克隆后：① `Ammunition` 指向克隆的弹药（改数值必须克隆弹药）；② `EffectTag` 用模型 `Actions` 里已有的 tag（T-34 模型可用 tag1/2/3；凭空换新 tag 不会自动生成 FX）；③ 新增武器要同时让 `Salves[index]>0` 并把 `SalvoStockIndex=index`；索引 0 可以沿用原版“省略”写法（实测缺省等价于 0），1–28 写显式值；④ `SalvoStockIndex_ForInterface` 可设 1..3 或 -1，`-1` 只藏计数不等于没弹；⑤ 机枪/步兵保留 `TirContinu`、`AnimateOnlyOneSoldier=True`，主炮不要照抄 `TirEnMouvement`（T-34 主炮没写）。原版挂载不共享，但共享管理器/复制单位时要确认整条链是否深克隆。

**5) 待验证 / 实验。** E7：克隆 T-34 主炮挂载 `#70663` 并加 `TirEnMouvement=True`，重接克隆弹药，看主炮能否行进射击、卡面是否有对应标签。E8：克隆 `#70663`，把 `EffectTag` 从 `weapon_effet_tag1` 改成 `weapon_effet_tagX`，看伤害/弹道不变但炮口特效或开火动画是否消失。

## TAmmunition

**1) 作用与置信度：确定。** 一份弹药的数值本体（62 个声明）：所有损伤、射程、节奏、散布、弹道、制导弹、图标等都在它上面，2092 个实例。红龙没有单独的 Weapon 类；“改武器”就是改它（以及共享出去的 `HitRollRule`）。

**2) 关键属性**（从 62 个中取 8 行；其余见下）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`HitRollRule`** | ObjectRef→TModernWarfareHitRollRule | 命中率四元组引用；**全填**，共享严重 | 2092/2092 → 107 个规则。T-34 AP/HE 共用 `#94387`，机枪 `#94136` |
| `Arme` | UInt32 | 弹种/穿甲编码：0 小口径、1 重机枪、3 HE、5–34 动能（穿甲=码−4）、35–64 HEAT（穿甲=码−34） | 1634/2092（78.1%）；3:969、54:56、6:43、1:37、20:26、7:26；T-34 AP 44→HEAT 10，HE 3，机枪 1；另 458 个未写（多小口径） |
| `PhysicalDamages` | Float32 | 单发物理/爆炸威力，非穿甲；最终伤害还过护甲表等 | 1996/2092；1.0:1036、3.0:182、4.0:136、0.5:111、2.0:90、5.0:76；范围 0.5–2,000,000。T-34 1.0/3.0/0.75 |
| `SuppressDamages` | Float32 | 单发压制伤害 | 1964/2092；40:256、150:162、121:154、50:112、55:84、144:71；T-34 100/98/90 |
| **`PorteeMaximale`** | Float32（原始单位） | 对地最大射程；**米 = 原值×7/520**（≈÷74.2857） | 1878/2092；169000=2275m(192)、156000=2100m(159)、143000=1925m(142)、39000=525m(107)、260000=3500m(102)。T-34 130000=1750m；对舰 `PorteeMaximaleBateaux` 1894、对直升机 `…TBA` 608、对固定翼 `…HA` 295 |
| `TempsEntreDeuxTirs` / `TempsEntreDeuxSalves` | Float32（秒） | 点射内间隔 / 两轮齐射间隔 | 2085 / 2034 填充；1.0:749、0.2:248、2.0:153 对 5.0:246、6.0:241、2.0:187、10.0:97；T-34 AP 1.0/10.0、机枪 0.8/2.0。周期≈(NbTir−1)×Tirs+Salves |
| `NbTirParSalves` | UInt32 | 每轮齐射发数；另有 `AffichageMunitionParSalve`（2034/2092，1–1200）和 `NbrProjectilesSimultanes`（**100%**，1:2002，1–19） | 2034/2092；1:708、6:190、4:187、2:183、10:176、8:152；T-34 AP 1、机枪 10 |
| `SupplyCost` | UInt32 | 补给成本/单价 | 1930/2092；20:291、15:150、6:109、8:95、25:83；范围 2–6500；T-34 15/15/20 |

> 其余 54 个字段速查：`DescriptorId`、`Name`、`TypeName`、`TypeArme`、`Level`、`NbrProjectilesSimultanes`、`FX_vitesse_de_depart`、`HitRollRule` 是 8 个 100% 填充字段（`DescriptorId` 新建必须重新生成，别复制；`Puissance` 2091/2092，是内部编码/不是伤害）。`Level` 1–5（1:419、2:391、3:1233、4:16、5:33）更像开火动画/音效档，不是强度。弹道：`ProjectileType` 753（5:360、1:228、4:105、3:43、2:17）、`TirIndirect` 362 全 True、`Guidance` 115（1:100、2:15）、`IsFireAndForget` 176、`TirReflexe` 2001 全 True。引用：`FireDescriptor` 568→`TUniteDescriptor`、`MissileDescriptor` 360→`TUniteDescriptor`、`SmokeDescriptor` 75→`TUniteDescriptor`、`InterfaceWeaponTexture` 1925→`TUIResourceTexture`。其它：`TempsDeVisee` 1712（0.2–35 秒）、`AngleDispersion` 2045（0.001–0.3）、`EfficaciteSelonPortee` 299、`AffecteParNombre` 315、`IsSubAmmunition` 31、`FireTriggeringProbability` 568（0.05–1.0）、`NoiseDissimulationMalus` 1925、`DispersionAtMin/MaxRange` 各 181、`PorteeMinimale*` 若干、`WeaponCursorType` 1915（1–7）、`AffichageMenu` 1924 全 True、`RadiusSplashPhysicalDamages` 2052、`RadiusSplashSuppressDamages` 2055、`RayonPinned` 2048。

**3) 调用关系。** 入边：`TMountedWeaponDescriptor.Ammunition` 4986 条 → 1794 个弹药；`TUniteAuSolDescriptor.DeathExplosionAmmo` 2202 条 → 11 个弹药；`TFireModuleDescriptor.AmmunitionForBurn` 10 条 → 6 个弹药。出边：`HitRollRule` 2092 → 107 个规则、`InterfaceWeaponTexture` 1925 → TUIResourceTexture、`FireDescriptor`/`MissileDescriptor`/`SmokeDescriptor` 共 1003 → `TUniteDescriptor`。298 个弹药没被任何挂载使用，其中 282 个完全没人引用，16 个仅被死亡爆炸/燃烧引用。T-34 的三份弹药是 `#87905`、`#87906`、`#81197`。

**4) 拼装提示。** 模板：T-34 主炮 AP `#87905`（手册别名 `tammunition_87905`，33 个属性）或机枪 `#81197`（34 个）——按直射炮/自动武器选，再按需改。**必须先克隆再改**：1794 个被挂载使用的弹药中 786 个被 ≥2 单位共用，最共享被 200 单位用；直接改原对象会连带改几十上百张卡。克隆后克隆挂载并重接 `Ammunition`。要设的关键是 `Arme`（枚举范围，44 不是“44 穿”）、`PhysicalDamages`、`SuppressDamages`、`PorteeMaximale` 与对应目标射程、`TempsEntreDeuxTirs/Salves`、`NbTirParSalves`、`SupplyCost`、`HitRollRule`（独立对象，要改命中就一并克隆并重接）。`Level` 只管表现、`Puissance` 别当伤害改；要改导弹才动 `ProjectileType`/`Guidance`/`MissileDescriptor`/`IsFireAndForget`；`AffichageMunitionParSalve` 和 `NbrProjectilesSimultanes` 影响卡面弹数与齐射显示，别只改 `NbTirParSalves`。新增弹药在选 untouched 的 282 个孤儿里找模板虽“不伤人”，但没有实机验证；用 T-34 克隆更稳。

**5) 待验证 / 实验。** E2：复制 T-34，克隆 `#87905`，`Arme 44→20`，看卡面穿甲 10→16、弹体不改。E3：克隆 `#87905`，`PorteeMaximale 130000→260000`（同时改 `PorteeMaximaleBateaux`），看卡面 1750→3500m；E15：`TempsEntreDeuxSalves 10→2`（`NbTirParSalves=1` 时）看射速与两轮间隔。

## TModernWarfareHitRollRule

**1) 作用与置信度：确定。** 四个 Float32 的命中/暴击概率规则对象；无子对象引用，只被 `TAmmunition.HitRollRule` 引用。107 个规则被 2092 个弹药共享——它是全武器链共享最严重的对象。

**2) 关键属性**（4 个声明，全表）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `HitProbability` | Float32 | 基础/静止命中率（×100=卡面 %） | 106/107；0.05–1.0；0.6:13、0.5:11、0.45:11、0.55:10、0.4:9、0.65:8、0.7:8；T-34 #94387 = 0.40。唯一缺省是 `#34433` |
| `HitProbabilityWhileMoving` | Float32 | 移动命中率，独立判定、不是基础命中率乘数 | 101/107；0.05–1.0；0.05:14、0.1:12、0.2:10、0.15:9、0.35:8；T-34 = 0.05。缺省 6 个：`#34433,#94645,#95120,#95508,#95700,#97906`；另有 2 个 >HitProbability：`#98702` .75→.85、`#98792` .40→.50 |
| `MinimalHitProbability` | Float32 | 最低命中率 | 107/107，全部 0.05 |
| `MinimalCritProbability` | Float32 | 最低暴击率 | 107/107；0.01:106、0.05:1；T-34 = 0.01 |

> 分布：与 `HitProbability` 比，WhileMoving < 基础 81 个、= 18 个、> 2 个。NDF_WEAPONS §9 记“若 WhileMoving > 基础命中率，游戏按 0 计算”，但未实机复测（E13 可测）。`#34433` 同时缺两个主概率，只留最小命中/暴击；它被 266 个弹药、171 个单位使用，使用者几乎全是身管火炮/火箭炮（Dana、2S19、BM-21 等）——缺省很可能是“间接射击不掷直接命中”的合理表达，**未验证**。

**3) 调用关系。** 入边只有 `TAmmunition.HitRollRule`：2092 条、2092 个源、107 个目标；无出边。共享最高的 `#34433` 266 个弹药/171 个单位；T-34 的 `#94387` 66 个弹药/121 个单位；`#112824` 46 个弹药但没有任何单位在挂载链上使用（多为未被挂载的弹药）。每个规则至少被 1 个弹药引用；14 个规则只被 1 个弹药用，其余 93 个共享。

**4) 拼装提示。** 直射武器模板用 T-34 的 `#94387`（0.40/0.05/0.05/0.01）；高射速小口径参考 `#94136`（0.10/0.05/0.05/0.01）；纯间接/曲射参考 `#34433`（无两主概率，只有 0.05/0.01）。**改命中率前必须克隆规则并只重接自己的克隆弹药**，否则 66 个弹药 121 个单位一起变。若只是改弹药伤害/射程而不改命中，可继续共享原规则（最省，也保持原版行为）。保持 `WhileMoving <= HitProbability`；不要给间接火炮规则硬填基础命中（除非实验）。所有字段名就叫 `HitProbability` 等，没有别的子对象；同一弹药的 AP/HE 可能共用同一规则（T-34 就是），克隆时要分别指向新规则才能拆开。

**5) 待验证 / 实验。** E4：复制 T-34，克隆 `#94387`，`HitProbability 0.40→0.80` 再接到 AP、HE 两个克隆弹药上，看两行准确度是否一起 80%、机枪是否仍 10%。E13：复制 `Unit_Redut_SSM`，克隆 `#98702`，`HitProbabilityWhileMoving .85→.75`，对比卡面与实战移动命中是否从“异常/0”回到可用。

## TMissileCarriageModuleDescriptor

**1) 作用与置信度：确定（结构/外观职责；未做运行期对照）。** 模型可见导弹/挂架的模块级入口：只包含控制器名与 `Connoisseur` 指针，不参与武器数值与弹药消耗。489 个实例，全部是一个单位的唯一模块；其存在与 `WeaponManager` 并行（不是替换）。它对应模型上“看得见的导弹”，而真正发射后的导弹飞行/制导在 `TAmmunition.MissileDescriptor`（360 个弹药指向 TUniteDescriptor）。

**2) 关键属性**（本类只声明 2 个；下表既列出本类，也列出下一跳 `TMissileCarriageConnoisseur`，后者是另一类，不是本类属性）

| 属性（所属类） | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`ControllerName`**（本类） | TableString | 固定控制器名 | 489/489 = `MissileCarriageController` |
| **`Connoisseur`**（本类） | ObjectRef→TMissileCarriageConnoisseur | 挂载细节对象；489 个模块 1:1 | 489/489，489 个目标全不同 |
| **`WeaponInfos`**（Connoisseur） | List\<ObjectRef\>→TMissileCarriageWeaponInfo | 视觉导弹组列表；总 711 条 | `1:284, 2:194, 3:7, 4:3, 6:1` |
| **`MeshDescriptor`** / **`PylonSet`**（Connoisseur） | ObjectRef | 宿主网格 / 挂架集合；挂架集合只有 7 个不同值（共享） | MeshDescriptor→TResourceMultiMaterialMesh 489/489（489 不同）；PylonSet→TMultiPylonSet 489/489（7 个对象） |

> `TMissileCarriageConnoisseur` 仅这 3 个字段，全部 100% 填充。全库还有 `TMissileCarriageSubDepictionGenerator` 382 个、`TMissileCarriageSubDepictionMissileInfo` 1824 个、`TDepictionMissileSelector` 55 个：它们按 `WeaponIndex`/`MissileIndex` 决定每一枚可见弹体；不在本类定义里，但新增可见导弹时要一起检查。

**3) 调用关系。** 入边只有 `TModuleSelector.Default`：489 条、489 个 selector、489 个模块；selector 全部位于单位 `Modules["MissileCarriage"]` 表项（489 个不同单位，全部同时有 WeaponManager）。出边只有 `Connoisseur` 489 条 → 489 个不同的 Connoisseur。单位分布（`Factory`）：固定翼 261、支援 69、直升机 64、海军 45、车辆 30、侦察 19、坦克 1——不只是飞机。T-34 没有此模块。

**4) 拼装提示。** 模板按模型选：A-10 的 module `#45204` / selector `#32307` / connoisseur `#56845` / WeaponInfo `#77150`；直升机可用 AH-64 Apache 的 module `#43855` / connoisseur `#55743`；地面导弹车可用 2K12 Kub 的 module `#34447` / connoisseur `#47367`。**必须保留 `TModuleSelector` 包装**（489/489 都是 selector；当年 J-20 旧脚本直接塞描述符导致结构不一致，见 `archive/research/rd_mod-src/.../j20/README.md` 与 2026-12-08 日志）。selector 的 `Selection` 引用共享 filter `#34410`/condition `#47305`（OR ParamId 11∈{1,2}），**不要改共享条件**；用克隆 selector 改 `Default→新模块`。克隆模块后同步克隆 `Connoisseur`、`WeaponInfos` 及其条目；`MeshDescriptor` 必须对应新宿主模型，`PylonSet` 有 7 个共享对象，动之前克隆。挂架集/生成器（382 个 generator）与实际挂载组不一致时会报 `carriage generation failures ... need station groups`（J-20 记录）。最后：它不会替代 WeaponManager；要“能打”仍要完整武器链，要“看得见导弹”才需要这条链。

**5) 待验证 / 实验。** E11：复制 `Unit_A10_Thunderbolt_II`，克隆整条 MissileCarriage 链后删除/停用 selector（或置空 Default），看机翼/挂架上的可见导弹是否消失，而 WeaponManager 的机炮与 Maverick 是否仍能开火。

## TMissileCarriageWeaponInfo

**1) 作用与置信度：推测。** 一条“可见导弹组”：用 `WeaponIndex` 指向同单位某座炮塔（Tag），`Count` 说该组有几枚可见弹体；没有对象引用出边，也不在 WeaponManager 的弹药链上。字段枚举 `MissileType`/`MountingType` 的确切语义未在文档/笔记中找到，故整体标“推测”，但 `WeaponIndex`=?炮塔 的对应关系是 711/711 实测。

**2) 关键属性**（4 个声明，全表）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`WeaponIndex`** | UInt32 | 外观武器组索引：**对齐同单位炮塔的 `TagIndex`（`tourelleN` 的 N）**，711/711 都能在该单位炮塔的 TagIndex 集合里找到；不是 0 基列表下标 | 711/711；1–7；2:336、3:228、1:128、4:11、5:5、6:2、7:1。A-10 W2=炮塔 2；AH-64 W2/W3=炮塔 2/3 |
| **`MissileType`** | Int32 | 枚举 1/2；“导弹类型”具体含义**未确认**（可能是外观生成器分支，非弹种） | 711/711；1:332、2:379。与 MountingType 有关：174 个写了 MountingType 的都是 MissileType=2 |
| **`Count`** | UInt32 | 该视觉槽可见导弹/弹体枚数（编辑器按“槽 N = X 发”展示）；推测只驱动模型显示，不改备弹/齐射 | 711/711；1–128；4:224、2:220、8:53、6:45、3:27、12:27、16:15、64:14、32:10、128:4。A-10 W2(T2)=6；AH-64 W2=38、W3=8 |
| `MountingType` | Int32 | 仅 174/711（24.5%）写出；1:81、2:93，只出现在 MissileType=2 的条目。schema_reference 的“2=内置”没有独立证据，**未验证** | 1 的例子：AH-64 的 W2、多数直升机火箭组；2 的例子：A-6 Intruder、F-111、F-104 等固定翼。T-34 无本类 |

**3) 调用关系。** 入边只有 `TMissileCarriageConnoisseur.WeaponInfos`：711 条、489 个源（conn）、711 个不同目标 → 每个 WeaponInfo 恰好被一个 conn 引用。出边：无。每个 conn 有 1–6 条（见上节分布）。示例：A-10 的 conn `#56845` → `#77150`（W2、T2、Count 6）；AH-64 conn `#55743` → `#74775`（W2、T2、Count 38）与 `#74776`（W3、T2、Count 8）。T-34 没有。

**4) 拼装提示。** 模板从**同一宿主**已有的 info 克隆：A-10 用 `#77150`，AH-64 用 `#74775`/`#74776`；不要从零造。克隆后：① `WeaponIndex` 必须改为该宿主某座炮塔的 **TagIndex**（A-10 的 Maverick 组=2；T-34 的 tourelle1/2 若有机载 info 就填 1/2）；填 0 或列表下标是常见坑；② `MissileType` 只有 1/2，偏离原值前先做实验；③ `Count` 按该组可见弹体数（且必须与 PylonSet/生成器的挂点数量、SubDepictionMissileInfo 匹配，否则挂载生成失败/缺弹体）；④ `MountingType` 只对 MissileType=2 的条目偶尔写出，若不明确就沿用模板或省略（省略 537/711）；⑤ 克隆 conn 后把 `WeaponInfos` 指向克隆的 info，并确保 `TMissileCarriageSubDepictionGenerator` / `PylonSet` 的组索引同步。原版 711 条 info 全部 1:1，不共享；但 `PylonSet` 共享，改动要克隆。

**5) 待验证 / 实验。** E9：复制 A-10，克隆 info `#77150`，`Count 6→2`，看挂架可见 Maverick 是否只显示 2 枚、卡面/实际发射是否仍 6 发（以此判定只是视觉）。E10：同单位克隆 info，`WeaponIndex 2→1`，看导弹模型是否不再挂到 Maverick 炮塔（可能消失/错位或生成失败），验证 `TagIndex` 语义。

## 实验候选清单

> 所有实验都在**复制品**上做；`clone-module`/深克隆按“弹药→挂载→炮塔→管理器”或整单位复制。结论只把“数据能预期的现象”与“需要实机确认的”分开；“预期”不等于已实测。

| 优先级 | 类 / 字段 | 改法（复制 T-34 或指定单位后） | 预期观察 |
|---|---|---|---|
| **P0 · E1** | `TWeaponManagerModuleDescriptor.Salves[0]` | 复制 `Unit_T34_85M`；克隆管理器 `#41579`，`Salves[0]` 38→4，接回 selector | 主炮 AP/HE 两行都显示 4（同池）；主炮最多打 4 发；验证池不是按弹种分 |
| **P0 · E2** | `TAmmunition.Arme` | 复制 T-34；克隆主炮穿甲弹 `#87905`，`Arme` 44→20，接回 `#70663` | 卡面穿甲 10→16；`PhysicalDamages` 不变；不同装甲下的伤害改变 |
| **P0 · E3** | `TAmmunition.PorteeMaximale` | 克隆 `#87905`，`PorteeMaximale` 130000→260000（`PorteeMaximaleBateaux` 同改） | 卡面对地射程 1750→3500m；实际可开火的最大距离变大 |
| **P0 · E4** | `TModernWarfareHitRollRule.HitProbability` | 克隆 T-34 的 `#94387`，0.40→0.80；让 AP/HE 克隆弹药都指向它 | AP、HE 两行准确度一起 80%，机枪仍 10%；直接改原规则会波及 66 个弹药 |
| **P0 · E5** | `TTurretTwoAxisDescriptor.AngleRotationMax` | 克隆主炮塔 `#53659`，6.283185→0.523599（30°总弧） | 主炮只能在约 ±15° 内转火；超出由车体转向补位；若像 ±30° 则说明是半角语义，需改文档 |
| **P1 · E6** | `TTurretTwoAxisDescriptor.VitesseRotation` | 克隆 `#53659`，0.523599→2.617994（30→150°/s） | 炮塔转速肉眼变快（约 5 倍）；卡面数值不变 |
| **P1 · E7** | `TMountedWeaponDescriptor.TirEnMouvement` | 克隆主炮挂载 `#70663`，补 `TirEnMouvement=True`，重接克隆弹药/炮塔 | 主炮获得行进间射击；卡面出现对应标签；移动命中按 `#94387` 的 0.05 生效。若仍不可，查单位/弹种门槛 |
| **P1 · E8** | `TMountedWeaponDescriptor.EffectTag` | 克隆 `#70663`，`weapon_effet_tag1`→`weapon_effet_tagX` | 弹药/数值/弹道不变；主炮开火动画或炮口 FX 消失/错位（新 tag 不在外观 Actions） |
| **P1 · E9** | `TMissileCarriageWeaponInfo.Count` | 复制 `Unit_A10_Thunderbolt_II`；克隆整条 MC 链，info `#77150` 的 `Count` 6→2 | 可见 Maverick 模型 6→2；武器卡、`Salves`、实际可发射数不变（若变了则 Count 也进玩法） |
| **P1 · E10** | `TMissileCarriageWeaponInfo.WeaponIndex` | 复制 A-10；克隆 `#77150`，`WeaponIndex` 2→1 | 导弹外观不再挂到炮塔 2（tourelle2），可能挂到炮塔 1/消失/生成失败；说明它对齐 `TagIndex` 而不是列表下标 |
| **P1 · E11** | `TMissileCarriageModuleDescriptor`（挂接） | 复制 A-10；克隆 selector+module+connoisseur 后删除/停用原 `MissileCarriage` selector（或 Default 置空） | 可见导弹/挂架弹体消失；WeaponManager 的机炮和 Maverick 仍能开火。若开火也失效，说明有隐藏联动 |
| **P2 · E12** | `TTurretUnitDescriptor.OwnerTurnHisChassisVerticallyToAttack` | 复制 A-10；克隆炮塔 `#56839`，True→未写/False | 瞄准超出俯仰限位（−5…+8°）目标时，看车体是否不再自动上仰补角度 |
| **P2 · E13** | `TModernWarfareHitRollRule.HitProbabilityWhileMoving` | 复制 `Unit_Redut_SSM`；克隆其规则 `#98702`，.85→.75（与 HitProbability 相同） | 对比卡面与实战移动命中：若 .85 时异常/按 0、.75 时正常，则支持“移动命中>基础按0”的文档说法 |
| **P2 · E14** | `TTurretInfanterieDescriptor.MountedWeaponDescriptorList` | 复制 `Unit_CHI_85_Riflemen`；克隆炮塔 `#48543`，列表从 2 项减到 1 项（保留 `#61444`） | 对应武器栏或开火能力消失；验证步兵炮塔只是武器组容器（NbFX 仍=1） |
| **P2 · E15** | `TAmmunition.TempsEntreDeuxSalves` | 克隆 T-34 AP `#87905`，`TempsEntreDeuxSalves` 10→2（`TempsEntreDeuxTirs` 不动，`NbTirParSalves=1`） | 按社区公式卡面射速 6→30 r/m，两轮实际等待 10→2s；单独改 `TempsEntreDeuxTirs` 对这把 N=1 的炮无效 |
| **P2 · E16** | `TWeaponManagerModuleDescriptor.SalvoIsMainSalvo` + `HasMainSalvo` | 复制 `Unit_Chamsuri`（4 位 `[T,T,F,F]`）；克隆管理器后全改 False 并删 `HasMainSalvo` | 记录军械库/炮术 UI 中“主齐射”标记是否变化；若无变化，两字段更像航空/舰船遗留展示位 |

## 口径校正与不确定项

- **`AngleRotationMax` 单位是弧度，且是总射界**：`schema_reference.json` 的“水平旋转范围（度）”是误标；实测最大 6.283185=2π，工具包给出 `abs(1.1*wrappedBearingFromBase) < AngleRotationMax/2`。如果 E5 实测不是 ±15°，应改本表的“总弧”解释。
- **`Salves` 的索引不是炮塔序号**：`NDF_WEAPONS.md` 旧说法“按炮塔索引”只在 T-34 这种炮塔顺序恰为 0/1 的单位成立；A-10 第 2 炮塔写 2、AH-64 第 3 炮塔缺省 0，实际是 `SalvoStockIndex`（缺省=0）选库存组。缺省=0 的结论来自 2976/2976 个案实测，但“引擎默认 0”没有源码级证据。
- **未定/待验证**：`HasMainSalvo` 与 4 位 `SalvoIsMainSalvo` 的真实 UI/逻辑用途；`TAmmunition.Level` 只是开火动画/音效档位的说法（来自前文文档，未本轮复测）；`TModernWarfareHitRollRule` 缺字段/WhileMoving>HitProbability 的运行时回退；`MissileType` 1/2、`MountingType` 1/2（“2=内置”仅 schema 注释）；`TMissileCarriage` 链“只影响可见弹体”来自结构、工具包文档和 J-20 记录，尚未在本轮做进游戏对照。
- **未核到实机证据**：`PorteeMaximale`×7/520 的换算、`Arme` 编码表来自社区文档/NDF_WEAPONS 的既有标定与部分卡面核对；本文件把它作为“当前口径”，E2/E3/E15 就是复核入口。不可见的 282 个孤儿弹药未逐个确认是否遗留/编辑器模板。
