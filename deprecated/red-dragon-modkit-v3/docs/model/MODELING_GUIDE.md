# Wargame 模型建模与导入指南（阶段 4）

> 基于 3,341 份车辆模型/LOD 组件统计与 T-80U/T-80UK 实测。
> 生成日期：2026-12-01。只读分析，未修改游戏原始资产。

## 1. 可用工具

| 工具 | 用途 |
|---|---|
| `tools/bigmek_blender_smoke.py` | Blender 建模/导出/渲染快速验证 |
| `tools/bigmek_blender_cube.py` | 生成最小立方体测试模型 |
| `tools/bigmek_obj_inject.py` | OBJ → Wargame SPK（VBUF/IBUF）测试注入 |
| `tools/game_model_audit.py` | 骨骼/蒙皮/材质/子网格审计 |
| `tools/model_naming_stats.py` | 原生命名/挂点统计 |
| `tools/bigmek_assets.py` | 游戏模型导出/拆分 |
| `tools/bigmek_preview.py` | 离线侧视/3D 预览 |

## 2. 原生骨骼命名规律

| 类型 | 模式 | 最大观测编号 |
|---|---|---:|
| 炮塔 | `tourelle_XX` | 5 |
| 火炮 | `canon_XX` | 6 |
| 火炮俯仰轴 | `axe_canon_XX` | 6 |
| 炮口特效 | `fx_tourelleX_tir_XX` | 48 |
| 负重轮/悬挂 | `roue_elev_dNN` / `roue_elev_gNN` | 14 |
| 轮子 | `roue_dNN` / `roue_gNN` | 24 |
| 履带 | `chenille_droite_01` / `chenille_gauche_01` | 1 |

示例：`centurion_mk5` 使用 `roue_elev_d1..d8`、`roue_elev_g1..g8`、`chenille_droite_01`、`chenille_gauche_01`。

## 3. 挂点 socket

| 类型 | 实例数 | 说明 |
|---|---:|---|
| `muzzle` | 4,516 | 炮口/枪口 |
| `turret_ring` | 3,453 | 炮塔环 |
| `weapon_mount` | 3,434 | 武器挂点 |
| `aux_mount` | 1,276 | 副炮塔/附属挂点 |

常见 id：`turret_01`、`weapon_01`、`muzzle_01`、`aux_01`、`muzzle_aux_01`、`turret_02`。

## 4. LOD 规律

- 高模：`Assets/3D/Units/<nation>/<model>/<model>.Ase2NdfBin`
- 中模：`.../<model>_MID/<model>_MID.Ase2NdfBin`
- 低模：`.../LODS/<model>_LOW.Ase2NdfBin`
- NDF 中必须同时处理 high/mid/low/wrecked 的 depiction 指针。

## 5. 推荐建模/导入流程

### 5.1 拼装模型（当前已验证路线）

1. 用 Big Mek 导出底盘/炮塔模型；
2. 按挂点拼装；
3. 生成接管包 `mesh_diy2.dat`；
4. 备份 NDF/ZZ/profile；
5. 安装后进兵工厂验证；
6. `restore.ps1` / `install_build.py --restore` 还原。

已验证案例：

```text
exported/bigmek/packages/accept_inplace_acc1/mesh_diy2.dat
```

兵工厂 T-80UK 卡面显示自定义拼装模型：

![游戏内拼装模型](../exported/ui_diyknown_card1.png)

### 5.2 自建 OBJ（实验性）

```text
Blender → OBJ → tools/bigmek_obj_inject.py → SPK → dat
```

参数：

```powershell
python tools\bigmek_obj_inject.py `
  --obj exported\model3d\tank_cube.obj `
  --target "t-80u\t-80u" `
  --subpart 1 --keep-subparts --uv-center `
  --out-spk exported\model3d\custom.spk `
  --out-dat exported\model3d\custom.dat
```

当前限制：

- 原位替换 high body 的 VBUF/IBUF 后，引擎可能不绘制该子网格；
- 新 mesh 节点 + 新 NDF 链测试启动崩溃；
- 因此 OBJ 新拓扑暂时只能用于实验/预览，不建议作为正式导入路线。

## 6. 命名能否“无限定义”

已验证：

- 原生资产全部使用**序号后缀**，编号不固定为 1/2；
- 统计中存在 `roue_elev_14`、`roue_24`、`fx_tourelle...tir_...` 等高编号；
- 部件和挂点分离，适合按编号程序化生成。

未证明：

- 引擎是否接受任意新增骨骼/挂点数量；
- 需要后续给一个模型增加额外轮胎/履带/炮塔编号，做实际游戏加载测试；
- 因此当前结论是 **“命名规则可扩展，无限定义待引擎实测”**，不能直接写成已支持无限。

## 7. 最小命名模板

```text
chassis
tourelle_01
  canon_01
  axe_canon_01
  fx_tourelle1_tir_01

