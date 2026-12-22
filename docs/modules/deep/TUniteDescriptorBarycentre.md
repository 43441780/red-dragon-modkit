# TUniteDescriptorBarycentre · 重心单位描述符（UnitBarycentre 专用）

> 数据：`data/ndf/everything.ndfbin`（375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 385,763 条 ObjectReference 值；1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`），2026-12-22 只读重算。
> 状态：`needs_test`；置信度：**确定** = 结构 / 计数 / 字段值 / 引用 / EXPR / 命名 / RTTI / vtable / EXE 字串（只读静态）；**未验证** = 运行期谁调用、直挂 `GfxDescriptorPorteur` 是否被消费、克隆/改名后能否生成（tests 全部 not_run）。
> 配套 JSON：[`data/modules/deep/TUniteDescriptorBarycentre.json`](../../../data/modules/deep/TUniteDescriptorBarycentre.json)（含 `instance` / `modules` / `closure` / `native_rtti` / `script_and_strings` / `reproduction` / `tests` 等结构化块）。
> 复核入口：`python core\ndf_explore.py object 114238 --depth 2`、`python core\ndf_explore.py props TUniteDescriptorBarycentre`；`core/ndf.py` 扫描脚本只读、放在 `%TEMP%`，本轮只写了两份交付文件，未启动游戏、未改数据。

## 0. 一句话结论

**`TUniteDescriptorBarycentre` 是给“重心单位” `UnitBarycentre` 用的独立 NDF 单位描述符类：全库只有 1 个实例 `#114238`（class_id 275），只声明 5 个属性，4 个模块全部直挂（Flags→`#114239` / Position→`#114240` / ApparenceModel→`#114241` / MouvementHandler→`#114242`）；它没有 ObjectReference 入边、不在 TAllUnits，只以 EXPR 名 `$/GFX/Everything/Descriptor_Unit_UnitBarycentre` 暴露。原生 RTTI 证明它实际上是 `TUniteDescriptor` 的 C++ 子类，但 NDF 严格 schema 仍只有 5 个字段。**

**最重要的 10 条：**

1. **1 个对象，5 个字段**：`#114238`，`top=True`，偏移 17,335,252；5 个声明属性 = `DescriptorId`(1582) / `Modules`(1583) / `_ShortDatabaseName`(1584) / `ClassNameForDebug`(1585) / `GfxDescriptorPorteur`(1586)，全部 1/1 填充。没有 TUniteDescriptor 的 18 个牌面/数值字段，也没有 TypeUnit、Selection、Damage、Scanner、Fuel、WeaponManager。
2. **4 个模块全直挂**：`Modules[0..3]` = `Flags`→`TFlagsModuleDescriptor #114239`（`InitialFlagSet=[97]`，全库仅它用 97）、`Position`→`TPositionModuleDescriptor #114240`（3 属性；`GfxDescriptorPorteur→#18535`、`PorteurMustBeVisible=True`）、`ApparenceModel`→`TApparenceModelModuleDescriptor #114241`（`GfxDescriptor→#113507` `GfxFeedbackPrincipal_Batiment`）、`MouvementHandler`→`TMouvementHandler_BarycentreModuleDescriptor #114242`（只有 `ControllerName='MouvementHandlerController'`）。没有一个经 `TModuleSelector`。
3. **0 入边、0 引用、只有 EXPR 名**：扫描 375 类 / 126,019 对象 / 385,763 条 ObjectReference 值（含 List/Map/MapList 内嵌），没有值指向 `#114238`；反向 BFS 闭包 = `{#114238}`。唯一对外身份是 `EXPR[114238] = $/GFX/Everything/Descriptor_Unit_UnitBarycentre`（15,874 个 EXPR slot 之一，属 2,207 条 `Descriptor_Unit_*` path）。
4. **不在 TAllUnits / 不在编辑器 project**：`TAllUnits #18632.PlayableUnits`（2,225 项）不含它；`data/editor/project.json` 0 命中；`TUniteDescriptorConstantes #114243`、`TModernWarfareUniteDescriptorConstantes #114259` 也不含它。`unit_inventory.csv` 有一行 `UnitBarycentre,114238,TUniteDescriptorBarycentre,,,,7,7`（graph_objects=7、class_count=7），`units_index.json` 的 4,846 个单位列表也收录。
5. **前向闭包 7 个对象**：`#114238 → #114239 → #114240 → #114241 → #114242 → #18535 (TGfxDescriptorPorteur)`，另 `#114241.GfxDescriptor → #113507 (TGfxDescriptor)`。4,846 个单位根（2,204 TUniteAuSol + 2,641 TUniteDescriptor + 1 本类）里只有 `#114238` 本身到得了这个闭包（其余 4,845 个为 0）。T-34 `#19914` 的 BFS 295 个对象交集为空。
6. **原生 RTTI：它是 TUniteDescriptor 的真子类**：`TUniteDescriptorBarycentre → TUniteDescriptor → TModularUnitDescriptor → TSaveableDescriptor → TBaseClass(RTTI) → …`（COL `0x1BB37EC`，CHD `0x1BB3800`，10 个 base）。主 vtable `0x19B75A8` 有 15 个 `.text` 槽，与 `TUniteDescriptor` 的 `0x19B7568` 只有槽 0（析构）和槽 2（`mov eax,[0x204B180]; ret`）不同；`TUniteAuSolDescriptor`（`0x19B70F8`）也继承 TUniteDescriptor。**NDF 无继承声明，只能写本类的 5 个字段**。
7. **GfxDescriptorPorteur 是本类相对 TUniteDescriptor 多出的唯一字段**：NDF 375 类里只有 `TPositionModuleDescriptor`（58/61）与本类声明 `GfxDescriptorPorteur`；两者在本单位都指 `#18535`。`#18535` 是共享目标（4 条入边 = `TBaseUniteConstantes #18529`、FOB Position `#34306`、本类、`#114240`），原地改会波及 23 个 FOB，改前必须 clone。
8. **重心语义在 native，不在 NDF**：`TMouvementHandler_Barycentre` 的 `vtable[33]` `0xB2A180` 对成员位置 x/y/z 取算术平均 `(Σx/N, Σy/N, Σz/N)`；本类没有任何速度/加速度/权重/列表字段。脚本旁证：`TVariableUnitGroup.CreateUniteBarycentre`、`TUniteBarycentre.ChangeListUnitToFollow`、`ComputeBarycentreForUnitList`（EXE 只有字符串 + 各 1 条 push xref；26 个出货 .xyz 无 Barycentre 命中）。
9. **不是可玩单位**：没有 Damage / Scanner / TypeUnit / Fuel / WeaponManager；不在 TAllUnits / 牌组 / 军械库；Flags 仅 `[97]`；ApparenceModel 只有 `GfxDescriptor`（没有 Depiction，无模型链）；Position 只有 3 个属性（无 Radius、InGeoDb、CameraFollower）。它像一个脚本/动态战役用的“重心 helper/锚点”（用途未实机证明）。
10. **克隆有三个隐藏坑**：`deep_clone._collect(114238)` 实测只返回 `[114238, 114241]`（`CLONE_CLASSES` 不含 Flags/Position/重心 handler），另 3 个模块仍共享；`clone_unit_deep` 会把 `_ShortDatabaseName` 自动改成 `Descriptor_`+新名（丢掉 `Unit_Unit` 旧例外拼法）且不新增 EXPR 路径；`DescriptorId` 是 16 B、不是 u64（本对象 = LE u32 `(0,0,0,15)`），克隆要换全 16 B。

---

## 1. 它是什么

### 1.1 在 375 类里的位置

