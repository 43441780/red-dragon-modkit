# Wargame: Red Dragon 数据与模型格式逆向笔记

本目录（`tools/`）是本次对红龙（Wargame: Red Dragon, Epic 版）资源容器的解包工具集与格式文档。
所有结论都基于实测（游戏文件 `D:\Program Files\Epic Games\WargameRedDragon`），不是猜测。

---

## 1. 容器：`.dat`（edat v1/v2）

游戏数据在 `Data\WarGame\PC\<depot>\*.dat`，单个最大 4 GB（`ZZ_3a.dat`）。

```
header (65 bytes, packed):
    char magic[4]      "edat"
    u32  version       1 / 2
    u8   checksum[16]
    u8   skip          1 byte
    u32  dict_offset
    u32  dict_length
    u32  file_offset   数据区起点（通常 0x2000）
    u32  file_length
    u32  unknown
    u32  padding       0x2000
    u8   checksum2[16]

dictionary: 记录流, 首字段 i32 group_id
    group_id == 0  -> 文件记录
        u32 entry_size
        i64 offset      相对 file_offset
        i64 size
        u8  md5[16]
        zstr name
        若 len(name) 为偶数则 1 字节对齐
    group_id > 0   -> 目录/前缀记录
        u32 entry_size   （非 0 时表示该节点的结束位置 = 记录起点 + entry_size）
        zstr name
        若 len(name) 为偶数则 1 字节对齐
```

要点：目录名是**前缀树**（`assets\` + `3d\` + ...），文件记录里的 name 往往只是后缀
（例如 `assets\3d\` + `b` + `areundotumpro3.ttf`），拼起来才是完整路径。这也是早期工具
解出来的路径全乱的原因。

实测：`ZZ_1.dat` 14 391 个文件（8 322 个 ndfbin、98 个 package、84 个 mesh/spk），
`ZZ_2/3a/3b.dat` 全是 TGV 贴图（758 + 3 233 + 2 131），`Data.dat` 是字体和过场视频。

工具：`tools/edat.py`（list / tree / extract / extract-all）。

---

## 2. NDF 数据库：`CNDF`（编译后的 NDF）

主库：`pc\ndf\patchable\gfx\everything.ndfbin`（1.58 MB，解压后 21 MB），
`Data\WarGame\PC\131544\NDF_Win.dat` 内。

```
header (0x28):
    char magic[4]      "EUG0"
    u32  zero
    char tag[4]        "CNDF"
    u32  flags         0x80 = body 为 zlib 压缩（前面有 4 字节长度）
    u64  footer_offset
    u64  header_size
    u64  uncompressed_size

footer "TOC0" at footer_offset:
    char magic[4]
    u32  entry_count
    each: { char name[8]; i64 offset; i64 size }
    实测段：CHNK / CLAS / PROP / STRG / TRAN / TOPO / IMPR / EXPR / OBJE

