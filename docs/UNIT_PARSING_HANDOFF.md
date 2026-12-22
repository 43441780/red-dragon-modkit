# 单位解析交接档案

> 交接目标：把 **单位/NDF 解析** 从当前模型工作中独立出来，交给新的会话/代理。
> 当前主线是模型导入；本档案只覆盖单位描述符、单位到模型路径、模块/武器/本地化与
> NDF 编辑，不负责 Blender 网格、顶点权重、SPK 骨架与模型导入。

文档日期：2026-12-10  
工作区：`D:\DeepSeek Harnees\WarGame Red Dragon`

> **路径对照（2026-12-11 分区迁移后）**
> `tools/` → `core/`；`exported/unit_schema/` → `data/schema/unit_schema/`；
> `exported/_ndfL_*.orig` → `data/orig/_ndfL_*.orig`；`exported/ZZ_1_*.orig` → `data/orig/`。
> 本文其余部分的旧路径按此对照阅读。当前安装状态见 `docs/GAME_FILE_STRUCTURE.md` §7。

---

## 1. 当前状态摘要

已经完成：

- 能打开 `NDF_Win.dat` 中的 `gfx\everything.ndfbin`；
- 能遍历 NDF 对象图、解析类/属性/引用/字符串；
- 生成了单位索引和单位→模型路径清单：
  - `exported/unit_schema/unit_inventory.json`
  - `exported/unit_schema/unit_inventory.csv`
  - `exported/unit_schema/units_index.json`
  - `exported/unit_schema/all_units_property_stats.json`
  - `exported/unit_schema/class_schema_all.json`
- 能对单个单位导出完整对象图：
  - `exported/unit_schema/Unit_2S15_Norov_full.json`
- 明确了 `TUniteDescriptor` / `TUniteAuSolDescriptor` / company 的区别；
- 明确了单位如何通过 `TApparenceModelModuleDescriptor` 和
  `TResourceMultiMaterialMesh.FileName` 指向 high/mid/low 模型路径。

尚未完成：

- 单位属性 schema 的“语义化”全表（Category/Role/Country/Weapon 枚举值）；
- 本地化名称/描述完整解码；
- base 单位与 upgrade/condition 分支的稳定区分；
- 单位克隆/新单位/新 NDF 对象的完整可回滚流程；
- 单位→模型路径与 mesh/skeleton 包的一致性校验；
- T-34/85 原卡片新路径失败问题的单位侧定位。

---

## 2. 数据源与备份

### 2.1 当前游戏层

```text
D:\Program Files\Epic Games\WargameRedDragon\
  Data\WarGame\PC\
    130278\131544\ZZ_1.dat
    130278\131544\NDF_Win.dat
    130278\NDF_Win.dat
    116084\... / 48574\... / 49964\... 等 layer
```

当前活动层通常包含：

```text
pc\ndf\patchable\gfx\everything.ndfbin
```

### 2.2 离线工作副本

优先使用**备份/离线层**做单位解析：

```text
exported\_ndfL_131544.orig       # NDF_Win.dat 备份
exported\ZZ_1_131544.orig        # ZZ_1.dat 备份
```

不要直接读写游戏目录里的 NDF 做分析；需要写测试时用副本，并保留 restore 路径。

### 2.3 关键事实

- `everything.ndfbin` 当前解析结果：
  - 对象：**126,019**
  - 类：**375**
  - 字符串：**30,362**
- 单位图统计（`all_units_property_stats.json`）：
  - 带 `ClassNameForDebug` 的对象：**4,846**
  - 边：**382,251**
  - 单位图对象数：min=2 / median=38 / max=1420 / mean=262.1
  - 单位图类数：min=2 / median=27 / max=151
  - 单位图涉及类：181 / 全局 375
  - 单位图涉及属性名：798

---

## 3. 单位相关的 NDF 类

### 3.1 不要搞混的三层

```text
TUniteAuSolDescriptor   真实地面单位（Unit_*）      2,204
TUniteDescriptor        公司/建筑/列表/特殊对象     2,641
TUniteDescriptorBarycentre                          1
```

真实地面单位的 `ClassNameForDebug` 一般形如：

```text
Unit_2S15_Norov
Unit_CMD_T80UK
Unit_T34_85M
Unit_T34_85M1
```

公司/建筑一般形如：

```text
Company_CMD_T80UK
Company_T34_85M
Building_FOB_RDA
```

**公司/建筑通常没有可直接使用的模型路径**。做单位→模型清单时，应优先
`TUniteAuSolDescriptor`，公司单独归类。

当前 `unit_inventory.py` 为了完整性保留了所有带 `ClassNameForDebug` 的对象，
并在 `class` 字段标明类别。

