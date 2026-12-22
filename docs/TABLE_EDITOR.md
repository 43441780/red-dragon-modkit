# 红龙 · 模块表编辑器（网页端）

> 2026-12-18 · 与"树形/模块图"编辑器并列的另一种视角：**一个独立模块类 = 一张表**。
> 先把表建出来（浏览、搜索、看全部属性、改值）；表之间的调用（引用跳转）是下一步。

## 启动

```powershell
python core\table_server.py          # http://127.0.0.1:8766/
python core\table_server.py --port 9000
```

只监听 127.0.0.1；只用 Python 标准库 + 一个单文件前端（`docs/table_editor/index.html`，无构建）。

## 数据模型：表 / 行 / 列

- **表** = 一个 NDF 类（`class`）的全部对象。数据来自原版 `everything.ndfbin` 全库：
  **375 个类 / 126,019 个对象**，不是只导入一个单位的那份项目。
- **行** = 一个对象（id = 对象 id；名字 = debug 名）。
- **列** = 该类声明的属性，来自 `data/reports/schema_reference.json`（类型 + 中文含义）。
- **单元格** = 属性的值，显示为文本；点一行打开右侧抽屉，看**全部**属性并可修改。

### 有哪些表

- **62 张命名模块表**（左栏，按手册的分类，带中文名 + 行数）：
  单位表 `TUniteAuSolDescriptor` (2204)、类型表、武器管理器表 (2008)、炮塔表 (1874)、
  武器挂载表 (4986)、弹药表 (2092)、动力表·陆上载具/直升机/固定翼、燃料表、观瞄配置表、
  侦测规则表、隐蔽表、伤害模块表、伤害公共参数表、护甲组表、护甲表、掉血效果表、压制效果表、
  致命伤模块表、经验表、班组表、外观模块表、外观模板表、外观描述表、外观载体表、网格资源表、
  图像资源表、可运输表、运输表、模块选择器表、选择器过滤器表、标志位表、编队链接表、光环表、
  易燃表、目标协调表、位置表、幽灵表、残骸表、AI 战略表、状态机表、选中表、调试表、
  导弹挂载表、战斗群组表、干扰弹表、机场附着表、直升机外观表、指挥管理表、炮塔骨架表、
  补给模块表、可占领表、单位表·其他、命中规则表、可见性规则表、复合语句表、序列动作表、
  动作调用表、挂点开火动作表。
- **313 张其他类表**（左栏"其他类表"折叠区）：全库每个有对象的类都自动建表——
  没手写的表用"使用率最高的 6 个属性"作列。**375 类全覆盖**。
- **类名全部有中文**（2026-12-18 补）：属性级汉化来自 `schema_reference.json`（1,996 条）；
  类名这一级由 `core/class_gloss.py` 生成——以 `meaning_auto` 的词表为底，加类名专用词与
  手工校正。313 个其他类里 **63 个手工校名 + 250 个逐词直译**，自动直译的标题下方
  `desc` 标"类名直译（自动，未验证）"，悬停提示也写明"直译"。

### 一些表各有什么列

| 表 | 类 | 列（节选） |
|---|---|---|
| 单位表 | `TUniteAuSolDescriptor` | ClassNameForDebug, MotherCountry, Factory, ProductionYear, ProductionPrice, MaxPacks, MaxDeployableAmount, UnitTypeTokens, UnitMovingType, NameInMenuToken |
| 类型表 | `TTypeUnitModuleDescriptor` | MotherCountry, NameInMenuToken, TypeUnitValue, TypeUnitHintToken, GenerateName, Filters, UnitInfoJaugeType |
| 武器管理器表 | `TWeaponManagerModuleDescriptor` | _ShortDatabaseName, TurretDescriptorList, Salves, SalvoIsMainSalvo |
| 炮塔表 | `TTurretTwoAxisDescriptor` | Tag, TagIndex, VitesseRotation, AngleRotationMax/MinPitch/MaxPitch, MountedWeaponDescriptorList, UnitIdleManagerDescriptor, NbFX |
| 武器挂载表 | `TMountedWeaponDescriptor` | Ammunition, EffectTag, TirEnMouvement, SalvoStockIndex, SalvoStockIndex_ForInterface, TirContinu, AnimateOnlyOneSoldier |
| 弹药表 | `TAmmunition` | TypeName, Arme, PhysicalDamages, PorteeMaximale, TempsEntreDeuxTirs, TempsEntreDeuxSalves, NbTirParSalves, NbrProjectilesSimultanes, TempsDeVisee, AngleDispersion, SuppressDamages, SupplyCost, RayonPinned, HitRollRule |
| 动力表 · 陆上载具 | `TMouvementHandlerLandVehicleDescriptor` | Maxspeed, SpeedBonusOnRoad, TempsDemiTour, MaxAcceleration, MaxDeceleration, UnitMovingType, CriticalEffectModule |
| 燃料表 | `TFuelModuleDescriptor` | FuelCapacity, FuelMoveDuration |
| 观瞄配置表 | `TScannerConfigurationDescriptor` | PorteeVision, DetectionTBA, OpticalStrength, OpticalStrengthAltitude, SpecializedOpticalStrengths, SpecializedDetections, UnitType |
| 伤害模块表 | `TModernWarfareDamageModuleDescriptor` | MaxDamages, MaxHPForHUD, Experience, AutoOrientation, CommonDamageDescriptor |
| 护甲组表 | `TBlindageProperties` | ArmorDescriptorFront/Sides/Rear/Top |
| 护甲表 | `TArmorDescriptor` | Name, BaseBlindage |
| 外观模块表 | `TApparenceModelModuleDescriptor` | ControllerName, Depiction, PickableObject, GameplayBBoxBoneName, DefaultMultiRenderTypeMaterialPack |

