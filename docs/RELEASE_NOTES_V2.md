# v2.0.0 工具发布说明

日期：2026-12-02
类型：本地模型/骨骼工具包（不含游戏资产）

## 1. 本版新增

### 统一导入/导出 CLI

`tools/model_io_v2.py`：

```powershell
python tools\model_io_v2.py list --spk <mesh.spk>
python tools\model_io_v2.py export-obj --spk <mesh.spk> --filter <path> --out-file <obj>
python tools\model_io_v2.py import-obj --obj <obj> --mesh-pack <mesh.spk> --target <path> --out-spk <spk>
```

特性：

- 修正 IBUF delta/restart 解码，不再直接把 u16 当三角形索引；
- 统一 JSON 输出；
- `--dry-run` 校验；
- import 可自动拼 dat，并允许指定 skeleton_all / skeleton_us。

### 新路径 / 骨骼工具

- `newpath_install.py`：M1 skeleton 目录节点压缩 fallback；
- `skeleton_add_block.py`：修复 header +188 block base / +192 block bytes；
- `skeleton_rename_inplace.py`：同长度原地改 skeleton 路径 + sk_idx；
- `skeleton_custom_block.py`：重建 skeleton block（实验性）；
- `mesh_rebind_bone.py`：mesh BlIdx 重绑（实验性）。

### 文档

- `docs/TOOLCHAIN_V2.md`
- `docs/TECHNICAL_DIFFICULTIES.md`
- `docs/MODELING_GUIDE.md` 第 12 章
- `docs/AUTO_OBJ_IMPORT_LOG.md`

## 2. 已验证

- 新 skeleton block（M1 60 骨克隆）在新路径中可被游戏载入；
- 遭遇战 CMD M1 ABRAMS 卡面正常；
- 单位可部署、可见、可移动；
- v2 OBJ 导出 M1 新路径：2 subparts / 14292 verts / 11590 tris；
- v2 import dry-run 可正确识别目标 mesh 和 bbox。

## 3. 已知限制

- 任意新增骨骼/改名骨骼后，mesh 在战斗中的可见性仍不稳定；
- 骨骼 3 组矩阵语义尚未完全掌握；
- OBJ 自动绑定是刚性单骨，不生成多骨权重；
- skeleton dictionary 不能重建，只能同长度原地改名；
- 工具包含本地绝对路径常量，使用前按环境调整。

## 4. 安装/恢复

```powershell
python tools\newpath_install.py status
python tools\newpath_install.py install
python tools\newpath_install.py restore
```

发布包不包含游戏文件。任何安装后必须恢复并校验 pristine。

## 5. 包内容

见 `manifest.json` 的 `files` 列表和校验和。

本工具包面向本地研究与 Mod 工作流，不包含 Wargame: Red Dragon 原始资产。
