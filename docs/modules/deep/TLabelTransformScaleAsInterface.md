# TLabelTransformScaleAsInterface · 标签变换·随界面缩放（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/唯一实例/0 属性/入出边/EXE 静态：确定；游戏内视觉强度与运行时系数：未实测）
> 作者 `deep-scaleasinterface` ｜ 更新 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）
> EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，Build 131544，imagebase `0x400000`）只读 pefile+capstone。
> **未启动游戏、未改 NDF。** `tests` 只是实验规格（全部 `not_run`）。
> **本档纠正旧档两处读法**（见 §9）：apply **不是**「4 行同乘」而是「行 0..2×s，行 3×1.0（不动）」；分支**不是**「非 0 才乘」而是「==1.0f 才跳过（no-op）」。受影响的 5 份旧档见 §9.1。

---

## 0. 一句话

**TLabelTransformScaleAsInterface 是 3D 浮动标签变换管线末端的「按界面布局系数缩放方向基」叶子节点**：声明 **0 个 NDF 属性**，全库只有 **1 个对象 `#113494`**（top=False），被 **DebugIA / City / Mountain 三套 composition** 的 `Transformations` 末项共用（index 4 / 3 / 3）。`apply 0xe66b20` 读 native UI 管理器单例 `[0x204b150]+0x118` 的 float `s`：若 `s==1.0f` 直接返回，否则把 4×4 状态矩阵的 **行 0..2 各乘 s、行 3（平移行）×1.0 不动**。它没有任何可调 NDF 参数，只能通过 composition 列表的保留/移除来启停。

---

## 1. 它做什么 / 不是什么

### 1.1 在标签管线里的位置

`TLabelTransformationComposition.Transformations` 是弱类型 `ObjectReference` 列表；`composition.apply`（`0xe67080`）按列表顺序对**同一个 4×4 标签矩阵状态**逐项 `call [element_vtable+0x28]`。本类是其中一种叶子变换（不是描述符、不是单位模块、不是 `TLabelTransform*` 里带字段的那种）。

```
TWorldConstantes #115029.GfxTextDebugIA
  └ TGfxDescriptorDebugLabel #113495.DebugLabelDescriptor
      └ TDebugLabelDescriptor #113496.LabelReferentiel → #113489 DebugLabelReferentiel
            Transformations (ordered, 5)
              [0] #113490 TLabelTransformVerticalFollowView
              [1] #113491 TLabelTransformFakePerspective
              [2] #113492 TLabelTransformPostTranslate      (0,0,1000)
              [3] #113493 TLabelTransformPreTranslate       (0,-50,0)
              [4] #113494 TLabelTransformScaleAsInterface   ← 本类（末项）

TCityLabelDescriptor #113594 / #113600  (top=True, 0 入边, 共用 #113590)
  └ LabelReferentiel → #113590 TLabelTransformationComposition  CityLabelReferentiel
        Transformations (ordered, 4)
          [0] #113591 TLabelTransformFaceCam
          [1] #113592 TLabelTransformPixelConstant
          [2] #113593 TLabelTransformPostTranslate      (0,0,18000)
          [3] #113494 TLabelTransformScaleAsInterface   ← 本类（末项）

TMountainLabelDescriptor #113604  (top=True, 0 入边)
  └ LabelReferentiel → #113602 TLabelTransformationComposition  MountainLabelReferentiel
        Transformations (ordered, 4)
          [0] #113591 TLabelTransformFaceCam
          [1] #113592 TLabelTransformPixelConstant
          [2] #113603 TLabelTransformPostTranslate      (0,0,100)
          [3] #113494 TLabelTransformScaleAsInterface   ← 本类（末项）
```

城市链的调用点在 `TCityLabelDescriptor` 深档已有静态证据：`TCityLabelDescriptor` 的 `update`（vtable[3] `0xdee630`）在 `0xdee78d` 取 `desc+0x14` 的 `LabelReferentiel`，在 `0xdee793` 调 `call [eax+0x28]`（实参是栈上拷贝的标签矩阵）。本轮重新核对 `composition.apply 0xe67080` 的循环：

```text
ecx = composition
eax = [ecx+0x20]        ; count
esi = [ecx+0x1c]        ; begin
edi = esi + eax*4
while esi != edi:
    ecx = [esi]                 ; element object
    push state                  ; 同一个 4×4 状态
    eax = [ecx]                 ; element vtable
    call [eax+0x28]             ; element.apply
    esi += 4
ret 4
```

所以三套链都会在各自的最后一步调用到本类的 `0xe66b20`，传入同一个 state（64 B）。

### 1.2 apply 0xe66b20 逐条读（EXE 静态）

对象大小 `0x10`：`+0x00` vptr、`+0x04/+0x08/+0x0c` 是 `TBaseClass` 的字节（`+0x0c` 是 `_ShortDatabaseName` 槽，ctor 清零）。**没有其它字段**。`apply` 用 `ecx=this`（本类不读 this 的任何成员）、`[esp+4]=state`，`ret 4`。

```text
0xE66B20  a1 50b10402            mov eax, [0x204b150]          ; eax = UI 管理器单例指针
0xE66B25  8b4c2404               mov ecx, [esp+4]              ; ecx = state（4×4 f32）
0xE66B29  85c0                   test eax, eax
0xE66B2B  7462                   je   0xE66B8F                ; NULL → ret 4
0xE66B2D  f30f109818010000       movss xmm3, [eax+0x118]       ; s
0xE66B35  f30f1005b8079401       movss xmm0, [0x19407b8]       ; 1.0f
0xE66B3D  0f2ed8                 ucomiss xmm3, xmm0
0xE66B40  9f                     lahf
0xE66B41  f6c444                 test ah, 0x44
0xE66B44  7b49                   jnp  0xE66B8F               ; s == 1.0f → ret 4
0xE66B46  0f28d0                 movaps xmm2, xmm0            ; 1.0f
0xE66B49  0f28cb                 movaps xmm1, xmm3
0xE66B4C  0f28c3                 movaps xmm0, xmm3
0xE66B4F  0f14ca                 unpcklps xmm1, xmm2          ; [s,1,0,0]
0xE66B52  0f14d8                 unpcklps xmm3, xmm0          ; [s,s,0,0]
0xE66B55  0f14d9                 unpcklps xmm3, xmm1          ; [s,s,s,1.0]
0xE66B58  0f28d3                 movaps xmm2, xmm3
0xE66B5B  0f28cb                 movaps xmm1, xmm3
0xE66B5E  0f28c3                 movaps xmm0, xmm3
0xE66B61  0fc6d3ff               shufps xmm2, xmm3, 0xff      ; → 1.0（lane3）
0xE66B65  0f595130               mulps  xmm2, [ecx+0x30]      ; row3 × 1.0
0xE66B69  0fc6cbaa               shufps xmm1, xmm3, 0xaa      ; → s（lane2）
0xE66B6D  0f594920               mulps  xmm1, [ecx+0x20]      ; row2 × s
0xE66B71  0fc6c355               shufps xmm0, xmm3, 0x55      ; → s（lane1）
0xE66B75  0f594110               mulps  xmm0, [ecx+0x10]      ; row1 × s
0xE66B79  0fc6db00               shufps xmm3, xmm3, 0x00      ; → s（lane0）
0xE66B7D  0f5919                 mulps  xmm3, [ecx]           ; row0 × s
0xE66B80  0f114110               movups [ecx+0x10], xmm0      ; 写 row1
0xE66B84  0f114920               movups [ecx+0x20], xmm1      ; 写 row2
0xE66B88  0f115130               movups [ecx+0x30], xmm2      ; 写 row3（原样）
0xE66B8C  0f1119                 movups [ecx], xmm3           ; 写 row0
0xE66B8F  c20400                 ret 4
```

