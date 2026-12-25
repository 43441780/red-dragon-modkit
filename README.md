# Wargame: Red Dragon — 单位表 / 嵌套对象编辑器 + 375 类深度档案

> **v4.0.0-alpha（2026-12-22）· 社区试用版 · 非官方**
>
> 这个仓库以前是模型工具线 `red-dragon-modkit`（v3）。本轮按需求把旧模型工具包完整移到
> [`deprecated/red-dragon-modkit-v3/`](deprecated/red-dragon-modkit-v3/) 归档，主线改为：
> **单位表 → 点单位 → `/unit` 嵌套修改 → 导出/写回游戏 NDF**，并随仓库发布 **375 个类的详细参数档案**。

## 先看哪里（不用启动服务）

- 375 类详细档案（人读）：[`docs/modules/deep/`](docs/modules/deep/) — 每类一个 Markdown
- 375 类详细参数（机读）：[`data/modules/deep/`](data/modules/deep/) — 每类一个 JSON
- 总览：[`docs/modules/DEEP_FINAL_REPORT.md`](docs/modules/DEEP_FINAL_REPORT.md) ·
  [`DEEP_COVERAGE.md`](docs/modules/DEEP_COVERAGE.md) · [`DEEP_NEEDS_USER.md`](docs/modules/DEEP_NEEDS_USER.md) · [`DEEP_ERRATA.md`](docs/modules/DEEP_ERRATA.md)
- 编辑器与写回：[`docs/table_editor/UNIT_EDITOR_V2.md`](docs/table_editor/UNIT_EDITOR_V2.md)（全部改动/验证记录） ·
  [`docs/table_editor/GAME_EXPORT.md`](docs/table_editor/GAME_EXPORT.md)（游戏导出/安装的范围、限制、恢复）
- 本轮“负重轮标签在哪”的回答：[`docs/ROAD_WHEEL_TAGS.md`](docs/ROAD_WHEEL_TAGS.md)
- 致谢与资料来源：[`SOURCES_AND_THANKS.md`](SOURCES_AND_THANKS.md)
- 旧模型工具（Blender rig、TGV、T-80X 等）：[`deprecated/red-dragon-modkit-v3/README.md`](deprecated/red-dragon-modkit-v3/README.md)

## 这个版本能做什么

1. **单位表首页（只显示单位表）**：打开 `http://127.0.0.1:8766/` 是 2,204 个可玩单位的列表，
   可按名称/ID/国家/页签/草稿筛选，每页 100 条。没有其它 375 类的表清单了（旧全表编辑器退到隐藏的 `/tables`）。
2. **点单位进入嵌套修改**：点任意单位 → `/unit?ref=unit:<单位名>`。如果该单位不在草稿里，
   会自动从原版 NDF 按需导入（共享模块复用，例如 T-34 + Unit_T34B 只多了 26 个模块）。
3. **`/unit` 嵌套对象编辑器**：左侧面包屑下钻引用，右侧直属属性可编辑；实时单位概览包含
   武器/穿甲/伤害/射速、备弹池、装甲、燃料、乘员；`UnitTypeTokens` 等多选、tc 繁体中文库、
   哈希字段只列原版观察值；`Filters` 四轴中文解码；字段副本一致性提醒（✓/⚠）。
4. **导出到游戏**：`/unit` 对象标题下：
   - **导出游戏补丁**：生成 `data/out/editor_patch/everything.ndfbin` + `NDF_Win.dat` + `apply_report.json`
   - **导出并安装到游戏…**：再写入本机 `Data\WarGame\PC\131544\NDF_Win.dat`，写入前自动备份到 `data/editor/game_backups/`
   - **还原游戏原版…**：优先用 `data/orig` 原版，否则用 `game_backups/` 中与本地基线一致的原版备份；覆盖前自动保存当前文件为 `NDF_Win-before-restore-*.bak`，并校验 SHA-256。命令行：`python core\export_game.py restore`
   - 第一版只支持**原版已有单位/模块对象的属性改动**（数值/字符串/哈希/引用/列表、可追加字符串）。克隆/新建模块或单位、单位 Modules 结构改动、opaque 值改动会**明确报错不写**；详见 GAME_EXPORT 文档。**未用新导出器启动游戏读图；容器通道沿用 EXP-01/02 的实机验证。请先备份。**
