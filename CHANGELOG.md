# Changelog

本文件记录 red-dragon-modkit 的可见变更。版本号按仓库发布版本记录；本次
`2.0.0` 是模型/骨骼工具链的第二代工具包，仅覆盖模型导入导出、SPK 网格包、
skeleton、新路径和 dat 安装/恢复，不包含编辑器前端、地图编辑器或完整单位编辑器。

## [2.0.0] - 2026-12-02

### Added

- 新增 `tools/model_io_v2.py` 统一入口：
  - `list` 列出 SPK 内网格；
  - `export-obj` 导出 OBJ；
  - `import-obj` 导入 OBJ，可自动拼 dat；
  - `--json`、`--dry-run`、可指定 skeleton_all/skeleton_us。
- 新增 `tools/build_release_v2.py`：工具包 staging、manifest、zip 和校验。
- 新增 `docs/TOOLCHAIN_V2.md`：v2 工具链、格式、命令和安全流程。
- 新增 `docs/TECHNICAL_DIFFICULTIES.md`：骨骼/蒙皮/矩阵的已知难点。
- 新增 `docs/RELEASE_NOTES_V2.md`：本版发布说明。
- 新增本 `CHANGELOG.md`。

### Fixed

- 修复 OBJ 导出 IBUF 解码：
  - 旧逻辑把 u16 delta / restart 标记当三角形索引；
  - 新逻辑使用 `ibuf.triangles()`，可导出 M1 等 delta 编码网格。
- 修复 `skeleton_add_block.py` 的 skeleton header 字段：
  - 同步 `+188 block_base`；
  - 同步 `+192 block_bytes`。
- 修复 M1 skeleton 路径改名：
  - `skeleton_all` 的目录节点压缩：
    `\m1_abrams` + `.ase2ndfbin`；
  - `newpath_install.py` 增加目录节点同长度改名 fallback。
- 修复 skeleton dictionary 重建导致的“载入中”卡死：
  - 改为 `skeleton_rename_inplace.py` 同长度原地替换。

### Changed

- v2 导出器支持压缩 VBUF，并按 subpart 输出法线/UV/三角形统计。
- v2 导入器把目标子部件 bbox、刚性 BlIdx/BlW 行为显式化，便于排错。
- 发布包改为只包含模型/骨骼相关工具和文档，不包含游戏资产、NDF、profile 或完整 dat。

### Validated

- M1 新路径导出：
  - 2 subparts；
  - 14292 vertices；
  - 11590 triangles。
- 自建 OBJ 导入：
  - 384 vertices / 708 triangles；
  - 目标 mesh 校验通过。
- 新 skeleton block（M1 60 骨克隆）在新路径中可被游戏载入；
- 遭遇战 CMD M1 ABRAMS 卡面正常，单位可部署/可见/移动；
- 发布 zip：`testzip` 通过，解压后 py_compile 通过。

### Known limitations

- 新增骨骼/改名骨骼后，战斗内 mesh 可见性仍不稳定；骨骼名称/顺序/数量、
  mesh BlIdx/BlW、材质 SkinningRemapping 需要进一步同步。
- 骨骼 world/local/inverse bind 三组矩阵语义尚未完全掌握。
- OBJ 自动绑定为刚性单骨，不生成多骨权重。
- skeleton dictionary 不能重建，只能同长度原地改名。
- 工具中的游戏/项目路径常量需要按本机环境修改。

## [0.1.1] - 2026-11-26

### Changed

- 补充 ModdingSuite 来源声明与第三方许可说明。

## [0.1.0] - 2026-11-26

### Added

- 首个公开版本：edat / CNDF NDF / SPK 网格包读取；
- 压缩 VBUF（LZ+/SUBP）解码；
- 模型导出 OBJ + MTL（T-80 / M1A2 实测）；
- 基础 CLI。
