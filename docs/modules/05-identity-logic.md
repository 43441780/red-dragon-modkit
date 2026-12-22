# 05 · 身份、牌组筛选与逻辑开关模块（Identity / Logic）

> 数据基准：`data\ndf\everything.ndfbin`（Build 131544，375 类 / 1,996 属性 / 126,019 对象），本文计数全部回原库重算；`#数字` 是 NDF object id，`List[n]` 是值列表；实例数按 `class_id` 精确计数、不合并子类。标本 `Unit_T34_85M #19914`（25 条模块表项）与其公司 `Company_T34_85M #53657`（8 条）。
> 置信度：**确定** = 字段 / 引用 / 全库计数闭合，或与英文资料互证；**推测** = 命名 + 相关性支持、未实机验证；**不确定** = 只能实验。总览里的“确定”指结构与计数；轴名、flag 的语义在各节单独标注。引用计数按 `ObjectReference` 双向全表扫描（含 List / MapList 内部）。
> 一句话：这 14 类不是数值表，而是“身份 / 牌组筛选 / 命令许可 / 状态入口”的接线层；除 TypeUnit、Filter、Orderable 外，共享程度极高——一个描述符常服务成百上千个单位，**克隆后不深克隆就会串改全库**。

## 总览

| 类名 | 中文名 | 实例数 | 一句话 | 置信度 |
|---|---|---:|---|---|
| `TTypeUnitModuleDescriptor` | 单位类型 / 牌组筛选 | 4,457 | 身份副本 + 4 轴牌组筛选 + 职能 / 名称 token；每个地面单位有主、瘦身两份 | 确定 |
| `TCompanyUnitModuleDescriptor` | 公司（编制）链接 | 2,227 | 指向唯一 `Company_*` 实体的入口；2,227 个单位各有 1 个，公司互不共享 | 确定 |
| `TFlagsModuleDescriptor` | 初始标志集合 | 20 | 20 套小整数 flag 模板；12 套服务 2,204 个地面单位 | 推测 |
| `TLinkTeamModuleDescriptor` | 编队链接 | 3 | 无参数控制器占位；地面单位全用 `LinkTeamController` | 推测 |
| `TPositionModuleDescriptor` | 位置 / 占位 | 61 | 占地半径、相对扫描位置、geo 注册、相机跟随、飞行高度 | 确定 |
| `TTargetCoordinatorModuleDescriptor` | 目标协调 | 1 | 全库唯一的无参目标协调模块 | 推测 |
| `TSelectionModuleDescriptor` | 选中 / 高亮 | 1 | 全库唯一：`IsSelectable`、`IsHighlightable` 均为 True | 推测 |
| `TDebugModuleDescriptor` | 调试模块 | 1 | 4 个模块槽名的调试清单，2,227 个单位直挂 | 推测 |
| `TIAStratModuleDescriptor` | AI 战略偏好 | 78 | 按单位分配的 AI 行为 / 池 / 撤退参数 | 推测 |
| `TStateEngineModuleDescriptor` | 状态机入口 | 5 | `InitialStateId` + 更新模式；地面 / 飞机 / 公司 / 组 5 选 1 | 确定 |
| `TModuleSelector` | 模块选择器 | 10,918 | 条件包装器：`ControllerName` + `Selection` + `Default`；33 种控制器 | 确定 |
| `TModuleSelectorFilter` | 选择器条件过滤器 | 2,248 | `Condition` + 可选 `Descriptor`；条件几乎全是 `ParamId=11` 的 1/2 | 确定 |
| `TModernWarfareOrderableModuleDescriptor` | 命令 / 订单许可 | 24 | 28 个 bool 决定公司可用命令；挂公司，**不在** T-34 的 25 条里 | 确定 |
| `TTypeUnitTag` | 单位类型标签（旧） | 11 | Air / Airborne / … 旧标签枚举表，全库 0 引用 | 推测 |

```text
单位.Modules["槽名"] → TModuleSelector ─┬─ ControllerName（分派键）
                                         ├─ Selection[] → TModuleSelectorFilter → Condition（必填）
                                         │                                   └ Descriptor（可选，命中时覆盖）
                                         └─ Default → 模块描述符（10912/10918 有）
直挂槽（Flags / LinkTeam / Debug）：Modules 的值本身就是模块描述符，没有 selector
```

> 贯穿全篇的开关是 `TModuleSelectorCondition_ParamEquals_Integer(ParamId=11, 1|2)`。全库只有 6 个 condition 对象、2 种字面值，**没有**升级 / 等级条件；`Selection` 不是 `UpgradeRequire` 的升级链。ParamId=11 更像场景 / 上下文开关（FPV 代码注释称 `CreateSpawnedUnit` 的上下文为 1），但 1、2 分别对应军械库还是战斗，数据本身没有钉死。

## TTypeUnitModuleDescriptor
**1) 作用与置信度：确定（身份 / 筛选接线）；轴 1、4 的文本语义为推测。** `Modules["TypeUnit"]` 的最终描述符：给单位一套牌组 / 军械库筛选、职能、显示名与国家副本。全库 4,457 个实例正好拆成三份互不相交：2,227 个 `TModuleSelector.Default`（2,204 个地面单位 + 23 个 FOB 型 `TUniteDescriptor` 的 TypeUnit selector）、2,204 个 `TModuleSelectorFilter.Descriptor`（每个地面单位一份 P11=2 的覆盖）、26 个被 `TUniteDescriptor.Modules` 直挂的剩余件；入边共 4,816 条。**同一个地面单位有两份**：P11=1 用完整主件（带 `Filters` / `GenerateName` / `UnitInfoJaugeType`），P11=2 用瘦身件（只剩 ControllerName、TypeUnitValue、TypeUnitHintToken、NameInMenuToken、MotherCountry）。

**2) 关键属性**（11 个声明，下表 8 行；另 `Training` 372、`CIWS` 32、`Sailing` 32 分别只给步兵 / 舰船）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`Filters`** | MapList\<Int32,List\<UInt64\>\> | 4 轴筛选：1 悬停名、2 年代、3 特化、4 杂项标签。2,186/4,457 有（2,163 地面主件 + 23 FOB） | 地面主件 4 轴齐全；FOB 只有 1/2/3 轴；41 个地面主件没有 Filters |
| **`TypeUnitValue`** | Int32 | 33 种职能枚举（2,830/4,457 有）；与 `TypeUnitHintToken` 配对 | T-34 = 4 `Cavalry Tank`；2 = MBT（394 个） |
| **`TypeUnitHintToken`** | LocalisationHash | 职能提示文本，4,457/4,457；主、瘦身件都写；全库 58 种 hash（有 Filters 的 2,163 件中 53 种） | T-34 `935153265904` = Cavalry Tank |
| `NameInMenuToken` | LocalisationHash | 显示名；与单位本体的同名字段 2204/2204 完全相等；主、瘦身件都写 | T-34 `32280711575` |
| `MotherCountry` | TableString | 国家副本；与单位本体 2204/2204 相等（4,431/4,457 有） | T-34 `"RDA"` |
| `GenerateName` | Bool | 仅主件有（2,204/4,457，全是 True）；瘦身件无 | True |
| `UnitInfoJaugeType` | UInt32 | 信息面板条类型（2,033/4,457）；仅主件有 | T-34 = 2；1/2/5 |
| `ControllerName` | TableString | 固定 `TypeUnitController` | 4,457/4,457 |

