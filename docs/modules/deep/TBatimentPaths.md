# TBatimentPaths · 建筑路径（深度档案）

> 状态：**needs_test** ｜ 置信度：**确定**（结构/计数/引用/几何只读复算确定；ByPass/FactoryEntry/Radius/Height 的运行时语义未实测，推断处标“推测”）
> 作者：`deep-batimentpaths` ｜ 更新：2026-12-22 ｜ 未启动游戏、未改 NDF
> 数据口径：`data/ndf/everything.ndfbin`（1,578,004 B，sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，与 VFS 的 `pc\ndf\patchable\gfx\everything.ndfbin` 字节相同）；全 VFS 12,093 个 `.ndfbin` 复核；11 个 `data/orig/_ndfL_*.orig` 历史层复核；`data/orig/WarGame3.exe.orig`（30,103,040 B，sha256 `FE70E785…ECDE`）+ `re_rtti.txt` / `re_xrefs.pkl` 只读静态。
> 机器可读：[TBatimentPaths.json](../../../data/modules/deep/TBatimentPaths.json)

---

## 0. 一句话

**TBatimentPaths 是 FOB 建筑共用的“建筑路径/占位几何”值对象：全库唯一实例 `#47`，四个声明字段 `ByPass→[#48]`、`FactoryEntry→[#49]`、`Radius=7847.5`、`Height=2150.0`；它只由 `TBuildingModuleDescriptor #34307.BatimentPaths` 引用，而 `#34307` 被 23 座 `Building_FOB_*`（#20835–#20857）的 `Modules[6]`（key `Building`）共享。** 原地改它 = 23 座 FOB 一起变。

---

## 1. 它做什么

### 1.1 数据事实一览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TBatimentPaths`（class_id **13**；中文名“建筑路径”） | `schema_reference.json`、`core/ndf.py` |
| 声明属性 | **4 个且仅 4 个**：`ByPass`(105)、`Radius`(106)、`FactoryEntry`(107)、`Height`(108)（PROP 声明顺序） | `core/ndf.py` |
| 实例 | **1 个**：`#47`，offset **4445**，**top=True**，记录 **88 B** | 只读解析 |
| 填值 | **4/4**（100%）；无空对象、无其它属性；**无** `ClassNameForDebug` / `_ShortDatabaseName` | 只读解析 |
| ObjectReference 出边 | **2 条**：`ByPass[0] → #48`、`FactoryEntry[0] → #49`（均 class 14 `TNdfVectorList`） | 全量递归扫描 |
| ObjectReference 入边 | **1 条**：`TBuildingModuleDescriptor #34307.BatimentPaths → #47` | 全量递归扫描 |
| 间接使用 | **23 座 FOB**：`Building_FOB_ANZ` #20835 … `Building_FOB_YUG` #20857 的 `Modules[6]`（key `Building`）→ 同一个 #34307 | 全量递归扫描 |
| 反向闭包（含 #47） | **391** 个对象（L1 #34307 → 23 FOB → …；无 `TUniteAuSolDescriptor`） | BFS |
| 正向闭包（含 #47） | **3** 个：`#47 → #48 / #49`，到此为止 | BFS |
| 全 VFS | 12,093 个 ndfbin 中**只有** `pc\ndf\patchable\gfx\everything.ndfbin` 命中，1 个 `#47` | `core/game_data.py` 复跑 |
| 历史层 | `data/orig/_ndfL_*.orig` 共 11 个层（48574…131544）：都只有 1 个 `#47`、同 offset、同 4 值 | 只读解析 |
| T-34-85M | **不可达**（`Unit_T34_85M #19914` 的 295 对象 BFS 无 #47/#48/#49/#34307） | BFS |

### 1.2 唯一引用链（全量扫描，不是示意）

```text
TUniteDescriptor ×23   Building_FOB_ANZ #20835 … Building_FOB_YUG #20857   (top=True)
  └─ Modules[6]  ← 0 基；Map { "Building": -> #34307 }
       └─ #34307 TBuildingModuleDescriptor      (全库唯一；top=False；被 23 条入边共享)
            ├─ ControllerName = "BuildingController"
            ├─ Margin = 750.0     DistanceToRoad = 5000.0
            ├─ BuildPolicy = 1    TypeBatiment = 16
            └─ BatimentPaths
                 └─ #47 TBatimentPaths     (全库唯一；top=True；offset 4445；88 B)
                      ├─ ByPass = List[1]      ──> #48 TNdfVectorList (top=False)
                      │                               VectorList = 4×Vector（方形）
                      ├─ FactoryEntry = List[1] ──> #49 TNdfVectorList (top=False)
                      │                               VectorList = 2×Vector（(0,0,-1)×2）
                      ├─ Radius = 7847.5   (Float32)
                      └─ Height = 2150.0   (Float32)
```

- #47 的直接入边只有 1 条（`#34307.BatimentPaths`）；#34307 的入边 23 条全部来自 FOB 的 `Modules[6]`，去重后目标只有 #34307；#48/#49 的入边各 1 条（#47 的 ByPass/FactoryEntry），出边 0。
- 对象表中 `#46 TModernWarfareTacticalGameRulesHelper → #47 → #48 → #49 → #50 TModernWarfarePlayerXPCalculatorDescriptor`（#47 88 B、#48 84 B、#49 52 B）。**#47 是 TOPO 成员；#48/#49 不是。** 这排布只是对象创建顺序，不代表语义。
- 全库 `TUniteDescriptor` 2,641 个，只有这 23 个 FOB 有 `Building` 槽；全库 `ControllerName="BuildingController"` 也只出现 1 次（就是 #34307）。没有 `TModuleSelector` 包它（值直接是 `TBuildingModuleDescriptor`）。

