# 我们是如何解开红龙的数据包的

> **项目声明**：本项目由 **DSH（DeepSeek Harness，AI 编码代理）主导制作**，代码、文档与逆向工作绝大部分由 DSH 完成；作者本人对代码几乎不懂，只负责授权、需求方向与审核。项目仍在完善中，可能存在各种 BUG，请以实验性工具的心态使用，并先备份游戏文件与存档。

本文按"从外到内"的顺序说明《Wargame: Red Dragon》数据文件的格式，以及本工具
如何解析它们。所有结论都来自对游戏数据文件本身的逆向与交叉验证。**本项目基于 MIT 协议的
ModdingSuite 项目（Copyright (c) 2021 Ian Staples）的格式描述与实现进行 Python
重写/移植**；原项目完整 MIT 许可与声明见 `THIRD_PARTY_NOTICES.md`。

> 本文只描述"怎么读"，不包含任何游戏代码或游戏素材。
> 需要自备合法游戏副本；导出的资源请勿再分发。

---

## 1. 游戏目录与数据分层

```
<游戏目录>/
  WarGame3.exe
  Data/WarGame/PC/
    130278/                      # 版本层 1
      NDF_Win.dat                # 该层的 NDF 数据包
      ZZ_1.dat                   # 该层的网格/纹理包
      131544/                    # 版本层 2（更深、优先级更高）
        NDF_Win.dat
        ZZ_1.dat
```

- 每个版本层各有一对 `NDF_Win.dat`（逻辑数据）和 `ZZ_1.dat`（模型/纹理资源）。
- 引擎按"深者优先"加载：内层同名文件覆盖外层。所以 mod 只需要改动**最内层**的同名文件
  即可覆盖原版内容（本工具用 `config.active_layers()` 找到所有层）。
- `NDF_Win.dat` 里的逻辑数据是**按对象（object）id** 索引的；不同层之间对象 id 会整体
  偏移（层内对象数不同），这是为什么 mod 工具要按层分别处理。

两个 `.dat` 都是 **edat 容器**，内部文件有完整目录树、偏移、大小和 MD5。

---

## 2. edat 容器（`.dat`）

### 2.1 头部（65 字节）

```
+0   char magic[4]      "edat"
+4   u32  version       1 或 2（红龙为 2）
+8   u8   checksum_v1[16]
+24  u8   skip
+25  u32  dict_offset   目录区在文件中的偏移
+29  u32  dict_length   目录区长度
+33  u32  file_offset   数据区起点
+37  u32  file_length   数据区长度
+41  u32  unknown
+45  u32  padding
+49  u8   checksum_v2[16]
```

### 2.2 目录（Dictionary）

目录区是**前序遍历**的记录流，一条记录以 `i32 group` 开始：

```
group == 0 : 文件记录
  i32 group = 0
  i32 entry_size     （到本记录结尾的相对长度）
  i64 offset         （相对 file_offset 的数据偏移）
  i64 size
  u8  md5[16]
  zstr name          （NUL 结尾路径）
  padding            （v2：name 长度偶数时补 1 字节；v1 规则相反）

group > 0 : 目录记录
  i32 group
  i32 entry_size
  zstr name
  padding
```

目录名会拼成完整内部路径（如 `pc\mesh\pack\gfxdescriptor\mesh_all.spk`）。
读取时按 `(file_offset + offset, size)` 截取数据，用头部记录的 MD5 校验。

edat **本身不压缩**内容；压缩发生在内部文件自己的格式里（见 NDF 的 zlib、SPK 的压缩顶点流）。

### 2.3 写回

替换一个内部文件需要：更新数据区、改写所有后续条目偏移、更新该条目 MD5、
重算目录区 MD5（header 里的 `checksum_v2`）。本仓库的 `dat_write.py` 实现了
这一套"只替换一个条目、其余字节保持不变"的写回逻辑。

---

## 3. 编译版 NDF（`.ndfbin`，格式标记 CNDF）

逻辑数据（单位、武器、模块、卡组注册表……）都在 `NDF_Win.dat` 的
`gfx\everything.ndfbin` 里。

### 3.1 外层容器（EUG0/CNDF）

