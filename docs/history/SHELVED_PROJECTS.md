# 已搁置项目

这些方向不再作为活跃项目维护，代码/文档/数据已移动到 `shelved/`。
不保证接口、路径、结果仍可运行；恢复时需要自行处理依赖。

| 项目 | 原位置 | 现位置 | 状态 |
|---|---|---|---|
| 编辑器 / 网页 UI | `editor/`, `tools/editor_server.py` 等 | `shelved/projects/editor/`, `shelved/tools_legacy/` | 搁置 |
| Big Mek 网页端 / 规则书 | `bigmek/` | `shelved/projects/bigmek/` | 搁置 |
| 地图编辑器 | `editor/maps.html`, map 工具/文档 | `shelved/projects/editor/`, `shelved/docs/` | 搁置 |
| 单位/组件/克隆系统 | `tools/bigmek_*`, unit/component 工具 | `shelved/tools_legacy/` | 搁置 |
| 旧实验工具 | 其余 570+ tools | `shelved/tools_legacy/` | 搁置 |
| 编辑器/地图/组件文档 | `docs/EDITOR_*`, `PLAN_*`, `MAP_*` 等 | `shelved/docs/` | 搁置 |
| 逆向临时产物 | 根目录 `.obj`/asm/re 文件 | `shelved/reverse_engineering/` | 归档 |
| Big Mek 部件/规则数据 | `exported/bigmek/{parts,schema,...}` | `shelved/bigmek_data/` | 搁置 |
| 测试截图/捕获 | `capture/` | `shelved/projects/capture/` | 搁置 |

## 已删除的生成物（非源码）

深度清理删除了可重新生成的调试数据：

- `exported/bigmek/packages*` / `variant_*` / 旧包缓存
- `exported/*.dat` 测试构建
- `exported/model3d/*.dat` / 测试 `.spk`
- `exported/_newpath_build/`、`_e2e/`、`launch/`、`crashreports/`
- `extract/` 游戏资源提取缓存
- `tools/_vendor3d/blender-4.5.17-windows-x64.zip` 重复压缩包

保留：`exported/*.orig` 游戏原文件备份、`_base_mesh.spk`、`_skeleton_*.spk`、
模型源文件、发布包。
