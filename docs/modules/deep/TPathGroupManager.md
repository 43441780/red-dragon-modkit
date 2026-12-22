# TPathGroupManager · 路径组管理器（全局路径分组根：PathDrawingManager + HelperVisibility + 两个屏幕空间拆分阈值）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-pathgroupmgr` · 状态 **needs_test** · 置信度 **推测**
>
> 机器可读版：[TPathGroupManager.json](../../../data/modules/deep/TPathGroupManager.json)。
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类）+ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，PE32，ImageBase 0x400000）。本轮只读解析，未改 NDF，未启动游戏。
>
> 口径：`0x09+0xAAAAAAAA` 是 IMPR import，不是 TRAN 下标（DEEP_ERRATA E-001/E-004，2026-12-22）。本档引用 #18559 的字段时已按 IMPR 路径重解（见 §3.1）。

---

## 0. 一句话

**TPathGroupManager 是全局『路径组』配置根 `#115102`**：全库唯一实例、`top=True`、**0 条入边**、4 个 NDF 字段——`PathDrawingManager`（共享的路径绘图模板注册表 `#115032`）、`HelperVisibility`（共享的 helper 可见性上下文 `#18559`）、`DistanceScreenSpaceSplitCeil = 0.075`、`AngleScreenSpaceInDegreesSplitCeil = 36.0`（两个字段名都带 **SplitCeil**）。它自己没有任何行为方法，没有任何 NDF 引用者，也没有 EXPR 导出；**EXE 里除了类注册/构造/析构/GetClass 之外找不到任何消费者**。所以本档能确定的是『它长什么样、挂到谁』；『它运行时有没有被用、改了 0.075/36.0 会不会改变路径组的拆分』尚属推测，需实测。

---

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TPathGroupManager`；`n.classes` 索引 **314**；旧编辑器 zh 标签「群组管理器」 |
| 实例 | **1**（`#115102`，全库唯一） |
| 声明属性 | **4**：prop 1742 `HelperVisibility`（ObjectReference）、1743 `PathDrawingManager`（ObjectReference）、1744 `DistanceScreenSpaceSplitCeil`（Float32）、1745 `AngleScreenSpaceInDegreesSplitCeil`（Float32） |
| 填充 | **4/4 = 100%**；唯一配置（`duplicate_configs=[]`） |
| 出边 | **2** 条 ObjectReference（`#18559`、`#115032`）；`out_degree=2` |
| 入边 | **0** 条（全库逐值扫描 385,765 条 ObjectReference，含 List/MapList/Map） |
| 正向闭包（含自身） | **10 对象 / 10 类**（每类 1 个） |
| 反向闭包（含自身） | **1**：只有 `#115102` 自己 |
| `top` | **True**（TOPO 成员）；但 0 入边，不是被引用才 top |
| 名字 | 无 `ClassNameForDebug`、无 `_ShortDatabaseName`；只能按 id / 类找 |
| EXPR / IMPR | **无 EXPR 导出**（EXPR 15,874 个绑定里没有 #115102）；IMPR 328 slot 无 PathGroup 路径 |
| 单位 / T-34 | **0**：T-34-85M `#19914` 的 295 对象 BFS 不含它；正向闭包也没有单位/模块类 |
| `/unit` / 工程导入 | `data/editor/project.json` 搜 `115102/115032/18559/PathGroupManager` 全 0 命中；`core/deep_clone.py` 的 CLONE_CLASSES（12 个模块类）不含本类 |
| EXE 注册 | **4 个 NDF 字段 + 1 个 NDF 外类属性 `ShowDebug`**；类没有任何 override 的业务方法；无消费者 |
| 定位 | 全局界面/视觉描述符簇的孤立根，不是模块、不进 `Modules`、不承载玩法数值 |

---

## 2. 它做什么：数据里的位置 → 设计意图 → 证据缺口

### 2.1 在数据里的位置

```text
TPathGroupManager #115102 (top=True, 入度 0, 出度 2, 4 字段)
  ├─ HelperVisibility  → THelperVisibility #18559        (top=True, 3 字段, 入度 5: #18551/#115029/#115030/#115039/#115102)
  │      ├─ World     = IMPR[0]  $/M3D/Scene/DefaultWorld
  │      ├─ Camera    = IMPR[3]  $/M3D/Scene/CameraPrincipale
  │      └─ RangeList = IMPR[53] $/GFX/Visibility/AllRanges         ← E-001 修正后的真实路径
  └─ PathDrawingManager → TPathDrawingManager #115032   (top=True, 1 字段, 入度 2: #115030 / #115102)
         └─ PathDrawerBank (MapList, 1 entry)
              'direct_path_order' → TDynamicPathDrawerDescriptor #115039 (top=False, 9 字段, 入度 1)
                    ├─ PathStateDescriptor → TPathStateDescriptorStraight #115045 (GradientLength=1000.0)
                    ├─ GfxPath → TGfxDescriptorPath #115046 (top=True, 18 字段)
                    │     ├─ ViewVariantDescriptor → TViewVariantDescriptor #115048 (RenderLayerName=Calque_Chemins)
                    │     ├─ GFxInstanceDirectRenderHandler → TGFxInstanceDirectRenderHandler #18548 (Scene→IMPR[1] $/M3D/Scene/JustAfterShadingScene)
                    │     ├─ Texture → TResourceTexture #18550 (UsefulnessMask=81920, FileName=VirtualData:/ToutBlanc)
                    │     └─ SizeMultiplierHelper → TPathAndArrowSizeMultiplierHelper #18551
                    │            └─ HelperVisibility → THelperVisibility #18559
                    └─ HelperVisibility → THelperVisibility #18559

  两个 Float32：DistanceScreenSpaceSplitCeil = 0.075 / AngleScreenSpaceInDegreesSplitCeil = 36.0
```

- `#115102` 属于 `#115029..#115102` 这一簇全局界面/视觉描述符（`#115029 TWorldConstantes`、`#115030 TWorldInterface`、`#115032 TPathDrawingManager`、`#115039 TDynamicPathDrawerDescriptor`、`#115045..#115048`、`#18548..#18559` 等），在对象 id 序列里紧跟在 `#115101 TInfoAxeRotation` 之后，前后都是 `TUIResourceTexture` 等全局资源。
- 它**没有** `List`/`MapList`/`Map`/import 字段：只有 2 条 ObjectReference（直接字段）+ 2 个 Float32。它不能像 `TPathDrawingManager` 那样存一张表，也没有任何表可以直接挂子对象。

### 2.2 设计意图（推测，依据 = 类名 + 字段名 + 共享对象）

- 类名 `TPathGroupManager` = 「路径组管理器」；两个独有字段名里都带 **`SplitCeil`**：
  - `DistanceScreenSpaceSplitCeil = 0.075`：ScreenSpace 的 **距离**阈值；0.075 最像归一化屏幕距离（屏幕/NDC 的 7.5%），不像像素也不像世界米。
  - `AngleScreenSpaceInDegreesSplitCeil = 36.0`：ScreenSpace 的 **角度**阈值，且字段名写明 **InDegrees**，即 36°。
