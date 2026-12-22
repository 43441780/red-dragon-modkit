# 单位解析交接包

主档案：`../../UNIT_PARSING_HANDOFF.md`

## 离线数据

- `../../data/schema/unit_schema/unit_inventory.json`
- `../../data/schema/unit_schema/unit_inventory.csv`
- `../../data/schema/unit_schema/units_index.json`
- `../../data/schema/unit_schema/all_units_property_stats.json`
- `../../data/schema/unit_schema/class_schema_all.json`
- `../../data/schema/unit_schema/Unit_2S15_Norov_full.json`
- `../../data/schema/unit_schema/t34_model_refs.json`
- `../../data/schema/unit_schema/t80u_model_refs.json`

完整性清单见同目录 `MANIFEST.json`（路径已更新，8 个文件的 sha256 全部复验一致）。

## 工具

- `../../core/unit_inventory.py`
- `../../core/unit_property_dump.py`
- `../../core/unit_property_scan_all.py`
- `../../core/ndf.py`
- `../../core/ndf_container.py`
- `../../core/ndf_build.py`
- `../../core/ndf_edit.py`
- `../../core/deep_clone.py`

## 启动提示

> 继续做单位解析，不要碰模型网格/Blender 导入。
> 先读 `docs/UNIT_PARSING_HANDOFF.md`；工作区是
> `D:\DeepSeek Harnees\WarGame Red Dragon`。
> 优先使用 `data/orig/_ndfL_131544.orig`，离线分析。
> 先运行 `core/unit_inventory.py` 复核统计，然后针对
> `Unit_CMD_T80UK` / `Unit_T34_85M` / `Unit_T34_85M1` 生成完整单位图，
> 把 base/upgrade/misc 模型分类，并列出所有引用 T-34 路径的单位。
> 不要直接改写游戏文件；需要写回时先备份并验证 ASCII+UTF-16 wide。