### 3.2 高价值单位类

| 类 | 典型含义 |
|---|---|
| `TUniteAuSolDescriptor` | 实际地面单位 |
| `TUniteDescriptor` | 公司/建筑/单位列表等 |
| `TModuleSelector` | 模块选择器（条件/升级） |
| `TTypeUnitModuleDescriptor` | 单位类型/分类模块 |
| `TApparenceModelModuleDescriptor` | 外观/模型入口 |
| `TTimelyReceiverFactoryCarrier` | 模型 depiction carrier |
| `TResourceMultiMaterialMesh` | 真正的模型资源路径 |
| `TTypeUnitTag` / `TEnumUnitTypeForPool` | 单位类型标签/池 |
| `TUnitListCompanyModuleDescriptor` | 公司队列 |
| `TWeaponManagerModuleDescriptor` | 武器管理 |
| `TScannerConfigurationDescriptor` | 侦察/视野 |
| `TDamageModuleDescriptor` / `THealthModuleDescriptor` | 血量/伤害 |

---

## 4. 单位 → 模型路径的图结构

以 `Unit_2S15_Norov` 为例：

```text
Unit_2S15_Norov (TUniteAuSolDescriptor)
  Modules[10].value
    -> TApparenceModelModuleDescriptor
      Depiction
        -> TTimelyReceiverFactoryCarrier
          DepictionTemplate
            DepictionAlternatives[0].MeshDescriptor
              -> TResourceMultiMaterialMesh
                FileName (TableStringFile)
                  GameData:/Assets/3D/Units/URSS/2S15_Norov/2S15_Norov.Ase2NdfBin
                UsefulnessMask = 131074
```

同单位还包含：

```text
DepictionAlternatives[1] -> ..._MID.Ase2NdfBin   (mid)
DepictionAlternatives[2] -> ...LODS..._LOW...    (low)
```

并且图中的 **UpgradeRequire / 升级分支** 也会带自己的
`TApparenceModelModuleDescriptor` 和模型路径，例如该单位的图里同时出现了
`SU-122-54` 的高/中/低模型。做“单位当前外观”清单时必须区分：

- 主 `Depiction`（base）
- `UpgradeRequire` / 条件模块
- `CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin` 这类空模型
- 烟雾、残骸、爆炸等专用 depiction

### 4.1 路径规律

```text
high:  GameData:/Assets/3D/Units/<NATION>/<Model>/<Model>.Ase2NdfBin
mid:   GameData:/Assets/3D/Units/<NATION>/<Model>_MID/<Model>_MID.Ase2NdfBin
low:   GameData:/Assets/3D/Units/<NATION>/LODS/<Model>_LOW.Ase2NdfBin
misc:  CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin
```

`NATION` 可能是 `URSS`、`RDA`、`POL`、`YUG` 等；模型目录名和单位名不总相同。

### 4.2 两个实际例子

T-80UK 真实单位：

```text
Unit_CMD_T80UK
  high: GameData:/Assets/3D/Units/URSS/T-80U/T-80U.Ase2NdfBin
  mid:  GameData:/Assets/3D/Units/URSS/T-80U_MID/T-80U_MID.Ase2NdfBin
  low:  GameData:/Assets/3D/Units/URSS/LODS/T-80U_LOW.Ase2NdfBin
```

T-34/85M：

```text
Unit_T34_85M
  high: GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin
  mid:  GameData:/Assets/3D/Units/RDA/T-34_MID/T-34_MID.Ase2NdfBin
  low:  GameData:/Assets/3D/Units/RDA/LODS/T-34_LOW.Ase2NdfBin
```

T-34/85M1（波兰）：

```text
Unit_T34_85M1
  high: GameData:/Assets/3D/Units/POL/T-34/T-34.Ase2NdfBin
  mid:  GameData:/Assets/3D/Units/POL/T-34_MID/T-34_MID.Ase2NdfBin
  low:  GameData:/Assets/3D/Units/POL/LODS/T-34_LOW.Ase2NdfBin
```

这解释了模型会话中 T-34 新路径的特殊难点：**多个单位/阵营共享同一个 T-34
模型路径**，路径改名与单位引用必须同时核对。

---

## 5. 已生成的数据文件

位于 `exported/unit_schema/`：

