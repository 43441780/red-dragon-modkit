# `/unit` → 游戏文件：导出与安装

> 2026-12-22 首版（v4 alpha）。网页改的是草稿 `data/editor/project.json`；点“导出游戏补丁”或
> “导出并安装到游戏…”才会生成/写入游戏可读的 `NDF_Win.dat`。**先备份，再用；不保证对所有改动都适用。**
>
> **前置**：公开仓库不含游戏原始 NDF/本地化原文。先在本地运行
> `python core\bootstrap_local_data.py`（可加 `--game` / `--ndf-dat`），从你自己的游戏生成
> 被 `.gitignore` 忽略的 `data/ndf/everything.ndfbin` 与 `data/editor/localisation_tc.json`。

## 1. 按钮在哪

打开 `/unit`（由首页单位表点任意单位进入），在对象标题下面：

- **导出游戏补丁**：只生成文件，不改游戏。输出在 `data/out/editor_patch/`：
  - `everything.ndfbin`（改好的 CNDF）
  - `NDF_Win.dat`（用 EdatWriter 包好的可替换容器；找不到原版基准时不生成）
  - `apply_report.json`（改了哪些对象/属性、字节数、SHA-256）
- **导出并安装到游戏…**：在导出成功后再把 `NDF_Win.dat` 复制到本机游戏 `Data\WarGame\PC\131544\NDF_Win.dat`。写入前自动备份当前文件到 `data/editor/game_backups/NDF_Win-YYYYMMDD-HHMMSS.bak`；游戏中无法覆盖时请先退出游戏。安装过程不会启动游戏。
- **还原游戏原版…**：将 `131544\NDF_Win.dat` 还原到原版，**不会乱取“最新备份”**：优先使用 `data/orig/NDF_Win_131544.orig`（或 `_ndfL_131544.orig`）；没有时只在 `data/editor/game_backups/NDF_Win-*.bak` 中选 `everything.ndfbin` 与本地基线 `data/ndf/everything.ndfbin` 逐字节一致的那一份。覆盖前会把当前游戏文件另存为 `data/editor/game_backups/NDF_Win-before-restore-YYYYMMDD-HHMMSS.bak`，覆盖后校验 SHA-256；如果已经是原版则不重写。游戏运行中可能无法覆盖，请先退出游戏。命令行等价：`python core\export_game.py restore [--game <path>]`。

同样的命令行入口：

```powershell
python core\export_game.py export
python core\export_game.py install
python core\export_game.py restore
```

## 2. 怎么把草稿变成可读的 NDF（原理）

`core/export_game.py` 不直接把 project JSON 当原始 NDF 全量重写，而是：

1. 从本地提取的 `data/ndf/everything.ndfbin`（由 `bootstrap_local_data.py` 从你的游戏生成，只读基线）重新 `unit_model.import_unit` 出**基线 project**；
   与当前 `project.json` 比较，只取差异属性。
2. 在原始 NDF 文档里找到对应对象：单位按 `ClassNameForDebug`；模块 ID 的 `_<oid>` 后缀就是对象编号
   （如 `ttypeunitmoduledescriptor_41576` → `#41576`），并校验类名一致。
3. 每个改动对象重新编码成一条对象记录（未改的属性直接搬原字节；改动属性按 NDF 类型重新打包），
   重建 `OBJE` 段；`STRG` 里没有的新文字用 `ndf_build.add_string` 追加。其余 126,019 个对象保持原样。
4. 重解析新 CNDF 校验对象数（126,019）后写出；再用 `edat_write.EdatWriter` 把
   `pc\ndf\patchable\gfx\everything.ndfbin` 换进原版 `NDF_Win.dat`。
   这条“改 NDF → EdatWriter → NDF_Win.dat → 游戏接受”的容器通道已在 EXP-01/EXP-02 实测（`docs/modules/EXPERIMENT_LOG.md`）。

## 3. 首版支持（导出成功会再次解析校验）

