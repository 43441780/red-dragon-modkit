# TLabelTransformFaceCam · 标签变换·朝向镜头（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/唯一实例/全部字段值/入出边/EXE 静态：确定；游戏内视觉与正负方向：未实测）
> 作者 `deep-facelabeltransform` ｜ 更新 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）
> EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，Build 131544，imagebase `0x400000`）只读 pefile+capstone。
> **未启动游戏、未改 NDF。** `tests` 只是实验规格（全部 `not_run`）。

---

## 0. 一句话

**TLabelTransformFaceCam 是 3D 浮动标签变换管线里的“朝向镜头（billboard）”叶子节点**：只声明一个 `Camera`（TransTableReference）字段，`apply 0xe66550` 读相机对象 `+0x140..+0x16f` 的 3×3 旋转块，把它转置、后两行取负后写进标签 4×4 矩阵的方向行 0..2，平移行原样保留。全库只有 **1 个实例 `#113591`**，被 **城市 `#113590` 与山 `#113602` 两套 composition 的 `Transformations[0]`** 共用。

---

## 1. 它做什么 / 不是什么

### 1.1 在标签管线里的位置

`TLabelTransformationComposition.Transformations` 是一个弱类型 `ObjectReference` 列表；`composition.apply`（`0xe67080`）按列表顺序对**同一个 4×4 标签矩阵状态**逐项 `call [element_vtable+0x28]`。本类是其中一种叶子变换（不是描述符、不是单位模块）。

```
TCityLabelDescriptor #113594 / #113600   (top=True, 0 入边，共用 #113590)
  └ LabelReferentiel → #113590 TLabelTransformationComposition  CityLabelReferentiel
        Transformations (ordered, 4)
          [0] #113591 TLabelTransformFaceCam        Camera=TRAN[3] DefaultWorld   ← 本类
          [1] #113592 TLabelTransformPixelConstant  Camera=TRAN[3], Scene2D=TRAN[192]
          [2] #113593 TLabelTransformPostTranslate  Translation=(0,0,18000)
          [3] #113494 TLabelTransformScaleAsInterface (0 字段)

TMountainLabelDescriptor #113604          (top=True, 0 入边)
  └ LabelReferentiel → #113602 TLabelTransformationComposition  MountainLabelReferentiel
        Transformations (ordered, 4)
          [0] #113591 TLabelTransformFaceCam        Camera=TRAN[3] DefaultWorld   ← 同一个对象
          [1] #113592 TLabelTransformPixelConstant  Camera=TRAN[3], Scene2D=TRAN[192]
          [2] #113603 TLabelTransformPostTranslate  Translation=(0,0,100)
          [3] #113494 TLabelTransformScaleAsInterface (0 字段)
```

城市链的调用点已经在 `TCityLabelDescriptor` 深档中定位：`TCityLabelDescriptor` 的实例 `update`（vtable[3] `0xdee630`）在 `0xdee78d` 取 `desc+0x14`（LabelReferentiel），`0xdee793` 调 `call [eax+0x28]`，实参是栈上拷贝的标签矩阵。对 `#113590` 调这一步 → `composition.apply 0xe67080` 遍历 4 项 → 第 [0] 项是 `#113591` → `0xe66550`（本类 apply）。`0xe67080` 的循环 `mov ecx,[esi]; mov eax,[ecx]; call [eax+0x28]; esi+=4` 本轮重新逐条核对过。

### 1.2 apply 0xe66550 做什么（EXE 静态）

对象大小 `0x14`：`+0x00` vptr、`+0x0c` 基类 `_ShortDatabaseName` 槽（ctor 清零）、**`+0x10` Camera**（ctor 清零，NDF 数据填 `TRAN[3]`）。`apply` 用 `ecx=this`，`[esp+4]=state`，`ret 4`。

令相机对象 `C` 在 `+0x140/+0x150/+0x160` 处的 3 行 4 float 为 `A/B/C`（`A=M[0], B=M[1], C=M[2]`）。逐条 SSE 读出的结果：

```text
Camera  @0x10 → 相机对象
A = [A0,A1,A2,A3]  @camera+0x140
B = [B0,B1,B2,B3]  @camera+0x150
C = [C0,C1,C2,C3]  @camera+0x160

state.row0 ← [ A0,  B0,  C0, 0 ]        ; 相机矩阵第 0 列 + w=0
state.row1 ← [-A1, -B1, -C1, 0 ]        ; 第 1 列取负 + w=0
state.row2 ← [-A2, -B2, -C2, 0 ]        ; 第 2 列取负 + w=0
state.row3 ← 原样（state+0x30 先 movups 保存，最后 movups 写回）
```

- 等价于：**取相机 3×3 块的转置，再把第 1、2 行（0-based）取负，最后把方向行的 w 置 0**；相机矩阵第 4 列（`A3/B3/C3`）从不进入 state（`0x194b300` 的常量 `(0,0,0,1.0)` 只提供零 lane）。
- 若这个相机块是常规 **world→view 旋转**（同一相机对象 `+0x188..+0x190` 是位置、`+0x194..+0x19c` 参与缩放、`+0x2dc` 是视场项；`TModernWarfareLabelTransformation` 在同一块之后继续用它们做缩放），结果就是 **row0=相机 right、row1=−up（屏幕向下）、row2=−forward（朝向观察者）**：一个完整的 view-aligned billboard 基，**不是仅绕 Y 轴**、没有 yaw-only 锁定、没有平滑/量化。
- **不读**相机位置 `+0x188..`、FOV `+0x2dc`、Scene2D、时间/全局缓存；**不缩放**（缩放由同列表的 PixelConstant `0xe66800` 做，它把 state 行 0..2 同乘一个标量）、**不平移**（PostTranslate `0xe66950` 只改行 3）、不读文字/颜色/时间/显示触发。
- 无分支、无 call、无缓存；每次 apply 都直接重写行 0..2（与本族 PixelConstant/ModernWarfare 的时间戳缓存不同）。

