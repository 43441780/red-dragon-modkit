# TSoundAndMusicSwitchDescriptor — 声音与音乐切换描述符

> **状态**：`needs_test` · **置信度**：`确定`（类声明 / 唯一实例 / 引用图 / EXE 6 字段注册均已复算；运行期语义未测）
> **档案**：[TSoundAndMusicSwitchDescriptor.json](../../../data/modules/deep/TSoundAndMusicSwitchDescriptor.json) · 2026-12-22 · `deep-soundmusic`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…c2c8`，126,019 对象 / 375 类 / 1,996 属性）只读全量复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。本轮未启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TSoundAndMusicSwitchDescriptor 是《红龙》的全局声音/音乐配置总开关描述符**：全库只有 **#18514** 一个实例（class_id 38，top=true，EXPR `$/GFX/Everything/soundAndMusic`），由 TWorldInterface #115030.SoundAndMusicSwitchDescriptor 唯一引用。它自己只有 **4 个 NDF 声明字段**：应答语音管理器 `AcknowManagerDescriptor`（ObjectReference → #926）、全局声音服务音量表 `SoundServiceVolumesDescriptor`（IMPR import slot 39 → soundservicevolumes.ndfbin 的 #24）、动态音乐事件开关 `TriggMusicDynamicEventEnabled=True`、延迟 `TriggMusicDynamicEventDelay=10.0`。EXE 还注册了 **2 个 NDF 没写的字段**：`MusicInGameDescriptor` 与 `TriggMusicDynamicEventType`。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **1**（#18514，class 38，top=true，无名字字段） |
| NDF 声明属性 | **4**：AcknowManagerDescriptor(195)、SoundServiceVolumesDescriptor(196)、TriggMusicDynamicEventEnabled(197)、TriggMusicDynamicEventDelay(198) |
| EXE 注册属性 | **6**：上述 4 个 + MusicInGameDescriptor(+0x10) + TriggMusicDynamicEventType(+0x1c) |
| 入边 | **1 条**：TWorldInterface #115030.SoundAndMusicSwitchDescriptor（prop 1647，OREF） |
| 出边 | **1 OREF**（#926） + **1 IMPR import**（slot 39 → #24） + 1 Bool + 1 Float32 |
| OREF 闭包 | **18,229** 对象 / **8** 类 / 最深 **5** 跳（18,228 个都经 #926） |
| 跨文件目标 | soundservicevolumes.ndfbin #24；该文件 48 对象 / 3 类全部是 #24 的闭包 |
| 直接共享 | 本类、#926、#206、#927 均 **0 共享**（各 in-degree 1）；共享只在既有的单位 ack 行→SD 层 |
| T-34 | **不可达**（#19914 的 295 对象 / 107 类闭包不含本类、#115030、#926）；单位语音按值查表 |
| 唯一 EXE 入口 | TWorldInterface 字段 +0x50，强类型 `refptr<TSoundAndMusicSwitchDescriptor>` |

## 1. 它做什么

### 1.1 位置

```text
TWorldInterface #115030（top=true，0 OREF 入边，17 个属性）
  .SoundAndMusicSwitchDescriptor (prop 1647) → TSoundAndMusicSwitchDescriptor #18514
      ├─ .AcknowManagerDescriptor (195, OREF (926,33)) → TAcknowManagerDescriptor #926
      │      ├─ .AcknowHqIntelContainer (178) → TAcknowHQIntelContainerDescriptor #206
      │      │      └─ .Content[239] → TAcknowHQIntelDescriptor #207..#445 → TSoundDescriptor #446..#684 → TSoundStream #685..#923
      │      └─ .AcknowUnitContainer (179) → TAcknowUnitContainerDescriptor #927
      │             └─ .Content[6580] → TAcknowUnitDescriptor #928..#7507 → TSoundDescriptor #7508..#12971 → TSoundStream #12972..#18435
      ├─ .SoundServiceVolumesDescriptor (196, IMPR[39]) → $/SoundServiceVolumes/soundServicesVolumesDescriptor
      │      → soundservicevolumes.ndfbin #24 TSoundServiceVolumesDescriptor
      │         ├─ .ModeSelector → TSoundServiceModeSelector #16（24 个 selector 的树根）
      │         ├─ .SoundsVolumes[1..23] → TSoundAndMusicVolumesDescriptor #25..#47
      │         └─ .ServicesMergeOrder / .VolumeTransitions / .MusicFadeOutDuration / 6 fader 名 / 6 velocity
      ├─ .TriggMusicDynamicEventEnabled (197) = True
      ├─ .TriggMusicDynamicEventDelay (198) = 10.0
      ├─ (EXE +0x10, NDF 无值) MusicInGameDescriptor = null
      └─ (EXE +0x1c, NDF 无值) TriggMusicDynamicEventType = 0
