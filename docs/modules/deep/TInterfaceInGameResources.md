# TInterfaceInGameResources — 局内 UI 资源入口（3 条 import → 管理层 / HUD / 警报）

> **状态**：`needs_test` · **置信度**：`确定`（静态结构/路径/EXE 注册确定；运行期消费未测）
> **档案**：[TInterfaceInGameResources.json](../../../data/modules/deep/TInterfaceInGameResources.json) · 2026-12-22 · `deep-interfaceingame`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 15,874 EXPR 导出 / 328 个 IMPR slot / 16,219 TRAN）只读全量复核；`data/reports/schema_reference.json`；全 VFS 12,093 个 `.ndfbin` 只读扫描（0 解析失败）；UI 层 `pc\ndf\patchable\ui\*.ndfbin`（经 `core/game_data.py`）；`data/orig/WarGame3.exe.orig` 只读字符串、字符串地址 xref 与 capstone 反汇编；`archive/shelved/reverse_engineering/re_rtti.txt`。**未启动游戏、未改 NDF；`tests` 全部 `not_run`；只写了本档 JSON + MD 两个文件。**

## 0. 一句话

**`TInterfaceInGameResources` 是 everything.ndfbin 里的顶层唯一单例 `#115141`（class_id 315，EXPR `$/GFX/Everything/InterfaceInGameResources`，0 条 ObjectReference 入边）。它恰好 3 个字段，全部是 import 引用（NDF `0x09` + `0xAAAAAAAA` + u32 slot），经同文件 `IMPR` 引用树分别指向 UI 层的三个导出：`$/UI/Managers/InGameManagerHandler` → `TUIWargame2InGameManagerHandler #0`、`$/UI/Components/Wargame2InGameHUDResource` → `TUIWargame2InGameHUDResource #2226`、`$/UI/Components/UIWargame2InGameAlertMessagesResource` → `TUIWargame2InGameAlertMessagesResource #2183`。它不是单位模块，T-34 与 TWorldInterface 都到不了；它是全局的 GFX→UI 接线表，改它影响所有对局。**

### 0.1 必须先纠正的读表陷阱：`0xAAAAAAAA` 是 import，不是 TRAN

`core/ndf.py` 把 `0x09` 后面的 `0xAAAAAAAA` 命名为 `T_TRANSTABLE`（`schema_reference.json` 写作 **TransTableReference**），`ndf_explore.py` / `table_store.py` / `unit_model.py` 都直接拿它的 4 字节值去查 `n.trans[...]`。**这是误读**：

- `archive/research/WRG-Patcher-src/.../NativeValueLayout.h` L94–99：`0x09` 后若为 `0xAAAAAAAA`，它是 `ReferenceKind::IMPORT`（4 字节），否则是 OREF（8 字节）。
- 同项目 `DocumentReader.h` L35–36：先读 `TRAN` 字符串表，再 `ReferenceTree::Read(ReadSection("IMPR"), tokens)`；`IMPR`/`EXPR` 用的是同一种引用树（`ReferenceTree.h` L88–117）。
- 因此 `n.trans[296..298]` 得到的三个名字只是**把 import 下标误当 TRAN 下标**：
  - `n.trans[296] = MaterialBezierLine_BichromeNoShadow`
  - `n.trans[297] = UILayer_2DInterface_InGame`
  - `n.trans[298] = MouseCursorAnimationDefault`

**正确解析是查 `IMPR` 的 slot：296 / 297 / 298。** 三条路径解析出来恰好与三个字段名、与 UI 层的三个导出对象一一对应——这反证了 `IMPR` 才是正确表。全库其它 `0xAA` 字段（共 13,043 条 import 引用）同理；本档只更正本类，不修改其它档案/工具。

## 1. 对象、全部声明属性与原始字节