- 它同时持有 `PathDrawingManager`（按名字创建 `TDynamicPathDrawer` 的全局模板注册表）与 `HelperVisibility`（#18559：World/Camera/RangeList 的可见性上下文）。把这两样与两个 SplitCeil 放在一起，最自然的解释是：**某种『路径组』在屏幕空间里的显示（很可能是一种 3D helper 类的路径箭头/折线）会按 0.075 的距离与 36° 的转角阈值决定何时拆分/合并**，并使用全局路径模板与相机可见性。
- **这只是推断**：#115102 自身没有任何原生方法，EXE 里也没找到读这四个字段的代码；具体算法（阈值方向、是否 AND/OR、用什么屏幕坐标）完全没有证据。见 §7.6 与 §11。

### 2.3 运行时：EXE 能证明的 / 不能证明的

**能证明（只读反汇编，§7）：**

1. 类存在，8 个基类（末尾多一个 `IExecutor`），类对象 `0x2049fb4`，实例大小 **0x24**（4 字段恰好占 `+0x14/+0x18/+0x1c/+0x20`）。
2. 4 个 NDF 字段的偏移与强类型：`+0x18 refptr<THelperVisibility>`、`+0x14 refptr<TPathDrawingManager>`、`+0x1c float`、`+0x20 float`。
3. EXE 注册了 **第 5 个类属性 `ShowDebug`**（`TProperty<bool, TPathGroupManager>`，默认 true）——它**不在** NDF 4 字段里，也不是实例成员。
4. 类的 vtable 与 `TPathDrawingManager` 完全同构：除 `GetClass`（`0xb4cfe0` 返回 `[0x2049fb4]`）外，其余槽全是 `TBaseClass` 的基类默认实现（其中 `0x5a0f10` 只是 `jmp 0x55d190` 的 thunk）。**没有任何自己写的业务方法**。
5. 对类对象 `0x2049fb4` 的 dword 引用全 EXE 只有 8 处，全是类注册/工厂/构造/析构/GetClass；对两个类 vtable 的引用只有 ctor/dtor；字段名字符串都只在注册处出现；没有 `_world.TPathGroupManager` 之类的脚本名（§7.6）。

**不能证明（未找到、未实测）：**

- 谁在运行时读这四个字段（一个读点都没找到）。
- 哪个玩法/UI 场景对应 TPathGroupManager（是成组命令的箭头、还是单条路径的分段？）。
- 改 0.075 / 36.0 / 两个指针会不会有任何画面效果。
- 它是否是一段从未执行的遗留数据（本档倾向这个假设，但没有直接证据）。

---

## 3. 声明属性逐项（4 个；schema 为准）

| # | 属性 | 类型 | prop_id | EXE 偏移 | 唯一值 |
|---:|---|---|---:|---:|---|
| 1 | `HelperVisibility` | `ObjectReference` → `THelperVisibility` | 1742 | **+0x18** | `#18559` |
| 2 | `PathDrawingManager` | `ObjectReference` → `TPathDrawingManager` | 1743 | **+0x14** | `#115032` |
| 3 | `DistanceScreenSpaceSplitCeil` | `Float32` | 1744 | **+0x1c** | `0.07500000298023224`（`0x3D99999A`） |
| 4 | `AngleScreenSpaceInDegreesSplitCeil` | `Float32` | 1745 | **+0x20** | `36.0`（`0x42100000`） |

四个字段全部 `used=1/total=1`（`schema_reference.json`），四个都是唯一实例唯一值；没有 list/map，也没有缺省/可选字段。值的原始 `off`：HelperVisibility 17388153、PathDrawingManager 17388173、Distance 17388189、Angle 17388201（OBJE 内偏移，按 `ndf.py` 的 `Value.off`）。

### 3.1 `HelperVisibility`（prop 1742，+0x18）

- **类型**：`ObjectReference` → 全库唯一 `THelperVisibility #18559`（top=True、3 字段、入度 5）。EXE 属性是 `TPropertyFastAndDumbReadWriteField<refptr<THelperVisibility>>`（vtable `0x19af7f0`，COL `0x1bab000`，RTTI `0x1EBE488`）。
- **它是什么**：`THelperVisibility` 是路径/标签等 3D helper 共用的「在哪个世界、用哪台相机、按哪组可见范围」三件套引用容器。#18559 同时被 `TPathAndArrowSizeMultiplierHelper #18551`、`TWorldConstantes #115029`、`TWorldInterface #115030`、`TDynamicPathDrawerDescriptor #115039` 和本类直接引用。
- **值**：`#18559`。
- **E-001 修正**：`THelperVisibility` 的三个值在 NDF 里是 **IMPR import**，不是 TRAN 下标。按 IMPR ReferenceTree 解析：`World = IMPR[0] $/M3D/Scene/DefaultWorld`、`Camera = IMPR[3] $/M3D/Scene/CameraPrincipale`、`RangeList = IMPR[53] $/GFX/Visibility/AllRanges`。旧 THelperVisibility 深档写的 `TRAN[0] $` / `TRAN[3] DefaultWorld` / `TRAN[53] UILayer_3D_Label` 是工具读 `n.trans` 的误读，**在本档不要沿用**。
- **改法**：共享件——先 clone `#18559`（3 个 import，克隆成本低）、按需只改 clone 的 import 目标，再把本字段指过去；不要就地改 #18559（5 条直接入边、经 #18551 还覆盖 17 个路径/圈样式）。即使这样，本指针是否被读仍是未知（T-PGM-04/05）。

### 3.2 `PathDrawingManager`（prop 1743，+0x14）

- **类型**：`ObjectReference` → 全库唯一 `TPathDrawingManager #115032`（top=True、1 字段）。EXE 属性是 `TPropertyFastAndDumbReadWriteField<refptr<TPathDrawingManager>>`（vtable `0x19af828`，COL `0x1bab064`，RTTI `0x1EBE4F8`），与 `TWorldInterface.PathDrawingManager` 同一 builder `0xb45b20`、同一属性类型。
- **它是什么**：`TPathDrawingManager` 是全局「命名绘图模板注册表」。唯一字段 `PathDrawerBank` 是 `MapList`（TableString → `TPathDrawerDescriptor` 的 refptr），全库只有 **1** 条 entry：`'direct_path_order'` → `TDynamicPathDrawerDescriptor #115039`（直连命令校验路径的 9 个视觉/时长参数）。EXE 里的工厂入口 `0xb48a10` 先按名查 bank，再调描述符虚方法 `vtable+0x28` 生成运行时 `TDynamicPathDrawer`。
- **关系**：`#115032` 全库只有 2 条入边 —— `TWorldInterface #115030.PathDrawingManager` 与本类 `#115102.PathDrawingManager`，**同指一个对象**（不是两份拷贝）。本类是该全局 manager 的第二个根。
- **值**：`#115032`。它的 `PathDrawerBank` 唯一 entry 与下游链见 §2.1。
- **改法**：不要就地改 `#115032`（`TWorldInterface #115030` 也指着它；改 bank 会同时影响两个根）。要实验先 clone `#115032`，连同 `PathDrawerBank` 中 `'direct_path_order'` 指到的描述符链（至少 `#115039`、`#115045`、`#115046`、`#115048`，以及需要时 clone 共享的 `#18548/#18550/#18551/#18559`），再把本字段指到 clone。只把本字段改指 clone 而不 clone 下游，仍会改到共享描述符。本类是否有人读仍是未知（T-PGM-03/05）。

