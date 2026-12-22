# TGroupModuleDescriptor · 组模块描述符（WargameGroup · GroupModule 槽）（深度档案）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-groupmodule` · 状态 **needs_test** · 置信度 **确定**（类结构 / 唯一实例 / 值分布 / 引用 / 入口 = 只读全量重算；运行期语义为强推断，未实测）
>
> 机器可读版：[TGroupModuleDescriptor.json](../../../data/modules/deep/TGroupModuleDescriptor.json)
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top-level / 15,874 EXPR 导出）＋ `data/reports/schema_reference.json` ＋ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785…ecde`，只读静态）＋ 既有深档 ＋ rd_mod / WGRD-Mod-Toolkit 文档。**本轮未启动游戏、未改 NDF、未改 EXE；tests 全部 not_run。**

## 0. 一句话

**全库唯一的组级模块描述符 #114256 只写两个 TableString（`_ShortDatabaseName=WargameGroupModuleDescriptor`、`ControllerName=GroupController`），被 WargameGroup 实体 #114246 直接挂在 `Modules[0]{GroupModule}`；0 条 ObjectReference 出边、0 个 selector、没有成员表或任何数值字段。** 类名与 EXE RTTI 指向 native `TGroupModule`（推测它把组实体交给该运行时类），真正公司侧的「可编组」状态模块是同库的 `TGroupableUnitModuleDescriptor #81175`，不是本类。

| 项目 | 全库复算结果 |
|---|---:|
| 类 / class_id | `TGroupModuleDescriptor` / **288** |
| 实例 | **1**（`#114256`；top=True；无 `ClassNameForDebug`） |
| 声明属性 | **2**：`_ShortDatabaseName`(1609)、`ControllerName`(1610) |
| 填充 | **2/2 = 100%**；未知 prop 0；无 ObjectReference / List / Map 子值 |
| 唯一值 | `_ShortDatabaseName`=`WargameGroupModuleDescriptor`；`ControllerName`=`GroupController` |
| 出边 / 入边 | **0 / 1**（唯一入边：WargameGroup `#114246.Modules[0]{GroupModule}`） |
| 用它的 TModuleSelector | **0**（全库没有 ControllerName=`GroupController` 的 selector） |
| 宿主 | `#114246 TUniteDescriptor`（`ClassNameForDebug=WargameGroup`；WorldIndex=1；双槽） |
| 上游 | `TUniteDescriptorConstantes #114243.GroupUnitDescriptor`（#114243：top、0 NDF 入边、TSingleton） |
| 宿主闭包 | **3 个对象**：`#114246 → #114256 / #114257` |
| T-34 可达 | **否**（T-34 #19914 25 槽无本类；其公司 #53657 第 5 槽是 GroupableUnit→#81175） |

## 1. 它在哪：对象图（全部为 ObjectReference 边，除 EXPR 另注）

```text
TUniteDescriptorConstantes #114243   (class TUniteDescriptorConstantes；top=True；无 EXPR；0 条 NDF 入边；RTTI: TSingleton)
├─ TeamUnitDescriptor      → TModularUnitDescriptor #114244   _ShortDatabaseName=WargameTeamUnitDescriptor   WorldIndex=2
│                              EXPR $/GFX/Everything/WargameTeamUnitDescriptor；8 个 Modules 槽（TeamAirport…LinkAlliance）
├─ AllianceUnitDescriptor  → TModularUnitDescriptor #114245   _ShortDatabaseName=WargameAllianceUnitDescriptor WorldIndex=3
│                              EXPR $/GFX/Everything/WargameAllianceUnitDescriptor；1 个 Modules 槽（AllianceDescription）
└─ GroupUnitDescriptor     → TUniteDescriptor #114246   ClassNameForDebug=WargameGroup
                               _ShortDatabaseName=WargameModularUnitGroupDescriptor
                               EXPR $/GFX/Everything/WargameModularUnitGroupDescriptor
                               DescriptorId=00000000000000000000000012000000  (4×LE u32 = 0,0,0,18)
                               WorldIndex=1
                               Modules = List[2]:
                                 [0] {GroupModule:      → TGroupModuleDescriptor #114256}     ← 本类（唯一入边）
                                 [1] {StateEngineGroup: → TStateEngineModuleDescriptor #114257}
                                                           {_ShortDatabaseName=WargameGroupStateEngineDescriptor,
                                                            ControllerName=StateEngineGroupController,
                                                            InitialStateId=GroupIdle}   （无 StateEngineUpdateMode）
```

