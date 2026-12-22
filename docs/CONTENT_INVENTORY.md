# v4 内容清单与数据来源（快照）

> 自动生成：`core/audit_content_inventory.py` · 2026-12-22 20:31:05 · 远程 tree `5ad59ac6f257250c88c268e3389bb6603ece2fb2`（生成此报告前的 main 快照）。
> 机读：`data/reports/content_inventory.json`。

## 1. 文件类型分布

- 文件数 **1054**，总计 **57.35 MB**。

| 扩展名 | 文件数 | MB |
|---|---:|---:|
| `.json` | 395 | 26.39 |
| `.md` | 483 | 16.34 |
| `.png` | 8 | 5.80 |
| `.blend` | 1 | 5.53 |
| `.csv` | 1 | 1.64 |
| `.py` | 150 | 1.12 |
| `.html` | 7 | 0.36 |
| `.glb` | 1 | 0.12 |
| `.js` | 1 | 0.04 |
| `(none)` | 5 | 0.00 |
| `.txt` | 2 | 0.00 |

## 2. 内容分组与权利/来源判断

| 组 | 文件数 | MB | 来源/权利判断 | 处理 |
|---|---:|---:|---|---|
| 当前 v4 工具代码（core/） | 61 | 0.64 | 原创代码 + 继承自旧 MIT 工具链；许可/来源见 CODE_PROVENANCE_AUDIT.md | 保留；MIT |
| 375 类深档 MD | 375 | 14.79 | 逐类人工可读档案；每类 sources 见 JSON 与 DEEP_SOURCES_INDEX.md | 保留（项目特色） |
| 375 类深档 JSON | 375 | 20.90 | 逐类机器可读档案（含 sources/evidence/tests）；由分析轮生成并审核 | 保留（项目特色） |
| 旧仓库归档（deprecated/red-dragon-modkit-v3） | 128 | 11.56 | 原 MIT 模型工具 v3 完整归档；截图/用户模型用户确认归其所有 | 保留为归档；原 notices 保留 |
| units 统计导出（units.json/csv） | 2 | 4.57 | 由 core/export_units.py 等从 NDF 汇总的单位统计；用户裁定“统计数据不在此例” | 保留（统计） |
| schema/审计报告（data/reports） | 9 | 1.27 | schema_reference/ndf_dictionary/schema_audit/game_layers 等派生统计 + 本轮新增的 audit 报告 | 保留（统计/审计记录） |
| 其他说明文档（docs/**） | 78 | 1.57 | 研究/格式/使用文档与历史分析；引文按逐轮审计处理 | 保留；有来源与许可说明 |
| 嵌套编辑器前端（docs/table_editor） | 13 | 0.95 | 原创 JS/HTML 与界面截图（用户确认截图归其所有） | 保留；原创代码 MIT |
| 编辑器状态（data/editor） | 5 | 0.69 | project.json 是从本地 NDF 导入的 T-34 草稿；dependencies/unit_catalog 是统计汇总；meaning_overrides/table_edits 是人工覆盖 | 保留为工具状态（非原始 NDF） |
| 分析状态（data/modules/state*.json） | 2 | 0.39 | 类覆盖/深档进度状态；不是游戏文件 | 保留（审计状态） |
| 根目录文件（README/LICENSE/.gitignore 等） | 6 | 0.03 | 项目说明、MIT 许可、第三方声明、来源与致谢 | 保留 |

### 关键数据文件（data/ 非 deep）

| 文件 | 字节 | 性质 |
|---|---:|---|
| `data/editor/dependencies.json` | 249564 | 编辑器依赖/统计汇总/人工覆盖 |
| `data/editor/meaning_overrides.json` | 558 | 编辑器依赖/统计汇总/人工覆盖 |
| `data/editor/project.json` | 107982 | 从本地 NDF 导入的编辑器草稿（派生状态，非原始 NDF） |
| `data/editor/table_edits.json` | 78 | 编辑器依赖/统计汇总/人工覆盖 |
| `data/editor/unit_catalog.json` | 368048 | 编辑器依赖/统计汇总/人工覆盖 |
| `data/modules/deep_state.json` | 365403 | 深档/分析状态 |
| `data/modules/state.json` | 44653 | 深档/分析状态 |
| `data/reports/code_provenance.json` | 5719 | schema 统计/审计报告 |
| `data/reports/compliance_sources.json` | 253884 | schema 统计/审计报告 |
| `data/reports/external_sources_audit.json` | 20433 | schema 统计/审计报告 |
| `data/reports/external_url_reachability_sample.json` | 2765 | schema 统计/审计报告 |
| `data/reports/game_layers.json` | 64589 | schema 统计/审计报告 |
| `data/reports/ndf_dictionary.json` | 265771 | schema 统计/审计报告 |
| `data/reports/schema_audit.json` | 104336 | schema 统计/审计报告 |
| `data/reports/schema_classes.json` | 11643 | schema 统计/审计报告 |
| `data/reports/schema_reference.json` | 599350 | schema 统计/审计报告 |
| `data/schema/units.csv` | 1718569 | 统计导出（用户 ruling：统计数据可保留） |
| `data/schema/units.json` | 3078038 | 统计导出（用户 ruling：统计数据可保留） |

## 3. 游戏原始数据是否还在？

- 按路径/扩展名扫描（`.ndfbin/.dat/.dic/.spk/.orig/.ase2ndfbin`、`data/ndf/`、`data/orig/`、`data/out/`、`data/packs/`、`localisation_tc.json`、`vfs_index.json`）：**命中 0**。
- 期望只在本地（被 `.gitignore` 忽略）的路径：
  - `data/ndf/everything.ndfbin`
  - `data/editor/localisation_tc.json`
  - `data/editor/localisation_extra.json`
  - `data/reports/vfs_index.json`
  - `data/orig/`
  - `data/out/`
  - `data/packs/`
- 说明：`data/editor/project.json`、`data/editor/dependencies.json`、`data/editor/unit_catalog.json` 等是从本地 NDF 派生/统计的工具状态；用户裁定“其他暂时维持现状、统计数据不在此例”，因此保留；它们**不是** NDF 原始文件。

## 4. 图片 / 模型资产

- `deprecated/red-dragon-modkit-v3/docs/model/images/t80uk_redblue.png` — 2618038 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）
- `deprecated/red-dragon-modkit-v3/examples/t34_custom/redblue_camo_preview.png` — 25701 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）
- `deprecated/red-dragon-modkit-v3/examples/t34_custom/t80uk_redblue.png` — 2618038 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）
- `deprecated/red-dragon-modkit-v3/examples/t34_custom/user_tank_rigged.blend` — 5801062 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）
- `deprecated/red-dragon-modkit-v3/examples/t34_custom/user_tank_rigged.glb` — 130100 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）
- `docs/table_editor/assemble_t34.png` — 169553 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）
- `docs/table_editor/nesting_t34.png` — 174137 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）
- `docs/table_editor/unit_t34.png` — 165313 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）
- `docs/table_editor/unit_weaponmanager.png` — 96717 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）
- `docs/table_editor/unit_weaponmanager_kb.png` — 218443 B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）

## 5. 结论 / 未决

- 原始 NDF / 本地化导出 / 原始数据缓存：**0 个**。
- 统计类导出与深档保留；深档来源覆盖见 `docs/modules/DEEP_SOURCES_INDEX.md`；代码来源见 `docs/CODE_PROVENANCE_AUDIT.md`；外部许可/引文见 `docs/EXTERNAL_SOURCES_AUDIT.md`。
- 仍需用户决定：旧提交 `8fc421c` 的 raw/API 残留是否通过删库重建/GitHub Support 清理。