| 项目 | 全库复核结果 |
|---|---:|
| 类 / class_id | `TInterfaceInGameResources` / **315** |
| 实例 | **1**：`#115141`，top-level=True，非 top 0 |
| 类计数排名 | **232 / 375**（231 个类更多；144 个类同为 1 实例） |
| 声明属性 | **3**：prop 1746 `UIWargame2InGameManagerHandler`、1747 `UIWargame2InGameHUDResource`、1748 `UIWargame2InGameAlertMessagesResource` |
| 填充 | **3 / 3**（每字段 1/1，100%）；没有空对象、没有其它属性，也没有 `_ShortDatabaseName` / `ClassNameForDebug` / `ControllerName` |
| 值类型 | 三个都是 `0x09 T_REFERENCE` + `0xAAAAAAAA` + u32 slot：296 / 297 / 298 |
| top-level | **1 / 1**（TOPO 原表 0 基下标 24,632；1 基第 24,633；共 30,258 个 top） |
| EXPR 导出 | **1**：`$/GFX/Everything/InterfaceInGameResources` → oid 115141（路径 token：0 `$` → 8 `GFX` → 56 `Everything` → 13386 `InterfaceInGameResources`） |
| 入边 / 出边（ObjectReference） | **0 / 0**（遍历 385,812 个 OREF 槽位，含 List/MapList/Map 的键与值） |
| import 出边 | **3**（296/297/298；每个 slot 全库只被本对象用 1 次） |
| 对象记录 | 解压后 OBJE 偏移 **17,390,033**（`0x10959D1`）；**56 B** |
| 全 VFS | 12,093 个 `.ndfbin` 仅 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类（1 实例） |
| T-34 可达 | **0**：`Unit_T34_85M #19914` 的 OREF 闭包 295 对象 / 107 类，不含本类 |
| TWorldInterface 可达 | **0**：`TWorldInterface #115030` 的 OREF 闭包 18,365 对象 / 49 类，不含 #115141；两者都是顶层根，无互相引用 |

### 1.1 原始字节 X 光（#115141，56 B）

```text
3b 01 00 00   class_id = 315
d2 06 00 00   prop 1746 = UIWargame2InGameManagerHandler
09 00 00 00   T_REFERENCE
aa aa aa aa   IMPORT marker
28 01 00 00   slot 296
d3 06 00 00   prop 1747 = UIWargame2InGameHUDResource
09 00 00 00
aa aa aa aa
29 01 00 00   slot 297
d4 06 00 00   prop 1748 = UIWargame2InGameAlertMessagesResource
09 00 00 00
aa aa aa aa
2a 01 00 00   slot 298
ab ab ab ab   END_MARK
```

- 字段值 u32 在解压数据偏移 **17,390,049**（`0x10959E1`）/ **17,390,065**（`0x10959F1`）/ **17,390,081**（`0x1095A01`）。要改 import 就是改这 4 字节。
- 前邻 `#115140 TUIResourceTexture`，后邻 `#115142 TLocalisationDicoResource`。`schema_reference` 的 prop 展示顺序是字母序 Alert→HUD→Manager；PROP/OBJE 中实际是 1746 Manager → 1747 HUD → 1748 Alert。

## 2. 三个字段的全值、IMPR 路径与目标对象

`IMPR` 解析：节点 = u32 token + u32 slot + u32 childCount + childCount × u32 相对子偏移（相对 node+12），slot → 以 `/` 连接的路径。与 EXPR 同格式；`IMPR` 共 328 个 slot，328 个全被使用（13,043 条 import 引用）。

| 字段（prop_id，值偏移） | raw | IMPR[slot] | UI 层目标（文件 / 类 / 对象） |
|---|---:|---|---|
| `UIWargame2InGameManagerHandler`（1746，17,390,049） | 296 | `$/UI/Managers/InGameManagerHandler` | `managers.ndfbin` → `TUIWargame2InGameManagerHandler #0`（class_id 0，3 属性） |
| `UIWargame2InGameHUDResource`（1747，17,390,065） | 297 | `$/UI/Components/Wargame2InGameHUDResource` | `components.ndfbin` → `TUIWargame2InGameHUDResource #2226`（class_id 71，33 属性） |
| `UIWargame2InGameAlertMessagesResource`（1748，17,390,081） | 298 | `$/UI/Components/UIWargame2InGameAlertMessagesResource` | `components.ndfbin` → `TUIWargame2InGameAlertMessagesResource #2183`（class_id 63，2 属性） |

- 三个目标都是各自文件的 top-level EXPR 导出；EXPR 路径与 IMPR 路径逐字一致。
- 注意名字：`UIWargame2InGameHUDResource` 的目标路径是 `.../Wargame2InGameHUDResource`（**无 UI 前缀**）；`UIWargame2InGameAlertMessagesResource` 的目标路径却带 `UI`（`.../UIWargame2InGameAlertMessagesResource`）。不能按字段名机械拼路径。
- 全 VFS 扫描：`TUIWargame2InGameHUDResource` 与 `TUIWargame2InGameAlertMessagesResource` 仅在 `components.ndfbin` 有 1 实例；`TUIWargame2InGameManagerHandler` 仅在 `managers.ndfbin` 有 1 实例。

### 2.1 目标文件指纹与小盘