等价的 C 伪码（**这才是实际读数**）：

```c
void TLabelTransformScaleAsInterface::apply(float* state) {
    auto* ui = *(TUIManager_Deprecated**)0x204b150;
    if (!ui) return;                       // 0xE66B29..2B
    float s = *(float*)((char*)ui + 0x118); // 0xE66B2D
    if (s == 1.0f) return;                  // 0xE66B3D..44（ucomiss + LAHF 惯用法）
    float k[4] = {s, s, s, 1.0f};            // 0xE66B46..55：unpcklps 链
    for (int c = 0; c < 4; ++c) state[0*4+c] *= k[0]; // row0 *= s
    for (int c = 0; c < 4; ++c) state[1*4+c] *= k[1]; // row1 *= s
    for (int c = 0; c < 4; ++c) state[2*4+c] *= k[2]; // row2 *= s
    for (int c = 0; c < 4; ++c) state[3*4+c] *= k[3]; // row3 *= 1.0（实际不变）
}
```

- **结果**：`state` 第 0、1、2 行各乘 `s`；第 3 行（`state+0x30`，平移行）乘 `1.0`，**逐位不变**。行 0..2 各含 4 个 float（第 4 lane 在 FaceCam 写入时是 0），所以实际是 3×3 方向基整体乘 `s`。
- **分支**：`ucomiss s, 1.0f` 后 `lahf; test ah,0x44; jnp` 是 MSVC 的浮点相等判定：相等时 ZF=1、PF=0 → LAHF 的 AH=0x42 → `AH&0x44=0x40`（1 个 set bit）→ test 的 PF=0 → jnp 跳走。大于/小于/无序时 AH&0x44=0 或 0x44 → PF=1 → 不跳。**等价于 `if (s == 1.0f) return;`**（不是 `if (s != 0)`）。
- **NULL 保护**：先 `test eax,eax`，UI 管理器为空时直接 `ret 4`，不会崩。
- **做的**：只把行 0..2 的 4 个 float 各乘 `s`，原地写回。**不做的**：不重写方向结构（那是 FaceCam / VerticalFollowView 的职责）、不平移（PostTranslate / PreTranslate）、不改文字/颜色/时间、不写全局、无子调用、无缓存。每次 apply 都重读 `[0x204b150]+0x118`。
- **`s=0`/NaN**：不会跳过——`s=0` 会把行 0..2 全部清零；`s=NaN` 会把 NaN 扩散到行 0..2。只有 exactly `1.0f` 才是 no-op。

> 可复算的 lane 验证：`s=0.5` 时按 unpcklps 链得到 `xmm3=[0.5,0.5,0.5,1.0]`；shufps 0xff→row3 因子 1.0、0xaa→row2 0.5、0x55→row1 0.5、0x00→row0 0.5。Python 复算脚本 `%TEMP%\sai_sim.py`。

### 1.3 系数 `s` 从哪来：UI 管理器单例 `[0x204b150]`

`[0x204b150]` 是一个 native 全局指针，指向 **`TUIManager_Deprecated` 实例**（vtable `0x19eea78`，RTTI `.?AVTUIManager_Deprecated@Eugen@@`，TD `0x1f5a0cc`）；对象 `+0x20` 是 `TSingleton<TUIManager_Deprecated>::Meta` 子对象（vtable `0x19eea70`，TD `0x1f5a0f8`）。工厂 `0xf849b0` 用 class desc `[0x2058484]` 分配 `0x124` B，调用 ctor `0xf822d0`；ctor 在 `0xf8237e` 写 `[0x204b150]=this`，并把 **`+0x114` 与 `+0x118` 都初始化为 `1.0f`**（`0xf824cc` / `0xf824d6`），`+0xc8/+0xcc/+0xe0` 清零。析构路径 `0xf82621 / 0xf82a25 / 0xf82cfb` 把全局清零。

全 `.text` 对 `0x204b150` 有 **15** 个直接引用。读 `+0x118` 的只有 **本类 apply（0xe66b2d）**；`0xf84aa6` 读 `+0x114`（在 UI 绘制函数 0xf84a60 中，flag `[ebx+0x1b]` 为真时把 `[ebx+8]`/`[ebx+0xc]` 乘它）；`0xf8329b/0xf832a8` 与 `0xf832fb/0xf83308` 读 `+0xc8/+0xcc`；`0xe3bf26` 读 `+0xe0`。

本档追到的 **`+0x118` 写入点是 0xf834e1**（`movss [ecx+0x118], xmm5`），位于函数 **0xf83340–0xf834e9**（未发现其它管理器写入路径）。它的算法（按反汇编归纳）：

```text
R = 1.0
for each of [this+0x108] records at [this+0x104] (12 bytes: x,y,z):
    width  = [this+0xa8] - [this+0xa0]
    height = [this+0xac] - [this+0xa4]
    if width > 2*height: width *= 1/3      ; 常量 0x194b4a4
    if x > width || y > height: R = max(R, z)
if R == 1.0: s = 1.0
else:
    s = 1.0 / R
    [this+0x10c]+0x4c/+0x50 = R ; [this+0x110]+0x4c/+0x50 = 1/R
    [this+0xc8] *= R ; [this+0xcc] *= R
[this+0x114] = R
[this+0x118] = s                       ; 0xf834e1
```

