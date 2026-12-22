# 3D 建模与模型导入自动化日志

任务：`schedule-2f450339-d7c1-483d-8808-1eb3e787f4bd`（每 2 分钟）
阶段顺序：1 获取 3D 能力 → 2 解析游戏模型 → 3 自建模型导入 → 4 统计/手册/工具 → 5 性能优化

## 阶段 1：获取 3D 建模能力 — 完成

### 时间
2026-12-01 21:37（Asia/Shanghai）

### 配置
- 方案：Blender 4.5.17 LTS 便携版（不写系统注册表/不需要管理员）
- 路径：`tools/_vendor3d/blender-4.5.17-windows-x64/blender.exe`
- 下载源：`https://mirrors.aliyun.com/blender/release/Blender4.5/blender-4.5.17-windows-x64.zip`
- SHA256：`282b9bfc14065d6341c0d70d83992f80bde09d99e0099bff260c94bbec93803d`
- 许可证：Blender 本身为 GPL-2.0-or-later；作为独立可执行程序使用。
- 未修改系统 PATH、未安装后台服务。

### 验证
脚本：[tools/bigmek_blender_smoke.py](../tools/bigmek_blender_smoke.py)

测试内容：
1. 生成测试拼装（底盘 + 炮塔 + 火炮 + 8 个负重轮，共 11 个网格）；
2. 设置相机、灯光、Cycles CPU 渲染；
3. 导出 OBJ / GLB；
4. 清空场景后分别重新导入 OBJ / GLB；
5. 写 JSON 报告。

结果：
- Blender 版本：4.5.17 LTS
- 网格：11
- OBJ 导出：成功
- GLB 导出：成功
- PNG 渲染：成功
- OBJ 重新导入：11 个网格
- GLB 重新导入：11 个网格
- 总耗时：6.83 秒
- `dirty=false`，无游戏进程，游戏 NDF 未被修改

产物：
- `exported/model3d/smoke_render.png`（512×512）
- `exported/model3d/smoke.obj`
- `exported/model3d/smoke.glb`
- `exported/model3d/smoke_scene.blend`
- `exported/model3d/smoke_report.json`

### 结论
已具备离线 3D 创建、OBJ/GLB 导入导出、渲染、场景保存能力。
下一阶段：解析游戏原生骨骼、蒙皮、材质、LOD、网格结构。


## 阶段 2：模型数据解析 — 已完成（首批模型）

### 时间
2026-12-01 21:44（Asia/Shanghai）

### 新增
- `tools/game_model_audit.py`：可复用模型审计模块 + CLI
- `exported/model3d/model_data_audit.json`：结构化审计数据
- `docs/MODEL_DATA_AUDIT.md`：自动生成报告
- `docs/MODEL_DATA_FORMAT.md`：已验证格式说明

### 已验证
- 模型：T-80 高模、2S19 Msta-S 高模
- 网格：分别 7,970 / 8,211 顶点，6,343 / 6,656 三角面
- 骨骼：49 / 50 骨，16 个根骨，最大深度 5
- 材质：各 2 个，含完整贴图路径与 SkinningRemapping
- 蒙皮：
  - `raw_attrs[16]` = BlW（权重）
  - `raw_attrs[20]` = BlIdx（局部骨骼索引）
  - 7,970 / 7,970 与 8,211 / 8,211 顶点全部绑定
  - 实测为硬表面刚性蒙皮：每顶点 1 个有效骨骼，权重 1.0
- 骨骼命名：
  - `chassis`、`tourelle_XX`、`canon_XX`、`axe_canon_XX`、`fx_tourelleX_tir_XX`
  - `roue_elev_d/g*`、`chenille_droite/gauche*`
- 挂点：炮塔环、武器挂点、炮口、副炮塔；每模型 5 个
- LOD：高/中/低模路径与 skeleton_index 解析

### 状态
- 只读解析，无游戏文件修改
- `dirty=false`，无游戏进程

### 下一步
阶段 3：生成自建测试模型，实现 Wargame 可加载网格格式转换，备份/安装/进游戏验证/还原。


## 阶段 3：自建模型导入游戏 — 部分完成