| 文件 | 大小 | SHA-256（原始读出字节） | 类 / 对象 / STRG / TRAN / EXPR |
|---|---:|---|---|
| `pc\ndf\patchable\ui\managers.ndfbin` | 568 B | `1e3129eba1f3ff34460c622ae4339ca423bd1227c6a115e64367851f6a87d569` | 4 / 4 / 0 / 19 / 4 |
| `pc\ndf\patchable\ui\components.ndfbin` | 48,651 B | `a03392ed0f4a515e1a2d18b653dae8d2d36e3e79f192361565259223d19dd9e0` | 115 / 2,816 / 1,036 / 712 / 542 |
| `pc\ndf\patchable\ui\logicmanagers.ndfbin` | 587 B | `995ee2c7e63b9db6c5ab177176af976927278ec7fe8510a625b4fdb69a734231` | 6 / 6 / 1 / 12 / 4 |

UI 层共 5 个 `.ndfbin`：`cluster.ndfbin`、`components.ndfbin`、`ingameresourceload.ndfbin`、`logicmanagers.ndfbin`、`managers.ndfbin`。其中 `ingameresourceload.ndfbin` 只有 123 B、0 类 / 0 对象 / 0 字符串（EXPR / TOPO / IMPR 节大小均为 0），用途未知。

## 3. 下游：UI 层的真实资源图

```text
TInterfaceInGameResources #115141 (everything.ndfbin, class 315)
├─ UIWargame2InGameManagerHandler  import 296 → $/UI/Managers/InGameManagerHandler
│   └─ TUIWargame2InGameManagerHandler #0 (managers.ndfbin, 3 属性)
│      ├─ OutGameManagerHandler      → #1 TUIWargame2OutGameManagerHandler
│      ├─ InGameResource             import 0 → $/UI/Components/InGameResourceWargame2
│      │   └─ TUIWargame2InGameResources #2204 (components.ndfbin, 17 属性)   ← 真正的“局内 UI 资源聚合”
│      │      ├─ UILayer             import 74 → $/UserInterface/UILayer_2DInterface_InGame
│      │      ├─ CommonResources     → #77 TUIWargame2CommonResource (15 属性)
│      │      ├─ MainContainerResource → #2225 TUIWargame2InGameMainContainerResource (5 属性)
│      │      ├─ HUDResource         → #2226 TUIWargame2InGameHUDResource (33 属性)
│      │      ├─ ChatResource        → #633 TUIWargame2GameplayChatResource
│      │      ├─ MinimapResource     → #2227 TUIWargame2InGameMinimapResources (27 属性)
│      │      ├─ FlareButtonsResource → #2228 TUIWargame2InGameHUDFlareButtonsResources (17 属性)
│      │      ├─ LabelResource       → #2229 TUIWargame2InGameLabelResource
│      │      ├─ AutoKickPanelResource → #2201 TUIWargame2InGameAutoKickPanelResource
│      │      ├─ LDHintResource      → #2230 TUIWargame2InGameLDHintResource
│      │      ├─ SelectionViewerResource → #2231 TUIWargame2InGameHUDSelection3DViewerResource
│      │      ├─ StaticViewerResource → #2232 TUIWargame2InGameHUDStatic3DViewerResource
│      │      ├─ InGameSpeedResource → #2233 TUIWargame2InGameSpeedResource
│      │      ├─ SelectionHandlerInGameResources → #628 TSelectionHandlerInGameResources
│      │      ├─ GroupSelectionReminderResources → #2182 TGroupSelectionReminderResources
│      │      └─ MousePolicyManagerResources → #2234 TUIMousePolicyManagerResources
│      └─ InGameLogicManagerHandler  import 1 → $/UI/LogicManagers/InGameLogicManagerHandler
│          └─ TWargameInGameLogicManagerHandler #0 (logicmanagers.ndfbin)
├─ UIWargame2InGameHUDResource         import 297 → $/UI/Components/Wargame2InGameHUDResource
│   └─ TUIWargame2InGameHUDResource #2226 (components.ndfbin, 33 属性)
└─ UIWargame2InGameAlertMessagesResource import 298 → $/UI/Components/UIWargame2InGameAlertMessagesResource
    └─ TUIWargame2InGameAlertMessagesResource #2183 (components.ndfbin, 2 属性)
       ├─ MessageList [17 OREF] → TUIWargame2AlertMessageResource #2184–#2200
       └─ Alignement (0.5, 0.1599999964237213)
```

### 3.1 `TUIWargame2InGameHUDResource #2226`（33 属性）

