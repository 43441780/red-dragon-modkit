# 模型/VBUF 载入流程（WarGame3.exe，符号化反汇编版）

> 依据：`exported\engine_functions.json`（RTTI/PE/交叉引用符号清单）、
> `tools\re_annotate.py` 带符号反汇编、`tools\re_functions.py trace/refs`、
> 崩溃 dump 内存扫描（`tools\minidump_mem.py`）。
> 相关计划：`docs\PLAN_ENGINE_SYMBOLS.md`。

## 1. 载入调用链（已确认）

```
TResourceDescriptorMeshPack::vfunc[12] (0x75EC40)     ; 网格包描述符的加载入口
  └─ 0x75EDA6 → sub_75F100 → sub_765480 → sub_767600  ; 逐流/逐资源处理
        └─ sub_75BDA0 = TResourceMeshPackCompressedVertexBufferResource 构造函数
```

```
TResourceMeshPackCompressedVertexBufferResource::vfunc[14] (0x7623D0)  ; Load
  ├─ 0x662ED0(0x30)                         ; 分配 base 表对象
  ├─ 0x660CD0(base_obj, [res+0x4C], [res+0x50])
  └─ 0x5EF080(arg1=[res+0x50]=count,
               arg2=&{[res+0x54]=stream data ptr, [res+0x58]=size},
               arg3=&{base 对象字段}, arg4=0, arg5=1)
        ├─ 0x50E0C0(data,1)                 ; 字节序判定
        ├─ 0x5992B0 / 0x529070 / 0x4F77D0   ; 建内存流对象
        ├─ 0x4F7F70                         ; 以 vbuf 数据建 "VBUF 流" 子对象 ([ebp-0xb4])
        ├─ 0x5E5A70(&dst, &src)             ; u8 熵解码（base 码流）→ base 字节
        ├─ 0x6603B0(count, data, flag)      ; base 表解码（decode_bases）
        └─ SUBP 解码 + 反量化
```

类符号（`re_functions.py slots`）：

```
TResourceMeshPackCompressedVertexBufferResource  vtable 0x1970E38
  [0]0x75DC00 [2]0x769A80 [12]0x75FC80(克隆) [13]0x678560 [14]0x7623D0(Load)
```

## 2. 资源对象字段（dump 内按 vtable 扫描实测）

```
+0x4C = 指针（base 表相关对象/另一份数据）
+0x50 = 顶点数 count        （例：7593）
+0x54 = 流数据指针
+0x58 = 流大小              （例：0x33624 = 210,468 = 转换后的 vbuf 大小）
+0x5C..+0x68 = 0
```

构造函数 `sub_75BDA0`（`ret 0x14`，5 个参数）：
`arg1=&local, arg2=count, arg3=data ptr, arg4=size, arg5=base 对象`。
`vfunc[12]`(0x75FC80) 只是克隆（把源对象 +0x4C/+0x50/+0x54/+0x58 原样传入构造函数）。

## 3. "追加 vbuf → base 解码器 NULL"（0x660490）的崩溃点

崩溃签名：`decode_bases(count=7593, data=NULL, flag)` 在 `0x660490` 解引用 data 崩。
调用点 `0x5EF23E`（位于 `0x5EF080` 内）：

```
0x5EF22B  mov eax,[ebx+8]        ; ebx = 流对象，[+8] = 布局/字节序标记
0x5EF22E  cmp eax,2
0x5EF231  lea ecx,[ebp]
0x5EF234  sete al
0x5EF237  push eax               ; flag = ([ebx+8]==2)
0x5EF238  push [ebp-0x1C]        ; data  ← 崩溃时 = NULL
0x5EF23B  push [ebp+0x50]        ; count（=arg1，dump 里 0x1DA9=7593 ✓）
0x5EF23E  call 0x6603B0
```

**同一崩溃 dump 的栈帧实测**（`minidump_mem` 读帧链）：

```
[0x5EF080 帧]
  +0x50 = 7593        arg1 count ✓
  +0x54 = 0xD939A9C   流数据指针（非空）
  -0x1C = 0           ← 传给 decode_bases 的 data，NULL（崩因）
```

