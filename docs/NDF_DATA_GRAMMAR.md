# 游戏数据语法（NDF）

> 日期：2026-12-11　数据源：`data/ndf/everything.ndfbin`（原版，375 类 / 1,996 属性 / 126,019 对象）
> 工具：`core/ndf_explore.py`（类、属性、对象、引用的浏览器）
> 自动审计（枚举、条件、声音、TRAN、spk 分类）：[SCHEMA_AUDIT.md](SCHEMA_AUDIT.md)，
> 由 `core/schema_audit.py` 一键生成。

---

## 0. 一句话

游戏**没有文本数据源码**。它的"代码"是编译后的**对象图**：

```text
数据库  = 类表 + 属性表 + 字符串表 + 翻译表 + 对象表
定义    = 一个对象（class_id + 若干 (prop_id, value)）
语法    = 类只声明"允许哪些属性"，对象只写自己需要的属性
```

所以"国家/声音/单位怎么定义"等价于：**找类名 → 看属性声明 → 看实例对象 → 追引用**。

---

## 1. 语法总览

### 1.1 容器结构

```text
EUG0/CNDF 容器
  CLAS   375 个类名
  PROP   1,996 条属性声明（名字 + 所属类）
  STRG   30,362 条字符串
  TRAN   16,219 条翻译键
  OBJE   126,019 个对象
  CHNK   对象计数
  EXPR / IMPR / TOPO   表达式、导入表、拓扑（未完全解析）
```

### 1.2 对象与值

```text
object  := i32 class_id, { u32 prop_id, value }*, 0xABABABAB
value   := typed-scalar | string | reference | list | maplist | map | blob
```

值类型（`NdfType`）：

| 码 | 类型 | 码 | 类型 |
|---|---|---|---|
| 0x00 | Bool | 0x11 | List |
| 0x01 | Int8 | 0x12 | MapList |
| 0x02 / 0x03 | Int32 / UInt32 | 0x13 | Long (i64) |
| 0x05 / 0x06 | Float32 / Float64 | 0x14 / 0x1E | Blob / ZipBlob |
| 0x07 | **TableString**（STRG 下标） | 0x18 / 0x19 | Int16 / UInt16 |
| 0x1C | **TableStringFile**（资源路径） | 0x1D | **LocalisationHash**（u64） |
| 0x08 | WideString（内联 UTF-16） | 0x0B | Vector3 |
| 0x09 | Reference（后跟真实类型） | 0x0D / 0x0C | Color32 / Color128 |
| 0x22 | Map | 0xAA… | TransTableReference（TRAN 下标） |
| 0xBB… | **ObjectReference**（8 字节 = 对象 id + 序号） | 0xEE… | Unset |

### 1.3 四条硬规则（实测）

1. **严格 schema**：对象只能带本类声明过的属性。
   全库 602,046 次属性使用，越界 **0** 次。
2. **没有继承**：属性按类重复声明（`MotherCountry` 在 `TUniteAuSolDescriptor`、
   `TTypeUnitModuleDescriptor`、`TUniteDescriptor` 各声明一次）。
3. **稀疏实例**：只写需要覆盖默认值的属性。例如 `TUniteAuSolDescriptor` 声明 35 个属性，
   `Unit_T34_85M` 只写了 30 个。
4. **引用是弱类型指针**：只存 `(对象 id, 类 id)`，语义靠"哪个属性指向它"决定。

### 1.4 五种"标识"，别混

| 形式 | 例子 | 用途 |
|---|---|---|
| `TableString` | `"RDA"`、`"TypeUnitController"` | 名字、代码、枚举字符串 |
| `TableStringFile` | `"GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin"` | 资源路径 |
| `WideString` | `KPz T-34/85M` | 内联文本（显示别名） |
| `LocalisationHash` | `32280711575` | 指向 `.dic` 里的本地化文本 |
| `ObjectReference` | `-> TWeaponManagerModuleDescriptor #41579` | 指向同库对象 |
| `TransTableReference` | `TRAN[80] CommonTexture_MotherCountryFlag_SWE` | 指向 TRAN 表 |

`LocalisationHash` 已实测可解：`32280711575` 在
`pc\localisation\us\localisation\unites.dic` 里对应 `"KPz T-34/85M"`。
`.dic` 是 `TRAD` 表：`{u64 hash, u32 offset, u32 length}` + UTF-16 文本。