- `#114256` 没有任何子对象可下钻：两个声明属性都是 TableString，`#114256` 出度 0，`m.find('WargameGroupModuleDescriptor')` 返回 `None`（短名不在 debug 索引；本类没有 `ClassNameForDebug`）。入口要么按类枚举（`class-objs TGroupModuleDescriptor`），要么从 `#114243` / `WargameGroup` 进入。
- `#114246` 可按 `m.find('WargameGroup')`、id、或 EXPR 路径 `$/GFX/Everything/WargameModularUnitGroupDescriptor` 定位。全库**没有第二个 WargameGroup**。
- 从 `#114246` 出发的完整 ObjectReference 闭包 = `{#114246, #114256, #114257}`（3 个对象、3 个类）；三者都 top=True，但**只有 #114246 有 EXPR 路径**（见 §4）。
- `#114243` 自身闭包 37 个对象 / 20 类（Team 分支展开 8 个模块，含 `TSoundManager #18436` 等；Alliance 分支 1 槽；Group 分支 2 槽）。`#114243` 没有 EXPR 路径、没有 NDF 入边，但 RTTI 明确是 `TSingleton<TUniteDescriptorConstantes>`（`re_rtti.txt` L7878–7879），不能因为“0 入边”删它。

## 2. 两个声明属性（全部，2/2）

| prop id | 属性 | 类型 | 填充 | 唯一值（STRG 索引） | 说明 |
|---:|---|---|---:|---|---|
| 1609 | `_ShortDatabaseName` | TableString | 1/1 | `WargameGroupModuleDescriptor`（STRG 29598） | 描述符内部短名；不是本地化文本；全库只出现 1 次 |
| 1610 | `ControllerName` | TableString | 1/1 | `GroupController`（STRG 29599） | 控制器分派键；全库只出现 1 次；全库 0 个 selector 用它 |

- 类**没有第三个属性**，也没有 `ClassNameForDebug`。`schema_reference.json` 的 `objects=1`，两字段 `used=1/total=1/fill=1.0`；`data/schema/unit_schema/class_schema_all.json` 的 `property_count=2`、`occurrences` 各 1。物理值类型为 `T_TABLESTRING(7)`。
- `schema_reference` 的 `samples` 是 **STRG 下标字符串**（`"29598"` / `"29599"`），不是字面值；比较/检索前必须解码。
- 与同类命名：`#114246._ShortDatabaseName=WargameModularUnitGroupDescriptor`、`#114257._ShortDatabaseName=WargameGroupStateEngineDescriptor`，同一 **Wargame\*** 命名族。**不是** `Descriptor_` 前缀——schema 通用文案的“Descriptor_ 前缀”对这里不适用（同 #114257 的深档结论）。
- 这两个值都只出现在 `#114256` 一处：全库 TableString 值统计 `GroupController`=1 次、`WargameGroupModuleDescriptor`=1 次。`#114243` 和 `#114246` 也不重复声明它们。

## 3. 引用图（全量递归扫描结论）

- **入边 1 条**：`TUniteDescriptor #114246.Modules[0]`，单键 map `{GroupModule: → #114256}`。
- **出边 0 条**：#114256 不引用任何对象。
- **无 selector**：全库 `TModuleSelector` 中 `ControllerName='GroupController'` 的数量为 **0**；`Default` 指向 #114256 的 selector 0 个；指向 #114256 的 filter/List/Map 边 0 条。`WargameGroup` 直接持描述符，不走 `selector→Default`。
- **共享**：全库仅 1 个 `TGroupModuleDescriptor` 对象、1 个宿主；它是 Group 模板的唯一配置对象——若运行期存在多个 Group 实例，只能共用这一份（未实测）。没有“多个不同 NDF 宿主共享同一个描述符”的情况，也没有可用来对照的第二份数据。
- **所属链**：`#114243.GroupUnitDescriptor → #114246 → #114256`。`#114243` 是 `TUniteDescriptorConstantes` 的唯一实例（3 字段全填：TeamUnitDescriptor #114244 / AllianceUnitDescriptor #114245 / GroupUnitDescriptor #114246），top-level、0 条 NDF 入边。

## 4. TOPO / EXPR：谁是命名入口

自行解析 `EXPR` 段（15,877 个节点 / 15,874 个带 oid 的导出，路径全唯一）：

