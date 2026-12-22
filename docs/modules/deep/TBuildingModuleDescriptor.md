# TBuildingModuleDescriptor · 建筑模块描述符（深度档案）

> 状态：**needs_test** ｜ 置信度：**确定**（结构/计数/引用/值只读复算确定；四个标量的运行时语义与 TBatimentPaths 用途未实测，推断处标“推测”）
> 作者：`deep-buildingmodule` ｜ 更新：2026-12-22 ｜ 未启动游戏、未改 NDF
> 数据口径：`data/ndf/everything.ndfbin`（375 类 / 1,996 声明属性 / 126,019 对象）；同一对象的值与 `archive/builds/pre-restore/everything_live.ndfbin` 一致
> 机器可读：[TBuildingModuleDescriptor.json](../../../data/modules/deep/TBuildingModuleDescriptor.json)

---

## 0. 一句话

**TBuildingModuleDescriptor 是 FOB 的 `Building` 建筑模块：全库唯一实例 `#34307` 被 23 座 `Building_FOB_*` 的 `TUniteDescriptor.Modules[6]{"Building"}` 直接共享；它把 `ControllerName='BuildingController'`、`TBatimentPaths #47`（ByPass 4 点方形 #48 / FactoryEntry #49 / Radius 7847.5 / Height 2150.0）与 `Margin=750.0`、`DistanceToRoad=5000.0`、`BuildPolicy=1`、`TypeBatiment=16` 绑在一起，服务 FOB 的建筑放置/占地相关行为（逐字段运行时效果未测）。原地改它 = 23 座 FOB 全变。**

---

## 1. 它做什么

### 1.1 数据事实一览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TBuildingModuleDescriptor`（状态表中文名“建筑模块描述符”，group=other） | `schema_reference.json`、`deep_state.json` |
| class_id（everything） | **94** | `core/ndf.py` 只读解析 |
| 声明属性 | **6 个**：`ControllerName`(562)、`BatimentPaths`(563)、`Margin`(564)、`DistanceToRoad`(565)、`BuildPolicy`(566)、`TypeBatiment`(567) | 同上 |
| 实例 | **1 个**：`#34307` | 同上 |
| 每个实例的属性数 | 6（6/6 声明属性全写；无空属性、无额外属性） | 同上 |
| top 标记 | **0/1 top=True**（#34307 top=False；不在 TOPO 顶层表） | `ndf.top_objects` |
| 对象位置/大小 | offset **5,052,655**，**88 B** | 对象相邻 offset |
| ObjectReference 出边 | **1 条**：`BatimentPaths → TBatimentPaths #47` | 属性递归扫描 |
| ObjectReference 入边 | **23 条**：23 个 `TUniteDescriptor.Modules[6]{"Building"}` → #34307 | 递归遍历 126,019 个对象 |
| 后代对象 | 3 个（#47 TBatimentPaths、#48/#49 TNdfVectorList） | BFS |
| 反向闭包 | 389 个对象（含 23 个 FOB；其余为牌组/限制/生成表） | 反图 BFS |
| `ControllerName` 唯一性 | `"BuildingController"` 全库只出现 **1 次**（就是本对象）；没有 TModuleSelector 使用它 | 全库 ControllerName 值统计 |
| 值 | ControllerName=`BuildingController`、BatimentPaths=`#47`、Margin=`750.0`、DistanceToRoad=`5000.0`、BuildPolicy=`1`、TypeBatiment=`16` | 值解码 |

### 1.2 唯一引用链（全量扫描，不是示意）

```text
TUniteDescriptor ×23   Building_FOB_ANZ #20835 … Building_FOB_YUG #20857   (top=True)
  └─ Modules[6]{"Building"}      ← Modules 是 List<Map>；0 基索引 6，键 "Building"
       └─ #34307 TBuildingModuleDescriptor      (全库唯一 1 个；23 条入边共享)
            ├─ ControllerName  = "BuildingController"   (TableString, STRG[13026])
            ├─ Margin          = 750.0                  (Float32)
            ├─ DistanceToRoad  = 5000.0                 (Float32)
            ├─ BuildPolicy     = 1                      (Int32; RTTI enum TBuildPolicy::Type)
            ├─ TypeBatiment    = 16                     (Int32)
            └─ BatimentPaths   → TBatimentPaths #47     (top=True, offset 4445)
                 ├─ ByPass[0]      → #48 TNdfVectorList (top=False, offset 4533; 4×Vector3)
                 ├─ FactoryEntry[0]→ #49 TNdfVectorList (top=False, offset 4617; 2×Vector3)
                 ├─ Radius = 7847.5  (Float32)
                 └─ Height = 2150.0  (Float32)
```

- **#34307 的入边只有这 23 条**，全部来自 `TUniteDescriptor`，全部走 `Modules[6]{"Building"}`；去重目标只有 #34307。
- 23 座 FOB 的 23 个槽（0 基）：`TypeUnit, Flags, Position, Inflammable, LinkTeam, Experience, Building, Supply, Capturable, Damage, TargetCoordinatorModule, Visibility, ScannerConfiguration, Scanner, GhostManager, ApparenceModel, Halo, Cadavre, IAStratModule, Debug, Selection, CompanyUnit, StateEngine`。`Building` 是 0 基第 6 项，也是 5 个“直挂描述符”（不自带 selector）之一。
- 无 `TModuleSelector` 引用 #34307；**没有** `Building` 的 Default/filter/条件分支。
- 23 个 FOB 的 Modules 都 23 项、都同构；`Building_FOB_ANZ #20835` 的 `Modules` 第 7 项即 `{"Building": -> #34307}`。

### 1.3 引擎证据（哪些是确定的）

- **RTTI**（`archive/shelved/reverse_engineering/re_rtti.txt`）：
  - L8424 `.?AVTBuildingModuleDescriptor@IA@Eugen@@`；L8425 `.?AVTBuildingModule@IA@Eugen@@` → 存在描述符与运行时 `TBuildingModule` 类（RTTI 中没有 `TBuildingController`）。
  - L8437 `TPropertyFastAndDumbReadWriteField<refptr<TBatimentPaths>>` → `BatimentPaths` 的字段类型是 `TBatimentPaths` 的引用指针。
  - L8438 `TPropertyFastAndDumbReadWriteField<W4Type@TBuildPolicy@IA@Eugen>`、L8365–8366 `TPropertyTraits<W4Type@TBuildPolicy@IA@Eugen>` → `BuildPolicy` 的 C++ 类型是枚举 `TBuildPolicy::Type`（4 字节底层），不是普通整数。
