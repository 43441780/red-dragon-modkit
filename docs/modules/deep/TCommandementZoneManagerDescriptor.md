# TCommandementZoneManagerDescriptor · 指挥区（CommandPhase）管理器描述符

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-commandzone` · 状态 **needs_test** · 置信度 **推测**
> 机器可读版：[`data/modules/deep/TCommandementZoneManagerDescriptor.json`](../../../data/modules/deep/TCommandementZoneManagerDescriptor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / SHA-256 `6B829A65…9DC2C8` / 126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（只读）。**未启动游戏、未改 NDF。**

## 0. 一句话

**TCommandementZoneManagerDescriptor 是 Wargame 指挥阶段（GamePhaseType=2，WargameCommandPhase）唯一的区域管理器描述符 #18574**：20 个字段把指挥区的默认/受阻叠层材质、CommandPoint 3D 计时标签、陆/空/海增援入口与敌方走廊的路径箭头、3 个增援文本标签及其尺寸/偏移全部接起来。它由 `TWargameGamePhaseDescriptor #18572.ZoneManagerDescriptor` 引用，全库只有 1 个实例；所有单位（含 T-34）不可达。

| 问题 | 结论 |
|---|---|
| 它是什么 | 指挥阶段的 `ZoneManagerDescriptor`；`TGamePhaseManagerDescriptor #18571 → #18572（type 2, Command）→ #18574` |
| 实例 / 属性 | **1** / **20**（class idx **65**，prop id 352–371，全部 1/1 填充）；对象 offset 1,256,608，top=True |
| 谁引用它 | **1 条入边**：#18572.ZoneManagerDescriptor；反向闭包 3（#18574,#18572,#18571）。没有 EXPR 名、没有短名 / debug 名 |
| 它引用谁 | **11 条 ObjectReference → 9 个目标**（2×TAreaEffect、4×TGfxDescriptorRuseChrono、5×TGfxDescriptorPath）+ 1 条 TRAN + 8 个 Float32 |
| 闭包 | 49 对象；与 #18575 交集 43、与 #115036 交集 35、与 #18571（61）为子集关系；与 T-34 交集 0 |
| 与部署兄弟的差别 | 只多 `AreaBlockedZoneEffect→#18581`（command-only）+ 自己的 4 个文本 wrapper（#18582/#18588–#18590）；其余 15 个字段同值 |
| 共享 | #18580=3 入边、#18583=3 入边、#18584–#18587 各 2；4 个 wrapper 各 1（私有）但 4 个 label 各 3 入边 |
| 最大坑 | 把共享对象当私有的改；把 `ReinforcementLocationFeedbackDescriptor`（路径）和 `ReinforcementTextLandFeedbackDescriptor`（文本）混；以为 5 个 Size 已证实有消费者；把 CommandPoint 标签当数值字段 |

## 1. 全量数据画像

### 1.1 类声明

- `TCommandementZoneManagerDescriptor`：class index **65**，**1** 个实例 **#18574**，**20** 个声明属性（prop id **352–371**，全部 used=1/total=1/fill=1.0）。
- `data/reports/schema_reference.json:5453–5716`：objects 1、20 个 prop，全部 fill 1.0；`data/schema/unit_schema/class_schema_all.json:1628`：objects 1 / property_count 20；`docs/UNIT_SCHEMA.md:517`：1 实例 / 20 属性。
- 唯一对象 **无** `ClassNameForDebug`、**无** `_ShortDatabaseName`、**无** EXPR 名、**无** 第 21 个属性（严格 schema；整个 375 类的属性表里这 20 个 prop_id 只属于这一个类）。
- top=True（在 TOPO 列表内），但被 #18572 引用——**top 不代表未用**。

### 1.2 20 个声明属性（按声明顺序）

