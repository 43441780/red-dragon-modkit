# Wargame 模型数据审计

> 由 `tools/game_model_audit.py` 生成；只读解析游戏资产，不修改游戏文件。

## 数据格式

- SPK: `MESH` + `PCPC` 头，Dictionary / MeshMaterial / KeyedMeshSubPart / VBUF / IBUF 分区。
- Mesh: 路径、包围盒、multi-material 索引、skeleton 索引。
- Vertex: VBUF 解码为 position / normal / UV / atlas / raw attrs；
  `raw_attrs[16]` 为 BlW（骨骼权重），`raw_attrs[20]` 为 BlIdx（局部骨骼索引）。
- Skinning: BlIdx 先经材质 `SkinningRemapping` 映射到 skeleton 全局骨骼。
- Skeleton: 骨骼名、父索引、矩阵组（world/local/inverse bind）、skeleton_index。
- Material: MaterialName / MaterialType / TechniqueName / 贴图槽 / SkinningRemapping。
- Socket: Big Mek split 组件把骨骼区分为 chassis/turret/weapon，并输出 turret_ring、weapon_mount 等挂点。

## 已验证模型

| 模型 | 骨骼 | 网格 | 顶点 | 三角面 | 根骨骼 | 炮塔骨 | 武器骨 | 秒 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| assets\3d\units\urss\t-80\t-80.ase2ndfbin | 49 | 2 | 7970 | 6343 | 16 | 2 | 6 | 6.39 |
| assets\3d\units\urss\2s19_mstas\2s19_mstas.ase2ndfbin | 50 | 2 | 8211 | 6656 | 16 | 2 | 6 | 0.27 |

## 每个模型的细节

### `assets\3d\units\urss\t-80\t-80.ase2ndfbin`

- 单位: `Unit_T80` / LOD `high`
- 骨骼: 49，根骨骼 16，最大深度 5
- 根骨骼名: `chassis`, `chenille_droite_01`, `chenille_gauche_01`, `fx_fumee_chenille_d1`, `roue_elev_d2`, `roue_elev_d3`, `roue_elev_d4`, `roue_elev_d5`, `roue_elev_d6`, `roue_elev_d7`, `roue_elev_g2`, `roue_elev_g3`, `roue_elev_g4`, `roue_elev_g5`, `roue_elev_g6`, `roue_elev_g7`
- 炮塔骨骼: `tourelle_01`, `tourelle_02`
- 武器骨骼: `axe_canon_01`, `canon_01`, `fx_tourelle1_tir_01`, `axe_canon_02`, `canon_02`, `fx_tourelle2_tir_01`
- 网格: 2 子网格，7970 顶点，6343 三角面
- 材质: 2
  - `Standard_1` / `Standard` / `ZZ:/PC/TextureGroup/Assets/3D/Units/URSS/T-80/TSCCombDS_CombinedDSTexture01.png` / remap 49
  - `gauche` / `Standard` / `ZZ:/PC/TextureGroup/Assets/3D/Units/URSS/T-80/TSCCombDAS_CombinedDASTexture01.png` / remap 16
- 部件: `chassis`, `turret_01`, `weapon_01`, `aux_01`
- 挂点: 5
  - `turret_01` owner `chassis` type `turret_ring` bone `tourelle_01`
  - `weapon_01` owner `turret_01` type `weapon_mount` bone `axe_canon_01`
  - `muzzle_01` owner `turret_01` type `muzzle` bone `fx_tourelle1_tir_01`
  - `aux_01` owner `turret_01` type `aux_mount` bone `tourelle_02`
  - `muzzle_aux_01` owner `aux_01` type `muzzle` bone `fx_tourelle2_tir_01`
- 蒙皮: 7970/7970 顶点有骨骼绑定，最大每顶点 1 骨


### `assets\3d\units\urss\2s19_mstas\2s19_mstas.ase2ndfbin`

- 单位: `Unit_2S19_MstaS` / LOD `high`
- 骨骼: 50，根骨骼 16，最大深度 5
- 根骨骼名: `chassis`, `chenille_droite_01`, `chenille_gauche_01`, `particle view 01`, `roue_elev_d2`, `roue_elev_d3`, `roue_elev_d4`, `roue_elev_d5`, `roue_elev_d6`, `roue_elev_d7`, `roue_elev_g2`, `roue_elev_g3`, `roue_elev_g4`, `roue_elev_g5`, `roue_elev_g6`, `roue_elev_g7`
- 炮塔骨骼: `tourelle_01`, `tourelle_02`
- 武器骨骼: `axe_canon_01`, `canon_01`, `fx_tourelle1_tir_01`, `axe_canon_02`, `canon_02`, `fx_tourelle2_tir_01`
- 网格: 2 子网格，8211 顶点，6656 三角面
- 材质: 2
  - `Standard_1` / `Standard` / `ZZ:/PC/TextureGroup/Assets/3D/Units/URSS/2S19_MstaS/TSCCombDS_CombinedDSTexture01.png` / remap 50
  - `Gauche` / `Standard` / `ZZ:/PC/TextureGroup/Assets/3D/Units/URSS/2S19_MstaS/TSCCombDAS_CombinedDASTexture01.png` / remap 16
- 部件: `chassis`, `turret_01`, `weapon_01`, `aux_01`
- 挂点: 5
  - `turret_01` owner `chassis` type `turret_ring` bone `tourelle_01`
  - `weapon_01` owner `turret_01` type `weapon_mount` bone `axe_canon_01`
  - `muzzle_01` owner `turret_01` type `muzzle` bone `fx_tourelle1_tir_01`
  - `aux_01` owner `turret_01` type `aux_mount` bone `tourelle_02`
  - `muzzle_aux_01` owner `aux_01` type `muzzle` bone `fx_tourelle2_tir_01`
- 蒙皮: 8211/8211 顶点有骨骼绑定，最大每顶点 1 骨