CLAS:  { i32 len; char name[len]; }  * 375
PROP:  { i32 len; char name[len]; u32 class_id; }  * 1996
STRG:  { i32 len; char text[len]; }  * 30 362
TRAN:  { i32 len; char text[len]; }  * 16 219
OBJE:  i32 class_id, 然后 (u32 prop_id, value) ... 直到 0xABABABAB
CHNK:  u32 ?, u32 object_count   （实测 126 019）
```

value 编码（`NdfType`）：

| 值 | 类型 | 长度 |
|---|---|---|
| 0x00 | Bool | 1 |
| 0x01 | Int8 | 1 |
| 0x02 / 0x03 | Int32 / UInt32 | 4 |
| 0x05 / 0x06 | Float32 / Float64 | 4 / 8 |
| 0x07 / 0x1C | TableString / TableStringFile | 4（STRG 下标） |
| 0x08 | WideString | u32 长度 + UTF-16 |
| 0x09 | Reference（后跟真实类型） | 4 |
| 0x0B | Vector3 | 12 |
| 0x0D | Color32 | 4 |
| 0x11 / 0x12 | List / MapList | u32 个数 + 元素 |
| 0x13 | Long | 8 |
| 0x14 / 0x1E | Blob / ZipBlob | u32 长度 + 数据 |
| 0x18 / 0x19 | Int16 / UInt16 | 2 |
| 0x1D | LocalisationHash | 8 |
| 0x22 | Map | key + value 递归 |
| 0xAA… | TransTableReference | 4（TRAN 下标） |
| 0xBB… | ObjectReference | 8 = (instanceId, classId) |
| 0xEE… | Unset | 0 |

工具：`tools/ndf.py`（info/classes/strings/objects）、`tools/ndfq.py`（按类查询，字符串已解析）、
`tools/ndf_dump.py`（整库导出 JSONL）。

实测 `everything.ndfbin`：375 类、1 996 属性、30 362 字符串、126 019 个实例。
最常见的类：`TDepictionDescriptor` 15 909、`TModuleSelector` 10 918、
`TResourceMultiMaterialMesh` 10 871、`TUniteDescriptor` 2 641。

---

## 3. 本地化：`TRAD`（.dic）

```
char magic[4] "TRAD"
u32  entry_count
each: { u64 hash; u32 offset; u32 length; }   // 16 bytes
text at offset, UTF-16LE, length 个单位（2*length 字节）
```

工具：`tools/trad.py`。

---

## 4. 模型容器：`.spk`（MESH / PCPC，version 7）

模型都在 `pc\mesh\pack\**\*.spk`；单位模型集中在
`pc\mesh\pack\gfxdescriptor\mesh_all.spk`（118 MB，5 591 个 mesh），
骨架在 `skeleton_all/us/ger/common.spk`。

```
header (0x30):
    char magic[4]      "MESH"
    char platform[4]   "PCPC"
    u32  version       7
    u32  file_size
    u8   md5[16]
    u32  header_offset
    u32  header_size        （= 数据区起点）
    u32  content_offset
    u32  content_size

sub header at 0x30:
    u32 mesh_count
    11 × { u32 offset; u32 size; [u32 count] }
       Dictionary / VertexTypeNames / MeshMaterial / KeyedMeshSubPart /
       KeyedMeshSubPartVectors / MultiMaterialMeshes / SingleMaterialMeshes /
       Index1DBufferHeaders / Index1DBufferStreams(无 count) /
       Vertex1DBufferHeaders / Vertex1DBufferStreams(无 count)
```

### 4.1 字典（mesh 表）

与 edat 同款前缀树。文件记录：

```
i32 group_id == 0
u32 entry_size
float bbox_min[3], bbox_max[3]
u32 flags
u16 multi_material_mesh_index
u16 skeleton_index
zstr name        （若 len 为偶数则补 1 字节）
```

### 4.2 索引

- `MultiMaterialMeshes`：每项 4 字节 = (u16 start, u16 count)，指向 SingleMaterialMeshes。
- `SingleMaterialMeshes`：每项 12 字节 = (u16 mesh_idx, u16 sub_idx, u16 index_buffer, u16 vertex_buffer, u16 material, u16 0xCDCD)。
  注意第 3 个字段是**索引缓冲**、第 4 个是**顶点缓冲**（早期我搞反了）。

### 4.3 顶点格式

`VertexTypeNames` 每项 260 字节：4 字节 + 256 字节 ASCII 名，例如：

```
TVertex__Position_3f__NormalIn01_4ubn__TexCoord0_2wn__TexPackedAtlas0_4ubn        (24 B)
TVertex__Position_3f__NormalIn01_4ubn__BlW_4ubn__BlIdx_4ub__TexCoord0_2wn__...   (32 B)
TVertex__Position_3f__NormalAndChenilleIndexIn01_4ubn__BlW_4ubn__BlIdx_4ub__...  (32 B)
```

字段含义：`Position_3f` = 3×float32；`NormalIn01_4ubn` = 4×uint8 归一化；
`BlW` 骨骼权重 4×uint8；`BlIdx` 骨骼索引 4×uint8；`TexCoord0_2wn` = 2×int16 /32767；
`TexPackedAtlas0_4ubn` = 4×uint8。

### 4.4 顶点/索引缓冲头（各 16 字节）

```
u32 offset      // 在对应 stream 内的偏移
u32 size        // 字节数
u32 count       // 顶点数 或 索引数
u32 type        // 0/1/2 = 顶点格式索引；最高 2 位 0xC0000000 = 压缩
```

### 4.5 索引缓冲（已完全解开）

每个 block = `u32 uncompressed_size` + **zlib** 流，解压后是 u16 数组，且是
**delta 编码**：`index[i] = (index[i-1] + raw[i]) mod 65536`，累加后即得 0..N-1 的索引。

### 4.6 顶点缓冲

- **未压缩**（type 高 2 位为 0）：直接按 stride 24/32 解析，float 位置 + 归一化法线/UV。
  已用包围盒交叉验证（解码出的 min/max 与字典 bbox 完全一致）。
- **压缩**（type 高 2 位为 0xC0000000）：`Vertex1DBufferStreams` 里是一个 `VBUF` 块：

```
"VBUF" u16 version=8 ...
若干 "SUBP" 子块:
    "SUBP"
    u16 12
    u16 type
    u32 ...
    u32 0
    u32 payload_size        // 该子块总大小 = payload_size + 20
    u32 tag                 // 0x00901401 / 0x00081401 / 0x000D1401 ...
    u32 count
    u16 scale               // 32767
    float bbox[6]
    ...
    payload
