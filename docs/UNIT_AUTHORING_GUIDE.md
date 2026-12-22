# 红龙单位编写手册：从 0 到一个完整单位

> 2026-12-18 · 讲法参照《SAGE 引擎使用教程（简体）》（赛特·亮，绝命时刻/将军）：
> 先换脑子 → 看文件结构 → 拿一个单位从头讲到尾 → 模块手册。
> 数据依据：原版 `everything.ndfbin`（375 类 / 1,996 属性 / 126,019 对象）实测，
> 工具 `core\unit_model.py` / `core\unit_editor.py` / `core\ndf_explore.py` / `core\dict_site.py`。

## 0. 读之前先说明三件事

1. **红龙没有文本数据源码。** 游戏加载的是编译好的**对象图**（二进制）。本手册里的
   "代码块"是把对象图写成人能读的形状（用 `→` 表示引用）；不是游戏里能直接跑的文本。
2. **我们自己的编辑器现在能建模、克隆、改值、校验，还不能导出回 NDF / 写 .dic / 贴图 / 打包。**
   所以"做完进游戏"目前要靠社区工具（WGRD Mod Toolkit + WRG-Patcher，或 rd_mod 的 RDController）。
   本手册讲清"一个完整单位在数据上由什么组成"（这部分已在原版数据里核实），
   以及用我们的工具把它搭出来的步骤；落地环节在第 4.8 节如实说明缺口。
3. 先读过 [GENERALS_TO_RD.md](GENERALS_TO_RD.md) 的对照表更好；这里从头讲。

### 这本手册与 SAGE 教程的对应

| SAGE 教程（绝命时刻） | 本手册（红龙） |
|---|---|
| 引言、入门从绝命时刻开始（引擎/目录/关键 INI） | 第一章、第二章 |
| 建立一个新单位（Object 代码逐段讲） | 第三章、第四章 |
| 常用 Behavior 功能模块详解 | 3.4–3.7 |
| 常用代码编辑详解（CommandButton、Weapon、ArmorSet…） | 3.x 的字段表 + 第 5 章坑 |
| 模型、新阵营 | 3.7 只讲数据挂接；模型制作是另一条线 |

---

## 第一章 换一种脑子：从 `Object … End` 到对象图

### 1.1 一张对照表

| 绝命时刻 / 将军 | 红龙 |
|---|---|
| `.big` 包 | `.dat` 包（EDAT），11 个版本目录叠加 |
| `Data\INI\Object\*.ini` | `NDF_Win.dat` → `pc\ndf\patchable\...\*.ndfbin`；单位全在 `everything.ndfbin` |
| `Object m1a1` … `End` | 一个对象：`class_id + (prop_id, value)* + 0xABABABAB` |
| Object 自己的属性（Tag、造价、视野…） | 同一对象的 props |
| Object 里写 `Module … End` | **模块是独立对象**；单位 `Modules` 表里只放引用或 `TModuleSelector` |
| 另一个 ini 里的 `Weapon 125mmGun … End` | `TAmmunition` 对象（还有 `TMountedWeaponDescriptor` 这一层"挂载"） |
| `Armor … End` | `TBlindageProperties` 里的 4 个 `TArmorDescriptor`（前/侧/后/顶） |
| `End` | `0xABABABAB` 标记；无括号、缩进、注释、include |
| 按名字引用 `"125mmGun"` | `ObjectReference`：对象 id + 类 id（弱类型指针），不是名字 |
| `KindOf = TANK` 之类标签 | 没有标签系统；靠具体模块类和枚举值（`Factory`、`UnitTypeTokens`…） |

### 1.2 红龙的单位长什么样（伪代码）

```text
; 这不是游戏里的代码，是把对象图写成人话
unit Unit_T34_85M : TUniteAuSolDescriptor
    ClassNameForDebug  = "Unit_T34_85M"
    _ShortDatabaseName = "Descriptor_Unit_T34_85M"
    MotherCountry      = "RDA"
    Factory            = 9                 ; 军械库页签：坦克
    ProductionYear     = 1969
    ProductionPrice    = [15, 15, 15, 15, 15]      ; 第 0 项是实际价格，其余占位 15
    MaxPacks           = 2
    MaxDeployableAmount = [0, 24, 18, 0, 0]         ; Rookie/Regular/Veteran/Elite/…
    UnitTypeTokens     = [976660035166, 976660060122, 4000399501350027, 4000399303472732]
    NameInMenuToken    = hash 32280711575
    TextureForInterface → TUIResourceTexture{ FileName = "GameData:/Assets/2D/Interface/Common/UnitsIcons/PACT/T34_85M.png" }
    ...
    Modules = {                            ; MapList：键 → 模块（详见 §3.2）
        "TypeUnit"       -> TModuleSelector { ControllerName = "TypeUnitController"
                                               Default → TTypeUnitModuleDescriptor{...} }
        "ApparenceModel" -> TApparenceModelModuleDescriptor{...}      ; 直挂，没有 selector
        "WeaponManager"  -> TModuleSelector { ControllerName = "WeaponManagerController"
                                               Default → TWeaponManagerModuleDescriptor{...} }
        ...
    }
end
```

### 1.3 四条硬规则（全库实测）

1. **严格 schema**：对象只能带本类声明过的属性。全库 602,046 次属性使用，越界 0 次。
2. **没有继承**：属性在各类分别声明。`MotherCountry` 在 `TUniteAuSolDescriptor`、`TTypeUnitModuleDescriptor` 等类里各写一遍。
3. **实例稀疏**：只写要覆盖默认值的属性。`TUniteAuSolDescriptor` 声明 35 个属性，T-34 写了 30 个（含 `Modules`）。
4. **引用是弱类型指针**：`ObjectReference` = 对象 id + 类 id；语义看"哪个属性指向它"。

