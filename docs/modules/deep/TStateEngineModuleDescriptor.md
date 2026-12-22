# TStateEngineModuleDescriptor · 状态机入口表（深度档案）

> 状态 **needs_test**（结构已确定；运行时语义待实验）· 置信度：结构/计数=**确定**，`StateEngineUpdateMode` 语义=**推测**  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；375 类 / 1,996 属性 / 126,019 对象）。本档案全部计数为本轮全库重算。  
> 机器可读版：[TStateEngineModuleDescriptor.json](../../../data/modules/deep/TStateEngineModuleDescriptor.json) · 作者 **deep-stateengine** · 2026-12-21

## 1. 一句话 & 它是什么

**`TStateEngineModuleDescriptor` 是 `Modules["StateEngine"]` 槽背后的「状态机入口配置」：由哪个 controller 处理、从哪个状态起步、（以及）用哪个 update mode。** 它自己**没有**状态转移表、没有订单清单、没有任何 ObjectReference；真正的状态机在编译进 `WarGame3.exe` 的 `StateEngineUpdater.cpp` 代码里。

```text
Unit_T34_85M.Modules["StateEngine"] → TModuleSelector #20880          ← selector：被谁用 / 何时生效
    Selection = [#34410]   ControllerName = "StateEngineController"
    Default ─→ TStateEngineModuleDescriptor #34431                     ← 本类：状态机入口
                  ControllerName        = "StateEngineController"
                  InitialStateId        = "UnitIdle"
                  StateEngineUpdateMode = 4
Company_T34_85M.Modules["StateEngine"] → #58982 → #81173
                  InitialStateId        = "CompanyInit"
                  StateEngineUpdateMode = 4
```

**它不是**（名字/用途最常混的）：

| 容易混的类 | 实际是什么 | 区别 |
|---|---|---|
| `TUnitIdleManagerWatchForwardDescriptor` 等（`UnitIdleManagerDescriptor` 指向的对象） | 炮塔/单位的**无目标待机扫视**管理器（炮塔属性 `UnitIdleManagerDescriptor`） | 名字都带 “UnitIdle”，但它是 `TTurretTwoAxisDescriptor` 的子对象，不是状态机；T-34 炮塔的 `#59092` 就是它（见 01-weapons / TTurretTwoAxisDescriptor） |
| `TModuleSelector` | `Modules` 槽里的条件包装器（ControllerName / Selection / Default） | 指向本类的上一层；本类被它 `Default` 引用 |
| `TModernWarfareOrderableModuleDescriptor` | 公司/单位的 24 套命令布尔开关 | 管“有哪些命令按钮”；不是状态机、不决定初始状态 |
| `TGroupableUnitModuleDescriptor` | 公司槽；允许拆组/编组 | 管编成；不是 Group 的 StateEngine |
| `TGroupeCombatModuleDescriptor` | 步兵班组（372 实例） | 不是“战斗群/编组 group” |
| 状态图/转移表 | **不在 NDF** | EXE 字符串表有状态名/订单名，但没有 NDF 转移表可编辑 |

> ⚠️ 不要把它误认为“只管 AI”。rd_mod 的工兵实测是用**原生命令** Move/Stop 驱动单位的 StateEngine（`ENGINEER.md:31,40-43`），玩家命令同样经过它；它也不等同于 `TIAStratModuleDescriptor`（AI 战略偏好）。

## 2. 5 个实例全表（全库只有 5 个）

| # | 实例 | ControllerName | InitialStateId | UpdateMode | `_ShortDatabaseName` | 接线 | 实际覆盖 |
|---:|---|---|---|---:|---|---|---|
| 1 | **#34431** | `StateEngineController` | **`UnitIdle`** | 4 | — | selector **#20880** → Default | **1,948** 个单位：1,925 个 `TUniteAuSolDescriptor`（非固定翼）+ 23 个 `Building_FOB_*`（`TUniteDescriptor`） |
| 2 | **#45208** | `StateEngineController` | **`UnitAirplaneIdle`** | 12 | — | selector **#32311** → Default | **279** 个固定翼 `TUniteAuSolDescriptor`（Factory 7 陆基 264 + Factory 12 舰载 15；全部 `UnitMovingType=6`） |
| 3 | **#81173** | `StateEngineController` | **`CompanyInit`** | 4 | — | selector **#58982** → Default | **1,948** 家公司 `TUniteDescriptor`：`Company_*` 1,925 + `Company_FOB_*` 23 |
| 4 | **#91302** | `StateEngineController` | **`CompanyInit`** | 12 | — | selector **#77122** → Default | **279** 家固定翼公司 `Company_*`（与 279 架固定翼一一配对） |
| 5 | **#114257** | `StateEngineGroupController` | **`GroupIdle`** | **（未写）** | `WargameGroupStateEngineDescriptor` | **直挂** `WargameGroup #114246` 的 `Modules[1]`（key=`StateEngineGroup`） | **1** 个 `WargameGroup` 单例 |

- **5/5 被引用、0 孤儿、0 ObjectReference 出边**。直接入边只有 5 条：4 条 `TModuleSelector.Default` + 1 条 `TUniteDescriptor.Modules`（#114246→#114257）。
- **间接放置 4,454 + 直挂 1 = 4,455** 个 StateEngine 槽。4 个 selector 是全部（全库 ControllerName=`StateEngineController` 的 `TModuleSelector` 恰好 4 个；`StateEngineGroupController` 的 selector 0 个）。
- 全库 **2,204/2,204** 个 `TUniteAuSolDescriptor`、**2,227/2,227** 家公司、**23/23** 个 FOB、1 个 `WargameGroup` 有 StateEngine；没有第二个 Group 实例。