- **EXE 字符串**（`data/orig/WarGame3.exe.orig` 只读）：`TBuildingModuleDescriptor` @`0x15bf9c0`，同一簇里 `BatimentPaths` @`0x15bf9dc`、`DistanceToRoad` @`0x15bf9ec`、`TypeBatiment` @`0x15bf9fc`（本类独有的 4 个属性名）；`0x15a5834` 是字符串 `BuildingControllerName`（包含 `BuildingController` 子串，不是独立的控制器类名）；`0x159a8c8` 为 `BuildPolicy`，旁边 `0x159a8bc` 为 `RoadPolicy`（另一张参数名表，不能当 BuildPolicy 的枚举成员）。`ControllerName`、`Margin` 是复用字符串，不在这个簇里。
- **模块格式**：描述符自带 `ControllerName`，因此它可以作为“直挂描述符”直接放进 `Modules` 的 Map 值里，而不是像 WorkManager 那样用 `TModuleSelector` 包装；全库 `ControllerName="BuildingController"` 只出现 1 次，证实本对象是唯一来源。
- **`BuildPolicy` 是枚举类型**这一点由 RTTI 直接支持；**枚举成员名/数值含义**没有证据（见 §9）。

### 1.4 语义推断与证据边界

**确定的（数据可复算）**：类只有 6 个字段；唯一实例；23 个 FOB 共享；`BatimentPaths → #47 → #48/#49` 的唯一链；`#47` 的 `ByPass/FactoryEntry/Radius/Height` 数值；RTTI 中 `TBuildingModule` 运行时类与 `TBuildPolicy::Type` 枚举类型。

**推测（字段名 + 上下文 + FOB 玩法常识，未实测）**：

- `ControllerName="BuildingController"` 让引擎在工作时使用运行时 `TBuildingModule`；这是模块描述符的通用约定，但本类没有逐行反编译的调用证据。
- `Margin=750.0` 是建筑占地的**放置余量/净空**（与其它单位/建筑/边界的距离，或脚周边界的外扩）；`DistanceToRoad=5000.0` 是**离道路的最小距离/净距**门槛。这两个名字与 `TBatimentPaths #47`（ByPass 方形、Radius、Height）一起，像是 FOB 部署校验的参数包。社区玩法的“FOB 要避开增援道路、不要压在道路上”与此相容，但并不给字段单位/阈值。
- `BuildPolicy=1` 是**建造/放置策略枚举**的当前成员；`TypeBatiment=16` 是**建筑类型/类别号**。全库没有第二个值可对照；`_BatimentDepot` 符号只是弱线索（23 个 FOB 的 LevelBuild SymbolName 都以它结尾），不能证明 `16=Depot`。
- `BatimentPaths.ByPass` 是占地/绕行多边形，`FactoryEntry` 是入口路径（对 FOB 很可能是退化占位），`Radius/Height` 是外接尺寸辅助；这些属于 `TBatimentPaths #47` 的语义，**不是本类字段**。

**没有字段级社区文档**：WGRD Mod Toolkit 的 `parameters/units.md`、`decks.md` 全文 grep `BuildingModuleDescriptor|BuildingModule|BuildingPaths|BatimentPaths|TypeBatiment|BuildPolicy` 无命中；rd_mod docs 只有 `DATA_MODEL.md` L111 一行 `| Building | TBuildingModuleDescriptor | 23 | FOB 等建筑 |`。web_search 查 `"TypeBatiment"`、`"TBuildingModuleDescriptor"`、`"DistanceToRoad" "Batiment"` 等未找到字段说明（详见 §8）。

### 1.5 它不是什么 / 容易混淆的邻居

