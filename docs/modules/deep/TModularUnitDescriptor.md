# TModularUnitDescriptor — 队伍/联盟/战略层级的“模块化单位”宿主

> **状态**：`needs_test` · **置信度**：`推测`（结构、计数、引用 = 确定；运行期语义 = 推测）
> **档案**：[TModularUnitDescriptor.json](../../../data/modules/deep/TModularUnitDescriptor.json) · 2026-12-22 · `deep-modularunit`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；另对 `data/orig/WarGame3.exe.orig`（30,103,040 B）做了只读字节串扫描。**本轮不启动游戏，`tests` 全部 `not_run`。**

## 0. 一句话

全库只有 **4 个**“轻量模块化单位”描述符：`_ShortDatabaseName` + 16 B `DescriptorId` + `Modules` 槽表 + `WorldIndex`，**没有任何单位玩法/外观字段**。它们分别是经典 Wargame 的 **队伍** `#114244`、**联盟** `#114245`，ModernWarfare（Army General / 战略）的 **战略队伍** `#114262`、**战略联盟** `#114263`，被两个 top-level 常量单例各引用 1 次。**不是模型骨架、挂载点或附件，也不是 T-34 那类可部署单位的模块。**

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **4**：`#114244`、`#114245`、`#114262`、`#114263`（class_id 278） |
| 类计数排名 | 176 / 375 |
| 声明属性 | **4**：`DescriptorId`(1591)、`Modules`(1592)、`WorldIndex`(1593)、`_ShortDatabaseName`(1594) |
| 填充 | 4×4 = 16/16（100%）；未知 prop 0 |
| top-level | 4/4；14 个模块对象均 top=False |
| Modules | 15 条边 → 14 个模块对象 → 13 个模块类 → 12 个 ControllerName |
| 共享 | 模块 `#114254` 供 2 个宿主共用；`TSoundManager #18436` 与 TWorldInterface 共用 |
| 入边 | **4** 条，全部来自 `TUniteDescriptorConstantes #114243`（2）与 `TModernWarfareUniteDescriptorConstantes #114259`（2） |
| 从 4 目标出发的闭包 | 42 个对象 / 20 个类 |
| T-34-85M `#19914` 可达 | **0** |

## 1. 它做什么 / 它在哪

`TModularUnitDescriptor` 是引擎“模块化单位（modular unit）”的轻量描述符：它不描述一辆车或一支部队，只打包 16 B 身份、一张“槽名 → 模块对象”的模块表和一个世界层号。运行期由模块化单位工厂按这张表把模块实例拼成 `TModularUnitInstance`：EXE 的只读字符串里有 `ModularUnitFactory.cpp`、`_modular_unit.GetFromDescriptorId`、`TModularUnitInstance.GetDescriptor/GetModuleCreationInfo`、`TModularUnitIdAllocatorBankDescriptor` 等名字（§5），说明它是**运行期实体模板**，不是给单位引用的子模块。

4 个实例只出现在两个全局常量单例里，各 1 条入边：

- `TUniteDescriptorConstantes #114243.TeamUnitDescriptor` → `#114244`
- `TUniteDescriptorConstantes #114243.AllianceUnitDescriptor` → `#114245`
- `TModernWarfareUniteDescriptorConstantes #114259.ModernWarfareStrategicTeamDescriptor` → `#114262`
- `TModernWarfareUniteDescriptorConstantes #114259.ModernWarfareStrategicAllianceDescriptor` → `#114263`

每个对象的 `Modules` 都是**直挂**（没有 `TModuleSelector` / `Selection` / `Default`）：每个元素是单键 map（槽名 TableString → 模块对象引用）。15 条边落在 14 个模块对象、13 个模块类、12 个不同 `ControllerName` 上。由模块类/控制器/RTTI 命名可以强推断：这是经典 Wargame 与 Army General（ModernWarfare）的 **Team / Alliance / Strategic Team / Strategic Alliance 会话层管理器**的宿主，负责队伍机场补给、队伍货币库、牌组、生产、科技、事件提示音、队伍描述、联盟互链、战略行动、邀请模式、联盟描述等；**不是任何可部署单位**。