- 调用者（xref）：`0xf83b1a`（在 `0xf83ad0` 内）、`0xf84a4a`（在 `0xf84a20` 内：先把 4 个 dword 复制到 `+0x8c..+0x98` 再重算）、`0xf8541d`（`0xf85380` 尾 jmp；读 `[+0xd0]/[+0xd4]` 对象 `+0xc` 的 float，填 `+0xb0..+0xbc` 后进入重算）。`0xf84a20` 的 setter 和 `0xf85380` 都是布局/视口更新路径。
- 这样 `R = [+0x114]` 是「从 1.0 起、对越界项取 max z」的布局缩放；`s=[+0x118]=1/R`（`R==1.0` 时 `s=1.0`）。因 `max(1.0, z)`，通常 `R≥1.0`，`s∈(0,1]`。
- **它不等同于直接从 NDF/选项读取的某个用户设置**：没有任何 NDF 字段指向它；`gui_hud` 的 `LabelsSize=3`/`HUDSize=0`/`MinimapSize=0`（Option.ini）是否驱动这个 R，未找到证据（`LabelsSize` 的字符串 xref 在选项注册块 0x1206635 附近，未追到消费端）。
- 注意 `TUIManager_Deprecated` 的名字暗示这是旧 UI 管理器；只能确定当前 EXE 里 `[0x204b150]` 指它，不能由此判断该系数在典型游戏分辨率下一定被设成 ≠1。

### 1.4 不是什么（容易混淆的邻居）

| 对象/类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。`Unit_T34_85M #19914` 前向闭包 295 对象与本类交集 **0**；它不在 `CLONE_CLASSES`。 |
| **`TLabelTransformationComposition`** | 本类的**父容器**（3 个 composition 的 `Transformations[4]/[3]/[3]` 指向 `#113494`）；管线参数在别的子对象上，本类没有。 |
| **`TLabelTransformFaceCam` #113591 / `PixelConstant` #113592 / `PostTranslate` #113593/#113603** | 同列表兄弟，各有字段。FaceCam 写行 0..2、PixelConstant 把行 0..2 乘相机算出的标量、PostTranslate 改行 3；本类只把行 0..2 再乘 UI 管理器系数。 |
| **`TLabelTransformFakePerspective` #113491 / `VerticalFollowView` #113490 / `PreTranslate` #113493** | DebugIA 链的其余步骤；各有自己的 apply。 |
| **`TModernWarfareLabelTransformation` #113478/#113484/#113498/#113607** | 并列的单体参照系（内联朝向+缩放+Pre/Post+隐藏 `RefResolution` +0x44），**不引用本类**；5 条反馈浮字与 3 个 debug 描述符（#113480/#113486/#113500）走它。 |
| **`TLabelTransformLerpScale`（native-only，无 NDF 类）** | 类名字符串块中紧挨本类的 `LowHeight/HighHeight/LowScale/HighScale` 属于它的字段注册（class desc `[0x2053eb0]`，注册 0xe657d0–0xe65855）；不是本类字段。 |
| **`TLabelManager` #113595 / `TLabelDrawer` #113596 / `TLabelRenderLayersManager`** | 同属标签系统但无对象引用关系。 |
| **`TLabelTransformScaleFromZCamera` 等 7 个 native RTTI 类** | 只在 RTTI 的 `TLabelTransform*` 名单里，NDF 无类/无对象（见 composition 深档 §7.3）；不是本类。 |

---

## 2. 数据一览

| 项 | 值 |
|---|---|
| 类名 / class_id (0-based) / 声明属性 | `TLabelTransformScaleAsInterface` / **247**（`n.classes[247]`）/ **0 个**（prop_id 列表为空） |
| 实例 | **1 个**：`#113494` |
| top 标记 | **1/1 `top=False`**（三个父 composition 都 top=True） |
| 属性填充 | **0/0**（无可填字段） |
| 命名 | 无 `_ShortDatabaseName`、无 `ClassNameForDebug` |
| ObjectReference 出边 | **0**（前向闭包=自身，1 对象） |
| TRAN 出边 | **0**（无字段） |
| 入边 | **3**，全部来自 `TLabelTransformationComposition.Transformations`：`[4]`（#113489）、`[3]`（#113590）、`[3]`（#113602） |
| 列表位置 | 三条链都是**末项**：index 4/5（Debug）、3/4（City）、3/4（Mountain） |
| 全族份额 | 5 composition / 16 条列表项 / 11 个对象 / 9 个类；本类 3 条 → 1 个对象（3/16 条） |
| 祖先闭包（反向 BFS 含自身） | **10 对象 / 7 类**（§5.3） |
| 在 T-34 里 | **不在**：T-34 前向闭包 295 对象 ∩ 本类 = 0 |
| `schema_reference.json` | **没有本类**（365 键只收有属性的类）；`schema_classes.json` 375 名单 L179 有；`class_schema_all.json` L6120 `objects=1, property_count=0` |
| `UNIT_SCHEMA.md` | 没有本类行（0 属性类缺省；同 10 类缺省规则） |
| 全部 VFS ndfbin | 12,093 个全部解析成功；只有 `everything.ndfbin` 出现本类（0 个其它文件） |
| 跨版本 | 11 个 `_ndfL_*` 层、5 个不同 everything 哈希：类始终在、0 属性、1 实例、3 入边（位置 4/3/3）；id 随版本变（见 §4.2） |

---

## 3. 声明属性（全部 0 个）

**`key_fields = []`**。这不是漏填：`data/reports/schema_classes.json` 第 179 行有 `TLabelTransformScaleAsInterface`；`data/schema/unit_schema/class_schema_all.json` L6120 明确写：

```json
"TLabelTransformScaleAsInterface": { "objects": 1, "property_count": 0, "properties": {} }
```

旧 `archive/shelved/bigmek_data/schema/class_schema_all.json` L6120 同值；`component_audit.json` 记 `count=1, sample_ids=[113494], prop_count=0`。`data/reports/schema_reference.json` 是 **365 键的 dict**，只收至少 1 个声明属性的类；375−365 = 10 个缺键类逐项正好全是 0 属性类：

`FxEvent_OnAddToWorld`, `FxEvent_OnRemoveFromWorld`, `TBaseClass`, `TCosmeticSetToPoseOperatorDesc`, `TDebugDepictionSelector`, **`TLabelTransformScaleAsInterface`**, `TMissileCarriageConnoisseurHandler`, `TSequenceCondition_CmdInDeck`, `TUnitIdleManagerArtillerieAutoMoteurDescriptor`, `TWargameResourcesAccesser`。

`docs/UNIT_SCHEMA.md` 也不列它。**schema 里查不到 ≠ 类/对象不存在**。`data/ndf/everything.ndfbin` 里对象 `#113494` 确实存在（class_id 247；解压缓冲 offset `0x1079a78` 的原始字节 `f7 00 00 00 ab ab ab ab` = class_id + `END_MARK`；top=False；0 字段）。

