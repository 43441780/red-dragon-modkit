# TPathAndArrowSizeMultiplierHelper 深度档案（batch41）

> 2026-12-22 · 子 Agent `deep-sizehelper` · 数据为 `data/ndf/everything.ndfbin` 全量只读重算，EXE 为 `data/orig/WarGame3.exe.orig` 只读静态反汇编 · 所有 tests 均为 `not_run`。
> 任务：tree `tree-e9f89db125b1e7f9` · task `deep-375`。

**一句话**：TPathAndArrowSizeMultiplierHelper（路径与箭头尺寸倍率辅助）是全库**唯一实例 `#18551`** 的 2 字段「缩放参数袋」：`LineSizeMultiplierParam=(0.3, 7.0, 16000.0)` + `HelperVisibility → THelperVisibility #18559`。EXE 把它读成 `clamp((camZ − 点z)/16000, 0.3, 7.0)` 的**随镜头高度倍率**；13 条 `TGfxDescriptorPath` + 4 个 `TGfxDescriptorPathZonePortee` 的 `SizeMultiplierHelper` 全部指向它。

| 项 | 值 |
|---|---|
| class | `TPathAndArrowSizeMultiplierHelper`（NDF classes 索引 **51**） |
| title_zh | 路径与箭头尺寸倍率辅助 |
| status / confidence | `needs_test` / `确定`（数据、类型、偏移、公式=确定；实机画面未测） |
| NDF 实例 | **1**：`#18551`，`top=True`，OBJE chunk offset `1255459` |
| 声明字段 / 填充 | **2 / 2**（`LineSizeMultiplierParam`、`HelperVisibility`） |
| 直接入边 / 出边 | **17 / 1**（17 条全是 `SizeMultiplierHelper`；1 条出边 `HelperVisibility → #18559`） |
| 正向闭包 | **2 个对象 / 2 个类**：`TPathAndArrowSizeMultiplierHelper #18551 → THelperVisibility #18559` |
| 反向闭包 | **31 个对象 / 16 个类**，最大深度 4，内部边 47，入度-0 根 **7** 个 |
| 在 T-34-85M `#19914` 里？ | **否**（BFS 295 对象不含它；反向闭包无任何单位/模块类） |
| ClassNameForDebug / `_ShortDatabaseName` | 无 / 无 |
| EXE 运行时对象大小 | **0x1C B**，NDF 只序列化 2 个字段（+0xC 向量 12 B、+0x18 指针 4 B） |
| EXE 倍率读取点 | **3 个**（`0x99BE50` 1 个 caller、`0x99BED0` 2 个 caller） |

## 1. 它是什么（schema + EXE 读法）

TPathAndArrowSizeMultiplierHelper 是**路径/箭头几何随镜头相对高度缩放**用的共享参数对象，不是绘制器、不是单位模块、不是可见性判定器。全库只有 `#18551` 一个实例、2 个声明字段：

```
#18551 TPathAndArrowSizeMultiplierHelper  (top=True; no _ShortDatabaseName / no ClassNameForDebug)
   LineSizeMultiplierParam   Vector          (0.30000001192092896, 7.0, 16000.0)
   HelperVisibility          ObjectReference (18559, 54)  -> THelperVisibility #18559
                                    └ World=TRAN[0] $; Camera=TRAN[3] DefaultWorld; RangeList=TRAN[53] UILayer_3D_Label
```

### 1.1 已证公式（EXE 0x99BE50 / 0x99BED0）

两个函数是同一段公式的两个入口：`0x99BE50` 收**点结构指针**、取 `[arg+8]` 作 z；`0x99BED0` 收**float z**（x87 栈返回 float）。

```
this = TPathAndArrowSizeMultiplierHelper*  (ecx)
cam  = 0x7176D0(this->HelperVisibility)        ; 取当前相机（ecx = HelperVisibility）
t    = (cam->+0x190 - point_z) / this->LineSizeMultiplierParam.z    ; [+0x14] = 16000
if t <= this->LineSizeMultiplierParam.x: t = x                      ; [+0xC]  = 0.3   （下界）
t    = min(t, this->LineSizeMultiplierParam.y)                      ; [+0x10] = 7.0   （上界）
return t
```

- 读序在 `0x99BE50`：`0x99BE62 mov ecx,[esi+0x18]` → `0x99BE65 call 0x7176D0` → 读返回对象 `+0x188/+0x18C/+0x190` 三个 float（`unpcklps` + `shufps 0xAA` **取 `+0x190` 作为 z**）→ `0x99BE97 subss xmm3,[esp+8]` → `0x99BE9D movss xmm0,[esi+0xC]` → `0x99BEA2 divss xmm3,[esi+0x14]` → `comiss`/`ja` 取大 → `0x99BEAF movss xmm1,[esi+0x10]` → `minss` → `fld` 返回。`0x99BED0` 同体，仅用 `[esp+8]` 取 float z。
- `0x7176D0`（**不是** vtable 方法；`re_xrefs` 只有 2 个 caller = `0x99BE65`、`0x99BED6`）：`call [0x1921334]`，与 `0x52AF00` 的返回值比较；相等取 `[edi+0x2C]`，否则取 `[edi+0x28]`。这两个是 `THelperVisibility` 的**相机缓存**（+0x28 是 `Camera` 字段本身，+0x2C 是 0x71A4C0 经 0x59DF50 从 Camera 刷出的缓存；见 THelperVisibility 深档）。被选中的对象的 `+0x188/+0x18C/+0x190` 被另一独立函数 `0x717700` 以 vec3 形式拷出，支持「相机位置 x/y/z」的判读。
- 数值后果：高度差 `camZ − pointZ` ≤ **4800** → 0.3；= **16000** → 1.0；≥ **112000** → 7.0（封顶）。允许 `camZ < pointZ` 得负值 → 落到下界 0.3（不会变 0）。

### 1.2 倍率之后：0x969C30（箭头长上限）

倍率返回后都被送进 `0x969C30(ecx=descriptor, float len, float mult)`；它恰好只有 3 个 caller，与倍率函数的 3 个 caller 一一对应：

```
ratio = descriptor->AutoScaleArrowPathRatio   ; +0x80
arrow = descriptor->ArrowLength               ; +0x60
if len <= 0 or ratio == 0 or arrow <= 0: return 1.0
if arrow * mult / len <= ratio: return 1.0
return ratio * len / (arrow * mult)           ; 压回“箭头长 ≤ 线长 × ratio”的上限
```