```

  实测：positions 子块的 payload 前 3 个 int16 是**首个顶点的绝对量化坐标**，
  之后每个顶点存的是「当前顶点 − 某个已解码邻接顶点」的差，负值以 `+32768`（15 bit）
  方式存放，即：

  ```
  q[j] = q[base(j)] + (s >= 16384 ? s - 32768 : s)
  ```

  用同一 mesh 的未压缩版本（`vegetationasie.spk` 里同一路径）逐顶点对照，
  前 15 个顶点的 (解码值, base) 全部精确命中：

  ```
  j :  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
  base: 0  1  1  3  4  1  6  7  8  8  9  8 10 13 14
  ```

  也就是说**顶点数组顺序就是 0..N-1**，但预测基准不是简单的 j-1，而是由
  **索引缓冲的三角形邻接关系**决定（新顶点从同三角形里已解码的邻点取基准）。
  统计 476 个顶点的 base 偏移：`j-1` 273 次、`j-2` 105 次、`j-4` 50 次、
  `j-5` 35 次、`j-3` 9 次（其余 3 个因顶点重合无法唯一判定）。
  基准永远落在「最近 5 个已解码顶点」内。

  已量化验证的候选规则（`tools/predictor_lab.py`，以未压缩版本为基准）：

  | 规则 | 命中率 |
  |---|---|
  | 上一顶点（j-1 链式） | 57.5% |
  | 上一三角形共享边的**第二个**端点 | **79.2%** |
  | 上一三角形共享边的第一个端点 | 51.8% |
  | 已解码邻点中下标最大者 | 72.2% |

  另外验证过：该 mesh 的三角形之间**很少共享边**（顶点被大量复制，本质是
  三角形汤），所以按边做 strip 遍历的方案行不通；基准选择应该还依赖一个
  顶点缓存（LRU）状态。用 4/8/16/32 项的 LRU 缓存模拟索引流可以看到
  **基准 99% 落在缓存里**，而且集中在「最老」的几个槽位
  （缓存 4 项时：最老槽 217 次、次老 148、第三 85、最新 20），
  说明基准是从一个「即将被淘汰」的顶点队列里选的，差的最后 20% 就在这个
  淘汰规则上。

  工具 `tools/predictor_lab.py` 可以拿任意「同时存在于未压缩包和 mesh_all 里」
  的 mesh 当标准答案，继续试验新规则。

  结论：编码规则已经全部确定，只差把「选哪个邻点做基准」的遍历规则补全；
  索引缓冲（已能完整解码）应该足以复现该遍历。归一化坐标到 bbox 的映射已验证正确。

### 4.7 已确认可用的部分

| 数据 | 状态 |
|---|---|
| edat 容器解包 | ✅ 全部 6 个 ZZ + Data.dat |
| NDF 解析 / 导出 | ✅ 375 类、126 019 对象 |
| SPK 目录 / mesh 表 / bbox | ✅ 5 591 个 mesh 全部可列出 |
| 未压缩顶点 + 索引 | ✅ 已导出 OBJ 并渲染验证 |
| 压缩顶点（单位模型） | ⚠️ 结构已定位，delta 规则部分解开，预测器待续 |
| 骨架 / 动画 | ⏳ 未开始 |
| 材质 / 贴图绑定 | ⏳ 部分（`MeshMaterial` 段是内嵌 NDF） |

---

## 5. 贴图：`.tgv`

贴图在 `ZZ_2/3a/3b.dat`（758 + 3 233 + 2 131 个），路径形如
`pc\texture\assets\2d\...\xxx.tgv`，魔数是版本号 2。

```
u32 version
i32 is_compressed
u32 width, height
u32 image_width, image_height
u16 mip_count
u16 pixel_format_len
char pixel_format[pixel_format_len]   // "DXT5_SRGB" / "A8R8G8B8_LIN" / ...
pad to 4
u8  checksum[16]
u32 offsets[mip_count]
u32 sizes[mip_count]
mips（顺序存放，各自 4 字节对齐）：
    if is_compressed: "ZIPO" + u32 mip_width + zlib 数据
    else: 原始数据