**native 侧也没有额外的字段注册**：EXE 里 class desc `[0x2053eb4]` 的 7 处 `.text` 引用全是类注册/ctor/两个 dtor thunk/getClass：

- 类注册：`0xe61940` 包装；`0xe61993 push 0x19de0dc`（类名）、`0xe61998 push 0xe63fe0`（ctor）、`push 0x10`（对象大小）、父 `[0x2053e6c]`（`TLabelTransformation`）→ `0x54f140` → 写 `[0x2053eb4]`（`0xe619aa`）。
- ctor `0xe63fe0`：分配 `0x10` B → `call 0x54ec90`（TBaseClass）→ `[esi+0xc]=0` → vtable `0x19ddd28`。
- 其它引用：`0xe61961`/`0xe619c0`（注册存取）、`0xe64004`（ctor）、`0xe5f0f5` / `0xe6014b`（dtor thunk）、`0xe67960`（getClass → 返回 `[0x2053eb4]`）。
- **没有任何字段注册函数**（字段注册通常还会 push 字段名+offset+类型，走 `0x5658a0` 挂到 class desc；`0x2053eb4` 没有这类引用）。所以 NDF 的 0 属性与 EXE 的 0 注册字段完全一致。
- 对象 `0x10` B = vptr + TBaseClass 的 3 个字段（`+4/+8/+0xc`；`+0xc` 是 `_ShortDatabaseName` 槽，ctor 清零）。这些 native 字节不可通过 NDF 编辑。

**⚠️ 字符串邻接陷阱**：类名 `0x19de0dc` 前紧挨 `LowHeight`（0x19de0ac）、`HighHeight`（0x19de0b8）、`LowScale`（0x19de0c4）、`HighScale`（0x19de0d0）。这四个串的 xref 是 `0xe6580d` / `0xe65826` 等，属 **class desc `[0x2053eb0]`（`TLabelTransformLerpScale`）** 的字段注册（0xe657d0–0xe65855），**不是本类的字段**。不要因为相邻就写进 `#113494`。

---

## 4. 唯一实例 `#113494` 与分布

### 4.1 实例

| id | 类 | top | 属性 | 短名/调试名 | 被谁引用 |
|---:|---|---|---:|---|---|
| **113494** | `TLabelTransformScaleAsInterface` | False | 0 | 无 | #113489[4]、#113590[3]、#113602[3]（3 条） |

- 该对象是 **无字段空对象**：class_id 247 + END_MARK；它没有 List/Map/TRAN/子对象。
- 三个父容器都是 `TLabelTransformationComposition`，`Transformations` 的第 4/3/3 项是它；三处均为**末项**。
- 跨 VFS：12,093 个 `*.ndfbin` 全部能用 `core/ndf.py` 解析（0 失败），只有 `everything.ndfbin` 的类表含 `TLabelTransformScaleAsInterface`（12,093 个中唯一）。

### 4.2 跨版本（11 个 `data/orig/_ndfL_*.orig` NDF 层）

所有层都：375 类、class index 247、本类 0 属性、恰 1 个实例、恰 3 条入边（位置 [4]/[3]/[3]）。实例 id 随层变化（**不要把 id 硬编码到别的版本**）：

| 层（depot） | everything 的 ndf sha 前 16 | 对象数 | 本类实例 id |
|---|---|---:|---:|
| 48574 / 49125 / 49964 | 236daef13b8a9785 | 115,093 | 102884 |
| 58710 | 724d1ed3789c3538 | 120,313 | 107974 |
| 59095 | 6861618d2e1153e8 | 120,514 | 108175 |
| 59638 / 68335 / 72352 / 116084 | 327361b98ddb5764 | 120,516 | 108177 |
| 130278 / 131544 | 6b829a65c485346a | 126,019 | **113494** |

（5 个不同的 everything 哈希；上表 11 个层合并成 5 行。）

---

## 5. 引用关系

### 5.1 出边

**0 条** ObjectReference、0 条 TRAN、无 List/MapList/Map、无字段。前向闭包 = `{#113494}`（1 个对象 / 1 个类）。

### 5.2 入边（全库 385,812 条 ObjectReference 递归扫描）

| 源对象 | 类 / 短名 | 属性路径 | 列表长度 | 再上一层（消费者） |
|---:|---|---|---:|---|
| 113489 | TLabelTransformationComposition / `DebugLabelReferentiel` | `Transformations[4]` | 5 | TDebugLabelDescriptor #113496 ← TGfxDescriptorDebugLabel #113495 ← TWorldConstantes #115029.GfxTextDebugIA |
| 113590 | TLabelTransformationComposition / `CityLabelReferentiel` | `Transformations[3]` | 4 | TCityLabelDescriptor #113594、#113600（两者共用） |
| 113602 | TLabelTransformationComposition / `MountainLabelReferentiel` | `Transformations[3]` | 4 | TMountainLabelDescriptor #113604 |

- 扫描范围：126,019 个对象的全部属性，递归展开 List / MapList（key 与 value）/ Map；**恰 3 条**入边，全部来自 composition 的列表项；无 Map key 入边、无其它入边。
- 没有任何 `TUnite*` / 单位模块 / `TApparenceModelModuleDescriptor` / `TLabelManager #113595` / `TLabelDrawer #113596` 直接引用它；也没有别的 label descriptor 类引用它。

### 5.3 反向闭包（含自身，10 对象 / 7 类）

| 类 | 个数 | 对象 |
|---|---:|---|
| TLabelTransformScaleAsInterface | 1 | 113494 |
| TLabelTransformationComposition | 3 | 113489（Debug）、113590（City）、113602（Mountain） |
| TDebugLabelDescriptor | 1 | 113496（LabelReferentiel→#113489） |
| TGfxDescriptorDebugLabel | 1 | 113495（DebugLabelDescriptor→#113496） |
| TWorldConstantes | 1 | 115029（GfxTextDebugIA→#113495） |
| TCityLabelDescriptor | 2 | 113594、113600（LabelReferentiel→#113590） |
| TMountainLabelDescriptor | 1 | 113604（LabelReferentiel→#113602） |

根（0 入边，全部 top=True）：**#113594、#113600、#113604、#115029**。其余：113590 in=2；113489 in=1；113496 in=1；113495 in=1；113494 in=3。

### 5.4 T-34

不可达：`Unit_T34_85M #19914` 前向闭包（递归展开 List/MapList/Map）= 295 个对象，与 `#113494` 交集 **0**；与 10 个祖先也交集 0。`core/deep_clone.py` 的 `CLONE_CLASSES`（12 个类）不含任何 `TLabel*` 类。它只属于全局 3D 标签系统（城市名、山名、debug IA 文本），不是任何单位的模块或外观链成员。