也就是说 `mult` 放大/缩小的是以 `ArrowLength` 为基准的**箭头尺寸期望值**，但超过“线长 × AutoScaleArrowPathRatio”的上限时会被按比例截断（`AutoScaleArrowPathRatio==0` 时 0x969C30 直接返回 1.0，倍率在这里被短路）。`0x97E4A0` 回去后还把返回系数再乘 `[this+0x84]`（TGfxInstancePath 构造默认 1.0）。**是否也直接缩放路径线宽**（`Width`）没有在 3 个读点里看到；不要仅凭类名断言“线宽已证”。

### 1.3 三个运行时读取点（re_xrefs 全量，无其它）

| # | caller 位置 | 所属 / 入口 | 调用 | 入参 | 之后的 0x969C30 |
|---:|---|---|---|---|---|
| 1 | `0x97E62C` | `TGfxInstancePath` vtable `0x1992B58` slot25 = `0x97DE80` → `0x97E4A0`（`0x97E08A` call）；`0x97E51A` 把 descriptor `[esi+0x28]` 存 `[ebp-0x68]`，`0x97E623` `mov ecx,[ecx+0x58]` | `call 0x99BE50` | 点结构指针（`[arg+8]`=z） | `0x97E64F` |
| 2 | `0x997B57` | `TPathShapeCommandLine` vtable `0x1993E48` slot2 = `0x997A90`；`0x997B3F` `edi=[arg2+0x28]`=descriptor，`0x997B4F` `mov ecx,[edi+0x58]` | `call 0x99BED0` | float z | `0x997B7B` |
| 3 | `0x997F8E` | `TPathShapeCommandParabolicMultiplier` vtable `0x1993E68` slot2 = `0x997EA0`；`0x997EC2` `esi=[ecx+0x28]`=descriptor，`0x997F86` `mov ecx,[esi+0x58]` | `call 0x99BED0` | float z | `0x997FB2` |

- 另外 4 个 `IPathShapeCommand` 子类（`TPathShapeCommandParabolic 0x997DA0`、`PointList 0x998050`、`AirToFloor 0x997950`、`FloorToAir 0x9979F0`）**不调用**倍率函数。
- `re_xrefs`：`0x99BE50` 仅 1 caller（`0x97E62C`）；`0x99BED0` 仅 2 caller（`0x997B57`、`0x997F8E`）；`0x969C30` 仅 3 caller（`0x97E64F`、`0x997B7B`、`0x997FB2`）。逐条筛过全 `.text` 的 `[reg+0x58]` 读（1194 条候选），没有发现别的内联同款 clamp。
- `THelperVisibility` 的可见性谓词 `0x71D190` 仍**只有** `0xA98E61` 一个 caller（TWorldConstantes 标签路径），本链**没有**调用它 → `HelperVisibility` 在这里的用途只是「拿当前相机高度」，不是布尔可见性开关。

### 1.4 它不是什么（近名 / 近形陷阱）

| 对象 | 区别 |
|---|---|
| `THelperVisibility #18559` | 本类 `HelperVisibility` 指过去的 3 字段（World/Camera/RangeList）可见性上下文；本链只借它取相机，不调用它的 `0x71D190` 投影谓词。 |
| `TGfxDescriptorPath` / `TGfxDescriptorPathZonePortee` | 它们**没有** `LineSizeMultiplierParam`；只有 `SizeMultiplierHelper: ObjectReference → #18551` 一跳。它们才是路径/圈的可见样式描述符。 |
| `TPathShapeCommandLine` / `TPathShapeCommandParabolicMultiplier` | 运行时路径分段绘制类（`IPathShapeCommand` 子类）；本类只是被它们经 descriptor+0x58 读取的参数袋。 |
| `TGFXArrowShape*` / `TArrowDescription` / `TArrowDescription*` | 箭头网格/箭头描述符（EXE 有 `TArrowDescription`，NDF 0 实例）；本类不画箭头、不存箭头几何。 |
| `TBaseUniteConstantes #18529` | 拥有 `GfxChemin #18542`、`GfxCheminGhost #18543`、4 个 `GfxCercle*` 的全局常量根；它的正向闭包 41 对象里含 #18551。是上游而不是本类同义。 |

## 2. 唯一实例与全部声明属性

`TPathAndArrowSizeMultiplierHelper` 在 NDF 中只声明 2 个属性（property id **317/318**，对象原始顺序即此），恰好 1 个对象、2/2 全填、无额外字段：

| # | 字段 | prop_id | NDF 类型 | 实例值 | 原生类型 / 偏移 | 属性 vtable / RTTI |
|---:|---|---:|---|---|---|---|
| 1 | `LineSizeMultiplierParam` | 317 | `Vector`（0x0B） | `(0.30000001192092896, 7.0, 16000.0)` | `EugVector<float,3>` / **+0x0C**（12 B） | `0x194F1DC` = `TPropertyFastAndDumbReadWriteField<EugVector<float,3>>` |
| 2 | `HelperVisibility` | 318 | `ObjectReference`（0xBB…） | `(18559, 54)` → `THelperVisibility #18559` | `THelperVisibility*` / **+0x18**（4 B） | `0x19948E0` = `TPropertyFastAndDumbReadWriteField<THelperVisibility*>` |

### 2.1 LineSizeMultiplierParam — `(下限, 上限, 分母)`

- 唯一值：`(0.30000001192092896, 7.0, 16000.0)`；float32 bits `0x3E99999A` / `0x40E00000` / `0x467A0000`。
- 公式中：`x=[+0xC]=0.3` 是**下界**（`comiss t,x; ja` 保留大者），`y=[+0x10]=7.0` 是**上界**（`minss`），`z=[+0x14]=16000` 是**除法分母**。它**不是** 3 个并列乘数、不是颜色、不是半径、不是距离阈值。
- 改法：表编辑器 row 18551 的编辑文本为 JSON `{"$vec":[0.3,7.0,16000.0]}`（`core/unit_model.py:355` 的 Vector 检查只接受含 `$vec` 的 dict；`table_store.py:155-156` 以 `$vec` 展示）。`core/ndf_edit.py` 的 `NdfEditor.set_scalar` **不支持 Vector**（会 `TypeError`）。
- 调参直观：`z` 减半 → 同高度下 t 翻倍；`x=y=1` → 恒 1 倍（关闭缩放）；`x=y=7` → 恒 7 倍；`AutoScaleArrowPathRatio=0` 会让 0x969C30 直接返回 1.0（但那个字段在 descriptor 上，不在本类，且会连带改变原有自适应行为）。
- 单位：游戏世界坐标的 z（未换算为米）。17 个描述符全部共享这一个三元组，没有逐项值。
- 缺省/零值：构造函数把 +0xC..+0x18 清零；若字段缺失（严格 schema 下不会）则向量为 (0,0,0) → `z=0` 除零后 clamp 到 y=0，倍率为 0。**不要把 0 当作"无效果"**。

