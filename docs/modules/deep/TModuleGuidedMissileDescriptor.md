# TModuleGuidedMissileDescriptor · 模块制导导弹描述符（深度档案）

> 状态 **needs_test**　·　置信度 **确定**（结构 / 计数 / 引用 / 字段值 / 共享 / 360 对账 = `everything.ndfbin` 回库重算；制导语义来自 rd_mod / Toolkit 静态资料，运行时行为、失配与越界值未实测）。
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；375 类 / 126,019 对象 / 2,641 个 `TUniteDescriptor`），2026-12-22 本次全库重算。
> 机器可读版：[TModuleGuidedMissileDescriptor.json](../../../data/modules/deep/TModuleGuidedMissileDescriptor.json) · 作者 deep-moduleguided · 2026-12-22
> 未启动游戏、未改 NDF；§8 全部是 **not_run** 实验规格。

## 1. 一句话 & 数据速览

**导弹弹体 `TUniteDescriptor.Modules['GuidedMissile']` 的直挂模块：全库仅 3 个共享实例（Guidance 0/1/2 → 277/68/15 弹），为在途导弹选择普通 / 雷达 / 反辐射制导通道，并用 4 个 TableString 给出控制器名与同实体 `MouvementHandler` / `ApparenceModel` / `Position` 槽名；本身不含飞控数值、弹药伤害，也没有 ObjectReference。**

| 项 | 实测值（`everything.ndfbin` 回算） |
|---|---|
| 类 | `TModuleGuidedMissileDescriptor`，class_id **226**；声明 **5** 个属性 |
| 实例 | **3** 个：`#102868`、`#102891`、`#106253`；无 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId`，全部 `top=False` |
| 填充 | **14/15 = 93.3%**：4 个字符串 3/3，`Guidance` **2/3**（#102891 省略） |
| 属性 | `ControllerName`、`Mouvement`、`Apparence`、`Position`（均 TableString）；`Guidance`（Int32）；**0 个 ObjectReference 字段** |
| 出引用 | **0**（无 ObjectReference 出边） |
| 直接入边 | `TUniteDescriptor.Modules[6]{GuidedMissile}` → 本类 **360 条直挂** / 360 个不同 `Missile_*` 弹体；无 selector、无其它类 |
| selector | 全库 **10,918** 个 `TModuleSelector` 中 **0** 个 `ControllerName='GuidedMissileController'`；该串只在 3 个本类对象的 ControllerName 出现 |
| 覆盖 | 360 个 `Missile_*` 弹体全部有该槽；= 360 个 `TAmmunition.MissileDescriptor` 的 1:1 目标；360/360 `ProjectileType=5` |
| Guidance 分布 | 0/1/2 = **277 / 68 / 15** 弹；与 `TAmmunition.Guidance` **360/360** 一致（缺省按 0） |
| 共享 | **3/3 全部共享**：#102891 277 弹、#102868 68 弹、#106253 15 弹；没有单例 |
| 反舰（32 个带 Damage 的弹体） | Guidance 0: **23**、1: **9**、2: **0** —— 与“可被拦截”构造独立 |
| T-34 | **不在链上**（T-34 的 25 条 Modules 没有 GuidedMissile；360 个本类使用者全是 `TUniteDescriptor` 的 `Missile_*`） |
| 全包 | 2,664 个 ndfbin 里只有 `pc\ndf\patchable\gfx\everything.ndfbin` 声明本类（恰 3 实例） |

**最该记住的 7 条：**

1. **直挂，没有 selector**：360/360 的 `TUniteDescriptor.Modules['GuidedMissile']` 是直接 ObjectReference（索引恒 6），没有 `TModuleSelector`。`unit_model.import_unit` 会标 `direct:true`、controller `GuidedMissileController`、key `GuidedMissile`。不要把陆/海/空模块的 selector 三跳抄来。
2. **3 个配置只差 `Guidance`**：`#102891`（无 Guidance→0；277 弹）、`#102868`（1；68 弹）、`#106253`（2；15 弹）。`Guidance` 0 是**普通通道，不是“没有制导”**；1=雷达、2=反辐射（rd_mod 静态 EXE 调查；Toolkit 同义）。原版只有 0/1/2，没有按 TV/IR/laser 再分对象。
3. **与弹药侧 360/360 对账**：360 个导弹弹药 `TAmmunition.Guidance`：缺省 277、1=68、2=15；与弹体模块的 Guidance 一一相等，失配 0。两处是不同属性（1229 vs 1378），都要读；改一处也要改另一处。
4. **4 个字符串是槽名，不是引用**：`GuidedMissileController` / `MouvementHandler` / `ApparenceModel` / `Position` 分别是控制器名与同实体模块槽键；360/360 弹体都有 `MouvementHandler` / `ApparenceModel` / `Position` 槽（目标类分别为 `TMouvementHandler_GuidedMissileDescriptor` / `TApparenceModelModuleDescriptor` / `TPositionModuleDescriptor`）。改这几个字符串不会换模块。
5. **3 个原件全部共享**：改任何 Guidance 前必须 clone 模块并只把目标弹体的 Modules 槽指向 clone，否则波及 277/68/15 枚导弹（及其弹药/挂载）。弹药侧也有共享：360 个导弹弹药中 346 个被挂载，158 个被多个挂载引用（最多 #91462 40 个）。
6. **这里没有飞控，也没有伤害**：`Maxspeed` / `MaxAcceleration` / `AutoGyr` / 失控扰动 / 3 个 FX token 在 `TMouvementHandler_GuidedMissileDescriptor`；射程、命中、伤害、装填在 `TAmmunition`。本类只负责控制器/槽名/制导通道。
7. **无身份字段**：3 个对象无 `DescriptorId` / `ClassNameForDebug` / `_ShortDatabaseName`，且 `top=False`；按 id 访问。本机 EXE 仅在类名字符串块旁出现 `ArmingDistance`（0x15c7b54），但 NDF 没有这个属性/字符串/实例（详见 §9）。