```

工具 `tools/tgv.py` 直接转成 DDS（DXT1/DXT3/DXT5 用 FourCC，A8R8G8B8/X8R8G8B8/L8/A8 写掩码）。
实测 1024×1024 DXT5_SRGB、9 级 mip 转换后 Pillow 能正常打开。

材质里的贴图名在 SPK 内嵌的 `MeshMaterial` NDF 里（`TMeshMaterial` 的
`Textures` → `ZZ:/PC/TextureGroup/.../TSCxxx_*.png`），要再经过 texturegroup
映射到具体 .tgv，暂未接起来。

---

## 6. 工具用法

```bat
set PY=C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe

rem 列容器 / 解包
%PY% tools\edat.py <file.dat> list --filter ndfbin
%PY% tools\edat.py <file.dat> extract "pc\ndf\patchable\gfx\everything.ndfbin" out.ndfbin

rem NDF
%PY% tools\ndf.py out.ndfbin info
%PY% tools\ndfq.py out.ndfbin TUniteDescriptor --limit 5
%PY% tools\ndf_dump.py out.ndfbin everything.jsonl

rem 模型
%PY% tools\spkmesh.py            (库)
%PY% tools\export_obj.py <file.spk> --out exported\xxx --limit 10
%PY% tools\render_preview.py <file.spk> <mesh 名子串> preview.png
```

Python 依赖：numpy、Pillow（已随 DSH 运行时提供）。

---

## 修正：段落偏移的坐标系（重要，2026-11 实测）

**TOC0 段落表里的 offset 是「含 40 字节文件头」的绝对偏移**，直接索引 header + 解压后 body 这个连续缓冲区。

如果把 body 单独取出来再按这些偏移切片，必须先减去 header_size：

`python
body_off = toc_off - 40
`

踩坑记录：按错误解释解析 STRG 会得到 30,361 条字符串（首条 Artillerie），按正确解释是 **30,362 条（首条 Char）**。两种解释都不会报错，只能通过和 	ools/ndf.py 的结果逐条比对发现。

## 修正：STRG 的真实格式

`
STRG = 连续的 <u32 长度><数据>，没有 NUL 分隔，也没有 8 字节头
`

早期按 NUL 分割得到 91,088 条字符串全是假的。

## 补充：属性值的字节偏移

	ools/ndf.py 的 Value 现在记录 off（值的负载起始偏移，同样在含文件头坐标系里）与 length。标量可以原地改写，不需要重新序列化。

## 补充：对象记录是自包含的

`
对象 = i32 class_id + [u32 prop_id, value]* + 0xABABABAB
`

因此可以整段复制来克隆对象（见 	ools/ndf_build.py 的 clone_object），复制体内部引用依然有效。

## 补充：对象引用是二元组

T_OBJECTREF 的值是 (对象号, 序号) 两个 u32，不是单个整数。只取第一个即可定位对象。

## 补充：模块被选择器包了一层

单位的 Modules 里每一项是 TModuleSelector，真正的描述符在它的 Default 属性里。