### 1.4 六种"标识"，别混

| 形式 | 例子 | 用途 |
|---|---|---|
| `TableString` | `"RDA"`、`"TypeUnitController"` | 名字、代码、枚举字符串 |
| `TableStringFile` | `"GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin"` | 资源路径 |
| `WideString` | `"KPz T-34/85M"` | 内联文本（显示别名） |
| `LocalisationHash` | `32280711575` | 指向 `.dic` 本地化文本 |
| `ObjectReference` | `→ TWeaponManagerModuleDescriptor #41579` | 指向同库对象（本对象 id + 类 id） |
| `TransTableReference` | `TRAN[80] CommonTexture_MotherCountryFlag_SWE` | 指向翻译/贴图表（TRAN） |

---

## 第二章 红龙的包结构

### 2.1 `.dat` 就是 `.big` 的对应物

```text
Data\WarGame\PC\<修订号>\        48574 49125 49964 58710 59095 59638 68335 72352 116084 130278 131544
  NDF_Win.dat     23 MB   2,664 条（基础层）
      pc\ndf\patchable\   2,615 个 .ndfbin   ← 可被补丁覆盖；everything.ndfbin 在这
      pc\ndf\nonpatchable\   49 个 .ndfbin   ← 引导
  ZZ_Win.dat      62.7 MB  本地化 .dic（12 语言×323）、shader、pc\python\ 32 个（.xyz 脚本）
  ZZ_1.dat       674.8 MB  .spk 网格(84)、texturegroup .ndfbin(8,313)、.ppk、.apk 动画、音效
  ZZ_2.dat / ZZ_3a / ZZ_3b / ZZ_4   贴图 .tgv / .ppk
  DataMap.dat      85 MB  map\scenario\ 1,673 个地图剧本
  Data.dat       1,039 MB  视频、字体
```

- **11 个修订目录叠加生效**：同路径以修订号大的为准。补丁层只带变化条目。
- `.dat` 内是前缀树目录 + 文件；`NDF_Win.dat` 里真正定义单位的是一个条目：
  `pc\ndf\patchable\...\everything.ndfbin`（原版解出来约 1.58 MB）。
- **数据没有按"单位/武器/护甲"分文件**——全在这一个对象堆里。按类分家是逻辑上的，不是物理文件。

### 2.2 `everything.ndfbin` 里有什么

```text
CLAS   375 个类名（有实例的 365 个）
PROP   1,996 条属性声明（名字 + 所属类）
STRG   30,362 条字符串
TRAN   16,219 条翻译键
OBJE   126,019 个对象
```

```text
object  := i32 class_id, { u32 prop_id, value }*, 0xABABABAB
value   := 标量 | 字符串 | 引用 | List | MapList | Map | Blob
```

### 2.3 怎么查（不用猜）

```powershell
python core\ndf_explore.py classes --filter Weapon        # 有哪些类
python core\ndf_explore.py props TUniteAuSolDescriptor    # 这个类声明了哪些属性
python core\ndf_explore.py object Unit_T34_85M --depth 1  # 看一个对象
python core\ndf_explore.py find Unit_T34_85M
```

本工作区还准备了：
- `docs\NDF_DATA_GRAMMAR.md`（语法、枚举、条件、特化全解）
- `docs\UNIT_SCHEMA.md`（375 类 / 1,996 属性中文表：类型、使用率、样例、含义）
- `docs\ndf_dict.html`（单文件离线词典，可搜索）
- `docs\GENERALS_TO_RD.md`（一页速查）

---

## 第三章 一个完整单位的解剖（标本：Unit_T34_85M）

> 这一章所有数值都来自原版 `everything.ndfbin`（Build 131544）。

### 3.1 单位对象自己的属性（声明 35 个，T-34 写了 30 个）

**身份 / 调试**（别乱动）

| 属性 | T-34 的值 | 说明 |
|---|---|---|
| `DescriptorId` | (原始 id 字段) | 引擎唯一键，**不要改**；新建对象要由导出器重新生成 |
| `_ShortDatabaseName` | `Descriptor_Unit_T34_85M` | `Descriptor_` 前缀的内部名 |
| `ClassNameForDebug` | `Unit_T34_85M` | 调试名；`ndf_explore` 的 find 用它 |
| `AliasName` | `KPz T-34/85M` | WideString，备用显示别名 |
| `Category` / `PositionInMenu` / `CoutEtoile` | 3 / 1 / 1 | 遗留字段，社区手册说可忽略 |

**形象 / 显示**

| 属性 | T-34 的值 | 说明 |
|---|---|---|
| `NameInMenuToken` | hash `32280711575` | 军械库显示名（→ `unites.dic`） |
| `IconeType` | 1 | 卡片图标类型：1 默认 / 2 火炮与反舰 / 3 防空 |
| `TextureForInterface` | → `TUIResourceTexture`（`UnitsIcons/PACT/T34_85M.png`） | 单位卡图 |
| `TextureMotherCountryForInterface` | TRAN `CommonTexture_MotherCountryFlag_SWE` | 卡上的国旗 |
| `TypeForAcknow` / `AcknowUnitType` | 108 / 22 | 语音兵种分类（旧分类） |

**牌组 / 建造资格**（"能不能被造出来"看这一组）

