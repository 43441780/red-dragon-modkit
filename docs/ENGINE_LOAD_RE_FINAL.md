# 网格包新增节点：完整反逆向报告（未打通，附下一步）

> 生成时间：2026-11-20 03:2x。会话共 22 轮，全部结论都来自**实际启动游戏**验证。
> 结论：**数据侧已穷尽，墙在引擎里**；本文档把"能做什么/不能做什么/墙的精确形状/下一步"讲清楚。

---

## 1. 目标与结果

目标：让 Wargame: Red Dragon 真正用上**新添加的网格节点**（不是改现有模型），
军械库不崩、游戏内可见并截图。

结果：**未达成**。NDF 侧全部打通；网格包侧的新增节点会被引擎在**进战斗时**卡死。

---

## 2. 已验证可用的能力

| 能力 | 证据 |
|---|---|
| 把任意单位换到任意**出厂网格**（改 `FileName` 一个属性） | ✅ 进战斗、选卡正常 |
| 克隆任意 NDF 对象（资源/描述符/模板/载体） | ✅ 同上 |
| `add_string` 新加路径字符串（内容为出厂路径） | ✅ 同上 |
| 改网格包里的**值**：节点 `mm_idx`、顶点流字节、没人引用网格的名字 | ✅ 进战斗 |
| 网格包内**索引移位**（把出厂网格顶到 6142、mm/single 重排） | ✅ 进战斗（指向被移位的那条时） |

**目标网格必须满足**（否则选卡崩在 life owner 路径 `0x146DBE2`）：

1. **子部件数 = 1**（T-80/M1_Dest/Bambou 这些 2 子部件的会崩）；
2. **不是静态 decor**（植被无骨架，履带单位用不了）；
3. 路径必须是**出厂已有**。

已验证可用例子：`usmc\lav_25`、`us\m1_abrams_mid`；
`retarget`（把出厂节点的 `mm_idx` 换成 LAV 的记录）也能正常工作。

---

## 3. 墙的精确形状

| 实验 | 结果 |
|---|---|
| 包末尾补 88 个零字节（大小变、段偏移不变） | ✅ 进战斗 ⇒ **包大小不是限制** |
| 改顶点流 1 字节 | ✅ 进战斗 ⇒ **无整包校验** |
| 同长度改一条**没人引用**的网格名字 | ✅ 进战斗 ⇒ **名字不受校验** |
| 同长度改一条**有单位引用**的网格名字 | ❌ 卡死（模型缺失，载入等待） |
| **字典里多一个节点**（任意位置、任意计数、任意 `entry_size`、任意记录来源） | ❌ **载入期无限递归、卡死** |

卡死实证（`cdb -p` 附加后 dump 栈）：

```
主线程栈被 0x0057AB50 / 0x0057AC96 的递归占满（栈底也是递归），
每帧参数恒定 (0x0017ba70, 0x20, 0x0075ea50)，每帧都带 SEH 处理器 0x01820848
0x0057AB50 内部：mov ecx,[esi+4]; lea eax,[ecx+esi]   ← entry_size 当"子树末尾"用
```

⇒ 引擎在进战斗时对**网格字典构建出的树**做递归遍历，多一个节点就让递归**不终止**。

---

## 4. 已排除的假设（不要再试）

| 假设 | 实验 | 结论 |
|---|---|---|
| 子部件数无关 | 早期用 M1_MID 反驳 | **错**：MID 恰好 1 子部件，规律成立 |
| 材质/SkinningRemapping 不匹配 | 换 LAV 记录重试 | 无关（真正判据是子部件数）|
| 骨架包需要配对节点 | 追加匹配骨架节点 | 无关 |
| 两个包合并 | 改基础层 `48574\ZZ_1.dat` | **补丁包按名字完全覆盖基础包** |
| `mesh_all.ppk` 是网格白名单 | 5948 条 × 24B，尺寸 4160/2112/1088/320 | 是**贴图缓存**；各种 hash 0 命中 |
| 载入期遍历字典 | 新节点放越界 `mm_idx`/材质 id | 载入期**不读**节点级字段（但遍历树结构）|
| exe 里有路径表 | 扫 `.rdata/.data`：哈希 dword 段、64 位哈希段、指向路径字符串的指针段 | **三种形态全为 0**；exe 里 `.ase2ndfbin` 出现 **0** 次 |
| 包大小受限 | 补零 88 字节 | 无关 |

