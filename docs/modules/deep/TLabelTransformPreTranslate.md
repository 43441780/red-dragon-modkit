# TLabelTransformPreTranslate · 标签变换·预平移（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/计数/全部字段值/入出边/EXE 静态为只读复算+反汇编；**视觉、单位、运行时叠加量未实测**）
> 作者 `deep-pretranslate` ｜ 更新 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）
> EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；Build 131544；imagebase `0x400000`）只读 pefile+capstone。
> Timeline：`tree=tree-e9f89db125b1e7f9` ・ lead 消息编号 `deep-375`（`team_task_get` 查无此条、任务板为空，按消息编号记录）。
> 机器可读版：[`data/modules/deep/TLabelTransformPreTranslate.json`](../../../data/modules/deep/TLabelTransformPreTranslate.json)
> **未启动游戏、未改 NDF。** `tests` 只是实验规格（全部 `not_run`）。

---

## 0. 一句话

**TLabelTransformPreTranslate 是 3D 浮动标签变换管线里的「局部前平移」叶子节点**：只声明一个 `Translation`（Vector）字段；`apply`（`0xe66ad0`）把 `(x,y,z)` 用当前矩阵的 **row0..2** 线性组合后加到 **平移行 row3**，不改方向/缩放行。全库**唯一实例 `#113493`**，`Translation=(0,-50,0)`，只挂在 DebugIA 的 `#113489 DebugLabelReferentiel.Transformations[3]`（列表 5 项；前有 VerticalFollowView/FakePerspective/PostTranslate，后有 ScaleAsInterface）。

| 问题 | 结论 |
|---|---|
| 它是什么 | `TLabelTransformationComposition.Transformations` 里的一个 **TLabelTransformation 子类节点**，只做局部平移，不是标签描述符/单位模块 |
| 实例 / 属性 | **1 个**：`#113493`（top=False）；**1 个声明属性**：`Translation`（Vector，prop 1451），1/1 全填 |
| 值 | `(0.0, -50.0, 0.0)`（x=z=0；y 唯一非零） |
| 谁引用它 | **恰 1 条入边**：`#113489 TLabelTransformationComposition.Transformations[3]`（列表长度 5） |
| 它引用谁 | ObjectReference **0** 条、TRAN **0** 条；前向闭包只有自身 |
| 上游链 | `TWorldConstantes #115029.GfxTextDebugIA` → `TGfxDescriptorDebugLabel #113495` → `TDebugLabelDescriptor #113496` → `LabelReferentiel #113489` → `Transformations[3] #113493` |
| 共享 | 本对象**不共享**（入度 1）；父 composition `#113489` 也只有 `#113496` 一个消费者；同链 `#113494 ScaleAsInterface` 才被 3 个 composition 共用 |
| 作用 | DebugIA 链的「第 4 步」：在 PostTranslate 后，用 `−50·row1` 加局部平移；随后 ScaleAsInterface 把 4 行再同乘界面系数 |
| 最大坑 | ① 不是单位模块；② 严格 1 字段；③ 名字带 Pre 但实际在 index 3；④ 位移被前置 FakePerspective 与后置 ScaleAsInterface 缩放，不是像素；⑤ 仅 y 有样本；⑥ 全部视觉未实测 |

---

## 1. 它做什么 / 不是什么

### 1.1 在标签管线里的位置

`TLabelTransformationComposition`（class 70，5 个实例）只有一个 `Transformations` 有序列表。容器 `apply`（`0xe67080`）按数组顺序对**同一个 4×4 矩阵状态**逐项 `call [element_vtable+0x28]`，因此**列表顺序就是执行顺序**。

本类的唯一实例在 DebugIA 的 `DebugLabelReferentiel #113489` 中排 **index 3**：

```text
TWorldConstantes #115029 (top=True, 0 入边)
└─ GfxTextDebugIA → TGfxDescriptorDebugLabel #113495 (top=True)
   └─ DebugLabelDescriptor → TDebugLabelDescriptor #113496 (top=False)
      └─ LabelReferentiel → TLabelTransformationComposition #113489 "DebugLabelReferentiel" (top=True)
         Transformations（长度 5）
           [0] #113490 TLabelTransformVerticalFollowView       Camera=导入槽3；ZOrientation=-9.0
           [1] #113491 TLabelTransformFakePerspective          1.5 / 0.5 / Camera=槽3 / Scene2D=槽192
           [2] #113492 TLabelTransformPostTranslate            Translation=(0,0,1000)
           [3] #113493 TLabelTransformPreTranslate             Translation=(0,-50,0)   ← 本类（唯一实例）
           [4] #113494 TLabelTransformScaleAsInterface         0 属性；Debug/City/Mountain 3 个 composition 共享
```

