# /unit 对象式编辑器 v2 — 改动记录（2026-12-22）

本轮根据用户 12:16 的反馈修改，草稿文件仍是 `data/editor/project.json`，不写回游戏 NDF。
服务：<http://127.0.0.1:8766/unit>（`core/table_server.py --port 8766`）。

> **v3 更新（2026-12-22 13:xx，用户新反馈）**：语言库已从 US 切到中文 `tc`；全词库哈希下拉与“新建词条”按钮已移除，单位名只读，其余哈希字段只用原版观察值选项；`UnitTypeTokens` 改为多选标签。武器穿甲改按 `Arme` 公式，并显示共用备弹池。**以下 §1–§7 中关于 US、`localisation_us.json`、“全词库下拉/新建词条”、“穿甲=Puissance”的旧描述均已被 §8 取代。**

## 1. 用户反馈逐条处理

| 反馈 | 处理 |
|---|---|
| “Ghost Manager Control 后面是 Onset？Hardware Control 也是？” | 屏幕上原来是 `(Unset)`，不是 Onset。`T-34 #19914` 的 `GhostManagerController` / `CadavreController` 两个槽位，原版 `TModuleSelector #20877/#20878` **只有 Selection、没有 Default**，所以是“未设置默认模块”的可选条件槽，不是错误。UI 现在显示“未设置（原版无默认模块）……”并解释。NDF/EXE 中无 `HardwareControl` 这个词，用户看到的另一个应是 `CadavreController`（残骸）。 |
| 致命伤模块表里加了一个随机模块删不掉 | ① 数据：`TCriticalEffectModuleDescriptor #34437.EffectsFromTerrain[3]` 原有错类引用 `tcosmeticcaterpillartrackoperatordesc_59042` 已删除（备份 `data/editor/backups/project-before-v2-20261222-1216.json`）；② 真正的 UI bug：`function removeChild(i)` 与浏览器内置 `document.removeChild` 同名，内联 `onclick="removeChild(i)"` 被解析成 `document.removeChild(i)` 抛异常，所以按钮无反应。已把函数/处理器改名 `removeChildRef`；并给 `remove_ref` 加了按 `module_id` 回退删除、改 index 后也能删。 |
| 添加模块要按依赖表筛选，不要所有模块 | 新增 `core/build_ui_dependencies.py`，从原始 `data/ndf/everything.ndfbin` 统计出 `data/editor/dependencies.json`；`add_unit_module` 仅允许该单位类 `Modules` 直接使用的 descriptor 类（`TUniteAuSolDescriptor` 35 个 controller）。`add_ref` 仅允许原版该 `(class, prop)` 实际引用过的目标类，否则 400 并列出允许类型。UI 的“添加模块”只显示合法模板（当前 27 个，按 controller 分组）；“依类型接入子模块”的目标下拉按所选属性过滤。例：`EffectsFromTerrain` 只允许 `TCriticalEffect_IncreaseFuelConsumption` / `ReduceSpeed`；`TBlindageProperties.ArmorDescriptor*` 只允许 `TArmorDescriptor`；`TModernWarfareCommonDamageDescriptor.BlindageProperties` 只允许 `TBlindageProperties`。`TArmorDescriptor`/`TBlindageProperties`/`TCosmetic*` 等子表不会出现在“添加单位模块”列表里。 |
| 内部名/非本地化名/引擎内部文件前的 `{"$str": ...}`、花括号、STR 标识 | 文本字段改为纯单行输入：`TableString`/`TableStringFile` 显示 `Descriptor_Unit_T34_85M`、`Unit_T34_85M` 等内容本身（不再显示 JSON 包装或引号）；`WideString` 同理；`TransTableReference` 显示 token 明文；`FileName`（表内字符串）同样纯文本。 |
| 页签标签是数字（3 后勤、6 步兵…） | `Factory` 改为下拉：3 后勤 / 6 步兵 / 7 空军 / 8 车辆 / 9 坦克 / 10 侦察 / 11 直升机 / 12 海军 / 13 支援。`UnitMovingType` 改为下拉：1 步兵 / 2 轮式重 / 3 轮式轻 / 5 履带 / 6 空中 / 7 两栖轮 / 8 两栖履带 / 9 海军。`MotherCountry` 改为 23 国缩写 + 中文名下拉（东德（RDA）等）。 |
| 军械库显示名是 LocalisationHash，要关联文件、预览、新建 | 新增 `data/editor/localisation_us.json`：从游戏 US 语言 325 个 `.dic` 提取 **11,992** 个 `LocalisationHash → 文本`（`T-34 NameInMenuToken 32280711575 → KPz T-34/85M`）。`LocalisationHash` 字段（NameInMenuToken/Name/Caliber/TypeArme 等）改为词库下拉 + 右侧预览；“＋新建词条”用 `sha256(name)` 前 8 字节 LE & `(1<<60)-1` 生成新 hash，写入编辑器预览词库 `data/editor/localisation_extra.json`。**只影响编辑器预览，不写游戏 `.dic`；要进游戏生效仍须按深档的 `.dic` 流程改包。** |
| DeathExplosionAmmo 是固定模块引用，要模块点选 | 所有单值 `ObjectReference` 属性按允许类显示下拉选择器；`DeathExplosionAmmo` 只列 `TAmmunition`（项目内有 4 个）。保存调用 `add_ref`，类不符会被后端拒绝；选回“未设置”会清除该属性。`UpgradeRequire` 则是单位表选择器（2,204 个 `TUniteAuSolDescriptor`），保存/清除走 `set_unit_ref` / `remove_ref`。 |
| HitRollSizeModifier 为什么是超长小数 | 原值是 float32；旧 UI 直接 `json.dumps` 了 Python double 展开（`0.05000000074505806`）。游戏意图值是 **0.05**。所有 Float32/Float64 单值输入现在按 7 位有效数字显示（0.05、1.2、0.005…）；原值放在悬停 title，便于核对。数组/Map 内的 float 暂保留原始 JSON。 |
| 升级链要下拉选单位 | `UpgradeRequire` 改为 2,204 个单位的可搜索下拉（显示单位名 · id · 国家 · 年份；数据 `data/editor/unit_catalog.json`，来自 `data/schema/units.json`）。写入项目 `external` 为 `$unit` 外部引用，不克隆对方；已在真实页面验证写入 `Unit_T34B` 与清除。 |
| 圆形/原型单位是 bool | `Bool` 属性改为下拉：未设置 / 是 / 否（`IsPrototype` 等所有 Bool 通用）。未设置项不写值。 |
| 模块列表 Modules 与上面模块表重复 | 单位页“直属属性”隐藏 `Modules`（仍保留在数据及模块调用区）；专业显示 34 项直属属性（原 35 项减 `Modules`）。 |
| 直属属性置顶、UI 紧凑、模块表移到底部并可视化 | 单位页结构：**单位概览 → 直属属性 → 模块调用**；模块页：**直属属性 → 子模块/引用**。文本/枚举/数字为单行紧凑行，列表/Map 为自适应高度文本域；模块表用 `modcard` 卡片网格（标题、controller、id、× 删除按钮）。 |
| 仿军械库单位属性表 + 修改后实时显示 | 新增“单位概览”区，由 `/api/assemble/info` 每次从当前 project 实时计算：名称、国家、页签、移动方式、年份、职能、部署点、星、包数、耐久；四向装甲；越野/公路速度、公路加成；燃料容量/持续时间；逐炮塔武器表（武器名、口径、类型、穿甲、伤害、射程、装填、齐射、备弹，并可点弹药进子页）。已用真实页面测试 `Factory 9→8→9` 时概览即变“坦克→车辆→坦克”。 |