---

## 2. 国家怎么定义

**国家不是对象，是字符串代码。** 没有 `TCountryDescriptor` 这种类。

### 2.1 权威表：`TShowRoomDeckSerializer` 单例

```text
#122358  TShowRoomDeckSerializer
  CountriesNATO   ["US","UK","FR","RFA","CAN","DAN","SWE","NOR","ANZ","JAP","ROK","HOL","ISR","FIN","YUG","SA","ITA"]   (17)
  CountriesPACT   ["RDA","URSS","POL","TCH","CHI","NK","FIN","YUG","SWE"]                                              (9)
  Coalitions      ["EURO","SCAND","CMW","BLUEDRAG","REDDRAG","NSWP","LAND","JUCHE","NORAD","NLGR","FINPOL","YUGVAK"]   (12)
  Nationalities   [0, 1]                     ← 整数口径
```

注意 `SWE` / `FIN` / `YUG` 同时出现在两个阵营表里：它们是可两面结盟的中立国。

### 2.2 映射表：`TDeckAttributes` 单例

```text
#121331  TDeckAttributes
  MapFactionToCountry     {0: [15 项], 1: [8 项]}
  MapFactionToCoalition   {0: [7 项], 1: [4 项]}
  MapCoalitionToCountry   {"EURO": [2], "NSWP": [3], "CMW": [3], "SCAND": [3], ...}
  UnitTypeList / UnitCategoryList / MapUnitCategoryToDate
```

### 2.3 单位上的国家字段

```text
TUniteAuSolDescriptor
  MotherCountry                    TableString   "RDA"        ← 国家代码（真正的国家字段）
  Nationalite                      Int32         1            ← 常量：2,116 个单位全是 1，不是国家
  TextureMotherCountryForInterface TransTableRef TRAN[80] CommonTexture_MotherCountryFlag_SWE
```

实际使用的 23 个代码（按单位数）：

```text
URSS 205, US 173, POL 108, RDA 106, ITA 104, NK 102, CHI 102, TCH 98, YUG 97,
ISR 96, UK 95, SA 93, FR 92, RFA 88, FIN 87, HOL 80, ROK 80, ANZ 73, CAN 71,
SWE 67, JAP 66, DAN 61, NOR 60
```

### 2.4 所以"加一个国家"意味着什么

1. 往 `CountriesNATO` / `CountriesPACT` 加代码字符串；
2. 在 `MapFactionToCountry` / `MapCoalitionToCountry` 里登记；
3. 单位把 `MotherCountry` 设成该代码；
4. 准备国旗贴图（`TextureMotherCountryForInterface` 指向 TRAN 键）和对应 `unites.dic` 条目。

---

## 3. 声音怎么定义

### 3.1 三层

```text
TSoundDescriptor   { Settings_Identifier: TableString, TheSoundStream -> TSoundStream }
TSoundStream       { FileName: TableStringFile "GameData:/Assets/Sons/.../xxx.{ogg|wav|ol}" }
                    ↓ 实际音频（同名，扩展名统一为 .ess）
allplatforms\sound\assets\sons\...\<name>.ess
```

实测样本：

```text
#446 TSoundDescriptor
  Settings_Identifier  "GENERATED_ACKNOW_HQ"
  TheSoundStream    -> TSoundStream #685
#685 TSoundStream
  FileName  "GameData:/Assets/Sons/Generated/Acknows/HQ_Score_VictoryCondition_VictoireMineure_1.ol"
```

映射规则（5,938 条全部可映射，覆盖率 100%）：

```text
GameData:/Assets/Sons/X.{ogg,wav,ol}
  → allplatforms\sound\assets\sons\X.ess          （5,699 条：ogg 5,465 / wav 234）
  → allplatforms\sound\assets\sons\X\<语言>\name.ess （239 条 .ol 占位名，需要语言子目录）
```

`.ol` 不是包里的文件名，是**逻辑名**；它对应的音频按语言分目录：

```text
allplatforms\sound\assets\sons\generated\acknows\fr\hq_score_victorycondition_victoiremineure_1.ess
allplatforms\sound\assets\sons\generated\acknows\ger\...
allplatforms\sound\assets\sons\generated\acknows\us\...
```