本类**只存一个 Vector**；没有相机、场景、缩放、朝向，也不管文字/颜色/时间/显示触发。

### 1.2 `apply 0xe66ad0` 的静态读法

`this+0x10..0x1b` 是 3 个 float `(x,y,z)`；`state` 是传入的 4×4 矩阵（`row0=+0x00`、`row1=+0x10`、`row2=+0x20`、`row3=+0x30`，每行 16 B）：

```text
x = this+0x10; y = this+0x14; z = this+0x18
v = [x, y, z, 0]                                  # 关键：第 4 lane 是 0
row3' = row3 + x·row0 + y·row1 + z·row2           # state+0x30
rows0..2 不变；ret 4
```

逐段（capstone，`0xe66ad0–0xe66b10`，**直线代码：无分支、无 call、不读相机/场景/全局**）：

```text
movss  xmm2, [ecx+0x18]          ; z
movsd  xmm3, [ecx+0x10]          ; x,y
mov    eax,  [esp+4]             ; state 指针
movlhps xmm2, xmm2               ; [z,0,0,0] → [z,0,z,0]
shufps xmm3, xmm2, 0x44          ; xmm3 = [x,y,z,0]
movaps xmm1,xmm3 / xmm0,xmm3
shufps xmm1,xmm3,0x55 ; mulps xmm1,[eax+0x10]   ; y*row1
shufps xmm0,xmm3,0x00 ; mulps xmm0,[eax]        ; x*row0
shufps xmm3,xmm3,0xaa ; mulps xmm3,[eax+0x20]   ; z*row2
addps  xmm1,xmm0 ; addps xmm3,[eax+0x30] ; addps xmm1,xmm3
movups [eax+0x30], xmm1
ret 4
```

- 所以它是**「在当前矩阵基里」的局部平移**：位移方向/长度取决于执行时 `row0..2` 的值（由前面的朝向/缩放步骤留下）。这和 `TLabelTransformPostTranslate`（`0xe66950`）直接加常量到 row3 不同。
- 第 4 lane 是 **0**（`shufps 0x44` 的 lane3 取 `xmm2[1]`，而 `movlhps` 只复制低 64 位 `[z,0]` → `src[1]=0`）。本类**不改** `state+0x3c`（row3 的 w 分量）。`TModernWarfareLabelTransformation::apply` 末尾的 `PreTranslate` 块（`0xe67328–0xe67364`）用的是同一公式，进一步印证「Pre = 局部基平移」的语义。

### 1.3 不是什么（容易混淆的邻居）

| 对象/类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。`Unit_T34_85M #19914` 前向闭包 295 对象，与本类唯一对象交集 **0**；全库入边只有 label 链。 |
| **`TLabelTransformPostTranslate`** | 同族「后平移」，字段也叫 `Translation` 但 prop_id **1450**、apply **0xe66950**、3 个实例（#113492/#113593/#113603，z=1000/18000/100）。它在 DebugIA 链是 index 2，紧挨本类之前。 |
| **`TModernWarfareLabelTransformation.PreTranslate`** | 另一个单体类（class 240）的字段（prop **1428**）：3 个 debug 实例 `(0,-50,0)`、`#113607` 缺字段。不是本类实例、不在任何 composition 列表里。 |
| **`TLabelTransformPostTranslateForArea`** | 另一 NDF 类（class 75，#18613，native 派生自 PostTranslate），只在 RuseChrono/Reinforcement 链；与本类无引用。 |
| **`TLabelTransformationComposition`** | 本类的**父容器**（`#113489.Transformations[3]` 指向本类）。参数全在子对象上。 |
| **同一列表的其余元素** | `#113490 VerticalFollowView`、`#113491 FakePerspective`、`#113492 PostTranslate`、`#113494 ScaleAsInterface` 都是兄弟节点（不是本类字段）。 |
| **`TLabelTransformFaceCam` / `PixelConstant`** | City/Mountain 链的兄弟类（两链共 4 项），不经过本类。 |
| **`TFeedbackLabelDescriptor` 的 5 条反馈字** | 全部指向 `TModernWarfareLabelTransformation #113607`，完全不经过本类。 |

