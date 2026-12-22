# TLinkTeamModuleDescriptor · 队伍链接（LinkTeam）模块表（深度档案）

> 状态：`needs_test`（静态 / 文档 / EXE 研究完成，未进游戏；rd_mod 旁证单列） · 置信度：**确定（结构）**，运行期“队伍归属”读法有 rd_mod 实测/反汇编旁证 · 作者：`deep-linkteam` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性；本类 class_id=85）全库重算 + `data/reports/schema_reference.json` + 仓库文档 + rd_mod 归档 + EXE strings / RTTI + 社区搜索。
> **没有启动游戏；下文 §12 tests 全部是待执行规格（not_run）。**

---

## 0. 一句话

**`Modules['LinkTeam']` 的直挂无参模块**：唯一属性 `ControllerName`，把实体接到运行期 `TLinkTeamModule` 所持的 **gameplay team 实体 UID**。全库只有 3 个共享实例：普通单位 `#20864`（2,587 处）、火焰实体 `#47338`（8 处）、烟幕实体 `#81205`（14 处）。**不是编队 / 链式齐射开关，没有数值可调。**

- 3 个实例、**1 个声明属性**（`ControllerName`，3/3 填充）；3 个实例 → **0 条出边**、**2,609 条入边**（2,587 + 8 + 14）。
- 全部直挂（没有 `TModuleSelector` / 没有 `Default` / 没有条件过滤）；3 个实例都没有 `_ShortDatabaseName`、`ClassNameForDebug`、`DescriptorId`。
- 覆盖：**2,204/2,204 个 `TUniteAuSolDescriptor`**（全部普通兵卡）都用 `#20864`；`TUniteDescriptor` 2,641 个中 **405 个**有 LinkTeam = 360 `Missile_*` + 23 `Building_FOB_*` + 8 `Fire_*` + 14 `Smoke_*`。

---

## 1. 它做什么：纠偏——不是“编队”，是“队伍归属”

旧浅层文档（`05-identity-logic.md` L99–112）按名字把它译成“编队链接”，并推测是“编队 / 链式编组的无参占位”。**数据 + rd_mod 运行时代码不支持这个读法**：

- NDF 375 个类名、1,996 个属性名和全部字符串里，**没有 `Chain`**（类/字段/字符串均 0 命中）；本类也没有任何与队形/编组相关的数值或引用。
- 运行期 `TLinkTeamModule`（vtable `0x199cb64`）的 **`+0x10` 是 gameplay team 实体 UID**。引擎用逻辑键 `0x1C`(LinkTeam) 找这个模块；新建实体时要把这个 UID 作为 **property 3 / scope -1** 传入（不是 team 指针，不是 player index）。rd_mod FPV 漏传时，兵牌选择在 **131B43A** 崩溃（UI 队伍查找跟随 UID 0 读 `0x2B`，131B407）；从猎人 LinkTeam `+0x10` 复制队伍 UID、同时给 company 和 unit 后，**已通过选择实测**。
- 所以 `LinkTeam` 的“Team”是 **gameplay team（队伍/阵营归属）**，不是“编队/舰队”。本类就是“给这个实体挂上队伍链接”的 controller 分派占位。`DATA_MODEL.md` L83 的“编队”也只是旧的按名猜测。

```text
TUniteAuSolDescriptor / TUniteDescriptor .Modules['LinkTeam']   （MapList 直挂，无 selector）
  └─ TLinkTeamModuleDescriptor #20864  { ControllerName = "LinkTeamController" }
        └─ 0 条 ObjectReference 出边；引擎按 ControllerName 实例化运行期 TLinkTeamModule (vtable 0x199cb64)
              └─ +0x10 = gameplay team 实体 UID
                    → 新建/派生实体时要作为创建属性 3 / scope -1 传入（company 与 unit 都要）
                    → 缺失：逻辑队伍 UID = 0 → UI 队伍查找 / 兵牌选择崩溃（131B43A / 131B407）
```

**三个 controller 各给谁用（一句话）**

| ControllerName | 实例 | 给谁用 | 数量 |
|---|---:|---|---:|
| `LinkTeamController` | `#20864` | 普通兵卡（全部 `TUniteAuSolDescriptor`）+ 导弹飞行实体 `Missile_*` + 可部署建筑 `Building_FOB_*` | 2,204 + 360 + 23 = **2,587** |
| `FireLinkTeamController` | `#47338` | 火焰 / 燃烧区域实体 `Fire_*`（`FireModule` 那一族） | **8** |
| `SmokeLinkTeamController` | `#81205` | 烟幕实体 `Smoke_*`（`SmokeModule` 那一族） | **14** |

---

## 2. 3 个实例：全部字段值、selector、覆盖

| id | 全部字段（唯一） | NDF string idx | 入边 | 覆盖 | 槽位（0 基） |
|---:|---|---:|---:|---|---|
| **20864** | `ControllerName = "LinkTeamController"` | 10424 | 2,587 | 2,204 `TUniteAuSolDescriptor` + 360 `Missile_*` + 23 `Building_FOB_*` | Unit=6 / Missile=3 / FOB=4 |
| **47338** | `ControllerName = "FireLinkTeamController"` | 15241 | 8 | 8 `Fire_*`（全 `TUniteDescriptor`） | Fire=2 |
| **81205** | `ControllerName = "SmokeLinkTeamController"` | 20240 | 14 | 14 `Smoke_*`（全 `TUniteDescriptor`） | Smoke=1 |

- **每个实例只有 1 个属性**、值就是上表那个字符串；没有隐藏字段，没有 `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId`，`top` 标志均为 `False`，出边 0。
- **selector：没有。** 3 个实例的入边 100% 是父对象的 `Modules['LinkTeam']` 直挂引用，0 条来自 `TModuleSelector.Default` 或 `TModuleSelectorFilter.Descriptor`；全库 33 种 `TModuleSelector.ControllerName` 里**没有** LinkTeam*/FireLinkTeam*/SmokeLinkTeam*。NDF 的 Key 名是 `LinkTeam`（字符串下标 5936），不是类名的一部分。
- **3 个值在全库 ControllerName 中各自只出现 1 次**（74 种 ControllerName 总计），就是这 3 个实例；没有其它类、选择器复用它们。
- 覆盖单位名单见 **§6 / 附录 A**。2,204 个 `TUniteAuSolDescriptor` 的名单不逐一列（= 全库该类的全部对象）；Fire / Smoke / FOB / Missile 全名单在附录。