```

- 它是 **全局单例 descriptor**，不是单位模块，也不是会运行的 manager：**0 个遍历到它的单位**，`data/editor/project.json` 无 18514 / TSoundAndMusicSwitchDescriptor / soundAndMusic 条目；类没有 `ClassNameForDebug` / `_ShortDatabaseName`。
- 它自己**不含行、列表、键、默认音量或逻辑**：4 个 NDF 字段中 1 OREF、1 import、1 Bool、1 Float32。别往 #18514 追加列表。
- 名字里的 *Switch* 不是“一个布尔开关”：它把**声音/音乐相关的全局配置聚合在一起**（语音管理、声音服务音量、动态音乐），是为引擎/声音服务读取的 descriptor。
- 唯一入口链：`TWorldInterface #115030.SoundAndMusicSwitchDescriptor → #18514`。全库 385,812 个 ObjectReference 槽位中只有这一条指向 #18514；没有任何 import 指向 `$/GFX/Everything/soundAndMusic`。
- 本类不在 T-34 #19914 的 295 对象闭包；T-34 的语音是按 `MotherCountry=RDA × AcknowUnitType=22` 到 #927.Content 查 17 行（#1828–#1844），不是通过这个对象。
- RTTI 里有运行时类 `TSoundAndMusicServices`（单例，`re_rtti.txt` L6053–6054），可能是消费者；但本轮没有反编译出读取 #18514 的函数，**何时/怎么消费未实测**（见 §5、§8）。

### 1.2 数字速查

- class_id **38**；相邻类：37 `THudSoundDescriptor`、39 `TBase_Apparence_Constante`。全库 144 个“只有 1 个实例”的类之一。
- 对象 #18514：解压 OBJE 偏移 **1,250,805**（0x1315F5），记录 **65 B**；EXPR `$/GFX/Everything/soundAndMusic`；TOPO 0 基下第 **326** 位（1 基 327）。
- 4 个 NDF prop：用于类 38 的 PROP 声明正是 195–198（连续）；`declared=actual=4`、unknown=0、fill 全 1.0。`schema_reference` 的 props 是字母序（Acknow, SoundService, Delay, Enabled），实际 PROP/对象顺序是 **195 Acknow → 196 SoundServiceVolumes → 197 Enabled → 198 Delay**。
- 唯一入边：`#115030.SoundAndMusicSwitchDescriptor`（prop 1647，值 **(18514,38)**）。#115030 本身 0 入边、top=true、17 属性；其 OREF 闭包本轮重算 **18,364 对象 / 49 类**（含根；含 #18514 于深度 1）。
- #18514 的 OREF 闭包：**18,229 对象 / 8 类 / 最深 5**；层直方图 0:1、1:1、2:2、3:6,819、4:5,703、5:5,703。类直方图 `TAcknowUnitDescriptor 6,580`、`TSoundDescriptor 5,703`、`TSoundStream 5,703`、`TAcknowHQIntelDescriptor 239`、其余各 1。闭包内 top=true 共 **243**（本类、#926、#206、#927、239 个 HQ SD）。
- **EXE 实际对象** 0x24 B，6 个字段：`+0x0c AcknowManagerDescriptor`、`+0x10 MusicInGameDescriptor`、`+0x14 SoundServiceVolumesDescriptor`、`+0x18 TriggMusicDynamicEventEnabled`、`+0x1c TriggMusicDynamicEventType`、`+0x20 TriggMusicDynamicEventDelay`。NDF 只填了四项（+0x0c、+0x14、+0x18、+0x20）→ 运行期 +0x10=null、+0x1c=0（构造器清零，静态推断）。
- 全 VFS **12,093** 个 `.ndfbin` 全量只读扫描，0 解析失败：本类只出现在 `pc/ndf/patchable/gfx/everything.ndfbin`（1 个）；`TMusicInGameDescriptor` / `TMusicInGameEventDescriptor` / `TMusicInGameGaugeDescriptor` / `TMusicInGamePlayListDescriptor` **全部 0 对象**。

## 2. 字段逐项（NDF 4 个 + EXE-only 2 个）

### 2.1 AcknowManagerDescriptor（prop 195，ObjectReference）

- **值**：`(926, class 33)` → `TAcknowManagerDescriptor #926`（top=true，唯一实例）。这是全库唯一指向 #926 的入边。
- **指向什么**：#926 只有两个 OREF：`AcknowHqIntelContainer → #206`（239 条 HQ/Intel 播报）与 `AcknowUnitContainer → #927`（6,580 条单位应答）。两条子树并集 18,228 对象 / 7 类：239 + 6,580 行 → 5,703 个 TSoundDescriptor → 5,703 个 TSoundStream。本字段的 #926 子树是 18,228 / 7 类，加上 #18514 自身才是 18,229 / 8 类的 OREF 闭包。
- **典型/改法**：唯一值是 #926。**只改语音内容**→改 #206.Content / #927.Content；**只整换 manager**→克隆 #926 并把它视需要克隆的两个容器挂好，然后把 #18514 的本字段 OREF 改成新 manager 的 id（class 33）。只克隆 #926 不改 #18514 的字段，克隆没有入边不会生效。
- **类型**：NDF 里是 ObjectReference `(id, class_id)`；EXE 的 property vtable RTTI 是 `TPropertyFastAndDumbReadWriteField<refptr<TAcknowManagerDescriptor@IA>>`（`@IA` 是运行时命名空间修饰，NDF 类名显示不带它）。
- **别混**：本字段指 manager，#926 才是两个容器的父亲；不要把本字段指到 #206/#927，也不要把 #18514 当成语音容器。

### 2.2 SoundServiceVolumesDescriptor（prop 196，IMPR import slot 39 —— 全文最重要的纠错）