### 1.3 它是什么 / 不是什么

**确定的（数据可复算）**

- 它是**纯数据对象**，不是模块：没有 `ControllerName`、没有 `Selection`、不能挂到单位 `Modules` 上；只能作为 `TBuildingModuleDescriptor.BatimentPaths` 的目标被访问。
- 4 个字段全填：两个 `List<ObjectReference>` 路径槽（各只 1 项）与两个 Float32。RTTI/EXE 的字段类型也对上：`evector<refptr<TNdfVectorList>>`、`float`（见 §5）。
- 它位于全库唯一的 FOB Building 模块与全库唯一的 `TNdfVectorList` 几何之间：**是这两座“唯一实例”的咽喉**。

**推测（字段名 + 几何 + 引擎登记类型，未实测）**

- **ByPass** = 建筑占地/绕行多边形：4 点、首尾不重复（隐式闭合）、标准 XY 逆时针、边长 15695 的方形，中心 (537.5,0)、z=0。名字可两读（“绕行”或“旁路”），究竟是碰撞/寻路禁区、允许通道、放置净空还是仅编辑器预览，未知。
- **FactoryEntry** = 工厂入口路径/点列；但唯一值是两枚完全相同的 `(0,0,-1)`（零长度退化），且 FOB 不是工厂（不产兵）。所以它更像**未使用的占位/默认值**，不能仅凭名字断言它被读取。
- **Radius / Height** = 建筑路径体的两个尺寸量。Radius=7847.5 恰等于 ByPass 方形**半边长**（不是外接圆半径 11098.041）；Height=2150。具体用于放置净空、碰撞、寻路、选择、包围体还是渲染，未知。
- **单位**：本类没有实测单位说明。若只套 WGRD 通用距离候选 `raw×7/520=米`：ByPass 边长 **211.28 m**、Radius **105.64 m**、Height **28.94 m**、方形中心 x 偏移 **7.24 m**。不要当已证事实，也不要把候选米值写回 NDF。

### 1.4 它不是什么 / 容易混淆的邻居

| 名字 | 是什么 | 与本类的关系 |
|---|---|---|
| `TBuildingModuleDescriptor #34307` | FOB 的 Building 模块：`ControllerName='BuildingController'`、`BatimentPaths→#47`、`Margin=750`、`DistanceToRoad=5000`、`BuildPolicy=1`、`TypeBatiment=16` | **唯一直接引用者**；被 23 FOB 共享。那 4 个标量是它的字段，**不是本类的** |
| `TNdfVectorList #48 / #49` | 向量列表值对象：`#48` 4 点方形；`#49` `(0,0,-1)`×2 | 本类 2 个出边目标的下一层 |
| `TPositionModuleDescriptor #34306` | FOB 的 Position 模块：`Radius=13000`（≈175 m）、`InGeoDb=True`、`AddToHexagonMap=True` 等 | **另一个 Radius**（更大，不同对象/不同层）；别拿它当本类 Radius |
| `TCapturableModuleDescriptor.RadiusCapture` / Halo 半径 | 52000（≈700 m）/ 13000（≈175 m） | 占领、光环的半径；与建筑路径几何不是同一系统 |
| `TGfxDescriptorModifyLevelBuild` / `TUnitLevelBuildViewDescriptor` | FOB 的建造预览/LevelBuild 外观链（23×2 对象） | 另一条 FOB 链，**没有**指向 TBatimentPaths/TNdfVectorList |
| `TUniteAuSolDescriptor`（含 T-34） | 2,204 个普通地面单位 | 都没有 `Building` 槽，完全不可达 |
| `TBuildingPlacementModuleDescriptor` / `TBuildingModule` | 只在 RTTI/EXE 里出现的运行期名字 | 本 NDF schema 没有这些类的对象；不要和 `TBuildingModuleDescriptor` 混 |

---

## 2. 声明属性（4 个全填）

schema_reference 按字母序列出 `ByPass, FactoryEntry, Height, Radius`；PROP 表的真实 ID 顺序是 `ByPass 105 → Radius 106 → FactoryEntry 107 → Height 108`。

| 属性 | prop_id | 类型 | 填充 | 唯一值 | 一句话 |
|---|---:|---|---:|---|---|
| `ByPass` | 105 | `List`（元素 ObjectReference → TNdfVectorList） | 1/1 | `[#48]`；#48 = 4 点方形 | 最可能是建筑占地/绕行多边形（推测） |
| `Radius` | 106 | `Float32` | 1/1 | `7847.5` | = ByPass 半边长；外接圆半径是 11098.041 |
| `FactoryEntry` | 107 | `List`（元素 ObjectReference → TNdfVectorList） | 1/1 | `[#49]`；#49 = `(0,0,-1)`×2 | 工厂入口占位（退化，推测未被用） |
| `Height` | 108 | `Float32` | 1/1 | `2150.0` | 路径体高度（语义未测） |

### 2.1 `ByPass` — 引用列表 → TNdfVectorList #48