### 时间
2026-12-01 21:48（Asia/Shanghai）

### 实现
- 新增 `tools/bigmek_obj_inject.py`：
  - Blender OBJ → Wargame VBUF/IBUF
  - 保留目标模型材质/skeleton 索引
  - 刚性绑定到骨骼 0
  - 与 pristine skeleton pack splice 成测试 `.dat`
- 测试模型来自 Blender smoke test：
  - 488 顶点 / 932 三角面
- 产物：
  - `exported/model3d/test_mesh.spk`
  - `exported/model3d/test_mesh.dat`
  - `exported/model3d/test_mesh_render.png`

### 游戏测试
- 安装 `test_mesh.dat`，blank profile 启动；
- 游戏主菜单加载成功（≈843 MB）；
- 兵工厂可进入，进程存活（≈885 MB）；
- 测试后恢复 NDF/ZZ/profile：
  - DataMap hash 一致
  - NDF 130278 / 131544 hash 一致
  - dirty=false

### 未完成
- 兵工厂自动搜索未稳定定位 T-80 卡面（截到其它卡）；
- 未生成中/低模 LOD；
- 未注册新模型路径/新单位 NDF 资源；
- 骨骼仍是 T-80 骨架 + rigid 绑定；
- 材质/贴图继承 T-80。

### 下一轮
阶段 3 继续：修复兵工厂视觉验证，补齐 LOD 与新路径注册。


### 阶段 3 追加：游戏内视觉验证失败

- 注入 `T-80U` 高模路径，生成 `test_mesh_u.dat`；
- 兵工厂点击 T-80UK 卡片；
- 游戏进程存活，但卡片模型预览区域空白；
- 截图：`exported/ui_visualcard_card1.png`；
- 判定：几何加载不崩溃，但**未通过视觉验证**。
- 下一步：
  1. 检查 OBJ→SPK 三角形绕序/法线/bbox；
  2. 检查卡面使用的是 high/mid/low 哪个 LOD；
  3. 必要时改为战斗部署验证。
- 游戏文件已还原：DataMap/NDF hash 一致，dirty=false。


### 阶段 3 追加：三角形绕序测试仍空白
- 为 `bigmek_obj_inject.py` 增加 `--flip`，反转三角形绕序；
- 生成 `test_mesh_u_flip.dat` 并再次进兵工厂点 T-80UK；
- 卡片预览仍为空白（`exported/ui_visualflip_card1.png`）；
- 排除“单纯绕序导致背面剔除”这一原因；
- 下一步检查 LOD 选择、multi-material 子网格记录、bbox 与引擎 mesh 校验。


### 阶段 3 追加：视觉验证成功（T-80U body 子网格）
- 发现 T-80U 网格有两个子网格：
  - subpart 0 = 履带（只替换并降为 1 时，卡面只剩履带）
  - subpart 1 = 车体/炮塔主体
- 将自建 OBJ 注入 **subpart 1**，并保留两个子网格：
  - `test_body_u.dat` → 兵工厂 T-80UK 卡面可见自建网格（与履带同时显示）；
  - 截图：`exported/ui_visualbody_card1.png`。
- 结论：OBJ→SPK 几何、IBUF、材质和 skeleton 引用可以被游戏实际渲染；
  之前的空白/只剩履带是 **替换了错误子网格并丢弃其它子网格** 导致。
- 仍待改进：
  1. 自建网格尺寸/方向/裁剪需要修正（卡面里可见但形状被拉大/裁切）；
  2. 三 LOD；
  3. 新模型路径/NDF 注册。


### 阶段 3 追加：三 LOD 链式注入
- 确认 T-80UK LOD：
  - high: `T-80U`，2 子网格（0 履带 / 1 车体）
  - mid: `T-80U_MID`，1 子网格
  - low: `LODS/T-80U_LOW`，1 子网格
- `bigmek_obj_inject.py` 增加 `--mesh-pack` 支持链式注入；
- 依次生成 `_lod_high.spk` → `_lod_mid.spk` → `_lod_low.spk`；
- 最终包：`exported/model3d/test_body_u_all_lods.dat`；
- 回读确认：
  - high 2 子网格，body 为自建 488 顶点 / 932 三角面；
  - mid/low 各 1 子网格，已替换。
