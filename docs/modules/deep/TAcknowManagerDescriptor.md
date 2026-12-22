# TAcknowManagerDescriptor — 语音管理器描述符

> **状态**：`needs_test` · **置信度**：`确定`（类声明 / 唯一实例 / 引用图 / EXE 注册均已复算；运行期语义未测）
> **档案**：[TAcknowManagerDescriptor.json](../../../data/modules/deep/TAcknowManagerDescriptor.json) · 2026-12-22 · `deep-acknowmanager`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…c2c8`，126,019 对象 / 375 类 / 1,996 属性）只读全量复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。本轮未启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TAcknowManagerDescriptor 是《红龙》全局应答语音（acknowledgement）系统的总管描述符**：全库只有 **#926** 一个实例，只有 **2 个 ObjectReference**——`AcknowHqIntelContainer → #206`（239 条 HQ/Intel 事件播报）与 `AcknowUnitContainer → #927`（6,580 条单位语音应答）。它自己不含行、键、默认值或逻辑；它是整棵语音表在 NDF 里唯一的可达入口（经 `TWorldInterface #115030 → TSoundAndMusicSwitchDescriptor #18514 → #926`）。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **1**（#926，class_id 33，top=true，无名字） |
| 声明属性 | **2**：AcknowHqIntelContainer (178)、AcknowUnitContainer (179) |
| 填充 | 两个都 **1/1（fill 1.0）**，类型均为 `ObjectReference` |
| 入边 | **1 条**：TSoundAndMusicSwitchDescriptor #18514.AcknowManagerDescriptor |
| 出边 | **2 条**：#206、#927（各为唯一 owner） |
| 可达闭包 | **18,228** 对象 / 7 类 / 最深 4 跳 |
| 两棵子树 | HQ/Intel **718** 对象；Unit **17,509** 对象；交集 **0** |
| 直接共享 | manager / 两容器均 **0 共享**（各 1 入边）；共享发生在行→SD 层（Unit 788 个 SD） |
| T-34 | 引用图**不可达**；按值查表（RDA × 22 → 17 行 #1828–#1844） |

## 1. 它做什么

### 1.1 在语音系统里的位置

```text
TWorldInterface #115030                                   (top=true，全库无入边)
  .SoundAndMusicSwitchDescriptor → TSoundAndMusicSwitchDescriptor #18514
      .AcknowManagerDescriptor → TAcknowManagerDescriptor #926              ← 本类
          ├─ .AcknowHqIntelContainer → TAcknowHQIntelContainerDescriptor #206
          │       .Content[239] → TAcknowHQIntelDescriptor #207…#445
          │           .FXName → TSoundDescriptor #446…#684   (GENERATED_ACKNOW_HQ；239 个全 top=true)
          │               .TheSoundStream → TSoundStream #685…#923
          │                   .FileName = GameData:/Assets/Sons/Generated/Acknows/HQ_*.ol | Intel_*.ol
          │                       ↳ allplatforms/sound/assets/sons/generated/acknows/{fr,ger,us}/*.ess  (239×3=717)
          └─ .AcknowUnitContainer → TAcknowUnitContainerDescriptor #927
                  .Content[6580] → TAcknowUnitDescriptor #928…#7507
                      .FXName → TSoundDescriptor #7508…#12971  (GENERATED_ACKNOW_UNIT；全部 top=false)
                          .TheSoundStream → TSoundStream #12972…#18435
                              .FileName = GameData:/Assets/Sons/Generated/Acknows/TankSelect1_US.ogg
                                  ↳ allplatforms/sound/assets/sons/generated/acknows/tankselect1_us.ess
```

- 它是 **descriptor（数据配置）**，不是会运行的 manager：RTTI 里另有运行时类 `TAcknowManager`（见 §5），但 NDF 里没有它的对象。NDF 中属于这个类族的只有 5 个具体类：`TAcknowHQIntelContainerDescriptor` (29)、`TAcknowHQIntelDescriptor` (30)、`TAcknowManagerDescriptor` (33)、`TAcknowUnitContainerDescriptor` (34)、`TAcknowUnitDescriptor` (35)。
- 它**不查表、不发声、不做键匹配**：真正的键在行里（HQ/Intel 表是 `Faction × PrimaryType × State × TypeSpecific × Version`；Unit 表是 `MotherCountry × TypeSpecific × Action × Version`，其中 `TypeSpecific` = 单位 `AcknowUnitType`）；声音链是 行.FXName → TSoundDescriptor → TSoundStream → FileName。
- 两个字段互相**独立**：`#206` 与 `#927` 是两个不同的容器类，内容也不同；从 #926 出发的两棵子树交集 0。从 #206 出发只能到 HQ/Intel 的 239 条链（718 对象），从 #927 只能到单位语音的 6,580 条链（17,509 对象）。
- 全库只有这一条路径能到它：`#115030.SoundAndMusicSwitchDescriptor → #18514.AcknowManagerDescriptor → #926`；`#926` 的唯一入边就是 #18514（1 条），`#18514` 的唯一入边就是 #115030（1 条），`#115030` 没有 NDF 入边。
- EXE 侧（只读反汇编，见 §5）注册的对象大小 0x14 = vptr + 2 个指针；字段偏移 `AcknowHqIntelContainer`=+0x10、`AcknowUnitContainer`=+0xC；属性 vtable 的 RTTI 明确是 `TPropertyFastAndDumbReadWriteField<refptr<…ContainerDescriptor>>`（强类型）。**没有第 3 个隐藏字段**。

