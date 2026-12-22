# TAttacheAeroportModuleDescriptor · 机场挂接模块（AttacheAeroport）

> 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 字段 / 引用 / 279 集合关系）
> 行为语义（“固定翼归场”）来自命名与 rd_mod 文档，**未实机**；tests 全部 `not_run`。
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）全库只读重算，2026-12-21。
> 配套 JSON：`data/modules/deep/TAttacheAeroportModuleDescriptor.json`（完整证据、来源、6 条实验规格、12 条未决项）。
> 旧浅层：`docs/modules/06-misc.md` L17、L180–196、L279；`docs/modules/00-overview.md` L17。

## 一句话

`Modules['AttacheAeroport']` 的最终描述符：全库 **1 个对象 `#45206`**，唯一字段 `ControllerName='AttacheAeroportController'`，**没有任何可调参数**；经唯一共享 selector **`#32309`** 覆盖 **全部 279 架固定翼**。T-34、全部 262 架直升机、全部 36 艘舰/驳船都没有。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TAttacheAeroportModuleDescriptor`，class_id 122 |
| 实例 | **1** 个：`#45206`（无 `ClassNameForDebug`、无 `_ShortDatabaseName`、无 `DescriptorId`） |
| 声明属性 | **1** 个：`ControllerName`（TableString，prop id 716）；实例 1/1 写 = `AttacheAeroportController`（strings[12747]） |
| 出边 | **0**（唯一字段为字符串；无引用/列表） |
| 直接入边 | **1** 条：`TModuleSelector #32309.Default` |
| 间接入边 | selector `#32309` 被 **279 个 `TUniteAuSolDescriptor`** 的 `Modules['AttacheAeroport']` 引用（每家恰 1 条） |
| 全库单位 | 2,204 个 `TUniteAuSolDescriptor`，279 个有该槽 = **12.66%**；2,641 个 `TUniteDescriptor` 无一有该槽 |
| 同集合 | Flare `#32312` 279、`TMouvementHandlerAirplaneDescriptor` 279、Flags 2 / 101 279、公司 `Airplane` 279、公司 `Label.IsPlane` 279（公司行） |
| T-34 | **无**：`#19914` 的 25 条模块里没有；T-34 全家族都没有 |
| 旧浅层 | 1 实例 / 1 字段 / 279 / 同 Flare 279 / 共享 #32309 / T-34 无 —— 本次全部复算一致 |

## 2. 对象与全部字段

```text
TAttacheAeroportModuleDescriptor #45206        （全库唯一实例；只有 1 个属性）
  ControllerName : TableString = "AttacheAeroportController"   （strings[12747]）

TModuleSelector #32309                          （全库唯一 ControllerName='AttacheAeroportController' 的 selector）
  ControllerName : "AttacheAeroportController"  （与描述符同串）
  Selection      : [ TModuleSelectorFilter #34410 ]
  Default        : -> TAttacheAeroportModuleDescriptor #45206
  （无 InitStage；无 _ShortDatabaseName）

TModuleSelectorFilter #34410                    （通用共享过滤器，不是本类专用）
  Condition -> #47305 TModuleSelectorCondition_OR
      A: #47302 ParamEquals_Integer(ParamId=11, ParamValue=1)
      B: #47303 ParamEquals_Integer(ParamId=11, ParamValue=2)
  （无 Descriptor → 按原版惯例走 Default；无专属条件参数）
```

- `schema_reference.json` L11565 起：`objects=1`，`ControllerName used=1/total=1/fill=1.0`，sample 为 `"12747"`。**该 sample 是字符串表索引，不是实际值**（`schema_reference.value_desc` 对 TableString 返回 index）；实际字符串在 `n.strings[12747]` = `'AttacheAeroportController'`。
- `#34410` 被 **3,741 个 selector**（21 种 ControllerName）共用；AttacheAeroport 只占其中 1 个 selector。不要原地改。
- 类只声明 1 个属性（`docs/UNIT_SCHEMA.md` L529）；字段清单 = `key_fields` 只有 `ControllerName` 一项，**没有“隐藏的第二字段”**在 schema 里。

## 3. 引用关系与 279 集合

### 3.1 入边（全库递归重算）

| 来源 | 路径 | 条数 |
|---|---|---:|
| `TModuleSelector #32309` | `Default → #45206` | **1**（#45206 唯一入边） |
| `TUniteAuSolDescriptor` | `Modules['AttacheAeroport'] → #32309` | **279**（279 个不同单位，各 1 条） |
| 其他类 / `TUniteDescriptor` / filter.Descriptor / 直挂单位 | — | **0** |

全库 126,019 个对象递归扫过所有 ObjectReference（含 List / Map / MapList）：
`#45206` 入边 = 1、出边 = 0；`#32309` 入边 = 279（全部来自 `TUniteAuSolDescriptor.Modules`，key 全部 `AttacheAeroport`，值全部 `#32309`，没有别的 key，也没有直接指向描述符的值）。

A-10 的完整链（0 基索引来自当前库）：

