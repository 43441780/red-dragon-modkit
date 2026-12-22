# TLabelTransformationComposition · 标签变换组成（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/数量/顺序：全量只读复算 + EXE 静态核对；视觉数值未实测）
> 作者 `deep-labeltranscomp` ｜ 更新 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top）＋ `data/reports/schema_reference.json` ＋ `data/orig/WarGame3.exe.orig` 只读静态分析。
> **未启动游戏、未改 NDF。** 机器复算用 `%TEMP%\ltc_*.py`；只写了本档案与同名 JSON。

---

## 0. 一句话

**TLabelTransformationComposition 是 3D 浮动标签的“参照系 / 变换管线”容器**：它只声明 `_ShortDatabaseName` 和 `Transformations` 两个字段；5 个全局实例（RuseChrono、ReinforcementText、Debug、City、Mountain）各自持有一份有序的变换步骤列表，引擎按列表顺序对同一个标签矩阵串行调用每个 `TLabelTransform*` 子对象的 `apply`。

---

## 1. 它做什么 / 不是什么

### 1.1 在标签系统里的位置

`TCityLabelDescriptor`、`TMountainLabelDescriptor`、`TDebugLabelDescriptor`、`TRuseChronoLabelDescriptor`（以及 `TFeedbackLabelDescriptor`）都有一个 **`LabelReferentiel` 字段，类型是弱类型 `ObjectReference`**。实际数据里这个字段可指向两种同为 `TLabelTransformation` 子类的对象：

1. **TModernWarfareLabelTransformation** —— 把 Camera、Scene2D、尺度、PreTranslate、PostTranslate 全部塞在一个对象里的“单体”参照系（4 个实例）；
2. **TLabelTransformationComposition** —— 本类，把若干独立变换对象按列表串起来的“组合”参照系（5 个实例）。

本类**自己只存列表，不存任何几何参数**；所有平移、朝向、透视、缩放参数都在 `Transformations` 指向的子对象上。

```
TCityLabelDescriptor #113594 / #113600          (top-level, 0 入边)
  └ LabelReferentiel → #113590 TLabelTransformationComposition CityLabelReferentiel
        Transformations (ordered list, 4 items)
          ├ [0] #113591 TLabelTransformFaceCam                 Camera=TRAN[3] DefaultWorld
          ├ [1] #113592 TLabelTransformPixelConstant          Camera, Scene2D=TRAN[192]
          ├ [2] #113593 TLabelTransformPostTranslate          Translation=(0,0,18000)
          └ [3] #113494 TLabelTransformScaleAsInterface       (0 属性)
```

### 1.2 不是什么（容易混淆的邻居）

| 对象/类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。`Unit_T34_85M #19914` 前向闭包 295 个对象与本类及所有 `TLabelTransform*` 交集 **0**。 |
| **TLabelTransformPostTranslate** 等子类 | 本类的**元素**，不是本类的替代；参数在它们身上。 |
| **TModernWarfareLabelTransformation** | 并列的兄弟类，不是本类成员；4 个实例都不在本类任何 `Transformations` 里。 |
| **TLabelManager #113595 / TLabelDrawer #113596** | city/mountain label descriptor 上的同级字段（UI/渲染管理）；与本类无直接引用关系。 |
| **`TAreaColor` / `TAreaManager`** | 无关。`TAreaColor.md` 里看到的 EXE 字符串 `LabelTransformPostTranslateForArea` 是**本文件族的类名**，不是 `TAreaManager` 的字段；NDF 375 类中没有 `TAreaManager`，也没有同名属性。 |
| **TFeedbackLabelDescriptor（5 条反馈浮字）** | 5 条全部直接指向 `TModernWarfareLabelTransformation #113607`，**完全不经过本类**。 |

---

## 2. 数据一览

| 项 | 值 |
|---|---|
| 类名 / 声明属性数 | `TLabelTransformationComposition` / **2**（prop_id **407** `_ShortDatabaseName`、**408** `Transformations`） |
| 实例 | **5 个**：`#18604`、`#18609`、`#113489`、`#113590`、`#113602` |
| top 标记 | 5/5 `top=True` |
| 属性填充 | **10 / 10 = 100%**（`_ShortDatabaseName` 5/5，`Transformations` 5/5） |
| 命名 | 5/5 有 `_ShortDatabaseName`；**5/5 没有 `ClassNameForDebug`** |
| ObjectReference 入边 | **8 条**，来自 4 个类、8 个不同的 label descriptor |
| `Transformations` 出边 | **16 条** → **11 个不同对象** / **9 个类** |
| 列表长度分布 | 1×1、2×1、4×2、5×1（共 5 个列表） |
| 共享 | 4 个子对象被复用（`#18613`×2、`#113494`×3、`#113591`×2、`#113592`×2）；2 个 composition 本身被多个 label 共用（`#18609`×3、`#113590`×2） |
| 在 T-34 里 | **不在**：T-34 前向闭包 295 个对象交集 0 |
| 与 `schema_reference.json` 对照 | L6192 条目 `objects=5`、2 props，数值一致；`schema_reference` 只收有属性的 365 类，不含无属性的 `TLabelTransformScaleAsInterface` |