### 3.2 谁在"用"声音

```text
TSoundHappening            { SoundDesc -> TSoundDescriptor, SoundDescLR, SoundDescList, ... }
THudSoundDescriptor        { SoundDescriptor -> TSoundDescriptor }
TSoundManager              { SoundDescriptors: List }
TCompositeHappening        ← 由 TDepictionTemplate.Actions 的 {"weapon_effet_tag1","tir","1"} 触发
TMountedWeaponDescriptor   { Ammunition, EffectTag: "weapon_effet_tag1" }   ← 字符串键
```

规模：`TSoundDescriptor` 6,117 个、`TSoundStream` 5,938 个、`TSoundHappening` 225 个。

### 3.3 所以"加一个声音"意味着什么

1. 放一个 `.ess` 到 `allplatforms\sound\assets\sons\...`（按语言子目录）；
2. 新建 `TSoundStream`，`FileName` 写 `GameData:/Assets/Sons/...ol`；
3. 新建 `TSoundDescriptor`，填 `Settings_Identifier` 并指向该 stream；
4. 在事件（`TSoundHappening` / `THudSoundDescriptor`）或 `TDepictionTemplate.Actions` 里引用它。

---

## 4. 单位怎么定义

### 4.1 类：`TUniteAuSolDescriptor`（35 个属性）

```text
#19914  TUniteAuSolDescriptor Unit_T34_85M   (30 properties set)
  DescriptorId                 0x1A           16 字节 ID
  Modules                      List           25 个模块（见 4.2）
  _ShortDatabaseName           "Descriptor_Unit_T34_85M"
  ClassNameForDebug            "Unit_T34_85M"
  Category                     Int32  3
  AcknowUnitType               Int32  22
  Nationalite                  Int32  1
  MotherCountry                "RDA"
  ProductionYear               UInt32 1969
  ProductionPrice              List [15,15,15,15,15]
  MaxDeployableAmount          List [0,24,18,0,0]
  ProductionTime               Int32  10
  CoutEtoile                   Int32  1
  UnitTypeTokens               List [976660035166, 976660060122, 4000399501350027, 4000399303472732]
  UnitMovingType               Int32  5
  VitesseCombat                Float32 2600.0
  NameInMenuToken              LocalisationHash 32280711575
  AliasName                    WideString "KPz T-34/85M"
  TextureForInterface          -> TUIResourceTexture #28613
  TextureMotherCountryForInterface  TRAN[80] CommonTexture_MotherCountryFlag_SWE
  DeathExplosionAmmo           -> TAmmunition #20901
  UpgradeRequire               ...（升级条件）
  ...
```

### 4.2 `Modules`：单位是模块拼出来的

`Modules` 是 **MapList**：键（`TypeUnit`、`CriticModule`、`ApparenceModel` …）→ 值。值有两种形态
（2026-12-18 修正，旧版本这里只写了 TModuleSelector）：

1. **`TModuleSelector`**（20/25 条，多数模块）：

```text
TModuleSelector
  ControllerName  TableString   "WeaponManagerController"     ← 模块种类
  Selection       List          [TModuleSelectorFilter ...]   ← 生效条件（可选）
  Default         ObjectRef     -> 真正的模块描述符（可为空：靠 Selection 条件选）
```

2. **直挂的模块描述符对象本身**（它自带 `ControllerName`）：
   T-34 有 5 条：`TFlagsModuleDescriptor`、`TLinkTeamModuleDescriptor`、
   `TApparenceModelModuleDescriptor`、`TTransportableModuleDescriptor`、`TDebugModuleDescriptor`。

T-34 的 `Modules` 共 25 条 = 20 个 selector + 5 个直挂；`unit_model.import_unit` 会为直挂项标
`"direct": true`。之前导入器只收 TModuleSelector，丢掉过这 5 条（连外观模块一起丢）。

对 2,204 个 `TUniteAuSolDescriptor` 的普查（每单位 24–28 条，平均 25.4）：

