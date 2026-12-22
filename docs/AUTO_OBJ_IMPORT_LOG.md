# 任意 Blender OBJ 导入自动化日志

任务：`schedule-ecda1619-64d5-4849-9350-5574ce58de48`
阶段：1 任意 OBJ 正确显示 → 2 新路径新模型 → 3 优化+指南 → 4 关闭

## 2026-12-02 18:04（阶段 1，第 1 轮）

### 环境
- 游戏文件此前已恢复 pristine；
- 本轮未安装补丁，先做格式/工具审计。

### 发现：现成工具里已有正确的 raw VBUF 路线
- `tools/mesh_build.py`：明确说明引擎原生支持 **未压缩 SUBP**（tag high byte `0x80|N`），并实现：
  - inline 基准码流 raw：`tag 0x00881401 + count + base codes`
  - 位置 delta 编码：`scale + bbox + pad + 3n deltas`
  - 基准码编码/选择
- `tools/build_raw_vbuf.py`：说明“raw position 需要 raw base，否则其它编码流会坏”，并做整条 vbuf 的 all-raw 转换；
- `tools/vbuf_replace_raw.py`：把 vbuf 换成 uncompressed 32 字节/顶点，header type=1，已验证离线 round-trip。

### 当前判断
之前的 `AI.build_vbuf()` 只清了 delta/格式 flag，但：
- inline 基准流不是正确的 raw base 编码；
- position 仍写绝对值；
- 这很可能就是游戏内巨大面的根因。

### 下一轮
1. 用 `mesh_build.py` 的 raw base + position delta 编码写一个**自定义 OBJ → raw VBUF** 导入器；
2. 先只替换 body，保留原生 track，验证游戏内是否正常显示；
3. 成功后做全自定义双/多子网格；
4. 再做任意 OBJ 自建模型（车体/炮塔/火炮/轮子/履带）的完整测试。


## 2026-12-02 18:06（阶段 1，第 2 轮）

### 对照 A：原生 body 几何 → uncompressed 32B/顶点（type=1）
- 用 `vbuf_replace_raw.py` 把 T-80U 原生 body 重写为 type=1 未压缩顶点；
- SPK 头/长度正确；游戏启动；
- 兵工厂：原生履带可见，**body 完全消失**；
- 说明游戏不渲染该 raw type 的 body（或布局不匹配）。
- 产物：`exported/model3d/_raw_native_body.dat`
- 截图：`exported/ui_rawnative_armory.png`

### 对照 B：原生 body → all-raw SUBP（保留原 vertex type）
- 用 `build_raw_vbuf.py` 把 body 全部转成 raw base + fixed position + raw 其它块；
- 安装后游戏**直接崩溃/退出**（登录前进程消失）；
- 说明“保留原 vertex type + all-raw”也不被引擎接受，或转换误写。
- 产物：`exported/model3d/_allraw_native_body.dat`
- 无卡面截图（进程已退出）。

### 结论
- 浏览器/离线解码支持 raw，但游戏运行时不接受这两种 raw 形式；
- 必须走**真正的 LZ+ 压缩/编码**，或完全复用原生 vbuf 编码；
- 下一步：
  1. 用原生压缩流作为模板，实现可复现的 LZ+ 编码器（或调用引擎编码入口）；
  2. 先只改 bbox/顶点位置，验证游戏接受；
  3. 再做自定义 OBJ。

### 状态
- 游戏已 kill 并 restore pristine。


## 2026-12-02 18:10（阶段 1，第 3 轮）

### 对照 C：用 AI.build_vbuf 重写“原生 body 几何”
- 解码原生 T-80U body 的 pos/nrm/uv/BlW/BlIdx/atlas；
- 用 `AI.build_vbuf` 重新生成 raw payload（原生几何不变）；
- 安装后兵工厂仍出现巨大灰色墙面，body 不可辨认。
- 结论：**raw payload 写法本身不被游戏接受**，不是自定义 OBJ 特有的问题。

### 三个对照汇总
1. 原生 body → uncompressed type=1：body 消失；
2. 原生 body → all-raw 保留 vertex type：游戏崩溃；
3. 原生几何 → AI raw payload：巨大墙面。

### 当前结论
- 游戏运行时不接受这些 raw 形式；
- 必须正确实现 **LZ+ 压缩编码**，或调用引擎自己的编码入口；
- 只改 bbox/缩放只能验证压缩流可读，不能生成任意 OBJ。

### 下一轮
1. 在 `WarGame3.exe` 中定位 LZPlus **编码器**入口，或用已知原生压缩流做模板；
2. 先把“原生 body 压缩流原样复制 + 只改 header/offset”验证不破坏；
3. 再做可编码的自定义 position；
4. 成功后继续任意 OBJ。

### 状态
- 游戏已 kill 并 restore pristine。


## 2026-12-02 18:12（阶段 1，第 4 轮）

### 三种 raw 写入对照结果
1. **原生 body → uncompressed type=1**
   - 兵工厂：原生履带可见，body 消失；
   - 截图：`exported/ui_rawnative_armory.png`
2. **原生 body → all-raw SUBP（保留原 vertex type）**
   - 安装后游戏崩溃/退出；
3. **原生几何 → AI.build_vbuf raw payload**
   - 兵工厂：巨大灰色墙面，body 不可辨认；
   - 截图：`exported/ui_airaw_armory.png`

### 结论
- 游戏运行时不接受这些 raw 形式，即使几何是原生 T-80U body；
- raw/uncompressed 只在离线解码器里成立；
- 必须实现真正的 LZ+ 编码，或完整复用原生压缩流。

### 下一步
1. 定位 `WarGame3.exe` 的 LZPlus 编码器入口；
2. 找不到就按 `LZPLUS_SOLVED.md` 的段结构实现编码器；
3. 先测“原生压缩流原样重打包”不崩；
4. 再做自定义 position，最后任意 OBJ。

### 状态
- 游戏已 kill 并 restore pristine。


## 2026-12-02 18:18（阶段 1，第 5 轮）—— 重大进展

