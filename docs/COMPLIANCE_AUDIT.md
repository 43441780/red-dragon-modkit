# v4 内容合规与来源审计（2026-12-22 18:00 起自动任务）

> 用户裁定（2026-12-22 15:06）：**公开仓库不能包含游戏源文件；统计数据不在此例；游戏截图和用户模型归用户、没问题。**
> 原始 NDF / 本地化原文已移除，改为用户本地用 `core/bootstrap_local_data.py` 从自己的游戏提取。
> **375 类深档是项目特色，必须保留，且必须有完整来源列表。** 其他内容按规则：不合规的尽量用合规方法重构或替换。
> 自动任务从 2026-12-22 18:00（北京时间）开始，每 30 分钟一轮，目标：审计所有内容、尽量确保合规。

## 1. 审计范围与现状

| 范围 | 位置 | 状态 / 要做什么 |
|---|---|---|
| 原始游戏数据 | `data/ndf/`、`data/editor/localisation_tc.json` | 已从公开仓库移除并 gitignore；仅由 bootstrap 本地生成。**禁止重新提交**。检查历史/Release 是否还残留（应已通过重写提交+删除旧 tag/release 清除）。 |
| 统计数据 | `data/schema/units.*`、`data/reports/*.json`、`data/editor/dependencies.json`、`unit_catalog.json` 等 | 用户说“统计数据不在此例”，暂时保留。确认它们不含原始 NDF/本地化全文；给出来源和生成方式。 |
| 375 类深档（必须保留） | `docs/modules/deep/*.md`（375）、`data/modules/deep/*.json`（375） | 最高优先级。逐类确保 `sources` 完整、具体、可追溯（游戏文件/哈希、类编号、源码链接、社区 URL、我们自己的脚本）。汇总成全库来源索引，补空/泛泛来源；改写无许可原文、改为自己重述+引用。 |
| 代码许可 | `core/`、`docs/table_editor/*.js/*.html` | 原创代码按 MIT；检查是否基于 ModdingSuite（MIT）或其他代码，补齐对应版权声明和 MIT 全文；确认没有直接复制 AGPL/GPL 代码（ev1313 的 wgrd-cons 为 AGPL-3.0，必须只链接/独立重写）。 |
| 通知/许可文本 | `LICENSE`、`THIRD_PARTY_NOTICES.md`、`SOURCES_AND_THANKS.md`、`README.md` | 已改过一次：MIT 只声明原创代码，不覆盖游戏衍生内容。审计是否还有“整个仓库都是 MIT”“与所有权/授权矛盾”的表述；确保第三方声明完整。 |
| 旧仓库归档 | `deprecated/red-dragon-modkit-v3/` | 原 MIT 代码/文档保留原许可与 notices；用户已确认游戏截图和用户模型归其所有。检查其他素材/引用是否需要标注；旧 README 的“不含游戏素材”与新结构不冲突（归档照旧）。 |
| 外部来源 | 深档 `sources`、`SOURCES_AND_THANKS.md`、docs 引用 | 校验链接可达/作者/项目/许可；不需要复制原文，优先“我们的摘要 + 链接”；对个别引文注明出处。 |

## 2. 每轮至少完成一件可验证事项

1. 读本文件、`UNIT_EDITOR_V2.md §12`、`RELEASE_README.md`、`SOURCES_AND_THANKS.md`、`THIRD_PARTY_NOTICES.md`，查看当前仓库状态与 `docs/COMPLIANCE_AUDIT_LOG.md`。
2. 选择下一项审计（优先深档来源补全 > 代码/许可声明 > 统计来源 > 外部引用复核），实际检查数据（脚本统计 + 抽样/全量）。
3. 产出可验证改动并记录到 `docs/COMPLIANCE_AUDIT_LOG.md`：检查了多少类/多少来源、补了哪些、是否提交。
4. 若改 GitHub：先确保本地/暂存无 `data/ndf/everything.ndfbin`、`data/editor/localisation_tc.json` 等禁止文件；提交前 `git ls-files` 检查。不要修改用户游戏文件，不要恢复原始数据。
5. 连续两轮没有新发现/新改动且审计项全部覆盖时，可写完成报告并用 `schedule_list`/`schedule_edit` 删除本自动任务；若还有可做的审计，继续下一轮。
6. 不调用 `update_goal`（旧 goal 为 paused）；不要让旧红龙推进任务重新启用。

## 3. 深档来源补全的最小标准

- `data/modules/deep/<类>.json` 的 `sources` 至少包含：① 数据依据（如 `data/ndf/everything.ndfbin` 的类/对象统计，或 `schema_reference.json` 的字段；注明 SHA/口径）；② 任何外部网页/社区仓库（带 URL + 作者/项目）；③ 自研脚本/文档（如 `docs/modules/deep/...` 自身循环不算来源，需给实测/脚本依据）。
- 若引用的是仓库内已删除的原始 NDF，不应写成可下载链接；注明“用户本地提取/基线哈希”即可。
- 每类在 MD 文末的来源段落应与 JSON 的 `sources` 同步；建立 `docs/modules/DEEP_SOURCES_INDEX.md`（或 JSON）作为全库索引，列出唯一来源与出现类数。
- 对无来源的结论标 `needs_user`/`推断` 或补证据，不删除深档。

## 4. 已知未审计的许可点（初始清单）

- `core/ndf.py`、`ndf_container.py`、`edat.py`、`edat_write.py`、`ndf_build.py`、`ndf_edit.py`、`deep_clone.py` 与 ModdingSuite 的对应关系、MIT 通知是否明确覆盖这些新路径。
- `docs/modules/deep/*` 中是否有直接搬运社区 wiki/指南/文档的原文；没有逐类确认。
- `SOURCES_AND_THANKS.md` 的名单是否完整（6056 条 `sources` 的聚合、重复项、只有文件名没有 URL 的）。
- `deprecated` 里的旧素材是否有第三方（非用户）模型/图片。
- 发布说明/Release 正文中是否承诺了不准确的“全部合规/全部 MIT”。

## 5. 来源索引脚本建议

写一个审计脚本（例如 `core/audit_sources.py`，可放 `tools/`）：
- 扫描 375 个 deep JSON：`sources` 字段数量、空/过短、重复、URL 域名分布、仅本地路径的条目；
- 输出 `docs/modules/DEEP_SOURCES_INDEX.md` + `data/reports/compliance_sources.json`；
- 不联网亦可离线统计；联网检查链接可用性作为后续步骤。