| 项 | 值 |
|---|---|
| 类名 | `TUniteDescriptorBarycentre` |
| class_id（CLAS 数组下标，0 基） | **275** |
| 实例数 | **1**（全库 144 个“单实例类”之一；按实例数降序并列第 232 位） |
| 声明属性 | **5**：`DescriptorId`, `Modules`, `_ShortDatabaseName`, `ClassNameForDebug`, `GfxDescriptorPorteur` |
| 唯一实例 | `#114238`，`top=True`，OBJE 偏移 17,335,252 |
| 原生直接基类（RTTI） | `TUniteDescriptor`（`TUniteAuSolDescriptor` 也直接继承它） |
| EXPR 名 | `$/GFX/Everything/Descriptor_Unit_UnitBarycentre` |
| 对象入边 | **0** |
| 前向闭包 | **7** 个对象（见 §1.3） |
| 是否 TAllUnits | 否（2,225 项里没有） |
| 是否在 data/editor/project.json | 否 |

同类 id 邻居（说明它是“特殊单位”区块的一员）：`#114233 TUniteDescriptor BatimentGhost`、`#114236 TUniteDescriptor UniteGhost`、**`#114238 TUniteDescriptorBarycentre UnitBarycentre`**、`#114239 TFlagsModuleDescriptor`、`#114240 TPositionModuleDescriptor`、`#114241 TApparenceModelModuleDescriptor`、`#114242 TMouvementHandler_BarycentreModuleDescriptor`、`#114243 TUniteDescriptorConstantes`、`#114246 TUniteDescriptor WargameGroup`、`#114259 TModernWarfareUniteDescriptorConstantes`、`#114260/114261 TUniteDescriptor`（FakeTargetInGeoDB / VictoryPoint）。

### 1.2 唯一实例 `#114238` 的完整快照

```text
#114238  TUniteDescriptorBarycentre   (class_id 275, top=True, OBJE offset 17335252, 5 props)
  DescriptorId         (pid 1582, 0x1A, 16 B)     = 0000000000000000000000000f000000  → LE u32 (0,0,0,15)
  Modules              (pid 1583, List[4])        = [Flags→114239, Position→114240, ApparenceModel→114241, MouvementHandler→114242]
  _ShortDatabaseName   (pid 1584, 0x07 TableString) = 'Descriptor_Unit_UnitBarycentre'   (STRG 29572)
  ClassNameForDebug    (pid 1585, 0x07 TableString) = 'UnitBarycentre'                    (STRG 29573)
  GfxDescriptorPorteur (pid 1586, ObjectReference)  = #18535 (class_id 43) TGfxDescriptorPorteur
```

原始记录前 48 字节（用于对照字节序）：

```text
13 01 00 00 | 2e 06 00 00 1a 00 00 00 | 00 00 00 00 00 00 00 00 00 00 00 00 0f 00 00 00 |
2f 06 00 00 11 00 00 00 04 00 00 00 | 22 00 00 00 ...
class_id=0x113=275 | prop 1582,type 0x1A,16 B DescriptorId | prop 1583,List,count 4,元素 0 为 0x22 Map
```

四个模块的完整属性（值对象 `#114239..#114242`）：

| idx | 槽名 key | 目标 | 目标类（class_id） | 目标属性 |
|---:|---|---:|---|---|
| 0 | `Flags` | `#114239` | `TFlagsModuleDescriptor` (84) | `ControllerName='FlagsController'`；`InitialFlagSet=[97]` |
| 1 | `Position` | `#114240` | `TPositionModuleDescriptor` (93) | `ControllerName='PositionController'`；`GfxDescriptorPorteur→#18535`；`PorteurMustBeVisible=True`（只有 3 属性） |
| 2 | `ApparenceModel` | `#114241` | `TApparenceModelModuleDescriptor` (86) | `ControllerName='MainApparenceController'`；`GfxDescriptor→#113507`（TGfxDescriptor，`_ShortDatabaseName='GfxFeedbackPrincipal_Batiment'`，仅 1 属性） |
| 3 | `MouvementHandler` | `#114242` | `TMouvementHandler_BarycentreModuleDescriptor` (276) | `ControllerName='MouvementHandlerController'`（只有 1 属性） |

> 4 个目标各只有 1 条入边，都来自 `#114238`。`#18535`（TGfxDescriptorPorteur，`GfxPorteurBatiment`）写 `PlaqueSurLeSol=True`、`CreeSoundSlot=True`，未写 `AligneSurLeSol` / `AlwaysTeleportASAP`；`#113507`（TGfxDescriptor，`GfxFeedbackPrincipal_Batiment`）只有短名、没有 `SousElements`。

### 1.3 7 对象闭包

```text
                             EXPR  $/GFX/Everything/Descriptor_Unit_UnitBarycentre
                                              │（名字表，不是 ObjectReference）
                                              ▼
                             TUniteDescriptorBarycentre #114238   (top, 0 入边)
      Modules[0] ──► #114239 TFlagsModuleDescriptor        { ControllerName='FlagsController'; InitialFlagSet=[97] }
      Modules[1] ──► #114240 TPositionModuleDescriptor     { ControllerName='PositionController'; GfxDescriptorPorteur→#18535; PorteurMustBeVisible=True }
      Modules[2] ──► #114241 TApparenceModelModuleDescriptor { ControllerName='MainApparenceController'; GfxDescriptor→#113507 }
      Modules[3] ──► #114242 TMouvementHandler_BarycentreModuleDescriptor { ControllerName='MouvementHandlerController' }
      GfxDescriptorPorteur ──► #18535 TGfxDescriptorPorteur   { _ShortDatabaseName='GfxPorteurBatiment'; PlaqueSurLeSol=True; CreeSoundSlot=True }
                             #114241.GfxDescriptor ──► #113507 TGfxDescriptor { _ShortDatabaseName='GfxFeedbackPrincipal_Batiment' }
```

| 名字 | id | 入边 | top | 角色 |
|---|---:|---:|---|---|
| `TUniteDescriptorBarycentre` | 114238 | 0 | ✓ | 本类；named root |
| `TFlagsModuleDescriptor` | 114239 | 1 | — | Flags 模块（flag 97 唯一用者） |
| `TPositionModuleDescriptor` | 114240 | 1 | — | Position 模块（3 属性） |
| `TApparenceModelModuleDescriptor` | 114241 | 1 | — | ApparenceModel（无 Depiction） |
| `TMouvementHandler_BarycentreModuleDescriptor` | 114242 | 1 | — | 重心移动处理器 |
| `TGfxDescriptorPorteur` | 18535 | **4** | ✓ | `GfxPorteurBatiment`（与 23 FOB 共享） |
| `TGfxDescriptor` | 113507 | 1 | ✓ | `GfxFeedbackPrincipal_Batiment`（只有本链用） |

> 前向 BFS 次序实测：`114238, 114239, 114240, 114241, 114242, 18535, 113507`。

---

## 2. 全部 5 个声明属性（逐列覆盖）