```text
全勤 2204：TypeUnit, Flags, CriticalEffect, TargetCoordinator, Position, Inflammable, LinkTeam,
  Experience, CompanyUnit, Visibility, Damage, Halo, MouvementHandler, ScannerConfiguration, Scanner,
  GhostManager, Cadavre, IAStrat, StateEngine, Debug, Selection
2008 WeaponManager / 1832 MainApparence / 1730 Fuel / 1627 Transportable / 489 MissileCarriage /
 372 GroupeCombat / 315 Flare / 287 Transporter / 279 AttacheAeroport / 262 HeliApparence /
 163 CommandManager / 130 TurretSkeleton / 69 ModernWarfareSupply / 69 Capturable
```

T-34 的模块链（节选；完整表见 `UNIT_AUTHORING_GUIDE.md` §3.2）：

```text
TypeUnit          -> TTypeUnitModuleDescriptor        { TypeUnitValue 4, MotherCountry "RDA", Filters ... }
CriticModule      -> TCriticalEffectModuleDescriptor   { EffectsOnFront/Sides/Rear/FromTerrain ... }
MainApparence     -> TApparenceModelModuleDescriptor   { Depiction -> ... }（直挂）
WeaponManager     -> TWeaponManagerModuleDescriptor   { TurretDescriptorList [...] }
Damage            -> TModernWarfareDamageModuleDescriptor
MouvementHandler  -> TMouvementHandlerLandVehicleDescriptor
Fuel / ScannerConfiguration / Scanner / Visibility / Experience / ...
```

### 4.3 条件与升级

`Selection` 里是 `TModuleSelectorFilter`：

```text
TModuleSelectorFilter
  Condition -> TModuleSelectorCondition_ParamEquals_Integer   { ParamId 11, ParamValue 1|2 }
```

**条件词汇是封闭的**（全库只有 6 个条件对象）：

```text
#47302  ParamEquals_Integer(ParamId=11, Value=1)   被 17 个过滤器引用
#47303  ParamEquals_Integer(ParamId=11, Value=2)   被 2,229 个
#47305  OR(#47302, #47303)                          1 个
#94109  OR(AND(#47303, ParamEquals_Boolean(ParamId=23)), #47302)  1 个
```

10,918 个模块选择器里，8,714 个带 1 个过滤器、2,204 个带 2 个。也就是说
"条件"本质上只有一个参数轴（`ParamId=11`，取 1/2，像"升级等级"），
其余组合仅 2 例。`UpgradeRequire` 属性把单位挂到升级链上：
同一个单位图里会同时出现基础和升级后的模块，这也是"单位图里混着别的模型路径"的原因。

### 4.4 单位职能枚举 `TypeUnitValue`

`TTypeUnitModuleDescriptor` 的 `TypeUnitHintToken` 是 `LocalisationHash`，
查 `.dic` 就得到可读名称——33 个值全部解出：

```text
2 Main Battle Tank      10 Armored Personnel Carrier   22 Self-Propelled Artillery
4 Cavalry Tank          12 Tank Destroyer              23 Multiple Rocket Launcher
7 Armored recon         16 Anti-Tank Team              27 Gunship Helicopter
8 recon                 17 Anti-Aircraft Team          33 Transport Helicopter
1 F.O.B.                20 Engineers Squad             35 Command Helicopter
...（完整表见 SCHEMA_AUDIT.md §1.1）
```

`UnitMovingType`（8 个值）与移动处理器的 `VehicleSubType` **严格配对**，含义确定：

| UnitMovingType | VehicleSubType | 单位数 | 含义 | 例 |
|---|---|---|---|---|
| 1 | 2 | 372 | 步兵 | Rifle Team |
| 2 | 1 | 49 | 轮式（重型/卡车） | M35、BOV、DAF |
| 3 | 1 | 293 | 轮式（轻型/快速） | AML、AR76、UAZ、AMX-10RC |
| 5 | — | 516 | 履带 | T-80U、M1A2、2S19 |
| 6 | — | 541 | 空中 | 固定翼 + 直升机 |
| 7 | 3 | 143 | **两栖轮式** | LAV-25、ASLAV、BRDM-2、OSA |
| 8 | 3 | 258 | **两栖履带** | PT-76、BMP-1、2S1、2S9、BMD |
| 9 | 4 | 32 | 海军 | 导弹艇、护卫舰 |

`VehicleSubType` 口径：1 轮式 / 2 步兵 / 3 两栖 / 4 舰船（5、6 类单位不写该字段）。
验证：PT-76→8、LAV-25→7、T-72→5、M35→2，全部吻合。