```
+0   char magic[4]     "EUG0"
+4   u32  zero
+8   char tag[4]       "CNDF"
+12  u32  flags         0x80 = body 是 zlib 压缩流
+16  u64  footer_offset （未压缩 body 内 TOC0 的偏移）
+24  u64  header_size
+32  u64  uncompressed_size
+40  body              （flags=0x80 时为 zlib；有时前置 4 字节解压长度）
```

body 末尾是目录 `TOC0`：

```
"TOC0"
u32 entry_count
entry_count × { char name[8]; i64 offset; i64 size }
```

段名与含义：

| 段 | 内容 |
|---|---|
| `CLAS` | 类名表（每个类：i32 长度 + 名字） |
| `PROP` | 属性名表（i32 长度 + 名字 + u32 类 id） |
| `STRG` | 字符串池，`<u32 长度><bytes>` 顺序存放，**不是** NUL 分隔 |
| `TRAN` | 转换表（字符串池） |
| `TOPO` | 顶层对象 id 数组（u32） |
| `IMPR` / `EXPR` | 导入/导出表（对象依赖的稀疏记录） |
| `CHNK` | `u32 ?` + `u32 对象数` |
| `OBJE` | 对象记录本体（顺序存放，含指向本对象各属性的引用） |

### 3.2 对象记录

`CHNK` 里记录"对象数 N"，`OBJE` 段内顺序存放 N 个对象记录：

```
i32 class_id
循环:
  u32 prop_id
  如果 prop_id == END_MARK(0xABABABAB) -> 对象结束
  否则：value（带类型）
```

属性值按类型编码：

| 类型 tag | 类型 | 编码 |
|---|---|---|
| 0x00 | Bool | 1 字节 |
| 0x01 | Int8 | 1 字节 |
| 0x02/0x03 | Int32/UInt32 | 4 字节 |
| 0x04 | Time64 | 8 字节 |
| 0x05/0x06 | Float32/Float64 | 4/8 字节 |
| 0x07 | TableString | u32 索引 → `STRG` |
| 0x08 | WideString | u32 索引 → `STRG`（运行时还要 OBJE 里的 UTF-16 副本） |
| 0x09 | Reference | u32 类型 tag 再次出现（见下） |
| 0x0B/0x0C/0x0D/0x0E | Vector/Color128/Color32/TripleInt | 定长 |
| 0x11 | List | 类型 tag + u32 数量 + 元素值 |
| 0x12 | MapList | 数量 + (k,v) 对 |
| 0x13 | Long | 8 字节 |
| 0x14/0x1E | Blob/ZipBlob | u32 长度 + 数据 |
| 0x18/0x19 | Int16/UInt16 | 2 字节 |
| 0x1C/0x1D | TableStringFile/LocalisationHash | u32 / 8 字节 |
| 0x1F/0x21 | EugInt2/EugFloat2 | 8 字节 |
| 0x22/0x25 | Map/Hash | 16 字节 |
| 0xAAAAAAAA | TransTableReference | u32 → `TRAN` 索引 |
| 0xBBBBBBBB | ObjectReference | u32 对象 id + u32 类 id（8 字节） |
| 0xEEEEEEEE | Unset | - |

注意：**宽字符串有两种存在形式**——`STRG` 里的 ASCII 形式（工具/编辑器用），以及
`OBJE` 段里跟在对象引用附近的 UTF-16 副本（引擎运行时注册的宽名）。修改模型路径、
单位名这类字符串时，两处必须同步改，否则引擎读到的还是旧宽名（见 §6）。

### 3.3 单位注册表

在 `gfx\everything.ndfbin` 里找到三张控制"可用单位"的表：

| 对象 | 作用 | 结构 |
|---|---|---|
| `TAllUnits.PlayableUnits` | 全局可玩单位总表 | `0x11` list，元素 16 字节：`[aux=9][0xBBBBBBBB tag][unit_id][class]` |
| `TShowRoomDeckSerializer.OtanUnitIds` | OTAN 阵营兵工厂/卡组可选单位 | `0x12` 二维 list，元素 24 字节（多一个 level 字段） |
| `TShowRoomDeckSerializer.PactUnitIds` | PACT 阵营可选单位 | 同上 |

把新单位注册成"新卡"= 把它的 `(unit_id, class)` 引用追加进这三张表，并维护
`CHNK+4` 的对象计数、`TOPO` 顶层表等记账。对象 id 是**层内**编号，所以每一层都要
单独处理；这就是为什么本工具对所有层生成的补丁各不相同。

---

## 4. 网格包（`.spk`）

