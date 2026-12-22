# TImpactHappening · 命中动作事件（投射物 × 表面 的二维命中矩阵）

> 状态：**needs_test**　·　置信度：**确定**（2 实例 / 1 属性 / 两维 key / 120+90 格 / 入边 / 闭包全部只读重算；运行期语义未实测）
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`），2026-12-22 只读重算。
> 配套 JSON：[`data/modules/deep/TImpactHappening.json`](../../../data/modules/deep/TImpactHappening.json)（完整证据、来源、5 条实验规格）。
> 作者：deep-impact　·　timeline：tree `tree-e9f89db125b1e7f9` / task `deep-375`。

## 一句话

**TImpactHappening 不是“并发列表”，而是只有唯一字段 `Happenings` 的二维查表节点：行 = `TImpactProjectile::Type`，列 = `TImpactSurface::Type`，格子 = 一个 `TAbstractHappening`。** 全库仅 **2 个实例**：#113623（画面层，下游 0 个 TSoundHappening；同时就是 `impactWithoutSound` 的值）与 #113629（声音层，10 个 `parPower` 选择器）。两者只由唯一 `TMimeticWorldDescriptor #113619` 的 `impact` 子树引用，**不进入任何单位 / TDepictionTemplate 链**。

### 先校正四个前提

| 派工 / 旧档里的说法 | 复核结果 |
|---|---|
| “命中瞬间的复合事件：内部 Happenings 列表、选择表等” | ❗`Happenings` 不是 List，是 `MapList<MapList<ObjectReference>>`；RTTI 是 `emap<TImpactProjectile::Type, emap<TImpactSurface::Type, refptr<const TAbstractHappening>>>`，即**二维查表**，一次按 `parProjectileType`/`parSurfaceType` 选一格；不是“全部触发”。 |
| `TCompositeHappening #113622.Happenings['impact']` | ❗`#113622` 没有 `Happenings` 字段；`['impact']` 是 **`TMimeticWorldDescriptor #113619.Happenings`** 的键。`#113622` 的唯一字段 `SubHappenings = [#113623, #113629]`。 |
| “TSelectHappening 101 条 / 2 owner / 14 select” | ✅ 全对：19 条来自 #113623（4 个 select，parTerrain）+ 82 条来自 #113629（10 个 select，parPower）；共 14 个不同 select。 |
| “2 实例（#113623、#113629）；`TMimeticWorldDescriptor #113619`” | ✅ 对；另外 **#113623 同时是 `impactWithoutSound` 的直接值**（同一对象，非拷贝），#113629 只在 `impact` 的 [1]。 |

---

## 1. 数据速览

| 项 | 实测值 |
|---|---|
| 类 / class_id | `TImpactHappening`，class_id **264** |
| 实例 | **2**：#113623、#113629（`schema_reference.json` objects=2）；两实例均 `top=True`，均无 `ClassNameForDebug` / `_ShortDatabaseName` |
| 声明属性 | **只有 1 个**：PROP **1515** `Happenings`（MapList），used/total=2/2、fill=1.0；samples `['MapList[12]','MapList[10]']` |
| 值的 RTTI 类型 | `emap<TImpactProjectile::Type, emap<TImpactSurface::Type, refptr<const TAbstractHappening>>>`（`re_rtti.txt` L6127–6136、L6200） |
| #113623（画面层） | 12 个 outer key（0–11）× 10 个 inner key（0–9）= **120 格**；**35 空**；**85 非空** = 66 个 `TSequencingActionHappening` 引用（14 个 distinct）+ 19 个 `TSelectHappening` 引用（4 个 distinct）；直接目标 18 个；闭包 **55** 对象 |
| #113629（声音层） | outer key [0,1,2,3,5,6,7,8,9,10]（**缺4**）× inner key [0,1,2,3,4,5,6,7,9]（**缺8**）= **90 格**；**8 空**；**82 非空**全为 `TSelectHappening` 引用（10 个 distinct）；闭包 **134** 对象 |
| 直接出边合计 | **167 条 / 28 个不同目标**（85 + 82；18 + 10）；两层的直接目标交集 **0**，闭包交集 **0** |
| 直接入边 | **3 条 / 2 个 owner**：#113622.SubHappenings（[0]→#113623、[1]→#113629）2 条 + #113619.Happenings['impactWithoutSound']→#113623 1 条；全库其它入边 **0** |
| 根 | `TMimeticWorldDescriptor #113619`（top=True、0 条对象入边；exe 有 `TSingleton<TMimeticWorldDescriptor>` 符号）→ `Happenings['impact']` → `#113622`；`Happenings['impactWithoutSound']` → `#113623` |
| 反向祖先闭包 | 只有 **4** 个对象：TMimeticWorldDescriptor 1 + TCompositeHappening 1 + TImpactHappening 2；**0 单位 / 0 模板** |
| T-34 | Unit_T34_85M #19914 的 295 对象闭包里 **0 个 TImpactHappening / 0 个 TSelectHappening** |
| 运行期证据 | RTTI 与 exe 均无 `TImpactHappeningInstance`（`TSelectHappening` 也无）；exe 有 `TSingleton<TMimeticWorldDescriptor>`；**未进游戏** |

---

## 2. 它做什么（数据证据 + 引擎线索）

### 2.1 唯一的二维查表结构

