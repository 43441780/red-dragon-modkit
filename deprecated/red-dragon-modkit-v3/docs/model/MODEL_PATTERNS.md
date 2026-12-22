# 原版模型规律总结（面向新模型开发）

> 数据来源：`extract\mesh_all_131544.spk`（当前 active 层，6142 个网格节点）、`exported\_skeleton_all.spk`（3540 个骨架块）、
> `MeshMaterial` 内嵌 NDF（8090 个 `TMeshMaterial`）。逐模型明细见 `exported\_model_corpus_stats.json`
> （字段：path/flags/subparts/vtypes/verts/tris/bones/skeleton_index/materials/bbox）。
> 复算工具：`tools\spkmesh.py`、`tools\inspect_material.py`、`tools\skeleton_lookup.py`、`tools\geom.py`。

---

## 1. 文件与数据规模

| 项 | 数值 | 说明 |
|---|---|---|
| 网格包 | 1 个 `mesh_all.spk` | 11 个 section；`Dictionary` 6142 个 mesh 节点 |
| 子部件总数 | 9963 | `SingleMaterialMeshes` 记录 |
| 材质实例 | 8090 | `MeshMaterial` section 是**内嵌 NDF**，每个对象是 `TMeshMaterial` |
| 顶点/索引缓冲 | vbuf 7265、ibuf 5873 | 缓冲可跨节点共享（见 §5） |
| 骨架包 | `skeleton_all.spk` / `skeleton_us.spk` 等 | 独立包，按 mesh 路径配对 |
| 骨架块 | 3540 | 6142 个 mesh 路径共用，平均 1.74 mesh/骨架 |
| `KeyedMeshSubPart` / `KeyedMeshSubPartVectors` | **0 条** | 本作未使用，可忽略 |

`Dictionary` 节点两种：目录节点（group≠0）与网格节点（group==0，含 bbox/flags/mm/sk/name）。
网格路径约定：`assets\3d\units\<国家>\<型号>\<型号>.ase2ndfbin`，LOD 在 `...\<国家>\lods\<型号>_low.ase2ndfbin` 或 `...\<型号>_mid\...`。

## 2. 字典节点 / 子部件记账不变量（100% 成立）

1. 网格节点 `mm_idx` = `MultiMaterialMeshes` 表下标；`MultiMaterialMeshes[i] = (u16 start, u16 count)`，指向 `SingleMaterialMeshes`。
2. 每个 `SingleMaterialMesh` 记录 12 字节：`(u16 mesh_idx, u16 material_idx, u16 ibuf, u16 vbuf, u16 0xFFFF, u16 0xCDCD)`
   - **`mesh_idx` == 所属网格的 `mm_idx` == 该网格节点的字典叶子下标**（原版 9963/9963 全部成立；这是原版约定，新节点照抄 donor 时最容易错的地方）
   - 末两字段在原版里**永远是 `0xFFFF` 和 `0xCDCD`**（9963/9963）
   - `material_idx` 直接索引 `MeshMaterial` 里的 `TMeshMaterial` 对象
3. 节点 `bbox` 必须等于该模型所有子部件解码顶点 bbox 的并集（抽样 M1A2/T-80/M35/AH-64/Sovremenny：误差 0.000）
4. `flags` 与顶点格式 100% 相关：flags=0 → 只有静态顶点格式；flags=1 → 只有蒙皮格式（§3）
5. 每个网格节点在 skeleton 包里有**同名路径节点**（flags=1 的 5708 个全部覆盖）

## 3. 顶点格式（VertexTypeNames 只有 3 种）

| 类型 id | 布局 | 用途 | 使用模型数 |
|---|---|---|---|
| `0xC0000000` | Position_3f + NormalIn01_4ubn + TexCoord0_2wn + TexPackedAtlas0_4ubn（stride 24） | **静态**（装饰/植被/残骸附件） | 430（全部 flags=0） |
| `0xC0000001` | 上面 + BlW_4ubn + BlIdx_4ub（stride 32） | **普通蒙皮**（车体/步兵/机身） | 4975 |
| `0xC0000002` | NormalAndChenilleIndexIn01_4ubn + BlW_4ubn + BlIdx_4ub ... | **蒙皮+履带索引**（履带/负重轮可随地形变形） | 4 纯 + 729 混合 |

规律：**一个子部件内部顶点格式必须一致**。坦克把「车体 vtype1」与「履带 vtype2」拆成两个子部件就是这个原因（729 个模型同时含两种格式）；
如果整个网格统一用 vtype2（如以色列 Hafiz/Zelda），履带车也可以是 1 个子部件。
`TexPackedAtlas0_4ubn` 是图集选格（`[0,0,255,255]`=整张贴图），低 LOD 用它把多个外观塞进一张共享贴图。

## 4. 子部件 = 材质边界（每个材质恰好 1 张纹理 + 1 个 technique）