`CategoryLogisticTexture, CategoryVehicleTexture, CategoryTankTexture, CategoryInfantryTexture, CategoryHelicoTexture, CategoryPlaneTexture, CategoryReconTexture, CategorySupportTexture, SupplyIconTexture, FuelIconTexture, SupplyAmmoTexture, SupplyFuelTexture, SupplySpareTexture, SupplyingProgressBar, CallIn, ProdMenuLaunch, BulletsSupplyTexture, FuelSupplyTexture, MissileSupplyTexture, ShellSupplyTexture, LifeSupplyTexture, UnitInfosUserInputLayer, ShowUnitInfosHotkey, TurnOffWeaponsHotkey, UpdateMultiSelectionCallback, UpdateIconTypeForUnitInfosCallback, UpdateIconTypeCallback, UpdateUnitsPerCompanyCallback, HUDLeftCubeActionResources, HUDFlareButtonsResources, HUDLaunchBattleButtonResources, HUDReplayResource, HUDOrderButtonListDescriptor`

其中 3 个是 import 引用（不是 OREF）：`UnitInfosUserInputLayer` import 75 → `$/M3D/Input/UserInputLayerHandler/InputLayer_InGameUnitInfoHotkeys`；`ShowUnitInfosHotkey` import 76 → `$/KeyboardOption/HK_ShowUnitInfos`；`TurnOffWeaponsHotkey` import 77 → `$/KeyboardOption/HK_TurnOffWeapons`。其余多为 HUD 图标/回调名/资源对象。**这是“改 HUD 图标、热键、回调”的主入口，不是 #115141。**

### 3.2 `TUIWargame2InGameAlertMessagesResource #2183`（2 属性）

- `MessageList`：17 个 ObjectReference，按序 `#2184…#2200`（`TUIWargame2AlertMessageResource`，每项含 StringToken / Color / LockDuration / HUDSound）。
- `Alignement`：EugFloat2 `(0.5, 0.1599999964237213)`。
- 与 `TEnumAlertMessageType #125790.Values` 的 17 个 `AlertMsg_*` token **逐位同序**（详见 [TEnumAlertMessageType.md](TEnumAlertMessageType.md) 与 JSON）。枚举→UI 的桥是“数组下标同序”，不是对象引用。

### 3.3 UI 文件归谁加载（上下文，未证）

`pc\ndf\patchable\ui\cluster.ndfbin` 的 `TNDFTransaction` 有 `NameSpace='UI/Components'`、`UI/LogicManagers`、`UI/Managers` 等记录（另有 `UI/Tools`、`UI/Debug`）。三个目标正位于 `UI/Components` 与 `UI/Managers`、`UI/LogicManagers`。但本类三个 import 是“指向已导出的资源键”还是同时触发加载，未证。

## 4. 引用关系、可达性、共享

- **ObjectReference 入边 = 0**：遍历 126,019 对象的 385,812 个 OREF 槽位（含 Map 键/值、MapList 键/值）无任何目标为 #115141。
- **ObjectReference 出边 = 0**；只有 3 条 import 出边（296/297/298）。
- **import 入边 = 0**：没有别的对象拿 296/297/298；everything 的 328 个 IMPR 条目没有路径指向 `InterfaceInGameResources`；全 VFS 12,093 个 `.ndfbin` 里 `InterfaceInGameResources` 这个 TRAN 串也只出现在 everything.ndfbin（index 13386）里，其它文件不可能按路径 import 本对象。
- **EXPR 名是唯一登记**：`$/GFX/Everything/InterfaceInGameResources` → 115141（全 EXPORT 树 15,874 条导出里唯一）。
- **不是单位模块**：无 `ControllerName` / `_ShortDatabaseName` / 槽位；T-34 的 295 对象闭包无本类；`data/editor/project.json` 对 `TInterfaceInGameResources`、`115141`、`InterfaceInGameResources`、`UIWargame2InGame` 均 0 命中；`/unit` 不可达。
- **与 TWorldInterface #115030 无关**：两者都是 everything 的 top-level 单例；#115030 的闭包 18,365 对象不含 #115141，本对象也没有指向 #115030。二者是并列全局根，不是父/子。
- **共享**：唯一对象、0 入边、靠 EXPR 名被引擎全局取用。所有对局/所有玩家共享同一接线。**没有 per-unit 隔离，也没有可以改指的指针**——克隆 #115141 不会改变 EXPR（仍指原对象），克隆出来只会是 0 入边孤儿。要改只能在副本上改原对象对应 4 字节 import slot。

## 5. EXE 静态佐证

