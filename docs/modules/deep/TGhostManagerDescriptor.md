# TGhostManagerDescriptor · 幽灵管理器描述符（深度档案）

> 状态 **needs_test**（数据/引用链确定；运行时职责不确定） · 置信度 **不确定**  
> 数据基准：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65…9DC2C8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串）；标本 `Unit_T34_85M #19914`。  
> EXE 基准：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B，SHA-256 `FE70E785…82ECDE`），只读扫描，未启动游戏。  
> 机器可读版：[TGhostManagerDescriptor.json](../../../data/modules/deep/TGhostManagerDescriptor.json) · 作者 `deep-ghost` · 2026-12-21

## 1. 一句话 & 先更正一个措辞

**`TGhostManagerDescriptor` 是单位 `Modules['GhostManager']` 槽的无参描述符：全库只有一个 `#47334`，只有 `ControllerName` 与 `_ShortDatabaseName`；它被一个「无 `Default`、只在 `ParamId 11 == 2` 时命中」的 selector `#20877` 选中。** 2,227 个单位（2,204 个地面单位 + 23 个 FOB）共同使用这一条 selector → filter → descriptor 链，T-34 的第 20 条就是它。

EXE 证实它**不是空占位**：`TGhostManagerDescriptor`、运行时模块 `TGhostManager`（`TModuleInstance` + 单位信号监听者）、`TModernWarfareGhostManagerModuleData`（单位逻辑数据）和 `TCommonGameplayUnitModuleIATo3D<…>`（IA→3D 同步项）都存在，并有真实的构造/分配代码。但**具体职责仍无定论**。

> **“未侦察占位”这个说法证据不支持。** WGRD 官方手册写的是 *“Spotted but unidentified enemy units appear as black ‘ghosts’”*（已**发现**但**未识别**的敌人显示成黑色幽灵），不是“未侦察”。未侦察的单位在游戏里根本不可见。社区里 “ghost” 更常指**放置增援/生产单位时的半透明预览虚影**。本类与这两种 ghost 的哪一类（或军械库预览）有关，见 §7。

## 2. 完整引用链（数据闭合）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor) .Modules["GhostManager"]   ← 25 条中的第 20 条（0-based 19）
  └─→ TModuleSelector #20877（共享，非 T-34 私有）
        ControllerName = "GhostManagerController"
        Default         : 缺失（全库仅 6 个无 Default 的 selector 之一；另 5 个是 Cadavre）
        Selection[0]    → TModuleSelectorFilter #34428
              Condition   → TModuleSelectorCondition_ParamEquals_Integer #47303
                              ParamId = 11, ParamValue = 2
              Descriptor  → TGhostManagerDescriptor #47334
                              _ShortDatabaseName = "GhostManagerDescriptor"
                              ControllerName     = "GhostManagerController"
```

| 层 | 对象 | 关键字段 | 计数/备注 |
|---|---|---|---|
| 单位槽 | `Modules['GhostManager']` | 值 = `TModuleSelector #20877`（**不是直挂**） | 2,227 条入边，key 全是 `GhostManager` |
| selector | `TModuleSelector #20877` | `ControllerName='GhostManagerController'`；`Selection=[#34428]`；**无 Default**；无 `InitStage`、无 `_ShortDatabaseName` | 2,227 单位共享 1 个 selector |
| filter | `TModuleSelectorFilter #34428` | `Condition=#47303`；`Descriptor=#47334` | 只有 #20877 引用它（1 条） |
| condition | `TModuleSelectorCondition_ParamEquals_Integer #47303` | `ParamId=11`（Int32）；`ParamValue=2`（Int32） | **2,229 个 filter.Condition 引用**，另被 `#47305` 的 B、`#102816` 的 A 引用 |
| 描述符 | `TGhostManagerDescriptor #47334` | `_ShortDatabaseName='GhostManagerDescriptor'`；`ControllerName='GhostManagerController'` | 全库 1 个；只有 #34428.Descriptor 1 条入边 |

`#47303` 是全库最大的共享 condition 之一：**绝对不要在原位把 `ParamValue` 2→1**。要改只能克隆 condition、filter、selector、descriptor 再重接。