**Filter 4 轴实测（仅 2,163 个地面主件有 `Filters`；全部值是 hash / token，不进入引用图）**

| 轴 | 实测取值 | 与单位自身字段的关系 |
|---|---|---|
| 1 悬停名 | **50 个 token**，每件恰好 1 个；不是 `NameInMenuToken` | 是 `TypeUnitValue` / `TypeUnitHintToken` 的**粗分组**（有 Filters 的 2,163 件里 53 个 Hint 归成 50 组，如装甲侦察与侦察同组）；与 `UnitTypeTokens`、`Factory`、`MotherCountry` 无关 |
| 2 年代 | **3 个 token**：地面主件 `…361` 1,275 件、`…366` 325 件、`…425` 563 件；23 个 FOB 各写满 3 个（含 FOB 的描述符层计数 = 1,298 / 348 / 586） | 由单位 `ProductionYear` 派生：≤1980 → `62505953911361`，1981–1985 → `…366`，≥1986 → `…425`；`TDeckAttributes.MapUnitCategoryToDate` 明确给 1980 / 1985 / 1990 |
| 3 特化 | **7 个 token**；一描述符 1–7 项 | 与 unit.`UnitTypeTokens` **集合完全相同 2,086/2,163**；另 **77 件多出海军 token `0x38D95E7524DA`**（51 舰、21 固定翼、3 直升机、1 侦察、1 后勤）；`UnitTypeTokens` 里没有任何单位带海军 token |
| 4 杂项 | **24 个 token**，每件 1–27 项，**允许重复**（T-34 的 `8493836048655070` 出现 2 次） | 与 `Factory` / `MotherCountry` 没有一一对应：5 个 token 只落在 Factory=12 的舰船上（61/56/10/10/10 个单位）；2 个 token 的 Factory=13 占比 97%（293/301、128/131）；其余跨多个 Factory；应是行为 / 特征标签（推测） |

> 轴 1 / 4 的 hash 文本因 `.dic` 不在本仓库而未解码，轴名沿用 `schema_reference` 的人工释义；`TTypeUnitTag.DebugTagName` 是库内唯一可见的旧标签文本。`Factory` 与 `MotherCountry` 都**不是**筛选轴：`Factory` 只在单位上；`MotherCountry` 只在描述符上留副本。四轴不含国家、也不含页签。

**3) 调用关系。** 出边 0（只有本地化 hash / 字符串）。入边：`TModuleSelector.Default` 2,227、`TModuleSelectorFilter.Descriptor` 2,204、`TUniteDescriptor.Modules` 385 条（去重 26 个直接件），合计 4,816，4,457 个全部被引用。T-34 第 **1** 条 `TypeUnit`：selector `#28609` → Default `#41576`；P11=1 filter `#34407`（无 Descriptor，落回 Default）、P11=2 filter `#41575` → `#53656`。`#41576` 的 `Filters[3]` 恰等于单位 `UnitTypeTokens` 的 4 个 token，`#53656` 没有 `Filters`。
**4) 拼装提示。** 模板用 `#41576`（主）+ `#53656`（瘦身）**成对克隆**，连同 selector `#28609` 与两个 filter 一起克隆（`#41575` 是 T-34 私有；`#34407` 是 4,927 条链共享的公共 filter，绝不能改）。改身份：`TypeUnitValue` 与 `TypeUnitHintToken` 配对，`NameInMenuToken` / `MotherCountry` 必须与单位本体同步（2204/2204 全等）。牌组特化 **两处都写**：unit.`UnitTypeTokens` 与 `Filters[3]`（原版 2,086 全等；77 个例外全是 Filters[3] 多海军 token）。改年代改 unit.`ProductionYear` 并同步 `Filters[2]`。坑：`GenerateName=True` / `UnitInfoJaugeType` 只在主件；`Filters` 不是必填（41 个没有，其中 28 个连 `UnitTypeTokens` 都没有）；从瘦身件克隆会静默丢 Filters。
**5) 待验证 / 实验。** E1：在 T-34 克隆里把 P11=2 filter `#41575` 的 Descriptor 指向主件的克隆，看军械库的筛选 / 悬停是否改读 P11=2（钉死 1/2 哪个是军械库）。E2：只在克隆的 `Filters[3]` 追加海军 token `62506243794138`（不动 `UnitTypeTokens`），反向再只删 `UnitTypeTokens` 一个 token，看“能否进牌组”跟哪边；并对称地只改 `Filters[2]` 与只改 `ProductionYear` 测年代界。

## TCompanyUnitModuleDescriptor
**1) 作用与置信度：确定。** `Modules["CompanyUnit"]` 的模块：把单位链接到它唯一的 `Company_*` 编制实体（类 `TUniteDescriptor`）。2,227 个实例，1:1:1 对应 2,227 个 selector 与 2,227 个不同公司（`CompanyDescriptor` 无任何共享），2,204 个地面单位 + 23 个 FOB 单位都有。

**2) 关键属性**（本类只声明 2 个；另列 2 条选择器侧接线）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`CompanyDescriptor`** | ObjectReference → `TUniteDescriptor` | 指向 `Company_<单位名>`；2,227 个目标全不同，1 单位 1 公司 | T-34 → `Company_T34_85M #53657` |
| `ControllerName` | TableString | 固定 `CompanyUnitController` | 2,227/2,227 |
| 选择器侧 `Default` | ObjectReference → 本类 | 2,227 个 CompanyUnit selector 各指向一个唯一模块 | T-34 `#28610 → #41577` |
| 选择器侧 `Selection` | List → filter | 2,227 个 selector 全是 1 项、共用 `#34407`（P11=1，无 Descriptor → 落回 Default） | 该 filter 共 4,927 条 selector 链 |

**3) 调用关系。** 出边 2,227 → `TUniteDescriptor`；入边仅 `TModuleSelector.Default` 2,227（全部）。T-34 第 **9** 条 `CompanyUnit`：`#28610 → #41577 → Company_T34_85M #53657`。公司 `#53657` 的 8 条 Modules = `UnitListCompany`（直挂）、`Label`、`TargetManager`、`StateEngine #58982`、**`ModernWarfareOrderable #58983`**、`GroupableUnit`、`IAStrat #21184`、`Selection #20882`——命令许可与多数状态、选择模块其实挂在这里。
**4) 拼装提示。** 只改 `CompanyDescriptor` 指向原版公司 = 两单位共享同一编制，任何修改串扰。新单位至少深克隆公司 `#53657` 的 8 条模块（尤其 `UnitListCompany` 的成员列表、`StateEngine`、`Orderable`、`IAStrat`、`Selection`）；这些子模块大多与别单位共享（`#21184` 52 条引用、`#20882` 4,454 条），要改的那条先克隆 selector + 描述符。CompanyUnit 的 selector 虽一单位一个，但 filter `#34407` 是公共的，别动。
**5) 待验证 / 实验。** E1：克隆 T-34 后只把 `CompanyDescriptor` 换成另一坦克的公司，看部署编制 / 卡面是否随公司变（验证它是唯一编制入口）。E2：深克隆公司后只改它的 `UnitListCompany` 或 `Orderable`，看原 T-34 是否被串扰、新单位是否拿到新命令（验证共享边界）。