> 与 `TModernWarfareLabelTransformation`（0xe670b0）的 0xe671de..0xe6724c 段**逐条同形**：同样的 `0x194b300` 常量、同样的 `shufps 0x44/0xee/0x88/0xdd`、同样的行 0..2 写入和行 3 保留。差别只是 ModernWarfare 把“朝向 + 缩放 + Pre/PostTranslate”打包在一个对象里，而 FaceCam 只承担朝向这一段。

### 1.3 不是什么（容易混淆的邻居）

| 对象/类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。`Unit_T34_85M #19914` 前向闭包 295 对象与本类交集 **0**；入边只有两个 composition 的列表项。 |
| **`TLabelTransformationComposition`** | 本类的**父容器**（5 个实例中 2 个的 `Transformations[0]` 指向 #113591）；几何参数只在子对象上。 |
| **`TLabelTransformPixelConstant` #113592** | 同列表 index 1 的兄弟：负责像素恒定**缩放**（含 Camera、Scene2D）；本类不做缩放。 |
| **`TLabelTransformPostTranslate` #113593/#113603** | 同列表 index 2：负责把 `(0,0,z)` 加进平移行；本类保留平移行不动。 |
| **`TLabelTransformScaleAsInterface` #113494** | 同列表 index 3（三条链共用，0 字段）：按界面缩放系数乘 4 行；本类无字段。 |
| **`TLabelTransformVerticalFollowView` #113490** | DebugIA `#113489` 链的朝向节点（apply `0xe66ee0`）；不是本类。 |
| **`TLabelTransformVerticalQuantizedOrientation` #18612** | RuseChrono `#18604` 链的“垂直量化朝向”（`IsLabelHorizontal=True` 等 5 字段）；不是本类。 |
| **`TModernWarfareLabelTransformation` #113478/#113484/#113498/#113607** | 同父兄弟、4 个 top 实例，内联了同一相机朝向块，另有缩放/Pre/PostTranslate；3 个 debug 标签与 5 条反馈浮字用它，**不经过 composition**。 |
| **`TCityLabelDescriptor.Camera`（pid 1469）** | 同名的另一个字段：城市 descriptor 自己的相机引用，`update 0xdee67e` 用它读 `[camera+0x188/+0x18c/+0x190]` 算 `MaxDistance` 距离判定；与 FaceCam 的 Camera（pid 1460）不是同一个字段、用途不同（虽然都填 TRAN[3]）。 |
| **`TFeedbackLabelDescriptor`（5 条反馈浮字）** | 全部→`TModernWarfareLabelTransformation #113607`；改本类完全不影响它们。 |

---

## 2. 数据一览

| 项 | 值 |
|---|---|
| 类名 / class_id (0-based) / 声明属性 | `TLabelTransformFaceCam` / **253** / **1 个**：prop 1460 `Camera`（TransTableReference） |
| 实例 | **1 个**：`#113591` |
| top 标记 | **1/1 `top=False`**（父 composition 是 top=True） |
| 属性填充 | **1 / 1 = 100%**；对象只有 1 个属性 |
| 命名 | 无 `_ShortDatabaseName`、无 `ClassNameForDebug` |
| ObjectReference 出边 | **0**（前向闭包=自身，1 对象） |
| TRAN 出边 | **1**：Camera → `TRAN[3] DefaultWorld` |
| 入边 | **2**，都来自 `TLabelTransformationComposition.Transformations[0]`（#113590、#113602） |
| 列表位置 | 两条链都是 **index 0 / 长度 4**（最先执行） |
| 全族份额 | 5 个 composition、16 条列表项、11 个对象 / 9 个类；本类 **2 条 → 1 个对象**（列表项 2/16 = 12.5%，对象 1/11） |
| 祖先闭包（反向 BFS 含自身） | **6 对象 / 4 类**（见 §5.3） |
| 在 T-34 里 | **不在**：T-34 前向闭包 295 对象 ∩ 本类 = 0 |
| 与 `schema_reference.json` | L22270：`objects=1`、1 个 prop（Camera / TransTableReference / used 1 / total 1 / fill 1.0 / `TRAN DefaultWorld`） |
| 与 `UNIT_SCHEMA.md` | L558：`| TLabelTransformFaceCam | 1 | 1 | Camera |` |
| 全库 Camera 字段 | 24 个类声明 Camera；114 个已填值 **全部是 TRAN[3] DefaultWorld**（唯一 token） |

---

## 3. 声明属性（全部 1 个）

### 3.1 `Camera`（TransTableReference，prop_id 1460，1/1）

