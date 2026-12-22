# TPathStateDescriptorStraight · 直线路径状态描述符

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-pathstraight` · 状态 **needs_test** · 置信度 **确定**
> （类 / 实例 / 属性 / 引用 / 闭包 / RTTI / 字段注册 / 运行时调用链均为只读重算与 capstone 反汇编；`GradientLength` 的单位与实机画面未验证。）
>
> 机器可读版：[TPathStateDescriptorStraight.json](../../../data/modules/deep/TPathStateDescriptorStraight.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类 / 1,996 property 声明）+ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）。本轮只读解析，未改 NDF、未启动游戏。
>
> 任务：tree `tree-e9f89db125b1e7f9` · task `deep-375`（按 lead 消息派工）；本轮 5 个实验规格全部 `not_run`。

## 0. 一句话

**TPathStateDescriptorStraight 是动态绘线的「直线状态」描述符**：全库唯一实例 `#115045`，只有 1 个 `Float32 GradientLength = 1000.0`，只被 `TDynamicPathDrawerDescriptor #115039.PathStateDescriptor` 引用。运行时 `TDynamicPathDrawer` 把该指针存在 `+0x10`；绘制 `0xb493f0` 经 `vtable+0x28` 调到 Straight 的 `0xb48ce0`，它读 `[this+0xc]`，把**两端 Float3 + GradientLength** 填进 `TPathShapeCommandLine`（`0x28 B`）并返回给绘制命令列表。**不是模块、不是单位子对象，全部单位链都到不了。**

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TPathStateDescriptorStraight`，class_id **308**（NDF classes 索引） |
| 实例 | **1**：`#115045` |
| 声明属性 | **1** 个：`GradientLength`（NDF PROP id 1697） |
| 填充 | **1/1**（100%），唯一值 **1000.0**（float32 bits `0x447A0000`） |
| 属性数分布 | 1 属性 ×1（无其它形态） |
| 入边 / 出边 | **1 / 0**（唯一入边：`#115039 TDynamicPathDrawerDescriptor.PathStateDescriptor`） |
| 正向闭包（含自身） | **1** 个对象（无 ObjectReference 出边） |
| 反向闭包（含自身） | **5** 个对象 / 5 类，最大深度 3，内部边 4，根 2 个（`#115030`、`#115102`） |
| `top` | **False** |
| 名字 | 无 `ClassNameForDebug`、无 `_ShortDatabaseName`；只能按 id 找 |
| parser 对象偏移（解压后数据流） | `17383926`（不是文件偏移）；id 邻域 `#115039 → #115045 → #115046 → #115048` |
| 单位 / T-34 | **0**：T-34-85M `#19914` BFS（含自身）295 个对象不含；反向闭包无任何单位 / 模块类 |
| `/unit` / 工程导入 | `data/editor/project.json` 无 `115045`；`core/deep_clone.py` 的 CLONE_CLASSES 13 类不含任何路径类 |
| EXE 运行时 | `TPathStateDescriptorStraight` vtable **0x19af150**（slot +0x28 = `0xb48ce0`）；对象 **0x10 B**；缺省 GradientLength = **0.0**（构造清零） |
| 运行时产物 | `TPathShapeCommandLine`（0x28 B，vtable 0x1993e48，构造 0x991250）：+0xc..+0x20 两端点，+0x24 = GradientLength |
| 定位 | 全局视觉 / 路径描述符，非模块、不进 Modules、不承载玩法数值 |

## 2. 它做什么：schema → 运行时 → 几何

### 2.1 在数据里的位置

```text
TWorldInterface #115030 (top=True, 0 入边, 17 字段)
  └─ PathDrawingManager → TPathDrawingManager #115032 (top=True, 仅 PathDrawerBank 1 字段)
       └─ PathDrawerBank: MapList { 'direct_path_order' -> TDynamicPathDrawerDescriptor #115039 }

TPathGroupManager #115102 (top=True, 0 入边, 4 字段)
  └─ PathDrawingManager → 同一个 TPathDrawingManager #115032      （第 2 条入边）

TDynamicPathDrawerDescriptor #115039 (top=False, 9 字段)
  ├─ PathStateDescriptor → TPathStateDescriptorStraight #115045 { GradientLength = 1000.0 }   ← 本类
  ├─ GfxPath             → TGfxDescriptorPath #115046
  ├─ HelperVisibility    → THelperVisibility #18559
  ├─ NearClipOffset=2250.0, FarClipOffset=4000.0, Opacity=0.5
  └─ GrowingDuration=0.10000000149011612, WaitingDuration=0.5, FadingOffDuration=0.10000000149011612
```

- `#115045` 是 `#115039` 的 `PathStateDescriptor` 的**唯一目标**；`#115039` 的唯一入边是 `#115032.PathDrawerBank['direct_path_order']`（MapList 的 value，不是普通字段）。
- `#115032` 被**两条根**共享：`TWorldInterface #115030.PathDrawingManager` 与 `TPathGroupManager #115102.PathDrawingManager`。
- 本类没有任何坐标 / 路径点 / 波形 / 颜色字段；路径的**两个端点 Float3 由运行时调用方**（`0xa598b0` 组装的 Params）传入。