- **原始字节**（解压偏移 1,250,841）：`09 00 00 00 aa aa aa aa 27 00 00 00` → 0x09 Reference + 类型 0xAAAAAAAA + **u32 slot 39**。
- **正确读法（E-001）**：这是 **IMPR import 引用**，不是 TRAN 下标。解析 everything 的 IMPR ReferenceTree 得 **slot 39 = `$/SoundServiceVolumes/soundServicesVolumesDescriptor`**。路径 token：`$`=0、`SoundServiceVolumes`=40、`soundServicesVolumesDescriptor`=41。
- **旧工具为什么错**：`core/ndf.py` 把 0xAAAAAAAA 当 TransTableReference，`n.trans[39]` = `IntrinsicOperatorEqual`，schema_reference 于是写成 `type: TransTableReference / sample: TRAN IntrinsicOperatorEqual`。本字段的真实值是 import 路径，不是这个字符串（`IntrinsicOperatorEqual` 是另一个 IMPR 路径的 token，与音量无关）。
- **跨文件目标**：`pc/ndf/nonpatchable/soundservicevolumes.ndfbin`（1,184 B，SHA-256 `6d0f98e4…9771`）的 **#24 `TSoundServiceVolumesDescriptor`**（class_id 1，EXE RTTI `refptr<TSoundServiceVolumesDescriptor>`）；该文件的唯一 EXPR 正是同名路径（`EXPR 24 = $/SoundServiceVolumes/soundServicesVolumesDescriptor`），top=true。
- **典型**：slot 39 是 everything 的 13,043 条 import 引用 / 328 个 slot 中唯一用法（只用 1 次）；目标 #24 在 soundservicevolumes.ndfbin 内 0 条 OREF 入边（靠导出名/import 到达），并且 48 个对象全部是它的 OREF 闭包（3 类，最深 9）。
- **改法**：改音量/混音/模式请改 **soundservicevolumes.ndfbin 的 #24 或 #25–#47**（不在 everything 里，且在 nonpatchable 目录，需要按 VFS/edat 覆盖方式改；未测）。不要写 `tran:39`、`IntrinsicOperatorEqual` 或对象 id 24；本字段是 4 字节 import slot。换 slot 要换到同类型的 TSoundServiceVolumesDescriptor 路径（全库只有这一条；别的 slot 类型不符，后果未测）。

**跨文件目标 #24 的结构**（详细值见 JSON `relations.cross_file_import_target`）：

| #24 字段 | 值 |
|---|---|
| `ModeSelector` | OREF → TSoundServiceModeSelector **#16**（top=true，无 Mode；SelectorsOff → #17,#18,#19） |
| `SoundsVolumes` | List[24] OREF：`[0]=null`，`[1..23]` → TSoundAndMusicVolumesDescriptor **#25–#47** |
| `ServicesMergeOrder` | List[23] int：`1,13,12,4,11,10,9,6,7,14,5,17,18,15,16,23,19,21,8,22,20,3,2`（1..23 的排列） |
| `VolumeTransitions` | List[9] float：`4.0, 0.0, 1.0, 0.0, 0.1, 0.1, 0.1, 1.0, 1.0` |
| `MusicFadeOutDuration` | `1.0` |
| `VoiceFaderName` | TableString 0 → `GeneratedDialogGfxFader` |
| `FxFaderName` | TableString 1 → `FXVolumeControlFader` |
| `Acknow2DFaderName` | TableString 2 → `GeneratedAcknowHqFader` |
| `Acknow3DFaderName` | TableString 3 → `GeneratedAcknowUnitFader` |
| `VideoInGameFaderName` | TableString 4 → `VideoInGameFader` |
| `HudFaderName` | TableString 5 → `HudVolumeControlFader` |
| `VoiceFaderVelocity` 等 6 个 | 全部 `10.0` |

- 24 个 `TSoundServiceModeSelector`：#16 是根（无 Mode）；其余 23 个的 `Mode` 恰为 1–23。部分节点有 `SelectorsOff`：#0→[#1,#2,#3]、#3→[#4..#11]、#10→[#12,#13]、#11→[#14]、#14→[#15]、#19→[#20]、#20→[#21]、#21→[#22,#23,#0]。具体 Mode→游戏状态的对应语义未知（见 §8）。
- 23 个 `TSoundAndMusicVolumesDescriptor` #25–#47 的字段：Music / MusicJingle / Ambient / Dialog / Fx3D / Acknow2D / Acknow3D / VideoInGame / Active / MusicUser；常见值 -1.0（疑似不覆盖/继承）、0.001–1.0，#25/#33/#45 等多为全 1.0；#44/#46 无 `Active`。这是一套按 SoundService 模式切换的音量预置（推断）。
- **加载线索**：`pc/ndf/nonpatchable/clusterinitialisationnonpatchable.ndfbin` 的 `TClusterLoadSoundServices #40.SoundServicesVolumeName`（TableString index 67）就等于字符串 `$/SoundServiceVolumes/soundServicesVolumesDescriptor`；它按名引用同一路径（不是 import 引用）。这支持该文件在 cluster 声音初始化时按路径加载（运行期未验证）。

### 2.3 TriggMusicDynamicEventEnabled（prop 197，Bool）

- 值 **True**，解压偏移 **1,250,853**，1 字节 `01`。
- 按名字/EXE 类型（`TPropertyFastAndDumbReadWriteField<bool>`）推断：动态音乐事件的启用开关。实际消费代码未找到，**效果未测**。
- **可能为空转**：EXE 注册的 `MusicInGameDescriptor` 在 NDF 未写（运行期 null）、`TriggMusicDynamicEventType` 是 0（缺省）；全 VFS 也没有任何 `TMusicInGame*` 对象。所以即使这里 True，动态音乐子系统也可能根本没有数据（§5、§8）。
- 改法：标量，`NdfEditor.set_scalar` 或直接改 1 字节；可做 TSM-T1（设 0 对照）。全局，不是按单位/对局。