### 3.3 两个 SplitCeil 浮点（prop 1744 / 1745，+0x1c / +0x20）

| 字段 | 值 | float32 位模式 | 字面含义 / 推测 |
|---|---|---|---|
| `DistanceScreenSpaceSplitCeil` | 0.07500000298023224 | `0x3D99999A`（= 0.075f） | 屏幕空间「距离」拆分上限；0.075 像归一化屏幕比例（7.5%） |
| `AngleScreenSpaceInDegreesSplitCeil` | 36.0 | `0x42100000` | 屏幕空间「角度」拆分上限，单位度（36°） |

- 两个都是 `TPropertyFastAndDumbReadWriteField<float>`（属性 vtable `0x194f214`，COL `0x1b0e6d0`，RTTI `TPropertyFastAndDumbReadWriteField<M>` `0x1DEC598`）。
- 全库没有第二个类、第二个实例使用这两个字段名：`DistanceScreenSpaceSplitCeil` 与 `AngleScreenSpaceInDegreesSplitCeil` 各只有 prop 1744/1745 这一份。
- **没有单位之外的线索**：EXE 里 `0x3D99999A` 出现 **0 次**（0.075 只在数据里）；`0x42100000` 出现 22 次（通用角度值，不能当读点证据）。所以没有硬编码默认值可以对照算法。
- **可能性**（仅假设）：两个阈值同时用于把屏幕上的路径组按距离/转角拆分（或合并）；阈值方向（大于拆还是小于拆）以及与 `Ceil` 的确切含义未知；两个字段之间是否 AND/OR、是否经相机投影到 NDC 后再比也未知。
- **改法**：Float32 直接写小数；Angle 是**度**（写 36.0，不要写 0.628 弧度——那会被当作 0.628°）。先做单变量改动（T-PGM-01/02），并用原值对照。不要填像素/世界坐标量级的大数。

---

## 4. 唯一实例 `#115102` 全值

`python core\ndf_explore.py object 115102 --depth 2` 的等价结果：

```text
TPathGroupManager #115102  (4 properties set)
    HelperVisibility                    ObjectReference  -> THelperVisibility #18559
    PathDrawingManager                  ObjectReference  -> TPathDrawingManager #115032
    DistanceScreenSpaceSplitCeil        Float32          0.07500000298023224   (0x3D99999A)
    AngleScreenSpaceInDegreesSplitCeil  Float32          36.0                  (0x42100000)
```

- `class_id = 314`、`top = True`、对象 chunk offset `17388137`、无 `ClassNameForDebug`、无 `_ShortDatabaseName`。
- `in_degree = 0`、`out_degree = 2`、`duplicate_configs = []`、`unique_config_count = 1`。
- 它前面是 `#115101 TInfoAxeRotation`，后面是 `#115103 TUIResourceTexture`；它属于 `#115029..#115102` 的全局界面/视觉描述符簇，但**与任何单位/模块都不相干**。

---

## 5. 引用关系

### 5.1 出边（2 条直接 + 闭包）

| # | 字段 | 目标 | 说明 |
|---:|---|---|---|
| 1 | `HelperVisibility` | `#18559 THelperVisibility` | 全库唯一 THelperVisibility；5 个直接消费者之一 |
| 2 | `PathDrawingManager` | `#115032 TPathDrawingManager` | 全库唯一 TPathDrawingManager；2 个入边之一（另一个是 #115030） |

**两跳（经 #115032）**：`PathDrawerBank` 唯一 entry `'direct_path_order'`（TableString）→ `TDynamicPathDrawerDescriptor #115039` → `TPathStateDescriptorStraight #115045`（GradientLength=1000.0）、`TGfxDescriptorPath #115046`（18 字段）、`THelperVisibility #18559`。
**三跳（经 #115046）**：→ `TViewVariantDescriptor #115048`（RenderLayerName=Calque_Chemins）、`TGFxInstanceDirectRenderHandler #18548`（Scene→IMPR[1]）、`TResourceTexture #18550`（UsefulnessMask=81920，FileName=`VirtualData:/ToutBlanc`）、`TPathAndArrowSizeMultiplierHelper #18551`（`LineSizeMultiplierParam=(0.3, 7.0, 16000.0)`，HelperVisibility→#18559）；`#18551 → #18559`。

**正向闭包（含自身）10 对象 / 10 类**：`#115102 TPathGroupManager`、`#115032 TPathDrawingManager`、`#115039 TDynamicPathDrawerDescriptor`、`#115045 TPathStateDescriptorStraight`、`#115046 TGfxDescriptorPath`、`#115048 TViewVariantDescriptor`、`#18548 TGFxInstanceDirectRenderHandler`、`#18550 TResourceTexture`、`#18551 TPathAndArrowSizeMultiplierHelper`、`#18559 THelperVisibility`（每类恰 1 个）。闭包内边共 11 条：本类 2 + #115032 1 + #115039 3 + #115046 4 + #18551 1。

### 5.2 入边（0）与「不可按引用者隔离」

- 全库 126,019 对象、**385,765 条 ObjectReference**（含 List/MapList/Map 的 key/value 递归）逐值扫描：**0 条指向 `#115102`**。它不在任何 list/map 里。**反向闭包（含自身）= 1（只有 #115102）**。
- **没有 EXPR 导出**：EXPR 树 15,874 个绑定里没有 `#115102`（对照：#115030→`$/GFX/Everything/WorldInterface`、#18559→`$/GFX/Everything/HelperVisibility`、#115029→`$/GFX/Everything/World_Constante`；#115032/#115039 也无导出）。所以别的 ndfbin 也不能按 `$/...` 路径 import 它。
- **IMPR** 328 个 slot 的路径里没有 PathGroup/PathGroupManager 相关项；本类自身无 import 字段。
- 因此：**没有『引用者』可以改指 clone**。克隆 #115102 只会得到没有 EXPR 名称的孤儿；改它就是改全局唯一的这个对象（若运行时真的有人读，则影响所有对局，无法按单位/模式隔离）。这跟 `TPathDrawingManager #115032`（2 条入边）或 `TFeedbackTextManager #115033`（1 条入边来自 TWorldInterface）很不一样。

### 5.3 闭包节点与入度