### 2.2 运行时怎么被用（EXE 只读反汇编，地址为本 EXE VA）

1. **创建**：`TPathDrawingManager` 的 wrapper `0xb48a10` 按名字查 `PathDrawerBank`（`0xb494d0`）→ `0xb48a40` 对描述符做 `vtable+0x28` 虚调用（`#115039` 是 `0xb48990`）→ 分配 0x5c B、调运行时构造 `0xb46230` 建 `TDynamicPathDrawer`。构造里 `0xb46337 mov eax,[esi+0xc]` → `0xb46342 mov [edi+0x10],eax`：把描述符 `+0x0c` 的 **PathStateDescriptor 指针存到 runtime +0x10**（`esi` = 描述符，`edi` = 运行时对象）。
2. **绘制**：`TDynamicPathDrawer` 的绘制函数 `0xb493f0` 在 `0xb49413 mov ecx,[edi+0x10]` 取出状态描述符；`0xb49416 mov eax,[ecx]`、`0xb49418 mov edx,[eax+0x28]`；`0xb4941B lea eax,[edi+0x18]`、`0xb4941F lea eax,[edi+0x3c]` 把**两个端点 Float3** 的地址 push；`0xb49423 call edx` → 对 Straight 调到 **`0xb48ce0`**。返回的指针写进 `[edi+0x30]` 的数组（数量 `[edi+0x34]`）。**没有空检查：把 PathStateDescriptor 置空会空指针崩。**
3. **Straight 的实现 `0xb48ce0`**：`0xb48d09 push 0x28` → `0xb48d0b call 0x993660`（分配 0x28 B）；`0xb48d29 movss xmm0,[edi+0xc]`（本类的 `GradientLength`）；把 `[ebp+8]` / `[ebp+0xc]` 两 Float3 与 xmm0 组装后 `0xb48d60 call 0x991250` → 返回新建的对象（`esi`）。
4. **产物 `TPathShapeCommandLine`**：`0x991250` 写 vtable `0x1993e48`、`[ecx+4]=0`，从参数取 7 个 float 存到 `+0xc..+0x24`：**+0xc..+0x14 端点1 xyz、+0x18..+0x20 端点2 xyz、+0x24 = GradientLength**。RTTI：`TPathShapeCommandLine`（TD 0x1e96c5c）→ 父类 `IPathShapeCommand`；3 个虚方法 `0x997600 / 0x9946e0 / 0x997a90`。
5. **GradientLength 的消费**：`TPathShapeCommandLine` 的 vtable slot2 = `0x997a90`：先用 `+0xc..+0x20` 两点算长度（`0x997b07..0x997b34`），调 `0x99bed0`（尺寸倍率）与 `0x969c30`（箭头长度上限系数），随后 **`0x997c22 movss xmm2,[esi+0x24]`** 读 GradientLength，再 `mulss xmm2,xmm6` / `divss xmm2,xmm5`（与路径长度）参与分段 / 步进计算。也就是说它**确实进入几何 / 分段计算**，不是只读注释。

> 一句话的边界：`GradientLength` 是从 `TPathStateDescriptorStraight +0xc` 拷进 `TPathShapeCommandLine +0x24` 的 float。它是「渐变长度」还是「沿线分段步长」、单位是什么，静态只能看到它参与路径长度相关的分段计算，**视觉结论未实测**（见 §9）。

### 2.3 它不是什么

- 不是 `TGfxDescriptorPath` 那种视觉样式：颜色 / 线宽 / 箭头 / 曲率 / 纹理 / 渲染层在 `#115039.GfxPath → #115046`；
- 不是 `TDynamicPathDrawerDescriptor`：生长 / 等待 / 淡出时长、整体透明度、近远裁剪在 `#115039` 的字段里；
- 没有路径点 / Timeline / 几何列表字段：本类只有 1 个 Float32；端点由运行时传入。
- 不是单位模块：无 ControllerName / InitStage / `_ShortDatabaseName`。

## 3. 声明属性逐项（1 个；schema 为准）

```text
#115045 TPathStateDescriptorStraight  (top=False, 1 properties set)
    GradientLength   Float32   1000.0        prop_id 1697, runtime +0x0c
```

| # | 属性 | 类型 | EXE 偏移 | 唯一值 | 含义 / 改法 |
|---:|---|---|---|---|---|
| 1 | `GradientLength` | `Float32`（NDF type 0x05） | `+0x0c`（4 B；由**基类** TPathStateDescriptor 声明，Straight 继承） | `1000.0` | 字面「渐变长度」。`0xb48ce0` 读 `[this+0xc]`，与两端 Float3 一起填进 `TPathShapeCommandLine`（+0x24）；`0x997a90` 再读它参与长度 / 分段计算。改：clone `#115045` → set `GradientLength`（Float32）→ 重接 `#115039.PathStateDescriptor`。单位 / 0 / 负值行为未测（T-PSS-01..03）。 |