## 2. 它做什么：链、边界与引擎线索

```text
Unit_2K12_Kub #18634  (TUniteAuSolDescriptor)
 └ Modules['WeaponManager'] → TModuleSelector #20891 → TWeaponManagerModuleDescriptor #34440
    └ turret #47364 → TMountedWeaponDescriptor #59047
       └ Ammunition → TAmmunition #81222  (Guidance=1, ProjectileType=5, MissileTimeBetweenCorrections=10.0)
          └ MissileDescriptor → TUniteDescriptor #94153  Missile_SAM_9M336_salvex3
             ├ Modules['GuidedMissile'] → TModuleGuidedMissileDescriptor #102868  (Guidance=1)
             │      Mouvement='MouvementHandler' / Apparence='ApparenceModel' / Position='Position'  ← 槽名字符串
             ├ Modules['MouvementHandler'] → TMouvementHandler_GuidedMissileDescriptor #102869
             ├ Modules['Position'] → TPositionModuleDescriptor #102866
             ├ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #102867
             └ Modules['TypeUnit'] #102864 · ['Flags'] #102865 · ['LinkTeam'] #20864 · ['Experience'] → selector #21274
```

- **是什么**：导弹弹体模块 `GuidedMissile` 的描述符，对应 native 类 `TModuleGuidedMissileInstance`（RTTI `01EF51DC`；rd_mod 给 vtable `019B9E40`）。它在 `TUniteDescriptor.Modules['GuidedMissile']` 直挂，360 个 `Missile_*` 弹体全部有；全库只有 3 个对象，除 `Guidance` 外完全同值。它不负责弹道速度、转向、伤害、装填，也没有自己的目标/发射算法参数。
- **字段怎么用**：`ControllerName` 标识模块控制器；`Mouvement` / `Apparence` / `Position` 是与同实体 Modules 键同名的字符串，推测供模块按名寻址移动/外观/位置槽（与 `TModuleFxLauncherDescriptor.Position/Apparence` 同型；后者在 NDF 旁证中也是槽名字符串，未实测）。`Guidance` 是制导通道：**0=普通、1=雷达、2=反辐射**。
- **与弹药成对**：导弹弹体 360 个被 360 个 `TAmmunition.MissileDescriptor` **1:1** 指向；这 360 个弹药全部 `ProjectileType=5`。所有 360 组弹药/弹体模块的 Guidance 一致（0 缺省=277、1=68、2=15）。
- **rd_mod 的静态 EXE 线索（其 EXE SHA 是 5eaa…，不是本机 fe70…）**：`weapon_target_probe.py` 的 instruction check 显示 `TAmmunition.Guidance` 在 +0x108（`0xc2fe1d`）；`0xcef6ef` 的 `83 7e 20 02` 被注释为 "Guided missile instance anti-radar mode2 branch"，在途刷新还调用 radar-emitter predicate；目标资格分支比较弹药 Guidance==2 并要求目标拥有已启用 Guidance==1 的武器；工具会收集每个弹体 `GuidedMissile.Guidance` 并在与弹药不等时抛错（本库 mismatch=0）。这是 Guidance 语义的强证据，但不是本机 EXE 的函数级复核。
- **边界**：`Guidance` 与 `IsFireAndForget` 独立（176 个 F&F 按本组分为 133/28/15）；`Guidance=1` 也用于 32 个非导弹弹药（如 #81233 的通古斯卡 2A38M 炮弹）；反舰弹可拦截构造由 Flags 57/109、`Position.InGeoDb`、`Damage` 决定，与 Guidance 无关（32 个反舰：23×0、9×1、0×2）。`TMissileCarriageModuleDescriptor` 是发射单位的可见导弹/挂架外观链（489 个，全经 selector），与本类无关。
- **T-34**：不在链上。T-34-85M 的 25 条 Modules 没有 `GuidedMissile`；360 条本类边全在 `TUniteDescriptor` 的 `Missile_*` 弹体上，不在 `TUniteAuSolDescriptor` 上。
- **native 字符串（本机 fe70… exe，只读）**：`TModuleGuidedMissileDescriptor` 在 `0x15c7b34`，紧邻 `ArmingDistance`（0x15c7b54）和 `Mouvement`（0x15c7b64）；RTTI 在 `0x1af45a8` / `0x1af45e0`（Descriptor / Instance）；`GuidedMissileController` 在 `0x15a5a68` 仅一次。`re_rtti.txt` L8801–8804 给 01EF51A4 / 01EF51DC / GuidedMissileModuleData。**没有做本机函数级反汇编**，不能由此断言运行时公式。