### 2.4 TriggMusicDynamicEventDelay（prop 198，Float32）

- 值 **10.0**，解压偏移 **1,250,862**，raw `00 00 20 41`。
- 按名字推断是动态音乐事件的延迟/等待（可能为秒；**单位未验证**）。它与 Enabled 成对；没有 MusicInGame 数据时可能不生效。
- 改法：float 标量，`NdfEditor.set_scalar` 改（TSM-T2）。不要把它当 ack 语音时长：那是 `TWargameEventInfoManagerDescriptor #114252.SoundAcknowUnitDuration=5`，与本类无引用边。
- 拼写就是 **Trigg**（不是 Trigger）；EXE 属性注册字符串与 NDF 属性名一致。

### 2.5 EXE-only 的两个字段（NDF 未声明，无法在现有 NDF 中赋值）

EXE 的类注册/属性注册证明类的真实布局有 **6** 个字段（0x24 B，见 §5），而 everything.ndfbin 的 PROP 只有 4 个（类 38：195–198），#18514 也只有这 4 个值。

| EXE 偏移 | 字段 | EXE 类型 | NDF 状态 / 缺省 |
|---:|---|---|---|
| +0x10 | `MusicInGameDescriptor` | `TPropertyFastAndDumbReadWriteField<refptr<TMusicInGameDescriptor>>` | NDF 无此 prop；ctor 清零 → **null** |
| +0x1c | `TriggMusicDynamicEventType` | `TPropertyFastAndDumbReadWriteField<int>`（32-bit signed） | NDF 无此 prop；ctor 清零 → **0** |

- **MusicInGameDescriptor**：本应指向 `TMusicInGameDescriptor`（EXE 类大小 0x3C；字段 PlayLists / Gauges / Events；子类 TMusicInGameEventDescriptor / TMusicInGameGaugeDescriptor / TMusicInGamePlayListDescriptor 也有 RTTI）。但**全 VFS 12,093 个 ndfbin 中这些类没有任何对象**（0 个）。因此它不是“可编辑但没填”的普通字段，游戏发布数据里没有可指向的对象；强改需要先造一整棵 TMusicInGame* 数据图并让 NDF schema 接受新 prop，未测。
- **TriggMusicDynamicEventType**：int。EXE 字符串表中 `TMusicInGameEvent` 与 `TStateObjective`、`TObservatorMode` 等枚举名同列（推断为枚举），且 `TMusicInGameEventDescriptor.EventType` 也用 int（+0xc，helper 0x544760）；所以它很可能是该枚举值或 EventType 的同类编号。**枚举取值/映射未知**；NDF 缺省 0。

## 3. 引用关系 / 共享

### 3.1 入边与唯一入口

```text
TWorldInterface #115030（top=true，0 OREF 入边，17 属性）
  --SoundAndMusicSwitchDescriptor(prop 1647, OREF (18514,38))--> #18514
```

- 全库 OREF 递归反扫（126,019 对象；List/MapList/Map 的键与值都扫）指向 #18514 的边**只有 1 条**。没有第二条、没有 import 边。
- #115030 自身 0 入边、top=true；除 #18514 外它的 10 条非空出边（10 个 OREF 目标）指向 HelperVisibility/VisibilityRangeZooms/PathDrawingManager/FeedbackTextManager/SelectionFeedbackManager/ProductionFeedbackManager/ScriptZoneManagerDescriptor/HudSoundManager/GfxPorteurUnderCursor/GfxAffichageInfoCurseur。**TWorldInterface 闭包本轮重算 18,364 对象 / 49 类**（含根；#18514 深度 1）。
- EXE 中这个入边是 TWorldInterface 的 +0x50 字段（名称 VA 0x19B9F34；xref 0xBB9703）；helper 的 property vtable 0x19BA228 的 RTTI = `TPropertyFastAndDumbReadWriteField<refptr<TSoundAndMusicSwitchDescriptor>>`。

### 3.2 出边 / 闭包 / 共享

| 边 | 值 | 说明 |
|---|---|---|
| ObjectReference | `AcknowManagerDescriptor` → `(926,33)` | #926 唯一入边 |
| IMPR import | `SoundServiceVolumesDescriptor` → slot 39 | 跨文件到 soundservicevolumes #24 |
| Bool | `TriggMusicDynamicEventEnabled=True` | 无下游 |
| Float32 | `TriggMusicDynamicEventDelay=10.0` | 无下游 |

- OREF 闭包（不含 import）：18,229 对象 / 8 类 / 最深 5。深度：0=1、1=1（#926）、2=2（#206/#927）、3=6,819（6,580 行 + 239 行）、4=5,703 TSoundDescriptor、5=5,703 TSoundStream。
- **本类没有直接共享**：#926 只被本类引用，两个容器各只被 #926 引用。共享在更深的 ack 表：单位表 5,464 个 SD 里 788 个被 2–6 行共享（1,904 行）；HQ 239 个 SD 全 1:1（见 [TAcknowManagerDescriptor.md](TAcknowManagerDescriptor.md)）。
- 跨文件目标 #24 也是 **严格树**：soundservicevolumes.ndfbin 48 个对象中除 #24 外全部 in-degree 1（24 selector / 23 volume preset），无共享；#24 自己 in-degree 0（只有 EXPR 导出/被 import）。
- 若把 import 也展开：18,229 + 48 = **18,277 对象 / 11 类**（按 (file,id) 计）。
- **T-34**：`Unit_T34_85M #19914` 的 295 对象 / 107 类 / 最深 11 的 OREF 闭包不含 #18514/#115030/#926；单位语音走值查表（见 §1.1）。

