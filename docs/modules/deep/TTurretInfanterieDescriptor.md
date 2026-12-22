# TTurretInfanterieDescriptor · 步兵炮塔表（深度档案）

| 项 | 值 |
|---|---|
| 类名 | `TTurretInfanterieDescriptor`（步兵炮塔描述符 / 步兵武器组容器） |
| 规模 | **744** 个实例（id 47432–55057）；**4** 个声明属性；无未声明属性 |
| 状态 | `needs_test`（档案完成；8 条实验规格 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（结构/引用/取值/数据重算）；引擎消费语义 = 推测/待实测，逐条标注 |
| 档案 JSON | [TTurretInfanterieDescriptor.json](../../../data/modules/deep/TTurretInfanterieDescriptor.json) |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-turretinfanterie` · 2026-12-21 |

## 0. 一句话

**步兵班的“炮塔”记录**：它不是一个能转的炮塔，而是 `TWeaponManagerModuleDescriptor.TurretDescriptorList[]` 里的**武器组容器**——只持有 `MountedWeaponDescriptorList`（1–2 条 `TMountedWeaponDescriptor`），没有 Tag、没有射界/俯仰/转速、没有待机管理器。744 座 = 372 个有 `GroupeCombat` 的步兵班的 372 个纯步兵武器管理器；**T-34 不用本类**（它的两座炮塔是 `TTurretTwoAxisDescriptor`）。

## 1. 它是什么、引擎何时用它

`TWeaponManagerModuleDescriptor.TurretDescriptorList[]` 的第三类元素（与 `TTurretTwoAxisDescriptor` 1874、`TTurretUnitDescriptor` 807、`TTurretBombardierDescriptor` 94 并列，共 3519 座）：

- **武器入口**：每座只做一件事——列出 `MountedWeaponDescriptorList`（1–2 条 `TMountedWeaponDescriptor`）。伤害/射程/射速在 `TAmmunition`，备弹在 manager 的 `Salves[29]`（由挂载 `SalvoStockIndex` 选格）。
- **步兵班专用**：744 座全部由 372 个 `TWeaponManagerModuleDescriptor` 的 `TurretDescriptorList` 引用（**368 个 2 座、2 个 1 座、2 个 3 座**）；这 372 个 manager 全是纯 Infanterie——**没有一座和 TwoAxis/Unit/Bombardier 同 manager**。manager 与 372 个 `TUniteAuSolDescriptor` 一一对应。
- **这 372 个单位 = 372 个有 `GroupeCombat` 的步兵班 = 372 个没有 `ApparenceModel` 的单位**（0 多 0 少）；全部 `UnitMovingType=1`、`Category=3`；Factory 6:294、10:55、3:23。
- **模型/行为不在本类**：单位没有 `ApparenceModel`，模型走 `TGroupeCombatModuleDescriptor.GfxWeaponModels`（`TWeaponModelHolder`：`GfxWeaponModel` / `GfxSecondaryWeaponModel` / `GroupDepiction`）；兵员数在 `BehaviourDescriptor.NbSoldatInGroupeCombat`。本类不控制它们。
- **没有炮塔瞄准**：无 `Tag/TagIndex`、`AngleRotation*`、`VitesseRotation`、`UnitIdleManagerDescriptor`、`OwnerTurnHisChassisVerticallyToAttack`；步兵整班转身，本类不提供独立射界。该“整班转身”是结构推断，未实机验证。
- **两个怪字段**：`NbFX` 744/744 恒为 **1**；`TargetPositionPhysicalPropertyName` / `FlyingTimeAndHitPhysicalPropertyName` 只在 **223/744（30.0%）** 上成对存在、值固定为 `TargetPositionTurret2` / `FlyingTimeAndHit2`，并且全在 2 座单位的第 2 座。**步兵 372 个单位的 Action 子树里 0 个 `TFiringHappening`**（这两个名字无数据层消费者；见 §2.1 D/§9）。

```text
TUniteAuSolDescriptor #18880 (Unit_CHI_85_Riflemen)
├─ Modules["WeaponManager"] TModuleSelector #22495 → Default TWeaponManagerModuleDescriptor #35972
│   ├─ TurretDescriptorList[0] TTurretInfanterieDescriptor #48542   NbFX=1
│   │      MountedWeaponDescriptorList = [#61442(tag1→ammo #82683), #61443(tag3→#82684)]
│   └─ TurretDescriptorList[1] TTurretInfanterieDescriptor #48543   NbFX=1
│          TargetPositionPhysicalPropertyName="TargetPositionTurret2"
│          FlyingTimeAndHitPhysicalPropertyName="FlyingTimeAndHit2"
│          MountedWeaponDescriptorList = [#61444(tag2→#82685), #61445(tag4→#82686)]
└─ Modules["GroupeCombat"] TModuleSelector #22496 → Default TGroupeCombatModuleDescriptor #35973
    ├─ BehaviourDescriptor #48544   (NbSoldatInGroupeCombat=10)
    ├─ GfxPorteur #47437 / GfxPorteurGhost #18532        (372 个单位全共享)
    └─ GfxWeaponModels #48545 (TWeaponModelHolder)
         ├─ GfxWeaponModel #61447 → template #82688  Actions [weapon,1..4]
         ├─ GfxSecondaryWeaponModel #61448 → template #82689  Actions [weapon,1..4]
         └─ GroupDepiction #59219 → template #81340（372 个全共享，Rien 空模型，无 Actions）
```

### 与兄弟类的边界（同放在 TurretDescriptorList 里）

| 类 | 实例 | 声明属性 | `Tag`/`TagIndex` | 旋转字段 | 说明 |
|---|---:|---:|---|---|---|
| **`TTurretInfanterieDescriptor`** | **744** | **4** | ❌ | ❌ | 步兵班武器组容器（本类） |
| `TTurretTwoAxisDescriptor` | 1874 | 13 | ✅ | `AngleRotationMax/Base/BasePitch/MinPitch/MaxPitch`、`VitesseRotation`、`UnitIdleManagerDescriptor` | 可水平转+俯仰的真炮塔 |
| `TTurretUnitDescriptor` | 807 | 10 | ✅ | `AngleRotationMax/MinPitch/MaxPitch`（无转速）、`OwnerTurnHisChassisVerticallyToAttack` | 固定炮座/发射架 |
| `TTurretBombardierDescriptor` | 94 | 6 | ✅ | `FlyingAltitude`、`FlyingSpeed` | 曲射炮 |

- 四类**共同**字段只有 `MountedWeaponDescriptorList` 与 `NbFX`。
- 本类的 4 个字段是 TwoAxis 13 字段与 Unit 10 字段的**严格子集**；比 Bombardier 多两个物理属性名字段。
- 本类**没有**：`Tag`、`TagIndex`、`AngleRotationBase`、`AngleRotationBasePitch`、`AngleRotationMax`、`AngleRotationMinPitch`、`AngleRotationMaxPitch`、`VitesseRotation`、`UnitIdleManagerDescriptor`、`OwnerTurnHisChassisVerticallyToAttack`、`FlyingAltitude`、`FlyingSpeed`。别从 T-34 的双轴炮塔模板搬字段过来。

## 2. 字段全表（4 个声明属性）

> 填充数/分布均于 2026-12-21 用 `core/ndf.py` 对 `data/ndf/everything.ndfbin` 逐实例重算。
> 属性集合只有两种：**521** 个 `{NbFX, MountedWeaponDescriptorList}`、**223** 个再加两个物理名（0 个单边、0 个未声明属性）。class_id 145；prop id 823–826。

| # | 属性 | 类型 | 填充 | 含义 | 典型值 / 范围 |
|---:|---|---|---:|---|---|
| 1 | **`MountedWeaponDescriptorList`** | List\<ObjectReference→`TMountedWeaponDescriptor`\> | 744/744 | 一个武器组的入口；每项一条挂载（Ammunition+EffectTag+库存/开关）。**不存伤害/射程/备弹** | 长度 **1:162、2:582**；744 个列表共 1326 条 → **1326 个不同挂载、0 共享、0 空表**。CHI_85_Riflemen #48542=[#61442,#61443]、#48543=[#61444,#61445] |
| 2 | **`NbFX`** | Int32 | 744/744 | 双轴/Unit 语境是“可用的枪口/开火特效位置槽数”（Toolkit: Number of existing muzzle/effect positions used；动作键第 3 段 1..NbFX）。本类**恒 1**，步兵动作键只有两段 `[weapon,N]`、无 FX 槽号；是否仍被引擎读取未知 | **1 × 744/744**（唯一值）；与挂载数 1/2、模型模板数（2）、兵员数都无关。2 挂载的 582 座也全 1 |
| 3 | `TargetPositionPhysicalPropertyName` | TableString | 223/744（30.0%） | 目标位置的“物理属性名”；车辆链里与 `TFiringHappening` 同名字段及炮塔成对使用（T-34 机枪塔 #53660 ↔ `TFiringHappening` #81184）。本类有值全为 **`TargetPositionTurret2`**，且永远与下一项成对 | 223 全部是 2 座单位的 **index 1（第 2 座）**；值为 `TargetPositionTurret2` 唯一一种；无单边。2 挂载的第 2 座 183/216 有、1 挂载的第 2 座 40/152 有（合计 223/368）；index 0 / index 2 从不出现 |
| 4 | `FlyingTimeAndHitPhysicalPropertyName` | TableString | 223/744（30.0%） | “飞行时间/命中”的物理属性名；车辆链里与上一项成对写入 `TFiringHappening`，让特效读取本武器的飞行时间/命中。本类有值全为 **`FlyingTimeAndHit2`** | 223/744，与上一项同进同出（223/223 成对）；值 `FlyingTimeAndHit2` 唯一一种；同样只在 2 塔单位的第 2 座 |

### 2.1 重点核实结论

#### A. 它就是“步兵班的炮塔槽位”，与 GroupeCombat 单位完全同集 — 确定

- **入边唯一**：全库 126,019 个对象的 ObjectReference 递归扫描（含 list/map 内嵌），指向 744 个 TTI 的只有 **744** 条，全部来自 `TWeaponManagerModuleDescriptor.TurretDescriptorList`；每个 TTI **恰好 1 次**（0 多引、0 漏引）；无别的类引用。
- **manager**：372 个（368 个含 2 座、2 个含 1 座、2 个含 3 座；4 座以上 0 个）；这 372 个 manager 的 `TurretDescriptorList` 全部只含 `TTurretInfanterieDescriptor`。全库 2008 个 manager 中混类 141 个（TwoAxis+Unit 等），**没有一个混 Infanterie**。
- **单位**：2008 个 manager → 2008 个 `TUniteAuSolDescriptor`；含 TTI 的 372 个单位 == 有 `GroupeCombat` 的 372 个 == 没有 `ApparenceModel` 的 372 个（三集合相同）。全部 `UnitMovingType=1`、`Category=3`；Factory 6:294、10:55、3:23。
- **座数例外**（完整名单）：
  - 1 座：`Unit_Soldat_Allemand_Leger_SOLO` #19862 → TTI #53384（挂载 #70221，ammo #81359）；`Unit_Soldat_US_Leger_SOLO` #19866 → TTI #53408（挂载 #70246，ammo #87670）。
  - 3 座：`Unit_Soldat_US_Leger` #19865 → #53401–#53403；`Unit_Soldat_US_Lourd` #19867 → #53413–#53415（都是每座 1 挂载，tags 1/2/3）。
  - 其余 368 个都是 2 座：第 1 座多数 2 挂载（366/368）、2 个例外（`Unit_Soldat_Allemand_Leger` #19861、`Unit_Soldat_Allemand_Lourd` #19863）第 1 座只有 1 挂载；第 2 座 2 挂载 216 个、1 挂载 152 个。

#### B. 座数 & 典型布局

| 单位形态 | 座数 | 布局（EffectTag 数字后缀，按 MountedWeaponDescriptorList 顺序） |
|---|---:|---|
| 双塔标准 368 | 2 | index0: `(1,3)` 363、`(1,4)` 3、`(1)` 2；index1: `(2,4)` 210、`(2)` 127、`(4)` 25、`(2,3)` 5、`(4,5)` 1 |
| 单兵 SOLO 2 | 1 | index0: `(1)` 2 |
| 三塔 US 2 | 3 | index0 `(1)`、index1 `(2)`、index2 `(3)`（各 1 挂载） |

- **典型**：第 1 座挂 `tag1`（主步枪）+ `tag3`（CQC 主武器），第 2 座挂 `tag2`（AT）+ `tag4`（MG）。社区速查表把 4 个效果读成 `1=primary rifle, 2=AT, 3=CQC primary, 4=MG`，与数据吻合（见 §2.1 C）。**N=5 全库只有 `Unit_Senke` #19846 一个**（tags 1,3,4,5 / keys 1,3,4,5）。
- 注意 `(1,3,2,4)` 是**挂载**顺序（210 个单位）；它是先第 1 塔两条、后第 2 塔两条，不是数字顺序。不要假设 `TurretDescriptorList` 下标 = N 或 = `SalvoStockIndex`。

#### C. EffectTag 的数字后缀 N ↔ Actions 的 `[weapon,N]`（本轮新发现，强数据关系）

旧深档（TMountedWeaponDescriptor）说 1,326 个步兵挂载的 `EffectTag` 在其 `GroupeCombat` 模板 `Actions` 里“0/1,326 匹配”，因为只比较了首段 `weapon`。本轮把**第二段 N**拿来比：

- 所有 1,152 个不同的步兵 action 键都是 **`['weapon', N]` 两段**（N=1..5）；全库没有 `[weapon_effet_tagN, tir|tir_c, 槽]` 三键。
- 按单位把“挂载 `EffectTag` 的数字后缀集合”和“action 第二段 N 集合”比较：**230 个单位完全相等；142 个单位 action N 是后缀的严格子集；0 个单位有 action 键却没有对应后缀**。
- 每后缀覆盖：1 → 372 条挂载 / 326 个单位有 `[weapon,1]`；2 → 344 / 242；3 → 370 / 366；4 → 239 / 217；5 → 1 / 1。
- **缺 action 的挂载**：N1 缺 46（全无 `Arme` 小口径）、N2 缺 102（100 条 `MissileDescriptor=True`，其中 96 条 `NeedModelChange=True`）、N3 缺 4、N4 缺 22（8 条导弹、14 条非导弹）；N5 无缺。
- 角色侧证（数据）：后缀 1 的 372 条全部无 `Arme`（小口径）且 372/372 `TirEnMouvement`；后缀 2 的 344 条全部 `AnimateOnlyOneSoldier=True`（100 条导弹）；后缀 4 的 239 条里 208 条 `TirContinu=True`。
- 动作值：去重后只有 **107** 个 action 对象（106 个 `TCompositeHappening` + 1 个 `TSequencingActionHappening` #99034，被 4 个 `Soldat_*` 单位用于 `[weapon,3]`）；对 107 个动作递归去重共 508 个对象，**0 个 `TFiringHappening`**。子树里 `TActionDescriptorLaunchEffetOnSousMobile.SousMobile` 去重只有 3 个值：`Fx_Tir_01`、`Fx_Tir_02`、`Bip01 L Hand`。
- 键的覆盖：GfxWeaponModel 1152 个键（372 模板；1 个空 = `Unit_Riflemen`）、GfxSecondaryWeaponModel 1150 个键（370 模板，3 个为空）、GroupDepiction **0** 个键（372 个全空）→ 合计 2302 = 1152 + 1150。按单位 action 键数：4 键 164、2 键 103、3 键 93、1 键 11、0 键 1（`Unit_Riflemen` #19752，有 4 挂载 4 后缀却 0 个 action）。

> 解读（**推断**）：步兵的 `EffectTag` 数字 = 动作键的“武器号”；该写 `[weapon,N]` 的触发资源/动画/声音。缺 action 的挂载（导弹等）可能无这套开火表现。无运行时证据，TTI-T4 验证。

#### D. 物理属性名对：车辆链的用途明确；步兵链里没有可达消费者

- 车辆证据：T-34 机枪炮塔 `#53660`（`tourelle2`、`TagIndex=2`）与 `TFiringHappening #81184` 都带 `TargetPositionTurret2` / `FlyingTimeAndHit2`（T-34 主炮塔 #53659 不带）；rd_mod 的“独立第三炮塔”把 `TargetPositionTurret3` / `FlyingTimeAndHit3` **同时**写进炮塔和 `TFiringHappening`，并注明“使特效读取本武器目标／飞行时间，避免使用主炮或机枪的目标坐标”（`missile.md` L447）。`aps.py` 里就是 `target_property=f'TargetPositionTurret{index}'` / `flight_property=f'FlyingTimeAndHit{index}'` 配对写两处（`verify_data.py` L178–182 断言相等）。
- 本类：223 座有、值只 `TargetPositionTurret2` / `FlyingTimeAndHit2`，永远成对。分布全部在 2 座单位的 index 1（第 2 座）；2 挂载的第 2 座 183/216 有、1 挂载的第 2 座 40/152 有。
- **没有可达消费者**：全库字符串扫描，这两个字符串只出现在 `TTurretTwoAxisDescriptor`、`TTurretUnitDescriptor`、`TTurretInfanterieDescriptor` 的同名字段，以及 `TFiringHappening` 的同名字段（161 个 TFiringHappening 带任一 Target 名，其中 21 个用 Turret2）；372 个步兵单位的全部 Action 子树里 **0 个 `TFiringHappening`**。
- 结论：在现有数据层，这两个字段在步兵里像**无消费者的遗留/占位拷贝**（大概率是复制第 2 座模板时带入）。它们可能被引擎按名通用读取，也可能完全不被读；不要用它来改命中/瞄准（TTI-T3 验证）。
- 未解：为什么 223/368 的第 2 座有、其余 145 没有？我试过挂载数、弹药是否导弹、action 键集合、是否 2 塔等，都不能完全解释；有点像人工模板差异。

#### E. `NbFX` 恒 1，不是挂载数

- 全部 **744/744 = 1**。582 座有 2 挂载、744 座有 1 个 `GfxWeaponModel`+最多 1 个 `GfxSecondaryWeaponModel`、兵员 2/5/10/15——都与 NbFX 无关（没有方差）。
- 双轴/Unit 的 NbFX 是 FX 槽数：`Actions` 键 `[EffectTag,'tir'|'tir_c',槽号]` 第 3 段 1..NbFX（1198 个纯双轴单位 max 槽号 == max NbFX）。步兵 `Actions` 是两段 `[weapon,N]`，**没有槽号段**，`SousMobile` 也不是按 NbFX 枚举。
- 故在本类它更像沿用通用炮塔结构/必填的**占位字段**；是否仍被引擎读取未知。**保持 1，不要按挂载数填 2**（TTI-T2）。

#### F. 步兵模型/人数走 GroupeCombat，不在本类

- 372 个 `TGroupeCombatModuleDescriptor`：`ControllerName=GroupeCombatController`、9 字段全填；`GfxPorteur` 372 个全指共享 `#47437`、`GfxPorteurGhost` 372 个全指共享 `#18532`；`BehaviourDescriptor` 372 个不同（`TUniteBehaviourDescriptor`）、`GfxWeaponModels` 372 个不同 `TWeaponModelHolder`。
- `TWeaponModelHolder` 4 字段：`GfxWeaponModel` 372、`GfxSecondaryWeaponModel` **370**（缺的是两个 SOLO 单位 #19862、#19866）、`GroupDepiction` 372、`DefaultMultiRenderTypeMaterialPack` 372。`GfxWeaponModel` 372 个模板都不同；`GfxSecondaryWeaponModel` 370 个不同；`GroupDepiction` 372 个全用同一模板 `#81340`（`CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin`），**没有 Actions**。
- 社区速查表：`GfxWeaponModel` 给“clones（普通兵）”，`GfxSecondaryWeaponModel` 给“Sergeant（组长）”；370 个有副模板的单位两模板原版 key 集合完全相同（都是该单位的 `[weapon,N]` 全集，值对象也相同，如 #82688 与 #82689 的 4 条动作都指向 #94301/#94319/#94303/#94304）；另 2 个 SOLO 单位没有副模板。
- 兵员数：`BehaviourDescriptor.NbSoldatInGroupeCombat` = 2:79、5:85、10:172、15:36（372 个单位）。与 TTI 数/挂载数无固定对应（如 2 士兵的班可以 3 挂载，10 士兵的班也可以 1 挂载）。

#### G. 挂载与备弹统计（都在别处）

- 1326 个挂载字段填充：`Ammunition` 1326、`EffectTag` 1326、`TirEnMouvement` 865、`SalvoStockIndex` 588（1:377、2:211；其余 738 个未写→有效 0）、`SalvoStockIndex_ForInterface` 588（1:377、2:211；**与有效 stock 100% 相同，0 例外**）、`TirContinu` 229、`AnimateOnlyOneSoldier` 584。
- `EffectTag` 取值：tag1 372、tag3 370、tag2 344、tag4 239、tag5 1。
- 372 个 manager 的 `Salves` 都是 29 项；正池数 1:2、2:180、3:190；所有有效 `SalvoStockIndex` 都落在 >0 的槽（0 坏索引）。`SalvoIsMainSalvo` 全 `[F,F,F,F]`；`HasMainSalvo` 0 个。例：CHI_85_Riflemen manager #35972 `Salves` 前 3 项 = [20,6,10]；Unit_2eme_REP #34542 = [10,5]。

## 3. 引用关系（全库扫描）

**出边**

| 属性 | 目标类 | 条数 | 说明 |
|---|---|---:|---|
| `MountedWeaponDescriptorList[]` | `TMountedWeaponDescriptor` | 1326 → **1326 个不同对象** | 0 共享；长度 1:162、2:582；全库对这 1326 个挂载只有本类这 1326 条引用（全库入引用计数均为 1） |
| 其它 | — | 0 | 另外两个字段是 TableString，没有 ObjectReference |

**入边**

| 来源 | 属性 | 条数 | 说明 |
|---|---|---:|---|
| `TWeaponManagerModuleDescriptor` | `TurretDescriptorList[]` | 744 | 372 个 manager；每座恰好 1 次；无重复；**无别的类引用** |

**字符串绑定（不是 ObjectReference，图工具扫不到）**

- `EffectTag` 的数字后缀 N ⇢ 本单位 `GroupeCombat→GfxWeaponModels→TWeaponModelHolder` 的 `GfxWeaponModel`/`GfxSecondaryWeaponModel` 模板 `Actions` 键 `['weapon',N]` 的第二段（230 单位完全相等、142 子集、0 反例；见 §2.1 C）。
- `TargetPositionPhysicalPropertyName` / `FlyingTimeAndHitPhysicalPropertyName` ⇢ 车辆链里要与 `TFiringHappening` 的同名字段相等；本类 223 座写成 `…Turret2`/`…2`，但步兵链没有可达的 `TFiringHappening`（见 §2.1 D）。

## 4. 样本链（全部对象 id 从 everything.ndfbin 直接读出）

### 4.1 `Unit_CHI_85_Riflemen` #18880（完整 4 武器班；推荐主模板）

```
TUniteAuSolDescriptor #18880 (Factory 6, ProductionYear 1983, CHI, UnitMovingType=1, Category=3)
├─ Modules["WeaponManager"] TModuleSelector #22495
│    Default → TWeaponManagerModuleDescriptor #35972
│       Salves = [20, 6, 10, -1 × 26]   SalvoIsMainSalvo = [F,F,F,F]
│       TurretDescriptorList = [#48542, #48543]
│       ├ [0] TTurretInfanterieDescriptor #48542   NbFX=1（无物理名）
│       │      ├ #61442 EffectTag weapon_effet_tag1 → Ammunition #82683
│       │      └ #61443 EffectTag weapon_effet_tag3 → Ammunition #82684
│       └ [1] TTurretInfanterieDescriptor #48543   NbFX=1
│              TargetPositionPhysicalPropertyName = "TargetPositionTurret2"
│              FlyingTimeAndHitPhysicalPropertyName = "FlyingTimeAndHit2"
│              ├ #61444 EffectTag weapon_effet_tag2 → Ammunition #82685（Arme 54→HEAT 20；OneSoldier）
│              └ #61445 EffectTag weapon_effet_tag4 → Ammunition #82686（TirContinu；OneSoldier）
└─ Modules["GroupeCombat"] TModuleSelector #22496
     Default → TGroupeCombatModuleDescriptor #35973
       BehaviourDescriptor #48544（NbSoldatInGroupeCombat=10）
       GfxPorteur #47437（共享）/ GfxPorteurGhost #18532（共享）
       GfxWeaponModels #48545 → GfxWeaponModel #61447→#82688；GfxSecondary #61448→#82689；GroupDepiction #59219→#81340
       #82688 / #82689 的 Actions 都 = [weapon,1]→#94301、[weapon,2]→#94319、[weapon,3]→#94303、[weapon,4]→#94304
```

- `#48543` 这座（`index 1`）带物理名对，`#48542` 不带；要带名字的模板就克隆 #48543。
- `#82688` 主模型模板的 mesh 文件：`GameData:/Assets/3D/Units/CHI/Infanterie/Zhanshi/Zhanshi_75.Ase2NdfBin`；`#82689` 副模型：`.../Zhanshi_90_bazooka.Ase2NdfBin`；`#81340` 组外观：`CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin`。
- 全 4 个挂载 tag 顺序 1,3,2,4；4 个 action 键都在（完全相等型）。

### 4.2 其它样本

| 单位 | 单位 id | manager / TTI | 挂载 → 弹药 | 特点 |
|---|---:|---|---|---|
| `Unit_2eme_REP` | 18648 | #34542 / #47432、#47433 | #59210→#81331(tag1)、#59211→#81332(tag3)、#59212→#81333(tag4) | 3 挂载（2 座；第 2 座 1 挂载）；actions {1,3,4}（无 2）；3 条都完全匹配 |
| `Unit_ANZ_MILAN` | 18691 | #34847 / #47658、#47659 | #59661→#81614(tag1)、#59662→#81615(tag3)、#59663→#81483(tag2, Milan) | 3 挂载；actions 只有 {1,3}（缺 N2，因为 Milan 导弹无 action）；2 座都无物理名 |
| `Unit_Senke` | 19846 | #41212 / #53302、#53303 | #70072→#86607(tag1)、#70073→#86608(tag3)、#70074→#87573(tag4)、#70075→#87574(tag5) | 唯一 N=5；tags 1,3,4,5 = keys 1,3,4,5；第 2 座有物理名 |
| `Unit_Riflemen` | 19752 | #40733 / #52880、#52881 | #69277→#81782(tag1)、#69278→#81783(tag3)、#69279→#81628(tag2)、#69280→#86928(tag4) | 4 挂载但两个模板 Actions 全空（0 键，仍能进数据） |
| `Unit_Soldat_US_Leger` | 19865 | #41317 / #53401–#53403 | 每座 1 挂载：#70239(tag1)、#70240(tag2)、#70241(tag3) | 3 座各 1 挂载；actions {1,3}（N2 导弹缺 action） |
| `Unit_Soldat_Allemand_Leger_SOLO` | 19862 | #41302 / #53384 | #70221→#81359(tag1) | 1 座 1 挂载；无 GfxSecondaryWeaponModel；holder #53386；actions [weapon,1] |
| `Unit_Soldat_US_Leger_SOLO` | 19866 | #41322 / #53408 | #70246→#87670(tag1) | 同上（#53410 holder；GfxWeaponModel #87677） |

## 5. 在 `/unit` 对象页与拼装里怎么用

**对象页面包屑**：`Unit_CHI_85_Riflemen #18880 › 武器管理器 #35972 › 步兵炮塔 #48543 › 挂载 #61444 › 弹药 #82685`。

**模板选择**

| 场景 | 模板（对象 #） | 关键值 |
|---|---|---|
| 常规 4 武器班 / 通用 | `Unit_CHI_85_Riflemen` 的 **#48543**（带物理名）或 #48542 | 各 2 挂载；4 个 action；原版最完整 |
| 3 挂载、缺 AT 动作 | `Unit_2eme_REP` 的 **#47432/#47433** | 2 塔 3 挂载；actions {1,3,4} |
| 导弹班/缺 [weapon,2] 对照 | `Unit_ANZ_MILAN` 的 **#47658/#47659** | actions {1,3}；Milan 缺 action |
| 仅 1 座 1 挂载（极简） | `Unit_Soldat_Allemand_Leger_SOLO` 的 **#53384** | 非典型（SOLO）；无副模型模板；不建议当常规模板 |
| 3 座每座 1 挂载 | `Unit_Soldat_US_Leger` 的 **#53401–#53403** | 少数先例；能否推广未知 |
| N=5 | `Unit_Senke` 的 #53303 等 | 仅此一例 |

**改数值（只改伤害/射程/命中）**
1. 克隆 `TAmmunition`（要改命中就再克隆 `TModernWarfareHitRollRule`），改值；
2. 克隆 `TMountedWeaponDescriptor`，`Ammunition` 指向新弹药；
3. 克隆本类 `TTurretInfanterieDescriptor`，把 `MountedWeaponDescriptorList` 对应项换为新挂载；
4. 克隆 manager（`TWeaponManagerModuleDescriptor`）→ 若手工链路就接回 selector/单位；`/unit` 里可逐层 `接引用`。
5. 若只改一个班，整条链（TTI + 挂载 + 弹药）都要克隆；原版 TTI/挂载 0 共享，但弹药共享严重（见 TMountedWeaponDescriptor 深档）。

**删一种武器**：从该 TTI 的 `MountedWeaponDescriptorList` 移除对应引用（旧 E14/TTI-T1）。会消失的是这条挂载背后的弹药/武器栏；`NbFX` 仍 1。

**加一种武器 / 加一座**：
- 克隆弹药（+命中规则）→ 克隆或新建 `TMountedWeaponDescriptor`：`Ammunition` 指新弹药，`EffectTag` 选一个本单位已用的后缀 N（或新建 `[weapon,N]` 动作，见下）→ 克隆 TTI 并把新挂载追加到其 list；克隆 manager，把新 `SalvoStockIndex` 的 `Salves[index]` 写 >0（步兵原版只用到 0/1/2）；若需独立卡面再设 `SalvoStockIndex_ForInterface`（步兵原版都等于有效 stock）。
- 在本单位 `GroupeCombat → GfxWeaponModels → TWeaponModelHolder.GfxWeaponModel`（普通兵）与 `GfxSecondaryWeaponModel`（组长）的模板 `Actions` 里补上 `['weapon',N]` → 一个 `TCompositeHappening`（可从已有 action 克隆）。只加挂载不加 action：原版存在无 action 的挂载（如 Milan），可能无开火表现/回退——未实测。
- 加一座：克隆现有 TTI 追加到克隆 manager 的 `TurretDescriptorList`（原版有 3 座先例；TTI-T5）。
- 换模型：改 `GroupeCombat.GfxWeaponModels` 的 `TWeaponModelHolder` 模板/`Depiction`（克隆），不是本类。改人数：`BehaviourDescriptor.NbSoldatInGroupeCombat`，不是本类。

**不要做**：不要往本类加 `Tag`/`TagIndex`/`Angle*`/`VitesseRotation`/`UnitIdleManagerDescriptor`/`OwnerTurn…`（未声明，校验拒绝）；不要把 `NbFX` 改成 2；不要给 index 0 编 `TargetPositionTurret1`；不要直接改共享的 `#47437/#18532/#81340`；不要用 `core/deep_clone.py` 克隆步兵单位（见坑 9）。

**CLI/代码注意**：`UNIT_AUTHORING_GUIDE.md` 里只登记了 `tturrettwoaxisdescriptor_53659` 等别名，**没有** `tturretinfanteriedescriptor_*` 别名；按对象 id 操作。`core/unit_editor.py clone-module ...` 接受对象 id/别名，克隆本类后还要逐个 clone 挂载与弹药（本类/挂载都不在 `deep_clone.CLONE_CLASSES` 里，整单位深克隆会漏）。

## 6. 坑（Pitfalls）

1. **不是真炮塔**：744 个实例只有 4 个声明属性，无 Tag/TagIndex、无 Angle*/VitesseRotation、无 UnitIdleManager、无 OwnerTurn。写入会被校验为未声明字段或忽略；步兵转身/射界不在本类。
2. **0 共享、严格 1:1**：744 座各 1 条入边；1326 个挂载各 1 条入边。改一个班必须克隆 TTI→挂载→弹药（改命中再克隆 HitRollRule）；不要原址改。
3. **`NbFX` 恒 1**：不是挂载数/枪管数/模型数。582 座有 2 挂载也全是 1；照模板保持 1（TTI-T2 验证）。
4. **物理名对只有 223/744（30%）**，全在 2 塔单位 index 1，值只 `TargetPositionTurret2`/`FlyingTimeAndHit2`，成对。没有 index 0/2 先例；步兵 Action 子树 0 个 `TFiringHappening`——不要靠它调命中点/瞄准（TTI-T3）。
5. **EffectTag 后缀 N → `[weapon,N]`**（不是首段 `weapon_effet_tagN`）：230 单位完全相等、142 单位只子集、0 反例；改 EffectTag 数字前先看 GroupeCombat 两个模板里是否有该键。N2 缺 102 条中 100 条是导弹（含 Milan）；无 action 的挂载为何存在未知。
6. **步兵没有 `ApparenceModel`（372/372）**：不要套 T-34 的 `[weapon_effet_tagN,tir|tir_c,槽号]` 三键规则；步兵是 `[weapon,N]` 两键。`GroupDepiction` 372 个全无 Actions（#81340 空模型）。
7. **武器模型不在本类**：加挂载不会自动多出模型/枪口；换模型/动作要去 `TWeaponModelHolder` 的 `GfxWeaponModel`/`GfxSecondaryWeaponModel` 及其模板。
8. **兵员数不在本类**：`BehaviourDescriptor.NbSoldatInGroupeCombat`（2:79、5:85、10:172、15:36），与 TTI 数 1/2/3、挂载数无固定对应。
9. **不要用 `core/deep_clone.py` 深克隆步兵单位**：`CLONE_CLASSES`（第 19–32 行）不含 `TTurretInfanterieDescriptor`、`TGroupeCombatModuleDescriptor`、`TWeaponModelHolder`；克隆 manager 的 `TurretDescriptorList` 仍指原 TTI（其挂载/弹药也不会被遍历）。用 `/unit` 逐层或扩 CLONE_CLASSES（TTI-T8）。
10. **共享件**：`GfxPorteur #47437`、`GfxPorteurGhost #18532`、GroupDepiction 模板 `#81340` 都被 372 个单位共用；不要就地改。372 个 BehaviourDescriptor / holder / GfxWeaponModel 各自不同；GfxSecondaryWeaponModel 370 个有（2 个 SOLO 无），也各自不同。GroupeCombat selector 共 372 个，`Selection` 全指共享 `#34407`（Condition `#47302`，ParamId11=1）。
11. **别按 TTI 下标当库存/编号**：本类没有 TagIndex；备弹走挂载 `SalvoStockIndex`（未写=0 有 738、1 有 377、2 有 211）→ manager.Salves[29]；372 个步兵 manager 的 `SalvoIsMainSalvo` 全 False、无 `HasMainSalvo`；正池数 1:2、2:180、3:190。
12. **座数 1/2/3 都存在**：368 个 2 座，2 个 SOLO 1 座，2 个 Soldat_US_* 3 座。追加第 3 座有先例但无多挂载的 3 座；不要随便删/并座，武器显示顺序与 TTI 分组/数组顺序的关系未验证（TTI-T5/T6）。
13. **不要从 T-34 复制 `TTurretTwoAxisDescriptor` 当步兵炮塔**：多出的 9 个字段在步兵链无对应外观算子/动作键；换炮塔机制要换成本类模板并同步 GroupeCombat 模板（TTI-T7）。

## 7. 证据（可复核）

- **实例/属性**：schema_reference.json → 744 objects、4 props、used 744/744/223/223；本轮 `core/ndf.py` 重算一致。class_id 145，prop id 823–826；id 47432–55057。属性集合 521 个两字段、223 个四字段（0 单边、0 未声明）；`NbFX` 744/744=1。
- **入边**：126,019 对象全量引用扫描 → 指向 744 个 TTI 的 744 条全部来自 `TWeaponManagerModuleDescriptor.TurretDescriptorList`，每 TTI 1 次；372 个 manager（368×2、2×1、2×3），全纯 Infanterie。全库 2008 manager 中混类 141 个，无 Infanterie 混类。
- **单位**：manager→unit 1:1（2008/2008）；含 TTI 的 372 单位 == 有 GroupeCombat 372 == 无 ApparenceModel 372（三集合相等）；全 UnitMovingType=1、Category=3；Factory 6:294 / 10:55 / 3:23。
- **GroupeCombat**：372 个 `TGroupeCombatModuleDescriptor`，9 字段全填；372 个 selector（Default 全指，Selection 全 #34407）；GfxPorteur→#47437 ×372、GfxPorteurGhost→#18532 ×372、BehaviourDescriptor 372 个不同、GfxWeaponModels 372 个不同。372 个 `TWeaponModelHolder`：GfxWeaponModel 372、GfxSecondaryWeaponModel 370、GroupDepiction 372（模板全 #81340）；GfxWeaponModel 372 模板不同、Secondary 370 不同。BehaviourDescriptor `NbSoldatInGroupeCombat`：2:79、5:85、10:172、15:36。
- **出边/挂载**：长度 1:162、2:582 → 1326 个不同挂载、各 1 入边；填充 `Ammunition` 1326、`EffectTag` 1326、`TirEnMouvement` 865、`SalvoStockIndex` 588（1:377/2:211；未写=0 738）、`ForInterface` 588 且与有效 stock 100% 相同、`TirContinu` 229、`AnimateOnlyOneSoldier` 584；EffectTag：tag1 372、tag3 370、tag2 344、tag4 239、tag5 1。
- **备弹**：372 个 manager 的 Salves 全 29 项；正池数 1:2、2:180、3:190；所有 effective stock 均落 >0 槽；SalvoIsMainSalvo 全 F×4，无 HasMainSalvo。
- **Actions**：GfxWeaponModel 1152 键 / 372 模板 + GfxSecondary 1150 键 / 370 模板 + GroupDepiction 0 = 2302 键；全部 2 段 `['weapon',N]`（N 1..5）；去重 107 个 action 值（106 TComposite + 1 TSequencing #99034）；递归去重 508 对象，0 TFiringHappening；SousMobile 去重 3 个。按单位 action 键数：0:1、1:11、2:103、3:93、4:164。
- **后缀映射**：230 单位完全相等、142 严格子集、0 超集；每后缀覆盖（挂载/有键单位）1:372/326、2:344/242、3:370/366、4:239/217、5:1/1；缺失：N1 46、N2 102、N3 4、N4 22；后缀 1 全无 Arme 且 372/372 TirEnMouvement、后缀 2 全 344 OneSoldier（100 导弹）、后缀 4 208/239 TirContinu。
- **物理名**：223 个有值全 `TargetPositionTurret2`+`FlyingTimeAndHit2`（成对）；全在 2 塔单位第 2 座（2 挂载 183/216、1 挂载 40/152；合计 223/368）；index0/index2 无。全库字符串扫描的引用者仅 TTA/TTI/TTUnit 的字段与 TFiringHappening（161 个带任一 Target 名、21 个 Turret2）；372 个步兵单位 action 子树可达 TFiringHappening=0。
- **旧口径/前档校正**：
  1. `TMountedWeaponDescriptor.md` 说 1,326 个步兵挂载“0 匹配”Actions 首段 → 首段确实是 `weapon`，但第二段 N 与 EffectTag 后缀有 230/372 完全相等、142 子集、0 反例。
  2. 旧“3 条模板 2302 次”略不准确：只有 GfxWeaponModel（1152）+ GfxSecondaryWeaponModel（1150）有 Actions，GroupDepiction 372 个全无；2302=1152+1150。
  3. 旧 01-weapons“‘346/372 后缀恰为 1..n’”不成立：后缀集合为 {1,2,3,4}:213、{1,2,3}:131、{1,3,4}:25、{1}:2、{1,3,4,5}:1，且顺序打乱（210 个单位是 1,3,2,4）。
  4. 旧“步兵整体转身所以无射界”是结构推断，未实测（本类确实没有射界字段）。
- **样本链 id**：见 §4（全部来自 everything.ndfbin 直接读取）。
- **工具检查**：`core/deep_clone.py` CLONE_CLASSES 缺 TTI/GroupeCombat/TWeaponModelHolder（静态代码 + 遍历逻辑检查）。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | 改法（都在复制品上） | 预期 / 判读 |
|---|---|---|
| **TTI-T1**（旧 E14） | 复制 `Unit_CHI_85_Riflemen`；克隆 TTI `#48543`，列表从 `[#61444,#61445]` 减为 `[#61444]`（删 HEAT 挂载 #61445）；#48542 保持。开火看武器卡 | 对应武器条目/开火能力消失，其余 3 条仍在 → 验证“武器组容器”。若仍有 4 条/仍能开火，另有入口 |
| **TTI-T2** | 复制 CHI_85_Riflemen，克隆 `#48543`；A: `NbFX` 1→4；B: 删 `NbFX`；C: 保持 1 对照。4 条武器开火 | 若 NbFX 只是占位：A/B 无变化；若仍作 FX 槽数：A 启用额外槽/B 无 FX 或报错 → 判定是否被读 |
| **TTI-T3** | 复制 CHI_85_Riflemen，克隆 `#48543`；A: 删物理名两字段；B: 改 `TargetPositionTurret9`/`FlyingTimeAndHit9`；C: 改 `…Turret1`/`…Hit1`；对照无名的 #48542。开火看枪口位置/命中位置/特效 | 预期三组无可观察差异（当前无 TFiringHappening/无消费者）→ 遗留/占位；若改变→引擎按名读取，需另定语义 |
| **TTI-T4** | 复制 `Unit_ANZ_MILAN`（actions 只有 1,3；#59663 tag2 是 Milan）。A: 克隆 #59663 把 tag2→tag4（无 [weapon,4]），看导弹开火动画/特效；B: 克隆模板 #81635/#81636 把 [weapon,3]→[weapon,4]，再把 #59662 tag3→tag4，看动作是否跟随；C: 克隆 CHI_85_Riflemen 的 #61442，tag1→tag4（模板有 4） | 预期验证“后缀 N→Actions 第二段 N”：A 无对应键→无表现/回退；B 动作随键；C 播 MG 动作或错位 |
| **TTI-T5** | 复制 CHI_85_Riflemen；克隆 #48542 得第三座，追加到新 manager.TurretDescriptorList（3 座），挂克隆的 #61442（tag1）；按需改 Salves。看 4 条原武器/新武器/卡面 | 原版有 3 座（Soldat_US_*），结构应可运行；若新武器能打→座数不硬编码 2；否则记录限制 |
| **TTI-T6** | 复制 CHI_85_Riflemen；克隆 #48543 与挂载 #61444(tag2,ammo #82685)；把 #61444 从 #48543 列表移到 #48542 列表（#48542 变 3 项，#48543 只剩 #61445）。不改 Salves/弹药。观察 4 条武器/卡面顺序与分组 | 若 TTI 只是容器、顺序即卡面/开火顺序：4 条仍可用、分组/顺序可能变；若组身份绑 index：出错。界定“武器组”边界 |
| **TTI-T7** | 结构边界/校验：复制 CHI_85_Riflemen，克隆 #48542；A: 分别加 `Tag='tourelle1'`、`TagIndex=1`、`AngleRotationMax=0.523599`、`OwnerTurnHisChassisVerticallyToAttack=True` 各一组；B: 换成 `TTurretTwoAxisDescriptor` 克隆接回 manager。重打包/校验/启动 | 预期 A 被报“未声明字段”或忽略；B 能装载但 GroupeCombat 模型/动作不匹配，可能外观/射界异常。仅确认领域边界，不建议照做 |
| **TTI-T8** | 静态/读回（非游戏）：对步兵单位副本调用 `core/deep_clone.py`（或读 CLONE_CLASSES），读回新 manager.TurretDescriptorList 是否仍指原 TTI；对比手写展开克隆 TTI→挂载→弹药 | 按代码阅读预期：仍指原 TTI（CLONE_CLASSES 无 TTI/GroupeCombat/TWeaponModelHolder）→ 必须逐层克隆或扩集合 |

> 以上**均未执行**：子 Agent 不启动游戏。建议按 `docs/modules/EXPERIMENT_LOG.md` 的统一测试通道执行并回填。

## 9. 未决问题

1. **`NbFX` 在步兵路径的作用**：恒 1、动作键无 FX 槽号（两段 `[weapon,N]`），是必填占位还是仍有引擎用途？需 TTI-T2/反汇编。
2. **223 个物理名对的消费者与挑选规则**：数量为何是 223？全在 2 塔单位的第 2 座，但为什么不是全部第 2 座？导弹/挂载数/action 键/是否 2 塔都不能完全解释；步兵 action 子树无 TFiringHappening。是引擎通用读取还是遗留拷贝？需 TTI-T3。
3. **EffectTag 后缀→`[weapon,N]` 的引擎消费**：只是数据相关还是硬匹配？Milan 这种缺 `[weapon,2]` 的导弹挂载开火时动画/特效如何？`TirContinu` 在步兵没有 tir/tir_c 两套键时如何生效？N=5 是什么角色（仅 Unit_Senke）？需 TTI-T4。
4. **座数 1/2/3 的划分规则**：为什么 2 个 SOLO 单兵单位只 1 座、2 个 Soldat_US_* 用 3 座、其余 368 个 2 座？与兵员数/模型/槽位的关系未解；3 座+多挂载是否可用未知（TTI-T5）。
5. **步兵 action 的运行时表现**：22 个 `TActionDescriptorLaunchEffetOnSousMobile` 的 SousMobile 只有 `Fx_Tir_01`/`Fx_Tir_02`/`Bip01 L Hand`；谁决定读哪个？GfxWeaponModel（clone）vs GfxSecondaryWeaponModel（sergeant）如何选人/模型？`TWeaponModelHolder` 的 4 个字段（含 DefaultMultiRenderTypeMaterialPack）未测。
6. **步兵没有 ApparenceModel 的原因**：连 dummy 也不挂，模型全在 GroupeCombat；GroupDepiction 共享的 Rien 空模型是否等于“无组外观”；步兵的命中/靶点物理属性是否因此走不同 target 路径，未查。
7. **为什么写成 `…Turret2`**（第 2 座）而不是 `…Turret1`（第 1 座）：是照抄 T-34 第二炮塔（tourelle2）模板，还是引擎把副武器/组长模型当“炮塔 2”？英文社区只见车辆例子（rd_mod 的 TargetPositionTurret3），没有步兵说明。
8. **换类是否可行**（TTI→TwoAxis/Unit 克隆，TTI-T7）：外观算子、动作键、射界是否能工作未验证。
9. **SOLO 单位缺 GfxSecondaryWeaponModel 是否合法**（引擎回退主模板？）还是半成品数据；能否当“单兵模板”用未验证。

## 10. 来源

**仓库内（已读）**

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案规格）、§3（只写本类档案）
- [UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md)（无本类别名；克隆/校验语法；`tturrettwoaxisdescriptor_53659` 等）
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §5.1 L513–522（步兵无 MainApparenceController：GroupeCombat→GfxWeaponModels→TWeaponModelHolder）
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L293、[NDF_WEAPONS.md](../../NDF_WEAPONS.md) L244–255/L333（旧速查）
- [01-weapons.md](../01-weapons.md) §TTurretInfanterieDescriptor（旧浅层档 + E14）
- [06-misc.md](../06-misc.md) §TGroupeCombatModuleDescriptor
- [TTurretTwoAxisDescriptor.md](TTurretTwoAxisDescriptor.md) §2.1 D/E/F（Tag/TagIndex、NbFX=FX 槽、物理名 ↔ TFiringHappening）、§4 T-34 链
- [TMountedWeaponDescriptor.md](TMountedWeaponDescriptor.md) §5.1/§5.2/§11（1,326 步兵挂载；旧“0 匹配”口径）
- [TWeaponManagerModuleDescriptor.md](TWeaponManagerModuleDescriptor.md)
- [schema_reference.json](../../../data/reports/schema_reference.json) → `TTurretInfanterieDescriptor`

**社区/外部**

- WGRD Mod Toolkit（本地存档）：[mounts-loadouts.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md)（NbFX = “Number of existing muzzle/effect positions used”；Angle*/Vitesse 是双轴专用；TirEnMouvement/TirContinu/AnimateOnlyOneSoldier 说明）、[values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)（Unset≠zero/false）、[weapons.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md)、[units.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md)。**Toolkit 没有 TTurretInfanterieDescriptor 专门条目**。
- [TK3600's cheat sheets（WGRD modding wiki，2021-09-23，已抓全文）](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)：`where is infantry firing effect? GroupeCombat > TGroupeCombatModuleDescriptor > GfxWeaponModels. GfxWeaponModel is for the clones, GfxSecondaryWeaponModel is for the Sergeant. Actions > (4 effects) 1 is for primary rifle, 2 is for AT, 3 is for CQC primary, 4 is for MG`（来源：[GitHub Wiki](https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki)）
- [Modding guide wargame red dragon（Google Docs；搜索摘要，直接抓取超时）](https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic)：`Rifles are normally in the first TTurretInfantrieDiscriptor`（拼写原文）。
- rd_mod：[DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) §4（744 TTI、372 GroupeCombat）；[missile.md](../../../archive/research/rd_mod-src/missile.md)（约 L447：TargetPositionTurret3/FlyingTimeAndHit3 同时写炮塔和 TFiringHappening）；[aps.py](../../../archive/research/rd_mod-src/development/tools/runtime/weapon_targets/aps.py) L54–58/L94、[verify_data.py](../../../archive/research/rd_mod-src/development/tools/runtime/weapon_targets/verify_data.py) L178–182（`TargetPositionTurret{index}`/`FlyingTimeAndHit{index}` 配对；炮塔与 TFiringHappening 必须相等）。
- ResidentMario/wargame-data notebooks（旧数据里能看到 TTurretInfanterieDescriptor / TurretOne/Two/Three 列，未给字段语义）— <https://github.com/ResidentMario/wargame-data>
- 搜过但未找到针对性资料的关键词：`TTurretInfanterieDescriptor`、`TTurretInfanterie`、`MountedWeaponDescriptorList` infantry、`GroupeCombat` modding、`weapon_effet_tag` infantry、`TargetPositionPhysicalPropertyName`、`FlyingTimeAndHitPhysicalPropertyName`、`NbFX` infantry。WGRD Mod Toolkit 无本类条目；WARNO Data Dictionary 无同名类。

**数据**

- `data/ndf/everything.ndfbin`：126,019 对象 / 375 类 / 1,996 props（`core/ndf.py` 解析）；本轮只读脚本放 `%TEMP%`（`tti_probe*.py`、`tti_global*.py`、`tti_named2.py`、`tti_actions*.py`、`tti_mountstats.py` 等），不入仓库。