| 属性 | T-34 的值 | 说明 |
|---|---|---|
| `MotherCountry` | `"RDA"` | 国家缩写 |
| `Factory` | 9 | 军械库页签：3 后勤 / 6 步兵 / 7 空军 / 8 车辆 / 9 坦克 / 10 侦察 / 11 直升机 / 12 海军 / 13 支援 |
| `ProductionYear` | 1969 | 卡片年份（年代筛选） |
| `ProductionTime` | 10 | 出场时间（秒） |
| `ProductionPrice` | `[15,15,15,15,15]` | 价格列表，**第 0 项是实际价格** |
| `MaxPacks` | 2 | 每张卡最多几份 |
| `MaxDeployableAmount` | `[0,24,18,0,0]` | 各经验等级可部署数量（Rookie→Elite） |
| `ShowInMenu` | `[true,true,true,true,true]` | 是否显示（五档） |
| `UnitTypeTokens` | 4 个 hash | 特化可用性标签（7 种特殊化之一组；见 NDF_DATA_GRAMMAR §4.6） |
| `Nationalite` | 1 | 阵营常量：NATO 空 / PACT = 1 |

**机动相关（单位对象上的）**

| 属性 | T-34 的值 | 说明 |
|---|---|---|
| `UnitMovingType` | 5 | 移动方式：1 步兵 / 2 轮式重 / 3 轮式轻 / 5 履带 / 6 空中 / 7 两栖轮 / 8 两栖履带 / 9 舰船… |
| `StickToGround` / `ManageUnitOrientation` | true / true | 地面单位 / 可否 Shift 拖拽定向 |
| `VitesseCombat` | 2600.0 | 战斗速度（engine 值） |
| `HitRollSizeModifier` | 0.05 | 体积对命中的修正 |
| `DeathExplosionAmmo` | → `TAmmunition #20901` | 死亡爆炸引用的弹药 |

> 完整 35 个 + 2000 多个其他属性去 `docs\UNIT_SCHEMA.md` 或 `docs\ndf_dict.html` 搜。

### 3.2 模块表：T-34 的 25 条（`Modules` 是 MapList：键 → 值）

值的形态有两种：**TModuleSelector**（含 `ControllerName` / `Default` / `Selection`）
或 **直接一个模块描述符对象**（它自己带 `ControllerName`）。实现类共 22 种，见下表。

| # | 键（MapList key） | ControllerName | 实现类 | 形态 | 作用 |
|---|---|---|---|---|---|
| 1 | TypeUnit | TypeUnitController | `TTypeUnitModuleDescriptor` | selector | 类型 / 牌组筛选 / 名称 / 职能 |
| 2 | Flags | FlagsController | `TFlagsModuleDescriptor` | **直挂** | 初始 flag 位集合 |
| 3 | CriticModule | CriticalEffectController | `TCriticalEffectModuleDescriptor` | selector | 致命伤：受击方向 / 地形 → 减益列表 |
| 4 | TargetCoordinatorModule | TargetCoordinatorController | `TTargetCoordinatorModuleDescriptor` | selector | 目标协调 |
| 5 | Position | PositionController | `TPositionModuleDescriptor` | selector | 位置 |
| 6 | Inflammable | InflammableController | `TInflammableModuleDescriptor` | selector | 燃烧 |
| 7 | LinkTeam | LinkTeamController | `TLinkTeamModuleDescriptor` | **直挂** | 编队链接 |
| 8 | Experience | ExperienceController | `TModernWarfareExperienceModuleDescriptor` | selector | 经验获取 |
| 9 | CompanyUnit | CompanyUnitController | `TCompanyUnitModuleDescriptor` | selector | 班组 / 编制 |
| 10 | Visibility | VisibilityController | `TVisibilityModuleDescriptor` | selector | 隐蔽值 |
| 11 | ApparenceModel | MainApparenceController | `TApparenceModelModuleDescriptor` | **直挂** | 外观（模型 LOD、动作语句） |
| 12 | WeaponManager | WeaponManagerController | `TWeaponManagerModuleDescriptor` | selector | 武器管理器（炮塔/挂载/弹药） |
| 13 | Damage | DamageController | `TModernWarfareDamageModuleDescriptor` | selector | 生命 / 护甲 / 压制 / 士气 |
| 14 | Halo | HaloController | `THaloModuleDescriptor` | selector | 光环（选中圈等） |
| 15 | MouvementHandler | MouvementHandlerController | `TMouvementHandlerLandVehicleDescriptor` | selector | 移动（速度/加速/转向） |
| 16 | Fuel | FuelController | `TFuelModuleDescriptor` | selector | 燃料 |
| 17 | ScannerConfiguration | ScannerConfigurationController | `TScannerConfigurationDescriptor` | selector | 观瞄 / 探测范围 / 光学强度 |
| 18 | Scanner | ScannerController | `TModernWarfareScannerModuleDescriptor` | selector | 侦测规则 |
| 19 | Transportable | TransportableController | `TTransportableModuleDescriptor` | **直挂** | 可被运输（类别/载具列表） |
| 20 | GhostManager | GhostManagerController | selector → `TGhostManagerDescriptor`（**条件**） | selector | 无 Default；`Selection` 条件选中才用 |
| 21 | Cadavre | CadavreController | selector → `TModernWarfareCadavreModuleDescriptor`（条件） | selector | 同上，残骸 |
| 22 | IAStratModule | IAStratController | `TIAStratModuleDescriptor` | selector | AI 战略 |
| 23 | StateEngine | StateEngineController | `TStateEngineModuleDescriptor` | selector | 状态机 |
| 24 | Debug | DebugController | `TDebugModuleDescriptor` | **直挂** | 调试 |
| 25 | Selection | SelectionController | `TSelectionModuleDescriptor` | selector | 选中 |