`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）只读扫描 + capstone：

| 证据 | 地址/内容 |
|---|---|
| RTTI | `re_rtti.txt` L5910 `.?AVTInterfaceInGameResources@Eugen@@`；L7105–7108 `TPropertyTraits<PAVTInterfaceInGameResources@Eugen@@>` 等指针属性 traits |
| 类名串 | VA `0x19932c0`（文件 0x15926c0） |
| 构造/懒初始化 | `0x97d620`：`push 0x19932c0`，申请 0xac 字节对象，写 `[0x202d710]` |
| 字段注册 | `0x985f60`：`mov esi,[0x202d710]`；push 偏移 **0x0c** + 名 `0x19932dc`（UIWargame2InGameManagerHandler）→ call `0x974c20`；push **0x10** + `0x19932fc`（UIWargame2InGameHUDResource）→ `0x974ba0`；push **0x14** + `0x1993318`（UIWargame2InGameAlertMessagesResource）→ `0x974b20`；每次 `call 0x5658a0` |
| 字段名 xref | 三个字段名 VA 的代码 xref 各 1 条，全部在 `0x985f60` 注册块内（`0x985f6b/0x985f84/0x985f9d`） |
| 单例 getter | `0x98bfb0`：`mov eax,[0x202d710]; ret`；此地址也出现在 vtable `0x1993238` 的 +8 槽（`0x1993240`） |
| 全局单例槽 | `0x202d710`（全文件 8 处代码引用：构造、注册、getter、`0x982fd0` 的包装构造等） |
| 导出路径字面量 | 文件偏移 `0x15a972d`（VA `0x19aa32d`）ASCII 串 `$/GFX/Everything/InterfaceInGameResources` |
| 导出路径字面量的限制 | 未找到直接 code xref；可能是通用路径查找/数据表引用。 |

**这些证明 C++ 类真实存在、三个字段被注册且偏移与 NDF 顺序一致；没有证明谁在什么时候读这三个字段。** 构造函数的 0xac 字节大小和 +0x0c/+0x10/+0x14 连续 4 字节槽，与 NDF 把三个字段存成 4 字节 import 索引的表示相容；三个字段的属性构造函数（0x974c20 / 0x974ba0 / 0x974b20）形态一致，但本轮未追它们各自的 C++ 模板类型。

## 6. 怎么用 / 怎么改

### 6.1 定位与读取

1. 不要从单位找：`TInterfaceInGameResources` 没有模块槽。用 `core/ndf.py` 按 `class_id=315` 或 id `#115141` 打开；EXPR 名为 `$/GFX/Everything/InterfaceInGameResources`。
2. **不要相信 `n.trans[...]` 的结果**：`core/ndf_explore.py object 115141` 会显示 `TRAN[296] MaterialBezierLine_BichromeNoShadow` 等；`table_store` 也会把它显示成 `$tran`。这些是 import 下标误当 TRAN。
3. 正确读法：取 `value.value` 的 u32（296/297/298）→ 解析 `everything.ndfbin` 的 `IMPR` 引用树 → 得到路径 → 在 `pc\ndf\patchable\ui\*.ndfbin` 的 EXPORT 树里找同名路径 → 得到目标对象。

### 6.2 想改什么，去哪里改

| 目标 | 该改哪里（不是 #115141） |
|---|---|
| HUD 兵种/分类图标、补给图标、进度条、热键输入层、回调名 | `components.ndfbin` 的 `TUIWargame2InGameHUDResource #2226`（33 字段） |
| 警报消息文案/颜色/停留/音效 | `components.ndfbin` 的 `TUIWargame2InGameAlertMessagesResource #2183.MessageList` → `#2184–#2200`；词条名与顺序在 `TEnumAlertMessageType #125790.Values` |
| 局内 UI 大资源（UILayer、CommonResources、Minimap、Chat、Flare、Viewer 等） | `components.ndfbin` 的 `TUIWargame2InGameResources #2204`（17 字段）及其引用对象 |
| 局内 UI 管理/逻辑链 | `managers.ndfbin` 的 `TUIWargame2InGameManagerHandler #0`；`logicmanagers.ndfbin` 的 `TWargameInGameLogicManagerHandler #0` |
| 改 GFX→UI 的三条接线本身 | 只改 `everything.ndfbin` 里 #115141 的 4 字节 import slot（见下） |

### 6.3 改本对象（换接线）