---

## 6. 管线上下文 / 谁和它搭配

### 6.1 5 个 composition 全表（16 条列表项）

| composition | 短名 | 成员（按序） | 含本类？ |
|---|---|---|---:|
| 18604 | RuseChronoLabelReferentiel | 18612 VerticalQuantizedOrientation → 18613 PostTranslateForArea | 否 |
| 18609 | ReinforcementTextReferentiel | 18613 PostTranslateForArea | 否 |
| 113489 | DebugLabelReferentiel | 113490 VerticalFollowView → 113491 FakePerspective → 113492 PostTranslate → 113493 PreTranslate → **113494** | 是，[4] |
| 113590 | CityLabelReferentiel | 113591 FaceCam → 113592 PixelConstant → 113593 PostTranslate → **113494** | 是，[3] |
| 113602 | MountainLabelReferentiel | 113591 FaceCam → 113592 PixelConstant → 113603 PostTranslate → **113494** | 是，[3] |

类分布：FaceCam 1、VerticalFollowView 1、VerticalQuantizedOrientation 1、PixelConstant 1、FakePerspective 1、PostTranslate 3、PostTranslateForArea 1、PreTranslate 1、ScaleAsInterface 1（共 11 个对象/9 个类；本类 3 条入边）。共享兄弟入边：#113591/#113592 各 2、#18613 为 2、其余多数为 1。

### 6.2 顺序敏感性的准确说法

本类执行的是线性算子：`diag(s,s,s,1)` 作用在 4×4 state 的行上。因此：

- 它与**只写 row3** 的 `PostTranslate` / `PreTranslate` **可交换**：先加平移再乘 row0..2 与先乘 row0..2 再加平移，结果相同（静态推断，T-SAI-02）。
- 它与**写 row0..2** 的 `FaceCam` / `PixelConstant` / `FakePerspective` / `VerticalFollowView` / `VerticalQuantizedOrientation` **不可交换**：若把本类放到它们之前，后面的步骤会覆盖/重写行 0..2（或在此前乘的数上再乘），效果改变或消失。当前三套链都把它放末项，保证在 FaceCam/PixelConstant 之后。
- 它与 PixelConstant 都是对 row0..2 乘标量的操作，两者都在 FaceCam 之后；它们彼此的顺序不改变结果（静态上两者只乘行 0..2；PixelConstant 有它自己的时间戳缓存）。
- Debug 链里：VerticalFollowView 写基 → FakePerspective 把 row0..2 乘 s_fp → PostTranslate 加 row3 → PreTranslate 用**当前** row0..2 把局部向量加进 row3 → ScaleAsInterface 乘 row0..2。注意 PreTranslate 的贡献在它执行时用的是 FP 之后、ScaleAsInterface 之前的 row0..2；之后 ScaleAsInterface 只乘 row0..2，不再动 row3，所以 PreTranslate 的贡献不会再被本类乘。

---

## 7. EXE 证据

| 项 | 值 |
|---|---|
| exe | `data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，imagebase 0x400000 |
| 类名串 | VA `0x19de0dc`（`TLabelTransformScaleAsInterface`）；唯一 xref 是 `0xe61993` 的 `push`（操作数在 0xe61994） |
| 类注册 | 包装 `0xe61940–0xe619d3`：push 0 / 0x10 / 0x19de0dc / 0xe63fe0 / [0x2053e6c] → `call 0x54f140` → `[0x2053eb4]` |
| class desc 引用 | `0xe5f0f5`、`0xe6014b`（dtor thunk）、`0xe61961`/`0xe619aa`/`0xe619c0`（注册/读写）、`0xe64004`（ctor）、`0xe67960`（getClass）；**无字段注册** |
| 对象大小 / ctor | 0x10；`0xe63fe0`（TBaseClass init → `[+0xc]=0` → vtable） |
| 主 vtable | `0x19ddd28`；`[10]`（+0x28）= `0xe66b20`（apply）；`[2]` = `0xe67960` getClass；RTTI `.?AVTLabelTransformScaleAsInterface@Eugen@@`（TD 0x1f24170，re_rtti L10257） |
| apply | `0xe66b20–0xe66b91`（`ret 4` 在 0xe66b8f）；逐条见 §1.2 |
| 全局指针 | `0x204b150` → `TUIManager_Deprecated`（vtable `0x19eea78`；RTTI TD 0x1f5a0cc）；`+0x20` 是 `TSingleton<TUIManager_Deprecated>::Meta`（vtable 0x19eea70，TD 0x1f5a0f8）；ctor `0xf822d0`，工厂 `0xf849b0`（alloc 0x124B） |
| 全局初始化 | ctor `0xf824cc` `[+0x114]=1.0f`、`0xf824d6` `[+0x118]=1.0f`；ctor 写全局 `0xf8237e`；dtor 清 0 `0xf82621` / `0xf82a25` / `0xf82cfb` |
| `+0x118` 写入 | 本档追到 `0xf834e1`（`0xf83340–0xf834e9`）；调用 `0xf83b1a`、`0xf84a4a`、`0xf8541d`（jmp） |
| 直接全局引用 | 15 处：0xb93cf2、0xb96961、0xb9a060、0xe3bf1a、0xe66b21、0xf8237e、0xf8260c、0xf82623、0xf82a06、0xf82a27、0xf82cdc、0xf82cfd、0xf83297、0xf832f7、0xf84aa2（其中只有 0xe66b2d 读 +0x118） |
| 对照 | PixelConstant 0xe66800 的收尾 0xe66917..0xe66942 用完全同形的 `[s,s,s,1.0]` 模板（行 0..2×s、行3×1.0）；FakePerspective 0xe665c0 也一样——本类不是特例 |
| RTTI | `archive/shelved/reverse_engineering/re_rtti.txt` L10257（本类）、L10239–10258（全族） |
| xref 索引的限制 | `re_xrefs.pkl` 只扫 `.text` 且目标须落在 0x401000–0x2000000：`0x204b150`（>0x2000000）和 data 段的 vtable 指针都不在索引里；需直接扫 .text 的 u32 模式。索引里的「xref 地址」是**指令地址**（如类名是 0xe61993，不是操作数地址 0xe61994） |

---

## 8. 怎么用 / 怎么改

> 提醒：它**没有 NDF 字段**。所有「调参数」都只能通过 composition 列表的保留/移除 + 运行时环境。

1. **进入**：不要从 `/unit` 找。按 id 或在三套 composition 的末项找：城市 #113594/#113600 → #113590 → [3]；山 #113604 → #113602 → [3]；DebugIA #115029 → #113495 → #113496 → #113489 → [4]。
2. **只影响一条链（隔离实验）**：备份 `everything.ndfbin` → clone 目标 composition（如 `#113590`→`g_city`）→ 在 clone 的 `Transformations` 中删除指向 #113494 的那项 → 把目标 descriptor 的 `LabelReferentiel` 重指 clone（只改 `#113594`，保留 `#113600`→原 #113590 对照）→ 进战略视图比较两条城市标签。想测山：clone #113602→g_mtn，重指 #113604；想测 DebugIA：clone #113489→g_dbg，重指 #113496。
3. **不要**删除对象 `#113494` 本身：三套 composition 都指向它（会 dangling）；删了也不会带参数效果。`#113590` 本身被 2 个城市 descriptor 共用（#113594/#113600），只改其中一个 descriptor 的引用才能做 A/B。
4. **没有 NDF 参数**：`_ShortDatabaseName`、`LowScale`/`HighScale`、`Translation` 都不是它的字段；不要硬写。要改变 s 只能改运行时（窗口大小/分辨率/UI 布局设置），或走调试器直接改 `[0x204b150]+0x118`（非 NDF 通道，未做）。
5. **给别的链加上**：clone 该 composition，把 `#113494`（作为 ObjectReference）追加到 `Transformations` 末尾，重指目标 descriptor。必须放在写 row0..2 的元素之后，否则被覆盖。RuseChrono #18604、ReinforcementText #18609 当前不含它。
6. **顺序**：三套现有链都是末项。它是线性缩放，和 PostTranslate/PreTranslate 可交换，但和 FaceCam/PixelConstant 等不可交换。不要重排、不要按字母排序。
7. **观察点**：城市名（#113594/#113600 两条），山标签（#113604），开启 debug IA 标签后的 debug 文本（#113496；上游 #113495/#115029）。**不会**影响 5 条反馈浮字（全走 #113607 TModernWarfare）与其余 3 个 debug 描述符（#113480/#113486/#113500）。
8. **默认 no-op**：ctor 把 +0x114/+0x118 设为 1.0，s==1.0 时 apply 提前返回。如果当前分辨率/布局没有触发 R>1 的项，删掉/加上 #113494 **看不到任何差别**——不能据此说它无效；先做 T-SAI-03 找触发条件。

