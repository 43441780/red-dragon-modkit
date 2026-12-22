# TLabelTransformPixelConstant · 标签变换·像素恒定缩放（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构 / 唯一实例 / 2 字段值 / 入边 / 共享 / EXE 静态：确定；实际视觉与 span 单位：未实测）
> 作者 `deep-pixelconstant` ｜ 更新 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN token / 30,258 top / 385,812 条 ObjectReference 边）
> EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，Build 131544，imagebase `0x400000`）只读 pefile + capstone。
> **未启动游戏、未改 NDF。** `tests` 只是实验规格（全部 `not_run`）。
>
> ⚠️ **E-001 已应用**：`Camera` / `Scene2D` 是 **import 引用**（0x09+0xAAAAAAAA），不是 TRAN 下标。旧显示
> `TRAN[3] DefaultWorld` / `TRAN[192] Fx_Deplacement_Boat_Front` 都是把 raw 值当 `n.trans` 下标的误读；本档改按 everything 的
> IMPR ReferenceTree 重解为 `$/M3D/Scene/CameraPrincipale` / `$/M3D/Scene/Scene_2D_Interface`，再用 scene.ndfbin 的 EXPR 树验证到对象。

---

## 0. 一句话

**TLabelTransformPixelConstant 是 3D 浮动标签变换管线里的“屏幕像素恒定”缩放叶子节点**：只声明两个 import 引用 `Camera` 与 `Scene2D`（没有任何数值字段），`apply 0xe66800` 由相机 FOV / 位置 / 近裁与 Scene_2D_Interface 的跨度算出 `s = 2·tan(FOV/2)·max(near, depth)/span`，把标签 4×4 矩阵的**行 0–2 同乘 s**、行 3 保持。全库唯一实例 **#113592**，被城市 `CityLabelReferentiel #113590` 与山 `MountainLabelReferentiel #113602` 的 **`Transformations[1]`** 共用。

---

## 1. 它做什么 / 不是什么

### 1.1 在标签管线里的位置

`TLabelTransformationComposition.Transformations` 是弱类型 `ObjectReference` 列表；`composition.apply`（`0xe67080`）按列表顺序对**同一个 4×4 标签矩阵状态**逐项 `call [element_vtable+0x28]`。本类是其中一个叶子变换（不是描述符，不是单位模块）。

```
TCityLabelDescriptor #113594 / #113600            (top=True, 0 入边；共用 #113590)
  └ LabelReferentiel → #113590 TLabelTransformationComposition CityLabelReferentiel
        Transformations (ordered, 4)
          [0] #113591 TLabelTransformFaceCam        Camera=IMPR[3] $/M3D/Scene/CameraPrincipale
          [1] #113592 TLabelTransformPixelConstant  Camera=IMPR[3], Scene2D=IMPR[192]   ← 本类
          [2] #113593 TLabelTransformPostTranslate  Translation=(0,0,18000)
          [3] #113494 TLabelTransformScaleAsInterface (0 属性)

TMountainLabelDescriptor #113604                  (top=True, 0 入边)
  └ LabelReferentiel → #113602 TLabelTransformationComposition MountainLabelReferentiel
        Transformations (ordered, 4)
          [0] #113591 TLabelTransformFaceCam        Camera=IMPR[3] $/M3D/Scene/CameraPrincipale
          [1] #113592 TLabelTransformPixelConstant  Camera=IMPR[3], Scene2D=IMPR[192]   ← 同一个对象
          [2] #113603 TLabelTransformPostTranslate  Translation=(0,0,100)
          [3] #113494 TLabelTransformScaleAsInterface (0 属性)
```

- `TCityLabelDescriptor::update 0xdee630` 在 `0xdee78d` 取 `desc+0x14`（**LabelReferentiel**），`0xdee793` 调 `[eax+0x28]`（apply，实参是栈上拷贝的 4×4 矩阵）——见 [TCityLabelDescriptor.md](TCityLabelDescriptor.md) §4.4。
- `#113594` 是 16px 白字样式（TextStyle #113597），`#113600` 是 20px 灰渐变描边（#113601）；两者**共享** `LabelReferentiel #113590`。山 `#113604` 有 `SymbolSize=(15,13,0)`、`MinDistance=6000`、`MaxDistance=270000`。
- `#113591`（FaceCam）写方向基；`#113592`（本类）只缩放；`#113593/#113603`（PostTranslate）只改平移行；`#113494`（ScaleAsInterface）最后把 4 行全乘界面系数。

### 1.2 apply 0xe66800 做什么（EXE 静态）

对象大小 `0x20`：`+0x00` vptr、`+0x0c` 基类 `_ShortDatabaseName` 槽（ctor 清零、本类**未注册**）、`+0x10` 帧戳缓存、**`+0x14` Camera**、**`+0x18` Scene2D**、`+0x1c` 缓存 scale。`ecx=this`，`[esp+4]=state`，`ret 4`。

```text
（缓存：if global[0x1fddd68] != this+0x10: 重算并写 this+0x10；否则复用 this+0x1c）
span   = Scene2D[+0x12c] − Scene2D[+0x124]
cache  = this[+0x1c] = 2 · tan(0.5 · Camera[+0x2e4]) / span      ; 只依赖 Camera + Scene2D
depth  = dot(state.translation.xyz − Camera[+0x188..+0x190],
             Camera[+0x194..+0x19c])                             ; 每次调用按当前 state 重算
s      = cache · max(Camera[+0x2dc], depth)

state.row0 *= s
state.row1 *= s
state.row2 *= s
state.row3 *= 1.0                                                ; 平移行保持不变
```

读法要点（逐条来自 `0xe66800–0xe6694a` 反汇编，详见 §6）：

