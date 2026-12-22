# 模型资产审核（2026-12-09）

审核范围：精简后的活跃资产 `tools/`、`docs/`、`exported/_base_mesh.spk`、
`exported/_skeleton_all.spk`、`exported/model3d/`。

这次审核的结论：**当前活跃工具只覆盖“单 mesh 几何”，但现有资产里已经有足够的
多 LOD、多子部件、权重、材质数据，可以做真正的可绑定模型导入；目前缺的是中间层。**

## 1. 数据盘点

### mesh pack

```text
exported/_base_mesh.spk
  meshes：6142
  high：2800
  mid：1680
  low：1662
```

子部件数量分布：

```text
1 subpart：2830
2 subparts：2968
3 subparts：253
4+：约 80
```

说明“多子部件”不是少数特例，而是接近一半模型的常态。

### skeleton pack

```text
exported/_skeleton_all.spk
  mesh 路径节点：6142
  skeleton block：3540
```

T-34 路径：

```text
assets\3d\units\rda\t-34\t-34.ase2ndfbin
→ skeleton block 1941
→ 46 骨
```

### T-34 rig 资产

```text
exported/model3d/t34_85/rig.json
  vertices：7510
  faces：6124
  bones：46
  materials：2
  weights：7510 个顶点，最多 2 个影响骨骼
  源模型：assets\3d\units\rda\t-34\t-34.ase2ndfbin
```

源 mesh 顶点数：

```text
subpart 0：6682
subpart 1：828
合计：7510
```

与 rig 的 7510 顶点完全一致。

## 2. 最大发现：T-34 rig 的 skeleton_index 是错的

`rig.json` 写的是：

```text
skeleton_index = 1718
```

但实际 T-34 模型路径在 skeleton_all 中解析到：

```text
skeleton block 1941
46 骨
```

验证结果：

```text
rig 骨骼名 == block 1941 骨骼名，顺序完全一致
missing = 0
extra = 0
```

而 block 1718 是 37 骨的通用 T-34 骨架，名字是：

```text
chassis / tourelle_01 / roue_droite_01 / roue_gauche_01 ...
```

没有 rig 里的：

```text
roue_elev_d1..d7 / roue_d1..d7
roue_elev_g1..g7 / roue_g1..g7
chenille_* / fx_fumee_*
```

这很可能就是之前“按 rig 导入后权重/位置不对、白色块、轮子不显示”的根因之一：

```text
rig.json → skeleton 1718（旧/错误）
实际模型路径 → skeleton 1941（46 骨，完全匹配）
```

## 3. 当前活跃工具的能力缺口

### 3.1 导出：只看“一个 mesh”，没有 LOD 组

`model_io_v2.py export-obj --filter t-80` 会选中字典里第一个匹配项，实际是：

```text
t-80_low.ase2ndfbin
```

而不是 high。当前没有：

- `--lod high|mid|low`
- LOD 组一次导出
- 高/中/低模对应关系输出

### 3.2 导入：默认单 subpart、单材质、刚性单骨

`model_io_v2.py import-obj` 当前：

```text
subpart 默认 0
keep_subparts 默认 false
BlIdx = 0
BlW = 255
```

这只适合“整体刚性绑定一根骨”的最简测试，无法处理：

- 2 subparts 的坦克（车体 + 履带）
- 2 材质的 T-34（Standard_1 + droite）
- 最多 2 个权重影响的 rig 顶点
- 材质 SkinningRemapping

### 3.3 LOD 链没有进入活跃工具

历史代码 `bigmek_lod_batch.py` 已移到 `shelved/tools_legacy/`。
当前活跃工具没有 high/mid/low 一次导入能力；而游戏卡面和战斗可能选择不同 LOD。

### 3.4 材质/贴图/MTL 缺失

当前活跃导出只写 OBJ 的几何/UV，不写：

- MTL
- 材质槽
- atlas
- texobject 贴图引用

T-34 已经有：

```text
Standard_1 / CombinedDSTexture
droite / CombinedDASTexture
两张 PNG
```

但活跃导出器没有把它们串起来。

### 3.5 数据读取与资产准备层不完整

活跃工具里没有：

```text
dat list / dat extract 的 CLI
rig.json / Blender 顶点组 -> SPK 的导入器
model inventory / LOD group 生成器
骨骼兼容性检查器
```

`exported/_base_mesh.spk` 是完整 6142 mesh 快照，但用户要处理其他 dat 层时仍缺
一个统一入口。

### 3.6 文档与资产漂移

部分活跃文档仍引用已删除的路径：