## 2. 依赖表口径（重要）

`data/editor/dependencies.json` 不是手写规则，而是全量扫描 126,019 个 NDF 对象得到的观察表：

- `reference_targets[Class][Prop] = {TargetClass: 观察到该引用的对象数}`：覆盖 375 类 / 448 个 class-prop。`add_ref` 只允许目标模块的 `class` 出现在该表里。
- `unit_modules[UnitClass][Controller] = {classes, slots}`：
  - 取 `Modules` MapList 的键（slot）和值：若值是 `TModuleSelector`，读它的 `ControllerName`，并收集 `Default` 指向的类，以及 `Selection[]` → `TModuleSelectorFilter.Descriptor` 的类（用于 GhostManager/Cadavre 这类无 Default 的槽）。
  - `TUniteAuSolDescriptor`：**35 个 controller**；`TUniteDescriptor`：**50 个 controller**。
  - 当前项目有 25 个 controller 槽（其中 GhostManager/Cadavre 为无 Default 的原版槽）。**27 个合法模板**来自 `data/editor/project.json` 里已有且类被允许的模块（同 controller 多个模板会并列，选中即替换该 controller 的 default，保留 selection）。

### 修改后的后端接口

- `GET /api/assemble/info?ref=...`：每个 prop 增加 `allowed`（该属性在原版中的允许目标类）；单位 `info` 增加 `add_options`（合法添加模板）与 `summary`（实时概览数据）。
- `GET /api/assemble/state`：增加 `labels`（Factory/UnitMovingType/Country 中文）、`external`。
- `GET /api/assemble/localisation`：US 词典 + 预览扩展；`GET /api/assemble/catalog`：2,204 个单位。
- 新 ops：`set_unit_ref`（写入 `$unit` 外部引用，自动建 external）；`add_localisation`（新建本地预览词条）。
- 修改 ops：`add_ref` 现在做 `(class, prop)` 目标类校验，并支持单位级单值 ObjectReference；`remove_ref` 支持按 `module_id` 回退删除列表项、支持清除单位单值属性；`add_unit_module` 做 controller/class 白名单，不再接受所有模板，同 controller 时替换 default 而不是追加重复项；`set_prop` 未变。

## 3. 文件与复现

- 新增 `core/build_ui_dependencies.py`、`core/build_ui_dependencies.py` 生成的
  `data/editor/dependencies.json`、`data/editor/unit_catalog.json`、`data/editor/localisation_us.json`。
