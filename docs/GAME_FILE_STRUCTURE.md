# 游戏文件结构（实测）

> 日期：2026-12-11　构建：**131544.2**（Epic manifest 原文）
> 依据：`core/survey.py`、`core/game_data.py`、`core/edat.py`、`core/ndf.py`、`core/spkmesh.py` 的实测输出，
> 以及 `data/orig/` 里的原版备份。所有数字都可以用文末命令复跑。

---

## 0. 一句话

游戏数据 = **11 个 depot 目录串成一条补丁链**，每个目录里若干 `.dat`（edat 容器），
容器内是 `ndfbin / spk / tgv / ess / dic / ppk …` 的虚拟文件系统；
引擎把整条链**按内部路径叠加**，越新的层覆盖越旧的层。

```text
PC\48574\          ← 基础层，9.4 GB，含全部贴图/音效/字体/地图数据
PC\48574\49125\    ← 补丁 1 的增量
PC\49125\49964\    ← 补丁 2 的增量
...
PC\130278\131544\  ← 当前补丁（mesh_all / skeleton / 部分 NDF）
PC\131544\         ← 当前层的 NDF_Win.dat
```

物理上 21 个 depot 目录 / 559 个 `.dat` / 11.4 GB / 64,535 条记录；
叠加后的逻辑视图 **31,263 条内部路径 / 10.0 GB**。

---

## 1. 安装与版本

```text
D:\Program Files\Epic Games\WargameRedDragon\
  WarGame3.exe                      28.7 MB   32 位，固定基址 0x400000
  EOSSDK-Win32-Shipping.dll         14.1 MB   Epic Online Services
  .egstore\<hash>.manifest           1.36 MB   压缩，解压后 1,939,146 B
  Data\WarGame\PC\<depot>\*.dat
```

manifest 里可直接读到：

```text
构建版本：131544.2
路径条目：669 条 Data/*（含 21 个 depot 目录、嵌套子目录）
```

它列出的是**磁盘上所有补丁代际**的文件（同一 build 的目录会在不同父目录下重复出现），
不是引擎的挂载表。挂载顺序要从目录嵌套 + 构建号推出。

---

## 2. 层（depot）与装载模型

### 2.1 物理布局

每个补丁目录有两种内容：

1. **自己的 `NDF_Win.dat`**（23 MB，2,664 个 ndfbin）——顶层 `<build>\NDF_Win.dat`；
2. **把下一个补丁装在自己的子目录里**——`<build>\<next>\`。

所以目录树是一条链，`ls` 出来有 21 个“含 .dat 的目录”：

```text
48574            9 个 .dat   9.4 GB   29157 条
48574\49125     54 个 .dat  10.7 MB
49125            1 个 .dat   23.0 MB
49125\49964     54 个 .dat  10.7 MB
49964            1 个 .dat   23.0 MB
49964\58710     54 个 .dat 737.8 MB
58710            1 个 .dat   23.1 MB
58710\59095     54 个 .dat   5.5 MB
59095            1 个 .dat   23.1 MB
59095\59638     54 个 .dat   2.5 MB
59638            1 个 .dat   23.1 MB
59638\68335     54 个 .dat   0.6 MB
68335            1 个 .dat   23.1 MB
68335\72352     54 个 .dat  10.8 MB
72352            1 个 .dat   23.1 MB
72352\116084    54 个 .dat  13.8 MB
116084           1 个 .dat   23.1 MB
116084\130278   54 个 .dat 816.8 MB
130278           1 个 .dat   23.2 MB
130278\131544   54 个 .dat 219.0 MB
131544           1 个 .dat   23.2 MB
```

每条补丁的 54 个 `.dat` 里，只有少数几个是真实增量，其余是 8,192 字节的
**地图空容器**（`_3x3_*.dat` 等）——它们是“该版本重新登记了这张图”的占位，内部 0 条记录。

### 2.2 挂载顺序

构建号升序 = 目录嵌套顺序，两者一致，可以互相印证：

```text
48574 → 49125 → 49964 → 58710 → 59095 → 59638 → 68335 → 72352
      → 116084 → 130278 → 131544
