# 红龙模型格式参考（字节级）

> 全部结论都经过与游戏数据交叉验证：Unicorn 里跑引擎自己的解码函数、GPU dump 逐
> 顶点比对、渲染截图、结构 diff。逐条的证据在 `SKELETON_SKINNING.md`、`LZPLUS_SOLVED.md`、
> `MODEL_INJECTION.md` 里。

---

## 1. 容器：`.dat`（edat）

```
+0    "edat"
+4    u32 version
+8    16 bytes
+25   u32 dict_offset   +29 u32 dict_len   +33 u32 file_off   +37 u32 file_len
+41   u32 (保留, 0)     +45 u32 pad
+49   16 bytes  md5(字典区)
```

校验式：`file_off + file_len == 文件大小`，否则游戏弹 "Corrupted installation detected"。

> 坑：`edat_write.py` 早期把新长度写到偏移 41（保留字段），37 没动 → 必报损坏。已修。

游戏读**版本号最高**的 depot：`Data\WarGame\PC\130278\131544\ZZ_1.dat`（6142 个网格）。

---

## 2. 网格包：`.spk`（MESH / PCPC v7）

```
+0    "MESH" + "PCPC"
+8    u32 version = 7
+12   u32 file_size
+16   16 bytes
+32   u32 header_offset, header_size, content_offset, content_size
+48   u32 mesh_count
+52   11 个 section 条目（8 或 12 字节：offset, size[, count]）
```

section 顺序：

```
Dictionary, VertexTypeNames, MeshMaterial, KeyedMeshSubPart, KeyedMeshSubPartVectors,
MultiMaterialMeshes, SingleMaterialMeshes, Index1DBufferHeaders, Index1DBufferStreams,
Vertex1DBufferHeaders, Vertex1DBufferStreams
```

骨架包（`skeleton_*.spk`）在 **+176** 处还有一组字段，其中包含骨架偏移表。

### 2.1 字典（嵌套路径树）

```
group == 0  网格节点：
    u32 entry_size
    6 × f32 bbox (min.xyz, max.xyz)
    u32 flags              (1 = 车辆/有骨架)
    u16 multi_material_index
    u16 skeleton_index
    zstring name           (长度偶数时补 1 字节对齐)
group != 0  路径节点：
    u32 entry_size, zstring name
```

**不变量**：几何必须落在 bbox 内（随机 200 个网格 200/200 成立）。

### 2.2 子部件表

```
MultiMaterialMeshes: u32 count，每条 4 字节 = (u16 start, u16 count)
SingleMaterialMeshes: u32 count，每条 12 字节 =
    (u16 mesh_idx, u16 material_idx, u16 ibuf, u16 vbuf, u16 0xFFFF, u16 0xCDCD)

材质 id = material_idx + 1     （NDF objects[0] 是容器，材质 id 从 1 开始）
```

### 2.3 索引缓冲

```
头：(u32 offset, u32 size, u32 count, u32 type)
数据：u32 解压后字节数 + zlib(u16 增量流)
还原：index[i] = cumsum(delta)[i] mod 65536
```

### 2.4 顶点缓冲（VBUF）

```
"VBUF"
u32 flags   = (stride << 24) | 0x00A10008
u32         = 0x02000000 | (block_count << 8)
u32 inline_len
inline 基准码流（自身也是 LZ 流）
[对齐 4]
SUBP × block_count（逐块 4 字节对齐）
```

inline 基准码流：

```
u32 tag = (N << 16) | 0x1401     N 带 0x80 表示未压缩
u32 count
数据：每个顶点 1~2 字节（0x00 = 基准取前一个顶点）
```

SUBP 块：

```
"SUBP"
u16 12
u16 (0x0300 | comp)             comp: 2=3×u16  4=4×u8  6=2×u16
u32 flags = (属性字节偏移 << 24) | (元素字节数 << 8) | (delta?2:0)
u32 0
u32 payload_size
payload
```