- 重写 `docs/table_editor/unit.html`（结构/CSS），嵌入 JS 拆到新文件 `docs/table_editor/unit.js`；`core/table_server.py` 增加 `/unit.js` 及新 API 路由。
- 修改 `core/assemble_model.py`（依赖、摘要、字段元数据、ops）。
- 备份：`data/editor/backups/project-before-v2-20261222-1216.json`（改动前用户草稿）。
- 数据变更只有一条：删掉 `tcriticaleffectmoduledescriptor_34437.EffectsFromTerrain[3]` 的错类引用；其余项目内容经校验与备份一致。

## 4. 已验证

- `node --check docs/table_editor/unit.js`、`python -m py_compile core/assemble_model.py core/table_server.py` 通过。
- 无头 Edge（CDP）实测真实页面渲染：`单位概览 → 直属属性34 → 模块调用25`；模块卡 25、Unset 卡 2（GhostManager/Cadavre，中文解释）；`#umTemplate option` = 27；`NameInMenuToken` 预览 `KPz T-34/85M`；`HitRollSizeModifier` 输入框值 `0.05`；`DeathExplosionAmmo` 可选 4 个 TAmmunition；`UpgradeRequire` 2205 option（含未选择）。
- CDP 实测 `Factory` 下拉 `9→8→9`，概览标签“坦克→车辆→坦克”。
- CDP 实测在 `TCriticalEffectModuleDescriptor` 页通过依赖下拉添加 `TCriticalEffect_ReduceSpeed`，列表 19→20，点击新行"移除"按钮后回到 19（`removeChildRef` 修复）。
- CDP 实测 `DeathExplosionAmmo` 选 `tammunition_81197` 保存（API 值改变）→ 选回 `tammunition_20901` 恢复；`UpgradeRequire` 选 `Unit_T34B` 保存（`{"$unit":"ext_Unit_T34B"}`）→ 选“未选择单位”保存后属性被清除。测试后项目已恢复到原始值，多余 external 已清。
- 后端临时副本实测：错误类型 `add_ref` 被拒；`add_unit_module` 对 `TCosmeticCaterpillarTrackOperatorDesc` 被拒；合法 `TFlagsModuleDescriptor`/`TSelectionModuleDescriptor` 等可加；`add_localisation` 返回新 hash；`validate` 0 errors / 2 known warnings（GhostManager/Cadavre Unset）。
- 仍待用户/实测：新建词条写进真实 .dic 后的游戏内可见性；依赖表白名单以“原版出现过的类”为限，是否某些空槽可跨类使用仍需实机；`TUniteDescriptor`（公司/FOB）单位还没有导入 `/unit`，其 50 controller 规则已准备但未在 UI 实际使用；`Unit_catalog` 的 `name` 优先 AliasName（有 `#command` 等异常别名）。 

## 5. 追加：LocalisationHash u64 精度

`LocalisationHash` 是 u64，部分值大于 JS `Number` 的 2^53 安全整数。词库选择与保存全程走字符串（option value 为十进制字符串，保存发 `hash:<digits>`，不经 `Number()`）；`add_localisation` 返回的 `hash` 也是字符串。已用一个 19 位的生成 hash 实测 API 往返与预览正确（测试后已清理预览词条）。`$hash` 显示解析用正则读原始十进制文本，不先 `JSON.parse` 成 Number。

## 6. 12:35 自动轮：升级链可搜索 + 字段可清空

### 6.1 单位选择器（UpgradeRequire）

- `data/editor/unit_catalog.json` 每个单位新增 `display_name`：清掉名称里的引擎显示标记 `#command`、`#reco1`~`#reco3` 并压缩空白，保留 `name` 原值。例：`#command AB.205 CMDO` → `AB.205 CMDO`；`A.109EOA-1 #reco2` → `A.109EOA-1`。2,204 个单位中 72 个原名称含标记；`display_name` 中 `#` 残留 0。排序也改为按 `display_name`。
- 单位下拉上方加了搜索框 `#uSearch{i}`：按 `display_name / id / country / year / name_en` 做不区分大小写的包含过滤；保留“当前值”选项（即使当前值被过滤掉），清空搜索恢复全部 2,205 项（2,204 + 未选择）。
- CDP 实测：`T-34` → 6 项（含 `KPz T-34/85M`、`T-34`、`T-34/85 Obr. 1969` 等）；`AB.205` → 4 项（`AB.205`、`AB.205 CMDO`、`AB.205 MAMEE` 等）；清空 → 2205 项。初始选项里带 `#` 的标签数 = 0。

### 6.2 `remove_prop`：真正“未设置”

- 后端新 op `remove_prop`（`target` 可为 unit 或 module，`prop` 必须是 declared 属性）：把属性从 `props` 中删掉，返回旧值；属性本来不存在时幂等返回“本来未设置”。
- UI：Bool / Factory / UnitMovingType / MotherCountry 等下拉选到“（未设置）”时走 `remove_prop`；数值和 TransTableReference 输入清空后点保存也走它；LocalisationHash 选择“未设置”点保存也走它。`TableString` 则仍允许保存为空字符串。
- CDP 实测：
  - `Factory` 选“未设置”：`present=false, text=null, summary.factory=null, summary.factory_label=""`；再选 `9` 恢复：`factory=9, label=坦克`。
  - `IsPrototype` 选“是”→ `present=true, text="true"`；选“未设置”→ `present=false, text=null`。
  - `NameInMenuToken` 选“未设置”点保存 → `present=false`、`summary.name_localized=""`；重新选回 `32280711575` → 值恢复、预览 `KPz T-34/85M`。
  - 测试后已用测试前备份 `data/editor/backups/project-before-round1235-1236.json` 恢复，`project.json` 与备份字节一致（SHA-256 前 16 位 `c72ebe9fb7907e54`）。
