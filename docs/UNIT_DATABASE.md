# 单位数据库（导出）

把 schema 研究的成果落成一张可直接用的表：每个地面单位一行，
国家 / 分类 / 职能 / 移动方式 / 三级模型路径 / 武器与弹种。

```powershell
python core\export_units.py
```

产出：

```text
data/schema/units.csv    2,204 行（UTF-8 BOM，Excel 可直接开）
data/schema/units.json   同样的数据，结构化
```

实测覆盖：

```text
单位 2,204    国家 23    有模型路径 2,204（100%）    有武器 2,008    有贴图 2,204（100%）
  其中 外观模块直连 1,832 + 步兵 GroupeCombat 引用链 372
贴图映射目录 3,442 个、贴图 15,417 条（来自全部 21 层的叠加视图）
```

---

## 列说明

| 列 | 来源 | 说明 |
|---|---|---|
| `unit` | `TUniteAuSolDescriptor.ClassNameForDebug` | 单位内部名 |
| `name_en` / `alias` | `NameInMenuToken` → `.dic`；`AliasName` | 英文名 / 显示别名 |
| `country` | `MotherCountry` | 国家代码（23 个） |
| `category` / `category_label` | `Category` | 1–6 的**遗留字段**（社区手册：无规律、引擎不用的，可忽略）；label 只是按成员构成写的描述 |
| `factory` | `Factory` | 9 个生产页签：3 後勤 / 6 步兵 / 13 支援 / 9 坦克 / 10 偵察 / 8 車輛 / 11 直升機 / 7 空軍 / 12 海軍 |
| `role_value` / `role` | `TypeUnitValue` → `TypeUnitHintToken` → `.dic` | 33 种单位职能 |
| `moving` / `moving_label` | `UnitMovingType` + 处理器 `VehicleSubType` | 步兵/轮式/履带/两栖/空中/海军 |
| `ack` / `ack_label` | `AcknowUnitType` | 语音单位类型（26 种） |
| `tfa` / `tfa_label` | `TypeForAcknow` | 兵种大组（8 种） |
| `year` / `price` / `max_deploy` / `production_time` / `star` / `prototype` | 单位属性 | 生产参数 |
| `model_high` / `model_mid` / `model_low` | 外观模块 → 6 个 depiction → `TResourceMultiMaterialMesh.FileName` | 三级 LOD 路径 |
| `model_secondary` | `TWeaponModelHolder.GfxSecondaryWeaponModel` | 步兵的副武器变体（`_bazooka`） |
| `model_source` | — | `ndf` = 外观模块；`groupe_weapon` = 步兵 GroupeCombat 链 |
| `weapon_count` / `weapons` | WeaponManager → Turret → MountedWeapon → Ammunition | `炮塔标签/弹种` |
| `ammo_types` | 同上，`TypeArme` 经 `.dic` 解析 | 去重的弹种名 |
| `texture_count` / `textures` | `pc\texturegroup\...\<模型目录>\texobject_.ndfbin` | 该模型目录的贴图（png） |
| `transportable` / `transporter` | `TTransportable/TransporterModuleDescriptor.Categories` | `barge`=登陆舰可呼叫（1,627）· `infanterie`=乘车/机（372）· 运载方 287 |
| `unit_type_tokens` | `UnitTypeTokens`（= `Filters[3]`） | 特化可用性标签（0–6 个）；7 个 token 见下表 |
| `specializations` | 同上，翻译成特化名 | `armored/mechanized/motorized/support/airborne/marine/navy`；空 = 军械库不显示 |

## 样例

```text
Unit_T34_85M   RDA   ground combat   Cavalry Tank   tracked
  high  GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin
  mid   GameData:/Assets/3D/Units/RDA/T-34_MID/T-34_MID.Ase2NdfBin
  low   GameData:/Assets/3D/Units/RDA/LODS/T-34_LOW.Ase2NdfBin
  武器  tourelle1/Main Gun; tourelle1/Main Gun; tourelle2/MMG
```

## 查询