### 2.2 HelperVisibility — → THelperVisibility #18559

- 唯一值：`ObjectReference (18559, 54)` = `THelperVisibility #18559`（`World=TRAN[0] $`、`Camera=TRAN[3] DefaultWorld`、`RangeList=TRAN[53] UILayer_3D_Label`；详见 THelperVisibility 档案）。
- 本链的用法：3 个倍率读点都做 `mov ecx,[helper+0x18]` → `0x7176D0`；后者在 `[THelperVisibility+0x2C]`（相机缓存）与 `[+0x28]`（Camera 字段）中选一个返回 → 读 `+0x190` 得 camZ。**本条链上看不到 World/RangeList 被读取**；不要把它当成“可见性总开关”。
- 共享：`#18559` 有 5 条直接入边 = `#18551`、`TWorldConstantes #115029`、`TWorldInterface #115030`、`TDynamicPathDrawerDescriptor #115039`、`TPathGroupManager #115102`。改 `#18559` 会波及这 5 家，不只是本 helper。
- 改法：默认别动。要给一条路径单独换 helper：`clone #18559→hv1`（若还要独立相机）、`clone #18551→g_size`；`g_size.HelperVisibility=@hv1`；目标描述符 `SizeMultiplierHelper=@g_size`。
- **不能置空**：`0x99BE62`/`0x99BED3` 直接读 `[esi+0x18]` 交 `0x7176D0`；3 个读点对 `[descriptor+0x58]` 也没有空检查（`0x997B4F`→`call 0x99BED0` 等）→ 静态推断空指针会崩。

### 2.3 运行时对象布局（NDF 不可写部分）

- 类元数据 `[0x202DBB8]`：`push 0x1993DC4`（类名）、工厂 `0x99D6A0`、大小 `0x1C`、父类元数据 `[0x2011CD4]` → `0x54F140`。构造 `0x994610` 写 vtable `0x1993D9C`，调 `0x550380`（基类构造），`test al,1` 后经 `0x55DCC0` 入注册表。
- 工厂 `0x99D6A0`：`push 0x1C` → `0x556F90`（`ecx=[0x202DBB8]`）分配 0x1C 字节；写 vtable；清零 `[esi+0xC]`、`[esi+0x10]`、`[esi+0x14]`、`[esi+0x18]`。大小 0x1C 正好 = 4（vtable/头部）+ 8（基类计数/标志）+ 12（向量）+ 4（指针）。
- 无第二个子对象 vtable；vtable `0x1993D9C` 共 10 个槽：`0x994610,0x5690B0,0x9640E0,0x557690,0x55AB50,0x55AC80,0x530B30,0x55D190,0x55D5D0,0x563B90`。其中 slot2 `0x9640E0` = `mov eax,[0x202DBB8]; ret`（类属性表 getter）。没有专属的“计算倍率”虚方法——倍率是 `0x99BE50`/`0x99BED0` 两个非虚成员函数直接按字段偏移读。
- 字段注册函数 `0x9A04C0`：`LineSizeMultiplierParam` 走 `0x544C60`（size 0xC）→ `0x5658A0`；`HelperVisibility` 走 `0x98E620`（size 0x18）→ `0x5658A0`。两个工厂都把 `[prop+0xC]` 设为 arg3−arg2（0xC / 0x18）即原生字段偏移，与构造清零区间互证。

### 2.4 数值阈值（按唯一值 0.3 / 7.0 / 16000）

| camZ − pointZ | 倍率 |
|---:|---:|
| ≤ 4,800 | 0.300 |
| 8,000 | 0.500 |
| 16,000 | 1.000 |
| 48,000 | 3.000 |
| 112,000 | 7.000（封顶） |
| > 112,000 | 7.000 |

## 3. 引用关系（17 条入边 / 1 条出边）

### 3.1 直接入边：17 条，全部名为 `SizeMultiplierHelper`

| 源 id | 源类 | `_ShortDatabaseName` | 字段 |
|---:|---|---|---|
| 18539 | `TGfxDescriptorPathZonePortee` | `GfxCercleZoneVision` | `SizeMultiplierHelper` |
| 18540 | `TGfxDescriptorPathZonePortee` | `GfxCercleCheminPorteeMax` | `SizeMultiplierHelper` |
| 18541 | `TGfxDescriptorPathZonePortee` | `GfxCercleCheminPorteeMaxRaytrace` | `SizeMultiplierHelper` |
| 18542 | `TGfxDescriptorPath` | `GfxChemin` | `SizeMultiplierHelper` |
| 18543 | `TGfxDescriptorPath` | `GfxCheminGhost` | `SizeMultiplierHelper` |
| 18546 | `TGfxDescriptorPathZonePortee` | `GfxCercleDispersion` | `SizeMultiplierHelper` |
| 18583 | `TGfxDescriptorPath` | `GfxReinforcementLocation` | `SizeMultiplierHelper` |
| 18584 | `TGfxDescriptorPath` | `GfxAerialCorridorLocation` | `SizeMultiplierHelper` |
| 18585 | `TGfxDescriptorPath` | `EnemyGfxAerialCorridorLocation` | `SizeMultiplierHelper` |
| 18586 | `TGfxDescriptorPath` | `GfxMaritimeCorridorLocation` | `SizeMultiplierHelper` |
| 18587 | `TGfxDescriptorPath` | `EnemyGfxMaritimeCorridorLocation` | `SizeMultiplierHelper` |
| 113502 | `TGfxDescriptorPath` | `GfxReinforcementPath` | `SizeMultiplierHelper` |
| 113505 | `TGfxDescriptorPath` | `GfxAirplaneMissionPath` | `SizeMultiplierHelper` |
| 115046 | `TGfxDescriptorPath` | `GfxCheminDirectValidationOrdre_PathDescriptor` | `SizeMultiplierHelper` |
| 115093 | `TGfxDescriptorPath` | `GfxCheminDirectValidationOrdreAttack_PathDescriptor` | `SizeMultiplierHelper` |
| 115095 | `TGfxDescriptorPath` | `GfxCheminDirectValidationOrdreMoveAvion_PathDescriptor` | `SizeMultiplierHelper` |
| 115097 | `TGfxDescriptorPath` | `GfxCheminDirectValidationOrdreAttackAvion_PathDescriptor` | `SizeMultiplierHelper` |