---

## 2. 数据一览

| 项 | 值 |
|---|---|
| 类名 / class_id / 声明属性 | `TLabelTransformPreTranslate` / **246** / **1 个**：prop 1451 `Translation`（Vector，0x0B，12 B） |
| 实例 | **1 个**：`#113493`（对象 offset 0x1079a5c，nprops=1） |
| top | **1/1 `top=False`**（挂在 top=True 的 composition 下） |
| 属性填充 | **1 / 1 = 100%**；唯一对象只有这 1 个属性 |
| 值 | `(0.0, -50.0, 0.0)`；原始 12 B：`00 00 00 00 00 00 48 c2 00 00 00 00`（value offset 0x1079a68） |
| 命名 | **无** `_ShortDatabaseName`、**无** `ClassNameForDebug` |
| 出边 | **0 条 ObjectReference、0 条 TRAN**（唯一字段是标量 Vector） |
| 入边 | **1 条**：`#113489.Transformations[3]` |
| 列表位置 | **index 3**（不是末尾，列表长度 5；后面还有 `#113494`） |
| 全列表份额 | 5 个 composition 的 `Transformations` 共 **16** 项 → **11** 个对象 / **9** 个类；本类占 **1 项 / 1 个对象**（1/16 = 6.25%） |
| 祖先闭包（反向 BFS 含自身） | **5 对象 / 5 类**（见 §4.1） |
| 在 T-34 里 | **不在**：T-34 前向闭包 295 对象 ∩ 本类 = **0** |
| schema_reference | `objects=1`；1 prop `Translation`，`used=1 / fill=1.0`，samples=`(0.0, -50.0, 0.0)`；auto meaning「平移（直译）」 |

---

## 3. 唯一声明属性：`Translation`（Vector，prop_id 1451，1/1）

| 项 | 内容 |
|---|---|
| 类型 / 偏移 | NDF `Vector`（0x0B，3 个 float，12 B）；EXE 字段注册偏移 **0x10**（`+0x10..+0x1b`） |
| EXE 注册 | 函数 `0xe65940`：class desc `[0x2053ea0]`，name string `0x19ddff4` = `"Translation"`，offset `0x10`，helper `0x544c60`（Vector）；`0x5658a0` 登记。类只登记这一个字段 |
| 含义 | **局部前平移向量**。`apply 0xe66ad0`：`row3 += x·row0 + y·row1 + z·row2`；不是世界/屏幕常量（不同于 PostTranslate）。row3 第 4 分量不变（构造向量 `[x,y,z,0]`） |
| 缺省 | ctor `0xe63f50` 清 `+0xc`、`+0x10/+0x14/+0x18` ⇒ 默认 `(0,0,0)`（本对象显式写了 -50） |
| 典型值 | `(0.0, -50.0, 0.0)`（唯一）。同族 MW 的 3 个 debug `PreTranslate` 也都是 `(0,-50,0)`；`#113607` 无该字段 |
| 改法 | 只能写 3 个 float；先动 y（-50→-150 或 0，放大可试 -500），再试 x/z。固定镜头、分辨率、UI 缩放；**位移会被前置 s 与后置界面缩放因子再乘**，不能当像素。只改一个分量，一次只动一个变量 |
| 对象 size / 隐藏字段 | **0x1c**（28 B）：vptr + 基类槽 + 12 B Vector。没有额外字段；`+0xc` 是基类清零槽，未在字段注册里登记。 |

> 全库 `n.properties` 中名为 `Translation` 的只有 prop **1450**（`TLabelTransformPostTranslate`，3 实例）和 prop **1451**（本类，1 实例）——不同类独立声明，NDF 无属性继承。`TModernWarfareLabelTransformation.PreTranslate` 是另一个字段（prop 1428）。

---

## 4. 唯一实例 `#113493`、链路与共享

### 4.1 完整链与祖先闭包

```text
#115029 TWorldConstantes                  top=True, 5 属性, 入边 0（根）
  └ GfxTextDebugIA → #113495 TGfxDescriptorDebugLabel   top=True, 4 属性, 入边 1
       └ DebugLabelDescriptor → #113496 TDebugLabelDescriptor  top=False, 10 属性, 入边 1
            └ LabelReferentiel → #113489 TLabelTransformationComposition  top=True, 2 属性, 入边 1
                 _ShortDatabaseName = "DebugLabelReferentiel"（string 29407）
                 Transformations = [#113490, #113491, #113492, #113493, #113494]
                                        └─ index 3 → #113493 TLabelTransformPreTranslate
```

