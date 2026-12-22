# v3.0.0 — 模型工具线

发布日期：2026-12-10

## 重点

v3 开始，项目主线从“数据格式读取”转向**模型导入/导出与游戏内落地**。

演示视频：

<https://www.bilibili.com/video/BV1UGCjznEGA/>

## 新增

### Blender → 游戏模型

- `model_tools/blender_rig_export.py`
  - `.blend` 网格/UV/法线/骨骼/Vertex Group 权重导出为 rig JSON。
- `model_tools/rig_import.py`
  - rig JSON → 游戏 SPK；
  - 多 subpart、材质 `SkinningRemapping`、`BlIdx/BlW`、UV/法线；
  - 离线一致性校验。
- `model_tools/rig_uv_fill.py`
  - blockout 模型按目标骨骼均值 UV 临时填色。

### 自制示例坦克

- 示例模型：`examples/t34_custom/`
  - 608 顶点 / 1120 三角 / 47 骨；
  - 22 个负重轮、2 条履带、车体/炮塔/炮管；
  - Blender 源文件、GLB、rig JSON、截图。
- 游戏内：通过 T-80X 新路径在 T-80UK 卡面显示。

### 新路径

- 验证 `newpath_install.py` 完整配方：
  - mesh 新节点；
  - skeleton 同长度 leaf 改名；
  - 11 层 NDF ASCII + UTF-16；
  - texobject 同步。
- 成功案例：T-80U → T-80X。
- 新增失败分析：`docs/model/NEWPATH_T34_ANALYSIS.md`
  （T-34 原卡片新路径崩溃于 `WarGame3+0x146dbe2 / TMeshLifeOwner`）。

### 贴图

- `model_tools/tgv.py`：TGV → DDS 解码。
- `model_tools/texture_flower_test.py`：花纹 TGV 生成/写入/恢复。
- 关键结论：
  - 只改 TGV 不显示；
  - 必须同步 `mesh_all.ppk` textureproxy 条目；
  - TGV + PPK 一起改后红蓝像素迷彩可见。

### 审计

- `model_tools/model_audit.py`
- `model_tools/mesh_materials.py`
- `model_tools/ndf.py`
- `model_tools/edat_write.py`
- `model_tools/p3_new_path.py` 等新路径依赖。

## 示例结果

![T-80UK 显示自制 T-34 模型与红蓝迷彩](https://raw.githubusercontent.com/43441780/red-dragon-modkit/main/docs/model/images/t80uk_redblue.png)

## 已知限制

- T-34/85 原卡片不能直接指向新路径；T-34 有共享 skeleton leaf、
  2-subpart 高模与 LOD/texobject 组合，会在 `TMeshLifeOwner` 崩溃。
- 当前交付使用 T-80UK 卡面承载自制 T-34 模型。
- 红蓝迷彩已验证可见；复杂 UV/材质绑定仍未完全解决。
- 履带/负重轮只验证静态显示，战斗内运动未验证。
- 工具中的 `ROOT`/`GAME` 常量可能仍指向开发机路径，跨机器使用需修改。
- 发布包不包含游戏资产；需要自备正版游戏。

## 发布包

`BigMek_ModelToolchain_v3.0.0.zip` 包含：

- `model_tools/`：模型主线工具；
- `docs/model/`：模型技术档案；
- `examples/t34_custom/`：示例坦克模型；
- `README.md`、`CHANGELOG.md`、`LICENSE`、`THIRD_PARTY_NOTICES.md`。

不包含游戏 `.dat` / `.spk` / 纹理 / 存档。