- **类型**：NDF `List`（0x11）；元素是 ObjectReference（0xBB…）→ class 14 `TNdfVectorList`。RTTI/EXE 为 `TPropertyFastAndDumbReadWriteField<evector<refptr<TNdfVectorList>>>`，运行时字段偏移 **+0xC**。
- **值**：`#47.ByPass = List[1] → #48`；#48 的 `VectorList` = `[(-7310.0,-7847.5,0.0), (8385.0,-7847.5,0.0), (8385.0,7847.5,0.0), (-7310.0,7847.5,0.0)]`。
- **几何**：x∈[-7310,8385]、y∈[-7847.5,7847.5]、z=0；边长 15695；中心 (537.5,0)；4 点**无重复闭合点**（隐式闭合）、标准 XY 下逆时针；四角到中心 11098.041。
- **怎么改**：表编辑器在“引用列表”这一层写 `refs:48`（数字 id）或 `json:[{"$ref":48}]`；`/unit` 对象页写 project 模块 id（如 `refs:tndfvectorlist_48`，需先把 FOB 导入 project）。不要写数字数组；改形状到下一层 `#48.VectorList` 写 `json:[{"$vec":[x,y,z]},…]`。原地改 = 23 座 FOB 全变；要改一座先整链克隆（§6）。
- **别忘了**：原版列表只有 **1 项**，多元素（多环/多段？只取首项？）和空列表的语义完全没测。

### 2.2 `Radius` — Float32 7847.5

- **值**：`7847.5`，全库唯一。`7847.5 = 15695 / 2`，正是 ByPass 方形**半边长**；四角的外接圆半径是 **11098.041**，所以它不是“方形的外接圆半径”。是否是内切圆/包围圆柱/寻路半径/近似尺寸未知。
- **候选换算**：`7847.5 × 7/520 ≈ 105.64 m`；反过来米→raw 要 ×74.285714。只是候选；未实测本类使用该口径。
- **别混**：同一条 FOB 链上 `TPositionModuleDescriptor.Radius=13000`（175 m）、halo 半径 13000 / 52000、`RadiusCapture=52000`（700 m）都是别的对象/层的值。
- **怎么改**：裸 Float32 raw；原地改 #47 会 23 座一起变。只改一座要先克隆 #34307 和 #47 并把目标 FOB 的 `Modules['Building']` 指到新的 #34307。原版只有这一档，没有“常见值范围”。

### 2.3 `FactoryEntry` — 引用列表 → TNdfVectorList #49

- **类型**：同 ByPass（List<ObjectReference> → TNdfVectorList；运行时字段偏移 **+0x1C**）。
- **值**：`#47.FactoryEntry = List[1] → #49`；#49 的 `VectorList = [(0.0,0.0,-1.0), (0.0,0.0,-1.0)]`：两个点完全相同、零长度退化、z=-1（不是 0）。
- **判断（推测）**：按字面是“工厂入口”点列；但 FOB 不是工厂（WGRD 的 FOB 是补给/可占领建筑，不产兵），且它的值是退化占位，像是**未使用的默认值**。为什么还写、引擎是否读，未知。
- **怎么改**：表编辑器引用列表写 `refs:49`（`/unit` 页写 `refs:tndfvectorlist_49`，需先导入 FOB 图）；要试点列就改 #49.VectorList；不要先入为主“修好”它。若要测试，先克隆单 FOB 链再改（BP-T3）。

### 2.4 `Height` — Float32 2150.0

- **值**：`2150.0`，全库唯一。名字直译“高度”；可能是建筑路径体高度/净空/碰撞高度/遮挡/相机/包围盒，具体未知。
- **候选换算**：`2150 × 7/520 ≈ 28.94 m`（不是 21.5 m，见 §8 勘误）。
- **怎么改**：裸 Float32 raw；与 Radius 一样共享在 #47。`TPositionModuleDescriptor` 没有高度字段，不要去找“Position 的高度”来对照。此字段没有任何官方说明。

---

## 3. 唯一实例 #47 全表

| 项 | 值 |
|---|---|
| id / class_id | **47** / 13 |
| offset / 记录长 | **4445** / **88 B**（4445–4533，下一对象 #48 从 4533 起） |
| top | **True**（TOPO 成员；#46 → #47 → #50 之间还有两个非顶层子对象） |
| 属性数 | 4（全填） |
| 名字字段 | 无 `ClassNameForDebug`、无 `_ShortDatabaseName` → 只能按 id 或链认 |
| `ByPass` | `List[1]` → **#48**（ObjectReference (48, 14)） |
| `Radius` | **7847.5**（float32 bits `0x45F53C00`） |
| `FactoryEntry` | `List[1]` → **#49**（ObjectReference (49, 14)） |
| `Height` | **2150.0**（float32 bits `0x45066000`） |
| 前/后对象 | #46 `TModernWarfareTacticalGameRulesHelper` → #47 → #48 `TNdfVectorList` → #49 `TNdfVectorList` → #50 `TModernWarfarePlayerXPCalculatorDescriptor` |

**原始对象记录（88 B，hex；小端）**：

```text
0d000000 69000000 11000000 01000000 09000000 bbbbbbbb 30000000 0e000000
6a000000 05000000 003cf545 6b000000 11000000 01000000 09000000 bbbbbbbb
31000000 0e000000 6c000000 05000000 00600645 abababab
```

- `0d000000`=class 13；`69000000`=prop 105（ByPass）；`11000000`=List；`01000000`=1 项；`09000000 bbbbbbbb`=Reference→ObjectReference；`30000000 0e000000`=目标 48、class 14；`6a000000`=prop 106（Radius）后的 `05000000`=Float32；`6b000000`=107（FactoryEntry），目标 49、class 14；`6c000000`=108（Height）；`abababab`=对象结束。

### 3.1 几何量（#48 方形 + #49）

| 量 | 值 |
|---|---|
| #48 x 范围 / 跨度 | `-7310.0 … 8385.0` / **15695.0** |
| #48 y 范围 / 跨度 | `-7847.5 … 7847.5` / **15695.0** |
| #48 z | `0.0`（4/4） |
| #48 中心 | `(537.5, 0.0)`（**不在原点**） |
| #48 绕序/闭合 | 标准 XY 下逆时针；4 点，首尾不重复（隐含闭合） |
| #48 四角到中心 | `11098.041`（外接圆半径） |
| 父 `Radius` / `Height` | `7847.5`（半边长）/ `2150.0` |
| #49 | `(0.0,0.0,-1.0)` ×2，零长度退化 |