---

## 9. 坑

1. **不是单位模块**：T-34 闭包 295 对象交集 0；不在 `CLONE_CLASSES`；不要从 `/unit` 的 Modules、`TApparenceModelModuleDescriptor`、Depiction 链找它。
2. **schema 搜不到 ≠ 不存在**：它是 10 个 0 属性类之一，`schema_reference.json`（365 键）与 `UNIT_SCHEMA.md` 缺省它，但 `schema_classes.json` 375 名单有、`class_schema_all.json` 记 `objects=1, property_count=0`；`everything.ndfbin` 有 1 个真实对象 `#113494`（0 字段）。
3. **【纠正旧档 1】不是 4 行同乘**：`0xe66b46..55` 构造 `[s,s,s,1.0]`；shufps 0xff 给 row3 的是 lane3=1.0，row0/1/2 才是 s。**row3（平移行 state+0x30）不变** → PostTranslate 的 z（18000/1000/100）与 PreTranslate 的 (0,-50,0) 不被本类缩放。
4. **【纠正旧档 2】不是「非 0 才乘」**：`ucomiss s,1.0f; lahf; test ah,0x44; jnp` 表示 **s==1.0f 才 no-op**。s=0 会清零行 0..2（不是关掉），s=NaN 会扩散 NaN。
5. **共享**：唯一对象 #113494 被 3 个 composition 共用（Debug [4]、City [3]、Mountain [3]）。在某个 composition 列表里删/加该项只影响那一条链；删掉对象本身则三套一起坏。clone #113494 无参数意义（0 字段）；重复插同一项会乘两次（s²，未测）。
6. **#113590 被两个城市 descriptor 共用**（#113594、#113600）；要单测需 clone composition 并重指其中一个 descriptor。
7. **顺序**：它在写 row0..2 的 FaceCam 等之后才有效（否则被覆盖）；与只写 row3 的 PostTranslate / PreTranslate 可交换。当前是末项，不要重排。
8. **s 不是 NDF 能改的**：来自运行时 `[0x204b150]+0x118`（`TUIManager_Deprecated` 单例，布局重算函数 0xf83340 写 1/R）。它也不是 `Option.ini` 的某个直接字段（`LabelsSize`/`HUDSize` 是否驱动未证）。
9. **`LowScale`/`HighScale` 不是它的字段**：那是 `TLabelTransformLerpScale`（class desc 0x2053eb0）的注册字段（0xe657d0–0xe65855）。本类 class desc [0x2053eb4] 没有任何字段注册。
10. **不是 TModernWarfare 那条路**：反馈浮字（#113607）与 3 个 debug 描述符走 TModernWarfare（自己内联缩放 + 隐藏 RefResolution @+0x44 (0,0)），改/删 #113494 不影响它们。`TModernWarfareLabelTransformation` 也不引用本类。
11. **默认 no-op**：ctor 的 +0x114/+0x118 是 1.0；若 R 没被布局触发，s=1.0 → 什么也不做。别因为数据存在就假设每帧都有可见缩放。
12. **NULL 安全**：[0x204b150]==0 时 apply 直接 ret 4，不崩；但也不生效。
13. **跨版本 id 变**：11 层里一直是 1 实例/3 入边/0 属性，但对象 id 有 102884→107974→108175→108177→113494 的变化。别把当前 id 当永久 id。
14. **唯一出现在 VFS 的 1/12,093 个 ndfbin** 里：不要到 UI 层的 components 等文件找它。
15. `apply` 只读 `[0x204b150]+0x118`，不读 NDF 字段（类 0 属性）；一个 4×4 state 里的 row0..2 具体被渲染器怎么用（quad 大小、是否还有 UI3DLayer 全局缩放）未跟到，视觉方向仍是开放问题。

### 9.1 受影响的旧档（需要 lead 回改）

本档核出的两个读法错误出现在以下已存在文件（行号按 2026-12-22 当时内容）：

