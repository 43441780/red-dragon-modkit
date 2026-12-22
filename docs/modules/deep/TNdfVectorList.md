# TNdfVectorList · NDF 向量列表（深度档案）

> 状态：**needs_test** ｜ 置信度：**确定**（结构/计数/引用/几何只读复算确定；ByPass/FactoryEntry 的运行时语义未实测，推断处标“推测”）
> 作者：`deep-ndfvectorlist` ｜ 更新：2026-12-22 ｜ 未启动游戏、未改 NDF
> 数据口径：`data/ndf/everything.ndfbin`（1,578,004 B，sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，与 VFS 的 `pc\ndf\patchable\gfx\everything.ndfbin` 字节相同）；全 VFS 12,093 个 `.ndfbin` 复核。
> 机器可读：[TNdfVectorList.json](../../../data/modules/deep/TNdfVectorList.json)

---

## 0. 一句话

**TNdfVectorList 只装一个 `VectorList`（List<Vector3>）：把一组三维向量包成可被 ObjectReference 指向的 NDF 对象。** 全库/全 VFS 仅 2 个实例 `#48/#49`，都是 23 座 FOB 共享建筑路径链上的几何数据：`TBatimentPaths #47.ByPass[0] → #48`（4 点、15695×15695 方形，z=0）与 `#47.FactoryEntry[0] → #49`（两枚相同 `(0,0,-1)`）；`#47` 由 `TBuildingModuleDescriptor #34307.BatimentPaths` 指向，而 `#34307` 被 23 个 FOB 的 `Modules['Building']` 共享。**原地改它们会全局影响 23 座 FOB**。

---

## 1. 它做什么

### 1.1 数据事实一览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TNdfVectorList`（中文名“NDF向量列表”） | `schema_reference.json`、`deep_state.json` |
| class_id（everything） | **14** | `core/ndf.py` 只读解析 |
| 声明属性 | **仅 1 个**：`VectorList`（prop_id **109**，`List`；元素实际为 `Vector` 0x0B = 3×Float32 / 12 B） | 同上 |
| 实例 | **2 个**：`#48`、`#49` | 同上 |
| 每个实例的属性数 | 1（`VectorList`；无名字、无 `_ShortDatabaseName` / `ClassNameForDebug`、无空对象） | 同上 |
| top 标记 | **0/2 True**（全部非顶层；宿主 `#47` 才是 top=True） | `ndf.top_objects` |
| ObjectReference 出边 | **0**（`VectorList` 是内联 Vector 值，不是引用） | 属性递归扫描 |
| ObjectReference 入边 | **2 条**：`#47.ByPass[0]→#48`、`#47.FactoryEntry[0]→#49` | 递归遍历 126,019 个对象的全部属性 |
| 直接父对象 | `TBatimentPaths #47`（全库唯一 1 个） | 同上 |
| 间接引用者 | `TBuildingModuleDescriptor #34307`（唯一 1 个）→ 23 个 FOB `TUniteDescriptor` | 同上 |
| Vector 元素 | 6 个（#48 有 4、#49 有 2）；去重 5 个 | 值解码 |
| 全 VFS 同名类实例 | **2**（1 个文件 / 12,093 个 ndfbin） | `core/game_data.py` 扫描 |

### 1.2 唯一引用链（全量扫描，不是示意）

```text
TUniteDescriptor ×23   Building_FOB_ANZ #20835 … Building_FOB_YUG #20857   (top=True)
  └─ Modules['Building']      ← List<Map> 的 entry；在 #20835 里索引是 6
       └─ #34307 TBuildingModuleDescriptor      (该类全库唯一 1 个；被 23 条边共享)
            ├─ ControllerName = "BuildingController"
            ├─ Margin = 750.0     DistanceToRoad = 5000.0
            ├─ BuildPolicy = 1    TypeBatiment = 16
            └─ BatimentPaths
                 └─ #47 TBatimentPaths     (该类全库唯一 1 个；top=True；offset 4445)
                      ├─ Radius = 7847.5
                      ├─ Height = 2150.0
                      ├─ ByPass[0]      ──> #48 TNdfVectorList  (top=False, offset 4533)  VectorList = 4×Vector
                      └─ FactoryEntry[0] ──> #49 TNdfVectorList  (top=False, offset 4617)  VectorList = 2×Vector
```

- #48 的直接入边只有 1 条（#47.ByPass[0]），#49 只有 1 条（#47.FactoryEntry[0]）；两者出边都是 0。
- #47 的唯一入边是 #34307.BatimentPaths；#34307 有 23 条入边，去重后目标只有它自己。
- 对象表里三个对象连续：`#46 TModernWarfareTacticalGameRulesHelper → #47 TBatimentPaths → #48 TNdfVectorList → #49 TNdfVectorList → #50 TModernWarfarePlayerXPCalculatorDescriptor`。这只是对象顺序；#48/#49 不在 TOPO 顶层表里。