payload：

```
u32 tag = 01 14 (0x80|N) 00     位置 N=0x10，u8 N=0x08，UV N=0x0D，BlIdx 用 N=0x06
u32 count
数据
```

### 2.5 顶点类型

```
0  0xC0000000  stride 24  Position_3f + NormalIn01_4ubn + TexCoord0_2wn + TexPackedAtlas0_4ubn
1  0xC0000001  stride 32  上面 + BlW_4ubn + BlIdx_4ub
2  0xC0000002  stride 32  蒙皮 + chenille 索引
```

| 属性 | 静态(24) | 蒙皮(32) | 解码 |
|---|---|---|---|
| 位置 | +0 | +0 | 掩码 u16（15/14/13 位）+ bbox 6f（payload 字节 2 起）+ 15 位补码增量，`q/mask*(hi-lo)+lo` |
| 法线 | +12 | +12 | 4×u8 → `/127.5 - 1`，归一化 |
| BlW | — | +16 | 4×u8，和 = 255 |
| BlIdx | — | +20 | 4×u8，每顶点只用第 1 个 |
| UV | +16 | +24 | 2×u16，**10 位**（回绕 1024），`/1024` |
| atlas | +20 | +28 | 4×u8 = (u0, v0, du, dv)，`uv' = (origin + uv*(span+1))/256` |

`[0,0,255,255]` 时 atlas 映射退化为恒等（这就是普通单位看不出这个属性的原因）。
共享图集（`*_low` LOD，8×8=64 格）靠它选格子。

---

## 3. 材质与贴图

```
TMeshMaterial:
    MaterialName        Chassis / Gauche / droite / Arme_1 ...
    MaterialType        Standard
    TechniqueName       standard
    Textures            槽位 → 路径
    ParameterDico       （车辆里都是空）
    SkinningRemapping   （车辆里都是空）
```

贴图槽位：`CombinedDSTexture`（主漫反射）、`CombinedDATexture`（去饱和变体）、
`CombinedDASTexture`（履带/左右细节）、`diffuseTextureNoAlpha`（通用）。

路径映射：`ZZ:/PC/TextureGroup/Assets/3D/...png` → `pc\texture\assets\3d\...tgv`。

**注意**：红龙的车辆贴图是**灰度 albedo**，颜色由运行时染色。

---

## 4. 骨架包

```
Dictionary：mesh 路径 → sk_idx（0..3169，共 3170 个唯一值）
blocks：字典之后**连续排列**，一个 sk_idx 一块
```

骨架块（以 T-80 为例，7,744 字节）：

```
+0      u32 a, u32 b            （14, 15；具体含义未定）
+8      char names[]            枢轴名，**直接拼接无分隔符**
+~473   u16 名字长度表（44 条）
+600    3×u16 + u32
+608    **142 个 48 字节的 3×4 仿射矩阵**
          (m00,m01,m02,tx)(m10,m11,m12,ty)(m20,m21,m22,tz)
          135/142 是单位旋转
          结构 = 三组首尾镜像：48 + 46 + 48
          偏移 94 处平移完全取反（46/48 匹配），偏移 95 处旋转相同（44/47）
+7468   (骨索引, -1) 成对表
+7568   44 个 u32 骨索引表
```

**枢轴名（44 个，完整）**：

```
chassis, fake, fx_stress_01, fx_stress_02,
roue_elev_d1, roue_d1, roue_elev_d8, roue_d8,
roue_elev_g1, roue_g1, roue_elev_g8, roue_g8,
tourelle_01, axe_canon_01, canon_01, fx_tourelle1_tir_01,
chenille_droite_01, fx_fumee_chenille_d1, chenille_gauche_01, fx_fumee_chenille_g1,
roue_elev_d2..d7, roue_d2..d7, roue_elev_g2..g7, roue_g2..g7
```

