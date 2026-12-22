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

## 2026-12-22 18:00 · 第 1 轮：深档来源全量审计 + 补缺 + 生成全库索引

- 新增 `core/audit_sources.py`（纯离线，读 375 份 deep JSON 与 375 份 MD）。输出：
  - `docs/modules/DEEP_SOURCES_INDEX.md`（89,968 B）：总览、域名/类别统计、缺口表、375 类逐类索引、全部唯一外部 URL；
  - `data/reports/compliance_sources.json`（264,707 B）：逐类 sources 数/URL/类别/flags、URL→类映射、域名统计。
- 审计结果（修复后）：375 类 / 375 MD；`sources` 7,277 条（唯一 7,025 条）；唯一外部 URL 223 个（含 URL 的条目 526）。**空来源 0、缺少明确 data 依据 0、MD 无论据/来源标题 0、MD 漏 JSON URL 0**。151 类仅有内部来源（`data/`/`docs/`/`archive/`/`core/`），不是缺口，已标 `no_external_url` 供后续决定是否补外链。
- 修复：初版分类把 `wargame-data/` 之类的 URL 误认为 data 路径；已用正则 `(?<![\w-])data[\\/](ndf|reports|schema|modules|editor|orig)` 收紧，并用干净 URL 正则（保留 TK3600 URL 中的撇号）。真实缺 data 依据为 8 类。
- 为以下 8 类在 JSON `sources` 追加来自其自身 `evidence[0]` 的数据依据（未编造、无新数字），并在 MD 末尾追加“审计补录 · 数据依据（2026-12-22）”：`TApparenceModelModuleDescriptor`、`TArmorDescriptor`、`TCapturableModuleDescriptor`、`TCommandManagerModuleDescriptor`、`TFuelModuleDescriptor`、`TMountedWeaponDescriptor`、`TMouvementHandlerLandVehicleDescriptor`、`TTurretTwoAxisDescriptor`。`sources` 从 7,269 → 7,277。
- 为 28 个 MD 中漏列（但 JSON sources 里已有）的外部 URL 追加“审计补录 · JSON 外部来源 URL（2026-12-22）”，加入对应来源原文行；未改 JSON 的外部引用。修复后 MD URL 漏列从 28 类 → 0。
- 远程状态：main 仍 `2b441a2a3cc1f8139f134ab66be7e97129b6a95a`；GitHub tree 1069 paths，`data/ndf/`、`localisation_tc.json`、`vfs_index.json` 匹配 0；深档 375 MD / 375 JSON。
- **旧提交残留仍存在**：通过 GitHub contents API 按 `8fc421c934e3fac54efc679dde25bc27c67beddf` 仍读到 `localisation_tc.json`（612,765 B）与 `everything.ndfbin`（1,578,004 B）。未获用户授权，本轮未删库/改私有；继续每轮记录并提醒。
- 下一轮：逐条核实外部 URL/许可（先域/项目分类）、代码与 ModdingSuite/第三方许可逐文件审计；深档内引文“原文/摘要”抽查；不要凭空补 URL，不恢复原始 NDF。

## 2026-12-22 18:30 · 第 2 轮：代码来源/许可审计与第三方声明修正