| 项 | 内容 |
|---|---|
| 类型 / native 偏移 | NDF `TransTableReference`（0xAAAAAAAA，TRAN 下标）；EXE 字段注册 **offset 0x10**，helper `0x6e7ec0`（与 `TCityLabelDescriptor.Camera` 同一个 camera-TRAN 引用 helper）；name VA `0x193b5cc` = `"Camera"` |
| EXE 注册 | 字段注册函数 `0xe65730`：`mov esi,[0x2053e78]; push 0x10; push 0; push 0x193b5cc; call 0x6e7ec0; ... call 0x5658a0`。上层字段调度 `0xe64fc0` 以 `0xe65730` 为唯一回调。 |
| 含义 | **相机对象引用**。运行时加载器把 TRAN[3] 解析成相机对象指针放在 `+0x10`；`apply 0xe66550` 开头 `mov eax,[ecx+0x10]`，随即读 `[eax+0x140]/[+0x150]/[+0x160]` 三行 4 float，重建标签朝向基。只用于**朝向**；不读相机位置/FOV。 |
| 缺省 | ctor `0xe63a90` 把 `+0x10` 清 0（NULL）。apply **没有空指针检查**（见 §8）。 |
| 典型值 | `#113591`: **`TRAN[3] DefaultWorld`**。该 token 的 `TRAN` 文本是 `DefaultWorld`。全库 24 个类 / 114 个 Camera 值都是它，无其它 token 样本。 |
| 改法 | 只能写 TransTableReference：`tran: 3` / `TRAN[3] DefaultWorld`；不是 `@id`、不是 ObjectReference。全库唯一实例 + 两份 composition 共用，改它同时影响城市/山；要单改先 clone composition 与 #113591。当前没有第二个已验证的 Camera token（换 token 未测，T-FC-03）。 |
| 相关字段（同对象/同链，不是本类字段） | 同对象的 `+0x0c` 槽（native 基类 `_ShortDatabaseName` 位置）被 ctor 清 0；该类 NDF 只声明 Camera，**不要加 `_ShortDatabaseName`/`Scene2D`/`Translation`**。 |

> 数据/类型核对：NDF `Camera` 值类型码 `0xAAAAAAAA`（TransTableReference），值是 3；`n.trans[3] == 'DefaultWorld'`。`schema_reference.json` 把它标为 `TransTableReference`，自动 meaning「摄像机引用」，与本档从 EXE 读出的用途一致。

---

## 4. 唯一实例 `#113591`

| 项 | 值 |
|---|---|
| 对象 id / 类 | `113591` / `TLabelTransformFaceCam` |
| top | `False` |
| 属性（全） | `Camera = TRAN[3] DefaultWorld`（1/1） |
| 短名 / debug 名 | 无（该类 1/1 无 `_ShortDatabaseName`、无 `ClassNameForDebug`） |
| 入边 | `#113590.Transformations[0]`、`#113602.Transformations[0]` |
| 出边 | 无 ObjectReference；1 条 TRAN（Camera） |
| 所属链 | 城市 `CityLabelReferentiel #113590`（被 #113594/#113600 共用）与山 `MountainLabelReferentiel #113602`（被 #113604 用） |

两条链**共享同一个 FaceCam 对象**：不能把 #113591 当成城市或山单独的一份。要隔离试验，需 clone 目标 composition，再把该 clone 的 `Transformations[0]` 换成 `#113591` 的 clone（或删掉）并重指目标 descriptor 的 `LabelReferentiel`。

### 4.1 两个使用者的上下文

- **城市**：`TCityLabelDescriptor #113594`（`TextStyle #113597`，FontSize=16，白色无描边，`MaxDistance=340000`）和 `#113600`（`TextStyle #113601`，FontSize=20，灰渐变 + 描边，`MaxDistance=2147483648`=2^31）。两者都 `top=True`、入边 0，各自 `LabelReferentiel → #113590`；两者还共用 `LabelManager #113595`、`LabelDrawer #113596`、`ParagraphStyle #113598`。`#113591` 的改动会**同时通过 #113590** 落到这两条标签。
- **山**：`TMountainLabelDescriptor #113604`（`MinDistance=6000`、`MaxDistance=270000`、`SymbolSize=(15,13,0)`、`SymbolBorderSize=1.0`、`TextStyle #113606`、`ParagraphStyle #113598`、`LabelManager #113595`、`LabelDrawer #113596`、`UICadreDrawer #113605`）；`top=True`、入边 0，`LabelReferentiel → #113602`。
- 三个 descriptor 都是 top-level 全局对象（0 入边），不要因“没人引用”就当死数据删。

---

## 5. 引用关系 / 拓扑

### 5.1 谁引用本类（入边 2 条）

| 来源 | 字段路径 | 目标 | 列表长度 / index | 间接使用 |
|---|---|---|---:|---|
| `#113590 TLabelTransformationComposition`（CityLabelReferentiel） | `Transformations[0]` | `#113591` | 4 / 0 | `#113594`、`#113600` TCityLabelDescriptor |
| `#113602 TLabelTransformationComposition`（MountainLabelReferentiel） | `Transformations[0]` | `#113591` | 4 / 0 | `#113604` TMountainLabelDescriptor |

全库对象属性递归扫描（126,019 对象 / **385,812 条 ObjectReference**，含 `List` / `MapList` 的 key+value / `Map`）：本类入边恰这 2 条，无其它入边、无 Map key 入边、无来自单位/模块/TGfxDescriptor 的引用。

### 5.2 本类引用谁

- **ObjectReference 出边 = 0**；前向闭包 = `{113591}`（1 对象）。
- **TRAN 出边 1**：`Camera → TRAN[3] DefaultWorld`。
- **native 父类**：`TLabelTransformation`（NDF 375 类里没有；类注册 `0xe61300` 以 `[0x2053e6c]` 为父）。同父兄弟：`TLabelTransformationComposition`、`TModernWarfareLabelTransformation`。
- **没有子对象、List、贴图、文字或时间**。