（`roue`=车轮、`chenille`=履带、`tourelle`=炮塔、`canon`=炮管、`axe`=轴、`fx_*`=特效挂点）

**前 16 个名字与骨骼号一一对应**（网格实测验证过：0=chassis、12=tourelle_01、
14=canon_01、5/7/9/11=四个轮位），第 17 个起错位，说明中间还有一张重排表。

**骨架共享**：3170 个骨架，平均被 1.76 个网格引用，最多 27 个 —— 按单位族共享。

---

## 5. 蒙皮语义（结论）

| | 载具 | 步兵 |
|---|---|---|
| 每顶点骨骼数 | 1（刚性）| 最多 4（平滑，实测 86% 刚性 / 14% 平滑）|
| BlW | `[255,0,0,0]` | 混合（如 191/64、127/128）|
| 骨骼号作用域 | **每个子部件独立**（履带子部件复用 0..13）| 同 |
| 绑定位姿 | 模型本身（顶点已是模型空间坐标）| 同 |
| 动画 | 无（程序化驱动）| `.baf` |

履带子部件用的骨骼是 0..13（车体 + 各轮仰角枢轴），也就是履带绑在负重轮上。

---

## 6. 动画：`.baf`

全游戏只有 **46 个**，全在 `pc\animation\pack\gfxdescriptor_common.apk`，全是步兵
（fusilier 43 / driver 3 / pilot 1 / tireur 1）。其余 48 个 `.apk` 都是空容器。

```
+0    u32 version = 15
+4    f32 帧率/时长
+8    u16 帧数, u16 骨骼数
+12   u32 28                    （分区表起始）
+16   u32 ×3 分区偏移
+28   u32 ×骨骼数 骨骼条目偏移（步长 56）
每骨骼 56 字节：u32×7 + u32×3 + u32 + 3×f32
```

浮点数据区里有大量模长为 1 的三元组（如 `0.9849, 0.1730, 0.0`），旋转用四元数存，
但分量顺序/步长未定。

---

## 7. 写回（外部模型注入）

```
1. 用 apoc_*.py 生成新 VBUF/IBUF（raw SUBP，delta 语义照抄原块）
2. 改 SingleMaterialMeshes / MultiMaterialMeshes（子部件数、buffer 索引）
3. 同步字典 bbox
4. dat_splice.py 原地替换 mesh_all.spk（更新长度字段 37、单文件 MD5、字典校验和）
5. install_dat.py 安装/还原
```

**必做的自检**：

```powershell
python tools\spk_diff.py extract\mesh_all_131544.spk exported\改后.spk
```

检查除目标之外的 vbuf/ibuf/字典是否被误改。曾经因为漏了一个条件判断，把全部 7265 个
顶点缓冲的 count 都覆盖成了同一个值 —— 游戏一进军械库就崩。

---

## 8. 抽样核验数据（文档结论的证据）

在 131544 网格包里随机抽 120 个子部件：

```
有 UV 的          120 / 120
atlas = 恒等      67   (56%)
atlas = 子矩形    53   (44%)      ← 接近一半的网格依赖 atlas 属性选图集格子
```

随机抽 200 个网格检查"几何是否落在字典 bbox 内"：

```
在 bbox 内 200 / 200    ← 这是一个严格不变量
```

静态网格（`C0000000`）的 atlas 实例：

```
asie_hetre_01_feuilles   atlas=[130, 158, 49, 49]   uv=[0.00, 1.00]
asie_hetre_02_feuilles   atlas=[  0, 195, 49, 49]   uv=[0.00, 1.00]
```

即每片树叶从共享植被图集里取 50×50 的一小块。

蒙皮抽样（360 个子部件）：

```
刚性（1 骨/顶点）  309 (86%)     平滑 51 (14%)
每顶点权重数：1→309, 2→23, 3→19, 4→9
每子部件骨骼数：最少 1，中位 8，最多 60
```