`Category`（地面单位 5 个值，建筑另用 8）**部分解出**——按 ack 类型交叉，成员构成很清楚：

```text
1  侦察/支援车辆   Vehicle 104, Reco 90, Transport 70, Command 37, ArtShell 25
2  车辆/空中     AttackHeli 353, Transport 214, Reco 104, Vehicle 63（IFV/APC/侦察车 + 直升机/固定翼，混合组）
3  地面战斗       Tank 268, LiInf 221, ArtShell 79, Reco 65, MissileAA 39
5  防空           MissileAA 90, CanonAA 57
6  后勤           Logistic 47, Transport 16, ArtRckt 14
8  建筑           Building_FOB_*（23 个公司对象）
```

缺口只有一个：**官方枚举名**（游戏里没有对应的字符串表）。
所以先按成员给中文名，标记为 ◐。

### 4.5 语音确认枚举：`AcknowUnitType` / `TypeForAcknow`

`TAcknowUnitDescriptor` 6,580 个，每个 = （国家 × 单位类型 × 动作）→ 一个声音。
`FXName` 指向 `TSoundDescriptor`，再指向 `TSoundStream`，文件名本身就是枚举名：

```text
GameData:/Assets/Sons/Generated/Acknows/TankSelect1_US.ogg
   → 类型 "Tank"，动作 "Select"
```

**`TypeSpecific`（= 单位的 `AcknowUnitType`，26 个值）**：

```text
12 LiInf   15 AirSup   16 Multirole  17 GroundAtk  18 SEAD
22 Tank    23 Vehicle  24 Reco      25 Logistic   26 Command
27 AttackHeli  28 Engineers  29 Transport  30 MissileAA  31 CanonAA
32 ArtShell  33 LiInf  34 SFInf  35 ArtRckt  36 ATInf
37 Logistic  38 Vehicle  39 Tank  40 LiInf  41 Buffalo（UNITA）  42 MissileAA
```

**`Action`（4 个值）**：1 `Move` / 5 `Attack` / 22 `Select` / 23 `Damage`（另有 `Event` 同值，混合）。

**`TypeForAcknow`（8 个值，兵种大组）**：按主导职能命名——

```text
16 Supply Truck | 101 Ground vehicles (APC/IFV/TD) | 105 Aircraft
108 Armor (MBT) | 109 Recon | 119 Artillery | 123 Anti-Aircraft | 125 Infantry
```

> 细节：`AcknowUnitType 27` 在描述符里叫 `AttackHeli`，但单位侧对应的是固定翼飞机
> （Ground Attack / Air Superiority / Multirole），属于数据里复用的命名。

### 4.6 单位标签 `UnitTypeTokens` = 特化（专精）可用性

**结论（2026-12-11 解出）：这 7 个 token 就是牌组的 7 种特化类型**，
单位带哪些 token 决定它能在哪些特化牌组里被选用。军械库只显示带 token 的单位。

数据链：

```text
TShowRoomDeckRuleManager.ModifiersForUnitType   7 项：token -> TDeckRulesModifier
TDeckRulesModifier
  ActivationCost    {工厂: -1}     该特化下这些分区的卡少花 1 点激活
  SlotsAvailable    {工厂: +N}     这些分区的卡位 +N
  ExperienceBonus   {工厂: +N}     这些分区出场的单位初始经验 +N
  Texture / IsNavalDeck
```

对应关系与数值（工厂编号见 §4.7，9=坦克 8=车辆 6=步兵 13=支援 3=后勤 10=侦察 11=直升机 7=空军 12=海军）：

| token | 特化 | 卡位加成 | 经验加成 | 激活费 | 可用单位数 |
|---|---|---|---|---|---|
| `0xE36578B71765C` | **装甲** | 坦克 +4 | 坦克 +2 | 坦克 -1 | 1,526 |
| `0xE3657973CD48B` | **机械化** | 车辆 +4、步兵 +4 | 车辆 +2 | 车辆/步兵 -1 | 1,625 |
| `0xE36579765E` | **摩托化** | 侦察 +2、车辆 +2、步兵 +2 | 三者 +1 | 三者 -1 | 1,699 |
| `0xE36579D7DA` | **支援** | 支援 +4、后勤 +4 | 支援 +1 | 支援/后勤 -1 | 1,618 |
| `0x38D95E68B70B` | **空降** | 直升机 +4、空军 +4、步兵 +4 | 三者 +1 | 三者 -1 | 1,199 |
| `0x38D95E60B823` | **陆战队** | 空军 +2、海军 +3、步兵 +2 | 空军/步兵 +1 | 空军/步兵 -1 | 974 |
| `0x38D95E7524DA` | **海军牌组** | —（`IsNavalDeck=True`） | — | — | 0 |