- 注意：清除一个必填/原版有值的字段可能让 `validate()` 出现 warning 或改变概览；它只从草稿删除，不修改原版数据或游戏文件。

## 7. 12:55 自动轮：模块页引用属性去重

上轮只按用户点名的 `Modules` 隐藏了单位页重复项；本轮把同一规则推广到模块页：

- `renderPage()` 模块分支现在用 `/api/assemble/info` 的 `refprops`（**有允许目标类的 ObjectReference / List / MapList 引用属性**）把直属属性分成两组：**普通属性**留在“直属属性”，**引用型属性**只在下面的“子模块 / 引用”区块显示。标题会提示，例如 `直属属性4 · 4 个引用属性见下方“子模块 / 引用”`。
- 保留原始 `c.props` 索引传给 `renderProp(p, c.props.indexOf(p))`，所以普通属性保存仍指向正确字段；引用区的“依类型接入子模块”仍按 `refprops` 选属性、按允许类筛选目标、后端再次校验。
- 真实页面（无头 Edge CDP）实测：
  - `TCriticalEffectModuleDescriptor #34437`：直属属性 **8→4**（`_ShortDatabaseName`、`Bounds`、`ControllerName`、`TerrainCriticalEffectTimer`）；`EffectsOnFront/Rear/Sides/FromTerrain` 四个引用 List 不再以原始 JSON 重复；下方子引用仍 **19** 条、移除按钮 19、`refProp` 选项 4、`EffectsFromTerrain` 目标仍只列 7 个允许的 ReduceSpeed/IncreaseFuelConsumption 模板。
  - `TWeaponManagerModuleDescriptor #41579`：直属属性 **6→5**，`TurretDescriptorList` 只保留在子引用（2 个炮塔 `TurretDescriptorList[0..1]`）；`Salves` 等普通 List 仍显示在直属属性。
  - 单位页不变：直属属性 34（无 Modules）、模块卡 25、概览 `KPz T-34/85M`；此前 `Factory` 等控件与实时概览测试继续有效。
- `node --check docs/table_editor/unit.js` 通过；本轮未改 Python 数据/项目草稿（仅 `unit.js` + 本档）。

## 8. v3（13:xx 用户反馈）：中文词库 + 语义哈希选项 + 正确穿甲/共用备弹

### 8.1 中文词库（实际语言代码是 `tc`）

- 安装包的语言目录只有 `us/fr/ger/ita/jpn/kor/pol/ru/spa/tc/ukr/dev/deprecated`，**没有 `cn` 或 `chi` 语言目录**（`chi` 只是 deprecated 的 `unitnames_chi.dic` 等文件名）；可用的中文库是 **`pc/localisation/tc/…`（325 个 .dic、11,992 个键）**。本轮改用它，不再读 US。
- 新文件 `data/editor/localisation_tc.json`（由 `core/build_ui_dependencies.py` 生成，旧 `localisation_us.json` 已删除）。翻译示例：`935153265904 → 騎兵坦克`（T-34 职能）、`103816667406003 → 主砲`、`95697 → 中型機槍`、`32280711575 → KPz T-34/85M`。

### 8.2 哈希字段：不再显示全词库选项

- `data/editor/dependencies.json` 新增 `hash_options`：从原始 NDF 观察每个 `(class, prop)` 实际出现过的 `LocalisationHash` 值，用 tc 译文排序（34 类 / 65 个 class-prop / 2,572 个值，含按深档补入的未用 Naval token；`NameInMenuToken`、`CompanyName` 不生成选项）。`/api/assemble/localisation` 同时返回 `hash_options`。
- **单位名只读**：`NameInMenuToken`（以及 `CompanyName`）只显示中文库译文，没有下拉、没有“保存”、没有“新建词条”。单位页和 TypeUnit 模块页的 T-34 名称都显示 `KPz T-34/85M`。
- **其他 `LocalisationHash` 字段**只用 `hash_options` 里该字段的语义选项，不再出现全词库 11,992 个 hash 的下拉：
  - `TTypeUnitModuleDescriptor.Training` → **5 项**：`正規兵` / `民兵` / `無` / `菁英步兵` / `衝擊步兵`；
  - `.CIWS` → **6 项**：`不佳` / `優秀` / `極佳` / `無` / `適中` / `非凡`；
  - `.Sailing` → **3 项**：`河流` / `沿岸貿易船` / `深海`；
  - `.TypeUnitHintToken` → 58 个职能中文（`主戰坦克`、`騎兵坦克`、`驅逐戰車`…）；
  - `TAmmunition.Name` 907 个 / `TypeArme` 41 个 / `Caliber` 136 个——也仅列该字段原版观察到的值，不是全词库；选项仍带十进制 hash 便于核对。
  - 该字段没有观察值表时：只读显示当前 tc 译文（不再显示全量哈希选项）。
