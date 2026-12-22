# TDeploiementZoneManagerDescriptor · 部署区（DeploiementPhase）管理器描述符

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-deploiementzone` · 状态 **needs_test** · 置信度 **推测**
> 机器可读版：[`data/modules/deep/TDeploiementZoneManagerDescriptor.json`](../../../data/modules/deep/TDeploiementZoneManagerDescriptor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / SHA-256 `6B829A65…9DC2C8` / 126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（只读）。**未启动游戏、未改 NDF。**

## 0. 一句话

**TDeploiementZoneManagerDescriptor 是 Wargame 部署阶段（GamePhaseType=1，WargameDeploiementPhase）唯一的区域管理器描述符 #18575**：19 个字段把部署区的默认叠层材质、CommandPoint 3D 计时标签、陆/空/海增援入口与敌方走廊的路径箭头、3 个增援文本标签及其尺寸/偏移全部接起来。它只比指挥阶段的 #18574 少一个 command 专属的 `AreaBlockedZoneEffect`，4 个文本槽换成了自己的私有 wrapper；由 `TDeploiementGamePhaseDescriptor #18573.ZoneManagerDescriptor` 引用，全库仅 1 实例；所有单位（含 T-34）不可达。

| 问题 | 结论 |
|---|---|
| 它是什么 | 部署阶段的 `ZoneManagerDescriptor`；`TGamePhaseManagerDescriptor #18571 → #18573（type 1, Deployment）→ #18575` |
| 实例 / 属性 | **1** / **19**（class idx **66**，prop id 372–390，全部 1/1 填充）；对象 offset 1,256,948，top=True |
| 谁引用它 | **1 条入边**：#18573.ZoneManagerDescriptor；反向闭包 3（#18575,#18573,#18571）。没有 EXPR 名、没有短名 / debug 名 |
| 它引用谁 | **10 条 ObjectReference → 8 个目标**（1×TAreaEffect、4×TGfxDescriptorRuseChrono、5×TGfxDescriptorPath）+ 1 条 TRAN + 8 个 Float32 |
| 闭包 | 48 对象；与 #18574 交集 43、与 #115036 交集 35、与 #18571（61）为子集关系；与 T-34 交集 0 |
| 与指挥兄弟的差别 | **没有** `AreaBlockedZoneEffect`（#18574 独有→#18581）；自己的 4 个文本 wrapper（#18591–#18594）；其余 15 个字段同值，且 CommandPoint 及其后字段偏移比指挥类小 4 |
| 共享 | #18580=3 入边、#18583=3、#18584–#18587 各 2；4 个 wrapper 各 1（私有）但 4 个 label 各 3 入边 |
| 最大坑 | 照抄指挥版 offset（差 4）；把共享对象当私有；把 `ReinforcementLocationFeedbackDescriptor`（路径）与 `ReinforcementTextLandFeedbackDescriptor`（文本）混；以为 5 个 Size / 2 个 Enemy* 已证实有消费者；把 CommandPoint 标签当数值字段 |

## 1. 全量数据画像

### 1.1 类声明

- `TDeploiementZoneManagerDescriptor`：class index **66**，**1** 个实例 **#18575**，**19** 个声明属性（prop id **372–390**，全部 used=1/total=1/fill=1.0）。
- `data/reports/schema_reference.json:5718–5969`：objects 1、19 个 prop，全部 fill 1.0；`data/schema/unit_schema/class_schema_all.json:3264`：objects 1 / property_count 19；`docs/UNIT_SCHEMA.md:518`：1 实例 / 19 属性。
- 唯一对象 **无** `ClassNameForDebug`、**无** `_ShortDatabaseName`、**无** EXPR 名、**无** 第 20 个属性（严格 schema；整个 375 类的属性表里这 19 个 prop_id 只属于这一个类）。
- top=True（在 TOPO 列表内），但被 #18573 引用——**top 不代表未用**。
- 19 = **17 个自有字段（+0x14..+0x54）+ 2 个基类 TZoneManagerDescriptor 字段（+0x0C AreaDefaultEffect、+0x10 AreaManagerProxy）**。NDF 375 类里没有 `TZoneManagerDescriptor` 类，基类字段被展平。
- 无 EXE-only 字段：EXE 注册 19 个，NDF 19 个，一一对应（详见 §4）。

### 1.2 19 个声明属性（按声明顺序）

| # | 属性（prop id） | 类型 | EXE offset | #18575 的值 / 目标 | 一句话 |
|---:|---|---|---:|---|---|
| 1 | `AreaDefaultEffect` (372) | ObjectReference | 0x0C（基类） | → TAreaEffect **#18580** (Everything) | 部署区默认叠层（共享 3） |
| 2 | `AreaManagerProxy` (373) | TransTableReference | 0x10（基类） | TRAN[55] **WorldFloorForIAProxy** | 代理名字 token；语义未证 |
| 3 | `CommandPointFeedbackDescriptor` (374) | ObjectReference | 0x14 | → TGfxDescriptorRuseChrono **#18591** → #18595 | CommandPoint 3D 计时标签 |
| 4 | `ReinforcementLocationFeedbackDescriptor` (375) | ObjectReference | 0x18 | → TGfxDescriptorPath **#18583** GfxReinforcementLocation | 陆上增援入口路径箭头 |
| 5 | `ReinforcementLocationFeedbackSize` (376) | Float32 | 0x1C | **25000.0** | 陆上尺寸参量（消费者未定位） |
| 6 | `AerialCorridorLocationFeedbackDescriptor` (377) | ObjectReference | 0x20 | → TGfxDescriptorPath **#18584** GfxAerialCorridorLocation | 空中走廊路径箭头 |
| 7 | `AerialCorridorLocationFeedbackSize` (378) | Float32 | 0x24 | **25000.0** | 空中尺寸参量（消费者未定位） |
| 8 | `EnemyAerialCorridorLocationFeedbackDescriptor` (379) | ObjectReference | 0x28 | → TGfxDescriptorPath **#18585** EnemyGfxAerialCorridorLocation | 敌方空中走廊路径 |
| 9 | `EnemyAerialCorridorLocationFeedbackSize` (380) | Float32 | 0x2C | **25000.0** | 敌方空中尺寸参量（未定位） |
| 10 | `MaritimeCorridorLocationFeedbackDescriptor` (381) | ObjectReference | 0x30 | → TGfxDescriptorPath **#18586** GfxMaritimeCorridorLocation | 海上走廊路径箭头 |
| 11 | `MaritimeCorridorLocationFeedbackSize` (382) | Float32 | 0x34 | **35000.0** | 海上尺寸参量（未定位） |
| 12 | `EnemyMaritimeCorridorLocationFeedbackDescriptor` (383) | ObjectReference | 0x38 | → TGfxDescriptorPath **#18587** EnemyGfxMaritimeCorridorLocation | 敌方海上走廊路径 |
| 13 | `EnemyMaritimeCorridorLocationFeedbackSize` (384) | Float32 | 0x3C | **35000.0** | 敌方海上尺寸参量（未定位） |
| 14 | `ReinforcementTextLandFeedbackDescriptor` (385) | ObjectReference | 0x40 | → TGfxDescriptorRuseChrono **#18592** → #18601 | 陆上增援文本标签 |
| 15 | `ReinforcementTextSeaFeedbackDescriptor` (386) | ObjectReference | 0x44 | → TGfxDescriptorRuseChrono **#18593** → #18602 | 海上增援文本标签 |
| 16 | `ReinforcementTextAirFeedbackDescriptor` (387) | ObjectReference | 0x48 | → TGfxDescriptorRuseChrono **#18594** → #18603 | 空中增援文本标签 |
| 17 | `ReinforcementTextLandOffset` (388) | Float32 | 0x4C | **5000.0** | 陆上文本偏移（0xBD1950 读取） |
| 18 | `ReinforcementTextSeaOffset` (389) | Float32 | 0x50 | **5000.0** | 海上文本偏移（0xBD1950 读取） |
| 19 | `ReinforcementTextAirOffset` (390) | Float32 | 0x54 | **5000.0** | 空中文本偏移（0xBD1950 读取） |