| # | 属性（prop id） | 类型 | EXE offset | #18574 的值 / 目标 | 一句话 |
|---:|---|---|---:|---|---|
| 1 | `AreaDefaultEffect` (352) | ObjectReference | 0x0C（基类） | → TAreaEffect **#18580** (Everything) | 指挥区默认区域叠层 |
| 2 | `AreaManagerProxy` (353) | TransTableReference | 0x10（基类） | TRAN[55] **WorldFloorForIAProxy** | 区域管理器代理名字 token；语义未证 |
| 3 | `AreaBlockedZoneEffect` (354) | ObjectReference | 0x14 | → TAreaEffect **#18581** (FX_Fumigene) | **command 专属**：受阻/被争夺区叠层 |
| 4 | `CommandPointFeedbackDescriptor` (355) | ObjectReference | 0x18 | → TGfxDescriptorRuseChrono **#18582** → #18595 | CommandPoint 3D 计时标签 |
| 5 | `ReinforcementLocationFeedbackDescriptor` (356) | ObjectReference | 0x1C | → TGfxDescriptorPath **#18583** GfxReinforcementLocation | 陆上增援入口路径箭头 |
| 6 | `ReinforcementLocationFeedbackSize` (357) | Float32 | 0x20 | **25000.0** | 陆上尺寸参量（消费者未定位） |
| 7 | `AerialCorridorLocationFeedbackDescriptor` (358) | ObjectReference | 0x24 | → TGfxDescriptorPath **#18584** GfxAerialCorridorLocation | 空中走廊路径箭头 |
| 8 | `AerialCorridorLocationFeedbackSize` (359) | Float32 | 0x28 | **25000.0** | 空中尺寸参量（消费者未定位） |
| 9 | `EnemyAerialCorridorLocationFeedbackDescriptor` (360) | ObjectReference | 0x2C | → TGfxDescriptorPath **#18585** EnemyGfxAerialCorridorLocation | 敌方空中走廊路径 |
| 10 | `EnemyAerialCorridorLocationFeedbackSize` (361) | Float32 | 0x30 | **25000.0** | 敌方空中尺寸参量（未定位） |
| 11 | `MaritimeCorridorLocationFeedbackDescriptor` (362) | ObjectReference | 0x34 | → TGfxDescriptorPath **#18586** GfxMaritimeCorridorLocation | 海上走廊路径箭头 |
| 12 | `MaritimeCorridorLocationFeedbackSize` (363) | Float32 | 0x38 | **35000.0** | 海上尺寸参量（未定位） |
| 13 | `EnemyMaritimeCorridorLocationFeedbackDescriptor` (364) | ObjectReference | 0x3C | → TGfxDescriptorPath **#18587** EnemyGfxMaritimeCorridorLocation | 敌方海上走廊路径 |
| 14 | `EnemyMaritimeCorridorLocationFeedbackSize` (365) | Float32 | 0x40 | **35000.0** | 敌方海上尺寸参量（未定位） |
| 15 | `ReinforcementTextLandFeedbackDescriptor` (366) | ObjectReference | 0x44 | → TGfxDescriptorRuseChrono **#18588** → #18601 | 陆上增援文本标签 |
| 16 | `ReinforcementTextSeaFeedbackDescriptor` (367) | ObjectReference | 0x48 | → TGfxDescriptorRuseChrono **#18589** → #18602 | 海上增援文本标签 |
| 17 | `ReinforcementTextAirFeedbackDescriptor` (368) | ObjectReference | 0x4C | → TGfxDescriptorRuseChrono **#18590** → #18603 | 空中增援文本标签 |
| 18 | `ReinforcementTextLandOffset` (369) | Float32 | 0x50 | **5000.0** | 陆上文本偏移（0xBC8810 读取） |
| 19 | `ReinforcementTextSeaOffset` (370) | Float32 | 0x54 | **5000.0** | 海上文本偏移（0xBC8810 读取） |
| 20 | `ReinforcementTextAirOffset` (371) | Float32 | 0x58 | **5000.0** | 空中文本偏移（0xBC8810 读取） |

- 合计：**11 ObjectReference + 1 TRAN + 8 Float32 = 20**；所有值非空；对象结构正好占满 0x5C 字节（后面有 EXE 证据）。
- Float32 共 8 个：3×25000（ReinforcementLocation / Aerial / EnemyAerial Size）、2×35000（Maritime / EnemyMaritime Size）、3×5000（三个 Offset）；逐项以本表为准。
- TRAN[55] `WorldFloorForIAProxy` 全库只被 #18574/#18575 的 `AreaManagerProxy` 使用。

### 1.3 入口与兄弟

```text
TGamePhaseManagerDescriptor #18571  （EXPR $/GFX/Everything/gamePhaseManagerDescriptor；0 入边）
  GamePhaseDescriptorList = [ #18572, #18573 ]
    #18572 TWargameGamePhaseDescriptor  GamePhaseType=2  (WargameCommandPhase)
        └ ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574  ← 本类（唯一实例）
    #18573 TDeploiementGamePhaseDescriptor  GamePhaseType=1 (WargameDeploiementPhase)
        └ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575

TWorldInterface #115030（EXPR $/GFX/Everything/WorldInterface）
  └ ScriptZoneManagerDescriptor → TScriptZoneManagerDescriptor #115036
```

- **#18574 与 #18575 的 schema 差别只有 `AreaBlockedZoneEffect`**；它们有 **15 个同值字段**（AreaDefaultEffect、AreaManagerProxy、5 个 Path 及其 Size、3 个 Offset），4 个文本 wrapper 分别为 `#18582/#18588/#18589/#18590`（本类）与 `#18591/#18592/#18593/#18594`（部署），1 个 command-only 字段 `AreaBlockedZoneEffect`。
- 两个管理器共享的 **对象** 是 #18580、#18583–#18587、label #18595/#18601–#18603 和它们的 UI 子树；共享数：`#18574∩#18575=43`、`#18574∩#115036=35`、`#18574∩#18571=49`。
- 没有 NDF 边连接本类到 TWorldInterface；后者只是共享了下游（35 个对象）。

## 2. 字段分组讲清

### 2.1 区域叠层：`AreaDefaultEffect` 与 `AreaBlockedZoneEffect`

- **AreaDefaultEffect → TAreaEffect #18580** `{MeshMaterial: TRAN[56] Everything}`。这是 `TZoneManagerDescriptor` 基类字段（EXE +0x0C），被三个区域管理器共享（3 条入边：#18574、#18575、#115036）。TAreaEffect 只有这一个字段：一个 TRAN 材质名，没有半径/伤害/时长；**它是区域覆盖材质，不是 AoE**。
- **AreaBlockedZoneEffect → TAreaEffect #18581** `{MeshMaterial: TRAN[57] FX_Fumigene}`。这是本类唯一比部署描述符多出的字段（EXE +0x14）；全库入度 1（只有 #18574 用），TRAN[57] 也只在此处用。
- 运行期证据（只读反汇编）：`TCommandementZone` 的 `0xBC6A80`、`0xBCC380`、`0xBCC5D0` 都先 `call 0xAB3EB0` 取当前 phase，检查 `[phase+4]==2`（指挥阶段），再从 `[phase+0x18]` 读描述符，依次把 `[desc+0xC]`（AreaDefaultEffect）传给 `0x960580`、把 `[desc+0x14]`（AreaBlockedZoneEffect）传给 `0x956F60`（再带一个参数 1）。`0xBC8F10`（manager vtable 清理）与 `0xBC8D73` 也读 `[desc+0xC]`。
- **含义推断**：普通指挥区用默认材质；被占据/争夺/阻断时会切到烟幕材质。名字 `Blocked` 与 `FX_Fumigene` 是线索，但“blocked 的精确触发状态/是否视觉切换”尚未实测（见 §9）。