- 原版**已有**单位对象上的属性：设置 / 清除（撤销到属性缺省）；
- 原版**已有**模块对象上的属性：设置 / 清除；
- 以下值类型按原字段编码：Bool、Int8/16/32、UInt16/32、Float32/64、LocalisationHash(u64)、
  TableString/TableStringFile（含新字符串）、WideString、ObjectReference（已有模块/原版单位）、
  Vector、TripleInt/EugInt2、EugFloat2、List/MapList/Map（可改长度，如 `UnitTypeTokens`、`EffectsFromTerrain`、`ProductionPrice`）。
- 引用其他**原版已有单位**（`UpgradeRequire` 等 `{"$unit":"..."}` 外部引用，按 NDF `ClassNameForDebug` 查对象）；
- **已实测**的样例（临时副本，随后恢复）：`Factory 9→8`、`HitRollSizeModifier 0.05→0.07`、
  `UnitTypeTokens` 追加 Naval、`MaxDeployableAmount` 缩短 1 项、`_ShortDatabaseName` 改成新串（触发 STRG 追加）、
  `AliasName` WideString、`TTypeUnitModuleDescriptor.Training` 新增属性、`EffectsFromTerrain` 追加引用；
  结果 `everything.ndfbin` 1,578,055 B / 126,019 对象，重解析读回全部新值；`NDF_Win.dat` 7,395,486 B（Factory 单项 7,395,437 B，同 EXP-01）。
  API `POST /api/assemble/export_game` 与 `install_game`（安装到临时假游戏目录）也通过：目标文件等于构建产物，备份等于原版，随后恢复草稿。
- 找不到 `data/orig/NDF_Win_131544.orig` 时，会回退到本机游戏自己的 `NDF_Win.dat`（要求其中的
  `everything.ndfbin` 与本地提取的基线完全相同，否则拒绝以防覆盖别的 mod）。游戏不在默认路径时设环境变量 `WARGAME_DIR`。

## 4. 首版不支持（会明确报错，不会写坏文件）

1. **新克隆/新建的模块或单位**：project 里模块 ID 找不到原版 oid 的（如 `..._copy`、`..._2`）一律拒绝。
   `add_unit_module`、`clone_module`、`clone_unit`、新建单位等结构改动暂不能导出。
2. **单位 Modules 表结构改动**：增删 controller、替换 selector/default/selection 会报“模块表结构改过”。
3. **opaque 值改动**：`DescriptorId`（16 字节未知结构）、Color、Blob 等原样保留不动；若改它们拒绝。
   `TransTableReference` 只按原 TRAN 文本索引处理，不保证语义（NDF 里它实际是 import 槽）。
4. **多人同时编辑/合并**：本项目是本地单人草稿；同时改多处后只支持“当前 project 对原版基线”这一种差异。
5. 还没有用新导出器启动游戏读图验证；容器格式通道沿用 EXP-01/EXP-02 的实测结论，首版请把它当作试用功能并保留备份。

## 5. 每次测试后如何恢复

- 草稿：用 `data/editor/backups/` 中对应备份覆盖 `data/editor/project.json`（本次发布前备份 `project-before-release-20261222.json` 与 v3 前备份字节一致，SHA-256 前 16 位 `c72ebe9fb7907e54`）。
- 游戏：把 `data/editor/game_backups/` 里的 `NDF_Win-*.bak` 复制回 `Data\WarGame\PC\131544\NDF_Win.dat`；或者用 `python core\restore_orig.py --apply`（仅当本机 `data/orig` 有原版备份时）。
- 导出文件可随时删除、重导；它们不改变 NDF 基线。

## 6. 代码/API

- `core/export_game.py`：`export_game(project_path, ndf_path, base_dat, out_dir, install=False, game_dir=None)`；
  错误统一 `ExportError(ValueError)`。
- `core/table_server.py`：`POST /api/assemble/export_game` → 返回报告 JSON；`POST /api/assemble/install_game`
  可带 `{"game_dir":"..."}` 覆盖默认游戏目录。
- 网页：`docs/table_editor/unit.js` 的 `exportGame(install)` 与 `/unit` 对象操作条按钮。
- 相关测试：`docs/table_editor/UNIT_EDITOR_V2.md` §11；exporter 单元/集成脚本可参考本文件 §3 的样例清单。
