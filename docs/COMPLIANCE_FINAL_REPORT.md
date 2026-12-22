# v4 内容合规与来源审计 · 汇总报告

> 日期：2026-12-22 22:30（北京时间）· 项目：`43441780/red-dragon-modkit` v4.0.1-alpha
> 审计轮次：18:00、18:30、19:00、19:30、20:00、20:30、21:00、21:30、22:00、22:30；自动任务 `schedule-ae9d2e84-2166-43e0-bc58-971468f946e2` 已按停止条件关闭（22:00、22:30 连续两轮静止验证无新发现）。
> **本报告是来源/许可簿记与工程审计的汇总，不是法律意见，也不构成“全部合规”的法律保证。**

## 1. 用户裁定（本轮依据）

1. 公开仓库不能包含游戏源文件；**统计数据不在此例**；游戏截图和用户模型归用户，没问题。
2. 原始 NDF / 本地化导出先从公开仓库删除，只保留工具；这些数据由用户本地从自己的游戏重新导出。
3. 375 类深档是项目特色，**必须保留**，并确保来源列表完整。
4. 其他内容按规则处理：不合规内容尽量用合规方法重构或替换。

## 2. 已完成的关键动作

| 项 | 状态 | 证据 |
|---|---|---|
| 公开 main 移除 `data/ndf/everything.ndfbin`、`data/editor/localisation_tc.json` | ✅ | 远程树原始文件/路径扫描 0 命中；`data/ndf/` 等加入 `.gitignore` |
| 本地重新提取工具 | ✅ | `core/bootstrap_local_data.py`：从用户自己的游戏生成 `data/ndf/everything.ndfbin` 与 `data/editor/localisation_tc.json`；支持 `--game`/`WARGAME_DIR`/`--ndf-dat`/`--force`；生成文件被忽略，不入库 |
| 重写包含原始数据的公开提交/旧 Release | ✅（有一项残留，见 §6） | 新 clean 历史的根为 v4.0.1-alpha；旧 `v4.0.0-alpha` tag/release 已删除；旧 SHA `8fc421c` 的对象仍待 GitHub 回收 |
| 统计/派生数据保留与来源分类 | ✅ | `docs/CONTENT_INVENTORY.md` + `data/reports/content_inventory.json`；原始 `.ndfbin/.dat/.dic/.spk/.orig` 命中 0 |
| 深档 375 类保留 + 逐类来源 | ✅（静态口径） | 375 MD + 375 JSON；`docs/modules/DEEP_SOURCES_INDEX.md` + `data/reports/compliance_sources.json` |
| 代码来源与许可声明 | ✅（静态相似度范围） | `docs/CODE_PROVENANCE_AUDIT.md` + `data/reports/code_provenance.json`；`THIRD_PARTY_NOTICES.md` 更新 |
| 外部来源分类与引文处理 | ✅（样本/标记口径） | `docs/EXTERNAL_SOURCES_AUDIT.md` + `data/reports/external_sources_audit.json`；`data/reports/external_url_reachability_sample.json` |
| 统计/数据清单 | ✅ | `docs/CONTENT_INVENTORY.md`：1,054 个 blob / 57.35 MB（20:30 快照；本报告提交前远程 1,057 blob，新增本报告后 +1） |
| 自动任务 | ✅ | 18:00 起每 30 分钟共 10 轮；22:00/22:30 连续两轮静止验证无新发现，22:30 按停止条件删除；日志 `docs/COMPLIANCE_AUDIT_LOG.md` |

## 3. 深档来源审计结果（最高优先）