### 1.3 为什么是“建筑路径的向量列表”（推断与证据边界）

**确定的（数据可复算）**

- 类只有一个 List 属性，元素全是 3-float 的 NDF `Vector`（0x0B，12 B）：NDF 里没有比“一组顶点/路径点”更直接的读法。
- 两个字段名（`ByPass`、`FactoryEntry`）与唯一的宿主 `TBatimentPaths`（“建筑路径”，4 个字段 `ByPass/FactoryEntry/Height/Radius`）都是建筑放置/路径语义；该宿主又被 23 个 FOB 的 `TBuildingModuleDescriptor` 引用。**这些列表就是 FOB 建筑几何数据**。
- RTTI 固定了成员类型：`TPropertyTraits<evector<refptr<TNdfVectorList>>>`、`TProperty<evector<refptr<TNdfVectorList>>, TBatimentPaths>`（`re_rtti.txt` L6736 / L6773）。说明 `ByPass`、`FactoryEntry` 的成员类型确实是 `evector<refptr<TNdfVectorList>>`。

**推测（字段名 + 几何 + 上下文，未实测）**

- **ByPass** = 建筑占地/放置/寻路绕行（“旁路”）的多边形：值是 4 点、首尾不重复的隐式闭合方形。`x∈[-7310,8385]`、`y∈[-7847.5,7847.5]`、`z=0`；边长 15695；中心 `(537.5,0)`。父对象 `Radius=7847.5` 恰为**半边长**，所以这是一个“方形 + 同量级半径”的占地/绕行设置，但 `Radius` 不是外接圆半径（外接圆半径 = 11098.041）。
- **FactoryEntry** = 工厂入口/入口路径点：值是两枚**完全相同**的 `(0,0,-1)`，零长度退化。FOB 不是工厂（Wargame 的 FOB 是补给/可占领建筑，不产兵），所以这很可能是**未使用的占位**（`z=-1` 可能是朝向/向下的占位方向）；不能仅凭名字断言。
- **单位**：`TBatimentPaths` 的坐标单位无文档背书。若套用 WGRD 通用单位距离换算 `raw×7/520=米`：15695≈211.3 m 见方、Radius≈105.6 m、Height≈28.9 m、Margin 750≈10.1 m、DistanceToRoad 5000≈67.3 m（2026-12-22 更正：旧稿 157.0/78.5/21.5 是 raw÷100 而非 ×7/520）——量级很像建筑边长/高（且日本 wiki 说 FOB 部署要离道路，与 DistanceToRoad 对应），但**只是候选**，需 TVL-04 验证。不要直接当米写。

**其它线索**

- **EXE 字符串池**（`WarGame3.exe.orig`，只读）：`TNdfVectorList` @`0x15a4218`、`VectorList` @`0x15a4260`、`TBatimentPaths` @`0x15a426c`、`ByPass` @`0x15a427c`，紧接着是 `Vision` @`0x15a4284`、`MultiPathParking` @`0x15a428c`、`ParkingExit` @`0x15a42a0`、`ParkingEntryLarge` @`0x15a42ac`、`ParkingEntrySmall` @`0x15a42c0`、`Runway` @`0x15a42d4`、`FactoryEntry` @`0x15a42dc`、`FactoryExit` @`0x15a42ec`；`BuildingController` @`0x15a5834`。这些名字不在本 NDF 的 1,996 条属性声明里（`TBatimentPaths` 只有 ByPass / FactoryEntry 两个 VectorList 字段），像是引擎内部 `TBatimentPaths` 的其它路径槽位或旧版遗留（并未在本文件导出）。
- **RTTI 邻近线索**：L6772 有一个 `ITypedProperty<TContiguousVectorWithInSituStorage<EugVector<float,2>,…>>` 紧跟在 `TNdfVectorList` 的 RTTI 之后；若它就是 `VectorList` 的运行时字段，则运行时可能是 **float2**，而 NDF 序列化明确写 3 个 float。未解绑，见 §9。
- **无社区文档**：WGRD Mod Toolkit、rd_mod docs、旧浅层文档、web_search 都没有本类语义说明；只有 rd_mod `DATA_MODEL.md` L111 的 `Building | TBuildingModuleDescriptor | 23 | FOB 等建筑`。**不要把上面的语义推断当实测**。

### 1.4 它不是什么 / 容易混淆的邻居