- 合计：**10 ObjectReference + 1 TRAN + 8 Float32 = 19**；所有值非空；对象结构正好占满 0x58 字节（后面有 EXE 证据）。
- Float32 共 8 个：3×25000（ReinforcementLocation / Aerial / EnemyAerial Size）、2×35000（Maritime / EnemyMaritime Size）、3×5000（三个 Offset）。
- 目标类 idx：#18580=11（TAreaEffect）、#18591–#18594=68（TGfxDescriptorRuseChrono）、#18583–#18587=46（TGfxDescriptorPath）。

### 1.3 入口与兄弟

```text
TGamePhaseManagerDescriptor #18571  （EXPR $/GFX/Everything/gamePhaseManagerDescriptor；0 入边）
  GamePhaseDescriptorList = [ #18572, #18573 ]
    #18572 TWargameGamePhaseDescriptor  GamePhaseType=2  (WargameCommandPhase)
        └ ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574
    #18573 TDeploiementGamePhaseDescriptor  GamePhaseType=1 (WargameDeploiementPhase)
        └ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575  ← 本类（唯一实例）
             GracePeriodForTimer=20；StepList=[#18576–#18579]

TWorldInterface #115030（EXPR $/GFX/Everything/WorldInterface）
  └ ScriptZoneManagerDescriptor → TScriptZoneManagerDescriptor #115036
```

- **#18574 与 #18575 的 schema 差别只有 `AreaBlockedZoneEffect`**；它们有 **15 个同值字段**。4 个文本 wrapper 分别是 `#18582/#18588/#18589/#18590`（指挥）与 `#18591/#18592/#18593/#18594`（部署），目标 label 都是 `#18595/#18601/#18602/#18603`。
- 字段偏移差 4：#18574 的 `AreaBlockedZoneEffect` 在 +0x14，所以它的 CommandPoint 是 +0x18 而后面的字段依次 +0x1C、+0x24、…、+0x58；本类没有这个字段，CommandPoint 是 +0x14、ReinforcementLocation 是 +0x18、…、AirOffset 是 +0x54。不要照抄指挥版的 offset 表。
- 共享对象是 #18580、#18583–#18587、label #18595/#18601–#18603 和它们的 UI 子树；共享数：`#18575∩#18574=43`、`#18575∩#115036=35`、`#18575∩#18571=48`。
- 没有 NDF 边连接本类到 TWorldInterface；后者只是共享了下游（35 个对象）。

## 2. 字段分组讲清

### 2.1 区域叠层：`AreaDefaultEffect`（+0x0C，基类）

- **AreaDefaultEffect → TAreaEffect #18580** `{MeshMaterial: TRAN[56] Everything}`。这是 `TZoneManagerDescriptor` 基类字段（EXE +0x0C，helper 0xBAF080），被三个区域管理器共享（3 条入边：#18574、#18575、#115036）。TAreaEffect 只有这一个字段：一个 TRAN 材质名，没有半径/伤害/时长；**它是区域覆盖材质，不是 AoE**。
- **本类没有 `AreaBlockedZoneEffect`**（指挥类独有，→#18581 FX_Fumigene）。部署管理器的 schema 和 C++ 字段注册里都没有它；不要给 #18575 加。
- 运行期证据（只读反汇编）：`TDeploiementZoneManager` 的 vtable 槽 13 清理函数 **0xBC8F10** 读 `[manager+0x18]`（本描述符）→ `[desc+0x0C]`，call `0x960580(this=[manager+8], key, effect)`；另一函数 **0xBD2A00**（疑似清理/释放）也读 `[manager+0x18]` → `[desc+0x0C]` 并 `push 1; call 0x956F60`。→ AreaDefaultEffect 至少在部署 manager 的这些清理相关路径里被读；它何时作为「默认叠层」显示未实机（§9）。
- **含义推断**：部署阶段用 Everything 材质覆盖部署区地面；名字与共享关系都支持，但“部署区边界/选区高亮/哪种颜色”等视觉表现未测（T-DZONEMGR-03）。

### 2.2 `CommandPointFeedbackDescriptor`（+0x14）