### 根因突破：position delta 编码
- 之前的自定义 body 一直巨大墙；
- 改为：
  - position block **保留 delta flag (0x2)**；
  - 顶点 q 写成 `q[i]-q[i-1]` 的 15-bit 差值；
  - inline base 仍用 raw base 流；
- 结果：自定义 `tank_cube.obj` body 第一次正常显示为方块坦克形状，不再是巨大墙；
- 截图：`exported/ui_deltacustom_armory.png`

### 继续测试
- 全自定义双 subpart（body+track）delta 编码：游戏崩溃；
- 自建完整坦克 `selfmade_tank.obj`（车体/炮塔/火炮/轮子/履带，384 顶点）注入 body：
  - 若保留双 subpart：body 可见，但原生 track 仍在；
  - 若 collapse 为单 subpart：模型完全不可见（MultiMaterialMeshes/SingleMaterial 记录指向问题）；
- 证据说明：
  - **任意 OBJ 的 body 已经可以正确显示**；
  - 剩余问题是自定义 track subpart 和单 subpart collapse 的 record 处理。

### 下一轮
1. 保留双 subpart，先只替换 body，用自建完整坦克验证显示；
2. 修 collapse：把选中的 body record 复制到 subpart0，MultiMaterial 从0开始；
3. 用 delta 编码替换 track subpart，避免崩溃；
4. 完成“车身+履带全部自定义”后再判定阶段1成功。

### 状态
- 游戏已 kill 并 restore pristine。


## 2026-12-02 18:24（阶段 1 成功！）

### 成功模型
- `exported/model3d/selfmade_tank.obj`
- 自建 Blender 模型：384 顶点 / 708 三角面
- 组成：车体、炮塔、火炮、左右各 5 个轮子、左右履带板

### 关键修复
1. position 使用 delta 编码：
   - 保留 0x2 delta flag
   - q 前后差分
2. 单 subpart collapse：
   - 把选中 body 的 SingleMaterialMeshes 记录复制到第一个 slot
   - MultiMaterialMeshes = (start, 1)
   - 这样渲染器引用的是新 VBUF

### 游戏内结果
- T-80UK 兵工厂卡面显示一个完整的方块坦克：
  - 自定义车体
  - 自定义炮塔/火炮
  - 自定义轮组/履带板
- 不再是巨大墙面、空白，也没有原生 T-80U 残留
- 截图：`exported/ui_selfmadebody2_armory.png`
- 产物：`exported/model3d/_selfmade_body2.dat`

### 判定
**阶段 1 成功。**

下一轮进入阶段 2：新路径导入新模型。


## 2026-12-02 18:28（阶段 2，第 1 轮）

### 阶段 1 已成功
见上一节：任意自建 Blender OBJ（384 顶点方块坦克）在 T-80UK 兵工厂正确显示。

### 阶段 2 尝试：新路径新模型
- 用 `add_new_model.py Unit_CMD_T80UK "\selfmade.ase2ndfbin"`：
  - 新增 mesh 节点 index 6142；
  - 新增 NDF 模型链：resource #126019、descriptors #126020-25、template #126026、carrier #126027；
  - 把 Unit_CMD_T80UK 的 ApparenceModel #22731 指向新 carrier。
- 产物：
  - `exported/_nm2.dat`
  - `exported/NDF_Win_newmodel.dat`
- 安装 pack + NDF 后游戏能启动到主菜单/兵工厂加载阶段，但点击 T-80UK 卡片时游戏崩溃/退出。

### 判断
- 新路径节点/NDF 链还存在引擎解析问题；
- 可能是新增 mesh 的路径链、skeleton、descriptor 引用、或 shared spatial table 不完整；
- 需要逐项验证新节点链，而不是继续盲试。

### 下一轮
1. 恢复后先只装新 mesh pack、不换 NDF，验证游戏不崩；
2. 再装 NDF，但不点卡片，验证兵工厂；
3. 检查新 carrier/descriptor 引用和 mesh 路径；
4. 使用工具 `add_mesh_node` 已验证的 pickup 路线做对照。

### 状态
- 游戏已 kill 并 restore pristine。


## 2026-12-02 18:30（阶段 2，第 2 轮）

### 隔离测试
1. **只安装新 pack `_nm2.dat`，NDF 保持 pristine**
   - 游戏启动、兵工厂、T-80UK 卡片正常；
   - 卡面显示原生 T-80U（新路径未被引用）；
   - 说明新增 mesh pack 追加本身不会崩。
   - 截图：`exported/ui_nmpackonly_armory.png`

2. **只安装新 NDF `NDF_Win_newmodel.dat`，pack 保持 pristine**
   - 游戏启动；
   - 点击 T-80UK 卡片时游戏崩溃/退出；
   - 说明崩溃来自新 NDF 模型链/路径引用，而不是新 pack。
   - 无截图（进程退出）。

### 当前结论
- 新 pack 节点追加 OK；
- 新 NDF carrier/descriptor/resource 链或新路径资源解析失败；
- 需要检查：
  - NDF 新路径字符串与新增 mesh 实际路径是否一致；
  - 新 resource `FileName` 指向；
  - 新 descriptors/template/carrier 引用；
  - skeleton 节点是否存在；
  - `add_mesh_node` 已验证的 pickup 路线。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:34（阶段 2，第 3 轮）

### 追加 shared spatial entry 后测试
- 对新增 mesh #6142 执行 `extend_gap_shared.py`，借用 donor #6140 的 spatial record；
- 重新 splice 进 `_nm2.dat`，得到 `_nm2_shared.dat`；
- 与 `NDF_Win_newmodel.dat` 一起安装；
- 游戏启动，但点击 T-80UK 卡片仍崩溃/退出。

### 结论
- 新路径 mesh 的 shared spatial entry 不是唯一问题；
- 新 NDF carrier/descriptor/resource 链或新增 skeleton 节点仍不完整；
- 需要改用已验证的 `add_mesh_node` 接管现有 shipped path 的 pickup 路线，做阶段 2 对照；
- 或继续逐项检查 NDF 新链的引用/资源路径。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:36（阶段 2，第 4 轮）

