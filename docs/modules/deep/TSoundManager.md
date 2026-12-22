# TSoundManager — HUD 警报声音管理器（事件键 → THudSoundDescriptor 查找表）

> **状态**：`needs_test` · **置信度**：结构/引用/键值 `确定`；运行期语义 `推测`
> **档案**：[TSoundManager.json](../../../data/modules/deep/TSoundManager.json) · 2026-12-22 · `deep-soundmanager`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。EXE 为 `data/orig/WarGame3.exe.orig` 的只读字符串/xref/反汇编（地址为 VA）。**未运行游戏，`tests` 全部 `not_run`。**

## 0. 一句话

**TSoundManager 是 HUD 警报的“事件字符串 → THudSoundDescriptor”查找表。** 全库唯一 `#18436`，唯一属性 `SoundDescriptors` = 9 对 `MapList`。它本身没有触发条件、优先级、时长或音量，也不是单位模块；同一个 `#18436` 被 **TWorldInterface #115030.HudSoundManager** 与 **TWargameEventInfoManagerDescriptor #114252.HudSoundManager** 共享。9 个 key 再下钻 `THudSoundDescriptor → TSoundDescriptor → TSoundStream → Acknows/Alarms/*.wav`。

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **1**（`#18436`，class_id **36**，top=true，无调试名/短名） |
| 声明属性 | **1**：`SoundDescriptors`（prop 190） |
| 填充 | 1/1（100%） |
| 值 | MapList[9]：9 个唯一 key → THudSoundDescriptor #18437–#18445 |
| 入边 | **2**： `#115030.HudSoundManager`、`#114252.HudSoundManager`（同一对象） |
| 出边 | 9 → 9 THudSoundDescriptor → 5 TSoundDescriptor → 5 TSoundStream |
| 闭包 | **20 对象 / 4 类**（id 连续 18436–18455；top=true 10 / false 10） |
| 共享 | 本对象 2 owner 共享；THudSoundDescriptor 不共享；SD 3/2/2 共享；stream 1:1 |
| T-34-85M #19914 可达 | **0**（不是单位模块） |

## 1. 它做什么 / 它在哪

`TSoundManager` 是“HUD 警报事件名 → 单条 HUD 声音配置”的入口表。它只存 9 个 key 和 9 个 `THudSoundDescriptor` 指针；**触发、优先级、持续窗口、播放哪个 TSoundDescriptor 都在 `THudSoundDescriptor` 上**，不在这里。key 字符串是 EXE 的 HUD 警报分发代码按字面量查的（0xA99180 的 8 个调用点）；9 个 key 与 `TEnumAlertMessageType.Values` 不是同一张表。

```text
TWorldInterface #115030（top=true，0 入边，17 属性；PlayEventMessageSounds=True）
└─ HudSoundManager (prop 1653) ──────────────────────────────┐
                                                              ▼
TUniteDescriptorConstantes #114243（top=true，0 入边）    TSoundManager #18436
└─ TeamUnitDescriptor → TModularUnitDescriptor #114244       （class_id 36，top=true；无 ClassNameForDebug）
   （top=true，_ShortDatabaseName=WargameTeamUnitDescriptor，  │  唯一属性 SoundDescriptors: MapList[9]
     WorldIndex=2，Modules[8]）                                │
   └─ Modules[5]{"EventInfoManager"} → TWargameEventInfoManagerDescriptor #114252
      ├─ ControllerName = "EventInfoManagerController"         │
      ├─ HudSoundManager (prop 1603) ──────────────────────────┘  ← 与 #115030 同一个 #18436
      ├─ SoundAcknowUnitPriority = 1
      └─ SoundAcknowUnitDuration = 5

TSoundManager #18436.SoundDescriptors（序 = 下表）
 ├─ akcnow_destroyed_unit            → THudSoundDescriptor #18437 → TSoundDescriptor #18446 → TSoundStream #18451 → Alerte.wav
 ├─ akcnow_damaged_unit              → #18438 → #18446 → #18451 → Alerte.wav
 ├─ akcnow_zone_secured_by_player   → #18439 → #18447 → #18452 → Objectif_Securise.wav
 ├─ akcnow_zone_lost                → #18440 → #18448 → #18453 → Objectif_NonSecurise.wav
 ├─ akcnow_zone_secured_by_enemy    → #18441 → #18448 → #18453 → Objectif_NonSecurise.wav
 ├─ acknow_supply_captured_by_enemy → #18442 → #18446 → #18451 → Alerte.wav
 ├─ fumigene                        → #18443 → #18449 → #18454 → Fumigene.wav
 ├─ acknow_aerialcorridor_lost      → #18444 → #18450 → #18455 → placeholder_perte_aeroport.wav
 └─ acknow_maritimecorridor_lost    → #18445 → #18450 → #18455 → placeholder_perte_aeroport.wav
```

