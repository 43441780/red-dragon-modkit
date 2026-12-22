# 资料来源与感谢名单（Sources & Thanks）

本仓库（`red-dragon-modkit` v4 alpha：红龙单位表 / 嵌套对象编辑器 / 375 类深度档案）是**非官方社区项目**。
下面按来源类型整理我们查阅过的主要资料。`docs/modules/deep/*.md` 与 `data/modules/deep/*.json` 的每一类
都有自己的 `sources` 字段记录逐条出处；全库共 6,000 余条引用（含仓库内文件、游戏文件哈希、网页与社区源码），这里列主要来源与感谢对象。

## 1. 游戏本体与官方数据（版权归原作者）

- **Wargame: Red Dragon**，Eugen Systems 开发；本项目的对象、类、字段、翻译与所有实验最终都要以正版游戏文件为准。
- 基线数据：Steam 构建 `131544`（`pc\ndf\patchable\gfx\everything.ndfbin`，1,578,004 B，375 类 /
  1,996 属性 / 126,019 对象；SHA-256 `6b829a65…`）；`WarGame3.exe`（30,103,040 B）；安装的繁体中文语言包 `tc`（325 个 `.dic`、11,992 键）。
- 游戏数据、模型、贴图、名称与商标属于 Eugen Systems。**本仓库不含游戏原始 NDF 二进制或本地化原文**；
  编辑器的 `data/ndf/everything.ndfbin` 与 `data/editor/localisation_tc.json` 由使用者在本机运行
  `core/bootstrap_local_data.py` 从自己的游戏提取，生成文件被 `.gitignore` 忽略，不再随仓库分发。
  统计汇总、深档与分析文档的许可状态按各自来源处理（见 §6）。请自备合法购买的游戏副本。

## 2. 开源格式与工具（重要基础）