| id | 类 | 入度 | 出度 | 备注 |
|---:|---|---:|---:|---|
| 115102 | TPathGroupManager | **0** | 2 | 本档；孤立根 |
| 115032 | TPathDrawingManager | 2 | 1 | #115030 + #115102 共享 |
| 115039 | TDynamicPathDrawerDescriptor | 1 | 3 | 唯一入边来自 #115032 bank |
| 115045 | TPathStateDescriptorStraight | 1 | 0 | GradientLength=1000.0 |
| 115046 | TGfxDescriptorPath | 1 | 4 | 18 字段 |
| 115048 | TViewVariantDescriptor | 1 | 0 | Calque_Chemins |
| 18548 | TGFxInstanceDirectRenderHandler | **47** | 0 | 大量路径/标签共用 |
| 18550 | TResourceTexture | **15** | 0 | ToutBlanc |
| 18551 | TPathAndArrowSizeMultiplierHelper | **17** | 1 | 13 条 Path + 4 个 ZonePortee |
| 18559 | THelperVisibility | **5** | 0 | 5 个直接消费者 |

**可达性对比**：`TWorldInterface #115030` 的正向闭包 = 18,364 个对象（含自身 18,365）；本类正向闭包 = 10 个对象；两者交集 9 个（就是除 `#115102` 外的 9 个）。**`#115102` 不在 #115030 的闭包里**（两条根互不可达）。T-34-85M `#19914` 的 295 对象前向闭包不含 `#115102`（也不含 `#115032/#115039`）。

### 5.4 共享

- `#115032` 的 2 条入边是 `TWorldInterface #115030.PathDrawingManager` 与 `TPathGroupManager #115102.PathDrawingManager`：两者**共享同一个** manager。改 `#115032.PathDrawerBank` 会同时影响两支的消费者（若两支都在读）。
- `#18559` 的 5 条直接入边：`TPathAndArrowSizeMultiplierHelper #18551`、`TWorldConstantes #115029`、`TWorldInterface #115030`、`TDynamicPathDrawerDescriptor #115039`、`TPathGroupManager #115102`。经 `#18551` 再覆盖 13 个 `TGfxDescriptorPath` + 4 个 `TGfxDescriptorPathZonePortee`。
- 闭包里的共享下游：`#18548` 入度 47、`#18550` 入度 15、`#18551` 入度 17、`#18559` 入度 5、`#115032` 入度 2。**就地改任何一个都会波及直连校验路径、射程圈、3D 标签、世界界面等**；要隔离就得连共享子对象一起 clone。

---

## 6. 典型样本链（唯一）

全库只有一个 `TPathGroupManager`（`#115102`），所以没有 A/B 样本可选；它的完整样本链就是上面的正向闭包：

```text
#115102 (TPathGroupManager)
  ├─ HelperVisibility → #18559 (THelperVisibility)
  └─ PathDrawingManager → #115032 (TPathDrawingManager)
        └─ PathDrawerBank['direct_path_order'] → #115039 (TDynamicPathDrawerDescriptor)
              ├─ PathStateDescriptor  → #115045 (TPathStateDescriptorStraight, GradientLength=1000.0)
              ├─ GfxPath              → #115046 (TGfxDescriptorPath, 18 字段)
              │     ├─ ViewVariantDescriptor → #115048 (Calque_Chemins)
              │     ├─ GFxInstanceDirectRenderHandler → #18548 (Scene→IMPR[1])
              │     ├─ Texture → #18550 (VirtualData:/ToutBlanc, UsefulnessMask=81920)
              │     └─ SizeMultiplierHelper → #18551 → HelperVisibility → #18559
              └─ HelperVisibility     → #18559
```

同一段闭包在 **`TPathDrawingManager #115032`** 的深档里已被当作「`direct_path_order` 直连校验路径」的样式链描述过；本类多出的东西只有它自己 + 两个 SplitCeil 浮点。**不要据此断言本类一定作用于 direct_path_order**：闭包只是共享指针带来的可达性，`#115032` 的另一个根 `TWorldInterface #115030` 才是 T-PDM-05 尚未分辨的消费者来源。

---

## 7. EXE 证据（只读反汇编）

> 地址都是 `data/orig/WarGame3.exe.orig`（SHA-256 `fe70e785…`）的 VA。rd_mod 文档的 EXE hash 是另一个（`5eaa6d…`），其地址不能直接搬。

### 7.1 RTTI / 多继承

- **TD** `0x1ebde98`（name `0x1ebdea0` `.?AVTPathGroupManager@IA@Eugen@@`）；**COL** `0x1baab08`；**CHD** `0x1baab1c`（BaseClassArray `0x1baab2c`）。
- **8 个基类**（BaseClassArray 逐项解码）：`TPathGroupManager → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`，再加第 8 个 **`IExecutor`**（PMD offset `0xc`；它的 COL `0x1b10fb8`）。
- **主 vtable `0x19af29c`**（COL 指针在 `0x19af298`，10 槽）；**副 vtable `0x19af2c8`**（COL 指针在 `0x19af2c4` = `0x1baab6c`，2 槽）。
- RTTI 名表：`re_rtti.txt:7474-7475`（类本身 + `?$TProperty@_NVTPathGroupManager…`）。另有 `TPropertyTraits<refptr<TPathDrawingManager>>` 等模板 RTTI（只说明类型被注册）。

### 7.2 类工厂 / 构造函数

- **类工厂 `0xb48410`**：检查 `[0x2049fb4]`；空则 `0x529250` 分配 **0xac** 字节类对象，`0x54f140(ctor=0xb4a950, name=0x19af3a8, size=0x24, flags=0)` 包装，写 `[0x2049fb4]`。它由注册包装 `0xb4b6e0` 在 `0xb4b6e1` 调用；该包装在注册表 `0x1db52a8`（factory 0xb48410）/`0x1db52ac`（registrar 0xb4b6e0）里，相邻项是 `#115032 TPathDrawingManager`（`0xb48360`/`0xb4b6a0`）。
- **构造函数 `0xb4a950`**：基类 ctor `0x54ec90`；`+0xc` 的次对象 ctor `0x5821e0`；写 vtable `[edi]=0x19af29c`、`[edi+0xc]=0x19af2c8`；把 `[edi+0x14]/[+0x18]/[+0x1c]/[+0x20]` 全清 0。实例大小 **0x24** 与 4 字段偏移吻合（**没有给 ShowDebug 留实例槽**）。
- 析构 `0xb47600`（主 vtable slot 0）与 `0xb4708d`（次 vtable 析构 thunk：`sub ecx,0xc; jmp 0xb47600`）。

### 7.3 字段注册（4 个 NDF + 1 个 NDF 外类属性 `ShowDebug`）

**字段注册 `0xb4ba30`**（由 `0xb4b70d` 以 push 传入，属于 `0xb4b6e0` 包装）：