* **全库只有 1 个 TSoundManager、1 个 TWorldInterface、1 个 TWargameEventInfoManagerDescriptor**（各 1/1）。`#114252` 不是 top-level；`#114244` 和 `#114243` 是 top-level。引用 `#114252` 的对象只有 `#114244.Modules[5]{EventInfoManager}` 一项。
* 只有**经典 WargameTeam** 的 `TModularUnitDescriptor #114244` 有 `EventInfoManager` 槽；另外 3 个 TModularUnitDescriptor（`#114245` 联盟、`#114262` 战略队、`#114263` 战略联盟）的 Modules 都没有这个槽。因此 `#114252.HudSoundManager → #18436` 这条路只在经典 team 模块上出现；`TWorldInterface.HudSoundManager` 是唯一另一个 owner。
* `TWorldInterface` 边上还有 `PlayEventMessageSounds=True`（同一对象的候选总开关）和 `SoundAndMusicSwitchDescriptor → TSoundAndMusicSwitchDescriptor #18514`（另一套声音/音乐系统，不引用本类）。
* **不是单位模块**：T-34-85M #19914 的引用闭包（295 对象）与它的 20 对象闭包交集 0，全库没有单位 Modules → TSoundManager 的边。要改 HUD 提示音，别往 T-34 的 Modules 里塞东西。

## 2. 唯一的声明属性：`SoundDescriptors`

| 属性 (prop id) | 声明类型 | 填充 | 运行时类型 / 偏移 | 值 |
|---|---|---:|---|---|
| `SoundDescriptors` (190) | **MapList** | 1/1 | `TStringFastHashMap<TEugString, refptr<THudSoundDescriptor>>`；TSoundManager 实例 **+0xC**（0xADA840 注册）；运行时实例 0x1C 字节 | 9 对：TableString → THudSoundDescriptor（class 37），#18437–#18445 |

* `PROP` 表里 class_id=36 的声明属性只有 `SoundDescriptors` 这一条；schema_reference 也只有这一条。**没有任何其它标量、对象引用或 TRAN/IMPORT 字段。**
* 声明/序列化类型是 **MapList**，不是 `NDF_DATA_GRAMMAR.md` §3.2 L182 写的 `List`；键是 `TableString`（STRG 索引 **5829–5837**），值是 `ObjectReference`（`(object_id, class_id)` 的 8 字节；这里 class_id=37）。**不是 TRAN 下标**，本类没有 `0x09+0xAAAAAAAA` import 字段，E-001/E-004 的 TRAN 误读不适用。
* RTTI L7164：属性封装是 `TPropertyFastAndDumbReadWriteField<TStringFastHashMap<TEugString, …, refptr<THudSoundDescriptor>>>`（0x1EB5048）。运行时映射不是 NDF 序列化时的简单数组，而是字符串哈希表；顺序/重复/大小写的语义未实测。
* 值**不是 TSoundDescriptor**。直接指向 `TSoundDescriptor` 会错一层：必须 → `THudSoundDescriptor` → `.SoundDescriptor` → `TSoundDescriptor` → `.TheSoundStream` → `FileName`。

### 2.1 9 条 key 全表（序列化顺序）

`file` 均省略前缀 `GameData:/Assets/Sons/Acknows/Alarms/`；`—` = 该字段缺省。

| # | key（原样） | str idx | THudSoundDescriptor | TSoundDescriptor | TSoundStream | file | Latency | Priority | Duration |
|---:|---|---:|---:|---:|---:|---|---:|---:|---:|
| 1 | `akcnow_destroyed_unit` | 5829 | 18437 | 18446 | 18451 | Alerte.wav | 60.0 | 2 | 4 |
| 2 | `akcnow_damaged_unit` | 5830 | 18438 | 18446 | 18451 | Alerte.wav | 60.0 | 2 | 4 |
| 3 | `akcnow_zone_secured_by_player` | 5831 | 18439 | 18447 | 18452 | Objectif_Securise.wav | 5.0 | 4 | 2 |
| 4 | `akcnow_zone_lost` | 5832 | 18440 | 18448 | 18453 | Objectif_NonSecurise.wav | 5.0 | 4 | 2 |
| 5 | `akcnow_zone_secured_by_enemy` | 5833 | 18441 | 18448 | 18453 | Objectif_NonSecurise.wav | 5.0 | 3 | 2 |
| 6 | `acknow_supply_captured_by_enemy` | 5834 | 18442 | 18446 | 18451 | Alerte.wav | — | 3 | 4 |
| 7 | `fumigene` | 5835 | 18443 | 18449 | 18454 | Fumigene.wav | — | 2 | 10 |
| 8 | `acknow_aerialcorridor_lost` | 5836 | 18444 | 18450 | 18455 | placeholder_perte_aeroport.wav | — | 3 | 3 |
| 9 | `acknow_maritimecorridor_lost` | 5837 | 18445 | 18450 | 18455 | placeholder_perte_aeroport.wav | — | 3 | 3 |