## 3. 类声明：只有 2 个属性（全表）

`TGhostManagerDescriptor`（class id 140）全库 **1 个实例**；类声明且仅声明 2 个属性，`#47334` 两个都写：

| 属性 | 类型 | 实值 | 含义 / 用法 |
|---|---|---|---|
| `_ShortDatabaseName` | TableString（prop id 789） | `GhostManagerDescriptor` | 工具/调试短名；**无 `Descriptor_` 前缀**；不是槽名、不是 controller 名 |
| `ControllerName` | TableString（prop id 790） | `GhostManagerController` | 控制器/派发键，与 selector #20877 的 `ControllerName` 相同；EXE 有 `GhostManagerControllerName`、`GhostManagerModuleName` 注册串与 `TGhostManager` RTTI |

- **出边 0 个 ObjectReference**：整类没有指向别处的引用，两个字段都是纯字符串。`schema_reference.json:12710` 的 `objects=1`、两个 prop 各 `used=1/total=1` 与本轮回库一致。
- 没有任何数值/开关/引用字段 → **NDF 内无可调参数**；它只决定“这个模块存不存在”，不决定“怎么表现”。

## 4. 覆盖：2,227 个单位，与 Cadavre 完全同集

| 来源 | 条数 | 说明 |
|---|---:|---|
| `TUniteAuSolDescriptor.Modules['GhostManager']` | **2,204** | 全部 2,204 个地面单位（100%） |
| `TUniteDescriptor.Modules['GhostManager']` | **23** | 仅 23 个 `Building_FOB_*`，id `#20835–#20857` 连续 |
| 其他类 / 其他属性 / 其他槽名 | 0 | 没有任何别的对象引用 #20877 或 #47334 |
| **合计** | **2,227** | 每个单位恰好 1 条，共享同一个 `#20877` |

- **与 Cadavre 的集合完全相等**：both 2,227，交集 2,227，双方差集 0。同样与 `CompanyUnit`、`Debug`、`Halo`、`Inflammable`、`TargetCoordinatorModule` 同覆盖该 2,227 集合（`TFlagsModuleDescriptor.json:62` 的 flag 43 等价已核对）。
- **不在覆盖内的 2,618 个 `TUniteDescriptor`**：2,227 个 `Company_*` + 360 导弹单位 + 14 烟雾 + 8 火焰 + 9 其他工具实体（BatimentGhost / UniteGhost / WargameGroup / FakeTarget…）。公司没有 GhostManager。
- **槽位位置**（1-based）：`TUniteAuSolDescriptor` 18×70、19×866、**20×1,084**、21×184；FOB 全部第 **15** 位×23。T-34 是第 20 位。
- `#20877` 的全部 2,227 个使用者也都有 `TypeUnit` 槽（反过来，有 `TypeUnit` 的 2,612 个对象里多出的 385 个是 TTypeUnitModuleDescriptor 直挂件）。

## 5. 与 TGroupableUnit / TypeUnit 瘦身件 / Cadavre 的关系

三者都**没有**对象引用连到 `#47334`/`#20877`；下面只是同条件/同计数的对照。

### 5.1 TGroupableUnit：只是同数巧合

| 项 | TGroupableUnit | GhostManager |
|---|---|---|
| selector | `#58984`，`GroupableUnitController` | `#20877`，`GhostManagerController` |
| Default | `#81175 TGroupableUnitModuleDescriptor` | **无** |
| Selection | `[#34410]`（OR(11=1,11=2)，无 Descriptor） | `[#34428]`（P11=2 → #47334） |
| 使用者 | **2,227 个 `TUniteDescriptor`（全部是公司）** | **2,227 个单位 = 2,204 地面 + 23 FOB** |
| 交集 | **0** | — |

两者使用者数量相同但**集合不重合**，条件也不同（OR 1|2 vs 仅 2）。**没有配对/派生关系**。

### 5.2 TypeUnit 的 P11=2 瘦身件：同条件、不同 filter、不同覆盖