### 5.3 祖先闭包（反向 BFS，含自身：6 对象 / 4 类）

```
#113594 TCityLabelDescriptor (top, 0 入边) ─┐
#113600 TCityLabelDescriptor (top, 0 入边) ─┴ LabelReferentiel → #113590 TLabelTransformationComposition (top)
                                                              Transformations[0] → #113591 TLabelTransformFaceCam

#113604 TMountainLabelDescriptor (top, 0 入边)
  └ LabelReferentiel → #113602 TLabelTransformationComposition (top)
                          Transformations[0] → #113591 TLabelTransformFaceCam
```

统计：`TLabelTransformFaceCam`×1、`TLabelTransformationComposition`×2、`TCityLabelDescriptor`×2、`TMountainLabelDescriptor`×1。根 3 个（#113594/#113600/#113604，皆 top/0 入边）；#113590 入边 2、#113602 入边 1、#113591 入边 2。

### 5.4 共享

- **#113591 本身被 2 个 composition 共用**（入度 2）；这两个 composition 又分别被 2 条城市标签与 1 条山标签使用。**改 #113591（例如换 Camera token）会影响 3 个 label descriptor。**
- 两条链还共用 `PixelConstant #113592`（入度 2）与 `ScaleAsInterface #113494`（入度 3，还用于 Debug #113489）；`PostTranslate` 则各自独立（city #113593 z=18000，mountain #113603 z=100）。
- 要单改一条城市标签：clone #113590，不要直接改 #113591（它是两链共有）；把 #113594 或 #113600 的 LabelReferentiel 重指到 clone。
- **Camera token 是全局共享的**：TRAN[3] 被 24 个类的 114 个 Camera 字段复用；改字段值只影响本对象，改 TRAN 表本身会影响全库。

### 5.5 T-34 / 单位可达性

`Unit_T34_85M #19914` 前向闭包（递归展开 List/MapList/Map）= **295 对象**，与 #113591 交集 **0**，与 9 个 `TLabelTransform*`、4 个 `TModernWarfareLabelTransformation` 也全部 0。`core/deep_clone.py` 的 `CLONE_CLASSES`（12 个类）不含任何 TLabel* 类。本类只属于全局 3D 标签（城市名/山名），不是任何单位模块、外观或 Depiction 链成员；不要从 `/unit` 的 Modules 找它。

---

## 6. EXE 静态证据（`WarGame3.exe.orig`，只读，VA）

### 6.1 类 / 构造器 / 字段 / vtable

- **类名字符串** `TLabelTransformFaceCam` @ `0x19dde04`（ASCII），RTTI `.?AVTLabelTransformFaceCam@Eugen@@` @ `0x1f23e74`（`re_rtti.txt` L10242）。
- **类注册 `0xe61300`**：若 `[0x2053e6c]`（TLabelTransformation）为 NULL 先 `call 0xe61e00`；分配 0xac 字节的类描述符对象；`push 0; push 0x14; push 0x19dde04; push 0xe63a90; push [0x2053e6c]; call 0x54f140` → 结果存 **`[0x2053e78]`**。对象大小 **0x14**；vtable[2] `0xe678e0` 是 `mov eax,[0x2053e78]; ret` 的 getClass。
- **构造器 `0xe63a90`**：`mov ecx,[0x2053e78]; push 0x14; call 0x556f90`（分配）；`call 0x54ec90`（基类）；`[esi+0xc]=0`；`[esi]=0x19dda58`（vtable）；`[esi+0x10]=0`（Camera 缺省 NULL）。
- **字段注册 `0xe65730`**：`mov esi,[0x2053e78]; push 0x10; push 0; push 0x193b5cc ("Camera"); call 0x6e7ec0; ... call 0x5658a0`。上层字段调度 `0xe64fc0` 先调 `0xe61300` 并把 `0xe65730` 作为唯一字段回调交给 `0x56d3c0`。→ **Camera 在 `+0x10`**，TransTableReference helper `0x6e7ec0`。NDF 中也只有 1 个属性 prop 1460。
- **vtable `0x19dda58`，11 项**：`0xe5fb20, 0x5690b0, 0xe678e0, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0x55d190, 0x55d5d0, 0x563b90, 0xe66550`。slot 10（vtable+0x28）= **apply 0xe66550**，与 composition 的 `call [elem_vtable+0x28]` 严格对齐。
- 对象 0x14 字节：vptr、基类（+0xc 槽）、Camera(+0x10)；没有 NDF 未声明的可填字段/隐藏参数。

### 6.2 apply 0xe66550 逐指令

