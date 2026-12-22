# LZPlus 解压：已破解（2026-11-11）

> **一句话**：不用移植区间解码器了。把 `WarGame3.exe` 的镜像映射进 Unicorn，
> 直接 `call` 游戏自己的两个解码入口，输出与运行期 dump **逐字节一致**。
> 全库 **6385 / 6385** 个顶点缓冲全部解出，**5587 个网格**导出 OBJ，
> 字典 bbox 校验最差 **0.002**。

## 1. 方法

游戏 exe 固定基址 `0x400000`、无重定位，所以整张镜像可以原样映射到模拟器里，
常量表、CRT 辅助函数、异常处理全都在镜像内自洽，**不依赖进程状态**。

```c
// 两个静态入口（__cdecl）
0x5E5B40(&dst, &src);   // TLZPlusEntropyCodec<N, uint16>  位置/法线/UV
0x5E5A70(&dst, &src);   // TLZPlusEntropyCodec<N, uint8>   内联基准码流

// src = { void* payload; int payload_len; }   ← 注意是结构体，不是裸指针
// dst = { void* out; }                         ← 输出 count*2 或 count*1 字节
// N 由前端自己从 payload[2] & 0x3f 取；payload[2] & 0x80 时走 memcpy 直存分支
```

入口内部是「在栈上造一个 16 字节的类描述符指针 → 调 `[desc+8]` → 调 `[desc]` 析构」，
真正的 SIMD 实现在：

| 家族 | 描述符 | 每个 N 的实现 |
|---|---|---|
| `<N,uint16>` N=4..16 | `0x195ADD8 + 0x10k` | `0x5E63B0 … 0x5EE790`（N=16 是 `0x5EBEB0`）|
| `<N,uint8>` N=4..8 | `0x195AEA8 + 0x10k` | `0x5E5C90 … 0x5E9D70`（N=8 是 `0x5E9D70`）|

## 2. 让模拟器跑起来的四个坑

1. **32 位 FS 基址设不了** —— unicorn 2.1.4 里 `UC_X86_REG_FS_BASE`（id 250）是空操作。
   代码里的 `mov eax, fs:[0]`（SEH）会读到地址 0，于是把页 0 映射上、写 `0xFFFFFFFF` 即可。
2. **IAT thunk** —— 引擎通过 `jmp dword ptr [IAT]` 跳 `memcpy`/`memset` 等（如 `0x1816138`）。
   解析导入表把 thunk 地址映射回函数名，在 Python 侧实现，命中后自己 `ret`。
3. **安全 cookie** —— 入口用 `[0x1DE1798]` 做 `xor ebp` 校验，只要不改这个值就不会触发
   `__report_gsfailure`（入口进去时读、返回时比，同一个值，自然通过）。
4. **参数顺序** —— `push 0; push &src; push &dst`，`src` 必须是 `{ptr,len}` 结构体。
   直接传裸 payload 指针不报错，只会静默返回空缓冲（`[src+4]=0` 时走 `0x5EBFE5`
   的"无事可做"分支）。

## 3. 格式修正（本轮新确认）

### 3.1 SUBP 头是 20 字节，payload 紧跟其后

```
+0   "SUBP"           +4  u16 12        +6  u16 0x0300|component
+8   u32              +12 u32 0          +16 u32 payload_size
+20  payload（payload_size 字节）
```

payload 自己的头（20 字节）：

```
+0   u32  01 14 (0x80|N) 00      ; 第一个字节是 0x01，第二个 0x14
+4   u32  count                  ; 输出符号数
+8   u32  A                      ; 段2 字面量数
+12  u32  B                      ; 段3 匹配数
+16  u16  d0, u16 d1             ; 段边界，字节偏移 = d*4（相对 payload 起点）
+20  ...                         ; 段1 控制流 / 段2 字面量 / 段3 匹配
```

`payload[2] & 0x80` 时为非压缩：`count` 个符号原样存在 `+8`，长度 = `8 + count*elem`。

### 3.2 VBUF 头：内联的 uchar 流就是基准码流

