# TDeploiementGamePhaseDescriptor · 部署游戏阶段描述符

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-deploiementphase` · 状态 **needs_test** · 置信度 **推测**
> 机器可读版：[`data/modules/deep/TDeploiementGamePhaseDescriptor.json`](../../../data/modules/deep/TDeploiementGamePhaseDescriptor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`（分配消息）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / 126,019 对象 / 375 类 / 1,996 属性 / 385,812 条 ObjectReference 边）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B，只读静态）。**未启动游戏、未改 NDF；tests 全部 not_run。**

## 0. 一句话与速查

**TDeploiementGamePhaseDescriptor 是经典 Wargame 战斗阶段机（#18571）中「部署阶段」的唯一描述符 #18573**：`GamePhaseType=1`（WargameDeploiementPhase）让管理器按类型查到它并调用 CreatePhase 造出 `TDeploiementGamePhase`；它把部署区管理器指向 `TDeploiementZoneManagerDescriptor #18575`（19 字段，闭包 48），并用 `GracePeriodForTimer=20` × `StepList` 四档倍率 `[6,4,2,1]` 提供「有人按 launch 后」的 **120 / 80 / 40 / 20 秒** 宽限倒计时。全库 **1 实例、4 个声明属性、5 出边/1 入边**，不在任何单位链上。

> **先纠正一个易混点**：任务消息里提到的 “Duration 等” **不在本类 schema**。`TDeploiementGamePhaseDescriptor` 只声明 `ZoneManagerDescriptor`、`GamePhaseType`、`GracePeriodForTimer`、`StepList` 四个属性；没有 `Duration`，也没有 `NextPhase`、`IsTimerPaused`、`GameTimeDurationInFrames`、`RealTimeDurationInSeconds`。本类不是时长表，也不保存战略循环；那些字段属于 `TWargameStrategicGamePhaseDescriptor`（#18629–#18631）或别的类。严格 NDF schema 下不能硬加（见 §2.5）。

| 问题 | 结论 |
|---|---|
| 它是什么 | 经典 Wargame 战斗（#18571）的部署阶段描述符；`GamePhaseDescriptorList[1]`；`GamePhaseType=1` |
| 类 / 实例 | class_id **64**；**1** 个实例 **#18573**；offset **1,256,480**；top=True；无 debug 名 / 短名 / EXPR 名 |
| 声明属性 | **4**（prop_id 348–351）：`ZoneManagerDescriptor`、`GamePhaseType`、`GracePeriodForTimer`、`StepList`；4/4 全填 |
| 谁引用它 | **1 条入边**：`TGamePhaseManagerDescriptor #18571.GamePhaseDescriptorList[1]`；反向闭包 2（#18571,#18573） |
| 它引用谁 | **5 条 OR 出边**：`ZoneManagerDescriptor→#18575`；`StepList[0..3]→#18576–#18579`；前向闭包 **53** |
| 兄弟 / 对照 | #18572 TWargameGamePhaseDescriptor（type 2，2 字段，ZoneManager→#18574）；战略 #18629–#18631（5→3→4 循环，带 Duration/NextPhase） |
| 运行期工厂 | vtable 槽 10 = **0xC01380** CreatePhase：`1→TDeploiementGamePhase`（0xC0 B，ctor 0xBCF710）；`2→TCommandGamePhase`（0x18 B，ctor 0xBC18B0）；其它→nullptr |
| 与 #18575 的关系 | #18573.ZoneManagerDescriptor(+0x10)→#18575。TDeploiementGamePhase 构造时 0xAA0240 读 [desc+0x10] → `call [vtable+0x28]`（#18575 的 CreateManager 0xBD0360）→ 存 [phase+0x10] |
| 关键坑 | `GracePeriodForTimer` 是**秒**不是百分比（EXE 编辑器标签错）；`StepList` 顺序/严格 > / −1 哨兵；#18575 的下游多为共享；改 `GamePhaseType` 1→2 会与 #18572 冲突 |
| 可达性 | T-34 #19914 的 295 对象闭包交集 **0**；`data/editor/project.json` 0 命中；`deep_clone.CLONE_CLASSES` 不含；/unit 不可达 |

## 1. 全量数据画像

### 1.1 唯一实例 #18573

`TDeploiementGamePhaseDescriptor` 在 `everything.ndfbin` 中 class index **64**、恰 **1** 个对象（offset 1,256,480，top=True，4 个属性 set；`schema_reference.json:5396–5452` 也是 objects=1、四个 prop `used=1/total=1/fill=1.0`；`docs/UNIT_SCHEMA.md:516` 1 实例 / 4 属性）。没有 `ClassNameForDebug`、没有 `_ShortDatabaseName`、没有 EXPR 名、没有第 5 个属性。

```text
TDeploiementGamePhaseDescriptor #18573   (offset 1256480, top=True, in=1, out=5, closure=53)
  ZoneManagerDescriptor   ObjectReference   -> TDeploiementZoneManagerDescriptor #18575
  GamePhaseType           Int32              1
  GracePeriodForTimer     Int32              20
  StepList                List[4]            [-> #18576, -> #18577, -> #18578, -> #18579]
```

字段名的全库归属也可核对：`ZoneManagerDescriptor` 只在 class 63/64（TWargameGamePhaseDescriptor / 本类）声明；`GamePhaseType` 在 63/64/79；`GracePeriodForTimer`(350) 与 `StepList`(351) **只**在本类声明。也就是说，宽限字段不是别处可复用的通用组件。

### 1.2 四个声明属性（按 prop_id）