```text
TUniteDescriptorConstantes #114243 (top-level, 0 NDF 入边)
├─ TeamUnitDescriptor ─→ TModularUnitDescriptor #114244  WargameTeamUnitDescriptor  WorldIndex=2
│    Modules[8]（全部直挂）
│    [0] TeamAirportModule → TModernWarfareTeamAirportModuleDescriptor #114247 → SupplyDescriptor → TModernWarfareSupplyDescriptor #22
│    [1] TeamCurrencyManagerModule → TTeamCurrencyManagerModuleDescriptor #114248 → PiggyBanks → TPiggyBankDescriptor #114258（0 props）
│    [2] TeamDeckModule → TTeamDeckModuleDescriptor #114249
│    [3] TeamProductionModule → TWargameTeamProductionModuleDescriptor #114250
│    [4] ModernWarfareTechnologieManager → TModernWarfareTechnologieManagerDescriptor #114251
│    [5] EventInfoManager → TWargameEventInfoManagerDescriptor #114252 → HudSoundManager → TSoundManager #18436
│    [6] TeamDescription → TWargameTacticalBattleTeamDescriptionModuleDescriptor #114253
│    [7] LinkAlliance → TLinkAllianceModuleDescriptor #114254  ★共享
├─ AllianceUnitDescriptor ─→ TModularUnitDescriptor #114245  WargameAllianceUnitDescriptor  WorldIndex=3
│    [0] AllianceDescription → TAllianceDescriptionModuleDescriptor #114255
└─ GroupUnitDescriptor ─→ TUniteDescriptor #114246  WargameModularUnitGroupDescriptor  WorldIndex=1  （不是本类，对照）

TModernWarfareUniteDescriptorConstantes #114259 (top-level, 0 NDF 入边)
├─ UnitGhostDescriptor → TUniteDescriptor #114236；BatimentGhostDescriptor → #114233；
│  FakeTargetInGeoDBDescriptor → #114260；ModernWarfareVictoryPointDescriptor → #114261 （非本类，略）
├─ ModernWarfareStrategicTeamDescriptor ─→ TModularUnitDescriptor #114262  WargameStrategicTeamUnitDescriptor  WorldIndex=4
│    [0] TeamStrategicActionModule → TTeamStrategicActionModuleDescriptor #114270
│    [1] TeamCurrencyManagerModule → TTeamCurrencyManagerModuleDescriptor #114271
│         → PiggyBanks[0] TPiggyBankDescriptor #114275 (CurrencyType=1)
│         → PiggyBanks[1] TPiggyBankDescriptor #114276 (CurrencyType=2)
│    [2] TeamDescription → TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor #114272
│    [3] ModernWarfareStrategicTeamInviteMode → TModernWarfareStrategicTeamInviteModeModuleDescriptor #114273
│    [4] LinkAlliance → TLinkAllianceModuleDescriptor #114254  ★与 #114244 共享
└─ ModernWarfareStrategicAllianceDescriptor ─→ TModularUnitDescriptor #114263  WargameStrategicAllianceUnitDescriptor  WorldIndex=3
     [0] StrategicAllianceDescription → TStrategicAllianceDescriptionModuleDescriptor #114274
```

补充：`TSoundManager #18436` 还有第二条入边 `TWorldInterface #115030.HudSoundManager`（top-level）；#18436 的 `SoundDescriptors` 9 项 → 9 个 `THudSoundDescriptor` → 5 个 `TSoundDescriptor` → 5 个 `TSoundStream`（全局 HUD 警报，见 [THudSoundDescriptor.md](THudSoundDescriptor.md)）。

## 2. 四个实例全表

| #id | `_ShortDatabaseName` | `DescriptorId`（16 B） | 4×LE u32 | WorldIndex | Modules | 上游常量字段 |
|---:|---|---|---|---:|---:|---|
| 114244 | `WargameTeamUnitDescriptor` | `00000000000000000000000032000000` | (0,0,0,50) | 2 | 8 | `#114243.TeamUnitDescriptor` |
| 114245 | `WargameAllianceUnitDescriptor` | `00000000000000000000000034000000` | (0,0,0,52) | 3 | 1 | `#114243.AllianceUnitDescriptor` |
| 114262 | `WargameStrategicTeamUnitDescriptor` | `00000000000000000000000033000000` | (0,0,0,51) | 4 | 5 | `#114259.ModernWarfareStrategicTeamDescriptor` |
| 114263 | `WargameStrategicAllianceUnitDescriptor` | `01234000000000000000000034000000` | **(4203265,0,0,52)** | 3 | 1 | `#114259.ModernWarfareStrategicAllianceDescriptor` |

- 4 个都在 `#114233–#114276` 这一整块 ghost/常量/模块化单位/队伍模块里；id 区间 `[114244,114263]`，不连续（中间夹着其它对象）。
- 属性序列化顺序 4 个完全一致：`DescriptorId, Modules, WorldIndex, _ShortDatabaseName`。没有 `ClassNameForDebug`。
- 16 B DescriptorId 全库唯一：全库 6,958 个带 `DescriptorId` 的对象 → 6,958 个不同值，0 重复。注意 `#114263` 的首 u32 非 0，**不要套 TUniteDescriptor 的“第 3 u32 是 kind”规则**。

### 2.1 15 条模块槽明细

