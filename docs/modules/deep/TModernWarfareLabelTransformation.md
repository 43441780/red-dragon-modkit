# TModernWarfareLabelTransformation · 现代战争标签变换（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构 / 字段 / 计数 / 引用 / 值分布：全量只读复算 + EXE 静态核对；视觉数值、单位、触发未实测）
> 作者 `deep-mwlabeltrans` ｜ 更新 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）＋ `data/reports/schema_reference.json` ＋ `data/orig/WarGame3.exe.orig` 只读静态。
> **未启动游戏、未改 NDF。** 复算脚本在 `%TEMP%\mw_*.py`；只写了本档案与同名 JSON。

---

## 0. 一句话

**TModernWarfareLabelTransformation 是 3D 浮动标签的“单体参照系”**：一个对象同时打包 `Camera` / `Scene2D` 的取景依据、按相机与高度/距离的缩放（`ScalePerAltitudeConstReso` + `ConstnessFactor`）、相机朝向基重建，以及 `PreTranslate` / `PostTranslate` 两个位移。它被 3 个 `TDebugLabelDescriptor` 和 5 个共用的 `TFeedbackLabelDescriptor` 通过 `LabelReferentiel` 指向，4 个实例全部 top-level、没有任何 ObjectReference 出边，也不在任何单位链里。

---

## 1. 它做什么 / 不是什么

### 1.1 在标签系统里的位置

`TFeedbackLabelDescriptor` 与 `TDebugLabelDescriptor` 都有一个弱类型 `ObjectReference` 字段 **`LabelReferentiel`**。数据里这个字段可以指向两种同为 `TLabelTransformation` 子类的对象：

1. **TModernWarfareLabelTransformation** —— 单体参照系（本类，4 个实例）；
2. **TLabelTransformationComposition** —— 组合参照系（5 个实例，`Transformations` 有序列表）。

本类自己的 `apply`（vtable 末项 `0xe670b0`）一次做完“相机朝向 + 缩放 + 两段平移”；composition 则把同类步骤拆成多个 `TLabelTransform*` 子对象，按列表顺序调用它们的 `apply`。

两条入口链（全部为 `ObjectReference`，括号内是对象 id）；括号中的 `TRAN[n]` 只是字段值，不是引用边：

```
TWorldConstantes #115029  (top, 0 入边, 全局单例)
├─ GfxTextAdjustedArtilleryShot → #113479 TGfxDescriptorDebugLabel
│    └ DebugLabelDescriptor → #113480 TDebugLabelDescriptor
│         └ LabelReferentiel → #113478 TModernWarfareLabelTransformation
│              "AdjustedArtilleryShotLabelReferentiel"  (Pre=(0,-50,0), Post z=200)
├─ GfxTextCritic → #113485 → #113486 → #113484 "CriticLabelReferentiel"
│                                        (Pre=(0,-50,0), Post z=800)
├─ GfxTextStun  → #113499 → #113500 → #113498 "StunLabelReferentiel"
│                                        (Pre=(0,-50,0), Post z=200)
└─ GfxTextDebugIA → #113495 → #113496 → #113489 TLabelTransformationComposition
                                          （不走本类）

TWorldInterface #115030  (top, 0 入边, 全局 UI 单例)
└─ FeedbackTextManager → TFeedbackTextManager #115033
     └ FeedbackDescriptors[0..4] = [#113608, #113611, #113613, #113615, #113617]
          └ LabelReferentiel（5 条都指向同一个）→ #113607 "FeedbackLabelReferentiel"
               (无 PreTranslate, Post z=1000)
```

**它做什么（按 apply 的静态读法）**

- **朝向**：从 `Camera` 对象的 `+0x140 / +0x150 / +0x160` 三行 4×4 矩阵重建 state 的前三行（与 `TLabelTransformFaceCam` 同类动作）；可理解为 label billboard/面向相机。
- **缩放**：按 `Camera` 的视场项（+0x2dc）与位置（+0x188..+0x19c）、`Scene2D` 的 `+0x12c − +0x124` 跨度，算出两个缩放候选；`ScalePerAltitudeConstReso` 直接进其中一个候选的分子，`ConstnessFactor` 决定在两个候选间取 `min + (a − min) × factor` 的混合程度。
- **平移**：`PreTranslate` 先乘当前“朝向/缩放后”的 orientation 行（局部基），`PostTranslate` 直接加到平移行（输出空间）。
- **缓存**：用全局 `[0x1fddd68]` 与对象 `+0x20` 比较；相同则跳过重算，复用 `+0x1c/+0x24/+0x4c`。

**它不做什么**：不存文字、本地化、颜色、字体、段落、时间、淡入淡出、触发条件；没有列表、没有子对象、没有任何 ObjectReference 出边。它既是 3 个调试浮字参考系，也是 5 条反馈浮字的唯一参考系。

### 1.2 不是什么（容易混淆的邻居）

