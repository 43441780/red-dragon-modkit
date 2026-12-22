# TLabelTransformPostTranslateForArea · 标签变换·区域后平移（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构、计数、全部字段值、入出边、EXE 静态、跨文件 IMPR 全部只读复核）｜ `TAreaManager` 的运行时消费/视觉结果 **未测**
> 作者 `deep-posttranslatearea` ｜ 更新 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 声明属性）
> 另用 `data/orig/_ndfL_131544.orig`（EDAT 层，2,664 个 ndfbin，含 271 个 `scenario/mapia.ndfbin`）逐文件只读复核。
> EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，Build 131544，imagebase `0x400000`）只读 pefile+capstone。
> **未启动游戏、未改 NDF。** `tests` 只是实验规格（全部 `not_run`）；口径按 **`docs/modules/DEEP_ERRATA.md` E-001**（`0x09+0xAAAAAAAA` = IMPR import，不是 TRAN 下标）。

---

## 0. 一句话

**`TLabelTransformPostTranslateForArea` 是 3D 浮动/区域标签变换管线里的具名“区域后平移”叶子节点：NDF 只声明一个 `_ShortDatabaseName='LabelTranslateForArea'`，没有任何 Translation/相机/几何字段；native 派生自 `TLabelTransformPostTranslate`、apply 与它共用 `0xe66950`、工厂把继承来的 Translation 清零，所以当前数据下它只做零向量平移（no-op）。** 唯一实例 **#18613** 被两个 `Transformations` 列表共用（CommandPoint / 陆海空增援文本），同时被 **271 个 `scenario/mapia.ndfbin` 的 1,084 个 `TAreaManager`** 通过 IMPR `$/GFX/Everything/LabelTranslateForArea` 指向——“ForArea”这一点有真实链接，但**没有可调的位移量**。

---

## 1. 它做什么 / 不是什么

### 1.1 在标签管线里的位置

`TLabelTransformationComposition` 是标签的“变换管线”容器；`Transformations` 是有序的弱类型 `ObjectReference` 列表，运行时装 `refptr<TLabelTransformation>` 子类，`composition.apply`（`0xe67080`）按列表顺序对同一个 4×4 矩阵状态逐项 `call [element_vtable+0x28]`。

本类是列表里的一种**叶子变换**（不是描述符、不是单位模块）：

```text
CommandPoint（3 个 manager 各一条）
  TGamePhaseManagerDescriptor #18571
   ├ TWargameGamePhaseDescriptor #18572 ──ZoneManagerDescriptor→ #18574 TCommandementZoneManagerDescriptor
   └ TDeploiementGamePhaseDescriptor #18573 ──ZoneManagerDescriptor→ #18575 TDeploiementZoneManagerDescriptor
  TWorldInterface #115030 ──ScriptZoneManagerDescriptor→ #115036 TScriptZoneManagerDescriptor
        │
        ├ CommandPointFeedbackDescriptor → #18582 / #18591 / #115041 (TGfxDescriptorRuseChrono)
        │        → #18595 TRuseChronoLabelDescriptor .LabelReferentiel → #18604 TLabelTransformationComposition
        │              Transformations = [#18612 TLabelTransformVerticalQuantizedOrientation,
        │                                 #18613 TLabelTransformPostTranslateForArea ← 本类 (index 1, 最后一项)]
        │
        └ ReinforcementText{Land,Sea,Air}FeedbackDescriptor → 9 个 TGfxDescriptorRuseChrono
                 → #18601 / #18602 / #18603 (TRuseChronoLabelDescriptor)
                 → #18609 TLabelTransformationComposition
                       Transformations = [#18613 TLabelTransformPostTranslateForArea]  ← 只有一项
```

### 1.2 关键结论：不是可配 offset，而是“具名但零位移”的节点

- NDF `class_id 75` 的 **PROP 全表只有 1 条**：`421 _ShortDatabaseName`（TableString）。**没有 `Translation`**，也没有 Camera / Scene2D / ConstnessFactor / ClassNameForDebug。
- native 父类 `TLabelTransformPostTranslate` 有 `Translation`（Vector，偏移 `+0x10..+0x18`，NDF class 245 prop 1450）；本类工厂 `0xe63d90` 在构造时把 `+0x10/+0x14/+0x18` 清为 0，`0xc` 也清零。vtable apply 仍是 `0xe66950`（与 PostTranslate 同一函数），它读 `this+0x10..+0x18` 并把 `[x,y,z,z]` 加到 `state+0x30`——**值恒为 0，所以只是恒等平移**。
- 没有找到按类身份做特殊分支的代码：对类描述符 `0x2053e9c` 的全 EXE 引用只在类注册、工厂、类描述符 getter、复制/克隆助手；`LabelTranslateForArea` 这个字面串在 EXE 中 0 次。
- 因此**不要把它当可填 Translation 的节点**。要真实位移请改用/克隆 `TLabelTransformPostTranslate`（同族、有 Translation 的兄弟/父类），见 §8。

### 1.3 “ForArea”的真正落点：`TAreaManager`（本轮新发现）

这一轮把 `data/orig/_ndfL_131544.orig` 的 2,664 个 ndfbin 全部解析后，发现 `TAreaManager` 并不只是 C++ 类型：**271 个 `scenario/mapia.ndfbin` 里都有 NDF 类 `TAreaManager`，每张图 4 个实例**。