---

## 3. 声明属性（全部 1 个）

| 属性 | 类型 | 含义 / 用法 | 典型值（实测） |
|---|---|---|---|
| **`ControllerName`** | `TableString` | 模块控制器名，决定这条 LinkTeam 用哪个 controller 工厂实例化 `TLinkTeamModule`。三个值各对应一个共享单例。字符串是内联载荷（不是引用）。 | `LinkTeamController`（#20864，2,587 处）/ `FireLinkTeamController`（#47338，8 处）/ `SmokeLinkTeamController`（#81205，14 处）。3/3 填充。 |

**不属于本类的字段 / 不是字段的东西**

| 名字 | 实际所在 | 说明 |
|---|---|---|
| `LinkTeam` | 父对象 `Modules` 的 MapList **key** | 不是本类属性；本类对象内部没有这个字段 |
| 队伍 UID / team | 运行期 `TLinkTeamModule` 的 `+0x10` | 引擎初始化时从创建属性 3 发布；NDF 里不能写 |
| `_ShortDatabaseName` / `DescriptorId` / `ClassNameForDebug` | 不存在于本类 3 个实例 | 不要为“补全”而加 |

**没有数值**：无半径、无范围、无队伍数、无编组上限。能改的 NDF 侧只有 `ControllerName`、换引用、或加/删整个槽。

---

## 4. 引用关系（2,609 条入边 / 0 出边）

### 4.1 出边

**0 条**。唯一属性 ControllerName 是内联 TableString；无任何 ObjectReference 出边。

### 4.2 入边（全库 126,019 对象的所有属性递归扫描，含 List / Map / MapList）

| 来源类 | 来源字段 / 槽（0 基） | 目标 | 条数 |
|---|---|---|---:|
| `TUniteAuSolDescriptor` | `Modules['LinkTeam']`（索引 **6**） | `#20864` | **2,204** |
| `TUniteDescriptor` | `Modules['LinkTeam']`（索引 **3**，`Missile_*`） | `#20864` | **360** |
| `TUniteDescriptor` | `Modules['LinkTeam']`（索引 **4**，`Building_FOB_*`） | `#20864` | **23** |
| `TUniteDescriptor` | `Modules['LinkTeam']`（索引 **2**，`Fire_*`） | `#47338` | **8** |
| `TUniteDescriptor` | `Modules['LinkTeam']`（索引 **1**，`Smoke_*`） | `#81205` | **14** |
| `TModuleSelector.Default` / `.Filter.Descriptor` / 其它类 | — | — | **0** |
| **合计** |  |  | **2,609** |

- 每个实例的入边 = `#20864` 2,587、`#47338` 8、`#81205` 14；3 个都非孤儿，无多重出边（本类就没有出边）。
- 2,609 = 2,204 个 `TUniteAuSolDescriptor`（每单位恰 1 次）+ 405 个 `TUniteDescriptor`（每个恰 1 次）。
- 入边 **只有** `Modules['LinkTeam']` 一个路径；没有 `TModuleSelector` 指向本类。

### 4.3 `TUniteDescriptor` 的 2,641 个怎么分

```text
TUniteDescriptor 2,641
├─ 2,227  Company_*                        无 LinkTeam
├─   405  有 LinkTeam
│    ├─ 360  Missile_*          → #20864   Modules[3].LinkTeam
│    ├─  23  Building_FOB_*     → #20864   Modules[4].LinkTeam   （= PlayableUnits[2202..2224]）
│    ├─   8  Fire_*             → #47338   Modules[2].LinkTeam
│    └─  14  Smoke_*            → #81205   Modules[1].LinkTeam
└─     9  其它（无 LinkTeam）: BatimentGhost #114233, UniteGhost #114236, WargameGroup #114246,
           FakeTargetInGeoDB #114260, VictoryPoint #114261, FakeTargetForShowRoom #115169,
           WargameFireForTestIA #115171, WargameSmokeForTestIA #115176, FireWithHighSpreadProba #115188
```

### 4.4 `TUniteAuSolDescriptor` 的 2,204 个（覆盖 profile）

- **2,204 / 2,204 都有** 且都只引用 `#20864`，全部在 `Modules[6]`，无例外。
- UnitMovingType（1 步、2、3 轮、5 履带、6 直升/固定翼、7 轮式两栖、8 履带两栖、9 舰；**无 4**）：
  `1=372, 2=49, 3=293, 5=516, 6=541, 7=143, 8=258, 9=32`。
- Factory（兵种分类）：`3=218, 6=294, 7=264, 8=398, 9=232, 10=243, 11=167, 12=65, 13=323`。
- 模块槽数 24–28：`24=402, 25=1003, 26=392, 27=395, 28=12`。
- 但其中 **2 个不在 `TAllUnits.PlayableUnits`**：`Unit_HEMTT_E3 #113400`、`Unit_Mirage_IIIE2Z_SA #113417`（与 CompanyUnit 档案里的两个异常一致）。“有 LinkTeam” ≠ “一定可部署”。

### 4.5 `PlayableUnits` 计数

`TAllUnits #18632.PlayableUnits` 共 **2,225** = 2,202 个 `TUniteAuSolDescriptor` + **23 个 `Building_FOB_*`**。360 Missile + 8 Fire + 14 Smoke 不在此列。

---

## 5. T-34 链（逐 id）

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor, 25 个 Modules 项)
  └─ Modules[6]  key="LinkTeam"  →  #20864  TLinkTeamModuleDescriptor
        └─ ControllerName = "LinkTeamController"
        （直挂；无 TModuleSelector、无 Default；无出边）
```

- 0 基第 6 项 / **1 基第 7 项**（与 `05-identity-logic.md`、`UNIT_AUTHORING_GUIDE.md` 第 7 条一致）。
- 同一个 `#20864` 也被 `Unit_T34B #19913`、`Unit_T34_85M1 #19915` 的 `Modules[6]` 引用。
- `#20864` 的 2,587 个持有者 = 2,204 个 `TUniteAuSolDescriptor` + 383 个 `TUniteDescriptor`（360 Missile + 23 FOB）。
- T-34 的 25 槽里只有 `#20864` 这一个 LinkTeam 实例；没有参数、没有 selector。

---

## 6. Fire / Smoke / Missile / FOB 各是谁 + controller 家族

### 6.1 三套实体各自整套 controller 都带前缀

