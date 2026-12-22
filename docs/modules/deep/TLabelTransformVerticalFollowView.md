# TLabelTransformVerticalFollowView · 标签变换·垂直跟随视图

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-verticalfollow` · 状态 **needs_test** · 置信度 **确定**（结构/计数/取值/引用/EXE 公式均为只读复算+静态反汇编；**未启动游戏**，视觉与单位见 §8/§9）
> 机器可读版：[`data/modules/deep/TLabelTransformVerticalFollowView.json`](../../../data/modules/deep/TLabelTransformVerticalFollowView.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · lead 消息编号 `deep-375`（task 板为空，按消息编号记录；goal 保持 paused，未调 `update_goal`）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）+ `schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B；Build 131544；只读）。**未启动游戏、未改 NDF。**
>
> ⚠️ **E-001 勘误**：本类的 `Camera` raw 是 `09 00 00 00 AA AA AA AA 03 00 00 00`，那个 `3` 是 **IMPR import slot**，不是 TRAN 下标。**正确值是 `$/M3D/Scene/CameraPrincipale`，不是旧深档里到处写的 `TRAN[3] DefaultWorld`。** 详见 §3.1 与 §10.4。

## 0. 一句话 + 速查表

**TLabelTransformVerticalFollowView 是 3D 浮动标签变换管线里的『竖直公告板』朝向节点**：只声明 `Camera`、`ZOrientation` 两个字段；apply 用 Camera 的相机朝向矩阵（只取水平朝向）构造竖直基，再乘上由 `ZOrientation` 绕竖轴生成的偏航矩阵，覆盖标签 state 的第 0–2 行，保留平移行。everything 唯一实例 `#113490` 是 DebugIA 链的第 0 项（`ZOrientation=-9.0`）；此外 **46 张地图的 `mapconstante.ndfbin` 各有 1 个地图局部实例**（只填 `Camera`，`ZOrientation` 缺省 `0`）。

| 问题 | 结论 |
|---|---|
| 它是什么 | `TLabelTransformationComposition.Transformations` 列表里的一个 **TLabelTransformation 叶子节点**；只做朝向，不是标签描述符/模块 |
| 实例 / 属性（everything） | **1 个** `#113490`（top=False）；**2 个声明属性**：`Camera`、`ZOrientation`，2/2 全填 |
| 值（everything） | `Camera`=raw import slot 3 → `$/M3D/Scene/CameraPrincipale`；`ZOrientation=-9.0` |
| 全库实例（全部 ndfbin） | **47 个**：everything 1 + 46 个地图 `mapconstante.ndfbin`（41 个普通图 `#65` + 5 个战役图 `#64`）；地图实例只有 `Camera` |
| 谁引用它 | everything：**恰 1 条** `#113489.Transformations[0]`；地图：本图 `#63.Transformations[0]` |
| 它引用谁 | ObjectReference **0** 条；1 个 IMPR import（Camera→CameraPrincipale，跨文件）；前向闭包只有自身 |
| 上游链（everything） | `TWorldConstantes #115029.GfxTextDebugIA` → `TGfxDescriptorDebugLabel #113495` → `TDebugLabelDescriptor #113496` → `LabelReferentiel #113489` → `Transformations[0] #113490` |
| 共享 | 本对象 **不共享**（入度 1）；同链共享件是 `#113494 ScaleAsInterface`（入度 3，Debug/City/Mountain） |
| 作用 | DebugIA 链第 0 步：把标签立直并按相机 yaw 转向；随后 FakePerspective 缩放 → PostTranslate z+1000 → PreTranslate (0,−50,0) → ScaleAsInterface |
| 最大坑 | ① 不是单位模块；② **Camera 是 IMPR 引用不是 TRAN 下标**；③ 严格 2 字段；④ 覆盖 state 0–2 行→顺序敏感；⑤ 还有 46 个地图实例；⑥ 全部视觉未实测 |

## 1. 数据画像

- 类索引（0-based）**243**（`everything.ndfbin`）；**恰 1 个实例** `#113490`，`top=False`，对象偏移 `17275356`。
- **2 个声明属性**（prop id 1444–1445）；无 `_ShortDatabaseName`、无 `ClassNameForDebug`、无 List/Map 子对象。
- ObjectReference 出边 **0**；非对象引用：`Camera` 的 IMPR import 1 个（不进入 ObjectReference 图）；`ZOrientation` 标量。
- 入边 **1**（everything）；反向闭包（含自身）**5 对象 / 5 类**；前向闭包 **1**；T-34 前向闭包 295 对象，**交集 0**。

| # | 属性 | prop id | 类型 | EXE 偏移 | 填充 | `#113490` 的值 |
|---:|---|---:|---|---|---:|---|
| 1 | `Camera` | 1444 | TransTableReference（实际为 0x09+0xAAAAAAAA import） | 0x10 | 1/1 | raw slot 3 → `$/M3D/Scene/CameraPrincipale` |
| 2 | `ZOrientation` | 1445 | Float32 | 0x14 | 1/1 | `-9.0`（hex bytes `00 00 10 c1`） |

> 声明顺序是 `Camera, ZOrientation`；`schema_reference.json` 也按字母序（Camera 在前）。`schema_reference.json` L22032 起：objects=1、2 props、used=1、total=1、fill=1.0；`docs/UNIT_SCHEMA.md` L553 行 `TLabelTransformVerticalFollowView | 1 | 2 | Camera, ZOrientation`；`docs/ndf_dict.html` 同。
> 旧词典/schema 的 sample 把 Camera 显示为 `TRAN DefaultWorld`（E-001 前的显示层误读，见 §3.1/§10.4）。

**『唯一实例』只对 everything 成立**：把 VFS 里全部 12,093 个 `.ndfbin` 解包并逐类扫描（不是只扫 everything），本类共 **47 个对象**（见 §2.3）。不要把 everything 的 `#113490` 当成全库唯一。

## 2. 唯一实例、引用图与地图局部实例

### 2.1 everything 的 DebugIA 链