| 对象 | top | EXPR 路径 |
|---|---|---|
| `#114243` TUniteDescriptorConstantes | True | **无** |
| `#114244` TModularUnitDescriptor | True | `$/GFX/Everything/WargameTeamUnitDescriptor` |
| `#114245` TModularUnitDescriptor | True | `$/GFX/Everything/WargameAllianceUnitDescriptor` |
| `#114246` TUniteDescriptor (WargameGroup) | True | `$/GFX/Everything/WargameModularUnitGroupDescriptor` |
| `#114256` TGroupModuleDescriptor | True | **无** |
| `#114257` TStateEngineModuleDescriptor | True | **无** |

- **有 EXPR 名的是宿主，不是本类**：想按名字拿 Group 模板用 `WargameModularUnitGroupDescriptor` 路径；想拿本类从 `#114246.Modules[0]` 进。
- `#114243` 三件套常量里的对象（Team/Alliance/Group）**各自有与 `_ShortDatabaseName` 逐字相同的 EXPR 名**；`#114243` 自己没有。这提示三件套对象可能既被常量字段引用、也可按 EXPR 名查找（哪一个是运行时主入口未证，见 §11）。
- 本类 `top=True` 但无 EXPR：不要把 top 当作“有名字/被使用”的充分条件；也不要因为没有 EXPR 就认为它没用——它是 Group 宿主的必需模块槽（推测，GRP-T1）。

## 5. 它做什么（结构证据 → 语义推断）

### 5.1 能确定的结构事实

1. 类名 `TGroupModuleDescriptor` + `ControllerName='GroupController'` + 唯一宿主 `WargameGroup` 的 `GroupModule` 槽 → 这是 **组实体（Group）的组级模块**。
2. 只有 2 个 TableString、没有数值/引用字段：所有“组员、成员数、上限、合并半径、间距、命令许可”都不在本类；这些在别处（公司编成 `TUnitListCompanyModuleDescriptor`、命令布尔 `TModernWarfareOrderableModuleDescriptor`、公司可编组状态 `TGroupableUnitModuleDescriptor`、步兵班 `TGroupeCombatModuleDescriptor`）。
3. 宿主 `WargameGroup` 的另一个槽是指向状态机：`StateEngineGroupController` + `InitialStateId=GroupIdle`（无 `StateEngineUpdateMode`）。所以 Group 有自己独立的 StateEngine 分支（`StateEngineGroup` 槽名，而不是普通单位/公司的 `StateEngine` 槽名）。
4. **EXE RTTI** 同时存在 `.?AVTGroupModule@IA@Eugen@@`（运行时类）、`.?AVTGroupModuleDescriptor@IA@Eugen@@`（描述符类）、`TPoolAllocation<TGroupModule>` 的 `TSingleton` 池；名字表有 `GroupControllerName`、`GroupModuleName` 常量。说明这不是纯注释/数据残留，而是 native 模块链的一部分。
5. **EXE 的 Group 状态名/订单名成套**：`GroupIdle`、`GroupOrder`、`GroupOrderFinished`、`GroupMove`、`GroupAttack2`、`GroupShoot`、`GroupMerge`、`GroupSplit`、`GroupSpread` 等（在 390 个状态名样式的池里，98 个 Group*）。同一池另有 42 个独立 `BattleGroup*` 名称 → Group 与 BattleGroup 是两套。
6. **EXE 的运行时类型**：`TNetworkActionCreateGroup`（创建组的网络动作）、`TStateEngineUpdateGroupUnitsCustomData`（组内各单位 custom data 更新）、`TGroupSelectionReminder(Resources)`（组选择提醒 UI）、`UTIACheckGroupUnitForSetCurrentOrderMessage`（AI 侧检查组单位当前订单）、`TCompanyAttack2GroupedMovementCustomData`、`TGameDesignAddOn_Group` —— 全都是“对局中把多个单位编成组”的旁证。
7. `TUniteDescriptorConstantes` 在 EXE 里是 `TSingleton`；`TeamUnitDescriptor`/`AllianceUnitDescriptor` 对应 `TModularUnitDescriptor`（WorldIndex 2/3），只有 `GroupUnitDescriptor` 用完整的 `TUniteDescriptor`（WorldIndex 1）。Group 是“经典 Wargame”会话层三件套中唯一走单位实体的层级。

### 5.2 强推断（未实测）

