# 文档索引

## 主线：结构与格式

| 文档 | 内容 |
|---|---|
| [NDF_DATA_GRAMMAR.md](NDF_DATA_GRAMMAR.md) | **数据语法**：NDF 对象模型、国家/声音/单位的定义方式、引用链 |
| [SCRIPT_DSL.md](SCRIPT_DSL.md) | **effect-map DSL 参数表（自动生成）**：52 个描述符类的字段、取值类型、样例 |
| [SCRIPTING.md](SCRIPTING.md) | **脚本 / 语句层**：`.xyz`(自定义 VM 字节码) 场景脚本、`ndfscripting` 动作图、战役战略层 |
| [SCHEMA_AUDIT.md](SCHEMA_AUDIT.md) | **自动审计报告**（由 `core/schema_audit.py` 生成）：枚举、条件、声音、TRAN、spk 分类 |
| [UNIT_EDITOR.md](UNIT_EDITOR.md) | **单位编辑器**：模块图项目格式、增删改模块/单位、引用与校验、值语法 |
| [TABLE_EDITOR.md](TABLE_EDITOR.md) | **模块表编辑器（网页）**：每个类一张表（375 类 126,019 行）、搜索/分页/行详情、按类型校验改值、译文/表名页内校准、嵌套表（List/MapList 展开）、调用嵌套图 `/nesting`、**可视化拼装 `/assemble`**（克隆、加模块、接引用、改值、校验） |
| [UNIT_AUTHORING_GUIDE.md](UNIT_AUTHORING_GUIDE.md) | **单位编写手册（从 0 到一个完整单位）**：对象/模块解剖、T-34 全量 25 条模块表项、武器/护甲/外观链、手把手与检查清单 |
| [COMMUNITY_TOOLS.md](COMMUNITY_TOOLS.md) | **社区工具调研**（2026-12-14）：rd_mod、WGRD-Mod-Manager、wgrd-modding-suite、red-dragon-modkit 等能力对比与借鉴清单 |
| [modules/00-overview.md](modules/00-overview.md) | **模块逐个分析（2026-12-21）**：6 组子 Agent 的 83 个类分析（~1,700 行）+ T-34 的 25 条表项导航 + 102 条实验候选 + 跨组结论 |
| [GENERALS_TO_RD.md](GENERALS_TO_RD.md) | **速查：从绝命时刻 INI 到红龙 NDF**——包结构、对象/模块对照、T-34 链、语句层入口 |
| [UNIT_SCHEMA.md](UNIT_SCHEMA.md) | **参数表（自动生成）**：每个类的属性、类型、使用率、样例、含义（100% 覆盖，分人工/直译/含未确认词三档） |
| [ndf_dict.html](ndf_dict.html) | **NDF 字段词典（单文件离线网页）**：1,996 个属性中文速查，可搜索/按类过滤，无需服务器 |
| [UNIT_DATABASE.md](UNIT_DATABASE.md) | **单位数据库导出**：列定义、覆盖统计、样例与口径 |
| [GAME_FILE_STRUCTURE.md](GAME_FILE_STRUCTURE.md) | **安装层结构**：安装/层/容器/NDF/SPK 的实测结构、加载顺序、原版状态 |
| [PACKAGE_STRUCTURE.md](PACKAGE_STRUCTURE.md) | **包内目录结构**：基础层各 `.dat` 的目录地图、`mesh_all.spk` 资产树、命名规律 |
| [NDF_FORMAT.md](NDF_FORMAT.md) | `.dat`(edat) / `CNDF` / 值类型 / SPK 段 / TGV / LZ+ 的原始记录 |
| [ORIGINAL_FORMATS.md](ORIGINAL_FORMATS.md) | 引擎原始模型格式：5 类记录组合、3 种顶点布局、材质内嵌 NDF |
| [LZPLUS_SOLVED.md](LZPLUS_SOLVED.md) | LZ+/SUBP 顶点流解码 |
| [ENGINE_VBUF_LOAD.md](ENGINE_VBUF_LOAD.md) | 引擎 VBUF 加载路径 |
| [ENGINE_LOAD_RE_FINAL.md](ENGINE_LOAD_RE_FINAL.md) | 载入期逆向：能力边界、卡死机制、备份/恢复、启动配方 |