| 对象 / 类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。`Unit_T34_85M #19914` 前向闭包 295 个对象与本类 4 个实例交集 **0**；`core/deep_clone.py` 的 `CLONE_CLASSES` 也不含本类。 |
| **`TLabelTransformationComposition`** | 同父兄弟（父为 native `TLabelTransformation`）。5 个 composition 的 `Transformations` 列表里是 11 个 `TLabelTransform*`，**没有本类**；`TDebugLabelDescriptor #113496`（DebugIA）用的就是 composition，而不是本类。 |
| **`TViewVariantDescriptor`** | **无关**。它只有 `RenderLayerName`（TableString）、28 个实例、0 个 ObjectReference 出边；控制渲染层，不引用本类，本类也不引用它。 |
| **`TLabelTransformFaceCam` / `TLabelTransformFakePerspective` / `TLabelTransformPreTranslate` / `TLabelTransformPostTranslate` 等** | 那些是 composition 的子对象类（另一条“组合”路线）；本类是“一块打包”。共享字段名（Camera / Scene2D / ScalePerAltitudeConstReso / ConstnessFactor）只是同一套数学在两条路线复用。 |
| **`TFeedbackLabelDescriptor` / `TDebugLabelDescriptor`** | 本类的**消费者**（`LabelReferentiel`），不是本类字段。 |
| **`TLabelManager` / `TLabelDrawer` / `TLabelInstance` / `TDebugLabelInstance`** | 标签系统的其它零件或运行时类，不是本类；本类只做“变换参照系”。 |
| **`TModernWarfare*` gameplay 模块** | 只是类名前缀相同（“ModernWarfare”是 WGRD 的现代战争数据族命名）；本类不是任何玩法模块，也没有 Controller。 |

---

## 2. 数据一览

| 项 | 值 |
|---|---|
| 类名 / 声明属性数 | `TModernWarfareLabelTransformation` / **7**（prop_id 1423–1429；`class_id` 0-based = 240） |
| 实例 | **4 个**：`#113478`、`#113484`、`#113498`、`#113607` |
| top 标记 | **4/4 `top=True`** |
| 命名 | 4/4 有 `_ShortDatabaseName`；4/4 无 `ClassNameForDebug` |
| 属性填充 | **27 / 28 = 96.43%**（唯一缺的是 #113607 的 `PreTranslate`） |
| 出边 | ObjectReference **0** 条；TransTableReference **8** 条（Camera 4 + Scene2D 4） |
| 入边 | **8** 条 / 8 个不同源对象 / 2 个源类（TFeedbackLabelDescriptor 5、TDebugLabelDescriptor 3） |
| 入度分布 | #113607 = **5**；#113478 / #113484 / #113498 = 各 **1** |
| 前向闭包 | 每个实例都只有自己（闭包大小 1）；并集 4 |
| 反向闭包 | **18** 个对象 / 7 个类；0 入边的根：`TWorldConstantes #115029`、`TWorldInterface #115030` |
| 在 T-34 里 | **不在**：T-34 前向闭包 295 个对象 ∩ 本类 = 0 |
| 与 `schema_reference.json` 对照 | L21727 起 `objects=4`、7 props，与数据一致（该文件的释义是自动直译，见 §3） |

---

## 3. 声明属性（全部 7 个）

字段的 NDF 声明顺序（prop id 顺序）是：`_ShortDatabaseName`、`ScalePerAltitudeConstReso`、`Camera`、`Scene2D`、`ConstnessFactor`、`PreTranslate`、`PostTranslate`（`schema_reference.json` 的展示顺序是字母序，不要混）。4 个实例的完整值见 §4。

### 3.1 `_ShortDatabaseName`（TableString，prop 1423，4/4）

- **EXE**：+0xc，属**基类** `TLabelTransformation` 的字段（基类字段注册 `0xe65b80` 用 helper `0x572630` 注册，名字串 @0x194fc80）。
- **含义**：对象内部短名 / STRG 字符串，人读与调试用；不是显示文本，不是本地化 key，也不是变换参数。4 个名字都在点名用途：

| id | 值 | STRG idx |
|---:|---|---:|
| 113478 | `AdjustedArtilleryShotLabelReferentiel` | 29401 |
| 113484 | `CriticLabelReferentiel` | 29404 |
| 113498 | `StunLabelReferentiel` | 29410 |
| 113607 | `FeedbackLabelReferentiel` | 29423 |

- **注意**：schema 的通用释义写“内部短名（Descriptor_ 前缀）”，但本类 4 个名字都没有 `Descriptor_` 前缀，别按前缀去猜。未找到按该名字分派的引擎代码；改名是否安全未实机（T-MWT-08）。定位请用 id。

### 3.2 `ScalePerAltitudeConstReso`（Float32，prop 1424，4/4 = 1.5）

- **EXE**：+0x10，helper `0x544860`（float），名字串 @0x19ddfa8。
- **含义**：静态读法：apply 重算时写 `+0x1c = 本值 / span`（span = `Scene2D[+0x12c] − Scene2D[+0x124]`），作为两个缩放候选之一；名字可直译为“按高度恒定的缩放（分辨率基准）”。值 1.5 是乘性常量，**不是百分比**；真实单位/视觉强度未实测。
- **改法**：一次只动一个对象（推荐 `#113484`），先试 1.0 / 3.0，固定镜头与分辨率比较。0 或负数的后果未知。运行时若隐藏的 `RefResolution` 非零还会再乘分辨率因子（当前数据为 0，跳过）。

### 3.3 `Camera`（TransTableReference，prop 1425，4/4 = TRAN[3] DefaultWorld）

- **EXE**：+0x14，helper `0x6e7ec0`；名字串 @0x193b5cc。
- **含义**：相机上下文。apply 将运行时解析到的相机对象当指针用：`+0x140/+0x150/+0x160`（4×4 矩阵的 3 行）重建朝向基；`+0x188..+0x19c` 位置、`+0x2dc` 视场项参与缩放。
- **典型值**：`TRAN[3] DefaultWorld` ×4。全库 `TRAN[3]` 共 **114** 次（`TDepictionMissileSelector` 55、`TCosmeticSkeletalAnimationOperatorDesc` 27、`TMetaCircleDrawer` 7 … 本类 4）。
- **改法/坑**：只能写 TRAN 下标（如 `tran: 3`），**不是** ObjectReference、不能写 `@id`。不要用换 token 当调偏移的手段。换 token 未测，可能崩溃或不显示（T-MWT-07）。