**WargameGroup 很可能是对局内多公司/多单位“组”的实体模板**，它在运行时由 `TGroupModule` 管理组级行为，由 `StateEngineGroupController` 驱动 Group* 状态；当玩家框选多支公司或使用编组/组命令时使用它。它**不像** Army General 的 BattleGroup——后者有自己的一整套 `TBattleGroup*` 类（`TBattleGroupDescriptionModuleDescriptor`、`TBattleGroupUnitListModuleDescriptor`、`TBattleGroupsManager` 等）与 BattleGroup* 状态名；`rd_mod` 的 `DATA_MODEL.md:115` 把 GroupModule 标成“战斗群”只是中文注记，不能当 Army General 的证据。

> 反方可能：它也可能是 Army General 战斗群的底层 `Group` 实体，或在两种模式都用。NDF 只有一个 Group 模板且没有模式字段；**只有 GRP-T1/T6 能判定**。

## 6. 与相近类的边界（最容易混的四个）

| 类 | 实例 / 宿主 | 要点 |
|---|---|---|
| **TGroupModuleDescriptor（本类）** | 1 个（#114256）；只被 WargameGroup #114246 持有；无 selector | Group 实体的组级模块；无参数；0 出边；无 EXPR |
| `TGroupableUnitModuleDescriptor` | 1 个（#81175）；`ControllerName=GroupableUnitController`；`TModuleSelector #58984`（Selection=[#34410]）→ 2,227 家 **公司** 的 `Modules['GroupableUnit']` 槽 | 公司侧的“可编组”状态模块；`#81175` 只有 1 条入边（#58984.Default）。**WargameGroup 没有 GroupableUnit 槽。** rd_mod FPV 记录删公司 GroupableUnit 会导致 BE4C2A 空指针崩溃（这是 #81175，不是本类） |
| `TUnitListCompanyModuleDescriptor` | 2,227 家公司；7 个实例共享 | 公司编成：`PorteurDescriptor`、`CompanyMergeRadius`、`NbUniteInCompagnieToSpawn/Max`、`EspaceEntreMembreCompany`、`CanBeSupplied`；**没有成员列表**（成员在运行时 C++ 容器） |
| `TGroupeCombatModuleDescriptor` | 372 个步兵班（372 个实例，全部 UnitMovingType=1） | 步兵班（squad）：行为/兵员数/成员武器模型等；**不是**公司/战斗群编组 |
| `TBattleGroup*` 族 | Army General 的战斗群领域（`TBattleGroupDescription…`、`TBattleGroupUnitList…`、`TBattleGroupBattleModule…`、`TBattleGroupsManager` 等） | 与 Group* 两套；不要把 `DATA_MODEL` 的“战斗群”译名当作同一物 |

- 本类与 `TGroupableUnitModuleDescriptor` **没有引用边**：一个在 `Group` 侧（Group 实体的模块），一个在 `Company` 侧（2,227 家公司的模块）。克隆普通公司/单位时，**不要**把 `GroupModule` 加到它们的 Modules 里当作编组开关；也不要去找一个不存在的 `GroupController` selector。
- `T-34-85M #19914`（TUniteAuSolDescriptor）：25 个 Modules 槽，**没有** `GroupModule` 与 `GroupableUnit`。其公司 `Company_T34_85M #53657`（TUniteDescriptor，8 槽）0 基第 5 条是 `GroupableUnit` → TModuleSelector #58984 → TGroupableUnitModuleDescriptor #81175。两个都不是 #114256。

## 7. EXE 静态证据（只读；`data/orig/WarGame3.exe.orig`，Build 131544）

> 地址为 PE VA（imagebase `0x400000`），除非标 file offset；全部来自只读字符串/交叉引用/pefile+capstone。**不是运行期验证。**

- **RTTI**（`re_rtti.txt`）：
  - L7087 `.?AVTGroupableUnitModuleDescriptor@IA@Eugen@@`
  - L7088 `.?AVTGroupableUnitModule@IA@Eugen@@`
  - L7089 `.?AVTGroupModule@IA@Eugen@@`
  - L7090 `.?AVTGroupModuleDescriptor@IA@Eugen@@`
  - L7091 `.?AV?$TPoolAllocation@VTGroupModule@IA@Eugen@@…@@`
  - L7092 `.?AV?$TSingleton@V?$TPoolAllocation@VTGroupModule@IA@Eugen@@…`
  - L7109–7110 `TGroupSelectionReminderResources` / `TGroupSelectionReminder`
  - L7370 `TNetworkActionCreateGroup`；L7642 `TStateEngineUpdateGroupUnitsCustomData`；L7086 `UTIACheckGroupUnitForSetCurrentOrderMessage`；L8940 `TCompanyAttack2GroupedMovementCustomData`
  - L7878–7879 `TUniteDescriptorConstantes` / `TSingleton<TUniteDescriptorConstantes>`（`#114243` 的 native singleton）