- 反向闭包（含自身）合并 **5 对象 / 5 类**：`#113493`（top=False）、`#113489`（top=True）、`#113496`（top=False）、`#113495`（top=True）、`#115029`（top=True，根）。
- 全库 126,019 对象 / 385,812 条 ObjectReference（含 List/MapList 的 key+value、Map）递归扫描：**#113493 入边恰 1 条**，没有其它引用/Map key 入边。
- `#113493` 的出边 **0**，前向闭包=自身（1 个对象）——它没有子对象。
- 叶子本身**不共享**：入度 1；父 `#113489` 也只有 `#113496` 一个消费者。**共享的是同链 `#113494` ScaleAsInterface**（Debug/City/Mountain 3 个 composition 共用）——不要混淆。

### 4.2 为什么只影响 DebugIA

全库 4 个 `TDebugLabelDescriptor` 中只有 `#113496` 用 composition（5 项）；另 3 个（`#113480/#113486/#113500`）都指向 `TModernWarfareLabelTransformation #113478/#113484/#113498`。5 个 `TFeedbackLabelDescriptor` 全部指向 `TModernWarfareLabelTransformation #113607`。City (`#113590`) / Mountain (`#113602`) / RuseChrono (`#18604`) / Reinforcement (`#18609`) 这 4 个 composition 的 `Transformations` 都不含本类。

因此：**改 `#113493`（或父 `#113489` 的第 3 项）只可能影响 DebugIA 标签**；不会动到城市名、山名、其余 3 个调试标签、反馈浮字、计时器/增援文本。除非你改了 `#113494` 之类的共享节点。

---

## 5. 在 DebugIA 链里的合成与顺序

`#113489.apply` 依次执行 `[0]→[4]`（`0xe67080` 循环 call `[elem_vtable+0x28]`，传同一矩阵）：

| index | 节点 | 对矩阵的作用（静态） |
|---:|---|---|
| 0 | `#113490 VerticalFollowView` | 由 `0xe67690` 重写 row0..2（朝向/基），row3 原样保留（`0xe66ee0` 直接拷贝） |
| 1 | `#113491 FakePerspective` | 把 **row0..2 同乘 s**（row3 不动）；`s = min(A,B)+(A−min(A,B))·ConstnessFactor`（见该档） |
| 2 | `#113492 PostTranslate` | `row3 += (0,0,1000,0)`（直接常量） |
| 3 | **`#113493 PreTranslate`（本类）** | `row3 += x·row0 + y·row1 + z·row2`；数据 `(0,-50,0)` ⇒ **`row3 += −50·row1`** |
| 4 | `#113494 ScaleAsInterface` | 若全局 `[0x204b150]` 非空且 `[+0x118]` 非 0：把 **4 行同乘**该界面系数 c |

设 VerticalFollowView 给出基 `B0,B1,B2`，FakePerspective 的标量为 `s`，执行前平移行为 `T3_0`，则：

```text
[2] 后： T3 = T3_0 + (0,0,1000,0)
[3] 后： T3 = T3_0 + (0,0,1000,0) − 50·s·B1
[4] 后： T3 = c · (T3_0 + (0,0,1000,0) − 50·s·B1)
```

- 本类的贡献带 **s**（前置 FakePerspective 的缩放）和 **c**（后置 ScaleAsInterface 的界面系数）两个因子；**不是固定像素**。
- 数据只有 y 非零；`x` 会乘 row0、`z` 会乘 row2，但全库没有使用样本、未实测。
- **Pre/Post 可交换**：`0xe66ad0` 只读 row0..2、只加 row3；`0xe66950` 只加 row3。两者都只写 row3 ⇒ 交换 `[2]`/`[3]` 代数上结果相同。真正敏感的是把本类挪到 `VerticalFollowView` 或 `FakePerspective` **之前**（那样基/缩放不同，偏移就不带 s）。
- **方向**：本链的 row1 由 VerticalFollowView（`ZOrientation=-9.0`）决定；若它的行号约定与 FaceCam 相同（FaceCam 写 `row1=−up`，即屏幕向下），则 `y=−50` 是**向上**抬约 `50·s·c` 个局部单位。这是**推测**，未实机验证。

---

