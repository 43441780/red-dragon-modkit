# model_tools — 模型主线实验工具

这些脚本来自 v3 的模型导入/导出工作。它们与 `rdmodkit/` 的底层格式库配套使用，
但很多脚本仍带有开发机的绝对路径常量。

## 依赖

```bash
python -m pip install -r requirements.txt
```

- Windows
- Python 3.10+
- 需要本机 Wargame: Red Dragon（正版副本）
- 部分顶点解码依赖游戏 exe + unicorn

## 使用前

1. 备份游戏文件；
2. 检查脚本顶部的 `ROOT` / `GAME` / `PC` 常量，改成你的项目根目录与游戏目录；
3. 模型导入只建议先对**复制出来的测试 dat** 操作。

## 主要入口

| 工具 | 用途 |
|---|---|
| `blender_rig_export.py` | Blender `.blend` → rig JSON（在 Blender 中运行） |
| `rig_import.py` | rig JSON → 游戏 SPK/dat，保留权重/UV/材质 |
| `rig_uv_fill.py` | 按目标骨骼临时填 UV |
| `model_audit.py` | 扫描 mesh/skeleton/rig，检查索引和 LOD |
| `mesh_materials.py` | 读取 SPK 材质、贴图槽、SkinningRemapping |
| `tgv.py` | TGV 贴图 → DDS |
| `texture_flower_test.py` | 花纹 TGV 写入/恢复，演示 dat 贴图替换 |
| `newpath_install.py` | 新模型路径 build/install/restore |
| `p3_new_path.py` | 新路径 mesh 节点生成 |
| `skeleton_add_block.py` | 克隆 skeleton block |
| `skeleton_rename_inplace.py` | 同长度原地改 skeleton leaf |
| `dat_splice_multi.py` | 在 dat 中替换多个 SPK 条目 |
| `edat_write.py` | dat 条目写回 |
| `ndf_patch_wide.py` | NDF ASCII + UTF-16 wide 字符串补丁 |

## 典型流程

### Blender 模型 → rig JSON

在 Blender 后台运行：

```bat
blender.exe -b my_tank.blend --python model_tools\blender_rig_export.py -- ^
  --out exported\rig.json ^
  --fit-json exported\target_rig.json
```

### rig JSON → SPK

```bat
python model_tools\rig_import.py ^
  --rig exported\rig.json ^
  --mesh-pack exported\_base_mesh.spk ^
  --target "rda\t-34\t-34.ase2ndfbin" ^
  --out-spk exported\_custom.spk ^
  --out-dat exported\_custom.dat
```

### 新路径

见 `docs/model/T80X_CUSTOM_MODEL.md`。

### 贴图

见 `docs/model/MODEL_ASSET_AUDIT.md` 的 TGV/PPK 章节。

## 已知限制

- T-34 原卡片新路径仍崩溃（`TMeshLifeOwner`）。
- 红蓝迷彩通过 T-80X/T-80UK 路径验证。
- 脚本不是稳定 SDK；接口可能变化。
- 发布包不包含任何游戏资产。