| 顺序 | 名字串 | builder | 偏移 | 属性 vtable | NDF prop |
|---:|---|---|---:|---|---|
| 1 | `0x1993e00` HelperVisibility | `0xb45aa0(name,0,0x18)` | **+0x18** | `0x19af7f0` → `TPropertyFastAndDumbReadWriteField<refptr<THelperVisibility>>` | 1742 |
| 2 | `0x19af3bc` PathDrawingManager | `0xb45b20(name,0,0x14)` | **+0x14** | `0x19af828` → `TPropertyFastAndDumbReadWriteField<refptr<TPathDrawingManager>>` | 1743 |
| 3 | `0x19af3d0` DistanceScreenSpaceSplitCeil | `0x544860(name,0,0x1c)` | **+0x1c** | `0x194f214` → `TPropertyFastAndDumbReadWriteField<float>` | 1744 |
| 4 | `0x19af3f0` AngleScreenSpaceInDegreesSplitCeil | `0x544860(name,0,0x20)` | **+0x20** | `0x194f214`（同一 float 属性类型） | 1745 |
| 5 | `0x19af414` ShowDebug | 直接构造（见下） | **无** | `0x19af710` → `TProperty<bool, TPathGroupManager>` | 无（NDF 外） |

以上 4 个 NDF 字段都用 `0x5658a0` 加进类属性表；**`ShowDebug` 也加入**了同一张表。

**`ShowDebug`（EXE-only 类属性）**：`0xb4bac1..0xb4bb40`：`0x576fe0` 分配 **0x30 B**；`0x54ec70` 构造（名字 `0x19af414` 'ShowDebug'）；再写 vtable `0x19af710`，把 `+0x10/+0x18/+0x20/+0x28` 清 0，然后置 **`+0x10=4`、`+0x20=4`**；`0x5658a0` 把它加入类属性表。它的 RTTI 是 `.?AV?$TProperty@_NVTPathGroupManager@IA@Eugen@@@RTTI@Eugen@@`（TD `0x1ebdec8`，COL `0x1baab80`）。属性对象 `+0x20` 是 bool 值槽：vtable 里的 `0x57b450` 做 `cmp [ecx+0x20],0; setne al`（getter 语义），`0x57e540` 是 setter（对 kind=4 的路径直接写）。初始化置 4 → **默认 true**。字符串 `'ShowDebug'` 全 EXE 只出现 1 次（`0x19af414`），唯一 dword 引用 `0xb4badc` 就在此注册里。**NDF schema 没有它**：不能用 NDF 编辑器写，也没有找到读它的代码/脚本名。

**属性 vtable 的 RTTI 佐证**：`0x19af7f0` = `TPropertyFastAndDumbReadWriteField<refptr<THelperVisibility>>`（COL 0x1bab000 / RTTI 0x1EBE488）；`0x19af828` = `<refptr<TPathDrawingManager>>`（COL 0x1bab064 / RTTI 0x1EBE4F8）；`0x194f214` = `<M>`（COL 0x1b0e6d0 / RTTI 0x1DEC598）。注意 `#115039.HelperVisibility` 的属性类型是 `<refptr<const THelperVisibility>>`（vtable `0x19af77c`），与本类的非 const 版本有区别。

### 7.4 主/副 vtable 方法：没有自己的行为

主 vtable `0x19af29c` 的 10 槽依次：

```text
0 0xb47600  dtor
1 0x5690b0  （基类默认）
2 0xb4cfe0  GetClass：mov eax,[0x2049fb4]; ret
3 0x557690  4 0x55ab50  5 0x55ac80  6 0x530b30
7 0x5a0f10  jmp 0x55d190（7 字节 thunk，等价于基类默认）
8 0x55d5d0  9 0x563b90
```

除 `GetClass` 外与 `TPathDrawingManager` 的 10 槽逐项相同（`TPathDrawingManager` 的 GetClass 是 `0xb45380` 返回 `[0x2049fa8]`）。**没有一个本类自己的方法**。

副 vtable `0x19af2c8`：`0x4dc620`（只有 `ret`，空操作）、`0xb4708d`（`sub ecx,0xc; jmp 0xb47600`，析构 thunk）。`IExecutor` 这个额外基类没有带来看得见的执行行为。

### 7.5 属性/读点扫描：没有找到消费者

- `[0x2049fb4]`（本类类对象）的 dword 引用共 **8** 处：`0xb46d37`（对象销毁 helper）、`0xb4769e`（dtor 的 `operator delete` 分支）、`0xb48442`/`0xb4848b`/`0xb484a1`（工厂）、`0xb4a977`（ctor）、`0xb4ba59`（字段注册）、`0xb4cfe1`（`GetClass` 0xb4cfe0）。
- 类主 vtable `0x19af29c` 只被 `0xb47629`（dtor）/`0xb4a9a7`（ctor）引用；副 vtable `0x19af2c8` 只被 `0xb47630`/`0xb4a9b0`（ctor）引用。
- 字段名字符串：`0x19af3bc`（PathDrawingManager）在 `0xb4ba7b` 与 `0xbb971d`（TWorldInterface 的注册）两处；`0x19af3d0` 只在 `0xb4ba94`；`0x19af3f0` 只在 `0xb4baad`；`'ShowDebug'` 只在 `0xb4badc`；类名 `0x19af3a8` 只在 `0xb48474`。
- **没有脚本名**：全 EXE 搜 `PathGroup` 只有 3 处（类名 `0x19af3a8` + RTTI 字符串 `0x1ebdea4`/`0x1ebdee3`）；没有 `_world.TPathGroupManager` / `PathGroupManager` 之类的 Python 绑定名。相邻字符串里只有 `_world.TPathDrawingManager`（`0x19a350c`）、`_world.TPathDrawer`（`0x19a3528`）、`WorldInterfacePathDrawingManager`（`0x1db3994`）。
- **浮点常量**：0x3D99999A（0.075f）在 EXE 出现 **0 次**；0x42100000（36.0f）出现 22 次（多为通用角度值）。
- 结论只到「没有找到」：可能存在看不到的按类/属性名的泛型反射读取，或运行时另建单例；不能仅凭静态缺失断言它一定是死的（T-PGM-05 可给第一手证据）。

### 7.6 EXPR / IMPR / 版本对照

- 只读解析 EXPR/IMPR 树（格式与 WRG-Patcher ReferenceTree 一致：节点 `u32 token/u32 slot/u32 childCount`，子偏移相对 node+12）：
  - **EXPR**：15,874 个绑定；`#115102` **没有**；`#115030` = `$/GFX/Everything/WorldInterface`；`#18559` = `$/GFX/Everything/HelperVisibility`；`#115029` = `$/GFX/Everything/World_Constante`；`#115032`、`#115039` 同样没有。
  - **IMPR**：328 个 slot；逐路径搜索没有 `PathGroup` 相关。