* **5 个 `akcnow_` 错拼**：destroyed_unit、damaged_unit、zone_secured_by_player、zone_lost、zone_secured_by_enemy；**3 个正确 `acknow_`**：supply_captured_by_enemy、aerialcorridor_lost、maritimecorridor_lost；第 9 个是 `fumigene`。**不要自动纠正**。8 个 key 在全库只作为这里的 MapList key 出现 1 次；`fumigene` 另在 `TDepictionTemplate #18557.Actions` 出现 1 次（同字符串、无引用边）。
* 9 个 key 都是唯一的，9 个目标也唯一、0 共享；键序就是序列化序。**但运行时 TStringFastHashMap 是否保留顺序未知**，不要用顺序表达优先级。
* 下游：9 个 THudSoundDescriptor 各只有 1 条入边（全来自本 map）；`SoundDescriptor` 指到 5 个 TSoundDescriptor（#18446×3、#18448×2、#18450×2、#18447×1、#18449×1）；5 个 SD 再各指 1 个 stream（5 个不同 wav）。`Settings_Identifier` 全是 `HUD_SOUND_SETTINGS_1_0`；5 个 SD 都没有 `SoundSettingsForLoading` / `UseSpecialLoop`。
* `acknow_supply_captured_by_enemy` 在 EXE 字面量 **0 命中**；但 `TEnumAlertMessageType` 相关的 UI 对象 #2192/#2194/#2200 的 `HUDSound` 字段就是它（见 [TEnumAlertMessageType.md](TEnumAlertMessageType.md)）。最可能是 UI 把它当字符串传进 0xA99180 查表；也可能死键，未测。

## 3. 引用 / 入边 / 共享 / T-34

### 3.1 入边（全库仅 2 条，同一个目标）

| 来源 | 字段 (prop) | 目标 | 说明 |
|---|---|---|---|
| `TWorldInterface #115030`（top=true，0 入边，17 属性） | `HudSoundManager` (1653) | `(18436, 36)` | 同对象还有 PlayEventMessageSounds=True、SoundAndMusicSwitchDescriptor→#18514 |
| `TWargameEventInfoManagerDescriptor #114252`（top=false，唯一入边 #114244） | `HudSoundManager` (1603) | `(18436, 36)` | 同对象有 ControllerName='EventInfoManagerController'、SoundAcknowUnitPriority=1、SoundAcknowUnitDuration=5 |

* **同一个 #18436** 被两条字段共享，不是每 owner 一份。全库只有 `TWorldInterface` 与 `TWargameEventInfoManagerDescriptor` 声明 `HudSoundManager`（PROP id 1653 / 1603）。
* 上游链：`TUniteDescriptorConstantes #114243.TeamUnitDescriptor → TModularUnitDescriptor #114244.Modules[5]{EventInfoManager} → TWargameEventInfoManagerDescriptor #114252 → HudSoundManager → #18436`。`#114243` 与 `#114244` 都是 top-level、无调试名（#114244 有 `_ShortDatabaseName=WargameTeamUnitDescriptor`，WorldIndex=2，Modules 8 项）。
* 与其它“声音总管”**无引用边**：`TAcknowManagerDescriptor #926` 的 18,228 对象闭包、`TSoundAndMusicSwitchDescriptor #18514` 的 18,229 对象闭包都不含 #18436；反过来 #18436 闭包也不含它们。全库 grep `TSoundManager` 只命中本类与这些旁证。

### 3.2 出边、共享与闭包

| 层 | 关系 | 计数 |
|---|---|---:|
| 0 | TSoundManager #18436 → 9 个 THudSoundDescriptor | 9 / 9（不共享） |
| 1 | THudSoundDescriptor.SoundDescriptor → 5 个 TSoundDescriptor | 9 / 5（#18446×3、#18448×2、#18450×2） |
| 2 | TSoundDescriptor.TheSoundStream → 5 个 TSoundStream | 5 / 5（1:1） |
| 3 | TSoundStream.FileName | 5 个不同 .wav |