---

## 3. 声明属性（全部 2 个）

### 3.1 `_ShortDatabaseName`（TableString，prop 407，5/5）

- **含义**：对象内部短名 / 数据库名。5 个都是人工可读的 referentiel 名，**不是显示文本、不是本地化 hash、不决定变换**。5 个对象都只有 2 个属性，没有 `ClassNameForDebug`。
- **典型值（5 个，均唯一）**：

| id | `_ShortDatabaseName` |
|---:|---|
| 18604 | `RuseChronoLabelReferentiel` |
| 18609 | `ReinforcementTextReferentiel` |
| 113489 | `DebugLabelReferentiel` |
| 113590 | `CityLabelReferentiel` |
| 113602 | `MountainLabelReferentiel` |

- **改法 / 坑**：EXE 字段注册函数 `0xe65b80` 给基类注册 `_ShortDatabaseName`，但本轮没有找到运行时按该名字分派的代码；改名大概只影响工具/对象的可读性，是否有隐藏影响待测。**定位对象优先用 id**，不要靠名字猜“哪个是哪个”。不要把它和 label 的 `TextTypefaceName` / `TextStyleName` / `TFSName` 混淆，也不是单位式 `Descriptor_...` 命名。

### 3.2 `Transformations`（List，prop 408，5/5）

- **含义**：**有序的变换步骤列表**。每项是一个 `ObjectReference`，运行时为 `refptr<TLabelTransformation>` 子类对象；native 类型为 `evector<refptr<TLabelTransformation>>`，字段注册偏移 `0x10`、size `0x10`。
- **执行模型（EXE 静态证明）**：`TLabelTransformationComposition::apply`（vtable 末项 `0xe67080`）按数组顺序取出每个元素，`call [element_vtable+0x28]`，传入**同一个** 4×4 矩阵状态指针（`ret 4`）。**没有条件分支、没有权重、没有排序**——列表顺序就是执行顺序。
- **典型值**：见 §5 的 5 个列表。长度 1/2/4/4/5；共 16 条引用到 11 个对象、9 个类。
- **改法**：见 §8。**不要**把 `Translation`、`Camera` 等子对象字段加到 composition 上（严格 schema 只有 2 个属性）。要调某一步去改 `Transformations[i]` 指向的子对象；要增删/换序，先 clone 整个 composition 再操作副本。

---

## 4. `Transformations` 元素：9 个类 / 11 个对象

### 4.1 元素类速查

| 类 | 实例数 | 声明属性 | apply VA | 作用（类名 + 静态读法） |
|---|---:|---|---|---|
| `TLabelTransformFaceCam` | 1 | `Camera` | `0xe66550` | 面向相机：用 camera+0x140..0x160 的矩阵重写方向基，保留平移行 |
| `TLabelTransformVerticalFollowView` | 1 | `Camera`, `ZOrientation` | `0xe66ee0` | 垂直跟随视角；调 `0xe67690` 后写入方向基、保留平移 |
| `TLabelTransformVerticalQuantizedOrientation` | 1 | `Camera`, `IsLabelHorizontal`, `DynamicOrientationTimeConstante`, `DynamicOrientationHysteresisFactor`, `DynamicOrientationAnimDuration` | `0xe66f10` | 垂直量化朝向（朝向量化/平滑；具体公式未逆完） |
| `TLabelTransformPixelConstant` | 1 | `Camera`, `Scene2D` | `0xe66800` | 像素恒定缩放（按相机视口/FOV 算缩放） |
| `TLabelTransformFakePerspective` | 1 | `ScalePerAltitudeConstReso`, `Camera`, `Scene2D`, `ConstnessFactor` | `0xe665c0` | 伪透视缩放（按高度/相机） |
| `TLabelTransformPostTranslate` | 3 | `Translation` | `0xe66950` | 后平移：直接把向量加到状态矩阵平移行（state+0x30） |
| `TLabelTransformPostTranslateForArea` | 1 | `_ShortDatabaseName` | `0xe66950`（与 PostTranslate 同函数） | “区域后平移”；**NDF 里没有 Translation**，native ctor 清零，见 §9 |
| `TLabelTransformPreTranslate` | 1 | `Translation` | `0xe66ad0` | 前平移：用当前矩阵 0..2 行把局部向量送进平移行 |
| `TLabelTransformScaleAsInterface` | 1 | **无**（0 个声明属性） | `0xe66b20` | 读全局 `[0x204b150]+0x118` 的 float，非 0 时把矩阵 4 行同乘该系数 |

