# THudSoundDescriptor — HUD 声音描述符

> **状态**：`needs_test` · **置信度**：结构/数值 `确定`；运行期语义 `推测`
> **档案**：[THudSoundDescriptor.json](../../../data/modules/deep/THudSoundDescriptor.json) · 2026-12-21 · `deep-hudsound`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类 / 1,996 属性）全量只读复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；资源存在性另核对 [vfs_index.json](../../../data/reports/vfs_index.json)。另对 `data/orig/WarGame3.exe.orig`（30,103,040 B）做了只读字符串/xref/反汇编核对。**本轮不启动游戏，`tests` 全部 `not_run`。**

## 0. 一句话

**全库只有 9 条的 HUD 警报提示音配置表。** 唯一的 `TSoundManager #18436` 用 9 个事件 key 指向它们；每条 = 一个 `TSoundDescriptor`（→ `TSoundStream` → 一条 `Acknows/Alarms/*.wav`）+ `Priority` / `Duration` + 可选 `Latency`。不是单位模块；T-34-85M 不可达。

| 项目 | 全库复算结果 |
|---|---:|
| 实例 | **9**（#18437–#18445，连续；class_id 37） |
| 对象数排名 | 第 **148** / 375 类（147 个类更多） |
| 声明属性 | **4**：SoundDescriptor(191)、Latency(192)、Priority(193)、Duration(194) |
| 填充 | 9 / 5 / 9 / 9 |
| top-level / 有调试名 | 9 / 0 |
| 入边 | **9**，全部来自 `TSoundManager #18436.SoundDescriptors` 的 9 个 key |
| 出边 | 9 → **5** 个 TSoundDescriptor → **5** 个 TSoundStream → **5** 个 `.wav` |
| 共享 | THudSoundDescriptor 0；TSoundDescriptor 3/2/2 共用；stream 1:1 |
| T-34-85M 可达 | **0**（单位引用树不可达） |

## 1. 它做什么 / 它在哪

`THudSoundDescriptor` 是“一条 HUD 警报提示”的播放参数包。它**不声明触发条件**（没有事件 id、条件、布尔开关、时间表），只在 `TSoundManager.SoundDescriptors` 这个 **事件 key → 描述符** 的 MapList 里占一个位置。key 字符串由 EXE 的警报分发代码使用（见 §6）；本类只回答“这个 key 响了播什么、多急、占多久”。

```text
TUniteDescriptorConstantes #114243（top-level）
└─ TeamUnitDescriptor → TModularUnitDescriptor #114244（_ShortDatabaseName=WargameTeamUnitDescriptor, WorldIndex=2）
   └─ Modules[5]{"EventInfoManager"} → TWargameEventInfoManagerDescriptor #114252
      ├─ ControllerName = "EventInfoManagerController"
      ├─ HudSoundManager → TSoundManager #18436
      └─ SoundAcknowUnitPriority = 1, SoundAcknowUnitDuration = 5   （另一组近亲字段，无引用边）

TWorldInterface #115030（top-level；PlayEventMessageSounds=True）
└─ HudSoundManager → TSoundManager #18436     ← 与上面同一个对象

TSoundManager #18436  （唯一声明属性 SoundDescriptors: MapList，9 项，无调试名）
└─ {"akcnow_destroyed_unit" … "acknow_maritimecorridor_lost"} → THudSoundDescriptor #18437 … #18445
   ├─ SoundDescriptor → TSoundDescriptor #18446 … #18450
   │   ├─ Settings_Identifier = "HUD_SOUND_SETTINGS_1_0"（5/5）
   │   └─ TheSoundStream → TSoundStream #18451 … #18455（→ FileName，5 个 .wav）
   ├─ Priority : UInt32（9/9）
   ├─ Duration : UInt32（9/9）
   └─ Latency  : Float64（5/9，可选）
```

* 这 20 个对象占据一个**连续 id 块 18436–18455**：`TSoundManager #18436` → 9 个 `THudSoundDescriptor #18437–#18445` → 5 个 `TSoundDescriptor #18446–#18450` → 5 个 `TSoundStream #18451–#18455`。整块都**没有 `ClassNameForDebug`/短名**，只能靠 id 或 Map key 定位。
* 9 个 THudSoundDescriptor 全是 **top-level**；5 个 TSoundDescriptor 和 5 个 TSoundStream 不是 top-level。
* 两个 owner 都指 `TSoundManager #18436` 同一个对象：`TWorldInterface #115030.HudSoundManager`（top-level）与 `TWargameEventInfoManagerDescriptor #114252.HudSoundManager`（#114252 在 `#114244.Modules[5]`，再向上是 `#114243.TeamUnitDescriptor`）。
* `TWorldInterface.PlayEventMessageSounds = True` 是同一对象上的候选总开关；`#114252.SoundAcknowUnitPriority=1`、`SoundAcknowUnitDuration=5` 是**另一组名字相近字段**（单位 ack），和本类 9 条的 Priority/Duration **无引用边**，不能当 HUD 默认值。