* **闭包 20 对象 / 4 类**：TSoundManager 1、THudSoundDescriptor 9、TSoundDescriptor 5、TSoundStream 5；BFS 深度 0–3 分别 1 / 9 / 5 / 5。
* **id 连续 18436–18455**；top=true 10（#18436 + THudSoundDescriptor 9），top=false 10（5 SD + 5 stream）。整块没有 `ClassNameForDebug`。
* 共享只发生在 SD 层：#18446（3 条 key：#18437/#18438/#18442）、#18448（#18440/#18441）、#18450（#18444/#18445）；改它们的 `TheSoundStream` / `SoundSettings` 会连带多条警报。5 个 stream 各自只被 1 个 SD 指向。要“只改一条”，克隆那个 SD（及需要时它的 stream）。
* 无出边到 TSoundSettings、TSoundDescriptorList、TSoundHappening、单位/模块；闭包内 **0 个 TRAN/IMPORT 字段**。

### 3.3 T-34-85M 可达性

`TUniteAuSolDescriptor #19914`（`ClassNameForDebug=Unit_T34_85M`）的引用闭包 295 个对象；与本类 20 对象闭包交集 **0**。TSoundManager 不是单位模块，单位 Modules 里没有它的槽。

## 4. 运行期语义线索（EXE 静态，未运行）

> 地址为 `data/orig/WarGame3.exe.orig` 的 VA；xref 来自 `archive/shelved/reverse_engineering/re_xrefs.pkl`。只读反汇编，未执行。

1. **RTTI / 类注册**：`re_rtti.txt` L7141–7142 有 `THudSoundDescriptor@IA@Eugen`、`TSoundManager@IA@Eugen`；L7164 是那个属性封装模板。`TSoundManager` 字符串 VA `0x19AA530` 的 xref 为 `0xAD8313`，位于类注册函数 `0xAD82C0–0xAD8353`：`0x54F140`（parent `0x2011CD4`、ctor/factory `0xADA1D0`）收到 `name='TSoundManager'`、size **0x1C**，把运行时类元写到全局 **`0x20473B8`**。**`0x20473B8` 是类元/工厂对象，不是 NDF 实例。** 类名字符串 xref 只有 `0xAD8313` 这一条（注册处）。
2. **工厂 / 实例布局**：`0xADA1D0–0xADA25D` 从类元分配 0x1C 字节，设 vtable `0x19AA4DC`，清零 `+0xC/+0x10/+0x14/+0x18`。即 **运行时实例 0x1C 字节，`SoundDescriptors` 的 16 字节 TStringFastHashMap 位于 +0xC..+0x1B**。
3. **SoundDescriptors 属性注册**：`0xADA840–0xADA861`：`mov esi,[0x20473B8]`；`push 0xC; push 0; push 'SoundDescriptors'(VA 0x19AA540); call 0xAD0690`；`push eax; call 0x5658A0`。类只注册一个属性；偏移 **+0xC** 与工厂清零区吻合。
4. **查表链**：`0xA99180` 是 HUD 警报闸门（8 个调用点：`0xA98F0D、0xA990B9、0xC008D4、0xC02E43、0xC03057、0xC030BE、0xC030DF、0xC03115`）。它先 `mov eax,[edi+0x20]; mov ecx,[eax+0x18]; call 0xAD8610`。`0xAD8610` **唯一 xref 就在 0xA99198**；它以 `ecx` 为 TSoundManager 指针，读 `[ecx+0xC]` 的 map（`lea edi,[ecx+0xC]`），0x510010 做字符串哈希、0x4DCE10 做桶查找，返回 `[entry+4]` 或 0。返回的 THudSoundDescriptor 随后读 `[+0x18]=Priority`、`[+0x1C]=Duration`；闸门还比较 `[edi+0x38]`（上次优先级）与 `[edi+0x3C]`（截止时钟）。
5. **为什么猜是 `#114252` 的 HudSoundManager**：`TEventInfoManagerModuleDescriptor`（运行时基类，NDF 375 类里没有）在 `0xA97B30` 注册、属性注册 `0xA99C60` 把 `HudSoundManager` 放在 **+0x18**（SoundAcknowUnitPriority +0x1C、SoundAcknowUnitDuration +0x20；size 0x24）。`TWargameEventInfoManagerDescriptor` 在 `0xC0190F–0xC0192A` 以 parent `0x20366E8`（TEventInfoManagerModuleDescriptor）注册（size 0x24，name 0x19BCBEC）。`0xA99180` 的 `[eax+0x18]` 正好与这个字段偏移吻合。**但 `eax`/`this` 的实际运行时类型未证。**
6. **TWorldInterface 一侧**：其属性注册序列（`0xBB96E6` 一带）`PlayEventMessageSounds +0x4C`、`SoundAndMusicSwitchDescriptor +0x50`、……、`HudSoundManager +0x70`（`0xBB9799` 的 `HudSoundManager` xref）。**没有找到读 +0x70 的直接消费点。** `PlayEventMessageSounds` 的字符串 xref 也只在属性注册 `0xBB96EA`，没有消费证据（候选总开关，别当作已证）。
7. **空指针风险**：`0xAD8610` miss 返回 0；`0xA991A7` 紧接着 `mov eax,[eax+0x18]`（读 Priority），**之前没有 `test eax,eax`**。静态上缺 key 会读地址 0x18 → 崩溃，而不是静音（未实测；可能是调用方保证 key 存在）。
8. **没有找到**：`TWorldInterface.HudSoundManager` 的消费点、`#114252` 的 `SoundAcknowUnitPriority/Duration` 的读取点；也未证明 `PlayEventMessageSounds` 被消费。`TSoundManagerWithQueue_Listener` / `sipTSoundManagerWithQueue_Listener` 是 RTTI 里 IA 命名空间的另套声音系统，与本类无关。