（`TArmorDescriptor` 的 `Name` 显示成 `hash:…`、引用显示成 `→ 类 #id`，都是当前显示格式。）

## 界面能做什么

- 左栏：62 张命名表 + 其他类表（可按表名/类名筛选）。
- 中间：表头是"属性名 + 中文含义"；表格可横向滚动；每页 50 行，上一页/下一页。
- 搜索框：在**本表全部行**里找（debug 名或任一单元格文字）。
- 点一行 → 右侧抽屉：该对象**全部声明属性**（名称、类型、中文含义、是否已设置、是否已改）。
- 修改：输入框里用值语法（见下）→ 保存 → 类型校验（对多类型声明按"任一命中"）→ 写进
  `data/editor/table_edits.json`。单格"还原"、整行"还原本行全部修改"。
- 状态栏：当前表行数 / 本页 / 已修改格数。

### 译文校准（动态加载，2026-12-18 晚）

页面上**所有中文译文都可直接改**，保存后立即生效，不用重启服务、不改生成的 schema 文件：

- **列头译文**：点击表头属性下面的中文（`✎`）→ 弹出"译文校准"窗口。窗口里显示**原译**
  （来自全量表）与它的来源（如 `auto-partial` / `auto-full` / `curated`），你填新的译文 → 保存。
- **行详情里的译文**：右侧抽屉每个属性下面那行中文同样可点，开同一个窗口（能同时看到该行当前值）。
- **表名**：标题旁的 `✎ 表名` 可改（313 张其他类表的手工校名/直译名也可在页面里直接校准）。
- 已校准的列头/详情文字变绿色，并带"已校准"标记；窗口里点 **还原为原译** 即回到默认译文。
- 保存位置：`data/editor/meaning_overrides.json`
  ```json
  {"schema":"wgr-meaning-overrides-v1",
   "props":{"TModernWarfareHitRollRule.MinimalCritProbability":"最小暴击概率"},
   "titles":{"TSomeClass":"某个手工表名"}}
  ```
  （`props` 的键是 `类名.属性名`；`titles` 的键是类名。）
- **热加载**：服务端每次请求都会比对文件的 mtime，手动改这个 JSON 也会立即生效（实测：
  运行中写入 `MinimalHitProbability` → 下一次请求列头就是新译文 → 改回即恢复）。
- 优先级：`meaning_overrides.props` > `schema_reference.json` 的默认含义；
  表名：`titles` 覆盖 > 62 张主表手写名 > `class_gloss`（手工/直译）。
- 空译文会被拒绝（400 "译文不能为空"）；未声明属性不能设译文。
- 目前只影响**网页显示**；没有写回 `schema_reference.json` / 生成文档（要导出可以以后做）。

### 嵌套表（List / MapList / Map 子表，2026-12-18）

List、MapList、Map 这类属性值不再只看 `map[25]` 或一长串 JSON——点开就是**嵌套表**：

- 入口两个：
  1. 表格里类型为 `List` / `MapList` / `Map` 的单元格后面有 `⊞` → 点开；
  2. 行详情抽屉里该属性标题旁 `⊞ 嵌套表 (N)`。