- **类名字符串**：`TGroupModuleDescriptor` file 0x15a915c → **VA 0x19a9d5c**，唯一 push xref 在 **0xac10a3**；紧邻前一个字符串是 `TGroupableUnitModuleDescriptor`（file 0x15a912c → VA 0x19a9d2c，xref 0xac1153）。
- **类工厂/构造**（`#114256` 的 class factory）：函数 **0xac1040** 内 push 0 / 0x18 / 0x19a9d5c / 0xac3070 / [0x20494c4] 后 call `0x54f140`，结果写 `0x2046fd4`；ctor **0xac3070** 先 call base `0xb05f30`，再写 vtable **0x19a9c88**。按此它分配 0x18 字节的对象、有 factory/ctor/vtable（描述符 native 类存在）。
- **controller / module 名常量**：
  - `GroupControllerName` file 0x15a5290 → **VA 0x19a5e90**，xref **0xa83987**（与一串 `…ControllerName` 在同一注册块里）
  - `GroupModuleName` file 0x15ac354 → **VA 0x19acf54**，xref **0xb1d003**（与一串 `…ModuleName` 同块）
  - `GroupableUnitControllerName` VA 0x19a5e58；`StateEngineGroupControllerName` VA 0x19a6058
  - 注意：这些是带 `Name` 尾缀的 C++ 注册常量名，**不是 NDF 里 `GroupController` 值的字面**（EXE 里没有精确的 `GroupController\0`）。
- **Group 状态名**（`Group*` 98 个，来自 `TStateEngineModuleDescriptor.md` §8 的统计）：`GroupIdle` @file 0x15b0758，`GroupOrder` @0x15b0764，`GroupOrderFinished`，`GroupAttack2` @0x15b2330，`GroupMove` @0x15b23a0，`GroupShoot` @0x15b23f8，`GroupMerge` @0x15b2438，`GroupSplit` @0x15b26b0。同池 `BattleGroup*` 42 个为另一套。
- **数据侧专名在 EXE 中 0 命中**：`WargameGroup`、`WargameGroupModuleDescriptor`、`WargameModularUnitGroupDescriptor`、`WargameGroupStateEngineDescriptor` 的 ASCII 与 UTF-16LE 都搜不到 → 这些是 NDF/EXPR 侧标识，不能拿来当 runtime 字符串证据。

## 8. 怎么用 / 怎么改

### 8.1 读链与定位（编辑器视角）

- 表编辑器：按类枚举 `class-objs TGroupModuleDescriptor` → 唯一 `#114256`；或从 `TUniteDescriptorConstantes #114243` → `GroupUnitDescriptor` → `WargameGroup #114246` → `Modules[0]{GroupModule}`（`m.find('WargameGroup')` 可用）→ `#114256`。
- 对象页只会显示两个字符串字段，没有子模块；这是正常的，不是导入器漏字段。`#114256` 没有 `ClassNameForDebug`，`m.find('WargameGroupModuleDescriptor')` 会返回 `None`。
- 宿主 `#114246` 是 TUniteDescriptor（不是 TUniteAuSolDescriptor）；无 `UnitMovingType`、无 `Factory`/`CompanyUnit`/`ProductionPrice`/`MotherCountry`，**不是可部署兵卡**。

### 8.2 普通拼装：不要用本类

- 给普通单位/公司加模块、改属性时，本类**不参与**；T-34 的 25 个槽和 T-34 公司的 8 个槽都没有它。要在单位/公司层面影响“能否编组/合并/拆分”，优先看公司侧：
  - `TGroupableUnitModuleDescriptor #81175`（全部 2,227 家公司共享，经 selector #58984；删它导致过 BE4C2A 崩溃的实测记录见 rd_mod FPV）；
  - `TModernWarfareOrderableModuleDescriptor` 的 `CanMerge`/`CanSplitCompany`/`CanFollowFormation`/`CanSpread` 等命令许可布尔（rd_mod FPV 在克隆公司上禁用命令的实测）；
  - `StateEngine #81173`（CompanyInit）/`StateEngineGroup #114257`（GroupIdle）等状态机入口。
- 不要往普通单位/公司 `Modules` 里添加 `GroupModule` 来“获得编组能力”。原版没有 `ControllerName=GroupController` 的 selector，只有 WargameGroup 直挂；强行添加的后果未测（GRP-T5）。