| 名字 | 是什么 | 与本类的关系 |
|---|---|---|
| `TBatimentPaths #47` | 4 个字段的宿主：`ByPass`（List→#48）、`FactoryEntry`（List→#49）、`Radius`、`Height` | **父对象**；`ByPass/FactoryEntry/Radius/Height` 不是 TNdfVectorList 的字段 |
| `TBuildingModuleDescriptor #34307` | FOB 的 Building 模块：`ControllerName='BuildingController'`、`BatimentPaths→#47`、`Margin/DistanceToRoad/BuildPolicy/TypeBatiment` | 父对象的唯一引用者；被 23 FOB 共享 |
| `Vector`（0x0B） | NDF 的 3×Float32 内联值类型（12 B）；全库 172 次单值使用（15 个 (class,prop) 组合） | 本类 `VectorList` 的元素类型；**不是** ObjectReference |
| `TGfxDescriptorPath` / `TGfxDescriptorPathZonePortee` / `TPathAndArrowSizeMultiplierHelper` | 名字带 Path 的其它描述符/帮助类 | 没有任何 NDF 边连本类；别按名字混 |
| `TUnitLevelBuildViewDescriptor #94082` / `TGfxDescriptorModifyLevelBuild` | FOB 的 LevelBuild 外观/施工几何链 | 另一条 FOB 链；**没有**指向 TNdfVectorList/TBatimentPaths |
| `TUnitSpawnInfos.Position`（93 次 Vector） | AI 测试场景的单位生成坐标（单值 Vector） | 全 NDF 单值 Vector 的大户；与本类无关 |
| T-34-85M（`Unit_T34_85M #19914`） | 普通地面单位 | BFS 295 个对象，**到不了**本类；只有 FOB 链能到 |

---

## 2. 声明属性（全部 1 个）

### 2.1 `VectorList`

| 属性 | prop_id | schema 类型 | 实际元素 | 填充 | 实例长度 |
|---|---:|---|---|---|---|
| `VectorList` | 109 | `List` | `Vector`（0x0B，3×Float32，12 B/项） | **2/2**（fill 1.0） | #48 = 4；#49 = 2 |

- `schema_reference.json`: `objects=2`；`props=[{prop:'VectorList', type:'List', used:2, total:2, fill:1.0, samples:['List[4]','List[2]'], meaning:'vector列表（直译，含未确认词：vector）', meaning_source:'auto-partial', unknown_tokens:['vector']}]`。
- **没有**名字/ID/索引字段：`#48/#49` 只能靠 id 或链位置区分。
- 全 NDF 里“元素全为 Vector 的 List”只有这 2 个（`TNdfVectorList.VectorList`）；`Vector` 单值属性 15 个 (class,prop) 名、172 次使用。

### 2.2 全部值（逐项）

```text
#48  VectorList[4] = [(-7310.0, -7847.5, 0.0),
                      ( 8385.0, -7847.5, 0.0),
                      ( 8385.0,  7847.5, 0.0),
                      (-7310.0,  7847.5, 0.0)]

#49  VectorList[2] = [(0.0, 0.0, -1.0),
                      (0.0, 0.0, -1.0)]
```

| 几何量 | #48 的值 |
|---|---|
| x 范围 | `-7310.0 … 8385.0`（跨度 **15695.0**） |
| y 范围 | `-7847.5 … 7847.5`（跨度 **15695.0**） |
| z | `0.0`（4/4） |
| 形状 | **正方形**；4 点，首尾不重复（隐式闭合）；原顺序在标准 XY 下为逆时针（左下→右下→右上→左上） |
| 中心 | `(537.5, 0.0)`（**不是原点**） |
| 四角到中心距离 | `11098.041`（外接圆半径） |
| 父 `TBatimentPaths.Radius` | `7847.5`（= 半边长，不是外接圆半径） |
| 父 `TBatimentPaths.Height` | `2150.0` |
| `#49` | 两枚完全相同的 `(0.0, 0.0, -1.0)`，零长度退化；`z=-1` 不是 0 |

> 所有 float 值都是 float32 可精确表示的（-7310 / 8385 / 7847.5 / -1 等），解码无舍入噪声。
> **单位提醒**：`raw×7/520=米` 只适用于 WGRD 中以该口径换算的属性；本类/宿主没有直接文档。若套用，15695 ×7/520 → ≈211.3 m，7847.5 → ≈105.6 m，2150 → ≈28.9 m（2026-12-22 更正：旧稿 157.0/78.5/21.5 是 raw÷100）。不要当已证事实写入其它文档。

### 2.3 表编辑器/对象页中的值格式

- `core/table_store.py` 的 `value_json()` 把 Vector 变成 `{"$vec": [x, y, z]}`，把 List 变成 JSON 数组；该列的显示是 `vec[-7310.0, -7847.5, 0.0]` 这类文本（`json_text`）。
- 可回写的编辑文本（`edit_text`）是完整 JSON：
  ```text
  json:[{"$vec":[-7310.0,-7847.5,0.0]},{"$vec":[8385.0,-7847.5,0.0]},{"$vec":[8385.0,7847.5,0.0]},{"$vec":[-7310.0,7847.5,0.0]}]
  ```