### 1.2 数字速查

- 唯一实例 `#926` 在 375 类按（−对象数, 类名）排序中第 **233** 位（该类 1 个对象；全库有 144 个类只有 1 个对象）；相邻类 id：32=TSoundStream、34=TAcknowUnitContainerDescriptor。
- 属性 id 178、179；声明顺序 `[AcknowHqIntelContainer, AcknowUnitContainer]`；声明为 `ObjectReference`，实际全部 1/1 填充；0 未知属性；无 `ClassNameForDebug` / `_ShortDatabaseName`；`top=true`（全库 30,258 个 top 对象之一）。
- 引用值自带类号：`AcknowHqIntelContainer=(206, class 29)`，`AcknowUnitContainer=(927, class 34)`。
- 闭包层分布：0 层=1（manager）；1 层=2（容器）；2 层=6,819（行）；3 层=5,703（TSoundDescriptor）；4 层=5,703（TSoundStream）。类直方图：TAcknowUnitDescriptor 6,580、TSoundDescriptor 5,703、TSoundStream 5,703、TAcknowHQIntelDescriptor 239、TAcknowManagerDescriptor 1、TAcknowHQIntelContainerDescriptor 1、TAcknowUnitContainerDescriptor 1。
- 闭包内 top=true 共 **242** = `#926` + `#206` + `#927` + **239 个 HQ SD**；两棵子树里单位表的 5,464 个 SD 全部 top=false（top 标志两表不同，克隆时别照抄错）。
- 全库 6,117 个 TSoundDescriptor、5,938 个 TSoundStream；两个 Acknow 表并集占用 **5,703** 个 SD = 6,117 − 414 个其它 SD；5,703 个 stream 与 SD 一一对应。全库含 `Acknow` 的 prop 行共 9 条 / 8 个属性名（`TypeForAcknow` 在两个类各一条，见 §1.3），含 Acknow 的类只有 5 个。
- **两个容器**：`TAcknowHQIntelContainerDescriptor #206`（top=true，1 属性 Content，239 项）与 `TAcknowUnitContainerDescriptor #927`（top=true，1 属性 Content，6,580 项）；它们不是列表本身而是容器对象，各自也只有 #926 的 1 条入边。
- **共享只在行→SD 层**：HQ 239 个 SD 全 1:1、0 共享；Unit 5,464 个 SD 里 788 个被 2–6 行共享（入度 1:4,676、2:570、3:117、4:93、5:7、6:1；共 1,904 行）。manager 和两个容器本身不共享。

### 1.3 全库 “Acknow” 名称面（确认没有第二套系统）

含 `Acknow`（不分大小写）的 prop 行共 9 条 / 8 个属性名（`TypeForAcknow` 在 TUniteAuSolDescriptor 与 TUniteDescriptor 各一条），全部列出：

| prop id | 属性 | 声明类 |
|---:|---|---|
| 178 | AcknowHqIntelContainer | TAcknowManagerDescriptor |
| 179 | AcknowUnitContainer | TAcknowManagerDescriptor |
| 195 | AcknowManagerDescriptor | TSoundAndMusicSwitchDescriptor |
| 450 | AcknowUnitType | TUniteAuSolDescriptor |
| 451 / 480 | TypeForAcknow | TUniteAuSolDescriptor / TUniteDescriptor |
| 1604 | SoundAcknowUnitPriority | TWargameEventInfoManagerDescriptor |
| 1605 | SoundAcknowUnitDuration | TWargameEventInfoManagerDescriptor |
| 1642 | AcknowHQ | TWorldInterface |

其中 `AcknowHQ` 是 UI Map（`TRAN 270 Scene_2D_TopInterface → TRAN 271 CalqueArray_TopUI`，**不是** #206）；`TSoundManager #18436` 的 `SoundDescriptors`（9 对 MapList）指向 `THudSoundDescriptor #18437–#18445`，是 HUD 警报音（键 `akcnow_*` / `acknow_*` / `fumigene`），与 #926 无入/出边；`#114252` 的两个 SoundAcknowUnit* 只是标量（#114252 的唯一入边是 `TModularUnitDescriptor #114244.Modules[5]{EventInfoManager}`；与本类无引用边）。

## 2. 两个声明属性（全部）

| 属性 (prop id) | 类型 → 目标类 | 填充 | 含义 / 典型 / 改法 |
|---|---|---:|---|
| `AcknowHqIntelContainer` (178) | `ObjectReference` → `TAcknowHQIntelContainerDescriptor` (class 29) | 1/1 | **HQ/Intel 事件播报表的指针** → #206（top=true，1 属性 Content）。#206.Content = 239 个 `TAcknowHQIntelDescriptor` #207–#445，Faction 缺省(0)=HQ 143 行 + Intel=1 96 行，74 个事件组，Version 1–8。要改内容去改 #206.Content（[TAcknowHQIntelDescriptor 深档](TAcknowHQIntelDescriptor.md)）；要整表替换才克隆 #206、改克隆的 Content、把本字段指过去。不要指到 #927（类不同）。 |
| `AcknowUnitContainer` (179) | `ObjectReference` → `TAcknowUnitContainerDescriptor` (class 34) | 1/1 | **单位语音应答表的指针** → #927（top=true，1 属性 Content）。#927.Content = 6,580 个 `TAcknowUnitDescriptor` #928–#7507，MotherCountry × TypeSpecific(=AcknowUnitType) × Action(1/5/22/23) × Version 1–6 → FXName → SD (`GENERATED_ACKNOW_UNIT`) → stream → .ogg。要改内容去改 #927.Content（[TAcknowUnitDescriptor 深档](TAcknowUnitDescriptor.md)）；整表替换才克隆 #927 后改本字段。 |