## 6. 怎么用、怎么改

1. **入口不是 `/unit`**：T-34 前向闭包 ∩ 本类 = 0。按 id 或链进入：`TWorldConstantes #115029.GfxTextDebugIA` → `TGfxDescriptorDebugLabel #113495` → `TDebugLabelDescriptor #113496` → `LabelReferentiel #113489`（`DebugLabelReferentiel`）→ `Transformations[3]` → `#113493`。
2. **调偏移**：只改 `Translation` 的 3 个 float。先 `y`：−50 → −150（或 0，或放大到 −500 便于肉眼观察）；再试 `x`、`z` 探轴。固定镜头、UI 缩放、分辨率、画质，一次只动一个分量。
3. **原地改只影响 DebugIA**：`#113493` 入边 1、`#113489` 也只有 `#113496` 一个消费者；理论上可直接改。做 A/B 时：备份 → clone `#113489`→`g_dbg`、clone `#113493`→`g_pre` → `g_dbg.Transformations[3]=g_pre` → `#113496.LabelReferentiel→g_dbg`；其余 4 项保持原引用。
4. **隔离要注意的共享**：`#113494 ScaleAsInterface` 是 3 个 composition 共用，**不要原地改/删**它；`#113491 FakePerspective` 只属 Debug，**但改它会同时改标签大小与本类位移的缩放**，要单变量。加/删 `Transformations` 请克隆父 composition 后再做。
5. **停用**：最保守是 `Translation=(0,0,0)`（native ctor 默认也是 0）；或在克隆的 composition 里删除 index 3 的那一项。不要靠把别的字段设 0 或重排来「调小」。
6. **严格 schema**：不要加 `Camera`、`Scene2D`、`ConstnessFactor`、`_ShortDatabaseName`、`PreTranslate`、`PostTranslate`、`RefResolution` 等；不要按字母排序 `Transformations`。
7. **回归**：其余 3 个调试标签、城市、山、反馈浮字应不变；若变，说明动到了 `#113494` 等共享件或别处。DebugIA 标签的可见条件尚未实测（见 `TDebugLabelDescriptor` 档）。

---

## 7. 坑

1. **不是单位模块**：T-34 闭包 295 对象 ∩ 本类 = 0；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含任何 `TLabel*` 类；只能从全局 DebugIA 标签链按 id 进。
2. **严格 1 字段**（`Translation`，prop 1451）：native 侧 size 0x1c，只注册了 offset 0x10 一个字段；不能加相机/场景/缩放/名字/`RefResolution` 等。`schema_reference` 的 `meaning` 是 auto-full 的「平移（直译）」，只是字面翻译。
3. **不要与 `TLabelTransformPostTranslate.Translation` 混**：prop 1450、`0xe66950`、3 个实例（z=1000/18000/100）、三条链的 index 2。本类是 prop 1451、`0xe66ad0`、唯一实例 #113493、DebugIA 链 index 3。两个类的字段名相同但不同类。
4. **不要与 `TModernWarfareLabelTransformation.PreTranslate` 混**：prop 1428，4 个独立对象（3 个为 (0,-50,0)，#113607 缺），不是本类实例、不在 composition 里。
5. **名字带 Pre ≠ 第一步**：实际顺序是 VerticalFollowView → FakePerspective → PostTranslate → **PreTranslate** → ScaleAsInterface。它的局部基由前两步决定并被 FakePerspective 缩放；挪到 FakePerspective 前会让它不再带 s。
6. **Pre/Post 顺序可交换（按当前读法）**：两者都只写 row3、本类只读 row0..2 ⇒ 交换应无差。不要用交换来调位移，也不要根据名字认为 Pre 先执行。
7. **不是固定像素**：本类贡献含 FakePerspective 的 s 与 ScaleAsInterface 的 c。s 或 c 变化时同样的 -50 会得到不同的视觉位移；`s=0` 时本类贡献消失。
8. **只有 y 有样本**：x=z=0；x 乘 row0、z 乘 row2 只是静态公式，游戏内效果未实测。
9. **方向未实测**：y=−50 的符号含义取决于 row1 指向（VerticalFollowView 建基）。按 FaceCam 的 `row1=−up` 类推则负 y 向上；不可当作事实。
10. **不要动共享的 `#113494` ScaleAsInterface**：它是 Debug/City/Mountain 三个 composition 的尾步，原地改会影响城市与山。要对照请克隆 `#113489` 后在副本里操作。
11. **本对象不共享**（入度 1），父 `#113489` 也只有 `#113496` 一个消费者；不要因为 `top=False` 就以为是可删的僵尸。
12. **clone 要手工**：`core/deep_clone.py` 自动深克隆不覆盖本类。克隆 `#113489`（2 字段）+ `#113493`（1 个 Vector），替换 `g_dbg.Transformations[3]`，再把 `#113496.LabelReferentiel` 指向 `g_dbg`。
13. **缺省/缺字段/删项未验**：ctor 清零 ⇒ 静态默认 (0,0,0)；但删 `Translation` 字段或删列表 index 3 在加载器里是否被接受未实测（T-PRE-04）。最保守用显式 (0,0,0)。
14. **只有 DebugIA 一条链用它**：该标签何时/是否显示未知；看不到标签 ≠ 字段无效。先确认 DebugIA 标签的显示条件。
15. **旧档 lane4 读法需更正**：`TLabelTransformPostTranslate` 档称 `shufps 0x44` 得到 `[x,y,z,z]`、lane4 会 +z —— 按实际 SSE 语义应为 `[x,y,z,0]`。本类也是 `[x,y,z,0]`。详见 §11 与 JSON `corrections_to_prior_dossiers`；其它计数/引用/「Post 直接加 row3」的主结论不受影响。