- 弹窗里的子表：
  - **List**：列 = `# | 值（可编辑） | 类型 | 操作`；
  - **MapList / Map**：列 = `键 | 值（可编辑） | 类型 | 操作`（键只读；单条 map 显示 `{键 → 值}`）；
  - 值是**嵌套的 List/Map** → 只读摘要 + `展开 ⊞` → 钻进去；顶部有**面包屑**可回退；
  - 值是 **对象引用** → 显示 `→ 类名 #id`，有 `转到 →`：关掉弹窗并打开那个对象的行详情
    （沿 `单位 → Modules → TModuleSelector → Default → 武器管理器 → 炮塔 → 挂载 → 弹药` 一路点过去）；
  - 其他值 → 输入框：用同一套值语法（`@id` / `hash:` / `str:` / `tran:` / `refs:` / `nums:` / `json:` / JSON 字面量）。
- 改完 `保存此属性`：把整棵 JSON 通过既有 `/api/row/<id>/set` 提交（属性级类型校验）→
  写进 `table_edits.json` 的该属性覆盖 → 表格行、详情、标题标记同步刷新；`还原此属性` 删掉覆盖。
  有未保存修改时关闭会弹确认。
- 实测：`#19914` 的 `ProductionPrice`（5 项数字）→ 子表把第 0 项改成 35 → 保存 →
  `[35, 15, 15, 15, 15]` → 还原回 `[15, …]`。
  `TTypeUnitModuleDescriptor.Filters` 是 MapList（4 个键，值是 hash 列表）→ 展开就是子 List；
  `TUniteAuSolDescriptor.Modules` 是 25 个单键 map（`TypeUnit → TModuleSelector #28609` 等）→
  展开该 map → `转到` 选择器，再从其 `Default` 一路转到具体模块。
- 入口取引用标签用 `GET /api/labels?ids=1,2,3`（返回 id → `{cls,label}`，前端缓存）。

限制（这一版）：不能增删 List 的长度（没有"加一行/删一行"）；map 的键只读；
服务端只在**整属性**层校验类型（元素级类型不逐项校验）；Blob 等不可 JSON 化的值显示为占位。

### 单元格值语法（与 `unit_editor.py` 一致，只是引用是对象 id 整数）

| 写法 | 含义 |
|---|---|
| `@41576` | 对象引用 `{"$ref": 41576}` |
| `hash:32280711575` | LocalisationHash |
| `str:RDA` | TableString |
| `tran:VFX_Bank` | TransTableReference |
| `refs:1,2,3` | 引用列表 |
| `nums:1,2,3` | 数字列表 |
| `json:{...}` | 原样 JSON（List / MapList / 宽字符串 / Unset / 向量…） |
| 直接写 `1977`、`true`、`"abc"` | JSON 标量（失败就当字符串） |

显示文本与可编辑文本是两套：显示（只读）里 `hash:…` 保留前缀便于识别类型；
编辑框里回填的是能还原同一个 JSON 的语法（例如数字显示 `1969`、编辑框是 `json:1969`）。

## 调用嵌套图（/nesting）

- 地址：**http://127.0.0.1:8766/nesting**（表编辑器标题旁的"调用嵌套图 →"也能进）。
- 它回答的是"一个单位是怎么由子对象拼起来的"：从根（默认 `Unit_T34_85M`）出发，沿对象的
  **所有 ObjectReference** 展开成一棵从左到右的树——单位 → 模块（武器管理器 / 伤害 / 外观 / 类型…）
  → 炮塔 → 挂载 → 弹药 → …；另一支 伤害模块 → 公共伤害参数 → 护甲组 → 前/侧/后/顶 四个护甲。
- 数据：`GET /api/nesting?root=<单位名或对象id>&selectors=0|1`（默认跳过 `TModuleSelector`）。
  - **跳过 TModuleSelector**（默认）：把选择器透传成它 Default / Selection 条件命中的模块描述符，
    直接作为一级子节点，标签压成 `Modules · WeaponManager` 这种；
  - 取消勾选可看原始选择器层（T-34：628 节点 vs 509）。同控制器多目标时并列显示并标 `（条件）`/`（默认）`。
  - T-34-85M：**509 节点 / 最大深度 14 / 506 条引用 / 0 环**（跳过选择器时）。