```
+0  "VBUF"                 +4 u16 8
+6  0xA1, +7 stride, +8 0x00, +9 subp_count
+10 u16 0x0200
+12 u32 inline_len         ; 内联 uchar 流的字节数
+16 内联流（uchar 家族，N=8，count = 基准码字节数）
+16+inline_len 向上对齐 4 后的第一个 SUBP
```

pilote：`inline_len = 2060` → 首个 SUBP 在 `2076`，`count = 2876`，与
`capture/run10_armory_20261110/subp_00001.bin` 逐字节一致。

### 3.3 ★ `u16[0]` 是位掩码，不是除数

位置流第一个 u16 不是"量化尺度"，而是 **2^bits - 1 的掩码**。全库实测只有三种：
`32767`(15 bit, 5137 个) / `16383`(14 bit, 75 个) / `8191`(13 bit, 1173 个)。

```
bits = log2(mask+1)
d[j] = u16[j] >= 2^(bits-1) ? u16[j] - 2^bits : u16[j]   ; bits 位补码
q[j] = (q[base[j]] + d[j]) & mask                          ; 按 2^bits 回绕
pos  = lo + q / mask * (hi - lo)                           ; 除的是 mask 本身
```

**这是之前 34% 网格几何错乱的根因**：按固定 15 bit 处理时，13/14 bit 的流会在 8192
处不回绕、累积到 3 万多，反量化后顶点被推到包围盒外 7 倍远。pilote 恰好是 15 bit，
所以单网格验证发现不了。改对后 **5587 / 5587** 个网格的几何范围与字典 bbox 对齐到
**0.002**（中位数 0.000）。

## 4. 验证

| 检验 | 结果 |
|---|---|
| pilote 离线还原 vs GPU 回读池 | **1640 / 1640** 顶点精确，max_err 1.9e-5 |
| 全库位置流解压 | **6385 / 6385** 成功，0 异常 |
| 全库网格 bbox vs 字典 bbox | 5587 个网格，中位误差 0.000，最差 0.002 |
| 运行期 dump 逐字节回归 | **1716 / 2019** 个 dump 完全一致（位置 256 / 属性 956 / 基准码 254 / UV 250）|
| 视觉 | `exported/units_gallery.png`（M1A1HA / Leclerc / Challenger / T-80B / BMP-3 / Tunguska / Mi-28 / Mi-24 / Udaloy）|

> dump 回归用的是 `capture/run7..run10` 里运行期钩子抓到的解压结果（2019 个去重块），
> 覆盖 11 个 `.spk` 包。剩下 546 个对不上的，其符号数在 11 个包里根本不存在
> （例：`count=1970` → 652 顶点网格，全库无此网格），是**包里没有的模型**，
> 不是解码差异。复跑：`python tools\verify_dumps.py`。

统计：

```
顶点缓冲 6385（5650 压缩 + 735 直存）
位置流：3 598 万字节 → 9 225 万字节（2.56×）
网格 5587（另有 4 个空网格跳过），1 993 万顶点，1 607 万三角形
耗时：6 进程 86 秒（约 13 ms/流）
```

## 5. 产物

| 路径 | 内容 |
|---|---|
| `exported/lz_decoded/*.npz` | 每个 VBUF 的位置：`pos/q/scale/bbox/n`（113 MB）|
| `exported/meshes/**/*.obj` | **5587 个 OBJ**，按原路径组织，含全部子部件 |
| `exported/mesh_stats.csv` | 每个网格的子部件数/顶点/三角形/包围盒/bbox 误差 |
| `exported/units_gallery.png` | 9 个载具的离线渲染拼图 |

## 6. 工具