“装甲特化不能用轮式载具”就是这么来的：轮式车辆（如 `VAB`、`AMX-10 RC`）的
token 里没有 `0xE36578B71765C`（装甲），只有坦克/履带单位有；反过来说，
`M1A2` 只带装甲标签，只有装甲牌组能用它。

- 单位带的个数不等：**0～6 个**，分布 `1:109 · 2:302 · 3:417 · 4:452 · 5:507 · 6:389`；
- **28 个单位没有任何 token**（`Unit_AH1_Cobra`、`Unit_T55AM1`、`Unit_MI24_Hind`、
  `Unit_2eme_REP_FAMAS`、`Unit_HEMTT_E3` 等）→ 不属于任何特化，军械库不显示，
  只作为战役/教程/AI 变体存在（`TAllUnits`、`TUnitSpawnInfos` 里有引用）；
- 组合出 **50 种模式**；23 个 `TUniteDescriptor`（各国 FOB 建筑）各带全部 6 个单位标签；
- `62506243794138`（海军牌组）没有任何单位使用，只在声明和 1 条合法性组合里出现；
- token 仍是构建期 ID（哈希类已全部排除），但语义现在由 `ModifiersForUnitType` 完全确定。

`ValidCombinations` 是 672 条 `TDeckConstraints`：`国家/联盟 × 特化(7+all) × 年代(3+all)`，
决定哪些国家能开哪些特化、哪些年代组合合法。

### 4.7 游戏内兵种分区（实测，2026-12-11）

牌组编辑器（部隊組合 → 建立）的 9 个兵种页签，官方中文名与顺序：

```text
1 後勤   2 步兵   3 支援   4 坦克   5 偵察單位
6 車輛   7 直升機  8 飛機   9 海軍
```

每页 5 个槽位（花費 1/2/2/2/3，飞机页 1/3/4/5），与
`TShowRoomDeckRuleManager.DefaultSlotMatrix` 的 9 个键（Factory 值 3/6/7/8/9/10/11/12/13）
数量一致。

**`Factory` 就是这 9 个生产/兵种分区**（实测确认：坦克页单位全部 `Factory=9`，
后勤类全 `=3`；其余按角色分布对齐）：

| Factory | 页签 | 佐证（主导角色） |
|---|---|---|
| 3 | 後勤 | Command Armor 49 / Command Vehicle 33 / Supply Truck 33（UI 已确认） |
| 6 | 步兵 | Rifle Team 139 / AA Team 49 / Commando 33 / AT Team 29（UI 已确认） |
| 13 | 支援 | AA Missile 94 / SPG 76 / AAA 62 / Mortar 46（UI 已确认：支援页全是 13） |
| 9 | 坦克 | MBT 197 / Cavalry Tank 27（UI 已确认） |
| 10 | 偵察 | Armored recon 106 / Recon Helo 44 / recon 35 / Recon Squad 30（UI 已确认） |
| 8 | 車輛 | APC 120 / Tank Destroyer 90 / IFV 90 / Fire Support 40（UI 已确认） |
| 11 | 直升機 | Transport Helo 72 / Gunship 51 / ATGM Helo 23（UI 已确认） |
| 7 | 空軍 | Ground Attack 88 / AirSup 83 / Multirole 74 / SEAD 19（UI 已确认：A-10/A-4K/A-6 全 7） |
| 12 | 海軍 | 舰船 + 反舰机 + **登陆舰可呼叫的陆战单位**（`transportable` 含 `barge`，1,627 个；见 §4.8） |

注意：单位字段里的 `Category`（1/2/3/5/6 五个值）**不是**这 9 个页签的编号——
它是更粗的分组（5 类），两者成员构成对不上，`Category` 仍待解。