- 新增 `core/audit_code_provenance.py`（离线 difflib 相似度审计；quick_ratio 预筛 + top5 精确 ratio；排除审计脚本自身的项目名标记）。输出 `docs/CODE_PROVENANCE_AUDIT.md` + `data/reports/code_provenance.json`。
- 结果：`core/*.py` 59 个 vs 归档旧 MIT 仓库 90 个 `.py`。**≥0.90 近乎原样继承 18 个；0.55–0.90 高度相似 1 个（`edat_write.py` 0.89）；其余 40 个新写/低相似**。高相似列表在报告表中（`ndf.py`/`ndf_container.py`/`spkmesh.py`/`geom.py` 等 1.00；`edat.py` 0.99；`ndf_edit.py` 0.98；`deep_clone`/`export_game` 等不在其中）。这证明 `core/` 大量继承自旧仓库 `model_tools`/`rdmodkit`（同一 MIT 仓库），不应当被错标成 v4 全新原创或全是 ModdingSuite 的代码。
- 项目名标记扫描（排除审计脚本本身）：`ndf.py`/`edat.py` 含 `moddingSuite`；`schema_reference.py` 提及 `ResidentMario`。**无 AGPL/GPL/其他项目名命中**；这不等于证明绝无复制，报告已写明只是辅助证据、非法律意见。
- GitHub API 复核主要外部项目许可证（2026-12-22）：is-consulting/moddingSuite、TK3600/moddingSuite = MIT；ev1313/wgrd-cons-parsers、wgrd-cons-tools = AGPL-3.0；BlackTeaRemos/WRG-Patcher = Apache-2.0；WGRD-Mod-Manager = GPL-3.0；WGRD-Mod-Toolkit = NOASSERTION；jy19-sherryok/rd_mod、ResidentMario/wargame、ResidentMario/wargame-data、pvutov/armory 等 GitHub 未检测到许可；dreamfarer/WARNO-DATA = GPL-3.0（归档）。审计表中把外部项目标为“仅参考/引用；不复制源码/原文”，并注明 NOASSERTION/未声明许可不等于可任意使用。`RemiGC/moddingSuite`、`enohka/moddingSuite` API 现在重定向到 KoutouQC/is-consulting 仓库。
- 更新根 `THIRD_PARTY_NOTICES.md`：明确当前 `core/ndf.py`、`ndf_container.py`、`edat.py`、`edat_write.py` 与 ModdingSuite(MIT) 的关系并保留完整 MIT 文本；说明大量 `core/` 工具来自旧 MIT 仓库归档；MIT 仅覆盖软件代码，不覆盖深档/游戏衍生数据；runtime dependencies 表改为“仅归档 v3 模型工具”，并注明新 v4 编辑器只用标准库。
- 未发现可以立即认定必须删除的 AGPL/GPL 直接复制；尚需下一轮：外部 URL 的许可/可达性分类、深档引文是否过度复制原文的抽查、若有问题的独立重写/替换。

## 2026-12-22 19:00 · 第 3 轮：外部来源分类、GitHub 许可复核与引文风险扫描

- 新增 `core/audit_external_sources.py`；生成 `docs/EXTERNAL_SOURCES_AUDIT.md`（11,858 B）与 `data/reports/external_sources_audit.json`（18,052 B）。
- 外部 URL：223 个唯一 URL / 63 域名 / 14 个 GitHub 仓库（含 wiki 归属仓库）。按域名类型：GitHub 3 域 36 URL、Steam 2 域 62 URL、官方/发行 4 域 8 URL、wiki 7 域 28 URL、论坛/其他等见报告。
- 许可证（2026-12-22 用 GitHub API 查询）：宽松/notice 5 仓库（is-consulting/moddingSuite=MIT, RemiGC→KoutouQC/MIT, ozkriff/zoc=Apache-2.0, dninemfive/ndf-parse-csharp=MIT(归档), Ulibos/tree-sitter-ndf=MIT）；copyleft 4（dreamfarer/WARNO-DATA=GPL-3.0(归档), ev1313/wgrd-cons-tools=AGPL-3.0, wgrd-cons-parsers=AGPL-3.0, mathieujaumain/IrisZoomDataAPI=LGPL-3.0）；未检测或未声明 5（ResidentMario/wargame、ResidentMario/wargame-data、TK3600/Wargame-Red-Dragon-modding-wiki、NORTHTOWERiota/Wargame-RedDragon-Chinese-Localisation 未检测到；BlackTeaRemos/WGRD-Mod-Toolkit=NOASSERTION）。另在 `SOURCES_AND_THANKS` 已写的 WRG-Patcher=Apache-2.0、WGRD-Mod-Manager=GPL-3.0、rd_mod/armory 等未检测到许可。报告为每个仓库给出建议：copyleft/未知/未声明只链接引用、不复制代码或长段原文，宽松许可也优先自行重述+短引并保留署名。
- 引文风险扫描（启发式）：375 个 MD 共 2,223 行 blockquote；**含 http URL 的 blockquote 0 行**；长度 >400 字符 58 行；最长样本是内部勘误/统计口径/交叉链接（如 TUICursorDefinition L7 788 字符 lead_errata），未见外部原文整段。153 个 MD 命中“摘自/原文/摘录”等标记词——只是提示，尚需逐条阅读确认是否过度引用；本轮未做。
- 未做/下一轮：所有 223 URL 的在线可达性检查（报告明确标注未检查）；对 153 个标记文件抽查外部引文，发现过度引用的改写为自写摘要+链接；继续检查旧提交残留。
- 远程复核（发布前）：main 仍 `8eceb8a41b3445b45a5ea4d9febc623101f299b3`；tree 1,075 paths，rawMatches 0，深档 375 MD / 375 JSON。旧提交 `8fc421c` 经 contents API 仍能读到 `data/editor/localisation_tc.json` 612,765 B（本轮再次确认）；未授权仍不删库/改私有。
- 发布：本地提交 `bb142e7`；`git push` 因 `github.com:443` 网络失败，改用 GitHub Git Data API（blob/tree/commit/PATCH ref）创建等价提交 **`3d2ee2caf9b049e6c27952cd137e519f690c8c34`** 并更新 main。发布后远程 tree 1,078 paths，rawMatches 0，`docs/EXTERNAL_SOURCES_AUDIT.md` 与 `core/audit_external_sources.py` 均在；旧提交仍可读。