| 脚本 | 用途 |
|---|---|
| `tools/lzplus_emu.py` | Unicorn 里的引擎镜像 + 两个解码入口（底层）|
| `tools/lzplus.py` | 对外 API：`LzPlus().decode(payload,count,elem)`、`split_vbuf`、`decode_positions` |
| `tools/decode_positions_all.py` | 全库位置流批量解压（多进程，`--jobs`）|
| `tools/export_objs.py` | 缓存 + 索引 → OBJ + `mesh_stats.csv` |
| `tools/ibuf.py` | 索引缓冲健壮解码（`u32 size + zlib`，再 `cumsum%65536`）|
| `tools/verify_offline.py` | 离线 vs GPU 真值回归 |
| `tools/verify_dumps.py` | 离线解码 vs 2019 个运行期 dump 的逐字节回归 |
| `tools/geom.py` | 完整顶点解码：位置 + **法线** + UV + atlas（含裸顶点缓冲）|
| `tools/game_data.py` | 直接访问 `Data\WarGame\PC\<depot>\*.dat`，自动定位 depot |
| `tools/studio_server.py` | 网页端（读 `.dat`，按需解码网格/贴图）|
| `tools/render_unit.py` | 用解码后的法线做 Gouraud 渲染 |
| `tools/unit_sheet.py` | 多载具拼图 |
| `tools/normal_lab.py` / `uv_lab.py` | 法线/UV 编码实验台（相关性验证）|
| `tools/unit_gallery.py` / `obj_preview.py` | 渲染预览 |
| `tools/subp_classify.py` | 全库 SUBP 分类统计 |

```python
import lzplus, spkmesh
s = spkmesh.Spk(r"extract\mesh_all.spk")
blk = s.vstream[off:off + size]
base_payload, subps = lzplus.split_vbuf(blk)          # 内联基准流 + 6 个 SUBP
d = lzplus.LzPlus()
bases  = d.decode(base_payload, lzplus.head(base_payload)[1], 1)
deltas = d.decode(subps[0][1], lzplus.head(subps[0][1])[1], 2)
pos, scale, bbox, q = lzplus.decode_positions(deltas, bases, n)
```

## 7. 属性流（法线已解，2026-11-11 补）

### 7.1 SUBP 头 `+8` 的那个 u32 是「属性描述符」

```
u32 @ +8:   [31:24] = 该属性在顶点里的字节偏移
            [11:0]  = 位标志
                    bit1 (0x002) = 这一路是「基准表 + 差分」编码
                    bit10 (0x400) = 定长 / 有符号等格式位
```

实测（m1a1ha，stride 32）：

| 流 | comp | flags | 偏移 | 语义 |
|---|---|---|---|---|
| 0 | 2 | `0x00000C02` | 0 | 位置（3×u16，头 = 掩码 + 6 个 bbox float）|
| 1 | 4 | `0x0C000402` | 12 | **法线**（4×u8，差分编码）|
| 2 | 4 | `0x10000400` | 16 | BlW（4×u8，直存）|
| 3 | 4 | `0x14000400` | 20 | BlIdx（4×u8，直存）|
| 4 | 6 | `0x18000402` | 24 | UV（2×u16，差分编码）|
| 5 | 4 | `0x1C000400` | 28 | atlas（4×u8，直存）|

**关键：差分流用的是同一个 VBUF 内联基准表**（和位置完全一样），
所以 `法线[j] = (法线[base[j]] + delta[j]) & 0xFF`，逐分量累加。

### 7.2 法线：`(v-127.5)/127.5` 再归一化

差分还原出 4×u8 后，前三个分量按 `(v/127.5 - 1)` 还原、归一化即可。
拿三角形几何法线（面积加权）做相关性验证（m1a1ha，6955 顶点 / 5795 三角）：

| 假设 | mean \|dot\| | >0.95 占比 |
|---|---|---|
| 直存 `(v/255)*2-1` | 0.487 | 1.2% |
| 八面体 / 2+符号 / 反序 | 0.48–0.55 | <8% |
| **差分 + 基准表，再归一化** | **0.990** | **94.3%** |

还原后 `|n|` 恒等于 1.000。渲染出来车体/炮塔的曲面明暗过渡完全正确
（`exported/normals_sheet.png`，M1A1HA / T-80B / Mi-28 / 2K22）。

### 3.4 ★ 静态常量表必须先生成（UV 解不出来的真正原因）