## 2. 四个声明属性（全部）

| 属性 (prop id) | 类型 | 填充 | 值分布 | 一句话 |
|---|---|---:|---|---|
| `SoundDescriptor` (191) | ObjectReference → TSoundDescriptor | 9/9 | 5 个不同目标：#18446×3 · #18448×2 · #18450×2 · #18447×1 · #18449×1 | 播哪个声音（→ stream → wav） |
| `Latency` (192) | Float64 | **5/9** | 60.0×2、5.0×3、缺省×4 | 疑为同条再播间隔/冷却；未验 |
| `Priority` (193) | UInt32 | 9/9 | 4×2、3×4、2×3 | 更高优先级可抢占（EXE 推断） |
| `Duration` (194) | UInt32 | 9/9 | 2×3、3×2、4×3、10×1 | 占用/持续窗口（EXE 推断；×5.0 的时钟单位未知） |

每对象只有 3 或 4 个属性：4 字段组合 **5** 条（#18437–#18441）、无 Latency 的 3 字段组合 **4** 条（#18442–#18445）；序列化顺序与声明顺序一致：`SoundDescriptor, [Latency,] Priority, Duration`。无未知 prop。

### 2.1 `SoundDescriptor`

* 必填（9/9）。9 条边落在 5 个 TSoundDescriptor；这 5 个 SD 的**全部入边都来自本类**（HUD-only）。
* 5 个 SD 各只有 2 个属性：`Settings_Identifier`（全是 `HUD_SOUND_SETTINGS_1_0`）与 `TheSoundStream`。**没有** `SoundSettingsForLoading`、**没有** `UseSpecialLoop`（和开火/连续命中 SD 不同）。
* `TheSoundStream` → 5 个 TSoundStream（各 1 条入边），每个 TSoundStream 只有 `FileName`。
* **改法**：只换音频 → 克隆该 SD 及其 TSoundStream、改 `FileName`，再把本条 `SoundDescriptor` 指过去。也可把指针改到另一个已有 SD（省事但共享）。**不要直接改共享 SD 的 TheSoundStream 而以为只影响一条**（见 §4.2）。

### 2.2 `Latency`

* 可选，5/9 有值：**60.0×2**（#18437 `akcnow_destroyed_unit`、#18438 `akcnow_damaged_unit`）、**5.0×3**（#18439 `akcnow_zone_secured_by_player`、#18440 `akcnow_zone_lost`、#18441 `akcnow_zone_secured_by_enemy`）；缺省 4 条（#18442–#18445）。没有 0 值。
* 语义未实测。名字直译“延迟/潜伏”，数值呈“60 秒 vs 5 秒”的冷却样式；最可能是**同一条 HUD 警报再次播放的最短间隔/去抖**（是否以秒计未知）。**缺省不等于 0**，默认行为未知。
* 全库只有本类有名为 `Latency` 的字段（schema 中的 `Latency` 唯一类）。
* **改法**：只做实验。克隆或备份 NDF 后把 #18437 的 60.0 改 1.0 / 删除，或改 `#18444`（本来缺省）加 5.0，观察同一警报的触发密度。

### 2.3 `Priority`

* 必填。**2×3**（#18437 destroyed、#18438 damaged、#18443 fumigene）、**3×4**（#18441 zone secured by enemy、#18442 supply、#18444 aerial lost、#18445 maritime lost）、**4×2**（#18439 zone secured by player、#18440 zone lost）。
* EXE 0xA99180 把新条目的 `Priority` 与上一次记录的优先级比较：**更高才放行**；不更高则要看上一次的 `Duration` 截止时间是否已过。这是“高优先级提示可打断低优先级提示”的闸门，不是音量。
* 与 `TAcknowUnitDescriptor.Priority`、`TAcknowHQIntelDescriptor.Priority` 只是同名（不同类、不同 prop、无引用边）。

### 2.4 `Duration`

* 必填。**2×3**（#18439、#18440、#18441）、**3×2**（#18444、#18445）、**4×3**（#18437、#18438、#18442）、**10×1**（#18443 fumigene）。
* EXE 0xA99180 读取它，乘 `5.0`、取整后加到当前时钟，作为新的截止时间；截止之前，优先级不更高的下一条 HUD 警报会被挡下。**单位未确认**：不要直接当秒，也不是 wav 的文件时长。
* 全库另一个叫 `Duration` 的字段是 `TMacroActionDescriptor_Wait.Duration`（prop 1895，UInt32，17 条，10–480）——同名不同 prop、无关。⚠️ [TMacroActionDescriptor_Wait.md](TMacroActionDescriptor_Wait.md) L259/L263 把本类 Duration 写成 **Int32** 是笔误：schema 与实际 `value.type` 都是 **UInt32**（type 3）。

### 2.5 字段组合