### 2.1 AcknowHqIntelContainer

- **值**：`→ TAcknowHQIntelContainerDescriptor #206`（对象值 `(206, 29)`，top=true）。该容器只有 1 个属性 `Content: List[239]`，`Content[i].id = 207+i`（原版 #207–#445 连续，无缺无重）。
- **表内容**：239 行都走 `FXName → TSoundDescriptor #446–#684 → TSoundStream #685–#923 → .ol`；239 条 SD/stream/文件名**全部 1:1，0 共享**；239 个 SD 全部 `Settings_Identifier='GENERATED_ACKNOW_HQ'` 且全部 top=true；239 个 `.ol` 是 `HQ_*` 143 + `Intel_*` 96，**每个 stem 在 fr/ger/us 各一份 .ess**（717/717 存在，[TAcknowHQIntelDescriptor 深档](TAcknowHQIntelDescriptor.md)）。首行例：`#207 → SD #446 → stream #685 → HQ_Score_VictoryCondition_VictoireMineure_1.ol`。
- **本字段本身**：纯指针，没有数值可调；它指着的 #206 是 239 行的唯一 owner（#206 只有 #926 这一条入边）。
- **改法**：单条/单组播报 → 改 #206.Content（克隆行 → 克隆 SD/stream → FileName 用 `.ol` + 三语 `.ess` → append 到 Content）；只有整表替换才：克隆 #206 → 改克隆的 Content → 把 `#926.AcknowHqIntelContainer` 指到克隆。改指后原 #206 变为 0 入边（孤立）。**不要**把本字段指到 #927 或其它类；**不要**在生产 NDF 上删本字段（缺省/空表行为未测，AM-T2/T3）。

### 2.2 AcknowUnitContainer

- **值**：`→ TAcknowUnitContainerDescriptor #927`（对象值 `(927, 34)`，top=true）。该容器只有 1 个属性 `Content: List[6580]`，Content 是 `TAcknowUnitDescriptor` #928–#7507（连续、无缺无重）。
- **表内容**：6,580 行 → **5,464 个不同** TSoundDescriptor #7508–#12971 → 5,464 个 TSoundStream #12972–#18435 → 5,464 个不同 `.ogg`（`GameData:/Assets/Sons/Generated/Acknows/`；全部 top=false，Settings_Identifier 全 `GENERATED_ACKNOW_UNIT`）。788 个 SD 被 2–6 行共享（1,904 行）；5,464 个 basename 都有同名 `.ess`（[TAcknowUnitDescriptor 深档](TAcknowUnitDescriptor.md)）。首行例：`#928 → SD #7508 → stream #12972 → TankSelect1_US.ogg`（US、TypeSpecific 22、Action 22、Version 1）。
- **本字段本身**：纯指针；#927 的 6,580 行唯一 owner 是它上面的 #926 本字段（#927 只有 #926.AcknowUnitContainer 这一条入边）。
- **改法**：单条/单组语音 → 改 #927.Content；只有整表替换才：克隆 #927（拷贝其 Content 的引用列表；注意编辑器的克隆是“引用”还是“深拷贝”）→ 改克隆 Content → 把 `#926.AcknowUnitContainer` 指到克隆。**不要**把本字段指到 #206；不要以为改这个指针能改单个单位（见 §3.4 T-34）；单位侧还要 MotherCountry 与 AcknowUnitType 的值命中。

### 2.3 两张表的对照（帮助别指错）

| 项 | #206（AcknowHqIntelContainer） | #927（AcknowUnitContainer） |
|---|---|---|
| 容器类 | TAcknowHQIntelContainerDescriptor (29) | TAcknowUnitContainerDescriptor (34) |
| 行类（行数、id） | TAcknowHQIntelDescriptor；239 行 #207–#445 | TAcknowUnitDescriptor；6,580 行 #928–#7507 |
| 行属性数 | 11 | 9 |
| 行键 | Faction × PrimaryType × State × TypeSpecific × Version | MotherCountry × TypeSpecific(=AcknowUnitType) × Action × Version |
| 声音链 | 239 SD #446–#684 → 239 stream #685–#923 | 5,464 SD #7508–#12971 → 5,464 stream #12972–#18435 |
| FileName | 239 个 `.ol`（HQ_* / Intel_*）→ fr/ger/us 三语 `.ess`（717） | 5,464 个 `.ogg` → 5,464 个 `.ess`（每 stem 一份） |
| SD top 标志 | 239 个全 **true** | 5,464 个全 **false** |
| 共享 | 0（全 1:1） | 788 个 SD 被 2–6 行用（1,904 行） |
| 组 / 变体 | 74 个事件组；Version 1–8 | 1,570 个 (国家,型,动作) 组合；Version 1–6 |
| 本类字段 | AcknowHqIntelContainer (178) | AcknowUnitContainer (179) |