## 3. 全部 5 个声明属性

> 类型与 id 来自类声明（class_id 226）；填充为 3 实例回算。4 个字符串在 3/3 上恒等；Guidance 在 #102891 缺省（按稀疏默认 0）。完整改法/坑见 JSON `key_fields`。

| # | 属性 | 类型 | 属性 id | 填充 | 含义 / 典型值 | 改法 / 坑 |
|---:|---|---|---:|---:|---|---|
| 1 | **`ControllerName`** | TableString | 1374 | 3/3 | 控制器分派键；恒 `'GuidedMissileController'`（串表 27851，全对象仅这 3 处出现）。不是槽键 `GuidedMissile`，也不是类名。 | 保持；扁平 project 的 link 用 controller 名。全库 0 个 selector 写它；改它可能让控制器无法实例化（TG-T7，未测）。 |
| 2 | **`Mouvement`** | TableString | 1375 | 3/3 | 同实体模块槽名，恒 `'MouvementHandler'`（串表 5944）。360/360 弹体的 Modules 键都有它，目标类为 `TMouvementHandler_GuidedMissileDescriptor`（360）。**不是引用**，也不含飞控数值。 | 保持。要换移动表现改弹体 `Modules['MouvementHandler']`（先 clone handler），不改本串。改槽键名需同步本串（TG-T4）。 |
| 3 | **`Apparence`** | TableString | 1376 | 3/3 | 同实体模块槽名，恒 `'ApparenceModel'`（串表 5940）。360/360 弹体有该槽，目标类 `TApparenceModelModuleDescriptor`。**不是引用**。 | 保持；换外观改 `Modules['ApparenceModel']` 引用链。 |
| 4 | **`Position`** | TableString | 1377 | 3/3 | 同实体模块槽名，恒 `'Position'`（串表 5934）。360/360 弹体有该槽，目标类 `TPositionModuleDescriptor`。**不是引用**。 | 保持；换位置模块改 `Modules['Position']` 引用。 |
| 5 | **`Guidance`** | Int32 | 1378 | **2/3** | 制导通道：缺省 0=普通通道（**不是无制导**）、1=雷达、2=反辐射。#102891 缺省→0（277 弹）；#102868=1（68 弹）；#106253=2（15 弹）。与 `TAmmunition.Guidance` 360/360 一致。 | 只改 clone；改完把该弹的 `TAmmunition.Guidance` 同步（若弹药共享，先 clone 弹药/挂载）。原版仅 0/1/2，rd_mod 说代码只比较 1/2，填 3/4 不会产生新制导。Guidance=2 还需目标有雷达且未关机 + 平台反辐射探测（TG-T2）。 |

**声明顺序**（`n.properties`）：`ControllerName, Mouvement, Apparence, Position, Guidance`。填充总和 **14/15**；没有 ObjectReference，也没有 `DescriptorId` / `ClassNameForDebug`。

## 4. 实例、共享与 360 对账

### 4.1 三个实例