| 组合 | 条数 | ids |
|---|---:|---|
| SoundDescriptor + Latency + Priority + Duration | 5 | #18437–#18441 |
| SoundDescriptor + Priority + Duration | 4 | #18442–#18445 |

## 3. 9 个实例全表

`key` 顺序 = `TSoundManager #18436.SoundDescriptors` 的 MapList 序列化顺序。`Latency = —` 表示字段缺省。

| # | key（原样，别改拼写） | THudSoundDescriptor | TSoundDescriptor | TSoundStream | FileName（`GameData:/Assets/Sons/…`） | Latency | Priority | Duration |
|---:|---|---:|---:|---:|---|---:|---:|---:|
| 1 | `akcnow_destroyed_unit` | 18437 | 18446 | 18451 | `Acknows/Alarms/Alerte.wav` | 60.0 | 2 | 4 |
| 2 | `akcnow_damaged_unit` | 18438 | 18446 | 18451 | `Acknows/Alarms/Alerte.wav` | 60.0 | 2 | 4 |
| 3 | `akcnow_zone_secured_by_player` | 18439 | 18447 | 18452 | `Acknows/Alarms/Objectif_Securise.wav` | 5.0 | 4 | 2 |
| 4 | `akcnow_zone_lost` | 18440 | 18448 | 18453 | `Acknows/Alarms/Objectif_NonSecurise.wav` | 5.0 | 4 | 2 |
| 5 | `akcnow_zone_secured_by_enemy` | 18441 | 18448 | 18453 | `Acknows/Alarms/Objectif_NonSecurise.wav` | 5.0 | 3 | 2 |
| 6 | `acknow_supply_captured_by_enemy` | 18442 | 18446 | 18451 | `Acknows/Alarms/Alerte.wav` | — | 3 | 4 |
| 7 | `fumigene` | 18443 | 18449 | 18454 | `Acknows/Alarms/Fumigene.wav` | — | 2 | 10 |
| 8 | `acknow_aerialcorridor_lost` | 18444 | 18450 | 18455 | `Acknows/Alarms/placeholder_perte_aeroport.wav` | — | 3 | 3 |
| 9 | `acknow_maritimecorridor_lost` | 18445 | 18450 | 18455 | `Acknows/Alarms/placeholder_perte_aeroport.wav` | — | 3 | 3 |

**分布计数**

* Priority：`2`→#18437 #18438 #18443；`3`→#18441 #18442 #18444 #18445；`4`→#18439 #18440。
* Duration：`2`→#18439 #18440 #18441；`3`→#18444 #18445；`4`→#18437 #18438 #18442；`10`→#18443。
* Latency：`60.0`→#18437 #18438；`5.0`→#18439 #18440 #18441；缺省→#18442 #18443 #18444 #18445。

**拼写与键异常**

* 5 个 key 把 acknowledge 拼成 **`akcnow_…`**：`akcnow_destroyed_unit`、`akcnow_damaged_unit`、`akcnow_zone_secured_by_player`、`akcnow_zone_lost`、`akcnow_zone_secured_by_enemy`；另 3 个是正确的 **`acknow_…`**：`acknow_supply_captured_by_enemy`、`acknow_aerialcorridor_lost`、`acknow_maritimecorridor_lost`；第 9 个是 `fumigene`。**别自动纠错/统一**。
* key 长度：21 / 19 / 29 / 16 / 28 / 31 / 8 / 26 / 28。
* 这 9 个 key 在 NDF 字符串表各只有 1 个字符串条目；作为值被引用的次数：除 `fumigene` 为 2（另一次是 `TDepictionTemplate #18557.Actions` 的 key，与本表无关）外均为 1。**`acknow_supply_captured_by_enemy` 在 exe 字符串表 0 命中**（其余 8 个均在，见 §6）。
* `fumigene` 同名不同用途：`TDepictionTemplate #18557`（top=false）的 `Actions{["fumigene"]} → TSequencingActionHappening #18563`，与 TSoundManager 的 HUD 映射无引用边。

## 4. 引用 / 入边 / 共享 / T-34

### 4.1 入边（全库只有 9 条）

| 来源 | 边数 | 目标 | 说明 |
|---|---:|---|---|
| `TSoundManager #18436.SoundDescriptors` | **9** | 9 个不同 THudSoundDescriptor | MapList：TableString → ObjectReference；9 条边/9 个不同目标，0 共享；每个对象仅 1 条入边 |
| 其它任何对象 | 0 | — | 无模板/单位/模块引用 |