## 3. 引用关系 / 图

### 3.1 入边与唯一入口链

```text
TWorldInterface #115030            (无 NDF 入边；top=true)
  .SoundAndMusicSwitchDescriptor → TSoundAndMusicSwitchDescriptor #18514
      .AcknowManagerDescriptor → TAcknowManagerDescriptor #926
```

| 目标 | 入边数 | 来源 |
|---|---:|---|
| TAcknowManagerDescriptor #926 | **1** | TSoundAndMusicSwitchDescriptor #18514.AcknowManagerDescriptor |
| TSoundAndMusicSwitchDescriptor #18514 | **1** | TWorldInterface #115030.SoundAndMusicSwitchDescriptor |
| TAcknowHQIntelContainerDescriptor #206 | **1** | TAcknowManagerDescriptor #926.AcknowHqIntelContainer |
| TAcknowUnitContainerDescriptor #927 | **1** | TAcknowManagerDescriptor #926.AcknowUnitContainer |
| TWorldInterface #115030 | 0 | —（top-level 根） |

- 全库递归扫描（OBJECTREF / LIST / MAPLIST / MAP）后，**没有**其它类/字段指向 #926；没有第二个 manager；也没有指向 #206/#927 的其它字段。全部 5 个节点都 top=true。
- #18514 的另外 3 个属性（都在同一个 switch 对象上，不属于本类）：`SoundServiceVolumesDescriptor=TRAN[39] 'IntrinsicOperatorEqual'`、`TriggMusicDynamicEventEnabled=True`、`TriggMusicDynamicEventDelay=10.0`。不要把它们当语音开关。
- **不在 unit/module 引用链里**：`TUniteAuSolDescriptor` / `TModuleSelector` / `unit.Modules` 中没有任何指向 #926 的边；整个 T-34 的 295 对象闭包都不含 #926/#927/#206/#18514/#115030。

### 3.2 出边与闭包

- 出边只有 2 条：#206、#927。之后是行 → SD → stream 的树；**无环**。
- BFS 闭包（含 #926）：**18,228** 个对象 / 7 类 / 最深 4 跳。
  - depth 0：1（#926）
  - depth 1：2（#206、#927）
  - depth 2：6,819（239 + 6,580 行）
  - depth 3：5,703（TSoundDescriptor；239 + 5,464 去重后）
  - depth 4：5,703（TSoundStream）
- 类直方图：TAcknowUnitDescriptor 6,580；TSoundDescriptor 5,703；TSoundStream 5,703；TAcknowHQIntelDescriptor 239；TAcknowManagerDescriptor 1；TAcknowHQIntelContainerDescriptor 1；TAcknowUnitContainerDescriptor 1。
- 两个子树交集 **0**：HQ/Intel 718 个 = 容器 1 + 行 239 + SD 239 + stream 239；Unit 17,509 个 = 容器 1 + 行 6,580 + SD 5,464 + stream 5,464。含 manager 合计 18,228。
- 闭包内 top=true 共 242（#926 + #206 + #927 + 239 个 HQ SD）；Unit 表的 SD 5,464 个全 top=false。

### 3.3 共享

- **本类 / 两个容器**：不共享——#926 只有 1 条入边；#206、#927 各只有 #926 的 1 条入边。
- **HQ/Intel 表**：#206.Content 239 行 → 239 个不同 SD / 239 stream / 239 文件名，SD 入度分布 `{1:239}`，0 共享。
- **Unit 表**：#927.Content 6,580 行 → 5,464 个不同 SD / 5,464 stream / 5,464 文件名。SD 入度分布 `{1:4676, 2:570, 3:117, 4:93, 5:7, 6:1}` → **788 个 SD 被 2–6 行使用（1,904 行）**。改 SD/stream 前先查入度（详见 TAcknowUnitDescriptor 深档）。
- 两表 SD 并集 5,703 = 全库 6,117 个 TSoundDescriptor − 414 个其它；**两表之间 0 共享**（HQ 的 SD 范围 #446–#684 与 Unit 的 #7508–#12971 不重叠）。

### 3.4 T-34 与本类

- `Unit_T34_85M #19914`（`TUniteAuSolDescriptor`；`ClassNameForDebug='Unit_T34_85M'`，`MotherCountry='RDA'`，`AcknowUnitType=22`，`TypeForAcknow=108`）的 295 个对象闭包里**没有** #926/#927/#206/#18514/#115030。它是通过“值”查全局表的，不是通过指针挂到本类上的。
- RDA × 22 在 #927.Content 内共 **17 行**（#1828–#1844）：
  - Select 6 条 #1828–#1833 → SD #8264–#8269 → stream #13728–#13733 → `TankSelect1..6_RDA.ogg`
  - Move 5 条 #1834–#1838 → SD #8270–#8274 → stream #13734–#13738 → `TankMove1..5_RDA.ogg`
  - Attack 5 条 #1839–#1843 → SD #8275–#8279 → stream #13739–#13743 → `TankAttack1..5_RDA.ogg`
  - Event/Damage 1 条 #1844 → SD #8280 → stream #13744 → `TankEvent1_RDA.ogg`
  - 样例 #1828（Version 1，Action 22，Nationalite=1）→ `TSoundDescriptor #8264`（`GENERATED_ACKNOW_UNIT`）→ `TSoundStream #13728` → `GameData:/Assets/Sons/Generated/Acknows/TankSelect1_RDA.ogg`。