- 样例 `pc\ndf\patchable\scenario\_2x2_port_wonsan\scenario\mapia.ndfbin`：28 类 / 46 对象；`TAreaManager`（class 路径 idx 5）实例 **#6–#9**；`TScenarioLoader #5.AreaManagers=[6,7,8,9]`；`TStrategicMapMoveOrderManager #28.Activables1[0..1]` 也指向 #6/#7。
- 这 4 个实例的字段 **`LabelTransformPostTranslateForArea` 值全部是 raw 11**；原始字节是 `09 00 00 00 AA AA AA AA 0B 00 00 00` → **IMPR slot 11**，每个文件的 IMPR[11] 都解析为
  **`$/GFX/Everything/LabelTranslateForArea`**。
- everything.ndfbin 的 EXPR 树里该路径**唯一指向 #18613**。于是：
  **271 个 mapia × 4 个 TAreaManager = 1,084 条跨文件 import 全部指向本对象 #18613。**
- EXE 侧完全对得上：`TAreaManager` 的字段注册函数 `0xddc5d0` 在偏移 **`+0x64`** 注册 `LabelTransformPostTranslateForArea`，类型 helper `0xdd2c20` 的 RTTI 是
  `TPropertyFastAndDumbReadWriteField<refptr<TLabelTransformPostTranslateForArea>>`；构造函数 `0xdd3ab0` 在 `0xdd3b85` 清零 `+0x64`，析构函数 `0xdd4280` 在 `0xdd4510` 读 `+0x64` 并释放引用计数。

**结论**：本对象有两类真实用户——(1) label composition 列表里的多态变换项；(2) 每张地图的区域管理器 `TAreaManager` 的具名 transform 指针。后一条把 “ForArea” 的名字落到了实处。但 NDF 仍没有给它任何 Translation，所以**链接是实锤，位移仍是 0**；`TAreaManager` 具体在哪一步调用它、是否真的对它 apply，尚未定位（§11）。

---

## 2. 数据快照

| 项 | 值 |
|---|---|
| 类名 / class_id / 声明属性 | `TLabelTransformPostTranslateForArea` / **75** / **1 个**：prop 421 `_ShortDatabaseName`（TableString） |
| 实例 | **1 个**：`#18613` |
| top / TOPO | **top=True**，TOPO 0 基 **index 11059**（30,258 个 top 之一；邻域是 TRuseChronoLabelDescriptor #18603 → TLabelRenderLayersManager #113599 / TLabelManager #113595 → #18613 → TModernWarfareLabelTransformation #113607 → 5 个 TFeedbackLabelDescriptor） |
| offset / 记录长 | `1260528` / **20 B**：`4b000000 a5010000 07000000 24170000 abababab` |
| 属性填充 | **1/1 = 100%**；`_ShortDatabaseName` 是 STRG 下标 5924 → `'LabelTranslateForArea'` |
| 命名 / EXPR | 全 11 个 `TLabelTransform*` 叶子里**唯一**有 `_ShortDatabaseName`、唯一有 EXPR 路径：`$/GFX/Everything/LabelTranslateForArea`（全库 15,874 条路径中唯一指向 #18613）；其余 10 个叶子 top=False、无短名、无 EXPR |
| 出边 | **0** ObjectReference；没有 List/Map 子对象、没有 TRAN/IMPR 字段 |
| 入边 | everything 内：**2 条**（#18604.Transformations[1]、#18609.Transformations[0]）；跨文件：**1,084 条** IMPR（271 mapia × 4 TAreaManager）；**全层合计 1,086 条** |
| 共享 | 2 个 label composition（覆盖 4 个 label descriptor、12 个 wrapper、3 个 manager）+ 271 张地图的区域管理器 |
| 祖先闭包（everything 反向 BFS） | **26 对象 / 11 类**（含本类） |
| T-34 | **不可达**：T-34 #19914 前向闭包 295 对象 ∩ 本类 = 0 |
| 全层副本 | 11 个 `_ndfL_*.orig` 层各恰 1 实例，class_id 75、仅 `_ShortDatabaseName='LabelTranslateForArea'`、top=True；id 随层变（16534/17473/17674/18613） |
| 旧 schema | `schema_reference.json`：objects=1，1 prop，used=1/total=1，samples `["5924"]`（样本是 STRG index）；`docs/UNIT_SCHEMA.md L521` 一行相同 |

> 注：`data/schema/.../class_schema_all.json` 的 `TLabelTransformPostTranslateForArea` 也是 objects=1 / property_count=1 / `_ShortDatabaseName`。不存在隐藏的 0 填充属性（直接扫原始 PROP 表：`class_id==75` 的只有 prop 421）。

---

## 3. 唯一声明属性：`_ShortDatabaseName`

| 项 | 内容 |
|---|---|
| prop_id / 类型 | **421** / `TableString`（0x07，4 字节 **STRG 下标**，不是 TRAN，不是 import） |
| 原值 | STRG[5924] = **`LabelTranslateForArea`** |
| EXE 字段 | native 基类 `TLabelTransformation` 在 `+0xc` 注册 `_ShortDatabaseName`（字段注册代码 `0xe65ba7` 起，class desc `[0x2053e6c]`）；本类工厂把 `+0xc` 清零。NDF class 75 只序列化这一项。 |
| 语义 | 内部短名 / 数据库名。它与 everything 的 EXPR 路径末段、以及 271 个 mapia 的 IMPR 路径末段文字相同，但它们是**不同表**里的同文本串：`_ShortDatabaseName` 用 **STRG[5924]**；EXPR 用 **TRAN[9888]**；mapia 的 IMPR 路径用各自 TRAN[20]。 |
| 典型值 | 唯一值就是 `'LabelTranslateForArea'`；11 个历史 build 完全相同 |
| 改法 / 坑 | 这是本类唯一字段，不能用来调位移。不要把 `schema_reference` 的 `"5924"` 当成对象 id；不要以为改名会自动改 EXPR/IMPR 路径（EXPR 路径用的是 TRAN 名，不改 STRG）。EXE 里没有 `LabelTranslateForArea` 字面量，没有运行时开关的证据。需要偏移请改换 `TLabelTransformPostTranslate`（§8）。 |