* 9 个 MapList key 顺序见 §3（`akcnow_destroyed_unit` 开头，`acknow_maritimecorridor_lost` 结尾）。
* `TSoundManager #18436` 的唯一属性 `SoundDescriptors`（MapList，9 对）是**直接**指向本类，**不是**直接指向 TSoundDescriptor（详见 [TSoundDescriptor.md](TSoundDescriptor.md) pitfall 16）。
* `TSoundManager #18436` 的入边 2 条来自 `TWorldInterface #115030.HudSoundManager` 和 `TWargameEventInfoManagerDescriptor #114252.HudSoundManager`；同一个对象被两个 owner 共用。
* **T-34-85M #19914 不可达**：它的引用树（模块/外观/Depiction/武器）里没有 TSoundManager/THudSoundDescriptor。这不是可挂单位的模块，不要往单位 Modules 里加。
* 全库没有其它类声明 `HudSoundManager`：只有 `TWorldInterface`（prop 1653）与 `TWargameEventInfoManagerDescriptor`（prop 1603）。

### 4.2 出边、共享

| 目标 | 关系 | 计数 |
|---|---|---:|
| TSoundDescriptor | 9 条 SoundDescriptor 边 → 5 个 SD | 9 条 / 5 目标 |
| TSoundStream | 5 个 SD 的 TheSoundStream → 5 个 stream | 5 条 / 5 目标（1:1） |
| TSoundSettings / List / TRAN | 无 | 0 |

**共享的准确形状**（只在这一层发生）：

| THudSoundDescriptor | 目标 SD | SD 被几条 THudSoundDescriptor 共用 |
|---:|---:|---|
| #18437 akcnow_destroyed_unit | #18446 | **3**（#18437、#18438、#18442） |
| #18438 akcnow_damaged_unit | #18446 | 同上 |
| #18439 akcnow_zone_secured_by_player | #18447 | 1 |
| #18440 akcnow_zone_lost | #18448 | **2**（#18440、#18441） |
| #18441 akcnow_zone_secured_by_enemy | #18448 | 同上 |
| #18442 acknow_supply_captured_by_enemy | #18446 | 3（同 #18437） |
| #18443 fumigene | #18449 | 1 |
| #18444 acknow_aerialcorridor_lost | #18450 | **2**（#18444、#18445） |
| #18445 acknow_maritimecorridor_lost | #18450 | 同上 |

* 9 个 THudSoundDescriptor **不共享**（各 1 入边），但其 SD 与 stream 是共用的：改 #18446 的 `TheSoundStream` 会同时改变 destroyed / damaged / supply 三条；改 #18448 会影响 zone_lost / zone_secured_by_enemy；改 #18450 会影响空中/海上走廊失守。
* 5 个 stream 各自只有一个 SD 入边（#18446→#18451、#18447→#18452、#18448→#18453、#18449→#18454、#18450→#18455）；5 个 FileName 全是不同字符串。
* 想“只改一条”：克隆那个 SD（必要时连它的 stream 一起克隆），再接回本行 `SoundDescriptor`。

### 4.3 字符串 / 标签异常

* `HUD_SOUND_SETTINGS_1_0`：NDF 字符串表索引 5838，仅 1 项；作为值出现 5 次（5 个 SD 的 `Settings_Identifier`）。全库 25 个 `TSoundSettings.Identifier` 无一等于它，也不存在别的对象叫这个名字（见 [TSoundSettings.md](TSoundSettings.md)）。→ 它在这条链上只是标签，**没有指针解析到设置对象**。
* `fumigene`：见 §3；在 `TDepictionTemplate #18557.Actions` 另有同名动作 key，不要串线。
* `acknow_supply_captured_by_enemy`：exe 0 命中（§6），可能是死键。

## 5. TSoundDescriptor 层（HUD-only 的 5 个）

| SD | Settings_Identifier | TheSoundStream | FileName | 被哪些 HUD key 用 |
|---:|---|---:|---|---|
| #18446 | HUD_SOUND_SETTINGS_1_0 | #18451 | `Acknows/Alarms/Alerte.wav` | destroyed、damaged、supply (3) |
| #18447 | HUD_SOUND_SETTINGS_1_0 | #18452 | `Acknows/Alarms/Objectif_Securise.wav` | zone_secured_by_player (1) |
| #18448 | HUD_SOUND_SETTINGS_1_0 | #18453 | `Acknows/Alarms/Objectif_NonSecurise.wav` | zone_lost、zone_secured_by_enemy (2) |
| #18449 | HUD_SOUND_SETTINGS_1_0 | #18454 | `Acknows/Alarms/Fumigene.wav` | fumigene (1) |
| #18450 | HUD_SOUND_SETTINGS_1_0 | #18455 | `Acknows/Alarms/placeholder_perte_aeroport.wav` | aerial lost、maritime lost (2) |

* 5 个 SD **都只有 2 个属性**（`Settings_Identifier`, `TheSoundStream`）；**都不是**带 `SoundSettingsForLoading` / `UseSpecialLoop` 的开火类 SD。所以这条链上不存在 TSoundSettings 的 3D/衰减/音量/音高/循环设置。
* 它们在全库 6,117 个 TSoundDescriptor 中属于 [TSoundDescriptor.md](TSoundDescriptor.md) §1 的 **HUD 桶（5 个）**；全部入边都只有本类。5 个 stream 也各自只有这 1 个 SD 入边。
* **`.wav`→`.ess`**（VFS 全核对 5/5；全部是 `Acknows/Alarms` 目录）：