- **要改 T-34 的语音**：改 #927.Content 的对应行（或改单位 `AcknowUnitType`/`MotherCountry` 的值去命中别的组），不是改 #926 的指针。`TypeForAcknow`（108）不是本表的键（见 TAcknowUnitDescriptor 深档）。

## 4. 怎么用 / 怎么改

> 原则：**单条语音改动永远不进 #926**；#926 只在“换整张表 / 换整个 manager”时用。

1. **定位**：`TWorldInterface #115030.SoundAndMusicSwitchDescriptor → TSoundAndMusicSwitchDescriptor #18514.AcknowManagerDescriptor → #926`。也可按 id #926（类 33）或按类筛选（全库仅 1 个）。它无名字字段，`top=true`。
2. **单条 / 单组增改（推荐路径）**：不改本类。
   - HQ/Intel：`#926.AcknowHqIntelContainer → #206.Content`（239 行）→ 克隆 `TAcknowHQIntelDescriptor` 行 → 克隆 SD/stream → 改 FileName（`.ol`；fr/ger/us 三份 `.ess`）→ append 回 #206.Content。
   - Unit：`#926.AcknowUnitContainer → #927.Content`（6,580 行）→ 克隆 `TAcknowUnitDescriptor` 行 → 克隆 SD/stream → 改 FileName（`.ogg` → 同名 `.ess`）→ append 回 #927.Content。
   - 细节、键、共享与坑见 [TAcknowHQIntelDescriptor.md](TAcknowHQIntelDescriptor.md) / [TAcknowUnitDescriptor.md](TAcknowUnitDescriptor.md)。
3. **整表替换（改 #926 的字段）**：
   - 克隆对应容器类对象（`TAcknowHQIntelContainerDescriptor` 或 `TAcknowUnitContainerDescriptor`）——它们只有一个 `Content` List；把新表做成它的 Content（引用原版行，或引用克隆/新行）。
   - 把 `#926` 上对应字段改为指向新容器。原容器仍是旧对象，但已无入边（孤立；它仍 top=true，是否会被引擎按 top 列表枚举/加载未测）。
   - 两条字段独立：只换 HQ 表就只改 `AcknowHqIntelContainer`，Unit 表不受影响；反之亦然。
   - 注意：容器对象当前 top=true；新容器要不要 top=true 未测（AM-T4）。不要只做 clone 不接线。
4. **整体换 manager / 并存第二套**：克隆 #926（2 个引用）→ 设好要用的两个容器 → 把 `#18514.AcknowManagerDescriptor` 改指克隆（#18514 是 #926 的唯一入边来源；只克隆 #926 不改 #18514，克隆没有任何引用，不会生效）。改 #18514 这一个字段会同时切两张表；只想换一张用第 3 步。能否共享容器（新 manager 复用原 #206/#927）未知（AM-T6）。
5. **停用 / 空表**：可把对应字段指向 `Content=[]` 的克隆容器（空 List 能否被接受、是否静音、是否影响另一张表：未测，AM-T2）；或克隆 manager 留一个字段缺省（未测，AM-T3）。**不要**在主线 NDF 上直接删 #926/#206/#927、删字段或留悬空引用，除非先备份并确认加载行为。
6. **不要碰的东西**：
   - `#18514` 的其余 3 个属性（SoundServiceVolumesDescriptor / TriggMusicDynamicEventEnabled / TriggMusicDynamicEventDelay）属于声音/音乐开关，不是应答语音管理；NDF 的 switch 类只有这 4 个字段（EXE 还多出 MusicInGameDescriptor、TriggMusicDynamicEventType，见 §5）。
   - `TSoundManager #18436`（HUD 声音）、`TWorldInterface.AcknowHQ`（UI Map）、`TWargameEventInfoManagerDescriptor #114252`（SoundAcknowUnitPriority/Duration）与本类都不是同一件事（见 §6）。
7. **改完校验（按顺序）**：
   - #926 的两个字段仍各指正确类型：`AcknowHqIntelContainer → class 29`、`AcknowUnitContainer → class 34`（ObjectReference 值带类号）。
   - #206.Content 长度 239 且全是 TAcknowHQIntelDescriptor；#927.Content 长度 6,580 且全是 TAcknowUnitDescriptor。
   - 每个受影响行的 `FXName → TSoundDescriptor → TheSoundStream → TSoundStream.FileName` 链完整；Settings_Identifier 保持 `GENERATED_ACKNOW_HQ` / `GENERATED_ACKNOW_UNIT`；`.ol` 三语 / `.ogg` 单 `.ess`。
   - `#18514.AcknowManagerDescriptor` 仍指 #926（或你的克隆 manager）；请求链上的所有 ObjectReference 类号都对。
   - 若编辑器的 `clone` 是浅拷贝，注意修改 Content 列表本身 vs 复用原列表（复制容器后先确认 Content 独立）。

## 5. EXE / RTTI 静态证据（只读反汇编）

> `data/orig/WarGame3.exe.orig`（30,103,040 B，PE；pefile+capstone 只读）。以下地址全部是本机字节码/字符串表复核结果，未运行游戏。