模型资源在活动 `ZZ_1.dat` 的
`pc\mesh\pack\gfxdescriptor\mesh_all.spk`；骨架在
`skeleton_all.spk` / `skeleton_us.spk`；贴图列表在 `texobject*.ndfbin`。

### 4.1 SPK 头

```
+0   char magic[4]      "MESH"
+4   char platform[4]   "PCPC"
+8   u32  version
+12  u32  file_size
+16  u8   md5[16]
+32  u32  header_offset
+36  u32  header_size
+40  u32  content_offset
+44  u32  content_size
+48  u32  mesh_count
+52  ×11  section entries { u32 offset; u32 size; [u32 count] }
```

11 个段：

```
Dictionary            字典树（路径 → 网格节点）
VertexTypeNames       顶点类型名
MeshMaterial          材质表
KeyedMeshSubPart      子部件键
KeyedMeshSubPartVectors
MultiMaterialMeshes   多材质记录：{ start, count } → Single 表下标
SingleMaterialMeshes  单材质记录 12B：{ owner, material, ibuf, vbuf, 0xFFFF, 0xCDCD }
Index1DBufferHeaders  索引缓冲头 16B：{ offset, size, count, type }
Index1DBufferStreams  索引数据
Vertex1DBufferHeaders 顶点缓冲头 16B：{ offset, size, count, type }
Vertex1DBufferStreams 顶点数据
```

- **Dictionary** 是前缀压缩的树：节点保存相对路径片段（例如 `\t-80.ase2ndfbin`），
  沿父链拼出完整路径（如 `assets\3d\units\urss\t-80\t-80.ase2ndfbin`）。
  网格节点保存 bbox、flags、`multi_material_index`、`skeleton_index`。
- **SingleMaterialMeshes** 的 6 个 u16 是
  `(owner, material, ibuf, vbuf, 0xFFFF, 0xCDCD)`；`MultiMaterialMeshes` 记录
  `(start, count)` 把网格指向一段 Single 记录。
- 顶点/索引缓冲**可以跨节点共享**：许多单位网格复用同一份顶点数据，这也解释了为什么
  直接改共享 buffer 会同时影响很多模型。

### 4.2 索引缓冲

索引头里若 `type` 最高位表示压缩：数据是 zlib 流；解压后是 **差分编码的 uint16 序列**，
还原公式：

```
index[n] = (index[n-1] + raw[n]) % 65536
```

三角面 = 连续三个索引。

---

## 5. 顶点缓冲与压缩顶点流（VBUF / SUBP / LZ+）

这是整个格式里最"硬"的部分，也是本工具必须依赖本机游戏 exe 的原因。

### 5.1 VBUF 头

```
"VBUF"
u8  stride
u8  平台相关
+12 u32 inline 区偏移
+16 ... 内联“基准码流”（base table）的 u8 流
之后是若干 SUBP 子块
```

### 5.2 SUBP 子块

```
"SUBP"
u16 12             （头部长度）
u16 (0x0300 | 分量类型)   0x0302=位置(3×u16) 0x0304=法线/权重/骨骼/图集(u8×4) 0x0306=UV(2×u16)
+16 u32 payload 大小
+20 payload
```

payload：

```
u32 tag（如 0x00901401 表示“定长/非压缩位置流”）
u32 count
... 头部（位置流：mask u16 + 6 个 bbox float + pad；UV 流：mask）
... 量化数据（u16）
```

### 5.3 解码算法

1. 先解开内联 base 码流（uchar 表），再解每个 SUBP payload；
2. 对"增量编码"的属性（位置/法线/UV 的 payload 头 bit1），按 base 表累加：
   `value[j] = (value[base[j]] + raw[j]) & mask`；
3. 位置反量化：`pos = bbox_lo + q/mask * (bbox_hi - bbox_lo)`；
4. 法线：`u8/127.5 - 1` 后归一化；
5. UV：`u16 & 1023` 后 `/1024`；图集属性 `(u0,v0,du,dv)` 把 UV 映射到纹理图集的子矩形。

### 5.4 LZ+ 熵编码

payload 本身是 TLZPlus 熵编码流（Eugen 自研，类似 LZ + 自适应熵编码）。
离线复现它的代价很高，而游戏 exe 里就有现成的解码函数：