```text
TWorldConstantes #115029                (top=True, 0 入边, 5 属性)
└─ GfxTextDebugIA → TGfxDescriptorDebugLabel #113495  (top=True)
   └─ DebugLabelDescriptor → TDebugLabelDescriptor #113496  (top=False)
      └─ LabelReferentiel → TLabelTransformationComposition #113489 "DebugLabelReferentiel" (top=True)
         ├─ Transformations[0] #113490 TLabelTransformVerticalFollowView   ← 本类（唯一 everything 实例）
         │                      Camera=raw IMPR slot 3 → $/M3D/Scene/CameraPrincipale ; ZOrientation=-9.0
         ├─ Transformations[1] #113491 TLabelTransformFakePerspective
         ├─ Transformations[2] #113492 TLabelTransformPostTranslate        Translation=(0,0,1000)
         ├─ Transformations[3] #113493 TLabelTransformPreTranslate         Translation=(0,-50,0)
         └─ Transformations[4] #113494 TLabelTransformScaleAsInterface      0 字段（3 个 composition 共享）
```

- composition `#113489` 只有 2 个字段：`_ShortDatabaseName="DebugLabelReferentiel"`、`Transformations`（长 5）。列表顺序＝执行顺序（`TLabelTransformationComposition::apply 0xe67080` 逐项 `call [elem_vtable+0x28]`）。
- 全库 `126,019` 对象、`385,812` 条 ObjectReference 递归扫描（含 List/MapList/Map 的 key+value，`value[0]` 是对象 id）：**`#113490` 入边恰 1 条**，来自 `#113489.Transformations[0]`（prop 408），无其他引用。`#113490` 自身 **不共享**。
- 反向闭包 **5 对象 / 5 类**：`#113490`（TLabelTransformVerticalFollowView，top=False）、`#113489`（TLabelTransformationComposition，top=True）、`#113496`（TDebugLabelDescriptor，top=False）、`#113495`（TGfxDescriptorDebugLabel，top=True）、`#115029`（TWorldConstantes，top=True，入边 0）。
- `#113496` 的入边只有 `#113495.DebugLabelDescriptor`；`#113495` 的入边只有 `#115029.GfxTextDebugIA`；`#115029` 入边 0。
- **T-34 不可达**：`Unit_T34_85M #19914` 前向闭包 295 对象 ∩ 本类 = 0；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含任何 TLabel* 类；不是单位模块，不在 `/unit` 的 Modules / Depiction / Apparence 链。

### 2.2 入边 / 出边 / 闭包（everything）

| 方向 | 数量 | 内容 |
|---|---:|---|
| ObjectReference 入边 | **1** | `#113489.Transformations[0]` |
| ObjectReference 出边 | **0** | 前向闭包 = 自身 |
| IMPR 出边 | 1 | `Camera` → `$/M3D/Scene/CameraPrincipale`（文件级引用，不是对象边） |
| 反向闭包（自身+祖先） | 5 对象 / 5 类 | `#113490→#113489→#113496→#113495→#115029` |
| 入边来源类 | 1 | `TLabelTransformationComposition` |
| 间接使用类 | — | `TDebugLabelDescriptor`、`TGfxDescriptorDebugLabel`、`TWorldConstantes` |

### 2.3 全库 47 个实例：everything 1 + 地图 46

把 VFS 解包出的 **12,093** 个 `.ndfbin` 逐个 `ndf.load` 扫描（约 20.8 MB 原始/解压后）：

| 来源 | 文件数 | 实例数 | class_id / 对象 id | 字段 | top |
|---|---:|---:|---|---|---|
| `pc/ndf/patchable/gfx/everything.ndfbin` | 1 | 1 | 243 / `#113490` | `Camera`, `ZOrientation` | False |
| `pc/ndf/patchable/map/<41 张普通图>/mapconstante.ndfbin` | 41 | 41 | 31 / `#65` | 仅 `Camera` | False |
| `pc/ndf/patchable/map/campdyn_*/mapconstante.ndfbin`（5 张） | 5 | 5 | 30 / `#64` | 仅 `Camera` | False |
| **合计** | **47 个文件** | **47** | | | |

- 5 张 campdyn：`campdyn_2nd_korean_war`、`campdyn_climbnarodnaia`、`campdyn_crown_jewel`、`campdyn_proto1`、`campdyn_pusan_pocket`。普通图含 `_2x2_port_wonsan` … `_5x3_portage_gjoll_10v10`、`n_hamhung_gamescon` 等。
- **47/47** `Camera` 都是 raw slot 3；**只有 everything 的 #113490 有 `ZOrientation=-9.0`**，46 个地图实例都没有该属性 → 构造函数默认 **0.0**（`mov dword ptr [esi+0x14],0`）。
- 地图局部链（以 `_2x2_port_wonsan/mapconstante.ndfbin` 为例，33 类 / 73 对象；全部 cid/objid 是该文件局部编号）：

```text
#61 TCursorDrawerForStereo (top=True)
 ├─ Drawer → #62 TLabelDrawer
 │            ├─ RenderLayersManager → #64 TLabelRenderLayersManager (Camera=slot 3, RenderLayerArray=slot 16)
 │            └─ ShaderDescriptorTextureColorOverlay = slot 15
 ├─ Transformation → #63 TLabelTransformationComposition
 │                     Transformations = [#65 TLabelTransformVerticalFollowView, #66 TLabelTransformFakePerspective]
 └─ WorldFloor → #23 ; InputLayer=slot 13 ; ZBiasIfVertical=2500 ; Color=(220,220,220,255) …
```

- `#65` 只有 `Camera`（slot 3 → 本文件 `IMPR[3]` 也是 `$/M3D/Scene/CameraPrincipale`）。`#66` 的 FakePerspective 在普通图是 `ScalePerAltitudeConstReso=1.5`、`ConstnessFactor≈0.6`、`Camera` slot 3、`Scene2D` slot 17（地图局部 token 编号与 everything 不同）。
- 这些地图对象是 **文件局部** 的：class id（30/31）与属性 id 跟 everything 不同，TRAN/IMPR 下标也不同；**不能**把 everything 的 `#113490` 或它的 token 塞进地图文件。
- **独立性**：地图实例不引用 everything 的 `#113490`；改 `#113490` 不会影响地图的 `TCursorDrawerForStereo` 标签，反之亦然。

## 3. 声明属性逐项