- **RTTI**（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt)）：
  - L5979–5982 `TPropertyTraits<refptr<TAcknowManagerDescriptor>>`；L6071 `TPropertyFastAndDumbReadWriteField<refptr<TAcknowManagerDescriptor>>`（这里是 #18514 的 `AcknowManagerDescriptor` 字段的类型 traits）。
  - L6629–6636 `refptr<TAcknowHQIntelContainerDescriptor>` / `refptr<TAcknowUnitContainerDescriptor>` 的 traits。
  - L6672–6679：`TAcknowDescriptor`、`TAcknowHQIntelDescriptor`、`TAcknowHQIntelContainerDescriptor`、`TAcknowUnitDescriptor`、`TAcknowUnitContainerDescriptor`、`TAcknowSoundReferenceContainer`、`TAcknowManagerDescriptor`、`TAcknowManager`——其中 `TAcknowDescriptor`、`TAcknowSoundReferenceContainer`、`TAcknowManager` 只在 RTTI（NDF 没有这三个类的对象）；其余五个是 NDF 类（class id 29/30/33/34/35）。
  - L6694–6695：`TPropertyFastAndDumbReadWriteField<refptr<TAcknowHQIntelContainerDescriptor>>` / `<refptr<TAcknowUnitContainerDescriptor>>`（本类两个字段的字段模板）。
- **类注册**：VA `0xA67B43–0xA67BA9` 是 `TAcknowManagerDescriptor` 的注册函数；`push 0x14` 是对象大小（20 B），类名常量 VA `0x19A3970`，全局 `0x2035AA4`，类 getter `0xA67B20`（被 `0xA6A251` 调用）。对照：`TAcknowHQIntelContainerDescriptor` 注册大小 `0x30`、`TAcknowUnitContainerDescriptor` `0x3C`、`TAcknowHQIntelDescriptor` `0x40`、`TAcknowUnitDescriptor` `0x34`（容器/行对象比“一个 List/字段表”大，可能有运行时索引字段；未拆）。
- **属性注册**：VA `0xA6A590`（属性注册函数）：
  - `AcknowHqIntelContainer`：在字段偏移 **+0x10**，构造器 `0xA63960`，属性 vtable `0x19A3E00` → RTTI 完整名 `TPropertyFastAndDumbReadWriteField<refptr<TAcknowHQIntelContainerDescriptor>>`；字符串引用 `0xA6A59B` → VA `0x19A398C`。
  - `AcknowUnitContainer`：在字段偏移 **+0xC**，构造器 `0xA639E0`，属性 vtable `0x19A3E38` → RTTI `TPropertyFastAndDumbReadWriteField<refptr<TAcknowUnitContainerDescriptor>>`；字符串引用 `0xA6A5B4` → VA `0x19A39A4`。
  - 属性注册列表在 `0xA6A27D`（`push 0xA6A590`）挂到类上；`0xA6A250 → 0xA67B20` 取类。
  - 结论：对象大小 0x14 = vptr 4 B + 两个指针（各 8 B，分别 +0xC/+0x10）；**没有第 3 个隐藏属性**。注意内存顺序：Unit 在 +0xC，HqIntel 在 +0x10，与 NDF 声明顺序（HqIntel 178 → Unit 179）相反。
- **EXE schema 字符串表**（offset `0x15A2D70`）：`TAcknowManagerDescriptor` 后面紧跟 **且仅跟** `AcknowHqIntelContainer`、`AcknowUnitContainer` 两个属性名；类名 xref `0xA67B83`。与 NDF 的 2 个声明一致。
- **旁证，不属本类**：同一 EXE schema 字符串表里 `TSoundAndMusicSwitchDescriptor` 列出 **6** 个属性名：`AcknowManagerDescriptor`、`MusicInGameDescriptor`、`SoundServiceVolumesDescriptor`、`TriggMusicDynamicEventEnabled`、`TriggMusicDynamicEventType`、`TriggMusicDynamicEventDelay`；而 NDF #18514 只有 4 个（少了 `MusicInGameDescriptor` 和 `TriggMusicDynamicEventType`）。这是 switch 类的差价，不是本类；建议 TSoundAndMusicSwitchDescriptor 深档核对。
- **旧资料**：`archive/shelved/bigmek_data/schema/component_audit.json` L12069–12125 有 `TAcknowManagerDescriptor`：count 1，sample_ids `[926]`，两 props，refs 两类，`documented_props: 0`；`class_schema_all.json` L99；`zh_labels.json` L1454 仅“管理器描述符”。WGRD-Mod-Toolkit-src 与 rd_mod 文档无字段级说明（grep Acknow 0 命中；rd_mod DATA_MODEL.md L49 仅把它记作“语音确认”）。

## 6. 坑（完整列表见 JSON `pitfalls`）

