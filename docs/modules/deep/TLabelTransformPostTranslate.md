# TLabelTransformPostTranslate · 标签变换·后平移（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/计数/全部字段值/入出边/EXE 静态；视觉数值未实测）
> 作者 `deep-posttranslate` ｜ 更新 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性）
> EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，Build 131544，imagebase `0x400000`）只读 pefile+capstone。
> **未启动游戏、未改 NDF。** `tests` 只是实验规格（全部 `not_run`）。

---

## 0. 一句话

**TLabelTransformPostTranslate 是 3D 浮动标签变换管线里的“后平移”叶子节点**：只声明一个 `Translation`（Vector）字段，`apply` 把它直接加到标签 4×4 矩阵的**平移行**（`state+0x30`），不乘当前方向/缩放基。全库 **3 个实例**，分别挂在 DebugIA / City / Mountain 三套 `LabelReferentiel` 的 `Transformations[2]`，z 分别为 **1000 / 18000 / 100**（x=y=0）。

---

## 1. 它做什么 / 不是什么

### 1.1 在标签管线里的位置

`TLabelTransformationComposition` 是标签的“参照系/变换管线”容器：`Transformations` 是一个弱类型 `ObjectReference` 列表，运行时装 `refptr<TLabelTransformation>` 子类，`composition.apply`（`0xe67080`）按列表顺序对**同一个矩阵状态**逐项 `call [element_vtable+0x28]`。

本类是列表里一种**叶子变换**（不是描述符、不是单位模块）：

```
TCityLabelDescriptor #113594 / #113600 (top=True, 0 入边)
  └ LabelReferentiel → #113590 TLabelTransformationComposition  (CityLabelReferentiel)
        Transformations (ordered)
          [0] #113591 TLabelTransformFaceCam            Camera=TRAN[3] DefaultWorld
          [1] #113592 TLabelTransformPixelConstant      Camera, Scene2D=TRAN[192]
          [2] #113593 TLabelTransformPostTranslate      Translation=(0,0,18000)   ← 本类
          [3] #113494 TLabelTransformScaleAsInterface   (0 属性)
```

本类**只存一个 Vector**；没有相机、场景、缩放、朝向，也不管文字/颜色/时间/显示触发。

`apply` 的静态读法（`0xe66950`）：从 `this+0x10` 读 x/y、`this+0x18` 读 z，经 `shufps 0x44` 组成 `[x,y,z,z]`，`addps` 到 `state+0x30` 的 16 字节平移行，再 `movups` 写回；`ret 4`。**没有条件分支，不读矩阵 row0..2，不读相机**——所以相对 `TLabelTransformPreTranslate` 是“后/输出空间”的平移：Pre 用当前矩阵行 `x*row0 + y*row1 + z*row2` 做局部→状态空间变换；Post 只是把向量加到平移行。

```
PostTranslate 0xe66950:
    movss  xmm3, [ecx+0x18]        ; z
    mov    eax,  [esp+4]           ; state 指针（4×4 矩阵）
    movsd  xmm2, [ecx+0x10]        ; x,y
    movlhps xmm3, xmm3
    shufps xmm2, xmm3, 0x44        ; xmm2 = [x, y, z, z]
    addps  xmm2, [eax+0x30]        ; 加到平移行
    movups [eax+0x30], xmm2
    ret    4
```

> ⚠️ 精确细节：`shufps 0x44` 的第四 lane 取的是 **z**（不是 0），所以 `state+0x30` 的第 4 分量也 `+z`。若下游把它当齐次 `w` 做除法，语义会变；本轮没找到该矩阵的消费点，见 §11。这一点对“改大数值”的试验尤其要先小步。

### 1.2 不是什么（容易混淆的邻居）

