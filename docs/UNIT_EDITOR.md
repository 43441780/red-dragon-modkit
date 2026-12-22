# 单位编辑器（模块图）

> 按游戏结构建模：**单位 = 自身属性 + 模块对象 + 引用**。
> 模块按类拆开（弹药、武器、炮塔、武器管理器、外观、伤害……），可以单独建、
> 被其它模块引用，再挂到单位上。数据格式见下，工具在 `core/unit_editor.py`。

## 0. 为什么这么建模

游戏 NDF 里就是这样（见 `docs/NDF_DATA_GRAMMAR.md`）：

```text
TUniteAuSolDescriptor
  Modules: TModuleSelector(ControllerName, Selection, Default)
             └── Default -> 某模块描述符（如 TWeaponManagerModuleDescriptor）
                              TurretDescriptorList -> TTurretTwoAxisDescriptor
                                 MountedWeaponDescriptorList -> TMountedWeaponDescriptor
                                    Ammunition -> TAmmunition
```

所以编辑器用同一套：**模块是独立对象、有类、可被引用**；单位只存属性 + 模块选择器列表。

## 1. 项目文件

默认 `data/editor/project.json`（可用 `--project` 指定）：

```json
{
  "meta": {"schema": "wargame-rd-131544"},
  "modules": {
    "my_ammo": {"class": "TAmmunition",
                "props": {"Arme": 25, "PhysicalDamages": 3.5,
                          "TypeArme": {"$hash": 3217780297119}}},
    "my_gun":  {"class": "TMountedWeaponDescriptor",
                "props": {"Ammunition": {"$ref": "my_ammo"}, "SalvoStockIndex": 0}}
  },
  "units": {
    "Unit_MyTank": {
      "class": "TUniteAuSolDescriptor",
      "props": {"ProductionYear": 2000},
      "modules": [{"controller": "WeaponManagerController",
                   "default": {"$ref": "my_wm"},
                   "selection": []}]
    }
  },
  "external": {"ext_Unit_Unimog_ANZ": {"class": "TUniteAuSolDescriptor",
                                       "name": "Unit_Unimog_ANZ"}}
}
```

值类型：

| JSON | 含义 |
|---|---|
| `25` / `3.5` / `true` | 标量 |
| `{"$str": "..."}` | TableString |
| `{"$hash": 123}` | LocalisationHash |
| `{"$tran": "VFX_Bank"}` | TransTableReference |
| `{"$ref": "module_id"}` | 引用本项目的模块 |
| `{"$unit": "ext_id"}` | 引用外部单位（不导入其整张图） |
| `[...]` | List |
| `{"$map": [[k, v], ...]}` | MapList |
| `{"$unset": true}` | Unset（无默认模块等） |

## 2. 命令

```powershell
# 从游戏数据导入一个单位（连同它的整张模块图）
python core\unit_editor.py import-unit Unit_T34_85M

# 查看
python core\unit_editor.py list --units
python core\unit_editor.py list --modules --class TAmmunition
python core\unit_editor.py show unit:Unit_T34_85M
python core\unit_editor.py tree Unit_MyTank

# 新建模块（弹药 → 武器 → 炮塔 → 武器管理器）
python core\unit_editor.py new-module TAmmunition --id my_ammo `
    --prop Arme=25 --prop PhysicalDamages=3.5 --prop TypeArme=hash:3217780297119
python core\unit_editor.py new-module TMountedWeaponDescriptor --id my_gun `
    --prop Ammunition=@my_ammo --prop SalvoStockIndex=0
python core\unit_editor.py new-module TTurretTwoAxisDescriptor --id my_turret `
    --prop MountedWeaponDescriptorList=refs:my_gun
python core\unit_editor.py new-module TWeaponManagerModuleDescriptor --id my_wm `
    --prop TurretDescriptorList=refs:my_turret --prop Salves=nums:24

# 或者：克隆一个现有模块对象（整份属性带走）再改——改前务必克隆，避免共享
python core\unit_editor.py clone-module tammunition_87905 --id g_ammo
python core\unit_editor.py set g_ammo PhysicalDamages 1.2

# 新单位：从现有单位复制后替换模块（或 new-unit 建空单位）
python core\unit_editor.py new-unit Unit_MyTank --clone Unit_T34_85M
python core\unit_editor.py link Unit_MyTank WeaponManagerController my_wm
python core\unit_editor.py set unit:Unit_MyTank ProductionYear 2000
python core\unit_editor.py set my_ammo Arme 30
python core\unit_editor.py rm-prop my_gun SalvoStockIndex_ForInterface
python core\unit_editor.py unlink Unit_MyTank WeaponManagerController
python core\unit_editor.py del-module my_gun

# 校验：类/属性/类型/引用/环
python core\unit_editor.py check
```