`[ebp-0x1C]` 是**帧内对象 `[ebp-0xB4]` 的字段**（对象在 `0x5EF17B` 由 `0x4F7F70` 构造，
覆盖 `-0xB4..-0x64`，字段偏移 0x48 即 `-0x1C`）；它保存"VBUF 流子对象"的
**base 码流 payload 指针**，由该对象虚函数 `vfunc[+0x24]` 返回：

```
0x5EF1A6  call [edx+0x24]        ; edx = 对象 [ebp-0xB4]
0x5EF1A9  mov [ebp+0x1C], eax    ; ← 返回 NULL 时，后面 push 进 decode_bases 的就是 NULL
0x5EF1DF  lea eax,[ebp+0x1C]     ; 作为 src 结构 {ptr,len=[ebp+0x20]} 传给 0x5E5A70
```

⇒ **根因定性**：`0x5EF080` 为 vbuf 建的"VBUF 流对象"没能提供 base 码流数据指针
（`data()` 返回 0）。资源对象本身的 count/size/data 字段都是对的（dump 实测），
所以问题出在 `0x5EF080` 对 vbuf 数据的二次解析/封装上。

进一步线索（dump）：崩溃时 `[res+0x54]` 指向的缓冲区头 16 字节为
`00 00 00 00 00 00 00 00 10 91 01 00 ...`，**不是 "VBUF"**；
而整个 dump 里只找到 1 处 "VBUF" 签名（0xA34F890，属于可正常加载的 vbuf）。
即：追加/重指向的 vbuf 在进入 `0x5EF080` 时，其头部已不是合法 VBUF
（或数据未被真正读入），导致流对象 `data()`=0。

## 4. 实验矩阵（P3 时期，已验证）

| 操作 | 结果 |
|---|---|
| vbuf 数据**原地覆盖**（同尺寸） | ✅ 游戏正常 |
| vbuf 原地覆盖，单 vbuf ≤ 196,608 B (0x30000) | ✅ 正常（195,284 OK，198,264 崩）|
| vbuf **追加**到 section 末尾，且被记录引用 | ❌ 0x660490（base data NULL）|
| vbuf 追加但**不被任何网格引用** | ✅ 游戏能启动（数据没被加载）|
| 追加数据 + 复用已有 vbuf id | ❌ 0x660490 |
| 追加数据 + 新 vbuf id | ❌ 0x660490 或 EIP=0x1 |
| 原地覆盖 + 全 raw（无 SUBP） | ✅ |
| 原地覆盖 + raw base + 压缩 SUBP（混合）| ✅ |

⇒ 结论：**"数据必须在原始 section 范围内原地覆盖"** 是当前唯一可靠的落地方式；
追加/重指向会让 `0x5EF080` 建流失败（base payload NULL）。
（P3 的解决方式是"回收未引用 vbuf 空间 + 原地放置"，因此不受此限。）

## 5. 未决问题（下一步）

1. 精确找出 `[ebp-0xB4]` 对象 `vfunc[+0x24]` 返回 0 的**判定条件**
   （候选：① 引擎按 pack 打开时的旧长度截断，追加区读成 0；
   ② section 尺寸窗口/0x30000 暂存缓冲；③ VBUF 头校验失败路径）；
2. 方案：给 exe 打运行时日志补丁（代码洞写入全局缓冲区），用 CrashRpt dump 读回
   `[res+0x54]` 内容、`0x5EF168` 构造参数、`vfunc[+0x24]` 返回值，即可定死。
3. 若能修掉该限制，则 vbuf 可以任意追加（不再需要回收空间/原地同尺寸）。

---

## 2026-11-23 第 7 轮：运行时插桩（exe 代码洞探针）得到的新证据

### 方法

* 备份 exe（`exported\WarGame3.exe.orig`，SHA256 校验恢复）；
* 在 .text 的 0xCC 代码洞（VA 0x442CAA）写探针，把 `0x5EF1A9`/`0x5EF13A` 重定向；
* 探针在条件满足时执行 `mov [0], reg` 制造写 0 异常，CrashRpt 会导出线程上下文
  （EAX/EBX/EBP 等寄存器 + 栈 + 部分堆页），事后恢复 exe。

### 探针 1：`0x5EF1A9`（u8 base 流 data() 返回值）

正常 vbuf（count=66）命中时：