| 实例 | `Guidance` | 弹体数 | 弹药数 | 反舰 | 代表弹体（全部名单在 JSON） |
|---:|---:|---:|---:|---:|---|
| `#102891` | 无字段 → 0 | **277** | 277 | 23 | `Missile_BGM71D_TOW2_Bradley`、`Missile_SAM_FIM92_Stinger`、`Missile_9M113_Konkurs_BMP2`、`Missile_SAM_9M311M_Tunguska`、`Missile_MILAN`、`Missile_HOT_1_AMX10`、`Missile_AGM119_Penguin`、`Missile_Kh35_Sol` |
| `#102868` | 1 | **68** | 68 | 9 | `Missile_SAM_9M336_salvex3`、`Missile_AIM120A_AMRAAM`、`Missile_RGM84_Harpoon`、`Missile_Patriot_salvex4`、`Missile_SAM_HQ61_salvex2`、`Missile_SAM_RAPIER_FSA`、`Missile_SAM_SM2_MR_block_II_VLS`、`Missile_R77_Vympel` |
| `#106253` | 2 | **15** | 15 | 0 | `Missile_AGM88_HARM`、`Missile_AGM45_Shrike`、`Missile_ALARM`、`Missile_Kh31P`、`Missile_Kh58_X58`、`Missile_Kh28_X28`、`Missile_AGM78_Standard`、`Missile_AGM122` |

- **3/3 全部共享**，没有单例、没有未被引用的实例。单位数 277 / 68 / 15；中位 68、均值 120；任何原件改动都会全组生效。
- 4 个字符串属性在 3 个实例上完全同值；**`Guidance` 是 3 个实例唯一不同处**（缺省 / 1 / 2）。
- **15 个反辐射（#106253）** 全部名单：`Missile_AGM122`、`Missile_Kh25ML`、`Missile_AGM45_Shrike`、`Missile_BARB`、`Missile_AGM78_Standard`、`Missile_AGM88_HARM`、`Missile_AGM45_Shrike_salvex2`、`Missile_Yingji91`、`Missile_AS37R_Martel`、`Missile_Kh31P`、`Missile_ALARM`、`Missile_Kh25MP`、`Missile_Kh58_X58`、`Missile_Kh28_X28`、`Missile_AGM88_HARM_salvex2`。

### 4.2 引用形态与槽名

- **入边**：全库 126,019 个对象扫描，到 `#102868/#102891/#106253` 的 ObjectReference 入边共 **360** 条，源是 **360** 个不同 `TUniteDescriptor`，路径全为 `Modules[6]{GuidedMissile}`；无其它来源类、无重复入边。
- **出边**：0（本类无 ObjectReference 字段）。`Mouvement`/`Apparence`/`Position` 虽与槽名同名，但不是出边。
- **仅 TUniteDescriptor**：360/360 弹体的 Modules 里 `GuidedMissile` 在第 **6** 个下标（第 7 项）；328 个 8 槽弹体 + 32 个 9 槽反舰弹体（多 `Damage`）。360/360 槽值直接是 `TModuleGuidedMissileDescriptor`，**0 个 TModuleSelector 包**。
- **与弹药集合等价**：360 个 `Missile_*`（全部 `TUniteDescriptor`）恰等于 360 个 `TAmmunition.MissileDescriptor` 的去重目标（1:1，无重复/无漏）；`ProjectileType=5` 360/360。360/360 的 TUniteDescriptor 名都以 `Missile_` 开头。
- **槽名对账**（表内 `units_with_slot` 均 360/360）：

| 字段（值） | 命中的 Modules 键 | 目标类（360 个全为） |
|---|---|---|
| `Mouvement`='MouvementHandler' | `MouvementHandler` | `TMouvementHandler_GuidedMissileDescriptor` |
| `Apparence`='ApparenceModel' | `ApparenceModel` | `TApparenceModelModuleDescriptor` |
| `Position`='Position' | `Position` | `TPositionModuleDescriptor` |

- **selector 负链**：10,918 个 `TModuleSelector` 中 **0** 个 ControllerName 为 `GuidedMissileController`，0 个 Default/Selection 指向本类；`GuidedMissileController` 串只在 3 个本类字段出现。
- **全包扫描**：`data/orig/_ndfL_131544.orig` 的 2,664 个 ndfbin 全可解析（0 失败；合计 297,026 对象）；只有 `pc\ndf\patchable\gfx\everything.ndfbin` 声明 `TModuleGuidedMissileDescriptor`，且只有 3 个实例。

### 4.3 `Guidance` 与 `TAmmunition` 的 360 对账