```text
Unit_A10_Thunderbolt_II #20557   (Factory 7, UnitMovingType 6, 27 modules)
  └ Modules[21]{AttacheAeroport} → TModuleSelector #32309
        ├ Default → TAttacheAeroportModuleDescriptor #45206
        └ Selection → TModuleSelectorFilter #34410 → OR(P11=1, P11=2)
```

### 3.2 279 集合：逐一相等 / 不等 的类

**相等（全部差集 0）：**

| 集合 | 计数 | 备注 |
|---|---:|---|
| 本模块 `Modules['AttacheAeroport']` | 279 | 基准 |
| `Modules['FlareModule']` 直指 `TFlareModuleDescriptor_MW #32312` | 279 | 全库 315 个 Flare 中的固定翼那 279 个 |
| `Modules['MouvementHandler']` 的 selector.Default 为 `TMouvementHandlerAirplaneDescriptor` | 279 | 另 262 个直升机、1,663 个陆上 |
| `Flags.InitialFlagSet` 含 **2** / 含 **101** | 279 / 279 | 2 == 101 == AttacheAeroport |
| 公司 `Modules['Airplane']` → `TAirplaneModuleDescriptor #77121` | 279 | 经 `unit.Modules['CompanyUnit'].Default.CompanyDescriptor` 把 2,204 个单位映射到公司（2,204/2,204 覆盖） |
| 公司 `Label.IsPlane=True` | 279 公司行 | 见下“口径坑” |

**不等（别拿这些当固定翼判据）：**

| 集合 | 计数 | 说明 |
|---|---:|---|
| `UnitMovingType=6` | **541** | = 279 固定翼 + 262 直升机；`Flags 100` 也是 541 |
| `Factory=7` ∪ `Factory=12` | **329** | Factory7 共 264 全在 Attache 集合；Factory12 共 65 只有 15 在；余 50 = 32 艘 moving9 军舰 + 4 艘驳船 + 8 架舰载直升机 + 6 辆岸基反舰导弹发射车 |
| 全部 `FlareModule` | **315** | 279 固定翼 `#32312` + 32 军舰 + 4 驳船 `#30474`；`Flags 21` 也是 315 |
| `HeliApparence` | 262 | 全部直升机的另一个直挂模块（无 selector） |
| `Transporter` 287 / `GroupeCombat` 372 / `CommandManager` 163 | — | 不同集合 |

- **口径坑**：`TWargameLabelModuleDescriptor.IsPlane=True` 只有 **275 个 label 对象**（schema `used=275/2196`）；其中 4 个 label 的 selector 各被 2 家公司共用 → 公司行 **279**（271×1 + 4×2 = 279）。所以“IsPlane=True == AttacheAeroport 279”是在公司行层成立，不是对象层 275。不要拿 275 说不等。
- 279 分布：Factory 7 = 264、Factory 12 = 15；`UnitMovingType` 全为 6；23 个国家；ProductionYear 1952–1996。`UnitMovingType=6` 里混着 262 架直升机，**判别固定翼请用 `TMouvementHandlerAirplaneDescriptor` + 本模块**。

### 3.3 T-34 没有

`Unit_T34_85M #19914` 的 `Modules` 有 25 项，**没有** `AttacheAeroport` 键，也**没有** `FlareModule`。T-34 家族 `Unit_T34B #19913`、`Unit_T34_85M1 #19915`、`Unit_T_34_NK #19992`、`Unit_T_34_URSS #19993` 都无。其公司 `Company_T34_85M #53657` 的 8 个模块里没有 `Airplane`，`Label #87907` 没写 `IsPlane`。

### 3.4 名字相近但**不是**本类

| 对象 | 关键字段 | 与本类关系 |
|---|---|---|
| 公司层 `TAirplaneModuleDescriptor #77121` | `ControllerName='AirplaneController'`、`EvacuationTime=8.0` | 279 家公司的 `Modules['Airplane']` 直挂；同集合但无 NDF 引用 |
| 队伍层 `TModernWarfareTeamAirportModuleDescriptor #114247` | `ControllerName='TeamAirportController'`、`SupplyDescriptor→TModernWarfareSupplyDescriptor #22` | 宿主是 `TModularUnitDescriptor #114244`（`_ShortDatabaseName='WargameTeamUnitDescriptor'`、WorldIndex=2）的 `Modules['TeamAirportModule']`；独立 1 个，不引用本类 |
| `TModernWarfareSupplyDescriptor #22` | Fuel 80/s（耗约 1e-5）、Health 0.03/s（耗 5）、Ammo 35/s（耗 35）、CP 成本 0.01 | TeamAirport 的补给规则；TK3600 速查表写“21=normal units，22=planes” |
| `TMouvementHandlerAirplaneDescriptor` | 12 个字段（altitude/physics 等） | 279 个固定翼的运动处理器；集合同本类；无相互引用 |

不要把“有 AttacheAeroport”与“公司 Airplane”“TeamAirport”互相替代：它们是三层不同的东西（单位控制器 / 公司交付/撤离模块 / 队伍级机场补给），本类与它们没有直接 ObjectReference。