> 所有 float 都是 float32 可精确表示（-7310、8385、7847.5、2150、-1），解码无舍入噪声。

---

## 4. 引用关系与共享

### 4.1 入/出边总表

| 方向 | 边 | 数量 | 备注 |
|---|---|---:|---|
| 入 #47 | `TBuildingModuleDescriptor #34307.BatimentPaths → #47` | **1** | #34307 全库唯一（top=False，offset 5052655，88 B） |
| 入 #34307 | `TUniteDescriptor.Modules[6]{"Building"} → #34307` | **23** | 23 座 FOB 全 top=True；全库只有这 23 个 TUniteDescriptor 有 Building 槽 |
| 出 #47 | `ByPass[0] → TNdfVectorList #48`、`FactoryEntry[0] → TNdfVectorList #49` | **2** | 列表各 1 项 |
| 入 #48 / #49 | `#47.ByPass[0]` / `#47.FactoryEntry[0]` | 各 1 | 两对象 top=False，无出边 |

### 4.2 23 座共享 FOB（#20835–#20857）

```text
Building_FOB_ANZ #20835      Building_FOB_CAN #20836      Building_FOB_CHINE #20837
Building_FOB_CZ #20838       Building_FOB_DK #20839       Building_FOB_FIN #20840
Building_FOB_FR #20841       Building_FOB_HOL #20842      Building_FOB_ISR #20843
Building_FOB_ITA #20844      Building_FOB_JAP #20845      Building_FOB_NK #20846
Building_FOB_NOR #20847      Building_FOB_OTAN #20848     Building_FOB_POL #20849
Building_FOB_RDA #20850      Building_FOB_RFA #20851      Building_FOB_ROK #20852
Building_FOB_SA #20853       Building_FOB_SWE #20854      Building_FOB_UK #20855
Building_FOB_Varsovie #20856 Building_FOB_YUG #20857
```

- 23/23：`Modules` 长度 23；`Building` 在 **0 基索引 6**；key = `"Building"`；value 直接是 `#34307`（不是 `TModuleSelector`）；`ControllerName="BuildingController"` 全库只在 #34307 出现。
- 反向传递闭包（含 #47）= **391**：L0 #47(1) → L1 #34307(1) → L2 23 FOB → L3 66（`TLimitationPerUnit` 56、`TUnitSpawnInfos` 5、`TShowRoomNdfDeckPack` 3、`TAllUnits` 1、`TShowRoomDeckSerializer` 1）→ L4 295（`TWargameNationDeck` 288、`TShowRoomNdfDeck` 3、`TEugBListPBaseClass` 3、`TIASkirmishDescriptor` 1）→ L5 4（`TShowRoomNdfDeckManager`、`TWargameDecks`、`TIASkirmishList`、`TEugBListPBaseClass` 各 1）→ L6 `TEugBDicoPBaseClass` 1。**没有 `TUniteAuSolDescriptor`**；这些只是牌组/限制/生成表等对 23 个 FOB 的引用，不是本类直接消费者。
- 正向：`#47 → #48/#49` 结束（3 个对象，含自己）。
- T-34：`Unit_T34_85M #19914` BFS 295 对象，**0 命中**；2,204 个 `TUniteAuSolDescriptor` 都没有 Building 槽。只有 FOB 链可达。

---

## 5. EXE / RTTI 静态证据（只读，未运行游戏）

- **RTTI**（`re_rtti.txt`）：L6764 `.?AVTBatimentPaths@Eugen@@`；L6773 `TProperty<evector<refptr<TNdfVectorList>>, TBatimentPaths>`；L6736 `TPropertyTraits<evector<refptr<TNdfVectorList>>>`；L6791 `TPropertyFastAndDumbReadWriteField<evector<refptr<TNdfVectorList>>>`；L506 `TPropertyFastAndDumbReadWriteField<float>`；L8361–8364 `TBatimentPaths` 的 Traits/refptr 包装。L8438 的 `TBuildPolicy::Type` 字段属于相邻类 `TBuildingModuleDescriptor`。
- **类/构造函数**：类名 `TBatimentPaths` @file 0x15A426C → VA 0x19A4E6C；push xref 0xA736E3 位于取单例/注册函数 0xA73680（全局 `[0x2035C58]`；alloc **0x5C**；ctor **0xA77F00**）。ctor 写 vtable `0x19A4DF0`（RTTI 解析回 `.?AVTBatimentPaths@Eugen@@`），清零 0xC/0x1C/0x2C 三组 evector 三连字段（每组 0x10 B）与 0x3C/0x40 两 float，并在 0x44–0x4C 写 `+FLT_MAX`、0x50–0x58 写 `−FLT_MAX`（像尚未计算的 3D 包围盒 min/max 哨兵）。
- **字段注册函数 0xA79490**（按顺序）：

| 名字 | 偏移 | helper / 属性 vtable | 类型 |
|---|---:|---|---|
| `ByPass` | +0xC | 0xA6D300 / 0x19A53FC | `TPropertyFastAndDumbReadWriteField<evector<refptr<TNdfVectorList>>>` |
| `Radius` | +0x3C | 0x544860 / 0x194F214 | `TPropertyFastAndDumbReadWriteField<float>` |
| `Vision`, `MultiPathParking`, `ParkingExit`, `ParkingEntryLarge`, `ParkingEntrySmall`, `Runway` | （未给偏移） | 0xA6D960 / 0x19A51BC | `TProperty<evector<refptr<TNdfVectorList>>, TBatimentPaths>` |
| `FactoryEntry` | +0x1C | 0xA6D300 / 0x19A53FC | 同 ByPass |
| `Height` | +0x40 | 0x544860 / 0x194F214 | float |
| `FactoryExit` | （未给偏移） | 0xA6D960 / 0x19A51BC | 同 Vision 组 |