---

## 8. 实验规格（全部 `not_run`，由 lead 统一测试通道执行）

| id | 做法（摘要） | 判读 |
|---|---|---|
| **T-PRE-01** | clone `#113489→g_dbg`、`#113493→g_pre`，`g_dbg[3]=g_pre`，`#113496.LabelReferentiel→g_dbg`；分次设 g_pre.y=-150 / 0 / 原 -50（放大可 -500），固定镜头/UI/分辨率看 DebugIA 标签 | 位移随 y 差沿 row1 方向变化；不动 → 标签不可见/未走该链/幅度太小 |
| **T-PRE-02** | A 原顺序 [V,Fake,Post,Pre,Scale] vs B 把 Pre 移到 Fake 前；另改 Fake 的 1.5→3.0 / 0.5 看 s；Pre y=-500 放大 | A 的偏移随 s 变、B 不随之变 → 局部基+被 s 缩放成立；两组相同 → 当前 s≈1 或读法有误 |
| **T-PRE-03** | A 保留 5 项 vs B 从 g_dbg 列表中删 `#113494`；换 UI 缩放/分辨率看偏移（不要改共享 #113494） | A 偏移随 UI 同比例变、B 不变 → ScaleAsInterface 连 row3 一起乘 |
| **T-PRE-04** | A: Translation=(0,0,0)；B: 删 Translation 字段；C: 删列表 index 3；D: 原值 -50 | A≈B≈C 且与 D 差 50·s → 零值/缺字段/删项等价于关步；报错则不能删字段；C 不同则不要删项 |
| **T-PRE-05** | 原地把 `#113493.y` 改 -150，同时触发 DebugIA/城市/山/其它 debug/反馈浮字；恢复后 clone 隔离再测 | 只有 DebugIA 变 → 无共享、隔离成立；clone 路径仅 DebugIA 变 → clone 流程可用 |
| **T-PRE-06** | clone chain，交换 [2] Post 与 [3] Pre（均 clone），Pre y=-500 | 静态预期**无差异**（两者只写 row3、Pre 不读 row3）；有差 → 读法有遗漏，重核 |
| **T-PRE-07** | 设 `g_pre7.Translation` 为 (500,0,0) / (0,0,500) / (0,0,0)（y=0），看位移方向 | 按公式沿 row0 / row2 移约 500·s；不动 → x/z 可能无作用或标签太小 |

（完整判读与前置条件见 JSON `tests`。以上均 `not_run`，未启动游戏。）

---

## 9. 未知项 / open questions