> `_ShortDatabaseName` 的自动 meaning 是“内部短名（Descriptor_ 前缀）”——那是全局默认模板，**对本类不准确**：实际值没有 `Descriptor_` 前缀。

---

## 4. native 继承与 EXE 静态证据

### 4.1 类 / 构造 / apply

| 项 | 地址或值 |
|---|---|
| 类注册函数 | `0xe61670`–`0xe61713` |
| 父描述符 | `[0x2053e98]` = `TLabelTransformPostTranslate`（native 父类） |
| name / factory / size / 全局描述符 | `0x19de000` → `TLabelTransformPostTranslateForArea` / factory **`0xe63d90`** / **`0x1c`** / `[0x2053e9c]` |
| vtable | **`0x19ddc08`**；apply 槽（vtable+0x28）= **`0xe66950`** |
| 工厂清零 | `[esi+0xc]=0`、`[esi+0x10]=0`、`[esi+0x14]=0`、`[esi+0x18]=0`，再置 vptr |
| 继承链 | native `TLabelTransformation`（NDF 无）→ `TLabelTransformPostTranslate`（NDF 245）→ `TLabelTransformPostTranslateForArea`（NDF 75） |

`apply 0xe66950` 与 PostTranslate 完全相同：读 `this+0x10` 的 x/y、`this+0x18` 的 z，`shufps 0x44` 得到 `[x,y,z,z]`，`addps [state+0x30]` 再加回——直接改矩阵平移行，不乘当前旋转/缩放基，不读相机。本对象三 float 全为 0，故实际是恒等。

### 4.2 与 PostTranslate 的 vtable 差异：没有行为差异

| vtable 槽 | PostTranslate `0x19ddbd8` | ForArea `0x19ddc08` |
|---|---|---|
| 0 / 12（析构） | `0xe5fe40` / `0xe5fed0` | `0xe5fed0` / `0xe60080` |
| 2 / 14（class descriptor getter） | `0xe67920` / `0xdd2850` | `0xdd2850` / `0xe67950` |
| 11（RTTI COL） | `0x1be98d4` | `0x1be993c` |
| **10（apply，+0x28）** | **`0xe66950`** | **`0xe66950`（同一函数）** |

其余槽全部相同。对 `[0x2053e9c]` 的全 EXE 引用只有：类注册（`0xe616a2/0xe616eb/0xe61701`）、工厂（`0xe63db6`）、类描述符 getter（`0xdd2850`）、两个复制/克隆助手（`0xe5eff7`、`0xe5ff0d`）——**没有业务分支**。RTTI 名 `.?AVTLabelTransformPostTranslateForArea@Eugen@@` 见 `archive/shelved/reverse_engineering/re_rtti.txt` L10250–10251。

### 4.3 TAreaManager 的字段（与 §1.3 对应）

| 项 | 值 |
|---|---|
| native 类注册 / 名字 / 工厂 / size | `0xdd5ea0` / `0x19d11e8 "TAreaManager"` / `0xddb1f0` / `0x138` |
| 字段注册函数 | `0xddc5d0`（`push 0x64; push 0; push 0x19d1404 "LabelTransformPostTranslateForArea"; call 0xdd2c20`） |
| 字段偏移 | **`+0x64`** |
| 字段类型 | helper vtable `0x19d16c8`，RTTI `TPropertyFastAndDumbReadWriteField<refptr<TLabelTransformPostTranslateForArea>>` → `refptr<TLabelTransformPostTranslateForArea>` |
| ctor / dtor | ctor `0xdd3ab0` 在 `0xdd3b85` 清零 `+0x64`；dtor `0xdd4280` 在 `0xdd4510` 读 `+0x64` 并做引用计数释放 |
| NDF 侧 | 271 个 mapia 的 `TAreaManager` 有 21 个字段（样例有 `WorldFloor, World, Camera, StreamedMeshKdTreeFileName, Proxy, ViewVariantDescriptorBorder/Internal, SceneForVirtualDrawerRegistration, AlphaBorder, AlphaFill, BorderMeshMaterial, BorderRatioIn, BorderRatioOut, TimeAnimation, ThickBorderRatio, CoeffientColorMultiplier, ActivableState, ZonePadScalarAccept, TimeAnimationFade, LabelTransformPostTranslateForArea, MaxZForCameraHeight`）；本字段在 1,084 个实例里全是 **IMPR slot 11 → `$/GFX/Everything/LabelTranslateForArea`** |
| 消费证据的边界 | TAreaManager 的三个 vtable（`0x19d1148/0x19d1174/0x19d1184`）方法里**没有**发现读 `+0x64` 并调用 apply 的代码；只看到 ctor 清零、dtor 释放、字段注册。可能是反射/外部访问，也可能该指针当前未用。这是 §11 的首要未知项。 |

### 4.4 必须按 E-001 更正的老读法