## 4. EXE 静态证据：6 字段 vs NDF 4 字段

只用 `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785…2ECDE`）的只读反汇编（pefile + capstone）与 `re_rtti.txt`。

| EXE 偏移 | EXE 注册字段 | helper / property vtable | NDF prop | NDF #18514 值 |
|---:|---|---|---|---|
| +0x0c | AcknowManagerDescriptor | 0x98E920；vtable 0x1994ADC = `TPropertyFastAndDumbReadWriteField<refptr<TAcknowManagerDescriptor@IA>>` | 195 | OREF (926,33) |
| +0x10 | **MusicInGameDescriptor** | 0x98EBA0；vtable 0x1994B14 = `<refptr<TMusicInGameDescriptor>>` | **无** | 缺省 **null** |
| +0x14 | SoundServiceVolumesDescriptor | 0x98EC20；vtable 0x1994B4C = `<refptr<TSoundServiceVolumesDescriptor>>` | 196 | IMPR[39] |
| +0x18 | TriggMusicDynamicEventEnabled | 0x545460；vtable 0x194F364 = `<bool>` | 197 | True |
| +0x1c | **TriggMusicDynamicEventType** | 0x544760；vtable 0x194F2BC = `<int>` | **无** | 缺省 **0** |
| +0x20 | TriggMusicDynamicEventDelay | 0x544860；vtable 0x194F214 = `<float>` | 198 | 10.0 |

- **类注册**：getter **0x998E30**（global **0x202DBAC**）在 0x998E8F–0x998EA5 以 push **0x24**（对象大小）、类名 VA **0x19946E8**、ctor **0x99DA80** 经 0x54F140 注册；wrapper 0x9A0240（0x9A0241 call getter）→ 0x9A026D push 属性注册函数 **0x9A0740**，经 0x56D3C0 挂接。
- **属性注册函数 0x9A0740**：六个 `push offset` 序即上表；名称字符串文件偏移/VA：Acknow 0x1593B08/0x1994708、MusicInGame 0x1593B20/0x1994720、SoundService 0x1593B38/0x1994738、Enabled 0x1593B58/0x1994758、Type 0x1593B78/0x1994778、Delay 0x1593B94/0x1994794。类名/字符串块在文件偏移 **0x1593AE8**。
- **构造函数 0x99DA80**：分配 0x24 B、写 vtable 0x19946A0，然后 `[+0xc]=0, [+0x10]=0, [+0x14]=0, byte [+0x18]=0, [+0x1c]=0, [+0x20]=0` —— **六字段全清零**。所以 NDF 没写的 +0x10 / +0x1c 运行期就是 null / 0（静态推断；未读运行内存）。NDF 写的四个字段偏移与 EXE 表完全对齐。
- **类 RTTI**：`re_rtti.txt` L6027 `.?AVTSoundAndMusicSwitchDescriptor@Eugen@@`；L7944–7947 `TPropertyTraits<refptr<TSoundAndMusicSwitchDescriptor>>`；L7998 `TPropertyFastAndDumbReadWriteField<refptr<TSoundAndMusicSwitchDescriptor>>`；L5983–5990 是 MusicInGame/SoundServiceVolumes 的 refptr traits；L6071–6073 是三个 refptr 字段的 FastAndDumb 类型。
- **TMusicInGame 类确实存在于 EXE，但没有 NDF 数据**：`TMusicInGameDescriptor`（getter 0x97D8E0，size 0x3C，ctor 0x9833F0；字段 PlayLists(+0xc)/Events(+0x1c)/Gauges(+0x2c)）、`TMusicInGameEventDescriptor`（size 0x1C，ctor 0x9834B0；字段 EventType/TargetGauge/GaugeImpulse/PlayListLiveDuration）、`TMusicInGameGaugeDescriptor`、`TMusicInGamePlayListDescriptor` 均有 RTTI/注册（`re_rtti.txt` L5922–5925）。全 VFS 0 个对象（0 个 TMusicInGame* 类实例）。这说明动态音乐子系统在《红龙》发布数据中**很可能没有实装/已遗留**（推断）。
- **TWorldInterface 字段**：名称 `SoundAndMusicSwitchDescriptor` VA 0x19B9F34，xref 0xBB9703 注册到字段 **+0x50**（push 0x50；helper 0xbaf380，vtable 0x19BA228）。TWorldInterface #115030 的 NDF prop 1647 与其对应。
- **范围**：以上全是静态；没有找到读取 #18514 的运行时代码，也没有启动游戏。`tests` 全 `not_run`。

## 5. 怎么用 / 怎么改