```

`core/game_data.py` 就是按这个顺序建叠加索引的。

### 2.3 叠加规则（关键）

**规则：按容器内的内部路径覆盖，新层胜；空容器不贡献任何路径。**

证据：

| 观察 | 结论 |
|---|---|
| 基础层 `ZZ_1.dat` 有 14,391 条记录（含 84 个 spk） | 基础层提供绝大多数资源 |
| 当前补丁 `130278\131544\ZZ_1.dat` 只有 38 条（33 ndfbin + 3 spk + 2 ppk） | 补丁是**增量包**，不是整包替换 |
| 生效的 `mesh_all.spk` = 150,065,632 B（补丁版），不是基础层的 118,791,956 B | 同路径以新层为准 |
| 补丁里的 `ZZ_2.dat` 是 8,192 B 空容器，但贴图仍正常（基础层 758 个 tgv） | 空容器不覆盖 |
| 历史上改基础层 `ZZ_1.dat` 里的 mesh 数值，游戏内无效（见 `ENGINE_LOAD_RE_FINAL.md` §4） | 引擎先取到补丁层的同路径条目 |

### 2.4 关键文件的生效来源

| 内部路径 | 生效层 | 大小 |
|---|---|---|
| `pc\ndf\patchable\gfx\everything.ndfbin` | `131544\NDF_Win.dat` | 1,578,005 B（解压 21,188,634 B） |
| `pc\mesh\pack\gfxdescriptor\mesh_all.spk` | `130278\131544\ZZ_1.dat` | 150,065,632 B |
| `pc\mesh\pack\gfxdescriptor\skeleton_all.spk` | `130278\131544\ZZ_1.dat` | 21,096,944 B |
| `pc\mesh\pack\gfxdescriptor\skeleton_us.spk` | `130278\131544\ZZ_1.dat` | 12,986,200 B |
| 贴图 `*.tgv`（6,681 个） | `48574\ZZ_2/3a/3b.dat` 为主 | 7.9 GB |
| 本地化 `*.dic`（4,230 个） | `48574\ZZ_Win.dat` 为主 | 14.5 MB |

---

## 3. 容器：`.dat`（edat v1/v2）

```text
header 65 B:
    char magic[4]   "edat"
    u32  version    1 / 2        本安装全部为 2
    u8   checksum[16]
    u8   skip
    u32  dict_offset / dict_length
    u32  file_offset (通常 0x2000) / file_length
    u32  unknown / padding(0x2000)
    u8   checksum2[16]

dictionary：记录流，以 i32 group_id 开头
    group_id == 0  文件记录：entry_size, i64 offset, i64 size, md5[16], zstr name
    group_id >  0  目录记录：entry_size, zstr name        ← 前缀树，文件名常只是后缀
```

要点：

- 路径由**前缀树拼接**得到（`assets\` + `3d\` + …），早期工具解出的路径全乱就是因为没拼前缀；
- `offset` 相对于 `file_offset`；`md5` 可用于逐条校验；
- 版本 2 的字符串有 1 字节对齐规则（`len(name) % 2 == 0` 时补 1 字节）。

### 3.1 基础层内容分布（`48574`，9.4 GB）

| 容器 | 大小 | 记录数 | 主要类型 |
|---|---|---|---|
| `ZZ_1.dat` | 674.8 MB | 14,391 | ndfbin 8,313 / ess 5,800 / ppk 87 / spk 84 |
| `ZZ_2.dat` | 559.8 MB | 758 | tgv 758 |
| `ZZ_3a.dat` | 3,972.2 MB | 3,233 | tgv 3,233 |
| `ZZ_3b.dat` | 2,926.8 MB | 2,131 | tgv 2,131 |
| `ZZ_4.dat` | 292.6 MB | 16 | ppk 16 |
| `ZZ_Win.dat` | 62.7 MB | 4,239 | dic 4,204 / xyz 26 / ipk 6 / shc 3 |
| `Data.dat` | 1,039.6 MB | 51 | webm 23 / wmv 23 / ttf 5 |
| `DataMap.dat` | 85.3 MB | 1,674 | kdt 1,131 / ndfbin 271 / scenario 271 |
| `NDF_Win.dat` | 23.0 MB | 2,664 | ndfbin 2,664 |

### 3.2 叠加后的文件类型总览（31,263 条）

| 扩展名 | 文件数 | 逻辑大小 | 含义 |
|---|---|---|---|
| `ndfbin` | 12,093 | 19.8 MB | 编译后的 NDF 数据库（数据主体） |
| `tgv` | 6,681 | 7.9 GB | 引擎自有贴图 |
| `ess` | 6,476 | 411.0 MB | 音效/语音流 |
| `dic` | 4,230 | 14.5 MB | 本地化字典（TRAD） |
| `kdt` | 1,131 | 2.7 MB | 地图/地形数据 |
| `scenario` | 271 | 76.7 MB | 剧本 |
| `ppk` | 103 | 323.1 MB | 贴图包索引 |
| `spk` | 84 | 216.3 MB | 网格/骨架包 |
| `mpk` / `apk` | 49 / 49 | 2.3 MB | 地图/音频包 |
| `xyz` | 26 | 0.2 MB | 坐标/布局 |
| `webm` / `wmv` | 23 / 23 | 1.0 GB | 过场视频 |
| `neu3` | 9 | 0.1 MB | 未知（待查） |

---

## 4. NDF 数据库（`everything.ndfbin`）

### 4.1 容器

```text
header 0x28:
    char magic[4]   "EUG0"
    u32  zero
    char tag[4]     "CNDF"
    u32  flags      0x80 = body 为 zlib 压缩（前 4 字节为长度）
    u64  footer_offset
    u64  header_size
    u64  uncompressed_size