| 宿主 | 槽（map 键） | 模块对象 | 模块类 | ControllerName | 专有参数 / 备注 |
|---:|---|---:|---|---|---|
| 114244 | TeamAirportModule | 114247 | `TModernWarfareTeamAirportModuleDescriptor` | `TeamAirportController` | `SupplyDescriptor → TModernWarfareSupplyDescriptor #22` |
| 114244 | TeamCurrencyManagerModule | 114248 | `TTeamCurrencyManagerModuleDescriptor` | `TeamCurrencyManagerController` | `PiggyBanks=[#114258]`（#114258 未写 CurrencyType） |
| 114244 | TeamDeckModule | 114249 | `TTeamDeckModuleDescriptor` | `TeamDeckController` | — |
| 114244 | TeamProductionModule | 114250 | `TWargameTeamProductionModuleDescriptor` | `TeamProductionController` | — |
| 114244 | ModernWarfareTechnologieManager | 114251 | `TModernWarfareTechnologieManagerDescriptor` | `ModernWarfareTechnologieManagerController` | — |
| 114244 | EventInfoManager | 114252 | `TWargameEventInfoManagerDescriptor` | `EventInfoManagerController` | `HudSoundManager → TSoundManager #18436`；`SoundAcknowUnitPriority=1`；`SoundAcknowUnitDuration=5` |
| 114244 | TeamDescription | 114253 | `TWargameTacticalBattleTeamDescriptionModuleDescriptor` | `TeamDescriptionController` | — |
| 114244 | LinkAlliance | 114254 | `TLinkAllianceModuleDescriptor` | `LinkAllianceController` | **共享**（也被 #114262 使用） |
| 114245 | AllianceDescription | 114255 | `TAllianceDescriptionModuleDescriptor` | `AllianceDescriptionController` | — |
| 114262 | TeamStrategicActionModule | 114270 | `TTeamStrategicActionModuleDescriptor` | `TeamStrategicActionController` | — |
| 114262 | TeamCurrencyManagerModule | 114271 | `TTeamCurrencyManagerModuleDescriptor` | `StrategicTeamCurrencyManagerController` | `PiggyBanks=[#114275(CurrencyType=1), #114276(CurrencyType=2)]` |
| 114262 | TeamDescription | 114272 | `TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor` | `TeamDescriptionController` | — |
| 114262 | ModernWarfareStrategicTeamInviteMode | 114273 | `TModernWarfareStrategicTeamInviteModeModuleDescriptor` | `ModernWarfareStrategicTeamInviteModeController` | — |
| 114262 | LinkAlliance | 114254 | `TLinkAllianceModuleDescriptor` | `LinkAllianceController` | **与 #114244 共用同一对象** |
| 114263 | StrategicAllianceDescription | 114274 | `TStrategicAllianceDescriptionModuleDescriptor` | `AllianceDescriptionController` | — |

13 个模块类实例数 = 本链用量（`TTeamCurrencyManagerModuleDescriptor` 有 2 个实例 #114248/#114271，其余 12 个类各 1 个）；没有额外的未用实例。`TPiggyBankDescriptor` 全库 3 个：#114258（0 属性）、#114275（CurrencyType=1）、#114276（CurrencyType=2）。

## 3. 四个声明属性（全部）

| 属性（prop id） | 类型 | 填充 | 值分布（全库） | 一句话 |
|---|---|---:|---|---|
| `_ShortDatabaseName`（1594） | TableString | 4/4 | 4 个各 1 次：`WargameTeamUnitDescriptor` / `WargameAllianceUnitDescriptor` / `WargameStrategicTeamUnitDescriptor` / `WargameStrategicAllianceUnitDescriptor` | 内部短数据库名/导出调试名；不是显示名 |
| `DescriptorId`（1591） | 16 B（schema 标 DescriptorId(u64)，误标） | 4/4 | 4 条 16 B 唯一；全库 6,958 个 DescriptorId 也全唯一 | 引擎内部唯一键（4×LE u32） |
| `Modules`（1592） | List（T_LIST of 单键 T_MAP） | 4/4；长度 8/1/5/1 | 15 条边→14 模块对象→13 类→12 controller | 命名的模块槽表，全直挂 |
| `WorldIndex`（1593） | UInt32 | 4/4 | 2×1、3×2、4×1 | 世界/层号；同一值可重复 |

### 3.1 `_ShortDatabaseName`

- 4 个值（字符串表 id）：`WargameTeamUnitDescriptor`（29582，#114244）；`WargameAllianceUnitDescriptor`（29584，#114245）；`WargameStrategicTeamUnitDescriptor`（29611，#114262）；`WargameStrategicAllianceUnitDescriptor`（29613，#114263）。
- 不是本地化 token，也没有 `ClassNameForDebug`；**不要自动加 `Descriptor_` 前缀**（这与 TUniteDescriptor._ShortDatabaseName 的 `Descriptor_Company_*` 惯例不同）。
- 克隆时要改唯一的新名、保持同类风格；NDF 内入边按对象 id（改名字不会断链），但引擎/生成器是否按名查找未知（MOD-T1 之外没测）。

### 3.2 `DescriptorId`

- 物理 16 B，`ndf.Value.type = 0x1a (26)`，不是 u64；schema_reference 的 `DescriptorId(u64)` 只是类型标签误标。
- 4 个值（hex 与 u32）见 §2 表。全库 6,958 个带 DescriptorId 的对象 → 6,958 个不同值。
- 克隆必须新 16 B 唯一值。不要套 TUniteDescriptor 的 4×u32 类别码结构（本类 3 个第 3 u32=0，`#114263` 第 1 u32=4203265、第 4 个 u32=52）。
- 运行期 `_modular_unit.GetFromDescriptorId` 到底吃对象 #id 还是 16 B 值未测（MOD-T4）。

### 3.3 `Modules`