- 全部是直接 `ObjectReference` 字段（无 List / MapList / Map / Vector 内引用）；17 个字段名全是 `SizeMultiplierHelper`。
- `#18551` 是 `top=True` 但**不是入度 0 根**；其 17 条入边里 3 条来自零入边孤儿路径 `#115093/#115095/#115097`。

### 3.2 出边与正向闭包

- 唯一 ObjectReference 出边：`HelperVisibility → #18559`（class 54 `THelperVisibility`）。
- 正向闭包（含自身）= **2 个对象 / 2 个类**：`TPathAndArrowSizeMultiplierHelper #18551`、`THelperVisibility #18559`。`#18559` 自身 0 条 ObjectReference 出边（3 个 TRAN 不算对象边）。
- 其它两个 NDF 值都是标量向量，不构成边。

### 3.3 反向闭包、根与上游

反向可达（沿入边，含自身）**31 个对象 / 16 个类**；深度 0→4 直方图 `{0:1, 1:17, 2:7, 3:4, 4:2}`，内部边 47。按类计数：`TGfxDescriptorPath` 13、`TGfxDescriptorPathZonePortee` 4、`TPathAndArrowSizeMultiplierHelper` 1、`TBaseUniteConstantes` 1、`TGamePhaseManagerDescriptor` 1、`TWargameGamePhaseDescriptor` 1、`TDeploiementGamePhaseDescriptor` 1、`TCommandementZoneManagerDescriptor` 1、`TDeploiementZoneManagerDescriptor` 1、`TCurrentSelectionFeedbackManager` 1、`TCurrentProductionFeedbackManager` 1、`TScriptZoneManagerDescriptor` 1、`TWorldInterface` 1、`TPathDrawingManager` 1、`TDynamicPathDrawerDescriptor` 1、`TPathGroupManager` 1。

| 深度 | 对象（类） |
|---:|---|
| 0 | 18551 `TPathAndArrowSizeMultiplierHelper` |
| 1 | 17 个描述符：18539/18540/18541/18546（ZonePortee）；18542/18543/18583/18584/18585/18586/18587/113502/113505/115046/115093/115095/115097（Path） |
| 2 | 18529 `TBaseUniteConstantes`、18574 `TCommandementZoneManagerDescriptor`、18575 `TDeploiementZoneManagerDescriptor`、115034 `TCurrentSelectionFeedbackManager`、115035 `TCurrentProductionFeedbackManager`、115036 `TScriptZoneManagerDescriptor`、115039 `TDynamicPathDrawerDescriptor` |
| 3 | 18572 `TWargameGamePhaseDescriptor`、18573 `TDeploiementGamePhaseDescriptor`、115030 `TWorldInterface`、115032 `TPathDrawingManager` |
| 4 | 18571 `TGamePhaseManagerDescriptor`、115102 `TPathGroupManager` |

**入度-0 的根（7 个，闭包内无入边）**：

| 根 id | 类 | 到 #18551 的路线（主要） |
|---:|---|---|
| 18529 | `TBaseUniteConstantes` | `GfxChemin #18542/GfxCheminGhost #18543`、4 个 `GfxCercle* #18539/#18540/#18541/#18546` → `SizeMultiplierHelper → #18551` |
| 18571 | `TGamePhaseManagerDescriptor` | `#18571 → #18572/#18573 → #18574/#18575 → 5 个 …Location feedback #18583..#18587 → #18551`（深度 4，最长） |
| 115030 | `TWorldInterface` | `SelectionFeedbackManager #115034 → SpawnLocationFeedback #113505 → #18551`（另 `PathDrawingManager → … → #115039 → GfxPath #115046 → #18551`） |
| 115102 | `TPathGroupManager` | `PathDrawingManager #115032 → PathDrawerBank[…] #115039 → GfxPath #115046 → #18551` |
| 115093 | `TGfxDescriptorPath` | 零入边孤儿；`SizeMultiplierHelper → #18551` |
| 115095 | `TGfxDescriptorPath` | 同上 |
| 115097 | `TGfxDescriptorPath` | 同上 |

**上游关系（节选）**：

```
TBaseUniteConstantes #18529
  ├─ GfxChemin / GfxCheminGhost (#18542/#18543) ─ SizeMultiplierHelper → #18551
  └─ 4 个 GfxCercle* (#18539/#18540/#18541/#18546) ─ SizeMultiplierHelper → #18551
TGamePhaseManagerDescriptor #18571
  └ GamePhaseDescriptorList → #18572/#18573 → #18574/#18575 → 5 feedback (#18583..#18587) ─→ #18551
TScriptZoneManagerDescriptor #115036 ─ 5 feedback (#18583..#18587) ─→ #18551
TCurrentSelectionFeedbackManager #115034 ─ SpawnLocationFeedback → #113505 ─→ #18551
TCurrentProductionFeedbackManager #115035 ─ SpawnLocationFeedback → #113502 ─→ #18551
TWorldInterface #115030
  ├─ SelectionFeedbackManager → #115034 → #113505 ─→ #18551
  ├─ ProductionFeedbackManager → #115035 → #113502 ─→ #18551
  ├─ ScriptZoneManagerDescriptor → #115036 → #18583..#18587 ─→ #18551
  ├─ PathDrawingManager → #115032 → PathDrawerBank['direct_path_order'] → #115039
  │      └ GfxPath → #115046 ─ SizeMultiplierHelper → #18551
  └─ HelperVisibility ──────────────────────────────→ #18559（不经 #18551）
TPathGroupManager #115102
  ├─ PathDrawingManager → #115032 → #115039 → GfxPath → #115046 → #18551
  └─ HelperVisibility ──────────────────────────────→ #18559
```

注意：`TWorldConstantes #115029` **不在** #18551 的反向闭包里（它只直接 `HelperVisibility → #18559`，不经过 #18551）。所以 #18551 的反向闭包 31 对象 / 16 类比 #18559 的 33 对象 / 18 类正好少 `THelperVisibility` 自身和 `TWorldConstantes`。

### 3.4 不在单位链上 / 与 T-34 的关系

- `Unit_T34_85M #19914` 的 BFS（含自身）**295** 个对象，不含 `#18551` 也不含 `#18559`。
- 反向闭包（31 对象 / 16 类）中没有 `TUniteAuSolDescriptor`、`TUniteDescriptor`、`TUniteDescriptorBarycentre` 或任何模块类。
- 它不是 `TApparenceModelModuleDescriptor` 或任何单位外观模块的下游；`/unit` 对象页从 T-34 看不到它；`data/editor/project.json` 0 命中；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类，也不含 `TGfxDescriptorPath`/`TGfxDescriptorPathZonePortee` 等下游。
- **但**：`TBaseUniteConstantes #18529` 的 `GfxChemin #18542` 等是全局路径样式（与具体单位无关），T-34 下命令时若走这条渲染链，就会间接受 `#18551` 数值影响——这不在单位对象图的闭包里，别因为“T-34 BFS 没有”就认为改它不影响单位画面。