- 本类全部数据就是一张表。**没有** `Enabled`、`Weight`、`Probability`、`Delay`、`Duration`、`Condition` 或任何表达式字段。
- RTTI 的 `emap<W4Type@TImpactProjectile@Eugen@@, emap<W4Type@TImpactSurface@Eugen@@, refptr<const TAbstractHappening@Eugen@@>>>` 给出两维键是枚举 `TImpactProjectile::Type` 与 `TImpactSurface::Type`（`re_rtti.txt` L6127–6136；L6200 为同型 `TPropertyFastAndDumbReadWriteField`）。
- 数据里外层 key 全部是 **Int32**（不是字符串）：#113623 为 0–11；#113629 为 0,1,2,3,5,6,7,8,9,10。内层 key 也全部是 Int32：#113623 为 0–9；#113629 为 0–7,9。键可以缺号、值可以为空（见 §2.3），**不是连续数组**。
- 直接证据（**推断**，非实测）：`WarGame3.exe` 的字符串序列在 `TImpactHappening` / `Happenings` 之后紧邻 `parProjectileType`、`parSurfaceType`（字节偏移 22,629,940 起；`parProjectileType` 22,630,028、`parSurfaceType` 22,630,048）。这很像“引擎用这两个具名参数去查外层/内层 key”。但这是**字符串相邻**，不是反编译；全库 NDF 的字符串里也没有这两个名字。

### 2.2 位置：全局 impact 子树（不是单位链）

```text
TMimeticWorldDescriptor #113619  (top=True, 0 inbound; singleton; 201-object closure)
  World = TRAN[0] "$"
  CameraMoverProxyForDebug = TRAN[205] UITextureDrawer_ColorMultiply
  Happenings: 4-key MapList (key = List<TableString>, e.g. ['impact'])
    ├ 'Bushmaster'          → TContinuousSoundImpactHappening #113620
    ├ 'Mitrailleuse'        → TContinuousSoundImpactHappening #113621
    ├ 'impact'              → TCompositeHappening #113622
    │                           └ SubHappenings = [
    │                                 [0] TImpactHappening #113623   ← 画面层；0 个 TSoundHappening
    │                                 [1] TImpactHappening #113629   ← 声音层；0 个 TActionCall
    │                               ]
    └ 'impactWithoutSound'  → TImpactHappening #113623  (与上面 [0] 是同一个对象)
```

- 两个实例都 `top=True`、无名字，只能按 id / 路径找。
- `TFiringHappening.WorldImpact` 共 104 条（'Bushmaster' 84 + 'Mitrailleuse' 20），正好与同一 map 的另外两个键同名；那两个键值是 `TContinuousSoundImpactHappening`，不是本类，也不是 composite。
- 全库 **0 个** `TDepictionTemplate.Actions`、**0 个** `TUniteAuSolDescriptor` 可反向到达本类；T-34 的 295 个闭包对象里 0 个本类。进不了 T-34。

### 2.3 两张矩阵逐格图

图例：`·` = 空槽 `ObjectReference (4294967295, 4294967295)`；其他数字 = 目标对象 id（类见 §2.4/2.5）。

**#113623（画面层）**：行 0–11 × 列 0–9；行 8、9 全空。

```text
行\列    0        1        2        3        4        5        6        7        8        9
0         ·        113630   113630   113631   113631   ·        ·        113631   113631   113632
1         113633   113634   113634   113634   113634   ·        113633   113635   113634   113632
2         113636   113636   113636   113637   113637   ·        113638   113637   113637   113632
3         113636   113636   113636   113637   113637   ·        113638   113637   113637   113632
4         113639   113639   113639   113640   113640   113640   113639   113640   113640   113632
5         113641   113641   113641   113641   ·        ·        113642   113642   ·        113632
6         113633   113643   113643   113644   113644   113645   113633   113645   113644   113632
7         113646   113636   113636   113644   113644   113645   113646   113645   113644   113632
8         ·        ·        ·        ·        ·        ·        ·        ·        ·        ·
9         ·        ·        ·        ·        ·        ·        ·        ·        ·        ·
10        113639   113639   113639   113640   113640   113640   113639   113640   ·        113632
11        ·        113647   113647   ·        ·        ·        113638   ·        113644   113647
```

- 每行非空数：0:7（缺 c0,c5,c6）、1:9（缺 c5）、2:9（缺 c5）、3:9（缺 c5）、4:10、5:7（缺 c4,c5,c8）、6:10、7:10、8:0、9:0、10:9（缺 c8）、11:5（缺 c0,c3,c4,c5,c7）。列非空数（c0→c9）：[8,10,10,9,8,4,9,9,8,10]。
- 85 个非空格 = 66 个 `TSequencingActionHappening` 引用（14 个 distinct：#113630–#113633、#113635、#113637–#113640、#113642、#113644–#113647）+ 19 个 `TSelectHappening` 引用（4 个 distinct：#113634、#113636、#113641、#113643）。
- 行 8、9 全空，但 #113629（声音层）**有**行 8、9（均为 9 个非空、全指向 #113652→空声 #77638）；#113629 反而没有行 4（#113623 行 4 有 10 格）。这种错位只是数据现状，意图未知（见 §9）。

**#113629（声音层）**：行 [0,1,2,3,5,6,7,8,9,10]（缺 4）× 列 [0,1,2,3,4,5,6,7,9]（缺 8）。