不是只有一个 LinkTeam 变体。以 `Fire_Incendie #34434` / `Smoke_Fumi152mm #94132` 为例：

| 槽 | Fire_Incendie | Smoke_Fumi152mm |
|---|---|---|
| TypeUnit | `FireTypeUnitController` | `SmokeTypeUnitController` |
| Position | `FirePositionController` | `SmokePositionController` |
| **LinkTeam** | **`FireLinkTeamController`** | **`SmokeLinkTeamController`** |
| Fire/Smoke | `FireController` | `SmokeController` |
| ApparenceModel | `FireApparenceController` | `SmokeApparenceController` |
| FxModule | `FireFxController` | `SmokeFxController` |

全库 ControllerName 计数（含测试体）：`FireTypeUnit 10, FirePosition 8, FireLinkTeam 1, Fire 10, FireApparence 9, FireFx 1`；`SmokeTypeUnit 15, SmokePosition 10, SmokeLinkTeam 1, Smoke 12, SmokeApparence 15, SmokeFx 1`。Fire/Smoke 的 LinkTeam 单例属于这两个家族，**不是给普通单位用的**。

### 6.2 四组实体的形状

| 组 | 数量 | 类 | 模块槽（关键） | 被谁引用（除本类模块外） |
|---|---:|---|---|---|
| `Fire_*` | 8 | `TUniteDescriptor` | 6 槽：TypeUnit, Position, LinkTeam, FireModule, ApparenceModel, FxModule | `TAmmunition.FireDescriptor` 567 条（5 个目标）；`TFireModuleDescriptor.OverridenSpreadDescriptor` 4 条 |
| `Smoke_*` | 14 | `TUniteDescriptor` | 10 个 6 槽（含 FxModule）；4 个 5 槽（无 FxModule：59029/108760/108802/109801） | `TAmmunition.SmokeDescriptor` 75 条 + `TFireModuleDescriptor.SmokeDescriptor` 6 条（81 条、13 个目标；FumiTest1 未被引用） |
| `Missile_*` | 360 | `TUniteDescriptor` | 328 个 8 槽（…GuidedMissile, MouvementHandler）；32 个多 Damage（9 槽） | `TAmmunition.MissileDescriptor` 360 条（1:1，每个目标 1 条）；`ShowInMenu` 全 False，无 CompanyUnit |
| `Building_FOB_*` | 23 | `TUniteDescriptor` | 23 槽完整兵卡（含 CompanyUnit、StateEngine、Building、Supply…） | `PlayableUnits[2202..2224]`；`TLimitationPerUnit.Descriptor` 56、`TUnitSpawnInfos.Descriptor` 5、… |

- **405 个带 LinkTeam 的 TUniteDescriptor 不是 405 个兵卡**：只有 23 个 FOB 在 `PlayableUnits`。360 Missile + 8 Fire + 14 Smoke 是弹药运行时实体，**不要**加进 `PlayableUnits`。
- **不是凡 Fire_*/Smoke_* 都带 LinkTeam**：`WargameFireForTestIA #115171`、`WargameSmokeForTestIA #115176`、`FireWithHighSpreadProba #115188` 这三个 `TUniteDescriptor` 用 Fire*/Smoke* controller，却**没有** LinkTeam 槽（由测试链引用）。原版这 3 个是不可选测试体；是否“无队伍”另说（§13）。
- FOB 的 LinkTeam 也是 `#20864`，所以 `#20864` 的 383 个 TUniteDescriptor = 360 Missile + 23 FOB。

---

## 7. 怎么用 / 怎么改（推荐顺序）

1. **读链**：`Unit_T34_85M #19914` → `Modules[6].LinkTeam`（1 基第 7）→ `TLinkTeamModuleDescriptor #20864` → `ControllerName='LinkTeamController'`。直挂、无 selector；值本身就是本类实例。
2. **克隆普通单位**：原样沿用 `#20864`。它是**设计上的共享单例**（2,587 个持有者），不需要为新单位复制/新建；不要原地改它。
3. **确需换 controller**：`clone #20864` → 只改新对象的 `ControllerName`（3 个已知值之一）→ 只把目标单位的 `Modules['LinkTeam']` 指向 clone。**绝不能原地改** `#20864` / `#47338` / `#81205`（会同时改 2,587 / 8 / 14 个持有者）。跨族替换未测（LT-T1）。
4. **新建 `TUniteAuSolDescriptor`**：照抄同 archetype 单位的 Modules（全部 2,204 个都有 LinkTeam）。rd_mod 自建最小世界实体的先例：illumination marker 用 `TypeUnit + Position + LinkTeam(#20864) + Halo`（WorldIndex=0，游戏内实测能生成光环）；loitering/proxy 用 `Position + Flags + LinkTeam + Experience`。说明这个模块是“让实体成为有队伍的世界实体”的最小骨架之一。
5. **新建导弹/火焰/烟幕实体**：从对应 `Missile_*` / `Fire_*` / `Smoke_*` TUniteDescriptor 克隆，LinkTeam 保持 `#20864` / `#47338` / `#81205`，并保持整套 **Fire*/Smoke* controller 家族**；不要拿普通单位链路去替。
6. 只有 23 个 `Building_FOB_*` 是 `PlayableUnits` 里的可部署 TUniteDescriptor；Missile/Fire/Smoke 不要进 `PlayableUnits`。
7. **不建议删槽**：普通可选单位没有“无 LinkTeam”的原版样本；FPV 的崩溃证据指向“缺队伍 UID 会崩”（LT-T2）。3 个无 LinkTeam 的测试火/烟不可照抄。

---

## 8. 坑（14 条）