## 4. EXE 只读反汇编证据

> `data/orig/WarGame3.exe.orig`：30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`。以下为只读静态分析（PE + capstone + RTTI + re_xrefs），未运行游戏。

### 4.1 RTTI、继承、vtable

- `re_rtti.txt:6006`：`.?AVTPathAndArrowSizeMultiplierHelper@Eugen@@` @ VA `0x1E96B98` → TypeDescriptor `0x1E96B90`；`re_rtti.txt:5726–5729` 是 4 条 `TPropertyTraits<…TPathAndArrowSizeMultiplierHelper…>`，`5813` 是 `TPropertyFastAndDumbReadWriteField<refptr<TPathAndArrowSizeMultiplierHelper>>`。
- COL `0x1B89450`（pTD `0x1E96B90`，pCHD `0x1B89464`）→ 主 vtable `0x1993D9C`，10 个方法槽（`0x994610,0x5690B0,0x9640E0,0x557690,0x55AB50,0x55AC80,0x530B30,0x55D190,0x55D5D0,0x563B90`）。**只有一个 vtable**（THelperVisibility 有主/次两个）。
- 继承（CHD 的 BaseClassArray）：`TPathAndArrowSizeMultiplierHelper → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。
- 类元数据注册：`0x9989C3` push `0x1993DC4`（类名串；另有 0x1993DD1 同串）… `0x99D6A0`（工厂）、`0x1C`（size）、`[0x2011CD4]`（父类元数据）→ `0x54F140` → `[0x202DBB8]`。vtable slot2 `0x9640E0` = `mov eax,[0x202DBB8]; ret`。

### 4.2 字段注册（0x9A04C0，两字段）

| NDF 字段 | 属性工厂 | 名字串 VA | 大小 arg | 原生偏移 | 属性 vtable | 属性 RTTI |
|---|---|---|---:|---:|---:|---|
| `LineSizeMultiplierParam` | `0x544C60` | `0x1993DE8` | 0xC | **+0x0C** | `0x194F1DC` | `TPropertyFastAndDumbReadWriteField<EugVector<float,3>>` |
| `HelperVisibility` | `0x98E620` | `0x1993E00` | 0x18 | **+0x18** | `0x19948E0` | `TPropertyFastAndDumbReadWriteField<THelperVisibility*>` |

```
0x9A04C0  push esi; mov esi,[0x202DBB8]
   push 0xC;  push 0; push 0x1993DE8; call 0x544C60; add esp,0xC; mov ecx,esi; push eax; call 0x5658A0
   push 0x18; push 0; push 0x1993E00; call 0x98E620; add esp,0xC; mov ecx,esi; push eax; call 0x5658A0
```

两个工厂都在 `[prop+0xC] = arg3 − arg2`，得到 0xC（向量起点）与 0x18（HelperVisibility 指针）——与构造 `0x99D6A0` 清零 `[+0xC..+0x18]`、读取点的 `[helper+0xC..0x14]`、`[helper+0x18]` 相互印证。两者都不是 refptr 属性：`LineSizeMultiplierParam` 是值内嵌的 `EugVector<float,3>`，`HelperVisibility` 是裸 `THelperVisibility*`（PAV）属性。

### 4.3 调用链（完整）

```
[1] TGfxInstancePath vtable 0x1992B58, slot25 (+0x64) = 0x97DE80
      0x97E08A  call 0x97E4A0   (ecx=this; esi=this; 0x97E51A: ecx=[esi+0x28]=descriptor → [ebp-0x68])
      0x97E5AA  test byte [ecx+0x10],0x20 ...
      0x97E623  mov ecx,[ecx+0x58]      ; descriptor->SizeMultiplierHelper
      0x97E62C  call 0x99BE50           ; arg = 点结构指针 (z=[arg+8])
      0x97E64F  call 0x969C30           ; (ecx=descriptor, len, mult)
      0x97E654  fmul [esi+0x84]         ; * 运行实例默认 1.0
[2] TPathShapeCommandLine vtable 0x1993E48, slot2 (+0x08) = 0x997A90
      0x997B3F  mov edi,[arg2+0x28]     ; descriptor
      0x997B4F  mov ecx,[edi+0x58]
      0x997B57  call 0x99BED0           ; arg = float z
      0x997B7B  call 0x969C30
[3] TPathShapeCommandParabolicMultiplier vtable 0x1993E68, slot2 (+0x08) = 0x997EA0
      0x997EC2  mov esi,[ecx+0x28]      ; descriptor
      0x997F86  mov ecx,[esi+0x58]
      0x997F8E  call 0x99BED0
      0x997FB2  call 0x969C30
```

- `0x99BE50`（1 caller）和 `0x99BED0`（2 callers）的 `re_xrefs` 完整计数；`0x969C30` 的 3 个 caller 正好是三个读点之后。
- `0x7176D0` 的 2 个 caller = `0x99BE65`（在 `0x99BE50` 里）、`0x99BED6`（在 `0x99BED0` 里）；其返回相机对象读取 +0x188/+0x18C/+0x190。`0x717700`（另一函数，caller 0x9E13C0）把同样三 float 按 vec3 复制，支持“相机位置”的判断。
- `0x969C30`：3 个 caller (`0x97E64F`/`0x997B7B`/`0x997FB2`)；读 `[ecx+0x80]`（AutoScaleArrowPathRatio）、`[ecx+0x60]`（ArrowLength）；公式见 §1.2。它也解释了为何 17 个描述符全部填入 `SizeMultiplierHelper`（缺它读点即空）。
- 未定位/不存在：本类没有专属倍率虚方法；`0x71D190`（THelperVisibility 的投影可见性谓词）唯一 caller 仍是 `0xA98E61`，本链不调用；除上述 3 个调用点外没有任何代码使用 `0x99BE50/0x99BED0/0x969C30`。

### 4.4 已证 vs 未证