- schema 标 `List`；物理是 `T_LIST (17)`，每个元素是**恰含 1 对的 `T_MAP (34)`**（TableString 键 → ObjectReference 值）。文档口径把它和单位 `Modules` 一起叫 MapList；**不是** `T_MAPLIST (18)`、不是裸 ObjectReference、也不是 `TModuleSelector`。
- 长度：#114244=8、#114245=1、#114262=5、#114263=1；合计 15 条边 → **14 个不同模块对象**（`#114254` 2 条）→ 13 个模块类 → 12 个 ControllerName。
- 槽名是 map 键（如 `TeamAirportModule`、`TeamDescription`），**不等于** ControllerName；同一个槽名在两个宿主可落不同类/控制器：
  - `TeamCurrencyManagerModule`：#114248（`TeamCurrencyManagerController`，1 个无 CurrencyType 的 piggy bank）↔ #114271（`StrategicTeamCurrencyManagerController`，CurrencyType=1/2 两个 piggy bank）。
  - `TeamDescription`：#114253（`TWargameTacticalBattleTeamDescriptionModuleDescriptor`）↔ #114272（`TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor`）；两者 ControllerName 都是 `TeamDescriptionController`。
- 新增/删除槽要有引擎认识的模块类与 ControllerName；槽名是否参与分派未知（MOD-T3）。保持单键 map 形状；改动共享模块前先 clone（见 §4.2）。

### 3.4 `WorldIndex`

全库只有两类对象写这个字段：

| 值 | 哪个类 / 对象 | 推断含义 |
|---:|---|---|
| 1 | `TUniteDescriptor #114246` `WargameModularUnitGroupDescriptor` | Group 层（TUnite 对照） |
| 2 | `TModularUnitDescriptor #114244` | Wargame Team |
| 3 | `TModularUnitDescriptor #114245`、`#114263` | Wargame Alliance / 战略 Alliance（同层） |
| 4 | `TModularUnitDescriptor #114262` | 战略 Team |
| 7 | 10 个 `TUniteDescriptor` 火焰实体 | 火世界（TUnite 对照） |
| 8 | 15 个 `TUniteDescriptor` 烟幕实体 | 烟世界（TUnite 对照） |
| 9 | `TUniteDescriptor #114261` `VictoryPoint` | 胜利点世界（TUnite 对照） |

- 本类分布：`2 → #114244`；`3 → #114245、#114263`；`4 → #114262`。全库合计 `{1:1, 2:1, 3:2, 4:1, 7:10, 8:15, 9:1}`。
- **这不是唯一键、也不是菜单序号**；同值可以重复。别把 TUniteDescriptor 的 1/7/8/9 套到本类。
- 把 2/3/4 读成 Team/Alliance/Strategic Team 层是分布 + 同表 + 命名的强推断；合法值与改值后果未测（MOD-T1）。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（全库只有 4 条）

| 来源对象 | 来源类 | 字段 | → 目标 |
|---|---|---|---|
| #114243 | `TUniteDescriptorConstantes` | `TeamUnitDescriptor` | #114244 |
| #114243 | `TUniteDescriptorConstantes` | `AllianceUnitDescriptor` | #114245 |
| #114259 | `TModernWarfareUniteDescriptorConstantes` | `ModernWarfareStrategicTeamDescriptor` | #114262 |
| #114259 | `TModernWarfareUniteDescriptorConstantes` | `ModernWarfareStrategicAllianceDescriptor` | #114263 |

- `#114243` 是 `TUniteDescriptorConstantes` 唯一实例，3 字段全填：`TeamUnitDescriptor→#114244`、`AllianceUnitDescriptor→#114245`、`GroupUnitDescriptor→TUniteDescriptor #114246`（WorldIndex=1）。
- `#114259` 是 `TModernWarfareUniteDescriptorConstantes` 唯一实例，6 字段全填：`UnitGhostDescriptor→#114236`、`BatimentGhostDescriptor→#114233`、`FakeTargetInGeoDBDescriptor→#114260`、`ModernWarfareVictoryPointDescriptor→#114261`、`ModernWarfareStrategicTeamDescriptor→#114262`、`ModernWarfareStrategicAllianceDescriptor→#114263`。
- 这两个常量本身 **0 条 NDF 入边、top-level**；按同族档案（TStateEngineModuleDescriptor、TCapturableModuleDescriptor）的结论，引擎按类/常量单例读取，**0 入边不等于可删**。递归扫描全库所有 `T_LIST/T_MAP/T_MAPLIST` 后没有其它入边。

### 4.2 出边、共享