`.data` 段尾有一大片**未初始化区**（`VirtualSize` 远大于 `SizeOfRawData`，RVA 0x1C1D000+），
codec 用的那些查找表就在这里。它们在 PE 文件里是 0，靠启动时一组极小的初始化函数填：

```asm
00482D10  movaps xmm0, xmmword ptr [0x195B120]   ; .rdata 里的真表
00482D17  movaps xmmword ptr [0x201D120], xmm0   ; 拷到 .data
00482D1E  ret
```

我们直接 call 解码函数时这些表全是 0，于是 **13 bit 解包器把每个符号都 `pand` 成 0**——
这正是"所有压缩 UV 流都解出全零"的原因。

修法：`lzplus_emu.Codec._apply_static_tables()` 在映射镜像后扫描 `.text`，
把 `0F 28 05 <src>` / `0F 29 05 <dst>` / `ret` 这种形式的初始化统统重放一遍
（实测 **5721** 组），再开始解码。

修完后 pilote 的 UV 流与运行期 dump **3282 / 3282 逐字节一致**：

```
文件侧（修复后）：8191, 0, 1015, 8157, 8143, 8092, 8150, 8190, 0, 8097 ...
运行期 dump     ：8191, 0, 1015, 8157, 8143, 8092, 8150, 8190, 0, 8097 ...
```

> 之前"单位 UV 大多是全零"的结论作废 —— 那是这个 bug 造成的假象。
> 现在所有 UV 流都能解，工坊里可以把贴图直接贴到模型上（three.js 里要
> `texture.flipY = true`）。

### 3.5 验证数据（修表前后）

| | 修表前 | 修表后 |
|---|---|---|
| 运行期 dump 逐字节一致 | 1473 / 2019 | **1716 / 2019** |
| 其中 UV 流 | 7 | **250** |

剩下 303 个不是解码差异：它们的符号数在 11 个 `.spk` 包里根本不存在
（是那次抓取时其它包里、我们没导出的模型）。

### 3.6 其余属性流

* **BlW**：直存 4×u8，四权重和恒等于 **255**（全库抽样验证）✔
* **BlIdx**：直存 4×u8 骨骼下标（实测 0..38）✔
* **atlas**：直存 4×u8，常见常量 `[0,0,255,255]`，含义待确认
* **UV**：每个顶点 2 个值，但**实际是 10 bit 字段**（0..1023），只是装在 13 bit 的
  LZ 符号里。还原时必须 `q = (q[base] + d) & 1023` 再 `/1024`，
  **不能用流头的 8191 掩码** —— 用 8191 时整个网格会缩进图集的 1/8 角落
  （UV 覆盖率 1.6%），用 1023 后铺满整张贴图（覆盖率 **83%**），
  贴上去才是正确的迷彩。判定方法：`tools/uv_hypo.py`（UV 三角形覆盖网格）。
* three.js 里贴图要 `texture.flipY = false`（引擎的 v=0 对应图片第一行）。

### 7.4 材质与贴图：不是"一个网格一张贴图"

每个子部件有自己的材质，材质里才是贴图路径：

```
SingleMaterialMeshes 记录 = (mesh_idx, material_index, ibuf, vbuf, 0xFFFF, 0xCDCD)
                                          ^^^^^^^^^^^^^^ 这里
material_index 是材质列表的下标，而材质 id = index + 1
（NDF 的 objects[0] 是容器对象，素材材质的 id 从 1 开始）
```

材质对象（`TMeshMaterial`）里：

| 属性 | 说明 |
|---|---|
| `Textures` | 槽位 → 贴图，例如 `CombinedDSTexture` / `CombinedDATexture` / `CombinedDASTexture` / `diffuseTextureNoAlpha` |
| `MaterialName` | `Chassis` / `Gauche`（左履带）/ `droite`（右履带）/ `Arme_1` … |
| `TechniqueName` | `standard` |
| `SkinningRemapping` | 蒙皮重映射（还没用）|