> 运行时偏移以 `WarGame3.exe.orig` 只读静态为准（descriptor 指针为基）；**未实机**。

### 3.1 `Camera`（prop 1444；native +0x10；everything 1/1）

- **raw 字节**（值从文件偏移 17275364 起；其中 slot 所在的 `v.off` 为 17275372）：`09 00 00 00 aa aa aa aa 03 00 00 00` = `T_REFERENCE(0x09)` + `0xAAAAAAAA` + **u32 slot 3**。
- **E-001 正解**：`0x09+0xAAAAAAAA` 是 **IMPR import 引用**（WRG-Patcher：`ReferenceKind::IMPORT`）。用 IMPR ReferenceTree 解析，slot 3 = **`$/M3D/Scene/CameraPrincipale`**。
  - `n.trans[3]` 恰好是字符串 `DefaultWorld`；旧工具把这个**下标巧合**当成了值，才到处写成 `TRAN[3] DefaultWorld`。`DefaultWorld` 其实是 `IMPR[0]`（`$/M3D/Scene/DefaultWorld`）；两者无关。
  - 同一错读也适用于 `Scene2D=raw 192`：`IMPR[192]="$/M3D/Scene/Scene_2D_Interface"`（不是 `TRAN[192] Fx_Deplacement_Boat_Front`）。那不是本类字段，但影响 FakePerspective/PixelConstant/ModernWarfare 的对照。
- **实际指向**（全库 12,093 个 ndfbin 的 EXPR 扫描）：
  - `CameraPrincipale` 的导出在 **`pc\ndf\nonpatchable\system3d\scene.ndfbin`** 的 EXPR slot **1**（`DocumentReader` 证明 EXPR slot = 对象 id）→ 对象 **#1 `TCameraWithMover`**（top=True；3 字段：`InitialDataRecord→#2`、`LockMoveCommandName='Camera::Stop'`、`UnlockMoveCommandName='Camera::Unlock'`）。
  - `#1.InitialDataRecord` → **`#2 TCameraDataRecordRTTI`**（7 字段）：`Position=(-1.01,-1.01,200000)`、`Direction=(0.70710677,0.70710677,0)`、`Up=(0,0,1)`、`Fov=0.785398`（π/4=45°）、`FrontClipping=1000`、`BackClipping=5000000`、`Aspect=1.0`。这些是初始/记录值；运行时由 camera mover 更新（`IngameCameraMoverHelperProxy` 等是代理，不是本字段目标）。
- **运行时怎么读**：helper `0xe67690` 执行 `mov eax,[ecx+0x10]` 取相机指针，立刻读 `[eax+0x140]`、`[eax+0x150]`、`[eax+0x160]` 三个 16 字节行（3×4 相机朝向块）。它用到的是 c1=(A1,B1,C1)、c2=(A2,B2,C2) 两列（下标 1、2）以及阈值判断，详见 §4。**不做 NULL 检查**。
- **典型值**：raw slot 3（唯一）。everything 全库 114 个名为 `Camera` 的字段（**24 个类**）全部是 slot 3；本类 47/47 也是 slot 3。24 类包括 TCityLabelDescriptor、TLabelTransformFaceCam/FakePerspective/PixelConstant/VerticalFollowView/VerticalQuantizedOrientation、TModernWarfareLabelTransformation、TMetaCircleDrawer、TLodSelector、TCosmetic*、TDepiction*Selector、TLabelManager、TLabelRenderLayersManager、TUnitLevelBuildViewDescriptor 等。
- **everything 里可换的 import？** 没有第二个真实相机：IMPR 中含 Camera 的只有 slot 3（CameraPrincipale）、205（IngameCameraMoverHelperProxy）、93（`/Camera/CameraMoverManager`）、228（`/Camera/CameraMoverTargetClientForOverviewScreenshot`）——后三个都不是相机对象；slot 0=DefaultWorld→scene.ndfbin #142 `TWorld3D`（布局不符）。要真正换相机，需改 IMPR 树/加新 import，风险高（T-VFF-04）。
- **怎么改 / 坑**：
  - 只能写 raw import slot，并保留 `0x09+0xAAAAAAAA` 形式；不要写 `@113490`、对象 id、字符串或旧式 `tran:3`（`tran:` 旧显示是 display-only，DEEP_ERRATA E-001 第 4 条）。
  - 这个 import 是文件级：所有 114 个名为 Camera 的字段共享同一个 IMPR slot 3；改 slot 含义会波及全库。**不要改**。
  - Camera 缺失/坏 slot → helper 可能在读 `[eax+0x140]` 时崩溃；不要用它做外观调参的首选。调朝向用 `ZOrientation`。

### 3.2 `ZOrientation`（prop 1445；native +0x14；everything 1/1 = -9.0）

- **含义**：**绕竖轴的偏航角，单位是度**。`vtable[7]` 的 `0xe62cd0` 读 `[esi+0x14]` → `mulss [0x1964f04]`（=0.017453292 = π/180）→ 调 `0x541090(out, rad)` → `0x531f80` sincos → 生成旋转 P 并复制到 `[esi+0x70..0xaf]`。
  - P（4×4，行主序）＝`[[cos,0,-sin,0],[0,1,0,0],[sin,0,cos,0],[0,0,0,1]]`（`0x541090` 用 −0.0 掩码把 sin 项变成 −sin）。 
  - helper 随后算 `B = P × B0`。P 是绕 **B0 本地 Y** 的旋转，而 B0 行 1 = `(0,0,-1)` = 世界 −Z，所以 **ZOrientation 的轴就是世界竖轴 Z**（该矩阵的行/列约定不影响这一几何判断）。
  - 因此 `-9.0` = 在相机 yaw 基上再偏 −9°；**不是位置、不是弧度、不是像素**。
- **典型值**：`-9.0`（唯一 `#113490`）。46 个地图局部实例缺省 → ctor 的 `[esi+0x14]=0.0`，参数化只看 everything。
- **怎么改**：只改这一 Float32（度）。建议在 clone 上试 `0.0`（去掉 −9° 偏置）、`±15.0`、`±45.0`、`±90.0`，固定镜头/解析度/UI 缩放，按 yaw 截图。正负方向（顺/逆时针）未实机证实。极端值/NaN 未测。`#113490` 入度 1、不共享，原地改只影响 DebugIA，但仍建议 clone 以留基线。