1. **定位**：`/unit` 的对象页面从任何单位都不应到达它（T-34 闭包 295 对象不含）。用 `python core\ndf_explore.py` 按类名（class 38）或 id #18514 打开，或从 TWorldInterface #115030.SoundAndMusicSwitchDescriptor 进入。EXPR 名 `$/GFX/Everything/soundAndMusic`。
2. **改单条语音 / 应答内容 → 不要先动本类**：去 `TAcknowManagerDescriptor #926` 的两个容器，尤其 `#927.Content`（6,580 行）与 `#206.Content`（239 行）；再改行的 FXName → TSoundDescriptor → TSoundStream。具体见 [TAcknowManagerDescriptor.md](TAcknowManagerDescriptor.md) 及 HQ/Unit 行类深档。
3. **改混音 / 音量 / 模式 → 去跨文件目标**：`pc/ndf/nonpatchable/soundservicevolumes.ndfbin` 的 #24 的 17 字段和 #25–#47 的 23 个音量预置。它不在 everything.ndfbin 也不在 patchable 目录；要按 VFS/edat 覆盖方式处理（未测）。本类中只是 4 字节 IMPR slot 39。
4. **改动态音乐开关/延迟**：只有这两个标量在 #18514 上——Enabled 解压偏移 1,250,853（byte）；Delay 1,250,862（float32）。`core/ndf_edit.NdfEditor.set_scalar` 支持 bool/float，但编辑后需用它的 to_bytes 重建并备份。全局生效，影响所有对局。
5. **整对象克隆（实验）**：复制 #18514（4 字段）→ 把 `#115030.SoundAndMusicSwitchDescriptor` 的 OREF 从 (18514,38) 改为 (新id,38)。原 EXPR `$/GFX/Everything/soundAndMusic` 仍指原 #18514；克隆是否需要 top=true、`#115030` 指针是否唯一入口未测（TSM-T3）。只克隆 #18514 而不改 #115030 字段=没人指向的孤儿。
6. **不能直接设 MusicInGameDescriptor / TriggMusicDynamicEventType**：NDF PROP/对象都没有这两个属性。要加得扩 PROP（甚至类）并造 TMusicInGame* 对象图，再验证 NDF loader 是否按名填到 EXE 的 +0x10/+0x1c；全 VFS 没有 TMusicInGame* 对象，所以“设成非空”没有现成数据可克隆。别把“在 EXE 里存在”误解成“在 NDF 能编辑”。
7. **写入注意**：`NdfEditor.set_scalar` 不支持 ObjectReference / 0xAAAAAAAA（会 TypeError）；改这些要直接用引用/IMPR 写回工具或按字节 patch 并重建，保持 0x09+类型标记/`(id, class_id)`。改前备份 `data/ndf/everything.ndfbin`。
8. **不要做的**：不要按 `TRAN[39] IntrinsicOperatorEqual` 写/读；不要为“修复错位”改 TRAN 表；不要把 #18514 指到 #206/#927；不要把 TSoundManager #18436 当成本类；不要从 #115030 的 AcknowHQ UI Map 找语音表。

## 6. 坑（优先看）

- **E-001 最大坑**：`SoundServiceVolumesDescriptor` 的旧显示是 `TransTableReference` / `TRAN IntrinsicOperatorEqual`；真实为 IMPR[39] `$/SoundServiceVolumes/soundServicesVolumesDescriptor`。任何“TRAN[39]”结论都作废。
- **EXE 6 / NDF 4**：`MusicInGameDescriptor` 与 `TriggMusicDynamicEventType` 在 EXE 的字段表/对象布局里，但 NDF 无属性名、无值；构造器清零 → 运行期 null/0。不要在现有 NDF 里找它们的 prop id。
- **prop 顺序**：schema_reference 是字母序；PROP 实际 195 Acknow → 196 SSV → 197 Enabled → 198 Delay。EXE 偏移顺序 +0x0c→+0x10→+0x14→+0x18→+0x1c→+0x20。
- **没有第二个实例**：全 VFS 扫描 12,093 个 ndfbin，仅 everything 1 个 TSoundAndMusicSwitchDescriptor。没有同名副本可抄。
- **唯一入口**：#115030.SoundAndMusicSwitchDescriptor（prop 1647）是唯一 OREF 入边；#115030 0 入边 top=true；改 #18514 是全局行为。克隆必须改 #115030 指针。
- **不是单位模块**：没有 ControllerName/ShortDatabaseName；T-34 闭包 295 不含它；单位语音是值查表。
- **AcknowManagerDescriptor 是 manager 不是容器**：#926 才是 #206/#927 的父；要改行去容器。只改指针不是改单条语音。
- **SoundServiceVolumesDescriptor 是 import 不是 OREF**：raw slot 39 不能当对象 id 24 写；目标 #24 只在 soundservicevolumes.ndfbin。
- **soundservicevolumes.ndfbin 是 nonpatchable**：要改需处理 VFS/edat 层级；只改 everything.ndfbin 不会改音量/模式。
- **目标 #24 的 48 对象是严格树**：`SoundsVolumes[0]` 是 null；index 1..23 才是 #25–#47；`ServicesMergeOrder` 是 1..23 的排列。别把 index 0 当 Mode 1；别假设共享。
- **别混对象**：`TSoundManager #18436`（9 个 HUD 音，另一入边 #114252.HudSoundManager）、`TWargameEventInfoManagerDescriptor #114252`（SoundAcknowUnitPriority/Duration 标量）、`TPerpetualMusic`（19 TSoundStream、4 Playlists）、`TWorldInterface.AcknowHQ`（UI Map）、`TMusicInGame*`（0 个 NDF 对象）都与本类无引用边。
- **字段拼写**：`Trigg` 不是 `Trigger`；`Acknow` 不是 `Acknowledgment`；`TriggMusicDynamicEventType` 是 int 不是 bool；Enabled 是 1 字节 Bool，Delay 是 Float32 10.0。
- **旧档引用**：TAcknowManager/TAcknowUnitContainer 的 `TRAN[39]` 与 TSoundSettings 的“这些类不在 NDF”均须按本档/E-001 纠正；TBase 的 `TRAN[40]/[41] SoundServiceVolumes` 只是路径 token，IMPR[40]/[41] 实指 ghost 材质包。
- **本轮只读**：未启动游戏、未改 NDF；动态音乐触发语义、Delay 单位、缺失字段的运行时后果都是待验证假设。