- **pre-restore 对照**：`archive/builds/pre-restore/everything_live.ndfbin`（1,578,005 B）里 `TPathGroupManager` 同样 1 实例 `#115102`、class 314、top=True，4 字段**完全相同**（0.075/36.0、→#18559、→#115032），0 条入边 → 不是本轮改坏的个别现象。
- **旧审计**：`archive/shelved/bigmek_data/schema/component_audit.json:7197`（count=1、sample 115102、prop_count=4、missing_props=4）与 `49131-49230`（Distance 范围 0.075、Angle 36.0、documented=false）；`archive/shelved/projects/editor/zh_labels.json:1710` 的「群组管理器」只是直译标签。

---

## 8. 怎么用 / 怎么改

### 8.1 看

```powershell
python core\ndf_explore.py object 115102 --depth 2
python core\ndf_explore.py class-objs TPathGroupManager
python core\ndf_explore.py refs 115102          # 只有出边，没有入边
```

只能按 id `115102` 或类名 `TPathGroupManager` 找：无 `ClassNameForDebug`、无 `_ShortDatabaseName`，`data/editor/project.json` 0 命中，`/unit` 对象页不可达，`T-34-85M #19914` 的 BFS 295 没有它。

### 8.2 第一步：确认它到底有没有被用（T-PGM-05）

全库 0 入边、无 EXPR、EXE 无读点 → 不要一上来就“调参看画面”。在实验副本上把 4 个字段全都改成显眼值（例如 `Distance=10.0`、`Angle=179.0`、`PathDrawingManager→颜色改红的 clone`、`HelperVisibility→换相机的 clone`），与未改版逐帧对照，场景覆盖：多选单位移动/攻击命令、右键路径、选择反馈、生产反馈、AI 对局、回放、3D helper 标签。**没有任何变化**就说明本对象大概率没有被消费（或只在未覆盖的模式/平台）；有变化才能进入下一步调参。

### 8.3 改阈值（如果确认它被用）

| 想试 | 字段 | 原值 | 建议单变量 |
|---|---|---|---|
| 距离拆分阈值 | `DistanceScreenSpaceSplitCeil` | 0.075 | 0.03 / 0.15 / 0.5（Float32 直接写小数；别写像素/米） |
| 角度拆分阈值 | `AngleScreenSpaceInDegreesSplitCeil` | 36.0 | 5 / 10 / 90（单位度；不要写弧度 0.628） |

每轮只改一个字段并保留原值做对照（T-PGM-01/02）；同时记录「阈值变大/变小，拆分变多/变少」来判断 SplitCeil 的方向。负值/极值先假定无夹紧、只在实验副本试。

### 8.4 改两个指针（共享 → 先 clone）

- `PathDrawingManager`：clone `#115032`（**连同** `PathDrawerBank['direct_path_order']` 的 descriptor 链：`#115039`→`#115045/#115046/#115048`，及必要时 `#18548/#18550/#18551/#18559`），只把本字段指到新 manager；保留 `TWorldInterface #115030` 指原 `#115032` 作对照（T-PGM-03）。
- `HelperVisibility`：clone `#18559`（只 3 个 import），按需只改 clone 的 import 目标（注意 E-001：World/Camera/RangeList 是三种不同的原生类型，别把 `CameraPrincipale` 放进 World 等）；只把本字段指到 clone（T-PGM-04）。
- **`#115102` 本身没有入边**：clone 它没有任何引用者可以改指（也没有 EXPR 名字）→ 不要指望「clone manager 再重接」这种正常隔离路线；改原对象=全局唯一。如果哪天真找到运行时消费者，也只能改全局。

### 8.5 想改什么 → 动哪里

| 目标 | 去哪 |
|---|---|
| 屏幕空间的距离拆分阈值 | 本类 `DistanceScreenSpaceSplitCeil`（若本类真被消费）；推测原值 0.075 |
| 屏幕空间的角度拆分阈值 | 本类 `AngleScreenSpaceInDegreesSplitCeil`（36.0°） |
| 路径线条的颜色/宽度/箭头/材质/曲率 | **不要在本类**：`#115046 TGfxDescriptorPath`（经 `#115032.PathDrawerBank['direct_path_order']→#115039.GfxPath`） |
| 直连校验路径的淡入/停留/淡出/不透明度/近远裁剪 | `#115039 TDynamicPathDrawerDescriptor` |
| helper 的相机/可见范围/世界 | `#18559 THelperVisibility` 的 3 个 IMPR（先 clone） |
| 某一单条路径的尺寸缩放/可见性 | `#18551 TPathAndArrowSizeMultiplierHelper` / `#18559`（先 clone） |
| 是否要多画一条自己的路径 | `#115032.PathDrawerBank` 追加（rd_mod 做法），与本类无关 |
| 开关/调试 | EXE-only 类属性 `ShowDebug`（NDF 不能写，T-PGM-06） |

---

## 9. 坑

1. **不是单位模块**：没有 `ControllerName` / `InitStage` / `_ShortDatabaseName` / `ClassNameForDebug`，不进 `Modules`；T-34-85M `#19914` 的 295 对象 BFS 不含它。别在 `/unit` 找；只能按 id 115102。
2. **是孤立根，不是普通子对象**：**0 入边**（126,019 对象 / 385,765 条 OREF 里没有一条指向它）、无 EXPR 导出、无 PathGroup IMPR。没有引用者可以改指 clone；克隆 `#115102` 只会得到没有名字的孤儿。改它就改全局唯一（前提是有人读）。
3. **本轮没找到消费者**：EXE 里对类对象 / vtable / 字段名的引用全是类注册、工厂、ctor、dtor、GetClass；无脚本名。它可能是未被使用的遗留/占位根，也可能是隐式反射读取。**不要在没有 T-PGM-05 的情况下断言“把 0.075 调大画面就会怎样”**。
4. **NDF 严格 schema 只有 4 字段**（没有开关/数组/颜色/时长/其它系数）；`top=True` 也不代表“正在用”（全库 30,258 个 top 里 5,450 个也是 0 入边）。不要发明属性。
5. **`ShowDebug` 不是 NDF 字段**：它是 EXE 注册的第 5 个类属性（`TProperty<bool, TPathGroupManager>`，vtable 0x19af710，默认 +0x20=4=真），不是实例成员（实例大小 0x24 只有 4 个 NDF 字段的位置）。不能通过 NDF 写；没有找到读它的代码/脚本名。
6. **共享下游不能就地改**：`#115032` 还被 `TWorldInterface #115030` 指着（2 入边）；`#18559` 5 条直接入边；更深 `#18548/#18550/#18551/#18559` 入度 47/15/17/5。改它们会波及直连校验路径、射程圈、3D 标签、世界界面。要隔离就 clone 整条链（§8.4）。
7. **E-001 勘误**：#18559 的 `World/Camera/RangeList` 旧 `TRAN[0] $` / `TRAN[3] DefaultWorld` / `TRAN[53] UILayer_3D_Label` 是误读。真实 IMPR：`IMPR[0] $/M3D/Scene/DefaultWorld`、`IMPR[3] $/M3D/Scene/CameraPrincipale`、`IMPR[53] $/GFX/Visibility/AllRanges`。本类 4 字段本身没有 import，不受影响；一旦写 #18559 就要按 IMPR 改。
8. **单位/语义**：Angle 名字里写了 `InDegrees` → 写 36.0（度），不要写 0.628（弧度会被当 0.628°）。Distance 0.075 最像归一化屏幕距离（7.5%），不是像素/世界米。两者谁是“上限”、`Split` 是拆还是合、彼此 AND/OR 都未证。
9. **EXE 里没有 0.075 常量**（0x3D99999A 0 次；36.0f 22 次是通用角度）→ 没有硬编码默认值可交叉定位算法。改后无效果时先区分「值没被读」与「场景没触发」。
10. **多继承的 IExecutor 是空壳**：副 vtable 第一个槽 `0x4dc620` 只有一条 `ret`，第二个槽是析构 thunk；主 vtable 也没有 override 业务方法。名字里的 Manager 不能理解成“每帧运行的 manager”。
11. **近名混淆**：`TPathDrawingManager #115032`（命名绘图模板注册表）、`TPathAndArrowSizeMultiplierHelper #18551`、`TGfxDescriptorPorteurGroupHelper`（载具组 helper）、`TGroupModuleDescriptor/TGroupableUnitModuleDescriptor`（单位编组模块）、`THelperVisibility #18559`。本类的独有标志是两个 `SplitCeil`。
12. **不能因闭包含 `direct_path_order` 就断言本类管直连校验路径**：闭包只是两个共享指针的可达性；`#115032` 的消费还可能是 `TWorldInterface #115030` 那一支（T-PDM-05 未跑）。
13. **zh 标签只是标签**：bigmek `zh_labels.json` 的“群组管理器”、schema_reference 的“角度屏幕间距degrees拆分ceil”都是直译/自动直译，不是算法语义。
14. **版本**：本档的 EXE 地址不能用于 rd_mod 的另一个 EXE hash；rd_mod 只提 `TPathDrawingManager/PathDrawerBank`（fpv.md 等），**没有** `TPathGroupManager` 任何说明。
15. **未实测**：所有 tests 都是 `not_run`；子 Agent 没有启动游戏、没有改 NDF。任何照本档做的改动都先在独立副本、单变量、备份。