父类/兄弟类的 `Camera`、`Scene2D` 在旧深档里写成 `TRAN[3] DefaultWorld`、`TRAN[192] Fx_Deplacement_Boat_Front`。本轮查原始字节：它们全部是 `09 00 00 00 AA AA AA AA` 的 **IMPR import**。131544 everything 的正确路径：

| 字段 | 旧（误）读 | IMPR 正确路径 |
|---|---|---|
| `Camera`（#18612/#113491/#113592 等） | `TRAN[3] DefaultWorld` | **`IMPR[3]` → `$/M3D/Scene/CameraPrincipale`** |
| `Scene2D`（#113491/#113592） | `TRAN[192] Fx_Deplacement_Boat_Front` | **`IMPR[192]` → `$/M3D/Scene/Scene_2D_Interface`** |

**本类自身没有 import 字段**；这一条只用于校正它上下文里会被引用的兄弟节点旧名，避免把旧名字当语义依据。同理，旧的 `TLabelTransformPostTranslate` / `TLabelTransformationComposition` 深档中 `TRAN[...]` 的 Camera/Scene2D 需统一按 E-001 改读（不在本档允许改动的文件里）。

---

## 5. 归属与使用链

### 5.1 包含本类的两个 composition

| composition | `_ShortDatabaseName` | `Transformations`（顺序） | 长度 | 直接入边 |
|---|---|---|---:|---|
| **#18604** | `RuseChronoLabelReferentiel` | `[0] #18612 VerticalQuantizedOrientation` → **`[1] #18613 ForArea`** | 2 | #18595（CommandPoint） |
| **#18609** | `ReinforcementTextReferentiel` | **`[0] #18613 ForArea`** | 1 | #18601、#18602、#18603 |
| #113489 | DebugLabelReferentiel | #113490 VerticalFollowView → #113491 FakePerspective → #113492 PostTranslate → #113493 PreTranslate → #113494 ScaleAsInterface | 5 | #113496 TDebugLabelDescriptor |
| #113590 | CityLabelReferentiel | #113591 FaceCam → #113592 PixelConstant → #113593 PostTranslate → #113494 ScaleAsInterface | 4 | #113594、#113600 TCityLabelDescriptor |
| #113602 | MountainLabelReferentiel | #113591 FaceCam → #113592 PixelConstant → #113603 PostTranslate → #113494 ScaleAsInterface | 4 | #113604 TMountainLabelDescriptor |

- 5 个 composition 共 16 条列表项 / 11 个对象 / 9 类；本类占 2 条（#18604[1]、#18609[0]）。
- 本类在两条链里都是**最后一项**（#18609 还是唯一一项）；后面没有 ScaleAsInterface / PreTranslate，所以即便 Translation 非零也不会被后续节点改写（静态读法）。这与 `TLabelTransformPostTranslate` 的 3 个实例（都在 index 2、后面还有 ScaleAsInterface）不同。
- **其余 10 个 `TLabelTransform*` 叶子**都 top=False、无 `_ShortDatabaseName`、无 EXPR；本类是唯一的“具名根”。

### 5.2 标签描述符 / wrapper / manager（everything 侧全部入边来源）

| 标签 descriptor | 所属槽 | 上游 wrapper（各 manager） | 引用 composition |
|---|---|---|---|
| **#18595** (CommandPoint) | CommandPointFeedbackDescriptor | #18582 (Commandement) / #18591 (Deploiement) / #115041 (Script) | #18604 |
| **#18601** (Land) | ReinforcementTextLandFeedbackDescriptor | #18588 / #18592 / #115042 | #18609 |
| **#18602** (Sea) | ReinforcementTextSeaFeedbackDescriptor | #18589 / #18593 / #115043 | #18609 |
| **#18603** (Air) | ReinforcementTextAirFeedbackDescriptor | #18590 / #18594 / #115044 | #18609 |

- 3 个 manager：`TCommandementZoneManagerDescriptor #18574`（由 #18572 TWargameGamePhaseDescriptor.ZoneManagerDescriptor 指）、`TDeploiementZoneManagerDescriptor #18575`（由 #18573 TDeploiementGamePhaseDescriptor.ZoneManagerDescriptor 指）、`TScriptZoneManagerDescriptor #115036`（由 `TWorldInterface #115030.ScriptZoneManagerDescriptor` 指）。
- 4 个 `TRuseChronoLabelDescriptor` 各被 3 个 `TGfxDescriptorRuseChrono` 指向（共 12 个 wrapper，wrapper 各 1 字段 `RuseChronoLabelDescriptor`）。
- `TGamePhaseManagerDescriptor #18571` 是顶层入口（`GamePhaseDescriptorList=[#18572 TwargameGamePhaseDescriptor, #18573 TDeploiementGamePhaseDescriptor]`）。

### 5.3 场景侧（新）：271 张地图的 TAreaManager

```text
scenario/mapia.ndfbin（271 文件，每图 28 类/46 对象量级）
  EXPR: $/MapIA/MapInstance/ScenarioLoader → #5 TScenarioLoader
  #5.AreaManagers = [ #6, #7, #8, #9 ]  （4 个 TAreaManager）
        │
        ├ #6.TAreaManager
        │    LabelTransformPostTranslateForArea = raw 11
        │        → 0x09 + 0xAAAAAAAA，IMPR slot 11
        │        → $/GFX/Everything/LabelTranslateForArea
        │        → everything.EXPR → #18613
        ├ #7 … 同
        ├ #8 … 同
        └ #9 … 同
  #28 TStrategicMapMoveOrderManager.Activables1[0..1] 也引用 #6/#7（样例）
```