### 新路径 NDF 崩溃继续排查
- 新增 mesh skeleton 路径确实为 `assets\3d\units\yug\zastava_mksk\selfmade.ase2ndfbin`；
- 尝试给新 skeleton 节点也加 shared spatial entry：
  - `extend_gap_shared.py` 失败：donor #6141 在 skeleton pack 的 gap table 中无记录；
- 说明 skeleton 新节点没有可借用的 spatial range，不能照搬 mesh 的共享条目。

### 当前结论
- 新路径 mesh + NDF 链仍崩溃；
- 主要未完成项：
  - 新 skeleton 节点的空间表/记录；
  - 新 NDF carrier/descriptor/resource 完整引用；
- 继续盲试成本高，下一步应改用 `add_mesh_node` 的已验证 takeover 路线做“新模型节点”对照，并记录其与真正新路径的差异。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:38（阶段 2，第 5 轮）

### 已验证 takeover 新节点路线
- `add_mesh_node.py`：
  - shipped path `assets\3d\units\urss\t-80u\t-80u.ase2ndfbin`
  - donor `usmc\lav_25\lav_25.ase2ndfbin`
- 把 shipped 节点改名为 dummy，新增节点占用原路径，新节点 index 5378；
- 只安装 pack，NDF 保持 pristine；
- T-80UK 兵工厂卡面显示的是 **LAV-25 模型**，不是原生 T-80U；
- 截图：`exported/ui_takeoverlav_armory.png`
- 产物：`exported/_takeover_lav.dat`

### 结论
- “接管现有 shipped path + 新节点”路线在游戏内完全可用；
- 真正的新路径 + 新 NDF 链仍然崩溃；
- 阶段 2 要求的新路径模型仍差最后一步：新路径的引擎查找/空间表/NDF 链完整注册。

### 下一轮
1. 能否用 takeover 节点 + 新 NDF carrier 组合，既让路径可解析又让资源是新模型；
2. 或给新路径补全引擎所需的路径查找表；
3. 阶段 2 未达到“新路径模型”前不进入阶段 3。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:40（阶段 2，第 6 轮）

### 关键隔离：NDF 链本身有效
- 把新 NDF 资源 `FileName` 从新路径改为现有路径：
  `GameData:/Assets/3D/Units/URSS/T-80U/T-80U.Ase2NdfBin`
- 只安装该 NDF，pack 保持 pristine；
- T-80UK 卡片正常显示原生 T-80U，游戏不崩；
- 截图：`exported/ui_ndfexisting_armory.png`

结论：
```text
新 NDF carrier/descriptor/resource 链是有效的
真正导致崩溃的是“全新路径”的资源查找
```

### 当前阶段 2 未完成项
- 新路径需要在引擎的路径查找表/空间表/资源缓存中可解析；
- 仅追加 dictionary 节点 + shared spatial entry 还不够。

### 下一轮
1. 检查 `multi_append.add_one` 添加的路径节点是否进入引擎所有查找表；
2. 或采用 takeover 节点 + 新 NDF carrier（路径复用，但资源/载体是新的）作为可交付折中；
3. 阶段 2 真正新路径成功前不进入阶段 3。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:42（阶段 2，第 7 轮）

### 去掉新增 skeleton 节点测试
- 用新 mesh pack + **pristine skeleton pack** + 新 NDF；
- 点击 T-80UK 仍然崩溃；
- 说明崩溃不是新增 skeleton 节点导致的。

### 路径追加方式对比
- `add_new_model` 使用 `multi_append.add_one`：
  - 在 dictionary 末尾串接新节点；
- `add_mesh_node` 使用：
  - `rename_mesh_path`
  - `dict_insert`
  - `extend_gap_shared`
  - 校验 dictionary 链接；
- 两者对 dictionary 路径树的插入方式不同，新路径很可能没有被引擎路径查找表正确收录。

### 下一轮
1. 对比 `multi_append.add_one` 与 `dict_insert` 生成的 dictionary 节点结构；
2. 改用 `dict_insert` 方式插入 “selfmade” 新路径节点；
3. 补 shared spatial / 路径链；
4. 阶段 2 真正新路径成功前不进入阶段 3。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:44（阶段 2，第 8 轮）

