# TWorldInterface · 世界界面（全局 UI / 世界服务聚合根）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-worldinterface` · 状态 **needs_test** · 置信度 **确定**（结构/计数/引用/字段；运行期未测）
> 机器可读版：[`data/modules/deep/TWorldInterface.json`](../../../data/modules/deep/TWorldInterface.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`（batch47）
> 数据：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`（126,019 个对象 / 375 类 / 30,362 STRG / 16,219 TRAN / 30,258 top / 328 IMPR slot·13,043 条 import 引用 / 385,812 个 ObjectReference 槽位）+ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`；32 位 PE，ImageBase 0x400000）。**未启动游戏、未改 NDF；脚本只在 `%TEMP%`。**

## 0. 一句话

**`TWorldInterface` 是《红龙》全局世界/界面的总根**：全库唯一实例 `#115030`（class_id 297，top=True，**0 ObjectReference 入边**，EXPR `$/GFX/Everything/WorldInterface`），17 个声明属性全填——11 个 ObjectReference（辅助可见性、可见距离档、光标 GFX×2、路径绘制、反馈文字、选择/生产反馈、脚本区管理器、HUD 声音管理器、全局声音/音乐开关）+ 3 个单条目 Map（受伤 / HQ 确认 / 阵亡的反馈 FX）+ 2 个 IMPR import（3D 世界、位置事件管理器）+ 1 个 Bool（`PlayEventMessageSounds=True`）。它不挂在任何单位/模块下；前向 OREF 闭包 **18,364 对象 / 49 类 / 最深 6 跳**（含自身；把 Damage/DeadUnit 的 null 键哨兵 `0xFFFFFFFF` 也当节点计则 18,365），其中 18,229 个来自 `SoundAndMusicSwitchDescriptor #18514 → #926` 的应答语音子树。改它的任一字段 = 改全局行为。

## 1. 数据速览与核验

| 项 | 复算结果 |
|---|---|
| 类 / 实例 | `classes[297] = "TWorldInterface"`；全库 **1** 个实例 **#115030**（唯一实例类之一） |
| 实例标志 | top=True（TOPO 30,258 项中 0 基第 **19,912** / 1 基 19,913）；OBJE 偏移 17,382,557 = `0x1093c9d`，记录 **373 B** |
| EXPR | `$/GFX/Everything/WorldInterface`（15,874 个导出之一；无任何 IMPR slot 指向此路径） |
| 声明属性 | **17** 个，prop_id **1639–1655**（NDF 声明顺序，非字母序）；17/17 填充，fill=1.0 |
| 属性类型 | 11 ObjectReference + 3 Map + 2 TransTableReference（实为 IMPR import）+ 1 Bool |
| import | **6** 个 import 引用 / **6** 个 slot：0、269、270、271、272、273 |
| 入度 / 出度 | OREF 入边 **0**；有效 OREF 出边 **11**（+2 个 null Map 键）；import 出 6；Bool 1 |
| 前向 OREF 闭包 | **18,364** 对象（含自身）/ **49** 类 / 最深 **6** / 内部边 19,524；含哨兵键则 18,365 |
| T-34 | `Unit_T34_85M #19914` 的 295 对象 / 107 类闭包 **∩ 本类 = 0**（/unit 不可达） |
| 全 VFS | 12,093 个 `.ndfbin` 全扫（0 解析失败）：只 `pc/ndf/patchable/gfx/everything.ndfbin` 有此类，恰 1 实例；其它 0 |
| EXE | TSingleton；ctor `0xbb7700`（分配 0x7c，写单例 `[0x204ba10]` @0xbb7774）；字段注册 `0xbb9630–0xbb97e1`；单例指针 19 个 .text xref（见 §6） |

- `data/reports/schema_reference.json:24741–24982`：`objects=1`，17 个 prop 全部 `used=1 / total=1 / fill=1.0`。**schema 的 props 是字母序**（AcknowHQ → … → World3D）；而 PROP/OBJE 实际是 §2 的声明顺序（World3D 第一、GfxAffichageInfoCurseur 最后）。
- schema 的 `samples: ["None"]` 是 Map 的显示限制（旧 `Value.text()` 不展开 Map），**不是空值**：3 个 Map 都各有 1 个条目（§3）。
- 对象记录开头（`0x1093c9d`，373 B）：`29 01 00 00 | 67 06 00 00 09 00 00 00 aa aa aa aa 00 00 00 00 | 68 06 00 00 09 00 00 00 bb bb bb bb 7f 48 00 00 36 00 00 00 | … | 30 01 00 00 09 00 00 00 bb bb bb bb 5e c1 01 00 | 31 01 00 00 ab ab ab ab`。第一条即 World3D（09 00 00 00 + AA AA AA AA + slot 0）；第二条是 HelperVisibility（BB BB BB BB + (18559,54)）。末尾 AB AB AB AB 是对象终止符。

## 2. 17 个声明属性全表

> “偏移”是 EXE 字段偏移（`TPropertyFastAndDumbReadWriteField` helper 的 offset 参数实测）；`TransTableReference` 一律按 DEEP_ERRATA E-001 读作 **IMPR import**。

| # | 属性（prop_id） | NDF 类型 | EXE 偏移 | 唯一值（全部 1/1） | 一句话 |
|---:|---|---|---:|---|---|
| 1 | `World3D` (1639) | TransTableReference → **IMPR slot 0** | +0x3c | `$/M3D/Scene/DefaultWorld` → scene.ndfbin **#142 TWorld3D** | 3D 世界/场景；13 字段/7 类共用 slot 0 |
| 2 | `HelperVisibility` (1640) | ObjectReference | +0x38 | **#18559 THelperVisibility** | 辅助可见性三件套（World/Camera/RangeList），5 入边共享 |
| 3 | `Damage` (1641) | Map | +0x20 | `{null OREF 键 → slot 269 → gamefx #6851 TActionCall}` | 受伤的屏外反馈 FX |
| 4 | `AcknowHQ` (1642) | Map | +0x28 | `{slot 270 → gamefx #6829 ; slot 271 → gamefx #6850}` | HQ 确认/建造反馈（屏上→屏外） |
| 5 | `DeadUnit` (1643) | Map | +0x30 | `{null OREF 键 → slot 272 → gamefx #6853 TActionCall}` | 阵亡的屏外反馈 FX |
| 6 | `PositionEventsManager` (1644) | TransTableReference → **IMPR slot 273** | +0x40 | `$/UI/Components/MainPositionEvents` → components.ndfbin **#2181 TDescriptorPositionEventsModernWarfare** | 位置事件描述符（10 字段） |
| 7 | `VisibilityRangeZooms` (1645) | ObjectReference | +0x48 | **#115031 TVisibilityRangeContainer** | 可见距离档容器（ItemList 4 个 import） |
| 8 | `PlayEventMessageSounds` (1646) | Bool | +0x4c | **True** | 事件消息声音总开关**候选**（未证） |
| 9 | `SoundAndMusicSwitchDescriptor` (1647) | ObjectReference | +0x50 | **#18514 TSoundAndMusicSwitchDescriptor** | 全局声音/音乐开关；闭包 18,229 |
| 10 | `PathDrawingManager` (1648) | ObjectReference | +0x58 | **#115032 TPathDrawingManager** | 路径模板注册表；与 `TPathGroupManager #115102` 共享 |
| 11 | `FeedbackTextManager` (1649) | ObjectReference | +0x5c | **#115033 TFeedbackTextManager** | 反馈浮字 5 槽位（→ #113608/#113611/#113613/#113615/#113617） |
| 12 | `SelectionFeedbackManager` (1650) | ObjectReference | +0x64 | **#115034 TCurrentSelectionFeedbackManager** | 选择反馈（#115040 / UnitsToken / #113505） |
| 13 | `ProductionFeedbackManager` (1651) | ObjectReference | +0x68 | **#115035 TCurrentProductionFeedbackManager** | 生产反馈（#115040 / UnitsToken / #113502） |
| 14 | `ScriptZoneManagerDescriptor` (1652) | ObjectReference | +0x6c | **#115036 TScriptZoneManagerDescriptor** | 脚本区管理器（11 字段） |
| 15 | `HudSoundManager` (1653) | ObjectReference | +0x70 | **#18436 TSoundManager** | HUD 警报音 9 键表；与 `#114252` 共享 |
| 16 | `GfxPorteurUnderCursor` (1654) | ObjectReference | +0x74 | **#115037 TGfxDescriptorUnderCursor** | 光标下单位 GFx 指示（只有短名） |
| 17 | `GfxAffichageInfoCurseur` (1655) | ObjectReference | +0x78 | **#115038 TGfxDescriptorTexte** | 光标信息文字（9 字段；color/font 等） |

**覆盖核对**：`schema_reference` 的 17 个 prop 名与 `key_fields` 17 个 name **集合完全相等**；无缺、无多。17 个属性解析后对应 **17 个不同直接目标对象**（11 everything + scene #142 + components #2181 + 4 gamefx TActionCall）。

## 3. 逐字段说明（含解析后的值）

### 3.1 `World3D` — 3D 世界（IMPR[0]，不是 TRAN[0]）

- raw：`09 00 00 00 aa aa aa aa 00 00 00 00` → **IMPR slot 0**。正确解析：`$/M3D/Scene/DefaultWorld` → `pc/ndf/nonpatchable/system3d/scene.ndfbin` **#142 `TWorld3D`**（top=True，1 字段 `LightingEnvironment`→#24 `TLightingEnvironment`，8 字段：SunLight/BackLight1/BackLight2/Ambient/Haze/EnvMapAmplifier/Fog/CreateKeyboardShortcuts）。
- **共用**：slot 0 在 everything 被 **13 个字段 / 7 类**用：`TMetaCircleDrawer.World`×7（#4/#6/#8/#10/#12/#14/#16）、`TVisionCircle3Renderer.World` #18552、`THelperVisibility.World` #18559、`TUnitLevelBuildViewDescriptor.World` #94082、`TGfxProperties.World` #113589、`TMimeticWorldDescriptor.World` #113619、本字段 #115030。
- 旧档写的 `TRAN[0] $`（及把 `$` 当“全局 World token”）是旧工具把 import slot 当 TRAN 下标所致，**作废**（DEEP_ERRATA E-001）。

### 3.2 `HelperVisibility` — 辅助可见性（→ #18559，共享 5）

- 目标 **#18559 `THelperVisibility`**（class 54，top=True，3 字段）：`World` = IMPR[0] `$/M3D/Scene/DefaultWorld`；`Camera` = IMPR[3] `$/M3D/Scene/CameraPrincipale`（scene #1 `TCameraWithMover`）；`RangeList` = IMPR[53] `$/GFX/Visibility/AllRanges` → `gfx/visibility.ndfbin` #0（56 项目录）。
- **入度 5**：`TPathAndArrowSizeMultiplierHelper #18551`、`TWorldConstantes #115029`、`TWorldInterface #115030`（本字段）、`TDynamicPathDrawerDescriptor #115039`、`TPathGroupManager #115102`。改 #18559 会波及这 5 家。
- 旧 TRAN 名（`TRAN[0] $` / `TRAN[3] DefaultWorld` / `TRAN[53] UILayer_3D_Label`）已按 E-001c 纠正；本字段没有已定位的运行时直接读点。

### 3.3 `VisibilityRangeZooms` — 可见距离档（→ #115031）

- 目标 **#115031 `TVisibilityRangeContainer`**（class 298，**top=False**，1 字段 `ItemList` = List[4]）：
  `ItemList = [IMPR198, IMPR274, IMPR275, IMPR276]` → `$/GFX/Visibility/AllRanges/Zoom1..4` → `visibility.ndfbin` #3/#4/#6/#8 `TVisibilityRange`。
  - #3：AltitudeMin 420000.0 / AltitudeMax 15000000.0
  - #4：AltitudeMin 420000.0 / AltitudeMax 420000.0
  - #6：AltitudeMin 420000.0 / AltitudeMax 420000.0
  - #8：只有 AltitudeMax 420000.0
- 入度 **1**（仅本字段）。容器没名字、没 top；`ItemList` 元素是 **import slot**（不是对象 id）。
- 与 `THelperVisibility.RangeList`（IMPR[53]→visibility #0 的 56 项全目录）是**两个不同对象**，不要混。EXE 中本字段与 `THelperVisibility.RangeList` 用同一个工厂 0x7147b0（同 property 类型 `refptr<TVisibilityRangeContainer>`）。

### 3.4 `Damage` / `AcknowHQ` / `DeadUnit` — 三张单条目 Map（反馈 FX 入口）

三张 Map 都只有 **1 项**，且 Map 的键/值是 **ObjectReference 或 IMPR import**（没有普通整数/字符串）：

| 字段 | Map 键 | Map 值 | 值落点与下游 |
|---|---|---|---|
| `Damage` | null ObjectReference `(0xFFFFFFFF,0xFFFFFFFF)` | IMPR[269] `$/GFX/Everything/FX_FeedbackSS_Degats_OffScreen_Call` | gamefx **#6851 TActionCall**（_ShortDatabaseName `FX_FeedbackSS_Degats_OffScreen_Call`）→ Action **#6731** TSimultaneousActionForActionCallTemplate（`FX_FeedbackSS_Degats_OffScreen`）→ Actions[0] **#6737** TParticleSpawnerActionBomb `Fleche_OffScreen` |
| `AcknowHQ` | IMPR[270] `$/GFX/Everything/FX_Feedback_Construct_Call` | IMPR[271] `$/GFX/Everything/FX_FeedbackSS_Construct_OffScreen_Call` | key → gamefx **#6829 TActionCall**（`FX_Feedback_Construct_Call`）→ Action **#6830** TSimultaneousActionForActionCallTemplate（`FX_Feedback_Construct`，Mobile #46，Actions = #6831 `Feedback_spray` + #3264 TWaitInSec）；value → gamefx **#6850 TActionCall**（`FX_FeedbackSS_Construct_OffScreen_Call`）→ Action **#6730** → Actions[0] **#6735** TParticleSpawnerActionBomb `Fleche_OffScreen` |
| `DeadUnit` | null ObjectReference `(0xFFFFFFFF,0xFFFFFFFF)` | IMPR[272] `$/GFX/Everything/FX_FeedbackSS_Dead_OffScreen_Call` | gamefx **#6853 TActionCall**（`FX_FeedbackSS_Dead_OffScreen_Call`）→ Action **#6732** TSimultaneousActionForActionCallTemplate（`FX_FeedbackSS_Dead_OffScreen`）→ Actions[0] **#6738** TParticleSpawnerActionBomb `Fleche_OffScreen` |

- **语义（推断，未实测）**：四个 `FX_Feedback*` 目标是 TActionCall；它们的 Action 链里都出现 `Fleche_OffScreen`（法“屏外箭头”）粒子动作，所以这三张 Map 像是“受伤 / HQ 建造确认 / 阵亡”的**屏外反馈箭头 FX**。`AcknowHQ` 的键是屏上 `FX_Feedback_Construct_Call`、值是屏外 `FX_FeedbackSS_Construct_OffScreen_Call`，像是“屏上确认→屏外箭头”的对应。具体哪条事件触发哪个 Map，NDF 里没有枚举/文案，未实测。
- **键语义是 open question**：Damage/DeadUnit 的键是 null ObjectReference（像“通配/默认键”），AcknowHQ 的键是 import 路径名——两者形状不同。不要把 `0xFFFFFFFF` 当可解析对象 id；它正是 18,364 vs 18,365 的由来。
- **slot 独占**：269、270、271、272 在 everything 的 13,043 条 import 引用中**各只被本对象用 1 次**。4 个 FX 路径均落在 `pc/ndf/patchable/gamefx.ndfbin`（该文件 7,411 对象 / 95 类），EXPR 已核。
- 旧显示 `TRAN[269] CalqueArray_2DInterface_OutGame` / `TRAN[270] Scene_2D_TopInterface` / `TRAN[271] CalqueArray_TopUI` / `TRAN[272] Scene_2D_AlwaysOnTopInterface` 全作废。

### 3.5 `PositionEventsManager` — 位置事件管理器（IMPR[273]）

- raw `09 00 00 00 aa aa aa aa 11 01 00 00`（273）→ `$/UI/Components/MainPositionEvents` → `pc/ndf/patchable/ui/components.ndfbin` **#2181 `TDescriptorPositionEventsModernWarfare`**（top=True，10 字段）：
  - `EventsDurationInSeconds` = 30.0；`TriggNextEventDurationCeilInSeconds` = 2.0；`MaxEventCount` = 10
  - `EraseEventWhenVisited` = True；`EnablePlayFX` = True
  - `World3D` = IMPR[40] `$/M3D/Scene/DefaultWorld`；`CameraMoverTargetClient` = IMPR[68] `$/Camera/CameraMoverTargetClient`
  - `SituationAwarenessNextEventCommandName` = TableString `TInstancePositionEvents::Trigg`
  - `MinAltitude` = 21500.0；`MaxAltitude` = 279500.0
- 该对象在 **components.ndfbin**（不是 everything），`slot 273` 仅本字段引用 1 次。旧显示 `TRAN[273] LayerArray_UIDebug` 作废。
- 名字像“战场位置事件（战况标记）的 UI 参数”；具体触发/显示未实测。

### 3.6 `SoundAndMusicSwitchDescriptor` — 声音/音乐总开关（→ #18514）

- 目标 **#18514 `TSoundAndMusicSwitchDescriptor`**（class 38，top=True，EXPR `$/GFX/Everything/soundAndMusic`；唯一入边 = 本字段）。4 个 NDF 字段：
  - `AcknowManagerDescriptor` → **#926 TAcknowManagerDescriptor**（top=True；其下 `AcknowHqIntelContainer` #206 = 239 行 + `AcknowUnitContainer` #927 = 6,580 行 → 5,703 个 TSoundDescriptor → 5,703 个 TSoundStream）
  - `SoundServiceVolumesDescriptor` = IMPR[39] `$/SoundServiceVolumes/soundServicesVolumesDescriptor` → `nonpatchable/soundservicevolumes.ndfbin` **#24 TSoundServiceVolumesDescriptor**
  - `TriggMusicDynamicEventEnabled` = True；`TriggMusicDynamicEventDelay` = 10.0
  - EXE 还注册了 2 个 NDF 未写字段：`MusicInGameDescriptor`(+0x10，null)、`TriggMusicDynamicEventType`(+0x1c，0)
- #18514 的 OREF 闭包 **18,229 对象 / 8 类**（占 TWorldInterface 闭包的 99.3%）。是全局单例 descriptor，不是单位模块。
- 旧档 `SoundServiceVolumesDescriptor` 的 `TRAN[39] IntrinsicOperatorEqual` 作废（E-001f）。

### 3.7 `PathDrawingManager` — 路径模板注册表（→ #115032）

- 目标 **#115032 `TPathDrawingManager`**（top=True，1 字段 `PathDrawerBank` = MapList[1]）：`{TableString "direct_path_order" → #115039 TDynamicPathDrawerDescriptor}`；#115039 的链再向 #115045/#115046/#115048 等（闭包 9）。
- **2 入边**：`TWorldInterface #115030.PathDrawingManager` + `TPathGroupManager #115102.PathDrawingManager`（同一对象共享）。改 `#115032.PathDrawerBank` 会同时影响两支。
- 旧档“旧显示 `TRAN`”与此类无关；本类字段无 import。

### 3.8 `FeedbackTextManager` — 反馈浮字槽位表（→ #115033）

- 目标 **#115033 `TFeedbackTextManager`**（class 300，top=True，1 字段 `FeedbackDescriptors` = List[5]）：**#113608 → #113611 → #113613 → #113615 → #113617**（全 `TFeedbackLabelDescriptor`，class 261）。
- 本身不存文案/颜色/时长/触发；改外观下钻 5 个 descriptor（TotalTime/FadeInTime/FadeOutTime/InitialOffset/FinalOffset/TextStyle/ParagraphStyle/LabelReferentiel/…）。顺序=槽位索引（EXE TFeedbackTextManagerImpl 更新按 index 直接索引，未见越界检查）。
- 唯一入边 = 本字段；闭包 14。

### 3.9 `SelectionFeedbackManager` / `ProductionFeedbackManager`（→ #115034 / #115035）

| 字段 | 目标 | 3 个字段 |
|---|---|---|
| Selection | #115034 TCurrentSelectionFeedbackManager（top=True） | `TacticalFeedbackResource`→**#115040** TUIWargame2TacticalShootingFeedbacksResource；`UnitsToken` = LocalisationHash 7944011765594013；`SpawnLocationFeedback`→**#113505** TGfxDescriptorPath（`GfxAirplaneMissionPath`） |
| Production | #115035 TCurrentProductionFeedbackManager（top=True） | `TacticalFeedbackResource`→**#115040**（同一对象）；`UnitsToken` 同值；`SpawnLocationFeedback`→**#113502** TGfxDescriptorPath（`GfxReinforcementPath`） |

- 两者同构，**共享 #115040、UnitsToken、#113504 纹理**；各自闭包 52（重叠 49 个）。#115040 下有 `TUITacticalShootingCursorResource #115047`（29 字段）、`TUITacticalShootingLoSResource #113876`（8 字段）、12 个 TUICursorDefinition、8 个 TUIWeaponCursorDefinition 等。
- 唯一入边都是本对象对应字段。改共享资源（#115040 等）会同时影响选择/生产两套。

### 3.10 `ScriptZoneManagerDescriptor` — 脚本区管理器（→ #115036）

- 目标 **#115036 `TScriptZoneManagerDescriptor`**（class 303，top=True，**11 字段**）：`AreaDefaultEffect`→#18580；`AreaManagerProxy` = IMPR[277] `$/M3D/Scene/ScriptZoneManagerProxy`；`CommandPointFeedbackDescriptor`→#115041；`ReinforcementLocationFeedbackDescriptor`→#18583；`ReinforcementLocationFeedbackSize` = 25000.0；`ReinforcementTextLandFeedbackDescriptor`→#115042；`…Sea…`→#115043；`…Air…`→#115044；三个 `…Offset` = 5000.0。
- 唯一入边 = 本字段；闭包 40 / 19 类。**不是** GamePhase 那一套 #18574/#18575。
- **重大坑**：本类的管理器在 EXE 是 TSingleton（`[0x204bf9c]`），`0xbe4cb0` 直接读单例、不读 `#115030` 的 +0x6c——clone #115036 再重指本字段**很可能无效**（TScriptZoneManagerDescriptor 深档 §6，未测）。

### 3.11 `HudSoundManager` — HUD 警报音表（→ #18436，共享 2）

- 目标 **#18436 `TSoundManager`**（class 36，top=True，1 字段 `SoundDescriptors` = MapList[9]）。9 键（原版拼写，勿改）→ `THudSoundDescriptor #18437–#18445`：
  `akcnow_destroyed_unit`、`akcnow_damaged_unit`、`akcnow_zone_secured_by_player`、`akcnow_zone_lost`、`akcnow_zone_secured_by_enemy`、`acknow_supply_captured_by_enemy`、`fumigene`、`acknow_aerialcorridor_lost`、`acknow_maritimecorridor_lost`。
- **2 入边**：本字段 + `TWargameEventInfoManagerDescriptor #114252.HudSoundManager`（同一 #18436）。闭包 20 / 4 类（9 个 THudSoundDescriptor → 5 个 TSoundDescriptor → 5 个 TSoundStream）。
- 9 个 THudSoundDescriptor 各有 Priority/Duration/Latency 等与 5 个 TSoundDescriptor → TSoundStream（wav）。没有已定位的直接消费点（见 §6）。

### 3.12 `GfxPorteurUnderCursor`（→ #115037）

- 目标 **#115037 `TGfxDescriptorUnderCursor`**（class 304，top=True，**仅 1 字段** `_ShortDatabaseName = "GfxPorteurUnderCursor"`，STRG #29733）。没有颜色/形状/尺寸/材质/层字段；EXE 用 `TGfxInstanceUnderCursor` / `TMobileUnderCursor` 呈现，是与 `GfxAffichageInfoCurseur` 相邻的另一半。
- 唯一入边 = 本字段；出边 0；闭包 1。短名 ≠ 屏显文字；改名预计无视觉变化（未测）。

### 3.13 `GfxAffichageInfoCurseur`（→ #115038）

- 目标 **#115038 `TGfxDescriptorTexte`**（class 305，top=True，9 字段）：

| 字段 | 值 |
|---|---|
| `VisibilityRange` | IMPR[278] `$/GFX/Visibility/AllRanges/Zoom234` |
| `_ShortDatabaseName` | `Affichage_Info_Curseur`（法语“光标信息显示”） |
| `GFxInstanceDirectRenderHandler` | → **#18548**（共享 handler，47 源） |
| `Color` | Color32 (0, 0, 255, 255) |
| `FontSize` | UInt32 14 |
| `Camera` | IMPR[3] `$/M3D/Scene/CameraPrincipale` |
| `Calque` | IMPR[234] `$/M3D/Scene/Scene_2D_Interface/Calque_Interface_Text` |
| `MeshMaterial` | IMPR[279] `$/M3D/Shader/MaterialText_Stroke` |
| `FreeTypeGenerator` | IMPR[280] `$/M3D/Fonts/GlobalFreeTypeGenerator` |

- 唯一入边 = 本字段；出边 1 OREF（#18548）；闭包 2。要改光标信息文字颜色/字号→改 #115038.Color/FontSize。9 个字段里 5 个是 import（旧 TRAN 名作废）；不要往本类加 EXE 继承字段。

### 3.14 `PlayEventMessageSounds` — 事件消息声音开关候选（Bool）

- 唯一值 **True**（1 字节 0x01）。属性注册字符串存在（`0xbb96ea` 一带 push `0x19b9f1c`），但没有找到除注册外的消费 xref；与 `SoundAndMusicSwitchDescriptor`（#18514）和 `HudSoundManager`（#18436）是两个不同系统。**不能**写成“已证 HUD 总开关”。

## 4. 引用图、共享与闭包

### 4.1 直接出边（17 个属性 → 17 个直接目标）

```text
TWorldInterface #115030  (class 297; top=True; 0 OREF 入边; 17 属性; EXPR $/GFX/Everything/WorldInterface)
 ├─ World3D ──IMPR[0]──▶ scene.ndfbin #142 TWorld3D ──▶ #24 TLightingEnvironment
 ├─ HelperVisibility ──▶ #18559 THelperVisibility  (入度 5)
 ├─ Damage ──Map{null→IMPR[269]}──▶ gamefx #6851 TActionCall ──▶ #6731 … ──▶ #6737 Fleche_OffScreen
 ├─ AcknowHQ ──Map{IMPR[270]→IMPR[271]}──▶ gamefx #6829 / #6850 TActionCall ──▶ #6830 / #6730
 ├─ DeadUnit ──Map{null→IMPR[272]}──▶ gamefx #6853 TActionCall ──▶ #6732 … ──▶ #6738 Fleche_OffScreen
 ├─ PositionEventsManager ──IMPR[273]──▶ components #2181 TDescriptorPositionEventsModernWarfare
 ├─ VisibilityRangeZooms ──▶ #115031 TVisibilityRangeContainer ──▶ IMPR 198/274/275/276 → visibility #3/#4/#6/#8
 ├─ PlayEventMessageSounds = True
 ├─ SoundAndMusicSwitchDescriptor ──▶ #18514 TSoundAndMusicSwitchDescriptor ──▶ #926 ──▶ #206/#927（18,228 对象）
 ├─ PathDrawingManager ──▶ #115032 TPathDrawingManager  (入度 2)
 ├─ FeedbackTextManager ──▶ #115033 TFeedbackTextManager ──▶ #113608/#113611/#113613/#113615/#113617
 ├─ SelectionFeedbackManager ──▶ #115034 TCurrentSelectionFeedbackManager ──▶ #115040 / #113505
 ├─ ProductionFeedbackManager ──▶ #115035 TCurrentProductionFeedbackManager ──▶ #115040 / #113502
 ├─ ScriptZoneManagerDescriptor ──▶ #115036 TScriptZoneManagerDescriptor（11 字段）
 ├─ HudSoundManager ──▶ #18436 TSoundManager  (入度 2) ──▶ #18437–#18445
 ├─ GfxPorteurUnderCursor ──▶ #115037 TGfxDescriptorUnderCursor
 └─ GfxAffichageInfoCurseur ──▶ #115038 TGfxDescriptorTexte ──▶ #18548
```

### 4.2 目标入度与共享

| 目标 | 类 | 入度 | 其它 owner |
|---|---|---:|---|
| #18559 | THelperVisibility | **5** | #18551、#115029、#115039、#115102（+ 本对象） |
| #115031 | TVisibilityRangeContainer | 1 | —（top=False） |
| #18514 | TSoundAndMusicSwitchDescriptor | 1 | — |
| #115032 | TPathDrawingManager | **2** | TPathGroupManager #115102 |
| #115033 | TFeedbackTextManager | 1 | — |
| #115034 | TCurrentSelectionFeedbackManager | 1 | — |
| #115035 | TCurrentProductionFeedbackManager | 1 | — |
| #115036 | TScriptZoneManagerDescriptor | 1 | — |
| #18436 | TSoundManager | **2** | TWargameEventInfoManagerDescriptor #114252 |
| #115037 | TGfxDescriptorUnderCursor | 1 | — |
| #115038 | TGfxDescriptorTexte | 1 | — |

- 更深共享：#115040 被 #115034/#115035 共用；#18548 被 47 源共享；#926/#927 的语音树共享；#18550（纹理）等也出现在路径链。
- **入边 0**：全 126,019 对象、385,812 个原始 OREF 槽（385,391 有效 + 421 null）递归扫描，指向 #115030 的 OREF = 0；328 个 IMPR slot 中也没有 `$/GFX/Everything/WorldInterface`。它是真正的 0 入边根。

### 4.3 前向闭包

- 定义：沿 ObjectReference（含 List/MapList/Map 键/值；跳过 null 0xFFFFFFFF）从 #115030 做 BFS（含自身）。
- **18,364 对象 / 49 类 / 最深 6 跳 / 内部边 19,524**。
- 深度直方图 `{0:1, 1:11, 2:26, 3:29, 4:6858, 5:5721, 6:5718}`。
- 分支新增（按直接目标 BFS，去掉前面已见）：#18514 → **18,229**；#115036 → 36；#115034 → 49；#115035 → 3；#18436 → 20；#115033 → 14；#115032 → 8；#115038 → 1；#115037 → 1；#115031 → 1。其余 10 个 OREF 目标合起来只有 135 个（有 58 个重叠）。
- 按类（前 20，余 29 类各 1）：TAcknowUnitDescriptor 6,580；TSoundDescriptor 5,708；TSoundStream 5,708；TAcknowHQIntelDescriptor 239；TTextStyle 13；TUIResourceTexture 13；TUICursorDefinition 12；THudSoundDescriptor 9；TUIWeaponCursorDefinition 8；TMouseCursorAnimationSoftware 8；TParagraphStyle 5；TFeedbackLabelDescriptor 5；TTFSCommand_UISymbol 5；TGfxDescriptorPath 4；TViewVariantDescriptor 4；TGfxDescriptorRuseChrono 4；TRuseChronoLabelDescriptor 4；TResourceTexture 2；TLabelTransformationComposition 2；TTFSCommand_StyleChange 2。
- **18,365** = 把 `Damage`/`DeadUnit` 两个 Map 的 null 键 `0xFFFFFFFF` 也当节点：多 1 个哨兵。旧档 `TGFxInstanceDirectRenderHandler.md` 的 18,365 是这一口径；“18,364 含自身”才对应真实对象。**T-34 #19914 闭包 295 / 107 类，与本类交集 0。**

## 5. 唯一实例分布

- 全 VFS 12,093 个 `.ndfbin` 的 CLAS 表只读扫描（14.3 秒，0 解析失败）：`TWorldInterface` 只出现在 `pc/ndf/patchable/gfx/everything.ndfbin`，恰 **1** 个对象 **#115030**；其他文件 0。没有别的同名类实例、没有子类实例。
- 在 everything 的对象流里 #115030 位于 #115029 `TWorldConstantes` 与 #115031 `TVisibilityRangeContainer` 之间（全局 UI 描述符簇 **#115029–#115040**）。
- TOPO：30,258 项中 0 基第 **19,912**（1 基 19,913）。`#115031` top=False，其余直接目标基本 top=True。
- EXPR：`$/GFX/Everything/WorldInterface` 唯一（15,874 条导出）；无 import slot 指向它。旧 `TInterfaceInGameResources #115141`（3 字段全 import）与本类互不引用。

## 6. EXE 静态证据（只读反汇编）

### 6.1 类、ctor、单例

- RTTI：`TWorldInterface@IA@Eugen`（`re_rtti.txt:7978`）、`TSingleton<TWorldInterface@IA@Eugen>Meta@Eugen`（:7979）→ **TSingleton**。类名串 VA `0x19b9ec4`。
- 类注册 `0xbb40e0–0xbb4133` 一带：push 0x7c（实例大小）、0x19b9ec4（类名）、0xbb7700（ctor）、[0x2011cd4]（基类）→ `call 0x54f140` → 写类全局 **[0x204b800]**。
- ctor **0xbb7700**：`0x556f90` 分配 **0x7c** 字节（0xbb772d push 0x7c）；`0xbb7772` 指令写 **`[0x204ba10] = edi`**（绝对地址出现在 0xbb7774）；随后 `0xbb778e` 起清 +0x1c(word) 与 +0x20…+0x78 的所有 dword（+0x1c、+0x20、+0x24 … +0x78）。
- **单例指针是 [0x204ba10]**（19 个 .text xref）。旧 `TVisibilityRangeContainer.md` 把 `0x2036854` 叫 TWorldInterface singleton 是误记：那个是 **TWorldConstantes** 单例（其 ctor 0xbb76xx 写、析构 0xbb11xx 清；读 `+0x1c` = TWorldConstantes.HelperVisibility，`+0x2c` = GfxTextAdjustedArtilleryShot，THelperVisibility.md / TCurrentProductionFeedbackManager.md 也正是这么用）。

### 6.2 17 个字段的注册偏移

字段注册函数 **0xbb9630–0xbb97e1**（每次 push offset, 0, 名称地址, helper；helper 把 offset−0 存到 property 的 +0xc）。实测偏移（与旧档引用一致）：

`World3D +0x3c`、`HelperVisibility +0x38`、`Damage +0x20`、`AcknowHQ +0x28`、`DeadUnit +0x30`、`PositionEventsManager +0x40`、`VisibilityRangeZooms +0x48`、`PlayEventMessageSounds +0x4c`、`SoundAndMusicSwitchDescriptor +0x50`、`PathDrawingManager +0x58`、`FeedbackTextManager +0x5c`、`SelectionFeedbackManager +0x64`、`ProductionFeedbackManager +0x68`、`ScriptZoneManagerDescriptor +0x6c`、`HudSoundManager +0x70`、`GfxPorteurUnderCursor +0x74`、`GfxAffichageInfoCurseur +0x78`。

- 布局：+0x20..+0x30 的 3 个 Map 各占 8 字节（+0x20/+0x28/+0x30，相连），+0x38 起是 4 字节字段直到 +0x78（Bool 在 +0x4c 也占 4 字节槽）；**+0x44、+0x54、+0x60 是 ctor 清 0 的、但 17 个属性注册没用到的 4 字节槽**（见 §6.4）。
- 属性名字符串 VA：World3D 0x196f79c、HelperVisibility 0x1993e00、Damage 0x19a4a10、AcknowHQ 0x19b9ed4、DeadUnit 0x19b9ee0、PositionEventsManager 0x19b9eec、VisibilityRangeZooms 0x19b9f04、PlayEventMessageSounds 0x19b9f1c、SoundAndMusicSwitchDescriptor 0x19b9f34、PathDrawingManager 0x19af3bc、FeedbackTextManager 0x19b9f54、SelectionFeedbackManager 0x19b9f68、ProductionFeedbackManager 0x19b9f84、ScriptZoneManagerDescriptor 0x19b9fa0、HudSoundManager 0x19a80f4、GfxPorteurUnderCursor 0x19b9fbc、GfxAffichageInfoCurseur 0x19b9fd4。

### 6.3 单例指针的 19 处 xref 审计

`[0x204ba10]` 在 .text 恰好 **19** 处引用。逐处反汇编分类：

| 类 | 地址 | 说明 |
|---|---|---|
| ctor 写 | 0xbb7774 | `mov [0x204ba10], edi`（0xbb7700 内） |
| dtor/清空 | 0xbb141d, 0xbb143e, 0xbb1b0c, 0xbb1b2d | 析构里释放 +0xc 子对象后写 0 |
| 单例 getter | 0xbbbe81 | `mov eax,[0x204ba10]; ret` |
| 字段 getter | 0xbb5a61（+0x64）、0xbb5861（+0x68）、0xbb6931（+0x60） | 各为 `mov eax,[0x204ba10]; mov eax,[eax+off]; ret` |
| 字段 setter | 0xbba831 | `mov [eax+0x60], ecx; ret 4` |
| 业务读 | 0xbb278d, 0xbb2833, 0xbb2845, 0xbb6831, 0xbb69ff, 0xbb8081, 0xbaf6bc, 0xbaf8b5 | 见下 |

- 读到的槽位（由这些 xref 的上下文）：**+0x54**（6 处：0xbaf6c0, 0xbaf8b9, 0xbb278d, 0xbb2833, 0xbb69ff, 0xbb8081）、**+0x44**（2 处：0xbb2833, 0xbb2845）、**+0x58** PathDrawingManager（0xbb2845 → call 0xb48020）、**+0x64** SelectionFeedbackManager（0xbb2845 尾、0xbb6831 → vtable+0x28）、**+0x68** ProductionFeedbackManager（0xbb6831/0xbb6842 → vtable+0x28）、**+0x60**（getter/setter）。
- 其余 14 个 NDF 字段（+0x3c、+0x38、+0x20、+0x28、+0x30、+0x40、+0x48、+0x4c、+0x50、+0x5c、+0x6c、+0x70、+0x74、+0x78）在这 19 处 **没有直接读**。它们可能经反射属性表/缓存指针/对象 id 消费。
- **更正旧静态读点**：旧 `TGfxDescriptorUnderCursor.md` §6.5 的「0xbb94f5 有 `mov eax,[eax+0x74]`」在本 EXE 上是 `0xCC` int3，且 0xbb90e0–0xbb9500 函数内也没有 `[reg+0x74]` 读；`TScriptZoneManagerDescriptor.md` 的「0xbaf770 读 #115030 的 +0x6c」在该函数里只见 `push [ebx+0x68]` 后 `call 0xa7da90`（ebx=ecx 是函数 this、并非从 [0x204ba10] 取单例，this 来源/类型未证）。两条都不能作为已证读点。

### 6.4 NDF 未声明的运行时槽（+0x44 / +0x54 / +0x60）

- ctor 清零到 +0x78，17 个注册属性没覆盖 +0x44、+0x54、+0x60；它们却出现在代码里：+0x54 被 6 处读后调用 `0x99a5d0` / `0x99ac00` / `0x9a11a0` / `0x9a12c0` / `0x9971c0`；+0x60 有 getter 0xbb6931 / setter 0xbba831；+0x44 被 0xbb2833/0xbb2845 读到后 call 0x58e1f0 并归零。
- 推测是 TWorldInterface 的运行时实现/更新器相关指针（字符串表在字段名之后紧邻 `TWorldUpdater` / `TZoneMan`，但 RTTI 列表没有 TWorldUpdater 条目），**语义未定**。严格 NDF schema 不声明它们；**不要往 #115030 加这些 prop**。

## 7. 怎么用 / 怎么改

### 7.1 定位与查看

```text
python core\ndf_explore.py object 115030 --depth 2
```

- 不在 `/unit`：T-34 #19914 闭包 295 对象不含本类或任何直接目标。用 `/unit` 的表面入口**不会**到达它；按 id 115030、类名（class 297）或 EXPR `$/GFX/Everything/WorldInterface` 打开。
- schema：`data/reports/schema_reference.json:24741–24982`（17 props 字母序）；对象声明顺序见 §2。
- 关系图：§4.1 的树。全局子对象簇 #115029–#115040 在 everything 里相邻。

### 7.2 默认改法：下钻改子对象

| 想改什么 | 下钻路径到可改字段 |
|---|---|
| 光标信息文字颜色/字号 | #115030.GfxAffichageInfoCurseur → #115038（`Color`/`FontSize`/`Camera`/`Calque`/`MeshMaterial`/`FreeTypeGenerator`） |
| 光标下单位指示 | #115037（只有 `_ShortDatabaseName`，无样式可改） |
| 反馈浮字（5 槽） | #115033.FeedbackDescriptors[0..4] → 5 个 `TFeedbackLabelDescriptor`（#113608 等） |
| 选择/生产反馈（准星、路径箭头） | #115034 / #115035 → #115040、#113505、#113502 |
| 路径模板 | #115032.PathDrawerBank['direct_path_order'] → #115039 → … |
| 脚本区增援反馈 | #115036（11 字段） |
| HUD 警报音 | #18436.SoundDescriptors[9] → #18437–#18445 → … |
| 全局声音/音乐 | #18514（4 NDF 字段 + 2 EXE-only） |
| 可见距离档 | #115031.ItemList[4] → visibility #3/#4/#6/#8 |
| 屏外受伤/HQ/阵亡箭头 | 三张 Map 的值 → gamefx #6851 / #6829+#6850 / #6853 → Action 链 |

### 7.3 改字段指针/共享对象

- 11 个 ObjectReference 都可以在副本里“先 clone 目标（必须时连下游）→ 把 #115030 的对应字段指过去”。例：clone #115038→改 Color→指 `GfxAffichageInfoCurseur`（T-WI-01）；clone #18514→重指 `SoundAndMusicSwitchDescriptor`（T-WI-06）。
- **共享对象先 clone**：#18559（5 入边）、#115032（2）、#18436（2）——不能原地改。深层共享 #115040（#115034/#115035）、#18548（47 源）、#926/#927 语音树等更广。
- **clone #115030 本身无意义**：0 入边，没有父字段可指向克隆；EXE 是单例 [0x204ba10]，可能按固定单例/反射读取。不要 clone 它当“新界面”。
- **import 字段要保留 slot 语义**：World3D（slot 0）、PositionEventsManager（273）、三个 Map 的 269–272 是 4 字节 import slot，写回不是 `tran:`/`@id`。要改目标对象就改 `scene.ndfbin #142`、`components.ndfbin #2181`、`gamefx.ndfbin #6829/#6850/#6851/#6853` 里的对象；要改路径就换 slot（并确认同类）。改完 check：仍有 17 属性、值类型正确。
- 全局性：改任何字段=影响所有对局/玩家/模式；备份 `everything.ndfbin` 与要动的 scene/components/gamefx；一次只改一个变量。

## 8. 坑（按严重度）

1. **不是单位模块/不可达**：T-34 闭包 295 与它 0 交集；`/unit` 看不到。不要按“单位模块”思路找它。
2. **6 个 import 不是 TRAN/对象 id**（E-001）：旧 `TRAN[0] $`、`TRAN[269] CalqueArray_2DInterface_OutGame`、`TRAN[270] Scene_2D_TopInterface`、`TRAN[271] CalqueArray_TopUI`、`TRAN[272] Scene_2D_AlwaysOnTopInterface`、`TRAN[273] LayerArray_UIDebug` 全部作废。正确路径见 §3/§4。
3. **null Map 键**：Damage/DeadUnit 的键是 `(0xFFFFFFFF,0xFFFFFFFF)`，不可解析；闭包 18,365 vs 18,364 的差就是它；不要把它写成类 id。
4. **Map 显示为 None 的假象**：schema sample `["None"]` 不代表空；raw 是单条目。
5. **共享下游**：#18559 5 入边；#115032 2；#18436 2；#115040 两家；#926 18,228 对象。改前 clone。
6. **别 clone/重指 #115030 本身**：0 入边 + 单例指针 [0x204ba10]；clone 是孤儿。
7. **top=True 不等于没人引用**：本类确 0 入边，但它引用的目标大多 top=True；#115031 是 top=False。不要用 top 判断。
8. **两个 singleton 混淆**：TWorldInterface = [0x204ba10]；[0x2036854] = TWorldConstantes（旧 TVisibilityRangeContainer 文档误写）。老的静态读点（0xbb94f5/+0x74、0xbaf770/+0x6c）复核不到，不能当已证。
9. **EXE-only 槽**：+0x44/+0x54/+0x60 是 NDF 未声明字段；不能写进 NDF（严格 schema），语义未定。
10. **同名/近名**：`HudSoundManager` 也见 `TWargameEventInfoManagerDescriptor #114252`；`HelperVisibility` 也见 TWorldConstantes/TPathGroupManager/TDynamicPathDrawerDescriptor/TPathAndArrowSizeMultiplierHelper；`PathDrawingManager` 也见 TPathGroupManager。字段名不唯一。
11. **别混 UI 资源**：TInterfaceInGameResources #115141（3 字段全 import）与 TUIWargame2InGameResources #2204 都跟本类无引用边。
12. **`PlayEventMessageSounds` 未证**：没有直接消费点，不能当已证“HUD 总开关”。
13. **`ScriptZoneManagerDescriptor` TSingleton**：0xbe4cb0 用 [0x204bf9c]，clone/repoint 可能无效（TScriptZoneManagerDescriptor 深档）。
14. **1 个 `GfxPorteurUnderCursor` 没样式**：只有名字，改它不会改悬停视觉效果。

## 9. 测试规格（全部 not_run，未启动游戏）

| id | 状态 | 做什么 | 判读 |
|---|---|---|---|
| **T-WI-01** | not_run | clone #115038（9 字段），改 Color=(255,0,0,255)/FontSize=24；把 #115030.GfxAffichageInfoCurseur 指克隆；悬停有单位的地面/空地 | 文字变色/变大 → #115030 指针被读取；不变 → 缓存/按 EXPR/id |
| **T-WI-02** | not_run | 只把 #115030.FeedbackTextManager 置 null（或删 prop），触发击毁/占领浮字；对照：SelectionFeedbackManager 置 null | 浮字消失/报错 → 字段是入口；仍正常 → 单例/缓存 |
| **T-WI-03** | not_run | Damage Map 的 value 从 IMPR[269] 改到 272（或 gamefx #6851.Action→#6732）；另 DeadUnit↔Damage 对照；触发受伤/阵亡 | 屏外箭头是否按值切换；验证三张 Map 是事件→FX 入口 |
| **T-WI-04** | not_run | 仅 #115030.PlayEventMessageSounds True→False；触发 HUD 警报（4 个 akcnow_*）与 HQ ack；录音对比 | HUD 事件消息音消失 → 总开关；不变 → 无消费/另有开关 |
| **T-WI-05** | not_run | 把 World3D 的 slot 0 改成不存在的 slot（或删 PositionEventsManager）后启动进图 | 加载/初始化是否解引用 import；崩 → 必须合法；无事 → 运行期不读 |
| **T-WI-06** | not_run | clone #18514，把 TriggMusicDynamicEventDelay 改小，把 #115030.SoundAndMusicSwitchDescriptor 重指；听动态音乐切换延迟 | 验证指针是否被 SoundAndMusicServices 消费、repoint 是否生效（TSingleton/缓存风险） |
| **T-WI-07** | not_run | clone #18436 + 下游，只把 #115030.HudSoundManager 指克隆（#114252 留原）；触发 4 个 akcnow 警报；再做只改 #114252 的对照 | 哪条 owner 路径生效；验证 #18436 共享 |
| **T-WI-08** | not_run | clone #115030 为无 top/无 EXPR 的孤儿，尝试在 debugger 把 [0x204ba10] 指 clone 或找引用 | 仍读原单例 → TSingleton 是硬入口，clone 无效 |

## 10. 不确定项 / open questions

1. **运行期谁读这 17 个字段**：[0x204ba10] 的 19 处 xref 只见 +0x58/+0x64/+0x68 与未声明 +0x54/+0x44/+0x60 的业务读；14 个 NDF 字段（World3D、HelperVisibility、Damage、AcknowHQ、DeadUnit、PositionEventsManager、VisibilityRangeZooms、PlayEventMessageSounds、SoundAndMusicSwitchDescriptor、FeedbackTextManager、ScriptZoneManagerDescriptor、HudSoundManager、GfxPorteurUnderCursor、GfxAffichageInfoCurseur）的直接读点未定位——可能经反射属性表/缓存/对象 id。
2. **三张 Map 的键语义**：为什么 Damage/DeadUnit 的键是 null OREF，而 AcknowHQ 键是 `FX_Feedback_Construct_Call` import？是默认/通配键、事件枚举还是缺失对象？
3. **PlayEventMessageSounds=True 是否真是 HUD 事件消息音总开关**？没有消费 xref，没有对照测试。
4. **GfxPorteurUnderCursor / GfxAffichageInfoCurseur 是否每帧从 #115030 读**，还是启动时按 EXPR 名/缓存拷贝？旧 0xbb94f5 读点不成立。
5. **EXE 未注册槽 +0x44/+0x54/+0x60 是什么**？+0x54 被多处调用 manager 方法；+0x60 有 getter/setter；+0x44 被读并归零。是否 TWorldUpdater/TWorldInterface 运行时实现？
6. **属性系统访问**：编辑器改 #115030 后引擎立即见还是需重启？（未测）
7. **TWorldConstantes.HelperVisibility（+0x1c）与 TWorldInterface.HelperVisibility（+0x38）** 是否互相覆盖、哪个用于哪些 helper？
8. **VisibilityRangeZooms #115031 是否被消费**、TVisibilityRange 的 AltitudeMin/Max 比较相机还是对象高度（TVisibilityRangeContainer 深档未定论）。
9. 改 Map 的 import 值（269–272）是否缓存；gamefx 目标 top 是否必需（未测）。
10. TWorldInterface #115030 与 TInterfaceInGameResources #115141 / components #2204 在运行时是否由别处接线（NDF 无引用）。

## 11. 证据与复现

- **指纹**：everything.ndfbin 1,578,004 B / SHA-256 `6b829a65…c2c8`；126,019 objects / 375 classes / 30,362 STRG / 16,219 TRAN / 30,258 top / 328 IMPR slots（13,043 引用）/ 385,812 OREF 槽（421 null）。
- **类/实例**：classes[297]='TWorldInterface'；#115030，top=True，offset 17382557 (`0x1093c9d`)，记录 373 B；17 prop（1639–1655）全填。schema_reference:24741–24982 一致。
- **入度**：全量递归 OREF 扫描 → 0；import path → 0；唯一 EXPR `$/GFX/Everything/WorldInterface`。
- **出边**：11 OREF（见 §4.2）+ 6 import（slots 0、269–273）+ 3 Map + 1 Bool。解析后 17 个直接目标。
- **闭包**：18,364 / 49 类 / 深度 6 / 19,524 内部边；含哨兵 18,365；#18514 贡献 18,229。
- **T-34**：#19914 闭包 295 / 107 类；交集 0。
- **VFS**：12,093 ndfbin 扫描 14.3 s、0 错；只 everything 1 实例。
- **EXE**：RTTI 7978–7979；类注册 ~0xbb40e0；ctor 0xbb7700（alloc 0x7c；写 [0x204ba10]；清 +0x1c/+0x20..+0x78）；字段注册 0xbb9630–0xbb97e1；[0x204ba10] 19 xref 审计（§6.3）。
- **复现**：见 JSON `reproduction`。核心：`ndf.load('data/ndf/everything.ndfbin')` → objects[115030] → props；IMPR ReferenceTree 解析（3×u32 token/slot/childCount，子偏移相对 node+12）；EXPR 同法；`game_data.GameData()` 读 scene/components/gamefx 的 ndfbin；capstone 反汇编 WarGame3.exe.orig。

## 12. 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2；[DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001 / E-001c / E-001f
- [schema_reference.json](../../../data/reports/schema_reference.json) `:24741–24982`（TWorldInterface）
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65…c2c8`）；`data/orig/WarGame3.exe.orig`（SHA-256 `fe70e785…ecde`）
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md)；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md)；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md)；[00-overview.md](../00-overview.md)
- 子对象深档：[TFeedbackTextManager.md](TFeedbackTextManager.md) · [TCurrentSelectionFeedbackManager.md](TCurrentSelectionFeedbackManager.md) · [TCurrentProductionFeedbackManager.md](TCurrentProductionFeedbackManager.md) · [TScriptZoneManagerDescriptor.md](TScriptZoneManagerDescriptor.md) · [TGfxDescriptorUnderCursor.md](TGfxDescriptorUnderCursor.md) · [TGfxDescriptorTexte.md](TGfxDescriptorTexte.md) · [TSoundAndMusicSwitchDescriptor.md](TSoundAndMusicSwitchDescriptor.md) · [TPathDrawingManager.md](TPathDrawingManager.md) · [TSoundManager.md](TSoundManager.md) · [THelperVisibility.md](THelperVisibility.md) · [TVisibilityRangeContainer.md](TVisibilityRangeContainer.md) · [TGfxProperties.md](TGfxProperties.md) · [TMimeticWorldDescriptor.md](TMimeticWorldDescriptor.md) · [TActionCall.md](TActionCall.md)
- 跨文件：[scene.ndfbin #142](../../../docs/GAME_FILE_STRUCTURE.md)；`components.ndfbin #2181`；`gamefx.ndfbin #6829/#6850/#6851/#6853`（VFS EXPR 全扫）
- 社区/仓库：`archive/shelved/projects/editor/zh_labels.json`（TWorldInterface→世界界面）；`archive/research/WRG-Patcher-src/.../NativeValueLayout.h` L94–99、`DocumentReader.h` L35–36、`ReferenceTree.h` L88–117；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（interface/visuals/effects/units：grep 无 TWorldInterface 说明）；`archive/research/rd_mod-src/development/docs/*`（无）。
- web_search 2026-12-22（"Wargame Red Dragon TWorldInterface NDF" / "WorldInterface descriptor mod" / "FX_FeedbackSS offscreen" / "Eugen NDF TWorldInterface World3D HelperVisibility"）：无该类专门文档；只有通用 NDF 工具/Steam 讨论（https://github.com/ev1313/wgrd-cons-tools 、https://steamcommunity.com/app/251060/discussions/0/4516523369474627409 ）。
- 旧 [03-visual.md](../03-visual.md)、[05-identity-logic.md](../05-identity-logic.md)（无 TWorldInterface 专段；旧 deep 段落的 TRAN 读法按 E-001 作废，旧 singleton/read-point 见 §6.3 更正）。

## 13. 覆盖核对

| 项 | 结果 |
|---|---|
| `schema_reference` 声明属性 | 17；`key_fields` 17/17 全名覆盖（集合相等） |
| 实例 | 1 个（#115030），17 字段值逐一核对 |
| 入边 / 出边 | OREF 入 0；有效 OREF 出 11；import 出 6；Bool 1；Map 3 |
| 共享 | 3 个直接目标共享（#18559 5 / #115032 2 / #18436 2）；余 8 个入度 1 |
| 闭包 | 18,364 / 49 类 / 6 跳（含哨兵 18,365）；T-34 交集 0 |
| EXE | RTTI/TSingleton、ctor、17 字段偏移、19 xref 审计；另发现 NDF 未声明槽 +0x44/+0x54/+0x60；3 条旧静态读点/单例更正 |
| 实测 | **未做**（tests 全 not_run；不启动游戏） |