```text
extract\mesh_all_131544.spk
exported\_model_corpus_stats.json
tools\inspect_material.py
tools\model_naming_stats.py
```

这些文件/工具已经在 `shelved/` 或已删除。需要重新生成一份活跃的
`model_inventory`，而不是继续引用旧缓存。

## 4. 建议的模型方向路线

### 阶段 A：只读审核工具（低风险，先做）

新增 `tools/model_audit.py`：

- 扫描 `_base_mesh.spk`，输出 high/mid/low、subparts、材质数；
- 扫描 `_skeleton_all.spk`，输出路径→sk_idx→骨骼数/名字；
- 读取 `rig.json`，校验 `skeleton_index` 是否与真实路径一致；
- 输出 `exported/model_inventory.json`；
- 不修改游戏文件。

这一步可以立刻把 T-34 的 1718 vs 1941 问题变成自动检查项。

### 阶段 B：T-34 rig 作为第一个真正导入样例

T-34 是最适合作为 golden fixture 的资产：

```text
源 mesh 与 rig 顶点数完全一致
2 subparts / 2 materials
46 骨与 block 1941 完全匹配
有 UV/贴图/权重
```

目标：

1. 用 block 1941，而不是 rig.json 的 1718；
2. 按 `face_material` 拆 2 个 subparts；
3. 按 rig weights 写 BlIdx/BlW；
4. 用目标材质 SkinningRemapping 映射局部骨骼索引；
5. 保留 UV/atlas；
6. 生成 high/mid/low 三条路径；
7. 游戏内 deck/兵工厂验证。

### 阶段 C：LOD 与材质工具化

- `model_io_v2 export-obj --lod high|mid|low|group`
- 输出 MTL + 材质/贴图引用
- 导入时按 LOD group 生成 3 个 mesh 节点
- 校验三条 LOD 的 subpart/material 结构

### 阶段 D：骨骼兼容性

- 路径解析真实 skeleton block，不信任 rig 里的旧 index；
- 检查 rig 骨骼名 vs block 骨骼名、顺序、数量；
- 对 T-34 使用 1941；对其他单位选择同兵种 donor skeleton；
- 保留引擎硬编码名限制表：

```text
roue_elev_[dg]1..9
roue_[dg]1..17
tourelle_01..05
chenille_[droite/gauche]_01..02
```

### 阶段 E：最小闭环

```text
base_mesh → inventory
rig.json → imported SPK
SPK → high/mid/low dat
install → 兵工厂/战斗
restore → pristine
```

## 5. 建议的下一步

优先做 **阶段 A + 阶段 B 的第一步**：

```text
1. tools/model_audit.py
2. 修正 T-34 rig skeleton_index：1941
3. 输出 rig→skeleton 兼容性报告
```

这不是“继续盲试导入”，而是先用现有资产把 **rig、骨骼、LOD、材质** 的真实关系
固定下来。T-34 资产已经足够完成这一步，不需要再生成新的模型。

## 6. 审核工具已落地

已新增：

```powershell
python tools\model_audit.py
python tools\model_audit.py --check
python tools\model_audit.py --json-only --out exported\model_inventory.json
```

产物：

```text
exported/model_inventory.json
```

实际运行结果（修复前）：

```text
mesh : 6142  lod={'high': 2800, 'low': 1662, 'mid': 1680}
skel : paths=6142 blocks=3540 (us: 3730/2127)
rigs : 1
  exported/model3d/t34_85/rig.json
    source            : assets\3d\units\rda\t-34\t-34.ase2ndfbin
    declared sk_idx   : 1718
    actual path sk_idx: 1941
    bones             : rig=46 actual=46 match=True
    vertices          : rig=7510 source=7510
    materials         : 2, subparts faces={'0': 5516, '1': 608}
findings: 1 error, 0 warn
```

`--check` 检测到声明索引错误时返回 `2`，可作为后续导入前的第一道校验门。

## 7. 已修正 T-34 rig

已修正：

```text
exported/model3d/t34_85/rig.json   skeleton_index: 1718 -> 1941
exported/model3d/t34_85/model.json skeleton_index: 1718 -> 1941
```

原文件备份：

```text
shelved/model3d_backups/t34_85_rig.json.skeleton1718.bak
shelved/model3d_backups/t34_85_model.json.skeleton1718.bak
```

修复后运行：

```text
declared sk_idx   : 1941
actual path sk_idx: 1941
bones             : rig=46 actual=46 match=True
findings: 0 error, 0 warn
--check exit      : 0
```

当前 `exported/model_inventory.json` 已记录修复后的结果。

