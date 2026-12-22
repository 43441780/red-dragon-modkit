# 包内目录结构（实测）

> 日期：2026-12-11　数据：**原版**（`data/orig/`，游戏已恢复到 pristine）
> 复现：`python core\packtree.py dat|spk <包> --depth N`
> 全量树：`data/reports/pack_trees.json` / `pack_trees.txt`

---

## 0. 先说清楚"包里的目录"是什么

游戏有两类包，它们的"目录"来源不同：

| 包 | 目录来源 | 形态 |
|---|---|---|
| `.dat`（edat v2） | 字典本身就是**前缀树**：`group_id>0` 是目录记录，`group_id=0` 是文件记录，子文件的路径 = 祖先目录名拼接 | 真目录 |
| `.spk`（MESH v7） | 字典是**扁平表**，每个节点直接存完整名字（`assets\3d\units\...`） | 伪目录（按名字分组） |

所以 `.dat` 里能直接按目录遍历；`.spk` 里看到的"目录"只是命名约定，
包本身不存目录结构。两者共用同一套 Windows 风格路径字符串。

---

## 1. 基础层 `.dat` 的目录地图

`48574\` 是唯一带全部资源的层。9 个容器按顶层目录分工：

| 容器 | 大小 | 条目 | 顶层目录 | 内容 |
|---|---|---|---|---|
| `ZZ_1.dat` | 674.8 MB | 14,391 | `pc\` + `allplatforms\` | 网格/贴图组/动画/音效 |
| `ZZ_2.dat` | 559.8 MB | 758 | `pc\texture\` | 2D/3D 贴图（UI、植被、天空） |
| `ZZ_3a.dat` | 3,972.2 MB | 3,233 | `pc\texture\assets\3d\units\` | 单位贴图（第 1 批） |
| `ZZ_3b.dat` | 2,926.8 MB | 2,131 | `pc\texture\assets\3d\units\` | 单位贴图（第 2 批） |
| `ZZ_4.dat` | 292.6 MB | 16 | `pc\texture\` | 贴图包（`.ppk`） |
| `ZZ_Win.dat` | 62.7 MB | 4,239 | `pc\localisation\` 等 | 本地化、着色器、Python |
| `DataMap.dat` | 85.3 MB | 1,674 | `map\scenario\` | 地图剧本 |
| `Data.dat` | 1,039.6 MB | 51 | `assets\videos\` / `fonts\` | 过场视频、字体 |
| `NDF_Win.dat` | 23.0 MB | 2,664 | `pc\ndf\` | 编译后的 NDF 数据库 |

### 1.1 `ZZ_1.dat`（674.8 MB / 14,391 条）

```text
pc\
  texturegroup\    8,313 个 .ndfbin   贴图组：模型 → 贴图名映射
  mesh\               84 个 .spk + 9 个 .neu3
  textureproxy\       87 个 .ppk      贴图包索引
  animation\          49 个 .apk      动画包
allplatforms\
  sound\           5,800 个 .ess + 49 个 .mpk   音效/语音
```

`pc\mesh` 里 84 个 `.spk` 是大杂烩：`gfxdescriptor\mesh_all.spk`（单位模型）、
`skeleton_all/us`、以及按内容分类的 `allemagnemodels\models.spk`、`asie\modelesvilles.spk` 等。

### 1.2 另外几个容器的下钻

```text
ZZ_2.dat   pc\texture\
             assets\      754（2d\decors 395 / 2d\curseur 144 / 3d\decors 127 / 3d\sky 17 …）
             autotexgroup_objects\ 4（7.6 MB）

ZZ_3a/b    pc\texture\assets\3d\units\<国家>\<单位>\…tgv     （3,233 + 2,131）

ZZ_Win.dat pc\
             localisation\  4,199 个 .dic（12 种语言 × 323 个文件）
             shader\            3 个（15.2 MB）
             python\           32 个
             video\             5 个

DataMap    map\scenario\   1,673 个剧本

Data.dat   assets\
             videos\       46（1,023.6 MB，webm 23 + wmv 23）
             fonts\         5（15.9 MB，ttf）

NDF_Win    pc\ndf\
             patchable\      2,615 个 .ndfbin   ← 可被补丁覆盖
             nonpatchable\      49 个 .ndfbin   ← 基础引导/集群
```

### 1.3 补丁层的包内结构

补丁层只带变化的东西，结构照样完整，只是条目少：

```text
130278\131544\ZZ_1.dat  (201.4 MB, 38 条)
  pc\mesh\            3 个 spk：mesh_all 150.0 MB / skeleton_all 21.1 MB / skeleton_us 13.0 MB
  pc\textureproxy\    2 个 ppk（25.6 MB）
  pc\texturegroup\   33 个 ndfbin（106.9 KB）
```

也就是说：**补丁用 3 个网格包 + 33 个贴图组 + 2 个贴图包** 覆盖了基础层的同路径条目。

---

## 2. 网格包 `mesh_all.spk`（6,142 个网格）

```text
assets\3d\
  units\   6,021
    <国家>\<单位>\<单位>.ase2ndfbin        ← 高模
    <国家>\<单位>_mid\<单位>_mid.ase2ndfbin ← 中模
    <国家>\lods\<单位>_low.ase2ndfbin       ← 低模，按国家集中
    ammo\{armes,bombes,missiles,pylones,roquettes}   ← 弹药/挂架
    common\bg\                                       ← 通用背景
  decors\     87   植被/建筑装饰
  fx\         32   碎片/残骸
  editor\      1
  misc\        1   rien（空模型占位）