## 4. apply（0xe66ee0）+ helper（0xe67690）的静态公式

**对象布局**：`+0x10 Camera`、`+0x14 ZOrientation`、`+0x18 IsLabelHorizontal(byte, native-only)`；`+0x20..+0x5f` = 4×4 方向基缓存；`+0x60` = 缓存 stamp；`+0x70..+0xaf` = P（ZOrientation 的旋转）。对象总大小 `0xb0`。

**apply 0xe66ee0–0xe66f0c**（逐指令摘要）：

```text
push esi ; mov esi,ecx
call 0xe67690                         ; 计算/刷新 this+0x20..0x50 的基
mov eax,[esp+8]                       ; state
movups xmm0,[esi+0x20] ; movups xmm1,[eax+0x30]
movups [eax],xmm0                     ; state.row0 = this+0x20
movups xmm0,[esi+0x30] ; movups [eax+0x10],xmm0
movups xmm0,[esi+0x40] ; movups [eax+0x20],xmm0
movups [eax+0x30],xmm1                ; state.row3 = 原样恢复（平移）
pop esi ; ret 4
```

**helper 0xe67690–0xe67897**（伪码）：

```text
if this[+0x60] == global[0x1fddd68]: return          ; 帧/时间戳缓存
this[+0x60] = global[0x1fddd68]
cam = this[+0x10]
A = cam[+0x140..+0x14f]  ; B = cam[+0x150..+0x15f]  ; C = cam[+0x160..+0x16f]
c1 = (A1, B1, C1, 1)      ; 3×4 块的第 1 列（0-based）
c2 = (A2, B2, C2, 1)      ; 第 2 列
if abs(C2) > 0.9 and C2 > 0: c1 = -c1                 ; [0x1978e18]=0.9, [0x194b460]=0.0
n  = normalize(c1.x, c1.y)                            ; z=w=0；若 (x,y)=(0,0) → 0/0 = NaN
B0.row0 = (-n.y,  n.x, 0, 0)
B0.row1 = ( 0,     0,  -1, 0)
B0.row2 = (-n.x, -n.y, 0, 0)
B0.row3 = ( 0,     0,   0, 1)
this[+0x20..+0x5f] = P * B0                            ; P = this[+0x70..+0xaf]
```

- 常量（只读验证）：`[0x194b2f0]=(0,0,1,0)`（M）、`[0x194b300]=(0,0,0,1)`（K）、`[0x1978e18]=0.9`、`[0x194b460]=0.0`、`[0x194b630]=0x7fffffffffffffff`（双精度绝对值的位掩码）、`[0x194b0b0]` 为 −0.0 掩码（用于 −sin）、`[0x1964f04]=0.017453292`（π/180）。
- 该 helper 的 `dot(c2,M)` 就是 `C2`；`|C2|>0.9 且 C2>0` 才把 c1 取负（看起来是接近垂直视角时的防翻转/选向；目的未证）。`c1.xy` 归一化时只做了 x,y 的平方和开方；退化时可能 NaN。
- 产物 `B = P×B0` 的行：行 1 恒 `(0,0,−1,0)`；行 0/2 是相机水平朝向 n 绕竖轴旋转 θ 后的两个互相垂直的水平向量；行列式为 +1（正交基）。按 `FaceCam` 的同一读法（FaceCam 用取列 c0,−c1,−c2 写 state），行 0≈标签 right、行 1≈标签 down（−up）、行 2≈标签 back。**本类因此相当于把 FaceCam 的 up 换成世界 +Z（竖直），只保留相机 yaw → 竖直公告板（cylindrical/vertical billboard）**。这是由静态公式推出的语义，未实机。
- **不做什么**：不缩放、不平移、不动 state 第 3 行（包括 w lane）、不改文字/颜色/可见性。大小由后面的 FakePerspective/ScaleAsInterface 做，位移由 PostTranslate/PreTranslate 做。
- **为什么顺序重要**：本类用 `P×B0` 直接**覆盖** state 行 0–2（不是乘上去）。若把 FakePerspective 或 ScaleAsInterface 放在它前面，它们对行 0–2 的缩放会被本类抹掉。数据里两处都把它放 `[0]`：DebugIA 的 `[#113490, #113491, #113492, #113493, #113494]`、地图的 `[VFF, FakePerspective]`。
- **apply 之前**：state 是一份 4×4 标签矩阵（行 0–2 方向基，行 3 平移）；DebugIA 的 `TDebugLabelInstance` 与城市更新路径类似，先有矩阵再 `call [LabelReferentiel_vtable+0x28]`。谁调用 vtable[7]（0xe62cd0）在何时刷新 P 的细节未追到（见 §9）。

## 5. EXE 证据

> `data/orig/WarGame3.exe.orig`，30,103,040 B，Build 131544，imagebase 0x400000；`pefile`+`capstone` 只读，未执行。VA 均为 imagebase 绝对地址。

### 5.1 类注册 / 构造器 / 字段 / vtable

- RTTI `.?AVTLabelTransformVerticalFollowView@Eugen@@` @ `0x1f23ea4`（`re_rtti.txt` L10243）；类名字符串 @ `0x19dde1c`。
- **类注册** `~0xe61bf0`：`call 0x529250` 分配 0xac 的类描述符对象 → `push 0; push 0xb0; push 0x19dde1c; push 0xe64210; push [0x2053e6c] (TLabelTransformation); call 0x54f140` → 类描述符存到 **`[0x2053e7c]`**。对象大小 **`0xb0`**。
- **ctor 0xe64210**：`mov ecx,[0x2053e7c]; push 0xb0; call 0x556f90`（分配）→ `call 0x54ec90`（基类）→ `[esi+0xc]=0` → `[esi]=0x19dda88`（vtable）→ `[esi+0x10]=0`、`[esi+0x14]=0`、`mov byte [esi+0x18],0`。字段默认：Camera=0、ZOrientation=0.0、IsLabelHorizontal=0。
- **字段注册 0xe65a40**（用 `[0x2053e7c]`，逐条 `push offset; push 0; push name; call typeHelper; call 0x5658a0`）：
  - `+0x10` ← `Camera`（name @0x193b5cc；helper `0x6e7ec0`）
  - `+0x14` ← `ZOrientation`（name @0x19dde40；helper `0x544860`）
  - `+0x18` ← `IsLabelHorizontal`（name @0x19dde50；helper `0x545460`）
  - 第三个字段 **NDF 类没有声明**（everything 全 47 个实例都没有该值）；见 §5.3。