roue_elev_d1 ... roue_elev_dN
roue_d1        ... roue_dN

chenille_droite_01
chenille_gauche_01
```

## 8. 安全要求

- 每次游戏测试前备份 NDF / ZZ / DataMap / profile；
- 测试后还原并验证 hash；
- 不把游戏原始资产打进发布包；
- 所有导入包保留 install/restore。


## 9. 格式层面的扩展上限

从 skeleton block 结构看：

- `bone_count` 是 `u32`，没有“固定 49/50 骨”的格式上限；
- 父索引、矩阵组、名称长度表都按 `bone_count` 动态读取；
- SPK 字典、MultiMaterialMeshes、SingleMaterialMeshes 都是表，不含固定部件数常量。

因此**格式本身不限制命名序号**，但引擎能否接受任意新增骨骼/挂点仍需实测。

结论：命名规则可以按序号扩展；当前只能证明“数据/格式可扩展”，
不能证明“无限定义在引擎内一定生效”。


## 10. T-34 悬挂的实测修正

- 单位 NDF 没有逐轮 `roue_elev_d1` / `roue_d1` 定义；
- 引擎 exe 内硬编码 `Roue_Elev_D1..D9`、`Roue_D1..D17`、`Tourelle_01..05`、
  `Chenille_*_01..02` 名称表；
- T-34 的 `d1/d7` 挂 chassis 且权重不含履带底部，`d2..d6` 为 root 且权重包含履带底部；
- 因此固定/悬挂由骨架父子关系 + 权重 + 引擎名称表决定，不是单位 NDF。
- “无限命名”修正为：**引擎有名字/数量上限，不能假定无限。**
- 详见 `docs/T34_SUSPENSION_ANALYSIS.md`。


## 11. 游戏内实测成功路线（2026-12-02）

### 11.1 已验证可显示

成功包：

```text
exported/bigmek/packages/accept_inplace_acc1/mesh_diy2.dat
```

- 目标：T-80UK（T-80U 高模）
- 方式：原有游戏部件拼装模型 + 原路径接管
- 兵工厂卡面正常显示整车（车体/炮塔/雷达/履带）
- 截图：`exported/ui_known_good_diy2_armory.png`
- 游戏启动、兵工厂、选中卡片均正常

### 11.2 实测失败路线

```text
任意 Blender 自建 OBJ → 直接替换 body/track 的 VBUF
```

已尝试：

- 单 body 替换
- 单 track 替换
- 双子网格替换
- 全刚性权重
- 修正未替换子网格 count
- 保留 vbuf 原始 offset
- 保留 inline 表
- 缩放/偏移/小立方体对照
- delta flag / compression flag 对照

结果：游戏内持续出现巨大黑色/灰色面，无法稳定显示。

已知关键事实：

- 原生 block 的 `0x2` delta flag、`0x400` 格式 flag 不能简单清除或伪造；
- 原生 position/normal 流可能压缩编码，`AI.build_vbuf` 写的是未压缩 raw tag；
- 任意替换 body/track 的完整写回路径仍属不稳定区。

### 11.3 推荐最小流程

```text
1. 从目标单位的高模/已有 Big Mek 部件开始
2. 不改变原 skeleton / material / subpart 结构
3. 用游戏内已有部件拼装车体/炮塔/武器
4. 生成接管原路径的 mesh_diy.dat
5. install_build.py --pack 安装
6. 启动游戏 → 兵工厂 → 选中目标单位确认显示
7. 退出后 restore pristine
```

### 11.4 建模规则

- 坐标：X 前后，Y 左右，Z 上
- 车体：`chassis`
- 炮塔：`tourelle_01..05`
- 武器：`axe_canon_01..`、`canon_01..`
- 负重轮：`roue_elev_d/g1..9` + `roue_d/g1..17`
- 履带：`chenille_droite/gauche_01..02`
- 顶点 BlW 4×u8、BlIdx 4×u8 局部骨骼索引
- 硬表面通常 1 个有效骨骼、权重 1.0
- 子网格材质决定 SkinningRemapping
- 高/中/低 LOD 需要各自验证，不能假设骨架一致

### 11.5 已知限制

- 任意 Blender 拓扑不能可靠导入
- 不支持自定义 skeleton pack
- 高/中/低 LOD 尚未批量验证
- 多炮塔/多轮数只验证了命名规则，未做全量模型回归
- 新单位路径/NDF 注册未完成


## 12. 任意 Blender OBJ 导入与全新路径（2026-12-02 实测）

### 12.1 任意 Blender OBJ 正确显示

流程：

1. 用 Blender 生成/导出一个完整低模 OBJ（车体/炮塔/火炮/轮子/履带）；
2. 选择目标单位的 high body 子网格；
3. 位置流必须使用 **delta 编码**：
   - position block 保留 `0x2` delta flag；
   - `q[i] = (q[i] - q[i-1]) & 0x7FFF`；
   - inline base 使用 raw base 流；
4. 单 subpart collapse 时，把选中 body 的 `SingleMaterialMeshes` 记录复制到第一个 slot；
5. `MultiMaterialMeshes` 设为 `(start, 1)`；
6. 安装测试。

已验证命令：

```bash
python tools/bigmek_obj_inject.py \
  --obj exported/model3d/selfmade_tank.obj \
  --target "t-80u\t-80u" --subpart 1 --uv-center \
  --out-spk exported/model3d/_selfmade_body2.spk \
  --out-dat exported/model3d/_selfmade_body2.dat