```
eax = 0x38BD1040   ; data() 返回 = base payload 指针
内存 0x38BD1030 = "VBUF" 0800 a120 0006 0002 64100000  →  blob 头 16B，+11 = 0x02
内存 0x38BD1040 = 01 14 88 00 6e 00 00 00 ...           →  raw u8 base payload（tag 0x881401, count=110）
```

⇒ 正常 vbuf：资源 +0x54 指向 **vbuf 内的 base payload**，`0x5992B0` 解析出的
流对象 +8 字段 = vbuf 头 **blob+11 字节**（正常为 0x02）。

### 探针 2：`0x5EF13A`（`[ebx+8]==0` 判空分支）

崩溃构建 `_cvr2578.dat`（追加/重指向 vbuf）命中：

```
ebx = 0x59BB5450        ; 流对象（0x5992B0 解析 VBUF 头生成）
[ebx+0]=0x10000000 [ebx+4]=0x191 [ebx+8]=0x0  [ebx+0xC]=0xdeadc0de ...
res+0x54 = 0xD8C0A9C 内存：00 00 00 00 10 91 01 00 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00
```

即：对追加 vbuf，**res+0x54 指向的不是 vbuf 数据**，而是一块 `00…10 91 01 00…`
的未填充缓冲；`0x5992B0` 把它当 VBUF 头解析得到 +8=0 → 走 0x5EF13A 的
"空流"分支 `je 0x5EF22E` → **跳过所有初始化**，直接
`push [ebp-0x1C]`（未初始化局部，栈垃圾=0）→ `decode_bases(count, NULL)` → 0x660490 崩。

### 修正后的根因链

1. 追加/重指向 vbuf 的**头部字节本身是对的**（我们所有构建的 blob+11 都是 0x02）；
2. 错的是**资源 +0x54**：它没有指向 vbuf 数据，而指向一块 0 填充的临时缓冲
   （`00 00 00 00 10 91 01 00 …`，两次运行值相同，是引擎结构而非文件数据）；
3. 於是 `0x5992B0` 解析出空流（+8=0）→ `0x5EF13A` 早跳 → 未初始化 data → 崩。

⇒ 下一步只需定位"资源 +0x54 为何被填成这个缓冲"（工厂 `sub_767600` 里
`[ebx-4]` 的来源 / descriptor+0x1F0 共享对象），即可给出最终修复方案。
（追加 vbuf 的 **数据本身** 与 header 都没有问题，P3 的原地通道保持不变即可安全使用。）

---

## 2026-11-23 第 8 轮（补）：资源 +0x54 的来源已完全符号化 —— TSharedMemoryStream

### 1. descriptor+0x1F0 的对象类 = `TSharedMemoryStream@Eugen`

* vtable `0x19361D4`，`re_functions.py slots TSharedMemoryStream` 得到：
  `vfunc[9] = TMemoryStream::vfunc[3] = 0x5168B0` = **GetData()**，实现就是
  `mov eax,[ecx+0x40]; ret`；
* 构造函数 `sub_4F7F70(ptr, size, flag)`：`+0x40 = ptr`，`+0x44 = size`，`+0x4C = flag`；
* 工厂 `sub_767600` 里资源字段：

```
descriptor+0x1F0  ->  TSharedMemoryStream
res+0x54 = [TSharedMemoryStream+0x40] (GetData) + [记录表里的 offset]
           = 流基址 + vbuf 在该 section 内的相对偏移
```

### 2. 运行时实测（探针捕获对象，`_cvr2578.dat` 追加 vbuf 构建）

```
TSharedMemoryStream @0x24AD54C0:
  +0x40 data   = 0x05B94720
  +0x44 length = 0x07D4299C = 131,344,796   ← 正好 = 更新后的 Vertex1DBufferStreams section 大小 ✓
  +0x4C flag   = 1
探针点（0x7677A2 add eax,ebx 之后）：
  EAX = data+offset = 0xD8A3A98   EBX = offset = 0x7D0F378 = 131,134,328（追加 vbuf 的 section 内偏移）
  [EAX..] = 全 0
包内事实：_cvr2578.dat 的 vstream section = 131,344,796，追加 vbuf rel=131,134,328、
size=210,468、abs=149,974,324，文件头 "VBUF" 正常。
```

### 3. 结论（根因链最终版）