- **vtable 0x19dda88（11 项，index 0–10）**：`0xe603e0, 0x5690b0, 0xe679a0, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0xe62cd0, 0x55d5d0, 0x563b90, 0xe66ee0`。index 2=`getClass`（`mov eax,[0x2053e7c]; ret`）；**index 7=`0xe62cd0`**（ZOrientation→P 矩阵）；**index 10=`0xe66ee0`=apply**（与 composition 的 `call [elem_vtable+0x28]` 对齐）。vtable 之前的 `0x19dda84=0x1be95b4` 是 MSVC 的 COL 指针；`0x19ddab4=0x1be9618` 是下一个 vtable（VerticalFollowCam，0x19ddab8）的 COL，不属于本 vtable。
- **0xe62cd0**：`movss xmm0,[esi+0x14]; mulss xmm0,[0x1964f04]; call 0x541090`；`0x541090` 内调 `0x531f80`（sincos，乘 1/(2π)=0x194b494、按 2 的幂归约、多项式；输出 lane0=cos、lane1=sin，已在 0° 处验算）。输出矩阵复制到 `[esi+0x70..0xaf]`。该函数开头还 `call 0x55d190`（仅 `or byte [ecx+8],1; ret 4` 设标志）。
- 结构确认：`0xe66f10` 是下一个 vtable 的 apply（VerticalQuantizedOrientation）、`0xe67080` 是 composition apply、`0xe670b0` 是 ModernWarfare apply——都与既有深档一致。

### 5.2 apply / helper 地址与关键读

- apply `0xe66ee0`（见 §4 全指令）。
- helper `0xe67690`：缓存比较 `[0x1fddd68]` vs `[ecx+0x60]`；Camera=`[ecx+0x10]`；读 `[eax+0x140]`/`[eax+0x150]`/`[eax+0x160]`；常量/阈值如上；把 P×B0 写入 `[ecx+0x20..0x5f]`。
- 0xe67690 没有以 dword 函数指针形式出现（vtable/数据里搜不到）；唯一的调用点是 `0xe66ee3` 的 `call 0xe67690`，符合『本类独占 helper』。
- 0xe62d50 是相邻的 VerticalQuantizedOrientation 的矩阵构建函数（读 `[esi+0x5c]`，`call 0x7c6e50`）；不是本类。

### 5.3 native-only 字段 `IsLabelHorizontal`（+0x18）

- `0xe65a40` 用与 VerticalFollowCam（0xe659e0）、VerticalQuantizedOrientation（0xe65aa0）**同一套字段模板**登记 `Camera (+0x10)`、`ZOrientation (+0x14)`、`IsLabelHorizontal (+0x18)`。VerticalQuantizedOrientation 的 NDF 类确实声明了 `IsLabelHorizontal=True`，而它的 NDF 类反而没有 `ZOrientation`。
- 本类 NDF 类只声明 2 个字段（Camera、ZOrientation）→ 全 47 个实例没有 `IsLabelHorizontal` 值；ctor 把 byte `+0x18` 置 0。
- 搜 apply `0xe66ee0`、helper `0xe67690`、`0xe62cd0` 的指令：没有 `+0x18` 读取；`IsLabelHorizontal` 字符串只在 3 处字段注册被引用（0xe65a1e/0xe65a7e/0xe65ade）。→ **当前静态可见代码不使用它**；用途未知（可能历史遗留/仅反射（reflection）字段）。不要假设可通过编辑器设置，或假设设它会改变行为。

### 5.4 同族对照

| 类 | 实例（everything） | NDF 字段 | apply | 作用 |
|---|---:|---|---|---|
| **TLabelTransformVerticalFollowView**（本类） | 1（`#113490`） | `Camera`, `ZOrientation=-9.0` | `0xe66ee0` | 竖直公告板：行 1=世界 −Z，行 0/2 按相机 yaw；ZOrientation 偏航 |
| `TLabelTransformFaceCam` | 1（`#113591`） | `Camera` | `0xe66550` | 用 c0,−c1,−c2 完全随相机朝向；City/Mountain `[0]` |
| `TLabelTransformVerticalQuantizedOrientation` | 1（`#18612`） | `Camera`, `IsLabelHorizontal=True`, 3 个 `DynamicOrientation*`（4.0/≈1.4/0.5） | `0xe66f10` | RuseChrono `#18604[0]` 的量化朝向；NDF 无 ZOrientation |
| `TLabelTransformPixelConstant` | 1（`#113592`） | `Camera`, `Scene2D`, … | `0xe66800` | 只做像素恒定缩放（City/Mountain `[1]`） |
| `TLabelTransformFakePerspective` | 1（`#113491`） | 4 字段 | `0xe665c0` | 混合缩放；DebugIA `[1]`（在地图 `#66`，ConstnessFactor≈0.6） |
| `TLabelTransformPostTranslate` | 3（`#113492/#113593/#113603`） | `Translation` | `0xe66950` | DebugIA `[2]` z=1000；City z=18000；Mountain z=100 |
| `TLabelTransformPostTranslateForArea` | 1（`#18613`） | `_ShortDatabaseName` | `0xe66950` | RuseChrono/Reinforcement；native 派生自 PostTranslate，Translation 清零 |
| `TLabelTransformPreTranslate` | 1（`#113493`） | `Translation` | `0xe66ad0` | DebugIA `[3]` (0,−50,0) |
| `TLabelTransformScaleAsInterface` | 1（`#113494`，0 字段） | — | `0xe66b20` | Debug `[4]` / City `[3]` / Mountain `[3]`（共享入度 3） |

