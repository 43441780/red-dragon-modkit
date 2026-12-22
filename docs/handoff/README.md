# 单位解析交接包

主档案：`../UNIT_PARSING_HANDOFF.md`（路径已按 2026-12-11 分区调整，见下）

## 离线数据（原 `exported/unit_schema/`）

- `../../data/schema/unit_schema/unit_inventory.json`
- `../../data/schema/unit_schema/unit_inventory.csv`
- `../../data/schema/unit_schema/units_index.json`
- `../../data/schema/unit_schema/all_units_property_stats.json`
- `../../data/schema/unit_schema/class_schema_all.json`
- `../../data/schema/unit_schema/Unit_2S15_Norov_full.json`
- `../../data/schema/unit_schema/t34_model_refs.json`
- `../../data/schema/unit_schema/t80u_model_refs.json`

## 输入层

- NDF：`../../data/orig/_ndfL_131544.orig`（原版，推荐离线分析）
- 已抽出的 NDF 主库：`../../data/ndf/everything.ndfbin`
- 网格/骨架样例包：`../../data/packs/`

## 工具（原 `tools/` → `../../core/`）

- `unit_inventory.py`
- `unit_property_dump.py`
- `unit_property_scan_all.py`
- `ndf.py`
- `ndf_container.py`
- `ndf_build.py`
- `ndf_edit.py`
- `deep_clone.py`

## 启动提示

> 继续做单位解析，不要碰模型网格/Blender 导入。
> 先读 `docs/UNIT_PARSING_HANDOFF.md`；工作区是
> `D:\DeepSeek Harnees\WarGame Red Dragon`。
> 代码在 `core/`，离线层用 `data/orig/_ndfL_131544.orig`。
> 先运行 `core/unit_inventory.py` 复核统计，然后针对
> `Unit_CMD_T80UK` / `Unit_T34_85M` / `Unit_T34_85M1` 生成完整单位图。
> 不要直接改写游戏文件；需要写回时先备份并验证 ASCII+UTF-16 wide。

> 注意：当前游戏安装被上一轮实验改过（新增 `t-80x` 网格节点 + 改了一条 NDF 字符串），
> 详见 `../GAME_FILE_STRUCTURE.md` §7；离线分析请用 `data/orig/`。
