# 格式速查（FORMATS）

> **项目声明**：本项目由 **DSH（DeepSeek Harness，AI 编码代理）主导制作**，代码、文档与逆向工作绝大部分由 DSH 完成；作者本人对代码几乎不懂，只负责授权、需求方向与审核。项目仍在完善中，可能存在各种 BUG，请以实验性工具的心态使用，并先备份游戏文件与存档。

> 详细原理见 [HOW_WE_UNPACKED.md](HOW_WE_UNPACKED.md)。

## edat `.dat`

| 区域 | 内容 |
|---|---|
| +0 | `"edat"`，u32 version(1/2)，16B checksum_v1，u8 skip |
| +25 | 6×u32：dict_offset, dict_length, file_offset, file_length, unknown, padding |
| +49 | 16B checksum_v2（目录区 MD5） |
| dict | 前序遍历：`i32 group`；group==0 文件记录 `i32 end, i64 off, i64 size, md5[16], zstr name[, pad]`；group>0 目录记录 `i32 end, zstr name[, pad]` |

## CNDF `.ndfbin`

| 区域 | 内容 |
|---|---|
| +0 | `"EUG0"`, u32 0, `"CNDF"`, u32 flags(0x80=zlib) |
| +16 | u64 footer_offset, u64 header_size, u64 uncompressed_size |
| body | zlib(可选) + 11 段 + `TOC0` 目录 |
| 段 | `CLAS PROP STRG TRAN TOPO IMPR EXPR CHNK OBJE` |
| CHNK | u32 ?, u32 对象数 |
| OBJE | 对象记录：i32 class_id，{u32 prop_id, value}，`0xABABABAB` 结束 |

值类型 tag：`00 Bool, 01 i8, 02 i32, 03 u32, 04 time64, 05 f32, 06 f64,
07 TableString, 08 WideString, 09 Reference, 0B Vector, 0C Color128, 0D Color32,
0E TripleInt, 11 List, 12 MapList, 13 Long, 14 Blob, 18 i16, 19 u16, 1C TableStringFile,
1D LocalisationHash, 1E ZipBlob, 1F EugInt2, 21 EugFloat2, 22 Map, 25 Hash,
AAAAAAAA TransTableRef, BBBBBBBB ObjectRef(id+class), EEEEEEEE Unset`

## SPK 网格/骨架包

| 区域 | 内容 |
|---|---|
| +0 | `"MESH"`, platform[4], u32 version, u32 file_size, md5[16] |
| +32 | u32 header_offset, header_size, content_offset, content_size, mesh_count |
| +52 | 11 × {u32 off, u32 size[, u32 count]} |
| 段 | Dictionary, VertexTypeNames, MeshMaterial, KeyedMeshSubPart, KeyedMeshSubPartVectors, MultiMaterialMeshes, SingleMaterialMeshes, Index1DBufferHeaders, Index1DBufferStreams, Vertex1DBufferHeaders, Vertex1DBufferStreams |
| Single 记录 | 12B = `owner, material, ibuf, vbuf, 0xFFFF, 0xCDCD`（u16 ×6） |
| Index 缓冲 | `type` 高位为压缩时是 zlib → 差分 u16：`idx[n]=(idx[n-1]+raw[n])&0xFFFF` |
| Vertex 缓冲 | `"VBUF"` + u8 stride + u32 inline 偏移 + base 码流 + SUBP 块 |

## VBUF / SUBP / LZ+

| 位置 | 内容 |
|---|---|
| SUBP+0 | `"SUBP"` |
| SUBP+4 | u16 12 |
| SUBP+6 | u16 `0x0300 \| comp`（2=位置 3×u16，4=u8×4，6=UV 2×u16） |
| SUBP+16 | u32 payload 大小 |
| SUBP+20 | payload：`u32 tag, u32 count, [mask/bbox...], 量化数据` |
| 位置 | `pos = bbox_lo + q/mask*(bbox_hi-bbox_lo)`；增量用 base 表累加 |
| 法线 | u8/127.5-1 后归一化 |
| UV | u16 & 1023 后 /1024，再按图集 `(u0,v0,du,dv)` 映射 |
| LZ+ | payload 为 TLZ+ 熵编码；本工具在 Unicorn 中调用游戏 exe 的 `0x5E5B40/0x5E5A70` 解码 |

## 路径与注册

- 网格包字典：前缀压缩路径树 → 网格节点（bbox/flags/multi_material_index/skeleton_index）
- 骨架包：同结构，节点是骨骼数据；按模型路径匹配
- NDF 模型引用：`TResourceMultiMaterialMesh.FileName`（TableStringFile）→ `STRG` 路径
- 新路径需要：网格节点 + 骨架节点 + `STRG` ASCII + `OBJE` UTF-16 宽名 + `texobject` 依赖
  （当前引擎可加载但材质渲染为黑色，见 EXPORT_IMPORT.md）
- 单位注册表：`TAllUnits.PlayableUnits` / `TShowRoomDeckSerializer.OtanUnitIds` / `PactUnitIds`