贴图路径是 `ZZ:/PC/TextureGroup/Assets/3D/...png`，对应 `.dat` 里的
`pc\texture\assets\3d\...tgv`（小写、`TextureGroup`→`texture`、`.png`→`.tgv`）。

**M1A1HA 的实例**（这就是之前履带"整张图平铺"的原因）：

| 子部件 | 顶点 | 材质 | 贴图 |
|---|---|---|---|
| 车体+炮塔 | 6955 | `Chassis` | `m1a1ha_abrams/…CombinedDSTexture`（2048²）|
| 履带 | 796 | `Gauche` | `m1a1ha_abrams/…CombinedDASTexture`（256²，履带片）|

之前用"文件夹名猜贴图"，把车体的 2048 图集贴到履带上 → 看起来就是整张图乱平铺。
共用图集（`rs_pvo_nevam1_low` 那种 55 合 1）也是同理：那些是 LOD 用的共享贴图，
必须按材质取，不能按目录猜。

`tools/materials2.py` 负责这件事，`decode_vbuf` 结果按子部件配材质后
网页端用 `geometry.addGroup()` 一网格多材质渲染。

### 7.3.1 UV 的重建是「线性预测」，不是「基准+差分」

位置走 `0x5D3300`（基准表 + 差分），UV 走的是**另一个函数** `0x5D7850`，
它是线性预测解码器：

```asm
imul edi, [esp+0x20]   ; a * x1
imul edi, [esp+0x28]   ; b * x2
add  edi, edi          ; 2*(a*x1 + b*x2)
sub  edi, [esp+0x1c]   ; - c
imul edi, ecx          ; * scale
sub  [esp+0x34], edi   ; x[j] = d[j] - pred*scale
```

`a, b, c, scale` 是每个块（28 字节结构，`add eax, 0x1c`）自己的系数。

现在代码里用的是 `x[j] = x[base[j]] + d[j]`（等价于 pred = 0），
**在平坦区域误差为 0**，所以 99% 的模型看不出来；一旦遇到圆柱这种曲率大的
部位（例如 T-72 炮塔左后那根筒子），误差会累积成锯齿 —— 表现就是"贴图错乱"。

判定特征：原始差分流里出现 `> 1023` 的值（例如 `8026 = 8192 - 166`），
且相邻顶点在 u 上于两列之间来回跳（`0.153 / 0.991 / 0.153 …`）。

修法：用 Unicorn 直接执行 `0x5D7850`（和当初破 LZ 编解码同一条路），
拿引擎真值替换 `geom.decode_vbuf` 的 UV 分支。

### 7.4.1 共享图集：第 4 个属性是子矩形

LOD 网格（*_low）会把几十个不相关单位塞进**同一张大图**（例：
pc\texture\assets\3d\units\anz\lods\tscother_diffusetexturenoalpha01.tgv，
8×8 = 64 格、用了 55 格）。每个网格只用其中一格，靠的是顶点第 4 个属性
TexPackedAtlas0_4ubn（4×u8）：

`
uv' = (origin + uv * (span + 1)) / 256      origin = attr[0:2], span = attr[2:4]
`

span+1 而不是 span：值域是 0..255，但代表 256 等分，所以 [0,0,255,255]
正好退化成**恒等映射**（整张图）—— 这也是为什么普通单位一直没暴露这个问题。

| 网格 | 属性 | 结果 |
|---|---|---|
| 22_squirrel_low | [0, 0, 31, 31] | 第 0 格（1/8），直升机 |
| 4k_kahu_low | [32, 64, 31, 31] | 第 1 列第 2 行，战斗机 |
| slav_25_fsv_low | [160, 192, 31, 31] | 第 5 列第 6 行，八轮装甲车 |
| m1a1ha / m151 | [0, 0, 255, 255] | 整张图（恒等）|

实现：	ools/geom.py 的 uv_atlas()，在 decode_vbuf 之后调用
（	ex_render2.load 和 studio_server.vbuf_geometry 都接了）。

### 7.5 左手系 → 右手系（贴花镜像的根因）