## 8. 第一优先级结论

```text
T-34 rig 不是“权重/材质数据坏了”
而是：
  rig.json skeleton_index = 1718（37 骨，错误）
  实际 T-34 路径 skeleton = 1941（46 骨，名字/顺序完全匹配）
```

下一步应直接把 T-34 的 rig 绑定目标改为 1941，并验证：

1. 46 骨权重能落到正确骨骼；
2. 2 个 face material 组能拆成 2 个 subparts；
3. UV/贴图/材质能保留；
4. high LOD 先跑通，再扩 mid/low。

## 9. T-34 rig 导入已跑通（high LOD，离线）

新增：

```text
tools/rig_import.py
tools/mesh_materials.py
tools/ndf.py
tools/edat_write.py
```

命令：

```powershell
python tools\rig_import.py ^
  --rig exported\model3d\t34_85\rig.json ^
  --mesh-pack exported\_base_mesh.spk ^
  --target "rda\t-34\t-34.ase2ndfbin" ^
  --out-spk exported\_t34_rig_high.spk ^
  --out-dat exported\_t34_rig_high.dat
```

实际输出：

```text
declared_skeleton_index : 1941
actual_skeleton_index   : 1941
rig_vertices            : 7510
rig_faces               : 6124

subpart 0: Standard_1 / 5516 faces / 6682 verts / remap 46
subpart 1: droite     /  608 faces /  828 verts / remap 14

validation errors       : 0
```

验证项：

- 2 subparts 与 rig 的 2 个材质组一致；
- 顶点数 6682 + 828 = 7510，与 rig 完全一致；
- 面数 5516 + 608 = 6124，与 rig 完全一致；
- BlIdx 最大值分别为 45 / 13，落在对应材质 remap 范围内；
- BlW 每个顶点权重和 = 255；
- 位置与 rig 源坐标最大误差约 0.001（量化误差）；
- 输出：
  - `exported/_t34_rig_high.spk`
  - `exported/_t34_rig_high.dat`

这一步验证的是 **high LOD 的离线构造 + 游戏内加载**；姿态/运动仍未验证。下一步：

1. 用同一个 importer 处理 `_mid` / `_low` LOD；
2. 在战斗中验证 T-34 履带/轮组/炮塔运动；
3. 再处理任意 rig / 任意车型。

## 10. 游戏内验证

首次通过 `game_launch.ps1` 启动时 WarGame3 在 30 秒内退出；改为 Epic URI
直接启动后恢复正常：

```text
com.epicgames.launcher://apps/2cd446792405468e9e87f67649d864c2?action=launch
```

安装 `_t34_rig_high.dat` 后：

- 游戏正常启动；
- 进入兵工厂；
- T-34 列表出现；
- 选中 `T-34/85` 卡片，模型正常显示，游戏稳定。

截图：

```text
exported/ui_t34_rig_card.png
```

说明：

```text
T-34 rigged high-LOD dat 能被游戏加载并显示
```

由于 T-34 rig 的输入几何本来就来自源 T-34 高模，卡面外观与原件相近是预期结果；
这一步验证的是 **加载/材质/骨骼引用没有崩**，还不是“自定义外观”或“姿态运动”。

游戏已恢复 pristine：

```text
ZZ_1.dat          pristine
NDF_Win.dat[0]    pristine
NDF_Win.dat[1]    pristine
```

## 11. 自定义几何验证（不是原版照搬）

为了区分“只是把源 T-34 重新打包”和“真的写入自定义几何”，又做了一次最小改动测试。

### 11.1 原版 vs rig 导入

对比源 T-34 high 和 rig 导入结果：

```text
subpart 0：6682 verts，indices 完全一致，UV 完全一致，pos 误差 0.00049
subpart 1：828 verts，indices 完全一致，UV 完全一致，pos 误差 0.00049
```

差异主要是：

```text
normals 重新编码
BlIdx/BlW 从 rig 写入
```

所以之前截图看起来像原版，是**因为几何/UV本来就是源 T-34**；履带/轮组外观也来自源模型，不是导入器新建的。

### 11.2 自定义几何测试

创建：

```text
exported/model3d/t34_85/rig_custom_test.json
```

在 turret bone 上追加一个 8 顶点 / 12 三角形的方块：

```text
新增顶点：7510 + 8 = 7518
新增面：6124 + 12 = 6136

body subpart：
  顶点 6682 -> 6690
  面   5516 -> 5528
```

权重：

```text
[ tourelle_01, 1.0 ]
```

导入后安装：

```text
exported/_t34_custom_test.dat
```