- **7 个运行期路径名**（`Vision`、`MultiPathParking`、`ParkingExit`、`ParkingEntryLarge`、`ParkingEntrySmall`、`Runway`、`FactoryExit`）在 EXE 里确实以 `TProperty<evector<refptr<TNdfVectorList>>, TBatimentPaths>` 登记，但**不在本 NDF 的 PROP 表**（只有 4 个声明属性），126,019 个对象里也没有任何对象写它们。对象大小 0x5C 只容纳 3 组 evector 三连字段（0xC/0x1C/0x2C），所以这些名字未必是独立存储字段。它们是引擎侧保留/别名/旧版机场、工厂等建筑的槽位，为什么只导出 4 个属性未知（见 §9）。
- **相邻类旁证**：`TBuildingModuleDescriptor` 运行期注册 0xC45680 里 `BatimentPaths` @0x18、`Margin` @0x1C、`DistanceToRoad` @0x20、`BuildPolicy` @0x24（enum `TBuildPolicy`）、`TypeBatiment` @0x28，与 NDF 的 #34307 六字段完全对应。
- **没有找到直接消费者**：`re_xrefs.pkl` 里 `ByPass` 的另一个 xref 0xDC0756 属于另一类的注册函数（周围是 KeyMapping/Handler/VideoFile），不是 TBatimentPaths 的读取点。`ByPass/Radius/Height` 的实际运行时消费未定位。

---

## 6. 怎么用 / 怎么改

### 6.1 定位

- `/unit` 对象页逐层点（**当前 `data/editor/project.json` 只导入了 T-34，没导入 FOB**；想在 /unit 看这条链先 `python core\unit_editor.py import-unit Building_FOB_ANZ`）：`Building_FOB_ANZ #20835` → `Modules[6] Building` → `TBuildingModuleDescriptor #34307` → `BatimentPaths` → `TBatimentPaths #47` → `ByPass[0]` / `FactoryEntry[0]` → `TNdfVectorList #48/#49` → `VectorList[i]`。
- 表编辑器：按类 `TBatimentPaths` 打开只有 **1 行 #47**；`TBuildingModuleDescriptor` 也 1 行、`TNdfVectorList` 2 行。三者都没有 `ClassNameForDebug` / `_ShortDatabaseName`，按 id 或链认。
- 它不是模块；没有 `TModuleSelector`、没有 `ControllerName`。不要尝试把它加进单位的 Modules。

### 6.2 全局改（所有 FOB 一起）

1. 备份 `data/ndf/everything.ndfbin`（或走项目统一测试/写回流程）。
2. **两套编辑语法别混**：
   - 表编辑器（`/api/row/<id>/set` → `table_store.parse_text`）：引用列表写 `refs:48` / `refs:49`，标量写裸数字，原始 JSON 是 `json:[{"$ref":48}]`。`refs:` / `json:` 语法见 `docs/TABLE_EDITOR.md` L108/L130 与 `core/table_store.py`。
   - `/unit` 对象页（`set_prop` → `unit_editor.parse_value`）：认 **project 模块 id** 而不是 NDF 数字 id。导入 `Building_FOB_ANZ` 后模块 id 是 `tbuildingmoduledescriptor_34307` → `tbatimentpaths_47` → `tndfvectorlist_48` / `tndfvectorlist_49`；引用写 `@tbatimentpaths_47`，列表写 `refs:tndfvectorlist_48`，标量写裸数字。语法见 `docs/UNIT_EDITOR.md` L82/L112。
   - 两边都别用 `nums:` 写引用列表，也不要把 `@48` 当数组元素（`@` 是单个引用）。
3. 改几何到下一层：`TNdfVectorList #48.VectorList` 用 `json:[{"$vec":[-7310.0,-7847.5,0.0]}, …]`；不要写 2 个 float、不要丢 z。例：缩成 ±2000 的方形 → `json:[{"$vec":[-2000.0,-2000.0,0.0]},{"$vec":[2000.0,-2000.0,0.0]},{"$vec":[2000.0,2000.0,0.0]},{"$vec":[-2000.0,2000.0,0.0]}]`。
4. 保存后重载 NDF / 重启游戏（缓存策略未测）。任何原地改动都会改 23 座 FOB（全阵营、全部模式）。

### 6.3 只改一座 FOB（逐层克隆）

整条链都是共享件（#34307、#47、#48、#49 各只有 1 个实例）：

1. clone `#34307 TBuildingModuleDescriptor` → `D'`；
2. clone `#47 TBatimentPaths` → `P'`，设 `D'.BatimentPaths = P'`；
3. clone `#48` → `V1'`、clone `#49` → `V2'`，设 `P'.ByPass=[V1']`、`P'.FactoryEntry=[V2']`；
4. 改 `P'.Radius / P'.Height` 或 `V1'.VectorList`；
5. 在目标 FOB 的 `Modules` 列表里找到 key=`Building` 的 Map（现在 23 座都是 0 基索引 6），只把它的值从 `#34307` 改成 `D'`；
6. 校验新 id/引用后重载，对比该 FOB 与其它 FOB。