- 另有 `TLabelTransformVerticalFollowCam`：只在 native RTTI（`re_rtti.txt` L10244），对象 0x1c，ctor 0xe64180，vtable 0x19ddab8，字段模板 Camera/ZOrientation/IsLabelHorizontal；**无 NDF 类、无实例**。不要与本类混淆。

## 6. 怎么用、怎么改

### 6.1 从哪里进去（不是 /unit）

- DebugIA：`TWorldConstantes #115029.GfxTextDebugIA` → `TGfxDescriptorDebugLabel #113495.DebugLabelDescriptor` → `TDebugLabelDescriptor #113496.LabelReferentiel` → `TLabelTransformationComposition #113489` → `Transformations[0]` → `#113490`。
- 地图 cursor：对应 `mapconstante.ndfbin` 的 `#61 TCursorDrawerForStereo.Transformation` → `#63` → `Transformations[0]` → `#65`（普通图）或 `#64`（campdyn）。
- `Unit_T34_85M` 前向闭包 295 对象，与本类交集 0；不要走 `/unit` 模块表或 Depiction。

### 6.2 改 ZOrientation（推荐）

1. **备份** `data/ndf/everything.ndfbin`。
2. clone `#113489`（composition）→ `g_dbg`；clone `#113490` → `g_vff`（2 字段）；把 `g_dbg.Transformations[0]` 从 `#113490` 换成 `g_vff`；把 `TDebugLabelDescriptor #113496.LabelReferentiel` 从 `#113489` 重指 `g_dbg`。
3. 改 `g_vff.ZOrientation`：`-9.0`→`0.0`（去掉偏置）、`30.0`、`90.0` 等；固定同一镜头、分辨率、UI 缩放，截图对照原链。
4. 观察对象：DebugIA 的 3D 调试标签（其内容/触发由运行时给，何时出现未知，见 §9）。其余 3 个调试标签（#113480/#113486/#113500）走 `TModernWarfareLabelTransformation`，不经过本类。

> `#113490` 入度恰 1、不共享、`#113489` 也只有 `#113496` 一个消费者，所以原地改 `ZOrientation` 只影响 DebugIA；但 clone 便于留基线。**不要**在测试时顺手改同链共享的 `#113494`。

### 6.3 不要做的事

- 不要按旧档把 Camera 写为 `TRAN[3] DefaultWorld` 或 `@id`；不要用 `tran:` 写 import。
- 不要往本对象加 `Translation`/`Scene2D`/`ScalePerAltitudeConstReso`/`ConstnessFactor`/`_ShortDatabaseName`。
- 不要重排 `Transformations`：VFF 覆写 state 0–2 行，放到 FakePerspective/ScaleAsInterface 后会抹掉前序缩放。
- 不要以改 Camera 作为调外观的首选；everything 里根本没有第二个相机 import。
- 不要改 46 张地图的实例来测试 everything（它们独立）；也不要把 everything 的 #113490 塞进地图 composition。

## 7. 坑

1. **不是单位模块**：T-34 闭包 295 对象 ∩ 0；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含；无 Modules、无 Depiction 链。
2. **Camera 是 IMPR import，不是 TRAN 下标/对象引用**（E-001）：raw slot 3 → `$/M3D/Scene/CameraPrincipale`。全库旧深档中的 `Camera=TRAN[3] DefaultWorld` 都错；`n.trans[3]='DefaultWorld'` 是巧合。`Scene2D` 同理（IMPR[192]=`$/M3D/Scene/Scene_2D_Interface`）。
3. **严格 schema 只有 2 个字段**（prop 1444/1445）：不要加别的类的字段；无 `_ShortDatabaseName`。
4. **全库不是 1 个而是 47 个实例**：everything 1 + 地图 46（41 普通 `#65` + 5 campdyn `#64`）；地图实例只有 Camera（ZOrientation 缺省 0）。地图文件局部编号与 everything 不通用。
5. **顺序敏感**：VFF 在 `[0]`；apply 无条件覆盖 state 行 0–2、保留行 3；若放到 FakePerspective/ScaleAsInterface 后会把缩放擦掉。不要排序/重排。
6. **Camera 无 NULL 检查**：helper `mov eax,[ecx+0x10]` 后即读 `[eax+0x140]`；Camera 缺失/坏 slot → 可能崩溃。
7. **ZOrientation 是度不是弧度/像素**：×π/180；`-9.0` 不是 −9 像素。缺省是 0.0（不是 −9）。
8. **只做朝向**：不缩放/不平移/不改文字；位置由 Pre/PostTranslate 管，大小由 FakePerspective/ScaleAsInterface 管。
9. **缓存**：helper 用 `[0x1fddd68]` 对比 `this+0x60`，未变则复用旧基；`+0x20..0x5f`/`+0x60` 是运行时字段，不要写进 NDF。ZOrientation 的 P 重建（vtable[7]）何时被调未追到；离线改值随加载生效，热重载未知。
10. **native-only 字段 IsLabelHorizontal（+0x18）** 不在 NDF schema，apply/helper/0xe62cd0 不读；不要假设能设或有用。
11. **共享**：`#113490` 不共享，但 `#113494`（ScaleAsInterface）被 Debug/City/Mountain 共用（入度 3）；测试时别碰它。`#113590/#18604/#18602` 等其它 composition 不含本类。
12. **阈值/退化**：`|C2|>0.9 且 C2>0` 时反号；`c1.xy=(0,0)` → normalize 0→NaN；顶视/正仰视/roll 行为未知。
13. **不要与 VerticalFollowCam / VerticalQuantizedOrientation 混淆**。
14. **所有视觉判断未实测**——`status=needs_test`；按 §8 先做 clone 测试并备份。

## 8. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

> 未启动游戏。先备份 everything.ndfbin；只改 clone，一次一个变量。完整文本见同名 JSON 的 `tests`。