- `/unit` 的 `set_prop` 走 `unit_editor.parse_value()`：同样用 `json:` 前缀 + 原始 JSON（`core/unit_editor.py` L33–69）。**不能用** `nums:`（会变成扁平数字，不是 Vector 对象）、`refs:` 或 `@id`。如果只用原始 JSON 不加 `json:` 也可（`json.loads` 接受时）。
- 表编辑器调 `/api/row/<id>/set`，`prop` 写 `VectorList`，`text` 写上面的 `json:...` 串（`core/table_server.py` L202–207）。

---

## 3. 两个实例全表

| id | 对象 offset | top | 属性数 | `VectorList` 长度 | 值（x, y, z） | 唯一直接引用 |
|---:|---:|:---:|---:|---:|---|---|
| **48** | 4533 | False | 1 | **4** | `(-7310.0,-7847.5,0.0)`、`(8385.0,-7847.5,0.0)`、`(8385.0,7847.5,0.0)`、`(-7310.0,7847.5,0.0)` | `TBatimentPaths #47.ByPass[0]` |
| **49** | 4617 | False | 1 | **2** | `(0.0,0.0,-1.0)`、`(0.0,0.0,-1.0)` | `TBatimentPaths #47.FactoryEntry[0]` |

对象记录原文（便于对字节；小端）：

```text
#48 (84 B) 0e0000006d00000011000000040000000b0000000070e4c5003cf5c500000000
           0b00000000040346003cf5c5000000000b00000000040346003cf54500000000
           0b0000000070e4c5003cf54500000000abababab
#49 (52 B) 0e0000006d00000011000000020000000b0000000000000000000000000080bf
           0b0000000000000000000000000080bfabababab
```

- `0e000000`=class 14；`6d000000`=prop 109；`11000000`=List（0x11）；`04000000/02000000`=元素数；`0b000000`=Vector（0x0B）；之后 12 B/项（3×float32）；`abababab`=对象结束标记。
- #48 占 4533–4617（84 B），#49 占 4617–4669（52 B），紧接下一对象 #50。

---

## 4. 引用关系与共享

### 4.1 入/出边总表

| 边方向 | 边 | 数量 | 备注 |
|---|---|---:|---|
| 入 #48 | `TBatimentPaths #47.ByPass[0] → #48` | 1 | #47.ByPass 是 `List<ObjectReference>`，只有 1 项 |
| 入 #49 | `TBatimentPaths #47.FactoryEntry[0] → #49` | 1 | #47.FactoryEntry 同样只有 1 项 |
| 出 #48/#49 | 无 | 0 | 属性是内联 Vector 值，不是 ObjectReference |
| 入 #47 | `TBuildingModuleDescriptor #34307.BatimentPaths → #47` | 1 | #34307 该类全库唯一 |
| 入 #34307 | 23 个 `TUniteDescriptor.Modules['Building'] → #34307` | 23 | 去重后只有 1 个目标；23 个 FOB 全 top=True |

### 4.2 23 个共享 FOB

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

- 全库 `TUniteDescriptor` 2,641 个；只有这 23 个带 `Building` 槽，且 23/23 指向同一个 `#34307`。
- `Modules` 是 `List<Map>`（不是 TModuleSelector 列表）：在 `#20835` 中 `Building` entry 的**索引 = 6**，value 直接是 `#34307 TBuildingModuleDescriptor`。
- 再向上（不是直接引用本类）：从 #48 反向遍历可达 392 个对象（`TWargameNationDeck` 288、`TLimitationPerUnit` 56、`TUnitSpawnInfos` 5、`TEugBListPBaseClass` 4、`TShowRoomNdfDeck` 3、`TShowRoomNdfDeckPack` 3 等），没有 `TUniteAuSolDescriptor`。
- **文档矛盾**：`docs/modules/deep/TUniteDescriptor.md` L442 把 `#34307` 放在“私有如 …”的清单里；本次全量扫描（23 条入边全指向 #34307）与 `TGfxDescriptorModifyLevelBuild.md` L50/L223/L236/L264 的“23 座 FOB 共享 #34307 → #47”一致，说明 L442 那句有误，建议 lead 回改。

---

## 5. 怎么用 / 怎么改

### 5.1 定位

- `/unit` / `/assemble` 的对象页逐层点（如果对象页已加载该链）：
  `Building_FOB_ANZ (#20835)` → `Building` → `TBuildingModuleDescriptor #34307` → `BatimentPaths` → `TBatimentPaths #47` → `ByPass[0]`（#48）或 `FactoryEntry[0]`（#49）→ `VectorList[i]`。
- 表编辑器：按类 `TNdfVectorList` 打开（2 行 × 1 列）；或先找 `TBatimentPaths #47` 的四个字段。两个对象没有名字字段，按 id/链位置认。
- 它不是模块、没有 ControllerName、也没有 TModuleSelector；不要尝试把它“加为模块”。

### 5.2 全局改（所有 FOB 一起）