- **FOV**：`0x5a1000` = `fld dword [ecx+0x2e4]; ret`；接着 `fmul [0x194a07c]=0.5` → `fstp qword`（double）→ `call 0x1816270`（IAT `0x1921a0c` =
  `api-ms-win-crt-math-l1-1-0!_libm_sse2_tan_precise`）→ `cvtsd2ss` → `addss`（×2）→ `/ span`。所以是标准投影缩放 `2·tan(FOV/2)/span`。
- **depth**：`state` 的平移行 `[edi+0x30]`（4 float）减去 `[Camera+0x188..+0x190]` 组成的相机位置；与 `[Camera+0x194/+0x198/+0x19c]` 的
  方向向量点积；`maxss` 的下界取 `Camera[+0x2dc]`。
- **写回**：用 `s` 与 `[0x19407b8]=1.0` 构造 `[s,s,s,1.0]`，用四组 `shufps` 分别广播成 4 行倍率：**行 0、1、2 × s，行 3 × 1.0**；`state+0x00/+0x10/+0x20/+0x30` 写回。**不改朝向、不改平移。**
- **没有 RefResolution / 没有 B 候选 / 没有数值字段**；唯一两个可编辑字段都是 import 引用。

> **同族对照**：`TLabelTransformFakePerspective::apply 0xe665c0–0xe6673d` 的候选 A 与本类**完全相同**
> （`2·tan(0.5·Camera[+0x2e4])·max(Camera[+0x2dc],depth)/span`），它另有候选 B
> `ScalePerAltitudeConstReso·Camera[+0x190]/span` 并用 `ConstnessFactor` 做 `min(A,B)+(A−min)·f` 混合。
> 所以 **ConstnessFactor=1 且 A≥B 时 FakePerspective 退化为本类**；本类只用于 City/Mountain，FakePerspective 只用于 DebugIA。
> `TModernWarfareLabelTransformation::apply 0xe670b0` 也是同一套 A/B/blend，再附加朝向重建、Pre/PostTranslate 和隐藏的 `+0x44 RefResolution`。

### 1.3 不是什么（容易混淆的邻居）

| 对象 / 类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。`Unit_T34_85M #19914` 前向闭包 295 个对象 ∩ 本类 = **0**；不要挂到单位上。 |
| **TLabelTransformationComposition** | 本类的**父容器**：`#113590`（城市）、`#113602`（山）各在 `Transformations[1]` 指向它。严格说本类只是列表元素。 |
| **TLabelTransformFaceCam #113591** | 同列表 index 0 的兄弟，负责**朝向**（重写行 0–2 的相机基）。本类 index 1 只缩放，不重建方向。 |
| **TLabelTransformPostTranslate #113593 / #113603** | 同列表 index 2，把 `(0,0,z)` 加进平移行（city z=18000，山 z=100）。本类不动平移行；z 在 s 之后才加，不进本轮 depth。 |
| **TLabelTransformScaleAsInterface #113494** | 同列表 index 3（0 字段，三条链共用）：读全局 `[0x204b150]+0x118` 的界面系数，把 4 行都乘上去。 |
| **TLabelTransformFakePerspective #113491** | 共享相同 `Camera`/`Scene2D` 字段名的兄弟类，**4 字段**（多 `ScalePerAltitudeConstReso=1.5`、`ConstnessFactor=0.5`），只用于 DebugIA `#113489[1]`。不要与本类混。 |
| **TModernWarfareLabelTransformation #113478/#113484/#113498/#113607** | “单体”路线（4 实例），内含同一 A/B 缩放块 + 朝向 + 平移 + RefResolution；不在任何 composition 列表里。 |
| **TLabelManager #113595 / TLabelDrawer #113596** | 城市/山描述符上的同级字段（标签绘制/管理），不是本类的引用者。 |
| **TLabelTransformScaleAsInterface** | 0 属性，schema_reference 里没有它；但原始 NDF 有 `#113494`，被 3 个 composition 引用。不要再因为“搜不到”误判。 |

---

## 2. 数据一览

| 项 | 值 |
|---|---|
| 类名 / class_id (0-based) / 声明属性数 | `TLabelTransformPixelConstant` / **254** / **2**：prop **1461** `Camera`、**1462** `Scene2D`（都是 import 引用） |
| 实例 | **1 个**：`#113592` |
| top 标记 | **1/1 `top=False`**（父 composition 是 top=True） |
| 属性填充 | **2 / 2 = 100%**：Camera=raw 3，Scene2D=raw 192 |
| 命名 | 无 `_ShortDatabaseName`、无 `ClassNameForDebug`（native 基类 +0xc 槽 ctor 清零但未注册） |
| ObjectReference 出边 | **0**（前向闭包=自身，1 个对象）；**import 引用 2 条** |
| 入边 | **2**：`TLabelTransformationComposition.Transformations[1]`（#113590、#113602） |
| 列表位置 | 两条链都是 **index 1 / 长度 4**（在 FaceCam 之后、PostTranslate 之前） |
| 全族份额 | 5 个 composition、16 条列表项、11 个对象 / 9 个类；本类 **2 条 → 1 个对象**（列表项 2/16 = 12.5%，对象 1/11） |
| 祖先闭包（反向 BFS 含自身） | **6 对象 / 4 类**（见 §5） |
| 在 T-34 里 | **不在**：T-34 前向闭包 295 对象 ∩ 本类 = 0；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类 |
| 与 schema_reference | L22288：`objects=1`、2 props（Camera / Scene2D，used 1/total 1/fill 1.0）；`samples` 的 `TRAN DefaultWorld` / `TRAN Fx_Deplacement_Boat_Front` 是 E-001 误显示，**不能当语义** |
| 与 UNIT_SCHEMA | L559：`| TLabelTransformPixelConstant | 1 | 2 | Camera, Scene2D |` |
| 全量 NDF 扫描 | 解包 `NDF_Win_131544.orig` 的 **2,664** 个 ndfbin：**只有 everything.ndfbin 有本类**（1 个，113592）；地图 `mapconstante` 只有 composition + VerticalFollowView + FakePerspective |