- 375 / 375 个 JSON 与 MD 均在；`sources` 共 **7,277 条**（唯一来源文本 **7,025**）。
- 外部 URL：**223 个唯一 URL / 63 个域名**，224 个类有外部 URL，151 个类仅有内部来源（`data/`、`docs/`、`archive/`、`core/`；不是空来源）。
- **空来源 0；缺明确 data 依据 0；MD 缺来源/证据标题 0；MD 漏列 JSON URL 0**。
- 第 1 轮补了 8 个类的 data 依据（取自各自 `evidence[0]`，未编造）；同步了 28 个 MD 漏列的 URL。第 4/5 轮将 13 处外部英文引述（9+2 个文件）改写为“按语义重述 + 来源”；显式 `原文：/原文:/引用原文/quote:` 现为 **0**，剩 12 个文件含 `摘录/摘自`（内部 JSON 或 web_search 索引提示）。
- 来源详情：`docs/modules/DEEP_SOURCES_INDEX.md`；逐类 `sources` 原文仍保留在各 `data/modules/deep/*.json`。
- **限制**：外部 URL 未逐条验证许可/全文；`sources` 完整 ≠ 每条引用都已获得权利方许可。深档是 `needs_user` 静态结论（268 确定 / 105 推测 / 2 不确定；2,869 条测试中 2,868 未运行、1 passed），不是官方资料。

## 4. 代码 / 第三方许可

- `core/*.py` 61 个；与归档旧 MIT 仓库的 90 个 `.py` 做 difflib 相似度：**≥0.90 18 个、0.89 1 个、其余 42 个新写/低相似**。
  - 19 个高相似文件属旧 `red-dragon-modkit` v3 的 MIT 代码（也包含基于 ModdingSuite 的 NDF/edat 格式实现）；根 `LICENSE` 与旧归档 `LICENSE` 同为 MIT，旧 `THIRD_PARTY_NOTICES` 保留。
  - `core/ndf.py` / `edat.py` 等文件头及 `THIRD_PARTY_NOTICES` 明确提到 ModdingSuite（MIT，Copyright (c) 2021 Ian Staples），其完整 MIT 文本已保留。
  - `THIRD_PARTY_NOTICES` 明确 **MIT 只覆盖软件代码**；深档/统计/游戏衍生内容/第三方引文不重新许可为 MIT；v3 runtime dependencies 仅属归档模型工具，新 v4 编辑器只用标准库。
- GitHub API 复核（2026-12-22）：宽松/notice 5 仓库、copyleft 4 仓库、未检测到或 NOASSERTION 5 仓库。ev1313/wgrd-cons-parsers 与 wgrd-cons-tools 为 **AGPL-3.0**；BlackTeaRemos WRG-Patcher 为 Apache-2.0、WGRD-Mod-Manager 为 GPL-3.0；dreamfarer/WARNO-DATA 为 GPL-3.0（归档）；ResidentMario/wargame、wargame-data、TK3600 Wiki、WGRD-Mod-Toolkit(NOASSERTION) 等无明确可复用许可。
- 对 `core/*.py` 的第三方项目名标记仅命中 `moddingSuite` 与 `ResidentMario`；未发现 AGPL/GPL 直接复制的字符串痕迹。**这不能证明新文件绝无复制外部代码**；未对 `ev1313` 等外部仓库源码做逐行比对，也未对归档里的全部素材逐文件核对。下一步如发现直接复制 AGPL/GPL 代码，应独立重写/替换或按许可处理。

## 5. 外部来源、引文与链接状态

- 223 个 URL 按 9 类域名组划分（Steam 62、GitHub 36、wiki 28、论坛等 23、中文论坛 17、官方 8 等）；14 个 GitHub 仓库许可证表见 `docs/EXTERNAL_SOURCES_AUDIT.md`。规则：copyleft/未知/未声明只链接引用，不复制代码或长段原文；宽松许可也优先自行重述+短引。
- 引文：2,219 行 blockquote（含 URL 0 行，>400 字符 58 行；抽查最长为内部勘误/口径/交叉链接）；12 个 MD 含 `摘录/摘自` 提示。已改写所有显式外部原文引述（13 处）。
- URL 可达性抽样 19 条（非全量）：200×8、403×2、404×1、000/超时×8。**404**：`eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf`（SD44 官方手册；HEAD/GET 均 404，已在自动报告中标注，未找到可验证替代链接）；403/000 可能只是站点限制或当天网络故障，不等于永久失效。
- 未做：223 个 URL 的全量在线复核、逐 URL 许可确认、所有 `摘录` 文件的全文比对。