**20 条 TModuleSelector + 5 条直挂 = 25 条**。之前工具只显示了 20 条，是因为旧导入器丢弃了直挂项
（已修：`unit_model.import_unit` 现在会为直挂项生成 `"direct": true` 的模块表项）。
**外观（第 11 条）正是被丢掉的 5 条之一**——没有它就没有模型、也没有开火动作。

### 3.3 哪些模块是"必需"的（全库 2,204 个 TUniteAuSolDescriptor 普查）

每个单位有 24–28 条模块表项，平均 25.4。出现次数：

| 出现于单位数 | ControllerName |
|---|---|
| **2204（全部）** | TypeUnit, Flags, CriticalEffect, TargetCoordinator, Position, Inflammable, LinkTeam, Experience, CompanyUnit, Visibility, Damage, Halo, MouvementHandler, ScannerConfiguration, Scanner, GhostManager, Cadavre, IAStrat, StateEngine, Debug, Selection |
| 2008 | WeaponManager（没武器的不挂） |
| 1832 | MainApparence（无外观的） |
| 1730 | Fuel |
| 1627 | Transportable |
| 489 | MissileCarriage |
| 372 | GroupeCombat |
| 315 | Flare |
| 287 | Transporter |
| 279 | AttacheAeroport |
| 262 | HeliApparence |
| 163 | CommandManager |
| 130 | TurretSkeleton |
| 69 | ModernWarfareSupply / Capturable |

所以"完整"的地面单位 ≈ 那 21 个全勤模块 + 武器（有武器时）+ 外观 + 燃料（有油时）+ 其它按需。
这是**数据普查**的结论，不是引擎硬性要求；最少 24 条说明核心骨架很稳定。

### 3.4 武器链（`TWeaponManagerModuleDescriptor` 往下四层）

```text
TWeaponManagerModuleDescriptor  tweaponmanagermoduledescriptor_41579   (6 个声明 / 写了 5)
  ControllerName       "WeaponManagerController"
  _ShortDatabaseName   "WeaponDescriptor_Unit_T34_85M"
  TurretDescriptorList [→ tturrettwoaxisdescriptor_53659, → …_53660]    ; 两座炮塔
  Salves               [38, 10, -1, -1, …]      ; 每类弹药的显示基数；-1 = 无
  SalvoIsMainSalvo     [false, false, false, false]

TTurretTwoAxisDescriptor  tturrettwoaxisdescriptor_53659   (13 个属性)
  Tag "tourelle1"  TagIndex 1  NbFX 1
  VitesseRotation       0.5235988     ; 弧度/秒 → 30°/s
  AngleRotationMax      6.283185      ; 360°
  AngleRotationMinPitch -0.174533     ; -10°
  AngleRotationMaxPitch  0.436332     ; +25°
  MountedWeaponDescriptorList [→ tmountedweapondescriptor_70663, → …70664]
  UnitIdleManagerDescriptor   → tunitidlemanagerwatchforwarddescriptor_59092

TMountedWeaponDescriptor  tmountedweapondescriptor_70663   (7 个属性)
  Ammunition  → tammunition_87905
  EffectTag   "weapon_effet_tag1"    ; ← 必须和外观 Actions 的键对应（§3.7）
  （其余：TirEnMouvement 行进间射击、SalvoStockIndex、SalvoStockIndex_ForInterface、
    AnimateOnlyOneSoldier、TirContinu）

TAmmunition  tammunition_87905   (62 个声明 / 写了 33)
  Arme 44                    ; 伤害类型码：AP 5–34、HEAT 35–64、HE 3、机枪 1
  PhysicalDamages 1.0        ; 威力
  PorteeMaximale 130000.0    ; 原始射程；÷74.2857 ≈ 1750 m
  TempsEntreDeuxTirs 1.0     ; 两发间隔（秒）
  TempsEntreDeuxSalves 10.0  ; 两轮齐射间隔
  NbTirParSalves 1  NbrProjectilesSimultanes 1
  TempsDeVisee 1.0           ; 瞄准时间
  AngleDispersion 0.005      ; 散布
  SuppressDamages 100.0  RadiusSplashSuppressDamages 11050.0  RayonPinned 2080.0
  RadiusSplashPhysicalDamages 130.0
  SupplyCost 15              ; 补给消耗
  Level 2                    ; 等级
  HitRollRule → tmodernwarfarehitrollrule_94387     ; 命中/暴击规则
  InterfaceWeaponTexture → tuiresourcetexture_99323 ; 武器图标（Canon_AP_85mm_S53.png）
  …
```

**要点**

- "武器"不是一段代码：是 **挂载（TMountedWeaponDescriptor） → 弹药（TAmmunition）** 两层对象。
  一个弹药对象可以被多个挂载共享；所以**改之前先 `clone-module`**。
- `TAmmunition` 里同时有射程/射速/威力/命中规则——没有单独的 `Weapon` 类。
- `Arme` 的编码（社区 rd_mod 文档）：AP 5–34 → 穿甲等级 = 码−4；HEAT 35–64 → 码−34；HE=3；重机枪=1。
- 显示换算（WGRD Mod Toolkit 文档）：距离 `米 = 原始值 ÷ 74.2857`；速度 `km/h = 原始值 ÷ 52`；
  角度 `度 = 弧度 × 180/π`；速度、加速度等换算同理。