---

## 3. E-001 更正：Camera / Scene2D 是 import 引用，不是 TRAN 下标

这一节是本档最重要的口径修正（见 [DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001）。

| 字段 | raw u32 | 旧显示（误读，`n.trans[raw]`） | 实际 IMPR 路径 | 目标对象（scene.ndfbin） |
|---|---:|---|---|---|
| `Camera` | **3** | `TRAN[3] DefaultWorld` | `$/M3D/Scene/CameraPrincipale` | **#1 `TCameraWithMover`**（EXPR slot 1） |
| `Scene2D` | **192** | `TRAN[192] Fx_Deplacement_Boat_Front` | `$/M3D/Scene/Scene_2D_Interface` | **#776 `TSceneInterface2D`**（EXPR slot 776） |

**复算方法**：`n.section('IMPR')` → off `20928498` / size `5884` / **328 slots**；ReferenceTree 节点是 `(token, slot, childCount)` 三个 u32，子偏移相对 `node+12`；
遍历得 `imp[3] = $/M3D/Scene/CameraPrincipale`、`imp[192] = $/M3D/Scene/Scene_2D_Interface`。
再用 `scene.ndfbin`（`pc\ndf\nonpatchable\system3d\scene.ndfbin`，经 vfs_index/game_data 读取）的 **EXPR** 树确认：
slot 1→`CameraPrincipale`、slot 776→`Scene_2D_Interface`、slot 142→`DefaultWorld`（#142 TWorld3D）、slot 42→`Scene_3D_Principale`（#42 TScene3D）。

**目标对象的事实（scene.ndfbin）**：

- `#1 TCameraWithMover`（top=True，3 字段）：`InitialDataRecord → #2 TCameraDataRecordRTTI`
  - `#2` 字段：`Position=(-1.01,-1.01,200000)`、`Direction=(0.7071068,0.7071068,0)`、`Up=(0,0,1)`、**`Fov=0.785398`**、**`FrontClipping=1000`**、`BackClipping=5000000`、`Aspect=1.0`。
  - 这些值与 apply 读的 `+0x2e4`（→tan(FOV/2)）、`+0x2dc`（depth 下界）、`+0x188..+0x19c`（位置/方向）用法**吻合**（强旁证，不是 class layout 的符号证明）。
- `#776 TSceneInterface2D`（top=True，6 字段）：`SceneFournisseurList=[#779 TSceneChooser]`、`RenderLayers`（29 项；[0] #780
  `TRenderLayerSetRenderSurface`（_ShortDatabaseName=`SetBackBuffer`）→ #627 `TRenderSurfaceFactory`（BackBuffer=True））、`_ShortDatabaseName=Scene_2D_Interface`、
  `WorldToObserve → #10 TWorld3D`、`RenderType`（import）、**`PreserveRatioForViewPort2D=True`**。
- 对比 `#42 TScene3D Scene_3D_Principale`：`Camera → #1 TCameraWithMover`、`WorldToObserve → #142 TWorld3D`、`RenderLayers` 78 项、`SynchronizeViewPort2D → #17`。
  `CameraPrincipale` 确是主 3D 相机；`Scene_2D_Interface` 确是 2D 界面场景。**旧显示名是噪声，不是语义。**

**影响**：

- 全库 **24 个类 114 个 `Camera` 字段全部 raw 3**；**3 个类 6 个 `Scene2D` 字段**（本类 1 + FakePerspective 1 + ModernWarfare 4）全部 raw 192。它们都应按上表重读。
- 其它深档（TLabelTransformFakePerspective / FaceCam / TModernWarfareLabelTransformation / TCityLabelDescriptor / TLabelRenderLayersManager / TGFxInstanceDirectRenderHandler 等）里凡是
  `TRAN[3] DefaultWorld`、`TRAN[192] Fx_Deplacement_Boat_Front` 的说法都应视为**显示层误读**；本档以 import 路径为准。
- 写回：必须保留 raw u32 slot **3 / 192** 并维护 IMPR 引用树；`tran:` 名字只供显示，不能据此写回（E-001 §4）。

---

## 4. 声明属性（全部 2 个）

### 4.1 `Camera`（import 引用；prop_id 1461；native +0x14；1/1）

| 项 | 内容 |
|---|---|
| NDF / EXE 类型 | 0x09+0xAAAAAAAA **import 引用**（旧工具显示 `TransTableReference`）；EXE 字段注册 **offset 0x14**，helper `0x6e7ec0`，name VA `0x193b5cc` = `"Camera"`（字段注册 `0xe65860`） |
| 含义 | 主相机引用。raw 3 → IMPR[3] → `$/M3D/Scene/CameraPrincipale` → scene.ndfbin `#1 TCameraWithMover`（`InitialDataRecord` → `#2 TCameraDataRecordRTTI`）。apply 读 `+0x2e4`（FOV 候选）、`+0x188..+0x190`（位置）、`+0x194..+0x19c`（方向/前向）、`+0x2dc`（depth 下界）。 |
| 缺省 | ctor `0xe63c60` 把 `+0x14` 清 0（NULL）；apply **没有空指针检查**。 |
| 典型值 | **raw 3**（唯一）。全库 24 类 114 个 Camera 字段全部 raw 3；无第二样本。 |
| 改法 | 只能写 import 槽（raw 3，保持 IMPR[3]→CameraPrincipale）；不是 @id / 字符串 / 旧 tran 名字。换槽未实测（T-PXC-06 有风险：slot 0 是 `DefaultWorld` → #142 TWorld3D，不是相机布局）。 |

### 4.2 `Scene2D`（import 引用；prop_id 1462；native +0x18；1/1）

| 项 | 内容 |
|---|---|
| NDF / EXE 类型 | 0x09+0xAAAAAAAA **import 引用**（旧工具显示 `TransTableReference`）；EXE 字段注册 **offset 0x18**，helper `0x6f1950`，name VA `0x1969944` = `"Scene2D"` |
| 含义 | 2D 界面场景引用。raw 192 → IMPR[192] → `$/M3D/Scene/Scene_2D_Interface` → scene.ndfbin `#776 TSceneInterface2D`。apply **只读它的两个 float**：`+0x12c` 与 `+0x124`，取差 `span = [+0x12c]−[+0x124]` 作除数（`cache=2·tan(FOV/2)/span`）。 |
| 为什么是 2D 场景 | `#776` 类 `TSceneInterface2D`、`_ShortDatabaseName=Scene_2D_Interface`、`PreserveRatioForViewPort2D=True`、RenderLayers 首项 `SetBackBuffer`→`#627 TRenderSurfaceFactory(BackBuffer=True)`；名字与数据吻合。 |
| span 的推断 | 邻近代码 `0x78d2c9..0x78d433` 把 `+0x120/+0x124/+0x128/+0x12c` 四个 float 当屏幕矩形（`cvttss2si` 变 int）再处理 → `+0x124/+0x12c` 极可能是矩形 y0/y1，**span ≈ 视口高度（像素）**。无符号名，未实测。 |
| 缺省 | ctor `0xe63c60` 把 `+0x18` 清 0；apply 直接 deref。`span=0` 会除零。 |
| 典型值 | **raw 192**（唯一）。全库 3 类 6 个 Scene2D 字段全部 raw 192。 |
| 改法 | 只能写 import 槽（raw 192，保持 IMPR[192]→Scene_2D_Interface）；不是 @id。换槽未实测（T-PXC-06）。 |

---

## 5. 引用关系 / 共享 / 可达性

### 5.1 谁引用本类（入边 2 条）

| 来源 | 字段 / 路径 | 列表长度 | 列表内容 |
|---|---|---:|---|
| `#113590 TLabelTransformationComposition`（CityLabelReferentiel，top=True） | `Transformations[1]` | 4 | `#113591 FaceCam → #113592 PixelConstant → #113593 PostTranslate → #113494 ScaleAsInterface` |
| `#113602 TLabelTransformationComposition`（MountainLabelReferentiel，top=True） | `Transformations[1]` | 4 | `#113591 FaceCam → #113592 PixelConstant → #113603 PostTranslate → #113494 ScaleAsInterface` |

- 全库 126,019 个对象 / 385,812 条 ObjectReference 递归扫描（含 List、MapList、Map 的 key+value）**只有这 2 条入边**。
- 上游：`#113590 ← #113594`、`#113600` 两个 `TCityLabelDescriptor.LabelReferentiel`；`#113602 ← #113604 TMountainLabelDescriptor.LabelReferentiel`。
  `#113594/#113600/#113604` 的入边均为 0、top=True。
- 反向闭包（含自身）：**6 对象 / 4 类** —— `#113592`（本类）、`#113590`、`#113602`、`#113594`、`#113600`、`#113604`。

### 5.2 本类引用谁

- **ObjectReference 出边 0**：前向闭包=自身（1）。没有子对象。
- **import 引用 2 条**：`Camera → $/M3D/Scene/CameraPrincipale`、`Scene2D → $/M3D/Scene/Scene_2D_Interface`；指向 scene.ndfbin 的对象（`#1 TCameraWithMover`、`#776 TSceneInterface2D`），**不是 everything 的 ObjectReference 边**（不进入 OREF 闭包）。
- **native 父类** `TLabelTransformation`（NDF 375 类里没有）；类注册 0xe6151a..0xe615b3 以 `[0x2053e6c]` 为父；vtable `0x19ddb18`，apply `0xe66800`。
- **同名字段的别类**：`TLabelTransformFakePerspective #113491`、`TModernWarfareLabelTransformation` ×4 也声明 `Camera`/`Scene2D`（同 raw 3/192）；只是同一套相机/场景引用 + 数学的另一种封装，**没有 ObjectReference 互指**。

### 5.3 共享（改前先 clone）

| 对象 | 入边 | 谁共用 |
|---|---:|---|
| **`#113592`（本类）** | **2** | `#113590`（城市）与 `#113602`（山）的 `Transformations[1]` |
| `#113590` composition | 2 | `#113594`、`#113600`（两个城市标签） |
| `#113602` composition | 1 | `#113604`（山） |
| `#113591` FaceCam | 2 | 同 `#113592` 的两条链 |
| `#113494` ScaleAsInterface | 3 | `#113489`（DebugIA）、`#113590`、`#113602` |
| `#113593` / `#113603` PostTranslate | 各 1 | city / mountain 各自 |

> 改 `#113592` 的一处字段或从列表删它 → **两个城市标签 + 山标签**一起变。只想隔离一条链：clone 目标 composition **和** `#113592`，把克隆列表的 index 1 换为克隆件，再把目标 descriptor 的 `LabelReferentiel` 重指到克隆 composition。

### 5.4 在 T-34 / 单位里

`Unit_T34_85M #19914` 前向闭包 **295** 对象；与本类 / 两条 composition / 三个 descriptor 的交集都是 **0**。`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类。本类属于全局 3D 标签（城市名、山名），不在任何单位模块 / 外观链里，**不要从 `/unit` 的 Modules/Depiction 找它**。

---

## 6. EXE 静态证据

> `data/orig/WarGame3.exe.orig`（30,103,040 B，Build 131544，imagebase `0x400000`）只读 pefile + capstone；**未运行、未改**。

### 6.1 类 / 构造器 / 字段表

- **类名串** `0x19ddf18`（xref `push 0xe61573`）；RTTI `.?AVTLabelTransformPixelConstant@Eugen@@` @ `0x1f23f50`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L10246），COL `0x1be96e0`。
- **类注册** `0xe6151a–0xe615b3`：若 `[0x2053e6c]` 为 0 先 `call 0xe61e00`（TLabelTransformation）；alloc `0xac`；
  `push 0; push 0x20; push 0x19ddf18; push 0xe63c60; push [0x2053e6c]; call 0x54f140`；结果存 `[0x2053e88]`。对象大小 **0x20**。
- **ctor** `0xe63c60`：`alloc [0x2053e88] size 0x20` → `call 0x54ec90`（基类初始化）→ `[esi+0xc]=0` → `[esi]=0x19ddb18` →
  `[esi+0x10]=0`、`+0x14=0`、`+0x18=0`、`+0x1c=0`。
- **vtable** `0x19ddb18`（11 项）：`0xe5fd60, 0x5690b0, 0xe67910, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0x55d190, 0x55d5d0, 0x563b90, 0xe66800`。
  `0xe67910` = `mov eax,[0x2053e88]; ret`（getClass）；**index 10（0-based）= `0xe66800` = apply**；下一 dword `0x1be9744` 是 COL。
- **字段注册** `0xe65860–0xe6589a`（`esi=[0x2053e88]`）：
  `push 0x14, 0, 0x193b5cc("Camera") → 0x6e7ec0 → 0x5658a0`；
  `push 0x18, 0, 0x1969944("Scene2D") → 0x6f1950 → 0x5658a0`。**只有 2 个字段**，无 `_ShortDatabaseName` 注册，无 RefResolution。

### 6.2 apply 0xe66800–0xe6694a（ret 4）逐步读法

1. **缓存判定**：`mov eax,[0x1fddd68]; cmp eax,[esi+0x10]; je 0xe66876`。相等 → `movss xmm7,[esi+0x1c]` 复用；不等 → 写 `[esi+0x10]=eax` 并重算。
2. **cache**：`ecx=Camera`、`eax=Scene2D`；`xmm0=[eax+0x12c]`、`[eax+0x124]`，`span=[+0x12c]−[+0x124]`；
   `call 0x5a1000`（`fld dword [ecx+0x2e4]; ret`）→ `fmul [0x194a07c]=0.5` → double → `0x1816270` → `cvtsd2ss`；`addss`（×2）；`divss span`；存 `[esi+0x1c]`。
3. **depth**：`eax=Camera`；由 `[eax+0x188/+0x18c/+0x190]` + 常数 1.0 组 `[x,y,z,1]`（`unpcklps`），由 `[eax+0x194/+0x198/+0x19c]` 组方向；
   `movups xmm0,[edi+0x30]`（state 平移行）→ `subps` → `mulps` → `shufps`/`addss` 水平求和 → depth。
4. **scale**：`xmm1=[eax+0x2dc]`；`maxss xmm1,xmm0`（xmm0=depth）；`mulss xmm7,xmm1` → `s`。
5. **写回**：用 `s` 与 `[0x19407b8]=1.0` 构造 `[s,s,s,1.0]`，`shufps` 广播给四行：3×0xff（1.0）→ row3，0xaa→row2，0x55→row1，0x00→row0；
   `mulps` 后 `movups` 写 `state+0x30/+0x20/+0x10/+0x00`；`ret 4`。下一函数 `0xe66950`（PostTranslate）。

**常量 / 调用**：`[0x19407b8]=1.0f`；`[0x194a07c]=0.5f`；`0x5a1000`=`fld [ecx+0x2e4]; ret`；
`0x1816270`=`jmp [0x1921a0c]`，IAT `0x1921a0c` 属于 `api-ms-win-crt-math-l1-1-0.dll`，名 `_libm_sse2_tan_precise`。

### 6.3 调用链

- `TCityLabelDescriptor::update`（vtable[3] `0xdee630`）：`0xdee78d ecx=[desc+0x14]`（LabelReferentiel）→ `0xdee793 call [eax+0x28]`（apply，参数是栈上 4×4 矩阵）——[TCityLabelDescriptor.md](TCityLabelDescriptor.md) §4.4。
- `TLabelTransformationComposition::apply 0xe67080`：逐项 `mov ecx,[esi]; mov eax,[ecx]; call [eax+0x28]` 同一个 state；**列表顺序=执行顺序**——[TLabelTransformationComposition.md](TLabelTransformationComposition.md) §7。
- 本类在 `#113590` / `#113602` 的 index 1 → `#113592` → `0xe66800`。

### 6.4 未证 / 不要过度解读

- 以上全为**静态只读**；`+0x2e4`、`+0x2dc`、`+0x188..+0x19c`、`+0x124`、`+0x12c` 是运行时偏移的读法，**没有符号名**（相机记录数值与用法吻合只能算强旁证）。
- 实际视觉、屏幕字高、分辨率响应、span 的单位：**未实测**。
- `[0x1fddd68]` 是否帧号/更新计数未证（TLabelRenderLayersManager 深档同源认定“帧号”）；改 NDF 后何时重载/重建缓存未知。
- 行/列约定与“上/下/左/右”的符号未实测；公式的 s 正负/大小依赖当前 state。

---

## 7. 怎么用、怎么改

### 7.1 从哪里进去

不是 `/unit`（T-34 闭包交集 0）。按全局链点进对象页，或直接按 id：

- **城市**：`TWorldConstantes` 等上游 → `TCityLabelDescriptor #113594` / `#113600` → `LabelReferentiel #113590` → `Transformations[1] #113592`
- **山**：`TMountainLabelDescriptor #113604` → `LabelReferentiel #113602` → `Transformations[1] #113592`
- **对象本身**：`#113592`（无名字、top=False；只能按 id 或列表下标定位）

### 7.2 想改什么 → 去哪里改

| 目标 | 改哪里 | 注意 |
|---|---|---|
| 让城市/山的标签保持屏幕像素恒定 | 本类 #113592（原样） | 没有可调数值；行为由 Camera/Scene2D 决定 |
| 看本类在做什么 / 关掉它 | 在**克隆**的 `#113590` / `#113602` 列表里删除 index 1 | 原样链两组共享 #113592；不删原对象 |
| 改大小（隔离） | clone composition + clone #113592，替换列表项，重指一个 descriptor 的 `LabelReferentiel` | 只 clone composition 不够（#113592 被两路共享） |
| 调曲线（FakePerspective 式） | 往列表里加/换 `TLabelTransformFakePerspective #113491` 克隆（有 `ScalePerAltitudeConstReso=1.5`、`ConstnessFactor=0.5`） | 需自行验证弱类型列表接受；本类本身无字段 |
| 换相机 / 场景基准 | `Camera` / `Scene2D` 的 import 槽 | 高风险；布局不符会崩溃/不可见（T-PXC-06） |
| 改名字 / 显示 | 不在这里 | 本类无 `_ShortDatabaseName`；标签文字/字体在 TCityLabelDescriptor 等 |
| 后期界面缩放 | `#113494 ScaleAsInterface`（无字段）或删/留列表项 | 它在本类之后把 4 行全乘界面系数；与本类不是一回事 |

### 7.3 隔离实验步骤（建议）

1. 备份 `everything.ndfbin`，记下 SHA-256 `6B829A65…DC2C8`。
2. **克隆** `#113590` → `g_city`（4 项副本）；**克隆** `#113592` → `g_px`；把 `g_city.Transformations[1]` 换成 `g_px`（其余 [0] #113591、[2] #113593、[3] #113494 原样）。
3. 只把 `#113594.LabelReferentiel` 重指 `g_city`；`#113600` 保留原 `#113590`，`#113604` 保留 `#113602` 做对照。
4. 进战略视图/大地图，固定镜头/分辨率/UI 缩放，在近/中/远三档截图；要观察“没有本类”的对照可再做一组：`g_city.Transformations` 删 [1]（见 T-PXC-02）。
5. 想验证两路共享：恢复备份后，原地从 `#113590.Transformations` 删 `#113592`（不 clone），看 `#113594`、`#113600` 是否一起变（山不该变）——仅统一测试通道做。
6. 每次只改一个变量；记录截图与 `deep_state` 状态。

### 7.4 写回 / 克隆的坑

- `Camera` / `Scene2D` **是 import 引用**：写回要保持 raw u32（3 / 192）与 IMPR 引用树；不要用 `tran:` 名字（显示层误读），不要写成 `@id`。
- `core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类；克隆需走通用记录复制/保持 2 个字段与父对象引用路径（由 lead 的通道决定）。
- 本类只有 2 个字段，克隆后**没有** `ClassNameForDebug` / `_ShortDatabaseName` 可加（严格 schema；不要从别的 TLabelTransform* 照抄字段）。
- 若需改基线值（相机数据 / 场景布局），优先查 scene.ndfbin 的对象（`#2 TCameraDataRecordRTTI` 的 Fov/FrontClipping/Position、`#776 TSceneInterface2D`），不要乱改 import 槽。

---

## 8. 坑

1. **不是单位模块**：T-34 前向闭包 295 对象 ∩ 本类 = 0；`CLONE_CLASSES` 不含本类；不要挂 `Modules`。
2. **严格 2 字段**：只 `Camera`、`Scene2D`（prop 1461/1462）。不要加 `ScalePerAltitudeConstReso`、`ConstnessFactor`、`Translation`、`_ShortDatabaseName`、`RefResolution`、`ClassNameForDebug`。
3. **E-001**：`Camera` 不是 `TRAN[3] DefaultWorld` 而是 `$/M3D/Scene/CameraPrincipale`；`Scene2D` 不是 `TRAN[192] Fx_Deplacement_Boat_Front` 而是 `$/M3D/Scene/Scene_2D_Interface`。别把 `n.trans[...]` 的名字当语义，也别用 `tran:` 写回。
4. **Scene2D 不是船特效**、**Camera 不是 DefaultWorld**：前者是 TSceneInterface2D 的 2D 界面场景，后者是 `TCameraWithMover` 主相机。名字与 EXPR/IMPR 对上后语义自洽。
5. **唯一实例但两路共享**：本对象 #113592 被 #113590（2 个城市标签共用）与 #113602（山）的 index 1 共用。原地改/删会同时影响两个城市标签与山标签。只 clone composition 不 clone #113592 仍共享。
6. **顺序敏感**：`[FaceCam, PixelConstant, PostTranslate, ScaleAsInterface]`；本类在 index 1。PostTranslate 的 z（city 18000 / 山 100）在本类之后才加，**不进本轮 s**；若把它提前，depth 会变。不要排序/交换。
7. **只缩放行 0–2**，行 3 按 1.0 保留：不改朝向、不平移；若前面 FaceCam 不在，缩放的是原方向。最终屏幕大小还受后面 `#113494 ScaleAsInterface`（全局 `[0x204b150]+0x118` 的界面系数 ×4 行）影响。
8. **缓存不可写**：`+0x10` 帧戳、`+0x1c` cache 是运行时缓存，不是 NDF 字段；`+0x14/+0x18` 才是 Camera/Scene2D。`[0x1fddd68]` 相等则复用 `+0x1c`。
9. **缓存只含相机/场景项**：depth 用 state 平移行每次重算，所以两路共享 #113592 不会因 cache 串台（这是可共享的前提）。
10. **无空指针/除零检查**：Camera/Scene2D=0、布局不符、span=0 → 崩溃 / inf / NaN。换槽只在备份 + 统一测试通道（T-PXC-06）。
11. **Camera / Scene2D 是 import 引用不是 ObjectReference**：0 条 OREF 出边、前向闭包=自身；不要 `@id`/`$ref`，不要计入 OREF 图。
12. **`max(Camera[+0x2dc], depth)`**：NDF 相机记录 `FrontClipping=1000`，是 depth 下界（近裁）；标签在相机后方/近处时 s 不会变负。FOV 项 tan 前乘 0.5（半角）。常量 `[0x194a07c]=0.5`、`[0x19407b8]=1.0`。
13. **不是 FakePerspective**：后者 4 字段、另有 B 候选与 `ConstnessFactor`，只用于 DebugIA `#113489[1]`。本类只有 A。两者易混，互不影响。
14. **无名字**：无 `_ShortDatabaseName` / `ClassNameForDebug`（native +0xc 槽 ctor 清 0 但未注册）。只能按 id `#113592` 或列表下标找；top=False。不要因 top/无名字当垃圾数据删。
15. **其它标签不走本类**：4 个 debug 中只有 `#113496` 用组合链（经 FakePerspective）；5 条反馈浮字全用 `TModernWarfareLabelTransformation #113607`；RuseChrono `#18604/#18609` 不经过本类。改本类不应影响它们。
16. **全量 NDF**：2,664 个解包 ndfbin 里只有 everything 有本类 1 个；地图 `mapconstante` 是 `VerticalFollowView + FakePerspective`，没有本类；不要到 map 文件找/克隆。
17. **不是可调常量**：没有数值字段；想调大小只能改列表组成/加节点/换 import。只测“像素恒定”时先做不改数据的 T-PXC-01 基线。
18. **偏移是静态读法**：`+0x2e4/+0x2dc/+0x188..+0x19c`、`+0x124/+0x12c` 未符号化；NDF 相机记录数值与用法吻合只是强旁证，换 build/对象前须复核。

---

## 9. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

> 均未启动游戏；这里只写规格。完整文本见同名 JSON 的 `tests`。

| id | 状态 | 规格（摘要） | 判读 |
|---|---|---|---|
| **T-PXC-01** | not_run | 不改数据：城市/山标签在近/中/远 ≥3 档镜头截图像素字高；另取 DebugIA/反馈浮字作对照。 | 原样链下字高近似不随距离变 → 支持“像素恒定”；对照也恒定 → 不能归因本类。 |
| **T-PXC-02** | not_run | clone `#113590`→`g_city`，删除 `Transformations[1]` (#113592) → `[#113591,#113593,#113494]`；`#113594.LabelReferentiel→g_city`，`#113600`/`#113604` 留原链对照。近/中/远截图量字高。 | 只有 #113594 在远距离相对 #113600 变小 → 本类就是缩放节点；都不变 → 未生效；消失/异常 → 删除破坏链。 |
| **T-PXC-03** | not_run | A 组：clone `#113590`→`g_city`、clone `#113592`→`g_px`；`g_city.Transformations[1]=g_px`；`#113594→g_city`；做一次可观测改动（从 g_city 删 [1]，或换 FakePerspective 克隆并调 S）。B 组（恢复后）：原地从 `#113590` 删 `#113592`。看 3 个标签。 | A 组只 #113594 变 → 隔离可行；B 组 #113594+#113600 一起变、山不变 → 证实两路共享；山也变 → 另有串台。 |
| **T-PXC-04** | not_run | clone `#113590`→g_city 并删 [1]；`#113594→g_city`，`#113600` 留原。1920×1080 vs 2560×1440（或 UI 100%/150%）截图量 #113594/#113600 字高。 | 仅 #113594 的像素字高随分辨率变 → span 随屏幕尺寸联动（支持视口高度假设）；两者相对比例不变 → span 非像素高度；#113600 随 UI 变 → 是 #113494 系数。 |
| **T-PXC-05** | not_run | 严格 schema 负向：clone #113592→g_px，加 `ScalePerAltitudeConstReso` / `ConstnessFactor` / `Translation`，或把 Camera/Scene2D 写 @id/字符串；回读 + 校验器/载入。 | 被拒或回读仍 2 字段 → 严格 schema；若额外字段被接受 → 补记（但 EXE 仍只注册 2 字段）。只 clone。 |
| **T-PXC-06** | not_run | **有风险**：clone g_city/g_px 如上；A 组 g_px.Camera 槽 3→0 (`DefaultWorld`→#142 TWorld3D，布局不符)；B 组 g_px.Scene2D 槽 192→3（→CameraPrincipale）。带日志启动。 | 崩溃/不可见 → import 槽受目标布局约束；正常且尺寸变 → apply 只按偏移可换（可能性低）。仅在统一测试通道 + 备份。 |
| **T-PXC-07** | not_run | clone `#113590`→g_city，列表改 `[FaceCam, PostTranslate(#113593), PixelConstant, ScaleAsInterface]`；`#113594→g_city`，`#113600` 留原。多俯仰/倾斜视角截图量尺寸。 | 若 #113594 随视角变而 #113600 不变 → depth 取 state 平移行，PostTranslate z 提前进 s；否则可能这些视角 Direction.z≈0。 |

---

## 10. 未知项 / open questions

1. **span 的物理含义/单位**：`Scene_2D_Interface[+0x12c]−[+0x124]`。2D 场景身份 + 邻近 rect 代码支持“视口矩形 y0/y1（像素高度）”，但无符号名；若 span 不是像素高度，“像素恒定”解释要改。
2. **s 是否就是“世界单位/像素”**；标签局部几何是否按像素建（16/20 号字）未实测。
3. **Camera 偏移语义**：`+0x2e4`=FOV、`+0x2dc`=FrontClipping、`+0x188..+0x19c`=位置/方向，与 NDF 相机记录数值吻合，但无 class layout 证明一一对应。
4. **Scene2D 的 +0x124/+0x12c 对应哪个运行时成员**；换分辨率 / UI 缩放的行为未测。
5. **为什么 Camera 用 3D 主相机、span 却取 2D 界面场景**？可能 3D 标签最终按 2D 界面像素尺寸绘制，也可能历史遗留；未证 label 实例进入哪条 render layer。
6. **帧戳 `[0x1fddd68]`** 是什么；缓存刷新频率、改 NDF 后的热加载时机未知。
7. **无 RefResolution**（对比 MW 隐藏 +0x44）：分辨率补偿是否完全由 Scene2D 的视口跨度承担？三条路线未统一。
8. **真实视觉**：默认数据下城市/山标签大小、随距离的恒定程度、FOV 改变时的响应未实测；默认 FOV 45°/近裁 1000 下 s 的数值量级未知（取决于 state 深度与 span）。
9. **城市 z=18000 vs 山 z=100** 的 180 倍差异原因；它们在本类之后才加（顺序不同会影响 s）。
10. **弱类型互换**：能否在 DebugIA 链用本类替换 FakePerspective 得到纯像素恒定？数据无样本。
11. **是否可把本类插入其它 composition**（例如把 PixelConstant 克隆插到 `#113489`）？列表元素弱类型，未测。
12. **无 `_ShortDatabaseName`** 是设计（组合内部匿名节点）还是省略？native +0xc 槽未注册，运行时是否读名字未知。
13. **地图为什么没有本类**：2,664 ndf 里地图 `mapconstante` 只用 VerticalFollowView + FakePerspective；是不需要“像素恒定”还是旧版本数据？

---

## 11. 证据 / 来源

### 11.1 数据复算（只读）

- `data/ndf/everything.ndfbin`：1,578,004 B；SHA-256 `6B829A65…DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN token / 30,258 top / 602,046 次属性使用 / 385,812 条 OREF 边。
- 类索引 **254**；prop id **1461 Camera**、**1462 Scene2D**；实例 **#113592**，top=False，2/2 填充，raw 3 / 192；无短名；无 ObjectReference 出边（import 2 条）；前向闭包 1。
- 入边 **2**（#113590、#113602 的 Transformations[1]）；反向闭包 **6**；T-34 闭包 295 ∩ = 0；家族 5 composition / 16 项 / 11 对象 / 9 类；本类占 2/16、1/11。
- 全库 **114 个 Camera 字段（24 类）都是 raw 3**；**6 个 Scene2D 字段（3 类）都是 raw 192**。
- 解包 `NDF_Win_131544.orig` 2,664 个 ndfbin：只有 everything 有 `TLabelTransformPixelConstant`（1 个）；地图 `mapconstante` 无本类。
- 与 `schema_reference.json` L22288–22318（objects=1 / 2 props / fill 1.0）一致；`UNIT_SCHEMA.md` L559 一致；`class_schema_all.json` objects=1 / 2 props；`component_audit.json` sample 113592；`zh_labels.json` L1623“标签常量”只是机器直译。

### 11.2 EXE 静态（只读，未运行）

- `WarGame3.exe.orig`：SHA-256 `FE70E785…2ECDE`；类名 0x19ddf18；类注册 0xe6151a..0xe615b3（size 0x20、ctor 0xe63c60、parent [0x2053e6c]、类描述符 [0x2053e88]）；RTTI @0x1f23f50；COL 0x1be96e0；vtable 0x19ddb18（11 项，apply 0xe66800）。
- ctor 0xe63c60 清 `+0xc..+0x1c`；字段注册 0xe65860：Camera @0x14（helper 0x6e7ec0）、Scene2D @0x18（helper 0x6f1950）；无其它字段。
- apply 0xe66800–0xe6694a：缓存 / FOV tan / span / depth dot / maxss / `[s,s,s,1.0]` × 4 行 / ret 4（§6.2）。
- 常量 `[0x19407b8]=1.0f`、`[0x194a07c]=0.5f`；`0x5a1000` FOV accessor；`0x1816270` → IAT 0x1921a0c `_libm_sse2_tan_precise`。
- 调用链：`TCityLabelDescriptor::update 0xdee630` → 0xdee793 call [LabelReferentiel+0x28]；composition apply 0xe67080 的顺序循环。

### 11.3 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（档案格式）；[DEEP_ERRATA.md](../DEEP_ERRATA.md) L6–52（E-001）。
- [schema_reference.json](../../../data/reports/schema_reference.json) L22288–22318；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L559。
- [TLabelTransformationComposition.md](TLabelTransformationComposition.md) §1.1 / §4.1–4.2 / §5 / §6.1–6.3；[TLabelTransformFakePerspective.md](TLabelTransformFakePerspective.md) L127–138、L210；
  [TLabelTransformFaceCam.md](TLabelTransformFaceCam.md) §1.2–1.3；[TModernWarfareLabelTransformation.md](TModernWarfareLabelTransformation.md) §6.3–6.5；
  [TCityLabelDescriptor.md](TCityLabelDescriptor.md) L227–231 / L320–330；[TGFxInstanceDirectRenderHandler.md](TGFxInstanceDirectRenderHandler.md) L122–129；
  [TLabelRenderLayersManager.md](TLabelRenderLayersManager.md) L196。
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.3–1.4（严格 schema / 弱类型引用 / 五种标识）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（3D 浮动标签族，未列本类，仅泛述）。
- `archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99、`ReferenceTree.h`（IMPR/EXPR 读取；E-001）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L10246；`archive/shelved/bigmek_data/schema/class_schema_all.json` / `component_audit.json` / `zh_labels.json` L1623。
- 查过但无命中：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`、`archive/research/rd_mod-src/development/docs/*` 的
  `TLabelTransformPixelConstant` / `PixelConstant` / `Scene2D`；web_search 三组关键词（含加引号类名）没有相关社区资料（只返回 TLabel / LibGDX 噪声）。
- 附：`data/orig/NDF_Win_131544.orig` 解包 2,664 ndfbin 的只读扫描；`pc\ndf\nonpatchable\system3d\scene.ndfbin`（vfs_index/game_data）；`data/orig/WarGame3.exe.orig`。

---

*档案生成：`deep-pixelconstant`，2026-12-22。所有 `tests` = `not_run`；未启动游戏、未改 NDF。*