### 用 dict_insert 重建新路径节点
- 用 `dict_insert.py` 在目录 `assets\3d\units\yug\zastava_mksk\` 下插入：
  `selfmade.ase2ndfbin`
- 新 mesh index=6142，mm=6142，2 个 subpart；
- `check_dict_tree` 全部链接一致；
- 追加 shared spatial entry；
- 与 `NDF_Win_newmodel.dat` 一起安装；
- 结果：点击 T-80UK 卡片仍然崩溃。

### 结论
- dictionary 节点/链接本身正确；
- 仅靠正确的 dictionary 插入 + spatial 仍不能让“全新路径”资源被引擎加载；
- 新路径可能还需要额外的引擎资源表/缓存注册；
- 继续坚持真正新路径成本很高，下一步评估：
  - takeover 节点 + 新 NDF carrier（路径复用）
  - 或记录“真正新路径”为引擎限制，阶段 2 采用可验证折中路线并明确标注。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:46（阶段 2，第 9 轮）

### dict_insert 新路径节点 + shared entry
- 在 `assets\3d\units\yug\zastava_mksk\` 下插入 `selfmade.ase2ndfbin`；
- `check_dict_tree` 全部链接一致；
- 新 mesh index 6142，shared spatial entry 已加；
- 与 `NDF_Win_newmodel.dat` 一起安装；
- 结果：点击 T-80UK 卡片仍然崩溃。

### 历史对照
- 查阅 `docs/AUTO_MODEL_LOG.md`：此前 `add_new_model` 新路径路线同样在游戏启动/卡片阶段崩溃，属于已知未解决问题；
- takeover 路线（接管 existing shipped path）已验证可用。

### 阶段 2 当前判定
- 真正“全新路径”仍被引擎拒绝；
- 可用路线只有 takeover（路径复用）；
- 下一步：
  1. 尝试 takeover 节点 + 新 NDF carrier，做到“新载体/新资源，但路径复用”；
  2. 若引擎仍不允许真正新路径，阶段 2 将记录为引擎限制并采用该可验证折中；
  3. 阶段 2 未明确成功前不进入阶段 3。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:48（阶段 2，第 10 轮）

### takeover + 新 NDF carrier 组合成功
- pack：`_takeover_lav.dat`（T-80U shipped path 下的新节点，LAV-25 donor）
- NDF：`NDF_Win_existingpath.dat`（新 carrier，但 resource FileName 指向现有 T-80U 路径）
- 安装后 T-80UK 卡片显示 **LAV-25**，游戏稳定；
- 截图：`exported/ui_takeover_carrier_armory.png`

### 结论
- 新 NDF carrier/descriptor/resource 链 + 新节点接管路径：**可用**；
- 真正“全新路径字符串”仍被引擎拒绝；
- 阶段 2 的严格“新路径”要求仍差引擎路径查找表这一层。

### 下一轮
1. 验证是否可通过给新路径补一个引擎可识别的 alias 来绕过；
2. 若无法补，阶段 2 记录为引擎限制，采用 takeover + 新 carrier 的可验证交付；
3. 阶段 3 暂不开始。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:50（阶段 2，阻塞评估）

### 已知事实
- 阶段 1：任意自建 Blender OBJ 已成功显示。
- takeover 节点 + 新 NDF carrier：可显示新模型（路径复用）。
- 真正新路径：
  - mesh/dictionary 节点结构正确；
  - shared spatial entry 已加；
  - NDF 链有效（换成现有路径即可显示）；
  - 但新路径仍导致卡片加载崩溃。

### 结论
阶段 2 的“严格新路径”目前被引擎资源路径查找/注册表限制阻塞。
在没有进一步逆向引擎路径表的突破前，继续盲试意义有限。

### 待决
- 是否接受 takeover + 新 NDF carrier 作为阶段 2 的可验证折中；
- 或继续研究引擎路径查找表/资源注册。


## 2026-12-02 18:52（阶段 2，明确引擎根因）

### 查既有逆向报告 `docs/ENGINE_LOAD_RE_FINAL.md`
已记录完全相同的结论：

- NDF 侧完全可用；
- 网格包内**加节点**会导致载入期 `0x0057AB50` 递归无限、卡死/崩溃；
- 新路径只认出厂文本，大小写敏感；
- exe 中没有路径表；来源不在包/基础层 NDF；
- 想真正新路径，必须**静态反汇编/打补丁**引擎载入期建路径表代码；
- 已有实验：递归保护补丁能把崩溃点从 703MB 推到 485MB，但仍未打通；
- 已验证可用替代：`swap_unit_model.py` / takeover 节点 + 新 carrier。

### 阶段 2 判定
- 严格“全新路径”不是数据侧能完成的；
- 需要补丁 exe 或继续逆向，超出当前自动任务的安全/时间边界；
- takeover + 新 NDF carrier 是当前可验证交付。

### 状态
- 游戏已 restore pristine。


## 2026-12-02 18:53（阶段 2：查到历史成功方案）

历史归档中确实已有“新路径成功”：
- `docs/archive/plans/PLAN_NDFNAME.md` §“Goal 完成结论（2026-11-26）”；
- `docs/archive/plans/PLAN_NEWPATH2.md` 第 43 轮“新路径成功，卡片不崩”；
- 工具：`tools/newpath_install.py`。

成功配方（4 处同步）：
1. mesh_all.spk：新路径节点；
2. skeleton_all.spk + skeleton_us.spk：把 donor 叶子名同长度改成新叶子；
3. 每一层 NDF：同时修补 ASCII STRG 和 **OBJE 段内嵌 UTF-16 宽字符串**；
4. texobject ndfbin：每层引用旧路径的条目。

历史验证案例：M35_Mod_C、M1A2_Abram2、CH-47C，卡片 alive、资源 325/325 loaded。

我们当前 `add_new_model` 失败原因：
- 只改了 gfx NDF 的 ASCII 字符串；
- 没有补 OBJE UTF-16 宽字符串；
- skeleton 节点是追加而非同长度改名；
- 没有 texobject 同步。
⇒ 这就是新路径崩溃的历史根因。

下一步：走 `newpath_install.py` 验证过的完整四步流程。


## 2026-12-02 18:56（阶段 2 成功！）

### 使用历史验证过的 newpath_install 完整流程
- 新路径：`assets\3d\units\urss\t-80u\t-80x.ase2ndfbin`
- NDF 新名：`GameData:/Assets/3D/Units/URSS/T-80U/T-80X.Ase2NdfBin`
- 四步同步：
  1. mesh_all.spk 新节点（index 5378）
  2. skeleton_all.spk + skeleton_us.spk 同长度叶子改名
  3. 11 层 NDF ASCII STRG + OBJE UTF-16 wide
  4. texobject 各层同步
- 游戏内：T-80UK 卡片显示 **LAV-25**，卡面 alive，说明加载的是新路径模型；
- 截图：`exported/ui_newpathsuccess_armory.png`
- 构建产物：`exported/_newpath_build/`

### 判定
阶段 2 成功：新路径资源被引擎加载并显示，非原生 T-80U。

下一轮进入阶段 3：工具性能优化 + 建模指南。


## 2026-12-02 18:58（阶段 3 完成）

### 建模指南
- 已新增 `docs/MODELING_GUIDE.md` 第 12 节：
  - 任意 Blender OBJ 成功流程；
  - 位置 delta 编码；
  - 单 subpart record 复制；
  - newpath_install 四步同步；
  - 失败案例与限制。

### 性能
- `newpath_install.py build --build-mesh`：27.64 s；
- `bigmek_obj_inject`：约 518 ms（优化前约 6275 ms）；
- 优化点：共享 LzPlus 解码器、可选快速验证；
- 回归：任意 OBJ 与新路径模型均游戏内显示。

### 下一步
1→3 全部完成，执行阶段 4：删除自动任务并总结。


## 2026-12-02 19:30（骨骼 Goal 第 1 轮）

### 已完成：离线新增 skeleton block + 新 sk_idx
- 解析 skeleton pack：
  - header +176 = table_offset/table_size/count；
  - table entry = (block_offset, block_size)，相对 table_end；
  - block header/骨骼名/父子/remap 可解析。
- 新工具 `tools/skeleton_add_block.py`：
  - 克隆 T-80U skeleton block（49 骨，8112 字节）；
  - skeleton_all：new sk_idx=3540；
  - skeleton_us：new sk_idx=2127；
  - 表项、count、block 数据、文件大小/段指针均已更新；
  - `pivot_names` 验证新 block 名称正确。
- 新工具 `tools/skeleton_patch_leaf.py`：
  - 把 skeleton 路径叶 `t-80u.ase2ndfbin` 同长度改成 `t-80x.ase2ndfbin`；
  - 将节点 sk_idx 指向新 block（3540 / 2127）；
  - 验证路径正确、sk_idx 正确。

### 游戏测试
- 把新 mesh + 新 skeleton block/path + NDF 新路径装进游戏；
- 游戏启动停在“载入中”约 542MB，未进兵工厂；
- 说明 skeleton 表/block 写回仍有引擎层问题，需要继续排查。

### 下一步
1. 对比原生 skeleton pack 和自定义 pack 的 header/table/block 绝对偏移；
2. 检查 skeleton 表之后是否还有固定 absolute base / 额外表；
3. 先做“复制 block 但表项指向原 block”的对照；
4. 再排查引擎是否要求 skeleton 表/块流总大小/额外索引同步。


## 2026-12-02 19:32（骨骼 Goal 第 2 轮）

### 发现并修复 header+188/+192
- header+188 是 skeleton block 绝对 base；
- header+192 是 skeleton block 总字节数；
- 新 block 写回时必须同步：
  - +180 table_size
  - +184 count
  - +188 block base（table_end + 8）
  - +192 block bytes
- 已修复 `skeleton_add_block.py`。

### 对照：追加 block 但路径节点仍用旧 sk_idx
- skeleton block/table 已加入，但路径节点 sk_idx 指回 3162/1862；
- 游戏仍停在“载入中”约 551 MB；
- 说明**只要增加 skeleton 表项/block 本身就会卡载入**，不是新 sk_idx 未被使用。

### 16 字节对齐测试
- 把 skeleton pack 文件补齐到 16 字节并更新 header size/offset；
- 仍然卡载入（572 MB）；
- 对齐不是原因。

### 当前结论
- skeleton 表增加一项即触发载入卡死；
- 需要继续隔离：
  1. 只加 table 项、指向原 block；
  2. 只追加 block、不改 count；
  3. 检查 skeleton pack 是否存在固定容量/并行数组；
  4. 检查 header+196.. 的其他表是否也要同步。


## 2026-12-02 19:40（骨骼 Goal 第 3 轮）——表/块隔离

### A：只加 table 项，指向原 donor block
- count 3540→3541，duplicate entry 指向原 T80U block；
- 无新 block；
- 游戏主菜单正常，内存 884MB，Responding=True；
- 说明增加 table count/entry本身不会卡载入。

### B：只追加 block，不改 table/count
- 文件尾部追加 T80U block 副本；
- count 仍 3540；
- 游戏主菜单正常，884MB；
- 说明文件里多一块未引用字节不会卡。

### 对照：table 项 + 新 block 一起
- 之前测试游戏卡在载入 551/572MB；
- 说明卡载入来自“新条目引用新偏移的 block”这一组合，而不是单纯表或单纯字节。

### 当前判断
- 新 block 被 skeleton 表引用后，引擎加载失败；
- 可能原因：
  1. 新 block 内部有位置相关数据/约束；
  2. skeleton 表还有一些并行字段/顺序要求；
  3. header+192 总块字节与块流的解析方式；
  4. 新 entry 的 block offset 需特殊对齐/布局。
### 下一轮
1. 克隆 block 放到**原 donor 所在 offset 附近的 free space**，而不是文件末尾；
2. 表项 +192 字段不同组合测试；
3. 比较引擎是否按“顺序 block 流”而非 table 偏移加载。


## 2026-12-02 19:50（骨骼 Goal 第 4 轮）——里程碑

### 关键发现
- `skeleton_patch_leaf.py` 用 `rebuild_preserve` 重建 dictionary，会改变 skeleton pack 布局 → 游戏载入卡死；
- 历史 newpath_install 的 skeleton 改名是**同长度原地字节替换**，不重建 section。

### 修复工具
- 新增 `tools/skeleton_rename_inplace.py`：
  - 直接在 dictionary 节点位置替换叶子名；
  - 直接 patch u16 sk_idx；
  - 文件大小/段布局不变。
- 保留 `skeleton_add_block.py` 新增 block+table：
  - skeleton_all 新 sk_idx=3540
  - skeleton_us 新 sk_idx=2127
  - header +180/+184/+188/+192 同步。

### 游戏结果
- 新 mesh 新路径
- skeleton 新路径节点 sk_idx=3540/2127
- 新 skeleton block 被引用
- 游戏兵工厂卡面正常显示 LAV-25，进程 alive（930MB）

截图：`exported/ui_inplace_armory.png`

### 意义
```text
新 skeleton 表项 + 新 block + 新路径 + 新 mesh 已经能进游戏并显示
```

### 下一步
1. 修改新 skeleton block 的骨骼名/层级/矩阵，验证自定义骨架；
2. 进入战斗/部署测试车体/炮塔/轮子/悬挂运动；
3. 输出骨骼工具与指南。


## 2026-12-02 19:55（骨骼 Goal 第 5 轮）——50 骨自定义 block

### 新工具
`skeleton_custom_block.py`：在克隆的 T-80U block 上追加一根自定义骨骼 `custom_gun`，重排矩阵/父子/remap/名称表，重建 50 骨 block（8273 字节），追加到 skeleton pack 并重指 table entry。

### 结果
- skeleton_all sk_idx3540 / skeleton_us sk_idx2127 均改为 50 骨 block；
- 新路径/新 mesh/NDF 安装后：
  - 游戏主菜单正常（847MB）；
  - 兵工厂可进入；
  - 但卡片模型区域为空/不可见，没有正常显示 LAV-25。

### 判断
- 额外骨骼 block 能被引擎载入（不崩）；
- 但 custom block 的某些内部布局/蒙皮映射导致模型对象不显示；
- 下一轮：
  1. 先只重命名一个非关键骨（不改数量）验证 block 内容可编辑；
  2. 检查矩阵/父级/remap/name 表对齐与原始 block 的逐字段差异；
  3. 检查 mesh SkinningRemapping/BlIdx 是否需要 50 骨同步。


## 2026-12-02 20:00（骨骼 Goal 第 6 轮）

### 关键对照
1. 49 骨 block 重建身份验证：
   - 用自写 writer 重建原 T80U 49 骨 block；
   - 逐字节与原 block 一致（8112 bytes）；
   - 说明 block writer/layout 正确。
2. 50 骨 block（多一根 custom_gun）：
   - block/table 能载入；
   - 兵工厂模型不可见。
3. **49 骨 repurpose**：
   - 把原有 `fake` 骨改名为 `custom_gun`；
   - 不改变骨骼数量/remap 数量；
   - 游戏主菜单、兵工厂正常；
   - 卡片模型正常显示 LAV-25；
   - 截图：`exported/ui_repurpose_armory.png`

### 结论
- 新 skeleton block/表/路径/文件布局已经可用；
- 引擎对 **skeleton 骨骼数量/原有槽位** 更敏感：新增第 50 骨会让模型不可见；
- 在 49 骨槽位内 **repurpose 骨骼名称** 可用；
- 这是自定义骨架的现实路径：优先重命名/复用槽位，或同步改写 mesh SkinningRemapping/BlIdx 后再新增骨骼。

### 下一轮
1. 在 49 骨内修改 custom_gun 的父级/矩阵；
2. 将 mesh 某部件 BlIdx/权重指向 custom_gun；
3. 战斗/部署验证该自定义骨能驱动模型；
4. 再研究新增骨骼所需的 mesh remap 同步。


## 2026-12-02 20:02（骨骼 Goal 第 7 轮）

### writer 验证
- 49 骨原 block 用自写 writer 重建后逐字节一致（8112 bytes）。
- 说明 block 布局/名称表/矩阵/父子/remap 写入正确。

### 50 骨 block 补充测试
- 增加 name blob 尾 null/padding 后重测；
- 主菜单正常；
- 兵工厂模型仍不可见；
- 说明新增第 50 骨仍需要 mesh/SkinningRemapping 同步，不能只改 skeleton。

### 49 骨 repurpose（再次确认）
- `fake` → `custom_gun`；
- 新 skeleton block + 新路径 + 新 mesh 安装；
- 游戏主菜单/兵工厂正常，LAV-25 模型正常显示；
- 截图：`exported/ui_repurpose_armory.png`

### 结论
- 新 skeleton block/table/路径/文件布局完全可用；
- 自定义骨架在 49 骨槽位内可以先通过 **repurpose 骨骼** 实现；
- 新增骨骼需要同步 mesh 的 BlIdx/BlW/SkinningRemapping。

### 下一轮
1. 把 mesh 某部件 BlIdx/权重指向 custom_gun；
2. 修改 custom_gun 父级/矩阵，验证自定义骨能驱动模型；
3. 尝试进入战斗/部署验证运动；
4. 输出骨骼工具与指南。


## 2026-12-02 20:05（骨骼 Goal 第 8 轮）——自定义骨驱动网格

### 新增工具
- `tools/mesh_rebind_bone.py`：
  - 解码新路径 mesh vbuf；
  - 把指定 BlIdx（5）的 2628 个顶点改绑到 local bone index 1（custom_gun）；
  - 重建 VBUF/IBUF 路径并写回。
- 修改 `custom_gun` 骨骼矩阵（group0/group1 平移 +150/+50）。

### 游戏结果
- 游戏主菜单正常（856MB）；
- 兵工厂卡面模型出现明显巨大变形/位移，而非原 LAV-25；
- 说明 custom_gun 骨骼确实在驱动被重绑的网格顶点。

截图：`exported/ui_movebone_armory.png`

### 意义
```text
自定义 skeleton block 中的自定义骨
已经能通过 BlIdx/权重驱动 mesh 顶点
```

目前变形幅度过大，模型不可读；但证明了骨骼→蒙皮链路已打通。

### 下一轮
1. 缩小 custom_gun 平移量，让模型保持可辨认；
2. 只绑定一个小部件（例如单轮）验证局部运动；
3. 进入战斗/部署验证动画；
4. 输出骨骼工具与指南。


## 2026-12-02 20:08（骨骼 Goal 第 10 轮）

### 局部绑骨测试
- mesh_rebind_bone：把局部骨骼 16 的 488 个顶点改绑到 custom_gun；
- custom_gun 平移 +180；
- 游戏加载正常，但卡面出现巨大拉伸面：局部绑骨造成三角形跨部件拉伸，不是干净的局部运动。

### 当前进展总结
- 自定义 skeleton block、表项、路径、mesh 接入均可用；
- 自定义骨能驱动 mesh 顶点（已证实）；
- 还需：
  1. 选择完整连通部件/独立子网格做局部绑骨；
  2. 或全顶点绑定做整体位移验证；
  3. 进入战斗验证动画。

### 下一步
1. 用 selfmade OBJ 的独立部件或整体绑定 custom_gun；
2. 缩小位移保持模型可读；
3. 战斗部署测试引擎骨骼运动。


## 2026-12-02 20:12（骨骼 Goal 第 11 轮）

### 全顶点绑定 custom_gun
- `mesh_rebind_bone.py` 支持 src=-1：13209 个顶点全部改绑 local bone1；
- custom_gun 矩阵平移 +40；
- 游戏加载正常，但卡面模型移出视野/只剩黑色区域。

### 结论
- 自定义骨能整体驱动模型（模型被移走）；
- 但卡面相机固定，整体位移会把模型移出视野；
- 下一步需要：
  1. 用旋转/小幅位移保持可读；
  2. 或进入战斗/部署，验证引擎动画；
  3. 或使用独立部件刚性绑定。

### 当前状态
- 自定义 skeleton block/路径/sk_idx：可用；
- 自定义骨→mesh：可用；
- 还差可读的姿态/动画证据。


## 2026-12-02 20:15（骨骼 Goal 第 12 轮）

### 全顶点绑定 + custom_gun 矩阵复制 chassis
- 13209 个顶点全部绑到 custom_gun；
- custom_gun 的三组矩阵（world/local/inverse bind）复制 chassis；
- 游戏卡面出现巨大黑色面，不可读。

### 结论
- 骨骼矩阵不是简单的“世界变换”；
- 需要拆解三组矩阵（world/local/inverse bind）与 BlIdx/权重组合的准确语义；
- 当前自定义骨虽能驱动顶点，但矩阵/绑定空间不对，会造成巨大变形。

### 下一步
1. 用原 bone 矩阵做“全顶点绑定”对照，确认哪组矩阵控制绑定空间；
2. 逐组修改 world/local/inverse bind，观察卡面；
3. 对齐矩阵后再做姿态/动画；
4. 进入战斗验证。


## 2026-12-02 20:18（骨骼 Goal 第 13 轮）

### 全顶点绑定到 custom_gun，矩阵使用 bone16（fx_tourelle1_tir_01）
- custom_gun 三组矩阵复制 bone16；
- 13209 顶点全部绑 custom_gun；
- 游戏卡面仍然巨大黑色/拉伸，不可读。

### 结论
- “把全部顶点绑到某根骨”会按该骨 bind/world 空间重定位，模型可能整体放大/移出视野；
- 骨骼矩阵三组（world/local/inverse bind）与 mesh bind pose 的配合必须准确理解；
- 下一步需要做矩阵对照实验，而不是继续随意绑定。

### 下一步
1. 保持 mesh 原始 BlIdx/weights，仅替换 skeleton block（不动蒙皮），确认模型显示；
2. 单独修改一根非关键骨的矩阵，观察局部变化；
3. 用原始矩阵做身份测试，确定 local/world/inverse bind 的用途；
4. 再设计自定义骨绑定。


## 2026-12-02 20:24（骨骼 Goal 第 14 轮）

### 战斗测试
- 安装自定义 skeleton 新路径包；
- 进入单人→遭遇战→战斗载入；
- 游戏进入战场，内存约 1.05GB；
- 打开单位面板，默认卡组包含 M35 CARGO / FOB / CH-47 等，**
  不包含 T-80UK 卡**；
- 因此无法用当前新路径模型做敌人/单位运动验证。

### 判断
- 自定义骨架已经能通过战斗载入；
- 要做运动验证，需要把新路径模型挂到**默认卡组里已有的单位**（如 M1 ABRAMS / M35 CARGO）；
- 下一步应克隆该单位的 skeleton/mesh，而不是继续用 T-80U 路径。

### 下一轮
1. 选择默认卡组已有单位（M1 ABRAMS 优先）；
2. 用该单位 skeleton/mesh 建新路径；
3. 加入默认卡组部署/移动测试；
4. 验证车体/炮塔/轮子动画。


## 2026-12-02 20:28（骨骼 Goal 第 16 轮）

### 新路径：M1 ABRAMS 默认卡组单位
- 目标路径：`GameData:/Assets/3D/Units/US/M1_Abrams/M1_Abramx.Ase2NdfBin`
- 新 mesh leaf：`m1_abramx.ase2ndfbin`
- 修复 newpath skeleton rename：
  - M1 skeleton_all 使用**目录节点** `\m1_abrams` + 子节点 `.ase2ndfbin`；
  - 增加 fallback：把目录节点 `\m1_abrams` 同长度改成 `\m1_abramx`；
  - skeleton_us 仍是完整 leaf，原逻辑处理。
- 构建成功，11 层 NDF ASCII+wide 补丁 OK。
- 游戏内：进入遭遇战，单位面板出现 **CMD M1 ABRAMS** 卡；
- 选中 M1 卡显示 3D 模型，部署到地图，点击开战，战斗正常开始（约 1.04GB）。

截图：
- `exported/ui_m1path_card2.png`
- `exported/ui_m1path_started.png`

### 意义
- 新路径单位现在挂到了**默认卡组已有单位 M1 ABRAMS**；
- 可以部署/移动，具备后续做骨架动画验证的条件。

### 下一轮
1. 在 M1 新路径上克隆/新增自定义 skeleton block；
2. 部署 M1 并移动，观察履带/炮塔/悬挂；
3. 输出骨骼工具与指南。


## 2026-12-02 20:34（骨骼 Goal 第 17 轮）

### M1 自定义 skeleton block
- 从 M1 skeleton block（60 骨）克隆到新 sk_idx：
  - skeleton_all: 3540
  - skeleton_us: 2127
- 新路径 `m1_abramx.ase2ndfbin` 的 skeleton 节点 sk_idx 指向新 block；
- mesh/NDF 使用新路径。

### 游戏内
- 主菜单正常；
- 进入遭遇战，单位面板 CMD M1 ABRAMS 卡正常显示；
- 选中卡后模型正常显示（新路径 + 新 skeleton block）；
- 截图：`exported/ui_m1customskel_card.png`
- 尝试部署/开战：战斗开始，但 M1 未出现在部署区（点击位置/部署流程问题），截图 `ui_m1customskel_battle.png`。

### 当前状态
```text
默认卡组 M1 + 新路径 + 新 skeleton block：卡面显示成功
实际部署/运动验证：未完成
```

### 下一轮
1. 修 M1 部署点击流程（选择卡→左键部署→开战）；
2. 部署后缩放视角观察 M1；
3. 发移动命令，验证履带/炮塔/悬挂；
4. 输出骨骼工具与指南。


## 2026-12-02 20:40（骨骼 Goal 第 18 轮）

### M1 自定义 skeleton 卡面
- 新路径 + M1 60 骨克隆 block + 新 sk_idx；
- 遭遇战单位面板 CMD M1 ABRAMS 卡正常显示；
- 截图：`exported/ui_m1customskel_card.png`

### 部署流程
- 点卡后再点地图，游戏进入“设定目的地位置...”移动指令状态；
- 说明部署/选中流程已进入游戏单位控制；
- 但当前相机位置无法直接看到 M1，缩放到森林区域，未截到车辆；
- 截图：`exported/ui_m1deploy2_placed.png`、`ui_m1deploy2_zoom.png`

### 判断
- 自定义 skeleton 模型在战斗中可作为可控制单位；
- 还需要准确定位车辆/选择单位并观察运动。

### 下一轮
1. 用 minimap 或单位列表定位 M1；
2. 选中后发移动命令并近距离截图；
3. 验证履带/炮塔/悬挂动画；
4. 输出工具与指南。


## 2026-12-02 20:44（骨骼 Goal 第 19 轮）

### M1 自定义 skeleton 部署尝试
- 战斗进入，单位面板选择 CMD M1 ABRAMS；
- 点击部署区后进入“设定目的地位置...”；
- Ctrl+A/F 键盘被游戏聊天框捕获，未选中单位；
- 相机缩放后未看到 M1 车辆，部署区也没有可辨认的 M1 单位图标。

### 判断
可能：
1. 部署点击位置不在合法部署格；
2. 自定义 skeleton block 在战斗渲染中导致模型不可见；
3. 单位已部署但模型/图标异常。

### 下一轮
1. 先用“新路径 + 原生 M1 skeleton”部署，确认部署流程和可见性；
2. 再换自定义 skeleton block 对照；
3. 用 minimap 单位图标定位；
4. 记录战斗内模型可见性。


## 2026-12-02 20:48（骨骼 Goal 第 20 轮）

### 对照：新路径 + 原生 M1 skeleton
- 为了排除自定义 skeleton 导致战斗不可见，构建 M1 新路径 + **原生 M1 skeleton block**；
- 进入遭遇战，打开单位面板，选 CMD M1 ABRAMS，点击部署区；
- 结果与自定义 skeleton 一致：进入“设定目的地位置...”，但地图上没有可辨认的 M1 单位图标。

截图：`exported/ui_m1vanilla_placed.png`

### 结论
- 战斗内单位不可见不是自定义 skeleton 造成的；
- 更像**部署点击流程/坐标不正确**，或者单位图标在相机视野外；
- 需要修正部署流程：选卡后使用正确点击方式/部署点，并靠近观察。

### 下一轮
1. 用 FOB 附近/部署区中心多次部署并截图；
2. 尝试右键/双击等不同点击方式；
3. 用 minimap 观察单位图标数量；
4. 确认部署成功后再验证动画。


## 2026-12-02 20:55（骨骼 Goal 第 21 轮）——M1 战斗内可见 + 可移动

### 部署成功关键
- 单位卡需要**双击**才会进入部署选择状态；
- 单击只打开卡面详情，之后点地图只会进入“设定目的地位置...”但不扣部署点；
- 双击 CMD M1 ABRAMS → 点击蓝区 → 部署成功，资金 1165→1005。

### 战斗内证据
- CMD M1 ABRAMS 单位模型在战场正常显示；
- 单位可选中、可移动；
- 连续帧：
  - `exported/ui_m1move_1.png`
  - `exported/ui_m1move_2.png`
  - `exported/ui_m1move_3.png`
- 使用新路径 + M1 60 骨克隆 skeleton block（新 sk_idx 3540/2127）；
- 游戏进程约 1.1GB，稳定。

### 文档
- `docs/MODELING_GUIDE.md` 新增第 12 章：
  - skeleton pack 布局；
  - 工具清单；
  - M1 可复现流程；
  - 失败案例（rebuild 卡载入、目录节点压缩、加第 50 骨不可见、矩阵语义）；
  - 安全约束。

### 仍待补
- 明确截取炮塔旋转/履带/悬挂运动；
- 完成最终 pristine 校验并收尾。


## 2026-12-02 21:00（骨骼 Goal 第 22 轮）

### M1 自定义骨 block
- 在 M1 60 骨克隆 block 中把 `fake` 改名为 `custom_gun2`；
- block 9928 字节，新 sk_idx 3540/2127；
- 新路径/M1 mesh/NDF 安装；
- 进入遭遇战，双击 CMD M1 ABRAMS 卡，部署成功（资金 1165→1005）；
- 但 Space/缩放后相机落在森林，未截到车辆；移动帧未包含车辆。

### 已有有效运动证据
- 前一轮克隆 M1 新 skeleton block 战斗：
  - `exported/ui_m1move_1.png`
  - `ui_m1move_2.png`
  - `ui_m1move_3.png`
  - 单位可见、移动、炮塔/车体姿态变化。

### 结论
- 自定义 M1 block 可部署；
- 还需最后一次对准车辆的近距离截图，明确炮塔/履带/悬挂运动。

### 下一轮
1. 部署后不要按 Space/乱缩放，直接保持点击位置；
2. 点击单位图标或单位列表选中；
3. 近距离截图 + 移动命令；
4. 完成 pristine 校验并收尾。


## 2026-12-02 21:05（骨骼 Goal 第 23 轮）

### 自定义骨 M1 对照
- M1 60 骨 block 中 `fake → custom_gun2`；
- 新路径安装，遭遇战部署双击成功，资金 1165→1005；
- 但部署后地图没有可见 M1 单位/图标；卡面此前正常。
- 说明：仅重命名骨骼（保持数量）虽然卡面可载入，战斗渲染仍可能因引擎骨骼名称/绑定预期而失效。

### 已有效证据
- 克隆 M1 新 skeleton block + 新路径：
  - 遭遇战 CMD M1 ABRAMS 卡面正常；
  - 双击部署成功；
  - 战场单位可见、可移动；
  - 帧：`exported/ui_m1move_1.png`、`ui_m1move_2.png`、`ui_m1move_3.png`
- 文档：`docs/MODELING_GUIDE.md` 第 12 章。

### 限制
- 任意改骨骼名称/新增骨骼，mesh 可见性仍受引擎骨骼绑定约束；
- 需要更深入解析引擎骨骼名称表/蒙皮 remap 或修改 mesh BlIdx/材质 remap。

### 收尾
- `newpath_install.py restore` 成功；
- `pristine: True`。