### 4.8 运输 / 登陆系统（实测 + 数据验证）

单位通过两个模块描述运输关系：

```text
TTransportableModuleDescriptor（被运载方）
  Categories                     ["infanterie", "barge"]
  TransportListAvailableForSpawn [-> 具体载具单位…]
  SuppressDamageRatioIfTransporterKilled / TransportedTexture

TTransporterModuleDescriptor（运载方）
  Categories                     ["infanterie"] 或 ["barge"]
  WreckUnload*Bonus
```

`Categories` 是字符串枚举，全游戏只有两个值：

| 类别 | 被运载单位数 | 运载方数 | 含义 |
|---|---|---|---|
| `barge` | 1,627 | 4 | **登陆舰（Barge/LCM）可呼叫**：步战车、主战坦克、指挥车、火炮、步兵等 |
| `infanterie` | 372 | 283 | 可乘 APC/步战车/运输直升机 |

这解释了为什么海軍页里混着陆战单位：它们不是"分类错误"，而是运输逻辑的一部分——
登陆舰（`TTransporter.barge`）可以把这些单位从船上放出来。
`TransportListAvailableForSpawn` 还按国家给出具体载具（如 ANZ 指挥班 → Unimog / ASLAV PC / UH-1H）。

### 4.9 `Category` 字段：社区结论 = 无逻辑的遗留字段

社区手册《Wargame: Red Dragon Internal Mechanics Manual》（作者 ResidentMario，基于
版本 510049986）对 `Category` 的原话：

> Another categorization variable, filled in with a number between 1 and 6. What unit gets
> placed in what category does not appear to follow any logic, and this variable is safe to ignore.

即：取值 1–6，**看不出任何规律，可以直接忽略**。社区导出的单位数据集也直接把这列删掉。
这和我们自己的观察一致：本作 2,204 个地面单位只出现 1/2/3/5/6（没有 4），
成员构成混杂（2 里既有飞机也有步战车），且它既不是页签编号也不是特化标签。

结论：`Category` 是**引擎不使用的遗留字段**，不需要继续解。
（`docs/UNIT_DATABASE.md` 里的 `category_label` 只是我们按成员构成写的描述，不是官方含义。）

参考：
- https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex
- https://github.com/ResidentMario/wargame-data （数据集说明，Category 未收录）
- https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets
  （社区页：7 个特化哈希、Factory 页签、cate A/B/C 年代哈希，与我们的数据 7/7 吻合）

---

## 5. 单位"使用"什么：三条引用链

### 5.1 模型

```text
Unit_T34_85M
  Modules[MainApparence] -> TApparenceModelModuleDescriptor   #28611
    Depiction            -> TTimelyReceiverFactoryCarrier     #41578
      DepictionTemplate  -> TDepictionTemplate                #53658
        DepictionAlternatives: 6 个 TDepictionDescriptor
          SelectorId       "high" / "mid" / "low" / "wreckedhigh" / "wreckedmid" / "wreckedlow"
          MeshDescriptor -> TResourceMultiMaterialMesh        #87908
            UsefulnessMask  262146
            FileName        "GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin"
```

一条单位记录 → 6 种 depiction（3 个 LOD + 3 个残骸）→ 每条指向一个 mesh 资源路径。

**步兵例外**：步兵班没有 `MainApparenceController` 模块，模型挂在
`TGroupeCombatModuleDescriptor.GfxWeaponModels`（`TWeaponModelHolder`）上：

```text
GroupeCombat -> GfxWeaponModels -> TWeaponModelHolder
  GfxWeaponModel           -> 载体 -> depiction -> .../Infanterie/<班>/<班>.Ase2NdfBin
  GfxSecondaryWeaponModel  -> .../<班>_bazooka.Ase2NdfBin
```

所以步兵模型同样是 NDF 里的真实引用，只是入口模块不同（372/372 全部可解）。

### 5.2 武器 → 弹药

```text
TWeaponManagerModuleDescriptor #41579
  TurretDescriptorList [TTurretTwoAxisDescriptor #53659, #53660]
    MountedWeaponDescriptorList [TMountedWeaponDescriptor #70663, #70664]
      Ammunition -> TAmmunition #87905
      EffectTag   "weapon_effet_tag1"
```