```

24 个国家，按网格数排序：

```text
urss 561  us 370  rda 287  yug 286  isr 284  ita 280  pol 279  chi 266
cz 260    nk 256  fin 253  uk 250   fr 248   sa 245   hol 220  rfa 216
rok 209   anz 194 can 186  jap 168  swe 168  dan 160  nor 153  usmc 65
```

`units\` 下固定有 5 个非国家目录：`ammo\armes` 16、`ammo\bombes` 22、`ammo\missiles` 79、
`ammo\pylones` 18、`ammo\roquettes` 9、`common\bg` 13。

`decors\` 细分：`vegetation_europecentrale` 20、`asie` 36、`vegetation_europecentrale_opaque` 18、
`campagne_dynamique` 13（机场/港口/航母等战略目标）。

> 顶点数据在各网格自己的 VBUF/IBUF 里，不在"文件"层面；`packtree spk` 显示的字节数是
> 该网格独占的顶点+索引流大小（共享缓冲只计一次），全包合计 135.4 MB。

---

## 3. 骨架包 `skeleton_all.spk` / `skeleton_us.spk`

**与网格包一一对应的命名空间**：

```text
skeleton_all.spk  6,142 个节点   assets\3d\{units 6021, decors 87, fx 32, editor 1, misc 1}
skeleton_us.spk   3,730 个节点   只含美国相关单位
```

节点是骨架表（`sk_idx` → block → 骨骼层级），没有顶点流，所以按字节算都是 0。
网格字典节点里的 `skeleton_index` 就是指向这里的下标。

---

## 4. 贴图包

| 包 | 目录 | 说明 |
|---|---|---|
| `ZZ_2.dat` | `pc\texture\assets\2d\…`、`…\3d\…` | UI（`curseur`/`cursors`/`selection`）、贴图装饰、天空 |
| `ZZ_3a/b.dat` | `pc\texture\assets\3d\units\<国家>\<单位>\…` | 单位贴图，目录=模型目录 |
| `ZZ_4.dat` | `pc\texture\…`（16 个 `.ppk`） | 贴图包索引，指向具体 tgv |

贴图目录与模型目录同构，靠**目录名 + 文件名**对应；`.ppk` 是"贴图代理包"，
`pc\textureproxy\` 下的同名 `.ppk` 记录贴图尺寸/偏移。

---

## 5. 路径命名规律

```text
pc\…            引擎运行期资源
  mesh\         网格包（.spk / .neu3）
  animation\    动画包（.apk）
  texture\      贴图（.tgv）
  texturegroup\ 贴图组 NDF（.ndfbin）
  textureproxy\ 贴图包（.ppk）
  shader\ python\ video\ localisation\
  ndf\          NDF 数据库（patchable / nonpatchable）

assets\…        资产
  videos\ fonts\             （Data.dat）
  3d\units\|decors\|fx\       （.spk 内部名字）

allplatforms\sound\…  音频（.ess / .mpk）
map\scenario\…        地图剧本
```

模型路径的 LOD 约定：

```text
<国家>\<单位>\<单位>.ase2ndfbin             高模
<国家>\<单位>_mid\<单位>_mid.ase2ndfbin     中模
<国家>\lods\<单位>_low.ase2ndfbin           低模
```

---

## 6. 下一步：文件用途

目录已经把用途分得很清楚了。按"包 → 目录 → 扩展名"三层，待确认清单：

| 扩展名 | 已确认 | 待查 |
|---|---|---|
| `.ndfbin` | NDF 数据库（EUG0/CNDF） | `texturegroup` 里 8,313 个文件各自对应哪个模型/贴图 |
| `.spk` | 网格/骨架包 | 84 个包里除 `mesh_all`/`skeleton_*` 外那 81 个的职责 |
| `.tgv` | 贴图 | 与 `texturegroup`/`ppk` 的完整解析链 |
| `.ppk` | 贴图代理包 | 索引结构与 tgv 的映射 |
| `.apk` | 动画包（49） | 动画格式 |
| `.mpk` | 音效包（49） | 容器格式 |
| `.ess` | 音频流（5,800） | 编码 |
| `.neu3` | 未知（9，在 `pc\mesh`） | 是什么 |
| `.kdt` | 地图数据（DataMap） | 地形结构 |
| `.dic` | 本地化（TRAD） | — |
| `.scenario` | 地图剧本 | — |

优先级建议：先啃 `pc\mesh` 的 84 个 spk（网格/骨架/动画的边界），
再啃 `texturegroup` → `ppk` → `tgv` 的贴图链。

---

## 7. 工具

```powershell
$py = "C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"

# 任意 .dat 的目录树
& $py core\packtree.py dat data\orig\ZZ_1_131544.orig --depth 3

# 网格包的资产树 / 列出某前缀下的文件
& $py core\packtree.py spk data\packs\_base_mesh.spk --depth 4
& $py core\packtree.py spk data\packs\_base_mesh.spk --files units\urss

# 所有生效容器各来一棵树（JSON + 文本）
& $py core\packtree.py install --json data\reports\pack_trees.json
```