```

需要设置：

```text
BIGMEK_DELTA_POS=1
APOC_KEEP_POS_DELTA=1
```

验证截图：`exported/ui_selfmadebody2_armory.png`
模型：`exported/model3d/selfmade_tank.obj`（384 顶点/708 三角）

### 12.2 全新路径模型

不要用 `add_new_model.py` 的“追加 skeleton”路线；历史验证过的完整路线是
`tools/newpath_install.py`。

必须同步 **4 处**：

1. `mesh_all.spk`：新路径 mesh 节点；
2. `skeleton_all.spk` + `skeleton_us.spk`：把 donor 叶子名同长度改成新叶子；
3. 每一层 NDF：ASCII STRG + **OBJE 段 UTF-16 wide** 两份名称；
4. 每层 `texobject.ndfbin` 中引用旧路径的条目。

实测命令（T-80U → T-80X，新路径）：

```bash
python tools/newpath_install.py build --build-mesh \
  --old-ascii "GameData:/Assets/3D/Units/URSS/T-80U/T-80U.Ase2NdfBin" \
  --new-ascii "GameData:/Assets/3D/Units/URSS/T-80U/T-80X.Ase2NdfBin" \
  --old-leaf "t-80u.ase2ndfbin" --new-leaf "t-80x.ase2ndfbin" \
  --anchor "assets\3d\units\urss\t-80u" \
  --donor "usmc\lav_25\lav_25.ase2ndfbin"

python tools/newpath_install.py install
python tools/newpath_install.py test
python tools/newpath_install.py restore
```

验证：

- 新路径：`assets\3d\units\urss\t-80u\t-80x.ase2ndfbin`
- T-80UK 卡面显示 donor LAV-25 模型
- 截图：`exported/ui_newpathsuccess_armory.png`

### 12.3 关键失败案例

- 只改 NDF ASCII：卡片崩，因 OBJE UTF-16 wide 未注册；
- 只追加 skeleton 节点：仍崩，需同长度改名；
- 用 `add_new_model` 旧路线：新路径加载崩溃；
- 任意 OBJ 位置写绝对值：巨大黑色/灰色墙面；
- 单 subpart 只改 count 不复制 record：模型不可见。

### 12.4 已知限制

- 自建 OBJ 仍继承目标 T-80U 的材质、skeleton、BlW/BlIdx；
- 不支持自定义 skeleton；
- 新路径模型使用 donor 几何/材质；
- 高/中/低 LOD 未批量验证；
- 所有测试必须备份并恢复游戏文件。


## 12. 骨骼（skeleton）系统：新增 block / 新路径 / 新 sk_idx

### 12.1 skeleton pack 布局

skeleton_all.spk / skeleton_us.spk 与普通 mesh pack 共用 SPK v7 头部和 section 表，
但 header +176 起是 skeleton 专用数据：

```text
+176 u32 skeleton_table_offset
+180 u32 skeleton_table_size
+184 u32 skeleton_count
+188 u32 skeleton_block_base (绝对文件偏移)
+192 u32 skeleton_block_bytes
```

表项：

```text
u32 block_offset  (相对 block_base)
u32 block_size
```

block 布局：

```text
+0  u32 version = 1
+4  u32 bone_count
+8  u32 matrix_offset
+12 u32 parent_offset
+16 u32 remap_offset
+20 u32 name_offset
+24 u32 matrix_bytes = bone_count * 144
+28 u32 parent_bytes = bone_count * 4
+32 u32 remap_bytes  = bone_count * 4
+36 u16[bone_count] name_lengths
matrix: bone_count * 3 * 48 bytes (world / local / inverse bind)
parents: bone_count * u32
remap:   bone_count * u32
names:   concatenated name bytes + trailing NUL (按 4 字节对齐补齐)
```

路径节点在 skeleton pack 的 Dictionary 中；`sk_idx` 是 u16，位于节点 raw
offset +38（按 `spk_dict` 的节点起点 + 38）。引擎按 mesh 路径 / skeleton
dictionary 节点解析骨架，不依赖 mesh 节点的 sentinel skeleton_index。

### 12.2 工具

```text
tools/skeleton_lookup.py          查 sk_idx / block / 名称
tools/skeleton_tree.py            解析 block 骨名/父子/矩阵
tools/skeleton_add_block.py       克隆一个 block，追加到表尾，更新 header 188/192
tools/skeleton_rename_inplace.py  同长度原地改 skeleton 路径叶/目录 + patch sk_idx
tools/skeleton_custom_block.py    重建 block（加骨/改名）后追加并重指表项
tools/mesh_rebind_bone.py         改 mesh vertex 的 BlIdx（支持整块/局部绑定）
tools/newpath_install.py          新路径 builder/installer（mesh + skeleton + NDF + texobject）
```

### 12.3 最小可复现流程（M1 ABRAMS 默认卡组单位）

```python
# 1) 建新路径（M1_Abrams -> M1_Abramx，同长度）
python tools/newpath_install.py build --build-mesh ^
  --old-ascii "GameData:/Assets/3D/Units/US/M1_Abrams/M1_Abrams.Ase2NdfBin" ^
  --new-ascii "GameData:/Assets/3D/Units/US/M1_Abrams/M1_Abramx.Ase2NdfBin" ^
  --old-leaf "m1_abrams.ase2ndfbin" --new-leaf "m1_abramx.ase2ndfbin" ^
  --anchor "assets\3d\units\us\m1_abrams" --donor "us\m1_abrams\m1_abrams.ase2ndfbin"