| 属性 | 类型 | 填充 | 含义 | 典型值 | 怎么改 / 坑 |
|---|---|---:|---|---|---|
| `_ShortDatabaseName` | TableString | 1/1 | 内部短数据库名 / 导出对象名，不是玩家可见名；同时是 EXPR 路径最后一段 | 唯一 `'Descriptor_Unit_UnitBarycentre'`（STRG 29572） | 不要原地改（唯一命名根、0 对象入边；按名查找未测）。克隆要新名 + 新 `ClassNameForDebug`，且不会自动新增 EXPR 路径。**不是**常规 `Descriptor_`+ClassNameForDebug（多 `Unit_`，见 §2.1） |
| `ClassNameForDebug` | TableString | 1/1 | 调试/工具识别名；不是本地化名 | 唯一 `'UnitBarycentre'`（STRG 29573） | 全库 4,846 个单位根名互不重复；克隆起新唯一名并与短名配对。`unit_inventory.csv`/`units_index.json` 以它作键。英文 `Unit`，不是法文 `Unite` |
| `DescriptorId` | DescriptorId，**16 B**（type 0x1A；schema_reference 标 `DescriptorId(u64)`） | 1/1 | 引擎内部唯一键；7 个声明类共 6,958 个对象中 16 B 全值互不重复 | raw `0000000000000000000000000f000000` = LE u32 `(0,0,0,15)` | 不是 u64！克隆要换整份 16 B（rd_mod 用 `sha256(alias)[:16]` 是现成先例）。`[0,second,kind,seq]` 的 kind=0/seq=15 只是沿用 TUniteDescriptor 的经验读法（§2.2） |
| `GfxDescriptorPorteur` | ObjectReference → `TGfxDescriptorPorteur` | 1/1 | GFx“载体”配置引用（贴地/贴片/声音槽，无 mesh）；本类相对 TUniteDescriptor 多出的唯一字段 | `#18535` `GfxPorteurBatiment`（class 43） | **共享雷区**：`#18535` 有 4 条入边（`#18529` 常量、FOB Position `#34306`、本类、`#114240`）。要改先 clone `#18535`，并把本字段和 `#114240.GfxDescriptorPorteur` 一起指 clone；不要指 `#113507` |
| `Modules` | `List<Map<TableString,ObjectReference>>`（schema 显示 `List`） | 1/1，4 项 | 模块槽列表；每项单键 Map：槽名→ObjectReference | 4 槽：`Flags`→114239、`Position`→114240、`ApparenceModel`→114241、`MouvementHandler`→114242，**全部直挂** | 按 key 不按索引；无 selector/filter。4 个模块对象只被本单位引用，但它们的下游 `#18535` 共享、`#113507` 独占。删槽/换类前备份；不能套 T-34 的 selector 三跳 |

### 2.1 两个名字：`_ShortDatabaseName` 与 `ClassNameForDebug`

- `_ShortDatabaseName = 'Descriptor_Unit_UnitBarycentre'`（STRG 29572）；`ClassNameForDebug = 'UnitBarycentre'`（STRG 29573）。
- 常规是 `_ShortDatabaseName = 'Descriptor_' + ClassNameForDebug`（4,837/4,846 个单位根本遵循）；本类**不遵守**，多了一个 `Unit_`。4,846 个单位根的 9 个例外里，8 个都在 `TUniteDescriptor`（`BatimentGhost → Descriptor_Batiment_Ghost`、`UniteGhost → Descriptor_Unit_Ghost`、`WargameGroup → WargameModularUnitGroupDescriptor`、`VictoryPoint → WargameVictoryPointUnitDescriptor`、`FakeTargetInGeoDB`、`FakeTargetForShowRoom`、`WargameFireForTestIA`、`WargameSmokeForTestIA`）；**本类是唯一一个不在 TUniteDescriptor 的例外**。
- 4,846 个 `ClassNameForDebug` 全部唯一，所以 `UnitBarycentre` 这个名字本身不重名。
- EXE 里没有 ASCII `UnitBarycentre`，也没有 `Descriptor_Unit_UnitBarycentre` 字面量；名字只存在 NDF 的 STRG / EXPR。`UniteBarycentre`（法文拼法）在 EXE 出现 11 处，是运行时类/flag/模板名，不是本 NDF 描述符名。

### 2.2 `DescriptorId` 是 16 字节，不是 u64

- 原始 16 B：`0000000000000000000000000f000000` → `struct.unpack('<4I', raw)` = **(0, 0, 0, 15)**。
- 全库 7 个声明 `DescriptorId` 的类（TUniteAuSolDescriptor 2,204、TUniteDescriptor 2,641、TAmmunition 2,092、TTypeUnitTag 11、TDynamicCampaignEventDescriptor 5、TModularUnitDescriptor 4、本类 1）**合计 6,958 个对象，16 B 值全部互不重复（0 重复）**。
- 沿用 `TUniteDescriptor` 深档的观察，4 个 LE u32 像 `[0, second, kind, seq]`：TUniteDescriptor 的第 3 项是类别码（0=OTHER 9、1=FOB 23、2=Missile 360、3=Company 2227、4=Smoke 14、5=Fire 8）。本类第 3 项 `kind=0`（OTHER 类）、第 4 项 `seq=15`；TUniteDescriptor 的 kind=0 用过的 seq 是 `1,1,2,6,18,19,20,21,4102`，**没有 15**。所以它像一个新发的、不撞号的 (kind 0, seq 15)。**这是经验归纳，不是有文档的枚举**；别把第 3/4 个 u32 当契约改。
- `schema_reference.json` 把它标成 `DescriptorId(u64)`，但实际 16 B（`core/ndf.py` 的 SIZES 有 `0x1a:16`，TYPE_NAMES 没有 0x1a 的名字）。按 8 B u64 写会截断。

### 2.3 `GfxDescriptorPorteur`：本类多出来的一个字段

- NDF 375 类里声明名为 `GfxDescriptorPorteur` 的只有 **2 个类**：`TPositionModuleDescriptor`（58/61 使用，目标 #18536×35 / #18537×17 / #113586×4 / #18535×2）和 **本类**（1/1 → #18535）。`TUniteDescriptor` / `TUniteAuSolDescriptor` 都没有这个字段。
- 本对象有**两处**指 #18535：`#114238.GfxDescriptorPorteur` 与 `#114240.GfxDescriptorPorteur`。`#18535` 是 `TGfxDescriptorPorteur`：`_ShortDatabaseName='GfxPorteurBatiment'`、`PlaqueSurLeSol=True`、`CreeSoundSlot=True`，无 mesh、无 ObjectReference 出边。
- 语义来自同类 `TGfxDescriptorPorteur` 深档与 TPosition 深档转引的 ResidentMario 手册：它是给 GFx/物理/贴地/声音槽的“porteur（载体）”配置，**不是模型**。直挂字段具体在哪个阶段被读（是否与 Position 里的那个重复）**未知**（TUDB-T2/T3）。
- 共享：#18535 的 4 条入边 = `TBaseUniteConstantes #18529.GfxPorteur_Batiment`、FOB Position `#34306`（23 个 FOB 可达）、`#114238.GfxDescriptorPorteur`、`#114240.GfxDescriptorPorteur`。**原地改影响 23 FOB + 全局常量 owner，改前 clone。**

### 2.4 `Modules`：4 个直挂槽

- 结构是 `List`（4 项），每项是单键 `Map`（`TableString` 槽名 → `ObjectReference`）。**没有 `TModuleSelector`**（对比：普通地面单位 MovementHandler/Position 等走 selector → filter → Default/override 三跳）。
- 槽名语义沿用 `TModuleSelector` 深档的 controller 命名：`Flags`→`FlagsController`、`Position`→`PositionController`、`ApparenceModel`→`MainApparenceController`、`MouvementHandler`→`MouvementHandlerController`。
- 4 个模块对象各只有 1 条入边（#114238）；因此 #114239..#114242 的字段修改只影响 UnitBarycentre，**但**它们下游的 `#18535` 是共享的（4 入边），`#113507` 仅 1 入边。
- 与其他“特殊单位”的模块对照：`UniteGhost #114236` 只有 `Flags`；`BatimentGhost #114233` 只有 `Flags`+`Label`；`FakeTargetInGeoDB #114260` 5 槽（Flags/Position/Visibility/ScannerConfiguration/Scanner）；`VictoryPoint #114261` 3 槽。**只有 UnitBarycentre 有 MouvementHandler（重心）**。

---

## 3. 引用关系：它引用谁 / 谁引用它

### 3.1 出边（5 条 ObjectReference）