| 模块 Guidance | 模块 id | 弹体数 | 对应弹药 Guidance | 弹药数 | 失配 |
|---:|---:|---:|---|---:|---:|
| 0（缺省） | 102891 | 277 | 缺省（=0 普通） | 277 | 0 |
| 1 | 102868 | 68 | 1 | 68 | 0 |
| 2 | 106253 | 15 | 2 | 15 | 0 |

- 360 个导弹弹药：`Guidance` 缺省 277、1=68、2=15；全部 `ProjectileType=5`。
- 全库 2,092 个 `TAmmunition`：`Guidance` 缺省 **1,977**、**1=100**、**2=15**；100 个 1 里有 **32 个不是导弹**（无 `MissileDescriptor`，如 `#81233` 通古斯卡 2A38M 炮弹）；15 个 2 全是导弹。
- `IsFireAndForget=True` 共 **176** 个（全是导弹），按本组 Guidance 分为 0:133 / 1:28 / 2:15；与 Guidance 独立。
- 32 个反舰弹：Guidance 0:23、1:9、2:0（如 `Missile_RGM84_Harpoon #100026`=1；`Missile_AGM119_Penguin #102787`=0）；**可拦截构造不看 Guidance**。
- 弹药共享：360 个导弹弹药中 **346** 个被 **871** 个 `TMountedWeaponDescriptor` 引用；14 个无挂载、188 个单挂载、158 个多挂载（最多 `#91462` 40 个挂载）。要改单发弹药侧 Guidance，先 clone 弹药和挂载。
- 同名属性不同 id：`TAmmunition.Guidance` = **1229**；本类 `Guidance` = **1378**。

### 4.4 扁平模型静态验证（只读、只在内存）

- `unit_model.import_unit(Model(), 'Missile_SAM_9M336_salvex3')` → `TUniteDescriptor` 8 槽；`GuidedMissile` link：`direct: true`、`controller: 'GuidedMissileController'`、`key: 'GuidedMissile'`、`default.$ref: 'tmoduleguidedmissiledescriptor_102868'`。
- `clone_module('tmoduleguidedmissiledescriptor_102868')` → `set_prop(clone,'Guidance',2)` → `link('Missile_SAM_9M336_salvex3','GuidedMissileController',clone)` 成功；`validate` 返回无 errors/warnings，原 `#102868` 未变。**未保存到磁盘**（`data/editor/project.json` 当前只有 `Unit_T34_85M`，未改）。

## 5. 典型链（全部在本库逐边验证）

| 类别 | 链（`→` 为字段引用） |
|---|---|
| **普通**（Guidance 缺省→0） | `Unit_M3A3_Bradley_US #19416` → selector `#25690` → WeaponManager `#38908` → turret `#51204` → mounted `#66245` → ammo `#81742` → `Missile_BGM71D_TOW2_Bradley #94671` → `Modules['GuidedMissile'] #102891` |
| **雷达**（Guidance=1） | `Unit_2K12_Kub #18634` → selector `#20891` → WeaponManager `#34440` → turret `#47364` → mounted `#59047` → ammo `#81222` → `Missile_SAM_9M336_salvex3 #94153` → `Modules['GuidedMissile'] #102868` |
| **反辐射**（Guidance=2） | `Unit_rfa_Tornado_ECR #20832`（ScannerConfiguration `#46201`，`OpticalStrengthAntiradar=500.0`）→ selector `#34286` → WeaponManager `#47185` → turret `#58886` → mounted `#81055` → ammo `#91700` → `Missile_AGM88_HARM #101055` → `Modules['GuidedMissile'] #106253` |

三条链的弹体伴生槽也核对过：TOW2 的 MouvementHandler `#103237`、9M336 的 `#102869`、HARM 的 `#106890`；ApparenceModel 分别 `#103351` / `#102867` / `#106894`；三者的 Position 都是共享 `#102866`。完整 360 条 `unit → ammo → GUIDED_MISSILE` 映射见 JSON `unit_index`。

## 6. 怎么用 / 怎么改