### 2.2 `CommandPointFeedbackDescriptor`（+0x18）

- #18582 `TGfxDescriptorRuseChrono{RuseChronoLabelDescriptor→#18595}`。它是**命令点反馈 3D 计时标签的句柄**——不是数值字段：整条链没有数字、文案、本地化 key 或 duration。
- 运行期：`TCommandementZone` 的 `0xBC8660` 取当前 phase 后，**阶段 2 → `[phase+0x18]` 的 descriptor +0x18**；**阶段 1 → descriptor +0x14**（部署描述符没有 AreaBlockedZoneEffect，字段整体前移 4 字节），读到的都是各自管理器的 `CommandPointFeedbackDescriptor`。所以同名字段在 #18575 里偏移是 0x14，而本类里是 0x18。
- 下游：#18595 有 12 字段；`TextStyleName→#18606`（35000 黄，1 入边）、`TextStyleTimer→#18607`（40000，alpha 0/8/8，4 入边共享）、`TFSName→#18608`（全库唯一 TTextFormatScript，含 command 图标与 5 个 DLC2 阵营符号）、`LabelReferentiel→#18604`、`ParagraphStyle→#18605` 等。**改 #18595 或其下游会同时改三个阶段管理器的 CommandPoint 槽**（#18582/#18591/#115041 三个 wrapper 都指向 #18595）。
- 只改本管理器这一槽：改私有 wrapper #18582 的 `RuseChronoLabelDescriptor` 指向 clone label；只改 wrapper 指针而不改共享样式 = 样式仍共享。

### 2.3 陆 / 空 / 海 的 Path 与 Text 成组（0xBC8810 的直接证据）

`TCommandementZoneManager` 的 vtable 槽 12 函数 `0xBC8810` 迭代 zone 对象、`call [vt+0x3C]` 取类型，然后：

| zone 类型 | 路径字段（descriptor offset） | 文本字段 | Offset 字段 | helper |
|---:|---|---|---|---|
| **6** | `ReinforcementLocationFeedbackDescriptor` (+0x1C) → #18583 | `ReinforcementTextLandFeedbackDescriptor` (+0x44) → #18588→#18601 | `ReinforcementTextLandOffset` (+0x50) | `0xBC4A80` |
| **7** | `AerialCorridorLocationFeedbackDescriptor` (+0x24) → #18584 | `ReinforcementTextAirFeedbackDescriptor` (+0x4C) → #18590→#18603 | `ReinforcementTextAirOffset` (+0x58) | `0xBC3DC0` |
| **8** | `MaritimeCorridorLocationFeedbackDescriptor` (+0x34) → #18586 | `ReinforcementTextSeaFeedbackDescriptor` (+0x48) → #18589→#18602 | `ReinforcementTextSeaOffset` (+0x54) | `0xBC4560` |

→ 直接静态证据：**Land ↔ ReinforcementLocation、Air ↔ AerialCorridor、Sea ↔ MaritimeCorridor**；三个 Offset 的归属也是这么定出来的。**注意类型 7 是 Air、8 是 Sea**（与字段声明顺序 Sea→Air 不同）。

5 个 Path 的典型值（全部是 `TGfxDescriptorPath`，13/13 原厂都有 `_ShortDatabaseName`）：

| 路径对象 | `_ShortDatabaseName` | VVD | Color | Width / ArrowLength / ArrowWidth | EndMode | Material | 入边 |
|---|---|---|---:|---|---:|---|---:|
| **#18583** | GfxReinforcementLocation | #18596 | (0,255,0,1) | 1500 / 2500 / 2500 | 2 | TRAN[49] Zoom34_Infanterie_Low | **3**（#18574/#18575/#115036） |
| **#18584** | GfxAerialCorridorLocation | #18597 | (0,255,0,64) | 1000 / 1000 / 500 | 1 | TRAN[49] | 2（#18574/#18575） |
| **#18585** | EnemyGfxAerialCorridorLocation | #18598 | (0,255,0,64) | 2400 / 2400 / 2400 | 1 | TRAN[49] | 2 |
| **#18586** | GfxMaritimeCorridorLocation | #18599 | (0,255,0,64) | 1500 / 2500 / 2500 | 2 | TRAN[60] Material_AreaFill_zonebloquee | 2 |
| **#18587** | EnemyGfxMaritimeCorridorLocation | #18600 | (0,255,0,64) | 1500 / 2500 / 2500 | 2 | TRAN[60] Material_AreaFill_zonebloquee | 2 |

- #18586 与 #18587 **逐字段同值**，只有 `_ShortDatabaseName`/VVD 不同；#18583 是共享最广的（3 入边）。全部使用共享 Texture #18550 与共享渲染处理器等；改路径/贴图/VVD 都要 clone。
- 5 个 Path 都在闭包里，各带一个 `TViewVariantDescriptor`（#18596–#18600，层名 `Calque_Fleche_GD`）；本类自身没有 VVD 字段。