> ⚠️ `TLabelTransformScaleAsInterface` 因为声明 0 个属性，**不在 `schema_reference.json`（365 类）也不在 `docs/UNIT_SCHEMA.md`**；但原始 NDF 确实有 1 个对象 `#113494`（0 字段）且被 3 处引用。不要因为搜不到就认为它不存在。

### 4.2 11 个对象全值

| id | 类 | 短名 | 字段（全部） | 用在哪些 composition（次） |
|---:|---|---|---|---|
| 18612 | `TLabelTransformVerticalQuantizedOrientation` | — | Camera=`TRAN[3] DefaultWorld`；IsLabelHorizontal=`True`；DynamicOrientationTimeConstante=`4.0`；DynamicOrientationHysteresisFactor=`1.399999976158142`；DynamicOrientationAnimDuration=`0.5` | #18604（1） |
| 18613 | `TLabelTransformPostTranslateForArea` | `LabelTranslateForArea` | 仅 `_ShortDatabaseName` | #18604、#18609（2） |
| 113490 | `TLabelTransformVerticalFollowView` | — | Camera=`TRAN[3] DefaultWorld`；ZOrientation=`-9.0` | #113489（1） |
| 113491 | `TLabelTransformFakePerspective` | — | ScalePerAltitudeConstReso=`1.5`；Camera=`TRAN[3] DefaultWorld`；Scene2D=`TRAN[192] Fx_Deplacement_Boat_Front`；ConstnessFactor=`0.5` | #113489（1） |
| 113492 | `TLabelTransformPostTranslate` | — | Translation=`(0.0, 0.0, 1000.0)` | #113489（1） |
| 113493 | `TLabelTransformPreTranslate` | — | Translation=`(0.0, -50.0, 0.0)` | #113489（1） |
| 113494 | `TLabelTransformScaleAsInterface` | — | （无字段） | #113489、#113590、#113602（3） |
| 113591 | `TLabelTransformFaceCam` | — | Camera=`TRAN[3] DefaultWorld` | #113590、#113602（2） |
| 113592 | `TLabelTransformPixelConstant` | — | Camera=`TRAN[3] DefaultWorld`；Scene2D=`TRAN[192] Fx_Deplacement_Boat_Front` | #113590、#113602（2） |
| 113593 | `TLabelTransformPostTranslate` | — | Translation=`(0.0, 0.0, 18000.0)` | #113590（1） |
| 113603 | `TLabelTransformPostTranslate` | — | Translation=`(0.0, 0.0, 100.0)` | #113602（1） |

- 除 `#18613` 外，11 个元素对象都没有 `_ShortDatabaseName`/`ClassNameForDebug`，只能按 id 找。
- 所有 `Camera` 都是同一个 `TRAN[3] DefaultWorld`；两个 `Scene2D` 都是 `TRAN[192] Fx_Deplacement_Boat_Front`。这些是 `TransTableReference`，不是对象引用。

---

## 5. 五个 composition 实例全表

| id | `_ShortDatabaseName` | `Transformations`（顺序） | 长度 | 直接入边 |
|---:|---|---|---:|---|
| 18604 | `RuseChronoLabelReferentiel` | `#18612` VerticalQuantizedOrientation → `#18613` PostTranslateForArea | 2 | `#18595` TRuseChronoLabelDescriptor |
| 18609 | `ReinforcementTextReferentiel` | `#18613` PostTranslateForArea | 1 | `#18601`、`#18602`、`#18603` TRuseChronoLabelDescriptor |
| 113489 | `DebugLabelReferentiel` | `#113490` VerticalFollowView → `#113491` FakePerspective → `#113492` PostTranslate → `#113493` PreTranslate → `#113494` ScaleAsInterface | 5 | `#113496` TDebugLabelDescriptor |
| 113590 | `CityLabelReferentiel` | `#113591` FaceCam → `#113592` PixelConstant → `#113593` PostTranslate → `#113494` ScaleAsInterface | 4 | `#113594`、`#113600` TCityLabelDescriptor |
| 113602 | `MountainLabelReferentiel` | `#113591` FaceCam → `#113592` PixelConstant → `#113603` PostTranslate → `#113494` ScaleAsInterface | 4 | `#113604` TMountainLabelDescriptor |

### 5.1 各实例的上下文（谁在什么时候看见它）