### 3.4 `Scene2D`（TransTableReference，prop 1426，4/4 = TRAN[192] Fx_Deplacement_Boat_Front）

- **EXE**：+0x18，helper `0x6f1950`；名字串 @0x1969944。
- **含义**：apply 将解析对象当指针，读 `+0x124` 与 `+0x12c` 两个 float，**差值**作 span 去归一化两个 scale 候选：`+0x24 = 2 × 相机项 / span`，`+0x1c = ScalePerAltitudeConstReso / span`。token 名像船只运动特效，真实类型/两个字段含义未定位。数据中另外 3 处同 token：`TLabelTransformFakePerspective #113491`、`TLabelTransformPixelConstant #113592`、`TGFxInstanceDirectRenderHandler.Scene`；全库共 7 次。
- **改法/坑**：同样只写 TRAN 下标。**不要按 token 名字“修正”**，也不要改写成 `@对象`。

### 3.5 `ConstnessFactor`（Float32，prop 1427，4/4 = 0.5）

- **EXE**：+0x28，helper `0x544860`；名字串 @0x19ddfc4。
- **含义**：两个缩放候选的混合权重。apply 在算出 a（含 `+0x24` 项）与 b 后，取 `min(a,b)`，再按本字段向 a 线性混合：`min + (a − min) × factor`（`0xe672cf–0xe672f9`）。名字里的 constness 更像“保持屏幕尺度不变的程度”，不是 const 常量。
- **典型值**：0.5 ×4。`factor=0` 完全取较小者，`1` 完全取 a（边界未实测）。一次只动它一个。

### 3.6 `PreTranslate`（Vector，prop 1428，3/4 = (0,-50,0)）

- **EXE**：+0x2c 起 12 B，helper `0x544c60`；名字串 @0x19de120。
- **含义**：**局部空间**的前置平移。apply 末尾把三个分量分别乘当前 camera-facing/缩放后的 orientation 行 0/1/2 再相加，最后与平移行合并；所以受朝向与缩放影响，是“贴在标签自身基上”的偏移。
- **典型值**：`(0.0, -50.0, 0.0)` ×3（#113478/#113484/#113498）；**#113607 缺此字段**。
- **缺省**：EXE 构造器 `0xe64630` 把 +0x10..+0x48 清零，因此缺失 = 0（等效 `(0,0,0)`），**不是**继承 debug 的 (0,-50,0)。要给 #113607 补，先 clone，再新增 Vector 字段（T-MWT-05）。单位与负 y 的实际屏幕方向未实测。

### 3.7 `PostTranslate`（Vector，prop 1429，4/4）

- **EXE**：+0x38 起 12 B，helper `0x544c60`；名字串 @0x19de130。
- **含义**：**输出空间**的后置平移。apply 最后把三个分量广播，直接加到状态矩阵平移行（state+0x30），不乘朝向基。
- **典型值**：

| 值 | 实例 |
|---|---|
| `(0.0, 0.0, 200.0)` | #113478、#113498 |
| `(0.0, 0.0, 800.0)` | #113484（Critic） |
| `(0.0, 0.0, 1000.0)` | #113607（5 条反馈共用） |

- **改法/坑**：调高度/竖直位置优先改 z；单位和正方向未实测（200/800/1000 的量级提示世界空间大单位，不像 UI 像素）。#113607 有 5 个消费者，单独改一条必须先 clone。

---

## 4. 4 个实例全表

所有实例共有的值：`ScalePerAltitudeConstReso=1.5`、`Camera=TRAN[3] DefaultWorld`、`Scene2D=TRAN[192] Fx_Deplacement_Boat_Front`、`ConstnessFactor=0.5`。

| id | `_ShortDatabaseName` | `PreTranslate` | `PostTranslate` | 字段数 | 被谁引用（入度） | 上游根 |
|---:|---|---|---|---:|---|---|
| 113478 | AdjustedArtilleryShotLabelReferentiel | (0,-50,0) | (0,0,200) | 7 | #113480 TDebugLabelDescriptor（1） | #113479 ← TWorldConstantes #115029.GfxTextAdjustedArtilleryShot |
| 113484 | CriticLabelReferentiel | (0,-50,0) | **(0,0,800)** | 7 | #113486 TDebugLabelDescriptor（1） | #113485 ← TWorldConstantes #115029.GfxTextCritic |
| 113498 | StunLabelReferentiel | (0,-50,0) | (0,0,200) | 7 | #113500 TDebugLabelDescriptor（1） | #113499 ← TWorldConstantes #115029.GfxTextStun |
| 113607 | FeedbackLabelReferentiel | **（缺）** | **(0,0,1000)** | 6 | #113608/#113611/#113613/#113615/#113617 TFeedbackLabelDescriptor（**5**） | #115033.FeedbackDescriptors ← TWorldInterface #115030.FeedbackTextManager |

### 4.1 三个 TDebug 参考系（#113478 / #113484 / #113498）

- 3 个 `TDebugLabelDescriptor` 没有 `_ShortDatabaseName`（需要按 id 或链定位）：#113480（AdjustedArtilleryShot）、#113486（Critic）、#113500（Stun）。
- 同父 `TGfxDescriptorDebugLabel`：#113479 `GfxDescriptorAdjustedArtilleryShotLabel`、#113485 `GfxDescriptorCriticLabel`、#113499 `GfxDescriptorStunLabel`；由 `TWorldConstantes #115029` 的三个 GfxText* 字段进入。
- 三个参照系的字段只有 `PostTranslate.z` 不同：800 给 Critic，200 给 AdjustedArtilleryShot 与 Stun；`#113478` 与 `#113498` 全字段逐值相同（同值不等于同对象）。
- 第 4 个 TDebug（#113496 DebugIA）→ `TLabelTransformationComposition #113489`，不经过本类。