- 先把 `data/ndf/everything.ndfbin` 备份/复制到实验副本。
- 解压后的 data 中，三个字段的 slot 分别在 **17,390,049 / 17,390,065 / 17,390,081**（各 4 字节 u32）。直接 `struct.pack_into('<I', body, offset, new_slot)` 后重建容器；**`core/ndf_edit.py` 的 `NdfEditor.set_scalar` 不支持 `0xAAAAAAAA`（会抛 TypeError）**。不要通过表编辑器的 `$tran` 文本框写——它会把名字→`n.trans` 下标，含义完全变了。
- 新目标必须是 `everything.ndfbin` 的 `IMPR` 里**已经存在**的 slot（328 个；66 个是 `$/UI/...` 路径）。最接近的候选：296 换 299（`$/UI/LogicManagers/InGameLogicManagerHandler`）或 297；297 换 298；298 换 297。**这些都不是类型兼容的目标**，可能让 UI 初始化失败或崩溃；只是实验。
- 改后校验：重新解析 `IMPR` 确认新路径，确认目标 UI 导出存在；进游戏前先看日志/崩溃转储。
- **没有“克隆后重接”的路线**：唯一实例、0 OREF 入边、EXPR 仍指原 #115141；克隆是孤儿。要保留原版就必须整个文件副本二选一，不能热切换。

## 7. 坑

1. **`0xAAAAAAAA` ≠ TRAN**：`core/ndf.py` / `schema_reference` / `ndf_explore` / `table_store` / `unit_model` 的“TransTableReference / TRAN”显示对本类全部是假象；必须解析 `IMPR`。
2. **`UIWargame2InGameAlertMessagesResource` 不是“同名干扰”**：旧 `TEnumAlertMessageType` 档把 `TRAN 298=MouseCursorAnimationDefault` 当同名巧合；实际是 import 298 → `$/UI/Components/UIWargame2InGameAlertMessagesResource` → **UI 层 #2183（正是同名的警报资源对象）**。不是 OREF，但也绝不是“没有关系”。
3. **本类不是 17 字段的“局内 UI 资源总表”**：17 字段聚合是 UI 层的 `TUIWargame2InGameResources #2204`（`$/UI/Components/InGameResourceWargame2`），在本类经 manager handler #0 的 `InGameResource` import 0 再走一层。`TInterfaceInGameResources`（everything，#115141）≠ `TUIWargame2InGameResources`（components，#2204）。
4. **名字细节**：`UIWargame2InGameHUDResource` → 路径 `.../Wargame2InGameHUDResource`（少 `UI`）；`UIWargame2InGameAlertMessagesResource` → `.../UIWargame2InGameAlertMessagesResource`（有 `UI`）。不要按字段名机械拼。
5. **单例 × 全局**：0 OREF 入边 + top-level + EXPR 唯一；改它全局生效。没有按单位/模式隔离，也没有可重指的 OREF 指针；克隆无效。
6. **编辑器不可信**：`data/editor/project.json` 无本类条目，`/unit` 不可达；表编辑器若显示它也是按坏掉的 TRAN 解析显示，写回会写错值。只能用自写 IMPR 解析/4 字节 patch。
7. **不要拿 `n.trans[296..298]` 的相邻字符串造“错位修正”**：296/297/298 的 TRAN 字符串只是相同数值的另一个表的项；换用它们会改错值。独立反例：T-34 的 `TextureMotherCountryForInterface` raw=80，IMPR[80]=`$/UI/Components/CommonTexture_MotherCountryFlag_RDA`，与 `MotherCountry='RDA'` 对得上（23 国都对得上）；旧档“raw+8”只是 `n.trans[88]` 巧合。TBase_Apparence_Constante 的材质包字段同理。
8. **`TWorldInterface #115030` 不是父对象**：两者都在 everything 顶层、都 0 OREF 入边；TWorldInterface 闭包不含 #115141。不要因为名字都像 UI 就以为有边。
9. **别把 #2183 的 MessageList 与枚举混在一起**：枚举 #125790 与 #2183 `MessageList` 是下标同序（无 OREF）；本类的 import 只指向 #2183。改枚举不会改 UI 记录；改 UI 记录也不会改枚举。两边都要保持 17 项顺序对应。
10. **全 VFS 唯一**：只有 everything 有本类，只有 components/managers 有各目标；不要找“第二份可替换的同名单例”。`ingameresourceload.ndfbin` 是空文件（123 B，0 类 0 对象）。

## 8. 它纠正了什么（旧档 / 旧工具）