## TFlagsModuleDescriptor
**1) 作用与置信度：推测（flag 语义）/ 确定（结构）。** 20 个实例、20 套不同的 `InitialFlagSet`，给单位一组小整数 flag 模板。12 套供 2,204 个地面单位，7 套供 388 条 `TUniteDescriptor` 引用，1 套供 Barycentre。**T-34 直挂 `#20917`，同套共 626 个单位。** 基础 8 个 `[24,43,10,22,41,50,53,57]` 出现在全部 12 套地面 flag，差异是追加 1 / 2 / 14 / 21 / 42 / 55 / 99 / 100 / 101 / 107 / 108 / 110。**不是 bitmask**：全库共 34 个不同 ID（1…110）。已知语义仅有碎片：57 在反舰弹拦截资格检查 `DA2C70` 中被要求，109 是弹丸目标类别 6 的判据（`archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md`）；T-34 带 57、不带 109。

**2) 关键属性**（本类只声明 2 个；另列接线）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`InitialFlagSet`** | List\<Int32\> | flag 编号集合，长度 1–12；有序但非升序 | T-34 `[24,43,10,22,41,50,53,57,55]`（9 个） |
| `ControllerName` | TableString | `FlagsController` 19/20；1 个 `VictoryFlagsController`（`#114267`） | FlagsController |
| 父级 `Modules["Flags"]` | 直接挂，无 selector | T-34 第 **2** 条 → `#20917` | 2204 地面全部直挂 |
| 共享模板 | 无对外引用、无对象出边 | 20/20 被引用；入边 2,593 = 2204 地面 + 388 TUniteDescriptor + 1 Barycentre | 每套 1–626 单位 |

**3) 调用关系。** 出边 0（只有整数列表）。入边：`TUniteAuSolDescriptor.Modules` 2,204、`TUniteDescriptor.Modules` 388、`TUniteDescriptorBarycentre.Modules` 1。T-34 的 9 个 flag 集合就是 626 个单位共用的 `#20917` 的集合（例：`Unit_2S15_Norov`、`Unit_AMX13_VTT`、`Unit_AMX_10_P`）。按使用组可看出是行为 / 类别模板：#32295（279 个，Factory 7/12 的飞机，多 101/100/21）、#30793（246 个，以 167 个直升机为主的混合组，多 99/100/107）、#30519（11 艘大舰，多 110/21/108）、#20887（345 个，Kub / Tunguska / Osa 等防空车辆，只有基础 8 个）。
**4) 拼装提示。** Flags 是**直挂模块**：要在 `Modules` 里把 `"Flags"` 的值换成克隆的 `TFlagsModuleDescriptor`。`#20917` 被 626 个单位共享，不能原地改 `InitialFlagSet`。优先选同 archetype 的 donor（地面 12 套、按使用组区分）；别自造 flag ID 或把 flag 当 bit 位（没有 `1<<n` 关系）。缺失 Flags = 没有 flag 的风险未测。改 `ControllerName` 只建议换成库内存在的 `VictoryFlagsController`（只给 `#114267`）否则未验证。
**5) 待验证 / 实验。** E1：克隆 `#20917` → 删 57，看该 T-34 是否仍被反舰弹拦截资格选中（57 在 `DA2C70` 中被要求）；E2：删 55（T-34 在基础 8 个之外的 extra）或给地面单位加 109，看目标分类 / 反舰弹资格是否变化。

## TLinkTeamModuleDescriptor
**1) 作用与置信度：推测（行为）/ 确定（结构）。** 3 个实例各只有 1 个 `ControllerName`，是编队 / 链式编组类行为的无参占位。`LinkTeamController #20864` 给 2,204 个地面单位 + 383 个 `TUniteDescriptor`；`FireLinkTeamController #47338` 给 8 个、`SmokeLinkTeamController #81205` 给 14 个 `TUniteDescriptor`（按名推测分别用于火力 / 烟雾子实体）。

**2) 关键属性**（本类只声明 1 个；另列接线）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`ControllerName`** | TableString | 本类唯一声明属性，3 个值区分链路 | `LinkTeamController` / `FireLinkTeamController` / `SmokeLinkTeamController` |
| 父级 `Modules["LinkTeam"]` | 直接挂，无 selector | T-34 第 **7** 条 → `#20864`；2,204 个地面单位全直挂同一对象 | `#20864` |
| 载荷 / 可调参数 | 无 | 0 个对象引用、无其他属性；只能换控制器或删槽 | — |

**3) 调用关系。** 出边 0。入边：`TUniteAuSolDescriptor.Modules` 2,204 + `TUniteDescriptor.Modules` 405 = 2,609 条；3 个全部被引用。T-34 的 `LinkTeam` 值 `#20864` 同时被 2,204 个地面单位与 383 个 TUniteDescriptor 引用。T-34 第 **7** 条。
**4) 拼装提示。** 没有可调字段，只有 3 个合法控制器值；克隆 `#20864` 只改变共享关系，不改变行为。不要删槽或改成不存在的 ControllerName（加载 / 行为未验证）。对 `TUniteDescriptor` 的火力 / 烟雾子实体现成使用 Fire / Smoke 变体，可作对照。
**5) 待验证 / 实验。** E1：克隆 T-34，把 LinkTeam 的 `ControllerName` 改为 `FireLinkTeamController`（库内已有 8 个用户）或直接删槽，看齐射 / 编组行为是否报错或改变。E2：给一个无 LinkTeam 的 `TUniteDescriptor`（若有）加 `LinkTeamController`，看是否只是占位。

## TPositionModuleDescriptor
**1) 作用与置信度：确定（字段 / 引用并闭合）；各字段的玩法作用部分为推测。** 位置与占位模块：占地半径、相对扫描位置、geo 数据库注册、六边形地图 / 相机跟随、飞行高度。61 个实例：**24 个 selector 的 Default + 11 个（P11=1 分支的）Descriptor + 25 个被 411 条 `TUniteDescriptor.Modules` 直接引用的件**（三组互不相交，合计 60）；剩下的 `#125789` 无人引用。全部 2,204 个地面单位通过 24 个共享 selector 取 Position。

**2) 关键属性**（15 个声明，下表 8 行；另有 `PorteurMustBeVisible` 58、`ClampOutMap` 12、`MustUpdateZoneIndice` 6、`NearGroundFlyingAltitude` 5、`HasNearlyNullBBox` 2、`_ShortDatabaseName` 1）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`Radius`** | Float32 | 占位 / 碰撞 / 部署半径（游戏内部单位） | 58/61；130 / 390 / 520 / 780 / 1560；T-34 = 780 |
| **`RelativeScanningPosition`** | Vector | 扫描 / 命中判定相对原点 | 40/61；常见 `(0,0,520)`、`(0,0,1560)`；T-34 `(0,0,520)` |
| **`InGeoDb`** | Bool | 是否进入 geo 数据库（空间索引 / 目标候选） | 29/61 True；T-34 主件 True、P11=1 覆盖件**没写** |
| `AddToHexagonMap` | Bool | 是否加入六边形地图 | 25/61 True；T-34 主件 True |
| `CameraFollower` | ObjectRef → `TGfxDescriptorCameraFollower` | 相机跟随器 | 27/61；T-34 主件 `#47514`、覆盖件没写 |
| `GfxDescriptorPorteur` | ObjectRef → `TGfxDescriptorPorteur` | 可见载体 | 58/61；只有 4 个不同目标，T-34 为 `#18536` |
| `LowAltitudeFlyingAltitude` | Float32 | 低空飞行高度（飞机 / 直升机） | 15/61；7800 / 26000 / 39000；T-34 没写（地面） |
| `ClampInWorld` | Bool | 位置限制在世界内 | 41/61 True；T-34 两件都 True |