| 逻辑 FileName | 包内 `.ess` | 字节 | MD5 |
|---|---|---:|---|
| `Alerte.wav` | `allplatforms/sound/assets/sons/acknows/alarms/alerte.ess` | 24,623 | 1dd4ee5a3b26b37decf9b5afe322caab |
| `Objectif_Securise.wav` | `…/objectif_securise.ess` | 23,543 | 1f5a76c7126dcfc8a4e376cd0b439bf0 |
| `Objectif_NonSecurise.wav` | `…/objectif_nonsecurise.ess` | 11,176 | a1397072ab542e37cb7e8578a618625f |
| `Fumigene.wav` | `…/fumigene.ess` | 12,327 | a814da187753d4e100287ffcbfe24ed3 |
| `placeholder_perte_aeroport.wav` | `…/placeholder_perte_aeroport.ess` | 19,637 | 2d714f9c7f73c801088d21ca03ece301 |

* 只看文件名：`placeholder_perte_aeroport.wav` 是“机场丢失占位”，同时被空中走廊失守与海上走廊失守两条 HUD key 共用——原版数据就是这样，不是分析串线。
* 这 5 个 wav 是 HUD 警报；`Settings_Identifier` 虽然带 HUD，但**没有可解析的 TSoundSettings**，是否 2D、音量/总线都未知。

## 6. 运行期语义线索（EXE 静态，未运行，均为推断）

> 所有地址来自 `data/orig/WarGame3.exe.orig` 的只读反汇编/字符串/xref（`re_xrefs.pkl` 里 xref 地址是 VA）。**没有实机测试**；`eax` 的“就是 THudSoundDescriptor”靠字段偏移吻合推断。

1. **RTTI 与类注册**：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L7141–7142 有 `THudSoundDescriptor`、`TSoundManager`；字符串 VA 0x19AA504 / 0x19AA530，xref 0xAD81B3 / 0xAD8313 分别创建类元对象并写入全局 0x20473B4 / 0x20473B8。
2. **四字段的偏移**：0xADA770 用全局 0x20473B4 注册 THudSoundDescriptor 的属性，依次把 `SoundDescriptor`、`Latency`、`Priority`、`Duration` 注册到偏移 **0xC / 0x10 / 0x18 / 0x1C**——与 4 字节引用 + 8 字节 Float64 + UInt32 + UInt32 完全吻合。`TSoundManager.SoundDescriptors` 的 getter 注册在 0xADA840（偏移 0xC）。
3. **HUD 警报 key 的 xref（9 个 key 中 8 个在 EXE 出现；7 个字面量在 0xA99180 前 push，另有 1 个额外动态调用点）**：

| key | 硬编码字符串 xref → 0xA99180 调用点 |
|---|---|
| `akcnow_damaged_unit` | 0xA98EF3 → 0xA98F0D |
| `akcnow_destroyed_unit` | 0xA990A2 → 0xA990B9 |
| `akcnow_zone_secured_by_player` | 0xC02E29 → 0xC02E43 |
| `akcnow_zone_lost` | 0xC030C8 → 0xC030DF |
| `akcnow_zone_secured_by_enemy` | 0xC030FB → 0xC03115 |
| `acknow_aerialcorridor_lost` | 0xC0303D → 0xC03057 |
| `acknow_maritimecorridor_lost` | 0xC030A4 → 0xC030BE |
| `acknow_supply_captured_by_enemy` | **exe 整串 0 命中**（只有 NDF 有） |
| （额外动态调用点，不属上面 9 个字面量） | 0xC008D4 调用点的 key 来自运行时对象 `+0x1C`，不是字面量 |

`fumigene` 有 4 处 xref（0xAA08E4、0xAA686B、0xAAA629、0x1308036），不在上述 0xA99180 的调用点旁。

4. **0xA99180 的疑似闸门**（被恰 8 个调用点调用，参数是刚拼好的 key 字符串）：
   * 入口用 `0xAD8610` 做哈希查找（re_xrefs 里该函数的唯一 xref 就在 0xA99180 内）；对返回的对象读 `[eax+0x18]` 与 `[eax+0x1C]`——**正是** Priority/Duration 的注册偏移。
   * 比较 `[this+0x38]` 与“新优先级”（更大则放行）以及 `[this+0x3C]` 与当前时钟（未到期则返回）；放行后取 Duration × **5.0**（浮点常量 0x194BEA0），取整加到当前时钟，写入截止时间，并把优先级写入 `[this+0x38]`。
   * 把它读作“**若新 Priority 更高可抢占；否则要等上一条的 Duration 窗口过去**”的全局 HUD 警报去抖/抢占闸门（推测）。`[this+0x38]` / `[this+0x3C]` 所在对象、时钟单位、是否严格 `>` 比较都未证。**Latency 在这段代码中没有被读取**——它的消费点还没找到，语义仍是开放问题。