| 路径 | 目标 | 类 |
|---|---|---|
| `Modules[0]`（key `Flags`） | `#114239` | TFlagsModuleDescriptor |
| `Modules[1]`（key `Position`） | `#114240` | TPositionModuleDescriptor |
| `Modules[2]`（key `ApparenceModel`） | `#114241` | TApparenceModelModuleDescriptor |
| `Modules[3]`（key `MouvementHandler`） | `#114242` | TMouvementHandler_BarycentreModuleDescriptor |
| `GfxDescriptorPorteur` | `#18535` | TGfxDescriptorPorteur |

没有标量/数值字段；没有 TRAN / IMPR 字段；没有 TTypeUnit / Selection / Damage / Scanner / Fuel / WeaponManager / CompanyUnit 槽。`#114241.GfxDescriptor → #113507 (TGfxDescriptor)` 是第二层，不在本对象直接出边内。

### 3.2 入边（0 条）与唯一名字

- 递归扫描 `everything.ndfbin` 的每个对象的每个属性值（含 `List` / `MapList` / `Map` 内嵌），**0 个值指向 #114238**；反向 BFS 闭包仅 `{#114238}`。
- **唯一对外身份**：EXPR ReferenceTree 的 `EXPR[114238] = $/GFX/Everything/Descriptor_Unit_UnitBarycentre`。全库 15,874 个 EXPR slot；`Descriptor_Unit_*` 占 2,207 条（2,202 条在 TAllUnits + 2 条表外 + 3 条非 AuSol：`UniteGhost #114236`、`UnitBarycentre #114238`、`FakeTargetForShowRoom #115169`）。“EXPR 有路径”**不等于**在 TAllUnits（有 3 个反例）。
- 不在 `TAllUnits #18632.PlayableUnits`（2,225 项）；不在 `data/editor/project.json`；不在 `TUniteDescriptorConstantes #114243`（TeamUnitDescriptor / AllianceUnitDescriptor / GroupUnitDescriptor 三个字段）与 `TModernWarfareUniteDescriptorConstantes #114259`（6 字段）里。
- 4,846 个单位根里，**只有 #114238 本身**可前向到达它的 7 对象闭包；其余 4,845 个（含 T-34 #19914）都到不了。**T-34 #19914 BFS 295 个对象，交集为空。**

### 3.3 共享关系

| 对象 | 入边 | 说明 |
|---|---:|---|
| `#114238` | 0 | 无共享；仅名字根 |
| `#114239` / `#114240` / `#114241` / `#114242` | 各 1 | 只被 #114238 引用；可安全 clone 后改（但改前备份） |
| `#113507` TGfxDescriptor | 1 | 只被 #114241.GfxDescriptor 引用；`GfxFeedbackPrincipal_Batiment`，无 SousElements |
| `#18535` TGfxDescriptorPorteur | **4** | #18529 常量 + FOB Position #34306 + #114238 + #114240；23 个 FOB 可达。**不可原地改** |
| `#18532` / `#18536` 等其它 Porteur | — | 与本类无关；别把 #18535 与它们混 |

---

## 4. 原生侧：RTTI 继承、vtable、注册与脚本字串

> 全部为 WarGame3.exe（`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B）**只读静态**检查；未启动游戏、未挂调试器。RTTI 解析法同 `archive/shelved/tools_legacy/re_rtti.py`（COL→CHD→BaseClassArray）、capstone 反汇编。

### 4.1 RTTI 继承链

`re_rtti.txt L7872`：`.?AVTUniteDescriptorBarycentre@IA@Eugen@@`（name VA `0x1ECDDC0`，TypeDescriptor 结构 `0x1ECDDC0−8 = 0x1ECDDB8`）。
COL `0x1BB37EC` → CHD `0x1BB3800`（10 个 base，按 RTTI 的枚举顺序）：

1. `TUniteDescriptorBarycentre`
2. **`TUniteDescriptor`** ← 直接基类
3. `TModularUnitDescriptor`
4. `TSaveableDescriptor`
5. `TBaseClass (RTTI::Eugen)`
6. `TAbstractBaseClass (RTTI::Eugen)`
7. `TWeakAndRefCountableWithVirtualDestructor`
8. `TWeakAndRefCountable`
9. `TSafeCountable`
10. `TClassWithVirtualDestructor`

对照：`TUniteDescriptor` CHD 有 9 个 base（`TUniteDescriptor → TModularUnitDescriptor → TSaveableDescriptor → …`）；`TUniteAuSolDescriptor` CHD 有 10 个 base，base[1] 也是 `TUniteDescriptor`。**所以 C++ 层 TUniteDescriptor 是 TUniteAuSolDescriptor 与本类的共同父类；NDF 层三者是三个独立 schema 类，无继承。**

### 4.2 vtable（15 槽，只差 2 个）

| 类 | primary vtable | `.text` 槽数 | 0-based 与 TUniteDescriptor 不同处 |
|---|---|---:|---|
| `TUniteDescriptorBarycentre` | `0x19B75A8` | 15 | —（基准） |
| `TUniteDescriptor` | `0x19B7568` | 15 | 槽 0、2 |
| `TUniteAuSolDescriptor` | `0x19B70F8` | 15 | 槽 0、2、11 |

- 槽 0 = scalar deleting destructor（写回自身 vtable）。槽 2 = `mov eax, [0x204B180]; ret`（返回该类的全局注册对象）；TUniteDescriptor 返回 `[0x204B194]`，TUniteAuSol 返回 `[0x204AFF4]`。**其余 13 个槽与 TUniteDescriptor 完全同址**——本类没有明显的额外虚方法逻辑，主要差异是这个类的类型 token/注册对象。
- `TUniteBarycentre`（运行时单位）与描述符类不同：TD `0x1EA377C`，主 vtable `0x19B75E8`（34 个 `.text` 槽）+ 6 个次 vtable，继承 `TBaseUnite → TBaseUnite_Abstract → TModularUnitInstance → TIdentifiableObject → TKillable → …`。`TBaseUniteListWithEvent<TUniteBarycentre,OnKilledEvent>` / pool / singleton 在 `re_rtti.txt L7873/7886/7887`。

### 4.3 构造与类注册

- 构造 `0xBA25C0`：`mov ecx,[0x204B180]` → push `0x108` → `call 0x556F90`（分配 0x108 B）→ `call 0xB9BAA0`（基类构造）→ `mov [esi], 0x19B75A8`。**对象大小 0x108 B**。
- 类注册 `0xB9E430`：若 `[0x204B180]==0` → `push 0; push 0x108; push 0x19B76EC`（字符串 `'TUniteDescriptorBarycentre'`）`; push 0xBA25C0; push [0x204B194]; call 0x54F140` → 存 `[0x204B180]`。启动时把类名、大小、构造、类型 token 登记到类型表。
- EXE 中 `TUniteDescriptorBarycentre` 只出现 2 次：RTTI 名（`0x1ECDDC4` 子串）与注册名字符串（`0x19B76EC`，被 `0xB9E496 push`）。没有 `TPropertyTraits<TUniteDescriptorBarycentre>` 等 typed 引用（对比 TUniteDescriptor 的 name 搜索有 64 次，包含许多 trait）。
- `re_rtti.txt` 另有 `TUniteBarycentre`（L6598）以及 `TMouvementHandler_Barycentre` / `...ModuleDescriptor`（L7351–7352）。

### 4.4 EXE 字符串与脚本线索

| 字符串 | VA | xref | 邻域 / 读法 |
|---|---|---|---|
| `CreateUniteBarycentre` | `0x1DAFFE0` | `0x00A54A08 push` | 邻 `CreateBaseUniteFromSave`、`CreateUnitFromPython`、`SetTeam`、`TVariableUnitGroup`；推断是 `TVariableUnitGroup` 的脚本方法。**签名未证** |
| `ChangeListUnitToFollow` | `0x1DAF634` | `0x00A53CC9 push` | 邻 `TUniteBarycentre`（`0x1DAF64C`）、`TUniteGhost`、`TUniteFakeTarget`；推断是 `TUniteBarycentre` 的方法。**签名未证** |
| `ComputeBarycentreForUnitList` | `0x1DA3AC0` | `0x00A25B7B push` | 邻 `ReinitHud`、`CreateHudElements` 等 HUD 方法名；推断 HUD/界面侧 |
| `UniteBarycentre` | `0x199BC68` 等 11 处 | `0x009EC4D9 push`（其中一处） | 多为 RTTI/模板名（`TUniteBarycentre`、`TBaseUniteListWithEvent<...>`）或 flag/标签串；**是否对应 InitialFlagSet=[97] 未证** |

- **负结果**：EXE 中没有 ASCII `UnitBarycentre`，也没有 `Descriptor_Unit_UnitBarycentre`。26 个出货 `.xyz`（Python 2.7 字节码容器）的 code objects 里 `Barycentre` / `CreateUniteBarycentre` / `ComputeBarycentreForUnitList` **0 命中**（batch41 解过，本次沿用）。所以官方脚本调用点没找到；引擎/动态战役侧可能另有创建路径（未证）。
- 这些字串与 `TVariableUnitGroup`/`TUniteBarycentre` 的存在只证明“有这条 native/脚本路线”，**不证明本 NDF 描述符 #114238 被谁、何时创建**。

---

## 5. 家族边界：它不是什么

三个名字极易混：

| 名字 | 层 | 对象 | 数量 | 说明 |
|---|---|---:|---:|---|
| `TUniteDescriptorBarycentre` | NDF class（本类） | `#114238` | 1 | 单位描述符；5 属性；top 命名根 |
| `TMouvementHandler_BarycentreModuleDescriptor` | NDF class（模块） | `#114242` | 1 | 挂在 #114238.Modules[3]；只有 ControllerName |
| `TUniteBarycentre` | C++ 运行时类 | NDF 无对象 | 0 | 继承 TBaseUnite；由脚本/引擎创建的运行时单位 |
| `TUniteDescriptor` | NDF class（基类/另一类） | 2,641 个 | 2,641 | NDF 独立类；本类的 C++ 直接基类，但不是同一个 NDF 类 |