1. 备份 `data/ndf/everything.ndfbin`（或游戏的数据文件）。
2. 表编辑器 → 类 `TNdfVectorList` → 行 `#48` → 列 `VectorList` → 改 `json:[{"$vec":[...]}, …]`：
   - 例：缩成 `±2000` 方形 → `json:[{"$vec":[-2000.0,-2000.0,0.0]},{"$vec":[2000.0,-2000.0,0.0]},{"$vec":[2000.0,2000.0,0.0]},{"$vec":[-2000.0,2000.0,0.0]}]`。
   - 新轮廓保持 4 个以上点、同一绕向、z=0；**不要**加重复的闭合末点（原版靠首尾隐含闭合）。
3. 只改 #48 → `#47.ByPass` 变 → 23 座 FOB 全变（全阵营、全部模式）。要改 `FactoryEntry` 就编辑 #49；但它是退化值占位，先看 §6。
4. 保存/重写 NDF 后重新加载（游戏重启/缓存策略未测；可先只测一局遭遇战）。
5. 若只想试单位，不要改 `Radius/Height`（在 #47）来“配套”；这两个没有与 ByPass 的已证同步要求。

### 5.3 只改一座 FOB（克隆整条链）

由于 `#48 ← #47 ← #34307 ← 23 FOB` 是单一共享链，单改只有克隆整条链：

1. `clone_module`/对象页克隆 `#34307 TBuildingModuleDescriptor` → 新 `D'`。
2. 克隆 `#47 TBatimentPaths` → `P'`，设 `D'.BatimentPaths = P'`。
3. 克隆 `#48` → `V1'`、`#49` → `V2'`；设 `P'.ByPass = [V1']`、`P'.FactoryEntry = [V2']`。
4. 只编辑 `V1'`/`V2'` 的 `VectorList`。
5. 把**目标 FOB** 的 `Modules['Building']` entry 的值从 `#34307` 改成 `D'`（`Modules` 是 List<Map>，不要换成 TModuleSelector）。其余 22 个 FOB 仍指向原 `#34307`。
6. 校验新 id、引用、check；重新载入游戏对照两个阵营的 FOB。

> `core/assemble_model.py` 的 `clone_module` 只克隆**一个对象**，不会深拷贝它的 children；必须逐层 clone 再手动 repoint。新克隆的 TNdfVectorList 也要保持被 `ByPass`/`FactoryEntry` 引用（非顶层），不要留成孤儿。

### 5.4 想改几何时先确定“单位/轴/闭合”

- 原版 `#48` 是标准 XY 下的逆时针四角（左下→右下→右上→左上），z=0，首尾不重复。
- 若按通用 WGRD 距离 `raw×7/520=米`：15695 raw ≈ 211.3 m（旧稿 157.0 是 raw÷100，已更正）；若有自己的量测需求，先做 TVL-04（用 520×宽度的已知矩形量实际 footprint）再换算。
- 想要圆形/多边形/跑道，先做 TVL-05 判读引擎是否按顶点序、是否接受凹/多环；不要假定它会做凸包。

---

## 6. 坑（Pitfalls）

1. **共享面很大**：`#48/#49` 原地改 → 23 座 FOB 全变；`#47`、`#34307` 也各只有 1 个，23 个 FOB 共享。只改一座 FOB 必须深克隆 `#34307 → #47 → #48/#49` 再重接它自己的 `Modules['Building']`。
2. **TUniteDescriptor.md L442 把 #34307 当“私有”是错误的**：数据扫描 23/23 入边都指向同一个 `#34307`；同项目深档 `TGfxDescriptorModifyLevelBuild.md` 也写共享。以数据为准，建议 lead 修正该文档。
3. **本类只有 1 个字段**：`ByPass`、`FactoryEntry`、`Radius`、`Height` 都是 `TBatimentPaths #47` 的；别把它们当 TNdfVectorList 的 key_fields。
4. **不是引用列表**：`VectorList` 是 `List<Vector>`，不能 `@id` / `refs:` / `tran:`；编辑要写 `json:[{"$vec":[x,y,z]}, …]`。`nums:` 只会产出扁平数字，类型不对。
5. **别当 2D**：NDF Vector 是 3×float32（12 B）。#48 z=0，但 #49 z=-1 可能是语义；丢 z 或写两个数是错的。
6. **闭合/绕序**：#48 的 4 点**没有重复首点**（隐式闭合）；原顺序为逆时针。不要擅自追加重复末点；也不要假定任意绕序/凹形/重复点都正常（TVL-05 未做）。
7. **#49 是退化占位**：两枚相同的 `(0,0,-1)`，零长度；FOB 不是工厂，所以很可能是未用的占位/占位方向。不要先入为主地“修好”它，先做 TVL-02。
8. **单位/轴/原点未证**：不要直接说 15695 是米或套 7/520；方形中心甚至不在 (0,0)，而是 (537.5,0)。z=-1 是朝向、偏移还是哨兵未知。
9. **top=False、无名字**：两对象是嵌套对象（不在 TOPO 顶层表），也没有 `_ShortDatabaseName`/`ClassNameForDebug`；不能按名字搜索。手写/克隆时要保持被 `ByPass`/`FactoryEntry` 引用，不要制造孤儿/顶层对象。
10. **T-34 到不了**：T-34-85M BFS 295 个对象，0 命中；只有 FOB 链可到。别在 T-34 单位页/普通单位对象图里找。
11. **不是泛用组件**：全 NDF 只有这 2 个实例，只被 `TBatimentPaths.ByPass/FactoryEntry` 引用；其它 Vector 是单值属性（172 次、15 个 (class,prop) 组合），与它无关。
12. **不要拿它调伤害/射程/平衡**：它是建筑路径几何（推测），与武器/装甲/补给量无关。