- 所有 LocalisationHash 保存仍是 `hash:<十进制>` / 字符串，不经过 `Number()`；`add_localisation` 与“新建词条”UI 已从页面移除（后端 op 保留未用，说明翻译修改暂停）。
- **`UnitTypeTokens`（特化可用性标签）**：`TUniteAuSolDescriptor.UnitTypeTokens` 改为 `<details>` 多选标签菜单（展示当前已选中文名；展开 **7 个**复选框）：`摩托化` / `支援` / `機械化` / `海軍`（Marine 陆战队，974 单位使用，`62506242455587`） / `海軍`（Naval 海军牌组，原版 **0** 单位使用，`62506243794138`） / `空降` / `裝甲`。因为原版 NDF 的 `UnitTypeTokens` 只存 6 个在用值，第 7 个 `Naval` 是按 `TUniteAuSolDescriptor` 深档（7 token 表）从 `TypeUnit.Filters[3]` 补进菜单的；tc 词库把 Marine 和 Naval 都译为“海軍”，所以 UI 用括注区分。T-34 原为 4 项（摩托化、支援、機械化、裝甲）；CDP 实测在原 6 项版本勾选 `海軍`（Marine `62506242455587`）→ API 的 UnitTypeTokens 变 5 项，摘要变“摩托化、支援、機械化、裝甲、海軍”。列表顺序保持原顺序，新勾追加。

### 8.3 武器穿甲修正（TAmmunition 深档已给出公式）

- 旧的“穿甲”列实际显示的是 `Puissance`（250/260/16）——**`Puissance` 是开火噪音/暴露，不是穿甲**。新规则：
  - `Arme` 5–34（KE 动能）：`AP = (Arme − 4) × PhysicalDamages`；
  - `Arme` 35–64（HEAT）：`AP = (Arme − 34) × PhysicalDamages`；
  - `Arme` 1 重机枪 / 3 高爆 / 4 仅压制 / 0 小口径：没有 AP 行 → 概览显示 **—**（但保留伤害、溅射等）。
- T-34 结果（CDP 真实页面）：
  - `#87905` **S-53 85mm HEAT**：Arme 44 → (44−34)×1.0 = **10 穿甲**（不是250）；深档说 rd_mod 参考卡也显示 T-34 AP 10。`TempsEntreDeuxTirs` 等保持。
  - `#87906` **S-53 88mm**：Arme 3 → HE，**无穿甲** → —；`PhysicalDamages=3.0` 是高爆伤害；原 260 是 noise。
  - `#81197` **DShK 12,7mm**：Arme 1 → 重机枪，**无穿甲** → —；`PhysicalDamages=0.75`。原 16 是 noise。
- 概览新增“弹种 / 机制”列：`Arme 44 · HEAT 破甲弹`、`Arme 3 · HE 高爆弹`、`Arme 1 · 重机枪`；穿甲格 title 显示对应公式；并加说明防止把 HE 伤害/机枪伤害当穿甲。`EfficaciteSelonPortee` 的距离衰减由该字段单独标记（T-34 AP 未写，未加）；本页显示的是基础 AP。
- 深档中原本已有完整说明（`docs/modules/deep/TAmmunition.md` §3.1、§3.4；`TWeaponManagerModuleDescriptor.md` §2.4），无需改动；本轮是在 UI 里把错的 `Puissance` 显示和口径改对。

### 8.4 S-53 AP/HE 共用备弹池（页面说明更清楚）

- 数据事实：T-34 `WeaponManager #41579` 的 `TurretDescriptorList[0]=#53659`（`tourelle1`）包含两个 `MountedWeaponDescriptor`：`#70663 → #87905`（85mm HEAT，Arme 44）与 `#70664 → #87906`（88mm HE，Arme 3）。两个挂载都没有写 `SalvoStockIndex` → 缺省 **0** → 共用 `Salves[0]=38`。`DShK` 挂载 `#70665` 写 `SalvoStockIndex=1` → `Salves[1]=10`，独立池。
- 概览“备弹池”列改为 `38池0` / `38池0` / `10池1`（同池两行都是同一份 38，不是各 38）；新增 `salvo_pools` 数据与提示：
  > 共用备弹池 #0 · 38 发：S-53 85mm HEAT（HEAT 破甲弹） / S-53 88mm（HE 高爆弹）共用 `Salves[0]`。同一炮塔的多个弹种在游戏里二选一开火（不能同时），任一种消耗都扣同一个备弹池——合计 38 发，不是每行各 38 发。
- 详细规则仍见深档：`TWeaponManagerModuleDescriptor.md`（Salves 合并池、缺省索引0、UI 显示实际弹药数）和 `TAmmunition.md` §2/§3；本页面只是把 T-34 的显示做得更直观。

### 8.5 v3 验证与恢复