footer "TOC0":
    u32 entry_count
    each { char name[8]; i64 offset; i64 size }
```

注意：TOC 的 offset 是**含 40 字节文件头**的绝对偏移；若把 body 单独取出再切片，要减 `header_size`。

### 4.2 实测段表（构建 131544）

| 段 | 偏移 | 大小 | 内容 |
|---|---|---|---|
| `CHNK` | 0x11e0296 | 8 | u32 + 对象数 126,019 |
| `CLAS` | 0x11e029e | 11,266 | 375 个类名 |
| `PROP` | 0x11e2ea0 | 48,001 | 1,996 个属性（名 + 所属类） |
| `STRG` | 0x11eea21 | 1,612,450 | 30,362 条 ASCII 字符串（`<u32 len><data>` 连续，无 NUL） |
| `TRAN` | 0x13784c3 | 512,815 | 16,219 条本地化键 |
| `EXPR` | 0x13f6eee | 254,028 | 表达式/公式 |
| `IMPR` | 0x13f57f2 | 5,884 | 导入表 |
| `TOPO` | 0x11c29ce | 121,032 | 拓扑/顺序 |
| `OBJE` | 0x28 | 18,622,886 | 对象记录主体 |

对象记录是自包含的，可直接整段复制来克隆：

```text
对象 = i32 class_id + [u32 prop_id, value]* + 0xABABABAB
```

值类型（`NdfType`）的编码见 `docs/NDF_FORMAT.md` §2；引用是 `(instanceId, classId)` 两个 u32。

### 4.3 单位层

- 带 `ClassNameForDebug` 的对象 4,846 个；
- `TUniteAuSolDescriptor` 2,204（真实地面单位）/ `TUniteDescriptor` 2,641（公司/建筑/列表）/ Barycentre 1；
- 其中 2,612 个能走到模型路径；
- 单位 → 模型路径的图结构、LOD 与共享模型列表见 `docs/UNIT_PARSING_HANDOFF.md`。

---

## 5. SPK 包（`MESH` / `PCPC` v7）

### 5.1 段表

头部 0x30 后是子头：`u32 mesh_count` + 11 个 `{offset,size[,count]}`：

```text
Dictionary / VertexTypeNames / MeshMaterial / KeyedMeshSubPart /
KeyedMeshSubPartVectors / MultiMaterialMeshes / SingleMaterialMeshes /
Index1DBufferHeaders / Index1DBufferStreams(无 count) /
Vertex1DBufferHeaders / Vertex1DBufferStreams(无 count)
```

### 5.2 一个模型 = 5 类记录的组合

| 记录 | 大小 | 内容 |
|---|---|---|
| 字典节点 | 40 + 名字 | group/entry_size/bbox(6f)/flags/mm_idx/sk_idx/名字 |
| 多材质记录 | 4 B | `(u16 start, u16 count)` → SingleMaterialMeshes |
| 单材质记录 | 12 B | owner/material/vbuf/ibuf/0xFFFF/skeleton |
| 顶点缓冲头 | 16 B | stream_off / size / count / vtype |
| 索引缓冲头 | 16 B | stream_off / size / count / itype |

顶点布局只有 3 种（`VertexTypeNames` 每槽 260 B = 4 + 256）：

```text
[0] Position_3f + NormalIn01_4ubn + TexCoord0_2wn + TexPackedAtlas0_4ubn          (24 B)
[1] Position_3f + NormalIn01_4ubn + BlW_4ubn + BlIdx_4ub + TexCoord0_2wn + …      (32 B)
[2] Position_3f + NormalAndChenilleIndexIn01_4ubn + BlW_4ubn + BlIdx_4ub + …      (32 B)
```

索引流是 `u32 解压后大小 + zlib`，解压后是 u16 且做 delta 编码；
顶点流在单位模型上是分块压缩（`VBUF`/`SUBP`，LZ+），静态/植被模型多为未压缩。

### 5.3 当前包实测

| 包 | 字节 | 字典节点 | vbuf | ibuf | single |
|---|---|---|---|---|---|
| `mesh_all.spk` | 150,065,632 | 6,143 | 7,266 | 5,874 | 9,964 |
| `skeleton_all.spk` | 21,096,944 | 6,142 | — | — | — |
| `skeleton_us.spk` | 12,986,200 | 3,730 | — | — | — |

> 原版（未改）`mesh_all.spk` 是 149,974,220 B / 6,142 节点，见 `data/packs/_base_mesh.spk`。

---

## 6. 资源路径与命名空间

NDF 里的模型路径不是容器内路径，而是三种命名空间：

```text
GameData:/Assets/3D/Units/<NATION>/<Model>/<Model>.Ase2NdfBin
CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin          ← 空模型
ZZ:/PC/TextureGroup/.../TSCxxx_*.png                ← 贴图组引用
```

容器内部路径则是小写、反斜杠、无命名空间前缀：

```text
assets\3d\units\urss\t-80u\t-80u.ase2ndfbin
pc\mesh\pack\gfxdescriptor\mesh_all.spk
```

两条硬约束（实测，见 `ENGINE_LOAD_RE_FINAL.md` §7.1）：

1. 匹配**大小写敏感**，必须沿用出厂原文；
2. `mesh_all.spk` 的字典节点是**前缀树**，不能新增节点（载入期递归不终止）；
   只能改值、或同长度改既有节点名。

---

## 7. 安装状态：**已恢复原版**（2026-12-11）

上一轮 T-80X 新路径实验在游戏里留下了 3 类改动，已全部还原：

| 位置 | 改动 | 处理 |
|---|---|---|
| 11 层 `NDF_Win.dat` | STRG/OBJE 里 `T-80U.Ase2NdfBin` → `T-80X.Ase2NdfBin`（每层 4 字节，同长度） | 用 `data/orig/_ndfL_*.orig` 覆盖，全部层 |
| `130278\131544\ZZ_1.dat` | 字典新增 1 条 `assets\3d\units\urss\t-80u\t-80x.ase2ndfbin`（+91,412 B） | 用 `ZZ_1_131544.orig` 覆盖 |
| 基础层 `48574\ZZ_1.dat` | 贴图绑定 `…\urss\t-80u\texobject_.ndfbin` 指向 `T-80X` | 原地同长度替换回 `T-80U`，同步条目 md5（**容器大小不变** 707,559,424 B） |

`ZZ_1.dat.preinstall`（含 `t-80x` 的暂存文件）已移到
`archive/builds/pre-restore/`，不参与运行。

验证结果：

```text
restore_orig.py    need restore 0 / stale 1 / patch same
全安装扫描         38 个 >1 MB 容器，T-80X 命中 0
mesh_all.spk      149,974,220 B / 6,142 节点
everything.ndfbin 1,578,004 B
```

**注意**：`_ZZ_Win_48574.orig` 是旧构建备份（`options.dic` 渠道标记 `PACT`，当前为 `RTS`），
已标记为 STALE，不会被自动恢复；其余备份都与当前构建一致。

```powershell
python core\restore_orig.py            # 只检查
python core\restore_orig.py --apply    # 恢复（覆盖前备份到 archive/builds/pre-restore/）
```

---

## 8. 未决问题

1. `131544\NDF_Win.dat` 与 `130278\NDF_Win.dat` 内容相同（哈希一致），为什么同时保留两份？
2. `.preinstall` 由谁写入（Epic 预下载 / 安装工具 / 旧脚本），为何也含 `t-80x`？
3. 8,192 字节的地图空容器是否真的被引擎挂载？现只能通过“贴图未丢失”间接推断为空容器不覆盖。
4. `neu3`（9 个）与 `mpk`/`apk` 的语义未确认。
5. 压缩顶点流的“邻点选择”规则仍差最后一步（`docs/NDF_FORMAT.md` §4.6）。
6. 基础层 `48574\ZZ_1.dat` 没有对应 `.orig` 备份；若要在基础层做实验，需先补备份。

---

## 9. 复现

```powershell
$py = "C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"

# 层与叠加总览（会写 data\reports\game_layers.json）
& $py core\survey.py --json data\reports\game_layers.json

# 叠加索引 / 关键文件来源
& $py core\game_data.py

# NDF 段表
& $py core\ndf.py data\ndf\everything.ndfbin info

# 列出某个容器
& $py core\edat.py data\orig\ZZ_1_131544.orig list --filter spk
```