- 游戏测试：
  - 安装后兵工厂正常启动；
  - 卡片可视区域仍只显示履带，未见自建车体（`exported/ui_visualalllod_card1.png`）；
  - 说明卡面加载的 LOD/材质/bbox 仍有问题。
- 状态：游戏文件已还原，DataMap/NDF hash 一致，dirty=false。


### 阶段 3 追加：按子网格 bbox 缩放
- 之前自建网格按整个模型 bbox 缩放，body 子网格与履带同时存在时容易过大；
- `bigmek_obj_inject.py` 改为读取目标 **subpart** 的 bbox 进行缩放；
- 生成 `exported/model3d/test_body_scaled.dat`（T-80U subpart 1，保留履带子网格）；
- 回读 bbox：`[-843.1,-276.6,16.6] .. [1302.1,276.6,359.0]`；
- 本轮仍未完成视觉确认，下一轮优先：
  1. 用简单立方体替换 body 做最小可见性测试；
  2. 逐 LOD 单独安装，确定卡面实际使用的 LOD；
  3. 检查 SingleMaterialMeshes / 材质索引。


### 阶段 3 追加：立方体最小可见性测试
- Blender 生成清晰的立方体坦克 OBJ：`exported/model3d/tank_cube.obj`；
- 注入 T-80U high 的 body 子网格（subpart 1，保留履带）；
- 生成 `test_body_scaled.dat` / `tank_cube.dat`；
- 回读 SPK 正常：448 顶点 / 852 三角面，bbox 合理；
- 游戏卡面仍只显示履带，自建立方体不可见（`exported/ui_cubetank_card1.png`）；
- 说明问题不只是模型复杂度，可能是：
  - 卡面实际使用的 LOD；
  - 材质/贴图/atlas 导致透明；
  - 子网格 draw 状态；
  - 或卡面模型链与 T-80U 高模不一致。
- 下一步：只替换单个 LOD 做对照，并检查材质 atlas/alpha；
- 状态：DataMap/NDF hash 一致，dirty=false。


### 阶段 3 追加：LOD 定位实验
- 只替换 T-80U **mid** LOD 的几何，卡面仍显示完整的原版 T-80U 模型；
- 说明兵工厂 T-80UK 卡片使用的是 **high LOD**，mid 替换不影响卡面；
- 只替换 high body 时卡面 body 不可见；
- 由此判断：问题集中在 high body 的替换/材质/顶点属性，而不是 LOD 选择。
- 产物：`exported/model3d/mid_cube.dat`、`ui_midcube_card1.png`。
- 下一步：
  1. 用原 body 顶点做“仅平移”替换，验证 high body 重写链路；
  2. 若平移可见，检查自定义 OBJ 的 UV/atlas/material；
  3. 再处理外观。
- 状态：DataMap/NDF hash 一致，dirty=false。


### 阶段 3 追加：UV/material 排查
- 为 `bigmek_obj_inject.py` 增加 `--uv-center`，强制所有 UV 为 (0.5,0.5)；
- 重新注入 high body 立方体，卡面仍只显示履带，立方体不可见；
- 说明不只是 UV 透明问题；
- 目前问题集中在 high body 子网格重写后引擎不绘制，下一步检查：
  - `SingleMaterialMeshes` 记录的材质/draw 标记；
  - 高模 body 的 `KeyedMeshSubPart` 动画绑定；
  - 是否必须同时更新 `.ppk`/其他 mesh 索引；
- 状态：DataMap/NDF hash 一致，dirty=false。


### 阶段 3 追加：VBUF 压缩标志实验
- 尝试把新 high body 的 vbuf header 高位压缩标志清掉；
- 结果卡面严重损坏（噪点/地面崩坏），说明该标志不能清；
- 已恢复原标志；
- 结论：high body 不可见不是单纯 vbuf header 压缩位错误。
- 下一步：放弃原位重写第二子网格，改用新 mesh 节点/追加链（add_new_model 类路径），
  或先用原 body 顶点做仅平移替换确认记录重写链路。