---

## 7. 证据（只读复算，可重复）

- `schema_reference.json → TNdfVectorList`：objects=2；`props=[{prop:'VectorList', type:'List', used:2, total:2, fill:1.0, samples:['List[4]','List[2]'], meaning:'vector列表（直译，含未确认词：vector）', meaning_source:'auto-partial', unknown_tokens:['vector']}]`。
- 本地 `data/ndf/everything.ndfbin`：1,578,004 B，sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象。`TNdfVectorList` class_id **14**，唯一声明属性 `VectorList` prop_id **109**。
- 2 个实例：`#48` offset 4533、`#49` offset 4617；都 top=False、都恰 1 个属性；无空对象；无名字字段。含原始对象记录 hex 见 §3。
- 值：#48 4 个 Vector（见 §2.2）；#49 2 个相同的 `(0,0,-1)`。`Vector` 为 0x0B（3×float32、12 B）；#48 的 4 个值互异，全类去重共 5 个向量；全 NDF 仅这 2 个“元素全为 Vector 的 List”。
- 几何：#48 x∈[-7310,8385]、y∈[-7847.5,7847.5]、z=0；宽=高=15695；中心 (537.5,0)；四角到中心 11098.041；父 `TBatimentPaths.Radius=7847.5`（=半边长），`Height=2150.0`；#49 `(0,0,-1)`×2。
- 递归入边扫描（126,019 个对象；ObjectReference / List / MapList / Map）仅命中 2 条：`#47.ByPass[0]→#48`、`#47.FactoryEntry[0]→#49`；两对象出边 0。
- `#47 TBatimentPaths`：class_id 13、top=True、offset 4445、4 props：`ByPass=List[1]→#48`、`FactoryEntry=List[1]→#49`、`Radius=7847.5`、`Height=2150.0`。对象表中 #46 → #47 → #48 → #49 → #50。
- `#47` 入边 1 条：`#34307 TBuildingModuleDescriptor.BatimentPaths→#47`。#34307：class_id 94、offset 5052655、6 props：`ControllerName='BuildingController'`、`BatimentPaths→#47`、`Margin=750.0`、`DistanceToRoad=5000.0`、`BuildPolicy=1`、`TypeBatiment=16`。全库该类仅 1 个实例。
- `#34307` 23 条入边全是 `TUniteDescriptor.Modules['Building']`：`Building_FOB_* #20835–#20857`（23 个名字见 §4.2），去重目标 1 个；23 个 FOB 全 top=True；全库 `TUniteDescriptor` 2,641 个，只有这 23 个带 Building 槽；`#20835` 的 Building entry 索引=6，`Modules` 是 `List<Map>`。
- 全 VFS 扫描（`core/game_data.py`）：12,093 个 `.ndfbin`、21 层、20.8 MB；全部解析成功（errors=0，15.4 s）；只有 `pc\ndf\patchable\gfx\everything.ndfbin` 含 `TNdfVectorList`（2 个 id 48/49），其余 12,092 个文件 0。VFS 里的 everything 与本地文件 sha256 相同。
- 可达性：Unit_T34_85M `#19914` BFS 295 个对象，不含 #47/#48/#49/#34307；反向从 #48 可达 392 个对象（经 23 FOB 扩散至 deck、限制表等；无 `TUniteAuSolDescriptor`）。
- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：L6736 `TPropertyTraits<evector<refptr<TNdfVectorList>>>`；L6771 `.?AVTNdfVectorList@Eugen@@`；L6773 `TProperty<evector<refptr<TNdfVectorList>>, TBatimentPaths>`；L6764 `.?AVTBatimentPaths@Eugen@@`；L6772 有紧随的 `ITypedProperty<TContiguousVectorWithInSituStorage<EugVector<float,2>,…>>`（未证与本字段的关系）。
- EXE 字符串（`data/orig/WarGame3.exe.orig`）：`TNdfVectorList` @0x15a4218、`VectorList` @0x15a4260、`TBatimentPaths` @0x15a426c、`ByPass` @0x15a427c、`Vision` @0x15a4284、`MultiPathParking` @0x15a428c、`ParkingExit` @0x15a42a0、`ParkingEntryLarge` @0x15a42ac、`ParkingEntrySmall` @0x15a42c0、`Runway` @0x15a42d4、`FactoryEntry` @0x15a42dc、`FactoryExit` @0x15a42ec、`BuildingController` @0x15a5834。除 ByPass/FactoryEntry 外这些路径名均不在本 NDF 属性声明中。
- 仓库深档：`TUniteDescriptor.md` L287/L440/L504；`TGfxDescriptorModifyLevelBuild.md` L50/L223/L236/L264（后者的“23 FOB 共享 #34307 → #47”与本次扫描一致）。
- 旧浅层：`docs/UNIT_SCHEMA.md` L467（TNdfVectorList 2 / 1 / VectorList）、L498（TBatimentPaths）、L525（TBuildingModuleDescriptor）；`data/schema/unit_schema/class_schema_all.json` / `archive/shelved/bigmek_data/schema/class_schema_all.json` 同结构；`component_audit.json` 示例 ids [48,49]；`property_classification.json`（旧自动分类 visual_audio / share_optional，仅供参考）。
- 旧文档/工具文档：`docs/modules/03-visual.md`、`docs/modules/00-overview.md` grep `VectorList/Vector` 0 命中；`docs/NDF_DATA_GRAMMAR.md` 无本类；WGRD Mod Toolkit `docs/**/*.md` grep `VectorList|BatimentPaths|FactoryEntry|ByPass|BuildingModule` 0 命中；rd_mod docs 只有 `DATA_MODEL.md` L111。
- Web：`web_search` 查 `"TBatimentPaths"`、`"NdfVectorList"`、`"WGRD VectorList"`、`"FactoryEntry" "ByPass" NDF`、`"TBuildingModuleDescriptor"`、FOB footprint 等 → 无本类语义资料（只命中第三方 NDF 编辑器页面提到类名、ParNDF 的 Vector 语法等）。