- T-34 的 `TypeUnit` selector `#28609`：`Default=#41576`（主件，含 `Filters`/`GenerateName`/`UnitInfoJaugeType`），`Selection=[#34407(P11=1，无 Descriptor)，#41575(P11=2 → #53656)]`。`#53656` 是**瘦身** `TTypeUnitModuleDescriptor`：只有 `ControllerName`、`TypeUnitValue`、`TypeUnitHintToken`、`NameInMenuToken`、`MotherCountry`，没有 `Filters`/`GenerateName`/`UnitInfoJaugeType`。
- 实测：**2,204 个 `TUniteAuSolDescriptor` 都有第二个 11=2 的 TypeUnit filter**；**23 个 FOB 都没有**（FOB 的 TypeUnit selector 只 `Selection=[#34407]`，`Default` 是完整的 TTypeUnitModuleDescriptor，例 `#34304→#47202`）。
- 所以：GhostManager 与 TypeUnit 瘦身只**共用 ParamId 11==2 这个条件值**；不是同一 filter（TypeUnit 的 filter 每个单位各一套）、不是引用关系、覆盖也不同（GhostManager 含 FOB，瘦身件不含）。**不能把两者说成配对物或派生**。GhostManager 有 TypeUnit 瘦身没有的 23 个 FOB 使用者，就是最直接的反证。

### 5.3 Cadavre：同集但另一条链

`Cadavre` 用 5 个 selector（车 #20878→#47335、步 #21003→#47439、直升机 #30806→#55624、固定翼 #32308→#56846、建筑 #34315→#58911），条件都是 **11=1**；GhostManager 只有一个 selector，条件是 **11=2**。数据上同一批 2,227 个单位各带两条链；若每个运行时上下文只会取 1 或 2 之一，则二者互斥（**未实机**）。

## 6. EXE 挖到的：不是空占位，是一个 per-unit 运行时模块

### 6.1 字符串与 RTTI：真实存在，且所有历史版本都有

- EXE 里含 `GhostManager` 的 ASCII 串恰 **7 个**：`GhostManagerControllerName`（file 22696508，`TControllerNamesManager` 段，xref `0xa83933`）、`GhostManagerModuleName`（22725420，`TModuleNamesManager` 段，xref `0xb1cfd1`）、`TGhostManagerDescriptor`（22814029）、以及 RTTI 名 `TGhostManager`（28208216）、`TGhostManagerDescriptor`（28209040）、`TCommonGameplayUnitModuleIATo3D<TModernWarfareGhostManagerModuleData>`（28209192）、`TModernWarfareGhostManagerModuleData`（29004908）。
- 根目录 EXE + `Data/PC` 下 10 个旧版本（48574/49125/49964/58710/59095/59638/68335/72352/116084/130278）**共 11 个 `WarGame3.exe` 全部各含这 7 串**——不是某个版本的偶然残留。
- RTTI：`re_rtti.txt:8517`（`TGhostManager@IA@Eugen`）、`:8533`（`TGhostManagerDescriptor@IA@Eugen`）、`:8536`（IATo3D 模板）、`:14044`（ModuleData）。

### 6.2 类层次（PE TypeDescriptor / BaseClassArray 解析）

| 类 | 基类链（本次解析） | 解读 |
|---|---|---|
| `TGhostManagerDescriptor` | `TModuleDescriptor` → `TBaseClass` → `TAbstractBaseClass` → … | 普通模块描述符 |
| `TGhostManager` | `TModuleInstance` + `TPackSignaux_BaseUnite_Listener` + `TPackSignaux_Base_Listener<0>` + `IPackSignaux_Base_Listener_Simple` + `TInfoForDecisionExclusiveOwner` | **per-unit 运行时模块**（监听单位信号），不是全局 singleton |
| `TModernWarfareGhostManagerModuleData` | `TCommonGameplayUnitModuleLogic` | 单位逻辑数据（非渲染对象本身） |
| `TCommonGameplayUnitModuleIATo3D<…>` | `TBasicUnitModuleIATo3D` → `TSynchronisationItem3DWithProperties` → `TSynchronisationItem3D` → … → `TItemWithProperties` | **IA→3D 同步项**（把逻辑状态同步给显示端） |