- **#18604 RuseChronoLabelReferentiel** — CommandPoint 提示标签。`TRuseChronoLabelDescriptor #18595` 的 `LabelReferentiel`；`#18595` 被 3 个 `TGfxDescriptorRuseChrono`（`#18582/#18591/#115041`）指向，分别来自 `TCommandementZoneManagerDescriptor #18574`、`TDeploiementZoneManagerDescriptor #18575`、`TScriptZoneManagerDescriptor #115036` 的 `CommandPointFeedbackDescriptor`。
- **#18609 ReinforcementTextReferentiel** — 增援文本（陆/海/空）。`#18601/#18602/#18603` 三个 `TRuseChronoLabelDescriptor` 共用；各自经 3 个 `TGfxDescriptorRuseChrono` 来自三个管理器（#18574/#18575/#115036）的 `ReinforcementText{Land,Sea,Air}FeedbackDescriptor`。
- **#113489 DebugLabelReferentiel** — 调试 IA 标签。`TDebugLabelDescriptor #113496` → 被 `TGfxDescriptorDebugLabel #113495`（`GfxDescriptorDebugLabel`）的 `DebugLabelDescriptor` 指向 → 再上为 `TWorldConstantes #115029.GfxTextDebugIA`。4 个 `TDebugLabelDescriptor` 中**只有这一条**用本类（其余 3 条用 `TModernWarfareLabelTransformation`）。
- **#113590 CityLabelReferentiel** — 两个城市标签共用：`TCityLabelDescriptor #113594`（TextTypeface `TRAN[199] TIR_Missile`、MaxDistance 340000）与 `#113600`（`TRAN[202] FX_Tir_bombe`、MaxDistance 2147483648）。两个 descriptor 都是 **top-level、0 入边**。
- **#113602 MountainLabelReferentiel** — 山标签 `TMountainLabelDescriptor #113604`（MinDistance 6000、MaxDistance 270000、SymbolSize `(15,13,0)`、SymbolBorderSize 1.0）；descriptor 亦为 **top-level、0 入边**。

---

## 6. 引用关系

### 6.1 谁引用本类（入边 8 条，4 个类）

| 来源类.字段 | 条数 | 具体边 |
|---|---:|---|
| `TRuseChronoLabelDescriptor.LabelReferentiel` | 4 | `#18595→#18604`；`#18601/#18602/#18603→#18609` |
| `TCityLabelDescriptor.LabelReferentiel` | 2 | `#113594→#113590`；`#113600→#113590` |
| `TMountainLabelDescriptor.LabelReferentiel` | 1 | `#113604→#113602` |
| `TDebugLabelDescriptor.LabelReferentiel` | 1 | `#113496→#113489` |

全库 126,019 个对象的属性递归扫描（含 `List` / `MapList` / `Map` 的 key 与 value）没有其它入边。没有来自单位、模块、`TGfxDescriptor` 或任意 `List` 的引用。

### 6.2 本类引用谁

- **直接子对象**：16 条 `Transformations` 列表项 → 11 个对象（见 §4.2）。`Transformations` 是弱类型 `ObjectReference` 列表，**运行时**靠 `TLabelTransformation` 多态接口工作。
- **C++ 基类** `TLabelTransformation`：NDF 375 类中没有它；EXE 类注册 `0xe61e00` 创建它，本类 `0xe61eb0` 以 `[0x2053e6c]` 为父描述符，`TModernWarfareLabelTransformation` 同样以它为父。static 类型为 `refptr<TLabelTransformation>`。
- **子对象内部的 TRAN**（不是本类直接字段）：`Camera=TRAN[3] DefaultWorld`（所有有 Camera 的 5 个元素）；`Scene2D=TRAN[192] Fx_Deplacement_Boat_Front`（#113491、#113592）。

### 6.3 共享（改前先 clone）

| 对象 | 入边 | 谁共用 |
|---|---:|---|
| composition `#18604` | 1 | #18595（CommandPoint） |
| composition `#18609` | 3 | #18601/#18602/#18603（陆/海/空增援文本） |
| composition `#113489` | 1 | #113496（Debug） |
| composition `#113590` | 2 | #113594、#113600（两个城市标签） |
| composition `#113602` | 1 | #113604（山标签） |
| `#18613` PostTranslateForArea | 2 | #18604、#18609 的列表 |
| `#113494` ScaleAsInterface | 3 | #113489、#113590、#113602 的列表 |
| `#113591` FaceCam | 2 | #113590、#113602 的列表 |
| `#113592` PixelConstant | 2 | #113590、#113602 的列表 |
| 其余 7 个元素 | 各 1 | 各自唯一所属的 composition |

### 6.4 T-34 / 单位可达性

`Unit_T34_85M #19914` 的前向闭包（递归展开 `List` / `MapList` / `Map`）= **295** 个对象。它与本类 5 个实例、11 个 `TLabelTransform*` 对象、4 个 `TModernWarfareLabelTransformation` 的交集都是 **0**。本类属于全局 3D 标签（城市名、山名、debug、CommandPoint、增援文本），不在任何单位的模块/外观链中。

---

## 7. EXE 静态证据：顺序到底怎么生效

> `data/orig/WarGame3.exe.orig`（30,103,040 B，Build 131544，imagebase `0x400000`），只读 pefile + capstone；**未运行、未改**。

### 7.1 类与列表