## 4. EXE / 运行期线索（只读，未运行游戏）

`data/orig/WarGame3.exe.orig`：30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`；PE imagebase 0x400000。

| 串 | 文件偏移 → VA | 只读旁证 |
|---|---|---|
| `TAttacheAeroportModuleDescriptor` | 0x15BE588 → **0x19BF188** | 文件 0x82B1B4（VA 0xC2BDB4）唯一 imm32 引用；位于类注册序列 `push 0; push 0x1C; push 0x19BF188; push 0xC31D60; call`。工厂 **0xC31D60**：`push 0x1C; call 0x556F90` 分配 28 字节，`[esi]=vtable 0x19BF13C`，`[esi+0x18]=0`。→ 引擎注册了 28 字节、带 vtable 的 `TAttacheAeroportModuleDescriptor` 运行期类。 |
| `AttacheAeroportControllerName` | 0x15A5648 → **0x19A6248** | 0x683124（VA 0xA83D24）唯一 imm32 引用；在 `<X>ControllerName` 名字表中（邻 `AirplaneControllerName`、`BattleGroupApparenceControllerName`） |
| `AttacheAeroportModuleName` | 0x15AC670 → **0x19AD270** | 0x71C784（VA 0xB1D384）唯一 imm32 引用；在 `<X>ModuleName` 名字表中（邻 `AirplaneModuleName`） |
| RTTI | — | `.?AVTAttacheAeroportModule@IA@Eugen@@` / `.?AVTAttacheAeroportModuleDescriptor@IA@Eugen@@`；`archive/shelved/reverse_engineering/re_rtti.txt` L8346–8347（VA 0x1EE241C / 0x1EE244C） |
| 反例 | — | EXE 中没有独立的 `AttacheAeroportController\0` 值串——controller 值只有 NDF 里有；`TeamAirportControllerName` / `TModernWarfareTeamAirport*` 是另一组（RTTI L8750–8752） |

这说明：**有**运行期模块类和描述符类，有名字表串、有类工厂；但**没有**函数级语义证明（只反汇编了工厂与注册点）。不能从静态串证明它何时触发、删除后会不会坏。

## 5. 文档 / 社区线索

- **rd_mod `DATA_MODEL.md`** L104：`AttacheAeroport | TAttacheAeroportModuleDescriptor | 279 | 飞机归场`；L244：`固定翼 279 架：264 架 Factory=7（陆基）、15 架 Factory=12（舰载标签）；全部靠 AttacheAeroport 归场，从地图外起飞/返场，不占用地图机场。` 这是目前唯一的行为性文献说明，但它是研究笔记，不是官方字段文档，也未在此档实测。
- **rd_mod `AIR_COMMAND.md`** L15–18：AWACS 版航空指挥插件把 “Factory=7/12/14 + **AttacheAeroport 模块** + 描述符 GUID” 作为机场固定翼的分类签名（265 AIR / 15 NAV / 1 SPECIAL；运行时 +0xF8 枚举不等同 NDF Factory）。→ 社区 mod 用“有没有这个模块”区分固定翼。
- **rd_mod mod 源码**：`XJU9_J20_CHI.unit.wsd` L1524–1530、`XJU9_KJ2000_CHI.unit.wsd` L1474–1480 的 `AttacheAeroport` 与 `#32309` 同形：`TModuleSelector{ControllerName='AttacheAeroportController'; Selection=[inline filter OR(P11=1,2), 无 Descriptor]; Default=新的只带 ControllerName 的 TAttacheAeroportModuleDescriptor}`。说明新建固定翼也照这个 selector 形态带它。
- **旧浅层**：`docs/modules/06-misc.md` L180–196 已写出核心事实（1 实例、#32309、279 = Factory7 264 + Factory12 15、同 Flare 279、T-34 无、E16/E17）；本次全部复算并补上集合等式、EXE/RTTI、来源与实验细则。`docs/UNIT_AUTHORING_GUIDE.md` L253、`docs/NDF_DATA_GRAMMAR.md` L257、`docs/UNIT_SCHEMA.md` L529 同数。
- **旁证深档**：`TModuleSelector.md` L47–53/L61–66（1 个 Attache selector；#34410 3,741 次）；`TModuleSelectorFilter.md` L134；`TFlagsModuleDescriptor.md` L89/L113/L162/L276（2/101=279）；`TFlareModuleDescriptor_MW` 深档（315=279+36）；`TMouvementHandlerAirplaneDescriptor.md` L20（279 同集合）；`TCompanyUnitModuleDescriptor.md` L247/L257/L278（公司 Airplane/IsPlane=279）；`THeliApparenceModuleDescriptor.md` L171（明确说“单实例、只写 ControllerName 不等于无效占位”，并举本类为例）；`TStateEngineModuleDescriptor.md` L86/L301（改飞行类型需要整组模块）。
- **Toolkit 查无**：`WGRD-Mod-Toolkit-src` 全 130 个文件、12 个 `parameters/*.md` 对 AttacheAeroport / Aeroport / airport / Airfield 均 **0 命中**；`units.md`、`movement-sensors.md` 只有 Aircraft/Helicopter 飞行参数与 Flares 两节，没有机场模块/归场条目。
- **web_search 查过**：`TAttacheAeroportModuleDescriptor`、`AttacheAeroportController`、`AttacheAeroport` Wargame、Wargame airport fixed wing rearm、`site:github.com AttacheAeroport` 等无字段级/行为级页面。仅有：
  - 3DM 的 Wargame: AirLand Battle `moddingSuite` 教程（搜索摘要）在 TUniteAuSolDescriptor.Modules 的属性列表中列到 `AttacheAeroport` / `IAStratModule`，无说明；<https://bbs.3dmgame.com/thread-4176597-12-1.html>
  - TK3600 速查表（已抓全文）**无** AttacheAeroport 条目；只可旁证 movement type 6=flying、deck 7=PLA、SupplyDescriptor 22=planes；<https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets>
  - Steam “No Access to Aircraft” / Fandom “Zones”：飞机需在带 **Air corridor** 的部署区购入、从地图外进场；Steam 200 页指南：Airport Panel 显示飞机状态与补给时长。都是**玩法层**，不是模块级说明。
  - 结论：**没有**针对本类的官方/社区字段文档；行为语义只能靠命名 + rd_mod 的两句笔记 + 实验。