- vtable（本次 `re_pe`+capstone 重建）：`TGhostManagerDescriptor` `@0x19c2768`（19 项）、`TGhostManager` `@0x19c27b8`（21 项）、IATo3D `@0x19c2968`（11 项）、`TModernWarfareGhostManagerModuleData` `@0x1a22224`（只有 1 项 = deleting destructor `0x1354f20`）。
- **析构/分配代码**：`TGhostManager` 的 deleting destructor `0xc65e60`（释放大小 `0x54`）、descriptor 的 deleting destructor `0xc65eb0`（释放大小 `0x18`）；IATo3D 创建/构造路径 `0xc69ff0` 分配 `0x24` B 对象，并在 `[esi+0x1c]`/`[esi+0x20]` 各放一个 `0x18` B 的 ModuleData（`0xc6a09b`、`0xc6a0dd` → `0x1354040`），另有 `0xc775b0` 分配第三个 `0x18` B 的 ModuleData；ModuleData 构造 `0x1354040` 设 vtable `0x1a22224`。  
  → 说明引擎**会为这个模块实际创建运行时数据对象**，不是模板里留下的死描述符。

### 6.3 `epingle`：一个指向“军械库 pin/对比”的线索（未证）

- 字符串 `epingle`（VA `0x19c29a0` / file `0x15c1da0`，法语“别针/固定住”）在 EXE 中**紧挨 `TGhostManagerDescriptor` 的类名**；整个 EXE 只有 **2 条 xref**，都在 `TGhostManager` 的方法里：`0xc732ad`（函数 `0xc73150` 内）与 `0xc73ea2`（函数 `0xc73e70` 内）。两处都是 `push 'epingle'` → `call 0x96cd00`（按名取对象/属性）→ `call 0x970f60`（写入给定值）；即 **TGhostManager 按名字读写一个具名属性 `epingle`**。
- 同词在 ShowRoom（军械库）资源里出现：`T_PIN`（file 23176860）、`T_UNPIN`（23176868）、`IconPinned`（23177020），紧邻 `TUIWargame2ShowRoomResources`（23176876）与 `FILT_ERA`/`FILT_THEM` 等军械库资源串。
- Gamekult 2014 预览（已实读）：军械库可以 *“épingler une unité particulière afin de la comparer avec d'autres membres du casting à la statistique près”*——**固定一个单位与其它单位对比**。
- 这只能说明 `epingle` 与“军械库固定/对比”同词，**不能证明**两处是同一机制；也没有找到 ShowRoom 代码反向引用 `TGhostManager`。它是 H3（军械库/ShowRoom）最值得追的线索。

### 6.4 Ghost 生态：引擎里有一整套 ghost 设施（但没找到连到本模块的 xref）

| 设施 | 证据 | 用途方向 |
|---|---|---|
| `TUniteGhost@IA@Eugen` | RTTI `re_rtti:6600`；继承 `TBaseUnite`/`TBaseUnite_Abstract`/`TModularUnitInstance`/`TKillable`… | 真正的“ghost 单位”类。rd_mod 实机笔记（`fpv.md:379-385`）：命令预览会创建 `TUniteGhost`，描述符与真实单位相同、没有 Movement，曾在 Experience 回调崩溃 → **命令/预览副本** |
| `TWargamePlacementGhostUnite`、`TWargameCancelGhost`、`TWargameMoveUnitsGhostProduction` | RTTI `re_rtti:8226,8253-8255`；UI 侧 `TUIWargame2PlaceGhostMousePolicy` / `MoveGhost` / `MoveGhostDeployement`（`:13062-13064`） | 放置/移动/生产 ghost 的指令与鼠标策略 |
| `TStateGhost : TStateUnite_Gdc` | RTTI `re_rtti:8987` | 单位状态类（ghost 状态） |
| flags：`ghost`、`ghost_placed`、`ghost_order`、`ghost_used_for_production`、`ghost_batiment`、`ghost_batiment_depot` | EXE 串 file 26826384–26826480 一带（TFlagSet 导出表） | 放置/生产 ghost 的单位 flag |
| `SetVisibleForGhost`、`On_Signal_Production_Ghost_Activated/Deactivated` | EXE 串 26803244、26910464/26910504 | 显示/信号 |
| `MOVE_GHOS` / `GHO_WRGZON` / `PLACE_GHOS` | 9 字符定长串 22791364/22791376/22791472 | 指令/策略名残段 |
| 材质：`MultiRenderTypeMaterialPack_GhostUnit/GhostBuilding` | `TBase_Apparence_Constante #18515` 的字段 | ghost 外观材质 |
| `GfxPorteur_Ghost_OmbreVolant/Batiment/UniteTerrestre/UniteVolante`、`GfxCheminGhost` | `TBaseUniteConstantes #18529` 的字段 → #18530–#18533、#18543 | ghost 外观载体 / 路径 |
| 两个 ghost 模板 `UniteGhost #114236`（只有 Flags #114237）、`BatimentGhost #114233`（Flags #114234 + Label #114235） | `TModernWarfareUniteDescriptorConstantes #114259` 的 `UnitGhostDescriptor`/`BatimentGhostDescriptor` | **它们没有 GhostManager**、也没有 Cadavre |
| 手册 black ghosts | 官方 WRD 手册：*“Spotted but unidentified enemy units appear as black ‘ghosts’”* | “已发现未识别”的敌人轮廓显示 |