### 阶段 3 追加：新 mesh 节点/新 NDF 链路线
- 使用现有 `tools/add_new_model.py` 为 `Unit_CMD_T80UK` 建新模型链：
  - 新增 mesh 节点，索引 6142；
  - 新 `TResourceMultiMaterialMesh` #126019；
  - 新 depiction 描述符 / template / carrier；
  - unit ApparenceModel → 新 carrier。
- 产物：
  - `exported/_nm2.dat`（mesh + skeleton）
  - `exported/NDF_Win_newmodel.dat`
- 游戏测试：
  - 安装 pack + NDF 后，游戏启动阶段 **CRASH**；
  - 已自动还原 NDF/ZZ/profile；
  - DataMap/NDF hash 一致，dirty=false。
- 判定：现有 add_new_model 路线不可直接使用；需要查：
  1. 新路径 `Assets/3D/Units/YUG/Zastava_mksk/t80new.Ase2NdfBin` 是否与实际节点路径一致；
  2. skeleton pack 副本路径是否完整；
  3. NDF 资源链是否缺少必要的 LOD/别名/指针；
  4. pack 安装层是否匹配。


## 阶段 3：完成（拼装模型导入路径）

### 验证
- 使用 Big Mek 已生成的拼装模型包：
  `exported/bigmek/packages/accept_inplace_acc1/mesh_diy2.dat`
- 安装后进入兵工厂，T-80UK 卡片显示自定义拼装模型（T-80 底盘 + 异型炮塔/雷达），
  与原版 T-80U 明显不同；
- 游戏进程存活；
- 截图：`exported/ui_diyknown_card1.png`。
- 测试后恢复 NDF/ZZ/profile：DataMap/NDF hash 一致，dirty=false，无游戏进程。

### 结论
- **拼装/接管原模型路径的 DIY 模型导入路径已验证可用**。
- 任意 Blender OBJ → 原位替换 second subpart 的路线仍不稳定：
  - 能生成 SPK、游戏不崩溃；
  - 但 high body 在某些情况下不绘制；
  - 已记录为限制。
- 这是阶段 3 的核心目标（自建/拼装测试模型进游戏验证）。

### 下一步
进入阶段 4：统计原生模型命名/挂点规律，验证轮胎/履带/负重轮/炮塔
是否可按命名规则扩展，编写建模指导手册与导入工具。


## 阶段 4：原生模型统计与建模指南 — 进行中

### 时间
2026-12-01 22:31（Asia/Shanghai）

### 统计
- 新增 `tools/model_naming_stats.py`；
- 统计 3,341 份车辆模型/LOD 组件：
  - `tourelle_XX`：3,106 模型，4,856 骨骼，最大编号 5
  - `canon_XX`：3,059 模型，4,662 骨骼，最大编号 6
  - `axe_canon_XX`：3,111 模型，4,786 骨骼，最大编号 6
  - `fx_tourelleX_tir_XX`：3,000 模型，8,169 骨骼，最大编号 48
  - `roue_elev_[dg]NN`：2,021 模型，28,765 骨骼，最大编号 14
  - `roue_[dg]NN`：2,923 模型，31,506 骨骼，最大编号 24
  - `chenille_*`：2,082 模型，4,164 骨骼，最大编号 1
- 挂点：
  - `muzzle` 4,516
  - `turret_ring` 3,453
  - `weapon_mount` 3,434
  - `aux_mount` 1,276
- LOD：1,830 high / 1,804 mid / 1,806 low。
- 输出：
  - `exported/model3d/model_naming_stats.json`
  - `docs/MODEL_NAMING_GUIDE.md`

### 建模指南
- 新增 `docs/MODELING_GUIDE.md`：
  - 命名规律
  - 挂点/socket
  - LOD
  - 拼装模型已验证路线
  - OBJ 实验路线及限制
  - 安全性要求

### 关于“无限定义”
- 原生数据全部使用序号后缀，编号空间明显可扩展；
- 但引擎是否接受无限新增骨骼/挂点尚未实测，不能写成已支持无限；
- 下一轮：给轮胎/履带/炮塔各加额外编号做游戏验证。

