# 代码来源与许可审计（2026-12-22）

> 这是**静态、启发式**的来源审计，不是法律意见。自动脚本：`core/audit_code_provenance.py`；生成：`2026-12-22 21:00:41`；
> 机读结果：`data/reports/code_provenance.json`。只比对归档的旧 MIT 仓库源码，不联网比较外部项目实现。

## 1. 结论摘要

- `core/*.py`：61 个；归档旧仓库 `.py`：90 个。
- **近乎原样继承自旧 MIT 仓库**（相似度 ≥ 0.90）：18 个。
- **高度相似**（0.55–0.90）：1 个。
- 其余 **新写或低相似**：42 个。
- 旧仓库与当前仓库使用同一 MIT 许可（`LICENSE`，Copyright (c) 2026 red-dragon-modkit contributors）。旧仓库归档保留原 `LICENSE` 与 `THIRD_PARTY_NOTICES.md`；ModdingSuite（MIT，Copyright (c) 2021 Ian Staples）的完整许可文本保留在根 `THIRD_PARTY_NOTICES.md`。
- 对 `core/*.py` 的项目名标记扫描（只作辅助证据）：`AGPL, BlackTeaRemos, ResidentMario, TK3600, WARNO-DATA, ev1313, is-consulting, moddingSuite, rd_mod, wgrd-cons`。**无命中不等于证明没有复制**；只说明这几个名称未以字符串出现在 core 源码里。
- 没有发现可以据此断言“直接复制的 AGPL/GPL 代码”的痕迹；但这**不是**对每个新文件的逐行来源证明。下一步可继续对外部项目许可证/链接做逐项核对。

## 2. 与归档旧仓库高相似的 core 文件

| core 文件 | 旧仓库文件 | 相似度 | 新文件字节 | 旧文件字节 |
|---|---|---:|---:|---:|
| `ndf.py` | `model_tools/ndf.py` | 1.00 | 13464 | 13464 |
| `skeleton_tree.py` | `model_tools/skeleton_tree.py` | 1.00 | 2466 | 2466 |
| `spkmesh.py` | `model_tools/spkmesh.py` | 1.00 | 8967 | 8967 |
| `validate_mesh_pack.py` | `model_tools/validate_mesh_pack.py` | 1.00 | 14598 | 14599 |
| `geom.py` | `model_tools/geom.py` | 1.00 | 7243 | 7244 |
| `ndf_container.py` | `model_tools/ndf_container.py` | 1.00 | 6752 | 6755 |
| `lzplus.py` | `model_tools/lzplus.py` | 0.99 | 6041 | 6036 |
| `check_pack_invariants.py` | `model_tools/check_pack_invariants.py` | 0.99 | 9453 | 9400 |
| `lzplus_emu.py` | `model_tools/lzplus_emu.py` | 0.99 | 10611 | 10559 |
| `copy_mesh_v8.py` | `model_tools/copy_mesh_v8.py` | 0.99 | 17069 | 16994 |
| `skeleton_lookup.py` | `model_tools/skeleton_lookup.py` | 0.99 | 4335 | 4330 |
| `edat.py` | `model_tools/edat.py` | 0.99 | 8920 | 8693 |
| `spk_dict.py` | `model_tools/spk_dict.py` | 0.99 | 7428 | 7455 |
| `pack_sections.py` | `model_tools/pack_sections.py` | 0.99 | 3491 | 3486 |
| `ndf_edit.py` | `model_tools/ndf_edit.py` | 0.98 | 4420 | 4416 |
| `vbuf_fixed.py` | `model_tools/vbuf_fixed.py` | 0.98 | 4147 | 4104 |
| `check_dict_tree.py` | `model_tools/check_dict_tree.py` | 0.98 | 4002 | 3949 |
| `ibuf.py` | `model_tools/ibuf.py` | 0.95 | 1741 | 1763 |
| `edat_write.py` | `model_tools/edat_write.py` | 0.89 | 6985 | 5700 |

**解释**：这些文件主要是 NDF/edat/模型工具链的既有代码；旧仓库本身为 MIT，且 `core/ndf.py`、`core/edat.py` 的文件头明确写着取材/移植自 ModdingSuite。把旧代码在新仓库中保留，需要保留原版权/许可通知；根 `LICENSE` 与 `THIRD_PARTY_NOTICES.md` 已保留。旧仓库的 `rdmodkit`/`model_tools` 与当前 `core/` 的对应关系不是逐条法律结论，遇到新的外部贡献应继续审计。

## 3. 新旧文件分类