---

## 5. 工具清单（本次新建/修正）

| 工具 | 作用 |
|---|---|
| `tools\pack_sections.py` | **正确的 SPK 段重写器**：段内增删、4 字节对齐、保留未知段、修段表/头部/尾部 |
| `tools\find_hash_runs.py` | 扫 64 位哈希段 |
| `tools\find_path_pointer_table.py` | 扫"指向 mesh 路径字符串"的指针数组 |
| `tools\append_skel.py` | 给骨架包正确追加匹配节点 |
| `tools\insert_before_last.py` / `insert_mesh_mid.py` | 网格节点插入（含 mm/single 记账与 stride 修正）|
| `exported\_ndfx\append_1sub.py` | 末尾追加节点（任意子部件数、可分离 bbox/flags 来源）|
| `exported\_ndfx\rename_same_len2.py` | 按全路径匹配、同长度改节点名 |
| `exported\_ndfx\unused_meshes.py` | 统计"包里有、NDF 没人引用"的 119 条网格 |
| `exported\_ndfx\retarget_node.py` | 改某节点 `mm_idx`（判据分离用）|

---

## 6. 下一步（给接手的人）

### 6.1 定位"从包字典建树"的代码（推荐）

- 递归遍历器 `0x0057AB50`、包装 `0x0057A910` **都是间接调用**（无直接 xref），
  需要从调用点向上做数据流分析，或直接在 `0x0057A910` 入口下断并打印 `[esp]`（返回地址）
  来抓调用者（本次尝试因窗口焦点问题未取到，方法本身可行）；
- 关键参数：`arg3 = 0x0075EA50`（回调）、`arg2 = 0x20`、`arg1` 指向栈上的树对象。

### 6.2 或者改走"占槽位"

把 `tools\gen_new_model.py` 生成的 `newmodel.w3dg` 用 `tools\apoc_bind.py`
写进一条**没人使用的出厂车辆网格**的 vbuf（1 子部件、带骨架）。
能立刻在游戏里看到自己的几何，但属于"改既有网格数据"，与原始要求冲突。

### 6.3 环境注意（血泪教训）