- 全层扫描：271 个 mapia 都含 `TAreaManager` 类；每文件 4 个实例（共 1,084）；1,084/1,084 的本字段都是 **slot 11** 且 IMPR[11] 全为 `$/GFX/Everything/LabelTranslateForArea`。
- 这是 0x09+0xAAAAAAAA import，**不是** TRAN 下标。旧 `n.trans[11]` 读法在 mapia 会显示 `ScriptZoneManagerProxy`；看例子对照：

| mapia IMPR slot | 路径 | 所属字段（样例） |
|---:|---|---|
| 0 | `$/MapConstante/MapInstance/WorldFloor` | TAreaManager.WorldFloor |
| 3 | `$/M3D/Scene/DefaultWorld` | TAreaManager.World |
| 4 | `$/M3D/Scene/CameraPrincipale` | TAreaManager.Camera |
| 5 | `$/M3D/Scene/ScriptZoneManagerProxy` | TAreaManager.Proxy |
| 7 | `$/M3D/Shader/AreaBorderOpacity` | TAreaManager.AlphaBorder |
| 8 | `$/M3D/Shader/AreaFillOpacity` | TAreaManager.AlphaFill |
| 9 | `$/M3D/Shader/Material_AreaBorder` | TAreaManager.BorderMeshMaterial |
| 10 | `$/M3D/Shader/AreaFillColorMultiplier` | TAreaManager.CoeffientColorMultiplier |
| **11** | **`$/GFX/Everything/LabelTranslateForArea`** | **TAreaManager.LabelTransformPostTranslateForArea** |

- 这解释了为什么本类**有 EXPR 路径、top=True**：它是跨文件 import 的命名目标，不是普通匿名子对象。其余 10 个 TLabelTransform 叶子既没名字也没 EXPR，只在 everything 内部被 composition 引用。
- **同名 token 干扰**：everything 的 TRAN[9888]=`LabelTranslateForArea` 没被任何字段使用；mapia 的 TRAN[20]=`LabelTranslateForArea` 被 `TStrategicMapMoveOrderManager.MeshMaterial` 使用（271 文件各 1）。这属于 TRAN 名称池复用，不是指向 #18613 的引用。

---

## 6. 引用与共享（全量）

| 类别 | 数量 | 具体 |
|---|---:|---|
| ObjectReference 出边 | **0** | 唯一字段 TableString；全库 126,019 对象 / 385,812 条 ObjectReference 递归扫描 |
| everything 内入边 | **2** | `#18604.Transformations[1]`、`#18609.Transformations[0]` |
| 跨文件 IMPR 入边 | **1,084** | 271 mapia × 4 TAreaManager 的 `LabelTransformPostTranslateForArea`（slot 11） |
| 合计入引用 | **1,086** | 2 + 1,084 |
| 反向闭包（everything ObjectReference） | 26 对象 / 11 类 | 4 TRuseChronoLabelDescriptor、2 composition、12 TGfxDescriptorRuseChrono、3 zone manager、2 game phase + TGamePhaseManagerDescriptor、TWorldInterface、本类 |
| 前向闭包 | 1 | `{18613}` |
| T-34 #19914 闭包 | 295 | 与本类交集 **0**；没有 TUnite*/Modules/Depiction 链 |
| 全层 131544 类实例 | 1 | 只有 `everything.ndfbin` 有本类；其余 2,663 个 ndfbin 无本类 |

- **共享范围很大**：同一个 #18613 既被 CommandPoint 标签（三 manager 共享 #18595）引用，也被 Land/Sea/Air 增援（三 manager 共享 #18609）引用，还是 271 张地图所有 TAreaManager 的导入目标。任何原地修改都会波及全游戏；要单槽实验必须 clone composition + label + wrapper（或更重的场景侧副本）。不能把它当“只影响一条标签”的对象。
- 对象图内 leaf 入度=2 不代表它共享小：反向闭包 26 对象只覆盖 everything 的 label 链；场景侧 1,084 个引用不在 ObjectReference 图中。

---

## 7. 它不是什么（邻居与区分）

| 对象 / 类 | 关系 |
|---|---|
| `TLabelTransformPostTranslate`（#113492/#113593/#113603） | native **父类**、同 apply `0xe66950`；但它们有 `Translation`（z=1000/18000/100）、top=False、无短名/EXPR；3 个实例在 Debug/City/Mountain 链的 index 2（后面有 ScaleAsInterface）。**不是本类**，不要计入本类 1 实例。 |
| `TLabelTransformVerticalQuantizedOrientation #18612` | 同处 #18604[0]，top=False，5 字段（Camera 为 import）。#18609 没有它。 |
| `TModernWarfareLabelTransformation` #113478/#113484/#113498/#113607 | 另一族 class 240，自己的 `PostTranslate` 字段；不经过本类的 composition。 |
| `TLabelTransformPreTranslate #113493` | 同族前平移，Translation=(0,-50,0)，apply 0xe66ad0，只在 Debug 链。 |
| `TAreaEffect` / `TAreaColor` / `TAreaManagerProxy` / `TAreaManagerClient` | 名字同族；`TAreaEffect.MeshMaterial` 是另一个类（TRAN 名池）；`TAreaColor` 5 个色板对象无引用；`TAreaManagerProxy` 是 C++/gfx 侧类型（无 NDF 实例）。**TAreaManager 本类新发现**：见 §1.3，不要把它与这些混为一谈。 |
| `LabelTranslateForArea` 的 TRAN token | 同名池在不同地方出现（everything TRAN 9888 未用；mapia TRAN 20 被 MeshMaterial 用）；不是指向本类的引用。 |