## 3. 四个声明属性（全表）

| 属性 | 声明类型 | 填充 | 实测值 | 一句读法 |
|---|---|---:|---|---|
| **ControllerName** | TableString | 5/5 | `StateEngineController` ×4；`StateEngineGroupController` ×1 | 分派给哪个 controller；selector 侧同名 |
| **InitialStateId** | TableString | 5/5 | `UnitIdle`、`UnitAirplaneIdle`、`CompanyInit`×2、`GroupIdle` | 状态机出生时进入的状态**名** |
| **StateEngineUpdateMode** | UInt32 | 4/5 | `4`、`12`（仅 Group 未写） | 更新模式；4/12 语义未钉死（见 §8） |
| **_ShortDatabaseName** | TableString | 1/5 | `WargameGroupStateEngineDescriptor`（仅 #114257） | 仅 Group 的内部短名；通用 schema 注的 `Descriptor_` 前缀不适用 |

### 3.1 `ControllerName`（5/5）

- **4 个常规实例 = `StateEngineController`；#114257 = `StateEngineGroupController`。** 与各自 selector 的 `ControllerName` 完全一致（4/4）。
- 这 4 个 selector 是全库仅有的 `StateEngineController` selector；`StateEngineGroupController` 没有 selector（Group 是直挂）。
- 它和 `Modules` 的 **key** 不是一回事：常规单位/公司 key=`StateEngine`，WargameGroup key=`StateEngineGroup`。
- **怎么改**：若克隆 selector 链，`selector.ControllerName` 与 `descriptor.ControllerName` 必须一起保留同名。地面/空中、单位/公司共用 `StateEngineController`；**不要**通过改 `ControllerName` 来切换地面/飞机（应改实体类型、初始状态/UpdateMode 与其它模块）。把 selector 或 descriptor 的 ControllerName 改成别值会怎样未实测（SE-T7）；Group 件是全库共享，不要动。

### 3.2 `InitialStateId`（5/5）

- 状态**名**，不是对象引用（`TableString` 是内联字符串，不是 ObjectReference / localisation hash）。
- 实际只有 4 个值：`UnitIdle`（#34431，1,948 个单位）、`UnitAirplaneIdle`（#45208，279 架固定翼）、`CompanyInit`（#81173 1,948 家 + #91302 279 家 = **2,227** 家公司）、`GroupIdle`（#114257，1 个）。
- **`WarGame3.exe` 里有同名状态池**：0x15b0740 起 390 个状态名样式串（Unit*/Company*/Group*/BattleGroup*/Pawn*），`UnitIdle` / `UnitAirplaneIdle` / `CompanyInit` / `GroupIdle` 都在其中（见 §8）。
- **它只决定起点**。状态图、状态转移、订单 token 都在二进制代码里，本类没有任何“转移到…”字段。想通过 NDF 发明新状态没有证据可行。
- **怎么改**：按 archetype 保留原值最稳。要试验只挑 EXE 状态池里已有且类型匹配的名字，例如 `UnitOutWorld`、`UnitStunned`、`UnitAttack2`、`CompanyIdle`、`CompanyAirplaneInit`（这些字符串都在，但**不是**现成 InitialStateId 样本）；拼错/跨类型名字的行为未测（SE-T2/SE-T3）。
- **别**把单位的状态名写成 `CompanyInit`（旧浅层实验 E1 即测这个）；T-34 自己的单位状态机是 `UnitIdle`，不是 `CompanyInit`。

### 3.3 `StateEngineUpdateMode`（4/5）

| 值 | 由哪些描述符使用 | 槽位数 | 实体 |
|---:|---|---:|---|
| **4** | #34431、#81173 | 1,948 + 1,948 = **3,896** | 全部非固定翼单位（含 FOB）+ 它们对应的普通公司 |
| **12** | #45208、#91302 | 279 + 279 = **558** | **全部 279 架固定翼 + 全部 279 家航空连公司** |
| 未写 | #114257 | 1 | WargameGroup（StateEngineGroupController） |

- **与“实体类型”100% 对齐**：12 只出现在固定翼单位与其公司上，全库没有任何非固定翼/非航空连实体用 12，也没有任何固定翼实体用 4；2,227 对 unit↔company 中 mode 一致性 **0 例外**。
- 12 = 4 | 8。**可能是位标志**（4=基础位、8=空中位），也可能是“每 4/12 tick 更新”的频率、或更新通道/更新表的枚举。**没有文档或反汇编结论**；无法从数据进一步区分。详见 §8 的检索结果。
- Group 的 #114257 不写它：可能 Group controller 不读，也可能缺省=0；未知。
- **怎么改**：克隆 descriptor 后再改；单位与公司**成对**改（4↔4，12↔12）。不要给地面单位单改 12 或给飞机单改 4 当“空中化/地面化”——那还需要换 MouvementHandler、AttacheAeroport/FlareModule、Company 的 Airplane 模块等一整套。Group 件不要补 mode。实验 SE-T1/SE-T3/SE-T7 是唯一能定语义的路。

### 3.4 `_ShortDatabaseName`（1/5，仅 Group）

- 唯一值：`WargameGroupStateEngineDescriptor`（#114257）。
- 4 个普通实例都不写；它们也没有 `ClassNameForDebug`。它不以 `Descriptor_` 开头，`schema_reference` 的通用注解“Descriptor_ 前缀”不适用这一条。
- 全库在 `WarGame3.exe` 里搜不到这个字面量（可能是纯数据/调试名；运行时是否读它未知）。**不要**把它当 selector key 或 controller 名，也不要给普通 4 件补一个随意字符串。不要给 Group 件删掉或改名（可能影响调试/注册，未测）。

## 4. 接线：selector、filter、Modules 槽