1. Epic 版必须**Epic 启动器在运行**，否则 `WarGame3.exe` 3 秒静默退出；
2. 每次实验后恢复三份文件（`ZZ_1.dat` 在 `130278\131544\`、两份 `NDF_Win.dat`）；
3. 验证判据必须三条同时满足：**pid 不变 + 内存 > 800MB + 截图是战场地图**；
   崩溃后 CrashRpt 会重启进程，只"活着"是假象；
4. `cdb -p <pid> -cf <script>` 的 `-c` 参数会被 PowerShell 的引号搞坏，用脚本文件。

---

## 7. 2026-11-20 凌晨补充（第 23–28 轮）

### 7.1 新硬事实：路径按**原文**匹配（大小写敏感）

| NDF 字符串 | 网格包里的名字 | 结果 |
|---|---|---|
| `GameData:/Assets/3D/Units/USMC/LAV_25/LAV_25.Ase2NdfBin`（出厂原样） | `\lav_25.ase2ndfbin`（小写） | ✅ 正常 |
| `GameData:/assets/3d/units/usmc/lav_25/lav_25.ase2ndfbin`（全小写） | 同上 | ❌ 进战斗崩 |

### 7.2 已排除的"路径集合来源"

| 候选 | 实验 | 结论 |
|---|---|---|
| exe 里的字符串数组 | 扫 `.ase2ndfbin` / `assets\3d\units` | 出现 **0** 次 |
| exe 里的哈希数组 | 32 位哈希段、64 位哈希段两种启发式 | 0 段 |
| exe 里的指针数组 | 指向路径字符串的指针段 | 0 段 |
| 基础层 NDF（`48574\NDF_Win.dat`） | 把新路径字符串 `add_string` 进去 | **仍然崩** ⇒ 否 |
| 补丁层 NDF 的新增字符串 | 多轮实验 | 只对"出厂路径文本"有效 |

### 7.3 卡死（加节点）的机制

- `cdb` 附加后 dump：主线程栈被 `0x0057AB50`/`0x0057AC96` 的递归**占满**（栈底也是递归）；
- 回调 `0x0075EA50` 是一个 **40 字节元素的 `vector::push_back`**
  （`count=[esi+0x10]`、`capacity=[esi+4]`、`lea ecx,[ebx+ebx*4]; lea edi,[eax+ecx*8]`、`movups` 拷 32 字节）；
- ⇒ 遍历在"把节点不断 append 进 vector"，而树是**环状**的 ⇒ 永不终止、内存持续增长；
- 外部入口：`0x0050C2D8`（某个 for_each 辅助）→ 包装 `0x0057A910` → 遍历器 `0x0057AB50`；
- 试过并否证的"环"成因：`entry_size` 取 0/`len(raw)`、名字有无 `\` 前缀、节点参数来源、
  记录来源、插入位置、网格计数、包大小、骨架包配对。

### 7.4 顺带做出来的工具（可用）

`tools\swap_unit_model.py`：一条命令把任意单位换成任意**出厂**网格，端到端验证通过
（`exported/ui_tool_validated.png`：M1 卡片里的剪影变成 LAV-25）。
它会检查"子部件数 == 1"、"不是静态 decor"，并沿用出厂字符串的原始大小写。

---

## 8. 结论（给接手的人）

- **NDF 侧**：完全可用（克隆对象、加字符串、改指向、改属性都实测通过）；
- **网格包侧**：只能改"值"（`mm_idx`、顶点数据、没人引用网格的名字），**不能加节点**；
- **路径解析**：只认出厂文本，且大小写敏感；来源既不是包、也不是 exe、也不是基础层 NDF；
- 想真正打通，必须**静态反汇编"载入期建路径表"的那段代码**（现有线索：
  `0x0050C2D8` → `0x0057A910` → `0x0057AB50`，回调 `0x0075EA50` 是 vector::push_back）。

若只需要"游戏里看到自己的模型"，用 `apoc_bind.py` 把自定义 `.w3dg` 写进一条**没人用的
出厂网格**的 vbuf（1 子部件、带骨架），这是目前唯一能出画面的路径。

---

## 9. 2026-11-20 04:2x 补充（第 29–30 轮）

### 9.1 新硬约束：**基础层档案大小不能变**

| 基础层 `48574\ZZ_1.dat` | 大小 | 游戏 |
|---|---|---|
| 原样 | 707,559,424 | ✅ |
| 同长度改名 | 707,559,424 | ✅ |
| 加一个节点（+76） | 707,559,500 | ❌ **启动即退**（不是崩溃） |

补丁层（`130278\131544\ZZ_1.dat`）没有这个约束（+76 也能启动）。

⇒ 想在**基础层**里加东西，必须做**净大小不变**的编辑：
从包里删掉等长字节。唯一可用的富余空间是
`SingleMaterialMeshes` 之后、`Index1DBufferHeaders` 之前那段 **3.1 MB 未知区域**
（§12.66 确认无任何已知段覆盖；其末尾是一张 `(offset, count, index)` 的 12 字节表）。

### 9.2 "两个包同时加节点"尚未验证

已写 `exported\_ndfx\append_any.py`（对任意 spk 包追加节点，含 mm/single 记账），
补丁包 6142→6143、基础包 5591→5592 都构造成功、`edat`/`spkmesh` 均可解析，
但**基础包大小变了 → 游戏启动即退**，所以实验还没跑起来。

要推进：给 `tools\pack_sections.py` 增加"净大小不变"模式（一处增、一处等长删，
并保持未知段里的表位置不变），再重跑。

### 9.3 环境反复出问题的根因（记录备查）

游戏"启动即退"的三个原因，按出现频率：
1. `EpicOnlineServices` 服务自动停止 → `Start-Service EpicOnlineServices`；
2. 上次异常退出的 "Game did not terminate properly" 对话框 → 发一次 ENTER；
3. 系统内存被后台任务吃光（曾出现只剩 0.6 GB）→ 杀掉泄漏进程。

处理完这三条后等 ~80 秒即可进主菜单（内存 ~843 MB）。

---

## 10. 下一步的三个具体实验（环境恢复后可直接做）

### 10.1 给递归遍历器加"深度保护"（最有希望）

卡死的直接原因是 `0x0057AB50` 递归不终止（栈被占满）。
若在遍历器入口加一个**全局深度计数器**，超过阈值就直接返回，
卡死会变成"遍历提前结束"——如果引擎只是需要遍历完成来建表，
这样就能进战斗，进而可能让**新路径被解析**。

递归调用点只有两处：
```
0x0057AC46  call 0x0057AB50
0x0057AD06  call 0x0057AB50
```
实现：找一段 int3 填充做 code cave，写桩函数
`inc dword ptr [cave_counter]; cmp dword ptr [cave_counter], LIMIT; jae skip; call 0x57AB50; ...`，
再把上面两个 call 改成 `call stub`，退出时 `dec` 计数。
（`tools\asm.py` 已能定位与反汇编；写 PE 需要补一个"写 .text + 改 VA"的小工具。）

### 10.2 让遍历器"跳过带环的子树"

在 `0x0057AB50` 里，`[esi+4]`（子树末尾）与 `esi` 比较处加一句
`cmp eax, esi; jbe <return 0>`——即"子树末尾 ≤ 自身起点就直接返回"，
这正好能截断"节点是自己后代"的环。

### 10.3 只改数据再试一次"中间插入 + 1 子部件 + 出厂路径"

`tools\insert_before_last.py` 现在已经能做出"结构全绿、朝向正确"的中间插入，
配上 1 子部件的 LAV 记录与**出厂路径**（把某条没人用的出厂网格改名腾出位置但要
保持字典排序）——不过 §12.60 已证明"同路径两条"会卡死，所以这条要先解决排序/唯一性。


---

## 11. 环境故障总结（48 轮时的最终状态）

| 现象 | 原因 | 处理 |
|---|---|---|
| 游戏启动 3–10 秒静默退出 | `EpicOnlineServices` 主服务崩溃（退出码 77）→ `EpicGamesLauncher` 起不来 → 游戏拿不到授权 | **重启电脑**；仍不行则重装 Epic Online Services |
| 启动后弹 "Game did not terminate properly. / Do you want to load the last known good configuration?" | 上一次异常退出留下标记 | 对该对话框发 **`y`**（= 是，加载上次良好配置），游戏即可继续 |
| 想自动化启动 | 直接 `Start-Process WarGame3.exe` 常常失败 | 先把 **Epic 启动器窗口置前**，再启动游戏；`tools\launch_game.ps1` 已封装这套仪式并自动重试 |

**判断"真的进主菜单"的唯一可靠信号**：内存 **≥ 800 MB**（实际 843–845 MB）。
停在 **~703 MB** 不动 = 卡在载入（这是"加节点"的典型表现）。
崩溃后 CrashRpt 会重启进程，只看"进程存在"会误判。

## 12. 全部备份清单（当前与实际文件 **0 差异**）

```
exported\ZZ_1_131544.orig        201 MB   补丁层网格包档案
exported\ZZ_1_BASE.orig          675 MB   基础层档案（48574）
exported\NDF_Win_131544.orig      23 MB   补丁层 NDF（130278 与 131544 两份相同）
exported\NDF_BASE_48574.orig      23 MB   基础层 NDF
exported\WarGame3.exe.orig        29 MB   游戏主程序
exported\Option.ini.brokencopy     ~2 KB  用户配置（已还原）
```

## 13. 恢复命令（一次性）

```powershell
$d = "D:\Program Files\Epic Games\WargameRedDragon\Data\WarGame\PC"
Copy-Item exported\ZZ_1_131544.orig "$d\130278\131544\ZZ_1.dat" -Force
Copy-Item exported\ZZ_1_BASE.orig   "$d\48574\ZZ_1.dat"        -Force
Copy-Item exported\NDF_Win_131544.orig "$d\130278\NDF_Win.dat" -Force
Copy-Item exported\NDF_Win_131544.orig "$d\131544\NDF_Win.dat" -Force
Copy-Item exported\NDF_BASE_48574.orig "$d\48574\NDF_Win.dat"  -Force
Copy-Item exported\WarGame3.exe.orig "D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe" -Force
```

运行 `tools\verify_state.ps1`（若存在）或按 README_HANDOVER 第 6 节的对照表逐项比对。

---

## 14. 收尾（第 50 轮）

### 14.1 本轮确认的启动配方（已写进 `tools\launch_game.ps1`）

```powershell
Start-Service EpicOnlineServices          # 服务自己只活 ~6 秒
Start-Sleep -Milliseconds 800
Start-Process "D:\...\WarGame3.exe"       # 游戏在这 6 秒里完成授权初始化
# 4 秒内出现 "Game did not terminate properly." -> 发 y
# 成功：内存 48 → 166 → 455 → 844 MB
```

**成功率仍然低**（同一配方同一分钟内有时两次都成功，有时连续两次"进程没起来"），
但只要出现该窗口，就能支撑 1–2 次实验。

### 14.2 目前最好的一条线索

「补丁版 exe（递归保护）+ 加节点包」曾推进到 **485 MB 才崩**，
而「原版 exe + 加节点包」是**卡在 703 MB 的无限递归**。
⇒ 递归保护**确实消除了卡死**，崩溃点后移，说明这条路是通的；
剩下的是"新节点在别处让引擎崩"（很可能是 §12.59 提到的 life-owner/子部件表）。

### 14.3 若继续（环境必须稳定）

1. 先用原版 exe 连续两次进 844 MB 建立基线；
2. 补丁 exe + 原版包：能进 844 ⇒ 补丁安全；不能而原版能 ⇒ exe 完整性校验（该路封死）；
3. 补丁安全后：补丁 + 加节点包进战斗，抓 485 MB 处的崩溃（用 cdb 附加，看栈）；
4. 根据崩溃点决定是补数据（子部件/记录）还是继续改引擎。

### 14.4 交付物清单（最终）

```
docs\README_HANDOVER.md        一页交接索引（先看这个）
docs\EXPERIMENT_MATRIX.md      45 个实验速查表（A–G 七类）
docs\ENGINE_LOAD_RE_FINAL.md   逆向报告 + 三个下一步 + 环境/备份/恢复 + 本文
docs\MODEL_SWAP_GUIDE.md       换模型实操指南（已验证的能力）
docs\HANDOVER.md               逐轮日志（§1–§12.100，270 KB）
tools\swap_unit_model.py       一条命令换模型（端到端验证过）
tools\pack_sections.py         正确的 SPK 段重写器
tools\prep_walker_guard.py     递归保护补丁（生成/安装/还原）
tools\launch_game.ps1          EOS 配方 + 自动重试启动
tools\patch_exe.py             PE 字节/call 补丁工具
exported\*.orig                全部原版备份（exe + 5 个数据文件，约 1.8 GB）
exported\ui_tool_validated.png 换模型成功的截图
```