- 想换武器：`clone-module` 克隆弹药和挂载 → `set` `Ammunition` → 需要的话 `set` 炮塔的
  `MountedWeaponDescriptorList` → 克隆武器管理器 → `link <单位> WeaponManagerController <新管理器>`。

### 3.5 伤害与护甲

```text
TModernWarfareDamageModuleDescriptor  …_34656   (6 属性)
  MaxDamages 10.0  MaxHPForHUD 10  Experience "Experience"  AutoOrientation true
  CommonDamageDescriptor → tmodernwarfarecommondamagedescriptor_47511
      MaxSuppressionDamages 800.0
      PaliersPhysicalDamages   [0.0, 0.5, 0.75]          ; 生命档位
      PaliersSuppressDamages   [0.0, 0.25, 0.5, 0.75]
      StunDamagesToGetStunned 300.0   StunDamagesRegen 5.0  …
      BlindageProperties → tblindageproperties_59365
          ArmorDescriptorFront → tarmordescriptor_81262 { Name: hash; BaseBlindage: 7 }
          ArmorDescriptorSides → tarmordescriptor_81198
          ArmorDescriptorRear  → tarmordescriptor_81199
          ArmorDescriptorTop   → tarmordescriptor_81199
      PhysicalDamagesEffects  [→ TPhysicalDamagesEffects …]      ; 掉血触发的减益
      SuppressDamagesEffects  [→ TSuppressDamagesEffects …]      ; 压制触发的减益
      TestMoralRollRule → TModernWarfareTestMoralRollRule …
      …
```

- **护甲就是 4 个 `TArmorDescriptor` 对象**（`Name` + `BaseBlindage`），没有 `Armor.ini` 里的全局护甲表。
- 生命 = `MaxDamages`；HUD 显示血 = `MaxHPForHUD`。
- 具体公式（伤害/压制/士气/经验）看 `WGRD Mod Toolkit` 文档的 units.md；我们数据表只有字段含义。

### 3.6 其余模块一句话 + 关键字段（T-34 实值）

| 模块 | 关键字段（T-34） |
|---|---|
| `TMouvementHandlerLandVehicleDescriptor` | `Maxspeed 2600`（→50 km/h）、`SpeedBonusOnRoad 1.2`（公路 = 基速×2.2）、`TempsDemiTour 5.0`、`MaxAcceleration 1300`、`MaxDeceleration 2600`、`CriticalEffectModule → 同单位致命伤模块` |
| `TFuelModuleDescriptor` | `FuelCapacity 550`、`FuelMoveDuration 400` |
| `TScannerConfigurationDescriptor` | `PorteeVision 260000`（≈3500 m）、`DetectionTBA 364000`、`OpticalStrength 40`、`OpticalStrengthAltitude 20`、`SpecializedOpticalStrengths {6:40}`、`SpecializedDetections {4:416000, 6:1040000}`、`UnitType 1` |
| `TModernWarfareScannerModuleDescriptor` | `VisibilityRollRule → TModernWarfareVisibilityRollRule`（可见性掷骰规则，下面挂多个规则对象） |
| `TVisibilityModuleDescriptor` | `UnitStealthBonus 1.0` |
| `TModernWarfareExperienceModuleDescriptor` | `CanWinExperience true`、`ExperienceGainBySecond 0.1`、`KillExperienceBonus 2.5` |
| `TCriticalEffectModuleDescriptor` | `EffectsOnFront / EffectsOnSides / EffectsOnRear / EffectsFromTerrain` 各是一串 `TCriticalEffect_*`（ReduceSpeed、LoseFuel、DisableShoot…）、`Bounds {1:10}`、`TerrainCriticalEffectTimer 5.0` |
| `TTypeUnitModuleDescriptor` | `MotherCountry "RDA"`、`NameInMenuToken hash 32280711575`、`TypeUnitValue 4`、`TypeUnitHintToken hash`、`GenerateName true`、`Filters`（4 轴筛选 MapList）、`UnitInfoJaugeType 2` |
| `THaloModuleDescriptor` | `Depiction → TTimelyReceiverFactoryCarrier`（选中/残骸等光环外观） |

### 3.7 外观、模型、卡图，和"开火语句"

这条链最能说明红龙"模块与模块之间是引用"：

```text
MainApparenceController（直挂） TApparenceModelModuleDescriptor  …_28611
  ControllerName "MainApparenceController"
  Depiction → ttimelyreceiverfactorycarrier_41578
      DepictionTemplate → tdepictiontemplate_53658
          DepictionAlternatives [   ← LOD / 战损：SelectorId → mesh
              high  → TResourceMultiMaterialMesh: GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin
              mid   → …/T-34_MID/T-34_MID.Ase2NdfBin
              low   → …/LODS/T-34_LOW.Ase2NdfBin
              wreckedhigh / wreckedmid / wreckedlow → …
          ]
          Operators [8 个：炮塔/姿态等骨骼驱动]
          Selector → TWreckageAndLodSelector
          Actions {                                   ← **武器开火的"语句"就挂在这**
              [weapon_effet_tag1, tir, 1]     → TCompositeHappening …   ; 主炮开火
              [weapon_effet_tag2, tir, 1]     → TCompositeHappening …   ; 并列机枪开火
              [weapon_effet_tag3, tir_c, 1]   → TCompositeHappening …
              [Fx_Cadavre_OnCrash]            → TSequencingActionHappening …  ; 残骸
              [fx_deplacement]                → TSequencingActionHappening …  ; 移动烟尘
              …
          }
      DepictionDescriptor (high) → MeshDescriptor → TResourceMultiMaterialMesh {FileName …}
  PickableObject true   GameplayBBoxBoneName "Chassis"
```