5. **保留嵌套浏览图**：`/nesting` 仍可看单位→模块的只读调用图，供玩家查阅。
6. **375 类深档随包**：`docs/modules/deep/*.md`（14.8 MB，375 篇）+ `data/modules/deep/*.json`（21.2 MB，375 份）。
   375 个类的属性、使用率、引用关系、机制结论、实验机会、置信度、来源都在里面；编辑器打开模块时也会读同一份 JSON 显示深档摘要。

## 快速开始

环境：Windows / Python 3.10+；运行时仅用标准库，无需 `pip install`。

**公开仓库不包含游戏原始 NDF / 本地化原文**：首次使用请先从你自己的正版游戏在本地提取
（提取结果写入被 `.gitignore` 忽略的本地文件，不会上传）：

```powershell
python core\bootstrap_local_data.py
# 可选：游戏不在默认路径时显式指定
python core\bootstrap_local_data.py --game "D:\Your\Path\WargameRedDragon"
```

脚本从你的安装中导出 `data/ndf/everything.ndfbin` 和 `data/editor/localisation_tc.json`
（繁体中文 `.dic`，325 个文件）。第一次会索引游戏数据文件，可能需要几十秒。若要从干净备份提取
`NDF_Win.dat`，可加 `--ndf-dat data\orig\NDF_Win_131544.orig`。

```powershell
# 在仓库目录
python core\table_server.py --port 8766
# 浏览器打开 http://127.0.0.1:8766/
```

如果 Windows 没有 `python` 命令，可用你安装的 Python 绝对路径（例如本机开发时使用 DSH 自带 Python）：

```powershell
& "C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe" core\table_server.py --port 8766
```

**游戏目录**：默认是 `D:\Program Files\Epic Games\WargameRedDragon`；不在那里时，启动服务前设置：

```powershell
$env:WARGAME_DIR = "D:\Your\Path\WargameRedDragon"
python core\table_server.py --port 8766
```

**没有原版 `data/orig/NDF_Win_131544.orig` 时**（公开仓库不带这个 24 MB 备份），导出会自动回退到
`%WARGAME_DIR%\Data\WarGame\PC\131544\NDF_Win.dat`，且要求它的 `everything.ndfbin` 与你本地提取的基线逐字节一致；
否则拒绝导出，防止覆盖别的 mod。导出成功但未安装时，可手动把 `data/out/editor_patch/NDF_Win.dat`
复制到 `...\131544\NDF_Win.dat`。恢复：把 `data/editor/game_backups/NDF_Win-*.bak` 拷回，或恢复整份原版游戏文件。

**草稿**：`data/editor/project.json` 是当前草稿，初始只含 T-34 的 206 个模块。打开新单位会把它加入草稿（共享模块复用）。
改乱了可以关掉服务后，用 `data/editor/backups/` 里自己的备份覆盖它；本发布包的初始草稿来自
`data/editor/project.json`（原样）。导出读的始终是当前草稿。

## 已知限制 / 首版范围

- **写回**只支持原版已有单位/模块的属性设置/清除；**克隆对象、新建单位、单位 Modules 结构改动**暂不支持（报错、不写坏文件）。
  原因与类型清单见 [`docs/table_editor/GAME_EXPORT.md`](docs/table_editor/GAME_EXPORT.md)。
- 新导出器通过了 NDF 重解析与 EdatWriter 容器自检，并实测了多种属性；但还没有用新构建启动游戏重读。上一轮
  实机只证明过同一路径的 `ProductionYear`/`TMissileCarriageWeaponInfo.Count`（EXP-01/02）。