```text
行\列    0        1        2        3        4        5        6        7        9
0         113652   113652   113652   113653   113653   113652   113653   113653   113652
1         113654   113655   113655   113655   113655   113652   113656   113655   113652
2         113654   113654   113654   113654   113654   113652   113656   113656   113657
3         113654   113654   113654   113654   113654   113652   113654   113654   113652
5         113654   113654   113654   113654   113654   113652   113654   113654   113652
6         113658   113655   113655   113659   113659   113660   113658   113659   113652
7         113658   113660   113660   113660   113660   113660   113661   113660   113652
8         113652   113652   113652   113652   113652   113652   113652   113652   113652
9         113652   113652   113652   113652   113652   113652   ·        113652   ·
10        ·        ·        ·        ·        113654   113654   ·        113654   ·
```

- 90 个现有格子：8 空槽；82 非空全部是 `TSelectHappening`（10 个 distinct），无 `TSequencingActionHappening`。
- 每个 select 的格引用数：#113652 **30**、#113654 **23**、#113655 7、#113660 7、#113653 4、#113656 3、#113658 3、#113659 3、#113657 1、#113661 1。
- 行 0、8、9 的多数格子走 #113652 → 5 槽全是 **#77638**（`TSoundHappening`，0 个属性）= **空声**。这 30 格“有 select”但不发声；行 8、9 在两张表里都等价 no-op（画面全空 + 空声）。
- 缺 key 的现状：outer key 4 整行不存在；inner key 8 整列不存在。行 9 的 c6、c9 是空槽，行 10 只有 c4、c5、c7 非空。

### 2.4 画面层 #113623：21 个 TActionCall，其中 13 个是界面/镜头/材质动作

- 85 条格边落到 14 个直接 `TSequencingActionHappening` + 4 个 `TSelectHappening`：
  - 直接 14 个 seq（#113630、#113631、#113632、#113633、#113635、#113637、#113638、#113639、#113640、#113642、#113644、#113645、#113646、#113647）的 `ActionDescriptor` **全部直接是 `TActionCall`**，没有 `TActionDescriptorLaunchEffetOnSousMobile` 包装（因此也没有 `SousMobile` / `MaxDuration` 那一层）。
  - 4 个 `parTerrain` select（3 槽）→ 7 个 seq（#113666、#113667、#113669、#113670、#113675、#113676、#113678）→ 7 个 `TActionCall`。#113670 同时被 #113636 与 #113643 用；#113634 的两槽是同一 #113666。
- 21 个 `TActionCall`（#113662–#113682 中 14 个直接 + #113708–#113714 共 7 个）的 `Action` 是 `TRAN[206]`–`TRAN[226]`：

| 分组 | Action（TRAN 名） | 个数 |
|---|---|---:|
| 界面 / 镜头 / 材质 | Typeface3D_Default、Zoom34、Zoom3ForWG、Zoom2ForWGandUpper、Zoom1、Typeface3D_Bold_CompensatePostProcess、MaterialInterface2D_BlendOverlay_CompensatePostprocess、Scene_3D_Principale、LayerArray_Labels、Typeface3D_Default_CompensatePostProcess、MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess、Typeface3D_Bold、IngameCameraMoverHelperProxy | **13** |
| Fx / WorldImpact | Fx_BulletOnAirUnit、Fx_BulletOnGroundUnit、New_Water_Impact_Binder、Fx_APShellOnAirUnit、WorldImpact_CanonAP_MissUnit_MissCollider_NearGround、WorldImpact_CanonHE_FarGround、WorldImpact_HE_Artillery_NearGround_MissCollider、WorldImpact_ClusterBomb_OnGround | **8** |

- 21 个 `TActionCall` 的 `LocalVariables` 与 `NamedParams` **完全相同**：都指同一组 5 个 `TPinnableValue` **#113703–#113707**，键名依次为 `parPosition`、`parPower`、`parDirection`、`parRadius`、`parTerrain`。每个 PV 有 **42 条边**（21 个调用 × (LocalVariables + NamedParams)）；改一个 PV 会同时改 21 个调用。
  - #113703 `_ShortDatabaseName=parPower`，`ExpectedType=float`，`InitialValue=#184 TConstantInteger(5)`；
  - #113704 `parPosition`、#113705 `parDirection`：无类型/初值；
  - #113706 `parRadius`：`ExpectedType=float3`，`InitialValue=#106161 TIntrinsicCall_NParam`（`Intrinsic=TRAN[182] FX_Binder_Deplacement_Roues`，`Params=[#160,#160,#160]`）；
  - #113707 `parTerrain`：`ExpectedType=float`、无初值。
- 这 21 个只占全库 329 个 `TActionCall` 的 6.4%，却共享 5 个 PV / 21 个 seq；`TActionCall` 深档把这一组整体称为“主菜单/展示场景调用”。**命名像 impact，但 13/21 是现代 UI / 镜头 / 材质动作**，所以“pure 命中 VFX”不是数据能直接支持的结论（见 §9）。

### 2.5 声音层 #113629：10 个 parPower 选择器 → 21 个 TSoundHappening