| # | 属性（prop_id） | NDF 类型 | EXE 偏移 | #18573 的值 | 一句话 |
|---:|---|---|---:|---|---|
| 1 | `ZoneManagerDescriptor` (348) | ObjectReference | +0x10（基类） | → TDeploiementZoneManagerDescriptor **#18575** | 部署阶段区域管理器描述符 |
| 2 | `GamePhaseType` (349) | Int32 | +0x14（基类） | **1** = WargameDeploiementPhase | 类型查询 key + CreatePhase 的 switch |
| 3 | `GracePeriodForTimer` (350) | Int32 | +0x18 | **20** | 宽限倒计时基准秒数 |
| 4 | `StepList` (351) | List → ObjectReference × TGracePeriodStepForDeploiementTimer | +0x20 | [#18576,#18577,#18578,#18579] | 宽限阶梯（4 步） |

- 偏移来自只读反汇编：基类字段注册 **0xAA7EC0** 注册 `MenuDescriptor` +0xC、`ZoneManagerDescriptor` +0x10、`GamePhaseType` +0x14；本类字段注册 **0xBD2B60** 注册 `GracePeriodForTimer` +0x18、`StepList` +0x20。类工厂 0xBD0150 `push 0x30`（对象大小 **0x30 B**）。
- `StepList` 在 +0x20 注册，而 0xBD2350 运行时以 `[desc+0x28]` 作为 begin 指针、`[desc+0x2c]` 作为 count 读取（不是直接读 +0x20）；这里的 evector 内部布局没有继续追 loader（见 §6/§7）。
- `MenuDescriptor` (+0xC) 是 C++ 基类**有、NDF class 没声明**的字段；#18573 没写它（0），因此 0xAA0240 里创建菜单子对象的分支走不到。`schema_reference` 的 4 个 prop 和实际对象 4 个 prop 完全一致——**没有 Duration**。

### 1.3 入口树与兄弟

```text
TGamePhaseManagerDescriptor #18571   (top, 0 入边; EXPR $/GFX/Everything/gamePhaseManagerDescriptor; InitPhaseType=2)
  GamePhaseDescriptorList = [ #18572, #18573 ]
  ├─[0] TWargameGamePhaseDescriptor #18572        GamePhaseType=2 (WargameCommandPhase)
  │        └ ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574 (20 字段, 闭包 49)
  └─[1] TDeploiementGamePhaseDescriptor #18573    GamePhaseType=1 (WargameDeploiementPhase)   ← 本类
           ├ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575 (19 字段, 闭包 48)
           │    ├ AreaDefaultEffect → TAreaEffect #18580   (Everything; 入边 3)
           │    ├ CommandPointFeedbackDescriptor → #18591 → #18595 (label 入边 3)
           │    ├ ReinforcementLocationFeedbackDescriptor → #18583 (入边 3)
           │    ├ AerialCorridor… → #18584 / EnemyAerialCorridor… → #18585 (各入边 2)
           │    ├ MaritimeCorridor… → #18586 / EnemyMaritimeCorridor… → #18587 (各入边 2)
           │    ├ ReinforcementText Land/Sea/Air → #18592/#18593/#18594 → #18601/#18602/#18603
           │    └ AreaManagerProxy=TRAN[55]; 5 个 *Size; 3 个 *Offset
           └ StepList[0..3] → #18576(60,6) / #18577(120,4) / #18578(180,2) / #18579(-1,1)

TGamePhaseManagerDescriptor #18628 (EXPR $/GFX/Everything/campDynGamePhaseManagerDescriptor; InitPhaseType=5)
  GamePhaseDescriptorList = [#18629 (type5 Init), #18630 (type3 EnvoiOrdre), #18631 (type4 Realisation)]
  ← 这是 Army General / CampDyn 战略支，与 #18573 无 NDF 边，字段也不同（见 §4.2）
```

- #18573 的 `top=True` 只是 NDF 顶层标记，**不代表无引用**：仍有 1 条入边，正来自 #18571 的列表 `[1]`。
- #18573 **没有 EXPR 名**；入口根是管理器 #18571。管理器按 EXPR `$/GFX/Everything/gamePhaseManagerDescriptor` 被取（自写 EXPR 树解析，见 TGamePhaseManagerDescriptor 深档）；`ndf_explore.py object TDeploiementGamePhaseDescriptor` 找不到它，只能用 `class-objs` / `object 18573` / 从 #18571 的 list 进。
- #18572 是同一基类的兄弟，只有 `GamePhaseType=2` 与 `ZoneManagerDescriptor→#18574`（20 字段），**没有** `GracePeriodForTimer` / `StepList`。经典 list 的顺序 `[Command, Deploiement]` 不是执行顺序（实际部署在前），它只是按 `GamePhaseType` 的注册表。

### 1.4 闭包、共享与可达性

| 集合 | 数量 | 说明 |
|---|---:|---|
| #18573 前向闭包（含自身） | **53** | 自身 1 + 4 个 step + #18575 的 48 对象闭包 |
| #18573 反向闭包（含自身） | **2** | {#18573, #18571}；#18571 是 0 入边根 |
| #18571 前向闭包 | 61 | 2 阶段 + 2 ZoneManager + 4 step + 2 套 UI/路径子树 |
| #18575 前向闭包 | 48 | 部署区管理器子树 |
| #18574 前向闭包 | 49 | 指挥区管理器（多 #18581/#18582/#18588–#18590，共 6 个独有） |
| #115036 前向闭包 | 40 | 脚本区管理器（TWorldInterface #115030 下） |
| #18573 ∩ #18574 | **43** | 共享下游（无直接引用边） |
| #18573 ∩ #115036 | **35** | 共享下游（无直接引用边） |
| T-34 #19914 闭包 ∩ #18573 | **0** | 全单位链不可达 |

入度（全库 ObjectReference，递归 List/MapList/Map 统计）关键节点：

| 节点 | 入度 | 来源 |
|---|---:|---|
| #18573 | 1 | #18571.GamePhaseDescriptorList[1] |
| #18575 | 1 | #18573.ZoneManagerDescriptor |
| #18576–#18579 | 各 1 | #18573.StepList[0..3] |
| #18580 | 3 | #18574 / #18575 / #115036 的 AreaDefaultEffect |
| #18583 | 3 | #18574 / #18575 / #115036 的 ReinforcementLocationFeedbackDescriptor |
| #18584–#18587 | 各 2 | #18574 / #18575 的对应 Path |
| #18591–#18594 | 各 1 | 仅 #18575 的 4 个反馈槽（私有 wrapper） |
| #18595 | 3 | #18582 / #18591 / #115041 |
| #18601–#18603 | 各 3 | 三管理器的增援文本 wrapper |
| #18607 | 4 | 4 个 TRuseChronoLabelDescriptor 共用 TextStyleTimer |
| #18610 | 6 | 增援文本 label 共用 ParagraphStyle |
| #18611 | 3 | 3 个增援 label 共用 TextStyleName |
| #18548 | 47 | 全局 TGFxInstanceDirectRenderHandler |
| #18550 / #18551 / #18559 | 15 / 17 / 5 | 全局贴图 / 路径尺寸助手 / 可见性助手 |

- #18575 的 48 对象闭包中，**只有 5 个**属于部署管理器独占：`#18575`、`#18591`、`#18592`、`#18593`、`#18594`。其余 43 个与 #18574 共享（并也被 #115036 部分共享）。
- `data/editor/project.json` 对 `18573` / `TDeploiementGamePhaseDescriptor` **0 命中**；`core/deep_clone.CLONE_CLASSES` 不含本类或 #18575；`/unit` 与任何单位/模块链都进入不了。
- 全库 `data/` 下只有 1 个 `.ndfbin`（`data/ndf/everything.ndfbin`，1,578,004 B）；其他版本/安装包的 NDF 未扫。

## 2. 四个字段逐个讲

### 2.1 `ZoneManagerDescriptor` — 通往部署区管理器的唯一功能子对象

- 类型 `ObjectReference`，**#18573 唯一值 → #18575 TDeploiementZoneManagerDescriptor**（class 66；19 属性，prop_id 372–390；全部 1/1；top=True；offset 1,256,948；入边 1 = 本字段；闭包 48）。
- **运行期怎么用（本轮新读）**：

```text
TDeploiementGamePhase ctor 0xBCF710  (由 CreatePhase 0xC01380 的 type=1 分支 new(0xC0) 后调用)
  └─ call 0xAA0240(1, desc)             ; 基类 TGamePhase ctor
        [phase+8]  = desc                ; 保存描述符
        [phase+0xC] = 0
        [phase+0x10] = 0
        if [desc+0xC]: …创建菜单/UI 子对象…   ; MenuDescriptor，NDF 无此属性 → 0
        ecx = [desc+0x10]                ; ← ZoneManagerDescriptor (#18575)
        if ecx:
            eax = [ecx]                  ; vtable 0x19BB5FC
            call [eax+0x28]              ; CreateManager = 0xBD0360
            [phase+0x10] = eax           ; 保存部署区 manager
```

- #18575 自己的 CreateManager `0xBD0360`（vtable 0x19BB5FC 槽 10 = +0x28）：`new(0x1C)` → `call 0xC17570`（参数含 descriptor 与 1）→ 写 vtable `0x19BB4A8` → `[manager+0x18]=descriptor` → 返回。也就是说 **#18573→#18575 不是视觉附属关系，而是部署 stage 构造时创建 zone manager 的直接来源**。
- #18575 的 19 个字段分组成（不在这里逐条重写，详见 TDeploiementZoneManagerDescriptor 深档/后续档）：

| 组 | #18575 字段 / 目标 | 共享情况 |
|---|---|---|
| 区域叠层 | `AreaDefaultEffect` → TAreaEffect **#18580** `{MeshMaterial: TRAN[56] Everything}` | 入边 **3**（#18574/#18575/#115036） |
| 区域管理器 token | `AreaManagerProxy` = TRAN[55] `WorldFloorForIAProxy` | 全库只 #18574/#18575 两处使用 |
| CommandPoint 标签 | `CommandPointFeedbackDescriptor` → wrapper **#18591** → label **#18595** | wrapper 1 入边（私有）；label 3 入边 |
| 5 条路径 | `ReinforcementLocation`→**#18583**；`AerialCorridor`→**#18584**；`EnemyAerialCorridor`→**#18585**；`MaritimeCorridor`→**#18586**；`EnemyMaritimeCorridor`→**#18587** | #18583=3 入边；#18584–#18587 各 2 入边 |
| 5 个尺寸 | 25000×3（陆/空/敌空），35000×2（海/敌海） | 是 #18575 自己的 Float32 字段值 |
| 3 个文本标签 | `ReinforcementTextLand`→**#18592**→#18601；`Sea`→**#18593**→#18602；`Air`→**#18594**→#18603 | wrapper 各 1 入边（私有）；label 各 3 入边 |
| 3 个文本偏移 | 5000.0 × 3（Land/Sea/Air） | 是 #18575 自己的 Float32 字段值 |

- **#18575 没有 `AreaBlockedZoneEffect`**（那是 #18574 指挥管理器独有的第 20 个字段，→#18581 FX_Fumigene）。因此 #18575 的 `CommandPointFeedbackDescriptor` 在 C++ 是 **+0x14**；#18574 的该字段在 **+0x18**（0xBC8660 按阶段类型 1 取 +0x14、类型 2 取 +0x18，见 TCommandementZoneManagerDescriptor 深档）。**不要把 #18574 的 20 字段 schema 套到 #18575**；把 #18573 指到 #18574 会按错误布局读。
- 共享陷阱：#18575 自己的子对象的 3/2 入边说明它们被指挥/脚本区共用。`clone #18575→g_zm` 后只改了顶层指针，`AreaDefaultEffect`、5 个路径、4 个 label（#18595/#18601–#18603）与其深层样式仍共享。要隔离必须继续 clone 对应下游（#18580；#18583–#18587；label 与 TextStyle 等）。只改部署阶段可用：clone #18575，改 `#18573.ZoneManagerDescriptor→@g_zm`，再按需要 clone 子对象。

### 2.2 `GamePhaseType` — 1 = WargameDeploiementPhase

- 值 **1**（1/1）。它是 `TGamePhase::Type` 枚举。EXE 名表 VA `0x1D95668`：0 NotInitialized、1 WargameDeploiementPhase、2 WargameCommandPhase、3 CampDynEnvoiOrdre、4 CampDynRealisation、5 CampDynInit；TEugBInteger #123128=1 的导出名 `DeploiementPhase` 与 #18573.GamePhaseType=1 互相印证（TEugBInteger 深档）。
- 全库 5 个阶段描述符的 GamePhaseType 值：

| 值 | 名字 | 描述符 | 备注 |
|---:|---|---|---|
| 0 | NotInitialized | — | 仅枚举，没描述符 |
| **1** | **WargameDeploiementPhase** | **#18573 本类** | #18571.GamePhaseDescriptorList[1] |
| 2 | WargameCommandPhase | #18572 | #18571.InitPhaseType=2，列表 [0] |
| 3 | ModernWarfareCampDynEnvoiOrdrePhase | #18630 | 战略支，IsTimerPaused=True |
| 4 | ModernWarfareCampDynRealisationPhase | #18631 | 战略支，86400 s / 48 frames |
| 5 | ModernWarfareCampDynInitPhase | #18629 | 战略支，#18628.InitPhaseType=5 |

- **两处读取**：① `0xAB3FF0`（按类型查阶段）遍历 manager 的 `GamePhaseDescriptorList`，比较每个 `[desc+0x14]` 与请求 type，first-match；② 本类 vtable 槽 10 `0xC01380` 读 `[desc+0x14]` 决定 new 哪个运行期类：`1→new(0xC0)/call 0xBCF710`（TDeploiementGamePhase）、`2→new(0x18)/call 0xBC18B0`（写 vtable 0x19BAC04 = TCommandGamePhase）、其它 → nullptr。
- **危险改法**：把 #18573 的 1 改成 2 会与 #18572 的 type 2 重复；#18571 列表 `[#18572,#18573]` 的 first-match 永远先返回 #18572；且原本按 type 1 的部署查询落空（若该路径走 0xAB3FF0，返回 0 后 0xAA6996 起 `mov ecx,eax; mov edx,[eax]` 未判空，推测崩溃，未测）。改成 3–5/其它：本类 0xC01380 返回 nullptr。**要试另一条流程：clone 新描述符、改它的 GamePhaseType、同时重建 #18571.GamePhaseDescriptorList（以及必要 InitPhaseType），不要原地改唯一实例。**

### 2.3 `GracePeriodForTimer` — 20 秒的宽限基准（不是百分比）

- 值 **20**（1/1）。EXE +0x18，由本类字段注册 0xBD2B60 的 `push 0x18` 注册；`0xBD2384` 处 `mov ebx,[esi+0x18]`（esi=[phase+8] 描述符）。0xBD2350 的步长循环结束后 `imul eax,ebx`（0xBD23DA）→ 写 `[phase+0x90]`。
- **纯静态伪代码**（从 0xBD2350 读出）：

```text
if [phase+0x9d] != 0 and [phase+0x96] == 0 and [phase+0x90] <= 0:
    desc = [phase+8]                          ; #18573
    base = [desc+0x18]                        ; GracePeriodForTimer = 20
    e    = 0.2 * tick - [phase+0x98]          ; [phase+0x98] = Init 0xBD1033 时存下的秒快照
    mult = 1
    for p in range([desc+0x28], [desc+0x28] + [desc+0x2c]*4, 4):   ; StepList
        step = [p]
        t = (float)[step+0xC]                 ; TimeMaxInSecond
        if t > e or [step+0xC] == -1:         ; 严格大于；-1 是特例
            mult = [step+0x10]                ; GracePeriodMultiplicator
            break
    [phase+0x90] = base * mult                ; 秒数倒计时
    [phase+0x96] = 1                          ; 只初始化一次
```

- 默认四档（e 是「阶段 Init 起已过秒数」，不是剩余时间）：

| e = 已过秒数 | 命中步 | 倍率 | 倒计时 = 20×倍率 |
|---:|---|---:|---:|
| e < 60 | #18576 {TimeMaxInSecond=60, Multiplicator=6} | 6 | **120 s** |
| 60 ≤ e < 120 | #18577 {120, 4} | 4 | **80 s** |
| 120 ≤ e < 180 | #18578 {180, 2} | 2 | **40 s** |
| e ≥ 180（或命中 #18579 的 −1 哨兵） | #18579 {−1, 1} | 1 | **20 s** |

- `0xBD2870` 每 tick 把 `[phase+0x90]` 减 1；到 0 时以全局对象调用 `0xAB8510(…,2)`。`0xBD0FB0` init 在 0xBD1033 写 `[phase+0x98]` 秒快照；`0xBD35C0` 是另一个直接写 `[phase+0x90]` 的 setter（调用点 0xC01D1B，用途未追）；`0xBD2930 OnEndPhaseTimer` 只置 `[phase+0x95]=1`，不参与宽限计算。
- **标签错配**：EXE 里 `GracePeriodForTimer` 的编辑标签字符串是 `PourcentPointUniteADepenserPourDegriserBouton`（「解锁按钮要花多少百分比单位点」），而 `StepList` 的标签是 `TempsGracePourTimerEnSecond`（秒）。字段名、标签、imul 公式三者里只有前者的标签错；**按秒理解，不要按百分比**。
- 它不是总部署时限：EXE 另有 `wargame_server` 的 `DeploiementTimeMax`（字符串 0x15BCB6C；10–60 s 选项），两者谁覆盖谁未知。它也不是 `TCommandManagerModuleDescriptor.DeploymentDuration`（0.2 s，部署动作时长）或 `TModernWarfareTacticalGameRulesHelper.EconomyTimeOfGraceInMinutes`。

### 2.4 `StepList` — 4 个步长对象

- 值：**List[4] → #18576, #18577, #18578, #18579**（全部 class 67 `TGracePeriodStepForDeploiementTimer`；各 2 个 Int32，入度各 1，出边 0）。4 个对象各自 offset：18576=1257268、18577=1257300、18578=1257332、18579=1257364。

| 槽 | 目标 | TimeMaxInSecond (+0xC) | GracePeriodMultiplicator (+0x10) | 语义 |
|---:|---|---:|---:|---|
| StepList[0] | #18576 | 60 | 6 | e<60 档，120 s |
| StepList[1] | #18577 | 120 | 4 | 60≤e<120 档，80 s |
| StepList[2] | #18578 | 180 | 2 | 120≤e<180 档，40 s |
| StepList[3] | #18579 | **−1** | 1 | 哨兵步；e≥180 或前面都不命中时命中，20 s |

- **选择语义**：0xBD2350 按列表顺序遍历（begin=[desc+0x28]、count=[desc+0x2c]），条件 `(float)TimeMaxInSecond > e || TimeMaxInSecond == -1`；**不是**按数值排序，也不是「剩余时间」。−1 是特别判断（`cmp edx,-1`），命中时同样取它自己的倍率；若没有任何命中，fallback 倍率 = 1（→20 s）。默认目标中 #18579 的 −1 在最后，所以 e≥180 时实际先命中它。
- 4 个 step 值互不重复、各自入度 1，只属于 #18573 的 StepList 一个槽——改某个 step 的数值只会影响这一档（仍然是全局部署阶段）。**不要**让多个槽共用同一对象。
- 增删/重排 StepList 必须重写 #18573 的 List（NdfEditor 不支持）；`0xBD2350` 是否有长度/空表检查未发现专门代码（count=0 → begin==end → 直接 fallback ×1）。

### 2.5 本类**没有**的字段（与别类对照）

| 字段 | 属于谁 | 本类为什么没有 / 不要做什么 |
|---|---|---|
| `Duration` | 全库同名属性在 `THudSoundDescriptor` / `TMacroActionDescriptor_Wait` 等，不是本类 | `schema_reference.json` 的 4 个 prop 无 Duration；不要往本类硬加 |
| `NextPhase`、`GameTimeDurationInFrames`、`IsTimerPaused`、`RealTimeDurationInSeconds` | `TWargameStrategicGamePhaseDescriptor` #18629–#18631（5 个声明属性） | 那是 Army General / CampDyn 战略阶段机（#18628）；本类无这些字段，也不在 #18628 的 list 里 |
| `MenuDescriptor` | C++ 基类 TGamePhaseDescriptor 的字段（+0xC） | NDF class **未声明**（整个 375 类属性表里没有 `MenuDescriptor` 这个 prop），#18573 也未写；不要硬加 |
| `AreaBlockedZoneEffect` | `TCommandementZoneManagerDescriptor` #18574 独有（+0x14） | 不在 #18575，#18573 也不直接声明；它属于指挥阶段用的 zone manager |
| 总部署时限 / 计时器总秒数 | 服务器选项 `DeploiementTimeMax`／游戏规则等（未证） | 本类只存「launch 宽限」的 base 与阶梯；`Duration` 类字段不在此 |

> 结论：读/拼这个类时，**只要认 4 个字段**；改部署时长/切换逻辑要从别处找。任何“给 #18573 加 Duration 或 NextPhase”的尝试都会违反严格 NDF schema（对象只能带本类声明属性）并可能让 loader 不认。

## 3. 运行期证据一览（只读反汇编，`data/orig/WarGame3.exe.orig`）

| 符号 / 地址 | 说明 |
|---|---|
| RTTI `.?AVTDeploiementGamePhaseDescriptor@IA@Eugen@@`（名字 VA 0x1ED81E4；COL 0x1BB8D88；vtable 0x19BB478，11 槽） | 继承链 TDeploiementGamePhaseDescriptor → TWargameGamePhaseDescriptor → TGamePhaseDescriptor → TBaseClass → …；析构删除路径释放 0x30 B |
| 类工厂 0xBD0150 | `push 0x30`（对象大小）、类名串 0x19BB56C、ctor 0xBD24C0；结果存 [0x204BCC8] |
| 基类字段注册 0xAA7EC0 | MenuDescriptor +0xC（0x19A9124）、ZoneManagerDescriptor +0x10（0x19A9134）、GamePhaseType +0x14（0x19A914C） |
| 本类字段注册 0xBD2B60 | GracePeriodForTimer +0x18（0x19BB58C）、StepList +0x20（0x19BB5D0）；标签错配见 §2.3 |
| CreatePhase **0xC01380**（vtable 0x19BB478 槽 10） | `[desc+0x14]`：1→new(0xC0)+0xBCF710；2→new(0x18)+0xBC18B0（TCommandGamePhase，vtable 0x19BAC04）；其它→nullptr |
| TDeploiementGamePhase ctor **0xBCF710** → 基类 **0xAA0240** | 0xAA0240 保存 desc 到 [phase+8]；读 desc+0xC（Menu，null）与 desc+0x10（ZoneManagerDescriptor）；非 0 时 call [vtable+0x28] 并写 [phase+0x10] |
| #18575 类工厂 0xBD0200 段 | push 0x58（大小）、类名串 0x19BB628、ctor 0xBD2560；vtable 0x19BB5FC；槽 10 = 0xBD0360 |
| #18575 CreateManager **0xBD0360** | new(0x1C) → 0xC17570 → vtable 0x19BB4A8 → [manager+0x18]=descriptor |
| 宽限选择 **0xBD2350** | 见 §2.3 伪代码；[phase+0x90] 倒计时，[phase+0x96] 已初始化，[phase+0x98] Init 秒快照，[phase+0x9d] 入口标志 |
| 倒计时 **0xBD2870** | 每 tick [phase+0x90]--；到 0 → 0xAB8510(…,2)；0xBD35C0 第二 setter；0xBD2930 OnEndPhaseTimer 只置 [phase+0x95]=1 |
| 枚举表 0x1D95668 | 0 NotInitialized、1 WargameDeploiementPhase、2 WargameCommandPhase、3/4/5 CampDyn 三阶段 |
| 阶段查表 **0xAB3FF0**（见 TGPM 深档） | 按请求 type 比较 `[desc+0x14]`，first-match；#18571.InitPhaseType=2 默认先命中 #18572 |

> 上述除“0xAB3FF0 查表”引自 TGamePhaseManagerDescriptor 深档外，0xBD0150 / 0xAA7EC0 / 0xBD2B60 / 0xC01380 / 0xAA0240 / 0xBD0360 / 0x19BB5FC 等均由本轮用 pefile+capstone 只读复核；**未启动游戏，未改 NDF**。

## 4. 典型样本与对照

### 4.1 唯一真实样本（#18573）——完整字段

```text
#18573 TDeploiementGamePhaseDescriptor  {top=True, offset=1256480}
  ZoneManagerDescriptor = #18575 TDeploiementZoneManagerDescriptor (top; 19 fields)
      AreaDefaultEffect      = #18580 TAreaEffect {MeshMaterial=TRAN[56] Everything}
      AreaManagerProxy       = TRAN[55] WorldFloorForIAProxy
      CommandPointFeedbackDescriptor = #18591 TGfxDescriptorRuseChrono -> #18595 TRuseChronoLabelDescriptor
      ReinforcementLocationFeedbackDescriptor = #18583 TGfxDescriptorPath
      AerialCorridorLocationFeedbackDescriptor = #18584 TGfxDescriptorPath
      EnemyAerialCorridorLocationFeedbackDescriptor = #18585 TGfxDescriptorPath
      MaritimeCorridorLocationFeedbackDescriptor = #18586 TGfxDescriptorPath
      EnemyMaritimeCorridorLocationFeedbackDescriptor = #18587 TGfxDescriptorPath
      ...（3 个 text wrapper → #18601/#18602/#18603；5 个 Size；3 个 Offset）
  GamePhaseType         = 1
  GracePeriodForTimer   = 20
  StepList              = [#18576(TimeMax=60, Mult=6), #18577(120,4), #18578(180,2), #18579(-1,1)]
```

### 4.2 #18573 三个近邻的差别

| 项 | TWargameGamePhaseDescriptor #18572 | **TDeploiementGamePhaseDescriptor #18573** | TWargameStrategicGamePhaseDescriptor #18629–#18631 |
|---|---|---|---|
| 实例数 / 属性数 | 1 / 2 | **1 / 4** | 3 / 5 |
| GamePhaseType | 2 | **1** | 5 / 3 / 4 |
| ZoneManagerDescriptor | → #18574 TCommandementZoneManagerDescriptor（20 字段） | **→ #18575 TDeploiementZoneManagerDescriptor（19 字段）** | 无 |
| 额外字段 | 无 | **GracePeriodForTimer, StepList** | NextPhase, GameTimeDurationInFrames, IsTimerPaused, RealTimeDurationInSeconds |
| 计时/流程 | 无；靠 manager pending type（未追） | 宽限 4 档（launch 后 20×[6,4,2,1]） | 帧/秒/pause/NextPhase 成环 |
| 运行期 CreatePhase | 未单独反汇编（推测同类） | 0xC01380：1→TDeploiementGamePhase；2→TCommandGamePhase | 0xC01540：3/4/5→TCampDyn* |

### 4.3 #18575 vs #18574（部署 vs 指挥区管理器，共享的对象）

- **同值/同结构 15 个字段**：AreaDefaultEffect、AreaManagerProxy、5 个 *FeedbackDescriptor path、5 个 *Size、3 个 Offset；**#18574 多 1 个 AreaBlockedZoneEffect → #18581**，故 20 vs 19 字段；4 个文本 wrapper 各自私有（部署 #18591–#18594；指挥 #18582/#18588–#18590），label 共享。
- **共享的是对象不是字段**：#18580、#18583–#18587、#18595、#18601–#18603 及更深 TTextStyle/TParagraphStyle 等；改这些对象要意识到会联动三个管理器。
- **不要跨类套用**：#18574 的 `CommandPointFeedbackDescriptor` 在 +0x18；#18575 的该字段在 +0x14（因为少一个 AreaBlockedZoneEffect，字段整体前移 4 字节）；C++ class size 0x58 vs 0x5C。

## 5. 怎么用 / 改法（引用仓库工具）

1. **定位**（只读）：

```powershell
python core\ndf_explore.py class-objs TDeploiementGamePhaseDescriptor   # 只有 #18573
python core\ndf_explore.py object 18573 --depth 2
python core\ndf_explore.py class-objs TDeploiementZoneManagerDescriptor # 只有 #18575
```

`ndf_explore.py object TDeploiementGamePhaseDescriptor` 找不到（无 ClassNameForDebug）；不要 `find(name)`，用 id / class-objs。

2. **改标量（可原地，同宽 Int32）**：`core/ndf_edit.py` 的 `NdfEditor` 支持 `set_scalar(obj, name, new)`。例如把 `GracePeriodForTimer` 20→40，或对 4 个 step 改 `TimeMaxInSecond` / `GracePeriodMultiplicator`。它只支持标量类型（Int32/UInt32/Float32/Bool…），改完用 `NdfEditor(out)` 回读。先备份原始 NDF，输出写副本。
3. **改引用/列表**：`NdfEditor` 不管 ObjectReference（8 B）与 List。需要 `core/ndf_build.py` 的 `clone_object` / `rebuild`（或自写等长 OREF patch；增删元素会改变 OBJE 长度，必须重建）。#18573 自己的 `ZoneManagerDescriptor` 改指向、`StepList` 改顺序/长度都属于这一类。无现成 List helper（现有深档也如此写）。
4. **克隆与重定向（只影响部署阶段）**：

```text
clone #18575 -> g_zm                # 新 id；带原引用（含共享子对象）
clone #18580 -> g_eff               # 如要改叠层材质；改 g_eff.MeshMaterial = 已有 TRAN
set g_zm.AreaDefaultEffect -> @g_eff
set #18573.ZoneManagerDescriptor -> @g_zm
```

   这是 TDPH-05 的样本方案。记住 #18575 的子对象大多仍被 #18574/#115036 共享；`clone #18575` 不自动 clone 它们。要改文本/路径/样式时按入度表继续 clone（label #18595/#18601–#18603；wrapper #18591–#18594 是私有但 label 共享；#18607/#18610/#18611 等也共享）。
5. **克隆整个阶段描述符**：`clone #18573` 得新 id（无 EXPR 名），要让引擎用到它，必须重建 #18571 的 `GamePhaseDescriptorList`（替换/追加）并维护 GamePhaseType / InitPhaseType 的一致性；否则新的描述符只是孤立对象。经典支没有 NextPhase，切换由 manager pending type 控制（见 TGPM 深档）。
6. **修改范围建议**：先用 `GracePeriodForTimer` 20→40 做纯标量实验（TDPH-02），再用 clone #18575 替换局部叠层（TDPH-05）；不要一开始就改 GamePhaseType 或把 #18573 指到 #18574（TDPH-04/06 是边界测试）。
7. **验证**：只读回读（`NdfEditor` 重新 parse 或 `ndf.Model`）→ 字段值/引用核对 → 交 lead 的统一测试通道；本轮未启动游戏、未改 NDF。

## 6. 坑（完整清单）

1. **不是单位模块**：无 ControllerName / Selection / Modules 入口；T-34 闭包 0 命中；`data/editor/project.json` 0 命中；`deep_clone.CLONE_CLASSES` 不含本类。不要在 `/unit` 里找它或试图挂到单位 Modules。
2. **全局单例**：改 #18573 任一字段就是所有走 #18571 的经典 Wargame 战斗的全局变化（是否覆盖全部单机/联机模式未实测）。做实验先备份；要并存方案就 clone + 重建 manager 的 list。
3. **没有 Duration**（最重要）：本类 schema 只有 4 个属性。`NextPhase` / `GameTimeDurationInFrames` / `IsTimerPaused` / `RealTimeDurationInSeconds` 在 `TWargameStrategicGamePhaseDescriptor`；`MenuDescriptor` 只在 C++ 基类。严格 schema 下不要加第 5 个属性。
4. **`GracePeriodForTimer` 是秒不是百分比**：EXE 编辑标签 `PourcentPointUniteADepenserPourDegriserBouton` 错配；`StepList` 标签 `TempsGracePourTimerEnSecond` 与 0xBD2350 的 imul 证明是秒。它也不是总部署时限（另有 `DeploiementTimeMax` 选项，关系未知）。
5. **StepList 顺序有语义**：0xBD2350 按列表顺序 first-match，不排序；`TimeMaxInSecond` 是已过秒数的上界，比较是严格 >；−1 是特例且取自己的倍率；全不中 fallback ×1。把 60/120/180 当剩余时间会用反。
6. **触发条件未实证**：0xBD2350 入口要求 `[phase+0x9d]!=0`、`[phase+0x96]==0`、`[phase+0x90]<=0`；[phase+0x9d] 何时置位（推测 launch）未确认。默认 `#18571.InitPhaseType=2` 先命中 #18572（Command）；进入部署 phase 的显式 type=1 入口/切换时机未全追（TGPM open questions）。
7. **GamePhaseType 是双重开关**：查表 key + CreatePhase switch；0xC01380 接受 1/2/其它→nullptr。1→2 会与 #18572 重复、type 1 落空（first-match）；0 返回后未判空可能崩（未测）。
8. **ZoneManagerDescriptor 不是下一阶段链接**：它是区域管理器工厂入口；#18573→#18575 后，基类 ctor 0xAA0240 调 #18575 的 CreateManager 0xBD0360，得到 vtable 0x19BB4A8 的部署区 manager。
9. **#18575 ≠ #18574 布局**：#18574 多 `AreaBlockedZoneEffect`；#18575 的 CommandPoint 在 +0x14，指挥的在 +0x18；不要把 20 字段/偏移套过来，也别把 #18574 塞给 #18573.ZoneManagerDescriptor（未实测但会按错布局读）。
10. **共享陷阱**：#18575 的 48 对象闭包只有 5 个独占（#18575、#18591–#18594）；#18580、#18583–#18587、label #18595/#18601–#18603 等都被 #18574/#115036 共用（#18575∩#18574=43，∩#115036=35）。clone #18575 只换顶层指针，不自动 clone 子对象。
11. **wrapper 私有 ≠ label 私有**：#18591–#18594 各 1 入边（私有），但 #18595/#18601–#18603 各 3 入边；#18607=4、#18610=6、#18611=3 入边。只 clone wrapper 不改 label/共享样式等于没隔离外观。
12. **StepList 是 List**：NdfEditor 只做同宽标量；改 8 B ObjectReference 或 List 需自写等长 patch / `core/ndf_build.py` rebuild；`set_scalar` 对遗漏属性抛 KeyError。
13. **MenuDescriptor 是 C++ 基类字段**：NDF 未声明、#18573 为 0；0xAA0240 的菜单子对象分支走不到；不要以为本描述符控制部署 UI 菜单，也不要手工加 NDF 属性。
14. **没有可按名找到的名字**：无 ClassNameForDebug / _ShortDatabaseName / EXPR；`class-objs` 或 id #18573 / #18571 的 list 才是入口。top=True 不等于无引用。
15. **#18573 的 CreatePhase 能吃 type 2**（构造 TCommandGamePhase）容易误以为本类即指挥阶段；正常注册的 type 2 是 #18572。游玩/正常编辑不要把 #18573 当指挥入口。
16. **所有运行期结论都是静态推断**：tests 全部 not_run；未启动游戏、未改 NDF；任何改法先副本，再交统一测试通道。

## 7. 未知与 open questions

- **谁真正把游戏切入部署阶段**：默认 `#18571.InitPhaseType=2` 按 0xAB3FF0 先返回 #18572（Command）。0xAB06C0 可传显式 type，但谁/何时传 1（地图/规则/写 manager+0xC 的 pending type）本轮没追到（TDPH-03）。
- **0xBD2350 的触发/标志**：`[phase+0x9d]`、`[phase+0x95]`（OnEndPhaseTimer）、`[phase+0x96]` 由谁设置与清零；单机/联机是否同路径。0xBD2870 到 0 时调 0xAB8510(…,2) 是否即切到 type 2；0xBD35C0 第二 setter（0xC01D1B 调用）是否联机同步 — 未追。
- **DeploiementTimeMax / 脚本 InitialGamePhase / 服务器选项**：EXE 串 0x15BCB6C 的 10–60 s 部署时限选项与 20×倍率宽限谁覆盖谁；`docs/SCRIPT_DSL.md:392` 的 `WargameTacticalGameRulesDefault.InitialGamePhase` 是否相关 — 未知。
- **MenuDescriptor**：C++ 基类 +0xC 被 0xAA0240 读取，但 NDF 类未声明；是刻意裁剪还是缺失？若 C++ 注册并填值会创建什么 UI — 未知。
- **StepList evector 内部布局**：属性注册 +0x20，但 0xBD2350 读 +0x28 begin / +0x2c count；loader 如何映射未追。依赖此读法的宽限解释未实测。
- **CreatePhase 的 type 2 分支**：从 #18573 构造 TCommandGamePhase 何时用得上？若改 GamePhaseType=2 且调 list 顺序，是否与 #18572 构造出的等价？TDPH-04 未跑。
- **边界值**：空 StepList、null ZoneManagerDescriptor、GamePhaseType 0/3–5/负数、GracePeriodForTimer=0/负、倍率 0/负、INT32_MAX×倍率、TimeMaxInSecond=0/其它负数（非 −1）用 0xBD2350 的 imul/comiss 会怎样；0xAB3FF0 返回 0 后所有调用方是否判空 — 均未测。
- **时间单位**：0xBD2870 每 tick 减 1，但 1 tick 的实际秒数、HUD 刷新频率、倒计时到 0 到真正切阶段的延迟；[phase+0x90] 的“秒”是基于 Init 存 0.2 s/tick 的推断 — 未实测。
- **版本/包范围**：只统计 data/ndf/everything.ndfbin（data 下唯一 .ndfbin）；其他安装/版本/补丁是否另有本类或不同 StepList 值未扫；是否所有经典 Wargame 遭遇战/战役任务/教程都用 #18571 也未验证。
- **ZoneManager 运行期消费**：本档只证明 #18573.ZoneManagerDescriptor→#18575 在构造时被 base 0xAA0240 用来 call CreateManager 并保存在 [phase+0x10]；0xBD4050 读 [phase+0x10] 之后哪些 zone 反馈函数消费 #18575 的哪些字段、视觉如何，由部署区管理器档另查，本档未逐字段实测。

## 8. 实验规格（全部 not_run；由 lead 统一测试通道执行）

| id | 改什么 | 预期 / 判读 |
|---|---|---|
| **TDPH-01-baseline-grace-windows** | 不改 NDF；1 人类 + AI skirmish，部署阶段开始后约 e≈30/90/150/200 s 分别按 launch，记倒计时初值与实际持续 | 约 120/80/40/20 s → `GracePeriodForTimer=20` + StepList 档位 + 0xBD2350 成立；恒 120 或无倒计时 → 公式/触发有误或另有时限 |
| **TDPH-02-grace-base-20-to-40** | 只改 #18573.GracePeriodForTimer 20→40；e≈30 s 按 launch | 若 240 s 且四档为 240/160/80/40 → 字段是秒基准、imul 成立 |
| **TDPH-03-init-type-1-entry** | 只把 #18571.InitPhaseType 2→1；开普通 skirmish | 若开局直接进部署阶段（造出 TDeploiementGamePhase）→ type1 查找 + 0xC01380 type1 分支在真实入口生效；若仍先指挥/崩溃/卡住 → InitPhaseType 不是唯一入口 |
| **TDPH-04-gamephasetype-2-createphase** | #18573.GamePhaseType 1→2，同时把 #18571 列表顺序改成 [#18573,#18572]（InitPhaseType=2）；开 skirmish | 若能进指挥并正常 → #18573 的 CreatePhase type2 分支真能构造 TCommandGamePhase；若出错/异常 → 该分支非等价，不可当 command 描述符 |
| **TDPH-05-zonemanager-link-deployment** | clone #18575→g_zm；clone #18580→g_eff 改 MeshMaterial；g_zm.AreaDefaultEffect→g_eff；#18573.ZoneManagerDescriptor→g_zm | 只有部署区叠层变、指挥阶段仍是 Everything → #18573 的 ZoneManagerDescriptor 驱动部署区 manager 且克隆隔离有效；都变或不变 → 链接/克隆错 |
| **TDPH-06-zonemanager-swap-command** | #18573.ZoneManagerDescriptor 直接改指 #18574（20 字段 command 描述符），其余不动 | 能否构造/崩溃/反馈异常；重点看部署 phase 读 +0x14（在 #18574 是 AreaBlockedZoneEffect）的错位。异常即支持按部署布局解析 |
| **TDPH-07-steplist-multiplier** | #18576.GracePeriodMultiplicator 6→3（不动 TimeMax）；e≈30 s 按 launch；再 #18577 4→2 | 第一档 120→60 s、其它不变；#18577 改后 80→40 → 按序选槽并相乘 |
| **TDPH-08-empty-steplist-fallback** | 重建 #18573.StepList 为空表（count=0） | 若恒为 20 s → 0xBD2350 无命中 fallback ×1；若崩溃/无倒计时 → 空表另有处理 |
| **TDPH-09-null-zonemanager** | 副本尝试 #18573.ZoneManagerDescriptor 置空（若 writer 能表达 null OREF；否则记录跳过的原因） | 按 0xAA0240，[desc+0x10]==0 时跳过 CreateManager、[phase+0x10]=0；若能运行 → manager 可空；若稍后 0xBD4050/反馈解引用空指针崩溃 → 必需 |

（详细的 `what` 与 `result` 在 JSON `tests` 数组；每条 `status` 都是 `not_run`，未执行。）

## 9. 证据与来源

### 数据证据（只读全量）

- `data/ndf/everything.ndfbin`：126,019 对象 / 375 类 / 1,996 属性 / 385,812 条 ObjectReference 边；class_id=64 的 TDeploiementGamePhaseDescriptor 恰 1 个 #18573（offset 1256480，top=True），4 个声明属性（prop 348–351）全 1/1。
- 值：`{ZoneManagerDescriptor:#18575, GamePhaseType:1, GracePeriodForTimer:20, StepList:[#18576,#18577,#18578,#18579]}`；4 个 step 值 `(60,6),(120,4),(180,2),(-1,1)`。
- 出边 5：ZoneManagerDescriptor→#18575；StepList[0..3]→#18576–#18579；入边 1：#18571.GamePhaseDescriptorList[1]；闭包 53；反向 2；T-34 295 闭包交集 0；#18573∩#18574=43、∩#115036=35。
- #18575：19 属性（prop 372–390），10 OR + 1 TRAN + 8 Float32，全部 1/1；无 AreaBlockedZoneEffect；闭包 48。
- schema：`data/reports/schema_reference.json:5396–5452`（objects=1，四个 prop fill=1.0）；`data/schema/unit_schema/class_schema_all.json:3234`；`docs/UNIT_SCHEMA.md:516`（1 实例 4 属性）、:438、:515、:518。
- 编辑器/可达：`data/editor/project.json` 0 命中；`core/deep_clone.CLONE_CLASSES` 无本类；data 下仅 1 个 .ndfbin。

### EXE 静态证据（只读；未实测）

`data/orig/WarGame3.exe.orig`（30,103,040 B，imagebase 0x400000）。本轮用 pefile+capstone 重新核对：类工厂 0xBD0150（push 0x30 / 名串 0x19BB56C）、基类字段注册 0xAA7EC0（+0xC/+0x10/+0x14）、本类字段注册 0xBD2B60（+0x18/+0x20）、CreatePhase 0xC01380（1→0xC0/0xBCF710；2→0x18/0xBC18B0）、基类 ctor 0xAA0240（读 desc+0x10 → call [vtable+0x28]）、#18575 vtable 0x19BB5FC 槽10 0xBD0360、0xBD2350 宽限选择、0xBD2870 倒计时、0x19BB478 vtable、0x1D95668 枚举表。RTTI 名见 `archive/shelved/reverse_engineering/re_rtti.txt:8101–8108`。前一节表格给出地址与用途。

### 社区 / 旧档

- **Wargame: AirLand Battle 官方手册**（同引擎前作）：『When a player presses the “launch battle” button, a 2-minute timer starts. At the end of these 2 minutes, or if each player has pressed “launch battle”, the deployment phase ends.』→ 2 分钟 = 120 s = 20 × 6，正好对应 e<60 档（经 TGracePeriod 深档转引；<http://cdn.focus-home.com/Manual/WALB/WALB_Manual_English.pdf>）。
- **Cheatbook — Wargame: Red Dragon Hints & Tips**（社区，2026-12-22 web_search 重查）：『Deployment ends once all players launch or when the two-minute countdown triggered by a launch expires.』→ <https://www.cheatbook.de/files/wargamereddragon.htm>。与静态公式的时间量级吻合，但无字段级说明。
- **查过无果**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md` 与 `archive/research/rd_mod-src/development/docs` 对 `DeploiementGamePhaseDescriptor` / `DeploiementGamePhase` / `GracePeriodForTimer` / `StepList` / `GamePhaseType` **0 命中**；`web_search` 查 `TDeploiementGamePhaseDescriptor` / `GracePeriodForTimer` 无直接字段级社区资料；旧 `docs/modules/00-overview.md`、`05-identity-logic.md` 0 命中。

### 来源（本档检索清单）

- [`docs/modules/DEEP_PLAN.md`](../DEEP_PLAN.md) §2（深度档案字段与验收标准）
- [`data/reports/schema_reference.json`](../../../data/reports/schema_reference.json) → TDeploiementGamePhaseDescriptor（5396–5452）
- `data/ndf/everything.ndfbin` 只读全量（`core/ndf.py` + `core/ndf_explore.py`；%TEMP% 自写统计脚本）
- [`docs/UNIT_SCHEMA.md`](../../UNIT_SCHEMA.md):438,450,469,515–518
- [`docs/modules/deep/TGamePhaseManagerDescriptor.md`](TGamePhaseManagerDescriptor.md):27–45,51–57,61–75,158–164（+ 同 `.json`）：#18571 入口/列表/InitPhaseType/0xAB3FF0/EXPR
- [`docs/modules/deep/TGracePeriodStepForDeploiementTimer.md`](TGracePeriodStepForDeploiementTimer.md):61–70,81–107,126–150（+ 同 `.json`）：0xC01380、0xBD2350、0xBD2870、四档 120/80/40/20
- [`docs/modules/deep/TCommandementZoneManagerDescriptor.md`](TCommandementZoneManagerDescriptor.md):63–76,83–93,164–175,303–314（+ 同 `.json`）：#18574/#18575 对比、共享、0xBC8660 按 phase 类型读 +0x14/+0x18
- [`docs/modules/deep/TWargameStrategicGamePhaseDescriptor.md`](TWargameStrategicGamePhaseDescriptor.md)（+ 同 `.json`）：Duration 系字段属于战略类
- [`docs/modules/deep/TEugBInteger.md`](TEugBInteger.md):63,110–114,146–152（GamePhaseType=1 ↔ DeploiementPhase）
- [`docs/NDF_DATA_GRAMMAR.md`](../../NDF_DATA_GRAMMAR.md):54–80（严格 schema、稀疏实例、ObjectReference、List）
- [`archive/shelved/reverse_engineering/re_rtti.txt`](../../../archive/shelved/reverse_engineering/re_rtti.txt):8101–8108
- `data/orig/WarGame3.exe.orig` 只读静态（30,103,040 B）
- Wargame: AirLand Battle 官方手册（转引）<http://cdn.focus-home.com/Manual/WALB/WALB_Manual_English.pdf>
- Cheatbook: Wargame: Red Dragon Hints & Tips（社区）<https://www.cheatbook.de/files/wargamereddragon.htm>

---

*作者：subagent `deep-deploiementphase` · 2026-12-22 · 状态 needs_test · 置信度 推测（数据确定、运行期静态推断）。与搭档类 `TDeploiementZoneManagerDescriptor`（#18575）的深档互为上下游；本档只负责 #18573 自身及「→#18575」的入口关系。*