| 已证（只读数据 + 静态反汇编） | 未证（需 T-SIZE-* / 实机） |
|---|---|
| class 51、1 实例 #18551、2 声明属性 2/2 填满；无 debug 名/短名；无继承。 | 3 个 float 在实机画面中的视觉后果与精确覆盖率（线宽是否也变）。 |
| 17 条直接入边全为 `SizeMultiplierHelper`（13 Path + 4 ZonePortee）；1 条出边到 #18559；反向闭包 31/16、正向闭包 2/2；T-34 不可达。 | 实机是否有其它隐藏读点（未被静态扫描到的间接/脚本/未扫描函数）；clone #18551 是否被运行时接受（T-SIZE-01）。 |
| 字段属性类型：`EugVector<float,3>`、`THelperVisibility*`；偏移 +0xC/+0x18；对象 0x1C B。 | “相机是否就是游戏默认相机、其 +0x190 是否世界 z”的符号确认（静态特征强，但无 PDB）。 |
| `0x99BE50/0x99BED0` 的 clamp 公式；`0x7176D0` 的相机来源；3 个 caller；`0x969C30` 的 ArrowLength/AutoScaleArrowPathRatio 计算。 | `LineSizeMultiplierParam` 第三项的单位；`World`/`RangeList` 在本链未读是否为真（需 T-SIZE-06）；`AutoScaleArrowPathRatio==0` 的实测短路。 |
| 绝无 0x09 TRAN/IMPR 字段（Vector+OREF），不受 E-001/E-004 影响。 | 其它 NDF 包、热更层、其它 EXE 版本（rd_mod 的 hash 不同）未扫。 |

## 5. 怎么用 / 怎么改

### 5.1 定位

1. 按 id：`python core/ndf_explore.py object 18551 --depth 2`（无 ClassNameForDebug，不能按名）；或 `core/ndf.py data/ndf/everything.ndfbin objects TPathAndArrowSizeMultiplierHelper`。
2. 按类：`data/modules/deep` 表；表编辑器 row `#18551`；它的两个值见 §2。
3. 从根进入（面包屑）：
   - `TBaseUniteConstantes #18529 › GfxChemin #18542 › SizeMultiplierHelper #18551`
   - `TBaseUniteConstantes #18529 › GfxCercleZoneVision #18539 › SizeMultiplierHelper #18551`
   - `TWorldInterface #115030 › PathDrawingManager #115032 › PathDrawerBank['direct_path_order'] #115039 › GfxPath #115046 › SizeMultiplierHelper #18551`
   - `TGamePhaseManagerDescriptor #18571 › GamePhaseDescriptorList #18572 › ZoneManagerDescriptor #18574 › … #18583 › SizeMultiplierHelper #18551`
4. `data/editor/project.json` 0 命中；`/unit` 看不到（从 T-34 的图进不去）；需表编辑器/手工对象编辑。

### 5.2 改哪里（目标 → 动作）

| 目标 | 操作 | 注意 |
|---|---|---|
| **全局**改路径/箭头缩放 | 就地改 `#18551.LineSizeMultiplierParam`：`{"$vec":[x,y,z]}` | 影响 13 条 Path + 4 个 ZonePortee + 所有走 3 个消费点的路径样式；改前备份。公式 `clamp((camZ−z)/z,x,y)`。 |
| 只让**一条路径/一个圈**用不同倍率 | ① clone `#18551`→`g_size`；② 把该描述符的 `SizeMultiplierHelper` 由 `#18551` 改指 `g_size`；③ 其余 16 条不动 | clone 不改变数值；必须改引用指针才有用。`core/deep_clone.py` 的 CLONE_CLASSES 不含本类，需要手工 clone。 |
| 只换**相机来源**（改 World/Camera/RangeList 之类） | ① clone `#18559`→`g_hv` 并改它的三个 TRAN；② clone `#18551`→`g_size`，`g_size.HelperVisibility → g_hv`；③ 目标描述符的 `SizeMultiplierHelper → g_size` | 不要直接改共享 `#18559`（另有 4 家消费者）；本链只从 `#18559` 取相机，改 World/RangeList 大概率无感（未测）。 |
| 关闭倍率 | 设 `LineSizeMultiplierParam` 为 `(1,1,16000)`（恒 1 倍）；或在目标 descriptor 上设 `AutoScaleArrowPathRatio=0`（0x969C30 返回 1.0） | 后者是 descriptor 字段，影响 0x969C30 的自动缩放；请勿在不了解原行为时改。 |
| 调“放大更快/更慢” | 减小/增大 `z`（16000）；或改上下界 | z 减半→同高度倍率翻倍；x=下限 y=上限，注意 y≥x。 |
| 改全局路径的辅助可见性 | 通常不该动 `#18551.HelperVisibility`；改 `#115039.HelperVisibility` 等是别的消费者的专门字段 | 受 THelperVisibility 档约束；不要混淆 `HelperVisibility` 与 `VisibilityRange`。 |

### 5.3 编辑/写值注意

- 严格 schema：只能写 `LineSizeMultiplierParam`（Vector）和 `HelperVisibility`（ObjectReference）两个字段；不能加 `Width`/`ArrowWidth`/`Threshold` 等。NDF 无继承。
- Vector 的编辑器文本：`{"$vec":[0.3,7.0,16000.0]}`（`$vec` 数组 3 个数）。`NdfEditor.set_scalar` 只收标量，Vector 会 `TypeError`；用 `table_store.set_cell` / 表编辑器 / 手工二进制或对象编辑器。
- ObjectReference 文本：`@18559`（编辑器）或 `(id, class_id)=(18559,54)`；不要写文件名/`tran:`。
- 改 `#18551` 前先 clone；改 `#18559` 前先 clone（有 5 入边）。
- `#18551` / `#18559` 都是 `top=True`；clone 后是否被运行时接受未知（T-SIZE-01）。

## 6. 坑（浓缩版）