- 直接出边 15 条，全部是 `Modules` 槽 → 模块对象；此外没有 ObjectReference。
- 二级/三级引用：#114247→#22；#114248→#114258；#114252→#18436→9×THudSoundDescriptor→5×TSoundDescriptor→5×TSoundStream；#114271→#114275/#114276。
- **共享 1**：`#114254`（`TLinkAllianceModuleDescriptor`，`LinkAllianceController`）同时被 `#114244.Modules[7]` 与 `#114262.Modules[4]` 引用（2 条入边，全库唯一多入边模块）。
- **共享 2**：`TSoundManager #18436` 同时被 `#114252.HudSoundManager` 与 `TWorldInterface #115030.HudSoundManager` 引用（2 条入边）；#18436 的 9 个 HUD 声音描述符/5 个 SD/5 个 stream 是全局的。别把它当 #114252 私有。
- `TModernWarfareSupplyDescriptor #22` 全库仅 1 条入边（来自 #114247），top-level；3 个 piggy bank 也各只有 1 条入边。改它们的影响范围仅在这条链上。
- 从 4 个目标出发的 BFS：**42 个对象 / 20 个类**（含 9 THudSoundDescriptor、5 TSoundDescriptor、5 TSoundStream、3 TPiggyBankDescriptor，以及 13 个模块类）；不触及 TUniteAuSolDescriptor/TUniteDescriptor 的普通单位网络。

### 4.3 T-34 可达性

**不可达（0 条路径）**。T-34-85M `#19914` 的引用树里没有 TModularUnitDescriptor 或任一常量单例；没有任何从可部署单位/公司指向本类的边。改这里不会让 T-34 或军械库发生变化。

## 5. EXE / RTTI 静态证据（只读，未执行）

`data/orig/WarGame3.exe.orig`（30,103,040 B）字节串扫描：

- offset **22634692**：Lua 命名空间清单含 `_modular_unit`。
- offset **22677760–22677858**：`_modular_unit.GetFromDescriptorId`、`_modular_unit.TModularUnitInstance`、`_modular_unit.TModularUnitDescriptor`。
- offset **26902320** 附近：`TModularUnitInstance`、`TModularUnitDescriptor`、`GetDescriptor`、`IsInWorld`；**26902848** 附近：`ResetModularUnitIdCheck`、`CreateModularUnitFromSave`、`GetFromDescriptorId`（`TModularUnitInstance.GetModuleCreationInfo` 亦出现在方法名列表）。
- offset **22721012**：`TModularUnitDescriptor`，随后是 `DeprecatedUnit`、`ClassNameForDebug`、法文错误串、源码路径 `C:\Repos1\wargame3\Slayer\Code\Eugen\CPP\EugIA_Common\ModularUnitFactory.cpp`；**22721428**：`TModularUnitIdAllocatorBankDescriptor`（其字段名 `GrowSize`、`AllocatorCount`）。
- **12/12 个 ControllerName 都在 EXE 命中**：`TeamAirportController`、`TeamCurrencyManagerController`、`TeamDeckController`、`TeamProductionController`、`ModernWarfareTechnologieManagerController`、`EventInfoManagerController`、`TeamDescriptionController`、`LinkAllianceController`、`AllianceDescriptionController`、`TeamStrategicActionController`、`StrategicTeamCurrencyManagerController`、`ModernWarfareStrategicTeamInviteModeController`（`AllianceDescriptionController` 被 #114255 与 #114274 共用）。这只能证明名字存在/实现注册，不能证明任意新 controller 都会被接受。

RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：

| 行 | 类 |
|---:|---|
| L6238 | `TModularUnitDynamicParameters@IA@Eugen` |
| L6248 | `TModularUnitDescriptor@IA@Eugen` |
| L6396 | `TModularUnitInstance@IA@Eugen` |
| L7234 | `TModularUnitIdAllocatorBankDescriptor@IA@Eugen` |
| L7261 | `TModularUnitIdGraph@IA@Eugen` |
| L7364 | `TKillableList<TModularUnitInstance>@Eugen` |

**未知的 EXE 细节**：类反射块在 `TModularUnitDescriptor` 后紧跟 `DeprecatedUnit`、`ClassNameForDebug` 两个名字，但 NDF 的类声明（4 属性）与 4 个对象都没有它们，schema 也没有 `DeprecatedUnit`。它们可能是 C++ 侧遗留/隐藏字段；不要据此给对象补字段。

社区资料检索：`archive/research/WGRD-Mod-Toolkit-src` 的 12 篇 `parameters/*.md`、`rd_mod-src` 的 docs/tools 全仓 grep `ModularUnit` / `TeamCurrency` / `TeamDeck` / `StrategicTeam` / `AllianceDescription` 等 **0 命中**；公开 web 搜索也没有 RD 的 TModularUnitDescriptor 权威页（唯一相关 3DM 帖只说 moddingSuite 第 119 项 tmodularunitdescriptor 能看装备数据，疑为另一作/索引不对应，未当语义证据）。旧浅层 `docs/modules/00-overview.md`、`03-visual.md`、`05-identity-logic.md` grep Modular 也 0 命中。

## 6. 怎么用 / 怎么改