---

## 10. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | what | result |
|---|---|---|
| **T-PGM-01** | 先建立原版基线（多选单位/单位下移动与攻击命令、固定镜头）。再分别：只把 `#115102.DistanceScreenSpaceSplitCeil` 0.075→0.15；只把 `AngleScreenSpaceInDegreesSplitCeil` 36.0→10.0。每次截图对比路径/箭头的分组与拆分位置。 | not_run。画面随阈值变 → 字段被消费；完全不变 → 值未被读或场景没触发（先 T-PGM-05）。 |
| **T-PGM-02** | 分别单变量试极值：Distance=0.0/0.5/2.0/−1.0；Angle=0/5/90/180/−10。触发同一场景，记录画面、日志、崩溃。 | not_run。若单调影响拆分 → 可确认方向；全不变 → 很可能未消费；崩溃 → 无夹紧。 |
| **T-PGM-03** | clone `#115032`（连带 clone `PathDrawerBank['direct_path_order']` 的 descriptor 链）→ 改 clone 的 `#115046.Color` 为高对比色，只把 `#115102.PathDrawingManager` 指到 clone（`#115030` 指原 `#115032` 作对照）。触发路径组画面。 | not_run。只有“路径组”变色 → 字段被消费，两支可分；全变/全不变 → 未读/共享缓存。 |
| **T-PGM-04** | clone `#18559` 为 hv_pg（按 IMPR 正确语义 clone；改一个有效候选），只把 `#115102.HelperVisibility` 指到 hv_pg。触发路径组场景，同时看 3D 标签对照。 | not_run。只有路径组显示变化 → 本字段被读；全不变 → 未消费；崩溃 → import 类型不对。 |
| **T-PGM-05** | A) 4 字段全改极端值（Distance=10.0、Angle=179.0、PathDrawingManager→红 clone、HelperVisibility→换 camera 的 clone）；B) 从 TOPO 去掉 `#115102`（或 top=False）。与基线逐帧对照，覆盖多选命令、选择/生产反馈、AI、回放、3D 标签。 | not_run。全部无变化 → 很可能没有消费者；有变化 → 记下具体场景。删对象报错只能证明加载器按 TOPO 实例化。 |
| **T-PGM-06** | 仅规格，NDF 通道不可执行：若有脚本/反射/二进制补丁，找到类属性 ShowDebug（vtable 0x19af710，值槽 +0x20 默认 4=真），改 0 后触发路径组场景。 | not_run。NDF 严格 schema 没这个字段；NDF 编辑器写会失败/被忽略。 |

---

## 11. 不确定项

1. **谁读它？** 0 入边、无 EXPR、EXE 无消费读点、无脚本名。是彻底未使用的遗留/占位根，还是被某个看不到的通用反射（按类/按属性名/按对象 id）读取？T-PGM-05 只能给“改它有没有变化”的第一手证据，静态仍可能漏泛型读取。
2. **两个 SplitCeil 的精确语义**：0.075 是屏宽/屏高/NDC 哪一维的比例？36° 量相邻线段转角、起终点方向差还是两组路径朝向？先转弧度吗？`Ceil` 是 `>` 还是 `<`？距离与角度是 AND 还是 OR？是否叠加世界距离/裁剪/可见性？全无静态证据。
3. **对应玩法/UI 场景**：是成组命令路径合并/分支、同一条长路径按屏幕空间拆段、还是 AI/debug 路径显示？在哪些模式、镜头缩放、选中状态下触发？
4. **ShowDebug**：由谁读、控制什么？有没有编辑器/控制台入口？它不在 NDF，是否意味着默认一直 true？它的存在是否暗示一个 debug 路径组显示（正式版未必打开）？
5. **IExecutor 基类**：为什么多继承 IExecutor（次基类偏移 0xc）却副 vtable 首槽只有 `ret`、第二槽只是析构 thunk？历史遗留空接口还是任务占位？主 vtable 没有任何 override 业务方法。
6. **既然没消费者，为什么要第二个指向 #115032 的根指针？** 是否旧版本（或 DLC/其它 Eugen 作品）曾有 TPathGroupManager 的消费者，后来代码删掉但数据根/字段留着？
7. **阈值是否曾硬编码**：本 EXE 0.075f 0 次、36.0f 22 次（通用值），无硬编码可对照。若有旧版 EXE，可对比这两个常量来验证历史。
8. **运行时是否真的实例化**（top 对象是否全部实例化）、实例由谁持有？是否有没被静态引用的全局指针（按 NDF 对象 id/类索引查表）？没看到 `TSingleton<TPathGroupManager>` 之类 RTTI。
9. **E-001 后的 #18559 语义**：World/Camera/RangeList 已修正为 `$/M3D/Scene/DefaultWorld`、`$/M3D/Scene/CameraPrincipale`、`$/GFX/Visibility/AllRanges`；旧 THelperVisibility 档的 5 个消费者（含本类）结论是否要随之重估？`RangeList=AllRanges` 对路径组可见性具体怎么过滤？
10. **改后的全局副作用**：本类没有入边；若宿有隐藏消费者，改它就是对所有对局全局生效。会不会多人不同步/存档问题？未测。
11. **删 #115102（从 OBJE/TOPO）会怎样**：加载器是否按 TOPO 实例化所有 top 对象，还是只实例化被引用/导出的？删除报不报错可反推加载器是否在意它。
12. **数值来源**：0.075 与 36.0 是否是欧根其它游戏/其它表里同一『路径组拆分』算法的常见值？本地只有这一份；社区（支持站、rd_mod、网络）查不到这两个字段名，无法对照。
13. **未扫到的包**：本轮只扫 `everything.ndfbin` 与 pre-restore 对照、仓库里的 EXE；其它构建/热更层/原始 VFS 未全扫。解析显示无 EXPR，按路径被别的包引用的可能性低，但未穷举。

