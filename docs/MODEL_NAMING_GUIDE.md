# Wargame 原生模型命名与部件统计

> 数据源：Big Mek 已拆分 `component.json`（只读）+ `unit_parts_inventory.json`。
> 生成工具：`tools/model_naming_stats.py`。

## 统计概况

- 车辆模型：**3341**
- 单位库存：2225 单位 / 5440 条 LOD 路径
- LOD 路径：`high 1830` / `mid 1804` / `low 1806`
- LOD 后缀：`_MID 1804` / `_LOW 1806` / 无后缀 1830

## 骨骼命名规律

| 类型 | 模式 | 出现模型 | 骨骼总数 | 最大编号 |
|---|---|---:|---:|---:|
| 炮塔 | `tourelle_XX` | 3106 | 4856 | 5 |
| 火炮 | `canon_XX` | 3059 | 4662 | 6 |
| 火炮俯仰轴 | `axe_canon_XX` | 3111 | 4786 | 6 |
| 炮口特效 | `fx_tourelleX_tir_XX` | 3000 | 8169 | 48 |
| 负重轮/悬挂 | `roue_elev_[dg]NN` | 2021 | 28765 | 14 |
| 轮子 | `roue_[dg]NN` | 2923 | 31506 | 24 |
| 履带 | `chenille_[droite/gauche]NN` | 2082 | 4164 | 1 |

### 观察

- `turret`：例如 `aslav_25_fsv.ase2ndfbin` → `tourelle_01`, `tourelle_02`
- `roadwheel_elev`：例如 `centurion_mk5.ase2ndfbin` → `roue_elev_d1`, `roue_elev_d8`, `roue_elev_g1`, `roue_elev_g8`, `roue_elev_d2`, `roue_elev_d3`, `roue_elev_d4`, `roue_elev_d5`, `roue_elev_d6`, `roue_elev_d7`
- `track`：例如 `centurion_mk5.ase2ndfbin` → `chenille_droite_01`, `chenille_gauche_01`
- `muzzle_fx`：例如 `aslav_25_fsv.ase2ndfbin` → `fx_tourelle1_tir_01`, `fx_tourelle2_tir_01`

## 挂点

| socket 类型 | 实例数 | 无此类型模型数 |
|---|---:|---:|
| `muzzle` | 4516 | 361 |
| `turret_ring` | 3453 | 235 |
| `weapon_mount` | 3434 | 237 |
| `aux_mount` | 1276 | 2200 |

常见 socket id：
- `turret_01`: 3106
- `weapon_01`: 3093
- `muzzle_01`: 2951
- `aux_01`: 1141
- `muzzle_aux_01`: 1099
- `turret_02`: 308
- `weapon_02`: 302
- `muzzle_02`: 299
- `aux_02`: 120
- `muzzle_aux_02`: 114
- `turret_03`: 39
- `weapon_03`: 39
- `muzzle_03`: 38
- `aux_03`: 15
- `muzzle_aux_03`: 15

## 部件角色

- `chassis`: 3341
- `weapon`: 3341
- `turret`: 3257
- `aux`: 1144

## 关于“无限定义”的结论

- 原生数据使用**序号命名**：`tourelle_XX`、`canon_XX`、`roue_elev_d/gNN`、`chenille_*`。
- 统计到的最大编号显示编号空间不是固定 1 个，而是按模型需要扩展。
- 静态资产只能证明“名字可以按序号继续写”，**不能单独证明引擎能无限接受新骨骼/挂点**；需要后续做“添加额外骨骼/挂点并进游戏”的验证。
- 当前可确认：命名规则清晰、部件/挂点分离，适合程序化导入工具按规则生成。

## 下一步

1. 选取轮胎/履带/炮塔各一个模型，添加额外编号骨骼/挂点做游戏验证；
2. 把命名规则接入模型导入工具；
3. 在手册中给出最小命名模板。



## 重要修正：引擎硬编码上限

在 `WarGame3.exe` 中找到：

- `Roue_Elev_D/G1..9`
- `Roue_D/G1..17`
- `Tourelle_01..05`
- `Chenille_Droite/Gauche_01..02`

所以序号命名不是“无限”的；数据格式可以写更多，但当前引擎只按这些名字表识别。
详见 `docs/T34_SUSPENSION_ANALYSIS.md`。