- **挂载的 `EffectTag` 就是 `Actions` 的键的第一段。** T-34 主炮的 `EffectTag = "weapon_effet_tag1"`，
  对应 `Actions` 里的 `[weapon_effet_tag1, tir, 1] → TCompositeHappening`（一串 `TActionCall`、
  `NamedParams`（parPower / parShotCount / …）、`TPinnableValue` 等）。
  这就是 rd_mod 文档说的"新增跨类型武器不会自动补齐射击动作"的那部分数据——你要新 `EffectTag`，
  得在 `Actions` 里补对应的 happening 链（见 `docs/SCRIPTING.md`、`docs/SCRIPT_DSL.md`）。
- 模型文件本体在 `mesh_all.spk` 的 `assets\3d\units\...\*.ase2ndfbin`，由 `TResourceMultiMaterialMesh.FileName` 引用。
  模型导入/导出是另一条线（WGRD Mod Toolkit 的 FBX；或 red-dragon-modkit）。
- 卡图 = 单位的 `TextureForInterface` → `TUIResourceTexture { FileName: GameData:/Assets/2D/Interface/Common/UnitsIcons/PACT/T34_85M.png }`。

### 3.8 名字与本地化

- 军械库显示名：单位 `NameInMenuToken = LocalisationHash 32280711575`。
- 它在 `pc\localisation\<lang>\localisation\unites.dic`（TRAD 表：`{u64 hash, u32 offset, u32 length}` + UTF-16）里
  对应 `"KPz T-34/85M"`；共 12 种语言各一份。
- `TTypeUnitModuleDescriptor.NameInMenuToken` 是游戏内显示名（99% 有值）。
- 新建单位如果**沿用旧 token**，名字还是旧的；要换新名字，得往 12 份 `.dic` 里写新 hash 条目
  （rd_mod 的编辑器会写；我们的编辑器目前不写）。
- `AliasName` 只是 WideString 备用名，不是主要显示名。

---

## 第四章 手把手：从 0 做出 `Unit_GuideTank`

> 所有命令在工作区根目录 `D:\DeepSeek Harnees\WarGame Red Dragon\` 执行。
> 默认项目 `data\editor\project.json`（已导入全量 T-34：1 单位 / 206 个模块对象 / 25 条模块表项）。
> 重新开始：删掉 project.json 再 `python core\unit_editor.py import-unit Unit_T34_85M`。
> **PowerShell 里 `@xxx` 开头的值要加单引号**（否则 `@` 被当成数组展开）：`set g_gun Ammunition '@g_ammo'`。

### 4.1 先备份、确认原版

```powershell
python core\restore_orig.py            # 原版恢复/校验工具（只读检查）
```

本手册到 4.7 为止**不改游戏安装目录**，只在 `data\editor\project.json` 里做设计。

### 4.2 第一步：克隆一个底稿（相当于复制 Object 再改名）

```powershell
python core\unit_editor.py new-unit Unit_GuideTank --clone Unit_T34_85M
```

"从 0"不是从空白类开始——一个地面单位要 25 条模块表项、206 个对象；从原版找一个最接近的单位克隆，
再改差异，才是正常做法（和绝命时刻复制 `MTNK` 段一样）。

### 4.3 第二步：改它自己的属性（身份 / 牌组）

```powershell
python core\unit_editor.py set unit:Unit_GuideTank ClassNameForDebug str:Unit_GuideTank
python core\unit_editor.py set unit:Unit_GuideTank _ShortDatabaseName str:Descriptor_Unit_GuideTank
python core\unit_editor.py set unit:Unit_GuideTank ProductionYear 1975
python core\unit_editor.py set unit:Unit_GuideTank ProductionPrice nums:35,15,15,15,15
python core\unit_editor.py set unit:Unit_GuideTank MaxPacks 3
python core\unit_editor.py set unit:Unit_GuideTank MaxDeployableAmount nums:0,20,15,0,0
```

想改国家 / 页签 / 特化（示例，按需）：

```powershell
python core\unit_editor.py set unit:Unit_GuideTank MotherCountry str:RDA
python core\unit_editor.py set unit:Unit_GuideTank Factory 9
python core\unit_editor.py set unit:Unit_GuideTank UnitTypeTokens 'json:[{"$hash":976660035166}]'
```

> `UnitTypeTokens` 的 hash 是 7 种特化标签（NDF_DATA_GRAMMAR §4.6）；
> `MotherCountry` 是 TableString（`str:RDA`），别写裸数字。
> `ProductionPrice` 是 5 元列表，**第 0 项才是价格**，其余写 15 占位。

`set` 的值语法：`str:…` / `hash:…` / `tran:…` / `@模块id` / `~外部单位` /
`refs:a,b`（引用列表） / `nums:1,2`（数字列表） / `json:…`（原样 JSON）；纯数字自动成数。

### 4.4 第三步：克隆一条自己的武器链，并接回单位

```powershell
# 弹药（从 T-34 主炮的弹药克隆，33 个属性一起带走）
python core\unit_editor.py clone-module tammunition_87905 --id g_ammo
python core\unit_editor.py set g_ammo PhysicalDamages 1.2
python core\unit_editor.py set g_ammo PorteeMaximale 140000