1. **入口在常量单例**：`TUniteDescriptorConstantes #114243` → Team/Alliance；`TModernWarfareUniteDescriptorConstantes #114259` → 战略 Team/Alliance。不要把这 4 个描述符挂进 TUniteAuSolDescriptor/TUniteDescriptor 的 `Modules`；也不要动 #114259 里 ghost/FakeTarget/VictoryPoint 的项。
2. **改队伍级功能** = 常量字段 → TModularUnitDescriptor → `Modules['槽名']` → 模块对象改标量/引用。例：经典队伍机场补给（#114244.Modules['TeamAirportModule']→#114247.SupplyDescriptor→#22）；事件提示音（#114244.Modules['EventInfoManager']→#114252.HudSoundManager→#18436）；战略队货币（#114262.Modules['TeamCurrencyManagerModule']→#114271→#114275/#114276）。
3. **共享对象先克隆**：#114254（LinkAlliance）同时给 #114244/#114262；#18436（TSoundManager）同时给 #114252.HudSoundManager 与 TWorldInterface #115030.HudSoundManager。只让一边变就 clone 模块对象并只改一边引用；别直接改共享对象。#22 与 3 个 piggy bank 目前只有这一条链的入边，改动范围相对局部。
4. **给现有宿主加模块**：追加 `{"槽名" -> 模块对象引用}` 单键 map；必须是引擎认识的模块类 + 匹配的 ControllerName。槽名是否参与分派未知（MOD-T3），别把槽名当 ControllerName 用。
5. **新建第 5 个队伍/联盟描述符**：克隆整条链（descriptor + 模块，必要时 piggy bank 等），换新的 16 B DescriptorId、唯一 `_ShortDatabaseName`，WorldIndex 按同类层号；再改某个常量字段指向它，或试 `_modular_unit.GetFromDescriptorId`。两个常量单例没有为第 5 个模板留空槽，**只加一个 top-level 对象多半不会被实例化**（MOD-T4）。
6. **改完核对**：4 个属性仍齐全；Modules 每项保持单键 map 形状（T_LIST of T_MAP）；本类没有 ClassNameForDebug；4 个描述符是 top-level（TOPO），模块对象不是（本轮不写 NDF）；先在一次性副本验证，别动原版。

## 7. 坑（速查）