`TAmmunition` 有 33 个属性，是"单位实际打出去的东西"：

```text
Puissance 250.0 / PorteeMaximale 130000.0 / TempsEntreDeuxTirs 1.0 /
PhysicalDamages 1.0 / SuppressDamages 100.0 / AngleDispersion 0.005 /
NbrProjectilesSimultanes 1 / NbTirParSalves 1 / SupplyCost 15 /
HitRollRule -> TModernWarfareHitRollRule #94387 / InterfaceWeaponTexture -> #99323
```

### 5.3 界面与名字

```text
TextureForInterface  -> TUIResourceTexture        （卡片/图标贴图）
NameInMenuToken      LocalisationHash 32280711575 -> unites.dic -> "KPz T-34/85M"
UnitTypeTokens       List of u64                  （兵种/类别标签）
```

---

## 6. 规模参考

```text
类 375        属性 1,996       对象 126,019       顶层对象 30,258
对象最多的类：TDepictionDescriptor 15,909 / TModuleSelector 10,918 /
              TResourceMultiMaterialMesh 10,871 / TAcknowUnitDescriptor 6,580 /
              TSoundDescriptor 6,117 / TSoundStream 5,938
```

---

## 7. 怎么自己查

```powershell
$py = "C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"

& $py core\ndf_explore.py classes --filter Sound     # 找类
& $py core\ndf_explore.py props TUniteAuSolDescriptor # 看属性声明
& $py core\ndf_explore.py object Unit_T34_85M --depth 2   # 看实例（引用已解析）
& $py core\ndf_explore.py object 41578 --depth 3          # 按对象 id 看
& $py core\ndf_explore.py class-objs TSoundDescriptor --limit 5
& $py core\ndf_explore.py stats                      # 类/对象规模
```

---

## 8. 审计结果：已解 / 未解

由 `core/schema_audit.py` 自动跑出（4 秒，可重复）：

| 项 | 状态 | 结论 |
|---|---|---|
| 单位职能 `TypeUnitValue` | ✅ | 33 个名称（`.dic`） |
| 弹种 `Arme` | ✅ | 55 个值 → 弹种名（Main Gun / ATGM / SSM …） |
| 模块条件系统 | ✅ | 6 个条件对象、2,248 个过滤器、参数轴 `ParamId 11` |
| 语音枚举 | ✅ | `AcknowUnitType` 26 个类型、`Action` 4 个、`TypeForAcknow` 8 个大组 |
| 声音映射 | ✅ | 5,938 条 100% 映射到 `.ess`；239 条 `.ol` 需语言子目录 |
| TRAN vs `.dic` | ✅ | TRAN = 标识符表（16,219 条，263 个被引用）；人类文本走 `.dic` |
| `.spk` 分类 | ✅ | 11 个 mesh / 4 个 skeleton / 69 个 532 B 占位 |
| `Nationalite` | ✅ | 常量 1，不是国家字段 |
| `UnitMovingType` | ✅ | 与 `VehicleSubType` 配对：1 步兵 / 2 轮式重 / 3 轮式轻 / 5 履带 / 6 空中 / 7 两栖轮 / 8 两栖履带 / 9 海军 |
| `Category` | ✅ 已解（社区确认） | 1–6 的遗留字段，社区手册明确写"看不出规律、可忽略"；不是页签/特化/年代，引擎不使用 |
| `Factory` | ✅ | 9 个生产页签：3 後勤 / 6 步兵 / 13 支援 / 9 坦克 / 10 偵察 / 8 車輛 / 11 直升機 / 7 空軍 / 12 海軍（8 个 UI 直接确认，12 由运输机制解释确认） |
| `TTransportable/Transporter.Categories` | ✅ | 字符串枚举只有 `barge`（登陆舰）/ `infanterie`（乘车/机），见 §4.8 |
| `UnitTypeTokens`（u64） | ✅ 已解 | 7 个 token = 7 种特化（装甲/机械化/摩托化/支援/空降/陆战队/海军牌组），见 §4.6 |
| `DescriptorId`（0x1A，16 字节） | ❓ | 构成未解 |

完整表格：[SCHEMA_AUDIT.md](SCHEMA_AUDIT.md)；原始数据：`data/reports/schema_audit.json`。