---

## 8. 怎么用 / 怎么改

### 8.1 入口

- 全局：EXPR `$/GFX/Everything/LabelTranslateForArea` → **#18613**（everything）；或直接 id #18613。
- 标签侧：#18604 / #18609 的 `Transformations[i]`；上游 #18595 / #18601–03 → 12 wrapper → 3 manager。
- 场景侧：任意 mapia.ndfbin 的 `TScenarioLoader.AreaManagers[0..3]` → `TAreaManager` → `LabelTransformPostTranslateForArea`（IMPR slot 11）。
- **不是单位入口**：data/editor/project.json 无 18613/LabelTranslateForArea；`core/deep_clone.CLONE_CLASSES` 不含本类；T-34 不可达。

### 8.2 想调位置（唯一有意义的改法）

本类没有可调参数（只有名字）。需要位移，用同族的 `TLabelTransformPostTranslate` 克隆替换列表项：

1. clone 目标 composition（#18609 影响 3 个增援 label；#18604 仅 #18595 用，但 #18595 被 3 个 manager 共享，所以一般也要 clone label/wrapper 做单槽对照）。
2. clone 一个现有 `TLabelTransformPostTranslate`（如 #113492）或新建同 schema 对象 → 写 `Translation`（Vector 三元组；可先试 `(0,0,5000)`）。
3. 把 clone composition 的 `Transformations` 中指向 #18613 的项改成该 clone。
4. 把目标 label 的 `LabelReferentiel` 指向新 composition；若只测一个 manager 槽，还要 clone 对应的 `TRuseChronoLabelDescriptor` 与 `TGfxDescriptorRuseChrono` wrapper 并重指。
5. 备份 everything.ndfbin、一次只动一个变量、固定镜头/地图/阶段对照。
6. 未测但可实验：直接给 clone 的 #18613 追加 native 继承字段 `Translation`（prop 1450）。严格 schema 不允许（class 75 只有 prop 421），预期拒绝；见 T-PTFA-02。

### 8.3 `_ShortDatabaseName`：不要拿来做开关/改名实验

- 它只是 STRG 5924 的字符串；EXE 不存在 `LabelTranslateForArea` 字面量；EXPR 路径用 **TRAN[9888]**，不是 STRG 5924；271 mapia 的 IMPR 路径也用各自的 TRAN[20]。
- 改 STRG 里这个值不会自动改 EXPR/IMPR 名，也不会有“位移”效果。若改名后仍想保持导入可解析，必须弄清 EXPR/IMPR 是独立命名（见 T-PTFA-04 未跑）。
- 它也没有 `ClassNameForDebug`、`_Transformations` 等可编辑字段；`core/ndf_edit` / 通用表工具能写的只是这一个字符串，不要把旧 `TLabelTransformPostTranslate` 的 Translation 照抄过来。

---

## 9. 坑（清单）

1. **不是模块**：T-34 闭包 295 对象无交集，不在 Modules / 外观 / Depiction；别从 `/unit` 找。
2. **严格 schema 只有 1 个属性** `_ShortDatabaseName`（prop 421）；没有 Translation/Camera/Scene2D/ConstnessFactor/ClassNameForDebug。
3. **ForArea ≠ 可调位移**：native `+0x10..+0x18` 的 Translation 由工厂清零、NDF 不声明；当前 apply 是零位移。要移动请换/克隆 `TLabelTransformPostTranslate`。
4. **E-001**：旧档的 `Camera=TRAN[3] DefaultWorld`、`Scene2D=TRAN[192] Fx_Deplacement_Boat_Front` 是 0x09+0xAAAAAAAA 的误读；正确是 IMPR[3]=CameraPrincipale、IMPR[192]=Scene_2D_Interface。
5. **E-001 对本类的核心影响**：mapia `TAreaManager.LabelTransformPostTranslateForArea` 的 raw 11 = IMPR[11] → `$/GFX/Everything/LabelTranslateForArea` → #18613；**不要**读成 TRAN[11] 的 `ScriptZoneManagerProxy`。
6. **TAreaManager 并非只有 EXE**：271 个 mapia.ndfbin 有 NDF 类 `TAreaManager`（每图 4 个）；不要沿用 TAreaColor 旧档“只在 C++/gfx、无 NDF 对象”的断言。
7. **别把 1,084 个场景导入漏掉**：全层 1,086 条引用（2 ObjectReference + 1,084 IMPR）；原版只有这一个对象，改它就是改全游戏区域/标签。
8. **top=True / 有 EXPR 不是“可随意用”**：它只是跨文件 import 的命名目标；除此之外仍是 2 个 composition 列表项。
9. **`LabelTranslateForArea` 同名 token 干扰**：everything TRAN 9888 未被字段使用；mapia TRAN 20 是 TStrategicMapMoveOrderManager.MeshMaterial；不是对象引用。
10. **`_ShortDatabaseName` 的 sample “5924” 是 STRG 下标**，不是对象 id/类 id；实际字符串是 `LabelTranslateForArea`（无 `Descriptor_` 前缀）。
11. **`TLabelTransformPostTranslate` 不是本类**（3 实例、有 Translation、top=False、无 EXPR）；本类只有 #18613，apply 同函数但 schema 不同。
12. **克隆注意**：`ndf_build.clone_object` 会把 clone 加进 TOPO（top=True）；本类原版本来就 top=True，但新 clone 不会自动拥有 EXPR 路径/短名。替换 composition 列表项通常无需 EXPR；要让 271 mapia 的 import 也指向 clone，必须同步 EXPR 名字/目标（未验证）。
13. **不要用改名验证行为**：EXE 无字面量；改名不会自动更新 EXPR/IMPR。见 §11。
14. **TAreaManager 消费点未定位**：+0x64 仅见 ctor 清零、dtor 释放、字段注册；不能把“链接”说成“已在渲染中调用”。