- 深档全部是静态分析 + 部分实验的结论：375/375 到 `needs_user`，268 确定 / 105 推测 / 2 不确定；
  2,869 条测试中 2,868 条未运行、1 条 passed。**不是官方文档**，有未决项与可能的错误（见 DEEP_ERRATA / DEEP_NEEDS_USER）。
- 单位名/翻译哈希编辑暂不开放（`NameInMenuToken` 只读；其它哈希仅列原版观察值）。
- 当前草稿是单机单人。同时导入很多单位会让 project.json 变大、首次导入约 3 秒。
- `/tables`（旧全表编辑器）与 `/assemble` 路由仍在，但主入口不再显示；保留给调试/查阅。

## 数据来源与致谢

请看 [`SOURCES_AND_THANKS.md`](SOURCES_AND_THANKS.md)。特别感谢 Eugen Systems 的游戏、**ModdingSuite**（Ian Staples / is-consulting，MIT）、
ev1313 的 wgrd-cons 系列、BlackTeaRemos 的 WGRD-Mod-Toolkit / WRG-Patcher / Mod-Manager、jy19-sherryok 的 rd_mod、
ResidentMario 的内部值手册、TK3600 的 cheat sheets，以及所有公开过红龙格式/机制笔记的社区作者。

## 仓库结构

```text
README.md                   本文件
SOURCES_AND_THANKS.md       资料来源与感谢名单
THIRD_PARTY_NOTICES.md      第三方许可与致谢（ModdingSuite 等）
LICENSE                     MIT
core/                       服务器与 NDF 解析/深档 KB/导出器（Python 标准库）
docs/table_editor/          /unit 页面；GAME_EXPORT.md；UNIT_EDITOR_V2.md
docs/modules/deep/          375 类深档 Markdown
data/modules/deep/          375 类深档 JSON（编辑器知识库）
data/reports/               375 类 schema_reference / schema_classes（校验用）
data/editor/                project.json 草稿、依赖/词典/单位目录
data/ndf/                   本地生成（被 gitignore）；运行 bootstrap_local_data.py 从你的游戏提取
deprecated/red-dragon-modkit-v3/  旧模型工具线完整归档（19.2 MB，原 README/代码/示例）
```

## 验证与测试记录

- 编辑器 v2/v3 的逐步回归：`docs/table_editor/UNIT_EDITOR_V2.md` §1–§11。
- 写回/导出范围与本次实测样例：`docs/table_editor/GAME_EXPORT.md` §3。
- 试验流水：`docs/modules/EXPERIMENT_LOG.md`。
- 本仓库的 `docs/modules/state.json`、`data/editor/meaning_overrides.json`、`data/editor/table_edits.json` 是分析/覆盖状态，**不是游戏安装状态**；不要拿它们判断游戏是否被修改。

## 内容与许可范围（重要）

- **本仓库不含游戏原始 NDF 二进制或本地化原文**；它们由使用者在本机运行 `core/bootstrap_local_data.py` 从自己的游戏提取，
  生成文件被 `.gitignore` 忽略。已删除此前误提交的原始 NDF 与 tc 词条导出（包括旧提交/旧 Release 中的副本）。
- 本项目**原创代码**按 `LICENSE`（MIT）提供；`THIRD_PARTY_NOTICES.md` 保留 ModdingSuite（MIT）等第三方声明。
- 375 类深档与统计数据用于互操作研究；他们来自游戏数据观察、社区资料与我们的分析，**不重新许可为 MIT**。
  每份深档的 `sources` 记录逐条来源，来源完整性与许可的审计仍在进行（见深档与仓库记录），发现问题会重构或替换。
- 游戏截图与用户自制模型由用户提供并确认归其所有；旧仓库归档中其它第三方素材按旧 `THIRD_PARTY_NOTICES.md` / 原仓库声明处理。
- Wargame: Red Dragon 及其数据、模型、名称与商标归 Eugen Systems 所有。本仓库是独立、非官方、非营利的社区互操作研究；
  权利方如认为某些内容不应分发，请通过仓库 issue 联系，我们会配合处理。使用风险自负，修改前请备份。