## 6. 怎么用 / 怎么改

**读取现成固定翼**：`Unit_A10_Thunderbolt_II #20557` → `Modules[21]`，key `AttacheAeroport` → selector `#32309` → Default `#45206`。另外 3 架（`Unit_F117_Nighthawk #20613`、`Unit_H5_NK #20672`、`Unit_L11D_Sejbr #20701`）只有 26 个模块，`AttacheAeroport` 在 0 基索引 20 —— **按 key 查，不按索引**。

**克隆现有固定翼**：整单位（**连同 Company_\* 公司**）克隆最省事；`AttacheAeroport` 项原样保留即可（仍指共享 `#32309`）。不要为了“调归场”去克隆 `#45206`：没有字段。

**给新固定翼补这个模块**（原版 279/279 的形态）：
1. 在单位 `Modules`（List<Map<TableString,ObjectRef>>）里加 key `AttacheAeroport`。
2. 值是 `TModuleSelector`：`ControllerName='AttacheAeroportController'`、`Selection=[TModuleSelectorFilter #34410]`、`Default→TAttacheAeroportModuleDescriptor #45206`（或克隆件，仍只写同名 `ControllerName`）。
3. 最贴原版：直接引用共享 selector `#32309`；要独立对象则克隆 `#32309` 并让 `Default` 指克隆描述符（AEP-T3）。
4. 用 `/unit` 拼装时也应走 selector 包装，**不要**平铺直挂裸描述符（全库 0 个直挂）。

**只加这个模块不等于造出固定翼**：固定翼还同现 `TMouvementHandlerAirplaneDescriptor`、公司 `Modules['Airplane']`、公司 `Label.IsPlane`、`Flags` 2/101、`FlareModule→#32312`、`StateEngine`（12）等一整组。要造固定翼，从整架固定翼模板克隆（单位 + 公司 + 全部模块），逐项改；不要给 T-34 或直升机只插这一条（AEP-T2）。

**不可调的**：本类没有速度、半径、时长、间隔、容量、概率或开关。要改飞行/挂弹/返航节奏，去查 `TMouvementHandlerAirplaneDescriptor`、公司 `Airplane.EvacuationTime`、`TModuleModernWarfareSupplyDescriptor`/Supply #22、`TStateEngineModuleDescriptor`、武器/弹药等；本类没有对应字段。

## 7. 坑

1. **无参可调**：只写 `ControllerName`；别在本类里找参数。改 `ControllerName` 只可能破坏分派（AEP-T4）。
2. **共享对象别动**：`#32309` 被 279 家共用；`#34410` 被 3,741 个 selector / 21 种 controller 共用。原地改 = 全库范围；先克隆，或只改克隆单位的模块表项。
3. **selector，不是直挂**：279/279 是 `Modules['AttacheAeroport']→#32309→#45206`；直挂 = 0。加模块请照原版 selector 包装。
4. **key 与 controller 名不同**：key=`AttacheAeroport`；selector/descriptor 的 `ControllerName`=`AttacheAeroportController`。别写混。
5. **别用 `UnitMovingType=6` / Factory / Flare 当判据**：6 = 541（含 262 直升机）；Factory7∪12 = 329（含 50 非固定翼）；Flare 315（含 36 舰/驳）。用 `MouvementHandlerAirplane` + 本模块。
6. **别挂给直升机/地面**：262 架直升机全无；T-34 等 2,204 个可玩单位中其余都没有。后果未测（AEP-T2）。
7. **别混淆**：公司 `TAirplaneModuleDescriptor #77121`（`EvacuationTime=8.0`）、队伍 `TModernWarfareTeamAirportModuleDescriptor #114247`（TeamAirportController、Supply→#22）、`TTypeListForPlane` 都不是本类；无 NDF 互引。
8. **槽位不固定**：276 个在索引 21，3 个在 20；按 key。
9. **schema sample 是索引**：`"12747"` 不是值；实际 `strings[12747]='AttacheAeroportController'`。实例没有名字字段，`ndf_explore find` 找不到，只能按 object id `#45206` 或类枚举。
10. **行为未实测**：`rd_mod` 写“靠它归场”，但 NDF 没有触发时机/规则；“删掉会不会无法返场/重挂弹”未证（AEP-T1/T6）。
11. **`Selection=[#34410]` 的 P11=1/2 含义本身未钉死**（TModuleSelector 深档）；本模块两个条件无 Descriptor 都走 Default。不要从本模块反推 P11 语义。
12. **不要默认因果关系**：279 集合与其余五六个集合完全相等只说明同模板成组挂；本模块是那些行为的必需项吗？只有实验能答。

