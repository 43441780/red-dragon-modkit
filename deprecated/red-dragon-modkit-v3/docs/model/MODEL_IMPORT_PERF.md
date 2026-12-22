# 模型导入工具性能基准

> 由 `tools/model_import_bench.py` 生成；只读解析，无游戏补丁安装。

## 优化项

- `bigmek_assets.find_mesh`：缓存 mesh 小写路径索引，避免每次遍历 5,591 条路径；
- `bigmek_assets.skeleton_info`：缓存 skeleton dictionary（路径→骨骼块），避免重复解析。

## 结果

| 阶段 | 优化后 (ms) | 说明 |
|---|---:|---|
| `mesh_pack_load` | 343.8 | 5591 meshes |
| `find_mesh_x100` | 35.0 | cached lower-path index |
| `skeleton_info_x5` | 68.1 | cached skeleton dictionary |
| `game_model_audit_t80` | 5639.3 | 7970 verts / 6343 tris |
| `obj_inject_t80u_high_body` | 518.1 | 448 verts / 852 tris |

## 对比

| 项目 | 优化前 | 优化后 | 提升 |
|---|---:|---:|---:|
| `find_mesh` ×100 | 70.0 ms | 35.0 ms | 2.0x |
| `skeleton_info` ×5 | 246.0 ms | 68.1 ms | 3.6x |

## 结论

- 解析/查找路径已有可测提升；游戏包读写仍是主要耗时；
- 下一步可优化 `dat_splice` 多份临时大文件、以及 LOD 链式注入的重复 pack 读取。



## 2026-12-02 阶段 3：任意 OBJ / 新路径工具基准

- 全新路径 `newpath_install.py build --build-mesh`：27.64 s
  - 其中包含 11 层 NDF ASCII+wide 补丁、skeleton 双包、mesh 节点、texobject；
- `bigmek_obj_inject` 任意 OBJ body 注入：约 518 ms
  - 优化前约 6275 ms；
  - 提速来自 `lzplus.shared()` 进程级解码器复用与 `BIGMEK_FAST_VERIFY`；
- 回归：任意 OBJ 与新路径模型均已游戏内显示。