- **[ModdingSuite](https://github.com/is-consulting/moddingSuite)** — is-consulting / Ian Staples，MIT，Copyright (c) 2021 Ian Staples。
  本项目 NDF（CNDF）容器与值类型解析、edat 容器与写回思路源自其 `NdfbinReader` / `Edata` 实现与格式描述；
  我们对格式做了 Python 重实现与独立验证，**没有获得原作者的隶属或背书**。原 MIT 声明与完整许可见
  `THIRD_PARTY_NOTICES.md`（旧模型包里也保留了一份）。
- **ModdingSuite 的社区分支**：[TK3600/moddingSuite](https://github.com/TK3600/moddingSuite)、
  [RemiGC/moddingSuite](https://github.com/RemiGC/moddingSuite)、[enohka/moddingSuite](https://github.com/enohka/moddingSuite)
  —— 类/字符串搜索、引用检查等交互经验。
- **[wgrd-cons-parsers](https://github.com/ev1313/wgrd-cons-parsers)**、
  **[wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools)**、**[wgrd-modding-suite](https://github.com/ev1313/wgrd-modding-suite)**
  — ev1313，NDF/cons/SPK 的 Python/C++ 解析器与工具（格式交叉核对；不同实现互相印证）。
- **[WGRD-Mod-Toolkit](https://github.com/BlackTeaRemos/WGRD-Mod-Toolkit)**、
  **[WRG-Patcher](https://github.com/BlackTeaRemos/WRG-Patcher)**、
  **[WGRD-Mod-Manager](https://github.com/BlackTeaRemos/WGRD-Mod-Manager)** — BlackTeaRemos 等；
  其公开文档/源码被我们作为 NDF 写入、原生值布局、Mod 分发与运行时加载的对照。仓库历史中曾有只读源码快照（归档在 `deprecated/` 之外的旧快照不在本次发布包内）。
- **[rd_mod](https://github.com/jy19-sherryok/rd_mod)** — jy19-sherryok，中文红龙 Mod 控制器 + 数据编辑器 + 运行时工具；
  是本项目做表格/嵌套编辑器前的重要同类参考（我们没复制其代码；作为能力对照）。
- **[ArmoryTool / pvutov/armory](https://github.com/pvutov/armory)** — pvutov，只读单位隐藏数据查看器（思路参考）。
- 其它社区工具与回放/模拟器：[wargameSimLite](https://github.com/fsblab/wargameSimLite)、
  [wgrd-replay](https://github.com/archpc/wgrd-replay)、[qReplay](https://github.com/ascii78/qReplay)；
  以及 `Airland Dragon` / `BGManager` 等旧模组（存在性/生态参考）。
  完整调研表（2026-12-14，按 GitHub 元数据）见 `docs/COMMUNITY_TOOLS.md`。

## 3. 数据手册、Wiki 与社区帖子

- **[Wargame Internal Values Manual](https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex)**
  与 **[ResidentMario/wargame-data](https://github.com/ResidentMario/wargame-data)** — 内部伤害/值规则与数据集的社区整理。
- **[TK3600's Wargame Red Dragon modding cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)**
  — NDF 过滤轴、类/属性速查、`UnitTypeTokens`/`Filters` 等社区总结。
- **[WARNO Data Dictionary](https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)** — 同引擎后作的数据字典（跨作品术语对照，仅作旁证）。
- **[Wargame RD 官方/社区资料站](https://www.wargame-rd.com/en/rd-gameplay-damage.html)** 与 [Wargame Wiki / Fandom](https://wargame.fandom.com/wiki/Damage)
  — 伤害、装甲与游戏机制解释（与 NDF 实测交叉核对）。
- **Steam 社区指南与讨论**、**Reddit / 贴吧 / 韩文论坛（readonly.wiki 等）** — 零散机制说明与历史经验；
  具体链接很多，逐类记录在深档 `sources` 中。
- **Big Mek 的 component/模型部件 JSON**、社区模型命名统计 — 外观与骨骼命名（负重轮/履带/炮塔等）的旁证；
  引擎侧必须以我们自己的 `WarGame3.exe` 静态分析为准。

## 4. 我们自己的分析与验证（本仓库原创部分）

- `docs/modules/deep/*.md`（375 份）：逐类深度档案；`data/modules/deep/*.json`（375 份）：机器可读的同一内容。
  由 6 个子 Agent + 汇总校验在 2026-12-21 完成，之后有验收勘误（`DEEP_ERRATA.md`）与状态（`DEEP_COVERAGE.md` / `DEEP_FINAL_REPORT.md`）。
- 375/375 类全部到 `needs_user` 终态：其中 268 个确定、105 个推测、2 个不确定；2,869 条测试里 2,868 条 not_run、
  1 条 passed（`TMissileCarriageWeaponInfo` EXP-02）。静态分析不能替代实机；深档中明确标了置信度与未决项。
- NDF 解析/重建、`ndf_build`、`ndf_edit`、`edat_write`、`deep_clone`、表格编辑器、`/unit` 嵌套编辑器、
  本轮的游戏写回导出（`export_game.py`）：本仓库源码；实验记录见 `docs/modules/EXPERIMENT_LOG.md`（EXP-01/EXP-02）。
- `docs/ROAD_WHEEL_TAGS.md`：本轮对负重轮/履带骨骼标签的复核（NDF/EXE/模型三方对照）。
- 编辑器写回首版的范围/限制见 `docs/table_editor/GAME_EXPORT.md`；它仍在试用阶段，请先备份并反馈坏用例。
- 代码来源/许可审计（2026-12-22）：`docs/CODE_PROVENANCE_AUDIT.md`、`data/reports/code_provenance.json`、脚本 `core/audit_code_provenance.py`。`core/` 有 19 个文件与归档的旧 MIT 工具链高相似（18 个 ≥0.90、1 个 0.89），其余为新写/低相似；详见报告。外部项目许可（MIT/AGPL/Apache/GPL/未声明）也在报告中列出，引用它们不等于复制其代码。
- 外部来源/许可分类（2026-12-22）：`docs/EXTERNAL_SOURCES_AUDIT.md`、`data/reports/external_sources_audit.json`、脚本 `core/audit_external_sources.py`。223 个唯一 URL / 63 域名的来源类型、14 个 GitHub 仓库的许可证状态、blockquote 长行与引文标记提示都在里面；copyleft/无许可项目只作为引用来源，不复制代码或长段原文。
- 内容清单/统计数据来源（2026-12-22）：`docs/CONTENT_INVENTORY.md`、`data/reports/content_inventory.json`、`core/audit_content_inventory.py`。远程快照含 1,054 个文件 / 57.35 MB；游戏原始 `.ndfbin/.dat/.dic/.spk/.orig` 与 `data/ndf/`/`localisation_tc.json`/`vfs_index.json` 命中 0。统计导出（units.json/csv 等）按用户裁定保留；`data/editor/project.json` 等为派生工具状态，不是原始游戏文件。

## 5. 感谢名单（Thank you）

- 感谢 **Eugen Systems** 做出 Wargame: Red Dragon，并留下这么庞大、值得逆向的数据结构。
- 感谢 **Ian Staples / is-consulting** 与 **ModdingSuite 的所有贡献者/分支维护者**（TK3600、RemiGC、enohka 等）把 NDF/edat 格式知识开源。
- 感谢 **ev1313**（wgrd-cons-* 系列）、**BlackTeaRemos**（WGRD-Mod-Toolkit / WRG-Patcher / Mod Manager）、
  **jy19-sherryok**（rd_mod）、**pvutov**（ArmoryTool）、**ResidentMario**（内部值手册/wargame-data）、
  **TK3600**（cheat sheets）、**dreamfarer**（WARNO Data Dictionary）、**Big Mek** 及所有公开过红龙格式/机制笔记的玩家。
- 感谢所有在 Steam 指南、Fandom、Reddit、贴吧、QQ 群/论坛里回答过问题、截图、做实验的人——你们的知识是这些文档的地基。
- 感谢 **DSH（DeepSeek Harness）** 的代码/文档/测试工作，以及 **43441780** 与本项目测试者的方向、授权与反馈。
- 也感谢读取、试用、纠错这份档案的你：**这是一份会继续修订的社区档案，不是官方说明书**；发现错误请带对象编号、文件版本和证据来改。

## 6. 许可与免责声明

- 本仓库**原创代码**按 **MIT** 提供（见 `LICENSE`）；第三方内容/格式知识按其各自许可归属（见 `THIRD_PARTY_NOTICES.md`）。
  375 类深档、统计数据、外部引文与游戏衍生内容**不在原创代码的 MIT 授权范围内**；其权利属于各自来源。
  深档的逐类 `sources` 为归属与来源依据，来源完整性和许可的审计与重构仍在进行。
- 不附带任何明示或暗示担保。修改游戏数据前请备份；联机、存档与游戏许可风险由使用者自行承担。
- 若你是权利方并认为本仓库包含不应分发的内容，请通过仓库 issue 联系，我们会尽快处理。