| 对象/类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。`Unit_T34_85M #19914` 前向闭包 295 对象，与本类 3 个实例交集 **0**；全库入边只有 label 链，无 unit/module/depiction 入口。 |
| **`TLabelTransformationComposition`** | 本类的**父容器**（3 个 composition 的 `Transformations[2]` 各指向一个本类对象）。本类只提供“一步”，几何参数在子对象上。 |
| **`TLabelTransformPreTranslate` #113493** | 同族“前平移”，字段也叫 `Translation`，但 prop_id 是 **1451**，apply 是 `0xe66ad0`（乘 row0..2）；值是 `(0,-50,0)`，只在 Debug 链且在本类之后执行。 |
| **`TLabelTransformPostTranslateForArea` #18613** | 另一个 NDF 类（class_id 75），native 派生自本类；apply 与本类**同地址 `0xe66950`**；但 NDF 只声明 `_ShortDatabaseName=LabelTranslateForArea`、**没有 Translation**（ctor 清零）。用在 #18604[1]、#18609[0]（CommandPoint/增援文本），**不计入本类 3 实例**。 |
| **`TModernWarfareLabelTransformation.PostTranslate`** | 另一个类（class_id 240）自己的 Vector 字段：4 个 top 实例 #113478/#113484/#113498/#113607 的值是 200/800/200/1000。它们不在任何 composition 列表里，**不是**本类实例。 |
| **`TFeedbackLabelDescriptor` 的 5 条反馈字** | 全部指向 `TModernWarfareLabelTransformation #113607`，完全不经过本类。 |
| **`TLabelTransformPixelConstant` / `FakePerspective` / `FaceCam` 等** | 同列表的兄弟节点（各自的 Camera/Scene2D/常量字段**不能**写到本类上）。 |

---

## 2. 数据一览

| 项 | 值 |
|---|---|
| 类名 / class_id / 声明属性 | `TLabelTransformPostTranslate` / 245 / **1 个**：prop 1450 `Translation`（Vector, 0x0B） |
| 实例 | **3 个**：`#113492`、`#113593`、`#113603` |
| top | **3/3 `top=False`**（挂在 top=True 的 composition 下） |
| 属性填充 | **3 / 3 = 100%**；每个对象只有 1 个属性 |
| 命名 | 3/3 **无** `_ShortDatabaseName`、**无** `ClassNameForDebug` |
| 出边 | **0 条 ObjectReference、0 条 TRAN**（唯一字段是标量 Vector）|
| 入边 | **3 条**，全部来自 `TLabelTransformationComposition.Transformations[2]`（入度各 1） |
| 列表位置 | **3/3 都是 index 2**（不是末尾）；列表长度 5 / 4 / 4 |
| 全列表份额 | 5 个 composition 的 `Transformations` 共 **16 条**列表项 → **11 个对象 / 9 个类**；本类占 **3 条 / 3 个对象**（3/16）；`PostTranslateForArea #18613` 另占 2 条（1 个对象） |
| 祖先闭包（反向 BFS 含自身） | 合并 **12 对象 / 7 类** |
| 在 T-34 里 | **不在**：T-34 前向闭包 295 对象 ∩ 本类 3 对象 = 0 |
| schema_reference | 条目 `objects=3`、1 prop、`used=3 / fill=1.0`、3 samples 正是这三组值（自动 meaning 是“平移（直译）”） |

---

## 3. 声明属性（全部 1 个）

### 3.1 `Translation`（Vector，prop_id 1450，3/3）

| 项 | 内容 |
|---|---|
| 类型 / 偏移 | NDF `Vector`（0x0B，3 个 float，12 B）；EXE 字段注册偏移 **0x10**（`+0x10..+0x1b`） |
| EXE 注册 | 函数 `0xe658a0` 用 class desc `[0x2053e98]` 注册 name `"Translation"`、offset 0x10、helper `0x544c60`（Vector） |
| 含义 | **后平移向量**。`apply 0xe66950` 直接加到 state+0x30 的平移行（`[x,y,z,z]`，`addps`），**不乘当前方向/缩放基**，也不读相机/场景。 |
| 缺省 | native 工厂 `0xe63d00` 把 `+0x10/+0x14/+0x18` 清零 → 缺省 `(0,0,0)`（NDF 3/3 都有显式值）。 |
| 典型值 | #113492 `(0,0,1000)`（DebugIA）；#113593 `(0,0,18000)`（城市，两条 descriptor 共用）；#113603 `(0,0,100)`（山）。3/3 都是 **x=y=0、z>0**，z 比 180:10:1。 |
| 改法 | 只能写 3 个 float；改高低先动 z。单位/正方向未实测。**#113593 经 #113590 被两条城市标签共用**——要单改先 clone（§8）。本类只允许这一个字段，不能加 Camera/Scene2D/ConstnessFactor 等。 |
| 取证 | NDF 3 实例均只有这一项；EXE 字段 offset=0x10；apply 读 +0x10/+0x18。schema_reference 的样本与 NDF 完全一致。 |

> 同库里 `Translation` 这个**字段名**只在本类 3 对象和 `TLabelTransformPreTranslate #113493`（prop 1451）上出现；prop_id 不同，是不同类的独立声明（NDF 无属性继承）。