**3) 调用关系。** 出边：`GfxDescriptorPorteur`（58 条、4 个不同目标）、`CameraFollower`（27 条、8 个不同目标）。入边 447 条 = `TUniteDescriptor.Modules` 411 + `TModuleSelector.Default` 24 + `TModuleSelectorFilter.Descriptor` 11 + `TUniteDescriptorBarycentre.Modules` 1；60/61 被引用。T-34 第 **5** 条 `Position`：selector `#21125` → Default `#34664`（9 属性，含 `InGeoDb=True`、`AddToHexagonMap=True`、`CameraFollower=#47514`）；P11=1 filter `#34635` → `#47498`（6 属性，删掉上述三项）。selector `#21125` 共 228 条模块引用，filter `#34635` 被 4 个 Position selector 共用。
**4) 拼装提示。** 克隆 T-34 的 Position **要连 selector `#21125`、filter `#34635` 与两份描述符一起克隆**（公共对象，原地改影响 228 / 4 个单位）。优先按 `UnitMovingType` 选 donor：飞机 / 直升机必须带高度字段（只有 15 / 5 个实例写）；地面常见 `Radius 130/390/520/780`。不要让 P11=1 的覆盖件莫名其妙丢掉 `InGeoDb` / `AddToHexagonMap` / `CameraFollower`——它现在就是缺的；改 `Radius` 会改占位与部署间距，别只当显示参数。
**5) 待验证 / 实验。** E1：克隆 `#21125` + `#34635` + 两描述符，把 P11=1 分支改为完整主件副本（或只给 `#47498` 补 `InGeoDb=True`），看哪个场景的 geo 索引 / 相机行为变化，反推 1/2 语义。E2：把 P11=1 覆盖件的 `Radius 780→1560`，看部署占位 / 选中 / 碰撞是否改变。

## TTargetCoordinatorModuleDescriptor
**1) 作用与置信度：推测。** 全库唯一实例 `#34412`，只声明 `ControllerName="TargetCoordinatorController"` 一个属性；名字指向“目标协调”，但无任何配置字段，**全库共用**。2,204 个地面单位全部有，再加 23 个 FOB 型 `TUniteDescriptor`，无一缺席。

**2) 关键属性**（本类只声明 1 个；另列选择器侧接线）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`ControllerName`** | TableString | 唯一声明属性 | `TargetCoordinatorController` |
| 选择器 `Default` | → 本类 `#34412` | 唯一选择器 `#20861` 的 Default | 间接服务 2,227 条模块槽 |
| 选择器 `Selection` | `[#34410]` | `OR(11=1 \| 11=2)`、无 Descriptor、共享 filter（3,741 条链） | 两个上下文都落回 Default |
| 槽位 | T-34 第 **4** 条 `TargetCoordinatorModule` | selector `#20861` | 2,204 地面 + 23 `TUniteDescriptor` 共用 |

**3) 调用关系。** 出边 0；入边只有 1 条 `TModuleSelector.Default`（`#20861`），而该 selector 有 2,227 条模块引用（2,204 地面 + 23 FOB）。T-34 第 **4** 条，selector `#20861`，Default `#34412`。
**4) 拼装提示。** 没数值可调；2,227 单位共用同一个 selector 与描述符。新单位想“加目标协调”，直接复用 `#20861` 即可，不要克隆一份多余副本；想改行为只能换控制器实现（本数据没有第二实例可参照）。删除该槽位是唯一可做的结构实验，但全勤数据暗示它是核心。
**5) 待验证 / 实验。** E1：从克隆的 T-34 模块表里删掉 `TargetCoordinatorModule` 槽，进战斗看攻击 / 目标选择是否失效或崩溃（全部 2,204 地面单位都有它）。E2：给一个没有它的 FOB 补上 `#20861`，看是否有可见变化（预期没有）。

## TSelectionModuleDescriptor
**1) 作用与置信度：推测（行为）/ 确定（字段）。** 唯一实例 `#34432`：`IsSelectable=True`、`IsHighlightable=True`、`ControllerName="SelectionController"`。一个选择器 `#20882` 共用给 **4,454 条模块槽**（2,204 地面 + 2,250 `TUniteDescriptor`，含全部 2,227 个公司），即全库 4,454 个单位的选择 / 高亮开关都是同一份；gate 为 filter `#34407`（P11=1）。

**2) 关键属性**（下表含 3 个声明属性 + 1 条接线）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`IsSelectable`** | Bool | 是否可被点击选中 | 1/1 = True |
| **`IsHighlightable`** | Bool | 是否可高亮 / 悬停 | 1/1 = True |
| `ControllerName` | TableString | 固定 `SelectionController` | 1/1 |
| 选择器 `#20882`（接线） | `Selection=[#34407]`，P11=1 | T-34 第 **25** 条与 T-34 公司共用同一 selector；filter `#34407` 无 Descriptor | 4,454 条模块引用 |

**3) 调用关系。** 出边 0；入边 `TModuleSelector.Default` 1 条（`#20882`）。selector `#20882` 被 2,204 个地面单位 + 2,250 个 `TUniteDescriptor` 的 `Modules["Selection"]` 引用（共 4,454）。T-34 第 **25** 条；公司 `#53657` 的 `Selection` 也是 `#20882`。
**4) 拼装提示。** 想给单位加 / 换选择开关，必须**同时**克隆 selector `#20882` 与描述符 `#34432`（两者共享 4,454 单位，改 `#34432.IsSelectable=False` 等于全库不可选）。filter `#34407` 是公共的。原版无“不可选地面单位”样本；FPV 代码的做法是把克隆 selector 的 `Selection=[]` 来强制在所有上下文生效（可作为旁证）。T-34 复制时它的 Selection selector 不能丢。
**5) 待验证 / 实验。** E1：克隆 T-34 与 `#20882` + `#34432`，设 `IsHighlightable=False`，看悬停框 / 高亮是否消失而点击选中仍可。E2：把克隆 Selector 的 `Selection` 清空或把 `IsSelectable=False`，看战斗中能否点选（验证 gate 与字段谁生效）。

## TDebugModuleDescriptor
**1) 作用与置信度：推测。** 唯一实例 `#20881`。除 `ControllerName="DebugController"` 和 `_ShortDatabaseName="DebugModuleDescriptor"` 外，只有 `Modules`：4 个**模块槽名字符串**的清单 `["Damage","Position","Scanner","Visibility"]`。全体 2,204 个地面单位 + 23 个 `TUniteDescriptor` **直接挂**它（无 selector）；推测是调试面板 / 调试叠加层的模块白名单。

**2) 关键属性**（3 个声明，全部有）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`Modules`** | List\<TableString\> | 4 个模块槽名（字符串，不是对象引用） | `["Damage","Position","Scanner","Visibility"]`（仅此 1 份） |
| `ControllerName` | TableString | 固定 `DebugController` | 1/1 |
| `_ShortDatabaseName` | TableString | 内部短名，唯一 | `DebugModuleDescriptor` |