1. **共享单例，原地改 = 一大片**：`#20864` 2,587 个持有者、`#47338` 8 个、`#81205` 14 个。要改先 clone，再只改目标单位的 `Modules['LinkTeam']`。
2. **语义坑（最重要）**：不是“编队 / 链式齐射”。全库无 Chain；运行期 `+0x10` 是 gameplay team 实体 UID，FPV 漏传 → 兵牌选择 131B43A。旧 `05-identity-logic.md` / `DATA_MODEL.md` 的“编队”是按名猜。
3. **旧计数纠偏**：`#20864` 入边 **2,587**（2,204 + 383），不是 2,609；2,609 是 3 个实例总和。`TUniteDescriptor` 持 LinkTeam 的 405 个中 383 用 `#20864`、8 用 `#47338`、14 用 `#81205`。
4. **直挂 ≠ selector**：0 条 selector 入边；33 种 selector controller 里没有 LinkTeam*。不要包 `TModuleSelector`。
5. **没有隐藏字段**：只有 `ControllerName`；无 `_ShortDatabaseName`/`DescriptorId`/`ClassNameForDebug`、无出边、top=False。无半径/队伍数/上限。
6. **EXE 字符串带 `Name` 后缀**：`FireLinkTeamControllerName` (0x15a59ec)、`SmokeLinkTeamControllerName` (0x15a5c78)、`LinkTeamControllerName` (0x15a52f0)；NDF 写的是不带 `Name` 的 `LinkTeamController` / `FireLinkTeamController` / `SmokeLinkTeamController`。抄错会被当未知 controller。
7. **controller 要整套族配**：Fire_* 全 Fire*；Smoke_* 全 Smoke*。不要用普通 `#20864` 替 Fire/Smoke，反之亦然。
8. **不是所有火/烟都有 LinkTeam**：`WargameFireForTestIA #115171`、`WargameSmokeForTestIA #115176`、`FireWithHighSpreadProba #115188` 没有；不能外推“凡 Fire*/Smoke* 必带”。
9. **有 LinkTeam ≠ 可部署**：`PlayableUnits` 仅 2,202 个 TUniteAuSolDescriptor + 23 FOB；两个 TUniteAuSolDescriptor（`Unit_HEMTT_E3 #113400`、`Unit_Mirage_IIIE2Z_SA #113417`）不在里面仍在 LinkTeam 普查里。
10. **别混 `TLinkAllianceModuleDescriptor`**：另一类、1 个实例 `#114254`、`ControllerName='LinkAllianceController'`，被 2 个 `TModularUnitDescriptor` 的 `Modules['LinkAlliance']` 引用；不在 `LinkTeam` 槽。
11. **不要删普通单位的 LinkTeam**：FPV 已验证缺队伍 UID → UI 131B43A/131B407 崩；除非像 FPV 一样在运行时注入 property 3。原版没有“可选单位缺槽”的样本（LT-T2）。
12. **队伍 UID 不是 NDF 字段**：运行期 `TLinkTeamModule +0x10` 由引擎（AEA250）从创建属性 3 发布；NDF 只能选 ControllerName / 换引用 / 加删槽。
13. **槽位索引随实体类型变（0 基）**：Unit=6、FOB=4、Missile=3、Fire=2、Smoke=1。别按“固定第 7 槽”找所有实体。
14. **全量深拷贝会造出无意义副本**：若工具递归 clone，会把 `#20864` 也复制一份；原对象不受影响，但规范是保持共享引用 `#20864`（它没有 GUID/DescriptorId，不需导出登记）。

---

## 9. 数据证据（关键计数）

- **类**：`TLinkTeamModuleDescriptor` class_id=85，恰 **3** 个对象 `#20864` / `#47338` / `#81205`；`schema_reference.json` objects=3，props=`ControllerName` 3/3；`class_schema_all.json` property_count=1。每对象只有 1 个属性。
- **3 个值全库唯一**：74 种 ControllerName 中这三种各 1 次；NDF string idx 10424 / 15241 / 20240；`LinkTeam` 键名 5936。
- **入边**：2,587 + 8 + 14 = 2,609（全部来自 `Modules['LinkTeam']` 直挂；0 条 selector、0 条其它类）；**出边 0**。
- **`TUniteAuSolDescriptor`**：2,204 / 2,204 全部都有（槽 6），`UnitMovingType` 与 `Factory` 分布见 §4.4；2 个不在 PlayableUnits。
- **`TUniteDescriptor`**：2,641 = 2,227 Company（无）+ 405 有（360+23+8+14）+ 9 其它无。
- **`PlayableUnits`**：2,225 = 2,202 TUniteAuSolDescriptor + 23 FOB。
- **引用**：`TAmmunition.FireDescriptor` 567（5 个 Fire 目标）；`TAmmunition.SmokeDescriptor` 75 + `TFireModuleDescriptor.SmokeDescriptor` 6；`TAmmunition.MissileDescriptor` 360（1:1）。
- 旧文档（05-identity-logic.md）的 `#20864 → TUniteDescriptor 405` 应改为 **383**；其 `2,609` 是全类入边合计。

---

## 10. 运行时证据（rd_mod 已归档，非本档案 tests）+ EXE/RTTI

| 证据 | 内容 |
|---|---|
| `archive/research/rd_mod-src/fpv.md` L81、L152 | 兵牌选择 **131B43A** 崩溃的根因是缺 LinkTeam 逻辑队伍 ID；从猎人的 LinkTeam 模块 `+0x10` 复制队伍实体 UID，作为 property 3 / scope -1 给 company 和 unit 后“已通过选择实测”。 |
| `archive/research/rd_mod-src/development/docs/FPV.md` L30 | 1317CC0/B172D0 查逻辑键 **0x1C**（LinkTeam），不是 0x48（CompanyUnit）。缺 LinkTeam 时逻辑队伍 UID 为零，UI 解析队伍读其模块 `0x2B` 崩溃。AEA250 原生初始化读 property 3/scope -1。 |
| `.../tools/runtime/fpv/native_factory.h` L190–196、L225–227 | `module_by_vtable(unit, 0x199cb64)`；`field<unsigned>(+0x10)` = gameplay team entity UID；`== ~0u` 时放弃。注释：**不是 team 指针，不是 player index**。 |
| `.../illumination/native.h` L25–33；`.../weapon_targets/native.h` L40–47 | 同一 vtable / `+0x10` 取 team UID，再传 property 3。 |
| `.../illumination/build_data.py` L45–59；`loitering/build_data.py` L65–67；`weapon_targets/build_data.py` L98–109 | 自建最小世界实体保留/加入 `LinkTeam #20864`；illumination marker（TypeUnit+Position+LinkTeam+Halo）游戏内成功生成并清理光环。 |
| `archive/research/rd_mod-src/missile.md` L873–888 | 原生迫击炮弹体的 `TUniteDescriptor` 也含 LinkTeam；缺 property 3 时经验初始化崩于 C9B92F，改传源单位 LinkTeam UID 后正常。 |
| `.../development/logs/2026-12-07/smoke-self-resume.md` L73、L85 | 旁证 team 对象：`sipTTeam` vtable 0x1993D9C、队伍 ID +0x20、归属索引 +0x5C；`0xB3A3A0` 比较的是 `sipTTeam*`（不是队伍索引）。未直接验证它与本类 +0x10 的对应（LT-T4）。 |
| EXE strings：`WarGame3.exe` | `LinkTeamControllerName` 0x15a52f0、`FireLinkTeamControllerName` 0x15a59ec、`SmokeLinkTeamControllerName` 0x15a5c78；Fire*/Smoke* 两簇控制器名成族出现。`TLinkTeamModuleDescriptor` 0x15aa898。与 `data/orig/WarGame3.exe.orig` 同偏移同长（30,103,040 B）。 |
| RTTI `re_rtti.txt` L7202–7206 | `TLinkAllianceModuleDescriptor/TLinkAllianceModule`、`TLinkTeamModuleDescriptor/TLinkTeamModule`（IA@Eugen）；**没有** Fire/Smoke 专用 LinkTeam 类。 |
| 社区 3DM moddingSuite 帖（搜索摘要） | `LinkTeam : constant among all unit instances.` — 与“全 2,204 都用同一个 #20864”一致。原页抓取为空，仅凭摘要。 |
| 社区 TK3600 wiki cheatsheet | `world.ndfbin` 的 `TEuggamemoduleinstanceworldcontrollerdescriptor` 列全部 124 个 controller 类型（该表不在本库 375 类里）。 |