- 无头 Edge CDP 实测：`LOC_META.lang="tc"`；单位页无任何 11,993 项哈希下拉（`any11993=false`）；`NameInMenuToken` 无 select/无按钮；`UnitTypeTokens` 多选菜单（补 Naval 后 7 复选框）、默认 4 勾选；DOM 确认“Marine 陆战队（有单位使用）”“Naval 海军牌组（原版 0 个单位使用）”两处注释均显示；武器行 `[85mm HEAT→10, 88mm→—, 12,7mm→—]`；共用池提示与 `38池0` 文案存在。
- TypeUnit #41576 页面：Training 选项 6（含未设置）/ CIWS 7 / Sailing 4 / TypeUnitHintToken 59；把 Training 设 `正規兵`→API `{"$hash":548420016181942230}`，清空→属性移除。
- 测试后已从 `data/editor/backups/project-before-v3-20261222-1320.json` 恢复，`project.json` 字节一致（SHA-256 前 16 位 `c72ebe9fb7907e54`）；Training/CIWS/Sailing 均回未设置、UnitTypeTokens 回 4 项。
- `node --check docs/table_editor/unit.js`、`python -m py_compile core/assemble_model.py core/build_ui_dependencies.py` 通过；`/unit` HTTP 200。

## 9. 13:15 自动轮：TypeUnit `Filters` 四轴中文解码

`TTypeUnitModuleDescriptor.Filters` 是 `MapList<Int32, List<LocalisationHash>>`，之前和其它 MapList 一样显示原始 JSON（一屏哈希）。这轮按深档 `TTypeUnitModuleDescriptor.md` §5 的四轴语义改成中文分组芯片：

| 轴 | 标题 | 含义 | T-34 #41576 的实际显示 |
|---:|---|---|---|
| 1 | 军械库单位类型 | 50 个 unit-type 标签（不等于 `TypeUnitHintToken`） | **騎兵坦克** |
| 2 | 年代分组 | ↔ `ProductionYear`（原版 2163/2163 相等） | **1980年前**（PY=1969） |
| 3 | 特化资格 | ↔ `UnitTypeTokens`（2086/2163 相等，77 个单位这里多 Naval） | 摩托化 / 支援 / 機械化 / 裝甲 |
| 4 | 移动 / 特征 | 可重复的多值列表（Movement/Trait/Prototype/Sailing 等） | 移動：履帶式 / 特色：[HEAT] 高爆反坦克 / 特色：[STAT] 固定 ×2 |

- 每个芯片显示中文译文 + 灰色十进制 hash；同值重复只显示一个芯片并加 `×2` 黄色计数（T-34 的第 4 轴 `8493836048655070` 出现 2 次 → 4 项变 3 芯片，页面 `fdup` 计数 1）。`Filters` 里的 u64 hash 解析前先用正则改成字符串，不经过 JS `Number`。
- 原 JSON 仍保留在折叠的“高级：查看 / 编辑原始 Filters JSON” textarea + “保存原始 JSON”按钮（`saveRaw`），需要直接改清单/重复次数时仍可用。
- 页面提示四轴会与 unit 字段重复：`Filters[2] ↔ ProductionYear`、`Filters[3] ↔ UnitTypeTokens`，修改时要两处同步；本页不会自动改 unit 侧，沿用深档的 TU-T2/TU-T3 待实测结论。`Filters[2]` 是派生副本，`Filters[4]` 是可重复 multiset，不能当 set 去重。
- 无头 Edge DOM 实测（`?ref=ttypeunitmoduledescriptor_41576`）：`faxis=4`、`fchip=9`、`fdup=1`；四轴标题、騎兵坦克、1980年前、摩托化/支援/機械化/裝甲、移動：履帶式、特色：[HEAT] 高爆反坦克、特色：[STAT] 固定、折叠原始 JSON textarea 全部存在。`node --check docs/table_editor/unit.js` 通过；本轮未改 Python/项目草稿，`project.json` 仍是 `c72ebe9fb7907e54`。

## 10. 13:35 自动轮：单位字段 ↔ TypeUnit 主件副本一致性提醒

深档 `TUniteAuSolDescriptor.md` 记录多组副本：单位名/国家在 unit 与 TypeUnit 主/瘦身件应一致；`ProductionYear ↔ Filters[2]`（2163/2163 相等）；`UnitTypeTokens ↔ Filters[3]`（2086/2163 相等，77 个单位 `Filters[3]` 只多 Naval）。我们的编辑器可以在 unit 侧改这些字段，却不会自动改 TypeUnit 的副本——为了让不一致可见，`_unit_summary` 现在附带 `consistency` 列表，概览下方显示绿色 ✓ / 橙色 ⚠ 胶囊（悬停看具体 hash 对比）：

| key | 检查 | T-34 默认结果 |
|---|---|---|
| `name` | `Unit.NameInMenuToken` ↔ TypeUnit 主件 `NameInMenuToken` | ✓ 单位名同步（32280711575 ↔ 32280711575） |
| `country` | `Unit.MotherCountry` ↔ TypeUnit 主件 `MotherCountry` | ✓ 国家同步（RDA ↔ RDA） |
| `year` | `ProductionYear` 对应年代桶是否在 TypeUnit 主件 `Filters[2]` | ✓ 年代同步（1969 → 1980年前，Filters[2]=该桶） |
| `tokens` | `UnitTypeTokens` 集合 ↔ TypeUnit 主件 `Filters[3]` 集合；`Filters[3]` 恰好多 Naval `62506243794138` 视为原版常见差异（仍显示“仅多 Naval”，不标警告） | ✓ 特化标签同步（4 项 = 4 项） |