### 8.3 改 Group 模板（仅实验；全部未测）

原版整个 Group 分支只有 3 个对象（#114246/#114256/#114257），#114256 与 #114257 全库各只有这一份且仅被 #114246 引用。**先备份，只在隔离副本上改；优先整链克隆。**

1. 克隆 `#114246`、`#114256`、`#114257`（需要时也克隆 `#114243`），给新 `WargameGroup` 一个新的 16 B `DescriptorId`（原版 `(0,0,0,18)`；全库 `DescriptorId` 无重复）。
2. 把新 `#114246.Modules[0]` 指新 `TGroupModuleDescriptor`、`Modules[1]` 指新 `TStateEngine`。
3. 让入口指向新的 WargameGroup。两条候选路径：常量 `#114243.GroupUnitDescriptor`，或 EXPR `$/GFX/Everything/WargameModularUnitGroupDescriptor` 的 oid（当前 core 的 `ndf_build.clone_object` 不生成/不改 EXPR 路径，也**没有现成的 EXPR 写 helper**；只 clone 对象不会自动被用到）。
4. 运行时是否接受第二个 Group 模板/多个 Group 实例：未知。**别承诺“克隆一个 Group 就能用”。**（GRP-T4/GRP-T7）

### 8.4 改字段（只对克隆做）

- `ControllerName`：唯一合法观测值 `GroupController`。没有 selector 侧需要配平，因为本类不存在 selector；不要改成 `GroupableUnitController`（公司侧）、`StateEngineGroupController`（状态机槽）或新造名字。改错可能加载失败、静默失效或崩溃（GRP-T2）。
- `_ShortDatabaseName`：纯数据标识（STRG 索引 29598）；改它不会断 NDF 引用（引用按 id）。原版这个值在 EXE 0 命中，可能是编辑器/导出用名；要改就保持同类风格（`Wargame*Descriptor`）并为克隆起唯一新名（GRP-T3）。
- 不要给本类添加 `Selection`/`Default`/`InitStage` 等 selector 属性；schema 只允许 2 个属性，NDF 是严格 schema（全库 0 次越界，见 NDF_DATA_GRAMMAR §1.3）。

## 9. 坑（速查）