```powershell
python core\units.py stats                                   # 国家/分类/职能/移动分布
python core\units.py list --country RDA --category 3 --limit 20
python core\units.py list --role Tank --year-min 1980
python core\units.py list --text MILAN --json
python core\units.py list --model LAV_25                    # 按模型路径反查
python core\units.py list --texture T-34_SC                 # 按贴图反查
python core\units.py list --transport barge                  # 与登陆舰相关（1,627 可呼叫 + 4 艘登陆舰）
python core\units.py list --transport infanterie             # 可乘车/机的步兵
python core\units.py list --category 5                       # 看某一组（5=防空）
python core\units.py list --token 0xE36578B71765C --limit 10  # 按单位标签筛
python core\units.py list --spec armored                     # 装甲特化可用单位
python core\units.py show Unit_T34_85M                       # 单条完整记录
python core\units.py models --country RDA --lod high         # 去重模型路径
python core\units.py textures --country RDA                  # 去重贴图清单
python core\units.py weapons --ammo ATGM                     # 按弹种反查单位
python core\units.py manifest --country RDA --out data\out\rda_manifest.json
```

过滤参数：`--country/--category/--role/--moving/--text/--model/--texture/`
`--year-min/--year-max/--weapon`，`list` 额外支持 `--limit/--columns/--json`。
`manifest` 输出 `{unit, country, name, models{high..}, textures[], weapons}`。

## 贴图映射

```powershell
python core\texture_map.py     # 生成 data/schema/mesh_textures.json
```

来源：`pc\texturegroup\assets\3d\units\<国家>\<单位>\texobject_.ndfbin`
（`TAutoTextureGroupObject → TFileDependencyList → TFileDependency.ShortFileName`）。
目录名与模型目录同名，导出时按目录 join。

**必须走叠加视图**：贴图组分在多个补丁层里（基础层 3,144 个，116084/49964 层还有 1,600+ 条），
只扫基础层会漏掉意大利、南非等后来补充的模型。

```text
texobject 文件 3,460    有贴图的目录 3,442    贴图条目 15,417（全是 png）
单位覆盖 2,204 / 2,204
例：T-34 → T-34.png / _SC / _tracks / _tracks_A / _tracks_SC  共 5 张
```

## 特化（专精）

`specializations` 列来自 `TShowRoomDeckRuleManager.ModifiersForUnitType`：
7 个 token 对应 7 种牌组特化，单位只能被带对应标签的牌组选用。

| 特化 | 标签 | 卡位加成 | 经验 |
|---|---|---|---|
| 装甲 `armored` | `0xE36578B71765C` | 坦克 +4 | 坦克 +2 |
| 机械化 `mechanized` | `0xE3657973CD48B` | 车辆 +4、步兵 +4 | 车辆 +2 |
| 摩托化 `motorized` | `0xE36579765E` | 侦察/车辆/步兵 +2 | 三者 +1 |
| 支援 `support` | `0xE36579D7DA` | 支援 +4、后勤 +4 | 支援 +1 |
| 空降 `airborne` | `0x38D95E68B70B` | 直升机/空军/步兵 +4 | 三者 +1 |
| 陆战队 `marine` | `0x38D95E60B823` | 空军 +2、海军 +3、步兵 +2 | 空军/步兵 +1 |
| 海军 `navy` | `0x38D95E7524DA` | —（`IsNavalDeck`） | — |

28 个单位 `specializations` 为空 → 不属于任何特化，军械库不显示。

## 校验
```powershell
python core\check_model_paths.py          # 交叉校验路径是否真的存在于 mesh_all.spk
python core\check_model_paths.py --check  # 有缺失时 exit 1
```

结果（原版包，6,142 个网格节点）：

```text
model_high       2,204 / 2,204   缺失 0
model_mid        1,829           其余 375 个单位没有中模
model_low        1,829           其余 375 个单位没有低模
model_secondary    370           步兵副武器变体（_bazooka）
```

即导出的每一条路径都能在网格包里找到，没有悬空引用。

## 口径与已知缺口

- **标签是推断值**（`category_label`、`moving_label`），依据见 `SCHEMA_AUDIT.md`；
  原始数值列（`category`、`moving`、`ack`…）始终保留，不怕推断错。
- **步兵走另一条链**：372 个步兵班没有 `MainApparenceController`，模型在
  `TGroupeCombatModuleDescriptor.GfxWeaponModels`（`TWeaponModelHolder`）里：
  `GfxWeaponModel` → 载体 → depiction → `.../Infanterie/<班>/<班>.Ase2NdfBin`，
  副武器在 `GfxSecondaryWeaponModel`（`_bazooka` 变体）。这是真实引用，覆盖 372/372；
  早期用命名启发式匹配的做法保留为兜底，当前数据下命中 0 次。
- 武器只取 `TWeaponManagerModuleDescriptor`；单位的弹药箱/运输载员等不算武器。
- `NameInMenuToken` 用 `us` 语言字典解析；其他语言可换 `--lang`。