| id | 状态 | 规格（摘要） | 判读（摘要） |
|---|---|---|---|
| **T-VFF-01** | not_run | clone #113489→g_dbg、#113490→g_vff；g_dbg.Transformations[0]=g_vff；#113496.LabelReferentiel→g_dbg；`g_vff.ZOrientation` 从 -9.0 改 0（A组）/30（B组）；多 yaw 截图与原链基线比。 | 仅 DebugIA 标签偏航改变且仍竖直 → ZOrientation 是度制 yaw offset、clone 隔离成立；无变化 → 先确认 DebugIA 标签可见/引用生效；随俯仰倾斜 → 竖直/朝向含义有误。 |
| **T-VFF-02** | not_run | clone #113489→g_dbg，删除 Transformations[0]（#113490），保留 4 项；#113496.LabelReferentiel→g_dbg；低俯角/45°俯视/水平各截图，再 yaw 90°；与原链比。 | 删除后不再随 yaw 转、或俯仰时倾斜，而原链竖直跟随 → VFF 是竖直公告板来源；两者几乎一样 → 初始矩阵已给竖直/朝向或标签不可见；删除后崩溃/消失 → 列表不能删。 |
| **T-VFF-03** | not_run | clone #113489/#113490/#113491；g_dbg.Transformations 从 [vff,fp,post,pre,scale] 改 [fp,vff,post,pre,scale]；#113496.LabelReferentiel→g_dbg；固定相机高度/距离/UI 缩放比大小。 | 交换后大小不再随 FakePerspective 缩放（VFF 覆写 0–2 行）而原链正常 → 全覆盖、顺序敏感；完全一样 → FakePerspective 的 s 未生效/被抵消。 |
| **T-VFF-04** | not_run（高风险） | clone 后把 g_vff.Camera 的 raw import slot 从 3 改 0（DefaultWorld）或 205（IngameCameraMoverHelperProxy），带日志启动，观察。 | 崩溃/读 [eax+0x140] 异常 → Camera 必须是正确相机，slot 3 是唯一可直接用相机；仍显示但朝向异常/固定 → 可解析但布局不同；无变化 → 字段未读/异常被吞（记日志）。 |
| **T-VFF-05** | not_run | 不改字段，备份一张地图（_2x2_port_wonsan）后观察 `TCursorDrawerForStereo` 的 3D 光标标签在 yaw/俯仰下的朝向；与 everything DebugIA 对照（看是否无 -9° 偏置）。 | 竖直且随 yaw 转（无 -9°）→ 地图实例走默认 0 且走该链；躺平不随镜头 → 地图 cursor 未用该链/只在特定模式显示；与 DebugIA 同样带 -9° → 与数据矛盾需复查。 |

## 9. 未知项（open questions）

1. **视觉语义未实测**：『竖直公告板 / 只跟随 yaw / row1=世界 −Z / ZOrientation 是 yaw offset』来自静态公式；需实机截图（T-VFF-01/02）。标签的『上』究竟是哪一行还与 TLabelInstance 的渲染消费端有关。
2. **相机矩阵 +0x140.. 的列语义**：本档按 FaceCam 的读法假设 c0/c1/c2 = right/up/forward（列主序朝向）；本轮未从相机更新代码逐指令证明 Up/Direction→矩阵的映射，也没证明世界一定 Z-up（仅 Camera 的 Up=(0,0,1) 支持）。
3. **阈值分支**：`|c2.z|>0.9 且 c2.z>0 → c1 取负` 的几何意义/意图；接近顶视时 `c1.xy` 是否真会变 0（NaN）；roll 的行为未知。
4. **ZOrientation 正方向**：`R_y` 在行/列约定下是顺时针还是逆时针；−9.0 实机往哪偏。
5. **为什么只有 #113490 是 -9°、46 张地图 cursor 全是默认 0**：设计意图/历史遗留未知。
6. **IsLabelHorizontal（native +0x18）**：NDF 没有此字段、apply/helper/0xe62cd0 不读；是否有反射/通用路径读它？加进 schema 会怎样？
7. **vtable[7] 0xe62cd0 的调用时机**与 `[0x1fddd68]` 缓存语义（帧号/时间/更新计数）；运行中热改 ZOrientation 是否生效。
8. **相机 import 更换**：everything 没有第二个真实相机 import；能否把 scene.ndfbin 的第二个相机导出（`CameraPrincipaleWithCloseZRange` 等）加进 everything 的 IMPR？未验证。
9. **弱类型 Transformations**：能否把本类加进 City/Mountain/RuseChrono 的 composition，或反过来把别的变换插入 DebugIA？数据无样本（虽有 native 同父）。
10. **地图 cursor 的显示条件**：46 张地图的 `TCursorDrawerForStereo` 标签何时显示（立体/3D 模式？光标在 3D 世界？）；T-TLRM-04 未跑。
11. **数值边界**：ZOrientation 极大值/NaN/Inf、Camera=0、c1.xy=0 的除零/NaN 行为；−9° 对 DebugIA 文本可读性的实际影响。
12. **VerticalFollowCam 的关系**：native-only 0x1c 对象、同字段模板、无 NDF 实例；是旧版/替代版还是工具遗留？无法实例化。

## 10. 证据与来源

### 10.1 数据（只读复算）

- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）：
  - 类 243；恰 1 实例 `#113490`（top=False，offset 17275356）；2 字段均填：`Camera` raw `09 00 00 00 AA AA AA AA 03 00 00 00`（slot 3）、`ZOrientation` `00 00 10 c1` = −9.0f。
  - `schema_reference.json` L22032（objects=1、2 props、1/1 全填）；`UNIT_SCHEMA.md` L553；`class_schema_all.json` L6125。