> `clone_module` / 对象页的 clone 只浅拷一个对象，不深拷 children；`core/deep_clone.py` 的 `CLONE_CLASSES` 白名单不含 `TBuildingModuleDescriptor` / `TBatimentPaths` / `TNdfVectorList`，自动 deep clone 单位不会带走这三层。自己逐层 clone 并手动 repoint 是最稳妥的。新的 `TBatimentPaths` 是否要进 TOPO 未测（原 #47 top=True）；新的 `TNdfVectorList` 应保持被 ByPass/FactoryEntry 引用（top=False），不要留成孤儿。

### 6.4 单位与形状

- 原 #48：4 点、无首尾重复、z=0、逆时针。要改形状，保持 4 点以上、同一绕向、z=0；不要擅自加重复闭合末点。三角形、凹形、多列表、空列表都没有原版样本（BP-T4 未做）。
- 若套通用 `raw×7/520=米` 候选：ByPass 边长 15695 → 211.28 m；Radius → 105.64 m；Height → 28.94 m。`raw = 米 × 74.285714`。未实测前不要把它当已证单位。

---

## 7. 坑（Pitfalls）

1. **共享面很大**：任何对 #47、#48、#49 的原地修改都会改 23 座 FOB（全阵营/全模式）。只改一座必须逐层 clone #34307→#47→#48/#49 并把该 FOB 的 `Modules['Building']` 指到新 #34307。
2. **只 clone #47 不够**：23 座 FOB 都指同一个 #34307，必须先换掉目标 FOB 的 Building 槽。`clone_module` 是浅拷贝；`core/deep_clone.py` 的 CLONE_CLASSES 不含这三层。
3. **它不是模块**：没有 ControllerName/Selection/TModuleSelector；`Margin`、`DistanceToRoad`、`BuildPolicy`、`TypeBatiment` 都是 #34307 的字段，不是本类。
4. **ByPass/FactoryEntry 是 List<ObjectReference>**：表编辑器写 `refs:48` / `json:[{"$ref":48}]`（数字 id）；`/unit` 页写 `refs:tndfvectorlist_48` / `json:[{"$ref":"tndfvectorlist_48"}]`（project 模块 id）。不要写 `nums:` 或把 `@48` 当元素。点列在下一层 `#48/#49.VectorList` 的 `json:[{"$vec":[…]}…]` 里。
5. **Radius/Height 是 raw Float32**：别把 105.64 / 28.94 这类米候选值写回。
6. **Radius=7847.5 是方形半边长，不是外接圆半径**（外接圆 11098.041）；同 FOB 链上 `Position.Radius=13000`、halo 13000/52000、`RadiusCapture=52000` 是别的对象，别混。
7. **#49 是退化占位**：两枚相同 `(0,0,-1)`，FOB 不是工厂；不要先入为主“修好”它，先按 BP-T3 测。
8. **单位/轴/局部原点未证**：中心是 (537.5,0) 不是原点；z=0 是原件；raw 不是米；不要拿 raw×7/520 当已证。
9. **闭合/绕序**：原版 4 点首尾不重复、隐含闭合、逆时针；不要假定凹形/逆序/重复点都正常（BP-T4 未做）。
10. **唯一实例/唯一取值**：全库只有 1 个 TBatimentPaths、1 个 #48 形状、1 个 #49 值；没有分布、没有缺省样本。别编“常见值/多档位”。#47 无名字，只能按 id 或 FOB 链认。
11. **#47 top=True、#48/#49 top=False**：克隆时不要制造孤儿/错误顶层；新的 TBatimentPaths 是否必须进 TOPO 未测。
12. **EXE 的 7 个额外路径名**（Vision…FactoryExit）不在 NDF schema 中；NDF 是严格 schema（对象只能带本类声明的属性），不要往 #47 硬写它们。
13. **T-34 及 2,204 个 TUniteAuSolDescriptor 完全不可达**；不要拿 T-34 对象页/闭包验证。
14. **跨档数字勘误**：`TNdfVectorList` 深档把 15695/7847.5/2150 写成 157.0/78.5/21.5 m（那是 raw÷100），按它自己引用的 raw×7/520 应为 211.28/105.64/28.94 m。引用前统一口径。

---

## 8. 证据与跨档勘误