### 3.1 字段的声明位置（容易误读）

- EXE 的字段注册函数 **`0xb4bb70`** 把 `GradientLength` 注册到 **基类 TPathStateDescriptor** 的类对象 `[0x2049f90]`：`push 0xc; push 0; push 0x19af438`（串 `GradientLength`）→ `call 0x544860` → `call 0x5658a0`；偏移 `+0xc`。
- `TPathStateDescriptorStraight` 的 RTTI 继承链 = `TPathStateDescriptorStraight → TPathStateDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`（8 层，CHD 0x1baa898 的 8 项）。
- **NDF 没有继承**：属性被扁平声明在 `TPathStateDescriptorStraight` 上，`schema_reference.json` 的该条目只列 `GradientLength`。`data/schema/unit_schema/class_schema_all.json`：`objects=1, property_count=1`。
- 全库只有本类有 `GradientLength`（schema_reference 全 props 扫描）；properties 表里名为 `GradientLength` 的声明也只有 1 条（pid 1697，class 308）。
- 构造 **`0xb4ab90`**（Straight）：分配 0x10 B → 调基类构造 `0xb4aa00` → `mov [esi+0xc],0` → 写 vtable `0x19af150`。基类构造 `0xb4aa00` 也写 vtable `0x19af120` 并把 `+0xc` 清零。两个构造都**不**调用字段注册；缺省值 = **0.0**。
- `GradientLength` 在 state 对象是 `+0xc`；在运行时 `TPathShapeCommandLine` 是 `+0x24`。**别用 +0x24 反推 NDF 偏移。**

## 4. 引用关系

### 4.1 出边（0 条）

- 没有 ObjectReference 出边；只有 1 个 Float32 标量。没有 List / MapList / Map / Vector / Blob 字段。
- 正向闭包（含自身）= 1 个对象（`#115045` 自己）。

### 4.2 入边（1 条）与上游链

| 目标 | 入边数 | 源对象.字段 | 备注 |
|---|---:|---|---|
| `#115045` | **1** | `TDynamicPathDrawerDescriptor #115039.PathStateDescriptor`（ObjectReference，value=(115045,308)；prop id 1686） | 该字段 EXE 类型 `TPropertyFastAndDumbReadWriteField<refptr<const TPathStateDescriptor>>`（属性 vtable 0x19af748，偏移 +0x0c） |

- `#115039`：全库唯一，`top=False`，9 字段，入度 1（`#115032.PathDrawerBank['direct_path_order']`）。字段值：`PathStateDescriptor→#115045`、`GfxPath→#115046`、`HelperVisibility→#18559`、`NearClipOffset=2250.0`、`FarClipOffset=4000.0`、`Opacity=0.5`、`GrowingDuration=0.10000000149011612`、`WaitingDuration=0.5`、`FadingOffDuration=0.10000000149011612`。
- `#115032 TPathDrawingManager`：`top=True`，仅 `PathDrawerBank` 1 字段，1 entry：key `direct_path_order` → `#115039`；入度 2（`#115030`、`#115102`）。
- 全库 126,019 对象扫描（含 List / MapList / Map 的 key 与 value）只有上述这 1 条引用指向 `#115045`。

### 4.3 闭包与可达性（只读 BFS）

| 项 | 结果 |
|---|---|
| 反向闭包（含自身） | **5 个对象**：`#115045 TPathStateDescriptorStraight`、`#115039 TDynamicPathDrawerDescriptor`、`#115032 TPathDrawingManager`、`#115030 TWorldInterface`、`#115102 TPathGroupManager` |
| 深度直方图 | `{0:1, 1:1, 2:1, 3:2}`；内部边 4；闭包内入度 0 根：`#115030`、`#115102` |
| 根的 BFS（含自身） | `TWorldInterface #115030` = **18,364**（含 #115045，距离 3）；`TPathGroupManager #115102` = **10**（含，距离 3） |
| 不可达的根 | `TBaseUniteConstantes #18529`（41）、`TGamePhaseManagerDescriptor #18571`（61）均不含 |
| 单位 | T-34-85M `#19914` 的 295 对象 BFS **不含**；反向闭包无单位 / 模块类 → 全部单位链都到不了 |
| 工程 | `data/editor/project.json` 无 `115045`；`core/deep_clone.py` CLONE_CLASSES 13 类无路径类 |

### 4.4 共享