- #18591 `TGfxDescriptorRuseChrono{RuseChronoLabelDescriptor→#18595}`。它是**命令点反馈 3D 计时标签的句柄**——不是数值字段：整条链没有数字、文案、本地化 key 或 duration。
- 运行期（只读反汇编，直接证据）：共享的 `TCommandementZone` vtable 方法 **0xBC8660** 先 `call 0xAB3EB0`。`0xAB3EB0` 实际返回的是**当前 phase 的 zone manager**（`[0x202cfa8]+0x38` 的 TGamePhaseManager → `[manager+8]`=current phase → `[phase+0x10]`=zone manager；IGamePhase 基类 ctor 0xAA0240 用 `[descriptor+0x10]`（ZoneManagerDescriptor）的 `vtable+0x28`=CreateManager 建出 manager 并存入 `[phase+0x10]`）。0xBC8660 随后读 `[manager+4]` 的类型：**1（部署）→ `[manager+0x18]` 的 descriptor+0x14**；**2（指挥）→ descriptor+0x18**；非空后 `call 0x629440` 构造 feedback。→ 本类的 `+0x14` 正是部署阶段的 CommandPoint 槽；上一档说“0xAB3EB0 取当前 phase”应精确为“取当前 zone manager”。
- 下游：#18595 有 12 字段；`TextStyleName→#18606`（35000 黄，1 入边）、`TextStyleTimer→#18607`（40000，alpha 0/8/8，4 入边共享）、`TFSName→#18608`（全库唯一 TTextFormatScript，含 command 图标与 5 个 DLC2 阵营符号）、`LabelReferentiel→#18604`、`ParagraphStyle→#18605` 等。**改 #18595 或其下游会同时改三个阶段管理器的 CommandPoint 槽**（#18582/#18591/#115041 三个 wrapper 都指向 #18595）。
- 只改部署这一槽：clone #18595 及要改的下游 → g_cp；clone 私有 wrapper #18591 → g_w 并 `RuseChronoLabelDescriptor=@g_cp`；clone #18575 → g_zm 并 `CommandPointFeedbackDescriptor=@g_w`，再改 #18573.ZoneManagerDescriptor。只换 wrapper 指针而不改 label/样式 = 样式仍共享。

### 2.3 陆 / 空 / 海 的 Path 与 Text 成组（0xBD1950 的直接证据）

`TDeploiementZoneManager` 的 vtable 槽 12 函数 **0xBD1950** 迭代 zone 对象、`call [vt+0x3C]` 取类型，然后：

| zone 类型 | 路径字段（descriptor offset） | 文本字段 | Offset 字段 | helper |
|---:|---|---|---|---|
| **6** | `ReinforcementLocationFeedbackDescriptor` (+0x18) → #18583 | `ReinforcementTextLandFeedbackDescriptor` (+0x40) → #18592→#18601 | `ReinforcementTextLandOffset` (+0x4C) | `0xBC4F20` → `0xBC4A80` |
| **7** | `AerialCorridorLocationFeedbackDescriptor` (+0x20) → #18584 | `ReinforcementTextAirFeedbackDescriptor` (+0x48) → #18594→#18603 | `ReinforcementTextAirOffset` (+0x54) | `0xBC4290` → `0xBC3DC0` |
| **8** | `MaritimeCorridorLocationFeedbackDescriptor` (+0x30) → #18586 | `ReinforcementTextSeaFeedbackDescriptor` (+0x44) → #18593→#18602 | `ReinforcementTextSeaOffset` (+0x50) | `0xBC4A40` → `0xBC4560` |

→ 直接静态证据：**Land ↔ ReinforcementLocation、Air ↔ AerialCorridor、Sea ↔ MaritimeCorridor**；三个 Offset 的归属也是这么定出来的。**注意类型 7 是 Air、8 是 Sea**（与字段声明顺序 Sea→Air 不同）。0xBD1950 还处理 type 9（读 zone+0x28/+0x2C 等）与 type 10（读 zone+0x18 的 float → 0x531F80 → 写 +0xE0/+0xE4）；这两个分支不读本描述符，语义未知。

5 个 Path 的典型值（全部是 `TGfxDescriptorPath`，16 字段，原厂都有 `_ShortDatabaseName`）：

| 路径对象 | `_ShortDatabaseName` | VVD | Color | Width / ArrowLength / ArrowWidth | EndMode | Material | 入边 |
|---|---|---|---:|---|---:|---|---:|
| **#18583** | GfxReinforcementLocation | #18596 | (0,255,0,1) | 1500 / 2500 / 2500 | 2 | TRAN[49] Zoom34_Infanterie_Low | **3**（#18574/#18575/#115036） |
| **#18584** | GfxAerialCorridorLocation | #18597 | (0,255,0,64) | 1000 / 1000 / 500 | 1 | TRAN[49] | 2（#18574/#18575） |
| **#18585** | EnemyGfxAerialCorridorLocation | #18598 | (0,255,0,64) | 2400 / 2400 / 2400 | 1 | TRAN[49] | 2 |
| **#18586** | GfxMaritimeCorridorLocation | #18599 | (0,255,0,64) | 1500 / 2500 / 2500 | 2 | TRAN[60] Material_AreaFill_zonebloquee | 2 |
| **#18587** | EnemyGfxMaritimeCorridorLocation | #18600 | (0,255,0,64) | 1500 / 2500 / 2500 | 2 | TRAN[60] Material_AreaFill_zonebloquee | 2 |

- #18586 与 #18587 **逐字段同值**，只有 `_ShortDatabaseName`/VVD 不同；#18583 是共享最广的（3 入边）。全部使用共享 Texture #18550、Handler #18548、SizeMultiplierHelper #18551；改路径/贴图/VVD 都要 clone。
- 5 个 Path 都在闭包里，各带一个 `TViewVariantDescriptor`（#18596–#18600，层名 `Calque_Fleche_GD`）；本类自身没有 VVD 字段。

### 2.4 文本标签（3 个 wrapper + 3 个共享 label）

| 槽 | wrapper（私有，入度 1） | label（入度 3） | 文本样式 | 备注 |
|---|---|---|---|---:|
| Land | #18592 | **#18601** | TextStyleName #18611 (16000)；Timer #18607 (40000) | 与 #18602/#18603 逐字段同值 |
| Sea | #18593 | **#18602** | 同上 | 同上 |
| Air | #18594 | **#18603** | 同上 | 同上 |

- 三个 label 都是 11 字段，**无 TFSName**，#18601/#18602/#18603 完全同值；静态上只能靠父字段名与 0xBD1950 的类型分支区分陆/海/空。
- 它们的 `LabelReferentiel→#18609`、`ParagraphStyleName/Timer→#18610`、`TextStyleName→#18611`、`TextStyleTimer→#18607`（4 入边共享）、`VisibilityRange=TRAN[58] CommandZoneManagerProxy`、`FadeDuration=0.5`、`OpacityControlByFloat=TRAN[59]`、`UI3DLayer=TRAN[61] Zoom12bis`、typeface TRAN[62]/TRAN[63] 等。
- **改文本内容不在本类**：链上无字符串/本地化字段；label 只是样式+变换，文字和数字由引擎运行态生成（推测）。