**关键否定证据**：`TGhostManager` 的 vtable `0x19c27b8` 只在 ctor/dtor 两处被写指针；**没有找到** ghost 类→`TGhostManager` 或反向的静态 xref。也就是说，“引擎有 ghost 体系”+“引擎有 GhostManager 模块”两件事能分别证实，但**不能**由此断定它服务哪一种 ghost。

## 7. 它到底做什么：候选解释（都没有定论）

| # | 假说 | 支持 | 反对 / 缺口 |
|---|---|---|---|
| **H1** | 放置/生产/命令**预览 ghost** 的状态管理 | 引擎 ghost 类（`TUniteGhost`、`TWargamePlacementGhostUnite` 等）、ghost flags、Production_Ghost 信号、材质包；FPV 的“命令预览 Ghost”；法语论坛 “ghost de placement d’un renfort” | 两个专用 ghost 模板没有 GhostManager；没有 xref；全部 2,227 单位都挂（预览来自描述符克隆，说得通但未证） |
| **H2** | **已发现未识别 = black ghost** 的显示/状态 | 官方手册原句；`TWargameLabelModuleDescriptor` 有 `UnidentifiedNATO`/`UnidentifiedRTS` 纹理字段；VisibilityRollRule 有 Identify 概率；每单位无参数模块合理；IATo3D 说明是显示同步 | 未找到识别/材质包 ↔ TGhostManager 的引用链；`epingle` 更像军械库；不是“未侦察” |
| **H3** | **军械库/ShowRoom 3D 预览**（含 pin 对比） | 只在 P11=2 出现；同 11=2 下 TypeUnit 瘦身件没有 Filters 等菜单字段、有 NameInMenuToken；`epingle` ↔ ShowRoom `T_PIN/T_UNPIN/IconPinned` ↔ “épingler 对比”；IATo3D；所有可选单位都挂 | P11=2 从未证实是军械库；数据 1/2 的分配互相拉扯（见 TModuleSelector.md §3）；`epingle` 无 ShowRoom 反向引用 |
| H4 | “未侦察占位” | 仅名称联想 | **证据不支持**：未侦察=不可见；手册说的是 spotted-but-unidentified |
| H5 | 遗留/空占位 | 只有 2 个标识字段，无数值 | EXE 保留完整运行时/同步类与 3 次 ModuleData 分配；11 个版本都有；`epingle` 是活的代码路径 → 概率低 |

**本档倾向（推测，不写死）**：它是 3D 显示/同步相关的“幽灵状态”模块，而不是玩法数值模块（无字段 + IATo3D + epingle）。若一定要排优先级：**H3 的 `epingle`/军械库线索最具体，H1 最符合玩家说“ghost”的语义，H2 有官方手册背书**。必须用 §10 的实机对照来判定。

## 8. 拼装 / 调整