- **`#115045` 对象级不共享**：入度 1，只被 `#115039.PathStateDescriptor` 引用；就地改它只影响 `direct_path_order` 这一条动态路径（推断）。
- `#115039` 自身入度 1，也私有；但它的父 `#115032` **被 2 条根共享**（`#115030`、`#115102`）——动 `#115032.PathDrawerBank` 会同时影响两者。
- `#115039` 的其它引用是共享件：`#18559 THelperVisibility` 入度 5；`#115046` 下游 `#18548` 47 入边、`#18550` 15 入边、`#18551` 17 入边。本类不碰它们。
- **rd_mod 的坑**：datalink 构建只 clone `#115039` 与 `#115046`，**没有 clone `#115045`** → clone 的 drawer 的 `PathStateDescriptor` 仍指原 `#115045`。要隔离自己的 GradientLength，必须像 FPV 那样显式 clone `#115045` 再重接。

## 5. 典型样本链（唯一实例）

```text
[direct_path_order 直连校验路径 · 唯一]
TWorldInterface #115030 (17 字段, top, 0 入边)
  └─ PathDrawingManager → TPathDrawingManager #115032 (PathDrawerBank 1 entry)
       └─ 'direct_path_order' → TDynamicPathDrawerDescriptor #115039 (top=False, 9 字段)
            ├─ PathStateDescriptor → TPathStateDescriptorStraight #115045 { GradientLength=1000.0 }  ← 本类
            ├─ GfxPath → TGfxDescriptorPath #115046
            │     VisibilityRange=TRAN[4] JustAfterShadingScene; UseCurvature=True; Color=(66,120,107,50);
            │     Width=1250.0; ArrowLength=2200.0; ArrowWidth=3200.0; EndPathShapeMode=1;
            │     VertexCountPerSection=4; AngularPrecision=20.0; Material=TRAN[281]; Texture=#18550;
            │     ViewVariantDescriptor=#115048 (Calque_Chemins); SizeMultiplierHelper=#18551;
            │     GFxInstanceDirectRenderHandler=#18548; CurvatureRatio=1.0; CurvatureCutOffRatio=1.0;
            │     AutoScaleArrowPathRatio≈0.33
            ├─ HelperVisibility → THelperVisibility #18559 (5 入边; World=$ / Camera=DefaultWorld / RangeList=UILayer_3D_Label)
            └─ NearClipOffset=2250.0; FarClipOffset=4000.0; Opacity=0.5;
               GrowingDuration=0.1; WaitingDuration=0.5; FadingOffDuration=0.1

TPathGroupManager #115102 (top, 4 字段) → PathDrawingManager → 同一个 #115032
```

- 本类唯一值：`#115045 TPathStateDescriptorStraight (top=False, 1 prop)` → `GradientLength Float32 1000.0`。没有第二个实例、没有第二个配置（`duplicate_configs=[]`）。

## 6. EXE 证据（只读 PE + capstone）

### 6.1 RTTI 与 vtable

| 类 | RTTI TD / COL | vtable | slot +0x28 | 大小 | NDF 类 / 实例 |
|---|---|---|---|---|---:|
| `TPathStateDescriptorStraight`（本类） | 0x1ebdd40 / 0x1baa884 | **0x19af150** | **0xb48ce0** | 0x10 | 1 / `#115045` |
| `TPathStateDescriptor`（基类） | 0x1ebdd14 / 0x1baa824 | 0x19af120 | 0x6ed120 | 0x10 | 0 / 0 |
| `TPathStateDescriptorParabolic`（兄弟） | 0x1ebdd74 / 0x1baa8e8 | 0x19af180 | 0xb48c50 | 0x14 | 0 / 0 |
| `TPathStateDescriptorAutoAirFloor`（兄弟） | 0x1ebddac / 0x1baa94c | 0x19af1b0 | 0xb48ab0 | 0x18 | 0 / 0 |