## 7. 实验规格（全部 not_run，由 lead 统一测试通道执行）

| id | 做什么 | 预期/判别 |
|---|---|---|
| TSM-T1-trigg-enabled-off | 实验副本：`#18514.TriggMusicDynamicEventEnabled` 1→0（偏移 1,250,853）；对照原版触发战斗音乐事件 | 若动态音乐触发/换曲消失→开关生效；若无变化→可能因 MusicInGameDescriptor=null/Type=0，系统未启用 |
| TSM-T2-trigg-delay-2s | 实验副本：`#18514.TriggMusicDynamicEventDelay` 10.0→2.0（偏移 1,250,862） | 事件到换曲延迟变约 2 秒→Delay 为秒且被消费；否则单位不同/未消费 |
| TSM-T3-clone-switch-repoint-world | 克隆 #18514（4 字段/新 id，class 38），把 #115030.SoundAndMusicSwitchDescriptor 的 OREF 改指克隆（可同时在克隆里 Enabled=False） | 若与 T1 同样效果→入口是指针且接受克隆；若仍按原对象→可能按 EXPR/id 取原对象或 top=false 被忽略 |
| TSM-T4-volume-target-edit | 只改 soundservicevolumes.ndfbin #24.MusicFadeOutDuration 1.0→5.0 或 #25–#47.Music 1.0→0.0 | 出现 5 秒淡出/音乐变小→#24 是运行入口；不变→检查 nonpatchable 覆盖/是否另有入口 |
| TSM-T5-missing-type-default-and-add | 用可扩 PROP 的构建器给类加 `TriggMusicDynamicEventType`（int）并给 #18514 写值（如 1）；调试器核对加载后 +0x10=0/+0x1c=0 | 加载器按名填→新增 int 可改行为；忽略/报错→NDF schema 不认；MusicInGameDescriptor 无对象可试 |
| TSM-T6-world-pointer-null | 把 #115030.SoundAndMusicSwitchDescriptor 置空；进局触发单位应答/HQ 播报；对照克隆 #926 | 若唯一入口→语音/HQ 播报消失或加载报错；仍有声→另有单例缓存/直读路径 |

## 8. 未知 / 待解

- **TriggMusicDynamicEvent{Enabled,Type,Delay} 的语义**：是否真的驱动动态音乐？触发源是什么（战斗强度/开火/占点）？Delay 是秒还是其它——延迟、去抖、还是一次性冷却？
- **为什么 EXE 6 字段而 NDF 4 字段**：NDF 旧、功能被砍、还是编译器 schema 不同？加载器是否会给缺省字段另填默认值（除了 ctor 的 null/0）？
- **全 VFS 没有任何 TMusicInGame* 对象**：动态音乐子系统是否在《红龙》发布版完全未启用，或由非 NDF 数据/运行时代码生成？`TMusicInGameEvent` 枚举的取值和 Type→Event 的映射是什么？
- **谁消费 #18514**：唯一 OREF 入口是 #115030，但哪个类/单例在何时读取它？RTTI 的 `TSoundAndMusicServices` 是候选，未证实。是否只在启动时缓存一次？
- **克隆/替换 #18514 是否生效**：top=false 的克隆会被加载吗？引擎按 TWorldInterface 指针还是按 EXPR `$/GFX/Everything/soundAndMusic` 取？
- **#24 的语义**：23 个 Mode (1–23) 对应哪些游戏状态/界面/对局阶段？ServicesMergeOrder 是合并优先级还是顺序？VolumeTransitions 9 个 float 的下标含义？ModeSelector 的 SelectorsOff 是互斥还是层级回退？-1.0 音量与 0.001/0.0001 的语义？
- **#24 文件在 nonpatchable 层**：mod 包怎样覆盖它（edat/VFS 优先级）？没找到社区样例；本档只做数据层说明。
- **TWorldInterface.PlayEventMessageSounds=True** 与本类/ack 的关系；**#115030 闭包旧档 18,365 vs 本轮 18,364** 的 1 个差异（大概率旧口径多算 1，本轮不依赖旧数）。
- **#18514 闭包外的 414 个 TSoundDescriptor** 是否受全局音量/混音（#24）影响？SoundServiceVolumesDescriptor 是否全局混音配置？无直接边可证。
- 是否还有旧的、未被当前 VFS 覆盖的版本（其他 build）里本类有 6 个 NDF 字段？本轮只查当前 131544 覆盖层。

## 9. 证据 / 来源

### 9.1 关键证据（完整版见 JSON `evidence`）