### 2.4 文本标签（3 个 wrapper + 3 个共享 label）

| 槽 | wrapper（私有，入度 1） | label（入度 3） | 文本样式 | 备注 |
|---|---|---|---|---:|
| Land | #18588 | **#18601** | TextStyleName #18611 (16000)；Timer #18607 (40000) | 与 #18602/#18603 逐字段同值 |
| Sea | #18589 | **#18602** | 同上 | 同上 |
| Air | #18590 | **#18603** | 同上 | 同上 |

- 三个 label 都是 11 字段，**无 TFSName**，#18601/#18602/#18603 完全同值；静态上只能靠父字段名与 0xBC8810 的类型分支区分陆/海/空。
- 它们的 `LabelReferentiel→#18609`、`ParagraphStyleName/Timer→#18610`、`TextStyleName→#18611`、`TextStyleTimer→#18607`（4 入边共享）、`VisibilityRange=TRAN[58] CommandZoneManagerProxy`、`FadeDuration=0.5`、`OpacityControlByFloat=TRAN[59]`、`UI3DLayer=TRAN[61] Zoom12bis`、typeface TRAN[62]/TRAN[63] 等。
- **改文本内容不在本类**：链上无字符串/本地化字段；label 只是样式+变换，文字和数字由引擎运行态生成（推测）。

### 2.5 五个 *Size 与三个 *Offset

- `ReinforcementLocationFeedbackSize`=25000、`AerialCorridorLocationFeedbackSize`=25000、`EnemyAerial…Size`=25000；`Maritime…Size`=35000、`EnemyMaritime…Size`=35000。**单位未知**（世界单位/像素/缩放均未证）；海上的值比陆/空大 1.4 倍，是唯一的值差别。
- **消费者未定位**：本轮追踪的 `0xBC8810`（type 6/7/8 三组）只读路径、文本、Offset；`0xBC6A80`/`0xBCC380`/`0xBCC5D0` 只读 +0xC/+0x14；`0xBC8660` 只读 +0x18；`0xBC8F10` 只读 +0xC。5 个 Size 与 2 个 Enemy* path（+0x2C/+0x3C）都没有在这些函数里被读取。可能由未定位的显示/渲染代码消费，或当前版本闲置——**不要认为“有值就一定会显示”**。
- 三个 `*Offset` 都被 `0xBC8810` 读取（+0x50/+0x54/+0x58），值都是 5000.0；单位/轴/锚点未证。它们属于各自 manager 的 Floats，**不是共享对象**。

### 2.6 `AreaManagerProxy`（+0x10，TRAN）

- `TransTableReference`，值为 **TRAN[55] WorldFloorForIAProxy**；全库只有 #18574 与 #18575 用它。它是“区域管理器代理”的名字 token，不是 ObjectReference；不能写 `@id`，也不能写材质文件路径。
- 几个同名字段的其它值：#115036 = TRAN[277] `SFX_Tir_CanonAP_5_Instant_01`（一个音效 token！），#115089 = TRAN[292] `Zoom234`。这列像通用 TRAN 名字池。
- EXE 全文件搜不到 `WorldFloorForIAProxy`（0 命中），也没定位到读取点；语义、解析路径、与 `TAreaManager`/`TAreaManagerProxy` Lua 绑定的关系都未证（见 §9）。

## 3. 引用关系 / 可达性

### 3.1 出边（11 条 ObjectReference）

| 字段 | 目标 | 目标类 | 目标入度 | 共享给谁 |
|---|---|---:|---:|---|
| AreaDefaultEffect | #18580 | TAreaEffect | 3 | #18574 / #18575 / #115036 |
| AreaBlockedZoneEffect | #18581 | TAreaEffect | 1 | 仅 #18574 |
| CommandPointFeedbackDescriptor | #18582 | TGfxDescriptorRuseChrono | 1 | 仅 #18574（但目标 label #18595 共享 3） |
| ReinforcementLocationFeedbackDescriptor | #18583 | TGfxDescriptorPath | 3 | #18574 / #18575 / #115036 |
| AerialCorridorLocationFeedbackDescriptor | #18584 | TGfxDescriptorPath | 2 | #18574 / #18575 |
| EnemyAerialCorridorLocationFeedbackDescriptor | #18585 | TGfxDescriptorPath | 2 | #18574 / #18575 |
| MaritimeCorridorLocationFeedbackDescriptor | #18586 | TGfxDescriptorPath | 2 | #18574 / #18575 |
| EnemyMaritimeCorridorLocationFeedbackDescriptor | #18587 | TGfxDescriptorPath | 2 | #18574 / #18575 |
| ReinforcementTextLandFeedbackDescriptor | #18588 | TGfxDescriptorRuseChrono | 1 | 仅 #18574（label #18601 共享 3） |
| ReinforcementTextSeaFeedbackDescriptor | #18589 | TGfxDescriptorRuseChrono | 1 | 仅 #18574（label #18602 共享 3） |
| ReinforcementTextAirFeedbackDescriptor | #18590 | TGfxDescriptorRuseChrono | 1 | 仅 #18574（label #18603 共享 3） |

### 3.2 入边与可达性