- Straight 的 vtable 0x19af150 共 11 槽：`0xb47860, 0x5690b0, 0xb4d010, 0x557690, 0x55ab50, 0x55ac80, 0x530b30, 0x55d190, 0x55d5d0, 0x563b90, 0xb48ce0`；**slot +0x28（index 10）= 0xb48ce0**。
- 继承链 8 层（CHD 0x1baa898）：`TPathStateDescriptorStraight → TPathStateDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。
- 兄弟的额外字段（**不是本类字段**）：Parabolic `+0x10 ParabolicCurvature`；AutoAirFloor `+0x10 TakeOffTransition`、`+0x14 TransitionAltitudeStartRatio`（字段注册函数分别 `0xb4bbe0` / `0xb4bba0`；类注册 xref 0xb48684 / 0xb485d4）。NDF 375 类里没有它们、没有实例，不能手写。

### 6.2 类注册 / 构造 / 字段注册

- 类注册（`0x54f140`，类对象 0xac B）：基类块 ~`0xb48500`（ctor `0xb4aa00`、name `0x19af420`、size `0x10` → `[0x2049f90]`）；**Straight 块 `0xb486d0`**：base=`[0x2049f90]`（TPathStateDescriptor）、ctor=`0xb4ab90`、name=`0x19af448`、size=`0x10`、flags 0 → `[0x2049f94]`；Parabolic（xref `0xb48684`，ctor `0xb4ab10`，size 0x14）；AutoAirFloor（xref `0xb485d4`，ctor `0xb4aa80`，size 0x18）。
- 构造 `0xb4ab90`：`mov ecx,[0x2049f94]` → `push 0x10` → `call 0x556f90` 分配 → 调 `0x54ec90` 基类构造 → `mov [esi+0xc],0` → `mov [esi],0x19af150`。基类构造 `0xb4aa00` 同样清零 `+0xc` 并写 vtable 0x19af120。→ **构造默认 GradientLength = 0.0**。
- 字段注册 `0xb4bb70`：`mov esi,[0x2049f90]`；`push 0xc; push 0; push 0x19af438`（`GradientLength`）→ `call 0x544860` → `call 0x5658a0`。**注册在基类 TPathStateDescriptor 类对象上**；Straight 通过 RTTI 继承。
- 字符串：`TPathStateDescriptorStraight` 在 EXE 出现 2 次（类名 0x19af448、RTTI 名 0x1ebdd48）；`GradientLength` 1 次（0x19af438）；无 `_world.TPathStateDescriptor*` → 未发现 Python 绑定。

### 6.3 运行时：创建 → 绘制 → TPathShapeCommandLine

- **创建**：`TPathDrawingManager` `CreatePath` wrapper `0xb48a10` → 查 bank `0xb494d0` → `0xb48a40` → `descriptor vtable+0x28`（`0xb48990`，分配 0x5c B）→ 运行时构造 `0xb46230`（`TDynamicPathDrawer → TPathDrawer`，vtable 0x19af258）。`0xb46230` 在 `0xb46337 mov eax,[esi+0xc]` / `0xb46342 mov [edi+0x10],eax` 把 **PathStateDescriptor 存到 runtime +0x10**。
- **绘制**：`0xb493f0` 在 `0xb49413 mov ecx,[edi+0x10]` → `0xb49418 mov edx,[eax+0x28]` → `0xb4941B / 0xb4941F` push `[edi+0x18]`、`[edi+0x3c]` 两端点指针 → `0xb49423 call edx`。返回值进 `[edi+0x30]`（count `[edi+0x34]`）。
- **Straight**：`0xb48ce0` `0xb48d09 push 0x28` → `call 0x993660`；`0xb48d29 movss xmm0,[edi+0xc]`；`0xb48d60 call 0x991250` → 返回新建的 **TPathShapeCommandLine**（0x28 B，vtable 0x1993e48）。`0x991250` 的字段布局：`+0xc/+0x10/+0x14` = 端点1 xyz，`+0x18/+0x1c/+0x20` = 端点2 xyz，`+0x24` = **GradientLength**，`+0x4`=0。
- **消费**：`TPathShapeCommandLine`（TD 0x1e96c5c，COL 0x1b89590，父类 `IPathShapeCommand`）虚方法 `0x997600 / 0x9946e0 / 0x997a90`；`0x997a90` 在 `0x997c22 movss xmm2,[esi+0x24]` 读 GradientLength，并用路径长度 / 尺寸倍率参与 `mulss` / `divss` 分段步进计算。
- **修正旧档**：`TDynamicPathDrawerDescriptor.md` §2.2/§7.3 与旧 JSON 曾写 `0xb48ce0` 造「**0x24 字节**的几何 / 渐变对象」。本轮重读：`push 0x28` → `0x993660` → `0x991250`（TPathShapeCommandLine，字段到 `+0x24`，对象 **0x28 B**）。**0x24 是 GradientLength 在运行时对象里的偏移，不是对象大小**；请把 0x24 B 改成 0x28 B。另：`0xb4bb70` 是独立字段注册函数（不是 `0xb4aa00` 构造内调用），基类字段归属不变。

## 7. 怎么用 / 怎么改

### 7.1 看

```powershell
python core\ndf_explore.py object 115045 --depth 2
# TPathStateDescriptorStraight #115045  (1 properties set)
#     GradientLength   Float32   1000.0
```

- 只能按 **id**：无 `ClassNameForDebug`、无 `_ShortDatabaseName`。
- 从 `#115039` 的 `PathStateDescriptor` 字段进入；或从 `TWorldInterface #115030` / `TPathGroupManager #115102` → `TPathDrawingManager #115032` → `PathDrawerBank['direct_path_order']` → `#115039`。
- `/unit` / T-34 链到不了；`data/editor/project.json` 不含这些 id。

### 7.2 改原实例（只影响 direct_path_order）

`#115045` 入度 1 → 就地改 `GradientLength` 只影响这一条动态路径（推断），但仍建议备份 / clone 回退：

```text
# 1) clone 状态，保留原件（推荐）
clone #115045 -> my_state
set my_state GradientLength 500.0
set #115039 PathStateDescriptor @my_state

# 2) 或直接改原实例（影响 direct_path_order；先备份）
set #115045 GradientLength 500.0
```