```text
00e66550  mov eax,[ecx+0x10]                ; Camera 指针
00e66553  mov edx,[esp+4]                   ; state
00e66557  movups xmm5,[eax+0x140]           ; A
00e6655e  movups xmm3,[eax+0x160]           ; C
00e66565  movaps xmm4,xmm5
00e66568  shufps xmm4,[eax+0x150],0x44       ; [A0,A1,B0,B1]
00e66570  movaps xmm1,xmm3
00e66573  shufps xmm1,[0x194b300],0x44       ; [C0,C1,0,0]
00e6657b  movaps xmm0,xmm4
00e6657e  shufps xmm5,[eax+0x150],0xee       ; [A2,A3,B2,B3]
00e66586  shufps xmm3,[0x194b300],0xee       ; [C2,C3,0,1]
00e6658e  movups xmm6,[edx+0x30]            ; 保存平移行
00e66592  shufps xmm0,xmm1,0x88              ; row0 = [A0,B0,C0,0]
00e66596  shufps xmm4,xmm1,0xdd              ; [A1,B1,C1,0]
00e6659a  xorps xmm1,xmm1
00e6659d  movups [edx],xmm0                  ; state.row0
00e665a0  xorps xmm0,xmm0
00e665a3  shufps xmm5,xmm3,0x88              ; [A2,B2,C2,0]
00e665a7  subps xmm0,xmm4                    ; row1 = -[A1,B1,C1,0]
00e665aa  subps xmm1,xmm5                    ; row2 = -[A2,B2,C2,0]
00e665ad  movups [edx+0x30],xmm6             ; 恢复平移行
00e665b1  movups [edx+0x10],xmm0
00e665b5  movups [edx+0x20],xmm1
00e665b9  ret 4
```

- 常量 `[0x194b300] = (0.0, 0.0, 0.0, 1.0)`，只用到 `0,0` 填充方向行的 w 列。**相机矩阵第 4 列未用**；`state+0x30` 的 16 字节由 `xmm6` 保存/原样恢复（含任何 w lane）。
- 无分支、无 call、无缓存；`ret 4` 只消费 1 个实参（state）。
- 该函数比同族子类短得多（没有 0x5a1000/0x1816270 的 FOV 辅助调用、没有全局 `[0x204b150]`、没有 `[0x1fddd68]` 缓存）。

### 6.3 与同族/同列表的对照

| 元素 | 证据 |
|---|---|
| `TLabelTransformationComposition::apply 0xe67080` | 循环按列表顺序 `ecx=[esi]; eax=[ecx]; call [eax+0x28]`（state 同一指针），`esi+=4`。**顺序=执行顺序**。 |
| `TLabelTransformPixelConstant 0xe66800` | 先算标量（相机视场/位置 + Scene2D span）；收尾 0xe66917..0xe66942 构造 `[s,s,s,1.0]`，分别广播成 4 行倍率：**行 0..2 同乘 s，行 3 乘 1.0**。→ 在 FaceCam 之后只做同向缩放，**不重写方向基**。若交换顺序，FaceCam 的覆盖会抹掉这个缩放（T-FC-02 未跑）。 |
| `TLabelTransformPostTranslate 0xe66950` | 只把 `(x,y,z)` 加到 state+0x30，不动方向行。 |
| `TLabelTransformScaleAsInterface 0xe66b20` | 读全局 `[0x204b150]+0x118` 的 float，4 行同乘；不重写方向基。 |
| `TModernWarfareLabelTransformation 0xe670b0` | 0xe671de..0xe6724c 是**同一组 shufps/取负**的相机朝向块；之后才做 FOV/位置缩放、RefResolution、Pre/PostTranslate。内联同一数学，但对象不在任何 composition 列表里。 |
| `TLabelTransformVerticalFollowView 0xe66ee0` | 调 `0xe67690` 计算方向后写三行 + 保留平移；与 FaceCam 目的相近但实现不同（不读相机 +0x140 块的方式未逆完）。 |
| `TLabelTransformFakePerspective 0xe665c0` | 与 ModernWarfare 同缩放块，只缩放、不做朝向；FaceCam 不做缩放。 |
| `TLabelTransformVerticalQuantizedOrientation 0xe66f10` | RuseChrono 的量化朝向（字段 5 个），不是 FaceCam；不在城市/山链。 |

### 6.4 城市标签的调用点（来自 TCityLabelDescriptor 深档）

`update`（vtable[3] `0xdee630`）：在计时器值 > `1/255` 时（`0xdee761`），`0xdee767..0xdee789` 把标签 4×4 矩阵复制到栈；`0xdee78d ecx=[desc+0x14]`（LabelReferentiel）；`0xdee793 call [eax+0x28]`（apply），实参即该矩阵。对城市链 #113590 → [0] #113591 → 0xe66550。山标签的 update 本轮没有单独逐指令复核，但它的 LabelReferentiel→#113602、[0]=#113591 以及相同的 composition 结构均已数据证实。

---

## 7. 怎么用 / 怎么改

### 7.1 从哪里进去

不是单位模块，也不在 `/unit` 的 T-34 模块表。只能按全局 3D 标签 id 进入：

- 城市：`TCityLabelDescriptor #113594 / #113600` → `LabelReferentiel #113590` → `Transformations[0] #113591`
- 山：`TMountainLabelDescriptor #113604` → `LabelReferentiel #113602` → `Transformations[0] #113591`

想看出它在哪些参数链上：城市链 `#113591 FaceCam → #113592 PixelConstant → #113593 PostTranslate(z=18000) → #113494 ScaleAsInterface`；山链把 PostTranslate 换成 `#113603(z=100)`。本类只决定**方向**。

### 7.2 改法（推荐顺序）