### 4.2 一个 TFeedback 参考系（#113607）

- `TWorldInterface #115030`（top、0 入边）只有 `FeedbackTextManager` 这个入口到 `TFeedbackTextManager #115033`；后者 `FeedbackDescriptors` 列表（5 项，顺序 `#113608 → #113611 → #113613 → #113615 → #113617`）指向 5 个 `TFeedbackLabelDescriptor`（top=True、各 1 条入边）。
- 5 个 descriptor **全部**的 `LabelReferentiel` → #113607，同一个对象（入度 5）。它们都没有 `_ShortDatabaseName`；槽位→文案/事件的映射在 T-FBL-01 未跑前未知。
- #113607 只有 6 个字段：**没有 PreTranslate**（ctor 缺省 0），`PostTranslate.z=1000` 是本类 4 个中最大的。

---

## 5. 引用关系

### 5.1 谁引用本类（入边 8 条）

| 源对象 | 源类 | 字段 | 目标 |
|---:|---|---|---:|
| 113608 | TFeedbackLabelDescriptor | LabelReferentiel | 113607 |
| 113611 | TFeedbackLabelDescriptor | LabelReferentiel | 113607 |
| 113613 | TFeedbackLabelDescriptor | LabelReferentiel | 113607 |
| 113615 | TFeedbackLabelDescriptor | LabelReferentiel | 113607 |
| 113617 | TFeedbackLabelDescriptor | LabelReferentiel | 113607 |
| 113480 | TDebugLabelDescriptor | LabelReferentiel | 113478 |
| 113486 | TDebugLabelDescriptor | LabelReferentiel | 113484 |
| 113500 | TDebugLabelDescriptor | LabelReferentiel | 113498 |

- 合计 **8 条 / 8 个不同源 / 2 个源类**。全库递归扫描所有对象所有属性（含 List / MapList / Map 的 **key 与 value**）后，没有其它入边，也没有隐藏的 Map-key 入边。
- 入度：#113607 = 5；#113478 / #113484 / #113498 = 各 1。
- **TViewVariantDescriptor 不是引用者**：它只有 `RenderLayerName` 一个 TableString、0 个 ObjectReference 出边（28 实例 / 26 条 ViewVariantDescriptor 入边）。和本类没有关系。
- 也没有任何 `TUnite*` / 单位模块 / `TGfxDescriptor` 类直接引用本类。

### 5.2 本类引用谁（出边）

- **ObjectReference：0 条**。4 个实例都没有子对象；只有标量/字符串/TRAN。前向闭包每个实例 = `{自身}`，并集 4。
- **TransTableReference：8 条**——`Camera` ×4（→TRAN[3]）、`Scene2D` ×4（→TRAN[192]）。TRAN 是全局标识符池，不是对象引用。
- **native 基类** `TLabelTransformation`（NDF 375 类里没有；EXE 工厂 0xe61e00 → 类描述符 [0x2053e6c]；对象大小 0x10；ctor 0x4de3b0；`_ShortDatabaseName` 注册于 +0xc）。同父兄弟 `TLabelTransformationComposition`。

### 5.3 反向闭包 / 可达性

反向闭包（含自身）**18 个对象 / 7 个类**：

- 4 × `TModernWarfareLabelTransformation`
- 3 × `TDebugLabelDescriptor`（#113480/#113486/#113500）
- 3 × `TGfxDescriptorDebugLabel`（#113479/#113485/#113499）
- 1 × `TWorldConstantes`（#115029，top、0 入边）
- 5 × `TFeedbackLabelDescriptor`
- 1 × `TFeedbackTextManager`（#115033）
- 1 × `TWorldInterface`（#115030，top、0 入边）

可达性（前向闭包）：

