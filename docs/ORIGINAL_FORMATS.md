# 引擎原始格式（不是转出来的格式）

> 目标：**按引擎自己的格式**读写资源，而不是转成 OBJ/PNG。
> 所有数值都来自 `tools\dump_model_original.py` 对 `mesh_all.spk` 的实际解析。

---

## 1. 模型不是"一个文件"，而是一组记录

`mesh_all.spk` 里没有"每个模型一个文件"的概念。一个模型 = 5 类记录的组合：

| 记录 | 大小 | 所在段 | 内容 |
|---|---|---|---|
| 字典节点 | 40 + 名字 | `Dictionary` | group/entry_size/bbox(6f)/flags/mm_idx/sk_idx/名字片段 |
| 多材质记录 | 4 B | `MultiMaterialMeshes` | `start`(u16), `count`(u16) |
| 单材质记录 | 12 B | `SingleMaterialMeshes` | owner, material, vbuf, ibuf, 0xFFFF, skeleton（各 u16） |
| 顶点缓冲头 | 16 B | `Vertex1DBufferHeaders` | stream_off, size, vertex_count, vtype |
| 索引缓冲头 | 16 B | `Index1DBufferHeaders` | stream_off, size, index_count, itype |

**实例：`assets\3d\units\usmc\lav_25\lav_25.ase2ndfbin`（第 5817 条）**

```
字典节点  offset=0x683fc  entry_size=60
  name        = '\lav_25.ase2ndfbin'
  bbox_min    = (-671.892, -273.342, -0.00003)
  bbox_max    = (699.309, 273.342, 608.439)
  flags       = 0x1
  mm_index    = 5817
  skeleton_idx= 52685 (0xcdcd = 无骨架)
多材质记录 [5817]      start=9407 count=1
单材质记录 [9407]      owner=5817 material=7677 vbuf=586 ibuf=6841 unk=0xFFFF sk=52685
顶点缓冲 [586]         stream_off=6341428 size=16104 vertex_count=3412 vtype=0xC0000001
索引缓冲 [6841]        stream_off=12274840 size=5656 index_count=692  itype=0xC0000001
```

## 2. 顶点格式（引擎自己声明）

`VertexTypeNames` 段里只有 3 条，就是全部顶点布局：

```
[0] TVertex__Position_3f__NormalIn01_4ubn__TexCoord0_2wn__TexPackedAtlas0_4ubn
[1] TVertex__Position_3f__NormalIn01_4ubn__BlW_4ubn__BlIdx_4ub__TexCoord0_2wn__TexPackedAtlas0_4ubn
[2] TVertex__Position_3f__NormalAndChenilleIndexIn01_4ubn__BlW_4ubn__BlIdx_4ub__TexCoord0_2wn__TexPackedAtlas0_4ubn
```

字段含义（按名字）：

| 片段 | 含义 |
|---|---|
| `Position_3f` | 3 × float32 位置 |
| `NormalIn01_4ubn` | 4 × uint8（0..255 映射到 0..1）法线 |
| `BlW_4ubn` | 4 × uint8 骨骼权重 |
| `BlIdx_4ub` | 4 × uint8 骨骼索引 |
| `TexCoord0_2wn` | 2 × 16 位（`wn` = wrapped normalized？）UV |
| `TexPackedAtlas0_4ubn` | 4 × uint8 打包图集参数 |
| `NormalAndChenilleIndexIn01_4ubn` | 法线 + 金属丝索引打包在一起 |

⇒ **静态模型用 [0]，蒙皮模型用 [1]/[2]。** 我们之前所有"改顶点数据"的实验，写的就是这些字段。

## 3. 顶点/索引流是**分块压缩**的，不是裸数组

`size / count` 不是整数（LAV：16104 / 3412 ≈ 4.72），因为流是**块压缩**的：

- `tools\subp_dump.py` / `subp_walk.py` / `subp_codec_stats.py` — 块结构遍历与统计
- `docs\SUBP_CODEC.md`（9 KB）、`docs\SUBP_DECODED.md`（17 KB）— 已解出块头、预测器与编码方式
- `tools\lzplus.py` / `re_find_lzplus.py` / `docs\LZPLUS_SOLVED.md` — LZ+ 压缩器

## 4. 材质：内嵌在网格包里的 NDF

`MeshMaterial` 段本身是一个完整的 **NDF 二进制**（`EUG0` + `CNDF`），里面有 8090 个 `TMeshMaterial`。
LAV 用的 `material=7677`：