## 5. 怎么用 / 怎么改

1. **定位**：全库只有 `#18436` 一个 TSoundManager（无调试名，不能按名字搜）；按类过滤或直接按 id。两条同指它的入口：`TWorldInterface #115030.HudSoundManager`（prop 1653）与 `TWargameEventInfoManagerDescriptor #114252.HudSoundManager`（prop 1603）。`#114252` 在 `TModularUnitDescriptor #114244.Modules[5]{EventInfoManager}`，再往上是 `TUniteDescriptorConstantes #114243.TeamUnitDescriptor`。
2. **只换一条 HUD 警报的音 / 参数**（多数需求）：**不要改 TSoundManager**。按 9 个 key 进对应 `THudSoundDescriptor`，改它（或它指向的 TSoundDescriptor/TSoundStream）；详见 [THudSoundDescriptor.md](THudSoundDescriptor.md)。
3. **换某个 key 对应哪个 THudSoundDescriptor**：直接改 `#18436.SoundDescriptors` 该对的 value 指针（必须 class_id=37 的 THudSoundDescriptor，不是 TSoundDescriptor）。当心下游 SD 共享（§3.2）。
4. **改 key 名之前先读坑**：9 个 key 是 EXE/UI 查表字符串，5 个错拼 `akcnow_`；删/改 key 静态上可能让 0xAD8610 返回 null，紧接着 0xA991A7 无保护读 `[eax+0x18]` → 可能崩溃（未实测）。
5. **拆掉两条 owner 的共享**：克隆 `#18436` 的 MapList（建议把要改的 THudSoundDescriptor 及其下游 SD/stream 一并克隆），只把一个 owner 的 `HudSoundManager` 指到克隆。是否接受非 top-level 克隆、是否只认唯一 top-level，未测。
6. **新增 key**：可以插一对 TableString→THudSoundDescriptor，但 EXE 目前只有 8 个明文 key 字面量（另有 1 条由 UI HUDSound 字符串动态传入的候选）；新 key 不匹配任何查找字符串就不会有人用。不要为了“静音”删 key。
7. **不要挂单位模块**：TSoundManager 不是模块、T-34 不可达。不要把它和 `TAcknowManagerDescriptor #926`（语音应答）、`TSoundAndMusicSwitchDescriptor #18514`（音乐/声音开关）混成同一件事。
8. **改完校验**：9 个 key 唯一且原样、9 个值类为 THudSoundDescriptor、下游 #18437–#18455 连续可解析、5 个 `.wav` 逻辑路径能对应 VFS `.ess`（见 THudSoundDescriptor.md §5）。

## 6. 坑（速查）