---

## 11. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json`；`data/schema/unit_schema/class_schema_all.json`。
- 旧参考：`docs/modules/05-identity-logic.md` L99–112（本档案纠偏）、`docs/modules/00-overview.md` L31、`docs/modules/NEEDS_USER.md` L99–103、`docs/modules/deep/TModuleSelector.md` L28/L146/L174、`docs/modules/deep/THaloModuleDescriptor.md` L246–253。
- 语法/单位：`docs/UNIT_AUTHORING_GUIDE.md` §3.2 L214、§3.3 L244、§5 L547；`docs/NDF_DATA_GRAMMAR.md` L231–255；`docs/UNIT_SCHEMA.md` L451。
- rd_mod：`fpv.md` L81/L152；`development/docs/FPV.md` L30；`development/tools/runtime/fpv/native_factory.h` L190–196/L225–227；`illumination/native.h` L25–34；`weapon_targets/native.h` L40–47；`illumination/build_data.py` L45–59；`loitering/build_data.py` L65–67；`weapon_targets/build_data.py` L98–109；`missile.md` L873–888；`development/logs/2026-12-07/smoke-self-resume.md` L73/L85（sipTTeam 旁证）；`development/docs/DATA_MODEL.md` L83（旧说法）。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L7202–7206。
- EXE：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（与 `data/orig/WarGame3.exe.orig` 同），上述字符串偏移。
- 社区搜索：3DM `https://bbs.3dmgame.com/thread-4176597-2-1.html`（搜索摘要 “LinkTeam : constant among all unit instances.”）；TK3600 wiki cheatsheet `https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets`；GitHub `https://github.com/RemiGC/moddingSuite`（源码树检查，无 LinkTeam 专有逻辑）。
- 无命中：WGRD-Mod-Toolkit docs **全目录** `team|link` 0 命中（units.md/decks.md 皆无）；web 搜 `TLinkTeamModuleDescriptor` / `FireLinkTeamController` / `SmokeLinkTeamController` 无有效资料；NDF 类名/字符串 `Chain` 0 命中。

---

## 12. 实验规格（全部 not_run，交 lead 的统一测试通道）

| id | status | 做什么 | 判据 / 预期 |
|---|---|---|---|
| **LT-T1** | not_run | 克隆 T-34 及私有链；clone `#20864`，ControllerName 改 `FireLinkTeamController` / `SmokeLinkTeamController`，只让新单位的 LinkTeam 指向 clone；对照原 `#20864`。进遭遇战：选兵牌、部署、移动、开火、被击毁、点单位。 | 若正常 → ControllerName 只是工厂分派；若未知 controller / 131B43A 选择崩 / 队伍色丢失 → Fire/Smoke 变体只能给同族实体。 |
| **LT-T2** | not_run | 克隆 T-34 后从单位 Modules 删掉 `LinkTeam` 槽。A 部署后点兵牌/点单位；B 不选择直接右键移动；C 开火/被打。 | 参照 FPV：缺队伍 UID → UI 131B43A/131B407 崩（或不可选）。若正常 → FPV 崩溃是自定义 creation 路径特有。 |
| **LT-T3** | not_run | 克隆 `#47338` 改 `LinkTeamController` 给一个 `Fire_*`；克隆 `#81205` 改 `LinkTeamController` 给一个 `Smoke_*`；反向把 `#20864` clone 改 Fire/Smoke 给 T-34。触发相应弹药。 | 看火/烟是否仍生成、有无阵营归属（友伤/敌对）、是否报错崩溃；钉死三者能否互换。 |
| **LT-T4** | not_run | 只读内存探针：T-34 的 LinkTeam 模块（vtable 0x199cb64）`+0x10` 与 team 指针/队伍 ID 比对（同队两辆 vs 异队两辆）；开火后若可枚举 Fire_*/Smoke_* 世界实体，读其 vtable 与 `+0x10` 是否=射手队 UID。 | 同队同值、异队不同值 → `+0x10` = 队伍实体 UID；火/烟若 vtable 同 + UID=射手 → 只是同功能家族封装。 |
| **LT-T5** | not_run | 克隆弹药，把 `FireDescriptor` 改指 `WargameFireForTestIA #115171` 或 `FireWithHighSpreadProba #115188` 对地开火，对照 `Fire_Incendie #34434`；`SmokeDescriptor` 改指 `WargameSmokeForTestIA #115176` 对照 `Smoke_Fumi152mm #94132`。 | 确认这 3 个无 LinkTeam 的测试体能否生成、缺 LinkTeam 的火焰/烟幕是否无阵营归属。 |
| **LT-T6** | not_run | 离线：用 clone 流程克隆 T-34 单位/Company/私有链，回读新单位 `Modules['LinkTeam']==20864`（不是新对象），`#20864` 入边仍 2,587；再把新单位改指一份 clone，确认老持有者不受影响。 | 静态推演预期引用保持 20864；验证 clone / deep-clone 不会误复制共享 LinkTeam，换引用只影响目标单位。 |

---

## 13. 未决问题