1. **不是表**：只有 2 个 ObjectReference，没有 Content/List/标量；不要往 #926 加行。
2. **两字段不等价**：HqIntel→#206（239 行 HQ/Intel，`.ol` 三语）与 Unit→#927（6,580 行单位，`.ogg`）——不能互换；类号 29 / 34 不同。
3. **唯一实例、唯一入边**：#926 ← #18514.AcknowManagerDescriptor ← #115030.SoundAndMusicSwitchDescriptor ←（无）。#115030 无入边。
4. **不是单位模块**：T-34 的 295 对象闭包不含它；单位语音靠 `MotherCountry × AcknowUnitType × Action` 值查全局表。不要挂进 unit.Modules（没有 ControllerName，也不是 selector 目标）。
5. **只克隆 #926 不改 #18514 = 没接上**：克隆 manager 必须把 #18514.AcknowManagerDescriptor 指过去才生效。
6. **ObjectReference 带类号**：(206,29)/(927,34)；错类会被校验拒。
7. **两个容器各只有 #926 一条入边**：改指后旧容器变 0 入边；删容器留悬空未测。
8. **TWorldInterface.AcknowHQ 是 UI Map**（`Scene_2D_TopInterface → CalqueArray_TopUI`），不是 #206。
9. **TSoundManager #18436 是 HUD 声音**（9 个 THudSoundDescriptor，键 `akcnow_*`/`acknow_*`/`fumigene`；被 #115030 与 #114252 的 HudSoundManager 引用）；与 #926 无引用边。
10. **#114252 的 SoundAcknowUnitPriority=1 / Duration=5 是标量**，不在本类，也无引用边；不要当本类默认值。
11. **TAcknowManager 是运行时类**（RTTI），NDF 里无对象；别把它当实例去找。`TAcknowSoundReferenceContainer` / `TUnitAcknowSoundReference` 也只在 RTTI。
12. **大小写**：`AcknowHqIntelContainer`（不是 AcknowHQ…）、`AcknowUnitContainer`；类名 Manager 单数。
13. **声明顺序≠内存偏移**：NDF HqIntel(178) → Unit(179)；EXE Unit +0xC → HqIntel +0x10，对象大小 0x14。按属性名读。
14. **HQ 字段不只 HQ**：#206 的 239 行 = HQ 143 + Intel 96；没有单独的 Intel 容器。
15. **两表 SD 的 top 不同**：HQ 239 个 SD 全 top=true；Unit 5,464 个 SD 全 top=false；`.ol` 需三语 `.ess`、`.ogg` 单 `.ess`——不要套错规则。
16. **top=true 的 #206/#927 仍有唯一 owner #926**：别当“共享表”随便改。
17. **无名字**：#926/容器/行都没有 `ClassNameForDebug`/`_ShortDatabaseName`；靠 id #926 或按类筛（此类仅 1 个对象，rank 233/375）。
18. **#18514 其它 3 个字段不是语音表**：改它们不能改语音（EXE 还多出两个 NDF 没有的属性名，见 §5）。
19. **改 #926 是整表替换，不是改某条内容**：单条语音仍要进 #206/#927.Content。
20. **共享在下面两层**：HQ 0 共享；Unit 788 个 SD 被 2–6 行使用（1,904 行）；改 SD/stream 前查入度。manager/容器本身 0 共享。
21. **空/缺字段未知**：NDF 可省属性，但 ObjectReference 缺省/空 List 的加载行为无样本；先做 AM-T2/T3，不要在生产 NDF 做。
22. **不要拿 `TypeForAcknow` 当本表键**（T-34=108）：它是 TUniteAuSolDescriptor 的另一个 Int32，与本类无引用边；单位表键是 MotherCountry × AcknowUnitType(TypeSpecific) × Action。
23. **“Acknow” = acknowledgement（应答）**：本类不管武器开火声（TSoundHappening）、HUD 声音（THudSoundDescriptor/TSoundManager）、音乐（MusicInGameDescriptor）。
24. **本轮只读**：未启动游戏、未改 NDF；所有运行期结论都是待验证假设。

## 7. 实验规格（全部 `not_run`）

| id | 状态 | 做什么 / 验证什么 |
|---|---|---|
| AM-T1 | not_run | 克隆 #926（及 #206/#927 克隆，Content 浅拷贝）→ #18514.AcknowManagerDescriptor 指克隆 manager → 启动听 T-34 与 HQ_Order_Move；再把克隆 manager 的 Unit 字段指到删掉 RDA×22 的克隆 #927，验证 #18514 是唯一入口、克隆 manager 生效、字段切换即时生效。 |
| AM-T2 | not_run | 空表 + 两字段独立：克隆 #206 把 Content 设 `[]`，让 `AcknowHqIntelContainer` 指它；触发 HQ/Move 与 T-34 Select，看 HQ 静音而单位语音正常；再反向（Unit 空表 vs HQ 正常）。记录是否加载/崩溃。 |
| AM-T3 | not_run | 缺字段：克隆 #926 只保留一个字段（省 AcknowHqIntelContainer），#18514 指它；再反向。验证 ObjectReference 缺省/null 的加载行为与是否两字段必填。 |
| AM-T4 | not_run | top 标志：克隆 #927（Content 一样）但 top=false，指到 #926.AcknowUnitContainer；再克隆 #926 设 top=false，让 #18514 指它。看是否仍加载、T-34 是否发声。 |
| AM-T5 | not_run | 错类引用：克隆 #926 把 HQ 字段指 #927（类 34）或 Unit 字段指 #206（类 29）；先用编辑器 check 看类校验，再在备份环境观察加载器行为。 |
| AM-T6 | not_run | 共享容器/多 manager：克隆 #926，两字段都指原 #206/#927（共享容器），#18514 指新 manager；确认语音一致；再只改新 manager 一个字段，看两 manager 是否独立/能否共享容器。 |