---

## 4. 三个实例全表

| id | Translation | 父 composition（短名） | 列表 index / 长度 | 谁最终用它 |
|---:|---|---|---:|---|
| **113492** | `(0.0, 0.0, 1000.0)` | #113489 `DebugLabelReferentiel` | 2 / 5 | DebugIA 标签：`TWorldConstantes #115029.GfxTextDebugIA` → `TGfxDescriptorDebugLabel #113495` → `TDebugLabelDescriptor #113496` → #113489 |
| **113593** | `(0.0, 0.0, 18000.0)` | #113590 `CityLabelReferentiel` | 2 / 4 | **两条**城市标签：`TCityLabelDescriptor #113594` 与 `#113600`（两者都 top、0 入边） |
| **113603** | `(0.0, 0.0, 100.0)` | #113602 `MountainLabelReferentiel` | 2 / 4 | 山标签：`TMountainLabelDescriptor #113604`（top、0 入边） |

三条链的完整节点顺序（顺序 = apply 顺序）：

- **Debug (#113489, len 5)**：`[0] #113490 VerticalFollowView → [1] #113491 FakePerspective → [2] #113492 PostTranslate → [3] #113493 PreTranslate → [4] #113494 ScaleAsInterface`
- **City (#113590, len 4)**：`[0] #113591 FaceCam → [1] #113592 PixelConstant → [2] #113593 PostTranslate → [3] #113494 ScaleAsInterface`
- **Mountain (#113602, len 4)**：`[0] #113591 FaceCam → [1] #113592 PixelConstant → [2] #113603 PostTranslate → [3] #113494 ScaleAsInterface`

**注意**：本类在三条链中都**不是最后一个**。后面还有 `ScaleAsInterface`（3/3；若全局 `[0x204b150]+0x118` 的 float 非 0，会把矩阵 4 行同乘该系数，见 §6）以及 Debug 链的 `PreTranslate`（把 `(0,-50,0)` 用当前 row0..2 变换后加到同一平移行）。因此这里加的位移会被后续步骤再处理，不能当作最终像素位移的唯一项。

### 4.1 上下文补充

- #113594：`LabelManager #113595`、`LabelDrawer #113596`、`LabelReferentiel #113590`、`TextTypeface TRAN[199] TIR_Missile`、`TextStyle #113597`、`ParagraphStyle #113598`、`Camera TRAN[3] DefaultWorld`、`FadeTime 0.5`、`MaxDistance 340000.0`。
- #113600：同上的 manager/drawer/ref/style/para/camera/fade，但 `TextTypeface TRAN[202] FX_Tir_bombe`、`TextStyle #113601`、`MaxDistance 2147483648.0`（2^31，近似无限）。
- #113604（山）：`LabelManager #113595`、`LabelDrawer #113596`、`LabelReferentiel #113602`、`UICadreDrawer #113605`、`TextTypeface TRAN[202] FX_Tir_bombe`、`TextStyle #113606`、`ParagraphStyle #113598`、`Camera TRAN[3] DefaultWorld`、`FadeTime 0.5`、`MinDistance 6000.0`、`MaxDistance 270000.0`、`SymbolSize (15,13,0)`、`SymbolBorderSize 1.0`。
- #113496（DebugIA）：`UI3DLayer TRAN[61] Zoom12bis`、`TextureDrawer TRAN[193] Fx_Deplacement_Boat_Center`、`LabelReferentiel #113489`、`Typeface TRAN[194] ToVector`、`TextStyle #113487`、`ParagraphStyle #113482`、`TextureBG #113497`、`DefaultColor (128,128,128,128)`、`DefaultLineColor (255,255,255,255)`、`Margins (5,3)`。

---

## 5. 引用关系 / 拓扑

### 5.1 谁引用本类（入边 3 条，来自 3 个 composition）

| 来源 | 字段路径 | 目标 | 额外入边 |
|---|---|---|---:|
| #113489 `TLabelTransformationComposition` | `Transformations[2]` | #113492 | 1（#113496.LabelReferentiel） |
| #113590 `TLabelTransformationComposition` | `Transformations[2]` | #113593 | 2（#113594、#113600.LabelReferentiel） |
| #113602 `TLabelTransformationComposition` | `Transformations[2]` | #113603 | 1（#113604.LabelReferentiel） |

全库扫描：126,019 个对象、**385,812 条** ObjectReference（递归含 `List` / `MapList` 的 key+value / `Map`）。3 个实例的入边**各恰好 1 条**，除此之外无任何引用。

### 5.2 本类引用谁

- **ObjectReference 出边 = 0**（3/3）；**TRAN 出边 = 0**（3/3）。没有子对象、列表、贴图。
- 唯一数据是 3 个 float 的 `Translation`（标量），不是对象引用。
- 前向闭包（递归展开列表）= 只有自身（1 个对象）。

### 5.3 祖先闭包（反向 BFS，含自身，合并 12 对象 / 7 类）

```
#115029 TWorldConstantes (top, 0 入边)
  └ GfxTextDebugIA → #113495 TGfxDescriptorDebugLabel (top)
        └ DebugLabelDescriptor → #113496 TDebugLabelDescriptor
              └ LabelReferentiel → #113489 TLabelTransformationComposition (top)
                    └ Transformations[2] → #113492 TLabelTransformPostTranslate

#113594 TCityLabelDescriptor (top, 0 入边) ─┐
#113600 TCityLabelDescriptor (top, 0 入边) ─┴ LabelReferentiel → #113590 TLabelTransformationComposition (top)
                                                                    └ Transformations[2] → #113593 TLabelTransformPostTranslate

#113604 TMountainLabelDescriptor (top, 0 入边)
  └ LabelReferentiel → #113602 TLabelTransformationComposition (top)
        └ Transformations[2] → #113603 TLabelTransformPostTranslate
```

### 5.4 共享

- **本类叶子本身不共享**：3 个对象入度都 = 1，各自只被一个 composition 列表引用。
- **间接共享（改前必须知道）**：
  - `#113593` 的父 composition `#113590` 被 **2 条城市标签**共用（#113594、#113600）→ 原地改 #113593 会同时改变两条城市标签。
  - `#113492` 的父 `#113489` 只被 #113496 用（DebugIA 一条）。
  - `#113603` 的父 `#113602` 只被 #113604 用（山）。
  - 同列表里真正共享的是 `#113494 ScaleAsInterface`（3 条链）、`#113591 FaceCam`×2、`#113592 PixelConstant`×2（见 composition 档）；不是本类字段。

### 5.5 T-34 / 单位可达性

`Unit_T34_85M #19914` 前向闭包 295 个对象 ∩ 本类 3 个实例 = **0**。本类所在链从 `TWorldConstantes`（DebugIA）或 top-level 的 city/mountain descriptor 出发，全库入边扫描没有 unit/module/TGfxDescriptor 直接引用；**不要从 `Modules` 查**，`core/deep_clone.py` 的 CLONE_CLASSES 也不含本类。仅在 `/unit` 的“对象引用视图”里按 id 或全局标签链进入。

---

## 6. EXE 静态证据（只读反汇编，未运行）

### 6.1 类、vtable、apply

| 项 | 值 |
|---|---|
| 类名串 | VA `0x19ddfd4` = `TLabelTransformPostTranslate` |
| RTTI | COL `0x1be9870` → type descriptor `0x1f24018` → name `0x1f24020` `.?AVTLabelTransformPostTranslate@Eugen@@`（`re_rtti.txt` L10250） |
| 类注册 | `0xe615c0` 函数（若 `[0x2053e6c]==0` 先 `call 0xe61e00` 建 TLabelTransformation）：以 `[0x2053e6c]` 为父，name `0x19ddfd4`、factory `0xe63d00`、size `0x1c` → 全局 `[0x2053e98]` |
| vtable | **`0x19ddbd8`**；`apply` 在 **vtable+0x28 = `0xe66950`** |
| 字段注册 | `0xe658a0`：class desc `[0x2053e98]`，name `"Translation"`，offset **0x10**，helper `0x544c60` |
| 工厂/默认 | `0xe63d00`：alloc `0x1c`，置 vptr `0x19ddbd8`，清 `+0xc`、`+0x10`、`+0x14`、`+0x18` → 默认 `Translation=(0,0,0)`、`_ShortDatabaseName` 指针=0 |

`apply` 的 8 条指令见 §1.1。关键点：

- 直接 `addps` 到 `[eax+0x30]`（平移行），**不读 row0..2** → 不受前面 FaceCam/PixelConstant/FakePerspective 的**朝向**影响（至少不会旋转/投影）。
- 与 `TLabelTransformPreTranslate` 0xe66ad0 对比：Pre 是 `row3 + x*row0 + y*row1 + z*row2`（局部向量）。
- `TLabelTransformationComposition::apply`（0xe67080）循环 `ecx=[esi]; eax=[ecx]; call [eax+0x28]`，说明本类是被列表循环调用的**多态一步**。

### 6.2 后续步骤对它的影响（静态推断）

- 三条链的 index 2 之后都有 `#113494 TLabelTransformScaleAsInterface`（apply `0xe66b20`）：它取 `eax=[0x204b150]`，若非空且 `[eax+0x118]!=0`，就 `mulps` 把 **state 的 4 行**都乘以该 float。因此本类加到平移行的位移会被这个界面缩放**一起乘**（运行时系数值未知）。
- Debug 链 index 3 还有 `#113493 PreTranslate`（`(0,-50,0)`）：再往同一平移行加上 `-50 * row1`（方向受前面朝向影响）。
- 所以“PostTranslate 的 Translation 就是最终位移”只在后续步骤为恒等时成立；试验要留对照（T-PT-03）。

### 6.3 邻居的 EXE 对照

- **PostTranslateForArea**：类注册 `0xe61693..0xe616ea` 以 `[0x2053e98]`（PostTranslate）为父（**native 派生**）、name `0x19de000`、factory `0xe63d90`、global `[0x2053e9c]`；vtable `0x19ddc08`，apply +0x28 也是 **`0xe66950`**；工厂清 `+0xc`、`+0x10..+0x18`。NDF 只声明 `_ShortDatabaseName` → 当前数据下静态为零位移。
- **TModernWarfareLabelTransformation**：vtable `0x19ddd58`（COL `0x1be9b94`），apply `0xe670b0`；末尾同样 `shufps 0x44` + `[x,y,z,z]` 加平移行，但读的是 `+0x38/+0x40`（它自己的 `PostTranslate` 字段），不是本类 +0x10/+0x18。
- **TLabelTransformPostTranslate** 是 16 个 native `TLabelTransform*` 类之一；实际 NDF 只实例化 9 个类（另 7 个见 composition 档 §7.3）。

---

## 7. 典型样本 / 值分布

| 统计 | 值 |
|---|---|
| 实例数 | 3 |
| Translation 填充 | 3/3（100%）；3 个 distinct 值 |
| x 分量 | 3/3 = 0.0 |
| y 分量 | 3/3 = 0.0 |
| z 分量 | 100.0 / 1000.0 / 18000.0 各 1；全为正 |
| z 比例 | 城市 : DebugIA : 山 = 180 : 10 : 1 |
| 分布位置 | 3/3 位于各自 Transformations 的 index 2（列表长度 5/4/4） |
| 入度 | 各 1；来源全是 composition 列表 |
| 出度 | 0 |

**样本解读（明确是推测）**：三个 z 都是整数且从 100 到 18000 跨越两个数量级；若按厘米理解是 1m / 10m / 180m，语义上像“抬高标签”（城市名需要抬得比山名/调试字高），但没有单位证据。不要把它当“米”写进结论。同链 descriptor 的 MaxDistance（城市 340000 / 2^31，山 6000/270000）本身单位也未确认，不能拿来反推。

---

## 8. 怎么用、怎么改

### 8.1 从哪里进去

本类**没有单位入口**，只能从全局 3D 标签链或直接 id 进入：

- 城市：#113594 / #113600 `TCityLabelDescriptor` → `LabelReferentiel` #113590 → `Transformations[2]` **#113593**
- 山：#113604 `TMountainLabelDescriptor` → #113602 → `Transformations[2]` **#113603**
- DebugIA：#115029 `TWorldConstantes.GfxTextDebugIA` → #113495 → #113496 `TDebugLabelDescriptor` → #113489 → `Transformations[2]` **#113492**

### 8.2 改一条 vs 改全局

**只改一条（隔离实验/单条城市标签）**：

1. clone 目标 composition（如 `#113590` → `g_city`）；
2. clone 要改的叶子（`#113593` → `g_post`），在 clone 上改 `Translation`；
3. 把 `g_city.Transformations[2]` 换成 `g_post`；
4. 把目标 descriptor 的 `LabelReferentiel` 重指 `g_city`（如只改 `#113594`，保留 `#113600 → #113590` 作对照）；
5. 不要动其它引用者。

**直接改（影响它的全部使用者）**：

- #113593：影响 **#113594 与 #113600 两条城市标签**（共享 #113590）。
- #113492：只影响 DebugIA（#113489 唯一入边 #113496）。
- #113603：只影响山（#113602 唯一入边 #113604）。
- 先备份 NDF；只动一个变量。

### 8.3 参数怎么调

- 位置偏移：只改 `Translation.z`；起步用 +10% / −10%（城市 18000 → 20000/16200；Debug 1000 → 1100/900；山 100 → 110/90）。
- 想验证 x/y：从 `(0,0,z)` 改成 `(1000,0,z)` / `(0,1000,z)`，同一镜头对比（T-PT-02）。
- 显式零位移：clone 后写 `(0,0,0)`，或从列表移除该节点（需另验证是否与零等价，T-PT-05）。
- 本类无 `_ShortDatabaseName`、无其它可调字段；缩放/朝向不在本类改。

### 8.4 改完该看哪里

| 改动 | 观察 |
|---|---|
| #113593 / g_city 链 | 战略地图/大地图上**城市名标签**（两条 descriptor：MaxDistance 340000 vs 2^31；是否同时显示待确认） |
| #113603 | **山名标签**（MinDistance 6000 / MaxDistance 270000） |
| #113492 | **DebugIA 标签**（需触发/开启 debug IA 文本，见 TDebugLabelDescriptor 档） |
| 任何本类改动 | **不会**改 TFeedbackLabelDescriptor 的 5 条浮字（用 #113607）、其余 3 个 debug 标签（用 TModernWarfare 类）或任何单位的模块/属性 |

---

## 9. 坑

1. **不是单位模块**：不在 T-34 闭包，也不在任何 unit/module/depiction 引用链里；3 个对象都 `top=False`，是挂在 top=True composition 下的子对象，不要按 top/枚举找。
2. **严格 schema 只有 1 个属性**：`Translation`（prop 1450）。不要加 Camera、Scene2D、ConstnessFactor、`_ShortDatabaseName`（这是别的节点/基类的字段；本类 NDF 未声明）。
3. **index 2 不是末尾**：3/3 链后面都有 `ScaleAsInterface #113494`；Debug 还有 `PreTranslate #113493`。本类位移会被后续节点再变换/缩放（静态读法见 §6.2）。别把改完的像素差全归给 z。
4. **间接共享**：#113593 所挂的 #113590 被 #113594 与 #113600 两条 city descriptor 共用 → 原地改影响两条；要单改先 clone composition+叶子。Debug #113492 与山 #113603 各自唯一。
5. **叶子本身不共享**（入度各 1）；别把“入度 1”误读成“不会影响多个标签”——间接共享在上一层。
6. **不要与 `TLabelTransformPreTranslate` 混**：同名 `Translation` 但 prop_id 1451、apply 0xe66ad0、值 `(0,-50,0)`，且它在 Debug 链里排在本类**之后**。
7. **不要与 `TModernWarfareLabelTransformation.PostTranslate` 混算**：那是 4 个另一类 top 对象的字段（200/800/200/1000），不在任何 composition 列表。
8. **`TLabelTransformPostTranslateForArea #18613` 不计入本类**：另一个 NDF 类（class 75），native 派生自本类、apply 同 0xe66950，但只声明 `_ShortDatabaseName`，Translation 缺省 0（工厂清零）。不要把它当可配位移节点。
9. **Vector 类型**：3 个 float；不能写 @id/字符串/List。x/y 实例全为 0，没样本；单位/正方向（z 是上还是前）未实测，不要直接当“米”。
10. **w lane 细节**：`shufps 0x44` 把 z 复制到第 4 lane，所以 state+0x30 第 4 分量也 +z（不是 +0）。若下游按齐次 w 用会改变结果；未找到消费点。改大数值前先小步。
11. **缺省/零**：工厂把 Translation 清零；NDF 3/3 有显式值。`(0,0,0)` 或删除节点是否完全等价需 T-PT-05；不要假设删除一定安全。
12. **先备份**：改任何 NDF 前备份 `everything.ndfbin`；测试时只动一个对象/字段，避免同时改 #113593 和它的父 composition 列表。
13. **可见性前置**：三条 descriptor 链是否显示取决于游戏状态（城市/山标签的选择条件，DebugIA 的调试显示）；如果标签本身不可见，改 Translation 看不出效果，先确认原版可见（T-PT-01 的判读前置）。
14. **top-level 0 入边不等于死数据**：city/mountain descriptor 都 top 且入边 0（可能按类枚举）；#115029 也 top/0 入边。不要因为没入边就删。

---

## 10. 实验规格（全部 `not_run`，仅规格；由 lead 的统一测试通道执行）

| id | 状态 | 规格摘要 | 判读 |
|---|---|---|---|
| **T-PT-01** | not_run | clone #113590→g_city，clone #113593→g_post；z 18000→36000（A）/ 9000（B）/ 0（C）；g_city.Transformations[2]=g_post，#113594→g_city，#113600 留原 #113590 对照；战略视图固定镜头截图。 | 只有 #113594 标签竖直移动 → z 是输出空间位移、clone 隔离成立；都不动 → 标签未显示或量级出屏（先确认原版可见）。 |
| **T-PT-02** | not_run | clone #113489→g_dbg，clone #113492→g_post2；A: (1000,0,1000)，B: (0,1000,1000)，C: (0,0,2000)；#113496→g_dbg；开 DebugIA；正对/45°/180° 三镜头截图。 | 偏移不随镜头旋转 → Post 直接加平移行；A/B 定 x/y 方向，C 定 z 的比例。若随镜头转 → 后续步骤又变换了它。 |
| **T-PT-03** | not_run | 城市链：clone #113590→g_city；A 保留 [FaceCam,PixelConstant,g_post,ScaleAsInterface]，B 删掉末项 #113494；g_post.z 都 9000；#113594 用 g_city，另一 descriptor 对照；在不同 UI 缩放/分辨率截屏。 | 两组位移不同且随 UI 缩放变 → 后续 ScaleAsInterface 会放大本类位移；一致 → 该系数=1 或未激活。 |
| **T-PT-04** | not_run | ① 只改 #113593.z 18000→20000，观察几条城市标签移动；② 恢复后 clone #113590→g_city、#113593→g_post（z=20000）、#113594→g_city、#113600 留 #113590；截图。 | ①两条都动 → #113594/#113600 间接共享 #113590；②只有 #113594 那条动 → clone 隔离流程正确。 |
| **T-PT-05** | not_run | clone #113590→g_city；A: 第 [2] 项换 clone 的 Translation=(0,0,0)；B: 列表删第 [2] 项；分别挂 #113594.LabelReferentiel；#113600/#113604 对照。 | A/B 位置相同 → 零值等价于删除（缺省零位移）；删除后标签消失/报错 → 不能删，用零值。 |

> 以上均**未启动游戏、未改 NDF**；与 composition 档的 T-LTC-01/05 互补（那边测整条管线的顺序/ForArea，这边聚焦本类的 z 语义、共享与后续 ScaleAsInterface）。

---

## 11. 未知项 / open questions

1. **单位与方向**：z=100/1000/18000 是世界单位、厘米还是像素？z 正方向是屏幕/世界向上？x/y 为什么全 0、是否可用来水平偏移？无实测（T-PT-01/02）。
2. **三值为何差 180:10:1**：城市 18000、DebugIA 1000、山 100 是抬高高度、相机距离补偿还是历史遗留？无文档/代码分支解释；同链 descriptor 的 MaxDistance 单位也未确认。
3. **后续步骤的影响**：三条链后面的 #113494 `ScaleAsInterface`（乘 4 行）运行时系数值是多少、是否等价 UI 缩放、会不会放大 z？Debug 链再后的 `PreTranslate (0,-50,0)` 把 `-50*row1` 加到同一平移行——最终合成视觉效果未测（T-PT-03）。
4. **第 4 lane**：`shufps 0x44` 把 z 复制进平移行 lane 4 → `state+0x30+12` 也 +z；如果下游按齐次 w 做除法会改变一切。`state` 的消费点未定位，无法判断这是 padding 还是真实 w。
5. **调用点**：`LabelReferentiel` 被 `TLabelInstance` ctor（0xe5e840）存到 instance+0x3c 后，哪段 update/render 调 composition.apply（从而调本类）仍未定位（composition 档同样留此 open question）。不能断言 city/mountain/debug 全部走同一路径。
6. **两条城市 descriptor 的分工**：#113594（TIR_Missile/MaxDistance 340000）与 #113600（FX_Tir_bombe/MaxDistance 2^31）是近/远两档城市名，还是字体/优先级差异？它们共用 #113590 与 #113593，未知 z=18000 为何这么大。
7. **默认与删除**：工厂清零 Translation；加载器对缺字段是否一定用 factory 默认未验证；#113593 删除列表项是否安全等价零位移未验证（T-PT-05）。
8. **`_ShortDatabaseName`**：工厂清 `+0xc`（可能是基类该字段），但 NDF 类未声明；加它是否会被加载器接受/有运行时作用未试（严格 schema 不应加）。
9. **可见性前置**：3 条 descriptor 的标签在游戏中何时显示（city/mountain 的选择条件、DebugIA 是否需开调试）未验证；看似改了没反应可能只是标签不可见。

---

## 12. 证据与来源

### 12.1 数据复算（只读）

- `data/ndf/everything.ndfbin`：375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top。
- 类 **245**；声明属性仅 `1450 Translation`（Vector/0x0B）；3 个实例 **#113492 / #113593 / #113603**；每个 1 属性；3/3 填充。
- 全值：`(0,0,1000)`、`(0,0,18000)`、`(0,0,100)`；全部 top=False、无短名/无 ClassNameForDebug；出边 0。
- 全库 126,019 对象 / 385,812 条 ObjectReference 递归扫描（含 List/MapList key+value/Map）：入边 3 条，均为 `TLabelTransformationComposition.Transformations[2]`。
- 祖先闭包合并 12 对象/7 类（§5.3）；T-34 #19914 前向闭包 295 对象 ∩ 本类 = 0。
- 复算脚本：`%TEMP%\\pt_analyze.py`、`pt_chain.py`（本轮的只读脚本，未写入仓库）。

### 12.2 EXE 静态（只读，未运行）

- `data/orig/WarGame3.exe.orig`：类注册 `0xe615c0` 函数（父 `[0x2053e6c]` TLabelTransformation；name VA `0x19ddfd4`；factory `0xe63d00`；size `0x1c`；global `[0x2053e98]`）。
- RTTI：COL `0x1be9870` → TD `0x1f24018` → name `0x1f24020` `.?AVTLabelTransformPostTranslate@Eugen@@`；vtable **`0x19ddbd8`**；apply **`0xe66950`**（vtable+0x28）。
- 字段注册 `0xe658a0`：`Translation` offset 0x10、helper 0x544c60；工厂 `0xe63d00` 清 `+0x10..+0x18`。
- apply 指令与矩阵读法见 §1.1；`TLabelTransformPreTranslate 0xe66ad0`、`ScaleAsInterface 0xe66b20`、composition apply `0xe67080` 对照见 §6。
- `TLabelTransformPostTranslateForArea`：父 `[0x2053e98]`、name `0x19de000`、factory `0xe63d90`、global `[0x2053e9c]`、vtable `0x19ddc08`、apply `0xe66950`。
- RTTI 名单位置：`archive/shelved/reverse_engineering/re_rtti.txt` L10250。

### 12.3 文档 / 社区

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（档案格式/验收标准）。
- [schema_reference.json](../../../data/reports/schema_reference.json) — `TLabelTransformPostTranslate`（objects=3、1 prop Translation、3 samples）。
- [TLabelTransformationComposition.md](TLabelTransformationComposition.md) §3–§7、§9、§11–§12（5 个 composition、`Transformations` 执行模型、11 个元素全值、共享、T-34）；[同名 JSON](../../../data/modules/deep/TLabelTransformationComposition.json)。
- [TModernWarfareLabelTransformation.md](TModernWarfareLabelTransformation.md)（batch26；PostTranslate 字段 200/800/200/1000 与兄弟关系）；[TDebugLabelDescriptor.md](TDebugLabelDescriptor.md)（DebugIA 链）；[TFeedbackLabelDescriptor.md](TFeedbackLabelDescriptor.md)（反馈字不用本类）。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L462（`TLabelTransformPostTranslate | 3 | 1 | Translation`）；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1、§5.1（严格 schema、弱类型 ObjectReference、Vector）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（3D 浮动标签族；未点名本类）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` L1–41（grep `PostTranslate` / `LabelTransform` / `Translation`：0 命中）。
- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`（grep `PostTranslate|Transform|LabelTransform`：0 命中；旧浅层未覆盖本类）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L10250。

### 12.4 状态说明

- 结构、数量、全部字段值、入/出边、共享与归属链：**确定**（全量复算）。
- “apply 把 `[x,y,z,z]` 加到 `state+0x30`”“Pre 用 row0..2”“ScaleAsInterface 乘 4 行”“ForArea 派生/同 apply”：**EXE 静态确定**，不是运行测量。
- 单位/方向/视觉结果/可见性/后续缩放的实际系数：**未实测**；`status=needs_test`。