1. spk/dat 的所有尺寸字段都更新正确（entry size、dat file_length、spk 头长度、section size）；
2. 引擎按**新 section 大小**建了 `TSharedMemoryStream`（length 字段 = 新大小 ✓），
   偏移也正确（= 追加 vbuf 的相对偏移 ✓）；
3. 但该流在**追加区**的实际内容为**全 0** → 之后 `0x5992B0` 把 0 当 VBUF 头解析
   → 流对象 +8=0 → `0x5EF13A` 空流分支早跳 → 未初始化 `[ebp-0x1C]` 当 data 传给
   `decode_bases` → `0x660490` 崩。

⇒ 即：**引擎的 shared-memory 流的"内容填充"没有覆盖我们追加的字节**
（元数据都对，内容没读到）。修复点在 `sub_765480` 的填充/拷贝路径
（0x7658xx 一带，`add [ebp-0x14], ...` 与 `0x4F7F70` 构造之后的内容写入），
不在资源构造/尺寸字段上。P3 的"原地通道"正是因为数据始终位于原文内容范围，所以不受影响。

### 4. 对使用者的结论

* **原地（同尺寸 / 回收空间）替换 vbuf 是可靠方案**（P3 通道，已多次游戏内验证）；
* **追加/搬家到 section 末尾的新字节不会被引擎内容流读到**（元数据再正确也一样），
  这是"追加 vbuf 必崩"的真正代码级根因；
* 若将来要支持任意追加，需要 patch/绕开 `sub_765480` 的内容填充路径。

---

## 2026-11-23 第 9 轮：**根因定位完成 + 数据级修复通过游戏验证** 🎉

### 根因（最终）

spk 头偏移 **+0x2C** 有一个"**常驻流数据总大小**"字段：

```
+0x2C = Index1DBufferStreams.size + Vertex1DBufferStreams.size
```

引擎在打开网格包时，按这个字段长度建立 `TSharedMemoryStream`
（运行时实测：provider/shard stream 的 data/size 与 +0x2C 完全一致，
见第 9 轮探针：header +0x2C = 0x08766388 = 141,976,456）。

**我们以前追加/增长 vstream 时只更新了 section 表与文件长度，没有更新 +0x2C**，
于是引擎建立的内存流长度停留在旧值 → 追加区字节读不到（全 0）→
VBUF 头解析失败 → 空流分支 → 未初始化 data → `decode_bases(NULL)` 崩。

### 数据级修复（不需要 patch exe）

* 新增 `tools\fix_spk_stream_total.py`：把 +0x2C 设为两段 stream section 大小之和，
  并刷新 dat 字典里的文件 MD5/字典校验；
* `tools\pack_sections.py` 的 `rewrite()` 现在会自动调用 `_fix_stream_total`，
  以后所有走它的构建都会自动保持该字段同步。

### 游戏内验证

| 构建 | 内容 | 修复前 | 修复后 |
|---|---|---|---|
| `_cvfix.dat` | M35 全 raw 追加（210KB，超 192KB 渲染上限）| 载入期 0x660490 崩 | **载入不再崩**（卡面渲染阶段撞已知 192KB 上限，EIP=1）|
| `_cvnfix.dat` | 新 vbuf id（7265，netz 转换 1,108B）追加 + 新节点引用 | 载入期 0x660490 崩 | ✅ **卡片点击后存活**，卡面正常显示（`exported\proof_c7_append_ok.png`）|

⇒ **"追加 vbuf 必崩" 限制已在数据层修掉**：只要 +0x2C 同步，引擎就能读到追加区数据。
后续工作：把 append 能力做成一键工具（`tools\p3_append_vbuf.py`），并用
"自编码 M35（50,540B，＜192KB）追加 + 新 id" 做最终产线验证。

### 探针方法（本轮）

* exe 代码洞（0x442CAA）日志桩：在 `0x765845` 构造 TSharedMemoryStream 前读取
  data/size/descriptor 字段写入 `.data` BSS（0x0219D800），正常继续执行；
* 游戏运行中由外部 PowerShell `ReadProcessMemory` 轮询取样本（不再依赖崩溃 dump）；
* 实测样本 → 定位到 spk 头 +0x2C 字段 → 数据级修复 → 游戏验证。