> 本轮未启动游戏。所有测试均为实验规格；实验前备份并保留原版对照。

## 8. 不确定项（完整见 JSON `open_questions`）

- **运行期如何使用**：RTTI 有 `TAcknowManager`（无 NDF 对象），但它是初始化时拷贝这两个指针、还是每次查询读 descriptor，未知。
- **top 是否必需**：只经引用可达的 top=false 克隆容器/manager 能否加载（AM-T4）？空表/缺字段会静音、回退、报错还是崩溃（AM-T2/T3）？
- **容器对象比“一个 List”大**（HQ 注册 0x30、Unit 0x3C）——可能有运行时查找索引/缓存/隐藏结构；影响“顺序是否敏感、能否 append、重复行如何处理”。NDF 层看不到。
- **仅 RTTI 的 TAcknowSoundReferenceContainer / TUnitAcknowSoundReference / TAcknowDescriptor** 与 TAcknowManager 的关系未知。
- **为什么两个容器**：HQ/Intel 与 Unit 是否走不同查询/优先级/音量总线？两个字段是否完全独立（AM-T2）？
- **PlayEventMessageSounds=True** 是否总开关？#114252 的 SoundAcknowUnitPriority/Duration 如何参与？`AcknowHQ` UI Map 的用途？
- **TSoundAndMusicSwitchDescriptor 的 EXE 属性表多出 MusicInGameDescriptor / TriggMusicDynamicEventType**（NDF 没有），以及 `SoundServiceVolumesDescriptor=TRAN[39]` 的语义——属该类的未知。
- **是否有代码硬编码 #926 id / 按 top-level 单例取**（数据层只能证明唯一引用入口是 #18514）。
- 更多：见 JSON `open_questions`（15 条）与测试 AM-T1..T6。

## 9. 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2/§3（深度档案字段标准；只读范围）。
- [schema_reference.json](../../../data/reports/schema_reference.json) → TAcknowManagerDescriptor（L2654）；TAcknowHQIntelContainerDescriptor（L2380）、TAcknowUnitContainerDescriptor（L2691）、TSoundManager（L2841）、TSoundAndMusicSwitchDescriptor（L2923）、TWargameEventInfoManagerDescriptor（L24295）、TWorldInterface（L24741）。
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性）+ [core/ndf.py](../../../core/ndf.py)、[core/ndf_explore.py](../../../core/ndf_explore.py)：2026-12-22 只读全量复算。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L503–507；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.1–3.3（L140–195）、§4.5（L340–370）。
- 兄弟深档：[TAcknowUnitDescriptor.md](TAcknowUnitDescriptor.md)、[TAcknowHQIntelDescriptor.md](TAcknowHQIntelDescriptor.md)、[TSoundDescriptor.md](TSoundDescriptor.md)、[TSoundStream.md](TSoundStream.md)、[TSoundHappening.md](TSoundHappening.md)、[THudSoundDescriptor.md](THudSoundDescriptor.md)（附 JSON）。
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L5979–5982、L6071、L6629–6636、L6658–6663、L6672–6679、L6694–6695。
- `data/orig/WarGame3.exe.orig`（30,103,040 B）PE 只读反汇编（pefile + capstone）：0xA67B43 类注册（size 0x14）、0xA6A590 属性注册（+0x10 HQ / +0xC Unit）、属性 vtable 0x19A3E00 / 0x19A3E38、schema 字符串表 0x15A2D70、0xA6A250 挂接。
- `archive/shelved/bigmek_data/schema/component_audit.json` L12069–12125；`.../class_schema_all.json` L99；`archive/shelved/projects/editor/zh_labels.json` L1454。
- 社区：WGRD-Mod-Toolkit-src 的 `parameters/*.md`、tutorials（grep Acknow/acknowledg → 0 命中）；rd_mod docs `DATA_MODEL.md` L49（6,580 TAcknowUnitDescriptor = “语音确认”，无字段语义）；全 rd_mod docs grep Acknow → 0 命中。
- Web：[wgrd-cons-tools Soundmodding 文档](https://wgrd-cons-tools.readthedocs.io/en/latest/soundmodding/)（`.ess`/`.sformat`/`mainsound.mpk`/`edat` 的替换式改声流程；不涉及 AcknowManagerDescriptor）、[wgrd-cons-tools 仓库](https://github.com/ev1313/wgrd-cons-tools)；web_search 多组关键词无本类字段级社区说明。
- [COMMUNITY_TOOLS.md](../../COMMUNITY_TOOLS.md) L27–31、L92–94。

## 10. 旧资料 / 对照速记

- `component_audit.json` 的 `TAcknowManagerDescriptor` 条目只有计数（1 / sample 926 / 两 prop / refs 两类 / documented_props 0），没有语义；`zh_labels.json` 只给“管理器描述符”；旧 `docs/modules/03-visual.md` / `00-overview.md` / `06-misc.md` 中没有 `AcknowManager`（grep 0）。
- `TAcknowUnitDescriptor` / `TAcknowHQIntelDescriptor` 两个 batch11 深档已经叙述了容器和两张表的内容；本档补上**它们共同的上游 manager**：唯一实例、两个强类型容器指针、唯一入口、闭包/共享与整表替换改法。