| 旧说法 | 本档复核 |
|---|---|
| `TEnumAlertMessageType.md` L138/L179/L279：`TInterfaceInGameResources #115141` 的 `UIWargame2InGameAlertMessagesResource` 是 `TRANSTABLE 298 → MouseCursorAnimationDefault`，与 UI `UIWargame2InGameAlertMessagesResource` 只是“同名干扰”，不是引用 | **是 import 引用（IMPR[298]）→ `$/UI/Components/UIWargame2InGameAlertMessagesResource` → components.ndfbin #2183 TUIWargame2InGameAlertMessagesResource**。不是 OREF、不是普通 TRAN；是真实引用。与枚举的 17 位同序关系仍成立。 |
| `TUniteAuSolDescriptor.md` L450/L471/L543–571：`TextureMotherCountryForInterface` 的 TRAN raw+8 才对齐 | 不是 +8 特例：raw 80 = IMPR[80] = `$/UI/Components/CommonTexture_MotherCountryFlag_RDA`，与 MotherCountry=RDA（及 23 国）全部吻合。 |
| `TBase_Apparence_Constante.json`：材质包字段名 ↔ TRAN 名系统性错位 | 同为 `0xAA` import 误读；按 IMPR 解析（Forest raw 42→`.../MultiRenderTypeMaterialPack_Forest`）即对齐。 |
| `schema_reference.json` type=`TransTableReference`、samples `TRAN ...`；`core/ndf_explore.py` 的 `TRAN[%d]`；`table_store/unit_model` 的 `$tran` | 对 `0xAAAAAAAA` 的统一误命名/误解析；应接 `IMPR` ReferenceTree（`ReferenceTree.h` / `DocumentReader.h` / `NativeValueLayout.h`）。影响面是全库 13,043 条 import 引用，不只本类；本档只改本类档案。 |
| 把本类当作“TWorldInterface 的子对象/局内 UI 资源总表” | 与 TWorldInterface 无引用边；本类只有 3 个 import 字段，17 字段聚合是 UI 层 `#2204`。 |
| schema 的 `UIWargame2InGameAlertMessagesResource` 值是 `TRAN298` | 值应是 **import slot 298**，不是 TRAN 298；它指向 UI #2183 而不是枚举 #125790。 |

## 9. 实验规格（全部 `not_run`）

| id | 改法 | 预期观察 |
|---|---|---|
| `IIGR-T1-manager-import-to-logic` | 副本 everything：偏移 17,390,049 的 slot 296→299（`$/UI/LogicManagers/InGameLogicManagerHandler`），进一局遭遇战/局内 | 管理处理器变逻辑管理器 → 局内 UI 初始化失败/日志报错/崩溃；若无变化则说明本字段未被消费。 |
| `IIGR-T2-hud-import-to-alert` | 副本：偏移 17,390,065 的 slot 297→298（HUD→警报资源 #2183，仅 2 字段） | HUD 图标/热键/回调缺失或崩溃（33 字段资源→2 字段资源）。 |
| `IIGR-T3-alert-import-to-hud` | 副本：偏移 17,390,081 的 slot 298→297（警报→HUD #2226） | 触发控制区丢失/单位被毁等警报时警报消失/报错/崩溃。 |
| `IIGR-T4-rename-export` | 副本：EXPR 路径最后一段改成等长另一名（如 `InterfaceInGameResourceX`）或让 #115141 不再被导出 | 若引擎按 EXPR 名加载：局内 UI 接线失败；若照常：说明按类单例直接取（EXE 有路径字面量，但未查到 code xref）。 |
| `IIGR-T5-alert-message-order` | 只改 components #2183.MessageList[4] 与 [5]（#2188/#2189）的 OREF 顺序，触发“目标区确保/丢失”警报 | 两条警报文案/颜色对调 → 证明 UI MessageList 按下标对应 TEnum Values。 |
| `IIGR-T6-manager-resource-import` | 只改 managers #0 的 `InGameResource` import 0→2（`$/UI/Components/OutGameResourceWargame2`） | 局内 UI 拿到 OutGame 资源/加载失败；验证 #0→#2204 一跳与真正的 17 字段聚合。 |

> 本轮全部未执行（不启动游戏、不改 NDF）。实验前备份 `.ndfbin`；改 import 用 4 字节 u32 patch，别走 `$tran` 文本。

## 10. 不确定 / 未解