NDF 类对比：

| 类 | class_id | 实例 | 声明属性 | 关键字 |
|---|---:|---:|---:|---|
| `TUniteAuSolDescriptor` | 81 | 2,204 | 35 | 可战斗主单位（T-34 #19914） |
| `TUniteDescriptor` | 82 | 2,641 | 22 | 公司 2,227 / 导弹 360 / FOB 23 / Smoke 14 / Fire 8 / OTHER 9 |
| **`TUniteDescriptorBarycentre`** | **275** | **1** | **5** | 重心 helper；~ `TUniteDescriptor` 子类（RTTI）但 **NDF 独立**，不算进 2,641 |
| `TModularUnitDescriptor` | 278 | 4 | 4 | 组/联盟等 |

- **不要因为 RTTI 继承就给本对象写 TUniteDescriptor 的字段**：NDF 是严格 schema（对象只能带本类声明的属性；全库越界 0 次）。本类 5 个属性之外加任何字段都会被 schema 拒绝。
- 反过来，**不要因为 NDF 是独立类就说它不是 TUniteDescriptor**：C++ RTTI 上它 `is-a TUniteDescriptor`（CHD base[1]）。若某个 C++ API 接收 `TUniteDescriptor*`，理论上可能接受它（未测，也无 NDF 字段这样引用）。
- **T-34 链**：`Unit_T34_85M #19914 → Modules['MouvementHandler'] → TModuleSelector #22640 → TMouvementHandlerLandVehicleDescriptor #36088`；与 `#114242` 无关；T-34 的 295 对象 BFS 与本闭包交集为空。

---

## 6. 怎么用 / 怎么改

### 6.1 定位

- `python core\ndf_explore.py object 114238 --depth 2`
- `python core\ndf_explore.py props TUniteDescriptorBarycentre`
- `unit_inventory.csv`：`UnitBarycentre,114238,TUniteDescriptorBarycentre,,,,7,7`；`units_index.json` 的 `units` 列表含 `UnitBarycentre`。`data/editor/project.json` 里没有它。
- 不在 TAllUnits，不在牌组/军械库；没有 `TypeUnit` 等可购买字段。**别当作普通单位模板**（用途是脚本/动态重心 helper，具体用途未证）。

### 6.2 按目标改哪里

| 想改什么 | 改哪里 | 备注 |
|---|---|---|
| 可见/反馈 | `#114241`（ApparenceModel 模块）的 `GfxDescriptor → #113507`（TGfxDescriptor，仅短名 `GfxFeedbackPrincipal_Batiment`，无 SousElements） | `#113507` 只 1 入边（#114241），可 clone；别往里加 SousElements 当 info_panel |
| 位置/贴地载体 | `#114240`（Position 模块）的 `GfxDescriptorPorteur → #18535`、`PorteurMustBeVisible=True`；另有 `#114238.GfxDescriptorPorteur → #18535` | 两处同指 #18535；要改一起改并先 clone #18535（4 入边，23 FOB 共享）。`#114240` 只有 3 属性（无 Radius/InGeoDb） |
| flag / 身份 | `#114239.InitialFlagSet=[97]`（Unique to UnitBarycentre） | 改先 clone #114239；97 是否＝“UniteBarycentre”标签未证（BARY-T6） |
| 重心 / 移动 | `#114242.ControllerName='MouvementHandlerController'`；均值逻辑在原生 `TMouvementHandler_Barycentre` | NDF 无数值可调；`BARY-T1..T6` 见 batch41 深档 |
| 模块槽增删/换类 | `#114238.Modules` 的 4 个 key | 无 selector；按 key 不按 index |
| 名字/身份 | `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId` | 见 §2.1–2.2；原地改有失联/ID 风险 |
| 新增第二实例 | 无现成路线 | 0 入边、仅 EXPR 名；clone 后既没有新 EXPR 路径也没有脚本入口；未知 |

### 6.3 克隆：deep_clone 只拷 2 个对象

`core/deep_clone.py` 的 `CLONE_CLASSES` = `{TModuleSelector, TWeaponManagerModuleDescriptor, TTurretTwoAxisDescriptor, TMountedWeaponDescriptor, TAmmunition, TApparenceModelModuleDescriptor, TModernWarfareHitRollRule, TTypeUnitModuleDescriptor, TModernWarfareDamageModuleDescriptor, TModernWarfareScannerModuleDescriptor, TTurretSkeletonModuleDescriptor, TCriticalEffectModuleDescriptor}`。

实测（未写文件，只调 `_collect`）：

```python
# ndf_container.Container(raw) + ndf_edit.NdfEditor(raw) + ndf_build.parse(cont)
deep_clone._collect(doc, ed, 114238, 8, [200], set(), [])
# -> [114238, 114241]   # 类: TUniteDescriptorBarycentre, TApparenceModelModuleDescriptor
```

- 根（114238）总会被拷；但只有 `TApparenceModelModuleDescriptor` 在 `CLONE_CLASSES` 里，所以只顺带拷 `#114241`。#114239 Flags、#114240 Position、#114242 MouvementHandler **仍指原对象**（共享）。要完全隔离须手动 clone 这 3 个（以及要改的 #113507 / #18535）。
- `clone_unit_deep` 会把根的两处字符串改名：`ClassNameForDebug = new_name`、`_ShortDatabaseName = 'Descriptor_' + new_name`（**丢掉本来的 `Descriptor_Unit_UnitBarycentre` 旧例外格式**），并且不会新增 EXPR 路径、不会改 DescriptorId。若只是做静态实验 OK；要让引擎找新对象则未知。
- 不推荐用 `deep_clone` 直接克隆一个“第二个 UnitBarycentre”并期待它生成——没有证据 `CreateUniteBarycentre` 能选描述符。