| 根 | 闭包大小 | 与本类 4 实例的交集 |
|---|---:|---|
| `Unit_T34_85M #19914` | 295 | **∅** |
| `TWorldInterface #115030` | 18,364 | {#113607}（仅反馈那条） |
| `TWorldConstantes #115029` | 27 | {#113478, #113484, #113498} |

> 注意：`TWorldConstantes` 的 `GfxTextDebugIA` → #113495 → #113496 → #113489 composition 不经过本类；它的 27 对象闭包里还有另外的 composition 子对象。两条根（WorldInterface / WorldConstantes）是独立入口。

### 5.4 共享（改前先 clone）

| 共享面 | 影响 |
|---|---|
| **#113607** | 5 个 `TFeedbackLabelDescriptor` 共用；原地改 `PostTranslate`/缩放会改 5 条反馈浮字。单槽隔离必须 clone #113607 并把对应的 `LabelReferentiel` 重指。 |
| #113478 / #113484 / #113498 | 入度各 1，无跨父共享；但都是 top-level 全局对象，改后全局生效于各自标签。 |
| 子对象 | **无**（ObjectReference 出边 0）。共享只发生在入边和 TRAN token 层。 |
| TRAN[3] | 全库 114 次；改 token 本身会波及大量视觉对象（但当前 4 个实例共享的是同一个 token 值，并不是同一个引用对象）。 |
| TRAN[192] | 全库 7 次（本类 4 + FakePerspective + PixelConstant + `TGFxInstanceDirectRenderHandler.Scene`）。 |

---

## 6. EXE 静态证据：这个对象在运行时被怎么用

### 6.1 类、构造器、字段表

- 类名字符串 `TModernWarfareLabelTransformation` @0x19de0fc，xref `push 0xe621d3`；RTTI 名 `.?AVTModernWarfareLabelTransformation@Eugen@@` @0x1f241ac。
- **类注册** 0xe62170–0xe62213：若基类 [0x2053e6c] 为空先 `call 0xe61e00`（后者注册 `TLabelTransformation`，名字 @0x19ddda4，对象大小 0x10，ctor 0x4de3b0）；分配 0xac 类描述符对象，push 对象大小 **0x50**、类名 0x19de0fc、ctor **0xe64630**、父 [0x2053e6c] → `call 0x54f140`；结果存 [0x2053eb8]。
- **ctor 0xe64630**：分配 0x50；call 0x54ec90（基类初始化）；vtable=**0x19ddd58**；[+0xc]=0；[+0x10..+0x48] 全清 0；[+0x4c]=1.0f。
- **字段注册 0xe65e20**（由 0xe65500 包装的 `push 0xe65e20; call 0x56d3c0` 挂到类 [0x2053eb8]）逐个注册 7 个字段，与 NDF 的 6 个本类字段 + 基类 `_ShortDatabaseName` 一一对应：

| 偏移 | 字段 | helper | 类型 | 名字串 VA |
|---:|---|---|---|---:|
| 0x0c | `_ShortDatabaseName`（基类 0xe65b80 注册） | 0x572630 | TableString | 0x194fc80 |
| 0x10 | `ScalePerAltitudeConstReso` | 0x544860 | Float32 | 0x19ddfa8 |
| 0x14 | `Camera` | 0x6e7ec0 | TransTableReference | 0x193b5cc |
| 0x18 | `Scene2D` | 0x6f1950 | TransTableReference | 0x1969944 |
| 0x28 | `ConstnessFactor` | 0x544860 | Float32 | 0x19ddfc4 |
| 0x2c | `PreTranslate` | 0x544c60 | Vector | 0x19de120 |
| 0x38 | `PostTranslate` | 0x544c60 | Vector | 0x19de130 |
| **0x44** | **`RefResolution`（NDF 没有）** | **0x544be0** | **EugFloat2（判读）** | 0x19de140 |

> 偏移 0x1c / 0x20 / 0x24 / 0x4c 是**未注册的运行时缓存**，不是可编辑字段（ctor 初值 0,0,0,1.0）。`_ShortDatabaseName` @+0xc 属基类 `TLabelTransformation`（它在 NDF 里被算进本类 7 个声明属性）。

### 6.2 隐藏的 `RefResolution` 与运行时缓存

- **`RefResolution`** @+0x44（8 B，与 `TDebugLabelDescriptor.Margins` 同一个注册 helper 0x544be0，类型判为 EugFloat2），名字串 0x19de140；ctor 清 0。**NDF 的 7 字段里没有它**，它只存在于 EXE 的字段注册表中。
- apply 用 `ucomiss` + `lahf` 检查 +0x44 与 +0x48 两个 float 是否全为 0；若有非 0，取 `[0x201a09c]+0x5bab20` 的屏幕宽高，`factor = min(W/refX, H/refY)` → 写 `+0x4c` 并乘到 `+0x24` 与 `+0x1c`。当前数据是 (0,0) → **跳过屏幕分辨率补偿**。
- 其它运行时字段：`+0x1c`（缩放候选一）、`+0x20`（更新戳/缓存键）、`+0x24`（缩放候选二）、`+0x4c`（RefResolution 因子）。它们不需要/不能在 NDF 里写。

### 6.3 `apply` 0xe670b0–0xe67389（ret 4）逐步读法

1. **缓存判定**：`cmp [0x1fddd68], [esi+0x20]`；相等 → 跳到 0xe671de（跳过重算）。不等 → 写 [esi+0x20]。
2. **scale 候选准备**：读 `Camera` [esi+0x14] → `call 0x5a1000` → `fmul [0x194a07c]` → double → `call 0x1816270` → cvt；读 `Scene2D` [esi+0x18] 的 `[+0x12c] − [+0x124]` 作 span；写 `+0x24 = 2 × 值 / span`，`+0x1c = [esi+0x10] / span`。若 `RefResolution` 有非 0 → 乘 `min(W/refX, H/refY)`。
3. **朝向基**：读 Camera `+0x140/+0x150/+0x160` 三组 4 float，shufps 后写 state 前 3 行（保留平移行）；与 `TLabelTransformFaceCam`（0xe66550）读同一矩阵、做同类重排。
4. **缩放**：读 Camera 位置 `+0x188..+0x19c`、`+0x2dc`、state 平移行，做点积/`max`，得两个候选；`min` 后用 `ConstnessFactor` [esi+0x28] 做 `min + (a−min)*factor`，再把前三行乘该标量。
5. **平移**：读 `PreTranslate` [+0x2c, +0x30, +0x34]，分别乘当前 orientation 行 0/1/2 相加，再加平移行；读 `PostTranslate` [+0x38, +0x3c, +0x40]，广播后**直接**加到结果行；写 state+0x30。

### 6.4 与兄弟类的静态对照

- `TLabelTransformationComposition::apply` 0xe67080：`for each element: call [element_vtable+0x28]`，传**同一个** state 指针 → 列表顺序=执行顺序。
- `TLabelTransformFakePerspective::apply` 0xe665c0–0xe66740：与本类**同一套** Camera/Scene2D/`ScalePerAltitudeConstReso`/`ConstnessFactor` 缩放块（+0x10/+0x14/+0x18/+0x28），但只缩放矩阵，不做朝向重建或平移。
- 本类 4 个实例不在任何 composition 的 `Transformations` 中（5 个 composition / 16 条列表项 / 11 个对象 / 9 个类，全部复核）。
- vtable 0x19ddd58 共 11 项：`0xe60890, 0x5690b0, 0xe679f0(getClass→[0x2053eb8]), 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0x55d190, 0x55d5d0, 0x563b90, 0xe670b0(apply)`。

### 6.5 未证 / 不要过度解读

- 以上全为**静态只读**。行/列约定、朝向基的精确数学、`0x5a1000`/`0x1816270`/`[0x194a07c]` 的语义、`[0x1fddd68]` 是否帧号都未完全符号化。
- “pre 在局部基、post 在输出空间”是从乘法顺序直接读出的，但实际“上/下/左/右”方向、单位、是否受投影影响未实机。
- 标签的触发/显示/消失（3 个 debug、5 条 feedback）依赖各标签系统，不在本类；T-DBG-01、T-FBL-01 未跑。

---

## 7. 怎么用、怎么改

### 7.1 从哪里进去

不是 `/unit`（T-34 闭包交集 0）。按全局链点进对象页，或直接按 id：

- **调试三链**：`TWorldConstantes #115029` → `GfxTextAdjustedArtilleryShot`/`GfxTextCritic`/`GfxTextStun` → `TGfxDescriptorDebugLabel`（#113479/#113485/#113499）→ `DebugLabelDescriptor`（#113480/#113486/#113500）→ `LabelReferentiel` → 本类（#113478/#113484/#113498）。
- **反馈链**：`TWorldInterface #115030` → `FeedbackTextManager` → `TFeedbackTextManager #115033` → `FeedbackDescriptors[0..4]` → 5 个 `TFeedbackLabelDescriptor` → 它们的 `LabelReferentiel` 都是 #113607。

### 7.2 想改什么 → 去哪里改

| 目标 | 改哪里 | 注意 |
|---|---|---|
| 抬高/降低某条标签 | 该参考系的 `PostTranslate.z`（200/800/200/1000） | 反馈 5 条共享 #113607；单条先 clone。单位未知，先改 ±50%。 |
| 相对标签自身方向的小偏移 | `PreTranslate`（仅 3 个 debug 有，`(0,-50,0)`） | 给 #113607 补需 clone 后新增 Vector；删掉 debug 的 PreTranslate 会变 0。 |
| 调标签在远近处的大小 | `ScalePerAltitudeConstReso`（1.5）、`ConstnessFactor`（0.5） | 两个都是 4/4 同值，先在一个对象上单变量测试（T-MWT-04）。 |
| 改取景依据/相机 | `Camera`、`Scene2D` 的 TRAN 下标 | 不是对象引用；不要乱换 token；可能崩溃/不可见（T-MWT-07）。 |
| 改名字 | `_ShortDatabaseName` | 只是可读标识；4 个名字各 1 次（T-MWT-08）。 |
| 给某条反馈浮字单独换参考系 | clone #113607 为新对象（或新建本类对象），把目标 `TFeedbackLabelDescriptor.LabelReferentiel` 重指 | 这是隔离 5 路共享的标准做法；clone 后保留 6 字段，按需要再补 PreTranslate。 |
| 给某条反馈浮字单独换样式/时间等 | **不是本类** | 去 `TFeedbackLabelDescriptor`；本类只有位置/缩放参数。 |

### 7.3 隔离实验步骤（建议）

1. 备份 `everything.ndfbin`，记下 SHA-256 `6B829A65…DC2C8`。
2. 只选一个参考系：`#113484`（Critic，入度 1）最适合做单变量；`#113607` 用于共享测试。
3. 克隆对象（需要改共享时），重指对应的 `LabelReferentiel`；否则原地改一个标量。
4. 进游戏触发对应标签（T-DBG-01 / T-FBL-01 的触发方法未跑），固定镜头、分辨率、画质，截图对照。
5. 每次恢复后再改下一个变量；不要同时改 z 和缩放。
6. 回归：3 个调试标签互相独立；反馈 5 条应一起变（原地改 #113607）或只变 1 条（克隆+重指）。

---

## 8. 坑（容易踩的）

1. **不是单位模块**：不要挂 `Modules`、不要找 controller；T-34 不可达，`CLONE_CLASSES` 不含。编辑走全局链。
2. **严格 7 字段**：不要加 `Translation` / `Offset` / `Duration`；本类只有 `PreTranslate` 和 `PostTranslate` 两个 Vector。
3. **#113607 是 5 路共享**（入度 5）：原地改会一起改 5 条反馈浮字。三个 debug 参考系入度各 1，但仍是全局对象。
4. **Camera / Scene2D 是 TRAN 下标**，不是 ObjectReference；不要写 `@id`。`Scene2D=TRAN[192]` 的 token 名是 `Fx_Deplacement_Boat_Front`，别按名字“修正”。
5. **TViewVariantDescriptor 与本类无关**：前者只有 `RenderLayerName`、0 出边；不要把它们接起来。
6. **不要把 `TLabelTransformationComposition` 与本类混**：composition 的 `Transformations` 列表里没有本类；DebugIA 用 composition，其余 3 条 debug + 5 条 feedback 用本类。
7. **#113607 的缺 PreTranslate = 0**，不是继承 debug 的 -50；也不要在当前对象上原地补，先 clone 做隔离（T-MWT-05）。
8. **EXE 有隐藏 `RefResolution` @+0x44**（NDF 不暴露；当前 (0,0) 跳过分辨率补偿）；另有 4 个运行时缓存（+0x1c/+0x20/+0x24/+0x4c）。不要往 schema 里硬加它们。
9. **单位/方向未知**：200/800/1000 不是已证实的像素或米；`PreTranslate.y=-50` 的实际屏幕方向也没测。先小步改、固定镜头。
10. **`ConstnessFactor` 是混合权重**，`ScalePerAltitudeConstReso` 是乘性常量；不要当百分比或角度。一次只改一个。
11. **`UNIT_SCHEMA.md` L444 的列表漏了 `PreTranslate`**（汇总 4/7、只列 6 名）；以 `schema_reference.json` L21727 的 7 props 和 everything 数据为准。旧 `03-visual.md` / `00-overview.md` 对本类 0 命中。
12. **两个全局根不要混淆**：TWorldInterface 只通向 #113607；TWorldConstantes 只通向 #113478/#113484/#113498。改一条不等另一条。
13. **静态≠实测**：本档所有视觉/单位结论来自命名与只读反汇编；所有 tests 都是 `not_run`。不要把“静态读法”写成已实机。

---

## 9. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | 想验证 | 做法（摘要） | 判读 |
|---|---|---|---|
| **T-MWT-01** | `PostTranslate.z` 控制竖直位置 | 改 #113484.z 800→1600，触发 Critic 与原始对照；恢复后 #113478.z 200→400 看 AdjustedArtilleryShot | 明显竖直位移 → 输出空间 z；不变 → 标签未启用/另有覆盖 |
| **T-MWT-02** | Pre vs Post 空间 | clone #113478，A：Pre.y −50→−300；B：Post.z 200→600；在正对与斜角/不同距离截图 | Pre 位移随视角/缩放变化、Post 稳定 → 局部/输出之分成立 |
| **T-MWT-03** | #113607 5 路共享与 clone 隔离 | clone #113607→g_fb，g_fb.PostTranslate.z→2000，只重指 #113608；另一次原地改 #113607.PostTranslate.z→2000 | 克隆仅 1 条变、原地 5 条都变 → 隔离/共享成立；否则查缓存/槽位映射 |
| **T-MWT-04** | 缩放字段 | clone #113484，ScalePerAltitudeConstReso 1.5→3.0，远/近截图对比；恢复后 ConstnessFactor 0.5→0.0/1.0 | 大小随常量成比例 → 乘性；0 vs 1 曲线不同 → 混合权重；无变化 → 另有限制 |
| **T-MWT-05** | 给 #113607 补 PreTranslate | clone #113607→g_fb，加 PreTranslate=(0,-50,0)，重指 #113608，对照原始 | 位移与 debug 的 Pre 类似 → 缺字段=0 且生效；无变化 → 可能只对 debug 生效或幅度太小 |
| **T-MWT-06** | 删 PreTranslate 看默认 | clone #113484，删除 PreTranslate，重指 #113486，对照原始 (0,-50,0) | 标签按 -50 的位移量跳 → 缺省 0 成立；报错/不变 → 另有加载规则 |
| **T-MWT-07** | TRAN token 语义 | clone #113484；A：Scene2D 192→3；B：Camera 3→192；分别重指并带日志启动 | 都正常但外观变 → 可能可换；崩溃/消失 → 类型/布局不可互换 |
| **T-MWT-08** | 名字是否只是标识 | #113484._ShortDatabaseName 改 `ZZ_Test_CriticReferentiel`，触发 Critic | 无变化 → 纯标识；报找不到 → 有按名查找，需改回 |

---

## 10. 未知项（open questions）

1. **单位与符号**：PreTranslate/PostTranslate 的坐标系单位（世界单位/米/厘米/格？）、z 的正方向是否屏幕向上、负 y 是下还是上；全部未实机。
2. **数值调校原因**：为什么 Critic 的 z=800，另两个 debug=200，而反馈=1000 且无 PreTranslate。是注视高度/距离差，还是历史遗留？缺 PreTranslate 是有意还是遗漏？
3. **Scene2D 的真实语义**：apply 把它当指针读 `+0x124` / `+0x12c`；这两个 float 是 2D 场景的什么范围？为什么 token 名是 `Fx_Deplacement_Boat_Front`，并与 FakePerspective、PixelConstant、`TGFxInstanceDirectRenderHandler.Scene` 共用？
4. **`RefResolution` 的来历**：只注册在 EXE（+0x44 EugFloat2），NDF 7 字段没有。哪里能设置？是编辑器/另一 NDF/历史字段？默认 (0,0) 跳过。是不是本应为某个分辨率基准？
5. **精确公式**：`0x5a1000`（相机方法）返回什么？`0x1816270` 是什么函数？常量 `[0x194a07c]`、全局 `[0x1fddd68]`（是否帧号）？两个 scale 候选分别对应“屏幕恒定”还是“高度恒定”？`ConstnessFactor` 混合方向的准确含义？未符号化/未实测。
6. **触发与文案**：3 个 debug 标签的实际事件、5 条反馈槽位的文案/事件（T-DBG-01 / T-FBL-01 未跑）——本类只给几何，不管触发。
7. **弱类型边界**：`LabelReferentiel` 是 ObjectReference、native 同父。其它标签描述符（城市/山/RuseChrono/增援）能否合法指向本类？把本类塞进 composition.Transformations 能否运行？数据无样本、未测。
8. **top=True 的含义**：4 个对象全 top；是所有场景都加载/常驻，还是仅供编辑器枚举？未证。
9. **字段增删回写**：给 #113607 加 PreTranslate 或从 debug 参考系删 PreTranslate，NDF 读写/校验是否接受？本档只做静态构造器推断，未走重打包回路（T-MWT-05/06）。
10. **缓存刷新**：`+0x20` 与全局 `[0x1fddd68]` 的比较是“每帧”还是其它更新频率？改值后何时生效？未实测。

---

## 11. 证据与来源

### 11.1 数据（只读复算）

- `data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）：375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top。
- 本类 class_id 240（0-based）；4 实例 #113478/#113484/#113498/#113607，均 top=True；4/4 有 `_ShortDatabaseName`、4/4 无 `ClassNameForDebug`。
- 声明 7 props（1423–1429）；27/28 填充。值分布见 §4；与 `schema_reference.json` L21727 的 `objects=4`、7 props 一致。
- 入边 8 条（2 类 / 8 源）；出边 ObjectReference 0、TRAN 8；祖先闭包 18 对象 / 7 类；T-34 闭包 295 交集 0；TWorldInterface 闭包 18,364 ∩ {#113607}；TWorldConstantes 闭包 27 ∩ {#113478,#113484,#113498}。
- TRAN[3] 全库 114 次；TRAN[192] 全库 7 次（本类 4 + FakePerspective + PixelConstant + TGFxInstanceDirectRenderHandler.Scene）。

### 11.2 EXE 静态（`data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，imagebase 0x400000；pefile + capstone 只读）

- 类名 @0x19de0fc，xref push 0xe621d3；类注册 0xe62170；基类 [0x2053e6c]（TLabelTransformation，工厂 0xe61e00）；对象大小 0x50；ctor 0xe64630；类描述符 [0x2053eb8]；vtable 0x19ddd58（apply 0xe670b0 = vtable+0x28）。
- 字段注册 0xe65e20（7 个本类字段 + 基类 `_ShortDatabaseName` @+0xc 由 0xe65b80 注册）；隐藏 `RefResolution` @+0x44（0x544be0）；未注册缓存 +0x1c/+0x20/+0x24/+0x4c。
- apply 0xe670b0–0xe67389 的逐段读取（缓存、Camera/Scene2D/scale、RefResolution、相机矩阵、FOV/距离候选、ConstnessFactor 混合、Pre/Post 平移）见 §6.3 与 JSON `exe_evidence`。
- 对照：Composition apply 0xe67080（顺序调用元素 vtable+0x28）、FakePerspective 0xe665c0（同缩放块，只缩放）、FaceCam 0xe66550（读 camera+0x140..0x160）。

### 11.3 文档 / 社区

- `docs/modules/DEEP_PLAN.md` §2。
- `data/reports/schema_reference.json` L21727（objects=4、7 props；`_ShortDatabaseName` samples 29401/29404/29410）。
- `docs/UNIT_SCHEMA.md` L444（4 / 7；**属性名列表漏 PreTranslate**）。
- 既有深档：`docs/modules/deep/TFeedbackLabelDescriptor.*`（batch24）、`TDebugLabelDescriptor.*`（batch25）、`TLabelTransformationComposition.*`（batch25）、`TViewVariantDescriptor.*`（batch24）。
- 社区：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（唯一提及：3D 浮动标签一行，点名本类 4 个）；`archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md` L1–41（通读；LabelTransform/PostTranslate/PreTranslate/ScalePerAltitudeConstReso 0 命中）；`web_search` 三个查询无相关结果（2026-12-22）。
- 旧浅层：`docs/modules/03-visual.md`、`docs/modules/00-overview.md` 对本类 0 命中。

### 11.4 状态说明

- 本档案 `status = needs_test`；全部 8 个测试是实验规格、`not_run`。
- 机器复算脚本在 `%TEMP%\mw_extract.py`、`mw_graph.py`、`mw_graph2.py`、`mw_validate.py`、`mw_dis*.py` 等（本机临时目录，不属于交付物）；只写了本档案与同名 JSON。
- **未启动游戏、未修改 NDF**。goal 处于 paused；本子 Agent 未调用 update_goal。

---

## 12. 与同批相关深档的交叉核对

- **TFeedbackLabelDescriptor（batch24）**：5/5 `LabelReferentiel` → #113607（FeedbackLabelReferentiel）；记录其无 `PreTranslate`、Post=(0,0,1000)。本档独立复核一致；另补本类字段/apply 的细节。
- **TDebugLabelDescriptor（batch25）**：3 个用本类（#113478/#113484/#113498，Post z=200/800/200，Pre=(0,-50,0)）；第 4 个 #113496（DebugIA）→ composition #113489。一致。
- **TLabelTransformationComposition（batch25）**：5 个实例 / 16 条 Transformations / 11 个对象 / 9 个类；本类不在任何列表。其 `sibling_modern_warfare` 已列出 4 个本类实例的全值；本档再补字段注册/隐藏字段/apply 逐段证据。
- **TViewVariantDescriptor（batch24）**：28 实例、仅 `RenderLayerName`、0 个 ObjectReference 出边、26 条入边；与本类无关系。
- **TTextStyle / TParagraphStyle 档**：记 5 条反馈共用 `TextTypeface=TRAN[204]`、`UI3DLayer=TRAN[61]`、`LabelReferentiel→#113607`；本类不含文字样式字段，与此不冲突。

---

### 附：一句话改法

- 只改一条反馈的高度：`clone #113607 → g_fb.PostTranslate.z=2000 → #113608.LabelReferentiel=g_fb`。
- 只改 Critic 高度：`#113484.PostTranslate.z 800→1600`（唯一消费者 #113486），固定镜头截图。
- 只动“标签自身基”的偏移：`PreTranslate`；改输出空间：`PostTranslate`。其余字段先别一起动。
- 不是单位、不是样式、不是 TViewVariant、不是 composition 的子对象；要调文字/时间/触发，去找对应的 label descriptor，不要往本类加字段。