1. **原样用**：T-34、全部 2,204 地面单位与 23 个 FOB 都已带完整链。**克隆整个单位**即可沿用（data/editor 工程里是 `tghostmanagerdescriptor_47334`、`tmoduleselectorfilter_34428`、`tmoduleselectorcondition_paramequals_integer_47303`；T-34 的 link 是 `Modules['GhostManager']→#20877`）。
2. **改条件/存在性**：按顺序克隆 `#20877` → `#34428` →（要改值才克隆）`#47303` → `#47334`；新 filter 的 `Condition` 指新 condition、`Selection` 指新 filter、单位 `Modules['GhostManager']` 指新 selector。**不要只改描述符或只补 Default**——`#20877` 原本没有 Default，存在与否完全由 Selection 是否命中决定。
3. **新增**：复制已有普通单位最稳（所有人可部署单位都有）；手工建则必须写全 `TModuleSelector{ControllerName='GhostManagerController', Default 缺, Selection=[filter{Condition=11==2, Descriptor=#47334 克隆}]}`，不能只挂描述符。当前 `core/assemble_model.add_unit_module` 只写 `{controller, default, selection: []}` 的扁平 link——用它加会造出无条件版本，**形态与原版不同**；project 目前也不能导出 NDF（UNIT_AUTHORING_GUIDE §4.8）。
4. **调参**：没有。NDF 里无任何数值字段；能改的只是“何时/是否出现”。
5. **不要为了消 `check` 警告去补 `Default` / 删 Selection**：`check` 的 “GhostManagerController 没有默认模块（Unset）” 是原版 2,227 个单位都有的正常告警（`UNIT_AUTHORING_GUIDE.md:510-518`）。

## 9. 坑

- **共享原件**：`#20877` 被 2,227 个单位共用（`#34428`→`#47334` 也随链共享）；改任何一环前先克隆整条链，尤其不要原位改 condition `#47303`（2,229 个 filter 引用）。
- **不要补 Default**：6 个无 Default 的 selector（1 GhostManager + 5 Cadavre）是原版正常态；补了会让 11=1 也出现 #47334（后果未测）。
- **不要因为同名而混淆**：`GroupeCombat.GfxPorteurGhost`（372 个步兵都指 `#18532`/4 个 `GfxPorteur_Ghost_*`）、`UniteGhost #114236`/`BatimentGhost #114233` 模板、`TUniteGhost` 运行时类、`TWargamePlacementGhostUnite`、`TStateGhost`、`MultiRenderTypeMaterialPack_GhostUnit` 都与 `TGhostManagerDescriptor` **没有引用关系**。
- **不是直挂**：槽值是 `TModuleSelector #20877`；把它改成直挂 `#47334` 是非原版形态，只能当实验（GHM-T4）。
- **`_ShortDatabaseName` 无 `Descriptor_` 前缀**（`GhostManagerDescriptor`）；槽名是 `GhostManager`，controller 是 `GhostManagerController`——三者不是一回事。
- **别把 P11=2 写死成“军械库”**：TModuleSelector.md §3 已指出 1/2 的数据分配互相拉扯；`epingle`/ShowRoom 只是线索。
- **不要拿专用 ghost 模板测试“去掉 GhostManager”**：它们本来就没有。
- **`/unit` 的添加模块是扁平 link**（Default 生效、没有 condition）；Selection 是只读保留，造不出原版条件链。
- **无参数可调**：不要找容量/延迟/半径；`ControllerName` 也不能当开关改（改它不会换 controller，可能加载失败或静默不生效）。

## 10. 实验规格（全部 `not_run`，由 lead 统一测试通道执行）