| 文件 | 内容 |
|---|---|
| `unit_inventory.json` | 每个带 debug name 的对象：class/meta/models/LOD/path |
| `unit_inventory.csv` | 同上，表格版；一行一个 LOD 模型 |
| `units_index.json` | unit name → object id |
| `all_units_property_stats.json` | 全单位图统计、top10、class 使用 |
| `class_schema_all.json` | 全 NDF 类/属性/类型 schema |
| `Unit_2S15_Norov_full.json` | 单个单位完整对象图样例 |
| `t34_model_refs.json` | 所有引用 T-34 模型的单位 |
| `t80u_model_refs.json` | 所有引用 T-80U 模型的单位 |

当前统计：

```text
unit_inventory total: 4,846
TUniteAuSolDescriptor: 2,204
TUniteDescriptor: 2,641
TUniteDescriptorBarycentre: 1
with models: 2,612
```

注意：`with models` 中包含了升级分支和 misc 路径；不是“每个单位只有一张模型”。

---

## 5.1 单位→模型引用清单（重要）

已生成：

- `exported/unit_schema/t34_model_refs.json`
- `exported/unit_schema/t80u_model_refs.json`

T-34 模型被 **8 个单位**共享：

```text
Unit_BMP1_obr_685       URSS T-34
Unit_PT76B_Desant       POL  T-34
Unit_PT_90              URSS T-34
Unit_T34_85M            RDA  T-34
Unit_T34_85M1           POL  T-34
Unit_T_34_NK            NK   T-34
Unit_T_34_URSS          URSS T-34
Unit_Type_82_NK         NK   T-34
```

因此不能把“改 T-34 路径”当成只影响 T-34/85M；它会同时影响 BMP1、PT-76、
PT-90、Type 82 等多个单位。

T-80U 模型被 **3 个单位**共享：

```text
Unit_CMD_T80UK          URSS T-80U
Unit_T80U               URSS T-80U
Unit_T80UM_URSS         URSS T-80U
```

这解释了模型会话里为什么 T-80X 路径会直接改变 T-80UK 卡面，也说明 T-34
原卡片问题必须先从单位引用图入手。

## 6. 工具清单

### 6.1 推荐优先使用

| 工具 | 用途 |
|---|---|
| `tools/unit_inventory.py` | **新工具**：生成 unit→model inventory JSON/CSV |
| `tools/unit_property_dump.py` | 单单位完整对象图/全部单位名索引 |
| `tools/unit_property_scan_all.py` | 全单位 graph/schema 统计 |
| `tools/ndf.py` | NDF info/classes/strings/objects |
| `tools/ndf_container.py` | CNDF 容器/段/字符串 |
| `tools/ndf_build.py` | 把 CNDF 解析成对象/属性/引用文档 |
| `tools/ndf_edit.py` | 类名/属性名 map、编辑基础 |
| `tools/deep_clone.py` | 对象引用 ID 解析辅助 |
| `tools/edat.py` | `.dat` 容器读取 |
| `tools/game_data.py` | 自动发现当前安装的 depot/pack |

### 6.2 已存在但需要恢复/检查的高价值历史工具

位于 `shelved/tools_legacy/`：

- `ndfq.py`：按类查询 NDF；
- `ndf_dump.py` / `ndf_strings.py`：NDF 导出/字符串；
- `unit_schema_classify.py`：单位 schema 分类；
- `unit_parts_inventory.py` / `unit_part_rules.py`：单位部件/规则；
- `unit_clone_audit.py` / `unit_clone_integrity.py`：克隆完整性审计；
- `unit_param_coverage.py`：参数覆盖；
- `bigmek_new_unit.py` / `clone_unit.py`：历史新单位/克隆尝试；
- `ndf_patch_any.py` / `ndf_patch_multi.py` / `ndf_replace_string.py`：NDF 修改；
- `point_unit_at_mesh.py` / `swap_unit_model.py` / `repoint_descriptor.py`：
  单位→模型路径改写；
- `unit_gallery.py` / `render_unit.py`：单位列表/渲染辅助。

这些工具没有全部纳入当前模型发布包；新会话应按需恢复、验证，不要直接批量运行。

### 6.3 命令

```bat
python tools\unit_inventory.py --layer exported\_ndfL_131544.orig --out-dir exported\unit_schema

python tools\unit_property_dump.py --all-units ^
  --layer exported\_ndfL_131544.orig --out exported\unit_schema\units_index.json

python tools\unit_property_dump.py --unit Unit_2S15_Norov ^
  --layer exported\_ndfL_131544.orig ^
  --out exported\unit_schema\Unit_2S15_Norov_full.json --depth 3

python tools\unit_property_scan_all.py ^
  --layer exported\_ndfL_131544.orig --outdir exported\unit_schema
```

---

## 7. 已知坑与约束

### 7.1 类计数

不要把 `TUniteDescriptor` 数量当成真实单位数量：