1. **不是单位模块/描述符**：没有 ControllerName/InitStage，不进 Modules；T-34 #19914 的 295 对象 BFS 无它；反向闭包没有任何单位/模块类。去 `/unit` 找它是白费。
2. **只有 2 个字段**：`LineSizeMultiplierParam`（Vector）与 `HelperVisibility`（ObjectReference），2/2 填充。没有 Width/ArrowWidth/MaxDist/Enabled 等。
3. **`LineSizeMultiplierParam` 不是“线尺寸”，是 (下限, 上限, 分母)**：0x99BE50/0x99BED0 明确 x→下界、y→上界、z→除法；`16000` 不是阈值而是斜率分母。0.3 是下界不是“线宽乘 0.3”。
4. **Vector 编辑语法是 `{"$vec":[...]}`**，`NdfEditor.set_scalar` 对 Vector 报 TypeError。改标量前确认工具支持。
5. **17 条入边全共享**：13 Path + 4 ZonePortee；就地改 = 所有路径/圈一起变。`#18551` 是 top=True 但不是根。
6. **`HelperVisibility` 不是可见性开关**：本链只按 `[helper+0x18]` → `0x7176D0` 取当前相机（+0x190 高度）；不调 `0x71D190`、未读 World/RangeList。改它之前先分清目的。
7. **不能置空**：`[desc+0x58]` 后直接调用 0x99BED0/0x99BE50（0x997B4F/0x997F86/0x97E623 无空检查）；`[helper+0x18]` 直接交 0x7176D0。静态推断空指针会崩。
8. **#18559 另有 4 家消费者**（TWorldConstantes #115029、TWorldInterface #115030、TDynamicPathDrawerDescriptor #115039、TPathGroupManager #115102）；改它不等于只改本 helper。
9. **3 条孤儿路径** `#115093/#115095/#115097` 也共享 #18551：改了可能看不到画面变化（它们零入边）。别据此以为改 #18551 无效。
10. **0x969C30 的自动缩放会截断倍率**：`ArrowLength×mult` 超过 `线长×AutoScaleArrowPathRatio` 时返回 `ratio×len/(ArrowLength×mult)`；`AutoScaleArrowPathRatio==0` 或 `ArrowLength≤0` 时直接返回 1.0。只看“倍率变大→箭头变大”不一定成立（会被 ratio 压住）。
11. **不是“双向缩放”**：目前只证明 `ArrowLength` 的期望值受倍率影响（0x969C30）；是否也缩 `Width`/线宽未有直接证据。类名别当证明。
12. **单位未知**：4800/16000/112000 都是世界坐标 z 的差；不换算成米。别把 16000 当“16 km”或“160 m”。
13. **无名字/无短名**：不能按名找，按 id 18551 或类名。`top=True` 不等于入度 0。
14. **工具没预置**：`data/editor/project.json` 0 命中；`core/deep_clone.py` 的 CLONE_CLASSES 不含；深克隆单位不会复制 #18551/#18559。得手工改或另做导入。
15. **全部 tests 为 not_run**：所有效果来自静态推导；不要在正式数据上按本档直接改。先用实验副本验证（T-SIZE-01..06）。

## 7. 测试规格（全部 `not_run`；lead 统一测试通道执行）

| id | 做什么 | 判读 |
|---|---|---|
| **T-SIZE-01** | 备份；clone `#18551`→`g_size`（原值），clone `#18559`→`g_hv`，`g_size.HelperVisibility→g_hv`；只把全局 GfxChemin `#18542.SizeMultiplierHelper` 由 #18551 改指 g_size；进战斗下普通移动命令，在相同镜头高度对比基线。 | 与基线一致→ top=True clone 可引用，隔离可走；路径消失/报错/崩→ 引擎对 clone/注册有期待，只能就地改共享；仅 #18542 变、其它 16 条不变→ 单样式隔离成立。 |
| **T-SIZE-02** | 全局改 #18551 的 `LineSizeMultiplierParam`（每次恢复）：(0.3,7,16000)→(0.3,7,8000)→(0.3,7,32000)；同一地图位置、低/中/高 3 档镜头，量 GfxChemin/GfxCheminGhost 与 4 圈的箭头长/线宽。 | z 减半→同高度明显变大、z 翻倍→明显变小→分母语义证实；随高度单调、高/低端饱和→clamp 证实；全无变化→触发不走这 3 个读点/该样式不在活动 UI。 |
| **T-SIZE-03** | 端值对照：(7,7,16000) 应恒 7.0；(0.3,0.3,16000) 应恒 0.3；(1,1,16000) 应恒 1.0；切换低/高镜头观察同一路径。 | 端值下不随高度变→ x/y 是下界/上界、clamp 公式成立；仍随高度变→ 公式判读有误；三组都把图形乘成怪值→ 可能被 0x969C30 ratio 截断或不是这条视觉链。 |
| **T-SIZE-04** | clone #18551→g_size=(7,7,16000)；只把直连校验路径 `#115046.SizeMultiplierHelper` 改指 g_size（可另做 #18539 视野圈）；同一局下右键移动命令对比 #115046、#18542 主路径、#18539 视野圈。 | 只有直连路径变→ 单条描述符生效、clone 隔离成功；全 17 条变→ clone 未生效/仍共享；都不变→ #115046 样式本局未被绘制（direct validation 触发条件未满足）。 |
| **T-SIZE-05** | 一次性副本：clone #18551→g_size 并删其 LineSizeMultiplierParam（稀疏实例），让 #18542.SizeMultiplierHelper→g_size 触发 GfxChemin；另把 g_size.HelperVisibility 置空测试。每次只做一种。 | 静态预期：缺 HelperVisibility→ 0x99BE62 读 null+0x18 崩；缺 LineSizeMultiplierParam→ 零向量除零/倍率 0、图形异常。若游戏不崩而回退/无变化→ 有额外默认/校验，记录。此实验可能崩溃，只用一次性副本。 |
| **T-SIZE-06** | clone #18559→hv1（三 token 原样），clone #18551→g_size；`g_size.HelperVisibility→hv1`；只把 #115046.SizeMultiplierHelper→g_size。另在 hv1 上分别改 World / RangeList（或换可用 Camera token），再触发 direct validation 路径看倍率是否变。 | 只换 clone 不改 token→ 倍率不变（clone 链成立）；改 World/RangeList 无感→ 证实本链未读它们（只经 0x7176D0 读相机高度）；改 Camera 敏感→ Camera 是相机来源。若 World/RangeList 使路径消失→ 说明另有作用，超出静态判断。 |

## 8. 不确定项（open_questions）