游戏兵工厂 `T-34/85` 卡片显示了一个明显的**炮塔上方方块**：

```text
exported/ui_t34_custom_card.png
```

这一步证明：

```text
自定义几何确实写入了 mesh
rig 权重和 turret bone 生效
游戏可以显示新增几何
```

当前仍是**覆盖原 T-34 路径**，不是新路径；也还没有重建履带几何。

## 12. 履带几何验证

原 T-34 rig/mesh 中没有顶点绑到：

```text
chenille_droite_01
chenille_gauche_01
```

`droite` 材质组的 828 顶点实际都绑到 `roue_elev_*`，所以原模型看起来像“只有轮组，
没有履带”。

补了一个测试履带：

- 两侧各一个闭合椭圆轨道环；
- 每侧 192 顶点 / 384 三角；
- 权重：

```text
chenille_droite_01 / chenille_gauche_01
```

导入结果：

```text
新增顶点：384
新增三角：768

body subpart：
  顶点 6682 -> 7066
  面   5516 -> 6284
```

游戏兵工厂 `T-34/85` 卡片现在能看到两条履带环绕轮组：

```text
exported/ui_t34_tracks_card.png
```

这一步验证：

```text
自定义履带几何 -> chenille 骨骼权重 -> 游戏显示
```

仍然是覆盖原 T-34 路径的测试包，不是最终美术模型。

## 13. 自定义炮塔/装甲块测试

在履带测试基础上，又追加了一个 8 顶点 / 12 三角的自定义炮塔壳：

```text
权重：tourelle_01
材质：Standard_1
```

导入结果：

```text
body subpart：
  顶点 7066 -> 7074
  面   6284 -> 6296
```

游戏兵工厂 `T-34/85` 卡片显示：

- 两侧履带；
- 炮塔上方明显的自定义炮塔壳/装甲块。

截图：

```text
exported/ui_t34_armor_card.png
```

这说明：

```text
自定义炮塔几何 -> tourelle_01 权重 -> 游戏显示
```

当前测试件仍是 blockout 级别，不是最终美术模型；下一步应做真正形状匹配的
车体/炮塔网格，并调整 UV/材质颜色。

## 14. 用户 Blender 坦克资产导出（2026-12-09）

新增：

```text
tools/blender_rig_export.py
```

它可以直接把 `.blend` 中的：

- 网格对象（跳过 Ground/Light/Camera）
- Armature 骨骼层级
- Vertex Group 权重
- UV / 法线 / 三角面

导出成 `rig_import.py` 能读取的 rig JSON。

### 用户模型实际数据

源文件：

```text
exported/model3d/t34_85/user_rigged/user_tank_rigged.blend
```

导出结果：

```text
顶点：608
三角面：1120
骨骼：47
```

对象组成：

```text
22 个轮组柱体（柱体.001..022）
2 条履带网格（立方体.001/002，116 顶点/234 三角）
车体（立方体）
炮塔（立方体.003）
炮管（立方体.004）
```

导出产物：

```text
exported/model3d/t34_85/rig_user_export.json
```

### 与 T-34 1941 骨架的差异

用户 rig 的轮组命名是：

```text
roue_elev_d1..d11 / roue_d1..d11
roue_elev_g1..g11 / roue_g1..g11
```

目标 T-34 block 1941 只有：

```text
roue_elev_d1..d7 / g1..g7
```

所以需要一个骨骼名重映射层：当前测试把 d8..d11/g8..g11 折叠到 d4..d7/g4..g7，
未知骨骼回退到 chassis。

### 第一次离线导入

为测试，把目标 T-34 改成单 subpart 测试包：

```text
exported/_base_mesh_t34_single.spk
```

用户 rig 重映射后导入：

```text
exported/_user_tank_single.spk
exported/_user_tank_single.dat

顶点：608
面：1120
validation errors：0
```

注意：这是**覆盖 T-34 路径**的测试包，不是新单位/新路径；炮塔、炮管仍是用户
Blender 文件里的方块测试件（之前由我们自动补的占位几何）。

### 游戏内验证

安装：

```text
exported/_user_tank_single.dat
```

兵工厂搜索 `t-34`，选中 `T-34/85`，游戏内显示用户 Blender 坦克：

- 方块车体
- 方块炮塔/炮管
- 22 个轮组柱体
- 两条履带网格

截图：

```text
exported/ui_user_tank_final.png
```

说明用户 `.blend` 的：

```text
网格 -> 顶点组权重 -> 目标骨骼索引重映射 -> 单 subpart SPK -> 游戏显示
```

