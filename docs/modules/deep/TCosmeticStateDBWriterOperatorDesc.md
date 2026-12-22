# TCosmeticStateDBWriterOperatorDesc · 外观状态数据库写入器操作符描述

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-statedbwriter` · 状态 **needs_test** · 置信度 **推测**（结构/计数是确定，运行时语义未测）
> 机器可读版：[`data/modules/deep/TCosmeticStateDBWriterOperatorDesc.json`](../../../data/modules/deep/TCosmeticStateDBWriterOperatorDesc.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 30,362 字符串 / 16,219 TRAN）、`data/reports/schema_reference.json`、`data/editor/project.json`、只读 EXE/RTTI 字符串、`%TEMP%` 里的原版 `mapconstante.ndfbin` 副本。本轮**未启动游戏、未改 NDF**；所有 `%TEMP%` 脚本只读。

## 0. 一句话

**`TDepictionTemplate.Operators` 里面的「外观状态数据库写入器」算子描述：4 个字段（`LevelBuildStateGeoDatabaseProxy` TRAN、`Radius`、`Value=32`、`Mask=32`），3 个实例只差 `Radius=390/520/780`，被 330/545/384 个模板引用（共 1,259 个模板，恰好 1:1:1:1 对应全部 1,259 个地面载具）；它没有任何 ObjectReference 出边，运行时效果未测。**

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | `TDepictionTemplate.Operators` 的列表项、**不是单位模块**；RTTI 另有运行时类 `TCosmeticStateDBWriterOperator`；4 个字段全是 TRAN/标量；推测按半径向 LevelBuild 状态地理数据库写状态位 |
| 声明 / 实例 | 类索引 **159**；**4 个**声明属性（PROP id 988–991）；**3 个**实例 `#58994 #59316 #59334`；4 字段全填，无缺省/额外字段 |
| 3 个实例 | `#58994` Radius **520.0**（330 模板）、`#59316` Radius **390.0**（545）、`#59334` Radius **780.0**（384）；其余三字段全同：proxy raw **92**、Value **32**、Mask **32** |
| 谁引用它 | **只有** `TDepictionTemplate.Operators`：1,259 条 / 1,259 个不同模板，每模板恰 1 条；无其它类/字段入边 |
| 它引用谁 | ObjectReference **0 条**；唯一非对象引用是 `LevelBuildStateGeoDatabaseProxy` 的 **TransTableReference raw 92**（`n.trans[92]='CommonTexture_MotherCountryFlag_YUG'`） |
| 覆盖 | 2,204 个 `TUniteAuSolDescriptor`：**1,259 个直接使用，恰为全部地面载具**（tracked 516、amphibious-tracked 258、wheeled-light 293、amphibious-wheeled 143、wheeled-heavy 49）；air 541 / foot 372 / naval 32 全 **0** |
| 共享 | 3 个 operator 对象重度共享（330/545/384 模板）；反而 **1,259 个模板各只属 1 个 carrier、1 个 ApparenceModel 模块、1 个单位**（不是多单位共享模板） |
| T-34 | `Unit_T34_85M #19914 → app #28611 → carrier #41578 → TDepictionTemplate #53658 → Operators[3] = #59334`（Radius 780.0）；T-34 的 295 对象 BFS **含本类 1 个**（批19 §4.2 的「本类 0」应为笔误） |
| 最大坑 | **不要就地改 3 个共享 operator**；`raw 92` 的 trans 字面是 YUG 国旗，按字段名的 `LevelBuildStateGeoDatabaseProxy` 在 `trans[100]`，这是另一用途；**没有 OperatorId**，不能靠 `DisabledOperators` 名字禁用 |
| 一句话语义 | `Value` 与 `Mask` 都是 `0x20`（bit5），且全库只有本类这样用；很像状态位写入，但「写什么、何时写、半径单位」都还只是推测 |

## 1. 对象图里的位置

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└ Modules['ApparenceModel'] (直挂) → TApparenceModelModuleDescriptor #28611
   └ Depiction → TTimelyReceiverFactoryCarrier #41578
      └ DepictionTemplate → TDepictionTemplate #53658
         ├ Operators[8]
         │  [0] #58991 TCosmeticSetToPoseOperatorDesc
         │  [1] #59082 TCosmeticTurretOperatorDesc ('tourelle1')
         │  [2] #58993 TCosmeticTurretOperatorDesc ('tourelle2')
         │  [3] #59334 TCosmeticStateDBWriterOperatorDesc   ← 本类
         │  [4] #59083 TCosmeticChassisPortingDesc ('Chassis')
         │  [5] #59042 TCosmeticCaterpillarTrackOperatorDesc ('Tracks')
         │  [6] #58997 TCosmeticMovementFXOperatorDesc ('fx_deplacement')
         │  [7] #59203 TCosmeticMovementSoundOperatorDesc
         └ Actions …（与 StateDBWriter 无关；Fx_Cadavre_Sticker → #59005 → TActionCall #81188 的 Action 是 TRAN[100]）