## 2026-12-22 19:30 · 第 4 轮：引文标记复核、外部原文改写、URL 可达性抽样

- 引文标记口径修正：`audit_external_sources.py` 原把 “直接引用” 算引文标记，211 次命中的其实是对象图引用（不是引文）。去掉该词、只保留 `原文：/原文:/原文如下/引用原文/摘录/摘自/quote:` 后，标记文件从 153 → **22**（改写前）。
- 逐条阅读 **11 处**显式“原文：”引用（涉及 9 个 MD：TCriticalEffect_LoseFuel、TFlareModuleDescriptor_MW、TInflammableModuleDescriptor、TModernWarfareVisibilityRollRule、TModernWarfareVisibilityRollRuleDescriptor、TSuppressDamagesEffects×2、TTransportableModuleDescriptor×2、TTurretUnitDescriptor、TUniteBehaviourDescriptor），全部改写成**按语义重述**并保留来源说明（Toolkit/ResidentMario/rd_mod/WARNO 字典），不再贴英文原文/blockquote。含义按原句转述，未新增未经证实的结论。
- 改写后再次扫描：`原文：/原文:/引用原文/quote:` **0**；剩 13 个文件含 `摘录`/`摘自`（多为 web_search 摘要标记，2 个“摘自 JSON open_questions”是内部引用），下一步再逐条看是否还有外部原文片段。
- 重新生成 `docs/EXTERNAL_SOURCES_AUDIT.md` / `data/reports/external_sources_audit.json`：blockquote 2,223 → **2,219** 行（删掉 2 处英文 blockquote 共 4 行）；blockquote 含 URL 仍 0、>400 字符 58 行；标记文件 **13** 个。
- URL 可达性抽样（`curl -I -L --max-time 12`，8 并发；19 条 = 类引用最多的前 10 URL + 前 10 域名的首个 URL；结果 `data/reports/external_url_reachability_sample.json`）：**200×8、403×2、404×1、000/超时×8**。404 是 `eugensystems.com/.../Modding_Manual_SteelDivisionNormandy44.pdf`（官方站旧 SD44 手册 PDF）；403/000 可能受站点限制或本机网络（当天 `git push` 也多次 `github.com:443` 连接失败），**不能**据此判永久失效。下一轮：为 404/失效来源找替代链接或标注“已失效（2026-12-22 抽样）”，并复核 13 个剩余摘录文件。

## 2026-12-22 20:00 · 第 5 轮：剩余摘录复核、SD44 手册引用改写、404 链接标注/报告整合