- **IMPR**：everything 328 个 slot；`IMPR[3] = $/M3D/Scene/CameraPrincipale`；`n.trans[3]='DefaultWorld'`（巧合）。全库 114 个 `Camera` 字段（24 类）全是 slot 3；everything 的 raw=3 的 0xAAAAAAAA 字段 114/114 都叫 Camera。
- **跨文件解析**：12,093 个 ndfbin 全扫；`CameraPrincipale` 只在 `pc\ndf\nonpatchable\system3d\scene.ndfbin` 的 EXPR slot 1 → 对象 #1 `TCameraWithMover`（top=True；InitialDataRecord→#2 `TCameraDataRecordRTTI`：Position/-1.01,-1.01,200000；Direction .7071,.7071,0；Up 0,0,1；Fov .785398；FrontClipping 1000；BackClipping 5000000；Aspect 1.0）。同一 EXPR 还导出 `CameraPrincipaleWithCloseZRange`（618）、`CameraPrincipaleForScreenSpeed`（620）、`CameraPrincipaleWithFarZRange`（622）、`DefaultWorld`（142）等。
- **引用**：385,812 条 ObjectReference 扫描 → `#113490` 入边 1（`#113489.Transformations[0]`）；出边 0；反向闭包 5 对象/5 类；`#113490` 非共享。T-34 闭包 295，∩=0。
- **全库实例**：47 个 VFF 对象（everything 1 + 普通图 41×#65/class31 + campdyn 5×#64/class30）；47/47 top=False、Camera slot 3；仅 everything 有 ZOrientation。例：`_2x2_port_wonsan` 的 `#61 TCursorDrawerForStereo → #63 composition → [#65 VFF, #66 FakePerspective]`。
- **文档交叉**：`TLabelTransformationComposition`（batch25）记录 5 个 composition 16 项 11 对象 9 类，DebugIA 是 `[#113490,#113491,#113492,#113493,#113494]`；`TLabelTransformFakePerspective`（batch37）记录 DebugIA 的 5 项；`TLabelRenderLayersManager` 记录 46 张地图的 `mapconstante` 链与 `TCursorDrawerForStereo`。它们的引用/计数与本次复算一致；**Camera 的 TRAN 读法须按 E-001 改**。

### 10.2 EXE（只读静态）

- `data/orig/WarGame3.exe.orig`（30,103,040 B；Build 131544；imagebase 0x400000）——RTTI/类注册/ctor/字段注册/vtable/apply/helper/矩阵构建/sincos，详见 §4、§5。
- 关键地址：类注册块 `~0xe61bf0`、ctor `0xe64210`、字段注册 `0xe65a40`、类描述符 `[0x2053e7c]`、vtable `0x19dda88`、apply `0xe66ee0`、helper `0xe67690`、ZOrientation→P `0xe62cd0`、旋转矩阵 `0x541090`、sincos `0x531f80`。
- 常量：`π/180=0x3c8efa35`@0x1964f04；`0.9`@0x1978e18；M=(0,0,1,0)@0x194b2f0；K=(0,0,0,1)@0x194b300。

### 10.3 文档 / 社区 / 归档

- `docs/modules/DEEP_PLAN.md §2`（深度档案字段规格）；`docs/modules/DEEP_ERRATA.md` E-001（**Camera/IMPR 口径**）。
- `docs/NDF_DATA_GRAMMAR.md §1`（对象/类型/严格 schema/弱类型引用；其旧『0xAA=TRAN 下标』表述以 E-001 为准）。
- `docs/modules/deep/TLabelTransformationComposition.md` / `.json`（batch25）；`TLabelTransformFakePerspective.md` / `.json`（batch37）；`TLabelTransformPostTranslate.md`（batch28）；`TLabelTransformFaceCam.md §6`（完整相机朝向、Camera +0x140 矩阵的读法）；`TLabelRenderLayersManager.md`（地图 46 实例）；`TDebugLabelDescriptor.md`（DebugIA 链与可见性）。
- `archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99（0x09+0xAAAAAAAA = ReferenceKind::IMPORT）、`ReferenceTree.h` L15–25/L88–117（IMPR/EXPR 树）、`DocumentReader.h` L52–57（EXPR slot=对象 id）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（3D 浮动标签族，未点名本类）；`archive/research/WGRD-Mod-Toolkit-src/.../visuals.md` L1–41（通读，0 命中）；`archive/shelved/reverse_engineering/re_rtti.txt` L10239–10257（RTTI 类清单，L10243 本类；L10244 VerticalFollowCam）。
- `docs/modules/03-visual.md`（无本类）；`docs/UNIT_AUTHORING_GUIDE.md`（无相关字段）。
- **Web**（2026-12-22）：`TLabelTransformVerticalFollowView`、`TLabelTransform Wargame Red Dragon NDF`、`TLabelTransformationComposition Eugen NDF` → 无相关可信结果（只有无关的 Label 设计器/其他），未采信。

### 10.4 对旧深档的勘误（不修改旧档，仅记录）

1. **E-001**：旧档把 `Camera=TRAN[3] DefaultWorld` 当作 TRAN 下标（batch25/28/37、TDebugLabelDescriptor、FaceCam、RenderLayersManager 等）。本类 `Camera` raw=`09 00 00 00 AA AA AA AA 03 00 00 00` → IMPR slot 3 = **`$/M3D/Scene/CameraPrincipale`**（scene.ndfbin #1 `TCameraWithMover`）。`DefaultWorld` 是 `n.trans[3]` 的巧合，也是 `IMPR[0]`。
2. **同方向**：`Scene2D` raw 192 → IMPR[192]=`$/M3D/Scene/Scene_2D_Interface`（不是 TRAN[192] `Fx_Deplacement_Boat_Front`）。虽不是本类字段，但同族对照深档需改。
3. 旧档的『唯一实例』只在 everything 成立：全库 47 个（+46 地图局部）。
4. 旧档『VerticalFollowView 0xe66ee0 调 0xe67690 计算方向…不读相机 +0x140 块的方式未逆完』→ 现已解出：helper **确实读 Camera +0x140/+0x150/+0x160**；构造的是只含 yaw 的竖直基并叠加 ZOrientation 的 P。它不同于 FaceCam（FaceCam 用 c0,−c1,−c2 全相机朝向）。
5. 旧档的 114 个 Camera 字段/24 类的计数正确，但语义应为 IMPR slot 3 = CameraPrincipale。

### 10.5 复算方式

`core/ndf.py` 读取 `everything.ndfbin`（`Ndf.load`）；IMPR/EXPR 用 `struct.unpack('<III')` 的三元组节点 + 子偏移（相对 node+12）递归解析（同 `TInterfaceInGameResources.json` 的 `reproduction`）；所有 ndfbin 通过 `core/game_data.py` 的 `GameData` 只读读取；EXE 用 `pefile` + `capstone`。临时脚本在 `%TEMP%`（`vff_data*.py` / `vff_scan_all.py` / `vff_xref.py` / `vff_dis.py` / `vff_rtti.py`）；**未写仓库其它文件、未改 NDF、未启动游戏、未调 `update_goal`**。复算片段见同名 JSON 的 `reproduction`。