### 4.1 四个 selector

| selector | ControllerName | Selection | Default → descriptor | 持有者（`Modules["StateEngine"]` 值为它） |
|---|---|---|---|---:|
| **#20880** | StateEngineController | [#34410] | → **#34431** UnitIdle/4 | 1,948 |
| **#32311** | StateEngineController | [#34410] | → **#45208** UnitAirplaneIdle/12 | 279 |
| **#58982** | StateEngineController | [#34410] | → **#81173** CompanyInit/4 | 1,948 |
| **#77122** | StateEngineController | [#34410] | → **#91302** CompanyInit/12 | 279 |

- 4 个 selector 都只有 3 个字段（ControllerName / Selection / Default），**没有** `InitStage`、没有条件覆盖 `Descriptor`、每个只有 1 条 Selection 元素。
- **共同 filter #34410**：`TModuleSelectorFilter { Condition → #47305 }`；`#47305 = OR(#47302, #47303)`；`#47302 = ParamEquals_Integer(ParamId=11, ParamValue=1)`，`#47303 = (ParamId=11, ParamValue=2)`。即 **OR(P11=1, P11=2)**。
- `#34410` 被全库 **3,741 个不同 selector** 引用（StateEngineController 只占 4 个；WeaponManagerController 2,008、MouvementHandlerController 559、MissileCarriageController 489、FuelController 281、DamageController 209…）。#47302/#47303/#47305 也一样共享——**不要为了改 StateEngine 去动这些 filter/condition**。
- **ParamId=11 的 1/2 具体是什么场景**（军械库/战场/spawned？）在 `TModuleSelector` 深档里仍未钉死，本类沿用同一结论。
- WargameGroup 例外：**没有 selector、没有 filter**；#114257 的 ControllerName 是 `StateEngineGroupController`，直接由 `WargameGroup.Modules[1]` 持有。

### 4.2 `Modules` 槽位不是固定下标

全库所有 StateEngine 槽的 key：

- `StateEngine`：**4,454** 条（全部是值为 selector 的 Map 项）
- `StateEngineGroup`：**1** 条（#114246，值为直挂 descriptor）

| selector / 实例 | 0 基 index → 持有者数 | 说明 |
|---|---|---|
| #20880 | 20:12，21:395，**22:1030**，23:390，24:109，25:12 | index 22 最多；T-34 是 22（1 基第 **23** 条） |
| #32311 | 22:3，23:276 | 固定翼 slot 靠后 |
| #58982 | 3:1289，4:659 | 公司；T-34 公司是 3（1 基第 4 条） |
| #77122 | 4:279 | 固定翼公司固定 4 |
| #114257 | 1（key=StateEngineGroup） | WargameGroup |

→ **编辑/拼装时按 key（`StateEngine` / `StateEngineGroup`）找，不要写死 index**。旧浅层“T-34 第 23 条”是按 1 基说的，没错；但不能套到别的单位。

## 5. 覆盖与配对（精确计数）

### 5.1 单位侧（`TUniteAuSolDescriptor` 2,204 个 = 1,925 + 279）

- **#20880 / #34431 覆盖 1,925 个非固定翼 AuSol**，按 `Factory`：

| Factory | 3 后勤 | 6 步兵 | 8 车辆 | 9 坦克 | 10 侦察 | 11 直升机 | 12 海军（非固定翼） | 13 支援 | 合计 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 单位数 | 218 | 294 | 398 | 232 | 243 | 167 | 50 | 323 | **1,925** |

  即：全部步兵/车辆的/坦克/侦察/支援/后勤地面件 + **262 架直升机**（167+45[侦察里的直升机]+42[后勤里的直升机]+8[海军直升机]，均在本表内）+ 50 个非固定翼海军件。  
  **另加 23 个 FOB `TUniteDescriptor`**（`Building_FOB_*`，Factory=3，均无 `UnitMovingType`）——所以 #20880 的持有者按类 = 1,925 AuSol + 23 TUniteDescriptor = **1,948**。
- **#32311 / #45208 覆盖全部 279 架固定翼**：Factory 7 陆基 264 + Factory 12 舰载 15；**279/279 `UnitMovingType=6`**。
- 2,204 = 1,925 + 279，**无第三类**；Factory 7 的 264 全部在 #32311，没有一辆陆基固定翼走 #20880。

### 5.2 公司侧（2,227 家）

- **#58982 / #81173**：1,948 家 = `Company_*` 1,925 + `Company_FOB_*` 23。
- **#77122 / #91302**：279 家 = `Company_*` 279（与 279 架固定翼一一对应）。
- 按 `Unit_<X>` / `Building_FOB_<X>` ↔ `Company_<X>` 的 2,227 对后缀检验（本轮直接重算）：

| unit 的 InitialState/ mode | company 的 InitialState / mode | 对数 |
|---|---|---:|
| UnitIdle / 4 | CompanyInit / 4 | **1,948** |
| UnitAirplaneIdle / 12 | CompanyInit / 12 | **279** |
| 不一致 | — | **0** |
| 找不到对应公司 | — | **0** |

→ **公司永远不会写 `UnitIdle`/`UnitAirplaneIdle`；航空连公司也仍写 `CompanyInit`，与普通公司仅靠 `UpdateMode=12` 与公司自身的其它模块区分。**

### 5.3 不在覆盖内的 `TUniteDescriptor`