- 类注册 `0xe61e00`（TLabelTransformation）→ `0xe61eb0` 以 `[0x2053e6c]` 为父描述符创建 TLabelTransformationComposition（全局 `[0x2053e74]`）；对象大小 `0x24`、构造器 `0xe64440`、vtable `0x19dda28`。
- 字段注册 `0xe65b80` 注册 `_ShortDatabaseName`（+0xc）；`0xe65ce0` 把 **`Transformations` 注册为 offset 0x10、size 0x10** 的 evector 字段。
- vtable 最后一项 `0xe67080` 是 apply：

```text
ecx = this
eax = [ecx+0x20]          ; count
esi = [ecx+0x1c]          ; begin
edi = esi + eax*4
while esi != edi:
    element = [esi]
    call [[element]+0x28](state_pointer)    ; 同一个矩阵状态
    esi += 4
```

- `ret 4`：只接受一个实参（4×4 矩阵状态指针）。一个 composition 的所有元素**依次修改同一个矩阵**，不是独立分支。

### 7.2 子对象 apply 的读法

| 元素 | 静态行为 |
|---|---|
| `TLabelTransformPostTranslate` | `0xe66950`：`movsd xmm2,[ecx+0x10]`（x,y）+ `movss xmm3,[ecx+0x18]`（z），`addps` 到 `[state+0x30]`（平移行）。 |
| `TLabelTransformPreTranslate` | `0xe66ad0`：把 `(x,y,z)` 分别乘 state 的行 0/1/2 再相加，加到平移行——局部坐标的前平移。 |
| `TLabelTransformFaceCam` | `0xe66550`：从 camera 对象 `+0x140..+0x160` 取矩阵重写 state 的行 0..2，并把原 `[state+0x30]` 保留。 |
| `TLabelTransformScaleAsInterface` | `0xe66b20`：若全局 `[0x204b150]` 非 0 且 `[eax+0x118]` 的 float 非 0，把 state 的 4 行都乘该 float。 |
| `TLabelTransformPostTranslateForArea` | vtable apply 与 PostTranslate **同为 `0xe66950`**；但 NDF 只有 `_ShortDatabaseName`，ctor `0xe63d90` 清零 +0x10..+0x18。 |
| 其余（VerticalFollowView / VerticalQuantizedOrientation / PixelConstant / FakePerspective） | 各有独立 apply（`0xe66ee0 / 0xe66f10 / 0xe66800 / 0xe665c0`）；本文只确认了字段与矩阵级读法，未把数值公式全部逆完。 |

### 7.3 其他 native 事实

- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt` L10239–10258）列出 **16** 个 `TLabelTransform*` 子类；实际 NDF 只实例化 9 个。多出的 7 个类没有 NDF 类/对象：`TLabelTransformVerticalFollowCam`、`TLabelTransformScaleFromZCamera`、`TLabelTransformYRatioConstant`、`TLabelTransformTieToFloor`、`TLabelTransformPreRotate`、`TLabelTransformPreScale`、`TLabelTransformLerpScale`。
- `TLabelNoTransformation`、`TLabelTransformation` 也在 native RTTI 中，但不在 NDF 375 类里，无对象。
- `TLabelInstance` 构造器 `0xe5e840` 会把第二个实参（`LabelReferentiel` 对象指针，经 `0x10c0730` 处理）存到 `instance+0x3c`，与 `UI3DLayer`（+0x38）一起传入。说明 descriptor 的 `LabelReferentiel` 确实进入 3D 标签实例；**本轮未追到**之后哪段 update/render 调用 `apply`。

---

## 8. 怎么用、怎么改

### 8.1 从哪里进去

本类没有单位入口，也不在 `/unit` 的 T-34 模块表里；只能从全局 3D 标签链或直接对象 id 进入：

- 城市标签：`TCityLabelDescriptor #113594 / #113600` → `#113590`
- 山标签：`TMountainLabelDescriptor #113604` → `#113602`
- debug IA 标签：`TDebugLabelDescriptor #113496` → `#113489`（其上游为 `TGfxDescriptorDebugLabel #113495` → `TWorldConstantes #115029.GfxTextDebugIA`）
- CommandPoint：`TRuseChronoLabelDescriptor #18595` → `#18604`
- 增援文本（陆/海/空）：`TRuseChronoLabelDescriptor #18601/#18602/#18603` → `#18609`

### 8.2 改一条 vs 改全局

**想只影响一个标签（隔离实验/单个城市）**：

1. clone 目标 composition（如 `#113590` → `g_city`）；
2. clone 要改的子变换（子变换经常共享，见 §6.3）；
3. 把 `g_city.Transformations` 中的对应项重指到新 clone，或在 clone 列表里删/换/重排；
4. 把目标 descriptor 的 `LabelReferentiel` 重指 `g_city`（例如只改 `#113594`，保留 `#113600→#113590` 作对照）；
5. 不要动其它引用者。

**想全局生效**：可以直接改原有 composition/子对象，但会影响所有共用者（`#113590` 是 2 个城市标签、`#18609` 是 3 个增援标签；`#113494` 影响 3 套、`#18613` 影响 2 套）。必须备份 NDF。