| 名字 | 是什么 | 与本类的关系 |
|---|---|---|
| `TBatimentPaths #47` | 4 个字段：`ByPass`(→#48)、`FactoryEntry`(→#49)、`Radius=7847.5`、`Height=2150.0`；top=True | **父对象**（本类 `BatimentPaths` 的唯一目标）。`Radius/Height/ByPass/FactoryEntry` **不是**本类字段（见 §2.7） |
| `TNdfVectorList #48/#49` | 只装 `VectorList` 的辅助值对象：#48 四点方形，#49 两个 `(0,0,-1)` | 本类链上的孙对象；语义归 `TNdfVectorList` 深档 |
| `TBuildingModule`（运行时类） | RTTI 中的运行时模块类 | 描述符被引擎实例化后对应它（推测）；不是 NDF 对象；本档案无其实例数据 |
| `TModuleSelector` | 带 `ControllerName/Default/Selection` 的模块选择器 | **不用于 Building**：全库没有 BuildingController selector；`Modules[6]{"Building"}` 的值是直挂 #34307 |
| `TBuildingHaloModuleDescriptor` | 无此 NDF 类（EXE 里有旧字符串 `BuildingHaloModuleDescriptor`）；FOB `Halo` 槽是 `TModuleSelector #34314`（23 条入边） | 不要按名字混淆（`TBuilding` 前缀） |
| `TUnitLevelBuildViewDescriptor #94082` / `TGfxDescriptorModifyLevelBuild` | FOB 的 LevelBuild 外观/施工几何链（ApparenceModel 分支） | 另一条 FOB 链；与本类无 NDF 引用边，也不通过 `TBatimentPaths` 引用 |
| `Supply` 槽（#34308→#47203 TModuleModernWarfareSupplyDescriptor） | FOB 补给容量 16,000 | 与 `Building` 槽并列的另一模块；**改本类不会改补给容量** |
| `Capturable #21279→#34816`、`Damage #34309→#47204`、`Position #34306` | FOB 的可占领、耐久、占地（Position.Radius=13000） | 另外的模块对象；不是本类字段 |
| T-34（`Unit_T34_85M #19914`） | `TUniteAuSolDescriptor` | 没有 Building 槽；全库 2,204 个 `TUniteAuSolDescriptor` 都没有 |

---

## 2. 声明属性（全部 6 个）

`schema_reference.json` → 6 个 `props`：`ControllerName`(TableString, used 1/1)、`BatimentPaths`(ObjectReference, 1/1)、`Margin`(Float32, 1/1)、`DistanceToRoad`(Float32, 1/1)、`BuildPolicy`(Int32, 1/1)、`TypeBatiment`(Int32, 1/1)；`objects=1`、`fill=1.0`。

| prop_id | 属性 | schema 类型 | 实际 NDF 类型/值 | 唯一值 |
|---:|---|---|---|---|
| 562 | `ControllerName` | TableString | TableString，STRG[13026] | `"BuildingController"` |
| 563 | `BatimentPaths` | ObjectReference | ObjectReference `(47, 13)` | `-> TBatimentPaths #47` |
| 564 | `Margin` | Float32 | Float32，0x443b8000 | `750.0` |
| 565 | `DistanceToRoad` | Float32 | Float32，0x459c4000 | `5000.0` |
| 566 | `BuildPolicy` | Int32 | Int32，RTTI: enum `TBuildPolicy::Type` | `1` |
| 567 | `TypeBatiment` | Int32 | Int32 | `16` |

### 2.1 `ControllerName`（TableString）

- **值**：`"BuildingController"`（`n.strings[13026]`）。
- **含义**：模块控制器名/调度键，类似其它模块的 `*Controller`。RTTI 有 `TBuildingModuleDescriptor` 与 `TBuildingModule`，没有 `TBuildingController`。全库 67 个类声明 `ControllerName`，但 `BuildingController` 这个值只出现 1 次（#34307 本身），也没有任何 `TModuleSelector` 用该值。
- **坑**：`schema_reference` 的 sample 写 `"13026"`（STRG 下标），不是控制器名。不要把下标写进表编辑器；也不要改成运行时类名 `TBuildingModule` 或别的 controller。

### 2.2 `BatimentPaths`（ObjectReference → TBatimentPaths）

- **值**：`#47 TBatimentPaths`，原始 `(object_id=47, class_id=13)`；`#47` top=True、offset 4445。
- `#47` 四个属性：
  - `ByPass`：List len 1 → `#48 TNdfVectorList`，4 个 Vector3：`(-7310.0,-7847.5,0.0)`、`(8385.0,-7847.5,0.0)`、`(8385.0,7847.5,0.0)`、`(-7310.0,7847.5,0.0)`（15695×15695 方形；中心 (537.5,0)，不是原点；首尾不重复/隐式闭合）。
  - `FactoryEntry`：List len 1 → `#49 TNdfVectorList`，2 个相同 Vector3 `(0.0,0.0,-1.0)`。
  - `Radius=7847.5`、`Height=2150.0`（Float32，内联值）。
- **含义**：FOB 的占地/路径几何包；ByPass 可能驱动放置碰撞/绕行/禁区，FactoryEntry 可能是入口/占位，**未实测**。
- **改法**：只改标量可继续共用 #47；改 #47 的任何字段或 #48/#49 的向量才需要逐层 clone（见 §5.3）。**不要**把 `Radius` 当本类字段。

### 2.3 `Margin`（Float32）

- **值**：`750.0`（raw 0x443b8000），全库唯一值。
- **含义（推测）**：建筑占地的放置余量/净空。注意 `Margin` 这个属性名在 `schema_reference` 的 375 类里只有本类声明，不是通用 UI Margin（这一点支持它是建筑专属的净空/边距字段）。
- **单位**：未证。机械套 `raw×7/520=米` → 10.10 m；按 cm（×0.01）→ 7.5 m。两者都只是候选（见 §9）。
- **改法**：先 clone #34307→D' 并只重接一个 FOB，测试 0/1500/5000/20000；原地改 = 23 座全变。

### 2.4 `DistanceToRoad`（Float32）

- **值**：`5000.0`（raw 0x459c4000），全库唯一值；全库只有本类声明此属性。
- **含义（推测）**：FOB 部署时离道路的最小距离/净距门槛。字段名直译 + 社区玩法（FOB 不要压路/要离开增援道路；FOB 碰撞体积大）与此相容，但社区无字段级说明；距离是从中心、轮廓还是圆形半径量，对哪种道路生效，是否只在部署阶段校验，均未知。
- **单位**：未证。候选 `raw×7/520` → 67.31 m；×0.01 → 50 m。
- **改法**：先在 clone 上扫 0/1000/2500/10000/20000 并实测距道路多少米；原地改影响 23 座 FOB。

### 2.5 `BuildPolicy`（Int32；RTTI: enum `TBuildPolicy::Type`）

- **值**：`1`（全库唯一值）。
- **含义**：RTTI L8438/L8365 显示字段类型为 `TBuildPolicy::Type` 枚举（4 字节整型），说明它是策略枚举而非普通计数；推测控制建造/放置策略。**枚举成员名与值映射未知**：全库只有一个值 1，没有 0/2 样本；EXE 的 `BuildPolicy`/`RoadPolicy` 字符串是参数名，不证明枚举成员。
- **改法**：当作不透明枚举测试 0、2、3、-1，每次只改一个 FOB 的克隆；不要当 bool，不要臆测 `0=关`。

### 2.6 `TypeBatiment`（Int32）

- **值**：`16`（全库唯一值）；全库只有本类声明此属性。
- **含义（推测）**：建筑类型/类别编号（可能用于摆放规则、AI 或运行时分类）。没有第二个值，也没有枚举表；23 个 FOB 的 LevelBuild `SymbolName` 全为 `<国>_BatimentDepot` 只是弱线索，不能证明 `16=Depot`。
- **改法**：clone #34307→D' 逐值试 0、1、15、17、255，观察可部署/外观/补给/AI；不要与 `TypeUnitValue` 等混淆。

### 2.7 “Radius 等”不属于本类：`TBatimentPaths #47` 的 4 个字段

| #47 字段 | 值 | 备注 |
|---|---|---|
| `ByPass` | List[1] → `TNdfVectorList #48` | 4 点方形 15695×15695，z=0；中心偏移 (537.5,0)；隐式闭合（首尾不重复） |
| `FactoryEntry` | List[1] → `TNdfVectorList #49` | 两枚相同 `(0,0,-1)`；退化，可能是占位（未证） |
| `Radius` | `7847.5` | = 方形半边长；不是外接圆半径（外接 ≈11098.041）；是否用于放置/圆形碰撞未知 |
| `Height` | `2150.0` | 高度；是否用于遮挡/碰撞未知 |

> **schema 以 `TBuildingModuleDescriptor` 条目为准：本类只有 6 个属性，`Radius/Height` 是 `TBatimentPaths #47` 的。** 题目里提“Radius 等”时不要写进本类 key_fields。

---

## 3. 唯一实例 `#34307` 全表

| 字段 | 值 |
|---|---|
| id | 34307 |
| class_id / 类 | 94 / `TBuildingModuleDescriptor` |
| top | false（0/1 top=True；全库 top 对象 30,258 个） |
| offset / 字节数 | 5,052,655 / 88 B |
| 对象前/后 | `#34306 TPositionModuleDescriptor`（offset 5052547） / `#34308 TModuleSelector`（offset 5052743） |
| 属性 | 6 个，全部声明属性均已填；无省略 |
| ControllerName | `BuildingController`（STRG 13026） |
| BatimentPaths | → `#47`（原始 `(47,13)`） |
| Margin | 750.0 |
| DistanceToRoad | 5000.0 |
| BuildPolicy | 1 |
| TypeBatiment | 16 |

**原始字节（88 B，按对象 offset 起的 hex）**：

```text
5e000000 32020000 07000000 e2320000 33020000 09000000 bbbbbbbb 2f000000
0d000000 34020000 05000000 00803b44 35020000 05000000 00409c45 36020000
02000000 01000000 37020000 02000000 10000000 abababab
```

- 结构：`4 B class_id=94` + 6 条属性 + `4 B 终止符 0xABABABAB` = 88 B。
- 562 `TableString`：type 7 + STRG 索引 13026 → `"BuildingController"`。
- 563 `ObjectReference`：type marker 9 + 0xBBBBBBBB + `(id=47, class_id=13)` → `TBatimentPaths #47`。
- 564/565 `Float32`：`0x443b8000`=750.0、`0x459c4000`=5000.0。
- 566/567 `Int32`：1、16。

---

## 4. 引用关系与共享

### 4.1 入/出边总表

| 方向 | 边 | 数量 | 备注 |
|---|---|---:|---|
| 出 #34307 | `BatimentPaths → TBatimentPaths #47` | 1 | 唯一 ObjectReference 出边；原始 `(47,13)` |
| 出 #47 | `ByPass[0] → #48`、`FactoryEntry[0] → #49` | 2 | 两个 List 各 1 项；#47 另有内联 Radius/Height |
| 出 #48/#49 | 无 | 0 | 只有 `VectorList`（内联 Vector3） |
| 入 #34307 | 23 × `TUniteDescriptor.Modules[6]{"Building"} → #34307` | 23 | source id #20835–#20857，全部 top=True；去重 target 1 个 |
| 入 #47 | `#34307.BatimentPaths → #47` | 1 | 唯一入边 |
| 入 #48 | `#47.ByPass[0] → #48` | 1 | 唯一入边 |
| 入 #49 | `#47.FactoryEntry[0] → #49` | 1 | 唯一入边 |

- **无** `TModuleSelector` 入边；**无**其它类（包括 `TUniteAuSolDescriptor`）直接引用 #34307。
- **传递反向闭包** 389 个对象 = 23 个 FOB + 366 个上游：`TWargameNationDeck` 288、`TLimitationPerUnit` 56、`TUnitSpawnInfos` 5、`TEugBListPBaseClass` 4、`TShowRoomNdfDeck` 3、`TShowRoomNdfDeckPack` 3、`TAllUnits` 1、`TWargameDecks` 1、`TEugBDicoPBaseClass` 1、`TIASkirmishList` 1、`TIASkirmishDescriptor` 1。这些是牌组/限制/生成表经 FOB 的间接引用，不是直接消费者。

### 4.2 23 个共享 FOB（`Building_FOB_*`，id #20835–#20857）

| id | ClassNameForDebug | MotherCountry |
|---:|---|---|
| 20835 | `Building_FOB_ANZ` | ANZ |
| 20836 | `Building_FOB_CAN` | CAN |
| 20837 | `Building_FOB_CHINE` | CHI |
| 20838 | `Building_FOB_CZ` | TCH |
| 20839 | `Building_FOB_DK` | DAN |
| 20840 | `Building_FOB_FIN` | FIN |
| 20841 | `Building_FOB_FR` | FR |
| 20842 | `Building_FOB_HOL` | HOL |
| 20843 | `Building_FOB_ISR` | ISR |
| 20844 | `Building_FOB_ITA` | ITA |
| 20845 | `Building_FOB_JAP` | JAP |
| 20846 | `Building_FOB_NK` | NK |
| 20847 | `Building_FOB_NOR` | NOR |
| 20848 | `Building_FOB_OTAN` | US |
| 20849 | `Building_FOB_POL` | POL |
| 20850 | `Building_FOB_RDA` | RDA |
| 20851 | `Building_FOB_RFA` | RFA |
| 20852 | `Building_FOB_ROK` | ROK |
| 20853 | `Building_FOB_SA` | SA |
| 20854 | `Building_FOB_SWE` | SWE |
| 20855 | `Building_FOB_UK` | UK |
| 20856 | `Building_FOB_Varsovie` | URSS |
| 20857 | `Building_FOB_YUG` | YUG |

- 这 23 个全是 `TUniteDescriptor`，top=True，Modules 长度 23，`Building` 都在 0 基索引 6；23/23 同参（因为就是同一个 #34307）。
- 全库 `TUniteDescriptor` 2,641 个，只有这 23 个带 `Building` 槽。全库 `TUniteAuSolDescriptor` 2,204 个，0 个带 `Building`。
- 上游 FOB 链（不是本类字段）：FOB 牌面在 TUniteDescriptor 本体；Supply 16,000 容量、Capturable、Damage、Position/Range 等各在别的槽。

### 4.3 同块邻居（#34304–#34317，23 座 FOB 的共享/私有模块混排区）

对象表中的顺序是：`#34304 TModuleSelector` → `#34305 TFlagsModuleDescriptor` → `#34306 TPositionModuleDescriptor` → **#34307 TBuildingModuleDescriptor** → `#34308 TModuleSelector` → … → `#34317 TModuleSelector`。

| id | 类 | 入度 | top |
|---:|---|---:|---|
| 34304 | TModuleSelector (TypeUnit) | 1 | False |
| 34305 | TFlagsModuleDescriptor | 23 | False |
| 34306 | TPositionModuleDescriptor | 23 | False |
| **34307** | **TBuildingModuleDescriptor** | **23** | **False** |
| 34308 | TModuleSelector (Supply) | 23 | False |
| 34309 | TModuleSelector (Damage) | 23 | False |
| 34310 | TModuleSelector (Visibility) | 24 | False |
| 34311 | TModuleSelector (ScannerConfiguration) | 23 | False |
| 34312 | TModuleSelector (Scanner) | 23 | False |
| 34313 | TModuleSelector (ApparenceModel) | 1 | False |
| 34314 | TModuleSelector (Halo) | 23 | True |
| 34315 | TModuleSelector (Cadavre) | 23 | False |
| 34316 | TModuleSelector (IAStratModule) | 46 | False |
| 34317 | TModuleSelector (CompanyUnit) | 1 | False |

> 由此可知 **FOB 的共享面远不止 #34307**：Flags/Position/Supply selector/Damage selector/Visibility/ScannerConfiguration/Scanner/Halo/Cadavre/IAStratModule 等也都被 23 家（或更多）共用。只改一座 FOB 时不要随手改这些邻居。

---

## 5. 怎么用 / 怎么改

### 5.1 定位

- `/unit` 对象页：`Building_FOB_ANZ #20835` → 模块表 `Building`（`Modules[6]`，`#34307`）→ `TBuildingModuleDescriptor #34307` → `BatimentPaths` → `TBatimentPaths #47` → `ByPass[0]`（#48） / `FactoryEntry[0]`（#49）。
- 表编辑器：按类 `TBuildingModuleDescriptor` 打开只有 1 行（#34307）。本类无 `ClassNameForDebug`/`_ShortDatabaseName`，只能认 id/链位置；对象页自带的 6 个直属属性就是本节全部 key_fields。
- 注意：`Building` 是 `TUniteDescriptor.Modules` 的**槽名**，不是类名；`TBuildingModuleDescriptor` 的对象页里没有 `Modules`。

### 5.2 全局改（23 座 FOB 一起）

1. 备份（测试档/副本；本档不做）。
2. 打开 `TBuildingModuleDescriptor #34307` 的 6 个属性，直接改 `Margin` / `DistanceToRoad` / `BuildPolicy` / `TypeBatiment` 之一；或直接克隆后改。改 `ControllerName` 不建议。
3. 只改 #34307 的标量 → 23 个 FOB 的同一个 Building 值全部变（因为只有一个对象）。**不要以为“只改了一个字段所以只影响 ANZ”**。
4. 保存/按项目流程写回，重新载入；`Margin/DistanceToRoad` 是 raw 数值，不要直接填“米”（见 §9 的候选换算）。
5. 要改几何（`ByPass/Radius/Height`）需要改 `#47` 或 `#48/#49`；这些也不止一处共享，见 §5.3。

### 5.3 只改一座 FOB（clone 链）

**只改标量**（Margin/DistanceToRoad/BuildPolicy/TypeBatiment）：

1. `clone-module` #34307 → `D'`（`core/unit_model.py` 的 `clone_module` **只浅拷贝一个对象**，引用的 #47 仍共享，这没问题）。
2. 在 D' 上改标量。
3. 在目标 FOB（例如 #20835）的 `Modules` 中找到键 `"Building"` 的那一项，把值 #34307 改成 D'；其余 22 个 FOB 不动。
4. `check`/写回/重载；确认只是目标 FOB 的 Building 变了。

**连几何一起改**（ByPass 方形、Radius、Height、FactoryEntry）：

1. clone `#34307`→`D'`、`#47`→`P'`、`#48`→`V1'`、`#49`→`V2'`（逐层；`clone_module` 不会自动深拷贝 children）。
2. 设 `D'.BatimentPaths = P'`；`P'.ByPass = [V1']`；`P'.FactoryEntry = [V2']`（保持 `ByPass`/`FactoryEntry` 各 1 项；List<Map> 与 List<ObjectReference> 的形态别改错）。
3. 只编辑 `V1'`/`V2'` 的 `VectorList`；`P'.Radius` / `P'.Height` 也在 P' 上改。
4. 把目标 FOB 的 `Modules[6]{"Building"}` 从 #34307 改指 D'；其余 22 个 FOB 仍走原链。
5. 参考 `TNdfVectorList` 深档 TVL-01/TVL-03/TVL-04（它们的克隆链与本处相同；不要把这个测试当成已执行）。

### 5.4 加 / 删 Building 模块

- **加**：`Modules` 是 `List<Map<TableString,ObjectReference>>`；在一个单位的 `Modules` 中插入单键 Map `{"Building": -> #34307}`（或 clone D'）。**不是** `TModuleSelector`；没有 `Default`/`Selection` 可填。23 个原版 FOB 都已直接带该槽（索引 6），别重复加。
- **删**：删除键为 `"Building"` 的那条 Map。删除后 FOB 是否还能部署/是否崩溃 **未测**（TBMD-06）；沙盒前先备份。
- 本类没有 filter/条件分支；不要尝试按 `Selection` 条件配置 Building。

### 5.5 相关但不在本类

| 想改什么 | 去哪里改 |
|---|---|
| FOB 补给容量 16,000 | `Supply` 槽 selector #34308 → `TModuleModernWarfareSupplyDescriptor #47203` 的 `SupplyCapacity`（社区 ModDB 教程就是改这个） |
| 可占领半径 52000 | `Capturable` 槽 #21279 → #34816 的 `RadiusCapture` |
| 耐久 30 | `Damage` 槽 #34309 → #47204（Common #58906） |
| FOB 占地/位置 | `Position` 槽 #34306（`Radius=13000`、`InGeoDb=True`、`AddToHexagonMap=True`）— 也 23 家共享 |
| 外观/施工几何 | `ApparenceModel` 槽 → `TGfxDescriptorModifyLevelBuild`/`TUnitLevelBuildViewDescriptor #94082`（独立链） |
| FOB 牌面/国籍/价格/名字 | `TUniteDescriptor` 本体 + `TypeUnit`/`Label` 等槽（不归本类） |
| 改 ByPass 内点 | `TBatimentPaths #47.ByPass[0]` → `TNdfVectorList #48.VectorList`（先 clone 链） |

---

## 6. 坑（Pitfalls）

1. **共享面最大**：全库只有一个 #34307，23 座 FOB 的 `Modules[6]{"Building"}` 全指向它。原地改哪怕“只试一下 Margin”也同时改 23 座（全阵营、全部模式）。只改一座必须 clone #34307 并把那个 FOB 的 Building 值改到克隆体。
2. **BatimentPaths 也是共享层**：#47 唯一，ByPass→#48、FactoryEntry→#49 也各只有 1 个。只改四个标量不必克隆 #47，可继续共用；要改几何必须逐层 clone #34307 → #47 → #48/#49 再重接。`clone_module` 是浅拷贝，不自动克隆引用对象。
3. **`Radius`/`Height`/`ByPass`/`FactoryEntry` 不是本类字段**：它们是 `TBatimentPaths #47` 的 4 个字段；本类 schema 只有 6 个属性。把 Radius 写进本类 key_fields 是错的。
4. **schema 的 sample 陷阱**：`schema_reference.json` 的 `ControllerName` 样例是 `"13026"`，那是 TableString 的 STRG 下标；真值必须 `n.strings[13026]` → `"BuildingController"`。不要把 13026 当控制器名。
5. **`Modules` 是 List<Map<TableString,ObjectReference>>**，每个元素一个单键 Map；不是一整张 Map，也不是 TModuleSelector 列表。Building 槽当前所有 FOB 都是索引 6，但应**按 key "Building"**找；按 index 改可能在别的单位错槽。值是直挂描述符 #34307，不是 selector。
6. **Building 是直挂而非 selector**：全库没有 `ControllerName='BuildingController'` 的 TModuleSelector；不要找 Default/filter/Selection，也不要造一个 selector 包 #34307。
7. **ControllerName 值空间里只有 `"BuildingController"`（1 次）**：不要改成 C++ 类名 `TBuildingModule`，不要加/改大小写，不要写索引。RTTI 有 TBuildingModule 但没有 TBuildingController；改错的后果未测。
8. **`BuildPolicy` 是枚举，不是 bool**：RTTI 证明是 `TBuildPolicy::Type`（int 底层）；全库只有值 1，枚举成员名/含义未知。`TypeBatiment=16` 也没有第二值/枚举表；`_BatimentDepot` 只是弱线索。
9. **单位未证**：`Margin=750.0`、`DistanceToRoad=5000.0` 以及 #47 的几何数字没有文档单位。若按 `raw×7/520=米`：15695→211.28 m、Radius→105.64 m、Height→28.94 m、Margin→10.10 m、DistanceToRoad→67.31 m；若按 cm（×0.01）：156.95 m、78.48 m、21.5 m、7.5 m、50 m。`TNdfVectorList.md` 将 15695 写成 ≈157 m 又归因 raw×7/520，口径自相矛盾（157 来自 ×0.01）；**不要引用为已证**。
10. **别把 Building 当 Supply**：FOB 的 16,000 补给容量在 Supply 槽（#34308→#47203）；Capturable/Damage/外观各在别的槽；改本类不会改补给量。
11. **top=False 不是问题**：top 仅表示是否进入 TOPO 顶层表（#47 top=True，#48/#49 top=False）；认对象用 id，不按名字（本类无 ClassNameForDebug）。向量列表也是嵌套对象，克隆后保持被引用，别造孤儿。
12. **写回时核对对象引用**：目标 FOB 的 Building Map 的 ObjectReference 必须指向 D'（对象 id 为新 id，class_id 应为 94）；`D'.BatimentPaths` 必须指向 P'（class_id 13）。别只 clone 不重接。
13. **文档不一致（仅记录，未改其它文件）**：`docs/modules/deep/TUniteDescriptor.md` L442 仍把 #34305 Flags、#34306 Position、#34308 Supply selector、#34309 Damage selector、#34310 Visibility、#34311 ScannerConfig、#34312 Scanner、#34313 Apparence selector、#34315 Cadavre selector、#34317 CompanyUnit 写成“私有如 …”；同文档 L189 和本次入边扫描显示其中大多为 23 家共享（#34305 23、#34306 23、#34308 23、#34309 23、#34310 24、#34311 23、#34312 23、#34314 23、#34315 23），只有 #34304/#34313/#34317 等入边 1。只有 #34307 已确认属本类共享；那段列表建议 lead 复核。
14. **坏掉的引用类型**：`BatimentPaths` 原始 tuple 的第二个 u32 是 class_id（13=TBatimentPaths）；别把它误当“序号/版本”。如果工具只保留 id 不改 class_id 也要验证。

---

## 7. 证据（只读复算，可重复）

- `schema_reference.json → TBuildingModuleDescriptor`：`objects=1`；6 个 props：BatimentPaths(ObjectReference)、BuildPolicy(Int32)、ControllerName(TableString)、DistanceToRoad(Float32)、Margin(Float32)、TypeBatiment(Int32)；全部 `used=1,total=1,fill=1.0`；samples `["-> TBatimentPaths"]`、`["1"]`、`["13026"]`、`["5000.0"]`、`["750.0"]`、`["16"]`。
- 本地 `data/ndf/everything.ndfbin`（全量只读）：126,019 objects / 375 classes / 1,996 declared props / 30,258 top objects；`TBuildingModuleDescriptor` class_id **94**、**1** 对象；声明 prop_id 562–567，全部在 #34307 出现 1 次（6/6 = 100%）。
- #34307：top=False、offset 5,052,655、88 B；原始 hex 见 §3。与 `archive/builds/pre-restore/everything_live.ndfbin` 中同一 id 的 6 个值完全一致。
- 值：`ControllerName=n.strings[13026]="BuildingController"`；`BatimentPaths=(47,13)`；`Margin=750.0`；`DistanceToRoad=5000.0`；`BuildPolicy=1`；`TypeBatiment=16`。每个属性的去重值数都是 1。
- 入边扫描（遍历全部对象的所有 List/Map/MapList/ObjectReference）：命中 #34307 的边 23 条，全部 source class `TUniteDescriptor`、id #20835–#20857、path `Modules[6]{"Building"}`、source top=True；distinct sources 23、distinct targets 1；无其它类/路径入边。23 个 FOB 的名字见 §4.2。
- `ControllerName` 全库值统计：`BuildingController` 只出现 1 次（就是 #34307 本身），TModuleSelector 中 0 次。对照 `FlagsController` 19 次等——本类按 controller 值区分。
- 出边：解析 #34307 的 6 个属性只得到 1 条 ObjectReference（→#47）；BFS 后代 `{#47, #48, #49}`。`#47` top=True、offset 4445，4 个 props：ByPass=List[1]→#48、FactoryEntry=List[1]→#49、Radius=7847.5、Height=2150.0；#48 offset 4533（4 个 Vector3）、#49 offset 4617（2 个 Vector3，均 (0,0,-1)）。
- 反图 BFS（含自身）：389 个对象 = 23 TUniteDescriptor + TWargameNationDeck 288 + TLimitationPerUnit 56 + TUnitSpawnInfos 5 + TEugBListPBaseClass 4 + TShowRoomNdfDeck 3 + TShowRoomNdfDeckPack 3 + TAllUnits 1 + TWargameDecks 1 + TEugBDicoPBaseClass 1 + TIASkirmishList 1 + TIASkirmishDescriptor 1；没有 TUniteAuSolDescriptor。
- 邻居入度（同一次扫描）：#34305 23、#34306 23、#34308 23、#34309 23、#34310 24（23 FOB + 1 个 TUniteAuSolDescriptor）、#34311 23、#34312 23、#34314 23（top=True）、#34315 23、#34316 46；#34304/#34313/#34317 各 1。
- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：L8424 `TBuildingModuleDescriptor@IA@Eugen`；L8425 `TBuildingModule@IA@Eugen`；L8437 `TPropertyFastAndDumbReadWriteField<refptr<TBatimentPaths>>`；L8438 `TPropertyFastAndDumbReadWriteField<W4Type@TBuildPolicy@IA@Eugen>`；L8365–8366 `TPropertyTraits<W4Type@TBuildPolicy@IA@Eugen>` / `TAbstractTypedPropertyTraits<HHW4Type@TBuildPolicy@IA@Eugen>`。无 TBuildingController。
- EXE 字符串（`data/orig/WarGame3.exe.orig`）：`TBuildingModuleDescriptor` @0x15bf9c0、`BatimentPaths` @0x15bf9dc、`DistanceToRoad` @0x15bf9ec、`TypeBatiment` @0x15bf9fc；`BuildingControllerName` @0x15a5834（包含 `BuildingController` 子串）；`BuildPolicy` @0x159a8c8、`RoadPolicy` @0x159a8bc。
- 跨档：`TUniteDescriptor.md` L189 列 `Building #34307(23)` 为共享；L287 记录 Building 6 个数；L442 有“私有”列表矛盾（见 §6.13）。`TGfxDescriptorModifyLevelBuild.md` L49–50 写 23 座 FOB 共享 #34307→#47。`TNdfVectorList.md` §4.2/§7 写 23 个 FOB 的 Modules["Building"] 指向 #34307。`UNIT_SCHEMA.md` L498/L525 仅列类计数/属性名。
- 旧浅层文档：`03-visual.md`、`05-identity-logic.md`、`06-misc.md`、`00-overview.md` grep `BuildingModule`/`BatimentPaths` 0 命中（Building 一词只见于 FOB 牌面、视觉资源名、Cadavre KillAsBatiment 等）。
- 社区：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L111：`| Building | TBuildingModuleDescriptor | 23 | FOB 等建筑 |`（唯一命中）。WGRD Mod Toolkit `parameters/units.md`、`decks.md` 0 命中；rd_mod docs 其它文件 0 命中。
- Web：`web_search` 查 `"TypeBatiment"`、`"DistanceToRoad" "Batiment"`、`"TBuildingModuleDescriptor" OR "TBuildingModule" Eugen`、`github wargame "BuildingModuleDescriptor"` 等：无字段级资料；只找到一般 FOB 玩法/放置提示（见 §8）。这些数据/文档证据与实测无关，`status=needs_test`。

---

## 8. 查过什么（来源）

- `data/reports/schema_reference.json` → `TBuildingModuleDescriptor`、`TBatimentPaths`（objects=1；字段/used/fill/samples）。
- `data/ndf/everything.ndfbin` 只读解析（`core/ndf.py`；`core/ndf_explore.py` 的结构同源）；同对象与 `archive/builds/pre-restore/everything_live.ndfbin` 对照。
- `docs/modules/DEEP_PLAN.md` §2、`docs/NDF_DATA_GRAMMAR.md` §1.2/§4.2、`docs/UNIT_SCHEMA.md` L498/L525、`docs/UNIT_AUTHORING_GUIDE.md` §3.2/§6。
- 旧浅层：`docs/modules/00-overview.md`、`03-visual.md`、`05-identity-logic.md`、`06-misc.md`（grep BuildingModule/BatimentPaths：0 条本类条目）。
- 同项目深档：`docs/modules/deep/TNdfVectorList.md`（完整 #47→#48/#49 链与 TVL-01…05）、`docs/modules/deep/TUniteDescriptor.md`（L189/L287/L442）、`docs/modules/deep/TGfxDescriptorModifyLevelBuild.md`（L49–50）。
- `archive/shelved/reverse_engineering/re_rtti.txt`（L8365–8366、L8424–8425、L8437–8438）；`data/orig/WarGame3.exe.orig` 只读字符串（0x15bf9c0、0x15a5834、0x159a8bc/0x159a8c8）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L111（唯一社区数据模型命中）；`archive/research/rd_mod-src` 其它 docs、`WGRD-Mod-Toolkit-src/.../docs/parameters/units.md`、`decks.md`（全文 grep，无命中）。
- Web（社区玩法背景，不是字段证据）：
  - [ウォーゲーム：レッドドラゴン/戦闘団構成（ja.namu.wiki）](https://ja.namu.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84:%20%EB%A0%88%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4/%EC%A0%84%ED%88%AC%EB%8B%A8%20%EA%B5%AC%EC%84%B1#4)：FOB 是开战前部署的固定建筑；提示应避开增援点的道路。
  - [战争游戏红龙：矛与盾 后勤补给篇（知乎）](https://zhuanlan.zhihu.com/p/23514800677)：FOB 最好沿公路但直接压在公路上会挡住道路，碰撞体积大。
  - [Soubi4 mod（ModDB）](https://www.moddb.com/mods/soubi4)：社区用 NDF 编辑器改 FOB 的 SupplyCapacity（16000 容量所在）。
- web_search 查询词：`"TypeBatiment"`、`"DistanceToRoad" "Batiment"`、`"TBuildingModuleDescriptor" OR "TBuildingModule" Eugen`、`github wargame "BuildingModuleDescriptor"`、`WarGame Red Dragon FOB placement distance road minimum`、`Wargame Red Dragon FOB placement rules road`、`Wargame Red Dragon FOB 部署 离公路 距离`：均无字段级技术文档。

---

## 9. 未解问题（Open Questions）

1. **四个标量的精确运行时语义**：Margin 是放置净空/外扩/寻路余量中的哪一种？DistanceToRoad 是“离道路最小距离”还是别的阈值？BuildPolicy 控制什么（是否可建造/建造类型/许可）？TypeBatiment 是分类号、位掩码还是表索引？均未实测。
2. **BuildPolicy 枚举成员名/数值映射**：RTTI 只给出枚举类型 `TBuildPolicy::Type`；全库只观测到 1，没有 0/2/… 样本；EXE 的 `BuildPolicy`/`RoadPolicy` 字符串不能证明成员。
3. **TypeBatiment=16 的含义**：没有第二个值，也没有导出枚举表；23 个 FOB 的 `*_BatimentDepot` 符号只算弱线索，不能证明 16=Depot，也不能证明与外观/摆放相关。
4. **量纲/原点**：`Margin`、`DistanceToRoad`、`TBatimentPaths` 的 raw 数值无文档单位。raw×7/520 候选与 cm 候选差 2 倍；TNdfVectorList 深档内的 15695→157 m 与其声明的换算口径不一致。需要 TBMD-01/TVL-04 实测。
5. **DistanceToRoad 的测距起止/范围**：从中心、ByPass 轮廓、Radius 圆缘还是 Margin 外扩缘量？哪些道路类型（铺装/土路/桥/增援路线）生效？是否只在部署阶段校验？
6. **BatimentPaths 哪部分被引擎消费**：ByPass 是放置占地/寻路障碍/放置禁区，FactoryEntry 是否会被读（FOB 不是工厂，两点还完全相同），Radius/Height 与 ByPass 的优先级如何？属 `TBatimentPaths`/`TNdfVectorList` 深档与 TBMD-07。
7. **模块的必需性与可移植性**：删除 Building 项/删除 BatimentPaths 引用后 FOB 还能否部署/载入？把本类加给非 FOB 单位（如 TUniteAuSolDescriptor）会怎样？未测。
8. **ControllerName 的调度方式**：RTTI 有 TBuildingModule 而没有 TBuildingController，`BuildingController` 字符串如何映射到运行时类未从代码证明（可测 TBMD-05）。
9. **top 状态的作用**：#34307 top=False 而 #47 top=True；TOPO 顶层表地位是否影响加载/保存未测。
10. **为什么 23 座完全同参**：包括 TypeBatiment=16、BuildPolicy=1，是否存在按国别/阵容的隐藏差异（数据无）？BuildPolicy/TypeBatiment 是否还有其它 NDF/运行时系统使用（本库无第二样本）？
11. **只 clone #34307、继续共用 #47 的边界**：只改标量时理论可行；引擎是否按 BatimentPaths 指针缓存其它行为未测。建议做对照。
12. **文档矛盾**：`TUniteDescriptor.md` L442 的“私有如 …”清单与 L189/本次入边扫描不一致（见 §6.13）；本档未改它，交 lead 复核。

---

## 10. 实验规格（全部 not_run，待统一测试通道）

| id | status | what | 判读 |
|---|---|---|---|
| **TBMD-01-distance-road-sweep** | not_run | 原版基线后，clone #34307→D'（只重接 #20835 的 Building），D'.DistanceToRoad 依次 0/1000/2500/10000/20000；在部署阶段量 FOB 距道路可放置距离（中心/轮廓都记），与未改的 #20850 对照。 | 若低值更贴路、高值更严 → 是放置时的最小道路距离；全无变化 → 可能未消费/由别处读取。5000 与 10000 两档的实际米数可判定 raw 口径（7/520 约 67.3 m 或 cm 50 m）。 |
| **TBMD-02-margin-sweep** | not_run | clone #34307→D' 仅重接 #20835；D'.Margin 依次 0/1500/5000/20000，试靠其它建筑/FOB/边界/树木的可放位置，观察 ghost/可视占地是否变。 | 阈值随 Margin 变 → 放置余量；footprint/碰撞也变 → 参与几何外扩；无变化 → 或许只用于 AI/寻路或需其它条件。 |
| **TBMD-03-buildpolicy-sweep** | not_run | clone #34307→D'，D'.BuildPolicy 逐档 0、2、3、-1（一档恢复再下一档）；看军械库/牌组/部署/ghost/报错/崩溃。 | 只有 1 可正常部署 → 1 是合法策略；若 0/2/3 都可且无差异 → 字段可能不用于 FOB 或需别的场景。 |
| **TBMD-04-typebatiment-sweep** | not_run | clone #34307→D' 仅重接 #20835；D'.TypeBatiment 逐档 0/1/15/17/255；看部署、外观（BatimentDepot 符号是否变）、补给、AI、载入警告。 | 某值不能部署/报错 → 行为类别号；全无变化 → 可能统计/仅编辑器字段。勿仅凭 _BatimentDepot 断定 16=Depot。 |
| **TBMD-05-controller-name** | not_run | clone #34307→D'，D'.ControllerName 依次 "PositionController" / "buildingcontroller" / "TBuildingModule"；每档只重接 #20835；看 FOB 是否仍生成、是否报缺失模块/崩溃。 | 改后缺建筑行为/载入失败 → ControllerName 是精确调度键；小写仍可 → 大小写不敏感；毫无变化 → 可能只用于编辑器/导出。 |
| **TBMD-06-remove-building-module** | not_run | 在测试副本，从 #20835 的 Modules 列表删除键为 `"Building"` 的 Map（其它 22 项保留）；看 FOB 是否可载入/出现牌组/部署、占位/补给/血量是否仍在。另试在列表尾重复插一项 `{"Building": #34307}`。 | 删除后仍正常 → 不是硬要求或有默认占位；报错/无法部署/无占位 → 必需。重复项可验“按槽名唯一”的风险。 |
| **TBMD-07-batimentpaths-radius-vs-bypass** | not_run | 复用 TVL-01/03/04 的 clone 链：#34307→#47→#48→#49，仅重接 #20835 到 D'。A) 只把 P'.Radius 7847.5→2000（#48 不变）；B) 只把 V1' 方形缩到 ±2000（Radius 不变）。比可放置范围/碰撞/寻路/可视边界，并对照 Position #34306.Radius=13000。 | A 变 B 不变 → 放置读 Radius 圆；B 变 A 不变 → 读 ByPass 多边形；都不变 → 可能不用于放置；可同时判别 #47 的入口字段。跨类实验，语义归 TBatimentPaths/TNdfVectorList 档。 |
| **TBMD-08-shared-edit-23-fobs** | not_run | 测试副本原地改 #34307（如 Margin 750→5000 或 DistanceToRoad 5000→10000；破坏性共享验证），部署 #20835、#20850、#20857 看是否同时达新阈值；恢复后对照。 | 若该字段的可见行为已由 TBMD-01/02 证实且 23 座同变 → 证实共享在引擎生效；只某国变 → 有漏拷贝/另读。全量扫描已证数据唯一。 |

**实验安全**：#34307 被 23 座 FOB 共享，#47/#48/#49 同样共享；所有改动先备份、只改单点、记录原值并逐项恢复。本档未启动游戏、未改 NDF；`tests` 全部 `not_run`。