---

## 10. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | 状态 | 规格 | 判读 |
|---|---|---|---|
| **T-PTFA-01** | not_run | 零位移验证：clone #18609→g_reinf，`Transformations=[]`；clone #18601→g_land，`LabelReferentiel=g_reinf`；clone #18588→g_w 并重指 #18574.ReinforcementTextLandFeedbackDescriptor；#18602/#18603 保持原 #18609 对照；触发陆增援文本截图。另做 CommandPoint：#18595→g_cp、#18604→g_cp_ref（`Transformations=[#18612]`）、clone #18582 重指 #18574.CommandPointFeedbackDescriptor。 | 删项后位置与对照一致 → 本对象当前无可测位移；若某一边变动 → 列表项不是纯 no-op 或删除触发默认行为，回查。 |
| **T-PTFA-02** | not_run | 继承字段实验：clone #18613→g_fa，尝试追加 `Translation`（prop 1450，Vector，(0,0,5000)）到 g_fa；替换 g_reinf 列表项并触发陆增援。若工具拒绝则记录拒绝为 schema 证据。 | 拒绝/读取 0/不生效 → 不能靠继承字段配 #18613；若加载且标签动 → 加载器/反射接受 native 继承字段（schema 外入口，勿用于正式数据）。 |
| **T-PTFA-03** | not_run | 换可配 PostTranslate：clone #113492→g_post（Translation=(0,0,5000)）；clone #18609→g_reinf，`Transformations=[g_post]`；clone #18601→g_land 并重指 g_reinf；clone #18588→g_w 重指 #18574；#18602/#18603 保持原 #18609；触发陆增援文本截图。可加 (0,0,0) 对照。 | 只有 Land 标签随 g_post.z 移动 → 管线接受同族 PostTranslate，可用作可调替代；不动 → 该列表未生效/被覆盖/标签不可见（先做 T-PTFA-01 确认）。 |
| **T-PTFA-04** | not_run | 名字/导入耦合：备份 everything；只把 #18613 的 `_ShortDatabaseName` 从 STRG 5924 改成新 STRG（如 LabelTranslateForArea_RENAMED），不动 EXPR/TOPO/271 mapia；进一张含区域叠层的图，看场景导入是否仍解析到 #18613、标签是否正常。若可安全做，再用一份 mapia 副本把 IMPR slot 11 改指/破坏作对照。 | 改名后仍正常 → `_ShortDatabaseName` 只是工具名、EXPR/IMPR 用独立 TRAN；若失效/日志报错 → 改名影响路径解析。mapia 副本破坏路径后加载失败 → 场景 IMPR 解析被实锤。 |

---

## 11. 未知项 / open questions

1. **TAreaManager 如何消费 +0x64**：字段类型、NDF import、全量 1,084 引用都实锤；但 TAreaManager 的虚方法里没找到读 `+0x64` 并 apply 的代码（只看到 ctor 清零与 dtor 释放）。是通过反射字段访问器读、在非虚函数/别的类里读，还是运行时未用？需要调试/更细调用图。**这是最重要的未决点。**
2. **零位移的原因**：11 个 build 都只有 `_ShortDatabaseName`，没有 Translation；是预留但未导出位移、本来想用恒等占位、还是运行期会写 `+0x10..+0x18`（没找到）？静态倾向“长期恒等/占位”，无实测。
3. **TAreaManager 4 个实例的分工**：每图 #6–#9 由 TScenarioLoader.AreaManagers 列出，字段参数不同（BorderRatioIn、TimeAnimation、MaxZForCameraHeight 等），但各自对应哪类区域（command/deployment/district/campaign）未验证；它们共享同一个 #18613。
4. **IMPR→EXPR 的加载解析**：路径完全一致（唯一），但哪段代码把 slot 11 绑定到 #18613、是否检查类型、缺失/改名时是加载失败还是回退，未追到。
5. **删除/替换的效果**：T-PTFA-01/03 未跑；`TAreaManager` 侧是否真的 apply 本对象也未跑。
6. **`_ShortDatabaseName` 是否运行时被读**：EXE 无字面量；STRG 改名的效果未知（T-PTFA-04）。
7. **同名 TRAN 材质**：mapia 的 `LabelTranslateForArea` 被 `TStrategicMapMoveOrderManager.MeshMaterial` 使用（271 文件各 1）；是名称池复用还是与区域标签背景材质有隐情，无对象引用证据。
8. **旧档 E-001 的连带修订**：TLabelTransformationComposition / TLabelTransformPostTranslate / TLabelTransformFaceCam 等仍把 Camera/Scene2D 写成 `TRAN[3] DefaultWorld` / `TRAN[192] Fx_Deplacement_Boat_Front`，应统一按 IMPR 更正；这些文件不属本轮允许改动范围。

---

## 12. 证据与来源

### 12.1 只读复算

- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…9DC2C8`，1,578,004 B）：375 类 / 126,019 对象 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR 路径 / 385,812 ObjectReference。
- class 75 = `TLabelTransformPostTranslateForArea`；**1 实例 #18613**；offset 1,260,528，20 B `4b000000 a5010000 07000000 24170000 abababab`；`top=True`，TOPO 0 基 index 11059；属性仅 `421 _ShortDatabaseName = STRG[5924] 'LabelTranslateForArea'`（fill 1.0）；`schema_reference` objects=1、sample `"5924"`。
- 全库入边：2 ObjectReference（#18604[1]、#18609[0]）；出边 0；前向闭包 {18613}；反向闭包 26 对象 / 11 类；T-34 #19914 闭包 295 且交集 0。
- 全层 `data/orig/_ndfL_131544.orig`：2,664 个 ndfbin 全部成功解析；只有 `pc\ndf\patchable\gfx\everything.ndfbin` 有本类（1 实例）；271 个 `scenario/**/mapia.ndfbin` 有 `TAreaManager`，每文件 4 实例、共 1,084；本字段 1,084/1,084 都指 IMPR[11] = `$/GFX/Everything/LabelTranslateForArea`。详见 `%TEMP%\fa_data2.py`、`fa_impr1.py`、`fa_impr2.py`、`fa_mapscan.py`、`fa_layers.py`（只读，未写仓库）。
- 11 个 `_ndfL_*.orig` 层：每层本类恰 1 实例、class_id 75、只有 `_ShortDatabaseName='LabelTranslateForArea'`、top=True；id 随层变化（16534/17473/17674/18613）。

### 12.2 EXE 静态（只读，未运行）

- 类注册 `0xe61670`–`0xe61713`：父 `[0x2053e98]`（PostTranslate）、name `0x19de000`、factory `0xe63d90`、size `0x1c`、global `[0x2053e9c]`；vtable `0x19ddc08`；apply `0xe66950`（与父类同函数）；工厂清 `+0xc、+0x10、+0x14、+0x18`。
- vtable 对比：与 `0x19ddbd8` 的差异只在析构/RTTI/getter 槽；无行为差异。全 EXE 对 `[0x2053e9c]` 的引用只在注册、工厂、getter、复制助手；`LabelTranslateForArea` 字面量 0 次。
- TAreaManager：类注册 `0xdd5ea0`（name `0x19d11e8`，factory `0xddb1f0`，size `0x138`）；字段注册 `0xddc5d0`，`0x64` 处 `LabelTransformPostTranslateForArea` 的类型 helper `0xdd2c20` → `refptr<TLabelTransformPostTranslateForArea>`；ctor `0xdd3ab0` 在 `0xdd3b85` 清零 `+0x64`；dtor `0xdd4280` 在 `0xdd4510` 释放。
- `archive/shelved/reverse_engineering/re_rtti.txt` L10250–10251（RTTI 名）；EXE SHA-256 `FE70E785…82ECDE`（30,103,040 B，Build 131544）。

### 12.3 文档 / 社区

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（档案标准）；[DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001（import/TRAN 口径）。
- [TLabelTransformationComposition.md](TLabelTransformationComposition.md) / [同名 JSON](../../../data/modules/deep/TLabelTransformationComposition.json)：5 个 composition、16 条项、#18604/#18609、T-LTC-05；旧 TR 名按 E-001 已过时。
- [TLabelTransformPostTranslate.md](TLabelTransformPostTranslate.md) / JSON：3 实例、Translation、apply `0xe66950`、top=False；本类不计入。
- [TRuseChronoLabelDescriptor.md](TRuseChronoLabelDescriptor.md)、[TGfxDescriptorRuseChrono.md](TGfxDescriptorRuseChrono.md)：4 label、12 wrapper、3 manager、#18613 的 2 条入边。
- [TAreaColor.md](TAreaColor.md)：旧档说 TAreaManager 只是 C++/gfx；本轮 §1.3 补充 NDF TAreaManager 的 271 文件/1,084 实例，旧断言需按本档修正。
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.4（严格 schema、无继承、类型区别）、§1.4（标识 5 种）；[NDF_FORMAT.md](../../NDF_FORMAT.md)（TRAN/IMPR/EXPR/TOPO）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（3D 浮动标签数据驱动，未点名本类）；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` L1–41（grep 0 命中）。
- Web 搜索：`"TLabelTransformPostTranslateForArea"`、`"LabelTranslateForArea"`、`"TLabelTransformPostTranslate" Wargame Red Dragon`、`Wargame Red Dragon NDF label transformation composition` → 无类专用资料；只得到通用 ModdingSuite（https://github.com/is-consulting/moddingSuite）等 NDF 工具链接，未给出本类语义。
- 旧浅层：[03-visual.md](../03-visual.md)、[00-overview.md](../00-overview.md)、[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) — grep LabelTransform/LabelReferentiel/RuseChrono 0 命中；旧 84 类未覆盖本类。

### 12.4 状态说明

- 类/实例/字段/值/引用/共享/跨文件 import/EXE 类注册与 apply：**确定**（只读全量）。
- `TAreaManager` 的链接（字段名、refptr 类型、1,084 IMPR 指向 #18613）：**确定**（静态数据 + EXE 字段注册）。
- 视觉结果、TAreaManager 实际读取并 apply、Translation 零值是否可变：**未实测**（T-PTFA-01–04 全部 `not_run`）；所以 `status=needs_test`、`confidence=确定` 仅指结构静态事实。