- 页面：
  - 卡片：顶部小字 = 引用来自哪个属性（`TurretDescriptorList[0]`、`MountedWeaponDescriptorList[1]`、
    `Ammunition`…）；中文类名 + 类名；debug 名 + #id；右上 `▸ N` 表示可展开的子节点数。
  - 颜色=类别：武器/炮塔/弹药 橙、伤害·装甲 蓝、外观模型动作 绿、机动·燃料 紫、类型·逻辑 金、其它 灰；
    带 `↺` 的是环（回到祖先，例如某模块又指回自己）。
  - 点击卡片折叠/展开（滚动位置会尽量保持点的那张卡不动）；工具栏：展开 1/2/3 层、全部展开、全部收起。
  - 根选择：输入框 + 2204 个单位的自动补全（`GET /api/nesting/units`）；也可用 `?root=Unit_X` 直接给。
  - 默认展开：根 + 自动展开的**武器链**（WeaponManager → 炮塔 → 挂载）和**伤害装甲链**
    （Damage → CommonDamage → Blindage → 4 个 TArmorDescriptor）；加载后自动把根滚到视野中间。
  - 单树上限 5000 节点（超过标 ⚠ 超限截断）；`根`节点若引用到重复对象会各自成节点（调用树，不是去重图）。
- 实测：无头 Edge 截图确认 T-34 图可见 `单位表 #19914 → 武器管理器表 → 炮塔表 → 武器挂载表 → 弹药表`
  与 `伤害模块表 → 伤害公共参数表 → 护甲组表 → 护甲表 ×4`；换 `Unit_M113A1_TOW` 也正常（364 节点）。

> 与"嵌套表"的区别：嵌套表是在**一个单元格的值内部**钻（List/MapList 的结构）；
> 调用嵌套图是**对象之间**的引用树（表与表的调用）。两者共用 `GET /api/labels` 的引用解析。

## 对象页面式单位拼装（/unit）★ 推荐入口

- 地址：**http://127.0.0.1:8766/unit**（表编辑器标题栏/嵌套图顶部有"单位拼装（逐层）"入口）。
- **一层一个对象，不铺全表**：
  - 打开就是 **单位页**（默认 `Unit_T34_85M`）：`TUniteAuSolDescriptor` 的 **直属属性**（35 个，每个可编辑+保存）、
    **模块表**（25 条 controller → 模块对象，点 chip 进模块；每行可"删除此项"）、**＋ 添加模块**（选模板 → 克隆 → 挂 controller；留空取模板 ControllerName）、克隆此单位、校验；
  - 点模块 → **模块页**：同样显示该对象的 **直属属性**（可编辑）、**子模块 / 引用**（该对象 `ObjectReference`/`List` 里的引用，显示 `TurretDescriptorList[0]` 这类属性路径，点 chip 继续钻进去）、`＋ 添加子模块 / 接引用`、`移除`；可再点它的子模块（例如 武器管理器 → 炮塔 → 挂载 → 弹药）；
  - 顶部 **面包屑**：`Unit_T34_85M › 武器管理器表 … › 炮塔表 …`，可点任意一级回退；URL 带 `?ref=` 深链（`/unit?ref=tweaponmanagermoduledescriptor_41579`）。
- **右侧"模块说明"**：读 `data/modules/deep/<Class>.json` 知识库 —— 做什么 / 怎么用怎么改 / 坑 / 字段说明 / 置信度 / 来源 / 未决问题；
  档案还没生成时显示表目录的标题+描述并标"深度分析待做"（`kb.source = stub`）。
- 操作（`POST /api/assemble/op`）沿用+新增：`set_prop`（改属性，值用 project JSON，如 `{"$str": "..."}` / 数字 / 数组）、
  `add_ref`、`remove_ref`（List 给 index；单引用删整个属性）、`remove_unit_module`（给 index，只删模块表项、模块对象仍留在 project）、
  `add_unit_module`、`clone_module`、`clone_unit`、`check`。
- `GET /api/assemble/info?ref=` 现在多返回：`children`（[{prop,label,target,cls,title,list_index?}]）、`links[].index`、`kb`（KB 说明）。
- 实测：`/unit` 截图 `docs/table_editor/unit_t34.png`（单位页）、`unit_weaponmanager.png`（武器管理器页：子模块 TurretDescriptorList[0]/[1]、直属属性 6 个、添加引用表单）。
  冒烟测试过 `remove_ref`（炮塔 #53659 的 MountedWeaponDescriptorList[0] 删除）与 `remove_unit_module`（index 24 删除），校验 0 errors；测后 project 已恢复。