```text
TUniteDescriptor 2,641  -> 主要是 Company/Building/列表对象
TUniteAuSolDescriptor 2,204 -> 真实地面单位
```

### 7.2 引用编码

- `ObjectReference` 是 `(object_id, class_id)` 或 object id，取决于解析层；
- `MapList`/`Map` 内层可能是 tuple，不要假设所有 `items` 都是 Value；
- `TResourceMultiMaterialMesh.FileName` 是 `TableStringFile`，路径在 STRG；
- 字符串有 ASCII STRG 和 OBJE UTF-16 wide 两套表示；
- NDF 补丁必须同步两者，否则引擎可能找不到路径。

### 7.3 升级/条件分支

一个单位的图会包含：

- base depiction；
- `UpgradeRequire` 中另一个模型；
- 烟雾/残骸/爆炸 depiction；
- `Rien.Ase2NdfBin` 空资源。

`unit_inventory` 目前收录全部路径，后续应增加：

```text
base / upgrade / misc / smoke / wreck
```

分类字段。

### 7.4 多单位共享模型

T-34 路径被 RDA/POL/URSS/NK 多个单位共享；只改一条路径会影响多个单位。
做单位模型替换前，必须先列出所有引用该路径的 unit + object path。

### 7.5 新路径/模型问题不属于本档案

T-34/85 原卡新路径崩溃在：

```text
WarGame3+0x146dbe2
TMeshLifeOwner
```

分析见 `docs/model/NEWPATH_T34_ANALYSIS.md`。单位会话需要知道：
T-80UK 真实单位 `Unit_CMD_T80UK` 的模型是 T-80U 路径；T-34 原卡片问题需要
单位侧先给出完整引用图，而不是继续盲改模型路径。

### 7.6 游戏版本会变

Epic 更新会改变 layer/depot、对象数量、路径。所有脚本应使用：

```text
exported/_ndfL_*.orig
```

作为可复现输入，并在报告中记录 layer hash/日期。

---

## 8. 新会话建议任务顺序

1. **读这份档案和 `docs/NDF_FORMAT.md`、`docs/NDF_WEAPONS.md`**；
2. 运行 `unit_inventory.py`，确认 4,846 / 2,204 / 2,612 统计；
3. 为 `Unit_CMD_T80UK`、`Unit_T34_85M`、`Unit_T34_85M1` 生成完整图；
4. 增加 base/upgrade/misc 分类，输出干净的单位→模型清单；
5. 解析 `Category`、`MotherCountry`、`Nationalite`、`UnitTypeTokens`、
   `NameInMenuToken` 的枚举/本地化；
6. 把单位→模型路径与 `mesh_all.spk`/skeleton pack 交叉校验；
7. 找出所有引用 T-34 RDA/POL/URSS/NK 路径的单位；
8. 与模型会话协作，决定 T-34 原卡片是否继续新路径；
9. 再考虑单位克隆/新单位/NDF 写回。

---

## 9. 给新会话的启动提示

可以把下面这段直接作为新会话的第一条消息：

```text
继续做单位解析，不要碰模型网格/Blender 导入。
先读 docs/UNIT_PARSING_HANDOFF.md；工作区是
D:\DeepSeek Harnees\WarGame Red Dragon。
优先使用 exported/_ndfL_131544.orig，离线分析。
先运行 unit_inventory.py 复核统计，然后针对
Unit_CMD_T80UK / Unit_T34_85M / Unit_T34_85M1 生成完整单位图，
把 base/upgrade/misc 模型分类，并列出所有引用 T-34 路径的单位。
不要直接改写游戏文件；需要写回时先备份并验证 ASCII+UTF-16 wide。
```

---

## 10. 当前环境提醒

模型会话留下的游戏状态可能是：

```text
T-80X 新路径 + 自制 T-34 模型 + T-80UK 卡面 + 红蓝迷彩
```

单位会话应优先离线工作；如果要恢复到 pristine：

```bat
python tools\newpath_install.py restore --tag t80x
python tools\install_build.py --restore
```

并恢复 T-80U TGV/PPK/texobject 备份。具体以当前 `install_build.py --status`
为准。

---

## 11. 交接边界

单位会话负责：

```text
NDF unit objects
unit → model path
category/country/role/localization
modules/weapons
unit clone/edit
```

模型会话负责：

```text
mesh/skeleton SPK
Blender rig/weights
model import/new path
TGV/PPK texture
```

两边只通过以下稳定接口协作：

```text
unit name / object id
model path (GameData:/...)
LOD/mask
NDF layer hash
```

不要把模型 SPK 字节写进单位会话，也不要把单位对象图塞进模型导入工具。
