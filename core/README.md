# core/ — 游戏文件读取/载入核心

这是本工作区**唯一活跃**的代码区。全部模块都可以独立运行，也可以互相 import。
设计原则：纯 Python + numpy / Pillow / pefile / unicorn，不依赖游戏运行，不写游戏目录。

## 模块表

### 容器与 I/O

| 模块 | 作用 | 常用入口 |
|---|---|---|
| `edat.py` | `.dat`（edat v1/v2）只读容器：前缀树字典、list/tree/extract | `python core\edat.py <dat> list [--filter ndfbin]` |
| `edat_write.py` | `.dat` 写回：整包 roundtrip、单条目 replace、**同长度原地替换**（改数据 + 条目 md5 + 头校验） | `python core\edat_write.py roundtrip in.dat out.dat` |
| `game_data.py` | 游戏安装的**分层叠加视图**：depot 链、路径→层的索引、按需读取 | `python core\game_data.py` |
| `survey.py` | 安装结构调查：物理层表、叠加后类型统计、关键文件来源 | `python core\survey.py --json data\reports\game_layers.json` |
| `packtree.py` | 包内目录树：`.dat` 前缀树 / `.spk` 资产路径 / 全安装逐包 | `python core\packtree.py spk <spk> --depth 4` |
| `restore_orig.py` | 原版状态检查与恢复（覆盖前备份，含容器内条目修复） | `python core\restore_orig.py [--apply]` |
| `game_probe.ps1` | 游戏实测：预检、启动、答弹窗、定时截图、结果 JSON | `powershell -NoProfile -ExecutionPolicy Bypass -File core\game_probe.ps1 -Tag test` |
| `pack_sections.py` | SPK 段表重写（段内增删、4 字节对齐、保留未知段） | 库 |

### 压缩 / 顶点流

| 模块 | 作用 |
|---|---|
| `lzplus.py` | LZ+ 解码器，直接在 Unicorn 里跑 `WarGame3.exe` 的原始 codec，输出与游戏逐位一致 |
| `lzplus_emu.py` | 上述 codec 的模拟层（固定基址 0x400000，入口 `0x5E5B40` / `0x5E5A70`） |
| `vbuf_fixed.py` | 定长位置块（tag `0x00901401`）的解析与重建 |
| `geom.py` | 完整顶点解码：位置 / 法线 / UV / 图集 / 三角形 |
| `ibuf.py` | 索引缓冲解码（zlib + delta 还原） |

### NDF 数据库