```
0x5E5B40(&dst, &src)   // TLZPlusEntropyCodec<N, uint16>
0x5E5A70(&dst, &src)   // TLZPlusEntropyCodec<N, uint8>
```

exe 没有重定位（固定 ImageBase 0x400000），所以本项目直接把用户本机的
`WarGame3.exe` 映射进 **Unicorn** 模拟器，像调用普通 C 函数一样调用这两个入口，
常量表和 CRT 辅助函数都在模拟器里执行，输出与游戏逐字节一致。
这样就**不需要重新实现熵编码器**，也不需要分发任何游戏代码。

（用 `python -m rdmodkit export-model` 时，`pefile` 负责解析 exe 的 PE 头，
`unicorn` 负责 CPU 模拟；如果本机没有游戏，导出会报错并提示设置 `--game`。）

---

## 6. 模型路径与宽名注册（mod 关键）

模型在 NDF 里的引用链大致是：

```
TUniteAuSolDescriptor.Modules
  → TApparenceModelModuleDescriptor（外观模块）
    → TDepictionTemplate / TDepictionDescriptor（LOD/描摹）
      → TResourceMultiMaterialMesh.FileName = "GameData:/Assets/3D/Units/.../x.Ase2NdfBin"
```

`FileName` 是 `TableStringFile`（0x1C），指向 `STRG` 里的路径字符串。
要让引擎真正加载一个新路径上的模型，需要同时完成：

1. 网格包字典：新路径的节点（以及它引用的 multi/single 记录、顶点/索引缓冲、spatial 表项）；
2. 骨架包：`skeleton_all.spk`（以及美械阵营用到的 `skeleton_us.spk`）里同路径的骨架条目；
3. NDF：`STRG` 里的 ASCII 路径 + `OBJE` 里的 UTF-16 宽名副本同步改；
4. 纹理组：该模型目录的 `texobject.ndfbin`（`TFileDependencyList`）里的模型文件项。

本仓库的 `docs/EXPORT_IMPORT.md` 记录了这条"全新路径"链路目前的验证状态：
**引擎可以接受新路径并把卡片加载出来（不崩）**，但材质/贴图在新路径上会渲染成
黑色剪影，根因至今没有完全定位；因此现有 mod 方案改用了"接管已有模型路径"的
做法（把组装网格放到原版模型路径上），代价是会覆盖原单位的外观。这条经验也是
本工具 v0.1 只发布**导出**、暂不发布成品导入功能的原因。

---

## 7. 骨架包与动画

`skeleton_all.spk` / `skeleton_us.spk` 与网格包同样是 MESH/SPK 结构，但字典里的节点
是**骨架**：保存骨骼名、父子关系、rest 变换（矩阵）和绑定矩阵。引擎按"模型路径"
在骨架包里找到对应骨架；所以给模型换路径必须同步在骨架包里注册同路径节点，
否则模型没有骨骼、动画/炮塔旋转都会失效或崩溃。

---

## 8. 工具与本仓库的对应关系

| 功能 | 本仓库模块 |
|---|---|
| edat 容器读/写 | `rdmodkit/dat.py`, `rdmodkit/dat_write.py` |
| NDF 容器/对象解析 | `rdmodkit/ndf_container.py`, `rdmodkit/ndf.py` |
| SPK 网格/骨架包 | `rdmodkit/spkmesh.py`, `rdmodkit/spk_dict.py` |
| LZ+ 解码 | `rdmodkit/lzplus.py`, `rdmodkit/lzplus_emu.py` |
| 顶点/索引/几何解码 | `rdmodkit/geom.py`, `rdmodkit/ibuf.py` |
| OBJ/MTL 导出 | `rdmodkit/model_export.py` |
| 命令行 | `rdmodkit/cli.py` |

研究阶段用过的更多实验脚本（新路径注册、组装、写回等）保留在作者本地工作区，
其中可安全公开的部分会在后续版本逐步整理进本仓库。

---

## 9. 法律与再分发

- 本项目只读取用户本机合法拥有的游戏文件，目的是**互操作性**（modding/研究）。
- 不包含、也不分发任何游戏代码或游戏素材。
- 禁止把导出的模型/贴图/数据当作自己的作品再分发；分享 mod 时只分享你自己的
  修改内容（脚本、补丁、规则），不要附带游戏原文件。
- 详见 `docs/LEGAL.md` 与 `THIRD_PARTY_NOTICES.md`。