# 挂载（Ammunition 指向新弹药）
python core\unit_editor.py clone-module tmountedweapondescriptor_70663 --id g_gun
python core\unit_editor.py set g_gun Ammunition '@g_ammo'

# 炮塔（只留一个挂载；想保留并列机枪就写 refs:g_gun,tmountedweapondescriptor_70664）
python core\unit_editor.py clone-module tturrettwoaxisdescriptor_53659 --id g_turret
python core\unit_editor.py set g_turret MountedWeaponDescriptorList refs:g_gun

# 武器管理器（指向新炮塔）→ 挂到单位
python core\unit_editor.py clone-module tweaponmanagermoduledescriptor_41579 --id g_wm
python core\unit_editor.py set g_wm TurretDescriptorList refs:g_turret
python core\unit_editor.py link Unit_GuideTank WeaponManagerController g_wm
```

改完可以看：

```powershell
python core\unit_editor.py tree Unit_GuideTank
python core\unit_editor.py show g_ammo
```

`EffectTag` 沿用了 `"weapon_effet_tag1"`，所以外观 `Actions` 里主炮开火那一条还能对上；
如果你把 `g_gun.EffectTag` 改成新值，就要在 `TDepictionTemplate.Actions` 里补一条同名的 happening，
否则开火没有特效/动画。`Salves` 等其它字段原样继承。

### 4.5 第四步：外观（模型）

`Unit_GuideTank` 的 `MainApparenceController` 仍指向 T-34 的 `TApparenceModelModuleDescriptor`
（模型 T-34.Ase2NdfBin）。要换成别的模型，需要另建一整套 `TApparenceModelModuleDescriptor →
TTimelyReceiverFactoryCarrier → TDepictionTemplate → TDepictionDescriptor → TResourceMultiMaterialMesh`
（以及 Actions、Operators），这是 **模型/资源线** 的活：

- 现成工具：WGRD Mod Toolkit 的 Showroom（导入 FBX / 贴图 / 单位图标，Repack）；
- 或者 red-dragon-modkit 的新路径 / TGV / PPK 实验；
- 只改数值不动外观时，**本手册的流程不需要动模型**。

### 4.6 第五步：验证

```powershell
python core\unit_editor.py check
```

预期（在本手册的默认项目上实测）：

```text
units:2 modules:210
errors: 0  warnings: 4
  W unit Unit_T34_85M: 模块 GhostManagerController 没有默认模块（Unset）
  W unit Unit_T34_85M: 模块 CadavreController 没有默认模块（Unset）
  W unit Unit_GuideTank: 模块 GhostManagerController 没有默认模块（Unset）
  W unit Unit_GuideTank: 模块 CadavreController 没有默认模块（Unset）