| 文件 | 旧说法（错） | 更正 |
|---|---|---|
| `docs/modules/deep/TLabelTransformationComposition.md` L108 / L223 / L363；同名 JSON（`exe_evidence`、`element_classes` role 等） | 「非 0 时把矩阵 4 行同乘」 | s==1.0f 跳过；否则行 0..2×s、行 3×1.0 |
| `docs/modules/deep/TLabelTransformPostTranslate.md` L118 / L201 / L313 / L358；同名 JSON | 「[+0x118] 非 0 → state 的 4 行都乘 … 位移会被一起乘；T-PT-03 会放大本类位移」 | 行 3 不乘；PostTranslate 位移不被本类缩放；T-PT-03 的预期要改 |
| `docs/modules/deep/TLabelTransformPreTranslate.md` L26 / L173 / L265；同名 JSON | 「4 行同乘、本类贡献被 ScaleAsInterface 缩放」 | 同上；PreTranslate 的贡献不被它缩放 |
| `docs/modules/deep/TLabelTransformFaceCam.md` L76 / L243 / L348；同名 JSON | 「按界面缩放系数乘 4 行」 | 行 0..2×s、行3×1.0（FaceCam 的朝向基被同向缩放，这一层原本是对的） |
| `docs/modules/deep/TLabelTransformFakePerspective.md` L143 / L165；同名 JSON | 「最后把 4 行都乘界面缩放系数」 | 行 0..2×s |

还有 `TLabelTransformPostTranslate.md` L201 / `TLabelTransformationComposition.md` L223 的「!= 0」判定（应 s==1.0）。上面的更正同样适用。**本子 Agent 按派工只写了本类两个文件，没有修改这些旧档。**

---

## 10. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | 状态 | 规格（摘要） | 判读 |
|---|---|---|---|
| **T-SAI-01** | not_run | Backup；clone `#113590`→`g_city`，从其 `Transformations` 删除末项 `#113494`；只把 `#113594.LabelReferentiel` 重指 `g_city`，`#113600` 留 `#113590` 作对照。固定相机/城市，在多种分辨率/窗口大小/UI 设置下截两条城市标签，量宽度/高度与锚点。 | 某个 UI 状态下仅 `#113594` 标签尺寸与 `#113600` 有稳定比例差、锚点不变 → 生效且只缩方向基；所有设置下都没差 → s 恒为 1（做 T-SAI-03 找触发）；锚点也动 → 行3×1.0 的静态读法错。 |
| **T-SAI-02** | not_run | A：clone `#113590`→g 后把 clone 的 `#113494` 放到 City 链最前 `[#113494, FaceCam, PixelConstant, PostTranslate]`；B：放在 PostTranslate 之前 `[FaceCam, PixelConstant, #113494, PostTranslate]`；C：末项再追加一个 `#113494`。都只重指 `#113594`。 | A 应与无 #113494 等效（行0..2 被后置 FaceCam 覆盖）→ 只对 row0..2 写入者顺序敏感；B 应与末项一致 → 与 PostTranslate 可交换；C 若是平方倍 → 每次调用都生效。 |
| **T-SAI-03** | not_run | 若通道允许只读调试器：在标签可见时读 `[0x204b150]`、`+0x114`、`+0x118`；改窗口/分辨率/UI 设置重复读；在 `0xe66b2d` 下断点看 s。记录 null 与 s==1.0 的时段。 | s 多数 1.0 或指针 null → 默认 no-op；某些设置下 s≠1 → 记下条件给 T-SAI-01；看 s 是否跟 LabelsSize/HUDSize 或只跟窗口像素/布局尺寸。 |
| **T-SAI-04** | not_run | 需允许运行时内存写（否则不做）：在 City A/B 基础上，把 `[0x204b150]+0x118` 临时改 0.5、2.0、0.0（每次恢复）截城市/山/DebugIA 标签。 | 0.5/2.0 产生按比例且锚点不动的尺寸变化 → 证实乘数；0.0 若与 1.0 一样正常 → 分支不是 ==1，需重查；0.0 若标签消失 → 符合静态（不能拿 0 当关闭）。 |
| **T-SAI-05** | not_run | clone `#113590`→g_city 并删 #113494（只重指 #113594）；保留 #113600→#113590、#113604→#113602、#113496→#113489。在 s≠1 条件下同时看城市名、山名、DebugIA 文本。 | 只有 #113594 城市标签失去缩放、山与 DebugIA 仍随 UI 变 → 删列表项只影响该 composition；三者一起变/不变 → 另有全局缓存或 s 未触发。 |
| **T-SAI-06** | not_run | 可移植性：clone `#18604`（RuseChrono）或 `#18609`（Reinforcement）→g，把 `#113494` 追加到末尾；只重指一个相关 descriptor（如 #18595，留 #18601/#18602/#18603 对照），观察 s≠1 条件下标签大小。 | 只有被改的那条标签随 s 缩放 → 本类可移植、纯 row0..2×s；无变化 → s=1 或该标签渲染路径不同。 |

完整的 `what` / `result` 文本见同名 JSON 的 `tests` 数组。所有状态均为 `not_run`；**本轮未启动游戏、未改 NDF**。

---

## 11. 未知项 / open questions

1. **`[0x204b150]+0x118` 的运行值与触发条件**：默认 1.0；什么分辨率/窗口尺寸/游戏选项会让 0xf83340 的 R>1？`Option.ini` 的 `[gui_hud] LabelsSize=3 / HUDSize=0 / MinimapSize=0` 或 `DefaultResolution=1280x800` 与 R 的关系未证（只看到选项串存在）。
2. **0xf83340 里的字段语义**：`+0xa0..+0xcc`、`+0x104` 的 12-byte 记录、`+0x114` 的名字/单位；静态看是「视口/布局矩形 + 越界阈值记录 → max z → 倒数」，但没有符号/源码。R 是否就是游戏里用户可见的 UI 缩放设置？未测。
3. **视觉方向**：apply 乘的是 `s=1/R`（R≥1.0 → s≤1.0）。若 FaceCam 的 row0/1/2 真是相机 right/−up/−forward 基，s≤1 会缩小标签方向基（视觉变小），这更像「补偿界面放大」而不是「跟随界面放大」。类名 ScaleAsInterface 的意图只有在 T-SAI-01/03 屏幕实测后才能定；目前只确定数学。
4. **state 的下游消费者**：`TLabelInstance` / `UI3DLayer` 怎么用这 4×4（quad 尺寸、是否还有 UI 全局缩放）；本轮只到 composition.apply 为止。
5. **为什么用倒数的 +0x118 而不是 +0x114**：设计意图（是否 UI3D 层坐标约定相反，或标签原按像素量）无代码路径可证。
6. **TUIManager_Deprecated 的时代**：名字说旧 UI；它只被 composition 型标签（City/Mountain/DebugIA）用，而 TModernWarfare 路径（反馈浮字+其余 debug）不用它。它是否是旧机制遗留、是否等价于 TModernWarfare 的隐藏 RefResolution，未证。
7. **是否还有其它读 +0x118 的路径**：15 个 `[0x204b150]` 直读点中只有 0xe66b2d 读它；但可能有先拷指针再读的间接路径（本轮没做跨函数数据流）。
8. **三套标签在典型画面是否都可见**：city 的 2 个 descriptor 是 0 入边 top-level；debug IA 需开关。不可见时 T-SAI-01 无法观测。
9. **重复插入 / 克隆后插入** 是否被加载器接受（静态上 composition 循环无去重、无条件，但未测；T-SAI-02 C）。
10. **`TUIManager_Deprecated` 构造/析构时机**：0xf849b0 工厂何时被调用？[0x204b150]==0 的时段标签由谁缩放？未跟调用者。