1. **单位/方向/符号**：`y=-50` 是世界单位、厘米、像素还是相对系数？row1 在本链指向屏幕哪边？按 FaceCam 的 `row1=−up` 类推是「向上抬」，但 VerticalFollowView 的 `ZOrientation=-9` 下未验证。
2. **为什么是 -50**：3 个 MW debug 的 `PreTranslate` 也全是 `(0,-50,0)`，DebugIA 叶子也是；反馈 `#113607` 却缺该字段。是公共基线偏移、历史遗留还是别的用意？无文档/注释。
3. **为什么叫 Pre 却在 Post 之后**：本链是 Post(index2)→Pre(index3)；MW 里也是同样的数学。代数上可交换，命名来源/是否有历史用意不明。
4. **DebugIA 的真实 update/绘制路径**：城市链有 `update→vtable+0x28` 的静态调用点；DebugIA 的 update（0x973230）还没有静态追踪到调用 `LabelReferentiel.apply` 的位置，且标签何时/如何启用（GfxTextDebugIA）未证。
5. **运行时 s / c 的数值**：FakePerspective 的 s 与 ScaleAsInterface 的界面系数在实机的典型值，决定本类贡献的像素量/相机敏感度（T-PRE-02/03）。
6. **矩阵消费点**：state 的 row3 随后怎样投影/合成、row3[3] 是否真的是齐次 w 未定位；本类不改 lane4，但输入 row3[3] 是谁设的未知。
7. **x / z 的效果**：全库只出现过 y，x/z 是否有独立作用、指向哪个局部轴，未实测。
8. **缺字段/删项**：移除 `Translation` 或删 `Transformations[3]` 的加载器行为与零值等价性未实测（T-PRE-04）。
9. **其它构建/版本**：仅以 `everything.ndfbin` 为准（1 个实例）。RTTI 还有 7 个未出现在 NDF 375 类的 `TLabelTransform*` native 类（PreRotate/PreScale/LerpScale/TieToFloor/YRatioConstant/VerticalFollowCam/ScaleFromZCamera），本数据无它们；其它版本是否启用未知。
10. **“Pre” 的命名/基线**：是否所有 debug label 统一把文字上移 50、是否曾用于 City/Mountain（现已换 PixelConstant+PostTranslate），没有证据。

---

## 10. 证据与来源

### 10.1 只读复算（EXE 静态）

- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`，Build 131544，imagebase `0x400000`）只读 pefile+capstone；未运行、未改。
- **类注册** `0xe61880`（块 0xe61880–0xe61923）：父 `[0x2053e6c]`（TLabelTransformation），name VA `0x19de024` = `TLabelTransformPreTranslate`，ctor `0xe63f50`，size `0x1c`，结果写 `[0x2053ea0]`。
- **RTTI**：COL `0x1be993c` → TypeDescriptor `0x1f24084` → name `0x1f2408c` = `.?AVTLabelTransformPreTranslate@Eugen@@`（`archive/shelved/reverse_engineering/re_rtti.txt` L10252）。
- **字段注册** `0xe65940`：class `[0x2053ea0]`，name string `0x19ddff4` = `Translation`，offset `0x10`，helper `0x544c60`（Vector）→ 只此一个字段。
- **ctor** `0xe63f50`：size `0x1c`；`[esi+0xc]=0`，vtable `0x19ddc38`，`[+0x10/+0x14/+0x18]=0`（默认 (0,0,0)）。
- **vtable** `0x19ddc38` 有 11 个函数指针，index 10（+0x28）= **`0xe66ad0`**（apply）。
- **apply** `0xe66ad0`：见 §1.2；`row3' = row3 + x·row0 + y·row1 + z·row2`，`[x,y,z,0]`；`ret 4`；无分支/无 call/不读相机。
- **composition apply** `0xe67080`：`[ecx+0x1c]` 数组 + `[ecx+0x20]` count，顺序 `call [elem_vtable+0x28]`。
- **相邻**：FakePerspective `0xe665c0` 把 row0..2 乘 s（row3 不动）；ScaleAsInterface `0xe66b20` 在 `[0x204b150]!=0 && [eax+0x118]!=0` 时把 4 行同乘；PostTranslate `0xe66950` 把 `[x,y,z,0]`（与旧档的 [x,y,z,z] 不同）直接加到 row3。
- **MW 对照**：`0xe670b0` 的 Pre 块（0xe67328–0xe67364）用同一公式；其 `PreTranslate` 是 prop 1428。

### 10.2 数据复算（everything.ndfbin）