```

- **它不是模块**：没有 `ControllerName`、不是 `TUniteDescriptor.Modules` 槽；不可当作 `TUniteAuSolDescriptor` 的直属属性。唯一合法位置是 `TDepictionTemplate.Operators`（或其它类声明为 `List<AbstractCosmeticMvtOperatorDesc>` 的列表）。
- **T-34 的 operator 全部共享**：#59334 被 384 个模板共用；T-34 只是 1/384。对 T-34 改本类字段会连带 383 个模板。
- **唯一非 TWreckageAndLod 的 writer 模板**：`#113414`（`Unit_HEMTT_E3 #113400 → app #113403 → carrier #113410 → template #113414`）用 `TDebugDepictionSelector #18562`、1 个 `high` 备选、6 个 Operators；`Operators[1] = #59316`（390.0）。它的 Operators 无 `MovementSound #59726`（其余 1,258 个有）。ChassisPorting 深档已记录该 HEMTT 例外。
- **ChassisPorting 1,260 ≠ StateDBWriter 1,259**：前者多一个 `#55579`（`Unit_Type_62_Shanghai`，海军，UnitMovingType 9），那一个含 ChassisPorting 但**无本类**；本类 1,259 个模板全部含 ChassisPorting。所以「Chassis operator 的模板都有 writer」是错的。

### 1.1 三个实例 = 三个半径档