### 6.4 改 #18535 / #113507 时

- `#18535` 有 4 入边（`#18529 TBaseUniteConstantes.GfxPorteur_Batiment`、FOB Position `#34306`、`#114238`、`#114240`）。**先 clone**（复制为新的 `TGfxDescriptorPorteur`，新 `_ShortDatabaseName`），再把本对象字段和 `#114240` 的字段都指 clone。不要原地改 `PlaqueSurLeSol` / `CreeSoundSlot` 等 Bool——23 个 FOB 共用。
- `#113507` 只有 `#114241` 一条入边，可 clone 后改 `_ShortDatabaseName` 或替换；但它只有短名，没字段可调。`#114241` 没有 Depiction（全库 47 个无 Depiction ApparenceModel 之一：46 FOB + 1 UnitBarycentre），不要套普通单位的 Depiction 链。
- `#114239/#114240/#114242` 均只 1 入边，修改他们自身字段只影响这个重心单位；但 `#114240` 的 `GfxDescriptorPorteur` 还指共享 #18535。

---

## 7. 数据分布 / 覆盖

| 指标 | 值 |
|---|---:|
| `TUniteDescriptorBarycentre` 对象 | 1（`#114238`，top=True） |
| 声明属性 | 5（全部 1/1） |
| ObjectReference 出边 | 5（→ 5 个不同目标，4 个类） |
| ObjectReference 入边 | **0** |
| 反向闭包 | 1（仅自己） |
| 前向 BFS | 7 个对象 / 6 个类 |
| 单位根总数 | 4,846 = TUniteAuSol 2,204 + TUniteDescriptor 2,641 + 本类 1 |
| 可达本闭包的单位根 | 1（`#114238` 自己） |
| TAllUnits.PlayableUnits | 2,225；不含本类 |
| `Descriptor_Unit_*` EXPR path | 2,207（其中 3 条非 AuSol：UniteGhost / UnitBarycentre / FakeTargetForShowRoom） |
| EXPR / IMPR slots | 15,874 / 328 |
| 全库 DescriptorId 唯一值 | 6,958 / 6,958（0 重复） |
| 全库 ObjectReference 值 | 385,763（含 List/MapList/Map 内嵌） |
| class 数量分布 | 231 个类 >1 实例；144 个类 =1 实例；0 个空类 |

---

## 8. 坑（配 JSON `pitfalls`）

1. 三个名字（+ 基类四者）不要混：本类 `TUniteDescriptorBarycentre` #114238 ≠ 模块 `TMouvementHandler_BarycentreModuleDescriptor` #114242 ≠ 运行时 `TUniteBarycentre` ≠ `TUniteDescriptor`（2,641 个）。
2. **NDF 无继承**：RTTI 是 TUniteDescriptor 子类，但只能写 5 个声明字段；加了 TUniteDescriptor 字段会被 schema 拒。
3. **0 入边 ≠ 没人用**：唯一名字挂点是 EXPR `$/GFX/Everything/Descriptor_Unit_UnitBarycentre`；改/删名字有失联风险。不要只看引用图判“孤岛可删”。
4. 不在 TAllUnits / 牌组 / 军械库 / 编辑器 project；不是可玩单位。
5. **#18535 共享**：本对象和 Position 两处都指它；它还有 #18529 与 FOB Position #34306 两条入边（23 FOB）。**要改先 clone**，并把本字段与 #114240 一起改指 clone。
6. **#18535 vs #113507 别混**：前者 TGfxDescriptorPorteur（4 Bool + 短名、无 mesh、`GfxPorteurBatiment`），后者 TGfxDescriptor（只有短名 `GfxFeedbackPrincipal_Batiment`、无 SousElements）。
7. **#113507 不是 builder info_panel**：没有 SousElements；24 个 info_panel 的 builder 目标另有 24 个对象。
8. **Flags [97] 不是通用 flag**：全库仅 #114239 使用；不要当 bitmask 或给普通单位加；对应 `UniteBarycentre` 标签未证。
9. **deep_clone 只拷 [114238, 114241]**：Flags/Position/MouvementHandler 仍共享；clone 改名会丢掉旧 `Unit_Unit` 拼法、不新增 EXPR；DescriptorId 也不换。
10. **别套 T-34 的 Position selector 三跳**：本类 4 槽全直挂，无 selector/filter。
11. **别给 #114240 补 Radius/InGeoDb/RelativeScanningPosition/CameraFollower**：原版就 3 属性，稀疏是原貌。
12. **DescriptorId 不是 u64**：16 B / 4×LE u32；克隆换全 16 B，不要照抄 (0,0,0,15)。
13. **EXE 字符串不证明签名/调用**：`CreateUniteBarycentre` / `ChangeListUnitToFollow` / `ComputeBarycentreForUnitList` 各只有 1 条 push xref；26 个出货 .xyz 0 命中；无 `Descriptor_Unit_UnitBarycentre` 字面量。
14. **用途未证**：没有 Damage/Scanner/TypeUnit/Fuel；可能是脚本锚点/HUD 取景/队形/AI（纯推测）；不要写进普通牌组。
15. **E-001/E-004 不适用本类**：没有 import / TRAN 字段；把 `_ShortDatabaseName` 的 STRG 索引当 `n.trans[...]` 是错的。

---

## 9. 不确定项 / open questions

1. **谁创建、按什么找它**：官方脚本/动态战役里哪条代码调 `TVariableUnitGroup.CreateUniteBarycentre`？26 个出货 .xyz 无 Barycentre；EXE 只有字符串 + push xref，无 `Descriptor_Unit_UnitBarycentre` 字面量。查找是按 EXPR 名、RTTI class，还是固定 descriptor id？
2. **直挂 `GfxDescriptorPorteur` 被谁读**：只有本类与 TPosition 声明该字段名；与 `#114240.GfxDescriptorPorteur` 是冗余 / fallback / 不同阶段读取（porteur 实例化 vs 位置模块）？删掉/改指会怎样（TUDB-T2/T3）？
3. **为什么不在 TAllUnits / 两个 UniteDescriptorConstantes**：TUniteDescriptor 的 9 个 OTHER 大多在 constants 里，本类却不在；是否只由 `TBaseUniteListWithEvent<TUniteBarycentre,OnKilledEvent>` 单例/native 持有？
4. **DescriptorId (0,0,0,15) 的 kind=0 / seq=15**：含义、是否全局序号、重复会怎样；只观察自 2,641 个 TUniteDescriptor 的归纳。
5. **UnitBarycentre 的用途**：动态战役/脚本锚点、镜头取景（ComputeBarycentreForUnitList 在 HUD 方法名簇旁）、队形跟随、AI、还是内测？它没有战斗字段，如何被脚本拿句柄、是否影响目标选取、是否可见，均未知。
6. **运行时类如何由描述符实例化**：`TUniteBarycentre`（C++）如何从 `TUniteDescriptorBarycentre` 创建？每局唯一？存档/读档如何恢复？`TBaseUniteListWithEvent<...>` singleton 的职责？
7. **flag 97 与 'UniteBarycentre' 字符串**：11 处 `UniteBarycentre` 里哪些是 flag、哪些是模板名/RTTI 名，未逐一归位。
8. **脚本 API 签名**：CreateUniteBarycentre 的参数（组？位置？朝向？描述符？）与返回值；ChangeListUnitToFollow 接受什么列表；ComputeBarycentreForUnitList 谁调用、返回什么。
9. **vtable 差异含义**：15 槽中仅槽 0（析构）和槽 2（[0x204B180] getter）与 TUniteDescriptor 不同，其余 13 槽同址；本类是不是“只换 RTTI 类型、没有自己的虚逻辑”？没有 PDB，不能把槽映射回函数名。
10. **#113507 是否有实际可见作用**：只有短名、无 SousElements；ApparenceModel 无 Depiction 是否意味着 UnitBarycentre 永远无模型？还是用 #18535 + 建筑反馈根显示某个“建筑反馈”？
11. **`_ShortDatabaseName` 多出来的 `Unit_`**：是历史拼写还是引擎硬编码需要？`deep_clone` 自动生成的 `Descriptor_`+新名 是否还识别？
12. **所有改动的真实后果**（名字/ID/直挂 Porteur/模块槽删除/进 TAllUnits）都未实测：TUDB-T1..T6。