1. **选模板**：按需要的 Guidance 选 `#102891`（普通/缺省 0，277 弹）、`#102868`（雷达 1，68 弹）、`#106253`（反辐射 2，15 弹）。三者只差 Guidance；不要按“飞机/坦克/舰艇型号”另找对象。
2. **单弹最小改动（扁平 project）**：导入弹体（`unit_model.import_unit(model, 'Missile_SAM_9M336_salvex3')`）→ `clone_module('tmoduleguidedmissiledescriptor_102868')` → `set_prop(clone,'Guidance',X)` → `link('Missile_SAM_9M336_salvex3','GuidedMissileController',clone)`。弹体本身 1:1 被一个弹药引用，所以只需 clone 本模块；不要直接改 `#102868`（它共享 68 弹）。本次已验证 clone→set→link→validate 通过（未存盘）。
3. **同步弹药侧**：还要改该弹的 `TAmmunition.Guidance`。但弹药常被多个挂载共享（346/360 被挂载，158 个多挂载）；先 clone 弹药与使用它的挂载/炮塔再重接，别原地改。`unit_model.import_unit` 的扁平 project 只装导弹弹体图，不含 TAmmunition；弹药要回到 NDF 层或另建对象。
4. **若要同时改外观/Flags/Damage 或不确定**：clone 整个 `TUniteDescriptor` 弹体链（保留 8/9 槽顺序、给新 `DescriptorId`）；本类没有 ID 字段。360 个弹体本身就是 360 个独立对象（每个被一个弹药引用），可以用新弹体承接新弹药。
5. **怎么挂**：`TUniteDescriptor.Modules` 的 `GuidedMissile` 槽直接写本类的 ObjectReference，**不要加 TModuleSelector**。`unit_model.import_unit` 的 link 用 controller 名 `GuidedMissileController`，并保留 `direct:true` / `key:'GuidedMissile'`。
6. **对账清单**：弹体仍 `TUniteDescriptor`，`GuidedMissile` 槽是 `TModuleGuidedMissileDescriptor`（非 selector），索引 6，8/9 槽完整；`ControllerName` / `Mouvement` / `Apparence` / `Position` 原值；`Guidance` 与 `TAmmunition.Guidance` 相等；`TAmmunition.MissileDescriptor` 仍 1:1 指它；只改目标 clone，原共享对象不动。
7. **新增导弹**：克隆弹药 + 完整弹体 + 8/9 模块（32 个反舰要保留 flag 57/109、`Position.InGeoDb=True`、`Damage` 槽才能被拦截；普通导弹不要无脑照抄）。本类只负责接入一个直接模块和 Guidance。
8. **不要**：不要为了“加制导”给非导弹弹体硬挂；不要改 Guidance 3/4 期待新制导；不要把 Guidance 0 当无制导；不要改 4 个字符串来“换模块”；不要在这里改速度/伤害。

## 7. 坑

1. **0 ≠ 无制导**：277/360 个导弹弹药与 277 个弹体的 Guidance 都省略（按稀疏默认=普通通道），它们仍是制导导弹（`ProjectileType=5`、`MissileDescriptor` 指向带本模块的弹体）。不要“修”成 1。
2. **3 个原件全部共享**（277/68/15），没有单例；原地改 Guidance 会波及整组导弹。改前 clone 模块并重接目标弹体的 `Modules['GuidedMissile']`。
3. **直挂，不要 selector**：360/360 的 `GuidedMissile` 槽值是直接 ObjectReference（索引 6）；10,918 个 selector 中 0 个用 `GuidedMissileController`。不要为它补 TModuleSelector/Selection。
4. **`Mouvement`/`Apparence`/`Position` 是槽名字符串，不是引用**：360/360 同名对到；改它们不会换模块，改错是否查找失败未测（TG-T4）。
5. **Guidance 要两侧同步**：`GuidedMissile.Guidance` 与 `TAmmunition.Guidance` 360/360 相等；rd_mod 说两边均参与（目标资格 / 在途分支）。只改一侧的行为未测；不要假定弹药侧是唯一来源。弹药侧可能多挂载共享，先 clone 弹药/挂载。
6. **Guidance 不是 F&F**：176 个 `IsFireAndForget=True` 导弹按本组分 133/28/15；不要用 Guidance 去取消/添加 F&F（或反之）。
7. **`Guidance=1` 不是导弹专属，Guidance 也不是可拦截性**：100 个 `TAmmunition.Guidance=1` 中 32 个没有 `MissileDescriptor`（如 #81233）；32 个反舰弹中 23 个是 0、9 个是 1。可拦截看 Flags 57/109、`Position.InGeoDb`、`Damage` 槽。
8. **不要把飞控写在这里**：本类只有 5 个字段；Maxspeed/MaxAcceleration/AutoGyr/失控扰动/3 个 FX token 在 `TMouvementHandler_GuidedMissileDescriptor`；射程/命中/伤害/装填在 `TAmmunition`。
9. **没有身份字段**：3 个对象无 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId`，且 `top=False`；不要按名字或 top 枚举，按 id `#102868` / `#102891` / `#106253`。
10. **不要造 Guidance=3/4**：rd_mod `WEAPON_TARGET_SYSTEM.md` L225–226 明说现有代码只比较 1/2，填 3/4 不会自动得到新行为；越界值实际 fallback 未测。
11. **不要以为 Guidance=2 就自动能反辐射**：目标资格要目标拥有且未关机的 Guidance==1 雷达制导武器（rd_mod）；平台还需要反辐射探测（如 Tornado ECR 的 `TScannerConfiguration #46201 OpticalStrengthAntiradar=500`），且要实际获得雷达目标。
12. **`ArmingDistance` 不是 NDF 属性**：只在本机 EXE 类名字符串块附近出现（0x15c7b54）；NDF 无该属性/字符串/实例，不能用 NDF 设置，也不应该为它改 schema。
13. **`TMissileCarriageModuleDescriptor` 不是本类**：它是 489 个发射单位上的可见导弹/挂架外观模块（全经 selector），不引用 `GuidedMissile`，不提供制导弹道。
14. **同名不同属性**：`TAmmunition.Guidance` id=1229，本类 `Guidance` id=1378；按类名+字段名定位，不要按 1229 扫本类。
15. **本档案未启动游戏**：`Guidance` 语义、失配、槽名与越界值最后都还是静态结论；`tests` 全部 `not_run`，不要写成已实测。