- 想改颜色 / 线宽 / 箭头 / 曲率 / 纹理 / 层：去 `#115046`（`#115039.GfxPath`）；
- 想改生长 / 等待 / 淡出 / 整体透明度 / 裁剪：去 `#115039` 的字段；
- 想改坐标 / 路径点：**没有**这个字段，端点由运行时调用传入。

### 7.3 新增一条动态路径（rd_mod FPV 实际做法）

```text
clone #115045 -> link_state        # TPathStateDescriptorStraight, GradientLength=1000
clone #115046 -> link_gfx          # TGfxDescriptorPath（改 Width=125、UseCurvature=False、Arrow*=0、EndPathShapeMode=0 等）
clone #115039 -> link_path
   set link_path PathStateDescriptor @link_state
   set link_path GfxPath @link_gfx
   set link_path NearClipOffset 0.0, FarClipOffset 0.0, Opacity 0.22
   set link_path GrowingDuration 0.0, WaitingDuration -2.0, FadingOffDuration 0.0
# append（不要覆盖原 direct_path_order）：
PathDrawerBank = 原 Bank + [ ['your_key', @link_path] ]
# 还必须由原生 / 脚本代码按 'your_key' 调 TPathDrawingManager 的 CreatePath（rd_mod 是 DLL 调用）
```

- **只 clone / append 不会自己画**；必须有人按新 key 调用创建。
- datalink 的 copy 没 clone #115045：新建 path 的 `PathStateDescriptor` 会继续指原 `#115045`；要独立 GradientLength 必须显式 clone 并重接。
- 若还要改 `#18548 / #18550 / #18551 / #18559`，先 clone（47 / 15 / 17 / 5 入边）。
- 本类无 Python 绑定、不在 `core/deep_clone.py` 的 CLONE_CLASSES；单位深克隆不会复制路径链。

### 7.4 「想改什么 → 动哪里」

| 想改 | 对象 / 字段 | 备注 |
|---|---|---|
| 渐变 / 分段长度 | **本类 `#115045.GradientLength`** | 唯一字段；单位未证；T-PSS-01..05 |
| 线宽 / 颜色 / 箭头 / 曲率 / 纹理 / 渲染层 | `#115046 TGfxDescriptorPath`（`#115039.GfxPath`） | 不在本类 |
| 生长 / 等待 / 淡出 / 整体透明度 / 近远裁剪 | `#115039` 的 `GrowingDuration` 等 9 字段 | 不在本类 |
| 端点 / 路径形状 | 运行时调用方（无 NDF 字段） | 本类不存坐标 |
| 路径样式外的新 draw key | clone 三件套 + append `#115032.PathDrawerBank` + 原生按名 CreatePath | 见 §7.3 |

## 8. 坑

1. **不是模块 / 不是单位子对象**：无 ControllerName/InitStage；T-34 #19914 BFS 295 不含；反向闭包 5 个对象无单位 / 模块类；`/unit`、`data/editor/project.json` 都没有它。别在单位里找。
2. **只有 1 个声明属性**（严格 schema + 无继承）：不要写 `ParabolicCurvature` / `TakeOffTransition` / `TransitionAltitudeStartRatio`；那是 EXE 兄弟类（`TPathStateDescriptorParabolic` / `AutoAirFloor`）的字段，NDF 里没有这两个类、没有实例。
3. **不是 drawer、不是 style**：`TPathDrawingManager.PathDrawerBank` 的 value 类型是 `TPathDrawerDescriptor`，`TGfxDescriptorPath` 是样式；本类只能出现在 `TDynamicPathDrawerDescriptor.PathStateDescriptor` 上。填错类会非法 / 崩。
4. **不要把 `#115039.PathStateDescriptor` 置空**：`0xb493f0` 取 runtime+0x10 后马上 `mov eax,[ecx]`，无空检查 → 静态看会空指针崩（未测）。
5. **`GradientLength` 不是时长 / 透明度 / 线宽**：它是 Float32；与 `#115039` 的 3 个 Duration、`Opacity`、`#115046.Width=1250` 是不同字段。别把 1000 当作秒或米；单位未定。
6. **改前 clone**：`#115045` 入度 1、就地改只影响 direct_path_order（推断）；但建议 `clone #115045→my_state` 改后重接以保留原件。**clone #115039 不自动 clone #115045**（datalink 就是如此）；要隔离 GradientLength 必须显式 clone。
7. **上游 `#115032` 是 2 根共享**（`#115030`、`#115102`）——动父链（`PathDrawerBank`）会同时影响两个根；本类自身虽是私有件，改法也应只动 `#115039.PathStateDescriptor`。
8. **全库只有 Straight 一个 state 类 / 一个实例**：EXE RTTI 的 Parabolic / AutoAirFloor 没有 NDF 类、没有对象，不能手写类名，也没有可换的第二个 state 实例。
9. **没有调试名**：`ClassNameForDebug` / `_ShortDatabaseName` 都没有，`ndf_explore object` 只能按 id `115045`；`top=False` 也不代表不可达（从两条根走 3 跳）。
10. **缺省 = 0.0**：构造把 `+0xc` 清零，删字段 → 0.0；0 是否等于「无渐变」、是否除零 / 消失，全未测；不要当安全默认。
11. **字面 ≠ 已证**：`GradientLength` 被 `0x997a90` 用于路径长度 / 分段步进计算（`0x997c22` 读 `+0x24`），但到底控颜色渐变、几何细分还是分段步长 / 单位是什么，静态只看到局部；不要仅凭名字写死结论（T-PSS-01/04/05）。
12. **EXE 偏移易混**：state 的 GradientLength 在 `+0xc`；运行时 `TPathShapeCommandLine` 的 GradientLength 在 `+0x24`；不要用 +0x24 反推 NDF 偏移。
13. **旧档误记**：旧 TDynamicPathDrawerDescriptor 档写 `0xb48ce0` 造 0x24 B 对象；本轮复核是 0x28 B（`push 0x28` → 0x993660 → 0x991250 TPathShapeCommandLine）。其余地址 / 调用链一致。
14. **全部 tests = not_run**：本档是静态分析；改动前备份。0 / 负值 / 极值可能崩溃，只做一次性实验副本。