## 6. 未决 / 必须由用户决定的风险

1. **旧提交残留**：旧 SHA `8fc421c934e3fac54efc679dde25bc27c67beddf` 仍可通过 GitHub contents API 读到旧 `data/editor/localisation_tc.json`（612,765 B）及旧 `data/ndf/everything.ndfbin`（1,578,004 B）。GitHub 尚未回收 unreachable objects。
   - 修复选项：**授权删除并重建仓库**、联系 GitHub Support 清理旧对象、或暂时将仓库设为 private。未经用户明确同意没有做这三件事。
   - 当前 main 的 tree 已无这些文件；问题只在旧对象/旧 SHA。
2. **许可判断不是法律意见**：深档为社区逆向/静态分析；保留深档是用户裁定，但第三方内容（尤其无许可项目/Steam 指南/论坛）的个别句子/数据仍可能受版权约束。已改写显式外部原文引述，但未逐字/逐来源取得许可。
3. **`data/editor/project.json` 等派生状态**：是从本地 NDF 导入的 T-34 草稿/统计汇总，不是原始 NDF；按“其他暂时维持现状”保留。如用户认为应删除/替换，可改为首次打开时本地重新导入。
4. **旧仓库归档**：MIT 代码/文档保留；截图/用户模型由用户确认归其所有，清单见 `docs/CONTENT_INVENTORY.md`；其他归档素材未做逐项法律核验。
5. 原始 NDF/本地化不再公开后，**新用户必须先运行 `python core/bootstrap_local_data.py`** 才能使用完整编辑器/导出；这是预期的本地化设计。

## 7. 相关文件索引

- 审计规范与日志：[COMPLIANCE_AUDIT.md](COMPLIANCE_AUDIT.md) · [COMPLIANCE_AUDIT_LOG.md](COMPLIANCE_AUDIT_LOG.md)
- 深档来源：[DEEP_SOURCES_INDEX.md](modules/DEEP_SOURCES_INDEX.md) · 机读 `../data/reports/compliance_sources.json`
- 代码来源：[CODE_PROVENANCE_AUDIT.md](CODE_PROVENANCE_AUDIT.md) · 机读 `../data/reports/code_provenance.json`
- 外部来源/许可：[EXTERNAL_SOURCES_AUDIT.md](EXTERNAL_SOURCES_AUDIT.md) · 机读 `../data/reports/external_sources_audit.json` · `../data/reports/external_url_reachability_sample.json`
- 内容清单：[CONTENT_INVENTORY.md](CONTENT_INVENTORY.md) · 机读 `../data/reports/content_inventory.json`
- 许可：[LICENSE](../LICENSE) · [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) · [SOURCES_AND_THANKS.md](../SOURCES_AND_THANKS.md)

## 8. 停止条件与关闭状态

- 审计清单的原始数据、代码许可、统计/派生数据、旧仓库归档、外部来源、残留风险六类均已检查或记录（见上行）。
- 第 8 轮产出本汇总报告；**第 9 轮（22:00）与第 10 轮（22:30）连续两轮为静止验证：无新发现、无内容修改（仅追加日志/状态）**。
- **停止条件满足**：自动任务 `schedule-ae9d2e84-2166-43e0-bc58-971468f946e2` 已于 22:30 通过 `schedule_edit` 删除；不再自动巡检。
- 未决风险照原样保留：旧提交 `8fc421c` 的旧文件（`localisation_tc.json` 612,765 B、`everything.ndfbin` 1,578,004 B）仍可能经 GitHub API/raw 读取，等待用户决定删库重建/转私有/联系 GitHub Support；外部 URL 仅抽样、SD44 手册 404、代码审计为静态相似度、深档非法律意见。**任务停止不改变这些未决项，也不代表法律担保。**
