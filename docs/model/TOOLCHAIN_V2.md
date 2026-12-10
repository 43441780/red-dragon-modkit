# 模型导入/导出工具链 v2

版本：`2.0.0`
定位：Wargame: Red Dragon 本地模型 / 骨骼实验工具包。

本工具包只包含工具、文档和命令行入口，**不包含游戏原始资产**。

## 1. 快速开始

### 列出 mesh

```powershell
python tools\model_io_v2.py list --spk exported\_base_mesh.spk --filter t-80
```

### 导出 OBJ

```powershell
python tools\model_io_v2.py export-obj ^
  --spk exported\_base_mesh.spk ^
  --filter t-80x ^
  --out-file exported\model3d\t80_export.obj
```

v2 导出器使用 `geom.decode_vbuf` + `ibuf.triangles`：

- 支持压缩 VBUF；
- 正确解码 IBUF 的 delta / restart 编码；
- 按 subpart 分组写 OBJ；
- 输出顶点/法线/UV/三角形统计。

### 导入 OBJ

只生成 mesh pack：

```powershell
python tools\model_io_v2.py import-obj ^
  --obj exported\model3d\selfmade_tank.obj ^
  --mesh-pack exported\_base_mesh.spk ^
  --target t-80 ^
  --out-spk exported\_injected.spk
```

同时拼 dat：

```powershell
python tools\model_io_v2.py import-obj ^
  --obj exported\model3d\selfmade_tank.obj ^
  --mesh-pack exported\_base_mesh.spk ^
  --target t-80 ^
  --out-spk exported\_injected.spk ^
  --skeleton-all exported\_skeleton_all.spk ^
  --skeleton-us exported\_skeleton_us.spk ^
  --out-dat exported\_injected.dat
```

`--dry-run` 只解析并校验目标，不写文件。

## 2. 工具分层

```text
model_io_v2.py        统一 list / export-obj / import-obj 入口
bigmek_obj_inject.py  OBJ -> VBUF 注入核心
apoc_inject.py        VBUF 构造工具
geom.py / ibuf.py     顶点/索引解码
lzplus.py             LZ+ 解压
spkmesh.py            SPK 网格包读写
skeleton_lookup.py    骨架表/sk_idx
skeleton_tree.py      骨骼名/父子/矩阵
skeleton_add_block.py 克隆并追加 skeleton block
skeleton_rename_inplace.py 同长度原地改 skeleton 路径
skeleton_custom_block.py   重建骨架 block
mesh_rebind_bone.py   重绑 mesh BlIdx
newpath_install.py    新路径构建/安装/恢复
dat_splice_multi.py   dat 内多个 SPK 条目替换
install_build.py      mesh / NDF 安装与恢复
```

## 3. 文件链路

```text
.dat
  ├─ mesh_all.spk
  │    ├─ Dictionary 路径节点
  │    ├─ MeshMaterial / MultiMaterialMeshes / SingleMaterialMeshes
  │    ├─ IBUF (delta + restart)
  │    └─ VBUF (pos/nrm/uv/BlIdx/BlW)
  ├─ skeleton_all.spk
  ├─ skeleton_us.spk
  └─ NDF / texobject 层
```

skeleton pack 的 header +176 起：

```text
+176 table_offset
+180 table_size
+184 skeleton_count
+188 block_base
+192 block_bytes
```

skeleton block：

```text
+0  version = 1
+4  bone_count
+8  matrix_offset
+12 parent_offset
+16 remap_offset
+20 name_offset
+24 matrix_bytes
+28 parent_bytes
+32 remap_bytes
+36 u16[bone_count] name_lengths
matrix: 3 * 48 bytes / bone
parents/remap: u32 / bone
names: 拼接名称 + 尾部 NUL/对齐
```

## 4. 新路径 + 新骨架流程

```text
1. newpath_install.py build --build-mesh
2. skeleton_add_block.py 克隆/新增 block
3. skeleton_rename_inplace.py 新路径节点 + sk_idx
4. dat_splice_multi.py 拼 mesh + skeleton
5. newpath_install.py install
6. 游戏内确认卡面/部署/运动
7. newpath_install.py restore
```

M1 的 skeleton 路径使用目录压缩：

```text
\m1_abrams
  .ase2ndfbin
```

必须对目录节点做同长度原地改名；不能用重建 dictionary 的方式。

## 5. 验证命令

```powershell
python tools\model_io_v2.py list ...
python tools\model_io_v2.py export-obj ... --json
python tools\model_io_v2.py import-obj ... --dry-run --json
python tools\newpath_install.py status
python tools\newpath_install.py restore
```

## 6. 已知限制

详见 [TECHNICAL_DIFFICULTIES.md](TECHNICAL_DIFFICULTIES.md)。

最重要的三条：

1. 新 skeleton block 克隆可用；任意新增骨骼/重命名骨骼后，mesh 在战斗中的可见性仍不稳定。
2. OBJ 自动绑定目前是刚性绑定到单根骨骼，材质/UV/子部件映射只做最小持有。
3. skeleton dictionary 不能重建，只能同长度原地改名。

## 7. 安全

- 修改游戏文件前备份；
- 安装后必须 `restore`；
- 不把 `exported/` 中游戏原始资产放入发布包；
- 发布包只放工具和文档。

## 8. Rigged 模型导入（实验）

`tools/rig_import.py` 从 rig JSON 写回：

- 多 subpart（按 `face_material`）；
- 每顶点 BlW/BlIdx；
- 材质 `SkinningRemapping` 的 local/global 映射；
- UV/法线；
- 目标路径 skeleton 索引校验。

T-34 high LOD 示例：

```powershell
python tools\rig_import.py ^
  --rig exported\model3d\t34_85\rig.json ^
  --mesh-pack exported\_base_mesh.spk ^
  --target "rda\t-34\t-34.ase2ndfbin" ^
  --out-spk exported\_t34_rig_high.spk ^
  --out-dat exported\_t34_rig_high.dat
```

T-34 路径实际 skeleton 是 `1941`（46 骨）；`rig.json` 已从旧的 `1718`
修正为 `1941`。当前只验证 high LOD 离线构造，mid/low 与游戏实测仍待做。

## 9. 材质读取

`tools/mesh_materials.py` + `tools/ndf.py` 读取 MeshMaterial：

- `MaterialName` / `TechniqueName` / texture slot；
- `SkinningRemapping`：local BlIdx → global skeleton bone；
- 用于 rig 权重写入和材质/subpart 对齐。