| operator id | Radius | 模板数 / 直接单位数 | 模板下标分布（1/2/3/4） | 选择器 | 典型单位（供选 donor） |
|---:|---:|---:|---|---|---|
| `#59316` | **390.0** | 545 / 545 | 118 / 329 / 90 / 8 | 544×TWreckage + 1×TDebug (#113414) | AMX13 VTT、AML 60-20 Serval、AMX-10P、AR59 M40A1 |
| `#58994` | **520.0** | 330 / 330 | 1 / 265 / 62 / 2 | 330×TWreckage | 2K12 Kub、2S19 Msta-S、2S1 Gvozdika、2K22 Tunguska、152mm SpGH Dana |
| `#59334` | **780.0** | 384 / 384 | 9 / 87 / 271 / 17 | 384×TWreckage | **T-34**、AMX-30B、AMX-30B2、AMOS SWE、AMX-13/90 |

三者除 `Radius` 之外逐字段完全相同（proxy raw 92、Value 32、Mask 32）；没有 0、负值、极大值或第 4 种半径。所有 1,259 个模板的 operator 列表长度 6–11；本类在列表中的位置只有 1–4，**不是固定下标**（T-34 是 3，HEMTT 是 1）。

## 2. 全库数据画像（本轮只读重算）

### 2.1 类与实例

- `schema_reference.json`：`objects=3`，4 个 props 各 `used=3/total=3, fill=1.0`。
- 直接解析：类索引 **159**；属性 id **988–991**，声明顺序为：

  | prop id | 名称 | 类型 | 填充 | 3 实例取值 |
  |---:|---|---|---:|---|
  | 988 | `LevelBuildStateGeoDatabaseProxy` | TransTableReference | 3/3 | raw **92**（`n.trans[92]='CommonTexture_MotherCountryFlag_YUG'`） |
  | 989 | `Radius` | Float32 | 3/3 | **390.0 / 520.0 / 780.0**（各实例不同） |
  | 990 | `Value` | UInt32 | 3/3 | **32** |
  | 991 | `Mask` | UInt32 | 3/3 | **32** |

- 3 个对象都只带这 4 个字段；**无** `ClassNameForDebug`、`_ShortDatabaseName`、OperatorId；`top=false`。全库没有第 4 个本类对象。
- ⚠ 顺序：`schema_reference.json` 的 4 项按字母序（Proxy, Mask, Radius, Value）；NDF 声明顺序是上面的 **988–991**。`key_fields` 按 NDF 顺序排。
- **三个对象都是共享对象**：入度 330/545/384；见 §2.2。改任何原对象会成批影响全部引用它的模板。

### 2.2 入边、模板、单位（全部 1:1）

- 全库 ObjectReference 扫描（385,763 条，含 List/MapList/Map 递归）：指向本类的入边 **1,259 条**。
  - 来源 **100% 是 `TDepictionTemplate.Operators`**；1,259 个不同模板 = 1,259 条边 = 每模板恰 1 个本类。
  - 按目标：`#58994` 330、`#59316` 545、`#59334` 384。
  - 无重复 (source,target)；没有模板同时含两个本类对象；**0 条来自其它类/属性**。
  - 机器上还查过：`TDepictionTemplate` 共 5,175 个，Operators 共 14,168 项 / 196 个不同目标；本类 1,259 项占 Operators 的 8.89%、占模板的 24.33%。
- 模板层面的 **1:1:1:1**：1,259 个含本类模板各自恰有
  - 1 个 `TTimelyReceiverFactoryCarrier.DepictionTemplate` 入边；
  - 1 个 `TApparenceModelModuleDescriptor.Depiction` 上游；
  - 1 个 `TUniteAuSolDescriptor` 直接使用（Modules 的 `ApparenceModel`，含 TModuleSelector 的 Default 路径）。
  - 即 **1,259 templates ↔ 1,259 carriers ↔ 1,259 app modules ↔ 1,259 units**，没有多单位共用同一 writer 模板的例外。
- **单位覆盖 = 全部地面载具**（join `data/schema/units.csv`；2204 个 TUniteAuSolDescriptor）：
  - 有本类 1,259：`tracked` 516/516、`amphibious-tracked` 258/258、`wheeled-light` 293/293、`amphibious-wheeled` 143/143、`wheeled-heavy` 49/49；
  - 无本类 945：`air` 541、`foot` 372、`naval` 32。
  - 1,259/2,204 = 57.1%；有本类的地面载具覆盖率是 **100%**（没有反例），非地面载具为 **0%**。
- 额外注意：沿任意 ObjectReference 反向 BFS（含 `TTransportableModuleDescriptor.TransportListAvailableForSpawn` 等运输链）可达 **1,620 个** TUniteAuSolDescriptor；旧 bigmek 的 `units_using=1620` 与之一致，但多出的 361 个是间接可达（例：`Unit_90_Motorstrelki` → Transportable → `Unit_BMP1` → 它的模板 → `#58994`）。直接外观使用数始终是 **1,259**。

### 2.3 模板结构与共现

- 含本类模板的 `Selector`：1,258 个 `TWreckageAndLodSelector #58999`（6 条 DepictionAlternatives：high/mid/low/wreckedhigh/wreckedmid/wreckedlow），1 个 `TDebugDepictionSelector #18562`（#113414，1 条 high）。
- 共现（模板数）：`SetToPose` **1,259**、`ChassisPorting` **1,259**、`MovementFX` **1,259**、`MovementSound` 1,258、`Turret` 1,131、`CaterpillarTrack` 776、`Wheels` 487、`PointCloudProvider` 401、`MvtCarousel` 38。**无 DegatFX**。
  - 所以 StateDBWriter = 陆地载具外观的「标配算子」之一（只在 HEMTT E3 模板缺 MovementSound）。
- Operators 长度：6:107、7:364、8:382、9:304、10:95、11:7。
- 本类在列表中的下标：1:128、2:681、3:423、4:27。
- 所有模板里另有 `SetToPose #58991`（1,832 模板共用）、Turret、ChassisPorting、MovementFX、MovementSound 等**其它**共享 operator；不要因为本类模板是 1:1 就以为整个模板图私有。

### 2.4 出边与 TRAN token

- **ObjectReference 出边：0**。本类 4 个字段没有 ObjectReference、没有 List/Map、没有字符串。
- 唯一非对象引用：`LevelBuildStateGeoDatabaseProxy` = `TransTableReference` raw **92**。`n.trans[92] = 'CommonTexture_MotherCountryFlag_YUG'`（不是 YUG 国旗语义！）。
  - 全库 `TransTableReference` 13,041 次 / 326 distinct；**raw 92 共 27 次**：

    | 使用字段 | 次数 |
    |---|---:|
    | `TCosmeticStateDBWriterOperatorDesc.LevelBuildStateGeoDatabaseProxy`（本类） | **3** |
    | `TGfxLevelBuildStateGeoDatabaseModification.LevelBuildStateGeoDatabaseProxy`（23 座 FOB 的 State 修改） | **23** |
    | `TUnitLevelBuildViewDescriptor #94082.StateDatabaseProxy`（全库唯一视图描述符） | **1** |

  - 同族的其它 token：
    - raw **96**（`CommonTexture_MotherCountryFlag_NOR`）24 次 = 23× FOB `LevelBuildSymbolDatabaseProxy` + 1× `#94082.SymbolDatabaseProxy`；
    - raw **97**（`...JAP`）46 次 = 全是 46 个 `TGfxLevelBuildGeoDatabaseModification.DefaultMultiRenderTypeMaterialPack`；
    - raw **100**（`LevelBuildStateGeoDatabaseProxy`，真正同名字符串）只 1 次 = `TActionCall #81188.Action`（T-34 的 `Fx_Cadavre_Sticker` 链）；
    - raw **107**（`LevelBuildSymbolDatabaseProxy`）只 1 次 = `TActionCall #94194.Action`；raw **102**（`CameraMoverManager`）、114（`ImposteurSystemProxy`）等见其他深档。
  - **重要但未解**：`raw 92 + 8 = 100`，正好是同名的 `LevelBuildStateGeoDatabaseProxy`；且 2,227 个单位对里 `MotherCountry`↔国旗 TRAN 也全部是 `raw + 8` 才匹配（见 TUniteAuSolDescriptor 深档附录 B）。但：`LevelBuildSymbolDatabaseProxy` raw 96 + 8 = 104（`ModelQuality`）不是 107；`#94082.ImposteurSystemProxy` raw 102 + 8 = 110 也不是 114；所以 **+8 绝不是可推广的修正**。原版字段仍应照抄 **92**。
- 因此：与 FOB 的状态修改共用同一 token **值**，但**没有对象引用**；它们可能解析到同一 `TLevelBuildStateGeoDatabase`，也可能只是共享旧标识符（未解）。

## 3. 四个声明属性

### 3.1 `LevelBuildStateGeoDatabaseProxy`（TransTableReference，3/3）

- **含义（推测）**：LevelBuild 状态地理数据库的 proxy 服务 token。`LevelBuild` 是关卡/场景静态构建，不是「等级」；map 数据里的 `TLevelBuildStateGeoDatabase` 有 `FileName='DatasMap:/Output/Output.sdb'`、`TestSSDBEvtName='Test::SparseSpatialStateDatabase'`、`MaxResolution=100.0`、`AutoCompress=True` 等，像稀疏空间状态库。该字段应是让运行时算子找到这个库的代理。引擎 RTTI 类型为 `TLevelBuildStateGeoDatabaseProxy`；rd_mod 的 `.wsd` 导出把该值写为 `$/M3D/Scene/LevelBuildStateGeoDatabaseProxy`（路径形式）。
- **典型值**：3/3 raw **92**；`n.trans[92]='CommonTexture_MotherCountryFlag_YUG'`。**不是国旗/涂装**。
- **改法**：保持 raw 92；unit_editor 中写 `$tran:'CommonTexture_MotherCountryFlag_YUG'`（当前 `data/editor/project.json` 的 `tcosmeticstatedbwriteroperatordesc_59334` 正是如此）。不要写 `LevelBuildStateGeoDatabaseProxy`（命中 raw 100，仅 TActionCall 用）。只 clone 后试验 token（→100 / →0 / →96，SW-T4）。

### 3.2 `Radius`（Float32，3/3）

- **含义（推测）**：写入/影响半径；三个实例唯一的差别。更像「按车体大小分档」而非玩法射程。390 组的 role 以 APC 108、Tank Destroyer 73、Armored recon 52、IFV 39 为主；520 组以 Anti-Aircraft Missile 85、SP Artillery 74、IFV 52、AA Artillery 48 为主；780 组以 Main Battle Tank 190、MLRS 41、Armored recon 32、Command Tank 30、Cavalry Tank 23 为主。**只是相关，不是严格规则**：390 里也有 7 个 MBT，780 里也有 APC/补给卡车，520 里有 1 个 Cavalry Tank。
- **典型值**：390.0 / 520.0 / 780.0；各实例内部 100% 同值；无缺省样本。
- **单位未证**：可能是引擎世界单位/厘米（3.9/5.2/7.8 m），也可能不是；不要套武器射程的 `raw÷74.2857` 换算。
- **改法**：clone operator → 改 `Radius` → 把目标模板 `Operators[i]` 指向 clone；不要就地改 330/545/384 共享对象。按 donor 的车型选值（T-34/AMX-30B→780、Kub/Msta/Tunguska→520、AMX13 VTT→390）。试 0/2000 看边界（SW-T2）。

### 3.3 `Value`（UInt32，3/3）

- **含义（推测）**：写入的状态值。3/3 都是 **32 = 0x20**（单 bit5）。最自然（但未证）的读法是与 `Mask=32` 成对做位写入：若公式是 `(old & ~Mask) | (Value & Mask)`，即置 bit5；若只是 `Value & Mask`，也仍是 32。不能从 32 推出哪个状态。
- **典型值**：3/3 = 32；无第二种取值/缺省/负值。
- **改法**：保持 32/32；试验时 clone 后一次只改一个：Value=0、64、33（配 Mask 32）等（SW-T3）。

### 3.4 `Mask`（UInt32，3/3）

- **含义（推测）**：写入状态位的掩码。3/3 = 32，与 Value 同值。全库仅 `TGfxDescriptorAnimation` 与 `TGdcFastAccessKey` 也有名为 Mask 的字段（动画/缓存键匹配），不可类比。LevelBuild 体系中确有位掩码的迹象：`TUnitLevelBuildViewDescriptor` 有 `MaskDestroyed=2`、`KeepGeometryMask=4`；`TSceneryDescriptorStateDBModifierAspect` 有 `DoValue`/`UndoValue`；`TSceneryDescriptorSticker` 有 `StateMaskHide`/`StateMaskReveal`（RTTI/EXE 字符串）——但这些都不直接证明本类的 32 是什么。
- **典型值**：3/3 = 32。
- **改法**：保持 32；clone 后试 Mask=0、Mask=64（SW-T3）。全库没有 `Mask=32` 的第二类，没有对照样本。

## 4. LevelBuild 状态库的上下文证据（为何这样推测）

- **RTTI / 引擎字符串**（只读）：
  - `re_rtti.txt:6163-6166`：`TAbstractCosmeticMvtOperator`、`TAbstractCosmeticMvtOperatorDesc`、**`TCosmeticStateDBWriterOperatorDesc`**、**`TCosmeticStateDBWriterOperator`**。类名直接对应「Cosmetic StateDB Writer Operator」。
  - `WarGame3.exe.orig` 偏移 22629212：类名字符串后只紧跟新的字段名 `Radius`（`Value`/`Mask`/`LevelBuildStateGeoDatabaseProxy` 是复用已有字符串）。22584608 起是 `TLevelBuildStateGeoDatabaseProxy`。
  - 22864900–22865268：`TActionDescriptorModifyGeoStateDatabaseCircle` / `RandomNoiseTable` / `Random` / `AABB` / `OBB`；22975860 起 `TSceneryDescriptorStateDBModifierAspect {DoValue, UndoValue}`、22977324 `StateDBModifierAspect`、22976568 `StateMaskHide/StateMaskReveal`。这些都说明 LevelBuild 的 StateDB 是「空间状态/位掩码」系统，且存在按圆/盒改状态的 action，但都不是本类运行时行为的直接证据。
- **map 数据**（`%TEMP%\mapconstante.ndfbin`，原版 `_2x2_port_wonsan` 只读副本）：
  - `TLevelBuildStateGeoDatabase #37`：`AreaMaxX=AreaMaxY=1966080.0`、`MaxResolution=100.0`、`MaxMemoryUsage=2000000`、`Proxy=TRAN[9] System`、`WorldFloor→#23`、`FileName='DatasMap:/Output/Output.sdb'`、`TestSSDBEvtName='Test::SparseSpatialStateDatabase'`、`AutoCompress=True`、`AutoCompressCaseSize=81920.0`。
  - 该图自身的 `trans[16]='LevelBuildStateGeoDatabaseProxy'`、`trans[15]='LevelBuildGeoDatabaseProxy'`（TRAN 下标**按文件独立**，不要和 everything 的 92/100 直接比）。
- **WSD 源**（社区 rd_mod 仓库的 8 个 `.unit.wsd`；如 `.../ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:316-321`）：

  ```text
  @object_44 TCosmeticStateDBWriterOperatorDesc (
      LevelBuildStateGeoDatabaseProxy : t09 = $/M3D/Scene/LevelBuildStateGeoDatabaseProxy
      Radius : t05 = 780.0
      Value : t03 = 32u
      Mask : t03 = 32u
  )
  ```

  这是社区资料里能见到的本类字段级证据；也证明「字段语义名」是 `LevelBuildStateGeoDatabaseProxy`。WSD 的 `$ /M3D/Scene/...` 是工具端路径写法，不是 NDF 里的 TableString。
- **社区文档覆盖**：`WGRD-Mod-Toolkit` 的 `parameters/visuals.md` 只有 Materials / Texture alpha / Models and LODs / Animation，**无** Operator / StateDBWriter 说明；rd_mod 的 `DATA_MODEL.md §10` 列了 `TAbstract...Operator` 与一些 Cosmetic operator，但**未提** StateDBWriter。archive 全仓除 WSD 数据、RTTI 与旧统计外无字段级说明；web_search（类名/字段名多组）无相关结果。因此本档的语义部分只能标「推测」。

## 5. 怎么用 / 怎么改

1. **定位**：单位 → `Modules['ApparenceModel']`（module descriptor；可能经 `TModuleSelector` 的 Default）→ `Depiction`（`TTimelyReceiverFactoryCarrier`）→ `DepictionTemplate` → `Operators[i]` → 本类。例：T-34 `#19914 → #28611 → #41578 → #53658 → Operators[3] = #59334`。
2. **编辑前 clone**：
   - 3 个 operator 对象是共享的（330/545/384 模板），要改 `Radius`/`Value`/`Mask`/proxy 必须 `clone-module`（unit_editor 现有对象名 `tcosmeticstatedbwriteroperatordesc_59334`；`clone-module tcosmeticstatedbwriteroperatordesc_59334 --id my_statedb`），再 `set my_statedb Radius 390` 等；
   - 把目标模板的 `Operators[i]` 从原 `#ref` 换成新 clone 的 `$ref`（List，CLI 可用 `json:` 整表写）；
   - 模板本身若要 clone，还要接 carrier/app；但本轮这 1,259 个模板每个只属于 1 个单位（1:1），不像其它 operator 那样模板被多单位共享；不要动其它共享子对象（selector、其它 operator）。
3. **选半径**：按车型的 donor——780：T-34/AMX-30B/AMOS；520：Kub/Msta-S/Tunguska；390：AMX13 VTT/AML/AMX-10P。不要仅凭「更大=780」硬选（有例外）。
4. **移除 / 禁用**：从克隆模板的 `Operators` 删除该项（SW-T1）。**不要**往 `TDepictionDescriptor.DisabledOperators` 加名字——本类没有 `OperatorId`，9,139 个带该列表的 descriptor 的 20 个名字里没有 state 相关项；是否有按类名的隐藏匹配未知（SW-T7）。
5. **新增**：把 3 个对象之一（或 clone）追加到某模板 `Operators` 即可。原版每模板恰 1 个、没有重复；air/foot/naval **0 例**，给它们添加是否安全未知（SW-T5）。
6. **代理写法**：保留 raw 92；`unit_editor` 里 `$tran:'CommonTexture_MotherCountryFlag_YUG'`。不要按字段名写 `LevelBuildStateGeoDatabaseProxy`（→raw 100，TActionCall 专用）。
7. **测试规则**：一次只改一个字段，只接到一个单位副本；先确认原值与 clone 等价（SW-T1 C 组），再改；记录日志与视觉对照。不要在 `everything.ndfbin` 原文件上做实验。

## 6. 坑（精选；JSON 共 21 条）

1. **不是模块**：不能挂 `Modules`；只能在 `TDepictionTemplate.Operators` 列表里。
2. **3 个原对象 = 共享对象**：330/545/384 个模板。clone operator 再改；只 clone 模板不改 operator 等于没改/仍改共享。
3. **TransTableReference 不是 ObjectReference**：`@id` 不适用；也不能 `clone` 一个 TRAN。编辑用 `$tran` 名。
4. **raw 92 的字面是 YUG 国旗**；`trans[100]` 才叫 `LevelBuildStateGeoDatabaseProxy`，但那是 `TActionCall #81188.Action`。不要按名字改 92→100，也不要按字面换国旗。
5. **+8 只是线索、不是统一修正**：国旗 23/23 成立且 92+8=100 命中，但 96→107 不是 +8、102→114 也不是 +8。原版照抄 92；改 token 仅作实验。
6. **无 OperatorId**：全库 16 个 operator 类里 5 个无 OperatorId（SetToPose、本类、MovementSound、DegatFX、Halo）。DisabledOperators 20 个名字无 state 相关；不能靠它禁用。
7. **LevelBuild ≠ 等级/解锁**：是关卡/场景构建（level dressing）；map 数据有 `.sdb` / `SparseSpatialStateDatabase`。
8. **Radius 单位不是米/不分角度**：不要套 `raw÷74.2857`；390/520/780 只是三个样本；车体大小只是相关，390 里也有 MBT，780 里也有 APC/补给车。
9. **Value/Mask 全是 32**：32=0x20；无方差。不能断言它是 bit 操作还是元数据，也不能断言打的是哪个状态位。
10. **3 个实例除 Radius 全同**：不要从「3 个」猜出三种状态。
11. **不要把 1,259 个 writer 模板当成共享模板**：它们 1:1 属于 1 个单位；但模板内的其它 operator 仍高度共享、选中 LOD 内的 `DisabledOperators` 是另一回事。
12. **非地面载具 0 例**：air 541 / foot 372 / naval 32 全部无；给它们加本类没有先例（SW-T5）。
13. **HEMTT E3 #113414** 是 TDebug 单 high、`Operators[1]=#59316` 且没有 MovementSound，不要「修正」它为标准 TWreckage 模板。
14. **ChassisPorting 1,260 vs 本类 1,259**：多出的是 `#55579`（Unit_Type_62_Shanghai，海军）；writer ⊂ ChassisPorting，但反之不成立。
15. **T-34 实际有 1 个本类**：`#59334`；批19 §4.2 的「本类 0」是笔误（同批 TDepictionTemplate 档有列）。别把它和 `TActionCall #81188.Action=TRAN[100]` 混为同一引用。
16. **`schema_reference` 的属性顺序是字母序**（Proxy, Mask, Radius, Value），NDF 是 988–991（Proxy, Radius, Value, Mask）；两者都不缺字段。
17. **无 debug 名、top=false**：只能按类/id 找；schema samples 的 radius 是数值、proxy 是 TRAN 名，不是对象名。
18. **共享 token 不等于共享对象**：改本类 3 个 operator 不会改 23 个 FOB State 对象或 `#94082`；要做联动实验需各自 clone。
19. **1,620 是含运输链的间接可达**，直接使用是 1,259。
20. **不要改共享 `#94082`**：全库唯一，入度 46；它和 23 个 FOB State 共享的只是 raw 92。

## 7. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | what | 预期 / 判读 |
|---|---|---|
| **SW-T1** | clone T-34 模板 #53658（必要时 clone app/carrier 并重接）：A 原样；B 从 Operators 删 `#59334`；C 换成 4 字段全同的 clone。观察移动/静止/选中/受损/残骸/部署时的外观与日志 | B 丢失某种状态相关效果或报错 → 找到消费者；A/B/C 无差别 → 当前上下文不消费（或属遗留） |
| **SW-T2** | clone `#59334`，只改 Radius 为 390、520、780、2000（另组 0），只接 T-34 模板，比较距离范围 | 作用范围随 Radius 变化 → 半径有意义；无变化 → 未消费/场景不敏感；记录 0/2000 的边界行为 |
| **SW-T3** | clone `#59334`：A V0/M32；B V32/M0；C V64/M64；D V0/M0（可选 E V33/M33） | 区分 Value/Mask 位语义；若 A 无效果而 B 有效 → 支持掩码置位公式；全无差别 → 可能元数据 |
| **SW-T4** | clone `#59334`，只改 proxy：92→100、96、0、94；只接 T-34 模板 | 92 有效而其它无效/报错 → 92 是正确 token（名字错位为表问题）；100 也有效 → 需重审映射 |
| **SW-T5** | 取一个步兵 TLod 模板、一架直升机、一个舰艇，各在克隆模板的 Operators 追加 `#59334` 或 clone 的 writer，重接 carrier/app | 能加载且无异常 → 本类不强制绑定载具；崩溃/报错/无模型 → 原版 0 例是硬约束 |
| **SW-T6** | 在项目副本中只改共享 `#58994` 的 Radius 520→390，分别看 Kub(#18634) 与 Msta(#18638) 是否同时变化；另一副本 clone 后只接 Kub | 证明共享面在 operator；所有 330 模板一起变 vs 只 1 个单位变 |
| **SW-T7** | 在克隆的 high DepictionDescriptor 的 `DisabledOperators` 追加 `StateDBWriter`、`TCosmeticStateDBWriterOperatorDesc`、`StateDB`（分别），先完成 SW-T1 找到可见效果 | 有变化 → 引擎可能按类/隐式名禁用（反证 OperatorId 假设）；无变化 → 符合「无 OperatorId 不能禁」 |
| **SW-T8** | clone T-34 模板，在原 `#59334` 之外再追加一个同样的 writer（另组把原项移到列表末尾） | 只生效一个 → 首/尾优先；都生效/异常 → 多重写入；无差异 → 顺序/重复无影响 |

## 8. 开放问题（详见 JSON 的 13 条）

1. **实际写什么状态**：是给 LevelBuild 状态库写车辆驻留/压痕/遮挡等状态位，还是仅占位？只有 SW-T1 找到消费者后才能定。
2. **Radius 语义/单位/选档**：为什么是 390/520/780（cm？世界单位？）；三档与车型相关但有例外，规则未知。
3. **Value/Mask 位公式**：32（bit5）具体对应什么状态？是否与 `TUnitLevelBuildViewDescriptor.MaskDestroyed=2`、`KeepGeometryMask=4` 或 `TSceneryDescriptorStateDBModifierAspect.DoValue/UndoValue` 同一套位表？
4. **raw 92 vs 100 / +8 疑云**：92+8=100 但 96+8=104 不是 Symbol proxy；`n.trans` 到底是不是扁平索引？core 读取有没有问题？WSD 的 `$/M3D/Scene/...` 与 raw 92 如何对应？
5. **92 是否同一数据库**：与 23 个 FOB `TGfxLevelBuildStateGeoDatabaseModification`、`#94082.StateDatabaseProxy` 共用 raw 92，是解析到同一个 `TLevelBuildStateGeoDatabase`，还是只是旧 token？
6. **何时/哪里生效**：每帧？移动时？只在某些地图/模式？普通车辆 100% 带它是否说明它总在工作？删除后什么会消失？
7. **更新与 LOD**：是否受 `DisabledOperators`/模板 LOD 状态影响（SW-T7）；是否在军械库/幽灵预览也写？
8. **Value/Mask 是否可清位/撤销**：Mask=0 能否禁用；为什么三档 Value/Mask 全同（是否只要写同一个「占用」位）？
9. **多个本类**：同模板 2 个会取哪个、会叠加还是报错（SW-T8）。
10. **非地面载具**：给 air/foot/naval 添加是否有意义/安全（SW-T5）；它们是引擎不实例化还是作者没加？
11. **没有 OperatorId 的停用路径**：只能删 Operators 项吗？DisabledOperators 能否按类名（SW-T7）？
12. **为何 3 个共享对象就够**：为什么不是每型车一个；是否所有半径只按尺寸三分类。
13. **WSD 与 NDF 的 proxy 映射**：社区工具从 raw 92 导出为 `$/M3D/Scene/LevelBuildStateGeoDatabaseProxy` 是哪个映射层做的？编辑回写会不会变成另一个 token？

## 9. 证据 / 来源（速查）

- `schema_reference.json` → 本类：objects=3、4 props 各 fill 1.0；samples 为 `TRAN CommonTexture_MotherCountryFlag_YUG`、`['32']`、`['520.0','390.0','780.0']`。
- 只读重算：class 159；#58994/#59316/#59334；PROP 988–991（Proxy, Radius, Value, Mask）；3 objects × 4 props；no debug/top；入边 1,259 全来自 `TDepictionTemplate.Operators`（330/545/384）；1,259 templates ↔ carriers ↔ Apps ↔ `TUniteAuSolDescriptor` 1:1:1:1；templates 1,258 TWreckage + 1 TDebug (#113414)；`Operators` 14,168/196；本类 1,259（8.89%）。
- 覆盖：2,204 TUniteAuSolDescriptor；1,259 有本类 = tracked 516 + amphib-tracked 258 + wheeled-light 293 + amphib-wheeled 143 + wheeled-heavy 49；945 无 = air 541 + foot 372 + naval 32。反链 BFS 口径 1,620（含运输链 361 个间接）。
- 共现：SetToPose/ChassisPorting/MovementFX 各 1,259；MovementSound 1,258；Turret 1,131；CaterpillarTrack 776；Wheels 487；PointCloud 401；MvtCarousel 38。
- TRAN：raw 92 全 27 = 本类 3 + FOB State 23 + #94082.StateDatabaseProxy 1；raw 96 24 = 23+1；raw 97 46；raw 100/107 各 1（TActionCall #81188/#94194.Action）。`n.trans[92]='...YUG'`；`n.trans[100]='LevelBuildStateGeoDatabaseProxy'`。
- T-34：BFS 295 对象，含本类 1 个 `#59334`，在 `#53658.Operators[3]`。`#59334` 共 384 个模板共享。
- RTTI/EXE：`re_rtti.txt:6163-6166`；`WarGame3.exe.orig` 22629212 / 22584608 / 22864900–22865268 / 22975860 / 22976568；`TAbstractCosmeticMvtOperator(Desc)`、`TCosmeticStateDBWriterOperator`。
- WSD：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:316-321` 及另 7 个副本（Type_85_IIA/III、ZTQ15 等）完全同 4 字段 + `$/M3D/Scene/LevelBuildStateGeoDatabaseProxy` 路径。
- map：`TLevelBuildStateGeoDatabase #37`（`.sdb`、`Test::SparseSpatialStateDatabase`、AreaMax 1966080、MaxResolution 100、AutoCompress True、81920）与 `TLevelBuildGeoDatabase #36`；该图 trans[15]/[16] = LevelBuildGeoDatabaseProxy / LevelBuildStateGeoDatabaseProxy。
- 编辑器：`data/editor/project.json` 的 `tcosmeticstatedbwriteroperatordesc_59334` = `$tran CommonTexture_MotherCountryFlag_YUG` / Radius 780.0 / Value 32 / Mask 32（与原版一致）。
- 旧 bigmek：`property_classification.json:2251+` (3 objects, units_using 1,620, 4 props, 4 属性 occurrences 3)；`component_audit.json:32242+` (sample ids & documented=false)。旧工具没有字段级说明。
- 社区/检索：rd_mod 的 `DATA_MODEL.md §10` 未提本类；WGRD Mod Toolkit `visuals.md` 无 operator 字段；archive 无其它字段说明；web_search 多组关键词无相关权威页面。

> 完整 key_fields（4）、21 条 pitfalls、19 条 evidence、24 条 sources、8 个 tests、13 条 open_questions 在机器可读 JSON 中。
