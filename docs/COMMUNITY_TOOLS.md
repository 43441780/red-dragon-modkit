# 社区现有工具调研（2026-12-14）

> 来源：GitHub 仓库 API 元数据 + 各项目 README（作者自述，未经我方实测）。
> 贴吧的旧教程帖（moddingSuite、ArmoryTool、BGManager 等）能搜到，但 2026-08 的
> 具体帖子未能直接打开（百度对爬虫不友好）；下面的时间与能力以 GitHub 为准。
> 检索入口：GitHub 搜索 `wargame red dragon` / 各作者主页 / Tieba 搜索结果。

## 0. 先说结论

- **确实来晚了**：`rd_mod`（2026-12）已经做到"浏览器数据编辑器 + 武器/弹药库 + 构建发布包 +
  Mod 控制器注入 + 备份回滚"，而且有游戏内实测；`WGRD-Mod-Manager`（2026-08 创建）已经把
  Mod 分发/签名/加载器做成产品。通用 NDF 编辑器（moddingSuite 及其 C++ 重写）更是 2024 年
  就在更新。
- **但我们不是白做**：他们强在"改和装进游戏"，我们强在**把数据语法讲清楚**：
  1,996 个属性的中文参数表、特化/运输/牌组规则、场景脚本字节码反汇编、effect-map DSL、
  场景动作树、单位库 100% 模型/贴图覆盖、可回归的审计门禁。这一层社区没有系统整理过（至少
  没公开以中文文档形式）。
- **最大缺口仍是导出**：所有社区工具都能写回游戏，我们只能导出项目 JSON。

## 1. 工具清单