- `data/reports/schema_reference.json` → `TBatimentPaths`：objects=1；`ByPass` List 1/1 fill 1.0 samples `['List[1]']` meaning `通道（直译）`；`FactoryEntry` List 1/1 `['List[1]']` meaning `工厂/页签entry（直译，含未确认词：entry）`；`Height` Float32 1/1 `['2150.0']` meaning `高度`；`Radius` Float32 1/1 `['7847.5']` meaning `半径`。自动释义只是字面直译，不作语义证据。
- `core/ndf.py` 只读解析 `data/ndf/everything.ndfbin`：375 类 / 1,996 属性 / 126,019 对象；`TBatimentPaths` class_id 13，4 个声明属性；唯一实例 #47（offset 4445、88 B、top=True、4/4 填、无名字）。对象顺序与原始记录见 §3。
- 全量递归扫描 126,019 个对象（385,812 条 ObjectReference 边）：#47 入边 1 条、出边 2 条；#34307 入边 23 条（全部 FOB `Modules[6]`）；#48/#49 入边各 1 条、出边 0。
- 全 VFS 复跑（`core/game_data.py`）：12,093 个 `.ndfbin`（21 层 / 20.8 MB，errors=0，约 9.7 s），只有 `pc\ndf\patchable\gfx\everything.ndfbin` 命中 1 个 #47；VFS 的 everything 与本地 sha256 相同（`6b829a65…9dc2c8`）。
- 11 个历史层 `_ndfL_48574/49125/49964/58710/59095/59638/68335/72352/116084/130278/131544.orig`：本类全都只有 #47、同 offset/top/四值；对象总数 115,093→126,019 变化但本类未变。
- RTTI / EXE 静态证据见 §5（re_rtti 行号、vtable、ctor、字段偏移、7 个额外路径名、相邻类注册）。
- `docs/UNIT_SCHEMA.md` L498：`| TBatimentPaths | 1 | 4 | ByPass, FactoryEntry, Height, Radius |`；L525 `TBuildingModuleDescriptor`；`data/schema/unit_schema/class_schema_all.json` 同计数；`component_audit.json` 示例 id [47]、`missing_count=4`（是文档缺失，不是实例缺失）；`property_classification.json` 旧分类 mobility/clone（未采信语义）。
- 旧文档/社区：`docs/modules/03-visual.md`、`05-identity-logic.md`、`00-overview.md` grep `TBatimentPaths|ByPass|FactoryEntry` 0 命中；`docs/NDF_DATA_GRAMMAR.md` 无本类；WGRD Mod Toolkit `parameters/*.md` 全文 grep 无本类；rd_mod docs 仅 `DATA_MODEL.md` L111「Building | TBuildingModuleDescriptor | 23 | FOB 等建筑」；web_search 无本类语义资料（3DM ModdingSuite 截图仅有类名；namu wiki 只说 FOB 要离开增援道路，与 DistanceToRoad 相符，不是本类的 ByPass/Radius 证据）。
- 其它深档：`TUniteDescriptor.md` L287/L440/L504（FOB Building 槽）、`TGfxDescriptorModifyLevelBuild.md` L50/L223/L236/L264、`TBuildingModuleDescriptor.json`（batch32 同期；其反向闭包 389 是不把 #47/#34307 自己算入的口径，本档含 #47 为 391）。

> **⚠️ 跨档勘误（请 lead 复核）**：`docs/modules/deep/TNdfVectorList.md` L68/L127/L230 写「按 raw×7/520：15695≈157.0 m、Radius≈78.5 m、Height≈21.5 m」——这三个数实际是 **raw÷100**（156.95 / 78.475 / 21.5），不是 raw×7/520；按该档自己引用的通用公式应为 **211.28 / 105.64 / 28.94 m**（同句 Margin 750→10.1、DistanceToRoad 5000→67.3 又用了 7/520，口径混了）。`TNdfVectorList.json` 的相应 evidence/key_fields 也沿用了这三个数。本档不沿用错误数字，建议 lead 统一更正。

---

## 9. 未解问题（Open Questions）

1. **ByPass 的运行时用途**：建筑占地/放置碰撞多边形、寻路绕行/禁区、选择框，还是仅编辑器预览？引擎按多边形顶点判定还是只读 Radius？
2. **Radius 的语义与单位**：为什么恰好=ByPass 半边长而不是外接圆半径（11098.041）？近似包围圆柱、寻路半径还是别的？改 ByPass 后是否必须同步 Radius？
3. **Height 的语义**：2150 是建筑模型高、碰撞/净空高度、遮挡/视线、相机高度还是内部包围盒？为什么是这个值？
4. **FactoryEntry 的语义**：工厂入口点列、入口-出口成对、两点连线（门）还是朝向？为何两点完全相同 (0,0,-1)？FOB 不是工厂，它是否完全未被读取？
5. **坐标/单位/轴/原点**：中心 (537.5,0) 不是 (0,0)；z=0 是否贴地？#49 的 z=-1 表示什么？raw×7/520=米只是通用候选。
6. **列表语义**：ByPass/FactoryEntry 能放几项？原版各 1 项；多个 TNdfVectorList 是多环/多段还是只取首项？空列表/1–2 点/显式闭合/反序会怎样？
7. **7 个运行期额外名字**：Vision、MultiPathParking、ParkingExit、ParkingEntryLarge、ParkingEntrySmall、Runway、FactoryExit 为什么以 `TProperty<evector<refptr<TNdfVectorList>>, TBatimentPaths>` 登记却不在 NDF PROP 表？它们是否对应 3 组 evector 槽（0xC/0x1C/0x2C），是别名、计算属性，还是其它建筑（机场/工厂）用的槽位？
8. **相邻枚举**：TBuildingModuleDescriptor 的 TypeBatiment=16、BuildPolicy=1（enum TBuildPolicy::Type）具体枚举成员是什么？与 ByPass/Radius/Height 如何配合？
9. **缺省行为**：只有 1 个实例且 4 字段全填，没有缺省样本。ctor 把 Radius/Height 初始化为 0，NDF 缺省时是否沿用 0、±FLT_MAX 的 bbox 初值是否保留，未测。
10. **为何 23 个 FOB 共用完全相同几何**（不按阵营/模型差异）？设计还是遗留？
11. **top/TOPO 语义**：克隆的新 TBatimentPaths 是否必须进 TOPO（原 top=True）？#48/#49 的嵌套地位、对象顺序是否影响引擎读取/存档？
12. **“ByPass”的两读**：是障碍物轮廓（绕行）还是可通行路径（通过）？只能靠部署/寻路实验判定。
13. **另一处 ByPass 注册**（0xDC0756）属于哪个类？目前看是另一类的字段注册（KeyMapping/Handler/VideoFile），与 TBatimentPaths 无关；仍未定位本类的运行时读取点。

---

## 10. 实验规格（全部 not_run，待统一测试通道；本档未启动游戏）