### 值语法（不需要引号，任何 shell 都安全）

| 写法 | 结果 |
|---|---|
| `@my_ammo` | `{"$ref": "my_ammo"}` |
| `~ext_Unit_X` | `{"$unit": "ext_Unit_X"}` |
| `hash:12345` | `{"$hash": 12345}` |
| `str:abc` | `{"$str": "abc"}` |
| `tran:VFX_Bank` | `{"$tran": "VFX_Bank"}` |
| `refs:a,b` | `[{"$ref":"a"},{"$ref":"b"}]` |
| `nums:1,2,3` | `[1,2,3]` |
| `json:...` | 原样 JSON（可写复杂结构） |

> PowerShell 里 `@` 开头的值会被当成数组展开：`set g_gun Ammunition '@g_ammo'` 要加单引号。
> 导入器会保留 `Modules` 里的**直挂模块**（`"direct": true`，如 T-34 的 Flags / LinkTeam /
> ApparenceModel / Transportable / Debug）与 `TModuleSelector` 两种表项：T-34 全量导入是
> **25 条模块表项 / 206 个模块对象**。

## 3. 校验规则

`check` 会做：

1. **类存在**：模块/单位的 class 必须在 `data/reports/schema_classes.json`（375 类）里；
2. **属性已声明**：属性名在 `data/reports/schema_reference.json` 的该类属性表里，否则告警；
3. **类型匹配**：Int32/Float32/Bool/TableString/LocalisationHash/TransTableReference/
   ObjectReference/List/MapList/Vector 等按 JSON 形状检查；
4. **引用完整**：`$ref` 必须指向存在的模块，`$unit` 指向 existing external；
5. **无环**：模块引用图不能成环（DFS）；
6. **单位结构**：模块选择器的 default 必须是引用；控制器重复/Unset 给出告警。

当前校验结果：全量导入 T-34 后（`data\editor\project.json`，1 单位 / 206 模块 / 25 条模块表项）
**0 errors / 2 warnings**；按 `docs\UNIT_AUTHORING_GUIDE.md` 克隆出 `Unit_GuideTank` 并换掉整条
武器链后是 **0 errors / 4 warnings**（每单位 2 条：游戏原数据里 GhostManager/Cadavre 没有 Default，
它们靠 Selection 条件选描述符）。完整编写流程见 [UNIT_AUTHORING_GUIDE.md](UNIT_AUTHORING_GUIDE.md)。

## 4. 现状与下一步

- 已支持：导入真实单位整图、模块增删改、引用串接、单位克隆/新建、校验、树查看；
- 未做（下一步）：
  1. **导出回 NDF**：把项目写成 `.ndfbin` 并打进 `.dat`（需要新建对象的 TOC/字典写入，
     `docs/NDF_FORMAT.md` 已记录容器格式，SPK 字典不能扩容的坑已知）；
  2. 模块选择器的 `Selection`（条件过滤器）目前只读保留，未提供编辑命令；
  3. 外部引用（运输列表里的单位）只是占位，不展开其模块图。

## 5. 可视化 Web 编辑器

```powershell
python core\editor_server.py            # http://127.0.0.1:8765/
python core\editor_server.py --port 9000
```

- 只用 Python 标准库（`http.server`）+ 单文件前端（`docs/editor/index.html`，原生 JS），
  服务只绑定 `127.0.0.1`，是本地工具；
- 页面三栏：左「模块库」（按类分组、可搜索、点击选中）、中「单位」（列表 + 选中单位的
  属性/模块选择器/模块链预览）、右「属性编辑器」；
- 网页里的操作与 CLI 等价：
  - 导入单位（输入 `Unit_T34_85M` 等游戏单位名，后端解析 NDF 整图）；
  - 新建/克隆/删除单位；
  - 编辑属性：直接改值（支持 `@ref` / `hash:` / `str:` / `tran:` / `json:`）、加/删属性；
  - 模块：按类浏览、删除模块（自动清理引用）、属性改完自动保存；
  - 「校验」按钮显示 errors / warnings；
- 项目保存到 `data/editor/project.json`（已加入 `.gitignore`）。

接口（给二次开发用）：

```text
GET  /                页面
GET  /api/project     项目 JSON
POST /api/project     保存项目（body = 整个项目）
POST /api/import      {"name":"Unit_T34_85M"} 从游戏数据导入
POST /api/check       校验，返回 {errors, warnings}
GET  /api/status      {units, modules, external}
GET  /api/classes     375 个类名（下拉/补全用）
```