### 8.3 参数怎么调（第一轮只动一个）

- **位置偏移**：先试 `PostTranslate.Translation`：
  - city `#113593` z=`18000`；
  - debug `#113492` z=`1000`；
  - mountain `#113603` z=`100`。
  - 想试局部偏移：debug 的 `PreTranslate #113493` = `(0,-50,0)`。
  - 单位/方向未知（不是“米”；见 §11），先做 `T-LTC-01`。
- **透视/距离缩放**（仅 debug）：`FakePerspective #113491` 的 `ScalePerAltitudeConstReso=1.5`、`ConstnessFactor=0.5`。
- **朝向/朝向滞后**（CommandPoint）：`VerticalQuantizedOrientation #18612` 的 `IsLabelHorizontal=True`、`DynamicOrientationTimeConstante=4.0`、`DynamicOrientationHysteresisFactor≈1.4`、`DynamicOrientationAnimDuration=0.5`。
- **按界面缩放**：`ScaleAsInterface #113494` **没有字段**；只能通过保留/移除列表项启停（它读全局 `[0x204b150]+0x118` 的 float）。
- **相机/场景**：`Camera` 都是 `TRAN[3] DefaultWorld`；`PixelConstant`/`FakePerspective` 的 `Scene2D` 都是 `TRAN[192] Fx_Deplacement_Boat_Front`。填写时用 TRAN 下标/名字，**不要写 ObjectReference**。
- **增删元素**：`Transformations` 是列表，每项按顺序执行；不要排序。只能换成有 `TLabelTransformation` 行为的对象；数据中只用了 9 个 `TLabelTransform*` 类。`TModernWarfareLabelTransformation` 虽然是 native 兄弟子类，但**没有任何样本**把它当作列表项（混用未测）。

### 8.4 改完该看哪里

| 改动 | 观察 |
|---|---|
| `#113590` / `#113593`、`#113591`、`#113592`、`#113494` | 战略视图/大地图的**城市名**（两条城市描述符共用 `#113590`） |
| `#18609` / `#18613` | 部署/增援时陆、海、空 **ReinforcementText** 标签 |
| `#18604` / `#18612`、`#18613` | **CommandPoint** 槽的文字位置/朝向 |
| `#113489` / `#113490..#113494` | 开启 debug IA 标签后的 debug 文本（只有 `#113496` 这条用本类） |
| 任何本类/子对象 | **不会**改 TFeedbackLabelDescriptor 的浮动反馈字（它们用 `#113607`）、也不会改其余 3 个 debug 标签 |

---

## 9. 坑

1. **不是单位模块**，不在 T-34 闭包里；不要从 `Modules` / `TApparenceModelModuleDescriptor` / `Depiction` 找它。
2. 只有 2 个声明属性，严格 schema：不要给 composition 添加 `Translation`、`Camera` 等字段。
3. `Transformations` **顺序=执行顺序**（EXE apply 循环逐项调用同一个矩阵）；重排/删除会改数学结果。
4. **共享**：`#18613`×2、`#113494`×3、`#113591`×2、`#113592`×2；`#113590` 被 2 个 city label 共用、`#18609` 被 3 个增援 label 共用。不 clone 就改，会波及多处。
5. **反馈浮字不走本类**：5 个 `TFeedbackLabelDescriptor` 全指向 `TModernWarfareLabelTransformation #113607`；4 个 debug 标签中仅 `#113496` 用本类。
6. **`PostTranslateForArea #18613` 的特殊性**：只在 NDF 有 `_ShortDatabaseName`；native 父类是 `PostTranslate`、apply 与 PostTranslate 同地址 `0xe66950`、ctor 清零 Translation（+0x10..+0x18）。**当前数据下静态推断为零位移**；不要把它当可配置位移节点（待 `T-LTC-05`）。
7. **`TLabelTransformScaleAsInterface` 不在 schema_reference/UNIT_SCHEMA**（0 属性类被省略），但 NDF 里存在 `#113494` 且被 3 个 composition 引用。
8. `Camera`/`Scene2D` 是 **TRAN** 不是 ObjectReference；`Scene2D` 的值为 `TRAN[192] Fx_Deplacement_Boat_Front` 是 token 复用，不是“把标签放到船特效上”，不要按语义名字改。
9. 11 个元素里只有 `#18613` 有短名；其它只能按 id 定位。改前按 id 备份。
10. city/mountain 两个 descriptor 是 **top-level、0 入边**；不要因为“没人引用”就当它是死数据删除（引擎可能按类枚举）。5 个 composition 全部 top=True。
11. **不要被 `TAreaColor` 深档的 EXE 字符串邻接误导**：`LabelTransformPostTranslateForArea` 是本文件族的类名，不是 `TAreaManager` 的字段；NDF 里也没有这个属性。
12. `_ShortDatabaseName` 没有证据参与运行时变换；改它大概只影响工具可读性，不要用它做行为实验。