- 375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top；全库 **385,812** 条 ObjectReference。
- 类 246 只声明 1 个 prop（1451 Translation/Vector），1 个实例 `#113493` top=False，1/1 满填，值 `(0,-50,0)`；无名字、无出边、无 TRAN。
- `#113493` 入边 1 条：`#113489.Transformations[3]`（列表 5：113490/113491/113492/113493/113494）。
- 祖先闭包 5 对象/5 类；根 `#115029`（入边 0）；T-34 闭包 295 ∩ 本类 = 0。
- 5 个 composition 的 Transformations 共 16 项 → 11 对象 / 9 类；本类 1 项（1/16）。
- `schema_reference.json`：objects=1、Translation used=1/total=1/fill=1.0、samples [(0,-50,0)]；`UNIT_SCHEMA.md` L555；`class_schema_all.json` 1 对象/1 属性一致。
- 全库名为 `Translation` 的字段仅 prop 1450（PostTranslate 3 实例）与 prop 1451（本类 1 实例）。
- MW 4 个 `PreTranslate`：3 个 `(0,-50,0)`，`#113607` 缺。

### 10.3 来源清单

- `docs/modules/DEEP_PLAN.md` §2；`docs/NDF_DATA_GRAMMAR.md` §1.2/§1.3；`docs/UNIT_SCHEMA.md` L555。
- `data/reports/schema_reference.json`（TLabelTransformPreTranslate 条目）；`data/schema/unit_schema/class_schema_all.json`。
- 同族深档：`TLabelTransformationComposition.md/.json`、`TLabelTransformPostTranslate.md/.json`、`TLabelTransformFakePerspective.md/.json`、`TLabelTransformFaceCam.md/.json`、`TModernWarfareLabelTransformation.md/.json`、`TDebugLabelDescriptor.md/.json`、`TGfxDescriptorDebugLabel.md`。
- 社区：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（只提 3D 浮动标签族，未点名本类）；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（grep PreTranslate/LabelTransform/LabelReferentiel：0 命中）。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L10239–L10261（L10252 为本类）。
- `web_search`（2026-12-22）多组查询（`TLabelTransformPreTranslate WarGame`、`LabelTransformPreTranslate Wargame Red Dragon`、`TLabelTransformationComposition`、`LabelReferentiel Wargame NDF`、`TLabelTransformPreTranslate github`）→ 无相关命中。
- 旧浅层：`docs/modules/03-visual.md`、`docs/modules/00-overview.md`（grep 本类/Transform：0 命中，未覆盖）。

---

## 11. 与前档的关系 / 更正

1. **`TLabelTransformPostTranslate` 的 lane4 读法** — 旧档 L37/L51/L94/L208/L314/L358 写 `shufps 0x44` 得 `[x,y,z,z]`、说 lane4 也 +z。按同一段 `0xe66950`（`movss` → `movsd` → `movlhps xmm3,xmm3` → `shufps xmm2,xmm3,0x44`）复核：`movss` 清高 96 位 `[z,0,0,0]`；`movlhps` 把低 64 位 `[z,0]` 复制到高 64 位得到 `[z,0,z,0]`；`shufps` 的 lane3 取 `src[1]=0` ⇒ `[x,y,z,0]`。Post 只改 row3 的 x/y/z，**lane4 不变**。本类 `0xe66ad0` 同理也是 `[x,y,z,0]`。另用等价的 x64 SSE 指令序列在 CPU 上执行验证：输入 (3,−50,7) → 输出 `[3,−50,7,0]`（lane4=0）。建议 lead 更正该注意条（主结论不变）。写在 JSON `corrections_to_prior_dossiers`。
2. **`TLabelTransformationComposition` 的 T-LTC-02** — 该测试设想交换 Post/Pre 看顺序差异。按 §5 的公式，两者只写 row3、Pre 只读 row0..2 ⇒ 交换应**无差异**。真正敏感的是 VerticalFollowView 定基、FakePerspective 缩放须在本类之前。建议把判读改为「无差异符合可交换预期」。
3. **与 `TLabelTransformFakePerspective` / `TLabelTransformFaceCam` 深档一致**：它们已指出 PreTranslate 在 DebugIA 链是 index 3、用当前 row0..2、会被 FakePerspective 的 s 缩放；本档补全了「Pre 自身 apply 的精确指令、lane4=0、Pre/Post 可交换、唯一实例与标注」。
4. **与 `TModernWarfareLabelTransformation` 深档一致**：其 `PreTranslate` 也是局部基平移、3 个 debug 值 (0,-50,0)、#113607 缺；本类是该数学在 composition 路线的独立叶子实现。

---

*本档全部结论均来自只读数据/静态反汇编；没有任何游戏内实验。`tests` 的 7 条规格（T-PRE-01…07）全部 `not_run`。*