- 逐个检查剩余 13 个 `摘录/摘自` 文件上下文：多数是内部 JSON 摘录（如 `open_questions`）或 web_search 索引提示，不构成外部原文复制；其中 `TSequenceCondition_CmdInDeck.md` L381、`TSequenceGeneratorDescriptor_Wargame.md` L349 仍有 SD44 Modding Manual 的英文概括句（从搜索索引来），已改写为中文“按语义重述”并保留来源说明。`原文：/原文:/引用原文/quote:` 在 375 MD 中仍为 0；仅剩 12 个文件含 `摘录/摘自`（内部/索引提示）。
- 对 404 的 Eugen SD44 manual PDF 做 HEAD 与 GET 复查：均 404（GET 返回体 303 B）。未找到可直接验证的替代官方链接；保持为历史引用并标注“2026-12-22 抽样 404”。没有删除该引用（避免丢失来源线索）。
- `core/audit_external_sources.py` 现在读取 `data/reports/external_url_reachability_sample.json`，把抽样方法/状态分布/全部 19 条 URL/404 提示放进自动生成 `docs/EXTERNAL_SOURCES_AUDIT.md` 与 `data/reports/external_sources_audit.json`（以后重跑不会丢）。重新生成后：blockquotes 2,219 行（含 URL 0、>400 字符 58）、quote-marker files 13 → **12**。
- 本机 `git push` 仍可能受网络限制，继续用 GitHub Git Data API 发布（待下条记录远程 hash）。

## 2026-12-22 20:30 · 第 6 轮：内容清单 / 统计数据来源审计

- 用 GitHub tree API（main `5ad59ac6` 快照）生成 `data/reports/content_inventory.json`、`docs/CONTENT_INVENTORY.md`、脚本 `core/audit_content_inventory.py`。快照：**1,054 个 blob / 57.35 MB**；`truncated=false`。
- 扩展名：`.json` 395（26.39 MB）、`.md` 483（16.34 MB）、`.png` 8（5.80 MB）、`.blend` 1（5.53 MB）、`.csv` 1、`.py` 150、`.html` 7、`.glb` 1、`.js` 1 等。
- 分组：深档 JSON 375 / 20.90 MB、深档 MD 375 / 14.79 MB、旧仓库归档 128 / 11.56 MB、units 统计导出 2 / 4.57 MB、报告 9 / 1.27 MB、其他文档 78 / 1.57 MB、编辑器前端 13 / 0.95 MB、编辑器状态 5 / 0.69 MB、当前 core 61 / 0.64 MB、深档状态 2 / 0.39 MB、根文件 6 / 0.03 MB。
- **按路径/扩展名扫描：`.ndfbin/.dat/.dic/.spk/.orig/.ase2ndfbin`、`data/ndf/`、`data/orig/`、`data/out/`、`data/packs/`、`localisation_tc.json`、`vfs_index.json` 命中 0**。期望只在本地、被 gitignore 的路径清单写入报告。用户裁定允许的统计（units.json/csv、schema_*、ndf_dictionary、schema_audit 等）保留；`data/editor/project.json`、dependencies.json、unit_catalog.json 是从本地 NDF 派生的编辑器状态/统计，不是原始 NDF（报告里如实标明性质与保留理由）。
- 图片/模型 10 个：8 个 png、1 个 blend、1 个 glb，全部属于 `docs/table_editor` 的编辑器截图或 `deprecated/red-dragon-modkit-v3` 旧归档示例；用户已确认截图/用户模型归其所有。报告里逐路径列出。
- 结论：当前公开树中没有游戏原始 NDF/本地化导出/原始数据缓存；统计和深档保留。下一步：继续核对深档中的外部引用/链接，或评估旧仓库归档中的第三方素材标注。

## 2026-12-22 21:00 · 第 7 轮：声明一致性复核 + 刷新代码来源报告