- `data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,258 top / 328 IMPR slot / 13,043 import / 385,812 OREF 槽位。
- class 38 唯一对象 **#18514**，top=true，offset **1,250,805**（0x1315F5），记录 65 B，EXPR `$/GFX/Everything/soundAndMusic`（TOPO 0 基 326 / 1 基 327）；prop 195–198，fill 1.0，unknown 0。
- 入边仅 `#115030.SoundAndMusicSwitchDescriptor`（prop 1647，值 `(18514,38)`）；#115030 0 入边、top=true、17 字段；#18514 的 OREF 闭包 18,229 / 8 类 / 最深 5；top=true 243；本类与 #926/#206/#927 都无共享。
- IMPR slot 39 = `$/SoundServiceVolumes/soundServicesVolumesDescriptor`；everything 328 slot/13,043 import 中 slot 39 只用 1 次；旧 `n.trans[39]='IntrinsicOperatorEqual'` 是误读（token 40/41 才是路径段）。
- 跨文件：`pc/ndf/nonpatchable/soundservicevolumes.ndfbin`（1,184 B，SHA-256 `6d0f98e4…9771`）3 类/48 对象；EXPR 24 = 同名路径；#24 `TSoundServiceVolumesDescriptor` 17 属性；#24 闭包=文件全部 48 对象（selector 24 / volume 23 / root 1）；#24 in-degree 0。`TClusterLoadSoundServices.SoundServicesVolumeName` 同为该路径。
- 全 VFS 12,093 ndfbin 0 错误：TSoundAndMusicSwitchDescriptor 仅 everything 1；TSoundServiceVolumesDescriptor 仅 soundservicevolumes 1；TSoundAndMusicVolumesDescriptor 23；TSoundServiceModeSelector 24；TMusicInGame* 四类 0；TPerpetualMusic 1；TSoundSettingsFader 88。没有其他 NDF import `$/SoundServiceVolumes/soundServicesVolumesDescriptor` 或 `$/GFX/Everything/soundAndMusic`。
- EXE：getter 0x998E30（global 0x202DBAC）、ctor 0x99DA80、size 0x24、属性注册 0x9A0740、6 字段 +0x0c/+0x10/+0x14/+0x18/+0x1c/+0x20；ctor 六字段清零（+0x10 null、+0x1c 0）；TWorldInterface 字段 +0x50（0xBB9703）。详表见 §4。
- T-34 #19914 的 295 对象/107 类闭包不含本对象/#115030/#926；其语音 17 行 #1828–#1844。
- 旧 `component_audit.json`：count 1，sample [18514]，4 props，documented_props 0，zh 标签是直译；`class_schema_all.json` L10729–10745 只有 4 props。旧 `docs/modules/03-visual.md` 等无本类专条。

### 9.2 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2–§3（档案标准、只读约束）；[DEEP_ERRATA.md](../DEEP_ERRATA.md) §E-001/E-004。
- [schema_reference.json](../../../data/reports/schema_reference.json) L2923–2985（objects 1；4 props；其 TransTableReference/sample 为旧工具误读）；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L503–507；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.4、§3.1–3.3。
- [TAcknowManagerDescriptor.md](TAcknowManagerDescriptor.md)、[TAcknowHQIntelContainerDescriptor.md](TAcknowHQIntelContainerDescriptor.md)、[TAcknowUnitContainerDescriptor.md](TAcknowUnitContainerDescriptor.md)、[TAcknowHQIntelDescriptor.md](TAcknowHQIntelDescriptor.md)、[TAcknowUnitDescriptor.md](TAcknowUnitDescriptor.md)（#926/#206/#927 与 239/6,580 行；其 TRAN[39] 按本档更正）。
- [TSoundSettings.md](TSoundSettings.md)（其「这些类不在 NDF 375」仅在 everything 的 375 类内成立——实际在 soundservicevolumes.ndfbin）；[TBase_Apparence_Constante.md](TBase_Apparence_Constante.md)（TRAN 40/41 是 IMPR 路径 token 的旁证）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L5983–5990、L6027、L6071–6073、L7944–7947、L7998、L6053–6054；`archive/shelved/reverse_engineering/re_xrefs.pkl`；`data/orig/WarGame3.exe.orig`（只读反汇编，地址见 §4）。
- `archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h`、`ReferenceTree.h`、`DocumentReader.h`（IMPR / 0x09+0xAAAAAAAA = IMPORT；E-001）。
- `data/reports/vfs_index.json` + 全量 12,093 ndfbin 只读扫描（game_data + core/ndf.py）；`pc/ndf/nonpatchable/soundservicevolumes.ndfbin`、`pc/ndf/nonpatchable/clusterinitialisationnonpatchable.ndfbin`。
- `archive/shelved/bigmek_data/schema/component_audit.json`（TSoundAndMusicSwitchDescriptor count=1、sample 18514、4 props、documented_props 0）、`class_schema_all.json` L10729–10745、`zh_labels.json` L1081–1083。
- 社区（仅通用声音 mod 资料，无本类字段说明）：[wgrd-cons-tools Soundmodding](https://wgrd-cons-tools.readthedocs.io/en/latest/soundmodding/)、[ev1313/wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools)、[Wargame *.ess 论坛帖](http://aluigi.zenhax.com/viewtopic.php@t=988&start=40.html)。
- `web_search` 查询：`TSoundAndMusicSwitchDescriptor`、`TSoundServiceVolumesDescriptor`、`TSoundAndMusicVolumesDescriptor`、`TriggMusicDynamicEvent` Wargame、`soundservicevolumes.ndfbin`、`soundServicesVolumesDescriptor`、`Eugen "TSoundServiceVolumesDescriptor"` → 无字段级结果；`archive/research` 两个 mod SDK/docs 目录 grep 相关词 0 字段说明；旧 `docs/modules/00-overview.md`、`03-visual.md` 等均无本类专条。

---

**待办**：TSM-T1..T6 全部 `not_run`；动态音乐语义、Delay 单位、缺省字段的运行时后果、#24 的 Mode 语义未测（见 §8 / JSON `open_questions`）。