# 2) 克隆 M1 skeleton block 到新 sk_idx
python tools/skeleton_add_block.py exported\_newpath_build\skeleton_all.spk exported\_m1_custom_skel_all.spk 3323
python tools/skeleton_add_block.py exported\_newpath_build\skeleton_us.spk  exported\_m1_custom_skel_us.spk  2001

# 3) 把新路径 skeleton 节点 sk_idx 改成新 block（3540 / 2127）
python tools/skeleton_rename_inplace.py ...  # 或按路径节点 offset+38 写 u16

# 4) 用新 mesh pack + 自定义 skeleton pack 拼 dat
python tools/dat_splice_multi.py exported\ZZ_1_131544.orig exported\_m1_customskel.dat ^
  "pc\mesh\pack\gfxdescriptor\mesh_all.spk" exported\_newpath_build\mesh_all.spk ^
  "pc\mesh\pack\gfxdescriptor\skeleton_all.spk" exported\_m1_custom_skel_all_path.spk ^
  "pc\mesh\pack\gfxdescriptor\skeleton_us.spk"  exported\_m1_custom_skel_us_path.spk

# 5) 安装 NDF 层 + 打包，启动 → 遭遇战 → 单位面板 → CMD M1 ABRAMS
python tools/newpath_install.py install
```

### 12.4 已验证结果

- M1 新路径 `assets\3d\units\us\m1_abrams\m1_abramx.ase2ndfbin`
- M1 新 skeleton block 60 骨，新 sk_idx 3540 / 2127
- 遭遇战单位面板 CMD M1 ABRAMS 卡面正常显示
- 双击卡片→地图部署成功（资金 1165→1005）
- 部署后单位可见、可选中、可移动
- 运动截图：`exported/ui_m1move_1.png`、`ui_m1move_2.png`、`ui_m1move_3.png`
- 卡面：`exported/ui_m1customskel_card.png`

### 12.5 失败案例（务必记录）

1. `skeleton_patch_leaf.py` 用 `rebuild_preserve` 重建 skeleton dictionary
   → 文件布局变化 → 游戏卡在“载入中”，不可用。
   必须使用同长度原地改名。
2. skeleton_all 的 M1 路径使用**目录节点压缩**：
   `\m1_abrams` + 子节点 `.ase2ndfbin`；只匹配完整 leaf 会失败。
   需要在目录节点上做同长度改名 fallback。
3. 直接增加第 50 根骨（`custom_gun`）：
   skeleton block 能载入，但模型不可见；新增骨骼还需要同步
   mesh 的 BlIdx / BlW / SkinningRemapping。
4. 骨骼矩阵三组（world/local/inverse bind）不能随意复制/平移：
   - 把全部顶点绑到自定义骨并复制 chassis 矩阵 → 巨大黑色面；
   - 卡面静态渲染下部分矩阵改动可能被 bind pose 覆盖；
   - 运动验证必须在战斗/部署中做，不能只看兵工厂卡面。

### 12.6 安全约束

- 任何 skeleton pack 修改前先备份 `skeleton_all.spk` / `skeleton_us.spk`；
- 改名必须同长度，禁止重建 dictionary/section；
- 新增 block 必须同步 header +180/+184/+188/+192；
- 最后执行 `newpath_install.py restore`，并校验 pristine。