---

## 8. 查过什么（来源）

- `data/reports/schema_reference.json` / `schema_classes.json` / `ndf_dictionary.json`（`TNdfVectorList` 与相邻类 `TBatimentPaths`、`TBuildingModuleDescriptor`）。
- `data/ndf/everything.ndfbin` 只读解析（`core/ndf.py`、`core/ndf_explore.py`、`core/nest_graph.py`）。
- 全 VFS 只读扫描（`core/game_data.py`，21 层 / 12,093 个 ndfbin）。
- `docs/UNIT_SCHEMA.md`、`docs/NDF_DATA_GRAMMAR.md`、`docs/modules/DEEP_PLAN.md`、`docs/modules/DEEP_QA.md`。
- `docs/modules/deep/TUniteDescriptor.md`、`docs/modules/deep/TGfxDescriptorModifyLevelBuild.md`、`docs/modules/03-visual.md`、`docs/modules/00-overview.md`。
- `archive/shelved/reverse_engineering/re_rtti.txt`、`data/orig/WarGame3.exe.orig` 只读字符串。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`、`component_audit.json`、`property_classification.json`。
- `archive/research/WGRD-Mod-Toolkit-src/.../docs/parameters/*.md`（全文 grep 无命中）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（L111）。
- Web：`web_search` 上述关键词（无专文；仅通用 NDF/ParNDF/攻略页面）。

---

## 9. 未解问题（Open Questions）

1. **ByPass 的运行时用途**：是建筑占地/放置碰撞轮廓、寻路绕行多边形、禁区、选择框，还是仅编辑器预览？数据只证明被 `TBatimentPaths.ByPass` 的 FOB 链引用。
2. **FactoryEntry 的语义**：工厂入口路径点、入口-出口成对、两点连线（门）、还是入口朝向？为何两枚完全相同的 `(0,0,-1)`？FOB 不是工厂，可能是无意义占位；是否被读取未知。
3. **坐标空间/单位**：x/y/z 轴方向、局部原点（方形中心偏到 (537.5,0)）、z=0 是否贴地、z=-1 是向下方向/高度偏移/哨兵？raw 是 cm、m、世界单位还是 7/520 raw/米？
4. **多边形规则**：是否隐式闭合？绕序是否影响？凹/自交/重复点/`<3` 点会怎样？`ByPass` 列表放多个 `TNdfVectorList` 是多块/多环还是其它？原版只有 1 个元素。
5. **Radius/Height 与 ByPass 的关系**：Radius=7847.5 恰是半边长，但外接圆半径是 11098；它是包围圆柱、寻路半径还是近似尺寸？Height=2150 是遮挡/碰撞高度吗？改 #48 后是否要同步它们？
6. **EXE 字符串池里多出来的名字**：`Vision / MultiPathParking / ParkingExit / ParkingEntryLarge / ParkingEntrySmall / Runway / FactoryExit` 是引擎内部 TBatimentPaths 的更多路径槽、枚举值，还是旧版/其它游戏遗留？为何本 NDF 只声明 ByPass/FactoryEntry？
7. **共享口径矛盾**：23 FOB 全指向 #34307（本扫描） vs `TUniteDescriptor.md` L442 把它当“私有”。请 lead 回改/确认。
8. **RTTI 的 float2 线索**：`ITypedProperty<TContiguousVectorWithInSituStorage<EugVector<float,2>,…>>` 若对应 `VectorList`，运行时为什么是 2D 而 NDF 存 3 个 float？z 会不会被丢/另有用途？未解绑。
9. **方形为何偏心**：中心 `(537.5,0)` 而非原点；是 FOB 模型局部原点偏移还是原作者手改？23 个 FOB 若共用同一模型/脚印，为何不同型号没有差异？
10. **其它版本/作品**：本次只扫了本机 WGRD VFS（12,093 个 ndfbin，只命中 everything.ndfbin）；其它版本、WARNO、Act of Aggression 是否也有 TNdfVectorList 的更多实例/用法？
11. **相邻枚举**：`TBuildingModuleDescriptor.TypeBatiment=16`、`BuildPolicy=1` 与 ByPass 的关系；属相邻类语义，本档未测。
12. **对象顺序/嵌套是否需要保留**：#48/#49 在对象表中相邻且非顶层；克隆后新对象的嵌套地位、顺序是否影响引擎读取/存档？

---

## 10. 实验规格（全部 not_run，待统一测试通道）

| id | status | what | 判读 |
|---|---|---|---|
| **TVL-01-bypass-footprint** | not_run | 备份副本把 #48.VectorList 缩成 x/y ±2000 的方形（z=0）；在遭遇战看 `Building_FOB_ANZ #20835` 与 `Building_FOB_RDA #20850` 的部署阶段：放置预览/可视脚印、离其它建筑/道路/障碍的净空、普通单位能否穿过原方形区域。恢复原版后把 #48 换成三角形 `(0,0,0),(12000,0,0),(6000,10000,0)`。 | 放置净空/寻路阻挡随 #48 变 → ByPass 是脚印/绕行多边形（并记录是读多边形还是只读 Radius）；全无变化 → 未被消费或只用于编辑器预览。每次只改一处。 |
| **TVL-02-factory-entry** | not_run | 把 #49.VectorList 从两枚 `(0,0,-1)` 改为非退化：A) `[(0,0,0),(10000,0,0)]`；B) `[(0,0,-1),(0,5000,-1)]`；C) 复刻 #48 大方形。每次只做一个方案，进 FOB 部署/建好，观察建成动画、补给/援军到达位置、门的朝向/出入点、加载警告或崩溃。 | FOB 不是工厂，可能完全无变化（退化的 (0,0,-1)×2 像占位）；若生成/进场路径或载入校验读它，会出现位置/朝向/报错差异。阴性结果也记录。 |
| **TVL-03-sharing-clone** | not_run | A) 只改 #48（如三角形），看 ANZ 与 RDA 是否同时变。B) 从 #34307 起逐层 clone `TBuildingModuleDescriptor→TBatimentPaths→TNdfVectorList #48/#49`，只把 RDA #20850 的 `Modules['Building']` 改指克隆 #34307（其链指向克隆 #47/#48/#49），改克隆 #48 为另一种形状，比较 ANZ 原版方形与 RDA 新形状。 | A 两阵营同变 → 共享链成立；只 ANZ 变 → 还有漏掉的引用。B 只 RDA 变 → 可单 FOB 定制；其余也变 → 某层没接上或引擎仍读原 #47。 |
| **TVL-04-units-axes** | not_run | 把 #48 改成 `x∈[-2600,2600]、y∈[-5200,5200]、z=0`（raw），用放置预览/截图/地图坐标量 footprint 实际 x/y 尺寸与方向，再换旋转 90° 的版本。若 `raw×7/520=米` → 约 70 m×140 m；若 215/m → 约 24.2 m×48.4 m。另单独把一角 z 改 5000 或 -5000。 | 测出比例/轴向；z 改若无变化 → ByPass 只用 x/y 或忽略 z；若两个候选都不符，记录 raw/米。 |
| **TVL-05-list-shape-cardinality** | not_run | 备份副本依次把 #48 改为 3 点三角形、凹 5 边形、首尾重复的 5 项（显式闭合）、1 点、空列表；克隆 #48 成 #48b，把 #47.ByPass 改为 `[->#48, ->#48b]` 或删掉 `[->#48]`；逐项观察警告/崩溃/footprint。 | 三角/凹形可用 → 按顶点序（非凸包）；显式重复首尾若出重边或仍正常 → 判自动闭合；多列表生效 → 可有多条轮廓/环；空/1 点崩溃 → 有最小顶点数要求。只在副本上逐项做。 |

**实验安全**：#48/#49 全 FOB 共享；所有改动先备份，只改单点、记录原值，逐项恢复。本档本身未启动游戏、未改 NDF。