- 对 `README.md`、`SOURCES_AND_THANKS.md`、`THIRD_PARTY_NOTICES.md`、`RELEASE_README.md` 和 docs 非 deep 文档做许可/归属/强声明扫描：未发现“全仓库 MIT”“全部原创”“完全合规”“无版权”等与现状冲突的表述。README 明确原创代码 MIT、深档/统计/第三方不重新许可为 MIT；`THIRD_PARTY_NOTICES` 明确 core/ndf.py 等与 ModdingSuite 的关系及旧仓库归档许可；公开仓库没有 LICENSE 的本地工作区副本并不影响仓库（仓库根有 LICENSE，MIT）。
- 由于第 5/6 轮新增 `audit_external_sources.py`、`audit_content_inventory.py`，`CODE_PROVENANCE_AUDIT` 的 `core/*.py` 总数从 59 变旧；本轮重跑 `core/audit_code_provenance.py` 并刷新 `docs/CODE_PROVENANCE_AUDIT.md` + `data/reports/code_provenance.json`：当前 **core 61 个**，高相似仍 18（≥0.90）+ 1（0.89）；新写/低相似 **42** 个。旧 MIT 仓库继承结论不变。
- 本轮除报告刷新/日志外未改深档内容、未改变归档或统计。下一步：可转入“最终合规报告 + 停止条件检查”的收尾轮次。

## 2026-12-22 21:30 · 第 8 轮：审计汇总报告（草案）

- 生成 `docs/COMPLIANCE_FINAL_REPORT.md`：汇总用户裁定、关键动作（raw NDF/localisation 移除、bootstrap、history rewrite/API 发布）、深档来源统计、代码/第三方许可、外部来源/引文/链接状态、内容清单、未决风险（旧提交残留等）与停止条件状态。
- 汇总数值复核：深档 375/375；`sources` 7,277（唯一 7,025），唯一 URL 223 / 63 域名 / 224 类带 URL / 151 类只内部来源；空来源 0、缺 data 依据 0、MD 漏 URL 0；核心/外部/内容清单报告值见各自 JSON。
- 本轮未修改深档、代码、统计或归档；只新增汇总报告和日志。由于第 6/7 轮仍有报告刷新，**尚未满足“连续两轮无新改动”的停止条件**，自动任务继续（下一次 22:00）。**旧提交 8fc421c 残留仍在，未经用户授权未删库/改私有**。

## 2026-12-22 22:00 · 第 9 轮：静止验证（无新发现）

- 远程 main `a507fa4dec7bf627126cfc89e41ab50df485945c`；1,058 blob；rawlike 0；深档 375 MD / 375 JSON；15 个审计脚本/报告/最终报告均在。
- 报告数值一致：sources 7,277 / 唯一 7,025 / 唯一 URL 223 / 224 类带 URL；空来源 0、缺 data 依据 0、MD 漏 URL 0；外部审计 12 个引文标记文件、2,219 blockquote；代码 61 / 19 高相似 / 42 新写低相似。
- 旧提交 `8fc421c` 仍可通过 contents API 读取 `localisation_tc.json` 612,765 B；未经用户授权仍未删库/改私有。
- **本轮无新发现，除本日志外未改任何内容。** 停止条件检查：这算最终报告之后第 1 个静止轮；下一次 22:30 若复核仍无新问题，将按调度说明写关闭记录并删除本自动任务。

## 2026-12-22 22:30 · 第 10 轮：最终静止验证 + 关闭自动任务

- 复核 main `c52cfafd186542b4a416be5538505f551064f9d8`：1,058 blob；rawlike 0；375 MD / 375 JSON；`compliance_sources`/`code_provenance`/`external_sources_audit`/`content_inventory` 报告均未变；sources 7,277 / 唯一 7,025 / 唯一 URL 223；空来源 0、缺 data 依据 0。
- 旧提交 `8fc421c` 仍可经 contents API 读取旧 `localisation_tc.json`（612,765 B）；用户未授权，仍未删库/改私有。
- **第 9 轮（22:00）与第 10 轮（22:30）连续两轮静止验证：无新发现、无内容修改（仅日志/状态更新）**。停止条件满足：`docs/COMPLIANCE_FINAL_REPORT.md` 更新为最终关闭状态；使用 `schedule_edit` 删除自动任务 `schedule-ae9d2e84-2166-43e0-bc58-971468f946e2`（不再自动复核）。
- 未决事项继续保留：旧 SHA 的残留对象、外部 URL 只抽样、SD44 404、静态相似度审计的边界、法律意见不在范围内。任务停止不代表这些风险已解决。