**3) 调用关系。** 出边 0（只有字符串）；入边：`TUniteAuSolDescriptor.Modules` 2,204 + `TUniteDescriptor.Modules` 23 = 2,227 条，全部直挂调用。T-34 第 **24** 条 `Debug`，值就是 `#20881`。此类的 `Modules` 与单位 `Modules` 不是同一种东西：它是裸名字列表，**不在引用图里**。
**4) 拼装提示。** 这是直挂模块，只能整体替换 `Modules["Debug"]` 的值；唯一实例被 2,227 单位共用，要先克隆 `#20881`。`Modules` 里的名字必须是真实槽名（否则大概被忽略 / 打日志，未验证）；改它只应为调试服务，不要当功能开关。删 Debug 槽风险低（推测）。
**5) 待验证 / 实验。** E1：克隆 `#20881`，把 `Modules` 改成 `["Damage"]` 或追加 `"WeaponManager"`，进战斗看调试信息行是否增减。E2：从克隆 T-34 移除 Debug 槽，看加载 / 战斗是否无变化（验证它只影响调试）。

## TIAStratModuleDescriptor
**1) 作用与置信度：推测（AI 语义）/ 确定（字段与引用）。** 78 个实例，全部被 78 个 selector 的 `Default` 引用（1:1）；这 78 个 selector 覆盖 2,204 个地面单位的 `IAStratModule` 槽。字段显示它给每个单位分配 AI 行为、类型池与“逃跑”阈值。T-34：selector `#21184`（InitStage=2，52 条模块引用）→ `#34723`：InitStage 2、`ComportementIAStrat=3`、`Fuite_IAStrat=-26.0`、`TypeForPoolSelection=21`；第 **22** 条。

**2) 关键属性**（5 个声明，全表）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`ComportementIAStrat`** | Int32 | AI 战略行为枚举（16 种值） | 77/78；3 最多（24 个）、7/9/11 各 6；T-34=3 |
| **`TypeForPoolSelection`** | UInt32 | AI 生成池 / 兵种选择编号（61 种值） | 78/78；众数 53/56/8 各 3；T-34=21 |
| **`Fuite_IAStrat`** | Float32 | “逃跑”阈值（按名），76 个有值时恒为 −26.0 | 76/78；T-34=−26.0 |
| **`InitStage`** | UInt16 | 初始化阶段（描述符与选择器都写） | 78/78 恒为 2；selector 侧也是 2 |
| `ControllerName` | TableString | 固定 `IAStratController` | 78/78 |

**3) 调用关系。** 出边 0（全是整数 / 浮点）；入边 `TModuleSelector.Default` 78 条（78 个不同 selector），这 78 个 selector 被 2,204 个地面单位的 `Modules["IAStratModule"]` 引用；selector 侧另写 `InitStage=2`。T-34 的 `#21184` 也被其公司 `#53657` 引用（共 52 条模块引用），所以不能原地改。T-34 第 **22** 条。
**4) 拼装提示。** 克隆 T-34 时要一起克隆 `#21184` 与 `#34723`，并按同兵种 donor 选 `ComportementIAStrat` / `TypeForPoolSelection`（都是 16 / 61 种封闭值，别自由发明）。`InitStage` 恒为 2（selector 与描述符都要保持）；`Fuite_IAStrat` 有 2 个实例没写，说明它不是必填，−26.0 是唯一观测值。有 1 个实例缺 `ComportementIAStrat`，缺省行为未知。
**5) 待验证 / 实验。** E1：克隆 `#21184` + `#34723`，把 `ComportementIAStrat` 3→7（或 `TypeForPoolSelection` 21→16）并进遭遇战，观察 AI 是否更主动 / 换兵种池。E2：把 `Fuite_IAStrat` 从 −26 改 0（或删字段），观察撤退 / 逃跑判定是否变化。

## TStateEngineModuleDescriptor
**1) 作用与置信度：确定（字段与实例映射）/ 推测（mode 语义）。** 状态机入口描述符：`InitialStateId`（起始状态名）+ `StateEngineUpdateMode`（更新模式）。5 个实例按实体类型严格分工，全库 5/5 被引用：
`#34431` UnitIdle / mode 4 → 1,925 地面 + 23 个 `TUniteDescriptor`（selector `#20880`）；`#45208` UnitAirplaneIdle / mode 12 → 279 个固定翼（selector `#32311`，Factory 7 的 264 + Factory 12 的 15）；`#81173` CompanyInit / mode 4 → 1,948 个公司（selector `#58982`）；`#91302` CompanyInit / mode 12 → 279 个航空连公司（selector `#77122`）；`#114257` `StateEngineGroupController` / GroupIdle / 无 mode（`_ShortDatabaseName="WargameGroupStateEngineDescriptor"`）→ `WargameGroup #114246` 直挂。T-34：selector `#20880` → `#34431`，第 **23** 条。

**2) 关键属性**（4 个声明）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`InitialStateId`** | TableString | 状态机起始状态名 | UnitIdle / UnitAirplaneIdle / CompanyInit（2 个）/ GroupIdle |
| **`StateEngineUpdateMode`** | UInt32 | 更新模式 | 4（地面、普通公司）/ 12（飞机、航空连公司）；Group 件不写 |
| `ControllerName` | TableString | 派发控制器名 | `StateEngineController` 4 个；`StateEngineGroupController` 1 个 |
| `_ShortDatabaseName` | TableString | 仅组状态机有 | `WargameGroupStateEngineDescriptor`（留给 Group） |

**3) 调用关系。** 出边 0；入边：4 个 selector 的 `Default`（`#20880/#32311/#58982/#77122`）各 1 + `TUniteDescriptor.Modules` 1 条（WargameGroup → `#114257`）。selector 的实际规模：#20880 共 1,948 条（1,925 地面 + 23 TUniteDescriptor）、#32311 279、#58982 1,948、#77122 279。T-34 第 **23** 条；T-34 公司 `#53657` 用 `#58982 → #81173`。
**4) 拼装提示。** 先决定实体类型：地面用 `#20880+#34431`（UnitIdle），固定翼用 `#32311+#45208`（UnitAirplaneIdle, mode 12），公司用 `#58982+#81173`（CompanyInit, mode 4），航空连公司用 `#77122+#91302`；`WargameGroup` 的 GroupIdle 是直挂 `#114257`。改 `InitialStateId` 必须对应控制器里存在的状态名（否则可能卡死 / 崩溃，未验证）；mode 4 与 12 的差别未知。selector 都是共享的，克隆单位时要连 selector 一起克隆。
**5) 待验证 / 实验。** E1：克隆 T-34 的 `#20880` + `#34431`，把 `InitialStateId` 改成 `CompanyInit` 并 mode 12，看出生 / 部署是否异常（判断状态名与 mode 的真实绑定）。E2：克隆 279 个飞机用的 `#32311` + `#45208`，把 `UnitAirplaneIdle` 换 `UnitIdle`，看飞机能否起飞 / 是否直接坠落（验证状态机的强约束）。