---

## 10. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

> 均未启动游戏；这里只写规格。`tests` 的完整文本见同名 JSON。

| id | 状态 | 规格（摘要） | 判读 |
|---|---|---|---|
| **T-LTC-01** | not_run | clone `#113590`→`g_city`，clone `#113593`→`g_post`，把 `g_post.Translation` z 18000→36000（或 0），挂回 `g_city`；`#113594.LabelReferentiel`→`g_city`，`#113600` 保留原 `#113590` 对照；战略视图固定镜头截图。 | 只有 `#113594` 对应的城市名垂直移动、对照不变 → `PostTranslate.Translation` 是位移且 clone 隔离成立；都不变 → 城市标签未显示或 z 被覆盖/单位另有含义。 |
| **T-LTC-02** | not_run | clone `#113489`→`g_dbg`，clone `#113493`→`g_pre` 并把 `(0,-50,0)`→`(0,-500,0)`；在 `g_dbg` 中把 PreTranslate 与 `#113492` PostTranslate 交换顺序；`#113496.LabelReferentiel`→`g_dbg`，开 debug IA 标签进战斗。 | 与原来相比位置/朝向不同 → 列表顺序参与运算；完全无差 → 被后续元素抵消或 debug 标签未显示（先确认可见性）。 |
| **T-LTC-03** | not_run | clone `#113489`→`g_dbg`；clone `#113491`→`g_fp`，A 组 `ScalePerAltitudeConstReso 1.5→3.0`，B 组 `ConstnessFactor 0.5→1.0`，分别挂到 `#113496.LabelReferentiel`；多镜头距离观察 debug 标签大小。 | 大小随高度变化的曲线/幅度改变 → 两字段参与伪透视；无变化 → 被后续 PixelConstant/FaceCam 覆盖或标签不可见。 |
| **T-LTC-04** | not_run | clone `#113590`→`g_city`，从列表移除 `#113494`；`#113594.LabelReferentiel`→`g_city`，`#113600` 留原 `#113590` 对照；两种 UI 缩放/分辨率下截图战略视图。 | 只有 `#113594` 的标签相对 UI 大小随 UI 缩放变化 → `#113494` 做界面缩放；否则该全局不作用于战略标签或另有路径。 |
| **T-LTC-05** | not_run | clone `#18609`→`g_reinf`，`g_reinf.Transformations=[]`；`#18601.LabelReferentiel`→`g_reinf`，`#18602/#18603` 留原 `#18609` 对照；触发陆增援文本。第二组把 `g_reinf` 列表换成 `[clone #113492，Translation=(0,0,5000)]` 再观察。 | 第一组陆/海/空位置一致 → `#18613` 当前对增援文本无可测作用（与静态推断一致）；第二组标签随 p 移动 → 管线允许其它 PostTranslate；若不动 → 位移被别处覆盖。 |
| **T-LTC-06** | not_run | clone `#18604`→`g_cp`，clone `#18612`→`g_orient`；A 组 `IsLabelHorizontal True→False`，B 组 `DynamicOrientationAnimDuration 0.5→3.0`、`DynamicOrientationTimeConstante 4.0→0.5`；分别重指 `#18595.LabelReferentiel`，旋转镜头看 CommandPoint 标签。 | 朝向基准/过渡速度按预期变化 → 元素控制量化 billboard；无变化 → 标签未显示、被矩阵覆盖或只在特定镜头生效。 |

---

## 11. 未知项 / open questions

1. **位移单位/坐标系**：`PostTranslate` 的 z=100 / 1000 / 18000、`PreTranslate` 的 y=-50 在矩阵行上可算，但单位（世界单位/厘米/像素）、方向、是否随 `PixelConstant`/`ScaleAsInterface` 缩放未实测；城市 z=18000 与山 z=100 的量级差原因未知。
2. **`PostTranslateForArea` 的真实用途**：NDF 只有类名；native 父类是 `PostTranslate`，apply 同地址 `0xe66950`、ctor 清零 Translation；未找到按类身份的动态分支。是零位移，还是另有外部处理？需 `T-LTC-05`。
3. **Camera / Scene2D 的解析**：`TRAN[3] DefaultWorld` 与 `TRAN[192] Fx_Deplacement_Boat_Front` 在渲染器里如何被使用？后者的名字像船只运动特效，却在 6 个变换对象（含 4 个 `TModernWarfareLabelTransformation`）里复用。
4. `VerticalFollowView`（ZOrientation=-9）、`VerticalQuantizedOrientation`（4.0/≈1.4/0.5）、`PixelConstant`、`FakePerspective`（1.5/0.5）、`ScaleAsInterface` 的**精确公式**与视觉强度未逆完；只确认了字段、矩阵级读法和 apply 入口。
5. `LabelReferentiel` 被 `TLabelInstance` ctor 存到 `instance+0x3c` 后，**哪段 update/render 调用 `apply`** 未追到；不能断言所有 3D 标签类型对“组合”完全等价。
6. **弱类型列表的边界**：`Transformations` 是 ObjectReference 列表，native 上 `TModernWarfareLabelTransformation` / `TLabelNoTransformation` 也是 `TLabelTransformation` 子类；把它们当列表元素能否运行？数据中没有样本。
7. **为何只有 9/16 个 native TLabelTransform* 被实例化**：缺 `VerticalFollowCam`、`ScaleFromZCamera`、`YRatioConstant`、`TieToFloor`、`PreRotate`、`PreScale`、`LerpScale`；它们是旧版本、工具/调试用，还是可在扩充 schema 后使用？
8. `_ShortDatabaseName` 是否在运行时被读取（按名解析/调试查找）？除注册代码外没有找到运行分支。
9. city/mountain 两个 descriptor 0 入边、5 个 composition 全部 top=True；引擎按类枚举还是另有隐藏引用？城市/山标签在实机里是否按预期出现需确认。