* **唯一的 1 个属性只是 9 条 HUD 警报映射**：不是通用音库；开火声在 TSoundHappening/TSoundDescriptor，应答语音在 TAcknowManagerDescriptor #926 的两棵大树，音乐/开关在 TSoundAndMusicSwitchDescriptor #18514。
* **值是 THudSoundDescriptor，不是 TSoundDescriptor**。直接换到 SD 就错了层级。
* **两个 owner 共享同一个 #18436**：改它或其子链 = 改全局 HUD 警报；要局部改先克隆。clone 后是否被引擎接受未测。
* **key 拼写是接口**：5 个 `akcnow_` + 3 个 `acknow_` + `fumigene`；不要纠正。8 个 key 在全库只出现一次（就这里）；`fumigene` 另在 #18557.Actions 出现，别串线。
* **删/改 key 可能崩**：0xAD8610 miss → 0，0xA991A7 无 null 检查读 `[eax+0x18]`（静态推断；未测）。
* **key 是 STRG 索引（5829–5837），不是 TRAN/IMPORT**；本类闭包内没有 `0x09+0xAAAAAAAA` 字段。不要拿 E-001 的 TRAN 名去解释。
* **MapList 运行期是 TStringFastHashMap**：顺序/大小写/重复 key 的语义未知；不要依赖顺序表达优先级。
* **没有调试名/短名**，全库唯一且 top=true；查找靠 class/id/owner 字段。**唯一实例 ≠ 引擎单例 API**：0x20473B8 是运行时类元对象。
* **`#114252.SoundAcknowUnitPriority=1 / SoundAcknowUnitDuration=5` 与 HUD 的 Priority/Duration 无关**；别拿它们当 HUD 默认值。`PlayEventMessageSounds=True` 也只是候选总开关。
* **T-34-85M #19914 不可达**，不是单位模块；不要往单位 Modules 里加 TSoundManager。
* **`HUD_SOUND_SETTINGS_1_0` 没有对应的 TSoundSettings**（5 个 SD 没有 SoundSettingsForLoading）；改这个字符串不能调音量。
* **`acknow_supply_captured_by_enemy` 在 EXE 字面量 0 命中**，但 3 个 UI AlertMessage 的 HUDSound 字段是它；可能 UI 动态查表，也可能死键（未测）。
* **别和 TAcknowManagerDescriptor #926 / TSoundAndMusicSwitchDescriptor #18514 / TSoundManagerWithQueue 混了**：这些都是不同的声音系统。
* **不要以为 NDF 里的“声音管理器”就是声音总线/音量**：本类没有任何音量字段。

## 7. 实验规格（全部 `not_run`；交给统一测试通道）

| ID | 单变量改动（克隆 NDF） | 观察 / 判定 |
|---|---|---|
| **SNDMGR-T1** | `#18436.SoundDescriptors{akcnow_zone_lost}` 的 value #18440 → #18443（fumigene 的 THudSoundDescriptor）；其余 8 对不动 | 触发己方失区。预期改播 Fumigene.wav（并带 #18443 的 P2/D10），证明 0xA99180 查表走本 map；其它 8 个 key 不变 |
| **SNDMGR-T2** | 三组：A 仅 #115030.HudSoundManager 置空；B 仅 #114252.HudSoundManager 置空；C 都保留 | 触发同一警报。0xA99180 的 `[this+0x20]→[+0x18]` 与 #114252 家族偏移 +0x18 吻合 → 猜 B 失效/崩、A 不一定；若 A 也失效则有第二消费点 |
| **SNDMGR-T3** | `akcnow_zone_lost` 改 `zz_zone_lost`（value 仍 #18440），其余不动 | 触发失区。按静态代码 0xAD8610 miss→0、0xA991A7 未判空 → 预期崩溃/异常而非静音；若静音说明有保护 |
| **SNDMGR-T4** | A 删 `fumigene` 项；B 清空 SoundDescriptors 为 MapList[0] | 分别触发 fumigene 与普通警报。看缺项/空表是崩溃、静音还是加载失败 |
| **SNDMGR-T5** | 克隆 #18436 的 map 为新 manager；把新 map 的 aerial/maritime corridor 两项都指 #18443；仅把 #114252.HudSoundManager 指新 manager（#115030 仍原）。再测只改 #115030 的对照 | 验证克隆 manager 是否被采用、哪个 owner 路径生效、拆分共享是否可行；若未生效先查 top-level 标志 |
| **SNDMGR-T6** | 末尾追加重复 key `akcnow_zone_lost` → #18443（原第 4 项仍在）；另把 9 对重排一次 | 触发失区。看重复 key 谁胜出/是否报错，以及顺序是否影响查表 |
| **SNDMGR-T7** | key 大小写 `akcnow_zone_lost` → `AKCNOW_ZONE_LOST` | 触发失区。验证 TStringFastHashMap 是否区分大小写 |
| **SNDMGR-T8** | key `acknow_supply_captured_by_enemy` 的 value #18442 → #18443（Fumigene） | 触发己方 FOB/补给车被俘获（UI #2192/#2194/#2200 的 HUDSound 是此 key，EXE 无字面量）。响 Fumigene 则证明 UI 按字符串查本表 |
| **SNDMGR-T9** | value #18440 (18440,37) → TSoundDescriptor #18446 (18446,31)；对照只改 id 不改 class 的 (18446,37) | 看加载器是否校验 ObjectReference.class_id、错类会拒绝/崩溃/误读 |
| **SNDMGR-T10** | 复制 #18436 为 #newA(top=true)、#newB(top=false)，不改 owner；再把 #115030.HudSoundManager 指它（#114252 保留原） | 验证 top-level 标记与未被引用的 manager 是否被实例化；新增 manager 是否必须 top、引擎是否只认 #18436 |