```
MaterialName      = 'Standard_1'
MaterialType      = 'Standard'
TechniqueName     = 'standard'
ParameterDico     list(5)
Textures          list(1)          <- 贴图引用
SkinningRemapping list(20)         <- 20 条骨骼重映射（0..19）
```

⇒ 模型的"材质+贴图绑定+蒙皮重映射"都在这里，是 NDF 格式（见 `docs\NDF_FORMAT.md`）。

## 5. 贴图的原始格式

| 扩展名 | 格式 | 工具/文档 |
|---|---|---|
| `.tgv` | Eugen 自有纹理容器：头 + 像素数据（非 PNG） | `tools\tgv.py`、`tools\tex_render.py` |
| `.ppk` | 纹理**包**：5948 条记录、每条 24 B、64 位键 + 尺寸 + 偏移 | `exported\_ndfx\ppk_probe.py` |

## 6. 骨架

| 扩展名 | 格式 | 工具/文档 |
|---|---|---|
| `skeleton_all.spk` | 与网格包**同一套字典格式**，节点用 `sk_idx` 指向骨架；没有材质段 | `tools\spkmesh.py`、`tools\skeleton.py`、`docs\SKELETON_SKINNING.md`（42 KB） |

## 7. 相关文档与工具

| 文档 | 内容 |
|---|---|
| `docs\MODEL_FORMAT_REFERENCE.md` | 包/记录/缓冲的字段表 |
| `docs\MODEL_INJECTION.md` | 往既有网格注入几何的完整流程 |
| `docs\SKELETON_SKINNING.md` | 骨架、蒙皮、骨骼重映射 |
| `docs\NDF_FORMAT.md` | NDF 容器与对象/属性 |
| `docs\SUBP_CODEC.md` / `SUBP_DECODED.md` | 顶点流的分块压缩 |
| `tools\dump_model_original.py` | **一条模型在包里的全部原始字段**（本文档的数值来源） |
| `tools\spkmesh.py` | 包解析（字典/记录/缓冲/子部件） |
| `tools\ndf_edit.py` | NDF 读写 |
| `tools\extract_all.py` | 把 `.dat` 解成真实文件树 + manifest（**已验证 100% MD5**） |

---

## 8. 两点更正/补充（实测）

### 8.1 `VertexTypeNames` 段的真实布局

段大小 **772 = 4 + 3 × 256**：4 字节头（`00 01 00 00`）+ **3 个 256 字节槽**，
每槽是一个以 `\0` 结尾的字符串：

```
[0] $/M3D/System/VertexType/TVertex__Position_3f__NormalIn01_4ubn__TexCoord0_2wn__TexPackedAtlas0_4ubn
[1] $/M3D/System/VertexType/TVertex__Position_3f__NormalIn01_4ubn__BlW_4ubn__BlIdx_4ub__TexCoord0_2wn__TexPackedAtlas0_4ubn
[2] $/M3D/System/VertexType/TVertex__Position_3f__NormalAndChenilleIndexIn01_4ubn__BlW_4ubn__BlIdx_4ub__TexCoord0_2wn__TexPackedAtlas0_4ubn
```

（之前按"连续 z-string"解析才会出现空串，实际是固定 256 字节槽。）

### 8.2 `vtype` 字段不是裸索引，形如 `0xC0000001`

全包 5873 个顶点缓冲，`vtype` **全部**是 `0xC0000001`：

```
vtype=0xC0000001，平均每顶点字节数 = 6.04 / 6.25 / 6.39 / 6.48 / 8.71 / 55.5 ...
```

- 高 2 位 `0xC0000000` 像是标志位，低 32 位里的 `1` 指向 `VertexTypeNames[1]`（**带蒙皮的布局**）；
- 每顶点平均只有 **6~9 字节**，而布局[1] 裸数据应是 **32 字节/顶点**（12+4+4+4+4+4）
  ⇒ **顶点流确实是压缩的**，这也就是 `docs\SUBP_CODEC.md` 里那套分块编码。

⇒ 想"用引擎原格式新增模型"，必须做到三件事：
1. 写一条字典节点 + 一条 mm + 一条 single（已会做）；
2. 写一对 `Vertex1DBufferHeaders`/`Index1DBufferHeaders` 记录 + **对应的分块压缩流**；
3. 在 `MeshMaterial` 里写一条 `TMeshMaterial`（材质名/Technique/贴图/SkinningRemapping）并让 single 的 `material` 指过去。