## 9. 实验规格（全部 `not_run`；由 lead 统一测试通道执行）

| id | 做什么 | 判读 |
|---|---|---|
| **T-PSS-01** | clone `#115045→pss_a`，只改 `GradientLength` 并只把 `#115039.PathStateDescriptor` 指过去；依次 500.0 / 100.0 / 5000.0，触发右键命令让 direct_path_order 直连校验路径出现，与基线（1000.0）对比；同时确认 `#18542` 等其它 GfxChemin 不变。 | 渐变 / 分段随值变 → 长度语义确认；仅这条路径变 → 归因成立；全无变化 → 可能不是颜色渐变或该调用方不消费，改做 T-PSS-04。与 T-DPD-04 等价。 |
| **T-PSS-02** | clone `#115045→pss_b`，单变量试极限值 0.0 / 0.1 / -1000.0 / 100000.0，各轮把 `#115039.PathStateDescriptor` 指它并触发路径；记录加载失败 / 崩溃 / 消失 / 异常。 | 0/负值崩溃或消失 → `0x997a90` 后续 divss 无保护；0 仍画但无渐变 → 合法关闭值。0.1 / 100000 可探量级。仅在实验副本试。 |
| **T-PSS-03** | clone `#115045→pss_c`，把 `GradientLength` 从对象删掉（走稀疏缺省，让构造默认 0.0 生效），重接后触发路径；对比 T-PSS-02 显式 0.0。 | 与显式 0 一致 → 缺省 0.0 成立；加载期拒绝缺字段 → 该字段是必需 schema 属性。 |
| **T-PSS-04** | 按 rd_mod 样式 clone `#115046`（`UseCurvature=False`、`Width=125`、`Arrow*=0`、`EndPathShapeMode=0`）与 `#115039`（时长 / Opacity 等）；新 key + 原生 CreatePath；`PathStateDescriptor` 分别指原 `#115045`（1000）与 clone（100 / 5000），看直 / 曲模式是否仍受 GradientLength 影响。 | 直模式下也变 → 非曲率专用；无变化 → 可能只在曲率路径消费，或只影响颜色渐变。顺带确认 clone state 可用于新路径。 |
| **T-PSS-05** | 近 / 远两条不同长度路径，固定 GradientLength=1000 与 clone 的 100 / 5000，截图量渐变段长度 / 分段数随总路径长度如何变。 | 只随 GradientLength 绝对值变 → 世界单位长度；随路径长度成比例 → 比例 / 步数。补 T-PSS-01 的单位结论。 |

## 10. 不确定项