1. **名不副实**：本类不是“编组/组员管理表”，两个字符串外什么也没有；不要在这里找成员数/上限/半径。
2. **不是 TGroupableUnitModuleDescriptor #81175**：那是公司侧共享状态模块（2,227 家公司，selector #58984）；删它曾导致 BE4C2A 崩溃（rd_mod FPV）。本类只有 WargameGroup 一个持有者，无双实例共享。
3. **没有 TModuleSelector**：全库 `ControllerName='GroupController'` 的 selector 0 个；`WargameGroup.Modules[0]` 直挂描述符。别按 20/25 的单位 selector 直觉去补 `Selection/Default`。
4. **0 入边的上游别删**：`#114243`（0 NDF 入边、top、TSingleton）→ `GroupUnitDescriptor` → `#114246` → `#114256` 是唯一 Group 链；全库没有第二个 WargameGroup。
5. **短名不带 `Descriptor_`**：`WargameGroupModuleDescriptor` 是原版命名的例外；不要“修正”成 `Descriptor_...`。
6. **`ControllerName` 不是槽名/类名/别的 controller**：槽键=`GroupModule`，类=`TGroupModuleDescriptor`，控制器=`GroupController`，三者都不同。
7. **两个字符串都只出现 1 次**且只在 #114256；直接改原版会波及整个 Group 模板（虽然目前只有一个模板）。
8. **WargameGroup 不是可部署卡**（无 Factory/CompanyUnit/价格/国家）；不能当普通单位模板。
9. **别把 DATA_MODEL 的“战斗群”当 Army General BattleGroup**：`TBattleGroup*` 是独立的一整套类与状态；是否 Group 只在遭遇战/联机用，见 GRP-T6。
10. **top=True 不等于有 EXPR 名**：本类 top 但无 EXPR，`m.find` 短名返回 None。
11. **别把 Team/Alliance 混进来**：`#114244/#114245` 是 `TModularUnitDescriptor`（WorldIndex 2/3）；只有 Group 是 `TUniteDescriptor`（WorldIndex 1）。
12. **地址只对本 EXE**：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785…ECDE`）；另一个构建/另一层 NDF 未核。

## 10. 未知项（open_questions）

1. **玩法身份**：WargameGroup 是对局内多公司/多单位编组（Ctrl+数字/框选/Group 命令），还是 Army General 的 battle group？数据层级/RTTI 更偏 Group*，未实测（GRP-T6）。
2. **TGroupModule 的职责**：是否持有组员集合？如何转发 Group 订单？未定位读取 `TGroupModuleDescriptor`/消费 `ControllerName` 的函数，只知道 RTTI、池单例、Group* 状态名。
3. **ControllerName 的校验**：换名字后是加载失败、静默失效还是崩溃？
4. **`_ShortDatabaseName` 的用途**：EXE 0 命中；是否只给编辑器/导出，改了会怎样？
5. **入口优先级**：`TUniteDescriptorConstantes` 是 TSingleton 但 0 入边、0 EXPR；与 EXPR `WargameModularUnitGroupDescriptor` 谁主谁备？还是两者都要（GRP-T7）？
6. **为什么 Group 用 TUniteDescriptor 而不是 TModularUnitDescriptor**（Team/Alliance 都用后者）？
7. **运行期实例数/池语义**：是否每个 Group 一个 TGroupModule？`TPoolAllocation<TGroupModule>` 何时创建/回收？
8. **能否新增第二个 Group 模板**：clone + 新 DescriptorId + 常量/EXPR 重指是否可行？
9. **ModernWarfare/战役侧是否使用本类**：RTTI 有 `TModernWarfareVariableUnitGroupManager`、`TGroupSelectionReminder_ModernWarfare`，但 NDF 只有 classic WargameGroup 一个。
10. **其它 ndfbin/层**：本轮只全量扫了 `everything.ndfbin` + EXE 字符串，未逐文件扫全 VFS 的 2,664 个 ndfbin；其它层/语言/构建是否有副本未知。

## 11. 实验规格（全部 not_run；由 lead 统一测试通道执行）

| id | 优先级 | 实验 | 判读 |
|---|---:|---|---|
| **GRP-T1-remove-groupmodule** | P0 | 隔离副本：从 `#114246.Modules` 删 `GroupModule`→#114256（保留 #114257/#114243）；对照原版。遭遇战：框选多公司/编组/Group Move/Attack/Stop/Merge/Regroup/Split；记录加载报错、崩溃日志、哪些操作失效。 | 加载即崩/组操作全失效 → TGroupModule 是 Group 运行期必需；无差异 → 无参占位或另有路径。 |
| **GRP-T2-controller-name-mismatch** | P1 | 副本 A/B/C 把 #114256.ControllerName 改为 `GroupableUnitController` / `StateEngineGroupController` / 不存在的 `GroupControllerX`；保留短名与宿主；加载+分组操作。 | 全部失效/报错 → 名字必须匹配 native `GroupController`；部分可用 → 字符串可复用（可能性低）。 |
| **GRP-T3-shortname-only** | P2 | 只把 #114256._ShortDatabaseName 改为 `WargameGroupModuleDescriptorX`；其余不动；进游戏/编辑器，看日志、导出名、调试显示、分组是否照常。 | 无差异 → 不读；有差异 → 名字参与查找/日志。 |
| **GRP-T4-clone-group-chain** | P1 | 克隆 #114243/#114246/#114256/#114257；新 WargameGroup 新 16 B DescriptorId；分『只改 #114243.GroupUnitDescriptor』『只改 EXPR `$/GFX/Everything/WargameModularUnitGroupDescriptor` 的 oid』『两者都改』三组。需要 EXPR 写助手（core 目前没有）。 | 某一路径生效 → 引擎取得模板的方式；两路都需/都失效 → 判断入口与备份。 |
| **GRP-T5-add-to-company** | P2 | 克隆普通 TUniteDescriptor 公司（如 `Company_T34_85M #53657`），在 Modules 尾加 `GroupModule`→#114256（先直挂；再试 `TModuleSelector.ControllerName=GroupController → Default #114256`），保留 GroupableUnit。看加载、选中、下令、是否新增组行为或崩溃。 | 有变化 → 模块存在即生效且不要求 WargameGroup；无变化/报错 → 仅对 WargameGroup 实体有效。 |
| **GRP-T6-group-vs-battlegroup-mode** | P1 | 原版与 GRP-T1 副本在两种模式做相同操作：A 联机/遭遇战框选多公司、Ctrl+数字/编组/Group 命令；B Army General 战役的战斗群编成/交战/下令。记录哪种操作触发报错/失效/日志（关注 TGroupSelectionReminder、TStateEngineUpdateGroupUnitsCustomData）。 | 仅 A 受影响 → 对局内 group；仅 B 受影响 → battle group 底层；都无差异 → 需其它日志。 |
| **GRP-T7-entry-singleton-vs-expr** | P2 | 副本：A 保留 #114243 但把 GroupUnitDescriptor 改空/改指 Team #114244；B 只把 EXPR `WargameModularUnitGroupDescriptor` 的 oid 改成 0xFFFFFFFF（对象仍在 TOPO/被 #114243 引）；C 两者都断。看启动/进入对局/分组行为。 | 区分从 TSingleton 的 GroupUnitDescriptor 字段取模板 vs 按 EXPR 名查找，或两者兼需。 |