1. **不是模型骨架/挂载点/附件**：4 个属性里没有外观/位置/武器/装甲/骨架字段，也没有 TModuleSelector；不要挂进普通单位，别去外观/模型类里找它。
2. **没有 ClassNameForDebug**；`_ShortDatabaseName` 也不是 `Descriptor_` 前缀，而叫 `WargameTeamUnitDescriptor` 这类名字。不要照 TUniteDescriptor 的惯例自动加 `Descriptor_` 或补 `ClassNameForDebug`。
3. **DescriptorId 是 16 B（4×LE u32），不是 u64**；全库 6,958 条 0 重复。克隆要新 16 B；别套第 3 u32=kind 的规则（本类 3 条第 3 u32=0，#114263 第 1 u32=4203265）。
4. **4 条入边全来自两个 0 入边常量单例**；常量 top-level、无入边不是孤儿（引擎按常量单例读）。不要因为“没有入边”删 #114243/#114259，也别动 #114243.GroupUnitDescriptor 或 #114259 的 ghost/VictoryPoint 项。
5. **共享 #114254**：同时挂在 #114244.Modules[7] 与 #114262.Modules[4]；改前 clone，否则经典队伍与战略队伍一起变。
6. **共享 #18436**：`#114252.HudSoundManager` 与 `TWorldInterface #115030.HudSoundManager` 是同一对象；改 #18436 或它的 9 个 HUD 音 = 全局变。
7. **同槽名不等于同模块**：TeamCurrencyManagerModule (#114248 ↔ #114271，controller 不同、piggy bank 1↔2)；TeamDescription (#114253 ↔ #114272，类不同但 controller 同)。按宿主判，不要按槽名判。
8. **Modules 物理是 T_LIST of 单键 T_MAP**（不是 T_MAPLIST、不是裸引用、不是 selector）；槽名是 TableString 键、不等于 ControllerName；改列表保持单键 map 形状与顺序。
9. **12 个 ControllerName 在 EXE 命中 ≠ 任意新名字能用**；模块类与 controller 要匹配；槽名/未知 controller 的合法域未知。
10. **WorldIndex 不是唯一键/菜单顺序**：两个对象同为 3；全库分布 `{1:1, 2:1, 3:2, 4:1, 7:10, 8:15, 9:1}`，跨 TUniteDescriptor 与本类。别把 TUniteDescriptor 的 1(Group)/7(火)/8(烟)/9(VictoryPoint) 套过来。
11. **top-level 状态**：4 个描述符 top=True，14 个模块对象与 3 个 piggy bank top=False。只克隆 descriptor 不克隆模块链会留下指向原版模块的引用；克隆/导出要同步 TOPO 状态（本轮不写 NDF）。
12. **T-34 不可达、不可买卖**：没有 TypeUnit/Position/ApparenceModel 等模块；改这里不会在军械库/单位列表看到任何变化。它是 Team/Alliance/战略层的会话级宿主。
13. **别跨模式照搬**：Wargame Team（8 槽）与 Strategic Team（5 槽）只有 TeamCurrencyManagerModule/LinkAlliance/TeamDescription 这些槽名相近，落点类和 controller 不完全一样。

## 8. 实验规格（全部 `not_run`；交给统一测试通道）

| id | what | 预期 / 判读 |
|---|---|---|
| **MOD-T1** WorldIndex 层号 | 一次性副本只把 #114244.WorldIndex 2→3，分别启动经典 Wargame 遭遇战与 Army General；观察队伍层建立、Team 模块实例化、日志/存档。另做副本只把 #114245 3→2 / #114262 4→3（各一次只动一处，备份）。 | 2/3/4 推断分别是 Team/Alliance/Strategic Team 层。改错层应导致管理器不创建/失效/异常；若毫无影响则 WorldIndex 语义重估。 |
| **MOD-T2** LinkAlliance 共享 | A：克隆 #114254 为 #114254'，只把 #114262.Modules[4]{LinkAlliance} 指克隆，保留 #114244 指原对象；分别启动两模式。B：另一份副本直接把共享 #114254.ControllerName 改成不存在的名字。 | A 两边都正常且互不牵连；B 若两边同时异常支持共享假设，只影响一边则需复查实际消费方。 |
| **MOD-T3** 槽名 vs ControllerName | A 只改 #114244.Modules[2] 的 map 键 `TeamDeckModule→TeamDeckModuleX`；B 只改 #114249.ControllerName `TeamDeckController→TeamDeckControllerX`；C 克隆 #114249 并新增任意槽。分别启动经典遭遇战并打开牌组/生产界面。 | 判定加载器按槽名还是按类/ControllerName 装配。A 正常→槽名不参与分派；A 失效→槽名有硬约束。B/C 被忽略/报错→存在注册白名单。 |
| **MOD-T4** 第 5 个描述符 + Lua | 克隆 #114245+#114255 成新 top-level 链（新 16 B DescriptorId、唯一 `_ShortDatabaseName`、WorldIndex=3），先不接常量；用 Lua 调 `_modular_unit.GetFromDescriptorId`（试传对象 #id 与新 DescriptorId），看能否得 TModularUnitInstance、GetDescriptor 是否指向克隆；再把 #114243.AllianceUnitDescriptor 改指克隆，看联盟 UI/功能是否切换（用后还原）。 | 判断引擎是常量字段、枚举顶层类，还是可按 DescriptorId 从脚本取用。若第 5 个不接常量完全无效→4 个是封闭系统槽。 |
| **MOD-T5** 队伍机场补给 | 一次性副本只把 #114247.SupplyDescriptor→#22 的 `FuelSupplyBySecond` 80→160；带机场的经典 Wargame 地图里让飞机耗油并回机场补给，记录曲线。另一次只把 `AmmunitionSupplyBySecond` 35→70。 | 预期加油/补弹速率成正比变化（验证 #22 是 TeamAirport 的队层补给规则）；若没变化，检查是否读了另一份 SupplyDescriptor。 |
| **MOD-T6** PiggyBank/CurrencyType | A：只给 #114248.PiggyBanks[0]=#114258 补 CurrencyType（分别试 0/1/2）。B：只把 #114271.PiggyBanks 的 #114275(1)/#114276(2) 对调。分别在经典 Wargame 与 Army General 开局、购买/补给/结束回合，看货币栏与资源。 | 预期 CurrencyType 决定货币种类/资金池；可同时判定 #114258 缺省是否等价 0。 |
| **MOD-T7** EventInfoManager 近亲字段 | 只改 #114252.SoundAcknowUnitPriority 1→4，另一次只改 SoundAcknowUnitDuration 5→20；触发单位确认/损毁等队伍事件，对照原版听 HUD 确认音是否被抢占/持续更久（#18436 共用）。 | 预期两字段是队伍事件 ack 音的优先级/时长；若无效则可能是未消费旧字段或语义不同。 |

## 9. 不确定项（open_questions）

1. **WorldIndex 官方语义/合法值**：数据只有 {2,3,4}（另有 TUnite 的 1/7/8/9）。为何经典 Alliance 与 Strategic Alliance 同为 3、Strategic Team 为 4？改到 0/1/7 是否被接受？它是否就是世界层枚举？
2. **引擎如何定位/实例化**：只靠两个常量字段，还是也枚举所有 top-level TModularUnitDescriptor？新增第 5 个（不改常量）会被加载/保存吗？`_modular_unit.GetFromDescriptorId` 的参数是对象 #id 还是 16 B DescriptorId、还能创建哪些类型？
3. **EXE 的 `DeprecatedUnit` / `ClassNameForDebug`**：NDF schema 与 4 个对象都没有，schema 也无 DeprecatedUnit；是遗留/隐藏字段还是别版本字段？
4. **12 个 controller 的真实行为**：TeamDeck/TeamProduction/TeamStrategicAction/TechnologieManager/InviteMode/TeamDescription/AllianceDescription/LinkAlliance 等分别控制什么、哪些只影响 UI、哪些在经典/战略生效？未实测。
5. **CurrencyType 语义**：0/1/2 各是什么？#114258 未写提示缺省(0?)还是无效？为什么经典队伍 1 个 piggy bank、战略队伍 2 个（1 和 2）？列表顺序重要吗？
6. **#22 缺字段**：`TModernWarfareTeamAirportModuleDescriptor #114247.SupplyDescriptor` 指向的 #22 只写 7/10 属性（缺 SupplySupplyBySecond×2、DefaultSupplyRange）；缺省如何回退？`SupplyPointCostInCommandPoints=0.01` 的单位/消费方？
7. **槽名/模块类/ControllerName 约束**：槽名是任意 TableString 还是固定白名单？加未知槽、未知 controller、未知模块类分别被忽略、报错还是崩溃？
8. **运行期可见性/消费方**：两类模式分别在什么菜单/流程里实例化这些对象？两个常量单例有没有除这 4 条外的消费方（UI、存档/读档 `CreateModularUnitFromSave` 等）？

## 10. 证据与来源

- `data/ndf/everything.ndfbin`（SHA-256 同文首）；`core/ndf.py`、`core/ndf_explore.py`：2026-12-22 只读脚本全量复算（4 实例、prop id 1591–1594、原始类型、填充、DescriptorId 去重、WorldIndex 全库分布、15 模块边/14 对象/13 类/12 controller、4 入边、共享、42 对象/20 类闭包、T-34 可达性）。
- `data/reports/schema_reference.json` — TModularUnitDescriptor 条目（objects=4；4 props；used 全 4、fill 全 1.0）；以及两个常量类与 13 个模块类的条目。
- `docs/UNIT_SCHEMA.md` L447（本类）；L464、L488、L572–586（TPiggyBankDescriptor、TTeamCurrencyManagerModuleDescriptor、各模块类）；`docs/NDF_DATA_GRAMMAR.md` §4.2 L229–250（Modules 的键→模块 MapList 形状与两种形态）；`docs/UNIT_AUTHORING_GUIDE.md` §3.2 L201–234（Modules 两种形态）与 §4.2 L420–426（从最接近的原版模板克隆）。
- 相邻深档：`TLinkTeamModuleDescriptor.md` L202（#114254 被 2 个 TModularUnitDescriptor 引用）；`TAttacheAeroportModuleDescriptor.md` L108–109、L166（#114247 是 #114244 的 TeamAirportModule、Supply→#22）；`TModuleModernWarfareSupplyDescriptor.md` L154、L239（#22 只被 #114247 引用、7/10 字段）；`THudSoundDescriptor.md` L28–31、L50（#114243→#114244→#114252→#18436，且 #115030 也→#18436）；`TStateEngineModuleDescriptor.md` L205、L322（#114243 0 入边、别删）；`TCapturableModuleDescriptor.md` L116–119、L156（#114259 唯一、0 入边、6 字段）；`TUniteDescriptor.md` L109、L484（WorldIndex 既有结论）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6238、L6248、L6396、L7234、L7261、L7364（见 §5）；`data/orig/WarGame3.exe.orig` 只读字节串（offset 22634692、22677760–22677858、22721012–22721428、26902320–26902848 等）。
- `archive/shelved/bigmek_data/schema/class_schema_all.json` / `component_audit.json`（4 对象、4 props、zh_class=单位描述符、missing_count=0）；`archive/shelved/projects/editor/zh_labels.json` 仅直译（DescriptorId=描述符ID、Modules=模块列表、WorldIndex=世界索引），未当语义证据。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md` 12 篇 grep 相关词 0 命中；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L119 等及 `development/tools/runtime/{illumination,loitering,weapon_targets}/build_data.py` 仅见 `WorldIndex=0` 的 marker 先例与 DescriptorId/克隆约定，无本类命中；四个研究仓整仓 grep `TModularUnitDescriptor` / `WargameTeamUnitDescriptor` / `TeamCurrencyManager` 等 0 命中。
- Web（2026-12-22）：`"TModularUnitDescriptor"` / `"WargameTeamUnitDescriptor"` 搜索无 RD 权威页；唯一相关的 3DM 帖 <https://bbs.3dmgame.com/forum.php?mod=viewthread&tid=5589472#1> 仅泛称 moddingSuite 第 119 项 tmodularunitdescriptor 可看装备数据，疑为钢铁之师/索引不对应，不作语义证据。
- 旧浅层：`docs/modules/00-overview.md`、`03-visual.md`、`05-identity-logic.md` grep `Modular` 0 命中；`docs/modules/DEEP_COVERAGE.md` L222 仅列类目。

## 11. 订正

- `docs/modules/deep/TAcknowUnitDescriptor.md` L45 与 `docs/modules/deep/TAcknowHQIntelDescriptor.md` L330/L348 称 `TWargameEventInfoManagerDescriptor #114252` “NDF 无入边”；本轮反查确证有 **1 条**入边：`TModularUnitDescriptor #114244.Modules[5]{EventInfoManager}→#114252`。它的 `top=false` 正确，但“无入边”不正确。`THudSoundDescriptor.md` L28–31/L50 的链正确。
- `TModuleModernWarfareSupplyDescriptor.md` L154/L239（#22→#114247→#114244）与 `TLinkTeamModuleDescriptor.md` L202（#114254 被 2 个 TModularUnitDescriptor 引用）与本轮复算一致；`TStateEngineModuleDescriptor.md` L205 的 #114243 0 入边一致。