5. **AlertMsg 枚举并列**：`TEnumAlertMessageType #125790.Values` 有 17 个 `AlertMsg_*` 字符串（`AlertMsg_Per_UniteDetruite`、`AlertMsg_Zone_SecuredByPlayer`、`AlertMsg_Zone_Lost`、`AlertMsg_Zone_SecuredByEnemy`、`AlertMsg_Aeri_AerialCorridorLost`、`AlertMsg_Mari_MaritimeCorridorLost`…）。0xC02E2x–0xC030xx 的警报分发函数**同时** push `AlertMsg_*` 文本 key 和本类的 HUD key——两套 key 是两个并列用途。9 个 HUD key **不在**该枚举 Values 里；damaged/fumigene 在 17 条文本里也没有直接对应项。`acknow_supply_captured_by_enemy` 没进 EXE，可能是旧数据遗留。
6. **`TWorldInterface.PlayEventMessageSounds=True`** 的字符串 xref 只出现在 TWorldInterface 的属性注册函数里（0xBB96EA 的 push；同函数 0xBB9799 是 HudSoundManager），未证明被消费；它只是总开关候选。`#114252` 的 `SoundAcknowUnitPriority/Duration` 同样没有证明与 `0xA99180` 的 compare 逻辑直接相关。

## 7. 怎么用 / 怎么改

1. **定位**：`TSoundManager #18436.SoundDescriptors{key}` → 对应 THudSoundDescriptor → `SoundDescriptor` → TSoundDescriptor → `TheSoundStream` → TSoundStream.FileName。9 条 key 见 §3。入口是全局 TSoundManager，不经过任何单位的模块表。
2. **只换一条的音频（推荐）**：
   * 查目标行，先看它的 SD 是否被别的 key 共用（§4.2）。
   * 克隆该 SD 与（如要换新文件）它指向的 TSoundStream；改克隆 stream 的 `FileName`（如 `GameData:/Assets/Sons/Acknows/Alarms/xxx.wav`，并准备对应 `.ess`）。
   * 让目标 THudSoundDescriptor 的 `SoundDescriptor` 指向克隆 SD；其余行不动。
3. **改优先级 / 时长 / 延迟**：直接改该 THudSoundDescriptor 的 `Priority`（UInt32）、`Duration`（UInt32）、`Latency`（Float64，可删/加）。9 条 THudSoundDescriptor 互不共享，单改一行不会连带其它 key；但它们是全局唯一的一套，改完对全局 HUD 生效。做实验前整体备份 / 在克隆 NDF 上操作。
4. **不要按开火声套路加 settings**：5 个 SD 的 `Settings_Identifier` 都叫 `HUD_SOUND_SETTINGS_1_0`，但全库没有 Identifier 等于它的 TSoundSettings，也没有 `SoundSettingsForLoading` 指针。只改 `Settings_Identifier` 字符串不是调音量的可靠方法。要试请按 HUD-T8：新建 TSoundSettings 并显式把 `SoundSettingsForLoading` 接上克隆 SD，再观察。
5. **新增 key / 改 key**：key 是 EXE 警报分发写死的字符串（§6），改 key 会让查表失败；只改 NDF 新增任意 key 大概率不会被调用（需 HUD-T3/HUD-T10 验证）。`acknow_supply_captured_by_enemy` 是 exe 里唯一未命中的 key，先当作可疑死键。
6. **不要动的**：`TSoundManager` 的唯一实例与 `SoundDescriptors` 的 9 个 key 顺序/拼写（含 `akcnow` 错拼）；`TWorldInterface`/`#114252` 的别名字段；`T-34` 的单位 Modules（本类不可达）。
7. **改完校验**：key → THudSoundDescriptor → TSoundDescriptor → TSoundStream → FileName 链可解析；5 个 `.wav` 都能映射到 VFS 的 `.ess`；若要换新音，确认新 `.ess` 存在且无共享 SD 被改；再看是否动了 9 条中的多条（共享表 §4.2）。

## 8. 坑（速查）