- 10 个 select 的 `Criteria` 全是 `parPower`（全库 16 个 `TSelectHappening` 中 12 个 parPower，其中 2 个孤儿不在本树下）；每只 5 槽 → `TSoundHappening`。
- select → 5 槽的对象（§2.3 表）：
  - #113654 = [#113684, #113685, #113686, #113687, #113688] → Ground CanonAP 1 / 3_01 / 3_02 / 4 / 5（23 格）
  - #113655 = [#113689, #113689, #113690, #113690, #113691] → Vehicule CanonAP 1 / 1 / 3 / 3 / 5（7 格）
  - #113656 = [#113692, #113693, #113694, #113695, #113696] → Ground CanonAP 1 / 3_01 / 3_02 / 4 / 5（3 格）
  - #113657 = [#113697, #113697, #113698, #113699, #113699] → Water / Water / Water_2 / Water_3 / Water_3（1 格）
  - #113658 = [#113687, #113687, #113687, #113688, #113688] → Ground CanonAP 4 / 4 / 4 / 5 / 5（3 格）
  - #113659 = [#113700, #113700, #113700, #113701, #113701]（3 格；`SoundDesc` 是 Vehicule CanonAP 5_01，LRList 是 Ground CanonAP 4/5，原版混搭）
  - #113660 = 5 × #113702 → Vehicule CanonAP 5_01（7 格）
  - #113661 = [#113695, #113695, #113695, #113696, #113696] → Ground CanonAP 4 / 5（1 格）
  - #113652 = 5 × #77638（**空 TSoundHappening**，0 属性）= 30 格静音
  - #113653 = 5 × #113683 → `SoundDescList`：`SFX_Impact_Ground_Bullet_1..4_01.wav`（4 格）
- 闭包 = 134 对象：TSoundDescriptor 56、TSoundHappening 21、TSoundStream 20、TSoundDescriptorList 19、TSoundSettings 7、TSelectHappening 10、自己 1；0 个 TActionCall / 0 个 TSequencingActionHappening。
- 全 16 个 select 的闭包是 23 个 TSoundHappening（含 2 个孤儿 #113816/#113821）；#113629 只够到 21 个。
- 全库 16 个 select 里只有 14 个被用（正是这两张表的 4+10）；**#113816 / #113821 是 0 入边孤儿**，不在任何 TImpactHappening 里（见 TSelectHappening 深档）。

### 2.6 RTTI / 实例符号

- `re_rtti.txt` L6158 只有 `.?AVTImpactHappening@Eugen@@`。全文件与 `WarGame3.exe` 都没有 `TImpactHappeningInstance`（`TSelectHappeningInstance` 也没有）。
- 对比：`TCompositeHappeningInstance` L15535、`TSequencingActionHappeningInstance` L6173、`TSoundHappeningInstance` L15569、`TFiringHappeningInstance` L6172、`TContinuousSoundImpactHappeningInstance` L6159，并带 `TPoolAllocation`。
- 读法（**推测**）：本类更像求值时被解析/查询的描述符节点，不一定为每次触发生成常驻实例；无法从 RTTI 看出调度方式、并发或每帧行为。

---

## 3. 声明属性（全部 1 个）

| 属性 | 类型 | 填充 | 语义 / 典型 |
|---|---|---|---|
| `Happenings` | `MapList`（RTTI：`emap<TImpactProjectile::Type, emap<TImpactSurface::Type, refptr<const TAbstractHappening>>>`；PROP **1515**） | **2/2**（fill 1.0；samples `MapList[12]`、`MapList[10]`） | 外层键 = 命中物类型整数；内层键 = 表面类型整数；格值 = 单个 happening 引用。见 §2.3 两张 12×10 / 10×9 矩阵。 |

**没有别的字段**：无 `_ShortDatabaseName` / `ClassNameForDebug` / 权重 / 概率 / 延迟 / 持续时间 / 启用开关 / 表达式 / 条件。

**格值只出现两类**（原版 28 个 distinct 直接目标）：
- `TSequencingActionHappening`（#113623：66 条格边 / 14 个对象）；
- `TSelectHappening`（#113623：19 条格边 / 4 个对象；#113629：82 条格边 / 10 个对象）。

原版没有 `TCompositeHappening`、`TSoundHappening`、`TImpactHappening` 直接作为格值的样本。

---

## 4. 引用面

### 4.1 入边（3 条 / 2 个 owner）

| 指向 | 来源 | 条数 |
|---|---|---:|
| #113623 | `TMimeticWorldDescriptor #113619.Happenings['impactWithoutSound']` | 1 |
| #113623 | `TCompositeHappening #113622.SubHappenings[0]` | 1 |
| #113629 | `TCompositeHappening #113622.SubHappenings[1]` | 1 |

- 全库递归 ObjectReference 扫描（含 `T_MAP` 内联值）只有这 3 条。`TDepictionTemplate.Actions` 0、`TUniteAuSolDescriptor` 0、自引用 0。
- #113622 的唯一属性值是 `[#113623, #113629]`；在 742 个 `TCompositeHappening` 里这是唯一一个 `[TImpactHappening, TImpactHappening]` 组合。
- 反向祖先闭包 = `{#113623, #113629, #113622, #113619}` 共 4 个对象。
- #113619 的 3 个属性：`World`=TRAN[0] `$`、`Happenings`（4 键）、`CameraMoverProxyForDebug`=TRAN[205] `UITextureDrawer_ColorMultiply`。它的 4 个键：Bushmaster→#113620、Mitrailleuse→#113621（两者 `TContinuousSoundImpactHappening`）、impact→#113622、impactWithoutSound→#113623。

### 4.2 出边与共享

| Owner | → 目标类 | 边数 | distinct | 备注 |
|---|---|---:|---:|---|
| #113623 | TSequencingActionHappening | 66 | 14 | #113632 9、#113640 9、#113637 8、#113639 8、#113644 7、#113631/#113633/#113645 各 4、#113638/#113647 各 3、#113630/#113642/#113646 各 2、#113635 1 |
| #113623 | TSelectHappening | 19 | 4 | #113634 5、#113636 8、#113641 4、#113643 2（均 parTerrain） |
| #113629 | TSelectHappening | 82 | 10 | #113652 30、#113654 23、#113655 7、#113660 7、#113653 4、#113656 3、#113658 3、#113659 3、#113657 1、#113661 1（均 parPower） |