---

## 10. 实验规格（全部 not_run，由 lead 统一测试通道执行；本子 Agent 不启动游戏）

> 本档案 tests 偏向 **descriptor 身份**；与 batch41 `TMouvementHandler_BarycentreModuleDescriptor` 的 BARY-T1..T6 互补（BARY-T1 重心均值、BARY-T2 改 ControllerName、BARY-T3 删 MouvementHandler 槽、BARY-T4 挂普通单位、BARY-T6 flag 97）。执行时尽量合并同一场景。前置困难：目前没有已知的官方调用 `CreateUniteBarycentre` 的入口（26 个 .xyz 无命中）——需先找/写一个触发脚本。

| id | 状态 | 做什么 | 判读 |
|---|---|---|---|
| **TUDB-T1** | not_run | 副本把 `#114238._ShortDatabaseName` 改为 `'Descriptor_Unit_UnitBarycentre_Test'`（ClassNameForDebug 不动），用动态战役/自写脚本触发 `TVariableUnitGroup.CreateUniteBarycentre`，原版对照；看日志/是否生成/崩溃 | 创建失败或日志报找不到 descriptor → 引擎按 EXPR 名找本类；照常 → 查找走 RTTI/class 或固定 id，名只给工具 |
| **TUDB-T2** | not_run | clone `#18535` 得 P'（可把 PlaqueSurLeSol/CreeSoundSlot/AligneSurLeSol 与原件取反）。A=只改 `#114238.GfxDescriptorPorteur`→P'（`#114240` 仍→#18535）；B=只改 `#114240.GfxDescriptorPorteur`→P'；C=两处都→P'；原版对照。生成 UnitBarycentre 后看贴地/贴片/声音/日志 | A 变化→直挂字段被读；只有 B/C 变化→位置模块那条生效（直挂冗余）；都不变→可能不可见或 Bool 无可见效果 |
| **TUDB-T3** | not_run | 副本删除 `#114238.GfxDescriptorPorteur`（或改指 `#113586 GfxPorteurUniteTerrestrePlaqueSurSol` / `#18536 GfxPorteurUniteTerrestre`），保持 `#114240→#18535`，生成 UnitBarycentre，看加载/崩溃/外观 | 仍正常→字段可选/未读；失败或崩溃→必需世界载体引用；无外观差异→载体配置看不见或看 Position 那条 |
| **TUDB-T4** | not_run | 副本把 `#114238.DescriptorId` 16 B 改成与现有对象相同（例 `UniteGhost #114236`）；对照用全新随机 16 B。运行会生成 UnitBarycentre 的场景，看日志/数量/存档 | 重复报错/覆盖/崩溃→全局索引键（需唯一）；无差异→可能只编辑器/加载器用 |
| **TUDB-T5** | not_run | 副本把 `#114238` 追加进 `TAllUnits #18632.PlayableUnits`（或替换某项），进军械库/牌组看是否出现、可买、部署；是否因缺 TypeUnit/Factory/价格而崩溃 | 出现为可买单位→TAllUnits 是可见性门禁、缺字段被默认补齐；不出现→还有更早的 class/TypeUnit/Factory 过滤；崩溃→不能当普通单位登记 |
| **TUDB-T6** | not_run | 与 BARY-T1 合并：脚本副本里用 `TVariableUnitGroup` 调 `CreateUniteBarycentre()`、`ChangeListUnitToFollow` 设 2–4 个可移动成员；每 0.2 s 读重心单位位置 vs 成员坐标算术平均；并确认生成的是否为本类 #114238 描述符的实体 | 位置=(Σx/N,Σy/N,Σz/N)→支持 0xB2A180 均值读法；不等→有插值/权重/部分计入（查 +0x164）；也确证本类是否实际被脚本创建 |

---

## 11. 证据 & 来源

### 11.1 主要证据（可复算）

- **全库重算**（2026-12-22，`everything.ndfbin` 1,578,004 B；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top / 385,763 条 ObjectReference 值）：class `TUniteDescriptorBarycentre` = class_id **275**，对象数 **1**；`#114238 top=True offset=17,335,252`；声明属性 5 个（prop_id 1582–1586）。
- **字段值**：DescriptorId 原始 16 B `0000000000000000000000000f000000` → LE u32 `(0,0,0,15)`；`_ShortDatabaseName` STRG 29572 = `Descriptor_Unit_UnitBarycentre`；`ClassNameForDebug` STRG 29573 = `UnitBarycentre`；`GfxDescriptorPorteur` → `(18535, class 43)`；Modules 4 个 Map 项 → 114239/114240/114241/114242。
- **出边 5**：`Modules[0..3]` + `GfxDescriptorPorteur`；**BFS 7**：`114238, 114239, 114240, 114241, 114242, 18535, 113507`。
- **入边 0**（全对象/全 List/Map/MapList 递归扫描）；反向闭包 `{114238}`；4,846 单位根中仅 #114238 可达；T-34 #19914 BFS 295 ∩ 闭包 = ∅。
- **EXPR**：15,874 slots / IMPR 328；`EXPR[114238] = $/GFX/Everything/Descriptor_Unit_UnitBarycentre`；`Descriptor_Unit_*` 2,207 条（含 3 个非 AuSol：UniteGhost / UnitBarycentre / FakeTargetForShowRoom）。
- **不在** TAllUnits #18632.PlayableUnits（2,225）；不在 `data/editor/project.json`；不在 TUniteDescriptorConstantes #114243（3 字段）/ TModernWarfareUniteDescriptorConstantes #114259（6 字段）。`unit_inventory.csv` 有 `UnitBarycentre,114238,TUniteDescriptorBarycentre,,,,7,7`。
- **命名**：4,846 个单位根 ClassNameForDebug 全唯一；4,837 个 `_ShortDatabaseName == Descriptor_+ClassNameForDebug`；9 个例外里本类是唯一不在 TUniteDescriptor 的（8 个都在 TUniteDescriptor）。
- **共享**：#114239/#114240/#114241/#114242 各 1 入边（都来自 #114238）；#113507 1 入边（#114241）；#18535 4 入边（#18529、#34306、#114238、#114240）。
- **模块属性**：Flags [97]；Position（3 属性）；ApparenceModel（GfxDescriptor#113507 `GfxFeedbackPrincipal_Batiment`，只有 _ShortDatabaseName）；MouvementHandler（ControllerName）。
- **RTTI**：`re_rtti.txt L7872`；COL `0x1BB37EC`，CHD `0x1BB3800`，10 个 base，base[1]=`TUniteDescriptor`；primary vtable `0x19B75A8` 15 个 `.text` 槽，仅槽 0、2 与 `TUniteDescriptor` `0x19B7568` 不同；`TUniteAuSolDescriptor` 0x19B70F8 也继承 TUniteDescriptor（CHD base[1]）。
- **构造/注册**：ctor `0xBA25C0` 分配 0x108 B + 写 vtable；注册 `0xB9E430` 用名字串 `0x19B76EC`、0x108、ctor、type token；EXE 中 `TUniteDescriptorBarycentre` 仅 2 处（RTTI 名 + 注册串）。
- **EXE 字串**：`CreateUniteBarycentre` 0x1DAFFE0（xref 0xA54A08）；`ChangeListUnitToFollow` 0x1DAF634（0xA53CC9）；`ComputeBarycentreForUnitList` 0x1DA3AC0（0xA25B7B）；`UniteBarycentre` 11 处；无 ASCII `UnitBarycentre` / `Descriptor_Unit_UnitBarycentre`。
- **deep_clone**：`_collect(..., 114238, ...)` → `[114238, 114241]`。
- **schema**：schema_reference（objects=1，5 props 全 used/total=1/1）；class_schema_all property_count=5；`docs/UNIT_SCHEMA.md` L570。

