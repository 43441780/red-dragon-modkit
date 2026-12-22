# v4 合规与来源审计日志

## 2026-12-22 15:06 · 启动清理（用户裁定后）

- 用户裁定：公开仓库不能包含游戏源文件；统计数据不在此例；游戏截图/用户模型归用户；深档必须保留并补齐完整来源；其他不合规内容尽量合规重构/替换；今晚 18:00 起新自动任务审计全部内容。
- 移除公开仓库：`data/ndf/everything.ndfbin`（1,578,004 B 原始 CNDF）与 `data/editor/localisation_tc.json`（11,992 条游戏词条）。加入 `.gitignore`（`data/ndf/`、`data/editor/localisation_tc.json`、`data/reports/vfs_index.json`），不再入库。
- 新增 `core/bootstrap_local_data.py`：用户本地从自己的游戏提取 `everything.ndfbin` 与 `tc` `.dic`；支持 `--game` / `WARGAME_DIR` / `--ndf-dat` / `--force`。本机在临时发布仓库用干净备份验证：`--ndf-dat data/orig/NDF_Win_131544.orig --force` 生成 `everything.ndfbin` 1,578,004 B（SHA 前16 `6B829A65C485346A`）和 `localisation_tc.json` 11,992 条 / 325 dic；生成后 `git check-ignore` 确认 `data/reports/vfs_index.json` 被忽略，验证文件在入库前删除/取消跟踪。
- 许可文档修正：`RELEASE_README.md`、`SOURCES_AND_THANKS.md`、`docs/table_editor/GAME_EXPORT.md`、`UNIT_EDITOR_V2.md §12`。
- 历史清理：由于 raw NDF 曾在 v4.0.0-alpha 提交，重写发布提交（丢弃旧提交引用）并删除旧 tag/release，发布为 v4.0.1-alpha；新提交不再跟踪原始 NDF/本地化导出。
- 保留：`data/schema/units.*`、`data/reports/schema_reference.json` 等统计；375 deep JSON + 375 deep MD；代码；旧仓库归档（截图、用户模型用户确认归其所有）。
- 启动新定时任务「红龙 v4 内容合规与来源审计（18:00 起）」，schedule id `schedule-ae9d2e84-2166-43e0-bc58-971468f946e2`，首次 2026-12-22 18:00（Asia/Shanghai），`RRULE:FREQ=MINUTELY;INTERVAL=30`。审计清单见 `docs/COMPLIANCE_AUDIT.md`。
- 发布：main `bf65f735ae938cb4dbcecc333c6724f60b315765`；tag/release `v4.0.1-alpha`（旧的 v4.0.0-alpha tag/release 已删除）。远程树确认 0 个 `data/ndf/`、`localisation_tc.json`、`vfs_index.json`；375 MD/375 JSON 保留。
- **残留**：旧提交 `8fc421c934e3fac54efc679dde25bc27c67beddf` 的 raw URL 仍可访问（旧 `localisation_tc.json` HEAD 返回 200）。GitHub API 没有删除 unreachable commit 的接口；未经用户确认不删库/改私有，已在审计任务里持续检查并提醒。彻底清除需用户授权删除重建仓库或联系 GitHub Support。