| id | 做什么 | 判读 / 目标 |
|---|---|---|
| **GHM-T1** | 克隆 T-34；克隆 `#20877`、`#34428`、`#47303`（新 condition `ParamValue` 2→1）；新 filter→新 condition，selector.Selection=[新 filter]，单位槽→新 selector。原版对照，军械库+遭遇战都看。 | 11=1 时 GhostManager 与 Cadavre 是否同时命中/谁优先/是否异常；反推 ParamId 11 语义与互斥性。 |
| **GHM-T2** | 克隆 `#20877`、`#47334`；A：selector.Default=克隆描述符（Selection 保留），B：同 A 但 Selection=[]；原版 C 对照。军械库+遭遇战。 | 补 Default / 无条件化后 11=1 是否也出现 GhostManager；有无可见差异/报错；无 Default selector 的默认回退语义。 |
| **GHM-T3** | 克隆 T-34，在克隆单位 Modules 里**删掉整条 GhostManager**（共享对象不动）。分别看：①军械库 3D 预览/旋转/变体/épingler 对比；②遭遇战部署的放置 ghost；③命令预览 ghost；④让该单位作为“已发现但未识别”的敌人出现（需对手或脚本/AI 局）。记录日志/崩溃。 | **最直接的职责探针**：哪一面坏就指向 H1/H2/H3。没有天然缺槽样本，必须人为删。 |
| **GHM-T4** | 克隆 T-34，把克隆单位的 `Modules['GhostManager']` 从 `#20877` 直接改成 `#47334` 克隆（不包 selector）。两场景观察，与 GHM-T2/T3 对照。 | 直挂/无条件描述符是否生效、是否报错；该槽是否必须为 TModuleSelector（原版 2,227 条全 selector）。 |
| **GHM-T5** | 用 GHM-T3 的删槽克隆与原版对照，进军械库使用“épingler”固定该单位并与另一单位对比；必要时再用 GHM-T1 的 11=1 克隆，看 pin 状态是否变化。 | 验证 `epingle` 线索是否真的与 GhostManager 的军械库 pin/compare 有关（H3）。 |

> 关联既有实验：`TModuleSelector` 的 **TS4**（无 Default selector 条件存在语义）与上述 GHM-T1/T2/T4 相邻，但 GHM 系列聚焦“本模块到底改变什么”。

## 11. 未解问题

1. `TGhostManager` 的真实职责：H1（放置/生产/命令预览 ghost）、H2（已发现未识别黑色 ghost）、H3（军械库/ShowRoom 3D + pin）三者都只有间接线索，无 xref/文档直接证明。
2. `epingle` 具名属性是什么？是单位状态、属性包还是本模块自己的同步属性？与 ShowRoom 的 pin 是否同一机制？
3. 为什么覆盖 2,227 个普通单位 + 23 FOB，却没有 2,227 个公司？为什么和 Cadavre 完全同集？
4. ParamId 11 的 1/2 各是什么上下文？P11=2 有 GhostManager + TypeUnit 瘦身 + FOB Apparence 变体；P11=1 有 Cadavre + Position 覆盖；现有解释互有冲突点。
5. 两个专用 ghost 模板为什么没有 GhostManager？它们的 ghost 外观靠什么模块/资产？
6. 3 个 ModuleData 实例各是什么状态？IATo3D 同步的具体数据是否驱动 `MultiRenderTypeMaterialPack_GhostUnit` / `GfxPorteur_Ghost_*`？
7. 引擎 `TGhostManagerDescriptor` 是否还有未导出的引擎字段（`epingle` 只是同名编译单元字符串，还是 descriptor 字段）？
8. 删槽（GHM-T3）会不会真的有可见影响？军械库、实战、未识别敌人三面各自如何？
9. 补 Default / 改 11=2→1 会不会导致双上下文同时存在、冲突或崩溃？无 Default 时的默认回退语义本身仍未实机（TS4）。
10. 无参数是否意味着只是“存在即开关”？还是参数硬编码在引擎里？
11. `TGroupableUnit` 的 2,227 个公司与本模块的 2,227 个单位只是同数巧合，还是曾经的设计对应？无数据支持。
12. 发布版/开发者模式有没有 Ghost 调试显示可用作判定入口？没找到公开方式。

## 12. 查过什么（含“查不到”）