## TModuleSelector
**1) 作用与置信度：确定。** 单位 / 公司的 `Modules` MapList 里最常见的值：把“模块槽”包装成一个“控制器 + 条件分支 + 默认描述符”的选择器。10,918 个实例全部被引用（`TUniteAuSolDescriptor.Modules` 45,138 条 + `TUniteDescriptor.Modules` 16,659 条 = 61,797 条）。33 个 `ControllerName` 与 33 个 `Default` 目标类；除 `MouvementHandlerController` 可选 3 个移动类、`GhostManagerController` / `CadavreController` 无 Default 外，其余 30 个控制器各对应 1 个目标类。`Default` 有 10,912 个，缺的 6 个是 1 个 GhostManager 与 5 个 Cadavre（它们只靠带 `Descriptor` 的 filter 生效）。

**2) 关键属性**（5 个声明，全表）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`ControllerName`** | TableString | 分派键；selector 与它选的描述符都写同一个名字。33 种 | TypeUnit 2,227、CompanyUnit 2,227、Label 2,195、WeaponManager 2,008、MouvementHandler 559、MissileCarriage 489、GroupeCombat 372、Fuel 281、Damage 209、ScannerConfiguration 98、IAStrat 78、…、8 个单实例 |
| **`Selection`** | List\<ObjectRef → `TModuleSelectorFilter`\> | 条件列表。1 项 8,714 个 / 2 项 2,204 个；共 13,122 条链接指向 2,248 个共享 filter | **2 项的全部且仅是 TypeUnit selector**（2,204） |
| **`Default`** | ObjectRef → 33 种模块描述符 | 默认 / 兜底模块。10,912/10,918 有；6 个缺失见上 | T-34 TypeUnit → `#41576`；CompanyUnit → `#41577` |
| `InitStage` | UInt16 | 初始化阶段，仅 IAStrat 相关使用 | 78/10,918，恒为 2；78 个全是 IAStratController |
| `_ShortDatabaseName` | TableString | 仅 5 个 Halo selector 的自述名 | HaloModuleDescriptor / InfantryHalo / HeliHalo / PlaneHalo / BuildingHalo |

**3) 调用关系（三件套 + 条件机制）。** 出边：`Selection` → `TModuleSelectorFilter`（2,248 个不同对象、13,122 条），`Default` → 33 个描述符类（10,912 条，最大：TypeUnit 2,227、CompanyUnit 2,227、Label 2,195、WeaponManager 2,008）；入边：`TUniteAuSolDescriptor.Modules` 45,138 + `TUniteDescriptor.Modules` 16,659。T-34 的 **20/25** 条是 selector（其余 5 条 Flags / LinkTeam / ApparenceModel / Transportable / Debug 直挂），按 1 基序号是 1、3、4、5、6、8、9、10、12、13、14、15、16、17、18、20、21、22、23、25；对应对象：`#28609` TypeUnit、`#20888` Critic、`#20861` TargetCoord、`#21125` Position、`#20863` Inflammable、`#20865` Experience、`#28610` CompanyUnit、`#20867` Visibility、`#28612` WeaponManager、`#21116` Damage、`#20871` Halo、`#22640` MouvementHandler、`#28607` Fuel、`#22899` ScannerConfiguration、`#20875` Scanner、`#20877` GhostManager、`#20878` Cadavre、`#21184` IAStrat、`#20880` StateEngine、`#20882` Selection。**只有 `#28609`、`#28610`、`#28612` 是 T-34 私有**，其余 17 个 selector 都被其他单位共用（`#20882` 4,454、`#20861/#20863/#20877` 2,227、`#20865` 2,131、`#20880` 1,948、`#20867` 1,631、`#20871/#20878` 1,291、`#20888` 774、`#20875` 232、`#21125` 228、`#22640` 83、`#21184` 52、`#21116` 28、`#22899` 24、`#28607` 5）。
**三件套读法（数据闭合部分）：** `ControllerName` 是分派键（selector 与描述符同名）；`Selection` 是一组 filter；每个 filter = **必填** `Condition` + **可选** `Descriptor`。带 `Descriptor` 的 filter 在条件命中时把 `Default` 换成该描述符（仅在 5 类模块上出现：TypeUnit 2,204 个全取 11=2、ApparenceModel 23 个取 2、Position 11 个取 1、Cadavre 5 个取 1、GhostManager 1 个取 2）。**没有 Descriptor 的 filter 只有 4 个共享对象**（`#34407` = P11=1，4,927 条链；`#34410` = OR(1,2)，3,741 条；`#81169` = OR(AND(11=2, Bool23), 11=1)，2,194 条；`#81171` = P11=2，3 条）：它们要么直接落回 `Default`，要么是“门”。数据本身**不能**区分“未命中 → Default 兜底”与“命中无 Descriptor → Default”这两种读法；6 个无 Default 的 selector（GhostManager、Cadavre）证明至少“只在命中时存在”是真实形态。条件词表封闭：2,246 个 `ParamEquals_Integer(ParamId=11)`（2,229 个值 2，17 个值 1）+ 2 个 OR（`#47305`=OR(1,2)、`#94109`=OR(AND(11=2, ParamId23 布尔),1)），总共只引用 6 个 condition 对象。**`ParamId=11` 是场景 / 上下文（不是升级等级）**：FPV 代码注释说 `CreateSpawnedUnit` 的 spawned-object 上下文=1；军械库等场景也用 1/2，但哪个值对应军械库尚无实机定论（见 `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md` 的“未最终解释”）。

**4) 拼装提示。** 克隆原则：**任何 selector 都先克隆再改**（T-34 的 20 个里 17 个共享；全库 10,918 个都被引用）。改已有模块换 Default 时要同时处理 `Selection`：例如换 TypeUnit 只换 Default 而留着 P11=2 的 Descriptor，P11=2 仍会选旧描述符。新增模块槽 = 在单位 `Modules` MapList 里用**准确的槽名**（见 T-34 表）挂一个 selector；用回同一个 `ControllerName` 时描述符也要写同名字符串。`Default` 为空的槽（Ghost / Cadavre）不能照抄成“普通 selector”；`InitStage` 仅 IAStrat 用。无条件强制生效的写法是 `Selection=[]`（FPV 代码先用过，属实测级证据但仍需自测）。公共 filter `#34407/#34410/#81169/#81171` 与 condition `#47302/#47303/...` 一律别改。最后：`Modules` 顺序 / 条目数不是 schema 强制；少槽是否崩，只能实验。
**5) 待验证 / 实验。** E1：克隆 T-34 的 TypeUnit selector `#28609`，只把 `Selection` 置空（或只保留 P11=1 的 `#34407`），进军械库 / 战斗看成员筛选、名称、军械库条目是否还在——判断 Selection 是门还是兜底；另用一个无 Default 的 Cadavre selector 做 `Selection=[]` 对照（预期模块消失）。E2：在克隆单位里保留旧 Default 但换掉 TypeUnit 的 P11=2 `Descriptor`，看两种场景分别读到哪份描述符（验证覆盖优先级）。

## TModuleSelectorFilter
**1) 作用与置信度：确定（结构）/ 推测（上下文语义）。** 选择器的条件分支：`Condition`（必填，引用一个 `TModuleSelectorCondition_*` 对象）+ `Descriptor`（2,244/2,248，有则命中时覆盖 `Default`）。2,248 个全部被 `TModuleSelector.Selection` 引用（13,122 条）。**2,239 个只用一次；4 个公共 filter 合计 10,865 条引用**（#34407 4,927、#34410 3,741、#81169 2,194、#81171 3）；另有 5 个位置 filter 各 2–6 次（合计 18 条）。带 Descriptor 的目标只有 5 类：TypeUnit 2,204、ApparenceModel 23、Position 11、Cadavre 5、GhostManager 1（后两类无 Default）。