- 两层直接目标交集 = ∅；闭包交集 = ∅（#113623 的全部 55 个对象与 #113629 的全部 134 个对象没有公共 id）。
- 共享例子：#113636（8 格）与 #113637（8 格）等跨多行多列复用；#113643 与 #113636 共享 #113670（seq）；#113634 的 [0] 与 [1] 是同一个 #113666；#113652 的 5 槽全是同一个 #77638；#113654 与 #113658 共享 #113687/#113688， #113656 与 #113661 共享 #113695/#113696。

### 4.3 闭包

| 起点 | 对象数（含自身） | 类分布 |
|---|---:|---|
| #113623 | **55** | TActionCall 21、TSequencingActionHappening 21、TSelectHappening 4、TPinnableValue 5、TConstantInteger 2（#184=5、#160 空）、TIntrinsicCall_NParam 1（#106161）、自己 1 |
| #113629 | **134** | TSoundDescriptor 56、TSoundHappening 21、TSoundStream 20、TSoundDescriptorList 19、TSoundSettings 7、TSelectHappening 10、自己 1 |
| #113622 | **190** | 1 个 composite + #113623 55 + #113629 134 |
| #113619 | **201** | 190 + #113619 + #113620/#113621 的 TContinuousSoundImpactHappening 子树 |

### 4.4 T-34 与单位

- Unit_T34_85M #19914 的 295 个对象闭包里：`TImpactHappening` 0、`TSelectHappening` 0。
- T-34 的开火表现走 `TDepictionTemplate.Actions → TCompositeHappening`（#59858、#59859、#59002 等），不经过本类；没有 `TUniteAuSolDescriptor` / `TDepictionTemplate` 能反达本类。
- `TFiringHappening.WorldImpact` 的 104 条（'Bushmaster' 84 + 'Mitrailleuse' 20）与 #113619 另外两个键同名，但引用的是另一个机制（`TContinuousSoundImpactHappening` #113620/#113621），不经过 TImpactHappening。

---

## 5. 怎么用 / 怎么改

**核心事实：这是全局单例的表，不是单位模块。** 任何“改”都要按“备份或整树克隆 → 只改一个点 → 重新接到 #113619 的 map 值/ #113622.SubHappenings”来做。

1. **定位**：先到 `TMimeticWorldDescriptor #113619.Happenings` 的 4 键；`impact`→#113622（= [#113623,#113629]）；`impactWithoutSound`→#113623。不要跑去找 `TCompositeHappening.Happenings`（不存在）。
2. **改前保护**：备份 `everything.ndfbin`；优先 clone 整个 impact 子树，再把 #113619 的 map 值改到 clone（或临时原地改 + 还原）。#113619 是全局单例，动 #113623/#113629 就是改全游戏；#113623 还被 `impactWithoutSound` 复用。
3. **改一个声音格（例：`#113629` 的 `{1}{0}`）**：
   - 该格现指 #113654（5 槽 = Ground CanonAP 1/3_01/3_02/4/5）。clone #113654 → `c_select`（保留 Criteria='parPower'、5 槽和顺序），把要换的槽 clone 成新的 TSoundHappening（再 clone 其 SoundDesc/SoundDescList → TSoundDescriptor → TSoundStream），或直接用已有 TSoundHappening。
   - clone #113629 → `c_impact`，只把 `{1}{0}` 的目标改 `c_select`，其它 81 格原样；再把 `#113622.SubHappenings[1]` 或 `#113619.Happenings['impact']` 的值接到它（保留 #113623）。
   - 别改共享 select：例如 #113654 被 23 格共用、#113652 被 30 格共用；clone #113629 不够，还要确保 select 及更深对象也是克隆。
4. **改一个画面格**：照 §2.3 找到 seq（如 `{1}{1}`→#113634 select→槽 [0] #113666→#113708 TActionCall）。clone 链上的 seq/select 与 TActionCall（Action=TRAN[206..226]），改 `Action` 或 `NamedParams`/5 个 PV 的值；21 个调用共享同样的 5 个 PV #113703–#113707，绝不能原地改它们（每个 42 条边）。原版本树里的 seq 都是 `ActionDescriptor → TActionCall` 直连，**没有** `SousMobile`、`MaxDuration` 的包装层。
5. **新增/删除**：原版没有负样本。想给缺的 outer key 4（#113629）或 inner key 8 加值、或把空槽删成缺 key、或加一个不存在的枚举整数，都先按 `IMP-T4` 在可回滚克隆树上试。MapList 要按整数 key 整表写回，不能只 set 某一格；保持 key 顺序时不要按数组下标认知。
6. **不要做的**：不要把本类塞进 `TDepictionTemplate.Actions`/`TCompositeHappening.SubHappenings` 当普通单位开火效果（全库 0 个这样的样本，T-34 0）；不要把 `TSoundHappening` 直接放进 `Happenings` 格子（它们要经 select 的 `SubHappenings`）；不要改 `'Bushmaster'/'Mitrailleuse'` 键（它们指向 TContinuousSoundImpactHappening #113620/#113621）。
7. **验证**：离线只能做 schema/引用校验；运行期要先做 §8 的 `IMP-T1` 确认树到底在实战还是主菜单/展示生效，再谈改法。`unit_editor.py check` 不能证明引擎查到哪一格。

---

## 6. 坑（浓缩版）