已经真正跑通。

### 当前未完成

- 用户模型的材质/UV 颜色；
- 轮组 d8..d11 / g8..g11 的正式骨骼方案（当前折叠到 d4..d7 / g4..g7）；
- 独立路径/单位；
- mid/low LOD；
- 履带/轮组的实际运动验证。

## 15. 用户模型 UV 填充试验

新增：

```text
tools/rig_uv_fill.py
```

对每个用户模型顶点，取主权重骨骼，从源 T-34 rig 中同骨骼顶点的平均 UV
填入。

结果：

```text
608 顶点全部有 UV
使用的 UV 模式：14 种
输出：exported/_user_tank_uv.dat
截图：exported/ui_user_tank_uv_card.png
```

结论：

```text
自动填 UV 能让模型带上目标贴图颜色，
但颜色/贴图区域仍不理想，整体偏暗
```

原因是 blockout 模型没有自己的 UV 展开；按骨骼平均 UV 只能算“临时贴色”，
不是最终贴图方案。正式模型仍应在 Blender 里展开 UV 后重新导出。

## 16. 花纹贴图试验（TGV）

新增：

```text
tools/tgv.py
tools/texture_flower_test.py
```

生成 2048x2048 花纹贴图：

```text
exported/model3d/flower_texture_preview.png
```

编码为和原贴图一致的：

```text
DXT5_SRGB
10 mips
ZIPO compressed
```

并原地替换了四份 T-34 贴图：

```text
RDA / POL / URSS / NK
pc\texture\assets\3d\units\...\tsccombds_combineddstexture01.tgv
```

写入后可以用 `tgv.py` 从 dat 里重新解码出花纹：

```text
exported/model3d/flower_ingame_decode2.png
```

但游戏内 T-34/85 卡片模型仍然显示为深色，花纹没有出现在模型表面。
这说明问题不在 TGV 编码本身，而在：

```text
材质/贴图路径绑定
texobject / 贴图缓存
或卡面模型实际使用的材质槽
```

原始 TGV 已全部按 MD5 校验恢复，游戏文件也恢复 pristine。

当前结论：

```text
花纹贴图生成 ✅
TGV 编解码/写入 ✅
游戏内材质绑定 ❌ 未解决
```

## 17. T-34 新路径试验

已尝试：

- 新增节点（T-34 高模 donor，2 subpart）；
- 新增节点（T-34 mid donor，1 subpart）；
- 原地改路径（不新增节点）；
- 同步 mesh / skeleton / NDF / texobject。

军械库可以打开，但 T-34 卡面加载仍崩溃：

```text
c0000005 ACCESS_VIOLATION
WarGame3+0x146dbe2
ecx=0, mov edi,[ecx+0x10]
栈：TMeshLifeOwner
```

说明新路径的 `TMeshLifeOwner` 注册不完整。详细记录：

```text
docs/NEWPATH_T34_ANALYSIS.md
```

2026-12-09 又用历史成功的 T-80U→T-80X 配方做对照，同样在选卡时崩在
`0x146dbe2`，故当前游戏版本的新路径机制整体被更新破坏，不是 T-34 独有问题。

当前游戏文件已恢复 pristine。



## 18. T-80X 新路径 + T-34 自制模型

T-34 原卡片直接新路径会在 `TMeshLifeOwner` 崩溃；改用已验证的
**T-80U → T-80X** 新路径承载用户 T-34 模型。

结果：

- T-80UK 卡片显示用户 T-34 方块模型（车体/履带/轮组/炮塔）；
- 新路径 T80X 被引擎加载，进程 alive；
- 截图 `exported/ui_t80x_custom_card.png`。

详细流程：

```text
docs/T80X_CUSTOM_MODEL.md
```

限制：

- T-34 原卡片仍不能直接调用新路径；
- 当前是“T-34 模型 + T-80UK 新路径”的交付；
- 用户自定义花纹 TGV 尚未绑定到 T-80U 材质。


## 19. 红蓝像素迷彩成功

用户要求把 T-80UK 换成显眼的红蓝像素迷彩。

完成：

- 生成 2048×2048 红/蓝/白/黑像素迷彩；
- 写入 T-80U 主 TGV；
- 同步写入 mesh_all.ppk 中匹配的纹理代理条目（entry 1364，64×64）；
- T80X + 自制 T-34 模型在 T-80UK 卡面显示。

截图：

```text
exported/ui_t80x_redblue_card_clean2.png
```

关键结论：只改 TGV 不够，必须同时改 **textureproxy PPK**，游戏才会显示新纹理。