1. **FireLinkTeamController / SmokeLinkTeamController 的运行期差异全未知**：RTTI 无 Fire/Smoke 专用 LinkTeam 类，可能只是同一个 TLinkTeamModule 走不同 controller 工厂/初始化。需 LT-T1 / LT-T3 / LT-T4。
2. **team entity 是什么**：每玩家 / 每方 / 每 coalition 一个？生命周期？`sipTTeam`（vtable 0x1993D9C、队 ID +0x20）只是旁证；`+0x10` UID 如何由 property 3 解析到 team entity +0x1C，公开源码不可见。
3. **缺 LinkTeam 的后果未分离**：FPV 是动态生成路径缺 property 3（UID=0）→ UI 131B43A；原版可选单位全有 LinkTeam，没有“原版删槽”的实测。是缺模块、缺 `+0x10` UID、还是缺创建属性 3，现有证据分不开。
4. **3 个无 LinkTeam 的测试火/烟**（WargameFireForTestIA / WargameSmokeForTestIA / FireWithHighSpreadProba）为何没有；是历史遗留、无阵营特效，还是从不进入可选中 UI？
5. **Fire/Smoke 的 8+14 个 LinkTeam 实例运行期是否也实例化为 TLinkTeamModule（vtable 0x199cb64）**，还是别的 vtable/类？RTTI 只列了一个 TLinkTeamModule，不等于运行期 vtable 已确认。
6. **world.ndfbin 的 controller 注册表**（TK3600 wiki 说 124 类型）不在本库 375 类里；是否还有本库未引用的 LinkTeam controller 变体？
7. 本类无 selector / 无 ParamId=11 条件 / 无数值；是否所有上下文（军械库 / 战斗 / FPV spawned）都必挂，与 CompanyUnit / TypeUnit 的上下文门是否耦合，未知。
8. 部分 Fire/Smoke 测试体（Fire_FireTest1–3、Smoke_FumiTest1 等）未被任何弹药引用；是否废弃、作何用未知。
9. 旧提示里的 **“Chain”**：NDF 全类名/属性/字符串 0 命中；若指 chain-fire / 连锁齐射机制，本类不是它的开关，应另找。
10. `TLinkTeamModule` 运行期除 `+0x10` 外还有什么字段（+0x14 等）；三种 controller 的 offset 是否一致——rd_mod 只证明 0x199cb64 的 +0x10。

---

## 附录 A：覆盖名单

### A.1 Fire_*（8，`#47338 FireLinkTeamController`，槽 2）

| # | 名称 | id |
|---:|---|---:|
| 1 | Fire_Incendie | 34434 |
| 2 | Fire_NapalmLeger | 94570 |
| 3 | Fire_NapalmBuratino | 94874 |
| 4 | Fire_Napalm | 95915 |
| 5 | Fire_NapalmLourd | 100861 |
| 6 | Fire_FireTest1 | 113261 |
| 7 | Fire_FireTest2 | 113269 |
| 8 | Fire_FireTest3 | 113283 |

全部 6 槽：TypeUnit, Position, LinkTeam, FireModule, ApparenceModel, FxModule。

### A.2 Smoke_*（14，`#81205 SmokeLinkTeamController`，槽 1）

| # | 名称 | id | 备注 |
|---:|---|---:|---|
| 1 | Smoke_FumiIncendie | 59029 | 5 槽（无 FxModule） |
| 2 | Smoke_Fumi152mm | 94132 | 6 槽 |
| 3 | Smoke_Fumi122mm | 94209 | 6 槽 |
| 4 | Smoke_Fumi120mm | 94220 | 6 槽 |
| 5 | Smoke_Fumi203mm | 94234 | 6 槽 |
| 6 | Smoke_Fumi60mm | 94363 | 6 槽 |
| 7 | Smoke_Fumi105mm | 94377 | 6 槽 |
| 8 | Smoke_Fumi155mm | 94451 | 6 槽 |
| 9 | Smoke_Fumi81mm | 95156 | 6 槽 |
| 10 | Smoke_Fumi107mm | 96847 | 6 槽 |
| 11 | Smoke_FumiNapalmleger | 108760 | 5 槽（无 FxModule） |
| 12 | Smoke_FumiNapalm | 108802 | 5 槽（无 FxModule） |
| 13 | Smoke_FumiNapalmlourd | 109801 | 5 槽（无 FxModule） |
| 14 | Smoke_FumiTest1 | 113378 | 6 槽；无弹药引用 |

### A.3 Building_FOB_*（23，`#20864 LinkTeamController`，槽 4；全在 PlayableUnits[2202..2224]）

`Building_FOB_ANZ`、`Building_FOB_CAN`、`Building_FOB_CHINE`、`Building_FOB_CZ`、`Building_FOB_DK`、`Building_FOB_FIN`、`Building_FOB_FR`、`Building_FOB_HOL`、`Building_FOB_ISR`、`Building_FOB_ITA`、`Building_FOB_JAP`、`Building_FOB_NK`、`Building_FOB_NOR`、`Building_FOB_OTAN`、`Building_FOB_POL`、`Building_FOB_RDA`、`Building_FOB_RFA`、`Building_FOB_ROK`、`Building_FOB_SA`、`Building_FOB_SWE`、`Building_FOB_UK`、`Building_FOB_Varsovie`、`Building_FOB_YUG`

### A.4 Missile_*（360，`#20864 LinkTeamController`，槽 3）

全部名称（JSON 里同样有 `coverage.missile_names`；完整名在 `data/modules/deep/TLinkTeamModuleDescriptor.json`）：