---

## 12. 来源

- `docs/modules/DEEP_PLAN.md` §2–§3（深度档案字段标准；key_fields 覆盖全部声明属性；tests 只写规格、子 Agent 不启动游戏）。
- `data/reports/schema_reference.json` → `TPathGroupManager`（objects=1；4 props：HelperVisibility/ObjectReference、PathDrawingManager/ObjectReference、DistanceScreenSpaceSplitCeil/Float32、AngleScreenSpaceInDegreesSplitCeil/Float32；used=total=1、fill=1.0；samples `#18559/#115032/0.07500000298023224/36.0`；meaning_source `auto-partial`；unknown_tokens degrees/ceil/drawing）。
- `data/schema/unit_schema/class_schema_all.json:9652-9681`（objects=1 / property_count=4 / 4 属性各 occurrences=1）。
- `docs/UNIT_SCHEMA.md:602`（`TPathGroupManager | 1 | 4 | AngleScreenSpaceInDegreesSplitCeil, DistanceScreenSpaceSplitCeil, HelperVisibility, PathDrawingManager`）。
- `docs/NDF_DATA_GRAMMAR.md` §0/§1.2/§1.3（126,019 对象 / 375 类；ObjectReference/Float32；严格 schema 无继承；稀疏实例）。
- `docs/modules/DEEP_ERRATA.md` E-001/E-004（0x09+0xAAAAAAAA 是 IMPR import，不是 TRAN 下标；#18559 的 World/Camera/RangeList 旧名须按 IMPR 重解；本档已用 IMPR[0]/[3]/[53] 修正）。
- `docs/modules/03-visual.md`（旧浅层文档；grep `TPathGroupManager|PathGroup|ShowDebug|SplitCeil|PathDrawingManager|HelperVisibility` 均 0 命中，无本类条目）。
- `data/modules/deep/TPathDrawingManager.json` / `docs/modules/deep/TPathDrawingManager.md`（#115032：1 字段 PathDrawerBank，唯一 entry `'direct_path_order'`→#115039；2 条入边 #115030.PathDrawingManager + #115102.PathDrawingManager；#115102 4 字段值；ShowDebug 留给本档；T-PDM-05 未跑）。
- `data/modules/deep/THelperVisibility.json` / `docs/modules/deep/THelperVisibility.md`（#18559 3 字段、入度 5，直接入边含 #115102；文末 `lead_errata_2026_12_22` 的 E-001 提醒）。
- `data/modules/deep/TDynamicPathDrawerDescriptor.json` / `.md`、`TGfxDescriptorPath.json` / `.md`、`TPathStateDescriptorStraight.json` / `.md`、`TPathAndArrowSizeMultiplierHelper.json` / `.md`、`TGFxInstanceDirectRenderHandler.json` / `.md`、`TResourceTexture.json` / `.md`、`TViewVariantDescriptor.json` / `.md`（#115039→… 闭包；共享入度 47/15/17/5 的原始记录）。
- `data/modules/deep/TFeedbackTextManager.json` / `.md`、`TCurrentSelectionFeedbackManager.json`（同类全局顶层 manager 深档样板：通常有 1 条入边来自 TWorldInterface；对比本类连入边都没有）。
- `archive/shelved/reverse_engineering/re_rtti.txt:7474-7475`（类 RTTI 与 `TProperty<bool,TPathGroupManager>`）；`re_xrefs.pkl`（0xb48410 的调用者 0xb4b6e1、0xb4ba30 作为 0xb4b70d 的 push 参数等）。
- `archive/shelved/bigmek_data/schema/component_audit.json:7197-7213`、`49131-49230`（旧审计 count=1 / sample 115102 / prop_count=4；Distance 0.075、Angle 36.0；documented_props=0）；`archive/shelved/projects/editor/zh_labels.json:983-984,1710`（属性直译与「群组管理器」标签）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` 等参数文档（grep `PathGroupManager|PathDrawingManager|HelperVisibility|ShowDebug|SplitCeil|ScreenSpace` 均 0 命中）。
- `archive/research/rd_mod-src/development/docs/*.md` 与源码（grep 到 TPathDrawingManager/PathDrawerBank/`direct_path_order` 的 fpv.md:305,315,323,328、native_link.h、build_data.py；**PathGroupManager/SplitCeil/ShowDebug 0 命中**；rd_mod 的 EXE hash 与本 EXE 不同）。
- `data/orig/WarGame3.exe.orig` 只读 PE32 + capstone 反汇编（SHA-256 `fe70e785…`：RTTI 0x1ebde98 / COL 0x1baab08、vtable 0x19af29c / 0x19af2c8、工厂 0xb48410、ctor 0xb4a950、字段注册 0xb4ba30、ShowDebug 注册段 0xb4bac1..0xb4bb40、属性 vtable 0x19af7f0 / 0x19af828 / 0x194f214 / 0x19af710、引用扫描与浮点常量扫描）。
- `data/ndf/everything.ndfbin` 只读全量重算（SHA-256 `6b829a65…`；对象 / 引用 / 闭包 / EXPR 15,874 绑定 / IMPR 328 slot）；`archive/builds/pre-restore/everything_live.ndfbin` 对照（#115102 同 4 值、同 0 入边）。
- `data/reports/schema_classes.json`（375 类名单，仅 1 个 TPathGroupManager）、`data/modules/deep_state.json`（title「路径组管理器」、count 1）、`data/editor/project.json`（0 命中）、`core/deep_clone.py:19-32`（CLONE_CLASSES 不含本类）。
- `web_search` 2026-12-22：`"TPathGroupManager" Wargame` / `"DistanceScreenSpaceSplitCeil"` / `"AngleScreenSpaceInDegreesSplitCeil"` / `"ShowDebug" "TPathGroupManager"` / `"PathGroupManager" Eugen` / `Act of Aggression "PathGroupManager"` —— 无相关技术命中（只有同名无关页面，不采信）；grep.app 被 Vercel 429 拦截。**查过但无结果**。