### 11.2 Sources（含社区检索）

- [data/ndf/everything.ndfbin](../../../data/ndf/everything.ndfbin)（Build 131544，2026-12-22 只读重算）。
- [schema_reference.json](../../../data/reports/schema_reference.json) → `TUniteDescriptorBarycentre`；[class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json)；[unit_inventory.csv](../../../data/schema/unit_schema/unit_inventory.csv)（`UnitBarycentre,114238,TUniteDescriptorBarycentre,,,,7,7`）；[units_index.json](../../../data/schema/unit_schema/units_index.json)。
- [docs/UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L570；[docs/NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.3（严格 schema、无继承）；[docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2；[docs/modules/DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001/E-004（本类不适用）。
- 同族深档：[TMouvementHandler_BarycentreModuleDescriptor.md](TMouvementHandler_BarycentreModuleDescriptor.md)（batch41，父对象、4 槽、BARY-T1..T6、0xB2A180 均值）、[TUniteDescriptor.md](TUniteDescriptor.md)（2,641 个；独立的类；DescriptorId 结构）、[TUniteAuSolDescriptor.md](TUniteAuSolDescriptor.md)、[TModularUnitDescriptor.md](TModularUnitDescriptor.md)（若已交）；`TUniteDescriptorConstantes.md` 本批仍在研究、尚不存在（本档引用的是数据对象 #114243，不是它的档案）。
- 模块/下游深档：[TFlagsModuleDescriptor.md](TFlagsModuleDescriptor.md)（97 仅 UnitBarycentre）、[TPositionModuleDescriptor.md](TPositionModuleDescriptor.md)（#114240 三属性、#18535 4 入边、入边 447 的来源、ResidentMario 手册转引）、[TApparenceModelModuleDescriptor.md](TApparenceModelModuleDescriptor.md)（#114241 无 Depiction、#113507 支路）、[TGfxDescriptor.md](TGfxDescriptor.md)（#113507、BFS 7）、[TGfxDescriptorPorteur.md](TGfxDescriptorPorteur.md)（#18535、4 入边、4 Bool 语义）、[TBaseUniteConstantes.md](TBaseUniteConstantes.md)（#18529.GfxPorteur_Batiment→#18535、#18535 4 入边）。
- 旧浅档：[docs/modules/05-identity-logic.md](../../modules/05-identity-logic.md)（TFlags/TPosition 入边提到 TUniteDescriptorBarycentre）；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md` L54（旧归类：1 对象 / 5 属性 / clone）。
- 逆向：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L7872、L7873、L7886、L7887、L6598、L7351–7352；`re_pe.py` / `re_rtti.py` / `vt_of_method.py`；`re_xrefs.pkl`（xref 索引）。
- WarGame3.exe 只读静态：RTTI COL/CHD、vtable、ctor、注册、字符串 xref（`0x1DAFFE0→0x00A54A08`、`0x1DAF634→0x00A53CC9`、`0x1DA3AC0→0x00A25B7B`）；未启动游戏。
- **社区检索（web_search，2026-12-22）**：`"TUniteDescriptorBarycentre"`、`"UnitBarycentre" Wargame Red Dragon`、`"CreateUniteBarycentre" WarGame`、`"ChangeListUnitToFollow" Eugen`、`"TVariableUnitGroup" Wargame`、`Wargame Red Dragon barycentre unit modding` —— **无 Wargame 专属有效命中**（只出现无关的数学/其它游戏 barycentre）；`archive/research`（rd_mod-src、WGRD-Mod-Toolkit-src、WRG-Patcher-src）里 `Barycentre|barycentre|barycenter` **0 命中**（2026-12-22 复扫）。**没有外部字段释义可引用。**

### 11.3 复算片段（只读）

```python
import sys, struct
sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TUniteDescriptorBarycentre')          # 275
objs = [o for o in n.objects if o.class_id == cid]          # [114238]
o = objs[0]; print(o.top, o.offset)                         # True 17335252
pn = {p.id: p.name for p in n.properties}
print([(pn[pid], hex(v.type), v.value if v.type != 0x11 else len(v.items)) for pid, v in o.props])
# DescriptorId 16B: struct.unpack('<4I', raw) == (0,0,0,15)
# EXPR: ReferenceTree 节点 3×u32 (token, slot, childCount)，子偏移相对 node+12
off, size = n.section('EXPR'); blob = n.data[off:off+size]; mp = {}
def walk(pos, path, vis):
    if pos in vis: return
    vis.add(pos); tok, slot, cnt = struct.unpack_from('<III', blob, pos)
    if tok != 0xFFFFFFFF: path = path + [n.trans[tok]]
    if slot != 0xFFFFFFFF: mp[slot] = '/'.join(path)
    for k in range(cnt):
        walk(pos + 12 + struct.unpack_from('<I', blob, pos + 12 + 4*k)[0], path, vis)
walk(0, [], set()); print(mp.get(114238))
# $/GFX/Everything/Descriptor_Unit_UnitBarycentre
```

### 11.4 与既有档案的对照

- batch41 `TMouvementHandler_BarycentreModuleDescriptor`：全部父对象信息吻合（#114238、class_id 275、top、0 入边、EXPR、BFS 7、不在 TAllUnits、4,846 根中仅它可达、Flags [97]、4 槽）。
- `TUniteDescriptor` / `TUniteAuSolDescriptor` / `TFlagsModuleDescriptor` / `TPositionModuleDescriptor` / `TApparenceModelModuleDescriptor` / `TGfxDescriptor` / `TGfxDescriptorPorteur` / `TBaseUniteConstantes`：计数与引用逐项吻合（如 `#18535` 4 入边；#114240 3 属性；#113507 1 入边）。
- **新增/更正**：① RTTI 显示本类与 TUniteAuSolDescriptor 都直接继承 TUniteDescriptor（旧档没写这层）；② `TApparenceModelModuleDescriptor.md` L143 “UnitBarycentre … 它没有 ClassNameForDebug” 应读作 `#114241`（ApparenceModel 模块）没有 ClassNameForDebug——**`#114238` 确实有 `ClassNameForDebug='UnitBarycentre'`**；③ 本类是 4,846 个单位根里 `_ShortDatabaseName != Descriptor_+ClassNameForDebug` 的 9 个例外之一（旧 TUniteDescriptor 深档只列了 8 个，因为第 9 个在另一个类里）。
- 没有发现与已有档案互相矛盾的其他计数。

> 本轮只写 `data/modules/deep/TUniteDescriptorBarycentre.json` 与 `docs/modules/deep/TUniteDescriptorBarycentre.md`；`%TEMP%` 只读脚本；未改任何 NDF/其它仓库文件；未启动游戏。