- **只读提醒**：页面不会自动把改动同步到另一边；改动 UnitTypeTokens/ProductionYear/NameInMenuToken/MotherCountry 后若出现 ⚠，需要用户/后续写回流程把对应副本一起改（这是深档 TU-T2/TU-T3 的已知风险）。
- 无头 Edge CDP 实测：T-34 初始 4 个绿色胶囊 `✓ 单位名同步 / ✓ 国家同步 / ✓ 年代同步 / ✓ 特化标签同步`；打开 UnitTypeTokens 多选，勾选 `Naval`（62506243794138）后，UnitTypeTokens 变 5 项而 `Filters[3]` 仍 4 项 → 概览立刻出现橙色 `⚠ 特化标签不同步`（API `consistency.tokens.ok=false`，dom class `consitem warn`）。随后已从 `project-before-v3-20261222-1320.json` 恢复，`project.json` 字节仍为 `c72ebe9fb7907e54`。
- 临时副本（`%TEMP%`）另测把 `ProductionYear` 改 1990：`year.ok=false` → `ProductionYear=1990 → 「1986年後」；Filters[2]=['62505953911361']`，验证年代桶检查能报出不一致。
- 本轮改动：`core/assemble_model.py` 的 `_unit_consistency` + `/api/assemble/info` 的 `summary.consistency`；`unit.js` 在概览渲染胶囊；`unit.html` 相关 `.consrow/.consitem` 样式。`node --check` + `py_compile` 通过。

## 11. 发布轮（13:45 起，用户最终打包请求）

- **自动任务已停**：`schedule-bde8546e...`（推进）、`schedule-e8adc472...`（休止）、`schedule-0435c81f...`（恢复）三个红龙定时均已删除；其它项目定时未动。`goal` 未调用 `update_goal`。
- **入口改为只显示单位表**：`GET /`（含 `/index.html`、`/units`）现在返回 `docs/table_editor/units_index.html`，列出 `unit_catalog.json` 的 2204 个可玩单位（搜索/国家/页签/只看草稿，每页 100）；点行或“打开修改 →”跳 `/unit?ref=unit:<Id>`。`/nesting` 嵌套浏览图原样保留；旧全表编辑器移到隐藏的 `/tables`（`/tables.html`、`/editor`），首页与 `/unit` 顶栏不再显示它。`/assemble` 路由仍存在但不再由主入口链接。
- **任意单位按需导入**：`POST /api/assemble/op {"op":"import_unit","name":"Unit_T34B"}`；`unit.js` 的 boot 检测 `?ref=unit:<名>` 不在 `STATE.units` 时自动调用，再打开。`unit_model.import_unit` 新增可选 `reuse_by_oid`，对已导入的共享模块直接复用（T-34 + Unit_T34B 测试：只新增 26 个模块，共 232 个模块），因此不会把共享图重复克隆一份。新导入单位可正常导出。
- **游戏写回适配（首版）**：新增 `core/export_game.py`，`/unit` 对象标题下新增“导出游戏补丁”“导出并安装到游戏…”按钮，`POST /api/assemble/export_game` / `install_game`。支持已有单位/模块的属性设置/清除及重复值列表/新字符串/引用；Module结构改动或克隆对象等会明确拒绝。详见 `docs/table_editor/GAME_EXPORT.md`。
  - 实测（临时副本）：`Factory`、float、`UnitTypeTokens` 长度、`MaxDeployableAmount` 长度、新字符串、WideString、给原版缺省的 TypeUnit 加 `Training`、`EffectsFromTerrain` 追加引用 → 8 个属性 / 3 个对象全部重解析读回；126,019 对象不变；导出 NDF 1,578,055 B、NDF_Win.dat 7,395,486 B。
  - API 实测：`set_prop` Factory 9→8 → `export_game` 200（1 属性，`data/out/editor_patch/NDF_Win.dat` 7,395,437 B）→ `install_game` 指向临时假游戏目录成功且目标==产物、备份==原版 → 随后恢复草稿（sha c72ebe9fb7907e54）；再导出一致草稿 → 400“草稿与原版基线完全一致”。
  - 公开包未带 `data/orig` 时，`_resolve_base_dat` 回退到本机游戏 `NDF_Win.dat` 并验证 `everything.ndfbin` 与仓库基线逐字节一致，否则拒绝。`WARGAME_DIR` 可覆盖游戏安装目录。