1. **未实机**：`clamp((camPos.z−pointZ)/16000, 0.3, 7.0)` 的视觉后果与覆盖范围（箭头/线宽各自变化多少）待 T-SIZE-01..04。
2. **相机 +0x190 的字段名/坐标系**只有静态特征（`0x7176D0` 返回相机对象，`+0x188/+0x18C/+0x190` 被按 vec3 读、取第 3 项；`0x717700` 同三值拷成 vec3），没有 PDB 符号证明它严格是世界 z 高度。
3. **是否也缩放线宽/线长**：已证 0x969C30 把倍率乘进 ArrowLength 的期望值并受 AutoScaleArrowPathRatio 截断；之后对 `[command+0x24]`、`[实例+0x84]` 等几何量的乘法是否分别对应箭头宽/线宽，未逐项命名。“PathAndArrowSizeMultiplier”的名字提示两者，但代码证据只钉死箭头长一侧。
4. **16000 的单位**（世界坐标/厘米/米）未知；0.3/7.0 的硬 clamp 是静态事实，但低于 0.3、高于 7.0 的画面/perf 影响未测。
5. **0x7176D0 的选择分支**：`call [0x1921334]` 与 `cmp 0x52AF00` 决定返回 `+0x2C` 还是 `+0x28`，这两个是什么（主线程/渲染线程？当前相机/默认相机？）未知；不影响「相机缓存来自 THelperVisibility.Camera」的结论。
6. **World/RangeList 在本链未读**：静态只看到 +0x28/+0x2C 的相机缓存；它们是否经 THelperVisibility 的其它 5 家消费者间接影响路径的可见性/缩放，未知。
7. **0x97E4A0 的触发时机**：其唯一 caller 是 TGfxInstancePath vtable slot25（0x97DE80）；该 slot 在多条渲染路径/线程中何时被调、ZonePortee 是否也间接到它，未运行验证。
8. **top=True clone 是否被接受**（T-HV-06 / T-SIZE-01）；能否在保留 16 条共享的同时给 1 条描述符换 helper，未测。
9. **3 条零入边孤儿路径**（#115093/#115095/#115097）是否永远不显示？改 #18551 对它们可能无画面反馈。
10. **扫描范围**：只全量扫 `data/ndf/everything.ndfbin`（并与 `archive/builds/pre-restore/everything_live.ndfbin` 对照同值）；其它 NDF 包、热更层、其它 EXE 版本（rd_mod 的 hash 不同）未扫。
11. **无外部社区旁证**：WGRD-Mod-Toolkit docs、rd_mod docs/源码、本地 archived docs 的 grep 均无 `SizeMultiplierHelper` / `LineSizeMultiplierParam` / `GfxChemin` 命中；web_search 也无相关结果。

## 9. 来源与复核

| 来源 | 用途 / 结论 |
|---|---|
| [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2–§3 | 深度档案字段与验收标准；本档 tests 只写规格。 |
| `data/reports/schema_reference.json` → `TPathAndArrowSizeMultiplierHelper` | objects=1；2 props：HelperVisibility（ObjectReference，used=total=1，fill=1.0）、LineSizeMultiplierParam（Vector，samples=(0.3,7,16000)，used=total=1）。 |
| `data/schema/unit_schema/class_schema_all.json:9622-9638` | objects 1 / property_count 2 / 两个 property 各 occurrences 1。 |
| `docs/UNIT_SCHEMA.md:512` | 汇总行：`TPathAndArrowSizeMultiplierHelper | 1 | 2 | HelperVisibility, LineSizeMultiplierParam`。 |
| `docs/NDF_DATA_GRAMMAR.md:39–80` | Vector 0x0B / ObjectReference 0xBB…；§1.3 严格 schema、无继承、稀疏；§1.4 标识。 |
| `docs/modules/03-visual.md` | grep `PathAndArrow|SizeMultiplier|18551` 0 命中（旧视觉总览未收录）。 |
| [THelperVisibility.json](../../../data/modules/deep/THelperVisibility.json) / [.md](THelperVisibility.md):6,17,47,53,119,158,228,259,295,297 | #18559 的 5 入边、#18551 的 17 入边、T-HV-06 双层 clone 规格、`0x71D190` 唯一 caller。 |
| [TGfxDescriptorPath.json](../../../data/modules/deep/TGfxDescriptorPath.json) / [.md](TGfxDescriptorPath.md):47,92–96,158,367 | 13 条 Path 全经 SizeMultiplierHelper→#18551；旧档注“三项 float 含义未证”。 |
| [TGfxDescriptorPathZonePortee.json](../../../data/modules/deep/TGfxDescriptorPathZonePortee.json) / [.md](TGfxDescriptorPathZonePortee.md):48,92,135,171,184,290 | 4 个射程圈同经 #18551；17 入边=13+4。 |
| [TBaseUniteConstantes.json](../../../data/modules/deep/TBaseUniteConstantes.json) / [.md](TBaseUniteConstantes.md):86,91,144,156 | #18529 的 GfxChemin/GfxCercle → #18551；#18551 入度 17。 |
| [TDynamicPathDrawerDescriptor.json](../../../data/modules/deep/TDynamicPathDrawerDescriptor.json) / [.md](TDynamicPathDrawerDescriptor.md):129,135,225 | GfxPath #115046 的 SizeMultiplierHelper=#18551。 |
| `TDeploiementZoneManagerDescriptor.md:120,168`、`TCurrentSelectionFeedbackManager.md:34,116,163`、`TCurrentProductionFeedbackManager.md:36,120,131,174` | 反向闭包旁证。 |
| `archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md`、`interface.md` | grep `PathAndArrow|SizeMultiplier|GfxChemin|TGfxDescriptorPath|ArrowLength` 0 命中。 |
| `archive/research/rd_mod-src/development/docs/*.md` 与源码 | grep `SizeMultiplierHelper|LineSizeMultiplierParam|GfxChemin` 0 命中；fpv.md 只谈路径克隆/运行时调用。 |
| `archive/shelved/reverse_engineering/re_rtti.txt:5726–5729,5813,6006,6010,6012` | 本类与 TPathShapeCommandLine/ParabolicMultiplier 的 RTTI。 |
| `archive/shelved/reverse_engineering/re_xrefs.pkl` | 0x99BE50 1 caller；0x99BED0 2 callers；0x969C30 3 callers；0x7176D0 2 callers。 |
| `data/orig/WarGame3.exe.orig`（fe70…ecde）与 `data/ndf/everything.ndfbin`（6b82…2c8） | 只读 PE+capstone/RTTI + 全量重算。 |
| `archive/builds/pre-restore/everything_live.ndfbin` | #18551 同值（备份对照）。 |
| `data/editor/project.json`；`core/deep_clone.py:19–32`；`core/table_store.py:155-156,567-589`；`core/unit_model.py:223-225,355` | project 0 命中；CLONE_CLASSES 不含；`$vec` 的展示/检查/编辑。 |
| `archive/shelved/bigmek_data/schema/component_audit.json:5519-5531,15390-15440` | 旧审计 count 1 / 2 props。 |
| web_search 2026-12-22：`"LineSizeMultiplierParam"`、`"TPathAndArrowSizeMultiplierHelper"`、`"PathAndArrowSizeMultiplierHelper" Wargame Red Dragon`、`"SizeMultiplierHelper" Wargame`、3 组 Wargame 路径/箭头/缩放关键词 | 无相关/字段级命中（只返回无关的 Unity/引擎文档），不采信。 |
| `docs/modules/DEEP_ERRATA.md` E-001/E-004 | 本类无 TransTableReference / 0x09 import 字段，不受影响。 |

---

*本档由 `deep-sizehelper` 生成（2026-12-22）。数据/地址均可用 §4 与 JSON `reproduction` 复算；tests 全部 not_run，未启动游戏、未改 NDF。*
