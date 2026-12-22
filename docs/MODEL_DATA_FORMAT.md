# Wargame 模型数据格式（已验证部分）

> 解析对象：Wargame: Red Dragon 的 `mesh_all.spk` / `skeleton_all.spk` / 单位模型 `.ase2ndfbin`。
> 工具：[tools/game_model_audit.py](../tools/game_model_audit.py)、[tools/bigmek_assets.py](../tools/bigmek_assets.py)。
> 只读验证：T-80、2S19 Msta-S；未修改游戏文件。

## 1. SPK 容器

`MESH` + `PCPC`，版本 7。头部后是 11 个 section：

| Section | 内容 |
|---|---|
| Dictionary | 网格路径树、包围盒、flags、multi-material 索引、skeleton 索引 |
| VertexTypeNames | 顶点类型名，如 `TVertex_Position..._BlW..._BlIdx...` |
| MeshMaterial | 材质数组：名称、类型、Technique、贴图槽、SkinningRemapping |
| KeyedMeshSubPart / Vectors | 子网格与子网格向量 |
| MultiMaterialMeshes | 每个 mesh 的子网格范围 |
| SingleMaterialMeshes | 每个子网格的材质/IBUF/VBUF 索引 |
| Index1DBufferHeaders / Streams | 索引缓冲 |
| Vertex1DBufferHeaders / Streams | 顶点缓冲 |

## 2. 网格

每个 mesh 记录：

- 路径（如 `assets\3d\units\urss\t-80\t-80.ase2ndfbin`）
- `bbox_min` / `bbox_max`
- `flags`
- `multi_material_index`
- `skeleton_index`

模型空间坐标：
- X = 车体前后
- Y = 左右
- Z = 上
- 单位与原版 Big Mek 一致，直接用于部件拼装

## 3. 顶点

`VertexTypeNames` 的字段名决定布局，例如：

```text
Position3f_NormalIn01_4ubn_BlW4ubn_BlIdx4ubn_TexCoord0_2f
```

解析结果：

- `position`: float32 × 3，按 bbox 归一化/量化解码
- `normal`: 4 字节压缩，解码为方向
- `uv0`: 2 × uint16 / 1024
- `atlas`: 4 × uint8
- `raw_attrs[16]`: `BlW`，4 × uint8 权重
- `raw_attrs[20]`: `BlIdx`，4 × uint8 局部骨骼索引

实测：
- 每个顶点最多 4 个索引/权重槽；
- 车辆硬表面实际多为 **1 个有效骨骼 + 权重 1.0**（其余槽权重 0）；
- 权重编码 `0..255`，归一化除以 255；
- 权重和 = 1.0（硬表面刚性蒙皮）。

## 4. 蒙皮

1. 顶点 `BlIdx` 是材质局部的骨骼索引；
2. 材质 `SkinningRemapping` 把它映射到 skeleton 全局骨骼；
3. 映射后骨骼名使用骨架命名（`chassis`、`tourelle_01`、`canon_01`、`roue_elev_d1` 等）。

T-80 实测：
- 7,970 顶点全部有骨骼绑定；
- 每个顶点最大 1 个有效骨骼；
- 例：`chassis` 2,495 顶点，`tourelle_01` 1,722 顶点，`axe_canon_02` 266 顶点；
- 车轮/负重轮使用 `roue_elev_*` 骨骼。

2S19 实测：
- 8,211 顶点全部有骨骼绑定；
- `tourelle_01` 1,830 顶点，`chassis` 1,221 顶点，`canon_01` 538 顶点；
- 也是硬表面刚性蒙皮。

## 5. 骨骼

Skeleton block 结构（已由 `skeleton_tree.py` 验证）：

```text
+0   u32 a = 1
+4   u32 bone_count
+8   u32 matrix_offset   // 3 组矩阵: world / local / inverse bind，每组 bone_count × 48 字节
+12  u32 parent_offset   // u32[bone_count]，0xFFFFFFFF = root
+16  u32 remap_offset
+20  u32 name_offset     // 连续名称
+24  u32 reserved
+28  u32 bone_count * 4
+36  u16[bone_count] name lengths
```

实测：
- T-80：49 骨，16 个根骨，最大深度 5；
- 2S19：50 骨，16 个根骨，最大深度 5；
- 根骨包括 `chassis`、`chenille_droite_01`、`chenille_gauche_01`、`roue_elev_d*`、`roue_elev_g*`；
- 炮塔骨：`tourelle_01`、`tourelle_02`；
- 武器骨：`axe_canon_01`、`canon_01`、`fx_tourelle1_tir_01`、`axe_canon_02`、`canon_02`、`fx_tourelle2_tir_01`。

## 6. 材质

材质字段：

- MaterialName
- MaterialType
- TechniqueName
- Textures（槽名 + 贴图路径）
- SkinningRemapping

实测：
- T-80：2 材质，`Standard_1` / `gauche`，同一套 `Standard` Technique；
- 贴图：`TSCCombDS_CombinedDSTexture01.png`、`TSCCombDAS_CombinedDASTexture01.png`；
- remap 长度 = 49（DS 材质）/ 16（DAS 材质），与骨骼子集一致。

## 7. LOD

- 高模：`assets\3d\units\<nation>\<model>\<model>.ase2ndfbin`
- 中模：`...\<model>_MID\..._MID.ase2ndfbin`
- 低模：`...\LODS\..._LOW.ase2ndfbin`
- 三个 LOD 分别保留自己的骨骼/skeleton_index；不能假设高模骨骼引用与低模完全一致。

## 8. 命名与挂点（当前验证）

- 车体骨：`chassis`
- 炮塔骨：`tourelle_XX`（本项目目前观测到 01/02）
- 武器/炮管骨：`canon_XX`、`axe_canon_XX`
- 炮口特效骨：`fx_tourelleX_tir_XX`
- 负重轮：`roue_elev_d*`、`roue_elev_g*`
- 履带：`chenille_droite_XX`、`chenille_gauche_XX`

Big Mek split 后生成的 socket：

- 炮塔环：`turret_ring`，owner `chassis`
- 武器挂点：`weapon_mount`，owner `turret_01`
- 炮口：`muzzle`，owner 炮塔/副炮塔
- 副炮塔：`aux_mount`

## 9. 尚未完成

- 全库 1,830 个带高模单位的统计；
- 轮胎是否固定按 `roue_*` 命名、能否无限追加；
- 履带/负重轮的动画或悬挂骨骼约束；
- 材质 Technique/Shader 参数语义；
- 自建网格写回 `.ase2ndfbin` / SPK 的完整导入器。