1. **备份** `everything.ndfbin`。
2. **只想看/调一个标签**：clone 目标 composition（如 `#113590→g_city`）；clone `#113591→g_face`（仅 1 个字段）；改 g_city 的 `Transformations[0]` 指向 g_face；把目标 descriptor（例如 `#113594`）的 `LabelReferentiel` 重指 g_city；另一个 descriptor `#113600` 留在原 `#113590` 作对照。**不要直接改共享的 #113591**（会同时影响城市与山）。
3. **想验证 FaceCam 是朝向来源**：在 g_city 的 `Transformations` 里**删除第 0 项**（clone 的列表），不 clone FaceCam 也可以；重指一条城市 descriptor；旋转/俯仰相机对比对照标签。**不要原地删**（会影响两城一山）。
4. **想调 FaceCam 参数**：没有角度/强度/开关字段；只有 `Camera`。当前唯一可用值是 `TRAN[3] DefaultWorld`，全库没有第二个 token 样本；换 Camera token 是未测实验（T-FC-03），且改共享对象会同时改城市与山。
5. **想加/删节点**：只改 clone 的 `Transformations` 列表，保持列表顺序；该列表是 `ObjectReference` 列表，元素须是 `TLabelTransformation` 行为对象（数据里只用了 9 个 TLabelTransform* 类）。是否可把本类加进别的标签链，未测（T-FC-04）。
6. **观察**：改动落到战略视图/大地图的**城市名**（#113594/#113600）与**山名**（#113604）。不会影响 RuseChrono（CommandPoint）、增援文本、DebugIA、反馈浮字（这些走别的参照系）。改完应固定镜头/分辨率、一次只动一个对象，并开启日志。

### 7.3 各字段一句话

| 字段 | 怎么改 |
|---|---|
| `Camera` | 只写 TRAN 引用：`tran: 3` / `TRAN[3] DefaultWorld`（不是 @id）。它是唯一的字段，提供相机对象；换 token 未验证。不要删（apply 无空指针检查）。 |

---

## 8. 坑

1. **不是单位模块**：不在 T-34 闭包、不在 `CLONE_CLASSES`，不要从 `Modules`、`TApparenceModelModuleDescriptor`、Depiction 链找它。
2. **严格 schema 只有 Camera 1 个字段**（prop 1460）。不要加 `Translation`、`Scene2D`、`ScalePerAltitudeConstReso`、`ConstnessFactor`、`_ShortDatabaseName`、`ClassNameForDebug`；DATA 中本类 1/1 没有短名。
3. **唯一实例 #113591 是共享的**：被 #113590（城市，2 个 descriptor 共用）与 #113602（山，1 个 descriptor）的 `Transformations[0]` 同时引用 → 改它会影响 3 条标签。只改一个标签必须 clone composition，再改该 clone 的列表，并重指单个 descriptor 的 LabelReferentiel。
4. **FaceCam 必须是列表第一位**：它无条件覆盖 state 行 0..2。放在它前面的旋转/缩放会被抹掉；把 PixelConstant 放在它后面则会把像素恒定量级抹掉（静态推断，T-FC-02）。数据两处都是 index 0，别按字母排序或随意重排。
5. **它不缩放、不平移、不改文字**：保留的是 state 平移行；缩放由 PixelConstant/FakePerspective/ScaleAsInterface 做，平移由 PostTranslate 做，文本由 descriptor 的 TextStyle/字体等决定。
6. **Camera 是 TRAN 不是 ObjectReference**：写 `TRAN[3] DefaultWorld`，不要写 `@113591` 或对象 id。全库 24 类 / 114 个 Camera 值全部是 TRAN[3]，没有可替换的第二样本；换 token 未验证。
7. **apply 没有 NULL 检查**：`mov eax,[ecx+0x10]` 之后立即读 `[eax+0x140]`；ctor 把 +0x10 清 0。删除 Camera 字段、写成解析不到的 token 或加载失败时，静态推断会在读相机矩阵时崩溃。保留 Camera 且用 TRAN[3]；未实测恢复策略。
8. **不要与 `TCityLabelDescriptor.Camera`（pid 1469，+0x24）混淆**：后者用于 `MaxDistance` 的距离判定（读相机位置 +0x188..）；本类 Camera（pid 1460，+0x10）用于朝向。两者都填 TRAN[3]，改本类字段不会改距离阈值。
9. **不影响其它标签族**：RuseChrono 用 `VerticalQuantizedOrientation #18612`；DebugIA 用 `VerticalFollowView #113490`；反馈浮字全用 `TModernWarfareLabelTransformation #113607`；其余 3 个 debug 标签用 TModernWarfare。5 条反馈、4 个 debug 中 3 个，与本类无关。
10. **它只写 3 行方向基，w=0，忽略相机矩阵第 4 列**；常量 `0x194b300=(0,0,0,1.0)` 只是给零 lane。保留平移行（含 w）。如果相机 3×3 含非单位缩放，方向基会继承这个尺度（未证）。
11. **无缓存**：每次 composition.apply 都重新计算并覆盖行 0..2；与 PixelConstant/ModernWarfare 的时间戳缓存不同。序列化/加载中字段默认值（+0x10=0）只有 ctor 证据，NDF 1/1 显式填。
12. **不要因为 #113594/#113600/#113604 入边为 0 就删**：它们是 top-level、按类枚举的全局对象；同样 #113590/#113602 是 top=True 的子容器。改动前先备份。
13. **文档/社区没有字段级说明**：旧 03-visual/00-overview/UNIT_AUTHORING_GUIDE 无命中；rd_mod DATA_MODEL L285 只列浮动标签族；Toolkit visuals.md 41 行无相关词。不要根据名字「FaceCam」猜它=相机参数（没有 FOV/位置字段）。

---

## 9. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