| id | status | what | 判读 |
|---|---|---|---|
| **BP-T1-bypass-footprint** | not_run | 备份后只改 #48（最安全先用 BP-T5 的单 FOB 克隆链）：A 缩成 ±2000 的 4 点方形（4000×4000，z=0）；B 改三角形 `(0,0,0),(12000,0,0),(6000,10000,0)`。部署 Building_FOB_ANZ #20835 与 Building_FOB_RDA #20850，看放置预览/可视脚印/净空/能否贴近障碍或道路、普通单位能否穿过原方形区域、警告。 | 净空/寻路阻挡随 #48 变 → ByPass 被当占地/绕行多边形；全无变化 → 可能不读多边形、只读 Radius 或仅编辑器预览。三角形也判是否按顶点序。 |
| **BP-T2-radius-height** | not_run | 在只影响一座 FOB 的克隆链（D'/P'）上分别：A Radius 7847.5→3000；B →15695；C Height 2150→500；D →5000。每次只改一项；观察部署净空/碰撞/选择圈/镜头/遮挡，及 ByPass 与 Radius 的联动。 | Radius 变影响放置/碰撞/选择范围 → 记下对应半边长、外接圆半径还是 Position.Radius=13000；Height 无感 → 可能未消费或仅内部/渲染（阴性也记录）。 |
| **BP-T3-factory-entry** | not_run | 只在克隆链上改 #49.VectorList：A `[(0,0,0),(10000,0,0)]`；B `[(0,0,-1),(0,5000,-1)]`；C 复刻 #48 大方形。各次部署并建好 FOB，看建成动画、补给/援军生成点、门/朝向、单位出入、加载警告或崩溃。 | FOB 不是工厂，可能完全无变化（退化 (0,0,-1)×2 像占位）；若被读取则会看到生成/位置/朝向/报错差异。 |
| **BP-T4-list-cardinality-shape** | not_run | 在克隆 #47 上：A ByPass 放两个 TNdfVectorList（clone #48 成 #48b）；B 空列表；C #48.VectorList 改为 1 点 / 2 点 / 首尾重复的 5 项 / 反向绕序（每次一项）。观察加载警告/崩溃/放置/寻路 footprint。 | 多元素=多轮廓/多段还是只取首项；空/点数不足是否拒绝或崩溃；隐式闭合与绕序是否被接受。 |
| **BP-T5-sharing-isolation** | not_run | A 原地把 #48 缩成小方形，比较 ANZ #20835 与 RDA #20850 是否同变。B 逐层克隆 #34307→D'、#47→P'、#48→V1'、#49→V2'（D'.BatimentPaths=P'，P'.ByPass=[V1']，P'.FactoryEntry=[V2']），只把 RDA #20850 的 Modules[6] 值从 #34307 改成 D'；改 V1'.VectorList，比较 ANZ 原版与 RDA 克隆。 | A 23 座同变 → 共享成立；B 只有 RDA 变 → 隔离可行；其余也变或都不变 → 引用漏接/引擎缓存/仍读原 #47。 |
| **BP-T6-units-axis** | not_run | 克隆链只把 #48 改矩形 x∈[-2600,2600]、y∈[-5200,5200]、z=0（raw）；用地图坐标/已知宽度量 footprint 宽高；再改旋转 90° 的矩形，并单独把一角 z 改成 ±5000。 | 若实测 5200 raw≈70 m → 支持 raw×7/520=米；≈52 m（raw÷100）→ 另一口径；z 改无变化 → 只读 x/y。记录中心偏心是否局部原点偏移。 |

**实验安全**：#47/#48/#49 全 FOB 共享；所有改动先备份、只改单点、记录原值、逐项恢复；最好先在单 FOB 克隆链上做。本档未启动游戏、未改 NDF。

---

## 11. 查过什么（来源）

- `data/reports/schema_reference.json`、`ndf_dictionary.json`（classes[237]）、`schema_classes.json`、`data/schema/unit_schema/class_schema_all.json`。
- `data/ndf/everything.ndfbin` 只读（`core/ndf.py`、`core/ndf_explore.py`、`core/nest_graph.py`）；全 VFS 扫描 `core/game_data.py`；11 个历史 `data/orig/_ndfL_*.orig`。
- `docs/modules/DEEP_PLAN.md` §2；`docs/UNIT_SCHEMA.md` L498/L525；`docs/NDF_DATA_GRAMMAR.md` §1.2；`docs/TABLE_EDITOR.md` L108/L130；`docs/UNIT_EDITOR.md` L82/L112；`docs/UNIT_AUTHORING_GUIDE.md` L453/L467–473。
- `docs/modules/deep/TNdfVectorList.json` / `.md`；`TUniteDescriptor.md` / `.json`；`TGfxDescriptorModifyLevelBuild.md`；`TBuildingModuleDescriptor.json`（batch32 同期）。
- `archive/shelved/reverse_engineering/re_rtti.txt`（L506、L6736、L6764、L6773、L6791、L8361–8364、L8438）；`re_xrefs.pkl`；`data/orig/WarGame3.exe.orig` 只读（pefile 2024.8.26 + capstone 5.0.7）。
- `archive/shelved/projects/editor/zh_labels.json`、`archive/shelved/tools_legacy/editor_zh_labels.py`（“建筑路径”）；`archive/shelved/bigmek_data/schema/component_audit.json`、`property_classification.json`（旧浅层参考）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（全文 grep 无本类）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L111、`combat_map_creation.md`（FOB 仅玩法上下文）。
- Web：`web_search`（`TBatimentPaths`、`BatimentPaths Wargame`、`BuildingController Wargame Red Dragon modding`、FOB placement radius）——无本类语义资料；3DM ModdingSuite 页面只有 NDF 树里的 `TBatimentPaths` 类名；namu wiki 的“FOB 要离开增援道路”只支持相邻 `DistanceToRoad` 的语境。