## 8. 实验规格（全部 `not_run`）

> 详细 setup/判据见 JSON `tests`；由 lead 的统一测试通道执行。**不要直接改共享原件**；下列实验都在隔离克隆上做。

| id | 优先级 | 实验 | 预期 / 判据 |
|---|---|---|---|
| `TG-T1-guidance-two-sides` | P0 | 雷达弹链克隆 A/B/C/D：A 两侧 1/1；B 两侧 0/0；C 只模块 0/弹药 1；D 只模块 1/弹药 0。看 RADAR 标签、雷达锁定依赖、对雷达/非雷达目标的开火与命中。 | 判明目标资格与在途模式各读哪一侧；若 C/D 与 A/B 都不同，记录实际失效方式。理论上两侧都读，同步才正确。 |
| `TG-T2-guidance2-antiradar` | P0 | Tornado ECR（反辐射扫描 500）+ HARM：A 2/2 原版，B 两侧 0/0；对开机雷达 SAM、关机雷达、普通车辆发射。 | A 应对有效雷达辐射目标才有效（rd_mod：mode2 分支/在途 radar-emitter predicate）；B 回普通通道。若 A 对无雷达也有效，修正语义结论。 |
| `TG-T3-guidance-default-and-out-of-range` | P2 | 比较缺省 vs 显式 0；再把两侧设 3、-1、99 各一组。 | 缺省≡显式 0；越界值不应变成新制导方式（代码只比较 1/2），记录 fallback/报错。 |
| `TG-T4-slot-name-strings` | P1 | 逐个改克隆模块的 `Mouvement`→`MouvementHandler_X`、`Apparence`→`ApparenceModel_X`、`Position`→`Position_X`、`ControllerName`→`GuidedMissileController_X`。 | 若对应能力失效/报错，说明字符串按名寻址/控制器分派；若无影响，则只是元数据。 |
| `TG-T5-single-missile-clone-isolation` | P0 | 克隆 #102868 只给 9M336 #94153，改 Guidance 0 并同步克隆弹药；确认其余 67 弹仍 #102868/1、其余 67 弹药仍 1。 | 只有目标弹/目标弹药变；原 3 个共享件不变；重打包后仍可发射。 |
| `TG-T6-new-missile-body-with-direct-module` | P1 | 克隆完整弹体+8 槽，新 DescriptorId，保留本类直挂与槽名，接新弹药/挂载试射。 | 新弹体可生成、可发射飞行；8 槽/索引 6/ControllerName 等检查成立。 |
| `TG-T7-direct-module-controller-name` | P2 | 仅把 `ControllerName` 改成不存在/另一控制器名，看导弹是否不生成或失效。 | 验证直接模块的 ControllerName 是否承担构造/控制器分派；先做 TG-T4 的 D 组。 |

## 9. 未决 / 未知项

