# red-dragon-modkit

**Wargame: Red Dragon 模型工具线 / Wargame: Red Dragon model toolchain**

> ## ⚠️ 项目声明
>
> - 本项目由 **DSH（DeepSeek Harness，AI 编码代理）** 主导制作；代码、文档、格式逆向与测试大部分由 DSH 完成。
> - 作者本人对代码不熟悉，只负责任务方向、授权、测试反馈与验收；不能对代码质量做技术担保。
> - 项目仍在完善中，存在 BUG、未验证功能与错误结论；请以“实验性工具”使用，**修改游戏文件前务必备份**。
> - 本项目按 **MIT** 协议、以“现状”提供，不附带担保。
> - 不包含任何游戏代码或游戏素材；使用前请自备合法购买的游戏副本。

## 演示

B 站演示视频：

<https://www.bilibili.com/video/BV1UGCjznEGA/>

演示内容：自制 T-34 模型导入游戏 → 通过 T-80X 新路径加载 → T-80UK 卡面显示 → 红蓝像素迷彩。

![T-80UK 显示自制 T-34 模型与红蓝像素迷彩](docs/model/images/t80uk_redblue.png)

## 当前重点：模型方向

v3 起，仓库主线从“数据格式读取”转向**模型导入/导出与游戏内落地**：

- Blender 模型 → rig JSON → 游戏 SPK/dat；
- 骨骼顶点组导出、权重重映射、多子部件；
- T-34 高模/履带/负重轮/炮塔测试；
- 新路径导入（T-80U → T-80X）；
- 贴图 TGV 编解码与 textureproxy PPK 同步；
- 模型审计与游戏测试记录。

旧的数据读取/NDF/OBJ 导出代码保留在 `rdmodkit/`，作为底层基础库继续使用。

## v3.0.0 更新内容

### 1. Blender 自制模型链路

- 新增 `blender_rig_export.py`：
  - 从 `.blend` 导出网格、UV、法线、骨骼层级、Vertex Group 权重；
  - 跳过 Ground/Light/Camera；
  - 支持 bbox 拟合到目标模型。
- 新增 `rig_import.py`：
  - 把 rig JSON 写入游戏 mesh；
  - 保留多子部件、UV、法线；
  - 按目标材质 `SkinningRemapping` 写 `BlIdx/BlW`；
  - 输出 SPK/dat 并验证。
- 新增 `rig_uv_fill.py`：
  - blockout 模型按目标骨骼临时填 UV。
- 示例 T-34：
  - 608 顶点 / 1120 三角 / 47 骨；
  - 22 个负重轮、2 条履带、车体/炮塔/炮管；
  - 游戏内 T-80UK 卡面正常显示。

### 2. 新路径

- 验证并复用 `newpath_install.py` 的完整配方：
  - mesh_all.spk 新节点；
  - skeleton_all/us 同长度 leaf 改名；
  - 多层 NDF ASCII + UTF-16 wide；
  - texobject 同步。
- 成功案例：T-80U → T-80X，T-80UK 卡面显示 LAV-25 或自制 T-34 模型。
- 记录 T-34 原卡片直接新路径失败的完整崩溃数据
  （`WarGame3+0x146dbe2 / TMeshLifeOwner`）。

### 3. 贴图

- 新增 `tgv.py`：TGV ↔ DDS 解码。
- 新增 `texture_flower_test.py`：
  - 生成花纹 TGV；
  - 原地写入游戏 dat；
  - 支持恢复。
- 关键发现：
  - 只改 TGV 不够；
  - 必须同步 `mesh_all.ppk` 的 textureproxy 条目；
  - 两者一起修改后，红蓝像素迷彩在游戏内可见。

### 4. 工具与审计

- 新增 `model_audit.py`：扫描 mesh/skeleton/rig，检查索引、LOD、骨骼引用。
- 新增 `mesh_materials.py`、`ndf.py`、`edat_write.py`。
- 补充 `p3_new_path.py`、`dict_insert.py`、`check_pack_invariants.py`、
  `ndf_patch_wide.py` 等新路径依赖。
- 新增技术档案：
  - `docs/model/MODEL_ASSET_AUDIT.md`
  - `docs/model/T80X_CUSTOM_MODEL.md`
  - `docs/model/NEWPATH_T34_ANALYSIS.md`
  - `docs/model/MODEL_FORMAT_REFERENCE.md`
  - `docs/model/TOOLCHAIN_V2.md`

### 5. 示例模型

仓库包含作者自己的示例方块坦克（可编辑 Blender 源文件与导出）：