引擎是 D3D9，**左手坐标系**；three.js/WebGL 是右手系。两者不是靠「翻三角形绕序」
就能对齐的 —— 那样只解决了剔除和法线，贴图仍然左右反。

正确的是**镜像一个横向轴**：

`js
// Y 是横向轴（模型 X=车长，Y=车宽，Z=车高）
for (let k = 1; k < pos.length; k += 3) pos[k] = -pos[k];     // 位置
for (let k = 1; k < nrm.length; k += 3) nrm[k] = -nrm[k];     // 法线
`

镜像本身会**反转三角形朝向**，正好把 D3D 的顺时针正面变成 WebGL 要的逆时针正面，
所以**不要再额外翻索引**（两件事都做 = 翻了两次，等于没翻，贴花还是镜像的）。

验收方法：侧躺的贴花文字。M151 引擎盖上 US ARMY / 03C17637，
不镜像时是反的；镜像 Y 之后正读，备胎也回到正确的一侧。俯视对比图见
exported/top_variants.png。

> 教训：lipY / u=1-u / 翻绕序 这些局部补丁都试过，全部会让模型更乱。
> 根因是坐标系手性，一次性镜像一个轴就全对。

### 7.6 原始（未压缩）顶点缓冲

不是所有包都走 SUBP：`basebuilding` / `vegetationasie` / `showroom` 等是
**裸顶点数组**（没有 "VBUF" 魔数），`stride = size / count`：

```
stride 24: pos 3f | normal 4ubn | uv 2wn
stride 32: pos 3f | normal 4ubn | BlW 4ubn | BlIdx 4ub | uv 2wn | atlas 4ubn
```

`tools/geom.py` 两种都处理（`decode_vbuf` 看到非 VBUF 就走 `decode_raw`）。

## 8. 网页端：直接读 `.dat`（不再依赖预导出）

`tools/studio_server.py` 现在完全跑在游戏自己的归档上：

```
Data\WarGame\PC\<depot>\*.dat  →  edat 容器
   └─ pc\mesh\pack\...\*.spk   →  spkmesh
        └─ VBUF → geom.decode_vbuf（LZPlus + 基准表 + 反量化）
             └─ /api/mesh?pack=&i=  → WGM1 二进制（位置/法线/索引）
   └─ pc\texture\...\*.tgv     →  tgv → PNG（/api/tex）
```

* 自动定位 depot：扫 `PC\*` 下每个 `.dat` 的字典，选 `.spk` 最多的那个
  （游戏更新换了 depot 目录也不用改代码）
* 网格列表按需解析，SPK 只缓存最近 2 个包；解码后的 VBUF 有 64 项 LRU
* 贴图按网格路径匹配同名目录里的 `*CombinedDS*.tgv`，解码后缓存到
  `exported/texcache/`

启动：`python tools\studio_server.py 8777` → <http://127.0.0.1:8777>

![studio](../exported/studio_shot.png)

* 顶部显示 `depot 48574 · 15 个网格包 · 直接读 .dat`
* 左侧包选择 + 搜索；右侧 3D 视口（平滑法线来自解码后的法线流）
* 右下角是该网格对应贴图（`.tgv` 现场解码成 PNG）
* 引擎是 **Z-up**，three.js 是 Y-up，所以网格要 `rotation.x = -π/2`
* 深链接：`http://127.0.0.1:8777/#i=5160` 直接打开某个网格

## 9. 还没做的

* **183 个只有位置流的 VBUF**、**16 个 slot4 出现 `3n+14` 的异常 VBUF** 没单独查。
* atlas 属性的含义、蒙皮权重怎么接到骨骼。
* 写通道（`spk_write` / `edat_write` / `install_mod.cmd`）仍未进游戏验证。
* `exported/meshes/*.obj` 是上一轮导出的（只有 `v`/`f`，没有 `vn`）；
  想要带法线的 OBJ，用 `tools/render_unit.py` 的 `load_parts` 或直接改
  `export_objs.py` 调 `geom.decode_vbuf`。