## 单位与 NDF 应用层

| 文档 | 内容 |
|---|---|
| [UNIT_PARSING_HANDOFF.md](UNIT_PARSING_HANDOFF.md) | 单位解析交接主档案（对象图、单位→模型、坑与约束） |
| [handoff/README.md](handoff/README.md) | 交接包入口（数据位置、工具清单） |
| [NDF_WEAPONS.md](NDF_WEAPONS.md) | NDF 武器/弹药字段 |

## 模型方向（已冻结，仅供参考）

| 文档 | 内容 |
|---|---|
| [MODEL_FORMAT_REFERENCE.md](MODEL_FORMAT_REFERENCE.md) | dat/SPK/VBUF/IBUF/skeleton 字段表 |
| [MODEL_DATA_FORMAT.md](MODEL_DATA_FORMAT.md) | 模型数据格式补充 |
| [SKELETON_SKINNING.md](SKELETON_SKINNING.md) | 骨架与蒙皮 |
| [TECHNICAL_DIFFICULTIES.md](TECHNICAL_DIFFICULTIES.md) | 模型方向的难点与失败案例 |
| [T34_BONE_HIERARCHY.md](T34_BONE_HIERARCHY.md) / [T34_SUSPENSION_ANALYSIS.md](T34_SUSPENSION_ANALYSIS.md) / [TANK_WHEEL_HIERARCHY_COMPARISON.md](TANK_WHEEL_HIERARCHY_COMPARISON.md) | T-34 / 坦克轮组层级 |
| [MODELING_GUIDE.md](MODELING_GUIDE.md) / [USER_TANK_RIG.md](USER_TANK_RIG.md) | 建模与 rig |
| [T80X_CUSTOM_MODEL.md](T80X_CUSTOM_MODEL.md) / [NEWPATH_T34_ANALYSIS.md](NEWPATH_T34_ANALYSIS.md) | T-80X 新路径、T-34 原卡失败分析 |
| [MODEL_ASSET_AUDIT.md](MODEL_ASSET_AUDIT.md) / [MODEL_DATA_AUDIT.md](MODEL_DATA_AUDIT.md) | 资产/数据审计 |
| [MODEL_PATTERNS.md](MODEL_PATTERNS.md) / [MODEL_NAMING_GUIDE.md](MODEL_NAMING_GUIDE.md) | 模型与挂点模式、命名 |
| [MODEL_IMPORT_TEST.md](MODEL_IMPORT_TEST.md) / [MODEL_IMPORT_PERF.md](MODEL_IMPORT_PERF.md) | 导入测试与性能 |
| [TOOLCHAIN_V2.md](TOOLCHAIN_V2.md) | v2 工具链（历史） |
| [GAME_TEST_PROTOCOL.md](GAME_TEST_PROTOCOL.md) | 游戏内验证流程 |
| [AUTO_IMPORT_LOG.md](AUTO_IMPORT_LOG.md) / [AUTO_MODEL_LOG.md](AUTO_MODEL_LOG.md) / [AUTO_OBJ_IMPORT_LOG.md](AUTO_OBJ_IMPORT_LOG.md) | 历史自动日志 |

## 历史

| 文档 | 内容 |
|---|---|
| [history/CHANGELOG.md](history/CHANGELOG.md) | 更新日志（到 v3） |
| [history/CLEANUP_REPORT.md](history/CLEANUP_REPORT.md) | 2026-12-04 深度清理报告 |
| [history/SHELVED_PROJECTS.md](history/SHELVED_PROJECTS.md) | 已搁置项目清单 |

## 代码入口

- [../core/README.md](../core/README.md)：核心读取模块表
- [../model/README.md](../model/README.md)：模型工具分组（冻结）
- [../data/README.md](../data/README.md)：离线基准数据
- [../archive/README.md](../archive/README.md)：归档内容与回滚