```text
examples/t34_custom/
  user_tank_rigged.blend
  user_tank_rigged.glb
  rig_user_export.json
  rig_user_t80x.json
  redblue_camo_preview.png
  t80uk_redblue.png
  README.md
```

这不是原版 T-34 资产，而是用户自建的低模；仅用于展示模型链路。

## 快速开始

### 环境

- Windows
- Python 3.10+
- Wargame: Red Dragon（需要自备合法副本）
- 安装依赖：

```bash
python -m pip install -r requirements.txt
```

### 1. 查看游戏数据

```bash
python -m rdmodkit --game "D:\Program Files\Epic Games\WargameRedDragon" game-info
```

### 2. 导出游戏模型

```bash
python -m rdmodkit export-model "C:\...\ZZ_1.dat" "urss\t-80\t-80.ase2ndfbin" -o t80.obj
```

### 3. Blender 模型导入（模型主线）

```bat
python model_tools\blender_rig_export.py ^
  --out assets\rig.json ^
  --fit-json assets\target_rig.json ^
  --skeleton-index 1941
```

> 该脚本需要在 Blender 后台运行，示例：

```bat
blender.exe -b my_tank.blend --python model_tools\blender_rig_export.py -- ^
  --out exported\rig.json ^
  --fit-json exported\target_rig.json
```

写入游戏模型：

```bat
python model_tools\rig_import.py ^
  --rig exported\rig.json ^
  --mesh-pack exported\_base_mesh.spk ^
  --target "rda\t-34\t-34.ase2ndfbin" ^
  --out-spk exported\_custom.spk ^
  --out-dat exported\_custom.dat
```

### 4. 新路径

```bat
python model_tools\newpath_install.py status
python model_tools\newpath_install.py build --build-mesh ...
python model_tools\newpath_install.py install --tag ...
python model_tools\newpath_install.py restore --tag ...
```

具体参数见 `docs/model/T80X_CUSTOM_MODEL.md`。

### 5. 贴图

```bat
python model_tools\texture_flower_test.py patch
python model_tools\texture_flower_test.py restore
```

注意：只改 TGV 不够，需要同步 PPK；详见技术档案。

## 已知限制

- **T-34/85 原卡片不能直接指向新路径**：
  - 选中 T-34 卡会崩在 `TMeshLifeOwner`；
  - 当前交付使用 T-80UK 卡面承载自制 T-34 模型。
- 红蓝迷彩已验证可见；更复杂的 UV 展开/材质仍需继续。
- 履带/负重轮目前验证静态显示，战斗内运动未验证。
- 工具中的路径常量可能仍指向开发机工作区，公开使用前需要修改 `ROOT` / 游戏路径。
- 模型工具为实验性脚本，未做完整安装器/跨机器自动配置。

## 文档

- `docs/model/T80X_CUSTOM_MODEL.md`：T-80X 新路径 + 自制 T-34 模型
- `docs/model/NEWPATH_T34_ANALYSIS.md`：T-34 新路径失败分析与崩溃数据
- `docs/model/MODEL_ASSET_AUDIT.md`：模型资产审计
- `docs/model/MODEL_FORMAT_REFERENCE.md`：SPK/材质/顶点格式
- `docs/model/TOOLCHAIN_V2.md`：工具链使用
- 旧格式文档：`docs/FORMATS.md`、`docs/HOW_WE_UNPACKED.md`、`docs/EXPORT_IMPORT.md`

## 目录结构

```text
rdmodkit/           底层数据/格式库（edat/NDF/SPK/OBJ）
model_tools/        模型主线的实验工具脚本
docs/model/         模型技术档案与游戏测试记录
examples/t34_custom/ 作者示例坦克模型
tests/              基础 smoke test
```

## 来源与致谢

本项目基于/移植自 MIT 开源项目
[ModdingSuite](https://github.com/is-consulting/moddingSuite)
（Copyright (c) 2021 Ian Staples）的 NDF/edat 格式实现与格式描述。
本仓库是非官方 Python 重实现，未获原作者背书；完整声明见
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

Wargame: Red Dragon 是 Eugen Systems 的商标；本项目与 Eugen Systems 无隶属关系。

## License

MIT，见 [LICENSE](LICENSE)。

## English summary

A Wargame: Red Dragon model toolkit focused on Blender → game model import,
skeleton/weight remapping, new model paths, and TGV/PPK textures. It includes
experimental tools, technical notes, and a user-made example tank. No game
assets are included. Based on the MIT-licensed ModdingSuite format research.