### 2.5 五个 *Size 与三个 *Offset

- `ReinforcementLocationFeedbackSize`=25000、`AerialCorridorLocationFeedbackSize`=25000、`EnemyAerial…Size`=25000；`Maritime…Size`=35000、`EnemyMaritime…Size`=35000。**单位未知**（世界单位/像素/缩放均未证）；海上的值比陆/空大 1.4 倍。
- **Size 消费者未定位**：本轮追踪的 0xBD1950（type 6/7/8 三组）只经 0xBC4F20/0xBC4290/0xBC4A40 读路径、文本、Offset（三组偏移分别是 +0x18/+0x40/+0x4C、+0x20/+0x48/+0x54、+0x30/+0x44/+0x50）；5 个 Size（+0x1C/+0x24/+0x2C/+0x34/+0x3C）与 2 个 Enemy* path（+0x28/+0x38）在这些函数里没有被读取。可能由未定位的显示/渲染代码消费，或当前版本闲置——**不要认为“有值就一定会显示”**。
- 三个 `*Offset` 都被 0xBD1950 读取（+0x4C/+0x50/+0x54 经包装传给 0xBC4A80/0xBC3DC0/0xBC4560），值都是 5000.0；单位/轴/锚点未证。它们属于各自 manager 的 Floats，**不是共享对象**。

### 2.6 `AreaManagerProxy`（+0x10，TRAN）

- `TransTableReference`，值为 **TRAN[55] WorldFloorForIAProxy**；全库只有 #18574 与 #18575 用它。它是“区域管理器代理”的名字 token，不是 ObjectReference；不能写 `@id`，也不能写材质文件路径。
- 几个同名字段的其它值：#115036 = TRAN[277] `SFX_Tir_CanonAP_5_Instant_01`（一个音效 token！），#115089 = TRAN[292] `Zoom234`。这列像通用 TRAN 名字池。
- EXE 全文件搜不到 `WorldFloorForIAProxy`（0 命中），也没定位到读取点；语义、解析路径、与 `TAreaManager`/`TAreaManagerProxy` Lua 绑定的关系都未证（§9）。

## 3. 引用关系 / 可达性

### 3.1 出边（10 条 ObjectReference）

| 字段 | 目标 | 目标类 | 目标入度 | 共享给谁 |
|---|---|---|---:|---|
| AreaDefaultEffect | #18580 | TAreaEffect | 3 | #18574 / #18575 / #115036 |
| CommandPointFeedbackDescriptor | #18591 | TGfxDescriptorRuseChrono | 1 | 仅 #18575（但目标 label #18595 共享 3） |
| ReinforcementLocationFeedbackDescriptor | #18583 | TGfxDescriptorPath | 3 | #18574 / #18575 / #115036 |
| AerialCorridorLocationFeedbackDescriptor | #18584 | TGfxDescriptorPath | 2 | #18574 / #18575 |
| EnemyAerialCorridorLocationFeedbackDescriptor | #18585 | TGfxDescriptorPath | 2 | #18574 / #18575 |
| MaritimeCorridorLocationFeedbackDescriptor | #18586 | TGfxDescriptorPath | 2 | #18574 / #18575 |
| EnemyMaritimeCorridorLocationFeedbackDescriptor | #18587 | TGfxDescriptorPath | 2 | #18574 / #18575 |
| ReinforcementTextLandFeedbackDescriptor | #18592 | TGfxDescriptorRuseChrono | 1 | 仅 #18575（label #18601 共享 3） |
| ReinforcementTextSeaFeedbackDescriptor | #18593 | TGfxDescriptorRuseChrono | 1 | 仅 #18575（label #18602 共享 3） |
| ReinforcementTextAirFeedbackDescriptor | #18594 | TGfxDescriptorRuseChrono | 1 | 仅 #18575（label #18603 共享 3） |

### 3.2 入边与可达性