1. **是二维查表，不是 List**：`emap<projectile, emap<surface, happening>>`，每次按类型取一格；`TCompositeHappening.SubHappenings` 才是并列列表。别把“命中一次触发全部”当默认。
2. **全库只有 2 个，且不在单位链**：T-34 295 对象闭包 0 个；任何 `TUniteAuSolDescriptor`/`TDepictionTemplate` 反达 0。不要用它做某武器的命中特效。
3. **全局入口是单例 `TMimeticWorldDescriptor #113619`**（top、0 入边；exe 有 `TSingleton<...>`）：`impact`→#113622，`impactWithoutSound`→#113623。
4. **#113623 是共享值**：既是 `impact` 复合的 [0]，又是 `impactWithoutSound` 直接值（同一个对象）。改它两边都变。
5. **两半职责相反**：#113623 下游 0 个 TSoundHappening，是画面层；#113629 下游 0 个 TActionCall/TSequencingActionHappening，是声音层；两层闭包交集 0。但画面层 21 个 TActionCall 中 13 个是 Typeface3D/Zoom/Scene/LayerArray/Material/IngameCameraMoverHelperProxy，8 个才是 Fx/WorldImpact——**极可能是主菜单/展示场景脚本，实战命中未测**。
6. **键是枚举整数，不是数组下标**：#113623 行 0–11 × 列 0–9；#113629 行缺 4、列缺 8。别 sort/重排/根据数组 index 写。
7. **空槽是 (4294967295, 4294967295)**：不是缺对象/0。#113623 35 个（行 8、9 整行空；行 0 缺 c0,c5,c6；行 5 缺 c4,c5,c8；行 10 缺 c8；行 11 缺 c0,c3,c4,c5,c7）；#113629 8 个（行 9 缺 c6,c9；行 10 缺 c0–c3,c6,c9；缺 outer4/inner8 是整键不存在）。别删成缺 key，也别填 0。
8. **不是每个非空格都响**：#113629 的 30/82 格 → #113652 → 5 槽全是 #77638（TSoundHappening 0 属性、空声）；行 8、9 在画面层全空、声音层又全是 #113652，数据上等价 no-op。
9. **共享极重**：#113652 30 格、#113654 23 格、#113632/#113640 各 9、#113636/#113637/#113639 各 8、#113644 7 等；格目标自身字段一改，多格一起变。
10. **21 个 TActionCall 共享 5 个 PV #113703–#113707**（每个 42 条边），并共享同样的 5 个 NamedParams 键；别原地改这些 TPinnableValue（尤其是 #113706 的 `float3` 初值 `#106161` 很奇怪但原版如此）。
11. **本树的 seq 是直连 TActionCall**（无 TActionDescriptorLaunchEffetOnSousMobile/SousMobile/MaxDuration），和 T-34 的 LaunchEffet 包装形状不一样；照 T-34 结构套会错。
12. **没有名字**：两实例只有 1 个属性、无 ClassNameForDebug/_ShortDatabaseName，只能按 id / 路径找；top=True 不代表正在被用。
13. **exe 字符串只是线索**：`Happenings` 后紧邻 `parProjectileType`/`parSurfaceType` 支持“按这两个参数查表”，但枚举成员名/数值未找到；NDF 全库字符串没有这两个词。别给整数 key 硬贴 AP/HE/Bullet/Water 标签。
14. **没有 Instance 不等于没有运行开销/语义**：只是无 `TImpactHappeningInstance` 符号（同类 Select 也没有）；不要据此断言“没状态/没调度”。
15. **全局测试不能原地乱动**：#113622/#113623/#113629 都不要单独改；复制子树、改 #113619 的 map 指向、留原版对照；验证完恢复。
16. **`Bushmaster` / `Mitrailleuse` 属另一类**：映射到 #113620/#113621 `TContinuousSoundImpactHappening`，不是本类/不是 composite；`TFiringHappening.WorldImpact` 的 84+20 条只是同名指向这个 map。

---

## 7. 证据（可复核）