- 边界：仍是 `data/editor/project.json` 草稿（不写回 NDF）；删除只支持"单位模块表项 / 直接 List 项 / 单引用属性"，嵌套 MapList 的引用暂不能删；`remove_unit_module` 不清理孤立模块对象。
- 旧的 `/assemble`（全树总览 + 表单）保留；要"一趟看完整棵树"时用它。

## 可视化拼装（/assemble）

- 地址：**http://127.0.0.1:8766/assemble**（表编辑器/调用嵌套图都有链接）。
- 数据不是只读 NDF，而是可编辑项目 **`data/editor/project.json`**（目前 = 全量导入的 `Unit_T34_85M`：1 单位 / 206 模块 / 25 条模块表项 / 校验 0 errors·2 warnings）。
- 左图 = 项目里该单位的**模块调用树**（同一套树布局/颜色/折叠；节点 id 是模块 id，根是 `unit:Unit_xxx`）；点节点 = 选中并展开/收起，右侧面板跟着变。
- 右侧面板（选中单位节点时）：
  - **克隆此单位**（输入新 id → 复制全部模块图）；
  - **＋ 给单位添加模块**：选一个"模板模块"（项目里任意模块）→ 克隆成新 id（留空自动）→ 以 controller（留空取模板自己的 `ControllerName`）追加为一条模块表项。例：选一个 `TApparenceModelModuleDescriptor` → 自动用 `MainApparenceController`；
  - **改属性**：选属性 + 值（语法同 `unit_editor.py`：`2020`、`str:RDA`、`@模块id`、`nums:1,2`、`json:…`）。
- 右侧面板（选中模块节点时）：
  - **克隆此模块**（新 id）→ 得到独立副本（不自动接到哪）；
  - **＋ 接引用（在这个模块里调用）**：下拉列出该模块声明的可放引用的属性（`ObjectReference` / `List` / `MapList`，带 type/当前项数）→ 填目标模块 id（全局 datalist 可搜）→ 追加到 List 或替换/设为单引用 → 接入。例：选 `TMountedWeaponDescriptor #70663` → 属性 `Ammunition` → 目标 `g_ammo` → 设 → 该挂载的弹药就换成新克隆的弹药；
  - **改属性**。
- 每次操作：服务端 `POST /api/assemble/op` → 改 `Project` 对象 → 原子保存 `project.json` → 自动跑 `unit_model.validate` → 返回 `message + check{errors,warnings}`（页面上直接显示 errors/warnings 计数，有 error 变红）。
- 实测（2026-12-21）：`clone_module tammunition_87905 → g_ammo`；`add_ref tmountedweapondescriptor_70663.Ammunition = g_ammo`；`add_unit_module template=TApparenceModelModuleDescriptor_28611 → g_app`（controller 自动 `MainApparenceController`，因该控制器已有 → 1 条"重复"警告 + 2 条原 Unset 警告 = 3）；`clone_unit → Unit_MyTest`（26 条）；`set_prop Unit_MyTest.ProductionYear = 1971`；校验 0 errors。测后 project 已恢复原样。
- API：
  ```
  GET  /api/assemble/state                  units / module_list(206) / controllers(25) / path
  GET  /api/assemble/graph?unit=<uid>       项目模块树 {root, counts}
  GET  /api/assemble/info?ref=<ref>         ref = "unit:<uid>" 或模块 id；返回 props / refprops / links
  POST /api/assemble/op                     {op: clone_unit|clone_module|add_ref|add_unit_module|set_prop|check, ...}
  ```
- 嵌套图/截图：`docs/table_editor/assemble_t34.png`。

**现状边界**：改的是编辑草稿 `project.json`，**还没有导出回 NDF**（真要进游戏仍需导出器或社区工具）；
暂不支持删除/解除引用、改 `selection` 条件、拖拽连线（用右侧表单操作）；新加同 controller 的模块只会给出"重复控制器"警告，不阻止。

## 编辑存在哪 / 不改什么

- **只读原版**：`data/ndf/everything.ndfbin` 不动、游戏目录不动。
- 改动是**叠加层**：`data/editor/table_edits.json`
  ```json
  {"schema":"wgr-table-edits-v1","ndf":"wargame-rd-131544",
   "cells":{"TUniteAuSolDescriptor":{"19914":{"ProductionYear":1977}}}}
  ```
  键是 `类 → 对象 id（字符串）→ 属性 → JSON 值`。