## 12. 社区 / 文档检索记录

- `archive/research/WGRD-Mod-Toolkit-src` 整仓 grep `TGroupModuleDescriptor|GroupController|WargameGroup|GroupModule` = **0 命中**；`parameters/units.md` 里只有泛泛的 "group test"/"Group fuel"（士气/油料语境，与本类无关）。
- `archive/research/rd_mod-src`：仅 `development/docs/DATA_MODEL.md:115` 记 `GroupModule | TGroupModuleDescriptor | 1 | 战斗群`；其余命中是公司侧 `TGroupableUnitModuleDescriptor` 的 WSD 导出（`ztz99a_chi` 等）与 `FPV.md`/`fpv.md`（删公司 GroupableUnit 崩溃）。无本类字段级资料。
- 旧浅层 `docs/modules/05-identity-logic.md` L198–213 只覆盖 `TStateEngineGroup`（#114257，GroupIdle），**没有** TGroupModuleDescriptor 条目；`00-overview.md` 也未提本类。
- Web（2026-12-22）：`"TGroupModuleDescriptor" Wargame Red Dragon`、`"WargameGroupModuleDescriptor"`、`"GroupController" "Wargame" "Red Dragon" modding`、`Wargame Red Dragon modding GroupableUnit GroupModule unit groups` —— 没有字段级 WGRD 资料。抓取了 TK3600 cheat sheet（无 GroupModule/本类；只有常规 modding 备忘与 "battlegroup manager" 背景），其余为通用 modding 指南。
- 相关深档（本仓库）：`TStateEngineModuleDescriptor.md` §7（WargameGroup 双槽 / GroupIdle / SE-T6）、`TUniteDescriptor.md` L62/L223、`TModularUnitDescriptor.md` L24–66/L160–165（#114243 三件套）、`TCompanyUnitModuleDescriptor.md`（GroupableUnit #81175/#58984/2,227 家）、`TUnitListCompanyModuleDescriptor.json`、`TGroupeCombatModuleDescriptor.json`。

## 13. 复核方法（只读，均在 `%TEMP%` 脚本）

```python
import sys; sys.path.insert(0, r"core")
from table_store import TableStore
import ndf
st = TableStore(); m = st.m; n = m.n

o = m.by_id[114256]
assert m.cls(o) == "TGroupModuleDescriptor" and o.top
for pid, v in o.props:
    print(m.pname.get(pid), v.type, n.strings[v.value])   # 两个 TableString

# 入边（递归 List/MapList/Map 的 key、value）；本次结果=1，仅 114246.Modules[0]{GroupModule}
def walk(v, out):
    if v.type == ndf.T_OBJECTREF: out.append(v.value[0])
    elif v.type == ndf.T_LIST:
        for x in (v.items or []): walk(x, out)
    elif v.type == ndf.T_MAPLIST:
        for k, x in (v.items or []): walk(x, out)
    elif v.type == ndf.T_MAP:
        walk(v.items[1], out)
out = []
for x in n.objects:
    for pid, v in x.props: walk(v, out)
# ...按目标 id 见 #114256 的来源

# EXPR（节选）：tree = n.data[off:off+size]，节点 (u32 token,u32 oid,u32 count,count×rel offset)
# token → n.trans[token]；本例 114246 → ['$/GFX/Everything/WargameModularUnitGroupDescriptor']
```

- 数据口径：`126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top / 15,874 EXPR 导出`；文件 SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`。
- EXE 侧：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，imagebase 0x400000），只读 `pefile` + `capstone` + 字符串/xref；未启动游戏、未改 NDF、未改 EXE。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（已抓取；无 GroupModule/TGroupModuleDescriptor 资料）