---

## 12. 证据 / 来源 / 复算

### 12.1 数据复算（只读）

- `data/ndf/everything.ndfbin`：1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 30,362 字符串 / 16,219 TRAN。
- 本类 class index **247**；声明属性 **0**；对象 `[113494]`（top=False，0 props，offset `0x1079a78`，原始 `f7 00 00 00 ab ab ab ab`）。
- 全库 385,812 条 ObjectReference 递归扫描 → 入边 **3**（113489[4]、113590[3]、113602[3]），出边 0。
- 反向 BFS（含自身）10 对象 / 7 类；前向 BFS 1 对象。T-34 #19914 前向闭包 295 → ∩ 本类 = 0。
- `data/reports/schema_classes.json` L179 有本类；`data/reports/schema_reference.json` 365 键无本类；`data/schema/unit_schema/class_schema_all.json` L6120 `objects=1, property_count=0, properties={}`；旧 bigmek `class_schema_all.json` L6120、`component_audit.json`（L6332 / L42738）同。
- 全 VFS：`core/game_data.py` → 12,093 个 `*.ndfbin` 全部 `ndf.Ndf` 解析成功；只有 `everything.ndfbin` 的 CLAS 含本类。
- 11 个 `data/orig/_ndfL_*.orig` 历史层（edat 取 everything.ndfbin → ndf.Ndf）：375 类、class index 247、0 属性、1 实例、3 入边、位置 4/3/3 恒定；id：102884（48574–49964）→107974（58710）→108175（59095）→108177（59638–116084）→113494（130278/131544）。
- 全族：5 composition / 16 条列表项 / 11 对象 / 9 类。类分布：FaceCam 1、VerticalFollowView 1、VerticalQuantizedOrientation 1、PixelConstant 1、FakePerspective 1、PostTranslate 3、PostTranslateForArea 1、PreTranslate 1、ScaleAsInterface 1。

### 12.2 EXE（只读，未运行）

- 类注册 `0xe61940` 包装（`0xe61993 push 0x19de0dc`）→ class desc `[0x2053eb4]`；ctor `0xe63fe0`；vtable `0x19ddd28`，`[+0x28]=0xe66b20`。
- apply `0xe66b20–0xe66b91` 逐条；`[0x19407b8]=1.0f`；`[s,s,s,1.0]` lane 构造与 shufps 0xff/0xaa/0x55/0x00 对应 row3/2/1/0。
- 全局 `[0x204b150]` = `TUIManager_Deprecated`（vtable `0x19eea78`）；ctor `0xf822d0`，工厂 `0xf849b0`；`+0x114/+0x118` 均初始 1.0（0xf824cc/0xf824d6）；全局写 `0xf8237e`；清零 `0xf82621`/`0xf82a25`/`0xf82cfb`。
- `+0x118` 写 `0xf834e1`（`0xf83340–0xf834e9`）；调用 `0xf83b1a` / `0xf84a4a` / `0xf8541d`（jmp）；`+0x114` 使用者 `0xf84aa6`，`+0xc8/+0xcc` 0xf8329b/0xf832a8/0xf832fb/0xf83308，`+0xe0` 0xe3bf26。
- 全 `.text` 15 个 `0x204b150` 直接引用；`0x2053eb4` 的 7 个指令地址见 §7。类名字符串块相邻的 LowHeight/HighHeight/LowScale/HighScale 属 `[0x2053eb0]` `TLabelTransformLerpScale` 的字段注册（0xe657d0–0xe65855），不是本类。
- RTTI：`re_rtti.txt` L10257（本类）、L10239–10258（全族）。

### 12.3 文档 / 社区

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案格式）。
- [DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001（IMPR import 口径；本类 0 属性/0 TRAN，无影响）。
- 兄弟深档：[TLabelTransformationComposition.md](TLabelTransformationComposition.md)、[TLabelTransformFaceCam.md](TLabelTransformFaceCam.md)、[TLabelTransformFakePerspective.md](TLabelTransformFakePerspective.md)、[TLabelTransformPostTranslate.md](TLabelTransformPostTranslate.md)、[TLabelTransformPreTranslate.md](TLabelTransformPreTranslate.md)、[TCityLabelDescriptor.md](TCityLabelDescriptor.md)、[TDebugLabelDescriptor.md](TDebugLabelDescriptor.md)、[TModernWarfareLabelTransformation.md](TModernWarfareLabelTransformation.md)。
- 数据库文档：[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1/§5.1；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md)（无本类行）。
- 社区/仓库：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（只列 3D 浮动标签族，未点名本类）；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` L1–41（grep 0 命中）；docs/modules/03-visual.md、UNIT_AUTHORING_GUIDE.md 0 命中。
- web_search（2026-12-22）：`"TLabelTransformScaleAsInterface" Wargame`、`"LabelTransformScaleAsInterface" Wargame Red Dragon`、`Wargame Red Dragon NDF label transform composition LabelReferentiel`、`Eugen WarGame3 "ScaleAsInterface"` —— 无相关命中（同名 ScaleAsInterface 是无关的 Go blueprint 向量函数）。
- 旧工具：`archive/shelved/bigmek_data/schema/class_schema_all.json` L6120（objects=1, property_count=0）。

### 12.4 复算脚本（%TEMP%，只读）

`sai_inspect.py`（schema 结构）、`sai_data.py`（类/实例/入边/零属性类）、`sai_facts.py`（闭包/T-34）、`sai_vfs_scan2.py`（全 VFS 12,093 ndfbin）、`sai_hist.py` / `sai_hist2.py`（11 层历史）、`sai_ui*.py`（EXE：类注册、vtable、apply、0x204b150、0xf83340）、`sai_sim.py`（SSE lane 复算）。全部只读，未改任何数据文件（除本档两个交付文件）。

### 12.5 状态说明

- 类名、实例数、属性（0）、入边、出边、闭包、跨版本：**确定**（全量复算 + schema 三方一致）。
- apply 的逐条 SSE、分支、全局指针、0xf83340 的写入公式：**EXE 静态确定**（只读反汇编，未运行）。
- 游戏内视觉强度、s 的运行值/何时 ≠1、方向（变大还是变小）：**未实测** → `status=needs_test`；`tests` 全 `not_run`。