- **每个 `TMeshMaterial` 只有 1 个纹理槽**（8090/8090）——所以“换贴图/换渲染状态必须拆子部件”是普适的。
- 纹理槽只有 4 种命名，代表不同通道组合：
  `CombinedDSTexture`(2826，不透明 diffuse+specular)、`diffuseTextureNoAlpha`(2548，纯色)、
  `CombinedDATexture`(1565，diffuse+alpha)、`CombinedDASTexture`(1151，diffuse+alpha+specular)
- technique 家族：`standard`(5546)、`Vitre`(1020，玻璃/透明)、`Standard`(848，大小写两套)、`VitreMiroir`(488，镜面)、空(188)
- 材质名是**模板名**：8090 个实例只有 899 个名字；`Standard_1` 一个名字 2286 个实例。
  **模板复用率高，但材质实例基本每单位一份**（88% 只被 1 个模型引用，因为贴图在各单位的目录下）；
  跨模型共享的材质只有 976 个（12%），主要是低 LOD 的共享图集材质与装饰。

### 4.1 材质角色 → (technique, 纹理槽) 推荐

| 角色（名字关键词） | 推荐 technique | 推荐纹理槽 | 实例数 |
|---|---|---|---|
| 车体（`chassis`/`body_*`/`hull`/`superior`/`standard_*`/自定义名） | standard | `CombinedDSTexture` 或 `diffuseTextureNoAlpha` | body 4329 + custom 2360 |
| 履带（`gauche`/`droite`/`chenille`） | standard | **`CombinedDASTexture`**（带 alpha 抠出履带孔） | track 694 |
| 玻璃（`vitre`/`vitres`） | **Vitre** | **`CombinedDATexture`** | glass 546 |
| 镜面（`vitre*` 变体） | **VitreMiroir** | `CombinedDATexture` | 488 |
| 武器（`arme_*`/`mg*`/`m16`/`l1a1` 等） | standard/空 | `diffuseTextureNoAlpha` 或 `CombinedDSTexture` | weapon 118 |
| 座舱/驾驶舱（`cockpit`） | Vitre/VitreMiroir | `CombinedDATexture` | cockpit 19 |
| 杂物/道具（`props*`） | standard | `CombinedDSTexture` | props 24 |

### 4.2 各品类最常见的“角色组合”（= 子部件组合）

| 品类 | 角色组合 | 子部件数 | 出现次数 |
|---|---|---|---|
| 陆战载具 | `(body)` / `(body,track)` / `(body,body)` / `(custom,track)` | 1–2（少数 3–4） | 823 / 400 / 266 / 125 |
| 低 LOD | `(body)` 为主 | 1（约 75%） | 848 |
| 步兵 | `(custom,weapon)` / `(body,weapon)` | 2 | 150 / 133 |
| 直升机 | `(body,body)` / `(custom,glass)` / `(body,glass)` | 2 | 137 / 120 / 81 |
| 飞机 | `(body,body)` 为主 | 2 | 243 |
| 舰船 | 导入美术：`hull`/`superior_*`/`props`/`vitre` 多槽 | 1–13（中位 4） | 71 |

子部件数整体分布：**46% 为 1、48% 为 2**，3 个 4.1%，4–6 个 1.3%，7–13 个仅 11 个（全是大军舰）。
坦克系典型 2 个（`Chassis`+`Gauche`）；多材质坦克 4–5 个（左右履带分开 + 玻璃/武器，如 C1 Ariete = Droite/Gauche/C1_ARIETE×2/MG42_59）。

## 5. 骨架规律

- `skeleton_all.spk`：6142 个路径节点 → **3540 个骨架块**（头部 u32 a=1/u32 骨骼数 + 段落偏移 + u16 名字长度表 + 名字 blob + 层级/矩阵数据），**复用率高**（1249 个骨架被 >1 模型共用；最多 27 个模型共用一个）。
- 骨骼数（每类中位/范围）：坦克 66（43–91）、陆战载具 43（13–79）、舰船 37（13–72）、步兵 **固定 41**、直升机 15（9–26）、飞机 22（3–45）、低 LOD 23。
- pivot 命名约定（实测 token 频率）：
  - 通用：`chassis`、`tourelle_NN`（炮塔）、`axe_canon_NN`（炮耳轴）、`canon_NN`（炮管）、`fx_*`（特效/挂点）、`fake`、`antenne`（天线）、`trappe`（舱盖）
  - 履带车：`chenille_droite/gauche`（左右履带）、`roue_elev_[dg]N`（负重轮高低）、`roue_[dg]N`（轮子）
  - 直升机：`helice`/`bloc`/`train`（起落架）/`pilot`/`window`/`missile`
  - 飞机：`roulis`/`tangage`/`lacet`（滚转/俯仰/偏航）、`cockpit`、`train`
  - 舰船：`tourelle_01..`、`fx_eau`（水花）、`hatch`/`door`、`rocket`、`as`/`aa`（防空/挂点）
  - 步兵：**标准 3DS Max Bip01 骨架**（`bip01 pelvis/spine/neck/head/l clavicle/...`，41 骨），材质角色 `arme_1` 为武器