## 8. 实验（全部 `not_run`，子 Agent 不启动游戏）

| id | 优先级 | 做法（只动克隆件） | 判读 |
|---|---|---:|---|
| **AEP-T1-remove-attache-a10**（旧 E16） | P0 | 克隆 `Unit_A10_Thunderbolt_II #20557`（+ `Company_A10_Thunderbolt_II #56837`）；只在克隆单位的 Modules 删掉 `AttacheAeroport` 整项（共享 `#32309/#45206` 不动）；原版对照。带 Air corridor 地图购入、起飞、攻击/巡逻、EVAC/返航，看 Airport Panel、整备/重挂弹与报错 | 不能返场/整备 → 支持必需；仍正常 → 引擎不靠它（或有别的路径） |
| **AEP-T2-add-attache-heli-ground**（旧 E17） | P1 | 克隆 `Unit_AB204B_NL #20301`（直升机）与 `Unit_T34_85M #19914`（坦克）；各自加 `Modules['AttacheAeroport']→#32309`；对照未加。部署/移动/攻击/撤离，看是否出现归场/机场行为或报错 | 预期无效果或报错（还缺整套固定翼模块）；若有部分归场行为则说明 controller 更通用 |
| **AEP-T3-selector-vs-direct-and-empty-selection** | P1 | 克隆 A-10：A 原版；B 直挂新克隆 descriptor（只写 ControllerName）；C 克隆 selector（Selection=[#34410]，Default→新克隆 descriptor）；D 克隆 selector 但 `Selection=[]`。走起飞/返航/整备 | B 能否工作=是否必须 selector；C 应同 A；D 答“空 Selection 是无条件生效还是不加载” |
| **AEP-T4-controllername-rewrite** | P2 | 克隆 `#32309`+`#45206`：A 都保留原串；B 两边都改成 `AttacheAeroportControllerX`；C 只改 selector；D 只改 descriptor。走起飞→返航/整备 | 若 B 失效 → 引擎按 ControllerName 分派；C/D 看匹配要求；若都正常 → 按 Modules key 工作 |
| **AEP-T5-selection-filter-context** | P2 | 克隆 selector + filter/condition：B 专用 filter 只留 P11=1；C 只留 P11=2；A 原 OR 对照。分别进军械库与实战，看归场/整备是否随上下文差异 | 验证本纯 controller 是否也被 P11 门控（以及 P11=1/2 哪个是哪个） |
| **AEP-T6-remove-attache-factory12-f14** | P2 | 克隆 `Unit_F14_Tomcat #20614`（Factory12、27 模块）+ 公司；只删克隆单位 `AttacheAeroport` 整项；与 A-10 的 AEP-T1 对照；带 Air corridor 地图起飞、返航、整备 | F-14 与 A-10 同受影响 → 同一机制；F-14 仍正常 → Factory12 可能有另一路径，需重审 rd_mod 的“全部靠它归场” |

完整 `what`/`result` 文本在 JSON 的 `tests` 数组里；均为 `status="not_run"`。

## 9. 未决问题（摘要，完整 12 条见 JSON）

1. 删掉后是否真无法返场/重挂弹/整备？还是静默无效果？（AEP-T1/T6）
2. 精确触发时机：起飞时/任务结束/点 EVAC/弹尽油尽自动回场？回场做什么？NDF 无字段，EXE 只看到工厂。
3. 给直升机/坦克只加此 key 会怎样？（AEP-T2）
4. 与 TeamAirport `#114247` / Supply `#22` 运行期是否协同？NDF 无直接引用。
5. `Selection=[#34410]` 对本模块是否真有门控；P11=1/2 哪个是军械库/战场仍未证。
6. `ControllerName` 是否引擎唯一识别键；改名/单边改名的后果；key `AttacheAeroport` 与 controller 串如何映射。
7. EXE 的 `AttacheAeroportControllerName` / `AttacheAeroportModuleName` 名字表由谁读写？和运行期 `TAttacheAeroportModule` 的接线未反汇编到函数级。
8. 运行期 descriptor 对象 28 字节、`[esi+0x18]=0`、vtable `0x19BF13C` 的含义；NDF 无对应。
9. 为什么只用一个共享控制器/没有按机种拆分、为什么没有任何参数（比如归场时间）？
10. 279 与 Flare/Flags/Airplane handler/公司 Airplane/IsPlane 完全同集＝成组添加；哪一个是必需因果、彼此有没有条件依赖，未知。
11. 3 架只有 26 个模块（索引 20）少了什么模块，是否影响引擎。
12. 克隆的 descriptor/selector 无 `_ShortDatabaseName`/`ClassNameForDebug` 是否被引擎接受（AEP-T3）。

## 附录 A · 279 架固定翼名单（`ClassNameForDebug #id`，按 Factory 分组）

以下为全库 279 个带 `Modules['AttacheAeroport']` 的 `TUniteAuSolDescriptor`（只读提取自 `data/ndf/everything.ndfbin`，2026-12-21）。完整校验：每行格式 `ClassNameForDebug #id`。

**Factory=7（264）**

`Unit_A10_Thunderbolt_II` #20557、`Unit_A37B_ROK` #20558、`Unit_A4K_Kahu_ANZ` #20559、`Unit_A4K_Skyhawk_ANZ` #20560、`Unit_A4M_Skyhawk_II` #20561、`Unit_A4N_Ayit` #20562、`Unit_A4_Skyhawk_II` #20563、`Unit_A5I_Nanchang_NK` #20564、`Unit_A6_Intruder` #20567、`Unit_A7_Corsair_II` #20568、`Unit_AV8B_Harrier_II` #20569、`Unit_AV8C_Harrier` #20570、`Unit_AV8_Harrier` #20571、`Unit_AV_8B_Harrier_ITA` #20572、`Unit_Alpha_Jet` #20573、`Unit_Avia_28` #20574、`Unit_Avia_S105` #20575、`Unit_BAC_Strikemaster_ANZ` #20576、`Unit_Buccaneer_S_50_SA` #20577、`Unit_CF18` #20578、`Unit_CF18_Hornet` #20580、`Unit_CF_101B_Voodoo` #20581、`Unit_CF_104_DAN` #20582、`Unit_CF_104_NO` #20583、`Unit_CL_13B_Mk_6_Sabre_SA` #20584、`Unit_CM170` #20585、`Unit_Canadair_Freedom_Fighter` #20586、`Unit_Canadair_Starfighter` #20587、`Unit_Canberra_BI_SA` #20588、`Unit_Carver_SA` #20589、`Unit_Cheetah_C_SA` #20590、`Unit_Cheetah_D2_SA` #20591、`Unit_Cheetah_D_SA` #20592、`Unit_Cheetah_E_SA` #20593、`Unit_Crusader` #20594、`Unit_EA6_Prowler` #20595、`Unit_EF111_Raven` #20596、`Unit_EF_101B_Electric_Voodoo` #20597、`Unit_Etendard` #20598、`Unit_Eurofighter_Typhoon_UK` #20599、`Unit_F100D_DAN` #20600、`Unit_F104G_ITA` #20601、`Unit_F104G_NL` #20602、`Unit_F104G_Starfighter` #20603、`Unit_F104J_Ryu_JAP` #20604、`Unit_F104S_ASA1_ITA` #20605、`Unit_F104S_ASA2_ITA` #20606、`Unit_F104S_ITA` #20607、`Unit_F111Cs_ANZ` #20609、`Unit_F111F_Aardvark` #20610、`Unit_F111_Aardvark` #20612、`Unit_F117_Nighthawk` #20613、`Unit_F14_Tomcat_Army` #20615、`Unit_F15A_Baz` #20616、`Unit_F15C_Akef` #20617、`Unit_F15C_Eagle` #20618、`Unit_F15E_Striker_Eagle` #20619、`Unit_F15I_Raam` #20620、`Unit_F15J_JAP` #20621、`Unit_F15_Eagle` #20622、`Unit_F16` #20623、`Unit_F16AM_NO` #20624、`Unit_F16A_Block10_NL` #20625、`Unit_F16A_Block15_OCU_NL` #20626、`Unit_F16A_Block1_NL` #20627、`Unit_F16A_Block5_NL` #20628、`Unit_F16A_Block_15_DAN` #20629、`Unit_F16A_MLU` #20630、`Unit_F16A_MLU_NL` #20631、`Unit_F16A_Netz` #20632、`Unit_F16C_Barak` #20633、`Unit_F16C_Barak_II` #20634、`Unit_F16C_Block_50_52_US` #20635、`Unit_F16C_block_30B_ROK` #20636、`Unit_F16C_block_30_ROK` #20637、`Unit_F16E_Fighting_Falcon` #20638、`Unit_F18C` #20639、`Unit_F1_JAP` #20640、`Unit_F35_Draken` #20641、`Unit_F35_Draken_WDNS` #20642、`Unit_F4Ds_ROK` #20643、`Unit_F4EJ_JAP` #20644、`Unit_F4EJ_Kai_JAP` #20645、`Unit_F4E_Kurnass` #20646、`Unit_F4E_Kurnass_2000` #20647、`Unit_F4E_Phantom_II_ANZ` #20648、`Unit_F4Es_ROK` #20649、`Unit_F4F_Peace_Rhine` #20650、`Unit_F4F_Phantom_II` #20651、`Unit_F4F_RFA` #20652、`Unit_F4J_Phantom_II` #20653、`Unit_F4S_Phantom_II` #20654、`Unit_F4_Wild_Weasel` #20655、`Unit_F5A_PUFF` #20656、`Unit_F5A_ROK` #20657、`Unit_F5_Shenyang_NK` #20658、`Unit_F6B_Shenyang_NK` #20659、`Unit_F7B_Chengdu_NK` #20660、`Unit_F84F_NL` #20661、`Unit_F86F_Kyokko_JAP` #20662、`Unit_F86F_ROK` #20663、`Unit_FA18A_Hornet_ANZ` #20664、`Unit_FA18C_Hornet` #20665、`Unit_FA18_Hornet` #20667、`Unit_G91_R1_GINA_ITA` #20668、`Unit_G91_Y_GINA_ITA` #20669、`Unit_Ghibli_ITA` #20670、`Unit_Grippen` #20671、`Unit_H5_NK` #20672、`Unit_Harrier_GR1` #20673、`Unit_Harrier_GR3` #20674、`Unit_Harrier_GR5` #20675、`Unit_Harrier_GR7_UK` #20676、`Unit_Hawk_51` #20677、`Unit_IL_102_URSS` #20678、`Unit_Impala_Mk_II_SA` #20679、`Unit_J21_Jastreb` #20680、`Unit_J22B_Orao_2` #20681、`Unit_J22_Orao` #20682、`Unit_J2B_NK` #20683、`Unit_J2_Jianjiji_CHI` #20684、`Unit_J35F` #20685、`Unit_J35FS` #20686、`Unit_J35S` #20687、`Unit_J711A_CHI` #20688、`Unit_J711_CHI` #20689、`Unit_J7C_CHI` #20690、`Unit_J7H_CHI` #20691、`Unit_JH7A_Xian_CHI` #20692、`Unit_JH7_CHI` #20693、`Unit_Jaguar_A` #20695、`Unit_Jaguar_GR1` #20696、`Unit_Jaguar_GR1A` #20697、`Unit_KF5E_Jegongho_ROK` #20698、`Unit_Kfir_C2` #20699、`Unit_Kfir_C7` #20700、`Unit_L11D_Sejbr` #20701、`Unit_L12` #20702、`Unit_L15M` #20703、`Unit_L17K` #20704、`Unit_L18` #20705、`Unit_L19` #20706、`Unit_L29RS_Delfin` #20707、`Unit_L29_Delfin` #20708、`Unit_L39ZA_Albatros_TCH` #20709、`Unit_L39_Albatros` #20710、`Unit_Lansen` #20711、`Unit_Lavi` #20712、`Unit_Lim6_POL` #20713、`Unit_MB339CB_ANZ` #20714、`Unit_MB_339_ITA` #20715、`Unit_MiG21PFM_NK` #20716、`Unit_MiG21S_POL` #20717、`Unit_MiG21bis_NK` #20718、`Unit_MiG23ML_NK` #20719、`Unit_MiG29_NK` #20720、`Unit_Mig17F_Fresco` #20721、`Unit_Mig17PF_Fresco` #20722、`Unit_Mig19_Farmer` #20723、`Unit_Mig21Bis_Fin` #20724、`Unit_Mig21Bis_Fishbed` #20725、`Unit_Mig21Bis_POL` #20726、`Unit_Mig21Bis_RDA` #20727、`Unit_Mig21F_13` #20728、`Unit_Mig21MF_RDA` #20729、`Unit_Mig21M_RDA` #20730、`Unit_Mig21SM_Fishbed` #20731、`Unit_Mig21S_Fishbed` #20732、`Unit_Mig23BN_CZ` #20733、`Unit_Mig23BN_Flogger` #20734、`Unit_Mig23BN_RDA` #20735、`Unit_Mig23MF_RDA` #20736、`Unit_Mig23M_Flogger` #20737、`Unit_Mig23M_RDA` #20738、`Unit_Mig23P_Flogger` #20739、`Unit_Mig25P` #20740、`Unit_Mig25PD` #20741、`Unit_Mig25RB_RDA` #20742、`Unit_Mig25_Foxbat` #20743、`Unit_Mig27` #20744、`Unit_Mig27K` #20745、`Unit_Mig27M` #20746、`Unit_Mig29S_Fulcrum` #20748、`Unit_Mig29_913S` #20749、`Unit_Mig29_CZ` #20750、`Unit_Mig29_Fulcrum` #20751、`Unit_Mig29_POL` #20752、`Unit_Mig29_RDA` #20753、`Unit_Mig31M_Foxhound` #20754、`Unit_Mig31_Foxhound` #20755、`Unit_Mirage_2000` #20756、`Unit_Mirage_5` #20757、`Unit_Mirage_F1` #20758、`Unit_Mirage_F1AZ_SA` #20759、`Unit_Mirage_F1CT` #20760、`Unit_Mirage_F1CZ_SA` #20761、`Unit_Mirage_F1_200` #20762、`Unit_Mirage_III` #20763、`Unit_Mirage_IIICJ` #20764、`Unit_Mirage_IIIE2Z_SA` #113417、`Unit_Mirage_IIIEZ_SA` #20765、`Unit_Mirage_IIIOA_ANZ` #20766、`Unit_Mirage_IIIOF_ANZ` #20767、`Unit_Mirage_III_CZ_SA` #20768、`Unit_N62M_SuperGaleb` #20769、`Unit_N62_SuperGaleb` #20770、`Unit_NF5A_NL` #20771、`Unit_NF5B_NL` #20772、`Unit_NJ22_Orao` #20773、`Unit_Nesher_A` #20774、`Unit_Northrop_Freedom_Fighter` #20775、`Unit_Q5IA_Nanchang_CHI` #20776、`Unit_Q5I_Nanchang_CHI` #20777、`Unit_Q5_Nanchang_CHI` #20779、`Unit_ROK_KF16` #20780、`Unit_Rafale_FR` #20781、`Unit_Saab_105` #20782、`Unit_Saab_Draken` #20783、`Unit_Saab_Draken_J35F` #20784、`Unit_Saab_Draken_J35J` #20785、`Unit_Saab_Viggen` #20786、`Unit_Saab_Viggen_AJS37_SWE` #20787、`Unit_Saab_Viggen_JA37` #20788、`Unit_Sea_Harrier` #20789、`Unit_Sea_Harrier_FA2` #20790、`Unit_Shenyang_J8C_CHI` #20791、`Unit_Shenyang_J8IIB_CHI` #20792、`Unit_Su22M3_POL` #20793、`Unit_Su22M4P_Fitter` #20794、`Unit_Su22M4_CZ` #20795、`Unit_Su22M4_RDA` #20796、`Unit_Su22M_Fitter` #20797、`Unit_Su22_Fitter` #20798、`Unit_Su24MP_Fencer` #20799、`Unit_Su24_Fencer` #20800、`Unit_Su25Ks_NK` #20801、`Unit_Su25T_Frogfoot` #20802、`Unit_Su25_CZ` #20803、`Unit_Su25_Frogfoot` #20804、`Unit_Su27M_Flanker` #20806、`Unit_Su27SK_CHI` #20807、`Unit_Su27_Flanker` #20808、`Unit_Su30_URSS` #20809、`Unit_Su7BMK_NK` #20810、`Unit_Su7B_CZ` #20811、`Unit_Su7_B` #20812、`Unit_Su7_BKL` #20813、`Unit_Su7_Fitter_A` #20814、`Unit_Super_Etendard` #20815、`Unit_Tornado_A200_ITA` #20817、`Unit_Tornado_ADV` #20818、`Unit_Tornado_ADV_F3` #20819、`Unit_Tornado_ADV_ITA` #20820、`Unit_Tornado_ECR_ITA` #20821、`Unit_Tornado_IDS` #20823、`Unit_Vampire_FB_52_SA` #20824、`Unit_Yak38M` #20825、`Unit_Yak38_Forger` #20826、`Unit_Yak_141_URSS` #20827、`Unit_dan_Canadair_Starfighter` #20828、`Unit_dan_F16` #20829、`Unit_nor_F16` #20830、`Unit_rfa_Tornado_ECR` #20832、`Unit_rfa_Tornado_IDS` #20833

**Factory=12（15）**

`Unit_A5_Nanchang_NK` #20565、`Unit_A6F_Intruder` #20566、`Unit_CF18_ASW` #20579、`Unit_F104_Starfighter` #20608、`Unit_F111G_ANZ` #20611、`Unit_F14_Tomcat` #20614、`Unit_FA18E_Super_Hornet_US` #20666、`Unit_JH7_Xian_CHI` #20694、`Unit_Mig29K_Fulcrum` #20747、`Unit_Q5_Marine_CHI` #20778、`Unit_Su27K_Flanker` #20805、`Unit_Super_Etendard_SEM` #20816、`Unit_Tornado_GR1B` #20822、`Unit_nor_F16_Block15` #20831、`Unit_rfa_Tornado_Marine` #20834

合计 **279** 架（Factory7 264 + Factory12 15）。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- 社区检索：https://steamcommunity.com/app/251060/discussions/0/1291817837630000324 （Steam ‘No Access to Aircraft’：需占领带 Air corridor 的区域才能购买飞机）与 https://wargame.fandom.com/wiki/Zones （Fandom Zones：Air Corridors 为飞机进场通道；web_fetch 超时，仅搜索摘要）
- 社区检索：https://steamcommunity.com/sharedfiles/filedetails/?id=247884292 （Steam 200-Page Guide to Wargame: Red Dragon；搜索摘要提到飞机在 Airport Panel 显示状态/补给时长）