## 8. 不确定项（open_questions 摘要）

1. **0xA99180 的 this / [this+0x20] 是谁**：只靠 `[eax+0x18]` 与 TEventInfoManagerModuleDescriptor.HudSoundManager 的 +0x18 吻合来推测；它是否真读 #114252 runtime 的 HudSoundManager？未证。
2. **TWorldInterface.HudSoundManager (+0x70) 的消费点**没找到：为何有两个 owner？置空哪一个会怎样？只有经典 WARGAME Team 的 #114244 有 EventInfoManager → 战略/联盟模式是否不播这条 HUD 警报，还是用 TWorldInterface 的？未测。
3. **共享原因**：只有 1 个 TSoundManager、两个 owner 同指它，是设计还是复制未拆？分别改到 clone 会否破坏存档/同步？未测。
4. **缺 key / 空表 / manager=null**：0xA991A7 无 null 检查 → 是否崩溃？还是静音/上层保护？
5. **MapList → TStringFastHashMap 的语义**：大小写、空白、重复 key 取舍、顺序是否重要？
6. **新增 key 是否可用**：EXE 只有 8 个明文 key + 1 条 UI HUDSound 动态候选；其它脚本/事件/Mod 会不会查这张表？新 key 是否必须被 AlertMessage.HUDSound 引用？
7. **`acknow_supply_captured_by_enemy`**：EXE 0 命中；UI #2192/#2194/#2200 的 HUDSound 却指向它 → UI 动态查表还是死键？未测。
8. **类型约束**：value 的 ObjectReference 带 class 37，加载器是否校验？写 TSoundDescriptor(31) 或错 class 会怎样？
9. **top-level / 实例化**：必须 top=true 吗？克隆一个 top=false 的 manager、或新加未引用的 top manager 会被采用吗？
10. **其它读取路径**：是否还有反射/通用 getter/模板化 lookup/UI/脚本读取 SoundDescriptors？直接静态 xref 只能证明 0xAD8610 的 0xA99198 这一条。
11. **#114252 的 SoundAcknowUnitPriority=1 / Duration=5 的真正用途**：与 HUD 的 Priority/Duration 是否真的无关？0xA99180 只读 THudSoundDescriptor 的 +0x18/+0x1C。
12. **PlayEventMessageSounds=True** 是否 HUD 警报总开关？没有消费证据；与 #18514 的音乐/声音开关/音量如何组合未知。
13. **错拼与大小写/别名的完整集合**：5 个 akcnow + 3 个 acknow + fumigene 是已见；是否还有别的拼法或大小写路径未穷尽？
14. **TEventInfoManagerModuleDescriptor / Twargame runtime 类完整布局**：NDF 只有 TWargameEventInfoManagerDescriptor；基类在 NDF 375 类外。本档只确认 HudSoundManager 的 +0x18 与家族吻合，ControllerName 的完整基类/偏移未逐字段解完。
15. **两个 owner 各用不同 TSoundManager 克隆**是否被允许（拆共享）？引擎是否有“唯一 top-level manager”约束？

## 9. 证据与来源