- `GradientLength` 的单位与视觉语义：是「渐变段长度」（颜色 / 透明度沿路径渐变）还是「分段 / 步进长度」（`0x997a90` 用 +0x24 与路径长度做乘除，像在算分段数）；完整公式与最终画面未解码、未实测（T-PSS-01/04/05）。
- 0.0 / 负值 / 极大值：`0xb48ce0` 直接 copy 到 `TPathShapeCommandLine+0x24`；`0x997a90` 后续 `divss` 是否除零 / clamp / 保护未知（T-PSS-02）。
- 省略 `GradientLength` 时构造默认 0.0 是否等同「无渐变」或异常（T-PSS-03）。
- `0xb48ce0` 把值放进 `TPathShapeCommandLine+0x24` 后，除 `0x997a90` 外是否还有其它消费者（颜色 / 透明度渐变）；本轮未穷举全 EXE 的 +0x24 读点，无法断言只影响分段。
- EXE 有 `TPathStateDescriptorParabolic` / `AutoAirFloor`，但 NDF 375 类无它们 / 无实例：未导出、未使用，还是其它 NDF 包 / 构建才有？只有 everything.ndfbin + 本 exe 可查。
- 其它 NDF 包 / 热更层 / 其它路径系统是否也引用 / 需要这种状态？本轮只扫 `data/ndf/everything.ndfbin` 与这一个 EXE；`TPathDrawingManager` 之外是否另有消费者未知。
- 无 Python 绑定（无 `_world.TPathStateDescriptor*` 串）只是静态推断；是否有其它反射 / 脚本入口未查。
- 直接改 `#115045.GradientLength` 是否会影响所有 direct_path_order 场景、多人同步 / 存档校验 / 反作弊未测。
- direct_path_order 的准确 UI 触发条件 / 指令种类（沿用 #115039 深档的推断，未实测）。
- `TPathStateDescriptorStraight`（Straight = 直线）→ 它造 `TPathShapeCommandLine`；最终渲染如何用 GradientLength（渐变纹理 / 顶点色插值 / 仅分段）仍未知。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段与验收标准）。
- `data/reports/schema_reference.json` → `TPathStateDescriptorStraight`（objects=1；props 仅 `GradientLength` Float32，used=1/total=1/fill=1.0，samples=['1000.0']）。
- `data/schema/unit_schema/class_schema_all.json` → classes.TPathStateDescriptorStraight（objects 1 / property_count 1 / occurrences 1）；`docs/UNIT_SCHEMA.md:599`。
- `docs/NDF_DATA_GRAMMAR.md:53,63-69`（Float32 0x05；严格 schema / 没有继承 / 稀疏实例）。
- `docs/modules/deep/TDynamicPathDrawerDescriptor.md` 与 `.json`（#115039 的 PathStateDescriptor→#115045、runtime 0xb48ce0 链；本档修正其 0x24 B 为 0x28 B）。
- `docs/modules/deep/TPathDrawingManager.md` 与 `.json`（#115032.PathDrawerBank['direct_path_order'] → #115039；两条根）。
- `docs/modules/deep/TGfxDescriptorPath.md` 与 `.json`（#115046 样式值；#115039 的其余字段）。
- `docs/modules/deep/TPathAndArrowSizeMultiplierHelper.md` 与 `.json`（TPathShapeCommandLine vtable 0x1993e48、slot2 0x997A90、0x99BED0/0x969C30 上下文）。
- `archive/research/rd_mod-src/fpv.md:305,315,323,353,358,455`；`archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py:313-325`（clone 115045 为 link_state、重接 PathStateDescriptor）。
- `archive/research/rd_mod-src/development/tools/runtime/datalink/build_data.py:14-20`（只 clone 115046/115039，未 clone 115045）。
- `archive/shelved/reverse_engineering/re_rtti.txt:7427-7430,7466-7469,7484`（TPathStateDescriptor 家族、refptr<const TPathStateDescriptor> 属性模板）。
- `archive/shelved/bigmek_data/schema/class_schema_all.json:9682-9693`、`component_audit.json:7118 起、48226 起`（旧审计 count 1 / GradientLength，无解释）。
- `data/orig/WarGame3.exe.orig` 只读 PE + capstone：RTTI（TD 0x1ebdd40 / COL 0x1baa884 / vtable 0x19af150）、类注册 0xb48500/0xb486d0、构造 0xb4aa00/0xb4ab90、字段注册 0xb4bb70、运行时构造 0xb46230、绘制 0xb493f0、Straight 方法 0xb48ce0、TPathShapeCommandLine 0x991250/0x997a90。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（grep TPathStateDescriptor / PathStateDescriptor / GradientLength / PathDrawerBank 0 命中）；`docs/modules/03-visual.md`、`docs/modules/00-overview.md`（同样 0 命中）。
- `docs/modules/DEEP_ERRATA.md` E-001/E-004（本类为 Float32，无 import / TRAN 字段，不受影响）。
- web_search 2026-12-22：`"TPathStateDescriptorStraight"`、`"TPathStateDescriptor" "GradientLength"`、`Wargame Red Dragon "GradientLength" path`、`"PathStateDescriptor" "TPathStateDescriptorStraight"` —— 无相关技术命中，未采信。

## 12. 本轮复核修正（相对旧档）

1. **`0xb48ce0` 的对象大小：0x24 → 0x28 B**。旧 `TDynamicPathDrawerDescriptor` 档写「0x24 字节的几何 / 渐变对象」；本轮 `0xb48d09 push 0x28` → `0x993660` → `0x991250`（TPathShapeCommandLine：+0x4 + 7 个 float 到 +0x24，刚好 0x28 B）。0x24 只是其中 GradientLength 的偏移。其余（vtable+0x28、0xb48ce0、读 `[this+0xc]`、两 Float3）复核一致。
2. **字段注册与构造的措辞**：`0xb4bb70` 是独立的字段注册函数（注册到基类对象 `[0x2049f90]`），不是 `0xb4aa00` 基类构造内调用；`0xb4aa00` 只写 vtable 0x19af120 并清零 `+0xc`。字段归属（基类 TPathStateDescriptor、偏移 +0xc）结论不变。