1. **0 与 1 的运行时边界**：rd_mod 静态只明确给出 in-flight mode==2 分支和弹药 Guidance==2 的资格分支；0/1 在哪些函数读、1 是否需雷达锁定、对 ECM/诱骗的影响，未逐函数确认。
2. **两侧 Guidance 失配时**哪侧算什么（目标资格 vs 在途模式）、是否软失败/报错：360/360 一致，无原版反例，未测（TG-T1）。
3. **`Mouvement` / `Apparence` / `Position` 是否真按名寻址**（谁在何时读），还是元数据/遗留；改名或改槽键的后果未测（TG-T4）。
4. **`ArmingDistance`**：本机 EXE 的类名块后紧邻它（0x15c7b54），但 NDF 无属性/字符串/实例；是未导出 native 字段、旧版本残留，还是相邻无关字符串？未知。
5. **Guidance 是否只允许 0/1/2**；3/-1 的 fallback 是普通通道、忽略还是异常；rd_mod 说代码只比较 1/2，未测（TG-T3）。
6. **`TGuidance` 枚举的正式枚举量名/值全集**：RTTI 只见 `TGuidance@IA@Eugen` 类型名（`re_rtti.txt` L8318–8319、8356），没有枚举量名；0/1/2 语义来自 rd_mod 与 Toolkit，不是 enum 符号。
7. **Guidance=2 的精确目标资格/持续条件**：目标须有启用且未关机的 Guidance==1 雷达制导武器；不同雷达状态、发射器类型与发射时/在途 refresh 的时点未逐项验证。
8. **Guidance 与 ECM / 诱骗 / F&F / 失锁后逻辑的交互**：F&F 与 Guidance 独立（176=133+28+15）；0 中的 IR/laser/SACLOS 是否都走同一普通通道未逐类验证（rd_mod 明确按游戏 Guidance 字段分类，不按现实导引方式细分）。
9. **TModuleGuidedMissileInstance 的运行期字段映射**：rd_mod 提到 +0x20 比较 2（mode2 分支）与 vtable 019B9E40；本机 fe70… EXE 与 rd_mod 审计的 5eaa… EXE 不是同一哈希，未在本机重做函数级反汇编。

## 10. 证据与来源（摘要）

- **数据重算**：`schema_reference.json`（objects 3 / 5 props；4 串 fill=1.0、Guidance fill=0.667）与 `ndf_explore` 回库一致（class_id 226、属性 id 1374–1378、实例 #102868/#102891/#106253、填充 14/15）。完整 360 条 `unit_index`（含 ammo id、Guidance、反舰位）在 JSON。
- **引用/分布**：全库 126,019 对象扫描得 360 条入边全部来自 `TUniteDescriptor.Modules[6]{GuidedMissile}`；0 出边；0 个 selector；360 个弹体 = 360 个 `TAmmunition.MissileDescriptor` 目标（1:1）；Guidance 360/360 与弹药一致；3 实例 277/68/15。
- **全包**：`data/orig/_ndfL_131544.orig` 2,664 个 ndfbin 只 `everything.ndfbin` 声明本类。
- **社区/参考**：WGRD Mod Toolkit `parameters/missiles.md` L28–34（Guidance 选雷达/反辐射；F&F；correction interval 未确认）与 `weapon-editor.md` L19–26（GUIDANCE 编辑器）；rd_mod `WEAPON_TARGET_SYSTEM.md` L12–26/L85–124/L219–231、`weapon_target_probe.py` L134–155/L192–228、`DATA_MODEL.md` L101/L217、`missile.md` L111/L182/L215–226/L233；`re_rtti.txt` L8801–8804。
- **本机只读**：`WarGame3.exe` SHA `fe70e785…` 只读字符串扫描（`TModuleGuidedMissileDescriptor` 0x15c7b34；`TModuleGuidedMissileInstance` 0x1af45e0；`GuidedMissileController` 0x15a5a68；`ArmingDistance` 0x15c7b54）。
- **查不到/未用**：Web 检索（`"TModuleGuidedMissileDescriptor"`, `"GuidedMissileController" Wargame`, Wargame Red Dragon Guidance GuidedMissile modding）没有本类专页；只看到 CSDN《红龙修改数据文档v2.81》摘要（Guidance 1=雷达 2=SEAD；属性号 1227 与当前 1229/1378 不同，未作主证据）。完整 sources 列表在 JSON。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- Web 检索 2026-12-22（queries: "TModuleGuidedMissileDescriptor", "GuidedMissileController" Wargame, Wargame Red Dragon Guidance GuidedMissile modding）：没有找到本类的专页；只看到 CSDN《红龙修改数据文档v2.81》摘要（Guidance 1=雷达 2=SEAD，属性号 1227 与当前构建的 1229/1378 不同，未作为主证据）https://download.csdn.net/download/weixin_35747785/86353713