* **别挂单位**：不是模块；T-34 不可达。挂在唯一的 `TSoundManager` 上才有效。
* **别把 TSoundManager 当直接 SD 容器**：`SoundDescriptors` 的 value 是 THudSoundDescriptor，不是 TSoundDescriptor；`TSoundManager` 全库仅 1 个、是 MapList 9 对。
* **key 拼写是接口**：5 个 `akcnow_` + 3 个 `acknow_` + `fumigene`；不要纠正。`acknow_supply_captured_by_enemy` exe 0 命中。
* **共享在 SD 层**：9 个 THudSoundDescriptor 不共享，但 #18446（3 用）、#18448（2）、#18450（2）共用；直接改 SD/stream 会误伤多条。
* **没有 settings**：5 个 SD 都是 `{Settings_Identifier, TheSoundStream}`，无 `SoundSettingsForLoading`、无 `UseSpecialLoop`；`HUD_SOUND_SETTINGS_1_0` 无匹配 TSoundSettings。
* **Duration ≠ 秒 / ≠ 音频长度**：UInt32，EXE 里乘 5.0 用；单位未知。**Latency 缺省 ≠ 0**（4 条缺省）。
* **同名字段别混**：`TMacroActionDescriptor_Wait.Duration`（1895，UInt32）；`TAcknowUnitDescriptor`/`TAcknowHQIntelDescriptor` 的 Priority；`#114252.SoundAcknowUnitPriority/Duration`；与这里无引用边。
* **`fumigene` 同名**：`TDepictionTemplate #18557.Actions` 也有 `fumigene` 键，与 HUD 映射无关。
* **无调试名**：整块 18436–18455 没有 ClassNameForDebug；不能按名字找。
* **没有实测**：所有运行期解释来自静态反汇编，tests 全部 not_run。

## 9. 实验规格（全部 not_run；交给统一测试通道）

| ID | 单变量改动（克隆 NDF） | 观察 / 判定 |
|---|---|---|
| **HUD-T1** | 在遭遇战/剧本中逐一触发 9 个 key 对应的事件；归因时把 #18437.SoundDescriptor 改指 #18454(Fumigene.wav) 后触毁己方单位 | 是否响对应 Alarms wav；若改指后变 Fumigene，证明 key→SD 映射与触发成立 |
| **HUD-T2** | 克隆 #18448/#18453（换新 FileName）；#18440 改指克隆 SD，保留 #18441 原 SD；触发 zone_lost 与 zone_secured_by_enemy | 新音只应出现在 zone_lost，另一条仍是 Objectif_NonSecurise.wav；验证共享方向 |
| **HUD-T3** | 把 MapList 键 `akcnow_zone_lost` 改 `zz_test_zone_lost`（值不变），触发失区；再新增一条任意 key | 改 key 后预期静音（EXE 硬编码）；新增 key 预期无效果或报错 |
| **HUD-T4** | `fumigene.Priority` 2→5（或 destroyed 2→4）；在上一条 Duration 窗口内先后触发两条不同 Priority 的警报 | 高 Priority 是否立即插播/打断；低 Priority 是否被吞；是否排队 |
| **HUD-T5** | `fumigene.Duration` 10→1（或 destroyed 4→20）；在响声后 0.2/1/2/5/10 s 触发同 key/另一 key | 窗口随 Duration 单调变化吗？用秒数反推 ×5.0 的时钟单位 |
| **HUD-T6** | #18437.Latency 60.0→1.0；频繁触发 destroyed；对照 #18438 改 0/删除 | 最小可再响间隔是否变小？Latency 是否=同条冷却 |
| **HUD-T7** | 克隆 #18439 删除 Latency（保留 Priority 4 / Duration 2），与原版 5.0 对比 | 缺省是 0、无冷却还是继承默认值 |
| **HUD-T8** | 新建 TSoundSettings（Identifier=`HUD_SOUND_SETTINGS_1_0`，改 VolumeRef/Use_3D），挂到克隆 #18446 的 SoundSettingsForLoading；#18437 指克隆 SD；再只改标签做对照 | 标签是否仅标签；显式挂 settings 会不会生效（静音/3D） |
| **HUD-T9** | #115030.PlayEventMessageSounds True→False；再改 #114252.SoundAcknowUnitPriority/Duration 1/5→0/0 | PlayEventMessageSounds 是否 HUD 总开关；#114252 是否只管单位 ack |
| **HUD-T10** | 删除 MapList 的 `acknow_supply_captured_by_enemy` 项 / `fumigene` 项，触发对应事件；再克隆新增任意 key | 删 supply 是否无影响（佐证死键）；新增 key 是否报错/忽略 |

详细 `what` / `result` 文本见 [JSON](../../../data/modules/deep/THudSoundDescriptor.json) 的 `tests`。

## 10. 不确定项（open_questions 摘要）