- 保存时校验：属性必须在该类声明里（否则拒绝）；值必须符合声明类型（`ObjectReference` /
  `List` / `UInt32` / `LocalisationHash`…，多类型任一命中）。
- `data/editor/project.json`（模块图编辑器）和这个叠加层是两套独立数据，互不影响。
- 还没有写回 NDF 的导出器——所以这仍是"**表 + 编辑草稿**"，不是能进游戏的 Mod。

## 服务端 API（给脚本/后续扩展用）

```text
GET  /                                        页面
GET  /api/tables                              目录（62 张命名表 + 313 其他类 + stats）
GET  /api/table/<Class>?q=&offset=&limit=     一页行（cells 是显示文本）
GET  /api/row/<objectId>                      一个对象全部属性（json / 显示 / 编辑文本 / 是否已改）
POST /api/row/<objectId>/set                  {"prop":"...","text":"..."} 改一格（校验+落盘）
POST /api/row/<objectId>/reset                {"prop":"..."} 还原一格
POST /api/row/<objectId>/reset_all            还原本行
GET  /api/labels?ids=1,2,3                    取一批对象的 {cls, label}
GET  /nesting                                 调用嵌套图页面（/nesting.html）
GET  /api/nesting/units                       2,204 个地面单位（根选择器用）
GET  /api/nesting?root=<名|id>&selectors=0|1  调用嵌套树 {root, stats:{nodes,max_depth,cycles,refs}}
POST /api/meaning/set                         {"cls","prop","text"} 保存一条译文校准
POST /api/meaning/reset                       {"cls","prop"} 还原译文
POST /api/title/set                           {"cls","text"} 保存表名
POST /api/title/reset                         {"cls"} 还原表名
GET  /api/status                              {objects, edited_cells, meaning_overrides, title_overrides, edits_path, overrides_path}
```

## 文件

| 文件 | 作用 |
|---|---|
| `core/table_store.py` | 模型：加载 everything.ndfbin；表目录（TABLES）；表分页/搜索；行详情；值↔JSON↔文本；编辑叠加层与校验 |
| `core/class_gloss.py` | 类名中文：类名专用词 + 校正 + 手工名；`gloss(cls)` 返回（中文名，未知词，是否手工） |
| `core/table_server.py` | 标准库 HTTP 服务（默认 8766） |
| `docs/table_editor/index.html` | 单文件前端（原生 JS/CSS） |
| `docs/table_editor/nesting.html` | 调用嵌套图页面（树状图卡 + SVG 连线，单文件） |
| `core/nest_graph.py` | 从对象出发沿 ObjectReference 建调用树（跳过/显示 TModuleSelector、环切断、颜色归类、标签压缩、单位列表） |

## 现状与下一步

已完成（2026-12-18）：

- [x] 全库 375 类建表；62 张命名模块表 + 其他类自动表
- [x] 表内搜索、分页、行详情、类型校验的单元格编辑与还原（叠加层落盘）
- [x] 单元测试式的接口验证：T-34（#19914）`ProductionYear 1969→1977→1969`；错误类型/未声明属性被拒
- [x] 全类名汉化（313 个其他类：63 手工 + 250 逐词直译）与译文/表名页内可改、热加载
- [x] 嵌套表：List/MapList 展开为可编辑子表、递归钻取、引用可"转到"目标对象；整属性保存/还原
      （实测 `ProductionPrice` 5 项修改→保存→还原；`Modules` → `TypeUnit → TModuleSelector #28609` 等）

**下一步：表之间的调用**（用户说的"然后再说"）：

1. 把 `→ TTypeUnitModuleDescriptor #41576` 这类引用列做成**可点击**，跳到被引用表的那一行；
2. 单位表的 `Modules` 是 MapList（键 → TModuleSelector/模块对象引用），要拆成"单位→模块"的调用表/外键视图；
3. 反向引用（谁引用了我）：如弹药 → 哪些挂载 → 哪些单位；
4. "加一行/删一行/新建对象（要 DescriptorId）"以及最终导出回 NDF；
5. 枚举列（Factory / UnitMovingType / Arme…）给中文下拉选择。

其它限制：

- 已修改只在**行**级别有 ✎ 标记，列里没有逐格标黄（详情抽屉里有"已改"标签）；
- `DescriptorId` / 大 blob 等特殊类型仍按 JSON 显示，不建议手改；
- 卡片/图标等资源路径能看到文件名，不能在这里换图。