- 高相似（≥ 0.55）共 19 个，见上表。
- 新写或低相似（< 0.55）42 个：`assemble_model.py`、`audit_code_provenance.py`、`audit_content_inventory.py`、`audit_external_sources.py`、`audit_sources.py`、`bootstrap_local_data.py`、`build_ui_dependencies.py`、`check_model_paths.py`、`class_gloss.py`、`deep_clone.py`、`deep_state.py`、`dict_site.py`、`doc_extract.py`、`editor_server.py`、`export_game.py`、`export_units.py`、`game_data.py`、`meaning_auto.py`、`module_state.py`、`ndf_build.py`、`ndf_explore.py`、`nest_graph.py`、`packtree.py`、`py27dis.py`、`restore_orig.py`、`schema_audit.py`、`schema_reference.py`、`script_dsl.py`、`script_tree.py`、`survey.py`、`table_server.py`、`table_store.py`、`texture_map.py`、`unit_editor.py`、`unit_inventory.py`、`unit_kb.py`、`unit_model.py`、`unit_property_dump.py`、`unit_property_scan_all.py`、`units.py`、`xyz_dis.py`、`xyz_script.py`

这些新文件包括网页服务器、单位模型/深档知识库、导出器、来源审计脚本等。它们不应被说成“全部来自 ModdingSuite”；也不能仅凭缺少项目名标记就认定绝对没有第三方代码，需要后续抽查。

## 4. 外部项目许可核对（GitHub API，截至审计日）

| 项目 | GitHub 检测到的许可 | 我们怎么用 |
|---|---|---|
| [ev1313/wgrd-cons-parsers](https://github.com/ev1313/wgrd-cons-parsers) | AGPL-3.0 (reference only; no vendored code identified in this static pass) | 只在来源/许可对照中提到；本静态扫描未发现 vendored 代码 |
| [ev1313/wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools) | AGPL-3.0 (reference only) | 只提到；未发现 vendored 代码 |
| [BlackTeaRemos/WRG-Patcher](https://github.com/BlackTeaRemos/WRG-Patcher) | Apache-2.0 (reference only) | 只作为格式/布局对照文档引用 |
| [BlackTeaRemos/WGRD-Mod-Manager](https://github.com/BlackTeaRemos/WGRD-Mod-Manager) | GPL-3.0 (reference only) | 只作为工具生态对照引用 |
| [BlackTeaRemos/WGRD-Mod-Toolkit](https://github.com/BlackTeaRemos/WGRD-Mod-Toolkit) | NOASSERTION per GitHub API (reference/read docs only) | 读其公开文档并在深档标注来源；不复制工具源码 |
| [jy19-sherryok/rd_mod](https://github.com/jy19-sherryok/rd_mod) | no license detected by GitHub API (reference/read only) | 读其文档/结果作为对照与来源；不复制源码 |
| [ResidentMario/wargame](https://github.com/ResidentMario/wargame) | no license detected by GitHub API (cited manual) | 引用其公开手册作为来源与勘误对象 |
| [ResidentMario/wargame-data](https://github.com/ResidentMario/wargame-data) | no license detected by GitHub API (cited data notes) | 引用其数据说明作为来源 |
| [dreamfarer/WARNO-DATA](https://github.com/dreamfarer/WARNO-DATA) | GPL-3.0, archived (cross-reference only) | 同引擎后续作品的跨作品旁证（归档仓库） |

> 许可证字段来自 GitHub API 的自动识别。`NOASSERTION` / 未检测到许可**不等于**允许任意使用；我们在正文中把它们列为“仅参考/引用”，并在深档保留出处。若要复制其原文/代码，需逐项取得许可或改写为自有摘要。

## 5. 要保留的许可文本 / 后续事项

- [x] 根 `LICENSE` 保留旧仓库 MIT 版权行；旧归档保留原 `LICENSE` 与 `THIRD_PARTY_NOTICES.md`。
- [x] 根 `THIRD_PARTY_NOTICES.md` 明确当前 `core/ndf.py`、`ndf_container.py`、`edat.py`、`edat_write.py` 与 ModdingSuite（MIT）的关系，并保留其完整 MIT 文本。
- [x] 明确 MIT 只覆盖软件代码，不覆盖深档/游戏衍生统计/第三方引文。
- [ ] 下一轮：对外部 URL 做许可/可达性分类（特别是无许可项目、Steam/论坛/百度等引用是否只有摘要）；对深档中疑似整段引用做抽样，必要时改写为自己的摘要。
- [ ] 下一轮：如发现任何直接复制 AGPL/GPL/无许可项目的代码，独立重写或替换；本轮的相似度扫描只针对旧 MIT 仓库，不能覆盖全部外部项目。

*自动生成；修改脚本 `core/audit_code_provenance.py` 后重新运行。*