TUniteDescriptor 共 2,641 个 = 2,227 家公司 + 23 FOB + 1 WargameGroup + **390 个无 StateEngine 的其它对象**（360 `Missile_*`、14 `Smoke_*`、8 `Fire_*`、8 个 ghost/test/其它：BatimentGhost、UniteGhost、FakeTargetInGeoDB、VictoryPoint、FakeTargetForShowRoom、WargameFireForTestIA、WargameSmokeForTestIA、FireWithHighSpreadProba）。**这些没有 StateEngine 槽，不要以为“所有 TUniteDescriptor 都有”。** 另 `TUniteDescriptorConstantes #114243` 本身也不是带 StateEngine 的单位。

### 5.4 共享清单（改前必看）

| 对象 | 直接入边 | 等价“放置数” | 不能原地改的理由 |
|---|---:|---:|---|
| #34431 | 1（#20880.Default） | **1,948** | 所有非固定翼单位 |
| #45208 | 1（#32311.Default） | **279** | 所有固定翼 |
| #81173 | 1（#58982.Default） | **1,948** | 所有普通公司 |
| #91302 | 1（#77122.Default） | **279** | 所有航空连公司 |
| #114257 | 1（#114246.Modules[1]） | **1** | 所有 WargameGroup 单例（全库仅 1 个，但仍是全局共享） |
| #20880 / #32311 / #58982 / #77122 | 见 §4 | 1,948 / 279 / 1,948 / 279 | 任何改 selector 的改动都全库生效 |
| #34410 filter | 3,741 个 selector | — | StateEngine 只占 4 个；其余 3,737 个别的模块也会被波及 |

## 6. T-34-85M 的链（#34431 还是 CompanyInit？）