```text
Missile_9K111M_Faktoriya, Missile_9K111_Fagot, Missile_9K115_Metys, Missile_9K115_MetysM,
Missile_9K121_Vikhr, Missile_9K121_Vikhr_Helico, Missile_9M112_1_Kobra, Missile_9M113_Konkurs,
Missile_9M113_KonkursM, Missile_9M113_KonkursM_BRDM2, Missile_9M113_Konkurs_BMP2,
Missile_9M113_Konkurs_BRDM2, Missile_9M113_Konkurs_M_BMP2, Missile_9M114M_KokonM,
Missile_9M114_Shturm, Missile_9M114_Shturm_MTLB, Missile_9M117M_Arkan, Missile_9M117_Bastion,
Missile_9M118_Sheksna, Missile_9M119M_Invar, Missile_9M119M_Refleks, Missile_9M119_Svir,
Missile_9M11_Falanga, Missile_9M120_Ataka_V, Missile_9M128_Agona, Missile_9M14_Malyutka,
Missile_9M14_Malyutka_2M_helico, Missile_9M14_Malyutka_2M_x6, Missile_9M14_Malyutka_2T_x2,
Missile_9M14_Malyutka_BMP, Missile_9M14_Malyutka_BRDM2, Missile_9M14_Malyutka_P,
Missile_9M14_Malyutka_P1_helico, Missile_9M14_Malyutka_P1_x2, Missile_9M14_Malyutka_P1_x6,
Missile_9M14_Malyutka_P_BMP, Missile_9M14_Malyutka_P_BRDM2, Missile_9M17P_Fleyta, Missile_AAM1,
Missile_ADATS_air, Missile_ADATS_sol, Missile_AGM114A, Missile_AGM114A_Boat, Missile_AGM114C,
Missile_AGM119_Penguin, Missile_AGM119_Penguin_SeaHawk, Missile_AGM12, Missile_AGM122,
Missile_AGM45_Shrike, Missile_AGM45_Shrike_salvex2, Missile_AGM65B_Maverick, Missile_AGM65C_Maverick,
Missile_AGM65D_Maverick, Missile_AGM65D_Maverick_solo, Missile_AGM65E_Maverick, Missile_AGM65F_Maverick,
Missile_AGM65G_Maverick, Missile_AGM78_Standard, Missile_AGM84_Harpoon, Missile_AGM88_HARM,
Missile_AGM88_HARM_salvex2, Missile_AIM120A_AMRAAM, Missile_AIM4_Falcon, Missile_AIM54_Phoenix,
Missile_AIM7E_Sparrow, Missile_AIM7F_Sparrow, Missile_AIM7M_Sparrow, Missile_AIM9B_Sidewinder,
Missile_AIM9E_Sidewinder, Missile_AIM9F_Sidewinder, Missile_AIM9J_Sidewinder, Missile_AIM9L_Sidewinder,
Missile_AIM9M_Helico, Missile_AIM9M_Sidewinder, Missile_AIM9P3_Sidewinder, Missile_AIM9S_Sidewinder,
Missile_AJ168, Missile_ALARM, Missile_AM39_Exocet, Missile_AM39_Exocet_Puma, Missile_AM39_Exocet_Sol,
Missile_AS11x2, Missile_AS15TT, Missile_AS34_Kormoran, Missile_AS34_Kormoran_2, Missile_AS37R_Martel,
Missile_AS_20, Missile_AS_30, Missile_AS_30L, Missile_Aspide_1A, Missile_BARB, Missile_BGM71C_ITOW,
Missile_BGM71C_ITOW_Bradley, Missile_BGM71C_ITOW_jaguar, Missile_BGM71D_TOW2_Bradley,
Missile_BGM71D_TOW2_x4, Missile_BGM71D_TOW_2, Missile_BGM71D_TOW_2_Helico, Missile_BGM71D_TOW_2_TUA,
Missile_BGM71_TOW, Missile_BGM71_TOW_Bradley, Missile_BGM71_TOW_Weasel, Missile_Bomb_GBU10_MK84_x1,
Missile_Bomb_GBU12_MK82_x1, Missile_Bomb_GBU16_MK83_x2, Missile_Bomb_GCS1_M117, Missile_Bomb_LT2_x1,
Missile_Bumbar, Missile_C701R, Missile_C802_Yingji_82, Missile_ChuMAT, Missile_DRUG, Missile_Derby,
Missile_ENTAC, Missile_ERYX, Missile_ERYX_HE, Missile_GBU8_x2, Missile_GROM_B, Missile_HJ73_BMP,
Missile_HJ73_BRDM1, Missile_HJ8, Missile_HJ8A_salvex4, Missile_HJ8B_Helico, Missile_HJ8_salvex4,
Missile_HJ9_salvex4, Missile_HOT_1, Missile_HOT_1_AMX10, Missile_HOT_1_jaguar, Missile_HOT_2,
Missile_HaiYing_1J, Missile_Harpoon_Sol_x4, Missile_Harpoon_Sol_x6, Missile_Idra, Missile_JyuMAT,
Missile_JyuMAT_Type89, Missile_K13M, Missile_Kh23, Missile_Kh23M, Missile_Kh25ML, Missile_Kh25MP,
Missile_Kh25_Karen, Missile_Kh28_X28, Missile_Kh29D, Missile_Kh29L, Missile_Kh29T, Missile_Kh31A,
Missile_Kh31P, Missile_Kh35, Missile_Kh35_Sol, Missile_Kh58_X58, Missile_Kh66, Missile_LAHAT,
Missile_LAHAT_Helico, Missile_LGB_Griffin, Missile_LGB_Griffin_Mk83, Missile_M47_Dragon,
Missile_M47_Dragon_HE, Missile_M47_Dragon_II, Missile_M47_Super_Dragon, Missile_M47_Super_Dragon_HE,
Missile_MAPATS, Missile_MAT, Missile_MGM51C_Shillelagh, Missile_MGM51_Shillelagh, Missile_MICA_EM,
Missile_MICA_IR, Missile_MILAN, Missile_MILAN_F2, Missile_MILAN_F2A, Missile_MM40_Exocet,
Missile_MM40_Exocet_block2, Missile_Nimrod, Missile_P120_Malakhit, Missile_P15_Termit, Missile_P15_Termit_Sol,
Missile_P270_3M80, Missile_P270_Moskit, Missile_PL11, Missile_PL2, Missile_PL5, Missile_PL7, Missile_PL8,
Missile_Patriot_salvex4, Missile_Python3, Missile_Python4, Missile_QW_2, Missile_R23R_Vympel,
Missile_R24R_Vympel, Missile_R27R1_Vympel, Missile_R27R_Vympel, Missile_R27T_Vympel, Missile_R33_Vympel,
Missile_R37_Vympel, Missile_R40T_Vympel, Missile_R40_Vympel, Missile_R530, Missile_R550_Magic,
Missile_R550_Magic_II, Missile_R60M_Helico, Missile_R60M_Molniya, Missile_R60_Molniya,
Missile_R73M1_Vympel, Missile_R73_Vympel, Missile_R77_Ripple_Fire, Missile_R77_Vympel, Missile_RB24,
Missile_RB27, Missile_RB28, Missile_RB74, Missile_RBS_56, Missile_RGM84_Harpoon,
Missile_RGM84_Harpoon_salvex4, Missile_RS_2US, Missile_Rb_05, Missile_Rb_71, Missile_Rb_75,
Missile_S35_Sol, Missile_SAM_3K95_Kinzhal, Missile_SAM_9K330_Tor_salvex8, Missile_SAM_9M311M_Tunguska,
Missile_SAM_9M311_Kashtan, Missile_SAM_9M311_Tunguska, Missile_SAM_9M333, Missile_SAM_9M336M4_salvex3,
Missile_SAM_9M336_salvex3, Missile_SAM_9M33M2_salvex6, Missile_SAM_9M33_salvex6,
Missile_SAM_9M33_salvex6_Osa_AK, Missile_SAM_9M38M1_salvex4, Missile_SAM_9M38_salvex4,
Missile_SAM_Blowpipe, Missile_SAM_Blowpipe_SAS, Missile_SAM_Crotal_CN2, Missile_SAM_Crotale,
Missile_SAM_Crotale_NG, Missile_SAM_EOTS_salvex3, Missile_SAM_FIM43_Redeye, Missile_SAM_FIM43_Redeye_rangers,
Missile_SAM_FIM92C_Stinger, Missile_SAM_FIM92_Stinger, Missile_SAM_FIM92_Stinger_SAS,
Missile_SAM_FIM92_Stinger_salve_2_CS, Missile_SAM_FIM92_Stinger_salve_4_BSH, Missile_SAM_FIM92_Stinger_salvex8,
Missile_SAM_GROM, Missile_SAM_GROMx2, Missile_SAM_HEOS_salvex3, Missile_SAM_HN5A, Missile_SAM_HN5B,
Missile_SAM_HN5C_salvex8, Missile_SAM_HQ61_salvex2, Missile_SAM_HQ7, Missile_SAM_Hawk_salvex3,
Missile_SAM_I_Hawk_salvex3, Missile_SAM_Igla, Missile_SAM_Igla1, Missile_SAM_Igla1M,
Missile_SAM_Igla1_salvex2, Missile_SAM_Igla1_salvex4, Missile_SAM_IglaVx4, Missile_SAM_Iglax2,
Missile_SAM_Iglax4, Missile_SAM_Iglax8, Missile_SAM_Javelin, Missile_SAM_Javelin_salvex3,
Missile_SAM_MIM72A, Missile_SAM_MIM72F, Missile_SAM_MIM72G, Missile_SAM_Mistral,
Missile_SAM_Mistral_salve_2_Gazelle, Missile_SAM_Mistral_salve_2_VBL, Missile_SAM_NASAMS_salvex6,
Missile_SAM_NOAH_salvex3, Missile_SAM_PIP3_Hawk_salvex3, Missile_SAM_PIP_Hawk_salvex3, Missile_SAM_QW1,
Missile_SAM_QW1_salvex4, Missile_SAM_R73AS24, Missile_SAM_RAPIER, Missile_SAM_RAPIER_FSA,
Missile_SAM_RBS_70, Missile_SAM_RBS_70_Mk2, Missile_SAM_RBS_90, Missile_SAM_RBS_90_Twin,
Missile_SAM_RGM66D_salvex2, Missile_SAM_RIM7M_Sea_Sparrow, Missile_SAM_ROLAND, Missile_SAM_ROLAND_2,
Missile_SAM_ROLAND_3, Missile_SAM_SA7_Grail, Missile_SAM_SA7_Grail_FJB, Missile_SAM_SA7_Grail_SASF,
Missile_SAM_SA7_Grail_salvex2, Missile_SAM_SA7_Grail_salvex4, Missile_SAM_SAHV_3, Missile_SAM_SAHV_IR,
Missile_SAM_SAN4, Missile_SAM_SAN5, Missile_SAM_SM1_MR_block_V, Missile_SAM_SM1_MR_block_V_salvex2,
Missile_SAM_SM2_MR_block_II_VLS, Missile_SAM_SPADA_salvex6, Missile_SAM_Sea_Cat, Missile_SAM_Shtil1,
Missile_SAM_Stinger_salve_2_Gepard, Missile_SAM_Strela_1_salvex4, Missile_SAM_Strela_1_salvex4_RDA,
Missile_SAM_Strela_1_salvex4_VTT, Missile_SAM_Strela_3, Missile_SAM_Strela_3_salvex2,
Missile_SAM_Strela_3_salvex4, Missile_SAM_TY90_salve_4_Z9, Missile_SAM_Type91,
Missile_SAM_Type91_salve_2_Ninja, Missile_SAM_Type91_salve_8, Missile_SAM_V600PT_x4,
Missile_SAM_V600_salvex2, Missile_SAM_V600_salvex4, Missile_SS11_salvex2, Missile_SS11_salvex3,
Missile_SS11_salvex4, Missile_SS11_salvex4_Centurion, Missile_Sea_Eagle, Missile_Sea_Skua, Missile_Shafrir2,
Missile_Skyflash, Missile_Skyflash_SuperTEMP, Missile_Spike_LR, Missile_Spike_MR, Missile_Spike_MR_Maglan,
Missile_Spike_NLOS_Hafiz, Missile_Spike_NLOS_Pereh, Missile_Starstreak_air, Missile_Starstreak_sol,
Missile_Strela10, Missile_Strela_2MA, Missile_Strela_2MA_x2, Missile_Super_530_D, Missile_Super_530_F,
Missile_SusongPo, Missile_SusongPo_MD500, Missile_SusongPo_salvex4, Missile_Swingfire,
Missile_Swingfire_Ferret, Missile_Tan_SAM, Missile_UDarter, Missile_V3A_Kukri, Missile_V3B_Kukri,
Missile_V3B_Kukri_helico, Missile_V3C_Darter, Missile_V3S_Snake, Missile_V4_RDarter, Missile_Vigilant,
Missile_YJ1, Missile_YJ7, Missile_YJ8, Missile_YJ82K, Missile_Yingji91, Missile_ZT3A1_Swift,
Missile_ZT3A2_Ingwe_salvex4
```

> 逐 id 的 360 个 Missile 映射未在文档中展开；可在 `data/modules/deep/TLinkTeamModuleDescriptor.json` 的 `coverage.missile_names` 与数据中按 `ClassNameForDebug` 反查（`InstanceOf` 槽 3 的 `Modules['LinkTeam']`）。