| 项目 | 作者 | 时间（created → pushed） | 语言/栈 | 许可 | 一句话能力 |
|---|---|---|---|---|---|
| [rd_mod](https://github.com/jy19-sherryok/rd_mod) | jy19-sherryok | 2026-12-06 → 2026-12-12 | Python 3.11 + 原生 JS | 未见声明 | 红龙 Mod 控制器 + 数据编辑器 + 运行时功能 + 模型工具（最完整的中文项目） |
| [WGRD-Mod-Manager](https://github.com/BlackTeaRemos/WGRD-Mod-Manager) | BlackTeaRemos | 2026-08-26 → 2026-12-13 | C++26 / CMake | GPL-3.0 | 签名 P2P 模组管理器（BitTorrent v2、增量下载、配置档、WRG-Patcher 代理 DLL） |
| [red-dragon-modkit](https://github.com/43441780/red-dragon-modkit) | 43441780 | 2026-11-26 → 2026-12-10 | Python + Blender | MIT | 模型工具链：Blender rig 导出/导入、新路径、TGV/PPK 贴图（DSH 主导制作） |
| [wgrd-modding-suite](https://github.com/ev1313/wgrd-modding-suite) | ev1313 | 2024-07-27 → 2025-07-24 | C++（cmake）+ Python 3.11 | — | moddingSuite 的 C++ 重写，配套 wgrd-tools / wgrd-cons-tools / wgrd-cons-parsers |
| [wgrd-cons-parsers](https://github.com/ev1313/wgrd-cons-parsers) | ev1313 | 2022-12-10 → 2025-07-23 | Python 3.11 + conshex | AGPL-3.0 | 红龙各文件格式的 Python 解析器（readthedocs） |
| [wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools) | ev1313 | 2023-09-16 → 2025-07-13 | Python | AGPL-3.0 | 基于解析器的命令行工具（PyPI 包） |
| [TK3600/moddingSuite](https://github.com/TK3600/moddingSuite) | TK3600 | 更新到 2025-08（0.9.5） | C# | MIT | 经典 moddingSuite 的维护分支：类/字符串大小写搜索、CopyToAllInstances 写 null、对象引用搜索防误改 |
| [moddingSuite](https://github.com/is-consulting/moddingSuite)（老） | enohka / is-consulting | 2013–2021 | C# WinForms | MIT | 通用 NDF/edat 编辑器：导出/替换 ndfbin，原始对象树 |
| [pvutov/armory](https://github.com/pvutov/armory)（ArmoryTool） | pvutov | 2021 | C# | — | 只读"解包器"：GUI 查看单位隐藏数据 |
| [archpc/wgrd-replay](https://github.com/archpc/wgrd-replay) / [qReplay](https://github.com/ascii78/qReplay) | — | 2025 更新 | — | — | 回放浏览器 |
| [wargameSimLite](https://github.com/fsblab/wargameSimLite) | fsblab | 2023→2026 | Godot/GDScript | MIT | 轻量战斗模拟（非改游戏） |
| Airland Dragon / BGManager | Nexus Mods | 旧 | — | — | 战斗群 GUI 编辑（Nexus 上的 Mod） |

## 2. 重点拆解

### 2.1 rd_mod —— 目前能力最全（且是中文）

README 自述：`0.22.3-loitering-dev`，**19 个组件**；基线 Steam Build `15652829` / NDF `131544`
（和我们一致）。

**数据编辑器（RDDataEditor，浏览器 UI，http://127.0.0.1:18710）**

- 2,227 个有军械库分类的原版单位（含部分隐藏条目）；
- 左侧按游戏分类 / 阵营 / 国家筛选，可按现用名、原版名、单位编号、国家名搜索；
- 资料卡风格界面：**双击编辑**名称、价格、年份、生命、装甲、速度、燃料、侦察、隐蔽、卡数、
  各熟练度数量；Enter 确认、Esc 取消；
- 卡片可横纵滚动，**列出全部挂载**（包括第 4 个 CIWS 这类额外挂载），AP/HE 分列；
- 「添加武器」：按武器名 / 原版装备单位 / 国家 / 编号搜索，**每个原版单位的具体挂载单独列出**；
- 移除挂载；草稿 / 撤销草稿；保存到 `editor_changes.json`；显示修改前后值；
- 「构建发布包」：NDF / 字典 / 资源重读 + 差分校验后发布到 `release/`（不直接注入）；
- 已检查全部 2,227 单位、4,986 个原版挂载；12 项回归测试。

**武器与弹药编辑（编辑器 0.2）**

- 每个武器栏：编辑弹药数据 / 重新设置弹药 / 保存为新武器 / 保存为新弹药；
- 双击编辑射程、命中率、威力、射击/齐射间隔、瞄准时间、齐射次数、循环射速；
- 弹药：初速、导弹最高速/加速度/掉头时间、阻力、物理/压制/Pinned 半径、散布、同时弹体数、补给消耗；
- **重新绑定弹药**（换弹会载入该弹药默认武器数据，覆盖值保留）；
- **另存为新武器/新弹药**：独立快照，进入搜索库，可复用（每次复用再生成独立副本）；
- 目标通道开关（地面/舰船/直升机/飞机）与射程约束；伤害类型 AP/HEAT/HE/重机枪编码切换；
- 名称写入 **12 种语言的 unites.dic**；新名字生成独立 token。

**上层原则（值得抄）**

- **隔离克隆**：修改模块/弹药/命中规则/导弹运动前先独立复制对象路径，避免联动其他单位；
- **二进制回读校验**：逐字段重新读 NDF 验证；
- 保存原子替换 + 修订哈希 + 旧配方备份（外部改动后旧页面不可覆盖）；
- 构建使用独立快照，发布失败回滚。

**Mod 控制器与发布**

- `RDModController.cmd`：恢复原版 / 启用 Mod，事务日志、SHA-256 校验、失败回滚、未知版本停止写入；
- 三份文件：`131544/NDF_Win.dat`（everything.ndfbin）、
  `130278/131544/ZZ_Win.dat`（12 份 unites.dic）、`116084/130278/ZZ_4.dat`（commoninterface.ppk 卡图）；
- 差分包：>32 MiB 用 `RDSPLT1`，其余 MSDelta；`manifest.xml` 记录完整哈希；
- 实绩：ZTZ-100（原 ZTZ-85-III）、DF-17（原 PHL-81）已游戏内验证（名称/价格/射速/射程/装甲/观瞄/机枪/卡图）；
- 运行时功能：主动烟雾、FPV 无人机、电子战、数据链、巡飞弹、装甲九槽、SAHOL 联盟、
  AIR/NAVAL/SPECIAL 各九架、SPECIAL 第十类等（走运行时/加载器，不是纯 NDF）。

**自述边界**

- 目标挂载位置只限目标单位**已有**的炮塔/固定挂载；**新增车体挂点、骨骼节点、炮塔、外观发射点**列为后续；
- 删除武器不会自动删射击动作，新增跨类型武器也不会补齐动作/动画/弹种要求；
- 新增弹药只用 29 个库存槽；任意栏位能否在战斗显示未验证；
- 原始字段/模块在"详细数据"里**只读**。

### 2.2 ev1313 工具链 —— 现代维护的通用编辑器

- `wgrd-modding-suite`：C++ 重写版 moddingSuite，2024-07 起、2025-07 最后 push；Linux/Windows（MSYS2）构建；
- `wgrd-cons-parsers`（Python 3.11，依赖 conshex/construct）：一套**开源解析器**，支持把游戏文件转 XML；
- `wgrd-cons-tools`：命令行工具（PyPI `wgrd-cons-tools` 0.2.x），based on 解析器；文档 readthedocs；
- 思路：**XML 管线**（导出 XML → 编辑 → 回写），与我们的 JSON 模块图可以互通；
- 授权 AGPL-3.0（用代码需注意传染性；只参考文档/格式没问题）。

### 2.3 WGRD-Mod-Manager —— Mod 生态/分发层

- 2026-08-26 建仓，当前分支 `current`，C++26，GPL-3.0；
- 签名发布：作者密钥签名；官方签名注册表仓库；Play 目录；
- **BitTorrent v2** 分发 + 只下载变化数据；
- 多 Mod 同时启用、加载顺序、配置档（profile）与卡组绑定；
- 自带 **WRG-Patcher**（代理 DLL，让游戏加载 Mod，不必替换原文件）；
- 自更新；写入 `Mods/.wgrdmm`；作者声明隐私（只连 GitHub/BT）。

### 2.4 red-dragon-modkit —— 模型线（与另一会话相关）

- README 自述 **由 DSH（DeepSeek Harness）主导制作**，MIT；
- Blender `.blend` → rig JSON（网格/UV/法线/骨骼层级/顶点组）→ 写回 SPK/dat；
- 新路径方案：mesh_all.spk 新节点 + skeleton leaf 改名 + 多层 NDF ASCII/UTF-16 + texobject 同步；
  T-80U → T-80X 让 T-80UK 卡面显示自制 T-34 低模；贴图 TGV↔DDS + textureproxy PPK 同步；
- 已知限制：T-34 原卡直接新路径崩溃、履带/负重轮静态显示、复杂 UV 材质待续；
- 模型交给另一个会话时可直接对照这条线。

## 3. 和我们工作区的对比

| 能力 | 我们 | rd_mod | ev1313/经典 moddingSuite | WGRD-Mod-Manager | red-dragon-modkit |
|---|---|---|---|---|---|
| NDF/dat 二进制解析 | ✅ 自研 | ✅ | ✅ | —（不解析） | ✅ |
| 写回 NDF / 打包发布 | ❌（只导出项目 JSON） | ✅ 构建+回读校验 | ✅ 导出/替换 ndfbin | —（用现成 Mod） | ✅ 模型包 |
| 注入游戏 / 备份回滚 | ⚠️ 有 `restore_orig.py`、game_probe 测试流程 | ✅ 控制器+回滚 | 手动替换 | ✅ 代理 DLL + 签名 | 手动 install/restore |
| 单位编辑器 UI | ✅ 网页（模块图编辑） | ✅ 资料卡编辑器 + 武器/弹药库 | 原始对象树（通用） | — | — |
| 新增模块/弹药/武器 | ✅ 从零建模块串引用 | ✅ 复制原型或另存 | 手动复制对象 | — | — |
| 新建炮塔/挂点/车体 | ⚠️ 数据层可建，未验证 | ❌ 自述后续 | 手动 | — | ⚠️ 模型层 |
| 属性字典/中文参数表 | ✅ **1,996/1,996**（581 人工 + 其余直译标注） | 字段注册表（部分） | 通用树（无中文） | — | — |
| 单位数据库 / 查询 | ✅ 2,204×35 列，模型/贴图 100% | 立绘 2,203 张 + 目录 | — | — | — |
| 语义审计（枚举/特化/运输/牌组） | ✅ 唯一 | — | — | — | — |
| 场景脚本/动作图 | ✅ XYZ 字节码、DSL 52 类、动作树 | 运行时功能（黑盒） | — | — | — |
| 贴图/模型修改 | ❌（另一会话） | ✅ 卡图 PPK | — | — | ✅ TGV/PPK/SPK |
| Mod 分发/生态 | ❌ | 本地控制器 | — | ✅ 签名 P2P | — |

## 4. 可以借什么（按优先级）

1. **学 rd_mod 的"发布包"路径**：不要重写 `.dat` 容器；只重写 `everything.ndfbin`
   （它本身就是完整 NDF 文件）并替换进 `131544\NDF_Win.dat`，配合原版哈希清单与回滚。
   我们已有 `edat_write.patch_inplace` 同尺寸替换；若要改尺寸需扩展 TOC——rd_mod 的做法
   正是绕开这一点（先构建发布包，控制器只替换整块资源）。
2. **隔离克隆 + 二进制回读校验 + 修订哈希 + 原子替换**：四件套直接进我们的导出器。
3. **编辑器交互**：资料卡布局、按分类/国家/名称搜索、双击编辑、草稿/撤销、修改前后值、详细数据只读视图
   （我们的网页三栏可以吸收这些）。
4. **数据互通**：rd_mod 的 `editor_changes.json` / `editor_changes.csv`、ev1313 的 XML，
   都可以作为我们项目的导出目标；我们的中文参数表和单位库也能反哺它们的"详细数据"。
5. **分发**：自建 Mod 管理器不现实；直接用 WGRD-Mod-Manager 的签名/分发，或至少兼容它的 mod.json/目录约定。
6. **模型线**：red-dragon-modkit 的 newpath/rig/TGV 方案交给模型会话对照。

## 5. 我们的差异化在哪

- 社区工具能"改"，但**为什么是这个字段、值代表什么**要靠 moddingSuite 原始树和零散教程；
- 我们有：375 类 / 1,996 属性全中文说明（人工 581 + 直译 1,415 带标注）、
  `Factory`/`UnitTypeTokens`（7 种特化与加成）/`Category`（确认遗留）/
  `TypeUnitValue`/`AcknowUnitType`/`TDeckRulesModifier`/`ValidCombinations` 全解、
  运输 `barge/infanterie`、`TTransportable/Transporter`、影响 2,204 单位库（模型/贴图 100%）、
  `.xyz` 自定义 VM 反汇编、effect-map DSL 52 类、ndfscripting 动作树（271 文件）、
  可回归 `--check` 门禁；
- 模块图**从零建**（弹药→武器→炮塔→管理器→单位）与"新模块语义"是 rd_mod 自述的空白区，
  可以成为我们的切入点。

## 6. 建议的下一步（任选）

- **A（最快落地）**：写"导出回 NDF"：项目 → `everything.ndfbin` 对象图（新建对象/引用），
  用 rd_mod 同款方式打包 + 回读校验；先做"改一个现有单位数值"跑通，再做"克隆新建单位"。
- **B（差异化）**：把"从零建模块图 + 新建炮塔/挂点"做深，补 rd_mod 的空白。
- **C（低风险贡献）**：把我们的中文参数表/单位库做成可直接查询的静态站或 JSON 贡献给社区。
- **D（生态）**：兼容 WGRD-Mod-Manager 的 mod.json 目录约定，或导出 rd_mod 的 `editor_changes.json`。

## 7. 补充核实：BlackTeaRemos 三件套（2026-12-14 晚）

看了 WGRD-Mod-Manager 后，从它的 README 追到 **WRG-Patcher**，再从 Patcher 的 README 追到
**WGRD-Mod-Toolkit** —— 这才是"作者工具链"的全貌，三个仓库都克隆到了
`archive/research/` 本地：

| 本地目录 | 仓库 | 提交 | 许可 | 角色 |
|---|---|---|---|---|
| `WGRD-Mod-Toolkit-src` | [WGRD-Mod-Toolkit](https://github.com/BlackTeaRemos/WGRD-Mod-Toolkit) | `2d94aa7`（2026-11-07；最新 release v0.14.2 今天 12-14 发布） | 专有（仅许用官方二进制，禁止反编译） | **制作**：GUI 工作台（Showroom/Arsenal/Deck designer/模型） |
| `WRG-Patcher-src` | [WRG-Patcher](https://github.com/BlackTeaRemos/WRG-Patcher) | `98189e5`（2026-12-10） | Apache-2.0 | **运行时**：代理 `version.dll`，NDF 分层合入、虚拟 EDAT、原生 hook |
| `WGRD-Mod-Manager-src` | [WGRD-Mod-Manager](https://github.com/BlackTeaRemos/WGRD-Mod-Manager) | `db2c45a`（2026-12-13） | GPL-3.0 | **分发**：签名 P2P、增量下载、配置档、装/更新 Patcher |

时间线：Patcher 与 Toolkit 都是 **2026-07-11 建仓**（比我们早），Manager 2026-08-26。
Manager 自述"只做管理者"——它的源码里 **没有 NDF 解析器**（搜 `ndfbin`/`TUnite`/`skeleton`/`.spk`
0 命中；`NDF_Win` 只出现在 `BaselinePackLayout` 里判断最新版目录）。真正解析/合入 NDF 的是
**WRG-Patcher**，做编辑界面与模型的是 **WGRD-Mod-Toolkit**。

### 7.1 WGRD-Mod-Toolkit（制作端，文档在 `Mod-SDK-Public`，61 页 Astro/Starlight 站）

公开仓库只有文档站（91 个文件，含截图），**应用本身闭源**；文档地址
https://blacktearemos.github.io/WGRD-Mod-Toolkit/ 。文档结构：

- **Workspace**：`Unpack`（从已装 pack 生成可编辑源）/ `Repack`（构建并安装）/ `Refresh` / `Git`；
  状态列 Source/Build/On。
- **Showroom**：每个单位 6 个页签 —— **Stats / Mounts / Material / Translations / Objects / NDF**
  （最后两个是"更深层诊断"的原始对象/NDF 视图，只读层面）。
- **参数文档**（`parameters/*.md`，约 231 个反引号字段名，带游戏内公式）：
  `units.md`（生命/护甲/伤害档位/经验/压制/眩晕/士气公式）、
  `weapons.md`（命中率、最小命中/暴击、瞄准、射程 5 类目标、散布、齐射射速公式、补给）、
  `missiles.md`、`mounts-loadouts.md`、`movement-sensors.md`（速度/加速/半转/燃油/扫描/识别）、
  `effects.md`（粒子 + 武器开火覆盖参数 parPower/parShotCount/…）、`visuals.md`（材质/贴图 alpha/LOD/动画/蒙皮权重）、
  `decks.md`（特化/年代/联盟/可用性/美术/emoji）、`interface.md`、`text-settings.md`、`values-and-ownership.md`
  （原始值↔显示值换算：距离 /74.2857、速度 /52、度=弧度×180/π、Unset≠0）。
- **教程**（`tutorials/`）：克隆单位、改数值、改名、改国籍/特化/年代归属、修坏定义；
  武器编辑器（武器/弹药/开火声音/效果面板）、替换挂载、编辑载具载荷、**挂点/pylon connector 导入与放置**；
  牌组设计（新建特化并设加成、年代、联盟、组合/可用性、美术、emoji）；
  **视觉**：`export-model.md`（导出 **FBX**：mesh / rigged / scene 三种；导入回 LOD 行）、
  `replace-texture.md`（按材质槽导出/导入贴图）、`unit-icon.md`（导入目录卡图）；
  Git 集成、搬运工程、发布。
- 文档里**没有**：`.xyz` 场景脚本、effect-map DSL、`ndfscripting` 动作图、战役脚本、字节码/VM。
  README 提到 "Arsenal and campaign workflows, WSD and public file references"，但公开克隆里
  没有 campaign/WSD 页面（可能未公开或已移出）。

### 7.2 WRG-Patcher（运行时，C++ x86，164 个源文件，Apache-2.0）

README 要点：

- Windows x86 代理 **`version.dll`**（放在 WarGame3.exe 旁），转发版本查询到系统库；
  从游戏 `mods/` 目录按 `load_order.txt` 加载已启用 Mod；
- **分层 Mod**：`delivery: layered`，`tier` 目录 + `ndf` 对象（format 1/2）：
  `mod_id`、`baseline_pack`（原版完整 NDF_Win.dat）、`documents`（pack/path/baseline_pack/delta path）；
  后加载层优先级更高，在**未压缩的原生 NDF 字节层面**做差分合并（`WrgNdfResolveDocumentV1` /
  `WrgNdfReadDocumentV1`）；保留未改动对象、按描述符 ID 对账身份；
- **虚拟 EDAT**：虚拟目录 + 字节区间布局，不改写原 `.dat`、不生成临时 DAT；成员校验 + 512 MiB 预算；
  原生文件 hook（CreateFile/Read/Seek/FindFirst…、重叠 I/O、完成端口）；
- 另有 `append` / `replace` 两种交付方式（整个 NDF_Win.dat 级别的基线替换/追加），Mod 可带
  **nations**（新增国家，`WrgNationFeatureV2`）与**经批准的 native extensions**（签名/白名单 DLL 入口）；
- 安装/诊断日志：`mods/patcher.log`（LOADED/REDIRECT/NDF-RUNTIME-PREPARE/STARTUP-REFUSED…）。
- 结论：它实现了"**把 Mod 以分层方式注入游戏**"，包括 NDF 文档合并，但**不编辑内容**；也不是
  模型导入工具，更不是脚本/语句分析工具。

### 7.3 WGRD-Mod-Manager 源码事实（补前面）

- 631 个 C++/H 源文件，模块：`manager/{baseline,scan,publish,trust,install,patcher,payload,manifest,…}`、
  `downloader`（libtorrent）、`gui`（Dear ImGui）、`domain`；
- `ModMetadataReader` 认 `ndf` 对象（format 1/2、documents、baseline_pack、baseline.gameRevision…）与
  `packs` 列表 → 说明它管理的是 Toolkit/Patcher 这套层式 Mod 清单；`payload` 扩展名是 `.dat`；
- `BaselinePackLayout`：在 `<game>/Data/WarGame/PC/<revision>/NDF_Win.dat` 找最高 revision → 基线；
- 自己不含模型/NDF 解析逻辑（关键词 0 命中），只做分发/验证/安装/更新。

### 7.4 对"本机两个项目"的判断

1. **3D 模型导入导出**（`D:\DeepSeek Harnees\3D` 目前为空；相关的是本工作区 `model/` 冻结脚本和
   社区 [red-dragon-modkit](https://github.com/43441780/red-dragon-modkit)）：
   **Toolkit 已覆盖用户层需求**——FBX（mesh/rigged/scene）导出、按 LOD 行导入模型、贴图按材质槽导出/导入、
   单位图标导入、动画预览/蒙皮权重、材质与透明度；且直接接在 Showroom→Repack→Patcher→Manager 流程里。
   我们的模型线（red-dragon-modkit 的 newpath/TGV/PPK）在"格式档案与实验验证"上仍更细，但工具层已被超越。
2. **详细语法/语句分析**：
   - 若指"单位/模块参数语义"：**Toolkit 文档已做**——约 231 个关键字段 + 游戏内公式（伤害/经验/压制/
     士气/射速/燃油/探测…），并有 Objects/NDF 原始对象页签做诊断；比我们**更深入公式**，但**只覆盖关键字段**、
     英文、不含我们 1,996 字段全表与中文。
   - 若指 **`.xyz` 场景脚本、effect-map DSL、`ndfscripting` 动作树、战役脚本**：**Toolkit 公开文档里没有**，
     未见任何三方项目覆盖。这一层目前仍是我们的独有材料（但受众很窄）。
3. **我们的单位编辑器/网页端**：与 Toolkit Showroom/Arsenal 完全撞车，且功能、生态远不如它 → **建议停掉**，
   不要继续投入导出/注入/模型导入。

### 7.5 我们的现实定位

- 可保留并可能有价值的：全量 **1,996 字段中文参数表**（比 Toolkit 231 更全，含 1,415 条直译标注）、
  单位库 CSV/查询、**场景脚本层**（XYZ0/自定义 VM 反汇编、effect-map DSL 52 类、动作树 271 文件）、
  `--check` 审计门禁。
- 工具层不要重复造：直接使用 WGRD-Mod-Toolkit（制作）+ WRG-Patcher（运行时）+ Mod Manager（分发）。
- 若还想要一个差异化产出：把我们的全量字段表/中文文档整理成可查询站，或交给社区补 Toolkit 文档没有的
  长尾字段/脚本层资料（先确认对方意愿与许可）。

## 8. rd_mod 的自家工具链与三方对比（2026-12-14 深夜补充）

本地克隆：`archive/research/rd_mod-src`，commit `b361e37`（2026-12-11 19:43 -0600），
VERSION `1.1.0-dev.1`；GitHub 仓库 2026-12-06 创建、**12-12 01:43 UTC 最后 push**，
0 star / 0 fork、**未声明 license**、作者账号 xnovo / jy19-sherryok，个人 mod（中国现代单位 +
FPV/电子战等运行时机制）的开发仓库。**它已经是一整套自研工具链**，不是只有 README。

### 8.1 rd_mod 自己的开发工具（`development/tools/`）

| 目录 | 文件数 | 内容 |
|---|---:|---|
| `editor/` | 15 | **RDDataEditor 0.2**：浏览器 UI（127.0.0.1:18710）、资料卡双击改基础属性、武器/弹药编辑（另存新武器/新弹药、重新绑定、目标通道、AP/HEAT/HE）、12 语言字典写入、构建发布包 |
| `controller/` | 15 | **RDController**：原版备份 → 注入 → 恢复，事务日志、SHA-256、失败回滚、RDSPLT1/MSDelta 差分、manifest |
| `runtime/` | 179 | **自建加载器插件（路线 D）**：C++ DLL 运行时扩展（主动烟雾、FPV、数据链、电子战、APS、照明弹…），`weapon_targets/build.cmd` 离线构建、`deploy.py` install/restore |
| `model_probe/` | 103 | 模型制作/检查/渲染、**Toolkit 桥接**（`toolkit_client.py`、`import_model.py`、`refine_import.py`）、`strip_pilots.py`、J-20/ZTZ-99A 等专用脚本 |
| `modeling/` | 4 | 本地建模环境：Blender 4.5.17 LTS、WARNO Importer 1.7.0、**WGRD Mod Toolkit 0.13.6**（离线试验）、**WRG-Patcher 3.0.0**（只准备未部署） |
| `maps/` | 17 | 地图工具（战术地图研究；自建地图已撤下，流程保留） |
| `audit/` | 8 | 原版数据提取、SQLite/CSV 基线、引用查询、武器兼容性审计 |
| `versioning/` | 1 | 版本清单与校验 |

依赖关系（从源码读出）：rd_mod **已经在用 WGRD Mod Toolkit 的 `.unit.wsd` 工作区产物**
（AGENTS.md 要求改完模型跑 `strip_pilots.py <单位.unit.wsd>`，再在 Toolkit Repack），
并在 README 的发行说明里明确使用 **WRG-Patcher**（version.dll，3.0.0）做加载。也就是说：
**Toolkit 是上游制作工具，rd_mod 是深度使用者 + 自研编辑器/控制器/运行时**；两家的
`development/baseline`、SQLite、模型中间件都不提交仓库。

### 8.2 更新记录（防做白工的关键）

- **路线图 `roadmap.md`（核对 2026-12-10）20 项**全是运行时/玩法机制：飞机指挥容量、各类别组卡槽位、
  新增联盟与国家、新装备类别、弹药逻辑与攻顶、新弹药类别/自杀无人机、自放烟幕、预警机光环、消防水弹、
  工兵自动清障、舰载直升机着陆补给、两栖步兵、飞行弹药数据链、分类拦截、战役战略地图创作、
  普通地图占领区/出生点、完整地图创作与桥、SX250 电磁压制、空中电子战、迫击炮照明弹。
  **没有**"字段词典/文档站/通用编辑器功能"这一类的条目。
- **近期提交（GitHub API，12-11～12-12）**：直升机/巡飞弹传感器 1 秒开眼与上升段索敌、HJ-8 对
  ZTZ-99A、FPV HUD、APS/拦截、朝鲜巡飞弹、分布包清理与"注入前彻底清理"等 —— 焦点是
  **运行时武器机制与发布安全**，不是数据文档/工具 UI。
- 版本记录：`v1.1.0-dev.1`（12-09 检查点）、`v1.0.0`（12-09 稳定归档）；`development/logs/`
  13 篇 12-05～12-10 的实测日志。
- 其文档自述仍缺：新增车体挂点/骨骼节点/炮塔/外观发射点；删除武器不自动删射击动作、新增跨类型武器
  不自动补动作/动画/弹种要求；`详细数据` 只读；编辑器属开发部分、未打进玩家 release。

### 8.3 三方对比

| 维度 | BlackTeaRemos 三件套 | rd_mod | 我们 |
|---|---|---|---|
| 定位 | 通用制作工具 + 运行时 + 分发平台 | 个人 mod 的开发流水线（中文） | 逆向/语法文档 + 数据层 |
| 数据编辑 | Toolkit Showroom/Arsenal（闭源 GUI） | 自研浏览器编辑器 + 武器/弹药库 | 网页三栏（模块图） |
| NDF 写回/构建 | Toolkit Repack → ndfbin/dat | RDController 差分打包 | ❌ |
| 注入/回滚/分发 | Patcher（分层 NDF、虚拟 EDAT）+ Manager（P2P、签名） | RDController（备份/回滚/差分）+ 自研 DLL 运行时 | ❌（有恢复/测试脚本） |
| 模型 | FBX 双向、LOD、贴图、图标、动画 | Blender + Toolkit 桥接 + 探针脚本 | 格式档案（另一会话） |
| 运行时玩法机制 | 扩展白名单 | **最强**：19 组件，FPV/EW/数据链/烟雾/照明弹… | 无 |
| 字段语义 | ✅ 231 字段 + 公式（英文） | 自用 `DATA_MODEL.md`（17 KB）+ 字段注册表 | ✅ **1,996/1,996 中文含义**（581 人工 + 直译标注） |
| 场景脚本/语句层 | 公开文档无 | 仅零星 `Happening` 出现于模型脚本；无系统资料 | ✅ XYZ0 自定义 VM、effect-map DSL 52 类、动作树 |
| 更新节奏 | Toolkit 今天还在发 v0.14.2 | 每天多次提交 | 慢 |
| 许可 | Toolkit 闭源禁逆向；Patcher Apache-2.0；Manager GPL-3.0 | 无 license | 工作区内部 |

### 8.4 我们的优势项与"配套"选择

**能补的（未被两家覆盖、也不在他们路线图上）**：

1. **全量 NDF 字段词典（中文）**——最难被替代：375 类 / 1,996 属性的类型、使用率、样例、中文含义；
   Toolkit 文档只覆盖 231 个关键字段且英文，rd_mod 的 `详细数据` 只读、自用数据模型 17 KB 不是词典。
   可以做成静态可搜索网页 + JSON，供任何人/工具挂 tooltip；不碰他们的编辑器代码，无冲突。
2. **场景脚本 / 语句层文档**（`.xyz` VM、effect-map DSL、动作树）——独一份，但受众窄、与当前
   roadmap（地图美术/运行时机制）只有间接关系。
3. **审计门禁/单位数据库**——数据完整，但 rd_mod 自己已有 baseline/audit 工具，需求一般。

**不要做的（已被覆盖或正在活跃更新）**：
- 通用单位/武器编辑器 UI、重新绑定、另存武器弹药、12 语言字典、立绘、差分包/回滚/控制器
  （rd_mod 每天在改）；模型导入/导出、贴图、图标（Toolkit，rd_mod 已接桥）；
  运行时玩法机制、FPV/EW、地图创作（rd_mod 路线图 1-20）；Mod 分发（Manager）。

**已开始的配套成品**：`core/dict_site.py` → `docs/ndf_dict.html`（单文件离线字段词典，
可直接给 Mod 作者当"这个字段是什么"的速查；数据来自 `data/reports/schema_reference.json`）。
后续若要与 rd_mod 对接：把它作为独立参考资料发布/提 issue，而不是改动他们的代码。