> 未启动游戏；以下只是规格，`tests` 的完整文本见同名 JSON。所有实验先备份 everything.ndfbin，只改 clone，一次只改一个变量。

| id | 状态 | 规格（摘要） | 判读 |
|---|---|---|---|
| **T-FC-01** | not_run | clone #113590→g_city；从 g_city.Transformations 删除 [0]（#113591）；#113594.LabelReferentiel→g_city，#113600→原 #113590、#113604→原 #113602 作对照；战略视图旋转 45°/90°、俯仰变化截图。 | 只有 #113594 的 16px 白字城市标签不再面向镜头（#113600 的 20px 描边标签正常）→ FaceCam 是 billboard 来源且 clone 隔离有效；两者一样 → 初始矩阵或其它步骤已朝向/标签未显示。 |
| **T-FC-02** | not_run | clone #113590→g_city；把 [FaceCam,PixelConstant] 交换成 [PixelConstant,FaceCam]（clone #113591→g_face 替换 [0]）；只重指 #113594。固定角度 3 档距离截图。 | 若 #113594 标签不再随距离按 PixelConstant 缩放（尺寸固定/异常）而 #113600 正常 → FaceCam 覆盖行 0..2、抹掉前序缩放、顺序必须保持；无变化 → 复查 PixelConstant 写法和缩放栈。 |
| **T-FC-03** | not_run | clone #113590→g_city、#113591→g_face；把 g_face.Camera 从 TRAN[3] 改为非相机 token（如 TRAN[1] M3D），g_city[0] 指 g_face，#113594 重指；#113600 留原链。带日志启动，进战略视图。 | 消失/崩溃/日志报相机解析失败 → Camera 必须指向相机对象且 TRAN[3] 是当前唯一可选项；若仅朝向异常 → 换 token 也可解析，记录。可能崩溃，必须先备份。 |
| **T-FC-04** | not_run | clone #113489→g_dbg；在 VerticalFollowView #113490 之后插入 clone 的 #113591（g_face）→ [VFF, g_face, FakePerspective, Post, Pre, Scale]；#113496.LabelReferentiel→g_dbg，开启 debug IA 标签并旋转相机；再做一组放在列表末尾（ScaleAsInterface 后）。 | 若 debug 标签改为完全随相机朝向且两组表现不同 → FaceCam 可移植、覆盖前面所有方向行、顺序敏感；完全无变化/消失 → 该链被别的元素或渲染层覆盖，或 debug 标签未开启。 |
| **T-FC-05** | not_run | clone #113590→g_city、#113591→g_face；删除 g_face 的 Camera 属性（ctor 默认 +0x10=0）；g_city[0] 指 g_face，#113594 重指，带日志启动。 | 第一次 update 崩溃（预期读 [0x140]）→ 证实无 NULL 检查、Camera 必须填；不崩溃且显示正常 → 另有兜底/默认相机，与静态读法不符，需记录。 |

---

## 10. 未知项 / open questions

1. **相机矩阵的命名/约定**：`+0x140/+0x150/+0x160` 的 3×3 块是否是 world→view 视图旋转（row-vector 约定）？本轮只从 apply 的 shuffle/取负得出「方向基 = 该块转置、后两行取负」；相机类/字段无符号名。若它是别的坐标系，「row0=right、row1=−up、row2=−forward」的解释要改。
2. **行长/正交性**：写入的行 0..2 的 w=0；相机 3×3 是否正交、是否含非单位缩放未实测。若含缩放，标签方向基会继承该缩放并与 PixelConstant 相乘。
3. **apply 之前的初始矩阵**：`TCityLabelInstance` ctor 从外部拷贝 4×4 矩阵（inst+0x20..0x5f），update 再复制到栈；在 FaceCam 之前矩阵的行 0..2 是什么朝向未追清 → 所以删除 FaceCam 的实际观感未证（T-FC-01）。
4. **山标签调用点**：城市 update 的 `0xdee78d/0xdee793` 已核实；山 #113604 的 update 调用点没有单独逐指令确认（数据/结构同构，但未实证）。
5. **FaceCam 能否移植到别的 composition**（如 DebugIA #113489、RuseChrono #18604）或新建组合，是否会被后续 VerticalFollowView/VerticalQuantizedOrientation 覆盖？数据无样本（T-FC-04）。
6. **Camera token 换值**：全库 24 类 / 114 个 Camera 字段都用 TRAN[3]；没有第二样本。换 token 是崩溃、解析失败、还是换相机，未知（T-FC-03）。
7. **Camera 缺失/解析失败**：ctor 置 +0x10=0，apply 无 NULL 检查；加载器是否兜底、崩溃点是 [0x140] 读取还是更早，均未运行验证（T-FC-05）。
8. **是否所有 city/mountain 标签都能同时看到**：#113594/#113600 共用一个 composition + 一条 FaceCam；两条的字体/字号/距离不同，实机何时显示、update 进入 `alpha>1/255` 分支后本类才执行（City 深档的 T-CITYLABEL 实验未跑）。
9. **视觉上的完整 billboard**：前 3 行都来自相机，没有 Y-only 锁定或倾斜限制；文本在极端俯仰/滚动下是否倒置/镜像、动态变化是否抖动，未实机。FaceCam 自身没有平滑过渡。
10. **`_ShortDatabaseName`**：native 基类在 +0xc 有槽、ctor 清 0，但 NDF 本类未声明它（对象也未填）。强行往实例加 `_ShortDatabaseName` 是否被加载器接受/是否有调试用途未知（严格 schema 不应尝试）。