- 新模型优先**复用现有骨架**（同兵种 donor 的 sk_idx），只有需要新的炮塔/轮子/起落架数量时才新建骨架块；步兵必须用 Bip01 41 骨标准骨架。

## 6. 几何/性能预算（每模型，来自 9963 个子部件的顶点数/三角形数）

| 品类 | 模型数 | 子部件中位 | 顶点中位 / p90 | 三角形中位 / p90 |
|---|---|---|---|---|
| 陆战载具 | 2230 | 2 | 5622 / 9666 | 4620 / 7290 |
| 低 LOD | 1562 | 1 | 929 / 2032 | 609 / 1500 |
| 飞机 | 705 | 2 | 1539 / 3701 | 1325 / 3686 |
| 步兵 | 601 | 2 | 2320 / 4765 | 2598 / 5522 |
| 直升机 | 536 | 2 | 3887 / 7810 | 3516 / 7312 |
| 舰船 | 71 | 4 | 13459 / 46658 | 10095 / 36265 |
| 装饰 | 87 | 1 | 432 / 1008 | 320 / 880 |

- 所有模型的索引数都能被 3 整除（6142/6142）→ 三角形列表，无 strip。
- bbox 与坐标：地面载具 z≈0 接地（M1A2 z 0–978）；直升机以桨毂为原点（z −431–797）；舰船以水线为 0（z −1615–6601，舰体很大）。
- **缓冲共享很普遍**：1229 个 vbuf、1541 个 ibuf 被 >1 子部件引用（最多分别 31/55 个，主要来自同型号 LOD/变体）→ 新 LOD 可以直接复用高模的 ibuf/vbuf，省空间。
- **LOD 规律**：`_low` 模型约 75% 只有 1 个子部件（改用共享图集材质）；高模 2 子部件 → 低模 1 子部件是最常见组合（946/1659 对）。
  LOD 链路：高模 `<型号>.ase2ndfbin` + `_mid` 目录 + `lods\<型号>_low.ase2ndfbin`，三者在 mesh 包与 skeleton 包里都是独立路径节点。

## 7. 新模型开发 checklist（结合本仓库工具）

1. **定角色组合**：先确定这辆车/飞机需要哪些渲染状态——车体、履带（左/右分开？）、玻璃、武器、座舱、杂物。
   每个角色 = 1 个材质 = 1 个子部件；材质实例数 = 子部件数。
2. **选 donor 模板**：优先找同兵种、同子部件数、同顶点格式的出厂模型（坦克：`Chassis`+`Gauche`+vtype2 履带；轮式：body+vitre；步兵：body+`arme_1`+Bip01 骨架）。
3. **几何**：控制在新模型预算内（载具 ~5–10k 顶点、低 LOD ~1k）；节点 bbox 必须与顶点 bbox 并集完全一致；
   履带子部件必须用 vtype2 并带 chenille 索引；静态装饰 flags=0 + vtype0。
4. **材质**：沿用模板名与 (technique, 纹理槽) 组合（§4.1）；贴图放 `ZZ:/PC/TextureGroup/Assets/3D/Units/<国>/<型号>/`；
   低 LOD 可复用共享图集材质（`TexPackedAtlas0` 选格），从而只保留 1 个子部件。
5. **骨架**：复用同兵种骨架（同名路径去 skeleton 包找 sk_idx）；新增炮塔/轮子时按 `tourelle_NN`/`roue_*`/`chenille_*` 命名；
   同步 skeleton 包中该路径的节点（我们踩过的坑：漏了 skeleton 节点，模型对象构建失败、卡片崩溃）。
6. **落地四处同步（缺一不可）**：mesh 节点（含 mm/single 记账）、skeleton 包路径节点、NDF 的 ASCII STRG 路径 + **OBJE 段内嵌 UTF-16 宽路径**、texobject 纹理组内的模型路径（可选）。
   一键工具：`python tools\newpath_install.py build --build-mesh ...` + `install/test/restore`（详见 `exported\_newpath_final_README.txt`）。
7. **坑位清单**：
   - `SingleMaterialMesh.mesh_idx` 必须等于网格的 `mm_idx`；`MultiMaterialMeshes[start]` 的每条记录 `mesh_idx` 需一致；末两字段固定 `0xFFFF/0xCDCD`。
   - 子部件之间不能共用同一 `material_idx`（原版 0 例外）；但 vbuf/ibuf 可以跨模型共享。
   - NDF 补丁必须 ASCII 与 OBJE UTF-16 **等长**同时改（运行时 wide name 来自 OBJE）；tools\ndf_patch_wide.py 已封装。
   - 一个子部件内顶点格式必须统一；履带必须 vtype2。
   - `KeyedMeshSubPart` 未使用，不要往里写数据。