**2) 关键属性**（2 个声明 + 2 个条件侧字段）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`Condition`** | ObjectRef → `TModuleSelectorCondition_*` | 条件对象。2,246 个 ParamEquals_Integer + 2 个 OR；全库只引用 6 个 condition | `#47302`=P11=1（17 个 filter）、`#47303`=P11=2（2,229 个）、`#47305`=OR(1,2)、`#94109`=OR(AND(11=2,B23),1) |
| **`Descriptor`** | ObjectRef → 模块描述符 | 命中时顶替 selector 的 `Default`；没有就只靠 Default | 2,204 TypeUnit（全 P11=2）、23 Apparence（2）、11 Position（1）、5 Cadavre（1）、1 Ghost（2） |
| 条件侧 `ParamId` | Int32（条件类上） | 条件参数编号；值**只有 11** | 11 |
| 条件侧 `ParamValue` | Int32（条件类上） | `ParamEquals_Integer` 的比较值；只有 1 / 2 | 1 = 17 个 filter；2 = 2,229 个 |

**3) 调用关系。** 出边：`Condition` → 6 个 condition 对象；`Descriptor` → 5 个描述符类、2,244 条（去重后 2,204 TypeUnit + 23 Apparence + 11 Position + 5 Cadavre + 1 Ghost）。入边：`TModuleSelector.Selection` 13,122 条，2,248 个全部被引用。**T-34 的 21 条 Selection 链接落在 6 个 filter 上**：`#34410`×12（Critic、TargetCoord、Inflammable、Visibility、WeaponManager、Damage、Halo、MouvementHandler、Fuel、Scanner、IAStrat、StateEngine）、`#34407`×5（TypeUnit、Experience、CompanyUnit、ScannerConfiguration、Selection）、`#41575`×1（TypeUnit P11=2 → `#53656`）、`#34635`×1（Position P11=1 → `#47498`）、`#34428`×1（GhostManager P11=2 → `#47334`）、`#34429`×1（Cadavre P11=1 → `#47335`）。
**4) 拼装提示。** 克隆 filter 时优先复用现成 condition（只读对象，6 个全部别编辑）；想“永远生效”可引用 `#47305`（OR 1|2），想“只在上下文 1 / 2”引用 `#47302` / `#47303`。**不要给公共 filter `#34407/#34410/#81169/#81171` 加 Descriptor**（会全局改）。`Descriptor` 的类型必须匹配槽位期望的类，否则类型校验失败。想让 GhostManager / Cadavre 这种无 Default 的槽在另一上下文出现，就得新增一条带对应 Condition 的 filter 并挂进 Selection（目前只有 1/5 个实例，改法未验证）。`Condition` 词表封闭：新增 `ParamId` 或比较值没有原版样本。
**5) 待验证 / 实验。** E1：克隆 `#41575`，把它的 `Condition` 改成 `#47302`（P11=1），看 T-34 是否在另一场景变成瘦身描述符（验证上下文 1/2 对调后哪个场景用 Filters）。E2：克隆 `#34635`，把 Descriptor 换成 `Default #34664` 的克隆（同类型，见 Position 节），看 P11=1 的 Position 是否“补回” `InGeoDb`。

## TModernWarfareOrderableModuleDescriptor
**1) 作用与置信度：确定（数据与字段结构）/ 推测（各布尔对 UI 的精确作用）。** 命令 / 订单许可：**28 个 Bool**（另 1 个 `ControllerName`，合计 29 个属性）+ `ModernWarfareOrderableController`。24 个实例 = 24 种命令组合；24 个 selector 各带唯一 `Default`（`Selection=[#34410]`，OR(1,2)、无 Descriptor），被 2,227 个 `TUniteDescriptor` 公司各用 1 次；**0 个 `TUniteAuSolDescriptor` 使用**。最大组合 `#81174` 给 875 个公司（T-34 公司 `#53657` 的 `#58983 → #81174`，13 个 True）；`#81342` 349 个、`#91303` 279 个；只有 `#91303` 有 8 个 `CanAirplane*`（279 个航空连公司，selector `#77123`）。T-34 的 25 条里**没有**它；它在 T-34 公司 `#53657` 的 8 条里排第 5（`ModernWarfareOrderable`）。

**2) 关键属性**（29 个属性：`ControllerName` + 28 个 Bool；下表为分组，代表行）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| **`ControllerName`** | TableString | 24/24 固定 `ModernWarfareOrderableController` | 24/24 |
| `CanMove` / `CanStop` / `CanReverse` | Bool | 基础移动命令 | 填 23 / 24 / 9；写出的均为 True |
| `CanAttack` / `CanShoot` / `CanMoveAndAttack` | Bool | 攻击 / 开火 / 移动射击 | 12 / 13 / 13（24 个中） |
| `CanMerge` / `CanSplitCompany` / `CanSpread` | Bool | 公司合并 / 拆分 / 散开 | 17 / 17 / 22 |
| `CanLoadIntoTransport` / `CanUnloadFromTransport` / `CanLoadUnit` | Bool | 上下运输 / 载人 | 9 / 6 / 6 |
| `CanAskForSupply` / `CanGoGetSupply` / `CanSupplyUnit` | Bool | 补给申请 / 取补给 / 补给别人 | 23 / 22 / 4 |
| `CanLand` / `CanGoUp` / `CanGoDown` / `CanEnterDistrict` | Bool | 起降 / 升降 / 进镇 | 7 / 7 / 7 / 2 |
| `CanAirplanePatrol` / `CanAirplaneAttack` / `CanAirplaneTakeOff` / `CanAirplaneEvacuate` / `CanRefuelAirplane` / `CanRepairAirplane` / `CanRearmAirplane` / `CanAirplaneShoot`（8 个） | Bool | 航空命令开关，**只在 `#91303` 出现** | 各 1/24；279 个航空连公司共用 |

> 未列出的 Bool 只有 `CanFollowFormation`（23/24）等其余字段见 `schema_reference`；**只有 True 被写出**，缺失 = False（推测）。全 24 个实例中 Bool 共有 28 个键，别把 `ControllerName` 算成第 29 个开关。

**3) 调用关系。** 出边 0；入边：`TModuleSelector.Default` 24 条（24 个不同 selector）；这 24 个 selector 被全部 2,227 个 `TUniteDescriptor` 的 `Modules["ModernWarfareOrderable"]` 各引用 1 次；地面单位 0。T-34 的 25 条：无。T-34 公司 `Company_T34_85M #53657`：`Modules["ModernWarfareOrderable"] = #58983 → #81174`，13 个 True = `CanMove, CanAttack, CanStop, CanFollowFormation, CanShoot, CanMerge, CanMoveAndAttack, CanSplitCompany, CanSpread, CanReverse, CanAskForSupply, CanGoGetSupply, CanLoadIntoTransport`；`#81174` 共 875 个公司共用。
**4) 拼装提示。** **不要试图把它加进 `TUniteAuSolDescriptor.Modules`**——原版 0 个地面单位这么干，命令栏读的是公司。要改 T-34 的命令：克隆公司 `#53657` 的 8 条模块，并把 `#58983` selector 与 `#81174` 描述符也克隆（共享 875 个公司，原地改会影响所有）。想加一项命令，补一个 Bool=True 即可（别补 False，原版没有 False）；删命令就从属性里删（或写 False，未验证）。只有航空连公司用 `#91303` 的 8 个 `CanAirplane*`；给 T-34 公司加它们大概无效（见 E2）。唯一组合 `#94086` 只有 5 个 True（`CanStop, CanMerge, CanSplitCompany, CanSupplyUnit, CanAskForSupply`），像是补给型。
**5) 待验证 / 实验。** E1：克隆 `#58983` + `#81174`，删掉 `CanReverse`（或 `CanAttack`），进战斗看 T-34 的命令栏按钮是否真的消失（验证 Bool → 按钮）。E2：给 T-34 公司克隆的 orderable 加 8 个 `CanAirplane*` 并全设 True，看是否没有航空命令栏；再给 279 个航空连的 `#91303` 删一个 `CanAirplanePatrol`，看巡逻按钮消失。