---

## 11. 证据与来源

### 11.1 数据（只读复算）

- `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）：375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top / 385,812 条 ObjectReference。用 `core/ndf.py` 只读加载；`%TEMP%\fct_*.py` 复核。
- `TLabelTransformFaceCam`：class id 253；1 个 prop（pid 1460，Camera，TransTableReference）；1 个实例 **#113591**，`top=False`，1/1 填充，值 `TRAN[3] DefaultWorld`；无短名、无 debug 名。
- 入边 2：#113590、#113602 的 `Transformations[0]`；出边 ObjectReference 0、TRAN 1。前向闭包 1；祖先闭包 6 对象 / 4 类：`TLabelTransformFaceCam`×1、`TLabelTransformationComposition`×2、`TCityLabelDescriptor`×2、`TMountainLabelDescriptor`×1。
- 与 `data/reports/schema_reference.json` L22270 的 objects=1 / Camera（used 1, total 1, fill 1.0, sample `TRAN DefaultWorld`）一致；`docs/UNIT_SCHEMA.md` L558 一致；`docs/modules/deep/TGfxProperties.md` L28 的类索引 253 相邻核对一致。
- 全库 Camera 字段：24 个类声明，114 个值全为 TRAN[3] DefaultWorld（无第二种 token）。
- 家族/共享：#113590 ← #113594/#113600；#113602 ← #113604；两条链共用 #113591（2 入边）、#113592（2）、#113494（3），PostTranslate 各自独立。#113494 也在 Debug #113489 链。
- T-34 #19914 前向闭包 295 ∩ 本类 = 0；`CLONE_CLASSES` 无 TLabel*。

### 11.2 EXE（只读静态，未运行）

- `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，imagebase 0x400000，Build 131544）。
- 类注册 `0xe61300`（父 [0x2053e6c] TLabelTransformation；name 0x19dde04；工厂 0xe63a90；size 0x14；class desc [0x2053e78]）；ctor `0xe63a90`；字段注册 `0xe65730`（Camera offset 0x10，name 0x193b5cc，helper 0x6e7ec0）；字段调度 `0xe64fc0`。
- vtable `0x19dda58`（11 项；[10]=0xe66550 apply）；`0xe678e0` getClass 返回 [0x2053e78]；RTTI 名在 `re_rtti.txt` L10242。
- apply `0xe66550` 的 26 条指令见 §6.2；常量 `[0x194b300]=(0,0,0,1.0)`；`ret 4`；无分支/call/缓存。
- composition apply `0xe67080`（循环 `call [elem_vtable+0x28]`）；PixelConstant `0xe66800` 收尾把行 0..2 同乘 s、行3×1（0xe66917..0xe66942）；PostTranslate 0xe66950 只改 state+0x30；ScaleAsInterface 0xe66b20 四行同乘全局系数；ModernWarfare 0xe670b0 的 0xe671de..0xe6724c 与 FaceCam 同形。
- 城市 descriptor 的调用点：`TCityLabelDescriptor` update `0xdee78d` / `0xdee793`（见 TCityLabelDescriptor 深档 §4.4）。

### 11.3 文档 / 社区（查过什么）

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案规格）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.4（TransTableReference vs ObjectReference、严格 schema、弱类型引用）。
- [schema_reference.json](../../../data/reports/schema_reference.json) L22270；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L558；`re_rtti.txt` L10242。
- [TLabelTransformationComposition.md](TLabelTransformationComposition.md)（5 个 composition / 16 条列表项；§7 的 apply 循环、子对象 apply 表）；[TLabelTransformPostTranslate.md](TLabelTransformPostTranslate.md)（3 个 PostTranslate 的 z 与 index 2）；[TModernWarfareLabelTransformation.md](TModernWarfareLabelTransformation.md)（同形朝向块）；[TCityLabelDescriptor.md](TCityLabelDescriptor.md)（L229–235、L320–330；#113590 的 4 项链、`0xdee78d/0xdee793`）；[TDebugLabelDescriptor.md](TDebugLabelDescriptor.md)（3×ModernWarfare + 1×composition）；[TFeedbackLabelDescriptor.md](TFeedbackLabelDescriptor.md)（5 条全→#113607）。
- 旧浅层：`docs/modules/03-visual.md`、`docs/modules/00-overview.md`、`docs/UNIT_AUTHORING_GUIDE.md` 对 FaceCam/LabelTransform/LabelReferentiel 0 命中（所以本类没有旧表可抄）。
- 社区仓库：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285 只列 3D 浮动标签族（点名 TFeedbackLabelDescriptor(5)、TRuseChronoLabelDescriptor(4)、TModernWarfareLabelTransformation(4)，未提本类）；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` L1–41 通读，无 LabelTransform/FaceCam 相关。web_search 4 个查询（2026-12-22）无相关字段级资料。

### 11.4 状态说明

- 结构、数量、唯一实例、全部字段值、入出边、祖先闭包、T-34 可达性：**确定**（只读全量复算）。
- Camera 的 native 偏移 0x10、构造器默认 NULL、vtable、apply 的每条 SSE 指令与矩阵元素关系：**确定**（EXE 静态）。
- 「完整 billboard」是对代码（读相机朝向后覆写 3 行）与类名/同形 ModernWarfare 的解释；**视觉观感、正负方向、token 替换、缺失 Camera 的崩溃、山标签调用点**：未实测；所以 `status=needs_test`。