- **入边只有 1 条**：`TDeploiementGamePhaseDescriptor #18573.ZoneManagerDescriptor → #18575`。反向闭包 = {#18575, #18573, #18571}（3 个）。
- **前向闭包 48**（含自身）；与 #18574 的 49 对象闭包交 43，与 #115036 的 40 对象闭包交 35，与 #18571 的 61 对象闭包是子集（48），与 T-34 #19914 的 295 对象闭包交 **0**。
- 闭包类直方图：TDeploiementZoneManagerDescriptor 1、TAreaEffect 1、TGfxDescriptorRuseChrono 4、TRuseChronoLabelDescriptor 4、TGfxDescriptorPath 5、TViewVariantDescriptor 5、TTextStyle 5、TTFSCommand_UISymbol 5、TUIResourceTexture 5、TLabelTransformationComposition 2、TParagraphStyle 2、TTFSCommand_StyleChange 2、TTextFormatScript 1、TLabelTransformVerticalQuantizedOrientation 1、TLabelTransformPostTranslateForArea 1、TGFxInstanceDirectRenderHandler 1、TResourceTexture 1、TPathAndArrowSizeMultiplierHelper 1、THelperVisibility 1。
- `data/editor/project.json` 0 命中（无 18575、无类名）；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类；**不在 /unit**，没有名字/EXPR 可搜。可查：`python core\ndf_explore.py class-objs TDeploiementZoneManagerDescriptor` → 只 #18575。

## 4. EXE / RTTI 证据（只读反汇编）

- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt:8102` `TDeploiementZoneManagerDescriptor`（TypeDescriptor @VA 0x1ED8164，COL 0x1BB8CC4，vtable 0x19BB5FC）；`:8106` TDeploiementZoneManager（0x19BB4A8）；`:8104` TDeploiementGamePhaseDescriptor（0x19BB478）；`:8101` TDeploiementGamePhase（0x19BB3A0）；`:7985` TZoneManagerDescriptor（0x19B9B28）；`:8061/8063–8065` 指挥支。
- **C++ 继承链**（用 RTTI `_RTTIClassHierarchyDescriptor` 解）：`TDeploiementZoneManagerDescriptor → TZoneManagerDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`；运行期 `TDeploiementZoneManager → TWargameZoneManager → IZoneManager`；`TDeploiementGamePhase → IGamePhase` + 信号监听基类（次 vtable @+0x14/+0x18）。
- **类工厂 @0xBD0200–0xBD02A3**：`push 0`（flags）/ `push 0x58`（实例大小）/ `push 0x19BB628`（`TDeploiementZoneManagerDescriptor`）/ `push 0xBD2560`（ctor）/ `push [0x204B814]`（基类元数据 = TZoneManagerDescriptor，其工厂 0xBB41F0 写入）/ `call 0x54F140` → 存 `[0x204BCC0]`。**描述符对象大小 0x58**，继承关系与类名一致。
- **字段注册 @0xBD2BE0–0xBD2D91**（读 `[0x204BCC0]`）：注册 17 个自有字段，偏移 **0x14 到 0x54**（就是 §1.2 的 offset 表）；基类注册 @0xBB97F0–0xBB982A 注册 **0x0C AreaDefaultEffect / 0x10 AreaManagerProxy**。两者合计 19 字段，正好填满 0x58。类名串 0x19BB628 → xref 0xBD0263；字段注册 xref 0xBD2BEB–0xBD2D8B。
- **构造函数 @0xBD2560**：call 基类 ctor 0xBB04F0（先写 vtable 0x19B9B28、0xC/0x10=0），再写本类 vtable 0x19BB5FC，并把 +0x14..+0x54 全清零。→ NDF 未填时全空。
- **CreateManager（vtable 0x19BB5FC 的 +0x28 槽 = 0xBD0360）**：operator new(0x1C) → `push 1` / `push 描述符` / call 0xC17570（TWargameZoneManager ctor；先 call 0xBAFDB0，IZoneManager ctor 写 `[this+4]=1`，再分配 0x70 字节对象存 +8）→ 写 vtable 0x19BB4A8 → `[esi+0x18]=descriptor` → 返回。运行期 manager 只有 0x1C 字节；描述符指针在 **+0x18**（派生）与 **+4**（IZoneManager 的类型槽=1）。对比指挥版 CreateManager push 2、manager+4=2。
- **阶段创建链**：`TDeploiementGamePhaseDescriptor #18573` 的 CreatePhase（其 vtable 0x19BB478 槽 10 = **0xC01380**）按 `[desc+0x14]` GamePhaseType 分支：1 → new 0xC0 并 call **0xBCF710**（TDeploiementGamePhase ctor）；2 → new 0x18 并 call 0xBC18B0（TCommandementGamePhase ctor）。TDeploiementGamePhase ctor 0xBCF710 调基类 **0xAA0240**（push descriptor / push 1）：基类把 phase type=1 存 `[phase+4]`、descriptor #18573 存 `[phase+8]`、按 `[descriptor+0x10]`（ZoneManagerDescriptor）的 vtable+0x28 建 manager 存 `[phase+0x10]`。另复核 TGamePhaseDescriptor 基类字段注册 @0xAA7EC0：0x0C MenuDescriptor、**0x10 ZoneManagerDescriptor**、0x14 GamePhaseType → 上述链条成立。
- **核心消费 0xBD1950（vtable 槽 12, 0-based）**：按 zone 类型 6/7/8 读取 §2.3 三组字段（[desc+0x18/+0x40/+0x4C]、[+0x20/+0x48/+0x54]、[+0x30/+0x44/+0x50]）并分别 call 0xBC4F20 / 0xBC4290 / 0xBC4A40（→0xBC4A80 / 0xBC3DC0 / 0xBC4560）。未读 5 个 Size 与 2 个 Enemy*；type 9/10 分支不读本描述符。
- **CommandPoint 消费 0xBC8660**：0xAB3EB0 返回 `[phase+0x10]`=zone manager（从 `[0x202cfa8]+0x38` 的 TGamePhaseManager → `[manager+8]`=current phase → `[phase+0x10]`）。`[manager+4]==1` → `[manager+0x18]`→`desc+0x14`；`==2` → `desc+0x18`；非空后 call 0x629440。直接证明 +0x14 是部署 CommandPoint 槽。
- **AreaDefaultEffect 消费**：0xBC8F10（manager vtable 槽 13）读 `[manager+0x18]`→`[desc+0x0C]`，call 0x960580(this=[manager+8], key, effect)；0xBD2A00 读同一字段并 `push 1; call 0x956F60`。
- **未定位**：`WorldFloorForIAProxy` 在 EXE 中 0 命中；5 个 Size、2 个 Enemy* path 在已定位消费者里没有被读取；type 9/10 的 zone 类型语义未追。

> 证据边界：数据/引用/闭包/EXE 偏移是确定的；显示语义来自偏移读取关系 + 字段名 + 共用结构；**没有实机验证**。不要把它当已实测。

## 5. 典型样本链

```text
TGamePhaseManagerDescriptor #18571 (EXPR gamePhaseManagerDescriptor)
  └ GamePhaseDescriptorList[1] → TDeploiementGamePhaseDescriptor #18573  (GamePhaseType=1, WargameDeploiementPhase)
       ├ GracePeriodForTimer=20 ; StepList → #18576–#18579 (TGracePeriodStepForDeploiementTimer)
       └ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575 (top, 19 fields)
            ├ AreaDefaultEffect → TAreaEffect #18580 {MeshMaterial: Everything (TRAN[56])}
            ├ AreaManagerProxy = TRAN[55] WorldFloorForIAProxy
            ├ CommandPointFeedbackDescriptor → TGfxDescriptorRuseChrono #18591
            │     └ RuseChronoLabelDescriptor → TRuseChronoLabelDescriptor #18595
            │           （TextStyleName #18606；TextStyleTimer #18607；TFSName #18608；LabelReferentiel #18604；…）
            ├ ReinforcementLocationFeedbackDescriptor → TGfxDescriptorPath #18583 (GfxReinforcementLocation)
            │     + ReinforcementTextLandFeedbackDescriptor → #18592 → #18601
            │     + ReinforcementTextLandOffset = 5000
            ├ AerialCorridorLocationFeedbackDescriptor → #18584 (GfxAerialCorridorLocation)
            │     + ReinforcementTextAirFeedbackDescriptor → #18594 → #18603
            │     + ReinforcementTextAirOffset = 5000
            ├ MaritimeCorridorLocationFeedbackDescriptor → #18586 (GfxMaritimeCorridorLocation)
            │     + ReinforcementTextSeaFeedbackDescriptor → #18593 → #18602
            │     + ReinforcementTextSeaOffset = 5000
            ├ EnemyAerial… → #18585 ; EnemyMaritime… → #18587 ; 5× *Size (25000/35000)
            └ （没有 AreaBlockedZoneEffect；指挥 #18574 才有 #18581）
```

三个 label 同值（#18601/#18602/#18603，11 字段，无 TFSName），路径组是唯一的区分线索。

## 6. 怎么用 / 怎么改

### 6.1 查看

```powershell
python core\ndf_explore.py class-objs TDeploiementZoneManagerDescriptor   # 只有 #18575
python core\ndf_explore.py object 18575 --depth 1                          # 19 个字段全部值
python core\ndf_explore.py object 18571 --depth 2                          # 阶段管理器 → #18572/#18573 → #18574/#18575
```

- 这是全局对象，不属于单位；编辑器 `/unit` 无入口、`data/editor/project.json` 无此对象。只能从 NDF 工具/直接副本写入。
- 没有一个可以按名字找的入口（#18575 无 EXPR 名、无短名、无 debug 名）；#18571 的 EXPR 名只是上游。

### 6.2 想改什么 → 动哪里

| 目标 | 改哪里 | 注意 |
|---|---|---|
| 只改部署区的默认区域叠层 | clone TAreaEffect #18580 → g_eff；改 g_eff.MeshMaterial；clone #18575 → g_zm，set g_zm.AreaDefaultEffect @g_eff；#18573.ZoneManagerDescriptor → @g_zm | #18580 共享 3 管理器，不能原地改 |
| 改 CommandPoint 标签颜色/字号（部署） | clone #18595 及下游 #18606/#18607 等；clone #18591→g_w 指 @g_cp；clone #18575→g_zm，set g_zm.CommandPointFeedbackDescriptor @g_w | 直接改 #18595 会同时改三个管理器 |
| 改陆/空/海增援入口箭头 | clone 对应 Path（#18583/#18584/#18586）改 Color/Width/ArrowLen；clone #18575→g_zm 重指对应 descriptor 字段 | #18583 共享 3；#18584/#18586 共享 2；VVD/贴图/Handler 也要 clone |
| 改敌方空/海走廊 | clone #18585/#18587 后重指对应 Enemy 字段 | 是否显示未知；不要改共享贴图 #18550 |
| 改增援文本样式 | clone 对应 label（#18601/#18602/#18603）+ clone 共享样式（#18611/#18607/#18610/#18609/#18613）→ 重指私有 wrapper #18592–#18594 | wrapper 私有，label 共享 3 |
| 改文字偏移 | g_zm.ReinforcementText{Land,Sea,Air}Offset（5000 的 Float） | 已证 0xBD1950 读取；轴/单位未知 |
| 改尺寸 | g_zm 的 5 个 *Size | 消费者未定位，先测 |
| 改代理名 | g_zm.AreaManagerProxy（TRAN 55） | 未证语义，不建议 |
| 换整个管理器 | clone #18575 并改 #18573.ZoneManagerDescriptor | 保 19 个字段完整；只改副本 |
| 改数值/倒计时/文案/触发 | 不在本类/本链 | 没有数字、字符串或本地化 key 字段 |

### 6.3 最小写入示例（示意，需在副本 / 统一通道上）

```text
# 只改部署阶段的默认叠层（各阶段共享的 #18580 不动）
clone TAreaEffect #18580 → g_eff
set g_eff MeshMaterial tran:FX_Fumigene          # 或任何已有 TRAN 名/下标
clone TDeploiementZoneManagerDescriptor #18575 → g_zm
set g_zm AreaDefaultEffect @g_eff
set #18573 ZoneManagerDescriptor @g_zm

# 只让部署阶段的 CommandPoint 槽换成另一套 label 外观
clone TRuseChronoLabelDescriptor #18595 → g_cp
clone TTextStyle #18606 → g_cp_name               # 入度 1，可较安全改
set g_cp_name ColorUp 255,0,255,255
set g_cp TextStyleName @g_cp_name
clone TGfxDescriptorRuseChrono #18591 → g_w
set g_w RuseChronoLabelDescriptor @g_cp
set g_zm CommandPointFeedbackDescriptor @g_w
```

> 实际写入要用 `core/ndf_build.py` 的 clone/rebuild 或统一实验通道；不要加字段（严格 schema）。所有实验均未执行。

## 7. 坑（精简；完整 18 条见 JSON `pitfalls`）

1. **不是单位模块**：T-34 闭包 0；反向祖先只有 #18571/#18573/#18575；`/unit` 不可达。不要往单位的 Modules 里加。
2. **全库唯一实例、全局效果**：改一个字段就是整个部署阶段的效果。
3. **严格 schema**：19 个属性全声明、全 1/1；不要加第 20 个属性（没有 `_ShortDatabaseName`/`ClassNameForDebug`/VVD/VisibilityRange 等）。NDF 里也没有 TZoneManagerDescriptor 类。
4. **与指挥兄弟差 1 字段、偏移全差 4**：本类没有 AreaBlockedZoneEffect；CommandPoint 是 +0x14 不是 +0x18；照抄 #18574 的 offset 表会全错。不要给本类加 AreaBlockedZoneEffect。
5. **共享必须 clone**：#18580（3）、#18583（3）、#18584–#18587（2）、所有 label（3）及其下游都共享。直接改会把指挥阶段/脚本区一起改。本类私有的只有 wrapper #18591–#18594。
6. **wrapper 私有 ≠ label 私有**：四个 wrapper 各入度 1，但目标 label 各 3 入边；只 clone wrapper 不改 label/下游，样式仍共享。
7. **名字近似陷阱**：`ReinforcementLocationFeedbackDescriptor`（Path，陆上增援路径）≠ `ReinforcementTextLandFeedbackDescriptor`（RuseChrono，3D 文本）；`Aerial/MaritimeCorridor…Descriptor` 是 Path。
8. **Sea/Air 顺序**：声明顺序是 Land→Sea→Air；0xBD1950 的类型是 6=Land、7=Air、8=Sea（7 不是 Sea）；Offset 偏移按声明顺序是 Land 0x4C、Sea 0x50、Air 0x54。
9. **AreaManagerProxy 是 TRAN，不是指针**：`WorldFloorForIAProxy`（#18574/#18575 共用）；不要写 @id/路径；语义未证。
10. **5 个 *Size 与 2 个 Enemy* path 没在已定位消费者里**：NDF 有值不代表一定使用；先实测。Size 三档 25000/35000 是数值，不是“米”。
11. **3 个 Offset 已确认被 0xBD1950 读取**（+0x4C/+0x50/+0x54），值 5000；但单位/轴/锚点未知。看不到变化时先确认标签是否显示。
12. **CommandPointFeedbackDescriptor 不是数值字段**：它只是 #18591→#18595 的标签句柄；收入速率/价格/倒计时都在运行态，不在本类。
13. **三个增援 label 同值**：#18601/#18602/#18603 逐字段全同、无 TFSName；不要指望从数据区分陆/海/空，也不要只改一个 label 就以为只影响一个槽。
14. **top=True 不代表未用**：#18575 top=True 但有 1 入边；#18575 无 EXPR 名、无短名，只能按 id/class-objs 找。
15. **不要与 C++ 的 TDeploiementZoneManager / TDeploiementGamePhase / TDeploiementGamePhaseDescriptor / TZoneManagerDescriptor 混**：本类只是静态描述符；也不要与 #18574 TCommandementZoneManagerDescriptor、#115036 TScriptZoneManagerDescriptor 混。
16. **0xAB3EB0 返回的不是 phase 对象**：它是 `[phase+0x10]` 的 zone manager（由 ZoneManagerDescriptor 的 CreateManager 产生）；0xBC8660 用 manager+4 的类型分支读 manager+0x18 的 descriptor。
17. **没有编辑器 / 可视化入口**：任何写回要先备份；多人/存档/回放/反作弊影响未知；tests 均 not_run。
18. **type 9/10**：0xBD1950 还处理 zone 类型 9（读 zone+0x28/+0x2C）与 10（读 zone+0x18 float → 写 +0xE0/+0xE4），它们不读本描述符；不要以为所有 zone 都走这三组字段。

## 8. 实验规格（全部 `status: not_run`，由 lead 的统一测试通道执行）

| id | 做什么 | 判读 |
|---|---|---|
| **T-DZONEMGR-01** | 不改 NDF，普通遭遇战停在部署/指挥阶段，录屏记录部署区叠层、CommandPoint 标签、增援入口箭头/文字。 | 建立基线，确认部署阶段哪些反馈可见。 |
| **T-DZONEMGR-02** | clone #18575→g_zm，#18573.ZoneManagerDescriptor→@g_zm（等价副本），跑部署→指挥。 | 流程不变 → 只换 manager 指针安全，可作为隔离底座；异常 → 有隐藏的相等/身份检查。 |
| **T-DZONEMGR-03** | clone #18580→g_eff 改为醒目 TRAN 材质；clone #18575→g2，只改 g2.AreaDefaultEffect 再 #18573 指向 g2。 | 部署叠层变、指挥不变 → AreaDefaultEffect 部署接线成立；都变 → 未隔离；都不变 → 该叠层可能不在部署显示。 |
| **T-DZONEMGR-04** | 在 g_zm 上 clone #18595/#18606/#18607 做成洋红/红色，clone #18591→g_w 指 g_cp；g_zm.CommandPointFeedbackDescriptor=@g_w。分别进部署、指挥阶段看标签。 | 只有部署变 → +0x14 槽被 0xBC8660 type 1 分支读取；都变 → 未隔离；都不变 → 该槽可能未在部署显示。 |
| **T-DZONEMGR-05** | clone #18583→g_path 改色/加宽，clone #18592→g_w、#18601→g_label（TextStyleName 指 clone #18611）；重指 g_zm.ReinforcementLocationFeedbackDescriptor 与 ReinforcementTextLandFeedbackDescriptor。 | 只陆上箭头+Land 文本变 → type 6=Land 配对；多个一起变 → 共享未 clone。 |
| **T-DZONEMGR-06** | clone #18584 改色/加宽、clone #18594→#18603（clone #18611）；重指 g_zm 的 Aerial + TextAir 字段。 | 只有 Air 变 → type 7=Air 配对；若海变 → 7/8 映射需复核。 |
| **T-DZONEMGR-07** | clone #18586 改色/加宽、clone #18593→#18602（clone #18611）；重指 g_zm 的 Maritime + TextSea 字段。 | 只有 Sea 变 → type 8=Sea 配对。 |
| **T-DZONEMGR-08** | 只改 g_zm 三个 Offset（5000→0、20000、-5000 逐次）。 | 某槽文本位置随对应 Offset 变 → 定轴/定归属；无变化 → 先确认标签是否显示。 |
| **T-DZONEMGR-09** | 只改 g_zm 的 5 个 *Size（→0、100000，逐组）。 | 任一视觉变化 → 找到 Size 消费者；全无变化 → 记录“当前版本未消费/未触发”。 |
| **T-DZONEMGR-10** | clone #18585/#18587 改成鲜红/大箭头，只重指 g_zm 的两个 Enemy* 字段；部署阶段观察敌方走廊何时出现。 | 出现 → Enemy* 路径在用；不出现 → 可能未用或需特殊条件。 |
| **T-DZONEMGR-11** | g_zm 的 4 个文本 wrapper 分别指 4 个独立 clone 的不同颜色 label；部署 vs 指挥阶段看四槽颜色。 | 部署四槽各新色、指挥原色 → 4 槽独立且两阶段 wrapper 隔离；某槽两阶段同色 → 未隔离。 |
| **T-DZONEMGR-12** | 副本逐项置空：CommandPoint、AreaDefaultEffect、ReinforcementLocation Path、TextLand wrapper 的 label、把 Path 指错误类。 | 记录日志/崩溃/槽消失，确定强引用/强类型边界。 |

## 9. 不确定项（完整 15 条见 JSON `open_questions`）

- 部署阶段 `AreaDefaultEffect=Everything` 的视觉表现：部署区边界/地面叠层/选区高亮？何时套用？未实机。
- 5 个 `*Size` 到底控制什么、什么单位、为什么海上是 35000 而陆/空是 25000；已定位的 0xBD1950 与三个包装不读它们。
- 2 个 `Enemy*` 路径（#18585/#18587）何时显示、是否已不用；0xBD1950 的 type 6/7/8 分支不读它们。
- `CommandPointFeedbackDescriptor` 在部署阶段显示什么：余额、收入、下一批增援倒计时？文本/数字/本地化都在运行态。
- 三个增援文本标签实际显示什么、何时显示；三者字段值完全相同且被三管理器共享。
- Offset=5000 的单位/轴/参照点；0xBD1950 的包装只证明“读取并传给下层 0xBC4A80/0xBC3DC0/0xBC4560”。
- `AreaManagerProxy=WorldFloorForIAProxy` 的消费者/解析路径；为什么 #115036 是 SFX token、#115089 是 Zoom234。
- 0xBD1950 的 type 9（zone+0x28/+0x2C）与 type 10（zone+0x18 float → +0xE0/+0xE4）是什么 zone、为什么它们不读本描述符。
- 0xBC4A80 / 0xBC3DC0 / 0xBC4560 的内部细节与 Offset 最终作用点未继续追。
- 三个管理器为什么共享同一组 label/path/AreaDefaultEffect，却各建一套 12 个 wrapper；wrapper 是否有运行态状态。
- 两个阶段共用同套 label，为何不分开调；显示差异是什么。
- 置空/错类容错、其它 NDF 文件（scenario/mapia、campaign、patch）是否还有同类对象。
- 修改对多人同步/存档/回放/反作弊的影响；是否要新开局或读档才生效。
- TDeploiementGamePhase / TDeploiementZoneManager 的其它非 vtable 方法是否还读本描述符。

## 10. 来源

- [`docs/modules/DEEP_PLAN.md`](../DEEP_PLAN.md) §2–§3；`data/reports/schema_reference.json:5718–5969`；`data/schema/unit_schema/class_schema_all.json:3264`；[`docs/UNIT_SCHEMA.md`](../../UNIT_SCHEMA.md):515–518,594,601；[`docs/NDF_DATA_GRAMMAR.md`](../../NDF_DATA_GRAMMAR.md):54–80。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性 / 16,219 TRAN）+ `core/ndf.py`、`core/ndf_explore.py`；本轮 `%TEMP%` 脚本：`dz_a1.py`、`dz_a2.py`、`dz_a3.py`、`dz_vals.py`、`dz_meta.py`、`dz_ex3.py`、`dz_ex4.py`、`dz_ex5.py`、`dz_ex6.py`、`dz_ex9.py`、`dz_ex10.py`、`dz_ex13.py`、`dz_ex14.py`、`dz_ex16.py`、`dz_ex28.py`、`dz_scan2.py`、`dz_ex30.py`。
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读 + pefile + capstone 5.0.7 + `archive/shelved/reverse_engineering/re_xrefs.pkl`；关键 VA：0xBD0200、0xBD2560、0xBD2BE0、0xBB97F0、0xBD0360、0xBD1950、0xBC4F20、0xBC4290、0xBC4A40、0xBC4A80、0xBC3DC0、0xBC4560、0xBC8660、0xAB3EB0、0xAA0240、0xC01380、0xBCF710、0xBC18B0、0xBC8F10、0xBD2A00、0xAA7EC0；`archive/shelved/reverse_engineering/re_rtti.txt:7985,8101,8102,8104,8106`。
- 上游/下游深档：[`TCommandementZoneManagerDescriptor.md`](TCommandementZoneManagerDescriptor.md)（姊妹档 batch32；本档复核了它的 0xBC8660/0xAB3EB0 语义，补正为“0xAB3EB0 返回 [phase+0x10]=zone manager”）、[`TGfxDescriptorRuseChrono.md`](TGfxDescriptorRuseChrono.md)（部署槽 #18591–#18594）、[`TRuseChronoLabelDescriptor.md`](TRuseChronoLabelDescriptor.md)（label 共享/内容）、[`TGamePhaseManagerDescriptor.md`](TGamePhaseManagerDescriptor.md)（入口树、TGamePhaseManager 的 [manager+8]=current phase / [manager+4]=descriptor）、[`TGfxDescriptorPath.md`](TGfxDescriptorPath.md)（#18583–#18587）、[`TAreaEffect.md`](TAreaEffect.md)（#18580）、[`TViewVariantDescriptor.md`](TViewVariantDescriptor.md)（#18596–#18600）、[`TGracePeriodStepForDeploiementTimer.md`](TGracePeriodStepForDeploiementTimer.md)（#18573 的 4 步、CreatePhase 0xC01380、TDeploiementGamePhase 0xC0 / ctor 0xBCF710）、[`TEugBInteger.md`](TEugBInteger.md):63,110–114,146–150（DeploiementPhase=1 ↔ #18573.GamePhaseType=1）及各自 `.json`。
- `archive/research/rd_mod-src/development/docs/combat_map_creation.md:58`（地图级 CommandZone/DeploymentZone/PlayableZone 导出，非本类字段级）；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md:98,107`（DeploymentDuration 是单位行为字段，与本类无关）、`decks.md:14`（ProductionTime）。`archive/research` 全目录 grep TDeploiementZone|ZoneManager|ReinforcementLocationFeedback|CommandPointFeedbackDescriptor → 0 命中；`docs/modules/05-identity-logic.md`、`00-overview.md` → 0 命中。
- 社区机制背景（非字段级）：[Wargame Red Dragon 官方 · Command zones](https://www.wargame-rd.com/en/rd-gameplay-command.html)（Command points / Command Zones / Reinforcement Sectors）、[Wargame Wiki · Zones](https://wargame.fandom.com/wiki/Zones)、[Wikipedia: Wargame: Red Dragon](https://en.wikipedia.org/wiki/Wargame:_Red_Dragon)。Web 搜索 2026-12-22 查过 `TDeploiementZoneManagerDescriptor` / `DeploiementZoneManager` / `ReinforcementTextLandFeedbackDescriptor` / `AreaManagerProxy` Deploiement / `WorldFloorForIAProxy` / deployment phase reinforcement zones → 无类名/字段级社区资料，只找到机制/百科背景。
- `data/editor/project.json`（0 命中）；`core/deep_clone.py` CLONE_CLASSES（不含本类）；`archive/shelved/projects/editor/zh_labels.json:1539`（TDeploiementZoneManagerDescriptor=管理器描述符）、`:226–228`（字段中文：AreaDefaultEffect=默认效果、AreaManagerProxy=管理器代理、CommandPointFeedbackDescriptor=指挥描述符）。