| 模块 | 作用 |
|---|---|
| `ndf.py` | CNDF 只读解析：类、属性、字符串、对象、值类型 |
| `ndf_explore.py` | 数据语法浏览器：类/属性/实例，引用解析成类名+调试名 |
| `schema_audit.py` | 自动审计：枚举命名、条件系统、声音映射、TRAN/.dic、spk 分类；`--check` 可当回归门禁 | `python core\schema_audit.py [--check]` |
| `export_units.py` | 导出单位数据库：国家/分类/职能/移动/模型 LOD/武器 → CSV+JSON | `python core\export_units.py` |
| `check_model_paths.py` | 校验导出路径是否真在网格包里（high/mid/low/secondary） | `python core\check_model_paths.py [--check]` |
| `units.py` | 查询单位数据库：过滤、单条详情、模型清单、按弹种反查 | `python core\units.py list --country RDA --category 3` |
| `texture_map.py` | 生成"模型目录 → 贴图"映射（叠加视图里的全部 texobject） | `python core\texture_map.py` |
| `xyz_script.py` | 解 `.xyz`（XYZ0+zlib+marshal）脚本容器，输出模块名/函数/字符串 | `python core\xyz_script.py dump "<路径片段>"` |
| `xyz_dis.py` | 反汇编自定义 VM 字节码并重建语句（`GR_0 = …LDPosition(...)`） | `python core\xyz_dis.py dump "<路径片段>"` |
| `script_dsl.py` | 汇总 effect-map DSL：描述符类 → 字段/取值/样例 | `python core\script_dsl.py [--class NAME] [--write-md]` |
| `script_tree.py` | 把 `ndfscripting.ndfbin` 的动作图渲染成动作树（动作/参数/条件） | `python core\script_tree.py dump "<路径片段>" [--json]` |
| `schema_reference.py` | 生成全库参数表：类→属性→类型/使用率/样例/含义 | `python core\schema_reference.py [--class NAME]` |
| `meaning_auto.py` | 属性名自动直译（法/英 camelCase → 中文，未知词保留并标注） | 被 `schema_reference.py` 调用 |
| `unit_model.py` | 单位/模块图项目模型：NDF→JSON 导入、引用/类型校验、树渲染 | `python core\unit_model.py Unit_T34_85M` |
| `unit_editor.py` | 单位编辑器 CLI：导入/新建/克隆单位、增删改模块与参数、串引用、校验 | `python core\unit_editor.py check` |
| `editor_server.py` | 单位编辑器网页端（本地 HTTP + 单文件前端 `docs/editor/index.html`） | `python core\editor_server.py` → http://127.0.0.1:8765/ |
| `dict_site.py` | 生成单文件离线字段词典 `docs/ndf_dict.html`（可搜索/过滤） | `python core\dict_site.py [--open]` |
| `ndf_container.py` | CNDF 容器层：段表、头部、不重新序列化的原地 patch |
| `ndf_build.py` | 把 CNDF 重建成对象/属性/引用文档，支持克隆对象 |
| `ndf_edit.py` | 标量属性原地改写、类名/属性名映射 |
| `deep_clone.py` | 对象引用 ID 解析，供深克隆使用 |

### 网格 / 骨架

| 模块 | 作用 |
|---|---|
| `spkmesh.py` | `.spk`（MESH/PCPC v7）解析：11 个段、mesh 表、子部件、vbuf/ibuf |
| `spk_dict.py` | mesh 字典解析与重写（加网格的前提） |
| `skeleton_lookup.py` | `sk_idx` → block → pivot 名与骨骼层级 |
| `skeleton_tree.py` | 读取骨架 block 的真实层级、名字与骨骼重映射 |

### 单位

| 模块 | 作用 |
|---|---|
| `unit_inventory.py` | 单位 → 模型路径清单（JSON/CSV） |
| `unit_property_dump.py` | 单个单位的完整对象图 |
| `unit_property_scan_all.py` | 全单位图统计与类/属性 schema |

### 校验 / 写回

| 模块 | 作用 |
|---|---|
| `check_pack_invariants.py` | SPK 结构不变量检查（索引、记录数、段边界） |
| `check_dict_tree.py` | 字典"扁平树"模型校验 |
| `validate_mesh_pack.py` | 两个 mesh 包的标定结构比对 |
| `copy_mesh_v8.py` | 在包尾复制一条网格记录（保持 owner 槽位有效） |

## 约定

- 入口脚本都从**自身位置**推导工作区根目录：`ROOT = <此目录的上级>`，
  `sys.path` 也插自身目录，因此整个 `core/` 可以整体移动，不需要改代码。
- 只读优先：默认不写游戏目录；写操作都要求显式给出输入输出路径。
- 离线分析统一使用 `../data/orig/*.orig`，避免游戏更新导致结论漂移。

## 装载模型（读数据前先理解这个）

游戏不是"一个数据目录"：`Data\WarGame\PC\` 下是**嵌套的补丁链**
（`48574 → 49125 → … → 131544`）。`game_data.GameData` 把整条链建成叠加索引：

- 键是容器内**内部路径**，值是该路径**最新**所在层；
- 空容器（8,192 B 的地图占位）不贡献任何路径；
- `g.packs` 是叠加后可见的 84 个 `.spk`，按大小排序。

所以 `g.files['pc\\mesh\\pack\\gfxdescriptor\\mesh_all.spk']` 指向补丁层，
而不是基础层；这与引擎行为一致。结构细节见 `../docs/GAME_FILE_STRUCTURE.md`。