* **数据**：`data/ndf/everything.ndfbin` 全量重算（SHA-256 见上）：1 个 TSoundManager #18436（class_id 36、top=true、无 ClassNameForDebug/_ShortDatabaseName），PROP 表 class_id=36 仅 `SoundDescriptors`（pid 190）；`schema_reference` objects=1、used/total=1/1、fill 1.0、samples `MapList[9]`；`docs/UNIT_SCHEMA.md` L506 一致。144 个单实例类之一（231 个类对象更多）。
* **引用**：递归扫描全库（含 Map/MapList 键与值）的 385,812 个 ObjectReference 叶子 → 指向 #18436 仅 2 条（#115030.HudSoundManager / #114252.HudSoundManager，都 (18436,36)）；出边 9 条 → 9 个 THudSoundDescriptor（各 1 入边）；闭包 20 对象 / 4 类 / 深度 1-9-5-5 / id 连续 18436–18455 / top 10:10；T-34 #19914 闭包 295 交集 0；#926 闭包 18,228、#18514 闭包 18,229 都不含 #18436。
* **上游**：#114252 唯一入边 = #114244.Modules[5]{EventInfoManager}；#114244 top=true（_ShortDatabaseName=WargameTeamUnitDescriptor, WorldIndex=2, Modules 8）；#114244 唯一入边 = #114243.TeamUnitDescriptor（top=true, 0 入边）；#115030 top=true 0 入边 17 属性（PlayEventMessageSounds=True、SoundAndMusicSwitchDescriptor→#18514）。另外 3 个 TModularUnitDescriptor 没有 EventInfoManager 槽。
* **字符串**：9 个 key 中 8 个全库只作 MapList key 1 次；`fumigene` 2 次（另为 #18557.Actions 键）；`acknow_supply_captured_by_enemy` EXE 0 命中但在 UI #2192/#2194/#2200 的 HUDSound 里。
* **EXE**：RTTI L7141–7142 / L7164（属性类型）/ L6961 / L8237；字符串 xref：`TSoundManager` 0x19AA530→0xAD8313、`SoundDescriptors` 0x19AA540→0xADA84B、`HudSoundManager` 0x19A80F4→0xA99C6B 与 0xBB9799；类注册 0xAD82C0–0xAD8353；工厂 0xADA1D0（0x1C 字节，vtable 0x19AA4DC）；属性注册 0xADA840（+0xC）；查表 0xA99180→0xAD8610（唯一 xref 0xA99198），读 Priority +0x18 / Duration +0x1C；8 个调用点；0xA991A7 空指针风险；TWorldInterface 字段偏移 +0x4C/+0x70，TEventInfoManagerModuleDescriptor +0x18/+0x1C/+0x20。0x54F140 的 parent/ctor/name/size 参数约定见 `archive/shelved/docs/archive/handover/RE_FILEREAD_INVENTORY.md` L3373。
* **前档**：[THudSoundDescriptor.md](THudSoundDescriptor.md) / [.json](../../../data/modules/deep/THudSoundDescriptor.json)、[TSoundDescriptor.md](TSoundDescriptor.md)、[TAcknowManagerDescriptor.md](TAcknowManagerDescriptor.md)、[TModularUnitDescriptor.md](TModularUnitDescriptor.md)、[TEnumAlertMessageType.md](TEnumAlertMessageType.md)、[TGfxDescriptorTexte.md](TGfxDescriptorTexte.md)、[TScriptZoneManagerDescriptor.md](TScriptZoneManagerDescriptor.md)。
* **规范 / schema**：[DEEP_PLAN.md](../DEEP_PLAN.md) §2–§3；[DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001/E-004（本类不适用，记录以防误读）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.2–3.3（L182 的 `List` 有误）；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L506/L577/L588；[schema_reference.json](../../../data/reports/schema_reference.json)。
* **社区/文档检索**：`docs/modules/03-visual.md`、`00-overview.md` 无 TSoundManager/HudSoundManager 条目；`archive/research`（WGRD-Mod-Toolkit、rd_mod-src 等）grep `TSoundManager|HudSoundManager|SoundDescriptors` → **0 命中**；Web 搜索 `"TSoundManager" "Wargame Red Dragon"`、`"HudSoundManager" Wargame Red Dragon`、`"SoundDescriptors" NDF Wargame` → **无直接资料**（只返回通用音频/其它引擎同名类）。**本档语义来自 NDF 数据 + EXE 静态，不是社区说明。**
* **只读**：未启动游戏、未改 NDF/资源、未改本文与 JSON 以外文件；tests 全 not_run。

## 10. 订正

* `docs/NDF_DATA_GRAMMAR.md` §3.2 L182 把 `TSoundManager { SoundDescriptors: List }` 写成 **List**；实际（schema_reference 的 `type=MapList`、NDF 值类型 18、9 个 TableString→ObjectReference 对）是 **MapList**，value 是 `THudSoundDescriptor` 而不是 `TSoundDescriptor`。
* “声音管理器”直译容易与 `TAcknowManagerDescriptor #926` 混淆：本类只管 HUD 警报 9 键；#926 是两棵应答语音树的总管（18,228 对象），`TSoundAndMusicSwitchDescriptor #18514` 是音乐/声音开关；它们都不引用 #18436，也不被 #18436 引用。
* 本类闭包无 `0x09+0xAAAAAAAA` import 字段（MapList 键是 STRG 索引 **5829–5837** 的 TableString）；E-001/E-004 的旧 `TRAN[n]` 读法不适用于本档；不要把它们当 TRAN 下标。
* 不要把它叫“引擎单例 API”：NDF 全库确实只有 1 个对象、被两个 owner 共享，但 EXE 0x20473B8 是运行时类元注册对象（工厂 0xADA1D0）；RTTI 里另有 `IA::Eugen::TSoundManagerWithQueue_Listener` 等不同系统。