- **负重轮问题**：新增 `docs/ROAD_WHEEL_TAGS.md`：NDF 没有逐轮标签；`TCosmeticWheelsOperatorDesc` 只有 `OperatorId='Wheels'`；骨名在 mesh 骨架里，由 EXE 硬编码名单识别（D/G 1..9 elev、1..17 wheel、Chenille 1..2）；固定/悬挂由父子关系与权重决定。STRG 中只有 6 条 roue/chenille 字符串，均不是骨名；T-34 没有 Wheels 算子（旧 T34 悬挂文里 §1 的 #58996 应弃）。
- 新首页浏览器实测（无头 Edge）：`/` 显示 2204、首屏 100 行（100 个 `openUnit` 行处理器 + 一个模板计数 101）；`/unit?ref=unit:Unit_T34B` 自动导入后 project 单位 `['Unit_T34_85M','Unit_T34B']`、232 模块、页面显示 `騎兵坦克` 与导出按钮；测试后从 `project-before-release-20261222.json` 恢复，sha c72ebe9fb7907e54。`node --check unit.js`、`py_compile` 通过；`/unit` `/nesting` `/tables` 均 200。

## 12. 15:06 许可收尾：公开仓库移除游戏原始 NDF / 本地化导出

用户裁定：公开仓库不能包含游戏源文件（统计数据不在此例；游戏截图与用户模型归用户）。因此：

- 从公开发布移除 `data/ndf/everything.ndfbin` 与 `data/editor/localisation_tc.json`；本地工作副本保留但不入库，`.gitignore` 增加 `data/ndf/`、`data/editor/localisation_tc.json`、`data/reports/vfs_index.json`。
- 新增 `core/bootstrap_local_data.py`：从用户自己的游戏（`--game` / `WARGAME_DIR` / 默认安装路径）提取 `pc\ndf\patchable\gfx\everything.ndfbin` 到 `data/ndf/`，并用 `schema_audit.load_dic_index(g,'tc')` 重新生成 `data/editor/localisation_tc.json`；可 `--ndf-dat` 指定干净 `NDF_Win.dat` 备份，`--force` 重提取。首次索引游戏 dat 可能需几十秒；产物均为本地忽略文件。
- 保留的内容：统计数据（`data/schema/units.*`、`data/reports/schema_reference.json` 等）、`data/modules/deep` 375 JSON、`docs/modules/deep` 375 MD、编辑器代码、旧模型工具归档和用户确认的截图/模型。深档必须保留，后续自动任务重点补齐逐类来源并审计许可。
- 许可表述同步更正：LICENSE 的 MIT 只覆盖原创代码；深档/派生数据/第三方内容按其来源权利处理，不重新许可为 MIT。详细说明见 `RELEASE_README.md`、`SOURCES_AND_THANKS.md`、`GAME_EXPORT.md`。
- 由于原始 NDF 曾经在 v4.0.0-alpha 的公开提交里，本轮在发布仓库重新写了 v4 提交（丢弃旧提交引用）并删除旧 tag/release，再发布新的 v4.0.1-alpha；旧对象由 GitHub 后续回收。工作区草稿与游戏文件未动。
- 本地回归：运行 `python core\bootstrap_local_data.py --ndf-dat data\orig\NDF_Win_131544.orig` / `--force` 可生成 1,578,004 B 的 CNDF 与 325 个 dic、11,992 条目；重新启动服务后 `/`、`/unit`、`/nesting`、`/tables` 正常（具体结果见下一轮审计日志）。
- 新建自动任务：**红龙 v4 许可与来源审计**，自北京时间 2026-12-22 18:00 起每 30 分钟一轮；审计所有内容/第三方许可/来源列表，不合规内容优先合规重构或替换；保留深档。任务设置见 `schedule_list`。

## 13. 2026-12-25：还原按钮 + 实际还原游戏

- `/unit` 单位页操作条（导出游戏补丁 / 导出并安装到游戏…之后）新增 **还原游戏原版…** 按钮；`core/table_server.py` 新增 `POST /api/assemble/restore_game`；`core/export_game.py` 新增 `restore_game(game_dir=None)` 与 CLI `python core\export_game.py restore [--game <path>]`（`GAME_EXPORT.md`、`RELEASE_README.md` 已同步）。
- 来源选择（避免误取“最新备份”）：优先 `data/orig/NDF_Win_131544.orig`（或 `_ndfL_131544.orig`）；没有时只在 `data/editor/game_backups/NDF_Win-*.bak` 中选 `everything.ndfbin` 与本地基线 `data/ndf/everything.ndfbin` 逐字节一致的备份。覆盖前生成 `NDF_Win-before-restore-YYYYMMDD-HHMMSS.bak`，覆盖后校验 SHA-256；已是原版时不重写。
- 测试：先在临时假游戏目录验证（原版 24,281,088 B / SHA `172e481d…`，before-restore 备份自动生成；二次调用返回 already_original 不重写）。然后通过新 API 实际还原游戏 `131544\NDF_Win.dat`：**7,395,448 → 24,281,088 B**，SHA 从 `0a8d239c…` 变为 `172e481d80b4e07c057b43b758191e389e5f79b34d0e566357f768a1e2be151b`（与 `data/orig/NDF_Win_131544.orig` 一致）；`core/restore_orig.py` 状态 `need restore: 0`。改动版保存于 `data/editor/game_backups/NDF_Win-before-restore-20261225-135459.bak`。
- 无头 Edge DOM 实测确认页面上有 `还原游戏原版…` 按钮；再调接口返回“已经是原版（SHA 172e481d80b4e07c），无需还原”。测试时假目录与临时 backup 已清理；真游戏未受假测试影响。