---

## 12. 证据与来源

### 12.1 数据复算（只读）

- `data/ndf/everything.ndfbin`：375 类 / 126,019 对象 / 1,996 属性 / 30,258 top；本类 5 个实例全部 `top=True`、每个 2 字段、10/10 填充。
- 声明：prop_id 407 `_ShortDatabaseName`、408 `Transformations`。
- 列表长度 / 类分布 / 共享 / 入边数字见 §2、§4、§6；全部由 `%TEMP%\ltc_analyze.py`、`ltc_refs.py`、`ltc_detail.py`、`ltc_closure.py` 等只读脚本按对象属性递归扫描得到。
- 与 `data/reports/schema_reference.json` L6192 的 `objects=5 / 2 props` 一致；`schema_reference` 只有 365 类（10 个 0 属性类缺省，含 `TLabelTransformScaleAsInterface`），`schema_classes.json` 为 375。
- T-34 前向闭包 295 对象；与本类/所有相关变换对象交集 0。

### 12.2 EXE 静态（只读，未运行）

- `data/orig/WarGame3.exe.orig`：类注册 `0xe61eb0`、ctor `0xe64440`、vtable `0x19dda28`、apply `0xe67080`、字段注册 `0xe65ce0`、`Transformations` offset 0x10 size 0x10。
- 子对象 apply：FaceCam `0xe66550`；VerticalFollowView `0xe66ee0`；VerticalQuantizedOrientation `0xe66f10`；PixelConstant `0xe66800`；FakePerspective `0xe665c0`；PostTranslate `0xe66950`；PostTranslateForArea `0xe66950`；PreTranslate `0xe66ad0`；ScaleAsInterface `0xe66b20`；ModernWarfare `0xe670b0`。
- `TLabelInstance` ctor `0xe5e840` 将 `LabelReferentiel` 存 `instance+0x3c`、`UI3DLayer` 存 `+0x38`。
- RTTI 清单：`archive/shelved/reverse_engineering/re_rtti.txt` L10239–10258。

### 12.3 文档 / 社区

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案格式）。
- [schema_reference.json](../../../data/reports/schema_reference.json) L6192 起；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L425、L434、L439、L444、L446、L462、L485、L520–521、L553–559、L563。
- [TGfxDescriptorRuseChrono.md](TGfxDescriptorRuseChrono.md) L136–139、L186、L199–201、L217–231、L347（#18604/#18609/#18613 的数据与上下文）。
- [TFeedbackLabelDescriptor.md](TFeedbackLabelDescriptor.md) L127–128、L315、L331（#113607 与 feedback 标签；说明“兄弟”关系）。
- [TTextStyle.md](TTextStyle.md) L231–235、L398；[TParagraphStyle.md](TParagraphStyle.md) L174（city/mountain descriptors → #113590/#113602）。
- [TAreaColor.md](TAreaColor.md) L57–61（仅用于反证：EXE 字符串邻接不是 `TAreaManager` 字段）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285 —— 唯一直接点名的社区/仓库文档（3D 浮动标签族，未必列本类）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` 全 41 行，对本族 **0 命中**；`docs/UNIT_AUTHORING_GUIDE.md`（391 行）无相关字段。
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1、§5.1（NDF 类型、严格 schema、弱类型 ObjectReference、Depiction 链）。

### 12.4 状态说明

- 结构、数量、名字、全部字段值与顺序、入边/出边、共享数：**确定**（全量复算）。
- “按列表顺序 apply”“PostTranslate=矩阵平移”“ScaleAsInterface=全局系数乘 4 行”等：**EXE 静态确定**，不是实际运行测量。
- 视觉结果、数值单位、ForArea 的真实行为、渲染调用点：**未实测**；`status=needs_test`。