1. **Latency** 的精确语义、单位、缺省：是同条警报再播冷却（秒）、延迟，还是队列间隔？为什么只有 destroyed/damaged（60.0）与 3 个 zone 条目（5.0）有，另外 4 条缺省？
2. **Duration** 单位与算法：`now + (int)(Duration×5.0)` 的时钟是什么（帧/毫秒/ticks）？Priority 是严格大于才抢占吗？相等时排队/叠加/丢弃？Duration 真的是低优先级被挡的窗口吗？
3. **`HUD_SOUND_SETTINGS_1_0`** 是否只是标签？全库没有匹配的 `TSoundSettings.Identifier`；默认音量/2D/3D/音高由哪里来（引擎硬编码/总线）？
4. **`acknow_supply_captured_by_enemy`** 为什么 exe 0 命中（其它 8 个都在）？死键、动态拼出，还是旧版本残留？触发“补给被敌方俘获”到底响不响？
5. **`fumigene` key** 由哪条事件触发（烟幕弹/发烟器）？与 `TDepictionTemplate #18557` 的 `fumigene` 动作键是同名还是同源？
6. **两个 owner**：`TWorldInterface #115030.HudSoundManager` 与 `TWargameEventInfoManagerDescriptor #114252.HudSoundManager` 为什么指同一个 TSoundManager？两条路径各管什么？`PlayEventMessageSounds=True` 是总开关吗？
7. **`#114252.SoundAcknowUnitPriority/Duration`** 是否与这 9 条的 Priority/Duration 共用读取逻辑？
8. **音量总线**：HUD 警报走哪个音量滑杆（Voice/Effects/Ambient），是 2D 还是语音分类？（目录在 `Acknows/Alarms`）
9. **可达性/文本**：9 个 key 是否全都能在游戏里触发？17 个 `AlertMsg_*` 与 9 条 HUD 声音如何配对？为什么 damaged / fumigene 没有对应的 `AlertMsg_*`？
10. **MapList 细节**：key 大小写/顺序是否敏感；删一项/加新 key 会不会导致加载报错；9 条 id 顺序是否固定。

## 11. 证据与来源

* **数据**：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类）全量复算：9 实例 #18437–#18445（class_id 37，top=true×9，无调试名，连续 id）；4 prop id 191–194；填充 9/5/9/9；值分布见 §3；入边 9 条全来自 #18436 的 MapList；5 个 SD / 5 个 stream；`HUD_SOUND_SETTINGS_1_0` 索引 5838 与 25 个 TSoundSettings 逐一比对无匹配；T-34 不可达。脚本：`%TEMP%/hudsound/*.py`（只读），使用 `core/ndf.py` / `core/ndf_explore.py`。
* **schema**：[schema_reference.json](../../../data/reports/schema_reference.json) `THudSoundDescriptor`：objects=9；props = Duration、Priority、SoundDescriptor、Latency；used 9/9/9/5；fill 1/1/1/0.556。与 `UNIT_SCHEMA.md` L409 一致。
* **资源**：`data/reports/vfs_index.json` — 5/5 `allplatforms/sound/assets/sons/acknows/alarms/*.ess` 命中（大小/MD5 见 §5）。
* **前档**：[TSoundDescriptor.md](TSoundDescriptor.md) / [.json](../../../data/modules/deep/TSoundDescriptor.json)（HUD 桶 5；无 settings；pitfall 16 TSoundManager 不直接指 SD）、[TSoundStream.md](TSoundStream.md)、[TSoundSettings.md](TSoundSettings.md)、[TAcknowUnitDescriptor.md](TAcknowUnitDescriptor.md)、[TAcknowHQIntelDescriptor.md](TAcknowHQIntelDescriptor.md)（同名 Priority 的类比）、[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.2–3.3（L177–194）、[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L409/L577。
* **EXE 静态**：`data/orig/WarGame3.exe.orig` + `re_rtti.txt` L7141–7142 + `re_xrefs.pkl`：RTTI/类注册、0xADA770 的字段偏移、0xA99180 的 8 个调用点与 key xref、0xA99180 的 Priority/Duration 读取与 `Duration×5.0`、`acknow_supply_captured_by_enemy` 0 命中、`TEnumAlertMessageType #125790.Values` 17 条文本。**未运行游戏**。
* **社区检索**：WGRD-Mod-Toolkit 的 `parameters/{interface,effects,visuals}.md` 与 `weapon-editor` 教程、rd_mod-src docs/investigations、`03-visual.md`/`00-overview.md` 的 `HudSound`/`TSoundManager`/`SoundAcknowUnit` 关键词 → **本类 0 命中**（只有武器开火声/UI 布局）；Web 搜索 `"THudSoundDescriptor" Wargame`、`"HudSoundManager" Wargame Red Dragon`、`"akcnow_destroyed_unit"` 等也无直接命中。**所以本类没有可引用的社区说明**——本档的语义只能来自 NDF 数据 + EXE 静态推断。
* **只读**：未启动游戏、未改 NDF/资源、未改本文以外文件；tests 全部 not_run。

## 12. 订正

* `docs/NDF_DATA_GRAMMAR.md` §3.2 L182 把 `TSoundManager { SoundDescriptors: List }` 写成 List；实为 **MapList**（9 个 `TableString → ObjectReference` 键值对），value 是 THudSoundDescriptor 而非 TSoundDescriptor。
* `docs/modules/deep/TMacroActionDescriptor_Wait.md` L259/L263 把本类 `Duration` 写为 **Int32**；schema_reference 与实际 `value.type=3` 都是 **UInt32**（prop 194）。
* `docs/modules/03-visual.md` 与 `docs/modules/00-overview.md` 没有 HudSound/TSoundManager 条目（本轮 grep 无命中）；本档补上 HUD 警报链。`TSoundDescriptor.md` 的 HUD 分桶（5 个 SD、无 settings）与本次复核一致。