**答案：T-34 的单位用 #34431，`InitialStateId=UnitIdle`，`StateEngineUpdateMode=4`；`CompanyInit` 只在它对应的公司实体上（#81173）。**

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
  Modules[22]  key="StateEngine"  (0 基；1 基第 23 条)
    → TModuleSelector #20880  (ControllerName=StateEngineController)
        Selection = [#34410]      #34410 = OR(P11=1, P11=2)
        Default   → #34431 TStateEngineModuleDescriptor
                      ControllerName        = "StateEngineController"
                      InitialStateId        = "UnitIdle"
                      StateEngineUpdateMode = 4

Company_T34_85M #53657 (TUniteDescriptor)
  Modules[3]   key="StateEngine"  (0 基；1 基第 4 条)
    → TModuleSelector #58982 → #81173
                      InitialStateId        = "CompanyInit"
                      StateEngineUpdateMode = 4
```

- T-34 的 5 个变体全部一致：`Unit_T34B #19913`、`Unit_T34_85M #19914`、`Unit_T34_85M1 #19915`、`Unit_T_34_NK #19992`、`Unit_T_34_URSS #19993`；unit 都是 slot 22 → #20880 → **#34431**；对应公司（#53652/#53657/#53662/#54049/#54054）都是 slot 3 → #58982 → **#81173**。
- T-34 自己的 `#34431` 是 1,948 个单位共用的**共享**对象（#81173 同理 1,948 家）。给 T-34 单独改，必须先克隆 selector+descriptor。
- 页面路径（/unit 面包屑）：`Unit_T34_85M #19914` → `Modules['StateEngine']` → `TModuleSelector #20880` → `Default` → `TStateEngineModuleDescriptor #34431` → 属性（无子模块）。公司侧从 `Company_T34_85M #53657` 进。

## 7. WargameGroup / GroupIdle（#114257）

- **`WargameGroup #114246`**（`TUniteDescriptor`）：`DescriptorId` = 16 字节（…`12000000`）、`WorldIndex=1`、`_ShortDatabaseName=WargameModularUnitGroupDescriptor`、`ClassNameForDebug=WargameGroup`；`Modules` 只有 2 项：
  - `[0] GroupModule` → `TGroupModuleDescriptor #114256`（`ControllerName=GroupController`，`_ShortDatabaseName=WargameGroupModuleDescriptor`）
  - `[1] StateEngineGroup` → `TStateEngineModuleDescriptor #114257`（**直挂**，不是 selector）
- **#114257**：`_ShortDatabaseName=WargameGroupStateEngineDescriptor`、`ControllerName=StateEngineGroupController`、`InitialStateId=GroupIdle`；**不写 StateEngineUpdateMode**。
- **引用只从一个常量来**：`TUniteDescriptorConstantes #114243` 的 `GroupUnitDescriptor → #114246`；#114243 自己 **0 条 NDF 入边**（`TUniteDescriptorConstantes` 全库只有 1 个，含 TeamUnitDescriptor #114244 / AllianceUnitDescriptor #114245 / GroupUnitDescriptor #114246）。Team/Alliance 那两侧都没有 StateEngine。**不要因为“0 入边”把 #114243 / #114246 / #114257 当孤儿删掉。**
- 它不是可出兵卡：没有 Factory、CompanyUnit、Company_* 对应实体；不能当普通单位克隆。`WargameGroup` 只有 1 个，`GroupModule` 也只有 1 个（DATA_MODEL:115 记为“战斗群”）。
- **玩法上它到底是哪种 group？** 从 EXE 的 Group* 状态名（GroupIdle、GroupOrder、GroupMove、GroupAttack2、GroupShoot、GroupMerge、GroupSplit…）和 `GroupController` 看，目标是**多公司编组**的协调；但“Ctrl+数字普通编组”还是 Army General 的 battle group，NDF 无法区分，需运行期验证（SE-T6 / open_questions）。DATA_MODEL 的“战斗群”是译名线索，不是实测结论。
- **为什么它没有 selector 和 UpdateMode？** 目前只能确认事实；可能 StateEngineGroupController 走独立更新路径（RTTI 有 `TStateEngineUpdateGroupUnitsCustomData`），也可能不需要 UpdateMode（缺省 0）。**不要给它补 mode 或改挂 selector**，除非做 SE-T6 专项。

## 8. 运行时证据 & 社区检索

### 8.1 `WarGame3.exe` 的字符串（直接证据）

路径 `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 字节；只读扫描，未启动游戏）：

| offset | 字符串 |
|---|---|
| 0x15a543c / 0x15a5458 | `StateEngineControllerName` / `StateEngineGroupControllerName`（controller 名常量区） |
| 0x15ac480 / 0x15ac498 | `StateEngineModuleName` / `StateEngineGroupModuleName` |
| 0x15b03c8 / 0x15b03e8 / 0x15b03f8 | `TStateEngineModuleDescriptor` / `InitialStateId` / `StateEngineUpdateMode` |
| 0x15b044c–0x15b0730 | **46 个订单名**：DoNothing, Move, Stop, StandBy, Attack, Attack2, FollowFormation, Shoot, Merge, Regroup, UnloadFromTransport, Land, GoUp, GoDown, MoveAndAttack, SplitCompany, Spread, Reverse, SupplyUnit, AskForSupply, GoGetSupply, EnterDistrict, AirplanePatrol, AirplaneAttack, LoadIntoTransport, LoadUnit, GenericLoadUnit, AirplaneTakeOff, AirplaneEvacuate, AirplaneShoot, BattleGroup*… 等 |
| 0x15b0740 / 0x15b0758 | `UnitIdle` / `GroupIdle` |
| 0x15b0e30 / 0x15b180c | `UnitAirplaneIdle` / `CompanyInit` |
| 0x15b3060–0x15b3126 | `Il est possible que le StateEngine soit bloque en boucle infini : `、`State : `、` | StateId : `、`OrderToken : `、`GroupableOrdersHidden : `；源路径 `C:\Repos1\wargame3\Slayer\Code\Eugen\CPP\EugIA_Common\StateEngineUpdater.cpp` |

- 状态名区（0x15b0740–0x15b3060）共 **390 个**状态名样式字符串：**Unit 112、Company 126、Group 98、BattleGroup 42、Pawn 12**；首 8 个是 `UnitIdle, UnitOrder, GroupIdle, GroupOrder, GroupOrderFinished, BattleGroupInit, BattleGroupProducable, BattleGroupIdle`。本类用到的 4 个 InitialStateId 全在其中。
- 这证明：状态/订单名字池与更新代码在二进制里；`StateId`、`OrderToken` 是运行期真的持有的量。**没有**任何地方给出 4/12 的枚举名/注释；`WargameGroupStateEngineDescriptor` 这个短名字面量在 EXE 里也搜不到。

### 8.2 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）

- `TStateEngineModuleDescriptor@IA@Eugen`（0x1EC30CC，line 7643）、`TStateEngineModule@IA@Eugen`（7644）、`TStateEngineService@StateEngine@IA@Eugen`（7645）、`TStateEngineOrderTokenManager@IA@Eugen`（7637）、`TStateEngineStateTokenManager@IA@Eugen`（7639）、`TStateEngineUpdateUnitsCustomData@StateEngine@IA@Eugen`（7641）、`TStateEngineUpdateGroupUnitsCustomData@StateEngine@IA@Eugen`（7642）、`TUnitLogicStateEngineModuleData@Eugen`（13869）。
- 读法：运行时确有独立的 TStateEngineModule/Service 和**两套**更新 custom data（units / group units）、两套 token manager（state/order）；说明“单位态”和“group 态”是不同路径，但**没有** RTTI 枚举能说明 `StateEngineUpdateMode` 的 4/12。

### 8.3 rd_mod 反汇编/实测的运行时信息（不是 NDF 字段）

- `ENGINEER.md:31`：`CompanyUnit` 的 VT `19B2350` 的 `+10` 是公司 UID；**公司 StateEngine 的 VT 是 `19A26B4`**。
- `ENGINEER.md:40-43`：StateEngine `+14` 是**原生命令代次**；新代次取消旧作业；同组成员共享公司命令状态，**不能逐人覆盖公司 Move**；自动 Move/Stop 要发到每个战斗单位自身的 StateEngine，公司代次只用来侦测玩家新命令。`ENGINEER.md:35`：单独写 StateEngine 的 Move 标记不会创建路线。
- `fpv.md:109,166` / `FPV.md:42`：StateEngine `+18` 指向当前 order 参数，`VT 19BABA4 = TAttackOrderParameters`，`+4` 是目标 UID；不能拿 TargetManager `+10` 当目标。
- `logs/2026-12-10-engineer.md:12`：StateEngine Move 标记本身不能令单位行走，公司 Move 不可逐人覆盖。
- 这些是运行期对象偏移/行为，用于理解“StateEngine 是实际订单状态机”；**本类 NDF 字段与这些偏移没有已知的逐字段对应**。

### 8.4 数字互证

- `DATA_MODEL.md:79` 的 `StateEngine | TStateEngineModuleDescriptor | 4,454` = 1,948+279 单位 + 1,948+279 公司，**不含**单例 Group #114257；本档案全量 4,455 = 4,454 + 1。
- `DATA_MODEL.md:115`：GroupModule 1 个（战斗群）。
- 旧浅层 `docs/modules/05-identity-logic.md:198-213` 的 5 实例/4 条 selector/T-34 第 23 条经本轮全库复核成立；但旧文“1,925 地面”应细化为“1,925 个非固定翼 `TUniteAuSolDescriptor`（含 262 直升机 + 50 非固定翼海军件）”，另 23 个 FOB 是 `TUniteDescriptor`。

### 8.5 查过但没找到

- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`、`decks.md` 逐行读：**无** StateEngine/InitialStateId 条目。Toolkit 仓库 `.md/.cs/.ts/.json` 全搜 `StateEngine|InitialStateId` **0 命中**。
- `archive/research/rd_mod-src` 的 `.md/.h/.cpp/.hpp/.py` 全搜 `StateEngineUpdateMode|InitialStateId|GroupIdle|UnitAirplaneIdle`：只有 `DATA_MODEL.md` 一处列表。
- Web 搜索 `StateEngineUpdateMode`、`InitialStateId`、`TStateEngineModuleDescriptor`、`UnitAirplaneIdle`、`StateEngineGroupController`、`Wargame Red Dragon StateEngine modding`：没有 WGRD 相关社区文档/源码（返回的是无关的通用页面）。
- 因此：**`StateEngineUpdateMode` 4/12 的语义没有资料可引，只能实验。**

## 9. 怎么用 / 怎么改（拼装手册）

### 9.1 先认实体（按 archetype 套现成链）

| 要做的实体 | 用的 selector | descriptor | InitialStateId | UpdateMode |
|---|---|---|---|---:|
| 非固定翼单位（地面/步兵/车/坦克/侦察/支援/后勤/直升机/水面海军件） | #20880 | #34431 | `UnitIdle` | 4 |
| 固定翼（陆基 264 / 舰载 15） | #32311 | #45208 | `UnitAirplaneIdle` | 12 |
| 上述单位的公司（含 23 个 FOB 公司） | #58982 | #81173 | `CompanyInit` | 4 |
| 固定翼的公司（279） | #77122 | #91302 | `CompanyInit` | 12 |
| 23 个 FOB 建筑（`Building_FOB_*`，`TUniteDescriptor`） | #20880 | #34431 | `UnitIdle` | 4 |
| `WargameGroup` 单例 | **无 selector** | #114257 | `GroupIdle` | （不写） |

**最稳的模板**：T-34 单位 `#20880+#34431`；它的公司 `#58982+#81173`。直接在这两对链上克隆/改，别从 Group 件学。

### 9.2 浏览（/unit）

1. 打开 `Unit_T34_85M #19914` → 模块表 `Modules['StateEngine']`（0 基第 22 项）→ `TModuleSelector #20880` 页（可看 ControllerName、Selection=[#34410]、Default）。
2. 点 `Default` → `TStateEngineModuleDescriptor #34431` 页：4 个声明属性（3 个有值）可直接改；**没有子模块**（无 ObjectReference）。
3. 只想看公司：`Company_T34_85M #53657` → `Modules[3] StateEngine` → #58982 → #81173。

### 9.3 只改一个单位：同时克隆 selector + descriptor

**在 NDF 对象层（结构上必须这样做）**：

1. 克隆 `TModuleSelector #20880`（复制 ControllerName、Selection=[#34410]）→ 新 selector S。
2. 克隆 `TStateEngineModuleDescriptor #34431` → 新 descriptor D；改 D.InitialStateId / D.StateEngineUpdateMode（一次只改一个）。
3. S.Default → D（S.Selection 继续指向共享的 #34410；不要克隆/改 #34410，除非专门测 filter）。
4. 单位 `Modules['StateEngine']` 的值从 #20880 改指 S。

> 只克隆 D 而不把 selector 的 Default 改指 D，单位还是读原 #34431，改动**不生效**。

**现有 project/unit_editor 模型（2026-12 尚不能导出 NDF，只做建模/校验）**：它把 selector 抽象成模块链接的 `controller/default/selection` 三元（`import_unit` 导入 `Unit_T34_85M` 后 StateEngine 链路是 `{"controller":"StateEngineController","default":{"$ref":"tstateenginemoduledescriptor_34431"},"selection":[{"$ref":"tmoduleselectorfilter_34410"}]}`）。可以：

```powershell
python core\unit_editor.py clone-module tstateenginemoduledescriptor_34431 --id g_se
python core\unit_editor.py set g_se InitialStateId str:UnitIdle
python core\unit_editor.py set g_se StateEngineUpdateMode 4
python core\unit_editor.py link Unit_GuideTank StateEngineController g_se
python core\unit_editor.py check
```

（`link` 只把该 link 的 `default` 换成 `g_se`，`selection` 保留；`clone-module` 只克隆 descriptor——在 project 里 selector 不是独立模块。公司实体如果也要改，同理克隆对应公司 StateEngine 的 descriptor 并 link；确保 mode 和单位成对。）

### 9.4 改 archetype / 跨类型转换

- **地面→固定翼（或反向）**不是改 2 个数字就行的：要同时处理单位与公司的 StateEngine（`UnitIdle` 4 ↔ `UnitAirplaneIdle` 12；公司仍 `CompanyInit`，mode 4↔12）+ 移动处理器（`MouvementHandlerAirplane` 等）+ `AttacheAeroport` + `FlareModule` + 可能的 `MissileCarriage` + 公司的 `Airplane` 模块等。先读完这些类的深档；StateEngine 只是其中一个一致性问题。
- **FOB**：`Building_FOB_*` + `Company_FOB_*` 仍走 #20880/#58982 与 UnitIdle/CompanyInit、mode 4；不要给它们另找“building 状态机”。
- **Group**：只有 #114257 一份，没有 per-group 克隆/选择入口；改它会全局影响。

### 9.5 修改的验证

- `python core\unit_editor.py check` 只能查声明/引用结构；**不能**验证状态名在 EXE 里存在、也不验证实机行为。
- 进游戏前至少查：selector.ControllerName == descriptor.ControllerName；unit/company 的 mode 成对；InitialStateId 在 §8.1 的状态池中；Modules 的 key 是 `StateEngine`（Group 为 `StateEngineGroup`）。
- 实机实验必须用一次性副本/独立存档；全部 7 个实验见 §11，状态 **not_run**（没有启动游戏）。

## 10. 坑 / 共享清单

1. **共享必克隆**：#34431 服务 1,948 单位、#81173 服务 1,948 家公司、#45208/#91302 各 279；#20880/#32311/#58982/#77122 同样。直接改名/改值影响全库。
2. **别把 `UnitIdleManagerDescriptor`（炮塔待机扫视）当成本类**；T-34 炮塔的 `#59092` 不是状态机。
3. **单位 ≠ 公司**：单位是 `UnitIdle`/`UnitAirplaneIdle`，公司是 `CompanyInit`。别用 #81173 给单位、别把 `CompanyInit` 填进单位。
4. **12 只给固定翼**：全库只 279+279 个槽；非固定翼/普通公司全 4。别把 mode 当开关；单位与公司成对改。
5. **按 key 不按 index**：StateEngine 槽位置在 #20880 的持有者里从 20 到 25 都有（22 最多）；T-34 是 0 基第 22（1 基第 23），A-10 是 0 基第 23。`StateEngineGroup` 只在 WargameGroup 的 Modules[1]（直挂）。
6. **Group 缺 mode 是原样**：不要给 #114257 补 `StateEngineUpdateMode`，也不要改挂 selector；它没有 `Selection`、没有 `Default` 这一层。
7. **#34410 不是本类字段**：它被 3,741 个 selector 引用（StateEngine 只 4 个）；不要改 filter/condition。ParamId=11 1/2 未解。
8. **NDF 没有状态表**：`InitialStateId` 不能凭空造状态；名字应来自 EXE 状态池；拼错/跨类型的后果未实测（推测报错/加载失败/卡死，不要正式 build 上试）。
9. **不要给常规 4 件加 `_ShortDatabaseName` 或 `InitStage`**：前者原版只 Group 写；后者根本不是本类字段（在 TIAStratModuleDescriptor 等类上）。任何未声明字段会被校验打回。
10. **#114243 无 NDF 入边 ≠ 可删**：`TUniteDescriptorConstantes.GroupUnitDescriptor → #114246 → #114257` 是唯一 Group 链；全库没有第二个 Group 可替代。
11. **project 编辑器不能回写 NDF**（`UNIT_AUTHORING_GUIDE.md:12`）：`link`/`clone-module` 后的 `check` 通过 ≠ 能打包。落地仍需社区工具/后续导出实现。
12. **TableString 语法**：unit_editor 里写 `str:UnitIdle`（不是数字/hash/`@ref`）；`StateEngineUpdateMode` 是裸 UInt32（写 `4`/`12`）。
13. **别删 StateEngine 测“无关”**：2,204/2,204 AuSol、2,227/2,227 公司、FOB、Group 全都有；它是全勤核心槽之一（UNIT_AUTHORING_GUIDE §3.3 的 2,204 全勤 21 个 controller 之一）。删除后果见 SE-T5，未测。
14. **WargameGroup 不是可出兵卡**：无 Factory、无 CompanyUnit；不要把它当单位模板复制。

## 11. 实验规格（全部 status=not_run；由 lead 统一测试通道执行）

| id | 做什么 | 判定目标 |
|---|---|---|
| **SE-T1-updmode-4-12** | 克隆 T-34 单位与公司的 StateEngine 链；A 只把两者 mode 4→12（InitialStateId 仍 UnitIdle/CompanyInit）；B 对 A-10 单位与公司 12→4；C 分别试 8、0。进遭遇战观察出生/待命/Move/Stop/Attack/飞机起飞返航。 | 4 vs 12 是不是空中更新标志；12=4\|8 是否位标志；单位与公司失步会怎样。 |
| **SE-T2-initstate-values** | T-34 克隆：A 单位 InitialStateId→UnitOutWorld / UnitStunned / UnitAttack2（EXE 都有该串）；B →CompanyInit；C →`ZZZ_NoSuchState`；D 飞机 →UnitIdle / UnitOutWorld。看日志（StateEngineUpdater / StateId）。 | 是否有状态表校验；非法串/跨类型是报错、崩溃还是回退；哪些状态可做起点。 |
| **SE-T3-company-airplane-init** | A-10 公司链 #77122→#91302：A CompanyInit→CompanyAirplaneInit，mode 12；B 同 A 但 mode 4；C 保持 CompanyInit，mode 4；D 原样对照。看飞机公司出生/起飞/返航/编队命令。 | mode 12 是否把 CompanyInit 导向 CompanyAirplaneInit 等 air 子图；航空连真正入口。 |
| **SE-T4-clone-selector-wiring** | 克隆 #20880+#34431，selector.Default→克隆 descriptor，Modules['StateEngine']→克隆 selector。对照：只克隆 descriptor 不改 Default；Modules 直挂 descriptor（不经 selector）；克隆 selector 但 Selection=[]。进军械库/实战。 | 正确改法是否必须同时改 Default；selector 是否必需；Selection=[] 是否无条件。 |
| **SE-T5-remove-stateengine** | 克隆 T-34 删 `Modules['StateEngine']`；另克隆公司删其 StateEngine；另把 selector.Default 置空。分别载入、进军械库/遭遇战、下 Move/Stop/Attack。 | 状态机是不是硬性必需；无它时加载失败/不可出生/无命令/崩溃？ |
| **SE-T6-group-idle** | 改 #114257：A GroupIdle→GroupOrder；B →CompanyInit；C 补 mode=4；D 克隆 #114257/#114246 并改 #114243.GroupUnitDescriptor 指克隆。用多公司编组下 Group Move/Attack/Stop/Merge/Regroup。 | WargameGroup 是否普通编组模板；GroupIdle 是否唯一合法起点；Group controller 是否忽略 mode。 |
| **SE-T7-controller-mismatch-and-missing-mode** | T-34 克隆：A 删 mode；B mode=0；C descriptor.ControllerName=StateEngineGroupController；D 只改 selector.ControllerName=StateEngineGroupController；E 只改 descriptor.ControllerName 为其它已存在 controller 名。逐档进军械库/实战。 | 缺省 mode 是否=0；selector 与 descriptor 同名是否硬配对；错误 controller 的失败形态。 |

## 12. 未解问题

1. **`StateEngineUpdateMode` 4/12 的真实语义**：位标志（4 基础 | 8 空中）？更新频率（每 4/12 tick）？更新通道/表的枚举？无文档、无反汇编定位；8/0/缺省的行为未知。
2. **Group 为什么没有 UpdateMode / selector**：StateEngineGroupController 是独立更新路径（RTTI 有 `TStateEngineUpdateGroupUnitsCustomData`）还是缺省 0 即可？Group 直挂和 selector 的差别？
3. **InitialStateId 的校验/失败形态**：状态名查找是固定表吗？拼错、用别的实体 type 的状态名、390 个 EXE 串之外的名称 → 报错/崩溃/回退？
4. **航空连公司为何写 `CompanyInit` 而不是 `CompanyAirplaneInit`**：Mode=12 是否自动导向 `CompanyAirplaneInit`/`CompanyAirplaneOutWorldOrder*` 状态？后者何时使用？
5. **`_ShortDatabaseName` 的用途**：只在 Group 件、EXE 无该字面量；运行时读吗？为什么普通 4 件不写？
6. **ParamId=11 的 1/2 是什么场景**（`#34410` 的 OR 门）；未命中时 StateEngine 模块是回退 Default、消失还是整个单位不可用？（转 TModuleSelector TS1/TS2）
7. **删除 StateEngine 的后果**（单位/公司/Group）；是否硬依赖；会不会像删 GroupableUnit 那样导致特定崩溃（rd_mod 有 GroupableUnit 崩溃先例，但 StateEngine 没测试）。
8. **状态图/订单 token 能否在 NDF 侧扩展或新增状态**？EXE 状态名/46 订单名是编译期池；`TStateEngineModuleDescriptor` 只能选初始状态名。是否有别的模块/脚本注册新状态路径？无证据。
9. **WargameGroup 的玩法身份**：多公司编组（Ctrl+数字）还是 Army General battle group？DATA_MODEL 的“战斗群”只是注记；需实测什么操作会用到它。
10. **单位/公司 mode 不一致的后果**：全库 2,227 对无例外；单侧改（如单位 12/公司 4）会怎样？是否有同步检查/更新节拍失配。
11. **跨类型 conversion 的首个卡点**：地面↔固定翼时，除了 4 个状态值外到底还需哪些模块（MouvementHandlerAirplane、AttacheAeroport、Flare、MissileCarriage、Company Airplane、Airplane…）；StateEngine 是否首先报错。
12. **23 个 FOB 为何走普通 UnitIdle/4（不是某种 building 状态）**：是安装/搬迁/补给都复用单位状态机，还是仅因为其 TUniteDescriptor 也按 unit 运行？`Building_FOB_*` 无 `UnitMovingType` 但走 #20880。

## 13. 来源（查过什么）

- `docs/modules/DEEP_PLAN.md` §2（深度标准）、§3（只读边界）；`data/reports/schema_reference.json` → `TStateEngineModuleDescriptor`（objects=5，4 props）。
- `docs/UNIT_SCHEMA.md:428`（5 实例 / 4 声明）；`docs/modules/05-identity-logic.md:198-213,298`（旧浅层结论+E1/E2）；`docs/modules/00-overview.md:47,60-65`。
- `docs/UNIT_AUTHORING_GUIDE.md:8-15`（编辑器不能回写 NDF）、`:201-236`（T-34 模块表第 23 条）、`:420-486`（clone-module / link / check）；`docs/NDF_DATA_GRAMMAR.md:229-285,595`。
- `docs/modules/deep/TModuleSelector.md`（#34410 的 3,741 selector、ParamId 11 未定）、`docs/modules/deep/TCompanyUnitModuleDescriptor.md:152,188,240,292,353`（公司的 2 个 StateEngine、mode 分布、共享）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:79,115`；`ENGINEER.md:31,35,40-43`；`fpv.md:109,166`；`FPV.md:42`；`development/logs/2026-12-10-engineer.md:12`。
- `archive/shelved/reverse_engineering/re_rtti.txt:7607-7647,13869`（StateEngine RTTI 家族）。
- `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe` 只读字符串扫描：见 §8.1 的 offset 表（0x15a543c、0x15a5458、0x15ac480/0x15ac498、0x15b03c8-0x15b03f8、0x15b044c-0x15b0730、0x15b0740/0x15b0758/0x15b0e30/0x15b180c、0x15b3060-0x15b3126）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`、`decks.md` 逐行读（**无** StateEngine 条目）；Toolkit 仓库全搜 `StateEngine|InitialStateId` 0 命中。
- `archive/research/rd_mod-src` 全搜 `StateEngineUpdateMode|InitialStateId|GroupIdle|UnitAirplaneIdle` 仅 `DATA_MODEL.md`。
- Web 搜索 `StateEngineUpdateMode` / `InitialStateId` / `TStateEngineModuleDescriptor` / `UnitAirplaneIdle` / `StateEngineGroupController` / `Wargame Red Dragon StateEngine modding`：无 WGRD 相关社区文档/源码。
- 数据重算：`%TEMP%\se_analysis\*.py`（只读 `data/ndf/everything.ndfbin`；5 实例/入边/selector 使用量/filter/T-34 链/配对/EXE 字符串扫描），未改仓库其它文件。