- **数据重算**（2026-12-22，`data/ndf/everything.ndfbin`，SHA-256 `6b829a65…9dc2c8`，1,578,004 B，126,019 对象 / 375 类 / 1,996 属性）：`TImpactHappening` 2；class_id **264**；#113623、#113629；两者 `top=True`、各 1 个 prop（PROP 1515 `Happenings`，MapList）；无 `ClassNameForDebug` / `_ShortDatabaseName`；schema_reference 的 objects=2 / used=2 / fill=1.0 / samples MapList[12]、MapList[10] 均一致。
- **矩阵 #113623**：120 格、35 空、85 非空 = 66 SEQ + 19 SEL；18 distinct 目标；行/列分布与 §2.3 一致；#113629：90 格、8 空、82 非空全 SEL、10 distinct；缺 outer4/inner8；两层目标与闭包交集 0。
- **入边**：全库递归 ObjectReference 扫描（含 T_MAP 内联）→ #113623 入度 2（#113619 'impactWithoutSound'、#113622.SubHappenings[0]）；#113629 入度 1（#113622.SubHappenings[1]）；合计 3 条 / 2 owner；无其它。
- **上游**：#113619 的 4 键 map（Bushmaster→#113620、Mitrailleuse→#113621、impact→#113622、impactWithoutSound→#113623）；#113622=[#113623,#113629]；#113619 top/0 入边；反向祖先闭包 4 对象；T-34 闭包 295 对象中 0 个本类/0 个 select。
- **闭包**：#113623 55（21 TActionCall、21 SEQ、4 SEL、5 PV、2 TConstantInteger、1 TIntrinsicCall_NParam、自己）、#113629 134（56 TSoundDescriptor、21 TSH、20 TSoundStream、19 SDL、7 TSoundSettings、10 SEL、自己）、#113622 190、#113619 201。
- **共享**：21 个 TActionCall 共用 5 PV；#113652 30 格→空声 #77638；#113654 23 格；其余计数见 §4.2。
- **RTTI**：re_rtti L6127–6136 `TTypedPropertyTraitsDico<TImpactProjectile::Type, emap<TImpactSurface::Type, refptr<const TAbstractHappening>>>`；L6200 同型 TPropertyFastAndDumbReadWriteField；L6158 `TImpactHappening`（无 Instance）；同族 Instance 佐证见 §2.6。
- **exe 字符串**（`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B，只读）：偏移 **22,629,940** 起 `TFiringHappening`→…→`TImpactHappening`→`Happenings`→**`parProjectileType`**（22,630,028）→**`parSurfaceType`**（22,630,048）→`TLodSelector`…；偏移 22,842,212 `impactWithoutSound`；另有 `TSingleton<TMimeticWorldDescriptor…>` 符号；exe 无 `TImpactHappeningInstance` / `TSelectHappeningInstance`。**只是字符串相邻，不是反编译。**
- **备份**：`archive/builds/pre-restore/everything_live.ndfbin`（1,578,005 B，SHA-256 `e426b381…405d61`，126,019 / 375 类）同样 2 实例、同 id、同 120/90 格与 85/82 非空。
- **交叉核对**：TSelectHappening 深档（101 条 / 2 owner / 14 select）、TCompositeHappening 深档（唯一 [Impact,Impact] 组合；55/134）、TSequencingActionHappening 深档（66 条/14 seq）、TActionCall 深档（21 个 Mimetic 调用、5 PV）逐项一致；`component_audit.json` 记 count 2、sample_ids [113623,113629]、1 prop。
- **未实测**：全部运行期结论仍为推测；tests 全 `not_run`。

---

## 8. 测试规格（全部 not_run；由 lead 统一测试通道执行）

| ID | 规格 | 观察 / 判定 |
|---|---|---|
| **IMP-T1** | 备份/克隆 #113619 的 impact 子树，仅改 `Happenings['impact']` 做三组：A 原版 #113622；B 只含 #113623 的克隆（画面）；C 只含 #113629 的克隆（声音）。实战用 T-34 炮/机枪打地面、车辆、水面；并回主菜单/展示观察。 | A 画面+声音；B 只剩画面、C 只剩声音 → 两半分工且被触发；全无变化 → 不在实战命中路径（查展示/单例加载）或接线不对；报错 → 不接受非 Composite 直接当 `impact` 值或克隆不全。 |
| **IMP-T2** | 行键：在活的克隆 #113629 上逐行“整行着色”（每行整行改指一个 5 槽全同声的 parPower 克隆 select，不同行不同声）；分别用 12.7mm、85mm AP、85mm HE、迫击炮/榴弹、集束炸弹打地面，记录行号。 | 每种弹只命中一行支持 row=parProjectileType；全不变 → 行键未从上下文取值/不按 projectile 查；多行响应 → 不是单格查表。 |
| **IMP-T3** | 列键：用 IMP-T2 已知弹种的一行，分别给该行各个 inner key 格子换不同声；同一弹种分别打地面、车辆、水面、直升机/空中单位，记录 col key。 | 同 projectile 行不同 surface 落到不同 col 支持 col=parSurfaceType；全同声 → 内层键不是 surface 或只用默认列。保持 parPower 不变以排除 power 档干扰。 |
| **IMP-T4** | 空槽/缺键：在活树上把某已知可触发格改成 4294967295；删一个整行 key；给 #113629 补 outer4 / inner8（指 #113652 或 #113653，按数字顺序插入）；原版对照。 | 空槽变无声 → no-op（否则查回退）；删行/加键看是否无变化、报错或接受；检验 MapList 是否必须按 key 排序、缺键是否仅仅是未配。 |
| **IMP-T5** | 空声占位：把克隆 #113629 里 #113652 的 5 槽从 #77638 改成可听 TSoundHappening（clone #113683）或给克隆 #77638 加 SoundDesc，用走 #113652 的命中试听。 | 原静音的 30 格变有声 → #77638 是空声占位；仍静音 → 这些格不在查表路径或空对象有特殊语义；顺带检验 #77638 无属性是否合法。 |

> 交叉引用：`TSelectHappening` 深档的 `SEL-T1..T5` 解决 `parPower`/`parTerrain` 的 Criteria 取值与下标公式、越界、孤儿等；本档不重复。

---

## 9. 不确定项 / 待测

1. **触发场景（最大未知）**：这个单例树什么时候被查？实战命中、主菜单/展示场景里的模拟战斗，还是两者？它 0 单位入边；exe 有 `TSingleton<TMimeticWorldDescriptor>`，但没有调用点证据。`IMP-T1`。
2. **两维枚举的成员名与数值**：`TImpactProjectile::Type` / `TImpactSurface::Type` 只知道类型名和 NDF 用到的整数 key（0–11、0–7,9 等），没有枚举表；无法给 row/col 命名。
3. **查表规则**：缺 outer/inner key、值 4294967295 时是 no-op、回退还是报错？是否总是只取一格？
4. **parProjectileType/parSurfaceType 从哪来**：exe 只有字段串相邻的线索，NDF 字符串里没有这两个名字；它们是否由引擎命中事件上下文自动提供，与 `TActionCall` 的 NamedParams（parPower/parTerrain）是否在同一作用域，未知。
5. **画面层为什么混 13 个界面/镜头/材质动作**：21 个调用只有 8 个是 Fx/WorldImpact；都共享 parPosition/parPower/parDirection/parRadius/parTerrain 这 5 个 PV。极可能服务主菜单/展示；若真的在实战命中，为什么调用 Typeface3D、Zoom、Scene_3D_Principale？未证。
6. **矩阵缺口/错位**：#113629 缺 outer4、缺 inner8；#113623 行 8/9 全空而 #113629 有行 8/9（全指空声）——保留弹种、裁剪遗留，还是有意 no-op？数据本身不能回答。
7. **30 格空声**：#113652 的 5 槽全为 #77638（0 属性 TSoundHappening）。它是否等于“静音 no-op”，为什么不像 #113623 那样留空槽？#77638 也在别处 42 条引用中（16 Actions + 21 Composite + 5 Select），可能是共享空占位。
8. **`impactWithoutSound` 何时被选**：它是同一 map 的独立 key，值是 `#113623`（与 `impact` 复合的 [0] 同一对象）。由设置/调试开关/重播触发？和 `impact` 是否可能同时用？
9. **为什么要两个键共享 #113623**：运行时有没有对 `impactWithoutSound` 与 `impact` 做不同处理？改 #113623 在数据上两边都变，但不知道引擎是否另缓存。
10. **实例化**：RTTI/exe 都无 TImpactHappeningInstance（TSelectHappening 也无），而同族有 Instance/对象池；是不是无状态求值节点？不能从符号证明。
11. **MapList 约束**：必须按键排序吗？能否新增原版没有的 key（row4/col8）？4294967295 空槽能否删成缺 key？加载器/编辑器行为未知。
12. **对本类下游的依赖**：TSelectHappening 的 Criteria 求值、值→槽下标、越界、孤儿等仍是 TSelectHappening 深档的 open questions（SEL-T1..T5）；本档结论依赖其推测部分。
13. **TMimeticWorldDescriptor 的另外两个属性**：`World`=TRAN[0] `$`、`CameraMoverProxyForDebug`=TRAN[205] `UITextureDrawer_ColorMultiply` 的用途/加载路径不明。
14. **范围**：只统计了 `everything.ndfbin` + pre-restore 备份；地图 scenario 的 `ndfscripting.ndfbin` 或其它版本可能另有本类实例，未查。

