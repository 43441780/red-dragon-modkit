# Changelog

## [3.0.0] - 2026-12-10

### Model pipeline

- Added Blender rig JSON exporter (`blender_rig_export.py`).
- Added rigged model importer (`rig_import.py`) with multi-subpart,
  SkinningRemapping, BlIdx/BlW, UV/normal preservation.
- Added blockout UV fill (`rig_uv_fill.py`).
- Added example user-made T-34 tank (Blender/GLB/rig JSON).
- Added model audit and material reader.
- Added T-80U -> T-80X new-path verification.
- Added T-34 custom model on T-80X / T-80UK card.
- Added TGV/PPK texture pipeline; red-blue pixel camo visible in game.
- Documented T-34 original-card new-path crash (`TMeshLifeOwner`).



本文件记录 red-dragon-modkit 的可见变更。版本号按仓库发布版本记录；本次
`2.0.0` 是模型/骨骼工具链的第二代工具包，仅覆盖模型导入导出、SPK 网格包、
skeleton、新路径和 dat 安装/恢复，不包含编辑器前端、地图编辑器或完整单位编辑器。

## [Unreleased] - 2026-12-04

### Changed

- 项目重组：活跃范围收缩到 **数据读取 + 模型导入导出 + 骨骼**；
- 编辑器、地图、单位/组件、Big Mek 网页端、旧实验工具和文档移动到
  `shelved/`，标记为搁置；
- 新增活跃入口文档：`README.md`、`PROJECT_STATUS.md`、
  `SHELVED_PROJECTS.md`、`tools/README.md`、`docs/README.md`；
- 新增 `tools/model_audit.py` 和 `exported/model_inventory.json`：
  - 统计 LOD/子部件/骨骼路径；
  - 发现 T-34 rig 声明 `skeleton_index=1718`，实际路径为 `1941`（46 骨）；
- 新增 `docs/MODEL_ASSET_AUDIT.md`：模型资产审核、T-34 rig 盲区、路线图；
- 修正 T-34 rig/model 的 `skeleton_index`：1718（37 骨）→ 1941（46 骨，与路径和骨骼名顺序一致）；
  原文件备份在 `shelved/model3d_backups/`；
- 新增 `tools/rig_import.py`：
  - 从 rig JSON 写回多 subpart；
  - 按材质 SkinningRemapping 写 BlIdx/BlW；
  - 保留 UV/法线；
  - T-34 high LOD 离线验证通过（7510 顶点 / 6124 面 / 2 subparts）；
- 新增 `tools/mesh_materials.py`、`tools/ndf.py`、`tools/edat_write.py`；
- T-34 rig 游戏内验证：安装 `_t34_rig_high.dat` 后兵工厂 T-34 卡片正常显示；
  截图 `exported/ui_t34_rig_card.png`，测试后恢复 pristine；
- 自定义几何测试：在 T-34 turret bone 上追加 8 顶点/12 三角方块，游戏卡面
  `exported/ui_t34_custom_card.png` 正常显示，证明新几何确实写入；
- 履带几何测试：追加 384 顶点/768 三角，权重绑到 `chenille_droite/gauche_01`，
  游戏卡面 `exported/ui_t34_tracks_card.png` 显示两条履带；
- 自定义炮塔块测试：追加 8 顶点/12 三角，权重绑到 `tourelle_01`，
  游戏卡面 `exported/ui_t34_armor_card.png` 显示自定义炮塔壳；
- 新增 `tools/blender_rig_export.py`：把用户 `.blend` 的网格/权重/骨骼导出 rig JSON；
- 用户坦克资产导出：608 顶点 / 1120 三角 / 47 骨；离线导入 T-34 单 subpart 测试包
  `exported/_user_tank_single.dat` 验证通过；
- 用户坦克游戏内验证：兵工厂 T-34/85 卡片显示 Blender 自建车体/轮组/履带/炮塔，
  截图 `exported/ui_user_tank_final.png`，测试后恢复 pristine；
- 新增 `tools/rig_uv_fill.py`：按目标骨骼均值 UV 为 blockout 模型临时填 UV；
  `exported/_user_tank_uv.dat` 可显示，但颜色仍偏暗，正式 UV 需 Blender 展开；
- 新增 `tools/tgv.py`、`tools/texture_flower_test.py`：生成 2048 花纹 TGV，
  DXT5_SRGB + 10 mips + ZIPO；已可编码/解码/原地写入并恢复；
- 花纹贴图游戏内未显示（材质/贴图绑定或缓存问题），四份 TGV 已按 MD5 恢复；
- T-34 新路径试验：新增节点/原地改名、mesh+skeleton+NDF+texobject 同步；
  军械库可进，但选 T-34 仍崩在 `TMeshLifeOwner`（WarGame3+0x146dbe2）；
  崩溃弹窗数据已解析并记录在 `docs/NEWPATH_T34_ANALYSIS.md`；
- 2026-12-09 用历史成功的 T-80U→T-80X 配方做对照，选卡同样崩在
  `WarGame3+0x146dbe2`，确认当前 Epic 更新后的游戏版本整体新路径机制失效；
- T-80X 新路径承载 T-34 自制模型：T-80UK 卡面正常显示用户模型，
  截图 `exported/ui_t80x_custom_card.png`；T-34 原卡新路径仍不可用；
- 新增文档 `docs/T80X_CUSTOM_MODEL.md`；
- T-80UK 红蓝像素迷彩：TGV + textureproxy PPK 同步后游戏内可见，
  截图 `exported/ui_t80x_redblue_card_clean2.png`；
- 新增/刷新根目录 `CHANGELOG.md` 的本节。

### Removed / cleaned

- 深度清理 D 盘可重建生成物：
  - `exported/bigmek/packages*`、`variant_*`、旧包缓存；
  - `exported/*.dat` 测试构建、`exported/model3d/*.dat/*.spk`；
  - `exported/_newpath_build/`、`_e2e/`、`launch/`、`crashreports/`；
  - `extract/` 提取缓存；
  - 重复的 Blender 压缩包。
- 清理前 D 盘剩余约 18.6 GB，清理后约 73.7 GB。

### Kept

- `exported/*.orig` 游戏原文件备份；
- `exported/_base_mesh.spk`、`_skeleton_all.spk`、`_skeleton_us.spk`；
- 模型源文件、发布包、活跃工具依赖闭包；
- Blender 解压后的工具目录。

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