- **入边只有 1 条**：`TWargameGamePhaseDescriptor #18572.ZoneManagerDescriptor → #18574`。反向闭包 = {#18574, #18572, #18571}（3 个）。
- **前向闭包 49**（含自身）；与 #18575 的 48 对象闭包交 43，与 #115036 的 40 对象闭包交 35，与 #18571 的 61 对象闭包是子集（49），与 T-34 #19914 的 295 对象闭包交 **0**。
- `data/editor/project.json` 0 命中（无 18574、无类名）；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类；**不在 /unit**，没有名字/EXPR 可搜。可查：`python core\ndf_explore.py class-objs TCommandementZoneManagerDescriptor` → 只 #18574。

## 4. EXE / RTTI 证据（只读反汇编）

- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt:8061` `TCommandementZoneManagerDescriptor`（TypeDescriptor @VA 0x1ED5A50，COL 0x1BB7DD4，vtable 0x19BA75C）；`:8063` TCommandementZone（vtable 0x19BA6F4）；`:8064` TCommandementZoneManager（0x19BA720）；`:8065` TWargameZoneManager（0x19BDB38）；`:7985` TZoneManagerDescriptor（0x19B9B28）；`:8069` TCommandGamePhase（0x19BAC04）；`:8102` TDeploiementZoneManagerDescriptor；`:8874/:8876` TScriptZoneManagerDescriptor/Manager。
- **C++ 继承链**（用 RTTI `_RTTIClassHierarchyDescriptor` 解）：`TCommandementZoneManagerDescriptor → TZoneManagerDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`；运行期 `TCommandementZoneManager → TWargameZoneManager → IZoneManager`；`TCommandementZone → TZoneWithListOfHexa`；`TCommandGamePhase → IGamePhase`。
- **类工厂 @0xBC58E0–0xBC5983**：`push 0`（flags）/ `push 0x5C`（实例大小）/ `push 0x19BA934`（`TCommandementZoneManagerDescriptor`）/ `push 0xBC9070`（ctor）/ `push [0x204B814]`（基类元数据，= TZoneManagerDescriptor，其工厂 0xBB41F0 写入）/ `call 0x54F140` → 存 `[0x204BB08]`。**描述符对象大小 0x5C**，继承关系与类名一致。
- **字段注册 @0xBCA420–0xBCA5EA**（读 `[0x204BB08]`）：注册 18 个自有字段，偏移从 **0x14 到 0x58**（就是 §1.2 的 offset 表）；基类注册 @0xBB97F0–0xBB982A 注册 **0x0C AreaDefaultEffect / 0x10 AreaManagerProxy**。两者合计 20 字段，正好填满 0x5C。字段名串块在 file 0x15B9D58–0x15B9FE4；类名串 0x15B9D34（VA 0x19BA934）→ xref 0xBC5943；字段注册 xref 0xBCA42B–0xBCA5D9。
- **构造函数 @0xBC9070**：call 基类 ctor 0xBB04F0（先写 vtable 0x19B9B28、0xC/0x10=0），再写本类 vtable 0x19BA75C，并把 +0x14..+0x58 全清零。→ NDF 未填时全空。
- **CreateManager（vtable 0x19BA75C 的 +0x28 槽 = 0xBC5D00）**：operator new(0x1C) → `push 2` / `push 描述符` / call 0xC17570（TWargameZoneManager ctor；先 call 0xBAFDB0，IZoneManager ctor 写 `[this+4]=descriptor`）→ 写 vtable 0x19BA720 → `[esi+0x18]=descriptor` → 返回。运行期 manager 只有 0x1C 字节；描述符指针出现在 **+4**（IZoneManager）和 **+0x18**（派生）。本档追踪的 vtable 方法用 +0x18。
- **核心消费 0xBC8810（vtable slot 12, 0-based）**：按 zone 类型 6/7/8 读取 §2.3 三组字段（[desc+0x1C/+0x44/+0x50]、[+0x24/+0x4C/+0x58]、[+0x34/+0x48/+0x54]）并分别 call 0xBC4A80 / 0xBC3DC0 / 0xBC4560。未读 5 个 Size 与 2 个 Enemy*。
- **Area 消费**：`TCommandementZone` 的 0xBC6A80 / 0xBCC380 / 0xBCC5D0 在 `[phase+4]==2` 时取 phase+0x18 的 descriptor：`[desc+0xC]`→0x960580，`[desc+0x14]`→0x956F60（+ `push 1`）。0xBC8F10/0xBC8D73 清理也读 +0xC。
- **CommandPoint 消费**：`TCommandementZone` 的 0xBC8660 做 phase-type switch：type 1 → deploy descriptor 的 +0x14；type 2 → 本 descriptor 的 +0x18；非空后 call 0x629440 构造 feedback。直接证明 +0x18 是 CommandPoint 槽。
- **未定位**：`WorldFloorForIAProxy` 在 EXE 中 0 命中；5 个 Size、2 个 Enemy* path 在已定位消费者里没有被读取；`[phase+8]` 被当作 this 传给 0x960580/0x956F60，其具体类型/最终渲染路径未继续追。

> 证据边界：数据/引用/闭包/EXE 偏移是确定的；显示语义来自偏移读取关系 + 字段名 + 共用结构；**没有实机验证**。不要把它当已实测。

## 5. 典型样本链

```text
TGamePhaseManagerDescriptor #18571 (EXPR gamePhaseManagerDescriptor)
  └ GamePhaseDescriptorList[0] → TWargameGamePhaseDescriptor #18572  (GamePhaseType=2, WargameCommandPhase)
       └ ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574 (top, 20 fields)
            ├ AreaDefaultEffect → TAreaEffect #18580 {MeshMaterial: Everything (TRAN[56])}
            ├ AreaBlockedZoneEffect → TAreaEffect #18581 {MeshMaterial: FX_Fumigene (TRAN[57])}
            ├ AreaManagerProxy = TRAN[55] WorldFloorForIAProxy
            ├ CommandPointFeedbackDescriptor → TGfxDescriptorRuseChrono #18582
            │     └ RuseChronoLabelDescriptor → TRuseChronoLabelDescriptor #18595
            │           （TextStyleName #18606；TextStyleTimer #18607；TFSName #18608；LabelReferentiel #18604；…）
            ├ ReinforcementLocationFeedbackDescriptor → TGfxDescriptorPath #18583 (GfxReinforcementLocation)
            │     + ReinforcementTextLandFeedbackDescriptor → #18588 → #18601
            │     + ReinforcementTextLandOffset = 5000
            ├ AerialCorridorLocationFeedbackDescriptor → #18584 (GfxAerialCorridorLocation)
            │     + ReinforcementTextAirFeedbackDescriptor → #18590 → #18603
            │     + ReinforcementTextAirOffset = 5000
            ├ MaritimeCorridorLocationFeedbackDescriptor → #18586 (GfxMaritimeCorridorLocation)
            │     + ReinforcementTextSeaFeedbackDescriptor → #18589 → #18602
            │     + ReinforcementTextSeaOffset = 5000
            └ EnemyAerial… → #18585 ; EnemyMaritime… → #18587 ; 5× *Size (25000/35000)
```

三个 label 同值（#18601/#18602/#18603，11 字段，无 TFSName），路径组是唯一的区分线索。

## 6. 怎么用 / 怎么改

### 6.1 查看

```powershell
python core\ndf_explore.py class-objs TCommandementZoneManagerDescriptor   # 只有 #18574
python core\ndf_explore.py object 18574 --depth 1                           # 20 个字段全部值
python core\ndf_explore.py object 18571 --depth 2                           # 阶段管理器 → #18572/#18573 → #18574/#18575
```

- 这是全局对象，不属于单位；编辑器 `/unit` 无入口、`data/editor/project.json` 无此对象。只能从 NDF 工具/直接副本写入。
- 没有一个可以按名字找的入口（#18574 无 EXPR 名、无短名、无 debug 名）；#18571 的 EXPR 名只是上游。

### 6.2 想改什么 → 动哪里

| 目标 | 改哪里 | 注意 |
|---|---|---|
| 只改指挥区的默认区域叠层 | clone TAreaEffect #18580 → g_eff；改 g_eff.MeshMaterial；set #18574.AreaDefaultEffect @g_eff | #18580 共享 3 管理器，不能原地改 |
| 改“受阻区”叠层材质 | #18581 可直接改（入度 1）；或 clone 后重指 #18574.AreaBlockedZoneEffect | 触发条件未证（先看 T-CZONEMGR-03） |
| 改 CommandPoint 标签颜色/字号 | #18595 及其下游 #18606/#18607 等 | 先 clone；共享给三个管理器 |
| 只换一个管理器的 CommandPoint 槽 | 改 #18582.RuseChronoLabelDescriptor → clone label | #18582 私有，但 label 共享 |
| 改陆/空/海增援入口箭头 | clone 对应 Path（#18583/#18584/#18586）改 Color/Width/ArrowLen；重指对应 descriptor 字段 | #18583 共享 3；#18584/#18586 共享 2；VVD/贴图也要 clone |
| 改敌方空/海走廊 | clone #18585/#18587 后重指 | 是否显示未知；不要改共享贴图 #18550 |
| 改增援文本样式 | clone label（#18601/#18602/#18603）+ clone 共享样式（#18611/#18607/#18610/#18609/#18613） | wrapper #18588–#18590 私有，label 共享 |
| 改文字偏移 | #18574.ReinforcementText{Land,Sea,Air}Offset（5000 的 Float） | 已验证 0xBC8810 读取；轴/单位未知 |
| 改尺寸 | #18574 的 5 个 *Size | 消费者未定位，先测 |
| 改代理名 | #18574.AreaManagerProxy（TRAN 55） | 未证语义，不建议 |
| 换整个管理器 | clone #18574 并改 #18572.ZoneManagerDescriptor | 保 20 个字段完整；只改副本 |
| 改数值/倒计时/文案/触发 | 不在本类/本链 | 没有数字、字符串或本地化 key 字段 |

### 6.3 最小写入示例（示意，需在副本 / 统一通道上）

```text
# 只改指挥阶段的默认叠层（各阶段共享的 #18580 不动）
clone TAreaEffect #18580 → g_eff
set g_eff MeshMaterial tran:FX_Fumigene          # 或任何已有 TRAN 名/下标
set #18574 AreaDefaultEffect @g_eff

# 只让指挥阶段的 CommandPoint 槽换成另一套 label 外观
clone TRuseChronoLabelDescriptor #18595 → g_cp
clone TTextStyle #18606 → g_cp_name               # 入度 1，可较安全改
set g_cp_name ColorUp 255,0,255,255
set g_cp TextStyleName @g_cp_name
set #18582 RuseChronoLabelDescriptor @g_cp
```

> 实际写入要用 `core/ndf_build.py` 的 clone/rebuild 或统一实验通道；不要加字段（严格 schema）。所有实验均未执行。

## 7. 坑（精简；完整 17 条见 JSON `pitfalls`）

1. **不是单位模块**：T-34 闭包 0；反向祖先只有 #18571/#18572/#18574；`/unit` 不可达。不要往单位的 Modules 里加。
2. **全库唯一实例、全局效果**：改一个字段就是整个指挥阶段的效果。
3. **严格 schema**：20 个属性全声明、全 1/1；不要加第 21 个属性（没有 `_ShortDatabaseName`/`ClassNameForDebug`/VVD/VisibilityRange 等）。
4. **共享必须 clone**：#18580（3）、#18583（3）、#18584–#18587（2）、所有 label（3）及其下游都共享。直接改会把部署/脚本区一起改。#18581 是唯一 1 入边的叠层对象。
5. **wrapper 私有 ≠ label 私有**：四个 wrapper 各入度 1，但目标 label 各 3 入边；只 clone wrapper 不改 label/下游，样式仍共享。
6. **名字近似陷阱**：`ReinforcementLocationFeedbackDescriptor`（Path，陆上增援路径）≠ `ReinforcementTextLandFeedbackDescriptor`（RuseChrono，3D 文本）；`Aerial/MaritimeCorridor…Descriptor` 是 Path。
7. **Sea/Air 顺序**：声明顺序是 Land→Sea→Air；`0xBC8810` 的类型是 6=Land、7=Air、8=Sea（7 不是 Sea）。
8. **AreaBlockedZoneEffect 只在 command 类**：部署/脚本描述符 schema 没有，别往 #18575/#115036 加。
9. **AreaManagerProxy 是 TRAN，不是指针**：`WorldFloorForIAProxy`（#18574/#18575 共用）；不要写 @id/路径；语义未证。
10. **5 个 *Size 与 2 个 Enemy* path 没在已定位消费者里**：NDF 有值不代表一定使用；先实测。Size 三档：25000/35000/5000 是数值，不是“米”。
11. **3 个 Offset 已确认被 0xBC8810 读取**（+0x50/+0x54/+0x58），值 5000；但单位/轴/锚点未知。看不到变化时先确认标签是否显示。
12. **CommandPointFeedbackDescriptor 不是数值字段**：它只是 #18582→#18595 的标签句柄；收入速率/价格/倒计时都在运行态，不在本类。
13. **三个增援 label 同值**：#18601/#18602/#18603 逐字段全同、无 TFSName；不要指望从数据区分陆/海/空，也不要只改一个 label 就以为只影响一个槽。
14. **top=True 不代表未用**：#18574 top=True 但有 1 入边；#18574 无 EXPR 名、无短名，只能按 id/class-objs 找。
15. **不要与 C++ 的 TCommandManagerModuleDescriptor、TCommandGamePhase、TCommandementZone、TCommandementZoneManager 混**：本类只是静态描述符。
16. **没有编辑器 / 可视化入口**：任何写回要先备份；多人/存档/反作弊影响未知；tests 均 not_run。

## 8. 实验规格（全部 `status: not_run`，由 lead 的统一测试通道执行）

| id | 做什么 | 判读 |
|---|---|---|
| **T-CZONEMGR-01** | 不改 NDF，普通遭遇战停在部署/指挥阶段，录屏记录指挥区叠层、CommandPoint 标签、增援入口箭头/文字。 | 建立基线，确认哪些反馈在指挥阶段可见。 |
| **T-CZONEMGR-02** | clone #18580→g_eff 改为醒目 TRAN 材质，只重指 #18574.AreaDefaultEffect（#18575/#115036 保持原 #18580）。 | 指挥区叠层只在指挥阶段变 → 接线成立；部署/脚本也变 → 共享未隔离。 |
| **T-CZONEMGR-03** | clone #18581→g_block 改材质，重指 #18574.AreaBlockedZoneEffect；在指挥阶段制造被敌方占据/争夺的指挥区。 | 观察该状态下叠层是否切到 blocked 材质，确定 `blocked` 含义。 |
| **T-CZONEMGR-04** | clone #18606/#18607/#18595/#18582 做洋红/红色样式并只挂 #18574 的 CommandPoint 槽。 | CommandPoint 标签变色/显形 → wrapper→label→style 链成立。 |
| **T-CZONEMGR-05** | 分别对 Land(#18583/#18588/#18601)、Air(#18584/#18590/#18603)、Sea(#18586/#18589/#18602) 做 clone+改色/改宽，挂回 #18574。 | 哪条箭头/文本变 → 验证 0xBC8810 的 type 6/7/8 配对；同时发生 → 共享未隔离。 |
| **T-CZONEMGR-06** | 只改 #18574 三个 Offset（5000→0、20000、-5000）。 | 文本相对位置变化 → Offset 语义成立；无变化先查标签是否显示。 |
| **T-CZONEMGR-07** | 只改 #18574 的 5 个 *Size（→0、100000）。 | 任何箭头/范围尺寸变化 → 找到消费者；全无变化 → 记录“当前版本未消费/未触发”。 |
| **T-CZONEMGR-08** | clone #18585/#18587 改成鲜红/大箭头，重指两个 Enemy* 字段；在指挥阶段看敌方走廊何时出现。 | 出现 → 敌方走廊反馈在用；不出现 → 可能未用或需特殊条件。 |
| **T-CZONEMGR-09** | 副本上逐个置空：CommandPointFeedbackDescriptor、AreaDefaultEffect、label 引用、ReinforcementLocation 指向错误类。 | 记录日志/崩溃/该槽消失，得知哪些引用是强制的。 |
| **T-CZONEMGR-10** | clone #18574→g_zm 并改 #18572.ZoneManagerDescriptor→@g_zm；只改 g_zm 的字段。 | 确认指挥阶段走副本、部署阶段仍用 #18575，实现“不改全局”的编辑通道。 |

## 9. 不确定项（完整 13 条见 JSON `open_questions`）

- `AreaBlockedZoneEffect` 的精确触发：是否等于被敌方占据/争夺/攻击，还是别的“blocked”？`FX_Fumigene` 是否就是争夺时叠层？未实机。
- 5 个 `*Size` 到底控制什么、什么单位、为什么海上是 35000 而陆/空是 25000；已定位的消费者没读它们。
- 2 个 `Enemy*` 路径（#18585/#18587）何时显示、是否已不用；0xBC8810 的类型分支没有读。
- `CommandPointFeedbackDescriptor` 显示什么：余额、收入、下一批增援倒计时？文本/数字/本地化都在运行态。
- 三个增援文本标签实际显示什么、何时显示；三者字段值完全相同且被三管理器共享。
- `AreaManagerProxy=WorldFloorForIAProxy` 的消费者/解析路径、与 `TAreaManagerProxy` Lua 绑定的关系、#115036 的 SFX token / #115089 的 Zoom234 的由来。
- Offset/Size 的单位与坐标系；Offset 移动的是哪个轴、锚点是路径起点还是区中心。
- 0xBC8810 的 type 9 及其它类型分支；`[phase+8]` 被传作 this 的 0x960580/0x956F60 属于哪个类型、如何最终影响渲染。
- TCommandementZoneManager 其它非 vtable 方法/消息是否读本描述符；构造时的 `push 2` 是什么。
- 其它 NDF 文件（scenario/mapia、campaign、patch 层）是否还有同类对象；本轮只扫 everything。
- 修改对多人同步/存档/回放/反作弊的影响；是否要新开局或读档才生效。
- NDF 没有 TZoneManagerDescriptor 这个类；本类的 20 个字段在 NDF 是扁平的。若要扩展字段需改 C++（结构 0x5C 已填满）。

## 10. 来源

- [`docs/modules/DEEP_PLAN.md`](../DEEP_PLAN.md) §2–§3；`data/reports/schema_reference.json:5453–5716`；`data/schema/unit_schema/class_schema_all.json:1628`；[`docs/UNIT_SCHEMA.md`](../../UNIT_SCHEMA.md):515–517,594,601；[`docs/NDF_DATA_GRAMMAR.md`](../../NDF_DATA_GRAMMAR.md):54–80。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性 / 16,219 TRAN）+ `core/ndf.py`、`core/ndf_explore.py`；本轮 `%TEMP%` 脚本：`cz_analyze.py`、`cz_rtti2.py`、`cz_vt.py`、`cz_hier2.py`、`cz_dis4.py`、`cz_dis5.py`、`cz_scan18b.py`、`cz_bc8810.py`、`cz_scan_methods.py`、`cz_expr.py`、`cz_summary.py`。
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读 + pefile + capstone 5.0.7 + `archive/shelved/reverse_engineering/re_xrefs.pkl`；关键 VA：0xBC58E0、0xBCA420、0xBB97F0、0xBC9070、0xBC5D00、0xBC8810、0xBC6A80、0xBCC380、0xBCC5D0、0xBC8660、0xBC8F10；`archive/shelved/reverse_engineering/re_rtti.txt:8061,8063–8065,8069,7985,8102,8106,8874,8876`。
- 上游/下游深档：[`TGamePhaseManagerDescriptor.md`](TGamePhaseManagerDescriptor.md)（入口树、vtable+0x28 约定、闭包/共享）、[`TGfxDescriptorRuseChrono.md`](TGfxDescriptorRuseChrono.md)（#18574 的 4 个 wrapper）、[`TRuseChronoLabelDescriptor.md`](TRuseChronoLabelDescriptor.md)（label 共享/内容）、[`TGfxDescriptorPath.md`](TGfxDescriptorPath.md)（#18583–#18587）、[`TAreaEffect.md`](TAreaEffect.md)（#18580/#18581）、[`TViewVariantDescriptor.md`](TViewVariantDescriptor.md)（#18596–#18600）及各自 `.json`。
- `archive/shelved/projects/editor/zh_labels.json:1482`（类“管理器描述符”）、`:225–228`（AreaBlockedZoneEffect 无中文、AreaDefaultEffect=默认效果、AreaManagerProxy=管理器代理、CommandPointFeedbackDescriptor=指挥描述符）；`archive/shelved/bigmek_data/schema/component_audit.json:16481`（旧审计 count 1/sample_ids [18574]）。
- `archive/research/rd_mod-src/development/tools/maps/shoreline_scenario.py:28–41,86–128`（场景的 ReinforcementLocation / AerialCorridor 条目与起止点；只作条目类型背景，不是本类字段级文档）。
- 社区机制背景（非字段级）：[Wargame Red Dragon 官方 · Command zones](https://www.wargame-rd.com/en/rd-gameplay-command.html)、[Wargame Wiki · Zones](https://wargame.fandom.com/wiki/Zones)、Wikipedia: Wargame: Red Dragon。Web 搜索 2026-12-22 查过 `TCommandementZoneManagerDescriptor` / `AreaBlockedZoneEffect` / `CommandPointFeedbackDescriptor` / `ReinforcementTextLandFeedbackDescriptor` / `WorldFloorForIAProxy` / corridor feedback 等 → 无类名/字段级社区资料，只找到机制说明。
- `data/editor/project.json`（0 命中）；`core/deep_clone.py` CLONE_CLASSES（不含本类）；`data/reports/vfs_index.json` 等。