---

## 10. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）、§3（只读范围与实验规格）。
- `data/reports/schema_reference.json` — TImpactHappening：objects=2；Happenings MapList used/total=2/2 fill=1.0 samples `MapList[12]`/`MapList[10]`。
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）— 2026-12-22 用 `core/ndf.py` 与 `%TEMP%` 只读脚本全量重算（属性 / 两维 key / 空格 / 入边含 T_MAP / 闭包 / 共享 / 字符串）；`archive/builds/pre-restore/everything_live.ndfbin` 交叉核对。
- `docs/UNIT_SCHEMA.md` L487（TImpactHappening 2 / 1 属性）、L486（TContinuousSoundImpactHappening）、L565（TMimeticWorldDescriptor）。
- `docs/modules/03-visual.md` L172–193（TCompositeHappening / TSequencingActionHappening / TActionCall 的浅层关系）、L22–46（T-34 链）。
- `docs/modules/00-overview.md` §1、§3.10（外观链 / EffectTag / Actions）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4、§3.2（类型、MapList、ObjectReference、严格 schema）；`docs/UNIT_AUTHORING_GUIDE.md` §3.7（L355–392，单位开火入口）。
- 同批深档：`TSelectHappening`（101 条/2 owner/14 select；parPower/parTerrain；祖先闭包 20；SEL-T1..T5）、`TCompositeHappening`（742；#113622=[#113623,#113629]；55/134）、`TSequencingActionHappening`（66 条/14 seq）、`TActionCall`（21 Mimetic 调用、5 PV）、`TPinnableValue`、`TFiringHappening`（WorldImpact 84+20）、`TSoundHappening`、`TSoundDescriptor`、`TSoundDescriptorList`、`TSoundSettings`。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6127–6136、L6158、L6200、L15534–15570（TImpactProjectile/TImpactSurface emap、TImpactHappening、同族 Instance/池）。
- `D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`（30,103,040 B，只读字节串扫描）：22,629,940 起 `TImpactHappening→Happenings→parProjectileType→parSurfaceType`；22,842,212 `impactWithoutSound`；`TSingleton<TMimeticWorldDescriptor>` 符号；无 TImpactHappeningInstance/TSelectHappeningInstance。
- `archive/shelved/bigmek_data/schema/component_audit.json`、`class_schema_all.json`（count 2、sample_ids、1 prop、MapList occurrences 2）。
- 社区/资料：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md` L53–61（parPower 等是开火 Effect override；未提本类）、同工具 `tutorials/weapons/weapon-editor.md`（Happening Composite 开火声+画面）；`archive/research/rd_mod-src/development/docs/*.md` 全 grep 无 TImpactHappening / parProjectileType / parSurfaceType；`archive/research` 全 grep 无本类。
- **查过无果**：web_search（TImpactHappening / parProjectileType parSurfaceType / impactWithoutSound Wargame / TImpactHappening github 等）无相关文档，只返回无关页面或 WARNO `TCompositeHappening` 讨论；没有外部资料能补本类语义。