```

- `errors: 0` 才放心；`warnings` 里 **未声明属性**、**控制器重复** 这类要当错误看。
- 那 4 条 Unset 是原版就有的（GhostManager / Cadavre 没有 `Default`，
  只在 `Selection` 条件命中时才用 `TGhostManagerDescriptor` / `TModernWarfareCadavreModuleDescriptor`），**正常**。
- 也可用网页编辑器 `python core\editor_server.py`（http://127.0.0.1:8765/）点点看。

### 4.7 第六步：名字 / 卡图 / 让它在军械库出现

- **出现**：`MotherCountry`、`Factory`、`ProductionYear`、`MaxDeployableAmount`、`MaxPacks`、
  `UnitTypeTokens`、`ShowInMenu` 都在单位对象上（§3.1）；`TTypeUnitModuleDescriptor` 里还有同名/相关字段
  （`NameInMenuToken`、`TypeUnitValue`、`Filters`）——克隆来的值仍指向 T-34 的筛选。
- **名字**：`NameInMenuToken` 还是 `32280711575`（"KPz T-34/85M"）。换新名要写 `unites.dic`（12 语言）。
  暂时沿用旧名只是权宜。
- **卡图**：`TextureForInterface` 仍指 T-34 的 `UnitsIcons/PACT/T34_85M.png`。换图要新 `TUIResourceTexture` 资源
  （Toolkit 的 unit-icon 教程/rd_mod 的立绘流程）。

### 4.8 最后一步：落地（当前缺口，如实说明）

**我们现在还做不到**：把 `data\editor\project.json` 导出成 `.ndfbin`、写 `.dic`、换图、打进 `.dat`。
所以上面做出的是"**设计 + 校验通过的单位**"，还不是能进游戏的 Mod。要真正进游戏有两条路：

1. 等/做导出器：把对象写回 `everything.ndfbin`（新对象要新的 `DescriptorId`）、处理字典/贴图/打包
   （学 rd_mod 的 build_release / Toolkit 的 Repack）；这是 `PROJECT_STATUS.md` 的待办；
2. 现阶段用社区工具（WGRD Mod Toolkit / rd_mod 编辑器）在游戏数据上做同样的编辑。

---

## 第五章 从 SAGE 过来容易踩的坑

1. **没有"内联模块体"**：单位里只放引用/selector；模块体在外面。改单位里的字段改不到模块对象。
2. **共享对象**：同一个 `TAmmunition` / 模块对象可被多个单位引用。直接改 = 连带改一片；
   先 `clone-module` 再改（本手册第四步就是这么做的）。
3. **直挂模块**（Flags / LinkTeam / ApparenceModel / Transportable / Debug）没有 `TModuleSelector`，
   别以为它们"不存在"；旧的导入器就丢过这 5 条。
4. **`Default` 为空 ≠ 没模块**：GhostManager / Cadavre 有 `Selection`（条件 → 描述符）。
5. **Unset ≠ 0**：未设置和设成 0/False 是两回事；`check` 的 Unset 警告要看清是哪条。
6. **`DescriptorId` 不要复制/修改**：新建对象必须新生成（导出器的事）。
7. **没有属性继承、没有注释、没有 include**；属性名拼错 `check` 只给 warning（"未声明属性"），
   别放过那种 warning。
8. **新增挂载要补 Actions**：`EffectTag` 与 `TDepictionTemplate.Actions` 的键对应；
   新 `EffectTag` 没补 → 没开火特效/动画（§3.7）。
9. **名字不是自动的**：`NameInMenuToken` 是 `.dic` 的 hash；不同步写字典就还是旧名。
10. **数值有换算**：距离 ÷74.2857 = 米；速度 ÷52 = km/h；角度弧度→度；价格看 `ProductionPrice[0]`。

## 第六章 完整单位检查清单

- [ ] 单位对象：`ClassNameForDebug` / `_ShortDatabaseName` / `MotherCountry` 等身份字段
- [ ] `Factory`、`ProductionYear`、`ProductionPrice`、`MaxPacks`、`MaxDeployableAmount`、`ShowInMenu`、`UnitTypeTokens`
- [ ] 21 个全勤模块表项都在（§3.3）——用 `tree` 核对
- [ ] 有武器：`WeaponManager → Turret → Mounted → Ammunition`；`EffectTag` 能在外观 `Actions` 找到
- [ ] `Damage` 模块 + `BlindageProperties` 四个 `TArmorDescriptor`
- [ ] 移动 / 燃料 / 扫描 / 隐蔽 / 经验按单位类型配好
- [ ] 外观：`MainApparenceController` 的 `Depiction` 能走到 LOD mesh；`Actions` 有开火链
- [ ] 名字 token 指向想要的 `.dic` 条目；卡图 `TextureForInterface` 正确
- [ ] `python core\unit_editor.py check` → `errors: 0`，逐条读 warnings
- [ ] 导出 NDF / 字典 / 贴图 / 打包 / 注入 —— **待做（见 4.8）**

---

## 附录 A：工具速查

| 命令 | 作用 |
|---|---|
| `python core\unit_editor.py import-unit <Unit_X>` | 从原版导入单位整图（递归引用） |
| `python core\unit_editor.py list --units` / `--modules --class T…` | 列单位 / 按类列模块 |
| `python core\unit_editor.py tree <单位>` | 看模块链（只显示 controller 一条线） |
| `python core\unit_editor.py show <目标>` | 看模块/单位属性与值 |
| `python core\unit_editor.py new-unit <名> [--clone 源]` | 新建/克隆单位 |
| `python core\unit_editor.py new-module <类> [--id ID] [--prop k=v]` | 从零建模块 |
| `python core\unit_editor.py clone-module <源> [--id ID]` | 深拷贝一个模块（改前克隆用） |
| `python core\unit_editor.py link <单位> <Controller> <模块>` / `unlink` | 挂/摘模块表项 |
| `python core\unit_editor.py set <目标> <属性> <值>` / `rm-prop` | 改/删属性 |
| `python core\unit_editor.py del-module <id>` | 删模块（不自动清引用，之后 `check` 会报） |
| `python core\unit_editor.py check` | 类/属性/类型/引用/环校验 |
| `python core\editor_server.py` | 网页编辑器（默认 http://127.0.0.1:8765/） |
| `python core\ndf_explore.py …` | 原版对象浏览器 |
| `python core\dict_site.py` | 生成/更新 `docs\ndf_dict.html` 字段词典 |

## 附录 B：术语

- **NDF**：红龙的数据语言/对象库（`*.ndfbin`，容器 EUG0/CNDF）。
- **object**：`class_id` + 属性列表 + `0xABABABAB`。
- **TModuleSelector**：`{ControllerName, Selection, Default}` 的模块选择器记录。
- **ObjectReference**：8 字节 `(对象 id, 类 id)` 的弱类型引用。
- **DescriptorId**：对象的引擎唯一键（64 位）。
- **LocalisationHash**：`.dic` 文本表的 64 位 key。
- **TUniteAuSolDescriptor**：地面单位类（2,204 个实例）；`TUniteDescriptor`（2,641）是公司/建筑/列表等。
- **Template 里的 Actions**：以字符串元组为键的 `TCompositeHappening`/`TSequencingActionHappening` 映射——
  单位数据与"语句层"的接口。

## 附录 C：参考资料

- 本工作区：[PACKAGE_STRUCTURE.md](PACKAGE_STRUCTURE.md)、[NDF_DATA_GRAMMAR.md](NDF_DATA_GRAMMAR.md)、
  [SCRIPTING.md](SCRIPTING.md)、[SCRIPT_DSL.md](SCRIPT_DSL.md)、[GENERALS_TO_RD.md](GENERALS_TO_RD.md)、
  [UNIT_SCHEMA.md](UNIT_SCHEMA.md)、[UNIT_EDITOR.md](UNIT_EDITOR.md)
- 社区：WGRD Mod Toolkit 文档（units / weapons / visuals / tutorials）、rd_mod 的 `development/docs/DATA_MODEL.md`、
  `development/tools/editor/README.md`、`ARSENAL.md`
- 原始教程：《SAGE引擎使用教程(简体).doc》（赛特·亮）——本手册的讲法参照