- **仓库内**：`docs/modules/DEEP_PLAN.md` §2、`06-misc.md:76-93`、`00-overview.md:44/62/99`、`05-identity-logic.md:216/229/246`、`UNIT_AUTHORING_GUIDE.md:227/244/510-518/549`、`NDF_DATA_GRAMMAR.md:229-289`、`UNIT_SCHEMA.md:530`、`TModuleSelector.md` 及其 JSON、`TFlagsModuleDescriptor.json`、`TModuleSelector` `TS4`；`rd_mod` 的 `DATA_MODEL.md:91`、`fpv.md:379-385`、`build_data.py:225-233`、`WEAPON_TARGET_SYSTEM.md:77-79`；`WRG-Patcher GraphEquivalence.h:87`（CopySafe 白名单）；`re_rtti.txt`、`re_xrefs.pkl`、EXE 只读反汇编。
- **社区**：WGRD-Mod-Toolkit 的 `parameters/*.md`（`(?i)ghost` **0 命中**）、TK3600 改模 wiki 小抄（已 fetch，无 GhostManager）、3DM/贴吧 NDF 教程（搜索摘要只有 TModuleSelector 入门，无本类）、Steam Workshop Q&A（SD2 的 `NilDescriptorIfGhostOrCadavre`，同源引擎旁证，WGRD 无此对象）、jeuxvideo 论坛（“ghost de placement”）。
- **手册/媒体**：WRD 官方手册（Scribd，搜索摘要）的 black ghosts 句；Gamekult 预览（已 fetch）的军械库 épingler。
- **web_search 关键词**：`TGhostManagerDescriptor`、`GhostManagerController`、`GhostManagerModuleData`、`TGhostManager`、`TUniteGhost`、`GhostManager` + Wargame/NDF/TModuleSelector、`GhostManagerControllerName`、`GhostManagerModuleName`、红龙/GhostManager/幽灵 模块、WRD ghost placement/unidentified —— **没有找到任何直接讲解本类职责的社区文档/教程**；命中的是泛用同名噪声、手册的 black ghosts、军械库 pin、SD2 的 ghost/cadaver 条件。
- **EXE 全版本**：根 EXE + `Data/PC` 10 个旧版本（11 个）都含 7 个 GhostManager 串；`re_xrefs.pkl` 里 `TGhostManagerDescriptor` 类名等 RTTI 数据地址没有直接 xref（RTTI 走 COLocator 间接引用）；找到了 `GhostManagerControllerName`/`GhostManagerModuleName` 的注册代码 xref。

## 13. 主要来源

- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…9DC2C8`）；`data/reports/schema_reference.json:12710`
- `docs/modules/06-misc.md:76-93`；`docs/modules/00-overview.md:44,62,99`；`docs/modules/05-identity-logic.md:216,229,246`
- `docs/UNIT_AUTHORING_GUIDE.md:227,244,510-518,549`；`docs/NDF_DATA_GRAMMAR.md:229-289`；`docs/UNIT_SCHEMA.md:530`
- `docs/modules/deep/TModuleSelector.md`（103/110/133/153/171/184/200/207/244）＋ `data/modules/deep/TModuleSelector.json`
- `data/modules/deep/TFlagsModuleDescriptor.json:62,817-864`
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:91`；`fpv.md:379-385`；`development/tools/runtime/fpv/build_data.py:225-233`
- `archive/shelved/reverse_engineering/re_rtti.txt:8517,8533,8536,14044`（及 ghost 类 6600/8226/8253-8255/8987/13062-13064）；`archive/shelved/reverse_engineering/re_xrefs.pkl`
- `WarGame3.exe`（SHA-256 `FE70E785…82ECDE`）只读扫描
- 社区：[WRD 手册（Scribd）](https://www.scribd.com/document/707171377/WARGAME-RED-DRAGON-manuel-INT-digital)（摘要）；[Quarter To Three 引同句](https://forum.quartertothree.com/t/airland-battle-lets-the-lions-out/122481/13)；[Gamekult 军械库 épingler 预览](https://www.gamekult.com/jeux/wargame-red-dragon-3050174437/preview-128513.html)；[SD2 Workshop Q&A `NilDescriptorIfGhostOrCadavre`](https://steamcommunity.com/app/919640/discussions/0/3338785229798860570/)；[TK3600 改模小抄](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)

---

**结论一句话**：数据上它是“2,227 单位共用的 P11=2 无参幽灵描述符”；EXE 证明它是真实 per-unit 模块（有逻辑数据、有 3D 同步），但**它到底管哪一种 ghost（放置/命令预览、未识别黑幽灵、还是军械库 3D/pin）——未知，需 GHM-T1..T5 实机**。