## TTypeUnitTag
**1) 作用与置信度：推测（遗留标签表，未被接线）；结构计数确定。** 11 个实例只有 `DebugTagName`（文本）与 `DescriptorId`（16 字节）。名字是旧 Wargame 式的 11 个标签：`Air, Air_Airport, Air_Carrier, Airborne, Airport, Carrier, Harbor, Marine, Naval, Para, Standard`。**全库 ObjectReference 入边 0、出边 0**；对全部属性值做字节扫描，这 11 个 `DescriptorId` 只在自身 `DescriptorId` 字段出现各 1 次。`DescriptorId` 的 16 字节结构 = 8×00 + `uint32 10` + `uint32 (1000+i)`（i=0…10），像手写枚举而非 hash（推测是旧版本标签 / 编辑器遗留）。

**2) 关键属性**（2 个声明，全表）

| 属性 | 类型 | 含义 / 用法 | 典型值 / 范围（实测） |
|---|---|---|---|
| `DebugTagName` | TableString | 标签显示名 / 旧调试名 | `Air`、`Air_Airport`、`Air_Carrier`、`Airborne`、`Airport`、`Carrier`、`Harbor`、`Marine`、`Naval`、`Para`、`Standard` |
| `DescriptorId` | DescriptorId（16 字节） | 结构 = 8 字节 0 + 10 + 1000+i；不是对象引用 | `0000000000000000 0a000000 e8030000` … `… f2030000` |
| 引用入度（接线） | — | 0 条 ObjectReference；DescriptorId 字节全库只命中自身 | — |

**3) 调用关系。** 出边 0、入边 0；不参与任何对象的引用图，也不在 T-34 的 25 条 / 公司 8 条里。与 `UnitTypeTokens`（7 个特化 token）、`TTypeUnitModuleDescriptor.Filters[3]` 数值无交集。EXE 的 RTTI 里能看到 `TVectorWithInSituStorage<PBVTTypeUnitTag, 4>` 一类引擎侧类型（`archive/shelved/reverse_engineering/re_rtti.txt`），说明引擎曾有这个类；但数据里没有挂点（推测为旧标签系统 / 未迁移数据）。
**4) 拼装提示。** 不要用。要给单位分类 / 筛选，走本文件的 `TypeUnitValue` + `TypeUnitHintToken`（职能）、`UnitTypeTokens` + `Filters[3]`（牌组特化）、`Filters[1]` / `Filters[4]`（悬停 / 杂项标签）。克隆一个 `TTypeUnitTag` 不会让任何东西引用它：NDF 没有给这 11 个对象连线的字段（唯一两字段都不是 ObjectReference）。若工具里有“类型标签”选项，按只读遗留处理。
**5) 待验证 / 实验。** 无（数据侧无入边、无出边、无可用拼装入口；已做的字节全库扫描 0 外部命中）。若要探引擎是否还读它，需要逆 EXE 的 `TTypeUnitTag` 引用者，不属于 NDF 拼装实验。

## 实验候选清单

| 优先级 | 类 / 字段 | 改法 | 预期观察 |
|---|---|---|---|
| P0 | `TModuleSelector` / `Selection`、`ParamId=11` | 克隆 T-34 的 TypeUnit selector + 两 filter；把 P11=2 的 Descriptor 指向主件副本、保留 P11=1 原样；另组只改 P11=1 | 判定 1/2 哪个是军械库 / 战场，验证“命中 → Descriptor、否则 Default/缺席” |
| P0 | `TTypeUnitModuleDescriptor.Filters[3]` ↔ `UnitTypeTokens` | 只在克隆的 Filters[3] 追加海军 token `62506243794138`（不动 UnitTypeTokens）；反向只删 UnitTypeTokens 一个 token | 看“能否进牌组 / 军械库是否显示”跟哪边；原版 77 个天然差异就是对照 |
| P0 | `TTypeUnitModuleDescriptor.Filters[2]` / `ProductionYear` | 对称两组：只改 Filters[2] 的 3 个 era token；或只改 ProductionYear（1980/1981/1985/1986 边界） | 确认 Filters[2] = era(ProductionYear) 的派生关系，以及牌组年代限制读哪边 |
| P1 | `TTypeUnitModuleDescriptor.Filters[1]` / `Filters[4]` | 逐轴删 / 换一个 hash（一次只动一个），记录对应单位 | 军械库 hover / 搜索筛选 chip 的文案与开关；反推 50 个悬停组、24 个杂项标签 |
| P1 | `TModuleSelector` / `Selection` 语义 | 克隆 T-34 TypeUnit selector，`Selection=[]`；另用无 Default 的 Cadavre selector 同样置空 | 前者仍可加载？后者模块是否消失？区分“门控”与“Default 兜底” |
| P1 | `TFlagsModuleDescriptor.InitialFlagSet` | 克隆 `#20917` → 删 57；另组删 55，或给地面单位加 109 | 反舰弹拦截资格（57）、目标分类（109）是否变化；55 的语义待解 |
| P1 | `TModernWarfareOrderableModuleDescriptor` | 克隆 `#58983` + `#81174`，删 `CanReverse` / `CanAttack`；另一组给 T-34 公司加 8 个 `CanAirplane*` | 命令栏按钮增减；航空开关是否只在 `#91303` 的航空连生效 |
| P1 | `TStateEngineModuleDescriptor` | 克隆 `#20880` + `#34431`：`UnitIdle`→`UnitAirplaneIdle` / mode 4→12；对称用飞机 `#32311` 换 `UnitIdle` | 出生 / 部署 / 起飞是否异常；两个 mode 4 vs 12 的实际差别 |
| P2 | `TPositionModuleDescriptor` | 克隆 `#21125` + `#34635` + 两描述符；P11=1 分支改为完整主件副本；或 `Radius 780→1560` | 占位 / 部署间距、geo 查询 / 相机差异；验证 P11=1 覆盖件缺三项是否有意 |
| P2 | `TCompanyUnitModuleDescriptor.CompanyDescriptor` | 克隆 T-34 后只把 CompanyDescriptor 换成别车公司；反向克隆公司但共享 8 条子模块 | 编制 / 卡面是否随公司变、子模块是否串扰；验证唯一编制入口 |
| P2 | `TTypeUnitTag` | 无数据侧入口（0 引用）；不要为它造引用字段 | 无。若要查引擎读取者，需逆 EXE，不走 NDF |