- 运行期何时/怎样读三个字段；失败是崩溃、日志还是静默；EXE 为何未显示直接字段读取指令。未测。
- EXE 有 `$/GFX/Everything/InterfaceInGameResources` 字面量，但未找到直接 code xref；很可能是通用 EXPR 路径查找，未证。
- UI 层文件的加载顺序/责任人（`cluster.ndfbin` 的 `UI/Components`、`UI/Managers`、`UI/LogicManagers` 事务；`ingameresourceload.ndfbin` 是 123 B 空文件）。本类三 import 是纯键还是同时触发加载，未知。
- 三个字段的 C++ 声明类型及跨类型指派的失败行为；#2204 的 17 字段/子对象运行期含义（不在本档范围）；`TUIWargame2InGameResources` 是否还有其它名字/入口。
- 历史包（`data/orig/_ndfL_*.orig`）中本类/IMPR 是否一致未查。
- 为什么放 GFX/everything 层而不是 ui 层：可能是旧的兼容入口，未证。

## 11. 复现要点

```python
import sys, os, struct
sys.path.insert(0, 'core')
import ndf
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TInterfaceInGameResources')          # 315
o = [x for x in n.objects if x.class_id == cid][0]          # #115141
print(o.id, o.top, o.offset)                                # 115141 True 17390033
print([(pid, n.properties[pid].name, hex(v.type), v.value)
       for pid, v in o.props])                              # 1746.. v.type=0xaaaaaaaa, v.value=296/297/298
print(n.data[o.offset:o.offset + 56].hex(' '))

off, size = n.section('IMPR'); blob = n.data[off:off + size]; imp = {}
def walk(off, path, vis):
    if off in vis: return
    vis.add(off)
    tok, slot, count = struct.unpack_from('<III', blob, off)
    if tok != 0xFFFFFFFF: path = path + [n.trans[tok]]
    if slot != 0xFFFFFFFF: imp[slot] = '/'.join(path)
    for k in range(count):
        walk(off + 12 + struct.unpack_from('<I', blob, off + 12 + 4 * k)[0], path, vis)
walk(0, [], set())
print(imp[296], imp[297], imp[298])
# $/UI/Managers/InGameManagerHandler
# $/UI/Components/Wargame2InGameHUDResource
# $/UI/Components/UIWargame2InGameAlertMessagesResource
```

EXPR 用同样的 walker 调 `n.section('EXPR')`，得到 `exp[115141] == '$/GFX/Everything/InterfaceInGameResources'`。UI 层：`g = game_data.GameData(); rel, f = g.files['pc\\ndf\\patchable\\ui\\components.ndfbin']; ui = ndf.Ndf(g.read(rel, f), 'components')`；`ui.classes[2226] == 'TUIWargame2InGameHUDResource'`（33 props），`ui.classes[2183] == 'TUIWargame2InGameAlertMessagesResource'`（2 props）。

## 12. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）。
- `data/reports/schema_reference.json` L26230–26281（TInterfaceInGameResources：objects 1，3 props；其 `TransTableReference` 标注是旧工具误读）。
- `docs/UNIT_SCHEMA.md` L603；`docs/modules/00-overview.md`、`docs/modules/03-visual.md`（查过，无本类专条）。
- [TEnumAlertMessageType.md](TEnumAlertMessageType.md) L138/L179/L279 与其 [JSON](../../../data/modules/deep/TEnumAlertMessageType.json)（17 条 UI 警报记录；本档更正其“同名干扰”）。
- [TUniteAuSolDescriptor.md](TUniteAuSolDescriptor.md) L450/L471/L543–571 与其 JSON（“raw+8”旧观察 → 本档用 IMPR[80] 解释）。
- [TBase_Apparence_Constante.json](../../../data/modules/deep/TBase_Apparence_Constante.json)（材质包“错位”同为 0xAA 误读）。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/NDF_FORMAT.md` §2（CNDF/OBJE/EXPR 段）。
- [ReferenceTree.h](../../../archive/research/WRG-Patcher-src/src/ndf/composition/wire/ReferenceTree.h) L88–117；[DocumentReader.h](../../../archive/research/WRG-Patcher-src/src/ndf/composition/wire/DocumentReader.h) L35–36/L52；[NativeValueLayout.h](../../../archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h) L94–99（`0x09+0xAAAAAAAA = ReferenceKind::IMPORT`）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L5910、L7105–7108；`data/orig/WarGame3.exe.orig` 只读反汇编。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/interface.md`（仅通用 UI 控件说明，无本类）；`archive/research/rd_mod-src/development/docs`（grep `InterfaceInGameResources`/`UIWargame2InGame`/`InGameResource` 0 命中）。
- web_search：`"TInterfaceInGameResources" Wargame Red Dragon`、`"UIWargame2InGameHUDResource"`、`"Wargame2InGameHUDResource" "InterfaceInGameResources"`、`Wargame Red Dragon NDF TransTableReference IMPR import table` —— 无相关结果。