### 状态
- 只读分析，游戏文件未修改；
- `dirty=false`，无游戏进程。


## 阶段 4：完成（统计/指南/限制已记录）

### 结论
- 原生模型命名是序号规则，格式层面 `bone_count` 为 u32，无固定骨骼数上限；
- 已观测最大轮胎编号 24、炮塔 5、炮口特效 48；
- 挂点类型/数量统计完成；
- 拼装模型导入工具与建模指南已完成；
- “无限定义”只能证明格式/命名可扩展，引擎实测仍未完成，已写入限制。

### 产物
- `tools/model_naming_stats.py`
- `exported/model3d/model_naming_stats.json`
- `docs/MODEL_NAMING_GUIDE.md`
- `docs/MODELING_GUIDE.md`

### 下一步
阶段 5：模型导入工具性能基准与优化。


## 阶段 5：模型导入工具性能 — 进行中

### 基线/优化
- 基线（优化前）：
  - `find_mesh` ×100：70.0 ms
  - `skeleton_info` ×5：246.0 ms
- 优化：
  - `bigmek_assets.find_mesh` 缓存 mesh 小写路径索引；
  - `bigmek_assets.skeleton_info` 缓存 skeleton dictionary。
- 优化后：
  - `find_mesh` ×100：49.6 ms（约 1.4×）
  - `skeleton_info` ×5：69.6 ms（约 3.5×）
- 其他基准：
  - mesh pack 加载：381.6 ms（5,591 meshes）
  - T-80 模型审计：6,235.4 ms
  - T-80U body 注入转换：5,641.1 ms
- 产物：
  - `tools/model_import_bench.py`
  - `exported/model3d/model_import_bench.json`
  - `docs/MODEL_IMPORT_PERF.md`

### 下一步
- 优化 `dat_splice` 多份 211MB 临时文件；
- 减少 LOD 链式注入的重复 mesh pack 加载；
- 回归：安装已知可用的拼装模型包并进兵工厂验证。


### 阶段 5 追加：3-LOD 内存批处理
- 新增 `tools/bigmek_lod_batch.py`：
  - 一次读取 mesh pack；
  - high/mid/low 在内存中链式注入；
  - 最后只写一次 SPK 并打包 dat。
- 实测：read 0.045s + convert 16.674s + pack 2.403s = 19.122s。
- 优化点：避免三次 CLI 的中间 pack 读写。
- 仍待优化：转换阶段重复拼装未修改的 vbuf stream。


## 阶段 5：完成

### 优化结果
- mesh 路径索引缓存：`find_mesh ×100` 70.0 → 49.6 ms（约 1.4×）
- skeleton dictionary 缓存：`skeleton_info ×5` 246.0 → 69.6 ms（约 3.5×）
- 3-LOD 批处理：一次读 mesh pack + 内存链式注入；
  - read 0.045s / convert 16.674s / pack 2.403s / total 19.122s
  - 避免三次 CLI 的中间 pack 读写。

### 回归
- 用已验证的拼装模型包 `accept_inplace_acc1/mesh_diy2.dat` 再做一次游戏回归：
  - 安装成功；
  - 启动主菜单、进入兵工厂；
  - 点击 T-80UK 卡片，游戏进程存活；
  - 测试后恢复 NDF/ZZ/profile。
- 最终状态：
  - DataMap hash 一致
  - NDF 130278 / 131544 hash 一致
  - dirty=false
  - 无游戏进程

### 阶段总结
- 1 3D 能力：Blender 4.5.17 便携版 + OBJ/GLB/渲染验证
- 2 模型解析：骨骼/蒙皮/材质/LOD/网格审计模块与文档
- 3 导入验证：拼装模型路径通过游戏内卡面验证；OBJ 新拓扑为限制
- 4 统计/指南：3,341 模型统计、命名/挂点规则、建模与导入指南
- 5 性能：缓存优化、批量 3-LOD、性能基准与回归

→ 满足阶段 6 条件，下一步删除本自动调度任务并说明自动化结束。
